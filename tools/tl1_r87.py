#!/usr/bin/env python3
"""R87 / AMB-024: the dark band on rail R1's west edge (x about 2600), row by row at 1 px, in five shots.

usage: .venv/bin/python tools/tl1_r87.py [--x0 2580] [--x1 2626] [--half 1] Y [Y ...]
       .venv/bin/python tools/tl1_r87.py --col X [--y0 4770] [--y1 5010] [--half 1]
       .venv/bin/python tools/tl1_r87.py --band XA XB [--y0 4770] [--y1 5010] [--half 1] [--shots a,b]

For each row Y (the mean of the rows Y-half..Y+half) it prints, shot by shot, the red channel along
x0..x1 as one hex digit per pixel (red / 16: 0 black, F 240 and more) and under it red minus green
as a letter per pixel (a: -40 or less ... m: about 0 ... z: +50 or more, 4 units a letter), so that
a line, the cell between two lines and the colour on each flank are seen without an image. The
question it was written for: is the band on the rail's edge on the rows of the wide NOR's diffusion
(y 4822-4972) the rail's edge line alone (one diffusion passing under the edge) or the rail's edge
with two outlines and field between (two diffusions)? Controls are rows read with the same command:
the rail's edge over field on both sides, and over the west edge of a rail box with field west of it.
With --col it prints the same down a column (for a line that runs along a row).
With --band it follows the band down the edge: for every row y0..y1 (mean of 2*half+1 rows) the
darkest red in x XA..XB as a hex digit, and under it how many pixels of XA..XB have red under 96
(0-9, then +): a line that is as deep and as wide on the diffusion's rows as on the control rows is
an outline; one that fades or is absent there is not.
"""
import os, sys
os.environ.pop('TRACE', None)
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

SHOTS = ('metal', 'metal1', 'acid', 'acid1', 'acid1b')


def strings(px):
    r = ''.join('%X' % min(15, int(v) // 16) for v in px[:, 0])
    d = ''.join(chr(ord('a') + max(0, min(25, int(round((float(a) - float(b)) / 4.0)) + 12))) for a, b in zip(px[:, 0], px[:, 1]))
    return r, d


def main():
    a = sys.argv[1:]
    opt = {'--x0': 2580, '--x1': 2626, '--half': 1, '--y0': 4770, '--y1': 5010, '--col': None}
    for k in list(opt):
        if k in a:
            i = a.index(k); opt[k] = int(a[i + 1]); del a[i:i + 2]
    h = opt['--half']
    shots = SHOTS
    if '--shots' in a:
        i = a.index('--shots'); shots = tuple(a[i + 1].split(',')); del a[i:i + 2]
    if '--band' in a:
        i = a.index('--band'); xa, xb = int(a[i + 1]), int(a[i + 2]); y0, y1 = opt['--y0'], opt['--y1']
        print('band x %d..%d, rows y %d..%d (each the mean of %d rows), one character per row; ruler: | every 10 rows' % (xa, xb, y0, y1, 2 * h + 1))
        print('            ' + ''.join('|' if (y - y0) % 10 == 0 else ' ' for y in range(y0, y1 + 1)))
        for s in shots:
            im = view.raw(s, xa, y0 - h, xb - xa + 1, y1 - y0 + 1 + 2 * h).astype(np.float32)[..., 0]
            k = np.ones(2 * h + 1) / (2 * h + 1)
            sm = np.stack([np.convolve(im[:, j], k, mode='valid') for j in range(im.shape[1])], axis=1)
            mn = ''.join('%X' % min(15, int(v) // 16) for v in sm.min(axis=1))
            ct = ''.join(str(c) if c < 10 else '+' for c in (sm < 96).sum(axis=1))
            print('%-7s min %s\n        n   %s' % (s, mn, ct))
        return
    if opt['--col'] is not None:
        x = opt['--col']; y0, y1 = opt['--y0'], opt['--y1']
        print('column x %d (mean of x %d..%d), y %d..%d, one character per pixel' % (x, x - h, x + h, y0, y1))
        for s in SHOTS:
            im = view.raw(s, x - h, y0, 2 * h + 1, y1 - y0 + 1).astype(np.float32).mean(axis=1)
            r, d = strings(im)
            print('%-7s R   %s\n        R-G %s' % (s, r, d))
        return
    x0, x1 = opt['--x0'], opt['--x1']
    print('x %d..%d, one character per pixel; ruler: | every 10 px from x0' % (x0, x1))
    print('              ' + ''.join('|' if (x - x0) % 10 == 0 else ' ' for x in range(x0, x1 + 1)))
    for y in [int(t) for t in a]:
        for s in SHOTS:
            im = view.raw(s, x0, y - h, x1 - x0 + 1, 2 * h + 1).astype(np.float32).mean(axis=0)
            r, d = strings(im)
            print('y %4d %-7s %s   %s' % (y, s, r, d))
        print()


if __name__ == '__main__':
    main()
