#!/usr/bin/env python3
"""cdp1, re-read item R74: the big channel's six stepped lines, which tools/rdp3_r74.py leaves out (text).

usage: cdp1_r74.py segs                    the twelve straight stretches, each through tools/rdp3_r74.py --row
       cdp1_r74.py stair [X0 X1 STEP]      the staircase x 9423-9580 cut down every STEP px (default 9396 9612 6)
       cdp1_r74.py cut X Y0 Y1             one such cut anywhere: the poly rows found down column X

tools/rdp3_r74.py takes a row from the bounds of its trace item, so a line drawn as one path with a
diagonal in it (six of the big channel's fourteen: they step down one track between the VCC rail
x 9375-9425 and the VSS rail x 9551-9603) is not in its list. `segs` gives it each straight stretch
as a row of its own (its --row mode: placed by the two edge lines in both metal shots under every
metal of 38 px or more).

`stair` and `cut` find the poly rows down a column (5 px wide) by colour, as runs of 8 px or more:
  in the open      by chip 2's metal shot: poly is orange-brown (red 120 or more, 38 or more over
                   green, blue under 70: 134-170 / 87-127 / 44-64 here); bare ground is plain (red
                   19-35 over green, blue 73-89) and an edge line dark;
  under a metal    by the clean shot: poly is salmon (green 30 or more over blue, red 185 or more),
                   field pink (blue about equal to green).
A column counts as under a metal when more than 0.4 of it is metal's yellow in chip 2 (red 176 and
green 128 or more). Printed per column: the centre and (height) of each poly row found, and `m`
where the column was read under metal. A line on a diagonal is one row at each column, its centre
moving down and its height about 1.4 times the line's width.

It reads columns only: it says which track a line is on at each x, not what the line meets at its ends.
"""
import os
import subprocess
import sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.pop('TRACE', None)
import tracelib

# the six stepped lines: name, (y west, x0, x1), (y east, x0, x1); the diagonal lies between the two
SEGS = [
    ('db_b3 (slice 2, row C)', (4850, 9247, 9537), (4893, 9580, 10850)),
    ('db_b4 (slice 1)', (4893, 8857, 9512), (4937, 9555, 10850)),
    ('db_b5 (slice 0, row A)', (4937, 8509, 9487), (4981, 9530, 10850)),
    ('hsw_eq_r3', (4981, 8340, 9462), (5024, 9505, 10850)),
    ('db_b6', (5024, 8340, 9444), (5068, 9487, 10850)),
    ('db_b7 (slice 2, row A)', (5068, 9290, 9423), (5110, 9466, 10850)),
]


def load(n):
    return np.load(os.path.join(tracelib.ROOT, 'cache', n), mmap_mode='r')


def rows_at(m2, ac, x, y0, y1):
    """Poly rows down column x by colour: runs of 8 px or more. Returns (centre, height, 'm' or ' ')."""
    c2 = np.asarray(m2[y0:y1 + 1, x - 2:x + 3, :3], dtype=float).mean(axis=1)
    ca = np.asarray(ac[y0:y1 + 1, x - 2:x + 3, :3], dtype=float).mean(axis=1)
    under = ((c2[:, 0] >= 176) & (c2[:, 1] >= 128)).mean() > 0.4
    if under:
        poly = (ca[:, 1] - ca[:, 2] >= 30) & (ca[:, 0] >= 185)
    else:
        poly = (c2[:, 0] >= 120) & (c2[:, 0] - c2[:, 1] >= 38) & (c2[:, 2] < 70)
    out = []
    i = 0
    n = len(poly)
    while i < n:
        if not poly[i]:
            i += 1
            continue
        j = i
        while j < n and (poly[j] or (j + 1 < n and poly[j + 1])):
            j += 1
        if j - i >= 8:
            out.append((y0 + (i + j - 1) // 2, j - i, 'm' if under else ' '))
        i = j
    return out


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('segs', 'stair', 'cut'):
        print(__doc__)
        return 1
    if a[0] == 'segs':
        tool = os.path.join(HERE, 'rdp3_r74.py')
        for name, w, e in SEGS:
            for side, (y, x0, x1) in (('west', w), ('east', e)):
                r = subprocess.run([sys.executable, tool, '--row', str(y), str(x0), str(x1)],
                                   capture_output=True, text=True)
                lines = [l for l in r.stdout.splitlines() if l.strip().startswith('metal x')]
                flags = sum(1 for l in lines if 'STEP' in l)
                print(f'{name}: {side} stretch y {y}, x {x0}-{x1}: {len(lines)} crossings, STEP {flags}')
                for l in lines:
                    print('  ' + l.strip())
        return 0
    m2 = load('metal.npy')
    ac = load('acid1b.npy')
    if a[0] == 'cut':
        x, y0, y1 = int(a[1]), int(a[2]), int(a[3])
        print(x, ' '.join(f'{c}{u}({h})' for c, h, u in rows_at(m2, ac, x, y0, y1)))
        return 0
    x0, x1, st = (int(v) for v in a[1:4]) if len(a) >= 4 else (9396, 9612, 6)
    print('   x   poly rows found down the column, y 4830-5130: centre, m = read under metal, (height)')
    for x in range(x0, x1 + 1, st):
        print(f'{x:5d}  ' + ' '.join(f'{c}{u}({h})' for c, h, u in rows_at(m2, ac, x, 4830, 5130)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
