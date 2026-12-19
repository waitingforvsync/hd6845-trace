#!/usr/bin/env python3
"""Line H's east part (H3) of the left array, copy by copy, as text: its layer and whether it runs straight.

usage: larr_h3.py row  [X0 X1 STEP] [--layer acid1b|metal|metal1|acid] [--y Y]
       larr_h3.py edges [X0 X1 STEP] [--layer acid1b]
       larr_h3.py open X0 X1 [--y Y]

Line H is drawn fourteen times: eleven copies of the cell larr_top_n (the boundary above rows s1-s6, s8,
s9, s11-s13) and, in place, in gap 1, in gap 2 and below row s13. H3 is its poly row from the box under
rail E (x 3345) east to eof's row at x 4100 and the column x 4152-4164: master y 11508-11530. All
coordinates printed are the MASTER's (the boundary above row s1); a copy's own are the master's plus its
offset, printed by `row` in its first lines.

row:   one line per copy, one class letter per sample along the row's centre line (default y 11519, x 3340
       to 4170, step 4; a 3x3 mean), with tools/larr_rows.py's classes: clean shot P poly under metal,
       G poly over a channel, D diffusion under metal, f / k field under metal, g green, # dark, . other
       (open ground and open poly are '.' or '#' there); metal shots M metal, o orange (open poly),
       n plain (open diffusion or ground), # dark. Above the lines a ruler and the vertical metals.
edges: for each copy and each stretch between and under the vertical metals, the row's two edge lines:
       the darkest local minimum (mean of R, G, B; 3 px across) in y 11503-11514 and in y 11526-11542 down every
       STEP-th column (default 6), printed as the median y of each and its lowest and highest over the
       stretch, and how many columns have both lines under 75 % of the row centre's brightness. A row that
       stepped a track under a metal would lose its lines there or move them. (The north window began at y 11496
       until review round 14: west of x 3820 it then caught the south edge of the diffusion of the row above,
       y 11494-11500, which is darker than the row's own north line at y 11508-11512.)
open:  the colours on the centre line over an open stretch X0..X1, copy by copy: medians of chip 2's metal
       shot, chip 1's metal shot, the clean shot and chip 2's stripped shot (trap 39: poly orange with blue
       under 75 in chip 2 and green under 95 in chip 1; diffusion plain, blue 85-95, green 114-125).

An aid for reading fourteen copies alike (re-read items R50 and R74); a class letter is not a reading, and
the box under rail E and the join to eof's column are read elsewhere (tools/larr_hjoin.py; AMB-054).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from larr_rows import cls, F, ROOT, take  # noqa: E402

COPIES = [('s1', 0, 0), ('s2', 0, 477), ('s3', 0, 954), ('s4', 0, 1431), ('s5', 0, 1909), ('s6', 0, 2386),
          ('gap1', 0, 2862), ('s8', 1, 3557), ('s9', 1, 4034), ('gap2', 1, 4512), ('s11', 1, 5161),
          ('s12', 1, 5639), ('s13', 1, 6116), ('foot', 1, 6594)]
# the vertical metals over H3, master x (from trace/larr.txt and trace/eof.txt)
METALS = [('E', 3300, 3356), ('Vm1', 3428, 3448), ('C', 3478, 3528), ('Vm2', 3552, 3575), ('Vm3', 3599, 3621),
          ('D', 3648, 3697), ('Vm4', 3727, 3750), ('Vm5', 3771, 3795), ('VCC', 3823, 3873), ('Vm6', 3903, 3922),
          ('ypd', 3949, 3966), ('F', 3999, 4045), ('strap', 4101, 4134)]


def load(layer):
    return np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')


def stretches(x0, x1):
    out = []
    x = x0
    for name, a, b in METALS:
        if b < x0 or a > x1:
            continue
        if a - 1 > x:
            out.append(('open', x, a - 1))
        out.append((name, max(a, x0), min(b, x1)))
        x = b + 1
    if x < x1:
        out.append(('open', x, x1))
    return out


def darkest(col, i0, i1):
    """Index of the darkest local minimum of col in [i0, i1): a sample no brighter than both neighbours, so
    that the tail of a darker line just outside the window is not taken for the row's own line."""
    c = [i for i in range(i0, i1) if col[i] <= col[i - 1] and col[i] <= col[i + 1]]
    if not c:
        return i0 + int(col[i0:i1].argmin())
    return min(c, key=lambda i: col[i])


