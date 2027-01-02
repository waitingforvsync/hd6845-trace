#!/usr/bin/env python3
"""Every contact on a thin vertical metal of a trace file: does the metal arrive from the north, the south, both? (R101)

usage: TRACE=cdp1 .venv/bin/python tools/cdp1_r101.py [--file NAME] [--reach N] [--region X0 Y0 X1 Y1] [--all] [--rows]

Re-read item R101: a metal that stops 10-30 px short of a pad, or two metals that meet end to end at one,
read as a line running onto or through the pad when the dark stretch beside the hole is only counted. For each
contact of trace/NAME.txt (default: the file TRACE names; its cells' copies included) on which a drawn metal
has a thin vertical arm (the metal covers the point 35 px north or south of the hole's centre and is not a
rail there: not also 20 px to both sides of that point), this prints

  x,y  src   N: drawn or -, chip 2 / chip 1 rows unseen   S: the same   verdict

using tools/rdp3_r6.py's row test (rowchars: the line's own pair of edge lines, the pad's pair, or the bright
body, row by row from the hole outward for REACH rows, default 50). "unseen" is the longest run of rows with
none of them (the two numbers before the brackets, chip 2 / chip 1); in brackets the same with the rows counted
too on which only one of the line's two edge lines is found. The line's two edge lines are measured, not taken
from the drawing: on the row 42 px from the hole on a side where an arm is drawn, the darkest column within 6 px
of each drawn edge in chip 2's metal shot (printed as `line XW XE`); the pad's pair likewise on the hole's own
row, from 2 px inside each line to 10 px outside it (`pad PW PE`).

Verdict: `ok` when every drawn arm is seen (under 6 rows running with nothing in at least one chip: a blot on
one chip hides a metal, a gap is bare in both) and every side without a drawn arm is bare (6 or more in both chips);
`LOOK` otherwise. A `LOOK` is a place to read on a view, not a finding: a poly row or a land's edge under the
arm adds rows without a pair (rdp3_r6.py's docstring), and on a side with no arm another wire's metal can pass
within the reach. By default only the distinct cases are listed once per cell copy; --rows prints the strings.
"""
import importlib.util
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import tracelib  # noqa: E402

spec = importlib.util.spec_from_file_location('r6', os.path.join(ROOT, 'tools', 'rdp3_r6.py'))
r6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r6)


def take(a, flag, n, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1:i + 1 + n]
        del a[i:i + 1 + n]
        return v if n > 1 else v[0]
    return default


def edge(y, xd):
    """darkest column within 6 px of the drawn edge xd on row y (chip 2, mean of 5 rows, red)"""
    x0 = int(round(xd)) - 6
    blk = np.array(r6.A['metal'][y - 2:y + 3, x0:x0 + 13, 0]).astype(np.float32).mean(axis=0)
    return x0 + int(blk.argmin())


def main():
    a = sys.argv[1:]
    name = take(a, '--file', 1, os.environ.get('TRACE', 'cdp1').split(',')[0])
    reach = int(take(a, '--reach', 1, 50))
    reg = take(a, '--region', 4, None)
    reg = [int(v) for v in reg] if reg else None
    rows = '--rows' in a
    from shapely.geometry import Point
    from shapely.strtree import STRtree
    tr = tracelib.load()
    metals = [it for it in tr.items if it.layer == 'M']
    tree = STRtree([m.geom for m in metals])
    n = look = 0
    for c in tr.items:
        if c.layer != 'C' or name + '.txt' not in str(c.src):
            continue
        cx, cy = (int(round(v)) for v in c.geom.centroid.coords[0])
        if reg and not (reg[0] <= cx <= reg[2] and reg[1] <= cy <= reg[3]):
            continue
        near = [metals[i] for i in tree.query(c.geom.buffer(60))]
        on = [m for m in near if m.geom.intersects(c.geom)]

        def cov(x, y, ms):
            p = Point(x, y)
            return [m for m in ms if m.geom.contains(p)]

        arms = {}
        for d, sy in (('N', -1), ('S', 1)):
            y = cy + 35 * sy
            ms = cov(cx, y, near)
            wide = cov(cx - 20, y, near) and cov(cx + 20, y, near)
            arms[d] = ms[0] if (ms and not wide) else None
            if ms and wide:
                arms[d] = 'rail'
        if 'rail' in arms.values() or not (arms['N'] or arms['S']):
            continue
        ref = arms['N'] or arms['S']
        sy = -1 if arms['N'] else 1
        yr = cy + 42 * sy
        # the drawn edges of the arm on the reference row
        band = ref.geom.intersection(Point(cx, yr).buffer(40)).bounds
        xs = [b for b in (band[0], band[2])]
        seg = ref.geom.intersection(__import__('shapely.geometry', fromlist=['box']).box(cx - 30, yr - 1, cx + 30, yr + 1))
        if seg.is_empty:
            continue
        xs = (seg.bounds[0], seg.bounds[2])
        xw, xe = edge(yr, xs[0]), edge(yr, xs[1])
        # the pad's own pair on the hole's row: the darkest column from 2 px inside each line to 10 px outside it
        pw, pe = edge(cy, xw - 4), edge(cy, xe + 4)
        res = {}
        for d, s in (('N', -1), ('S', 1)):
            ys = list(range(cy, cy + s * (reach + 1), s))
            st = {l: r6.rowchars(l, ys, xw, xe, pw, pe, 3) for l in r6.F}
            res[d] = (r6.longest(st['metal'], '.'), r6.longest(st['metal1'], '.'), st,
                      r6.longest(st['metal'], '.l'), r6.longest(st['metal1'], '.l'))
        ok = True
        for d in 'NS':
            u2, u1 = res[d][0], res[d][1]
            if arms[d]:
                ok = ok and min(u2, u1) < 6
            else:
                ok = ok and min(u2, u1) >= 6
        n += 1
        look += 0 if ok else 1
        print('%5d,%-5d %-30s line %d %d pad %d %d  N: %-5s %2d / %2d (%2d / %2d)  S: %-5s %2d / %2d (%2d / %2d)  %s' % (
            cx, cy, str(c.src)[-30:], xw, xe, pw, pe,
            'drawn' if arms['N'] else '-', res['N'][0], res['N'][1], res['N'][3], res['N'][4],
            'drawn' if arms['S'] else '-', res['S'][0], res['S'][1], res['S'][3], res['S'][4], 'ok' if ok else 'LOOK'))
        if rows:
            for d in 'NS':
                for l in ('metal', 'metal1', 'acid1b'):
                    print('        %s %-6s %s' % (d, l, res[d][2][l]))
    print('%d contacts on thin vertical metals, %d to look at' % (n, look))


if __name__ == '__main__':
    main()
