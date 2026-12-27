#!/usr/bin/env python3
"""The supply rail's two edge lines through each latch copy of rdp3, in both metal shots (text).

usage: rdp3_notch.py east            the east edge line at 18 heights of every copy (the notch beside the strap's pad)
       rdp3_notch.py west            the west edge line at 10 heights of every copy (the rail is 10 px wider there)
       rdp3_notch.py site C Y0 Y1 [STEP]   both edge lines of the rail whose body centre is x C, every STEP px of y

rdp3 run 5 (2026-12-26, after review round 2) drew each supply rail with a notch 12 px deep in its east edge beside
the latch's strap pad (master y 13098-13168) and 10 px wider on the west all through the latch (master y 13038-13222).
These are the measurements, kept as they were run then (they were scratch scripts, cache/scratch/rdp3/notch.py,
notch_sites.py and west_sites.py, until run 6 put them in git).

Copies: the eight rails through rows RA and RB (body centres x 13998 ... 16730; a copy of those rows is the master
upside down, die y = 26300 - master y + dy) and the five through row AR (x 14391 ... 15951). Heights are the
master's y. One line per copy: `ROW C  Y:chip2/chip1 ...`.

east: at each height the first dark minimum east of the body centre, as its distance from the centre (`--` if none
within 60 px): +26 to +29 where the rail's own edge line is the first (master y 13172-13180), +12 to +18 where a
line lies inside it, and +0 to +9 where the centre column is itself dark (the supply contact, an edge underneath).
What run 5 read from them is in notes/blocks/rdp3.md, "Run 5", piece `rails`.
west: at each height the darkest column between 49 and 19 px west of the centre, as its distance from the centre:
about -37 where the rail is wider, about -27 where it is not.
"""
import sys
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
shots = {n: np.load(os.path.join(ROOT, 'cache', '%s.npy' % n), mmap_mode='r') for n in ('metal', 'metal1')}
ARR = [13998, 14390, 14781, 15170, 15560, 15950, 16340, 16730]
DYA = [-853, -853, -853, -853, -854, -854, -854, -854]
DYB = [-1699, -1699, -1699, -1699, -1700, -1699, -1700, -1699]
SITES = []
for c, da, db in zip(ARR, DYA, DYB):
    SITES.append(('RB', c, lambda y, d=db: 26300 - y + d))
    SITES.append(('RA', c, lambda y, d=da: 26300 - y + d))
for c in [14391, 14781, 15171, 15560, 15951]:
    SITES.append(('AR', c, lambda y: y))


def edge(a, c, y, side):
    """First dark minimum east (side=+1) or west (-1) of the body centre c."""
    row = a[y - 1:y + 2, c - 60:c + 61].astype(float).sum(axis=2).mean(axis=0) / 3
    i = 60
    while 0 < i < 120 and row[i] >= 110:
        i += side
    if not 0 < i < 120:
        return None
    j = i
    while 0 < j + side < 120 and row[j + side] <= row[j]:
        j += side
    return c - 60 + j


def wmin(a, c, y):
    r = a[y - 1:y + 2, c - 49:c - 18].astype(float).sum(axis=2).mean(axis=0) / 3
    return int(r.argmin()) - 49


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('east', 'west', 'site'):
        sys.exit(__doc__)
    if a[0] == 'site':
        c, y0, y1 = int(a[1]), int(a[2]), int(a[3])
        step = int(a[4]) if len(a) > 4 else 2
        for y in range(y0, y1 + 1, step):
            print(y, ' '.join('%s E %s W %s' % (n, edge(s, c, y, 1), edge(s, c, y, -1)) for n, s in shots.items()))
        return
    for row, c, f in SITES:
        out = []
        if a[0] == 'east':
            for my in (13050, 13060, 13075, 13090, 13096, 13100, 13106, 13112, 13120, 13130, 13140, 13150, 13158, 13164, 13168, 13172, 13176, 13180):
                e = [edge(s, c, f(my), 1) for s in shots.values()]
                out.append('%s:%s' % (my, '/'.join('--' if v is None else '%+d' % (v - c) for v in e)))
        else:
            for my in (13010, 13045, 13070, 13093, 13112, 13124, 13150, 13196, 13214, 13237):
                out.append('%d:%s' % (my, '/'.join('%+d' % wmin(s, c, f(my)) for s in shots.values())))
        print(row, c, ' '.join(out))


main()
