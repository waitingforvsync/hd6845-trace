#!/usr/bin/env python3
"""The two edge lines and the body of a thin HORIZONTAL metal, column by column, as text (eof run 88).

usage: eof_hpair.py YN YS X0 X1 [--win N] [--d N] [--thr N] [--min N] [--str] [--shifts LIST]
                    [--layers metal,metal1]
       (run from the repository's root, or through tools/t.sh)

The horizontal form of tools/eof_edgepair.py (same line test, turned by 90 degrees) with the body test
of tools/tl3_thin.py. YN, YS: where the north and the south edge line of the metal are expected (read
them on a plain stretch of the same metal with this tool: the medians it prints). For every column x
from X0 to X1 and each shot:
  line test: the brightness (R+G+B)/3 down the column (a mean of 3 columns, smoothed by 3 px along y)
    has a local minimum within --win px (default 3) of YN (of YS) that is lower by --d (default 6) or
    more than the highest sample within 8 px on its north side AND within 8 px on its south side;
  body test: the brightest 3x3 mean of the red channel between the two lines (YN+3 .. YS-3) reaches
    --thr (default 176).
It prints, per shot: the counts of columns with both lines (B), only the north one (N), only the south
one (S), neither (.); the median and spread of each line's y and of their spacing; the runs of 4 or more
columns on which the two lines are 26 px or more apart (where to look for a pad); the runs of --min
(default 8) columns or more without both lines; the runs without a bright body. Then, over the shots
together: the runs where NO shot has a bright body (the stretches of trap 27), each with the number of
its columns on which each shot has both lines, and the runs where no shot has both lines.
--str prints the per-column strings too (100 columns per line). --shifts "-6,-3,3,6" repeats the line
test with both expected positions moved (the control: what other lines at other y give on the same
columns).

What it is evidence of, and what not: as tools/eof_edgepair.py's docstring says. A pair of minima at
the metal's two y on the columns of a dark stretch, in line with the lines east and west of it, is the
metal's two edges; a column on which a vertical edge of something beneath lies is dark right down and
shows no minimum (runs of '.' up to about 12 columns at a box's or a poly column's sides are expected);
a box as tall as the metal is wide gives lines of its own (--layers acid1b is the control: the clean
shot has no metal); the lines' y does not exclude a pad, and nothing here says anything about a contact.
"""
import os, sys, argparse
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy',
     'acid': 'acid_aligned.npy'}


def find(prof, y0, Y, win, d):
    best = None
    for y in range(Y - win, Y + win + 1):
        i = y - y0
        if i < 1 or i >= len(prof) - 1:
            continue
        if prof[i] <= prof[i - 1] and prof[i] <= prof[i + 1]:
            n = prof[max(0, i - 8):i].max() - prof[i]
            s = prof[i + 1:i + 9].max() - prof[i]
            depth = min(n, s)
            if depth >= d and (best is None or depth > best[1]):
                best = (y, depth)
    return best


