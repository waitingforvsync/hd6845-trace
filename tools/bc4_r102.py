#!/usr/bin/env python3
"""Re-read item R102 in `bc4`'s region (run 14, 2026-12-27): sort the strong flags of `tools/bc1_r16.py`.

usage: .venv/bin/python tools/bc4_r102.py FLAGS [--all] [--tol 3]

FLAGS is the output of `tools/bc1_r16.py X0 Y0 X1 Y1 --file NAME` (its default listing). A flag there is
a drawn rectangle's edge whose nearest dark line lies 6 px or more away in two shots, or that has no line
in three. This keeps the strong ones (R102's rule: 8 px or more in three shots with one sign, 10 or more
in two with one sign, or no line in all four) and, for each, lists what every trace file draws along the
same cut within 16 px of the edge: each other shape's boundary that crosses the cut (layer, offset from
the edge with the flag's sign: + outside the rectangle, - inside; file:line), and which layers cover the
edge's own point. Then one word:

  other   every shot's line of 6 px or more lies within TOL px (default 3) of another drawn shape's
          boundary: the line found is that shape's, and the rectangle's own edge has no line of its own
          on this cut (hidden, or weak under the other feature)
  hidden  no line in any shot, and the edge's point lies under a drawn poly, buried contact or metal
          contact of another item (a diffusion's end inside a box or under a gate is drawn, not seen)
  LOOK    anything else: a line that no drawn shape explains, or no line where nothing covers the edge

`other` and `hidden` are sortings by the drawing, not readings: a rectangle 10 px short of its line reads
`other` when a neighbour is drawn 10 px off as well. They say where a cut with `tools/wl_edges.py` is
needed first (LOOK), and what the line at the others probably is. `--all` prints every strong flag;
by default the LOOK ones in full and a count of the rest.
"""
import os
import re
import sys
os.environ.pop('TRACE', None)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from shapely.geometry import LineString, Point

REACH = 16


def strong(vals):
    nums = [int(v) for s, v in vals if v != 'none']
    nn = sum(1 for s, v in vals if v == 'none')
    b8 = sum(1 for v in nums if abs(v) >= 8)
    b10 = sum(1 for v in nums if abs(v) >= 10)
    same = len(set(1 if v > 0 else -1 for v in nums if abs(v) >= 8)) <= 1
    return (b8 >= 3 and same) or nn == 4 or (b10 >= 2 and same and b8 >= 2)


def crossings(geom, cut):
    """Positions along the cut (0..2*REACH) where a shape's boundary crosses it."""
    inter = geom.boundary.intersection(cut)
    out = []
    if inter.is_empty:
        return out
    parts = getattr(inter, 'geoms', [inter])
    for p in parts:
        if p.geom_type == 'Point':
            out.append(cut.project(p))
        elif p.geom_type == 'LineString' and p.length < 2:
            out.append(cut.project(p.centroid))
    return out


def main():
    a = sys.argv[1:]
    show_all = '--all' in a
    if show_all:
        a.remove('--all')
    tol = 3
    if '--tol' in a:
        i = a.index('--tol'); tol = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    import tracelib
    tr = tracelib.Trace()
    head = src = None
    count = {'other': 0, 'hidden': 0, 'LOOK': 0}
    rect = None
    for l in open(a[0]):
        l = l.rstrip()
        m = re.match(r'(\w+):(\d+)  ([DP]) (\d+),(\d+):(\d+),(\d+)', l)
        if m:
            head = l
            src = '%s.txt:%s' % (m.group(1), m.group(2))
            rect = [int(v) for v in m.groups()[3:]]
            kind = m.group(3)
            continue
        m = re.match(r'\s+(\w) edge (\d+) at (\w) (\d+): (.*?)(\s+<<<)?$', l)
        if not m or rect is None:
            continue
        vals = re.findall(r'(\w+) ([+-]\d+|none)', m.group(5))
        if not strong(vals):
            continue
        side, edge, c = m.group(1), int(m.group(2)), int(m.group(4))
        sign = -1 if side in 'WN' else 1
        if side in 'WE':
            cut = LineString([(edge - REACH, c), (edge + REACH, c)])
            pt = Point(edge, c)
        else:
            cut = LineString([(c, edge - REACH), (c, edge + REACH)])
            pt = Point(c, edge)
        near, cover = [], []
        x0, y0, x1, y1 = cut.bounds
        for it in tr.query(x0 - 2, y0 - 2, x1 + 2, y1 + 2):
            own = it.src.endswith(src) or (src in it.src)
            for p in crossings(it.geom, cut):
                off = int(round((p - REACH) * sign))
                if own and off == 0:
                    continue
                near.append((off, it.layer + ('?' if it.uncertain else ''), it.src))
            if not own and it.geom.buffer(-1).contains(pt):
                cover.append(it.layer)
        nums = [int(v) for s, v in vals if v != 'none']
        big = [v for v in nums if abs(v) >= 6]
        nn = sum(1 for s, v in vals if v == 'none')
        if big and all(any(abs(v - o) <= tol for o, k, s in near) for v in big):
            word = 'other'
        elif nn == 4 and any(k in 'PBC' for k in cover):
            word = 'hidden'
        else:
            word = 'LOOK'
        count[word] += 1
        if show_all or word == 'LOOK':
            if head:
                print(head); head = None
            print('   %s edge %d at %s %d: %s   %s' % (side, edge, m.group(3), c, m.group(5), word))
            print('        cover: %s; drawn near: %s' % (
                ''.join(sorted(set(cover))) or '-',
                ', '.join('%s%+d %s' % (k, o, os.path.basename(s)) for o, k, s in sorted(set(near))) or '-'))
    print('strong flags: %d other, %d hidden, %d LOOK' % (count['other'], count['hidden'], count['LOOK']))


if __name__ == '__main__':
    main()
