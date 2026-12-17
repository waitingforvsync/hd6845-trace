#!/usr/bin/env python3
"""T7 of the comparator XOR in every copy of the cell `rdp2_xor`: is its strip diffusion?

usage: rdp1_t7.py [prefix]      (run from the repository's root, all trace files loaded)

The test of tools/rdp3_t7.py (which settled T7 in rdp3's 16 slices, notes/blocks/rdp3.md) at each copy of
the text copy `rdp2_xor` that rdp1 and rdp2 use. Per copy: red minus green of the strip left of the q poly,
of the strip right of it, of two field points and of one certain diffusion (node x, left of G1), in the
chip-2 stripped shot, the chip-2 metal shot (the strip is not under metal there) and the clean shot. The
copy is first laid on the metal shot by its own best shift (up to 6 px; printed, with its score) against
the master's rectangle, so that a placement a few pixels off does not move the points.
Last lines: mean, sd, min and max of each column over the copies.
"""
import os, re, sys
import numpy as np, cv2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'acid': 'acid_aligned.npy', 'metal': 'metal.npy', 'acid1b': 'acid1b.npy'}
A = {k: np.load(os.path.join(ROOT, 'cache', v), mmap_mode='r') for k, v in F.items()}
# master points (cell rdp2_xor stands at comparator C, slice s2 = rdp3's master moved by -1,-1691)
PTS = [('strip', 14844, 10456, 10, 6), ('stripE', 14934, 10456, 3, 6), ('field', 14867, 10373, 4, 4),
       ('field2', 14849, 10489, 4, 4), ('diff', 14838, 10312, 4, 4)]
BB = (14600, 10230, 14950, 10480)
def rg(l, x, y, rx, ry):
    c = A[l][y - ry:y + ry + 1, x - rx:x + rx + 1].reshape(-1, 3).astype(float).mean(0)
    return c[0] - c[1]
def grey(l, x0, y0, x1, y1):
    return cv2.cvtColor(np.ascontiguousarray(A[l][y0:y1, x0:x1]), cv2.COLOR_RGB2GRAY)
pre = sys.argv[1] if len(sys.argv) > 1 else ''
offs = [('master', 0, 0)]
for f in ('rdp2', 'rdp1'):
    for ln in open(os.path.join(ROOT, 'trace', f + '.txt')):
        m = re.match(r'@inst rdp2_xor (-?\d+),(-?\d+) (.*?)tag=(\w+)', ln)
        if m:
            assert not m.group(3).strip(), ln
            offs.append((f + ':' + m.group(4), int(m.group(1)), int(m.group(2))))
print('copy            shift score | per shot: ' + ' '.join(p[0] for p in PTS))
tot = {l: [] for l in F}
ref = grey('metal', *BB)
for tag, dx, dy in offs:
    if not tag.startswith(pre) and tag != 'master':
        continue
    big = grey('metal', BB[0] + dx - 6, BB[1] + dy - 6, BB[2] + dx + 6, BB[3] + dy + 6)
    r = cv2.matchTemplate(big, ref, cv2.TM_CCOEFF_NORMED)
    _, sc, _, loc = cv2.minMaxLoc(r)
    sx, sy = loc[0] - 6, loc[1] - 6
    out = []
    for l in F:
        v = [rg(l, x + dx + sx, y + dy + sy, rx, ry) for _, x, y, rx, ry in PTS]
        tot[l].append(v); out.append(l + ' ' + ' '.join('%+4d' % t for t in v))
    print('%-15s %+d,%+d %.2f | ' % (tag, sx, sy, sc) + ' | '.join(out))
for l in F:
    m = np.array(tot[l])
    for nm, fn in (('mean', np.mean), ('sd', np.std), ('min', np.min), ('max', np.max)):
        print('%-7s %-4s ' % (l, nm) + ' '.join('%6.1f' % t for t in fn(m, axis=0)))
