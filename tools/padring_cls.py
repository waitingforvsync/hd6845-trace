#!/usr/bin/env python3
"""Colour classes of the clean shot (chip 1, acid1b) along a cut, as runs of text.

usage: padring_cls.py row Y X0 X1 [--half N] [--min L]
       padring_cls.py col X Y0 Y1 [--half N] [--min L]

Walks the cut pixel by pixel; a sample is the mean over a strip of 2N+1 px across the cut
(default N = 1). Each sample of the clean shot gets one class, and runs of one class of L px
or more (default 3; shorter ones are folded into the run before) are printed with their ends,
length and mean R G B in the clean shot, and beside it the mean of chip 2's metal shot and of
chip 1's metal shot over the same run:

  green   (first) green 8 or more over red, and 100 or more: open diffusion in the bottom band
          (and fringes under the wide supply band, where the clean shot has interference colours)
  dark    red under 125: an edge line, a ring, the bar at the edge of a metal's margin
  salmon  red 165 or more and red minus green 38 or more: poly where metal was above
  red     red minus green 38 or more, red under 165: poly in the open (dark red-brown)
  cream   red 160 or more and red minus green under 38: diffusion where metal was above
          (and field under a wide metal's middle: grey-khaki, guide trap 1)
  green   green over red by less than that
  other   anything else (open field is khaki here: about 135/120/85)

Written for the input protection cells of the bottom band (`notes/blocks/padring.md`, run 2),
which lie half under metal: `tools/padring_runs.py` finds edge lines by darkness and does not
separate salmon from cream. The classes are a first reading; read the numbers.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def cls(r, g, b):
    if g >= r + 8 and g >= 100:
        return 'green'
    if r < 125:
        return 'dark'
    if r - g >= 38:
        return 'salmon' if r >= 165 else 'red'
    if g > r:
        return 'green'
    if r >= 160:
        return 'cream'
    return 'other'


def main():
    a = sys.argv[1:]
    half = int(take(a, '--half', 1))
    mn = int(take(a, '--min', 3))
    if len(a) != 4 or a[0] not in ('row', 'col'):
        sys.exit(__doc__)
    c, p0, p1 = map(int, a[1:])
    names = [('acid1b', 'acid1b.npy'), ('metal', 'metal.npy'), ('metal1', 'metal1.npy')]
    A = {l: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for l, f in names}

    def strip(l):
        if a[0] == 'row':
            return np.asarray(A[l][c - half:c + half + 1, p0:p1 + 1], dtype=float).mean(0)
        return np.asarray(A[l][p0:p1 + 1, c - half:c + half + 1], dtype=float).mean(1)

    S = {l: strip(l) for l, _ in names}
    k = [cls(*px) for px in S['acid1b']]
    runs = []
    i = 0
    n = len(k)
    while i < n:
        j = i
        while j + 1 < n and k[j + 1] == k[i]:
            j += 1
        runs.append([i, j, k[i]])
        i = j + 1
    out = []
    for r in runs:
        if out and (r[1] - r[0] + 1 < mn or out[-1][2] == r[2]):
            out[-1][1] = r[1]
        else:
            out.append(r)
    print('%s %d, %d-%d; classes of the clean shot' % (a[0], c, p0, p1))
    print('  from    to  len  class   ' + '  '.join('%-11s' % l for l, _ in names))
    for i, j, d in out:
        print('%6d %5d %4d  %-6s  ' % (p0 + i, p0 + j, j - i + 1, d)
              + '  '.join('%3d %3d %3d' % tuple(S[l][i:j + 1].mean(0)) for l, _ in names))


if __name__ == '__main__':
    main()
