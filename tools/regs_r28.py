#!/usr/bin/env python3
"""R28 at a poly row that crosses a field of vertical metals: is the row there in every gap between the metals?

usage: .venv/bin/python tools/regs_r28.py X,Y [X,Y ...] [--half 110] [--off 21]

For each port X,Y on a horizontal poly row (Y its centre line) the chip-2 metal shot is read along the row,
--half px either side of X, mean of 5 rows. Where no metal covers the row (not yellow: red 177 or under, or green
128 or under) and the sample is not an edge line (red 120 or more), the stretch is a gap between two metals. For
every gap of 4 px or more it prints the mean colour on the row's centre line and on two lines --off px north and
south of it, in the same gap, in both metal shots. Open poly is orange there (chip 2: blue under about 65 and red
over green by 30 or more; chip 1: green under about 100), bare ground plain (chip 2: blue 72-91, red over green by
under 30). A row that is poly in every gap, with the two lines beside it ground (or another row), runs through:
the metals hide only what lies between two gaps, 20-25 px, and the clean shot shows the row protected there.
The clean shot's colour along the centre line is printed as a third column (cream or salmon under a metal, a dark
ring in a gap: tracing guide, trap 2).

Written 2027-01-02 (`regs` run 8) for the six places of R28 listed under `regs`; `tools/r28_sheets.py` shows them
at 1.4x, which sorts places and does not show a gap of under 10 px.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np


def main():
    arg = sys.argv[1:]
    half, off = 110, 21
    if '--half' in arg: i = arg.index('--half'); half = int(arg[i + 1]); del arg[i:i + 2]
    if '--off' in arg: i = arg.index('--off'); off = int(arg[i + 1]); del arg[i:i + 2]
    if not arg:
        sys.exit(__doc__)
    import view
    for a in arg:
        px, py = [int(t) for t in a.split(',')]
        x0, w = px - half, 2 * half + 1
        def line(n, y):
            return view.raw(n, x0, y - 2, w, 5).astype(np.float32)[..., :3].mean(axis=0)
        me = line('metal', py)
        gap = ~((me[:, 0] > 177) & (me[:, 1] > 128)) & (me[:, 0] >= 120)
        L = {(n, d): line(n, py + d) for n in ('metal', 'metal1', 'acid1b') for d in (0, -off, off)}
        print('port %d,%d: gaps between metals along the row, x %d..%d' % (px, py, x0, x0 + w - 1))
        print('   gap x          chip 2: on the row    %3d px north   %3d px south     chip 1: on the row   north        south        clean shot on the row' % (off, off))
        i = 0
        while i < w:
            if not gap[i]:
                i += 1
                continue
            j = i
            while j < w and gap[j]:
                j += 1
            if j - i >= 4:
                def m(n, d):
                    v = L[(n, d)][i:j].mean(axis=0)
                    return '%3d/%3d/%3d' % (v[0], v[1], v[2])
                c2 = L[('metal', 0)][i:j].mean(axis=0)
                tag = 'poly' if (c2[2] < 68 and c2[0] - c2[1] >= 28) else 'GROUND?'
                print('   %5d-%5d   %s   %s   %s      %s  %s  %s    %s   %s' % (
                    x0 + i, x0 + j - 1, m('metal', 0), m('metal', -off), m('metal', off),
                    m('metal1', 0), m('metal1', -off), m('metal1', off), m('acid1b', 0), tag))
            i = j


if __name__ == '__main__':
    main()
