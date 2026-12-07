#!/usr/bin/env python3
"""Look for a metal arm leaving a thin metal along its two flanks (a T that a follower runs past), as text.

usage: eof_marm.py h Y XA XB [--w N] [--frac F] [--nocentre]   a horizontal thin metal centred on y Y
       eof_marm.py v X YA YB [--w N] [--frac F] [--nocentre]   a vertical thin metal centred on x X
       eof_marm.py --all FILE [--frac F]     every thin metal path of a trace file outside its cells (width
                                             14 or less, both ways of writing a path), each segment over
                                             60 px with 20 px trimmed at its ends; prints only the segments
                                             with a hit, and those drawn 4 px or more off their body
       eof_marm.py --ts [--frac F]           the test of the test: every T drawn on a thin metal in
                                             trace/*.txt (a metal path of width 40 or less that ends, square
                                             on, within the width of another path's segment, 25 px or more
                                             from that segment's ends), and whether the scan finds it
       (run from the repository's root; it reads cache/metal.npy and cache/metal1.npy; --w: the metal's
       width, default 12)

A thin metal has a dark edge line along each flank. Where another metal joins it, that flank has no edge
line: the metal runs on bright into the arm. For every position along the wire and each metal shot the tool
takes the wire's body (the brightest red value within 2 px of the centre line) and, on each flank, the
darkest red value between w/2-4 and w/2+9 px from the centre line (each a mean of 3 px along the wire).
Along the whole stretch that darkest value is the edge line's own level almost everywhere: L is its lower
quartile, B the median of the body. A flank "has no line" where the darkest value is above L + F x (B - L)
(F = --frac, default 0.5) and the body is itself bright (red over 120). It prints the stretches of 6 px or
more, per flank, marked B (both chips), 1 (chip 1 only) or 2 (chip 2 only), and where the body is dark in a
chip (a blot, or an edge beneath: nothing can be said there from that chip).

The centre line: a drawn path can be several pixels off the metal (review round 143 found two of this
package's drawn 7 px west of theirs: the flank window then lies on the body and the hit is false, and the
real flank is not tested). Unless --nocentre is given the tool first finds the body (the brightest 9 px
band within 9 px of the given centre line, by the medians along the stretch, both chips) and says by how
much it moved the centre line.

Why: eof run 120's thin metal y 6717 was drawn straight through x 5300, where `lc1`'s metal of `rst_b`
joins it from the south; `follow.py` printed "wide" for 2 px and `tl5_tracks.py` "chip 2 fails", both taken
for a blot (review round 141). Those tests look along the wire. This one looks across it:
`eof_marm.py h 6717 4995 5650 --w 10` prints the south flank at x 5295-5305 (chip 1; chip 2 has a blot on
the junction).

Limits, measured: `--ts` finds 2 of the 4 T's that its own definition takes from the trace files
(2026-12-07; both of this package's, neither of the other two), and review round 143, counting T's more
widely, measured 3 of 17 with the first version's fixed test (darkest value over 72 % of the body). The scan
misses a T whose arm is dimmer than the host at
the junction, or has an edge line or a blot of its own inside the window, and a T under a blot in both
chips; a contact tab or pad that widens the wire is found only sometimes; a neighbour metal closer than
about 9 px to the flank is a hit; an arm narrower than 6 px is missed. So a hit is a place to look at on a
view, and "none" is weak evidence: it does not show that a wire has no arm.
"""
import glob, re, sys
import numpy as np

SHOTS = {}


def shots():
    if not SHOTS:
        SHOTS['2'] = np.load('cache/metal.npy', mmap_mode='r')
        SHOTS['1'] = np.load('cache/metal1.npy', mmap_mode='r')
    return SHOTS


def band(arr, o, c0, c1, a0, a1):
    """red values of the strip across offsets c0..c1 (inclusive) and along a0-1..a1+1, as [along, across]"""
    if o == 'h':
        return np.asarray(arr[c0:c1 + 1, a0 - 1:a1 + 2, 0], float).T
    return np.asarray(arr[a0 - 1:a1 + 2, c0:c1 + 1, 0], float)


