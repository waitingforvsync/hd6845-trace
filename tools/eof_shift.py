#!/usr/bin/env python3
"""Print lines of a trace file with every coordinate moved by DX, DY: a flat copy of a unit that is not a @cell.

usage: eof_shift.py FILE L0 L1 DX DY [--mx X]     lines L0..L1 (1-based, inclusive) of FILE
       --mx X   mirror first about the vertical line x = X (x -> 2X - x), then move

Shape lines only (M, P, D, C, B and their ? forms): N lines, comments and directives are dropped, and each line's
trailing comment is dropped too (its coordinates would be the master's). Tokens moved: `x,y`, `x,y:x,y`, `xN`,
`yN`; `w=`, `s=` and `[`, `]` are kept. A mirrored rectangle is written with its corners in order again.

The copy is a draft: every part of it is checked against the photos at its own place before it is used
(tracing guide, section 6, step 0: a copy can differ from its master by one contact).
"""
import re, sys
a = sys.argv[1:]
mx = None
if '--mx' in a:
    i = a.index('--mx'); mx = float(a[i + 1]); del a[i:i + 2]
f, l0, l1, dx, dy = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4])
def X(v):
    v = float(v)
    if mx is not None: v = 2 * mx - v
    v += dx
    return str(int(round(v)))
def Y(v): return str(int(round(float(v) + dy)))
def pt(m): return X(m.group(1)) + ',' + Y(m.group(2))
for ln in open(f).read().split('\n')[l0 - 1:l1]:
    body = ln.split('#')[0].rstrip()
    if not re.match(r'^\??[MPDCB] ', body): continue
    out = []
    for t in body.split():
        if re.fullmatch(r'-?\d+,-?\d+:-?\d+,-?\d+', t):
            p, q = t.split(':'); (x0, y0), (x1, y1) = p.split(','), q.split(',')
            xa, xb = sorted((int(X(x0)), int(X(x1)))); ya, yb = sorted((int(Y(y0)), int(Y(y1))))
            out.append(f'{xa},{ya}:{xb},{yb}')
        elif re.fullmatch(r'-?\d+,-?\d+', t): out.append(re.sub(r'(-?\d+),(-?\d+)', pt, t))
        elif re.fullmatch(r'x-?\d+', t): out.append('x' + X(t[1:]))
        elif re.fullmatch(r'y-?\d+', t): out.append('y' + Y(t[1:]))
        else: out.append(t)
    print(' '.join(out))
