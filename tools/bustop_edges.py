#!/usr/bin/env python3
"""Edges of wide metal along a cut, in both metal shots (text).

usage: bustop_edges.py h Y X0 X1 [--half 3]    a row
       bustop_edges.py v X Y0 Y1 [--half 3]    a column

Prints the runs along the cut where the metal test of tools/follow.py holds (red > 177, green > 128;
median over 2*half+1 px across the cut), for chip 2's and chip 1's metal shot separately: start-end and
length. Runs separated by less than 9 px (an edge line underneath, a pit) are merged and the number of
such bars is given. For measuring a supply band's edges; a thin or dim metal fails the test (tracing
guide, trap 19). Written for bustop run 1 (2026-12-18).
"""
import sys
import numpy as np
a = sys.argv[1:]
half = 3
if '--half' in a:
    i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
d, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
for name in ('metal', 'metal1'):
    fn = 'cache/metal.npy' if name == 'metal' else 'cache/metal1_aligned.npy'
    try:
        m = np.load(fn, mmap_mode='r')
    except FileNotFoundError:
        m = np.load('cache/%s.npy' % name, mmap_mode='r')
    if d == 'h':
        w = np.median(np.asarray(m[c - half:c + half + 1, p0:p1, :3], dtype=float), axis=0)
    else:
        w = np.median(np.asarray(m[p0:p1, c - half:c + half + 1, :3], dtype=float), axis=1)
    t = (w[:, 0] > 177) & (w[:, 1] > 128)
    runs = []; s = None
    for i, v in enumerate(list(t) + [False]):
        if v and s is None: s = i
        elif not v and s is not None:
            runs.append([p0 + s, p0 + i - 1, 0]); s = None
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < 9:
            merged[-1][1] = r[1]; merged[-1][2] += 1
        else:
            merged.append(r)
    out = ['%d-%d (%d px%s)' % (r[0], r[1], r[1] - r[0] + 1, ', %d bars' % r[2] if r[2] else '')
           for r in merged if r[1] - r[0] >= 8]
    print('%-6s %s %d: %s' % (name, d, c, '; '.join(out) or 'no metal'))
