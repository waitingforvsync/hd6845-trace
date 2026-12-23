#!/usr/bin/env python3
"""What the chip-2 shots show in the OPEN parts of a rectangle, against what the trace draws there.

usage: .venv/bin/python tools/wl_open.py X0 Y0 X1 Y1 [--min AREA] [--tol N] [--map STEP] [--cal]

Written for re-read item R16 in `wl` (2026-12-23): the gates and diffusions that lie in the open
(no metal above) were told from field in 2026-11-15 with `tools/classmap.py --open`. This tool
makes the same decision from the two chip-2 shots (`metal` and `acid`, the stripped shot as
aligned), where open poly is orange and open diffusion redder than open field, and lists every
place where it differs from the drawn geometry. It loads every trace file (TRACE is ignored).

Class of a pixel (3x3 mean), calibrated at x 11245, y 8150-8540 with `tools/px.py col`
(field 163-170/135-149/85-91 in the metal shot and red about equal to green in the stripped
shot; diffusion 160-179/126-139/77-97 and red over green by 7-37; poly 145-178/111-135/49-72):

  m  metal above: a drawn M item within 9 px, or the metal shot yellow (R >= 185, G >= 150)
  e  dark: an edge line (R < 135 in either shot)
  p  poly:      metal-shot blue < 73 and red minus green >= 30 there
  d  diffusion: s >= 42, where s = red minus green of the metal shot + of the stripped shot,
                and red minus green of the metal shot alone >= 30 (beside a wide rail the stripped
                shot is red over green by 20-30 on plain ground for 10-25 px, trap 40: the metal
                shot is not, 21-28 there against 34-44 on diffusion)
  f  field:     s <= 34
  ?  neither

The colours drift across the die: run with --cal first, which prints the mean colours of the
drawn diffusion, drawn poly and undrawn ground in the open part of the rectangle.

Output: connected groups (at least AREA px2, default 80) of
  D-not-drawn   the photos show diffusion further than --tol px (default 6) from any drawn D or P
  P-not-drawn   the photos show poly further than --tol px from any drawn P
  D-on-field    drawn D (no P over it) whose photo class is field, --tol px inside the drawn shape
  P-on-ground   drawn P whose photo class is field or diffusion, --tol px inside the drawn shape
--map STEP prints the class map itself, one character per STEP px, upper case where the trace
draws the same thing there (D on d, P on p), '.' for field with nothing drawn.

Limits: the 4 px next to an edge line class as field (or as poly, where the line is reddish)
on a diffusion's side too: a row of `f` or `p` one sample wide along an `e` band is the line's
shoulder, not a strip. Nothing under metal or within 9 px of it (the stripped shot has the metal's ghost there,
tracing guide, trap 40); a poly's own colour does not say what lies under it (trap 38), so a
channel is read from the diffusion on both flanks of the poly, which the map shows; edge lines
(6-8 px) separate everything, so strips narrower than about 14 px are not classed.
"""
import os
import sys
os.environ.pop('TRACE', None)
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
import tracelib


def raster(items, layer, x0, y0, w, h):
    m = np.zeros((h, w), np.uint8)
    for it in items:
        if it.layer != layer:
            continue
        g = it.geom
        polys = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
        for p in polys:
            if p.geom_type != 'Polygon':
                continue
            pts = np.array([[round(x - x0), round(y - y0)] for x, y in p.exterior.coords], np.int32)
            cv2.fillPoly(m, [pts], 1)
    return m.astype(bool)


def grow(m, n):
    if n <= 0:
        return m
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (2 * n + 1, 2 * n + 1))
    return cv2.dilate(m.astype(np.uint8), k).astype(bool)


def shrink(m, n):
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (2 * n + 1, 2 * n + 1))
    return cv2.erode(m.astype(np.uint8), k).astype(bool)


