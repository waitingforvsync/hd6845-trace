#!/usr/bin/env python3
"""Mean colour of named rectangles of a cell at several of its copies (text; no image).

usage: tools/bc3_cls.py LAYERS NAME=X0,X1,Y0,Y1 [NAME=X0,X1,Y0,Y1 ...] --at SPEC [--at SPEC ...]

LAYERS  comma list from metal, metal1, acid, acid1, acid1b (as tools/px.py).
NAME=X0,X1,Y0,Y1  a rectangle in the MASTER's coordinates, both ends included, with a name for its column.
--at    a copy, as tools/bc1_r12.py takes it:  DX,DY  moved only;  DX,DY,mx=AX  mirrored in x about
        x = AX, then moved;  DX,DY,my=AY  mirrored in y;  both: a half turn.  `--at 0,0` is the master.
        A name may follow after `:`.

For each layer one line per copy: for each rectangle the mean R/G/B and, in brackets, red minus green
and green minus blue.  It is tools/bc4_patch.py's `mean` with the copies of tools/bc1_r12.py, so that a
cell of a tie box (centre, tab, tail, the ground beside them) is classed at ours and at the firm copies
of its build by one command (notes/blocks/bc3.md, "Run 5"; the classes are those of tools/bc4_patch.py's
docstring).  It prints numbers and decides nothing.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def parse_at(s):
    name = s
    if ':' in s:
        s, name = s.split(':', 1)
    p = s.split(',')
    dx, dy = int(p[0]), int(p[1])
    ax = ay = None
    for q in p[2:]:
        if q.startswith('mx='):
            ax = int(q[3:])
        elif q.startswith('my='):
            ay = int(q[3:])
        else:
            sys.exit('bad --at part: ' + q)
    return dx, dy, ax, ay, name


def main():
    a = sys.argv[1:]
    ats, rects, layers = [], [], None
    i = 0
    while i < len(a):
        if a[i] == '--at':
            ats.append(parse_at(a[i + 1])); i += 2
        elif '=' in a[i] and not a[i].startswith('--'):
            n, v = a[i].split('=', 1)
            rects.append((n, [int(q) for q in v.split(',')])); i += 1
        elif layers is None:
            layers = a[i].split(','); i += 1
        else:
            sys.exit(__doc__)
    if not layers or not rects or not ats:
        sys.exit(__doc__)
    for l in layers:
        m = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        print(l)
        print('  %-8s' % '' + ''.join('%-22s' % n[:21] for n, _ in rects))
        for dx, dy, ax, ay, name in ats:
            out = '  %-8s' % name[:8]
            for n, (x0, x1, y0, y1) in rects:
                xs = [(2 * ax - x if ax is not None else x) + dx for x in (x0, x1)]
                ys = [(2 * ay - y if ay is not None else y) + dy for y in (y0, y1)]
                v = np.asarray(m[min(ys):max(ys) + 1, min(xs):max(xs) + 1, :3], dtype=float).reshape(-1, 3).mean(axis=0)
                out += '%-22s' % ('%3d/%3d/%3d (%d,%d)' % (round(v[0]), round(v[1]), round(v[2]),
                                                           round(v[0] - v[1]), round(v[1] - v[2])))
            print(out)
        print()


if __name__ == '__main__':
    main()
