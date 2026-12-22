#!/usr/bin/env python3
"""A cut at 1 px in the two fringed stripped shots (and any other shot), red minus green beside the colour (text).

usage: tools/tcw_fringe.py col X Y0 Y1 [LAYERS] [--half N]      down a column
       tools/tcw_fringe.py row Y X0 X1 [LAYERS] [--half N]      along a row
       LAYERS: comma list of acid1, acid, acid1b, metal, metal1 (default acid1,acid); --half N: the median is
       taken over 2N+1 px across the cut (default 1).

One line per pixel: for each shot R/G/B and red minus green. What it is for (tracing guide, trap 46; the pattern
of tools/larr_hjoin.py fringe): in chip 1's fringed stripped shot (acid1), and less cleanly in chip 2's (acid),
field in a narrow band shows green over red or neutral, and a poly, an edge line or a diffusion shows red over
green. A band between a poly end (or a buried-contact box's centre) and a diffusion that holds field has a
green or neutral stripe; one that is red over green right across has no ground in it. Read it against a certain
two-net junction of the same cell (poly end | field | diffusion edge) with the same command.

Written for notes/blocks/tcw.md, "Run 7" (the tie box of tcw_o3820's load). An aid: it prints numbers.
"""
import os
import sys
import numpy as np

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cache', '')
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}
a = [v for v in sys.argv[1:]]
half = 1
if '--half' in a:
    i = a.index('--half')
    half = int(a[i + 1])
    del a[i:i + 2]
if len(a) < 4 or a[0] not in ('row', 'col'):
    sys.exit(__doc__)
c, p0, p1 = int(a[1]), int(a[2]), int(a[3])
layers = (a[4] if len(a) > 4 else 'acid1,acid').split(',')
ms = [np.load(R + F[l], mmap_mode='r') for l in layers]
print('%s %d, %d..%d, median over %d px across; per shot R/G/B and red minus green' % (a[0], c, p0, p1, 2 * half + 1))
print('       ' + ''.join('%-22s' % l for l in layers))
for p in range(p0, p1 + 1):
    out = '%5d  ' % p
    for m in ms:
        if a[0] == 'col':
            v = np.median(np.asarray(m[p, c - half:c + half + 1, :3], dtype=float), axis=0)
        else:
            v = np.median(np.asarray(m[c - half:c + half + 1, p, :3], dtype=float), axis=0)
        out += '%3d/%3d/%3d %+4d      ' % (v[0], v[1], v[2], v[0] - v[1])
    print(out)
