#!/usr/bin/env python3
"""Re-read item R21 for the cells of `pads` (trace/pads_out.txt, pads_in_top.txt, inrow.txt,
inprot.txt): every copy of a cell's rectangle, brought into the master's orientation, as a
sheet of tiles in one shot or as edge-line cuts in text.

usage: TRACE=pads_out .venv/bin/python tools/pads_r21.py tiles CELL X0 Y0 X1 Y1
           [--layer metal|metal1|acid|acid1|acid1b] [--scale S] [--cols N] [--only TAG,..] --out FILE
       TRACE=pads_out .venv/bin/python tools/pads_r21.py cut CELL row Y X0 X1 [--half N]
           [--layers a,b,..] [--only TAG,..]
       TRACE=pads_out .venv/bin/python tools/pads_r21.py cut CELL col X Y0 Y1 [...]
       TRACE=pads_out .venv/bin/python tools/pads_r21.py pt CELL X,Y [X,Y ...] [--r N]
           [--layers a,b,..] [--only TAG,..]

Coordinates are the master's. TRACE names the file that holds the `@inst` lines of CELL
(`pads_in_top` for its two flipped copies of `buf2f`: it requires `inrow`). The master is
listed first, as `master`; each copy by its tag. The patch of a copy is resampled through
the copy's transform (tools/cellcheck.py's), so a copy placed a few pixels off shows as a
shift of every line in its row of the output: read the lines relative to one another.

`tiles`: one tile per copy, the tag written on it. `--out` with a folder is relative to the
working tree; a bare name lands in cache/scratch/pads/.

`cut`: tools/wl_edges.py's reading at each copy: the cut is averaged over 2N+1 px across it
(default N = 2); a dark line is a local minimum of R+G+B at least 90 below the brighter and
45 below the dimmer of the two plateaus beside it; between the lines the mean R/G/B.
With `--brief` only the lines' positions are printed, one row per copy and shot.

`pt`: the mean colour of the (2N+1) square at each point (default N = 2), copy by copy, and
red minus green.

Limits: a line under a poly, or under a wide metal in chip 2's stripped shot (fringes), is
shallow and can be missed, and dirt makes a line; the cut tells where the lines are, not
what layer lies between them. The colours between the lines are read against a control cut
through a feature whose layer is certain, in the same copy.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
import view
from cellcheck import tmatrix, patch


def opt(a, name, default=None, flag=False):
    if name in a:
        i = a.index(name)
        if flag:
            del a[i]
            return True
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return False if flag else default


def copies(cell, only):
    tr = tracelib.load()
    out = [('master', np.eye(3))]
    for name_, dx, dy, mx, my, tag, src, rot, o in tr.insts:
        if name_ == cell:
            out.append((tag, tmatrix(mx, my, rot, o, dx, dy)))
    if len(out) == 1:
        sys.exit(f'no @inst of {cell} in TRACE={os.environ.get("TRACE", "")}')
    if only:
        out = [c for c in out if c[0] in only]
    return out


def lines(im):
    """im: n x 3 float profile. Returns the wl_edges.py line list and stretches."""
    n = len(im)
    s = im.sum(1)
    k = np.convolve(s, np.ones(3) / 3, mode='same')
    mins = []
    for i in range(2, n - 2):
        if k[i] <= k[i - 1] and k[i] < k[i + 1]:
            lo, hi = max(0, i - 14), min(n, i + 15)
            if max(k[lo:i].max(), k[i:hi].max()) - k[i] >= 90 and min(k[lo:i].max(), k[i:hi].max()) - k[i] >= 45:
                if mins and i - mins[-1] < 6:
                    if k[i] < k[mins[-1]]:
                        mins[-1] = i
                else:
                    mins.append(i)
    return mins, k


def main():
    a = sys.argv[1:]
    only = opt(a, '--only')
    only = only.split(',') if only else None
    mode, cell = a[0], a[1]
    if mode == 'tiles':
        layer = opt(a, '--layer', 'acid')
        scale = float(opt(a, '--scale', '3'))
        cols = int(opt(a, '--cols', '6'))
        out = opt(a, '--out')
        x0, y0, x1, y1 = (int(v) for v in a[2:6])
        import cv2
        arr = view.arr(layer)
        tiles = []
        for tag, T in copies(cell, only):
            p = patch(arr, T, x0, y0, x1, y1)
            p = cv2.resize(p, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
            cv2.putText(p, tag, (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 3)
            cv2.putText(p, tag, (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
            tiles.append(p)
        h, w = tiles[0].shape[:2]
        rows = (len(tiles) + cols - 1) // cols
        sheet = np.full((rows * (h + 4), cols * (w + 4), 3), 255, np.uint8)
        sheet[..., 1] = 0
        for i, p in enumerate(tiles):
            r, c = divmod(i, cols)
            sheet[r * (h + 4):r * (h + 4) + h, c * (w + 4):c * (w + 4) + w] = p
        if os.sep not in out:
            d = os.environ.get('HD_SCRATCH', 'cache/scratch/pads')
            os.makedirs(os.path.join(tracelib.ROOT, d), exist_ok=True)
            out = os.path.join(d, out)
        path = os.path.join(tracelib.ROOT, out)
        from PIL import Image
        Image.fromarray(sheet).save(path)
        print(path, sheet.shape[1], sheet.shape[0],
              f'{len(tiles)} tiles of {x0},{y0}:{x1},{y1} in {layer} at {scale}x, {cols} a row')
        return
    layers = opt(a, '--layers')
    if mode == 'cut':
        half = int(opt(a, '--half', '2'))
        brief = opt(a, '--brief', flag=True)
        layers = layers.split(',') if layers else ['metal', 'metal1', 'acid', 'acid1b']
        kind, c, p0, p1 = a[2], int(a[3]), int(a[4]), int(a[5])
        n = p1 - p0 + 1
        for tag, T in copies(cell, only):
            for l in layers:
                arr = view.arr(l)
                if kind == 'row':
                    im = patch(arr, T, p0, c - half, p1 + 1, c + half + 1).astype(np.float32).mean(0)
                else:
                    im = patch(arr, T, c - half, p0, c + half + 1, p1 + 1).astype(np.float32).mean(1)
                mins, k = lines(im)
                if brief:
                    print('%-8s %-7s %s' % (tag, l, ' '.join('%d(%d)' % (p0 + i, k[i] / 3) for i in mins)))
                    continue
                out = []
                prev = 0
                for i in mins + [n]:
                    a0, a1 = prev + (4 if prev else 0), i - (4 if i < n else 0)
                    if a1 - a0 >= 3:
                        r, g, b = im[a0:a1].mean(0)
                        out.append('%d-%d %3d/%3d/%3d' % (p0 + a0, p0 + a1 - 1, r, g, b))
                    if i < n:
                        out.append('| %d (%d)' % (p0 + i, k[i] / 3))
                    prev = i
                print('%-8s %-7s %s %d: %s' % (tag, l, kind, c, '  '.join(out)))
        return
    if mode == 'pt':
        r = int(opt(a, '--r', '2'))
        layers = layers.split(',') if layers else ['metal', 'acid', 'acid1b']
        pts = [tuple(int(v) for v in s.split(',')) for s in a[2:]]
        print('copy     ' + '  '.join('%-22s' % ('%d,%d' % p) for p in pts) + '   (per shot: R/G/B r-g)')
        for tag, T in copies(cell, only):
            for l in layers:
                arr = view.arr(l)
                cells_ = []
                for x, y in pts:
                    m = patch(arr, T, x - r, y - r, x + r + 1, y + r + 1).astype(np.float32).reshape(-1, 3).mean(0)
                    cells_.append('%3d/%3d/%3d %+4d' % (m[0], m[1], m[2], m[0] - m[1]))
                print('%-8s %-7s ' % (tag, l) + '   '.join('%-20s' % c for c in cells_))
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
