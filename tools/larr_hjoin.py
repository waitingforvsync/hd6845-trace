#!/usr/bin/env python3
"""Line H under rail E of the left array, copy by copy: is the box beside the T's stem one diffusion with the
stem, and does H3's poly end in the box (a buried contact) or short of it?  Text.

usage: larr_hjoin.py            the summary table, one line per copy (eleven rows and the two gap copies)
       larr_hjoin.py row TAG    the 1 px profile along the row through the box's centre at that copy
       larr_hjoin.py west       the same measure of the band at the strip's WEST end (H1's buried contact)

Master (row s1): the stem x 3308-3326, the box x 3335-3344 x y 11517-11529, rail E's east edge x ~3350, H3's
poly in the open from x ~3360.  Per copy (rows through y 11521-11523 + dy, a 3 px median across the cut):

  dip     the lowest red of the clean shot between the stem and the box (x 3327-3334): an outline between two
          diffusions reads 40-75 there (the box's own north and south outlines are printed as the control:
          `N` and `S`, the lowest red on the column through the box's centre); a shallow dip is one diffusion.
  box     the clean shot's colour at the box's centre (tan: red over green by about 25; a contact hole of
          rail E is near neutral or green).
  E band  between the box's bright centre and H3's poly: the run where red is under 120, in chip 2's metal
          shot and in chip 1's, as start-end(width).  One outline with its neighbours' shoulders is 10-13 px
          by this measure (`N m1`, `S m1`: the box's north and south outlines in chip 1's metal shot, which
          face field); a box edge, field and a separate poly end need about 20.
  H3      chip 2's metal shot 8-12 px east of the band (poly in the open is orange: blue under 70).

An aid: the numbers say how wide the band is and how alike the copies are; what the band is, is read against
the controls and on views (tracing guide, traps 8 and 42)."""
import os
import sys
import numpy as np

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cache', '')
A = np.load(R + 'acid1b.npy', mmap_mode='r')
M2 = np.load(R + 'metal.npy', mmap_mode='r')
M1 = np.load(R + 'metal1.npy', mmap_mode='r')
COPIES = [('s1', 0, 0), ('s2', 0, 477), ('s3', 0, 954), ('s4', 0, 1431), ('s5', 0, 1909), ('s6', 0, 2386),
          ('gap1', 0, 2862), ('s8', 1, 3557), ('s9', 1, 4034), ('gap2', 1, 4512), ('s11', 1, 5161),
          ('s12', 1, 5639), ('s13', 1, 6116)]
YC, XC = 11522, 3340


def row(m, y, x0, x1):
    return np.median(np.asarray(m[y - 1:y + 2, x0:x1 + 1, :3], dtype=float), axis=0)


def col(m, x, y0, y1):
    return np.median(np.asarray(m[y0:y1 + 1, x - 1:x + 2, :3], dtype=float), axis=1)


def run_under(v, lo, hi, thr=120):
    """The longest run of v < thr whose indices lie in lo..hi; (start, end) or None."""
    best = None
    s = None
    for i in range(lo, hi + 2):
        ok = i <= hi and v[i] < thr
        if ok and s is None:
            s = i
        elif not ok and s is not None:
            if best is None or i - s > best[1] - best[0] + 1:
                best = (s, i - 1)
            s = None
    return best


def fmt(b, off):
    return 'none' if b is None else '%d-%d(%d)' % (b[0] + off, b[1] + off, b[1] - b[0] + 1)


def summary():
    print('copy   dip(R/G/B)   N  S  box(R/G/B)    E band chip 2     E band chip 1     N m1   S m1   H3 chip 2')
    for tag, dx, dy in COPIES:
        y, x0 = YC + dy, 3320 + dx
        a = row(A, y, x0, x0 + 60)
        m2 = row(M2, y, x0, x0 + 60)
        m1 = row(M1, y, x0, x0 + 60)
        i = 7 + int(np.argmin(a[7:15, 0]))
        dip = a[i]
        box = a[18:23].mean(axis=0)
        ca = col(A, XC + dx, y - 22, y + 22)
        cm = col(M1, XC + dx, y - 22, y + 22)
        n = ca[4:18, 0].min()
        s = ca[27:42, 0].min()
        e2 = run_under(m2[:, 0], 22, 50)
        e1 = run_under(m1[:, 0], 22, 50)
        nm = run_under(cm[:, 0], 2, 19)
        sm = run_under(cm[:, 0], 25, 43)
        k = (e2[1] if e2 else 38) + 9
        h3 = m2[k:k + 5].mean(axis=0)
        print('%-5s  %3d/%3d/%3d  %3d %3d  %3d/%3d/%3d  %-16s  %-16s  %-5s  %-5s  %3d/%3d/%3d' % (
            tag, dip[0], dip[1], dip[2], n, s, box[0], box[1], box[2], fmt(e2, x0), fmt(e1, x0),
            '(%d)' % (nm[1] - nm[0] + 1) if nm else '-', '(%d)' % (sm[1] - sm[0] + 1) if sm else '-',
            h3[0], h3[1], h3[2]))


def west():
    """The band between H1's poly and the strip at the strip's west end, row through the strip's centre."""
    print('copy   W band chip 2     W band chip 1     poly chip 2   strip chip 2')
    for tag, dx, dy in COPIES:
        y, x0 = 11496 + dy, 3005 + dx
        m2 = row(M2, y, x0, x0 + 55)
        m1 = row(M1, y, x0, x0 + 55)
        b2 = run_under(m2[:, 0], 20, 48)
        b1 = run_under(m1[:, 0], 20, 48)
        p = m2[12:22].mean(axis=0)
        d = m2[45:52].mean(axis=0)
        print('%-5s  %-16s  %-16s  %3d/%3d/%3d   %3d/%3d/%3d' % (tag, fmt(b2, x0), fmt(b1, x0), p[0], p[1], p[2],
                                                                d[0], d[1], d[2]))


def profile(tag):
    c = [t for t in COPIES if t[0] == tag]
    if not c:
        sys.exit('unknown copy %s (known: %s)' % (tag, ' '.join(t[0] for t in COPIES)))
    _, dx, dy = c[0]
    y, x0 = YC + dy, 3320 + dx
    a, m2, m1 = row(A, y, x0, x0 + 60), row(M2, y, x0, x0 + 60), row(M1, y, x0, x0 + 60)
    print('row y %d (3 px median)   clean        chip 2 metal  chip 1 metal' % y)
    for i in range(61):
        print('%5d   %3d %3d %3d   %3d %3d %3d   %3d %3d %3d' % ((x0 + i,) + tuple(a[i]) + tuple(m2[i]) + tuple(m1[i])))


if __name__ == '__main__':
    if len(sys.argv) == 1:
        summary()
    elif sys.argv[1] == 'west':
        west()
    elif sys.argv[1] == 'row' and len(sys.argv) == 3:
        profile(sys.argv[2])
    else:
        sys.exit(__doc__)
