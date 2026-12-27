#!/usr/bin/env python3
"""The match strip's steps at every copy of the cells rdp3_mpd and rdp3_mpd1, in both metal shots (text).

usage: rdp3_r95.py copies [--file rdp1|rdp2|rdp3] [--verbose]
       rdp3_r95.py lines DX DY X0 X1 [STEP]
       rdp3_r95.py arm

Re-read item R95 (rdp3 run 7, 2026-12-27). A comparator's match line is a row-wide diffusion strip. Between two
cells it is 22-23 px tall (master y 11776-11799); inside a cell its top lies 11 px lower under the bus, T2 and c
tracks (the notch) and its lower edge is the pull-down gate's top arm (edge line at master y 11808); in the cell
that holds the line's load (rdp3_mpd1) it leaves the exit tab eastwards 12 px higher (y 11764-11787) and steps down
over the load's riser. The cells are placed in trace/rdp1.txt, rdp2.txt and rdp3.txt; this prints where each of
those steps lies at every copy, so that the cells' outlines can be drawn to all of them.

The measure is tools/rdp2_stripy.py's: at each column (a mean of 3 columns) the edge lines are the local minima of
brightness along y, in chip 2's and chip 1's metal shot. A column is classed by the lines it has, in master y:
  H  a line at 11776 (the strip's top between cells)      N  a line at 11787 (the top in the notch)
  R  a line at 11764 (the raised piece's top)
  b  a line at 11799 (the strip's bottom between cells)   a  a line at 11808 (the gate arm's top line)
each within 3 px. A step is placed where the classes change: the split of the scanned columns that leaves the
fewest columns on the wrong side (`x` is the first column of the eastern class; `n/m` the columns that agree).

copies: one line per copy and chip, x in the MASTER's coordinates (rdp3_mpd: the copy at dx 0, dy 0 in
  trace/rdp3.txt, slice s2 of R1's comparator; rdp3_mpd1 likewise, slice s1), so that the copies can be compared:
  rdp3_mpd   b>a  where the bottom line gives way to the arm's (the cell's wide part begins)
             H>N  the notch's west step        N>H  the notch's east step
             a>b  where the arm's line gives way to the bottom line (the cell's east edge)
  rdp3_mpd1  b>a, H>N as above; N>R the notch's east end at the exit tab (the raised piece's top begins);
             R>H  the raised piece's step down, east of the load
  and at the end the median and the range of each column over the copies, for each chip.
lines: the classes column by column for one copy (DX DY as in its @inst line; 0 0 for a master), master x X0..X1.
arm: the west end of rdp3_mpd1's gate arm, under the slice's ground rail, at each of its copies: the clean shot's
  R/G/B (a 5 x 5 mean) along the arm's centre line (master y 11820) every 4 px from master x 14148 to 14200, then
  `outline` the darkest sample west of the first salmon one (red 195 or more, green 40 or more over blue: poly
  under metal) and `poly from` that salmon sample's x. West of the outline the ground under the rail is pink (red
  far over green, blue about equal to green: field).

It says where lines are, not what the bands are. Run from the repository's root.
"""
import os
import re
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rdp2_stripy import minima, ROOT  # noqa: E402

Y = 11776          # the strip's top between cells, master
M2 = np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r')
M1 = np.load(os.path.join(ROOT, 'cache', 'metal1.npy'), mmap_mode='r')


def classes(img, x, dy):
    ys = [y - dy for y, _ in minima(img, x, Y + dy - 26, Y + dy + 48, 1, 14)]

    def has(t):
        return any(abs(y - t) <= 3 for y in ys)
    s = ''
    if has(Y - 12):
        s += 'R'
    if has(Y):
        s += 'H'
    if has(Y + 11):
        s += 'N'
    if has(Y + 23):
        s += 'b'
    if has(Y + 32):
        s += 'a'
    return s


def split(cols, west, east):
    """cols: [(x, classes)]; the x (first column of the eastern class) that fits best, and the fit."""
    w = [west(c) for _, c in cols]
    e = [east(c) for _, c in cols]
    best = None
    for i in range(len(cols) + 1):
        n = sum(w[:i]) + sum(e[i:])
        if best is None or n > best[0]:
            best = (n, i)
    n, i = best
    x = cols[i][0] if i < len(cols) else cols[-1][0] + 1
    return x, n, len(cols)


