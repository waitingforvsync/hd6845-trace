#!/usr/bin/env python3
"""The bright body of a vertical rail, row by row, in both metal shots (rdp3 run 4, R11).

usage: .venv/bin/python tools/rdp3_rails.py Y0 Y1 STEP X [X ...] [--thr 165] [--half 50] [--rows]

For each centre X: at every STEP rows from Y0 to Y1 the longest run of red > --thr (mean of 5 rows) within
--half px of X, in chip 2's and chip 1's metal shot. Prints the median west and east end of the runs that are
at least 38 px long (rows where an edge underneath cuts the body are left out), and how many rows gave one;
--rows prints every row. The body ends about 4 px inside each edge line's centre: a rail whose body is
14368-14413 is metal from about 14364 to 14417.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def body(arr, y, xc, half, thr):
    r = np.asarray(arr[y - 2:y + 3, xc - half:xc + half, 0]).astype(float).mean(0)
    best, s = (0, 0), None
    for i, v in enumerate(list(r > thr) + [False]):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s > best[1] - best[0]:
                best = (s, i)
            s = None
    return xc - half + best[0], xc - half + best[1] - 1


def main():
    a = sys.argv[1:]
    thr = float(a.pop(a.index('--thr') + 1)) if '--thr' in a else 165
    half = int(a.pop(a.index('--half') + 1)) if '--half' in a else 50
    for f in ('--thr', '--half'):
        if f in a:
            a.remove(f)
    rows = '--rows' in a
    if rows:
        a.remove('--rows')
    y0, y1, st = map(int, a[:3])
    shots = [np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1')]
    for xc in map(int, a[3:]):
        out = []
        for arr in shots:
            runs = [body(arr, y, xc, half, thr) for y in range(y0, y1 + 1, st)]
            good = [r for r in runs if r[1] - r[0] + 1 >= 38]
            out.append((runs, good))
        msg = []
        for name, (runs, good) in zip(('chip 2', 'chip 1'), out):
            if good:
                w = int(np.median([g[0] for g in good])); e = int(np.median([g[1] for g in good]))
                msg.append(f"{name}: body {w}-{e} (centre {(w + e) / 2:.0f}, {e - w + 1} px; {len(good)} of {len(runs)} rows)")
            else:
                msg.append(f"{name}: no row with a body of 38 px")
        print(f"x {xc}: " + '   '.join(msg))
        if rows:
            for i, y in enumerate(range(y0, y1 + 1, st)):
                print(f"    y {y}: {out[0][0][i]}  {out[1][0][i]}")


if __name__ == '__main__':
    main()
