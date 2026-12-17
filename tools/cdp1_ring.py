#!/usr/bin/env python3
"""The dark band where a poly meets a box, copy by copy, in the clean shot (text).

usage: tools/t.sh BLOCK cdp1_ring.py X Y0 Y1 --offsets "0,0 390,0 ..." [--half 3] [--layer acid1b]

A column X (mean over 2*half+1 px across) from Y0, in the poly, to Y1, inside the box, at 1 px. For each
copy: the width of the band (rows with red under 150), its minima, and the brightest row between the first
and the last minimum (the sliver) with its G/R and B/R. Under metal a buried contact's band has two lines with a
grey sliver between (G/R about 0.75-0.9); field seen between a poly and a separate diffusion is pink
(G/R about 0.55-0.65), or the band is one line with no sliver. Controls and readings:
notes/blocks/cdp1.md, piece p1.
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('x', type=int); ap.add_argument('y0', type=int); ap.add_argument('y1', type=int)
ap.add_argument('--offsets', required=True); ap.add_argument('--half', type=int, default=3)
ap.add_argument('--layer', default='acid1b')
a = ap.parse_args()
for o in a.offsets.split():
    dx, dy = (int(round(float(v))) for v in o.split(','))
    p = view.raw(a.layer, a.x + dx - a.half, a.y0 + dy, 2 * a.half + 1, a.y1 - a.y0 + 1)[..., :3].astype(float).mean(1)
    r = p.sum(1)
    mins = [i for i in range(1, len(r) - 1) if r[i] <= r[i - 1] and r[i] < r[i + 1] and p[i, 0] < 150]
    dark = [i for i in range(len(r)) if p[i, 0] < 150]
    s = f'{o:>12}  band {len(dark):2d} px'
    s += '  minima ' + ' '.join(f'y{a.y0 + i}:{p[i, 0]:.0f}/{p[i, 1]:.0f}/{p[i, 2]:.0f}' for i in mins)
    if len(mins) > 1:
        j = mins[0] + int(np.argmax(r[mins[0]:mins[-1] + 1]))
        s += f'  sliver y{a.y0 + j}:{p[j, 0]:.0f}/{p[j, 1]:.0f}/{p[j, 2]:.0f} G/R {p[j, 1] / p[j, 0]:.2f} B/R {p[j, 2] / p[j, 0]:.2f}'
    else:
        s += '  no sliver'
    print(s)
