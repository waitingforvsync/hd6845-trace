#!/usr/bin/env python3
"""Runs along one cut of the clean shot, as text: where a row is not poly, or where a gap is not ground.

usage: bust_runs.py h Y X0 X1 row|gap [--step N] [--half N] [--min N]
       bust_runs.py v X Y0 Y1 row|gap [...]

Samples the cut as tools/rab_cuts.py does (same classes, same patch: STEP px along, 2*half+1 across;
defaults step 2, half 1) and prints the cut as one string, then:
  row   the runs of MIN samples or more (default 2) that do not read poly: 'g' (green), '.' (pink)
        or a digit under 4. A poly row under metal reads 5-9 throughout; in an open gap between two
        metals it is dark and reads anything, so each run is a place to look at, not a break.
  gap   the runs that read 4 or more: something redder than ground in the gap between two rows (a
        leg from one row to the next, a pad, another poly crossing, or only the margin of a metal).
A long cut in the routing zone crosses dozens of thin metals: read the string beside a view.
Written for Re-read item R13 in `bust` (run 2, 2026-12-27): the rows of the right datapath's
routing zone, y 9080-9600.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rab_cuts import cls, ROOT, F  # noqa: E402


def main():
    a = sys.argv[1:]
    opt = {'--step': 2, '--half': 1, '--min': 2}
    for k in list(opt):
        if k in a:
            i = a.index(k)
            opt[k] = int(a[i + 1])
            del a[i:i + 2]
    if len(a) != 5 or a[0] not in ('h', 'v') or a[4] not in ('row', 'gap'):
        sys.exit(__doc__)
    c, p0, p1 = int(a[1]), int(a[2]), int(a[3])
    st, half = opt['--step'], opt['--half']
    A = np.load(os.path.join(ROOT, 'cache', F['acid1b']), mmap_mode='r')
    k = max(1, st) // 2
    s = ''
    for p in range(p0, p1 + 1, st):
        if a[0] == 'v':
            patch = A[p - k:p + k + 1, c - half:c + half + 1]
        else:
            patch = A[c - half:c + half + 1, p - k:p + k + 1]
        s += cls(patch.reshape(-1, 3).mean(0), 'acid1b')
    print('%s %d, %d-%d step %d: %s' % ('row y' if a[0] == 'h' else 'column x', c, p0, p1, st, s))
    poly = [ch not in 'g.0123' for ch in s]
    want = (lambda b: not b) if a[4] == 'row' else (lambda b: b)
    runs, i = [], 0
    while i < len(s):
        if want(poly[i]):
            j = i
            while j < len(s) and want(poly[j]):
                j += 1
            if j - i >= opt['--min']:
                runs.append('%d-%d %s' % (p0 + i * st, p0 + (j - 1) * st, s[i:j]))
            i = j
        else:
            i += 1
    print('  %s: %s' % ('not poly' if a[4] == 'row' else 'redder than ground', '; '.join(runs) or 'none'))


if __name__ == '__main__':
    main()
