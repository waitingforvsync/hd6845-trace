#!/usr/bin/env python3
"""Mean colour of rectangles, and a row profile at 1 px with the two colour differences (text).

usage: tools/bc4_patch.py mean LAYERS X0,X1,Y0,Y1 [X0,X1,Y0,Y1 ...]
       tools/bc4_patch.py row LAYER X0 X1 Y0 Y1
       tools/bc4_patch.py col LAYER Y0 Y1 X0 X1

LAYERS  comma list from metal, metal1, acid, acid1, acid1b (as tools/px.py).
mean    for each rectangle (both ends included) and layer: the mean R/G/B, red minus green and green
        minus blue.
row     for each x of X0..X1 the mean over the rows Y0..Y1: R, red minus green, green minus blue.
col     the same turned: for each y of Y0..Y1 the mean over the columns X0..X1.

What it is for (notes/blocks/bc4.md, "Run 11"): under a thin metal chip 1's clean shot separates four
kinds of ground by colour, and a cell of a box is classed against controls of each kind read by the same
command: poly over a channel (about 235/168/115, red over green by 63-73), poly over field (216/161/105,
by 55), a buried contact's interior or plain diffusion (192-200/170-180/115-128, by 13-27) and field
(pink, 188/114/121, by 74, green not over blue).  It prints numbers and decides nothing.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def load(layer):
    return np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')


def main():
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ('mean', 'row', 'col'):
        sys.exit(__doc__)
    if a[0] == 'mean':
        for layer in a[1].split(','):
            img = load(layer)
            print(layer)
            for r in a[2:]:
                x0, x1, y0, y1 = [int(v) for v in r.split(',')]
                p = np.asarray(img[y0:y1 + 1, x0:x1 + 1, :3], dtype=float).reshape(-1, 3).mean(axis=0)
                print('  x %d-%d y %d-%d  %3d/%3d/%3d  rg %4d  gb %4d'
                      % (x0, x1, y0, y1, p[0], p[1], p[2], p[0] - p[1], p[1] - p[2]))
        return
    img = load(a[1])
    c0, c1, m0, m1 = [int(v) for v in a[2:6]]
    print('# %s %s %d..%d, mean over %d..%d: R, R-G, G-B' % (a[0], a[1], c0, c1, m0, m1))
    for c in range(c0, c1 + 1):
        if a[0] == 'row':
            p = np.asarray(img[m0:m1 + 1, c, :3], dtype=float).mean(axis=0)
        else:
            p = np.asarray(img[c, m0:m1 + 1, :3], dtype=float).mean(axis=0)
        print('%6d  %4d %4d %4d' % (c, p[0], p[0] - p[1], p[1] - p[2]))


if __name__ == '__main__':
    main()
