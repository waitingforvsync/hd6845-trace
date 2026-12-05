#!/usr/bin/env python3
"""Is a horizontal poly row unbroken? One line per x along the row, as text.

usage: eof_rowpoly.py Y0 Y1 X0 X1 [STEP]     (the row's two edge lines at about Y0 and Y1; STEP default 4)

For each x: the mean colour over the row's inner rows (Y0+4 .. Y1-4) in both metal shots, chip 2's
stripped shot and chip 1's clean shot, and a class per shot:
  chip-2 metal:  M metal over it (red > 177, green > 128), d dark (red < 115: an edge line, or a
                 metal's edge lying on the row; NOT evidence of poly), p open poly (blue < 70,
                 green < 135), g plain ground (blue >= 80, green >= 135), ? neither
  chip-1 metal:  M (red > 177, green > 128), d dark (red < 100), p (green < 100), g (green >= 110), ?
  chip-2 stripped: p red - green >= 25, f red - green < 10, ? between
  clean:         P poly under metal, cream or salmon (red > 170, red - green >= 30, green - blue >= 18:
                 without the last, pink field under a metal read P too and a break under a metal could
                 not show; corrected in run 99, 2026-12-05), o open poly, dark
                 red-brown (red < 150, red - green >= 10, blue < 80), k pink (red > 170, green - blue
                 < 18), G greener than red, ? other
A break in the row is a stretch that reads ground / field in the shots where the row is open
(tracing guide, traps 33 and 34); under a metal only the clean shot's P against k says anything.
Lines are printed only where some shot does not read poly; the last line counts the rest.
Where both metal shots read d the row is seen in the clean shot alone (review round 94 of `eof`:
the first form of this tool had no lower bound on p and counted such samples as poly in every shot).
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')
def main():
    if len(sys.argv) < 5: sys.exit(__doc__)
    y0, y1, x0, x1 = map(int, sys.argv[1:5]); st = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    m, m1, a, c = ld('metal.npy'), ld('metal1.npy'), ld('acid_aligned.npy'), ld('acid1b.npy')
    ok = 0
    for x in range(x0, x1, st):
        v = [np.asarray(t[y0 + 4:y1 - 3, x:x + st, :3]).reshape(-1, 3).mean(0) for t in (m, m1, a, c)]
        r, g, b = v[0]; k2 = 'M' if r > 177 and g > 128 else 'd' if r < 115 else 'p' if b < 70 and g < 135 else 'g' if b >= 80 and g >= 135 else '?'
        r, g, b = v[1]; k1 = 'M' if r > 177 and g > 128 else 'd' if r < 100 else 'p' if g < 100 else 'g' if g >= 110 else '?'
        r, g, b = v[2]; ka = 'p' if r - g >= 25 else 'f' if r - g < 10 else '?'
        r, g, b = v[3]; kc = 'P' if r > 170 and r - g >= 30 and g - b >= 18 else 'o' if r < 150 and r - g >= 10 and b < 80 else 'k' if r > 170 and g - b < 18 else 'G' if g > r else '?'
        s = k2 + k1 + ka + kc
        if (k2 in 'pM') and (k1 in 'pM') and kc in 'Po' and (ka == 'p' or k2 == 'M' or kc == 'P'):
            ok += 1; continue
        print('%5d  %s   m %3d %3d %3d  m1 %3d %3d %3d  acid %3d %3d %3d  clean %3d %3d %3d' % ((x, s) + tuple(int(t) for q in v for t in q)))
    print('%d samples read poly in every shot' % ok)
main()
