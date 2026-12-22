#!/usr/bin/env python3
"""Poly or diffusion rows crossing a metal bus field that no package draws (text).

usage: bw_prows.py X0 X1 STEP Y0 Y1 [--min 8] [--all]

Down each column x = X0, X0+STEP, ... (y Y0-Y1), every pixel is classed as "something under
or between the metals" by the test that fits what lies above it:

  under metal (chip 2's metal shot red > 177 and green > 128): the clean shot's green minus
      blue > 25 (poly is salmon, about 218/161/117, and diffusion tan, about 206/170/134;
      field under metal is pink, about 183/113/124);
  in the open: both metal shots red minus green > 35, and chip 2's blue < 68 (open poly is
      orange, 151-162/98-119/47-60 in chip 2, against ground 156/134/87).

Calibrated on the row y 7486-7508 at x 11112 (under metal) and x 11140 (open), 2026-12-22.
Runs of --min px or more whose centre no package's poly or diffusion item covers are printed
(with --all the drawn ones too), then a summary by y of the undrawn runs that two or more
columns share (a row; a hit on one column is a blemish, a metal's edge or a diagonal).
Limits: an open diffusion is not found (it is not orange); nor anything in the dark edge
lines of a metal; the clean shot's colours drift (tracing guide, trap 1), so read a known
row of the same field with --all first. Every hit is a place to look at.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import Point

a = sys.argv[1:]
mn = 8
if '--min' in a:
    i = a.index('--min'); mn = int(a[i + 1]); del a[i:i + 2]
show_all = '--all' in a
if show_all: a.remove('--all')
x0, x1, step, y0, y1 = (int(v) for v in a[:5])
m2 = np.load('cache/metal.npy', mmap_mode='r')
m1 = np.load('cache/metal1.npy', mmap_mode='r')
cb = np.load('cache/acid1b.npy', mmap_mode='r')
tr = tracelib.Trace()
items = [it for it in tr.query(x0 - 5, y0, x1 + 5, y1) if it.layer in ('P', 'D')]
hits = []
tot = 0
for x in range(x0, x1 + 1, step):
    def col(m):
        return np.median(np.asarray(m[y0:y1, x - 1:x + 2, :3], dtype=float), axis=1)
    A, B, C = col(m2), col(m1), col(cb)
    metal = (A[:, 0] > 177) & (A[:, 1] > 128)
    under = metal & (C[:, 1] - C[:, 2] > 25)
    opn = (~metal) & (A[:, 0] - A[:, 1] > 35) & (A[:, 2] < 68) & (B[:, 0] - B[:, 1] > 35)
    t = under | opn
    s = None
    for i, v in enumerate(list(t) + [False]):
        if v and s is None:
            s = i
        elif not v and s is not None:
            if i - s >= mn:
                mid = y0 + (s + i - 1) // 2
                who = [it for it in items if it.geom.contains(Point(x, mid))]
                tot += 1
                if not who:
                    hits.append((mid, x, i - s))
                    print('x %d  %d-%d  %d (%d)  UNDRAWN' % (x, y0 + s, y0 + i - 1, mid, i - s))
                elif show_all:
                    print('x %d  %d-%d  %d (%d)  %s%s:%s' % (x, y0 + s, y0 + i - 1, mid, i - s, '?' if who[0].uncertain else '',
                          who[0].layer, os.path.relpath(who[0].src.split(' <- ')[0], tracelib.ROOT)))
            s = None
print('%d runs on %d columns, %d undrawn' % (tot, len(range(x0, x1 + 1, step)), len(hits)))
hits.sort()
rows = []
for y, x, h in hits:
    if rows and y - rows[-1][-1][0] <= 6:
        rows[-1].append((y, x, h))
    else:
        rows.append([(y, x, h)])
for r in rows:
    xs = sorted(set(x for _, x, _ in r))
    if len(xs) >= 2:
        print('row y %d-%d: undrawn on %d columns, x %s' % (r[0][0], r[-1][0], len(xs), ' '.join(str(x) for x in xs)))
