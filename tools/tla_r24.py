#!/usr/bin/env python3
"""A poly row where it crosses the gap between two parallel metals, in every shot (re-read item R24).

usage: tla_r24.py rows XW XE Y [Y ...]      one block per row whose centre line is y = Y
       tla_r24.py field XW XE Y [Y ...]     the same cut where no row crosses (the control)
       tla_r24.py halo X Y0 Y1 [--step 4]   down a thin metal's centre line x = X

XW is the east edge of the west metal and XE the west edge of the east one (for bus lines A and B
of `tla`: 3119 3141). The gap's inside is x XW+6 .. XE-6: clear of the two metals' own edge lines
in the metal shots (6-8 px each) and of their margin lines in the stripped shots.

rows, for each Y:
  m2 centre   chip 2's metal shot on the centre line (mean of 3 rows) at each x of the inside, step
              2: R/B. Open poly is orange (R 125 or more, B under 66); bare ground has B 77-90; a
              line across the row (a poly's end, a box's outline) is R under 100.
  m2 edges    the row's two edge lines: the y of the darkest R within 4-16 px north and south of
              Y, at XW-10 (under the west metal), at each x of the inside and at XE+10 (under the
              east metal). A row that runs through has both lines at the same y all the way; a
              box is taller than the row in the gap; a break has no lines there.
  m1 centre   chip 1's metal shot, R/G (open poly: G under about 104; ground 106-127).
  acid        chip 2's stripped shot on the centre line from XW-4 to XE+4: R, then R minus G.
              The two metals' margin lines stand in it at about XW+4 and XE-2 over field and over
              poly alike (trap 4): run `field` beside the row to see them without it.
  acid edges  as `m2 edges`, in chip 2's stripped shot.
  clean       chip 1's clean shot on the centre line from XW-4 to XE+4: R, then R minus G
              (trap 2's bar: R under 110, R minus G under 8, where the row under the metals is
              salmon, 220/165).

halo, down the metal's centre line: per y the clean shot's R G B, chip 2's stripped shot's, and in
each metal shot the red on the centre line and the metal's width (the run of R >= 150 through X).
A contact of a thin metal has a widened pad, a ring and a hole in all of them; an artefact of one
shot is in that shot alone.

The tool prints; the reader compares with rows of the same gap that no shot doubts and with the
field cut.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}


def main():
    a = sys.argv[1:]
    step = 4
    if '--step' in a:
        i = a.index('--step'); step = int(a[i + 1]); del a[i:i + 2]
    if not a or a[0] not in ('rows', 'field', 'halo'):
        sys.exit(__doc__)
    im = {k: np.load(os.path.join(ROOT, 'cache', v), mmap_mode='r') for k, v in F.items()}

    def px(k, x, y):
        return im[k][y - 1:y + 2, x - 1:x + 2, :3].reshape(-1, 3).astype(float).mean(axis=0)

    if a[0] == 'halo':
        x, y0, y1 = int(a[1]), int(a[2]), int(a[3])

        def width(k, y):
            r = im[k][y - 1:y + 2, x - 30:x + 31, 0].astype(float).mean(axis=0)
            if r[30] < 150:
                return 0
            i = j = 30
            while i > 0 and r[i - 1] >= 150:
                i -= 1
            while j < 60 and r[j + 1] >= 150:
                j += 1
            return j - i + 1

        print('x = %d   clean R G B    | acid R G B     | metal R w | metal1 R w' % x)
        for y in range(y0, y1 + 1, step):
            c, s = px('acid1b', x, y), px('acid', x, y)
            print('  y %5d  %3d %3d %3d   | %3d %3d %3d    | %3d %2d    | %3d %2d'
                  % (y, c[0], c[1], c[2], s[0], s[1], s[2], px('metal', x, y)[0], width('metal', y),
                     px('metal1', x, y)[0], width('metal1', y)))
        return

    xw, xe = int(a[1]), int(a[2])
    inside = list(range(xw + 6, xe - 5, 2))
    wide = list(range(xw - 4, xe + 5, 2))

    def edges(k, x, y):
        c = im[k][y - 16:y + 17, x - 1:x + 2, 0].astype(float).mean(axis=1)
        n = int(np.argmin(c[:13])); s_ = 20 + int(np.argmin(c[20:]))
        return y - 16 + n, round(c[n]), y - 16 + s_, round(c[s_])

    for t in a[3:]:
        y = int(t)
        print('%s y %d, gap x %d-%d (inside x %d-%d)' % ('row' if a[0] == 'rows' else 'field', y, xw, xe, inside[0], inside[-1]))
        print('  m2 centre  ' + ' '.join('%3d/%-3d' % (px('metal', x, y)[0], px('metal', x, y)[2]) for x in inside))
        if a[0] == 'rows':
            xs = [xw - 10] + inside + [xe + 10]
            e = [edges('metal', x, y) for x in xs]
            print('  m2 edges   x ' + ' '.join('%4d' % x for x in xs))
            print('       north y ' + ' '.join('%4d' % v[0] for v in e) + '   R ' + ' '.join('%3d' % v[1] for v in e))
            print('       south y ' + ' '.join('%4d' % v[2] for v in e) + '   R ' + ' '.join('%3d' % v[3] for v in e))
        print('  m1 centre  ' + ' '.join('%3d/%-3d' % (px('metal1', x, y)[0], px('metal1', x, y)[1]) for x in inside))
        print('  x          ' + ' '.join('%4d' % x for x in wide))
        s = [px('acid', x, y) for x in wide]
        print('  acid R     ' + ' '.join('%4d' % v[0] for v in s))
        print('  acid R-G   ' + ' '.join('%4d' % (v[0] - v[1]) for v in s))
        if a[0] == 'rows':
            e = [edges('acid', x, y) for x in xs]
            print('  acid edges north y ' + ' '.join('%4d' % v[0] for v in e) + '   R ' + ' '.join('%3d' % v[1] for v in e))
            print('             south y ' + ' '.join('%4d' % v[2] for v in e) + '   R ' + ' '.join('%3d' % v[3] for v in e))
        c = [px('acid1b', x, y) for x in wide]
        print('  clean R    ' + ' '.join('%4d' % v[0] for v in c))
        print('  clean R-G  ' + ' '.join('%4d' % (v[0] - v[1]) for v in c))


if __name__ == '__main__':
    main()
