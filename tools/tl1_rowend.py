#!/usr/bin/env python3
"""Both ends of a drawn poly row at every copy, read in the two metal shots (a cell's row, copy by copy).

usage: .venv/bin/python tools/tl1_rowend.py FILE:LINE [--out N] [--in N] [--step S]

Every trace file is loaded (TRACE is ignored). FILE:LINE names a `P` rectangle, e.g. trace/tl1.txt:189; each
item that comes from that line (the line itself, and every copy an `@inst` of any file places) is a row
whose long axis is taken from its bounds. For each, along the row's centre line from --in px (default 18)
inside each end to --out px (default 14) beyond it, every --step px (default 3), a 3 x 3 mean of chip 2's
and chip 1's metal shot as R/G/B, with a letter: `p` open poly (orange: blue under 66 and red over green by
25 or more), `g` bare ground (blue 68 or more), `m` metal (red 176 or more and green 128 or more: the row is
hidden there), `#` dark (red under 100), `.` none of these. The offset printed is from the drawn end, positive
beyond it. The letters are an aid; the numbers are the reading, against a row of the same cell whose end is
certain. A row under a metal reads `m` or `#` and is not decided here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import numpy as np
import tracelib

ROOT = tracelib.ROOT


def ld(n):
    for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
        f = os.path.join(ROOT, f)
        if os.path.exists(f):
            return np.load(f, mmap_mode='r')


A = {n: ld(n) for n in ('metal', 'metal1')}


def px(n, x, y):
    w = np.asarray(A[n][y - 1:y + 2, x - 1:x + 2, :3], float).reshape(-1, 3).mean(0)
    r, g, b = w
    if r < 100:
        c = '#'
    elif r >= 176 and g >= 128:
        c = 'm'
    elif b < 66 and r - g >= 25:
        c = 'p'
    elif b >= 68:
        c = 'g'
    else:
        c = '.'
    return '%3.0f/%3.0f/%3.0f %s' % (r, g, b, c)


def opt(a, name, d):
    if name in a:
        i = a.index(name)
        v = int(a[i + 1])
        del a[i:i + 2]
        return v
    return d


def main():
    a = sys.argv[1:]
    out, inn, step = opt(a, '--out', 14), opt(a, '--in', 18), opt(a, '--step', 3)
    if len(a) != 1:
        sys.exit(__doc__)
    want = a[0]
    t = tracelib.Trace()
    n = 0
    for it in t.by_layer('P'):
        parts = [os.path.relpath(s.split(' (')[0], ROOT) if os.path.isabs(s.split(' (')[0]) else s.split(' (')[0]
                 for s in it.src.split(' <- ')]
        if parts[-1] != want:
            continue
        n += 1
        x0, y0, x1, y1 = [int(round(v)) for v in it.geom.bounds]
        horiz = (x1 - x0) >= (y1 - y0)
        c = (y0 + y1) // 2 if horiz else (x0 + x1) // 2
        lo, hi = (x0, x1) if horiz else (y0, y1)
        print('%s  %d,%d:%d,%d  %s, centre line %d' % (it.src.replace(ROOT + '/', ''), x0, y0, x1, y1,
                                                      'row' if horiz else 'column', c))
        for name, end, sgn in (('low end', lo, -1), ('high end', hi, 1)):
            print('  %s at %d' % (name, end))
            for d in range(-inn, out + 1, step):
                p = end + sgn * d
                x, y = (p, c) if horiz else (c, p)
                print('    %+3d  %5d,%5d  m2 %s   m1 %s' % (d, x, y, px('metal', x, y), px('metal1', x, y)))
    print('%d items from %s' % (n, want))


if __name__ == '__main__':
    main()
