#!/usr/bin/env python3
"""One vertical metal of the central datapath's bottom part, slice beside slice, row by row, as text.

usage: cdp4_r6.py col X Y0 Y1 [--half N] [--step N] [--dx "0 391 ..."] [--dy "0 -43 ..."]
       cdp4_r6.py open X Y0 Y1 [--half N] [--min N] [--dx "..."]
       cdp4_r6.py pad  X Y N|S [--half N] [--dx "..."] [--dy "..."] [--reach N]
       cdp4_r6.py hmax X0 X1 Y0 Y1 [--dx "..."]

For re-read items R6 and R101: is a line drawn at full length one metal, and does a metal said to
run onto (or through) a pad reach the pad's ring, or stop a few pixels short of it?

col:  for every row y (STEP apart, default 2) and every slice (X + dx, y + dy) three characters:
      1. chip 2's metal shot and 2. chip 1's metal shot: the brightest 3x3 mean of red across
         x-HALF..x+HALF (default 6): '#' 200 or more, '+' 176-199, '-' 150-175, '.' 120-149,
         ' ' below 120. Metal is '#' or '+'; bare ground beside a pad is '-' or '.'; an edge
         beneath, or a ring, ' '.
      3. the clean shot (chip 1, metal stripped) on the centre line, 3x3 mean:
         'p' protected field (pink: red over green by 45 or more, blue within 25 of green)
         's' poly under metal (salmon: red over green by 35 or more, blue well under green)
         't' diffusion under metal (tan: red over green by 18-44)
         'K' open field (khaki: red within 17 of green, red 115 or more)
         'G' green (green over red by 4 or more: open diffusion, or a contact's hole)
         'd' dark (red under 115: an edge line, open poly, a ring)
      A metal that runs onto a pad stays p/s/t up to the ring; a gap between a metal's end and
      a ring shows K or G for 6 px or more with both metal shots at '-' or below (R101; the
      control is a metal certainly arriving at a pad of the same kind, and a contact's own hole
      is G with '#' round it).
open: the stretches of MIN rows or more (default 5) on which the clean shot is K or G on the
      centre line AND neither metal shot reaches 176 across the width, per slice. A list of
      places to read with `col`, nothing more: a contact's hole under a dark ring is listed too.

pad:  from a contact's centre (X + dx, Y + dy) outwards, north or south, per slice and per metal
      shot: how many rows the bright centre has, then how many rows stay under 176 before the
      metal's body is back for 3 rows running (within REACH rows, default 60; '>' if it never
      is), and the clean shot's characters over chip 2's dark rows. A ring alone is 8-15 rows;
      R101's gap was a ring and then bare ground, 30 rows and more in all, with K or G in the
      clean shot. An edge beneath right beside the ring lengthens the count too: read those
      with `col` and tools/eof_edgepair.py.

hmax: along a horizontal metal (a jog): for every second column from X0 to X1 the brightest 3x3
      mean of red over the rows Y0..Y1, per slice and per metal shot. A break is a column
      under 176 in both.

The colours drift (tracing guide, trap 1): read a control beside what you test. An aid; it decides
nothing by itself.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DX = [-782, -391, 0, 391, 781, 1170, 1560, 1951]


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def load(name):
    for f in ('%s_aligned.npy' % name, '%s.npy' % name):
        p = os.path.join(ROOT, 'cache', f)
        if os.path.exists(p):
            return np.load(p, mmap_mode='r')
    sys.exit('no cache/%s' % name)


def mean3(img, x, y):
    return img[y - 1:y + 2, x - 1:x + 2, :3].reshape(-1, 3).astype(float).mean(axis=0)


def mchar(img, x, y, half):
    v = max(mean3(img, xx, y)[0] for xx in range(x - half, x + half + 1))
    return v, ('#' if v >= 200 else '+' if v >= 176 else '-' if v >= 150 else '.' if v >= 120 else ' ')


def cchar(img, x, y):
    r, g, b = mean3(img, x, y)
    if r < 115:
        return 'd'
    if g - r >= 4:
        return 'G'
    if r - g <= 17:
        return 'K'
    if r - g >= 45 and abs(b - g) <= 25:
        return 'p'
    if r - g >= 35:
        return 's'
    return 't'


def main():
    a = sys.argv[1:]
    if len(a) < 4 or a[0] not in ('col', 'open', 'pad', 'hmax'):
        sys.exit(__doc__)
    half = int(take(a, '--half', 6))
    step = int(take(a, '--step', 2))
    mn = int(take(a, '--min', 5))
    dxs = [int(v) for v in take(a, '--dx', ' '.join(map(str, DX))).split()]
    dys = [int(v) for v in take(a, '--dy', ' '.join('0' for _ in dxs)).split()]
    reach = int(take(a, '--reach', 60))
    mode, x, y0 = a[0], int(a[1]), int(a[2])  # for hmax: X0, X1
    m2, m1, cl = load('metal'), load('metal1'), load('acid1b')
    if mode == 'hmax':
        x1, ya, yb = int(a[2]), int(a[3]), int(a[4])
        for d in dxs:
            for nm, img in (('chip 2', m2), ('chip 1', m1)):
                v = [max(mean3(img, xx + d, y)[0] for y in range(ya, yb + 1)) for xx in range(x, x1 + 1, 2)]
                print('x %5d-%5d %s: %s' % (x + d, x1 + d, nm, ' '.join('%3d' % q for q in v)))
        return
    if mode == 'pad':
        sgn = -1 if a[3].upper() == 'N' else 1
        for d, e in zip(dxs, dys):
            out = []
            for img in (m2, m1):
                v = [mchar(img, x + d, y0 + e + sgn * k, half)[0] for k in range(reach + 4)]
                k = 0
                while k < 10 and v[k] < 176:
                    k += 1
                c0 = k
                while k < reach and v[k] >= 176:
                    k += 1
                c1 = k
                while k < reach and not (v[k] >= 176 and v[k + 1] >= 176 and v[k + 2] >= 176):
                    k += 1
                out.append((c1 - c0, k - c1, c1, k))
            c1, k = out[0][2], out[0][3]
            cs = ''.join(cchar(cl, x + d, y0 + e + sgn * j) for j in range(c1, k))
            print('x %5d y %5d %s: chip 2 centre %2d dark %s%2d | chip 1 centre %2d dark %s%2d | clean %s' % (
                x + d, y0 + e, a[3].upper(), out[0][0], '>' if out[0][3] >= reach else ' ', out[0][1],
                out[1][0], '>' if out[1][3] >= reach else ' ', out[1][1], cs))
        return
    y1 = int(a[3])
    if mode == 'col':
        print('     y  ' + '  '.join('%5d' % (x + d) for d in dxs) + '    (chip 2 metal, chip 1 metal, clean shot)')
        for y in range(y0, y1 + 1, step):
            cells = []
            for d, e in zip(dxs, dys):
                cells.append(' ' + mchar(m2, x + d, y + e, half)[1] + mchar(m1, x + d, y + e, half)[1]
                             + cchar(cl, x + d, y + e) + ' ')
            print('%6d  ' % y + '  '.join(cells))
        return
    for d, e in zip(dxs, dys):
        runs, start = [], None
        for y in range(y0, y1 + 2):
            hit = (y <= y1 and mchar(m2, x + d, y + e, half)[0] < 176 and mchar(m1, x + d, y + e, half)[0] < 176
                   and cchar(cl, x + d, y + e) in 'KG')
            if hit and start is None:
                start = y
            if not hit and start is not None:
                if y - start >= mn:
                    runs.append('%d-%d (%d)' % (start + e, y - 1 + e, y - start))
                start = None
        print('x %5d: %s' % (x + d, ', '.join(runs) if runs else 'none'))


if __name__ == '__main__':
    main()
