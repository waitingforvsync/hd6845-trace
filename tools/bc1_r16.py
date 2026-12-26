"""Re-read item R16 in `bc1`'s region (run 3, 2026-12-26): every rectangle one trace file draws on the
diffusion or poly layer in a region, each of its outer edges against the nearest dark line in each shot.

usage: .venv/bin/python tools/bc1_r16.py X0 Y0 X1 Y1 [--file eof] [--layers metal,metal1,acid,acid1b]
                                         [--all] [--min 6] [--kinds DP]

`tools/tla_r16.py` cuts every channel along and across its gate; what it does not cut is the rest of
each shape: a load plate's far end, a diffusion's edge in a gap beside a rail, a node's end. This
takes each item of `trace/FILE.txt` written as a rectangle (`D x0,y0:x1,y1`, `P ...`; a `?` item is
skipped, a path is listed as "path, not cut") and, on each of its four edges, at a quarter, a half and
three quarters of the edge, wherever no shape of the same layer (any file) lies just outside it, cuts
across the edge (16 px each way, 5 px wide) as `tools/wl_edges.py` does and prints how far the nearest
dark line is from the drawn edge: `+n` the line lies n px outside the shape (the shape may be drawn
small), `-n` inside it (drawn large), `none` no line within 14 px. A shape drawn to the inside of its
edge line reads +2 to +5.

By default only edges with 6 px or more (`--min`) in two shots or more, or no line in three, are
printed; `--all` prints every edge. Every trace file is loaded (TRACE is ignored).

A flagged edge is a place to look at, not a reading: the nearest line can be another feature's (a
metal's edge over the shape, a poly's edge beside a diffusion's), and under a gate the diffusion's own
edge is weak. Edges inside a union of shapes are not cut, so a shape that overlaps a neighbour too far
is not seen here.
"""
import os
import re
import sys
os.environ.pop('TRACE', None)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import view

REACH, NEAR, HALF = 16, 14, 2


def lines(layer, mode, c, p0, p1):
    """Dark lines along a cut, as tools/wl_edges.py finds them."""
    n = p1 - p0 + 1
    if mode == 'row':
        im = view.raw(layer, p0, c - HALF, n, 2 * HALF + 1).astype(np.float32).mean(0)
    else:
        im = view.raw(layer, c - HALF, p0, 2 * HALF + 1, n).astype(np.float32).mean(1)
    k = np.convolve(im.sum(1), np.ones(3) / 3, mode='same')
    mins = []
    for i in range(2, n - 2):
        if k[i] <= k[i - 1] and k[i] < k[i + 1]:
            lo, hi = max(0, i - 14), min(n, i + 15)
            if max(k[lo:i].max(), k[i:hi].max()) - k[i] >= 90 and min(k[lo:i].max(), k[i:hi].max()) - k[i] >= 45:
                if mins and i - mins[-1] < 6:
                    if k[i] < k[mins[-1]]:
                        mins[-1] = i
                else:
                    mins.append(i)
    return [p0 + i for i in mins]


def main():
    a = sys.argv[1:]
    name, layers, show_all, least, kinds = 'eof', ['metal', 'metal1', 'acid', 'acid1b'], False, 6, 'DP'
    if '--file' in a:
        i = a.index('--file'); name = a[i + 1]; del a[i:i + 2]
    if '--layers' in a:
        i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
    if '--min' in a:
        i = a.index('--min'); least = int(a[i + 1]); del a[i:i + 2]
    if '--kinds' in a:
        i = a.index('--kinds'); kinds = a[i + 1]; del a[i:i + 2]
    if '--all' in a:
        show_all = True; a.remove('--all')
    X0, Y0, X1, Y1 = (int(v) for v in a[:4])
    import tracelib
    import wl_open
    w, h = X1 - X0 + 120, Y1 - Y0 + 120
    ox, oy = X0 - 60, Y0 - 60
    items = tracelib.Trace().query(ox, oy, ox + w, oy + h)
    mask = {k: wl_open.raster(items, k, ox, oy, w, h) for k in 'DP'}

    def filled(k, x, y):
        return 0 <= x - ox < w and 0 <= y - oy < h and bool(mask[k][y - oy, x - ox])

    path = os.path.join(HERE, '..', 'trace', name + '.txt')
    nrect = nflag = 0
    for no, line in enumerate(open(path), 1):
        m = re.match(r'([DP]) (\d+),(\d+):(\d+),(\d+)', line)
        if not m:
            m2 = re.match(r'([DP]) (\d+),(\d+) ', line)
            if m2 and m2.group(1) in kinds and X0 <= int(m2.group(2)) <= X1 and Y0 <= int(m2.group(3)) <= Y1:
                print('%s:%d  %s   path, not cut' % (name, no, line.split('#')[0].strip()))
            continue
        k = m.group(1)
        x0, y0, x1, y1 = (int(v) for v in m.groups()[1:])
        if k not in kinds or x1 < X0 or x0 > X1 or y1 < Y0 or y0 > Y1:
            continue
        nrect += 1
        out = []
        for side, mode, edge, sign, lo, hi in (('W', 'row', x0, -1, y0, y1), ('E', 'row', x1, 1, y0, y1),
                                                ('N', 'col', y0, -1, x0, x1), ('S', 'col', y1, 1, x0, x1)):
            for frac in (0.25, 0.5, 0.75):
                c = int(round(lo + (hi - lo) * frac))
                px, py = (edge + 4 * sign, c) if mode == 'row' else (c, edge + 4 * sign)
                if filled(k, px, py):
                    continue
                offs = []
                for l in layers:
                    near = [p for p in lines(l, mode, c, edge - REACH, edge + REACH) if abs(p - edge) <= NEAR]
                    offs.append(None if not near else (min(near, key=lambda p: abs(p - edge)) - edge) * sign)
                big = sum(1 for o in offs if o is not None and abs(o) >= least)
                none = sum(1 for o in offs if o is None)
                flag = big >= 2 or none >= 3
                if flag or show_all:
                    out.append('   %s edge %d at %s %d: %s%s' % (
                        side, edge, 'y' if mode == 'row' else 'x', c,
                        ', '.join('%s %s' % (l, 'none' if o is None else '%+d' % o) for l, o in zip(layers, offs)),
                        '   <<<' if flag else ''))
                    nflag += flag
        if out:
            print('%s:%d  %s' % (name, no, line.split('#')[0].strip()))
            print('\n'.join(out))
    print('%d rectangles of trace/%s.txt (%s) in x %d-%d, y %d-%d; %d edge cuts flagged (%d px or more in two shots, or no line in three)'
          % (nrect, name, kinds, X0, X1, Y0, Y1, nflag, least))


if __name__ == '__main__':
    main()
