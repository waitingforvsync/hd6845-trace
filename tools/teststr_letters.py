#!/usr/bin/env python3
"""A big rectilinear metal figure in open field (a letter of the die marking) as trace-file rectangles.

usage: teststr_letters.py X0 Y0 X1 Y1 [--grow N] [--layer metal|metal1] [--minlen N] [--show]

The die marking's letters are metal strokes about 45 px wide with axis-parallel edges, alone on bare
field: the one place on this die where the metal can be segmented by brightness (notes/layers.md says
why that fails in logic). The tool
  1. finds the figure's edge lines: on every row (column) of the box the dark runs of 3-16 px (red under
     110, the outline of the metal) are located, and the x (y) at which a run's centre recurs on at least
     --minlen rows (columns; default 25) is an edge, placed at the median of the run centres;
  2. cuts the box into the grid those edges make and calls a grid cell metal when more than half of its
     interior passes the follower's metal test (red over 177, green over 128);
  3. prints the metal cells merged into rectangles as `M x0,y0:x1,y1` lines and, with --grow N, the same
     rectangles grown by N px on every side as `D` lines (the shape under the letter).
--show prints the edges and the grid of cells instead of trace lines.

The rectangles' edges are edge-line centres, as tools/teststr_edges.py gives them. Check the result on
an overlay: a speck of dirt at an edge moves nothing (median), but a stroke shorter than --minlen is not
found, and a diagonal is not representable (the tool then prints cells that are neither full nor empty).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy'}


def take(a, flag, default, conv=int):
    if flag not in a:
        return default
    i = a.index(flag)
    v = conv(a[i + 1])
    del a[i:i + 2]
    return v


def edges(dark, minlen):
    """dark: 2-D bool, lines run along axis 0. Returns sorted positions along axis 1."""
    h, w = dark.shape
    votes = np.zeros(w, dtype=int)
    cents = [[] for _ in range(w)]
    for r in range(h):
        row = dark[r]
        s = None
        for i in range(w + 1):
            v = i < w and row[i]
            if v and s is None:
                s = i
            elif not v and s is not None:
                n = i - s
                if 3 <= n <= 16:
                    c = (s + i - 1) / 2.0
                    votes[int(round(c))] += 1
                    cents[int(round(c))].append(c)
                s = None
    out = []
    i = 0
    while i < w:
        if votes[i] == 0:
            i += 1
            continue
        j = i
        while j + 1 < w and (votes[j + 1] > 0 or (j + 2 < w and votes[j + 2] > 0)):
            j += 1
        tot = votes[i:j + 1].sum()
        if tot >= minlen:
            cs = [c for k in range(i, j + 1) for c in cents[k]]
            out.append(float(np.median(cs)))
        i = j + 1
    return out


def main():
    a = sys.argv[1:]
    grow = take(a, '--grow', None)
    layer = take(a, '--layer', 'metal', str)
    minlen = take(a, '--minlen', 25)
    show = '--show' in a
    if show:
        a.remove('--show')
    if len(a) != 4:
        sys.exit(__doc__)
    x0, y0, x1, y1 = (int(v) for v in a)
    im = np.asarray(np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')[y0:y1 + 1, x0:x1 + 1, :3],
                    dtype=float)
    dark = im[:, :, 0] < 110
    bright = (im[:, :, 0] > 177) & (im[:, :, 1] > 128)
    xs = [x0 + v for v in edges(dark, minlen)]
    ys = [y0 + v for v in edges(dark.T, minlen)]
    if show:
        print('x edges:', ' '.join('%.0f' % v for v in xs))
        print('y edges:', ' '.join('%.0f' % v for v in ys))
    cells = np.zeros((len(ys) - 1, len(xs) - 1), dtype=bool)
    odd = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            cx0, cx1 = int(round(xs[i])) + 6 - x0, int(round(xs[i + 1])) - 6 - x0
            cy0, cy1 = int(round(ys[j])) + 6 - y0, int(round(ys[j + 1])) - 6 - y0
            if cx1 <= cx0 or cy1 <= cy0:
                cx0, cx1 = int(round(xs[i])) + 2 - x0, int(round(xs[i + 1])) - 2 - x0
                cy0, cy1 = int(round(ys[j])) + 2 - y0, int(round(ys[j + 1])) - 2 - y0
            if cx1 <= cx0 or cy1 <= cy0:
                continue
            f = bright[cy0:cy1, cx0:cx1].mean()
            cells[j, i] = f > 0.5
            if 0.2 < f < 0.8:
                odd.append((xs[i], ys[j], xs[i + 1], ys[j + 1], f))
    if show:
        for j in range(len(ys) - 1):
            print('%6.0f-%-6.0f ' % (ys[j], ys[j + 1]) + ''.join('#' if c else '.' for c in cells[j]))
    for o in odd:
        print('# cell %.0f,%.0f:%.0f,%.0f is %.0f%% metal: neither full nor empty' % (o[0], o[1], o[2], o[3], 100 * o[4]))
    if show:
        return
    # merge: runs along x in each band, then bands with the same run downwards
    rects = []
    open_runs = {}
    for j in range(len(ys) - 1):
        runs = []
        i = 0
        while i < len(xs) - 1:
            if cells[j, i]:
                k = i
                while k + 1 < len(xs) - 1 and cells[j, k + 1]:
                    k += 1
                runs.append((i, k + 1))
                i = k + 1
            else:
                i += 1
        new_open = {}
        for r in runs:
            new_open[r] = open_runs.pop(r, j)
        for r, j0 in open_runs.items():
            rects.append((xs[r[0]], ys[j0], xs[r[1]], ys[j]))
        open_runs = new_open
    for r, j0 in open_runs.items():
        rects.append((xs[r[0]], ys[j0], xs[r[1]], ys[-1]))
    rects.sort(key=lambda r: (r[1], r[0]))
    for r in rects:
        print('M %.0f,%.0f:%.0f,%.0f' % r)
    if grow is not None:
        for r in rects:
            print('D %.0f,%.0f:%.0f,%.0f' % (r[0] - grow, r[1] - grow, r[2] + grow, r[3] + grow))


if __name__ == '__main__':
    main()
