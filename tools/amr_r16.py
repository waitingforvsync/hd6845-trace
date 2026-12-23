#!/usr/bin/env python3
"""Re-read item R16 in `amr` (run 6, 2026-12-23): the cuts across every gate that lies in the open.

usage: .venv/bin/python tools/amr_r16.py [NAME ...] [--layers metal,acid] [--copies 0,1,2,3]

Each cut is given in the master's coordinates (column c3, bit 7) and is run at the four copies of
the slice (offsets 0, -390, -781, -1171 = bits 7, 6, 5, 4) with `tools/wl_edges.py`, which prints
the dark lines along the cut and the mean colour between them, shot by shot. The default shots are
the two of chip 2, where open poly is orange (blue under about 73, red over green by 30 or more)
and plain ground is not (blue 80-95). A cut ALONG a gate's poly shows the diffusion's two edge lines
crossing it (a channel); a cut ACROSS it shows what lies on its two flanks. The cuts outside the
slices (the band's pull-downs and the two loads) have one copy each.

With no NAME every cut is printed. `--list` prints the names and what each cut should show.

       .venv/bin/python tools/amr_r16.py --gaps [X0 Y0 X1 Y1] [--min AREA] [--tol N]

The poly's extent where `tools/wl_open.py` does not look: within 9 px of a metal, which is all of a
26-30 px gap between two thin metals. Both METAL shots are used (chip 1's shows open poly redder
still: 119-146/73-88/38-48 against 133-149/113-126/59-73 for plain ground), not the stripped shot,
whose ghost beside a metal reads red (trap 40). Loads every trace file (no TRACE). Prints groups of
  P-not-drawn  poly colour in both metal shots, more than --tol px (default 5) from any drawn P
  P-on-ground  drawn P (--tol px inside it), not under drawn metal, plain-ground colour in both
of at least AREA px2 (default 40). A hit is a place to look at, not a reading: the shadow beside a
metal and an edge line's shoulder give poly colour too (two rows of pixels along a line).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OFFS = [0, -390, -781, -1171]
BITS = ['b7', 'b6', 'b5', 'b4']

# name, mode, coordinate, from, to, what it shows (master's coordinates)
SLICE = [
    ('t1',     'col', 12712, 5610, 5725, 'T1: down the gap data line / n2 metal: land, wr_r3 row y 5667-5690 (gate), strip'),
    ('t2',     'row', 5780, 12640, 12730, 'T2: rail, VSS land, the a poly x 12678-12700 (under the data line), channel side, n2'),
    ('l1',     'row', 5738, 12755, 12850, 'L1: across the load block x 12766-12836; the strip x 12786-12810 under it'),
    ('l1c',    'col', 12802, 5690, 5815, 'L1: down the gap outer line / VCC rail: VCC land, block y 5708-5768, its foot and the tie box to y 5800'),
    ('l2',     'col', 12890, 5650, 5760, 'L2: down the load block y 5670-5712; the strip y 5676-5702 crosses it'),
    ('l2r',    'row', 5689, 12850, 12960, 'L2: along the strip: rail, block x 12862-12918, strip on east'),
    ('t3',     'col', 12981, 5680, 5810, 'T3: down the gate poly x 12970-12992: the q diffusion y 5704-5762 crosses it'),
    ('t3r',    'row', 5735, 12920, 13010, 'T3: across: q diffusion (under the short metal), the gate, the next rail'),
    ('hold',   'col', 12803, 5800, 5890, 'hold: down the gap outer line / VCC rail: block y 5822-5856 over the strip y 5824-5848, band y 5852-5876'),
    ('to1',    'col', 12757, 5875, 5970, 'To1: down the gap n2 metal / outer line: column, gate row y 5906-5932, column'),
    ('to1w',   'col', 12712, 5875, 5970, 'To1: down the gap data line / n2 metal: strip, gate row, source joining the VSS arm'),
    ('tq1',    'col', 12961, 5870, 5945, 'Tq1: down PE x 12950-12973: the arm y 5888-5926 crosses it'),
    ('tq1r',   'row', 5905, 12890, 13010, 'Tq1: across PE on the arm: q line, arm, PE, arm, next rail'),
    ('l3',     'col', 12884, 5880, 6005, 'L3: down the gap VCC rail / q line: arm, tie cell, block y 5942-5996 (over field here)'),
    ('tx',     'col', 12670, 5930, 6030, 'Tx: down the gap rail / data line: VSS arm, nor row y 5964-5989, x column'),
    ('l4',     'row', 6037, 12690, 12815, 'L4: along the strip: x land, block x 12720-12756 (n2 metal over it), strip to the VCC land'),
    ('l4c',    'col', 12712, 5995, 6120, 'L4: down the gap data line / n2 metal: nor row, x land, tie poly, x arm'),
    ('tc2',    'col', 12940, 5995, 6135, 'Tc2: down PF x 12930-12951: the diffusion y 6022-6092 crosses it'),
    ('tq2',    'col', 12982, 5995, 6110, 'Tq2: down PE x 12972-12993: the diffusion y 6022-6092 crosses it'),
    ('pair',   'row', 6055, 12890, 13010, 'series pair: q line, PF, middle node, PE, next rail'),
    ('big1',   'col', 12670, 6130, 6290, 'big pull-down, gap rail / data line: (top row is east of here) VSS land, gate row y 6215-6241, the line'),
    ('big2',   'col', 12712, 6130, 6290, 'big pull-down, gap data line / n2 metal: top row y 6142-6169, VSS, gate row y 6215-6241, the line y 6246-6272'),
    ('big3',   'col', 12760, 6130, 6290, 'big pull-down, gap n2 metal / outer line: the same'),
    ('big4',   'col', 12805, 6130, 6290, 'big pull-down, gap outer line / VCC rail: the same'),
    ('bige',   'row', 6200, 12835, 12915, 'big pull-down, east side (b5-b7): VCC rail, the gate x 12858-12881, strip in the gap, q line'),
]
ONE = [
    ('c0load',  'row', 6186, 11700, 11830, "b4: along amr_eq_r3's load band: pad, q line, block x 11746-11782, band"),
    ('c0loadc', 'col', 11764, 6115, 6300, 'b4: down the load block y 6136-6246 and its tie box y 6247-6288'),
    ('z7',      'col', 12890, 6400, 6550, 'zero pull-down b7: q row y 6412-6429 (over field), source box, gate row y 6478-6498, band strip'),
    ('z6',      'col', 12500, 6400, 6550, 'zero pull-down b6: the same'),
    ('z5',      'col', 12109, 6400, 6550, 'zero pull-down b5: the same'),
    ('z4',      'col', 11760, 6400, 6550, 'zero pull-down b4: the same'),
    ('z4arm',   'row', 6460, 11630, 11720, 'zero pull-down b4: the arm x 11655-11672 in the open east of the VCC rail, over field'),
    ('zload',   'row', 6446, 11495, 11660, "r3_hi_zero's load: strip, plate x 11537-11575, channel side, VCC land under the rail"),
    ('zloadc',  'col', 11556, 6385, 6550, "r3_hi_zero's load: down the plate y 6400-6497 and its tie box y 6501-6539"),
]


def run(mode, c, p0, p1, layers):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'wl_edges.py'), mode, str(c), str(p0), str(p1),
                        '--layers', layers], capture_output=True, text=True)
    return r.stdout.rstrip()


def gaps(a):
    os.environ.pop('TRACE', None)
    import numpy as np
    import cv2
    sys.path.insert(0, HERE)
    import view
    import tracelib
    import wl_open
    opt = {'--min': 40, '--tol': 5}
    for k in list(opt):
        if k in a:
            i = a.index(k)
            opt[k] = int(a[i + 1])
            del a[i:i + 2]
    x0, y0, x1, y1 = [int(t) for t in a[:4]] if len(a) >= 4 else (11440, 5540, 13050, 6600)
    w, h = x1 - x0, y1 - y0
    m2 = cv2.blur(view.raw('metal', x0, y0, w, h).astype(np.float32), (3, 3))
    m1 = cv2.blur(view.raw('metal1', x0, y0, w, h).astype(np.float32), (3, 3))
    items = tracelib.Trace().query(x0 - 60, y0 - 60, x1 + 60, y1 + 60)
    P = wl_open.raster(items, 'P', x0, y0, w, h)
    M = wl_open.raster(items, 'M', x0, y0, w, h)
    rg2, rg1 = m2[..., 0] - m2[..., 1], m1[..., 0] - m1[..., 1]
    poly = (m2[..., 2] < 70) & (rg2 >= 18) & (m2[..., 0] >= 105) & (m2[..., 0] < 185) & \
           (m1[..., 2] < 60) & (rg1 >= 40) & (m1[..., 0] >= 100) & (m1[..., 0] < 185)
    plain = (m2[..., 2] >= 75) & (m2[..., 0] >= 135) & (m1[..., 0] >= 120) & (rg1 < 30) & (m1[..., 2] >= 60)
    tol = opt['--tol']
    n = 0
    for name, mk in (('P-not-drawn', poly & ~wl_open.grow(P, tol) & ~M),
                     ('P-on-ground', plain & wl_open.shrink(P, tol) & ~wl_open.grow(M, 2))):
        cnt, lab, st, _ = cv2.connectedComponentsWithStats(mk.astype(np.uint8), connectivity=8)
        for i in range(1, cnt):
            if st[i, cv2.CC_STAT_AREA] < opt['--min']:
                continue
            bx, by, bw, bh, ar = st[i]
            k = lab == i
            print('%-12s x %5d-%5d  y %5d-%5d  %5d px2   metal %3d %3d %3d  metal1 %3d %3d %3d' % (
                name, x0 + bx, x0 + bx + bw - 1, y0 + by, y0 + by + bh - 1, ar, *m2[k].mean(0), *m1[k].mean(0)))
            n += 1
    print('%d groups of %d px2 or more in x %d-%d, y %d-%d' % (n, opt['--min'], x0, x1, y0, y1))


def main():
    a = sys.argv[1:]
    if '--gaps' in a:
        a.remove('--gaps')
        return gaps(a)
    layers = 'metal,acid'
    copies = [0, 1, 2, 3]
    if '--layers' in a:
        i = a.index('--layers')
        layers = a[i + 1]
        del a[i:i + 2]
    if '--copies' in a:
        i = a.index('--copies')
        copies = [int(v) for v in a[i + 1].split(',')]
        del a[i:i + 2]
    if '--list' in a:
        for n, m, c, p0, p1, w in SLICE + ONE:
            print(f'{n:8s} {m} {c} {p0}-{p1}  {w}')
        return
    for n, m, c, p0, p1, w in SLICE:
        if a and n not in a:
            continue
        print(f'== {n}: {w}')
        for k in copies:
            o = OFFS[k]
            if m == 'row':
                print(f'-- {BITS[k]}'); print(run(m, c, p0 + o, p1 + o, layers))
            else:
                print(f'-- {BITS[k]}'); print(run(m, c + o, p0, p1, layers))
    for n, m, c, p0, p1, w in ONE:
        if a and n not in a:
            continue
        print(f'== {n}: {w}')
        print(run(m, c, p0, p1, layers))


if __name__ == '__main__':
    main()
