#!/usr/bin/env python3
"""R53's inventory and test: drawn metals that run through a contact or lie end to end with another (trap 33).

usage: .venv/bin/python tools/bc4_r53.py list X0 Y0 X1 Y1 [--maxw N]
       .venv/bin/python tools/bc4_r53.py test X0 Y0 X1 Y1 [--maxw N] [--min N] [--half N]

Run without TRACE: it reads every trace file (flat items only; a placed cell's metal is not listed).

list: every drawn metal path, rectangle or polygon of width N or less (default 40: signal metals, not rails)
with a straight piece inside the rectangle, by file and line, and for each straight piece:
    through  a drawn contact (any file) on the piece, 30 px or more from both ends of the PATH: the metal
             is drawn through a pad there. R53 asks whether it is one metal or two that meet at the pad.
    same     another drawn metal piece (another line of any file) lying on this piece's track (centre lines
             6 px or less apart) and overlapping it lengthwise: one metal drawn twice, or drawn through
             what another file has in two pieces.

test: the follower's metal test (median red > 177 and green > 128 across 2*half+1 px, default half 3; as
tools/tl5_tracks.py) along the centre line of every straight piece `list` prints, 30 px beyond each end:
the stretches of --min px or more (default 20) where NEITHER metal shot passes. Each is a place to look
at, not a reading: a thin metal is dark over a box or a lengthwise edge (traps 19, 27), and a path drawn
4 px off its body fails everywhere. With each stretch: its length, and `pad` if a drawn contact lies
within 45 px of it (R53: 25 px or more without metal in both beside a pad means two metals: look).
Only stretches of which --min px or more lie under drawn metal (any file's, placed cells' too) are printed
(`drawn N`): ground beyond a path's end, where nothing is drawn, is what an end looks like. --all prints
every stretch. --chip 1 or --chip 2 tests that chip's metal shot alone (chip 2 has bare ground bright
enough to pass the test, trap 30, so "neither passes" can miss a gap that chip 1 shows; a blot on one chip
gives a stretch here that the other chip does not have). A piece that leans 4 px or less over its length
is tested as a straight one on its mean line.
--best THR replaces the follower's test by one like tools/tl3_thin.py's: somewhere across the piece's drawn
width (and 2 px beyond each side) a 3x3 mean must be metal's yellow, red THR or more (176 in the guide's
trap 27) with green 128 or more (tl3_thin.py tests red alone, which open poly can pass in chip 1);
a thin metal that lies half on a poly column or on a box's ring passes this where the median of 7 px
fails, and 20 px of bare ground between two metals does not (ground about 126-165 in red). With it each
stretch carries the mean colour of both metal shots on the centre line (3 px across), for telling orange
open poly and plain ground from dim metal (trap 16).

ends X0 Y0 X1 Y1: every end of a listed path that no other drawn metal covers (a free end, not a corner
onto a pad square or another line), with the nearest other drawn metal on the same line within 80 px
beyond it (the gap in px) and the metal test over that gap: `bare G px` when neither shot passes on G px
of it. A gap that is not bare for its whole length is a place to look at: one metal drawn as two.
"""
import glob
import os
import re
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import tracelib  # noqa: E402

_rect = re.compile(r'^(-?[\d.]+),(-?[\d.]+):(-?[\d.]+),(-?[\d.]+)$')


