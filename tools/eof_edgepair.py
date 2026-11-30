#!/usr/bin/env python3
"""The two edge lines of a thin vertical metal, row by row, in both metal shots, as text.

usage: eof_edgepair.py XW XE Y0 Y1 [--win N] [--d N] [--rows] [--brief] [--shifts LIST] [--layers metal,metal1]

A thin metal shows in the metal shots as a body between two dark edge lines. Where it passes over
a buried-contact box the body goes dark (tracing guide, traps 22, 27), but the two edge lines can
still run on across the box's rows, in line with the lines north and south of it. This tool looks
for them on every row from Y0 to Y1.

XW, XE: where the west and the east edge line are expected (read them on a plain stretch of the
same metal first, with this tool: the medians it prints). For each row (a mean of 3 rows of
brightness (R+G+B)/3, smoothed by 3 px along x) and each shot:
  a line is found near X (within --win px, default 3) if the profile has a local minimum there
  that is lower by --d (default 6) or more than the highest sample within 8 px on its west side
  AND than the highest within 8 px on its east side.
Per shot it prints one character per row: B both lines found, W only the west one, E only the
east one, '.' neither; then the count of each, the longest run of rows without both, the longest
run with neither, and the median and the spread (5th-95th percentile) of the x of each line
where found. With --rows it also prints, per row, the x of each minimum and its depth.
--brief prints one line per shot (the counts and the runs) and no row strings. --shifts "-14,-11,-8,8,11,14"
repeats the test with both expected positions moved by each amount and prints, per shot, the rows with both
lines / with neither for each shift: the control on the same rows (what the box's own lines give at other x).

What it is evidence of: a pair of minima at the same two x on every row of a stretch, in line
with the metal's edge lines above and below, is the metal's two edges; a box's own outline does
not stay at the metal's x from box to box. What it is not: a row where a horizontal line of the
box lies under the metal is dark right across and shows no minimum (the 6-12 px bars of any edge
underneath), so runs of '.' up to about 12 rows are expected at a box's north and south outline.
The lines' own x does NOT exclude a pad: on a pad of these metals the ring's two sides stand only 2-4 px
further out than the metal's edges, inside the window (review round 97: both lines are "found" on 19 of 25 rows of
the end pad (3953,5458)). What separates a pad is the SPACING of the two lines, printed per shot: 21-22 px on a
plain stretch, 26-28 across a pad. And a line found on a box's rows can be the box's own: --layers acid1b runs the
same test on the clean shot, where there is no metal, so a line it finds at the same x on the same rows is the
box's (review round 97: the west line at three tie boxes of the thin metal x 3948-3962).
Run it on a box that no metal crosses for the control (expect no steady pair), and on a plain
stretch (expect B on every row). It says nothing about a contact: that is read in the stripped
shots (tools/eof_map5.py). Written for `eof` run 82.
"""
import os, sys, argparse
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy'}

def find(prof, x0, X, win, d):
    """prof: brightness along x starting at x0. Local minimum within X+-win, depth against both sides."""
    best = None
    for x in range(X - win, X + win + 1):
        i = x - x0
        if i < 1 or i >= len(prof) - 1:
            continue
        if prof[i] <= prof[i - 1] and prof[i] <= prof[i + 1]:
            w = prof[max(0, i - 8):i].max() - prof[i]
            e = prof[i + 1:i + 9].max() - prof[i]
            depth = min(w, e)
            if depth >= d and (best is None or depth > best[1]):
                best = (x, depth)
    return best

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('xw', type=int); ap.add_argument('xe', type=int)
    ap.add_argument('y0', type=int); ap.add_argument('y1', type=int)
    ap.add_argument('--win', type=int, default=3)
    ap.add_argument('--d', type=float, default=6)
    ap.add_argument('--rows', action='store_true')
    ap.add_argument('--brief', action='store_true')
    ap.add_argument('--shifts', default='')
    ap.add_argument('--layers', default='metal,metal1')
    a = ap.parse_args()
    shifts = [int(v) for v in a.shifts.split(',') if v.strip()]
    lo = min([0] + shifts); hi = max([0] + shifts)
    x0 = a.xw + lo - 14; x1 = a.xe + hi + 14
    print('edge lines expected at x %d and x %d, rows y %d-%d, window +-%d, depth >= %g' %
          (a.xw, a.xe, a.y0, a.y1, a.win, a.d))
    for l in a.layers.split(','):
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        blk = np.array(A[a.y0 - 1:a.y1 + 2, x0:x1 + 1, :3]).astype(np.float32).mean(axis=2)
        sp = []
        def scan(xw, xe):
            s = ''; xs_w = []; xs_e = []; lines = []; sp[:] = []
            for y in range(a.y0, a.y1 + 1):
                r = blk[y - a.y0:y - a.y0 + 3].mean(axis=0)
                p = np.convolve(r, np.ones(3) / 3, mode='same')
                w = find(p, x0, xw, a.win, a.d); e = find(p, x0, xe, a.win, a.d)
                s += 'B' if (w and e) else 'W' if w else 'E' if e else '.'
                if w: xs_w.append(w[0])
                if e: xs_e.append(e[0])
                if w and e: sp.append(e[0] - w[0])
                lines.append('  %d  W %s  E %s' % (y, '%d(%.0f)' % w if w else '-', '%d(%.0f)' % e if e else '-'))
            return s, xs_w, xs_e, lines
        def run(s, chars):
            best = cur = 0
            for c in s:
                cur = cur + 1 if c in chars else 0
                best = max(best, cur)
            return best
        s, xs_w, xs_e, lines = scan(a.xw, a.xe)
        n = len(s)
        if not a.brief:
            print('%s  (first row y %d; 50 rows per line)' % (l, a.y0))
            for i in range(0, len(s), 50):
                print('  %5d  %s' % (a.y0 + i, s[i:i + 50]))
        print('  %s%srows %d: B %d, W %d, E %d, neither %d; longest run without both %d, with neither %d' %
              (l + ': ' if a.brief else '', '', n, s.count('B'), s.count('W'), s.count('E'), s.count('.'),
               run(s, 'WE.'), run(s, '.')))
        for nm, xs in (('west', xs_w), ('east', xs_e)):
            if xs:
                print('  %s line: median x %.0f, 5th-95th percentile %.0f-%.0f (%d rows)' %
                      (nm, np.median(xs), np.percentile(xs, 5), np.percentile(xs, 95), len(xs)))
        if sp:
            print('  spacing of the two lines where both are found: median %.0f, 5th-95th percentile %.0f-%.0f, rows with 25 or more: %d' %
                  (np.median(sp), np.percentile(sp, 5), np.percentile(sp, 95), sum(1 for v in sp if v >= 25)))
        if shifts:
            out = []
            for sh in shifts:
                t = scan(a.xw + sh, a.xe + sh)[0]
                out.append('%+d: %d/%d' % (sh, t.count('B'), t.count('.')))
            print('  shifted pairs, rows with both / with neither:  ' + '   '.join(out))
        if a.rows:
            print('\n'.join(lines))

if __name__ == '__main__':
    main()
