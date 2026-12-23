#!/usr/bin/env python3
"""1 px colour profile along a cut in all five shots, a 5 px median across the cut (text).

usage: tools/r9c_band.py row Y X0 X1 [dx,dy]      along the row Y (median over Y-2..Y+2)
       tools/r9c_band.py col X Y0 Y1 [dx,dy]      down the column X (median over X-2..X+2)

Columns: chip-2 metal, chip-1 metal, chip-2 stripped, chip-1 stripped (fringed), chip-1 clean; R G B each,
and after the two stripped shots red minus green. Written for the output boxes of r9c's five units
(notes/blocks/r9c.md, run 2): what lies in the dark band between a box's centre and the poly or the
diffusion that reaches it, against the same box's side that faces field. The optional offset reads a copy.
"""
import os, sys
import numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cache', '')
L = [('m2', 'metal.npy'), ('m1', 'metal1.npy'), ('a2', 'acid_aligned.npy'), ('a1', 'acid1.npy'), ('cl', 'acid1b.npy')]
A = {k: np.load(R + f, mmap_mode='r') for k, f in L}
o, c, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
dx, dy = (int(v) for v in sys.argv[5].split(',')) if len(sys.argv) > 5 else (0, 0)
print('     x     y   ' + '   '.join('%-11s' % k + ('     ' if k in ('a2', 'a1') else '') for k, _ in L))
for t in range(a, b + 1):
    s = '%6d %5d  ' % ((t, c) if o == 'row' else (c, t))
    for k, _ in L:
        m = A[k]
        if o == 'row':
            v = np.median(np.asarray(m[c + dy - 2:c + dy + 3, t + dx, :3], float), axis=0)
        else:
            v = np.median(np.asarray(m[t + dy, c + dx - 2:c + dx + 3, :3], float), axis=0)
        s += ' %3d %3d %3d ' % tuple(v)
        if k in ('a2', 'a1'):
            s += '%+4d ' % (v[0] - v[1])
        s += ' '
    print(s)
