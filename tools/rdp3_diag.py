#!/usr/bin/env python3
"""A wide metal's two edges along a diagonal, row by row, in a window that follows it (text).

usage: rdp3_diag.py XA,YA XB,YB [XC,YC ...] [--west N] [--east N] [--step N] [--thr N] [--gap N] [--fit] [--brief]

Re-read item R102 at rdp3 (run 7, 2026-12-27): the four right-hand rails step west on diagonals between y 12440
and y 12900, drawn in run 3 from a 1.6x view. tools/areg_r6.py ext measures such a metal row by row but wants a
window that holds only the one metal, and these diagonals run 28-36 px apart. Here the window follows a centre
line given as points (XA,YA) (XB,YB) ..., top to bottom (straight between them; a rough line is enough, the
metal's bright body only has to contain it): on each row it is x of the line -WEST ... +EAST (default 75 each).

For every row (STEP apart, default 6) and each metal shot: starting on the centre line, the bright run of metal's
yellow (a 5x5 mean with red >= THR, default 190, and green >= 140) westwards and eastwards, each until GAP px in a
row (default 7) are not metal or the window ends (so speckle and a thin edge beneath do not end it, and the next metal does
not join it); then the centre of the edge line outside each end (the darkest 3x3 mean within 14 px outside). Then
the drawn metal on that row (the plain metal item of the loaded trace files that holds the centre line; TRACE as
tools/t.sh sets it) and, for chip 2 and chip 1, how far the drawn west and east edges lie from the edge lines
(drawn minus line: positive is east of the line). A row on which a poly row's edge lies under the metal reads
short or not at all: such rows are marked `?` (the run is under 60% of the median) and left out of the fit.

--fit: for each stretch between two points, a straight line x = a + b*y through each edge line's centres (both
chips' rows together, least squares, rows marked `?` left out), printed as its x at the stretch's two ends, with
the largest residual.

--brief: only the rows on which a drawn edge lies more than 3 px from its edge line, and a count: of the edges
read (two a row and chip), how many the drawn outline has within 3 px.

It measures the metal's outline; it says nothing about contacts. Run through tools/t.sh rdp3.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def take(a, flag, default):
    if flag in a:
        i = a.index(flag)
        v = int(a[i + 1])
        del a[i:i + 2]
        return v
    return default


def main():
    a = sys.argv[1:]
    fit = '--fit' in a
    if fit:
        a.remove('--fit')
    brief = '--brief' in a
    if brief:
        a.remove('--brief')
    west = take(a, '--west', 75)
    east = take(a, '--east', 75)
    step = take(a, '--step', 6)
    thr = take(a, '--thr', 190)
    gap = take(a, '--gap', 7)
    if len(a) < 2:
        sys.exit(__doc__)
    pts = [tuple(int(v) for v in p.split(',')) for p in a]
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from shapely.geometry import box, Point
    import tracelib
    ims = [np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for f in ('metal.npy', 'metal1.npy')]
    tr = tracelib.load()

    def centre(y):
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            if ya <= y <= yb:
                return xa + (xb - xa) * (y - ya) / float(yb - ya) if yb != ya else xa
        return None

    def ismetal(im, x, y):
        m = np.asarray(im[y - 2:y + 3, x - 2:x + 3, :3], dtype=float).reshape(-1, 3).mean(axis=0)
        return m[0] >= thr and m[1] >= 140

    def dark(im, xa, xb, y):
        best = None
        for x in range(xa, xb + 1):
            v = float(np.asarray(im[y - 1:y + 2, x - 1:x + 2, :3], dtype=float).mean())
            if best is None or v < best[0]:
                best = (v, x)
        return best[1]

    rows = []
    for y in range(pts[0][1], pts[-1][1] + 1, step):
        cx = int(round(centre(y)))
        res = []
        for im in ims:
            if not ismetal(im, cx, y):
                # the centre itself can be a speck: take the nearest metal sample within 8 px
                near = [x for d in range(1, 9) for x in (cx - d, cx + d) if ismetal(im, x, y)]
                if not near:
                    res.append(None)
                    continue
                c0 = near[0]
            else:
                c0 = cx
            xw = c0
            miss = 0
            x = c0
            while x > cx - west and miss < gap:
                x -= 1
                if ismetal(im, x, y):
                    xw = x
                    miss = 0
                else:
                    miss += 1
            xe = c0
            miss = 0
            x = c0
            while x < cx + east and miss < gap:
                x += 1
                if ismetal(im, x, y):
                    xe = x
                    miss = 0
                else:
                    miss += 1
            res.append((xw, xe, dark(im, xw - 14, xw, y), dark(im, xe, xe + 14, y)))
        drawn = None
        for it in tr.query(cx - 2, y, cx + 2, y + 1):
            if it.layer == 'M' and not it.uncertain and it.geom.contains(Point(cx, y + 0.5)):
                g = it.geom.intersection(box(cx - 400, y, cx + 400, y + 1))
                parts = [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
                for q in parts:
                    if q.bounds[0] <= cx <= q.bounds[2]:
                        drawn = (q.bounds[0], q.bounds[2])
        rows.append((y, cx, res, drawn))
    widths = [r[1] - r[0] for _, _, res, _ in rows for r in res if r]
    med = np.median(widths) if widths else 0
    print('metal when red >= %d and green >= 140 (5x5 mean); median bright width %d px' % (thr, med))
    print('     y   chip 2 bright west-east |edge lines|   chip 1 bright west-east |edge lines|   drawn        drawn - line: chip 2 W E, chip 1 W E')
    good = []
    nread = nok = 0
    for y, cx, res, drawn in rows:
        line = ' %5d' % y
        diffs = []
        off = False
        for k, r in enumerate(res):
            if r is None:
                line += '   none                          '
                diffs.append('   -   -')
                continue
            bad = (r[1] - r[0]) < 0.6 * med
            line += '   %5d-%5d%s |%5d %5d|   ' % (r[0], r[1], '?' if bad else ' ', r[2], r[3])
            if not bad:
                good.append((y, r[2], r[3]))
                if drawn:
                    for dv in (drawn[0] - r[2], drawn[1] - r[3]):
                        nread += 1
                        if abs(dv) <= 3:
                            nok += 1
                        else:
                            off = True
            diffs.append('%+4d %+4d' % (drawn[0] - r[2], drawn[1] - r[3]) if drawn and not bad else '   ?   ?')
        line += ('%5d-%5d' % drawn if drawn else '  (none)   ') + '   ' + ', '.join(diffs)
        if off or not brief:
            print(line)
    if brief:
        print('edges read: %d; the drawn outline within 3 px of the edge line on %d' % (nread, nok))
    if fit:
        print()
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            g = [(y, w, e) for y, w, e in good if ya <= y <= yb]
            if len(g) < 3:
                print('stretch y %d-%d: too few rows' % (ya, yb))
                continue
            ys = np.array([t[0] for t in g], dtype=float)
            out = []
            for j, name in ((1, 'west'), (2, 'east')):
                xs = np.array([t[j] for t in g], dtype=float)
                b, c = np.polyfit(ys, xs, 1)
                resid = np.abs(xs - (b * ys + c)).max()
                out.append('%s line x %.0f at y %d, x %.0f at y %d (slope %.3f, largest residual %.0f px)' % (
                    name, b * ya + c, ya, b * yb + c, yb, b, resid))
            print('stretch y %d-%d, %d readings: %s' % (ya, yb, len(g), '; '.join(out)))


if __name__ == '__main__':
    main()
