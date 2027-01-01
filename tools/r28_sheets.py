#!/usr/bin/env python3
"""Re-read item R28: contact sheets of every place where a wire crosses from one block into another.

usage: .venv/bin/python tools/r28_sheets.py --count
       .venv/bin/python tools/r28_sheets.py --prefix P[,Q,...] [--out DIR]
       .venv/bin/python tools/r28_sheets.py --control [--out DIR]

The fault R28 looks for (trap 25): a wire is drawn to its region's edge because something is still
there beyond it, but it ends on a pad or in the open short of the edge, and what goes on is another
wire. Drawn so, the two are one net, and no check of the netlist can tell (tools/openports.py calls
the port `joined`). Only the photographs can: is it ONE wire for 100 px on either side of the port?

A place is a signal port of ports.d/ that tools/openports.py calls `joined`; the ports of one net on one
layer within 60 px of each other are one place. It is listed under one package only, the first by name
of those that list a port there, so the counts add up and no place is looked at twice.

--count      the number of places by package.
--prefix P   P's sheets, 16 places each, to DIR/P-1.png, ... (default cache/scratch/r28/), and the list
             that goes with them: number, package, net, layer, place, direction, the packages it joins.
             Several packages with commas share their sheets (the files are then named for the first).
--control    one sheet of 16 REAL ends, each shown as if the wire had been drawn 100 px too far: what
             the fault looks like. Look at it first. The places differ from run to run with --seed N.

A tile shows 240 px along the wire and 70 px across, the port in the middle, three shots one above the
other: chip 2's metal, chip 1's metal, chip 1's clean shot. A wire that runs north-south is turned a
quarter so that it runs left to right: LEFT IS NORTH there (the list says `v`). Cyan ticks at the left and
right edge: the drawn wire's two edges. Cyan tick at the top: the port. Red ticks at the top: where the
drawn straight piece ends, if it does inside the tile (a corner or a pad: compare with the trace). `?`
after the direction: no straight piece was found at the port; look there with tools/view.py --trace.

What counts as one wire: the two edge lines run through without a line across between them, in both
chips. A wire under a metal is read in the clean shot; a metal is dark for 14-55 px over a box and that is
no end (traps 22, 27). Any doubt: tools/view.py at 4x in the chip-2 shots, with and without --trace.

Limits: the sheets show diffusion, poly and metal alike but at 1.4x; a gap under about 10 px can hide in
an edge line. A port that is missing from ports.d/ is not here. An automatic version was tried
(2027-01-01): at a cut that flags a tenth of sound wires it caught 21 % of known metal ends and 36 % of poly's.
"""
import argparse
import collections
import os
import random
import sys

os.environ.pop('TRACE', None)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import cv2                                   # noqa: E402
import numpy as np                           # noqa: E402
from shapely.geometry import LineString, Point, box   # noqa: E402
from shapely.ops import nearest_points       # noqa: E402
import openports                             # noqa: E402

SHOTS = ('metal', 'metal1', 'acid1b')
L, H, S, PER, COLS = 120, 35, 1.4, 16, 4     # half length, half height (px), scale, tiles a sheet
Place = collections.namedtuple('Place', 'prefix name layer x y geom withs')


def chord(g, x, y, d, reach):
    """The piece of the line through (x,y) in direction d that lies in g and holds the point."""
    c = g.intersection(LineString([(x - d[0] * reach, y - d[1] * reach), (x + d[0] * reach, y + d[1] * reach)]))
    for s in getattr(c, 'geoms', [c]):
        if s.geom_type == 'LineString' and s.distance(Point(x, y)) < 1:
            return s
    return None


def axis(g, x, y):
    """(direction, centre x, centre y, width, lo, hi) of the straight piece at the point, or None."""
    q = nearest_points(g, Point(x, y))[0]
    for c in (g, g.buffer(-4)):
        if c.is_empty:
            continue
        q = nearest_points(c, Point(x, y))[0]
        h, v = chord(g, q.x, q.y, (1, 0), 400), chord(g, q.x, q.y, (0, 1), 400)
        if h is None or v is None or max(h.length, v.length) < 1.5 * min(h.length, v.length):
            continue
        if h.length > v.length:
            return (1, 0), x, v.centroid.y, v.length, h.bounds[0], h.bounds[2]
        return (0, 1), h.centroid.x, y, h.length, v.bounds[1], v.bounds[3]
    return None


def places(res):
    """One Place for each group of ports (one net, one layer, within 60 px)."""
    nl, groups = res['nl'], collections.defaultdict(list)
    for r in res['rows']:
        if r.cls == 'joined':
            groups[(r.node.id, r.port.layer)].append(r)
    out = []
    for (nid, layer), rows in groups.items():
        rows = sorted(rows, key=lambda r: (r.port.prefix, r.port.at))
        while rows:
            group, rest = [rows.pop(0)], rows
            grown = True
            while grown:
                near = [r for r in rest if any(r.port.dist(q.port) <= 60 for q in group)]
                rest = [r for r in rest if r not in near]
                group += near
                grown = bool(near)
            rows = rest
            p = min(group, key=lambda r: (r.port.prefix, r.port.at)).port
            geoms, tree = nl._trees[layer]
            at = Point(p.at)
            i = min(tree.query(at.buffer(80)), key=lambda i: geoms[i].distance(at))
            who = {r.port.prefix for r in group} | {w for r in group for w in r.near}
            out.append(Place(p.prefix, p.name, layer, p.at[0], p.at[1], geoms[i], sorted(who - {p.prefix})))
    return sorted(out, key=lambda p: (p.prefix, p.layer, p.y, p.x))


