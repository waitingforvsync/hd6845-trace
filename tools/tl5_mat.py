#!/usr/bin/env python3
"""A rectangle of the die as a matrix of numbers: one channel of one shot per matrix.

usage: tl5_mat.py LAYERS CHAN X0 X1 XSTEP Y0 Y1 YSTEP [--r N]

LAYERS  comma list from metal, metal1, acid, acid1, acid1b (as tools/px.py), or `all`
        (= metal,metal1,acid,acid1b); one matrix is printed per layer.
CHAN    r, g, b, or one of: rg (red minus green), gb (green minus blue), s (red + green + blue) / 3.
--r N   half-size of the patch each sample is the mean of (default 1: 3x3, as tools/px.py row/col).

One line per y, one column per x. What tools/px.py prints for a row, for many rows at once: the
form in which a small box (a load's tie, a pad) is read when a picture at 5x is too blurred to
decide it. No image is made.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
ALL = ['metal', 'metal1', 'acid', 'acid1b']


def main():
    a = sys.argv[1:]
    r = 1
    if '--r' in a:
        i = a.index('--r')
        r = int(a[i + 1])
        del a[i:i + 2]
    if len(a) != 8:
        sys.exit(__doc__)
    layers = ALL if a[0] == 'all' else a[0].split(',')
    chan = a[1]
    x0, x1, xs, y0, y1, ys = map(int, a[2:])
    for l in layers:
        if l not in F:
            sys.exit('unknown layer %s' % l)
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        xs_ = list(range(x0, x1 + 1, xs))
        print('%s %s' % (l, chan))
        print('     y ' + ' '.join('%4d' % x for x in xs_))
        for y in range(y0, y1 + 1, ys):
            row = []
            for x in xs_:
                m = A[y - r:y + r + 1, x - r:x + r + 1].reshape(-1, 3).mean(0)
                v = {'r': m[0], 'g': m[1], 'b': m[2], 'rg': m[0] - m[1], 'gb': m[1] - m[2],
                     's': m.mean()}[chan]
                row.append('%4d' % round(v))
            print('%6d ' % y + ' '.join(row))
        print()


if __name__ == '__main__':
    main()
