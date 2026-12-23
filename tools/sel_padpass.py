#!/usr/bin/env python3
"""Every contact of one trace file that the drawn metal of another item passes closely (trap 16, R11).

usage: .venv/bin/python tools/sel_padpass.py [--file sel] [--r 34]      (run without TRACE: all files loaded)

tools/padjoin.py lists the contacts that two drawn metals touch. This lists the other half of trap 16's
shape: a contact with a drawn metal that does NOT touch it (nor any metal that is on it) within --r px.
In a track field at a 43 px pitch that is nearly every pad, so the list is a worklist of rows to profile
(tools/px.py row/col through the pad toward the neighbour: ring, bare ground, the neighbour's edge line),
not a list of suspects. Distances are between drawn shapes, and a path with a corner counts by its real
outline, not its bounding box.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', default='sel')
    ap.add_argument('--r', type=float, default=34)
    a = ap.parse_args()
    tr = tracelib.load()
    metals = [it for it in tr.items if it.layer == 'M']
    n = 0
    for c in tr.items:
        if c.layer != 'C' or a.file + '.txt' not in str(c.src):
            continue
        on = [m for m in metals if m.geom.intersects(c.geom)]
        near = [m for m in metals if m not in on and m.geom.distance(c.geom) <= a.r
                and not any(m.geom.intersects(o.geom) for o in on)]
        if not near:
            continue
        n += 1
        ctr = c.geom.centroid
        print(f"{round(ctr.x)},{round(ctr.y)}  {c.src}  on: {', '.join(str(o.src) for o in on) or '-'}")
        for m in near:
            print(f"    {m.geom.distance(c.geom):3.0f} px  M {m.src}")
    print(f"{n} contacts of trace/{a.file}.txt with another drawn metal within {a.r:g} px")


if __name__ == '__main__':
    main()
