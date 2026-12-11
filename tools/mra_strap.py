#!/usr/bin/env python3
"""The metal over the chain poly in the mid-right array's chain column, row by row, as text.

usage: mra_strap.py [--thr N] [--min N] [--x0 X --x1 X] [--y0 Y --y1 Y] [--centres | --flanks [--fw X --fe X]] [ROW ...]

The chain column of the counter array (`notes/blocks/mra.md`) has a metal over the chain poly
(x about 11967-11989) that the first run drew as one separate strap per row. This prints, for
each of the nineteen rows r0-r18 (or the rows named), in the MASTER's coordinates (row r5; a
row's own y is the master's plus its dy, printed), the stretches of y 9950-10430 in which
neither metal shot reaches the threshold anywhere across x X0-X1 (default 11964-11994, plus the
row's dx): the brightest 3x3 mean of the red channel, as `tools/tl3_thin.py` takes it. One row
period is 477 px, so the 480 px from y 9950 cover a whole row: the strap's foot from the row
above (to y 9993), the thin neck beside INV1's load gate (y 9993-10160), the strap's head
(y 10168), its jog (y 10250) and its body.

A stretch that every row has at the same master y, 8-13 px long, is the bar of an edge under
the metal (traps 3 and 27 of the tracing guide); a stretch that only some rows have, or a long
one, is a place to look at. It decides nothing by itself.

--centres prints instead, every 6 px of y, the x extent of the bright run (red over the
threshold) in each metal shot: where the metal's body lies, for drawing it.

--flanks prints instead, per row, the stretches of 4 px or more in which BOTH metal shots have
metal's yellow (3x3 mean: chip 2 red 180 and green 148 or more, chip 1 red 158 and green 122 or
more; --thr is not used) on a column beside the line: west x 11951, east x 12000 (plus dx; --fw
and --fe give other columns). A metal arm leaving the line shows as
a stretch that the other rows do not have at that master y; what every row has is other metal
or bare ground bright in both chips. Like `tools/eof_marm.py` it finds only an arm as bright as
its host, and none where it is dark over an edge on the flank column: "none" proves little.

--y0 and --y1 give another range of master y (default 9950-10430); a row's range runs into the
row below, so `--y0 9900 --y1 10520` covers the routing channels below r6, r10 and r14 too; the
channel below r3 is wider (y 9306-9422 is in neither r3's range nor r4's): add `--y0 10400 --y1
10660 r3` for it.

The same works for any vertical metal through the rows, e.g. line A (x 12276-12294; it lies
10 px further east at y 10200-10300 of each row): `--x0 12272 --x1 12308 --fw 12264 --fe 12312`.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# dx, dy of each row from the master (row r5), as trace/mra.txt places mra_chain
ROWS = [('r0', 0, -2646), ('r1', 0, -2169), ('r2', 0, -1692), ('r3', 0, -1215), ('r4', 0, -477),
        ('r5', 0, 0), ('r6', 0, 477), ('r7', 0, 1040), ('r8', 1, 1518), ('r9', 1, 1995),
        ('r10', 1, 2472), ('r11', 1, 3123), ('r12', 1, 3601), ('r13', 1, 4077), ('r14', 1, 4554),
        ('r15', 1, 5097), ('r16', 1, 5574), ('r17', 1, 6051), ('r18', 2, 6528)]


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = int(a[i + 1])
        del a[i:i + 2]
        return v
    return default


def main():
    a = sys.argv[1:]
    thr = take(a, '--thr', 176)
    mn = take(a, '--min', 6)
    x0 = take(a, '--x0', 11964)
    x1 = take(a, '--x1', 11994)
    fw = take(a, '--fw', 11951)
    fe = take(a, '--fe', 12000)
    Y0 = take(a, '--y0', 9950)
    Y1 = take(a, '--y1', 10430)
    centres = '--centres' in a
    if centres:
        a.remove('--centres')
    flanks = '--flanks' in a
    if flanks:
        a.remove('--flanks')
    want = set(a)
    shots = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]

    def smooth(arr, y, xa, xb):
        blk = np.asarray(arr[y - 1:y + 2, xa - 1:xb + 2, 0], dtype=float)
        return np.convolve(blk.mean(0), np.ones(3) / 3, mode='valid')

    print('threshold %d, window x %d-%d (+dx), master y %d-%d' % (thr, x0, x1, Y0, Y1))
    for name, dx, dy in ROWS:
        if want and name not in want:
            continue
        if flanks:
            out = []
            for side, fx in (('W', fw), ('E', fe)):
                def metal(s_, y, lim):
                    m_ = np.asarray(s_[y + dy - 1:y + dy + 2, fx + dx - 1:fx + dx + 2, :3], dtype=float).mean((0, 1))
                    return m_[0] >= lim[0] and m_[1] >= lim[1]
                # metal's yellow, not only its red: open poly is as red (chip 2 about 151/104-122, chip 1 132-146/59-80)
                # and bare ground nearly so (chip 2 about 177/135, chip 1 143/109); metal is 187-215/152-181 and
                # 165-180/127-159
                on = [metal(shots[0], y, (180, 148)) and metal(shots[1], y, (158, 122)) for y in range(Y0, Y1 + 1)]
                start = None
                for i, m in enumerate(on + [False]):
                    if m and start is None:
                        start = i
                    if not m and start is not None:
                        if i - start >= 4:
                            out.append('%s %d-%d' % (side, Y0 + start, Y0 + i - 1))
                        start = None
            print('%-4s dy %5d  bright in both beside the line: %s' % (name, dy, '  '.join(out) or 'none'))
            continue
        if centres:
            print('%s (dy %d)' % (name, dy))
            for y in range(Y0, Y1 + 1, 6):
                out = []
                for s in shots:
                    k = smooth(s, y + dy, x0 + dx, x1 + dx)
                    on = np.nonzero(k >= thr)[0]
                    out.append('%d-%d' % (x0 + on[0], x0 + on[-1]) if len(on) else '  -  ')
                print('  y %5d  chip 2 %-12s chip 1 %s' % (y, out[0], out[1]))
            continue
        v = np.array([[smooth(s, y + dy, x0 + dx, x1 + dx).max() for s in shots] for y in range(Y0, Y1 + 1)])
        dark = (v < thr).all(1)
        runs, start = [], None
        for i, m in enumerate(list(dark) + [False]):
            if m and start is None:
                start = i
            if not m and start is not None:
                if i - start >= mn:
                    runs.append('%d-%d(%d)' % (Y0 + start, Y0 + i - 1, i - start))
                start = None
        print('%-4s dy %5d  dark in both: %s' % (name, dy, '  '.join(runs) or 'none'))


if __name__ == '__main__':
    main()
