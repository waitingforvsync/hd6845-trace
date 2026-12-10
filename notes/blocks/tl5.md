# tl5: top-left random logic, the fifth strip (x 4967-5683, y 2500-6350)

Package `tl5` (part 5 of 6 of the top-left logic). Trace: `trace/tl5.txt`. Views:
`cache/scratch/tl5/`. The strip holds a **gate column** east of `tl4`'s rail RB (the mirror
image of the first cluster's west column: `tl1`'s units, here on the rails RC and RB) and a
**bus field** of eleven vertical metal tracks east of it.

## Status

2026-12-06 10:34 -0600, after **run 7** (Matt Godbolt, on Claude Fable 5.2). **The strip is traced: 42 transistors, every load tie read at
its own place, no uncertain item of its own, all thirteen equations firm, every port joined to another package's
geometry** (`tools/openports.py --prefix tl5`: 40 joined, the one "far" is `rst_a`'s row, which `tl4` draws on).
The gate column (a strong inverter, a NOR, three latches of `tl1`'s build, two inverters) is at y 3040-5042 on the
rail RC; north of it eight poly rows to the pads of eleven metal tracks, south of it wiring only (the foot, eight
rows, the poly bus south). The re-read items that name the strip are worked off: R32(c), R41 (runs 3-6), and in run 7
R39, R42, R43, R46 and R61 (one geometry correction, the top inverter's box 7 px wider; no connection changed).
The sections "Run 3" to "Run 7" are the record of the re-reads; "Summary of the logic" below is the first rounds'
description with its marks brought up to date.

## Not done

Nothing inside the strip. What is left belongs to other packages:

- **RC's supply is `vss` by structure only**: RC hangs on the wide metal band y 2180-2500 (package `tlb`), which no
  block has drawn to a pad; RB likewise (`tl4`'s).
- The cells `tl1_ua`, `tl1_ub` (`trace/tl1.txt`) and `tl5_inv` (here) keep their `?` tie items for the other
  packages' copies (`tl3`, `tl4`, `lc1`, `lc2`, `bc2`, `bc3`): each copy's tie is read where it is (AMB-026). This
  strip's own are drawn firm outside the cells.
- Not looked at one by one: W's dark stretches under 12 px (run 6: the whole-length test covers them).

## Summary of the logic (first rounds, 2026-11-18; marks current)

2026-11-18 02:48 +0000. **Partial: the gate column is traced from y 3040 to its foot** (42 transistors): an
inverter at the top (hand-traced), a NOR, three latches and two inverters (mirrored copies of
`tl1`'s NOR, cells `tl1_ua`/`tl1_ub` and inverter); **the eight north rows** that bring their
signals in from `tl4`'s strip, **the thin metal W** over the column, **every track T0-T10 to both
its ends**, **the foot** (y 5045-5440: no device), **the eight rows under it** (y 5447-5770) and
**the poly bus going south** (y 5880-6350): wiring, no transistor south of y 5045. RC is drawn
from the wide metal band at y 2505 to where it leaves west at y 5892-5942 (`vss` by structure
only: the band is not drawn by any block). **Latch b's enable is `tl4`'s `tl4_w4068`** (drawn
join, all metal; `tl4_w4068` is now an alias of it) and **the clear of latches a and b is
`tl4`'s `rst_a`** (drawn join: the row y 2940 to the north pad of the track x 4537;
`rst_a` is an alias of it). Full extraction: 0 errors, 0 warnings. Not
traced: the other six north rows' ways west of x 4967 (seen, in a table; not drawn), the row
y 2552 (Not done).

In the equations below `tl4_w4068` is the net the extraction prints as `tl4_w4068`, and
`rst_a` the one it prints as `rst_a`.

```
rc_l3 = NOT tl4_w3113                                            firm (run 5: the load's tie and width read at their own place)
tl5_w3245 = NOR( tl5_w4160, tl5_w3550 )                              firm
tl5_w3364 = NOT rc_eq_r7                                            firm
tl5_w3550 = NOT( rc_eq_r7 AND clk_lc  OR  tl5_w3680 )            firm (run 4: the load ties read at their own places)
tl5_w3680 = NOT( rst_a  OR  clk_lc AND tl5_w3364  OR  tl5_w3550 )   firm likewise
tl5_w3841 = NOT tl5_w3680                                            firm
tl5_w4027 = NOT( tl5_w3680 AND tl4_w4068  OR  tl5_w4160 )            firm (run 4)
tl5_w4160 = NOT( rst_a  OR  tl4_w4068 AND tl5_w3841  OR  tl5_w4027 )   firm (run 4)
tl5_w4318 = NOT tcw_m6320                                            firm
tl5_w4503 = NOT( tcw_m6320 AND tl3_e4243  OR  tcw_c )            firm (run 4)
tcw_c = NOT( rst_c  OR  tl3_e4243 AND tl5_w4318  OR  tl5_w4503 )   firm (run 4)
ras_o0_alt2 = NOT tl5_w4503                                            firm (run 3: the load's tie read at its own place)
tl5_w4937 = NOT tl4_w4068                                            firm likewise
```

- **The top inverter** (y 3040-3150), a wide rail gate (122/19) with a strong load: its input
  `tl4_w3113` comes in on the north row y 2855 and T8, its output `rc_l3` goes onto T3, which
  runs from the north row y 2722 south to y 6114.
- **Latch a** (y 3343-3803): open while `clk_lc` is high, takes `rc_eq_r7`, cleared
  (output low) by `rst_a`. Output `tl5_w3680`, inverse output `tl5_w3550`.
- **Latch b** (y 3820-4280): open while `tl4_w4068` is high, **takes latch a's output**
  (`tl5_w3680`: the track T8 joins a's output pad to b's data pad), cleared by the same
  `rst_a` (one metal, T0, with both clear pads). Output `tl5_w4160`.
- **Latch c** (y 4297-4757): open while `tl3_e4243` is high, takes `tcw_m6320`, cleared by
  `rst_c`. Output `tcw_c` and inverse output `tl5_w4503` both leave the strip east.

- **The NOR** (y 3142-3352) takes latch b's output (`tl5_w4160`, by the track T9) and latch a's
  inverse output (`tl5_w3550`, by T8): `tl5_w3245` is high only while b's output is low and a's
  output is high. It leaves north on T5.

- **Two inverters** below latch c: `ras_o0_alt2` = NOT `tl5_w4503` (input and output both on rows
  that leave the strip east) and `tl5_w4937` = NOT `tl4_w4068`, the inverse of latch b's enable
  (T7 ends on its gate pad), out south on a piece of T4.

- **Where the signals enter and leave** (wiring, no `?` item on any of it): eight poly rows cross
  the strip's west edge at y 2685-2985, each to the north pad of one track: latch a's enable
  `clk_lc` (y 2985, T6), the clear of a and b `rst_a` (y 2940, T0, which also runs on
  south to y 6113), the NOR's output `tl5_w3245` (y 2900, T5's north piece), latch b's enable
  `tl4_w4068` (y 2767, T7), latch c's enable `tl3_e4243` (y 2810, T4's north piece), and
  **inverter 2's output `tl5_w4937` = NOT `tl4_w4068`**, which runs from T4's south piece by a row
  along y 5237 onto the thin metal W, up the whole column and out west on the row y 2685.

So a and b are two latches in series with one clear, the build of the two latches in front of
`rcs_e4` in the first cluster (`notes/blocks/tl1.md`), and the NOR picks out the state "a set,
b not (yet) set". What any of the signals is, is not known: every track is followed to both its
ends inside the strip, and each leaves the strip as a row or a bus
line (Ports), not yet joined to anything named, except latch b's enable, which is `tl4_w4068`. Known by name: `res_b` and `lpstb_b` (T1, T2,
`trunks`') go south in the poly bus beside the clear of latches a and b (`rst_a`), the strong
inverter's output (`rc_l3`) and latch a's data (`rc_eq_r7`).

## Inventory

Survey: `survey.png` (0.33x, all blocks' geometry), `sv0.png`-`sv2.png` (0.9x, chip-2 metal and
clean shot), the bus field in the clean shot at 2.35x: `r0_a.png` (y 2500-2925), `r1_a.png`
(y 2920-3345), `ra_a.png` (y 3335-3815), `rb_a.png` (y 3812-4292), `rc_a.png` (y 4289-4769).

Rails: RB x 4906-4951 (VCC; `tl4`'s east rail, shared: the loads of both columns end on boxes
under it), RC x 5081-5127 (the pull-downs' boxes: VSS, named from structure). Thin metals over
the column: x 4984-4996 (pieces, plate to third pull-down, as in the master), x 5028-5046
("thin W", runs the length of the column: traced), x 5171-5185 (pieces, inverter output to
series gate, in the cells). Tracks of the bus field, by x: T0 5233, T1 5277 (`res_b`, drawn by
`trunks`), T2 5320 (`lpstb_b`, `trunks`), T3 5364, T4 5407, T5 5451, T6 5494, T7 5538, T8 5581,
T9 5625, T10 5667 (`segs.py 5195 5690 3420,3580,3760`: both metal shots). Each track is in
pieces; a piece ends on a pad or plainly.

| Where | What | State |
|---|---|---|
| x 4967-5600, y 2540-3000 | poly rows from the west to the pads of the tracks' north ends: `r9m`'s three (y 2596, 2641, 2685 east of their steps) and **eight more, y 2685 (west of the step) to y 2985** | traced (the row y 2552 at the top, under `r9m`'s L, is not looked at) |
| x 4960-5215, y 3040-3156 | **the top inverter** (findcell: `tl1`'s inverter at 2371,-1171 mirrored, score 0.54: not a copy; hand-traced) | traced |
| x 4901-5203, y 3142-3352 | **the NOR** (findcell: `tl1`'s NOR at 2359,-390 mirrored, 0.74) | traced |
| x 4901-5203, y 3343-3803 | **latch a** (findcell: `tl1_ua` 2361,-997 mx 0.70; `tl1_ub` 2361,-998 mx 0.78) | traced |
| x 4901-5203, y 3820-4280 | **latch b** (`tl1_ua` 2361,-520 0.71; `tl1_ub` 2361,-521 0.74) | traced |
| x 4901-5203, y 4297-4757 | **latch c** (`tl1_ua` 2361,-43 0.75; `tl1_ub` 2361,-43 0.75) | traced |
| x 4951-5213, y 4786-4912 and y 4916-5042 | **two inverters** (findcell: `tl1`'s inverter at 2373,565 mx 0.78 and 2373,695 mx 0.77) | traced |
| x 4967-5210, y 5045-5440 | **the column's foot**: RC and the tracks over bare field; W's south pad (5038,5237) with its row east to the pad (5407,5237) | traced: no device |
| x 5200-5683, y 2540-5800 | the bus field: rows of the column to pads on the tracks, rows that pass east out of the strip, the pads (5623,4437), (5666,4480), (5580,4521) of three rows from the east (north ends of T9's, T10's and T8's south pieces) | traced, except T10's north part (y 3654-4402) |
| x 4967-5683, y 5400-5780 | **the rows under the foot**: eight poly rows from the west edge (`bw`'s `rc_stepreq_n` row y 5585 the fourth), one more between two pads (y 5411); six pads at x 5493/5538, three nested corners of T8-T10 | traced: wiring |
| x 4967-5683, y 5780-6350 | **the poly bus going south** (ten vertical polys x 5063-5497), RC's turn west (y 5892-5942), the metal x 5189 and its turn west (y 5982), the south pads of T0 (5148,6108) and T3 (5363,6108), the metal x 5627 to the pad (5667,6150); `amrw`'s four counter lines and their pads, `trunks`' pads of T1/T2, `tla`'s `rcs_e4` line (theirs) | traced: wiring |

## Logic

### The three latches (traced 2026-11-18 01:48 +0000: cells `tl1_ua`, `tl1_ub`, mirrored)

**That they are copies.** `tools/findcell.py` (clean shot, masters 2540-2842 x 4340-4590 and
x 4590-4800, region 4940,2900:5260,5250, orientations 0, m0, 180, m180) gives the six hits in the
inventory, all mirrored about a vertical line. The cells laid over the clean shot at 3.6x
(`a_ua.png`, `a_ub.png`, `b_ua.png`, `b_ub.png`, `c_ua.png`, `c_ub.png`: each copy singly) and
over the chip-2 metal shot at 2.7x (`a_m.png`) sit on the features: VSS boxes and contacts on
RC, gate bands, node boxes east of RC with their buried contacts, the inverter's vertical gate
at the rail's west edge, the strips and plates, the tie boxes, the VCC boxes under RB.
`tools/cellcheck.py tl1_ua` and `tl1_ub` (clean shot; each copy brought back to the master's
orientation): 8-11 % of the blocks match badly, all of them under RB (where the boxes are
shared with `tl4`'s column and so differ from the master's), at the cell's edges or on dirt
(`cellcheck_tl1_ub_a.png`). `tools/rdp3_cmp.py 4900,3340:5210,3810 --offsets "0,0 0,477 0,954"`
(clean shot and chip-2 metal, 30 px blocks): the three copies agree with their median
everywhere except in the columns x 4900-4960 (RB). `tools/railprof.py 5088 5122 3380 3840`
(latch a under RC): VSS box, gate y 3455-3478, gate y 3498-3511, node y 3524-3568, gate
y 3569-3593, box, gate y 3707-3720, gate y 3751-3768, VSS box: the master's sequence.
The copies' offsets are not exact for every item: the thin metal the cell's pads belong to is
at x 4990 (the mirror gives 5001) and the VSS contacts' rings are about 10 px west of the
cell's rectangles; every drawn overlap holds.

**What each copy has of its own** (read here; "Seen" = how):

| Item | Latch a | Latch b | Latch c | Seen |
|---|---|---|---|---|
| data row (gate 1 of the three-input gate, the inverter's gate) | y 3452-3471 to pad (5452,3461), north end of a piece of T5 | y 3928-3947 from pad (5580,3938), south end of the piece of T8 from a's output pad | y 4404-4423, a 15 px step up at x 5565-5580 in the open, y 4385-4405 to pad (5665,4395), south end of a piece of T10 | `ra_a.png`, `rb_a.png`, `rc_a.png` 2.35x; pads `pa1.png`, `pb1.png`, `pc1.png` 4x, two shots |
| enable (gate 2 of the three-input gate and the series gate of the lower unit) | T6: pads (5494,3505) and (5494,3722); T6 ends on the lower pad; that row runs on east out of the strip | T7: pads (5538,3982) and (5538,4200); the metal runs on both ways | T4: pads (5407,4458) and (5407,4677); T4 ends on the lower pad | `pa1.png`, `pa2.png`, `pb1.png`, `pb2.png`, `pc1.png`, `pc2.png`; `follow.py 5492 3600 N/S`: (5492,2984)-(5491,3728) |
| three-input gate's node (box poly east of RC) | row y 3541-3560 to pad (5580,3550), south end of a piece of T8 | a stub with a closed round end at x 5212 | row y 4494-4513 to x 5552, south along x 5530-5552 under T7 (no contact), east along y 4580-4600 out of the strip | `pa1.png`, `pb2.png` (the stub), `pc1.png`, `pc2.png` (the corners; 12 px of field between the corner and the pad (5492,4590)) |
| clear (single pull-down east of RC in the lower unit) | pad (5233,3636) on T0 | pad (5233,4113) on T0, the same metal | pad (5492,4590) on T6's lower piece, which starts on a pad (5492,3872) with a row east out of the strip | `pa2.png`, `pb1.png`, `pc2.png`, `pc3.png` |
| output (lower node's box poly) | row y 3670-3690 to pad (5580,3680), north end of the piece of T8 to b's data | row y 4147-4167 to pad (5622,4160), south end of a piece of T9 | row y 4623-4643 east out of the strip, no pad | `pa2.png`, `pb1.png`, `pc3.png` |
| thin metal x 4990 (plate to third pull-down) | contacts (4990,3499), (4991,3705) | (4990,3976), (4991,4182) | (4990,4453), (4991,4659) | `pa4.png` 4x (a); b, c by the block comparison and `b_*.png`, `c_*.png`; `follow.py 4989 3600 N/S`: ends y 3500, y 3706 |
| thin metal x 5171-5185 (inverter output to the lower unit's second series gate; in the cell) | pads (5174,3366), (5183,3769) | 477 lower | 954 lower | `pa3.png` 4x (a) |
| VSS box below the stack | (5092-5145, 3780-3832), contact (5112,3802) | (5095-5150, 4257-4307), contact (5116,4282) | (5095-5150, 4735-4785), contact (5120,4758) | `pa3.png`, `pb2.png`, `pc2.png` 4x |
| VCC boxes under RB | inverter's: ring y 3416-3464; the lower two units': one long ring y 3520-3636 | one with `tl4`'s boxes (its contacts) | one with `tl4`'s boxes | `textmap.py 4900 3396 4960 3660 4`; `pa4.png` |

The rows pass under the tracks they cross at constant width without pads (the dark dots on
them in the clean shot lie in the gaps between the tracks: the gaps' marks, tracing guide
trap 2). The ends: every pad above has a ring with a bright centre in the chip-2 metal shot
and a green hole on a salmon pad in the clean shot; where a metal "ends" on a pad the ground
beyond is bare in the metal shot and khaki (never under metal) in the clean shot. The rows
that leave east were looked at at x 5610-5690 (`pc3.png`): constant width, no pad.

**Rails.** RC is drawn from y 3140 to its turn west at y 5892-5942 (looked at on `n_m.png`, `a_m.png` and the
overlays, and south of y 5045 as in the section on the foot; it runs on north unbroken into a
large undrawn metal at y 2200-2500) and is named `vss` **from structure** (it
carries the pull-downs' boxes); RB is `tl4`'s (drawn here only y 3232-3772, where `tl4` has not
drawn it).

### The NOR at y 3142-3352 (traced 2026-11-18 01:53 +0000: `tl1`'s NOR, mirrored)

`tl1`'s NOR (2540-2842 x 3558-3742; plain items there) mirrored and moved (x' = 7741 - x,
y' = y - 390; findcell 0.74) and laid over the clean shot and the chip-2 stripped shot at 4x
(`nor_a.png`, `nor_c2.png`): column, gate bands, node box, strip, plate, tab and tie box sit on
the features. Read here:

| Item | Reading | Seen |
|---|---|---|
| column x 5150-5192, y 3168-3330, in the open east of RC | diffusion, with two gate bands and the node box between | `px.py col 5160 3156 3344 4 acid,acid1b`: chip-2 stripped shot field to y 3160, tan (160/144/100) y 3176-3184, orange poly (174/134/70) y 3196-3204, tan y 3220-3228, the box y 3232-3264, orange y 3284-3296, tan y 3308-3316, field from y 3332 |
| arms onto the rail's VSS boxes (y 3168-3188, y 3310-3330) | diffusion from the column west to each box | `px.py row 3174` and `row 3320`, x 5124-5164: red over green by 13-50 without a break from x 5136 to x 5163 in the chip-2 stripped shot, where `row 3158` and `row 3336` have field (red minus green about 0) east of the box's edge |
| VSS boxes | above (5097-5140, 3148-3195), contact (5112,3168); below (5089-5143, 3307-3352), contact (5119,3332) | `pn2.png` 4x: ring in the metal shot, specks on tan in the clean shot; `nor_c2.png`: pits |
| gate 1, `tl5_w4160` | row y 3192-3212 from the pad (5580,3200), whose metal is an arm east to the north end of T9; T9 runs south without a pad to latch b's output pad (5622,4160) | `pn1.png` 4x; `textmap.py 5556 3176 5644 3240 3`: the ring between the pad's bright centre and the arm is 6 px in chip 2 (9 px in chip 1), the west ring 9 px; the clean shot is pink (under metal) without an open strip from the pad's east edge to T9; `ra_a.png`, `rb_a.png`: no pad on T9 between |
| gate 2, `tl5_w3550` | row y 3278-3298 from the pad (5580,3290), the north end of the piece of T8 that ends on latch a's pad (5580,3550); the row crosses T5's position, where there is no metal, in the open | `pn1.png` (the pad, bare ground north of it; the crossing at (5452,3290): one orange band in the metal shot) |
| output, `tl5_w3245` | buried contact (concentric box 5164-5194, 3230-3262), poly east along y 3235-3255 to the pad (5452,3245), the south end of a piece of T5 (bare ground south) | `pn1.png`, `pn2.png` |
| load | strip y 3241-3255 west under RC to a box under the thin metal x 5028-5046, strip under the plate (x 4967-5020, y 3218-3312) to the VCC box (4910-4963, 3232-3332; two rings (4932,3254), (4932,3305)); W/L about 23/53 | `nor_c2.png`: the plate is one orange area with the strip's edges as lines across it at y 3238 and y 3265; `pn2.png` |
| tie | the plate's tab (y 3288-3310) west onto a ringed box (5034-5058, 3285-3310) at the foot of a tail of the node | `nor_a.png`, `nor_c2.png` 4x: a box with a heavy outline in both stripped shots, as in the master, where it is drawn without `?`; drawn so here. The thin metal x 5028-5046 passes over it. **Read at its own place in run 5 and found as drawn** ("Run 5" at the end of this file, piece `nt`): the tab is y 3292-3307, the tail x 5037-5053 |

Widths: both gate rows end west at RC's east edge (x 5143; field under RC between the boxes and
the strip: pink on `nor_a.png`) and cross the whole column (W 42); east of the column they are
over field to their pads.

### The two inverters at y 4786-4912 and y 4916-5042 (traced 2026-11-18 01:56 +0000: `tl1`'s inverter, mirrored)

`tl1`'s inverter (2535-2835 x 4215-4345, a "rail gate": the pull-down lies under the rail between
the node and the VSS box) mirrored and moved (x' = 7743 - x, y' = y + 565 and y + 695), as a
cell `tl5_inv` placed twice, laid over the clean shot and the chip-2 stripped shot at 4x
(`inv_a.png`, `inv_c2.png`): node box east of RC with its buried contact, the strip west under
RC, gate band, VSS box, plate, tail and tie box sit on the features in both units.

| Item | Inverter 1 | Inverter 2 | Seen |
|---|---|---|---|
| gate | row y 4840-4858 from the east: under every track without a pad, out of the strip (`tl5_w4503`) | row y 4970-4988 from the pad (5538,4980), the south end of T7 (`tl4_w4068`, latch b's enable); the row runs on east through the pad, out of the strip | `rd_a.png` 2.35x; `pi1.png` 4x (the pads; the rows at x 5610-5690; bare ground south of the T7 pad) |
| the gate under RC | `px.py row 4849 5046 5216 6 acid1b,acid`: west end at x 5075, poly over a channel (229/166/120) x 5082-5136, open poly east of RC | `row 4979`: the same | `px.py col 5112 4800 4916 4`: node (tan) y 4820-4836, gate y 4844-4856, VSS box from y 4868 |
| east of RC the gate row lies on field | no diffusion edge across the band east of x 5145 in the chip-2 stripped shot; the node box above ends at y 4833 | the same | `inv_c2.png` |
| output | buried contact on the node box (5161-5205, 4794-4830), poly y 4798-4818 east out of the strip (`ras_o0_alt2`) | poly y 4928-4948 east to the pad (5407,4937), the north end of a piece of T4 (`tl5_w4937`) | `rd_a.png`, `pi1.png` |
| both rows of inverter 1 cross T4's position in the open (T4 has no metal y 4690-4925) | two unbroken orange bands in the metal shot | | `pi2.png` |
| VSS box | (5091-5145, 4860-4910), contact (5114,4884) | 130 lower, contact (5116,5013) | `pi2.png`: rings |
| VCC box | `tl4`'s (4908-4960, 4805-4878), its contact | of its own (4912-4962, 4935-4995), one ring (4918-4945, 4940-4985) | `pi2.png`, `inv_c2.png` |
| load tie | the master's `?` items: a ringed box (5000-5040, 4855-4885) at the tab's end. **Read at its own place in run 3 and drawn firm outside the cell**: box (4996-5027, 4857-4882), a tongue of the node's tail into it from the east | the same 130 px south: box (4996-5027, 4987-5012) | "Run 3" at the end of this file |

### The inverter at the top of the column, y 3040-3156 (traced 2026-11-18 02:08 +0000, by hand)

Read on `u1_a.png` (clean), `u1_c2.png` (chip-2 stripped), `u1_m.png` (chip-2 metal), all 4.8x of
4955-5217 x 3028-3163; overlay `u1_ov.png`; pads `pu1.png` (4x, two shots).

| Item | Reading | Seen (profiles: `tools/px.py`, clean shot / chip-2 stripped shot) |
|---|---|---|
| gate row y 3103-3122 | from the pad (5580,3113), the south end of T8's north piece (`tl4_w3113`), west across RC to an end at x 5048 | `row 3113 5034 5150 4`: field under W (185/128/130) to x 5046, poly from x 5050, bright over a channel (235/166/118) x 5074-5130 under RC; `pu1.png`: the pad, bare ground south of it; the row under T0 and T5 without a pad |
| under RC | node y 3086-3102, gate y 3108-3122, then diffusion without a break y 3128-3188 (the VSS region and the NOR's VSS box, contact (5112,3168)) | `col 5105 3040 3200 5`: olive (field under a rail) to y 3075, tan 197/166/139 y 3090-3100, salmon 240/174/122 y 3110-3120, tan 192-201/154-183/135 y 3130-3185 |
| west edge of the channel, about x 5068 | the VSS side is tan from x 5072 with a dark edge at x 5060-5068; the gate is bright from x 5074 | `row 3136 5040 5150 5`, `row 3113` |
| **the channel runs on east of RC to x 5190** | east of RC at x 5150 the gate lies between two diffusions: neck of the node y 3086-3094 (red minus green 14-24 in the chip-2 stripped shot), gate y 3106-3122 (orange), wing y 3134-3142 (16-23), field above y 3074 and below y 3154 | `col 5150 3050 3160 4`, `col 5170 3050 3166 4`; the diffusion's east edge is a dark line across the gate band at x 5188-5196 in the chip-2 stripped shot and the chip-2 metal shot (`row 3113 5140 5216 4 acid,metal`), orange poly on both sides of it |
| the wing | diffusion x 5140-5186, y 3130-3147, field east (x 5205) and south (y 3154-3162) of it; one with the VSS region under RC as far as can be told: the dark line at x 5134-5138 between them is on the gate poly as well (the rail's edge line) | `row 3138 5130 5215 5`: 166-170/141-153/97-102 (red minus green 13-29) x 5145-5180, 159/154 at x 5205 |
| node east of RC | neck y 3084-3098 from under RC (tan to x 5132, the rail's edge line, diffusion x 5144-5156), box (5152-5192, 3058-3098) with a buried contact (concentric rings) | `row 3093 5120 5212 4`; `u1_c2.png` |
| output | poly on the buried contact east along y 3063-3082 to the pad (5364,3070) on T3 (`rc_l3`); T3 passes through the pad | `pu1.png` 4x; `r1_a.png` |
| load | the node's strip y 3077-3095 west under W (tan y 3078-3087 at x 5042) and under the plate (x 4964-4999, y 3042-3140, in the open) onto `tl4`'s VCC box (4905-4965, 3068-3148) | `col 5042 3034 3104 3`; `col 5010 3056 3152 4`: at x 5010 diffusion only y 3076-3090, field below (green over red in the chip-2 stripped shot) |
| the load's width | **read in run 5: the diffusion is as tall as the plate's lower part on the drain side too (a strip x 5001-5013, y 3074-3136, east of the plate), so the channel is y 3072-3136, W/L about 64/35; drawn firm** ("Run 5", piece `ti`). The first round's text: uncertain: one edge line crosses the plate, at y 3066-3074, none lower (`col 4981 3034 3152 4`, and the three views); east of the plate the strip's bottom edge runs into the plate's east edge and down it (`u1_m.png`). Read as the diffusion filling the plate from y 3072 to y 3138: W/L about 66/35. The strip is drawn firm, the widening `?D` | |
| tie (firm since run 5: "Run 5", piece `ti`; the first round's text follows) | a bar from the plate's top east along y 3041-3053 (salmon y 3043-3049 at x 5042), and under W a small box with a heavy outline (5033-5052, 3056-3076) between the bar and the strip. Taken as the tie of the plate to the node; neither the bar's join to the plate nor the box is resolved: four `?` items | `col 5042`; `u1_a.png`, `u1_c2.png` |

Extracted: pull-down W/L 122/19 (gate `tl4_w3113`, node to VSS), load 72/31 (run 5; the first round had 70/33
with the widening uncertain, 18/35 without it). It is the strong version of the rail gate: the node drives T3,
3,400 px of metal.

### The north rows and the tracks (traced 2026-11-18 02:01 +0000: wiring)

Eight poly rows come out of `tl4`'s strip across x 4967, under metal (salmon) to x 5135 and in
the open from there, each to a pad with a contact. `north_a.png` (3.1x clean, x 4955-5275, with
`r9m`'s polys outlined), `north_c2.png` (4x, chip-2 stripped and metal: the five rows y 2722-2900
are straight orange rows at x 5125-5290; the blobs on them in the clean shot are dirt on chip 1),
`r0_a.png`, `r1_a.png` (2.35x clean), `n_a.png` (2.75x: the rows y 2940 and y 2985 at x 4895-5215);
overlay `ov_north.png`.

| Row | Pad (seen at 4x, chip-2 metal and clean) | Then | Net |
|---|---|---|---|
| y 2675-2694 | (5038,2685): the row ends on it (closed east end x 5058; 17 px of field to `tc2_o5175`'s step at x 5075-5090) | the thin metal W south (`pw1.png`) | `tl5_w4937` |
| y 2714-2733 | (5364,2722), north end of T3 (`pt1.png`) | T3 south: one metal to (5363,6114) (`follow.py 5365 2900 N/S`; candidate (5364,3086) = the pad (5364,3070) of the top inverter's output); drawn to y 5250 | `rc_l3` |
| y 2758-2777 | (5452,2767): its metal is an arm east to a corner (5538,2770) and T7 south (`pt1.png`: both tiles; the clean shot is pink from the pad to the corner) | latch b's two enable pads, the pad (5538,4980) | `tl4_w4068` |
| y 2801-2820 | (5407,2810), north end of T4's north piece (`pt1.png`) | (5406,2810)-(5404,4682) (`follow.py 5408 3400 N/S`): latch c's two enable pads | `tl3_e4243` |
| y 2846-2865 | (5580,2855), north end of a piece of T8 (`pt2.png`) | (5582,2852)-(5581,3120) (`follow.py`): to the pad (5580,3113) of the top inverter's gate row. The follower's candidate (5580,2942) is a speck (`pw2.png`) | `tl4_w3113` |
| y 2890-2909 | (5452,2900), north end of T5's north piece (`pt2.png`) | the NOR's output pad (5452,3245) | `tl5_w3245` |
| y 2930-2950 | (5165,2945): its metal is an arm east onto the north end of T0 (`pt2.png`: bright metal leaves the ring east; `follow.py 5234 4300 N`: corner (5233,2944), west end (5161,2944)) | T0 south through the clear pads (5233,3636) and (5233,4113), on to a corner (5231,6026), west, south to (5145,6113) (`follow.py`); drawn to y 5250 | `rst_a` |
| y 2975-2994 | (5494,2985), north end of T6's upper piece (`pt2.png`) | latch a's two enable pads | `clk_lc` |

The tracks, as drawn (each piece one metal; "to y 5250" means it runs on south of what was
looked at; the 2.35x clean views show every piece as one pink band without a pad other than
those listed):

| Track | Piece | Pads | Net |
|---|---|---|---|
| T0 x 5233 | from the arm at y 2945 to a corner (5233,6027), west, south at x 5150 to its south pad | (5165,2945), (5233,3636), (5233,4113), (5148,6108) | `rst_a` |
| T3 x 5364 | y 2710-6120 | (5364,2722), (5364,3070), (5363,6108) | `rc_l3` |
| T4 x 5407 | y 2798-4689 | (5407,2810), (5407,4458), (5407,4677) | `tl3_e4243` |
| T4 | y 4925-5249 | (5407,4937), (5407,5237); the speck (5407,5028) is not a contact (`pw2.png`) | `tl5_w4937` |
| T5 x 5451 | y 2888-3257 | (5452,2900), (5452,3245) | `tl5_w3245` |
| T5 | y 3450-5771 | (5452,3461), (5451,5759) | `rc_eq_r7` |
| T6 x 5494 | y 2973-3734 | (5494,2985), (5494,3505), (5494,3722) | `clk_lc` |
| T6 | y 3860-5423 | (5492,3872), (5492,4590), (5493,5411) | `rst_c` |
| T7 x 5538 | from the arm at y 2769 to y 4992 | (5452,2767), (5538,3982), (5538,4200), (5538,4980) | `tl4_w4068` |
| T8 x 5581 | y 2843-3125 | (5580,2855), (5580,3113) | `tl4_w3113` |
| T8 | y 3278-3562 | (5580,3290), (5580,3550) | `tl5_w3550` |
| T8 | y 3668-3950 | (5580,3680), (5580,3938) | `tl5_w3680` |
| T8 | y 4509-5457, a corner (5581,5457) and west | (5580,4521), (5538,5457) | `c4l_l3` |
| T9 x 5625 | from the arm at y 3202 to y 4172 | (5580,3200), (5622,4160) | `tl5_w4160` |
| T9 | y 4425-5501, a corner (5625,5501) and west | (5623,4437), (5493,5500) | `tl4_w5068` |
| T10 x 5667 | from the strip's east edge along y 3650-3668 to a corner (5668,3659), south to y 4407 | (5665,4395) | `tcw_m6320` |
| T10 | y 4468-5545, a corner (5667,5545) and west | (5666,4480), (5538,5544) | `tc1_o3527` |
| x 5189 | y 5399-5982, a corner (5189,5982) and west out of the strip | (5190,5411) | `rst_c` |
| x 5627 | from the pad (5493,5674) east along y 5676, a corner (5627,5676), south, a corner (5627,6150), east | (5493,5674), (5667,6150) | `ck_out` |

T1 (`res_b`) and T2 (`lpstb_b`) are `trunks`' (to their pads (5190,6065) and (5232,6105)); T7 ends on
the pad (5538,4980).

**West of the edge** (traced 2026-11-18 02:43 +0000 for the row y 2767; the rest seen, not drawn). Each
north row ends west of x 4967 on a pad with a contact in `tl4`'s strip. The five nearest on
`j_w2.png` (4x, clean and chip-2 metal: ring with a bright centre, green hole, closed west end
of the pad), the others on `j_w1.png`, `j_w1m.png` (2.1x: below 4x, so nothing is drawn from them):

| Row | Pad | The pad's metal (`follow.py` from the pad) | State |
|---|---|---|---|
| y 2685 `tl5_w4937` | (4865,2685) | west to (4252,2637): `r9m`'s "line 3", to the pad (4270,2640) of the middle cluster | seen at 4x; not drawn |
| y 2722 `rc_l3` | (4820,2722) | west to (4230,2684): `r9m`'s "line 4", to the pad (4232,2683) | seen at 4x; not drawn |
| y 2767 `tl4_w4068` | (4910,2767) | two metals: west along y 2767 to a pad (4534,2769) (not drawn), and **south, west, south, west and south as `tl4`'s track x 4625 to the pad (4625,4068): `tl4_w4068`** | **drawn** (below) |
| y 2810 `tl3_e4243` | (4865,2810) | west to a pad (4578,2814) | seen at 4x; not drawn |
| y 2855 `tl4_w3113` | (4820,2855) | west to a pad (4534,2857); `tl4`'s `tl4_w3113` track ends on a pad (4455,2856) 80 px further west, a poly between them in the 2.1x view | seen; not drawn, not a join |
| y 2900 `tl5_w3245` | (4645,2900), which is the east end of the metal from the corner (4586,2896) of `tl4`'s track x 4581 (`tl5_w3245`); `tl5_tracks.py v 4581 2890 4695`: one metal, no hole | | **not drawn**: between the pad's east edge (x 4664) and the row's cream (from x 4680) there are 12 px of darkness in both stripped shots (`px.py row 2900 4636 4712 4`), poly-coloured in both metal shots (147/99/47, 155/87/47 against bare ground 165/140/88): a gap mark across a continuous poly, very probably, which would make **`tl5_w3245` = the wire `tl4` called w4718**; a join through a dark gap stays out until it is read another way |
| y 2940 `rst_a` | (4537,2940), the north end of `tl4`'s track x 4537 (`rst_a`) | south as that track to `tl4`'s drawn piece (from y 3895); a second pad on it at (4537,3463) | **drawn** (below) |
| y 2985 `clk_lc` | about (4450,2985) | not followed | 2.1x only: not drawn |

So of the four joins the first run listed as believed, none stands as listed: `tl4_w4068` was
put on the row y 2985 from the y of its corner (4630,2988), and it is on the row y 2767
(`tl4_w4068`), by a metal that runs on from that corner east and north; `rst_a` (row y 2940) is right and is now drawn; `tl5_w3245` (row y 2900) is probably right
and is not drawn; `tl4_w3113` (row y 2855) ends
80 px short of the row's pad.

**The drawn join, the wire `tl5` called w3982 = `tl4_w4068`** (alias in `trace/tl5.txt`; `tools/unsure.py`: no
`?` item on the path):

| Item | Reading | Seen |
|---|---|---|
| row y 2758-2777 west of the edge | 40 px to the pad (4910,2767) | `j_w2.png` 4x |
| the pad's two metals | from the west along y 2767 and from the south at x 4900-4915: the ring between the pad's bright centre and the metal is 9 px on the west side and 10-12 px on the south side in both chips, and the clean shot is pink (never open) from the pad to the metal south of it | `textmap.py 4876 2740 4942 2812 3`; `follow.py 4910 2830 N`: ends (4907,2766) |
| the path | south over the rows y 2810 and y 2855, corner (4907,2901), west along y 2893-2909 (on top of the row y 2900, no contact), corner (4690,2901), south, corner (4690,2988), west, corner (4625,2988), south at x 4625 to `tl4`'s drawn metal (from y 4056) and its pad (4625,4068) | `follow.py 4910 2830 S`: corners (4900,2900), (4690,2901), (4685,2987), (4625,2988), end (4625,4292); corners at 4x: `j_c2.png` (two shots), `j_c1.png`, `j_c1b.png` (four shots); the track x 4625 on `j_s1.png` (1.2x, three shots: one metal, one pink band, no pad); overlay `ov_j1.png` 3.3x |
| metal test and holes | `tl5_tracks.py v 4907 2775 2905`, `h 2901 4685 4910`, `v 4689 2896 2995`, `h 2988 4620 4692`, `v 4625 2985 4060`: no green hole on any piece; the longest stretch without metal in both chips is 17 px (y 2970-2986 on x 4689, a row's edges) | text |
| not the neighbouring metal | the pad (4645,2900) 45 px west of the corner (4690,2901) belongs to the track x 4581: 30 px without metal between its centre and the corner, against a 12 px ring on its west side | `px.py row 2900 4636 4712 4 metal,metal1`; `j_c1.png` |
| not drawn | the pad's other metal, west along y 2767 to a pad (4534,2769): more of the same net | `follow.py 4880 2767 W` |

So **`tl4`'s latch (y 3906-4390) and latch b here are open at the same time**, and
`tl5_w4937` = NOT `tl4_w4068`.

**The drawn join, `rst_a`** (traced 2026-11-18 02:48 +0000; alias in `trace/tl5.txt`;
`tools/unsure.py`: no `?` item on the path):

| Item | Reading | Seen |
|---|---|---|
| the pad (4537,2940) | ring with a bright centre, green hole on a cream pad; bare ground north of it, the metal goes on south: the north end of the track x 4537 | `j2_a.png` 4x, clean, chip-2 stripped, chip-2 metal; `tl5_tracks.py v 4537 2925 3900`: hole at y 2946 |
| the row y 2930-2950, x 4553-4967 | one poly, at the same y in every cut: along the north edge of the wide metal foot (no metal over the row at x 4694-4947 in either chip) y 2935-2995 from x 4950 to x 4725, a gap mark at x 4704-4708, under the metal x 4690, in the open x 4604-4672, under the metal x 4581, a gap mark at x 4556-4566, the pad | `j2_b.png` (4x, clean and chip-2 stripped: x 4700-4970), `j_c1.png`, `j_c1b.png` (4x, four shots: x 4565-4725), `j2_a.png` (x 4495-4655); `px.py row 2940 4548 4736 4 acid1b,acid`: cream or open poly (red over green by 40-60) at every sample but the three marks, no sample green or pink; `tl5_tracks.py rows col 2880 3004 3` at 23 cuts x 4960-4430; overlay `ov_j2.png` 2.7x |
| the mark beside the pad (4556-4566, 2932-2945) | a dark blob in the 17 px gap between the pad's metal and the metal x 4581, with cream above and below it inside the row (181/142/112 at y 2935, 165/143/116 at y 2947) and poly-coloured in both metal shots (chip 2 120-137/86-103/38-50, chip 1 114-140/62-77/30-40, against bare ground 147/130/67 and 117/93/74 at y 2920) | `px.py col 4560 2920 2960 3 acid1b,acid,metal,metal1`; `col 4564` |
| the track x 4537, y 2940-3900 | one metal x 4528-4545; no stretch without metal in both chips over 16 px; holes only at the north pad and at (4537,3463) | `tl5_tracks.py v 4537 2925 3900`; `j2_s.png` (1.3x, three shots); `tl4`'s notes (`follow.py`: y 2938 to y 4814) |
| not drawn | the second pad (4537,3463) of the track: a ring in both metal shots, its poly east along y 3450-3470 (`tl4`'s field) | `j2_s.png` |

So **latches a and b, `tl4`'s latch and `tl4`'s cross-coupled pair have one clear** (`rst_a`).

**RC north of the column** (traced 2026-11-18 02:43 +0000). RC runs north from y 3140 over the north rows and
`r9m`'s rows (poly over field under it: `railprof.py 5088 5122 2480 3150`; olive field
148/143/107 at y 3000-3068, `px.py col 5105 2996 3070 6`) and joins the lower edge of the wide
metal band y 2180-2500 at y 2505 (`tl5_tracks.py v 5104 2505 3140 --half 10`: no stretch
without metal in both chips over 15 px; chip 2 is dark for 8 px at y 2505-2510 where chip 1 is
bright: an edge under the band's rim; `rc_n2.png` 1.75x, `rc_n.png` 0.62x). No ring on it and no
speck under it between. **No block has drawn the band** (no metal item lies on it between
x 2200 and x 13000), so RC does not reach a named supply: `vss` by structure only. Seen and not
drawn: a second finger of the band, x 4950-5000, y 2505-2990 (half in `tl4`'s strip), without a
contact (`tl5_tracks.py v 4975 2505 3000 --half 10`), whose foot runs west as a wide metal
y 2935-2995 to x 4725, the top of `tl4`'s rail RA (`ov_j1.png`): RA and RC hang on the same band.

**T10's north piece** (traced 2026-11-18 02:43 +0000): from the pad (5665,4395) north to a corner (5668,3659)
and east along y 3650-3668 out of the strip (`t10_n.png` 4x, clean and chip-2 metal: bare ground
north and west of the corner, one pink L band; `follow.py 5667 4300 N`: corner (5677,3660), east
to (5801,3657); `tl5_tracks.py v 5667 3630 4400`: no stretch without metal over 11 px between
the corner and the pad's ring, no hole but the pad's; it crosses the rows y 3722 and y 3872
without a pad). So `tcw_m6320`, latch c's data, comes from the east.

### The thin metal W (traced 2026-11-18 02:01 +0000: wiring)

One metal x 5031-5045 over the whole column, from a pad with a contact (5038,2685) on the row
y 2685 to a pad with a contact (5038,5237); that pad's poly runs east along y 5227-5247 to the
pad (5407,5237), where T4's south piece from inverter 2's output pad ends.

| Item | Reading | Seen |
|---|---|---|
| both end pads | ring with a bright centre, green hole on a salmon pad; the metal ends on each (bare ground beyond) | `pw1.png` 4x, two shots |
| between the ends | constant width; no widened pad and no ring with a bright centre anywhere | `w_m.png`, `w_a.png` (3.3x strips, chip-2 metal and clean shot, y 2670-5250); `a_m.png` 2.7x |
| dark stretches | over the loads' tie boxes and tails (y 3265-3320 at the NOR, y 3495-3530 and y 3590-3640 in latch a, and the same places in b and c, y 4855-4885 and y 4985-5015 at the inverters): a thin metal over a buried contact or along an edge (tracing guide, trap 22); and y 3045-3100 over the top inverter's tie box and strip (no pad, no bright centre: `u1_m.png` 4.8x) | `w_m.png`; no green hole under W at the NOR's tie (`nor_a.png` 4x) |
| the row y 5237 | under RC it lies on field (pink above and below, plain salmon; no box, no ring); under T0-T3 no pad; in the open one orange band | `pw2.png`, `pw1.png` 4x; `rd_a.png` |
| `follow.py 5035 3450 N` | to (5037,2680); its contact candidates (y 3427, 3363, 3270, 3117, 3055) and those of `tla_contacts.py` lie on diffusion crossings and tie boxes | text |

So W is not connected to any unit of the column it runs over (as traced): it is the return
path of `tl5_w4937` north.

### The foot, the rows under it and the poly bus (traced 2026-11-18 02:36 +0000: wiring, no transistor)

`tools/findcell.py` was not run here: there is no unit south of y 5045, only rails, tracks, rows
and pads (`f_sv1.png` 0.85x, `f_foot.png` 2.1x, `f_r1_acid1b.png`, `f_r1_metal.png`,
`f_s1_acid1b.png`, `f_s1_metal.png` 1.7x; overlays `ov_rows.png`, `ov_bus.png` 1.7x, all blocks'
geometry). `tools/tl5_tracks.py` (new) gives, for a straight piece of track, the follower's metal
test in both metal shots and the clean shot's green holes, and for a field of rows a text cut.

**The foot (y 5045-5440).** RC runs on south over bare field; no box, no contact, no poly but W's
row y 5237. Then RC crosses the eight rows and `tla`'s `rcs_e4` row (y 5838-5857), and at
y 5892-5942 turns west as one rail about 50 px wide, out of the strip, with two polys under it.

| Item | Reading | Seen |
|---|---|---|
| under RC, y 5050-5440 | field: olive 140/146/106 without a dark line, against tan 192/161/137 on the VSS box at y 5000 | `px.py col 5105 5000 5450 10 acid1b,metal,metal1`; `f_foot.png` |
| RC's dark specks (5090,5165), (5088,5280), (5110,5335), (5105,5370) | on the metal only: nothing under them in the clean shot (no box, no speck) | `f_foot.png`, two shots |
| under RC at the rows | every row is poly over field (no diffusion between the rows) | `railprof.py 5088 5122 5030 5830` |
| RC's turn | the rail's west-going part is metal from y 5882 (run 7: from y ~5892, the poly row under its margin begins at y 5880) to y 5942 at x 5000 (bare ground 160-172/142/86 at y 5868-5872 and from y 5956; the dark lines at y 5880-5892, 5900-5904, 5924 and 5940-5944 are the edges of the two polys under it; the clean shot is pink or cream, never open, from y 5872 to y 5948); its outer corner at (5128,5945) | `px.py col 5000 5856 5960 4 metal,metal1,acid1b`; `row 5920 5060 5150 5`; `h_rc_metal.png`, `h_rc_acid1b.png` 4x |
| RC's supply | still **by structure only**: the rail leaves the strip west at (4967, 5892-5942) into `tl4`'s strip, where nothing is drawn | |

**The rows under the foot (y 5400-5780).** Eight poly rows cross the west edge and run straight
east under RC, the metal x 5189 and the tracks. None crosses a diffusion.

| Row | West | East end | Then | Net |
|---|---|---|---|---|
| y 5402-5421 | starts on a pad (5190,5411), the north end of the metal x 5189 (bare ground north and west of the pad) | pad (5493,5411), the south end of T6's lower piece (bare ground south and east) | the metal x 5189 south to a corner (5189,5982), west along y 5975-5989 out of the strip (`follow.py 5187 5500 S`: on to (4924,5992), south, east along y 6370) | `rst_c` (latch c's clear) |
| y 5447-5467 | edge | pad (5538,5457) | metal east, corner (5581,5457), north as T8's south piece to its north pad (5580,4521); that pad's row east along y 4510-4530 out of the strip | `c4l_l3` |
| y 5490-5510 | edge | pad (5493,5500) | metal east, corner (5625,5501), T9's south piece north to its pad (5623,4437); row east along y 4427-4447 out of the strip | `tl4_w5068` |
| y 5534-5553 | edge | pad (5538,5544) | metal east, corner (5667,5545), T10's south piece north to its pad (5666,4480), which lies on the strip's east edge (x 5650-5690); its poly leaves east | `tc1_o3527` |
| y 5576-5594 | `bw`'s `rc_stepreq_n` row: through the strip without a pad (theirs) | | | |
| y 5621-5641 | edge | pad (5538,5631) | metal east along y 5632 to a pad (5666,5632) on the east edge; its poly leaves east | `rst_ck` |
| y 5665-5684 | edge | pad (5493,5674) | metal east, corner (5627,5676), south over `amrw`'s four rows (no pad, no hole), corner (5627,6150), east to a pad (5667,6150) on the east edge; its poly leaves east | `ck_out` |
| y 5708-5727 | edge | no pad: a corner at x 5485-5507 and south, under `amrw`'s metal x 5495 from y 5850, a corner at y 6228-6248 and east, in the open from x 5600, out of the strip | | `rcs_mv` |
| y 5751-5770 | edge | no pad: a corner at x 5402-5424 and south as the bus line x 5412 | | `bd1_n2` |

Seen: the pads at 4x in the clean shot and the chip-2 metal shot, each with a ring with a bright
centre and a green hole on a cream pad, and the ground 50 px beyond each: `g_a.png` ((5493,5411),
(5538,5457), (5493,5500), (5538,5544)), `g_b.png` ((5538,5631), (5493,5674), the corner of the
row y 5717), `g_c.png` ((5190,5411)), `g_d.png`, `g_f.png` (T5's south pad and the corner of the
row y 5761), `g_e.png` (the three nested corners of T8-T10, three separate pink bands; the pad
(5666,5632)), `g_n.png` (the three north pads and their rows east, to x 5700). The west edge:
`g_w2.png` (4x, clean, chip-2 stripped and chip-2 metal, x 4927-5037): eight straight rows that run
on west under RB's metal. That the rows keep their order from the edge to the pads:
`tl5_tracks.py rows col 5396 5780 3` at 21 cuts from x 4975 to x 5538, every row at the same y
in every cut (no hop steps a track).
**T5's south pad is not on the row y 5761**: the row's corner is 12 px west of the pad
(`px.py row 5760 5390 5475 4 acid1b,acid,metal`: clean shot green over red at x 5426-5430, the
chip-2 stripped shot dark, 85/60/31 to 57/69/38, at x 5426-5434 with orange on neither side of
it joined; `g_f.png` 4x in both stripped shots). The pad's own poly runs south from it.

**The poly bus (y 5880-6350).** Ten vertical polys; nine cross the south edge y 6350.

| Line (x at y 6350) | From | Net |
|---|---|---|
| 5063 | a poly from the west edge along y 5926-5946, under RC's turned rail, corner at x 5053-5073 | `tl3_w3982` |
| 5107 | a poly from the west edge along y 5880-5900, under the rail, corner at x 5097-5117 | `rcs_x1` |
| 5150 | T0's south pad (5148,6108) | `rst_a` (the clear of latches a and b) |
| 5193 | `trunks`' pad (5190,6065) | `res_b` |
| 5237 | `trunks`' pad (5232,6105) | `lpstb_b` |
| 5281 | `tla`'s line (drawn there) | `rcs_e4` |
| 5365 | T3's south pad (5363,6108) | `rc_l3` (the strong inverter's output) |
| 5412 | the row y 5761 | `bd1_n2` |
| 5453 | T5's south pad (5451,5759) | `rc_eq_r7` (latch a's data) |
| 5497, to y 6238 only | the row y 5717; east along y 6228-6248 out of the strip | `rcs_mv` |

Seen: `h_rc_acid1b.png`, `h_rc_metal.png` (4x: the two corners under the rail, nested, 24 px of
pink between them; both polys on to the west edge), `p2_a.png` (4x: T0's corner and south pad,
`trunks`' two pads and their stems), `p2_b.png` (T3's pad; the lines x 5412 and x 5453 pass it),
`p2_d.png` (the corner at (5497,6238): closed west end, pink to the line x 5453), `p2_c.png` (the
row y 6238 to x 5700; the pad (5667,6150)), `p2_s1.png`, `p2_s2.png` (4x, clean and chip-2
stripped: the nine lines at y 6288-6363, straight, on south under the metal y 6370), `p2_e.png`
(3x, three shots). Straightness: `tl5_tracks.py rows row 5040 5520 3` at 13 cuts from y 5800 to
y 6348, every line at the same x. **`amrw`'s four counter metals cross the bus without a
contact**: `tl5_tracks.py h 6153 5030 5450`, `h 6196 5000 5495`, `h 6240 5030 5540`,
`h 6283 5000 5582`: no green hole under any of them, and no stretch without metal longer than
17 px (the lines' edges); so nothing here joins `c4l0`..`c4l3`, and `amr_eq_r3` is not in the
strip's drawn part (its metal crosses at y 6412, south of the region).

**Track pieces: the metal test** (`tl5_tracks.py v X Y0 Y1`; both metal shots; a stretch without
metal in both is given when 8 px or longer):

| Piece | Longest stretch without metal in both | Green holes |
|---|---|---|
| T8 south, x 5581, y 4500-5470 | 16 px (y 4532-4547: the north pad's ring) | 4527 (the pad) |
| T9 south, x 5625, y 4420-5515 | 20 px (y 4442-4461: the north pad's ring and the row's edge) | 4440 (the pad) |
| T10 south, x 5667, y 4460-5560 | 16 px (y 4488-4503: the pad's ring) | 4483 (the pad) |
| T6 lower, x 5494, y 4600-5425 | 19 px (y 4834-4852: inverter 1's rows; review round 1), 18 px (the south pad's ring) | 5416 (the pad) |
| T5, x 5451, y 5240-5770 | 18 px (the south pad's ring); 8-11 px at each row edge | 5762 (the pad) |
| T3, x 5364, y 5240-6125 | 18 px (y 5586-5603, over `bw`'s row: below), 19 px (the pad's ring) | 6110 (the pad) |
| T0, x 5233, y 5240-6035 | 16 px (y 5746-5761) | none |
| x 5189, y 5400-5995 | 17 px (y 5702-5718), 16 px (y 5659-5674) | 5417 (the pad) |
| x 5627, y 5680-6150 | 14 px | none |
| the horizontal pieces (y 5457, 5501, 5545, 5632, 5676, 5982, 6027, 6150) | 15 px (each pad's ring) | none |

The four longest stretches that are not pad rings were looked at at 5x in both metal shots
(`k_gaps_metal.png`, `k_gaps_metal1.png`): metal on both sides of a row's two edge lines in each.
**T3 over `bw`'s row (5362,5590)** is dimmer than the other crossings in both chips, with a dark
spot; `textmap.py 5338 5562 5392 5612 3` against the same row under T0 (`5207 5562 5261 5612`):
the clean shot is the same protected poly (6-7) with no green hole, the row is not widened, the
metal is 9-C where the reference is C-D. Read as a blemish on the metal, not a contact; if it
were one, `rc_l3` would be `rc_stepreq_n`.

## Self-check (tracer, before any review)

**Ends.** Every wire end drawn, and how it was looked at (all at 4x in the chip-2 metal shot and
the clean shot unless noted): the pads in the tables above (`pa1`-`pa4`, `pb1`, `pb2`, `pc1`-`pc3`,
`pn1`, `pn2`, `pi1`, `pi2`, `pt1`, `pt2`, `pw1`, `pw2`, each `.png`; latch b's and c's thin-metal
pads only on the 3.6x overlays and by the block comparison with latch a's); the stub of latch b's node
(`pb2.png`); the eight rows at the west edge (x 4955-4967 on `north_a.png` 3.1x and `n_a.png`
2.75x: under metal, running on west; **below 4x**: the edge itself was not looked at closer); the
seven rows at the east edge (`pc3.png`, `pi1.png` 4x at x 5610-5690); no track piece is drawn short of its end.
**Widths.** The latches' transistors are the cells' (compared block by block with the master and
with each other; one rail profile); the NOR's two gates and the inverters' gates were profiled
past both ends (tables above). No row drawn here crosses a diffusion outside the units: the
rows lie on field in the bus field and under RC at y 5237 (`pw2.png`).
**Weak spots.** (0) The top inverter: the load's width and its tie (`?`); that the wing and the
node box east of RC are one diffusion with the parts under RC is inferred across the rail's edge
line (the transistor at x 5150, east of RC, does not depend on it for its channel, only for its
VSS). (1) The copies' load ties are `?` (not measured here). (2) The NOR's tie is
drawn firm from two 4x views, as in the master. (3) T0, T3, T4, T5, T6, T7 between their pads
rest on the 2.35x clean views (pink band, no pad) and `follow.py`, not on 4x views of every
crossing. (4) The join of the pad (5580,3200) to T9 and of the pads (5452,2767), (5165,2945) to
T7 and T0 are arms read at 4x and, for T9, measured. (5) The data row of latch c steps 15 px at
x 5565-5580 in the open: one poly in the chip-2 metal shot at 4x (`pc1.png`); not profiled.
**Omissions** inside what is traced: an outlined open box at (5425-5520,
2790-2840) between T4's north pad, T7's arm and the row y 2855: open ground with pale blobs
(dirt on chip 1; plain in the chip-2 shots); khaki boxes along the tracks (ra_a.png and the
like) are the open ground where a track has no metal; the dark round blob at (5592,3575) in the
chip-2 metal shot south of the pad (5580,3550) has nothing under it in the clean shot (dirt);
the pads at x 5560-5683, y 4420-4540 are the north pads of T8's, T9's and T10's south pieces (drawn).

**South of y 5045 (2026-11-18 02:36 +0000).**
*Ends.* Every pad, corner and edge crossing drawn there is in the "Seen" lines of the section on
the foot: 15 pads (and `trunks`' two) at 4x in two shots with the ground beyond them; the west edge at 4x in three
shots (`g_w2.png`; the two polys and the two metals at y 5880-5990 on `h_rc_*.png`, x 4950 on);
the east edge on `g_n.png`, `g_e.png`, `p2_c.png` (x 5700); the south edge on `p2_s1.png`,
`p2_s2.png` (y 6363). Three pads lie on the east edge itself ((5666,4480), (5666,5632),
(5667,6150): poly x 5650-5690); they are drawn to x 5683 and their polys' way east is the
neighbour's.
*Widths.* No transistor is drawn south of y 5045 and none was found: no row or bus line crosses
a diffusion (`railprof.py` under RC; `tools/opendiff.py 4967 5045 5683 6350`: nine green groups,
all strips 8-17 px wide beside pads or between metals; `px.py pt` in the chip-2 stripped shot at
eight points of the large khaki areas: red minus green 0-8, field).
*Weak spots.* (1) T3 over `bw`'s row at (5362,5590): read as a blemish (above). (2) The rows
between x 5130 and x 5470 rest on the 1.7x views and the text cuts, not on a 4x view of every
crossing; the pads there are at 4x. (3) The bus lines between y 6130 and y 6290, under `amrw`'s
four metals, rest on the 1.7x views, the text cuts and the contact scan. (4) The lines x 5193
and x 5237 join `trunks`' stubs by overlap at y 6150-6160 (`p2_a.png`: one stem each).
*Omissions.* Rings in the metal shots without a drawn item: none (specks on RC, on the metal
x 5189 at (5175,5905) and on T0 at (5235,5880): no hole under them, `tl5_tracks.py`). Outlines in
the clean shot without a drawn item: the khaki boxes between rows and tracks (open field between
protected margins: tracing guide trap 2); three small rings at (5063,5957), (5083,5957),
(5108,5957) and one at (5557,6237), each in a 25 px gap between two metals and absent in the
chip-2 shots (gap marks); an irregular outline at (5600-5690, 6175-6220) and blobs at
(5540-5600, 5750-5775), in the clean shot only (bare ground in the chip-2 metal shot, field in
the chip-2 stripped shot: `px.py pt 5630,6190 5660,6210 5640,6200`).
*Track fields.* The table of metal tests above; each pad's track: the three nested corners on
`g_e.png` and `follow.py 5625 5300 S` (to (5487,5502)), `5667 5300 S` (to (5532,5545)),
`5581 5300 S` (corner (5576,5460)), `5560 5672 E` (corner (5626,5681), end (5634,6161)).

**The join, RC north, T10 north (2026-11-18 02:43 +0000).**
*Ends.* For the second join: the pad (4537,2940) at 4x in three shots, the row end to end at 4x
(three views, two to four shots each), the track's south end on `tl4`'s drawn metal (overlap
y 3895-3900). For the first: the pad (4910,2767) and both its metals (`j_w2.png` 4x, `textmap.py`); the four corners
of the path at 4x in two to four shots; its south end is `tl4`'s drawn metal and pad (4625,4068)
(overlap y 4056-4062; `j_s1.png`). T10's corner and the edge at x 5700 (`t10_n.png` 4x). RC's
north end on the band: 1.75x and a profile only (**below 4x**; it decides nothing, the band
being undrawn). *Widths.* No transistor added. *Weak spots.* The gap mark beside the pad (4537,2940) (measured, table above). The tracks
x 4625 between y 3000 and y 4056 and x 4537 between y 2960 and y 3895 rest on the metal test, the hole scan, the follower and a 1.2x strip, not on 4x
views of each row crossing. *Omissions.* The pad (4910,2767)'s west metal and the pad (4537,3463) (Not done); on `ov_j1.png` the
other rings are `tl4`'s pads (4865,2810), (4820,2855), (4645,2900), not drawn by anyone.
*Track fields.* The table of the drawn join; the track x 4625 against its neighbour x 4581 on
`j_s1.png` and `j_c1.png` (the corner (4625,2988) is the inner one, x 4581's corner (4586,2896)
lies outside it).

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `tl5_w4937` | poly | (4967, 2675-2694) | out | inverter 2's output, from the thin metal W's north pad |
| `rc_l3` | poly | (4967, 2714-2733) | out | the row of T3's north pad |
| `tl4_w4068` | poly | (4967, 2758-2777) | ? | latch b's enable (T7); the row runs on 40 px to the pad (4910,2767): the net is `tl4_w4068` |
| `tl4_w4068` | metal | (4898, 2760-2775) | ? | the other metal of the pad (4910,2767), which runs west along y 2767 to a pad (4534,2769): not drawn west of the pad |
| `tl3_e4243` | poly | (4967, 2801-2820) | in | latch c's enable (T4's north piece: only gates on it) |
| `tl4_w3113` | poly | (4967, 2846-2865) | ? | the row of T8's north pad |
| `tl5_w3245` | poly | (4967, 2890-2909) | out | the NOR's output |
| `rst_a` | poly | (4967, 2930-2950) | ? | the clear of latches a and b (T0); the row runs on west to the pad (4537,2940) of `tl4`'s track x 4537: the net is `rst_a` |
| `clk_lc` | poly | (4967, 2975-2994) | ? | latch a's enable (T6) |
| `clk_lc` | poly | (5683, 3712-3732) | ? | latch a's enable: the row of its second pad runs on east |
| `tcw_m6320` | metal | (5683, 3650-3668) | in | latch c's data: T10's north piece leaves east |
| `rst_c` | poly | (5683, 3862-3882) | ? | latch c's clear: the row from the north pad of T6's lower piece |
| `tl5_w4503` | poly | (5683, 4580-4600) | out | latch c's inverse output |
| `tcw_c` | poly | (5683, 4623-4643) | out | latch c's output |
| `ras_o0_alt2` | poly | (5683, 4798-4818) | out | inverter 1's output |
| `tl5_w4503` | poly | (5683, 4840-4858) | in | inverter 1's gate |
| `tl4_w4068` | poly | (5683, 4970-4988) | ? | latch b's enable: the row of T7's south pad (5538,4980) runs on east |
| `tl4_w5068` | poly | (5683, 4427-4447) | ? | the row of T9's south piece's north pad (5623,4437) |
| `tc1_o3527` | poly | (5683, 4464-4496) | ? | the pad (5666,4480) of T10's south piece, on the edge |
| `c4l_l3` | poly | (5683, 4510-4530) | ? | the row of T8's south piece's north pad (5580,4521) |
| `c4l_l3` | poly | (4967, 5447-5467) | ? | the row of the pad (5538,5457) |
| `tl4_w5068` | poly | (4967, 5490-5510) | ? | the row of the pad (5493,5500) |
| `tc1_o3527` | poly | (4967, 5534-5553) | ? | the row of the pad (5538,5544) |
| `rst_ck` | poly | (4967, 5621-5641) | ? | the row of the pad (5538,5631) |
| `rst_ck` | poly | (5683, 5616-5649) | ? | the pad (5666,5632), on the edge |
| `ck_out` | poly | (4967, 5665-5684) | ? | the row of the pad (5493,5674) |
| `ck_out` | poly | (5683, 6134-6166) | ? | the pad (5667,6150), on the edge |
| `rcs_mv` | poly | (4967, 5708-5727) | ? | a row without a pad in the strip |
| `rcs_mv` | poly | (5683, 6228-6248) | ? | the same line, after its two corners |
| `bd1_n2` | poly | (4967, 5751-5770) | ? | a row without a pad in the strip |
| `bd1_n2` | poly | (5402-5422, 6350) | ? | the same line, bus line x 5412 |
| `rcs_x1` | poly | (4967, 5880-5900) | ? | under RC's turned rail |
| `rcs_x1` | poly | (5097-5117, 6350) | ? | the same line, bus line x 5107 |
| `tl3_w3982` | poly | (4967, 5926-5946) | ? | under RC's turned rail |
| `tl3_w3982` | poly | (5053-5073, 6350) | ? | the same line, bus line x 5063 |
| `vss` | metal | (4967, 5892-5942) | - | RC, turned west; vss by structure only (north edge y ~5892: run 7) |
| `vss` | metal | (5081-5127, 2505) | - | RC's north end, on the lower edge of the wide metal band y 2180-2500 (not drawn by any block) |
| `rst_c` | metal | (4967, 5975-5989) | ? | latch c's clear: from T6's lower piece by the row y 5411 and the metal x 5189 |
| `rst_a` | poly | (5140-5160, 6350) | ? | the clear of latches a and b: bus line x 5150 from T0's south pad |
| `res_b` | poly | (5182-5202, 6350) | in | bus line x 5193 from `trunks`' pad |
| `lpstb_b` | poly | (5227-5247, 6350) | in | bus line x 5237 from `trunks`' pad |
| `rc_l3` | poly | (5355-5375, 6350) | out | the strong inverter's output: bus line x 5365 from T3's south pad |
| `rc_eq_r7` | poly | (5443-5463, 6350) | in | latch a's data: bus line x 5453 from T5's south pad |

## Ambiguities

1. **The load ties are `tl1`'s `?` items** (two per latch, in the cells). Until one is read the
   cross-coupling of each latch is an assumption, here as in `tl1` and `tl4` (AMB-026). (Run 3: the two
   inverters' ties are read and firm. **Run 4: the six of the latches are read and firm**, drawn outside the
   cells; the cells keep their uncertain items for the other packages' copies.)
2. **The supplies of RC and RB** are named from structure only.
4. **The top inverter's load**: its width (the diffusion under the plate: 18 wide for certain,
   read as 66) and its tie (four `?` items at (4995-5056, 3041-3080)). What would settle them: a
   shot in which the plate is transparent, or the same build read elsewhere. **Settled in run 5** (the
   diffusion east of the plate, and the tie against `tla`'s and `tl4`'s copies): both drawn firm.
5. **Thin metal W over the tie boxes**: dark there in both metal shots, read as a metal over a
   buried contact (trap 22), in every unit. If one of these were a contact, `tl5_w4937` would be
   shorted to that unit's output; none has a pad or a bright centre. **Read in run 6** at each of the 22 dark stretches (the
   metal's edge lines, the clean shot's protected colour, no pad, no hole): one metal, no contact ("Run 6").
3. The copies were checked by overlay (3.6x), block comparison and one rail profile; the cells'
   small items were not each measured in each copy.

## Left open after the first rounds (2026-11-18; all since drawn by `tl4`, `eof` or run 7, see "Run 7")

- **An undrawn tap on `rst_a` (in tl4's strip):** track x 4537 has a second
  pad at (4537,3463); its poly row y 3450-3470 runs east over two gate-coloured stretches
  at x 4670-4720 and x 4755-4790, in ground nobody has drawn (x 4640-4960, y 3400-3520;
  review, 2.5-3x). So the shared clear drives devices not yet traced. It does not reach
  tl5's row y 3461 (which starts at x 5195).
- RC's turned rail at the strip's south is drawn from y 5882; both chips put its north
  edge at about y 5894 (12 px; one rail either way).

- The north rows west of x 4967 (table "West of the edge"): six of the eight are not drawn
  there. The probable join `tl5_w3245` = the wire `tl4` called w4718 lacks the 12 px dark gap at (4664-4680,
  2900) between the pad (4645,2900) and the row, and a look at the track x 4581 south of y 4080.
  `rst_a`'s second pad (4537,3463) and its poly east. `tl4_w4068`'s other branch: the metal from
  the pad (4910,2767) west along y 2767 to a pad (4534,2769).
- The row y 2552 at the top; `r9m`'s open ends here (its poly from the pad (5400,2596) north at
  x 5175, said to turn west along y 2550).
- The wide metal band y 2180-2500 that RC and the finger x 4950-5000 hang on (no block has
  drawn it): until it is followed to a supply pad, `vss` on RC is by structure only.
- Where the wires of the south part go beyond the strip: the eight rows west of x 4967 (under
  RB's metal there), the nine bus lines south of y 6350, the rows east of x 5683; T10's north
  piece east of x 5683 (`tcw_m6320`).

## Review

Round 1 (full review, 2026-11-18 02:20 +0000, a fresh agent on claude-fable-5-2, at commit 82a5d8e). Told to
suspect the track field (piece ends, a pad one track off, a missing contact), the three
arms, each mirrored copy's inputs (rows read from gate to pad on the photo), thin metal W
over the tie boxes, the top inverter, latch c's data row and corner, row y 2685's end, rail
RC's supply, the copies, and widths, ends and undrawn features. Checked: a metal test in
both metal shots along all eleven tracks over y 2600-5350 (every drawn piece end within
8 px; the one 32 px gap, on T7 at y 3948-3980, is a row edge plus a pad ring, 6x); a
clean-shot contact scan along each track (only the drawn contacts); the ground one gap
beyond each of 23 pads in three shots; every row's pad assignment for the three latches and
the inverters; the three arms at 3.6x; latch c's step (one poly) and corner (separate from
the pad, green field between); row y 2685's closed end; W at 4.8x with text maps (dark up
to 30 px over the tie boxes in both chips, edge lines continuing, no bright centre,
widening or hole: pass-over); the top inverter at 4.5x; the NOR and inverters at 4x; the
rail profile under RC.
No finding in the trace. Three points in the documents, fixed: RC's north end (it runs on
north into an undrawn metal; `vss` by structure only); T10 is drawn as a stub whose north
end is not an end (said so in Not done); a port's direction. Not checked: the cell copies
item by item above 2.9x, the `?` load ties, RB's supply, the west ports against tl4's rows,
anything south of y 5260.

Round 1 of the first round of work: clean (no findings).

### Second round of work (the tracks to both ends, the rows south of the column, two joins to tl4)

Round 1 (full review of what was added since 3cd7985, 2026-11-18 02:59 +0000, a fresh agent on
claude-fable-5-2). Told to suspect the two joins to tl4 step by step (the gap mark on row
y 2940, the pads (4537,2940) and (4910,2767), the four corners, the tracks x 4537 and
x 4625 as single metals among tl4's parallel tracks, and the tl4 nets they meet), T3 over
`bw`'s row at (5362,5590), T5's south pad against row y 5761, the rows and bus lines read at
1.7x, the east-edge pads, the counter metals over the bus, and RC. Checked: JOIN 2's pad at
4.4x in four shots, the gap mark by colour in both metal shots (poly-coloured: a trap-2
bar), the track x 4537 to tl4's pad (4533,4198) at 2.5-3x (no dark stretch over 16 px; one
other pad); JOIN 1's pad at 5.5x with a text map and the follower, its four corners at 4.6x
in four shots, the track x 4625 to tl4's pad (4625,4068) with no pad or hole; T3 at 5.5x
(no contact); T5's pad in four shots; the edge pads and south pads; the bus polys and
corners; RC as one metal in both chips; the full extraction (no unintended merge;
`rc_l3` apart from `rc_stepreq_n`).
No finding changes a connection. Three notes, recorded: an undrawn tap on the shared clear
in tl4's strip (Not done; for tl4's tracer), a comment's wording (fixed), RC's turned
rail's north edge 12 px off (recorded). Not checked: the two tracks above 3x at each row
crossing, T10's north corner beyond the follower, the west-edge crossings of the south
rows.

Round 1: no findings.

### Run 3: the two inverters' load ties (pieces `ia`, `ib`)

The two earlier rounds above were each numbered 1 within their round of work; counted through the package this
is the third, and its images are in `cache/scratch/tl5/review-3/`.

Round 3 (full review of the batch `ia` + `ib`, 2026-11-29 08:35 -0600, one fresh agent on Claude Fable 5.2, at
commit 83e28c5). Told to suspect: whether the node's diffusion enters each box (the dark line on the box's east
side in both metal shots, beside W's west edge; the clean shot's reading in W's margin, traps 2 and 28), whether
the plate's poly reaches the box through its top band, whether the box is something else (a contact of W, a box on
another poly), the tail's edges, end and continuity under W, W's dim stretch at `ib`, and whether the two copies
read alike. Checked, at 6-9x in four shots and by profiles (twelve images): on the tongue's rows the tail's west
edge line is missing in three shots (clean shot x 5026-5028: 124-181 against 52-98 on the rows above, with the
tail's east edge dark, 65-89, on the same rows; chip 1's metal shot x 5028: 78-101 against 52-65; chip 2's
stripped shot x 5024-5026: 76-114 against 27-45; chip 2's metal shot cannot show it, W's edge lies on it);
controls: the pilot's box (14520-14550, 14927-14955) and `bc3`'s copy of the cell (box about (7560-7590,
17654-17679), no metal over its tail) have the same bright patch on the diffusion's entry side, and at `bc3`'s
copy the tail's west edge line is absent on the tongue's rows in both metal shots; each box's centre matches the
pilot's in all four shots; the tail is one tan diffusion with the node's strip down W's centre, bottom at
y 4879 / 5010; W has no contact at either place (no dark stretch of 14 px or more, no pad, no green hole); field
west of both boxes and south of `ia`'s (`ib`'s south side on a view only); the two copies agree within 5 units in
the clean shot at W's west edge; the extraction (0 errors, both equations FIRM, `sameconn.py 7781f9f` identical
both ways). Could not check: poly through the box's top band (10 px of dark, as on the pilot's poly side); field
in the 8 px between the plate's east edge and the tail.

The reviewer reported **no findings**, and three remarks on comments:

1. The trace comment and the notes said W's margin protected the clean shot "as far west as x 5020"; on the rows
   above the box x 5020-5026 is green, so that is not shown. Checked by the tracer: so it is (the survey's own
   matrix: red 73-111 with green over red by 3-30 at x 5020-5028, y 4845-4851). **Comment only**: the wording is
   corrected in the trace file and in "How it was read"; no shape changed.
2. `tools/railprof.py 5033 5043` calls y 4845-4859 and y 4973-4990 "poly over field" (the tail is redder there).
   The reviewer read it as diffusion; the tracer's check is the notes' Ambiguity 8 of run 3 (no bar across W in
   either metal shot, no poly on either side on those rows). **Comment only**: recorded, nothing drawn.
3. At `ib`, chip 2's W has a dark spot (5038,4991), 8 px, and chip 1 a red blob at W's west edge (5030-5034,
   4986-4996); the clean shot shows nothing there. W is inverter 2's own net. Recorded (Ambiguity 7 of run 3).

After the comment fixes: `tools/t.sh tl5 sameconn.py 83e28c5` ends `connections identical`, and
`.venv/bin/python tools/sameconn.py 83e28c5` ends `connections identical`.

Round 3: no findings that change a connection.

### Run 4: the three latches' six load ties (pieces `tua`, `tub`)

Round 4 (full review of the batch `tua` + `tub`, 2026-11-29 09:25 -0600, one fresh agent on Claude Fable 5.2, at
commit 3ade426; images in `cache/scratch/tl5/review-4/`, thirteen). It covered the eighteen shapes of run 4 at the
six places (x 5030-5075; y 3485-3655 and 477 and 954 px south). Told to suspect: at `tub` whether the box's
interior is one diffusion with the node's strip under W across x 5046-5052 (read from chip 1's clean shot alone),
whether the strip is where the cell draws it, whether the box belongs to something else; whether the bar turns
south into the box as one poly, whether the tab ends there, whether the bar's east end joins anything else; at
`tua` whether the box is open to the strip on its south side or closed by the strip's top edge, whether the bar
reaches the box and is one poly from the plate; a contact of thin metal W on any of the six boxes (the bright
patch in chip 2 at latch c); anything left out or bridged at the boxes; whether b and c read like a; whether a
reading from numbers had mistaken a feature.

What it checked (views at 6-7.4x, `tools/px.py`, `tools/tl5_mat.py`, `tools/textmap.py`, the extraction):
`sameconn.py 80432ed` identical, the six equations FIRM, no firm poly over diffusion outside a `B`. `tub` at a, b,
c: the dip at x 5046-5050 in the clean shot is about 4 px and reads 124-147 / 124-128 / 89-123, where the strip's
edge just south of the ring is heavy (38-70) and the top band 46-77; the strip under W is tan where the cell
draws it; the tab has two dark bands with a plain centre in both metal shots at all three and no poly south of it
(blue 71-97); east of each box a pink column x 5080-5085 runs unbroken past it (green minus blue -7 to 11, against
37-55 on the VSS box). `tua` at a, b, c: line 1 under the box 115-137 / 116-137 / 139-146 against 60-105 beside
it; line 2 only under the box; in the stripped shot line 1 equals line 2 (83-87) against a top band of 30-35; the
bar orange at x 5012-5022 in both metal shots at all three; plain ground at x 5066-5072 east of each box. W: no
contact on any box (the patch at c, red 215, 6 x 10 px and off-centre, is in chip 2 only, with no hole in the
clean shot and no widening; compared with W's own pad (5038,2685) by text map; a blob on W at (5043,4136) is in
chip 2 only). The copies: b and c repeat a within 2 px (overlay at 6x). Could not check, by its own account: poly
through each box's top band (10-12 px of dark in every shot: the ties rest on the box's form); `tub`'s entry in
chip 2 (W's edge lies on it); the class of the pocket west of each upper box (the same net either way); W's
continuity over the boxes (R41: not reviewed).

The reviewer reported **no findings that change a connection**, and three notes. Each checked by the tracer:

1. **At `tub` the box's ring is wider than the `B` drawn** (geometry only). A faint U from x 5037 with a rounded
   south-west corner at (5037-5046, 3644-3648), 145-158 against 190-205 in the clean shot, the same at b and c; W
   dim over x 5038-5046, y 3624-3647 in both metal shots. **Confirmed** (`tl5_mat.py acid1b r 5028 5056 2 3636 3654
   2`: 143-158 along y 3644-3648 against 199-206; rows y 4123 and y 4600: 143-155; `px.py row 3636 5028 5050 2
   metal,metal1`). It is the notes' Ambiguity 11, now read: the counterpart of `tua`'s line 2, and it supports the
   entry. Fixed: the three lower `B` items are drawn to the ring (`B 5038,3622:5070,3647` and the same 477 and
   954 px south); the poly and the diffusion are as they were.
2. **Chip 2's stripped shot is red over green on plain ground just east of W's ghost** (comment only): 42-68 at
   (5054-5060, 3470-3477). **Confirmed** (`px.py row 3474 5046 5072 2 acid,metal`: 47-76 at x 5054-5060 where chip
   2's metal shot has plain ground). So "orange in the stripped shot" is no evidence for the bar's open part or
   the tab; the two metal shots carry both. Fixed: the trace comment and "How it was read" say so.
3. **A dark ring in the clean shot at (5061-5068, 3468-3484)**, at all three latches, is not layout: plain ground
   in both metal shots. **Confirmed** from the same profile; recorded as Ambiguity 12 of run 4. Nothing drawn.

After the fixes (commit before them 3ade426):

    tools/t.sh tl5 sameconn.py 3ade426              ->  connections identical
    .venv/bin/python tools/sameconn.py 3ade426      ->  connections identical

Round 4: no findings that change a connection.

### Run 5: the NOR's tie and the top inverter's tie and load width (pieces `nt`, `ti`)

Round 5 (full review of the batch `nt` + `ti`, 2026-11-29 12:20 -0600, one fresh agent on Claude Fable 5.2, at
commit 3efb165; images in `cache/scratch/tl5/review-5/`, nine). It covered what run 5 changed at the two places
(x 4990-5080, y 3225-3325 and x 4955-5070, y 3030-3145). Told to suspect, at `nt`: whether the tail's diffusion
enters the box or ends at a line north of its centre (W dark over the two lines in both metal shots); whether the
tab is one poly from the plate to the box (the 10 px between plate and W dark in both chip-2 shots) and reaches
it; whether the box is a contact of W or belongs to another poly; whether the pocket north of the tab is field;
whether a poly leaves the box east or south; the tail's and the wide part's edges. At `ti`: whether the strip
east of the plate below y 3096 is diffusion (an earlier reading called it field), whether a line crosses it or the
plate, whether the plate covers the diffusion's whole height at its south end; whether the bar is one poly with
the plate and lies on no diffusion; the entry of the strip from the south and of the bar from the north; a
contact of W; anything going on east; the box's west side. At both: a reading from numbers under a thin metal
that had mistaken a feature, and anything left out.

What it checked (views at 5-8.5x, `tools/tl5_mat.py` in four shots, `tools/px.py`, `tools/textmap.py`, the
extraction): `sameconn.py 7ef1f8b` identical, both equations as claimed with loads 23/53 and 69/33. `nt`: the tab's
rows y 3296-3302 orange in chip 1's metal shot from the plate to x 5040 and salmon in the clean shot to x 5032,
the pocket's rows not; the tab's top edge one dark line y 3291-3294 from x 5022 to x 5050 in the stripped shot,
across the tail; the two lines on the tail light in the clean shot (163, 138 against 51-63 for the bottom band),
the second dark in the stripped shot (58-63); the pocket field, cut off from the wide part by an edge line at
y 3266-3270; nothing leaves (x 5066 uniform in both metal shots over y 3264-3324, pink field under W from
y 3320). `ti`: no line across the strip at x 5006 in three shots and none across the plate (down x 4978 and
x 4990); the dark line across the node's strip at x 5016-5022 is in both stripped shots only, both metal shots
plain there (not a break); the bar one poly with the plate (row y 3049, down x 4978), salmon under W to about
x 5051, field below it; one line y 3074-3078 between strip and centre, two to three times lighter than the
strip's top edge on either flank, in all four shots; nothing leaves (x 5066 uniform over y 3034-3066, row y 3034
plain); the line at x 5026-5028 in the metal shots is W's own edge line, on every row. Both boxes: no contact of
W (`textmap.py` against W's pad (5038,2685): no green hole, no pad, W not widened). Could not check, by its own
account: poly through `ti`'s top band and through `nt`'s west line (not seen in any shot: both ties rest on the
box and what adjoins it); the three copies it compared (`tl1`'s master, `tl3_enor`, `tla`'s) lie under a thin
metal too and are no clearer.

The reviewer reported **no findings that change a connection**, one geometry-only finding and three remarks.
Each checked by the tracer:

1. **The top inverter's plate runs on south to y ~3150** (geometry only); the trace had `P 4964,3042:4999,3140`.
   **Confirmed** (`px.py col 4980 3126 3160 2 all`: the diffusion's bottom edge line y 3136-3142, then a band
   y 3144-3148 of the plate's colour, chip 2 112-147/91-115/48-60 and stripped 111-132/88-110/52-62, then the
   plate's end line y 3150-3154 and plain ground from y 3158; `px.py row 3146 4952 5012 4 all`: the band spans
   x 4964-4992 between the plate's two edge lines, with plain ground of blue 79-94 east of x 5004). So the plate
   overhangs the diffusion and nothing passes round its end. Fixed: `P 4964,3042:4999,3150`. The extraction's
   figure for the load is now 72/31 (it was 69/33; drawn about 64 wide under a plate 35 long).
2. Remark: "in chip 2 stripped the second line [at `nt`] is dark (58-63), which the notes do not say". The notes
   say it under "How it was read" (49-62 on the row y 3293) and as Ambiguity 14 of run 5. Nothing to change.
3. Remark, outside the batch: W is drawn as plain metal over these boxes, dark for 20 px (`ti`) and twice 16 px
   (`nt`): R41, the next piece (Not done of run 5).
4. Remark, outside the batch: under W the node's strip's lower half at the top inverter (y 3087-3095) is neutral
   (150/150/104) in both stripped shots, as at `tla`'s copy; no pad there and W keeps its width: read by the
   reviewer as a diffusion band under a thin metal (trap 36), not a contact. Recorded as Ambiguity 16 of run 5.

After the fix (commit before it 3efb165):

    tools/t.sh tl5 sameconn.py 3efb165              ->  connections identical
    .venv/bin/python tools/sameconn.py 3efb165      ->  connections identical

Round 5: no findings that change a connection.

### Run 6: thin metal W across its dark stretches (piece `w`)

Round 6 (full review of the piece `w`, 2026-11-30 11:10 -0600, one fresh agent on Claude Fable 5.2, at commit
211729e; 22 images in `cache/scratch/tl5/review-6/`). A reading with no geometry change: W one metal from pad to
pad, no contact between. Told to suspect: the six stretches at the three latch-top boxes (no line there certainly
the metal's own; whether the comparison with copies with no metal is fair); the three upper tie boxes (chip 2's
brighter patch under W's east half, chip 2's stripped shot greenish at x 5046-5054) against W's two end pads;
y 3264-3270 and y 4097-4100; the top inverter's box and node strip; any dark stretch or pad of W not on the list
of 22; the edge-line test being fooled by lines of what lies underneath, or unfair controls.

Checked: the whole length pad to pad at 4.5x in four shots (no widened pad or ring between the ends; the run's
table reproduces); the latch-top boxes (the brightest 7 x 7 patch at the box centre reads red 197-202 in chip 2
and 193-216 in chip 1 under W, against 155-166 and 132-140 at the three copies with no metal: the metal is seen in
both chips there, more than Ambiguity 17 says; the "bright centre in a ring" is at the uncovered copies too, and
both chip-1 stripped shots are solid at the centre where the pads have holes; the green strip at x 5043-5047 is the
box's east outline); the upper tie boxes (chip 2 has the lines at x 5027 and x 5050 on the box's rows where the
clean shot has lines at x 5022, 5040, 5062; a control the run did not have: on `tl4`'s copy with no metal chip 2
has both lines on 0 of 36 rows at any shift within 6 px; chip 1's metal shot decides nothing there, since the copy
gives a pair of its own on 21 of 36 rows at +8, and chip 1 rests on the clean shot, box centre 137-159 under W
against 57-64 uncovered; no bright centre in chip 1, no hole, chip 2's green at x 5048-5054 lies outside W's body
and is the same at all three); y 3264-3270 and y 4097-4100 (W's bright body is itself seen across both, red
160-210, inside bars of 14 px or less); the NOR's and the top inverter's boxes at 5x (bright centres without a hole
in the clean or chip 1's fringed shot, no widening); the lower tie boxes and the third pull-down gate rows of
latches a and b (text maps: no ring, no hole); `tools/opendiff.py` (nothing beside W); `tools/unsure.py`
(`tl5_w4937` not listed).

No finding. Two places it names that are not among the 22, neither a contact nor a break (checked by the tracer:
`px.py pt 5038,3603 5038,4080 5038,4557 5036,3113 5046,3113 metal,metal1,acid1b,acid1`; written into "Run 6"):
the west end of the gate row `P 5048,3103:5566,3122` under W's east edge at y 3103-3127, and a blemish on chip 2
only at (5038,3603). Not checked: latch c's lower tie box and gate row beyond the survey view and the threshold
lists; the trace's geometry beneath W (not re-read); chip 1's fringed shot decided nothing by itself.

Round 6: no findings.

### Run 7: the re-reads R43, R46, R42, R39, R61 (pieces `r43`, `r46`, `r42`, `r39`, `r61`)

Round 7 (full review of the batch of five re-read pieces, 2026-12-06 10:54 -0600, one fresh agent on Claude Fable
5.2, at commit 7638d50; 21 images in `cache/scratch/tl5/review-7/`). Two geometry items had changed since 0f3be01
(the top inverter's box, RC's turned rail). Told to suspect: the gap between W and RC classed as field from edge
lines and not colour (any diffusion through the gap under a gate poly; the third pull-down row y 3568-3588 in the
gap; the two poly ends in the lower unit, one poly or two); the top inverter's new west edge x 5061 and the stub
`D 5097,3140:5136,3156`, and its gate row's west end against W; T5's pad (5451,5759) against the row y 5708-5727;
the pads (5190,6065), (5232,6105) northward; any stub, pad or box beside RC or W without an outline; whether a tie
box could be a poly end beside the strip; the two `sameconn.py` commands.

Checked: both `sameconn.py 0f3be01` commands (`connections identical`: 934 nets, 1669 transistors alone; 2494,
5047 with every file); r46 at all three latches (the third pull-down's poly crosses the gap on field, the stack's
edge line under RC at x 5085-5088 in three shots and absent on the node rows; the two poly ends of the lower unit
8 px of plain ground apart; no further diffusion or transistor: `a_pd3.png`, `a_lowgap.png`); r42 (the top
inverter's west edge x 5058-5061, bottom edge y 3147-3150, one tan area under RC into the NOR's VSS box, the gate
poly's end at x ~5046 with no contact to W, field north of y 3078 under RC: `ti_4.png`, `ti_north.png`; the
`tl5_inv` copies, the latches' inverter gates and the turned rail, y ~5890-5942, as drawn); r43 (all thirteen pads
end their poly, field or plain ground on every side: `t5pad.png`, `southpads.png`, column profiles for the rest);
r39 (latch b's stub ends at x ~5207-5210, pink field under T0 beyond; the clear rows stop at x ~5142-5148 with
flat diffusion under RC; nothing undrawn along RC: `sw0`-`sw5.png` at 2.2x, `tools/opendiff.py`, `rdp3_cmp.py`
across the latch copies); r61 (all four ties pass the flank test; at the lower ties the poly reaches the box's top
band from the north under W).

No finding. Two observations, neither in the changed items, neither an error of the trace (checked by the tracer:
`px.py row 3486 5074 5108 2 metal,metal1,acid1b --r 0`, rows 3963, 4440; `px.py pt 5038,3600 5038,4077 5038,4554
metal,metal1,acid1b,acid`):

- The upper stack's west edge between its gates is the line x 5096-5100 at all three latches (chip 2 red 66-100,
  chip 1 34-61), where the mirrored cell has x 5093: 4-6 px, the cell's tolerance, pink field west of it either
  way. "Run 7", piece `r46`, said x 5085-5088 for both units; corrected there (5085-5088 is on the third
  pull-down's rows and at the lower unit).
- The dark patch on W at x 5030-5045, y 3590-3611 in chip 2 only (71/34/21 at (5038,3600) against 215/138/55 in
  chip 1 and 213/198/90 at latch b) is round 6's blemish at (5038,3603): no ghost in either stripped shot.

Not checked: poly inside a buried contact's top band; the gap's ground by colour (edge lines only, as the run
did); the sweep above 2.2x; the eight row-end and north pads and the top inverter's tie by view (profiles and
matrices only). A caution it gives on a shared tool: `tools/railprof.py` calls y 3019-3041 under RC "diffusion",
which is a khaki stripe along the rail's centre in the clean shot (x ~5098-5112) with pink field at x 5092, 5118
and 5130.

Round 7: no findings.

## Note (coordinator, from the handoffs of 2026-11-17/18)

From `tl6`: latch c's outputs reach `ras_o0_alt2` (through its inverter) and `tcw_c`.

## Corrections from `tl4` (coordinator, from the handoffs of 2026-11-18, second batch)

- `clk_lc`'s row y 2985 runs on west to the pad (4452,2985): the enable of `tl4`'s second latch.
- `tl5_w3245`'s row y 2900 ends on the pad (4648,2898) of `tl4`'s track x 4581 = `tl5_w3245`, the set
  input of `tl4`'s pair at y 4645-5000 (the probable join of this file's Not done is drawn).
- `tl3_e4243` (latch c's enable) is `tl3_e4243` = NOR(`rcs_mv`, `rst_ck`); the wire `tl5` called w2855 is `tl4_w3113`.
- `tl4_w4068`'s "other metal of the pad (4910,2767), not drawn west of the pad" is drawn, to the pad
  (4539,2768) and a poly column north (`tl4_w4068`). `tl5_w4937` and `rc_l3` go west on `tl4`'s bus
  lines 4 and 5.
- `c4l_l3` (NOT `tl4_w4243`); the wire `tl5` called w5500 = `tl4_w5068` (NOR(`tl4_w4545`,
  `tl4_w4850`)); the wire `tl5` called w5674 = `ck_out`; this file's bus line x 5717 is `rcs_mv`; the bus line x 5412 of tl5 = `bd1_n2`.
- The bus line x 5107 is `rcs_x1` (renamed 2026-11-19); `tl3_w3982` (bus line x 5063) comes from a pad (4583,5936)
  and a metal on west along y 5939; `rst_c`'s metal x 5189 / y 5982 turns south at x 4929 to a pad
  (4929,6323) and a row on west.
- Geometry only: RC's turned rail `M 5127,5912 x4967 w=60` and the port `vss M 4967,5912` give
  y 5882-5942; its top edge is y 5891. The comment at the row y 2930-2950 ("no metal over the row at
  x 4694-4947") is wrong from x 4732 east: the row is under `tl4`'s wide metal foot there, no contact.
- The wide metal band y 2180-2500 that RC's north end is on also feeds `tl4`'s RA, by the vertical
  metal x 4949-4995 (its east part, x 4967-4995, lies in this strip, undrawn) and the foot. Package
  `tlb` (queue).
- Re-read items R41 (`tl5_w4937`'s thin metal) and R42 (`tl5_inv`) apply here.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `rst_a` (the clear of four latches) is a buffered copy of the reset
  NOR(`lpstb_b`, `res_b`) (`rst_a`); `rcs_x1`'s driver is `lc1`'s gate 2 (`eof` run 2).
- This file's clear of latch c is also the 4-bit counter's pass-gate line `rst_c`; `tl3_w3982` is
  `tl3_w3982` (`tl3` run 11).
- R43: the south bus's pads T0, T3, T5 (y 5759-6108): the polys go on below them (`eof`).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The south bus line x 5412 (the row y 5761; "driver open") **is `bd1_n2`**, the output of `bd1`'s latch on R4's match: followed south by `eof`'s piece `n2n` (the middle row y 6996 of the left-centre diagonal bundle, the track x 6991, the track x 6775) and through the left bus field by `busl`'s piece `n2`.
- the wire `tl5` called w5936 (= `tl3_w3982`; "source open") is followed (`eof` runs 11-12, pieces `w5936`, `d3982`): it is latch C's data in `lc2` and is driven by the inverter U4 at (7575,8386), the last of three in series from latch D's lower node (`lc1_w7928`).

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Ports, `rc_l3` P (5355-5375,6350) out ("the strong inverter's output: from T3's south pad (5363,6108)"): the column runs on south to a bend (5367,6806) and by a diagonal and the row y 7041 to the left bus field's staircase bundle and the row y 14350 of the bottom-centre bus (`busl`, piece `gd`, 2026-11-20; no tap in 11,000 px; load open).

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- T5 / port `rc_eq_r7` ("latch a's data: from T5's south pad"): the wire's other end is `bw`'s pad (7031,7560): the net is the line from the poly band H1 above the mid-right array's counters (`busl`, piece `ha`; firm; the rename waits for a refresh).

## Run 3 (2026-11-29): the two inverters' load ties, read at their own places

Matt Godbolt, on Claude Fable 5.2, from 2026-11-29 07:45 -0600. Pieces `ia` (inverter 1, y 4786-4912) and `ib`
(inverter 2, y 4916-5042): for each, the tie of the load's plate to the node, an uncertain tab and box of the
cell `tl5_inv` until now (AMB-026). No transistor, no net, no connection changed (`tools/sameconn.py 7781f9f`:
connections identical, the package alone and every trace file).

### What it establishes

- **Traced, firm: each inverter's load plate is tied to its own node** by a buried-contact box below the east part
  of the plate's lower band, onto a tongue of the node's tail, which lies under thin metal W. Boxes
  `B 4996,4857:5027,4882` and `B 4996,4987:5027,5012`.
- **`ras_o0_alt2` = NOT `tl5_w4503` and `tl5_w4937` = NOT `tl4_w4068` are firm** (`tools/unsure.py --equations`:
  each was DEPENDS with no reading without the uncertain items). With them `sl0` = NOT `sl0_m_n` reads firm
  (without the uncertain items `ras_o0_alt2` had no driver, and the selector's term stayed in `sl0`'s equation).
  Whole trace: 1,030 of 1,464 equations firm (was 1,027).
- The cell `tl5_inv` keeps its uncertain tab and box: `bc3` and `lc2` place copies of it, and each copy's tie has
  to be read where it is (`bc3_w17605` = NOT `ck_out` stays marked). The firm items are drawn outside the cell at
  this file's two places, as `trace/tl1.txt` does for its cells.
- It is the mirror image of `tl1`'s inverter tie (`trace/tl1.txt`, box (2712-2748, 4291-4318), `tl1` run 9) and of
  `tl4`'s two (run 13). Here, as at `tl1`, the tail lies under a thin metal, so the clean shot is protected where
  the tail meets the box; at `tl4`'s two the tie is in the open.

### How it was read

Views `r3_inv1_a.png`, `r3_inv1_b.png` (4x, four shots), overlays `r3_ov_ia.png`, `r3_ov_ib.png` (5.5x, chip 2's
metal shot and the clean shot). At these zooms the junctions are blurred; they are read from numbers:
`tools/tl5_mat.py LAYERS CHAN X0 X1 XSTEP Y0 Y1 YSTEP` (new: a rectangle as a matrix of one channel, 3x3 means as
`tools/px.py`) and `tools/px.py`. Three numbers a / b / c below are red in chip 2's metal shot / chip 1's metal
shot / chip 2's stripped shot.

**`ia`** (`tl5_mat.py metal,metal1 r 4984 5056 3 4826 4894 3`; `tl5_mat.py acid1b r 5000 5054 2 4800 4894 3` and
`rg`; `tl5_mat.py acid r 4984 5056 3 4838 4892 3` and `rg`; `px.py row 4869 4986 5056 2 all`; `px.py row 4847 4986
5056 2 all`):

- **The plate and its lower band.** The plate's east edge is at x 5020-5026. One edge line crosses the plate at
  y 4832-4838 (41-107: the strip's lower edge under it); below it the lower band is orange, y 4841-4850
  (140-180 / 104-184 / 131-174). Its bottom edge is 3 px lower at x 5002-5017 (bright to y 4853) than west of
  x 4996: the band bulges down toward the box.
- **The box** hangs below the band's east part: a top band y 4856-4862 (26-57 / 27-65 / 30-82), a centre
  x 5004-5016, y 4865-4874 (chip 2 161-176/99-142/77-96, orange-tinted on its west side and plain on its east; chip
  1 137-147/108-133/50-57, red near green: poly on bare silicon, trap 24), a west outline x 4996-5000 (63-81,
  red-dark), an east outline x 5020-5024 (41-62 / 56-80 / 64-92), a bottom band y 4877-4880 (73-109 / 62-96 / 43-111).
- **Field west and south of it**: (4986,4869) is 156/140/77 in chip 2's metal shot, 152/159/99 (open field) in the
  clean shot, and red minus green is -30 to 5 in chip 2's stripped shot (x 4984-4993, y 4856-4886); south of the bottom
  band the ground is plain from y 4889 (135-165).
- **The tail** of the node runs south from the strip under thin metal W (x 5031-5045; the metal is bright,
  189-233, from y 4826 to y 4871 in both chips). The clean shot under W is tan (190-207, red over green by 17-48)
  from y 4812 to y 4872, dark at y 4878-4881 (the tail's bottom edge; W itself is dark there for 9 px in both
  metal shots) and pink from y 4884 (red over green by 60-77: field under metal). Its east edge is the dark line
  x 5048-5050 on the row y 4869 (79-83 in chip 2's metal shot).
- **The clean shot at W's west edge is where the tail meets the box.** (How far W's margin protected it west
  of the metal is not shown: the first draft of this line said "as far west as about x 5020", and review round 3
  pointed out that the rows beside the band are green from x 5028 west. The reading does not rest on it: the
  reviewer found the same patch on the entry side of a box with no metal near, at the pilot's box and at `bc3`'s
  copy of this cell.) On the rows beside the band (y 4836-4860) the columns x 5020-5028 are dark and green (red 53-133, green over
  red by up to 30): field between the band's end and the tail, whose west edge is at about x 5029. **On the box's
  rows (y 4863-4875) the same columns are tan to salmon (146-182, red over green by 25-48 at x 5022-5026) with
  only a dip at x 5028-5030 (147-162, red over green by 3-13) and no dark line**: the tail's diffusion runs west
  into the box (a tongue, y 4864-4876, with its own dark top line at y 4857-4860 and bottom line at y 4878-4881).
  The control is the rows above it in the same columns under the same margin.
- **Chip 2's stripped shot agrees**: the band's east edge line (25-42 at x 5023-5026, y 4841-4856) fades on the
  box's rows (63-114 at x 5023-5026, y 4862-4874). (Its red minus green is positive under W's ghost on every row,
  field or not, and decides nothing there: trap 40.)
- **Both metal shots show a line on the box's east side** on the centre's rows (x 5022-5024: 37-42 / 50-67), under
  W's own west edge. The side of a box through which its diffusion certainly enters carries a line too: this
  inverter's own node box (`B 5161,4794:5205,4830`, the node from the west; `tl5_mat.py metal,metal1 r 5128 5214 3
  4790 4836 3`) reads 62-93 / 49-90 at x 5164-5173 between the node (133-164) and the centre (143-164), and
  `tl4`'s two controls 45-51 / 28-37. So the line does not speak against the entry; what shows it is the clean
  shot under W's margin.
- Drawn (outside the cell): the tail `D 5030,4826:5047,4880` (the cell has it at x 5024-5044; its edges are at
  x ~5029 and x ~5048), the tongue `D 5012,4864:5034,4877`, the band's poly down into the box
  `P 5000,4848:5019,4875`, and `B 4996,4857:5027,4882`.

**`ib`** (`tl5_mat.py metal,metal1 r 4984 5056 3 4956 5024 3`; `tl5_mat.py acid1b r 5000 5054 2 4960 5024 3` and
`rg`): `ia` moved by 0,130, number for number. The edge line across the plate y 4962-4968, the lower band
y 4971-4980 (to y 4983 at x 5002-5017), the top band y 4986-4992 (28-64 / 27-54), the centre x 5002-5017,
y 4995-5004 (115-181 / 80-151), the west outline x 4996-4999 (47-84), the east outline x 5020-5023 (33-69 /
41-64), the bottom band y 5007-5010. Clean shot: under W tan from y 4960 to y 5002, dark at y 5008-5011, pink from
y 5014; on the rows y 4972-4987 the columns x 5014-5028 are dark and green (field), on the box's rows y 4993-5005
they are salmon at x 5022-5026 (157-188, red over green by 37-57) with a dip at x 5028-5030 (145-163) and no dark
line. W is dim for about 8 px at y 4989-4995 in chip 2's metal shot only (116-169; chip 1 195-239). Drawn:
`D 5030,4956:5047,5010`, `D 5012,4994:5034,5007`, `P 5000,4978:5019,5005`, `B 4996,4987:5027,5012`.

**Not seen at either tie**: poly through the box's top band, between the plate's lower band and the centre (10 px
of dark; the standing of every buried contact in these photos); how far west the tongue's diffusion runs inside
the box (W's margin ends at about x 5020; the tongue is drawn to x 5012, under the centre). **Believed** from
that: each box is the buried contact of its plate onto its node's tail. Nothing else is in reach of either box
(field west and south), and without the tie the plate would hang.

### Ambiguities (run 3)

6. The salmon patch at x 5022-5026 on the box's rows in the clean shot (red over green by 25-57) is read as the
   plate's poly on the contact, seen where W's margin protected it; it could also be diffusion alone, a little
   redder at the margin's end. Either way no field lies between the tail and the box there.
7. Thin metal W over the two tails: bright in both chips but for 9 px over each tail's bottom edge, and at `ib`
   for 8 px at y 4989-4995 in chip 2 only. Not a contact (no pad, no hole: the clean shot is tan there). W as a
   whole is the next piece's (R41).

8. The clean shot under W is redder for 25 px beside the plate's lower band than above or below it
   (`px.py col 5036 4806 4884 6 acid1b,metal,metal1`: 202-203/156-163 at y 4842-4860 against 197-201/170-179 at
   y 4818-4830 and 206/177 at y 4866), and `tools/railprof.py 5033 5043` calls y 4845-4859 (and y 4973-4990 at
   `ib`) "poly over field" (review round 3; it says the same at every load along W). Read as the tail's diffusion,
   not a poly across it: W is bright without a bar across it on those rows in both metal shots (188-235), the
   band ends at x 5021 with dark green ground to x 5028, and east of W the ground is field to the gate's rounded
   end at x 5073 (`px.py row 4850 5044 5080 4 all`: clean shot dark green at x 5048-5072, chip 2's metal shot plain
   at x 5060-5064). A poly there would have to be an island under W.

### Left open at the end of run 3

- The six load ties of the three latches (`tl1_ua` / `tl1_ub` mirrored: boxes expected at about (5037-5060,
  3503-3525), (5048-5071, 3622-3642) for latch a, and 477 and 954 px south for b and c): **done in run 4**
  (below). The top inverter's tie
  (four `?` items at (4995-5056, 3041-3080)) and its load's width (`?D 4960,3072:5001,3138`).
- The NOR's tie (`B 5034,3285:5058,3310`) was drawn firm "as in the master" in the first round of work and has not
  been read at its own place (re-read item R32(c)).
- Thin metal W over the tie boxes and tails (R41): to be cut with `tools/tl3_thin.py` and the stretches of 14 px
  and more drawn `?M`.
- R39, R42, R43, R46 for this strip; the earlier Not done list above.

## Run 4 (2026-11-29): the six load ties of the three latches, read at their own places

Matt Godbolt, on Claude Fable 5.2, from 2026-11-29 08:50 -0600. Pieces, named as in `tl1`'s run 9: `tua` (the tie
of the three-input gate's load, cell `tl1_ua`'s copy) and `tub` (the tie of the lower gate's load, cell
`tl1_ub`'s copy), each at latches a, b and c (b is a moved 477 px south, c 954 px). Uncertain items of the cells
until now (AMB-026). No transistor, no net, no connection changed (`tools/sameconn.py 80432ed`: connections
identical, the package alone and every trace file).

### What it establishes

- **Traced, firm: in each latch the plate of each of the two loads is tied to its own gate's node** by a
  buried-contact box at the end of the plate's top bar. Upper boxes `B 5038,3502:5058,3524` (a),
  `B 5038,3979:5058,4001` (b), `B 5038,4456:5058,4478` (c); lower boxes `B 5038,3622:5070,3647` (a),
  `B 5038,4099:5070,4124` (b), `B 5038,4576:5070,4601` (c) (drawn to the ring after review round 4; x 5048-5069,
  y 3622-3641 and so on before).
- **The six latch equations are firm** (`tools/unsure.py --equations`; each was DEPENDS with no reading without
  the uncertain items): `tl5_w3550`, `tl5_w3680` (latch a), `tl5_w4027`, `tl5_w4160` (latch b), `tl5_w4503`,
  `tcw_c` (latch c). Whole trace: 1,038 of 1,464 equations firm (was 1,032).
- The cells `tl1_ua` and `tl1_ub` keep their uncertain items: `tl3`, `tl4`, `lc1`, `lc2` and `bc2` place copies of
  them, and each copy's tie has to be read where it is. The firm items are drawn outside the cells at this file's
  three places, as `trace/tl1.txt` (run 9) and `trace/tl4.txt` (run 14) do; they lie on the cells' uncertain
  items and join the same two nets.
- They are the mirror image of `tl1`'s six (its run 9). One thing differs: thin metal W lies 10 px further west
  here than the mirror of `tl1`'s W gives (x 5031-5045 against 5039-5058; the metal layer is shifted against the
  mirrored cell, re-read item R34). So the upper box is half under W (all of it inside W's protected margin in
  the clean shot, like `tl1`'s), and the lower box lies wholly east of W, with only its west 5 px inside the
  margin, where at `tl1` W covers that box's inner half.

### How it was read

Views: `r4_a_both.png` (3.6x, four shots, latch a: too blurred to decide anything), `r4_mos_clean.png` (4.2x, the
clean shot at a, b, c side by side: the three alike; each upper box is a heavy arch, closed north, west and east
and open south onto the strip), overlay `r4_ov_a.png` (6x, chip 2's metal shot and the clean shot). The junctions
are read from numbers: `tools/tl5_mat.py` and `tools/px.py`. Numbers are red unless three are given (red / green /
blue); "clean" is chip 1's clean shot, "stripped" chip 2's stripped shot.

**`tua`** at latch a (`tl5_mat.py acid1b,acid r 5016 5078 2 3478 3548 3` and `rg`; `tl5_mat.py metal,metal1 r 5016
5078 3 3466 3550 3`; `tl5_mat.py acid1b,acid r 5018 5070 2 3518 3542 2`; `px.py row 3494 5004 5036 2 all`; `px.py
row 3484 5014 5092 3 all`, `row 3516`):

- **The plate's top bar** (y 3489-3499) is one poly from the plate to the box: orange in the open at x 5012-5022
  in both metal shots (chip 2 130-152/74-120/42-58, chip 1 118-158/57-87/32-45; dark red-brown there in the clean
  shot), W's west edge line at x 5026-5028, and salmon under W in the clean shot from x 5024 to x 5054 (205-229).
- **The box** hangs below the bar's east end: a top band y 3501-3509 (clean 42-108, stripped 24-93), an interior
  x 5044-5054, y 3511-3520 (clean 120-207, salmon on its upper rows, red over green by 37-66, and tan lower, 10-44;
  no green hole; stripped 113-175), a west outline x 5038-5040 (clean 70-83) and an east outline x 5058-5064
  (clean 34-76).
- **Its south side is a ring's**, as at `tl4`'s `la`: line 1 at y 3524, a band y 3528-3534 (clean 154-205,
  stripped 128-199), line 2 at y 3536-3538, and the node's strip, tan, from y 3540.
- **What shows the entry.** (a) Line 1 is at the level of the node's top edge: beside the box that edge is a
  heavy line at y 3524-3528 (clean 39-105 at x 5020-5034 and 30-60 at x 5062-5068; stripped 30-49), and under the
  box (x 5044-5056) the same rows are only a saddle (clean 113-137; stripped 60-97 at x 5038-5048). (b) In the clean shot, where
  all of the box is under W or its margin, that saddle is lighter than the box's west side (61-83), which faces
  field, and than its top band. (c) Line 2 exists only under the box: x 5036-5054 (clean 141-158, stripped 58-110);
  at x 5024-5032 the same rows are plain strip (clean 172-203; stripped 147-164 at x 5028-5032, with no dip against
  the rows above and below). So the ring's south part lies
  12 px inside the node's strip, and the interior, the band and the strip are one diffusion with two saddles
  across it. This is `tl4`'s `la` (its run 14, review round 15) and `tl1`'s `tua`, feature for feature.
- **Nothing else touches the box.** West of it a pocket x 5024-5034, y 3505-3520, between the plate, the bar and
  the strip: clean 136-170 grey, stripped 88-143 with red minus green -15 to 18: field. East of it open field
  (green in the clean shot at x 5056-5072 above the node, `r4_mos_clean.png`).
- **Latches b and c** (`tl5_mat.py acid1b,acid r 5018 5070 2 3995 4019 2` and `4472 4496`; `px.py col 5027`, `5046`,
  `5064` over y 3976-4024 and y 4453-4501; `px.py row 3971` and `row 4448`): the same 477 and 954 px south. Line 1
  at y 4001 / y 4478: clean 115-137 / 124-146 under the box against 46-100 / 37-107 on the west flank; stripped
  54-76 / 60-72 against 27-53 / 28-49. Line 2 at y 4013-4015 / y 4490-4492 under the box only (clean 137-166 /
  134-168; at x 5024-5032 171-213 / 171-211). West outline 65-71 / 61-70. The bar orange in the open at
  x 5012-5022 in both metal shots at both.
- Drawn at each: the bar's east end down into the box (`P 5042,3489:5055,3520`), the tail from the node's strip
  up into the box (`D 5041,3510:5055,3534`), and `B 5038,3502:5058,3524`.

**`tub`** at latch a (`tl5_mat.py all r 5028 5084 3 3594 3664 3`, and `rg` for the two stripped shots; `px.py col
5061 3588 3666 3 all`; `px.py row 3630 5026 5084 2 all`; `px.py row 3657 5040 5084 3 all`):

- **The plate's top bar** (y 3594-3612) runs east under W (salmon in the clean shot, 183-233, to x 5052) and 20 px
  on in the open, where it is orange in both metal shots (down x 5061: chip 2 129-147/107-127/45-62, chip 1
  121-144/81-93/35-50, against blue 72-91 on plain ground); its east end is at about x 5066. (Chip 2's stripped
  shot reads 115-145/83-122/37-65 there, but it is red over green by 47-76 on plain ground at (5054-5060, 3474)
  too, a fringe east of W's ghost: `px.py row 3474 5046 5072 2 acid,metal`, review round 4. It is not evidence for
  the bar or the tab.)
- **That part goes on south into the box as the tab.** Down x 5061: the bar to y 3612; 10 px of dark, y 3615-3624
  (30-74 / 36-65 / 46-82 in chip 2's metal shot, chip 1's and the stripped shot); **poly on bare silicon at
  y 3627-3636** (chip 2 102-140/97-131/56-73, plain where the bar is orange; chip 1 111-144/75-138/33-74, red equal
  to green at y 3630-3636; stripped 91-137/83-116); 10 px of dark again, y 3639-3648 (72-95 / 65-112 / 58-76); and
  from y 3651 field (chip 2 152-163/135-146/81-91, stripped red minus green 11-19). Two dark bands of 10 px with a
  plain centre are what a poly ending in a buried-contact box looks like (trap 24); nothing goes on south (re-read
  item R32(d)).
- **The box**: its centre is x 5048-5069, y 3622-3641 and its ring is wider, x 5037-5072, y 3618-3648 (below): the centre under the tab x 5054-5062 (chip 2 124-165 on row y 3630), an
  east outline x 5066-5072 (37-64), and an interior west of the tab, x 5052-5055, which is the part inside W's
  protected margin.
- **What shows the entry: in the clean shot only a saddle lies between that interior and the node's strip under
  W.** Row y 3630: the strip tan at x 5040-5044 (178-192), a saddle at x 5046-5050 (125-147, lowest 125 at
  x 5048), the interior at x 5052-5054 (165-170), then open ground, dark, from x 5058. In the same shot and inside
  the same margin the box's sides that do not face the node are heavy: the top band y 3618-3621 reads 50-73, the
  south line y 3639-3642 at x 5052-5055 32-85. On the bar's rows (y 3597-3606) the same columns have no dip
  (212-229), so the saddle is not W's. It is 4 px wide, where two diffusions with field between would show 15 px
  of dark or more. `tl1`'s `tub` reads 114-142 at the same place.
- **Chip 2's two shots cannot show that side**: W's east edge line (in the stripped shot the edge of its ghost)
  lies on x 5046-5052 on every row, the bar's included (metal shot 61-73 on the bar's rows and 56-74 on the
  centre's; stripped shot 73-84 on the bar's rows, 53-76 on the centre's, 67-71 south of the box).
- **Nothing else touches the box.** East: 8 px between its outline and the VSS box under RC, under RC's margin,
  pinkish in the clean shot (183/140/119, 170/122/117: blue equal to green, field under metal; tan has blue well
  under green), red minus green -13 to 25 in the stripped shot. South: plain ground on row y 3657 at x 5058-5070
  (chip 2 137-161/115-139/72-86; stripped green over red; clean greenish).
- **Latches b and c** (`px.py col 5061 4068 4137 3 metal,metal1,acid`, `px.py row 4107 5028 5082 2 acid1b,metal`,
  `px.py row 4134 5052 5076 3 all`; c: `col 5061 4545 4614`, `row 4584`, `row 4611`): the tab's two dark bands at
  y 4092-4101 and y 4116-4125 / y 4569-4578 and y 4593-4602 with a plain centre between (chip 2
  124-148/122-140/64-73 / 128-149/129-139/64-76) and field below; on the centre's row the strip 184-200 / 168-188,
  the saddle 128-157 / 118-147, the interior 171-173 / 167-174; plain ground south of each.
- **The ring** (review round 4; `tl5_mat.py acid1b r 5028 5056 2 3636 3654 2`): the saddle down x 5036-5038
  (152-158 on y 3636-3642) turns east in a rounded corner at (5037-5046, 3644-3648) and runs along y 3644-3648
  (143-158 against 199-206 beside and below it) to the heavy south line under the centre; b and c the same
  (143-155 on rows y 4123 and y 4600). W is dim over x 5038-5046 on those rows in both metal shots (73-93 / 91-112
  against 167-173 / 150-172 at x 5032-5034). So the box's ring takes in the part of the node's strip that lies
  under W, and the saddle at x 5046-5050 is an inner line of a ring lying on the strip: the counterpart of line 1
  and line 2 at the upper box.
- Drawn at each: the tab (`P 5054,3603:5066,3638`), the node's strip widened east into the box (`D 5042,3626:
  5064,3638`), and `B 5038,3622:5070,3647`.

**Not seen at any of the six**: poly through the box's own top band (10 px of dark between the bar and the
centre: the standing of every buried contact in these photos); at `tub`, the entry in a second chip (chip 2's
shots have W's edge on it; the reading rests on chip 1's clean shot and on `tl1`'s and `tl4`'s copies of the same
tie). **Believed** from that: each box is the buried contact of its plate's bar onto its node. Without a tie the
plate would hang and the latch's cross-coupling, which runs over the two plates, would be cut; nothing else is in
reach of any of the boxes.

### Ambiguities (run 4)

9. **Thin metal W over the three upper boxes** is dark for 36 px in both metal shots (y 3502-3538 at a; `tl5_mat.py
   metal,metal1 r 5016 5078 3 3466 3550 3`), with a bright patch at its east edge in chip 2 only: (5040-5046,
   3514-3520) 83-145 at a, (5043, 3991-4000) 116-154 at b, (5043, 4468-4477) 132-212 at c, where chip 1 reads
   44-76, 37-43, 41-68 (`px.py col 5038 3955 4024 3 metal,metal1`, `col 5043`, and the same over y 4432-4501). Not a contact: W keeps its width, and the clean
   shot under it is salmon and tan with no green hole (trap 26). Whether W is one metal across the stretch is
   R41's question (Not done). A contact of W here would put `tl5_w4937` on a latch node.
10. At `tub` the tab's west edge and the interior west of it (x 5052-5055) are 3-4 px apart at most; which part of
    the box's centre the poly covers is not read (as at `tl1` and `tl4`). Either way the same poly meets the same
    node.
11. A second saddle runs down the node's strip under W at x 5034-5038 on the lower box's rows (clean 148-170
    between 193-202 and 178-192; W is bright at x 5031-5035 and dark at x 5037-5046 there in both metal shots: a
    lengthwise edge under W). `tl1`'s master has it at the mirrored place ("a second saddle down x 2703"). Review
    round 4 read it as the west side of the box's ring, which turns east along y 3644-3648 ("How it was read",
    the ring); it lies inside the node's own diffusion and joins or cuts nothing drawn.
12. A dark ring in the clean shot at (5061-5068, 3468-3484), in the gap between W and RC, and the same at b and c
    (review round 4): plain ground in both metal shots (`px.py row 3474 5046 5072 2 acid,metal`: chip 2
    158-165/118-141/73-80). A gap mark (trap 2); nothing drawn.

### Left open at the end of run 4

- The top inverter's tie (four `?` items at (4995-5056, 3041-3080)) and its load's width (`?D 4960,3072:5001,3138`):
  **done in run 5** (below).
- The NOR's tie (`B 5034,3285:5058,3310`), drawn firm "as in the master" in the first round of work and not yet
  read at its own place (re-read item R32(c)): **done in run 5** (below).
- Thin metal W over the tie boxes and tails (R41): to be cut with `tools/tl3_thin.py` and the stretches of 14 px
  and more drawn `?M` (Ambiguity 9 above gives the three upper boxes' stretches).
- R39, R42, R43, R46 for this strip (R46: the bands between the gate rows in the gap between W and RC, x 5046-5080);
  the earlier Not done list above.

## Run 5 (2026-11-29): the NOR's tie and the top inverter's tie and load width, read at their own places

Matt Godbolt, on Claude Fable 5.2, from 2026-11-29 11:58 -0600. Pieces `nt` (the tie of the NOR's load,
y 3262-3314: drawn firm "as in the master" in the first round, re-read item R32(c)) and `ti` (the top inverter's
load: its tie, four uncertain items until now, and its width, an uncertain widening; AMB-026). No transistor, no
net, no connection changed (`tools/sameconn.py 7ef1f8b`: connections identical, the package alone and every trace
file).

### What it establishes

- **Traced, firm: the top inverter's load plate is tied to its own node** by a buried-contact box under thin
  metal W, below the east end of the bar that runs east from the plate's top, on the north side of the node's
  strip: `B 5033,3054:5054,3077`. So **`rc_l3` = NOT `tl4_w3113` is firm** (`tools/unsure.py --equations`: it
  was DEPENDS with no reading without the uncertain items). Whole trace: 1,047 of 1,464 equations firm (was
  1,046); 1,193 uncertain items (was 1,198).
- **Traced, firm: that load is the full height of the plate's lower part**, W/L about 64/35 (extracted 72/31 with the plate drawn to its south end, review round 5): the
  diffusion is as tall east of the plate as under it. A strong load, as the first round believed.
- **The NOR's tie stands as drawn**: read at its own place, it is a box on the foot of a tail of the node, with
  the plate's tab coming onto it from the west. `tl5_w3245` = NOR(`tl5_w3550`, `tl5_w4160`) was firm and stays so,
  now on a reading and not on the master's. Two rectangles of the node's diffusion are moved by 3 px and
  narrowed (geometry only).
- With this **every load tie of the strip has been read at its own place** (runs 3-5: two inverters, six of the
  latches, the NOR, the top inverter), and `trace/tl5.txt` has no uncertain item of its own left (the cell
  `tl5_inv` keeps its tab and box for `bc3`'s and `lc2`'s copies).
- The two ties have firm copies in other packages, which were the controls: the NOR's load is `tl3`'s
  `tl3_enor` (its copies e3 and e5: `tools/findcell.py 4962 3214 5066 3320`, clean shot, 0.96 at -1084,998 and
  0.95 at -1084,1822, not mirrored; read there in its run 18) and `tla`'s five loads east of its rail R2 (0.94-0.95
  at -2124 and y -130, 43, 1345, 1518, 1952); the hits are in `cache/scratch/tl5/r5_findcell_nor.txt`. The top
  inverter's tie is the mirror image of `tla`'s top unit's (`B 2685,3052:2710,3076`, firm since its run 8, at the
  same y) and `tl4`'s strong inverter's turned by 180 degrees (its run 16, piece `si`, whose notes name this
  one as the third copy).

### How it was read

Views `r5_nt_4.png` (6x) and `r5_ti_4.png` (5.4x), each four shots: too blurred to decide a junction; overlays
`r5_ov_nt.png` (6x) and `r5_ov_ti.png` (5.5x), chip 2's metal shot and the clean shot. The junctions are read
from numbers, `tools/tl5_mat.py` and `tools/px.py`. Numbers are red unless three are given (red / green / blue);
"clean" is chip 1's clean shot, "stripped" chip 2's stripped shot; W is thin metal W, x 5031-5045, and the
clean shot is protected under it and its margin, x 5022-5052.

**`nt`** (`tl5_mat.py acid1b r 5004 5074 2 3230 3324 3` and `rg`; `tl5_mat.py metal,metal1,acid r 5004 5074 2 3260
3320 3`; `px.py row 3299 5002 5062 2 all`; `px.py col 5044 3256 3324 2 all`; `px.py row 3276 5014 5052 2 all`;
`px.py col 5026 3266 3318 2 all`; `px.py row 3299 5054 5092 3 all`; `px.py col 5066 3262 3350 4 all`):

- **The node's diffusion under W** is wide beside the plate: tan in the clean shot (186-212, red over green by
  17-48) over x 5022-5052, y 3242-3262, with no line at the plate's east edge x 5020 on those rows; its bottom
  edge west of x 5034 is the dark of y 3266-3272. East of x 5054 only the strip y 3241-3255 goes on to RC.
- **The tail** runs south from the east part: x 5038-5052, tan (167-204, red over green by 17-36), west edge line
  x 5034-5036 (62-99), east edge x 5054-5058 (22-65).
- **The pocket** (5022-5032, 3272-3287) between the wide part, the plate, the tab and the tail is field: in the
  clean shot greenish at x 5022-5026 (124-154/125-165/82-104) and pink at x 5028-5032, under W's west part
  (140-166/108-138/97-115); plain and dark in both metal shots (chip 1 53-76/44-61, chip 2 33-39/17-26), red about
  equal to green in the stripped shot (72-97/61-89).
- **The box lies on the tail's foot.** Down x 5044 in the clean shot: the tail 187-201 to y 3278; a first line at
  y 3280-3284 (163-173); a band y 3285-3288 (183); a second line at y 3290-3292 (138-144); the centre y 3294-3306
  (181-211); the bottom band y 3308-3314 (50-63); pink field under W from y 3320. In the stripped shot: the tail
  167-180/158-172, the first line 87, the band 156, the second line 60-106 (49-62 on the row y 3293), the centre
  102-156/86-113/73-90, the bottom band 42-52. Both metal shots show W dark as one bar over y 3282-3290 (chip 2
  34-75, chip 1 38-79), bright over the centre (154-189 and 168-193: a bright centre over a box, trap 26, not a
  contact: W keeps its width and the clean shot has no hole), dark again over y 3308-3318.
- **What shows the entry.** In the clean shot the two lines across the tail are light: 0.8 and 0.68 of the centre,
  where the box's bottom band, which faces field, is 0.27. `tl3`'s copies read 0.70 and 0.61 against 0.17-0.19
  (its run 18, the same place of the same build under a thin metal). They are a ring's two lines lying on the
  tail, as line 1 and line 2 at the latches' upper boxes (run 4). The stripped shot's second line is heavier than
  that (49-62 on its darkest row, the bottom band 42-52): the entry rests on the clean shot and on `tl3`'s copies.
- **The centre is redder than the tail** in the stripped shot (red over green by 16-45 against 2-12 under the
  same ghost of W) and in the clean shot (37-51 at x 5040-5044 against 30-36): the poly on the contact.
- **The tab** is one poly from the plate to the box's west line, y 3292-3307. Down x 5026, in the open between
  the plate and W: the clean shot 156-173/131-145/93-103 on y 3294-3306 between the pocket's green and a dark of
  117-130 at y 3308-3312; chip 1's metal shot orange, 85-115/53-63/20-32, against 51-60/30-35 above and 44/39
  below; chip 2's metal shot 65-75/45-60/10-20 against 33-39/17-26; the stripped shot dark red, 58-74/11-38/20-28.
  On the tab's rows the plate's east edge line is absent in both metal shots (chip 2 120-138 at x 5022, chip 1
  127-143 at x 5020-5022, where the pocket's rows read 40-44 and 66-76), and chip 1's metal shot is orange from
  x 5002 to x 5036 (130-158/67-91/35-51, one dip to 91/38/8 at x 5028).
- **The box's west line**, between the tab and the centre, is 6 px wide with a minimum of 80-82 in the clean shot
  (x 5036, y 3296-3305): 0.40 of the centre, where the tail's own west edge on the band's rows reads 49-61 (0.27).
  `tl3`'s copies: 0.45 and 0.33-0.5 against 0.2.
- **Nothing else touches the box**: the pocket north of the tab; south of the tab grey ground
  (clean 117-146, red over green by 4-15, at x 5026, y 3310-3318); east plain ground down x 5066 from y 3266 to
  y 3346 in all four shots (chip 2 150-163/129-149/67-86, chip 1 140-150/117-128/72-79, stripped red about equal to
  green), to RC's west edge at x 5078-5081: no poly goes on from the box (R32(d)).
- Drawn: the box and the tab as they were (`B 5034,3285:5058,3310`, `P 5012,3288:5052,3310`); the tail moved 3 px
  east (`D 5037,3262:5053,3308`, was x 5034-5050) and the wide part cut back to what is seen (`D 5028,3241:5054,3266`,
  was `5028,3244:5066,3266`: it ran 12 px too far east below the strip).

**`ti`** (`tl5_mat.py acid1b r 5014 5068 2 3034 3100 2` and `rg`; `tl5_mat.py metal,metal1,acid r 5014 5068 2 3036
3100 2`; `px.py row 3069 5012 5064 2 all`; `px.py col 5042 3036 3100 2 all`; `px.py row 3115 4950 5062 3 all`;
`px.py col 5009 3030 3150 3 all`; `px.py row 3085 4994 5028 2 all`, `row 3104`, `row 3127`; `px.py col 5006 3072
3146 4 metal,metal1,acid`; `px.py row 3050 4956 5030 4 metal,metal1,acid`; `px.py col 4981 3034 3084 3
metal,metal1,acid`). Three numbers a / b / c are red in chip 2's metal shot / chip 1's metal shot / the stripped
shot; a fourth is the clean shot.

- **The bar is the plate's own poly.** Along y 3050 the three shots are orange without a line from x 4964 to
  x 5016 (chip 2 148-172/93-124/42-69, chip 1 130-152/63-93/30-55; the stripped shot 155-175/112-141/56-77 from x 4968
  to x 5012): no edge at the
  plate's east side x 4999. In the open the bar is y 3041-3059 (orange y 3045-3057 down x 5009, its edges at y 3040
  and y 3060); under W the clean shot has it salmon, 195-230, over y 3043-3050 from x 5024 to its east end at
  about x 5052.
- **Field between the bar and the diffusion west of the box**: green in the clean shot at x 5022-5030, y 3060-3072
  (83-127, green over red by 12-45), plain in chip 2's metal shot at (5018-5024, 3066-3074) (121-135/110-146).
- **The box** hangs below the bar's east end, under W. Down x 5042: the top band y 3052-3058 reads 37-58 / 37-90 /
  54-66 / 76-106; the centre y 3062-3072 131-176 / 100-175 / 135-202 / 155-197; **one line on the strip's side**,
  y 3074-3078, with its minimum at 79 / 99 / 90 / 136; and the node's strip from y 3080, 159-162 / 120-130 /
  176-196 / 194-203. Side lines in the clean shot: west x 5032-5036 (69-90), east x 5054-5060 (37-64).
- **What shows the entry.** (a) Between the centre and the strip there is one narrow line, and in every shot it
  is the lightest of the box's four sides: 0.47 / 0.58 / 0.45 / 0.70 of the centre against 0.22 / 0.22 / 0.27 /
  0.39 for the top band. (b) In the clean shot the strip's own top edge beside the box is heavy, 73-75 on the
  west flank (x 5026-5028, y 3076) and 34-57 on the east flank (x 5056-5060, y 3070-3074), and under the box
  (x 5040-5050) the same rows read 120-147: the edge line is not there. (c) `tla`'s copy, firm, reads the same
  number for number in the clean shot (top band 81-109, centre 175-201, one saddle 135-139, strip 171-201) and in
  the stripped shot (saddle 99; here 90), as `tl4`'s notes give them (its run 16).
- **The centre's west part is the poly**: redder in the stripped shot (197/133/101 and 201/157/113 at x 5040-5042
  against 164/170/110 and 127/151/97 at x 5046-5048 on the row y 3069) and in the clean shot (175/127/84 against
  200/174/132).
- **Nothing else touches the box**: the field west of it; east of its east line plain ground from x 5062
  (chip 2 112-165 on y 3052-3066).
- **The load's width.** East of the plate lies a plain strip, x 5001-5013, from y 3074 to y 3136, between the
  plate's east edge line (x 4998) and a heavy outline at x 5014-5018, with field east of that (x 5020-5025: chip 2
  94-131/89-126, chip 1 113-136/91-125, red about equal to green; olive-green in the clean shot). Down its centre
  line x 5006 each shot reads the same from y 3076 to y 3132, the rows of the node's strip (y 3077-3095) included,
  with no line across: 167-178/131-139/81-93, 153-179/108-124/77-90, 163-174/127-142/94-106 (the stripped shot red
  over green by 23-40: diffusion; blue over 80 in chip 2's metal shot and green over 105 in chip 1's, where the
  bar's poly reads blue 52-69 and green 63-74). Its bottom edge is y 3136-3142, with the plate's. At y 3085 the
  diffusion is wide to the east (the node's strip going on to RC); below y 3096 it is this strip only. The west
  side is `tl4`'s VCC box (4905-4965, 3068-3148), tan under RB at y 3115. One edge line crosses the plate
  (y 3067-3073 down x 4981), none lower. So the channel is the plate's width over y 3072-3136. The plate runs
  on 10 px south of the diffusion's bottom edge, to y ~3150 (review round 5).
  The first round read "field below y 3090" at x 5010: that column is on the strip's east flank, where red minus
  green falls to zero in the stripped shot (a narrow feature is classed on its centre line: trap 28).
- Drawn: `D 4960,3072:5014,3136` (was the uncertain `4960,3072:5001,3138`), the bar `P 4995,3041:5056,3053` and its
  full height west of the box `P 4995,3041:5037,3059`, the poly down into the box `P 5036,3050:5050,3072`, the strip
  up into it `D 5035,3062:5052,3080`, and `B 5033,3054:5054,3077`.

**Not seen at either tie**: poly through the band on the box's poly side (`nt`: the west line, 6 px; `ti`: the top
band, 10 px): the standing of every buried contact in these photos. At `nt` also: the entry in a second chip (W
is one dark bar over the ring's two lines in both metal shots, and the stripped shot's second line is heavy; it
rests on the clean shot and on `tl3`'s two copies). **Believed** from that: each box is the buried contact of its
plate onto its node. Without a tie the plate would hang, and nothing else is in reach of either box.

### Ambiguities (run 5)

13. **Thin metal W over the two boxes.** Over the NOR's it is dark for 9 px at y 3282-3290 and for about 11 px at
    y 3308-3318 in both metal shots, bright between; from y 3269 to y 3281 its west half is dark in chip 2 (55-95
    at x 5030-5036, the tail's west edge under it) where chip 1 has 111-145. Over the top inverter's it is dark
    at y 3052-3060 and y 3076-3080. No pad, no widening, no hole in the clean shot at either: not a contact (a
    contact of W would put `tl5_w4937` on the node). Whether W is one metal across them is R41's question.
14. At `nt` the stripped shot's second ring line (49-62 on the row y 3293) is nearly as heavy as the box's bottom
    band (42-52), where the clean shot has it light (138-144 against 50-63). Read as a ring line on the tail (the
    clean shot, `tl3`'s copies, and nothing else for the tail to end on); if it were the tail's end, the tail
    would stop 3 px short of the box and the NOR's load plate would hang.
15. At `ti` the box's west line is at x 5032-5036 in the clean shot and a line at x 5026-5028 with a shelf at
    x 5030-5036 (y 3066-3074: 85-139 / 78-121 / 70-107) in the three other shots: W's west edge lies there. Field
    lies west of either. The frame is drawn from x 5033.

16. Under W the lower half of the top inverter's node strip (y 3087-3095) is neutral in both stripped shots
    (150/150/104; review round 5), where its upper half is tan; `tla`'s copy the same. Read as the strip seen
    under a thin metal (trap 36): no pad, no hole, W 14 px wide there. For R41's pass over W.

### Left open at the end of run 5

- Thin metal W over the tie boxes and tails (R41): to be cut with `tools/tl3_thin.py` and the stretches of 14 px
  and more drawn `?M` (Ambiguities 9 and 13 give the stretches at five of the boxes). **Done in run 6**: read at
  each stretch instead and left plain metal ("Run 6").
- R39, R42, R43, R46 for this strip (R46: the bands between the gate rows in the gap between W and RC, x 5046-5080);
  the earlier Not done list above.

## Run 6 (2026-11-30): thin metal W across its dark stretches, read at their own places (piece `w`; re-read item R41)

2026-11-30 10:54 -0600, Matt Godbolt, on Claude Fable 5.2. A re-read: no geometry, no net and no connection changed (one
comment in `trace/tl5.txt`). New tool: `tools/tl5_r6_w.py` (the loop over the stretches).

### What it establishes

**Thin metal W (`tl5_w4937`, x 5031-5045) is one metal from its pad (5038,2685) to its pad (5038,5237), with no
contact on the way** (as drawn since the first round: `M 5038,2673 y5249 w=12`). At each of the 22 places where
neither metal shot shows the metal's bright body for 12 px or more, the metal's own edge lines run on across the
rows, or (at the three latch-top boxes, which are as wide as W) chip 1's clean shot has the protected colour over the
box where copies with no metal are dark; none has a pad or a hole. So W stays plain metal and `tl5_w4937` = NOT
`tl4_w4068` reaches the row y 2685 on firm geometry (with it `rcs_bc3460`'s third input, `notes/blocks/tl3.md`).
R41 asked for these stretches to be drawn `?M`; they are read instead by the method `eof` runs 82-83 used on the
first cluster's thin metals (`notes/blocks/eof.md`, "Run 83", pieces `w`), which trap 27 of the guide does not have
yet.

### How it was read

**The stretches.** `tools/tl3_thin.py 5029 5047 2670 5252 --thr 190 --min 12` (the brightest sample across the
width, both metal shots dark) gives 24 stretches; the first and the last are W's two pads. The other 22 are the
list in `tools/tl5_r6_w.py`. R41's fourteen (14 px and more at `--thr 176`) are all among them or inside them.

**The lines' places**, from plain stretches (`tools/t.sh tl5 eof_edgepair.py 5028 5049 3120 3225`, `... 5060 5200`):
x 5027-5028 and x 5049-5050 in both metal shots, 21-23 px apart; both lines on 100 and 141 of 106 and 141 rows in
chip 2, on every row in chip 1; the clean shot has neither there (0 of 106 and 141 rows with both; `--layers
acid1b`). The lines along the metal's margin in chip 1's fringed stripped shot (tracing guide, trap 4): x 5026-5027
and x 5054-5055, 28 px apart (`eof_edgepair.py 5024 5053 5060 5200 --layers acid1`: both on 141 of 141 rows; 80 of
106 at y 3120-3225).

**The whole length** (`eof_edgepair.py 5028 5049 2700 5225`, 2,526 rows): chip 2 has both lines on 2,118 rows and
neither on 10 (longest run 2: y 4099-4100); chip 1 both on 2,105, neither on 30 (longest run 7: y 3264-3270, the
south edge of the NOR's node band, where chip 2 has a line on every row but y 3269). Neither chip has a line on
three rows in all: y 3269 and y 4099-4100.

**Controls.**

| Control | Result |
|---|---|
| the same rows with both places moved by -14, -11, -8, +8, +11, +14 px (`tl5_r6_w.py --shifts="-14,-11,-8,8,11,14"`) | chip 2: the best moved pair has both lines on 0-16 rows where the metal's own places have 17-45 (closest: 12 against 20 at y 4456-4471, 16 against 45 at y 3499-3538, 12 against 42 at y 3979-4015). Chip 1: a moved pair does better at y 3279-3295 (+8: 16 against 3) and nearly as well at y 4456-4471 (+8: 11 against 12): there the reading is chip 2's; at the other twenty the best moved pair has 0-13 rows against 11-30, fewer at each |
| W's own end pads (`eof_edgepair.py 5028 5049 2666 2706`, `... 5218 5258`) | chip 2: neither line on 19 rows running (north pad) and 6 (south pad); spacing up to 26-27 px; chip 1: spacing median 26 on the north pad. On the 22 stretches: neither line on 2 rows running at most in chip 2, 5 in chip 1; spacing median 21-24 in chip 2 and 19-22 in chip 1, rows of 25 px or more: 0-3 of 20-48 |
| a real break (`eof` run 82's: `eof_edgepair.py 9088 9110 15790 15905 --brief`) | neither line on 17 rows running in chip 2, 22 in chip 1 |
| the latch-top column with no metal over it, margin test in chip 1's fringed shot (`eof_edgepair.py 3730 3759 3218 3282 --layers acid1 --brief`, `... 3731 3760 4824 4888 ...`, `... 4814 4843 3912 3976 ...`: `tl3`'s two copies and `tl4`'s) | both margin lines on 5, 1 and 5 of 65 rows, neither on 30, 28 and 27 (with both places 1 px further west: 10, 0 and 6); the same rows under W (`eof_edgepair.py 5026 5055 3349 3413 --layers acid1 --brief`, `... 3826 3890 ...`, `... 4303 4367 ...`): both on 35, 37 and 47, neither on 2, 4 and 2 |
| the holes of W's end pads (`eof_greenw.py 5028 5049 2662 2710`, `... 5212 5262`) | north: one patch inside the lines, 13 x 11 px, 79 px, 171/194/114; south: 5 x 9 px, 32 px, 177/198/117 (bright green, both) |

**The 22 stretches.** Rows with both lines / west only / east only / neither, and the longest run with neither
(omitted when 0). `tl5_r6_w.py` (both metal shots), `tl5_r6_w.py --layers acid1b` (the clean shot at the metal's
lines: B / W / E), `tl5_r6_w.py --xw 5026 --xe 5055 --layers acid1` (the margin lines). Each stretch is run with 4
rows of the metal at each end.

| y (what lies under W) | rows | chip 2 metal | chip 1 metal | clean shot at the metal's lines (B / W / E) | margin lines, chip 1 fringed shot |
|---|---|---|---|---|---|
| 3050-3082 (the top inverter's tie box; the node strip's top edge) | 41 | 34/7/0/0 | 26/11/0/4; run 3 | 0/16/0 | 25/12/0/4; run 3 |
| 3279-3295 (the NOR's tie box, north band; the tail) | 25 | 18/0/7/0 | 3/17/5/0 | 0/8/0 | 25/0/0/0 |
| 3305-3321 (the NOR's tie box, south band; the plate's row) | 25 | 25/0/0/0 | 17/8/0/0 | 0/12/0 | 25/0/0/0 |
| 3349-3362 (latch a: the box at the top of the data inverter's node column, north band) | 22 | 22/0/0/0 | 22/0/0/0 | 9/4/0 | 15/2/5/0 |
| 3373-3389 (latch a: that box's south band and the column) | 25 | 23/0/2/0 | 25/0/0/0 | 25/0/0 | 12/10/2/1; run 1 |
| 3499-3538 (latch a: the upper tie box, its tail, the strip's top edge) | 48 | 45/0/3/0 | 30/2/13/3; run 3 | 0/0/0 | 11/31/2/4; run 3 |
| 3585-3596 (latch a: the lower plate's bar, north edge) | 20 | 20/0/0/0 | 20/0/0/0 | 0/0/11 | 20/0/0/0 |
| 3608-3628 (latch a: the bar's south edge, the lower tie box's north band) | 29 | 20/3/6/0 | 20/0/9/0 | 0/0/11 | 13/2/7/7; run 6 |
| 3827-3841 (latch b: as y 3349-3362) | 23 | 23/0/0/0 | 18/0/5/0 | 11/0/1 | 12/0/7/4; run 4 |
| 3851-3867 (latch b: as y 3373-3389) | 25 | 24/1/0/0 | 19/0/6/0 | 25/0/0 | 16/5/4/0 |
| 3979-4015 (latch b: the upper tie box) | 45 | 42/0/2/1; run 1 | 21/6/11/7; run 4 | 0/0/0 | 18/17/0/10; run 7 |
| 4089-4106 (latch b: the bar's south edge, the lower tie box's north band) | 26 | 21/1/1/3; run 2 | 20/0/4/2; run 2 | 0/0/16 | 12/4/10/0 |
| 4219-4230 (latch b: the third pull-down's gate row, north edge) | 20 | 18/2/0/0 | 14/6/0/0 | 0/0/9 | 9/11/0/0 |
| 4243-4255 (latch b: that row's south edge) | 21 | 19/2/0/0 | 18/3/0/0 | 0/0/7 | 13/3/3/2; run 2 |
| 4305-4319 (latch c: as y 3349-3362) | 23 | 23/0/0/0 | 22/1/0/0 | 6/6/1 | 17/6/0/0 |
| 4328-4344 (latch c: as y 3373-3389) | 25 | 25/0/0/0 | 24/0/1/0 | 25/0/0 | 20/0/5/0 |
| 4433-4444 (latch c: the upper plate's top bar, north edge) | 20 | 17/3/0/0 | 20/0/0/0 | 0/3/0 | 16/4/0/0 |
| 4456-4471 (latch c: the upper tie box, north half) | 24 | 20/2/2/0 | 12/0/7/5; run 5 | 0/0/0 | 5/12/0/7; run 6 |
| 4477-4493 (latch c: the upper tie box, south half) | 25 | 20/0/5/0 | 15/0/10/0 | 0/0/0 | 8/7/0/10; run 10 |
| 4565-4585 (latch c: the bar's south edge, the lower tie box's north band) | 29 | 17/7/4/1; run 1 | 24/0/3/2; run 2 | 0/0/15 | 22/5/2/0 |
| 4693-4707 (latch c: the third pull-down's gate row, north edge) | 23 | 19/4/0/0 | 11/12/0/0 | 0/0/14 | 20/3/0/0 |
| 4712-4732 (latch c: that row's south edge) | 29 | 24/5/0/0 | 29/0/0/0 | 0/0/10 | 22/7/0/0 |

**Reading the table.**

- **Five stretches where the clean shot has no line at the metal's x** (y 3499-3538, 3979-4015, 4456-4471,
  4477-4493: the three upper tie boxes; y 4433-4444, where it has the west one on 3 of 20 rows): what lies under
  the metal has no line there, so the pair in
  the metal shots is the metal's own. Chip 2 has both on 45 of 48, 42 of 45, 20 of 24, 20 of 25 and 17 of 20 rows
  and at least one on every row but one.
- **Three where the clean shot has the west line only** (y 3050-3082, 3279-3295, 3305-3321: the top inverter's and
  the NOR's tie boxes; the box's own west line, run 5's Ambiguity 15): the metal's east line is found in chip 2 on
  34 of 41, 25 of 25 and 25 of 25 rows, where the clean shot has none.
- **Eight where the clean shot has the east line only** (y 3585-3596, 3608-3628, 4089-4106, 4219-4230, 4243-4255,
  4565-4585, 4693-4707, 4712-4732: bars, gate rows and node strips whose east edge lies under W's east edge): the
  metal's west line is found in chip 2 on 20 of 20, 23 of 29, 22 of 26, 20 of 20, 21 of 21, 24 of 29, 23 of 23 and
  29 of 29 rows, where the clean shot has none.
- **Six where what lies under W is as wide as W** (y 3349-3362, 3373-3389 and the same places of latches b and c:
  the box and the column at the top of each latch's data-inverter node, drawn x 5027-5053; the clean shot has both
  lines at x 5028 and x 5050 on all 25 rows of each south stretch). There no line in the metal shots is certainly
  the metal's own. What shows the metal:
  - **the clean shot's protected colour over the box and the column**: under W the box's centre reads 200-202/157-163/
    135-139 and the column 165-170/153-156/125-131 and 202-207/164-168/138-145 (`px.py pt 5039,3365 5039,3385
    5039,3398 5039,3842 5039,3862 5039,3875 5039,4319 5039,4339 5039,4352 acid1b`), where the same places of three
    copies with no metal read 57-74/43-55/40-42, 84-110/82-110/50-70 and 137-158/88-112/72-96 (`px.py pt 3744,3234
    3744,3254 3744,3267 3745,4840 3745,4860 3745,4873 4828,3928 4828,3948 4828,3961 acid1b`: `tl3`'s two and
    `tl4`'s). Metal covered each of the three in chip 1;
  - the margin lines of chip 1's fringed shot (the control above: both on 35-47 of 65 rows under W, on 1-5 with no
    metal);
  - the metal's own lines in both metal shots above the box (the plain rows north of y 3349, 3827, 4305) and below
    the column.
  A break would have to lie inside these 60 px at one of the three, in both chips, under a strip that chip 1 shows
  covered (Ambiguity 17).

**No pad.** The views (`r6_a_top.png`, `r6_a_ties.png`, `r6_nor.png`, `r6_ti.png`: `eof_gamma.py`, 4.5x, the five
shots, the metal shots brightened) show the two edge lines straight through each box with no square ring and no
widening; the spacing of the two lines and the runs without either are the plain metal's, not the pads' (controls).
`eof` run 83's caution holds here too: the spacing alone does not exclude a pad; the picture and the stripped shots
do.

**No hole.** `eof_greenw.py 5028 5049 2712 5210` (the clean shot, the whole length between the pads) finds 25
patches inside the lines. Nine have 40 px or more: (5043-5051, 3378-3404), (5042-5049, 3854-3879), (5042-5050,
4333-4355), with (5042-5047, 3840-3851) and (5042-5047, 4317-4328) above the last two: a strip 5-6 px wide down the
east inner edge of each latch-top box and column, dark (60-117/92-142/82-112); (5031-5036, 3513-3523), (5029-5037,
3984-4000), (5029-5038, 4462-4479): the west floor of each upper tie box, 6-8 px wide, 107-115/120-126/95-97 at
(5034, 3514 / 3991 / 4468), where the box's poly does not cover it (tracing guide, trap 26; run 4 read these boxes);
(5027-5041, 3439-3442): a band of four rows along the bottom edge of latch a's node strip. None is the pads' bright
block (171-177/194-198/114-117). In the metal shots the pad is a bright centre (red 190-220) in a ring on a widened
metal, in both chips; each upper tie box is dark (red 16-50) under W's west half for 20 rows in both, and under its
east half chip 2 has a patch of red 108-113 where chip 1 has 41-57 (`eof_map5.py 5022 2670 5056 2702 2` against
`eof_map5.py 5022 3976 5064 4018 2`; `px.py pt 5042,3514 5042,3991 5042,4468 metal,metal1`; Ambiguity 19). Chip 1's fringed shot is green under W on plain rows too (its
fringes: `eof_greenw.py 5028 5049 2712 5210 --layer acid1` finds 69 patches, the largest over the north rows
y 2908-2974, where W lies on poly rows over field) and decides nothing here.

**Two places not among the 22** (from review round 6; neither is a contact or a break). (i) y 3103-3127: the west
end of the gate row `P 5048,3103:5566,3122` lies under W's east edge as an oval outline (5046,3113: 67/27/20 in
chip 2, 96/60/41 in chip 1); W's body is bright beside it on x 5030-5042 (5036,3113: 159/170/82 and 165/151/77), the
clean shot has no hole (186/130/127, 193/113/95). (ii) A blemish on chip 2 only at (5038,3603), over the bar of
latch a's lower plate: 56/26/19 in chip 2's metal shot where chip 1 has 224/156/85 and the same place of latches b
and c is bright in both (197/172/82, 180/133/66 in chip 2), so chip 2 shows no body for y 3588-3626 (38 px) at latch
a; its edge lines are found on those rows (the table's rows y 3585-3596 and y 3608-3628) and chip 1's body is bright
at y 3596-3608 (`px.py pt 5038,3603 5038,4080 5038,4557 5036,3113 5046,3113 metal,metal1,acid1b,acid1`).

**The latch-top boxes in the metal shots** (review round 6): the brightest 7 x 7 patch at the box centre reads red
197-202 in chip 2 and 193-216 in chip 1 under W, against 155-166 and 132-140 at the three copies with no metal, so
both chips show the metal there by brightness; Ambiguity 17's "chip 2 has no shot that shows the metal there" is
too strong. **The upper tie boxes**: on `tl4`'s copy with no metal chip 2 has both lines on 0 of 36 rows at any
shift within 6 px (the reviewer's control), where under W it has them on 42-45 rows.

### Ambiguities (run 6)

17. **The six stretches at the three latch-top boxes** (y 3349-3389, 3827-3867, 4305-4344): the box and the column
    are as wide as W, so the edge lines in the metal shots can be theirs. W is read as present from chip 1's clean
    shot (protected over the box where three copies with no metal are dark), the margin lines of chip 1's fringed
    shot and the metal's lines north and south. Chip 2 has no shot that shows the metal there apart from the box.
    A contact there would put `tl5_w4937` on the latch's inner node; there is no pad and no hole.
18. **Chip 1's metal shot at two stretches** (y 3279-3295, 4456-4471): a pair of lines moved by 8 px does as well
    as the metal's own places or better. Read from chip 2 there.
19. At the upper tie boxes chip 2's stripped shot is green at x 5046-5054 (y 3984-4000 at latch b: `eof_map5.py 5022
    3976 5064 4018 2`), east of the box's poly and half inside W's east line, where `tl4`'s copy with no metal
    (`eof_map5.py 4804 4062 4846 4104 2`) has none; chip 2's metal shot has its bright patch at W's east edge there
    (run 4). The three boxes are the same picture (`px.py pt 5042,3514 5050,3514 5042,3991 5050,3991 5042,4468
    5050,4468 metal,metal1,acid,acid1b`: at x 5050 chip 2's stripped shot 87-101/97-112/65-76, the clean shot
    197-202/147-162/130-134, protected tan with no hole) and are the nodes of three different latches: a contact at
    each would join the three to each other and to `tl5_w4937`. Not a contact by the metal shots either (no ring,
    no widening, no bright centre in chip 1; run 4's reviewer against the pad (5038,2685)); what makes chip 2's
    green is not decided.

### Left open at the end of run 6

- R39, R42, R43, R46 for this strip (R46: the bands between the gate rows in the gap between W and RC, x 5046-5080);
  the earlier Not done list above.
- The dark stretches of W under 12 px (bars of single edges) were not read one by one; the whole-length test covers
  them (neither chip without a line on more than 2 rows running).

## Run 7 (2026-12-06): the re-read items R43, R46, R42, R39, R61 for the strip (pieces `r43`, `r46`, `r42`, `r39`, `r61`)

2026-12-06 10:34 -0600, Matt Godbolt, on Claude Fable 5.2. Five re-reads in one batch. Two geometry corrections (the top inverter's
box in the gap between W and RC; the north edge of RC's turned rail); **no net and no connection changed**
(`tools/t.sh tl5 sameconn.py 0f3be01` and `.venv/bin/python tools/sameconn.py 0f3be01`: both `connections
identical`). All numbers are red/green/blue from `tools/px.py` (`--r 0` where it says 1 px) or one channel from
`tools/tl5_mat.py`; "chip 2" and "chip 1" are the two metal shots, "clean" is chip 1's clean stripped shot.

### Piece `r43`: the pads that end a poly, with a metal running on in line (re-read item R43, trap 32)

**Every such pad of the strip ends its poly: field beyond it on every side.** Under a metal the clean shot decides
(field pink, about 190/119/127, blue equal to green; poly salmon, about 215/160/115); chip 2's stripped shot is
red over green by 5-45 under these metals over field (the ghost of trap 40) and decides nothing there.

| Pad | Its poly | Beyond the pad | Command |
|---|---|---|---|
| T0's south pad (5148,6108) | south, bus line x 5150 | north, under T0's metal: pink 187-197/117-123/120-130 from y 6018 to y 6086, the pad's salmon from y 6098. West: open green (140/157/89) at x 5124-5128 before `rcs_x1`'s line x 5107; east: open green (91/126/74) at x 5168-5172 before `res_b`'s line x 5193 | `px.py col 5150 6010 6135 4 acid,acid1b,metal,metal1`; `row 6108 5084 5216 4` |
| T3's south pad (5363,6108) | south, x 5365 | north: pink 182-196/113-119/120-126 from y 6010 to y 6086. West: open green at x 5336-5344, then T2's arm (pink under it); east: open green at x 5384-5388 before `bd1_n2`'s line x 5412 | `col 5364 6010 6135 4`; `row 6108 5296 5432 4` |
| T5's south pad (5451,5759) | south, x 5453 | north: `rcs_mv`'s row y 5708-5727 crosses under T5 (salmon 214-217/152-164/114-116 at y 5714-5722), then pink 195/112-120/117-119 at y 5734-5742, then the pad: 12 px of field between row and pad. West: open at x 5428-5432 (the corner of `bd1_n2`, as drawn); east: open green at x 5472-5476 before the line x 5497 | `col 5451 5690 5800 4`; `row 5759 5392 5524 4` |
| `trunks`' pad (5190,6065), `res_b` | south, x 5192 | north: 12 px in the open (y 6038-6049: clean green 116-130/135-167/87-105, chip 2 plain 139-165/139-145/74-87, the same as between the lines at x 5213), then pink under T0's arm y 6020-6035 | `col 5192 5990 6090 4`; `col 5192 6034 6054 1 --r 0`; control `col 5213 6034 6054 2 --r 0` |
| `trunks`' pad (5232,6105), `lpstb_b` | south, x 5237 | north: 10 px in the open (y 6082-6091: clean 114-127/134-162/89-103, chip 2 146-160/129-141/72-83), then pink under the metal y 6062-6074 | `col 5235 6030 6125 4`; `col 5235 6076 6098 1 --r 0`; control `col 5260 6076 6098 2 --r 0` |
| the five row-end pads under the foot, (5538,5457), (5493,5500), (5538,5544), (5538,5631), (5493,5674), each with a metal arm east in line with its row | the row, from the west | east of each pad's edge line the clean shot is pink under the arm all the way (184-195/100-118/108-125) to the arm's corner or its far pad | `px.py row 5457 5540 5600 6 acid1b,acid,metal`; `row 5500 5496 5640 6`; `row 5544 5540 5684 6`; `row 5631 5540 5660 6`; `row 5675 5496 5640 6` |
| the north pads (5452,2767), (5165,2945) and the NOR's pad (5580,3200), each with an arm east | the row, from the west | pink under the arm to the track (181-198/105-120/111-128) | `row 2767 5454 5550 6`; `row 2945 5168 5246 6`; `row 3202 5582 5636 6` |

### Piece `r46`: the gap between thin metal W (x 5031-5045) and RC (edge line x ~5076) at the three latches (R46, trap 38)

The mirrored cells put each stack's diffusion under RC and east of it, with its west edge drawn 5-12 px inside the
rail (x 5086-5093), and R46 asks whether it runs on west through the open gap x 5050-5074. **It does not, at any
of the three latches; the ground in the gap is field, and no transistor's width changes.** What shows it, in both
metal shots (`tl5_mat.py metal r 5040 5100 3 3384 3660 3`, `... 3660 3800 3`, the same with `b`, and `metal1 r`,
`metal1 g`; latches b and c: `tl5_mat.py metal r 5052 5100 3 4017 4077 4`, `... 4155 4255 4`, `... 4494 4554 4`,
`... 4632 4732 4`, and `metal1`):

- **RC's own edge line is at x 5076** on every row, also over field (y 3651-3660: 87-96 at x 5076, the rail's body
  154-229 from x 5079). **A second line lies under the rail at x 5085-5088** on the rows of each stack and of its
  gates (latch a, chip 2: 59-96 on y 3702-3774; 79-107 on the third pull-down's rows y 3567-3585; latch b 50-117,
  latch c 36-118; chip 1 the same at x 5088: 33-73), **and is absent on the rows where the node's diffusion does
  cross the gap** (y 3540-3552: 218-227; y 3681-3690: 162-220; b y 4017-4029: 214-235; c y 4494-4506: 193-239).
  It is the stack's west edge on those rows, where the cell has it within 4 px. Between the upper unit's gates
  (rows y 3486, 3963, 4440) the same edge is a line at x 5096-5100, where the cell has x 5093 (review round 7;
  `px.py row 3486 5074 5108 2 metal,metal1,acid1b --r 0`).
- **The upper unit's third pull-down** (gate row y 3568-3588 at a, +477 at b, +954 at c) is the one gate whose poly
  crosses the gap (orange, chip 2 137-160/93-109/blue 35-61, chip 1 green 59-95; it turns south at x 5052-5064
  into the top bar of the plate below, as the cell has it). Between the node above it and the gate the gap has a
  band of 11 px without light (y 3555-3565 down x 5062: 53-66), where under the rail there is one line of 5 px
  (y 3561-3565 down x 5096: 70-73, the gate's edge on the channel): in the gap the node ends on its own edge line
  before the poly begins, so the poly lies on field there (`px.py col 5062 3548 3572 2 metal,metal1 --r 0`,
  `col 5096 ...`; the matrices show the same three-samples-against-one at b, y 4033-4041, and c, y 4510-4518).
- **The lower unit**: no gate row crosses the gap. From the node's lower edge line (y 3693-3696 at a) to the VSS
  strip's upper edge line (y 3777-3780) the gap x 5055-5067 is one plain patch with no line across it (chip 2
  143-176, blue 72-95; chip 1 green 99-139: not poly, whose blue is under 62 and chip-1 green under 95 on the
  rows above), set off from the node by a single line: field. The first series gate's poly (y 3705-3725) ends at
  x ~5071 (dim, blue 31-65 at x 5070-5073), not at x 5063 as the mirrored cell draws it: 8 px of poly over field
  too many in this copy, nothing near it (the cell is `tl1`'s; left). The second gate's rounded end at x ~5073 and
  the other poly's end at x ~5062 (the third pull-down's band, on the thin metal x 4984-4996's net) have 8-10 px
  of plain ground between them at all three latches (chip 2 139-160, blue 66-83 at x 5064-5067, y 3750-3768,
  4227-4243, 4704-4720; chip 1 green 118-132): two polys, as drawn.
- The plain patches in the upper unit's gap (x 5052-5061, y 3447-3480; x 5064-5072, y 3474-3522) are closed off
  from the inverter's diffusion by its bottom edge line (y 3441-3444, across the whole gap) and from the node by
  its top edge line (y 3525-3528): field. Chip 2's stripped shot is red over green by 46 there, as it is on
  certain field beside W (trap 40, found here in run 4): not used.

### Piece `r42`: the gates at RC's edge and in the gap (R42, trap 28)

- **The latches' inverter gate** (the cell's vertical poly, x 5071-5092 here): its far (west) edge line is at
  x 5064-5067 in both metal shots at all three latches (chip 2 74-89, chip 1 65-84; poly 107-131 at x 5068-5074;
  the rail's edge line at x 5076-5078), and the diffusion it crosses is plain across the gap (blue 71-88) between
  its edge lines y 3405 and y 3441-3444 (`px.py row 3425 5046 5084 2 metal,metal1 --r 0`, rows 3902, 4379). The
  cell's gate is right to 2-4 px (the master was corrected in `tl1` run 5).
- **`tl5_inv` at both places** (`tl5_mat.py metal r 5043 5103 3 4796 4868 4`, `... 4926 4998 4`, `b`, `metal1`):
  the node's strip crosses the gap between two lines (y 4812 and y 4832; y 4942 and y 4962); south of it the gap
  x 5052-5064 is plain down past the gate row with no line across (136-167, blue 58-87): field, no poly. The gate
  row's poly ends at x ~5068-5070 (drawn rounded end x 5073), and **the diffusion's west edge is a line under the
  rail at x 5091-5094** on the gate's rows (chip 2 45-110, blue 4-18; chip 1 39-100), where the cell has x 5088.
  Nothing to change.
- **The top inverter** (hand-traced, gate row y 3103-3122): **its box reaches further west into the gap than was
  drawn.** A dark line at x 5058-5062 crosses the gate row (`px.py row 3114 5046 5082 2 all --r 0`: chip 2 64-95,
  chip 1 45-62, poly orange on both sides of it) and the VSS band south of the gate (row 3138: 65-94 / 58-83,
  plain 143-177 east of it and 6 px of plain ground between it and W's own edge line west of it); it is absent on
  the node's row (row 3092: 150-171, the load's strip runs on west) and on field (row 3156). The band's bottom edge
  in the gap is the line y 3146-3150 (`px.py col 5068 3124 3164 2 metal,metal1 --r 0`: 40-65), field below. Under
  RC the same diffusion runs on south into the NOR's VSS box: one tan in the clean shot down x 5105 and x 5125
  from y 3130 to y 3176 (185-204/174-185/127-142, no line), ending at y ~3147 at x 5090
  (`px.py col 5105 3128 3176 2 acid1b,metal,metal1 --r 0`, and 5090, 5125). **Drawn so**: `D 5068,3080:5136,3156`
  became `D 5061,3080:5136,3147` and `D 5097,3140:5136,3156`. The pull-down is 129/19 (was 122/19); same nets.
  The gate's poly ends under W's east margin at x ~5046 (clean shot salmon at x 5047-5053, pink field
  182-185/126-132/125-129 at x 5029-5044, as on the field row 3152: `px.py row 3112 5014 5058 3 acid1b,acid`).
- **RC's turned rail** (y 5882-5942 until now): its north edge is at y ~5892 (`px.py col 5000 5864 5960 3
  metal,metal1,acid1b --r 0`: bare ground in chip 2 to y 5873, the clean shot open khaki at y 5870 and protected
  only from y 5885, which is the poly row y 5880-5900 under the rail's margin; `tl4`'s note has 5891). Drawn
  `M 5127,5917 x4967 w=50`; the port's extent follows.

### Piece `r39`: stubs beside the rail, and the sweep (R39, traps 29 and 40)

- **Latch b's node stub** (closed end drawn at x 5212): the poly ends at x ~5204, an end line at x 5206-5210, then
  plain ground at x 5214-5218 (chip 2 142-159/136-138/84-92, chip 1 130-144/122/77) and again east of T0
  (x 5254-5262), where latch a's row, which does run on, is orange (165/111-118/56-61; chip 1 166-168/83/48)
  (`px.py row 4027 5186 5262 4 metal,metal1,acid`, control `row 3550 5186 5262 8`).
- **The clear rows' west ends** (the lower units' rows y 3636, 4113, 4590, poly drawn to x 5145): the poly ends at
  x ~5142; under RC west of it the clean shot is the VSS box's flat tan (192-202/163-178/124-137 at x 5096-5128 at
  all three), with no gate band across it (`px.py row 3636 5096 5160 4 acid1b,metal`, rows 4113, 4590;
  `col 5112 3596 3664 4` against the band of a real gate under RC, `col 5112 3552 3600 4`: 233-241/169-177/115-130).
- **Pass transistors on a `?B`**: the strip has none (its gates are complex gates and inverters; its own `?`
  items are gone since run 5).
- **The sweep**: five views at 2x of x 4955-5215 in chip 2's metal shot and the clean shot with every package's
  trace outlined (`r7_s1.png` to `r7_s5.png`: y 2500-3140, 3140-3780, 3780-4420, 4420-5060, 5380-5960; the foot
  y 5060-5380 was read as bare field under RC in the first round, `px.py col 5105 5000 5450 10`). Nothing in them
  is without an outline. The row y 2552 at the top is `sl_eq_r5_n` (`tl4`'s row and `eof`'s link C) and the row
  y 5836-5854 south of the foot is `tla`'s `rcs_e4` line (`P 3575,5847 x5285 ...` in `trace/tla.txt`), both
  drawn by their packages (`r7_y5842.png`). The limit of such a sweep is trap 40 (a box under a signal metal of ordinary width); the
  three latches are copies of one pair of cells, compared block by block in the first round, and the two
  `tl5_inv` likewise.

### Piece `r61`: the ties drawn firm on a "saddle" or "lightest side" (R61, trap 24), by the flank test

- **The three lower latch ties** (`tub`, boxes `B 5038,3622:5070,3647` and +477, +954): the node's strip under W is
  tan from x 5024 to its east edge at x ~5048 (read south of the box, y 3650-3668: 149-208 falling to 76 at
  x 5050). The box's west ring line (x 5034-5038: 144-166 on the box's rows, between 187-211 west of it and
  176-206 at x 5040-5044) lies 10-12 px inside that edge, and the box's interior at x 5040-5046 runs on south into
  the strip with no line on y 3636-3644 (181-206; b 170-200, c 164-198), only the ring's corner saddle at
  y 3644-3648 (145-175). So the ring lies on the strip: the tie stands on the flank test, not on the saddle
  (`tl5_mat.py acid1b r 5022 5074 2 3612 3668 2`; b and c: `... 5024 5062 2 4099 4143 4`, `... 4576 4620 4`).
- **The top inverter's tie** (`B 5033,3054:5054,3077`): the node's strip's top edge line is heavy on both flanks
  of the box (clean shot 67-83 at x 5022-5030, y 3076-3078; 23-38 at x 5058-5066, y 3072-3076; chip 2 28-50 and
  30-47) and fades to one light line across the box's columns x 5040-5050 (clean 120-147 at y 3074-3076, chip 2
  79-119), in line with it; the centre above it (y 3062-3072: 153-206) and the strip below (165-204) are bright.
  The entering wire's edge line fades beside the box's centre rows: the tie stands
  (`tl5_mat.py acid1b r 5016 5072 2 3048 3092 2`, `tl5_mat.py metal r 5016 5072 2 3060 3090 2`).

### What the first rounds' open list has become

The undrawn tap on `rst_a` (pad (4540,3462), row y 3452-3472), the track x 4581 that brings `tl5_w3245` to
`tl4`'s pair, and `tl4_w4068`'s second metal west of the pad (4910,2767) are drawn in `trace/tl4.txt` (its later
runs); the row y 2552 is `sl_eq_r5_n` (`tl4`, `eof`'s link C); `rst_c` has its driver (`eof` run 99). RC's
turned rail is corrected above. Every port of the strip meets another package's geometry.

### Ambiguities (run 7)

None new. Recorded limits: under RC the metal shots show an edge beneath the rail only as a line through the
metal (the x 5085-5094 lines); the clean shot under RC was not used to place them (trap 18). The plain ground of
the gap is classed from its edge lines, not its colour (trap 38). The sweep's limit is trap 40.

## Corrections (coordinator, from the handoff of `eof` run 86, 2026-12-01)

- Wherever these notes call latch a's data band H1's line and its source open: **it is R7's match, `rc_eq_r7`** (`eof` run
  86, piece `h1e`; `notes/blocks/eof.md`, "Run 86"; firm): `tl5_w3364` = NOT `rc_eq_r7`, `tl5_w3550` = NOT((`clk_lc`
  AND `rc_eq_r7`) OR `tl5_w3680`). The band's own name (h1 in `wl`) was an alias in `trace/eof.txt` until
  the refresh of 2026-12-01 renamed it; a branch in flight runs `tools/rename.py wl_h1 rc_eq_r7` (old name, new name) after merging main.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The pass-gate line of `c4l` (this file's gab line of the 4-bit counter) has a driver (`eof` run 99): `tl4`'s thin metal x 4929 turns east 35 px below its pad (4929,6323) onto
  the metal y 6371, which is `rst_c` (the reset copy, NOT `rst_n`). So in each bit of `c4l` the reset pulls `_m` to vss
  (as `rst_cnt` does in `hc`, `rc`, `hsw`; the cell's node b is vss: `mra` run 7, 2026-12-10); `tcw_o3550` = NOT `rst_c`; `tl5`'s latch c is cleared by
  the reset. The line had a name of its own until the refresh of 2026-12-10 merged it into `rst_c`: where this file
  says that line "has no driver", read this.
