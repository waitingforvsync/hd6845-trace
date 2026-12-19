#!/usr/bin/env python3
"""Where poly lies under metal on rows of the clean shot: for placing a poly diagonal (text).

usage: trunks_stripes.py X0 X1 Y [Y ...]

For each row Y (mean of 3 rows) it prints the runs of 8 px or more between X0 and X1 where the clean shot
(cache/acid1b.npy) has the colour of poly under metal (red > 190, red - green > 28, green - blue > 15), each
as start-end with its centre and the centre's x - y and x + y: a 45-degree diagonal keeps one of the two
the same on every row. It sees nothing in the open (poly is dark red there: use tools/px.py on the chip-2
metal shot, where poly is orange between two dark edge lines) and the colours drift across the die
(tracing guide, trap 1): check one run on a view first. Run from the repository's root.
"""
import sys
import numpy as np
if len(sys.argv) < 4:
    sys.exit(__doc__)
a = np.load('cache/acid1b.npy', mmap_mode='r')
x0, x1 = int(sys.argv[1]), int(sys.argv[2])
for y in map(int, sys.argv[3:]):
    r = np.asarray(a[y - 1:y + 2, x0:x1, :3], float).mean(0)
    ok = (r[:, 0] > 190) & (r[:, 0] - r[:, 1] > 28) & (r[:, 1] - r[:, 2] > 15)
    out = []
    s = None
    for i, v in enumerate(list(ok) + [False]):
        if v and s is None:
            s = i
        elif not v and s is not None:
            if i - s >= 8:
                c = x0 + (s + i - 1) / 2
                out.append('%d-%d (c %.0f, x-y %d, x+y %d)' % (x0 + s, x0 + i - 1, c, c - y, c + y))
            s = None
    print(y, '  '.join(out))