STEPS = {
    'rdp3_mpd': [
        ('b>a', 14562, 14612, lambda c: 'b' in c, lambda c: 'a' in c and 'b' not in c),
        ('H>N', 14596, 14640, lambda c: 'H' in c and 'N' not in c, lambda c: 'N' in c),
        ('N>H', 14786, 14836, lambda c: 'N' in c, lambda c: 'H' in c and 'N' not in c),
        ('a>b', 14816, 14860, lambda c: 'b' not in c, lambda c: 'b' in c),
    ],
    'rdp3_mpd1': [
        ('b>a', 14150, 14212, lambda c: 'b' in c, lambda c: 'a' in c and 'b' not in c),
        ('H>N', 14190, 14230, lambda c: 'H' in c and 'N' not in c, lambda c: 'N' in c),
        ('N>R', 14296, 14364, lambda c: 'N' in c and 'R' not in c, lambda c: 'R' in c),
        ('R>H', 14500, 14544, lambda c: 'R' in c, lambda c: 'H' in c and 'R' not in c),
    ],
}


def copies(only):
    out = []
    for f in ('rdp1', 'rdp2', 'rdp3'):
        if only and f != only:
            continue
        for line in open(os.path.join(ROOT, 'trace', f + '.txt')):
            m = re.match(r'@inst (rdp3_mpd1?) (-?\d+),(-?\d+) tag=(\S+)', line)
            if m:
                out.append((f, m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)))
            m = re.match(r'@cell (rdp3_mpd1?) tag=(\S+)', line)
            if m and f == 'rdp3':
                out.append((f, m.group(1), 0, 0, m.group(2)))
    return out


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('copies', 'lines', 'arm'):
        sys.exit(__doc__)
    if args[0] == 'lines':
        dx, dy, x0, x1 = map(int, args[1:5])
        step = int(args[5]) if len(args) > 5 else 2
        for x in range(x0, x1 + 1, step):
            print('x %d  chip 2: %-5s chip 1: %s' % (x, classes(M2, x + dx, dy), classes(M1, x + dx, dy)))
        return
    if args[0] == 'arm':
        cl = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
        for f, cell, dx, dy, tag in copies(None):
            if cell != 'rdp3_mpd1':
                continue
            row = []
            for x in range(14148, 14201, 4):
                c = cl[11820 + dy - 2:11820 + dy + 3, x + dx - 2:x + dx + 3, :3].astype(float).mean(axis=(0, 1))
                row.append((x, int(c[0]), int(c[1]), int(c[2])))
            sal = [i for i, (x, r, g, b) in enumerate(row) if r >= 195 and g - b >= 40]
            i = sal[0] if sal else len(row) - 1
            j = min(range(i + 1), key=lambda k: sum(row[k][1:])) if i else 0
            print('%-4s %-8s %s' % (f, tag, ' '.join('%d/%d/%d' % t[1:] for t in row)))
            print('              outline x %d, poly from x %d' % (row[j][0], row[i][0]))
        return
    only = args[args.index('--file') + 1] if '--file' in args else None
    verbose = '--verbose' in args
    acc = {}
    for f, cell, dx, dy, tag in copies(only):
        for name, img in (('chip 2', M2), ('chip 1', M1)):
            parts = []
            for label, x0, x1, west, east in STEPS[cell]:
                cols = [(x, classes(img, x + dx, dy)) for x in range(x0, x1 + 1, 2)]
                x, n, m = split(cols, west, east)
                parts.append('%s %d %d/%d' % (label, x, n, m))
                acc.setdefault((cell, label, name), []).append(x)
                if verbose:
                    print('    %s %s: %s' % (label, name, ' '.join('%d:%s' % t for t in cols)))
            print('%-4s %-9s %-9s dx %5d dy %5d  %s  %s' % (f, cell, tag, dx, dy, name, '   '.join(parts)))
    print()
    for (cell, label, name), xs in sorted(acc.items()):
        print('%-9s %s %s: median %d, range %d-%d, %d copies' % (cell, label, name, int(np.median(xs)), min(xs), max(xs), len(xs)))


if __name__ == '__main__':
    main()
