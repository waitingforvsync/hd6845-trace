#!/usr/bin/env python3
"""Where a thin metal's bright run lies on cuts across it, as text (eof run 75).

usage: eof_xw.py v X Y [Y ...] [--half 30]     cuts along x through (X, Y): a vertical metal's two edges in x
       eof_xw.py h Y X [X ...] [--half 30]     cuts along y through (X, Y): a horizontal metal's two edges in y
       (run from the repository's root; it reads cache/metal.npy and cache/metal1.npy)

On each cut (a 5 px wide mean, 1 px steps, from -half to +half) it prints, for chip 2's and chip 1's metal
shot, the longest run with red over 177 and green over 128 (the follower's metal test) that includes or
lies nearest the given point: first-last (length). An aid for writing an `M` line's centre and width: the
run is the metal's bright body between its two dark edge lines, so the metal as drawn is about 2 px wider
on each side. Where the metal lies over a poly edge or a speck the run is cut short: use several cuts.
"""
import sys, numpy as np
a = [t for t in sys.argv[1:]]
half = 30
if '--half' in a:
    i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
o, p, qs = a[0], int(a[1]), [int(t) for t in a[2:]]
shots = [('chip 2', np.load('cache/metal.npy', mmap_mode='r')), ('chip 1', np.load('cache/metal1.npy', mmap_mode='r'))]
for q in qs:
    out = []
    for name, im in shots:
        if o == 'v':      # vertical metal at x = p; cut along x at y = q
            s = np.asarray(im[q - 2:q + 3, p - half:p + half + 1, :3], float).mean(0)
        else:             # horizontal metal at y = p; cut along y at x = q
            s = np.asarray(im[p - half:p + half + 1, q - 2:q + 3, :3], float).mean(1)
        ok = (s[:, 0] > 177) & (s[:, 1] > 128)
        runs = []; st = None
        for i, v in enumerate(list(ok) + [False]):
            if v and st is None: st = i
            if not v and st is not None: runs.append((st, i - 1)); st = None
        if not runs:
            out.append('%s none' % name); continue
        best = min(runs, key=lambda r: (0 if r[0] <= half <= r[1] else min(abs(r[0] - half), abs(r[1] - half)), -(r[1] - r[0])))
        out.append('%s %d-%d (%d)' % (name, p - half + best[0], p - half + best[1], best[1] - best[0] + 1))
    print(('y %d: ' if o == 'v' else 'x %d: ') % q + '   '.join(out))
