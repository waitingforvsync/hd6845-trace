#!/usr/bin/env python3
"""Green over red along a cut at 1 px, with the red channel's sideways displacement taken out (text).

usage: tools/bc4_hue.py row Y X0 X1 [LAYER] [--half N] [--pad P] [--shift D]
       tools/bc4_hue.py col X Y0 Y1 [LAYER] [--half N] [--pad P] [--shift D]
       LAYER: metal (default), metal1, acid, acid1, acid1b.  --half N: the mean is taken over 2N+1 px across
       the cut (default 1).  --pad P: the displacement is measured on the cut lengthened by P px at each end
       (default 40).  --shift D: use this displacement instead of measuring it.

What it is for (notes/blocks/bc4.md, "Run 7"; the hue test of notes/blocks/tl3.md, "The pair's join", review
round 16): in a dark band between a poly and a buried-contact box's centre, chip 2's metal shot keeps poly's
tint (green over red about 0.5-0.7), and a dark gap that holds field reads 0.83-1.0.  In the bottom-centre
logic the red channel of chip 2's two shots lies about 1 px west of the green one, so along a row every
west-facing slope reads red and every east-facing one neutral, whatever is there.  The tool measures that
displacement on the cut itself (the shift of the green profile, in steps of 0.25 px, at which it correlates
best with the red one) and prints, per pixel: R, G, green over red as the photo has it, G moved by the
displacement, and green over red with it.  Read a band against a certain field gap of the same unit by the
same command.  An aid: it prints numbers, and the displacement it finds is printed so that it can be judged
(under about 0.3 px it is nothing).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    half, pad, forced = 1, 40, None
    for opt in ('--half', '--pad', '--shift'):
        if opt in a:
            i = a.index(opt)
            v = a[i + 1]
            del a[i:i + 2]
            if opt == '--half':
                half = int(v)
            elif opt == '--pad':
                pad = int(v)
            else:
                forced = float(v)
    if len(a) < 4 or a[0] not in ('row', 'col'):
        sys.exit(__doc__)
    c, p0, p1 = int(a[1]), int(a[2]), int(a[3])
    layer = a[4] if len(a) > 4 else 'metal'
    m = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
    q0, q1 = p0 - pad, p1 + pad
    if a[0] == 'row':
        blk = np.asarray(m[c - half:c + half + 1, q0:q1 + 1, :3], dtype=float).mean(axis=0)
    else:
        blk = np.asarray(m[q0:q1 + 1, c - half:c + half + 1, :3], dtype=float).mean(axis=1)
    r, g = blk[:, 0], blk[:, 1]
    xs = np.arange(len(r), dtype=float)

    def moved(d):                       # the green profile moved by d px toward lower coordinates
        return np.interp(xs + d, xs, g)

    best, bd = -2.0, 0.0
    if forced is None:
        for d in np.arange(-3.0, 3.01, 0.25):
            gm = moved(d)
            cc = np.corrcoef(r[4:-4], gm[4:-4])[0, 1]
            if cc > best:
                best, bd = cc, d
    else:
        bd = forced
    gm = moved(bd)
    print('%s %d, %d..%d, %s, mean over %d px across' % (a[0], c, p0, p1, layer, 2 * half + 1))
    if forced is None:
        print('displacement: the green profile fits the red one best when read %+.2f px further on '
              '(correlation %.4f; %.4f unmoved)' % (bd, best, np.corrcoef(r[4:-4], g[4:-4])[0, 1]))
    else:
        print('displacement given: %+.2f px' % bd)
    print('    at    R    G  G/R  |  G moved  G/R')
    for p in range(p0, p1 + 1):
        i = p - q0
        print('%6d  %3d  %3d  %.2f  |   %3d     %.2f' % (p, r[i], g[i], g[i] / max(r[i], 1.0), gm[i], gm[i] / max(r[i], 1.0)))


if __name__ == '__main__':
    main()
