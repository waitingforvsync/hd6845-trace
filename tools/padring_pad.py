#!/usr/bin/env python3
"""The four edges of a bond pad's metal square, from cuts near its corners, as text.

usage: padring_pad.py X0 Y0 X1 Y1 [--inset N] [--win N] [--thr T]

X0 Y0 X1 Y1 is the square as guessed (to about 40 px). For each edge the tool makes two cuts
across it, N px (default 45) inside the square's two corners on that edge, where the bond
ball and its smear do not reach in most pads, and prints every dark stretch (red under T,
default 115, 3 px or more, 30 px at most) within --win px (default 45) of the guessed edge,
in chip 2's metal shot and in chip 1's: its ends, its centre, and the mean red of the 12 px
outside it and of the 12 px inside it (an edge of the pad's metal has bare ground outside,
red about 155, and metal inside, red about 200; a stretch with dark on one side is the ball).

A pad's edge is the stretch that both cuts of an edge and both chips agree on. The line of
the passivation opening lies about 30 px inside each edge and is printed too when the window
takes it in: it has metal on both sides. Written for `notes/blocks/padring.md` (run 3).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy'}


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def runs(red, thr):
    dark = red < thr
    out = []
    i = 0
    n = len(dark)
    while i < n:
        j = i
        while j + 1 < n and dark[j + 1] == dark[i]:
            j += 1
        if dark[i]:
            out.append((i, j))
        i = j + 1
    return out


def main():
    a = sys.argv[1:]
    inset = int(take(a, '--inset', 45))
    win = int(take(a, '--win', 45))
    thr = int(take(a, '--thr', 115))
    if len(a) != 4:
        sys.exit(__doc__)
    x0, y0, x1, y1 = map(int, a)
    A = {l: np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r') for l in F}
    # edge name, cut direction, the guessed edge, the two cut positions, which side is outside
    edges = [('west', 'row', x0, (y0 + inset, y1 - inset), -1),
             ('east', 'row', x1, (y0 + inset, y1 - inset), +1),
             ('north', 'col', y0, (x0 + inset, x1 - inset), -1),
             ('south', 'col', y1, (x0 + inset, x1 - inset), +1)]
    for name, kind, g, cuts, out in edges:
        for c in cuts:
            for l in ('metal', 'metal1'):
                lo, hi = g - win - 14, g + win + 14
                if kind == 'row':
                    s = np.asarray(A[l][c - 1:c + 2, lo:hi + 1, 0], dtype=float).mean(0)
                else:
                    s = np.asarray(A[l][lo:hi + 1, c - 1:c + 2, 0], dtype=float).mean(1)
                found = []
                for i, j in runs(s, thr):
                    n = j - i + 1
                    mid = lo + (i + j) / 2.0
                    if n < 3 or n > 30 or abs(mid - g) > win:
                        continue
                    before = s[max(0, i - 12):i].mean() if i > 0 else float('nan')
                    after = s[j + 1:j + 13].mean() if j + 1 < len(s) else float('nan')
                    o, ins = (before, after) if out < 0 else (after, before)
                    found.append('%d-%d (centre %.1f; outside %.0f, inside %.0f)' % (lo + i, lo + j, mid, o, ins))
                print('%-5s %s %5d  %-6s  %s' % (name, kind, c, l, '; '.join(found) if found else 'no stretch'))


if __name__ == '__main__':
    main()
