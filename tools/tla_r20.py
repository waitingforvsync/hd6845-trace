#!/usr/bin/env python3
"""Re-read item R20, kind (2), for one trace file: every contact with the nearest buried-contact
box, the ring in both metal shots and the hole in the three stripped shots (text).

usage: .venv/bin/python tools/tla_r20.py NAME [--near N] [--all]
       .venv/bin/python tools/tla_r20.py --pt X,Y [X,Y ...]

Every trace file is loaded (TRACE is ignored). For each `C` of trace/NAME.txt (copies of cells
included), one line:
  centre; what it lands on (P, D, B: the smallest item under the centre); the narrowest metal
  drawn over it; `box D` = the distance in px from the contact's rectangle to the nearest `B` of
  any file (0: they overlap), with that box's extent;
  m2, m1: chip 2's and chip 1's metal shot, the bright patch (red over 150) enclosed by dark
  (red under 110) nearest the centre within 28 px, as area and offset from the drawn centre, or
  `none` (the measure of tools/padring_hole.py);
  for the clean shot (b), chip 1's fringed stripped shot (a1) and chip 2's stripped shot (a2):
  the lowest red minus green of a 5 x 5 mean within 10 px of the centre, its offset, and the
  median of the window (the measure of tools/trunks_holes.py). On a poly pad a hole is green or
  neutral (under about 15) in poly that is red over green by 40 or more; on diffusion a contact
  shows pits or a pitted box, and these three numbers do not decide (read a view).
Without --all only the contacts within --near px (default 30) of a box are printed: R20's kind
(2), a contact on a metal over or beside a box, which a bright centre alone does not show
(tracing guide, traps 26, 27). --pt reads the same five measures at any points (controls: a
box with a metal passing over and no contact). The tool classes nothing: each line is read
against a control, and the place is looked at.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import numpy as np
from scipy import ndimage as ndi
import tracelib
from shapely.geometry import Point

ROOT = tracelib.ROOT


def ld(n):
    for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
        f = os.path.join(ROOT, f)
        if os.path.exists(f):
            return np.load(f, mmap_mode='r')


A = {n: ld(n) for n in ('metal', 'metal1', 'acid1b', 'acid1', 'acid')}


def width(g):
    a, q = g.area, g.length
    d = q * q - 16 * a
    return (q - math.sqrt(d)) / 4 if d > 0 else math.sqrt(a)


def ring(nm, cx, cy, r=28):
    w = np.asarray(A[nm][cy - r:cy + r + 1, cx - r:cx + r + 1, 0], dtype=float)
    dark = w < 110
    holes = ndi.binary_fill_holes(dark) & ~dark & (w > 150)
    lab, n = ndi.label(holes)
    best = None
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < 25:
            continue
        d = abs(xs.mean() - r) + abs(ys.mean() - r)
        if best is None or d < best[0]:
            best = (d, len(ys), xs.mean() - r, ys.mean() - r)
    return '%3d@%+3.0f,%+3.0f' % best[1:] if best else '   none   '


def hole(nm, x, y, r=10):
    w = np.asarray(A[nm][y - r - 2:y + r + 3, x - r - 2:x + r + 3, :3], float)
    d = w[:, :, 0] - w[:, :, 1]
    k = np.ones(5) / 5
    d = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 0, d)
    d = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 1, d)
    j = np.unravel_index(np.argmin(d), d.shape)
    return '%4d@%+3d,%+3d/%3d' % (d[j], j[1] - r, j[0] - r, np.median(d))


def photo(x, y):
    return 'm2 %s m1 %s | b %s a1 %s a2 %s' % (
        ring('metal', x, y), ring('metal1', x, y), hole('acid1b', x, y), hole('acid1', x, y), hole('acid', x, y))


def main():
    a = sys.argv[1:]
    if '--pt' in a:
        for p in a[a.index('--pt') + 1:]:
            x, y = map(int, p.split(','))
            print('%5d,%5d  %s' % (x, y, photo(x, y)))
        return
    near, every = 30.0, '--all' in a
    if every:
        a.remove('--all')
    if '--near' in a:
        i = a.index('--near')
        near = float(a[i + 1])
        del a[i:i + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    own = os.path.join('trace', a[0] + '.txt')
    t = tracelib.Trace()
    n = k = 0
    for it in t.by_layer('C'):
        s = it.src.split(' <- ')[0]
        if os.path.relpath(s, ROOT).split(':')[0] != own:
            continue
        n += 1
        c = it.geom.centroid
        x, y = int(round(c.x)), int(round(c.y))
        p = Point(c.x, c.y)
        land, ms = [], []
        for o in t.query(c.x - 1, c.y - 1, c.x + 1, c.y + 1):
            if not o.geom.contains(p):
                continue
            if o.layer in ('P', 'D', 'B'):
                land.append((o.geom.area, o.layer + ('?' if o.uncertain else '')))
            elif o.layer == 'M':
                ms.append(width(o.geom))
        best = None
        for o in t.query(c.x - 120, c.y - 120, c.x + 120, c.y + 120):
            if o.layer == 'B':
                d = o.geom.distance(it.geom)
                if best is None or d < best[0]:
                    best = (d, o)
        if not every and (best is None or best[0] > near):
            continue
        k += 1
        bx = '-'
        if best:
            b = best[1].geom.bounds
            bx = '%3.0f (%d-%d x %d-%d%s)' % (best[0], b[0], b[2], b[1], b[3], ' ?' if best[1].uncertain else '')
        print('%5d,%5d on %-2s metal %-3s box %-34s %s  %s' % (
            x, y, min(land)[1] if land else '-', '%.0f' % min(ms) if ms else '-', bx, photo(x, y),
            os.path.relpath(s, ROOT).split(':')[1].split()[0]))
    print('%d contacts in %s, %d printed' % (n, own, k))


if __name__ == '__main__':
    main()
