#!/usr/bin/env python3
"""A thin horizontal metal that reaches a pad across an edge underneath: is the dark bar a break? (R11)

usage: .venv/bin/python tools/tr1_r11.py bar  Y XPAD[,XPAD...] [--w0 A,B] [--w1 A,B] [--half N]
       .venv/bin/python tools/tr1_r11.py rail X0 X1 STEP Y0 Y1

bar: the thin metal's centre row is Y, the pad's hole is at x XPAD, and the metal arrives from the west.
Two windows of the row, given as distances west of XPAD, are searched in each metal shot for their darkest
column (mean red of 5 rows about Y): --w0 the control, a dark bar the metal certainly crosses (bright body
on both sides; default 56,44), and --w1 the bar in question, between the body's end and the pad's ring
(default 26,14). For each bar it prints, per shot,

    x        the bar's darkest column, and its width (columns in the window with red under 130)
    N line   the darkest red on the bar's column in the rows Y-half-6 .. Y-half+3  (the metal's north edge line)
    body     the brightest red, with green and blue, in the rows Y-3 .. Y+3
    S line   the darkest red in the rows Y+half-3 .. Y+half+6
    outside  the mean red on the bar's column 9-12 px beyond each edge line (no metal there)
    beyond   the brightest sample (R/G/B, mean of 3 rows about its best row within Y-3..Y+3) between the bar
             and the ring: the 8 columns east of the bar

How to read it. An edge underneath darkens whatever lies over it, metal or not, so the bar's darkness says
nothing. What shows the metal on the bar's own column is its profile across the track: two edge lines
darker than the bar is beyond them, and a body between them brighter than the bar is beyond them. A bar
in bare ground or open poly has one level from end to end. The control gives the figures for a certain
crossing; `beyond` says what lies between the bar and the ring (metal: red 150 or more with green over
0.75 red in chip 2; open poly: green under 0.7 red).

rail: for columns X0..X1 every STEP px, the rows of Y0..Y1 that pass the metal test (red > 177 and green >
128) in each metal shot: first row, last row, count, and the longest run without metal between them. A
rail that is one metal has the same edges column by column and no run longer than a contact's ring.

Limits: `bar` assumes a horizontal metal 12-16 px wide (--half is half its width, default 8) arriving from
the west; a blot on one chip's metal reads as a body that is not bright there (the other chip decides).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = {}


def shot(n):
    if n not in SH:
        SH[n] = np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r')
    return SH[n]


def take(args, flag, default):
    if flag in args:
        i = args.index(flag)
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return default


def bar(args):
    w0 = [int(t) for t in take(args, '--w0', '56,44').split(',')]
    w1 = [int(t) for t in take(args, '--w1', '26,14').split(',')]
    half = int(take(args, '--half', '8'))
    y = int(args[0])
    pads = [int(t) for t in args[1].split(',')]
    for xp in pads:
        print('pad x %d, row y %d' % (xp, y))
        for name, (a, b) in (('control', w0), ('bar', w1)):
            for n in ('metal', 'metal1'):
                A = shot(n)
                xs = list(range(xp - a, xp - b + 1))
                red = [float(A[y - 2:y + 3, x, 0].mean()) for x in xs]
                k = int(np.argmin(red))
                xb = xs[k]
                wid = sum(1 for v in red if v < 130)
                col = A[y - half - 14:y + half + 15, xb, :3].astype(float)
                yy = list(range(y - half - 14, y + half + 15))

                def rows(lo, hi):
                    return [i for i, t in enumerate(yy) if lo <= t <= hi]
                nl = min(col[i, 0] for i in rows(y - half - 6, y - half + 3))
                sl = min(col[i, 0] for i in rows(y + half - 3, y + half + 6))
                ib = max(rows(y - 3, y + 3), key=lambda i: col[i, 0])
                out_n = np.mean([col[i, 0] for i in rows(y - half - 14, y - half - 10)])
                out_s = np.mean([col[i, 0] for i in rows(y + half + 10, y + half + 14)])
                line = '  %-7s %-6s x %d (%2d px)  N line %3.0f  body %3.0f/%3.0f/%3.0f  S line %3.0f  outside %3.0f, %3.0f' % (
                    name, n, xb, wid, nl, col[ib, 0], col[ib, 1], col[ib, 2], sl, out_n, out_s)
                if name == 'bar':
                    best = None
                    for x in range(xb + 2, xb + 10):
                        for t in range(y - 3, y + 4):
                            v = A[t - 1:t + 2, x, :3].astype(float).mean(axis=0)
                            if best is None or v[0] > best[0][0]:
                                best = (v, x, t)
                    v, x, t = best
                    line += '  beyond %3.0f/%3.0f/%3.0f at %d,%d' % (v[0], v[1], v[2], x, t)
                print(line)


def rail(args):
    x0, x1, step, y0, y1 = [int(t) for t in args[:5]]
    print('     x   chip 2: first last  n  gap | chip 1: first last  n  gap')
    for x in range(x0, x1 + 1, step):
        out = []
        for n in ('metal', 'metal1'):
            A = shot(n)
            col = A[y0:y1 + 1, x - 1:x + 2, :3].astype(float).mean(axis=1)
            ok = [(c[0] > 177 and c[1] > 128) for c in col]
            idx = [i for i, t in enumerate(ok) if t]
            if not idx:
                out.append('    -    -   0    -')
                continue
            gap = run = 0
            for i in range(idx[0], idx[-1] + 1):
                run = 0 if ok[i] else run + 1
                gap = max(gap, run)
            out.append('%5d %4d %3d %4d' % (y0 + idx[0], y0 + idx[-1], len(idx), gap))
        print('%6d   %s |  %s' % (x, out[0], out[1]))


def main():
    args = sys.argv[1:]
    if len(args) < 3 or args[0] not in ('bar', 'rail'):
        sys.exit(__doc__)
    if args[0] == 'bar':
        bar(args[1:])
    else:
        rail(args[1:])


if __name__ == '__main__':
    main()
