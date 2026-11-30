#!/usr/bin/env python3
"""A small rectangle of the die as five text maps side by side, one per shot, at a fine step.

usage: eof_map5.py X0 Y0 X1 Y1 [STEP]      (STEP default 2 px; each sample a 2x2 mean)

  1. chip-2 metal shot, red / 16 as a hex digit
  2. chip-1 metal shot, the same
  3. chip-2 stripped shot (acid), (red - green) / 4 as a hex digit
  4. chip-1 stripped shot with fringes (acid1), the same
  5. chip-1 clean shot (acid1b), the same
In maps 3-5 '-' is green over red by 1-8 and '=' by 9 or more.

tools/textmap.py with the chip-1 stripped shot added and a finer step: for comparing one small
feature (a box under a thin metal, a pad) with a control of the same build, row by row. The digit
ranges drift across the die: read the control with the same command (tracing guide, traps 1, 26).
Note that pink field under metal reads high in map 5 (red far over green), like salmon poly.
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main():
    if len(sys.argv) < 5: sys.exit(__doc__)
    x0, y0, x1, y1 = map(int, sys.argv[1:5]); st = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    arrs = [np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')
            for n in ('metal.npy', 'metal1.npy', 'acid_aligned.npy', 'acid1.npy', 'acid1b.npy')]
    xs = list(range(x0, x1, st))
    print('x %d..%d step %d | metal R/16 | metal1 R/16 | acid (R-G)/4 | acid1 (R-G)/4 | acid1b (R-G)/4 ; - greener by 1-8, = by 9+' % (x0, xs[-1], st))
    def ch(v):
        return '=' if v < -8 else '-' if v < 0 else '%X' % min(15, int(v / 4))
    for y in range(y0, y1, st):
        out = []
        for i, a in enumerate(arrs):
            s = ''
            for x in xs:
                p = np.asarray(a[y - 1:y + 1, x - 1:x + 1, :3]).reshape(-1, 3).mean(0)
                s += ('%X' % min(15, int(p[0] / 16))) if i < 2 else ch(float(p[0]) - float(p[1]))
            out.append(s)
        print('%5d ' % y + ' | '.join(out))
main()
