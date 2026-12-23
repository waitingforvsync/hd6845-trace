#!/usr/bin/env python3
"""Edge lines along a cut: where the dark lines lie, shot by shot, and the colour between them.

usage: tools/t.sh wl wl_edges.py row Y X0 X1 [--half N] [--layers a,b,...]
       tools/t.sh wl wl_edges.py col X Y0 Y1 [--half N] [--layers a,b,...]

For each shot (default metal,metal1,acid,acid1b) the cut is averaged over 2N+1 px across it
(default N = 2) and every dark line is printed: a local minimum of R+G+B that is at least 90
below the brighter of the two plateaus beside it. Between the lines the mean colour of each
stretch is printed, so one call gives "field | line at 11407 | diffusion | line at 11433 (the
rail's edge)" for a gate's west end. Written for `wl` run 2 (2026-12-23), to place the edge of a
diffusion column where a gate row crosses it in the open beside a rail; a line under a poly is
shallower (the poly is darker than plain ground), so read the numbers, not only the list.
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view


def main():
    a = sys.argv[1:]
    half = 2
    layers = ['metal', 'metal1', 'acid', 'acid1b']
    if '--half' in a:
        i = a.index('--half')
        half = int(a[i + 1])
        del a[i:i + 2]
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1].split(',')
        del a[i:i + 2]
    mode, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
    n = p1 - p0 + 1
    for l in layers:
        if mode == 'row':
            im = view.raw(l, p0, c - half, n, 2 * half + 1).astype(np.float32).mean(0)
        else:
            im = view.raw(l, c - half, p0, 2 * half + 1, n).astype(np.float32).mean(1)
        s = im.sum(1)
        k = np.convolve(s, np.ones(3) / 3, mode='same')
        mins = []
        for i in range(2, n - 2):
            if k[i] <= k[i - 1] and k[i] < k[i + 1]:
                lo, hi = max(0, i - 14), min(n, i + 15)
                if max(k[lo:i].max(), k[i:hi].max()) - k[i] >= 90 and min(k[lo:i].max(), k[i:hi].max()) - k[i] >= 45:
                    if mins and i - mins[-1] < 6:
                        if k[i] < k[mins[-1]]:
                            mins[-1] = i
                    else:
                        mins.append(i)
        out = []
        prev = 0
        for i in mins + [n]:
            a0, a1 = prev + (4 if prev else 0), i - (4 if i < n else 0)
            if a1 - a0 >= 3:
                r, g, b = im[a0:a1].mean(0)
                out.append('%d-%d %3d/%3d/%3d' % (p0 + a0, p0 + a1 - 1, r, g, b))
            if i < n:
                out.append('| %d (%d)' % (p0 + i, k[i] / 3))
            prev = i
        print('%-7s %s %d: %s' % (l, mode, c, '  '.join(out)))


if __name__ == '__main__':
    main()
