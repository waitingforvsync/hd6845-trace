#!/usr/bin/env python3
"""R19 in the bottom-right input row (`inrow`): sort the `D-not-drawn` groups of `tools/wl_open.py`.

usage: .venv/bin/python tools/pads_r19.py X0 Y0 X1 Y1
       .venv/bin/python tools/pads_r19.py --cut h|v POS A B      one cut, printed sample by sample
       .venv/bin/python tools/pads_r19.py --sweep X0 Y0 X1 Y1 [--rg N] [--core K]   the looser scan, with its control

`tools/wl_open.py` lists as `D-not-drawn` every group of pixels of diffusion colour (chip 2's two
shots) further than 6 px from a drawn D or P. In this row nearly all of them are slivers 2-15 px
wide along a drawn shape. This tool cuts each group across its narrow side, through its middle and
at a quarter and three quarters of its length, at 1 px, 24 px beyond the group on each side, and
prints for each cut the run of samples that are of diffusion colour and not dark:

  dark       red under 135 in chip 2's metal shot or its stripped shot (an edge line)
  diffusion  not dark, and red minus green of the stripped shot 8 or more
             (calibrated here 2026-12-30: drawn open diffusion 10-28, field -8 to 4)
  poly       not dark, blue under 73 and red minus green 30 or more in the metal shot

with what bounds the run on each side: `e` an edge line, then what lies beyond it (`P` poly, `D`
diffusion colour again, `f` field), and what the trace (every file) draws under the run's middle
and 8 px beyond each end (D, P, both, or `-`). A run of 12 px or more between two edge lines is a
strip of its own; a run of under 9 px next to one edge line with field on its other side is the
line's shoulder (chip 2's shots have red about 1 px west of green along rows, tracing guide trap 46,
so an east-facing slope reads red). Every trace file is loaded (TRACE is ignored). It prints; a view
decides.

--sweep is a second scan with a looser rule than `wl_open.py`'s, for whole areas rather than
slivers: a pixel (3x3 mean) is "diffusion-coloured" if it is not dark, not under or within 9 px of
metal (a drawn M, or yellow in the metal shot), not poly by the rule above, and red minus green of
chip 2's stripped shot is N or more (default 8). It prints (1) the control: the share of DRAWN open
diffusion (D with no P over it, 4 px inside the shape) that passes, and the share of undrawn ground
8 px or more from any drawn D or P that passes; (2) every group of passing pixels on ground with no
D or P drawn that still holds a K x K square after erosion (default 9: wider than any edge line's
shoulder), with its bounding box, area and mean colours.
"""
import os, re, subprocess, sys
os.environ.pop('TRACE', None)
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
from shapely.geometry import Point
from shapely.ops import unary_union
from shapely.prepared import prep

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r')
A = np.load(os.path.join(ROOT, 'cache', 'acid_aligned.npy'), mmap_mode='r')


def mean3(img, x, y):
    return img[y - 1:y + 2, x - 1:x + 2].reshape(-1, img.shape[2])[:, :3].astype(float).mean(axis=0)


def cls(x, y):
    m = mean3(M, x, y); a = mean3(A, x, y)
    if m[0] < 135 or a[0] < 135:
        return 'e'
    if m[2] < 73 and m[0] - m[1] >= 30:
        return 'p'
    if a[0] - a[1] >= 8:
        return 'd'
    return 'f'


def cutstring(kind, pos, a, b):
    if kind == 'h':
        return ''.join(cls(x, pos) for x in range(a, b + 1))
    return ''.join(cls(pos, y) for y in range(a, b + 1))


