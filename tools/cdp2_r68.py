#!/usr/bin/env python3
"""Every drawn metal that crosses a row, against both metal shots there (text; re-read item R68).

usage: cdp2_r68.py X0 X1 Y [Y ...] [--half 2] [--file NAME] [--wide 90] [--raw]

For each row Y: every metal item of any trace file (or of trace/NAME.txt only) that crosses the
row between X0 and X1 as a line running north-south (its cut along the row is at most --wide px
long), with where it is drawn (x from-to along the row), and what the two metal shots have there:
the longest run of metal's yellow (red over 177 and green over 128, the follower's test) inside the
drawn span widened by 4 px, as  chip2 / chip1  "x from-to (length)", or "none" with the colour at
the drawn centre (means of 5 x 5 px: chip 2, chip 1, and chip 1's clean shot) and a class:
  orange  open poly (green under 128, blue under 62 in chip 2)
  ground  bare ground (red 120-176, blue 62 or more)
  dark    red under 120
(with a run: its length and the share of the drawn span that is yellow). A verdict follows: OK (in
both chips a run of 5 px or more that is centred within 6 px of the drawn centre, or yellow on half
the span or more: a wide rail's yellow is broken by grain and by what lies beneath), OFF (a run in
both, but off centre and under half the span in one), ONE (a run in one chip only), NO (neither).
Then the runs of yellow in both shots that no drawn metal covers (as tools/busl_mdrawn.py).

Read a row that lies ON a poly line of a channel (bare poly is orange, so a metal that is not
there shows as "orange") and one between two lines (bare ground). A thin metal over a poly edge or
a box fails the test (tracing guide, trap 19): "NO" is a place to look at, not a finding.
--raw prints the per-pixel classes along the widened span (M yellow, o orange, g ground, d dark,
. other), chip 2 over chip 1.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import LineString

a = sys.argv[1:]
half = 2; only = None; wide = 90; raw = False
if '--half' in a:
    i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
if '--file' in a:
    i = a.index('--file'); only = a[i + 1]; del a[i:i + 2]
if '--wide' in a:
    i = a.index('--wide'); wide = int(a[i + 1]); del a[i:i + 2]
if '--raw' in a:
    raw = True; a.remove('--raw')
x0, x1 = int(a[0]), int(a[1])
ys = [int(v) for v in a[2:]]
m2 = np.load('cache/metal.npy', mmap_mode='r')
m1 = np.load('cache/metal1.npy', mmap_mode='r')
cl = np.load('cache/acid1b_aligned.npy', mmap_mode='r') if os.path.exists('cache/acid1b_aligned.npy') \
    else np.load('cache/acid1b.npy', mmap_mode='r')
tr = tracelib.Trace()


def rowmed(m, y, xa, xb):
    return np.median(np.asarray(m[y - half:y + half + 1, xa:xb, :3], dtype=float), axis=0)


def classes(w):
    out = []
    for r, g, b in w:
        if r > 177 and g > 128: out.append('M')
        elif r < 120: out.append('d')
        elif g < 128 and b < 62: out.append('o')
        elif b >= 62 and r <= 176: out.append('g')
        else: out.append('.')
    return ''.join(out)


def longest(s, ch='M'):
    best = (0, 0); st = None
    for i, c in enumerate(s + ' '):
        if c == ch and st is None: st = i
        elif c != ch and st is not None:
            if i - st > best[0]: best = (i - st, st)
            st = None
    return best


def mean5(m, x, y):
    return np.asarray(m[y - 2:y + 3, x - 2:x + 3, :3], dtype=float).reshape(-1, 3).mean(axis=0)


def src(it):
    return '%s%s' % ('?' if it.uncertain else '', os.path.relpath(it.src.split(' <- ')[0], tracelib.ROOT))


for y in ys:
    print('== row y %d, x %d-%d' % (y, x0, x1))
    items = [it for it in tr.query(x0, y - 1, x1, y + 1) if it.layer == 'M']
    if only:
        items = [it for it in items if ('trace/%s.txt' % only) in it.src]
    line = LineString([(x0, y), (x1, y)])
    spans = []
    for it in items:
        g = it.geom.intersection(line)
        if g.is_empty: continue
        for part in getattr(g, 'geoms', [g]):
            if part.is_empty or part.length < 1: continue
            xa, _, xb, _ = part.bounds
            if xb - xa > wide: continue
            spans.append((int(round(xa)), int(round(xb)), it))
    spans.sort(key=lambda s: s[0])
    covered = np.zeros(x1 - x0 + 1, bool)
    for xa, xb, it in spans:
        covered[max(0, xa - x0):xb - x0 + 1] = True
        wa, wb = xa - 4, xb + 5
        c2 = classes(rowmed(m2, y, wa, wb)); c1 = classes(rowmed(m1, y, wa, wb))
        res = []; good = []; none = 0
        for c in (c2, c1):
            n, st = longest(c)
            frac = c[4:-4].count('M') / max(1.0, len(c) - 8)
            if n >= 5:
                ctr = wa + st + (n - 1) / 2.0
                res.append('%d-%d (%d, %d%%)' % (wa + st, wa + st + n - 1, n, round(100 * frac)))
                good.append(frac >= 0.5 or abs(ctr - (xa + xb) / 2.0) <= 6)
            else:
                res.append('none'); good.append(False); none += 1
        cx = (xa + xb) // 2
        if none == 2: v = 'NO'
        elif none == 1: v = 'ONE'
        elif all(good): v = 'OK'
        else: v = 'OFF'
        extra = ''
        if v != 'OK':
            p2 = mean5(m2, cx, y); p1 = mean5(m1, cx, y); pc = mean5(cl, cx, y)
            k = classes([p2])[0]
            extra = '  centre %d: chip2 %d/%d/%d chip1 %d/%d/%d clean %d/%d/%d  %s' % (
                (cx,) + tuple(int(round(t)) for t in p2) + tuple(int(round(t)) for t in p1)
                + tuple(int(round(t)) for t in pc)
                + ({'M': 'yellow', 'o': 'orange', 'g': 'ground', 'd': 'dark', '.': 'other'}[k],))
        print('  x %d-%d (w %d)  %-22s  %s / %s  %s%s' % (xa, xb, xb - xa, src(it), res[0], res[1], v, extra))
        if raw:
            print('      %d: %s\n      %s  %s' % (wa, c2, ' ' * len(str(wa)), c1))
    t = np.array([c == 'M' for c in classes(rowmed(m2, y, x0, x1 + 1))]) & \
        np.array([c == 'M' for c in classes(rowmed(m1, y, x0, x1 + 1))])
    s = None; und = []
    for i, v in enumerate(list(t) + [False]):
        if v and s is None: s = i
        elif not v and s is not None:
            if i - s >= 6 and not covered[(s + i - 1) // 2]:
                und.append('%d-%d (%d)' % (x0 + s, x0 + i - 1, i - s))
            s = None
    print('  yellow in both shots and no drawn metal: %s' % (', '.join(und) if und else 'none'))
