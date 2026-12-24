#!/usr/bin/env python3
"""Trap 16, test (b), along a line you choose: both metal shots from one point to another (R11).

usage: .venv/bin/python tools/larr_r11.py X0,Y0 X1,Y1 [X0,Y0 X1,Y1 ...] [--raw]

For each pair of points the two metal shots are read at 1 px steps along the straight line between them
(each sample the mean of 3 px across the line; on a diagonal
the step is 1 px along the longer axis, so a run's length is in px of that axis) and printed as a string of classes, those of
tools/rdp3_r11.py:

    M  metal        red > 177 and green > 128 (the follower's test)
    d  dark         red < 120: a pad's ring, a metal's edge line, an edge underneath
    o  open poly    not dark, green < 0.8 red and blue < 62 (orange)
    g  ground       anything else: plain ground, or dim metal (read it with --raw or tools/px.py)

then the runs, and the longest stretch without `M` between the first and the last `M`. Put the first
point on the bright body of the line that arrives and the second on the pad's bright centre: a line that
is the pad's own shows the ring (one dark run, 6-17 px, with at most a dim shoulder); a metal that only
passes the pad shows its own edge line, ground or open poly, and the ring (found: 24 px and more).
--raw adds the red, green and blue of every sample, which is what tells ground (chip 2 about 150-165 /
135-150 / 95-110 here) from dim metal and from the dark of an edge underneath.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cls(rgb):
    r, g, b = rgb
    if r > 177 and g > 128:
        return 'M'
    if r < 120:
        return 'd'
    if g < 0.8 * r and b < 62:
        return 'o'
    return 'g'


def runs(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append('%s%d' % (s[i], j - i))
        i = j
    return ' '.join(out)


def main():
    args = [t for t in sys.argv[1:] if t != '--raw']
    raw = '--raw' in sys.argv
    if not args or len(args) % 2:
        sys.exit(__doc__)
    shots = {n: np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1')}
    for k in range(0, len(args), 2):
        x0, y0 = map(float, args[k].split(','))
        x1, y1 = map(float, args[k + 1].split(','))
        n = int(round(max(abs(x1 - x0), abs(y1 - y0), 1)))
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        ln = (ux * ux + uy * uy) ** 0.5
        px, py = -uy / ln, ux / ln
        print('%s -> %s  (%d samples)' % (args[k], args[k + 1], n + 1))
        for name, A in shots.items():
            s, vals = '', []
            for i in range(n + 1):
                acc = np.zeros(3)
                for t in (-1, 0, 1):
                    x = int(round(x0 + ux * i + px * t))
                    y = int(round(y0 + uy * i + py * t))
                    acc += A[y, x, :3]
                v = acc / 3
                vals.append(v)
                s += cls(v)
            ms = [i for i, ch in enumerate(s) if ch == 'M']
            longest = 0
            if ms:
                cur = 0
                for ch in s[ms[0]:ms[-1] + 1]:
                    cur = 0 if ch == 'M' else cur + 1
                    longest = max(longest, cur)
            print('  %-6s %s' % (name, s))
            print('         %s   longest without metal between metal: %d' % (runs(s), longest))
            if raw:
                for i, v in enumerate(vals):
                    print('         %3d  %3d %3d %3d  %s' % (i, v[0], v[1], v[2], s[i]))


if __name__ == '__main__':
    main()
