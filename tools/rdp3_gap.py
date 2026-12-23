#!/usr/bin/env python3
"""Is the latch cell's strap bridged to the thin track beside it at any copy? (rdp3 run 4; R11, R80)

usage: .venv/bin/python tools/rdp3_gap.py [--placed rdp3] [--a 18 --b 17]      (no TRACE: all files)

In rdp1's row of R7 one latch (r7_b0) has a bridge of metal from its strap to the track that the cell
carries beside it (tracing guide, trap 11, R80). For every copy of cell rdp3_lat that the file --placed
places: the gap between the cell's metal of line --a (the strap, rdp3.txt:18) and of line --b (the track,
rdp3.txt:17), over the rows the two share. A bridge is a run of rows on which EVERY column of the gap is
metal. Per copy and chip it prints the brightest complete crossing: the highest, over the rows, of the
darkest red in the gap (3-row means, 4 px left out beside each drawn metal), and the row it is on; metal
is over about 177, an edge line under 120, ground and poly in between. A copy with a bridge would print
177 or more in both chips.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    placed = a[a.index('--placed') + 1] if '--placed' in a else 'rdp3'
    la = a[a.index('--a') + 1] if '--a' in a else '18'
    lb = a[a.index('--b') + 1] if '--b' in a else '17'
    shots = [np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1')]
    tr = tracelib.load()
    A, B = {}, {}
    for it in tr.items:
        s = str(it.src)
        if it.layer != 'M' or not s.startswith('trace/%s.txt' % placed):
            continue
        inst = s.split(' <- ')[0] if ' <- ' in s else 'trace/rdp3.txt:12 (the master)'
        if ' <- ' not in s and placed != 'rdp3':
            continue
        if s.endswith('rdp3.txt:' + la):
            A[inst] = it.geom.bounds
        if s.endswith('rdp3.txt:' + lb):
            B[inst] = it.geom.bounds
    worst = 0
    for inst in sorted(A, key=lambda k: int(k.split(':')[1].split()[0])):
        if inst not in B:
            continue
        sa, sb = A[inst], B[inst]
        x0, x1 = (sa[2], sb[0]) if sb[0] > sa[2] else (sb[2], sa[0])
        y0, y1 = max(sa[1], sb[1]), min(sa[3], sb[3])
        xs = slice(int(x0) + 4, int(x1) - 3)
        res = []
        for arr in shots:
            v = np.asarray(arr[int(y0):int(y1), xs, 0]).astype(float)
            v = (v[:-2] + v[1:-1] + v[2:]) / 3
            m = v.min(1)
            i = int(m.argmax())
            res.append((int(m[i]), int(y0) + 1 + i))
        worst = max(worst, min(r[0] for r in res))
        print(f"{inst.replace('trace/', '')}: gap x {int(x0) + 4}-{int(x1) - 4}, y {int(y0)}-{int(y1)}: brightest complete "
              f"crossing chip 2 {res[0][0]} (y {res[0][1]}), chip 1 {res[1][0]} (y {res[1][1]})")
    print(f"{len(A)} copies; highest value reached in both chips at one copy: {worst}")


if __name__ == '__main__':
    main()
