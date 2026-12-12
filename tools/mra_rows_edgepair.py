#!/usr/bin/env python3
"""tools/eof_edgepair.py at the same place of every row of the counter array (`mra` run 10; R63, R8, trap 27).

usage: mra_rows_edgepair.py XW XE Y0 Y1 [--only r0,r5,...] [--ur] [--full] [options passed on to eof_edgepair.py]

XW, XE, Y0, Y1 are in the MASTER's coordinates (row r5 of `trace/mra.txt`): the x of a thin vertical
metal's two edge lines and the rows of one stretch of it. The tool runs `tools/eof_edgepair.py` on that
stretch in each of the nineteen rows r0-r18 (the master's place plus the row's dx, dy, as `trace/mra.txt`
places `mra_col3`) and prints one block per row, `--brief` unless --full is given. --only names rows.
--ur runs it on the nine copies of the cell that `trace/ur.txt` places instead (c4l3..c4l0, sl4..sl0:
dx -8807): the control where another metal, or none, lies over the same box (`sl0`: no line A, L2 or L3).

Everything else is passed on: --layers acid1b (which lines belong to what lies beneath), --shifts=...
(the pair moved sideways), --win, --d, --rows. The calls the notes cite are written there in full.
Run it as the other tools: tools/t.sh mra mra_rows_edgepair.py ...
"""
import os, subprocess, sys

ROWS = [('r0', 0, -2646), ('r1', 0, -2169), ('r2', 0, -1692), ('r3', 0, -1215), ('r4', 0, -477),
        ('r5', 0, 0), ('r6', 0, 477), ('r7', 0, 1040), ('r8', 1, 1518), ('r9', 1, 1995),
        ('r10', 1, 2472), ('r11', 1, 3123), ('r12', 1, 3601), ('r13', 1, 4077), ('r14', 1, 4554),
        ('r15', 1, 5097), ('r16', 1, 5574), ('r17', 1, 6051), ('r18', 2, 6528)]
UR = [('c4l3', -8807, -3339), ('c4l2', -8807, -2862), ('c4l1', -8807, -2384), ('c4l0', -8807, -1907),
      ('sl4', -8807, -1343), ('sl3', -8807, -866), ('sl2', -8807, -389), ('sl1', -8807, 88),
      ('sl0', -8807, 566)]


def main():
    a = sys.argv[1:]
    only = None
    if '--only' in a:
        i = a.index('--only'); only = set(a[i + 1].split(',')); del a[i:i + 2]
    rows = ROWS
    if '--ur' in a:
        a.remove('--ur'); rows = UR
    brief = ['--brief']
    if '--full' in a:
        a.remove('--full'); brief = []
    xw, xe, y0, y1 = (int(v) for v in a[:4])
    rest = a[4:]
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    for name, dx, dy in rows:
        if only and name not in only:
            continue
        print('== %s  x %d, %d  y %d-%d' % (name, xw + dx, xe + dx, y0 + dy, y1 + dy), flush=True)
        out = subprocess.run([sys.executable, tool, str(xw + dx), str(xe + dx), str(y0 + dy), str(y1 + dy)] + brief + rest,
                             capture_output=True, text=True).stdout
        # drop eof_edgepair's heading line: the block's own heading says the same
        print('\n'.join(l for l in out.splitlines() if not l.startswith('edge lines expected')), flush=True)


if __name__ == '__main__':
    main()
