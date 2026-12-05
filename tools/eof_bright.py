#!/usr/bin/env python3
"""A small rectangle of the die as text maps of brightness, to see edge lines and frames.

usage: eof_bright.py X0 Y0 X1 Y1 [STEP] [--layers acid1b,metal,...]   (STEP default 1 px, no averaging)

One map per layer, side by side: (R + G + B) / 3 / 16 as a hex digit, so a dark line (an outline,
a frame, an edge beneath a poly) is 2-6 and plain ground, poly or diffusion 8-D. Layers: metal,
metal1, acid, acid1, acid1b (default acid1b,metal,metal1). The x of the first column and the step
are in the heading; one row per y.

What it is for: whether a dark line between two features is one edge line (6-8 px, a poly's edge
on a box's side, a diffusion edge beneath one poly) or two with ground between (a gap), and
whether a box's frame is closed on a side. tools/textmap.py and tools/eof_map5.py print red or
red minus green, where a dark line and plain field can read alike (tracing guide, trap 34).
Read a control of the same kind with the same command.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy',
         'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    layers = ['acid1b', 'metal', 'metal1']
    if '--layers' in a:
        i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
    if len(a) < 4:
        sys.exit(__doc__)
    x0, y0, x1, y1 = map(int, a[:4]); st = int(a[4]) if len(a) > 4 else 1
    arrs = [np.load(os.path.join(ROOT, 'cache', FILES[n]), mmap_mode='r') for n in layers]
    print('x %d..%d step %d | %s | brightness/16' % (x0, x1 - 1, st, ' | '.join(layers)))
    for y in range(y0, y1, st):
        row = []
        for ar in arrs:
            px = np.asarray(ar[y, x0:x1:st, :3], dtype=float).mean(axis=1)
            row.append(''.join('%X' % min(15, int(v / 16)) for v in px))
        print('%5d %s' % (y, ' | '.join(row)))


if __name__ == '__main__':
    main()
