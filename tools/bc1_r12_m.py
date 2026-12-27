#!/usr/bin/env python3
"""tools/eof_edgepair.py over the three uncertain stretches of `bc1_dec00_n`'s thin metal in `bc1`'s region, and
over the same rows of the other copies of what lies under each (`bc1` run 8; re-read items R12 and R41; `bc1`'s
Ambiguity 7, `eof`'s Ambiguity 359). `tools/bc4_r12_m.py` with this metal's stretches and copies.

usage: bc1_r12_m.py [--only U,V,X] [--at NAME] [--pad N] [--xw N] [--xe N] [options passed on to eof_edgepair.py]
       bc1_r12_m.py --own [--ctl NAME] [--only U,V,X] [--pad N] [--xw N] [--xe N] [--win N] [--d N] [--cshift N]

The thin metal (body x 8637-8650) runs down column B's east side from its pad (8642,14910) to the pad
(8643,17560). Its two edge lines stand at x 8633 and x 8654 on plain stretches (y 15065-15150, 15320-15360).
The stretches are the `?M` of `trace/bc1.txt` (U) and of `trace/eof.txt` (V, X), each over a load's tie box as
wide as the metal:
  U  y 14969-15025   inverter U's tie box (`B 8626,14974:8649,15008`)
  V  y 15157-15198   unit V's tie box (`B 8620,15158:8651,15193`; the tie of gate K2's load in `lc2_ff`)
  X  y 15445-15492   inverter X's tie box (`B 8626,15452:8649,15486`; U's build 478 px south)
Each is run with --pad rows (default 4) of the metal at each end.

--at NAME reads the same rows at another copy of the build (the pair of lines moved with it):
  ours   (default)
  U, X:  twin   the other of the two (U's rows at X, X's at U: the same metal over the same build)
         lc1m   `lc1`'s copy under a thin metal of its own (-2669,-7265 from U)
         lc1o   `lc1`'s copy in the open (-3756,-7309 from U)
         colA   column A's copy in the open (-1043,427 from U)
  V:     lc3    `lc3`'s placing `e4` of `lc2_ff`, in the open (-3582,-5531)
         lc2    `lc2`'s placing `e`, in the open (-3582,-6311); chip 1's clean shot is bright over it
                though no metal covers it (`bc1` run 7)
(X's box is U's moved by (1,478): the boxes as drawn, and the centre's rows in both metal shots, review round 9.
tools/findcell.py fits the whole cell at (1,476), and the north ring's line does stand 476 px lower; the rows of X
are read at the copies 478 px from U's.)

--own  which rows have a line that is the metal's OWN (`tools/bc4_r12_m.py`'s test). For each stretch and each
metal shot it runs the test at ours, the same test on the clean shot at ours (no metal there: a line it finds
is what lies under the metal), and the same metal shot at the uncovered copy (--ctl: default lc1o for U and X,
lc3 for V; `--ctl colA`, `--ctl lc2` for the other). A line of a metal shot counts as the metal's own on a row
where neither control has a line on that side of that row or of the row above or below. Per row one character
per shot: B both lines are the metal's own, W the west one only, E the east one only, b/w/e the same lines
found but not shown to be the metal's own, '.' no line found. Then the longest run of rows with no line of the
metal's own, and of rows with no line at all; `either` marks the rows on which either metal shot has one.
--win N is eof_edgepair.py's window (default 3 px each way); --d N the least depth of a line of the METAL
shots (default 6; the controls stay at 6: rows dark right across give "lines" 7-18 deep, `--d 20` drops them);
--cshift N moves the uncovered copy's pair by N px (its registration against ours is not exact).

--cut [--layers metal,metal1] [--step N]  the box's bright interior, row by row, at ours and at every copy of the
stretch: for each row (the mean of 3 rows of brightness) the brightest sample between x 8632 and x 8646
(master x), then the x on its west and on its east where the brightness falls to half way between that peak
and the darkest sample on that side inside x 8614-8664; then the peak and the two darkest. Where the metal's
edge line lies inside a box's interior, the interior is cut short on that side against the uncovered copies
(tracing guide, trap 27 (b)). On rows with no bright centre (a ring's bar) the numbers mean nothing: read
the peak beside them. With --flank: the outer flank of the dark band east of the centre instead (from the
darkest sample between the peak and x 8656 east to the brightest of the next 8 px, the x half way up): where
the metal's east edge line lies on a box's east ring, the band's outer flank stands where the line's own flank
stands on the plain rows north and south, east of where the uncovered copies have their ring's.
It decides nothing: the rows of a long run are read in views and in the stripped shots.
Run it as the other tools: tools/t.sh bc1 bc1_r12_m.py ...
"""
import os, re, subprocess, sys

