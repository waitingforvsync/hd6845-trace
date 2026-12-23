#!/usr/bin/env python3
"""Trap 16 by measurement: each pad of a trace file against every drawn metal that passes it (R11).

usage: .venv/bin/python tools/rdp3_r11.py [--file rdp3] [--r 34] [--box X0,Y0,X1,Y1] [--only LINE,LINE]
                                          [--placed FILE] [--raw]
       (run without TRACE: all files loaded)

tools/sel_padpass.py lists the contacts of a file that a metal of another drawn item passes within --r px
without touching. This takes the same list and, for each pair, reads both metal shots along the straight
line from the pad's centre to the nearest point of the passing metal and 12 px on into it (1 px steps, each
sample the mean of 3 px across the line), and prints the line as runs of classes:

    M  metal        red > 177 and green > 128 (the follower's test)
    d  dark         red < 120: a pad's ring, a metal's edge line, an edge underneath
    o  open poly    not dark, green < 0.8 red and blue < 62 (orange)
    g  ground       anything else (plain ground, or a dim stretch: read it with tools/px.py)

A pad and a passing metal that are two metals show, from the pad outward: the ring (d), ground or open
poly (g/o), the other metal's edge line (d), the other metal (M). A metal that is joined to the pad shows
one dark run (the ring where a line arrives, 10-17 px) or none. Verdict per chip: `gap N` = the longest run
of g/o between the first and the last dark sample, `nm N` = all samples that are not metal between the
pad's bright centre and the passing metal's body. `sep` = gap of 3 or more, or nm of 22 or more, in both
chips; anything else prints `LOOK`: a place for tools/px.py and a view, not a finding.

--box     only contacts whose centre lies in the box (default: every contact the file's own lines place)
--placed  count a contact by the file that places it (`rdp2` with --file rdp3 gives rdp3's cells as rdp2
          places them); default: the file named by --file
--only    only contacts from these source lines of the file (cell contacts: the line inside the cell)
--raw     also print the red values of both chips, sample by sample
"""
import argparse
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
from shapely.ops import nearest_points

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cls(rgb):
    r, g, b = rgb
    if r > 177 and g > 128:
        return 'M'
    if r < 120:
        return 'd'
    if g < 0.8 * r and b < 62:
        return 'o'
    return 'g'


def runs(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append((s[i], j - i))
        i = j
    return out


def measure(s):
    """gap (longest g/o run between the first and last dark sample) and nm (non-metal samples between
    the first and the last metal sample)."""
    ds = [i for i, ch in enumerate(s) if ch == 'd']
    gap = 0
    if ds:
        for ch, n in runs(s[ds[0]:ds[-1] + 1]):
            if ch in 'go':
                gap = max(gap, n)
    ms = [i for i, ch in enumerate(s) if ch == 'M']
    nm = sum(1 for ch in s[ms[0]:ms[-1] + 1] if ch != 'M') if ms else len(s)
    return gap, nm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', default='rdp3')
    ap.add_argument('--placed', default=None)
    ap.add_argument('--r', type=float, default=34)
    ap.add_argument('--box', default=None)
    ap.add_argument('--only', default=None)
    ap.add_argument('--raw', action='store_true')
    a = ap.parse_args()
    box = list(map(float, a.box.split(','))) if a.box else None
    only = set(a.only.split(',')) if a.only else None
    placed = (a.placed or a.file) + '.txt'
    shots = {n: np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1')}
    tr = tracelib.load()
    metals = [it for it in tr.items if it.layer == 'M']
    n = look = 0
    for c in tr.items:
        src = str(c.src)
        if c.layer != 'C' or a.file + '.txt' not in src:
            continue
        if placed not in src.split(' <- ')[0]:
            continue
        line = src.split(a.file + '.txt:')[-1].split()[0]
        if only and line not in only:
            continue
        ctr = c.geom.centroid
        if box and not (box[0] <= ctr.x <= box[2] and box[1] <= ctr.y <= box[3]):
            continue
        on = [m for m in metals if m.geom.intersects(c.geom)]
        near = [m for m in metals if m not in on and m.geom.distance(c.geom) <= a.r
                and not any(m.geom.intersects(o.geom) for o in on)]
        for m in near:
            p = nearest_points(ctr, m.geom)[1]
            dx, dy = p.x - ctr.x, p.y - ctr.y
            ln = (dx * dx + dy * dy) ** 0.5
            if ln < 1:
                continue
            ux, uy = dx / ln, dy / ln
            res = []
            for name, arr in shots.items():
                s, raw = '', []
                for t in range(0, int(ln) + 13):
                    x, y = ctr.x + ux * t, ctr.y + uy * t
                    v = np.zeros(3)
                    for k in (-1, 0, 1):
                        xx, yy = int(round(x - uy * k)), int(round(y + ux * k))
                        v += arr[yy, xx, :3]
                    v /= 3
                    s += cls(v)
                    raw.append(int(v[0]))
                gap, nm = measure(s)
                res.append((name, s, gap, nm, raw))
            sep = all(g >= 3 or nm >= 22 for _, _, g, nm, _ in res)
            n += 1
            look += not sep
            d = 'E' if ux > 0.7 else 'W' if ux < -0.7 else 'S' if uy > 0.7 else 'N' if uy < -0.7 else 'diag'
            print(f"{round(ctr.x)},{round(ctr.y)} l.{line} -> {str(m.src).replace('trace/', '')} "
                  f"{m.geom.distance(c.geom):.0f} px {d}  " +
                  '  '.join(f"{nm_}: {' '.join(ch + str(k) for ch, k in runs(s))} (gap {g}, nm {q})"
                            for nm_, s, g, q, _ in res) + ('  sep' if sep else '  LOOK'))
            if a.raw:
                for nm_, _, _, _, raw in res:
                    print(f"      {nm_:6s} " + ' '.join(map(str, raw)))
    print(f"{n} pad/metal pairs, {look} to look at")


if __name__ == '__main__':
    main()
