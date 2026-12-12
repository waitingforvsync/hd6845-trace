#!/usr/bin/env python3
"""One rectangle at several offsets (columns) in several shots (rows), as one image.

usage: amr_grid.py X Y W H --offsets "0,0 -390,0 ..." [--layers metal,metal1,acid,acid1b]
                   [--scale S] [--grid N] [--trace] --out NAME

For re-reading one item of a repeated cell at every copy and in every shot at once
(`amr` run 3: the slices' uncertain items). The grid's labels are each copy's own
coordinates. `--trace` outlines the trace (no fill) on every panel. Keep
W x S x (number of offsets) under about 1300, and H x S x (number of layers) likewise.
A bare --out name lands in the scratch folder of TRACE (run through tools/t.sh).
"""
import argparse
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x', type=int)
    ap.add_argument('y', type=int)
    ap.add_argument('w', type=int)
    ap.add_argument('h', type=int)
    ap.add_argument('--offsets', default='0,0')
    ap.add_argument('--layers', default='metal,metal1,acid,acid1b')
    ap.add_argument('--scale', type=float, default=4.0)
    ap.add_argument('--grid', type=int, default=0)
    ap.add_argument('--trace', action='store_true')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    offs = [tuple(int(v) for v in o.split(',')) for o in a.offsets.split()]
    layers = a.layers.split(',')
    rows = []
    for l in layers:
        row = []
        for dx, dy in offs:
            im = view.panel(l, a.x + dx, a.y + dy, a.w, a.h, a.scale, a.grid, trace=a.trace, fill=False)
            d = ImageDraw.Draw(im)
            d.text((4, im.size[1] - 16), '%s %+d,%+d' % (l, dx, dy), fill=(255, 255, 0), font=view.font(11),
                   stroke_width=2, stroke_fill=(0, 0, 0))
            row.append(im)
        rows.append(row)
    W, H = rows[0][0].size
    gap = 4
    out = Image.new('RGB', (W * len(offs) + gap * (len(offs) - 1), H * len(layers) + gap * (len(layers) - 1)),
                    (255, 0, 255))
    for j, row in enumerate(rows):
        for i, im in enumerate(row):
            out.paste(im, (i * (W + gap), j * (H + gap)))
    path = view.scratch_path(a.out)
    out.save(path)
    print(path, out.size)


if __name__ == '__main__':
    main()
