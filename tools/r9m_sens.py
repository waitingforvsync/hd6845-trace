#!/usr/bin/env python3
"""R19 control: how much of the DRAWN open diffusion `tools/wl_open.py`'s rule classes as diffusion.

usage: .venv/bin/python tools/r9m_sens.py X0 Y0 X1 Y1

Same classes as `tools/wl_open.py` (imported from it). Over the open part (no metal within 9 px, not
an edge line) of every drawn D without P over it, 4 px inside the shape, prints the share classed
d, f and neither, and the number of drawn diffusion shapes' connected pieces of 150 px2 or more
with the share of pieces that have at least 80 px2 classed d (a piece the list "D-not-drawn" would
have shown, had it not been drawn). That is the control R19 asks for before an empty list is trusted.
"""
import os, sys
os.environ.pop('TRACE', None)
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view, tracelib
from wl_open import raster, grow, shrink

x0, y0, x1, y1 = [int(t) for t in sys.argv[1:5]]
w, h = x1 - x0, y1 - y0
me = cv2.blur(view.raw('metal', x0, y0, w, h).astype(np.float32), (3, 3))
ac = cv2.blur(view.raw('acid', x0, y0, w, h).astype(np.float32), (3, 3))
tr = tracelib.Trace()
items = tr.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
D = raster(items, 'D', x0, y0, w, h); P = raster(items, 'P', x0, y0, w, h); M = raster(items, 'M', x0, y0, w, h)
rgm = me[..., 0] - me[..., 1]
s = rgm + ac[..., 0] - ac[..., 1]
metal = grow(M, 9) | grow((me[..., 0] >= 185) & (me[..., 1] >= 150), 5)
dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
poly = (me[..., 2] < 73) & (rgm >= 30)
d = (s >= 42) & (rgm >= 30) & ~poly
f = (s <= 34) & ~poly
k = shrink(D & ~P, 4) & ~metal & ~dark
n = k.sum()
print('drawn open diffusion in %d-%d x %d-%d: %d px; classed d %d%%, f %d%%, neither or poly %d%%' % (
    x0, x1, y0, y1, n, 100 * (d & k).sum() // max(n, 1), 100 * (f & k).sum() // max(n, 1),
    100 - 100 * (d & k).sum() // max(n, 1) - 100 * (f & k).sum() // max(n, 1)))
cnt, lab, st, _ = cv2.connectedComponentsWithStats(k.astype(np.uint8), connectivity=8)
big = [i for i in range(1, cnt) if st[i, cv2.CC_STAT_AREA] >= 150]
hit = 0; miss = []
for i in big:
    q = (lab == i) & d
    c2, l2, s2, _ = cv2.connectedComponentsWithStats(q.astype(np.uint8), connectivity=8)
    if c2 > 1 and s2[1:, cv2.CC_STAT_AREA].max() >= 80:
        hit += 1
    else:
        miss.append('   x %d-%d y %d-%d  %d px2, d %d%%, acid R-G %d, metal R-G %d' % (
            x0 + st[i, 0], x0 + st[i, 0] + st[i, 2], y0 + st[i, 1], y0 + st[i, 1] + st[i, 3], st[i, 4],
            100 * q.sum() // st[i, 4], (ac[..., 0] - ac[..., 1])[lab == i].mean(), rgm[lab == i].mean()))
print('open pieces of 150 px2 or more: %d; with a d group of 80 px2 or more: %d; without:' % (len(big), hit))
print('\n'.join(miss))
