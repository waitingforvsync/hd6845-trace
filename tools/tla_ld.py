#!/usr/bin/env python3
"""Was cache/scratch/tla/ld.py; committed in run 16 because the notes cite it. Scratch (run 6): profiles of one 'standard' load tie. usage: ld.py YT   (YT = top of the tab as drawn; c1's is 3158)
Same numbers as tools/px.py (3x3 means of the aligned shots)."""
import sys, os, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}
A = {k: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for k, f in F.items()}
def v(lay, ch, x, y):
    m = A[lay][y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).mean(0)
    return {'r': m[0], 'g': m[1], 'b': m[2], 'rg': m[0] - m[1], 'gb': m[1] - m[2]}[ch]
def row(y, x0, x1, s, chans):
    print('row y %d   x %d..%d step %d' % (y, x0, x1, s))
    print('   %-10s' % 'x' + ' '.join('%4d' % x for x in range(x0, x1 + 1, s)))
    for lay, ch in chans:
        print('   %-10s' % (lay + ' ' + ch) + ' '.join('%4d' % v(lay, ch, x, y) for x in range(x0, x1 + 1, s)))
def col(x, y0, y1, s, chans):
    print('col x %d   y %d..%d step %d' % (x, y0, y1, s))
    print('   %-10s' % 'y' + ' '.join('%4d' % y for y in range(y0, y1 + 1, s)))
    for lay, ch in chans:
        print('   %-10s' % (lay + ' ' + ch) + ' '.join('%4d' % v(lay, ch, x, y) for y in range(y0, y1 + 1, s)))
ALL = [('acid1b', 'r'), ('acid1b', 'g'), ('acid1b', 'b'), ('acid', 'r'), ('acid', 'rg'), ('metal', 'r'), ('metal', 'b'), ('metal1', 'r'), ('metal1', 'g')]
yt = int(sys.argv[1])
what = sys.argv[2] if len(sys.argv) > 2 else 'abcde'
if 'a' in what: row(yt + 11, 2838, 2956, 3, ALL)                 # through the tab and the box centre
if 'b' in what: col(2918, yt - 60, yt + 42, 3, ALL)              # down thin E: node box, tail, box, below
if 'c' in what: row(yt - 12, 2893, 2953, 3, ALL)                 # the tail above the box
if 'd' in what: col(2941, yt - 70, yt + 50, 4, ALL)              # the open gap between E and R3
if 'e' in what: col(2870, yt - 84, yt + 40, 3, [('metal', 'r'), ('metal', 'b'), ('metal1', 'r'), ('metal1', 'g'), ('acid', 'rg'), ('acid1b', 'r')])   # down the plate
