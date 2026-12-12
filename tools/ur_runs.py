#!/usr/bin/env python3
"""Where thin vertical metals lie, row by row of the photo, as text, in die coordinates.

usage: ur_runs.py Y0 Y1 STEP X0-X1 [X0-X1 ...] [--thr N] [--h]

For every STEP px of y from Y0 to Y1 and for each window X0-X1 it prints the extent of the
bright run (3x3 mean of the red channel at or over the threshold, default 170) in chip 2's
metal shot and in chip 1's, as `a-b/c-d` (chip 2 / chip 1; `.` where a chip has nothing over
the threshold in the window). It is `tools/mra_strap.py --centres` for several lines side by
side and in the die's own coordinates, so that the top ends, the channel and the foot of the
left array's through-lines (`notes/blocks/ur.md`, "Run 3") can be read in one table each.

With --h the cuts run the other way: usage `ur_runs.py --h X0 X1 STEP Y0-Y1 [...]`, one line
per STEP px of x, each window a range of y (for a horizontal piece of a line).

The run's extent is from the first to the last sample over the threshold, so anything else
bright in the window (bare ground bright in chip 2, another metal's edge) widens it: choose
windows that hold one line, and read wide runs on a view. An aid for placing a centre line;
it shows neither contacts nor continuity (tracing guide, traps 19, 27, 30).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    a = sys.argv[1:]
    thr = 170
    if '--thr' in a:
        i = a.index('--thr')
        thr = int(a[i + 1])
        del a[i:i + 2]
    horiz = '--h' in a
    if horiz:
        a.remove('--h')
    a0, a1, step = int(a[0]), int(a[1]), int(a[2])
    wins = [tuple(int(v) for v in w.split('-')) for w in a[3:]]
    shots = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]

    def run(arr, c, b0, b1):
        if horiz:
            blk = np.asarray(arr[b0 - 1:b1 + 2, c - 1:c + 2, 0], dtype=float).mean(1)
        else:
            blk = np.asarray(arr[c - 1:c + 2, b0 - 1:b1 + 2, 0], dtype=float).mean(0)
        k = np.convolve(blk, np.ones(3) / 3, mode='valid')
        on = np.nonzero(k >= thr)[0]
        return '%d-%d' % (b0 + on[0], b0 + on[-1]) if len(on) else '.'

    print('threshold %d; %s; chip 2 / chip 1' % (thr, 'cuts down columns, windows in y' if horiz else 'cuts along rows, windows in x'))
    print('%5s  ' % ('x' if horiz else 'y') + '  '.join('%-21s' % ('%d-%d' % w) for w in wins))
    for c in range(a0, a1 + 1, step):
        print('%5d  ' % c + '  '.join('%-21s' % ('%s/%s' % (run(shots[0], c, *w), run(shots[1], c, *w))) for w in wins))


if __name__ == '__main__':
    main()
