#!/usr/bin/env python3
"""Rows crossing under a wide metal, column by column: do they keep their tracks? (text)

usage: bw_rail.py h X0 X1 Y0 Y1 [--step 4] [--thr 32] [--min 6] [--open] [--who]
                                              rows (along x) under a vertical metal x X0-X1
       bw_rail.py v Y0 Y1 X0 X1 [...]         columns (along y) under a horizontal metal y Y0-Y1

For tracing guide trap 10 / re-read item R74 (a row may step exactly one track under a rail,
so that a straight drawing fits on both sides). On each cut across the rows inside the metal's
width (every --step px, median of 3 px) the clean shot's green minus blue is read: poly under
metal is salmon (about 218/161/117: +45), field pink (183/113/124: -11), field under the
middle of a wide metal grey-khaki (up to about +30). Each band of --min px or more above
--thr is printed as centre(width). Rows that go straight through give the same list of
centres on every cut; a row that steps shows centres moving from cut to cut, a band twice as
wide, or a band missing. Run it from 10 px outside the metal on each side, so the first and
last cuts are in the open or under the margin (where the test may find nothing: the open
colours are not salmon) and the rest under the metal.
--open tests for open poly instead (orange in both metal shots: red minus green > 35, chip
2's blue < 75), for cuts in the open; a cut partly under metal wants both runs. --who adds to
each band the file and line of the poly item (any package) that covers its centre, or
UNDRAWN: a count of the lines of a bundle against what is drawn.
Limits: it sees the clean shot only (chip 1); a diffusion under the metal reads as a band
too; two bands closer than 3 px merge.
"""
import os, sys
import numpy as np

a = sys.argv[1:]
opn = '--open' in a
if opn: a.remove('--open')
who = '--who' in a
if who: a.remove('--who')
opt = {'--step': 4, '--thr': 32, '--min': 6}
for k in list(opt):
    if k in a:
        i = a.index(k); opt[k] = int(a[i + 1]); del a[i:i + 2]
d = a[0]
p0, p1, q0, q1 = (int(v) for v in a[1:5])      # h: x0 x1 y0 y1 ; v: y0 y1 x0 x1
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cb = np.load(os.path.join(R, 'cache', 'acid1b.npy'), mmap_mode='r')
m2 = np.load(os.path.join(R, 'cache', 'metal.npy'), mmap_mode='r')
m1 = np.load(os.path.join(R, 'cache', 'metal1.npy'), mmap_mode='r')
items = []
if who:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    os.environ.pop('TRACE', None)
    import tracelib
    from shapely.geometry import Point
    tr = tracelib.Trace()
    if d == 'h': items = tr.query(p0 - 5, q0, p1 + 5, q1)
    else: items = tr.query(q0, p0 - 5, q1, p1 + 5)
    items = [it for it in items if it.layer == 'P']
for c in range(p0, p1 + 1, opt['--step']):
    if d == 'h':
        C = np.median(np.asarray(cb[q0:q1, c - 1:c + 2, :3], dtype=float), axis=1)
        A = np.median(np.asarray(m2[q0:q1, c - 1:c + 2, :3], dtype=float), axis=1)
        B = np.median(np.asarray(m1[q0:q1, c - 1:c + 2, :3], dtype=float), axis=1)
    else:
        C = np.median(np.asarray(cb[c - 1:c + 2, q0:q1, :3], dtype=float), axis=0)
        A = np.median(np.asarray(m2[c - 1:c + 2, q0:q1, :3], dtype=float), axis=0)
        B = np.median(np.asarray(m1[c - 1:c + 2, q0:q1, :3], dtype=float), axis=0)
    t = (C[:, 1] - C[:, 2]) > opt['--thr']
    if opn:
        t = (A[:, 0] - A[:, 1] > 35) & (A[:, 2] < 75) & (B[:, 0] - B[:, 1] > 35)
    met = int(((A[:, 0] > 177) & (A[:, 1] > 128)).mean() * 100)
    out = []
    s = None
    for i, v in enumerate(list(t) + [False]):
        if v and s is None:
            s = i
        elif not v and s is not None:
            if i - s >= opt['--min']:
                mid = q0 + (s + i - 1) // 2
                w = ''
                if who:
                    pt = Point(c, mid) if d == 'h' else Point(mid, c)
                    hit = [it for it in items if it.geom.contains(pt)]
                    w = ':' + ('%s%s' % ('?' if hit[0].uncertain else '', os.path.basename(hit[0].src.split(' <- ')[0]).replace('.txt', '')) if hit else 'UNDRAWN')
                out.append('%d(%d)%s' % (mid, i - s, w))
            s = None
    print('%s %d  metal %3d%%  %s' % ('x' if d == 'h' else 'y', c, met, ' '.join(out)))