XW, XE = 8633, 8654
STRETCHES = [('U', 14969, 15025), ('V', 15157, 15198), ('X', 15445, 15492)]
COPIES = {
    'U': {'ours': (0, 0), 'twin': (1, 478), 'lc1m': (-2669, -7265), 'lc1o': (-3756, -7309), 'colA': (-1043, 427)},
    'X': {'ours': (0, 0), 'twin': (-1, -478), 'lc1m': (-2670, -7743), 'lc1o': (-3757, -7787), 'colA': (-1044, -51)},
    'V': {'ours': (0, 0), 'lc3': (-3582, -5531), 'lc2': (-3582, -6311)},
}
CTL = {'U': 'lc1o', 'X': 'lc1o', 'V': 'lc3'}


def main():
    args = sys.argv[1:]
    xw, xe, pad, only, at, own, win, dep, ctl, csh = XW, XE, 4, None, 'ours', False, 3, 6, None, 0
    rest = []
    i = 0
    while i < len(args):
        if args[i] == '--xw':
            xw = int(args[i + 1]); i += 2
        elif args[i] == '--xe':
            xe = int(args[i + 1]); i += 2
        elif args[i] == '--pad':
            pad = int(args[i + 1]); i += 2
        elif args[i] == '--only':
            only = args[i + 1].split(','); i += 2
        elif args[i] == '--at':
            at = args[i + 1]; i += 2
        elif args[i] == '--ctl':
            ctl = args[i + 1]; i += 2
        elif args[i] == '--cshift':
            csh = int(args[i + 1]); i += 2
        elif args[i] == '--own':
            own = True; i += 1
        elif args[i] == '--win' and '--own' in args:
            win = int(args[i + 1]); i += 2
        elif args[i] == '--d' and '--own' in args:
            dep = int(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    if '--cut' in rest:
        return cut(only, [v for v in rest if v != '--cut'])
    if own:
        return own_lines(tool, xw, xe, pad, only, win, dep, ctl, csh)
    for name, y0, y1 in STRETCHES:
        if only and name not in only:
            continue
        if at not in COPIES[name]:
            print('== %s: no copy %s (one of %s)' % (name, at, ', '.join(COPIES[name])), flush=True)
            continue
        dx, dy = COPIES[name][at]
        print('== %s  y %d-%d  at %s: lines x %d, %d, rows y %d-%d' % (name, y0, y1, at, xw + dx, xe + dx, y0 - pad + dy, y1 + pad + dy),
              flush=True)
        subprocess.run([sys.executable, tool, str(xw + dx), str(xe + dx), str(y0 - pad + dy), str(y1 + pad + dy)] + rest)


def rows_of(tool, xw, xe, y0, y1, layer, win=3, dep=6):
    """{y: (west found, east found)} from eof_edgepair.py --rows, one layer."""
    out = subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0), str(y1), '--rows', '--layers', layer, '--win', str(win), '--d', str(dep)],
                         capture_output=True, text=True).stdout
    got = {}
    for m in re.finditer(r'^\s+(\d+)\s+W (\S+)\s+E (\S+)\s*$', out, re.M):
        got[int(m.group(1))] = (m.group(2) != '-', m.group(3) != '-')
    return got


def longest(flags):
    best = run = 0
    for f in flags:
        run = run + 1 if f else 0
        best = max(best, run)
    return best