def tile(shots, n, label, d, cx, cy, width, lo, hi):
    rows, v = [], d == (0, 1)
    cx, cy = int(round(cx)), int(round(cy))
    hx, hy = (H, L) if v else (L, H)
    for a in shots:
        im = np.zeros((2 * hy, 2 * hx, 3), np.uint8)
        x0, y0 = max(0, cx - hx), max(0, cy - hy)
        src = np.asarray(a[y0:cy + hy, x0:cx + hx])
        oy, ox = y0 - (cy - hy), x0 - (cx - hx)
        im[oy:oy + src.shape[0], ox:ox + src.shape[1]] = src
        if v:
            im = im.transpose(1, 0, 2)
        im = cv2.resize(np.ascontiguousarray(im), None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
        h, w = im.shape[:2]
        for e in (-width / 2, width / 2):
            y = int((H + e) * S)
            cv2.line(im, (0, y), (7, y), (0, 255, 255), 1)
            cv2.line(im, (w - 8, y), (w - 1, y), (0, 255, 255), 1)
        cv2.line(im, (w // 2, 0), (w // 2, 6), (0, 255, 255), 1)
        for e in (lo, hi):
            t = int((e - (cy if v else cx) + L) * S)
            if 0 <= t < w:
                cv2.line(im, (t, 0), (t, 9), (255, 0, 0), 2)
        rows.append(im)
    head = np.zeros((16, rows[0].shape[1], 3), np.uint8)
    cv2.putText(head, '%d %s' % (n, label), (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
    t = np.vstack([head] + rows)
    t[:, -2:] = (255, 0, 255)
    return t


def sheets(tiles, stem):
    for k in range(0, len(tiles), PER):
        part = tiles[k:k + PER]
        part += [np.zeros_like(part[0])] * (-len(part) % COLS)
        im = np.vstack([np.hstack(part[i:i + COLS]) for i in range(0, len(part), COLS)])
        f = '%s-%d.png' % (stem, k // PER + 1)
        cv2.imwrite(f, im[:, :, ::-1])
        print('  %s  (%d-%d)' % (os.path.relpath(f, ROOT), k + 1, min(k + PER, len(tiles))))


def real_ends(nl, n, seed):
    """Drawn ends of straight thin pieces with none of their layer in the 110 px beyond: shown 100 px too far."""
    rnd, out = random.Random(seed), []
    for layer, want in (('M', n // 2), ('P', n - n // 2)):
        geoms, tree = nl._trees[layer]
        items = [it.geom for it in nl.trace.items if it.layer == layer]
        rnd.shuffle(items)
        got = 0
        for g in items:
            x0, y0, x1, y1 = g.bounds
            w, h = x1 - x0, y1 - y0
            if g.area < 0.97 * w * h or min(w, h) > 30 or max(w, h) < 120:
                continue
            z = box(x1 + 1, y0, x1 + 110, y1) if w > h else box(x0, y1 + 1, x1, y1 + 110)
            if any(geoms[i].intersects(z) for i in tree.query(z)):
                continue
            d = (1, 0) if w > h else (0, 1)
            e = x1 if w > h else y1
            cx, cy = (e, (y0 + y1) / 2) if w > h else ((x0 + x1) / 2, e)
            out.append((layer, d, cx, cy, min(w, h)))
            got += 1
            if got == want:
                break
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--count', action='store_true')
    g.add_argument('--prefix')
    g.add_argument('--control', action='store_true')
    ap.add_argument('--out', default=os.path.join(ROOT, 'cache', 'scratch', 'r28'))
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    res = openports.analyse()
    if not a.count:
        os.makedirs(a.out, exist_ok=True)
        shots = [np.load(os.path.join(ROOT, 'cache', s + '.npy'), mmap_mode='r') for s in SHOTS]
    if a.control:
        tiles = []
        for n, (layer, d, cx, cy, w) in enumerate(real_ends(res['nl'], PER, a.seed), 1):
            print('%3d  %s %s  ends at %d,%d' % (n, layer, 'v' if d == (0, 1) else 'h', cx, cy))
            tiles.append(tile(shots, n, layer + ' real end', d, cx, cy, w, -1e9, 1e9))
        sheets(tiles, os.path.join(a.out, 'control'))
        return 0
    P = places(res)
    if a.count:
        c = collections.Counter(p.prefix for p in P)
        lay = collections.Counter(p.layer for p in P)
        for k in sorted(c, key=lambda k: (-c[k], k)):
            print('%4d  %s' % (c[k], k))
        print('%d places (%s) in %d packages: %d sheets of %d' % (
            len(P), ', '.join('%s %d' % x for x in sorted(lay.items())), len(c), -(-len(P) // PER), PER))
        return 0
    want = a.prefix.split(',')
    mine = [p for w in want for p in P if p.prefix == w]
    for w in want:
        if not any(p.prefix == w for p in mine):
            print('no place is listed under %s (its ports may be listed under the package they join: --count)' % w)
    if not mine:
        return 1
    tiles = []
    for n, p in enumerate(mine, 1):
        ax = axis(p.geom, p.x, p.y)
        d, cx, cy, w, lo, hi = ax or ((1, 0), p.x, p.y, 20, -1e9, 1e9)
        way = ('v' if d == (0, 1) else 'h') + ('' if ax else '?')
        print('%3d  %-8s %-22s %s %-2s %5d,%-5d  with %s' % (n, p.prefix, p.name, p.layer, way, p.x, p.y, ','.join(p.withs)))
        tiles.append(tile(shots, n, '%s %s %s' % (p.name[:24], p.layer, way), d, cx, cy, w, lo, hi))
    sheets(tiles, os.path.join(a.out, want[0]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
