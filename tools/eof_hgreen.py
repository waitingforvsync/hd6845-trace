#!/usr/bin/env python3
"""Green patches under a thin HORIZONTAL metal in the stripped shots, with their size, as text (eof run 97).

usage: eof_hgreen.py YN YS X0 X1 [--layer acid1b|acid1|acid] [--g N] [--reach N]
       (run from the repository's root, or through tools/t.sh)

The horizontal form of tools/eof_greenw.py (same test, turned by 90 degrees): read that docstring for
what a patch is evidence of and what not. YN, YS: the y of the metal's north and south edge lines
(tools/eof_hpair.py prints them). Every sample is a 3x3 mean; a patch is a connected group of samples
between YN-reach and YS+reach (--reach, default 16) where green exceeds red by --g (default 4) or more
and the sample is not dark (red + green + blue over 240). For each patch of 6 samples or more that
reaches between the two edge lines it prints: its x and y extent, its size, its widest column, the
lowest red minus green and the colour there, and whether it stays between the edge lines ("INSIDE": a
candidate hole of a contact) or runs beyond one. The metal's own end pads, inside X0..X1 or read with
the same command, are the controls. It classes nothing by itself: each INSIDE patch is looked at.
"""
import os, argparse
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('yn', type=int); ap.add_argument('ys', type=int)
    ap.add_argument('x0', type=int); ap.add_argument('x1', type=int)
    ap.add_argument('--layer', default='acid1b')
    ap.add_argument('--g', type=float, default=4)
    ap.add_argument('--reach', type=int, default=16)
    a = ap.parse_args()
    y0 = a.yn - a.reach; y1 = a.ys + a.reach
    A = np.load(os.path.join(ROOT, 'cache', F[a.layer]), mmap_mode='r')
    blk = np.array(A[y0 - 1:y1 + 2, a.x0 - 1:a.x1 + 2, :3]).astype(np.float32)
    import cv2
    sm = cv2.filter2D(blk, -1, np.ones((3, 3), np.float32) / 9)[1:-1, 1:-1]   # rows y0..y1, cols x0..x1
    gr = sm[:, :, 1] - sm[:, :, 0]
    ok = (gr >= a.g) & (sm.sum(axis=2) > 240)
    n, lab = cv2.connectedComponents(ok.astype(np.uint8), connectivity=8)
    print('%s: green over red by %g or more, between y %d and y %d (edge lines y %d, y %d), columns x %d-%d' %
          (a.layer, a.g, y0, y1, a.yn, a.ys, a.x0, a.x1))
    out = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 6:
            continue
        ax0 = xs.min() + a.x0; ax1 = xs.max() + a.x0; ay0 = ys.min() + y0; ay1 = ys.max() + y0
        if ay1 < a.yn + 2 or ay0 > a.ys - 2:
            continue                                     # does not reach between the lines
        tall = max(int(np.sum(lab[:, c] == i)) for c in range(lab.shape[1]))
        j = np.argmin(np.where(lab == i, -gr, 1e9))
        jy, jx = divmod(int(j), lab.shape[1])
        c = sm[jy, jx]
        where = []
        if ay0 < a.yn - 2: where.append('beyond N by %d' % (a.yn - ay0))
        if ay1 > a.ys + 2: where.append('beyond S by %d' % (ay1 - a.ys))
        out.append((ax0, '  x %d-%d  y %d-%d  %d px, tallest column %d  lowest red-green %.0f at (%d,%d) %.0f/%.0f/%.0f  %s' %
                    (ax0, ax1, ay0, ay1, len(ys), tall, -gr[jy, jx], jx + a.x0, jy + y0, c[0], c[1], c[2],
                     ', '.join(where) if where else 'INSIDE the edge lines')))
    for _, l in sorted(out):
        print(l)
    if not out:
        print('  none')

if __name__ == '__main__':
    main()
