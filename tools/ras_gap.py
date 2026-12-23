#!/usr/bin/env python3
"""A cut through both metal shots as one line of characters per chip, 1 px a character (text).

usage: ras_gap.py col X Y0 Y1 [--half 2]      down a column
       ras_gap.py row Y X0 X1 [--half 2]      along a row
       (run from the repository's root; reads cache/metal.npy and cache/metal1.npy)

For trap 16's test (b) (re-read item R11): what lies between a pad and a metal that passes it.
Each sample is the median over 2*half+1 px across the cut:
  #  metal by the follower's test (red > 177 and green > 128)
  p  orange: open poly (red > 125, green < 125, blue < 62, red - green > 30)
  o  red 140-177 and not orange: bare ground, or dim metal (read its green and blue with px.py)
  :  red 100-139
  .  red under 100: an edge line or a ring
A metal that runs into a pad shows # up to the ring (a run of . of about 8-12 px) with nothing
between; a metal that stops short shows its own edge (.), ground (o or p) and then the ring.
A ruler line with the coordinate of every tenth sample is printed above.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')

def main():
    a = sys.argv[1:]
    half = 2
    if '--half' in a:
        i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
    kind, c, a0, a1 = a[0], int(a[1]), int(a[2]), int(a[3])
    ruler = ''.join('|' if p % 10 == 0 else ' ' for p in range(a0, a1 + 1))
    print('        %d' % (a0 if a0 % 10 == 0 else a0), '(first | at %d, one every 10 px)' % (a0 + (-a0) % 10))
    print('        ' + ruler)
    for nm, f in (('chip 2', 'metal.npy'), ('chip 1', 'metal1.npy')):
        arr = ld(f)
        if kind == 'col':
            s = np.asarray(arr[a0:a1 + 1, c - half:c + half + 1, :3]).astype(float)
        else:
            s = np.asarray(arr[c - half:c + half + 1, a0:a1 + 1, :3]).astype(float).transpose(1, 0, 2)
        m = np.median(s, axis=1)
        out = ''
        for r, g, b in m:
            if r > 177 and g > 128: out += '#'
            elif r > 125 and g < 125 and b < 62 and r - g > 30: out += 'p'
            elif r >= 140: out += 'o'
            elif r >= 100: out += ':'
            else: out += '.'
        print('%-7s %s' % (nm, out))

main()
