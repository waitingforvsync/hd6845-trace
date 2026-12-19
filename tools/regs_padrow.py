#!/usr/bin/env python3
"""For every contact of one trace file: its land, and what else of any package touches that land (text).

usage: regs_padrow.py NAME [--all]       (NAME as in trace/NAME.txt; every trace file is loaded)

For each `C` (and `?C`) of trace/NAME.txt it takes the smallest poly, diffusion or buried-contact item
under the contact's centre (its land: a wire's pad, as a rule) and counts the other poly, diffusion and
buried-contact items of every trace file that overlap that land by 20 px2 or more: the row or column that
leaves the pad. By default it prints only the contacts whose land is 40 px or less both ways and has
nothing else on it (a lone box under a metal), and those with no land at all; --all prints every contact.

Why: re-read item R72 (`mra` run 8). Two contacts of thin bus metals had been drawn on small boxes with
nothing drawn under or beside them; the boxes were the tie boxes of depletion loads and the metals pass
over. A pad that ends a drawn poly row is the ordinary case; a lone box is the shape to look at.
tools/busl_cland.py lists whose file draws the land; this lists whether anything leaves it.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import Point

a = sys.argv[1:]
every = '--all' in a
if every: a.remove('--all')
if len(a) != 1: sys.exit(__doc__)
name = a[0]
t = tracelib.Trace()
own = os.path.join('trace', name + '.txt')
n = shown = 0
for it in t.by_layer('C'):
    src = os.path.relpath(it.src.split(' <- ')[0], tracelib.ROOT)
    if not src.startswith(own + ':') and src != own: continue
    n += 1
    c = it.geom.centroid
    x, y = int(round(c.x)), int(round(c.y))
    under = [o for o in t.query(x - 1, y - 1, x + 1, y + 1)
             if o.layer in ('P', 'D', 'B') and o.geom.contains(Point(c.x, c.y))]
    if not under:
        shown += 1
        print('%sC %d,%d  %s   no land drawn under it' % ('?' if it.uncertain else '', x, y, src))
        continue
    land = min(under, key=lambda o: o.geom.area)
    b = land.geom.bounds
    w, h = int(b[2] - b[0]), int(b[3] - b[1])
    others = []
    for o in t.query(b[0], b[1], b[2], b[3]):
        if o is land or o.layer not in ('P', 'D', 'B'): continue
        if o.geom.intersection(land.geom).area >= 20:
            others.append('%s%s %s' % (o.layer, '?' if o.uncertain else '',
                                       os.path.relpath(o.src.split(' <- ')[0], tracelib.ROOT)))
    lone = not others and w <= 40 and h <= 40
    if every or lone:
        shown += 1
        print('%sC %d,%d  %s   land %s %d x %d   %s' % ('?' if it.uncertain else '', x, y, src, land.layer, w, h,
              '; '.join(sorted(set(others))) if others else 'NOTHING ELSE ON THE LAND'))
print('%d contacts in %s, %d listed' % (n, own, shown))
