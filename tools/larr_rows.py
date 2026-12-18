#!/usr/bin/env python3
"""The same profile in each of the fourteen lower rows of the left array, as text (no image).

usage: larr_rows.py row Y X0 X1 STEP [--layer acid1b] [--r 1] [--rgb]
       larr_rows.py col X Y0 Y1 STEP [--layer acid1b] [--r 1] [--rgb]
       larr_rows.py pt X,Y [X,Y ...] [--layer acid1b] [--r 2]

Coordinates are those of the master row s1 (y 11470-11947). The copies are taken at the offsets
that `eof` found for its cells of the east column (findcell, 2026-11-21): dy -478, 0, 477, 954,
1431, 1909, 2385 with dx 0 (s0-s6) and dy 3079, 3557, 4034, 4684, 5162, 5639, 6116 with dx 1
(s7-s13). No per-row nudge is made: a copy can lie 1-3 px off.

row / col print one line per row of the array: one character per sample, classed from the colour
(the clean shot's classes hold only under metal or within its 10 px margin):
  clean shot (acid1b)   P poly (salmon)   G poly over a channel (brighter)   D diffusion (tan)
                        f field (pink)    k field under a rail's middle (grey-khaki)
                        g green (open ground, a contact hole, a gap between metals)   # dark   . other
  chip-2 stripped shot (acid)   P poly (orange: red over green by 35 or more)   n not poly   # dark
  metal shots (metal, metal1)   M metal (bright yellow)   o orange (open poly)   n plain   # dark
and a last line `med` with the class of the median colour over the rows. With --rgb the median
colour over the fourteen rows is printed as numbers instead, one sample per line, with the lowest
and highest red among the rows. pt prints R G B of every point in every row.

It is an aid for comparing the copies of a cell and for reading a junction on the median of the
rows; a class letter is not a reading. Look at the numbers (--rgb, or tools/px.py at the row's
own coordinates) where a letter decides something.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
OFFS = [(0, -478), (0, 0), (0, 477), (0, 954), (0, 1431), (0, 1909), (0, 2385),
        (1, 3079), (1, 3557), (1, 4034), (1, 4684), (1, 5162), (1, 5639), (1, 6116)]


def take(args, flag, default=None):
    if flag not in args:
        return default
    i = args.index(flag)
    v = args[i + 1]
    del args[i:i + 2]
    return v


def cls(layer, c):
    r, g, b = c
    if layer == 'acid1b':
        if r < 130 and g < 125:
            return '#'
        if g > r + 4 and g > b + 20:
            return 'g'
        if r >= 236 and r - g >= 55 and g >= 145:
            return 'G'
        if r >= 200 and r - g >= 40 and g >= 140:
            return 'P'
        if r >= 165 and g >= 148 and r - g <= 38:
            return 'D'
        if r >= 165 and g < 145 and b >= g - 30:
            return 'f'
        if 125 <= r < 180 and abs(r - g) < 45:
            return 'k'
        return '.'
    if layer in ('acid', 'acid1'):
        if r < 95:
            return '#'
        return 'P' if r - g >= 35 else 'n'
    if r < 110:
        return '#'
    if r > 177 and g > 140 and b > 60:
        return 'M'
    if r - g >= 35 and b < 80:
        return 'o'
    return 'n'


def main():
    a = sys.argv[1:]
    layer = take(a, '--layer', 'acid1b')
    rgb = '--rgb' in a
    if rgb:
        a.remove('--rgb')
    if not a or a[0] not in ('row', 'col', 'pt') or layer not in F:
        sys.exit(__doc__)
    A = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')

    def samp(x, y, r):
        return A[y - r:y + r + 1, x - r:x + r + 1].reshape(-1, 3).mean(0)

    if a[0] == 'pt':
        r = int(take(a, '--r', 2))
        pts = [tuple(map(int, t.split(','))) for t in a[1:]]
        print('row   ' + '  '.join('%5d,%5d ' % p for p in pts))
        for i, (dx, dy) in enumerate(OFFS):
            print('s%-3d  ' % i + '  '.join('%3d %3d %3d' % tuple(samp(x + dx, y + dy, r)) for x, y in pts))
        return
    r = int(take(a, '--r', 1))
    c, p0, p1, st = map(int, a[1:5])
    vs = list(range(p0, p1 + 1, st))
    pts = [(c, v) if a[0] == 'col' else (v, c) for v in vs]
    S = np.array([[samp(x + dx, y + dy, r) for x, y in pts] for dx, dy in OFFS])
    med = np.median(S, axis=0)
    if rgb:
        print('%s  median R G B   red min-max   class' % ('y' if a[0] == 'col' else 'x'))
        for k, v in enumerate(vs):
            print('%5d  %3d %3d %3d   %3d-%3d   %s' % ((v,) + tuple(med[k]) + (S[:, k, 0].min(), S[:, k, 0].max(),
                                                                         cls(layer, med[k]))))
        return
    print('%s %s %d: %d to %d step %d, layer %s' % (a[0], 'x' if a[0] == 'col' else 'y', c, p0, p1, st, layer))
    for i in range(len(OFFS)):
        print('s%-3d %s' % (i, ''.join(cls(layer, S[i, k]) for k in range(len(vs)))))
    print('med  %s' % ''.join(cls(layer, med[k]) for k in range(len(vs))))


if __name__ == '__main__':
    main()
