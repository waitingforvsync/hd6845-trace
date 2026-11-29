#!/usr/bin/env python3
"""Look all round every pad of a trace file, as text (tracing guide, trap 32; re-read item R43).

usage: tl6_padround.py [BLOCK] [--pad X,Y ...] [--region X0,Y0:X1,Y1] [--flag] [--from D] [--to D] [--step N]
       (run from the repository's root; BLOCK default tl6: the contacts `C` of trace/BLOCK.txt;
       --region: the contacts of EVERY trace file inside the rectangle, each with its file;
       --flag: print only the sides on which a crude rule disagrees with the drawing: metal in both
       chips on three or more of the samples 22-34 px out and no metal drawn, or the reverse; poly
       (o in both metal shots, or P in the clean shot, on three or more of them) and no poly drawn,
       or the reverse. The rule is crude on purpose: a hit is a place to read, not a finding)

For every contact, and for each of its four sides (N, E, S, W), it samples the line through the
contact's centre from --from (14) to --to (74) px out, every --step (4) px. Each sample is the median of
a patch 7 px across the line and 3 px along it. One character per sample, four strings per side:

  m2  chip-2 metal shot:    M metal (red > 177 and green > 128, the follower's test), o open poly
                            (red - green > 35 and blue < 80), . anything else (edge lines, bare ground)
  m1  chip-1 metal shot:    M the same test, o open poly (red > 120, green < 100, blue < 60), . else
  a2  chip-2 stripped shot: red minus green / 5 as a hex digit (field 0-4, poly 8-F), - where negative
  cl  clean shot (acid1b):  P poly under metal (cream: red > 205, green > 150), p poly in the open
                            (red - green > 25, red < 195, blue < 110), k pink (field under metal:
                            red > 170, red - green > 45, blue > 110), g green over red, . anything else

and then what EVERY trace file draws on that side at 30 px from the centre: `M` a metal item, `P` a poly
item, `-` neither. The strings start inside the pad (its poly square reaches about 17 px, its ring about
20 px) so that the pad's own edge shows.

How to read it. A metal that leaves the pad on a side is M without a break from the ring outward in both
chips; a neighbouring track 43 px away shows as M only from about 36 px. A poly that leaves in the open
is o in both metal shots and 8-F in a2; under a metal it is P in the clean shot. A side on which the
photos show a wire and the trace draws none (or the other way round) is a place to look at on a view.
An aid, not a proof: thin metal over a poly's edge fails the metal test (trap 19), the stripped shot
reads a metal's ghost as poly-coloured (trap 40), and the colours drift (trap 1).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def ld(n):
    return np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


DIRS = (('N', 0, -1), ('E', 1, 0), ('S', 0, 1), ('W', -1, 0))


def patch(arr, x, y, dx, dy):
    if dx:      # moving along x: 3 along, 7 across
        v = arr[y - 3:y + 4, x - 1:x + 2, :3]
    else:
        v = arr[y - 1:y + 2, x - 3:x + 4, :3]
    return np.median(np.asarray(v).reshape(-1, 3).astype(float), axis=0)


def main():
    a = sys.argv[1:]
    d0 = int(take(a, '--from', 14))
    d1 = int(take(a, '--to', 74))
    st = int(take(a, '--step', 4))
    pads = []
    while '--pad' in a:
        i = a.index('--pad')
        pads.append(tuple(map(int, a[i + 1].split(','))))
        del a[i:i + 2]
    flag = '--flag' in a
    if flag:
        a.remove('--flag')
    region = take(a, '--region', None)
    blk = a[0] if a else 'tl6'
    import tracelib
    from shapely.geometry import Point
    os.environ.pop('TRACE', None)
    tr = tracelib.Trace()
    src = {}
    if region:
        (rx0, ry0), (rx1, ry1) = [tuple(map(int, t.split(','))) for t in region.split(':')]
        for it in tr.items:
            if it.layer == 'C':
                c = it.geom.centroid
                if rx0 <= c.x <= rx1 and ry0 <= c.y <= ry1:
                    q = (int(round(c.x)), int(round(c.y)))
                    pads.append(q)
                    src[q] = os.path.basename(it.src.split(' ')[0])
        pads.sort(key=lambda p: (p[1], p[0]))
    elif not pads:
        path = os.path.join(ROOT, 'trace', blk + '.txt')
        for it in tr.items:
            if it.layer == 'C' and os.path.abspath(it.src.split(':')[0]) == os.path.abspath(path):
                c = it.geom.centroid
                pads.append((int(round(c.x)), int(round(c.y))))
        pads.sort(key=lambda p: (p[1], p[0]))
    M2, M1, A2, CL = ld('metal.npy'), ld('metal1.npy'), ld('acid_aligned.npy'), ld('acid1b.npy')
    ds = list(range(d0, d1 + 1, st))
    print('distances from the centre: %s' % ' '.join(map(str, ds)))
    near = [i for i, d in enumerate(ds) if 22 <= d <= 34]
    for (x, y) in pads:
        head = 'pad (%d,%d) %s' % (x, y, src.get((x, y), ''))
        if not flag:
            print(head)
        for nm, dx, dy in DIRS:
            s2 = s1 = sa = sc = ''
            for d in ds:
                px, py = x + dx * d, y + dy * d
                r, g, b = patch(M2, px, py, dx, dy)
                s2 += 'M' if r > 177 and g > 128 else 'o' if r - g > 35 and b < 80 else '.'
                r, g, b = patch(M1, px, py, dx, dy)
                s1 += 'M' if r > 177 and g > 128 else 'o' if r > 120 and g < 100 and b < 60 else '.'
                r, g, b = patch(A2, px, py, dx, dy)
                v = (r - g) / 5
                sa += '-' if v < 0 else '%X' % min(15, int(v))
                r, g, b = patch(CL, px, py, dx, dy)
                sc += ('P' if r > 205 and g > 150 else 'p' if r - g > 25 and r < 195 and b < 110
                       else 'k' if r > 170 and r - g > 45 and b > 110 else 'g' if g > r else '.')
            p = Point(x + dx * 30, y + dy * 30)
            drawn = ''
            for lay in 'MP':
                hit = [it for it in tr.query(p.x - 1, p.y - 1, p.x + 1, p.y + 1)
                       if it.layer == lay and it.geom.contains(p)]
                drawn += lay if hit else '-'
            line = '  %s  m2 %s  m1 %s  a2 %s  cl %s  drawn %s' % (nm, s2, s1, sa, sc, drawn)
            if flag:
                sm = sum(1 for i in near if s2[i] == 'M' and s1[i] == 'M') >= 3
                sp = (sum(1 for i in near if s2[i] == 'o' and s1[i] == 'o') >= 3
                      or sum(1 for i in near if sc[i] == 'P') >= 3)
                if sm == (drawn[0] == 'M') and sp == (drawn[1] == 'P'):
                    continue
                print(head)
            print(line)


if __name__ == '__main__':
    main()
