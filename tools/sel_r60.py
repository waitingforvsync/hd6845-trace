#!/usr/bin/env python3
"""Re-read item R60 (`sel` run 3, 2026-12-23): the edge lines along one cut at every copy of a cell.

usage: tools/t.sh sel sel_r60.py cut row Y X0 X1 [--at "0,0 0,-260 ..."] [--layers a,b] [--colour]
       tools/t.sh sel sel_r60.py cut col X Y0 Y1 [--at ...] [--layers a,b] [--colour]
       tools/t.sh sel sel_r60.py invw | invs | rwr [--layers a,b] [--colour]

`tools/wl_edges.py`'s line finder (a dark line is a local minimum of R+G+B, 5 px across the cut, at
least 90 below the brighter plateau beside it and 45 below the other), run on the same cut at each
copy of a cell and printed in the MASTER's coordinates (the copy's offset is subtracted), one line per
copy and shot, so that the copies read side by side: `15662 15710` at three copies is the same edge
at all three. With --colour the mean R/G/B between the lines is printed too, as wl_edges.py does.

The presets are the cuts the right-hand gate column's cells were sized from (notes/blocks/sel.md,
"Run 3", R60): `invw` the weak inverter at its three copies (the first inverters of the R14, R15 and
R17 buffers), `invs` the strong inverter at its five (the second inverters of the four buffers and the
R16 buffer's first), `rwr` the inverter + NOR cell at R15 and R14 and, as controls, at `bd3`'s two
copies south of them (R12, R13). Each preset line names what the trace draws along the cut.

A line under a poly, or under the supply rail in a metal shot, is shallow and may be missing: read
the clean shot there (protected colours), and the numbers, not only the list. A missing line is a
place to look at, not a reading.
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

LAYERS = ['metal', 'metal1', 'acid', 'acid1b']


def lines(layer, mode, c, p0, p1, half=2):
    n = p1 - p0 + 1
    if mode == 'row':
        im = view.raw(layer, p0, c - half, n, 2 * half + 1).astype(np.float32).mean(0)
    else:
        im = view.raw(layer, c - half, p0, 2 * half + 1, n).astype(np.float32).mean(1)
    s = im.sum(1)
    k = np.convolve(s, np.ones(3) / 3, mode='same')
    mins = []
    for i in range(2, n - 2):
        if k[i] <= k[i - 1] and k[i] < k[i + 1]:
            lo, hi = max(0, i - 14), min(n, i + 15)
            if max(k[lo:i].max(), k[i:hi].max()) - k[i] >= 90 and min(k[lo:i].max(), k[i:hi].max()) - k[i] >= 45:
                if mins and i - mins[-1] < 6:
                    if k[i] < k[mins[-1]]:
                        mins[-1] = i
                else:
                    mins.append(i)
    return im, mins


def cut(mode, c, p0, p1, at, layers, colour, what=''):
    print('== %s %d, %d-%d%s' % (mode, c, p0, p1, ('   drawn: ' + what) if what else ''))
    for dx, dy in at:
        for l in layers:
            cc, q0, q1 = (c + dy, p0 + dx, p1 + dx) if mode == 'row' else (c + dx, p0 + dy, p1 + dy)
            off = dx if mode == 'row' else dy
            im, mins = lines(l, mode, cc, q0, q1)
            n = q1 - q0 + 1
            out, prev = [], 0
            for i in mins + [n]:
                a0, a1 = prev + (4 if prev else 0), i - (4 if i < n else 0)
                if colour and a1 - a0 >= 3:
                    r, g, b = im[a0:a1].mean(0)
                    out.append('[%d/%d/%d]' % (r, g, b))
                if i < n:
                    out.append('%d' % (q0 + i - off))
                prev = i
            print('  %-9s %-7s %s' % ('%d,%d' % (dx, dy), l, ' '.join(out)))


INVW_AT = [(0, 0), (0, -260), (0, -521)]
INVW = [    # cell sel_invw: master the R14 buffer's first inverter; copies R15's and R17's
    ('row', 15694, 15575, 15765, 'the bar: channel x 15665-15708 under the rail (lines 15663, 15708), rail edge 15718, the bar ends x 15729'),
    ('col', 15686, 15625, 15750, 'land from y 15636, contact ring, the bar y 15684-15704, band to y 15734'),
    ('row', 15726, 15600, 15895, 'box 15606-15636, wire, band 15662-15724, wire, plate 15780-15834 (rail edge 15795), land from 15848'),
    ('col', 15812, 15655, 15770, 'plate y 15695-15756 over the strip y 15713-15741'),
    ('col', 15763, 15655, 15745, 'tie arm x 15756-15770: no line between its top (y 15671) and the wire\'s south edge (y 15733)'),
    ('row', 15679, 15740, 15815, 'tie: arm x 15756-15786, box x 15772-15800'),
]
INVS_AT = [(0, 0), (0, -260), (0, -521), (0, -781), (0, -911)]
INVS = [    # cell sel_invs: master the R14 buffer's second inverter; copies R15's, R17's, R16's second and R16's first
    ('row', 15824, 15575, 15775, 'the bar: channel x 15609-15741, rail edges 15665 and 15718, the bar ends x 15758'),
    ('col', 15686, 15755, 15875, 'land y 15765-15815, contact ring, the bar y 15813-15835, band to y 15863'),
    ('col', 15650, 15780, 15890, 'west of the rail: sliver from y 15794, the bar, band'),
    ('col', 15730, 15780, 15890, 'east of the rail: sliver from y 15794, the bar, band to y 15863'),
    ('col', 15825, 15775, 15910, 'plate y 15787-15899 over the strip y 15802-15870'),
    ('row', 15836, 15725, 15895, 'band to x 15741, field, strip from x 15789 under the plate x 15805-15844 (rail edge 15795), land from x 15848'),
    ('col', 15758, 15835, 15905, 'tie: wire y 15847-15859, box y 15858-15887, foot row y 15883-15899'),
    ('col', 15781, 15836, 15870, 'the output wire clear of the box, y 15847-15859'),
]
RWR_AT = [(0, 0), (0, 304), (0, 608), (0, 912)]
RWR = [     # cell sel_rwr: master R15's pair, copy R14's; 0,608 and 0,912 are bd3_rwr's two (R12, R13), reviewed there
    ('row', 15954, 15575, 15765, 'inverter bar: channel x 15665-15708, the bar ends x 15729'),
    ('col', 15686, 15875, 16260, 'land 1 (from y 15896 at R15), bar 15944-15964, band to 15993, land 2 from 16026, gate A 16072-16094, node, gate B 16160-16182, land 3 to 16245'),
    ('row', 16083, 15575, 15760, 'gate A: strip x 15640-15708, the bar ends x 15721'),
    ('row', 16171, 15540, 15760, 'gate B: from the contact on T15, strip x 15640-15708, the bar ends x 15721'),
    ('col', 15650, 16040, 16215, 'west of the rail: strip y 16054-16201 with both bars across it'),
    ('row', 16127, 15600, 15895, 'box 15606-15636, strip, band east from 15700 under the plate 15763-15803 to the land from 15848'),
    ('col', 15783, 16075, 16210, 'NOR load: plate y 16090-16168 over the band y 16111-16144; the plate\'s south end and the tie box to y 16195'),
    ('col', 15740, 16100, 16210, 'tie arm x 15732-15749: no line between the band (y 16111) and its foot (y 16194)'),
    ('row', 16185, 15720, 15800, 'tie: foot x 15732-15770, box x 15756-15790'),
    ('col', 15812, 15915, 16030, 'inverter load: plate y 15954-16015 over the strip y 15972-16000'),
    ('col', 15763, 15915, 16005, 'inverter load: tie arm, no line between y 15930 and the wire\'s south edge'),
    ('row', 15938, 15740, 15815, 'inverter load tie: arm x 15756-15786, box x 15772-15800'),
]
PRESETS = {'invw': (INVW, INVW_AT), 'invs': (INVS, INVS_AT), 'rwr': (RWR, RWR_AT)}


def main():
    a = sys.argv[1:]
    layers, colour, at = LAYERS, False, [(0, 0)]
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1].split(',')
        del a[i:i + 2]
    if '--colour' in a:
        a.remove('--colour')
        colour = True
    if '--at' in a:
        i = a.index('--at')
        at = [tuple(int(v) for v in t.split(',')) for t in a[i + 1].split()]
        del a[i:i + 2]
    if a[0] == 'cut':
        cut(a[1], int(a[2]), int(a[3]), int(a[4]), at, layers, colour)
    elif a[0] in PRESETS:
        cuts, where = PRESETS[a[0]]
        for m, c, p0, p1, what in cuts:
            cut(m, c, p0, p1, where, layers, colour, what)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
