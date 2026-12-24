#!/usr/bin/env python3
"""Re-read item R11 for the output driver cell `outdrv` (trace/pads_out.txt): at every copy,
is each finger's end one metal with the supply metal beside it, or apart from it?

usage: TRACE=pads_out .venv/bin/python tools/pads_r11.py [--only TAG,TAG] [--cut NAME,NAME] [--quiet]

The cell's seven contact rows are each drawn as one long contact under one finger, and
tools/padjoin.py lists every one because a second metal item touches it: the supply band
(rows R1, R3), the finger bus (R2, R4, R6), the strap from R5 to R7. Trap 16's question at
each is whether the second metal is the finger's own metal or a different one passing at
minimum spacing. The cuts below (master coordinates, the master is MA3) run along each
finger across the place where the two meet or part, and along the strap; each copy's patch
is brought back into the master's orientation (tools/cellcheck.py's transform) and both
metal shots are read.

One character per 2 px along the cut:
  M  metal: some row of the band is metal yellow (3x3 mean, R > 185 and G > 140)
  g  bare ground: no row is metal, the band's median is light with blue of 65 or more
  p  open poly: no row is metal, the median is orange (R > 130, blue under 65)
  .  dark: an edge line, a contact's ring, dirt
A join reads M right through, with at most a few '.' where a ring or an edge underneath
crosses; two metals apart read M . g . M (or p for g where a poly lies in the gap). The
summary counts, for each cut and chip, the copies with a run of g or p of 4 px or more
(a gap) and those without. The verdict takes the two chips together, because dirt can hide
ground or metal but cannot make either: a gap holds at a copy when one chip shows g or p
for 4 px or more and neither reads as one metal; a join when one chip reads as one metal
(no run of g or p of 4 px, and no stretch without M longer than 12 px: a ring or an edge
bar underneath is 6-10 px). Limits: a gap wholly filled by two merged edge lines reads
'.' only and counts as no gap (look at those copies); bright specks in a gap read M for a
column; a copy placed more than about 10 px off moves a band off its finger.
"""
import argparse
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
from cellcheck import tmatrix, patch

CACHE = os.path.join(tracelib.ROOT, 'cache')

# name, 'row' (cut along x) or 'col' (along y), along0, along1, across0, across1, expected, what
CUTS = [
    ('E1', 'row', 1556, 1612, 3604, 3646, 'join', 'R1 into the vcc band'),
    ('E2', 'row', 1556, 1612, 3684, 3713, 'gap', 'R2 (pad) ends before the vcc band'),
    ('E3', 'row', 1556, 1612, 3755, 3797, 'join', 'R3 into the vcc band'),
    ('E4', 'row', 1556, 1612, 3838, 3868, 'gap', 'R4 (pad) ends before the vcc band'),
    ('E5', 'row', 1556, 1612, 3913, 3953, 'gap', 'R5 (vss) ends before the vcc band'),
    ('E7', 'row', 1536, 1612, 4066, 4136, 'gap', 'R7 (vss) ends before the vcc band'),
    ('S', 'col', 3940, 4076, 1505, 1560, 'join', 'the strap from R5 down to R7'),
    ('E6', 'row', 1430, 1500, 3996, 4030, 'gap', 'R6 (pad) ends before the strap'),
    ('W1', 'row', 924, 984, 3606, 3646, 'gap', 'the neck (pad) and R1 (vcc)'),
    ('W2', 'row', 776, 850, 3684, 3713, 'join', 'the finger bus into R2'),
    ('W3', 'row', 786, 850, 3757, 3797, 'gap', 'the finger bus (pad) and R3 (vcc)'),
    ('W4', 'row', 776, 850, 3838, 3868, 'join', 'the finger bus into R4'),
    ('W5', 'row', 786, 850, 3913, 3953, 'gap', 'the finger bus (pad) and R5 (vss)'),
    ('W6', 'row', 756, 850, 3996, 4030, 'join', 'the finger bus into R6'),
    ('B7', 'col', 4022, 4074, 753, 800, 'gap', 'the finger bus and R6 (pad) above R7 (vss)'),
]


def classify(p, kind):
    """p: patch (rows y, cols x, 3) in master orientation. One class per 2 px along the cut."""
    a = p.astype(np.float32)
    # 3x3 mean
    k = np.ones((3, 3), np.float32) / 9
    import cv2
    a = cv2.filter2D(a, -1, k)
    if kind == 'col':
        a = a.transpose(1, 0, 2)          # now axis 0 = across, axis 1 = along
    s = ''
    for i in range(0, a.shape[1] - 1, 2):
        col = a[:, i:i + 2].reshape(-1, 3)
        metal = (col[:, 0] > 185) & (col[:, 1] > 140)
        if metal.any():
            s += 'M'
            continue
        r, g, b = np.median(col, axis=0)
        if r <= 130:
            s += '.'
        elif b < 65:
            s += 'p'
        else:
            s += 'g'
    return s


def gap_run(s):
    best = cur = 0
    for ch in s:
        cur = cur + 1 if ch in 'gp' else 0
        best = max(best, cur)
    return best * 2


def nonmetal_run(s):
    best = cur = 0
    for ch in s:
        cur = cur + 1 if ch != 'M' else 0
        best = max(best, cur)
    return best * 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only')
    ap.add_argument('--cut')
    ap.add_argument('--quiet', action='store_true', help='the summary only')
    a = ap.parse_args()
    tr = tracelib.load()
    arrs = [np.load(os.path.join(CACHE, n), mmap_mode='r') for n in ('metal.npy', 'metal1.npy')]
    copies = [('ma3*', np.eye(3))]
    for name_, dx, dy, mx, my, tag, src, rot, o in tr.insts:
        if name_ == 'outdrv':
            copies.append((tag, tmatrix(mx, my, rot, o, dx, dy)))
    only = a.only.split(',') if a.only else None
    cuts = a.cut.split(',') if a.cut else None
    for name, kind, l0, l1, c0, c1, exp, what in CUTS:
        if cuts and name not in cuts:
            continue
        if kind == 'row':
            box = (l0, c0, l1, c1)
        else:
            box = (c0, l0, c1, l1)
        print(f'== {name}: {what}; expected: {exp}. {kind} cut, master {box[0]},{box[1]}:{box[2]},{box[3]}')
        ngap = [0, 0]
        odd = []
        bad = []
        n = 0
        for tag, T in copies:
            if only and tag.rstrip('*') not in only:
                continue
            n += 1
            ss = []
            for j, arr in enumerate(arrs):
                s = classify(patch(arr, T, *box), kind)
                ss.append(s)
                isgap = gap_run(s) >= 4
                ngap[j] += isgap
                if isgap != (exp == 'gap'):
                    odd.append(f'{tag}/chip{2 - j}')
            gap_seen = [gap_run(x) >= 4 for x in ss]
            join_seen = [gap_run(x) < 4 and nonmetal_run(x) <= 12 for x in ss]
            ok = (any(gap_seen) and not any(join_seen)) if exp == 'gap' else any(join_seen)
            if not ok:
                bad.append(tag)
            if not a.quiet:
                print(f'  {tag:8s} chip2 {ss[0]}  chip1 {ss[1]}{"" if ok else "   <-- look"}')
        print(f'  summary: gap (g or p for 4 px or more) at {ngap[0]} of {n} copies in chip 2, {ngap[1]} of {n} in chip 1;'
              f' one chip not as expected: {", ".join(odd) if odd else "none"}')
        print(f'  verdict: {exp} at {n - len(bad)} of {n} copies'
              f'{"" if not bad else "; to look at: " + ", ".join(bad)}')


if __name__ == '__main__':
    main()
