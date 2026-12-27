#!/usr/bin/env python3
"""The two ends of the hold device's strip in the latch cell rdp3_lat, at every copy in trace/rdp3.txt (text).

usage: rdp3_hold.py east
       rdp3_hold.py west [--verbose]
       rdp3_hold.py fringe
       rdp3_hold.py rows COPY X0 X1 Y0 Y1 [LAYER]

Re-read item R12 (rdp3 run 7, 2026-12-27). The cell's hold device is a poly block (master x 14727-14809, y
13206-13255, tied to ground) over a diffusion strip y 13224-13246 that runs from the feedback land (node a: x
14680-14724, y 13214-13244, under the thin track x 14702-14722) to the output land (q: x 14820-14868, y
13197-13243, under the strap x 14824-14858). Each end of the strip lies under a metal's edge line: the west one
under the track's east edge (x 14722-14728), the east one under the supply rail's east edge (x 14806-14814). Is
the strip one diffusion with each land?

Copies: the five of row AR (upright) and the sixteen of rows RA and RB (the master upside down: die y = 26300 -
master y + dy), read from the @inst lines. All coordinates printed are the master's.

east: beyond the rail's edge line there is a gap of bare ground about 8 px wide (x 14815-14822) before the strap.
  The output land's west outline runs down that gap (x 14819-14823 at the master). Per copy, for each metal shot:
    above   the darkest column mean of x 14816-14824 over the rows y 13199-13215 (beside the land, above the
            strip): the land's west outline
    strip   the same over the strip's rows y 13228-13238: no outline if the strip enters the land there
    below   the same over y 13249-13259 (below the land: bare field, no outline)
  as brightness (R+G+B)/3, then the clean shot's red minus green in the gap (x 14811-14817) on the rows above
  (field in the gap is green there: negative) and on the strip's rows (diffusion under a margin: positive).
west [--verbose]: the clean shot is protected for about 10 px beyond the track's edge and has no metal edge line
  there (its rows through the poly band at the cell's foot, y 13257-13263, are flat salmon from under the track to
  x 14726). Per copy, from a mean over the strip's rows y 13229-13238:
    land    the clean shot's red and red minus green under the track (x 14710-14716): the feedback land
    dip     the lowest red between x 14718 and x 14728, with its x: the line or lines between land and block
    block   the highest red of x 14726-14732 with its red minus green: the block's poly over the strip
  then a control on the same land:
    land's top outline   the lowest red down the columns x 14711-14716 from y 13206 to y 13224, with its y: the
            land's own edge against field, under the middle of the track (a certain diffusion outline)
  --verbose prints the row profiles (strip, and the band rows) every 2 px from x 14706 to x 14746 as well.
fringe: the west junction in chip 1's fringed stripped shot (cache/acid1.npy), where field is green or neutral and
  poly, diffusion and edges are red (tools/larr_hjoin.py fringe is the pattern). Per copy, red minus green of a
  mean over the rows, per column:
    junction  the lowest value of x 14716-14728 on the strip's rows y 13229-13238 (is any column field there?)
    field     the median and the highest value of x 14708-14724 on the rows y 13198-13203, above the cell, where
              the same track lies over field: the control, which must read field (about 0 or below) at that copy
  A copy whose control's median is over +8 is marked `control fails`: the test says nothing there.
rows: the rows Y0..Y1 of copy number COPY (as `east` numbers them) from X0 to X1 at 1 px, in LAYER (metal,
  metal1, acid1b, acid, acid1; default acid1b): R-G of the clean and stripped shots as a signed digit pair, or
  brightness/16 as a hex digit for the metal shots. For reading one junction pixel by pixel.

It prints colours and lines; what they mean is argued in notes/blocks/rdp3.md, "Run 7". Run from the repository's root.
"""
import os
import re
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal', 'metal1': 'metal1', 'acid1b': 'acid1b', 'acid': 'acid_aligned', 'acid1': 'acid1'}
_A = {}


def shot(name):
    if name not in _A:
        _A[name] = np.load(os.path.join(ROOT, 'cache', F[name] + '.npy'), mmap_mode='r')
    return _A[name]


def copies():
    out = [('ar1', 0, 0, False)]
    for line in open(os.path.join(ROOT, 'trace', 'rdp3.txt')):
        m = re.match(r'@inst rdp3_lat (-?\d+),(-?\d+)( mx=14790 rot=180 o=14790,13150)? tag=(\S+)', line)
        if m:
            out.append((m.group(4), int(m.group(1)), int(m.group(2)), bool(m.group(3))))
    return out


