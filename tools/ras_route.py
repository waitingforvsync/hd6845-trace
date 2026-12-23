#!/usr/bin/env python3
"""Every metal path of one trace file, segment by segment, against both metal shots (text).

usage: ras_route.py NAME [--line N[,N...]] [--pad 45]     (NAME as in trace/NAME.txt; run from the root)

Written for re-read item R11 (trap 16: a route taken from tools/follow.py may have jumped from a
pad to a line that passes it, or run on past a pad). For each `M` path of trace/NAME.txt outside
its cells it prints

  the path's points;
  per segment: the stretches of 8 px or more along the drawn centre line where NEITHER metal shot
    passes the follower's metal test (median red > 177 and green > 128 across 7 px), with 8 px
    trimmed at each end of the segment (a corner's own edge lines), and where the metal's body
    lies across the track at the segment's middle in each chip (the bright run nearest the drawn
    centre: its two edges and its centre's offset from the drawn line, or "no body");
  per path: every contact of any package within --pad px of the path's centre line that the path
    does not touch ("passes C ..."), with the nearest point of the path: trap 16's shape;
  per corner and end: every contact of any package (all trace files are loaded) whose centre is
    within --pad px, with the file and line that draws it and whether this path covers it.

A dark stretch of 8-24 px is usually the ring of a contact or an edge underneath; 25 px or more is
a break or a place where the metal is dim over poly (traps 19, 27): look at each. A corner or end
with a contact near it that the path does not cover is trap 16's shape. An aid: "none" proves
little for a thin dim metal, and a diagonal is sampled along its drawn line only.
"""
import argparse
import math
import os
import re
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import tracelib  # noqa: E402

ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')


def passes(arr, x, y, dx, dy, half=3):
    """follower's metal test at (x,y) across the direction (dx,dy) of travel"""
    nx, ny = -dy, dx
    px = [arr[int(round(y + k * ny)), int(round(x + k * nx)), :3] for k in range(-half, half + 1)]
    px = np.asarray(px, dtype=float)
    return np.median(px[:, 0]) > 177 and np.median(px[:, 1]) > 128


def body(arr, x, y, dx, dy, reach=16):
    """the bright run across the track nearest the drawn centre: (lo, hi) offsets, or None"""
    nx, ny = -dy, dx
    ok = []
    for k in range(-reach, reach + 1):
        p = np.asarray(arr[int(round(y + k * ny)) - 1:int(round(y + k * ny)) + 2,
                           int(round(x + k * nx)) - 1:int(round(x + k * nx)) + 2, :3], dtype=float)
        if abs(dx) > 0.5 and abs(dy) < 0.5:      # average along the travel direction
            p = np.asarray(arr[int(round(y + k * ny)), int(round(x)) - 3:int(round(x)) + 4, :3], dtype=float)
        elif abs(dy) > 0.5 and abs(dx) < 0.5:
            p = np.asarray(arr[int(round(y)) - 3:int(round(y)) + 4, int(round(x + k * nx)), :3], dtype=float)
        p = p.reshape(-1, 3)
        ok.append(np.median(p[:, 0]) > 177 and np.median(p[:, 1]) > 128)
    best = None
    s = None
    for i, v in enumerate(ok + [False]):
        if v and s is None:
            s = i
        if not v and s is not None:
            lo, hi = s - reach, i - 1 - reach
            d = 0 if lo <= 0 <= hi else min(abs(lo), abs(hi))
            if best is None or d < best[0]:
                best = (d, lo, hi)
            s = None
    return None if best is None else (best[1], best[2])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--line', default='')
    ap.add_argument('--pad', type=float, default=45)
    a = ap.parse_args()
    only = {int(v) for v in a.line.split(',') if v}
    M2, M1 = ld('metal.npy'), ld('metal1.npy')
    os.environ.pop('TRACE', None)
    tr = tracelib.load()
    contacts = [it for it in tr.items if it.layer == 'C']
    path = os.path.join(ROOT, 'trace', a.name + '.txt')
    incell = False
    for n, raw in enumerate(open(path), 1):
        line = raw.split('#')[0].strip()
        if line.startswith('@cell'):
            incell = True
        if line.startswith('@end'):
            incell = False
        if incell or not re.match(r'^\??M\s', line) or (only and n not in only):
            continue
        toks = [t for t in line.split()[1:] if '=' not in t]
        if len(toks) == 1 and ':' in toks[0]:
            continue
        pts = tracelib._points(toks, f'{a.name}:{n}')
        print(f'--- {a.name}.txt:{n}  {line}')
        mine = [it for it in tr.items if it.layer == 'M' and it.src.endswith(f'{a.name}.txt:{n}')]
        geom = mine[0].geom if mine else None
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            if L < 1:
                continue
            dx, dy = (x1 - x0) / L, (y1 - y0) / L
            trim = 8 if L > 30 else 0
            dark = []
            s = None
            steps = int(L) - 2 * trim
            for i in range(steps + 1):
                t = trim + i
                x, y = x0 + dx * t, y0 + dy * t
                bad = not passes(M2, x, y, dx, dy) and not passes(M1, x, y, dx, dy)
                if bad and s is None:
                    s = t
                if (not bad or i == steps) and s is not None:
                    e = t if bad else t - 1
                    if e - s + 1 >= 8:
                        dark.append((x0 + dx * s, y0 + dy * s, x0 + dx * e, y0 + dy * e, e - s + 1))
                    s = None
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            bod = []
            for nm, arr in (('c2', M2), ('c1', M1)):
                b = body(arr, mx, my, dx, dy)
                bod.append(f'{nm} no body' if b is None else f'{nm} {b[0]:+d}..{b[1]:+d} (centre {(b[0] + b[1]) / 2:+.0f})')
            ds = ' '.join('%d,%d-%d,%d(%d)' % d for d in dark) or 'none'
            print(f'  seg {x0:.0f},{y0:.0f} > {x1:.0f},{y1:.0f}  len {L:.0f}  dark in both: {ds}   body at middle: {"; ".join(bod)}')
        if geom is not None:
            from shapely.geometry import LineString
            ln = LineString(pts)
            for c in contacts:
                cc = c.geom.centroid
                d = ln.distance(cc)
                if d <= a.pad and geom.intersection(c.geom).area == 0:
                    near_pt = ln.interpolate(ln.project(cc))
                    print(f'  passes C {cc.x:.0f},{cc.y:.0f} ({c.src.replace("trace/", "")}) at {d:.0f} px (nearest point of the path {near_pt.x:.0f},{near_pt.y:.0f})')
        for i, (x, y) in enumerate(pts):
            kind = 'end' if i in (0, len(pts) - 1) else 'corner'
            near = []
            for c in contacts:
                cc = c.geom.centroid
                d = math.hypot(cc.x - x, cc.y - y)
                if d <= a.pad:
                    cov = geom.intersection(c.geom).area / c.geom.area if geom is not None else 0
                    near.append(f'C {cc.x:.0f},{cc.y:.0f} ({c.src.replace("trace/", "")}) {d:.0f} px, path covers {cov:.0%}')
            if near or kind == 'end':
                print(f'  {kind} {x:.0f},{y:.0f}: ' + ('; '.join(near) if near else 'NO CONTACT within %d px' % a.pad))


main()
