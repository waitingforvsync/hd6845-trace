#!/usr/bin/env python3
"""What crosses a diagonal band of metal: dark stretches along cuts that run lengthwise down it.

usage: padring_diag.py X0,Y0 X1,Y1 OFF[,OFF...] [--half N] [--thr T] [--min L]

X0,Y0 - X1,Y1 is the band's centre line (any direction; written for the two 45 degree supply
metals of `notes/blocks/padring.md`, run 7). For each OFF (pixels, measured across the band,
positive to the right of the direction of travel) the tool walks a cut parallel to the centre
line, one sample per pixel of length; a sample is the mean over 2N+1 px across the cut
(default N = 2). It prints, for chip 2's metal shot and for chip 1's, every stretch of L px or
more (default 4) whose red is under T (default 115), with the place of its middle, and then
the stretches that are dark in BOTH chips within 6 px of the same place: those are edges of
something under the metal, a ring, or a break. A blob that is dark on one chip only is debris
or a pit of that die. "none in both" on every cut says that nothing crosses the band between
the outermost cuts and that no ring of a contact lies on a cut; it says nothing of what lies
between the cuts.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy'}


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def main():
    a = sys.argv[1:]
    half = int(take(a, '--half', 2))
    thr = int(take(a, '--thr', 115))
    mn = int(take(a, '--min', 4))
    if len(a) != 3:
        sys.exit(__doc__)
    x0, y0 = map(float, a[0].split(','))
    x1, y1 = map(float, a[1].split(','))
    offs = [float(v) for v in a[2].split(',')]
    A = {l: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for l, f in F.items()}
    n = int(round(np.hypot(x1 - x0, y1 - y0)))
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    px, py = -uy, ux                      # to the right of travel (y runs down)
    for off in offs:
        runs = {}
        for l in A:
            red = np.zeros(n + 1)
            for k in range(-half, half + 1):
                xs = np.rint(x0 + ux * np.arange(n + 1) + px * (off + k)).astype(int)
                ys = np.rint(y0 + uy * np.arange(n + 1) + py * (off + k)).astype(int)
                red += np.asarray(A[l][ys, xs, 0], dtype=float)
            red /= 2 * half + 1
            d = red < thr
            out = []
            i = 0
            while i <= n:
                if d[i]:
                    j = i
                    while j + 1 <= n and d[j + 1]:
                        j += 1
                    if j - i + 1 >= mn:
                        m = (i + j) / 2.0
                        out.append((i, j, x0 + ux * m + px * off, y0 + uy * m + py * off))
                    i = j + 1
                else:
                    i += 1
            runs[l] = out
        print('cut at offset %g, %d px long' % (off, n))
        for l in ('metal', 'metal1'):
            print('  %-6s dark: ' % l + ('; '.join('%d-%d (%d px) at %d,%d' % (i, j, j - i + 1, x, y)
                                                 for i, j, x, y in runs[l]) or 'none'))
        both = [(r, s) for r in runs['metal'] for s in runs['metal1']
                if abs((r[0] + r[1]) / 2.0 - (s[0] + s[1]) / 2.0) <= 6]
        print('  in both: ' + ('; '.join('%d,%d (%d and %d px)' % (r[2], r[3], r[1] - r[0] + 1, s[1] - s[0] + 1)
                                         for r, s in both) or 'none'))


if __name__ == '__main__':
    main()