def runs(flags, x0, minlen):
    out = []; s = None
    for i, v in enumerate(list(flags) + [False]):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s >= minlen:
                out.append((x0 + s, x0 + i - 1))
            s = None
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('yn', type=int); ap.add_argument('ys', type=int)
    ap.add_argument('x0', type=int); ap.add_argument('x1', type=int)
    ap.add_argument('--win', type=int, default=3)
    ap.add_argument('--d', type=float, default=6)
    ap.add_argument('--thr', type=float, default=176)
    ap.add_argument('--min', type=int, default=8)
    ap.add_argument('--str', action='store_true')
    ap.add_argument('--shifts', default='')
    ap.add_argument('--layers', default='metal,metal1')
    a = ap.parse_args()
    shifts = [int(v) for v in a.shifts.split(',') if v.strip()]
    lo = min([0] + shifts); hi = max([0] + shifts)
    y0 = a.yn + lo - 14; y1 = a.ys + hi + 14
    n = a.x1 - a.x0 + 1
    print('edge lines expected at y %d and y %d, columns x %d-%d, window +-%d, depth >= %g, body threshold %g' %
          (a.yn, a.ys, a.x0, a.x1, a.win, a.d, a.thr))
    both = {}; body = {}
    for l in a.layers.split(','):
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        blk3 = np.array(A[y0:y1 + 1, a.x0 - 2:a.x1 + 3, :3]).astype(np.float32)
        blk = blk3.mean(axis=2)
        red = blk3[:, :, 0]

        wide = []

        def scan(yn, ys):
            s = ''; yn_l = []; ys_l = []; sp = []; wide[:] = []
            for x in range(a.x0, a.x1 + 1):
                c = blk[:, x - a.x0 + 1:x - a.x0 + 4].mean(axis=1)
                p = np.convolve(c, np.ones(3) / 3, mode='same')
                u = find(p, y0, yn, a.win, a.d); v = find(p, y0, ys, a.win, a.d)
                s += 'B' if (u and v) else 'N' if u else 'S' if v else '.'
                if u: yn_l.append(u[0])
                if v: ys_l.append(v[0])
                if u and v: sp.append(v[0] - u[0])
                wide.append(bool(u and v and v[0] - u[0] >= 26))
            return s, yn_l, ys_l, sp
        s, yn_l, ys_l, sp = scan(a.yn, a.ys)
        # body: brightest 3x3 mean of red between the lines
        bright = []
        for x in range(a.x0, a.x1 + 1):
            i = x - a.x0 + 2
            best = 0
            for y in range(a.yn + 3, a.ys - 2):
                j = y - y0
                best = max(best, red[j - 1:j + 2, i - 1:i + 2].mean())
            bright.append(best)
        bright = np.array(bright)
        both[l] = np.array([c == 'B' for c in s]); body[l] = bright >= a.thr
        print('%s: columns %d: B %d, N %d, S %d, neither %d' % (l, n, s.count('B'), s.count('N'), s.count('S'), s.count('.')))
        for nm, ys_ in (('north', yn_l), ('south', ys_l)):
            if ys_:
                print('  %s line: median y %.0f, 5th-95th percentile %.0f-%.0f (%d columns)' %
                      (nm, np.median(ys_), np.percentile(ys_, 5), np.percentile(ys_, 95), len(ys_)))
        if sp:
            print('  spacing where both are found: median %.0f, 5th-95th percentile %.0f-%.0f, columns with 26 or more: %d' %
                  (np.median(sp), np.percentile(sp, 5), np.percentile(sp, 95), sum(1 for v in sp if v >= 26)))
        print('  runs of %d+ columns without both lines: %s' % (a.min, ' '.join('%d-%d' % r for r in runs(~both[l], a.x0, a.min)) or 'none'))
        print('  runs of %d+ columns without a bright body: %s' % (a.min, ' '.join('%d-%d(%d)' % (r[0], r[1], r[1] - r[0] + 1) for r in runs(~body[l], a.x0, a.min)) or 'none'))
        print('  runs of 4+ columns with the lines 26 px or more apart (a pad\'s ring stands further out): %s' %
              (' '.join('%d-%d' % r for r in runs(wide, a.x0, 4)) or 'none'))
        if a.str:
            for i in range(0, n, 100):
                print('  %6d  %s' % (a.x0 + i, s[i:i + 100]))
        if shifts:
            out = []
            for sh in shifts:
                t = scan(a.yn + sh, a.ys + sh)[0]
                out.append('%+d: %d/%d' % (sh, t.count('B'), t.count('.')))
            print('  shifted pairs, columns with both / with neither:  ' + '   '.join(out))
    ls = a.layers.split(',')
    if len(ls) > 1:
        nobody = np.ones(n, bool); noboth = np.ones(n, bool)
        for l in ls:
            nobody &= ~body[l]; noboth &= ~both[l]
        print('no shot has a bright body (%d+ columns), with the columns on which each shot has both lines:' % a.min)
        for r in runs(nobody, a.x0, a.min):
            i0 = r[0] - a.x0; i1 = r[1] - a.x0 + 1
            print('  %d-%d (%d): %s' % (r[0], r[1], i1 - i0, ', '.join('%s %d' % (l, both[l][i0:i1].sum()) for l in ls)))
        print('no shot has both lines (%d+ columns): %s' % (a.min, ' '.join('%d-%d(%d)' % (r[0], r[1], r[1] - r[0] + 1) for r in runs(noboth, a.x0, a.min)) or 'none'))


if __name__ == '__main__':
    main()
