#!/usr/bin/env python3
"""A poly row's continuity in the clean shot as text: the stretches NOT classed as poly.

usage: ur_rowgaps.py X0 X1 Y [Y ...] [--min N]

Runs `tools/tl5_tracks.py rows row X0 X1 2 Y ...` (P poly under metal, p poly in the open,
k pink, . anything else) and prints, for each Y, the stretches of N px or more (default 6)
that are neither P nor p, with their x range and characters. A metal's edge crossing the row
gives 2-6 px; a contact pad's hole, a ring or a real break is longer. An aid: look at every
stretch it lists (re-read item R44: rows drawn between two pads from a survey view).
"""
import os, re, subprocess, sys
a = sys.argv[1:]
mn = 6
if '--min' in a:
    i = a.index('--min'); mn = int(a[i + 1]); del a[i:i + 2]
if len(a) < 3:
    sys.exit(__doc__)
x0, x1 = int(a[0]), int(a[1])
here = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, os.path.join(here, 'tl5_tracks.py'), 'rows', 'row', str(x0), str(x1), '2'] + a[2:],
                     capture_output=True, text=True).stdout
for line in out.splitlines():
    m = re.match(r'\s*(\d+) (.*)', line)
    if not m:
        continue
    y, s = m.group(1), m.group(2)
    g = ['%d-%d(%s)' % (x0 + 2 * k.start(), x0 + 2 * k.end(), s[k.start():k.end()][:14])
         for k in re.finditer(r'[^pP]+', s) if 2 * (k.end() - k.start()) >= mn]
    print('y %s, x %d-%d: %s' % (y, x0, x1, ' '.join(g) if g else 'poly throughout'))
