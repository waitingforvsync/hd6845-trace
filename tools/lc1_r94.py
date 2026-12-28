#!/usr/bin/env python3
"""Poly ends that gate nothing and lie under or beside a thin metal (re-read item R94, trap 47).

usage: .venv/bin/python tools/lc1_r94.py ends X0 Y0 X1 Y1 [--near N] [--thin W] [--all]
       .venv/bin/python tools/lc1_r94.py cut  h|v  C A B  [--at P[,P...]] [--step S]

Run without TRACE (every trace file is loaded).

ends: the drawn poly of every file inside the rectangle is rasterised at 1 px and thinned to its
centre lines; each centre line's end where the poly is at most 30 px wide is a "poly end". Each is
classed by what is drawn at it:

    pad     a metal contact (C) within 14 px of the end, on the end's poly
    tie     a buried contact (B) within 14 px, on the end's poly
    gate    a drawn diffusion within 14 px: the end is the overhang of a gate that is drawn (with
            --all: the diffusion's distance and whether the end's own poly item crosses it)
    edge    the end lies within 3 px of the rectangle's edge (the poly goes on outside)
    free    none of these: the poly is drawn to end over field

and the "free" ends are listed with the poly's file and line and every thin metal (a metal item
whose mean width, 2 x area / perimeter, is at most --thin, default 30) within --near px (default
20) of the end, with that metal's distance and its file and line; --all lists the other classes
too. A free end with a thin metal beside it is trap 47's suspect: a strip of diffusion the metal
hides would make it a gate. The list is of the drawing, so a poly end that nobody drew is not in it,
and a spur of the thinning at the corner of a wide shape can appear as an end (look at each).

cut: the three shots that can show such a strip, along the centre line of a thin metal: `cut v C A B`
reads the column x = C from y = A to B, `cut h C A B` the row y = C from x = A to B, every --step px
(default 3), mean of 3 px across. Per sample: chip 1's clean shot R/G/B and its class (tan: diffusion
under metal, red 12-40 over green and blue under green; pink: field under metal, blue at or above
green minus 6 and red 45 or more over green; bright: red 230 or more, a channel under metal; else
'.'), and chip 2's stripped shot's red minus green. --at marks the rows (or columns) of the poly in
question with '<'. Read it against the same cut along the next thin metal over certain field and
over a certain diffusion; the classes are aids, the numbers decide (trap 1: the colours drift).
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ends(a):
    import cv2
    import tracelib
    from shapely.geometry import Point, box
    from shapely.strtree import STRtree
    from skimage.morphology import skeletonize
    x0, y0, x1, y1 = a.rect
    tr = tracelib.load()
    reg = box(x0 - 40, y0 - 40, x1 + 40, y1 + 40)
    items = [it for it in tr.items if it.geom.intersects(reg)]
    by = {L: [it for it in items if it.layer == L] for L in 'PDMCB'}
    W, H = x1 - x0 + 80, y1 - y0 + 80
    img = np.zeros((H, W), np.uint8)
    for it in by['P']:
        g = it.geom
        polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
        for p in polys:
            pts = np.array([[x - (x0 - 40), y - (y0 - 40)] for x, y in p.exterior.coords], np.int32)
            cv2.fillPoly(img, [pts], 1)
    dist = cv2.distanceTransform(img, cv2.DIST_L2, 5)
    sk = skeletonize(img.astype(bool))
    nb = cv2.filter2D(sk.astype(np.uint8), -1, np.ones((3, 3), np.float32)) - 1
    ys, xs = np.nonzero(sk & (nb == 1))
    trees = {L: (STRtree([it.geom for it in by[L]]) if by[L] else None) for L in 'PDMCB'}

    def near(L, pt, r):
        if trees[L] is None:
            return []
        b = pt.buffer(r)
        return [by[L][i] for i in trees[L].query(b) if by[L][i].geom.intersects(b)]

    out = []
    for yy, xx in zip(ys, xs):
        X, Y = xx + x0 - 40, yy + y0 - 40
        if not (x0 <= X <= x1 and y0 <= Y <= y1):
            continue
        if dist[yy, xx] > 15:
            continue
        # walk the centre line 12 px in from the end: the tip itself sits in the end's corner
        pt = Point(X, Y)
        ps = [it for it in by['P'] if it.geom.buffer(1).contains(pt)]
        # a contact or a box counts only if it lies on poly that touches the end's own poly item
        # (a rail's contact 25 px from a gate row's end is not that row's pad: review round 8)
        own = [q for q in by['P'] if any(q.geom.intersects(p.geom) for p in ps)]

        def onpoly(L):
            return [c for c in near(L, pt, 14 + dist[yy, xx]) if any(c.geom.intersects(q.geom) for q in own)]
        if onpoly('C'):
            k = 'pad'
        elif onpoly('B'):
            k = 'tie'
        elif near('D', pt, 14 + dist[yy, xx]):
            k = 'gate'
        elif min(X - x0, x1 - X, Y - y0, y1 - Y) <= 3:
            k = 'edge'
        else:
            k = 'free'
        ms = []
        for m in near('M', pt, a.near + dist[yy, xx]):
            w = 2 * m.geom.area / max(m.geom.length, 1)
            if w <= a.thin:
                ms.append((m.geom.distance(pt), w, m))
        out.append((k, X, Y, dist[yy, xx], ps, sorted(ms, key=lambda t: t[0])))
    n = {}
    for k, X, Y, d, ps, ms in sorted(out, key=lambda t: (t[0], t[2], t[1])):
        n[k] = n.get(k, 0) + 1
        if k != 'free' and not a.all:
            continue
        if k == 'free' and not ms and not a.all:
            n['free, no thin metal near'] = n.get('free, no thin metal near', 0) + 1
            continue
        extra = ''
        if k == 'gate':
            pt = Point(X, Y)
            dd, it = min(((it.geom.distance(pt), it) for it in near('D', pt, 14 + d)), key=lambda t: t[0])
            ch = any(p.geom.intersection(it.geom).area > 50 for p in ps)
            extra = f"  diffusion {dd:.0f} px away ({it.src}), {'crossed by this poly' if ch else 'NOT crossed by this poly'}"
        print(f"{k:5} {X},{Y}  half-width {d:.0f}  poly {', '.join(str(p.src) for p in ps[:2])}{extra}")
        for dd, w, m in ms:
            print(f"        thin metal {dd:.0f} px away, width {w:.0f}: {m.src}")
    print('counts:', ', '.join(f"{k} {v}" for k, v in sorted(n.items())))


def cut(a):
    A1 = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
    p2 = os.path.join(ROOT, 'cache', 'acid_aligned.npy')
    A2 = np.load(p2, mmap_mode='r')
    marks = set()
    for t in (a.at or '').split(','):
        if t:
            marks.add(int(t))
    print(f"{'x' if a.dir == 'h' else 'y':>6}  clean R/G/B      class   chip-2 stripped R-G")
    for p in range(a.a, a.b + 1, a.step):
        if a.dir == 'v':
            s1 = A1[p, a.c - 1:a.c + 2, :3].astype(float).mean(0)
            s2 = A2[p, a.c - 1:a.c + 2, :3].astype(float).mean(0)
        else:
            s1 = A1[a.c - 1:a.c + 2, p, :3].astype(float).mean(0)
            s2 = A2[a.c - 1:a.c + 2, p, :3].astype(float).mean(0)
        r, g, b = s1
        if r >= 230:
            c = 'bright'
        elif r - g >= 45 and b >= g - 6:
            c = 'pink'
        elif 12 <= r - g <= 40 and b < g:
            c = 'tan'
        else:
            c = '.'
        m = ' <' if any(abs(p - q) <= a.step // 2 for q in marks) else ''
        print(f"{p:6}  {r:3.0f}/{g:3.0f}/{b:3.0f}   {c:6}  {s2[0] - s2[1]:+4.0f}{m}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    e = sub.add_parser('ends')
    e.add_argument('rect', type=int, nargs=4)
    e.add_argument('--near', type=float, default=20)
    e.add_argument('--thin', type=float, default=30)
    e.add_argument('--all', action='store_true')
    c = sub.add_parser('cut')
    c.add_argument('dir', choices=['h', 'v'])
    c.add_argument('c', type=int)
    c.add_argument('a', type=int)
    c.add_argument('b', type=int)
    c.add_argument('--at', default='')
    c.add_argument('--step', type=int, default=3)
    a = ap.parse_args()
    (ends if a.cmd == 'ends' else cut)(a)


if __name__ == '__main__':
    main()
