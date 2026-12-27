#!/usr/bin/env python3
"""The last uncertain stretch of `bc1_dec00_n`'s thin metal (x 8637-8650), over `nor17`'s load tie box, read
as tools/bc1_r12_m.py reads the three stretches further north (`bc3` run 5; re-read items R12 and R41).

usage: bc3_r12_m.py [--at NAME] [--pad N] [--xw N] [--xe N] [options passed on to eof_edgepair.py]
       bc3_r12_m.py --own [--ctl NAME] [--pad N] [--xw N] [--xe N] [--win N] [--d N] [--cshift N]
       bc3_r12_m.py --cut [--layers metal,metal1] [--step N] [--flank]

The stretch is `N`, y 17199-17250 (`?M 8643,17199 y17250` in trace/eof.txt until this run): the tie box of
the NOR `nor17`'s load (ring x 8632-8664, y 17204-17238; bright centre x 8644-8656, y 17218-17231). The box
is WIDER than the metal on its east side: the metal's east edge line (x 8654) lies inside the centre.
Copies of the build (offsets from ours, as tools/bc1_hits.py lists them from tools/findcell.py):
  ours  0,0
  e5    -4688,-12103   `tl3`'s `tl3_enor` e5, under the thin metal x 3948-3962 (firm metal)
  tl5   -3605,-13924   `tl5`'s, under its thin metal W x 5032-5044 (firm metal)
  tla   -5729,-12579   `tla`'s, under thin E x 2907-2921 (`?M` there)
  lc1   -3755,-9869    `lc1`'s, NO metal over it (the default uncovered control)
  bc4   1128,-44       `bc4`'s, NO metal over it
The options and the tests are tools/bc1_r12_m.py's (read its docstring): the plain run is
tools/eof_edgepair.py on the stretch at one copy; --own marks the rows that have a line of the metal's
own (absent in the clean shot at ours and in the same metal shot at the uncovered copy); --cut prints, per
row, the box's bright centre (the peak between x 8640 and x 8652, and where the brightness falls half way
to the darkest sample on each side inside x 8624-8672) at ours and at every copy, and with --flank the
outer flank of the dark band east of the centre.
It decides nothing: the rows of a long run are read in views and in the stripped shots.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bc1_r12_m as base                                      # noqa: E402

STRETCHES = [('N', 17199, 17250)]
COPIES = {'N': {'ours': (0, 0), 'e5': (-4688, -12103), 'tl5': (-3605, -13924), 'tla': (-5729, -12579),
                'lc1': (-3755, -9869), 'bc4': (1128, -44)}}
CTL = {'N': 'lc1'}


def cut(only, rest):
    import numpy as np
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    layers, step, fl = ['metal', 'metal1'], 2, False
    i = 0
    while i < len(rest):
        if rest[i] == '--layers':
            layers = rest[i + 1].split(','); i += 2
        elif rest[i] == '--step':
            step = int(rest[i + 1]); i += 2
        elif rest[i] == '--flank':
            fl = True; i += 1
        else:
            sys.exit('--cut takes --layers, --step and --flank')
    F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy', 'acid1': 'acid1.npy', 'acid': 'acid_aligned.npy'}
    X0, X1, CW, CE, FE = 8624, 8672, 8640, 8652, 8664

    def edges(img, dx, dy, y, flank=False):
        r = np.asarray(img[y + dy - 1:y + dy + 2, X0 + dx:X1 + dx + 1, :3], dtype=float).mean(axis=2).mean(axis=0)
        k = CW - X0 + int(np.argmax(r[CW - X0:CE - X0 + 1]))
        pk = r[k]
        lw = r[:k + 1].min(); le = r[k:].min()
        hw, he = (pk + lw) / 2, (pk + le) / 2
        j = k
        while j > 0 and r[j - 1] >= hw:
            j -= 1
        xw = X0 + j - ((r[j] - hw) / (r[j] - r[j - 1]) if j > 0 and r[j] != r[j - 1] else 0)
        j = k
        while j < len(r) - 1 and r[j + 1] >= he:
            j += 1
        xe = X0 + j + ((r[j] - he) / (r[j] - r[j + 1]) if j < len(r) - 1 and r[j] != r[j + 1] else 0)
        m = k + int(np.argmin(r[k:FE - X0 + 1]))
        t = m + int(np.argmax(r[m:m + 9]))
        hf = (r[m] + r[t]) / 2
        j = m
        while j < t and r[j + 1] < hf:
            j += 1
        xf = X0 + j + ((hf - r[j]) / (r[j + 1] - r[j]) if j < t and r[j + 1] != r[j] else 0)
        if flank:
            return xf, r[m], r[t]
        return xw, xe, pk, lw, le

    for name, y0, y1 in STRETCHES:
        names = list(COPIES[name])
        for layer in layers:
            img = np.load(os.path.join(root, 'cache', F[layer]), mmap_mode='r')
            if fl:
                print('== %s  %s: per row, the outer (east) flank of the east band: half-height x (master x), the band\'s darkest, the brightest within 8 px east' % (name, layer))
                print('      y   ' + ''.join('%-16s' % n for n in names))
            else:
                print('== %s  %s: per row, the bright centre between x %d and x %d: west and east half-height x (master x), peak, darkest west, darkest east' % (name, layer, CW, CE))
                print('      y   ' + ''.join('%-30s' % n for n in names))
            for y in range(y0 - 4, y1 + 5, step):
                out = []
                for n in names:
                    dx, dy = COPIES[name][n]
                    if fl:
                        out.append('%6.1f %3d %3d  ' % edges(img, dx, dy, y, True))
                    else:
                        out.append('%6.1f %6.1f %3d %3d %3d    ' % edges(img, dx, dy, y))
                print('  %5d   %s' % (y, ''.join(out)))


if __name__ == '__main__':
    base.STRETCHES, base.COPIES, base.CTL = STRETCHES, COPIES, CTL
    base.cut = cut
    base.main()
