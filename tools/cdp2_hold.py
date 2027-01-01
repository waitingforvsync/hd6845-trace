#!/usr/bin/env python3
"""The two ends of the hold device's strip in the latch cell cdp2_lat, at every copy in trace/cdp2.txt (text).

usage: cdp2_hold.py east
       cdp2_hold.py west [--verbose]
       cdp2_hold.py fringe
       cdp2_hold.py rows COPY X0 X1 Y0 Y1 [LAYER]

Re-read item R12 (cdp2 run 7, 2027-01-01). tools/rdp3_hold.py's tests at this file's twelve copies of the same
build: cdp2_lat is rdp3_lat upside down, and a feature at (x, y) of rdp3's master lies at (x - 5382, 19354 - y)
of this one (measured at both ends of the strip on the text maps of the two masters, not the 5379 / 19351 of the
notes' first run). All coordinates printed are this cell's master's (r11_b3, slice s4 of row A).

The hold device is a poly block (x 9348-9431, y 6083-6142, tied to ground) over a diffusion strip y 6113-6128
that runs from the feedback land (node a: x 9300-9346, y 6110-6138, under track b, x 9325-9347) to the output
land (q: x 9436-9490, y 6110-6160, under the strap from x 9442 on). Each end of the strip lies under a metal's
edge line: the west one under track b's east edge, the east one under the supply rail's east edge (x 9424-9431).

east: beyond the rail's edge line there is a gap of bare ground about 8 px wide (x 9433-9440) before the strap.
  The output land's west outline runs down that gap. Per copy, for each metal shot:
    beside  the darkest column mean of x 9434-9442 over the rows y 6139-6155 (beside the land, south of the
            strip): the land's west outline
    strip   the same over the strip's rows y 6116-6126: no outline if the strip enters the land there
    beyond  the same over y 6095-6105 (north of the land: bare field, no outline)
  as brightness (R+G+B)/3, then the clean shot's red minus green in the gap (x 9429-9435) on the rows beside
  (field in the gap is green there: negative), on the strip's rows (diffusion under a margin: positive) and on
  the rows beyond, where the block's poly ends at the same x over field (the control for "it is the poly's end
  that is not green": green there too, if what is positive on the strip's rows is the diffusion).
west [--verbose]: the clean shot is protected for about 10 px beyond the track's edge and has no metal edge line
  there. Per copy, from a mean over the strip's rows y 6116-6125:
    land    the clean shot's red and red minus green under the track (x 9328-9334): the feedback land
    dip     the lowest red between x 9336 and x 9346, with its x: the line or lines between land and block
    block   the highest red of x 9344-9350 with its red minus green: the block's poly over the strip
  then a control on the same land:
    land's south outline   the lowest red down the columns x 9329-9334 from y 6130 to y 6148, with its y: the
            land's own edge against field, under the middle of the track (a certain diffusion outline)
  --verbose prints the row profiles (strip, and the rows y 6091-6097 through the poly band along the cell's top,
  where the same poly lies over field) every 2 px from x 9324 to x 9364 as well.
fringe: the west junction in chip 1's fringed stripped shot (cache/acid1.npy), where field is green or neutral and
  poly, diffusion and edges are red. Per copy, red minus green of a mean over the rows, per column:
    junction  the lowest value of x 9334-9346 on the strip's rows y 6116-6125 (is any column field there?)
    field     the median and the highest value of x 9326-9342 on the rows y 6151-6156, south of the land, where
              the same track lies over field: the control, which must read field (about 0 or below) at that copy
  A copy whose control's median is over +8 is marked `control fails`: the test says nothing there.
rows: the rows Y0..Y1 of copy number COPY (as `east` numbers them) from X0 to X1 at 1 px, in LAYER (metal,
  metal1, acid1b, acid, acid1; default acid1b): R-G of the clean and stripped shots as a signed number (a quarter
  of it), or brightness/16 as a hex digit for the metal shots. For reading one junction pixel by pixel.

It prints colours and lines; what they mean is argued in notes/blocks/cdp2.md, "Run 7". Run from the repository's root.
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
    out = [('r11_b3', 0, 0)]
    for line in open(os.path.join(ROOT, 'trace', 'cdp2.txt')):
        m = re.match(r'@inst cdp2_lat (-?\d+),(-?\d+) tag=(\S+)', line)
        if m:
            out.append((m.group(3), int(m.group(1)), int(m.group(2))))
    return out


def patch(name, cp, x0, x1, y0, y1):
    """master rectangle x0..x1, y0..y1 (inclusive) of copy cp as an array [row, col, 3]"""
    _, dx, dy = cp
    return np.array(shot(name)[y0 + dy:y1 + dy + 1, x0 + dx:x1 + dx + 1, :3], dtype=float)


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('east', 'west', 'fringe', 'rows'):
        sys.exit(__doc__)
    cps = copies()
    if args[0] == 'east':
        print('copy        chip 2: beside strip beyond | chip 1: beside strip beyond | clean R-G in the gap: beside, strip, beyond')
        for i, cp in enumerate(cps):
            parts = []
            for name in ('metal', 'metal1'):
                v = []
                for y0, y1 in ((6139, 6155), (6116, 6126), (6095, 6105)):
                    a = patch(name, cp, 9434, 9442, y0, y1).mean(axis=2).mean(axis=0)
                    v.append(int(a.min()))
                parts.append('%4d %4d %4d' % tuple(v))
            c = []
            for y0, y1 in ((6139, 6155), (6116, 6126), (6095, 6105)):
                a = patch('acid1b', cp, 9429, 9435, y0, y1).mean(axis=(0, 1))
                c.append(int(a[0] - a[1]))
            print('%2d %-7s        %s  |        %s  |  %+4d %+4d %+4d' % (i, cp[0], parts[0], parts[1], c[0], c[1], c[2]))
        return
    if args[0] == 'west':
        xs = list(range(9324, 9365, 2))
        verbose = '--verbose' in args
        if verbose:
            print('x:            ' + ' '.join('%4d' % (x % 1000) for x in xs))
        print('copy       land R, R-G | dip R at x | block R, R-G || land\'s south outline R at y')
        for i, cp in enumerate(cps):
            prof = {}
            for label, y0, y1 in (('strip', 6116, 6125), ('band', 6091, 6097)):
                a = patch('acid1b', cp, 9323, 9365, y0, y1).mean(axis=0)
                prof[label] = a
                if verbose:
                    r = [a[x - 9323 - 1:x - 9323 + 2, 0].mean() for x in xs]
                    d = [(a[x - 9323 - 1:x - 9323 + 2, 0] - a[x - 9323 - 1:x - 9323 + 2, 1]).mean() for x in xs]
                    print('%2d %-6s %-5s R   %s' % (i, cp[0], label, ' '.join('%4d' % v for v in r)))
                    print('                 R-G %s' % ' '.join('%4d' % v for v in d))
            a = prof['strip']
            land = a[9328 - 9323:9334 - 9323 + 1]
            seg = a[9336 - 9323:9346 - 9323 + 1, 0]
            k = int(seg.argmin())
            blk = a[9344 - 9323:9350 - 9323 + 1]
            j = int(blk[:, 0].argmax())
            top = patch('acid1b', cp, 9329, 9334, 6130, 6148).mean(axis=1)[:, 0]
            t = int(top.argmin())
            print('%2d %-6s  %4d %+4d  | %4d at %d | %4d %+4d  ||  %4d at %d' % (
                i, cp[0], land[:, 0].mean(), (land[:, 0] - land[:, 1]).mean(), seg[k], 9336 + k,
                blk[j, 0], blk[j, 0] - blk[j, 1], top[t], 6130 + t))
        return
    if args[0] == 'fringe':
        print('copy       junction: lowest R-G at x | field: median, highest R-G')
        for i, cp in enumerate(cps):
            a = patch('acid1', cp, 9334, 9346, 6116, 6125).mean(axis=0)
            d = a[:, 0] - a[:, 1]
            k = int(d.argmin())
            f = patch('acid1', cp, 9326, 9342, 6151, 6156).mean(axis=0)
            fd = f[:, 0] - f[:, 1]
            print('%2d %-6s   %+4d at %d  |  %+4d %+4d%s' % (i, cp[0], d[k], 9334 + k, np.median(fd), fd.max(),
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
