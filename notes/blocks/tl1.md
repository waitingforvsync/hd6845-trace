# tl1: top-left random logic, the westmost strip (x 2100-2817, y 2500-6350)

Package `tl1` (part 1 of 6 of the top-left logic). Trace: `trace/tl1.txt`. Views:
`cache/scratch/tl1/`. The strip contains the west half of the first gate cluster, which
`tla` began (rails R1 = VSS x 2600-2650, R2 = VCC x 2778-2834, thin metal W x 2689-2703; see
`notes/blocks/tla.md`); this package draws what `tla` did not. Nothing of `tla`'s is redrawn.

## Status

2027-01-02 10:08 +0000, **run 15** (Tom Seddon, on Claude Fable 5.2; three re-read pieces in one batch: R41's one
stretch, R12's statement, R41 for the cell's own thin metal). **The strip is traced and no Re-read item is left open for
`trace/tl1.txt`; run 15 made the force line's one `?M` firm and changed no connection** (`tools/sameconn.py`: identical,
both ways). Full extraction 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,517 of 1,648 equations firm (one
more: `tl1_w6022`). `trace/tl1.txt` holds 6 `?` items, the two load ties inside the cells `tl1_ua` and `tl1_ub`, kept
uncertain for five copies that other packages place (Not done).

- **The MA force line's thin metal over the tie of `clk_tl`'s load (y 7889-7945) is one metal, drawn `M`** (Logic,
  "Run 15", piece A; AMB-069): both chips show both of its edges across the box, where the clean shot and four copies
  of the box with no metal over them have nothing at those places; no pad, no hole. `tl1_w6022` = NOT(`ck_out` AND
  `tl1_w5706` OR `rst_ma` OR `tl1_w5841`) is firm: **`rst_ma` (= NOT `rst_n`) clears the latch that gates R5's match**.
- **R12 is stated for this file** (piece B): no join of this file rests on a `?` item; of the 36 copies of the cells'
  two ties, 31 are carried by firm items drawn beside the copy and five rest on the cells' items alone (`bc2`'s latch
  units a and b, `lc2`'s latch B's `tl1_ub`): assumptions of those packages (AMB-026, R35, R31).
- **The cell `tl1_ub`'s own thin metal (x 2560-2576) is one metal over the cell's two west boxes at this file's three
  places, as drawn** (piece C): its body is seen over each box's centre in both chips.
- Run 14 (R32(a), R39, R32(d), R32(e), R61; Logic, "Run 14"): every poly row is continuous from its pad to its gates;
  every free end has ground beyond it; no pass transistor; no box, stub or unit undrawn along the rails or at the other
  units of each build; nothing leaves a tie box or a node box but what is drawn; the ties of `tl1_ua`, `tl1_ub` (three
  places each) and of the wide NOR pass the flank test. Three pieces of one poly wire (`tl4_w4068`) moved 6-7 px.
