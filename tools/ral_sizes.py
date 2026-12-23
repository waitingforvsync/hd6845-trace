#!/usr/bin/env python3
"""The edge lines that bound the devices of `ral_cell`, read at every copy (re-read item R14).

usage: .venv/bin/python tools/ral_sizes.py [--layer metal|metal1|acid|acid1b] [--win N] [--raw CUT]

Each cut below is a row or a column of the MASTER cell (master coordinates) that crosses the
edge lines deciding one device's size. The cut is carried to every copy of the cell by that
copy's own `@inst` line (the four in trace/ral.txt, the fourteen turned ones in trace/mal.txt;
s0 is the master) and sampled at 1 px: the mean of red and green over a band 5 px wide across
the cut, smoothed over 3 px along it. For each edge the cut should cross, the tool looks for the
darkest sample within --win px (default 6) of the expected place and prints where it lies as an
offset from the expected place; a `?` after it says the sample is not clearly a line (not under
80 % of the cut's median), a `|` that it lies at the window's end (the line may be further off).
Then the sizes that follow from the edges, per copy, between the edge lines' centres (the trace
draws most shapes to the inside of the lines, about 3 px in on each side).

--raw CUT prints the smoothed samples of one cut for every copy instead, one row per copy, as
hex digits of brightness / 16 (the way to look at a `?`).

What it cannot do: it finds the darkest sample near where a line is expected, so a line that is
missing gives the nearest other line or a `?`; under a wide metal the metal's own edge lines and
contact rings are dark too. Compare the two chips' metal shots (--layer metal, metal1) and look
at the place when they disagree.
"""
import os
import re
import sys
import numpy as np
from shapely.geometry import Point

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib

F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy', 'acid1b': 'acid1b.npy'}

# name, 'col' or 'row', fixed coordinate, from, to, [(edge name, expected place)]
CUTS = [
    ('A', 'col', 14046, 4405, 4516, [('pass: diffusion N edge under the gate', 4433),
                                     ('pass: diffusion S edge under the gate', 4503)]),
    ('B', 'row', 4465, 14012, 14078, [('pass: gate W edge', 14030), ('pass: gate E edge', 14058)]),
    ('C', 'col', 14245, 4440, 4518, [('hold: strip N edge under the block', 4474),
                                     ('hold: strip S edge under the block', 4495),
                                     ('hold: block foot', 4508)]),
    ('D', 'row', 4487, 14184, 14306, [('hold: block W edge', 14200), ('hold: block E edge', 14291)]),
    ('E', 'row', 4335, 14214, 14378, [('inv2: diffusion W edge', 14226), ('inv2: W leg W edge', 14244),
                                      ('inv2: W leg E edge', 14271), ('inv2: diffusion E edge', 14366)]),
    ('F', 'col', 14295, 4310, 4400, [('inv2: diffusion N edge', 4322), ('inv2: middle leg N edge', 4353),
                                     ('inv2: middle leg S edge', 4379)]),
    ('G', 'row', 4412, 14300, 14376, [('inv2: E leg W edge', 14318), ('inv2: E leg E edge', 14344),
                                      ('inv2: diffusion E edge (under the rail)', 14364)]),
    ('H', 'col', 14333, 4428, 4468, [('inv2: diffusion S edge', 4445), ('inv2: E leg foot', 4457)]),
    ('I', 'col', 14120, 4452, 4512, [('strip N edge, west of the block', 4473),
                                     ('strip S edge, west of the block', 4496)]),
    ('J', 'col', 14237, 4306, 4342, [('inv2: diffusion N edge (on the source strip)', 4323)]),
    ('K', 'row', 4420, 14134, 14190, [('Tf: gate W edge', 14148), ('Tf: gate E edge', 14172)]),
    ('L', 'col', 14160, 4336, 4474, [('Tf: gate foot', 4464)]),
    ('M', 'row', 4333, 13992, 14140, [('inv1: diffusion W edge across the bar', 14010),
                                      ('inv1: diffusion E edge across the bar', 14108)]),
    ('N', 'col', 14060, 4304, 4366, [('inv1: bar N edge', 4320), ('inv1: bar S edge', 4346)]),
    ('O', 'row', 4284, 14004, 14122, [('inv1 load: block W end', 14014), ('inv1 load: strip W edge', 14036),
                                      ('inv1 load: strip E edge', 14072)]),
    ('P', 'col', 14054, 4236, 4308, [('inv1 load: block N edge', 4246), ('inv1 load: block S edge', 4297)]),
    ('Q', 'row', 4298, 14272, 14372, [('inv2 load: block W end', 14282), ('inv2 load: strip W edge', 14299),
                                      ('inv2 load: strip E edge', 14361)]),
    ('R', 'col', 14330, 4266, 4328, [('inv2 load: block N edge', 4278), ('inv2 load: block S edge', 4318)]),
]
SIZES = [
    ('pass W', 'A', 1, 'A', 0), ('pass L', 'B', 1, 'B', 0),
    ('hold W', 'C', 1, 'C', 0), ('hold foot past the strip', 'C', 2, 'C', 1), ('hold L', 'D', 1, 'D', 0),
    ('strip width in the open', 'I', 1, 'I', 0),
    ('inv2 W leg: W (to the middle leg)', 'F', 1, 'J', 0), ('inv2 W leg: L', 'E', 2, 'E', 1),
    ('inv2 middle leg: L', 'F', 2, 'F', 1), ('inv2 middle leg: W (between the legs)', 'G', 0, 'E', 2),
    ('inv2 E leg: L', 'G', 1, 'G', 0), ('inv2 E leg: W (from the middle leg)', 'H', 0, 'F', 2),
    ('inv2 source strip W of the W leg', 'E', 1, 'E', 0), ('inv2 drain strip E of the E leg', 'G', 2, 'G', 1),
    ('Tf L', 'K', 1, 'K', 0), ('Tf: foot below the diffusion S edge (4445)', 'L', 0, None, 4445),
    ('inv1 pull-down W', 'M', 1, 'M', 0), ('inv1 pull-down L', 'N', 1, 'N', 0),
    ('inv1 load W', 'O', 2, 'O', 1), ('inv1 load L', 'P', 1, 'P', 0),
    ('inv2 load W', 'Q', 2, 'Q', 1), ('inv2 load L', 'R', 1, 'R', 0),
]


