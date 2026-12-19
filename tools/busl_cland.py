#!/usr/bin/env python3
"""What every contact of one trace file lands on, by the file that draws the land (text).

usage: busl_cland.py NAME [--all]        (NAME as in trace/NAME.txt; every trace file is loaded)

For each `C` (and `?C`) of trace/NAME.txt: the poly, diffusion and buried-contact items of any
package under the contact's centre, with their file and line and the size of the smallest of them.
By default only the contacts worth a look for re-read item R72 are printed: those whose land is
drawn by ANOTHER file than NAME, or that have a buried-contact box or a diffusion under them, or
nothing at all; --all prints every contact. A contact on a poly pad of its own file's wire is the
ordinary case and is only counted.

Why: R72 (`mra` run 8): two contacts of thin bus metals had been drawn on small boxes when nothing
under the box was drawn; they were the tie boxes of loads, and the metals pass over.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import Point

a = sys.argv[1:]
every = '--all' in a
if every: a.remove('--all')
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
    under = []
    for o in t.query(x - 1, y - 1, x + 1, y + 1):
        if o.layer in ('P', 'D', 'B') and o.geom.contains(Point(c.x, c.y)):
            b = o.geom.bounds
            under.append((o.layer + ('?' if o.uncertain else ''), int(b[2] - b[0]), int(b[3] - b[1]),
                          os.path.relpath(o.src.split(' <- ')[0], tracelib.ROOT)))
    foreign = [u for u in under if not u[3].startswith(own)]
    odd = (not under) or foreign or any(u[0][0] in 'DB' for u in under)
    if every or odd:
        shown += 1
        print('%s%s %d,%d  %s' % ('?' if it.uncertain else '', 'C', x, y, src))
        for u in sorted(under, key=lambda u: u[1] * u[2]):
            print('      %-2s %4d x %-4d %s' % u)
        if not under: print('      nothing drawn under it')
print('%d contacts in %s, %d listed' % (n, own, shown))
