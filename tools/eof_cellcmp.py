#!/usr/bin/env python3
"""Compare one place of cdp2's latch cell in the seven slices of its row C, as numbers.

usage: .venv/bin/python tools/eof_cellcmp.py     (from the repository's root; reads cache/*.npy)

The place is the long contact of track c on the slice's output (trace/cdp2.txt, cell cdp2_lat:
C 9508,6222 s=14x40; in row C at y + 1476 and x - 1171, -781, -391, 0, 390, 781, 1171). Each slice is first
aligned to slice 4 by the chip-2 metal shot (the shift of best correlation of a 121 x 121 patch, within 7 px).
Then, for each of the five shots: the mean of R, G and B, the spread of R, the mean of R - G and the least R
inside the 15 x 41 box, and the mean R of two 7 px flanks 14 px either side; and slice 1's distance from the
mean of slices 2-7 in their standard deviations. Last, the column profile through the box for both metal
shots and R - G of the clean shot.

Why: eof run 123 found that track c of slice 1 carries a through line (from the pad of the R2 match to the
HSYNC latch's set input), so its contact to the slice's output cannot be there; the question was whether the
photos show slice 1 different from the other six. They do not (2026-12-07: one of 35 values at +2.3, the rest
within 1.8). It says nothing about whether the feature is a contact in any slice.
"""
import numpy as np, sys
names = ['metal', 'metal1', 'acid1b', 'acid', 'acid1']
A = {n: np.load(f'cache/{n}.npy', mmap_mode='r') for n in names}
offs = [-1171, -781, -391, 0, 390, 781, 1171]
cx0, cy = 9508, 6222 + 1476
def patch(n, cx, cy, hw, hh):
    return np.asarray(A[n][cy - hh:cy + hh + 1, cx - hw:cx + hw + 1, :3], float)
ref = patch('metal', cx0, cy, 60, 60)[:, :, 0]
shifts = []
for o in offs:
    best = None
    for dx in range(-7, 8):
        for dy in range(-7, 8):
            p = patch('metal', cx0 + o + dx, cy + dy, 60, 60)[:, :, 0]
            c = np.corrcoef(ref.ravel(), p.ravel())[0, 1]
            if best is None or c > best[0]:
                best = (c, dx, dy)
    shifts.append(best)
print('shift of each slice against s4 (corr, dx, dy):', ' '.join(f"s{i+1}:{c:.2f},{dx},{dy}" for i, (c, dx, dy) in enumerate(shifts)))
hw, hh = 7, 20
for n in names:
    print(n)
    rows = []
    for i, o in enumerate(offs):
        _, dx, dy = shifts[i]
        p = patch(n, cx0 + o + dx, cy + dy, hw, hh)
        fl = np.concatenate([patch(n, cx0 + o + dx - 14, cy + dy, 3, hh), patch(n, cx0 + o + dx + 14, cy + dy, 3, hh)], axis=1)
        r, g, b = p[:, :, 0], p[:, :, 1], p[:, :, 2]
        rows.append((r.mean(), g.mean(), b.mean(), r.std(), (r - g).mean(), r.min(), fl[:, :, 0].mean()))
    rows = np.array(rows)
    for i, v in enumerate(rows):
        print(f"  s{i+1}: R {v[0]:5.1f} G {v[1]:5.1f} B {v[2]:5.1f}  sdR {v[3]:4.1f}  R-G {v[4]:5.1f}  minR {v[5]:5.1f}  flankR {v[6]:5.1f}")
    oth = rows[1:]
    z = (rows[0] - oth.mean(axis=0)) / (oth.std(axis=0) + 1e-6)
    print('  s1 against s2-s7, in their standard deviations:', ' '.join(f"{x:+.1f}" for x in z))
# column profile through the box centre, R of both metal shots and R-G of the clean shot, per slice
for n, f in (('metal', lambda p: p[:, :, 0]), ('metal1', lambda p: p[:, :, 0]), ('acid1b', lambda p: p[:, :, 0] - p[:, :, 1])):
    print(n, 'column through the box, mean of 9 px across, y', cy - 44, 'to', cy + 44, 'step 4')
    for i, o in enumerate(offs):
        _, dx, dy = shifts[i]
        p = f(patch(n, cx0 + o + dx, cy + dy, 4, 44)).mean(axis=1)
        print(f"  s{i+1}: " + ' '.join(f"{int(p[k:k+4].mean()):3d}" for k in range(0, 88, 4)))
