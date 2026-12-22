#!/usr/bin/env python3
"""What lies along a line through a wiring field, as runs of classes (text).

usage: bw_along.py h Y X0 X1 [--half 2] [--min 5] [--expect poly|field]
       bw_along.py v X Y0 Y1 [...]

Along the line (median over 2*half+1 px across it) every pixel gets one class, by the test
that fits what is above it (the tests of tools/bw_prows.py, calibrated at (11112,7497) and
(11140,7497), 2026-12-22):

  P  under metal (chip 2's metal shot red > 177, green > 128), clean shot green - blue > 25:
     poly (salmon) or diffusion (tan) under the metal
  f  under metal, clean shot green - blue <= 25: field (pink) under the metal
  p  no metal, orange in both metal shots (red - green > 35, chip 2's blue < 68): open poly
  d  no metal, dark (chip 2's red < 110): an edge line, a contact's ring, a metal's edge
  o  no metal, anything else: open ground (field or open diffusion: not told apart)

Printed: the run-length list (runs shorter than --min are merged into their neighbour),
or with --expect only the runs that contradict it: `--expect poly` (the line runs along a
poly row's centre) prints f and o runs, `--expect field` (the line runs along the gap
between two rows) prints P and p runs. A poly row that leaves its track under a metal shows
as an f run on its centre line and a P run on the gap line beside it, at the same place.

Limits: under the middle of a metal 40 px or wider the clean shot's field is grey-khaki and
can read P (tracing guide, trap 1), and its colours drift across the die: read a control on
the same line. d runs say nothing. Each run is a place to look at, not a finding.
"""
import os, sys
import numpy as np

a = sys.argv[1:]
opt = {'--half': 2, '--min': 5}
for k in list(opt):
    if k in a:
        i = a.index(k); opt[k] = int(a[i + 1]); del a[i:i + 2]
expect = None
if '--expect' in a:
    i = a.index('--expect'); expect = a[i + 1]; del a[i:i + 2]
d, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
half, mn = opt['--half'], opt['--min']
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def line(name):
    m = np.load(os.path.join(R, 'cache', name), mmap_mode='r')
    if d == 'h':
        return np.median(np.asarray(m[c - half:c + half + 1, p0:p1, :3], dtype=float), axis=0)
    return np.median(np.asarray(m[p0:p1, c - half:c + half + 1, :3], dtype=float), axis=1)


A, B, C = line('metal.npy'), line('metal1.npy'), line('acid1b.npy')
metal = (A[:, 0] > 177) & (A[:, 1] > 128)
cls = np.where(metal, np.where(C[:, 1] - C[:, 2] > 25, 'P', 'f'),
               np.where((A[:, 0] - A[:, 1] > 35) & (A[:, 2] < 68) & (B[:, 0] - B[:, 1] > 35), 'p',
                        np.where(A[:, 0] < 110, 'd', 'o')))
runs = []
for i, k in enumerate(cls):
    if runs and runs[-1][0] == k:
        runs[-1][2] = i
    else:
        runs.append([k, i, i])
# merge short runs into the previous one
out = []
for k, s, e in runs:
    if e - s + 1 < mn and out:
        out[-1][2] = e
    elif out and out[-1][0] == k:
        out[-1][2] = e
    else:
        out.append([k, s, e])
bad = {'poly': 'fo', 'field': 'Pp'}.get(expect, 'Pfpdo')
n = 0
for k, s, e in out:
    if k in bad:
        n += 1
        print('%s %d-%d (%d)' % (k, p0 + s, p0 + e, e - s + 1))
tot = {k: int((cls == k).sum()) for k in 'Pfpdo'}
print('%s %d, %d-%d: %s; %d runs printed' % (d, c, p0, p1, ' '.join('%s %d' % kv for kv in tot.items()), n))
