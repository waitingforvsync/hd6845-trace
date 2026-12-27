#!/usr/bin/env python3
"""Two loose ends of rdp3's cells at every copy (text): the west end of T5's bar in rdp3_xor against the
VSS strip beside it, and the flanks of the latch's thin track x 14886 (AMB-3's "strap").

usage: rdp3_ends.py t5 [--raw N]
       rdp3_ends.py strap [--fw X] [--fe X]

Re-read items R66 and R71 (tracing guide, traps 29 and 42). In each comparator cell the bar
`P 14569,12062:14752,12085` (the gate of T5, node `_nor`) ends 7 px east of the VSS strip of the
next slice west (`D 14930,11963:14952,12100` of that slice's cell, x 14540-14562 at the master).
Both lie under a ground rail, where the clean shot (chip 1, cache/acid1b.npy) is protected:
diffusion tan, poly salmon, field grey-khaki under the rail's middle. Is the bar tied to the strip
(a buried-contact box), does it cross it (a gate), or does it end free?

For every copy, at the master's coordinates moved by the copy's offset:

  dark   the dark run (mean of R, G, B under 105) along the bar's centre row (y 12073) between
         the strip and the bar, from x to x, and its width; then the same on the control row
         27 px north (y 12046), where the strip has no poly beside it
  next   the clean shot's R/G/B 3-5 px east of that run: on the bar's row (poly: red over green
         by 40 or more) and on the control row (field: red about equal to green)
  strip  down the strip's centre line (x 14551): R/G/B on the control rows (y 12040-12056) and
         on the bar's rows (y 12066-12081), in the clean shot and in chip 1's fringed stripped
         shot (cache/acid1.npy), and the darkest row of each from y 12060 to y 12088 (a box's
         outline or a poly's edge across the strip is a line under about 110 in both)

The copy at the west end of each band (dx -782) has no slice west of it, so no strip: its bar
ends under the first rail with nothing beside it, and its numbers show what the end of this
bar looks like by itself. --raw N prints copy N's bar row and strip column sample by sample.

strap (re-read item R73, trap 11): the latch cell rdp3_lat has a thin metal on x 14886 (edge lines
x 14879 and x 14900 at the master) with no contact, as long as the cell; in slice s7 of rows RA
and RB the same track is the through line x 16838 (`db_b7`). For each of the 21 copies, in the
MASTER's y (a copy of rows RA and RB is the master upside down: die y = 26300 - master y + dy),
the stretches of 4 px or more in which BOTH metal shots have metal's yellow on a column beside
the track: west x 14871, east x 14908 (--fw, --fe give others), by tools/mra_strap.py's test (3x3
mean: chip 2 red 180 and green 148 or more, chip 1 red 158 and green 122 or more). An arm leaving
the track shows as a stretch that the other copies do not have at that master y; what every copy
has is other metal of the cell. It finds only an arm as bright as its host: "none" proves little
by itself, and the copies are also compared on a view (tools/mosaic.py).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ac = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
a1 = np.load(os.path.join(ROOT, 'cache', 'acid1.npy'), mmap_mode='r')
# the sixteen @inst rdp3_xor lines of trace/rdp3.txt (the master itself is 0,0)
OFFS = [('r1c_b7', -782, 0), ('r1c_b0', -391, 0), ('r1c_b1', 0, 0), ('r1c_b2', 390, 0), ('r1c_b3', 780, -1),
        ('r1c_b4', 1170, -1), ('r1c_b5', 1560, -1), ('r1c_b6', 1951, -1),
        ('r2c_b7', -782, -846), ('r2c_b0', -391, -846), ('r2c_b1', 0, -846), ('r2c_b2', 390, -846),
        ('r2c_b3', 780, -847), ('r2c_b4', 1170, -846), ('r2c_b5', 1560, -847), ('r2c_b6', 1951, -846)]


def patch(img, x, y, rx=1, ry=1):
    return np.asarray(img[y - ry:y + ry + 1, x - rx:x + rx + 1, :3], dtype=float).mean(axis=(0, 1))


def dark_run(y, dx, dy):
    """The dark run on row y between x 14554 and x 14578: (x0, x1) or None."""
    xs = range(14554 + dx, 14579 + dx)
    lum = [patch(ac, x, y + dy, 0, 1).mean() for x in xs]
    best = None
    s = None
    for i, v in enumerate(lum + [999]):
        if v < 105 and s is None:
            s = i
        elif v >= 105 and s is not None:
            if best is None or i - s > best[1] - best[0]:
                best = (s, i)
            s = None
    if best is None:
        return None
    return xs[0] + best[0], xs[0] + best[1] - 1


def rgb(c):
    return '%3d/%3d/%3d' % tuple(int(round(v)) for v in c)


LAT = [('ar0', -390, 0, 0), ('ar1', 0, 0, 0), ('ar2', 390, 0, 0), ('ar3', 780, 0, 0), ('ar4', 1170, 0, 0)]
for row, dys in (('r1', (-853, -853, -853, -853, -854, -854, -854, -854)), ('r2', (-1699, -1699, -1699, -1699, -1700, -1699, -1700, -1699))):
    for bit, dx, dy in zip((7, 0, 1, 2, 3, 4, 5, 6), (-782, -391, 0, 390, 780, 1170, 1560, 1951), dys):
        LAT.append(('%s_b%d' % (row, bit), dx, dy, 1))


def strap(a):
    m2 = np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r')
    m1 = np.load(os.path.join(ROOT, 'cache', 'metal1.npy'), mmap_mode='r')
    fw = int(a[a.index('--fw') + 1]) if '--fw' in a else 14871
    fe = int(a[a.index('--fe') + 1]) if '--fe' in a else 14908

    def yellow(x, y):
        c2 = patch(m2, x, y)
        c1 = patch(m1, x, y)
        return c2[0] >= 180 and c2[1] >= 148 and c1[0] >= 158 and c1[1] >= 122

    print('master y 13012-13277; flank columns west x %d, east x %d (plus dx)' % (fw, fe))
    for tag, dx, dy, flip in LAT:
        out = []
        for name, fx in (('west', fw), ('east', fe)):
            runs = []
            s = None
            for ym in list(range(13012, 13278)) + [None]:
                v = False
                if ym is not None:
                    y = (26300 - ym + dy) if flip else (ym + dy)
                    v = yellow(fx + dx, y)
                if v and s is None:
                    s = ym
                elif not v and s is not None:
                    if ym is None or ym - s >= 4:
                        runs.append('%d-%d' % (s, (ym or 13278) - 1))
                    s = None
            out.append('%s: %s' % (name, ' '.join(runs) or 'none'))
        print('%-6s dx %5d  %s | %s' % (tag, dx, out[0], out[1]))


def main():
    a = sys.argv[1:]
    if a and a[0] == 'strap':
        return strap(a)
    if not a or a[0] != 't5':
        sys.exit(__doc__)
    raw = int(a[a.index('--raw') + 1]) if '--raw' in a else None
    print('copy     dx    bar row: dark x-x (w)  next        | control row: dark (w)  next        | strip clean: control  bar rows  darkest | fringed: control  bar rows  darkest')
    for n, (tag, dx, dy) in enumerate(OFFS):
        out = []
        for y in (12073, 12046):
            r = dark_run(y, dx, dy)
            if r is None:
                out.append('none                 %s' % rgb(patch(ac, 14574 + dx, y + dy, 1, 1)))
            else:
                nx = np.mean([patch(ac, x, y + dy, 0, 1) for x in range(r[1] + 3, r[1] + 6)], axis=0)
                out.append('%d-%d (%2d)  %s' % (r[0] - dx, r[1] - dx, r[1] - r[0] + 1, rgb(nx)))
        st = []
        for img in (ac, a1):
            ctl = np.mean([patch(img, 14551 + dx, y + dy, 2, 0) for y in range(12040, 12057)], axis=0)
            bar = np.mean([patch(img, 14551 + dx, y + dy, 2, 0) for y in range(12066, 12082)], axis=0)
            dk = min(patch(img, 14551 + dx, y + dy, 2, 0).mean() for y in range(12060, 12089))
            st.append('%s  %s  %3d' % (rgb(ctl), rgb(bar), dk))
        print('%-7s %5d   %s | %s | %s | %s' % (tag, dx, out[0], out[1], st[0], st[1]))
        if raw == n:
            for x in range(14546 + dx, 14586 + dx, 2):
                print('   row  x %d (master %d)  clean %s  fringed %s' % (x, x - dx, rgb(patch(ac, x, 12073 + dy, 0, 1)), rgb(patch(a1, x, 12073 + dy, 0, 1))))
            for y in range(12036 + dy, 12106 + dy, 3):
                print('   col  y %d (master %d)  clean %s  fringed %s' % (y, y - dy, rgb(patch(ac, 14551 + dx, y, 2, 0)), rgb(patch(a1, 14551 + dx, y, 2, 0))))


main()
