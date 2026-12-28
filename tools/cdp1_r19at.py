#!/usr/bin/env python3
"""R19 helper: every drawn item (all trace files) that touches a rectangle, with its file and line.

usage: .venv/bin/python tools/cdp1_r19at.py X0 Y0 X1 Y1 [LAYERS]

LAYERS is a string of layer letters (default "DPBC": metal is left out because rails cover
everything). Prints layer, bounds of the item, source file:line and the uncertain mark. Used to
say what the trace has at a place that `tools/r9m_r19.py` lists (notes/blocks/cdp1.md, "Run 4").
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
from shapely.geometry import box


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    x0, y0, x1, y1 = map(float, sys.argv[1:5])
    layers = sys.argv[5] if len(sys.argv) > 5 else 'DPBC'
    os.environ.pop('TRACE', None)
    t = tracelib.load()
    r = box(x0, y0, x1, y1)
    for it in t.items:
        if it.layer not in layers:
            continue
        g = it.geom
        if g.intersects(r):
            b = [round(v) for v in g.bounds]
            src = it.src
            print(it.layer, '?' if it.uncertain else ' ',
                  '%d,%d:%d,%d' % tuple(b), 'area in box %d' % g.intersection(r).area, src)


main()
