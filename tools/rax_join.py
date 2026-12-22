#!/usr/bin/env python3
"""rax: the junction of each unit's output pad poly with the box under the thin metal x 7902, at 1 px (text).

usage: tools/rax_join.py ext            the pad poly's own rows at each unit: column x 7866 (open stretch between
                                        the pad and the box), chip-2 metal shot and chip-2 stripped shot
       tools/rax_join.py row [X0 X1]    per unit, 1 px profiles along three rows, x X0..X1 (default 7864-7896):
                                          J  the pad poly's centre row (the junction in question)
                                          F  the band's row, where the same diffusion edge faces field (control:
                                             an outline with field west of it)
                                          P  the selector output's poly row, where a poly certainly runs through
                                             over the same edge (control: a certain poly on the diffusion)
                                        in the clean shot (acid1b), both metal shots and both fringed stripped shots
       tools/rax_join.py box            per unit, the box under the thin metal: 1 px columns x 7896 and x 7908 over
                                        the box's rows in both metal shots and the clean shot (the frame's north and
                                        south lines and the bright centre)

       tools/rax_join.py east           per unit, the pull-down's east end beyond the rail (rail's east edge line x ~7994):
                                        column x 8008 (between the rail and the line across the poly at x ~8016) and
                                        column x 8028 (the poly's end cap) from 40 px above the poly's centre to 10 px
                                        above it, red channel of both metal shots at 1 px: the diffusion's top edge line
                                        (about 30 px above the centre) is on x 8008 and not on x 8028; and the row through
                                        the poly's centre, x 7998-8044, both metal shots (the line across the poly)
       tools/rax_join.py tie            units 0 and 1 (no metal over the load's tie box there): column x 8031 from the
                                        neck down through the box into the poly row (y0+14..y0+78) and the row through
                                        the box's centre (y0+47, x 8004-8064), both metal shots and chip 2's stripped
                                        shot at 1 px.  The neck is the band east of x 8018 (body y0+23..+29).

Each sample is the median of 3 px across the cut.  Units: the selector output polys at y 4765, 4893, 5133, 5262,
5392; the pad poly's centre row is found by `ext` and set in JROW below.
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

UNITS = [(0, 4765), (1, 4893), (2, 5133), (3, 5262), (4, 5392)]
JROW = {0: 4807, 1: 4937, 2: 5175, 3: 5305, 4: 5436}      # pad poly centre rows (from `ext`: edge lines at -11, +12)
LAY = ['acid1b', 'metal', 'metal1', 'acid', 'acid1']


def row(layer, y, x0, x1):
    return np.median(view.raw(layer, x0, y - 1, x1 - x0 + 1, 3)[..., :3].astype(float), axis=0)


def col(layer, x, y0, y1):
    return np.median(view.raw(layer, x - 1, y0, 3, y1 - y0 + 1)[..., :3].astype(float), axis=1)


def fmt(p):
    return ' '.join('%3d/%3d/%3d' % tuple(v) for v in p)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'row'
    if mode == 'ext':
        for u, y0 in UNITS:
            print('unit %d: column x 7866, y %d..%d (metal | acid)' % (u, y0 + 20, y0 + 70))
            a = col('metal', 7866, y0 + 20, y0 + 70)
            b = col('acid', 7866, y0 + 20, y0 + 70)
            for i in range(0, len(a), 2):
                print('  %d  %3d/%3d/%3d | %3d/%3d/%3d' % ((y0 + 20 + i,) + tuple(a[i]) + tuple(b[i])))
    elif mode == 'row':
        x0 = int(sys.argv[2]) if len(sys.argv) > 2 else 7864
        x1 = int(sys.argv[3]) if len(sys.argv) > 3 else 7896
        print('x:     ' + ' '.join('%-11d' % x for x in range(x0, x1 + 1, 1)))
        for u, y0 in UNITS:
            for tag, y in (('J', JROW[u]), ('F', y0 + 24), ('P', y0)):
                for l in LAY:
                    print('u%d %s y%d %-6s %s' % (u, tag, y, l, fmt(row(l, y, x0, x1))))
            print()
    elif mode == 'box':
        for u, y0 in UNITS:
            j = JROW[u]
            for x in (7896, 7908):
                for l in ('metal', 'metal1', 'acid1b'):
                    p = col(l, x, j - 18, j + 22)
                    print('u%d x%d %-6s y%d.. R: %s' % (u, x, l, j - 18, ' '.join('%3d' % v[0] for v in p)))
            print()
    elif mode == 'east':
        for u, y0 in UNITS:
            for x in (8008, 8028):
                for l in ('metal', 'metal1'):
                    p = col(l, x, y0 - 40, y0 - 10)
                    print('u%d col x%d %-6s y%d..%d R: %s' % (u, x, l, y0 - 40, y0 - 10, ' '.join('%3d' % v[0] for v in p)))
            for l in ('metal', 'metal1'):
                p = row(l, y0, 7998, 8044)
                print('u%d row y%d  %-6s x7998..8044 R: %s' % (u, y0, l, ' '.join('%3d' % v[0] for v in p)))
            print()
    elif mode == 'tie':
        for u, y0 in UNITS[:2]:
            for l in ('metal', 'metal1', 'acid'):
                p = col(l, 8031, y0 + 14, y0 + 78)
                print('u%d col x8031 %-6s y%d..%d: %s' % (u, l, y0 + 14, y0 + 78, fmt(p)))
            for l in ('metal', 'metal1', 'acid'):
                p = row(l, y0 + 47, 8004, 8064)
                print('u%d row y%d %-6s x8004..8064: %s' % (u, y0 + 47, l, fmt(p)))
            print()


if __name__ == '__main__':
    main()
