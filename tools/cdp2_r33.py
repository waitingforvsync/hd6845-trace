#!/usr/bin/env python3
"""Re-read item R33: what lies under a rail, read by profiles instead of tools/railprof.py.

usage: cdp2_r33.py col X[,X...] Y0 Y1 [STEP]      down the rail at each X, one line per y
       cdp2_r33.py row Y[,Y...] X0 X1 [STEP]      across the rail at each Y, one line per x

For every sample (a 3x3 mean) it prints the clean shot's R/G/B (chip 1, acid1b) and, after a bar,
the red of chip 1's and chip 2's metal shots there (an edge underneath is a dark line across the
rail in both: red under about 110 where the rail's body has 180 and more).

After the numbers a letter for the clean shot's colour, by rules fitted under the rails x 8030-8076
and x 8375-8425 of the logic left of rows B (2027-01-02; controls in notes/blocks/cdp2.md, "Run 11"):
  k  pink: field within about 12 px of a rail's edge (red - green 45 or more, blue within 12 of green)
  f  grey-khaki: field under the middle of a rail (red - green under 32, green - blue 25 or more,
     red under 175)
  d  tan: diffusion under metal (red 175 or more, red - green under 40, green - blue 25 or more)
  p  salmon or cream: poly under metal (red 200 or more, red - green 40 or more, green - blue 30 or more)
  #  dark (red under 120): an edge line, a contact's pit
  .  none of these
The letters are an aid for finding the run ends; the numbers are the reading. tools/railprof.py calls
'f' diffusion (tracing guide, trap 18): that is what this item re-reads.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')


def mean3(a, x, y):
    return a[y - 1:y + 2, x - 1:x + 2, :3].reshape(-1, 3).mean(axis=0)


def cls(r, g, b):
    if r < 120:
        return '#'
    if r - g >= 45 and abs(g - b) <= 12:
        return 'k'
    if r >= 200 and r - g >= 40 and g - b >= 30:
        return 'p'
    if r >= 175 and r - g < 40 and g - b >= 25:
        return 'd'
    if r < 175 and r - g < 32 and g - b >= 25:
        return 'f'
    return '.'


def main():
    a = sys.argv[1:]
    if len(a) < 4 or a[0] not in ('col', 'row'):
        sys.exit(__doc__)
    fixed = [int(t) for t in a[1].split(',')]
    p0, p1 = int(a[2]), int(a[3])
    step = int(a[4]) if len(a) > 4 else 3
    clean, m1, m2 = ld('acid1b.npy'), ld('metal1.npy'), ld('metal.npy')
    lab = 'x' if a[0] == 'col' else 'y'
    print('%5s  ' % ('y' if a[0] == 'col' else 'x') +
          '   '.join('%s %-5d clean R/G/B | m1 m2' % (lab, f) for f in fixed))
    for v in range(p0, p1 + 1, step):
        out = []
        for f in fixed:
            x, y = (f, v) if a[0] == 'col' else (v, f)
            r, g, b = mean3(clean, x, y)
            out.append('%3d/%3d/%3d %s | %3d %3d' % (r, g, b, cls(r, g, b), mean3(m1, x, y)[0], mean3(m2, x, y)[0]))
        print('%5d  ' % v + '     '.join(out))


if __name__ == '__main__':
    main()
