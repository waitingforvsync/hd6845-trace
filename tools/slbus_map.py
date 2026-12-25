#!/usr/bin/env python3
"""A long bundle of horizontal rows as one dense text map: does a row step a track anywhere?

usage: slbus_map.py X0 X1 XSTEP Y0 Y1 YSTEP [--layer acid1b|acid|acid1|metal|metal1] [--half N]

One line for each y from Y0 to Y1 in steps of YSTEP, one character for each x from X0 to X1 in
steps of XSTEP, no spaces: `tools/rab_cuts.py v` with a cut every XSTEP px, so that 3,500 px of a
bundle fit in one table. Each sample is the mean of a patch YSTEP px high and 2*N+1 px wide
(--half, default 2). A header row marks every tenth column with the hundreds of its x, written
downwards.

The characters are those of `tools/rab_cuts.py` (and `tools/textmap.py`):
  acid1b (default), acid1: (red - green) / 8 as a hex digit, 'g' where green exceeds red, '.' where
          red is over 170 and green - blue under 18 (pink: field under metal in the clean shot);
          under metal poly reads 5-9, diffusion 2-3; in the open poly reads 4-8 and dark.
  acid:   (red - green) / 2 as a hex digit, '-' where green exceeds red (field 0-2, poly F).
  metal, metal1: red / 16 as a hex digit (metal C-E, bare ground 7-A, edges 2-6).

A row that runs straight is a horizontal band of the map; a row that steps a track is a band
that ends with another beginning one track off (tracing guide, trap 10). It decides nothing by
itself: the colours drift, and each place where a band changes is a place to read at 4x. Written
for Re-read item R13 in `slbus` (five rows, 9,000 px, most of it poly under other packages' metal).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rab_cuts import cls, F, ROOT  # noqa: E402


def main():
    a = sys.argv[1:]
    layer, half = 'acid1b', 2
    if '--layer' in a:
        i = a.index('--layer')
        layer = a[i + 1]
        del a[i:i + 2]
    if '--half' in a:
        i = a.index('--half')
        half = int(a[i + 1])
        del a[i:i + 2]
    if len(a) != 6 or layer not in F:
        sys.exit(__doc__)
    x0, x1, xs, y0, y1, ys = map(int, a)
    A = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
    k = max(1, ys) // 2
    xcuts = list(range(x0, x1 + 1, xs))
    print('%s; x %d-%d every %d px (one character each); y every %d px' % (layer, x0, x1, xs, ys))
    labels = ['%5d' % x if i % 10 == 0 else '     ' for i, x in enumerate(xcuts)]
    for r in range(5):
        print('      ' + ''.join(s[r] for s in labels))
    for y in range(y0, y1 + 1, ys):
        row = []
        for x in xcuts:
            patch = A[y - k:y + k + 1, x - half:x + half + 1]
            row.append(cls(patch.reshape(-1, 3).mean(0), layer))
        print('%5d ' % y + ''.join(row))


if __name__ == '__main__':
    main()
