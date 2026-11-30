#!/usr/bin/env python3
"""Green patches under a thin vertical metal in the stripped shots, with their width, as text.

usage: eof_greenw.py XW XE Y0 Y1 [--layer acid1b|acid1] [--g N] [--reach N]

A contact of a thin metal shows in chip 1's stripped shots as a green hole (green over red) about
12 px across in the middle of the metal's pad. Other things are green under a thin metal too: the
floor of a buried-contact box where its poly does not cover it, a band along the south edge of a
diffusion feature, dark greenish outline pixels (tracing guide, traps 22, 26, 27). What separates
them is where the green lies and how wide it is: a hole lies between the metal's two edge lines;
a floor or a band runs on beyond them.

XW, XE: the x of the metal's west and east edge lines (tools/eof_edgepair.py prints them). For
each row from Y0 to Y1 (a mean of 3 rows, each sample a mean of 3 px along x) the tool finds the
runs of x between XW-reach and XE+reach (--reach, default 24) where green exceeds red by --g
(default 4) or more and the sample is not dark (red + green + blue over 240: outline pixels are
dropped). Rows are grouped into patches (runs that overlap in x on adjacent rows). For each patch
that reaches between the two edge lines it prints: rows, the x extent, its widest row, the
lowest red minus green and the colour there, and whether it stays between the edge lines
("inside": a candidate hole) or runs beyond one ("beyond W", "beyond E", by how much).

Read the metal's own end pads with the same command first: those are the controls. Written for
`eof` run 82. It classes nothing by itself: each "inside" patch is looked at.
"""
import os, sys, argparse
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('xw', type=int); ap.add_argument('xe', type=int)
    ap.add_argument('y0', type=int); ap.add_argument('y1', type=int)
    ap.add_argument('--layer', default='acid1b')
    ap.add_argument('--g', type=float, default=4)
    ap.add_argument('--reach', type=int, default=24)
    a = ap.parse_args()
    x0 = a.xw - a.reach; x1 = a.xe + a.reach
    A = np.load(os.path.join(ROOT, 'cache', F[a.layer]), mmap_mode='r')
    blk = np.array(A[a.y0 - 1:a.y1 + 2, x0 - 1:x1 + 2, :3]).astype(np.float32)
    k = np.ones((3, 3), np.float32) / 9
    import cv2
    sm = cv2.filter2D(blk, -1, k)[1:-1, 1:-1]          # rows y0..y1, cols x0..x1
    gr = sm[:, :, 1] - sm[:, :, 0]
    ok = (gr >= a.g) & (sm.sum(axis=2) > 240)
    n, lab = cv2.connectedComponents(ok.astype(np.uint8), connectivity=8)
    print('%s: green over red by %g or more, between x %d and x %d (edge lines x %d, x %d), rows y %d-%d' %
          (a.layer, a.g, x0, x1, a.xw, a.xe, a.y0, a.y1))
    out = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 6:
            continue
        ax0 = xs.min() + x0; ax1 = xs.max() + x0; ay0 = ys.min() + a.y0; ay1 = ys.max() + a.y0
        if ax1 < a.xw + 2 or ax0 > a.xe - 2:
            continue                                     # does not reach between the lines
        wid = max(np.sum(lab[r] == i) for r in range(lab.shape[0]))
        j = np.argmin(np.where(lab == i, -gr, 1e9))
        jy, jx = divmod(int(j), lab.shape[1])
        c = sm[jy, jx]
        where = []
        if ax0 < a.xw - 2: where.append('beyond W by %d' % (a.xw - ax0))
        if ax1 > a.xe + 2: where.append('beyond E by %d' % (ax1 - a.xe))
        out.append((ay0, '  y %d-%d  x %d-%d  %d px, widest row %d  lowest red-green %.0f at (%d,%d) %.0f/%.0f/%.0f  %s' %
                    (ay0, ay1, ax0, ax1, len(ys), wid, -gr[jy, jx], jx + x0, jy + a.y0, c[0], c[1], c[2],
                     ', '.join(where) if where else 'INSIDE the edge lines')))
    for _, l in sorted(out):
        print(l)
    if not out:
        print('  none')

if __name__ == '__main__':
    main()
