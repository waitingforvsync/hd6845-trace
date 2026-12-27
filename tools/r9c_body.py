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

With --poly the same is done for the `P` path lines (those written as points with a width, or
the default width of `@w P=`): the poly's body is the run nearest the drawn centre line that reads
open poly in chip 2's metal shot (red 75 or more over blue, blue under 75) or poly in chip 1's clean
shot (red 30 or more over green: salmon under metal, red-brown in the open; not pink, whose green
is within 18 of its blue at red over 170), each shot's median given separately, since the clean
shot can lie 2 px off chip 2's frame. A piece under metal has no body in the metal shot.

With --tracks the two-chip metal test of tools/tl5_tracks.py is run along every such piece of
metal as it is drawn (so run it after the pieces are on their bodies), and one line is printed for
each: the stretches of 14 px or more with no metal in either chip, the number of shorter ones (8-13
px: the bars of edges underneath), and the clean shot's stretches whose red is under 24 over green
(a contact's hole, open ground, or a blot) as centre(length,minimum). Every long stretch that is
not at one of the piece's end pads, and every clean-shot hit, is a place to look at.

Limits: where a piece lies on a poly row or beside another metal less than 14 px away the nearest
bright run can be the wrong one; a piece with a body on fewer than half its cuts is marked `?` and
is read on a view.
"""
import argparse
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pieces(path, maxw, layer='M'):
    out = []
    defw = 12
    for ln, l in enumerate(open(path), 1):
        l = l.split('#')[0].strip()
        if l.startswith('@w'):
            for t in l.split()[1:]:
                if t.startswith(layer + '='):
                    defw = int(t[2:])
        if not l.startswith(layer + ' ') or ':' in l or '[' in l:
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


def body(arr, horiz, c, pos, kind='metal'):
    """the run nearest c on the cut across the piece at pos that passes the test; (centre, width) or None"""
    lo, hi = c - 20, c + 21
    if horiz:
        s = np.asarray(arr[lo:hi, pos - 2:pos + 3, :3], dtype=float).mean(1)
    else:
        s = np.asarray(arr[pos - 2:pos + 3, lo:hi, :3], dtype=float).mean(0)
    if kind == 'metal':
        t = (s[:, 0] > 177) & (s[:, 1] > 128)
    elif kind == 'openpoly':
        t = (s[:, 0] - s[:, 2] >= 75) & (s[:, 2] < 75)
    else:
        t = (s[:, 0] - s[:, 1] >= 30) & ~((s[:, 0] > 170) & (s[:, 1] - s[:, 2] < 18))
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
    ap.add_argument('--poly', action='store_true')
    ap.add_argument('--tracks', action='store_true')
    a = ap.parse_args()
    if a.poly:
        poly(a)
        return
    if a.tracks:
        tracks(a)
        return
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


def tracks(a):
    import re
    import subprocess
    import sys
    tool = os.path.join(ROOT, 'tools', 'tl5_tracks.py')
    for ln, p, q in pieces(os.path.join(ROOT, 'trace', a.file + '.txt'), a.max_w):
        horiz = p[1] == q[1]
        c = p[1] if horiz else p[0]
        a0, a1 = sorted((p[0], q[0])) if horiz else sorted((p[1], q[1]))
        cmd = ['h' if horiz else 'v', str(c), str(a0), str(a1)]
        out = subprocess.run([sys.executable, tool] + cmd, capture_output=True, text=True, cwd=ROOT).stdout
        long_, short, clean = [], 0, 'none'
        for l in out.splitlines():
            if l.startswith('no metal in both'):
                for u, v in re.findall(r'(\d+)-(\d+)', l.split(':', 1)[1]):
                    if int(v) - int(u) + 1 >= 14:
                        long_.append('%s-%s(%d)' % (u, v, int(v) - int(u) + 1))
                    else:
                        short += 1
            elif l.startswith('clean shot'):
                clean = l.split(':', 1)[1].strip()
        print('line %d: %s | no metal in both, 14 px or more: %s | shorter: %d | clean: %s'
              % (ln, ' '.join(cmd), ' '.join(long_) or '-', short, clean))


def poly(a):
    shots = [(np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r'), 'openpoly'),
             (np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r'), 'clean')]
    print('line  piece                          cuts  metal-shot: n body width   clean: n body width   drawn  offsets')
    for ln, p, q in pieces(os.path.join(ROOT, 'trace', a.file + '.txt'), max(a.max_w, 24), 'P'):
        horiz = p[1] == q[1]
        c = p[1] if horiz else p[0]
        a0, a1 = sorted((p[0], q[0])) if horiz else sorted((p[1], q[1]))
        cuts = list(range(a0 + 20, a1 - 19, a.step))
        if not cuts:
            continue
        res = []
        for arr, kind in shots:
            f = [b for b in (body(arr, horiz, c, pos, kind) for pos in cuts) if b and 8 <= b[1] <= 26]
            res.append((len(f), float(np.median([b[0] for b in f])) if f else None,
                        float(np.median([b[1] for b in f])) if f else None))
        offs = [r[1] - c for r in res if r[1] is not None]
        if not a.all and not any(abs(o) >= a.min_off for o in offs):
            continue
        name = ('y %d, x %d-%d' if horiz else 'x %d, y %d-%d') % (c, a0, a1)
        txt = ['%4d %7s %4s' % (n, '%.1f' % b if b is not None else '-', '%.0f' % w if w is not None else '-')
               for n, b, w in res]
        print('%4d  %-30s %4d  %s        %s    %5d  %s'
              % (ln, name, len(cuts), txt[0], txt[1], c, ' '.join('%+.1f' % o for o in offs)))


if __name__ == '__main__':
    main()
