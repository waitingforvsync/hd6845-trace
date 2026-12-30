#!/usr/bin/env python3
"""A poly row under a channel of metal tracks, sample by sample along it, against two flank rows (text).

usage: tools/bd1_rowcut.py h Y X0 X1 STEP [--flank D] [--half N]
       tools/bd1_rowcut.py v X Y0 Y1 STEP [--flank D] [--half N]

`h`: along the row whose centre line is Y, from X0 to X1 every STEP px; `v`: down the column X. For each
sample, the mean of a patch (STEP wide along the cut, 2N+1 across it; N default 2) on the centre line and on
the two flank lines D px either side (default 22: clear of an 18-20 px row): R/G/B in chip 2's metal shot, red
minus green in chip 2's stripped shot, R/G/B in chip 1's clean shot, each as centre | flank- | flank+, and a
class for the centre: `M` a metal over it (metal shot red >= 177 and green >= 128), else `o` orange (open poly:
blue under 75 and red over green by 25 or more), else `.`; then the same class for chip 1's metal shot.

What it is for (notes/blocks/bd1.md, "Run 8", piece E; re-read item R97): a poly row followed end to end
under a channel: open poly (orange) in every gap between two tracks in both metal shots, salmon in the clean
shot under every track, against the flank rows, which show what field looks like at the same x. It prints
numbers and decides nothing.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    flank, half = 22, 2
    pos = []
    i = 0
    while i < len(a):
        if a[i] == '--flank':
            flank = int(a[i + 1]); i += 2
        elif a[i] == '--half':
            half = int(a[i + 1]); i += 2
        else:
            pos.append(a[i]); i += 1
    if len(pos) != 5 or pos[0] not in ('h', 'v'):
        sys.exit(__doc__)
    mode = pos[0]
    c, p0, p1, step = [int(v) for v in pos[1:]]
    A = {k: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for k, f in F.items()}

    def patch(layer, along, across):
        if mode == 'h':
            q = A[layer][across - half:across + half + 1, along:along + step, :3]
        else:
            q = A[layer][along:along + step, across - half:across + half + 1, :3]
        return np.asarray(q, dtype=float).reshape(-1, 3).mean(axis=0)

    def cls(v):
        if v[0] >= 177 and v[1] >= 128:
            return 'M'
        if v[2] < 75 and v[0] - v[1] >= 25:
            return 'o'
        return '.'

    print('# %s %d: %d..%d step %d, flanks -%d / +%d' % (mode, c, p0, p1, step, flank, flank))
    print('#%6s  %-11s %-11s %-11s  %-12s  %-11s %-11s %-11s  c2 c1' % (
        'x' if mode == 'h' else 'y', 'metal ctr', 'metal -', 'metal +', 'acid R-G c/-/+', 'clean ctr', 'clean -', 'clean +'))
    for s in range(p0, p1 + 1, step):
        m = [patch('metal', s, c + d) for d in (0, -flank, flank)]
        ac = [patch('acid', s, c + d) for d in (0, -flank, flank)]
        cl = [patch('acid1b', s, c + d) for d in (0, -flank, flank)]
        m1 = patch('metal1', s, c)
        f3 = lambda v: '%3.0f/%3.0f/%3.0f' % tuple(v)
        print('%7d  %s %s %s  %4.0f/%4.0f/%4.0f  %s %s %s  %s  %s' % (
            s, f3(m[0]), f3(m[1]), f3(m[2]), ac[0][0] - ac[0][1], ac[1][0] - ac[1][1], ac[2][0] - ac[2][1],
            f3(cl[0]), f3(cl[1]), f3(cl[2]), cls(m[0]), cls(m1)))


if __name__ == '__main__':
    main()
