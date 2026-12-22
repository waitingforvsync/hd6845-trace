#!/usr/bin/env python3
"""Poly runs along a row or a column, as text (clock run 3, 2026-12-22).

usage: clock_polyrow.py row Y X0 X1 [--under]     clock_polyrow.py col X Y0 Y1 [--under]

In the open (default): the runs where BOTH metal shots show poly's orange (chip 2: red over 140, red minus
green over 28, blue under 80; chip 1: red over 105, red minus green over 35), 3 x 3 means at every pixel, runs of
6 px or more, gaps of 2 px bridged. With --under (under a metal): the runs where the clean shot (acid1b) is
salmon (red over 200, red minus green over 45): poly in the protected colours. It prints each run's ends; the
edge lines lie 2-4 px outside them. A reading aid for gate positions: look at a view before drawing from it.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(n):
    p = os.path.join(ROOT, 'cache', n + '_aligned.npy')
    if not os.path.exists(p):
        p = os.path.join(ROOT, 'cache', n + '.npy')
    return np.load(p, mmap_mode='r')


def m3(a, x, y):
    return a[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).astype(float).mean(0)


def main():
    a = [t for t in sys.argv[1:] if not t.startswith('--')]
    under = '--under' in sys.argv
    if len(a) != 4:
        sys.exit(__doc__)
    kind, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
    m, m1, cl = load('metal'), load('metal1'), load('acid1b')
    hit = []
    for p in range(p0, p1 + 1):
        x, y = (p, c) if kind == 'row' else (c, p)
        if under:
            v = m3(cl, x, y)
            ok = v[0] > 200 and v[0] - v[1] > 45
        else:
            v, w = m3(m, x, y), m3(m1, x, y)
            ok = (v[0] > 140 and v[0] - v[1] > 28 and v[2] < 80) and (w[0] > 105 and w[0] - w[1] > 35)
        hit.append(ok)
    runs, s, gap = [], None, 0
    for i, h in enumerate(hit + [False, False, False]):
        if h:
            if s is None:
                s = i
            e, gap = i, 0
        elif s is not None:
            gap += 1
            if gap > 2:
                if e - s + 1 >= 6:
                    runs.append((p0 + s, p0 + e))
                s = None
    print('%s %d %s: ' % (kind, c, 'under metal (clean shot)' if under else 'open (both metal shots)') +
          '  '.join('%d-%d' % r for r in runs))


if __name__ == '__main__':
    main()
