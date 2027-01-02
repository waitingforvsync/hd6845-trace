#!/usr/bin/env python3
"""A band's colour profile at the master and at its copies, side by side (re-read items R42, R46).

usage: tl1_r46.py x X0 X1 Y0 Y1 [--dy 0,-608,1345] [--dx 0,0,0] [--step 2] [--layers metal,metal1]
       tl1_r46.py y Y0 Y1 X0 X1 [--dy ...] [--dx ...] [--step 2] [--layers ...]

`x`: one line per x from X0 to X1, each sample the mean over the rows Y0..Y1 (a gate row's own rows, a band's
own rows), so that a line which crosses the row stands out as a dip and the plateaus beside it can be classed.
`y`: one line per y, the mean over the columns X0..X1 (down a gap). Coordinates are the master's; each copy
is read at +dx,+dy (default: the three places of the latch cells `tl1_ua`, `tl1_ub` in trace/tl1.txt: the
master, 608 px north, 1345 px south). Layers from metal, metal1, acid, acid1, acid1b; R/G/B per layer and
copy, then a letter for the metal shots' reading of open ground:
  `#` dark (red under 100: an edge line, or a poly's end line)
  `p` orange (blue under 66 and red over green by 25 or more: open poly)
  `d` plain, red over green by 25 or more and blue 66 or more (in this gap: diffusion)
  `f` plain, red over green by less than 25 (in this gap: field)
  `m` metal's yellow (red 176 or more and green 128 or more)
The letters are an aid, calibrated on this gap only (x 2660-2684 between rail R1 and thin metal W: the node's
crossings y 4533-4548 and y 4677-4686 are `d`, the stretches y 4473-4518 and y 4650-4662 `f`, gate 3's row
y 4566-4584 `p`); the numbers are the reading. Under a metal, or within about 4 px of its edge line, neither
says anything about the ground.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy',
     'acid1': 'acid1.npy'}


def letter(v):
    r, g, b = v
    if r < 100:
        return '#'
    if r >= 176 and g >= 128:
        return 'm'
    if b < 66 and r - g >= 25:
        return 'p'
    if r - g >= 25:
        return 'd'
    return 'f'


def main():
    a = sys.argv[1:]
    if len(a) < 5 or a[0] not in ('x', 'y'):
        sys.exit(__doc__)
    p0, p1, q0, q1 = map(int, a[1:5])
    dy = [0, -608, 1345]
    dx = None
    step = 2
    layers = ['metal', 'metal1']
    i = 5
    while i < len(a):
        if a[i] == '--dy':
            dy = [int(t) for t in a[i + 1].split(',')]
        elif a[i] == '--dx':
            dx = [int(t) for t in a[i + 1].split(',')]
        elif a[i] == '--step':
            step = int(a[i + 1])
        elif a[i] == '--layers':
            layers = a[i + 1].split(',')
        else:
            sys.exit(__doc__)
        i += 2
    if dx is None:
        dx = [0] * len(dy)
    arr = {l: np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r') for l in layers}
    print('%5s  ' % a[0] + '  '.join('%-13s' % ('%s%+d,%+d' % (l[:6], ddx, ddy))
                                     for ddx, ddy in zip(dx, dy) for l in layers))
    for p in range(p0, p1 + 1, step):
        out = []
        for ddx, ddy in zip(dx, dy):
            for l in layers:
                if a[0] == 'x':
                    v = np.asarray(arr[l][q0 + ddy:q1 + 1 + ddy, p + ddx:p + step + ddx, :3], float)
                else:
                    v = np.asarray(arr[l][p + ddy:p + step + ddy, q0 + ddx:q1 + 1 + ddx, :3], float)
                v = v.reshape(-1, 3).mean(axis=0)
                t = letter(v) if l in ('metal', 'metal1') else ' '
                out.append('%3d/%3d/%3d %s' % (v[0], v[1], v[2], t))
        print('%5d  ' % p + '  '.join(out))


if __name__ == '__main__':
    main()
