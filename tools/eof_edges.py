#!/usr/bin/env python3
"""The dark edge lines a cut crosses, as text (eof run 76).

usage: eof_edges.py h Y X0 X1 [--thr 110] [--half 2]    a cut along x at height Y
       eof_edges.py v X Y0 Y1 [--thr 110] [--half 2]    a cut along y at column X
       (run from the repository's root; it reads cache/metal.npy and cache/metal1.npy)

On the cut (a mean over 2*half+1 px across it, 1 px steps) it prints, for chip 2's and chip 1's metal
shot, every run where red is under THR: first-last (length, darkest red). In the open an outline of a
diffusion or a poly is such a run of 5-9 px; two outlines side by side, or a heavy box frame, give 10 px
and more. Between the runs it prints the mean colour of the stretch (R/G/B), so that an orange stretch
(poly: blue well under green) can be told from a plain one. An aid for placing rectangle edges: the
feature's edge is the middle of the run. It says nothing under metal (the metal is bright, and edges
beneath it are dark bars of their own).
"""
import sys
import numpy as np

a = sys.argv[1:]
thr, half = 110, 2
for k in ('--thr', '--half'):
    if k in a:
        i = a.index(k)
        v = int(a[i + 1])
        del a[i:i + 2]
        if k == '--thr':
            thr = v
        else:
            half = v
if len(a) != 4:
    sys.exit(__doc__)
o, p, q0, q1 = a[0], int(a[1]), int(a[2]), int(a[3])
for name, f in (('chip 2', 'cache/metal.npy'), ('chip 1', 'cache/metal1.npy')):
    im = np.load(f, mmap_mode='r')
    if o == 'h':
        s = np.asarray(im[p - half:p + half + 1, q0:q1 + 1, :3], float).mean(0)
    else:
        s = np.asarray(im[q0:q1 + 1, p - half:p + half + 1, :3], float).mean(1)
    dark = s[:, 0] < thr
    out = []
    i = 0
    n = len(dark)
    while i < n:
        j = i
        while j < n and dark[j] == dark[i]:
            j += 1
        seg = s[i:j]
        if dark[i]:
            out.append('[%d-%d (%d, %d)]' % (q0 + i, q0 + j - 1, j - i, seg[:, 0].min()))
        else:
            m = seg.mean(0)
            out.append('%d-%d %d/%d/%d' % (q0 + i, q0 + j - 1, m[0], m[1], m[2]))
        i = j
    print('%s %s %d: ' % (name, 'y' if o == 'h' else 'x', p) + '  '.join(out))
