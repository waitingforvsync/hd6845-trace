#!/usr/bin/env python3
"""What every package draws across a cut (text).

usage: trunks_cross.py v X Y0 Y1 [LAYERS]     items within 3 px of the column x = X, from y Y0 to Y1
       trunks_cross.py h Y X0 X1 [LAYERS]     the same along a row

LAYERS is a string of layer letters (default MPDCB). One line per trace item of any trace file (TRACE is
ignored): its extent along the cut, layer, `?` if uncertain, file:line, bounding box. For naming the rows
or columns whose edges a metal test reports as bars under a long wire (re-read item R4), and for seeing
who has drawn what at a place. It lists only what lies within 3 px of the cut: a box against the edge of a
metal 18 px wide is not on its centre line (trunks run 5 missed one that way), so cut along both edges too.
Run from the repository's root.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
if len(sys.argv) < 5:
    sys.exit(__doc__)
d, c, p0, p1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
lay = sys.argv[5] if len(sys.argv) > 5 else 'MPDCB'
tr = tracelib.Trace()
items = tr.query(c - 3, p0, c + 3, p1) if d == 'v' else tr.query(p0, c - 3, p1, c + 3)
rows = []
for it in items:
    if it.layer not in lay:
        continue
    b = it.geom.bounds
    lo, hi = (b[1], b[3]) if d == 'v' else (b[0], b[2])
    rows.append((lo, hi, it.layer, '?' if it.uncertain else ' ', it.src.replace('trace/', ''), b))
for r in sorted(rows):
    print('%6d-%6d %s%s %-18s bbox %d,%d:%d,%d' % (r[0], r[1], r[2], r[3], r[4], *r[5]))
