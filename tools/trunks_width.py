#!/usr/bin/env python3
"""The width of one straight metal along its length, in both metal shots (text): pads, arms, gaps.

usage: trunks_width.py v X Y0 Y1 [--half 34] [--more 6] [--len 5] [--all]
       trunks_width.py h Y X0 X1 [--half 34] [--more 6] [--len 5] [--all]

For a vertical metal centred near x = X (or a horizontal one near y = Y) and every pixel along it, in each of
chip 2's and chip 1's metal shot (cache/metal.npy, cache/metal1.npy): the run of pixels across the wire that
pass the follower's metal test (red > 177 and green > 128, median of 3 px along the wire) and contains the
centre, or lies nearest to it within 6 px. It prints the usual edges of that run in each chip (medians, as
offsets from X or Y), and then every stretch of --len px or more where

  WIDE   the run reaches --more px or more beyond a usual edge in BOTH chips on the same side (an arm
         leaving the body, a corner, a step, a second metal touching); with the furthest reach in each chip;
  wide2 / wide1   the same in chip 2 or chip 1 alone (--all only: bright bare ground, a blot's rim);
  NONE   neither chip has a run (the ring of a contact, an edge underneath, a break): 8 px or more.

What it showed on ck_out's bottom and left-edge trunk (trunks run 5): a corner or a step of the metal is WIDE;
a contact pad in the line is NOT (its bright centre is no wider than the body): it is two NONEs of 15-20 px,
the ring's two sides, 10-30 px apart; a poly row crossing underneath is two NONEs of 8-12 px, its two edges.
So pads are told from crossings by the bars' length and then by the hole in the stripped shots
(tools/trunks_holes.py), and **an arm that leaves from a pad is not seen at all** (the ring lies between the
body and the arm: tla's arm west from the pad (2500,7910) gives no WIDE): look at every pad on a view.
Nor does it see a feature that darkens one half of the metal only (bl0's buried-contact box against the
left-edge trunk's east edge at y 14095-14134: the body's run still holds the centre; found by review round 4).
An aid for re-read item R4: every stretch it prints is still looked at, and a metal that fails the test
along its whole length (thin, dim, half over a poly column: tracing guide, trap 19) gives nothing but NONE.
Run from the repository's root.
"""
import sys
import numpy as np
a = sys.argv[1:]
def opt(n, d):
    if n in a:
        i = a.index(n); v = int(a[i + 1]); del a[i:i + 2]; return v
    return d
half = opt('--half', 34); more = opt('--more', 6); mlen = opt('--len', 5)
every = '--all' in a
if every: a.remove('--all')
if len(a) != 4:
    sys.exit(__doc__)
d, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
def strip(f):
    m = np.load(f, mmap_mode='r')
    if d == 'v':
        s = np.asarray(m[p0 - 1:p1 + 1, c - half:c + half + 1, :3], dtype=float)
    else:
        s = np.asarray(m[c - half:c + half + 1, p0 - 1:p1 + 1, :3], dtype=float).transpose(1, 0, 2)
    s = np.median(np.stack([s[:-2], s[1:-1], s[2:]]), axis=0)      # 3 px along the wire
    return (s[:, :, 0] > 177) & (s[:, :, 1] > 128)                 # [along, across]
def edges(t):
    lo = np.full(len(t), np.nan); hi = np.full(len(t), np.nan)
    for i, row in enumerate(t):
        j = half
        if not row[j]:
            near = [k for k in range(half - 6, half + 7) if row[k]]
            if not near:
                continue
            j = min(near, key=lambda k: abs(k - half))
        l = j
        while l > 0 and row[l - 1]: l -= 1
        h = j
        while h < len(row) - 1 and row[h + 1]: h += 1
        lo[i] = l - half; hi[i] = h - half
    return lo, hi
E = [edges(strip('cache/metal.npy')), edges(strip('cache/metal1.npy'))]
U = [(np.nanmedian(lo), np.nanmedian(hi)) for lo, hi in E]
print('usual edges: chip 2 %+d..%+d, chip 1 %+d..%+d (offsets from %s %d; the search goes %d px each way)'
      % (U[0][0], U[0][1], U[1][0], U[1][1], 'x' if d == 'v' else 'y', c, half))
def runs(mask, n):
    out = []; s = None
    for i, v in enumerate(list(mask) + [False]):
        if v and s is None: s = i
        elif not v and s is not None:
            if i - s >= n: out.append((s, i - 1))
            s = None
    return out
side = ('W', 'E') if d == 'v' else ('N', 'S')
def wide(k):
    lo, hi = E[k]
    return np.nan_to_num(lo, nan=0) <= U[k][0] - more, np.nan_to_num(hi, nan=0) >= U[k][1] + more
w2 = wide(0); w1 = wide(1)
out = []
for s in (0, 1):
    for r in runs(w2[s] & w1[s], mlen):
        sl = slice(r[0], r[1] + 1)
        reach = [np.nanmin(E[k][0][sl]) if s == 0 else np.nanmax(E[k][1][sl]) for k in (0, 1)]
        out.append((p0 + r[0], p0 + r[1], 'WIDE %s' % side[s], 'reach %+d chip 2, %+d chip 1' % tuple(reach)))
    if every:
        for k, nm, w, o in ((0, 'wide2', w2, w1), (1, 'wide1', w1, w2)):
            for r in runs(w[s] & ~o[s], max(mlen, 8)):
                sl = slice(r[0], r[1] + 1)
                reach = np.nanmin(E[k][0][sl]) if s == 0 else np.nanmax(E[k][1][sl])
                out.append((p0 + r[0], p0 + r[1], '%s %s' % (nm, side[s]), 'reach %+d' % reach))
for r in runs(np.isnan(E[0][0]) & np.isnan(E[1][0]), 8):
    out.append((p0 + r[0], p0 + r[1], 'NONE', '%d px' % (r[1] - r[0] + 1)))
for o in sorted(out):
    print('%6d-%6d  %-7s %s' % o)
print('%d stretches' % len(out))
