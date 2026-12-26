#!/usr/bin/env python3
"""Re-read item R16 for what `trace/eof.txt` draws in the left array's east column (larr run 12, 2026-12-26):
the edge lines that bound each drawn shape of the cells `eof_yi`, `eof_yg`, `eof_pd`, `eof_ol`, `eof_ld` and
`eof_mx`, read in every one of the fourteen rows and in four shots.

usage: .venv/bin/python tools/larr_r16.py [--full] [--cut NAME ...] [--layers metal,metal1,acid,acid1b] [--win N]
       .venv/bin/python tools/larr_r16.py --raw NAME [--rows 0,1,13] [--layers ...]
       .venv/bin/python tools/larr_r16.py --list

`tools/tla_r16.py` cuts each channel once along and once across its gate. This tool takes the cuts those
miss (a plate's ends, a poly's cap past its diffusion, a strip beside a rail along its length, a box's
sides): each cut of CUTS below is a row or a column of the MASTER row s1 (y 11470-11947) with the places
where the trace has an edge on it. The cut is carried to each row by that row's `@inst` offset (ROWS) and
`tools/wl_edges.py`'s line finder is run on it (a dark line: a local minimum of R+G+B, 5 px across the cut,
at least 90 below the brighter plateau beside it and 45 below the other). For each drawn edge the nearest
line within --win px (default 9) is printed as its offset from the drawn place, `.` where there is none.

Default output: one line per edge and shot: the median offset over the fourteen rows, the range, and the
rows that lie 4 px or more from the median. `--full` prints every row's offset. `--raw NAME` prints the
lines and the colours between them, as `tools/wl_edges.py` does, for one cut in the rows named.

Limits: the nearest dark line is not always the edge that was meant (a rail's own edge line, a contact's
ring, the margin line beside a thin metal in the fringed stripped shots: tracing guide, trap 4), and a
line under a poly is shallow and may be missed: an offset is a place to look at (`--raw`, then
`tools/px.py`), not a reading. Most shapes are drawn to the inside of their lines, so -3..+3 is "as drawn".
"""
import os
import sys
import numpy as np
os.environ.pop('TRACE', None)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

# row tag, dx, dy from the master row s1 (the @inst lines of eof_mx; eof_ld's s0 and s6 differ by 1 px)
ROWS = [('s0', 0, -477), ('s1', 0, 0), ('s2', 0, 477), ('s3', 0, 954), ('s4', 0, 1431), ('s5', 0, 1909),
        ('s6', 0, 2386), ('s7', 1, 3079), ('s8', 1, 3557), ('s9', 1, 4034), ('s10', 1, 4684), ('s11', 1, 5162),
        ('s12', 1, 5639), ('s13', 1, 6116)]

