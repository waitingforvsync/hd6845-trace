#!/usr/bin/env python3
"""Channel boxes of a package's transistors (re-read item R23 in `tc1`, 2026-12-28).

usage: tools/t.sh tc1 tc1_r23.py

Prints, for every transistor the extraction finds in the loaded trace, the bounding box
of its channel (the poly-over-diffusion overlap), its gate and channel nets and W/L, so
that a profile along the gate row can be placed beyond each end of the drawn channel.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import netlist


def main():
    n = netlist.Netlist()
    for t in n.transistors:
        x0, y0, x1, y1 = t.geom.bounds
        print(f't{t.id:<3} x {x0:6.0f}-{x1:6.0f}  y {y0:6.0f}-{y1:6.0f}  W/L {t.w:5.0f}/{t.l:3.0f}  '
              f'{t.kind or "-":5} gate {n.nm(t.gate):14} {n.nm(t.c1)} <-> {n.nm(t.c2)}')


if __name__ == '__main__':
    main()
