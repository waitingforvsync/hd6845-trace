#!/usr/bin/env python3
"""Poly drawn between two diffusions with no channel under it: the places to look at for a gate read as a wire.

usage: .venv/bin/python tools/cdp1_legs.py [FILE ...] [--gap N] [--all]

For every rectangle `P x0,y0:x1,y1` of a trace file (default: every trace/*.txt but decode.txt, whose
array is read by measurement) it looks for a diffusion rectangle that ends 0..N px (default 16) from one
long side and another that begins 0..N px from the other, both beside the same 20 px or more of the poly,
with no drawn diffusion under that stretch. That is how `cdp1_nor`'s gate leg was drawn until run 5
(2027-01-02): over field, the VSS band ending short of it on one side and a "dead-end" stub of the output
line beginning beyond it on the other; it lies over the active area and is a gate (`notes/blocks/cdp1.md`,
"Run 5", piece `nor`). `git show 69b38a9d:trace/cdp1.txt > F; tools/cdp1_legs.py F` lists that leg.

A hit is a place to look at, not a finding: most are a poly passing between two boxes over field. What
decides is the clean shot down the poly where a metal protects it (channel-bright against the same poly
over certain field, and an edge line crossing the poly where the active area ends), and one thin line, not
two with ground between, on each flank. Only rectangles are read: polygons and paths (`P x,y xN w=`) are
not, and a cell's shapes are tested at the master's place only.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rects(path):
    r = {'P': [], 'D': []}
    for n, l in enumerate(open(path), 1):
        m = re.match(r'\??([PD]) (\d+),(\d+):(\d+),(\d+)', l)
        if m:
            x0, y0, x1, y1 = [int(v) for v in m.groups()[1:]]
            r[m.group(1)].append((n, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
    return r


def scan(path, gap):
    r = rects(path)
    hits = {}
    for pn, px0, py0, px1, py1 in r['P']:
        for vert in (True, False):
            if vert:
                a0, a1, b0, b1 = py0, py1, px0, px1          # a: along the poly, b: across it
            else:
                a0, a1, b0, b1 = px0, px1, py0, py1
            if a1 - a0 < 30 or b1 - b0 > 40:
                continue

            def ab(d):
                return (d[2], d[4], d[1], d[3]) if vert else (d[1], d[3], d[2], d[4])
            lo_side = [d for d in r['D'] if 0 <= b0 - ab(d)[3] <= gap and min(a1, ab(d)[1]) - max(a0, ab(d)[0]) >= 20]
            hi_side = [d for d in r['D'] if 0 <= ab(d)[2] - b1 <= gap and min(a1, ab(d)[1]) - max(a0, ab(d)[0]) >= 20]
            for w in lo_side:
                for e in hi_side:
                    lo, hi = max(a0, ab(w)[0], ab(e)[0]), min(a1, ab(w)[1], ab(e)[1])
                    if hi - lo < 20:
                        continue
                    under = [d for d in r['D'] if min(b1, ab(d)[3]) - max(b0, ab(d)[2]) > 0
                             and min(hi, ab(d)[1]) - max(lo, ab(d)[0]) > 0]
                    if not under:
                        k = (pn, vert)
                        old = hits.get(k)
                        if old is None or hi - lo > old[1] - old[0]:
                            hits[k] = (lo, hi, w[0], e[0], (px0, py0, px1, py1))
    return hits


def main():
    a = sys.argv[1:]
    gap = 16
    if '--gap' in a:
        i = a.index('--gap')
        gap = int(a[i + 1])
        del a[i:i + 2]
    files = [x for x in a if not x.startswith('--')]
    if not files:
        files = [f for f in sorted(glob.glob(os.path.join(ROOT, 'trace', '*.txt'))) if not f.endswith('decode.txt')]
    total = 0
    for f in files:
        hits = scan(f, gap)
        if not hits:
            continue
        print('%s: %d' % (os.path.relpath(f, ROOT) if os.path.isabs(f) else f, len(hits)))
        for (pn, vert), (lo, hi, wn, en, p) in sorted(hits.items()):
            print('   line %-5d P %d,%d:%d,%d  %s %d-%d between the D of line %d and of line %d' % (
                pn, p[0], p[1], p[2], p[3], 'y' if vert else 'x', lo, hi, wn, en))
        total += len(hits)
    print('total: %d' % total)


if __name__ == '__main__':
    main()
