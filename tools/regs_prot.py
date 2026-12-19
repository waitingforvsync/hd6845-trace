#!/usr/bin/env python3
"""Colours of several x bands down a vertical track, row by row (text): a metal's protected footprint.

usage: regs_prot.py Y0 Y1 STEP XA-XB [XA-XB ...] [--layer acid1b]     (run from the repository's root)

For every STEP rows from Y0 to Y1 it prints, for each band XA-XB (inclusive), the mean R/G/B over the band's
width and 3 rows. Meant for chip 1's clean shot (the default layer), where ground that lay under a metal
keeps its protected colours (cream or tan on diffusion, salmon on poly, pink on field) and the open ground
beside it does not (tracing guide, section 4): give one band on each half of the metal's footprint and one
in the open gap on each side, and read whether the footprint's bands stay protected from row to row while
the flanks stay open. A stretch where the footprint reads like the flanks had no metal over it.

Why: `regs` run 7 (2026-12-19), the stretch of `wr_r12`'s thin metal that lies lengthwise on a diffusion
edge (x 11376, y 11757-11905), where neither metal shot shows the metal's body. The edge line under the
metal's centre is dark in every shot, so the bands are taken beside it, not on it. Layers: acid1b, acid,
acid1, metal, metal1.
"""
import os, sys
import numpy as np
F = {'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy', 'metal': 'metal.npy', 'metal1': 'metal1.npy'}
a = sys.argv[1:]
layer = 'acid1b'
if '--layer' in a:
    i = a.index('--layer'); layer = a[i + 1]; del a[i:i + 2]
if len(a) < 4: sys.exit(__doc__)
y0, y1, step = int(a[0]), int(a[1]), int(a[2])
bands = [tuple(int(v) for v in b.split('-')) for b in a[3:]]
m = np.load(os.path.join('cache', F[layer]), mmap_mode='r')
print('%s      y  ' % layer + '  '.join('%-13s' % ('x %d-%d' % b) for b in bands))
for y in range(y0, y1 + 1, step):
    out = []
    for xa, xb in bands:
        c = np.asarray(m[y - 1:y + 2, xa:xb + 1, :3], dtype=float).reshape(-1, 3).mean(0)
        out.append('%3d %3d %3d  ' % tuple(c))
    print('        %5d  ' % y + '  '.join(out))