def own_lines(tool, xw, xe, pad, only, win, dep, ctl, csh):
    for name, y0, y1 in STRETCHES:
        if only and name not in only:
            continue
        c = ctl if ctl in COPIES[name] else CTL[name]
        dx, dy = COPIES[name][c]
        a, b = y0 - pad, y1 + pad
        clean = rows_of(tool, xw, xe, a, b, 'acid1b', win)
        print('== %s  y %d-%d (rows y %d-%d; uncovered copy %s: rows y %d-%d, lines x %d, %d)'
              % (name, y0, y1, a, b, c, a + dy, b + dy, xw + dx + csh, xe + dx + csh))
        either = None
        for layer in ('metal', 'metal1'):
            ours = rows_of(tool, xw, xe, a, b, layer, win, dep)
            open_ = rows_of(tool, xw + dx + csh, xe + dx + csh, a + dy, b + dy, layer, win)
            s, noown, noline = '', [], []
            for y in range(a, b + 1):
                w, e = ours.get(y, (False, False))
                cw = ce = False
                for yy in (y - 1, y, y + 1):
                    k = clean.get(yy, (False, False))
                    o = open_.get(yy + dy, (False, False))
                    cw = cw or k[0] or o[0]
                    ce = ce or k[1] or o[1]
                ow, oe = w and not cw, e and not ce
                if ow and oe:
                    ch = 'B'
                elif ow:
                    ch = 'W'
                elif oe:
                    ch = 'E'
                elif w and e:
                    ch = 'b'
                elif w:
                    ch = 'w'
                elif e:
                    ch = 'e'
                else:
                    ch = '.'
                s += ch
                noown.append(not (ow or oe))
                noline.append(not (w or e))
            print('  %-6s %s' % (layer, s))
            print('         rows %d: a line of the metal\'s own on %d; longest run without one %d; longest run with no line %d'
                  % (len(s), len(s) - sum(noown), longest(noown), longest(noline)))
            either = noown if either is None else [x and y for x, y in zip(either, noown)]
        print('  either %s' % ''.join('.' if x else '+' for x in either))
        print('         rows %d: a line of the metal\'s own in either shot on %d; longest run without one %d'
              % (len(either), len(either) - sum(either), longest(either)))


def cut(only, rest):
    """--cut: the bright interior of each box, row by row, at ours and at each copy (see the docstring)."""
    import numpy as np
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    layers = ['metal', 'metal1']
    step = 2
    fl = False
    i = 0
    while i < len(rest):
        if rest[i] == '--layers':
            layers = rest[i + 1].split(','); i += 2
        elif rest[i] == '--step':
            step = int(rest[i + 1]); i += 2
        elif rest[i] == '--flank':
            fl = True; i += 1
        else:
            sys.exit('--cut takes --layers, --step and --flank')
    F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy'}
    X0, X1, CW, CE = 8614, 8664, 8632, 8646      # the window, and where the centre's peak is looked for

    def edges(img, dx, dy, y, flank=False):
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
        # the outer flank of the east band: from the darkest sample between the centre's peak and x 8656 east to the
        # brightest of the next 8 px; the x half way up
        m = k + int(np.argmin(r[k:8656 - X0 + 1]))
        t = m + int(np.argmax(r[m:m + 9]))
        hf = (r[m] + r[t]) / 2
        j = m
        while j < t and r[j + 1] < hf:
            j += 1
        xf = X0 + j + ((hf - r[j]) / (r[j + 1] - r[j]) if j < t and r[j + 1] != r[j] else 0)
        if flank:
            return xf, r[m], r[t]
        return xw, xe, pk, lw, le

    for name, y0, y1 in STRETCHES:
        if only and name not in only:
            continue
        names = list(COPIES[name])
        for layer in layers:
            img = np.load(os.path.join(root, 'cache', F[layer]), mmap_mode='r')
            if fl:
                print('== %s  %s: per row, the outer (east) flank of the east band: its half-height x (master x), the band\'s darkest, the brightest within 8 px east of it' % (name, layer))
                print('      y   ' + '  '.join('%-15s' % n for n in names))
            else:
                print('== %s  %s: per row, the bright centre between x %d and x %d: its west and east half-height x (master x), peak, the darkest west and east of it' % (name, layer, CW, CE))
                print('      y   ' + '   '.join('%-26s' % n for n in names))
            for y in range(y0 - 4, y1 + 5, step):
                out = []
                for n in names:
                    dx, dy = COPIES[name][n]
                    if fl:
                        out.append('%6.1f %3d %3d ' % edges(img, dx, dy, y, True))
                    else:
                        out.append('%6.1f %6.1f %3d %3d %3d    ' % edges(img, dx, dy, y))
                print('  %5d   %s' % (y, ''.join(out)))


if __name__ == '__main__':
    main()
