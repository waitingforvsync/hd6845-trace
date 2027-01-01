#!/usr/bin/env python3
"""Re-read item R21 in `clock`: is a drawn poly that lies in the open, or in the gap between two
metals, poly in the two metal shots, or bare ground (diffusion or field)?

usage: .venv/bin/python tools/clock_r21.py gaps [--block clock] [--seg N] [--all]
       .venv/bin/python tools/clock_r21.py pt NAME=X0,Y0:X1,Y1 [NAME=... ...]
       .venv/bin/python tools/clock_r21.py boxes [--block clock]

R21's lesson (`dpad`, then `pads` run 3): in a 20-25 px gap between two metals the two metals'
edge lines frame whatever lies in it, and the clean shot shows only a dark bar there, so bare
diffusion was drawn as a poly strip. What decides is the colour between the lines in both
metal shots: open poly is orange (blue low), bare ground has more blue.

`--block` takes a trace file's name or a package's (`pads`: all its files, tools/packages.py). The
block's items are all that its files draw or place, copies of another block's cells included (their
source reads `busc.txt:N <- dpad.txt:M`), and the copies of its own cells that other files place.
Until 2027-01-01 the copies of other blocks' cells were left out, without a word (`busc` run 4).

`gaps`: every drawn `P` item of the block (cell copies included; `?P` too), cut into pieces of
at most N px along its long side (default 60). Of each piece the pixels are taken that lie
4 px or more inside the item, 5 px or more from every drawn metal of any trace file, are not
metal-yellow (R >= 185 and G >= 150) in that shot and are not dark (R < 120: edge lines). For
each chip's metal shot: the number of such pixels and their median R G B. A piece is listed
when it has 25 such pixels or more in a shot; `--all` lists every piece, otherwise only those
whose median blue is at or above the shot's limit (chip 2: 70, chip 1: 60), with a count of the
rest. The limits are set between this block's own controls (notes/blocks/clock.md, "Run 6"):
they are not the guide's figures for other parts of the die. Chip 2's limit is tight: certain poly
in the driver logic reads blue 70-72 on 20 px stretches (`--seg 20` lists them), so a listed
piece is read in chip 1's column before it is taken for bare ground.

`pt`: the same measure for rectangles you name (controls: a certain open poly, bare diffusion
and field, in a gap of the same kind where there is one). No erosion, no metal mask: choose the
rectangle inside the gap yourself. Also prints the chip-2 stripped shot and the clean shot.

`boxes`: every drawn `B` item of the block (cell copies included): its rectangle, how much of
it lies under drawn metal, how much of it is bright green in the clean shot (green over red by
10 or more and green 140 or more: the colour of open diffusion there, which is what `dpad`'s
false box was), and the darkest line met on each of its four sides in chip 2's metal shot and
stripped shot (the minimum of (R+G+B)/3 over a band 6 px either side of the drawn edge, each
row or column of the band averaged along the side first): a buried-contact box has a heavy
line (under about 45) on the sides where no wire enters it.

Limits: it reads colour only. A poly's colour does not say what lies under it; a piece with
few pixels (a gap whose two edge lines nearly meet) is not read at all and is counted as
"not read"; dirt reads as anything. A listed piece is a place to look at, not a finding.
"""
import os
import sys
os.environ.pop('TRACE', None)
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
import tracelib
import packages

LIMIT = {'metal': 70, 'metal1': 60}


def raster(geoms, x0, y0, w, h):
    m = np.zeros((h, w), np.uint8)
    for g in geoms:
        polys = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
        for p in polys:
            if p.geom_type != 'Polygon':
                continue
            pts = np.array([[round(x - x0), round(y - y0)] for x, y in p.exterior.coords], np.int32)
            cv2.fillPoly(m, [pts], 1)
    return m


def grow(m, n):
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (2 * n + 1, 2 * n + 1))
    return cv2.dilate(m, k)


def shrink(m, n):
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (2 * n + 1, 2 * n + 1))
    return cv2.erode(m, k)


