"""Re-read item R16 in `tla` (run 15, 2026-12-23): every channel one trace file draws in a rectangle,
with how much of it lies in the open, and cuts along and across its gate in the chip-2 shots.

usage: .venv/bin/python tools/tla_r16.py X0 Y0 X1 Y1 --channels [--file tla]
       .venv/bin/python tools/tla_r16.py X0 Y0 X1 Y1 [N ...] [--file tla] [--layers metal,acid] [--brief] [--all]
       .venv/bin/python tools/tla_r16.py X0 Y0 X1 Y1 --cut row|col C P0 P1 [--layers ...]

`tools/mra_r16.py` for a block that is not rows of one cell: the same channel finder, cuts and
checks (its functions are used as they are; read its docstring for what each printed line means),
over a rectangle given on the command line, with no row offsets. Every trace file is loaded (TRACE
is ignored); a channel is listed when the poly or the diffusion that makes it is an item of
`trace/FILE.txt` (default `tla`), and the list says which (`P`, `D` or `PD`).

  --channels  the channels, numbered west to east, with the share of each under drawn metal, in the
              open (no drawn metal within 9 px) and in a metal's 9 px margin (a gap);
  default     for each channel that is not wholly under metal (all of them with --all; or those
              numbered) the two cuts, `along` its gate poly and `across` it, each as what the trace
              draws along the cut and `tools/wl_edges.py`'s dark lines with the colour between them
              in each shot, then each boundary of the channel against the nearest dark line and the
              class of each drawn run that is clear of metal. `--brief` prints only what fails.
  --cut       one cut of your own, printed the same way.

Limits are `tools/mra_r16.py`'s and `tools/wl_open.py`'s: nothing is classed within 9 px of a drawn
metal (the stripped shot has the metal's ghost there, tracing guide, trap 40), a poly's own colour
does not say what lies under it (trap 38), and a `<<<` or a missing line is a place to look at, not
a reading.
"""
import os
import sys
os.environ.pop('TRACE', None)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mra_r16 as R


def setup(x0, y0, x1, y1):
    R.X0, R.Y0, R.X1, R.Y1 = x0, y0, x1, y1
    R.TAGS, R.DX, R.DY = ['here'], [0], [0]


def own_masks(name):
    """P and D of one file only, as masks over the rectangle."""
    import tracelib
    import wl_open
    w, h = R.X1 - R.X0, R.Y1 - R.Y0
    items = tracelib.Trace().query(R.X0 - 60, R.Y0 - 60, R.X1 + 60, R.Y1 + 60)
    mine = [it for it in items if os.path.basename(it.src.split(' <- ')[-1].rsplit(':', 1)[0]) == name + '.txt']
    return {k: wl_open.raster(mine, k, R.X0, R.Y0, w, h) for k in 'PD'}


def main():
    a = sys.argv[1:]
    name, layers, allch = 'tla', 'metal,acid', False
    for flag in ('--brief', '--all', '--channels'):
        pass
    if '--file' in a:
        i = a.index('--file')
        name = a[i + 1]
        del a[i:i + 2]
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1]
        del a[i:i + 2]
    if '--brief' in a:
        R.BRIEF = True
        a.remove('--brief')
    if '--all' in a:
        allch = True
        a.remove('--all')
    listing = '--channels' in a
    if listing:
        a.remove('--channels')
    cut = None
    if '--cut' in a:
        i = a.index('--cut')
        cut = (a[i + 1], int(a[i + 2]), int(a[i + 3]), int(a[i + 4]))
        del a[i:i + 5]
    setup(*[int(v) for v in a[:4]])
    want = [int(v) for v in a[4:]]
    if cut:
        np, cv2, wl_open, L = R.masks()
        return R.show(L, cut[0], cut[1], cut[2], cut[3], ['here'], layers)
    chs, L = R.channels()
    own = own_masks(name)
    keep = []
    for c in chs:
        k = c['mask']
        p, d = bool((k & own['P']).any()), bool((k & own['D']).any())
        if p or d:
            c['own'] = ('P' if p else '') + ('D' if d else '')
            keep.append(c)
    X0, Y0, PAD = R.X0, R.Y0, R.PAD
    for n, c in enumerate(keep, 1):
        if listing:
            print('%2d  x %5d-%5d  y %5d-%5d  %5d px2  %-2s of %s  poly runs as a %s  under metal %3d%%  open %3d%%  gap %3d%%' % (
                n, c['x0'], c['x1'], c['y0'], c['y1'], c['area'], c['own'], name, c['poly'], c['metal'], c['open'], c['gap']))
            continue
        if want and n not in want:
            continue
        if not want and not allch and c['metal'] == 100:
            continue
        print('== %d: channel x %d-%d, y %d-%d (%d px2; under metal %d%%, open %d%%, gap %d%%); its poly runs as a %s' % (
            n, c['x0'], c['x1'], c['y0'], c['y1'], c['area'], c['metal'], c['open'], c['gap'], c['poly']))
        cx, cy = (c['x0'] + c['x1']) // 2, (c['y0'] + c['y1']) // 2
        k = c['mask']
        H, W = k.shape

        def msum_col(x, y0, y1):
            return L['M6'][max(0, y0 - Y0):min(H, y1 - Y0), x - X0].sum()

        def msum_row(y, x0, x1):
            return L['M6'][y - Y0, max(0, x0 - X0):min(W, x1 - X0)].sum()
        cols = [x for x in range(c['x0'], c['x1'] + 1) if k[:, x - X0].any()]
        rws = [y for y in range(c['y0'], c['y1'] + 1) if k[y - Y0, :].any()]
        if c['poly'] == 'col':          # poly runs north-south: along = a column, across = a row
            top = max(k[:, x - X0].sum() for x in cols)
            cols = [x for x in cols if k[:, x - X0].sum() >= 0.9 * top]
            ax = min(cols, key=lambda x: (msum_col(x, c['y0'] - PAD, c['y1'] + PAD), abs(x - cx)))
            ys = [y for y in rws if c['y0'] + 3 <= y < c['y1'] - 2] or rws
            ay = min(ys, key=lambda y: (msum_row(y, c['x0'] - PAD, c['x1'] + PAD), abs(y - cy)))
            print('along:')
            R.show(L, 'col', ax, c['y0'] - PAD, c['y1'] + PAD, ['here'], layers)
            print('across:')
            R.show(L, 'row', ay, c['x0'] - PAD, c['x1'] + PAD, ['here'], layers)
        else:
            top = max(k[y - Y0, :].sum() for y in rws)
            rws = [y for y in rws if k[y - Y0, :].sum() >= 0.9 * top]
            ay = min(rws, key=lambda y: (msum_row(y, c['x0'] - PAD, c['x1'] + PAD), abs(y - cy)))
            xs = [x for x in cols if c['x0'] + 3 <= x < c['x1'] - 2] or cols
            ax = min(xs, key=lambda x: (msum_col(x, c['y0'] - PAD, c['y1'] + PAD), abs(x - cx)))
            print('along:')
            R.show(L, 'row', ay, c['x0'] - PAD, c['x1'] + PAD, ['here'], layers)
            print('across:')
            R.show(L, 'col', ax, c['y0'] - PAD, c['y1'] + PAD, ['here'], layers)


if __name__ == '__main__':
    main()
