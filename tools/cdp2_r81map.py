#!/usr/bin/env python3
"""R81 in cdp2's cells: a small rectangle at 1 px at each copy, one character per pixel (text).

usage: tools/cdp2_r81map.py X0 Y0 X1 Y1 [--offsets "0,0 dx,dy ..."] [--tags "a b ..."] [--layer acid1b]

For each copy two maps side by side. Left, brightness: (R+G+B)/30 as one character, 0-9 then a-p (so '3' is
R+G+B 90-119 and 'a' 300-329): a wall's core is 3-6, a half-bright sliver 8-a, protected field, poly and
diffusion f-k. Right, tint, for samples with R+G+B of 240 or more only (darker ones are '.'):
  p  pink, field under a metal's margin: blue at or above green less 6 and red over green by 35 or more
  s  salmon or red (poly): red over green by 35 or more, blue under green less 6
  t  tan, cream, olive (diffusion, a box's floor): red over green by under 35
  g  green over red (open field, a box's uncovered floor)
Rows are y, columns x; the header gives x modulo 100 every 10 px. It is for following a sliver in a dark band
to its ends (closed by a wall, or running out into ground) without an image. Readings: notes/blocks/cdp2.md,
"Run 10".
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('x0', type=int); ap.add_argument('y0', type=int); ap.add_argument('x1', type=int); ap.add_argument('y1', type=int)
ap.add_argument('--offsets', default='0,0'); ap.add_argument('--tags', default=''); ap.add_argument('--layer', default='acid1b')
a = ap.parse_args()
offs = [tuple(int(v) for v in o.split(',')) for o in a.offsets.split()]
tags = a.tags.split() or ['%+d,%+d' % o for o in offs]
W, H = a.x1 - a.x0 + 1, a.y1 - a.y0 + 1
CH = '0123456789abcdefghijklmnop'
hdr = ''.join(('%02d' % (x % 100))[0] if x % 10 == 0 else ('%02d' % (x % 100))[1] if x % 10 == 1 else ' ' for x in range(a.x0, a.x1 + 1))
for (dx, dy), t in zip(offs, tags):
    p = view.raw(a.layer, a.x0 + dx, a.y0 + dy, W, H)[..., :3].astype(int)
    print('%s  %s  x %d-%d, y %d-%d (master)' % (t, a.layer, a.x0, a.x1, a.y0, a.y1))
    print('      %s   %s' % (hdr, hdr))
    for j in range(H):
        r, g, b = p[j, :, 0], p[j, :, 1], p[j, :, 2]
        s = r + g + b
        left = ''.join(CH[min(v // 30, 25)] for v in s)
        right = ''.join('.' if sv < 240 else 'g' if gv > rv else ('p' if bv >= gv - 6 else 's') if rv - gv >= 35 else 't'
                        for rv, gv, bv, sv in zip(r, g, b, s))
        print('%5d %s   %s' % (a.y0 + j, left, right))
