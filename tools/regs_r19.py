#!/usr/bin/env python3
"""R19 in `regs`' region (14100-15850 x 16550-18600): undrawn open diffusion by chip 2's two shots, with controls.

usage: .venv/bin/python tools/regs_r19.py X0 Y0 X1 Y1 [--mrg 31] [--arg 9] [--core 7]     the scan
       .venv/bin/python tools/regs_r19.py --groups FILE [--mrg 31] [--arg 9]               sort other tools' groups
       .venv/bin/python tools/regs_r19.py --widths X0 Y0 X1 Y1 [--wide 12]                 how wide each sliver is

Why a tool of its own (2027-01-02, `regs` run 8): in this region the two chip-1 shots do not separate open
diffusion from bare ground (`tools/clock_r19.py 14100 16550 15850 18600 --cal`: the clean shot's red minus
green has its median at 11 on drawn open diffusion and 13 on ground, chip 1's metal shot 25 and 28), so a
vote of four shots is two good votes and two coin tosses (55 % of the drawn open diffusion gets three or more).
Chip 2's two shots do separate them (metal shot 38 against 26, stripped shot 18 against 2). The scan asks for
both: a pixel (3x3 mean) is "diffusion-coloured" if it is open (no drawn M within 9 px, not yellow in chip 2's
metal shot within 5 px), not dark (red 135 or more in both chip-2 shots), not poly (metal shot: blue under 73 and
red minus green 30 or more), and red minus green is --mrg or more in the metal shot and --arg or more in the
stripped shot. It prints

  (1) the control: the share of DRAWN open diffusion (D with no P over it, 4 px inside the shape) that passes,
      the number of its connected pieces of 150 px2 or more and how many of them hold a K x K square of passing
      pixels (a piece the scan would have listed, had it not been drawn); and the share of undrawn ground 8 px
      or more from any drawn D or P that passes;
  (2) every connected group of passing pixels on ground where no file draws D or P that holds a K x K square
      (default 7), with its bounding box, area, mean red minus green in the four shots and the distance to the
      nearest drawn D.

--groups FILE reads the group lines of `tools/r9m_r19.py`, `tools/r9m_slivers.py`, `tools/pads_r19.py --sweep`
or this tool ("x A-B y C-D" anywhere in a line) and prints for each box what the files draw there and what is
left: the share of the box within 9 px of a metal (drawn, or yellow in chip 2's metal shot), the share drawn D
and drawn P, and for the rest (open, undrawn, not dark) its area, how much of it passes the rule, and its
median red minus green in the four shots. `tools/opendiff.py` does not leave out ground under metal, so most
of its groups here lie under a rail (the clean shot has interference green there): this sorts them out.

--widths cuts every `D-not-drawn` group of `tools/wl_open.py` across its narrow side at a quarter, a half and
three quarters of its length, at 1 px, with the classes of `tools/pads_r19.py` (e edge line, p poly, d diffusion
colour, f field colour), and prints how many groups have their widest run of d in each 3 px bin, and in full the
groups with a run of --wide px or more (default 12: two edge lines take 12-16 px, so a strip of its own is wider).
`tools/pads_r19.py X0 Y0 X1 Y1` prints every cut, but reads no group whose x has four digits (its pattern wants
"x 15734-15771" and `wl_open.py` prints "x  9696- 9699"): west of x 10000 use this.

Every trace file is loaded (TRACE is ignored). It prints; a view decides what a group is. Limits: nothing
under metal or within 9 px of it; a strip narrower than K is not listed (`tools/wl_open.py` lists slivers
along drawn shapes, `tools/pads_r19.py` cuts them).
"""
import os
import re
import sys

os.environ.pop('TRACE', None)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import tracelib

NAMES = ('metal', 'acid', 'acid1b', 'metal1')
_TR = None


def layers(x0, y0, w, h):
    import cv2
    import view
    return {n: cv2.blur(view.raw(n, x0, y0, w, h).astype(np.float32), (3, 3))[..., :3] for n in NAMES}


