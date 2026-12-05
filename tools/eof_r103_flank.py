#!/usr/bin/env python3
"""Where the dark band along the north side of a thin horizontal metal begins, column by column, in every shot
(`eof` run 103).

usage: eof_r103_flank.py Y0 Y1 X0 X1 [--layers metal,metal1,acid,acid1,acid1b] [--step N]
       (run as the other tools: tools/t.sh eof eof_r103_flank.py ...)

For a thin metal that lies on a diffusion nearly as wide as itself, tools/eof_hpair.py finds "the metal's two
edge lines" in the clean shot as well (the diffusion's own outline: tracing guide, trap 27 (b)), so its counts
do not show the metal. But the two outlines do not lie at the same y: where the metal's edge line stands a
few px north of the diffusion's, the dark band along the north side is wider with the metal than without it,
and it BEGINS further north. This tool measures where it begins.

For every column x from X0 to X1 (--step, default 1) and each shot: the brightness (R+G+B)/3 down the column
from Y0 (plain ground north of the band) to Y1 (inside the band or beyond it), a mean of 3 columns. `top` is
the highest value on the first 5 rows, `low` the lowest value of the whole run; the flank is the first y
(interpolated to 0.1 px) at which the profile falls below the middle between the two. Columns on which
top - low is under 25 give '-' (no band, or the ground north of it is dark too: a vertical edge beneath).
It prints one line per shot: the flank per column (y - Y0, one decimal), and the median.

How to read it: compare the columns in question with columns of the same metal beside them where its bright
body is seen (the control: the band there is the metal's line and what lies under it), in the metal shots;
and with the same columns in the stripped shots, where there is no metal and the band is the outline beneath
alone. If the metal shots' flank on the columns in question is where it is on the control columns, and
north of the stripped shots' flank by the same amount as there, the metal's own north line is on those
columns. It says nothing about a pad or a contact.
"""
import argparse, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy',
     'acid': 'acid_aligned.npy'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('y0', type=int); ap.add_argument('y1', type=int)
    ap.add_argument('x0', type=int); ap.add_argument('x1', type=int)
    ap.add_argument('--layers', default='metal,metal1,acid,acid1,acid1b')
    ap.add_argument('--step', type=int, default=1)
    a = ap.parse_args()
    xs = list(range(a.x0, a.x1 + 1, a.step))
    print('flank of the north band, y - %d, columns x %d-%d step %d (rows y %d-%d)' % (a.y0, a.x0, a.x1, a.step, a.y0, a.y1))
    print('%-7s %s' % ('x', ' '.join('%4d' % (x % 10000) for x in xs)))
    for l in a.layers.split(','):
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        out = []; vals = []
        for x in xs:
            p = np.array(A[a.y0:a.y1 + 1, x - 1:x + 2, :3]).astype(np.float32).mean(axis=(1, 2))
            top = p[:5].max(); low = p.min()
            if top - low < 25:
                out.append('   -'); continue
            mid = (top + low) / 2
            i0 = int(np.argmax(p[:5]))
            f = None
            for i in range(i0 + 1, len(p)):
                if p[i] < mid:
                    f = (i - 1) + (p[i - 1] - mid) / max(p[i - 1] - p[i], 1e-6)
                    break
            if f is None:
                out.append('   -'); continue
            out.append('%4.1f' % f); vals.append(f)
        med = ('median %.1f (y %.1f), %d columns' % (np.median(vals), a.y0 + np.median(vals), len(vals))) if vals else 'no column'
        print('%-7s %s   %s' % (l, ' '.join(out), med))


if __name__ == '__main__':
    main()
