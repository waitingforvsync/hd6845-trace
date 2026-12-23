#!/usr/bin/env python3
"""Re-read item R16 in `mra` (run 14, 2026-12-23): every channel of the counter row that lies in the
open or in a gap between two metals, cut along and across its gate in the chip-2 shots.

usage: .venv/bin/python tools/mra_r16.py --channels [--rows rc5]
       .venv/bin/python tools/mra_r16.py [N ...] [--rows rc5,hsw2,hc2] [--layers metal,acid] [--brief]
       .venv/bin/python tools/mra_r16.py --cut row|col C P0 P1 [--rows ...] [--layers ...]

The fourth column of the row was read on 2026-11-15 from a class map of the clean shot's median
(`tools/classmap.py`), which is wrong in the open (tracing guide, trap 18). This tool takes every
drawn channel of the master row r5 (`rc5`, y 9900-10390; poly over diffusion with no buried contact;
every trace file is loaded, TRACE is ignored) and prints

  --channels  the channels, numbered, with how much of each lies under drawn metal, in the open
              (no metal within 9 px) and in a metal's 9 px margin (a gap);
  default     for each channel N (all, or those named) two cuts through it, `along` its gate poly
              and `across` it, each as (a) what the trace draws along the cut (runs of CH channel,
              P poly, D diffusion, B buried contact, . nothing; then the drawn metals over it) and
              (b) `tools/wl_edges.py`'s dark lines and the mean colour between them in each shot.
              Both cuts are placed where least drawn metal lies within 6 px of them (the `along`
              cut among the lines that hold nine tenths of the channel's greatest extent). Under the
              shots' lines: each boundary of the channel against the nearest dark line of each shot
              (`none`: no line within 9 px), and each drawn run that is clear of metal by 9 px, with
              its median colour in the two chip-2 shots and `tools/wl_open.py`'s class of it, marked
              `<<<` where the class is not what is drawn. `--brief` prints only what fails: a
              boundary with no line in either chip-2 shot, a run of the wrong class (for many rows).
  --cut       one cut of your own, in the master's coordinates, printed the same way.

Cuts are in the master's coordinates and are run at each row named in --rows (default rc5; `all`
for the nineteen), moved by the row's offset. In the chip-2 shots open poly is orange (metal shot
blue under about 73, red over green by 30 or more), open diffusion redder than field (red minus
green of the metal shot plus that of the stripped shot: 42 or more against 34 or less; calibrated
on this row with `tools/wl_open.py 11780 9890 13050 10400 --cal`: drawn D 170/133/84, s 61; drawn P
167/121/59; nothing drawn 165/143/84, s 27). A channel shows ALONG its poly as the diffusion's two
edge lines crossing the poly, and ACROSS it as diffusion on both flanks; a poly's own colour does not
say what lies under it (trap 38). Under metal and within about 9 px of it the stripped shot shows the
metal's ghost (trap 40): read the metal shots' edge lines there (`--layers metal,metal1,acid`).
"""
import os
import subprocess
import sys
os.environ.pop('TRACE', None)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

TAGS = 'hsw3 hsw2 hsw1 hsw0 rc6 rc5 rc4 rc3 rc2 rc1 rc0 hc7 hc6 hc5 hc4 hc3 hc2 hc1 hc0'.split()
DY = [-2646, -2169, -1692, -1215, -477, 0, 477, 1040, 1518, 1995, 2472, 3123, 3601, 4077, 4554, 5097, 5574, 6051,
      6528]
DX = [0] * 8 + [1] * 10 + [2]
X0, Y0, X1, Y1 = 11780, 9900, 13046, 10390          # the master row
PAD = 28                                            # how far a cut runs past the channel


def masks():
    import numpy as np
    import cv2
    import tracelib
    import wl_open
    w, h = X1 - X0, Y1 - Y0
    items = tracelib.Trace().query(X0 - 60, Y0 - 60, X1 + 60, Y1 + 60)
    L = {k: wl_open.raster(items, k, X0, Y0, w, h) for k in 'PDBM'}
    L['M6'] = wl_open.grow(L['M'], 6)
    L['M9'] = wl_open.grow(L['M'], 9)
    return np, cv2, wl_open, L


def channels():
    np, cv2, wl_open, L = masks()
    ch = L['P'] & L['D'] & ~L['B']
    cnt, lab, st, _ = cv2.connectedComponentsWithStats(ch.astype(np.uint8), connectivity=8)
    m9 = wl_open.grow(L['M'], 9)
    flank = L['D'] & ~L['P']
    out = []
    for i in range(1, cnt):
        bx, by, bw, bh, ar = [int(v) for v in st[i]]
        if ar < 60:
            continue
        k = lab == i
        ke = cv2.dilate(k.astype(np.uint8), np.ones((1, 13), np.uint8)).astype(bool) & ~k
        kn = cv2.dilate(k.astype(np.uint8), np.ones((13, 1), np.uint8)).astype(bool) & ~k
        ew, ns = int((ke & flank).sum()), int((kn & flank).sum())
        out.append(dict(x0=X0 + bx, x1=X0 + bx + bw - 1, y0=Y0 + by, y1=Y0 + by + bh - 1, area=ar,
                        metal=100 * int((k & L['M']).sum()) // ar, open=100 * int((k & ~m9).sum()) // ar,
                        gap=100 * int((k & m9 & ~L['M']).sum()) // ar,
                        poly='col' if ew >= ns else 'row', mask=k))
    out.sort(key=lambda c: (c['x0'], c['y0']))
    return out, L


