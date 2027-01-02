#!/usr/bin/env python3
"""The one uncertain stretch of the MA force line's thin metal in `tl1`, read at its own place against the copies
of the build under it (`tl1` run 15; re-read items R41 and R12, AMB-069). Text only.

usage: tl1_r41.py pair [NAME] [options passed on to tools/eof_edgepair.py]
       tl1_r41.py own [--win N] [--d N] [--pad N] [--xw X --xe X --y0 Y --y1 Y]
       tl1_r41.py cut [--layers metal,metal1] [--step N] [--y0 Y] [--y1 Y]
       tl1_r41.py row Y [--layers metal,metal1,acid1b] [--x0 X] [--x1 X] [--step N] [--ch r|g|b|m|rg]
       tl1_r41.py step [--layers metal,metal1] [--y0 Y] [--y1 Y]
       tl1_r41.py body [--x0 X --x1 X --y0 Y --y1 Y] [--at "DX,DY DX,DY ..."]

The stretch is y 7889-7945 of the thin metal x 2690-2703 (`?M 2697,7889 y7945` in trace/tl1.txt until this run),
which carries `rst_ma` south from the pad (2697,7780). Its two edge lines stand at x 2686 and x 2709 in chip 2's
metal shot and at x 2687 and x 2708 in chip 1's on plain stretches (y 7806-7864, y 7948-7982). Under it lies the tie
box of the load of `tla`'s inverter that makes `clk_tl` (ring x 2697-2722, y 7905-7935, `B 2698,7906:2722,7935` in
trace/tla.txt): the box is WIDER than the metal on its east side, so the metal's east edge line lies in the box's
centre and its west edge line 11 px west of the box, over field.

Copies of the build (offsets from ours; tools/findcell.py 2690 7856 2780 7940 --orient 0,m0,180,m180 --layer acid
--over 2697, each placed on the box's east part with tools/dbus_localmatch.py 2710 7898 2748 7942 DX DY 8 metal):
  ours   0,0
  lc2    3059,1040    `lc2`'s, under its thin metal x 5749-5763, which lies over the box as ours does (firm metal)
  wl     8829,-413    `wl`'s, NO metal over it
  bl0    2,6789       `bl0`'s, NO metal over it
  eofa   7940,8653    `eof`'s at (10649,16572), NO metal over it
  eofb   9197,-5185   `eof`'s at (11906,2735), NO metal over it

pair   tools/eof_edgepair.py on the stretch at one copy (default ours), the pair of lines moved with it.
own    per row and metal shot, which lines are found (tools/eof_edgepair.py's test) at ours, in the clean shot at
       ours (no metal there: a line it finds lies under the metal) and in the same metal shot at each uncovered copy
       (what the box's own lines give at that place). A line counts as the metal's OWN on a row where it is found at
       ours and at none of the controls on that side. One string per place: B both, W west only, E east only, '.'
       neither; then the string of own lines and the counts. --pad rows of plain metal at each end (default 4).
       With --xw, --xe, --y0, --y1 it reads another thin metal on other rows (the cell `tl1_ub`'s own, lines at
       x 2557 and x 2579, over the cell's two west boxes at this file's three places): the only control is then
       the clean shot on the same rows, and a line counts as the metal's own where the clean shot has none.
cut    per row, the box's bright centre in a metal shot: the peak between master x 2696 and x 2716, and where the
       brightness falls half way to the darkest sample on each side (inside master x 2684-2726), at ours and at
       every copy. Where a metal's edge line lies in the centre, the bright interior ends at that line; at an
       uncovered copy it runs on to the box's own east line.
row    one row through all the copies, one line per copy: brightness (--ch m, the mean of R, G, B; one channel; or rg, red minus green)
       every --step px (default 2) from master x --x0 to --x1 (default 2676-2730).

step   per row (default y 7906-7940, the box's rows), the west flank of whatever is dark west of the box's centre:
       the x where the brightness falls half way from the ground west of the metal's place to the darkest sample
       in master x 2680-2700, at ours and at every copy. Under the metal the fall stands at the metal's west edge
       (as on a plain stretch: --y0 7950 --y1 7980), at an uncovered copy at the box's own west ring. It is what
       chip 1's metal shot shows of the west edge where the body is dark and the pair test finds no line.

body   per row, whether a metal's bright body is seen between x --x0 and --x1 (default 2560-2576, the body of the
       cell `tl1_ub`'s own thin metal) at each place of --at (default the cell's three places in this file): the
       brightest red across the width with its green, in each chip, marked Y where it is metal's yellow (red 176
       or more and green 128 or more: open poly and an uncovered box's centre reach the red, not the green).
       Read an uncovered box's centre with the same command as the control (for instance the four open copies of
       the tie box above: --x0 2700 --x1 2716 --y0 7914 --y1 7932 --at "8829,-413 2,6789 7940,8653 9197,-5185").

Each sample is a mean of 3 rows; `pair` and `own` smooth 3 px along x as tools/eof_edgepair.py does, `cut` and
`row` do not. The tool classes nothing: what it prints is read against the controls (tracing guide, trap 27).
"""
import os, sys, subprocess
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from eof_edgepair import find, F                                # noqa: E402