def main():
    a = sys.argv[1:]
    opt = {'--min': 80, '--tol': 6, '--map': 0}
    cal = '--cal' in a
    a = [t for t in a if t != '--cal']
    for k in list(opt):
        if k in a:
            i = a.index(k)
            opt[k] = int(a[i + 1])
            del a[i:i + 2]
    x0, y0, x1, y1 = [int(t) for t in a[:4]]
    w, h = x1 - x0, y1 - y0
    me = cv2.blur(view.raw('metal', x0, y0, w, h).astype(np.float32), (3, 3))
    ac = cv2.blur(view.raw('acid', x0, y0, w, h).astype(np.float32), (3, 3))
    tr = tracelib.Trace()
    items = tr.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    D = raster(items, 'D', x0, y0, w, h)
    P = raster(items, 'P', x0, y0, w, h)
    M = raster(items, 'M', x0, y0, w, h)
    rgm = me[..., 0] - me[..., 1]
    s = rgm + ac[..., 0] - ac[..., 1]
    yellow = (me[..., 0] >= 185) & (me[..., 1] >= 150)
    metal = grow(M, 9) | grow(yellow, 5)
    dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
    poly = (me[..., 2] < 73) & (rgm >= 30)
    cls = np.full((h, w), '?', '<U1')
    cls[s <= 34] = 'f'
    cls[(s >= 42) & (rgm >= 30)] = 'd'
    cls[poly] = 'p'
    cls[dark] = 'e'
    cls[metal] = 'm'
    if cal:
        op = ~metal & ~dark
        for name, sel in (('drawn D, no P', shrink(D & ~P, 4)), ('drawn P', shrink(P, 4)),
                          ('nothing drawn', shrink(~D & ~P, 8))):
            k = sel & op
            if k.sum() == 0:
                print('%-14s no open pixel' % name)
                continue
            print('%-14s %6d px  metal %3d %3d %3d   stripped %3d %3d %3d   s median %3d (10%% %3d, 90%% %3d)' % (
                name, k.sum(), *me[k].mean(0), *ac[k].mean(0), np.median(s[k]),
                np.percentile(s[k], 10), np.percentile(s[k], 90)))
    tol = opt['--tol']
    tests = (('D-not-drawn', (cls == 'd') & ~grow(D | P, tol)),
             ('P-not-drawn', (cls == 'p') & ~grow(P, tol)),
             ('D-on-field', (cls == 'f') & shrink(D & ~P, tol)),
             ('P-on-ground', ((cls == 'f') | (cls == 'd')) & shrink(P, tol)))
    n = 0
    for name, mk in tests:
        cnt, lab, st, _ = cv2.connectedComponentsWithStats(mk.astype(np.uint8), connectivity=8)
        for i in range(1, cnt):
            if st[i, cv2.CC_STAT_AREA] < opt['--min']:
                continue
            bx, by, bw, bh, ar = st[i]
            k = lab == i
            print('%-12s x %5d-%5d  y %5d-%5d  %5d px2   metal %3d %3d %3d  stripped %3d %3d %3d  s %3d' % (
                name, x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar,
                *me[k].mean(0), *ac[k].mean(0), s[k].mean()))
            n += 1
    opn = (cls != 'm').sum()
    print('%d groups of %d px2 or more; open (no metal within 9 px): %d%% of %d x %d' % (
        n, opt['--min'], 100 * opn // (w * h), w, h))
    st = opt['--map']
    if st:
        print('     x %d, one character per %d px; upper case: the trace draws it' % (x0, st))
        for yy in range(0, h, st):
            row = []
            for xx in range(0, w, st):
                c = cls[yy, xx]
                if c == 'd' and D[yy, xx] and not P[yy, xx]:
                    c = 'D'
                elif c == 'p' and P[yy, xx]:
                    c = 'P'
                elif c == 'f' and not D[yy, xx] and not P[yy, xx]:
                    c = '.'
                elif c == 'm':
                    c = ' '
                row.append(c)
            print('%5d %s' % (y0 + yy, ''.join(row)))


if __name__ == '__main__':
    main()
