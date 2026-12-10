#!/usr/bin/env python3
"""Every copy of one buried-contact box of a cell, with the colour at its centre in three shots, as text.

usage: eof_copies.py FILE.txt:LINE      e.g.  eof_copies.py tl1.txt:279   (run from the repository's root;
                                        every trace file is loaded: do not run it through tools/t.sh)

FILE.txt:LINE names a `B` line inside a `@cell`. For the master and for every `@inst` of the cell in any
trace file it prints where the box lies and the mean colour (5 x 5 px) at its centre in chip 1's clean
shot (acid1b) and in the two metal shots, and on how many of the 40 rows north and the 40 rows south of
the box either metal shot has metal within 8 px of the centre column (whether a vertical metal runs
over this copy: all the cells' copies so far stand upright or upside down).

What it is for (tracing guide, trap 27 (b)): where a thin metal passes over a box as wide as itself, no
edge line on the box's rows is certainly the metal's own. The clean shot's colour at the box's centre
then separates the copies that a metal covered (protected: cream or tan, red over about 170) from those
in the open (dark, red under about 100): `eof` run 126 read the two node boxes of the latch copies in
column B so (twelve covered copies 174-206/152-170/113-139, seven uncovered 61-88/42-58/40-56). It shows
that chip 1's metal lay over the box's centre; it says nothing about a contact, and nothing about chip 2.
"""
import sys, os
sys.path.insert(0, 'tools')
import numpy as np, tracelib
t = tracelib.Trace()
ld = lambda n: np.load(os.path.join('cache', n), mmap_mode='r')
m2, m1, cl = ld('metal.npy'), ld('metal1.npy'), ld('acid1b.npy')
line = sys.argv[1]   # e.g. tl1.txt:279
def mean(a, x, y, r=2):
    return tuple(int(v) for v in np.asarray(a[y-r:y+r+1, x-r:x+r+1, :3]).reshape(-1,3).mean(axis=0))
for it in t.items:
    if it.src.endswith(line) and it.layer == 'B':
        b = it.geom.bounds
        cx, cy = int((b[0]+b[2])/2), int((b[1]+b[3])/2)
        # a vertical metal over the box: rows of the 40 px north and the 40 px south of it on which
        # either metal shot passes the follower's test (red > 177, green > 128) within 8 px of the centre x
        n = 0
        for y in list(range(int(b[1]) - 40, int(b[1]))) + list(range(int(b[3]) + 1, int(b[3]) + 41)):
            ok = False
            for a in (m2, m1):
                r = np.asarray(a[y, cx - 8:cx + 9, :3]).astype(float)
                r = (r[:-2] + r[1:-1] + r[2:]) / 3
                ok = ok or bool(((r[:, 0] > 177) & (r[:, 1] > 128)).any())
            n += ok
        print('%-16s box %d-%d x %d-%d  centre clean %s  m2 %s  m1 %s  metal on %d of 80 rows N and S' % (
            it.src.split('trace/')[1].split(' ')[0] if '<-' in it.src else 'master',
            b[0], b[2], b[1], b[3], mean(cl, cx, cy), mean(m2, cx, cy), mean(m1, cx, cy), n))
