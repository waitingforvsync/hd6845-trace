#!/usr/bin/env python3
"""Re-read item R21 in `busc`: `tools/clock_r21.py gaps`' measure for the poly of the cell copy that
`trace/busc.txt` places (D7's input protection, `dpad_prot`), which that tool did not list under
`--block busc` until 2027-01-01, because a copy's items carry their cell's block (`dpad`). It does now.

usage: .venv/bin/python tools/busc_r21.py [--seg N] [--limits C2,C1]

Every `P` item whose source is a line of `trace/busc.txt` (the file's own items and its `@inst`
copies), cut into pieces of at most N px (default 60) along its long side. Of each piece: the pixels
4 px or more inside the item, 5 px or more from every drawn metal of any file, not metal-yellow
(R >= 185 and G >= 150) and not dark (R < 120), in each chip's metal shot: their number and median
R G B. `*` marks a piece whose median blue is at or above a limit (default 70 in chip 2, 60 in chip
1: `tools/clock_r21.py`'s, which lie between this block's own controls too, notes/blocks/busc.md,
"Run 4"); `c` marks a piece of the cell copy.

Limits: those of `tools/clock_r21.py` (colour only; a piece with under 25 open pixels is not read).
"""
import os
import sys
os.environ.pop('TRACE', None)
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
import tracelib
from clock_r21 import raster, grow, shrink


def main(a):
    seg = int(a[a.index('--seg') + 1]) if '--seg' in a else 60
    lim = {'metal': 70, 'metal1': 60}
    if '--limits' in a:
        c2, c1 = a[a.index('--limits') + 1].split(',')
        lim = {'metal': int(c2), 'metal1': int(c1)}
    tr = tracelib.Trace()
    mine = [it for it in tr.items if it.layer == 'P' and it.src.startswith('trace/busc.txt')]
    shown = clean = unread = 0
    for it in sorted(mine, key=lambda i: (i.geom.bounds[1], i.geom.bounds[0])):
        bx0, by0, bx1, by1 = [int(round(v)) for v in it.geom.bounds]
        x0, y0, w, h = bx0 - 12, by0 - 12, bx1 - bx0 + 24, by1 - by0 + 24
        near = tr.query(x0, y0, x0 + w, y0 + h)
        M = grow(raster([i.geom for i in near if i.layer == 'M'], x0, y0, w, h), 5)
        P = shrink(raster([it.geom], x0, y0, w, h), 4)
        ims = {s: view.raw(s, x0, y0, w, h).astype(np.float32) for s in ('metal', 'metal1')}
        horiz = (bx1 - bx0) >= (by1 - by0)
        length = (bx1 - bx0) if horiz else (by1 - by0)
        n = max(1, int(np.ceil(length / seg)))
        for k in range(n):
            a0 = int(round(k * length / n)) + 12
            a1 = int(round((k + 1) * length / n)) + 12
            sel = np.zeros((h, w), bool)
            if horiz:
                sel[:, a0:a1] = True
            else:
                sel[a0:a1, :] = True
            row, flag, read = [], False, False
            for s in ('metal', 'metal1'):
                im = ims[s]
                ok = sel & (P > 0) & (M == 0) & ~((im[..., 0] >= 185) & (im[..., 1] >= 150)) & (im[..., 0] >= 120)
                c = int(ok.sum())
                if c < 25:
                    row.append('%-6s %4d px   -   -   -' % (s, c))
                    continue
                read = True
                med = np.median(im[ok], axis=0)
                row.append('%-6s %4d px %3d %3d %3d' % (s, c, *med))
                if med[2] >= lim[s]:
                    flag = True
            if horiz:
                where = 'x %5d-%5d y %5d-%5d' % (x0 + a0, x0 + a1, by0, by1)
            else:
                where = 'x %5d-%5d y %5d-%5d' % (bx0, bx1, y0 + a0, y0 + a1)
            unread += not read
            clean += read and not flag
            shown += flag
            print('%s%s %-34s %s   %s   %s' % ('*' if flag else ' ', 'c' if '<-' in it.src else ' ',
                                              it.src.replace('trace/', ''), where, row[0], row[1]))
    print('pieces at or above a limit in a shot: %d; read and below in both: %d; not read: %d' % (shown, clean, unread))


if __name__ == '__main__':
    if '-h' in sys.argv or '--help' in sys.argv:
        sys.exit(__doc__)
    main(sys.argv[1:])
