#!/usr/bin/env python3
"""tools/eof_edgepair.py over the six uncertain stretches of `bc2_e15343`'s thin metal in `bc4`, and over
the same rows of the other copies of what lies under it (`bc4` run 12; re-read items R12 and R41, AMB-065).

usage: bc4_r12_m.py [--only A,B,...] [--at NAME] [--pad N] [--xw N] [--xe N] [options passed on to eof_edgepair.py]
       bc4_r12_m.py --own [--at bc2] [--only A,B,...] [--pad N] [--xw N] [--xe N] [--win N] [--d N]

The thin metal x 9547-9559 runs south from `bc2`'s port (9551,16370) to its end pad (9554,17518). Its two
edge lines stand at x 9543 and x 9565 on plain stretches (y 16510-16590, 16900-16980, 17060-17150). The
stretches are the six `?M` of `trace/bc4.txt` (run 2), named here by what lies under each:
  A  y 16381-16420   the tie box of `eof_w16562`'s load (inverter u1; T1)
  B  y 16447-16491   the second latch's inverter's output box and its finger (T2)
  C  y 16598-16640   the tie box of the latch's upper load (T3; `tl1_ua`'s build)
  D  y 16709-16749   the tie box of the latch's lower load (T4; `tl1_ub`'s build)
  E  y 16835-16881   the lower node's diffusion and the gate row y 16850-16869 that begins under the metal
  F  y 16987-17028   the tie box of `eof_w17000`'s load (inverter u2; T5; u1's build)
Each is run with --pad rows (default 4) of the metal at each end.

--at NAME reads the same rows at another copy of the build (the pair of lines moved with it):
  ours   (default)
  bc2    `bc2`'s pair, 608 px north, under the same metal (B-E: the pair's cells only)
  tl1    `tl1`'s master pair, moved by (-6857,-12103), under thin metal W (B-E)
  tl1n, tl1s   `tl1`'s copies 608 px north and 1345 px south of its master, under W (B-E)
  lat4   the fourth latch, the mirror image in the open: x' = 19329 - x, y' = y + 130 (no metal: the control
         for what the boxes' own lines give; A's rows there are T11, the uncovered copy of u1's build, and F,
         which is u1's build 607 px south, is read at T11 too: y' = y - 477)
  tl3a, tl3b   `tl3`'s latches A and B, `tl1`'s pair moved by (1041,-1128) and (1041,478), in the open (B-E)
For a mirrored copy the west and the east line swap; the x printed are the copy's own.

--own  which rows have a line that is the metal's OWN. For each stretch and each metal shot it runs the test at
ours, the same test on the clean shot at ours (no metal there: a line it finds is what lies under the metal),
and the same shot at lat4 (the build with no metal over it, row for row, the sides swapped). A line of a metal
shot counts as the metal's own on a row where neither control has a line on that side of that row or of the row
above or below. Per row it prints one character per shot: B both lines are the metal's own, W the west one
only, E the east one only, b/w/e the same lines found but not shown to be the metal's own (a control has one
there too), '.' no line found. Then the longest run of rows with no line of the metal's own, and of rows with
no line at all. --win N is eof_edgepair.py's window (default 3 px each way): with `--xw 9543 --xe 9564 --win 1`
a line counts only at x 9542-9544 or x 9563-9565, which leaves out a box's own line 3 px inside the metal's
(stretch B: the box's lines stand at x 9545-9546 and x 9567-9568 where no metal covers the build).
--d N is the least depth of a line of the METAL shots (default 6, eof_edgepair.py's; the controls stay at 6):
on rows that are dark right across (a horizontal edge of what lies beneath) the test still finds "lines" 7-18
deep, which are not evidence (review round 13: y 16716-16723, 16842-16845 and 16870-16873 in chip 2), and
`--d 20` drops them. A third line, `either`, marks the rows on which either metal shot has a line of the
metal's own, and gives the longest run of rows on which neither has.
Limits (review round 13): the figures move with the window and with the places (1 px either way, or --win 3,
gives runs of 12-26 rows in one chip or the other), so they are read chip by chip beside the row strings; and
at C chip 2's lines on the box's centre rows (y 16608-16628) stand at the box's own places (x 9540 and x 9563;
a pair moved by -2 px fits 14 of 21 rows, the metal's place 2), though the test counts its east line as the
metal's: there chip 2 does not show the metal.
It decides nothing: the rows of a long run are read in views and in the stripped shots.

The calls the notes cite ("Run 12"):
  bc4_r12_m.py --own                              the summary of the three below, row by row
  bc4_r12_m.py                                    both metal shots, with the row strings
  bc4_r12_m.py --layers acid1b                    the clean shot: which lines belong to what lies under the metal
  bc4_r12_m.py --brief --shifts="-8,-5,5,8"       the pair moved sideways
  bc4_r12_m.py --at lat4 --brief                  the uncovered copy, chip by chip
Run it as the other tools: tools/t.sh bc4 bc4_r12_m.py ...
"""
import os, re, subprocess, sys

