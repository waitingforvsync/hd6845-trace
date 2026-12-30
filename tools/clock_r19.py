#!/usr/bin/env python3
"""R19 in the clock block: undrawn open diffusion, by four shots' votes, with its control.

usage: .venv/bin/python tools/clock_r19.py X0 Y0 X1 Y1 [--votes N] [--core K] [--cal] [--reverse]
       .venv/bin/python tools/clock_r19.py --cut h|v POS A B [STEP]     one cut, sample by sample

Why a tool of its own (2026-12-30, `clock` run 7): in the bottom band neither `tools/opendiff.py` nor
`tools/pads_r19.py --sweep` is a test. Chip 2's stripped shot alone is red over green by 8 or more on
93 % of the drawn open diffusion of x 9450-13100, y 18550-19950, and on 27 % of the bare ground too
(tracing guide, trap 21, last paragraph). No single shot separates the two here; four together do.
A pixel (3x3 mean) that is open (no drawn M within 9 px, not yellow in chip 2's metal shot within
5 px) and not dark (red 135 or more in both chip-2 shots) gets one vote from each of

  m   chip 2 metal shot      red minus green >= 27    (drawn open diffusion: median 31; bare ground 23)
  a   chip 2 stripped shot   red minus green >= 10    (18; 3)
  c   chip 1 clean shot      red minus green <= 4     (-16, green; +17, khaki)
  n   chip 1 metal shot      red minus green <= 23    (19; 28)

(medians over the whole block, printed again by --cal for any rectangle, with the 5/25/50/75/95 %
points). Poly (chip 2 metal: blue under 73 and red minus green 30 or more) is set aside. A pixel
with N votes or more (default 3) is "diffusion-coloured". The tool prints

  (1) the control: the share of DRAWN open diffusion (D with no P over it, 4 px inside the shape)
      with 4, 3, 2, 1, 0 votes, and the same for undrawn ground 8 px or more from any drawn D or P;
  (2) every connected group of diffusion-coloured pixels on ground where no file draws D or P that
      still holds a K x K square after erosion (default 9: wider than an edge line's shoulder), with
      its bounding box, area, the four shots' mean red minus green, and how near the nearest drawn
      D lies (px from the group's bounding box; 0 = touching).

--reverse lists the other error instead: groups of DRAWN open diffusion (D with no P over it) with
one vote or none that hold a K x K square, i.e. drawn diffusion that all four shots show as ground.

Every trace file is loaded (TRACE is ignored). It prints; a view decides what a group is. Limits:
nothing under metal or within 9 px of it; a strip narrower than K is not listed (`tools/wl_open.py`
lists slivers along drawn shapes); chip 1's shots are registered to about 1 px, so a group's edge
is good to 2-3 px; and the clean shot's green is the colour of LARGE open diffusion here: a small
one may be red-brown there and get only three votes.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib  # noqa: E402

NAMES = ('metal', 'acid', 'acid1b', 'metal1')


def layers(x0, y0, w, h):
    import cv2
    import view
    return {n: cv2.blur(view.raw(n, x0, y0, w, h).astype(np.float32), (3, 3))[..., :3] for n in NAMES}


def votes_of(L):
    rg = {n: L[n][..., 0] - L[n][..., 1] for n in NAMES}
    v = ((rg['metal'] >= 27).astype(np.int8) + (rg['acid'] >= 10) + (rg['acid1b'] <= 4) + (rg['metal1'] <= 23))
    return v, rg


def cut(arg):
    kind, pos, a, b = arg[0], int(arg[1]), int(arg[2]), int(arg[3])
    step = int(arg[4]) if len(arg) > 4 else 1
    if kind == 'h':
        x0, y0, w, h = a, pos - 1, b - a + 1, 3
    else:
        x0, y0, w, h = pos - 1, a, 3, b - a + 1
    L = layers(x0 - 2, y0 - 2, w + 4, h + 4)
    L = {n: im[2:-2, 2:-2] for n, im in L.items()}
    v, rg = votes_of(L)
    print('        chip2 metal    chip2 stripped   chip1 clean    chip1 metal    votes')
    for t in range(a, b + 1, step):
        i = (1, t - a) if kind == 'h' else (t - a, 1)
        s = '%5d ' % t
        for n in NAMES:
            p = L[n][i]
            s += ' %3d/%3d/%3d(%+3d)' % (p[0], p[1], p[2], p[0] - p[1])
        me, ac = L['metal'][i], L['acid'][i]
        tag = 'dark' if (me[0] < 135 or ac[0] < 135) else ('poly' if (me[2] < 73 and me[0] - me[1] >= 30) else '')
        print(s + '   %d %s' % (v[i], tag))


def main():
    arg = sys.argv[1:]
    if arg and arg[0] == '--cut':
        return cut(arg[1:])
    need = 3; core = 9
    cal = '--cal' in arg
    if cal: arg.remove('--cal')
    rev = '--reverse' in arg
    if rev: arg.remove('--reverse')
    if '--votes' in arg: i = arg.index('--votes'); need = int(arg[i + 1]); del arg[i:i + 2]
    if '--core' in arg: i = arg.index('--core'); core = int(arg[i + 1]); del arg[i:i + 2]
    if len(arg) < 4:
        sys.exit(__doc__)
    import cv2
    from wl_open import raster, grow, shrink
    x0, y0, x1, y1 = [int(t) for t in arg[:4]]
    w, h = x1 - x0, y1 - y0
    L = layers(x0, y0, w, h)
    me, ac = L['metal'], L['acid']
    tr = tracelib.Trace()
    items = tr.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    D = raster(items, 'D', x0, y0, w, h); P = raster(items, 'P', x0, y0, w, h); Mm = raster(items, 'M', x0, y0, w, h)
    yellow = (me[..., 0] >= 185) & (me[..., 1] >= 150)
    metal = grow(Mm, 9) | grow(yellow, 5)
    dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
    poly = (me[..., 2] < 73) & (me[..., 0] - me[..., 1] >= 30)
    op = ~metal & ~dark
    v, rg = votes_of(L)
    sels = (('drawn open diffusion (D, no P, 4 px inside)', shrink(D & ~P, 4) & op),
            ('undrawn ground 8 px or more from any D or P', ~grow(D | P, 8) & op))
    for name, sel in sels:
        n = int(sel.sum())
        sh = ['%d votes %5.1f%%' % (k, 100.0 * (v[sel] == k).sum() / max(n, 1)) for k in (4, 3, 2, 1, 0)]
        print('control: %-44s %8d px: %s;  %d or more: %5.1f%%' % (name, n, ', '.join(sh), need, 100.0 * (v[sel] >= need).sum() / max(n, 1)))
        if cal:
            for ln in NAMES:
                q = np.percentile(rg[ln][sel], [5, 25, 50, 75, 95]) if n else [0] * 5
                print('     %-7s red minus green, 5/25/50/75/95 %%: %s' % (ln, ' '.join('%4d' % t for t in q)))
    cand = op & ~poly & (v >= need) & ~D & ~P
    if rev:
        cand = op & (v <= 1) & D & ~P
    seed = cv2.erode(cand.astype(np.uint8), np.ones((core, core), np.uint8))
    cnt, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), connectivity=8)
    dist = cv2.distanceTransform((~D).astype(np.uint8), cv2.DIST_L2, 3)
    n = 0
    for i in range(1, cnt):
        bx, by, bw, bh, ar = st[i]
        sub = lab[by:by + bh, bx:bx + bw] == i
        if not seed[by:by + bh, bx:bx + bw][sub].any():
            continue
        g = np.zeros_like(cand); g[by:by + bh, bx:bx + bw] = sub
        print('group x %5d-%5d  y %5d-%5d  %6d px2   R-G metal %+3d stripped %+3d clean %+3d metal1 %+3d   mean votes %.1f   nearest drawn D %3d px' % (
            x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar, rg['metal'][g].mean(), rg['acid'][g].mean(),
            rg['acid1b'][g].mean(), rg['metal1'][g].mean(), v[g].mean(), dist[g].min()))
        n += 1
    if rev:
        print('(--reverse: the groups above are drawn open diffusion with one vote or none)')
    print('%d groups holding a %d x %d square at %d votes or more; open and not dark: %d%% of %d x %d' % (n, core, core, need, 100 * op.sum() // (w * h), w, h))


if __name__ == '__main__':
    main()
