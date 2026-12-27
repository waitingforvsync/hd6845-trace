# bc3: bottom-centre random logic (x 7000-9000, y 16300-18550)

Trace: `trace/bc3.txt`. Scratch: `cache/scratch/bc3/`. Coordinates are metal-shot pixels.

## Status

2026-12-27 16:54 +0000 (Tom Seddon, run 4, on Claude Fable 5.2). **The region x 7000-9000, y 16300-18550 has nothing undrawn that
can be seen** (run 2, 2026-12-17, Matt Godbolt: views at 0.65x of the whole region with every package's trace outlined, and
`tools/undrawn.py` on x 7440-7960). This file holds the gate column between the rails RL2 (VCC, x 7470-7520) and RL3 (VSS,
x 7641-7691) with its continuation north into `bc1`'s region: the **light pen synchroniser**, three D latches and two pairs of
inverters from the flag `lp_flag` to the strobe of R16's and R17's latches (31 transistors, "The gate column" below), the inverter
that makes its clock `bc3_w17605` = NOT `ck_out` (2 transistors), a capacitor on one node, and the two VCC rails to the supply
plane. No uncertain item except the cell `tl5_inv`'s own tie items, which lie under a firm tie. The rest of the region is in
`trace/eof.txt` and `trace/bl0.txt`. Run 3: re-read item R16 for `eof`'s channels in the region and this file's (nine shapes
resized, no connection changed). **Run 4: re-read item R12 for `trace/eof.txt`'s `?` items in the region, begun**: three load
ties of column B under the thin metal x 8643 (`inv16`'s, `inv17`'s, `u6`'s; 9 of the 27 items) are read at their own places
against `bc4`'s firm copies of the same builds and drawn firm; no connection changed ("Run 4" below). **18 items are left**
(Not done). Reviewed: rounds 2 and 3 (run 2), round 4 (run 3), round 5 (run 4).

## Inventory (the survey of 2026-11-18; what has been traced since is in Status and in the Corrections at the end)

Survey: `cache/scratch/bc3/survey.png` (0.57x, metal and clean shot side by side, with
every block's geometry). Read at 0.57x only: the coordinates below are within about 20 px.

- **Vertical metal rails** (wide, bright): x ~7300-7330 (y 16300-17700), x 7463-7520
  (whole height; the inverter's VCC box is under it at y 17575-17665), x 7641-7691
  (whole height; the inverter's VSS box at y 17660-17705), x ~8350-8390 and x ~8520-8560
  (whole height). x 7470-7520 is `bc1`'s RL2 (VCC) and x 7641-7691 its RL3 (VSS), both
  drawn here from y 16290 to the inverter (`r1.png`, `r2.png`, `r3.png`, 2.1-2.4x, metal and
  chip-1 metal: bright metal throughout, contacts only inside it). The others not followed.
- **Left gate group**, x 7050-7850, y 16350-17700: a column of gate units on both sides
  of the rails x 7463 and x 7641 (diffusion and load plates seen in the clean shot at
  x 7270-7700), with buried contacts and metal crossovers; the traced inverter is the
  lowest unit east of x 7520.
- **Right gate group**, x 8150-8950, y 16350-17650: a similar column on both sides of
  the rails x ~8350 and ~8540, larger units (a big diffusion area x 8250-8400,
  y 17450-17620).
- **Centre**, x 7850-8150: vertical metal tracks (about ten, pitch ~25) bending into
  horizontal tracks at y 17600-17950 that run to both sides.
- **Routing field**, y 17700-18550, whole width: horizontal poly and metal rows at
  pitch ~45; columns of contact pads at x ~7400, ~7550, ~8380, ~8600 (y 17750-18450)
  where vertical metal takes rows; a horizontal metal y ~17950 from x 7580 to 7900 with
  pads at both ends.
- **Drawn by other blocks**: only a line across the bottom at y ~18405-18420 with contact
  boxes at x ~7400-7600 and ~8380-8600 (larr's metal turns at y 18405; not checked).
- **findcell** (clean shot, region 7000,16300:9000,18550, min 0.6):
  - `tl5_inv` (master 4951,4786:5213,4910): 0.85 at 7644,17645 offset 2562,12797 (placed:
    the piece); 0.79 at 8687,17305 (3605,12457 mx=5082 rot=180); 0.66 at 7346,17306 and
    0.61 at 7345,17175 (rot=180). Not overlaid except the first.
  - `tl1_ua` (2532,4350:2838,4600): 0.76 at 8414,16750 (5729,12275); 0.67 at 8657,16620
    (mx). `tl1_ub` (2535,4347:2838,4797): 0.75 and 0.65 at the same places. Not overlaid
    (scores near 0.8 can lie: guide trap).
  - `bc1_drv` (7530,14978:7795,15163): no hit at 0.6.

## The gate column x 7440-8170, y 15560-17500 (2026-12-17)

**Build.** Two cells repeat 737-738 px apart (`tools/findcell.py`, clean shot: inverter pair 0.87 at (1,737); latch 0.90 at (0,-738) and
0.86 at (0,737)). Every copy was read in its own place (mosaics of the copies at 3.6-5x in `metal`, `acid1b`, `acid`:
`t12_*.png`, `t3.png`, `t4.png`, `ob.png`; overlays `ov_*.png`).

- **Latch** (cells `bc3_latw`, `bc3_late`; 10 transistors): `tl1`'s pair `tl1_ua` + `tl1_ub` turned 180 degrees (on L1 x' = 10305 - x,
  y' = 21113 - y), so the ties have firm counterparts in `tl1`, `lc1`, `lc2`. Copies: L1 (y 16316-16760), L2 (+737), L0 (-738: `eof` run 131
  drew its east half and its inverter; only the west half, 3 transistors, is drawn here).
- **Inverter** (cell `bc3_inv`; 2 transistors, pull-down 47/20, load 26/89): I1 (y 16060-16190), I2 (+130), I1b (+737), I2b (+867).

**Equations (traced, all firm in `tools/unsure.py --equations`)**, from the flag on:

```
bc3_w17483 = NOT lp_flag                                   L2  (open while bc3_w17605 = NOT ck_out is high)
lp_q1 = NOT(lp_q1_n OR (bc3_w17605 AND bc3_w17483))
lp_q1_n = NOT(lp_q1 OR (bc3_w17605 AND lp_flag))
bc3_w16952 = NOT lp_q1_n        bc3_w16822 = NOT bc3_w16952      I2b, I1b
bc3_w16746 = NOT bc3_w16822                                   L1  (open while ck_out is high)
lp_q2_n = NOT(lp_q2 OR (ck_out AND bc3_w16746))
lp_q2 = NOT(lp_q2_n OR (ck_out AND bc3_w16822))
bc3_w16217 = NOT lp_q2        eof_w15912 = NOT bc3_w16217      I2, I1
eof_w16009 = NOT eof_w15912                                   L0  (open while clk_w is high)
lp_q3 = NOT(lp_q3_n OR (clk_w AND eof_w16009))
lp_q3_n = NOT(lp_q3 OR (clk_w AND eof_w15912))
```

With `bc1_ld_n` = NAND(`lp_q3_n`, `lp_q2`) (`bc1`): the latches' strobe is given from the fall of CLK after the flag was seen in a
CLK-high half until CLK rises again, once for each setting of the flag; then `lp_q3` clears the flag (with `bl0_w17337`:
once the light pen strobe is low). This reading is from the equations, not simulated.

**What decides the connections** (coordinates on L1 and I1; the copies alike):

| Junction | Reading | Evidence |
|---|---|---|
| tie of n1's load, box (7611-7640, 16468-16497) | the plate's lower bar runs on east as the gate row of n2's first pull-down and up into the box; n1's column enters from the west | `px.py row 16482 / 16487 7596 7644 2` (and +737, -738): on the box's rows the clean shot is tan (158-179/155-172/96-115) at x 7610-7616 between two dark lines, where on the rows of the field pocket above (16454) there is one dark line and khaki; three copies alike |
| tie of n2's load, box (7602-7628, 16582-16611) | the load strip enters from the north, the plate's lower bar from the south | `t12_*.png`, three copies |
| tie of the inverter's load, box (7585-7615, 16732-16763) | one poly from the plate's leg through the box to the output row (its lower edge line y 16757 runs straight through), the node's tail from the north | `t3.png`, three copies; so `eof`'s `?` tie at L0 (its Ambiguity 362) is firm |
| ties of the inverters, box (7574-7604, 16060-16087) | above the plate; the node's column bends west into it | `t4.png`, four copies |
| output boxes, (7730-7760, 16073-16105) and (7732-7760, 16418-16446 / 16551-16579) | buried contacts; n1's carries only a poly stub that ends free at x 7770 | `ob.png`, eight places |
| thin metals x 7719-7740 (gate inv) and x 7541-7563 (n2) | from pad to pad, over the output boxes and plates without a contact | `eof_edgepair.py 7717 7740 16355 16735 --win 4` (and 17092 17472), `7541 7564 16424 16598` (and 15686 15862, 17161 17335): never more than 2 rows running with neither line; `--shifts` -9, -6, +6: no row with both over the boxes; clean shot: no green patch inside the lines at the boxes |
| x 7882: three separate metals | `bc1`'s metal ends on the pad (7882,16563); the next runs (7882,16648)-(7883,16822), the next (7881,16996)-(7883,17300), the next is `bl0`'s from (7882,17389) | `follow.py` both ways from each; open khaki ground at y 16585-16625, 16845-16975, 17325-17365 in the clean shot |
| x 7838 | `ck_out`'s metal runs on from y 16640 to its end pad (7838,16388), with a tap (7838,16606) | the same |
| x 7795 | `bc3_w17605`'s metal has a tap (7795,17337) and ends on the pad (7795,17125) | the same; this is the "undrawn tap" of 2026-11-18 |
| I2's output | poly from the box north into I1's gate row, and east y 16208-16226 under the metals x 7882 and x 7925, south under x 7925 to y 16355, 20 px east, south in the gap x 7938-7957 to a buried contact (7934-7976, 16543-16585) | `ov_e.png` |
| the capacitor | from that box a diffusion wire 14-19 px wide east and south into a plain diffusion area (7975-8167, 16607-16780): tan across the junction (`px.py col 8020 16560 16625 3`: 185-198/160-183/127-141 from y 16596 to 16617, where the area's own edge is at y 16607), no poly over it, no contact in it: `eof`'s Ambiguity 32. A junction capacitance on the node (believed: a delay against a race between L1 and L0) | `e1.png`-`e3.png` |
| the clock inverter's tie (y 17575-17705) | firm, the mirror image of the inverters' (box (7558-7589, 17654-17679)) | `inv17.png` 4x; `px.py row 17662 7550 7612 2`: tan at x 7584-7590 in the clean shot |

## The clock inverter (2026-11-18)

Inverter i1 (x 7475-7775, y 17575-17705), `@inst tl5_inv 2562,12797 tag=i1`:
`bc3_w17605` = NOT `ck_out`. Load from the box under the VCC rail x 7470-7520
(contact (7490,17620): dot in the clean shot, ring in metal; `w5.png`, 5x three shots);
pull-down to the box under the VSS rail x 7641-7691 (contact (7676,17681); `e5.png`, 5x three
shots). Overlay `i1.png` (3x, metal and clean). The cell's tab tie (buried contact
7551-7599 x 17649-17685) is `?` in the cell; since 2026-12-17 it is drawn firm over it (the table above). The output poly ends in a
pad with a contact (7795,17605) to metal, the gate row in a pad with a contact (7840,17648) to metal (`x5.png`, 5x, three
shots). Both metals are drawn to their ends: the output's x 7783-7806 north to the pad (7795,17125), with a contact (7795,17337);
the input's x 7828-7850 north to the pad (7838,16388), with a contact (7838,16606), and south from y 17660 by `tl4`.

## Run 3 (2026-12-26): R16 for `eof`'s channels in the region, and this file's

Re-read item R16 (gates decided from `tools/classmap.py` or `tools/railprof.py` in the open) names `eof`, a closed prefix; as in
`bc2`, `larr`, `tr1` and `bc1`, the region's prefix was claimed and `trace/eof.txt` corrected here as a named fix (commit 73018a94).
Nothing new was drawn. Commit before the fixes: d9601de5.

**What was read.** `tools/tla_r16.py 7000 16290 9000 18550 --file eof --channels`: 29 channels, in three clusters: the two units
`eof_sdrv` west of RL2 (x 7256-7450, y 16337-16892: 4), the units under and beside the rails x 8338-8382, x 8510-8560 and
x 8686-8732 (x 8258-8785, y 16294-17543: 23: the copies of `tl1`'s cells, `inv16`, `inv17`, `nor17`, the DISPTMG driver's unit, the
two units at column B's foot) and the two capacitors' gates at y 17949-17997 (2). Each was cut along and across its gate in four
shots (`tools/tla_r16.py X0 Y0 X1 Y1 --file eof --all --layers metal,metal1,acid,acid1b` on 7200 16300 7500 16920, 8180 16280 8820
17580 and 8180 17900 8820 18040), every rectangle's outer edges with `tools/bc1_r16.py` on the same three rectangles (171
rectangles, 197 flags), the open ground with `tools/wl_open.py`, and each flag that was 7 px or more in three shots, or had no
line, with `tools/wl_edges.py` (`tools/bc3_lines.py` prints its lines for several cuts at once). The same for this file's 24
channels in x 7440-8180, y 16290-17720 (`--file bc3`; 81 rectangles, 79 flags). Views: 1.6-2x of the clusters, 4.4-4.6x at three
of the fixes (metal and stripped shot of chip 2, the clean shot at one).

**Result: all 53 are channels as drawn** (and the 31 of the placed cells, below): poly over diffusion in the chip-2 shots, each boundary within 5 px of its line in three
shots or more. The three boundaries the cuts flagged are as drawn: the strip x 8259-8267 west of the driver's U gate is diffusion
between the box's edge line x 8256 and the gate's x 8272 (`wl_edges.py row 17505 8225 8300`); the plate x 8419-8507 ends under the
rail's widened part between its line x 8499-8501 and x 8513-8518; `nor17`'s plate begins at x 8570 +-2, where the rail's edge line
(x 8562 on the rows without a plate, y 17125 and y 17245) is 4 px wider on the plate's rows (`px.py row 17178 8556 8582 2`).

**Resized (geometry only)**, each edge read at two or three places:

| Shape (as it was) | Now | Evidence |
|---|---|---|
| `eof`, cell `eof_sdrv`: contact box `D 7290,16296:7342,16320` | north edge y 16291 | `wl_edges.py col 7329` and `col 7300 16270 16335`: one line at y 16288 in four shots, field north of it (clean shot pink), diffusion south; the copy `ga`: y 16613-16614 (`col 7329 16595 16660`) |
| `eof`, `inv16`'s node in the gap west of the rail: `D 8658,16386:8678,16450` | y 16382-16454 | `col 8665` and `col 8672 16362 16478`: lines y 16379 and y 16455-16460 |
| `eof`, `inv17`'s: `D 8658,16993:8678,17057` | y 16989-17061 | `col 8665`, `col 8672 16970 17085`: lines y 16986 and y 17064-17067 |
| `eof`, the capacitor's box `D 8172,17949:8258,17997` | east end x 8266 | rows 17955, 17961, 17988, 17993 (x 8205-8300): lines x 8250 (the gate's east edge: corrected by review round 4, the run had taken it for the island's) and x 8268-8272 (the box's end), plain diffusion between; `col 8254` and `col 8264 17930 18015`: the box's full height (lines y 17950, 17997) there; `col 8280`: only the wire (y 17965, 17983). View `r4_S1.png` (4.4x, three shots): rounded corners into the wire |
| `eof`, the link from the rail to the load's vertical piece: `D 8376,16538:8402,16567` | north edge y 16548 | `px.py col 8389` and `col 8394 16528 16580 2`: the line's minimum at y 16544-16545, field at y 16532-16540 (clean shot 154/158/129), diffusion y 16549-16566 (193/168/131); the strip west of the rail is y 16552-16567 too |
| `eof`, load plate `P 8600,17440:8636,17493` | south end y 17506 | `bc3_lines.py col 17400 17530` at x 8608, 8618, 8628: the strip's south line y 17494, then poly (142/104/55 in chip 2, 132/74/31 in chip 1) to a line at y 17510; `wl_open.py` listed it (P-not-drawn 8604-8626 x 17501-17507); view `r4_F6.png` (4.6x) |
| `eof`, `inv16`'s plate `P 8563,16372:8655,16432` | north edge y 16367 | `bc3_lines.py col 16340 16470` at x 8580, 8600, 8620: the plate's line at y 16364 in three shots (`inv17`'s: y 16971, drawn 16974) |
| `eof`, the capacitor's gate `P 8216,17930:8243,18005` (review round 4) | x 8219-8246 | `wl_edges.py row 17940 8195 8275`, north of the box where no island lies: lines x 8215 and x 8250 in both metal shots and the stripped shot, poly between; on the box's rows the island's own east edge is a further line at x 8241, in the metal shots only (`bc3_lines.py row 8205 8280` at y 17955, 17974, 17990) |
| this file, cell `bc3_latw`: n1's column `D 7583,16378:7606,16495` | `D 7583,16378:7606,16438` and `D 7592,16434:7611,16495` | `bc3_lines.py row 7560 7650` at y 16392-16484, and the same rows of L2 (+737) and L0 (-738): edge lines x 7582 and x 7606 down to y 16432, x 7587 at y 16438, x 7590 and x 7614 from y 16444; `px.py row 16454 7574 7620 2`: the plate to x 7578, dark x 7582-7592 (the plate's edge and the column's, merged), plain x 7596-7608, dark x 7612-7616. As drawn the column overlapped the plate by 1 px (a sliver in the load's channel, 51 px tall); the load's channel is now the strip under the plate alone, 59 x 29 |

`tools/sameconn.py d9601de5` with every file, with `TRACE=eof` and with `TRACE=bc3`: `connections identical` (2,580 nets, 5,421
transistors, 0 errors, 0 warnings).

**The channels of placed cells, which the run's lists left out (review round 4).** `tools/tla_r16.py --file eof` and `--file bc3`
list a channel under the file its shapes are written in, so the copies of `tl1`'s cells that `eof` places with `@inst` (the latch
copies l15-l18 under the rails x 8338-8382 and x 8686-8732: 29 channels, two of them shared with `eof`'s numbers 9 and 10) and
this file's copy of `tl5_inv` (the clock inverter: 2) were in neither list: 84 channels lie in the region, not 53. The reviewer cut
them (`--file tl1`, `--file tl5`, `--all --brief`), and the run again afterwards (`tools/tla_r16.py 8180 16280 8820 17580 --file
tl1 --all --layers metal,metal1,acid,acid1b`; `7440 17500 8000 17760 --file tl5`): **all 31 are channels as placed.** What
differs is the masters' sizes, which are R35(b)'s and not changed from here (a master is placed in many blocks): the stacks'
diffusion under the rail x 8686-8732 begins at the line x 8705 where the cell has x 8696 (+9, +9, +8, +7 at the rows y 16598-16616
and y 16638-16656: pull-downs about 63 wide, drawn 72); the gate rows' bend east of the rail x 8338-8382 lies about 15 px east of
where the cell draws it (`bc3_lines.py col 16355 16410` at x 8300-8350: the row is y 16378-16400 at x 8315, y 16371-16392 from
x 8340, and both lines y 16368 and y 16402 at x 8325-8331; the same at +607); the plates' west edges x 8571-8574 read 6-9 px off
in two or three shots (beside the rail x 8510-8560, as at `nor17`'s plate); `tl5_inv`'s plate begins 8 px east of x 7529 in three
shots.

**Left as drawn**, said here and not redrawn:

- `eof_sdrv`'s poly column x 7223-7246 beside the active area: `bc1_r16.py` gave +9 on its east edge; at y 16458 and y 16468 the
  poly ends at x 7243 and the 12 px of dark east of it are its edge and the active's (x 7254-7256) side by side; at y 16480 it
  widens into the bottom bar (`px.py row 16458 / 16468 / 16480 7238 7262 2 metal,acid`). The reading at one row (y 16472) had said
  "poly to x 7250".
- The boxes under the rail x 8686-8732 end at a second line x 8745-8748, 10 px east of the rail's edge line x 8735, on every box
  row (`bc3_lines.py row 8722 8768` at fourteen rows); between the boxes (y 17140, y 17360) only the rail's line. Drawn to x 8745-8747.
- Shapes drawn 3 px inside the inside of their lines on both sides (`bc1_r16.py`: +6 in four shots): `D 8738,17024:8778,17039`,
  `D 8700,17074:8747,17111`, `D 8742,17403:8766,17548`, `D 8534,17461:8674,17489`, and the north edges of several gate rows.
- Plates' ends 3-4 px past their lines: `P 8450,17142:8505,17237` (lines y 17143 and y 17236), `inv17`'s south end (y 17037, drawn
  17039), `inv16`'s south end (y 16429, drawn 16432: the uncertain tie `?P 8625,16428:8650,16460` meets the plate there, so it was
  not moved).
- This file: the inverter's node `D 7588,16674:7656,16706` begins 4 px south of its line (y 16667); the row `P 7650,16597:7742,16615`
  ends under RL3's west edge line, where its own end is not seen.
- `wl_open.py`'s other groups: three "D-not-drawn" east of the rail x 8686-8732 (x 8749-8807; y 16353-16367, 16463-16485,
  16720-16740) have no outline (`wl_edges.py row 16360` and `row 16474 8735 8830`, `col 8785 16335 16500`: plain from the box's
  line to x 8830): field, as drawn. "P-not-drawn" (8260-8305, 17543-17557) is the driver's diffusion south of the U gate (blue
  83-85 between the lines y 17543 and y 17562). The "D-on-field" strips are edges of the driver's diffusion, which the cuts place
  on their lines.


## Run 4 (2026-12-27): R12 for the load ties of `inv16`, `inv17` and `u6` (column B, under the thin metal x 8643; drawn firm)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 16:54 +0000. Re-read item R12 for `trace/eof.txt` in this region: 9 of its 27 `?`
items here. As in `bc4` and `bc1`, the region's prefix was claimed and `trace/eof.txt` corrected as a named fix (commit 6657bd64).
No transistor and no net changed: `tools/t.sh bc3 sameconn.py 5afa7e52` and `.venv/bin/python tools/sameconn.py 5afa7e52` both end
`connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings). `tools/unsure.py --equations`, main against the
branch: 1,481 of 1,648 firm (was 1,479), 47 INPUT?, 400 uncertain items (was 409). `eof_w16607` = NOT `eof_w16388` (`inv16`) and
`bc1_g6_in` = NOT `eof_w16823` (`inv17`) are FIRM (were DEPENDS with no reading without the uncertain items). `eof_w17472` =
NOR(`bc1_dec00_n`, `eof_w17430`) (`u6`) still DEPENDS, on its input's wire and not on its tie: `bc1_dec00_n` reaches its gate
through the one `?M` of the thin metal (y 17199-17250).

All three boxes lie under `bc1_dec00_n`'s thin metal (body x 8637-8650, edge lines x 8633 and x 8654; chip 1's clean shot is
protected from x 8627 to x 8660), which `eof` run 126 read plain over each by its own two edge lines (y 16428-16464, 17034-17073,
17403-17441: the comment at `M 8643,15050` in `trace/eof.txt`). Each is a copy, mirrored, of a build that `bc4` runs 8 and 10
read firm 950 px east under the thin metal of `bc2_e15343` (`notes/blocks/bc4.md`, "Run 8", "Run 10": the R12 row names them).
Here the metal lies about 4 px further over the box than there, so the clean shot shows more of the centre.

| Piece | As drawn now (`trace/eof.txt`) | The build's firm copies, as `tools/bc1_r12.py --at` takes them from ours |
|---|---|---|
| P1, `inv16`'s tie | tab `P 8616,16425:8632,16454`, foot `D 8624,16439:8662,16457`, `B 8613,16432:8651,16464` | `bc4`'s `u1` (T1: `B 9551,16388:9589,16420`), `0,-44,mx=9100`, under its thin metal; `u4` (T11: `B 9743,16518:9777,16550`), `1131,86`, in the open |
| P2, `inv17`'s tie | `P 8616,17032:8632,17061`, `D 8624,17046:8662,17064`, `B 8613,17039:8651,17071` (P1 + 0,607) | `bc4`'s `u2` (T5: `B 9551,16995:9589,17027`), `0,563,mx=9100` |
| P3, `u6`'s tie | head `P 8609,17413:8632,17444`, lobe's head `D 8636,17408:8662,17430`, `B 8613,17405:8651,17434` | `bc4`'s T7 (`B 9552,17363:9588,17392`), `0,-42,mx=9100`, under its thin metal; `bl0`'s (`B 2704,14241:2735,14267`), `-6855,-3165,mx=9100`, in the open |

Each had been drawn with a box that reached over the foot (`?B 8618-8660`) or lay east of the centre (`?B 8632,17410:8652,17438`,
which did not cover the centre at x 8622-8632); each is now the tab over the centre, the diffusion's end, and the box to its ring
(trap 17). Views: `cache/scratch/bc3/r5/p1_q.png`, `p3_q.png` (5.5x, four shots, before), `p1_ov.png`, `p3_ov.png` (6.5x overlays).
Numbers are red, 3x3 means, unless three are given.

### P1 and P2 (centre x 8620-8632, y 16442-16454 and y 17049-17061)

- **The clean shot under the metal, cell for cell as `u1`'s and `u2`'s** (`tools/bc4_cmp.py acid1b r 8608 8668 3 16424 16470 2 --at 0,0
  --at 0,607 --at 0,-44,9100 --at 0,563,9100`). The row through the centre, x 8629 to x 8662 in steps of 3: P1 (y 16448) 206, 197,
  153, 140, 192, 203, 168, 145, 189, 200, 143, 93; P2 (y 17055) 211, 192, 152, 135, 188, 204, 166, 144, 185, 193, 140, 82; `u1`
  (y 16404) 142, 189, 161, 121, 172, 187, 147, 155, 188, 200, 193, 132; `u2` (y 17011) 143, 185, 154, 116, 173, 182, 142, 163, 198,
  199, 184, 112: the centre's protected part, a saddle, a strip, a saddle, the foot (theirs 2-3 px further east, as their metal
  is). North band y 16436-16440 (54-99 right across; theirs y 16392-16396), south band y 16456-16462 (27-79), the lobe above
  (183-235) and plain ground below (137-187) at all four.
- **Classes** (`tools/bc4_patch.py mean acid1b 8628,8633,16445,16451 8636,8638,... 8641,8645,... 8648,8650,... 8653,8657,...
  8636,8650,16468,16471 8630,8640,16424,16426`; P2 the same 607 px south): centre 197/164/118 and 198/173/120 (red over green by
  32 and 25: a box's interior), the strip between the saddles 198/163/111 and 198/166/109 (35, 32), the foot 196/172/126 and
  191/174/121 (24, 17: tan), the saddles 130/117/94, 142/137/108 and 128/112/91, 139/141/108; field south of the box under the
  same metal pink, 182/132/128 and 172/128/119 (50 and 44, green equal to blue within 8); the lobe 230/172/111 and 212/169/106
  (poly over field). No cell on the centre rows has field's colour.
- **The diffusion's entry** (`tools/bc4_flank.py h 8616 8670 16445 16451 16426 16434 16466 16471 --layers acid1b`; P2 `h 8650 8662
  17052 17058 17033 17041 17073 17078`): the gap column's west edge line stands on the rows north of the foot (P1 91, 61, 68 at
  x 8655, 8657, 8659; P2 77, 59, 52, 55 at x 8655-8658) and is absent on the box's rows (P1 206, 188, 142; P2 201, 193, 182, 163).
  The saddles (130-142) stand 40-80 above that edge, as `u1`'s (135, 111) and `bc4`'s T4.
- **The poly's entry, in the clean shot on the protected columns** (the matrix's column x 8629, y 16424 on in steps of 2): P1 207,
  200, 183, 141, 122, 141, 131, 92, 94, 144, 187, 204; P2 204, 199, 181, 131, 103, 119, 114, 82, 93, 155, 199: poly, a light dip,
  a sliver, the line, the interior, the sequence of a firm entry under a thin metal (`bc4`'s T2 197, 121, 162, 76, 188; `bc1`'s W
  217, 120, 136, 89, 197). `u1` and `u2` do not show this (their tab lies outside the margin).
- **The poly's entry in the metal shots** (`tools/bc4_hue.py col 8623 16420 16448 metal1`, `col 8623 17027 17055 metal1`; then
  `metal`). Chip 1: P1 the tab 174-187, a line 63 (y 16432), a bump 78-80 (y 16434-16435, green over red 0.99-1.09), a line 33 (y
  16439); P2 172-173, 66 (y 17039), 85 (y 17042; 0.83), 29 (y 17046): two lines 7 px apart. `bc4`'s five firm ties have them 6
  px apart with a bump of 61-70; its certain field gap 11 px apart with 88-92 between. Chip 2: one band of 12 px, deepest next to
  the centre (P1 147, 101, 51, 35, 34, 28, 28, 35, 56, 85, 98 on y 16428-16448 in steps of 2; `u4` 173, 139, 84, 54, 51, 39, 39,
  75, 124, 158, 175).
- **Along the centre row and the tab's row at the five places** (`T="--at 0,0:P1 --at 0,607:P2 --at 0,-44,mx=9100:T1 --at
  0,563,mx=9100:T5 --at 1131,86:T11"`; `tools/bc1_r12.py metal,metal1,acid row 16448 8600 8668 2 $T`, `row 16427 ...`): the west
  ring line 51 and 45 at x 8618 (T1 52 at x 8616, T5 49, T11 48 at x 8614), the centre x 8620-8630, the tab x 8618-8627 (140-155; T1
  161-179, T11 172-177), the thin metal's west edge line at x 8630-8632 (82, 69-75) and its body bright from x 8636 on the tab's
  row (153-177; P2 135-149).

### P3 (centre x 8622-8632, y 17413-17425)

- **The clean shot under the metal, cell for cell as T7's** (`tools/bc4_cmp.py acid1b r 8599 8674 3 17398 17448 2 --at 0,0 --at
  0,-42,9100`). The row y 17420, x 8626 to x 8662 in steps of 3: 137, 181, 193, 148, 137, 186, 198, 167, 139, 179, 194, 146, 93;
  T7 (y 17376) 71, 155, 191, 150, 111, 172, 179, 140, 164, 192, 197, 174, 95. North band y 17402-17406, south band y 17430-17434
  (T7 y 17358-17362, 17386-17390).
- **Classes** (`tools/bc4_patch.py mean acid1b 8629,8633,17414,17424 8635,8638,... 8641,8645,... 8648,8650,... 8653,8657,17412,17424
  8640,8650,17392,17398 8642,8650,17442,17448 8629,8634,17441,17447`): centre 189/166/116 (by 23), strip 196/168/108 (28), the
  lobe's head 187/170/116 (17: tan), saddles 134/123/100 and 136/138/108; under the same metal north of the head 184/134/118 and
  south of the box 184/134/112 (pink: by 50, field); the plate 210/153/99 (by 57).
- **The lobe's entry** (`tools/bc4_flank.py h 8620 8674 17416 17422 17392 17398 17442 17448 --layers acid1b`): south of the box
  the gap column's west edge line reads 101, 67, 64, 68 at x 8654-8660; on the box's rows 193, 197, 168, 123 (the margin ends at
  x 8660). North of the head the rows are field to the margin's end (182-189 to x 8652, falling to 67 at x 8664), with no line at
  the saddles' x.
- **The plate's side, line for line as T7's and `bl0`'s** (`tools/bc4_hue.py col 8626 17420 17446 metal1`, `metal`, `acid`; `col
  8625 ... metal1`; T7 `col 9572 17378 17404`, `bl0` `col 2715 14255 14281`). South of the centre, chip 1's metal shot: a line 35
  (y 17429), a bump 44 (y 17433), a line 40 (y 17435), and 39, 50, 44 one column west; T7 29, 56, 44 and `bl0` 37, 52, 42. Chip
  2's metal shot 27, 72, 53 (T7 49, 77, 67; `bl0` 39, 89, 59); its stripped shot 68, 101, 60 (77, 94, 61; 72, 108, 72). On the
  column x 8628 and x 8630 chip 1 has one flat band (34-38, 28-32 on y 17429-17435): the bump is seen west of x 8627 only. West
  of the centre (`row 17419 8598 8630 metal1`): the arm 165-173 (x 8606-8610), a line 70 (x 8615), a shoulder 72-73, a line 36 (x
  8623), the centre 118 (x 8628); T7 a line 51 and a shoulder 58-63 up to the neck, `bl0` 40 and 44-70.
- **At the three places** (`T="--at 0,0:P3 --at 0,-42,mx=9100:T7 --at -6855,-3165,mx=9100:bl0"`; `tools/bc1_r12.py metal,metal1,acid
  row 17419 8596 8676 2 $T`, `col 8628 17396 17450 2 $T`): the arm, the west band (57-65, x 8616-8622; T7 59-61), the centre, the
  lobe in the gap (153-178, x 8660-8668; T7 159-178), the north band (22-32 on y 17406-17410; T7 25-29 and `bl0` 19-26 on y 17406-17408).

### Ambiguities (run 4)

1. **Not seen at any of the three: poly through a box's own band** (the standing of every buried contact in these photos). P1
   and P2 stand on reading as `u1` and `u2` do under the same kind of metal and as `u4` in the open, with the entry's sequence
   in the protected clean shot; P3 on reading as T7 and `bl0`'s copy.
2. **Each centre is dimmer than its copies' in all three shots of the box's own ground**: P1 and P2 124 and 116 in chip 2's metal
   shot, 120 and 111 in chip 1's, 107 and 109 in chip 2's stripped shot (T1 174, 156, 127; T11 176, 168, 156); P3 96-111, 95-116,
   104-111 (T7 144-178, 129-154, 133-144). Read as the thin metal's west edge line (x 8632-8633) lying 3-4 px from the centre's
   middle where `bc4`'s lies 8 px off; not shown otherwise. P3's centre is short in chip 2's metal shot (84, 61, 51 on y
   17420-17424 at x 8628, where chip 1 has 116-102 and the stripped shot 110-95).
3. **P1's and P2's bump in chip 1's metal shot** (78-85, lines 7 px apart) lies between the firm ties' (61-70, 6 px) and a field
   gap's (88-92, 11 px); green over red there decides nothing (`bc4` run 8, Ambiguity 6(b)). The clean shot's protected column
   and the copies carry the entry.
4. Which way the poly reaches P3's centre (from the plate across the south band, or from the arm across the west band) is not
   told apart; one net (as at T7).
5. The feet are drawn between their edge lines (18 px; `eof` had 15), the lobe's head 22 px; no transistor's size depends on
   them.
6. **From review round 5, on the foot's join to the gap column.** East of where the flank test's numbers above stop, the
   clean shot has a dip at x 8660-8664 on the box's rows at all three (92, 81, 93 in red at x 8662: `tools/px.py row 16448 8626 8670
   2 metal,metal1,acid1b`, `row 17055 ...`, `row 17418 ...`). It is the bar at the end of the metal's protected margin (trap 2), not
   an edge: both metal shots are plain there at P1 (chip 2 150-168, chip 1 154-164 at x 8660-8664) and P3 (153-177; 125-149). **At
   P2 chip 1's metal shot is dark over x 8651-8664 on the foot's rows** (47-66) and gives no second look; there the join rests on
   the clean shot and on chip 2's two shots, which rise from the metal's edge without a line (metal 57, 93, 132, 157, 168 and
   stripped 77, 99, 122, 141, 152 at x 8656-8664).
7. **P3 in chip 2's stripped shot is green over the whole box under the metal** (x 8637-8654, y 17405-17432: 61/110/93 at
   (8643,17418); P1 has 97/67/57 at (8643,16448)), unlike P1, P2 and `bc4`'s T7 (review round 5). Not a contact: both chip-1
   stripped shots are solid there (189/159/94 fringed, 198/166/106 clean), the metal keeps its width and neither metal shot has a
   ringed bright centre.
8. **Where the poly ends inside each box is not seen.** In the clean shot the centre's east line stands at x 8636-8638 at all
   three (139/135/112, 139/108/85 at P1), and the tab and the head are drawn to x 8632, where red over green falls from 40 (x
   8630) to 17 (x 8632) and 2 (x 8634) and the thin metal's west edge line lies in both metal shots; `bc4` draws `u1`'s tab the
   same 6 px short of that line. One net either way; the reviewer could not tell whether the tab is wider than 16 px either. At
   P3 the south band is as dark over the centre as where it faces field (the reviewer): the poly probably comes in from the arm.

## Ports

As `ports.d/bc3.txt`:

| Net | Where | Dir | Note |
|---|---|---|---|
| `ck_out` | M x 7828-7850, y 17660 | in | the clock's metal from the south (`tl4`) |
| `lp_flag` | P y 17378-17397, x 7760 | in | the light pen flag, on `bl0`'s row |
| `lp_q2` | M x 7874-7890, y 16300 | out | on `bc1`'s metal to the strobe's NAND |
| `eof_w15912` | P y 16077-16094, x 7770 | out | on `eof`'s row to L0 |
| vcc, vss | M x 7470-7520, x 7641-7691, y 16290 | - | `bc1`'s RL2 and RL3 |

## Not done

Nothing undrawn is seen in x 7000-9000, y 16300-18550, and R16 is done here for `eof`'s channels and this file's. **R12 for
`trace/eof.txt` here: 18 `?` items left, in five places** (run 4 read three; "Run 4" has the method). For three of them
`tools/findcell.py` has run (`--min 0.7 --orient 0,m0,180,m180 --layer metal`; outputs in `cache/scratch/bc3/r5_fc_*.txt`, not in
git: about a minute each) and `tools/bc1_hits.py FILE X0 Y0 X1 Y1` lists firm copies:

- **`nor17`'s tie** `?B 8628,17196:8662,17238` (with `?P 8618,17198:8652,17216`, `?D 8640,17186:8660,17234`), under the thin metal
  x 8643: rectangle `8566 17140 8668 17244`; firm copies in `tla` (`--at -5729,-12579`, `-13881`, `-11972`, `-12406`, `-14055`:
  0.94-0.95), `tl3` (`-4688,-12103`, `-12926`) and `tl5` (`-3605,-13924`). **Then the `?M 8643,17199 y17250` over it**, the last
  uncertain stretch of `bc1_dec00_n`'s metal: `eof_w17472` (DISPTMG's third term) depends on it; method `notes/blocks/bc1.md`,
  "Run 8" (`tools/bc1_r12_m.py`), with an uncovered copy from the list above.
- **Its mirror west of the rail**, `?B 8410,17198:8446,17240` (`?P 8424,17214:8456,17237`, `?D 8414,17180:8434,17236`): the same
  search finds it at `--at -158,0,mx=8617` (0.81); in the open.
- **`?B 8424,16562:8458,16594`** (`?P 8428,16556:8453,16590`, `?D 8408,16566:8456,16583`): rectangle `8400 16490 8512 16600`; firm
  copies `bc1`'s 607 px north (`--at 0,-607`: `B` at `trace/bc1.txt` line 153), `eof`'s at `4422,-9609`, `-784,-8393`, `2211,1171`,
  `3100,-9609` (0.93-0.94).
- **`?B 8600,17268:8652,17297`** (`?P 8602,17270:8630,17304`, `?D 8624,17276:8650,17295`, `?D 8634,17290:8650,17324`): rectangle
  `8560 17262 8660 17370`; firm copies `tl3`'s (`--at -4689,-13621`: 0.94), and turned (`my=17316`) `tla`'s, `tl3`'s, `tl5`'s,
  `tc1`'s, `tl2`'s (0.88-0.91); `lc2`'s (`-2670,-8221`) is `?B` itself.
- **The two ties of the cell `eof_sdrv`** (`?D`/`?B` at 7268-7292 and 7294-7315, y 16531-16552; placed twice, +325): no search
  yet; `eof` likens them to `bc1`'s u15960 (`bl1_invb`'s build, firm since `bc1` run 5).

Also left, none of it this file's geometry:

- a dark-outlined box without a poly on the drain of `eof`'s piece `g174`, (8253-8283, 17373-17407), not drawn;
- run 3 did not read: the pads (poly squares under contacts), the insides of buried-contact boxes, what `bl0` draws in the region
  (the gate column under the rail x 7292-7342), and shapes that lie 3 px inside their edge lines (listed in "Run 3", Left as drawn).
- Re-read items that name this region besides R12: R53 (metals drawn through a pad or past a line's end), R35/R41 for the copies
  of `tl1`'s cells, R11 (one contact of `eof`'s), R31 (two transistors).

## Review

**Model note: the survey and this inverter were traced AND reviewed on claude-opus, not
claude-fable-5-2** (the contributor's Fable allowance is exhausted).

Round 1 (full review, 2026-11-18 08:43 +0000, a fresh agent on claude-opus). Checked at 4-5x in the clean and
both metal shots with profiles: the copy of `tl5_inv` on the photo (gate 7635-7775 x
17637-17655 past both edges of the diffusion column x 7650-7707; load plate, buried contact
and output poly in place); the load contact (7490,17620) in the VCC rail and the pull-down
contact (7676,17681) in the VSS rail (not reversed); both rails bright metal from y 16240
to 17610 in both chips (dark bands up to about 22 px are contact rings or edges beneath),
starting on bc1's RL2 (vcc) and RL3 (vss); the output contact (7795,17605) and input
contact (7840,17648) on their poly pads; the two long metals not swapped; the input metal
without a contact between y 16640 and 17660; no metal south of the output contact; the
extraction (0 errors; bc3's nets are `bc3_w17605`, `ck_out`, vcc, vss; no merge with
bc1's metals at x 7795 / 7838, which end at y 15447 / 15830).
No finding changes a drawn connection. One omission, recorded in Not done: a real contact
on the output metal at (7795,17337) is not drawn (an open tap). Not checked: the `?` tab
tie (as in the master), the chip-2 stripped shot, gate edges by profile.

Round 1: no findings in what is drawn; one undrawn tap on the output listed in Not done.

**Rounds 2 and 3 are one full review in two halves** (2026-12-17 11:44 -0600; two fresh agents on Claude Fable 5.2, at commit `737493da`).
Pieces: the gate column, the capacitor, the clock inverter of 2026-11-18 (so this is also its Fable review: R31), the two VCC rails,
and `eof`'s tie of `eof_w16009`'s load made firm.

- **Round 2**, north half (x 7440-7960, y 15560-16790: L0, I1, I2, L1). Told to suspect: the tie boxes at each place, the gap on the track
  x 7882 at y 16580-16630, the thin metal over the output boxes, the stub at (7760,16432), the bent rows y 16337-16407, the L-shaped gate,
  the rail's arms, the end of the metal x 7838, taps left out. Checked at 2.1-7x in four shots with profiles, 23 images: all as drawn.
  The thin metal x 7719-7740 has neither edge line on 6 of 426 rows (at most 2 running), x 7541-7563 on 1 and 5 of 226. Not fully
  checkable: the thin metal's body over the two output boxes (its edge lines carry the reading), the overlap of poly and diffusion
  inside the tie boxes (the copies agree).
- **Round 3**, south half (x 7440-7960, y 16790-17720: I1b, I2b, L2, the clock inverter; the branch x 7900-8180, y 16200-16790; the VCC rails).
  Told to suspect: the tie boxes, the branch's turns, its buried contact and the junction at (8018,16605), the area's blob and residue,
  the gaps on the track x 7882, the thin metal, the stub at (7760,17169), taps left out, the clock inverter's tie. Checked at 4x in
  three shots with profiles, 25 images: all as drawn. The blob (8020,16630) and the residue (8125,16668) are in no other shot: dirt on
  chip 1's clean shot. Two comments of 2026-11-18 were out of date (the clock inverter's metals and tie): corrected, no geometry changed.

Round 3: no findings.

**Round 4** (full review of run 3's batch, 2026-12-26 10:53 +0000; one fresh agent on Claude Fable 5.2, at commit `1789eae5`). Five
re-read pieces: `eof`'s west cluster (`eof_sdrv` x 2), its east cluster north and south of y 17250, the two capacitor gates, and
this file's gates south of y 16290, with the eight resized shapes. Told to suspect: the split column (whether the step is real at
each copy and where, the joins of the lower part, field between plate and column), the plate's new south end at y 17506, the
capacitor box's east end and which line x 8250 is, the link's north edge, the gap diffusions' ends against the tie boxes,
`inv16`'s plate's north line, and what the cuts do not look at (diffusions in gaps beside rails, plates' far ends, poly caps,
5-7 px flags). Checked with 25 images at 2-6x in the metal and stripped shots of chip 2, the clean shot by profile, and the
text tools: the step at L0, L1 and L2 (lines x 7582/7606 down to y 16434, x 7590/7614 from y 16444; the column plain through the
step, `px.py col 7601`; it meets the node, the strip and the tie and ends on the bar at y 16493); the patch x 7587-7624,
y 16630-16662 field; the poly at y 17498-17506 the plate's own, with pink field in the clean shot between it and the pad at
y 17543; the link (tan under the rail's margin on row 16558, pink on rows 16500 and 16596; line y 16544-16546); the gap boxes
(y 16379/16455-16458, y 16986/17063-17065); the plate's line y 16364; no plate runs under a rail; `nor17`'s column separated from
the rail box by field; both copies of `eof_sdrv` (lines within 1 px; box line y 16288 and y 16613-16614; the poly column ends at
x ~7243); the capacitor box's east end x 8266 (`p4_west.png`, 4.7x). Findings, both confirmed by the tracer, both geometry or
record only:

1. **The line at x 8250 on the capacitor box's rows is the gate's east edge, not the island's** (the run's table said the
   island's). North of the box, at y 17940, where no island lies, both metal shots have lines at x 8215-8216 and x 8249-8250
   with orange poly between; the island's edge is the separate line x 8241, in the metal shots only. So the gate
   `P 8216,17930:8243,18005` stood 3 px west of its lines. Confirmed (`wl_edges.py row 17940 8195 8275`: lines x 8215 and
   x 8249-8251 in three shots, poly x 8219-8245). Fixed: the gate is `P 8219,17930:8246,18005`, the comments of piece `cap18` and
   the table above say which line is which (commit 8aa54c5a). Geometry and comment only.
2. **Coverage: 29 channels of `tl1`'s cells placed by `eof` (l15-l18) and 2 of `tl5_inv` were not in the run's "53".** The
   reviewer cut them: all are channels; one flag, the gate rows' bend at x ~8331, about 15 px east of where `tl1`'s cell draws
   it. Confirmed (the paragraph "The channels of placed cells" above, with the run's own cuts). Nothing redrawn: the sizes are the
   masters' (R35(b)); the notes say so, and the handoff carries it.

Could not check: whether field lies between the plate and the lower column (two minima 8 px apart with a dark rise between;
both are n1); L0 and `eof_sdrv`'s copy `ga` by profiles only; the `?` ties, the pads and the boxes' insides, by instruction.

`tools/sameconn.py 1789eae5` with every file: `connections identical`; `tools/t.sh eof sameconn.py 1789eae5`: `connections
identical`; `tools/t.sh bc3 sameconn.py 1789eae5`: `connections identical` (and all three against `d9601de5`, the commit before
the run's fixes).

Round 4 (at 1789eae5): no findings that change a connection.

**Round 5** (full review of run 4's batch, 2026-12-27, recorded 17:19 +0000; one fresh agent on Claude Fable 5.2, at commit
`76504667`). Three re-read pieces: the load ties of `inv16` (P1), `inv17` (P2) and `u6` (P3) in `trace/eof.txt`. Told to suspect:
whether the poly and the diffusion really enter each box (the diffusion's entry read in the clean shot only), the dim centres,
the 7 px spacing and the bump of 78-85 at P1/P2's tab in chip 1's metal shot, the foot's join to the gap column at x 8655-8662,
where each ring is (boxes moved 5-9 px and 20 px west), the tab's width, P3's centre and lobe head, the ground at (8642-8650,
17442-17448), anything else touching P3's box, outlines on a metal's line instead of their own, and whether `bc4`'s copies are
the same build. Checked with 10 images at 6-8x in four shots (overlays of the three, mosaics with `u1`, `u4`, T7 and `bl0`'s
copy, the two units whole) and by profiles and text maps: each box on its ring; the same build as the copies (the west band 11
px in chip 2 at P3, T7 and `bl0`'s); the column's west edge line north of the feet and south of P3's box and absent on the
box's rows, in both metal shots at P1 and P3 and in chip 2's two at P2; strip and foot tan; field at (8642-8650, 17442-17448)
and north of the lobe; nothing else touching P3's box; no other tie candidate round either plate; no contact at any box; both
`sameconn.py` runs and the three equations. Not checkable: poly through a box's band (at P1/P2 the clean shot's north band is
lighter over the centre, 87-142, than over the strip, 58-108; at P3 nothing), `bc4`'s own readings of the copies (taken as
given), whether the tab is wider than 16 px. Four findings, none a connection:

1. The clean shot's dip at x 8660-8664 on the box's rows, east of the notes' flank numbers, is the margin's bar and the notes
   did not say so. Confirmed (`tools/px.py row` on the three centre rows): written into "Run 4", Ambiguity 6.
2. At P2 chip 1's metal shot is dark over the foot's east end and gives no second look. Confirmed (47-66 at x 8651-8664):
   Ambiguity 6.
3. P3 is green over the whole box in chip 2's stripped shot, which the notes did not mention; not a contact. Confirmed
   (`tools/px.py pt 8643,17418 acid,acid1,acid1b`): Ambiguity 7.
4. Geometry: the centre's east line is at x 8636-8638 at all three and the tab and head are drawn to x 8632, inside the box.
   Confirmed as a reading, and left as drawn: where the poly ends inside the box is not seen, and x 8632 is where the clean
   shot's colour turns and the metal's edge line lies (Ambiguity 8).

No geometry changed after the round (the three were evidence and wording, the fourth is recorded). `tools/t.sh bc3 sameconn.py
76504667`: `connections identical`; `.venv/bin/python tools/sameconn.py 76504667`: `connections identical`.

Round 5 (at 76504667): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- Survey, "Centre, x 7850-8150: vertical metal tracks": the tracks step one position east going north
  at y 17250-17350 and again (two positions) at y 16640-16750; the track that is x 8057 at y 17700 is
  `rst_a` (`eof` run 9, piece `isrc4`), and the track x 8098 lies on `rst_a`'s poly row y 17736 from
  x 8096 to 8388 without a contact.

## Corrections (coordinator, from the handoffs of 2026-11-20)

- Inventory, "Vertical metal rails ... x ~8350-8390 and x ~8520-8560 (whole height)": the rail x 8338-8382 steps west to x 8316-8362 at y 17240-17270 and ends at y 17568 (20 px of bare ground to the metal y 17599-17614; `eof`, piece `g174`).
- Inventory, "Right gate group ... a big diffusion area x 8250-8400, y 17450-17620": it is the active area of `eof`'s piece `g174`, x 8258-8368, y 17266-17560, with three gates on it.
- Under the rail x 8686-8732 `eof` draws everything from y 15886 to y 17290 (two copies of `tl1`'s latch in series, two inverters, a NOR); the `findcell` hit `tl5_inv` at (8687,17305) is `eof_w17430`'s inverter, drawn by `eof` run 125.

## Corrections (coordinator, from the handoffs of 2026-11-20, second batch)

- The gate column under the rail x 7292-7342 (bands at y 16866-16884, 16986-17051, 17160-17180, 17290-17310 and on south: `tools/railprof.py 7295 7340 16860 17400`) is in this package's region. Its units at y 16941-17235 are drawn in `trace/bl0.txt` (`bl0` run 2): `bl0_w17085` = NOT(`lpstb_b` AND `res_b`) and `bl0_w17210` = NOT `bl0_w17085`, the light pen strobe passed only while RES is high. The rail is not drawn here (this package draws x 7495 `vcc` and x 7666 `vss`); `bl0` draws its stretch y 16925-17240 and names it `vss` by the orientation of the gates only. `bl0`'s `vcc` ports at (7470-7520, 17020 and 17240) are on this package's rail x 7495.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Survey, "left gate group": the gate column under the rail x 7292-7342, y 16941-17755, is drawn in full in `trace/bl0.txt` (`bl0` runs 2-4; five units; the rail ends at y 17755): the strobe gate `bl0_w17085` and its inverter `bl0_w17210`, `bl0_w17337` = NOT `bl0_w17210`, and the cross-coupled pair `bl0_w17440` / `lp_flag`, the light pen flag. The band y 16866-16884 north of it is drawn by `eof` (the select driver `eof_ga`).
- The gate column east of the supply rail x 7470-7520 takes the flag `lp_flag` on the poly row y 17378-17398 from the pad (7882,17389) (`bl0`'s port (7760,17378-17398)); `rcs_mv` arrives on a poly row east of the pad (6968,16780) (port (7040,16770-16790)). Both units are drawn (2026-12-17: the first is latch L2 above, the second `eof`'s select driver `eof_ga`).
- The pad (7840,17648) of the track x 7840 is on the buffered clock (`tl4` runs 11-12: a branch of the clock's metal from the pad (7641,17908) north, east along y 17824 and north on x 7840): the inverter of that pad is NOT `ck_out`. The track north of the pad (drawn here to y 16640; follower to (7837,16386)) leads to more loads of the clock.

## Corrections (coordinator, from the handoffs of `eof` runs 28-35, 2026-11-21)

- The survey's `findcell` list (`tl1_ua` 0.76 at 8414,16750 (5729,12275), and the copy 607 px above it): both copies are drawn in `trace/eof.txt` (`lat17` at 5729,12276, `lat18` at 5729,11669), with the inverter between them (`dinv17`); with `n338` column A's rail is drawn from y 16015 to y 17560.
- The nest of Ls south of column B ("at least three other nets with pads at about (8640,17862), (8690,17815), (8720,17778)"): the pad (8643,17865) is `eof_w16040`'s (drawn); the pad (8688,17820) is the east end of `h_eq_r1_n`'s poly row y 17821 (seen, not drawn), with a poly south and east to the gate of the twin of `cap18` at about (8730,17970).

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- The poly column x 7962-7983 from the pad (7968,17778) is `clk_w`'s (run 130, piece `c7970`): from the end pad
  (7968,18037) to the pad (7968,17776); the 44 px arm on it is `bl0`'s wire of `rst_ma` (no contact, read again).
  The thin metal north of that pad on x 7970 to the jog (7970,16370) and the metal x 8012 to the pad (8011,15868)
  are `clk_w` too.
- Two units at column B's foot (8500-8860 x 17260-17595) are drawn by `eof` (run 125): `eof_w17430` = NOT
  `eof_w16000` and `eof_w17472` = NOR(`eof_w17430`, `bc1_dec00_n`), DISPTMG's third term.
- Seen, not drawn: a poly column x 7938-7958 in the open from about y 16335, just south of `rst_a`'s end pad
  (7968,16300), down to the box (7932-7975, 16540-16588); whether it starts on that pad's poly was not looked at.
  (2026-12-17: drawn; it is `bc3_w16217`'s branch to the capacitor and does not touch that pad.)
  And the gate column between RL2 and RL3 and east of RL3, x 7520-7900, y 16150-17500 (the "left gate group" of
  Not done): no poly or diffusion of it is drawn by any package (coordinator's view
  `cache/scratch/refresh/h131_bc3_block.png`, 2026-12-10). (2026-12-17: drawn, "The gate column".)
