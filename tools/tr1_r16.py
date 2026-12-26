#!/usr/bin/env python3
"""Re-read item R16 for what `trace/eof.txt` draws in the top-right row (tr1 run 3, 2026-12-26): the edge lines
that bound the drawn shapes of the four latch cells (x 12300-14250) and of the gates east of them (the three
wide transistors T3, T2, T, the two inverters of the VSYNC switch, the NOR and the row's last inverter), read
in four shots.

usage: .venv/bin/python tools/tr1_r16.py [--full] [--cut NAME ...] [--group cell|east] [--layers metal,metal1,acid,acid1b] [--win N]
       .venv/bin/python tools/tr1_r16.py --raw NAME [--copies 0,3] [--layers ...]
       .venv/bin/python tools/tr1_r16.py --strips [--layers metal,acid]
       .venv/bin/python tools/tr1_r16.py --list

`tools/tla_r16.py` cuts each channel once along and once across its gate. This tool takes the cuts those miss
(a plate's ends, a poly's cap or foot past its diffusion, a strip in the gap beside a rail, a box's sides), as
`tools/larr_r16.py` does for the left array's east column, whose line finder it uses (a dark line: a local
minimum of R+G+B, 5 px across the cut, at least 90 below the brighter plateau beside it and 45 below the
other). Each cut of CUTS is a row or a column with the places where the trace has an edge on it. A cut of
the group `cell` is given in the coordinates of cell 4 (x 13730-14210) and carried to cells 3, 2 and 1 by
CELLS (the four cells are drawn flat in `trace/eof.txt`, 477-478 px apart); a cut of the group `east` is
read once, where it is. For each drawn edge the nearest line within --win px (default 9) is printed as its
offset from the drawn place, `.` where there is none.

Default output: one line per edge and shot with the offset at each copy (cells in the order 1 2 3 4).
`--raw NAME` prints the lines and the colours between them, as `tools/wl_edges.py` does. `--strips` prints the
same for a column down each diffusion strip in the two gaps beside the upper rail (STRIPS), at every copy: a
strip that is one diffusion shows no line between the rail's edge line and the thin metal's.

Limits: those of `tools/larr_r16.py`. The nearest dark line is not always the edge that was meant (a rail's
own edge line, a contact's ring, the margin line beside a thin metal in the fringed stripped shots: tracing
guide, trap 4), and a line under a poly is shallow and may be missed: an offset is a place to look at
(`--raw`, then `tools/px.py`), not a reading. Most shapes are drawn to the inside of their lines, so -5..+5
with the sign pointing out of the shape is "as drawn".
"""
import os
import sys
os.environ.pop('TRACE', None)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import larr_r16 as L

LAYERS = ['metal', 'metal1', 'acid', 'acid1b']
CELLS = [('c1', -1432), ('c2', -955), ('c3', -477), ('c4', 0)]

