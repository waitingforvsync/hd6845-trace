#!/usr/bin/env python3
"""Vertical metals that repeat slice by slice (bus, c, T2 lines of the right datapath), compared as text.

usage: rdp2_r6.py dark  Y0 Y1 HALF X [X ...] [--thr N] [--min N] [--tol N]
       rdp2_r6.py flank Y0 Y1 OFF  X [X ...] [--min N] [--tol N]

For re-read item R6 (a line drawn once at full length through many rows may be two pieces, or
carry an arm in one row that the others lack: tracing guide, trap 11). Each X is the centre of
one line; the lines are copies of one another, one per slice, so what every line shows at the
same y is the layout under or beside the line, and what one line shows alone is a place to read.

dark:  per line, the stretches of y (MIN px or more, default 12) in which NEITHER metal shot
       reaches the threshold (default 176) anywhere across x X-HALF..X+HALF: the brightest 3x3
       mean of the red channel, as tools/tl3_thin.py takes it. A break in a metal is 20 px or
       more of bare ground; the bar of an edge beneath is 8-13 px, and a line over the two edges
       of a box or of a poly bar gives two bars with a bright stretch between.
flank: per line, the stretches (MIN px or more, default 4) in which BOTH metal shots have
       metal's yellow (3x3 mean: chip 2 red 180 and green 148 or more, chip 1 red 158 and green
       122 or more, as tools/mra_strap.py --flanks) on the column X-OFF, and the same for the
       column X+OFF: an arm leaving the line, or other metal beside it.

The stretches of all the lines are then put together: two stretches are the same when both their
ends agree within TOL px (default 5). One output line per stretch: its y (the median over the
lines that have it), its length, how many of the lines have it, and which lines do not (or, when
fewer than half have it, which do). An aid: it decides nothing; every odd stretch is read on a
view. `flank` finds only an arm as bright as
metal on that column: it missed the 18 px bridge at (13697, 7381-7399) that tools/eof_marm.py finds, so
"none" from it proves nothing; use tools/eof_marm.py for arms. A contact pad of these lines does not
widen the bright body: it shows in `dark` as two stretches of 25-35 px with about 10 px of bright
centre between, the same picture as a buried-contact box under the line (tracing guide, traps 22, 26).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = int(a[i + 1])
        del a[i:i + 2]
        return v
    return default


def runs(mask, y0, mn):
    out, start = [], None
    for i, m in enumerate(list(mask) + [False]):
        if m and start is None:
            start = i
        if not m and start is not None:
            if i - start >= mn:
                out.append((y0 + start, y0 + i - 1))
            start = None
    return out


def group(per, tol):
    """per: {x: [(a, b), ...]} -> [(a, b, [x, ...])] merged where both ends agree within tol."""
    groups = []
    for x in sorted(per):
        for a, b in per[x]:
            for g in groups:
                if abs(np.median(g[0]) - a) <= tol and abs(np.median(g[1]) - b) <= tol and x not in g[2]:
                    g[0].append(a); g[1].append(b); g[2].append(x)
                    break
            else:
                groups.append(([a], [b], [x]))
    out = [(int(np.median(g[0])), int(np.median(g[1])), g[2], max(q - p + 1 for p, q in zip(g[0], g[1]))) for g in groups]
    return sorted(out)


def show(title, per, xs, tol):
    print(title)
    for a, b, have, longest in group(per, tol):
        n = len(have)
        if n == len(xs):
            who = 'all'
        elif n * 2 >= len(xs):
            who = 'not at x ' + ' '.join(str(x) for x in xs if x not in have)
        else:
            who = 'ONLY at x ' + ' '.join(str(x) for x in have)
        print('  y %5d-%5d  %3d px (longest %3d)  %d of %d: %s' % (a, b, b - a + 1, longest, n, len(xs), who))


def main():
    a = sys.argv[1:]
    thr = take(a, '--thr', 176)
    tol = take(a, '--tol', 5)
    if len(a) < 5 or a[0] not in ('dark', 'flank'):
        sys.exit(__doc__)
    mode = a[0]
    mn = take(a, '--min', 12 if mode == 'dark' else 4)
    y0, y1, k = int(a[1]), int(a[2]), int(a[3])
    xs = [int(v) for v in a[4:]]
    shots = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]

    if mode == 'dark':
        per = {}
        for x in xs:
            dark = []
            for s in shots:
                blk = np.asarray(s[y0 - 1:y1 + 2, x - k - 1:x + k + 2, 0], dtype=float)
                # 3x3 means, then the brightest across the width
                v = (blk[:-2] + blk[1:-1] + blk[2:]) / 3
                h = (v[:, :-2] + v[:, 1:-1] + v[:, 2:]) / 3
                dark.append(h.max(axis=1) < thr)
            per[x] = runs(dark[0] & dark[1], y0, mn)
        show('dark in both metal shots across x X-%d..X+%d, y %d-%d, threshold %d, %d px or more:'
             % (k, k, y0, y1, thr, mn), per, xs, tol)
        return

    lim = ((180, 148), (158, 122))
    for side, sign in (('west', -1), ('east', 1)):
        per = {}
        for x in xs:
            c = x + sign * k
            ok = []
            for s, (lr, lg) in zip(shots, lim):
                blk = np.asarray(s[y0 - 1:y1 + 2, c - 1:c + 2, :2], dtype=float).mean(axis=1)
                v = (blk[:-2] + blk[1:-1] + blk[2:]) / 3
                ok.append((v[:, 0] >= lr) & (v[:, 1] >= lg))
            per[x] = runs(ok[0] & ok[1], y0, mn)
        show("metal's yellow in both metal shots on the %s flank column X%+d, y %d-%d, %d px or more:"
             % (side, sign * k, y0, y1, mn), per, xs, tol)


if __name__ == '__main__':
    main()