XW, XE, Y0, Y1 = 2686, 2709, 7889, 7945
COPIES = [('ours', 0, 0), ('lc2', 3059, 1040), ('wl', 8829, -413), ('bl0', 2, 6789), ('eofa', 7940, 8653),
          ('eofb', 9197, -5185)]
OPEN = ['wl', 'bl0', 'eofa', 'eofb']
OFF = {n: (dx, dy) for n, dx, dy in COPIES}


def load(layer):
    return np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')


def opt(rest, name, default, conv=int):
    if name in rest:
        i = rest.index(name)
        v = conv(rest[i + 1])
        del rest[i:i + 2]
        return v
    return default


def lines(img, dx, dy, y, win, d, xw=XW, xe=XE):
    x0 = xw - 14
    blk = np.array(img[y + dy - 1:y + dy + 2, x0 + dx:xe + dx + 15, :3]).astype(np.float32).mean(axis=2).mean(axis=0)
    p = np.convolve(blk, np.ones(3) / 3, mode='same')
    return find(p, x0, xw, win, d), find(p, x0, xe, win, d)


def own(rest):
    global OPEN
    win = opt(rest, '--win', 3); d = opt(rest, '--d', 6.0, float); pad = opt(rest, '--pad', 4)
    xw = opt(rest, '--xw', XW); xe = opt(rest, '--xe', XE)
    y0 = opt(rest, '--y0', Y0); y1 = opt(rest, '--y1', Y1)
    cp = opt(rest, '--copies', None, str)
    other = OPEN == ['wl', 'bl0', 'eofa', 'eofb'] and (cp is not None or (xw, xe, y0, y1) != (XW, XE, Y0, Y1))
    if other:
        OPEN = []                                                 # another metal: the copies above are not its controls
    ys = list(range(y0 - pad, y1 + pad + 1))
    clean = load('acid1b')
    print('lines expected at x %d and x %d, rows y %d-%d, window +-%d, depth >= %g' % (xw, xe, ys[0], ys[-1], win, d))
    for layer in ('metal', 'metal1'):
        img = load(layer)
        rows = {}
        for n in ['ours', 'clean'] + OPEN + ([] if other else ['lc2']):
            dx, dy = OFF.get(n, (0, 0))
            src = clean if n == 'clean' else img
            rows[n] = [lines(src, dx, dy, y, win, d, xw, xe) for y in ys]

        def s(n):
            return ''.join('B' if (w and e) else 'W' if w else 'E' if e else '.' for w, e in rows[n])
        ow = [bool(rows['ours'][i][0]) and not any(rows[c][i][0] for c in ['clean'] + OPEN) for i in range(len(ys))]
        oe = [bool(rows['ours'][i][1]) and not any(rows[c][i][1] for c in ['clean'] + OPEN) for i in range(len(ys))]
        so = ''.join('B' if (a and b) else 'W' if a else 'E' if b else '.' for a, b in zip(ow, oe))
        print('== %s (first row y %d)' % (layer, ys[0]))
        for n in ['ours', 'clean'] + OPEN + ([] if other else ['lc2']):
            print('  %-6s %s' % (n, s(n)))
        print('  %-6s %s' % ('OWN', so))

        def run(t, chars):
            best = cur = 0
            for c in t:
                cur = cur + 1 if c in chars else 0
                best = max(best, cur)
            return best
        print('  own lines on %d rows: both %d, west only %d, east only %d, neither %d; west own on %d rows, east own on %d; '
              'longest run without an own west line %d, without an own east line %d, with neither %d' %
              (len(ys), so.count('B'), so.count('W'), so.count('E'), so.count('.'), sum(ow), sum(oe),
               run(so, 'E.'), run(so, 'W.'), run(so, '.')))
        for c in ['clean'] + OPEN:
            t = s(c)
            print('  %-6s rows with a west line %d, with an east line %d' % (c, t.count('B') + t.count('W'), t.count('B') + t.count('E')))


