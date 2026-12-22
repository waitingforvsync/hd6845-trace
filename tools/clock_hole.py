#!/usr/bin/env python3
"""The hole test for a metal contact, in the three stripped shots and the two metal shots (tracing guide, trap 26;
Re-read item R62).

usage: clock_hole.py X,Y [X,Y ...] [--half N] [--maps]

For each point (a drawn contact's centre) and each of `acid` (chip 2, stripped), `acid1` (chip 1, fringed) and
`acid1b` (chip 1, clean): the 5 x 5 patch within N px (default 12) of the point where green minus red is
largest (in `acid`, where a hole is bright and near neutral and not green: the patch with the most green), with its place, its mean colour and green minus red, and beside it the median colour and green minus
red of the ring of samples 14-20 px from that patch (what the hole lies in: poly, or the contact's box).
A hole reads green over red, or near neutral, inside ground that is red over green. For each of `metal`,
`metal1`: the brightest 5 x 5 patch (red) within N px, and the darkest red on the ring 10-18 px from it (a
contact shows a bright centre in a dark ring).

--maps also prints, per stripped shot, green minus red over the window as one character per 2 px
('#' -40 or less, '=' -40..-15, '-' -15..-5, '.' -5..5, 'g' 5..20, 'G' over 20).

The numbers say nothing by themselves: read a certain contact of the same metal nearby with the same command
(for the clock gate row: 12170,18756 and 12235,18711, the controls of `eof` run 73).
Aligned arrays only (cache/*_aligned.npy where there is one).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    p = os.path.join(ROOT, 'cache', name + '_aligned.npy')
    if not os.path.exists(p):
        p = os.path.join(ROOT, 'cache', name + '.npy')
    return np.load(p, mmap_mode='r')


def patch(a, x, y, r=2):
    return a[y - r:y + r + 1, x - r:x + r + 1].reshape(-1, 3).astype(float).mean(0)


def ring(a, x, y, r0, r1):
    out = []
    for dy in range(-r1, r1 + 1, 2):
        for dx in range(-r1, r1 + 1, 2):
            d = max(abs(dx), abs(dy))
            if r0 <= d <= r1:
                out.append(a[y + dy, x + dx].astype(float))
    return np.array(out)


def main():
    args = sys.argv[1:]
    half = 12
    maps = '--maps' in args
    if '--half' in args:
        half = int(args[args.index('--half') + 1])
    pts = [t for t in args if ',' in t]
    if not pts:
        sys.exit(__doc__)
    strip = [(n, load(n)) for n in ('acid', 'acid1', 'acid1b')]
    met = [(n, load(n)) for n in ('metal', 'metal1')]
    for t in pts:
        x0, y0 = map(int, t.split(','))
        print('== %d,%d  (window +-%d)' % (x0, y0, half))
        for n, a in strip:
            best = None
            for y in range(y0 - half, y0 + half + 1):
                for x in range(x0 - half, x0 + half + 1):
                    c = patch(a, x, y)
                    # chip 2's stripped shot shows a hole bright and near neutral, not green: take the patch
                    # with the most green there, and the greenest against red in chip 1's two shots
                    v = c[1] if n == 'acid' else c[1] - c[0]
                    if best is None or v > best[0]:
                        best = (v, x, y, c)
            v, bx, by, c = best
            v = c[1] - c[0]
            rg = ring(a, bx, by, 14, 20)
            med = np.median(rg, axis=0)
            print('  %-7s hole patch at %d,%d  %3.0f/%3.0f/%3.0f  G-R %+4.0f   ring 14-20 px: median %3.0f/%3.0f/%3.0f  G-R %+4.0f'
                  % (n, bx, by, c[0], c[1], c[2], v, med[0], med[1], med[2], med[1] - med[0]))
            if maps:
                for y in range(y0 - half - 8, y0 + half + 9, 2):
                    row = ''
                    for x in range(x0 - half - 8, x0 + half + 9, 2):
                        p = a[y, x].astype(float)
                        d = p[1] - p[0]
                        row += '#' if d <= -40 else '=' if d <= -15 else '-' if d <= -5 else '.' if d < 5 else 'g' if d < 20 else 'G'
                    print('      %5d %s' % (y, row))
        for n, a in met:
            best = None
            for y in range(y0 - half, y0 + half + 1):
                for x in range(x0 - half, x0 + half + 1):
                    c = patch(a, x, y)
                    if best is None or c[0] > best[0]:
                        best = (c[0], x, y, c)
            v, bx, by, c = best
            rg = ring(a, bx, by, 10, 18)
            print('  %-7s bright patch at %d,%d  %3.0f/%3.0f/%3.0f   ring 10-18 px: darkest red %3.0f, median red %3.0f'
                  % (n, bx, by, c[0], c[1], c[2], rg[:, 0].min(), np.median(rg[:, 0])))


if __name__ == '__main__':
    main()
