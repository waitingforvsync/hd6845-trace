#!/usr/bin/env python3
"""The hold device of line Y (cell larr_yhold) in each of the fourteen rows of the left array: median
colours of its parts, as text.

usage: larr_yhold_rows.py [bands|contact|gap|foot]

Coordinates are the master's (row s1); the copies at the offsets of tools/larr_rows.py.
bands    clean shot under rail F (x 4006-4044): the block's upper part (poly on field), the middle band (poly
         over the channel), the lower part, the field strip south of the block, the foot band (diffusion),
         and pink field east of the pad
contact  the ring (4012,11872): centre and ring in both metal shots, the hole against the pad in the three stripped shots
gap      the open gap x 3978-3986 in chip 2's two shots and the clean shot: the area (y 11884-11914), field (y 11930-11936), the foot band (y 11950-11955)
foot     the foot band (y 11949-11954): under the line's metal, in the gap, under rail F, in the gap east of it (chip-2 metal shot's blue too), at the south box
"""
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists(os.path.join(ROOT, 'cache', 'acid1b.npy')):
    ROOT = os.getcwd()
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}
OFFS = [(0, -478), (0, 0), (0, 477), (0, 954), (0, 1431), (0, 1909), (0, 2385),
        (1, 3079), (1, 3557), (1, 4034), (1, 4684), (1, 5162), (1, 5639), (1, 6116)]
A = {}
def img(l):
    if l not in A:
        A[l] = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
    return A[l]
def med(l, x0, x1, y0, y1, o):
    dx, dy = o
    p = img(l)[y0 + dy:y1 + dy + 1, x0 + dx:x1 + dx + 1].reshape(-1, 3).astype(float)
    return '%3d/%3d/%3d' % tuple(int(v) for v in np.median(p, axis=0))
SETS = {
 'bands': [('upper', 'acid1b', 4006, 4044, 11890, 11894), ('middle', 'acid1b', 4006, 4044, 11907, 11914),
           ('lower', 'acid1b', 4006, 4044, 11927, 11931), ('strip', 'acid1b', 4006, 4044, 11936, 11937),
           ('foot', 'acid1b', 4006, 4044, 11949, 11954), ('field', 'acid1b', 4036, 4046, 11866, 11878)],
 'contact': [('m2 centre', 'metal', 4009, 4015, 11869, 11875), ('m2 ringW', 'metal', 3996, 4002, 11869, 11875),
             ('m1 centre', 'metal1', 4009, 4015, 11869, 11875), ('m1 ringW', 'metal1', 3996, 4002, 11869, 11875),
             ('acid hole', 'acid', 4008, 4016, 11869, 11875), ('acid1 hole', 'acid1', 4008, 4016, 11869, 11875),
             ('clean hole', 'acid1b', 4008, 4016, 11869, 11875), ('clean pad', 'acid1b', 4022, 4027, 11864, 11880)],
 'gap': [('m2 area', 'metal', 3978, 3986, 11884, 11914), ('m2 field', 'metal', 3978, 3986, 11930, 11936),
         ('m2 foot', 'metal', 3978, 3986, 11950, 11955), ('acid area', 'acid', 3978, 3986, 11884, 11914),
         ('acid field', 'acid', 3978, 3986, 11930, 11936), ('acid foot', 'acid', 3978, 3986, 11950, 11955),
         ('clean area', 'acid1b', 3979, 3985, 11884, 11914), ('clean field', 'acid1b', 3979, 3985, 11930, 11936)],
 'foot': [('line', 'acid1b', 3946, 3966, 11949, 11954), ('gapW m2', 'metal', 3976, 3988, 11949, 11954),
          ('rail', 'acid1b', 4000, 4046, 11949, 11954), ('gapE m2', 'metal', 4058, 4088, 11949, 11954),
          ('gapE acid', 'acid', 4058, 4088, 11949, 11954), ('box', 'acid1b', 4098, 4110, 11949, 11954)],
}
def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'bands'
    cols = SETS[which]
    print('     ' + ' | '.join('%-11s' % c[0] for c in cols))
    for i, o in enumerate(OFFS):
        print('s%-3d ' % i + ' | '.join(med(c[1], c[2], c[3], c[4], c[5], o) for c in cols))
if __name__ == '__main__':
    main()
