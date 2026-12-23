"""Edge lines across a column, in both metal shots (text): where a horizontal strip or row lies at each x.

usage: rdp2_stripy.py Y0 Y1 X [X ...] [--d N] [--half N]
       rdp2_stripy.py Y0 Y1 --scan X0 X1 STEP [--d N] [--half N] [--tol N]

For every column X and each metal shot (chip 2's, chip 1's): the brightness (R+G+B)/3, a mean of
2*half+1 columns (default half 3), smoothed over 3 px along y, from Y0 to Y1; prints the local minima
that are lower by --d (default 18) or more than the highest sample within 9 px on each side, as
y(depth). An edge line of a diffusion strip or of a poly row is such a minimum, under metal too
(tracing guide, trap 3); the strip lies between two of them. It then prints the clean shot's colour
(R/G/B, a 5 x 5 mean) at the middle of each gap of 8-40 px between chip 2's minima: under a rail
diffusion is tan (red over green by about 25) and poly salmon (about 50), in the open see
notes/layers.md. An aid for placing a row-wide strip (rdp2 run 3: the match strips of comparators C
and D); it decides nothing about what a band is. Run from the repository's root.

--scan (rdp2 run 5, re-read item R95): the same minima at every STEP px from X0 to X1, printed as runs:
consecutive columns whose lists of minima agree (the same number of them, each within --tol px, default
2, of the run's first column) are one line, "x A-B  chip 2: y y y | chip 1: y y y" with the first column's
values. A step of a strip's edge is where one run ends and the next begins; scan it again at STEP 2
with --half 1 to place it. Depths and the clean shot's colours are left out of this form.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(args, flag, default):
    if flag in args:
        i = args.index(flag)
        v = int(args[i + 1])
        del args[i:i + 2]
        return v
    return default


def minima(img, x, y0, y1, half, d):
    col = img[y0:y1 + 1, x - half:x + half + 1, :3].astype(float).mean(axis=(1, 2))
    k = np.convolve(col, np.ones(3) / 3, mode='same')
    out = []
    for i in range(2, len(k) - 2):
        if k[i] <= k[i - 1] and k[i] < k[i + 1]:
            a = k[max(0, i - 9):i].max()
            b = k[i + 1:i + 10].max()
            if a - k[i] >= d and b - k[i] >= d:
                out.append((y0 + i, int(min(a, b) - k[i])))
    return out


def main():
    args = sys.argv[1:]
    if len(args) < 3:
        sys.exit(__doc__)
    d = take(args, '--d', 18)
    half = take(args, '--half', 3)
    tol = take(args, '--tol', 2)
    y0, y1 = int(args[0]), int(args[1])
    m2 = np.load(os.path.join(ROOT, 'cache', 'metal.npy'), mmap_mode='r')
    m1 = np.load(os.path.join(ROOT, 'cache', 'metal1.npy'), mmap_mode='r')
    cl = np.load(os.path.join(ROOT, 'cache', 'acid1b.npy'), mmap_mode='r')
    if '--scan' in args:
        i = args.index('--scan')
        x0, x1, step = int(args[i + 1]), int(args[i + 2]), int(args[i + 3])

        def same(p, q):
            return all(len(u) == len(v) and all(abs(s - t) <= tol for s, t in zip(u, v)) for u, v in zip(p, q))

        run = None
        for x in list(range(x0, x1 + 1, step)) + [None]:
            cur = None
            if x is not None:
                cur = ([y for y, _ in minima(m2, x, y0, y1, half, d)], [y for y, _ in minima(m1, x, y0, y1, half, d)])
            if run is not None and (cur is None or not same(run[2], cur)):
                print('x %d-%d  chip 2: %s | chip 1: %s' % (run[0], run[1], ' '.join(map(str, run[2][0])) or '-',
                                                             ' '.join(map(str, run[2][1])) or '-'))
                run = None
            if cur is not None:
                run = [x, x, cur] if run is None else [run[0], x, run[2]]
        return
    for xs in args[2:]:
        x = int(xs)
        a = minima(m2, x, y0, y1, half, d)
        b = minima(m1, x, y0, y1, half, d)
        gaps = []
        for (ya, _), (yb, _) in zip(a, a[1:]):
            if 8 <= yb - ya <= 40:
                ym = (ya + yb) // 2
                c = cl[ym - 2:ym + 3, x - 2:x + 3, :3].astype(float).mean(axis=(0, 1))
                gaps.append('%d-%d %d/%d/%d' % (ya, yb, c[0], c[1], c[2]))
        print('x %d  chip 2: %s' % (x, ' '.join('%d(%d)' % t for t in a)))
        print('         chip 1: %s' % ' '.join('%d(%d)' % t for t in b))
        print('         clean shot between chip 2 minima: %s' % '; '.join(gaps))


if __name__ == '__main__':
    main()
