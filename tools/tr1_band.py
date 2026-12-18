#!/usr/bin/env python3
"""Width of the dark band between two bright features along a cut, copy by copy (text).

usage: tools/tr1_band.py row|col C A B --offsets "0,0 -434,0 ..." [--layers metal,metal1,acid]
                         [--half 2] [--ch 0] [--raw]

A cut along a row (C = y, A..B = x) or a column (C = x, A..B = y), averaged over 2*half+1 px across,
at 1 px, at each copy (offset dx,dy). The cut must start on one bright feature and end on the other
(a poly and a box's centre, a box's centre and field, two features with field between). For each copy
and shot it prints the two plateaus (mean of the first and of the last three samples), the minimum,
the band's two edges at half depth (half-way between each side's plateau and the minimum, found from
that side, interpolated), their distance (the width) and the local minima with the brightest sample
between the outermost two (the stripe). The last line of each shot is the median of the widths.

What it is for (notes/blocks/tr1.md, "The ties of the row"): whether a poly that faces a
buried-contact box across one dark band lies on the box. The band is compared with (a) the same box's
outline where it faces field, (b) a buried contact of the same build where the poly certainly enters,
(c) a poly and a diffusion of the same row with field certainly between them. A band no wider than
(a) and (b) has no room for a poly end's own edge line, field and the box's outline. The tool measures
widths; it does not see poly inside a band.
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('axis', choices=['row', 'col']); ap.add_argument('c', type=int)
ap.add_argument('a', type=int); ap.add_argument('b', type=int)
ap.add_argument('--offsets', default='0,0'); ap.add_argument('--layers', default='metal,metal1,acid')
ap.add_argument('--half', type=int, default=2); ap.add_argument('--ch', type=int, default=0)
ap.add_argument('--raw', action='store_true', help='print the profile too')
a = ap.parse_args()


def prof(layer, dx, dy):
    n = a.b - a.a + 1
    if a.axis == 'row':
        p = view.raw(layer, a.a + dx, a.c + dy - a.half, n, 2 * a.half + 1)[..., :3].astype(float).mean(0)
    else:
        p = view.raw(layer, a.c + dx - a.half, a.a + dy, 2 * a.half + 1, n)[..., :3].astype(float).mean(1)
    return p[:, a.ch]


def cross(r, lev, idx):
    """first place along idx where r falls below lev, interpolated"""
    for i, j in zip(idx[:-1], idx[1:]):
        if r[i] >= lev > r[j]:
            return i + (r[i] - lev) / (r[i] - r[j]) * (j - i)
    return float('nan')


for layer in a.layers.split(','):
    ws = []
    for o in a.offsets.split():
        dx, dy = (int(v) for v in o.split(','))
        r = prof(layer, dx, dy)
        n = len(r)
        pl, pr, mn = r[:3].mean(), r[-3:].mean(), r.min()
        el = cross(r, (pl + mn) / 2, list(range(n)))
        er = cross(r, (pr + mn) / 2, list(range(n - 1, -1, -1)))
        w = er - el
        ws.append(w)
        mins = [i for i in range(1, n - 1) if r[i] <= r[i - 1] and r[i] < r[i + 1] and r[i] < (max(pl, pr) + mn) / 2]
        s = f'{layer:7s}{o:>9s}  plateaus {pl:3.0f} {pr:3.0f}  min {mn:3.0f}  edges {a.a + el:7.1f} {a.a + er:7.1f}  width {w:4.1f}'
        s += '  minima ' + ' '.join(f'{a.a + i}:{r[i]:.0f}' for i in mins)
        if len(mins) > 1:
            j = mins[0] + int(np.argmax(r[mins[0]:mins[-1] + 1]))
            s += f'  stripe {a.a + j}:{r[j]:.0f}'
        print(s)
        if a.raw:
            print('        ' + ' '.join(f'{v:.0f}' for v in r))
    print(f'{layer:7s} median width {np.nanmedian(ws):4.1f}   (range {np.nanmin(ws):.1f}-{np.nanmax(ws):.1f}, {len(ws)} copies)')
