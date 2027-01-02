#!/usr/bin/env python3
"""Re-read item R22 in `cdp1`: the edge lines along each gate of rows B, D and E, at every copy.

usage: tools/t.sh cdp1 cdp1_r22.py PIECE [-v]
       tools/t.sh cdp1 cdp1_r22.py leg

PIECE is one of
  xor   the seven transistors of `cdp1_xor` (row B, lower half), copies b1..b5
  nor   the pull-down of `cdp1_nor` (row B, upper half): the arm's west end and the row through the
        VSS band's east end, the leg and the stub, copies b2..b5, and slice 1's own drawing
  de    `cdp2_cmp`'s copies in rows D and E (the cuts of `cdp2` run 5, 1,778 px further north)
  g0    the two gates of the slice-0 column (g1, g2) and their loads
  leg   the clean shot down the leg of `cdp1_nor`'s gate (x 9421 + 390 k) against the same poly over a
        certain channel (the arm, x 9385 + 390 k) and over certain field (the lower arm): the red
        channel's mean on the arm's rows, the leg's rows and the lower arm's rows, and the darkest
        row between the leg and the lower arm

For each named cut and each copy it prints the dark lines `tools/wl_edges.py` finds along the cut in the
four shots, in the master's coordinates (the copy's offset taken off), so the copies can be read against
each other and against the drawn channel, which is printed beside the cut. `-v` adds the colour between
the lines (wl_edges.py's own output, at the copy's place). A line under a poly is shallow and one at a
metal's edge is the metal's: the list proposes, a view or `tools/px.py` decides.
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

LAYERS = ['metal', 'metal1', 'acid', 'acid1b']

# name, mode, c, p0, p1, what is drawn
XOR = [
    ('A pull-down of n2', 'col', 9511, 3840, 3925, 'band y 3863-3900'),
    ('B pull-down of n2', 'row', 3866, 9240, 9345, 'column x 9268-9318'),
    ('n2 pull-down of ne', 'row', 3810, 9185, 9270, 'column x 9204-9243'),
    ('pair, gate 1 (B)', 'col', 9487, 3660, 3800, 'y 3699-3768'),
    ('pair, gate 2 (A)', 'col', 9532, 3675, 3800, 'y 3699-3768'),
    ('load of ne', 'col', 9296, 3720, 3790, 'band y 3742-3765'),
    ('load of n2', 'row', 3819, 9380, 9445, 'strip x 9400-9427'),
]
NOR = [
    ('arm, west end', 'row', 3556, 9195, 9275, 'channel from x 9228'),
    ('band, leg, stub', 'row', 3590, 9380, 9466, 'band to x 9412, leg x 9412-9436, stub x 9436-9451'),
    ('arm, east end (open part)', 'row', 3556, 9420, 9466, 'poly to x 9436, stub beyond'),
]
NOR1 = [
    ('slice 1: arm', 'row', 3556, 8800, 9010, 'channel x 8838-8962'),
    ('slice 1: band, leg, VCC land', 'row', 3590, 8940, 9012, 'band to x 8962, leg x 8975-8998 over field'),
]
DE = [
    ('bar 1 (p1)', 'row', 6984, 9250, 9450, 'x 9292-9425'),
    ('bar 2 (y)', 'row', 7027, 9262, 9450, 'x 9292-9425'),
    ('pair under ne', 'row', 7091, 9440, 9570, 'x 9475-9539'),
    ('pair, between', 'row', 7113, 9440, 9570, 'x 9475-9539'),
    ('pair under p1', 'row', 7134, 9440, 9570, 'x 9475-9539'),
    ('inverter of x', 'col', 9238, 7160, 7275, 'y 7195-7230'),
    ('c of y; c of ne', 'col', 9466, 7300, 7490, 'y 7324-7365; y 7405-7472'),
    ('q of y', 'col', 9553, 7270, 7410, 'y 7322-7365'),
    ('y of ne', 'col', 9253, 7375, 7470, 'y 7415-7447'),
    ('q of ne', 'col', 9511, 7360, 7490, 'y 7405-7472'),
]
G0 = [
    ('g1 pull-down', 'row', 3527, 8380, 8500, 'column x 8415-8463'),
    ('g2 upper gate', 'row', 3656, 8340, 8440, 'column x 8367-8405'),
    ('g2 lower gate', 'row', 3743, 8340, 8440, 'column x 8367-8405'),
    ('g1 load', 'col', 8560, 3530, 3600, 'band y 3546-3576'),
    ('g2 load', 'col', 8560, 3670, 3780, 'band y 3692-3722'),
]
PIECES = {
    'xor': [(XOR, [(-390, 0, 'b1'), (0, 0, 'b2'), (390, 0, 'b3'), (780, 0, 'b4'), (1170, 0, 'b5')])],
    'nor': [(NOR, [(0, 0, 'b2'), (390, 0, 'b3'), (780, 0, 'b4'), (1170, 0, 'b5')]), (NOR1, [(0, 0, 'b1')])],
    'de': [(DE, [(-390, -1778, 's3'), (0, -1778, 's4'), (390, -1778, 's5'), (780, -1778, 's6'),
                 (1170, -1778, 's7')])],
    'g0': [(G0, [(0, 0, '')])],
}


def lines(layer, mode, c, p0, p1, half=2):
    """wl_edges.py's test: the local minima of R+G+B along the cut, and the plateaus between."""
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
    out = []
    prev = 0
    for i in mins + [n]:
        a0, a1 = prev + (4 if prev else 0), i - (4 if i < n else 0)
        if a1 - a0 >= 3:
            r, g, b = im[a0:a1].mean(0)
            out.append('%d-%d %3d/%3d/%3d' % (p0 + a0, p0 + a1 - 1, r, g, b))
        if i < n:
            out.append('| %d (%d)' % (p0 + i, k[i] / 3))
        prev = i
    return [p0 + i for i in mins], '  '.join(out)


