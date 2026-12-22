#!/usr/bin/env python3
"""Red minus green of one shot over a small rectangle, at 1 px, as a table of numbers (text).

usage: tools/tcw_rg.py X0 Y0 X1 Y1 [LAYER] [STEP]     LAYER default acid1b (the clean shot); STEP default 2

One row per y, one number per x: red minus green of a 3x3 mean. In the clean shot a contact hole of a
thin metal is a block of negative numbers about 12 x 9 px inside a pad (tracing guide, trap 26); the
floor of a buried-contact box under a metal that passes over it can be green too, at the box's rim.
Written for notes/blocks/tcw.md, "Run 6" (the box under tcw_b's thin metal against the metal's own
end pad). An aid: it prints numbers, the reading is made against a control read with the same command.
"""
import os, sys
import numpy as np
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cache', '')
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}
a = sys.argv[1:]
if len(a) < 4:
    sys.exit(__doc__)
x0, y0, x1, y1 = map(int, a[:4])
layer = a[4] if len(a) > 4 else 'acid1b'
st = int(a[5]) if len(a) > 5 else 2
m = np.load(R + F[layer], mmap_mode='r')
xs = list(range(x0, x1 + 1, st))
print('%s, red minus green; x %d..%d step %d' % (layer, x0, xs[-1], st))
print('      ' + ''.join('%4d' % (x % 1000) for x in xs))
for y in range(y0, y1 + 1, st):
    v = [np.asarray(m[y - 1:y + 2, x - 1:x + 2, :3], dtype=float).reshape(-1, 3).mean(0) for x in xs]
    print('%5d ' % y + ''.join('%4d' % round(p[0] - p[1]) for p in v))
