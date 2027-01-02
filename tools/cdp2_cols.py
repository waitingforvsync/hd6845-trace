#!/usr/bin/env python3
"""One column or row of pixels at each copy of a cell, side by side (text).

usage: cdp2_cols.py col X Y0 Y1 STEP [--off "dx,dy dx,dy ..."] [--layers acid1b,metal] [--at "X X ..."]
       cdp2_cols.py row Y X0 X1 STEP [--off "dx,dy ..."] [--layers ...] [--at "Y Y ..."]

Prints, for each offset (default "0,0") and each layer (default acid1b; any of metal, metal1,
acid, acid1, acid1b), one line: the medians of 3 x 3 px, red/green/blue, at every STEP px along
the column x = X + dx from Y0 + dy to Y1 + dy (or along the row). The heading gives the master's
coordinates. --at gives several columns (or rows) instead of one; each is printed for every offset.

For reading one junction at all copies of a cell at once: where a strip ends under a metal's
margin (tan, then pink: field), or whether there is ground between a poly's end and a diffusion
(tracing guide, traps 29, 42 and 46). The offsets of this file's cells:
  cdp2_lat  "-390,0 0,0 390,0 780,0 1170,0 -1171,1476 -781,1476 -391,1476 0,1476 390,1476 781,1476 1171,1476"
  cdp2_cmp  "-390,0 0,0 390,0 780,0 1170,0 -390,-1778 0,-1778 390,-1778 780,-1778 1170,-1778"  (the last five in cdp1's rows)
"""
import os, sys
import numpy as np

a = sys.argv[1:]
offs = [(0, 0)]; layers = ['acid1b']; at = None
if '--off' in a:
    i = a.index('--off'); offs = [tuple(int(v) for v in t.split(',')) for t in a[i + 1].split()]; del a[i:i + 2]
if '--layers' in a:
    i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
if '--at' in a:
    i = a.index('--at'); at = [int(v) for v in a[i + 1].split()]; del a[i:i + 2]
mode, c, p0, p1, step = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4])
FILES = {'metal': 'cache/metal.npy', 'metal1': 'cache/metal1.npy', 'acid1b': 'cache/acid1b.npy',
         'acid1': 'cache/acid1.npy', 'acid': 'cache/acid_aligned.npy'}
arr = {k: np.load(FILES[k], mmap_mode='r') for k in layers}


def med(m, x, y):
    return tuple(int(v) for v in np.median(np.asarray(m[y - 1:y + 2, x - 1:x + 2, :3], dtype=float).reshape(-1, 3), axis=0))


pos = list(range(p0, p1 + 1, step))
for cc in (at or [c]):
    print('%s %s %d (master), %s %d-%d step %d' % (mode, 'x' if mode == 'col' else 'y', cc, 'y' if mode == 'col' else 'x', p0, p1, step))
    print('%-22s' % '' + ' '.join('%-11d' % p for p in pos))
    for dx, dy in offs:
        for k in layers:
            vals = []
            for p in pos:
                x, y = (cc + dx, p + dy) if mode == 'col' else (p + dx, cc + dy)
                vals.append('%3d/%3d/%3d' % med(arr[k], x, y))
            print('%-22s' % ('%d,%d %s' % (dx, dy, k)) + ' '.join(vals))