- **R46 is done for this file** (Logic, "Run 13"): the gap between R1 and thin metal W is field between the gate rows of
  the latch stacks at all three copies (each stack ends under the rail, at a line of its own inside the rail's edge line),
  and **the wide NOR's whole active area runs through the gap to x 2679**: its two pull-downs are 129 wide, not 114. No
  second strip lies under W on a stack's rows.
- **R42 and R32(b) are done for this file**: the rail-edge gates and the three gate rows drawn as one poly across the gap
  (the third gate of `tl1_ua`, the wide NOR's two) are as drawn, each orange between two dark lines in the gap's column
  and with no line across it between the metals.
- **R35(b) is done at the masters**: in `tl1_ua` the stack lies 5-6 px further west (x 2573-2644; its two gates 71/18 at
  all 17 placings), the third gate's west end 10 px further west, its arm 19 wide; in `tl1_ub` the first gate row's step
  lies 12 px further east. Left as drawn, within 3-5 px: `tl1_ub`'s stack edges, the rail boxes' contacts.
- Done for this file before: R20, R11, R94, R33, R28 (run 12: all 75 contacts are contacts; the eleven crossings into `tl2`
  and `tla` are one wire each); R19 and R87 (run 11).
- What the strip holds (runs 1-10, below): the three latch copies and their loads' ties (firm), the wide NOR that drives
  `rcs_e4` (firm; its load 66/40), the force line of the MA output stages to its south end (`rst_ma`).

Earlier status (2026-11-29 05:01 +0000, **run 10**; Tom Seddon, on Claude Fable 5.2; one piece, `tnor`: the load of `rcs_e4`'s NOR and its tie, on top
of what is described below, which stands). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings; no
connection changed (`tools/sameconn.py`: identical); the load's size changed (66/40, was 28/38); 1,253 uncertain
items in the full trace (three fewer); 1,008 of 1,464 equations firm (unchanged: below).

- **The tie of the wide NOR's load is read at its own place and is as drawn in its connections: firm now** (Logic,
  "The wide NOR's load and its tie"). The plate's poly runs on south of the diffusion as a lower band, and a box
  hangs below the band; the node's diffusion reaches the box by a tail that runs south **east of thin metal W**
  (it was drawn under W's east side, uncertain) and opens east into the box. The box's centre reads in all four
  shots like the centres of the inverter's tie (run 9) and of `tla`'s inverter tie.
- **The load is a strong one, 66/40.** The plate is one poly from y 4829 to y 4932, and the two lines across it
  (y 4842-4848, y 4910-4916) are the edges of a diffusion as tall as the VCC box it comes from; it was drawn as a
  strip of 28.
- **Every item of `rcs_e4`'s gate is now drawn without `?`.** `tools/unsure.py --equations rcs_e4` still says
  DEPENDS, but only in the name of the second input: `NOR(tl1_w4678, tl3_e3550)` with the uncertain items,
  `NOR(tl1_w4678, w4937)` without, w4937 being this block's own name for the row. That row is `tl3_e3550` through `tl3`'s thin metal x 3948-3962
  (the label tm3955 of `tl3`'s thin metal, six stretches over load-tie boxes: trap 27, not this package's).
- Not done in the strip: nothing that can be read from these photos (Not done: thin metal W; the cell masters'
  re-read item R35(b)).

Earlier status (2026-11-29 04:16 +0000, **run 9** (Tom Seddon, on Claude Fable 5.2; three pieces, `tua`, `tub`, `tinv`: the load ties of AMB-026, on
top of what is described below, which stands). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings;
no transistor and no connection changed (`tools/sameconn.py`: identical); 1,008 of 1,464 equations firm (was 1,004).

- **The four ties of the latch loads are read at their own places, all three copies of each, and are as drawn in
  their connections: firm now** (Logic, "The load ties, read at their own places"). The tie of `tl1_ua`'s
  three-input gate is the build of `tla`'s top unit: a box under thin metal W with the plate's top bar on its north
  edge, open to the node's strip on its south side. The tie of `tl1_ub`'s gate is a box west of W's centre: the
  bar's west part goes on south into it as a tab, and the node's strip under W opens into its east side.
- **The inverter's tie is `tla`'s inverter tie 1,041 px south**, alike row for row: a box below the plate's lower
  band with a tongue of the tail into it. Its tail was drawn 8 px too wide to the east.
- **The cells keep their uncertain ties.** `tl1_ua` and `tl1_ub` are placed by `tl3`, `tl4`, `lc1`, `lc2` and `bc2`
  too, and a tie made firm in the cell would be firm in copies nobody has read. The firm ties are drawn outside the
  cells, at this file's three places.
- So `tl1_w4287`, `tl1_w4070`, `tl1_w4243` and `tl1_w5841` are **firm**, and **`tl1_w4287` = the wire `tl1` called w4095 is a firm
  join** (it was an assumption through one tie). `tl1_w4678` and `tl1_w4703` are marked only by their enable's
  name (the wire `tl1` called w3594 is `rst_ck` through `tl3`'s uncertain thin metal, AMB-033), `tl1_w6022` only by run 6's one
  uncertain stretch of its clear's metal. `rcs_e4` stays marked: its own load's tie is the one not read yet.
- Not done then: the wide NOR's load tie (2712-2744, 4906-4960), mapped only (read in run 10).

Earlier status (2026-11-29 03:33 +0000, **run 8**; Tom Seddon, on Claude Fable 5.2; one piece, `frc2`, on top of what is described below,
which stands). Full extraction 2,528 nets (was 2,532: four joins), 4,931 transistors, 0 errors, 0 warnings; no
transistor added.

- **The force line is drawn to its south end: it passes the tabs of MA copies m10-m13 and stops.** From `bl0`'s
  metal at the pad (2700,15999) the thin metal x 2692-2705 runs on south, 2,700 px, past the pads the tabs that `mal` called frc_m10..frc_m13 (each a tab, as in m0-m9) and ends at y 18731 over the south edge of copy m13's output poly
  row; south of it is bare ground. So `ral_n1_m#` = NOR(`rst_ma`, `ral_a_m#`) for all fourteen copies, each
  firm (`tools/unsure.py --equations ral_n1_m1`): **the reset forces the output stages of MA0-MA13**.
- **The end is read as a stub with no contact** (Logic, "run 8"; Ambiguities, "Run 8"): both metal shots and both
  stripped shots of chip 1 show it like the plain crossings of the same row in m11 and m12; chip 2's stripped shot
  alone has a bright oval under it. A contact would tie the reset copy to MA13's latch output.
- With this the line is complete: from the latch's clear in the strip (run 6) to this end, every tab of it is a
  gate.

Earlier status (2026-11-29 02:43 +0000, **run 7**; Tom Seddon, on Claude Fable 5.2; one piece, `frc1`, on top of what is described below,
which stands). Full extraction 2,532 nets (was 2,542: ten joins), 4,931 transistors, 0 errors, 0 warnings; no
transistor added.

- **The force line of the MA output stages is followed to its driver: it is `rst_ma` = NOT `rst_n`, the wide
  inverter of the bottom-left gate group** (Logic, "`tl1_w5978` south of y 8255"). So the reset forces the output
  stages of MA0-MA9 (`ral_n1_m#` = NOR(`rst_ma`, `ral_a_m#`), each firm in the extraction) and clears the latch
  that gates R5's match (`tl1_w6022` = NOT(`rst_ma` OR `ck_out` AND `tl1_w5706` OR `tl1_w5841`); marked, as
  before, by the one uncertain stretch of run 6 at y 7889-7945 and the latch's load ties).
- **The line is not one straight metal down the left column.** The thin metal x 2690-2703 from the pad (2697,7780)
  passes the tabs of copies m0-m8 and ends on a pad (2697,13852); a poly row y 13844-13861 runs west under the VSS
  rail, the clock trunk and four thin metals to a pad (2282,13854); a thin metal x 2279-2292 runs south to a corner and a pad
  (2326,14785); a poly row y 14777-14792 runs back east to a pad (2697,14785); and from it a second thin metal on
  the same track runs south past m9's tab onto `bl0`'s metal through the pad (2700,15999). Between the two pads on
  the track (y 13870-14770) there is no metal: the detour goes round the cells that lie between copies m8 and m9.
- Not drawn then: the line south of `bl0`'s pad (y 16026 on: the tabs of m10-m13), which `bl0` has as a port (drawn
  in run 8).

Earlier status (2026-11-29 02:04 +0000, **run 6**; Tom Seddon, on Claude Fable 5.2; one piece, `frc0`, on top of what is described
below, which stands). Full extraction 2,542 nets (was 2,543: one join), 4,931 transistors, 0 errors, 0 warnings; no
transistor added.

- **`tl1_w5978`, the third latch's clear, is followed south out of the strip: it is the common line of the MA
  output stages** (Logic, "`tl1_w5978`: south to the MA output stages"). The thin metal x 2321-2334 runs on from
  y 6350 over `ur`'s clock generator copy (no contact) to a pad (2326,7779); a poly row y 7770-7790 goes east
  under `ck_out`'s and `clk_tl`'s metals and the VSS rail to a second pad (2697,7780); from it a thin metal
  x 2690-2703 goes south down the left column, and the pad of the force pull-down of `mal`'s first copy
  (`rst_ma`, contact (2729,8227)) is a tab of it. So `ral_n1_m0` = NOR(`ral_a_m0`, `tl1_w5978`): **the signal
  that clears the latch gating R5's match is the one that forces MA0's output stage**, and (by `ral`'s and `bl0`'s
  sightings of the same metal further south, not drawn) believed all fourteen. Marked: one stretch of the thin
  metal, y 7889-7945 over the tie of `clk_tl`'s load, is an uncertain item (trap 27). The line is drawn to y 8255
  and goes on south; its driver is not found (`bl0` run 7 has `rst_ma` = NOT `rst_n` on a pad (2700,15999) of
  a thin metal on this track: believed the same line, not joined).

Earlier status (2026-11-18 12:00 +0000, **run 5**; Tom Seddon; two pieces on top of what is described below, which
stands). Full extraction 2,346 nets, 4,158 transistors, 0 errors, 0 warnings; no transistor added.

- **`tl1_w5936` is followed from its corner at (2094,5935) to the north edge of the strip: it is
  one net with the poly along the north edge** (which had a name of its own, after its y: glossary,
  Former names). The wire goes up
  the west margin by two cross-unders of the MA driver lines: poly x 2094 north to y 4958, west to
  a pad (1978,4957), metal x 1980 north to a pad (1979,4200), poly east and north along x 2137 to
  y 3200, west to a pad (2068,3200), metal x 2064 north to a pad (2064,2507) on the west end of
  the north-edge poly, which turns north out of the strip at (2380,2498). No uncertain item on it.
  Since `tl1_w5936` = NOT `tl2_w6070` (`tl2`'s upper inverter), **the third latch's buffered output
  leaves the strip northwards**. Logic, "`tl1_w5936`: up the west margin".
- **The inverter's gate in cell `tl1_ua` is about 21 px long, not 12** (re-read item R35, raised by
  `tl4` on its copy): `P 2651,4388:2672,4470`. The three inverters here (and every copy of the
  cell elsewhere) are 37/21. Logic, "The inverter's gate length". Sizes only.
- Thin metal W: one more measurement (Not done); still not decided, nothing drawn.

Earlier status (2026-11-17, dp111):

2026-11-17 22:03 +0000. **Partial.** Twelve gates with their loads (39 transistors), the vertical metals of the
tracks x 2283, 2326, 2370, 2414, 2457, 2500 with their pads and rows (y 2790-5480 and
y 5900-6350), the three pieces of the thin metal x 2557-2573 over the west column, the three
pieces of the thin metal x 2742, the rails R1 and R2 from y 5320 to the strip's south edge, and
one long wire down the west side (`tl4_w4068`) are
traced and extract with 0 errors and 0 warnings in the full extraction. **The west column
is traced from y 3558 to y 5000** (above and below it is `tla`'s) **and from y 5690 to
y 6175** (the small cluster's west half). Main results: **the
driver of `rcs_e4` is found**, a wide two-input NOR at y 4778-5000; **its first input
`tl1_w4678` is one side of a cross-coupled pair of gates** (y 4340-4800: a latch that is
open while `rst_ck` is high and then takes `tl1_w4243`, with `rcs_x1` forcing it
low); **the column y 3732-4215 is a copy of y 4340-4800**, 608 px higher, a second latch
of the same build (open while `tl1_w3636` is high, data `rcs_mn3852`), whose output through
the inverter `tl1_w4243` is the first latch's data. `tl1_w3636` = NOR(`rst_ck`,
`ck_out`), so the two are never open together: a master and slave. **The west half of the
small cluster (y 5690-6175) is a third copy of the same pair of units**, 1345 px below the
master: a latch that is open while `ck_out` is high, takes `tl4_w4068` (the long wire from
the top of the strip), is cleared by `tl1_w5978`, and sends its output `tl1_w6022` east
along y 6195 out of the strip. **North of y 2790 there is only wiring**, now drawn: the rest
of `rcs_c1`'s poly line (west, north and out of the strip at (2413,2500)), two rows from the
north (`tl1_w2637`, `sl_eq_r5_n`), `tl4_w4068`'s row to its pad (2826,2553), R1 up to the
strip's north edge and a second wide metal x 2733-2785, which is VSS (a leg of the same plane as R1). Thin metal W is not decided and
not drawn; the wiring west of x 2260 below y 2600 is surveyed only: see Not done.

```
rcs_e4    = NOR(tl1_w4678, tl3_e3550)     (2607,4852), (2607,4936)   every item firm (run 10: the tie is read); marked only by the name of its second input (the row this block called w4937 is tl3_e3550 through tl3's thin metal; firm since eof run 82)
tl1_w3636 = NOR(rst_ck, ck_out)     (2570,3592), (2570,3678)   firm
tl1_w4243 = NOT tl1_w4287                 (2626,4284)                firm (run 9: the tie is read)
second latch (y 4340-4800):
tl1_w4360 = NOT tl1_w4243                                            (2660,4422)   firm
tl1_w4703 = NOT(tl1_w4243 AND rst_ck OR tl1_w4678)                (2614,4461), (2614,4501), (2631,4575)   marked only by the enable's name (AMB-033); the ties are firm (run 9)
tl1_w4678 = NOT(rcs_x1 OR rst_ck AND tl1_w4360 OR tl1_w4703)   (2570,4634), (2618,4715), (2618,4761), (2722,4755)   marked only by the enable's name (AMB-033); the ties are firm (run 9)
first latch (y 3732-4215, the copy):
tl1_w3752 = NOT rcs_mn3852                                            (2660,3814)   firm
tl1_w4287 = NOT(rcs_mn3852 AND tl1_w3636 OR tl1_w4070)                (2614,3853), (2614,3893), (2631,3967)   firm (run 9); = tl1_w4287, a firm join now
tl1_w4070 = NOT(rcs_x1 OR tl1_w3636 AND tl1_w3752 OR tl1_w4287)   (2570,4026), (2618,4107), (2618,4153), (2722,4147)   firm (run 9)
third latch (y 5690-6175, the second copy, in the small cluster):
tl1_w5706 = NOT tl4_w4068                                            (2657,5766)   firm
tl1_w5841 = NOT(tl4_w4068 AND ck_out OR tl1_w6022)                   (2614,5806), (2614,5846), (2631,5920)   firm (run 9)
tl1_w6022 = NOT(tl1_w5978 OR ck_out AND tl1_w5706 OR tl1_w5841)      (2570,5979), (2618,6060), (2618,6106), (2722,6100)   marked only by the clear's one uncertain stretch (run 6); the ties are firm (run 9)
```

(Run 9: the marks above are `tools/unsure.py --equations` after the ties were read; what follows is how it stood before.)
(`tools/unsure.py --equations`: `tl1_w3636`, `tl1_w4360`, `tl1_w3752`, `tl1_w5706` FIRM; the others DEPEND
on the `?` ties of load gates. Every pull-down and every other join is drawn without `?`.
**What the `?` ties carry here is more than in a plain gate**: each latch gate's plate is
also the wire that takes its output to the other gate of the pair, so without the ties the
cross-coupling is not in the netlist. That a load's plate is on its own output is how the
logic family works; where exactly each tie sits is what is uncertain.)

## Inventory (survey of the strip, 0.88x, `sv0.png`-`sv2.png`; details 2.6-2.7x `b1`-`b3`)

**findcell** (clean shot, region 2440-2850 x 2500-6350) with `tla`'s units as masters:

| Master (`tla`) | Hits in the strip |
|---|---|
| NOR unit of `rcs_in2`, 2535-2790 x 5120-5290 | **(-1,-1562), score 0.92**: the unit at y 3558-3728. Next best 0.53 |
| inverter `tla_w3505`, 2535-2790 x 3170-3290 | **(0,+1041), score 0.93**: the unit at y 4211-4331; (+1,+1822) 0.93 is `rcs_w2`'s inverter, already traced |
| selector `tla_w3417`, 2535-2790 x 3290-3550 | none above 0.55 |
| top unit, 2535-2790 x 3040-3170; `rcs_w2`'s unit 2535-2790 x 5030-5125 | none above 0.53 |

So only two of the units are copies of `tla`'s; the rest of the column is of the non-standard
kind (wide diffusions under R1 with several gates across), traced as the cells `tl1_ua` and
`tl1_ub`, each placed twice.

**West column** (units between R1's VSS boxes, x 2540-2835), north to south:

| y | What | State |
|---|---|---|
| 2940-3590 | top unit, inverter, selector | `tla` |
| 3558-3742 | NOR, a copy of `rcs_in2`'s unit | **traced**: `tl1_w3636` |
| 3732-3982 | **a copy of the unit at y 4340-4590** (findcell, clean shot: 2535-2790 x 4345-4585 recurs at 0,-608, score 0.93): an inverter (`tl1_w3752`) and a three-input gate (`tl1_w4287`), cell `tl1_ua` | **traced** |
| 3982-4215 | **a copy of the unit at y 4590-4800** (findcell: 2535-2790 x 4590-4780 recurs at 0,-608, score 0.94) | **traced** (`tl1_w4070`), with its load |
| 4215-4345 | inverter (rail gate), a copy of `tla_w3505`'s | **traced**: `tl1_w4243` |
| 4340-4590 | an inverter (`tl1_w4360`: pull-down on a vertical poly at the rail's east edge, y 4403-4440; load plate in the open x 2722-2775, y 4352-4460) and a three-input gate (`tl1_w4703`: two series gates and a third gate under R1; load plate under the thin metal x 2742, y 4487-4568), cell `tl1_ua` | **traced** |
| 4590-4800 | VSS box, a column west of R1 with `rcs_x1`'s gate, the node with a buried contact to `tl1_w4678`'s row, under R1 two gates in series (`rst_ck`, `tl1_w4360`) down to the VSS box of the wide NOR; east of R1 the node's strip under thin metal W, a third pull-down (`tl1_w4703`) at its south end and the load at its north end | **traced**: the node is `tl1_w4678` |
| 4778-5000 | wide NOR | **traced**: drives `rcs_e4` |
| 5000-5330 | `rcs_w2`, `rcs_in2` | `tla` |

**Tracks west of the column** (metal runs across x 2090-2460 at 30 heights, both chips;
`tools/tla_tracks.py`, `tools/follow.py`). Nine tracks at 43 px pitch:

| Track x | Pieces |
|---|---|
| 2110, 2153 | `ma1_drv_in`, `ma0_drv_in` (`mal`), full height |
| 2199 | **north piece `tl4_w4068`**: from a pad (2563,2550) west along y 2553, corner (2199,2556), south to a contact (2197,3333). South of y 3371: `c4l3_co` (`tla`) |
| 2239 | `amr_eq_r3` (`tla`), y 3449-5646 |
| 2283 | y 2721-3126 and y 3188-3520 (`tla`); **y 3622-4126 `tl1_w3636`**; **y 4230-4474 `tl1_w4243`**; south of y 4914 `ma4_drv_in` (`mal`) |
| 2326 | `r3_hi_zero` y 2754-3347, `tla_w3417` y 3404-5551 (`tla`); **from a pad (2326,5978) south out of the strip: `tl1_w5978`** (run 6: on to a pad (2326,7779)). The poly that lies under it y 4533-4988 is **`tl4_w4068`** (below) |
| 2370 | **y 2843-3863 `rcs_mn3852`**; **y 3925-4300 `tl1_w4287`**; **y 4925-5459 and east to (2521,5459) `tl3_e3550`**; from (2365,5847) south it is `ck_out`'s trunk (`tla`), with **a second contact (2372,6061)** found here |
| 2414 | `rcs_c1` y 2972-5082, `rcs_in2` y 5182-5411 (`tla`); **y 6010-6207 `tl1_w6022`**; `lc_step` from (2412,6278) (`ur`) |
| 2457 | **y 2800-3690 `ck_out`**; **y 4012-5372 and east to (2521,5372) `rcs_x1`**; `clk_tl` from (2458,5587) (`tla`) |
| 2500 | **y 2886-4730 `rst_ck`**; **y 4882-5232 `rcs_e4`**, continuing as `tla`'s metal round to bus line C; **y 5924-6252 `tl1_w5936`** |

**North of y 2790** (traced: wiring only; `n3.png` 1.75x, `n4.png`-`n11.png` 2.2-4x, overlay
`n12.png`). No diffusion, no transistor: the plain olive areas are field. See Logic, "North
of y 2790".

**South of y 5640: the small cluster's west half** (traced; `sc0.png` 1.1x, `sc1.png` 2x,
`sc2*.png` 4x in four shots). Under the same rails (R1, thin W, R2 all run on south over the
foot and the small cluster and out of the strip at y 6350: `sc7.png`, `sc8.png`):

| y | What | State |
|---|---|---|
| 5330-5650 | the foot: poly rows only, under the rails (`tla`'s and this package's rows) | rails drawn |
| 5690-5935 | **a copy of the unit at y 4345-4590** (cell `tl1_ua`; findcell, clean shot: 0,+1345, score 0.91): inverter `tl1_w5706`, three-input gate `tl1_w5841` | **traced** |
| 5935-6175 | **a copy of the unit at y 4590-4800** (cell `tl1_ub`; findcell 1,+1344, score 0.94), with a VSS box of its own below (y 6123-6168, contact (2622,6145)): `tl1_w6022` | **traced** |
| 6183-6292 | three poly rows straight east under the rails: y 6186-6204 (`tl1_w6022`), y 6228-6246 (`tl1_w5936`), y 6272-6292 (`lc_step`, `ur`'s) | drawn to x 2817 |

findcell with `tla`'s five units and the wide NOR as masters finds nothing above 0.56 in
x 2440-2850, y 5600-6350. A VCC box under R2 at (2785-2835, 6065-6130) with a contact
(2805,6095) is closed towards the west (field between it and the pad (2742,6048)); a poly
leaves it east at y 6085-6110: an east load's, not drawn (Not done).

## Logic

### The gate that drives `rcs_e4` (y 4778-5000): traced

```
rcs_e4 = NOR(tl1_w4678, tl3_e3550)
```

- One diffusion: a part west of R1 (heavy outline x 2548-2600, y 4820-4975) and a part under
  R1 (to x 2664), between two VSS boxes of the rail: above (y 4778-4845, elongated contact
  ring (2620,4810); `u8c.png`, 4.2x: tan without a break from the contact down to the gate) and
  below (y 4950-5000, contact (2620,4982)).
- Two poly lines cross all of it: y 4843-4862 and y 4926-4946 (W/L 129/19 and 129/20: the
  widest pull-downs of the column, which fits a line with 17,000 px of wire; **2027-01-02, run 13**: the active area
  runs on through the gap east of R1 to x 2679 under both rows, "Run 13", piece A; 114 until then). The part
  between them is the node. That the part west of the rail and the part under it are one
  diffusion rests on the outlines running across the rail's edge, as in `tla`'s units (the
  etch line sits on x 2600); if they were two, both gates would still be on the node.
- Output: buried contact (concentric box 2550-2579, 4874-4914) with the poly y 4884-4904, west
  to a pad with a contact (2500,4894) under the north end of the metal x 2500. **That metal
  runs south into the pad (2497,5238) of `rcs_e4`** (`tla`: the gate pad of `rcs_in2`'s unit,
  from which `tla`'s metal goes on to (2565,5321) and bus line C). Evidence that it is one
  metal through the pad (tracing guide, trap 16): `tools/follow.py 2500 5000 S` goes through
  the pad to `tla`'s corner (2511,5330), and `N` ends at y 4892; `tools/tl1_prof.py 2500 5170
  2500 5275` (both metal shots): ring 15 px on the north side of the pad centre, 12 px on the
  south side, bright metal in chip 1 right up to the ring; `j1.png` (6x, both chips): the
  line's two edge lines run into the ring.
- Gate 1, `tl1_w4678`: the poly is an L. It comes down x 2434-2452 from a corner at
  y 4668-4688, where it arrives from the east (seen at 2.05x, 2.6x, 4.1x and 4.3x: `a4`, `a5`,
  `b3`, `u7a`, `u8a`). Its east end lies on a buried contact on the output node of the unit
  at y 4590-4800 (next section).
- Gate 2, `tl3_e3550`: pad with a contact (2370,4937) at the north end of a metal x 2370,
  south to y 5459, east to a pad with a contact (2521,5459); from there a poly row east along
  y 5450-5470 under the foot of the cluster. It is straight to x 3400 at 1.44x (`f2.png`) and
  goes on east into the second crossing field. Drawn to x 2817. Source not found.
- Load: the node runs east under thin W into a diffusion as tall as the VCC box under R2 (y 4847-4913; contact
  (2800,4882)), which the plate (one poly x 2732-2772, y 4829-4932) crosses: 66/40, a strong load. The plate's
  lower band and a box below it tie the plate to a tail of the node's diffusion. Read in run 10: "The wide NOR's
  load and its tie" below. (Until then: a strip of 28 under a plate y 4848-4914, the tab and the tie uncertain.)

So `rcs_e4` is high only while both `tl1_w4678` and `tl3_e3550` are low. `tl1_w4678` is the
output of the unit above (low when `rcs_x1` is high, or `rst_ck` and `tl1_w4360` are
both high, or `tl1_w4703` is high), so
`rcs_e4 = (rcs_x1 OR rst_ck AND tl1_w4360 OR tl1_w4703) AND NOT tl3_e3550`;
what those inputs are is not known.

### The unit that drives `tl1_w4678` (y 4590-4800) and its copy (y 3982-4215): traced

```
tl1_w4678 = NOT( rcs_x1  OR  rst_ck AND tl1_w4360  OR  tl1_w4703 )
tl1_w4070 = NOT( rcs_x1  OR  tl1_w3636 AND tl1_w3752  OR  tl1_w4287 )      (the copy)
```

**The question left by the first round** (is the tan rectangle at the east end of
`tl1_w4678`'s row a buried contact, or does `rcs_x1`'s row make a pass transistor there?)
**is decided: both features are there, and the transistor is a pull-down to VSS.**
What lies under the thin metal x 2557-2573 is a column of diffusion like the NOR units'
column, x 2553-2588:

- Profile down x 2563 in four shots (`tools/px.py col 2563 4525 4700 3 all`), clean shot:
  pink = field y 4567-4591 (188/121/128); a dark edge at y 4594-4597 in all four shots; tan
  y 4600-4618 (195/175/140); the salmon row of `rcs_x1` y 4624-4642 (240/170/126); tan
  y 4648-4657; a dark line y 4660-4666 (the top edge of the row `tl1_w4678` on the box); tan
  y 4669-4684 (200/178/134); the heavy bottom y 4687-4696; pink again from y 4700 and the row
  of `rst_ck` at y 4711-4726. So the row crosses a diffusion (tan directly above and
  below it), which is a transistor. The "pink between the row and the rectangle" of the first
  round is one sample of the row's own red outline.
- The column's top is tied to VSS: rows y 4607 and y 4612 (`tools/px.py row`): the clean shot
  is tan without a break from x 2559 to x 2583, the chip-2 stripped shot has red minus green
  +15 to +37 at x 2589-2595 (diffusion; field there is 0 or below, as in row y 4580), and the
  metal shots show plain ground between two edge lines (y 4596, y 4616-4620) from the column
  to the rail. It is an arm (y 4598-4616) onto the VSS box under R1 (y 4590-4640, contact
  (2628,4610): ring in the metal, speck in the clean shot, `p4.png`).
- East edge of the column: a dark line at x 2586-2591, y 4620-4670 in both metal shots and the
  chip-2 stripped shot, with field east of it (stripped shot at x 2595, y 4652-4664: green
  over red). `rcs_x1`'s row runs on over it to x 2598 and ends at the VSS box's edge.
- The node: below the row the column runs to y 4692. The row of `tl1_w4678` (y 4668-4688)
  ends on it in a box with a heavy outline on the west and south sides, x 2551-2575,
  y 4663-4692 (`p2a.png` 6.8x, `p3.png`): a buried contact. The thin metal above has no ring
  and no widening there (text map), so it is not on the box.
- From y 4670 the node widens east: the edge line y 4669 runs from x 2578 to the rail in both
  metal shots (`tools/textmap.py 2536 4636 2616 4800 3 --acid`), and below it the ground is
  plain down to gate 1's edge at y 4700. Column x 2589 (`tools/px.py col 2589 4640 4780 3`):
  y 4676-4700 is diffusion in the chip-2 shots (stripped 127/95/69, metal 171/133/86), the
  same as the diffusion between the two gates (y 4739-4745) and unlike the gate polys
  (blue 45-50 against 69-81). The clean shot is tan from the box to x 2588 in row y 4680. So
  the box, the gap and the diffusion under R1 at y 4668-4700 are one node.
- Under R1 and in the gap west of it (x 2580-2657), going down from the node: gate
  y 4702-4722 (`rst_ck`: the row from the pad (2499,4718) lies at y 4711-4726 under the
  thin metal and steps up in the gap), diffusion y 4722-4747, gate y 4750-4772 (from the pad
  with a contact (2555,4767): ring with a bright centre, green hole in the clean shot), then
  the VSS box of the wide NOR (contact (2620,4810)). Both gates end east of the rail in
  rounded ends at about x 2680 in the metal shots; gate 2's poly goes on under thin metal W
  (salmon at y 4745-4763 under it, where y 4700-4740 is pink) and east to about x 2762.
- The dark round spot at (2592,4738) in the gap between the gates is in the copy too, at
  (2592,4133); there is no metal over it. Taken as the gap's mark on the diffusion.

**`tl1_w4360`: the thin metal x 2557-2573, south piece.** `tools/follow.py` gives
(2563,4364)-(2565,4684) and then no metal for 24 px: the metal is dim (chip 2: 6-9 of 16)
from y 4687 to y 4711 over the box's heavy bottom edge and the row's top edge (tracing
guide, trap 22); from y 4714 it is bright again and its two edge lines run on into the pad
(2555,4767) in both metal shots (`p2m.png`), where it ends (bare ground from y 4789). Its top
end is a pad with a contact (2562,4361) (ring, bright centre, green hole: text map). The
follower's contact candidates on the way (y 4465, 4509, 4551, 4620) are the edges of the
rows and of the box underneath: no widening, no ring (`p4.png`). The top pad's poly runs east
along y 4353-4372, under R1 over field (pink above and below it there), through the gap
(where the gap's outline makes a ring on it at x 2660-2680), onto the output node of the
inverter of the unit above (next section): `tl1_w4360` = NOT `tl1_w4243`.

**The copy.** `tools/findcell.py 2535 4590 2790 4780` (clean shot) finds the unit again at
0,-608 with score 0.94, and the unit above it (2535-2790 x 4345-4585) at 0,-608 with 0.93. The
geometry is a cell (`tl1_ub`) placed twice; the overlay of the copy was checked on `o7.png`
(2.9x, clean shot and metal): VSS box with a contact (2620,4002), arm, `rcs_x1`'s row
y 4017-4036 (from the pad (2458,4026)), the box (2551-2575, 4055-4084), the two gates
(`tl1_w3636`'s row y 4104-4122 from the pad (2283,4113); the pad with a contact (2555,4159)),
the VSS box below with its own contact (2622,4188). Differences from the master, both at the
edges: the copy's stack ends on a VSS box of its own; and the poly on the copy's box is a
**stub** that ends in a round end at x 2532 (`q5.png`, 5x, three shots), where the master's
is the row of `tl1_w4678` going west. The copy's node `tl1_w4070` leaves by its load's plate only (to the
third gate of the unit above, as the master's also does). The north piece of the thin metal
(`tl1_w3752`, follow.py (2563,3756)-(2566,4172)) joins the pad (2562,3753), whose poly goes
east under R1 to a box (2660-2680, 3744-3764) (`q2.png`, 6x), and the pad (2555,4159).

**East of R1: a third pull-down and the load (third pass, 2026-11-17).** Read on both
copies singly, in four shots (`g1_*.png` 3.3x master and copy side by side, `g2_m_a.png`,
`g2_m_m.png`, `g2_c_a.png`, `g2_c_m.png` 5.5x, `g3_*.png` 4.3x, `g6_*.png` 4.55x side by side,
`g7_cvcc.png`; overlays `h1_m.png`, `h1_c.png`) and by profiles. The two earlier passes took
the transistor east of thin W for the load; it is a pull-down, and the load is at the
north end of the node's strip. Master coordinates; the copy is 608 px higher and agrees in
every item.

- **The node's strip.** From the box under thin W (x 2683-2716, y 4651-4697) a strip
  x 2697-2716 runs north to y 4622 and south to y 4734. `tools/px.py col 2706 4610 4802 4`
  (clean shot): tan without a break from y 4630 to y 4738 (172-204/151-181/111-139), the
  band y 4750-4762 (241-249/148-167/113-124: poly over a channel), tan again y 4774-4790,
  pink from y 4802. The copy (col 2706, y 4002-4194) reads the same.
- **The third pull-down, gate `tl1_w4703` (copy: `tl1_w4287`).** South of y 4734 the strip
  widens to x 2700-2743 (the inner outline curves from (2720,4725) to (2745,4735) in the
  chip-1 metal shot, plain ground inside; its east edge is the line x 2741-2745 that
  crosses the band) and the band y 4744-4766 crosses it: W/L about 43/22. The band is one
  poly with the pad (2742,4703) of the thin metal x 2742: pad (2725-2772, 4683-4724), a
  stem down the east side (x 2750-2772) and the band west to a rounded end at x 2682 under
  thin W (orange-brown without a break in the chip-1 metal shot, `g2_c_m.png`: the copy
  shows it best). The pad's top edge is closed (rounded corner (2772,4682)), with field
  between it and the plate (pink y 4668-4683 at x 2748; green in the chip-2 stripped shot).
  The band is not gate 2's poly (which ends at x 2670: review).
- **South of the band: VSS.** The diffusion ends in the heavy U outline at y 4797 and runs
  west along y 4782-4796, under thin W and through the gap, onto the rail's VSS box (the
  wide NOR's box (2600-2662, 4778-4845) in the master; the copy's own box (2600-2655,
  4170-4215)). `tools/textmap.py 2644 4764 2716 4804 2 --acid`: the chip-2 stripped shot is
  red over green without a break from x 2660 to x 2702 on rows y 4784-4794 and green
  (field) on rows y 4770-4780 and from y 4798; column x 2674 (in the gap) has the strip
  between dark edges at y 4784-4792 in the master and y 4177-4186 in the copy, like the
  node's strip at y 4680-4690. East of the U, x 2752-2768 is field in both stripped shots
  (row y 4786: khaki 160/145/100, red minus green 0 in the chip-2 shot): it does not reach
  the VCC box under R2. The earlier "salmon box that looks like a buried contact"
  (2718-2742, 4773-4800) is the part of this diffusion that thin W did not protect.
- **The load.** A plate x 2722-2772, y 4587-4666 under the thin metal x 2742 (three salmon
  bars with single edge lines between them at y 4618 and y 4650, which are the edges of the
  strip beneath, as in `tla`'s `rcs_in3` load). `tools/px.py col 2748 4584 4700 3`: the
  middle bar y 4623-4647 is 232-241/158-178/111-125 (row y 4635: up to 254/179/133), the
  colour of poly over a channel; the bars above and below are 212-223/153-166/107-124 and
  187-188/121-136/105-111, poly over field. The strip y 4622-4648 runs from the north end
  of the node's strip (tan at x 2696-2716 in row y 4635) to the VCC box under R2 (x 2778-2838,
  y 4525-4648, one box with one long contact ring y 4545-4640; `tla`'s box (2778-2842,
  4588-4627) with its contact (2812,4615) is its middle; the copy's box (to y 4042) has its
  own elongated contact ring (2793-2817, 3972-4022), drawn here, and is one with `tla`'s box
  (2785-2842, 3848-3925) above it). W/L about 26/50.
- **The tie (`?`).** The plate's top bar runs on west under thin W to x 2678, where a poly
  comes down into it from the third gate of the unit above (next section) (row y 4600:
  214-225/163-172/112-119 from x 2680 to x 2712, poly over field; dark red where neither
  thin metal protected it, x 2716-2728). Below its west end, beside the top of the node's
  strip, a box with a heavy outline (2673-2697, 4622-4648) in all four shots, in both
  copies; both metal shots are dark over it for 35 px (y 4612-4646), which is what a
  buried contact under a thin metal does (tracing guide, trap 22). Taken as the tie of the
  plate to the node (a tab down from the bar, the strip's top widened west, a buried
  contact). Not resolved at any zoom: drawn `?`, as the ties of the other loads here. The clean shot shows a green-yellow centre
  in the box (`w4_all.png`, 6.5x, both copies), which a buried contact under metal should
  not have: see Not done, thin metal W.
- **Thin metal W over the node**: W is bright and wide (x 2684-2704) over the node's box,
  y 4665-4692, with no ring in either metal shot and no green hole in the clean shot, in
  either copy. Not a contact by the tests of trap 22; nothing drawn. `tla`'s north piece
  of W "ends" at y 4002 exactly where the copy's dark stretch over the tie box begins
  (y 4006-4039): the follower's stop, not shown to be the metal's end (Not done).
- The copy's output: the poly on the copy's node box is a stub; `tl1_w4070` leaves by its
  plate's top bar to the third gate of the unit above (next section), as `tl1_w4678` does
  besides its row to the west.
- A second VCC box under R2 in the copy only, (2785-2832, 4062-4118) with a contact
  (2805,4090), closed towards the west (pink between it and the pad (2742,4095)): not part
  of this unit (an east load's, `tla`'s side); the master has field there. Not drawn.

### The unit at y 4340-4590 and its copy at y 3732-3982 (cell `tl1_ua`): traced

```
tl1_w4360 = NOT tl1_w4243                               copy: tl1_w3752 = NOT rcs_mn3852
tl1_w4703 = NOT( tl1_w4243 AND rst_ck  OR  tl1_w4678 )
                                copy: tl1_w4287 = NOT( rcs_mn3852 AND tl1_w3636  OR  tl1_w4070 )
```

Views: `u1_a.png`, `u1_m1.png` (4.1x, clean shot and chip-1 metal), `u2_a.png`, `u2_m.png`
(6x, four shots, y 4500-4608), `u3_a.png`, `u3_a2.png` (6x, both stripped shots, y 4338-4488),
`u4_all.png` (the west box, master and copy, three shots, 6.5x); overlays `v1_m.png`,
`v1_c.png` (4.1x, each copy singly). Master coordinates; the copy agrees item by item.

**The inverter (y 4345-4460).**
- Pull-down: the row y 4452-4470 (`tl1_w4243`, from the pad (2283,4462)) turns north at the
  rail's east edge as a vertical poly x 2651-2672 (run 5; first drawn 2653-2668) and crosses the diffusion between the
  rail's VSS box (2600-2650, 4403-4447, contact (2620,4420)) and the part under thin W.
  `tools/px.py col 2658 4376 4480 3`: one salmon band from y 4391 to y 4466 with two single
  edge lines (y 4400-4403, y 4439-4442: the diffusion's edges) and no field between; between
  the lines it is 245-254/177-187/120-132, poly over a channel, outside them 220-227/152-176,
  poly over field; the copy reads the same. Its top is a free rounded cap (y 4388). W/L 37/21
  (run 5: "The inverter's gate length" below; it was 37/15 as first drawn and 37/12 after a review).
- Node: tan under thin W, x 2672-2716, y 4403-4440 (row y 4422), and a column x 2690-2716
  north to y 4350.
- Output and tie: the row y 4353-4372 of the pad (2562,4361) (the thin metal x 2557-2573,
  `tl1_w4360`) lies on the column's top in a box with a heavy arch (2688-2720, 4350-4374):
  `tools/px.py col 2704 4338 4412 3` is tan (187-199/157-172/131-135), not salmon, on the
  rows where the poly is, in both copies: a buried contact. Drawn firm: the poly lies on the
  end of the diffusion (no diffusion north of it), which cannot be a gate.
- Load: the row runs on east into the stem (x 2722-2745, y 4352-4400) of a plate x 2722-2775,
  y 4395-4460 in the open (one orange L with one outline in the chip-2 stripped shot,
  `u3_a2.png`); the strip y 4412-4440 (two edge lines across the plate) runs to a VCC box of
  its own under R2 (2778-2834, 4410-4480; elongated contact ring about (2803,4447)).
  W/L 28/53.

**The three-input gate (y 4428-4595).**
- `tools/railprof.py 2604 2646 4380 4600`: diffusion y 4411-4450 (the VSS box), gate
  y 4451-4475 (`tl1_w4243`'s row), diffusion, gate y 4495-4519 (`rst_ck`'s row, from the
  pad (2499,4503)), diffusion y 4520-4566 (the node), gate y 4567-4590, diffusion (the VSS
  box of the unit below, contact (2628,4610)). The copy (`3772 3992`): the same, 608 higher.
- The node: under R1 (y 4520-4562); west of the rail to a buried contact (heavy box
  2552-2575, 4533-4560) with a poly on it, which in the master is a stub with a rounded end
  at x 2532 and in the copy is the row of `tl1_w4287` (y 3929-3949) from the pad (2372,3938);
  east through the gap and under thin W (`tools/textmap.py 2644 4512 2716 4566 2 --acid`:
  red over green without a break from x 2664 to x 2702 on rows y 4530-4554) and as a strip
  y 4527-4553 under the plate to the VCC box under R2 (the upper part, y 4525-4570, of the
  box that the unit below also uses; one long contact ring y 4545-4640).
- Load plate x 2722-2772, y 4487-4568, under the thin metal x 2742, whose top pad
  (2742,4496) is on the plate's top bar: `tools/px.py col 2748 4474 4592 3` gives the bar
  y 4489-4519, the bright bar over the channel y 4531-4549 (237-241/133-174/121-127) and a
  thin bottom bar y 4561-4567; pink field from y 4573. So **the thin metal x 2742 carries
  this gate's plate to the third pull-down of the unit below**. W/L 26/50.
- The tie (`?`): the top bar runs west under thin W to x 2683 (`px.py col 2695`: salmon
  y 4486-4495); below it a box with a heavy outline (2683-2708, 4500-4524), tan inside
  (y 4510-4519), on a tail of the node (tan again y 4525-4549). Drawn as a tab, a tail and
  a buried contact, all `?`.
- **The third gate (y 4565-4585) is the plate of the unit below.** Its poly has a rounded
  west end at x 2608 inside the rail, crosses the gap east of the rail and turns south at
  x 2680-2693 into the top bar of the plate of `tl1_w4678` (y 4587-4612).
  `tools/px.py col 2687 4552 4626 3`: salmon without a break from y 4567 to y 4609
  (217-230/147-168/105-121) in the master and from y 3959 to y 4001 in the copy. The gap:
  `tools/px.py row 4575 2650 2700 3 metal,metal1` is orange-brown at x 2665-2680 in both
  metal shots (155-165/102-124/51-61 and 135-144/71-87/38-48), where the same row through
  gate 2 of the unit below (y 4760, a known poly end) is plain ground (138-144/122-141/71-78);
  the copy (row y 3967) is orange-brown likewise. W/L 42/20.

**The pair.** Each of the two gates has the other's output on a pull-down: `tl1_w4703`
through the thin metal x 2742 onto the gate east of thin W in the unit below, `tl1_w4678`
through its plate's top bar onto the third gate here. With `tl1_w4360` = NOT `tl1_w4243`:

```
tl1_w4703 = NOT( rst_ck AND tl1_w4243      OR  tl1_w4678 )
tl1_w4678 = NOT( rst_ck AND NOT tl1_w4243  OR  tl1_w4703  OR  rcs_x1 )
```

While `rst_ck` is high, `tl1_w4678` follows `tl1_w4243` and `tl1_w4703` is its inverse;
while it is low the pair holds; `rcs_x1` high forces `tl1_w4678` low. The copy is the
same with `tl1_w3636` for `rst_ck`, `rcs_mn3852` for `tl1_w4243`, and its inverse output
`tl1_w4287` goes through the inverter at y 4215-4345 to be this pair's data: `tl1_w4243`
is the copy's `tl1_w4070` again. Since `tl1_w3636` = NOR(`rst_ck`, `ck_out`), the first
latch is open only while `rst_ck` and `ck_out` are both low and the second while
`rst_ck` is high: **`tl1_w4678` is `rcs_mn3852` taken through two latches in turn, with
`rcs_x1` clearing both** (traced, marked by the four `?` ties), and
`rcs_e4` = NOT `tl1_w4678` AND NOT `tl3_e3550`. What `rcs_mn3852`, `rst_ck`,
`rcs_x1`, `tl3_e3550` are was not known then (the fifth, the row y 2813, is `ck_out`: `tl4` runs 11-12): all five come from the east on poly rows.

**`tl1_w4287` and the wire `tl1` called w4095 are one net in the drawing** (the copy's node has the row of
`tl1_w4287` on its west box and its plate carries the thin metal `tl1_w4287`), but only
through the `?` tie of the plate: an assumption, recorded as an `@alias` line (merged by the refresh of 2026-11-29);
the names are not merged.

### The thin metal x 2742 (two pieces): traced

`tl1_w4703`: (2742,4496)-(2742,4703); `tl1_w4287`: (2742,3888)-(2742,4095) (follow.py:
(2740,4496)-(2741,4706), (2741,3890)-(2741,4100)). All four ends are contacts on poly pads
(mosaic at 3.9x in the metal shot and the clean shot, `m2_metal.png`, `m2_acid1b.png`: ring
with a bright centre, green centre on a salmon pad). The top pad is on the top bar of the
load plate of the three-input gate of `tl1_ua`, the bottom pad's poly is the gate of the
third pull-down of `tl1_ub`.

### The NOR at y 3558-3742: traced (a copy)

```
tl1_w3636 = NOR(rst_ck, ck_out)
```

`tla`'s `rcs_in2` unit moved by (-1,-1562) (findcell 0.92), checked on `c2.png` (3.3x, clean
shot and metal). Column x 2549-2591 between `tla`'s rail box (contact (2612,3550)) and the
box at y 3697-3742 (contact (2622,3722)). Gate 1: poly y 3582-3602 from a pad with a contact
(2500,3594) on the metal x 2500. Gate 2: poly y 3668-3688 from a pad with a contact
(2457,3678) at the south end of the metal x 2457. Output: buried contact (2547-2577,
3620-3652), poly west to a pad with a contact (2283,3636). Load to the VCC box (contact
(2803,3643)), which is the lower part of `tla`'s box (2785-2842, 3540-3612).

Where the output goes: metal x 2283, y 3622-4126, with pads at (2283,3894) and (2283,4113)
whose poly rows run east to the units at y 3740-3960 and y 4000-4215 and cross the diffusion
under R1 there: gate 2 of the three-input gate at y 3884-3904 (the first latch's enable)
and the series gate of `tl1_w4070` at y 4104-4122.

### The inverter at y 4215-4345: traced (a copy)

```
tl1_w4243 = NOT tl1_w4287
```

`tla`'s inverter `tla_w3505` moved by (0,+1041) (findcell 0.93), checked on `c1.png` (3.3x).
Rail gate: poly y 4275-4293 across R1 from a pad with a contact (2370,4287). Node under the
rail and west of it with the buried contact (2538-2582, 4229-4265); output poly y 4233-4253
west to a pad with a contact (2283,4243). VSS box below (contact (2622,4318)). The load's
strip runs onto `tla`'s VCC box (2785-2842, 4190-4262); the tie of the plate's tab is `?`
as in the master.

- Input: the metal x 2370, y 3925-4300, from a pad (2372,3938) whose poly row y 3929-3949
  ends on the buried contact (2550-2577, 3923-3954) on the node of the three-input gate of
  the copy of `tl1_ua`: `tl1_w4287` = NOT(`rcs_mn3852` AND `tl1_w3636` OR `tl1_w4070`).
- Output: metal x 2283, y 4230-4474, to a pad (2283,4462) whose row y 4452-4470 runs east
  across the stack of `tl1_ua` (gate 1 of the three-input gate) and north at the rail's edge
  as the inverter's gate (`tl1_w4360`).

### The third latch: the small cluster's west half (y 5690-6175): traced (a copy)

```
tl1_w5706 = NOT tl4_w4068                                          firm
tl1_w5841 = NOT( tl4_w4068 AND ck_out  OR  tl1_w6022 )             marked (the tie of its load)
tl1_w6022 = NOT( tl1_w5978  OR  ck_out AND tl1_w5706  OR  tl1_w5841 )   marked (likewise)
```

The cells `tl1_ua` and `tl1_ub` placed at (0,+1345). Evidence that it is a copy:
`tools/findcell.py` on the clean shot (scores in the Inventory); `tools/railprof.py 2604 2646
5650 6350` gives VSS box y 5756-5790, gate y 5797-5811, diffusion, gate y 5840-5854, node
y 5863-5910, gate y 5911-5924, VSS box, gate y 6049-6063, diffusion, gate y 6097-6113, VSS box
y 6124-6175: the master's stack 1345 lower; overlays of the placed cells on four shots at 4x
(`sc3Aa/m`, `sc3Ba/m`, `sc3Ca/m.png`) and with the rest at 2x (`sc12.png`); `tools/cellcheck.py`
(median ncc 0.95-0.97 clean shot, 0.94-0.95 metal, both cells). What goes where:

| Master's net | Here | How it arrives |
|---|---|---|
| `tl1_w4243` (data: gate 1 of the three-input gate, and the inverter's gate) | **`tl4_w4068`** | the row y 5793-5810 from the long wire down the west side |
| `rst_ck` (enable: gate 2 of the three-input gate; series gate of the lower unit) | **`ck_out`** | `tla`'s row y 5839-5859 from the trunk contact (2365,5847), and the row y 6054-6072 from the second trunk contact (2372,6061) |
| `rcs_x1` (clear: the pull-down west of the rail) | **`tl1_w5978`** | the row y 5969-5987 from the pad (2326,5978) |
| `tl1_w4678` (output, on the buried contact of the node's west box) | **`tl1_w6022`** | the row y 6013-6031 to the pad (2414,6022) |
| `tl1_w4360` (inverter's output, thin metal x 2557-2573) | **`tl1_w5706`** | follow.py: one metal (2563,5708)-(2568,6124), pad with a contact (2562,5706) to the pad (2555,6112) |
| `tl1_w4703` (other side, thin metal x 2742) | **`tl1_w5841`** | follow.py: (2740,5842)-(2742,6052); contacts (2742,5841) and (2742,6048) |

So the latch is **open while `ck_out` is high** (CLK low) and then `tl1_w6022` = `tl4_w4068`
AND NOT `tl1_w5978`; while `ck_out` is low it holds; `tl1_w5978` high forces `tl1_w6022` low.
Its output goes by the metal x 2414 (y 6010-6207) to the row y 6186-6204, which runs east
under R1, thin W and R2 and out of the strip (`sc11.png`, 2.9x, both stripped shots: straight,
no pad). Like the other two latches it is **marked**: the cross-coupling runs through the
`?` ties of the two load plates.

Read at the copy's edges, where a copy can differ:
- **`ck_out`'s row ends at the rail's east edge** (x about 2658), as the master's enable row
  does. `tla` had drawn it on to x 2735 and onto the pad (2745,5842), which would have put
  `ck_out` on the load plate of `tl1_w5841`. `tools/px.py row 5839|5843|5849 2646 2702 3
  metal,metal1,acid`: at x 2667-2676 (the gap between R1 and thin W) both metal shots are plain
  ground (148-161/109-148/75-81) and the chip-2 stripped shot is field-coloured (147/147/90),
  the same numbers as the master's rows y 4494-4504; mosaic of the three copies in four shots,
  `sc4.png`. Corrected in `trace/tla.txt` (commit ee9c0d0).
- The poly on the west box of the upper unit's node (2552-2575, 5878-5905) is a **stub** with a
  rounded end at x 2535, as in the master (`sc5.png`, 4x, three shots).
- The stack ends on a **VSS box of its own** (tan x 2600-2650, y 6123-6168, contact
  (2622,6145): ring in both metal shots, speck in the clean shot; `sc6.png`). R1 does not end
  there (it looks so at 4x because the contact's ring is at its edge): it runs on south.
- The VCC box of the two loads (x 2778-2838, y 5870-5993) has one elongated contact ring
  (x 2790-2815, y 5885-5985), drawn as one contact (2803,5935).
- **Thin metal W over the lower unit's tie box** (y 5952-5992): dark, as over the other two
  copies' (Not done, thin metal W). What the earlier survey took for W's south end is this.

### The tracks beside the small cluster (y 5900-6350): traced (wiring only)

`s1.png` (2.05x, metal and clean shot), overlay `o3.png`.

- **`ck_out` has a second contact on its trunk metal x 2370**, at (2372,6061), 214 px below
  `tla`'s (2365,5847): ring on the line in the metal shot, pad with a green centre in the
  clean shot. Its poly row runs east along y 6054-6072: the series gate of the third latch's
  lower unit.
- `tl1_w5978`: pad (2326,5978), row east y 5969-5987 (the third latch's clear); the metal
  x 2326 goes south out of the strip (not followed).
- `tl1_w6022` (the third latch's output): metal x 2414, y 6010-6207, joins two rows:
  y 6013-6031 (from the latch) and y 6186-6204 (east out of the strip).
- `tl1_w5936`: metal x 2500, y 5924-6252. The top pad's row runs **west** along y 5926-5944
  under all the tracks to a corner at (2094,5935) and turns north beside MA1's metal
  (`s2.png`; followed in run 5: "`tl1_w5936`: up the west margin"); nothing leaves the pad
  eastwards (`sc5.png`). The
  bottom pad's row runs east along y 6228-6246, under the rails and out of the strip
  (`sc11.png`). It only passes the small cluster.

### North of y 2790: wiring (traced)

Views: `n3.png` (1.75x, clean shot and metal), `n4.png` (2.7x, both stripped shots: the L's),
`n5.png` (3x, three shots: the rows under the two wide metals), `n6.png` (4x: the corner under
`tla`'s metal), `n7.png` and `n10.png` (3.4-3.6x: the pads at the east edge), `n8.png` (2.9x:
the lower corner), `n9.png` (2.2x: the rails), `n11.png` (3x: the north-west corner); overlay
`n12.png` (2x, chip-2 stripped shot).

- **`rcs_c1`'s poly line** (`tla` drew it from x 2330 east; its notes' Not done): it runs on
  west along y 2977-2995 to x 2258, north at x 2258-2274 to y 2713, east along y 2713-2728 to
  x 2420, and north at x 2405-2420 out of the strip at y 2500. Orange without a break in the
  chip-2 stripped shot. `tla`'s metal of `rcs_u3288` (y 2727, x 2283) lies half on it along
  both legs of the upper corner, with no pad and no ring, the metal evenly bright (`n6.png`):
  two nets (tracing guide, trap 13). It passes under the metals x 2283 and x 2326 at y 2986
  and under `tl4_w4068`'s metal at y 2553 without a pad. So `rcs_c1` = NOR(`rcs_a2`,
  `rcs_b1`) goes somewhere north of the strip.
- **Two nested L's**: polys from the north at x 2448-2463 and x 2493-2508 turn east into the
  rows y 2627-2645 (`tl1_w2637`) and y 2582-2600 (`sl_eq_r5_n`), which run under R1 and the
  second wide metal over field, without a pad. `tl1_w2637` ends on a pad with a contact
  (2827,2637) at the strip's east edge with a metal going on east along y 2630-2645;
  `sl_eq_r5_n` goes on to a pad with a contact at about (2867,2595), 50 px east of the strip
  (not drawn), also with a metal going east.
- **`tl4_w4068`'s row** (y 2543-2560) from its pad (2563,2550): east under R1 and the wide
  metal to a pad with a contact (2826,2553); a metal goes on east along y 2545-2562. So the
  third latch's data comes from the east along y 2553.
- **`ck_out`'s row** (y 2803-2821) ends on a pad with a contact (2830,2811), a metal going
  on east along y 2803-2820 (`n10.png`). The rows of `rcs_mn3852` (y 2857) and `rst_ck`
  (y 2899) go on east as poly, the second under the wide metal's east arm.
- **R1** (x 2600-2650) is one rail from `tla`'s piece (y 3000) up to the strip's north edge;
  no contact under it here.
- **A second wide metal x 2733-2785 is VSS**: it and R1 are legs of one metal plane whose
  lower edge is at y ~2506 (review; `review4-1/k2.png`); from the north down to y 2955, where
  it turns east along y 2905-2955. It was first named `tl1_w2930` as a net of its own; both
  legs had been drawn to end at y 2500, 6 px short of the plane's edge.
- **The poly along the strip's north edge** (y 2498-2515; first given a name of its own): from a pad
  with a contact (2064,2507), 36 px west of the strip, east under the MA metals to a corner at
  x 2372-2388, where it turns north out of the strip. Run 5: the pad's metal is the north end of
  the wire up the west margin, so this poly is `tl1_w5936`.
- Not layout: a khaki blob with an outline at (2535-2562, 2650-2700) in the clean shot only
  (the chip-2 shots have a small dark mark at (2545,2680)); the dark dot (2628,2562) on R1 in
  the clean shot and (2628,2605) in the chip-2 metal shot (different places: dirt).

### `tl4_w4068`: a long wire from the top of the strip to the small cluster (traced, part `?`)

One net, about 4,700 px; its south end is the data input of the third latch (two gates:
(2657,5766) and (2614,5806)); at its north end it leaves the strip eastwards by a metal:

1. a pad with a contact (2826,2553) at the strip's east edge, from which a metal goes on
   east; its poly runs **west** along y 2543-2560 under the wide metal and R1 to a pad with
   a contact (2563,2550) (`n5.png`, `n7.png`);
2. metal west along y 2553 to a corner (2199,2556) and south at x 2199 to a contact
   (2197,3333) (`tools/follow.py`: one piece; overlay `o4.png`);
3. that contact's pad is a bulge on a vertical poly x 2170-2187 (free stub above it to y 3282,
   `w1.png` 3.1x, `r2.png`), which runs south to y 4550, east along y 4533-4550, **south under
   the metal x 2326** (the "poly of another net" of `tla`'s notes: no pad, no ring), west along
   y 4972-4988, south at x 2134-2149 to y 5810, and east along y 5793-5810 into the small
   cluster (`r1.png`), where it is gate 1 of the three-input gate under R1 and, turned north
   at the rail's east edge, the gate of the inverter (the third latch, above).

Evidence: the five corners at 2.3x (`r2.png`), the horizontal pieces and the piece under the
metal at 2.05-2.15x (`a4`, `a5`, `s3`, overlay `o5.png`). The three long stretches (x 2170-2187
y 3355-4535; x 2134-2150 y 4995-5795; the row y 5793-5810) were seen only in a 1.9x mosaic
(`v1.png`) and at 1.8x: they are alone in bare field, with nothing beside them to step onto,
but they are drawn `?P`, so the wire as one net is **marked**.

### `tl1_w5936`: up the west margin to the north edge (traced, run 5; no `?`)

The row y 5926-5944 from the top pad of the metal x 2500 was drawn to x 2110 with "a corner
and north, not followed", and a "second vertical poly x 2137-2147" stood in Not done. They are
two stretches of one wire, which ends on the west end of the poly along the strip's north
edge. South to north (views in `cache/scratch/tl1/`; the profiles are `tools/px.py`, clean shot
unless said):

| # | Stretch | Evidence |
|---|---|---|
| 1 | corner (2094,5935): the row's west end turns north | `w_h.png` 3.6x, three shots: the vertical comes down into the row; field west of x 2085 |
| 2 | poly x 2087-2100 north to y 4950, in the gap between `ma3_drv_in`'s metal (x 2061) and `ma1_drv_in`'s (x 2110) | `col 2093 4960 5946 6 acid1b,acid`: poly (R > 195, G > 135) at every sample except y 5182-5188 (a dot of dirt in the clean shot; the chip-2 values do not change there) and y 5240-5290, where dirt covers the west half (`col 2097 5176 5300 6`: 213-229 throughout); rows at y 5000, 5200, 5400, 5600, 5800, 5900: bright x 2088-2098 |
| 3 | corner, poly west along y 4950-4966 to a pad with a contact (1978,4957) | `w_d.png`, `w_d2.png` 3.4x, four shots: ring in chip 2's metal, pad x 1964-1998, y 4942-4973 with a green centre; `row 4958 1990 2106 4`: poly, dark only at the two gaps between the metals; no metal south of the pad |
| 4 | metal x 1980 (12 wide) north to a pad with a contact (1979,4200) | `tools/follow.py 1980 4230 S --trace`: `M 1980,4230 y4964 w=12`, one piece. Its one contact candidate, (1978,4722), is dirt: `w_g.png` 4x, four shots: the metal runs through, a dark mark on its east edge in chip 2, an arc of debris in chip 1, plain field under metal in the clean shot, nothing in the chip-2 stripped shot |
| 5 | poly east along y 4190-4206 under `ma2`, `ma3`, `ma1` to x 2144, corner, north along x 2129-2144 in the gap between `ma1_drv_in`'s metal and `ma0_drv_in`'s (x 2153) to y 3193 | `w_f.png` 3.6x three shots (pad: ring, green centre), `w_s.png` 2x; `row 4198 1990 2152 4`: poly, dark at the three gaps; `col 2137 3206 4204 6`: poly at every sample but one (dirt, about y 4130); rows at y 3300, 3600, 3900, 4150: bright x 2130-2142, edges 2128 and 2144. The corners lie in the gaps' open slivers, where the clean shot is dark: `col 2128 3176 3232 3 metal,acid,acid1b` and `col 2128 4170 4216 3`: poly-brown in chip 2's metal shot (about 145/95/45) from the bar into the vertical at both, the outer edge line at y 3188-3194 and y 4209-4212, field beyond |
| 6 | corner, poly west along y 3193-3208 to a pad with a contact (2068,3200) | `w_n.png` 3.4x, three shots: ring, green centre; one outline round bar and corner. `ma3_drv_in`'s metal ends 50 px lower, on its own contact (2063,3268) (`mal`) |
| 7 | metal x 2064 (12 wide) north to a pad with a contact (2064,2507) | `follow.py 2065 3180 N --trace`: `M 2064,3180 y2506 w=12`, one piece, no contact candidate |
| 8 | the pad is the west end of the north-edge poly (drawn before from x 2100) | `w_e.png` 3.6x: ring with a bright centre, pad x 2050-2088, y 2492-2520 with a green centre, poly east without a break (`row 2506 2084 2110 4`); no metal north of the pad |

Overlay `o_all.png` (3-3.6x, metal and clean shot at the four pads). Sweep of the margin
x 2040-2310, y 2480-6370 with `tl1`, `tla` and `mal` outlined on the clean shot (`w_sv.png`, 1x):
nothing else there is undrawn.

Before the rename the extraction reported one net at (2064,2854) carrying both names, the
row's and the north-edge poly's; no item on the path is uncertain (`tools/unsure.py` lists
nothing new), so the north-edge poly's name was merged into `tl1_w5936` with `tools/rename.py`
(glossary, Former names).

**Outside the strip.** The pads (2064,2507), (2068,3200), (1979,4200), (1978,4957), the two
metals and the poly west of x 2100 lie 0-140 px west of the strip's edge, among the MA driver
lines, where no package has drawn anything but those lines (`mal`). They are drawn here because
the wire begins and ends in this strip.

**What it is** (believed): the buffered output of the third latch (`tl1_w5936` = NOT `tl2_w6070`
= `tl1_w6022` again), taken round the whole first cluster to the band north of the strips. The
latch is open while `ck_out` is high and takes `tl4_w4068`.

### The inverter's gate length in `tl1_ua` (run 5; re-read item R35)

`tl4` found on its copy that the inverter's vertical gate is about 22 px long where the cell
had 12 (`P 2651,4388:2663,4470`, from a review that read the bright band of the clean shot).
At the master, `tools/tl1_band.py` (the mean over the band's rows, so that edge lines stand
out; R/G/B and red minus green):

| Rows | Clean shot | Chip-1 metal, x 2664-2672 | Chip-2 metal |
|---|---|---|---|
| the gate band, y 4408-4432 (`x 2642 2690 4408 4432 2`) | red outline x 2650-2654; bright 227-249/131-174 x 2654-2662; dark x 2666-2668; 118-143/73-87 x 2670-2674; 190/134 at x 2676, tan from x 2678 | 133-153/80-100/38-49, red minus green +45 to +54 | brown x 2662-2670, **dark 77-92 at x 2674-2678** |
| reference, the third gate's poly crossing the same gap over field, y 4568-4582 | - | 127-135/71-83/36-46, +52 to +57 | 151-157/111-124 at x 2666-2676: no dark line |
| reference, the node's diffusion crossing the gap with no poly, y 4530-4550 (and `tl1_ub`'s, y 4674-4694) | - | 137-146/103-110/63-72, +31 to +35 (109-116/82-87/56-59, +27 to +29) | 142-164/126-136 at x 2666-2676: no dark line |
| reference, field, y 4474-4488 | green (red minus green -3 to -34) x 2662-2682 | 118-137/103-123/64-77, +13 to +17 | 147-164/132-150: no dark line |
| the cap, y 4390-4398, and the row's east end, y 4455-4467 | salmon to x 2668 / 2664, green field from x 2672 / 2670 | - | dark 69-81 at x 2674-2676 (cap), 77 at x 2674-2676 (row end) |

So the gap x 2664-2672 on the gate's rows has the colour of poly in the chip-1 metal shot (as
on the third gate, unlike on both diffusion references), and an edge line at x 2674-2678 that
the reference rows do not have closes it in both metal shots, at the cap and at the row's end
as on the band. The dark line at x 2656-2660 of the metal shots is on every row, field
included: R1's edge, not a poly edge. The clean shot's bright band stops at x 2662 because
R1's protected margin stops there; in the gap it shows only the dark bar of trap 2. The gate is
x 2651 to about 2672-2675: drawn `P 2651,4388:2672,4470`, 37/21 (view `g_inv.png`, 6x, four
shots). Sizes only: `tools/sameconn.py` shows no connection changed by it.

### `tl1_w5978`: south to the MA output stages' common line (traced, run 6; one `?M`)

Tom Seddon, on Claude Fable 5.2, 2026-11-29 from 01:50 +0000. Piece `frc0`. Views in `cache/scratch/tl1/`: `r6_s1`,
`r6_s2`, `r6_s3` (1.5x, every package outlined), `r6_x1`, `r6_x2` (3x, four shots: the crossing of the clock
generator copy), `r6_row1` (2x), `r6_p2` (2.9x, four shots), `r6_m0a` (3x, three shots), `r6_pad0`, `r6_g1`
(5.5x and 6.5x: too blurred to decide anything; the numbers did), overlays `r6_ov1`, `r6_ov2`. Every number
below is in `cache/scratch/tl1/survey.md`, "run 6", with its command.

| # | Stretch | Where | Read from |
|---|---|---|---|
| 1 | thin metal, 13-14 wide | x 2321-2334, from the strip's edge (y 6350) to y 7757 | both chips pass the metal test without a gap longer than 12 px (`tools/tl5_tracks.py v 2326 6300 7860`); eleven widths (`r6_centre.py`) |
| 2 | pad with a contact | (2326,7779); pad x 2309-2346, y 7762-7796 | ring and bright centre in both metal shots, green hole in the clean shot inside the poly (`tools/textmap.py 2290 7745 2365 7812 3 --acid`) |
| 3 | poly row | y 7770-7790, x 2340-2684 | orange between two edge lines in both metal shots in the open (`tools/px.py col` at x 2400, 2540, 2580, 2669); no branch (`tools/eof_tee.py h 7770 7790 2348 2676`: none on either flank) |
| 4 | pad with a contact | (2697,7780); pad x 2678-2717, y 7762-7796 | as pad 1 (`tools/textmap.py 2590 7745 2740 7812 3 --acid`) |
| 5 | thin metal, 13-14 wide | x 2690-2703, from the pad south; drawn to y 8255 | `r6_centre.py 2678 2712 ...`; `tools/tl3_thin.py 2690 2704 7790 8300 --thr 176 --min 8` |
| 6 | tab onto `mal`'s pad `rst_ma` | the cell's own metal, x 2702-2754, y 8214-8250 in this copy; contact centre measured (2729,8227) | `tools/px.py row 8226 2682 2752 2`, `r6_tabs.py`, against the RA master (`tools/px.py col 14158 4296 4366 2`) |

What decides each connection:

- **Stretch 1 has no contact on its way over `ur`'s clock generator copy** (y 6918-7500: `wl_ckgen` placed at
  -8828,-1171). It crosses two diffusion bands (y 7000-7150, 7255-7430) and seven gate rows. At 3x in four shots
  (`r6_x1`, `r6_x2`) the metal keeps one width, there is no ring and no pad, and the clean shot under it is tan,
  salmon or pink with no hole. `tools/follow.py`'s five contact candidates (y 7081, 7150, 7292, 7371, 7438) and
  the two places where the clean shot reads green on the centre line (y 7146, 7432) are the edge lines of the
  bands: 6 px tall and as wide as the whole map, x 2311-2350 (`tools/textmap.py 2302 7126 2352 7166 3` and
  `2302 7416 2352 7446 3`). `tla`'s metal x 2457, two tracks east, crosses the same cell the same way.
- **The row has no contact under what crosses it.** `ck_out`'s metal (x 2362-2377), `clk_tl`'s (x 2452-2464) and
  the VSS rail (x 2608-2660) pass over it; under each the clean shot is poly without a hole and each metal keeps
  its width with no ring (`tools/textmap.py 2350 7757 2476 7802 3`; the rail in the map of pad 2).
- **The row reaches pad 2 through the gap between the rail and the pad** (x 2662-2676): orange in both metal
  shots (chip 2 156-164/102-128/53-63, chip 1 162-163/77-90/40-49; bare ground beside it 158/133/84 and
  150/113/79), red over green by 26-35 in chip 2's stripped shot; the clean shot's dark bar there is the gap
  between two metals (trap 2).
- **Pad 2's metal leaves south only, and `ur`'s slave-clock metal on the same track is another metal** (trap 33).
  `ur` draws `lc_ck_s`'s metal x 2686-2706 down to y 7722. It ends there: bright to y 7724, an end line at
  y 7728, bare ground y 7736-7756 (chip 2 160-165/137-141/84-91, chip 1 129-152/113-125), then pad 2's ring from
  y 7760 (`tools/px.py col 2696 7700 7800 4`; `tools/tl5_tracks.py v 2696 7650 7900`: no metal in either chip
  y 7724-7778). West of the pad is the open row, east bare ground.
- **Stretch 5 over the tie of `clk_tl`'s load, y 7889-7945: drawn uncertain** (trap 27). The line crosses the
  node band of `tla`'s inverter (y 7868-7893: two 9 px bars) and then lies over the west end of the load's tie
  (`tla`'s `D 2700,7890:2725,7930` and box; chip 2's stripped shot is red at x 2692-2707, y 7910-7940, so the
  structure reaches further under the metal than `tla` draws it). Dark across the whole width for 22 and 18 px
  in both metal shots; a dim patch (R 144-190) at x 2698-2701, y 7919-7928 in chip 2 only; the clean shot
  greenish at x 2695-2701, y 7913-7940. No ring, no bright centre, no widening, and the metal is there on both
  sides (bright from y 7946). A contact here would put this line on `clk_tl`'s inverter's output.
  **Firm since run 15 (2027-01-02): one metal, `M`** (Logic, "Run 15", piece A); the "greenish" patch is the box's west
  ring under the metal, and `tla` has since drawn the box where it lies (`B 2698,7906:2722,7935`).
- **Stretch 5 over a lengthwise poly of copy m0, y 8040-8116: one metal** (trap 19). (Runs 6-8 called this poly "node a's poly column"; it is the middle leg of the Z-shaped gate poly of the cell's inverter 2 (net `ral_n1_m#`; `ral`'s `P 14247,4353:14344,4374`, which `mal` places at x 2682-2703 under the line), and node a's bar lies east of the line at x 2712-2734: review round 8. Wherever these notes say "node a's column" under the line, read that leg.) On the centre line
  neither chip passes the metal test for 77 px; across the whole width one chip or the other shows yellow metal
  at every height (chip 1 171-180/152 at y 8060, chip 2 184-198/149-172 at y 8085, x 2690-2696), and the clean
  shot is salmon (234-253/147-184) on the column under it. `ral`'s cell has this poly "under the line's metal
  without a contact"; nothing here says otherwise (no ring, no hole).
- **The pad `rst_ma` is a tab of the line.** `ral_cell` draws the pad's metal as a box that reaches the
  line (in the RA band the line is `rst_cnt`'s metal y 4353). Here the row through the pad's centre reads, from
  the line east: the line's core x 2690-2696 (chip 2 181-204/133-188), a dark bar x 2700-2704 (80-101), a dim
  stretch x 2706-2710 (chip 2 125-135/72-88, chip 1 120-145/91-133), the ring's west side x 2712-2718 (80-120)
  and the bright centre x 2724-2734. The RA master, read with the same command along the same line, has the same
  sequence: centre, ring (61-96), tab (153-198), bar y 4348-4354 (the edge of the field island under the gate
  strip), line. The ring's other three sides are 32-60: nothing else leaves the pad. In this copy the tab is the
  dimmest of the first eight; in m1 (chip 1 180-204/151-174), m2 (chip 2 196/172-183, and no bar: 136/124 at
  the least), m3 (chip 2 185-199/150-177) and m7 it is plain metal (`r6_tabs.py -5`). Drawn without `?`: the
  line overlaps the cell's box, and a short piece `M 2697,8229 x2714 w=30` makes the overlap clear.

**Logic.** With the join, `ral_n1_m0` = NOR(`ral_a_m0`, `tl1_w5978`), and `tl1_w6022` = NOT(`tl1_w5978` OR
`ck_out` AND `tl1_w5706` OR `tl1_w5841`) as before: one signal clears the third latch (the one that gates R5's
match) and forces `ral_n1_m0` low, which sets MA0's output stage. `tools/unsure.py` lists `tl1_w5978` =
`rst_ma` as joined only through the `?M` of y 7889-7945; the names are gathered by `@alias tl1_w5978
rst_ma`, not renamed (trap 17). **Believed, not traced**: the same metal passes the tabs of the other
thirteen copies (`ral`'s Not done 3 saw it at y 10250-11350 with tabs to m4 and m5) and is the metal of the pad
(2700,15999) that `bl0` run 7 drew `rst_ma` = NOT `rst_n` onto: then this is the reset, as it is for the
other two latches of the strip (`rcs_x1`).

### `tl1_w5978` south of y 8255: the force line's driver is `rst_ma` (traced, run 7; no new `?`)

Tom Seddon, on Claude Fable 5.2, 2026-11-29 from 02:29 +0000. Piece `frc1`. Views in `cache/scratch/tl1/`: `r7_s1`
(0.85x survey), `r7_e1` (2.9x: the north metal's end), `r7_w1`, `r7_w2` (1.14x: the two rows), `r7_p4` (4x, three
shots: the corner pad), `r7_m1` (2.8x, three shots: copy m1), `r7_mosM`, `r7_mosC` (1.3x mosaics of the line through
copies m0-m8, metal and clean shot), `r7_g56` (2.8x, three shots: chip 1's damage), `r7_t8` (5x: too blurred to
decide anything), overlays `r7_ov1`-`r7_ov4`. Every number below is in `cache/scratch/tl1/survey.md`, "run 7", with
its command.

| # | Stretch | Where | Read from |
|---|---|---|---|
| 4 | thin metal, 13-14 wide, on south from run 6's end | x 2690-2703, y 8255-13830 | `tools/tl3_thin.py 2690 2704 8250 13860 --thr 176 --min 14`; the mosaics; `tools/textmap.py` at one place of each kind |
| 4a | tabs onto the pads the tabs that `mal` called frc_m1..frc_m8 | the cells' own metal boxes; rows through the pads at y 8833, 9440, 10048, 10699, 11306, 12108, 12802, 13454 | `cache/scratch/tl1/r6_tabs.py -5`; `tools/textmap.py 2666 9400 2750 9496 3 --acid` (m2) |
| 5 | pad with a contact: **the north metal's end** | (2697,13852); pad x 2677-2720, y 13837-13866 | `tools/textmap.py 2654 13812 2744 13906 3 --acid`; `r7_e1` |
| 6 | poly row west | y 13844-13861, x 2296-2684 | `tools/px.py col` at x 2670, 2575, 2535, 2430, 2385, 2300; `tools/px.py row 13853 2294 2322 2`; `tools/eof_tee.py h 13844 13861 2304 2674`: no branch |
| 6a | pad with a contact | (2282,13854); pad x 2266-2301, y 13837-13867 | `tools/textmap.py 2246 13818 2342 13884 3 --acid` |
| 7 | thin metal, 13 wide, south; corner east | x 2279-2292, y 13866-14779; y 14779-14794 to x 2309 | `tools/tl5_tracks.py v 2285 13860 14800`, `tools/tl3_thin.py 2277 2293 13868 14776 --thr 176 --min 10`, `r7_side.py 2285 13870 14800 --reach 40` |
| 7a | pad with a contact | (2326,14785); pad x 2314-2348, y 14770-14799 | `tools/textmap.py 2264 14752 2366 14812 3 --acid`; `r7_p4` |
| 8 | poly row east | y 14777-14792, x 2340-2686 | `tools/px.py col` at x 2355, 2470, 2560, 2640; `tools/eof_tee.py h 14777 14792 2352 2674`: no branch |
| 8a | pad with a contact | (2697,14785); pad x 2680-2716, y 14768-14800 | `tools/textmap.py 2654 14746 2744 14818 3 --acid` |
| 9 | thin metal, 13 wide, south onto `bl0`'s metal | x 2692-2705, y 14797-15972 (`trace/bl0.txt`: `M 2700,15972 y16026 w=12`, pad (2700,15999)) | `r6_centre.py 2678 2716 14810 .. 15950`; `tools/tl3_thin.py 2690 2704 14796 15990 --thr 176 --min 12` |
| 9a | tab onto the pad `rst_ma` | row through the pad at y 15578 | `r6_tabs.py -5` |

What decides each connection:

- **Stretch 4 has no contact but the tabs.** At threshold 176 across the whole width it is dark in both metal shots
  at 23 places, each 14-24 px, and every one is one of three things that repeat in each copy (pad rows at y 8232,
  8838, 9445, 10053, 10704, 11311, 12113, 12807, 13459; the mosaics show the same passage in all nine copies):
  (a) 143 px south of each pad's row (y 8375, 8981, 9589, 10196, 10847, 12256, 12950; 13-16 px, least 32-46): a
  double edge line that crosses the whole text map, 30 px beyond the metal on both sides (`tools/textmap.py 2666
  8358 2732 8402 3 --acid`: 1-4 from x 2666 to x 2729 at y 8376-8388, the north edge of a poly row that begins at
  y 8385), with the metal bright on both sides: an edge underneath (trap 3), not a box. (b) At the pad's row
  (28 to 10 px north of it, on it, and 26 to 48 px south): the two edge lines of the poly that lies under the line
  there, which cross the whole map, and the line dim between them on that poly (chip 2 112-170; the clean shot
  salmon under it, (R-G)/8 = 9-12 at x 2681-2696: protected, so metal was there; trap 19). (c) The Z gate's middle leg (the poly called node a's
  column until review round 8), 192 to 116 px north of each pad's row (dim, 99-159), as in m0 (run 6). **(d) A fourth kind, which the whole-width test does not list (found by review round 7)**:
  267 to 317 px south of each pad's row (y 8498-8549, 9105-9156, 9714-9764, 10320-10371, 10971-11021, 11578-11628,
  12380-12432, 13075-13126, 13726-13776, and 15850-15902 after m9) the line's west two thirds are dark in both
  chips for 45-50 px and only x 2699-2705 stays bright (`tools/px.py row 9130 2676 2718 3`: chip 2 168-191 at
  x 2700-2703, chip 1 163-187; `row 11000 ...`: chip 2 124-146, chip 1 164-194): the line lies there on the west
  diffusion edge of a small unit east of it that no package has drawn (x 2664-2760; it is the place where, at
  m0, the line lies over the tie of `clk_tl`'s load and is drawn `?M`). Here the metal is seen through the whole
  stretch in one chip or both, it keeps its east edge, and the clean shot is protected at x 2684-2711 with no
  hole (the reviewer's `review-7/u3.png`, 6x, three shots): no ring, no pad, no widening, read as no contact and
  drawn firm. None of the four kinds has a ring, a bright centre in a ring, a hole in the clean shot or a
  widening.
- **The clean shot is green on the line's centre at y 12549-12564, 12585-12600, 13154-13166, 13190-13211 and
  fringed at y 11500-11700; none is a contact.** At the first four both metal shots are bright (C-E) at full
  width with no ring (`tools/textmap.py 2672 12540 2726 12612 3 --acid`, `2672 13142 2726 13220 3 --acid`), and the
  green lies between two brownish rims of the protected strip: the clean shot's interference colours in this part
  of the column, where it is green outside the strip too. At y 11540-11690 chip 1 is damaged on this track (its
  metal shot dark and blistered, its clean shot fringed green and pink); chip 2 shows the line whole (`r7_g56`).
- **The tabs.** In every copy the row through the pad reads as in m0: the line's core x 2690-2696, a bar
  x 2700-2704 (chip 2 87-136, chip 1 63-97), the tab x 2706-2712, the ring's west side x 2714-2718, the bright
  centre x 2722-2734. The tab is bright in one chip or both in every copy (m1 chip 1 180-204; m2 chip 2 196, chip 1
  174-195; m3 chip 2 185-199; m4 chip 2 171-178; m5 chip 1 169-177; m6 chip 1 167-189; m7 chip 1 145-184; m8 chip 2
  144-176, chip 1 dark there; m9 chip 2 159-185, chip 1 176-206). The bar is an edge underneath, inside the
  line's own width: it is a dark line x 2700-2708 that runs north-south well beyond the pad's row (at x 2703 in m2
  from y 9418 to y 9482 and on, `tools/px.py col 2703 9410 9482 4`), the east edge of the force pull-down's
  diffusion, which is the edge of the pad's field island as `ral_cell` documents it; the pad's poly crosses it
  as one piece (the cell's gate strip). Run 7 first wrote this bar up as "a field gap of about 7 px between two
  polys", from chip 2's stripped shot reading green on two columns: wrong (trap 34: dark edge pixels read like
  field there), and taken literally it would cut each pad off from its gate; corrected after review round 7. What
  shows the tab is the metal's east edge: 37 px north of the pad's row the line is bright at x 2692-2702 and its
  edge line is at x 2706-2710 (m2: chip 2 64-95, chip 1 85-117), while on the pad's row the metal is bright at
  x 2706-2712 (chip 2 198, chip 1 174-195) and the dark sits at x 2702-2704, inside the line (`tools/px.py row 9408
  2686 2716 2`, `row 9440 2686 2716 2`); the reviewer read the same in all ten copies (m8 in chip 2 only). In m2
  chip 2 has no bar at all (136/124 at the least). As in run 6, and as `ral_cell` draws it (the pad's metal reaches the line): each pad
  is a tab of the line. A pad's metal has nothing else to be on: its other three sides are ring.
- **The north metal ends on the pad (2697,13852).** Ring y 13830-13845 and 13860-13869, bright centre (B-C in chip
  2, 9-B in chip 1) x 2693-2702, y 13848-13857, the clean shot's hole x 2690-2705 inside poly values. South of the
  ring the track reads 2-8 and then crosses the edge of another net's poly row (y 13885-13900, in the open); from
  there to y 14770 neither chip has metal on the track (`tools/tl5_tracks.py v 2697 8240 16110`: none in both,
  y 13858-14780, but for three row crossings of 5-10 px). East of the pad is bare ground.
- **The row y 13844-13861 is one poly from pad to pad, with no contact under what crosses it.** It passes under
  the wide rail metal x 2608-2658 (VSS, as `bl0` draws it further south), the clock trunk `ck_out` (x 2494-2509,
  `trunks`) and four thin metals that no package has drawn (x 2452-2465, 2410-2423, 2365-2378 and x 2320-2333; the
  last goes on to a pad of its own, (2325,13893), on the next row south): under each
  the clean shot is salmon without a hole and the metal keeps its width (`r7_ov1`; the map of the west pad for
  the metal x 2320-2333: C over the row, clean shot 6-9). In its open stretches it is orange in chip 2
  (156-183/112-129/53-74 against 171/141/88 for the ground beside it). The 12 px between the west pad's ring and
  the metal x 2320-2333 (x 2303-2315), where chip 2's stripped shot reads green on one column of the map, is poly:
  chip 2 142-155/113-126/52-59, chip 1 131-140/75-90/40-43 on the row against 157/148/86 and 147/126/75 above and
  below it, and the stripped shot red over green by 5-21 on the row against -10 off it (`tools/px.py row 13853 2294
  2322 2`, `col 2310 13832 13872 3`).
- **The west metal x 2279-2292 has nothing on it between its two pads**: no stretch dark in both chips, no hole in
  the clean shot, nothing attached to either side (`r7_side.py`) until its own turn east at y 14779-14794; it runs
  over open field, and one poly row of another net crosses under it at y 14690-14700 (two edge bars). North and
  west of the pad (2282,13854) is bare ground.
- **The corner pad (2326,14785)**: the metal widens east from the corner (x 2279-2309, y 14779-14794), ring
  x 2312-2318 and 2333-2339, bright centre x 2321-2330; in the clean shot pink field under the metal as far as
  x 2315, poly from x 2318, the hole x 2321-2336, y 14779-14794, and the row leaving east (`r7_p4`).
- **The row y 14777-14792 is one poly**, under two undrawn thin metals (x about 2372 and 2416), the clock trunk
  (x 2494-2509) and the rail (no hole, no ring: `r7_ov2`), orange in the open (chip 2 164-176/110-117/58-68), and through the gap between the rail and
  the east pad (x 2664-2670) poly in chip 2's stripped shot (F at y 14782-14788 from x 2657 to x 2690).
- **The pad (2697,14785) carries the south metal only**: ring x 2684-2714, y 14767-14797, centre x 2693-2702; bare
  ground north of it (chip 2 9-A, chip 1 8 at y 14746-14764 on the track); the metal leaves south at x 2690-2705.
- **Stretch 9 meets `bl0`'s metal.** Dark in both chips only at copy m9's three kinds (y 15394-15449, 15558-15596,
  15727-15740) and at the ring of `bl0`'s pad (y 15978-15990); widths 2693-2705 in both chips at seven heights. It
  is drawn to y 15980, over `bl0`'s `M 2700,15972 y16026 w=12`.

**Logic.** `rst_ma` = NOT `rst_n` (`bl0`'s wide inverter G1; firm) now drives the force gates of MA0-MA9:
`ral_n1_m#` = NOR(`rst_ma`, `ral_a_m#`) for m0-m9, each **firm** (`tools/unsure.py --equations ral_n1_m3`; no
uncertain item between the inverter and the ten pads). And `tl1_w6022` = NOT(`rst_ma` OR `ck_out` AND
`tl1_w5706` OR `tl1_w5841`): the latch that gates R5's match is cleared by the reset, like the strip's other two
latches (`rcs_x1`), **marked** as before: `tools/unsure.py` lists `tl1_w5978` (the label on the latch's clear row)
as joined to the rest only through run 6's `?M` at y 7889-7945, and the latch's load ties are `?`. The names are
gathered by aliases (`bl0`'s w15412 canonical, with `tl1_w5978` and one line for each of the tabs that `mal` called
frc_m0..frc_m9; the refresh of 2026-11-29 named the net `rst_ma` and merged the tabs' names); nothing is renamed. **Believed, not traced**: the metal runs
on south of `bl0`'s pad past the tabs of m10-m13 (`bl0`'s port (2700,16026); the two-chip test and the widths at
y 16050-18700 show a line on the track with the copies' pattern), so the reset forces all fourteen MA stages; and
since `rst_n` = NOT `rst` and `rst` = NOR(`lpstb_b`, `res_b`), the MA outputs are forced while the RES and LPSTB
pins are both low.

### The force line south of `bl0`'s pad: past m10-m13 to its end (traced, run 8; no new `?`)

Tom Seddon, on Claude Fable 5.2, 2026-11-29 from 03:18 +0000. Piece `frc2`. Views in `cache/scratch/tl1/`: `r8_end_a`,
`r8_end_b` (4x, four shots: the end), `r8_end_c`, `r8_end_d` (2.5x, four shots), `r8_all` (2.6x, every package's
trace), `r8_mos_metal`, `r8_mos_metal1`, `r8_mos_acid`, `r8_mos_acid1b` (4x mosaics: the end beside the crossings of
the same row in m12 and m11), `r8_mos6_acid`, `r8_mos6_metal` (7x), `r8_mosB_metal`, `r8_mosB_acid1b` (2x mosaics of
the line through m13, m12, m11), `r8_m10` (2x: m10), overlays `r8_ov1`-`r8_ov3`. Every number below is in
`cache/scratch/tl1/survey.md`, "run 8", with its command.

| # | Stretch | Where | Read from |
|---|---|---|---|
| 10 | thin metal, 13-14 wide, on south from `bl0`'s `M 2700,15972 y16026` | x 2692-2705, y 16026-18731 | `cache/scratch/tl1/r6_centre.py 2676 2724 16180 .. 18720` (chip 2 2692-2705, chip 1 2693-2706 at fourteen heights); `tools/tl3_thin.py 2692 2708 16010 19000 --thr 176 --min 12`; `cache/scratch/tl1/r7_side.py 2698 16030 18735 --reach 40`; the mosaics |
| 10a | tabs onto the pads the tabs that `mal` called frc_m10..frc_m13 | the cells' own metal boxes; rows through the pads at y 16273, 17199, 17850, 18500 | `tools/px.py row Y 2686 2718 2 metal,metal1` on each pad's row and 35-37 px off it |
| 11 | **the end** | y 18731, over copy m13's output poly row (x 2556-2776, y 18713-18736 as `mal` places `ral_cell`'s `P 14372,4280:14395,4500`) | `tools/textmap.py 2650 18684 2762 18840 3 --acid`; `r8_end_a`-`r8_end_d` |

What decides each connection:

- **The line has no contact but the tabs.** Across its whole width it is dark in both metal shots (threshold 176)
  at 19 places north of y 18720, each 12-28 px, and `r7_side.py` finds no stretch without a bright core in either
  chip longer than 21 px and nothing attached to either side. Every one repeats with the copies. Copy m10 (pad
  row y 16278) is placed like m0-m9 and has their four kinds (run 7: (c) the lengthwise poly y 16086-16166, dim: the middle leg of inverter 2's Z gate, see below;
  (b) the pad's row; (a) the double edge line y 16422-16431, across the whole text map; (d) the west edge of the
  undrawn unit, y 16545-16595, the line bright on its east third: chip 2 179-180, chip 1 165-175 at x 2699-2705).
  Copies m11-m13 (pad rows y 17198, 17848, 18499) are flipped north-south (`mal` places them unmirrored) and have
  the same kinds on the other side of the pad: (d) 317 to 267 px north of the pad's row (y 16881-16931,
  17531-17581, 18182-18232; east third bright, chip 2 139-194, chip 1 149-173), (a) 160 to 141 px north (19-21 px:
  the two edge lines of a narrow row, across the whole map), (b) at the pad's row, two bars 46 to 73 px south,
  (c) the lengthwise poly 114 to 192 px south, which is the middle leg of the Z-shaped gate poly of the cell's inverter 2 (net `ral_n1_m#`; `ral`'s `P 14247,4353:14344,4374`, which `mal` places at x 2682-2703 under the line) and not node a's column, as this run first wrote (review round 8) (chip 2 dim on the column's side, x 2693-2696, 123-163; chip 1 dim on the
  other, x 2705, 137-162; the clean shot protected from x 2687 to x 2711, salmon on the column and tan east of
  its edge: `tools/px.py row 17970|18022|18628 2678 2717 3 metal,metal1,acid1b`). **A fifth kind, (e)**, 204 to 219
  px south of the flipped copies' pad rows (y 17402-17417, 18051-18066, 18700-18717): the band along the north edge
  of the cell's output poly row. It is as dark on the wide VSS rail beside the line (2-7 of 16 in the text map,
  where the rail is C-D) as on the line (4-9 at m11 and m12, 2-5 at m13), and the clean shot has a green line
  across the whole map there, under the rail too: an edge underneath, which hides any metal (trap 3). North of
  m10's pad three bars cross the whole map (y 16032-16038, 16056-16062, 16071-16074); between the first two the
  line crosses m10's own output poly row (clean shot poly without a hole). Between m10's unit and m11's, two poly
  rows cross under the line (y 16663-16678, 16815-16830: an edge bar on each side across the whole map, the line
  bright between, the clean shot poly without a hole).
- **The clean shot under the line** reads red minus green under 24 for 130-146 px in each copy (m10: y 16283-16429;
  flipped: 140 to 10 px north of the pad's row): the cell's ground diffusion under the line, tan, with no hole
  (the 2x mosaics; the same in the three flipped copies).
- **The tabs.** As in m0-m9 (run 7): 35-37 px off each pad's row the line is bright at x 2692-2704 (184-225) and
  its east edge line is dark at x 2708-2712 (chip 2 55-74, chip 1 78-100); on the pad's row the metal is bright
  at x 2706-2712 (m10: chip 2 156-192, chip 1 129-164; m11: 151-204, 134-190; m13: 158-197, chip 1 126-176 at
  y 18503) with the dip at x 2702-2704 inside the line (the diffusion edge under it). At m12 chip 1 shows the tab
  (112-164) and chip 2 has a dark blot over x 2698-2714, y 17845-17855 (35-112 over line, tab and ring alike).
- **The end.** The metal is bright (C-D of 16 in both chips) at x 2692-2703 down to y 18729; y 18732-18741 is a
  dark line across the whole map (the row's south edge), and from y 18744 to the L-shaped rail's arm at y 18777
  there is bare ground on the track and on both sides of it (chip 2 9-A, chip 1 8, x 2668-2761). West and east of
  the end the row itself lies in the open (orange in both metal shots): no turn.
- **No contact at the end** (the reading; Ambiguities, "Run 8"). The row under the end is copy m13's output poly
  (the output of the cell's inverter 2, one poly with its load's plate, on its way to MA13's pad driver). The
  same row crosses under the line in m11 (y 17411-17434) and m12 (y 18062-18085), where the line goes on, so the
  three places can be compared (`tools/textmap.py 2662 18696 2740 18750 3 --acid` and the same 651 and 1,301 px
  north; the 4x and 7x mosaics): in both metal shots all three are alike, a bright 12 px between the row's two
  edge bands, the sides the line's own edge lines (4-6) and not a ring (the line's known pads (2697,14785) and
  (2700,15999): 1-3 on four sides, 40 px across), no widening; in chip 1's clean shot all three are salmon,
  protected poly without a hole (m13 212-223/143-171/106-112, m12 216-230/158-177/115-123; the known pads have a
  green hole, 156-166/172-173), and in chip 1's other stripped shot the same (m13 225-227/152-160/108; the known
  pads 115-149/135-158/76-92 and pits). Chip 2's stripped shot differs at m13 only: a bright yellow-green oval on
  the row under the end (x 2695-2706, y 18716-18731; 139-147/154-162/55-62), where m12 reads 160-163/131-151/
  99-103 and m11 orange poly; the known pads there are pale and brighter with red over green (191-198/172-186/
  98-107). So its east two thirds are like neither a crossing nor a known contact of this line; **its west third
  is as pale and bright as a pad's centre** (198/191/111 and 192/201/107 at x 2694-2696, `tools/px.py row 18724 2686
  2712 2 acid`; review round 8), so this shot by itself does not speak against a contact. Three controls do
  (review round 8, each re-read): **the master ends the same way**: `ral`'s line `rst_cnt` stops over copy s4's
  output poly (`tools/textmap.py 16200 4326 16296 4380 3 --acid`: metal C-D to x 16245, bare ground beyond, no
  pad; `ral` draws `M 13895,4353 x16258` with no contact), so the stub over the last copy's output poly is the
  cell's own; the line's ghost in chip 2's stripped shot is green over red for 45 px north of the row too
  (y 18644-18684), over nothing that is contacted; and chip 1's second stripped shot reads the end like the
  crossings. A contact would tie the reset copy
  (`bl0`'s wide inverter) to MA13's latch output: outside reset the wide pull-down would hold MA13's driver input
  low for good. Drawn: the metal to y 18731, no contact.

**Logic.** `ral_n1_m#` = NOR(`rst_ma`, `ral_a_m#`) now for all fourteen copies (m10-m13 new; each **firm**:
`tools/unsure.py --equations ral_n1_m1`). `rst_ma` = NOT `rst_n` has, in this package's drawing, fifteen gate
loads (the fourteen force pull-downs and the clear of the latch that gates R5's match, the last through run 6's
`?M`) and no other end: since `rst_n` = NOT `rst` and `rst` = NOR(`lpstb_b`, `res_b`), every MA output stage is
forced while the RES and LPSTB pins are both low. Names by aliases as in run 7 (one line for each of the tabs
frc_m10..frc_m13); nothing renamed.

### The load ties, read at their own places (traced, run 9; firm, outside the cells)

The pieces `tua`, `tub` and `tinv`. Method: numbers, not views (at 5x and 8x the four shots are too blurred to read
here: `r9_ua_m`, `r9_ub_m`, `r9_ub8_m`, `r9_ub8_c2`). `cache/scratch/tl1/r9_map.py X0 X1 Y0 Y1 3` prints eight
channels of a rectangle side by side as character maps (both metal shots' red, chip 2's blue, chip 1's green, both
stripped shots' red and red minus green); `cache/scratch/tla/mat.py LAYER CH X0 X1 XS Y0 Y1 YS` prints one channel
as numbers (3x3 means, as `tools/px.py`). Each tie was read at the master's place, 608 px north and 1,345 px south,
and against a tie of the same build that `tla` has drawn firm under the same thin metal.

**Why the firm ties are outside the cells.** `tl1_ua` and `tl1_ub` are placed by `trace/tl3.txt`, `tl4.txt`,
`lc1.txt`, `lc2.txt` and `bc2.txt` as well. A tie made firm in the cell would be firm in every one of those copies,
which nobody has read (re-read item R32(c): no tie by analogy). So the cells keep their uncertain items, and this
file draws each tie a second time, firm, at its own three places. The firm items lie on the uncertain ones and join
the same two nets (`tools/sameconn.py`: connections identical).

**`tua`: the tie of the three-input gate's load (cell `tl1_ua`).** Master coordinates; the two copies read alike
(`r9_map.py 2673 2718 3875 3929`, `5828 5882`; `mat.py acid1b r 2670 2712 3 3896 3922 2`, `5849 5875`).

- **The box** is x 2683-2706, y 4500-4522, under thin metal W. `mat.py acid1b r 2670 2716 2 4484 4534 2` and the same
  for `acid`: a top band y 4498-4506 (clean shot 77-117, chip-2 stripped 35-105), a heavy west outline x 2672-2682
  (26-70) and east outline x 2702-2708 (53-95), and an interior x 2686-2698, y 4508-4518 that reads cream in the clean
  shot (`tools/px.py col 2693 4484 4534 2 acid1b,acid,metal,metal1`: 196-201/137-166/125-139) and bright in the
  chip-2 stripped shot (178-196/161-168/122-126), as `tla`'s tie-box centres do. No green hole (blue 125-139, where a
  contact's hole reads 85-108: trap 26). Thin W is half-bright over the centre in both metal shots (chip 2 152-176
  at y 4510-4514, chip 1 162-189 at y 4514-4520) and keeps its width.
- **The plate's top bar lies on its north edge**: salmon in the clean shot at y 4486-4496 from x 2686 east without
  a break to the plate (190-236), bright over it in both metal shots (192-201).
- **It is open to the node's strip on its south side.** Under the box the strip's top line is only a saddle: clean
  shot 139-154 at y 4520-4522 (x 2688-2696) between 190-201 inside the box and 182-199 on the strip, where the same
  line beside the box reads 25-39 (x 2670-2676) and 48-73 (x 2704-2710); chip-2 stripped shot 81-113 against 21-40.
  The copies: 128-142 against 29-58, and 77-102 against 21-51.
- **Nothing else leaves it**: west of the west outline and east of the east outline the clean shot is green (open
  field) and the chip-2 stripped shot's red minus green is 14 or less; chip 2's metal shot is plain ground at
  x 2664-2673 on the bar's row (no poly going west).
- **The control**: `tla`'s top unit's tie, `B 2685,3052:2710,3076` (its run 8, firm), 1,447 px north under the same
  metal. `r9_map.py 2673 2718 3036 3090`: the band on the north edge, the top band, the cream centre and the saddle
  on the south side (clean shot 6-8 on the map's scale of sixteen, heavy 1-3 beside it) are the same; W is brighter
  over the control's centre (192-220) than here (152-189).

**`tub`: the tie of the lower gate's load (cell `tl1_ub`).** Master coordinates; the copies read alike
(`r9_map.py 2664 2718 3991 4051`, `5944 6004`; `mat.py acid1b r 2674 2712 2 4614 4652 2` and at -608, +1345; `mat.py
acid r` at the copies: at the master the chip-2 stripped shot is dark over the box, taken as dirt).

- **Thin W's own west edge line is the "line at x 2685"** that `tla` (run 10) saw through the box in the metal
  shots: it runs all along W, also over the node box (y 4659: dark at x 2685-2688 with bare ground west of it).
- **The plate's top bar runs west to x 2673, and its west part is seen in the open west of W.** `tools/px.py row
  4598 2664 2696 2 metal,metal1,acid`: orange at x 2676-2682 (chip 2 100-119/66-94/30-52, chip 1 113-142/68-100)
  between an edge line at x 2672-2674 and W's edge line, plain ground west of it (129-145/125-143/68-76). The
  third gate's row (y 4565-4585) joins it there without a line (`px.py col 2679 5903 5999 3`, the south copy:
  orange from y 5912 to y 5954). So the bar is 5 px longer to the west than the cell draws it (x 2678); not changed.
- **That part goes on south into the box as the tab.** Down x 2679 (`px.py col 2679 4606 4660 3`; the same at
  y 3998-4052 and y 5903-5999): the bar to y 4609; a dark band y 4612-4624 (25-98 in all four shots); **poly on
  bare silicon at y 4627-4633** (chip 2's metal shot 119-148/100-112/65-77, less orange than the bar, blue 65-77
  against 55-60; chip 1's plain, 77-89/70-87; chip-2 stripped reddish, 77-97/66-69; clean shot dark red-brown, in
  the open); a second dark band y 4636-4645; and from y 4648 field (both metal shots plain with green over red, the
  chip-2 stripped shot green). Two dark bands of 10-12 px with a plain centre are what a poly crossing a
  buried-contact box looks like (trap 24), and the poly ends in the box (re-read item R32(d): nothing goes on
  south).
- **The box** is x 2672-2695, y 4619-4639. Its interior east of the tab, x 2680-2692 (inside W's protected
  margin), is bright in the clean shot (147-199, peak at (2686,4626); salmon above, grey-green below: the
  "contact-hole colour" of the earlier passes, which lies beside W and not under it) and in the chip-2 stripped
  shot at the copies (140-181). Heavy bottom y 4636-4646 (clean shot 37-55).
- **On its east side only a saddle lies between it and the node's strip**: clean shot 114-142 at x 2694 (y 4624-4630)
  between 189-199 inside and 171-191 on the strip under W (x 2696-2702); chip-2 stripped shot 117-127 between
  165-181 and 146-166. (On the rows y 4632-4636 there is no dip, but the box's interior has faded there, 125-133,
  so those rows show nothing: review round 9. The join rests on the saddle's shallowness at y 4622-4630.) A second saddle runs
  down x 2703 (144-151), and a third across the strip at y 4644-4646 (153-158) before the node box. Each is about
  4 px wide, where every outline of this unit is 6-10 px and reads 35-60: they are not two diffusions with field
  between (which would be 15 px of dark or more). So the box's interior, the strip under W, the strip east of
  x 2703 and the node box are one diffusion. What the saddles are is not known (edges of the buried-contact
  window, or of W: W's east edge is at x 2703-2704).
- West of the box green field (clean shot 77-98/94-129 at x 2664-2670; bare ground in the metal shots).
- Thin W over the box is `tla`'s (its run 10: uncertain metal, no pad, no hole).

**`tinv`: the tie of the inverter's load** (`tl1_w4243` = NOT `tl1_w4287`; not a cell). The unit is `tla`'s inverter
1,041 px south, and so is its tie: `r9_map.py 2685 2766 4264 4333 3 metal:r,metal:b,metal1:r,acid:r,acid:rg,acid1b:r,
acid1b:rg` and the same at y 3223-3292 agree row for row.

- **The box** is x 2712-2748, y 4291-4318, below the west part of the plate's lower band: dark top y 4291-4300,
  centre x 2724-2736, y 4303-4312 (chip 2's metal shot 96-175 with blue 48-95, less orange than the band above it,
  whose blue is 48-79 throughout), east edge x 2742-2746, bottom y 4315-4318.
- **The tail** under thin W is x 2696-2711, tan in the clean shot from the strip (y 4264) to y 4311; it was drawn
  x 2699-2719. Its east edge line is at x 2712-2718 (clean shot 48-111 at y 4294).
- **A tongue of the tail enters the box from the west at y 4299-4308**: the edge line is absent there (clean shot
  144-191 at x 2709-2718, and 96-127 on into the box at x 2721-2727).
- **Nothing else leaves the box**: east of it plain ground with field colour (chip 2's metal shot 144-175 with blue
  80-95 at x 2751-2766; chip-2 stripped red minus green under 4), south of it the same from y 4324.
- `overlay r9_ov_inv.png` (6x, chip 2's metal shot and the clean shot): the ring, the tail and the tongue are seen.

Not seen at any of the seven boxes: poly through the box's own top band (10-12 px of dark between the plate's poly
and the box's centre). That is the standing of every buried contact in these photos (`tla` run 2, Ambiguity 1);
the ties are drawn firm as `tla`'s are.

**The equations after it** (`tools/unsure.py --equations`): `tl1_w4287`, `tl1_w4070`, `tl1_w4243`, `tl1_w5841` FIRM;
`tl1_w4678` and `tl1_w4703` DEPEND only in the name of their enable (`rst_ck` with the uncertain items,
the wire `tl1` called w3594 without: AMB-033, `tl3`'s thin metal); `tl1_w6022` only in the name of its clear (`rst_ma` /
`tl1_w5978`: run 6's stretch); `rcs_e4` still has no equation without the uncertain items (its own load's tie, not
read). `tl1_w4287` and the wire `tl1` called w4095 are no longer among the nets joined only through uncertain items.

**Seen in passing, cell masters (re-read item R35(b)).** The third gate's "arm" (`P 2680,4565:2693,4600` in
`tl1_ua`) is where the gate's row meets the west part of the plate's top bar: the two are one poly from x 2673 to
x 2693 with no line between them, 20 px wide where the cell draws 13 and reaching 5-7 px further west. It lies on
field; no transistor changes. Not changed in the cell (every copy would move).

### The wide NOR's load and its tie, read at its own place (traced, run 10; firm)

The piece `tnor`. Views: `r10_q5.png` (5x, four shots), `r10_ctx.png` (3.2x), overlay `r10_ov.png` (5x); at 6x the
shots are too blurred (`r10_box6.png`), so the junctions are read from numbers: `cache/scratch/tl1/r9_map.py` (character
maps of several channels side by side) and `tools/px.py`. Nothing lies over the load but thin metal W (x 2688-2703,
its east edge line x 2704-2711 in both metal shots) and R2 (from x 2778): the plate, the tail and the box are in the open.

- **The plate is one poly from y 4829 to y 4932, x 2732-2772, and the diffusion under it is y 4847-4913.**
  `tools/px.py col 2750 4808 4940 2 metal,metal1,acid,acid1b`: field to y 4818, the poly's top outline y 4822-4828,
  orange y 4830-4840 (chip 2 148-176/104-111/53-65, chip 1 122-174/75-84/39-51), a line y 4842-4848, orange
  y 4850-4908, a line y 4910-4916, orange y 4920-4930 (141-161/102-118/47-67), dark from y 4932. Each line is single,
  6-7 px (minimum 31-45): an edge under the poly, not a gap between two polys (which would be two lines with ground
  between). The two are in line with the top and bottom edges of the VCC box under R2 (drawn y 4845 and y 4916 since
  the first run), and the clean shot under R2's margin is tan at x 2776-2779 on the rows y 4865 and y 4895. So the
  channel is 66 wide and 40 long. The cap north of the diffusion (y 4829-4842) is closed: field north of it, and
  the clean shot is pink (field) under W and under R2 on its row (`px.py row 4835 2694 2800 3`); the lower band
  (y 4917-4932) ends at x 2772 with pink under R2 beyond it (`px.py row 4925 2764 2800 3`).
- **West of the plate the diffusion is as tall, x 2706-2731.** `px.py col 2717 4836 4972 4`: plain from y 4852 to y 4908
  in chip 2 (147-174/119-133/81-89), chip 1 (140-154/99-111) and chip 2's stripped shot (107-144/74-111), with no
  line across at y 4880 or y 4908, where the strip drawn until now would have had its edges.
- **The node's strip under W opens into it on its own rows.** `px.py row Y 2692 2720 2 acid1b` for Y = 4888, 4894, 4900,
  4906: flat tan from x 2692 to x 2710 (189-199/154-183/130-141) with no dip, where the rows y 4866, 4874, 4920, 4934
  dip to 87-124 at x 2704-2708 (the diffusion's west outline) and are pink under W (field). The other three shots
  say the same, less plainly (review round 10): W's own edge line lies on the join, and it is as shallow on the
  strip's rows as where W crosses field, and deep on the rows above and below, where the diffusion's outline lies
  under it (`px.py row` in chip 2's metal shot: minimum 73 at x 2707 on the row y 4895, 30-38 on the rows y 4865 and
  y 4925; the reviewer: 62-78 against 22-57 in both metal shots and chip 2's stripped shot).
- **The tail: the diffusion's west part runs on south, x 2706-2722, to y 4955, east of thin W.** `px.py col 2717`: no
  line across it at y 4912 in any shot (chip 2 163, 158; chip 1 146, 141; chip 2's stripped shot 123, 123;
  `px.py col 2712 4836 4972 4 acid1b`: 181, 184), bottom line y 4956-4960. It is not poly (chip 2 red minus green
  13-46 with blue 63-89, the plate 46-56 with blue 50-64) and not field: its west outline under W's edge line goes on down the rows y 4910-4958 as beside the
  diffusion above (the dip of the previous point), it has a bottom line of its own (y 4956-4959, 41-57), and under
  W's margin the clean shot is cream (177-194/145-160/101-122) where the field south of the box reads 112/135/105
  at the same x. (Chip 2's stripped shot does not separate it from field by colour: red minus green 24-47 down the
  tail and 3-19 on the field south of it, but 21-23 on the field north of the diffusion at (2716,4836): review
  round 10.) Under W beside it the clean shot is
  pink: the tail is not under W (the uncertain tail drawn until now, x 2702-2728, was half under it). The NOR's two
  gate rows end at x 2697 under W; no row crosses the tail (the clean shot at x 2712 has no line between y 4908 and
  y 4952).
- **The box** hangs below the west part of the lower band: outline x 2720-2758, y 4934-4960 (top band y 4932-4942,
  east outline x 2752-2758, bottom y 4956-4960, and a lower ring y 4960-4967 of the box's own width: a concentric
  box). Inside, at y 4943-4955, a west cell x 2722-2729, a bar x 2730-2735 and the centre x 2737-2749.
  **The centre is that of a tie box of this build** (`px.py pt`, chip 2 metal / chip 1 metal / chip 2 stripped /
  clean): here (2743,4949) 158/141/84, 141/124/56, 162/149/99, 96/75/62; the inverter's tie (2730,4308), firm since
  run 9, 166/130/81, 138/123/75, 159/140/85, 73/73/57; `tla`'s inverter tie (2730,3267) 157/132/80, 137/124/74,
  149/143/89, 70/55/49. Band, 10 px of dark, centre is the inverter tie's row pattern too (`r9_map.py 2704 2770 4906
  4968 2 metal:r,metal:b,metal1:r,acid:r,acid:rg,acid1b:r` against `r9_map.py 2694 2760 4262 4324 2 ...`).
- **The tail opens east into the box at y 4943-4955.** `px.py row 4946 2704 2762 2 metal,acid`: in chip 2's metal shot
  the tail 147 (x 2716), a saddle of 103 at x 2722, the west cell 113; the same cut on the rows above the box falls
  to 53 (row 4926, x 2726) and to 24 (row 4938). In chip 2's stripped shot there is no dip at all (100, 114, 114, 118,
  132, 139 from x 2716 to x 2726). The clean shot is dark at x 2718-2726 on the rows y 4926 and y 4946 alike (in the
  open beside a thin metal: trap 28) and decides nothing; chip 1's metal shot is black over the tail's lower end
  (x 2706-2720, y 4936-4960), and so is that die's first stripped shot (`acid1`: 29-45 at x 2712-2718, review
  round 10); its clean stripped shot has the tail there.
- **Nothing else leaves the box.** East of it a plain column x 2760-2774, y 4934-4962 with field colour in all four
  shots (164/138/89, 139/114/80, 151/137/98, 128/119/72 at (2765,4948)), open to the field south; the lower ring is
  no row passing (dim only from x 2720 to x 2758; `r9_map.py` rows y 4962-4966); field from y 4970.
- **The west cell and the bar are not decided** (the tail's tongue with the poly's edge on it, or the poly on bare
  silicon with an inner edge): either way the box joins the plate's poly to the tail. Not seen, as at every tie:
  poly through the box's dark top band.

- **The lower band's west end is 4 px west of the plate's edge** (review round 10): `px.py row 4921|4925|4929 2716
  2742 2 metal,metal1`: the outline's minimum is at x 2726 (47-53) and the orange begins at x 2736-2738, where beside
  the channel the minimum is at x 2731-2734. The tail's plain ground ends at x 2720-2722: 6-8 px of dark lie between
  tail and band, one merged outline, and the band does not lie on the tail.
- **West of W, in the gap between R1 and W, the node is as tall as between the gate rows** (review round 10; outside
  the piece, the same net): `px.py col 2673 4836 4954 3`: plain from y 4875 to y 4914 between the edge lines of the two
  gate rows (minima y 4869 and y 4920), with no line at y 4880 or y 4908; at x 2680 it has necked down (plain y 4881-4908).
  Drawn to x 2678. The 28 px strip is what goes under W.

Drawn firm (no cell here, so the items replace the uncertain ones): the node in the gap, the strip to x 2712, the
diffusion (2706-2785, 4847-4913), the plate (2732-2772, 4829-4932) with the band's west end from x 2728, the tail,
its tongue, the poly down into the box, the box (2720-2758, 4937-4958). `tools/sameconn.py f304e0e0`, package and
full: connections identical.

### Run 11 (2026-12-27): re-read items R19 and R87; no geometry changed

**R19: an open area read as field from the clean shot's green may be a large open diffusion** (tracing guide, trap 21).
The item had left two rectangles of the top-left strips: **piece A, x 2100-4100, y 2500-6350** (`tl1`, `tl2`, `tl3` west of
x 4100, `tla`, and what `padring` and others draw there) and **piece B, x 4100-6400, y 4540-6350** (the strips south of
`r9m`'s rectangle). Both were scanned **with every trace file loaded**, by `r9m` run 2's method (`notes/blocks/r9m.md`);
so was the band x 4100-6400, y 2490-2560 between the strips' north edge and `r9m`'s rectangle (2 narrow groups, both
beside a drawn metal). **Result: nothing undrawn in either rectangle. No file was changed.**

| | Piece A | Piece B |
|---|---|---|
| `tools/r9m_r19.py X0 Y0 X1 Y1 --sheets DIR` (`opendiff.py` and `wl_open.py`'s `D-not-drawn`) | 201 groups; 40 of at least 13 px on both sides, in 35 clusters | 133 groups; 33 in 25 clusters |
| `tools/opendiff.py` alone | 38 groups, **all 0 % drawn** | 38 groups, all 0 % drawn |
| `tools/r9m_slivers.py` (under 13 px on one side) | 161: 123 within 15 px of a drawn metal, 15 within 9 px of a drawn poly or diffusion, 23 looked at | 100: 79, 15, 6 looked at |
| `tools/r9m_sens.py`, drawn open diffusion classed as diffusion; pieces of 150 px2 with a group `D-not-drawn` would have listed | tiles x 2100-3100 and 3100-4100, y 2500-4425 and 4425-6350: 61 %, 71 %, 61 %, 66 %; 27 of 34, 39 of 42, 26 of 28, 23 of 23 | x 4100-5250: 62 %, 24 of 29; x 5250-6400: no drawn open diffusion at all |

**Controls.** The item's own precaution (the scan must list a known open drain) fails for `tools/opendiff.py` here, as the
item's status says it does in the top-left logic: it lists nothing that is drawn. `tools/wl_open.py` is the reading, and
`tools/r9m_sens.py` its control: of 156 drawn open pieces of 150 px2 or more, 139 would have been listed; of the 17 missed,
14 are bands 6-14 px high between gate rows or strips 10-14 px wide (the tool's limit), and three are larger pieces where
chip 2's stripped shot is red over green by only 12-14 ((3034-3060, 3264-3278), (3034-3060, 5173-5189), (4796-4815,
5347-5365)). So an undrawn open diffusion of 14 px or more on both sides would be listed with about nine chances in ten
for each piece, and a unit has several pieces. Locally, `tools/tl1_r19.py CLUSTERS.txt`
(new) prints each group's median colour in three shots beside the three nearest drawn open diffusions:

| | chip 2's metal shot | chip 2's stripped shot, red minus green | clean shot |
|---|---|---|---|
| the 48 `wl_open.py` groups (pockets) | 159-184 / 130-153 / 83-90 | 3 to 21 | khaki: green 125 or more at 43, red within 22 of green at 45 |
| the 83 drawn open diffusions beside them | 154-178 / 123-142 / 77-88 | 17 or more at 73 | red-brown or dark: green 124 or less at 82 |
| the 25 `opendiff.py` groups (rims, gaps) | dark or mixed (an outline) | 1 to 43 | green: 117-143 / 149-175, green over red by 13-42 |

The five pockets outside those ranges were profiled: (3880-3893, 4132-4183) and (3930-3943, 6028-6067) lie on the clean
shot's outline 10 px outside a metal's edge, with khaki and chip 2's stripped shot red over green by 13 or less beyond
(`tools/px.py row 4160 3860 3940 4`, `row 6045 3896 3990 4`); (3908-3956, 6183-6309) is the east margin of `tl3`'s metal
x 3888-3934 (pink in the clean shot to x 3940, its outline at x 3944-3950) and plain ground beyond
(`tools/tl1_r87.py --x0 3896 --x1 3960 6215 6260 6295`); (6035-6051, 6262-6308) is the 12 px inside a pocket's outline,
darker khaki in the clean shot (133/127/80) with chip 2 plain (`tools/px.py row 6285 6020 6100 6`); (4812-4826, 5958-6135)
is below.

**What every cluster is** (numbers are `r9m_r19.py`'s; sheets in `cache/scratch/tl1/r19/` and `r19b/`, 2x, chip 2's metal
shot, chip 2's stripped shot, the clean shot, every trace outlined):

| Kind | Piece A | Piece B | What the photos show |
|---|---|---|---|
| Rim of a pad, or the gap between two poly rows of a bundle (`opendiff.py`'s green) | 2 (2816-2889, 2572-2586), 3 (3142-3177, 2831-2847), 4 (3213-3261, 3223-3236), 5 (3171-3212, 3310-3323), 8 (3300-3441, 3727-3757), 9 (3473-3528, 3906-3930), 19 (3099-3135, 5214-5232), 20 (2530-2588, 5348-5362), 21 (3155-3181, 5428-5448), 23, 24 (3505-3551, 5514-5621), 25 (3213-3231, 5605-5622) | 3 (4557-4610, 4732-4755), 7 (4124-4179, 5336-5362), 8 (4253-4308, 5424-5449), 9 (4600-4646, 5512-5536), 10 (5470-5484, 5516-5534), 11 (4309-4428, 5517-5579), 12 (5870-5915, 5814-5839), 13 (5518-5611, 5866-5882), 15 (5870-5951, 5911-5925), 24 (4946-5038, 6209-6229) | green in the clean shot between the pad's ring (or a row's outline) and the next poly row's, 12-25 px; a dark band or the ring in both chip-2 shots. An island that passes under no poly; no contact |
| Plain pocket of field | 6, 7, 10-18, 22, 26-35 (the largest: 3295-3345 x 3960-4225; 3700-3800 x 4430-4530; 3705-3790 x 5995-6185; 3880-3990 x 5600-5690) | 1, 2, 4-6, 14, 16-23, 25 (the largest: the open ground x 4105-4600, y 6000-6140; 4420-4490 x 5225-5440; 4180-4300 x 6150-6310) | plain in both chip-2 shots with no outline of its own: its bounds are the edge lines of the metals, pads and rows round it. In the clean shot khaki inside a dark line 10 px outside each metal's edge (the edge of the protected margin: trap 2), pink between that line and the metal. No poly, no contact |
| Field under the middle of a wide metal | 1 (3682-3734, 2528-2609), under `tlb`'s VSS plane | - | green-grey in the clean shot under plain grainy metal (chip 2: 211/176/103), fringes without an outline in chip 2's stripped shot: trap 1 |

Four places looked at beyond their sheet:

- **A30, the pocket (3705-3790, 5995-6185)** (clean shot red over green by 20, and by 21-33 in chip 2's stripped shot at one
  group's centre): the centre lies on a blemish at (3781,6037). Along the row y 6075, and along y 6030 west of x 3765,
  chip 2's stripped shot has red equal to green (152-163 / 150-159); for 30 px round the blemish it is red over green by
  12-26. The clean shot is 148-155 / 126-142 / 91-101 on both rows, with no outline but the pocket's own, as in the pocket north of it
  (`tools/px.py row 5907|6030|6075 3720 3830 6`; `cache/scratch/tl1/r19/c30.png`, 2.3x).
- **The ground inside `tl2`'s poly loop** (`tl2_w6070`'s frame x 3010-3125, y 5960-6060; the narrow group (3065-3080,
  6007-6015)). A diffusion there would make the loop a ring gate. It is field: chip 2's metal shot 162-172 / 135-143 / 85-93,
  chip 2's stripped shot red over green by 3-12, the clean shot 156-168 / 140-151 / 90-108, the same as outside the loop at
  x 3134 (`tools/px.py row 6015 2990 3180 6`, `col 3060 5950 6080 6`).
- **B16, the strip between the two wide metals x 4750-4795 and x 4840-4885** (4812-4826, 5958-6135; the clean shot's
  149 / 119 / 72 is redder than a pocket's). Both metal shots are plain from x 4811 to x 4830 with nothing but the two metals'
  edge lines (9 px and 7 px); the clean shot is pink (field) under both metals' margins, x 4795-4806 and from x 4838, so no
  diffusion fills the gap from edge to edge, and one narrower than the gap would show its own outline
  (`tools/tl1_r87.py --x0 4786 --x1 4848 6000 6050 6100`; `tools/px.py col 4819 5930 6160 6`: field colour up to the edge
  lines of the poly rows at both ends). The gaps west and east of it (x 4722-4742, x 4893-4910) look the same.
- **The 29 narrow groups away from a metal and a poly** (`cache/scratch/tl1/r19/sl/gsheet01`-`06.png`,
  `r19b/sl/gsheet01`-`02.png`, 2.5x, three shots; `tools/tl1_r19.py LIST --sheets DIR`): each is the first 4-12 px inside a
  pocket's outline or beside a row's edge line, plain ground beyond.

**R87 / AMB-024: the wide NOR of `rcs_e4` at rail R1's west edge** (x about 2600, y 4822-4972). The gate's diffusion is
drawn as one piece: a part in the open west of the rail (`D 2550,4822:2600,4972`) and a part under it
(`D 2596,4840:2664,4962`), with both gate rows across both. A dark line lies on the rail's edge, and round 1 could not say
whether it hides two outlines. Read at 1 px with `tools/tl1_r87.py` (new: a row, or the band down the edge, as one hex
digit of red per pixel; views `cache/scratch/tl1/r87/v1.png`, `v2.png`, 2.8x, all five shots). **It is one diffusion.**

- **Control: the outline is there where it should be.** The rail box above (y 4778-4845) has ground west of it on
  y 4794-4812. There the band on the rail's edge (x 2598-2609, each row the mean of three) is 10-12 px of red under 96,
  darkest 21-46, in chip 2's metal shot; 12 px, darkest 33-49, in chip 1's; and in the clean shot (x 2590-2603, y 4795-4826)
  a line of 9 px (median), darkest 25-87 (median 49)
  (`tools/tl1_r87.py --band 2598 2609 --shots metal,metal1`; `--band 2590 2603 --shots acid1b`; rows 4798, 4810, 4990).
- **On the node's rows that outline is gone.** Chip 2's metal shot, y 4880-4915: the band's darkest red is 79-101 (median
  94) and 0-4 px are under 96 (median 1), the lightest stretch of the whole edge and like the gate rows (y 4846-4862: 79-89,
  2-4 px); row y 4895 is plain (160-175) from x 2581 to x 2597 and dips to 80-95 for 4 px at x 2602-2605, which is the
  rail's own edge line. **Three other places where a diffusion crosses this edge read the same** (review round 11: the
  inverter nodes y 4252-4264, y 5032-5044 and y 3211-3223: darkest median 82-95, 1-3 px under 96). An outline is 6-8 px
  of red under about 65; two outlines with field between need 12 px or more (trap 46).
- **Chip 1's metal shot does not discriminate** (corrected after review round 11): its band is 3-8 px of 60-86 on
  y 4893-4910, where a round spot lies at (2603,4898), and up to 15 px under 96 (median 7) at the crossing y 4252-4264, where a diffusion certainly crosses.
- **The clean shot has no line at all on the source rows north of gate 1 and on gate 1's rows** (y 4829-4858: darkest
  81-135, median 115; no pixel under 96 at the median) **nor on y 4918-4945** (85-121): under the rail's margin the open part's
  dark red-brown runs into the protected tan. Where the rail's edge has no diffusion under it (y 4772-4779, a poly row over
  field north of the rail box) it has none either, so that shot has no etch line of its own on this edge. On y 4873-4917 it has a line of 3-6 px (darkest 61-88, median 70) at x 2594-2597, which neither
  metal shot has (plain at x 2581-2597). **It is the bar that shot shows where a diffusion crosses the edge of the rail's
  protected margin** (trap 2), not an outline and not, as this run first read it, the rendering of the output's box: the
  same line lies at the same x at the three crossings above (5-6 px, darkest median 52-60; review round 11, re-run here
  with `tools/tl1_r87.py 4258 5038 3217`). It is as deep as the control's outline (median 49); only its width separates the
  two (4-6 px against 9-11).
- **Chip 2's stripped shot, by colour** (review round 11): red over green by 8 or more right across the edge on y 4880
  and y 4895, as at the three crossings, where the control rows have 0 to -20 west of the rail box; on y 4960-4964 (the
  south source rows) red over green by 8-20 across the edge.
- **The two fringed stripped shots do not decide by their dark band**: it (x 2596-2607) is alike on the control rows and on the node's
  rows (chip 2: 5-9 px, darkest 46-74, against 5-7 px, 67-80; chip 1: 8-11 px, 22-47, against 6-8 px, 38-51), the etch line
  beside every wide rail (trap 4).
- Not judged by the band: the source rows north of gate 1 in the metal shots (y 4830-4842, 12 px between the box's north
  outline and the gate's edge line: 5-12 px under 96 in both) and the source rows south of gate 2 (y 4950-4970, 18 px
  between the gate's edge line and the box's south outline; the clean shot has only the thin bar there, and chip 2's
  stripped shot diffusion's colour across the edge, above). They are `vss` on either reading (the rail boxes).

So AMB-024's reading stands with evidence of its own: the output's box, both gates and the load are on one node.

### Run 12 (2027-01-02): re-read items R20 (kind 2), R11, R94, R33, R28 for this file; one row's length changed

Five pieces, each a re-read at the places themselves with the tools earlier runs of these items left; **none of them
changed anything in `trace/tl1.txt`**; the review of them found one row of the cell `tl1_ub` drawn 10 px too long (end of
this section; geometry only). Views in `cache/scratch/tl1/`, named below; the lists in `cache/scratch/tl1/r20-all.txt`,
`r20-under.txt`.

**Piece A: every contact of the file (R20, kind 2: a contact on a metal over or beside a box accepted from a bright centre
without the hole; traps 26, 27).** `.venv/bin/python tools/tla_r20.py tl1 --all`: 75 contacts, the cells' copies counted;
54 land on poly and 21 on diffusion under the rails R1 and R2. None lies on a box. Eight of those on poly lie within 45 px
of one (a pad beside a tie or node box): (2742,4496), (2742,3888), (2742,5841) at 21 px, (2500,3594), (2500,4894) at 38,
(2499,4503), (2499,4718), (2500,5936) at 42.

- As in `tla` run 17 the tool's numbers do not decide (its ring and hole measures give a ring and a green minimum at
  pass-overs too), so every contact was looked at as tiles in four shots (`tools/r9c_r20.py`: both metal shots, the clean
  shot, chip 2's stripped shot): the eight beside a box at 4x (`r20_n1.png`, `r20_n2.png`), the other 46 on poly at 2.4x
  (`r20_p1.png` to `r20_p6.png`), the 21 on diffusion at 2.4x (`r20_d1.png` to `r20_d3.png`).
- **Each of the 54 on poly is a widened pad**: a square ring round one bright centre in both metal shots, a cream or salmon
  box with a green hole at its middle in the clean shot (the tool's minimum of red minus green -9 to -43 at all 54), a
  pitted box in chip 2's stripped shot. The weakest single shots: chip 1's metal shot is blotchy at (2742,4703) and
  (2742,6048) (its ring measure: none, 69), where chip 2 and both stripped shots are plain; chip 2's ring measure says
  "none" at (2457,3678), (2372,2857) and (2370,4937), where the tile shows ring and centre.
- **The 21 on diffusion** are the rails' own: a ring inside the rail's metal in both metal shots, pits on flat tan in the
  clean shot, a pitted box in chip 2's stripped shot. The three long ones ((2805,3978), (2803,3839), (2803,5935)) are long
  rings over rows of pits. At (2628,5955) chip 1's metal shot has a dark blot; the other three shots are plain.
- **The control** (`r20_ctl.png`, 2.4x): eight places where a thin metal passes over a box or a band with no contact,
  (2695,3687), (2563,4677), (2704,4362), (2684,4629), (2695,3901), (2695,4510), (2742,4630), (2697,7915): a framed box
  with the metal at its own width across it, no square ring, no hole, no pits. None of the 75 looks so.

All 75 stand as drawn. None was accepted from a bright centre alone.

**Piece B: the ends and the dark stretches of the file's thin metals (R20, the other way round).**

- `.venv/bin/python tools/dbus_r20.py ends tl1`: 29 thin metal items, **one free end**: the force line's south end
  (2699,18731), which run 8 drew as a stub with no contact over copy m13's output poly row. Tiles at 4x (`r20_end.png`): the
  end (2699,18724) beside the plain crossings of the same row in m12 and m11, (2699,18074) and (2699,17424), and the line
  over field at (2699,16774). At the end the metal keeps its width (no pad, no square ring) and the clean shot is solid
  salmon poly under it, as at the two crossings (`tools/tla_r20.py --pt 2699,18724 2699,18074 2699,17424`: the window's
  median 58 at all three; the end's minimum, -47, lies at +10,+10, off the line); chip 2's stripped shot has the bright
  oval on the row that run 8 recorded (Ambiguities, "Run 8"), and it alone. Stands as run 8 read it.
- `.venv/bin/python tools/r9c_body.py --file tl1 --tracks | .venv/bin/python tools/dbus_r20.py under tl1`: 134 stretches
  of 14 px or more without metal in both chips on the centre lines; 45 at a drawn contact (a pad's ring), 86 over a drawn
  diffusion, poly or box (eleven in the strip under the metals x 2371, 2500, 2565 and 2742: nine a poly row or a band crossing
  under the metal, one the gate row's edge at (2565,4450), one the box (2563,4677), a control of piece A; `r20_str.png`,
  2.4x, eight of them, and `r20_ctl.png`: the metal at its own width, salmon or tan under it, no ring, no hole; at
  (2371,5137) chip 1's metal shot has a blot and chip 2 shows the crossing. The other 75 are the kinds (a)-(d) that run 7
  read at every MA copy under the force line, with review rounds 7 and 8: not looked at again one by one), and **three with nothing
  drawn beneath**: x 2699, y 16573-16595, 17533-17580 and 18183-18230. They are run 7's kind (d) in copies m10, m12 and
  m13: the line lies on the west edge (x 2698) of a diffusion of the unit east of it, which `larr` has drawn since
  (`larr_mdat_m#`; `r20_unit.png`, 3.4x, every trace outlined, at copy m1); the tool tests the centre line only, and in
  the other copies it meets the band north of the unit. Tiles at 4x (`r20_und.png`: the three, and (2697,9130) in m1): the
  metal's east part is bright through each, no ring, no pad, no hole in the clean shot. No contact.

**Piece C: the contacts that one metal covers and another grazes (R11, trap 16).** `.venv/bin/python tools/padjoin.py
--file tl1` lists two, and at both the two metals are one rail drawn in two pieces:

- (2628,4610), the VSS contact of the lower unit's box: `tla`'s rail R1 is drawn to y 4600 (`trace/tla.txt` line 1138) and
  again from y 4590 (line 307). The rail is one metal across the joint (`r11_joints.png`, 3x, four shots: bright at full
  width above and below the contact; the two dark lines across it at y 4565-4590 are gate 3's edges underneath).
- (4940,4404), the cell's VCC contact as `tl5` places it (`trace/tl5.txt` line 128): `tl4`'s rail RB is drawn to y 4392
  (`trace/tl4.txt` line 23) and on from y 4392 (line 217). One rail (`r11_joints.png`: the long ring of the contact inside
  it, the metal on north at full width).

**Piece D: poly ends that gate nothing beside a thin metal (R94, trap 47).** `.venv/bin/python tools/lc1_r94.py ends 1950
2500 2840 6350 --near 80`: 35 ends on a drawn gate, 35 on a pad, 36 on a tie, **two free**:

- (2179,3290): the blunt end of the poly x 2170-2187 north of the pad (2197,3333), with the thin metal x 2192-2204 13 px
  east of it and parallel to it (not over it). `r94_a.png` (3.2x; metal, clean and chip 2's stripped shot): the poly ends
  at y 3278-3282 in all three, with field north of it (green in the open gap between the two metals in the clean shot,
  olive in chip 2's stripped shot) and pink field under the metal beside it: nothing for it to gate.
- (2380,2506): not an end: the corner where `tl1_w5936`'s column turns west into the row y 2498-2515 (`trace/eof.txt`
  line 371 and this file's line 622 overlap there; `r94_b.png`, 3.2x, three shots). Field south of the corner.

**Piece E: what lies under rail R1, which these notes took from `tools/railprof.py` (R33, trap 18).** `grep -n railprof
notes/blocks/tl1.md`: two places, both the stack of the latch cells under R1 (x 2600-2650): the master (y 4380-4800) with
its copy 608 px north, and the copy 1,345 px south (y 5650-6350). Read again by `.venv/bin/python tools/cdp2_r33.py col
2612,2625,2638 Y0 Y1 3` for y 4400-4800, 3792-4192 and 5745-6180 (down the rail at its centre and 12 px inside each edge:
the clean shot's colour and both metal shots' red) and `row 4425,4460,4483,4503,4540,4575,4625,4655,4690,4714,4738,4762
2588 2664 3` (across the rail on one row of each run of the master).

| Run of the master (centre column) | Clean shot | Drawn |
|---|---|---|
| y 4412-4447 | tan edge to edge (x 2606-2650), the contact's pits | VSS box `D 2600,4403:2650,4447` |
| y 4454-4468 | salmon | gate 1, `P 2540,4452:2668,4470` |
| y 4478-4489 | tan | the stack `D 2578,4428:2650,4530` |
| y 4499-4507 | salmon | gate 2, `P 2540,4492:2658,4510` |
| y 4520-4561 | tan, x 2600-2662 | the node `D 2600,4520:2690,4562` |
| y 4568-4579 | salmon | gate 3, `P 2606,4565:2692,4585` |
| y 4592-4636 | tan, the contact's pit | the lower unit's VSS box `D 2600,4590:2655,4640` |
| **y 4637-4672** | **grey-khaki at the centre (144-157/145-153/108-114), pink at the edges, a dark line at each end: field** | **nothing: the gap between the box and `D 2580,4670:2657,4782`** |
| y 4682-4699, 4730-4747 | tan | `D 2580,4670:2657,4782` |
| y 4709-4720, 4757-4768 | salmon | the lower unit's two gates, `P 2582,4702:2680,4722`, `P 2570,4752:2625,4774` / `P 2615,4748:2672,4770` |
| y 4781 on | tan | the rail box `D 2600,4778:2662,4845` |

- `tools/railprof.py 2604 2646 4380 4800` today gives "4591-4705 diffusion, dark 100 %": it takes the field of y 4637-4672
  for diffusion, as the item says it can. **The drawing does not follow it** (the cells have the gap), and the earlier
  text's "VSS box" between the third gate and the lower unit's first gate is two things, the box and the gap.
- The two copies read the same, run for run, at -608 and +1,345 (to within the 3 px step): field at y 4029-4064 and at
  y 5985-6017.
- Across the rail: on the gates' rows a dark line at x 2642-2647 (y 4460, 4483, 4503) and x 2654-2659 (y 4575, 4714,
  4738, 4762) is the stack's east edge under the poly, 3-7 px from where it is drawn (x 2650, 2652, 2657): sizes, within
  the edge lines' width, not changed (R42 and R46 read these edges; Not done).

So every reading these notes took from the tool is as drawn, and the one place where the tool is wrong was never drawn
from it.

**From review round 12: the east end of the lower unit's first gate row** (`tl1_ub`, the row of `rst_ck` at the master;
geometry only). The row was drawn `P 2582,4702:2680,4722`. It ends at x 2668-2671: on its centre line both metal shots
have an end line there and bare ground from x 2674 (`tools/px.py row 4712 2650 2690 3 metal,metal1,acid1b`: chip 2
136-160/110-142/72-84, chip 1 119-147/102-125/73-81 at x 2674-2680), where the third gate's row of the upper unit, which
does run on east under thin W, is orange in the same gap (`row 4575`: chip 2 140-156/117-129/51-69, chip 1
135-144/71-87/38-48). **The same at every copy that lies in the open**: `.venv/bin/python tools/tl1_rowend.py
trace/tl1.txt:189` (a new tool: both ends of a cell's row at each of its copies, both metal shots) prints the 18 rows
that this line makes in `tl1`, `tl3`, `tl4`, `tl5`, `lc1`, `lc2`, `bc2` and `trace/eof.txt`: an end line 9-12 px inside
the drawn end and ground's colour (blue 72-90) over the last 6 px, in both chips, at each. Now `P 2582,4702:2670,4722`.
Nothing is drawn within 15 px of the old end at this file's three places (the reviewer), and with every trace file
loaded the extraction's connections are the same ("Review", round 12). The transistor is unchanged (the channel ends at the stack's edge, x 2657).

Also from that round, nothing changed: the copy's VCC contact (2803,3839) (`s=22x40`) is the north part of one long ring,
y about 3822-3898, whose south part `tla` draws as `C 2805,3887`; both on the same VCC box under R2 (`r20_d1.png`, and
the reviewer's `review-12/a_r2copy.png`, 4.4x, four shots).

**Piece F (second batch): the places where a wire of this file crosses into another block (R28, trap 25).**
`.venv/bin/python tools/r28_sheets.py --prefix tl1 --out cache/scratch/tl1/r28` lists eleven (sheet `r28/tl1-1.png`, 1.4x,
after the control sheet `r28/control-1.png`); the question at each is whether it is one wire for 100 px on both sides of
the port. **None is a false join.**

| # | Net, layer, port | Read | Result |
|---|---|---|---|
| 1-3 | `tl4_w4068`, `tl1_w2637`, `ck_out`; metal east from the pads (2826,2553), (2827,2637), (2830,2811); ports x 2852, 2852, 2856 | `tools/t.sh tl1 tl5_tracks.py h Y 2800 2966` for y 2553, 2637, 2811: no stretch without metal east of x 2856 (2863 in chip 2 at y 2811), to x 2966. Between the pad's centre and that metal, `tools/px.py row Y 2828 2864 2 metal,metal1,acid1b`: the ring (x 2834-2838, 6 px), a yellow stretch of metal (x 2840-2844: chip 1 131-180/117-173/52-82, green near red, not poly's orange), one more line of 6 px (x 2846-2850) and metal from x 2852. That second line is the east outline of the pad's poly box under the metal: the clean shot has the box (cream) to x 2842, its outline at x 2844-2848 and protected pink from x 2850 on | one metal from each pad east (trap 16: the dark is two 6 px lines with metal between, not 20 px of ground) |
| 4 | `rcs_e4`, metal x 2494-2506 south onto `tla`'s pad (2497,5238); port y 5232 | `tools/t.sh tl1 tl5_tracks.py v 2500 5120 5236`: bars of 8-11 px at the two poly rows' edges underneath (y 5137-5212) and the pad's ring (y 5218-5235); chip 2 fails on y 5205-5235 on the centre line, chip 1 nowhere (review round 13: chip 2 too is bright to y 5218 on the metal's west 6 px, x 2494-2498; both chips are dark on y 5220-5234, the ring, as on the pad's south side, y 5248-5260). `r28_p4.png` (4x, both metal shots and the clean shot, every trace outlined): chip 1 has the metal bright down to the ring, and the clean shot's protected pink strip under it runs to the pad's box; `tla`'s metal leaves the pad south and its poly east, as drawn | one metal onto the pad |
| 5 | `sl_eq_r5_n`, poly row y 2591; port x 2817 | `r28_p5.png` (5x; metal, chip 2's stripped shot, clean shot; x 2712-2922): salmon under the wide metal x 2735-2785, orange between its two edge lines in the open in both chip-2 shots, into the pad (2867,2593) with its contact | one poly from the strip to `tl2`'s pad |
| 6, 7 | `rcs_mn3852`, row y 2857; `rst_ck`, row y 2899; ports x 2817 | `r28_p67.png` (4.5x, the same three shots, x 2712-2922): both rows run through; y 2899 lies under the north edge of the wide VSS metal's east arm from x 2790, salmon in the clean shot and orange in chip 2's stripped shot all the way | one poly each |
| 8, 9 | `rcs_x1`, row y 5372; `tl3_e3550`, row y 5460; ports x 2817 | `r28_p89.png` (3x, x 2712-2922): orange in the open on both sides of R2, salmon under it | one poly each |
| 10, 11 | `tl1_w6022`, row y 6195; `tl1_w5936`, row y 6237; ports x 2817 | `r28_p1011.png` (4.5x, x 2712-2922): the same under R2 and the two thin metals east of it | one poly each |

### Run 13 (2027-01-02): re-read items R46, R42, R35(b), R32(b) for this file; widths and edges changed, no connection

Four pieces at the stacks on rail R1 (x 2600-2660, y 4170-4970 and the copies), read with one tool, `tools/tl1_r46.py`
(`x X0 X1 Y0 Y1` a profile along a band of rows, `y Y0 Y1 X0 X1` down a band of columns, the band's mean colour at the
master and at the copies -608 and +1345 side by side, in any shots). **Eleven lines of `trace/tl1.txt` changed, geometry
only**: `tools/t.sh tl1 sameconn.py fbff7ce6` and `.venv/bin/python tools/sameconn.py fbff7ce6` both end `connections
identical`. (One of them once more after review round 14, with the same two checks against `ecad9bf9`: Review.) Views: `cache/scratch/tl1/r46/` (`m_up.png`, `m_lo.png`: the three copies in four shots; `nor_gap.png`;
overlays `ov_ua.png`, `ov_nor.png`, 4x).

**What the lines are there.** The rail's metal is x 2604-2652 and its east edge line x 2656-2660, on every row, field
included; thin W's west edge line is x 2684-2688. Down the gap's middle (`tl1_r46.py y 4380 4800 2666 2676 --step 3`, four
shots): field is 155-165/136-147/80-88 in chip 2's metal shot and 130-140/107-120 in chip 1's (y 4473-4518, 4647-4662,
4728-4737); a diffusion that crosses (the nodes y 4533-4548 and y 4677-4686, the VSS strip y 4785-4788) is 167-175/130-139
and 140-160/105-115 between two 7 px edge lines; a poly row is orange (blue under 66) between two dark lines. The tool's
letters `d` and `f` are not to be trusted near that threshold (a column that touches the fringe at x 2664 reads `d` on
field): the numbers and the lines decide.

**Piece A (R46): the stacks' bands in the gap.**

| Place | Rows | What the profiles show | Drawn |
|---|---|---|---|
| `tl1_ua`, gate 1, the band between, gate 2 | y 4456-4466, 4476-4488, 4496-4506 | **a second line at x 2640-2646 inside the rail**, 12 px west of the rail's edge line, in both metal shots and the clean shot (tan to x 2636, line x 2642-2646, pink from x 2650), at all three copies (`tl1_r46.py x 2632 2664 4476 4488 --layers metal,acid1b`); the gap beyond is field (y 4473-4518 above) | the stack ends at x 2644 (was 2650) |
| `tl1_ua`, the node | y 4532-4548 | no second line: the node crosses the gap to W (trap 38's control) | as drawn |
| `tl1_ua`, gate 3 | y 4568-4582 | one dark line x 2650-2660 (the diffusion's edge and the rail's, merged; the clean shot's line x 2654-2656), then orange without a line to W's edge line | diffusion to x 2652: as drawn; the poly one piece |
| `tl1_ub`, gate 1, the band, gate 2 | y 4706-4718, 4728-4738, 4754-4766 | one dark line x 2650-2660 (clean shot x 2654-2660); the rows end at x 2666-2670; field between them in the gap | the stack ends at x 2657: as drawn |
| `tl1_ub`, node and VSS strip | y 4674-4689, y 4782-4791 | diffusion through the gap between its own two edge lines | as drawn |
| the inverter (y 4248-4299; not a cell) | gate row y 4278-4290 | lines at x 2646-2648 and x 2656-2660, the row's end line x 2668-2672 (`tl1_r46.py x 2636 2680 4278 4290 --dy 0 --layers metal,metal1,acid1b`); field in the gap but for the load's strip y 4250-4266 | node and rail box end at x 2648 (were 2655, 2652); the strip begins at x 2644 |
| the copies' own VSS boxes | y 4170-4215; y 4778-4845 (the wide NOR's upper box) | east edge line x 2646-2650 (the NOR's on rows y 4804-4813, where the gap is field to W's own line) | x 2648 (was 2655) and x 2650 (was 2662) |

**The wide NOR is different: its active area is a ladder of five cells in the gap** (`tl1_r46.py x 2636 2694 Y0 Y1 --dy 0
--layers metal,metal1,acid1b` on each, and `y 4790 5010 2666 2678 --dy 0 --step 3` down the gap):

| Rows | Between the rail and W | East end |
|---|---|---|
| y 4804-4813 (above) | field 163-166/138-153 (chip 2), 143-149/119-139 (chip 1); the box's own line at x 2646-2650 | W's line only, x 2684-2686 |
| y 4826-4835, bounded north by a line y 4817-4823 | 165-168/128-139/88, 149-150/108-118/62: red minus green 30-40 against 12-25 on the row above; **no line at x 2646-2650** | **dark from x 2678** (to x 2686: a line of the diffusion's own, merged with W's) |
| gate 1, y 4848-4860 | orange, 167-172/129-138/58 and 159-161/91-95/46 (gate 3 of `tl1_ua` over field in the same gap: 151-162/112-122, 121-142/64-83); no line between x 2662 and x 2676 | dark from x 2678 |
| the node, y 4880-4906 | 168-170/128-142/87 | **plain to x 2680**, W's line x 2684-2686: the node goes on under W (review round 10) |
| gate 2, y 4928-4938 | as gate 1 | dark from x 2678 |
| y 4952-4961, bounded south by a line y 4964-4970 | as the strip y 4826-4835 | dark from x 2678 |

So the diffusion runs from the rail through the gap to about x 2679 from y 4824 to y 4964, under both gate rows, and only
the node goes on east. Until this run the gap held the node's piece alone (`D 2660,4866:2678,4922`, review round 10), so
that the channels ended at the rail's edge: now `D 2645,4824:2679,4964`, **both pull-downs 129/19 and 129/20** (were 114).
The strips north of gate 1 and south of gate 2 are the two VSS boxes' own diffusion carried east: the same nets. Gate 3 of
`tl1_ub`'s copies and the tie boxes under W are not touched by it: down W's centre (`tl1_r46.py y 4540 4630 2693 2699 --step
3 --layers acid1b`, three copies) the clean shot is tan to y 4549 (the upper node's strip), a line, pink-brown field and
poly to y 4588, the plate's top bar y 4591-4606, and the tie box from y 4612: **no second strip under W that gate 3's row
crosses** (its poly under W, x 2682-2690, is 223-236/151-169, duller than a channel).

**Piece B (R42): the rail-edge gates.** The inverter's vertical gate in `tl1_ua` (run 5: x 2651-2672) reads x 2651-2673
with its end line at x 2674-2678 at all three copies, and its cap the same: as drawn. The third gate's west end is an end
line at x 2592-2596 in chip 2's metal shot and the clean shot at all three copies (chip 1's metal shot too at the master and at -608; at +1345 it has a blot over the row, x 2586-2670, y 5913-5927), 11 px west of the diffusion's west edge
(the clean shot's line x 2606-2608; `tl1_r46.py x 2586 2612 4568 4582 --layers metal,acid1b`): drawn at x 2606, 4 px past
the edge; now x 2596 (`busl` run 21 read 10-12 px on the copies l15 and l18).

**Piece C (R35(b)): the masters' sizes.** Corrected where the reading is 5 px or more off at all three copies; edges are
good to about 3 px.

| Item | Read | Was | Now |
|---|---|---|---|
| `tl1_ua`, the stack (gates 1, 2) | west edge line x 2568-2574 in the clean shot (`tl1_r46.py x 2562 2582 4476 4488 --layers metal,acid1b`: tan from x 2576), east x 2640-2646 (piece A) | `D 2578,4428:2650,4530` | `D 2573,4428:2644,4530`: 71/18 each (72/18), at all 17 placings |
| `tl1_ua`, gate 3's west end | piece B | `P 2606,4565:...` | `P 2596,4565:2692,4585` |
| `tl1_ua`, gate 3's arm to the plate's bar | the bar's west end line x 2670-2674; about 20 wide | `P 2680,4565:2693,4600` | `P 2674,4565:2693,4600` (on field) |
| `tl1_ub`, the step of the first gate row | the row is y 4708-4730 at x 2586-2592, y 4702-4730 at x 2594-2600 and y 4700-4725 from x 2602, at all three copies (`tl1_r46.py y 4694 4736 2586 2592 --layers metal`, and `2594 2600`, `2602 2608`): the step lies at x 2593-2602 (`bc3` run 3: about 15 px east of the drawing) | `P 2540,4708:2590,4728`, `P 2582,4702:2670,4722` | `P 2540,4708:2608,4728`, `P 2594,4702:2670,4722` (the lower piece to x 2608 since review round 14: the south edge steps at x 2604-2614, a diagonal) |
| `tl1_ub`, the stack's edges | west line x 2574-2576 (channel-bright from x 2578), east x 2652-2660 | x 2580-2657 | not changed (3-5 px) |
| the rail boxes' contacts (2620,4420), (2628,4610) | on their pits at the master; `tl3`'s 13 px is its copy's | | not changed |
| the column x 2552-2586, `rcs_x1`'s row end x 2598, the wide NOR's west edge x 2546-2550 | as drawn | | not changed |

**Piece D (R32(b)): gate bands drawn as one poly across the gap.** Three in this file: the third gate of `tl1_ua` (three
copies) and the wide NOR's two. Down the gap each is orange between two dark lines (`tl1_r46.py y 4550 4600 2666 2676`:
lines y 4554-4564 and y 4586-4592, orange 150-167/108-122/50-59 between in chip 2 at all three copies, in chip 1 at two: its blot lies on the third; `y 4836 4868 2664 2676 --dy
0` and `y 4916 4948 ...`: y 4848-4862 and y 4926-4942), and along each row no line crosses between the rail's edge line
and W's (piece A). The other rows that enter the gap end in it (the rows of `tl1_ub` at x 2666-2670, the inverter's at
x 2668-2672, gate 1 of `tl1_ua` as the inverter's vertical gate) and are drawn so.

Sizes that changed in the extraction: the two stacked gates of `tl1_ua` 71/18 (72/18) at every placing (`tl1` 3, and the
copies of `tl3`, `tl4`, `tl5`, `lc1`, `lc2`, `bc2`, `eof`); the wide NOR's pull-downs 129/19 and 129/20 (114); the
inverter's pull-down 50/18 (57/18). Nothing else.

### Run 14 (2027-01-02): re-read items R39, R32 (a), (d), (e) and R61 for this file; three poly pieces moved, no connection

Five pieces, read mostly as text. New tool `tools/tl1_r32.py`: `rows` prints every drawn poly row of a file along its
centre line in both metal shots, one letter per 2 px (`p` open poly, `g` bare ground, `m` metal, `#` dark), and lists
every stretch of ground inside a row, every stretch between two metals where neither chip shows poly, and poly beyond a
drawn end; `cut x|y` prints a cut in any shots. Also `tools/bc4_flank.py` (the flank test), `tools/tla_mat.py` (a
channel as numbers), `tools/wl_open.py`, `tools/railprof.py`, `tools/undrawn.py`. Views: `cache/scratch/tl1/r14/` (14,
named below). **Three lines of geometry changed, all of one wire, no connection**: `tools/t.sh tl1 sameconn.py 8e1cc12c`
and `.venv/bin/python tools/sameconn.py 8e1cc12c` both end `connections identical`; the extraction's sizes are unchanged
(no transistor lies on the moved pieces).

**Piece A: the rows onto the pads (R32(a)).** `.venv/bin/python tools/tl1_r32.py rows`: the 90 rows and columns of this
file (the cells' rows at all three places). The measure is `tla` run 11's: in a gap between two metals poly is orange
in one metal shot or the other between two edge lines, empty ground is plain.

- **No row has a break**: ground in both chips inside a drawn row only inside the two output boxes (x 2560-2568 on the
  row y 3635, x 2556-2564 on the row y 4894: poly on bare silicon in a buried contact), and no stretch between two metals
  without open poly but under the rail's own edge line (x 2648-2670 on gate 1 of `tl1_ub`, read in run 12) and inside the
  wide metal x 2733-2785. Each row onto a pad shows the pad's ring, then poly in the first gap and in every gap after it.
- **Three pieces of `tl4_w4068`'s poly lay 6-7 px off their bodies** (drawn from 1.8-1.9x views in the first run) and
  are moved:
  - the row y 4533-4550 is **y 4540-4556**: orange y 4542-4554 between edge lines y 4534-4538 and y 4556-4560 in both
    metal shots at x 2222, 2270, 2300 (`tl1_r32.py cut x 2222 4522 4562 --w 5`);
  - the column x 2134-2150 (y 4995-5795, in the gap between the metals x 2110-2119 and x 2152-2161) is **x 2127-2143**:
    orange x 2128-2140 in chip 1's metal shot (about 138/74/38; chip 2's is duller there, red over green by 5-45:
    review round 15) and salmon x 2131-2143 in the clean shot between lines x 2122-2125 and x 2143-2149 at y 5100,
    5400, 5700 (`tl1_r32.py cut y 5100 2104 2176 --w 5`); on the new centre chip 1's metal shot has open poly for all
    810 px, and the clean shot salmon;
  - the column x 2317-2333 (y 4540-4988) under `tla`'s metal x 2322-2332 is **x 2325-2338**, half under the metal and
    half beside it: in the clean shot salmon x 2326-2336 with pink field x 2316-2324 at y 4580, 4650, 4750, 4850, 4950,
    and salmon down x 2331 from y 4541 to y 4986 without a break; the two rows at its ends run to x 2338 with it.
  Overlays `ov_up.png`, `ov_lo.png` (3x, 2.5x; chip 2's metal shot and the clean shot). The wire's first column
  (x 2170-2187, y 3355-4535) is open poly in chip 1 all the way and is as drawn. The three stretches were `?P` in the
  first run and firm since; this is their first reading along the whole length.

**Piece B: stubs, pass transistors, boxes with a tab (R39).**

- **Free ends, each with ground seen beyond it.** The cap of the inverter's vertical gate in `tl1_ua` (top y 4388)
  against the row y 4353-4372 above it, the inverter's own output: down x 2667 (`tl1_r32.py cut x 2667 4346 4404 --w
  5`, and at -608 and +1345) the row's poly to y 4372, a line y 4374-4376, **ground y 4378-4384** (chip 2
  114-136/126-131/80-81; the clean shot field's green 84-93/124-151), a line y 4386-4390, the cap from y 4392: two
  polys, at all three places. The stub on `tl1_ua`'s west box (`P 2532,4537:2575,4557`): poly x 2536-2544, an end line
  x 2532-2536, ground x 2518-2530 in both chips with field's green in chip 2's stripped shot, at the master and at
  +1345 (at -608 it is the row of `tl1_w4287`, as drawn). The top of `tl4_w4068`'s first column (y 3282): ground north
  of y 3272 (and run 12, piece D). Gate 2 of `tl1_ub` against the third pull-down's gate in line with it: ground
  x 2672-2680 in both chips at all three places.
- **The four comments that said a poly was not followed** are corrected in `trace/tl1.txt`: gate 2 of `tl1_ub` (it ends
  at x ~2670; what was "seen to x 2762" is the third pull-down's gate), the vertical at x 2110 (followed in run 5), the
  top pad's poly east under R1 (drawn to the pad (2826,2553) since the fourth round), the three long stretches of
  `tl4_w4068` (piece A).
- **No pass transistor.** Every transistor of this file is a load or a pull-down of a static gate (the twelve
  equations of `tools/t.sh tl1 netlist.py`); the `?B` items are the two cells' load ties.
- **Boxes with a tab at the other units of the build.** The NOR against `tla`'s unit 1,562 px south (`b_nor_m.png`,
  `b_nor_c.png`, 2.3x, chip 2's metal shot and the clean shot): the output box and the tie box under W in both, nothing
  else. The inverter against `tla`'s 1,041 px north (`b_inv_m.png`, `b_inv_c.png`): the node box and the tie box in
  both. The latch pair at its three places (`b_lat_m.png`, `b_lat_c.png`, 1.5x): the four boxes of the cells at each,
  and the one known difference (the west box's poly is a row at -608).
- **Nothing undrawn along the rails.** R1 and R2 south of `tla`'s pieces (`sw1.png`, `sw2.png`, 2x, every package's
  trace outlined; `tools/railprof.py 2604 2646 5320 5700`: eight rows of poly over field, all drawn, by this file, `tla`
  and `amrw`; `tools/undrawn.py 2540 5320 2860 6350`: 3 %, the field under R2 and the strip's last 30 px) and R1 north
  of y 3005 (`sw3.png`): rows over field, each outlined; the olive boxes between the rows in the clean shot are the
  open gaps between the metals (plain ground in the metal shot). `.venv/bin/python tools/wl_open.py 2440 3550 2600 5000`
  (open poly and diffusion of chip 2's shots against the drawing, west of R1): four groups, each a sliver 5 px wide or
  8 px tall along a metal's margin or an edge line (`tl1_r32.py cut x 2590 4856 4980 --w 5` through the two on the wide
  NOR: the node is plain from y 4871 to y 4916).

**Piece C: each load's gate poly beyond its tie box (R32(d)).** Cuts with `tl1_r32.py cut` (5 px wide) out of each box
to 50 px or to the next drawn thing:

| Tie | Beyond it |
|---|---|
| the NOR's (2683-2707, 3675-3700), under W | west: ground x 2664-2676 in both metal shots (row y 3689); south: the box's bottom line y 3700-3709, then pink field under W from y 3712 to y 3736 (down x 2695), then the next unit's box |
| the inverter's (2712-2748, 4291-4318) | south: ground y 4324-4344 (down x 2730), then `tl1_ua`'s row; east: ground x 2750-2774 (row y 4305), then R2 |
| the wide NOR's (2720-2758, 4937-4958) | south: ground y 4970-4996 (down x 2740), then `tla`'s next plate from y 5003; east: ground x 2764-2772 (row y 4948), then R2 |
| `tl1_ua`'s and `tl1_ub`'s, three places each | run 9's readings stand (ground west of the bar's end; the tab ends in the box with field from y 4648); the matrices of piece E show the same at the copies |
| `tl1_ua`'s inverter's load | its gate poly is the output row itself; west of its pad (2562,4361) ground x 2520-2544 in both chips at all three places, east of its end (x 2745) ground |

Nothing goes on from any of them.

**Piece D: the node boxes' edges (R32(e)).** Views with the trace outlined (`e_nor.png` 4x, `e_wnor.png` 3.6x,
`e_uab.png` 2.9x, `e_inv.png` 4x; chip 2's two shots and the clean shot) and a column just west of each node's west
edge in both metal shots with chip 2's stripped shot's red minus green: the NOR's node (down x 2538, y 3598-3672), the
wide NOR's (x 2538, y 4858-4930), the inverter's (x 2528), `tl1_ua`'s west box (x 2524, three places) and `tl1_ub`'s
column (x 2543, three places). Between the rows that are drawn there is bare ground in both chips and field's green in
the stripped shot at every one; nothing but the drawn rows leaves a node westward. North and south each node ends on its
gates; under R1 and east of it the stacks were read in runs 12 and 13.

**Piece E: the seven ties that stood on a saddle (R61), by the flank test.** The test (tracing guide, trap 24;
`tools/bc4_flank.py`): the entering diffusion's own edge line is heavy on the flanks of the box and only a saddle on
the box's own columns or rows, with the box's ring in line with it or inside it; the box's field-facing sides are the
control for "heavy". Clean shot's red unless said; master / 608 north / 1,345 south.

- **`tl1_ua`'s (box 2683-2706, 4500-4522; the node's strip enters from the south).** `tools/bc4_flank.py v 4500 4540
  2688 2698 2668 2676 2708 2716 --layers acid1b,acid` and with `--at 0,-608`, `--at 0,1345`: the strip's top line at
  y 4522-4524 reads 28-36 / 27-33 / 33-34 on the west flank and 70-75 / 62-71 / 63-66 on the east flank, and 143 / 134
  / 126 under the box's centre, between 196-204 in the box and 191-206 on the strip. Chip 2's stripped shot: 33-43 and
  24-28 on the flanks, 80-91 under the box. The box's field-facing sides (`tools/tla_mat.py acid1b r 2662 2722 3 4494
  4546 2`): west 26-45, east 46-95; the top band, where the poly enters, 76-100. Both flanks: **passes**.
- **`tl1_ub`'s (box 2672-2695, 4619-4639; the strip under W enters from the east).** There is one flank only: the
  strip's top is the box's top. `tools/tla_mat.py acid1b r 2662 2722 3 4610 4662 2` (and at y 4002-4054; `2671 2713 3
  5957 5999 2`): the strip's west edge line south of the box (x 2689, y 4640-4644) reads 47-54 / 44-55 / 41-48; on the
  box's rows the same line (x 2692-2695) 108-142 / 126-155 / 133-150, between 165-213 in the box and 151-196 on the
  strip. Chip 2's stripped shot at the copies: 58-64 on the flank, 95-131 on the box's rows. Field-facing sides: west
  39-50, south 39-47; the north side, where the tab enters, 81-96. **Passes on its one flank.**
- **The wide NOR's (box 2720-2758, 4937-4958; the tail's tongue enters from the west).** One flank only: the tail ends
  with the box (one bottom line y 4956-4958 under both, 30-57). `tools/bc4_flank.py h 2702 2762 4944 4953 4920 4930
  4961 4967 --layers metal,acid,metal1,acid1b`: the tail's east edge line (x 2724-2726) reads 50-58 in chip 2's metal
  shot and 78 in its stripped shot on the rows above the box, and 100-115 and 132-141 (no dip: brighter than the tail)
  on the box's rows; the box's ring on that side (the bar x 2730-2735, 69-93 in both) lies 6-9 px inside the tail's
  edge. Field-facing sides in chip 2's metal shot: east 57-72, bottom 30-79. **What is lighter on the box's rows is the
  tail's edge line only. The bar is not lighter than the box's east side** (69-93 against 57-72 in the metal shot, 71-87
  against 83-99 in the stripped shot; review round 15): it is the ring, one line of 5 px with the tongue's cell on one
  side and the centre on the other and no room for field. Chip 1's two shots are black or dark over
  the tail's end and do not decide (as run 10 found). **Passes in chip 2's two shots, on its one flank.**
- **Seen at `tl1_ua`'s tie, all three places** (believed, not used for the result): a second light line under W across
  the node's strip 12-14 px south of the first (y 4534-4537: clean shot 144-160, chip 2's stripped shot 85-105), as
  long as the box is wide (x 2683-2707) and absent on both flanks. It is not an outline (those read 25-75). It fits the
  edge of the buried contact's window lying on the strip; `tl1_ub`'s "second and third saddles" of run 9 (down x 2703,
  across y 4644-4646) are of the same kind.

The ties stay as drawn. What the test cannot show is what it could not in runs 9 and 10: poly through each box's own
dark band.

### Run 15 (2027-01-02): re-read items R41 and R12 for this file; the one `?M` firm, no connection changed

Three pieces, read mostly as text. New tools: `tools/tl1_r41.py` (the stretch against the copies of the build under it:
`pair`, `own`, `cut`, `step`, `row`, `body`) and `tools/tl1_r12.py` (every copy of the cells' two ties and what carries
each). Also `tools/eof_edgepair.py`, `tools/eof_greenw.py`, `tools/tl3_thin.py`, `tools/findcell.py --over`,
`tools/dbus_localmatch.py`, `tools/eof_copies.py`. Views in `cache/scratch/tl1/`: `r15_gamma.png`, `r15_mos_metal.png`,
`r15_cell_metal.png` (4x). **One line of geometry changed (`?M` to `M`), no connection**: `tools/t.sh tl1 sameconn.py
6174d90d` and `.venv/bin/python tools/sameconn.py 6174d90d` both end `connections identical`; full extraction 2,580 nets,
5,421 transistors, 0 errors, 0 warnings. `tools/unsure.py --equations`: 1,517 of 1,648 equations firm (was 1,516), 311
uncertain items in the full trace (was 312); `tl1_w6022` = NOT(`ck_out` AND `tl1_w5706` OR `rst_ma` OR `tl1_w5841`) is
FIRM (was DEPENDS, by this stretch alone).

**Piece A. The force line over the tie of `clk_tl`'s load, y 7889-7945 (R41; AMB-069): one metal, drawn `M`.**

What lies under it (`trace/tla.txt`, its review round 20): the tie box of the load of the inverter that makes `clk_tl`,
ring x 2697-2722, y 7905-7935 (`B 2698,7906:2722,7935`), the plate's lower band coming in from the east as a tab, the
node's tail from the north. **The box is wider than the metal on its east side and the metal reaches 11 px beyond it on
the west**: the metal's edge lines stand at x 2686 and x 2709 in chip 2's metal shot and at x 2687 and x 2708 in chip
1's, on every row of the plain stretches y 7806-7864 (59 of 59 rows, both chips) and y 7948-7982 (35 of 35)
(`tools/t.sh tl1 eof_edgepair.py 2686 2707 7806 7864 --brief`); the box's own lines stand at x 2697-2699 and x 2719-2722.
So neither line of the metal coincides with a line of the box (this is not the case of trap 27 (b)).

Copies of the build (`tools/findcell.py 2690 7856 2780 7940 --min 0.6 --orient 0,m0,180,m180 --layer acid --over 2697`,
each placed on the box's east part with `tools/dbus_localmatch.py 2710 7898 2748 7942 DX DY 8 metal`; every one has a
firm `B` there): `lc2`'s at +(3059,1040), **under `lc2`'s thin metal x 5749-5763, which lies over its box as ours does**
(firm since `eof` run 85); and four with **no metal over them**: `wl`'s +(8829,-413), `bl0`'s +(2,6789), `eof`'s
+(7940,8653) and +(9197,-5185).

| Test | Ours | Controls |
|---|---|---|
| Both edge lines, row by row (`tools/t.sh tl1 eof_edgepair.py 2686 2709 7889 7945 --brief --shifts=...`; 57 rows) | chip 2: both on 48, west only 4, east only 3, neither 2; chip 1: both 26, east only 23, west only 4, neither 4 | the pair moved: chip 2 0 rows at -5, 4 at +5, 18 at +8, 22 at +11 (the box's own lines); the four uncovered copies (`tl1_r41.py pair NAME --brief`): both on 0 of 57 rows in either chip, 12-29 rows at +11; `lc2`'s: both on 43 (chip 2) and 40 (chip 1) |
| Lines that are the metal's own (`tl1_r41.py own`; y 7885-7949, 65 rows): found at ours and neither in the clean shot at ours nor at any uncovered copy | chip 2: west on 60 rows, east on 56, neither on 2 (y 7911-7912); longest run without the west line 4 rows, without the east 5 (y 7908-7912). Chip 1: east on 54; west on 35 (as a line it is lost on most of y 7912-7937); longest run without the east line 8 (y 7904-7911) | clean shot: no line at either place on any row; uncovered copies: none in chip 2 but an east line on 3 rows at one of `eof`'s; in chip 1 an east line on 3 rows at `bl0`'s, a west line on 3 rows and an east on 1 at that one of `eof`'s |
| The west edge as a step (`tl1_r41.py step`; y 7906-7940, every row): where the brightness falls half way from the ground west of the metal to the dark | chip 2: x 2683.4 (2683.2-2684.3); chip 1: x 2684.5 (2684.0-2684.9); on the plain stretch y 7950-7980: 2683.4 and 2684.3 | `lc2`'s: 2683.4 and 2683.5; uncovered copies (the box's own west ring): 2692.0-2692.4 (2691.0-2694.5) in chip 2, 2690.5-2692.2 (2689.9-2696.1) in chip 1 |
| The box's bright centre, east half-height x (`tl1_r41.py cut`; y 7914-7932) | chip 2: 2704.2-2706.1, peak at x 2701-2703: cut at the metal's east line; chip 1: no bright centre (bumps of 51-86) | `lc2`'s: 2704.7-2705.7; uncovered copies: 2712.5-2713.9 with the peak at x 2706-2709 (chip 2); 2711.2-2713.3 on y 7914-7930, with peaks of 112-129 on y 7918-7928 (chip 1) |
| Clean shot over the box's centre (`tl1_r41.py row 7920 --layers acid1b --ch r`, and `--ch rg`) | cream, red 185-212 at x 2704-2712, red over green by 15-40 (rows y 7920, 7924): protected | `lc2`'s: 178-202; uncovered copies: dark, red 37-132 |

So **both chips show both edges of the metal across the box**: chip 2 as lines, on all rows but the box's north bar;
chip 1 the east one as a line and the west one as the step at the metal's place, 6-9 px west of where an uncovered
copy's box begins. The metal's **body** is not seen over the box in chip 1, and in chip 2 only as the bright centre
x 2698-2704 (an uncovered box's centre is bright too, so that alone shows nothing: trap 27); the reading rests on the
edges, on the cut centre and on the clean shot's protected colour. On the rows of the box's north bar (y 7908-7912 in
chip 2, y 7904-7911 in chip 1) only the west edge is seen; a break shorter than that bar is not excluded by the east
line and is by the west step, which runs through those rows at its place in both chips.

- **No pad** (trap 27 (c)): where both lines are found they are 22 px apart in chip 2 (21-23) and 20 in chip 1 (19-22),
  on no row 25 or more; on the plain stretches 23 and 21; on the metal's own end pad (2697,7780) 27 and 26, with 25 or
  more on 24 of 29 and 23 of 24 rows (`eof_edgepair.py 2686 2709 7764 7796 --win 5`). `r15_gamma.png` (4x; both metal
  shots brightened, the clean shot, chip 2's stripped shot): the two lines run straight from y 7880 to y 7950, no ring.
- **No contact** (trap 27 (d), trap 26): `tools/t.sh tl1 eof_greenw.py 2686 2709 7885 7949`: in the clean shot two
  patches between the lines, 10 px (x 2693-2695, y 7913-7918, 94/99/92) and 45 px (x 2693-2699, y 7931-7940, widest row
  6 px, 92/110/102): dim pixels on the box's west ring and south-west corner; the end pad's hole by the same command
  (`... 7758 7800`) is 167 px, 15 px wide, 149/179/109. `lc2`'s copy has the same slivers (14 px, 27 px). Chip 1's fringed
  shot is green at x 2706-2710 on the centre rows (red minus green down to -35 on y 7920, -12 on y 7924) at ours **and
  at all four uncovered copies** (down to -23, -37, -55 and -21): the build's own look there, not a hole. Chip 2's
  stripped shot is solid between the metal's lines over the centre (red over green by 17-52 at x 2698-2706;
  `tl1_r41.py row 7920 --layers acid1b,acid1,acid --ch rg`, and row 7924).
- What run 6 wrote of this stretch ("the clean shot greenish at x 2695-2701, y 7913-7940") is the box's west ring under
  the metal, not a hole; `tla`'s box was redrawn 18 px further west after run 6 (its review round 20), which is why the
  trace's old comment named `D 2700,7890:2725,7930`.

**Piece B. The six `?` items left in `trace/tl1.txt` (R12): where each stands.**

They are the two load ties inside the cells: `tl1_ub` (`?P 2676,4608:2694,4648`, `?D 2676,4624:2705,4648`,
`?B 2672,4620:2696,4650`) and `tl1_ua` (`?P 2685,4495:2705,4516`, `?D 2685,4504:2707,4530`, `?B 2681,4499:2709,4520`).
Each tie joins a load's plate to its own output node; without it the plate floats and the gate has no equation.
`.venv/bin/python tools/tl1_r12.py` lists all 36 copies (the two masters and 17 placings of each cell in `tl1`, `tl3`,
`tl4`, `tl5`, `lc1`, `lc2`, `bc2`, `eof`) with what is drawn on each:

- **In this file no join rests on them.** At the masters and at this file's two other places of each cell the tie is
  carried by firm items drawn beside the `@inst` lines (`trace/tl1.txt` lines 345-364: run 9, each read at its own place
  in four shots; run 14, the flank test, R61). `tools/unsure.py --equations 'tl1_w'`: every equation of the strip FIRM
  but three marked INPUT? by `rst_ck` (`tl3`'s thin metal, AMB-033, not this file's).
- **31 of the 36 copies are carried firm** by items the placing package drew beside the copy (`tl3`, `tl4`, `tl5`,
  `lc1`, five of `lc2`'s six, `eof`'s eight); there the cells' `?` items add nothing.
- **Five copies rest on the cells' `?` items alone, and are assumptions** (AMB-026; not this package's to read):
  `bc2`'s latch units a and b (`trace/bc2.txt` lines 10, 11, 65, 66; boxes (10621-10649, 14953-14974), (10612-10636,
  15074-15104), (10622-10650, 15429-15450), (10613-10637, 15550-15580)), never read at their own places (the units were
  traced on another model: R31), and `lc2`'s latch B's `tl1_ub` (`trace/lc2.txt` line 10; box (5731-5755, 8243-8273)),
  read by `lc2` and not decided (`notes/blocks/lc2.md`, Ambiguity 18). The equations that depend on them:
  `bc2_w15000`, `bc2_w15029` (unit a), `bc2_w15476`, `bc2_w15607` (unit b), `lc2_w8215` (and `lc1_w7733` through it);
  `tools/unsure.py --equations` says DEPENDS for each, with no equation without the `?` items.
- **So the items stay `?` in the cells**: drawn firm there they would make those five ties firm unread. They go when
  `bc2`'s four and `lc2`'s one are settled at their own places (R35, R31).

**Piece C. The cell `tl1_ub`'s own thin metal (`M 2565,4352 y4775`) over the cell's two west boxes, at this file's three
places (R41: not read by trap 27's tests before): one metal, as drawn.**

Its edge lines stand at x 2557 and x 2579 (chip 2; x 2558 and x 2579 in chip 1) on the plain stretch y 4396-4440 (both on
45 and 42 of 45 rows, none in the clean shot; `eof_edgepair.py 2557 2579 4396 4440 --brief`); the body is x 2560-2576
(drawn 3 px west of it, left). Under it lie `tl1_ua`'s node box (`B 2550,4531:2577,4562`) and `tl1_ub`'s
(`B 2551,4663:2575,4692`), **each about as wide as the metal**: the clean shot has a line at the metal's west place on
20-27 of each box's rows (`tl1_r41.py own --xw 2557 --xe 2579 --y0 Y --y1 Y --pad 0`), so on a box's centre rows no line
is certainly the metal's own (trap 27 (b)), and every copy of the cell carries the metal, so there is no uncovered copy.
What shows the metal there:

- **Its body is seen over each box's centre, as metal's yellow, in both chips.** `tools/t.sh tl1 tl3_thin.py 2558 2578
  Y0 Y1 --thr 176 --min 12` (y 4384-4745 at the master, and moved by -608 and +1345): nothing dark for more than 14 px
  but one stretch at the master (below), and the 12-14 px bars are the boxes' north and south rings. `tl1_r41.py body`
  (the brightest red across the body with its green, per row): over the upper box's centre rows red reaches 248, 201,
  228 in chip 2 and 236, 231, 201 in chip 1 (master, -608, +1345), over the lower box's 209, 217, 244 and 240, 224, 219,
  with green up to 206: yellow (red 176 or more and green 128 or more) on 12-22 of each 44 rows. **Control, a
  buried-contact box's centre with no metal over it** (the four uncovered copies of piece A's box, by the same command):
  red at most 170, green at most 145, yellow on 0 of 19 rows at all four in both chips. (A control of the kind, not of
  this build.)
- **The metal's own lines reach each box** (the strings of `tl1_r41.py own`, at the three places): above and below the
  upper box both lines, with none in the clean shot, on 8-10 rows; at the lower box the east line from above the box
  into its north rows (14 rows or more; the west line is mostly not found as a line there, where the body is yellow),
  and below the box the west line (the east one too at the master and the north copy; at the south copy the clean shot
  has a line at the east place there). On the boxes' centre rows, 4-13 rows in a run, no line is certainly the metal's
  own.
- **The master's one longer stretch, y 4686-4716 (31 px below yellow in both chips)**, is the lower box's south ring, 5
  half-bright rows (y 4699-4703: red 133-157, green 121-136, where the two copies are yellow on 2-3 rows) and the north
  edge of the gate row y 4708-4728. **The metal's west line is there** (x 2556-2558) on y 4693-4704 in chip 2 and
  y 4693-4708 in chip 1, where the clean shot has none at that place (`tl1_r41.py own --xw 2557 --xe 2579 --y0 4684
  --y1 4720 --pad 0`). The east line the tool finds there is **not certainly the metal's** (corrected after review
  round 16, 2027-01-02: these notes said "both of the metal's own lines"): the clean shot has a dark outline at
  x 2572-2576 on those rows (red 47-57 at y 4696, 74-80 at y 4700; `px.py row 4696 2548 2586 2 metal,metal1,acid1b`),
  the west edge of the drawn stack diffusion, 3-5 px inside the tool's window, and chip 2's minimum lies at x 2574-2578.
  The body is only ground-bright there in chip 2 (red 130-154, against 186-192 at the two copies) and 143-171 in chip 1
  at all three places. Dim, not broken (the trace's comment of run 2 said so from a view): that stands on the west line
  and on chip 1 reading alike at the three places.
- The clean shot is protected cream over both boxes' centres at the three places (201-207/168-183/130-137;
  `tools/eof_copies.py tl1.txt:303`, `tl1.txt:179`). **At each box's south rim it has a green block between the metal's
  lines** (added after review round 16, 2027-01-02: these notes said only "protected cream", and "no contact on either
  box: run 12 (R20)", where run 12 read the lower box alone, at (2563,4677)). `tools/t.sh tl1 eof_greenw.py 2557 2579
  Y0 Y1 --layers acid1b`: upper box 86 px (x 2555-2572, y 4550-4557, red minus green -34) at the master, 71 px (-39) at
  the north copy, 30 px (-16) at the south one; lower box 61 px (x 2560-2571, y 4680-4687, -21), 80 px (-39), 24 px
  (-12). The thin metal's two pad holes, the certain contacts of this metal, by the same command: 91 px (-18) and
  137 px (-25). So by the clean shot alone the blocks are as green as a hole. **They are the boxes' floor, not holes**
  (trap 26), by the two other stripped shots through the same places (`px.py row Y 2554 2574 2 acid1b,acid1,acid` at
  y 4554, 3946, 4684, 4076, and y 4770 at the bottom pad's hole): **chip 1's fringed shot is red over green there** (142/126/95, 177/144/107, 164/132/105, 173/147/109 at
  x 2564; green over red by 5 at most, at x 2560-2562 of y 4554) and `eof_greenw.py --layers acid1` finds nothing
  between the lines but slivers of 4-15 px at the east line, where the bottom pad's hole is green in it (131/166/77
  at x 2550; 146 px, -43). Chip 2's stripped shot says less: red over green by 11-61 at x 2560-2564 of the four rows
  (142/103/90 to 185/136/110), against 11-20 in the hole (184/173/111, 197/177/115). No ring and no widening of the
  metal at either box in the metal shots (the reviewer's `c_m4_metal.png`, `c_m4_metal1.png`). The top pad's hole is
  not such a control in chip 1's fringed shot (21 and 15 px only). So no contact on either box stands on chip 1's
  fringed shot and the metal's unchanged width; the lower box also on run 12 (R20).
- `r15_cell_metal.png` (4x, the three places side by side, y 4518-4728): one ladder of bright segments between the bars
  of the edges beneath, the two edge lines straight through.

The cells' other thin metal (x 2736-2748, drawn beside the cells: `M 2742,4484 y4714` and its two copies) has no box
under it and no stretch dark for more than 13 px outside its top pad (`tl3_thin.py 2734 2750 4480 4680 --thr 176 --min
12`, and at -608, +1345).

## Ports

| Name | Layer | Where it crosses | Direction | What |
|---|---|---|---|---|
| `rcs_e4` | M | (2500,5232), onto `tla`'s metal | driven here | the long control line of the step logic |
| `tl3_e3550` | P | (2817,5460), east | into the block | gate 2 of `rcs_e4`'s NOR; row under the foot, on east past x 3400 |
| `rcs_x1` | P | (2817,5372), east | not known | row under the foot, on east past x 3400; on the same metal x 2457 the pads (2458,4026) and (2458,4635), each the gate of a pull-down (units at y 3982 and y 4590) |
| `rcs_mn3852` | P | (2817,2857), east | into the block (its other ends are gates) | row above the cluster; the data of the first latch (gate 1 of `tl1_w4287`, and the inverter `tl1_w3752`) |
| `ck_out` | M | (2856,2811), east, from the pad (2830,2811) | into the block (a gate is its only other end) | gate 2 of the NOR |
| `rst_ck` | P | (2817,2899), east | into the block (its other ends are four gates) | gate 1 of the NOR `tl1_w3636`; the enable of the second latch (a series gate in each of its two gates) |
| `tl4_w4068` | M | (2852,2553), east, from the pad (2826,2553) | into the block (its other ends are two gates of the third latch) | long wire down the west side; the third latch's data |
| `rcs_c1` | P | (2405-2420,2500), north | driven in `tla` | `rcs_c1`'s poly line, on north: a gate of `eof`'s NOR `r5nor` (coordinator, 2026-11-19) |
| `tl1_w2637` | P, M | (2448-2463,2500) north; (2852,2637) east, from the pad (2827,2637) | driven from the north: the output of `eof`'s NOR `r5nor`, `tl1_w2637` = NOR(`tl1_w5936`, `rcs_c1`, `sl_eq_r5_n`) (coordinator, 2026-11-19) | passes: poly from the north, row y 2636, metal east |
| `sl_eq_r5_n` | P | (2493-2508,2500) north; (2817,2591) east | driven from the east (`eof`'s inverter on R5's match); its poly north ends as a gate of `eof`'s NOR `r5nor` (coordinator, 2026-11-19) | passes: poly from the north, row y 2591, on to a pad (2867,2595) |
| `tl1_w5936` | P | (2372-2388,2498) north | driven outside (`tl2`'s upper inverter, by the row y 6237) | the far end of the wire up the west margin: the north-edge poly turns north out of the strip |
| `vss` | M | (2600-2650,2500) north | - | R1, on north |
| `ck_out` | M, P | trunk contacts (2365,5847) (`tla`'s) and (2372,6061) | from `tla`'s trunk | the third latch's enable: two gate rows |
| `rst_ma` | M | (2692-2705,15972) | from outside: `bl0`'s wide inverter (`rst_ma` = NOT `rst_n`) | run 7: the MA force line's south thin metal meets `bl0`'s metal `M 2700,15972 y16026` at `bl0`'s north port; every end in this package's drawing is a gate (the third latch's clear, the force pull-downs of copies m0-m9). Run 6's port (2690-2704,8255) is gone: the line is drawn through |
| `rst_ma` | M | (2692-2706,16026) | from outside: the same metal of `bl0`, south of its pad (2700,15999) | run 8: the force line on south from `bl0`'s south port past the pads of copies m10-m13 to its end at (2699,18731); every end a gate |
| `tl1_w6022` | P | (2817,6195), east | driven here | the third latch's output; row straight under the rails |
| `tl1_w5936` | P | (2817,6237) east | driven from the east (`tl2`'s upper inverter) | the row under the rails; by the metal x 2500 and the row y 5935 to the wire up the west margin |
| `vss` | M | (2600-2650,6350) south | - | R1, on south |
| `vcc` | M | (2780-2832,6350) south | - | R2, on south (seen at 2.1x to end at about y 6455 on a metal going east; `sc10.png`) |

The same ports, one per line: `ports.d/tl1.txt`.

The rows y 2812, 2857, 2899 were read at 2.5x (`n2.png`) from their pads to x 2820: straight,
under R1, thin metal E's north arm and the wide VSS metal x 2733-2785, no pad on
the way; the row y 2812 ends on a pad (2830,2811) (`n10.png`).

## Ambiguities

- The wide NOR (`rcs_e4`): the diffusion's continuity across R1's west edge at x 2600 is
  not seen directly (a dark line sits on the rail edge, as at every rail gate here); the
  outlines continue across. If it were a break, the output contact would be cut off from
  the load. Drawn firm; review round 1 could not decide it either.
  **Read, run 11 (2026-12-27; AMB-024, R87): one diffusion.** The under-rail box's west outline, 10 px of dark where
  ground lies west of it, is absent on the node's rows in chip 2's metal shot and on the gate and source rows in the
  clean shot; three other crossings of the same edge read like the node's rows, in chip 2's metal shot and in the clean
  shot's thin bar (Logic, "Run 11"; review round 11).

- **The load of `rcs_e4`'s gate**: its width and the tie of its gate: **read, run 10** (66/40; the tie firm). What is left is below ("Run 10").
- **The joins across R1's west edge** (x 2600) in the wide NOR: as in `tla`. Read in run 11: one diffusion (above).
- **The dark dots on R1** at (2625,2855) and on the wide metal at (2765,2820), (2775,2905) in
  the chip-2 metal shot, where the three rows pass under: no pad in the clean shot; taken as dirt.
- `tools/tla_tracks.py` reported the metal x 2457 broken at y 4683-4869 and the metal x 2500
  at y 5196-5238; `tools/follow.py` and the photos show both continuous (a poly lies beside or
  under them there). Its breaks need a look every time.

- **The unit at y 4590-4800** (and its copy): the joins of the column's arm and of the node
  across R1's west edge (x 2590-2600) are covered by the rail's edge line, as in every unit
  here; both are drawn without `?` on the evidence in the Logic section (tan to x 2588 in the
  clean shot, diffusion at x 2589-2595 in the chip-2 stripped shot, edge lines running into
  the rail in both metal shots). If the arm were not joined, `rcs_x1`'s transistor would
  hang; if the node were not, `tl1_w4678` would have that one pull-down only.
- **Is thin metal W on the node `tl1_w4678` at about (2693,4688)?** No ring, no green hole,
  in either copy (Logic, "East of R1"): not drawn.
- **The tie of the load of `tl1_w4678` / `tl1_w4070`** (heavy box (2673-2697, 4622-4648), copy
  608 px higher): `?`. If the plate were not tied to the node, the load's gate would hang.
- **The join of the diffusion south of the third pull-down to the rail's VSS box** through
  the gap between R1 and thin W (x 2660-2682, y 4782-4796): covered by the gap's dark
  outline in the clean shot, as the node's strip is at y 4670-4698; read from the chip-2
  stripped shot (Logic). Drawn without `?`. If it were not joined, the third transistor
  would hang (the diffusion south of it has no other exit: closed U, field to the east).
- **The ties of the loads of `tl1_w4703` / `tl1_w4287`** (heavy box (2683-2708, 4500-4524),
  copy 608 px higher): `?`, like the ties of `tl1_w4678` / `tl1_w4070`. The four ties carry
  the cross-coupling of the two latches (Status).
- **`tl1_w4287` = the wire `tl1` called w4095**: one net only through such a tie; an alias, not a rename.
- The joins across R1's edges in `tl1_ua` (the stack's part west of the rail at x 2578-2600;
  the node's west part at x 2590-2604; the node through the gap x 2660-2684) are covered by
  the rail's edge lines as everywhere in this column; drawn without `?` on the chip-2
  stripped shot's colours (Logic).
- The stack of `tl1_ua` is drawn to x 2650 under the row gates (the vertical gate poly
  begins at x 2653); the real east edge may be 5 px further: a width, not a connection.
- The gate of the third pull-down (the band y 4744-4766) is a different poly from gate 2
  (`tl1_w4360`, in the copy `tl1_w3752`), which ends in a rounded end at x ~2670 with plain
  ground across x 2672-2682 (review): 10 px apart.
- **Run 6: the thin metal x 2690-2703 over the tie of `clk_tl`'s load, y 7889-7945**: `?M` (Logic). The two
  readings: one metal that is dark over the box (drawn), or a contact onto `clk_tl`'s inverter's output (no
  ring, no bright centre, no pad). What would settle it: nothing in these photos (trap 27).
  **Settled in run 15 (2027-01-02): one metal, drawn `M`** (Logic, "Run 15", piece A): the metal's two edges are seen
  across the box in both chips against four uncovered copies of the box; no pad, no hole. "Nothing in these photos" was
  wrong: trap 27's last paragraph (2026-11-30) gave the tests.
- **Run 6: the clean shot is green under the thin metal at y 8163-8181 in copy m0** (133-152/172-190/82-90 at
  x 2688-2700; `tools/px.py col 2695 8150 8196 3`, `row 8172 2664 2730 3`), where the cell's diffusion band
  crosses under the line and the metal is very bright between two bars (trap 36). Not a contact: the metal keeps
  its width (13 px, ground both sides), the two bars are straight lines across the whole map (the band's edges),
  the same band is as green in the open 20 px west (x 2664-2676, y 8177: 120-161/152-172), and in copy m1 the
  same place has the same bars and brightness in both metal shots with no green (163-169/112-140). A contact
  there would tie the line to the cell's ground.
- **Run 6: `mal`'s copy m0 sits about 5 px south-east of the photo at the pad** (contact centre measured
  (2729,8227); the instance has it at (2734,8232)). `mal`'s placement; nothing here depends on it.
- **Run 7: none of the line's dark stretches south of y 8255 is drawn uncertain.** Trap 27 asks for `?M` where a
  thin metal is dark for 14 px or more over a load-tie or node box. The 23 such stretches of y 8255-13830 and the
  five of y 14797-15972 are edge lines that cross far beyond the metal, or the metal dim on a poly with the clean
  shot protected under it (Logic, run 7); none lies over a box, and none is greenish in the clean shot with dark
  metal. If a reader takes one for a box, the join at stake is the line's own continuity (m0-m9 and `rst_ma`
  as one net).
- **Run 7: each tab is read from numbers, not seen** (as m0 in run 6): at 5x and 6x the photos are too blurred
  (`r7_t8`; the reviewer says the same). Between the line's core and the tab there is a dark bar at x 2700-2704
  (chip 2 87-136, chip 1 63-97): the diffusion edge under the metal, inside the line's own width (Logic). The other
  reading, a gap between two metals, does not fit: north of the pad's row the line's own metal is bright at
  x 2700-2702 and its east edge is at x 2706-2710, and on the pad's row the metal reaches x 2712. In m8 chip 1 does
  not show the tab (66-96 at x 2706-2714) where chip 2 does (144-176).
- **Run 7: the line over the west edge of an undrawn unit, 267-317 px south of each pad's row (ten places)**:
  dark on its west two thirds for 45-50 px, bright on the east third. Readings: one metal that passes over (drawn,
  firm), or a contact onto that unit. Against a contact: no ring, no pad, no widening, no hole in the clean shot.
  What the units are is not known (they are in `larr`'s region: its left-column cells); when one is traced, look
  at its node under the line again.
- **Run 7: chip 1 is damaged on the track at y 11540-11690** (between copies m5 and m6): the line there is read
  from chip 2 alone (`r7_g56`).
- **Run 8: is the line's south end (2699,18722) a contact onto copy m13's output poly row?** Read as no, and
  drawn without one. For a contact: the line ends exactly on the row, and chip 2's stripped shot has a bright
  yellow-green oval on the row under the end (x 2695-2706, y 18716-18731; 139-147/154-162/55-62), which the plain
  crossings of the same row under the same line in m12 and m11 do not have (`r8_mos6_acid`). Against: both
  stripped shots of chip 1 show protected poly without a hole there, exactly as at those two crossings, while the
  line's three known pads have a hole in the same shots; both metal shots show the end like the crossings (no
  ring on the sides, no widening); chip 2's oval is not what its known contacts look like in that shot either
  (those are pale, red over green, 191-198/172-186/98-107) on its east two thirds, though its west third is as pale
  and bright as a pad's centre (198/191/111, x 2694-2696: review round 8, which weakens this one argument); the
  master cell's own line ends the same way over the last RA copy's output poly, with no pad and no oval (`ral`,
  about (16246,4353): the reviewer's control); and the circuit: the row is the output of MA13's
  latch cell, which the reset copy's wide inverter would then hold low outside reset. What the oval is is not
  known (a remnant at the metal's end is a guess). What would settle it: a third die; or MA13 behaving unlike
  MA0-MA12 on a real chip, which it does not.
- **Run 8: the last 30 px of the line (y 18702-18731) are not seen to be one metal with the rest.** The band (e)
  at y 18702-18716 is dark on the line in both chips (2-5 of 16), darker than at m11 and m12 (4-9), and as dark
  on the wide rail beside it. Drawn as one metal. Nothing depends on it while the end has no contact.
- **Run 8: none of the line's dark stretches south of y 16026 is drawn uncertain**, for the reasons of run 7 (they
  are edge lines that cross the whole text map, or the metal dim on a poly with the clean shot protected under
  it): Logic, run 8. The four places of kind (d) (the west edge of an undrawn unit; three of them north of the
  flipped copies' pads) are read like run 7's ten.
- **Run 8: the tab of m12 is seen in chip 1 only** (chip 2 has a dark blot over line, tab and ring at y 17845-17855).

- **Run 9: the four latch ties and the inverter's tie are drawn firm**, where they were uncertain. What is seen at
  each: the box, its centre, the plate's poly up to its top band, the node's diffusion open into it. What is not:
  poly through the top band of 10-12 px (Logic, run 9). If a tie were not there, that load's plate would hang; at
  the latches the cross-coupling would be cut as well.
- **Run 9: the three saddles round `tl1_ub`'s box** (x 2694, x 2703, y 4644-4646; clean shot 114-158 against 171-199
  on either side, about 4 px wide, in all three copies). Read as marks inside one diffusion. The other reading, an
  edge between two diffusions, would cut the box from the node's strip (x 2694) or the strip under W from the
  node box (y 4644); against it: the width and the depth (an outline here is 6-10 px and reads 35-60), and the
  same dip under the diffusion's entry into a tie box that is certain (the pilot's, (14520,14941): chip-2
  stripped 74-88 between 160s, its outlines 30-40; review round 9). What the box's inside is made of is not
  decided either (whether the poly is the west tab x 2674-2687 or reaches under W): colour fringes of about 3 px
  make point colours unreliable there. Both readings join the same poly to the same node.
- **Run 9: the inverter's tongue is seen in chip 1 only.** At y 4299-4308 the tail's east edge line is absent in
  chip 1's clean shot (164-192 at x 2712-2718 against 50-64 on the rows above) and weaker in chip 1's metal shot
  (75-85 against 56-59); in chip 2's two shots thin W's own edge line lies on it (66-81 against 55-68). `tla`'s
  control 1,041 px north reads the same way.
- **Run 9: at the master the chip-2 stripped shot is dark over `tl1_ub`'s box** (48-90 at x 2682-2692, y 4623-4632,
  where the two copies read 140-181). Taken as dirt on that die; the master's box is read from the other three
  shots and from the copies.
- **Run 9: the firm ties lie on the cells' uncertain ones.** Each place has both. It is deliberate (Logic, run 9):
  the uncertain ones belong to the copies in other packages.
- **Run 10: the wide NOR's tie is drawn firm**, where it was uncertain. Seen: the plate's poly down to the box's
  top band, the box and its centre (like two firm ties' centres in all four shots), the tail open into the box.
  Not seen: poly through the top band of 10 px. If the tie were not there, the plate of `rcs_e4`'s load would hang.
- **Run 10: what the box's west cell and the bar x 2730-2735 are is not decided** (Logic, run 10). The bar is a real
  line (chip 2 69-95, where the saddle between tail and west cell is 103 and the box's outlines 24-67), 6 px wide.
  If it were field between two separate things, the tail would end in the west cell on nothing and the box would
  tie the plate to nothing; a gap of 6 px is also under what separates any two features here.
- **Run 10: the join of the node's strip to the load's diffusion at W's east edge (x 2704-2711) is plain in the
  clean shot only** (no dip on the strip's rows); in the other three shots W's edge line lies on it, shallower
  there than on the rows above and below (Logic). If it were cut, the load would have no node side at all.
- **Run 10: the tail is read as diffusion by exclusion** (not poly in chip 2's metal shot; not field by its
  outlines and by the clean shot under W's margin) and by its being one plain area with the diffusion west of
  the plate. In the open the clean shot shows it dark grey to grey-green, not the green of a large diffusion
  (a narrow one in the open: trap 4).
- **Run 10: chip 1's metal shot is black at (2706-2720, 4936-4960)**, over the tail's lower end, and its first
  stripped shot is dark there too; its clean stripped shot and both shots of chip 2 show the tail. Taken as
  something on that die that the last cleaning removed.
- **Run 10: field between the two gate rows' ends (x 2697) and the diffusion's west edge (x 2706) is not seen as
  field**: the rows' rounded ends and the diffusion's outline are one dark stretch x 2698-2706 under W (clean shot
  only; review round 10 could not check it either). If a row reached the diffusion it would lie on the tail or on
  the band's west part, and no line crosses either at the rows' heights (Logic).

## Not done

**As it stands after run 15 (2027-01-02): nothing in the strip is undrawn and no Re-read item is left open for
`trace/tl1.txt`.** Done for the file: R19 and R87 (run 11); R20, R11, R94, R33, R28 (run 12); R46, R42, R35(b), R32(b)
(run 13); R39, R32 (a), (d), (e) and R61 (run 14); R41 (its one `?M`, firm; the cell's own thin metal at the three
places) and R12 (run 15). R32(c) was done in run 9.

- **Left, and not this package's**: the six `?` items of the cells `tl1_ua` and `tl1_ub` stay until the five copies
  whose ties rest on them are settled at their own places: `bc2`'s latch units a and b (four ties, never read there;
  boxes (10621-10649, 14953-14974), (10612-10636, 15074-15104), (10622-10650, 15429-15450), (10613-10637, 15550-15580))
  and `lc2`'s latch B's `tl1_ub` ((5731-5755, 8243-8273), read and undecided). `.venv/bin/python tools/tl1_r12.py`
  lists every copy and what carries it. When the five are firm, the cells' six items can be drawn firm (or removed: at
  every other copy the firm items beside the `@inst` line carry the tie) in one commit, checked with
  `tools/sameconn.py`.
- The cell's own thin metal (R41) is read here only at this file's three places; the copies in `tl3`, `tl4`, `tl5`,
  `lc1`, `lc2`, `bc2` and `eof`'s l15-l18 are their regions'. A lead, not looked at: at `tl5`'s copy a
  `tools/tl3_thin.py 5171 5185 3355 3778 --thr 176 --min 8` gives stretches of 144, 55 and 40 px dark in both chips.

- Seen and left in run 14 (under 5 px, or not this file's): the plate's top bar of `tl1_ub` runs 5 px further west than
  the cell draws it (run 9); `D 2600,6123:2652,6168` and `D 2600,4950:2652,5000` are 2-4 px past their east line (review
  round 14).

The list below is kept for its record; of its items only these are open, and none is a piece of tracing in this strip:

- Thin metal W is no longer this package's: `tla` drew it end to end (its runs 10 and 13, 2026-11-28: one metal
  from the top unit to the pad (2697,6413), `sl_l3`, with uncertain stretches over the boxes; re-read item R41). The
  entry on W below is this package's earlier record of it.
- The cells `tl1_ua` and `tl1_ub` keep their uncertain ties for the copies in `tl3`, `tl4`, `lc1`, `lc2`, `bc2`,
  each to be read at its own place (run 9). (The masters' measured offsets, re-read item R35(b), are corrected in
  the cells since run 13.)
- `rcs_e4`'s equation is marked only through `tl3`'s thin metal x 3948-3962 (trap 27; `tl3`'s).

- The four `?` ties of the latch gates' loads: **done, run 9** (Logic): read at all three places each and drawn
  firm outside the cells. The cells' own uncertain ties remain for the copies in `tl3`, `tl4`, `lc1`, `lc2`, `bc2`,
  each of which is to be read at its own place (the handoff says so).
- The wide NOR's load tie: **done, run 10** (Logic, "The wide NOR's load and its tie"): read and drawn firm, the
  load 66/40. `rcs_e4`'s equation is marked now only in the name of its second input, by `tl3`'s thin metal
  x 3948-3962 (`tl3_e3550`, six stretches over load-tie boxes), which is `tl3`'s and cannot be shown continuous
  from these photos (trap 27).
- **Thin metal W (x 2689-2703): its pieces and contacts. Two passes made (2026-11-17), not
  decided, nothing drawn; the inverter's output label (u3288_n) and thin metal W's lower label (thin_w) stay two names.** By the rule of two
  honest passes this stops here; what is established, for whoever has a new method:
  - **W does not end in the small cluster.** The "south end at about y 5952-5990" of the
    first pass is the third copy of the dark stretch over a `tl1_ub` tie box (below). The
    line runs on at the same x over the small cluster and the three rows south of it, out
    of the strip at y 6350, and ends on a pad with a contact at about (2695,6410), whose
    poly leaves east along y 6400-6420 (`sc10.png`, 2.1x, metal and clean shot: outside this
    package's region, not drawn; `ur`'s `lc_ck_s` metal on the same track begins at its own
    contact (2695,6590), 150 px further south). `tools/tl1_mrun.py 2684 2708 5300 6360 10`
    (the follower's metal test in both shots): metal on both sides of every dark stretch.
  - **Between y 3027 and y 6410 no place was found where W shows bare ground.** `tools/
    tl1_wcut.py 2693 2701 3030 6420 14` lists every stretch without bright metal; the long
    ones that are not dark are dim metal, shifted 5 px east (text maps of y 5036-5104 and
    y 4262-4304: a line of A-B at x 2698-2704 in both chips). The long **dark** stretches,
    where a cut could hide, are the same three in each copy of the latch: over the
    inverter's buried contact and column (master y 4348-4404, 57 px), over the lower unit's
    tie box (y 4607-4650, 44 px) and over the third pull-down's band and VSS strip
    (y 4692-4780, 89 px).
  - **The comparison the first pass proposed, made** (`tools/tl1_patch.py`, `tools/textmap.py`,
    `tools/px.py col 2702`; three-copy median `w7_m.png`, `w7_a.png`, 6.5x; `w5_a.png`):

    | Spot | Both metal shots | Clean shot under W's centre |
    |---|---|---|
    | tie box of `tl1_ub`, three copies: (2689,4631), (2689,4023), (2689,5976) | no bright metal for 34 px (y 4612-4646), R 20-97 at x 2702: darker than bare ground; a paler patch (chip 2: 8-A of 16, chip 1: 5-7) at x 2684-2694 | **grey-green 150-163/149-173/120-126, red minus green -4 to +12**, a patch about 20 px across (x 2684-2704, y 4626-4644); tan (protected) from x 2706 east and from y 4648 south |
    | standard load ties under W, certainly passed over: the NOR copy's (2696,3690), `rcs_in2`'s (2696,5252) | **bright metal (B-D) over the box's centre**, dark bars of 9 px at the box's two edges | protected: 206/176/130, red minus green 30 |
    | buried contacts under a thin metal, drawn firm: (2563,4677) under the metal x 2565; (2704,4362) under W, three copies | dark 12-25 px at the box's edge | protected: 196-202/151-178/127-133 |
    | contacts of thin metals on poly pads: (2742,4496), (2562,4361); VSS contacts (2628,4610), (2620,4420) | ring, bright centre | 152-164/148-168/96-108, red minus green -4 to +15 |

    So the three `tl1_ub` tie boxes are **not** like the load ties and buried contacts that W
    certainly passes over: the clean shot's colour under W there is that of a contact hole
    (or of ground no metal protected), and the metal is dark for the length of a contact's
    ring. Trap 22's test (bright centre, green hole, widened pad) gives: no bright centre,
    a hole of contact colour, no pad (W widens only from 12 to about 18 px).
  - **Why nothing is drawn.** Reading (c), a contact of W on each box, joins the outputs of
    the three latches (`tl1_w4070`, `tl1_w4678`, `tl1_w6022`) and `sl_l3`. Then the
    extracted equations give a line that can never rise again once it has fallen
    (`tl1_w4703` = NOT(`rst_ck` AND `tl1_w4243` OR W) holds it low, since the two enables
    are never high together): not a circuit. A contact on the plate's tab alone (no tie)
    removes the cross-coupling and makes `tl1_w4678` constant. Reading (b), a cut, needs
    bare ground, and there is none (the 34 px are darker than ground at W's x, and the
    clean shot is protected tan on the node's strip from x 2706 through the whole stretch).
    Reading (a), one metal that is dark over the box, is the only one that gives a circuit
    (`sl_l3`'s strong load driving one 3,400 px wire to the pad (2695,6410)), and the
    clean shot's colour speaks against it. **The photos and the circuit disagree here**, in
    three copies alike; the `?` ties of the cells stand as they were.
  - What would settle it: a third die photographed with the metal on at higher resolution,
    or a method that tells a contact hole from a pit in the oxide beside a poly end (the
    box is where the plate's tab ends on the node's strip, 4 px from W's west edge). Also
    not looked at: the pad (2695,6410) at 5x.
  - **Run 5, one more comparison: `tla`'s tie box (2690-2712, 3056-3080) under W in the top
    unit** (drawn `?` there; W is on that node anyway, by its contact (2738,3027)).
    `tools/px.py col 2694|2698|2702 3040 3096 4 acid1b,metal,metal1`: **bright metal over the
    box's centre in both chips** (y 3064-3072: 145-204/155-180 chip 2, 140-194/148-159 chip 1)
    between dark bars at y 3052-3060 and y 3076, like the standard load ties of the table's
    second row and unlike the three `tl1_ub` boxes (`px.py col 2694|2698|2702 4604 4660 4`: no
    sample above 104 from y 4612 to y 4644 at x 2694 and 2702); the clean shot under it is
    193-202/150-176/115-140 at x 2694-2698 and greyer, 156-166/138-156/116-125, at x 2702. So
    a tie box under W does not by itself make W dark for 34 px: the three `tl1_ub` boxes
    remain different from every other box W passes. Nothing decided, nothing drawn.
- The far ends of the rows `tl3_e3550`, `rcs_x1` (east of x 2817, past x 3400) and of
  `rcs_mn3852`, `rst_ck` (east of x 2817 along y 2857, y 2899).
- `tl4_w4068`'s metal east of (2852,2553); `tl1_w2637`'s east of (2852,2637); `ck_out`'s
  east of (2856,2811); `sl_eq_r5_n` east of x 2817 (pad at about (2867,2595)); the three polys
  north of y 2500 (`rcs_c1` at x 2413, `tl1_w2637` at x 2455, `sl_eq_r5_n` at x 2500);
  where the wide VSS metal x 2733-2785's east arm (y 2905-2955) goes.
- **`tl1_w5936` north of (2380,2498)** (run 5): the fourth poly that leaves north, 33 px west of
  `rcs_c1`'s. All four go into the band y 2180-2500, which no package has drawn.
  **Done since** (coordinator, 2026-11-19): all four end on one NOR drawn by `eof` (piece `r5nor`,
  `notes/blocks/eof.md`): `tl1_w2637` = NOR(`tl1_w5936`, `rcs_c1`, `sl_eq_r5_n`).
- `tl1_w5978`'s metal south of y 6350: **done, runs 6, 7 and 8** (Logic): to `bl0`'s metal at (2700,15972), by
  the detour west at y 13852-14785, and on south of `bl0`'s pad past the tabs of m10-m13 to its end at
  (2699,18731). Nothing of the line is left. Not this package's: the small undrawn units beside it (east of the
  line, x 2664-2760; at y 16545-16595 south of m10's pad, and at y 16881-16931, 17531-17581, 18182-18232 north of
  the pads of m11-m13), which are `larr`'s left-column cells.
- (Done since: the "second vertical poly x 2137-2147" and `tl1_w5936`'s poly north of its corner
  are the wire of run 5; the VCC box under R2 at (2785-2835, 6065-6130) is drawn by `tl2`, as the
  box of its lower inverter's load, contact (2803,6092).)
- **Cell masters, re-read item R35(b): done, run 13** (2027-01-02; Logic, "Run 13", piece C: the stack now x 2573-2644,
  the third gate's west end and arm and `tl1_ub`'s row step corrected). The record before it, beyond the inverter's gate (done, run 5): the stack of
  `tl1_ua` (gates 1 and 2) measures x 2573-2643 between its edge lines against 2578-2650 drawn
  (`tools/tl1_band.py x 2566 2604 4474 4488 2` and `x 2638 2662 4474 4488 2`: edge lines at
  x 2570-2572 and x 2642-2644 in the clean shot): the width is right (70 against 72; `bc2` read
  about 66 on its copy), the place 5-7 px west; not changed. The third gate's west end and the
  width of its arm to the plate below (`tl3`: 9 px further west, 27 px wide) were not re-read:
  neither changes a transistor (the arm lies on field).
- `tl1_w5978`'s driver: **found, run 7**: `rst_ma` = NOT `rst_n` (Logic). (`tl1_w6022` and `tl1_w5936` east of x 2817 are `tl2`'s two inverters.)
- The six pad contacts (2370,4937), (2500,4894), (2521,5459), (2521,5372), (2372,6061), (2458,4635) were
  re-checked in one mosaic at 3x in both shots (`k_metal.png`, `k_acid1b.png`): ring with a bright
  centre, pad with a green centre, in all six. The other pads were read at 2.05-2.5x only.
- The tie of the plate's tab in the two marked loads: the inverter's (2712-2748, 4291-4318) is **done, run 9**; the
  wide NOR's is **done, run 10** (the box is (2720-2758, 4934-4960), the tail east of thin W).

## Review

Round 1 (full review, 2026-11-17 20:06 +0000, a fresh agent on claude-fable-5-2, at commit a3b1701). Told to
suspect the nine parallel tracks west of x 2540 (piece ends, pads, a tap on a piece), the
through-pad (2497,5238), the wide NOR's rail-edge joins, gates and load, the two cell
copies, the rows y 2812 / 2857 / 2899 under R1, and `tl4_w4068`'s corners and long
stretches. It checked all 24 pads (ring and green centre, 2.9x), every piece end with the
follower in both chips, the through-pad at 5x, the NOR's gates and contacts, the L
`tl1_w4678`, both copies by mosaic and a 4x overlay, the three rows in the clean shot, and
`tl4_w4068`'s five corners at 5x with a scan of both long stretches every 4 px.
No finding changes a connection. Findings, each checked by the tracer:
1. The NOR copy's VCC box is a box of its own below tla's (two edges, no tan between):
   redrawn from y 3626; still `vcc` through its own contact.
2. The inverter copy's VCC box is one diffusion about y 4188-4338 with three contact rings
   (confirmed on `review-1/invvcc.png`): the lower part and two contacts added.
3. The wide NOR's gate polys run on east to about x 2680: drawn; W is somewhat above 114.
Also: `tl4_w4068`'s three `?P` stretches were read end to end and are now firm.
The extraction's transistor list is unchanged by these edits.
Could not be checked: the diffusion's continuity across R1's west edge (x 2600) in the
wide NOR (the dark line there could be the etch boundary; if it were a break the output
contact would be cut off from the load; drawn without `?`: see Ambiguities), the load ties
(`?`), the far ends of the port rows.

Round 2 (fix check, 2026-11-17 20:10 +0000, a fresh agent on claude-fable-5-2, against commit a3b1701). The two
VCC boxes and the firmed stretches of `tl4_w4068` are right (each stretch at 4x at both ends
and three places, profiled end to end in two shots); the netlists of the two versions are
identical. One finding: the wide NOR's gate polys run on under thin metal W to about
x 2697, not 2680 (salmon on exactly those rows in the clean shot, edge lines across W in
both metal shots; confirmed by the tracer on `review-2/C1.png`): drawn to x 2697. No ring
on W there and no other diffusion reached: no electrical effect.

Round 3 (fix check, 2026-11-17 20:13 +0000, a fresh agent on claude-fable-5-2, against commit efc2c51). Colour
profiles along both gate rows and four comparison rows in four shots: both polys end at
x 2697-2701, nothing gate-specific continues east of thin W, no pad; thin W has no ring
over either poly; the polys stop short of the load's `?` items; the netlist outputs of the
two versions are byte-identical.

Round 3 of the first round of work: clean (no findings).

### Second round of work (the units at y 3740-4215 and 4345-4800, the thin metals, ports)

Round 1 (full review of what was added since 526f8e1, 2026-11-17 20:43 +0000, a fresh agent on
claude-fable-5-2). Told to suspect the rail-edge joins at x 2590-2600, whether (2570,4634)
is a pull-down to VSS, the buried contact, the thin metal's continuity at y 4687-4711, gate
2's poly east of the rail, thin W on the node, and the copy at -608. Checked: the rail-edge
joins by colour in both chip-2 shots against field rows; the pull-down (tan above and below
the row, the arm to the box, contact (2628,4610) with ring and pits); the buried-contact box
in two stripped shots; both thin metals' pieces and pads; the copy by overlay item by item.
One finding, confirmed by the tracer on `review2-1/06_gap.png`: gate 2's poly was drawn
through the gap between R1 and thin W to x 2715; it ends at x ~2670. Cut at x 2672 in the
cell; the two ports that named the foreign band removed; no extracted connection changed.
Not decided (left undrawn): whether thin W contacts the node near (2693,4688).

Round 2 (fix check, 2026-11-17 20:46 +0000, a fresh agent on claude-fable-5-2, against commit 8fbdd7d). Gate 2's
poly ends between x 2668 and 2673 in the master and in the copy (7x in two shots, profiles
in four; plain ground at x 2673-2679, no poly edge lines down x 2676); the gate still
crosses the whole stack (east edge x 2655-2658; both transistors 81/21 as before);
`tools/sameconn.py 8fbdd7d`: connections identical; the ports file parses.

Round 2 of the second round of work: clean (no findings).

### Third round of work (the loads, cell `tl1_ua`, the two latches)

Round 1 (full review of what was added since 404455d, 2026-11-17 21:28 +0000, a fresh agent on
claude-fable-5-2). Told to suspect the four `?` ties, whether the cross-coupling is real in
both copies or drawn by analogy, the gap joins at x 2656-2684, whether the third
pull-down's far side is VSS, the vertical gate, the buried contact (2704,4362) and each
copy. Checked in master and copy each: the ties (not metal contacts; the same colour
gradient as two known buried contacts of this column; `?` is right), the cross-coupling
(one path each way, seen in both copies: the third gate's poly across the gap and south
into the plate; thin metal x 2742 pad to pad), the polys that must stay separate, the gap
joins by colour in three shots, the inverter's one-piece gate, the buried contact, both
copies by overlay and `cellcheck.py`. No finding changes a connection. Two geometry
findings, applied: the inverter's gate poly is x 2651-2663 (drawn 2653-2668); the two load
plates' east edge on the channel rows is about x 2758 (drawn 2772). `tools/sameconn.py`:
connections identical; the loads are now 26/36 and the inverters 37/12.
Could not be checked: whether poly overlaps diffusion inside the tie boxes (12-15 px
interiors), the third gate's west end under R1's edge line, thin W over the lower tie boxes.

Round 2 (fix check, 2026-11-17 21:34 +0000, a fresh agent on claude-fable-5-2, against commit 89ba1c4). The
inverter gate change is right (bright x 2654-2663 in the clean shot, edge line at x
2662-2664 in the chip-2 shot, master and copy). **The load-plate trim was wrong and is
reverted**: x 2758-2762 is the edge of thin metal x 2742 (its protected margin and ghost
outline), seen identically on the bar rows over field; the plate's outline runs on through
x 2762-2774 in both metal shots, and the sibling plate in the open has its east edge at
x 2773-2776. Checked by the tracer on `review3-2/gapM.png`: round 1's finding is refuted;
the plates are back at x 2772 (loads 26/50). The tracer had applied that finding without
looking at the photo first. Connections identical throughout.

Round 3 (fix check, 2026-11-17 21:35 +0000, a fresh agent on claude-fable-5-2, against commit 7f26d37). Rows on
both plates in master and copy, in the clean and the chip-2 shot: the poly's east edge at
x 2772-2775 on all eight rows; at 4x the drawn edge sits on the outline; 20 px or more of
clearance to the VCC box's contacts; `tools/sameconn.py`: connections identical; all four
loads 26/50.

Round 3 of the third round of work: clean (no findings).

### Fourth round of work (the third latch copy, the north wiring, the fix to tla's ck_out row)

Round 1 (full review of what was added since 43af615, 2026-11-17 22:15 +0000, a fresh agent on
claude-fable-5-2). Told to suspect the third copy's inputs (read from the photo, not the
masters), the `ck_out` row ends and the tla fix, the copy item by item, its rail-edge joins,
the contact (2803,5935), the R1/R2 extensions, `rcs_c1`'s poly under tla's metal, the pads
at the strip edge, and the self-check classes (widths, 50 px beyond each end, undrawn rings
and boxes). Checked: the `ck_out` rows at 6x in four shots (the tla fix is right), the copy
by 4x overlays and rail profiles, its inputs from their own pads, the contacts, the rails,
the four east-edge pads, `rcs_c1`'s loop at 6x in three shots.
One finding, which changes a connection: the wide metal x 2733-2785 (named `tl1_w2930`) is
the same metal as R1: both rise into one plane whose lower edge is at y ~2506, 6 px beyond
the drawn ends. Confirmed by the tracer on `review4-1/k2.png` (both metal shots): the
plane's edge drawn, the metal labelled `vss`, the name, its two ports and its notes
removed. No transistor affected. Minor, not changed: three polys from the north look about
5 px wider or further east than drawn.
Not checked: the `?` load ties, thin W, anything east of x 2850 or north of y 2440.

Round 2 (fix check, 2026-11-17 22:18 +0000, a fresh agent on claude-fable-5-2, against commit ca8efff). The
plane is metal without a break between the legs along y 2490 and 2496 in both chips; the
drawn item covers only metal (lower edge y 2506-2509; ground at y 2515-2528 between it and
the pad metals below); R1 is unbroken to tla's named VSS piece; the east arm has no contact
in the strip; `tools/sameconn.py`: the only difference is that name gone (terminals and
equations unchanged); the ports file parses.

Round 2: no findings.

### Fifth round of work (run 5, Tom Seddon: `tl1_w5936` up the west margin; the inverter's gate length)

Round 1 (full review of what was added since 0490f63, at commit 75d1136, 2026-11-18 12:13 +0000,
a fresh agent on claude-fable-5-2; 21 images in `cache/scratch/tl1/review-5/`). Pieces: W1 (the
wire `tl1_w5936`, x 1960-2400, y 2490-5950) and G1 (the inverter's gate in cell `tl1_ua`).
Told to suspect, W1: the two corners in the open slivers at (2137,3200) and (2137,4198), the
corners (2094,4958) and (2094,5935); at each of the four pads whether the thin metal ends on
it (trap 16), whether the contact is real (trap 22) and whether the poly reaches it; the long
poly stretches (profiled only; dark marks at y 5182-5188, 5240-5290); the two thin metals
between their pads. G1: whether the gate's east edge is at x ~2672-2676 or ~2663.
Checked, W1: the four pads with `tools/textmap.py` and 5x views (`p4957`, `p4200`, `p3200`,
`p2507`): dark ring with a bright centre in both metal shots, green hole in the clean shot,
the poly leaving each; bare ground beyond each metal end, and at y 3226-3244 between the pad
(2068,3200) and `ma3_drv_in`'s (2063,3268) in both chips; `tools/follow.py` from mid-line stops
at each pad; both thin metals at 3.3-3.5x in both chips with field under them end to end
(`m1980a/b`, `m2064a/b`), (1978,4722) is debris on chip 1, no ring where x 1980 crosses the MA4
poly; the corners at 6x (`c3200`, `c4198`) and with `tools/px.py` rows: poly-brown in both metal
shots through each corner, field beyond the bar; the corner (2094,4958): the vertical ends at
y ~4949 with green field at y 4928-4946, so it does not reach the MA4 poly; the corner
(2094,5935) at 4x (`c5935`); the long stretches at 2.5x in three shots (`s1a/b`, `s2a/b`) and by
a column scan of its own: the marks at y 5170-5192 and y 5236-5300 are on chip 1 only, a
small bulge at (2147-2154, 4048-4066) is in the clean shot only, the metals x 2110 and x 2153
are unbroken and ringless at all three places; no ring and no hole at any crossing under the
MA metals; the north-edge poly to its corner and north (`north.png`); a sweep of the margin at
1x with `tl1`, `tla` and `mal` outlined (`sv0`-`sv2`): nothing undrawn; `tools/sameconn.py
0490f63`: one difference, the intended join; `tools/unsure.py`: nothing on this net.
Checked, G1: its own `tools/tl1_band.py` runs at the master and both copies: in the gap
x 2664-2672 the gate rows have poly colour in both metal shots (chip 1 red minus green about
+50, blue 38-49; chip 2 blue 53-65; the diffusion-only row blue 63-72 and 82-88); an edge dip
at x 2674-2678 on the gate rows and on neither reference row; at the cap and the row's end
the edge at about x 2670-2674, so x 2672 is within tolerance; the cap is free (field at
y 4376-4384 between it and the output row, 16 px clear of the buried-contact box); 5.6x views
of the master and the north copy (`g_master`, `g_copyN`).
Findings: none.
Could not be checked: the south copy of the cell (+1345) was profiled, not viewed; the long
poly stretches were viewed at 2.5x, not 4x; the chip-2 stripped shot is unusable in the gaps
between the MA metals, so the corners rest on the two metal shots and the clean shot; the
clean shot alone cannot tell open poly from open narrow diffusion in G1's gap (that reading
rests on the metal shots); where the wire goes north of y 2498; anything west of x 1945.

Round 1: no findings.

### Sixth round of work (run 6, Tom Seddon: piece `frc0`, `tl1_w5978` south to the MA stages' force line)

Round 6 (full review, 2026-11-29 02:22 +0000, a fresh agent on Claude Fable 5.2, at commit fd9e2ab1; images in
`cache/scratch/tl1/review-6/`, 13 used). It covered the piece `frc0` only (x 2300-2760, y 6350-8260). Told to suspect:
the junction of the thin metal with the pad's metal of `rst_ma` (read from profiles, dim in this copy); whether
pad 2's metal is apart from `ur`'s metal north of it on the same track and whether anything else leaves the pad; the
`?M` stretch y 7889-7945, the stretch over the poly column y 8040-8116 and the green spot (2697,8172); a contact or a
break along the 1,400 px of thin metal x 2327, above all over `ur`'s cell (the follower's candidates), and its end on
pad 1; the row (a branch, a contact under the three metals that cross it, the gap x 2662-2676, poly all the way);
anything left out along the path.

What it checked: the metal x 2327 with the two-chip test (no gap over 12 px) and strips at x 2309 and x 2345 (no
branch), and over `ur`'s cell at 4x in three shots (one width, no ring, no pad; the green at y 7150 and y 7434 is edge
lines; the candidates y 7081, 7292, 7371 plain metal over tan); pad 1 at 5x (ring, centre, hole; metal from the north
only); the row (poly all the way, salmon without a hole under both thin metals and the rail, field above and below,
12 px of field from `tla`'s pad (2455,7815), the gap orange in both metal shots and red over green by 26-35 in chip 2's
stripped shot); pad 2 at 5x (`ur`'s metal ends rounded at y 7724, 25 px of bare ground in both chips before the ring;
metal leaves south only); the `?M` stretch at 5x (straight edges, no widening, no ring, no bright centre in chip 1, the
clean shot's centre dark grey and not a hole: uncertain is right); y 8040-8116 (yellow metal on the west half in one
chip or the other at every height, protected colours under the full width, no hole); (2697,8172) by a mosaic of the
copies (width and brightness as in m1 and m2, the bars are the band's edges, no pits in chip 2's stripped shot: not a
contact); the tab (the bar x 2700-2704 nearly vanishes in chip 2 in m2 and m3, 132-140 against about 100 for a real
edge; the master has the same sequence; nothing else leaves the pad; the tab is metal-coloured in chip 1,
188-202/156-175 at y 8230-8233: joined); the full extraction (0 errors, 0 warnings, both equations) and
`tools/unsure.py` (the join is listed through the `?M`).

No finding. Could not check, by its own account: the tab in m0 from m0's own pixels (it rests on the other copies);
the `?M` stretch (not provable from these photos); south of y 8255, outside the piece (neither chip passes the metal
test at y 8258-8279, beside a poly row's end; the edges and the clean shot's protected strip run through: looks like
one metal, not proven); y 6350-6900 and y 7520-7740 by text tools only.

Round 6: no findings.

### Seventh round of work (run 7, Tom Seddon: piece `frc1`, the MA force line to its driver)

Round 7 (full review, 2026-11-29 03:05 +0000, a fresh agent on Claude Fable 5.2, at commit f2c8112c; images in
`cache/scratch/tl1/review-7/`, 28 used). It covered the piece `frc1` only (x 2260-2760, y 8250-15990). Told to
suspect: the tabs of m1-m9 (read from row profiles; the bar between the line's core and each tab; m8 in chip 1);
whether the thin metal is one metal at every dark stretch (the 23 of the whole-width test, sorted into three kinds
from one or two text maps of each: a break, a box under the metal, a contact), with places the tracer had not
mapped and the stretch y 8255-8280; the green patches of the clean shot at y 12549-12600 and 13154-13211 and chip
1's damage at y 11540-11690; the gaps between copies where the pitch is larger; the north metal's end on the pad
(2697,13852) and the south metal's start at (2697,14785), with the bare track between and all round both pads; both
poly rows (poly all the way through each gap, a contact under any crossing metal, a branch, the ends on the pads);
the corner pad (2326,14785) and the 900 px of the metal x 2285; the join to `bl0`'s metal at y 15972-15980;
anything left out that touches the net.

What it checked: all four pads of the detour at 4x and by text maps (ring and bright centre in both metal shots, a
hole in the clean shot, bare ground on every other side); the north metal's end (bare ground y 13914-13932 across
x 2669-2747) and the track north of (2697,14785) (bare y 14733-14760); both rows (orange in both open gaps of the
upper row and in x 2660-2676 of the lower, no ring or hole under any crossing metal, pink field beside the rows
under each metal: no branch); the metal x 2285 by the two-chip test end to end, and its corner (not a T); the whole
thin metal at 2x in `metal`, `metal1` and `acid1b` (no pad, no second metal); the green patches (no ring); the join
to `bl0` (metal on both sides of the ring, y 15973-15979 and from y 16021); the tabs in all ten copies by the
metal's east edge (37 px north of each pad's row the edge line is at x 2708 and x 2702 is bright; on the pad's row
x 2708 is bright and the dark sits at x 2702, inside the line; m8 in chip 2 only); the polys at three pads at 6x in
both stripped shots; the full extraction and `tools/unsure.py` (as claimed).

Findings, both about the notes (no geometry is wrong):

1. **The notes' explanation of the bar at each tab was wrong.** They said "a field gap of about 7 px between two
   polys" (from chip 2's stripped shot). The photos show a dark line x 2700-2708 that runs north-south well beyond
   the pad's row (22 px north to 28 px south of it), with diffusion west of it: the east edge of the force
   pull-down's diffusion, the pad's field-island edge of `ral_cell`; the poly is one piece, as the cell draws it
   (trap 34). Taken literally the notes' reading would cut every pad off from its gate. **Confirmed** (`tools/px.py
   col 2703 9410 9482 4`: dark in both metal shots from y 9418 to y 9482 and on; `row 9408` and `row 9440 2686 2716
   2`: the metal's east edge moves from x 2706 to beyond x 2712 on the pad's row; the trace has the cell's poly as
   one piece, and the extraction its transistor at x 2655). Geometry only: a comment. The notes' Logic and
   Ambiguities are reworded; the reviewer's edge argument is the better evidence for the tabs and is now there.
2. **A fourth kind of stretch was missing from the notes**: 267 to 317 px south of each pad's row (ten places) the
   line's west two thirds are dark in both chips for 45-50 px and only x 2699-2705 stays bright (chip 1 dark at
   y 15860); the line lies on the west diffusion edge of a unit that no package has drawn (x 2664-2760). No ring,
   pad or widening; the clean shot is protected at x 2684-2711. **Confirmed** (`tools/px.py row 9130 2676 2718 3`,
   `row 11000 2676 2718 3`; the reviewer's `u3.png` at 6x). Geometry only: nothing drawn changes. Added to the
   Logic (kind (d)), to the Ambiguities and to the trace file's comment; the undrawn units go to the coordinator
   in the handoff (they are in `larr`'s region).

Could not check, by its own account: the tab junctions themselves (too blurred at any zoom: profiles only); the
metal's continuity over the poly-column stretches (e.g. y 12620-12665: chip 1's green channel and the clean shot's
protection); y 11540-11690 (chip 2 only); what the undrawn units are.

The fixes changed only comments and notes (commit before them f2c8112c):

    tools/t.sh tl1 sameconn.py f2c8112c              ->  connections identical
    .venv/bin/python tools/sameconn.py f2c8112c      ->  connections identical

Round 7: no findings that change a connection.

### Eighth round of work (run 8, Tom Seddon: piece `frc2`, the MA force line past m10-m13 to its south end)

Round 8 (full review, 2026-11-29 03:50 +0000, a fresh agent on Claude Fable 5.2, at commit c0952266; images in
`cache/scratch/tl1/review-8/`). It covered the piece `frc2` only (x 2640-2780, y 16000-18800). Told to suspect: the
end at (2699,18722) (a contact onto the poly row or not, against the crossings of the same row in m12 and m11 in
all five shots; whether the metal really stops; whether its last 30 px are one metal with the rest); the four tabs
(m12's in particular); the fourteen stretches where the line is dark or dim, and whether any should be `?M`; the
join to `bl0`'s metal at y 16018-16030 and the three bars south of it; anything attached to the line that the
trace leaves out (a branch, a second pad, a contact onto one of the four undrawn units east of it).

What it checked: the line unbroken in five 2.3x strips of four shots, every whole-width dark stretch repeating
with the copies and the clean shot protected under the dark ones (text maps); the join to `bl0` at 4.3x (metal on
both sides of the ring, the three bars across the whole map, the protected strip continuous y 16014-16090); the
four tabs by the metal's east edge (off the pad's row the edge line 67-71, on it metal at x 2706-2714: m11
206/171/97, m13 201/172/80, m10 193/154/85; the dip at x 2703 inside the line's own width; m12 in chip 1 only,
195/170/106); a flank scan of both chips (metal beside the line only at the tabs and the wide metal south); the
four other poly-row crossings (no ring, hole or widening); the undrawn units' diffusion under the line (no
contact); the end (metal bright to y 18729, open ground unbroken across x 2672-2800 south of it in both chips, the
row open poly on either side, its height unchanged); the full extraction (0 errors, 0 warnings; the net carries
the fifteen gates and `bl0`'s driver; `ral_n1_m10`..`m13` firm).

Findings, both about comments and notes (no geometry is wrong):

1. **The poly that lies lengthwise under the line in every copy was misnamed.** The trace comments and the notes
   (runs 6, 7 and 8, kind (c)) called it "node a's poly column"; by `mal`'s placement of `ral_cell` it is the middle
   leg of inverter 2's Z-shaped gate (`P 14247,4353:14344,4374`, net `ral_n1_m#`), and node a's bar lies east of the
   line. **Confirmed** by the placement (m13: the leg at x 2682-2703, y 18588-18685, where kind (c) was measured at
   y 18617-18637; m10, mirrored: y 16092-16189 against 16086-16166; node a's bar `P 13984,4322:14128,4344` at
   x 2711-2733). Geometry only: a comment. The three comments in `trace/tl1.txt` and the notes' Logic are
   corrected.
2. **One argument about the end was weaker than written, and three controls support the reading.** The notes said
   chip 2's oval is unlike that shot's known contacts; its west third (x 2694-2697) is as pale and bright as a pad's
   centre. **Confirmed** (`tools/px.py row 18724 2686 2712 2 acid`: 198/191/111 and 192/201/107 at x 2694-2696). The
   controls: `ral`'s own line `rst_cnt` ends the same way over the last RA copy's output poly, with no pad and no
   oval (re-read: `tools/textmap.py 16200 4326 16296 4380 3 --acid`, metal C-D to x 16245, bare ground beyond;
   `ral` draws no contact there); the line's ghost in chip 2's stripped shot is green over red for 45 px north of
   the row, where nothing is contacted; chip 1's second stripped shot reads the end like the crossings (211/151/98
   against 166/161/93 in a pad's hole). Geometry only: nothing drawn changes (the end stays without a contact). The
   notes' Logic and Ambiguities now say both.

Could not check, by its own account: m12's tab in chip 2 (the blot); the metal directly through band (e) at
y 18700-18717 (dark in both chips; inferred from m11 and m12 and the protected row beyond); what chip 2's oval is.

The fixes changed only comments and notes (commit before them c0952266):

    tools/t.sh tl1 sameconn.py c0952266              ->  connections identical
    .venv/bin/python tools/sameconn.py c0952266      ->  connections identical

Round 8: no findings that change a connection.

### Ninth round of work (run 9, Tom Seddon: pieces `tua`, `tub`, `tinv`, the load ties read at their own places)

Round 9 (full review, 2026-11-29 04:38 +0000, a fresh agent on Claude Fable 5.2, at commit ab5e8bad; images in
`cache/scratch/tl1/review-9/`). It covered the three pieces of run 9 only (seven spots, x 2655-2780, y 3860-6010).
Told to suspect, at `tub`: the three saddles as real edges that cut the box from the node; the tab's poly through
the dark band, and whether the patch called poly on bare silicon is poly; a poly leaving the box south or west;
the line at x 2685 as a gap between two polys and not thin W's edge line; a contact of W on the box; the master's
dark chip-2 stripped shot. At `tua`: the box closed by the strip's top line; the bar's poly not reaching the box; a
contact of W (half-bright centre, trap 26); anything leaving west or east. At `tinv`: the tongue, the tail's width
and end, the box's poly against the plate's band, anything leaving the box. For all: that a reading by numbers had
mistaken a feature, and that a firm item on the cells' uncertain ones made a channel or a join.

What it checked: the extraction (both `tools/sameconn.py a60318b6` runs identical; `tools/unsure.py --equations`
FIRM for `tl1_w4287`, `tl1_w4070`, `tl1_w4243`, `tl1_w5841`; none of the tie nets nor `tl1_w4287` among the nets
joined only through uncertain items; no transistor at any of the seven spots, every overlap of firm with uncertain
poly and diffusion inside a `B`). `tua` at its three places and `tla`'s control (4x mosaics in the two stripped and
the two metal shots, a median, `mat.py`, `tools/px.py col 2692`): the bar one salmon band from x 2685 to the plate,
field west and east, the south line under the box shallow (clean shot 141-154 against 25-73 beside it, chip-2
stripped 70-103 against 21-46), no contact of W (centres 199-206/154-165/128-132 against 132/153/76 at W's real
contact (2697,6413); W does not widen); and a control of its own, the pilot's tie (14520,14941), whose certain
diffusion entry shows the same dip. `tub` at its three places (5x mosaics, a median, maps): no line crosses x 2664
between y 4595 and y 4664 in either metal shot and the ground south of y 4649 is plain (nothing leaves west or
south); the line at x 2685 is W's edge (the clean shot's bar is unbroken from x 2678 to x 2712); the saddles are
shallow (clean 114-151, chip-2 stripped 117-135 at the copies); the master's dark box in chip 2's stripped shot is
not there at the copies (165-181); no pad or hole of W. `tinv` (mosaics, an overlay, `tools/px.py col 2715`): the
tail x 2696-2711 ending at y 4312-4314 with pink field below, field east and south of the box, the tongue tan in
the clean shot (164-192 at x 2712-2718, y 4300-4306, against 50-64 on the rows above). Overlays of all seven spots
in the clean shot and chip 2's metal shot. Left out of the trace and looked at: two "rings" of the clean shot at
(2722,4576) and (2723,4600), plain ground in chip 2's metal shot (artefacts, trap 2).

**No findings.** One remark, about the notes' wording, confirmed and taken up:

1. For `tub` the notes and a trace comment gave "no dip at y 4632-4636" as evidence that the box opens onto the
   strip. On those rows the box's interior has already faded (125-133), so they show nothing; the join rests on the
   saddle's shallowness at y 4622-4630. **Confirmed** (`mat.py acid1b r 2674 2712 2 4614 4652 2`: x 2684-2692 reads
   126-133 at y 4634, 80-125 at y 4636). Geometry only: a comment and the notes (Logic and Ambiguities, run 9).

Could not check, by its own account: poly through any box's top band (not visible in any shot); `tub`'s internal
build (whether the poly is the west tab or reaches under W, and what the three saddles are: colour fringes of about
3 px make point colours unreliable; either reading joins the same poly to the same node); `tinv`'s tongue in chip 2
(plain only in chip 1: Ambiguities, run 9); W's continuity over the boxes (`tla`'s uncertain metal). Views at 6x
and above were too blurred to use.

The fix changed only a comment and the notes (commit before it ab5e8bad):

    tools/t.sh tl1 sameconn.py ab5e8bad              ->  connections identical
    .venv/bin/python tools/sameconn.py ab5e8bad      ->  connections identical

Round 9: no findings that change a connection.

### Tenth round of work (run 10, Tom Seddon: piece `tnor`, the wide NOR's load and its tie)

Round 10 (full review, 2026-11-29 05:20 +0000, a fresh agent on Claude Fable 5.2, at commit 78feb7ed; images in
`cache/scratch/tl1/review-10/`). It covered the one piece of run 10 (x 2680-2800, y 4815-4975). Told to suspect: the
box as two things separated by the bar x 2730-2735, the tail's opening into it at (2722,4946) and the poly through
its dark top band; the tail as poly or field, and the lower band lying on it; the join at W's east edge (seen in
the clean shot only); the diffusion's height under the plate (66 or a strip of 28) and the cap as a separate
poly; the NOR's gate rows reaching the diffusion at x 2706; a pad or contact of thin W on the node; anything left
out in x 2700-2780, y 4815-4975.

What it checked (seven images: a 4x view in four shots, 7x and 6x views, mosaics of the three ties in chip 2's
metal and stripped shots, chip 1's patch, an overlay; the rest by `tools/px.py`, the extraction, `tools/unsure.py`,
`tools/sameconn.py f304e0e0`: identical): the plate one poly with single lines at y 4845 and y 4914 (35-38 at
x 2750), orange cap and band, field north and west of the cap, pink under R2 beside cap and band; the diffusion's
height (no line along x 2716 from y 4854 to y 4950 in three shots; tan under R2's margin on the rows y 4852-4908
only); the tail into the box (no dip in chip 2's stripped shot on the row y 4948, a saddle of about 108 in its
metal shot; the bar a real line, 81 / 64 / 78); the box against the two firm inverter ties side by side, field
east and south of it; the gate rows' rounded ends at x 2697 in the clean shot and no poly on the tail; thin W
without pad, ring or green hole, flat tan over the strip; nothing undrawn in x 2700-2780.

Two findings, both geometry only, both confirmed and fixed:

1. **The lower band's west end**: drawn at the plate's edge, x 2732; the outline's minimum is at x 2726 on the rows
   y 4922-4925 (49-53), so the poly begins at about x 2728. The tail stays clear of it across the dark zone.
   **Confirmed** (`tools/px.py row 4921|4925|4929 2716 2742 2 metal,metal1`: minimum 47-53 at x 2726). Fixed: `P
   2728,4917:2736,4932`. Geometry only: an edge.
2. **The gap between R1 and thin W, x 2664-2682** (outside the piece, the same net): neither metal shot has an
   edge line at y 4880 or y 4908 there; the node is full height between the gate rows and the 28 px strip begins
   under W. **Confirmed** (`tools/px.py col 2673 4836 4954 3`: plain y 4875-4914 between the rows' edge lines; at
   x 2680 plain y 4881-4908 only). Fixed: `D 2660,4866:2678,4922`. Geometry only: a width of the node's diffusion;
   the pull-downs' sizes do not change (114/19, 114/20).

Three remarks about the evidence, taken into the notes (Logic and Ambiguities, run 10): the join at W's east edge
shows in all four shots, not in the clean shot only; chip 2's stripped shot does not separate the tail from field
by red minus green (field north of the diffusion reads 23), so the tail's outlines and the clean shot carry that
point; chip 1's black patch is also dark in that die's first stripped shot.

Could not check, by its own account: poly through the box's top band y 4932-4942; the west cell's class by colour
(8 px wide); field between the gate rows' ends and the diffusion's west edge (the outlines merge at x 2698-2706;
clean shot only); the diffusion under R1's own edge line (x 2656-2664).

The fixes changed two items' extent and the notes (commit before them 78feb7ed):

    tools/t.sh tl1 sameconn.py 78feb7ed              ->  connections identical
    .venv/bin/python tools/sameconn.py 78feb7ed      ->  connections identical

Round 10: no findings that change a connection.

### Eleventh round of work (run 11, Tom Seddon: re-read items R19, two rectangles, and R87)

Round 11 (full review of a batch of three re-read pieces, 2026-12-27 11:46 +0000, a fresh agent on Claude Fable 5.2, at
commit 392df7ab; images and its two scan scripts in `cache/scratch/tl1/review-11/`). Pieces: A, R19 over x 2100-4100,
y 2500-6350; B, R19 over x 4100-6400, y 4540-6350 and the band y 2490-2560; C, R87 (AMB-024), the wide NOR at R1's west
edge. Told to suspect: pockets whose colours lie between the classes (A7, A22, A30, the ground inside `tl2`'s poly loop,
B6, B16); a rim that passes under a poly or has a contact; the scan's blind spots (under metal and within 9 px of it,
strips under 13 px, the 202 narrow groups beside a metal, places where both tools list nothing, B's south-east without a
local control); whether the control supports what is concluded; in C the band on the node's rows read only from 1 px
profiles, the clean shot's thin line at x 2594-2597, chip 1's metal shot on y 4893-4910, the source rows, and the
controls themselves.

What it checked. C: the band x 2596-2610 in chip 2's metal shot on the node's rows (darkest median 94, 1 px under 96)
against the rail boxes with field west of them (y 4796-4812 and y 4978-4994: median 35 and 42, 12 and 8 px) and against
three places where a diffusion crosses the same edge (y 4252-4264, 5032-5044, 3211-3223: median 82-95, 1-3 px); chip 2's
stripped shot by colour across the edge; the control at y 4794-4812 on views at 3x and 6x. A and B: a scan of its own for
dark lines in both metal shots further than 13 px from any drawn edge (3 in A, 2 in B, 0 in the north band, each
accounted for; 221 in A when the drawn diffusion is ignored, so the scan sees outlines), a colour scan of the undrawn
open ground (284 components in A, 185 in B, none like diffusion in two measures), the suspects A1, A7, A22, A30, the
loop's interior, B6 and B16 at 2.5-3.8x in three shots, all 21 rim clusters (none under a poly, none with a contact),
and `tools/r9m_sens.py` on three tiles (as the notes have it).

Findings: **none that changes a connection; nothing undrawn; one diffusion at R1's edge, as drawn.** Checked here, each
confirmed:

1. The clean shot's line at x 2594-2597 on the node's rows is not the box's rendering: it lies at all three crossings
   too, and is as deep as an outline; only its width separates them. The notes' argument is corrected where it stands
   (Logic, "Run 11"; `tools/tl1_r87.py 4258 5038 3217`). A comment on the reasoning; no geometry.
2. Chip 1's metal shot does not discriminate (up to 15 px under 96 at the crossing y 4252-4264; the dark on
   y 4893-4910 is a round spot at (2603,4898)). Notes corrected.
3. The south source rows, which the tracer had not judged, have diffusion's colour across the edge in chip 2's stripped
   shot (y 4960-4964). Added to the notes.
4. Geometry only: two VCC contact rings on R2 reach about 40 px north of their drawn squares. The one of this file,
   (2790-2822, 3932-4022), was drawn `C 2805,3997 s=24x44` over its south half and is now `C 2805,3978 s=24x80`
   (`cache/scratch/tl1/r87/vcc1.png`, 4x, both metal shots and the clean shot: an elongated ring, specks from y 3940
   to y 4015; the same VCC diffusion under all of it). The other, (2790-2822, 4540-4630), is `tla`'s
   (`trace/tla.txt`, `C 2812,4615`: the ring's south third; `vcc2.png`): in the handoff, not changed here.

Not checked by the reviewer: the narrow groups beside metals one by one; anything under metal; piece A east of x 2830 by
close views (scans, one 0.54x tile and the suspects only); B's south-east beyond a 0.6x view and the scans.

The fix changed one contact's extent and the notes (commit before it 392df7ab):

    tools/t.sh tl1 sameconn.py 392df7ab              ->  connections identical
    .venv/bin/python tools/sameconn.py 392df7ab      ->  connections identical

Round 11 (at 392df7ab): no findings that change a connection.

### Twelfth round of work (run 12, Tom Seddon: re-read items R20 kind (2), R11, R94, R33 for this file)

Round 12 (full review of a batch of five re-read pieces, started 2027-01-02 07:08 +0000, a fresh agent on Claude Fable 5.2, at
commit 1c6b1211; 29 images in `cache/scratch/tl1/review-12/`). Pieces: A, every contact of the file (R20, kind 2); B,
the thin metals' free end and dark stretches (R20 the other way round); C, the two contacts of `tools/padjoin.py` (R11);
D, the two free poly ends (R94); E, the stack under R1 at the master and two copies (R33). Told to suspect: in A the
three pads on the thin metal x 2742 beside `?B` boxes, the pads where one chip's metal shot is blotchy or the tool's ring
measure says "none", the contact under chip 1's blot, the three long contacts on R2, and a contact in the photos that the
file does not draw; in B the bright oval in chip 2's stripped shot under the force line's end, and whether the control
box (2563,4677) is a pass-over; in C whether each rail is one metal across the joint; in D whether the poly at
(2179,3290) runs on north and whether anything leaves the corner (2380,2506) southwards; in E the field gap under the
rail's middle and its copies, the stack's east edge, and the gate rows' ends.

What it checked. A: all 75 contacts as tiles in four shots, 17 at 4x (the eight beside boxes and the flagged ones), the
rest at 2.4-2.6x: each of the 54 on poly a widened pad with a square ring, a green hole and pits, the three on x 2742
on their own pad 27 px clear of the `?B` boxes; all 21 on diffusion with ring and pits, the three long ones contact along
the whole drawn length. The converse: `tools/bd1_audit.py --only tl1` gives no undrawn metal, and its "no contact drawn"
holes on x 2565 and x 2742 are diffusion or boxes under the metal. B: the box (2563,4677) is a pass-over (clean shot
202-207/174-180 at its centre against 152-161/165-169 at the contact (2562,4361); the metal 10-12 px wide); at the end
(2699,18731) no pad or ring in either metal shot and solid poly in both chip-1 stripped shots; chip 2's greenish patch
is a stripe x 2696-2706 from y 18702 to y 18732 that starts north of the row, so not hole-shaped (`tools/textmap.py
--acid`), and the master's end (16250,4353) has none; the eleven stretches in the strip and the three with nothing
beneath show no pad or hole. C: R1 and RB are each one metal across the joint (`tools/textmap.py`, both chips). D: the
poly at (2179,3290) ends at y 3276-3280 (ground north of it in both metal shots, blue 75-82 against 43-53 on the poly;
pink under both neighbouring metals from y 3150 to y 3311); (2380,2506) is a corner with nothing leaving south. E: the
field gap at y 4649-4664 between edge lines at y 4640-4648 and y 4667-4671 (grey-khaki centre, pink flanks), the same at
both copies; the stack's east edge within 6 px of the drawing. Four survey views at 1.4x with every trace outlined:
nothing undrawn in the strip.

Findings: **none that changes a connection.** Two, geometry only, each checked here and confirmed:

1. `P 2582,4702:2680,4722` (the lower unit's first gate row, in the cell `tl1_ub`) ends at about x 2666-2670, not
   x 2680: bare ground at x 2674-2682 in both metal shots at the master and at the copies y 4104 and y 6057. Confirmed
   (Logic, "Run 12", last part: the same at all 18 rows the line makes in eight files, `tools/tl1_rowend.py`). **Fixed**:
   `P 2582,4702:2670,4722`.
2. The copy's contact (2803,3839) is the north part of one long ring whose south part is `tla`'s `C 2805,3887`; both
   VCC. Confirmed; nothing to change (Logic, "Run 12").

Not checked by the reviewer: the force line's 75 stretches of run 7's kinds (a)-(d) beyond five samples; the copies of
`tl1_ua` and `tl1_ub` that other files place, apart from `tl5`'s contact in piece C; what makes chip 2's green stripe at
the force line's end.

The fix changed one row's length, a comment and the notes (commit before it 1c6b1211):

    tools/t.sh tl1 sameconn.py 1c6b1211              ->  connections identical
    .venv/bin/python tools/sameconn.py 1c6b1211      ->  connections identical

Round 12 (at 1c6b1211): no findings that change a connection.

Round 13 (full review of run 12's second batch, one re-read piece, started 2027-01-02 07:37 +0000, a fresh agent on
Claude Fable 5.2, at commit ed4f2540; 15 images in `cache/scratch/tl1/review-13/`). Piece F: R28, the eleven places where
a wire of this file crosses into `tl2` or `tla`. Told to suspect: at places 1-3 the stretch between each pad's centre and
the metal going east, read from one row profile each (traps 16, 30), and whether that metal ends or turns within 110 px;
at place 4 chip 2's 30 px without bright metal north of `tla`'s pad, and which sides the pad's metal leaves by; at places
6-11 a break of about 12 px under a metal's margin or in a knot, a row stepping one track under R2, a row that is
diffusion under the rail, and place 7 under the wide metal's edge; at place 5 the open stretch x 2790-2850.

What it checked. Places 1-3 at 6x in four shots with `tools/textmap.py` and `tools/px.py row`: the same pattern across
the whole metal width in both chips (ring x 2834-2838, a bright crescent x 2840-2844, one 6 px line x 2846-2850, metal
from x 2852); the line lies on the poly box's east outline in the clean shot (x 2844-2848) with protected pink from
x 2850, and two metal edges with a gap do not fit in 6 px; the crescent is dim and orange-ish in chip 2 at place 2
(122-131/97-106) and yellow in chip 1 (151-173/129-146); nothing else leaves the pads; `tools/follow.py --gap 12` runs
160 px east from each pad, and `tools/tl5_tracks.py h` shows no break to x 2980. Place 4 at 4x: both chips bright to
y 5218 (chip 2 on its west 6 px), both dark on y 5220-5234 like the south side where `tla`'s metal leaves; the clean shot
has the box's outline at y 5224-5226 and an unbroken protected strip x 2492-2512 into the box; the metal runs through
north to south and the poly leaves east. Place 5 at 5x: poly's hue in both metal shots from x 2794 to the pad's ring,
against ground on three columns; the clean shot's bar at x 2794-2798 lies only on the row's own rows. Places 6-11 at 4x
in four shots with overlays: every open stretch from x 2706 to x 2936 has poly's hue in both chips (chip 1 green over
red 0.4-0.65 against 0.78-0.93 on field); under R2, the thin metals and the wide metals the clean shot is uniform salmon
(red minus green 45-60, blue 105-127) with no break and no channel brightening, field beside the rows pink and grey; the
rows' edge lines cross R2 at the same y as outside it (no track step); the margin bars at the metals' edges and the rings
in the gaps on rows 10 and 11 are absent from both chip-2 shots; row 7 under the VSS metal's edge is salmon without a
hole from x 2772 to x 2928, and orange in chip 2's stripped shot on y 2902-2905.

Findings: **none**, neither one that changes a connection nor a geometry error. One remark on the notes, taken in where
it stands (piece F, place 4): chip 2's stretch without metal north of the pad is shorter than the centre-line test says.

Not checked by the reviewer: a break inside a 6 px edge line (excluded by width only); the rows' bodies under R2 in any
shot but the clean one; the region away from the eleven ports; the wires more than about 120 px beyond each port.

Round 13 (at ed4f2540): no findings.

### Thirteenth round of work (run 13, Tom Seddon: re-read items R46, R42, R35(b), R32(b) for this file)

Round 14 (full review of a batch of four re-read pieces, started 2027-01-02 08:29 +0000, a fresh agent on Claude Fable 5.2, at
commit ecad9bf9; 18 images in `cache/scratch/tl1/review-14/`). Pieces: A, the stacks' bands in the gap between R1 and thin W
(R46); B, the rail-edge gates (R42); C, the cell masters' sizes (R35(b)); D, the gate bands drawn as one poly across the
gap (R32(b)). Told to suspect: the wide NOR's gap piece (whether the two gate rows in the gap lie over diffusion and the
strips north and south of them are diffusion, and whether the piece touches the load's tail, `tl1_ub`'s VSS strip or the
rows' ends under W); whether `tl1_ua`'s stack ends at x 2644 at all three copies and `tl1_ub`'s near x 2657; gate 3 of
`tl1_ua` (its diffusion's east edge, a channel hidden in the gap); the step of `tl1_ub`'s first gate row; the corrected
cells at dy -608 and +1345.

It checked, with `tools/tl1_r46.py` at 1-2 px, `tools/textmap.py --acid` and views at 4-6x in the two metal shots, the
clean shot and chip 2's stripped shot: **the wide NOR's gap piece** (`nor_m.png`, `nor_ov.png`, `nstrip.png`,
`sstrip.png`): the strips y 4826-4835 and y 4952-4961 have the node's colour and not the field's in three shots (chip 2's
stripped shot: red minus green 23-32 on the strips, 20-32 on the node, 0-14 on field); the clean shot under the rail's
margin is tan to x 2662 on the strip rows with no line at x 2648, where the field rows have that line and pink beyond; the
east line starts at x 2678 on strip and gate rows against x 2684 on field rows and on `tl1_ua`'s gate 3, in both metal
shots; the lines between the gate rows and the strips or the node are single (6-8 px) against 12 px where `tl1_ua`'s node
meets gate 3 over field: channels in the gap, 129 wide stands; the piece touches nothing else (field under W on the strip
rows). `tl1_ua`'s stack: east line x 2640-2646 with pink beyond, west line x 2568-2574, three copies. `tl1_ub`'s stack ends
at x 2654-2660, its rows at x 2666-2672 with field beyond; no line across the node and VSS crossings. Gate 3 of `tl1_ua`:
diffusion edge x 2653-2657, poly end line x 2592-2596, one poly through the gap, no strip or edge under W on y 4560-4590,
the arm's west edge x 2674-2676. The inverter's vertical gate: lines at x 2648-2650 and x 2674-2678, both chips, three
copies. The inverter y 4215-4345 and the boxes as claimed. Overlays at -608 and +1345 (`copy_n608.png`,
`copy_p1345.png`): the corrected cells fit. `tools/opendiff.py` and a scan down the gap y 4160-4800: nothing undrawn.

Findings, none of which changes a connection:

1. **The step of `tl1_ub`'s first gate row is a diagonal** (`step_acid1b.png`, `step_metal.png`, 5.5x): the north edge
   steps at x 2593-2602 as drawn, the south edge later, at x 2604-2614 (chip 2: the south line at y 4734 on x 2594-2600,
   y 4730 on x 2603-2609, y 4726 on x 2614-2622), at all three copies; the lower piece's south edge was about 8 px short.
   **Confirmed** from the tracer's own profiles (`tl1_r46.py y 4692 4736 2608 2614 --dy 0`: the south line y 4724-4728
   there, y 4730-4734 at x 2594-2600). Fixed: `P 2540,4708:2608,4728`. Geometry only: the two pieces overlap and cross
   the whole stack before and after.
2. `D 2600,6123:2652,6168` (the +1345 copy's VSS box) and `D 2600,4950:2652,5000` have the same east line x 2646-2651 as
   the boxes moved to x 2648 and x 2650: 2-4 px off. **Confirmed and not changed** (under the 5 px this run corrects;
   Logic, "Run 13", piece A).
3. Wording: at +1345 chip 1's metal shot has a blot over gate 3 (x 2586-2670, y 5913-5927; `g3_metal1.png`), so "both
   metal shots at all three copies" does not hold there; chip 2 and the clean shot carry it. Corrected in "Run 13",
   pieces B and D.

The connections are the same before and after the fix: `tools/t.sh tl1 sameconn.py ecad9bf9` ends `connections identical`
(842 nets, 1589 transistors), and `.venv/bin/python tools/sameconn.py ecad9bf9` ends `connections identical` (2580 nets,
5421 transistors, 0 errors, 0 warnings).

Not checked by the reviewer: the cells' copies in other packages; `tools/unsure.py`; the poly's continuity inside the
10 px dark band x 2677-2687 on the NOR's gate rows (inferred from the salmon poly under W, round 2 of the first round of
work, not seen).

Round 14 (at ecad9bf9): no findings that change a connection.

### Fourteenth round of work (run 14, Tom Seddon: re-read items R39, R32 (a), (d), (e) and R61 for this file)

Round 15 (full review of a batch of five re-read pieces, started 2027-01-02 09:12 +0000, a fresh agent on Claude Fable 5.2, at
commit f6816033; 19 images and `rows.txt` in `cache/scratch/tl1/review-15/`). Pieces: A, the rows onto the pads and the
three moved pieces of `tl4_w4068` (R32(a)); B, stubs, pass transistors, boxes with a tab, undrawn units along the rails
(R39); C, each load's gate poly beyond its tie box (R32(d)); D, the node boxes' edges (R32(e)); E, the seven ties that
stood on a saddle (R61). Told to suspect: the column of `tl4_w4068` under the metal x 2322-2332, placed from the clean
shot alone; its column x 2127-2143 in a gap between metals (a branch, a join to `tl1_w5936`); the row tool's letters
(`tools/tl1_r32.py rows`: a break it cannot see under a metal); the 13 px of ground between the inverter's gate row and
its cap; the 10 px between the two in-line polys of `tl1_ub` (gate 2 and the third pull-down's gate); the sweeps along
the rails, made at 2x; ground under W read from the clean shot only; the ties that pass on one flank only; chip 1 at the
wide NOR's tie.

It checked, with `tools/tl1_r32.py`, `tools/px.py`, `tools/textmap.py`, `tools/bc4_flank.py` and views at 4x or more in
the two metal shots, the clean shot and chip 2's stripped shot: **piece A**: the column under the metal is one poly from
y 4540 to y 4986 with no hole, ring or widening, its corners as drawn (`a_cn.png`, `a_cs.png`); the column x 2127-2143
has no branch and no join to `tl1_w5936` (`a_col.png`); all 38 rows onto pads run from pad to end (`rows.txt`).
**Piece B**: field between the inverter's gate row and its cap at all three places (`b_cap_metal.png`,
`b_cap_metal1.png`, `b_cap_acid1b.png`); the two in-line polys of `tl1_ub` are apart at all three (`b_wedge.png`); the
stubs are free ends; no pass transistor; nothing undrawn under R1, W or R2 (`sw_a.png`, `sw_b.png`, `sw_c.png`); the
boxes agree with the other units of each build. **Piece C**: ground beyond every tie box (`c_inv.png`, `c_nor.png`,
`c_wnor.png`). **Piece D**: each node is closed but for the drawn rows (`d_inv.png`, `d_nor.png`, `d_wnor.png`,
`d_uab_metal.png`). **Piece E** (`e_ties_metal.png`, `e_ties_acid1b.png`): `tl1_ua`'s saddle 132-149 against sides
42-92, `tl1_ub`'s 103-144 against 32-58. Its own `tools/t.sh tl1 sameconn.py 8e1cc12c`: `connections identical`.

Findings, none of which changes a connection; both are wording in the notes and a comment:

1. **At the wide NOR's tie the bar x 2730-2735 is not lighter than the box's field-facing east side** (69-81 against
   57-72 in chip 2's metal shot, 71-78 against 83-99 in its stripped shot); "lighter" holds for the tail's edge line
   only. The tie stands on the ring lying inside the tail's edge. **Confirmed** from the tracer's own matrices (bar 69-93
   and 71-87, east side 57-72 and 83-99). Corrected in "Run 14", piece E.
2. **"Orange in both metal shots" overstates chip 2 at the column x 2127-2143** (about 135/112/49 there; chip 1
   138/74/38 and the clean shot's salmon carry the reading). **Confirmed** (chip 2: red over green by 5-45 on the three
   cuts). Corrected in "Run 14", piece A, and in the comment of `P 2127,4995:2143,5795` in `trace/tl1.txt`.

No geometry changed after the review. The connections are the same before and after the corrections:
`tools/t.sh tl1 sameconn.py f6816033` ends `connections identical` (842 nets, 1589 transistors), and
`.venv/bin/python tools/sameconn.py f6816033` ends `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings).

Not checked by the reviewer: the poly through any tie box's dark band; chip 1 at the wide NOR's tie; the pads one by one
at 4x; the open gaps between the rails above 2x; the third latch copy by a full overlay at 4x.

Round 15 (at f6816033): no findings that change a connection.

### Fifteenth round of work (run 15, Tom Seddon: re-read items R41 and R12 for this file)

Round 16 (full review of a batch of three re-read pieces, started 2027-01-02 10:14 +0000, a fresh agent on Claude Fable
5.2, at commit f1434f40; 16 images and two lists of `tools/unsure.py` in `cache/scratch/tl1/review-16/`). Pieces: A, the
force line's thin metal over the load's tie box, y 7889-7945, now firm (R41, AMB-069); B, the cells' six `?` items and
the copies that rest on them (R12, R35); C, the cell `tl1_ub`'s own thin metal over the cell's two west boxes at this
file's three places (R41). Told to suspect: for A, that the lines on the box's rows are the box's own and not the
metal's, the copies' offsets and whether each is covered or not as said, chip 1's west side, the north bar's rows
y 7904-7912, a pad or a widening to the east, the green patches x 2693-2699, a contact under the metal; for B, that
`tools/tl1_r12.py` reads the drawing and not the photos; for C, the boxes' centre rows, the control being boxes of
another build, the master's dim stretch y 4686-4716, the lower box's north side, a contact or a pad on a box.

It checked, with `tools/tl1_r41.py`, `tools/px.py`, `tools/eof_greenw.py`, `tools/unsure.py`, its own extraction and
views at 4x or more in the two metal shots, the clean shot and chip 2's stripped shot: **piece A**: the five copies are
of the one build at the stated offsets, `lc2`'s covered and the four others uncovered (`a_mos_*.png`); `own`, `step` and
`cut` give what the notes say; chip 2's stripped shot has the metal's west ghost line at x 2682-2686 on every row of
y 7884-7950, the north bar's among them, and none at `wl`'s uncovered copy (`a_m4_acid.png`, `a_m4_metal.png`); the clean
shot is solid over x 2700-2712; no pad and no widening (`a_q4.png`, `a_v7.png`, `a_region.png`). **Piece B**: its own
extraction without the `?` items gives 31 copies carried firm and 5 not (`bc2`'s four, `lc2`'s one); `tools/unsure.py`
as the notes say (`unsure_all.txt`, `unsure_tl1w.txt`); two of the firm ties looked at (`b_ua_south.png`,
`b_ub_north.png`). **Piece C**: one ladder from pad to pad at the three places in both metal shots, the clean shot's
protected strip unbroken (`c_m4_metal.png`, `c_m4_metal1.png`, `c_m4_acid1b.png`, `c_m4_acid.png`, `c_region.png`).

Findings, none of which changes a connection; both are wording in the notes of piece C:

1. **"No contact on either box: run 12 (R20)" names the lower box only, and "protected cream over both boxes' centres"
   leaves out a green block at each box's south rim in the clean shot** (upper box x 2556-2570, y 4551-4558: red minus
   green -35, -37, -16 at the master, the north and the south copy; lower box x 2558-2570, y 4684-4686: -18, -38, -12),
   greener than the pads' holes (-9 to -25). The reviewer reads it as the box's floor (trap 26), not a hole: chip 1's
   fringed shot solid, chip 2's stripped shot poly's orange, no ring or widening. **Confirmed**
   (`eof_greenw.py 2557 2579 ... --layers acid1b`: 86, 71, 30 px and 61, 80, 24 px, against 91 and 137 px at the pads'
   holes; in `acid1` nothing but slivers at the boxes, 146 px at the bottom pad's hole; `px.py row` at y 4554, 3946,
   4684, 4076 and 4770). Corrected in "Run 15", piece C: the block is stated with its sizes, and no contact on either
   box stands on chip 1's fringed shot and the metal's unchanged width.
2. **At the master, y 4693-4704, "both of the metal's own lines" overstates the east one**: the clean shot has an
   outline at x 2574 there (the west edge of the drawn stack diffusion), chip 2's minimum lies at x 2574-2576; the west
   line (x 2556) is the metal's own in both chips, and the body is only ground-bright in chip 2 at the master (130-154
   against 186-192 at the copies; chip 1 143-171 at all three). **Confirmed** (`px.py row 4696` and `4700`, x 2548-2586,
   `metal,metal1,acid1b`: the clean shot's red 47-57 and 74-80 at x 2572-2576). Corrected in "Run 15", piece C: "dim,
   not broken" stands on the west line and on chip 1 reading alike at the three places.

No geometry changed after the review. The connections are the same before and after the corrections:
`tools/t.sh tl1 sameconn.py f1434f40` ends `connections identical` (842 nets, 1589 transistors), and
`.venv/bin/python tools/sameconn.py f1434f40` ends `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings).

Not checked by the reviewer: a break in the cell's thin metal shorter than a dark bar (8-10 rows) in the metal shots;
`lc2`'s covered copy of piece A's box, taken as firm from its record; the other 28 firm ties of piece B against the
photos.

Round 16 (at f1434f40): no findings that change a connection.

## Note (coordinator, from the handoffs of 2026-11-17/18)

- From `tl2`: `tl1_w5936`'s port at (2817,6237) is driven from the east (`tl2`'s upper inverter), so
  it is an input of `tl1` (`ports.d/tl1.txt` updated). The VCC box `D 2785,4255:2842,4338` "with three
  contact rings": the lower contact (2805,4308) feeds `tl2`'s piece 2 load (the strip leaves the box
  east at y 4307-4330).
- The cells' geometry and the thin metal they omit: re-read item R35.

## Corrections from `tl2`, `tl3` (coordinator, from the handoffs of 2026-11-18, second batch)

- Not done: "`tl4_w4068`'s metal east of (2852,2553)" and "`sl_eq_r5_n` east of x 2817" are done in `tl2`
  (`notes/blocks/tl2.md`, "North of y 2630"): `tl4_w4068` comes from a poly that enters at
  (3460,2500) from the band north of the strips; `sl_eq_r5_n`'s metal leaves east at (3533,2509).
  The wide VSS metal x 2733-2785's east arm is y 2893-2948 (it covers the row y 2899, no contact) and
  is one metal with the top of R3; the arm is drawn 12 px short at the top (R36).
- `tl3_e3550` ("enters on a poly row from the east, not identified") is the net of `tl3`'s thin metal
  x 3948-3962 (firm: row and pad), and by that metal `tl3_e3550` (marked: AMB-032). So `rcs_e4` =
  NOR(`tl1_w4678`, `tl3_e3550`).
- The wire `tl1` called w3594 ("not identified; every known end is a gate") is `rst_ck`, marked, by `tl3`'s row y 2899 and
  the thin metal x 4099-4111 (AMB-033). Then `tl1_w3636` = NOR(`rst_ck`, `ck_out`) and `rcs_a2` =
  NOR(`rst_ck`, `tl3_w3803`): the two latches in series are a master and a slave on `rst_ck`.
- The master's inverter box under thin W "protected: 196-202/151-178/127-133" at (2704,4362): four px
  lower, `px.py row 4366 2684 2722 3` gives 160-183/142-172/99-141 with a grey sample at x 2708, the
  same grey band as in `tl3`'s latch C (`tl3`). Nothing drawn changes.
- The VCC box (2785-2835, 6065-6130) is `tl2`'s, drawn there.
- Re-read items R41 (thin metal W, with `tools/tl3_thin.py`) and R42 apply here.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `sl_eq_r5_n` is NOT `sl_eq_r5` (`sl_eq_r5_n`), driven from the east by `eof`'s inverter in `cdp1`'s
  slice-0 position, and leaves north into the band `tlb`.
- `rst_ck` (and so the wire `tl1` called w3594, marked) is `rst_ck` (`eof` run 2).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn.
- `rcs_x1` = NOT `lc1_w7170`, and `lc1_w7170` = NOT `rst_c` (`eof` run 13, piece `rc`, firm): the clear of the step logic's five latches is the reset, two inverters later. Where these notes call its source open, it is found.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- The net with five loads and no driver (`tl1_w3636`, `tl3_w4978`, `tl3_w3373`, `tl4_w4545`, `tl4_w4686`; "driver not found", "believed in `bc1`'s group"): the driver is the clock buffer. The net is `ck_out` (`tl4` runs 11-12, 2026-11-20, firm joins: the metal x 6016 across y 6350-6900, and from the left bus field's foot through the bottom-centre logic onto `eof`'s row of the clock). `tl3`'s latches A and B are latches on the buffered clock.

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoffs of `tla` runs 9-14, 2026-11-28/29)

- Not done, thin metal W ("nothing drawn; the inverter's output label (u3288_n) and thin metal W's lower label (thin_w) stay two names"; "`tla`'s piece y
  4940-5330"): W is drawn in `trace/tla.txt` end to end, one metal from its contact (2738,3027) to a pad with
  a contact at (2697,6413) (`tla` runs 8-10 and 13), `?M` at nineteen places over boxes, edges and row ends,
  no contact on the way (AMB-033). The pad's poly row y 6403-6421 is the top of `ur`'s `sl_l3`, so
  the inverter's output label (u3288_n), thin metal W's lower label (thin_w) and `sl_l3` are one net by alias (through `?M` only): `sl_l3` = NOT `rcs_u3288`.
  This file's own "As it stands after run 10" already says so.
- The table row for the `tl1_ub` tie boxes ("a paler patch at x 2684-2694"; clean shot grey-green, "x
  2684-2704, y 4626-4644"): `tla` run 10 reads the patch at x 2682-2690 as the box's interior, west of W's
  edge at x 2690, and the metal shots' patches as the box's centre seen with no metal over it; W does not
  widen there, so it has no pad and no contact (AMB-026 updated). This file's `?` ties stand.
- "The unit that drives `tl1_w4678`": "`tla`'s north piece of W 'ends' at y 4002" is not the metal's end
  (`tla` run 10); and the wide NOR's gate 2 (`P 2384,4926:2697,4946`) running on under W: W over that row end,
  y 4905-4950, is drawn `?M`.
- Ports `vcc` M (2806,6350) "R2 on south": R2 ends at y 6461, 110 px south of the strip's edge, and is fed by
  a link east along y 6411-6461 and south at x 3089-3133 into `ur`'s VCC rail x 3110; `vss` M (2625,6350) "R1
  on south": R1 runs on into `ur`'s rail x 2634 and also links east along y 6499-6547 to `ur`'s rail x 3021
  (drawn by `tla` run 14; `notes/blocks/tla.md`, "Run 14").

## Corrections (coordinator, from the handoff of `tl3` run 19, 2026-11-29)

- Geometry only (for whoever next opens the cells): the contact that `tl1_ub` / `tl1_ua` draw on the rail box at
  the top of the unit (in `tl3`'s latch A at (3662,3292), `C` y 3280-3304; in latch B 1,606 px south) has its ring
  at y 3292-3318 in chip 2's metal shot at latch A, about 13 px south of the drawn place. Seen at `tl3`'s copies
  only; the master was not looked at (R35(b)).

## Corrections (coordinator, from the handoff of `tl4` run 14, 2026-11-29)

- For the record (nothing here is wrong): at the master of `tl1_ua`'s tie the protected clean shot has two saddles
  between the box's centre and the strip, at y 4520-4522 and y 4532-4534 (147-154 against 182-201), not one; run 9
  records the first. `tl4`'s review round 15 looked at `tl1`'s two latch ties again through the protected clean
  shot: they stand. How a tie's entry is read is now R61 / trap 24 (the flank test): `tl1`'s ties drawn on a
  "saddle" argument (run 9: `tl1_ua`'s box south side, `tl1_ub`'s east side; run 10: the wide NOR's tie) are on that
  item's list for one check each.

## Corrections (coordinator, from the handoffs of `eof` runs 82-83, 2026-11-30)

- Where these notes call the enable of the two latches (the row y 2899, this block's w3594) `rst_ck` only "through
  `tl3`'s uncertain thin metal, AMB-033", the two latch equations "marked only by the enable's name (AMB-033)", or
  `rcs_e4` marked through the thin metal x 3948-3962 (AMB-032): **firm since `eof` run 82** (the twelve uncertain
  stretches of `tl3`'s two thin metals are drawn firm; `notes/blocks/eof.md`, "Run 82"; review round 97). By
  `tools/unsure.py --equations`: `tl1_w4678` = NOT(`rcs_x1` OR (`rst_ck` AND `tl1_w4360`) OR `tl1_w4703`),
  `tl1_w4703` = NOT((`rst_ck` AND `tl1_w4243`) OR `tl1_w4678`), `tl1_w3636` = NOR(`ck_out`, `rst_ck`), `rcs_e4` =
  NOR(`tl1_w4678`, `tl3_e3550`): all FIRM.
- The "undecided place" (whether thin metal W is in contact with `tl1_ub`'s tie box, at the three copies y
  4003-4042, 4605-4649, 5951-5995): **no contact** (`eof` run 83; `notes/blocks/eof.md`, "Run 83", the paragraph on
  those three places; review round 99). The box is not west of W: it reaches x ~2691 and W's west edge line crosses
  its interior (that line is absent on copies with no metal); the metal keeps its width, and the box's green floor
  straddles the line and is not a hole between the lines. W is one metal across its nineteen stretches (drawn firm
  in `trace/tla.txt`; AMB-033 resolved as read), so `sl_l3` = NOT `rcs_u3288` is FIRM.
- At the three `tl1_ua` tie boxes under W (y 3889-3931, 4496-4539, 5842-5883) the box is as wide as the metal and no
  line is certainly the metal's own on the centre rows (`eof`'s Ambiguity 273); the box's centre reads green or
  neutral in the two fringed stripped shots with or without a metal over it (the build's own look, not a hole:
  Ambiguity 275; trap 27).

## Corrections (coordinator, from the handoff of `tl5` run 7, 2026-12-10)

- From `tl5` run 7 (2026-12-06, review round 7), cells `tl1_ua` / `tl1_ub`, not edited (within tolerance): in
  `tl5`'s mirrored copies the lower unit's first series gate poly is drawn to x 5063 where it ends at x about 5071
  (8 px of poly over field, nothing near it), and the upper stack's west edge is drawn at x 5093 where the line is
  at x 5096-5100 between the gates and at x 5085-5088 on the third pull-down's rows.

## Corrections (coordinator, from the handoffs of 2026-12-23, evening)

- Slivers of 4-17 px that `tools/wl_open.py` lists in this file ("drawn diffusion on field" or "drawn poly on ground"; the
  kinds `tla` run 16 found harmless on its own shapes), seen and not read: (2719-2736, 4775-4789), (2722-2725, 4853-4907),
  (2557-2590, 4870-4874).