def cut(rest):
    layers = opt(rest, '--layers', 'metal,metal1', str).split(',')
    step = opt(rest, '--step', 2); y0 = opt(rest, '--y0', 7912); y1 = opt(rest, '--y1', 7934)
    X0, X1, CW, CE = 2684, 2726, 2696, 2716

    def edges(img, dx, dy, y):
        r = np.asarray(img[y + dy - 1:y + dy + 2, X0 + dx:X1 + dx + 1, :3], dtype=float).mean(axis=2).mean(axis=0)
        k = CW - X0 + int(np.argmax(r[CW - X0:CE - X0 + 1]))
        pk = r[k]
        lw = r[:k + 1].min(); le = r[k:].min()
        hw, he = (pk + lw) / 2, (pk + le) / 2
        j = k
        while j > 0 and r[j - 1] >= hw:
            j -= 1
        xw = X0 + j - ((r[j] - hw) / (r[j] - r[j - 1]) if j > 0 and r[j] != r[j - 1] else 0)
        j = k
        while j < len(r) - 1 and r[j + 1] >= he:
            j += 1
        xe = X0 + j + ((r[j] - he) / (r[j] - r[j + 1]) if j < len(r) - 1 and r[j] != r[j + 1] else 0)
        return X0 + k, xw, xe, pk, lw, le

    for layer in layers:
        img = load(layer)
        print('== %s: per row, the bright centre between master x %d and x %d: peak x, west and east half-height x, peak, '
              'darkest west, darkest east' % (layer, CW, CE))
        print('      y   ' + ''.join('%-34s' % n for n, _, _ in COPIES))
        for y in range(y0, y1 + 1, step):
            print('  %5d   %s' % (y, ''.join('%4d %6.1f %6.1f %3d %3d %3d    ' % edges(img, dx, dy, y) for _, dx, dy in COPIES)))


def row(rest):
    y = int(rest.pop(0))
    layers = opt(rest, '--layers', 'metal,metal1,acid1b', str).split(',')
    x0 = opt(rest, '--x0', 2676); x1 = opt(rest, '--x1', 2730); step = opt(rest, '--step', 2)
    ch = opt(rest, '--ch', 'm', str)
    xs = list(range(x0, x1 + 1, step))
    for layer in layers:
        img = load(layer)
        print('== %s, master row y %d, %s' % (layer, y, {'m': 'mean of R, G, B', 'r': 'red', 'g': 'green', 'b': 'blue', 'rg': 'red minus green'}[ch]))
        print('  %-6s' % 'x' + ''.join('%5d' % x for x in xs))
        for n, dx, dy in COPIES:
            blk = np.asarray(img[y + dy - 1:y + dy + 2, x0 + dx:x1 + dx + 1, :3], dtype=float).mean(axis=0)
            v = blk.mean(axis=1) if ch == 'm' else blk[:, 0] - blk[:, 1] if ch == 'rg' else blk[:, 'rgb'.index(ch)]
            print('  %-6s' % n + ''.join('%5.0f' % v[x - x0] for x in xs))


