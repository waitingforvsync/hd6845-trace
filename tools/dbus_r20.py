#!/usr/bin/env python3
"""Re-read item R20 for one trace file: its contacts by the metal over them, and the ends of its
thin metals (text).

usage: .venv/bin/python tools/dbus_r20.py contacts NAME [--thin W]
       .venv/bin/python tools/dbus_r20.py ends NAME [--thin W] [--min-len L]
       .venv/bin/python tools/r9c_body.py --file NAME --tracks | .venv/bin/python tools/dbus_r20.py under NAME

Every trace file is loaded (TRACE is ignored); NAME is as in trace/NAME.txt.

contacts: one line for each `C` of the file, every copy of a cell's included: its centre, its
  source line, what it lands on (P, D or B, the smallest item under the centre), and the width of
  every metal item of any file over its centre. The width of a path or rectangle is taken from its
  area A and perimeter Q as (Q - sqrt(Q*Q - 16*A)) / 4, which is exact for a path of constant
  width. The first column says `thin` when the narrowest metal over the contact is W px or less
  (default 22), `wide` otherwise, `none` when no metal is drawn over it. R20 is about the `thin`
  ones: each needs a bright centre in a ring in both metal shots, the metal widened into a pad,
  and a hole in the stripped shots (tools/padring_hole.py, tools/trunks_holes.py, and a view;
  tools/r9c_r20.py makes tiles).

ends: for each `M` item of the file not wider than W and at least L long (default 40), its two
  end caps (the polygon's edges as long as the width; a rectangle's two short sides), and for
  each what the drawing has there: a contact of any file within 25 px of the cap's midpoint, or
  another metal item of any file that touches the item within the width of the cap, or neither:
  `FREE END`. A free end is a claim that the metal stops on nothing, and a join is a claim about a
  corner or a T: both are read at the place (tracing guide, traps 12, 14, 30 and 32). The tool
  reads no photograph.

under: reads the lines of `tools/r9c_body.py --tracks` (the two-chip metal test along every thin
  metal piece of the file) and, for each stretch of 14 px or more without metal in both chips,
  prints what any file draws beneath the piece's centre line there: a contact (`C`: the stretch
  is a pad's ring), a buried-contact box (`B`), a poly item whose edge crosses or lies along the
  stretch (`P`), a diffusion (`D`). A stretch with a `C` within 22 px is counted as a pad and not
  printed without --all; a stretch with nothing drawn beneath is marked `NOTHING DRAWN`: a place
  to look at (a missed contact, a missed box, or something undrawn under the metal).

Limits: a path whose first or last segment is shorter than half its width has no clean cap and
is listed as `no cap found`; an item drawn as a polygon is skipped unless it is a rectangle.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import Point


def width(g):
    a, q = g.area, g.length
    d = q * q - 16 * a
    return (q - math.sqrt(d)) / 4 if d > 0 else math.sqrt(a)


def src(it):
    return os.path.relpath(it.src.split(' <- ')[0], tracelib.ROOT) + (' (copy)' if ' <- ' in it.src else '')


def mine(it, own):
    s = it.src.split(' <- ')[0]
    return os.path.relpath(s, tracelib.ROOT).split(':')[0] == own


def main():
    a = sys.argv[1:]
    thin, minlen = 22.0, 40.0
    for k in ('--thin', '--min-len'):
        if k in a:
            i = a.index(k)
            v = float(a[i + 1])
            del a[i:i + 2]
            if k == '--thin':
                thin = v
            else:
                minlen = v
    every = '--all' in a
    if every:
        a.remove('--all')
    if len(a) != 2 or a[0] not in ('contacts', 'ends', 'under'):
        sys.exit(__doc__)
    mode, name = a
    own = os.path.join('trace', name + '.txt')
    t = tracelib.Trace()
    if mode == 'under':
        import re
        from shapely.geometry import LineString
        tot = pads = bare = 0
        for line in sys.stdin:
            m = re.match(r'line (\d+): ([vh]) (\d+) (\d+) (\d+) \| no metal in both, 14 px or more: ([^|]*)\|', line)
            if not m:
                continue
            ln, d, c, lo, hi = m[1], m[2], int(m[3]), int(m[4]), int(m[5])
            for s0, s1 in re.findall(r'(\d+)-(\d+)\(\d+\)', m[6]):
                s0, s1 = int(s0), int(s1)
                seg = LineString([(c, s0), (c, s1)] if d == 'v' else [(s0, c), (s1, c)])
                pad = seg.buffer(22)
                got, ispad = {}, False
                for o in t.query(*pad.bounds):
                    if o.layer == 'C' and o.geom.intersects(pad):
                        ispad = True
                        q = o.geom.centroid
                        got['C %d,%d' % (round(q.x), round(q.y))] = 1
                    elif o.layer in ('B', 'P', 'D') and o.geom.intersects(seg):
                        b = o.geom.bounds
                        got['%s%s %d-%d x %d-%d' % (o.layer, '?' if o.uncertain else '', b[0], b[2], b[1], b[3])] = 1
                tot += 1
                pads += ispad
                bare += not got
                if every or not ispad:
                    print('line %s %s %d, %d-%d (%d px): %s' % (
                        ln, d, c, s0, s1, s1 - s0 + 1,
                        '; '.join(sorted(got)) or 'NOTHING DRAWN'))
        print('%d stretches: %d at a contact, %d with nothing drawn beneath' % (tot, pads, bare))
        return
    if mode == 'contacts':
        n = {'thin': 0, 'wide': 0, 'none': 0}
        for it in t.by_layer('C'):
            if not mine(it, own):
                continue
            c = it.geom.centroid
            p = Point(c.x, c.y)
            land, ms = [], []
            for o in t.query(c.x - 1, c.y - 1, c.x + 1, c.y + 1):
                if not o.geom.contains(p):
                    continue
                if o.layer in ('P', 'D', 'B'):
                    land.append((o.geom.area, o.layer + ('?' if o.uncertain else '')))
                elif o.layer == 'M':
                    ms.append((width(o.geom), '?' if o.uncertain else ''))
            ms.sort()
            kind = 'none' if not ms else ('thin' if ms[0][0] <= thin else 'wide')
            n[kind] += 1
            print('%-4s %s%d,%d  on %-2s  metal %s  %s' % (
                kind, '?' if it.uncertain else '', round(c.x), round(c.y),
                min(land)[1] if land else '-',
                ' '.join('%.0f%s' % m for m in ms) or '-', src(it)))
        print('%d contacts in %s: %d thin, %d wide, %d with no metal drawn over them' % (
            sum(n.values()), own, n['thin'], n['wide'], n['none']))
        return
    cons = t.by_layer('C')
    k = free = 0
    for it in t.by_layer('M'):
        if not mine(it, own):
            continue
        g = it.geom
        w = width(g)
        if w > thin or g.area / w < minlen:
            continue
        xy = list(g.exterior.coords)
        caps = []
        for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
            if abs(math.hypot(x1 - x0, y1 - y0) - w) < 0.6:
                caps.append(((x0 + x1) / 2, (y0 + y1) / 2))
        k += 1
        b = g.bounds
        print('%sM %s  w %.0f  length %.0f  %d-%d x %d-%d' % (
            ('?' if it.uncertain else ''), src(it), w, g.area / w, b[0], b[2], b[1], b[3]))
        if len(caps) != 2:
            print('    no cap found (%d edges as long as the width)' % len(caps))
            continue
        for cx, cy in caps:
            what = []
            for c in cons:
                q = c.geom.centroid
                if math.hypot(q.x - cx, q.y - cy) <= 25 and c.geom.intersects(g):
                    what.append('contact %d,%d (%s)' % (round(q.x), round(q.y), src(c)))
            near = Point(cx, cy).buffer(w)
            for o in t.query(cx - w, cy - w, cx + w, cy + w):
                if o.layer == 'M' and o is not it and o.geom.intersects(g) and o.geom.intersects(near):
                    what.append('metal w %.0f %s' % (width(o.geom), src(o)))
            if not what:
                free += 1
            print('    end %d,%d: %s' % (round(cx), round(cy), '; '.join(what) or 'FREE END'))
    print('%d thin metal items in %s, %d free ends' % (k, own, free))


if __name__ == '__main__':
    main()
