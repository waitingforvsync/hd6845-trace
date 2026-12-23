#!/usr/bin/env python3
"""Cuts across a bundle of parallel rows (or columns) as one text table: does a row step a track?

usage: rab_cuts.py v Y0 Y1 STEP X [X ...] [--layer acid1b|acid|acid1|metal|metal1] [--half N]
       rab_cuts.py h X0 X1 STEP Y [Y ...] [...]

`v`: one column of the table for each X (a cut down the die at that x), one line for each y from
Y0 to Y1 in steps of STEP; `h`: one column for each Y, one line for each x. Each sample is the
mean of a patch STEP px along the cut and 2*N+1 px across it (--half, default 3).

One character per sample, as tools/textmap.py prints them:
  acid1b (default), acid1: (red - green) / 8 as a hex digit, 'g' where green exceeds red, '.' where
          red is over 170 and green - blue under 18 (pink: field under metal in the clean shot);
          under metal poly reads 5-9, diffusion 2-3; in the open poly reads 4-8 and dark.
  acid:   (red - green) / 2 as a hex digit, '-' where green exceeds red (field 0-2, poly F).
  metal, metal1: red / 16 as a hex digit (metal C-E, bare ground 7-A, edges 2-6).

A bundle that runs straight has its rows at the same y in every column of the table, and as many
rows in the last column as in the first (tracing guide, trap 10). The colours drift across the
die: read a certain row of the same bundle as the control (trap 1). Written for Re-read item R13
in `rab` (the cross-under beneath the supply metal x 11280-11600, the staircases).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def cls(p, layer):
    r, g, b = (float(v) for v in p)
    if layer in ('metal', 'metal1'):
        return '%X' % min(15, int(r // 16))
    if layer == 'acid':
        return '-' if g > r else '%X' % min(15, int((r - g) // 2))
    if g > r:
        return 'g'
    if r > 170 and g - b < 18:
        return '.'
    return '%X' % min(15, int((r - g) // 8))


def main():
    a = sys.argv[1:]
    layer, half = 'acid1b', 3
    if '--layer' in a:
        i = a.index('--layer')
        layer = a[i + 1]
        del a[i:i + 2]
    if '--half' in a:
        i = a.index('--half')
        half = int(a[i + 1])
        del a[i:i + 2]
    if len(a) < 5 or a[0] not in ('v', 'h') or layer not in F:
        sys.exit(__doc__)
    p0, p1, st = map(int, a[1:4])
    cuts = [int(t) for t in a[4:]]
    A = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
    k = max(1, st) // 2
    print('%s; %s cuts; one line per %s' % (layer, 'vertical' if a[0] == 'v' else 'horizontal',
                                          'y' if a[0] == 'v' else 'x'))
    print('      ' + ' '.join('%5d' % c for c in cuts))
    for p in range(p0, p1 + 1, st):
        out = []
        for c in cuts:
            if a[0] == 'v':
                patch = A[p - k:p + k + 1, c - half:c + half + 1]
            else:
                patch = A[c - half:c + half + 1, p - k:p + k + 1]
            out.append('    ' + cls(patch.reshape(-1, 3).mean(0), layer))
        print('%5d ' % p + ' '.join(out))


if __name__ == '__main__':
    main()
