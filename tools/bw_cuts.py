#!/usr/bin/env python3
"""Undrawn metals on many parallel cuts of a region, in one call (text).

usage: bw_cuts.py h X0 X1 Y0 Y1 STEP [--half 2] [--min 6] [--r 177] [--g 128] [--all]
       bw_cuts.py v Y0 Y1 X0 X1 STEP [...]

`h`: rows y = Y0, Y0+STEP, ... across x X0-X1 (finds vertical metals); `v`: columns
x = X0, X0+STEP, ... down y Y0-Y1 (finds horizontal metals). On every cut the runs where
BOTH metal shots pass the metal test (red > --r and green > --g on the median of 2*half+1
px across the cut, as tools/busl_mdrawn.py, which this repeats with the trace loaded once)
and whose centre no package's metal item covers are printed: cut, start-end, centre, width.
With --all the drawn runs are printed too, with the file and line that covers them.
Lower --r / --g (say 150 / 110) to catch thin or dim metal (tracing guide, trap 19); the
runs then include bright ground, so every hit is a place to look at, not a metal. A run
that touches a drawn item's edge without its centre inside it is a metal drawn too narrow
or a few px off, also worth a look. Limits: a metal dark over what lies beneath is not
found; nor is one that only one chip shows.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import Point

a = sys.argv[1:]
opt = {'--half': 2, '--min': 6, '--r': 177, '--g': 128}
for k in list(opt):
    if k in a:
        i = a.index(k); opt[k] = int(a[i + 1]); del a[i:i + 2]
show_all = '--all' in a
if show_all: a.remove('--all')
d = a[0]
if d == 'h':
    p0, p1, c0, c1, step = (int(v) for v in a[1:6])      # x0 x1 y0 y1 step
else:
    c0x, c1x = int(a[1]), int(a[2])                       # y0 y1
    p0, p1 = c0x, c1x
    c0, c1, step = int(a[3]), int(a[4]), int(a[5])        # x0 x1 step
half, mn = opt['--half'], opt['--min']
m2 = np.load('cache/metal.npy', mmap_mode='r')
m1 = np.load('cache/metal1.npy', mmap_mode='r')
tr = tracelib.Trace()
if d == 'h':
    items = tr.query(p0, c0 - 5, p1, c1 + 5)
else:
    items = tr.query(c0 - 5, p0, c1 + 5, p1)
items = [it for it in items if it.layer == 'M']


def test(m, c):
    if d == 'h':
        w = np.median(np.asarray(m[c - half:c + half + 1, p0:p1, :3], dtype=float), axis=0)
    else:
        w = np.median(np.asarray(m[p0:p1, c - half:c + half + 1, :3], dtype=float), axis=1)
    return (w[:, 0] > opt['--r']) & (w[:, 1] > opt['--g'])


tot = und = 0
for c in range(c0, c1 + 1, step):
    t = test(m2, c) & test(m1, c)
    s = None
    for i, v in enumerate(list(t) + [False]):
        if v and s is None:
            s = i
        elif not v and s is not None:
            if i - s >= mn:
                mid = p0 + (s + i - 1) // 2
                pt = Point(mid, c) if d == 'h' else Point(c, mid)
                who = [it for it in items if it.geom.contains(pt)]
                tot += 1
                if not who:
                    und += 1
                    print('%s %d  %d-%d  %d (%d)  UNDRAWN' % ('y' if d == 'h' else 'x', c, p0 + s, p0 + i - 1, mid, i - s))
                elif show_all:
                    print('%s %d  %d-%d  %d (%d)  %s%s' % ('y' if d == 'h' else 'x', c, p0 + s, p0 + i - 1, mid, i - s,
                          '?' if who[0].uncertain else '', os.path.relpath(who[0].src.split(' <- ')[0], tracelib.ROOT)))
            s = None
print('%d runs on %d cuts, %d undrawn' % (tot, len(range(c0, c1 + 1, step)), und))
