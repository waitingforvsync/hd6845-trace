#!/usr/bin/env python3
"""Where the body of each drawn thin metal lies, against where it is drawn (text).

usage: .venv/bin/python tools/r9c_body.py [--file NAME] [--step N] [--max-w W] [--min-off D] [--all]

For every straight piece of every `M` line of trace/NAME.txt (default r9c) not wider than W
(default 20) and at least 40 px long, the two metal shots are cut across the piece every N px
(default 25; the first and last 20 px, where pads and corners lie, are left out). On each cut the
bright run (red > 177 and green > 128, mean of 5 px along the piece; the follower's metal test)
nearest the drawn centre line within 14 px is taken as the metal's body. Printed for each piece:
the trace file's line number, the piece, the number of cuts, on how many a body was found in chip
2 and in chip 1, the median of the body's centre (both chips together), its median width, and the
offset from the drawn centre line. Without --all only pieces whose offset is D px or more
(default 3) are listed.

Why: a piece drawn 4 px or more off its body makes every test that runs along its centre line
(tools/tl5_tracks.py, tools/follow.py, the flank scans) read the metal's edge line and margin, not
the metal (tracing guide, trap 41, last lines). Written for Re-read item R20 in `r9c` (run 3,
2026-12-27), whose first run drew its routes "to within about 6 px".

Limits: where a piece lies on a poly row or beside another metal less than 14 px away the nearest
bright run can be the wrong one; a piece with a body on fewer than half its cuts is marked `?` and
is read on a view.
"""
import argparse
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pieces(path, maxw):
    out = []
    defw = 12
    for ln, l in enumerate(open(path), 1):
        l = l.split('#')[0].strip()
        if l.startswith('@w'):
            for t in l.split()[1:]:
                if t.startswith('M='):
                    defw = int(t[2:])
        if not l.startswith('M '):
            continue
        toks = l.split()[1:]
        w = defw
        pts = []
        for t in toks:
            if t.startswith('w='):
                w = int(float(t[2:]))
            elif ',' in t:
                pts.append(tuple(int(float(v)) for v in t.split(',')))
            elif t[0] == 'x':
                pts.append((int(float(t[1:])), pts[-1][1]))
            elif t[0] == 'y':
                pts.append((pts[-1][0], int(float(t[1:]))))
        if w > maxw:
            continue
        for a, b in zip(pts, pts[1:]):
            if a[0] != b[0] and a[1] != b[1]:
                continue
            if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 40:
                continue
            out.append((ln, a, b))
    return out


def body(arr, horiz, c, pos):
    """bright run nearest c on the cut across the piece at pos; (centre, width) or None"""
    lo, hi = c - 20, c + 21
    if horiz:
        s = np.asarray(arr[lo:hi, pos - 2:pos + 3, :3], dtype=float).mean(1)
    else:
        s = np.asarray(arr[pos - 2:pos + 3, lo:hi, :3], dtype=float).mean(0)
    t = (s[:, 0] > 177) & (s[:, 1] > 128)
    best = None
    i = 0
    n = len(t)
    while i < n:
        if t[i]:
            j = i
            while j + 1 < n and t[j + 1]:
                j += 1
            if j - i + 1 >= 5:
                cen = lo + (i + j) / 2.0
                if abs(cen - c) <= 14 and (best is None or abs(cen - c) < abs(best[0] - c)):
                    best = (cen, j - i + 1)
            i = j + 1
        else:
            i += 1
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', default='r9c')
    ap.add_argument('--step', type=int, default=25)
    ap.add_argument('--max-w', type=int, default=20)
    ap.add_argument('--min-off', type=float, default=3)
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    shots = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]
    print('line  piece                          cuts  chip2 chip1  body   width  drawn  offset')
    for ln, p, q in pieces(os.path.join(ROOT, 'trace', a.file + '.txt'), a.max_w):
        horiz = p[1] == q[1]
        c = p[1] if horiz else p[0]
        a0, a1 = sorted((p[0], q[0])) if horiz else sorted((p[1], q[1]))
        cuts = list(range(a0 + 20, a1 - 19, a.step))
        if not cuts:
            continue
        found = [[], []]
        for pos in cuts:
            for k, arr in enumerate(shots):
                b = body(arr, horiz, c, pos)
                if b:
                    found[k].append(b)
        both = found[0] + found[1]
        name = ('y %d, x %d-%d' if horiz else 'x %d, y %d-%d') % (c, a0, a1)
        if not both:
            print('%4d  %-30s %4d  %4d  %4d   no body found  ?' % (ln, name, len(cuts), 0, 0))
            continue
        cen = float(np.median([b[0] for b in both]))
        wid = float(np.median([b[1] for b in both]))
        off = cen - c
        weak = len(found[0]) < len(cuts) / 2 and len(found[1]) < len(cuts) / 2
        if a.all or abs(off) >= a.min_off or weak:
            print('%4d  %-30s %4d  %4d  %4d  %6.1f  %4.0f  %5d  %+5.1f%s'
                  % (ln, name, len(cuts), len(found[0]), len(found[1]), cen, wid, c, off, '  ?' if weak else ''))


if __name__ == '__main__':
    main()
