#!/usr/bin/env python3
"""One channel of one shot over a small rectangle, as a matrix of numbers.

usage: lc1_mat.py LAYER CH X0 X1 XSTEP Y0 Y1 YSTEP [--rot180] [--r N]

LAYER  metal, metal1, acid (chip 2's stripped shot as aligned), acid1, acid1b
CH     r, g, b, or rg (red minus green)
Each number is the mean of a (2N+1) x (2N+1) patch (--r, default 1: 3 x 3, as tools/px.py). One line per
y from Y0 to Y1, one column per x from X0 to X1; the first line gives the x of each column.
--rot180 prints the rectangle turned by 180 degrees (rows from Y1 up to Y0, columns from X1 down to X0),
so that a cell copy placed with rot=180 reads in the master's orientation beside the master's matrix.

What it is for (`lc1` run 4, re-read item R35): a load tie of `tl1`'s cells read at a copy's own place by
numbers, the way `notes/blocks/tl1.md` ("The load ties, read at their own places") read the master's:
the outline of a box against the saddle on its open side, row by row. The committed form of the scratch
script `mat.py` those notes cite, with the turn added.
"""
import os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    argv = sys.argv[1:]
    rot = '--rot180' in argv
    r = 1
    if '--r' in argv:
        i = argv.index('--r')
        r = int(argv[i + 1])
        del argv[i:i + 2]
    a = [v for v in argv if not v.startswith('--')]
    if len(a) < 8 or a[0] not in F or a[1] not in ('r', 'g', 'b', 'rg'):
        sys.exit(__doc__)
    layer, ch = a[0], a[1]
    x0, x1, xs, y0, y1, ys = (int(v) for v in a[2:8])
    A = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
    xs_ = list(range(x0, x1 + 1, xs))
    ys_ = list(range(y0, y1 + 1, ys))
    if rot:
        xs_.reverse(); ys_.reverse()
    print('%s %s%s' % (layer, ch, '  (turned 180 degrees)' if rot else ''))
    print('    x ' + ' '.join('%4d' % x for x in xs_))
    for y in ys_:
        row = []
        for x in xs_:
            p = np.array(A[y - r:y + r + 1, x - r:x + r + 1, :3]).astype(float).mean(axis=(0, 1))
            v = {'r': p[0], 'g': p[1], 'b': p[2], 'rg': p[0] - p[1]}[ch]
            row.append('%4d' % round(v))
        print('%5d ' % y + ' '.join(row))


if __name__ == '__main__':
    main()
