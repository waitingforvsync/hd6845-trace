#!/usr/bin/env python3
"""Where a stack under a rail ends, row by row, as text (bc1 run 2, 2026-12-19).

usage: bc1_stack.py X0 X1 Y [Y ...] [--half 2]      rows through a stack (a gate row, a band, a land)
       bc1_stack.py v Y0 Y1 X [X ...] [--half 2]    the same down columns

For each cut, three lines:
  clean   runs of the clean shot's (acid1b) classes along the cut, each as CLASS start-end:
            T  tan, protected diffusion      (red > 170, red - green < 30, green - blue >= 18)
            S  salmon, protected poly        (red > 195, red - green >= 30)
            p  pink, field under metal       (red > 165, green - blue < 18, red - green >= 30)
            #  dark, an outline              (red < 110)
            o  anything else (open ground, residue)
          Runs under 3 px are merged into their neighbour.
  metal   the dark runs (red < 115) of chip 2's metal shot: the edge lines along the cut
  metal1  the same in chip 1's metal shot (red < 100)
Each sample is the median over 2*half+1 px across the cut.

What it is for: a rail gate's box ends at a second dark line some px beyond the rail's own edge line in
both metal shots (tracing guide, trap 28), and the clean shot's tan stops a few px inside it. Read a
stack's edge on a band between two gate rows and on a gate row, and a control beside it (a land that
certainly ends at the rail's edge). The classes are calibrated on bc1's column A (x 8320-8420,
y 15070-15990); the colours drift across the die (trap 1).
"""
import sys
import numpy as np

a = sys.argv[1:]
half = 2
if '--half' in a:
    i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
vert = a and a[0] == 'v'
if vert:
    a = a[1:]
if len(a) < 3:
    sys.exit(__doc__)
p0, p1 = int(a[0]), int(a[1])
cuts = [int(t) for t in a[2:]]


def load(name):
    for fn in ('cache/%s_aligned.npy' % name, 'cache/%s.npy' % name):
        try:
            return np.load(fn, mmap_mode='r')
        except FileNotFoundError:
            pass
    sys.exit('no cache/%s.npy' % name)


A = {n: load(n) for n in ('acid1b', 'metal', 'metal1')}


def cut(name, c):
    m = A[name]
    if vert:
        s = np.asarray(m[p0:p1 + 1, c - half:c + half + 1]).astype(float)
        return np.median(s, axis=1)
    s = np.asarray(m[c - half:c + half + 1, p0:p1 + 1]).astype(float)
    return np.median(s, axis=0)


def runs(lab):
    out = []
    s = 0
    for i in range(1, len(lab) + 1):
        if i == len(lab) or lab[i] != lab[s]:
            out.append([lab[s], s, i - 1])
            s = i
    # merge runs under 3 px into the previous run
    m = []
    for r in out:
        if m and r[2] - r[1] + 1 < 3:
            m[-1][2] = r[2]
        elif m and m[-1][0] == r[0]:
            m[-1][2] = r[2]
        else:
            m.append(r)
    return m


for c in cuts:
    s = cut('acid1b', c)
    R, G, B = s[:, 0], s[:, 1], s[:, 2]
    lab = []
    for r, g, b in zip(R, G, B):
        if r < 110:
            lab.append('#')
        elif r > 195 and r - g >= 30 and g - b >= 18:
            lab.append('S')
        elif r > 170 and r - g < 30 and g - b >= 18:
            lab.append('T')
        elif r > 165 and g - b < 18 and r - g >= 30:
            lab.append('p')
        else:
            lab.append('o')
    print('%s %d  clean   %s' % ('x' if vert else 'y', c,
                                 '  '.join('%s %d-%d' % (k, p0 + i, p0 + j) for k, i, j in runs(lab))))
    for name, thr in (('metal', 115), ('metal1', 100)):
        s = cut(name, c)[:, 0]
        lab = ['#' if v < thr else '.' for v in s]
        print('%s %d  %-6s  %s' % ('x' if vert else 'y', c, name,
                                   '  '.join('%d-%d' % (p0 + i, p0 + j) for k, i, j in runs(lab) if k == '#')))
