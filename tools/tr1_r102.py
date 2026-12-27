#!/usr/bin/env python3
"""Re-read item R102 in `tr1`'s row (run 4, 2026-12-27): one cut of `tools/bc3_lines.py` at each of the four latch cells.

usage: .venv/bin/python tools/tr1_r102.py row|col LO HI  C P0 P1 [C P0 P1 ...] [--cells 4,3,2,1] [--raw]

The four latch cells of the row (`trace/eof.txt`, pieces g13996, g13519 and their two copies) are one build
at x offsets 0, -478, -955 and -1432 from cell 4 (the easternmost, x 13820-14200). The arguments are those of
`tools/bc3_lines.py`, in cell 4's coordinates: for `row` the cut's y is C and LO, HI, P0, P1 are x; for `col`
the cut's x is C and the others are y. Each cut is made at every cell with its x moved by the cell's offset,
and the lines found between LO and HI are printed in cell 4's coordinates (the offset taken off again), so
the four cells read down a column. `--raw` prints `tools/wl_edges.py`'s own lines too (the colours between
the lines, at the cell's own coordinates).

A line that all four cells have at one place within 2 px is the feature's; one that moves by the cell is
dirt or another feature's. Limits: those of `tools/wl_edges.py` (a line is a minimum 90 below the brighter
plateau beside it; weak lines under a poly or a rail can be missing in a shot); the offsets are the drawing's,
good to about 2 px (the cells were each read at their own place).
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OFF = {4: 0, 3: -478, 2: -955, 1: -1432}


def main():
    a = sys.argv[1:]
    raw = '--raw' in a
    if raw:
        a.remove('--raw')
    cells = [4, 3, 2, 1]
    if '--cells' in a:
        i = a.index('--cells')
        cells = [int(t) for t in a[i + 1].split(',')]
        del a[i:i + 2]
    if len(a) < 6 or a[0] not in ('row', 'col') or (len(a) - 3) % 3:
        sys.exit(__doc__)
    mode, lo, hi = a[0], int(a[1]), int(a[2])
    cuts = [tuple(int(t) for t in a[i:i + 3]) for i in range(3, len(a), 3)]
    for c, p0, p1 in cuts:
        print('%s %d, %d-%d (cell 4\'s coordinates), lines between %d and %d' % (mode, c, p0, p1, lo, hi))
        for k in cells:
            d = OFF[k]
            if mode == 'row':
                args = [mode, str(c), str(p0 + d), str(p1 + d)]
                sx, llo, lhi = d, lo + d, hi + d
            else:
                args = [mode, str(c + d), str(p0), str(p1)]
                sx, llo, lhi = 0, lo, hi
            out = subprocess.run([sys.executable, os.path.join(HERE, 'wl_edges.py')] + args,
                                 capture_output=True, text=True).stdout
            row = []
            for l in out.splitlines():
                if not l.split():
                    continue
                ls = [int(m.group(1)) for m in re.finditer(r'\| (\d+) \(', l)]
                row.append('%-6s %-17s' % (l.split()[0], ','.join(str(v - sx) for v in ls if llo <= v <= lhi) or '-'))
            print('  cell %d: ' % k + ' '.join(row))
            if raw:
                for l in out.splitlines():
                    print('      ' + l)


if __name__ == '__main__':
    main()
