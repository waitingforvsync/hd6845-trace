#!/usr/bin/env python3
"""The same rectangle at several copies (columns) in several shots (rows), enlarged without smoothing.

usage: tools/tr1_r81v.py X Y W H --offsets "0,0 dx,dy ..." [--layers acid1,metal1,metal,acid] [--scale 4]
                         [--tick N] --out FILE.png

Like tools/mosaic.py, which shows one shot and does not know chip 1's fringed stripped shot (acid1). Each
panel is the master rectangle moved by the copy's offset; pixels are repeated, not interpolated, so that a
3-4 px sliver keeps its own colour. --tick N draws a mark every N px of the master's coordinates on the top
and left edge of each panel (the first at the next multiple of N). Written for R81 at the load ties of
tr1's row (notes/blocks/tr1.md, "Run 5").
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('x', type=int); ap.add_argument('y', type=int); ap.add_argument('w', type=int); ap.add_argument('h', type=int)
ap.add_argument('--offsets', default='0,0'); ap.add_argument('--layers', default='acid1,metal1,metal,acid')
ap.add_argument('--scale', type=int, default=4); ap.add_argument('--tick', type=int, default=10)
ap.add_argument('--out', required=True)
a = ap.parse_args()
offs = [tuple(int(v) for v in o.split(',')) for o in a.offsets.split()]
layers = a.layers.split(',')
s, gap = a.scale, 6
W = len(offs) * (a.w * s + gap) - gap
H = len(layers) * (a.h * s + gap) - gap
img = np.zeros((H, W, 3), np.uint8); img[:] = (255, 0, 255)
for r, layer in enumerate(layers):
    for c, (dx, dy) in enumerate(offs):
        p = view.raw(layer, a.x + dx, a.y + dy, a.w, a.h)[..., :3]
        p = np.repeat(np.repeat(p, s, axis=0), s, axis=1).copy()
        if a.tick:
            for v in range(-(-a.x // a.tick) * a.tick, a.x + a.w, a.tick):
                p[0:5, (v - a.x) * s:(v - a.x) * s + 1] = (0, 255, 255)
            for v in range(-(-a.y // a.tick) * a.tick, a.y + a.h, a.tick):
                p[(v - a.y) * s:(v - a.y) * s + 1, 0:5] = (0, 255, 255)
        y0, x0 = r * (a.h * s + gap), c * (a.w * s + gap)
        img[y0:y0 + a.h * s, x0:x0 + a.w * s] = p
Image.fromarray(img).save(a.out)
print(a.out, img.shape[1], img.shape[0], '| rows:', ', '.join(layers), '| ticks every', a.tick, 'px from',
      -(-a.x // a.tick) * a.tick, 'and', -(-a.y // a.tick) * a.tick)
