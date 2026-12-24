#!/usr/bin/env python3
"""A thin metal along any polyline, diagonals included: where is its body dark, is there metal beside it?

usage: wrs_route.py X,Y X,Y [X,Y ...] [--w N] [--thr N] [--min N] [--flank D] [--trim N]
       wrs_route.py --file trace/wrs.txt [--line N] [...]

The first form tests the polyline through the given points; the second every `M` path of a trace
file that is written as a list of points (or only the one on line N of the file). For each
segment, sampled every pixel along it, in the chip-2 and the chip-1 metal shot (red channel, mean
of 3 px along the line):

1. body: the brightest sample within N px of the centre line, measured across the segment
   (--w, default 6). Printed: the stretches where NEITHER shot reaches the threshold (--thr,
   default 176) for --min px or more (default 13), and how many px are dark in one shot alone.
2. flanks: at D px to either side of the centre line (--flank, default 16), the stretches of 4 px
   or more that are bright in BOTH shots. Left and right are as seen travelling from the first
   point to the second.

3. corners (with --over): at every inner point of the path, the prolongation of each of the two
   legs beyond the corner, from 14 to 36 px past it: the stretches of 5 px or more whose brightest
   sample within 3 px of the prolonged centre line is over the threshold in BOTH shots. A corner
   that is a T has metal there (guide, trap 32); the neighbouring line of a nest lies 44 px away.

4. holes (with --holes): the clean shot (chip 1, metal stripped) along the centre line, mean of
   7 px across: the stretches of 4 px or more where green is at least red. Under a metal the
   clean shot is protected (field pink, poly salmon, diffusion tan: red well over green), so green
   on the centre line is a contact's hole, or a place where the metal is not; the path's own end
   pads are the control (each must be listed). A hole test alone does not make or refute a contact
   (guide, trap 26).

The first and last --trim px of every segment (default 10) are left out of the flank test, since
at a corner the next leg lies there; the body test runs over the whole segment. Positions are
printed as X,Y.

This is `tools/rab_run.py` for a line in any direction: that tool takes only horizontal and
vertical lines, and `tools/follow.py` does not report diagonals as corners (tracing guide,
section 2). It decides nothing: each stretch it prints is a place to look at. Written for the
re-read of `wrs`' followed routes (Re-read items R11, R13), whose lines have a 435 px diagonal and
three or four 44 px diagonal steps each.
"""
import math
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def runs(mask, mn):
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s >= mn:
                out.append((s, i - 1))
            s = None
    if s is not None and len(mask) - s >= mn:
        out.append((s, len(mask) - 1))
    return out


def paths(fn, only):
    """The M paths of a trace file written as points: (line number, [(x, y), ...])."""
    out = []
    for n, ln in enumerate(open(fn), 1):
        t = ln.split('#')[0].split()
        if not t or t[0] != 'M' or (only and n != only):
            continue
        pts, x, y = [], None, None
        for w in t[1:]:
            if '=' in w or ':' in w:
                continue
            if w[0] == 'x':
                x = int(w[1:])
            elif w[0] == 'y':
                y = int(w[1:])
            elif ',' in w:
                x, y = (int(v) for v in w.split(','))
            else:
                continue
            pts.append((x, y))
        if len(pts) >= 2:
            out.append((n, pts))
    return out


