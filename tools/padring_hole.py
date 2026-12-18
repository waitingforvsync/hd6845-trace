#!/usr/bin/env python3
"""Is there a contact at X,Y? The bright centre inside a dark ring in both metal shots, and
the hole in the clean shot, as text.

usage: padring_hole.py X,Y [X,Y ...] [--r N]

For each point, in a window of N px (default 28) each way:
  chip 2's and chip 1's metal shot: the bright patch (red over 150) that is enclosed by dark
  (red under 110) and lies nearest the point: its centre, area and bounding box, or "none";
  the clean shot: the patch where green is at least red (a hole in poly or the pits' halo on
  diffusion) nearest the point, with its mean colour, and the mean colour of the ring of
  8-14 px round the point.
A contact of a metal on a poly pad has all three (guide, traps 22 and 26: a bright centre
alone is not a contact; the hole and the widened pad decide). A point with no ring and no hole
prints "none" three times: the control for a pass-over.
"""
import os
import sys
import numpy as np
from scipy import ndimage as ndi

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    r = 28
    if '--r' in a:
        i = a.index('--r')
        r = int(a[i + 1])
        del a[i:i + 2]
    if not a:
        sys.exit(__doc__)
    A = {l: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r')
         for l, f in (('metal', 'metal.npy'), ('metal1', 'metal1.npy'), ('acid1b', 'acid1b.npy'))}
    for p in a:
        cx, cy = map(int, p.split(','))
        out = ['%d,%d' % (cx, cy)]
        for nm in ('metal', 'metal1'):
            w = np.asarray(A[nm][cy - r:cy + r + 1, cx - r:cx + r + 1, 0], dtype=float)
            dark = w < 110
            holes = ndi.binary_fill_holes(dark) & ~dark & (w > 150)
            lab, n = ndi.label(holes)
            best = None
            for i in range(1, n + 1):
                ys, xs = np.where(lab == i)
                if len(ys) < 25:
                    continue
                d = abs(xs.mean() - r) + abs(ys.mean() - r)
                if best is None or d < best[0]:
                    best = (d, xs.mean() + cx - r, ys.mean() + cy - r, len(ys),
                            xs.min() + cx - r, xs.max() + cx - r, ys.min() + cy - r, ys.max() + cy - r)
            out.append('%s: centre %.0f,%.0f area %d (%d-%d x %d-%d)' % ((nm,) + best[1:])
                       if best else nm + ': none')
        w = np.asarray(A['acid1b'][cy - r:cy + r + 1, cx - r:cx + r + 1], dtype=float)
        g = (w[:, :, 1] >= w[:, :, 0]) & (w[:, :, 1] > 110)
        lab, n = ndi.label(g)
        best = None
        for i in range(1, n + 1):
            ys, xs = np.where(lab == i)
            if len(ys) < 20:
                continue
            d = abs(xs.mean() - r) + abs(ys.mean() - r)
            if best is None or d < best[0]:
                best = (d, xs.mean() + cx - r, ys.mean() + cy - r, len(ys)) + tuple(w[ys, xs].mean(0))
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        rr = np.hypot(xx, yy)
        ring = w[(rr >= 8) & (rr <= 14)].mean(0)
        out.append(('clean: green patch at %.0f,%.0f area %d colour %d/%d/%d' % best[1:]) if best
                   else 'clean: none')
        out.append('ring 8-14 px: %d/%d/%d' % tuple(ring))
        print(' | '.join(out))


if __name__ == '__main__':
    main()