def sweep(arg):
    import cv2
    import view
    from wl_open import raster, grow, shrink
    rg = 8; core = 9
    if '--rg' in arg: i = arg.index('--rg'); rg = int(arg[i + 1]); del arg[i:i + 2]
    if '--core' in arg: i = arg.index('--core'); core = int(arg[i + 1]); del arg[i:i + 2]
    x0, y0, x1, y1 = [int(t) for t in arg[:4]]
    w, h = x1 - x0, y1 - y0
    me = cv2.blur(view.raw('metal', x0, y0, w, h).astype(np.float32), (3, 3))
    ac = cv2.blur(view.raw('acid', x0, y0, w, h).astype(np.float32), (3, 3))
    tr = tracelib.Trace()
    items = tr.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    D = raster(items, 'D', x0, y0, w, h); P = raster(items, 'P', x0, y0, w, h); Mm = raster(items, 'M', x0, y0, w, h)
    yellow = (me[..., 0] >= 185) & (me[..., 1] >= 150)
    metal = grow(Mm, 9) | grow(yellow, 5)
    dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
    poly = (me[..., 2] < 73) & (me[..., 0] - me[..., 1] >= 30)
    ok = ~metal & ~dark & ~poly & ((ac[..., 0] - ac[..., 1]) >= rg)
    op = ~metal & ~dark
    for name, sel in (('drawn open diffusion (D, no P, 4 px inside)', shrink(D & ~P, 4) & op),
                      ('undrawn ground 8 px or more from any D or P', ~grow(D | P, 8) & op)):
        n = int(sel.sum())
        print('control: %-46s %7d px, of diffusion colour (stripped R-G >= %d): %5.1f%%' % (name, n, rg, 100.0 * (ok & sel).sum() / max(n, 1)))
    cand = ok & ~D & ~P
    k = np.ones((core, core), np.uint8)
    seed = cv2.erode(cand.astype(np.uint8), k)
    cnt, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), connectivity=8)
    n = 0
    for i in range(1, cnt):
        g = lab == i
        if not seed[g].any():
            continue
        bx, by, bw, bh, ar = st[i]
        print('group x %5d-%5d  y %5d-%5d  %6d px2   metal %3d/%3d/%3d  stripped %3d/%3d/%3d (%+d)' % (
            x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar, *me[g].mean(0)[:3], *ac[g].mean(0)[:3],
            ac[g].mean(0)[0] - ac[g].mean(0)[1]))
        n += 1
    print('%d groups holding a %d x %d square; open and not dark: %d%% of %d x %d' % (n, core, core, 100 * op.sum() // (w * h), w, h))


def main():
    arg = sys.argv[1:]
    if arg and arg[0] == '--cut':
        kind, pos, a, b = arg[1], int(arg[2]), int(arg[3]), int(arg[4])
        for t in range(a, b + 1):
            x, y = (t, pos) if kind == 'h' else (pos, t)
            m = mean3(M, x, y); s = mean3(A, x, y)
            print('%5d  metal %3d/%3d/%3d  stripped %3d/%3d/%3d (%+3d)  %s' % (t, m[0], m[1], m[2], s[0], s[1], s[2], s[0] - s[1], cls(x, y)))
        return
    if arg and arg[0] == '--sweep':
        return sweep(arg[1:])
    if len(arg) < 4:
        sys.exit(__doc__)
    out = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'wl_open.py')] + arg[:4], capture_output=True, text=True).stdout
    tr = tracelib.load()
    dd = prep(unary_union([it.geom for it in tr.items if it.layer == 'D']))
    pp = prep(unary_union([it.geom for it in tr.items if it.layer == 'P']))

    def drawn(x, y):
        p = Point(x, y)
        s = ('D' if dd.contains(p) else '') + ('P' if pp.contains(p) else '')
        return s or '-'

    for ln in out.splitlines():
        m = re.match(r'D-not-drawn\s+x (\d+)-(\d+)\s+y (\d+)-(\d+)', ln)
        if not m:
            continue
        x0, x1, y0, y1 = map(int, m.groups())
        horiz = (x1 - x0) <= (y1 - y0)        # narrow in x: cut along rows
        print('group x %d-%d y %d-%d  (%s)' % (x0, x1, y0, y1, 'cuts along rows' if horiz else 'cuts down columns'))
        L0, L1 = (y0, y1) if horiz else (x0, x1)
        N0, N1 = (x0, x1) if horiz else (y0, y1)
        for q in (0.25, 0.5, 0.75):
            pos = int(round(L0 + q * (L1 - L0)))
            a, b = N0 - 24, N1 + 24
            s = cutstring('h' if horiz else 'v', pos, a, b)
            mid = (N0 + N1) // 2 - a
            i = mid
            if s[i] != 'd':
                js = [j for j in range(N0 - a, N1 - a + 1) if s[j] == 'd']
                if not js:
                    print('   %s %d: %s   no diffusion-coloured sample on this cut' % ('y' if horiz else 'x', pos, s)); continue
                i = js[len(js) // 2]
            l = i
            while l > 0 and s[l - 1] == 'd': l -= 1
            r = i
            while r < len(s) - 1 and s[r + 1] == 'd': r += 1

            def beyond(j, step):
                k = j
                while 0 <= k < len(s) and s[k] == 'e': k += step
                return ('e' if (0 <= j < len(s) and s[j] == 'e') else '') + (s[k].replace('d', 'D').replace('p', 'P') if 0 <= k < len(s) else '|')
            pt = (lambda t: (a + t, pos)) if horiz else (lambda t: (pos, a + t))
            print('   %s %d: %s   run %d-%d (%d px)  west/north: %s  east/south: %s   drawn: before %s, under %s, after %s' % (
                'y' if horiz else 'x', pos, s, a + l, a + r, r - l + 1, beyond(l - 1, -1), beyond(r + 1, 1),
                drawn(*pt(l - 8)), drawn(*pt((l + r) // 2)), drawn(*pt(r + 8))))


if __name__ == '__main__':
    main()
