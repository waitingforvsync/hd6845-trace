#!/usr/bin/env python3
"""The free ends of the poly and diffusion drawn in a window, and what is drawn near each (text).

usage: cdp2_ends.py X0 Y0 X1 Y1 [--near 16] [--all]       (through tools/t.sh BLOCK, or with TRACE unset
                                                           for every trace file)

For re-read items R66 (a strip end or a box drawn as a net's free end) and R71 (a poly leg drawn as
ending free beside the end of a diffusion). It lists places to read in the photos; it reads no
photo itself.

Every poly (P) and diffusion (D) item drawn in the window, instances included, whose shorter side is
40 px or less is taken as a strip with two ends (the two short sides of its bounding box; a polygon
that is not a rectangle is skipped and counted). An end is
  joined   when the same layer goes on beyond it (a strip 4 px deep beyond the end is covered by
           30 % or more), the end lies inside a larger shape of its layer, or another shape of its
           layer meets it there (a corner or a T: within a circle round the end's middle, of radius
           half the strip's width plus 8 px, the layer covers a quarter more than the strip does);
  box      when a buried contact (B) reaches within 6 px of the end;
  contact  when a metal contact (C) does;
  FREE     otherwise.
For a FREE end it prints the end (its middle, and the side: N, S, E or W), the item's source line,
and what else is drawn within --near px beyond it and beside it (a rectangle --near px deep beyond
the end and 8 px wider than the strip on each side): the other layer's shapes, boxes and contacts,
each with its distance from the end's edge. "gate overhang" marks a poly end 12 px or less beyond a
diffusion that the same poly crosses (the ordinary end of a gate); --all prints those too, and the
joined and tied ends.

A free poly end with a diffusion's END or a box within about 12 px is R71's case (trap 42); a free
diffusion end with another diffusion or a box near it, under or between metals, is R66's (trap 29).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
from shapely.geometry import box, Point
from shapely.ops import unary_union

a = sys.argv[1:]
near = 16; showall = False
if '--near' in a:
    i = a.index('--near'); near = int(a[i + 1]); del a[i:i + 2]
if '--all' in a:
    showall = True; a.remove('--all')
X0, Y0, X1, Y1 = [int(v) for v in a[:4]]
tr = tracelib.Trace()
items = tr.query(X0 - 60, Y0 - 60, X1 + 60, Y1 + 60)
lay = {k: [it for it in items if it.layer == k] for k in 'PDBCM'}
U = {k: unary_union([it.geom for it in lay[k]]) if lay[k] else box(0, 0, 0, 0) for k in 'PDBC'}


def src(it):
    return os.path.relpath(it.src.split(' <- ')[0], tracelib.ROOT) + (' (copy)' if ' <- ' in it.src else '')


def is_rect(g):
    return abs(g.area - box(*g.bounds).area) < 2.0


n_skip = 0; n_free = 0; n_over = 0; n_join = 0; n_tied = 0
out = []
for k in 'PD':
    other = 'D' if k == 'P' else 'P'
    for it in lay[k]:
        g = it.geom
        x0, y0, x1, y1 = g.bounds
        if not (X0 <= (x0 + x1) / 2 <= X1 and Y0 <= (y0 + y1) / 2 <= Y1):
            continue
        if not is_rect(g):
            n_skip += 1; continue
        w, h = x1 - x0, y1 - y0
        if min(w, h) > 40: continue
        rest = unary_union([o.geom for o in lay[k] if o is not it]) if len(lay[k]) > 1 else box(0, 0, 0, 0)
        if w >= h:
            ends = [('W', box(x0 - 4, y0 + 3, x0, y1 - 3), box(x0, y0, x0 + 6, y1), box(x0 - near, y0 - 8, x0, y1 + 8), (x0, (y0 + y1) / 2)),
                    ('E', box(x1, y0 + 3, x1 + 4, y1 - 3), box(x1 - 6, y0, x1, y1), box(x1, y0 - 8, x1 + near, y1 + 8), (x1, (y0 + y1) / 2))]
        else:
            ends = [('N', box(x0 + 3, y0 - 4, x1 - 3, y0), box(x0, y0, x1, y0 + 6), box(x0 - 8, y0 - near, x1 + 8, y0), ((x0 + x1) / 2, y0)),
                    ('S', box(x0 + 3, y1, x1 - 3, y1 + 4), box(x0, y1 - 6, x1, y1), box(x0 - 8, y1, x1 + 8, y1 + near), ((x0 + x1) / 2, y1))]
        for side, probe, inner, ahead, mid in ends:
            if probe.area <= 0: continue
            state = 'FREE'
            disc = Point(mid).buffer(min(w, h) * 0.5 + 8)
            if rest.intersection(probe).area >= 0.3 * probe.area or rest.intersection(inner).area >= 0.9 * inner.area \
                    or U[k].intersection(disc).area > 1.25 * g.intersection(disc).area:
                state = 'joined'
            elif U['B'].intersects(inner.buffer(0.1)):
                state = 'box'
            elif U['C'].intersects(inner.buffer(0.1)):
                state = 'contact'
            notes = []
            edge = inner.intersection(probe.buffer(0.5)).buffer(0.5)
            for kk, name in ((other, 'diffusion' if other == 'D' else 'poly'), ('B', 'box'), ('C', 'contact')):
                for o in lay[kk]:
                    if o.geom.intersects(ahead):
                        notes.append('%s %d px (%s)' % (name, round(o.geom.distance(edge)), src(o).replace('trace/', '')))
            overhang = False
            if state == 'FREE' and k == 'P':
                # the ordinary end of a gate: a diffusion the poly itself crosses lies 12 px or less behind the end
                behind = inner.buffer(12).intersection(g)
                for o in lay['D']:
                    if o.geom.intersection(g).area > 20 and o.geom.distance(edge) <= 12 and not o.geom.intersects(ahead.difference(g.buffer(9))):
                        overhang = True
            if state == 'FREE' and overhang: n_over += 1
            elif state == 'FREE': n_free += 1
            elif state == 'joined': n_join += 1
            else: n_tied += 1
            if state == 'FREE' and not overhang or showall:
                out.append((k, mid[1], mid[0], '%s end %s at %d,%d  %s%s  %s  [%s]%s' % (
                    k, side, round(mid[0]), round(mid[1]), state, ' (gate overhang)' if overhang else '',
                    '%dx%d' % (round(w), round(h)), src(it),
                    ''.join('\n      near: ' + t for t in sorted(set(notes))))))
for k, y, x, line in sorted(out):
    print(line)
print('window %d,%d:%d,%d: FREE %d, gate overhangs %d, joined %d, in a box or contact %d; polygons skipped %d'
      % (X0, Y0, X1, Y1, n_free, n_over, n_join, n_tied, n_skip))
