#!/usr/bin/env python3
"""Metal that no file draws, in a box: patches bright as metal in BOTH metal shots outside every drawn metal.

usage: .venv/bin/python tools/rdp3_mundrawn.py X0 Y0 X1 Y1 [--grow 6] [--min 80]     (no TRACE: all files)

A line drawn as ending on a pad may run on beyond it, and an arm or a second line at a pad may be in no file
(tracing guide, traps 12, 14, 32, 41). This rasterises every drawn metal that touches the box, grown by --grow
px (edges are uncertain, and pads bulge), tests every other pixel with the follower's metal test on a 3x3 mean
(red > 177 and green > 128) in chip 2 AND chip 1, and prints each connected patch of --min px2 or more: its
box, area, and the nearest drawn metal with its distance. A patch is a place to look at, not a finding:
bright bare ground passes in one chip only and is dropped by the AND; a pad wider than its drawn metal, or a
rail drawn too narrow, gives a sliver along the drawn metal's edge (distance 0-2).
"""
import os
import sys
import numpy as np
from scipy import ndimage
import shapely
from shapely.geometry import box as sbox

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    grow = float(a.pop(a.index('--grow') + 1)) if '--grow' in a else 6
    mn = int(a.pop(a.index('--min') + 1)) if '--min' in a else 80
    for f in ('--grow', '--min'):
        if f in a:
            a.remove(f)
    x0, y0, x1, y1 = map(int, a[:4])
    tr = tracelib.load()
    bx = sbox(x0, y0, x1, y1)
    metals = [it for it in tr.items if it.layer == 'M' and it.geom.intersects(bx)]
    yy, xx = np.mgrid[y0:y1, x0:x1]
    drawn = np.zeros(yy.shape, bool)
    for m in metals:
        g = m.geom.buffer(grow)
        b = g.bounds
        sl = (slice(max(0, int(b[1]) - y0), max(0, int(b[3]) + 2 - y0)), slice(max(0, int(b[0]) - x0), max(0, int(b[2]) + 2 - x0)))
        if yy[sl].size:
            drawn[sl] |= shapely.contains_xy(g, xx[sl], yy[sl])
    bright = np.ones(yy.shape, bool)
    for n in ('metal', 'metal1'):
        arr = np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r')
        v = np.asarray(arr[y0 - 1:y1 + 1, x0 - 1:x1 + 1, :2]).astype(float)
        v = ndimage.uniform_filter(v, size=(3, 3, 1))[1:-1, 1:-1]
        bright &= (v[..., 0] > 177) & (v[..., 1] > 128)
    lab, n = ndimage.label(bright & ~drawn)
    k = 0
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        area = int((lab[sl] == i).sum())
        if area < mn:
            continue
        k += 1
        bb = (x0 + sl[1].start, y0 + sl[0].start, x0 + sl[1].stop - 1, y0 + sl[0].stop - 1)
        p = sbox(*bb)
        near = min(metals, key=lambda m: m.geom.distance(p)) if metals else None
        print(f"{bb[0]}-{bb[2]} x {bb[1]}-{bb[3]}  {area} px2  nearest drawn metal: "
              f"{str(near.src).replace('trace/', '') if near else '-'} at {near.geom.distance(p):.0f} px")
    print(f"{k} patches of {mn} px2 or more in {x0}-{x1} x {y0}-{y1} (grow {grow:g})")


if __name__ == '__main__':
    main()