def leg():
    print('the clean shot down the leg of cdp1_nor (mean red; rows: arm 3552-3564, leg 3574-3602, lower arm 3619-3631)')
    print('copy   channel under the arm   lower arm there    the leg: arm rows, leg rows, lower arm rows   darkest row y 3603-3617')
    for dx, tag in [(0, 'b2'), (390, 'b3'), (780, 'b4'), (1170, 'b5')]:
        def red(x, y0, y1):
            return view.raw('acid1b', x - 1 + dx, y0, 3, y1 - y0 + 1).astype(np.float32)[:, :, 0].mean()
        col = view.raw('acid1b', 9420 + dx, 3603, 3, 15).astype(np.float32).mean(1)
        j = int(col.sum(1).argmin())
        print('%-4s   %3d                     %3d                %3d, %3d, %3d                                 y %d: %d/%d/%d' % (
            tag, red(9385, 3552, 3564), red(9385, 3619, 3631), red(9421, 3552, 3564), red(9421, 3574, 3602),
            red(9421, 3619, 3631), 3603 + j, col[j][0], col[j][1], col[j][2]))
    print('control, slice 1 (leg beside the load\'s VCC land, x 8986): arm rows %d, leg rows %d, lower arm rows %d' % tuple(
        view.raw('acid1b', 8985, y0, 3, y1 - y0 + 1).astype(np.float32)[:, :, 0].mean()
        for y0, y1 in ((3552, 3564), (3574, 3602), (3619, 3631))))


def main():
    a = sys.argv[1:]
    verbose = '-v' in a
    a = [x for x in a if x != '-v']
    if not a or (a[0] not in PIECES and a[0] != 'leg'):
        print(__doc__)
        sys.exit(1)
    if a[0] == 'leg':
        leg()
        return
    for cuts, copies in PIECES[a[0]]:
        for name, mode, c, p0, p1, drawn in cuts:
            print('== %s: %s %d %d %d (drawn: %s)' % (name, mode, c, p0, p1, drawn))
            for dx, dy, tag in copies:
                cc = c + (dy if mode == 'row' else dx)
                off = dx if mode == 'row' else dy
                row = []
                for l in LAYERS:
                    m, txt = lines(l, mode, cc, p0 + off, p1 + off)
                    row.append('%s %s' % (l, ' '.join(str(v - off) for v in m) or '-'))
                    if verbose:
                        print('      %-7s %s %d: %s' % (l, mode, cc, txt))
                print('   %-3s %s' % (tag, '   '.join(row)))


if __name__ == '__main__':
    main()