def drawn(L, mode, c, p0, p1):
    """Runs of what the trace draws along a cut (master's coordinates)."""
    def at(k, p):
        x, y = (p, c) if mode == 'row' else (c, p)
        if not (X0 <= x < X1 and Y0 <= y < Y1):
            return False
        return bool(L[k][y - Y0, x - X0])
    seq, met = [], []
    for p in range(p0, p1 + 1):
        P, D, B = at('P', p), at('D', p), at('B', p)
        seq.append('B' if B else 'CH' if P and D else 'P' if P else 'D' if D else '.')
        met.append(at('M', p))

    def runs(v):
        r, s = [], 0
        for i in range(1, len(v) + 1):
            if i == len(v) or v[i] != v[s]:
                r.append((p0 + s, p0 + i - 1, v[s]))
                s = i
        return r
    a = '  '.join('%d-%d %s' % r for r in runs(seq))
    b = ' '.join('%d-%d' % (r[0], r[1]) for r in runs(met) if r[2])
    clear = [not at('M9', p) for p in range(p0, p1 + 1)]
    return 'drawn   %s %d: %s   | metal: %s' % (mode, c, a, b or 'none'), runs(seq), clear


def classify(me, ac):
    """`tools/wl_open.py`'s class of a mean colour in the two chip-2 shots."""
    rgm = me[0] - me[1]
    s = rgm + ac[0] - ac[1]
    if me[0] < 135 or ac[0] < 135:
        return 'dark'
    if me[2] < 73 and rgm >= 30:
        return 'poly'
    if s >= 42 and rgm >= 30:
        return 'diff'
    if s <= 34:
        return 'field'
    return '?'


def check(mode, c, p0, runs, clear, text, dx, dy):
    """The drawn cut against the photos: each boundary of a channel against the nearest dark line of
    each shot, and each run that is clear of metal by 9 px against its colour in the chip-2 shots."""
    import re
    import numpy as np
    import view
    lines = {}
    for l in text.splitlines():
        lay = l.split()[0]
        off = dx if mode == 'row' else dy
        lines[lay] = [int(v) - off for v in re.findall(r'\| (\d+) \(', l)]
    out, bad = [], []
    for i in range(len(runs) - 1):
        a, b = runs[i], runs[i + 1]
        if 'CH' not in (a[2], b[2]):
            continue
        e = b[0]
        if e - p0 < 4 or runs[-1][1] - e < 4:       # a sliver at the cut's end is another channel's
            continue
        t = []
        for lay, ls in lines.items():
            d = min([v - e for v in ls], key=abs, default=None)
            t.append('%s %s' % (lay, 'none' if d is None or abs(d) > 9 else '%+d' % d))
        near = [min([abs(v - e) for v in ls], default=99) for lay, ls in lines.items() if lay in ('metal', 'acid')]
        if near and min(near) > 9:
            bad.append('edge %s|%s at %d: no line within 9 px in either chip-2 shot' % (a[2], b[2], e))
        out.append('edge %s|%s %d: %s' % (a[2], b[2], e, ', '.join(t)))
    for a0, a1, k in runs:
        idx = [p for p in range(a0 + 4, a1 - 3) if clear[p - p0]]
        if len(idx) < 5:
            continue
        q0, q1 = idx[0], idx[-1]
        col = []
        for lay in ('metal', 'acid'):
            if mode == 'row':
                im = view.raw(lay, q0 + dx, c + dy - 2, q1 - q0 + 1, 5)
            else:
                im = view.raw(lay, c + dx - 2, q0 + dy, 5, q1 - q0 + 1)
            im = im.astype(np.float32).reshape(-1, 3)
            col.append(np.median(im, 0))
        cl = classify(col[0], col[1])
        want = {'CH': ('poly',), 'P': ('poly',), 'D': ('diff',), '.': ('field',), 'B': ('poly', 'diff', 'dark', '?', 'field')}[k]
        flag = '' if cl in want or cl in ('dark', '?') else '   <<< drawn %s' % k
        if flag:
            bad.append('run %s %d-%d reads %s (metal %d/%d/%d, stripped %d/%d/%d)' % (k, q0, q1, cl, *col[0], *col[1]))
        out.append('open %-2s %d-%d: metal %3d/%3d/%3d  stripped %3d/%3d/%3d  %s%s' % (k, q0, q1, *col[0], *col[1], cl, flag))
    return out, bad


