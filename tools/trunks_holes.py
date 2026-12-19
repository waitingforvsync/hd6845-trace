#!/usr/bin/env python3
"""The hole of a contact on a poly pad, in the three stripped shots (text).

usage: trunks_holes.py X,Y [X,Y ...] [--r 10]

For each point (a drawn contact's centre) and each of the clean shot (acid1b), chip 1's fringed stripped shot
(acid1) and chip 2's stripped shot (acid): the lowest red minus green of a 5 x 5 mean within --r px of the
point, where it lies, and the window's median red minus green (the pad's poly around it). A contact hole on
a poly pad is green or neutral (red minus green under about 15) inside poly that is red over green by 40 or
more; a pad that is solid poly in a shot has its lowest value near the median. A pad can lack the hole in
one shot and be a contact (tracing guide, trap 26): read all three, and the metal shots' ring. The aligned
shots are read (cache/*_aligned.npy where present). Run from the repository's root.
"""
import os, sys
import numpy as np
a = [x for x in sys.argv[1:]]
r = 10
if '--r' in a:
    i = a.index('--r'); r = int(a[i + 1]); del a[i:i + 2]
if not a:
    sys.exit(__doc__)
def ld(n):
    for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
        if os.path.exists(f):
            return np.load(f, mmap_mode='r')
shots = [(n, ld(n)) for n in ('acid1b', 'acid1', 'acid')]
print('%-13s' % 'point' + ''.join('  %-26s' % (n + ': min at, median') for n, _ in shots))
for p in a:
    x, y = map(int, p.split(','))
    out = '%-13s' % p
    for n, m in shots:
        w = np.asarray(m[y - r - 2:y + r + 3, x - r - 2:x + r + 3, :3], float)
        d = w[:, :, 0] - w[:, :, 1]
        k = np.ones(5) / 5
        d = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 0, d)
        d = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 1, d)
        j = np.unravel_index(np.argmin(d), d.shape)
        out += '  %4d at %5d,%5d, %4d   ' % (d[j], x - r + j[1], y - r + j[0], np.median(d))
    print(out)
