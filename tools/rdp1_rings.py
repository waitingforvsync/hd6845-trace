#!/usr/bin/env python3
"""How far the drawn contacts of a cell's copies lie from the contact rings in the photos (re-read item R34).

usage: rdp1_rings.py CELL [FILE]      e.g.  rdp1_rings.py rdp3_lat rdp1     (from the repository's root)

For every contact of every copy of CELL placed in trace/FILE.txt (default: any file): the shift within 14 px
that gives the best ring (mean of a 9 x 9 px centre minus mean of the square frame 20-30 px across round it,
in the red and green of the metal shot), in chip 2's and chip 1's metal shots. Prints, per contact of the cell
(by its line in the trace file), the median shift over the copies, its spread, the median score, and how many
copies lie more than 8 px from the median. A contact longer than 34 px is listed but its shift along the long
side means little. A score under about 25 is no ring.
"""
import collections, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
cell = sys.argv[1]; only = sys.argv[2] + '.txt' if len(sys.argv) > 2 else ''
lines = {}
for f in os.listdir(tracelib.TRACE_DIR):
    if not f.endswith('.txt'): continue
    on = False
    for n, l in enumerate(open(os.path.join(tracelib.TRACE_DIR, f)), 1):
        if l.startswith('@cell'): on = l.split()[1] == cell
        elif l.startswith('@end'): on = False
        elif on and l.lstrip('?').startswith('C '): lines['trace/%s:%d' % (f, n)] = l.strip()
A = {k: np.load(os.path.join(tracelib.ROOT, 'cache', k + '.npy'), mmap_mode='r') for k in ('metal', 'metal1')}
R = 14; H = 15
def best(a, x, y):
    p = np.asarray(a[y-R-H:y+R+H+1, x-R-H:x+R+H+1, :2]).astype(float).mean(2)
    ii = np.pad(p.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    box = lambda cx, cy, h: ii[cy+h+1, cx+h+1] - ii[cy-h, cx+h+1] - ii[cy+h+1, cx-h] + ii[cy-h, cx-h]
    b = (-1e9, 0, 0)
    for dy in range(-R, R+1):
        for dx in range(-R, R+1):
            cx, cy = R+H+dx, R+H+dy
            o, i = box(cx, cy, 15), box(cx, cy, 10)
            s = box(cx, cy, 4) / 81 - (o - i) / (31*31 - 21*21)
            if s > b[0]: b = (s, dx, dy)
    return b
res = collections.defaultdict(list)
for it in tracelib.Trace().items:
    if it.layer != 'C': continue
    src = it.src.split(' <- ')
    if len(src) < 2 or src[-1] not in lines or (only and only not in src[0]): continue
    x0, y0, x1, y1 = it.geom.bounds
    c = int(round((x0+x1)/2)), int(round((y0+y1)/2))
    res[src[-1]].append((c, best(A['metal'], *c), best(A['metal1'], *c)))
for k in sorted(res, key=lambda s: int(s.split(':')[1])):
    v = res[k]; print(k, lines[k][:34], 'copies', len(v))
    for j, nm in ((1, 'chip 2'), (2, 'chip 1')):
        s = np.array([r[j] for r in v]); m = np.median(s, axis=0)
        far = [r[0] for r in v if np.hypot(r[j][1]-m[1], r[j][2]-m[2]) > 8]
        print('   %s  shift %+.0f,%+.0f  sd %.1f,%.1f  score %.0f (min %.0f)  off the median: %d %s' % (
            nm, m[1], m[2], s[:, 1].std(), s[:, 2].std(), m[0], s[:, 0].min(), len(far), far[:4]))
