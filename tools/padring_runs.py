#!/usr/bin/env python3
"""Edge lines along a cut, and the mean colour of each stretch between them, as text.

usage: padring_runs.py row Y X0 X1 [--half N] [--thr T] [--shot metal|metal1|acid|acid1b]
       padring_runs.py col X Y0 Y1 [--half N] [--thr T] [--shot ...]

Walks the cut pixel by pixel. A sample is the mean over a strip of 2N+1 px across the cut
(default N = 1). A stretch is "dark" where the red of the chosen shot (default: chip 2's metal
shot) is under T (default 115): the edge lines of poly and diffusion, rings, pits. Prints
every stretch (dark or not) of 3 px or more with its ends, its length and its mean R G B in
chip 2's metal shot, chip 2's stripped shot and chip 1's clean shot (and, with --shot metal1,
chip 1's metal shot as a fourth column: the one to read where chip 2 is stained, as at the die's
bottom-right corner), and a class guessed from chip 2's two shots for the stretches that are not dark:

  metal  bright yellow in the metal shot (red over 185 and green over 150)
  poly   orange in the metal shot (red minus green of 38 or more, blue under 72)
  plain  anything else (field or diffusion: the two do not separate in the metal shot;
         in the stripped shot red minus green is 0-8 on field and 12-25 on diffusion here,
         and in the clean shot open diffusion is green, protected diffusion cream)

Written for the pad ring's protection cells (`notes/blocks/padring.md`), where the layout is
large plain areas between edge lines: one cut gives a strip's two edges and what lies
between. The classes are a first guess (colours drift, and a stretch under 8 px between two
edge lines is darkened by them): read the numbers.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}
SHOW = ['metal', 'acid', 'acid1b']


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def main():
    a = sys.argv[1:]
    half = int(take(a, '--half', 1))
    thr = int(take(a, '--thr', 115))
    shot = take(a, '--shot', 'metal')
    if len(a) != 4 or a[0] not in ('row', 'col'):
        sys.exit(__doc__)
    c, p0, p1 = map(int, a[1:])
    A = {l: np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r') for l in set(SHOW + [shot])}

    def strip(l):
        if a[0] == 'row':
            return np.asarray(A[l][c - half:c + half + 1, p0:p1 + 1], dtype=float).mean(0)
        return np.asarray(A[l][p0:p1 + 1, c - half:c + half + 1], dtype=float).mean(1)

    S = {l: strip(l) for l in A}
    show = SHOW + ([shot] if shot not in SHOW else [])
    dark = S[shot][:, 0] < thr
    runs = []
    i = 0
    n = len(dark)
    while i < n:
        j = i
        while j + 1 < n and dark[j + 1] == dark[i]:
            j += 1
        runs.append([i, j, bool(dark[i])])
        i = j + 1
    # fold runs shorter than 3 px into the run before them
    out = []
    for r in runs:
        if out and r[1] - r[0] + 1 < 3:
            out[-1][1] = r[1]
        elif out and out[-1][2] == r[2]:
            out[-1][1] = r[1]
        else:
            out.append(r)
    print('%s %d, %d-%d; dark = %s red under %d' % (a[0], c, p0, p1, shot, thr))
    print('  from    to  len  class   ' + '  '.join('%-11s' % l for l in show))
    for i, j, d in out:
        m = {l: S[l][i:j + 1].mean(0) for l in show}
        if d:
            cls = 'dark'
        else:
            r, g, b = m['metal']
            if r > 185 and g > 150:
                cls = 'metal'
            elif r - g >= 38 and b < 72:
                cls = 'poly'
            else:
                cls = 'plain'
        print('%6d %5d %4d  %-6s  ' % (p0 + i, p0 + j, j - i + 1, cls)
              + '  '.join('%3d %3d %3d' % tuple(m[l]) for l in show))


if __name__ == '__main__':
    main()
