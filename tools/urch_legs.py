#!/usr/bin/env python3
"""Where a thin metal leg really lies: its bright body across the leg, sampled along it (text).

usage: urch_legs.py v X Y0 Y1 [--step 10] [--reach 14] [--thr 177]     a vertical leg near x = X
       urch_legs.py h Y X0 X1 [--step 10] [--reach 14] [--thr 177]     a horizontal leg near y = Y
       urch_legs.py pad X,Y [X,Y ...] [--reach 16]                     a contact pad near X,Y
       urch_legs.py cream X Y0 Y1 [X ...]                              poly rows under a metal at x = X

At every --step px along the leg it takes the profile across it (median of 5 px along the leg,
from X - reach to X + reach) in each metal shot (chip 2 `metal`, chip 1 `metal1`) and finds the
run that passes the follower's metal test (red > thr and green > 128) nearest to X. It prints,
for each chip, the median of the runs' first and last pixel and of their centres, the spread of
the centres (min, max), and how many samples had no run at all (the metal dark there: an edge
underneath, a ring, or no metal). With --list every sample is printed; with --seq one character
per sample and chip: `.` the run's centre within 1.5 px of the median, a digit or letter its
offset in px rounded (lower case west or north, upper case east or south: a=1 ... i=9), `x` dark.

The bright body is the metal without its two edge lines, so the metal is 2-3 px wider on each
side. pad: for each place, in each metal shot the centroid and the size of the bright centre (the
pixels passing the metal test that are connected to the brightest pixel within 6 px of X,Y), and
the ring round it: how far west, east, north and south of that centroid the first pixel passing
the test again lies (the ring's outer edge on a side where the pad's metal goes on, `-` where
none within reach + 14 px: no metal leaves on that side). In the clean shot (acid1b) the
centroid and the pixel count of the hole: red - green under 0 within reach px. A contact has a
bright centre about 12 px across in a ring in both metal shots and a hole in the clean shot
(tracing guide, traps 22, 26); the tool gives the numbers, a view decides.

cream: down the column x = X (mean of 5 px across) in the clean shot, the runs of 8 px or more
that have the colour of poly under metal (red > 200, green > 140, red - green > 30): where each
horizontal poly row lies under a vertical metal at X, as first-last (centre, length). The run is
the row between its two edge lines, so the row is 2-3 px wider on each side.

An aid for placing a drawn leg on its metal; it says nothing about breaks: use
tools/tl5_tracks.py v|h on the centre it gives, and look at every stretch that reports.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def opt(a, name, default, conv=int):
    if name in a:
        i = a.index(name)
        v = conv(a[i + 1])
        del a[i:i + 2]
        return v
    return default


def pad(a):
    from scipy.ndimage import label
    reach = opt(a, '--reach', 16)
    thr = opt(a, '--thr', 177)
    ms = {n: np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1', 'acid1b')}
    for xy in a:
        x, y = (int(v) for v in xy.split(','))
        line = f'{x},{y}:'
        R = reach + 14
        for name in ('metal', 'metal1'):
            w = np.asarray(ms[name][y - R:y + R + 1, x - R:x + R + 1, :3], dtype=float)
            t = (w[:, :, 0] > thr) & (w[:, :, 1] > 128)
            lab, n = label(t)
            c = w[R - 6:R + 7, R - 6:R + 7, 0] * t[R - 6:R + 7, R - 6:R + 7]
            if c.max() == 0:
                line += f'  {name}: no bright centre within 6 px'
                continue
            iy, ix = np.unravel_index(np.argmax(c), c.shape)
            k = lab[R - 6 + iy, R - 6 + ix]
            ys, xs = np.nonzero(lab == k)
            touches = xs.min() == 0 or ys.min() == 0 or xs.max() == 2 * R or ys.max() == 2 * R
            cx, cy = xs.mean() + x - R, ys.mean() + y - R
            ex = f'{xs.max() - xs.min() + 1}x{ys.max() - ys.min() + 1}'
            if touches or len(xs) > 500:
                line += f'  {name}: bright area at the place runs on ({ex}, {len(xs)} px): no ring closes it'
                continue
            jx, jy = int(round(cx)) - x + R, int(round(cy)) - y + R
            ring = []
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                i, j, seen_dark, d = jx, jy, False, None
                for st in range(1, R):
                    i += dx
                    j += dy
                    if not (0 <= i <= 2 * R and 0 <= j <= 2 * R):
                        break
                    if not t[j, i]:
                        seen_dark = True
                    elif seen_dark:
                        d = st
                        break
                ring.append('-' if d is None else str(d))
            line += f'  {name}: centre {cx:.1f},{cy:.1f} ({ex}, {len(xs)} px) ring W/E/N/S {"/".join(ring)}'
        w = np.asarray(ms['acid1b'][y - reach:y + reach + 1, x - reach:x + reach + 1, :3], dtype=float)
        g = (w[:, :, 0] - w[:, :, 1]) < 0
        if g.sum():
            ys, xs = np.nonzero(g)
            line += f'  clean: hole {xs.mean() + x - reach:.1f},{ys.mean() + y - reach:.1f} ({int(g.sum())} px, min r-g {(w[:, :, 0] - w[:, :, 1]).min():.0f})'
        else:
            line += f'  clean: no pixel with red under green (min r-g {(w[:, :, 0] - w[:, :, 1]).min():.0f})'
        print(line)


def cream(a):
    y0, y1 = int(a[1]), int(a[2])
    m = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
    for x in [int(a[0])] + [int(v) for v in a[3:]]:
        w = np.asarray(m[y0:y1 + 1, x - 2:x + 3, :3], dtype=float).mean(axis=1)
        t = (w[:, 0] > 200) & (w[:, 1] > 140) & (w[:, 0] - w[:, 1] > 30)
        out = []
        s = None
        for i, v in enumerate(list(t) + [False]):
            if v and s is None:
                s = i
            if not v and s is not None:
                if i - s >= 8:
                    out.append(f'{y0 + s}-{y0 + i - 1} ({(2 * y0 + s + i - 1) / 2:.1f}, {i - s})')
                s = None
        print(f'x {x}: ' + ('  '.join(out) if out else 'none'))


def main():
    a = sys.argv[1:]
    if a and a[0] == 'pad':
        return pad(a[1:])
    if a and a[0] == 'cream':
        return cream(a[1:])
    if len(a) < 4 or a[0] not in 'vh':
        sys.exit(__doc__)
    step = opt(a, '--step', 10)
    reach = opt(a, '--reach', 14)
    thr = opt(a, '--thr', 177)
    lst = '--list' in a
    if lst:
        a.remove('--list')
    seq = '--seq' in a
    if seq:
        a.remove('--seq')
    d, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
    out = {}
    for name in ('metal', 'metal1'):
        m = np.load(os.path.join(ROOT, 'cache', name + '.npy'), mmap_mode='r')
        rows = []
        none = 0
        for p in range(p0, p1 + 1, step):
            if d == 'v':
                w = np.asarray(m[p - 2:p + 3, c - reach:c + reach + 1, :3], dtype=float)
                w = np.median(w, axis=0)
            else:
                w = np.asarray(m[c - reach:c + reach + 1, p - 2:p + 3, :3], dtype=float)
                w = np.median(w, axis=1)
            t = (w[:, 0] > thr) & (w[:, 1] > 128)
            runs = []
            s = None
            for i, v in enumerate(list(t) + [False]):
                if v and s is None:
                    s = i
                if not v and s is not None:
                    if i - s >= 4:
                        runs.append((c - reach + s, c - reach + i - 1))
                    s = None
            if not runs:
                none += 1
                rows.append((p, None, None))
                if lst:
                    print(f'  {name:6s} {p}: -')
                continue
            r = min(runs, key=lambda r: abs((r[0] + r[1]) / 2 - c))
            rows.append((p, r[0], r[1]))
            if lst:
                print(f'  {name:6s} {p}: {r[0]}-{r[1]}  centre {(r[0] + r[1]) / 2:.1f}  ({r[1] - r[0] + 1})')
        out[name] = (rows, none)
    for name, (allrows, none) in out.items():
        rows = [r for r in allrows if r[1] is not None]
        n = len(allrows)
        if not rows:
            print(f'{name:6s}: no bright run in any of {n} samples')
            continue
        lo = np.array([r[1] for r in rows])
        hi = np.array([r[2] for r in rows])
        ce = (lo + hi) / 2
        print(f'{name:6s}: body {np.median(lo):.0f}-{np.median(hi):.0f}  centre {np.median(ce):.1f} '
              f'(min {ce.min():.1f}, max {ce.max():.1f})  width {np.median(hi - lo + 1):.0f}  '
              f'samples {len(rows)} of {n} ({none} dark)')
        if seq:
            med = np.median(ce)
            line = ''
            for r in allrows:
                if r[1] is None:
                    line += 'x'
                    continue
                o = int(round((r[1] + r[2]) / 2 - med))
                if abs((r[1] + r[2]) / 2 - med) <= 1.5:
                    line += '.'
                elif o < 0:
                    line += 'abcdefghijklmnop'[min(-o, 16) - 1]
                else:
                    line += 'ABCDEFGHIJKLMNOP'[min(o, 16) - 1]
            for i in range(0, len(line), 100):
                print(f'   {allrows[i][0]:6d} {line[i:i + 100]}')


if __name__ == '__main__':
    main()
