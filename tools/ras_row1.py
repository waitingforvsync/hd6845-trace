#!/usr/bin/env python3
"""Rows through a junction at 1 px, several rows side by side, one shot at a time (text).

usage: ras_row1.py SHOT X0 X1 Y [Y ...] [--half 2]
       SHOT: metal, metal1 (the two metal shots), acid, acid1, acid1b (the stripped shots,
       in the metal shot's frame as tools/px.py reads them)

For each x from X0 to X1 one line: for each row Y the mean colour over 2*half+1 px across the
row, as R/G/B, and a class letter: p orange or red-brown (red - green > 30, blue < 70: poly in
the open in the metal shots and in chip 2's stripped shot), g ground or field (red - green
under 16, red over 95), . dark (red under 95), blank otherwise. For comparing a doubtful strip
end with a certain join and a certain gap of the same build, row by row (tracing guide, trap 46).
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# the files tools/px.py reads
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}

def main():
    a = sys.argv[1:]
    half = 2
    if '--half' in a:
        i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
    shot, x0, x1 = a[0], int(a[1]), int(a[2])
    ys = [int(v) for v in a[3:]]
    arr = np.load(os.path.join(ROOT, 'cache', F[shot]), mmap_mode='r')
    print('    x  ' + ''.join('y %-14d' % y for y in ys))
    for x in range(x0, x1 + 1):
        s = '%5d  ' % x
        for y in ys:
            r, g, b = np.asarray(arr[y - half:y + half + 1, x, :3]).astype(float).mean(axis=0)
            c = 'p' if r - g > 30 and b < 70 and r >= 95 else 'g' if r - g < 16 and r >= 95 else '.' if r < 95 else ' '
            s += '%3d/%3d/%3d %s  ' % (r, g, b, c)
        print(s)

main()
