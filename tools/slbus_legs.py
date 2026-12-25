#!/usr/bin/env python3
"""Along a bundle of horizontal poly rows: where is a row's band missing, and where is a gap bridged?

usage: slbus_legs.py X0 X1 Y [Y ...] [--half N] [--min N] [--frac F] [--raw X]

Y: the centre line of each row of the bundle, top to bottom (two or more). For every x from X0 to
X1 the clean shot (chip 1, metal stripped) is classed down the column, 3 px means across:

  poly-like: red - green of 28 or more, and not pink (green - blue of 15 or more, or red under 135).
             Under a metal that is poly (salmon) and a channel; in the open, poly (dark red-brown).
             Pink (field under a metal) and khaki or green (field, diffusion in the open) are not.

Two lists are printed, as stretches of --min px or more (default 6):

1. band missing: a row whose band (its centre line +-N px, --half, default 4) is poly-like on
   less than half of its samples. A row that has left its track, a pad's hole, or a place where
   the colour test fails (a blot, a metal contact on the row).
2. gap bridged: a gap between two neighbouring rows (and a gap of the same height above the first
   row and below the last) that is poly-like on at least F of its interior (--frac, default 0.8;
   the interior leaves out 12 px next to each centre line). A poly leg from one track to the next
   would read so (tracing guide, trap 10: a row that steps one track); so does anything else of
   poly's colour that crosses the gap. The gaps are numbered 0 (above the first row) to n (below
   the last); a stretch that bridges every gap at once is not a leg of one row.

--raw X prints the classes down the column at that x (P poly-like, k pink, . other), one character
per pixel, from 30 px above the first row to 30 px below the last.

It decides nothing: each stretch is a place to read on a view at 4x. Written for Re-read item R13
in `slbus` (five rows through the central datapath's channel 2 and over the logic east of it).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def runs(mask, mn):
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s >= mn:
                out.append((s, i - 1))
            s = None
    if s is not None and len(mask) - s >= mn:
        out.append((s, len(mask) - 1))
    return out


def main():
    a = sys.argv[1:]
    half = int(take(a, '--half', 4))
    mn = int(take(a, '--min', 6))
    frac = float(take(a, '--frac', 0.8))
    raw = take(a, '--raw', None)
    if len(a) < 4:
        sys.exit(__doc__)
    x0, x1 = int(a[0]), int(a[1])
    ys = [int(t) for t in a[2:]]
    A = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
    pitch = int(round((ys[-1] - ys[0]) / (len(ys) - 1)))
    top, bot = ys[0] - pitch, ys[-1] + pitch
    blk = np.asarray(A[top:bot + 1, x0 - 1:x1 + 2], dtype=float)
    blk = (blk[:, :-2] + blk[:, 1:-1] + blk[:, 2:]) / 3.0
    r, g, b = blk[..., 0], blk[..., 1], blk[..., 2]
    pink = (g - b < 15) & (r >= 135)
    poly = (r - g >= 28) & ~pink
    if raw is not None:
        c = int(raw) - x0
        for y in range(ys[0] - 30, ys[-1] + 31):
            i = y - top
            ch = 'P' if poly[i, c] else ('k' if pink[i, c] else '.')
            print('%5d %s  %3d %3d %3d%s' % (y, ch, r[i, c], g[i, c], b[i, c], '   <- row' if y in ys else ''))
        return
    print('clean shot, x %d-%d, rows %s' % (x0, x1, ' '.join(map(str, ys))))
    print('1. band missing (poly-like on under half of +-%d px), stretches of %d px or more:' % (half, mn))
    for k, y in enumerate(ys):
        band = poly[y - top - half:y - top + half + 1, :].mean(0) < 0.5
        rr = runs(band, mn)
        print('   row %d (y %d): %s' % (k + 1, y, ' '.join('%d-%d(%d)' % (x0 + s, x0 + e, e - s + 1) for s, e in rr) or 'none'))
    print('2. gap bridged (poly-like on %.0f%% or more of its interior), stretches of %d px or more:' % (frac * 100, mn))
    edges = [top] + ys + [bot]
    br = []
    for k in range(len(edges) - 1):
        seg = poly[edges[k] - top + 12:edges[k + 1] - top - 11, :]
        br.append(seg.mean(0) >= frac)
    br = np.array(br)
    allb = br.all(0)
    for k in range(len(edges) - 1):
        rr = runs(br[k], mn)
        txt = []
        for s, e in rr:
            n_all = int(allb[s:e + 1].sum())
            others = [j for j in range(len(edges) - 1) if j != k and br[j, s:e + 1].mean() >= 0.5]
            txt.append('%d-%d(%d; also gaps %s)' % (x0 + s, x0 + e, e - s + 1, ','.join(map(str, others)) or 'none'))
        print('   gap %d (y %d-%d): %s' % (k, edges[k] + 12, edges[k + 1] - 12, ' '.join(txt) or 'none'))


if __name__ == '__main__':
    main()