def masks(x0, y0, x1, y1):
    from wl_open import raster, grow
    w, h = x1 - x0, y1 - y0
    L = layers(x0, y0, w, h)
    me, ac = L['metal'], L['acid']
    global _TR
    if _TR is None:
        _TR = tracelib.Trace()          # once: --groups asks for hundreds of boxes
    items = _TR.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    D = raster(items, 'D', x0, y0, w, h)
    P = raster(items, 'P', x0, y0, w, h)
    Mm = raster(items, 'M', x0, y0, w, h)
    yellow = (me[..., 0] >= 185) & (me[..., 1] >= 150)
    metal = grow(Mm, 9) | grow(yellow, 5)
    dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
    poly = (me[..., 2] < 73) & (me[..., 0] - me[..., 1] >= 30)
    rg = {n: L[n][..., 0] - L[n][..., 1] for n in NAMES}
    return L, D, P, metal, dark, poly, rg


def opt(arg, name, default):
    if name in arg:
        i = arg.index(name)
        v = int(arg[i + 1])
        del arg[i:i + 2]
        return v
    return default


def groups(arg, mrg, arg_):
    pat = re.compile(r'^\s*(?:(\w+)\s+)?x\s*(\d+)-\s*(\d+)\s+y\s*(\d+)-\s*(\d+)')
    boxes = []
    for ln in open(arg[0]):
        m = pat.match(ln.replace('group', ''))
        if not m or ln.lstrip().startswith('cluster'):
            continue
        boxes.append((m.group(1) or '-', int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))))
    print('%d boxes' % len(boxes))
    print('kind  box                               px2   metal%  D%  P%   rest px2  pass%   R-G metal stripped clean metal1')
    for kind, a, b, c, d in boxes:
        x0, y0, x1, y1 = a - 12, c - 12, b + 13, d + 13
        L, D, P, metal, dark, poly, rg = masks(x0, y0, x1, y1)
        s = (slice(12, -12), slice(12, -12))
        n = D[s].size
        rest = (~metal & ~D & ~P & ~dark)[s]
        ok = (rest & ~poly[s] & (rg['metal'][s] >= mrg) & (rg['acid'][s] >= arg_))
        r = int(rest.sum())
        med = ['%+4d' % np.median(rg[k][s][rest]) if r else '   .' for k in NAMES]
        print('%-4s  x %5d-%5d y %5d-%5d  %6d   %4d  %3d %3d   %7d   %4d       %s    %s  %s   %s' % (
            kind, a, b, c, d, n, 100 * metal[s].sum() // n, 100 * D[s].sum() // n, 100 * P[s].sum() // n, r,
            100 * ok.sum() // max(r, 1), med[0], med[1], med[2], med[3]))


def widths(arg, wide):
    """The D-not-drawn groups of tools/wl_open.py, each cut across its narrow side as tools/pads_r19.py does."""
    import subprocess
    import pads_r19
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = subprocess.run([sys.executable, os.path.join(root, 'tools', 'wl_open.py')] + arg[:4], capture_output=True, text=True).stdout
    n = 0
    hist = {}
    listed = []
    for ln in out.splitlines():
        m = re.match(r'D-not-drawn\s+x\s*(\d+)-\s*(\d+)\s+y\s*(\d+)-\s*(\d+)', ln)
        if not m:
            continue
        n += 1
        x0, x1, y0, y1 = map(int, m.groups())
        horiz = (x1 - x0) <= (y1 - y0)
        L0, L1 = (y0, y1) if horiz else (x0, x1)
        N0, N1 = (x0, x1) if horiz else (y0, y1)
        best = 0
        cuts = []
        for q in (0.25, 0.5, 0.75):
            pos = int(round(L0 + q * (L1 - L0)))
            a = N0 - 24
            s = pads_r19.cutstring('h' if horiz else 'v', pos, a, N1 + 24)
            run = 0
            for j in range(N0 - a, N1 - a + 1):          # the longest run of d that touches the group's own extent
                if s[j] != 'd':
                    continue
                l = j
                while l > 0 and s[l - 1] == 'd': l -= 1
                r = j
                while r < len(s) - 1 and s[r + 1] == 'd': r += 1
                if r - l + 1 > run:
                    run = r - l + 1
                    side = (s[l - 1] if l > 0 else '|') + (s[r + 1] if r < len(s) - 1 else '|')
            best = max(best, run)
            cuts.append('%s %d: %s  run %d px%s' % ('y' if horiz else 'x', pos, s, run, (', between %s and %s' % (side[0], side[1])) if run else ''))
        k = min(best // 3 * 3, 30)
        hist[k] = hist.get(k, 0) + 1
        if best >= wide:
            listed.append(('group x %d-%d y %d-%d  (%s)' % (x0, x1, y0, y1, 'cuts along rows' if horiz else 'cuts down columns'), cuts))
    print('%d D-not-drawn groups of tools/wl_open.py in %s; the widest run of diffusion colour across each (three cuts), binned by 3 px:' % (n, ' '.join(arg[:4])))
    print('   ' + ', '.join('%d-%d px: %d' % (k, k + 2, hist[k]) for k in sorted(hist)))
    print('groups with a run of %d px or more (e edge line, p poly, d diffusion colour, f field colour):' % wide)
    for name, cuts in listed:
        print(name)
        for c in cuts:
            print('   ' + c)


def main():
    arg = sys.argv[1:]
    if arg and arg[0] == '--widths':
        wide = opt(arg, '--wide', 12)
        return widths(arg[1:], wide)
    mrg = opt(arg, '--mrg', 31)
    arg_ = opt(arg, '--arg', 9)
    core = opt(arg, '--core', 7)
    if arg and arg[0] == '--groups':
        return groups(arg[1:], mrg, arg_)
    if len(arg) < 4:
        sys.exit(__doc__)
    import cv2
    from wl_open import grow, shrink
    x0, y0, x1, y1 = [int(t) for t in arg[:4]]
    w, h = x1 - x0, y1 - y0
    L, D, P, metal, dark, poly, rg = masks(x0, y0, x1, y1)
    op = ~metal & ~dark
    ok = op & ~poly & (rg['metal'] >= mrg) & (rg['acid'] >= arg_)
    k = np.ones((core, core), np.uint8)
    seed = cv2.erode(ok.astype(np.uint8), k).astype(bool)
    dr = shrink(D & ~P, 4) & op
    n = int(dr.sum())
    print('rule: open, not dark, not poly, red minus green >= %d (chip 2 metal shot) and >= %d (chip 2 stripped shot)' % (mrg, arg_))
    print('control: drawn open diffusion (D, no P, 4 px inside)  %8d px, passing %5.1f%%' % (n, 100.0 * ok[dr].sum() / max(n, 1)))
    cnt, lab, st, _ = cv2.connectedComponentsWithStats(dr.astype(np.uint8), connectivity=8)
    big = hit = 0
    miss = []
    for i in range(1, cnt):
        bx, by, bw, bh, ar = st[i]
        if ar < 150:
            continue
        big += 1
        sub = lab[by:by + bh, bx:bx + bw] == i
        if seed[by:by + bh, bx:bx + bw][sub].any():
            hit += 1
        else:
            g = np.zeros_like(dr)
            g[by:by + bh, bx:bx + bw] = sub
            miss.append('   x %5d-%5d y %5d-%5d  %5d px2, R-G metal %+3d stripped %+3d' % (
                x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar, rg['metal'][g].mean(), rg['acid'][g].mean()))
    print('control: its pieces of 150 px2 or more: %d; holding a %d x %d square of passing pixels: %d; without:' % (big, core, core, hit))
    for m in miss:
        print(m)
    gr = ~grow(D | P, 8) & op
    n = int(gr.sum())
    print('control: undrawn ground 8 px or more from any D or P  %8d px, passing %5.1f%%' % (n, 100.0 * ok[gr].sum() / max(n, 1)))
    cand = ok & ~D & ~P
    seed = cv2.erode(cand.astype(np.uint8), k)
    cnt, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), connectivity=8)
    dist = cv2.distanceTransform((~D).astype(np.uint8), cv2.DIST_L2, 3)
    m = 0
    for i in range(1, cnt):
        bx, by, bw, bh, ar = st[i]
        sub = lab[by:by + bh, bx:bx + bw] == i
        if not seed[by:by + bh, bx:bx + bw][sub].any():
            continue
        g = np.zeros_like(cand)
        g[by:by + bh, bx:bx + bw] = sub
        print('group x %5d-%5d  y %5d-%5d  %6d px2   R-G metal %+3d stripped %+3d clean %+3d metal1 %+3d   nearest drawn D %3d px' % (
            x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar, rg['metal'][g].mean(), rg['acid'][g].mean(),
            rg['acid1b'][g].mean(), rg['metal1'][g].mean(), dist[g].min()))
        m += 1
    print('%d groups holding a %d x %d square; open and not dark: %d%% of %d x %d' % (m, core, core, 100 * op.sum() // (w * h), w, h))


if __name__ == '__main__':
    main()
