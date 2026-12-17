#!/usr/bin/env python3
"""Colour profile along a short line in a repeated cell, median over its copies (text).

usage: tools/t.sh BLOCK cdp2_medprof.py h|v C P0 P1 --offsets "0,0 390,0 ..." [--half 2] [--layers a,b]

h: row y = C, x from P0 to P1; v: column x = C, y from P0 to P1; 1 px steps. Each copy's sample is
the mean over 2*half+1 px across the line, the printed value the median of the copies (R G B per
layer) and in brackets the spread (max - min) of the red channel. Written for the corner of net p1
and node o2 in cdp2_cmp (notes/blocks/cdp2.md, piece p1), to compare the dark band between two
features with the same band where only one of them is there.
"""
import argparse, os, sys
import numpy as np
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy', 'acid1b': 'acid1b.npy'}
ap = argparse.ArgumentParser()
ap.add_argument('d'); ap.add_argument('c', type=int); ap.add_argument('p0', type=int); ap.add_argument('p1', type=int)
ap.add_argument('--offsets', required=True); ap.add_argument('--half', type=int, default=2)
ap.add_argument('--layers', default='acid1b,metal,metal1,acid')
a = ap.parse_args()
offs = [tuple(map(float, o.split(','))) for o in a.offsets.split()]
L = a.layers.split(',')
res = {}
for l in L:
    m = np.load(os.path.join('cache', F[l]), mmap_mode='r')
    cs = []
    for dx, dy in offs:
        dx, dy = int(round(dx)), int(round(dy))
        if a.d == 'h':
            w = m[a.c + dy - a.half:a.c + dy + a.half + 1, a.p0 + dx:a.p1 + dx + 1, :3].astype(float).mean(0)
        else:
            w = m[a.p0 + dy:a.p1 + dy + 1, a.c + dx - a.half:a.c + dx + a.half + 1, :3].astype(float).mean(1)
        cs.append(w)
    res[l] = np.array(cs)
print(' ' * 6 + ''.join('%-20s' % l for l in L))
for i in range(a.p1 - a.p0 + 1):
    print('%5d ' % (a.p0 + i) + ''.join('%3d %3d %3d (%3d)   ' % (*np.median(res[l][:, i], 0), np.ptp(res[l][:, i, 0])) for l in L))
