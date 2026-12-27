#!/usr/bin/env python3
"""R81 for the load ties of tr1's row: a cut at 1 px, copy by copy, as red minus green and green (text).

usage: tools/tr1_r81.py row|col C A B [--offsets "0,0 dx,dy ..."] [--tags "a b ..."] [--layers acid1[,acid,...]]
                        [--half 1] [--band A B] [--short] [--align]

A cut along a row (C = y, A..B = x) or down a column (C = x, A..B = y) at each copy (offset dx,dy), the median
over 2*half+1 px across the cut. For each shot and copy it prints two lines, one value per pixel of the cut:
red minus green, and green (so that a dark sample is not read for its tint). With --band A B (the master's
coordinates along the cut) it adds, per copy, the least red minus green inside the band with its place and
colour, and the longest run there with green over red by 5 or more; and the band's lines: every local minimum
of brightness (R+G+B) in the band and, between each two, the brightest sample (the sliver) with its colour and
its tints G/R and B/R. --short prints only those summary lines.

--align: the shots' colour planes are not registered to each other along a cut (in chip 1's fringed shot red
lies 1-2 px west of green on rows of this row of gates, so the west flank of every bright sliver reads red and
its east flank green, whatever it is). With --align the red and the blue profile of each copy are moved along
the cut by the lag (in steps of 0.25 px, within 3 px) at which they correlate best with green over the whole
cut, before anything is computed; the lags are printed. Read a row cut with it, and a cut of 40 px or more.

What it is for (tracing guide, trap 46; the pattern of tools/larr_hjoin.py fringe, tools/tcw_fringe.py): chip
1's fringed stripped shot (acid1) shows open field green over red and a poly, an edge line or a buried
contact's ring red over green or dark. A band between a poly and a buried-contact box that holds ground has a
green stripe between two lines; a certain two-net junction of the same unit, read with the same command, is
the control that the shot shows ground at that place, and a certain entry of a poly into a box of the same
unit is the control for what a join looks like. The tool prints numbers; it does not see poly inside a band.
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('axis', choices=['row', 'col']); ap.add_argument('c', type=int)
ap.add_argument('a', type=int); ap.add_argument('b', type=int)
ap.add_argument('--offsets', default='0,0'); ap.add_argument('--tags', default='')
ap.add_argument('--layers', default='acid1'); ap.add_argument('--half', type=int, default=1)
ap.add_argument('--band', type=int, nargs=2); ap.add_argument('--short', action='store_true')
ap.add_argument('--align', action='store_true')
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
    """v moved along the cut to where it correlates best with ref; (moved v, lag in px: positive = v lay
    that far toward the cut's start)."""
    xs = np.arange(len(v), dtype=float)
    best = (-2.0, 0.0, v)
    for k in np.arange(-3, 3.01, 0.25):
        m = np.interp(xs - k, xs, v)
        c = np.corrcoef(ref[4:-4], m[4:-4])[0, 1]
        if c > best[0]:
            best = (c, k, m)
    return best[2], best[1]


w = max(len(t) for t in tags) + 1
for layer in a.layers.split(','):
    print('%s  %s %d, %d..%d (master), median over %d px across' % (layer, a.axis, a.c, a.a, a.b, 2 * a.half + 1))
    print('%-*s      %s' % (w, '', ' '.join('%4d' % (v % 1000) for v in range(a.a, a.b + 1))))
    for tag, (dx, dy) in zip(tags, offs):
        p = prof(layer, dx, dy)
        note = ''
        if a.align:
            r, kr = lag(p[:, 1], p[:, 0])
            b, kb = lag(p[:, 1], p[:, 2])
            p = np.stack([r, p[:, 1], b], axis=1)
            note = '  [red moved %+.2f, blue %+.2f px]' % (kr, kb)
        d = p[:, 0] - p[:, 1]
        if not a.short:
            print('%-*s R-G  %s' % (w, tag, ' '.join('%+4d' % round(v) for v in d)))
            print('%-*s G    %s' % (w, '', ' '.join('%4d' % round(v) for v in p[:, 1])))
        if a.band:
            i0, i1 = a.band[0] - a.a, a.band[1] - a.a
            k = i0 + int(np.argmin(d[i0:i1 + 1]))
            best = cur = 0
            for v in d[i0:i1 + 1]:
                cur = cur + 1 if v <= -5 else 0
                best = max(best, cur)
            print('%-*s band %d-%d: least R-G %+d at %d (%d/%d/%d); green over red by 5 or more for %d px running'
                  % (w, tag if a.short else '', a.band[0], a.band[1], round(d[k]), a.a + k, p[k, 0], p[k, 1], p[k, 2], best) + note)
            s = p.sum(1)
            mins = [i for i in range(max(i0, 1), min(i1, n - 2) + 1) if s[i] <= s[i - 1] and s[i] < s[i + 1]]
            out = []
            for m0, m1 in zip(mins[:-1], mins[1:]):
                j = m0 + int(np.argmax(s[m0:m1 + 1]))
                out.append('line %d (%d) | sliver %d %d/%d/%d G/R %.2f B/R %.2f | line %d (%d)'
                           % (a.a + m0, s[m0] / 3, a.a + j, p[j, 0], p[j, 1], p[j, 2], p[j, 1] / max(p[j, 0], 1),
                              p[j, 2] / max(p[j, 0], 1), a.a + m1, s[m1] / 3))
            if not mins:
                out = ['no minimum']
            elif len(mins) == 1:
                out = ['one line %d (%d)' % (a.a + mins[0], s[mins[0]] / 3)]
            print('%-*s   %s' % (w, '', '; '.join(out)))
