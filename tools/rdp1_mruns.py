#!/usr/bin/env python3
"""Metal runs along a cut, as text: where the metal's two edge lines are, in both metal shots.

usage: rdp1_mruns.py h Y X0 X1 [min]     runs along the row Y
       rdp1_mruns.py v X Y0 Y1 [min]     runs down the column X

Averages 9 px across the cut, smooths 5 px along it and prints, for chip 2 and chip 1, every run of at
least `min` px (default 8) whose brightness (mean of red and green) stays over 148 with red over 165, as
start-end (centre, width). For wide supply metal in the open (edges good to about 2 px). A poly or
diffusion edge under the metal cuts a run in two and open poly is too dim to count; a thin metal on a
poly's edge can fail (tracing guide, trap 19).
"""
import os, sys
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
o, c, a, b = sys.argv[1], *map(int, sys.argv[2:5])
mn = int(sys.argv[5]) if len(sys.argv) > 5 else 8
for nm in ('metal', 'metal1'):
    A = np.load(os.path.join(R, 'cache', nm + '.npy'), mmap_mode='r')
    s = A[c-4:c+5, a:b] if o == 'h' else A[a:b, c-4:c+5].transpose(1, 0, 2)
    p = s.astype(float).mean(0)
    k = np.ones(5) / 5
    r, g = (np.convolve(p[:, i], k, 'same') for i in (0, 1))
    m = ((r + g) / 2 > 148) & (r > 165)
    out = []; st = None
    for i, v in enumerate(list(m) + [False]):
        if v and st is None: st = i
        if not v and st is not None:
            if i - st >= mn: out.append('%d-%d(%d,%d)' % (a+st, a+i, a+(st+i)//2, i-st))
            st = None
    print(nm, ' '.join(out))
