#!/usr/bin/env python3
"""A small rectangle of one shot as two text maps at 1 or 2 px: brightness and colour class.

usage: fld_map.py LAYER X0 Y0 X1 Y1 [STEP] [--r N]
       LAYER  metal, metal1, acid, acid1, acid1b (the aligned shots, as tools/px.py reads them)
       STEP   default 2 px; --r N the half-size of the patch each sample is the mean of
              (default 0: the raw pixel; 1 = 3x3)

Map 1, brightness: (R+G+B)/3 in steps of 8 as one character 0-9 A-V (0 = black, V = 248 up).
       An outline is a run of low characters; a single weak line dips by 3-6 steps only.
Map 2, colour class, for the clean shot under metal and the stripped shots:
       #  dark: brightness under 90 (an outline, an edge line)
       p  pink: red 160 up and green - blue under 18 (the clean shot's field under metal)
       t  tan, cream or salmon: red 160 up and green - blue 18 up (diffusion or poly under metal)
       g  green over red by 5 or more (a contact hole, open ground, open diffusion)
       .  anything else (half-dark, the flank of a line)
Each row is headed by its y; the column header gives x at every tenth sample.

Written for fld run 2 (2026-12-22) to read the bands between a load's tie box and the
diffusion beside it at 1 px, with a certain field gap of the same shot as the control
(tracing guide, traps 42 and 46). The classes are a reading aid: quote tools/px.py numbers
for anything that decides a connection.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy',
         'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}        # the same files as tools/px.py
CH = '0123456789ABCDEFGHIJKLMNOPQRSTUV'


def main():
    a = sys.argv[1:]
    r = 0
    if '--r' in a:
        i = a.index('--r')
        r = int(a[i + 1])
        del a[i:i + 2]
    if len(a) < 5 or a[0] not in FILES:
        sys.exit(__doc__)
    lay = a[0]
    x0, y0, x1, y1 = map(int, a[1:5])
    st = int(a[5]) if len(a) > 5 else 2
    p = os.path.join(ROOT, 'cache', FILES[lay])
    if not os.path.exists(p):
        sys.exit(f'{p} is missing (tools/prepare.py, tools/align.py)')
    im = np.load(p, mmap_mode='r')
    xs = list(range(x0, x1 + 1, st))
    ys = list(range(y0, y1 + 1, st))
    head = ''.join(str(x)[-2] if (i % 10 == 0) else ' ' for i, x in enumerate(xs))
    head2 = ''.join(str(x)[-1] if (i % 10 == 0) else ' ' for i, x in enumerate(xs))
    print(f'{lay}  x {x0}-{xs[-1]} step {st}, y {y0}-{ys[-1]}   (first column x = {x0})')
    print('      ' + head + '   ' + head)
    print('      ' + head2 + '   ' + head2)
    for y in ys:
        b = ''
        c = ''
        for x in xs:
            px = np.asarray(im[y - r:y + r + 1, x - r:x + r + 1, :3], dtype=float).reshape(-1, 3).mean(0)
            R, G, B = px
            m = (R + G + B) / 3
            b += CH[min(31, int(m) // 8)]
            if m < 90:
                c += '#'
            elif G >= R + 5:
                c += 'g'
            elif R >= 160 and G - B < 18:
                c += 'p'
            elif R >= 160:
                c += 't'
            else:
                c += '.'
        print(f'{y:5d} {b}   {c}')


if __name__ == '__main__':
    main()
