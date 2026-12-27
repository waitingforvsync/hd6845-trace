#!/usr/bin/env python3
"""For each hit of tools/findcell.py: which buried contacts (firm or uncertain) every package draws
at the place a box of the master has in that copy (text; no image).

usage: tools/bc1_hits.py FINDCELL_OUTPUT X0 Y0 X1 Y1 [--min SCORE] [--layer B]

FINDCELL_OUTPUT  the lines tools/findcell.py printed (`@inst NAME dx,dy [mx=CX] [rot=180 o=CX,CY]  # score S at X,Y`).
X0 Y0 X1 Y1      the box in the MASTER's coordinates (say the `?B` of the unit being read).

One line per hit: its score, its offset as tools/bc1_r12.py's `--at` takes it (DX,DY[,mx=AX][,my=AY]),
the box's rectangle at the copy, and the items of the layer that touch it there (`B` firm, `?B` uncertain)
with their file and line. A hit with a firm `B` and no `?` item is a firm copy to read the master against.
It lists what is drawn and decides nothing: whether a hit is the same build is seen on a view or by cuts.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import box


def main():
    a = sys.argv[1:]
    mn, lay = 0.0, 'B'
    if '--min' in a:
        i = a.index('--min'); mn = float(a[i + 1]); del a[i:i + 2]
    if '--layer' in a:
        i = a.index('--layer'); lay = a[i + 1]; del a[i:i + 2]
    path = a[0]
    x0, y0, x1, y1 = map(int, a[1:5])
    t = tracelib.Trace()
    for line in open(path):
        m = re.match(r'@inst \S+ (-?\d+),(-?\d+)(.*?)#\s*score ([\d.]+) at (\d+),(\d+)', line)
        if not m:
            continue
        dx, dy, rest, sc = int(m.group(1)), int(m.group(2)), m.group(3), float(m.group(4))
        if sc < mn:
            continue
        mx = re.search(r'mx=(-?\d+)', rest)
        rot = re.search(r'rot=180 o=(-?\d+),(-?\d+)', rest)
        ax = ay = None
        if mx and rot:            # mirrored in x, then a half turn: mirrored in y alone
            ay = int(rot.group(2))
        elif mx:
            ax = int(mx.group(1))
        elif rot:
            ax, ay = int(rot.group(1)), int(rot.group(2))
        xs = [x0, x1] if ax is None else [2 * ax - x1, 2 * ax - x0]
        ys = [y0, y1] if ay is None else [2 * ay - y1, 2 * ay - y0]
        bx = (xs[0] + dx, ys[0] + dy, xs[1] + dx, ys[1] + dy)
        b = box(*bx)
        got = []
        for it in t.query(*bx):
            if it.layer != lay:
                continue
            g = it.geom.intersection(b)
            if g.is_empty or g.area < 1:
                continue
            src = os.path.relpath(it.src.split(' <- ')[0], tracelib.ROOT)
            got.append(('?' if it.uncertain else '') + lay + ' ' + src)
        at = '%d,%d' % (dx, dy) + ('' if ax is None else ',mx=%d' % ax) + ('' if ay is None else ',my=%d' % ay)
        print('%.2f  --at %-28s box %d,%d:%d,%d  %s' % (sc, at, bx[0], bx[1], bx[2], bx[3],
                                                      '; '.join(got) if got else '-'))


if __name__ == '__main__':
    main()