def copies():
    out = [('s0', None)]
    for f in ('ral.txt', 'mal.txt'):
        for l in open(os.path.join(tracelib.TRACE_DIR, f)):
            if not l.startswith('@inst ral_cell'):
                continue
            t = l.split('#')[0].split()
            dx, dy = map(float, t[2].split(','))
            kw = dict(s.split('=', 1) for s in t[3:])
            o = tuple(map(float, kw['o'].split(','))) if 'o' in kw else (0, 0)
            out.append((kw.get('tag', '?'), (float(kw['mx']) if 'mx' in kw else None,
                                             float(kw['my']) if 'my' in kw else None,
                                             dx, dy, float(kw.get('rot', 0)), o)))
    return out


def carry(x, y, tf):
    if tf is None:
        return x, y
    p = tracelib.xform(Point(x, y), *tf)
    return p.x, p.y


def sample(a, cut, tf):
    _, kind, fixed, lo, hi, _ = cut
    v = []
    for s in range(lo, hi + 1):
        acc = []
        for d in range(-2, 3):
            x, y = (fixed + d, s) if kind == 'col' else (s, fixed + d)
            X, Y = carry(x, y, tf)
            acc.append(np.asarray(a[int(round(Y)), int(round(X)), :2], dtype=float).mean())
        v.append(np.mean(acc))
    v = np.array(v)
    return np.convolve(np.pad(v, 1, mode='edge'), np.ones(3) / 3, mode='valid')


def main():
    args = sys.argv[1:]
    def opt(name, default):
        return args[args.index(name) + 1] if name in args else default
    layer = opt('--layer', 'metal')
    win = int(opt('--win', 6))
    raw = opt('--raw', None)
    a = np.load(os.path.join(tracelib.ROOT, 'cache', F[layer]), mmap_mode='r')
    cs = copies()
    print('layer', layer, ' copies:', ' '.join(t for t, _ in cs))
    found = {}
    for cut in CUTS:
        name, kind, fixed, lo, hi, edges = cut
        prof = {t: sample(a, cut, tf) for t, tf in cs}
        if raw:
            if raw == name:
                print('cut %s: %s %d, %d..%d' % (name, kind, fixed, lo, hi))
                for t, _ in cs:
                    print('  %-4s %s' % (t, ''.join('%X' % min(15, int(q / 16)) for q in prof[t])))
            continue
        print('cut %s: %s %s = %d, %d..%d' % (name, kind, 'x' if kind == 'col' else 'y', fixed, lo, hi))
        for k, (en, exp) in enumerate(edges):
            cells = []
            for t, _ in cs:
                v = prof[t]
                i0, i1 = max(0, exp - win - lo), min(len(v) - 1, exp + win - lo)
                j = i0 + int(np.argmin(v[i0:i1 + 1]))
                flag = '?' if v[j] > 0.8 * np.median(v) else ('|' if j in (i0, i1) else ' ')
                found[(name, k, t)] = lo + j
                cells.append('%+d%s' % (lo + j - exp, flag))
            print('  %-46s %5d  %s' % (en, exp, ' '.join('%4s' % c for c in cells)))
    if raw:
        return
    print('sizes between edge-line centres:')
    print('  %-46s        %s' % ('', ' '.join('%4s' % t for t, _ in cs)))
    for sn, c1, k1, c0, k0 in SIZES:
        print('  %-46s        %s' % (sn, ' '.join('%4d' % (found[(c1, k1, t)] - (k0 if c0 is None else found[(c0, k0, t)]))
                                                     for t, _ in cs)))


if __name__ == '__main__':
    main()