def stretches(flags, a0, least=6):
    out, start = [], None
    for i, f in enumerate(list(flags) + [False]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            if i - start >= least:
                out.append((a0 + start, a0 + i - 1))
            start = None
    return out


def scan(o, c, a0, a1, w=12, frac=0.5, centre=True):
    """-> (shift, {flank index 0/1: [(start, end, mark)]}, {chip: [(start, end)] body dark})"""
    reach = w // 2 + 9 + 9
    strips = {}
    for name, arr in shots().items():
        s = band(arr, o, c - reach, c + reach, a0, a1)
        # a mean of 3 px along the wire
        strips[name] = (s[:-2] + s[1:-1] + s[2:]) / 3.0
    shift = 0
    if centre:
        best = None
        for d in range(-9, 10):
            v = sum(np.median(strips[n][:, reach + d - 4:reach + d + 5]) for n in strips)
            if best is None or v > best[0]:
                best = (v, d)
        shift = best[1]
    mid = reach + shift
    flags = {}
    dark = {}
    for name, s in strips.items():
        body = s[:, mid - 2:mid + 3].max(axis=1)
        lo = s[:, mid - (w // 2 + 9):mid - (w // 2 - 4) + 1].min(axis=1)
        hi = s[:, mid + (w // 2 - 4):mid + (w // 2 + 9) + 1].min(axis=1)
        ok = body > 120
        dark[name] = stretches(~ok, a0)
        if ok.sum() < 10:
            flags[name] = (np.zeros(len(body), bool), np.zeros(len(body), bool))
            continue
        b = np.median(body[ok])
        res = []
        for m in (lo, hi):
            line = np.percentile(m[ok], 25)
            res.append(ok & (m > line + frac * (b - line)) & (m > 0.5 * body))
        flags[name] = tuple(res)
    hits = {}
    for k in (0, 1):
        f1, f2 = flags['1'][k], flags['2'][k]
        hits[k] = sorted([(s, e, 'B') for s, e in stretches(f1 & f2, a0)]
                         + [(s, e, '1') for s, e in stretches(f1 & ~f2, a0)]
                         + [(s, e, '2') for s, e in stretches(f2 & ~f1, a0)])
    return shift, hits, dark


def paths(fn, widest=14):
    """every metal path of a trace file: (line number, [(x, y), ...], width, text)"""
    out = []
    incell = False
    for n, l in enumerate(open(fn).read().split('\n'), 1):
        # a cell's items are in the cell's own coordinates: not places in the photos
        if l.startswith('@cell'):
            incell = True
        elif l.startswith('@end'):
            incell = False
        if incell:
            continue
        m = re.match(r'^\??M ((?:-?\d+,-?\d+|[xy]-?\d+)(?: (?:-?\d+,-?\d+|[xy]-?\d+))+) w=(\d+)', l)
        if not m:
            continue
        pts = []
        for t in m.group(1).split():
            if ',' in t:
                x, y = map(int, t.split(','))
            elif not pts:
                break
            elif t[0] == 'x':
                x, y = int(t[1:]), pts[-1][1]
            else:
                x, y = pts[-1][0], int(t[1:])
            pts.append((x, y))
        if len(pts) >= 2:
            out.append((n, pts, int(m.group(2)), l))
    return [p for p in out if p[2] <= widest]


def segments(pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 == y1 and x0 != x1:
            yield 'h', y0, min(x0, x1), max(x0, x1)
        elif x0 == x1 and y0 != y1:
            yield 'v', x0, min(y0, y1), max(y0, y1)


def show(o, c, a0, a1, w, frac, centre):
    shift, hits, dark = scan(o, c, a0, a1, w, frac, centre)
    names = ('north', 'south') if o == 'h' else ('west', 'east')
    print(f"eof_marm: {'horizontal' if o == 'h' else 'vertical'} metal centred on {c}"
          + (f" (body found at {c + shift})" if shift else '') + f", {a0}-{a1}, width {w}")
    for k in (0, 1):
        print(f"  {names[k]} flank without an edge line: "
              + (' '.join(f"{s}-{e}({m})" for s, e, m in hits[k]) or 'none'))
    for name in ('2', '1'):
        print(f"  body dark in chip {name}: " + (' '.join(f"{s}-{e}" for s, e in dark[name]) or 'none'))


def main():
    args = sys.argv[1:]
    w, frac, centre = 12, 0.5, True
    if '--w' in args:
        i = args.index('--w'); w = int(args[i + 1]); args = args[:i] + args[i + 2:]
    if '--frac' in args:
        i = args.index('--frac'); frac = float(args[i + 1]); args = args[:i] + args[i + 2:]
    if '--nocentre' in args:
        centre = False; args.remove('--nocentre')
    if args and args[0] == '--all':
        nseg = nhit = 0
        for n, pts, pw, _ in paths(args[1]):
            for o, c, a, b in segments(pts):
                if b - a <= 60:
                    continue
                nseg += 1
                shift, hits, _ = scan(o, c, a + 20, b - 20, pw, frac, centre)
                if hits[0] or hits[1]:
                    nhit += 1
                    names = ('north', 'south') if o == 'h' else ('west', 'east')
                    print(f"line {n}: {o} {c}" + (f" (body at {c + shift})" if shift else '') + f" {a + 20}-{b - 20} w={pw}: "
                          + ' | '.join(f"{names[k]}: " + ' '.join(f"{s}-{e}({m})" for s, e, m in hits[k])
                                       for k in (0, 1) if hits[k]))
                elif abs(shift) >= 4:
                    print(f"line {n}: {o} {c} {a + 20}-{b - 20} w={pw}: no hit; drawn {abs(shift)} px off its body (at {c + shift})")
        print(f"{nseg} segments, {nhit} with a hit")
        return
    if args and args[0] == '--ts':
        allp = []
        for fn in sorted(glob.glob('trace/*.txt')):
            allp += [(fn, p) for p in paths(fn, widest=40)]
        found = total = 0
        for fn, (n, pts, pw, _) in allp:
            if pw > 14:
                continue
            for o, c, a, b in segments(pts):
                for fn2, (n2, pts2, pw2, _) in allp:
                    if (fn2, n2) == (fn, n):
                        continue
                    for end, nxt in ((pts2[0], pts2[1]), (pts2[-1], pts2[-2])):
                        along, across = (end[0], end[1]) if o == 'h' else (end[1], end[0])
                        nal, nac = (nxt[0], nxt[1]) if o == 'h' else (nxt[1], nxt[0])
                        if abs(across - c) > pw // 2 + 4 or not (a + 25 <= along <= b - 25) or nal != along or abs(nac - c) < 30:
                            continue
                        total += 1
                        side = 0 if nac < c else 1
                        shift, hits, _ = scan(o, c, max(a + 12, along - 70), min(b - 12, along + 70), pw, frac, centre)
                        ok = any(s - 8 <= along <= e + 8 for s, e, _ in hits[side])
                        found += ok
                        print(f"{'found ' if ok else 'MISSED'} {fn}:{n} {o} {c} T at {along} from {fn2.split('/')[-1]}:{n2} (arm w={pw2})")
        print(f"{found} of {total} drawn T's on thin metals found (frac {frac})")
        return
    show(args[0], int(args[1]), int(args[2]), int(args[3]), w, frac, centre)


if __name__ == '__main__':
    main()
