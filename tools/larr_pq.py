#!/usr/bin/env python3
"""The hold device Pq of the left array's counter bit (cell larr_bit), row by row, as text.

usage: larr_pq.py lines [--layer acid1b|metal|metal1] [--x X,X,...]
       larr_pq.py bands [--layer acid1b]

The plate Pq (master row s1: x 3290-3378, y 11900-11946, under rail E) lies with its lower half
over a diffusion strip that joins the N2 strip (west, open) to the tab of the g6 strip (east,
open). All coordinates printed are the MASTER's (a row's own are the master's plus its offset).

lines: for each of the fourteen rows and each column X (default seven across the plate), the dark
       runs down y 11896-11958: stretches of 3 px or more whose brightness (mean of R, G, B over
       3 px across) is under 70 % of the column's median. A diffusion edge under one poly is a
       single run of 4-9 px; the strip under the plate shows as two such runs, about y 11914-11921
       and y 11938-11945, in every column from the plate's west end to its east end.
bands: for each row the median colour of: the west flank (the N2 strip in the open, x 3268-3278,
       y 11930-11938), the plate's upper half on field (x 3310-3345, y 11904-11911), its lower
       half on the strip (x 3310-3345, y 11925-11933), the ground south of the plate (x 3310-3345,
       y 11948-11952), the plate's east end in the open (x 3362-3374, y 11926-11936) and the east
       flank (the tab of g6, x 3390-3400, y 11926-11936).

An aid for reading the fourteen copies alike; the master is read on views and with tools/px.py.
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
ROWS = [('s0', 0, -477), ('s1', 0, 0), ('s2', 0, 477), ('s3', 0, 954), ('s4', 0, 1431), ('s5', 0, 1909),
        ('s6', 0, 2386), ('s7', 1, 3079), ('s8', 1, 3557), ('s9', 1, 4034), ('s10', 1, 4684),
        ('s11', 1, 5162), ('s12', 1, 5639), ('s13', 1, 6116)]


def load(layer):
    return np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')


def med(a, x0, x1, y0, y1):
    p = np.asarray(a[y0:y1 + 1, x0:x1 + 1, :3]).reshape(-1, 3).astype(float)
    return tuple(int(v) for v in np.median(p, axis=0))


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ('lines', 'bands'):
        sys.exit(__doc__)
    layer = 'acid1b'
    xs = [3300, 3312, 3324, 3336, 3348, 3358, 3368]
    if '--layer' in args:
        layer = args[args.index('--layer') + 1]
    if '--x' in args:
        xs = [int(v) for v in args[args.index('--x') + 1].split(',')]
    a = load(layer)
    if args[0] == 'lines':
        y0, y1 = 11896, 11958
        print('%s, dark runs (under 70 %% of the column median) down y %d-%d, master y' % (layer, y0, y1))
        for tag, dx, dy in ROWS:
            out = []
            for x in xs:
                c = np.asarray(a[y0 + dy:y1 + dy + 1, x + dx - 1:x + dx + 2, :3]).astype(float).mean(axis=(1, 2))
                t = c < 0.70 * np.median(c)
                runs = []
                s = None
                for i, v in enumerate(list(t) + [False]):
                    if v and s is None:
                        s = i
                    if not v and s is not None:
                        if i - s >= 3:
                            runs.append('%d-%d' % (y0 + s - 11900, y0 + i - 1 - 11900))
                        s = None
                out.append('x%d: %s' % (x, ' '.join(runs) or '-'))
            print('%-4s %s' % (tag, ' | '.join(out)))
        print('(runs are y - 11900)')
    else:
        spots = [('west flank', 3268, 3278, 11930, 11938), ('upper half', 3310, 3345, 11904, 11911),
                 ('lower half', 3310, 3345, 11925, 11933), ('south', 3310, 3345, 11948, 11952),
                 ('east end', 3362, 3374, 11926, 11936), ('east flank', 3390, 3400, 11926, 11936)]
        print(layer + ': ' + ' | '.join(s[0] for s in spots))
        for tag, dx, dy in ROWS:
            print('%-4s ' % tag + ' | '.join('%3d %3d %3d' % med(a, x0 + dx, x1 + dx, yy0 + dy, yy1 + dy)
                                             for _, x0, x1, yy0, yy1 in spots))


if __name__ == '__main__':
    main()
