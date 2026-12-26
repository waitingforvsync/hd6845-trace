#!/usr/bin/env python3
"""An open poly line drawn at full length: is it poly's colour on every pixel of its centre line? (R6)

usage: areg_r6.py v X Y0 Y1 [--min N] [--b2 N] [--g2 N] [--g1 N]     a vertical poly centred on x X
       areg_r6.py h Y X0 X1 [--min N] [--b2 N] [--g2 N] [--g1 N]     a horizontal poly centred on y Y
       areg_r6.py ext Y0 Y1 STEP X0 X1 [--thr N]                     a wide metal's two edges, row by row

For re-read item R6 in `areg` (run 3): the feeds of the decode rows and `dl6_q_n` are poly lines 400 to
1,250 px long in the open gaps between the bundle's thin metals, drawn once past all five inverter rows.
Two polys end to end on one line read as one at low zoom (tracing guide, trap 33).

Each sample is a 3x3 mean on the centre line, in chip 2's metal shot and in chip 1's. Open poly is orange
in both, bare ground plain (trap 16, "dim is not a colour"; trap 39):
  chip 2: poly when blue < B2 (default 74) and green < G2 (default 133)    (here poly 143-175/89-127/46-66,
          ground 147-170/137-150/80-88)
  chip 1: poly when green < G1 (default 100)                               (poly 59-95, ground 114-125)
It prints the runs of MIN px or more (default 4) on which chip 2's sample is not poly, the same for chip
1, and the runs on which neither is, each with the mean colour of its samples in both shots; then the
median colour of the samples that pass, per shot (the calibration: read it before the runs).

A run where both fail is a place to look at: a metal over the poly (yellow in both: red 190 or more), an
edge line across it (dark: a few px), or ground between two poly ends (plain, 6 px or more). The tool does
not decide; a poly under metal fails everywhere and is read in the stripped shots. Run from the
repository's root or through tools/t.sh.

ext: for a rail's diagonal, whose drawn outline cannot be checked by a column test. For every row y from
Y0 to Y1 (STEP apart) and each metal shot: the westmost and the eastmost x between X0 and X1 at which a
5x5 mean is metal's yellow (red >= THR, default 190, and green >= 140), and how many px between them are
not (speckle, or an edge beneath); then, between bars, the darkest sample (3x3 mean of brightness) within
14 px outside each of the two: the centre of the metal's edge line, when nothing else lies there (on a
vertical rail it is about 7 px outside the bright extent). X0..X1 must hold only the one metal. Last: the drawn
metal's extent on that row (the plain metal items of the loaded trace files, merged: TRACE as tools/t.sh sets it), so the
difference is read off. Bare ground here is 160-170/137-150 in chip 2 and under 150 in chip 1.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = int(a[i + 1])
        del a[i:i + 2]
        return v
    return default


def ext(a):
    thr = take(a, '--thr', 190)
    if len(a) != 5:
        sys.exit(__doc__)
    y0, y1, step, x0, x1 = [int(v) for v in a]
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from shapely.geometry import box
    from shapely.ops import unary_union
    import tracelib
    geoms = [it.geom for it in tracelib.load().query(x0, y0, x1, y1) if it.layer == 'M' and not it.uncertain]
    drawn = unary_union(geoms) if geoms else None
    print('rows y %d-%d step %d, x %d-%d: metal when red >= %d and green >= 140 (5x5 mean)' % (y0, y1, step, x0, x1, thr))
    print('     y   chip 2 west-east (holes) |edge lines|   chip 1 west-east (holes) |edge lines|   drawn')
    ims = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]
    for y in range(y0, y1 + 1, step):
        line = ' %5d' % y
        for im in ims:
            xs = []
            for x in range(x0, x1 + 1):
                m = np.asarray(im[y - 2:y + 3, x - 2:x + 3, :3], dtype=float).reshape(-1, 3).mean(axis=0)
                if m[0] >= thr and m[1] >= 140:
                    xs.append(x)
            if xs:
                def dark(xa, xb):
                    best = None
                    for x in range(xa, xb + 1):
                        v = float(np.asarray(im[y - 1:y + 2, x - 1:x + 2, :3], dtype=float).mean())
                        if best is None or v < best[0]:
                            best = (v, x)
                    return best[1]
                line += '   %5d-%5d (%2d) |%5d %5d|' % (xs[0], xs[-1], xs[-1] - xs[0] + 1 - len(xs),
                                                         dark(xs[0] - 14, xs[0]), dark(xs[-1], xs[-1] + 14))
            else:
                line += '   none                        '
        if drawn is not None:
            g = drawn.intersection(box(x0, y, x1, y + 1))
            if g.is_empty:
                line += '  -'
            else:
                parts = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
                line += '  ' + ' '.join('%d-%d' % (q.bounds[0], q.bounds[2]) for q in parts if q.geom_type == 'Polygon')
        print(line)


def main():
    a = sys.argv[1:]
    mn = take(a, '--min', 4)
    b2 = take(a, '--b2', 74)
    g2 = take(a, '--g2', 133)
    g1 = take(a, '--g1', 100)
    if a and a[0] == 'ext':
        return ext(a[1:])
    if len(a) != 4 or a[0] not in ('v', 'h'):
        sys.exit(__doc__)
    c, p0, p1 = int(a[1]), int(a[2]), int(a[3])
    shots = {}
    for name, f in (('chip 2', 'metal.npy'), ('chip 1', 'metal1.npy')):
        shots[name] = np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r')
    pos = list(range(p0, p1 + 1))
    col = {}
    for name, im in shots.items():
        v = []
        for p in pos:
            if a[0] == 'v':
                patch = im[p - 1:p + 2, c - 1:c + 2, :3]
            else:
                patch = im[c - 1:c + 2, p - 1:p + 2, :3]
            v.append(np.asarray(patch, dtype=float).reshape(-1, 3).mean(axis=0))
        col[name] = np.array(v)
    ok = {'chip 2': (col['chip 2'][:, 2] < b2) & (col['chip 2'][:, 1] < g2),
          'chip 1': col['chip 1'][:, 1] < g1}
    axis = 'y' if a[0] == 'v' else 'x'
    print('poly centre line %s %d, %s %d-%d: chip 2 poly when blue < %d and green < %d, chip 1 when green < %d'
          % ('x' if a[0] == 'v' else 'y', c, axis, p0, p1, b2, g2, g1))
    for name in ('chip 2', 'chip 1'):
        m = np.median(col[name][ok[name]], axis=0) if ok[name].any() else np.zeros(3)
        print('  %s: %d of %d samples are poly; their median colour %d/%d/%d'
              % (name, ok[name].sum(), len(pos), m[0], m[1], m[2]))

    def runs(mask, label):
        out = []
        i = 0
        while i < len(pos):
            if mask[i]:
                j = i
                while j + 1 < len(pos) and mask[j + 1]:
                    j += 1
                if j - i + 1 >= mn:
                    c2 = col['chip 2'][i:j + 1].mean(axis=0)
                    c1 = col['chip 1'][i:j + 1].mean(axis=0)
                    out.append('  %s %d-%d  %3d px   chip 2 %3d/%3d/%3d   chip 1 %3d/%3d/%3d'
                               % (axis, pos[i], pos[j], j - i + 1, c2[0], c2[1], c2[2], c1[0], c1[1], c1[2]))
                i = j + 1
            else:
                i += 1
        print('%s: %s' % (label, 'none' if not out else ''))
        for o in out:
            print(o)

    runs(~ok['chip 2'] & ~ok['chip 1'], 'not poly in BOTH shots (%d px or more)' % mn)
    runs(~ok['chip 2'] & ok['chip 1'], 'not poly in chip 2 only')
    runs(ok['chip 2'] & ~ok['chip 1'], 'not poly in chip 1 only')


if __name__ == '__main__':
    main()
