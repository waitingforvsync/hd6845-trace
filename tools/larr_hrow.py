#!/usr/bin/env python3
"""Edges of a poly row or column in the open, from chip 2's metal shot (poly orange: blue under 70; bare
ground: blue 80 or more), with chip 1's beside it (poly: green under 100).  Text.

usage: larr_hrow.py col X Y0 Y1     down a column: the runs of poly along it (a row's north and south edge)
       larr_hrow.py row Y X0 X1     along a row: the runs of poly (a column's west and east edge)

Each run is printed as start-end(length) for chip 2 and for chip 1 (3 px median across the cut). The edge
lines (dark, 6-8 px) count as poly here, so a run is the poly with both its edge lines: about 8 px more than
the poly drawn to the inside of them.  An aid for placing a wire's edges; ends and joins are read on views."""
import sys, os
import numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cache', '')
m2 = np.load(R + 'metal.npy', mmap_mode='r'); m1 = np.load(R + 'metal1.npy', mmap_mode='r')
d, c, p0, p1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
def cut(m):
    if d == 'col':
        w = np.asarray(m[p0:p1, c - 1:c + 2, :3], dtype=float); return np.median(w, axis=1)
    w = np.asarray(m[c - 1:c + 2, p0:p1, :3], dtype=float); return np.median(w, axis=0)
def runs(t):
    out = []; s = None
    for i, v in enumerate(list(t) + [False]):
        if v and s is None: s = i
        elif not v and s is not None:
            if i - s >= 6: out.append('%d-%d(%d)' % (p0 + s, p0 + i - 1, i - s))
            s = None
    return ' '.join(out) or 'none'
a = cut(m2); b = cut(m1)
print('%s %d  chip 2 (blue < 70): %s' % (d, c, runs(a[:, 2] < 70)))
print('%s %d  chip 1 (green < 100): %s' % (d, c, runs(b[:, 1] < 100)))
