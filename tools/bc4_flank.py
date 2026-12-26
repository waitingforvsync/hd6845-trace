#!/usr/bin/env python3
"""The line between a box and the diffusion it may lie on, against the same line on both flanks (text).

usage: tools/bc4_flank.py v Y0 Y1 XA XB XW0 XW1 XE0 XE1 [--layers acid1b,acid] [--at DX,DY[,AXIS]] [--ch r|rg]
       tools/bc4_flank.py h X0 X1 YA YB YN0 YN1 YS0 YS1 [...]

`v`: a diffusion enters the box from the north or the south. For each row y of Y0..Y1 (1 px) it prints
the mean red of three groups of columns: `box` (XA..XB, under the box's centre), `W` (XW0..XW1) and `E`
(XE0..XE1), the two flanks beside the box.  `h`: the same turned (an entry from the west or the east):
for each column x of X0..X1 the mean over the rows YA..YB (the box), YN0..YN1 (north flank) and YS0..YS1
(south flank).  A flank given as `0 0` is left out.

--at DX,DY        read a copy DX,DY away (the coordinates given are the master's)
--at DX,DY,AXIS   a copy mirrored in x about x = AXIS and then moved by DX,DY (W and E swap; the columns
                  printed are the copy's own)
--ch rg           red minus green instead of red

What it is for (notes/blocks/bc4.md, "Run 6"; the test of notes/blocks/tl1.md, "The load ties, read at
their own places", and of tracing guide trap 24 / re-read item R61): a tie box that lies on a diffusion
has the diffusion's edge line on both flanks of the box (heavy: red 25-75 in the clean shot under a
metal's margin) and only a saddle on the same rows under the box's centre (red 110-160); a box that ends
short of the diffusion has the heavy line right across, and field (pink or green) before it. The line
must be read on BOTH flanks, and the box's own sides that face field are the control for "heavy".
It prints numbers; it does not see poly inside a box.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    layers, at, ch = ['acid1b', 'acid'], (0, 0, None), 'r'
    pos = []
    i = 0
    while i < len(a):
        if a[i] == '--layers':
            layers = a[i + 1].split(','); i += 2
        elif a[i] == '--at':
            p = [int(v) for v in a[i + 1].split(',')]
            at = (p[0], p[1], p[2] if len(p) > 2 else None); i += 2
        elif a[i] == '--ch':
            ch = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    if len(pos) != 9 or pos[0] not in ('v', 'h'):
        sys.exit(__doc__)
    mode = pos[0]
    c0, c1, a0, a1, f0, f1, g0, g1 = [int(v) for v in pos[1:]]
    dx, dy, axis = at

    def mx(x):                       # master x -> copy x
        return (2 * axis - x if axis is not None else x) + dx

    arrs = {l: np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r') for l in layers}

    def val(arr, xs, ys):
        xs, ys = sorted(xs), sorted(ys)
        p = np.asarray(arr[ys[0]:ys[1] + 1, xs[0]:xs[1] + 1, :3], dtype=float)
        v = p[..., 0] - p[..., 1] if ch == 'rg' else p[..., 0]
        return v.mean()

    names = ('box', 'W', 'E') if mode == 'v' else ('box', 'N', 'S')
    groups = [(a0, a1), (f0, f1), (g0, g1)]
    hdr = '%6s' % ('y' if mode == 'v' else 'x')
    for l in layers:
        for n, g in zip(names, groups):
            if g != (0, 0):
                hdr += ' %10s' % (l[:6] + ':' + n)
    print('# %s %s  copy %+d,%+d%s  channel %s' % (mode, ' '.join(pos[1:]), dx, dy,
                                                   '' if axis is None else ' mirrored about x=%d' % axis, ch))
    print(hdr)
    for c in range(c0, c1 + 1):
        if mode == 'v':
            line = '%6d' % (c + dy)
        else:
            line = '%6d' % mx(c)
        for l in layers:
            for g in groups:
                if g == (0, 0):
                    continue
                if mode == 'v':
                    v = val(arrs[l], (mx(g[0]), mx(g[1])), (c + dy, c + dy))
                else:
                    v = val(arrs[l], (mx(c), mx(c)), (g[0] + dy, g[1] + dy))
                line += ' %10.0f' % v
        print(line)


if __name__ == '__main__':
    main()