def main():
    a = sys.argv[1:]
    layer = take(a, '--layer', 'acid1b')
    yc = int(take(a, '--y', 11519))
    if not a or a[0] not in ('row', 'edges', 'open'):
        sys.exit(__doc__)
    mode = a[0]
    nums = [int(v) for v in a[1:]]
    if mode == 'row':
        x0, x1, st = (nums + [3340, 4170, 4])[:3] if len(nums) == 3 else (3340, 4170, 4)
        A = load(layer)
        xs = list(range(x0, x1 + 1, st))
        ruler = [' '] * len(xs)
        for k, x in enumerate(xs):
            if x % 100 < st:
                for j, ch in enumerate(str(x // 100 * 100)):
                    if k + j < len(xs):
                        ruler[k + j] = ch
        mrow = [' '] * len(xs)
        for name, p, q in METALS:
            for k, x in enumerate(xs):
                if p <= x <= q:
                    mrow[k] = '='
        print('%s, y %d, x %d to %d step %d' % (layer, yc, x0, x1, st))
        print('copies: ' + ' '.join('%s %+d,%+d' % c for c in COPIES))
        print('x      ' + ''.join(ruler))
        print('metal  ' + ''.join(mrow))
        for tag, dx, dy in COPIES:
            s = ''
            for x in xs:
                c = np.asarray(A[yc + dy - 1:yc + dy + 2, x + dx - 1:x + dx + 2, :3], dtype=float).reshape(-1, 3).mean(0)
                s += cls(layer, c)
            print('%-6s %s' % (tag, s))
        return
    if mode == 'open':
        x0, x1 = nums[:2]
        L = {k: load(k) for k in ('metal', 'metal1', 'acid1b', 'acid')}
        print('centre line y %d, x %d-%d: medians R/G/B   chip 2 metal | chip 1 metal | clean | chip 2 stripped' % (yc, x0, x1))
        for tag, dx, dy in COPIES:
            parts = []
            for k in ('metal', 'metal1', 'acid1b', 'acid'):
                p = np.asarray(L[k][yc + dy - 2:yc + dy + 3, x0 + dx:x1 + dx + 1, :3], dtype=float).reshape(-1, 3)
                parts.append('%3d/%3d/%3d' % tuple(np.median(p, axis=0)))
            print('%-6s %s' % (tag, ' | '.join(parts)))
        return
    x0, x1, st = (nums + [3360, 4150, 6])[:3] if len(nums) == 3 else (3360, 4150, 6)
    A = load(layer)
    print('%s: north line (darkest in y 11503-11514) / south line (y 11526-11542): median y [lowest-highest], '
          'columns with both lines / columns' % layer)
    segs = stretches(x0, x1)
    print('%-6s ' % '' + ' '.join('%-22s' % ('%s %d-%d' % s) for s in segs))
    for tag, dx, dy in COPIES:
        cells = []
        for name, p, q in segs:
            ns, ss, ok, n = [], [], 0, 0
            for x in range(p + 1, q, st):
                col = np.asarray(A[11490 + dy:11548 + dy, x + dx - 1:x + dx + 2, :3], dtype=float).mean(axis=(1, 2))
                ctr = np.median(col[11514 - 11490:11525 - 11490])
                nn = col[13:25]
                sn = col[36:53]
                yn = 11490 + darkest(col, 13, 25)
                ys = 11490 + darkest(col, 36, 53)
                ns.append(yn)
                ss.append(ys)
                n += 1
                if nn.min() < 0.75 * ctr and sn.min() < 0.75 * ctr:
                    ok += 1
            if not ns:
                cells.append('%-22s' % '-')
                continue
            cells.append('%-22s' % ('%d[%d-%d]/%d[%d-%d] %d/%d' % (
                np.median(ns) - 11400, min(ns) - 11400, max(ns) - 11400, np.median(ss) - 11400, min(ss) - 11400,
                max(ss) - 11400, ok, n)))
        print('%-6s ' % tag + ' '.join(cells))
    print('(y printed minus 11400)')


if __name__ == '__main__':
    main()
