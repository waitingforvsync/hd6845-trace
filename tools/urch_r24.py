#!/usr/bin/env python3
"""A spot on a poly row in a gap between two metals, in every shot, as numbers (re-read item R24).

usage: urch_r24.py X,Y [X,Y ...] [--half 18] [--step 2]
       urch_r24.py scan XC Y0 Y1 [--inner 6] [--reach 15]
       urch_r24.py at XC Y [Y ...] [--inner 6] [--reach 15]      the same lines for rows you name

scan: down the gap whose centre line is x = XC it finds every poly row that crosses it (chip 2's
metal shot on the centre line: red over green by 30 or more and red 110 or more, for 10 px or
more) and prints one line per row: its centre y and height; then, along the row's centre line,
  clean   the clean shot's lowest red within reach px of XC and where (a "ring" is dark there)
  m2, m1  the lowest red of chip 2's and chip 1's metal shot within inner px of XC (the part of
          the gap clear of the two metals' own edge lines): an outline across the row would be
          under about 100, open poly is 125 or more
  acid    chip 2's stripped shot: the dark lines (local minima under 115) within reach px of XC,
          as x:red, and the same on the field line 21 px south of the row's centre (`fld`): a
          line that is there over field too is the metal's margin line (trap 4), not a box's
  w2      the row's height between its two edge lines (the two red minima within 20 px) across
          the row at XC in chip 2's metal shot and in its stripped shot, and the same 4 px
          east and west: a box is wider than the row

For each place X,Y (the centre of a row where it crosses a gap) it prints, along the row
(x from X-half to X+half, the mean of 3 px across the row's centre line) and across it (y from
Y-half to Y+half, the mean of 3 px along the row):

  acid1b R        the clean shot's red: a "ring" there is a dark line (under about 100) at each
                  side of the gap with a lighter cell between
  acid R, R-G     chip 2's stripped shot: poly is red over green by 20 or more, an edge line or
                  a box's outline is dark (red under about 100)
  metal R, B      chip 2's metal shot: open poly is orange (blue under about 65), an outline dark
  metal1 R        chip 1's metal shot

A plain row through the gap has no dark line across it in the two chip-2 shots along the row,
and its two edge lines the same distance apart across it as beside the gap. A buried-contact
box has an outline across the row at both its ends in every shot and is wider than the row.
The tool prints; the reader compares with a control read by the same command.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    half, step = 18, 2
    if '--half' in a:
        i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
    if '--step' in a:
        i = a.index('--step'); step = int(a[i + 1]); del a[i:i + 2]
    inner, reach = 6, 15
    if '--inner' in a:
        i = a.index('--inner'); inner = int(a[i + 1]); del a[i:i + 2]
    if '--reach' in a:
        i = a.index('--reach'); reach = int(a[i + 1]); del a[i:i + 2]
    if not a:
        sys.exit(__doc__)
    im = {k: np.load(os.path.join(ROOT, 'cache', v), mmap_mode='r') for k, v in F.items()}

    def along(k, x, y):
        return [im[k][y - 1:y + 2, xx, :3].astype(float).mean(axis=0) for xx in range(x - half, x + half + 1, step)]

    def across(k, x, y):
        return [im[k][yy, x - 1:x + 2, :3].astype(float).mean(axis=0) for yy in range(y - half, y + half + 1, step)]

    def line(name, vals):
        print('  %-11s' % name + ' '.join('%4d' % round(v) for v in vals))

    if a[0] in ('scan', 'at'):
        xc = int(a[1])
        y0, y1 = (int(a[2]), int(a[3])) if a[0] == 'scan' else (0, 1)
        col = im['metal'][y0:y1, xc - 1:xc + 2, :3].astype(float).mean(axis=1)
        ok = (col[:, 0] - col[:, 1] >= 30) & (col[:, 0] >= 110)
        rows, st = [], None
        for i, v in enumerate(list(ok) + [False]):
            if v and st is None:
                st = i
            if not v and st is not None:
                if i - st >= 10:
                    rows.append((y0 + st, y0 + i - 1))
                st = None

        def rowline(k, y, r):
            return im[k][y - 1:y + 2, xc - r:xc + r + 1, :3].astype(float).mean(axis=0)

        def minima(v, x0, thr=115):
            out = []
            for i in range(1, len(v) - 1):
                if v[i] < thr and v[i] <= v[i - 1] and v[i] < v[i + 1]:
                    out.append('%d:%d' % (x0 + i, round(v[i])))
            return ' '.join(out) or '-'

        def height(k, x, y):
            c = im[k][y - 20:y + 21, x - 1:x + 2, 0].astype(float).mean(axis=1)
            n = int(np.argmin(c[:20])); s_ = 21 + int(np.argmin(c[21:]))
            return s_ - n

        if a[0] == 'at':
            rows = [(int(v) - 6, int(v) + 6) for v in a[2:]]
        print('gap x = %d: %d rows' % (xc, len(rows)))
        for ya, yb in rows:
            y = (ya + yb) // 2
            cl = rowline('acid1b', y, reach)[:, 0]
            m2 = rowline('metal', y, inner)[:, 0]
            m1 = rowline('metal1', y, inner)[:, 0]
            ac = rowline('acid', y, reach)[:, 0]
            fl = rowline('acid', y + 21, reach)[:, 0]
            print('  y %5d h%3d | clean %3d at %d | m2 %3d  m1 %3d | acid %-22s fld %-22s | w2 metal %d/%d/%d acid %d/%d/%d'
                  % (y, yb - ya + 1, cl.min(), xc - reach + int(cl.argmin()), m2.min(), m1.min(),
                     minima(ac, xc - reach), minima(fl, xc - reach),
                     height('metal', xc - 4, y), height('metal', xc, y), height('metal', xc + 4, y),
                     height('acid', xc - 4, y), height('acid', xc, y), height('acid', xc + 4, y)))
        return
    for t in a:
        x, y = (int(v) for v in t.split(','))
        for what, f, o in (('along the row, x', along, x), ('across the row, y', across, y)):
            print('%d,%d  %s %d..%d step %d' % (x, y, what, o - half, o + half, step))
            p = {k: f(k, x, y) for k in F}
            line('acid1b R', [v[0] for v in p['acid1b']])
            line('acid R', [v[0] for v in p['acid']])
            line('acid R-G', [v[0] - v[1] for v in p['acid']])
            line('metal R', [v[0] for v in p['metal']])
            line('metal B', [v[2] for v in p['metal']])
            line('metal1 R', [v[0] for v in p['metal1']])


if __name__ == '__main__':
    main()
