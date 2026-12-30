#!/usr/bin/env python3
"""Re-read item R23 in the left column: what lies beyond each end of a rail gate's drawn channel.

usage: tools/t.sh larr larr_r23.py REGEX [--pad N] [--off N] [--layers a,b] [--ybox Y0 Y1] [--xbox X0 X1]
       .venv/bin/python tools/larr_r23.py REGEX ...          (every trace file loaded)

For every transistor of the extraction whose gate net's name matches REGEX (re.fullmatch), and
whose channel box begins in y Y0..Y1 and x X0..X1 if --ybox and --xbox are given, prints the channel box and then three
cuts along the gate (tools/wl_edges.py's listing: the dark lines and the mean colour between
them), from N px (--pad, default 60) before the drawn channel to N px beyond it: one --off px
(default 10) outside the channel on each side of the gate, and one down the gate's middle.
A second patch of the same device beyond the rail would show as diffusion on both flanks of the
gate there (chip 2's stripped shot: red over green by 13 or more; field 0-4 or negative), closed
by edge lines.  Under and right beside a thin metal that shot shows the metal's ghost (tracing
guide, trap 40): read the metal shots and the clean shot there.  A gate that runs across the
page (box wider than tall) is cut along rows, one that runs down it along columns.
"""
import os
import re
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import netlist


def main():
    a = sys.argv[1:]
    pad, off, layers, yb = 60, 10, 'metal,acid', None
    for k in ('--pad', '--off', '--layers'):
        if k in a:
            i = a.index(k)
            v = a[i + 1]
            del a[i:i + 2]
            if k == '--pad':
                pad = int(v)
            elif k == '--off':
                off = int(v)
            else:
                layers = v
    if '--ybox' in a:
        i = a.index('--ybox')
        yb = (int(a[i + 1]), int(a[i + 2]))
        del a[i:i + 3]
    xb = None
    if '--xbox' in a:
        i = a.index('--xbox')
        xb = (int(a[i + 1]), int(a[i + 2]))
        del a[i:i + 3]
    rx = re.compile(a[0])
    n = netlist.Netlist()
    here = os.path.dirname(os.path.abspath(__file__))
    ts = [t for t in n.transistors if rx.fullmatch(n.nm(t.gate))]
    ts.sort(key=lambda t: (t.geom.bounds[1], t.geom.bounds[0]))
    for t in ts:
        x0, y0, x1, y1 = [int(round(v)) for v in t.geom.bounds]
        if yb and not (yb[0] <= y0 <= yb[1]):
            continue
        if xb and not (xb[0] <= x0 <= xb[1]):
            continue
        print(f'== t{t.id} gate {n.nm(t.gate)}  x {x0}-{x1}  y {y0}-{y1}  W/L {t.w:.0f}/{t.l:.0f}  '
              f'{n.nm(t.c1)} <-> {n.nm(t.c2)}')
        sys.stdout.flush()
        if x1 - x0 >= y1 - y0:
            cuts = [('row', y0 - off, x0 - pad, x1 + pad), ('row', (y0 + y1) // 2, x0 - pad, x1 + pad),
                    ('row', y1 + off, x0 - pad, x1 + pad)]
        else:
            cuts = [('col', x0 - off, y0 - pad, y1 + pad), ('col', (x0 + x1) // 2, y0 - pad, y1 + pad),
                    ('col', x1 + off, y0 - pad, y1 + pad)]
        for m, c, p0, p1 in cuts:
            subprocess.run([sys.executable, os.path.join(here, 'wl_edges.py'), m, str(c), str(p0), str(p1),
                            '--layers', layers])


if __name__ == '__main__':
    main()