# name, group, mode, coordinate, from, to, [(drawn edge, what)], what the cut is
CUTS = [
    # ---- the cell's west gate: gate X, R2, gate Y, the third pull-down, the load
    ('wg_gap_row', 'cell', 'row', 3727, 13735, 13895, [(13752, 'active W'), (13775, 'X W'), (13793, 'X E'), (13817, 'R2 W'), (13838, 'R2 E'), (13876, 'active E')], 'the gap north of the upper rail: active area, gate X, R2'),
    ('wg_rail_row', 'cell', 'row', 3762, 13720, 13895, [(13734, 'band W'), (13876, 'band E')], 'the band under the upper rail'),
    ('wg_mid_col', 'cell', 'col', 13806, 3690, 3800, [(3708, 'active top'), (3780, 'band bottom')], 'diff B between gate X and R2'),
    ('wg_x_foot', 'cell', 'col', 13791, 3760, 3815, [(3780, 'band bottom'), (3795, 'X foot end')], "gate X's foot south of the band"),
    ('wg_r2_foot', 'cell', 'col', 13835, 3760, 3815, [(3780, 'band bottom'), (3792, 'R2 foot end')], "R2's foot south of the band"),
    ('wg_y_col', 'cell', 'col', 13914, 3640, 3750, [(3690, 'node top'), (3716, 'node bottom'), (3729, 'Y foot end')], "gate Y's column over the node's east part"),
    ('wg_arm_col', 'cell', 'col', 13944, 3675, 3750, [(3690, 'arm top')], 'the VSS arm east of gate Y'),
    ('wg_arm_row', 'cell', 'row', 3727, 13925, 13965, [(13938, 'neck W'), (13950, 'neck E')], "the arm's neck in the gap"),
    ('wg_cap_col', 'cell', 'col', 13871, 3650, 3700, [(3663, 'cap top'), (3680, 'box top')], "the node's north box and its poly cap"),
    ('wg_strip_row', 'cell', 'row', 3808, 13740, 13895, [(13757, 'neck W'), (13768, 'neck E'), (13782, 'col W'), (13800, 'col E'), (13858, 'node strip W'), (13874, 'node strip E')], 'the gap south of the upper rail: diff A neck, the second-way-out column, the node strip'),
    ('wg_p3_col', 'cell', 'col', 13791, 3800, 3905, [(3817, 'cap'), (3835, 'wire top'), (3870, 'box bottom'), (3899, 'foot bottom')], 'the second-way-out column: cap, channel, foot'),
    ('wg_p3_row', 'cell', 'row', 3860, 13745, 13835, [(13756, 'box W'), (13782, 'col W'), (13800, 'col E'), (13820, 'box E')], "the neck's box under the column"),
    ('wg_p3_box', 'cell', 'col', 13766, 3835, 3885, [(3870, 'box bottom')], "the neck's box west of the column"),
    ('wg_p3_pocket', 'cell', 'col', 13813, 3825, 3885, [(3838, 'pocket top'), (3870, 'box bottom')], 'the pocket east of the column'),
    ('wg_plate_row', 'cell', 'row', 3866, 13870, 13970, [(13884, 'plate W'), (13901, 'strip W'), (13929, 'strip E'), (13955, 'plate E')], "the west gate's load plate, north of the metal y 3876-3890"),
    ('wg_plate_w', 'cell', 'col', 13891, 3840, 3920, [(3852, 'plate top'), (3905, 'plate bottom')], 'the plate, west wing'),
    ('wg_plate_e', 'cell', 'col', 13944, 3840, 3920, [(3852, 'plate top'), (3905, 'plate bottom')], 'the plate, east wing (gate A south column)'),
    ('wg_plate_c', 'cell', 'col', 13915, 3840, 3925, [(3852, 'plate top'), (3905, 'plate bottom')], 'the plate over the strip'),
    # ---- the node gate: gate A, rst_lat, gate C, the load
    ('ng_a_col', 'cell', 'col', 13972, 3715, 3830, [(3726, 'A free N end'), (3734, 'box top'), (3780, 'box bottom'), (3818, 'A foot bottom')], "gate A's column"),
    ('ng_vssw_col', 'cell', 'col', 13948, 3720, 3800, [(3734, 'box top'), (3780, 'box bottom')], 'the west VSS box'),
    ('ng_vssw_row', 'cell', 'row', 3762, 13895, 14000, [(13912, 'box W'), (13962, 'A W'), (13983, 'A E')], 'the west VSS box and gate A under the rail'),
    ('ng_ser_col', 'cell', 'col', 14066, 3690, 3790, [(3704, 'active top'), (3771, 'band bottom')], 'the series node between rst_lat and gate C'),
    ('ng_gap_row', 'cell', 'row', 3727, 13980, 14130, [(13999, 'node W'), (14034, 'rst_lat W'), (14053, 'rst_lat E'), (14079, 'C W'), (14098, 'C E'), (14116, 'active E')], 'the gap north of the rail: node, rst_lat, gate C'),
    ('ng_node_row', 'cell', 'row', 3784, 13975, 14035, [(13988, 'node W'), (14022, 'node E')], 'the node south under the rail'),
    ('ng_strip_row', 'cell', 'row', 3808, 13980, 14030, [(13996, 'strip W'), (14014, 'strip E')], 'the node strip in the gap'),
    ('ng_rl_foot', 'cell', 'col', 14043, 3755, 3810, [(3771, 'band bottom'), (3792, 'rst_lat foot end')], "rst_lat's foot"),
    ('ng_plate_row', 'cell', 'row', 3866, 13965, 14075, [(13979, 'plate W'), (13996, 'strip W'), (14021, 'strip E'), (14062, 'plate E')], "the node gate's load plate"),
    ('ng_plate_e', 'cell', 'col', 14030, 3840, 3920, [(3852, 'plate top'), (3905, 'plate bottom')], 'the plate, east wing'),
    ('ng_plate_c', 'cell', 'col', 14008, 3840, 3925, [(3852, 'plate top'), (3905, 'plate bottom')], 'the plate over the strip'),
    ('ng_tab_col', 'cell', 'col', 14056, 3795, 3860, [(3810, 'tab free N end')], "the plate's tab north"),
    # ---- the east gate: t on gate C's foot row, the load
    ('eg_row', 'cell', 'row', 3792, 14095, 14175, [(14106, 'box W'), (14146, 'box E'), (14156, 'row E end')], "gate C's foot row over the east VSS box's south part"),
    ('eg_gap_row', 'cell', 'row', 3812, 14090, 14165, [(14106, 'drain W'), (14146, 'drain E')], 'the drain in the gap south of the row'),
    ('eg_drain_col', 'cell', 'col', 14126, 3765, 3860, [(3783, 'row top'), (3802, 'row bottom'), (3853, 'plate top')], 'the east VSS box, the row, the drain'),
    ('eg_plate_row', 'cell', 'row', 3866, 14075, 14210, [(14090, 'plate W'), (14108, 'strip W'), (14137, 'strip E'), (14194, 'wing E end')], "the east gate's load plate and its wing"),
    ('eg_plate_row2', 'cell', 'row', 3893, 14075, 14170, [(14090, 'plate W'), (14108, 'strip W'), (14137, 'strip E'), (14154, 'plate E')], 'the plate south of the wing'),
    ('eg_plate_w', 'cell', 'col', 14099, 3840, 3920, [(3853, 'plate top'), (3905, 'plate bottom')], 'the plate, west wing'),
    ('eg_plate_c', 'cell', 'col', 14122, 3840, 3925, [(3853, 'plate top'), (3905, 'plate bottom')], 'the plate over the strip'),
    ('eg_plate_e', 'cell', 'col', 14146, 3840, 3920, [(3853, 'plate top'), (3905, 'plate bottom')], 'the plate, east part'),
    ('eg_wing_col', 'cell', 'col', 14175, 3840, 3890, [(3853, 'wing top'), (3871, 'wing bottom')], 'the wing'),
    # ---- east of the cells: the three wide transistors
    ('t3_w', 'east', 'col', 14090, 3440, 3530, [(3453, 'box top'), (3473, 'row top'), (3493, 'row bottom'), (3517, 'box bottom')], 'T3, west part'),
    ('t3_e', 'east', 'col', 14240, 3440, 3530, [(3453, 'box top'), (3473, 'row top'), (3493, 'row bottom'), (3517, 'box bottom')], 'T3, east part'),
    ('t3_end', 'east', 'row', 3483, 14035, 14090, [(14055, 'row free W end'), (14066, 'box W')], "T3's gate row, west end"),
    ('t2_w', 'east', 'col', 14350, 3440, 3530, [(3453, 'box top'), (3473, 'row top'), (3493, 'row bottom'), (3517, 'box bottom')], 'T2, west part'),
    ('t2_e', 'east', 'col', 14440, 3440, 3530, [(3453, 'box top'), (3473, 'row top'), (3493, 'row bottom'), (3517, 'box bottom')], 'T2, middle'),
    ('t2_end', 'east', 'row', 3483, 14295, 14345, [(14313, 'row free W end'), (14327, 'box W')], "T2's gate row, west end"),
    ('t_w', 'east', 'col', 14660, 3440, 3530, [(3453, 'box top'), (3472, 'row top'), (3492, 'row bottom'), (3516, 'box bottom')], 'T, west part'),
    ('t_e', 'east', 'col', 14800, 3440, 3530, [(3453, 'box top'), (3472, 'row top'), (3492, 'row bottom'), (3516, 'box bottom')], 'T, east part'),
    ('t_end', 'east', 'row', 3482, 14805, 14860, [(14824, 'box E'), (14838, 'row free E end')], "T's gate row, east end"),
    # ---- the two inverters of the VSYNC switch (west unit; the east unit 129-130 px east)
    ('iw_rail_row', 'east', 'row', 3757, 14250, 14380, [(14267, 'box W'), (14295, 'gate W'), (14314, 'gate E'), (14362, 'box E')], 'west unit: the box under the rail'),
    ('iw_gate_col', 'east', 'col', 14304, 3720, 3810, [(3736, 'box top'), (3778, 'box bottom'), (3797, 'foot end')], "west unit: the gate column"),
    ('iw_neck_row', 'east', 'row', 3726, 14252, 14298, [(14268, 'neck W'), (14282, 'neck E')], 'west unit: the neck north of the rail'),
    ('iw_strip_row', 'east', 'row', 3808, 14252, 14300, [(14268, 'strip W'), (14284, 'strip E')], 'west unit: the drain strip south of the rail'),
    ('iw_plate_row', 'east', 'row', 3893, 14230, 14325, [(14244, 'plate W'), (14262, 'strip W'), (14286, 'strip E'), (14305, 'plate E')], 'west unit: the load plate'),
    ('iw_plate_w', 'east', 'col', 14252, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'west unit: the plate, west wing'),
    ('iw_plate_c', 'east', 'col', 14274, 3840, 3925, [(3854, 'plate top'), (3905, 'plate bottom')], 'west unit: the plate over the strip'),
    ('iw_plate_e', 'east', 'col', 14297, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'west unit: the plate, east wing'),
    ('ie_rail_row', 'east', 'row', 3757, 14380, 14510, [(14397, 'box W'), (14424, 'gate W'), (14443, 'gate E')], 'east unit: the box under the rail'),
    ('ie_gate_col', 'east', 'col', 14433, 3720, 3810, [(3736, 'box top'), (3778, 'box bottom'), (3797, 'foot end')], "east unit: the gate column"),
    ('ie_neck_row', 'east', 'row', 3726, 14382, 14428, [(14397, 'neck W'), (14411, 'neck E')], 'east unit: the neck north of the rail'),
    ('ie_strip_row', 'east', 'row', 3808, 14382, 14430, [(14398, 'strip W'), (14412, 'strip E')], 'east unit: the drain strip south of the rail'),
    ('ie_plate_row', 'east', 'row', 3893, 14360, 14455, [(14373, 'plate W'), (14392, 'strip W'), (14416, 'strip E'), (14435, 'plate E')], 'east unit: the load plate'),
    ('ie_plate_w', 'east', 'col', 14382, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'east unit: the plate, west wing'),
    ('ie_plate_c', 'east', 'col', 14404, 3840, 3925, [(3854, 'plate top'), (3905, 'plate bottom')], 'east unit: the plate over the strip'),
    ('ie_plate_e', 'east', 'col', 14426, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'east unit: the plate, east wing'),
    # ---- the NOR of T's gate
    ('nor_top_row', 'east', 'row', 3692, 14478, 14778, [(14491, 'box W'), (14556, 'A W'), (14577, 'A E'), (14643, 'B W'), (14663, 'B E'), (14763, 'box E')], 'the box north of the rail'),
    ('nor_top_w', 'east', 'col', 14524, 3660, 3740, [(3678, 'box top')], 'the box top, west of A'),
    ('nor_top_e', 'east', 'col', 14700, 3660, 3740, [(3678, 'box top')], 'the box top, east of B'),
    ('nor_bar_a', 'east', 'col', 14544, 3795, 3875, [(3806, 'bar top'), (3827, 'bar bottom')], "A's bar"),
    ('nor_bar_b', 'east', 'col', 14690, 3795, 3875, [(3806, 'bar top'), (3827, 'bar bottom'), (3861, 'box bottom')], "B's bar and the box's south edge"),
    ('nor_leg_a', 'east', 'col', 14523, 3795, 3920, [(3806, 'bar top'), (3896, 'box bottom'), (3906, 'leg end')], "A's leg"),
    ('nor_leg_b', 'east', 'col', 14731, 3795, 3885, [(3806, 'bar top'), (3861, 'box bottom'), (3870, 'leg end')], "B's leg"),
    ('nor_s_row', 'east', 'row', 3850, 14478, 14778, [(14491, 'box W'), (14513, 'A leg W'), (14533, 'A leg E'), (14721, 'B leg W'), (14741, 'B leg E'), (14763, 'box E')], 'south of the thin metal: the legs'),
    ('nor_w_row', 'east', 'row', 3880, 14478, 14600, [(14491, 'box W'), (14513, 'A leg W'), (14533, 'A leg E'), (14552, 'tie box W'), (14576, 'tie box E')], 'the west part: leg, tie box'),
    ('nor_w_col', 'east', 'col', 14502, 3840, 3915, [(3896, 'west part bottom')], 'the west strip outside the leg'),
    ('nor_plate_row', 'east', 'row', 3899, 14570, 14695, [(14584, 'plate W'), (14598, 'strip W'), (14668, 'strip E'), (14681, 'plate E')], 'the load plate'),
    ('nor_plate_w', 'east', 'col', 14591, 3855, 3920, [(3868, 'plate top'), (3905, 'plate bottom')], 'the plate, west wing'),
    ('nor_plate_c', 'east', 'col', 14633, 3850, 3925, [(3868, 'plate top'), (3905, 'plate bottom')], 'the plate over the strip'),
    ('nor_plate_e', 'east', 'col', 14675, 3855, 3920, [(3868, 'plate top'), (3905, 'plate bottom')], 'the plate, east wing'),
    # ---- the row's last inverter (on tl4_w5068)
    ('il_rail_row', 'east', 'row', 3757, 14815, 14940, [(14833, 'box W'), (14860, 'gate W'), (14880, 'gate E'), (14927, 'box E')], 'the box under the rail'),
    ('il_gate_col', 'east', 'col', 14870, 3660, 3810, [(3678, 'row top'), (3733, 'box top'), (3779, 'box bottom'), (3796, 'foot end')], 'the gate column'),
    ('il_strip_n', 'east', 'row', 3722, 14815, 14865, [(14832, 'strip W'), (14848, 'strip E')], 'the strip north of the rail'),
    ('il_strip_s', 'east', 'row', 3808, 14815, 14865, [(14833, 'strip W'), (14849, 'strip E')], 'the drain strip south of the rail'),
    ('il_plate_row', 'east', 'row', 3893, 14792, 14885, [(14806, 'plate W'), (14823, 'strip W'), (14851, 'strip E'), (14869, 'plate E')], 'the load plate'),
    ('il_plate_w', 'east', 'col', 14814, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'the plate, west wing'),
    ('il_plate_c', 'east', 'col', 14837, 3840, 3925, [(3854, 'plate top'), (3905, 'plate bottom')], 'the plate over the strip'),
    ('il_plate_e', 'east', 'col', 14860, 3840, 3920, [(3854, 'plate top'), (3905, 'plate bottom')], 'the plate, east wing'),
]

