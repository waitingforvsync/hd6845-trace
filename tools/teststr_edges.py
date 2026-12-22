#!/usr/bin/env python3
"""Edge lines and bright metal along a cut, as runs: the measure the test structures were drawn from.

usage: teststr_edges.py row Y X0 X1 [layers] [--dark N] [--half N] [--min N]
       teststr_edges.py col X Y0 Y1 [layers] [--dark N] [--half N] [--min N]
       teststr_edges.py walk X,Y X,Y [X,Y ...] [layers] [--half N]

row, col   for each layer (default metal,metal1,acid1b; `all` adds acid): the runs along the cut where
           the red channel is under --dark (default 110): the edge lines of whatever lies there (a poly's
           or a diffusion's outline, a metal's edge), as first-last pixel; and for the two metal shots
           the runs of bright metal (red over 177 and green over 128, the follower's test).
           Each sample is the mean of a strip --half pixels either side of the cut (default 1: 3 px).
           Runs shorter than --min (default 3) are left out.
walk       along a centre line given as corner points (axis-parallel legs): per leg and layer the
           darkest and brightest red and the mean colour, and the longest dark run on it. A wire that
           is one piece has no dark run across its centre line; a break shows as two edge lines.

The big open structures (probe pads, a poly serpentine with 16 px gaps, letters) are read from these
runs; a junction that decides a connection is still looked at in a view and with tools/px.py.
Limits: an edge line under a metal's own edge and the metal's edge are one run; over a contact the ring
is a dark run too; chip 1's shots are registered within about 1 px here, so a run's ends agree between
chips within about 2 px.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
DEFAULT = ['metal', 'metal1', 'acid1b']
_cache = {}


def arr(name):
    if name not in _cache:
        _cache[name] = np.load(os.path.join(ROOT, 'cache', F[name]), mmap_mode='r')
    return _cache[name]


def take(a, flag, default):
    if flag not in a:
        return default
    i = a.index(flag)
    v = int(a[i + 1])
    del a[i:i + 2]
    return v


def strip(name, mode, c, a0, a1, half):
    im = arr(name)
    if mode == 'row':
        return np.asarray(im[c - half:c + half + 1, a0:a1 + 1, :3], dtype=float).mean(0)
    return np.asarray(im[a0:a1 + 1, c - half:c + half + 1, :3], dtype=float).mean(1)


def runs(mask, a0, minlen):
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s >= minlen:
                out.append((a0 + s, a0 + i - 1))
            s = None
    if s is not None and len(mask) - s >= minlen:
        out.append((a0 + s, a0 + len(mask) - 1))
    return out


def fmt(rs):
    return ' '.join('%d-%d' % r for r in rs) if rs else '(none)'


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('row', 'col', 'walk'):
        sys.exit(__doc__)
    dark = take(a, '--dark', 110)
    half = take(a, '--half', 1)
    minlen = take(a, '--min', 3)
    mode = a[0]
    if mode == 'walk':
        pts = [tuple(int(v) for v in t.split(',')) for t in a[1:] if ',' in t and t[0].isdigit()]
        rest = [t for t in a[1:] if not (',' in t and t[0].isdigit())]
        layers = DEFAULT if not rest else (DEFAULT + ['acid'] if rest[0] == 'all' else rest[0].split(','))
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            if xa != xb and ya != yb:
                sys.exit('walk: legs must be axis-parallel (%d,%d to %d,%d)' % (xa, ya, xb, yb))
            for name in layers:
                if ya == yb:
                    s = strip(name, 'row', ya, min(xa, xb), max(xa, xb), half)
                    a0 = min(xa, xb)
                else:
                    s = strip(name, 'col', xa, min(ya, yb), max(ya, yb), half)
                    a0 = min(ya, yb)
                rs = runs(s[:, 0] < dark, a0, minlen)
                longest = max((r[1] - r[0] + 1 for r in rs), default=0)
                m = s.mean(0)
                print('%d,%d-%d,%d %-7s red %3.0f..%3.0f  mean %3.0f/%3.0f/%3.0f  dark runs: %s (longest %d)'
                      % (xa, ya, xb, yb, name, s[:, 0].min(), s[:, 0].max(), m[0], m[1], m[2], fmt(rs), longest))
        return
    c, a0, a1 = int(a[1]), int(a[2]), int(a[3])
    layers = DEFAULT if len(a) < 5 else (DEFAULT + ['acid'] if a[4] == 'all' else a[4].split(','))
    for name in layers:
        s = strip(name, mode, c, a0, a1, half)
        print('%s %d  %-7s dark: %s' % (mode, c, name, fmt(runs(s[:, 0] < dark, a0, minlen))))
        if name in ('metal', 'metal1'):
            print('%s %d  %-7s metal: %s' % (mode, c, name, fmt(runs((s[:, 0] > 177) & (s[:, 1] > 128), a0, minlen))))


if __name__ == '__main__':
    main()
