#!/usr/bin/env python3
"""A horizontal band (a poly or diffusion row) followed column by column, in every shot (text).

usage: busl_band.py YN YS X0 X1 [STEP] [--win 5] [--layers metal,metal1,acid,acid1b]

YN and YS are where the band's north and south edge lines are expected. For every STEP px of x
(default 4) and every shot: the y of the darkest row (lowest red+green+blue, mean over 3 columns)
within --win px of YN and of YS, how deep each is (the darkest value against the band's middle),
and the mean colour of the band's middle rows (YN+5 .. YS-5). A band that runs on keeps both lines
at their y; an end of the band shows as the two lines closing, or as a dark column across the
middle (the `mid` colour drops to the lines' own value). It says nothing about what the band is
made of where a metal lies over it: that is the colour's job, with a control read by the same
command (tracing guide, traps 1, 28, 39).
"""
import os, sys
import numpy as np
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
a = sys.argv[1:]
win = 5; layers = ['metal', 'metal1', 'acid', 'acid1b']
if '--win' in a:
    i = a.index('--win'); win = int(a[i + 1]); del a[i:i + 2]
if '--layers' in a:
    i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
yn, ys, x0, x1 = map(int, a[:4])
step = int(a[4]) if len(a) > 4 else 4
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache')
A = {l: np.load(os.path.join(root, F[l]), mmap_mode='r') for l in layers}
print('      x  ' + '  '.join('%-34s' % l for l in layers))
print('         ' + '  '.join('%-34s' % 'N-line(depth) S-line(depth) mid R/G/B' for l in layers))
for x in range(x0, x1 + 1, step):
    out = []
    for l in layers:
        m = A[l]
        col = np.asarray(m[yn - win - 2:ys + win + 3, x - 1:x + 2, :3], dtype=float).mean(axis=1)
        s = col.sum(axis=1)
        o = yn - win - 2
        mid = col[yn + 5 - o:ys - 4 - o].mean(axis=0)
        ms = mid.sum()
        def line(yc):
            seg = s[yc - win - o:yc + win + 1 - o]
            k = int(seg.argmin())
            return yc - win + k, int(round((ms - seg[k]) / 3))
        n, dn = line(yn); so, ds = line(ys)
        out.append('%5d(%4d) %5d(%4d)  %3d/%3d/%3d ' % (n, dn, so, ds, mid[0], mid[1], mid[2]))
    print('  %5d  ' % x + '  '.join(out))
