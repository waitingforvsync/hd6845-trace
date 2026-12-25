#!/usr/bin/env python3
"""Re-read item R16 in `ur` (run 8, 2026-12-24): `tools/mra_r16.py` run at this block's nine copies of
the counter row instead of the mid-right array's nineteen.

usage: .venv/bin/python tools/ur_r16.py --channels
       .venv/bin/python tools/ur_r16.py [N ...] [--rows c4l3,sl0|all] [--layers metal,acid] [--brief]
       .venv/bin/python tools/ur_r16.py --cut row|col C P0 P1 [--rows ...] [--layers ...]

Everything is `tools/mra_r16.py`'s (read its docstring): the channels are those drawn in the master
row r5 of `trace/mra.txt`, cuts are given in the master's coordinates, and each is moved to a row of
this block by that row's `@inst` offset in `trace/ur.txt` (dx -8807; dy below). The default row is
`sl1`. What the master does not hold (this block's own gates: the five reset pull-downs east of the
sl rows, the two carry-in loads) is not looked at here: `tools/wl_edges.py` at their places.

With `--ckgen` as the first argument the same is done for the clock generator instead (`wl_ckgen`,
master in `trace/wl.txt`, window x 11085-11670, y 7885-8905): rows `rc` (the master, the row
counter's generator) and `lc` (this block's copy, dx -8828, dy -1171; the default).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mra_r16

mra_r16.TAGS = 'c4l3 c4l2 c4l1 c4l0 sl4 sl3 sl2 sl1 sl0'.split()
mra_r16.DY = [-3339, -2862, -2384, -1907, -1343, -866, -389, 88, 566]
mra_r16.DX = [-8807] * 9

if __name__ == '__main__':
    if '--ckgen' in sys.argv:
        sys.argv.remove('--ckgen')
        mra_r16.TAGS, mra_r16.DY, mra_r16.DX = ['rc', 'lc'], [0, -1171], [0, -8828]
        mra_r16.X0, mra_r16.Y0, mra_r16.X1, mra_r16.Y1 = 11085, 7885, 11670, 8905
        if '--rows' not in sys.argv:
            sys.argv += ['--rows', 'lc']
    if '--rows' not in sys.argv:
        sys.argv += ['--rows', 'sl1']
    mra_r16.main()
