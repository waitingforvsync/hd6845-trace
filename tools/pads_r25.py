#!/usr/bin/env python3
"""A gate finger's end, as text (pads run 4, re-read item R25): where the poly ends, and where a diffusion
edge crosses it.

usage: pads_r25.py XC Y0 Y1 [--flank D] [--step N]

Down the column XC (a finger's centre line) from Y0 to Y1, one line per sample (3x3 means): red of chip 2's
and chip 1's metal shots on the centre line (open poly is orange, red 150-185; an edge line under or across
it is dark, red under about 100; bare ground is plain, red 140-175 with green within about 40 of red), red
minus green of chip 2's stripped shot on the centre line (poly 25-60, diffusion 10-25, field 5 or less),
and the same red minus green on the two flanks, XC-D and XC+D (default D 22: clear of a 24 px finger and of
its edge lines), which says what lies either side: diffusion or field. Columns marked `*` are dark in both
metal shots (an edge line). It only prints the photos' numbers: what a line is, is read against a control
(a finger's stretch that is certainly over the active area, and field beside the cell).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    d, st = 22, 2
    if '--flank' in a:
        i = a.index('--flank'); d = int(a[i + 1]); del a[i:i + 2]
    if '--step' in a:
        i = a.index('--step'); st = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 3:
        sys.exit(__doc__)
    xc, y0, y1 = map(int, a)
    L = {n: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r')
         for n, f in (('metal', 'metal.npy'), ('metal1', 'metal1.npy'), ('acid', 'acid_aligned.npy'))}

    def m(n, x, y):
        return L[n][y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).mean(0)
    print('    y  metal R/G  metal1 R/G  acid r-g: centre  west(%d) east(%d)' % (xc - d, xc + d))
    for y in range(y0, y1 + 1, st):
        c2, c1 = m('metal', xc, y), m('metal1', xc, y)
        rg = [m('acid', x, y) for x in (xc, xc - d, xc + d)]
        print('%5d  %3d/%3d    %3d/%3d      %4d  %4d  %4d  %s' % (
            y, c2[0], c2[1], c1[0], c1[1], rg[0][0] - rg[0][1], rg[1][0] - rg[1][1], rg[2][0] - rg[2][1],
            '*' if c2[0] < 100 and c1[0] < 100 else ''))


if __name__ == '__main__':
    main()
