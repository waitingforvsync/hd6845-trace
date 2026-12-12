#!/usr/bin/env python3
"""What lies along vertical cuts in open ground, as one character per STEP px: chip 2's stripped shot.

usage: ur_colmap.py Y0 Y1 STEP X [X ...] [--h]     (run from the repository's root)
       with --h the cuts are horizontal: ur_colmap.py --h X0 X1 STEP Y [Y ...]

For each cut it prints a string, one character per STEP px (3x3 mean of cache/acid_aligned.npy), from the
red minus green of the chip-2 stripped shot (tracing guide, trap 21: field 0-4, diffusion 13-17 and more,
poly 40-80):

  #  dark (red under 95: an edge line)        .  field (R-G under 6)
  -  between (6-11)                            D  diffusion (12-34)
  P  poly (35 and more)

Lines are broken every 100 px with the coordinate in front. Written for the column of wide transistors
east of the scan line counter's rows (`notes/blocks/ur.md`, "Run 4"): where each source box begins and
ends between the metal tracks. Limits: it is right only in OPEN ground (under a metal the stripped shot
has fringes and a thin metal's ghost reads red: trap 40), a dark edge pixel reads near zero like field
(trap 34), and a narrow band between two edges takes its flanks' colour (trap 38). A list of places to
look at, not a reading.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = np.load(os.path.join(ROOT, 'cache', 'acid_aligned.npy'), mmap_mode='r')


def cls(x, y):
    c = np.asarray(a[y - 1:y + 2, x - 1:x + 2, :3], float).reshape(-1, 3).mean(0)
    if c[0] < 95:
        return '#'
    d = c[0] - c[1]
    return '.' if d < 6 else '-' if d < 12 else 'D' if d < 35 else 'P'


def main():
    args = [v for v in sys.argv[1:] if v != '--h']
    horiz = '--h' in sys.argv
    t0, t1, step = map(int, args[:3])
    for c in map(int, args[3:]):
        print(('y %d' if horiz else 'x %d') % c)
        for s in range(t0, t1, 100):
            row = ''.join(cls(t, c) if horiz else cls(c, t) for t in range(s, min(s + 100, t1), step))
            print('  %5d %s' % (s, row))


main()
