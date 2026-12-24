#!/usr/bin/env python3
"""The bodies of wide metals along rows (or columns), in both metal shots, as text.

usage: cdp3_mrow.py h X0 X1 Y [Y ...] [--min N] [--gap N]     rows y = Y, from x X0 to X1
       cdp3_mrow.py v Y0 Y1 X [X ...] [--min N] [--gap N]     columns x = X, from y Y0 to Y1

For re-read item R6 and the supply metals (R100): where a rail's body lies at a given height, to
draw it or to see that a drawn one sits on it. Per cut and per chip it prints the runs in which
the metal's yellow is found: a mean over 7 px across the cut and 3 px along it, chip 2 red 165 and
green 125 or more, chip 1 red 145 and green 105 or more (lower than tools/follow.py's test, which
the grain of a wide rail fails every few pixels). Runs closer than --gap (default 8) are joined,
runs shorter than --min (default 14) dropped. A run's ends are the inner sides of the metal's two
edge lines, good to about 3 px.

An aid for wide metals (25 px and more). It does not see thin dim metals (tracing guide, trap 19),
it joins two metals less than --gap apart, and a metal over an edge beneath is dark for 8-14 px:
read a cut beside any cut that surprises.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THR = {'metal': (165, 125), 'metal1': (145, 105)}


def runs(mask, lo, gap, mn):
    out = []
    start = None
    for i, m in enumerate(list(mask) + [False]):
        if m and start is None:
            start = i
        elif not m and start is not None:
            out.append([start, i - 1])
            start = None
    merged = []
    for r in out:
        if merged and r[0] - merged[-1][1] - 1 < gap:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return ['%d-%d' % (lo + a, lo + b) for a, b in merged if b - a + 1 >= mn]


def main():
    args = sys.argv[1:]
    mn, gap = 14, 8
    for flag in ('--min', '--gap'):
        if flag in args:
            i = args.index(flag)
            v = int(args[i + 1])
            del args[i:i + 2]
            if flag == '--min':
                mn = v
            else:
                gap = v
    if len(args) < 4 or args[0] not in ('h', 'v'):
        sys.exit(__doc__)
    mode = args[0]
    lo, hi = int(args[1]), int(args[2])
    cuts = [int(a) for a in args[3:]]
    shots = {n: np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in THR}
    for c in cuts:
        parts = []
        for n, (tr, tg) in THR.items():
            a = shots[n]
            if mode == 'h':
                blk = np.asarray(a[c - 3:c + 4, lo - 1:hi + 2, :3], dtype=float).mean(axis=0)
            else:
                blk = np.asarray(a[lo - 1:hi + 2, c - 3:c + 4, :3], dtype=float).mean(axis=1)
            sm = (blk[:-2] + blk[1:-1] + blk[2:]) / 3.0
            mask = (sm[:, 0] >= tr) & (sm[:, 1] >= tg)
            parts.append('%s: %s' % ('chip2' if n == 'metal' else 'chip1', ' '.join(runs(mask, lo, gap, mn)) or '-'))
        print('%s %d  %s' % ('y' if mode == 'h' else 'x', c, '   '.join(parts)))


if __name__ == '__main__':
    main()
