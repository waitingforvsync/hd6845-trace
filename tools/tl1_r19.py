#!/usr/bin/env python3
"""R19, local control: each candidate group of `tools/r9m_r19.py` beside the nearest DRAWN open diffusions.

usage: .venv/bin/python tools/tl1_r19.py CLUSTERS.txt [--n 3] [--far 450] [--sheets DIR]
       .venv/bin/python tools/tl1_r19.py --box X0 Y0 X1 Y1 [--n 3] [--far 450]

CLUSTERS.txt is the output of `tools/r9m_r19.py` (its lines "wl x A-B y C-D" and "od x A-B y C-D").
For every group it prints the median colour over the group's bounding box, 3 px inside it and without
the dark pixels of edge lines (red under 135 in chip 2's metal shot), in chip 2's metal shot, chip 2's
stripped shot and chip 1's clean shot, with red minus green of each; then the same medians for the
--n nearest drawn open diffusions within --far px: the connected pieces, 150 px2 or more, of drawn D
with no P over it, 4 px inside the shape, no metal within 9 px, no edge line (the mask of
`tools/r9m_sens.py`). Every trace file is loaded (TRACE is ignored).

What separates the two in the top-left logic (R19's status; `notes/blocks/r9m.md`, run 2): open
diffusion is red-brown in the clean shot and red over green by about 24 in chip 2's stripped shot;
a field pocket is khaki in the clean shot (red about equal to green) and red over green by 2-18 in
the stripped shot. The tool prints; a view decides what a group is. With --sheets it writes one
picture per group (chip-2 metal, chip-2 stripped, clean shot, every trace outlined, 2.5x, a window of
150 x 110 px round the group) into DIR, four to a sheet: for the narrow groups that
`tools/r9m_slivers.py` leaves to be looked at (its lines are read as well as `r9m_r19.py`'s).
"""
import os, re, subprocess, sys
os.environ.pop('TRACE', None)
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view, tracelib
from wl_open import raster, grow, shrink


def med(img, mask):
    v = img[mask]
    if len(v) == 0:
        return None
    return tuple(int(t) for t in np.median(v, axis=0)[:3])


def fmt(c):
    return ' -- ' if c is None else '%3d/%3d/%3d (%+3d)' % (c[0], c[1], c[2], c[0] - c[1])


def main():
    a = sys.argv[1:]
    n = 3; far = 450
    if '--n' in a: i = a.index('--n'); n = int(a[i + 1]); del a[i:i + 2]
    if '--far' in a: i = a.index('--far'); far = int(a[i + 1]); del a[i:i + 2]
    sheets = None
    if '--sheets' in a: i = a.index('--sheets'); sheets = a[i + 1]; del a[i:i + 2]
    groups = []
    if a and a[0] == '--box':
        groups.append(('box',) + tuple(int(t) for t in a[1:5]))
    else:
        for ln in open(a[0]):
            m = re.match(r'\s+(wl|od) x (\d+)-(\d+) y (\d+)-(\d+)', ln)
            if m:
                g = m.groups()
                groups.append((g[0], int(g[1]), int(g[3]), int(g[2]), int(g[4])))
    tr = tracelib.Trace()
    print('group / control                       chip-2 metal        chip-2 stripped     clean shot')
    for kind, gx0, gy0, gx1, gy1 in groups:
        x0, y0, x1, y1 = gx0 - far, gy0 - far, gx1 + far, gy1 + far
        w, h = x1 - x0, y1 - y0
        sh = {k: view.raw(k, x0, y0, w, h).astype(np.float32) for k in ('metal', 'acid', 'acid1b')}
        me = cv2.blur(sh['metal'], (3, 3)); ac = cv2.blur(sh['acid'], (3, 3))
        items = tr.query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
        D = raster(items, 'D', x0, y0, w, h); P = raster(items, 'P', x0, y0, w, h); M = raster(items, 'M', x0, y0, w, h)
        metal = grow(M, 9) | grow((me[..., 0] >= 185) & (me[..., 1] >= 150), 5)
        dark = (me[..., 0] < 135) | (ac[..., 0] < 135)
        gm = np.zeros((h, w), bool)
        gm[gy0 - y0 + 3:gy1 - y0 - 2, gx0 - x0 + 3:gx1 - x0 - 2] = True
        if not gm.any():
            gm[gy0 - y0:gy1 - y0 + 1, gx0 - x0:gx1 - x0 + 1] = True
        g2 = gm & ~dark
        if g2.sum() < 20:
            g2 = gm
        print('%-3s x %4d-%4d y %4d-%4d %5d px   %s  %s  %s' % (
            kind, gx0, gx1, gy0, gy1, g2.sum(), fmt(med(sh['metal'], g2)), fmt(med(sh['acid'], g2)), fmt(med(sh['acid1b'], g2))))
        k = shrink(D & ~P, 4) & ~metal & ~dark
        cnt, lab, st, cen = cv2.connectedComponentsWithStats(k.astype(np.uint8), connectivity=8)
        gcx, gcy = (gx0 + gx1) / 2 - x0, (gy0 + gy1) / 2 - y0
        big = sorted((i for i in range(1, cnt) if st[i, cv2.CC_STAT_AREA] >= 150),
                     key=lambda i: (cen[i][0] - gcx) ** 2 + (cen[i][1] - gcy) ** 2)[:n]
        for i in big:
            q = lab == i
            print('    D x %4d-%4d y %4d-%4d %5d px   %s  %s  %s' % (
                x0 + st[i, 0], x0 + st[i, 0] + st[i, 2], y0 + st[i, 1], y0 + st[i, 1] + st[i, 3], st[i, 4],
                fmt(med(sh['metal'], q)), fmt(med(sh['acid'], q)), fmt(med(sh['acid1b'], q))))
        if not big:
            print('    (no drawn open diffusion of 150 px2 within %d px)' % far)
    if sheets:
        from PIL import Image
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        imgs = []
        for j, (kind, gx0, gy0, gx1, gy1) in enumerate(groups):
            w = max(150, gx1 - gx0 + 60); h = max(110, gy1 - gy0 + 50)
            w = min(w, 170); h = min(h, 150)
            out = os.path.join(sheets, 'g%02d.png' % (j + 1))
            subprocess.run([sys.executable, os.path.join(root, 'tools', 'quad.py'), str((gx0 + gx1 - w) // 2),
                            str((gy0 + gy1 - h) // 2), str(w), str(h), '--scale', '2.5', '--grid', '50', '--layers',
                            'metal,acid,acid1b', '--traceall', '--out', out], capture_output=True, cwd=root)
            imgs.append(out)
        for k in range(0, len(imgs), 4):
            ims = [Image.open(os.path.join(root, q)) for q in imgs[k:k + 4] if os.path.exists(os.path.join(root, q))]
            if not ims: continue
            W = max(im.width for im in ims); H = sum(im.height for im in ims) + 6 * (len(ims) - 1)
            S = Image.new('RGB', (W, H), (255, 0, 255)); y = 0
            for im in ims:
                S.paste(im, (0, y)); y += im.height + 6
            q = os.path.join(root, sheets, 'gsheet%02d.png' % (k // 4 + 1)); S.save(q)
            print('sheet', q, S.size, 'groups', k + 1, 'to', k + len(ims))


if __name__ == '__main__':
    main()
