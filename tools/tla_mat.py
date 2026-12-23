#!/usr/bin/env python3
"""Was cache/scratch/tla/mat.py; committed in run 16 because the notes cite it. Scratch: numeric matrix of one channel. usage: mat.py LAYER CH X0 X1 XS Y0 Y1 YS  (CH: r g b rg = R-G, gb = G-B)
Same numbers as tools/px.py (3x3 mean of the aligned shots)."""
import sys, os, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}
lay, ch = sys.argv[1], sys.argv[2]
x0, x1, xs, y0, y1, ys = map(int, sys.argv[3:9])
A = np.load(os.path.join(ROOT, 'cache', F[lay]), mmap_mode='r')
print('%s %s' % (lay, ch)); print('  y\\x ' + ' '.join('%4d' % x for x in range(x0, x1 + 1, xs)))
for y in range(y0, y1 + 1, ys):
    o = []
    for x in range(x0, x1 + 1, xs):
        m = A[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).mean(0)
        v = {'r': m[0], 'g': m[1], 'b': m[2], 'rg': m[0] - m[1], 'gb': m[1] - m[2]}[ch]
        o.append('%4d' % v)
    print('%5d ' % y + ' '.join(o))
