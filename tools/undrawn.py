#!/usr/bin/env python3
"""Where in a region nothing is drawn yet: the first look of a regional survey.

usage: undrawn.py X0 Y0 X1 Y1 [--cell 250] [--near 40] [--layers DP] [--out FILE]

Rasterises every trace item of the given layers (default: diffusion and poly, the layers a
transistor needs) from all trace files, grows it by --near die px, and prints for each cell of
the region the percentage that lies further than that from anything drawn. With --out it also
writes a picture of the region (chip-2 metal shot) with the drawn part tinted green.

Read it as a list of places to look at, not as a list of what is missing: field, supply metal
and wiring channels whose tracks are metal only show as undrawn too. A cell at 0 is not
thereby finished either (a unit can lack its load, a row its far end): `tools/railprof.py`
down each rail lists the gates under it, and `tools/openports.py --prefix P` the open ends.
Run it without TRACE (through `tools/t.sh PREFIX` it sees only that package's files).
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib

S = 5                        # die px per raster px


def polys(g):
    if g.geom_type == 'Polygon':
        return [g]
    return [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('x0', type=int)
    ap.add_argument('y0', type=int)
    ap.add_argument('x1', type=int)
    ap.add_argument('y1', type=int)
    ap.add_argument('--cell', type=int, default=250, help='cell size in die px')
    ap.add_argument('--near', type=int, default=40, help='how far from drawn geometry still counts as drawn')
    ap.add_argument('--layers', default='DP', help='layers that count as drawn (letters of D, P, M, B, C)')
    ap.add_argument('--out', help='write a picture of the region, drawn part tinted')
    a = ap.parse_args()
    if a.x1 <= a.x0 or a.y1 <= a.y0:
        sys.exit('undrawn.py: the region is X0 Y0 X1 Y1 with X1 > X0 and Y1 > Y0')

    from scipy.ndimage import binary_dilation
    tr = tracelib.Trace()
    w, h = (a.x1 - a.x0) // S + 1, (a.y1 - a.y0) // S + 1
    im = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(im)
    for it in tr.items:
        if getattr(it, 'layer', None) not in a.layers:
            continue
        bx0, by0, bx1, by1 = it.geom.bounds
        if bx1 < a.x0 - a.near or bx0 > a.x1 + a.near or by1 < a.y0 - a.near or by0 > a.y1 + a.near:
            continue
        for p in polys(it.geom):
            pts = [((x - a.x0) / S, (y - a.y0) / S) for x, y in p.exterior.coords]
            if len(pts) >= 3:
                d.polygon(pts, fill=255)
    drawn = np.array(im) > 0
    if a.near >= S:
        drawn = binary_dilation(drawn, iterations=a.near // S)

    print('%% of each %d px cell with no drawn %s within %d px; rows y, columns x (whole region: %d %%)'
          % (a.cell, '/'.join(a.layers), a.near, round(100 * (1 - drawn.mean()))))
    xs = list(range(a.x0, a.x1, a.cell))
    print('       ' + ' '.join('%5d' % x for x in xs))
    for y in range(a.y0, a.y1, a.cell):
        row = []
        for x in xs:
            sub = drawn[(y - a.y0) // S:(y - a.y0 + a.cell) // S, (x - a.x0) // S:(x - a.x0 + a.cell) // S]
            row.append('%5d' % round(100 * (1 - sub.mean())) if sub.size else '    -')
        print('%6d ' % y + ' '.join(row))

    if a.out:
        path = os.path.join(tracelib.ROOT, 'cache', 'metal.npy')
        if not os.path.exists(path):
            sys.exit('undrawn.py: no cache/metal.npy (tools/prepare.py, tools/align.py)')
        photo = np.load(path, mmap_mode='r')
        base = np.asarray(Image.fromarray(np.ascontiguousarray(
            photo[a.y0:a.y1 + 1:S, a.x0:a.x1 + 1:S])).convert('RGB'), dtype=np.float32)
        m = drawn[:base.shape[0], :base.shape[1]]
        base = base[:m.shape[0], :m.shape[1]]
        tint = np.zeros_like(base)
        tint[m] = (0, 200, 0)
        img = np.where(m[..., None], 0.6 * base + 0.4 * tint, base).clip(0, 255).astype(np.uint8)
        out = Image.fromarray(img)
        if max(out.size) > 1400:
            f = 1400 / max(out.size)
            out = out.resize((int(out.size[0] * f), int(out.size[1] * f)))
        elif max(out.size) < 700:
            f = 700 // max(out.size) + 1
            out = out.resize((out.size[0] * f, out.size[1] * f), Image.NEAREST)
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        out.save(a.out)
        print('picture:', a.out, out.size)


if __name__ == '__main__':
    main()
