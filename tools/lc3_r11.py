#!/usr/bin/env python3
"""A wide rail drawn as several overlapping metal items: is it one metal at the row where two meet? (R11)

usage: .venv/bin/python tools/lc3_r11.py row Y X0 X1 [Y X0 X1 ...]
       .venv/bin/python tools/lc3_r11.py col X Y0 Y1 [X Y0 Y1 ...]

row: the two metal shots along the row Y from X0 to X1 at 1 px (mean of 3 rows), printed as a string of
the classes of tools/larr_r11.py (M metal: red > 177 and green > 128; d dark: red < 120; o open poly:
orange; g anything else, ground or dim metal), with the runs and their mean red/green/blue below, and the
clean shot along the same row in the classes of tools/bc2_r11.py (P protected, G green, d dark, k khaki).
col: the same down the column X.

How to read it. Two metals side by side are parted by each one's edge line and bare ground: `d g d` (or
`d o d`), 20 px and more, and the clean shot leaves its protected colour between them when the gap is over
about 20 px. A rail and its own widening have no line where the trace's two rectangles meet: the string is
`M`, or `g` and `d` runs that lie where something is drawn underneath (a poly row's edge, a diffusion's
outline, a contact's ring), and the outer edge line stands at the widening's edge, not at the rail's.
Limits: under a rail the body is dim wherever a gate or a box lies beneath it, so a `g` or `d` run by
itself says nothing: compare its place with the drawn poly and diffusion, and with the other chip.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from larr_r11 import cls, runs  # noqa: E402
from bc2_r11 import ccls  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    for n in (name + '_aligned.npy', name + '.npy'):
        p = os.path.join(ROOT, 'cache', n)
        if os.path.exists(p):
            return np.load(p, mmap_mode='r')
    raise SystemExit('no cache/%s' % name)


def line(A, kind, c, a, b):
    out = []
    for t in range(a, b + 1):
        if kind == 'row':
            v = A[c - 1:c + 2, t, :3]
        else:
            v = A[t, c - 1:c + 2, :3]
        out.append(np.asarray(v, dtype=float).mean(axis=0))
    return out


def show(tag, vals, f, a):
    s = ''.join(f(v) for v in vals)
    print('  %-7s %s' % (tag, s))
    i = 0
    parts = []
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        m = np.mean(vals[i:j], axis=0)
        if j - i >= 3:
            parts.append('%s %d-%d (%d/%d/%d)' % (s[i], a + i, a + j - 1, m[0], m[1], m[2]))
        i = j
    print('          ' + '; '.join(parts))


def main():
    args = sys.argv[1:]
    if len(args) < 4 or args[0] not in ('row', 'col') or (len(args) - 1) % 3:
        raise SystemExit(__doc__)
    kind = args[0]
    M2, M1, CL = load('metal'), load('metal1'), load('acid1b')
    for k in range(1, len(args), 3):
        c, a, b = int(args[k]), int(args[k + 1]), int(args[k + 2])
        print('%s %d, %d..%d' % (kind, c, a, b))
        show('metal', line(M2, kind, c, a, b), cls, a)
        show('metal1', line(M1, kind, c, a, b), cls, a)
        show('acid1b', line(CL, kind, c, a, b), ccls, a)


if __name__ == '__main__':
    main()
