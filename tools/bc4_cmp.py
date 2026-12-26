#!/usr/bin/env python3
"""One rectangle of a cell at several of its copies, as matrices of numbers in the master's order (text).

usage: tools/bc4_cmp.py LAYERS CHAN X0 X1 XSTEP Y0 Y1 YSTEP --at DX,DY[,AXIS] [--at ...] [--r N]

LAYERS  comma list from metal, metal1, acid, acid1, acid1b (as tools/px.py); CHAN r, g, b, rg (red minus
        green), gr (100 x green / red), gb (green minus blue).
X0..Y1  the rectangle in the MASTER's coordinates (the cell the copies are copies of).
--at DX,DY        a copy DX,DY away;  --at DX,DY,AXIS  a copy mirrored in x about x = AXIS and then moved by
                  DX,DY (as tools/bc4_flank.py: copy x = 2 AXIS - master x + DX).  `--at 0,0` is the master.
--r N   half-size of the patch each sample is the mean of (default 1: 3x3; 0: the raw pixel).

For each layer and each copy it prints one matrix: one line per master y, one column per master x, so that
the same feature stands in the same column and line at every copy, mirrored or not; the first header line
gives the master's x, the second the copy's own x, and each line begins with the copy's own y.

What it is for (notes/blocks/bc4.md, "Run 7"): a load's tie box in the open is read feature for feature
against a firm copy of the same build that is also in the open (tracing guide, trap 24 and R61; the
method of notes/blocks/tl3.md, "The west column's load ties, read at their own places"). It prints
numbers and decides nothing.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    ats, r, pos = [], 1, []
    i = 0
    while i < len(a):
        if a[i] == '--at':
            p = [int(v) for v in a[i + 1].split(',')]
            ats.append((p[0], p[1], p[2] if len(p) > 2 else None)); i += 2
        elif a[i] == '--r':
            r = int(a[i + 1]); i += 2
        else:
            pos.append(a[i]); i += 1
    if len(pos) != 8 or not ats:
        sys.exit(__doc__)
    layers, ch = pos[0].split(','), pos[1]
    x0, x1, xs, y0, y1, ys = [int(v) for v in pos[2:]]
    xsm = list(range(x0, x1 + 1, xs))
    ysm = list(range(y0, y1 + 1, ys))
    for l in layers:
        m = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        for dx, dy, axis in ats:
            def cx(x):
                return (2 * axis - x if axis is not None else x) + dx
            print('%s %s at %d,%d%s' % (l, ch, dx, dy, '' if axis is None else ' mirrored about x %d' % axis))
            print('  master ' + ''.join('%5d' % x for x in xsm))
            print('  copy   ' + ''.join('%5d' % cx(x) for x in xsm))
            for y in ysm:
                out = '%7d  ' % (y + dy)
                for x in xsm:
                    X, Y = cx(x), y + dy
                    v = np.asarray(m[Y - r:Y + r + 1, X - r:X + r + 1, :3], dtype=float).reshape(-1, 3).mean(axis=0)
                    if ch == 'r':
                        q = v[0]
                    elif ch == 'g':
                        q = v[1]
                    elif ch == 'b':
                        q = v[2]
                    elif ch == 'rg':
                        q = v[0] - v[1]
                    elif ch == 'gb':
                        q = v[1] - v[2]
                    elif ch == 'gr':
                        q = 100.0 * v[1] / max(v[0], 1.0)
                    else:
                        sys.exit('unknown channel ' + ch)
                    out += '%5d' % round(q)
                print(out)
            print()


if __name__ == '__main__':
    main()
