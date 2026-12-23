"""Check the pieces of a row-wide diffusion strip against the edge lines in both metal shots (text).

usage: rdp2_stripcheck.py TRACEFILE Y0 Y1 [--inset N] [--step N] [--tol N]

Takes every plain rectangle `D x0,y0:x1,y1` of TRACEFILE (cell bodies are skipped) whose y range lies
inside Y0..Y1 and is 18-28 px tall: the pieces of a match strip between the comparator cells (rdp2
run 5, re-read item R95). For each it samples the columns from x0+inset to x1-inset (default inset
14: the ends overlap the cells, where the strip's bottom edge is the cell's gate) every --step px
(default 6) and counts, for each chip's metal shot, the columns that have an edge-line minimum
(tools/rdp2_stripy.py's measure, --half 1) within --tol px (default 3) of the piece's top and of its
bottom. Prints one line per piece: "x0-x1 y0-y1  n columns  chip 2 top a bottom b | chip 1 top c
bottom d". A piece that lies on the strip has nearly all columns in all four counts; columns short
of that are places to look at (a tab leaving the strip removes the top line there). It says nothing
about what the band is. Run from the repository's root.
"""
import os
import re
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rdp2_stripy import minima, take, ROOT  # noqa: E402


def main():
    args = sys.argv[1:]
    if len(args) < 3:
        sys.exit(__doc__)
    inset = take(args, '--inset', 14)
    step = take(args, '--step', 6)
    tol = take(args, '--tol', 3)
    path, lo, hi = args[0], int(args[1]), int(args[2])
    m2 = np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r')
    m1 = np.load(os.path.join(ROOT, 'cache', 'metal1.npy'), mmap_mode='r')
    incell = False
    for line in open(path):
        if line.startswith('@cell'):
            incell = True
        elif line.startswith('@end'):
            incell = False
        m = re.match(r'D (\d+),(\d+):(\d+),(\d+)', line)
        if incell or not m:
            continue
        x0, y0, x1, y1 = map(int, m.groups())
        if not (lo <= y0 and y1 <= hi and 18 <= y1 - y0 <= 28):
            continue
        xs = list(range(x0 + inset, x1 - inset + 1, step))
        c = [0, 0, 0, 0]
        for x in xs:
            for k, img in enumerate((m2, m1)):
                ys = [y for y, _ in minima(img, x, y0 - 30, y1 + 30, 1, 18)]
                c[2 * k] += any(abs(y - y0) <= tol for y in ys)
                c[2 * k + 1] += any(abs(y - y1) <= tol for y in ys)
        print('%d-%d y %d-%d  %d columns  chip 2 top %d bottom %d | chip 1 top %d bottom %d'
              % (x0, x1, y0, y1, len(xs), c[0], c[1], c[2], c[3]))


if __name__ == '__main__':
    main()
