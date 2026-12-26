#!/usr/bin/env python3
"""Trap 16 at a pad, all four sides in one call: what reaches the pad's ring in both metal shots (R11).

usage: .venv/bin/python tools/bc2_r11.py X,Y [X,Y ...] [--len N] [--off DX,DY] [--clean]

For each pad centre X,Y the two metal shots are read along four arms (from N, S, W and E, N px long,
default 60, each ending on the centre) with tools/larr_r11.py's classes (M metal, d dark, o open poly,
g ground or dim metal; mean of 3 px across the arm). For each arm and chip it prints the class string
(outside first, the centre last), and then what lies between the centre's bright spot and the first
metal outside it:

    none            no metal on the arm: nothing arrives from that side
    W px: runs      the stretch without metal is W px long; its runs from the centre outward, each g or o
                    run of 3 px or more with its mean red/green/blue

How to read it (trap 16 (b)): the pad's own line shows the ring only, one dark run of 6-19 px with at
most a short dim shoulder; a metal that passes the pad or ends short of it shows the ring, then ground
(chip 2 about 150-170 / 135-150 / 95-110) or open poly (orange, blue under 62) for 4 px or more, then
the metal's own edge line: 24 px and more in all. --off moves an arm sideways (for a line that arrives
off the centre: `--off -8,0` reads the N and S arms 8 px west of the centre, `--off 0,5` the W and E
arms 5 px south).

With --clean a third line per arm reads chip 1's clean shot (cache/acid1b.npy) the same way, in classes
of its own: P protected (pink, tan, cream or salmon: red 165 or more and 12 over green, or red 100 or
more and 35 over green), G green (green within 4 of red or over it: open ground, or a contact's hole),
d dark (red under 100), k anything else (khaki). A metal that runs onto the pad leaves P from its body
to the ring; between a pad and a metal that is not on it the protected colour breaks (G, d or k for
4 px or more, where the two margins of about 10 px leave room: R101's test).

Limits: a `g` run inside the ring can be dim metal or a half-dark sliver: read its colour. A blot on
one chip reads d or g on metal: the other chip decides. A poly row or an edge under the arriving line
adds a dark bar of 8-13 px beside the ring (two bars, with M between them, are not a gap).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from larr_r11 import cls, runs  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ccls(v):
    r, g, b = v
    if g >= r - 4 and g >= 80:
        return 'G'
    if r < 100:
        return 'd'
    if (r >= 165 and r - g >= 12) or r - g >= 35:
        return 'P'
    return 'k'


def arm(A, x0, y0, x1, y1):
    n = int(round(max(abs(x1 - x0), abs(y1 - y0), 1)))
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    px, py = -uy, ux
    vals = []
    for i in range(n + 1):
        acc = np.zeros(3)
        for t in (-1, 0, 1):
            acc += A[int(round(y0 + uy * i + py * t)), int(round(x0 + ux * i + px * t)), :3]
        vals.append(acc / 3)
    return vals


def describe(vals):
    s = ''.join(cls(v) for v in vals)
    # from the centre outward: skip the centre's own M run, then the stretch up to the next M
    r = s[::-1]
    rv = vals[::-1]
    i = 0
    while i < min(len(r), 10) and r[i] != 'M':   # the bright spot can lie a few px off the centre given
        i += 1
    if i < min(len(r), 10):
        lead = i
        while i < len(r) and r[i] == 'M':
            i += 1
    else:                                        # no bright spot within 10 px (a blot, or a wrong centre)
        lead, i = -1, 0
    j = i
    while j < len(r) and r[j] != 'M':
        j += 1
    parts = []
    k = i
    while k < j:
        m = k
        while m < j and r[m] == r[k]:
            m += 1
        t = '%s%d' % (r[k], m - k)
        if r[k] in 'go' and m - k >= 3:
            c = np.mean(rv[k:m], axis=0)
            t += '(%d/%d/%d)' % (c[0], c[1], c[2])
        parts.append(t)
        k = m
    pre = 'NO BRIGHT CENTRE; ' if lead < 0 else ('bright spot %d px off; ' % lead) if lead else ''
    if j >= len(r):
        return s, pre + 'none (%s)' % ' '.join(parts)
    m = j
    while m < len(r) and r[m] == 'M':
        m += 1
    return s, pre + '%d px: %s, then M%d' % (j - i, ' '.join(parts), m - j)


def main():
    a = sys.argv[1:]
    n, off, clean = 60, (0, 0), False
    pts = []
    i = 0
    while i < len(a):
        if a[i] == '--clean':
            clean = True; i += 1
        elif a[i] == '--len':
            n = int(a[i + 1]); i += 2
        elif a[i] == '--off':
            off = tuple(int(t) for t in a[i + 1].split(',')); i += 2
        elif a[i].startswith('--off='):
            off = tuple(int(t) for t in a[i][6:].split(',')); i += 1
        else:
            pts.append(tuple(int(t) for t in a[i].split(','))); i += 1
    if not pts:
        sys.exit(__doc__)
    shots = {m: np.load(os.path.join(ROOT, 'cache', m + '.npy'), mmap_mode='r') for m in ('metal', 'metal1')}
    C = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r') if clean else None
    for x, y in pts:
        print('pad %d,%d%s' % (x, y, '  (arms moved by %d,%d)' % off if off != (0, 0) else ''))
        for d, (sx, sy) in (('N', (x + off[0], y - n)), ('S', (x + off[0], y + n)),
                            ('W', (x - n, y + off[1])), ('E', (x + n, y + off[1]))):
            ex, ey = (x + off[0], y) if d in 'NS' else (x, y + off[1])
            for name, A in shots.items():
                s, t = describe(arm(A, sx, sy, ex, ey))
                print('  %s %-6s %s  %s' % (d, name, s, t))
            if clean:
                c = ''.join(ccls(v) for v in arm(C, sx, sy, ex, ey))
                print('  %s %-6s %s  %s' % (d, 'acid1b', c, runs(c[::-1])))


if __name__ == '__main__':
    main()
