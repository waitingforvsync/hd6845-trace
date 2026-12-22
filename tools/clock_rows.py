#!/usr/bin/env python3
"""Mean colour of a short strip of rows (or columns) at every pixel along it, in the four main shots, as text
(clock run 4, 2026-12-22): tools/px.py at 1 px with averaging across the feature, for a band 8-12 px wide
between two features (tracing guide, traps 42 and 46).

usage: clock_rows.py row Y0 Y1 X0 X1 [layers]     mean over rows Y0..Y1-1, printed for each x in X0..X1-1
       clock_rows.py col X0 X1 Y0 Y1 [layers]     mean over columns X0..X1-1, printed for each y in Y0..Y1-1
layers: comma list of acid1b, acid, acid1, metal, metal1 (default acid1b,acid,metal,metal1).
Aligned arrays only (cache/*_aligned.npy where there is one). Read a control with the same command.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(n):
    p = os.path.join(ROOT, 'cache', n + '_aligned.npy')
    if not os.path.exists(p):
        p = os.path.join(ROOT, 'cache', n + '.npy')
    return np.load(p, mmap_mode='r')


def main():
    a = sys.argv[1:]
    if len(a) < 5 or a[0] not in ('row', 'col'):
        sys.exit(__doc__)
    p0, p1, q0, q1 = (int(t) for t in a[1:5])
    names = (a[5] if len(a) > 5 else 'acid1b,acid,metal,metal1').split(',')
    L = [(n, load(n)) for n in names]
    print('      ' + ''.join('  %-13s' % n for n in names))
    for q in range(q0, q1):
        s = '%6d' % q
        for n, im in L:
            v = (im[p0:p1, q] if a[0] == 'row' else im[q, p0:p1]).reshape(-1, 3).astype(float).mean(0)
            s += '  %3d/%3d/%3d  ' % tuple(v)
        print(s)


if __name__ == '__main__':
    main()