def of_block(tr, block, layer):
    """The items of one layer that the block's files draw or place, and the copies of its cells elsewhere."""
    names = {packages.stem(block), *packages.files(block)}
    names = {n for n in names if packages.is_file(n)}
    if not names:
        sys.exit('%s: no trace file and no package of that name' % block)
    return [it for it in tr.items if it.layer == layer and
            (it.block in names or packages.stem(it.src.split(':')[0]) in names)]


def gaps(a):
    block, seg, every = 'clock', 60, '--all' in a
    if '--block' in a:
        block = a[a.index('--block') + 1]
    if '--seg' in a:
        seg = int(a[a.index('--seg') + 1])
    tr = tracelib.Trace()
    mine = of_block(tr, block, 'P')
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
                if med[2] >= LIMIT[s]:
                    flag = True
            if horiz:
                where = 'x %5d-%5d y %5d-%5d' % (x0 + a0, x0 + a1, by0, by1)
            else:
                where = 'x %5d-%5d y %5d-%5d' % (bx0, bx1, y0 + a0, y0 + a1)
            if not read:
                unread += 1
            elif not flag:
                clean += 1
            if every or flag:
                shown += flag
                print('%s %-22s %s%s   %s   %s' % ('*' if flag else ' ', it.src.replace('trace/', ''),
                                                  '?' if it.uncertain else ' ', where, row[0], row[1]))
    print('pieces listed (median blue at or above the limit in a shot): %d; read and below the limit in both: %d; '
          'not read (under metal, or under 25 px in both shots): %d' % (shown, clean, unread))


def pt(a):
    print('%-14s %-23s  %-18s %-18s %-18s %-18s' % ('name', 'rectangle', 'metal', 'metal1', 'acid', 'acid1b'))
    for t in a:
        name, r = t.split('=')
        p, q = r.split(':')
        x0, y0 = [int(v) for v in p.split(',')]
        x1, y1 = [int(v) for v in q.split(',')]
        out = []
        for s in ('metal', 'metal1', 'acid', 'acid1b'):
            im = view.raw(s, x0, y0, x1 - x0, y1 - y0).astype(np.float32).reshape(-1, 3)
            if s in ('metal', 'metal1'):
                keep = im[im[:, 0] >= 120]
                im = keep if len(keep) >= 9 else im
            out.append('%3d %3d %3d (%4d)' % (*np.median(im, axis=0), len(im)))
        print('%-14s %-23s  %s' % (name, r, '  '.join(out)))


def boxes(a):
    block = 'clock'
    if '--block' in a:
        block = a[a.index('--block') + 1]
    tr = tracelib.Trace()
    mine = of_block(tr, block, 'B')
    print('%-26s %-25s %6s %6s  %-23s %-23s' % ('item', 'rectangle', 'metal%', 'green%', 'metal W E N S', 'acid W E N S'))
    for it in sorted(mine, key=lambda i: (i.geom.bounds[1], i.geom.bounds[0])):
        x0, y0, x1, y1 = [int(round(v)) for v in it.geom.bounds]
        w, h = x1 - x0, y1 - y0
        near = tr.query(x0, y0, x1, y1)
        M = raster([i.geom for i in near if i.layer == 'M'], x0, y0, w, h)
        c = view.raw('acid1b', x0, y0, w, h).astype(np.float32)
        green = (c[..., 1] - c[..., 0] >= 10) & (c[..., 1] >= 140)
        out = []
        for s in ('metal', 'acid'):
            im = view.raw(s, x0 - 6, y0 - 6, w + 12, h + 12).astype(np.float32).mean(2)
            west = im[6:-6, 0:13].mean(0).min()
            east = im[6:-6, -13:].mean(0).min()
            north = im[0:13, 6:-6].mean(1).min()
            south = im[-13:, 6:-6].mean(1).min()
            out.append('%3d %3d %3d %3d        ' % (west, east, north, south))
        print('%-26s %5d,%5d:%5d,%5d   %5.0f  %5.0f  %s %s' % (
            it.src.replace('trace/', ''), x0, y0, x1, y1, 100 * M.mean(), 100 * green.mean(), out[0], out[1]))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('gaps', 'pt', 'boxes'):
        sys.exit(__doc__)
    {'gaps': gaps, 'pt': pt, 'boxes': boxes}[a[0]](a[1:])
