#!/usr/bin/env python3
"""Where a thin VERTICAL metal lies, row by row, from three shots at once, as text (eof run 126).

usage: eof_vstrip.py XC Y0 Y1 [STEP] [--reach N] [--all]
       (run from the repository's root, or through tools/t.sh)

For a thin metal believed to run down x = XC. Every STEP rows (default 4; each a mean of 3 rows, each
sample a mean of 3 px along x) and within --reach px of XC (default 22) it prints:
  m2, m1   the run of metal nearest XC in chip 2's and chip 1's metal shot (the follower's test: red over
           177 and green over 128), as x0-x1, or "-" when no sample within 8 px of XC passes;
  cl       the run of PROTECTED colour nearest XC in chip 1's clean shot (red over 168: pink field,
           salmon poly, tan or cream diffusion under where metal was; open ground, open poly and open
           diffusion are all under that), as x0-x1, with the mean colour of the run's middle third.
Consecutive rows that agree within 2 px on every number are folded into one line "Ya-Yb" (--all: not).

What it is for: a thin metal that goes dark in both metal shots over every box it crosses (tracing
guide, traps 22, 27) cannot be followed by the metal test; the clean shot's protected strip, as wide as
the metal plus its margins, runs on where the metal was and stops where it ends or turns. A strip that
keeps its two edges through a dark stretch is the metal's; a strip that widens is a pad, a corner or
another metal beside it; no strip is open ground. Limits: a wide metal or rail beside the line merges
with its strip (the run then reaches the window's edge: printed with "<" or ">"); under a box the clean
shot can be dark or green though the metal is there (trap 27 (b)); it says nothing about contacts. An
aid for placing the line; every end, corner and box is still read on a view.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')


def nearest_run(mask, xs, xc, tol):
    """The run of True in mask that contains or lies nearest to xc (within tol), as (i0, i1) or None."""
    idx = np.flatnonzero(mask)
    if idx.size == 0:
        return None
    runs = []
    s = idx[0]; p = idx[0]
    for i in idx[1:]:
        if i != p + 1:
            runs.append((s, p)); s = i
        p = i
    runs.append((s, p))
    best = None; bd = None
    for a, b in runs:
        d = 0 if xs[a] <= xc <= xs[b] else min(abs(xs[a] - xc), abs(xs[b] - xc))
        if d <= tol and (bd is None or d < bd):
            best, bd = (a, b), d
    return best


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if len(a) < 3:
        print(__doc__); sys.exit(1)
    xc, y0, y1 = int(a[0]), int(a[1]), int(a[2])
    step = int(a[3]) if len(a) > 3 else 4
    reach = 22
    if '--reach' in sys.argv:
        reach = int(sys.argv[sys.argv.index('--reach') + 1])
    fold = '--all' not in sys.argv
    m2 = ld('metal.npy'); m1 = ld('metal1.npy'); cl = ld('acid1b.npy')
    xs = np.arange(xc - reach, xc + reach + 1)

    def prof(arr, y):
        blk = np.asarray(arr[y - 1:y + 2, xs[0] - 1:xs[-1] + 2, :3]).astype(float).mean(axis=0)
        return (blk[:-2] + blk[1:-1] + blk[2:]) / 3.0

    rows = []
    for y in range(y0, y1 + 1, step):
        out = []
        for arr in (m2, m1):
            p = prof(arr, y)
            r = nearest_run((p[:, 0] > 177) & (p[:, 1] > 128), xs, xc, 8)
            out.append(None if r is None else (int(xs[r[0]]), int(xs[r[1]])))
        p = prof(cl, y)
        r = nearest_run(p[:, 0] > 168, xs, xc, 8)
        if r is None:
            out.append(None); col = None
        else:
            n = r[1] - r[0] + 1
            mid = p[r[0] + n // 3: r[1] - n // 3 + 1]
            col = tuple(int(round(v)) for v in mid.mean(axis=0))
            out.append((int(xs[r[0]]), int(xs[r[1]])))
        rows.append((y, out, col))

    def same(u, v):
        for p, q in zip(u, v):
            if (p is None) != (q is None):
                return False
            if p is not None and (abs(p[0] - q[0]) > 2 or abs(p[1] - q[1]) > 2):
                return False
        return True

    def fmt(r):
        if r is None:
            return '    -    '
        l = '<' if r[0] == xs[0] else ' '
        g = '>' if r[1] == xs[-1] else ' '
        return '%s%d-%d%s' % (l, r[0], r[1], g)

    print('thin metal near x %d, rows y %d-%d step %d, window +-%d' % (xc, y0, y1, step, reach))
    print('   rows          m2 (chip 2)  m1 (chip 1)  cl (clean, protected)  colour')
    i = 0
    while i < len(rows):
        j = i
        if fold:
            while j + 1 < len(rows) and same(rows[i][1], rows[j + 1][1]):
                j += 1
        y, out, col = rows[i]
        lab = '%d' % y if j == i else '%d-%d' % (y, rows[j][0])
        print('  %-13s %-12s %-12s %-12s %s' % (lab, fmt(out[0]), fmt(out[1]), fmt(out[2]),
                                               '' if col is None else '%d/%d/%d' % col))
        i = j + 1


if __name__ == '__main__':
    main()
