#!/usr/bin/env python3
"""Every dark bar along one straight metal, matched to what the packages draw under it (text).

usage: trunks_bars.py v X Y0 Y1 [--chunk 3500]
       trunks_bars.py h Y X0 X1 [--chunk 3500]

Runs tools/trunks_width.py along the metal (in pieces of --chunk px, so that its usual edges follow a line
that drifts a pixel or two) and tools/trunks_cross.py along the same cut, and prints for each stretch where
neither chip's metal shot has the metal's body (NONE, 8 px or more) the edges of drawn poly, diffusion,
contact and buried-contact items within 7 px of it, or `*** NOTHING DRAWN`; then the drawn edges that have
no bar near. A bar with nothing drawn is an edge under the metal that no package has: look at it. (An item
drawn as a polygon is listed by its bounding box, so a row that is one arm of a larger polygon shows one
edge here and its other bar as NOTHING DRAWN: check such a pair against the trace file.) WIDE stretches of
trunks_width.py are passed through. For re-read item R4. Run from the repository's root.
"""
import re, subprocess, sys
a = sys.argv[1:]
chunk = 3500
if '--chunk' in a:
    i = a.index('--chunk'); chunk = int(a[i + 1]); del a[i:i + 2]
if len(a) != 4:
    sys.exit(__doc__)
d, c, p0, p1 = a[0], a[1], int(a[2]), int(a[3])
py = sys.executable
none = []
for s in range(p0, p1, chunk):
    o = subprocess.run([py, 'tools/trunks_width.py', d, c, str(s), str(min(s + chunk, p1))],
                       capture_output=True, text=True).stdout
    for l in o.splitlines():
        m = re.match(r'\s*(\d+)-\s*(\d+)\s+NONE', l)
        if m:
            none.append((int(m.group(1)), int(m.group(2))))
        elif 'WIDE' in l:
            print(l)
o = subprocess.run([py, 'tools/trunks_cross.py', d, c, str(p0), str(p1), 'PDCB'], capture_output=True, text=True).stdout
items = []
for l in o.splitlines():
    m = re.match(r'\s*(\d+)-\s*(\d+) (\S)(.) (\S+)', l)
    if m:
        items.append((int(m.group(1)), int(m.group(2)), m.group(3), m.group(5)))
edges = [(e, it) for it in items for e in it[:2]]
used = set()
for lo, hi in none:
    hit = [(e, it) for e, it in edges if lo - 7 <= e <= hi + 7]
    used.update(hit)
    print('%6d-%6d (%2d)  %s' % (lo, hi, hi - lo + 1,
                                 '; '.join('%d %s %s' % (e, it[2], it[3]) for e, it in hit) or '*** NOTHING DRAWN'))
print('drawn edges with no bar near:')
for e, it in sorted(edges):
    if (e, it) not in used and p0 <= e <= p1:
        print('   %d  %s %s (%d-%d)' % (e, it[2], it[3], it[0], it[1]))
