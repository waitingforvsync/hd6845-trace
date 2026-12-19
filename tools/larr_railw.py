#!/usr/bin/env python3
"""A rail's width and ends in both metal shots, as one line of text per cut.

usage: larr_railw.py row X0 X1 Y [Y ...]      cuts across a vertical rail at each Y
       larr_railw.py col Y0 Y1 X [X ...]      cuts along it at each X (its ends)

Each cut prints the red channel (mean of 5 px across the cut), one hex digit per 3 px (red / 16), for
chip 2's metal shot and chip 1's: metal reads B-F, bare ground 8-A (chip 1: 7-9), an edge line 2-6, and a
poly or diffusion edge under the metal is a dip inside the bright run. The first sample is at X0 (or Y0).
Written for the left array's rails in the two gaps between its carry groups (tenth run); an aid for placing
a rail's edges, not a test of what the rail is joined to.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    if len(a) < 4 or a[0] not in ('row', 'col'):
        sys.exit(__doc__)
    p0, p1 = int(a[1]), int(a[2])
    L = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]
    print('%s %d..%d step 3, red/16: chip 2 | chip 1' % ('x' if a[0] == 'row' else 'y', p0, p1))
    for c in map(int, a[3:]):
        out = []
        for m in L:
            if a[0] == 'row':
                r = np.asarray(m[c - 2:c + 3, p0:p1 + 1, 0], dtype=float).mean(0)
            else:
                r = np.asarray(m[p0:p1 + 1, c - 2:c + 3, 0], dtype=float).mean(1)
            out.append(''.join('%X' % min(15, int(v // 16)) for v in r[::3]))
        print('%5d  %s | %s' % (c, out[0], out[1]))


if __name__ == '__main__':
    main()