def main():
    a = sys.argv[1:]
    w = int(take(a, '--w', 6))
    thr = int(take(a, '--thr', 176))
    mn = int(take(a, '--min', 13))
    fl = int(take(a, '--flank', 16))
    trim = int(take(a, '--trim', 10))
    over = '--over' in a
    if over:
        a.remove('--over')
    holes = '--holes' in a
    if holes:
        a.remove('--holes')
    fn = take(a, '--file', None)
    only = int(take(a, '--line', 0))
    if fn:
        todo = paths(fn, only)
    else:
        if len(a) < 2:
            sys.exit(__doc__)
        todo = [(0, [tuple(int(v) for v in p.split(',')) for p in a])]
    shots = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]

    clean = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r') if holes else None

    def red(arr, xs, ys):
        return np.asarray(arr[np.rint(ys).astype(int), np.rint(xs).astype(int), 0], dtype=float)

    for n, pts in todo:
        if n:
            print('== line %d: %d,%d to %d,%d' % (n, pts[0][0], pts[0][1], pts[-1][0], pts[-1][1]))
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = int(round(math.hypot(x1 - x0, y1 - y0)))
            if L < 3:
                continue
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            nx, ny = -uy, ux                          # to the right of travel in image coordinates
            t = np.arange(L + 1, dtype=float)
            dark, bright = [], {-fl: [], fl: []}
            for arr in shots:
                best = np.zeros(L + 1)
                for d in range(-w, w + 1):
                    v = sum(red(arr, x0 + ux * (t + k) + nx * d, y0 + uy * (t + k) + ny * d) for k in (-1, 0, 1)) / 3.0
                    best = np.maximum(best, v)
                dark.append(best < thr)
                for d in (-fl, fl):
                    v = sum(red(arr, x0 + ux * t + nx * (d + k), y0 + uy * t + ny * (d + k)) for k in (-2, -1, 0, 1, 2)) / 5.0
                    m = v > thr
                    m[:trim] = False
                    m[L + 1 - trim:] = False
                    bright[d].append(m)

            def at(i):
                return '%d,%d' % (round(x0 + ux * i), round(y0 + uy * i))

            both = runs(dark[0] & dark[1], mn)
            line = '  %d,%d to %d,%d (%d px): dark in both: %s; one chip alone: chip 2 %d px, chip 1 %d px' % (
                x0, y0, x1, y1, L, ' '.join('%s..%s(%d)' % (at(s), at(e), e - s + 1) for s, e in both) or 'none',
                int((dark[0] & ~dark[1]).sum()), int((dark[1] & ~dark[0]).sum()))
            for d, nm in ((-fl, 'left'), (fl, 'right')):
                r = runs(bright[d][0] & bright[d][1], 4)
                line += '; %s flank: %s' % (nm, ' '.join('%s..%s' % (at(s), at(e)) for s, e in r) or 'none')
            if holes:
                rg = np.zeros(L + 1)
                for d in range(-3, 4):
                    xs = np.rint(x0 + ux * t + nx * d).astype(int)
                    ys = np.rint(y0 + uy * t + ny * d).astype(int)
                    px = np.asarray(clean[ys, xs, :3], dtype=float)
                    rg += px[:, 0] - px[:, 1]
                r = runs(rg <= 0, 4)
                line += '; clean shot green: %s' % (' '.join('%s..%s(%d)' % (at(s), at(e), e - s + 1) for s, e in r) or 'none')
            print(line)
        if over:
            for i in range(1, len(pts) - 1):
                c = pts[i]
                hits = []
                for q, nm in ((pts[i - 1], 'on past it'), (pts[i + 1], 'back behind it')):
                    L = math.hypot(c[0] - q[0], c[1] - q[1])
                    if L < 3:
                        continue
                    ux, uy = (c[0] - q[0]) / L, (c[1] - q[1]) / L
                    t = np.arange(14, 37, dtype=float)
                    br = []
                    for arr in shots:
                        best = np.zeros(len(t))
                        for d in range(-3, 4):
                            best = np.maximum(best, red(arr, c[0] + ux * t - uy * d, c[1] + uy * t + ux * d))
                        br.append(best > thr)
                    r = runs(br[0] & br[1], 5)
                    if r:
                        hits.append('%s: %s' % (nm, ' '.join('%d-%d px' % (14 + s, 14 + e) for s, e in r)))
                print('  corner %d,%d: %s' % (c[0], c[1], '; '.join(hits) or 'no metal beyond in both'))


if __name__ == '__main__':
    main()
