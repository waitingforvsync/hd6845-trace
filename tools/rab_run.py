#!/usr/bin/env python3
"""A straight thin metal, either direction: where is its body dark, and is there metal beside it?

usage: rab_run.py h Y X0 X1 [--w N] [--thr N] [--min N] [--flank D[,D...]]
       rab_run.py v X Y0 Y1 [...]

`h Y X0 X1`: a horizontal metal whose centre line is y = Y, tested from X0 to X1; `v X Y0 Y1`: a
vertical one. Two tests, both in the chip-2 and the chip-1 metal shot (red channel, 3 px means):

1. body: for every step along the line, the brightest sample within N px of the centre line
   (--w, default 6: a 12 px metal). Prints the stretches where NEITHER shot reaches the threshold
   (--thr, default 176) for --min px or more (default 13), and those dark in one shot only. This is
   tools/tl3_thin.py's test, for a line in either direction. An edge underneath gives 8-12 px; 14 px
   and more is a place to look at (tracing guide, traps 19, 27): a box underneath, or a break.
2. flanks: for each offset D of --flank (default "-14,14": 14 px to either side of the centre
   line; write it as two words, `--flank -16,16`), the stretches of 4 px or more where a 5 px strip
   at that offset is bright (over the threshold) in BOTH shots, and how many px are bright in one
   shot alone (chip 2's bare ground reaches 176-191 in places, trap 30, so one shot alone says
   little). Bright metal beside a line is an arm leaving it, a pad, or a neighbour that has come
   close (traps 32, 41); none is expected along a plain run.

It decides nothing: every stretch it prints is a place to read on a view. Written for the re-read
of `rab`'s followed routes (Re-read items R11, R13).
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


def runs(mask, lo, mn):
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s >= mn:
                out.append((lo + s, lo + i - 1))
            s = None
    if s is not None and len(mask) - s >= mn:
        out.append((lo + s, lo + len(mask) - 1))
    return out


def main():
    a = sys.argv[1:]
    w = int(take(a, '--w', 6))
    thr = int(take(a, '--thr', 176))
    mn = int(take(a, '--min', 13))
    fl = [int(t) for t in take(a, '--flank', '-14,14').split(',')]
    if len(a) != 4 or a[0] not in ('h', 'v'):
        sys.exit(__doc__)
    c, p0, p1 = map(int, a[1:])
    shots = [(n, np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r'))
             for n, f in (('chip 2', 'metal.npy'), ('chip 1', 'metal1.npy'))]

    def strip(arr, lo, hi):
        """Red channel of the band lo..hi across the line, smoothed 3 px along it; shape (len, hi-lo+1)."""
        if a[0] == 'h':
            b = np.asarray(arr[lo:hi + 1, p0 - 1:p1 + 2, 0], dtype=float).T
        else:
            b = np.asarray(arr[p0 - 1:p1 + 2, lo:hi + 1, 0], dtype=float)
        return (b[:-2] + b[1:-1] + b[2:]) / 3.0

    print('%s metal, centre %s = %d, %s %d-%d; threshold %d' % (
        'horizontal' if a[0] == 'h' else 'vertical', 'y' if a[0] == 'h' else 'x', c,
        'x' if a[0] == 'h' else 'y', p0, p1, thr))
    dark = []
    for n, arr in shots:
        b = strip(arr, c - w, c + w)
        # 3 px mean across the line too, then the brightest
        bb = (b[:, :-2] + b[:, 1:-1] + b[:, 2:]) / 3.0
        dark.append(bb.max(1) < thr)
    both = runs(dark[0] & dark[1], p0, mn)
    print('body dark in BOTH shots, %d px or more: %s' % (mn, ' '.join('%d-%d(%d)' % (s, e, e - s + 1) for s, e in both) or 'none'))
    for i, (n, arr) in enumerate(shots):
        only = runs(dark[i] & ~dark[1 - i], p0, mn)
        print('  dark in %s only: %s' % (n, ' '.join('%d-%d(%d)' % (s, e, e - s + 1) for s, e in only) or 'none'))
    for d in fl:
        br = [strip(arr, c + d - 2, c + d + 2).mean(1) > thr for n, arr in shots]
        r = runs(br[0] & br[1], p0, 4)
        print('flank %+d, bright in BOTH shots: %s   (px bright in chip 2 alone %d, in chip 1 alone %d)' % (
            d, ' '.join('%d-%d' % (s, e) for s, e in r) or 'none',
            int((br[0] & ~br[1]).sum()), int((br[1] & ~br[0]).sum())))


if __name__ == '__main__':
    main()