# the diffusion strips in the two gaps beside the upper rail, read down their length: name, group, x, y0, y1
STRIPS = [('diff A neck, south gap', 'cell', 13762, 3786, 3830), ("west gate's node strip, south gap", 'cell', 13866, 3786, 3830),
          ("node gate's strip, south gap", 'cell', 14005, 3786, 3830), ("east gate's drain, south of the row", 'cell', 14126, 3798, 3856),
          ("VSS arm's neck, north gap", 'cell', 13944, 3708, 3746), ('diff B, north gap', 'cell', 13806, 3700, 3746),
          ("node gate's node, north gap", 'cell', 14012, 3700, 3746), ('series node, north gap', 'cell', 14066, 3700, 3746),
          ("west inverter's drain strip, south gap", 'east', 14276, 3786, 3830), ("east inverter's drain strip, south gap", 'east', 14405, 3786, 3830),
          ("last inverter's drain strip, south gap", 'east', 14841, 3786, 3830), ("west inverter's neck, north gap", 'east', 14275, 3700, 3746),
          ("east inverter's neck, north gap", 'east', 14404, 3700, 3746), ("last inverter's strip, north gap", 'east', 14840, 3700, 3746)]


def copies(group):
    return CELLS if group == 'cell' else [('', 0)]


def main():
    a = sys.argv[1:]
    layers, win, group, pick = LAYERS, 9, None, None
    if '--layers' in a:
        i = a.index('--layers'); layers = a[i + 1].split(','); del a[i:i + 2]
    if '--win' in a:
        i = a.index('--win'); win = int(a[i + 1]); del a[i:i + 2]
    if '--group' in a:
        i = a.index('--group'); group = a[i + 1]; del a[i:i + 2]
    if '--copies' in a:
        i = a.index('--copies'); pick = [int(v) for v in a[i + 1].split(',')]; del a[i:i + 2]
    if '--strips' in a:
        for name, grp, x, y0, y1 in STRIPS:
            for tag, dx in copies(grp):
                for l in layers:
                    print('%-40s %-2s %-7s col %d: %s' % (name, tag, l, x + dx, L.raw_line(l, 'col', x + dx, y0, y1)))
        return
    if '--list' in a:
        for name, grp, mode, c, p0, p1, edges, what in CUTS:
            print('%-14s %-4s %s %d %d %d  %s: %s' % (name, grp, mode, c, p0, p1, what, ', '.join('%d %s' % e for e in edges)))
        return
    if '--raw' in a:
        name = a[a.index('--raw') + 1]
        for cn, grp, mode, c, p0, p1, edges, what in CUTS:
            if cn != name:
                continue
            print('%s: %s %d %d-%d, %s; drawn edges %s' % (cn, mode, c, p0, p1, what, ', '.join('%d %s' % e for e in edges)))
            cps = copies(grp)
            for k, (tag, dx) in enumerate(cps):
                if pick is not None and k not in pick:
                    continue
                for l in layers:
                    if mode == 'row':
                        s = L.raw_line(l, mode, c, p0 + dx, p1 + dx)
                    else:
                        s = L.raw_line(l, mode, c + dx, p0, p1)
                    print('%-3s %-7s %s' % (tag, l, s))
        return
    want = None
    if '--cut' in a:
        want = [v for v in a[a.index('--cut') + 1:] if not v.startswith('--')]
    for name, grp, mode, c, p0, p1, edges, what in CUTS:
        if (want and name not in want) or (group and grp != group):
            continue
        print('== %s: %s %d %d-%d, %s' % (name, mode, c, p0, p1, what))
        cps = copies(grp)
        offs = {}
        for l in layers:
            for k, (tag, dx) in enumerate(cps):
                if mode == 'row':
                    mins, _, _ = L.find(l, mode, c, p0 + dx, p1 + dx)
                    base = p0 + dx
                else:
                    mins, _, _ = L.find(l, mode, c + dx, p0, p1)
                    base = p0
                for e, w in edges:
                    ee = e + dx if mode == 'row' else e
                    best = None
                    for m in mins:
                        d = base + m - ee
                        if abs(d) <= win and (best is None or abs(d) < abs(best)):
                            best = d
                    offs[(e, l, k)] = best
        for e, w in edges:
            print('   %d %-18s' % (e, w) + '   '.join('%s %s' % (l, ' '.join('%3s' % ('.' if offs[(e, l, k)] is None else '%+d' % offs[(e, l, k)])
                                                                           for k in range(len(cps)))) for l in layers))


if __name__ == '__main__':
    main()