def step(rest):
    layers = opt(rest, '--layers', 'metal,metal1', str).split(',')
    y0 = opt(rest, '--y0', 7906); y1 = opt(rest, '--y1', 7940)
    X0, XA, XB = 2668, 2680, 2700

    def half(img, dx, dy, y):
        r = np.asarray(img[y + dy - 1:y + dy + 2, X0 + dx:XB + dx + 1, :3], dtype=float).mean(axis=2).mean(axis=0)
        top = r[:XA - X0 - 2].mean()
        lo = r[XA - X0:].min()
        h = (top + lo) / 2
        j = XA - X0 - 2
        while j < len(r) - 1 and r[j] >= h:
            j += 1
        return X0 + j - ((h - r[j]) / (r[j - 1] - r[j]) if r[j - 1] != r[j] else 0), top, lo

    for layer in layers:
        img = load(layer)
        print('== %s: per row, where the brightness falls half way from the ground west of the metal (mean of master x %d-%d) '
              'to the darkest sample in x %d-%d: x, ground, darkest' % (layer, X0, XA - 3, XA, XB))
        print('      y   ' + ''.join('%-18s' % n for n, _, _ in COPIES))
        col = {n: [] for n, _, _ in COPIES}
        for y in range(y0, y1 + 1):
            out = []
            for n, dx, dy in COPIES:
                x, top, lo = half(img, dx, dy, y)
                col[n].append(x)
                out.append('%6.1f %3d %3d    ' % (x, top, lo))
            print('  %5d   %s' % (y, ''.join(out)))
        print('  median  ' + ''.join('%6.1f            ' % np.median(col[n]) for n, _, _ in COPIES))
        print('  range   ' + ''.join('%6.1f-%-6.1f     ' % (min(col[n]), max(col[n])) for n, _, _ in COPIES))


def body(rest):
    x0 = opt(rest, '--x0', 2560); x1 = opt(rest, '--x1', 2576)
    y0 = opt(rest, '--y0', 4523); y1 = opt(rest, '--y1', 4570)
    at = opt(rest, '--at', '0,0 0,-608 0,1345', str)
    places = [tuple(int(v) for v in t.split(',')) for t in at.split()]
    imgs = [load('metal'), load('metal1')]
    print('per row, the brightest 3x3 mean of red between x %d and x %d (at each place moved by its offset) with the green '
          'of the same sample, chip 2 then chip 1; Y = metal\'s yellow (red 176 or more and green 128 or more) in that chip' % (x0, x1))
    print('      y   ' + ''.join('%-26s' % ('at %+d,%+d' % pl) for pl in places))
    cnt = [[0, 0] for _ in places]
    for y in range(y0, y1 + 1):
        out = []
        for k, (dx, dy) in enumerate(places):
            t = ''
            for c, img in enumerate(imgs):
                blk = np.asarray(img[y + dy - 1:y + dy + 2, x0 + dx - 1:x1 + dx + 2, :3], dtype=float).mean(axis=0)
                m = np.stack([np.convolve(blk[:, ch], np.ones(3) / 3, mode='valid') for ch in range(3)], axis=1)
                i = int(np.argmax(m[:, 0]))
                ok = m[i, 0] >= 176 and m[i, 1] >= 128
                cnt[k][c] += ok
                t += '%3d/%3d%s  ' % (m[i, 0], m[i, 1], 'Y' if ok else '.')
            out.append('%-26s' % t)
        print('  %5d   %s' % (y, ''.join(out)))
    print('  yellow  ' + ''.join('%-26s' % ('%d and %d of %d rows' % (c[0], c[1], y1 - y0 + 1)) for c in cnt))


def pair(rest):
    name = rest.pop(0) if rest and not rest[0].startswith('-') else 'ours'
    dx, dy = OFF[name]
    cmd = [sys.executable, os.path.join(ROOT, 'tools', 'eof_edgepair.py'), str(XW + dx), str(XE + dx), str(Y0 + dy), str(Y1 + dy)] + rest
    print('%s: offset %d,%d' % (name, dx, dy))
    sys.stdout.flush()
    subprocess.call(cmd)


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('pair', 'own', 'cut', 'row', 'step', 'body'):
        sys.exit(__doc__)
    {'pair': pair, 'own': own, 'cut': cut, 'row': row, 'step': step, 'body': body}[sys.argv[1]](sys.argv[2:])