def edges(mode, c, p0, p1, layers, dx, dy):
    if mode == 'row':
        arg = [mode, str(c + dy), str(p0 + dx), str(p1 + dx)]
    else:
        arg = [mode, str(c + dx), str(p0 + dy), str(p1 + dy)]
    r = subprocess.run([sys.executable, os.path.join(HERE, 'wl_edges.py')] + arg + ['--layers', layers],
                       capture_output=True, text=True)
    return r.stdout.rstrip()


BRIEF = False


def show(L, mode, c, p0, p1, rows, layers):
    line, runs, clear = drawn(L, mode, c, p0, p1)
    print(line)
    for t in rows:
        i = TAGS.index(t)
        text = edges(mode, c, p0, p1, layers, DX[i], DY[i])
        out, bad = check(mode, c, p0, runs, clear, text, DX[i], DY[i])
        if BRIEF:
            for b in bad:
                print('   %-5s %s' % (t, b))
            continue
        if len(rows) > 1:
            print('-- %s (+%d,%+d)' % (t, DX[i], DY[i]))
        print(text)
        for o in out:
            print('   ' + o)


def main():
    a = sys.argv[1:]
    global BRIEF
    rows, layers = ['rc5'], 'metal,acid'
    if '--brief' in a:
        BRIEF = True
        a.remove('--brief')
    if '--rows' in a:
        i = a.index('--rows')
        rows = TAGS if a[i + 1] == 'all' else a[i + 1].split(',')
        del a[i:i + 2]
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1]
        del a[i:i + 2]
    if '--cut' in a:
        i = a.index('--cut')
        mode, c, p0, p1 = a[i + 1], int(a[i + 2]), int(a[i + 3]), int(a[i + 4])
        np, cv2, wl_open, L = masks()
        return show(L, mode, c, p0, p1, rows, layers)
    chs, L = channels()
    if '--channels' in a:
        for n, c in enumerate(chs, 1):
            print('%2d  x %5d-%5d  y %5d-%5d  %5d px2  poly runs as a %s  under metal %3d%%  open %3d%%  gap %3d%%' % (
                n, c['x0'], c['x1'], c['y0'], c['y1'], c['area'], c['poly'], c['metal'], c['open'], c['gap']))
        return
    want = [int(v) for v in a]
    import numpy as np
    for n, c in enumerate(chs, 1):
        if want and n not in want:
            continue
        print('== %d: channel x %d-%d, y %d-%d (%d px2; under metal %d%%, open %d%%, gap %d%%); its poly runs as a %s' % (
            n, c['x0'], c['x1'], c['y0'], c['y1'], c['area'], c['metal'], c['open'], c['gap'], c['poly']))
        cx, cy = (c['x0'] + c['x1']) // 2, (c['y0'] + c['y1']) // 2
        k = c['mask']
        if c['poly'] == 'col':          # poly runs north-south: along = a column, across = a row
            cols = [x for x in range(c['x0'], c['x1'] + 1) if k[:, x - X0].any()]
            top = max(k[:, x - X0].sum() for x in cols)
            cols = [x for x in cols if k[:, x - X0].sum() >= 0.9 * top]
            ax = min(cols, key=lambda x: (L['M6'][max(0, c['y0'] - PAD - Y0):c['y1'] + PAD - Y0, x - X0].sum(), abs(x - cx)))
            ys = [y for y in range(c['y0'] + 3, c['y1'] - 2) if k[y - Y0, :].any()]
            ay = min(ys, key=lambda y: (L['M6'][y - Y0, max(0, c['x0'] - PAD - X0):c['x1'] + PAD - X0].sum(), abs(y - cy)))
            print('along:')
            show(L, 'col', ax, c['y0'] - PAD, c['y1'] + PAD, rows, layers)
            print('across:')
            show(L, 'row', ay, c['x0'] - PAD, c['x1'] + PAD, rows, layers)
        else:
            rws = [y for y in range(c['y0'], c['y1'] + 1) if k[y - Y0, :].any()]
            top = max(k[y - Y0, :].sum() for y in rws)
            rws = [y for y in rws if k[y - Y0, :].sum() >= 0.9 * top]
            ay = min(rws, key=lambda y: (L['M6'][y - Y0, max(0, c['x0'] - PAD - X0):c['x1'] + PAD - X0].sum(), abs(y - cy)))
            xs = [x for x in range(c['x0'] + 3, c['x1'] - 2) if k[:, x - X0].any()]
            ax = min(xs, key=lambda x: (L['M6'][max(0, c['y0'] - PAD - Y0):c['y1'] + PAD - Y0, x - X0].sum(), abs(x - cx)))
            print('along:')
            show(L, 'row', ay, c['x0'] - PAD, c['x1'] + PAD, rows, layers)
            print('across:')
            show(L, 'col', ax, c['y0'] - PAD, c['y1'] + PAD, rows, layers)


if __name__ == '__main__':
    main()
