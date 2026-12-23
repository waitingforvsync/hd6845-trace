"""The trace items of every file that intersect a rectangle: layer, bounds, file and line, the line's text.

usage: .venv/bin/python tools/tl2_items.py X0 Y0 X1 Y1 [LAYERS]

LAYERS is a string of layer letters to keep (for instance M, or PDB); without it every layer is listed, and
the labels inside the rectangle after the items. A leading ? marks an uncertain item. TRACE is ignored: all
trace files are loaded. Written for `tl2` run 2 as a scratch script; committed for run 7 (2026-12-23), whose
notes cite it for which metals lie over the gate column east of R3.
"""
import sys, os
sys.path.insert(0, 'tools')
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import box
x0, y0, x1, y1 = map(int, sys.argv[1:5])
only = sys.argv[5] if len(sys.argv) > 5 else None
t = tracelib.load()
r = box(x0, y0, x1, y1)
seen = set()
for it in t.items:
    if it.geom.intersects(r) and (not only or it.layer in only):
        b = [int(v) for v in it.geom.bounds]
        src = it.src.split(' <- ')[-1]
        f, ln = src.rsplit(':', 1)
        try:
            text = open(f if os.path.exists(f) else os.path.join('trace', os.path.basename(f))).read().split('\n')[int(ln)-1].strip()
        except Exception as e:
            text = '?'
        print(('?' if it.uncertain else ' ') + it.layer, b, os.path.basename(f) + ':' + ln, '|', text[:110])
for lb in t.labels:
    if x0 <= lb.x <= x1 and y0 <= lb.y <= y1:
        print(' N', lb.layer, int(lb.x), int(lb.y), lb.name)