def patch(name, cp, x0, x1, y0, y1):
    """master rectangle x0..x1, y0..y1 (inclusive) of copy cp as an array [row (master order), col, 3]"""
    _, dx, dy, flip = cp
    img = shot(name)
    if flip:
        a = img[26300 - y1 + dy:26300 - y0 + dy + 1, x0 + dx:x1 + dx + 1, :3][::-1]
    else:
        a = img[y0 + dy:y1 + dy + 1, x0 + dx:x1 + dx + 1, :3]
    return np.array(a, dtype=float)


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('east', 'west', 'fringe', 'rows'):
        sys.exit(__doc__)
    cps = copies()
    if args[0] == 'east':
        print('copy        chip 2: above strip below | chip 1: above strip below | clean R-G in the gap: above, strip')
        for i, cp in enumerate(cps):
            parts = []
            for name in ('metal', 'metal1'):
                v = []
                for y0, y1 in ((13199, 13215), (13228, 13238), (13249, 13259)):
                    a = patch(name, cp, 14816, 14824, y0, y1).mean(axis=2).mean(axis=0)
                    v.append(int(a.min()))
                parts.append('%4d %4d %4d' % tuple(v))
            c = []
            for y0, y1 in ((13199, 13215), (13228, 13238)):
                a = patch('acid1b', cp, 14811, 14817, y0, y1).mean(axis=(0, 1))
                c.append(int(a[0] - a[1]))
            print('%2d %-7s        %s  |        %s  |  %+4d %+4d' % (i, cp[0], parts[0], parts[1], c[0], c[1]))
        return
    if args[0] == 'west':
        xs = list(range(14706, 14747, 2))
        verbose = '--verbose' in args
        if verbose:
            print('x:            ' + ' '.join('%4d' % (x % 1000) for x in xs))
        print('copy       land R, R-G | dip R at x | block R, R-G || land\'s top outline R at y')
        for i, cp in enumerate(cps):
            prof = {}
            for label, y0, y1 in (('strip', 13229, 13238), ('band', 13257, 13263)):
                a = patch('acid1b', cp, 14705, 14747, y0, y1).mean(axis=0)
                prof[label] = a
                if verbose:
                    r = [a[x - 14705 - 1:x - 14705 + 2, 0].mean() for x in xs]
                    d = [(a[x - 14705 - 1:x - 14705 + 2, 0] - a[x - 14705 - 1:x - 14705 + 2, 1]).mean() for x in xs]
                    print('%2d %-6s %-5s R   %s' % (i, cp[0], label, ' '.join('%4d' % v for v in r)))
                    print('                 R-G %s' % ' '.join('%4d' % v for v in d))
            a = prof['strip']
            land = a[14710 - 14705:14716 - 14705 + 1]
            seg = a[14718 - 14705:14728 - 14705 + 1, 0]
            k = int(seg.argmin())
            blk = a[14726 - 14705:14732 - 14705 + 1]
            j = int(blk[:, 0].argmax())
            top = patch('acid1b', cp, 14711, 14716, 13206, 13224).mean(axis=1)[:, 0]
            t = int(top.argmin())
            print('%2d %-6s  %4d %+4d  | %4d at %d | %4d %+4d  ||  %4d at %d' % (
                i, cp[0], land[:, 0].mean(), (land[:, 0] - land[:, 1]).mean(), seg[k], 14718 + k,
                blk[j, 0], blk[j, 0] - blk[j, 1], top[t], 13206 + t))
        return
    if args[0] == 'fringe':
        print('copy       junction: lowest R-G at x | field: median, highest R-G')
        for i, cp in enumerate(cps):
            a = patch('acid1', cp, 14716, 14728, 13229, 13238).mean(axis=0)
            d = a[:, 0] - a[:, 1]
            k = int(d.argmin())
            f = patch('acid1', cp, 14708, 14724, 13198, 13203).mean(axis=0)
            fd = f[:, 0] - f[:, 1]
            print('%2d %-6s   %+4d at %d  |  %+4d %+4d%s' % (i, cp[0], d[k], 14716 + k, np.median(fd), fd.max(),
                                                           '   control fails' if np.median(fd) > 8 else ''))
        return
    cp = cps[int(args[1])]
    x0, x1, y0, y1 = map(int, args[2:6])
    name = args[6] if len(args) > 6 else 'acid1b'
    a = patch(name, cp, x0, x1, y0, y1)
    print('copy %s, %s, x %d..%d' % (cp[0], name, x0, x1))
    for j, y in enumerate(range(y0, y1 + 1)):
        if name in ('metal', 'metal1'):
            print('%d %s' % (y, ''.join('%X' % min(15, int(v) // 16) for v in a[j].mean(axis=1))))
        else:
            print('%d %s' % (y, ' '.join('%+3d' % int(v) for v in (a[j, :, 0] - a[j, :, 1]) / 4)))


if __name__ == '__main__':
    main()