# name, mode, coordinate, from, to, [(drawn edge, what)], what the cut is
CUTS = [
    # eof_yi: the load of eof_pdg, the pull-down gated by larr_y
    ('yi_plate_w', 'col', 3896, 11575, 11715, [(11590, 'plate top'), (11621, 'strip top'), (11657, 'strip bottom'), (11668, 'plate bottom')], 'load plate, west part'),
    ('yi_foot', 'col', 3911, 11575, 11715, [(11590, 'plate top'), (11621, 'strip top'), (11657, 'strip bottom'), (11678, 'tie box top'), (11703, 'tie box bottom')], 'load plate, foot and tie box (under a thin metal)'),
    ('yi_plate_row', 'row', 11639, 3860, 3960, [(3882, 'plate W'), (3920, 'plate E')], 'across the load plate on its strip'),
    ('yi_gaterow', 'row', 11598, 3870, 4085, [(3884, 'row W end'), (4072, 'stem E edge')], 'the gate row of eof_pdg'),
    ('yi_tab_row', 'row', 11690, 3890, 4060, [(3900, 'tab W'), (3950, 'block W'), (3972, 'block E')], 'tab, N, larr_y block, R1'),
    ('yi_n_band', 'col', 3986, 11625, 11715, [(11641, 'N top'), (11659, 'arm top'), (11680, 'arm bottom'), (11700, 'R1 bottom')], 'N band, the arm, R1 (open strip)'),
    ('yi_arm_f', 'col', 4012, 11610, 11700, [(11627, 'arm end'), (11641, 'active top'), (11680, 'arm bottom')], 'the arm under rail F'),
    ('yi_n_col', 'col', 3941, 11610, 11715, [(11622, 'N top'), (11700, 'N bottom')], "N's column"),
    ('yi_block', 'col', 3961, 11640, 11750, [(11659, 'block top'), (11700, 'active bottom'), (11738, 'block bottom')], "larr_y block (under the segmented metal)"),
    # eof_yg: the second transistor on line Y
    ('yg_col', 'col', 3969, 11745, 11875, [(11756, 'head'), (11772, 'active top'), (11822, 'active bottom'), (11866, 'pad bottom')], 'the gate column'),
    ('yg_east', 'col', 3988, 11755, 11840, [(11772, 'active top'), (11822, 'active bottom')], 'open strip east of the column'),
    ('yg_west', 'col', 3944, 11755, 11840, [(11772, 'active top'), (11822, 'active bottom')], 'west of the column'),
    ('yg_row', 'row', 11797, 3929, 4009, [(3957, 'column W'), (3981, 'column E')], 'across the column'),
    # eof_pd: the two pull-downs gated by eof_pdg
    ('pd_row_u', 'row', 11671, 4022, 4152, [(4050, 'bar W'), (4124, 'PA E')], 'the bar and PA'),
    ('pd_stem', 'col', 4061, 11580, 11700, [(11588, 'row top'), (11643, 'active top'), (11683, 'bar bottom')], 'the stem and the bar'),
    ('pd_bar', 'col', 4083, 11630, 11720, [(11643, 'active top'), (11654, 'bar top'), (11683, 'bar bottom'), (11700, 'active bottom')], 'the bar between stem and PA'),
    ('pd_pa', 'col', 4109, 11630, 11800, [(11654, 'PA top'), (11700, 'active bottom'), (11733, 'active top'), (11779, 'PA bottom')], 'PA, top to bottom (under the west strap)'),
    ('pd_row_dw', 'row', 11745, 4040, 4140, [(4094, 'PA W'), (4124, 'PA E')], 'D_w, its arms, PA (no edge at x 4082 here: the arms)'),
    ('pd_row_notch', 'row', 11716, 4040, 4140, [(4082, 'D_w E'), (4094, 'PA W'), (4124, 'PA E')], 'D_w, the notch, PA over field'),
    ('pd_row_box', 'row', 11793, 4040, 4152, [(4050, 'C strip W'), (4072, 'C strip E')], "the C's west strip and the inner box"),
    ('pd_row_arm', 'row', 11818, 4040, 4152, [(4050, 'arm W'), (4101, 'arm E')], "the C's arm"),
    ('pd_c_w', 'col', 4061, 11740, 11870, [(11755, 'C top'), (11830, 'arm bottom'), (11850, 'active bottom')], "the C's west strip"),
    ('pd_stub', 'col', 4089, 11740, 11880, [(11755, 'C top'), (11782, 'top bar bottom'), (11805, 'arm top'), (11850, 'active bottom'), (11866, 'stub end')], 'top bar, inner box, arm, stub'),
    # eof_ol: the two loads under rail G's west margin
    ('ol_plates', 'col', 4180, 11595, 11830, [(11607, 'upper plate top'), (11620, 'band top'), (11656, 'band bottom'), (11670, 'upper plate bottom'), (11722, 'lower plate top'), (11737, 'band top'), (11803, 'band bottom'), (11814, 'lower plate bottom')], 'both plates, under rail G'),
    ('ol_plates_w', 'col', 4158, 11595, 11830, [(11607, 'upper plate top'), (11620, 'band top'), (11656, 'band bottom'), (11722, 'lower plate top'), (11737, 'band top'), (11803, 'band bottom')], 'both plates, in the open'),
    ('ol_row_u', 'row', 11638, 4095, 4232, [(4151, 'plate W'), (4190, 'plate E'), (4221, 'd2 E')], 'upper load'),
    ('ol_row_l', 'row', 11770, 4095, 4232, [(4127, 'tab W'), (4151, 'plate W'), (4190, 'plate E'), (4221, 'd2 E')], 'lower load'),
    ('ol_d2', 'col', 4210, 11600, 11930, [(11620, 'd2 top'), (11913, 'land bottom')], 'd2 under rail G'),
    ('ol_box_u', 'row', 11690, 4118, 4185, [(4127, 'tab W'), (4169, 'box E')], 'upper tie box'),
    ('ol_box_l', 'row', 11835, 4090, 4185, [(4100, 'body W'), (4169, 'box E')], 'lower tie box'),
    ('ol_tab2', 'col', 4141, 11598, 11860, [(11615, 'upper body top'), (11700, 'upper tab bottom'), (11737, 'lower top'), (11843, 'lower bottom')], 'the tab column, clear of the west strap\'s edge line'),
    ('ol_d2_w', 'row', 11705, 4165, 4235, [(4199, 'd2 W'), (4221, 'd2 E')], 'd2 between the two bands (under rail G)'),
    ('ol_land', 'row', 11886, 4160, 4235, [(4180, 'land W'), (4221, 'land E')], "d2's contact land"),
    ('ol_body_u', 'col', 4115, 11598, 11672, [(11615, 'body top'), (11656, 'body bottom')], 'upper west diffusion (under the west strap)'),
    ('ol_body_l', 'col', 4115, 11770, 11860, [(11783, 'body top'), (11849, 'body bottom')], 'lower west diffusion (under the west strap)'),
    ('ol_sbox', 'col', 4120, 11888, 11968, [(11900, 'box top'), (11957, 'box bottom')], "the west strap's south box"),
    ('pd_f_w', 'row', 11760, 3985, 4062, [(4002, 'wide diffusion W'), (4050, 'C strip W')], "rail F's wide diffusion (under rail F)"),
    ('pd_f_bot', 'col', 4015, 11690, 11872, [(11850, 'wide diffusion bottom')], "rail F's wide diffusion, its south end"),
    # eof_ld: the transistor gated by eof_w15998's line
    ('ld_row', 'row', 11722, 4530, 4675, [(4537, 'column W'), (4566, 'active W'), (4632, 'active E'), (4667, 'L E')], 'the gate band'),
    ('ld_col_w', 'col', 4578, 11683, 11790, [(11694, 'active top'), (11711, 'band top'), (11734, 'band bottom'), (11754, 'active bottom')], 'west part of the active'),
    ('ld_col_e', 'col', 4623, 11683, 11790, [(11694, 'active top'), (11711, 'band top'), (11734, 'band bottom'), (11780, 'box bottom')], 'east part, the contact box'),
    ('ld_pcol', 'col', 4547, 11700, 11790, [(11711, 'column top'), (11778, 'column bottom')], 'the poly column west of the active'),
    # eof_mx: the two wide transistors on the strap's node
    ('mx_col_w', 'col', 4500, 11825, 11955, [(11838, 'N top'), (11853, 'upper gate top'), (11877, 'upper gate bottom'), (11902, 'lower gate top'), (11924, 'lower gate bottom'), (11946, 'S bottom')], 'west part'),
    ('mx_col_neck', 'col', 4556, 11802, 11955, [(11816, 'neck top'), (11853, 'upper gate top'), (11877, 'upper gate bottom'), (11902, 'lower gate top'), (11924, 'lower gate bottom'), (11946, 'S bottom')], 'through the neck'),
    ('mx_col_e', 'col', 4630, 11800, 11955, [(11816, 'N top'), (11830, 'band top'), (11851, 'band bottom'), (11902, 'lower gate top'), (11924, 'lower gate bottom'), (11946, 'S bottom')], 'east part (open gap)'),
    ('mx_row_ug', 'row', 11865, 4425, 4670, [(4434, 'column W'), (4462, 'active W'), (4590, 'Z E'), (4655, 'active E')], 'upper gate, west band, and the M box'),
    ('mx_row_n', 'row', 11840, 4440, 4680, [(4462, 'N strip W'), (4564, 'Z W'), (4655, 'active E'), (4664, 'band end')], 'N strip and the east band'),
    ('mx_row_lg', 'row', 11913, 4320, 4680, [(4462, 'active W'), (4655, 'active E'), (4666, 'band end')], 'lower gate'),
    ('mx_row_nl', 'row', 11822, 4530, 4670, [(4548, 'neck W')], "N's line and the neck's top"),
    ('mx_row_s', 'row', 11935, 4440, 4670, [(4462, 'S W'), (4655, 'S E')], 'S strip'),
    ('mx_s_tie', 'col', 4475, 11920, 11990, [(11955, 'band top'), (11972, 'band bottom')], "S's west end onto the south band"),
]
LAYERS = ['metal', 'metal1', 'acid', 'acid1b']


