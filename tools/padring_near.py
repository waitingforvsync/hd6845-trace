#!/usr/bin/env python3
"""Every drawn item of one layer, from all trace files, that touches a rectangle: its bounds, file and line.

usage: padring_near.py X0 Y0 X1 Y1 [LAYER] [--min N]

LAYER is M (default), P, D, C or B. --min N lists only items whose bounding box is N px or more on both
sides (the wide supply pieces among the thin wires). Run without TRACE, so that every package is loaded.
Written for the supply rings (`notes/blocks/padring.md`, run 5): what other packages already draw of a band
(a cell copy's piece has no line of its own in the file, only its instance's).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib  # noqa: E402
from shapely.geometry import box  # noqa: E402


def main():
    a = sys.argv[1:]
    mn = 0
    if '--min' in a:
        i = a.index('--min')
        mn = int(a[i + 1])
        del a[i:i + 2]
    x0, y0, x1, y1 = map(float, a[:4])
    layer = a[4] if len(a) > 4 else 'M'
    t = tracelib.load()
    r = box(x0, y0, x1, y1)
    out = []
    for it in t.items:
        if it.layer != layer:
            continue
        g = it.geom
        if not g.intersects(r):
            continue
        b = g.bounds
        if min(b[2] - b[0], b[3] - b[1]) < mn:
            continue
        out.append((b, it))
    out.sort(key=lambda p: (p[0][1], p[0][0]))
    for b, it in out:
        print('%6d %6d %6d %6d  %s%s  %s' % (b[0], b[1], b[2], b[3], '?' if it.uncertain else '', it.layer, it.src))


if __name__ == '__main__':
    main()
