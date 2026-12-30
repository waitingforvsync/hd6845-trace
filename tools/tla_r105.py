#!/usr/bin/env python3
"""Re-read item R105: copies of a small build (a tie box with its tail and tab) and whether a
vertical metal lies over each, as text.

usage: .venv/bin/python tools/tla_r105.py X0 Y0 X1 Y1 [--region x0,y0:x1,y1] [--min S] [--col X]
       .venv/bin/python tools/tla_r105.py --rows X0 X1 Y [Y ...]

--rows prints chip 1's fringed stripped shot (acid1) along rows at 1 px: the brightness (R+G+B)/3, a
mean of 3 rows, from X0 to X1-1, one line per Y: whether a margin line is a minimum of its own beside
the line of what lies under the metal.


The rectangle X0 Y0 X1 Y1 is cut from chip 2's stripped shot (the aligned one: the metal is gone,
so a copy under a metal and a copy in the open look alike but for the metal's ghost) and matched
by normalised cross-correlation, in grey at full resolution, against the region (default
2100,2500:6500,6500) in four orientations: 0, m0 (mirrored left-right), 180, m180 (upside down).
For each hit of score S or more (default 0.6; hits within 20 px of a better one dropped) it
prints the score, the orientation, the offset of the copy's rectangle from the master's, and
where the master's column X (--col: the thin metal's centre line at the master; default the
rectangle's middle) falls at the copy; then, for each metal shot, on how many of the rows of the
rectangle and 30 rows beyond each end there is metal (red over 177 and green over 128, a 3 x 3
mean) within 6 px of that column: `covered` when a vertical metal runs over the copy there,
`open` when on fewer than a fifth of the rows in both chips.

It finds places to look at: a hit is a copy only after it has been seen (tracing guide, section
7), and the cover test fails where a metal is dark over the box itself, which is why the rows
beyond the rectangle's ends are counted with it.
"""
import os
import sys
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ld(n):
    for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
        f = os.path.join(ROOT, f)
        if os.path.exists(f):
            return np.load(f, mmap_mode='r')


def main():
    a = sys.argv[1:]
    if a and a[0] == '--rows':
        x0, x1 = int(a[1]), int(a[2])
        ac = ld('acid1')
        print('     ' + ''.join('%4d' % (x % 1000) for x in range(x0, x1)))
        for y in map(int, a[3:]):
            w = np.asarray(ac[y - 1:y + 2, x0:x1, :3], float).mean(0).mean(1)
            print('%5d' % y + ''.join('%4d' % v for v in w))
        return
    reg, mn, col = (2100, 2500, 6500, 6500), 0.6, None
    if '--region' in a:
        i = a.index('--region')
        p, q = a[i + 1].split(':')
        reg = tuple(map(int, p.split(','))) + tuple(map(int, q.split(',')))
        del a[i:i + 2]
    if '--min' in a:
        i = a.index('--min')
        mn = float(a[i + 1])
        del a[i:i + 2]
    if '--col' in a:
        i = a.index('--col')
        col = int(a[i + 1])
        del a[i:i + 2]
    if len(a) != 4:
        sys.exit(__doc__)
    x0, y0, x1, y1 = map(int, a)
    if col is None:
        col = (x0 + x1) // 2
    ac = ld('acid')
    m2, m1 = ld('metal'), ld('metal1')
    g = lambda r: cv2.cvtColor(np.ascontiguousarray(r[:, :, :3]), cv2.COLOR_RGB2GRAY)
    t0 = g(ac[y0:y1, x0:x1])
    big = g(ac[reg[1]:reg[3], reg[0]:reg[2]])
    hits = []
    for nm, t in (('0', t0), ('m0', t0[:, ::-1]), ('180', t0[::-1, ::-1]), ('m180', t0[::-1, :])):
        r = cv2.matchTemplate(big, np.ascontiguousarray(t), cv2.TM_CCOEFF_NORMED)
        ys, xs = np.where(r >= mn)
        for y, x in zip(ys, xs):
            hits.append((r[y, x], nm, x + reg[0], y + reg[1]))
    hits.sort(reverse=True)
    kept = []
    for h in hits:
        if all(abs(h[2] - k[2]) > 20 or abs(h[3] - k[3]) > 20 for k in kept):
            kept.append(h)
    w, hh = x1 - x0, y1 - y0
    for s, nm, x, y in kept:
        c = x + (col - x0) if nm in ('0', 'm180') else x + (x1 - col)
        out = '%.2f %-4s at %5d,%5d (offset %+5d,%+5d) column x %5d ' % (s, nm, x, y, x - x0, y - y0, c)
        fr = []
        for m in (m2, m1):
            n = k = 0
            for yy in range(y - 30, y + hh + 30):
                wdw = np.asarray(m[yy - 1:yy + 2, c - 7:c + 8, :2], float)
                v = (wdw[0] + wdw[1] + wdw[2]) / 3
                v = (v[:-2] + v[1:-1] + v[2:]) / 3
                n += 1
                k += bool(((v[:, 0] > 177) & (v[:, 1] > 128)).any())
            fr.append(k / n)
        out += 'metal rows %3.0f%% %3.0f%%  %s' % (fr[0] * 100, fr[1] * 100,
                                                   'open' if max(fr) < 0.2 else ('covered' if min(fr) > 0.5 else '?'))
        print(out)
    print('%d hits of %.2f or more' % (len(kept), mn))


if __name__ == '__main__':
    main()
