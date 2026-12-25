#!/usr/bin/env python3
"""tools/eof_edgepair.py at one place in every slice, one line per slice and metal shot.

usage: cdp4_ep.py X HALF Y0 Y1 "DX ..." ["DY ..."]

Runs `eof_edgepair.py X+dx-HALF X+dx+HALF Y0+dy Y1+dy` for each offset and prints, per shot, the
row string (B both edge lines, W or E one, '.' neither) and the counts line. For cdp4 run 16 (R6).
"""
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
a = sys.argv[1:]
if len(a) < 5:
    sys.exit(__doc__)
x, h, y0, y1 = (int(v) for v in a[:4])
dxs = [int(v) for v in a[4].split()]
dys = [int(v) for v in a[5].split()] if len(a) > 5 else [0] * len(dxs)
for d, e in zip(dxs, dys):
    out = subprocess.run([sys.executable, os.path.join(here, 'eof_edgepair.py'), str(x + d - h), str(x + d + h),
                          str(y0 + e), str(y1 + e)], capture_output=True, text=True).stdout
    shot, rows = '', ''
    for l in out.split('\n'):
        t = l.split()
        if l.startswith('metal'):
            shot, rows = t[0], ''
        elif len(t) == 2 and t[0].isdigit() and l.startswith('  '):
            rows += t[1]
        elif 'rows' in l and ': B' in l:
            print('x %5d y %5d %-6s %s | %s' % (x + d, y0 + e, shot, rows, l.strip()))
