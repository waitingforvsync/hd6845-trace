#!/usr/bin/env python3
"""A strip across a stack of small features as edge lines and the plain stretches between them.

usage: teststr_segs.py x X0,Y0:X1,Y1 [--layers a,b,..] [--depth N] [--smooth N]
       teststr_segs.py y X0,Y0:X1,Y1 [--layers a,b,..] [--depth N] [--smooth N]

x    the profile runs along x; every sample is the mean over the rectangle's rows (y: along y, the mean
     over its columns). So the rectangle is a strip laid ACROSS the edges to be found, as high (wide) as
     the stretch over which those edges run straight.
For each shot (default metal, metal1, acid, acid1b) it prints one line of alternating items:
     |X(d)     an edge line: a local minimum of brightness (R+G+B) at X that lies at least --depth
               (default 45, of 765) under the lower of the two maxima beside it; d is that depth;
     R/G/B:n   the stretch between two edge lines, without the 2 px next to each line: its mean colour
               and its length n in pixels (a stretch of under 3 px prints as `-`).
--smooth N   box filter along the profile before the minima are looked for (default 3).

What it is for: the two figures east of the die marking are several mask layers on top of one another
with features of 20-40 px, so that in a view at 5x every edge line touches the next. A list of the edge
lines of one strip in each of the four shots, with the colour between each two, is compared with the same
list from a strip a little further along, and each line is then followed from strip to strip.
Limits: two lines closer than about 6 px print as one; a line fainter than --depth is not printed (lower
it, and expect grain to print as lines on metal and on poly); the colours are means over the whole
strip, so a strip that takes in two different things prints a mixture. Chip 1's shots are registered to
chip 2's within about 2 px here; the metal mask of chip 1 lies differently on its own lower layers than
chip 2's does (a different die), so a metal's edge can stand at a different x in the two chips.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def take(a, flag, default, conv=int):
    if flag not in a:
        return default
    i = a.index(flag)
    v = conv(a[i + 1])
    del a[i:i + 2]
    return v


def main():
    a = sys.argv[1:]
    layers = take(a, '--layers', 'metal,metal1,acid,acid1b', str).split(',')
    depth = take(a, '--depth', 45)
    smooth = take(a, '--smooth', 3)
    if len(a) != 2 or a[0] not in ('x', 'y'):
        sys.exit(__doc__)
    axis = a[0]
    p, q = a[1].split(':')
    x0, y0 = [int(v) for v in p.split(',')]
    x1, y1 = [int(v) for v in q.split(',')]
    print('%s strip %d,%d:%d,%d  (edge lines |pos(depth), stretches R/G/B:length)' % (axis, x0, y0, x1, y1))
    for l in layers:
        img = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        blk = np.asarray(img[y0:y1 + 1, x0:x1 + 1, :3], dtype=float)
        prof = blk.mean(axis=0) if axis == 'x' else blk.mean(axis=1)     # n x 3
        base = x0 if axis == 'x' else y0
        lum = prof.sum(axis=1)
        if smooth > 1:
            k = np.ones(smooth) / smooth
            lum = np.convolve(np.pad(lum, smooth // 2, mode='edge'), k, mode='valid')
        n = len(lum)
        mins = []
        for i in range(1, n - 1):
            if lum[i] <= lum[i - 1] and lum[i] < lum[i + 1]:
                mins.append(i)
        # keep a minimum when both flanks rise by `depth` before a lower minimum is met
        keep = []
        for i in mins:
            lmax = lum[i]
            j = i - 1
            while j >= 0 and lum[j] >= lum[i]:
                lmax = max(lmax, lum[j])
                j -= 1
            rmax = lum[i]
            j = i + 1
            while j < n and lum[j] >= lum[i]:
                rmax = max(rmax, lum[j])
                j += 1
            d = min(lmax, rmax) - lum[i]
            if d >= depth:
                keep.append((i, int(round(d))))
        out = []
        prev = 0
        for i, d in keep + [(n, 0)]:
            lo, hi = prev + (2 if prev else 0), i - 2 if i < n else n
            if hi - lo >= 3:
                m = prof[lo:hi].mean(axis=0)
                out.append('%d/%d/%d:%d' % (m[0], m[1], m[2], hi - lo))
            else:
                out.append('-')
            if i < n:
                out.append('|%d(%d)' % (base + i, d))
            prev = i + 1
        print('%-7s %s' % (l, ' '.join(out)))


if __name__ == '__main__':
    main()