def find(layer, mode, c, p0, p1, half=2):
    """wl_edges.py's line finder: positions of the dark lines, the smoothed profile, the colours."""
    n = p1 - p0 + 1
    if mode == 'row':
        im = view.raw(layer, p0, c - half, n, 2 * half + 1).astype(np.float32).mean(0)
    else:
        im = view.raw(layer, c - half, p0, 2 * half + 1, n).astype(np.float32).mean(1)
    k = np.convolve(im.sum(1), np.ones(3) / 3, mode='same')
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
    return mins, k, im


def raw_line(layer, mode, c, p0, p1):
    mins, k, im = find(layer, mode, c, p0, p1)
    n = p1 - p0 + 1
    out, prev = [], 0
    for i in mins + [n]:
        a0, a1 = prev + (4 if prev else 0), i - (4 if i < n else 0)
        if a1 - a0 >= 3:
            r, g, b = im[a0:a1].mean(0)
            out.append('%d-%d %3d/%3d/%3d' % (p0 + a0, p0 + a1 - 1, r, g, b))
        if i < n:
            out.append('| %d (%d)' % (p0 + i, k[i] / 3))
        prev = i
    return '  '.join(out)


def main():
    a = sys.argv[1:]
    layers, win, rows = LAYERS, 9, list(range(len(ROWS)))
    if '--layers' in a:
        i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
    if '--win' in a:
        i = a.index('--win'); win = int(a[i + 1]); del a[i:i + 2]
    if '--rows' in a:
        i = a.index('--rows'); rows = [int(v) for v in a[i + 1].split(',')]; del a[i:i + 2]
    if '--list' in a:
        for name, mode, c, p0, p1, edges, what in CUTS:
            print('%-13s %s %d %d %d  %s: %s' % (name, mode, c, p0, p1, what, ', '.join('%d %s' % e for e in edges)))
        return
    if '--raw' in a:
        name = a[a.index('--raw') + 1]
        for cn, mode, c, p0, p1, edges, what in CUTS:
            if cn != name:
                continue
            print('%s: %s %d %d-%d (master), %s; drawn edges %s' % (cn, mode, c, p0, p1, what, ', '.join('%d %s' % e for e in edges)))
            for r in rows:
                tag, dx, dy = ROWS[r]
                for l in layers:
                    if mode == 'row':
                        s = raw_line(l, mode, c + dy, p0 + dx, p1 + dx)
                    else:
                        s = raw_line(l, mode, c + dx, p0 + dy, p1 + dy)
                    print('%-3s %-7s %s' % (tag, l, s))
        return
    full = '--full' in a
    want = None
    if '--cut' in a:
        want = [v for v in a[a.index('--cut') + 1:] if not v.startswith('--')]
    for name, mode, c, p0, p1, edges, what in CUTS:
        if want and name not in want:
            continue
        print('== %s: %s %d %d-%d, %s' % (name, mode, c, p0, p1, what))
        offs = {}
        for l in layers:
            for r in range(len(ROWS)):
                tag, dx, dy = ROWS[r]
                if mode == 'row':
                    mins, k, im = find(l, mode, c + dy, p0 + dx, p1 + dx)
                else:
                    mins, k, im = find(l, mode, c + dx, p0 + dy, p1 + dy)
                for e, w in edges:
                    best = None
                    for m in mins:
                        d = p0 + m - e
                        if abs(d) <= win and (best is None or abs(d) < abs(best)):
                            best = d
                    offs[(e, l, r)] = best
        for e, w in edges:
            print('   %d %s' % (e, w))
            for l in layers:
                v = [offs[(e, l, r)] for r in range(len(ROWS))]
                got = [x for x in v if x is not None]
                if full:
                    print('      %-7s %s' % (l, ' '.join('%3s' % ('.' if x is None else '%+d' % x) for x in v)))
                    continue
                if not got:
                    print('      %-7s no line in any row' % l)
                    continue
                med = int(np.median(got))
                odd = ['%s %s' % (ROWS[r][0], '.' if v[r] is None else '%+d' % v[r]) for r in range(len(ROWS))
                       if v[r] is None or abs(v[r] - med) >= 4]
                print('      %-7s median %+d (%+d..%+d)%s' % (l, med, min(got), max(got), ('; ' + ', '.join(odd)) if odd else ''))


if __name__ == '__main__':
    main()
