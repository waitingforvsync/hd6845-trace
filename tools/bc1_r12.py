#!/usr/bin/env python3
"""One cut through a cell at several of its copies, one line of numbers per copy (text).

usage: tools/bc1_r12.py LAYERS row Y X0 X1 STEP --at SPEC [--at SPEC ...] [--r N] [--ch r|g|b|rg|gr|rgb]
       tools/bc1_r12.py LAYERS col X Y0 Y1 STEP --at SPEC [--at SPEC ...] [--r N] [--ch ...]

LAYERS  comma list from metal, metal1, acid, acid1, acid1b (as tools/px.py).
row/col the cut in the MASTER's coordinates: along the row Y from X0 to X1, or down the column X from Y0
        to Y1, every STEP px.
--at    a copy:  DX,DY  moved only;  DX,DY,mx=AX  mirrored in x about x = AX, then moved (copy x =
        2 AX - x + DX, as tools/bc4_cmp.py);  DX,DY,my=AY  mirrored in y about y = AY, then moved;  both
        (a half turn about AX,AY, then moved: tools/findcell.py's `rot=180 o=AX,AY`).  `--at 0,0` is the
        master.  A name may follow after `:`, as in  --at 0,260:u15760.
--r N   each sample is the mean of a (2N+1) x (2N+1) patch (default 1; 0: the raw pixel).
--ch    r (default), g, b, rg (red minus green), gr (100 x green / red), rgb (R/G/B triples).

For each layer: a header line with the master's coordinate of each sample, then one line per copy, so
that the same feature stands in the same column at every copy, mirrored or turned or not.

What it is for (notes/blocks/bc1.md, "Run 5"; the method of notes/blocks/bc4.md, "Run 9" and "Run 10"): a
tie box drawn uncertain is read against a firm copy of its build, value for value along the cuts that
decide it: through the centre toward the poly that enters, through the centre toward the diffusion it
lies on, and along the diffusion's edge line on both flanks of the box.  tools/bc4_cmp.py prints whole
matrices; this prints the cuts only.  It prints numbers and decides nothing.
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
    ats, r, ch, pos = [], 1, 'r', []
    i = 0
    while i < len(a):
        if a[i] == '--at':
            ats.append(parse_at(a[i + 1])); i += 2
        elif a[i] == '--r':
            r = int(a[i + 1]); i += 2
        elif a[i] == '--ch':
            ch = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    if len(pos) != 6 or not ats or pos[1] not in ('row', 'col'):
        sys.exit(__doc__)
    layers, kind = pos[0].split(','), pos[1]
    c, p0, p1, st = [int(v) for v in pos[2:]]
    pts = list(range(p0, p1 + 1, st))
    w = 12 if ch == 'rgb' else 6
    for l in layers:
        m = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        print('%s %s %s %d' % (l, ch, kind, c))
        print('  %-22s' % 'master' + ''.join(('%' + str(w) + 'd') % p for p in pts))
        for dx, dy, ax, ay, name in ats:
            out = '  %-22s' % name[:22]
            for p in pts:
                x, y = (p, c) if kind == 'row' else (c, p)
                X = (2 * ax - x if ax is not None else x) + dx
                Y = (2 * ay - y if ay is not None else y) + dy
                v = np.asarray(m[Y - r:Y + r + 1, X - r:X + r + 1, :3], dtype=float).reshape(-1, 3).mean(axis=0)
                if ch == 'rgb':
                    out += ' %3d/%3d/%3d' % tuple(round(q) for q in v)
                else:
                    q = {'r': v[0], 'g': v[1], 'b': v[2], 'rg': v[0] - v[1],
                         'gr': 100.0 * v[1] / max(v[0], 1.0)}[ch]
                    out += '%6d' % round(q)
            print(out)
        print()


if __name__ == '__main__':
    main()
