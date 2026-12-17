#!/usr/bin/env python3
"""What a supply metal reaches by drawn metal alone, without the rule that joins every label `vss` / `vcc`.

usage: amr_supply.py X,Y [X,Y ...]     the connected piece of drawn metal that holds each point
       amr_supply.py --list vss|vcc     every piece that carries that label, largest first: how many
                                        separate pieces the trace still has of one supply

The extraction joins all metal labelled `vss` (or `vcc`), so it cannot say which rails are really drawn
through to the pad. This unions the metal items of every trace file (uncertain ones apart) and prints, for the
piece at each point: its bounding box, its area, how many metal items it takes in, how many contacts lie on
it, the supply labels on it, and which files its metal comes from. Written for amr run 5 (2026-12-17).
"""
import collections
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import tracelib
from shapely.geometry import Point
from shapely.ops import unary_union
from shapely.strtree import STRtree


def main():
    tr = tracelib.load()
    metal = [i for i in tr.items if i.layer == 'M' and not i.uncertain]
    u = unary_union([i.geom for i in metal])
    parts = list(getattr(u, 'geoms', [u]))
    tree = STRtree(parts)
    owner = [int(tree.query(i.geom.representative_point(), predicate='intersects')[0]) for i in metal]
    labels = [l for l in tr.labels if l.layer == 'M' and l.name in ('vss', 'vcc')]
    if sys.argv[1:2] == ['--list']:
        seen = collections.Counter()
        for l in labels:
            if l.name == sys.argv[2]:
                seen.update(int(k) for k in tree.query(Point(l.x, l.y), predicate='intersects')[:1])
        print(len(seen), 'pieces of metal labelled', sys.argv[2])
        for k, n in sorted(seen.items(), key=lambda t: -parts[t[0]].area):
            print([round(v) for v in parts[k].bounds], f'area {parts[k].area:.0f}', f'{n} labels')
        return
    done = {}
    for a in sys.argv[1:]:
        x, y = map(float, a.split(','))
        hit = tree.query(Point(x, y), predicate='intersects')
        if not len(hit):
            print(a, 'no metal drawn')
            continue
        k = int(hit[0])
        if k in done:
            print(a, 'the same piece as', done[k])
            continue
        done[k] = a
        files = collections.Counter(i.src.split(' ')[0].split(':')[0] for i, o in zip(metal, owner) if o == k)
        names = collections.Counter(l.name for l in labels if parts[k].intersects(Point(l.x, l.y)))
        con = sum(1 for i in tr.items if i.layer == 'C' and parts[k].intersects(i.geom.centroid))
        print(a, 'piece', [round(v) for v in parts[k].bounds], f'area {parts[k].area:.0f}', f'{sum(files.values())} items',
              f'{con} contacts', 'labels', dict(names))
        print('   files:', ' '.join(f'{f}:{n}' for f, n in files.most_common()))


if __name__ == '__main__':
    main()