def read():
    """Flat M pieces and C points of every trace file: (file, line, uncertain, [(x0,y0,x1,y1,w)], text)."""
    metals, contacts = [], []
    for p in sorted(glob.glob(os.path.join(ROOT, 'trace', '*.txt'))):
        widths = {}
        incell = False
        name = os.path.basename(p)[:-4]
        for n, raw in enumerate(open(p), 1):
            s = raw.split('#')[0].split()
            if not s:
                continue
            if s[0] == '@cell':
                incell = True
            elif s[0] == '@end':
                incell = False
            elif s[0] == '@w':
                for t in s[1:]:
                    k, v = t.split('=')
                    widths[k] = float(v)
            if incell or s[0].lstrip('?') not in ('M', 'C'):
                continue
            unc = s[0].startswith('?')
            lay = s[0].lstrip('?')
            attrs = dict(t.split('=') for t in s[1:] if '=' in t)
            toks = [t for t in s[1:] if '=' not in t]
            if lay == 'C':
                m = _rect.match(toks[0]) if toks else None
                if m:
                    a = list(map(float, m.groups()))
                    contacts.append(((a[0] + a[2]) / 2, (a[1] + a[3]) / 2, name, n))
                else:
                    try:
                        for x, y in tracelib._points(toks, name):
                            contacts.append((x, y, name, n))
                    except tracelib.TraceError:
                        pass
                continue
            segs = []
            m = _rect.match(toks[0]) if toks else None
            if m:
                a = list(map(float, m.groups()))
                x0, x1 = sorted((a[0], a[2]))
                y0, y1 = sorted((a[1], a[3]))
                if x1 - x0 >= y1 - y0:
                    segs.append((x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, y1 - y0))
                else:
                    segs.append(((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, x1 - x0))
            elif toks and toks[0] == '[':
                try:
                    pts = tracelib._points([t for t in toks if t not in '[]'], name)
                except tracelib.TraceError:
                    continue
                xs = [q[0] for q in pts]
                ys = [q[1] for q in pts]
                x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
                if x1 - x0 >= y1 - y0:
                    segs.append((x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, y1 - y0))
                else:
                    segs.append(((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, x1 - x0))
            else:
                try:
                    pts = tracelib._points(toks, name)
                except tracelib.TraceError:
                    continue
                w = float(attrs['w']) if 'w' in attrs else widths.get('M', 24)
                for a, b in zip(pts, pts[1:]):
                    segs.append(straighten((a[0], a[1], b[0], b[1], w)))
            metals.append((name, n, unc, segs, raw.strip()))
    return metals, contacts


def inside(seg, R):
    x0, y0, x1, y1, w = seg
    return max(x0, x1) >= R[0] and min(x0, x1) <= R[2] and max(y0, y1) >= R[1] and min(y0, y1) <= R[3]


def axis(seg):
    x0, y0, x1, y1, w = seg
    if y0 == y1:
        return 'h'
    if x0 == x1:
        return 'v'
    return 'd'


def straighten(seg):
    """A piece that leans 4 px or less over 40 px or more is taken on its mean line."""
    x0, y0, x1, y1, w = seg
    if x0 != x1 and y0 != y1:
        if abs(x1 - x0) <= 4 and abs(y1 - y0) >= 40:
            m = round((x0 + x1) / 2)
            return (m, y0, m, y1, w)
        if abs(y1 - y0) <= 4 and abs(x1 - x0) >= 40:
            m = round((y0 + y1) / 2)
            return (x0, m, x1, m, w)
    return seg


def along(seg, x, y):
    """(distance along from the piece's first point, distance across) of a point; None for a diagonal."""
    x0, y0, x1, y1, w = seg
    k = axis(seg)
    if k == 'h':
        return (x - x0) * (1 if x1 >= x0 else -1), y - y0
    if k == 'v':
        return (y - y0) * (1 if y1 >= y0 else -1), x - x0
    return None


def seglen(seg):
    return abs(seg[2] - seg[0]) + abs(seg[3] - seg[1])


def cover():
    """covered(x, y, skip=None): is the point under a drawn metal (every file, placed cells too)?"""
    from shapely.geometry import Point
    T = tracelib.load()
    ms = [it for it in T.items if it.layer == 'M']
    from shapely.strtree import STRtree
    tree = STRtree([it.geom for it in ms])

    def covered(x, y, skip=None):
        p = Point(x, y)
        for i in tree.query(p):
            it = ms[i]
            if skip and it.src == skip:
                continue
            if it.geom.covers(p):
                return it.src
        return None
    return covered


def main():
    a = sys.argv[1:]
    maxw, minrun, half = 40, 20, 3
    allruns = '--all' in a
    if allruns:
        a.remove('--all')
    best = 0
    if '--best' in a:
        i = a.index('--best')
        best = int(a[i + 1])
        del a[i:i + 2]
    chip = 0
    if '--chip' in a:
        i = a.index('--chip')
        chip = int(a[i + 1])
        del a[i:i + 2]
    for opt in ('--maxw', '--min', '--half'):
        if opt in a:
            i = a.index(opt)
            v = int(a[i + 1])
            del a[i:i + 2]
            if opt == '--maxw':
                maxw = v
            elif opt == '--min':
                minrun = v
            else:
                half = v
    mode = a[0]
    R = list(map(int, a[1:5]))
    metals, contacts = read()
    ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')
    if mode in ('test', 'ends'):
        A2, A1 = ld('metal.npy'), ld('metal1.npy')
        covered = cover()

    def nometal(k, c, a0, a1, w=12):
        res = []
        if best:
            h = int(round(w / 2)) + 3
            for A in (A2, A1):
                if k == 'v':
                    blk = np.asarray(A[a0 - 1:a1 + 1, c - h:c + h + 1, :2]).astype(float)
                else:
                    blk = np.asarray(A[c - h:c + h + 1, a0 - 1:a1 + 1, :2]).astype(float).transpose(1, 0, 2)
                m = (blk[:-2] + blk[1:-1] + blk[2:]) / 3            # along the line
                m = (m[:, :-2] + m[:, 1:-1] + m[:, 2:]) / 3         # across it
                # yellow, not red alone: chip 1's open poly reaches red 171-189 with green about 100 (review round 14)
                res.append(((m[:, :, 0] >= best) & (m[:, :, 1] >= 128)).any(axis=1))
            if chip:
                return ~res[0 if chip == 2 else 1]
            return ~res[0] & ~res[1]
        for A in (A2, A1):
            if k == 'v':
                st = np.asarray(A[a0:a1, c - half:c + half + 1, :3]).astype(float)
            else:
                st = np.asarray(A[c - half:c + half + 1, a0:a1, :3]).astype(float).transpose(1, 0, 2)
            res.append((np.median(st[:, :, 0], axis=1) > 177) & (np.median(st[:, :, 1], axis=1) > 128))
        if chip:
            return ~res[0 if chip == 2 else 1]
        return ~res[0] & ~res[1]

    if mode == 'ends':
        nfree = nlook = 0
        for name, n, unc, segs, text in metals:
            if not any(s[4] <= maxw and inside(s, R) for s in segs):
                continue
            src = 'trace/%s.txt:%d' % (name, n)
            for s, first in ((segs[0], True), (segs[-1], False)):
                k = axis(s)
                if k == 'd' or s[4] > maxw:
                    continue
                ex, ey = (s[0], s[1]) if first else (s[2], s[3])
                if not (R[0] <= ex <= R[2] and R[1] <= ey <= R[3]):
                    continue
                ox, oy = (s[2], s[3]) if first else (s[0], s[1])
                ux = (ex > ox) - (ex < ox)
                uy = (ey > oy) - (ey < oy)
                if covered(ex + 3 * ux, ey + 3 * uy, src) or covered(ex, ey, src):
                    continue
                nfree += 1
                gap = None
                for d in range(4, 81):
                    hit = covered(ex + d * ux, ey + d * uy, src)
                    if hit:
                        gap = (d, hit)
                        break
                if gap is None:
                    continue
                d, hit = gap
                c = int(round(ey if k == 'h' else ex))
                e = int(round(ex if k == 'h' else ey))
                u = ux if k == 'h' else uy
                a0, a1 = sorted((e + u, e + u * d))
                bad = nometal(k, c, a0, a1 + 1)
                flag = '' if bad.sum() >= len(bad) - 2 or bad.sum() >= 25 else '   LOOK'
                nlook += bool(flag)
                print('%s:%d free end %d,%d; %d px on, %s; bare %d of %d px%s' %
                      (name, n, ex, ey, d, hit.split(' <- ')[0].replace('trace/', '').replace('.txt', ''),
                       bad.sum(), len(bad), flag))
        print('free ends %d; to look at %d' % (nfree, nlook))
        return
    nthrough = nsame = nrun = npieces = 0
    for name, n, unc, segs, text in metals:
        mine = [s for s in segs if s[4] <= maxw and inside(s, R)]
        if not mine:
            continue
        ends = (segs[0][0], segs[0][1]), (segs[-1][2], segs[-1][3])
        out = []
        for s in mine:
            k = axis(s)
            if k == 'd':
                out.append('  piece %d,%d-%d,%d w=%g diagonal: not tested' % s)
                continue
            npieces += 1
            L = seglen(s)
            lines = []
            if mode == 'list':
                for cx, cy, cn, cl in contacts:
                    t = along(s, cx, cy)
                    if -4 <= t[0] <= L + 4 and abs(t[1]) <= s[4] / 2 + 8:
                        de = min(abs(cx - e[0]) + abs(cy - e[1]) for e in ends)
                        if de >= 30:
                            lines.append('    through  C %d,%d (%s:%d), %d px from the path\'s nearer end' %
                                         (cx, cy, cn, cl, de))
                            nthrough += 1
                for on, oln, ounc, osegs, otext in metals:
                    if (on, oln) == (name, n):
                        continue
                    for o in osegs:
                        if axis(o) != k or o[4] > maxw:
                            continue
                        t0, t1 = along(s, o[0], o[1]), along(s, o[2], o[3])
                        if abs(t0[1]) > 12:
                            continue
                        lo, hi = sorted((t0[0], t1[0]))
                        if hi < -60 or lo > L + 60:
                            continue
                        if hi < 0 or lo > L:
                            continue
                        elif abs(t0[1]) <= 6 and min(hi, L) - max(lo, 0) >= 10:
                            lines.append('    same     %s:%d lies on it for %d px (%d across): %s' %
                                         (on, oln, min(hi, L) - max(lo, 0), t0[1], otext[:60]))
                            nsame += 1
            else:
                c = int(round(s[1] if k == 'h' else s[0]))
                lo, hi = sorted((s[0], s[2]) if k == 'h' else (s[1], s[3]))
                a0, a1 = int(lo) - 30, int(hi) + 30
                bad = nometal(k, c, a0, a1, s[4])
                i = 0
                while i < len(bad):
                    if bad[i]:
                        j = i
                        while j < len(bad) and bad[j]:
                            j += 1
                        r0, r1 = a0 + i, a0 + j - 1
                        drawn = 0
                        if j - i >= minrun:
                            drawn = sum(1 for q in range(r0, r1 + 1)
                                        if covered(*((q, c) if k == 'h' else (c, q))))
                        if j - i >= minrun and (allruns or drawn >= minrun):
                            pad = '  drawn %d' % drawn
                            for cx, cy, cn, cl in contacts:
                                t = (cx, cy) if k == 'h' else (cy, cx)
                                if abs(t[1] - c) <= s[4] / 2 + 14 and r0 - 45 <= t[0] <= r1 + 45:
                                    pad += '  pad C %d,%d (%s:%d)' % (cx, cy, cn, cl)
                            if best:
                                cols = []
                                for A in (A2, A1):
                                    if k == 'v':
                                        v = np.asarray(A[r0:r1 + 1, c - 1:c + 2, :3]).astype(float)
                                    else:
                                        v = np.asarray(A[c - 1:c + 2, r0:r1 + 1, :3]).astype(float)
                                    cols.append('%d/%d/%d' % tuple(v.reshape(-1, 3).mean(axis=0)))
                                pad += '  centre %s, chip 1 %s' % tuple(cols)
                            lines.append('    no metal in %s  %s %d  %d-%d  (%d px)%s' %
                                         ('chip %d' % chip if chip else 'both',
                                          'y' if k == 'h' else 'x', c, r0, r1, j - i, pad))
                            nrun += 1
                        i = j
                    else:
                        i += 1
            if lines:
                out.append('  piece %d,%d-%d,%d w=%g' % s)
                out += lines
        if out:
            print('%s:%d %s%s' % (name, n, '?' if unc else '', text[:110]))
            print('\n'.join(out))
    if mode == 'list':
        print('pieces %d; through %d, same %d' % (npieces, nthrough, nsame))
    else:
        print('pieces %d; stretches of %d px or more without metal in %s: %d' %
              (npieces, minrun, 'chip %d' % chip if chip else 'both', nrun))


main()