XW, XE = 9543, 9565
STRETCHES = [('A', 16381, 16420), ('B', 16447, 16491), ('C', 16598, 16640), ('D', 16709, 16749),
             ('E', 16835, 16881), ('F', 16987, 17028)]
# name: (dx, dy, mirror axis sum or None, stretches that have a copy there)
COPIES = {
    'ours': (0, 0, None, 'ABCDEF'),
    'bc2': (0, -608, None, 'BCDE'),
    'tl1': (-6857, -12103, None, 'BCDE'),
    'tl1n': (-6857, -12103 - 608, None, 'BCDE'),
    'tl1s': (-6857, -12103 + 1345, None, 'BCDE'),
    'lat4': (0, 130, 19329, 'ABCDEF'),
    'tl3a': (-6857 + 1041, -12103 - 1128, None, 'BCDE'),
    'tl3b': (-6857 + 1041, -12103 + 478, None, 'BCDE'),
}


def main():
    args = sys.argv[1:]
    xw, xe, pad, only, at, own, win, dep = XW, XE, 4, None, 'ours', False, 3, 6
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
        elif args[i] == '--own':
            own = True; i += 1
        elif args[i] == '--win' and '--own' in args:
            win = int(args[i + 1]); i += 2
        elif args[i] == '--d' and '--own' in args:
            dep = int(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    if at not in COPIES:
        sys.exit('unknown copy %r: one of %s' % (at, ', '.join(COPIES)))
    dx, dy, axis, has = COPIES[at]
    if axis is None:
        cw, ce = xw + dx, xe + dx
    else:
        cw, ce = axis - xe + dx, axis - xw + dx
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    if own:
        return own_lines(tool, xw, xe, pad, only, win, at, dep)
    for name, y0, y1 in STRETCHES:
        if only and name not in only:
            continue
        if name not in has:
            print('== %s: no copy at %s' % (name, at), flush=True)
            continue
        if name == 'F' and at == 'lat4':
            dy = -477
        print('== %s  y %d-%d  at %s: lines x %d, %d, rows y %d-%d' % (name, y0, y1, at, cw, ce, y0 - pad + dy, y1 + pad + dy),
              flush=True)
        subprocess.run([sys.executable, tool, str(cw), str(ce), str(y0 - pad + dy), str(y1 + pad + dy)] + rest)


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


def own_lines(tool, xw, xe, pad, only, win, at='ours', dep=6):
    axis = COPIES['lat4'][2]
    if at not in ('ours', 'bc2'):
        sys.exit('--own reads ours or --at bc2 (the same metal over the same build 608 px north)')
    base = COPIES[at][1]
    for name, y0, y1 in STRETCHES:
        if only and name not in only:
            continue
        if name not in COPIES[at][3]:
            continue
        a, b = y0 - pad + base, y1 + pad + base
        dy = (-477 if name == 'F' else 130) - base
        clean = rows_of(tool, xw, xe, a, b, 'acid1b', win)
        print('== %s  y %d-%d at %s (rows y %d-%d; uncovered copy: rows y %d-%d, lines x %d, %d)'
              % (name, y0 + base, y1 + base, at, a, b, a + dy, b + dy, axis - xe, axis - xw))
        either = None
        for layer in ('metal', 'metal1'):
            ours = rows_of(tool, xw, xe, a, b, layer, win, dep)
            open_ = rows_of(tool, axis - xe, axis - xw, a + dy, b + dy, layer, win)
            s, noown, noline = '', [], []
            for y in range(a, b + 1):
                w, e = ours.get(y, (False, False))
                cw = ce = False
                for yy in (y - 1, y, y + 1):
                    c = clean.get(yy, (False, False))
                    o = open_.get(yy + dy, (False, False))      # mirrored: its east line is our west one
                    cw = cw or c[0] or o[1]
                    ce = ce or c[1] or o[0]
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


if __name__ == '__main__':
    main()
