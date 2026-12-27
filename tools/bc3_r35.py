#!/usr/bin/env python3
"""One cut of `tl1`'s latch cells (`tl1_ua`, `tl1_ub`) at several of their copies, side by side (text).

usage: tools/bc3_r35.py v Y0 Y1 XA XB XW0 XW1 XE0 XE1 [options]
       tools/bc3_r35.py h X0 X1 YA YB [options]
       tools/bc3_r35.py ring ua|ub [options]
       tools/bc3_r35.py copies
       options: --copies a,b,...   (default: all)     --layers metal,metal1,acid,acid1b (default acid1b)
                --step N (default 2)   --ch r|g|b|rg|gr (default r; rg = red minus green, gr = 100 x green / red)

All coordinates are the MASTER's (`trace/tl1.txt`, the cells `tl1_ua` and `tl1_ub`).

`v`: for each master row y of Y0..Y1 the mean over three groups of columns: W flank (XW0..XW1), the box
(XA..XB) and E flank (XE0..XE1), printed as `W/box/E` for each copy (the flanks are the MASTER's west and
east: at a mirrored copy they are swapped on the die, and the numbers stand under the master's side).
`h`: for each master column x of X0..X1 the mean over the rows YA..YB, one number for each copy.
The first column is the master's coordinate; `copies` prints where each copy lies.
`ring`: where one tie box's four lines stand at each copy, in the copy's own (die) coordinates: the brightest
7 x 7 px within 6 px of where the master has the box's centre (ua: (2692,4514); ub: (2684,4629)), then on the
centre's 5 rows the darkest column within 18 px on each side and on its 5 columns the darkest row within 18 px
above and below (1 px samples of the 5 px mean), each with its value. The box is drawn to these lines.

The copies (master + DX,DY; `m` = mirrored, copy x = DX - master x):
  tl1, tl1n, tl1s   `tl1`'s three latches (0,0), (0,-608), (0,1345): ties firm, under thin metal W
  lat2              `bc4`'s second latch (6857,12103): firm (`bc4` run 6), under the thin metal x 9547-9559
  A, B              `tl3`'s latches A and B (1041,-1128), (1041,478): firm, in the open
  lat4              `bc4`'s fourth latch, m (12472,12233): firm (`bc4` run 7), in the open
  l15, l16          `eof`'s copies in column B, m (11346,11539) and (11346,12146): under the thin metal x 8637-8650
  l17, l18          `eof`'s copies in column A (5729,12276) and (5729,11669): in the open

What it is for (notes/blocks/bc3.md, "Run 8"; re-read item R35): the two load ties of each copy are read at
their own places against the firm copies of the same build under the same cover (a thin metal, or none), cut
for cut: tools/bc4_flank.py and tools/bc4_cmp.py for several copies at once, in a form short enough to quote.
It prints numbers and decides nothing.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
COPIES = [('tl1', 0, 0, False), ('tl1n', 0, -608, False), ('tl1s', 0, 1345, False), ('lat2', 6857, 12103, False),
          ('A', 1041, -1128, False), ('B', 1041, 478, False), ('lat4', 12472, 12233, True),
          ('l15', 11346, 11539, True), ('l16', 11346, 12146, True), ('l17', 5729, 12276, False),
          ('l18', 5729, 11669, False)]


def main():
    a = sys.argv[1:]
    layers, copies, step, ch = ['acid1b'], None, 2, 'r'
    pos = []
    i = 0
    while i < len(a):
        if a[i] == '--layers':
            layers = a[i + 1].split(','); i += 2
        elif a[i] == '--copies':
            copies = a[i + 1].split(','); i += 2
        elif a[i] == '--step':
            step = int(a[i + 1]); i += 2
        elif a[i] == '--ch':
            ch = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    table = {c[0]: c for c in COPIES}
    if pos == ['copies']:
        for n, dx, dy, m in COPIES:
            print('%-5s %s x = %s, y = master y %+d' % (n, 'mirrored' if m else 'upright ',
                                                      ('%d - master x' % dx) if m else ('master x %+d' % dx), dy))
        return
    if pos and pos[0] == 'ring' and len(pos) == 2 and pos[1] in ('ua', 'ub'):
        cx, cy = (2692, 4514) if pos[1] == 'ua' else (2684, 4629)
        for l in layers:
            arr = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
            print('# ring %s  layer %s  red; die coordinates: centre, then each line as x or y (value)' % (pos[1], l))
            for n in (copies or [c[0] for c in COPIES]):
                _, dx, dy, m = table[n]
                ex, ey = (dx - cx if m else cx + dx), cy + dy
                best = None
                for yy in range(ey - 6, ey + 7):
                    for xx in range(ex - 6, ex + 7):
                        v = float(np.asarray(arr[yy - 3:yy + 4, xx - 3:xx + 4, 0], dtype=float).mean())
                        if best is None or v > best[0]:
                            best = (v, xx, yy)
                v0, bx, by = best
                row = np.asarray(arr[by - 2:by + 3, bx - 20:bx + 21, 0], dtype=float).mean(axis=0)
                col = np.asarray(arr[by - 20:by + 21, bx - 2:bx + 3, 0], dtype=float).mean(axis=1)
                wi = int(np.argmin(row[2:18])) + 2
                ei = int(np.argmin(row[23:39])) + 23
                ni = int(np.argmin(col[2:18])) + 2
                si = int(np.argmin(col[23:39])) + 23
                print('%-5s centre (%d,%d) %3.0f   W x %d (%.0f)  E x %d (%.0f)  N y %d (%.0f)  S y %d (%.0f)' % (
                    n, bx, by, v0, bx - 20 + wi, row[wi], bx - 20 + ei, row[ei], by - 20 + ni, col[ni],
                    by - 20 + si, col[si]))
            print()
        return
    if not pos or pos[0] not in ('v', 'h') or len(pos) != (9 if pos[0] == 'v' else 5):
        sys.exit(__doc__)
    names = copies or [c[0] for c in COPIES]
    for n in names:
        if n not in table:
            sys.exit('unknown copy %s' % n)
    mode = pos[0]
    p = [int(v) for v in pos[1:]]

    def val(arr, cp, xs, ys):
        _, dx, dy, m = cp
        x0, x1 = (dx - xs[1], dx - xs[0]) if m else (xs[0] + dx, xs[1] + dx)
        q = np.asarray(arr[ys[0] + dy:ys[1] + dy + 1, x0:x1 + 1, :3], dtype=float)
        if ch == 'rg':
            v = q[..., 0] - q[..., 1]
        elif ch == 'gr':
            return 100.0 * q[..., 1].mean() / max(q[..., 0].mean(), 1.0)
        else:
            v = q[..., 'rgb'.index(ch)]
        return v.mean()

    for l in layers:
        arr = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        print('# %s %s  layer %s  channel %s  (master coordinates%s)' % (
            mode, ' '.join(pos[1:]), l, ch, '; W/box/E' if mode == 'v' else ''))
        w = 12 if mode == 'v' else 6
        print('%6s' % ('y' if mode == 'v' else 'x') + ''.join(' %*s' % (w, n) for n in names))
        if mode == 'v':
            y0, y1, xa, xb, xw0, xw1, xe0, xe1 = p
            for y in range(y0, y1 + 1, step):
                line = '%6d' % y
                for n in names:
                    cp = table[n]
                    t = '/'.join('%.0f' % val(arr, cp, g, (y, y + step - 1)) if g != (0, 0) else '-'
                                 for g in ((xw0, xw1), (xa, xb), (xe0, xe1)))
                    line += ' %*s' % (w, t)
                print(line)
        else:
            x0, x1, ya, yb = p
            for x in range(x0, x1 + 1, step):
                line = '%6d' % x
                for n in names:
                    line += ' %*.0f' % (w, val(arr, table[n], (x, x + step - 1), (ya, yb)))
                print(line)
        print()


if __name__ == '__main__':
    main()
