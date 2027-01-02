#!/usr/bin/env python3
"""R81 in cdp2's cells: a cut at 1 px at every copy, R, G and B per pixel with a class letter (text).

usage: tools/cdp2_r81.py row|col C A B [--offsets "0,0 dx,dy ..."] [--tags "a b ..."] [--layers acid1b[,acid1,...]]
                         [--half 1] [--align] [--short]
       tools/cdp2_r81.py row|col C A B --sum --band A1 B1 [--ref NAME:A2:B2 ...] [--offsets ...] [--layers ...]

A cut along a row (C = y, A..B = x) or down a column (C = x, A..B = y) at each copy (offset dx,dy), the median
over 2*half+1 px across the cut. Per shot and copy four lines, one value per pixel of the cut: red, green, blue
and a class letter. --short prints the class line only.

--sum: one line per copy instead. In the band A1..B1 of the cut (master's coordinates): every local minimum of
R+G+B (a line) with its place and colour, and between each two the brightest sample (the sliver) with its
colour and its tints G/R and B/G, and "peaks": each colour plane's own greatest value between the two lines,
which does not depend on how the planes are registered to each other (a sliver of 3 px read at one pixel
takes its red and its blue from 1-2 px beside its green where the planes lag). Each --ref NAME:A2:B2 adds the mean colour over A2..B2 of the same cut with
the same two tints: the reference colours at that copy (field under the same metal, the poly's body, the box's
centre).

--align: before anything is computed the red and the blue profile of each copy are moved along the cut by the
lag (steps of 0.25 px, within 3 px) at which each correlates best with green over the whole cut; the lags are
printed. In chip 1's clean shot the planes are up to about 1.5 px apart down columns in R10's rows of this
block (a bright-to-dark flank going south reads green, the opposite flank red, whatever lies there), so a tint
on a flank is read only with it. Use a cut of 40 px or more.

The class letters are for chip 1's clean shot (acid1b) under a thin metal's protected margin, where it shows
ground in its own colour (tracing guide, trap 46, point 3; notes/layers.md):
  #  dark: R+G+B under 300 (an edge line, a ring)
  :  half dark: under 400
  p  pink, field: blue at or above green less 6, red over green by 35 or more
  s  salmon or red, poly: red over green by 35 or more, blue under green less 6
  t  tan or cream, diffusion (or a box's floor): red over green by under 35, green not over red
  g  green over red
A letter is a sorting aid; the numbers above it are what is read. The tool does not see poly inside a band.
Controls and readings: notes/blocks/cdp2.md, "Run 10".
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('axis', choices=['row', 'col']); ap.add_argument('c', type=int)
ap.add_argument('a', type=int); ap.add_argument('b', type=int)
ap.add_argument('--offsets', default='0,0'); ap.add_argument('--tags', default='')
ap.add_argument('--layers', default='acid1b'); ap.add_argument('--half', type=int, default=1)
ap.add_argument('--align', action='store_true'); ap.add_argument('--short', action='store_true')
ap.add_argument('--sum', action='store_true'); ap.add_argument('--band', type=int, nargs=2)
ap.add_argument('--ref', action='append', default=[])
a = ap.parse_args()
offs = [tuple(int(v) for v in o.split(',')) for o in a.offsets.split()]
tags = a.tags.split() or ['%+d,%+d' % o for o in offs]
n = a.b - a.a + 1


def prof(layer, dx, dy):
    if a.axis == 'row':
        p = view.raw(layer, a.a + dx, a.c + dy - a.half, n, 2 * a.half + 1)[..., :3].astype(float)
        return np.median(p, axis=0)
    p = view.raw(layer, a.c + dx - a.half, a.a + dy, 2 * a.half + 1, n)[..., :3].astype(float)
    return np.median(p, axis=1)


def lag(ref, v):
    xs = np.arange(len(v), dtype=float)
    best = (-2.0, 0.0, v)
    for k in np.arange(-3, 3.01, 0.25):
        m = np.interp(xs - k, xs, v)
        c = np.corrcoef(ref[4:-4], m[4:-4])[0, 1]
        if c > best[0]:
            best = (c, k, m)
    return best[2], best[1]


def cls(r, g, b):
    s = r + g + b
    if s < 300:
        return '#'
    if s < 400:
        return ':'
    if g > r:
        return 'g'
    if r - g >= 35:
        return 'p' if b >= g - 6 else 's'
    return 't'


w = max(len(t) for t in tags) + 1
for layer in a.layers.split(','):
    print('%s  %s %d, %d..%d (master), median over %d px across%s' % (
        layer, a.axis, a.c, a.a, a.b, 2 * a.half + 1, ', planes aligned' if a.align else ''))
    if not a.sum:
        print('%-*s    %s' % (w, '', ' '.join('%3d' % (v % 1000) for v in range(a.a, a.b + 1))))
    for (dx, dy), t in zip(offs, tags):
        p = prof(layer, dx, dy)
        r, g, b = p[:, 0], p[:, 1], p[:, 2]
        note = ''
        if a.align:
            r, kr = lag(g, r)
            b, kb = lag(g, b)
            note = '   lags: red %+.2f, blue %+.2f px' % (kr, kb)
        if a.sum:
            i0, i1 = a.band[0] - a.a, a.band[1] - a.a
            t3 = r + g + b
            mins = [i for i in range(max(i0, 1), min(i1, n - 2) + 1) if t3[i] <= t3[i - 1] and t3[i] < t3[i + 1]]
            out = []
            for k, i in enumerate(mins):
                out.append('line %d %d/%d/%d' % (a.a + i, r[i], g[i], b[i]))
                if k + 1 < len(mins):
                    j = i + int(np.argmax(t3[i:mins[k + 1] + 1]))
                    out.append('SLIVER %d %d/%d/%d G/R %.2f B/G %.2f' % (a.a + j, r[j], g[j], b[j], g[j] / r[j], b[j] / g[j]))
                    lo, hi = max(i - 1, 0), min(mins[k + 1] + 1, n - 1)
                    pk = [v[lo:hi + 1][1:-1].max() if hi - lo > 1 else v[j] for v in (r, g, b)]
                    out.append('peaks %d/%d/%d G/R %.2f B/G %.2f' % (pk[0], pk[1], pk[2], pk[1] / pk[0], pk[2] / pk[1]))
            for ref in a.ref:
                nm, q0, q1 = ref.split(':')
                q0, q1 = int(q0) - a.a, int(q1) - a.a
                m = [v[q0:q1 + 1].mean() for v in (r, g, b)]
                out.append('%s %d/%d/%d G/R %.2f B/G %.2f' % (nm, m[0], m[1], m[2], m[1] / m[0], m[2] / m[1]))
            print('%-*s %s%s' % (w, t, ' | '.join(out), note))
            continue
        if not a.short:
            print('%-*s R  %s' % (w, t, ' '.join('%3d' % v for v in r)))
            print('%-*s G  %s' % (w, '', ' '.join('%3d' % v for v in g)))
            print('%-*s B  %s' % (w, '', ' '.join('%3d' % v for v in b)))
        print('%-*s    %s%s' % (w, t if a.short else '', ' '.join('  %s' % cls(*v) for v in zip(r, g, b)), note))
