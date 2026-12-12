#!/usr/bin/env python3
"""The colour at the same place of every row of the counter array, and of `ur`'s copies, as text (`mra` run 10).

usage: mra_rows_px.py X,Y[,RX[,RY]] [X,Y[,RX[,RY]] ...] [layers] [--max]

X,Y is a place in the MASTER's coordinates (row r5 of `trace/mra.txt`). For each of the nineteen rows
r0-r18 (plus the row's dx, dy) and for the nine copies `trace/ur.txt` places (c4l3..sl0: dx -8807), one
line: the mean R/G/B of the patch (2*RX+1) x (2*RY+1) round the place (default RX = RY = 2) in each layer
(comma list from metal, metal1, acid, acid1, acid1b; default metal,metal1,acid1b). With --max the patch's
brightest 3x3 mean by its red channel is printed instead of the patch's mean (for "is there metal's
brightness anywhere in this patch").

What it is for (tracing guide, trap 27 (b)): where a thin metal lies over a box as wide as itself no edge
line on the box's rows is certainly the metal's own; the colour over the box's centre in the copies a
metal covers against the copies it does not is then what is left. `ur`'s copy sl0 has no line A, L2 or L3
over it. It classes nothing: the reader compares the lines.
Run it as the other tools: tools/t.sh mra mra_rows_px.py ...
"""
import os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
ROWS = [('r0', 0, -2646), ('r1', 0, -2169), ('r2', 0, -1692), ('r3', 0, -1215), ('r4', 0, -477),
        ('r5', 0, 0), ('r6', 0, 477), ('r7', 0, 1040), ('r8', 1, 1518), ('r9', 1, 1995),
        ('r10', 1, 2472), ('r11', 1, 3123), ('r12', 1, 3601), ('r13', 1, 4077), ('r14', 1, 4554),
        ('r15', 1, 5097), ('r16', 1, 5574), ('r17', 1, 6051), ('r18', 2, 6528),
        ('c4l3', -8807, -3339), ('c4l2', -8807, -2862), ('c4l1', -8807, -2384), ('c4l0', -8807, -1907),
        ('sl4', -8807, -1343), ('sl3', -8807, -866), ('sl2', -8807, -389), ('sl1', -8807, 88),
        ('sl0', -8807, 566)]


def main():
    a = sys.argv[1:]
    mx = '--max' in a
    if mx:
        a.remove('--max')
    pts = []
    layers = ['metal', 'metal1', 'acid1b']
    for t in a:
        if t[0].isdigit():
            v = [int(s) for s in t.split(',')]
            rx = v[2] if len(v) > 2 else 2
            ry = v[3] if len(v) > 3 else rx
            pts.append((v[0], v[1], rx, ry))
        else:
            layers = t.split(',')
    arr = {l: np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r') for l in layers}
    print('patches (master): ' + '  '.join('%d,%d +-%d,%d' % p for p in pts) + ('   brightest 3x3' if mx else '   mean'))
    print('%-5s ' % 'row' + '  '.join('%-11s' % l for l in layers for _ in pts))
    for name, dx, dy in ROWS:
        out = []
        for l in layers:
            for x, y, rx, ry in pts:
                blk = np.asarray(arr[l][y + dy - ry:y + dy + ry + 1, x + dx - rx:x + dx + rx + 1, :3], dtype=float)
                if mx:
                    best = None
                    for j in range(1, blk.shape[0] - 1):
                        for i in range(1, blk.shape[1] - 1):
                            m = blk[j - 1:j + 2, i - 1:i + 2].mean((0, 1))
                            if best is None or m[0] > best[0]:
                                best = m
                    m = best if best is not None else blk.mean((0, 1))
                else:
                    m = blk.mean((0, 1))
                out.append('%3d %3d %3d' % tuple(m))
        print('%-5s ' % name + '  '.join(out))


if __name__ == '__main__':
    main()
