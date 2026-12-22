#!/usr/bin/env python3
"""Mean colour of rectangles in every shot: the measure the alignment marks' rings were classed by.

usage: teststr_rect.py [--layers a,b,..] NAME=X0,Y0:X1,Y1 [NAME=X0,Y0:X1,Y1 ...]
       teststr_rect.py [--layers a,b,..] prof x X0,Y0:X1,Y1 [STEP]
       teststr_rect.py [--layers a,b,..] prof y X0,Y0:X1,Y1 [STEP]

prof x     the profile along x of the rectangle, each sample the mean over the rectangle's rows (prof y:
           along y, the mean over its columns): R G B per shot at every STEP (default 1) pixels. Across
           the straight side of a frame this averages the grain away and shows each edge line and the
           colour of each ring between two lines at 1 px.

For each rectangle (both corners included) and each shot (default metal, metal1, acid, acid1b) it prints
the mean R G B, then red minus green and the standard deviation of red (texture: poly and metal are
grainy, field and diffusion plain). A ring a few pixels wide between two edge lines cannot be classed
from single samples (the edge lines colour them); a strip along the ring's length, kept 2-3 px inside
both lines, can, when it is read beside controls of each layer measured with the same command.

Controls near the test structures (run 2, 2026-12-22):
  poly=15159,2900:15173,3080     the gate strip of structure E, in the open, over field
  dif=15996,2828:16018,2864      device A's west diffusion, in the open
  field=15560,2860:15640,2940    bare field between the structures
Limits: it says nothing about what lies under a film that looks the same from above; the stripped
shots' colours are film colours and differ between the two chips.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    layers = ['metal', 'metal1', 'acid', 'acid1b']
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1].split(',')
        del a[i:i + 2]
    if not a:
        sys.exit(__doc__)
    ims = {n: np.load(os.path.join(ROOT, 'cache', F[n]), mmap_mode='r') for n in layers}
    if a[0] == 'prof':
        axis, rect = a[1], a[2]
        step = int(a[3]) if len(a) > 3 else 1
        p0, p1 = rect.split(':')
        x0, y0 = (int(v) for v in p0.split(','))
        x1, y1 = (int(v) for v in p1.split(','))
        cols = {}
        for n in layers:
            px = np.asarray(ims[n][y0:y1 + 1, x0:x1 + 1, :3], dtype=float)
            cols[n] = px.mean(0) if axis == 'x' else px.mean(1)
        print('%6s' % axis + ''.join('  %-12s' % n for n in layers))
        for i in range(0, len(cols[layers[0]]), step):
            print('%6d' % ((x0 if axis == 'x' else y0) + i)
                  + ''.join('  %3.0f %3.0f %3.0f ' % tuple(cols[n][i]) for n in layers))
        return
    print('%-14s %-22s' % ('name', 'rect') + ''.join('  %-24s' % n for n in layers))
    print('%-14s %-22s' % ('', '') + ''.join('  %-24s' % '  R   G   B  R-G  sdR' for _ in layers))
    for item in a:
        name, rect = item.split('=')
        p0, p1 = rect.split(':')
        x0, y0 = (int(v) for v in p0.split(','))
        x1, y1 = (int(v) for v in p1.split(','))
        out = '%-14s %-22s' % (name, rect)
        for n in layers:
            px = np.asarray(ims[n][y0:y1 + 1, x0:x1 + 1, :3], dtype=float).reshape(-1, 3)
            m = px.mean(0)
            out += '  %3.0f %3.0f %3.0f %4.0f %4.0f    ' % (m[0], m[1], m[2], m[0] - m[1], px[:, 0].std())
        print(out)


if __name__ == '__main__':
    main()
