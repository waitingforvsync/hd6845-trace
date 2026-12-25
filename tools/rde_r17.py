#!/usr/bin/env python3
"""Where a thin vertical metal's bright body lies, row by row, and what the clean shot has under it (text).

usage: rde_r17.py XC Y0 Y1 [--half N] [--thr N] [--step N] [--rows]

Written for re-read item R17 in `rde` (the follower's metal test, median red > 177 and green > 128 on
the centre line, reports "no metal" for 60-100 px at a time on thin lines that are there). For every
row from Y0 to Y1 (a mean of 3 rows) and each metal shot it takes the samples from XC-half to XC+half
(default half 12) and finds the longest run with red over --thr (default 150): the bright body, with
its west and east x. In the clean shot (acid1b) it reads the mean colour of XC-3..XC+3.

It prints, for stretches of rows that share a class:
  full      both shots have a body of 9 px or more
  half      at least one shot has a body of 4-8 px and neither is 'none' in both (the line lies half
            over a lengthwise edge of something beneath: tracing guide, traps 19, 27)
  one       only one shot has a body of 4 px or more
  none      neither shot has a body of 4 px (an edge bar if short; to be looked at if 14 px or more)
with the median west and east x of the body in each shot, and the clean shot's colour on the centre
line over the stretch as min..max of red minus green and the count of rows that are green (green over
red: a contact's hole, or open ground where no metal was) or khaki (open field: red minus green under
20 with red under 175 and blue under 115).
--rows prints every row instead.

What it is evidence of: a body, however narrow, that keeps its x through a stretch where the centre-line
test fails, with the clean shot protected (no green, no khaki) all along, is the metal. It does not
find contacts (tools/eof_greenw.py, tools/textmap.py) and it does not see an arm leaving the line.
It reads cache/metal.npy, cache/metal1.npy and cache/acid1b.npy (the frames tools/px.py reads).
"""
import argparse
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}   # as tools/px.py names them


def load(name):
    return np.load(os.path.join(ROOT, 'cache', F[name]), mmap_mode='r')


def body(red, thr):
    """Longest run over thr: (start index, length)."""
    best = (0, 0)
    start = None
    for i, v in enumerate(list(red) + [0]):
        if v > thr and start is None:
            start = i
        elif v <= thr and start is not None:
            if i - start > best[1]:
                best = (start, i - start)
            start = None
    return best


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('xc', type=int)
    ap.add_argument('y0', type=int)
    ap.add_argument('y1', type=int)
    ap.add_argument('--half', type=int, default=12)
    ap.add_argument('--thr', type=int, default=150)
    ap.add_argument('--step', type=int, default=1)
    ap.add_argument('--rows', action='store_true')
    a = ap.parse_args()

    shots = {n: load(n) for n in ('metal', 'metal1', 'acid1b')}
    x0, x1 = a.xc - a.half, a.xc + a.half + 1
    rows = []
    for y in range(a.y0, a.y1 + 1, a.step):
        rec = {'y': y}
        for n in ('metal', 'metal1'):
            red = shots[n][y - 1:y + 2, x0:x1, 0].astype(float).mean(axis=0)
            s, ln = body(red, a.thr)
            rec[n] = (x0 + s, x0 + s + ln - 1, ln) if ln else (0, 0, 0)
        c = shots['acid1b'][y - 1:y + 2, a.xc - 3:a.xc + 4, :3].astype(float).mean(axis=(0, 1))
        rec['c'] = c
        l2, l1 = rec['metal'][2], rec['metal1'][2]
        if l2 >= 9 and l1 >= 9:
            k = 'full'
        elif l2 >= 4 and l1 >= 4:
            k = 'half'
        elif l2 >= 4 or l1 >= 4:
            k = 'one'
        else:
            k = 'none'
        rec['k'] = k
        rows.append(rec)

    if a.rows:
        for r in rows:
            c = r['c']
            print(f"{r['y']:6d} {r['k']:5s} chip2 {r['metal'][0]:5d}-{r['metal'][1]:5d} ({r['metal'][2]:2d})  "
                  f"chip1 {r['metal1'][0]:5d}-{r['metal1'][1]:5d} ({r['metal1'][2]:2d})  "
                  f"clean {c[0]:3.0f}/{c[1]:3.0f}/{c[2]:3.0f}")
        return

    def flush(grp):
        if not grp:
            return
        k = grp[0]['k']
        out = f"y {grp[0]['y']:5d}-{grp[-1]['y']:5d} {len(grp) * a.step:4d} px  {k:5s}"
        for n, lab in (('metal', 'chip2'), ('metal1', 'chip1')):
            w = [r[n][0] for r in grp if r[n][2]]
            e = [r[n][1] for r in grp if r[n][2]]
            out += f"  {lab} {int(np.median(w)):5d}-{int(np.median(e)):5d}" if w else f"  {lab}     -      "
        rg = [r['c'][0] - r['c'][1] for r in grp]
        green = sum(1 for v in rg if v < 0)
        khaki = sum(1 for r in grp if 0 <= r['c'][0] - r['c'][1] < 20 and r['c'][0] < 175 and r['c'][2] < 115)
        out += f"  clean r-g {min(rg):4.0f}..{max(rg):3.0f}  green {green}  khaki {khaki}"
        print(out)

    grp = []
    for r in rows:
        if grp and r['k'] != grp[0]['k']:
            flush(grp)
            grp = []
        grp.append(r)
    flush(grp)
    n = len(rows)
    for k in ('full', 'half', 'one', 'none'):
        print(f"{k}: {sum(1 for r in rows if r['k'] == k)} of {n} rows")
    full = [r for r in rows if r['k'] == 'full']
    if full:
        # where the line is, for checking a drawn centre line (tracing guide, trap 41: a test run 4 px
        # or more off the body tests the wrong pixels)
        out = "body on the full rows (median west-east):"
        for nme, lab in (('metal', 'chip2'), ('metal1', 'chip1')):
            out += f"  {lab} {int(np.median([r[nme][0] for r in full]))}-{int(np.median([r[nme][1] for r in full]))}"
        print(out)


if __name__ == '__main__':
    main()
