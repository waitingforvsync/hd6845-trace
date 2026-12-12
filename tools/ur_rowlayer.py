#!/usr/bin/env python3
"""Is a long horizontal row poly or diffusion? Its open stretches, read as text (re-read item R50, trap 39).

usage: ur_rowlayer.py Y X0 X1 [--half N] [--step N]

Samples the row's centre line y = Y from X0 to X1 (default every 4 px; each sample the mean over
3 px along x and 2*half+1 px across, default half 2). A sample is "open" where neither metal shot
has metal (the follower's test: red > 177 and green > 128) and neither is dark (red < 100: an edge
line, a ring). For the open samples it prints, per stretch of 12 px or more: the stretch, and the
median R/G/B in chip 2's metal shot, chip 1's metal shot and the clean shot; then a verdict per
stretch by the tracing guide's trap 39:

  poly       chip 2 blue under 75, chip 1 green under 100, clean shot red over green by 20 or more
  diffusion  chip 2 blue 80 or more, chip 1 green 110 or more, clean shot green over red
  ?          anything else (print the numbers and look)

and a last line with the totals. Read a control with the same command first: a row that is
certainly poly (a gate row with its pad) and a strip that is certainly diffusion nearby; the
colours drift across the die (trap 1). Under metal the tool says nothing: there the clean shot's
protected colours decide (tools/tl5_tracks.py rows row ...).
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')


def main():
    a = sys.argv[1:]
    half, step = 2, 4
    if '--half' in a:
        i = a.index('--half'); half = int(a[i + 1]); del a[i:i + 2]
    if '--step' in a:
        i = a.index('--step'); step = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 3:
        sys.exit(__doc__)
    y, x0, x1 = map(int, a)
    m2, m1, cl = ld('metal.npy'), ld('metal1.npy'), ld('acid1b.npy')

    def px(arr, x):
        return np.asarray(arr[y - half:y + half + 1, x - 1:x + 2, :3], dtype=float).reshape(-1, 3).mean(0)

    xs = list(range(x0, x1 + 1, step))
    rows = []
    for x in xs:
        c2, c1, c = px(m2, x), px(m1, x), px(cl, x)
        metal = (c2[0] > 177 and c2[1] > 128) or (c1[0] > 177 and c1[1] > 128)
        dark = c2[0] < 100 or c1[0] < 100
        rows.append((x, not metal and not dark, c2, c1, c))
    # stretches of open samples
    out = []
    s = None
    for i, r in enumerate(rows + [(None, False, None, None, None)]):
        if r[1] and s is None:
            s = i
        elif not r[1] and s is not None:
            if (i - s) * step >= 12:
                out.append((s, i))
            s = None
    tot = {'poly': 0, 'diffusion': 0, '?': 0}
    print('row y %d, x %d-%d: open stretches (chip 2 metal | chip 1 metal | clean), medians' % (y, x0, x1))
    for s, e in out:
        c2 = np.median([r[2] for r in rows[s:e]], axis=0)
        c1 = np.median([r[3] for r in rows[s:e]], axis=0)
        c = np.median([r[4] for r in rows[s:e]], axis=0)
        if c2[2] < 75 and c1[1] < 100 and c[0] - c[1] >= 20:
            v = 'poly'
        elif c2[2] >= 80 and c1[1] >= 110 and c[1] > c[0]:
            v = 'diffusion'
        else:
            v = '?'
        n = (e - s) * step
        tot[v] += n
        print('  x %5d-%5d (%4d px)  %3.0f %3.0f %3.0f | %3.0f %3.0f %3.0f | %3.0f %3.0f %3.0f   %s'
              % (rows[s][0], rows[e - 1][0], n, *c2, *c1, *c, v))
    print('open: poly %d px, diffusion %d px, ? %d px; not open (metal or an edge): %d px'
          % (tot['poly'], tot['diffusion'], tot['?'], (x1 - x0) - sum(tot.values())))


if __name__ == '__main__':
    main()
