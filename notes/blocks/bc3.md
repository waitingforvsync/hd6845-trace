# bc3: bottom-centre random logic (x 7000-9000, y 16300-18550)

Trace: `trace/bc3.txt`. Scratch: `cache/scratch/bc3/`. Coordinates are metal-shot pixels.

## Status

2026-12-27 21:00 +0000 (Tom Seddon, run 8, on Claude Fable 5.2). **The region x 7000-9000, y 16300-18550 has nothing undrawn that
can be seen** (run 2, 2026-12-17, Matt Godbolt: views at 0.65x of the whole region with every package's trace outlined, and
`tools/undrawn.py` on x 7440-7960). This file holds the gate column between the rails RL2 (VCC, x 7470-7520) and RL3 (VSS,
x 7641-7691) with its continuation north into `bc1`'s region: the **light pen synchroniser**, three D latches and two pairs of
inverters from the flag `lp_flag` to the strobe of R16's and R17's latches (31 transistors, "The gate column" below), the inverter
that makes its clock `bc3_w17605` = NOT `ck_out` (2 transistors), a capacitor on one node, and the two VCC rails to the supply
plane. No uncertain item except the cell `tl5_inv`'s own tie items, which lie under a firm tie. The rest of the region is in
`trace/eof.txt` and `trace/bl0.txt`. The re-reads done for the region, none of which changed a connection: R16 for `eof`'s
channels and this file's (run 3); R12 for `trace/eof.txt`'s 27 `?` items, all drawn firm (runs 4 to 6); R11, the four contacts
`tools/padjoin.py` lists here, and R53, every drawn metal of 40 px or less (run 7); **R35 (run 8): the eight load ties of the four
copies of `tl1`'s latch cells that `trace/eof.txt` places under the rails x 8338-8382 and x 8686-8732 (l15 to l18; l15 and half
of l18 lie north of y 16300), read at their own places and drawn firm: the eight latch equations are FIRM** ("Run 8" below).
Reviewed: rounds 2 and 3 (run 2), round 4 (run 3), round 5 (run 4), round 6 (run 5), round 7 (run 6), round 8 (run 7),
round 9 (run 8).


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

## Run 5 (2026-12-27): R12 for four more load ties and the last `?M` of `bc1_dec00_n`'s thin metal (drawn firm)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 17:48 +0000. Re-read item R12 for `trace/eof.txt` in this region: 14 more of its `?`
items, in four places, each read at its own place against firm copies of its build (`tools/findcell.py`'s hits of run 4,
`tools/bc1_hits.py`) and corrected in `trace/eof.txt` as a named fix. No transistor and no net changed: `tools/t.sh bc3 sameconn.py
c03f0316` and `.venv/bin/python tools/sameconn.py c03f0316` both end `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings). `tools/unsure.py --equations`, main against the branch: 1,486 of 1,648 firm (was 1,481), 47 INPUT?, 386 uncertain
items (was 400), 34 nets joined only through uncertain items (was 35). Firm now: `eof_w17168` = NOR(`bc1_dec10_n`, `eof_w16693`)
(`nor17`), `eof_w17338` = NOR(`bc1_dec01_n`, `eof_w17124`) (its mirror), `eof_w16737` = NOT `eof_w16215`, `eof_w17430` = NOT
`eof_w16000` (`u5`), and `eof_w17472` = NOR(`bc1_dec00_n`, `eof_w17430`) (`u6`: its input's wire, the thin metal).

| Piece | As drawn now (`trace/eof.txt`) | Was | Firm copies of the build, as `tools/bc1_r12.py --at` takes them from ours |
|---|---|---|---|
| A, `nor17`'s tie, under the thin metal x 8637-8650 | tab `P 8620,17216:8656,17234`, tail `D 8642,17186:8659,17236`, `B 8632,17204:8664,17238` | `?P 8618,17198:8652,17216` (on the rows above the centre), `?D 8640,17186:8660,17234`, `?B 8628,17196:8662,17238` | under a thin metal at the same place: `tl3_enor` e5 `-4688,-12103` (e3 `-4688,-12930`), `tl5`'s `-3605,-13924`, `tla`'s `-5729,-12579`; with no metal: `lc1`'s `-3755,-9869`, `bc4`'s `1128,-44` |
| A, the metal over it | `M 8643,17199 y17250 w=14` | `?M` | the same six (`tools/bc3_r12_m.py`) |
| B, its mirror west of the rail gap, in the open | `P 8420,17217:8456,17234`, `D 8418,17180:8434,17237`, `B 8409,17205:8442,17241` | `?P 8424,17214:8456,17237`, `?D 8414,17180:8434,17236`, `?B 8410,17198:8446,17240` | itself `-161,0,mx=8617` from A (by the centre; `findcell` -158); in the open `lc1`'s and `bc4`'s above |
| C, the tie of `eof_w16737`'s load, in the open | stem `P 8428,16556:8455,16585`, foot `D 8408,16571:8450,16584`, `B 8424,16562:8462,16595` | `?P 8428,16556:8453,16590`, `?D 8408,16566:8456,16583`, `?B 8424,16562:8458,16594` | in the open, none under a metal: `bc1`'s `0,-607` (`trace/bc1.txt`, "stem of the load gate"), `eof`'s `4422,-9609`, `-784,-8393`, `2211,1171`, `3100,-9609` |
| D, `u5`'s tie, beside the thin metal | tab `P 8607,17278:8622,17304`, tail `D 8635,17277:8652,17324`, arm `D 8608,17278:8639,17289`, `B 8598,17268:8627,17299` | `?P 8602,17270:8630,17304`, `?D 8624,17276:8650,17295`, `?D 8634,17290:8650,17324`, `?B 8600,17268:8652,17297` (a box over the tail) | `tl3`'s `-4689,-13621` (the thin metal at the same place; `trace/tl3.txt` lines 868-881); turned: `tla`'s `-4688,-13214,my=17316`, `tl3`'s `-4688,-12088,my=17316`, `tl5`'s `-3605,-12478,my=17316` |

Views: `cache/scratch/bc3/r6/a_q.png`, `b_q.png`, `c_q.png`, `d_q.png` (5.5x, four shots, before), `a_mos_m.png`, `a_mos_c.png` (A and four
copies), `a_ov.png` to `d_ov.png` (6.5x overlays). Numbers are red, 3x3 means, unless three are given; "chip 2" and "chip 1" alone
mean the two metal shots.

### A: `nor17`'s tie (centre x 8644-8655, y 17218-17231)

- **The clean shot under the metal, cell for cell as e5's and `tl5`'s** (`tools/bc4_cmp.py acid1b r 8611 8668 3 17186 17244 2 --at 0,0 --at
  -4688,-12103 --at -3605,-13924`). Down x 8647, y 17186 on in steps of 2: ours 198, 200, 204, 205, 202, 200, 197, 193, 182, 162, 159,
  172, 181, 165, 131, 131, 171, 200, 210, 214, 208, 200, 177, 128, 70, 49; e5 199, 199, 199, 198, 194, 188, 183, 183, 183, 173, 152,
  131, 142, 152, 135, 113, 128, 161, 182, 188, 186, 183, 178, 156, 110, 65; `tl5` 201, 195, 185, 181, 185, 186, 186, 182, 172, 158,
  149, 157, 166, 151, 126, 136, 172, 193, 200, 200, 194, 186, 162, 106, 56, 45: the tail, a shallow dip, a sliver, one line, the
  centre, the south outline (`tl3`'s words for e3 and e5, `trace/tl3.txt` lines 410-417).
- **At 1 px** (`tools/bc1_r12.py acid1b,metal,metal1 col 8650 17196 17244 1 --at 0,0:ours`, `row 17224 8616 8670 1`, `col 8630 17200 17244
  1`). Down x 8650 in the clean shot: the tail 195-199 to y 17201, the dip 168-172 (y 17204-17206), the sliver 184-195 (y 17208-17212),
  the line 128-131 (y 17215-17216), the centre 196-210 (y 17220-17229), the south outline 54-59 (y 17235-17237). Along y 17224: the bar
  at the margin's edge 111-112 (x 8624-8625), the tab 164-174 (x 8628-8630), a dip 126-128 (x 8633-8634), a sliver 145-146 (x
  8636-8637), the line 90-93 (x 8640-8641), the centre 193-214 (x 8645-8653), the east line 43-50 (x 8659-8666): poly, light dip,
  sliver, heavy line, interior, the sequence of a firm entry under a thin metal (run 4, P1; `bc4`'s T2). The copies on that row (`row
  17224 8604 8672 2`, the five `--at`): e5 189, 132, 144-147, 81, 171-203; `tl5` 183, 141, 162, 90, 187-210; `tla` 178, 134, 158, 87, 194-204.
- **The diffusion's entry.** The tail's two edge lines (x 8638-8641: 79-99 on y 17198-17202; x 8659-8662: 33-70) run on down as the
  ring's two sides (67-90 and 37-52 on the centre's rows, y 17218-17230); across the tail at the box's north there is only the dip (159-172 on x
  8647-8650) and the one line (128-140), against 49-77 for the south outline, which faces field.
- **The tab is on the centre's rows, not above them** (`eof` had drawn it on y 17198-17216). Down x 8630 the clean shot is red over
  green by 20-41 on y 17217-17233 (red 134-188) and green over red by 4-29 on y 17200-17213; the tab's two edge lines stand at y
  17214 and y 17238 in chip 2 (27, 37) and at y 17210 and y 17235 in chip 1 (49, 59).
- **Classes** (`tools/bc3_cls.py acid1b centre=8646,8653,17220,17228 tab=8628,8631,17219,17228 mid=8634,8638,17219,17228
  tail=8646,8653,17188,17200 sliver=8646,8653,17209,17211 above=8628,8636,17199,17209 south=8642,8652,17242,17246` and the five `--at`):
  centre 204/180/121 (red over green by 23: a box's interior; copies 192-202/154-170/116-125), tab 176/131/93 (by 45, green over blue
  by 37: poly; copies 164-180/120-130/87-99), tail 198/173/126 (25: tan), sliver 188/156/107, the ground above the tab between plate
  and tail 138/144/93 (green: no poly; copies 138-148/117-146/84-100), south of the box under the metal 151/100/97 (51, green equal to
  blue within 4: pink field; `tl5` 154/103/93, `tla` 149/97/92).
- **In the metal shots and chip 2's stripped shot at the five places** (`tools/bc1_r12.py acid1b,metal,metal1,acid col 8650 17186 17244 2`
  and `row 17224 8604 8672 2` with `--at 0,0:ours --at -4688,-12103:e5 --at -4688,-12926:e3 --at -3605,-13924:tl5 --at -5729,-12579:tla`):
  the north band 24-36 at y 17210-17212 in both (copies 23-48), the centre 110-159 and 147-176 (chip 2, chip 1), the south line.

### A: the thin metal over the box (y 17199-17250)

The box is wider than the metal on the east: the metal's east edge line (x 8654 on plain stretches) lies inside the centre (x
8644-8655), and its west line (x 8633) on the ring's outer west line. So `tools/eof_edgepair.py` cannot show the lines as the
metal's own on the centre's rows (`tools/t.sh bc3 bc3_r12_m.py --own`: a line of the metal's own on 32 and 37 of 60 rows in chip 2
and chip 1, on 39 in either; the longest run without one, 16 rows, is y 17218-17233, where the west line found is at the ring's
place and east of the centre the ground is dark as far as the ring, 47-60 right across x 8654-8662 in chip 2, so no east line is
found). What
shows the metal there, as at V's box in `bc1` (`notes/blocks/bc1.md`, "Run 8"):

- **The metal's east edge cuts the bright centre short** (`tools/t.sh bc3 bc3_r12_m.py --cut`: per row, where the centre's
  brightness falls half way to the darkest sample east of it). On the centre's rows y 17219-17231: chip 2 ours x 8650.3-8651.7, the
  three covered copies 8650.7-8652.1, `lc1`'s 8654.6-8654.9, `bc4`'s 8655.7-8656.5; chip 1 ours 8651.0-8651.6, covered 8650.8-8651.6,
  `lc1`'s 8655.3-8656.0, `bc4`'s 8655.4-8656.1. The same edge on the plain rows of the metal: 8650.9-8651.4 and 8650.7-8650.9 north
  of the box (y 17195-17203, over the tail, which is as wide as the centre: the uncovered copies have 8655.2-8655.3 and
  8654.2-8655.0 there), 8649.5-8650.0 and 8649.8-8650.5 south of it (y 17247-17253). The centre's width between its half heights in
  chip 1 does not depend on registration: 5.8-6.6 px at ours, 5.7-6.8 at the covered copies, 9.3-10.4 at the uncovered two.
- **The centre's east part is dark under the edge line** (`tools/bc3_cls.py metal,metal1,acid1b,acid,acid1 centre=8645,8650,17220,17229
  ctrE=8652,8656,17220,17229` and the six `--at`): x 8652-8656 reads 67/54/23 and 81/40/19 at ours (covered 63-70 and 76-92 in red),
  102/107/60, 126/119/63 and 122/107/52, 137/116/55 at the uncovered two.
- **Chip 1's clean shot is protected over the centre**: 204/171/109 at ours and 181-193/158-164/107-115 at the covered copies, dark
  at the uncovered two (90/65/46, 67/59/38).
- **The margin's lines in chip 1's fringed stripped shot** (`tools/t.sh bc3 bc3_r12_m.py --xw 8629 --xe 8658 --layers acid1 --win 1`;
  `--at lc1`, `--at e5`): at ours both lines on 30 of 60 rows, the west one on 48, the east one on 42, neither on none; at `lc1`'s
  uncovered copy the west on 4, the east on 13, neither on 43; at `bc4`'s (`--at bc4`) the west on none, the east on 24; at e5 the
  west on 44, the east on 20. **Only the west line discriminates** (48 against 4 and 0): the east one is found at the uncovered
  copies too and is not the metal's own (review round 6).
- **The lines on the stretch as a whole** (`tools/t.sh bc3 bc3_r12_m.py`): chip 2 both on 30 rows, one on 28, neither on 2; chip 1 both
  on 17, one on 42, neither on 1; spacing 22 px in both (21-26, 20-23): not a pad's.
- **No contact.** `tools/eof_greenw.py 8633 8654 17199 17250` finds one green patch of 24 px2 (x 8636-8641, y 17234-17239, 100/120/102
  at its greenest), at the ring's south-west corner, where the three covered copies have the same (72-89/83-97/75-91; ours 89/98/88 over the patch) and both
  fringed shots are solid (86/59/55, 64/52/48); the metal's own end pad passes the test (`8633 8654 17535 17585`: 116 px2, 12 wide, red
  minus green -32). The centre is cream in the clean shot (red over green by 32) and solid in chip 1's fringed shot (192/164/84).

### B: the mirror of A in the open (centre x 8421-8429, y 17219-17232; own coordinates)

- **Value for value as `lc1`'s and `bc4`'s copies in the open, in three shots** (`tools/bc1_r12.py metal,metal1,acid row 17224 8606 8672 2
  --at -158,0,mx=8617:B --at -3755,-9869:lc1 --at 1128,-44:bc4`, `col 8650 17186 17246 2`, `col 8630 17196 17246 2`; B's features stand
  3 px east of where that offset puts them). Down the tail and the centre in chip 2: the tail 163-168, the north band 25 (y 17212;
  30, 38), the centre 121-149 (138-146, 138-170), the south line 60 (74, 75). Down the tab: the ground above it 69-102 (112-126,
  99-141), a line 63 (48, 43), the tab 117-159 (88-123, 67-132), a line 61-64.
- **At 1 px in its own coordinates** (`tools/bc1_r12.py metal,metal1,acid row 17224 8404 8452 1 --at 0,0:r`, `col 8444 17198 17246 1`, `col
  8426 ...`, and rows 17196, 17204, 17212, 17232 in steps of 2). Along y 17224 in chip 2: the west ring 56-58 (x 8413-8416; half
  heights x 8409.0 and 8419.9), the centre 136-150 (x 8422-8427), the band 53-63 (x 8433-8438; half heights x 8430.9 and 8441.5), the
  tab 112-166 from x 8442 into the plate **with no line at the plate's edge** (164-166 at x 8448-8450), where on y 17204 that edge
  line stands (85 at x 8448) with the ground cell west of it (114-144 on x 8438-8444; 144/134/74). Chip 1: 53-65, 134-140, 41-49,
  138-153. Between tab and centre there is ONE band with one floor (chip 2 53 at x 8435, chip 1 41-49 flat on x 8433-8438), not two
  lines with ground between. Its width between half heights, read off that row, is 11.6 px in chip 2 (x 8430.3-8441.9) and 12.3 in
  chip 1 (x 8429.6-8441.9); the ring's field-facing west side has 10.9 (x 8409.0-8419.9) and 13.7 (x 8407.5-8421.2). The same band;
  width alone does not make the join (trap 46).
- **The band's tint in chip 1's metal shot** (`tools/bc4_hue.py row 17226 8428 8452 metal1`): green over red 0.60-0.72 on the dark
  band (x 8431-8440, red 39-61) and 0.49-0.70 on the tab (x 8441-8452); 0.8 and more only on the centre's own slope (x 8428-8429).
  The control is the ground cell on the rows above (`tools/bc1_r12.py metal1,metal row 17204 8618 8652 2 --ch gr --at -161,0,mx=8617:B
  --at -3755,-9869:lc1 --at 1128,-44:bc4`): 0.96-1.01 at B, 0.97-1.04 at `lc1`'s, 0.89-0.96 at `bc4`'s; the band at those two (`row
  17226 ...`) 0.54-0.65 and 0.61-0.73. What it shows is no ground of that tint between tab and centre; a gap of under about 5 px
  between two lines would not show by it (the tail's own edge line beside the ground cell reads 0.60-0.73). **And the band's own
  tint does not separate an entry from a ring line** (review round 6): the ring's field-facing west side reads 0.47-0.68 on the
  same row (`tools/bc4_hue.py row 17226 8406 8422 metal1`, x 8410-8419). The join rests on the absent plate edge line, the single
  band and the copies.
- **The tail** has its two edge lines at x 8414-8416 and x 8434-8438 on y 17196 and y 17204 (60-68, 56-82 in chip 2), plain 116-166
  between, and they run on as the ring's west line and the band. The north band across the tail (10-11 px, 25 at its deepest) is
  the ring's, as heavy at every copy.
- Chip 2's stripped shot has the band on the tab's side lighter (80-97 on x 8433-8440) than the ring's west side (48-52): trap
  24's sign of the side the poly comes from; the two copies do not show it as plainly (68-97 against 58-80).
- Chip 1's clean shot is inverted over this group (bright bands where the others have outlines, a dark centre: trap 28) and is
  not used.

### C: the tie of `eof_w16737`'s load (centre x 8438-8449, y 16574-16583)

- **Cut for cut as five firm copies in the open, in three shots; not value for value** (`tools/bc1_r12.py metal,metal1,acid row 16578 8394 8470 2 --at 0,0:C
  --at 0,-607:bc1 --at 4422,-9609:e1 --at -784,-8393:e2 --at 2211,1171:e3 --at 3100,-9609:e4`, `col 8441 16544 16604 2`). Along y 16578 in
  chip 2: the foot 149-169 (copies 149-184), the west band 52 (66-78), the centre 170 at its peak (170-179), the east ring 55-58 (44-63).
  Down x 8441: the plate 159-167 (151-176), the north band 42-46 (38-62), the centre 154-167 (150-179), the south ring 71-78 (71-96).
  Chip 1 and the stripped shot the same way (west band 39 and 51; copies 40-62 and 61-79). **The west band is deeper at C than at
  every copy in chip 2's two shots** (review round 6; `row 16578 8422 8438 1` at the six): metal 50-52 at its floor against 65-83;
  stripped 48-52 (x 8432-8434) against 61-81, and without the lighter stripe that four copies have inside the band (64-70 on x
  8426-8430 at C; 85-90 at `bc1`'s and e3's, 105-116 at e1's and e4's). Chip 1 has C as `bc1`'s and e3's (39-47; 47-57, 40-49).
- **At 1 px** (`row 16578 8418 8466 1`, `col 8441 16554 16600 1`, `col 8408 16556 16600 1`, `--at 0,0:r`). Chip 2: the foot plain to x 8420,
  the west band 50-52 (x 8428-8430; half heights x 8423.6 and 8436.1), the centre x 8438-8449, the east ring 54-55 (x 8457-8458; x
  8451.1 and 8461.5); the plate 160-165, the north band 41-46 (y 16564-16570; y 16560.9 and 16573.5), the centre y 16574-16583, the
  south ring 71-78 (y 16586-16593, to y 16595.7).
- **The foot's south edge line runs on as the ring's**: down x 8408 the foot is plain (142-168) from y 16556 to y 16579 and its edge
  line stands at y 16585-16587 in all three (40, 37, 36), where the ring's south line begins (y 16586).
- **The stem's entry in chip 1's metal shot, line for line as `bc1`'s** (`tools/bc4_hue.py col 8441 16552 16576 metal1`; `col 8441 15945
  15969 metal1`): the plate 172-185, a line 81 (y 16561), a bump 85 (y 16563), green over red by 1.13-1.37 on y 16565-16567, a line 30
  (y 16568); `bc1`'s 155-172, 61 (y 15955), 76, 1.07-1.42, 35 (y 15961). That stripe is greener than open ground by B's own measure
  (0.96-1.01 there): its tint does not show poly, at C or at `bc1`'s (review round 6).

### D: `u5`'s tie (centre x 8610-8621, y 17280-17288, in the open; floor x 8626-8632 and tail x 8635-8652 under the metal)

- **The tail opens west onto the floor on the box's rows, in the protected clean shot** (`tools/bc4_cmp.py acid1b r 8612 8660 2 17264
  17306 2 --at 0,0 --at -4689,-13621`). On y 17280-17288: the floor 168-205 (x 8626-8628), a dip 143-147 (x 8634), the tail 204-217 (x
  8640-8644); on y 17294-17298 the tail's west edge line 39-64 right across x 8622-8632. `tl3`'s copy (its rows 3659-3665): the floor
  148-188 (x 8628-8630), the dip 147-158, the tail 192-208; south of the box (rows 3671-3675) 30-80. Down the tail (`tools/bc1_r12.py acid1b col 8644 17260 17326 2`, the five
  `--at`): pink field 186-191 to y 17266, the end line 96-105 (y 17272-17274; `tl3`'s 95-98), tan 198-210 from y 17280 to the strip.
- **The box in the open as `tl3`'s** (`tools/bc1_r12.py metal,metal1,acid,acid1b row 17283 8592 8662 2 --at 0,0:D --at -4689,-13621:T3 --at
  -4688,-13214,my=17316:tlaT --at -4688,-12088,my=17316:tl3T --at -3605,-12478,my=17316:tl5T`, `col 8615 17260 17312 2`). Along y 17283
  in chip 2: the west ring 49-52 (`tl3`'s 64-70), the centre 141-152 (159-167), the band east of it 50-59 (49-58), the metal 181-194
  (188-203). Chip 1 at 1 px (`row 17283 8594 8640 1 --at 0,0:r`): the centre 135-154 (x 8614-8619), a line 48-52 (x 8624-8626), the
  floor 61-66 (x 8627-8629), the metal's west edge line 49 (x 8632), the metal; `tl3`'s (`tools/bc4_cmp.py metal1 r 8612 8640 2 17272
  17300 2 --at 0,0 --at -4689,-13621`) 38-50 (x 8626), 45-60, the metal.
- **The tab comes up through one band** (down x 8615): chip 2 the centre 137-166, a line 49 (y 17294), a bump 79 (y 17298-17300),
  the plate from y 17303; `tl3`'s 50, 91, 59, the plate. Chip 1 one band 36-48 (y 17290-17296; `tl3`'s 51-57). Stripped shot 93, 105,
  81 (`tl3`'s 73, 107, 74). Along the band (`row 17296 8594 8640 2 --at 0,0:b96`): the ring's lines at x 8602-8604 (38-41) and x
  8626-8628 (31-32), 62-72 between.
- Not drawn: `tl3`'s small piece at the tab's north-west corner (its `P 3911,3647:3923,3660`). At ours (8603,17273) reads 75/45/20 in
  chip 2 and 55/45/36 in chip 1, not orange in chip 1 (`tl3`'s 92/55/41, 89/45/36); it would be the tab's own net.

### Ambiguities (run 5)

1. **Not seen at any of the four: poly through a box's own band** (as run 4's Ambiguity 1). A and D stand on reading as the firm
   copies under the same thin metal, with the entry's sequence in the protected clean shot; B on the plate running on as the tab
   with no edge line, the single band and the copies in the open. **At C neither entry is shown at its own place** (review round
   6): the stem and the foot both rest on the five copies being one build with it (mosaics; the cuts above) and on field south and
   east of the box.
2. **D: the diffusion through the one line between the floor and the centre** (x 8623-8626) is not seen: the line lies 3-4 px
   outside the metal's margin. Chip 1's metal shot has one line there (48-52) and the floor's bump beyond it, as `tl3`'s copy;
   chip 2's has one flat band (50-59, x 8626-8632). The clean shot at ours rises from the dark centre to the floor without a line
   (116-122, 158-166, 197-205 on x 8622-8626), where `tl3`'s has one (116-127 at x 8624-8626): at ours the margin begins about 4
   px further west. What is seen is the tail opening onto the floor; the floor onto the centre rests on the copy.
3. **A: chip 2's stripped shot is neutral over the centre** (124/129/64, where e5 has 185/161/114, `tla` 183/153/115, `tl5` 128/83/70
   and the uncovered two 153/130/86, 148/131/81), as it was over P3 in run 4 (its Ambiguity 7). Not a hole: both of chip 1's
   stripped shots are solid there and the metal keeps its width.
4. **A: the rows of the box's north bar (y 17207-17215) and south bar (y 17235-17243) show no centre** and so no cut: 10 rows each.
   On the south bar chip 2 has the metal's body half-bright (peaks 74-115 with its east edge at x 8649.8-8650.6, where the
   uncovered copies are flat, 51-65); chip 1 is dark there (34-62). A break of the metal inside the north bar is not excluded by
   these tests (trap 27 (b)). The west margin line of chip 1's fringed shot stands on y 17207-17210 and y 17215 and NOT on y
   17211-17214, which carry the east line only (corrected by review round 6: this said "both or the west one on y 17207-17215").
5. **C: the stem's two lines in chip 1's metal shot are 7 px apart with a bump of 85 between**, between the firm ties' of `bc4` (6
   px, 61-70) and its certain field gap's (11 px, 88-92), as P1's and P2's in run 4; `bc1`'s firm copy has 6 px and 76. The copies
   carry it; and C's west band is deeper than any copy's in chip 2 (the first bullet of C), which no copy explains.
6. Where the poly ends inside each box is not seen; the tabs are drawn to the centre's far end. One net either way.
7. The tails and the foot are drawn between their edge lines (16-17 px; 13 for the foot); no transistor's size depends on them.

## Run 6 (2026-12-27): R12 for the two ties of the cell `eof_sdrv` (one buried-contact box; drawn firm)

Tom Seddon's session, Claude Fable 5.2, 2026-12-27 18:50 +0000. Re-read item R12, the last four `?` items of `trace/eof.txt` in
the region: the two ties at the exit of the cell `eof_sdrv` (`eof` run 42; the cell is placed twice, `gb` at 0,0 and `ga` 325 px
south: eight items in all). The geometry is in `trace/eof.txt`, in the cell. No transistor and no net changed: `tools/t.sh bc3
sameconn.py e4fa6f88` and `.venv/bin/python tools/sameconn.py e4fa6f88` both end `connections identical` (2580 nets, 5421
transistors, 0 errors, 0 warnings). `tools/unsure.py --equations`: 1,488 of 1,648 firm (was 1,486), 47 INPUT?, 378 uncertain
items (was 386). Firm now (were DEPENDS): **`eof_gb` = NOT `eof_ga`** and **`eof_ga` = NOT `rcs_mv`**, the two units' outputs, the
gate lines of the address strap (`eof_strap_s#`). Numbers are red, 0-255, unless three are given; "clean" is chip 1's clean
shot; `ga`'s numbers follow `gb`'s after a semicolon. Views: `cache/scratch/bc3/r6_x1.png`, `r6_x2.png` (5x, four shots, the
two placings), `r6_x3.png` (9x), `r6_u1.png` (the unit), `r6_c1.png` (9x, `u15960`'s firm exit box), `r6_ov1.png`, `r6_ov2.png`
(7x, the overlays). The survey with every command is `cache/scratch/bc3/survey-run6.md`.

**What was there and what is drawn.** `eof` had a tongue of the node's strip (`D 7288,16518:7298,16552`), the output row's end
with a frame (`P 7225,16531:7270,16551`, `P 7266,16528:7284,16561`), and two ties drawn uncertain: the row to the tongue (`?D
7270,16533:7292,16549`, `?B 7268,16531:7286,16551`) and the load plate's west end to the tongue (`?D 7294,16535:7313,16549`, `?B
7301,16532:7315,16552`). Now: `P 7225,16531:7310,16551` (the row, on east through the box into the plate, which begins at x
7303), `D 7284,16518:7298,16550` (the tongue), `B 7266,16522:7306,16561` (the box, to its frame) and `P 7292,16560:7310,16567` (the
plate's poly on west along the box's south side: review round 7, item 2 below). One poly through one buried
contact, as `eof`'s review round 50 had proposed from the faint line across the tongue. Row, plate and node were one net through
the two uncertain ties and are one net now.

**No copy of the build is known.** `tools/findcell.py 7256 16512 7326 16572 --min 0.6 --orient 0,m0,180,m180 --layer acid1b`: the
other placing 0.95, then 0.70 (`bl1_invb`'s two ties, mirrored) and 0.67 (`u15960`'s and `u16175`'s ties, mirrored): other
builds. The exit box alone (`7258 16516 7300 16566 --min 0.75`, the same orientations and shot): the other placing 0.91, then
0.76-0.77 at scattered places of other shapes. Run 5's search in the metal shot found the same. So each side is read at its own place, at both placings, against
controls read by the same command.

**Along the row** (y 16538-16546; `tools/bc4_patch.py row LAYER 7256 7328 16538 16546`, and `16863 16871` for `ga`), west to east:
the row's poly to x 7265 (chip 2's metal shot 168/119/61, orange); a light line x 7266-7270 (83; 89); a cell x 7271-7275 (124-126;
131-132); one heavy line x 7276-7283 (45-50; 47); the box's centre x 7284-7298; a band x 7299-7306; the plate's west end over
field x 7307-7316; the active's edge line x 7317-7322; the plate over its channel. The ground rail's west edge line lies on x
7290-7300 in both metal shots, so those show the centre only on x 7283-7289 (140-141/112-119/60-69, plain); the clean shot is
protected from x 7289 east (the centre 186/169/117, tan; the band 61/37/39; the plate's end 225/163/111, cream) and open west of
it, where it is not used.

1. **The tongue enters a box, as the node band enters the firm ties under this rail.** Down the tongue in the protected clean shot
   (`tools/bc1_r12.py acid1b col 7293 16506 16540 2 --at 0,0:gb --at 0,325:ga`): the strip 179-194, a saddle 149 (y 16520), a tan
   stripe 173-175, a saddle 117 (y 16530), the centre 176-196; `ga` 176-185, 145, 174-177, 121, 179-198. The same command at the
   ties `bc1` run 5 drew firm (`col 7350 15972 16006 2 --at 0,0:u15960 --at 0,217:u16175 --at -1278,282:bl1B --at
   -1278,499:bl1C`): band 172-182, saddle 151, stripe 163, saddle 125, centre 181-188; 147, 164, 126, 185-189; 149, 172, 134,
   175-181; 138, 179, 127, 183-192. A bare tongue has no line across it (`u15960`'s, `notes/blocks/bc1.md`, "Piece C"). The
   second saddle lies at the level of the row's and the plate's north edges.
2. **The centre's south side is a box's ring with the plate's poly beyond it** (corrected after review round 7: this said the
   ring faces field). `tools/tr1_band.py col 7293 16544 16568 --half 2 --layers acid1b --offsets "0,0 0,325"`: 9.1 px at half
   depth with two minima (68 and 60, y 16556 and 16559); 8.9 px (80, 74). A plain diffusion edge facing field under the same
   rail, the supply strip's west edge (`row 16583 7304 7330 --half 3`): 7.2; 7.6 px, one minimum. South of the ring lies **a
   strip of poly, y 16562-16566, that runs west from the plate's west end** (found by the reviewer): along y 16564 in the clean
   shot (`tools/bc1_r12.py acid1b row 16564 7274 7322 2 --at 0,0:gb --at 0,325:ga --ch rgb`) 171-193/110-127/85-96 on x 7292-7296,
   201-210/136-144/103-111 on x 7298-7304, the plate's end 210/146/97 at x 7310, with no line where the band x 7299-7306 would
   cross; `ga` 171-197/126-140/95-110 from x 7284 to x 7304. It is brighter than the line north of it (75-88 on y 16554-16560) and
   than the pink field south of it (165-177/87-104/80-116 from y 16568, green not over blue: `col 7296 16548 16576 2`, `col 7302`).
   Both metal shots have the plate's south edge line under the rail's edge there (`tools/bc1_r12.py metal,metal1 col 7306 16552
   16578 2`: lowest 36; 64 and 88; 62 on y 16566-16570). West of x 7289 the clean shot is in the open and the strip's west end is
   not placed (x 7277-7292; `ga`'s reaches x 7283). So the plate's poly lies along two sides of the box.
3. **East, the plate: one band, and the plate's poly on both sides of the box's corner.** `tools/tr1_band.py row 16542 7292 7312
   --half 4 --layers acid1b`: the centre 196, the floor 59, the plate's end 225, 9.2 px at half depth; `ga` 198, 67, 220, 9.6 px
   (two minima 4 px apart, 67 and 70, with 73 between). The floor is flat (59-61 on x 7301-7304; `ga` 66-72 on x 7301-7305) and the
   cream begins at once (140, 179, 205 on x 7307-7309; `tools/bc4_patch.py row acid1b 7262 7328 16538 16546`). The firm poly
   entries of the four ties of item 1, from the centre to the plate (`col 7349 16002 16030 --half 2`, the four offsets), read
   11.6, 11.2, 11.1, 9.8 px; a single edge under one poly, the active's edge under the plate (`row 16542 7311 7327 --half 4`),
   5.6; 5.6 px. **The width does not by itself exclude a gap** (review round 7): the node's strip and the plate's north edge,
   which the trace draws 7 px apart, read 8.7-9.9 px by the same measure (`tools/tr1_band.py col 7311 16514 16538 --half 1
   --layers acid1b`, and x 7308, 7314, both placings), and the ring of item 2 does not face field. What carries the east side:
   the band is not the plate's end, since the plate's poly runs on past it along the box's south side (item 2), as the plate of
   `u15960`'s load runs round its tie box as an L; and the line across the tongue (item 1) lies at the level of the plate's and
   the row's north edges. A free end of this poly looks otherwise: the plate's south edge at its west end has no dark line and pink at once
   (`tools/bc1_r12.py acid1b col 7311 16556 16578 2 --ch rgb`: 218-224 in red to y 16562, then 210/145/97, 182/117/88, 158/99/89
   and pink, 156/109/107, 164/121/117; `ga` falls the same way, 208/149/106, 184/124/88, 151/101/64, and runs into open colours
   from y 16570, 155/145/81, so pink is seen at `gb` only).
4. **West, the row: the line the poly crosses is lighter and narrower than the poly's own edge.** `tools/tr1_band.py row 16542
   7257 7274 --half 4 --layers metal,metal1,acid --offsets "0,0 0,325"`: the line x 7266-7270 is 5.5; 4.1 px at half depth in
   chip 2's metal shot (lowest 84; 90), 4.7; 4.7 in chip 1's (76; 73), 4.5; 4.5 in chip 2's stripped shot (82; 91). The row's own
   free edge, its south edge 20 px west (`col 7250 16541 16566 --half 3`): 7.7; 7.9 px (61; 51), 11.0; 10.5 (64; 64), 8.3; 7.1 (49;
   58). So the line at x 7266-7270 is not the row's end: there is poly on both sides of it.
5. **The cell x 7271-7275 is closed at both ends** (`tools/bc1_r12.py metal col 7273 16514 16572 2`, and `metal1`, `acid`): the
   dark band north of it (35-48 on y 16522-16526), the cell 116-135 on y 16532-16548 (`ga` 110-132), a line south of it as dark as the walls
   (45-60 on y 16554-16560; `ga` 50-65), ground after it (84-124 from y 16562). The same south line runs on east under the
   centre (item 2) to the band: the frame's bottom, y 16552-16561. A gap of field between the row's end and the tongue would be
   open to the field south of the row.
6. **The heavy line between the cell and the centre is single** (`tools/tr1_band.py row 16542 7272 7287 --half 4`, three shots):
   6.1; 6.3 px (46; 47), 7.3; 7.4 (47; 50), 7.0; 7.0 (63; 69). The centre's ring where it faces field, on the columns the metal
   shots see (`col 7286 16538 16566 --half 1`): 12.2; 12.9 px in chip 2's metal shot, two minima with 61; 78 between, 11.8; 13.0
   in its stripped shot (8.5; 8.6 in chip 1's metal shot, one). In `bc4`'s box T14, where one poly runs through a buried contact
   on a tab of diffusion (`notes/blocks/bc4.md`, "Run 11"), the two lines each side of the centre are single too: 5.9 and 5.9 px
   (`col 9273 16914 16932 --half 3 --layers acid1b`, `col 9273 16932 16950`), after a light line and a sliver, as here.
7. **The plate has no other tie** (trap 44): its east end is a plain end over field (`tools/bc1_r12.py metal,acid row 16548 7438
   7476 2 --ch rgb`: the active's east edge x 7448-7452, poly over field 131-149 on x 7456-7460, an end line x 7464-7466, RL2
   after it), and its long sides lie on the strip and the supply strip (view `r6_u1.png`).

### Ambiguities (run 6)

1. **Not seen: poly over the lines themselves** (the light line, the heavy line, the east band), the standing of every buried
   contact in these photos. A poly that ends flush on a line, with no field, is not excluded on either side.
2. **The east band's hue does not show its ground.** Its floor is 61/37/39; 71/46/45 (green not over blue, as dimmed pink would
   be), where the box's south ring is 65/59/39 and T14's lines 80/59/43 and 84/70/30. But the single edge under the plate reads
   71/42/33; 81/41/39, nearly the same, so the hue does not separate a line under this poly from field (`tools/bc4_patch.py mean
   acid1b`, the rectangles x 7300-7304 and x 7319-7320, y 16538-16546; `tools/bc4_cmp.py acid1b gb 7288 7324 2 16516 16572 2`: the
   same hue down the band's whole length, y 16526-16550; the reviewer found the same hue on the poly side of `u15960`'s firm
   entry, 94/48/46). **A poly end with a gap inside the band is made unlikely, not excluded** (review round 7): the width does not
   separate the two (item 3), and no certain two-net junction of this cell under the rail was found to set against it (trap 46).
   The east side rests on the plate's poly lying along two sides of the box and on the line across the tongue.
   **Nor is it decided on the east whether one poly runs through or the plate's end enters the box**: the band is 9.2-9.6 px
   where the two lines of `bc4`'s T14, a certain through-poly, are 5.9 (item 6 sets T14 against the west line only). Same net.
3. **The east side is read in the clean shot alone**: both metal shots have the rail's edge line on x 7290-7300 and its metal
   east of it, and both fringed stripped shots have fringes there (chip 1's has the band dark red, 49-58, red over green by
   15-33, `tools/tcw_fringe.py row 16542 7294 7324 acid1b,acid1 --half 3`; not controlled).
4. **Which part is the window is not told apart.** The cell x 7271-7275 is yellow-green in chip 1's fringed stripped shot, as
   `u15960`'s box centre and as the tongue (`r6_x3.png`, `r6_c1.png`), and orange-tinted in chip 2's shots (124/84-95/49-57
   between two dark lines 11 px apart). It may be a second cell of the window west of the tongue's edge, or the ring's sliver.
   The box is drawn over both; one net either way. `bc4` run 8 took lines 11 px apart with a bright cell between for field at
   one certain gap; here the cell is closed at both ends and the line west of it is not a poly's end (items 4, 5).
5. **The west side is read in the two metal shots and chip 2's stripped shot**; the clean shot is in the open there (west of x
   7289) and shows one dark band of 18 px (x 7270-7288) with a shoulder; not used.
6. The tongue's west edge (x 7284) is the heavy line's east side in the metal shots; its east edge (x 7298) the band's west
   side in the clean shot. No size depends on them.
7. **The tongue's way from the strip into the box is read in the clean shot alone** (item 1): chip 2's metal and stripped shots
   have a black band of 10 px on the columns they see (x 7284-7289, y 16520-16530), where the clean shot, protected from x 7289,
   has the two saddles (noted by the reviewer as not checked in a second shot).
8. The strip of item 2 is drawn to x 7292, where both placings have it; how far west it runs under the box's south line is not
   seen (the frame's bottom line runs on west to x 7266 in chip 2's metal shot, item 5).

## Run 7 (2026-12-27): R11 for the region's four contacts, R53 for the region, the step of `eof`'s VSS rail

Tom Seddon, on Claude Fable 5.2, 2026-12-27 19:55 +0000. One batch of re-reads: R11's three cases (four contacts), a geometry
fix at one of them, R53 for the whole region by measurement, and one undrawn window looked at. Views in `cache/scratch/bc3/`
(`r7_*.png`, not in git); every figure names its command. Commands are run from the repository's root without `TRACE` unless
they say so.

### What it establishes

- **R11, all four contacts connected as drawn** (`tools/padjoin.py --file bc3`: (7840,17648), (7746,16343) placed twice;
  `--file eof`: (8350,17248)). Traced.
- **R53 for x 7000-9000, y 16300-18550: as drawn.** No drawn metal of 40 px or less (any file's: `eof`, `bc3`, `bl0`, `regs`,
  `tl4`, `trunks`, `bc1`) has a stretch of bare ground under it, and no line is drawn through a pad from which its metal stands
  off. Traced, by measurement.
- **Geometry: the step of `eof`'s VSS rail at the contact (8350,17248)** is redrawn as one metal round the contact's ring
  (`trace/eof.txt`: `M 8339,17232 y17568 w=46`, was from y 17240; `M 8338,17246:8377,17268` added; and, from review round 8,
  `M 8360,16300 y17258 w=44`, was to y 17250). No connection changed.
- The window on the drain of `eof`'s piece `g174` has no poly and no metal and joins nothing; nothing is drawn for it.

### R11: `ck_out`'s pad (7840,17648)

`tools/bc2_r11.py 7840,17648 --clean` (four arms of 60 px, both metal shots and the clean shot) and view `r7_p2.png` (3.7x, both
metal shots and the clean shot):

| Side | Chip 2 | Chip 1 | Clean shot | Reading |
|---|---|---|---|---|
| north | ring 22 px, then metal 37 px | 19 px, then 37 | protected from the body to the hole (51 px) | this file's `M 7839,16640 y17660 w=22` arrives |
| south | 18 px, then metal 40 px | 25 px (a dim shoulder: chip 1 is blemished further south), then metal | protected, 51 px | `tl4`'s `M 7558,17908 y17824 x7840 y17655 w=14` arrives |
| east | 32 px, of them 5 px of bare ground (141/120/81) between two dark lines, then metal | 37 px, 6 px of ground (137/119/74) | 11 px of open green between the two protected strips | `bl0`'s metal x 7875-7889 passes; not on the pad |
| west | no metal | no metal | - | the gate row's poly arrives |

One track runs through the pad from north to south, as drawn; the metal 32-37 px east is another wire's.

### R11: the pad at the top of the thin metal x 7729 (7746,16343), cell `bc3_late`

The cell's `M 7729,16336 y16750 w=17` leaves the pad's west part: the contact's hole is at x 7738-7750, y 16336-16350 (green in
the clean shot; bright centre x 7738-7748 in chip 2), the line's centre 13 px west of it. Placed at L1 (0,0) and L2 (0,737) in
this file; the third copy, L0 (0,-738), is `eof`'s (`trace/eof.txt`, `M 7729,15612 y16010 w=16`, in `bc1`'s region), read here
with the other two. Neither metal shot shows the line's bright body within 25 px of the hole, so this is the edge-line reading
of trap 27; view `r7_p1.png` (5x, four shots).

- **No metal reaches the pad from any other side** (`tools/bc2_r11.py 7746,16343 7746,17080 7746,15605 --clean`): north and east show
  the ring and then ground for 34-38 px at all three copies, south (at x 7746) the ring, a row's bars and open poly; west of
  the line the gate row lies open (x 7700-7712, chip 1 174-181/93-101/50-56: orange; chip 2 168-174/120-139/59-65, which
  passes that tool's metal test on 3 px).
- **The line's west edge line runs on to the pad's north side.** Its lines stand at x 7717 (chip 2) or 7719 (chip 1) and x 7740
  on a plain stretch (`tools/eof_edgepair.py 7717 7740 16520 16548`: both on 22 and 27 of 29 rows). `tools/eof_edgepair.py 7717
  7740 16300 16420 --layers metal,metal1,acid1b`: the west line is found on every row from y 16332 south in chip 2 and from
  y 16336 south in chip 1 (but for three rows at y 16373-16375 and three at 16400-16402, where the east one alone is found);
  the east line begins at y 16359-16363, where the pad's south side meets it. North of y 16332 neither line. **The clean shot has
  no west line on y 16326-16420** (four rows at y 16322-16325 only), so the line is the metal's and not an outline beneath; west
  of it the gate row is open. The copies, same command on y +737 and y -738: west line from y 17071 (chip 2) and 17072 (chip 1,
  but for three rows at 17077-17079) at L2, from y 15596 and 15597 at L0; the clean shot none at either.
- **Between that stretch and the line's certain body there is one bar, of an edge's width.** Down the track's west half
  (`tools/bc1_r12.py metal,metal1 col 7724 16328 16410 2 --at 0,-738:L0 --at 0,0:L1 --at 0,737:L2`, red):

  | Rows (L1's y) | What | Chip 2 (L0 / L1 / L2) | Chip 1 (L0 / L1 / L2) |
  |---|---|---|---|
  | 16336-16356 | the stretch beside the hole | 61-108 / 68-111 / 57-105 | 61-119 / 51-123 / 58-97 |
  | 16358-16360 | the bar (the gate row's south edge beneath) | 51-67 / 46-47 / 48-53 | 44-51 / 44-73 (2 px further north: 51, 44 at y 16356, 16358) / 52-56 |
  | 16364-16370 | the body, both edge lines beside it | 94-118 / 82-104 / 109-129 | 110-146 / 85-141 / 113-133 |
  | 16374-16376 | a bar the metal certainly crosses | 40-54 / 40-48 / 29-44 | 40-52 / 36-54 / 37-46 |

  The bar in question is 4-6 px at half depth and no deeper than the one the metal certainly crosses 16 px south; a metal end, a
  slot and a pad's edge do not fit in it. (On this half of the track the body is dim everywhere: the active area's east edge
  runs lengthwise under the metal at x 7728-7731, and the bright half is x 7730-7736.)
- **Between the stretch and the hole**, along the row y 16346 (`tools/t.sh bc3 px.py row 16346 7696 7768 2 metal,metal1`): west
  line x 7716-7718, the stretch x 7722-7726 (chip 2 95-110/89-103/34-45; chip 1 91-98/46-53/20-25), a dip of 6 px at x 7730-7734
  in chip 2 (55-65; the pad poly's west end and the active area's edge beneath) and none in chip 1 (91-98), then the bright centre
  x 7740-7746 (170-204; 147-187). The east side of the same hole has 12 px of ring at 36-50 before bare ground.

What is not seen: the metal's body on y 16336-16362 (dim in both chips: it lies on the gate row there; its hue is yellowish in chip
2 and orange in chip 1 at y 16346, yellowish in both at y 16352, and decides nothing). The clean shot cannot decide either: the
pad's margin and the line's overlap. The reading rests on the west edge line, which the clean shot lacks, and on the bar's width.

### R11 and the geometry fix: `eof`'s contact (8350,17248) at the step of the VSS rail

`eof` drew the rail as `M 8360,16300 y17250 w=44` (x 8338-8382) and `M 8339,17240 y17568 w=46` (x 8316-8362), the two meeting
over the contact. `tools/tr1_r11.py rail 8312 8388 4 17170 17320` (rows that pass the metal test, column by column),
`tools/t.sh bc3 textmap.py 8306 17196 8392 17290 2` and view `r7_p3.png` (3.5x, three shots):

- the upper piece is bright x 8339-8383 down to y 17222; a dark band y 17225-17231 lies right across it (the active area's north
  edge beneath; red 64-100, not black);
- the contact's bright centre is x 8342-8354, y 17242-17254 in both chips, its ring x 8334-8362, y 17234-17264;
- **west of the ring** the metal is bright on x 8314-8328 from y 17233 on south in both chips (columns x 8320 and 8324: first
  row 17234-17237);
- **east of the ring** it is bright on x 8362-8376 from the upper piece down to y 17266-17269 (chip 1 throughout; chip 2 but
  for y 17244-17252; `tools/t.sh bc3 px.py col 8370 17226 17290 2 metal,metal1`); south of y 17270 the east edge is x 8364.
  **Corrected after review round 8**: I first read "half bright at x 8376 and ground at x 8380" and drew the east edge at
  x 8377 from y 17250 on. The dark line at x 8377-8378 is the active area's outline beneath (it is in the clean shot too, red
  89 at y 17240), and the rail's own east edge line stands at x 8386-8388 on y 17240-17256 as it does on the plain stretch
  (y 17210), in both metal shots and not in the clean shot, with a dim strip between the two lines (chip 1 122-145 at x 8382);
  from y 17262 the columns east of x 8380 are dark (`tools/t.sh bc3 px.py row Y 8362 8396 2 metal,metal1,acid1b` for Y 17210,
  17240, 17250, 17256, 17262, 17266). So the upper piece keeps its width to y 17258, and only x 8362-8377 runs on to y 17268;
- south of y 17270 the lower piece is bright x 8314-8362.

So the rail is one metal that widens to x 8314-8377 round the contact: joined on both sides of the ring, as `eof` had it joined.
Drawn now: the lower piece from y 17232 (was 17240), the upper piece to y 17258 (was 17250; round 8), and
`M 8338,17246:8377,17268` for the east side below it. The bright patch
south-east of it (x 8374-8390, y 17276-17290, 138-174/113-145) is bare ground, not a metal (no file draws one; red under 177).
`tools/t.sh bc3 sameconn.py e081d608` and `.venv/bin/python tools/sameconn.py e081d608`: both `connections identical` (and
again after round 8's fix, against 76ca4f5d: "Review").

### R53 for the region

`tools/bc4_r53.py` on `7000 16300 9000 18550` (173 straight pieces of metal 40 px wide or less, every file's; the method of
`notes/blocks/bc4.md`, "Run 13"), outputs kept in `cache/scratch/bc3/r7_r53_*.txt`.

- **`list`**: 15 contacts lie on a piece 30 px or more from both ends of its path, 11 of them in the region: this file's
  (7795,17337) and (7838,16606); `eof`'s (8966,16737), (8100,16910), (8882,16648), (8882,16867), (8227,16994), (8227,16387),
  (8381,17862), (8098,17908); `tl4`'s (7641,17908). (The other four are north or west of the region: (7880,16252),
  (8966,16172), (8925,16262), (6950,18038).) Ten pieces lie on another piece's track for 10 px: joins of two paths of one
  wire, at (8056,16290-16300), (7882,16290-16300), (7795,17150-17160), (7838,16640-16650), (7188,17300-17310); `test` has no
  stretch there.
- **`tools/bc2_r11.py X,Y --clean` at the eleven pads.** On both sides where the line is drawn through, each chip has the ring
  and then metal, 11-25 px without metal (but for one side in one chip), and the clean shot is protected from the body to the hole, with these to say:

  | Pad | Sides (chip 2 / chip 1, px without metal) | Note |
  |---|---|---|
  | (7795,17337) | N 16/16, S 18/16 | hole 4 px south of the drawn centre |
  | (7838,16606) | N 17/19, S 20/18 | |
  | (8966,16737) | N 24/20, S 21/20 | chip 2 has no bright centre; metals pass 33-41 px west and east, open poly or ground between |
  | (8100,16910) | N 24/23, S 22/22 | north: two bars with a bump between (chip 1 95 at y 16896), the pad poly's north edge at y 16886-16894 and the ring; the clean shot pink to y 16882, the pad's outline, cream, the hole (`tools/bc1_r12.py metal,metal1,acid1b col 8103 16860 16916 2 --at 0,0:c --ch rgb`) |
  | (8882,16648) | N 21/20, S 22/18 | |
  | (8882,16867) | N 17/20, S 19/16 | |
  | (8227,16994) | N 18/20, S 17/20 | |
  | (8227,16387) | N 17/22, S 21/17 | a metal passes 31-32 px west, ground between |
  | (8381,17862) | N 17/21, S 31/17 | chip 1's centre is dim, so its two rings read as one stretch of 43 px in the one-chip list. South: chip 2 is dark on y 17870-17896 (64-112); chip 1 has the ring (y 17872-17880), metal (149-205 on y 17884-17890), a bar (17894-17896) and metal; `tools/eof_edgepair.py 8371 8394 17862 17912 --win 4`: no row with neither line in either chip (chip 2 both lines on y 17862-17895, then the east one alone where the line turns west at y 17907); clean shot pink from y 17880 |
  | (8098,17908) | W 15/13, E 24/25 | east: ring (x 8102-8110), a bump (chip 1 111-135 at x 8112-8116), the pad's east outline (x 8118-8120), metal from x 8122-8128; clean shot cream to x 8114, the outline, pink from x 8122 (`tools/bc1_r12.py ... row 17908 8094 8140 2`). A metal 36-40 px north is not on it |
  | (7641,17908) | W 11/12, E 21/22 | the clean shot east of the pad is green for 37 px: **a residue blot on chip 1's clean shot** (an irregular outlined blob x 7650-7705, y 17870-17945, absent from chip 2's stripped shot and from both metal shots: view `r7_p4.png`, four shots); both metal shots have the line's yellow body from x 7668 east (205-236/187-207) with both edge lines (`tools/t.sh bc3 px.py col 7690 17886 17930 2 metal,metal1`) |

- **`ends`**: 121 ends of paths that no other drawn metal covers; none has metal in the gap to the next drawn metal on its
  line (bare on all but the 0-11 px that the end's own pad reaches past the path's end point; the tool flags none).
- **`test --best 176 --min 20`** (neither chip passes; 22 stretches) and **`--min 14`** (163 stretches, 133 of them beside a
  pad, 14-22 px each: rings). Beside a pad nothing longer than a ring: 20-22 px at (8100,16910), (8882,16648), (8231,17607),
  (8597,18341), (8317,17863), and at (7428,18341) 22 px drawn of 51 (the rest lies beyond the path's end). The 30 stretches
  that are not beside a pad all lie on three metals that `eof` re-read at their own places and its reviewers checked:

  | Metal | Stretches (y) | Read by |
  |---|---|---|
  | `bc1_dec00_n`'s thin metal x 8643 | 16427-16464, 16493-16532 (two bars), 16644-16680, 16754-16779, 17034-17073, 17403-17441 in the region (and five north of it) | `eof` run 126 (`trace/eof.txt`, the comment above `M 8643,15050`): the metal's own lines on the boxes' rows |
  | the same, 17203-17246 | over `nor17`'s tie box | run 5 of this file ("Run 5", A) |
  | the thin metal x 8793-8798 | 17148-17232, 17322-17364, 17457-17493 | `eof` run 128 (the comment above `M 8791,17040`) |
  | the arm y 16614, x 8027-8047 | 21 px | `eof` (the comment above `M 8054,16614 x8016 w=9`: chip 1's notch is that die's alone) |

- **One chip alone** (`--best 176 --min 20 --chip 1`: 93 stretches; `--chip 2`: 58). Left after taking out the both-chip ones,
  the rings at pads (20-24 px on the side a line arrives from), the ends whose stretch runs on past the path's end (drawn
  20-24 of 49-54 px: `bl0`'s (7188,17472), (7880,17777), (7143,16474); `eof`'s (8184,17105), (8184,17170), (8010,17210);
  `regs`' (7428,18341); `tl4`'s (8317,17863)) and the stretches outside the region: the 25 below, each with the two edge lines
  read across it in both chips and the clean shot (`tools/bc3_r53.py` (new) with the 25 stretches as `X:Y0-Y1`; it reads the
  lines' x beside the stretch and runs `tools/eof_edgepair.py` on the stretch's rows; rows with both lines / one / neither):

  | Metal x | Rows | Dark in | Chip 2 | Chip 1 | Clean shot |
  |---|---|---|---|---|---|
  | 7925 (`bl0`) | 16785-16849 | chip 1 | 65 / 0 / 0 | 26 / 15 / 24 | no pair; west line on 19 |
  | 8968 | 17210-17230 | chip 1 | 21 / 0 / 0 | 21 / 0 / 0 | none |
  | 8594 | 16790-16842, to the pad (8594,16846) | chip 1 | 44 / 9 / 0 | 42 / 5 / 6 | no pair; west line on 17 |
  | 8468 | 17847-17866 | chip 1 | 20 / 0 / 0 | 20 / 0 / 0 | none |
  | 8468 | 17891-17910 | chip 1 | 20 / 0 / 0 | 20 / 0 / 0 | east line on 3 |
  | 8475 | 16918-16948 | chip 1 | 31 / 0 / 0 | 19 / 12 / 0 | none |
  | 8475 | 16951-16994, the end pad (8470,16977) | chip 1 | 12 / 18 / 14 | 14 / 24 / 6 | east line on 10 |
  | 8186 | 16979-17003 | chip 1 | 25 / 0 / 0 | 5 / 20 / 0 | none |
  | 8229 | 16783-16816, from the pad (8229,16779) | chip 1 | 27 / 6 / 1 | 33 / 1 / 0 | no pair; west line on 11 |
  | 8143 | 17438-17458 | chip 1 | 21 / 0 / 0 | 11 / 8 / 2 | none |
  | 8143 | 17518-17550 | chip 1 | 33 / 0 / 0 | 27 / 6 / 0 | none |
  | 8425 | 17761-17797 | chip 1 | 37 / 0 / 0 | 37 / 0 / 0 | none |
  | 8475 | 16332-16364, to the pad (8470,16370) | chip 2 | 29 / 3 / 1 | 26 / 7 / 0 | east line on 1 |
  | 8099 | 17552-17579 | chip 1 | 28 / 0 / 0 | 27 / 1 / 0 | none |
  | 8925 | 17026-17046 | chip 1 | 21 / 0 / 0 | 21 / 0 / 0 | none |
  | 7057 | 16862-16891 | chip 1 | 30 / 0 / 0 | 30 / 0 / 0 | a pair on 3 rows |
  | 7014 | 16519-16542 | chip 1 | 24 / 0 / 0 | 24 / 0 / 0 | **a pair on 13 rows, the west line on all 24**: no control from the lines here; chip 2's body is bright (211/170/89) |
  | 8838 | 16416-16435 | chip 1 | 20 / 0 / 0 | 20 / 0 / 0 | east line on 7 |
  | 8838 | 16823-16884 | chip 1 | 62 / 0 / 0 | 16 / 17 / 29 | no pair; one line on 12 |
  | 7970 | 16792-16834 | chip 1 | 43 / 0 / 0 | 18 / 16 / 9 | no pair; west line on 8 |
  | 7058 (`tl4`) | 17852-17871 | chip 1 | 20 / 0 / 0 | 20 / 0 / 0 | none |
  | 8798 | 17101-17127 | chip 2 | 23 / 4 / 0 | 21 / 6 / 0 | none |
  | 8468 | 18392-18420 | chip 2 | 29 / 0 / 0 | 29 / 0 / 0 | west line on 7 |
  | 8643 | 16727-16753 (north of `eof` run 126's stretch) | chip 1 | 27 / 0 / 0 | 25 / 2 / 0 | east line on 3 |
  | 7970 | 16550-16577 | chip 2 | 28 / 0 / 0 | 25 / 3 / 0 | west line on 22, east on 0 |

  Every stretch has both lines in at least one chip on all its rows or all but a few, but the end pad's (x 8475, y 16951-16994:
  the path steps from x 8475 to the pad's x 8470 there, and the rows are the pad's ring; `tools/bc2_r11.py 8470,16977 --clean`:
  north, chip 2 a ring of 20 px and then metal, chip 1 dark, the clean shot protected for 43 px; `eof`'s review round 143 read
  this wire). The horizontal ones: y 17952, x 7065-7116 (chip 1 dark; `tools/eof_hpair.py 17942 17965 7060 7120 --layers
  metal,metal1,acid1b`: chip 2 both lines on 61 of 61 columns, chip 1 on 36 with the south one alone on 20, the clean shot on
  none); y 17866 east of the pad (8643,17865) (chip 1 dark x 8655-8685, chip 2 x 8646-8667): `eof` run 128's reading stands
  (`trace/eof.txt`, the comment above `M 8643,17866 x8708`: both lines on every column from x 8659 in chip 2 and x 8664 in chip
  1, the clean shot protected in a strip of the line's height); y 18256 east of `regs`' pad (7600,18255) (26 px in chip 2 with
  a dim shoulder, a ring of 20 px and then 36 px of metal in chip 1).
- What this does not cover: metal wider than 40 px (the rails; R102 and `tools/amr_supply.py` are the tests for those), metal
  inside placed cells (this file's `bc3_latw`, `bc3_late`, `bc3_inv`: their thin metal x 7729 is the R11 case above; **and
  `eof`'s three copies of `tl1`'s cells in the region, `tl1_ua` and `tl1_ub` tagged l16, l17, l18** (`trace/eof.txt` 1428,
  2358, 2548), whose thin metals are R35's and R41's to read: named by review round 8, which read l16's, drawn x 8774-8788
  with its body about 10 px west at x 8764-8781 as `eof`'s comment says, across 114 px where the drawn place is dark in both
  chips, y 16576-16690: `tools/eof_edgepair.py 8762 8783`, both lines on 135 of 144 rows in chip 2 and 116 in chip 1, none in
  the clean shot; l17's and l18's by a brightness test only), and
  diagonal pieces (two, at (8791-8798, 17062-17095) and (8794-8796, 17440-17460), read by `eof` run 128 with the rest of that
  metal). R53's own suspects (x 10397, x 10441, x 10476-10492) lie outside the region.

### The window on the drain of `eof`'s piece `g174` (8247-8283, 17372-17406)

Listed undrawn since `eof` run 23 (its Ambiguity 84) and in this file's Not done. Views `r7_p6.png` (5x, four shots) and
`r7_p7.png` (3.6x, three shots with `eof`'s trace). A heavy-outlined rectangle inside the active area between row 1 (y
17331-17351) and the hairpin's row (y 17419-17441), 20 px west of the hairpin's leg, in the open (no metal over it). Its
interior is green over red by 28-36 in both chip-2 shots (`tools/t.sh bc3 px.py col 8271 17350 17420 3 acid,acid1b,metal`:
stripped 103-121/131-152/73-82, metal shot 96-112/121-132/66-70 on y 17380-17392), where the active area round it is tan
(stripped 142-165/142-149, metal shot 152-177/136-141 on y 17359-17365) and field in the open has red and green equal; the
clean shot shows concentric outlines round a grey-green centre. No poly reaches it: along the row y 17388
(`px.py row 17388 8236 8304 3 acid,acid1b,metal,metal1`) the west side is 15 px of dark outline (x 8245-8260, red 54-95 in
both metal shots, against 150-170 for open poly) and the east side 9 px, with the active area's tan beyond. A window to the
silicon with neither poly nor metal on it joins nothing; a `B` without poly would say nothing to the extraction. Not drawn.
What it is (a buried-contact window left empty, or something else) is not decided.

### Ambiguities (run 7)

- The thin metal x 7729 at its top pad: its body is not seen on the 25 px beside the hole in either chip, at any of the three
  copies; the join rests on the metal's west edge line, absent from the clean shot, running on to the pad's north side, and on
  one bar of 4-6 px between that stretch and the certain body. The east edge line ends at the pad's south side, as it must for a
  line that enters a pad wider than itself; a continuous outer line alone would not show a join (trap 27, last paragraph).
- (7014, 16519-16542): the clean shot has a pair of lines at the metal's own places (an outline beneath as wide as the
  metal), so the lines say nothing there; chip 2's bright body carries it.
- The rail beside the contact: chip 2 is dim on x 8362-8372, y 17244-17252, where chip 1 is bright; the strip between the
  active area's outline (x 8377) and the rail's edge line (x 8386-8388) on y 17232-17258 is dim in both chips (round 8).

## Run 8 (2026-12-27): R35 for `eof`'s four copies of `tl1`'s latch cells (l15 to l18): the eight load ties read at their own places and drawn firm

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 20:55 +0000. Re-read item R35 ("each copy's `?` ties, read at their own
places by numbers"). The copies are the four latches under the rails x 8338-8382 and x 8686-8732, placed by `trace/eof.txt`
with `@inst tl1_ua` / `@inst tl1_ub` (lines 1428, 1548, 2362, 2552): l16 and l17 in this region, l18 across y 16300, l15
north of it in `bc1`'s (the claim was extended to x 8250-8830, y 15880-16300 for them). No transistor and no net changed:
`.venv/bin/python tools/sameconn.py 8710bc6d`, `tools/t.sh bc3 sameconn.py 8710bc6d` and `TRACE=eof .venv/bin/python
tools/sameconn.py 8710bc6d` all end `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings), and the
list of transistors (`tools/netlist.py`: place, W/L, kind, gate, ends) is the same line for line before and after.

### What it establishes

- **Where the copies stand** (`tools/bc3_r35.py copies`, new): l15 and l16 are mirrored, die x = 11346 - (master x), y =
  (master y) + 11539 and + 12146; l17 and l18 are upright, master + (5729,12276) and + (5729,11669).
- **l15 and l16 lie under a thin metal, l17 and l18 in the open.** Where `tl1` has its thin metal W (master x 2690-2703)
  column B has `bc1_dec00_n`'s thin metal, body x 8637-8650 (`trace/eof.txt` `M 8643,15488 y17203`: read over these copies'
  boxes by `eof` run 126, plain `M`). Column A has no metal there: `tools/busl_items.py 8395 16760 8445 16930 --layer M` and
  `8395 16150 8445 16325`: none; `px.py row 16740 / 16850 / 16133 / 16243 8396 8450 3 metal,metal1`: no sample on x 8408-8447
  has metal's yellow (red 177 and more with green 128 and more) in either chip; the brightest is 167/138/87, plain ground.
- **Traced, firm, at all four copies** (each reads as the firm copies of the same build under the same cover do, by the same
  command; numbers below): the upper load's tie (`tl1_ua`'s: the plate's top bar comes down into a box that lies on the
  node's strip) and the lower load's tie (`tl1_ub`'s: the bar's end runs on south as a tab into a box that the node's strip
  widens into). Drawn in `trace/eof.txt` after each pair of `@inst` lines, as `trace/tl1.txt` draws its own three places
  ("The ties of the four latch loads"): the cells keep their uncertain items, and the firm shapes lie on them and join the
  same two nets.

  | copy | upper tie (`tl1_ua`) | lower tie (`tl1_ub`) |
  |---|---|---|
  | l15 | `P 8643,16025:8661,16057`, `D 8644,16045:8660,16069`, `B 8641,16039:8664,16061` | `P 8658,16139:8670,16178`, `D 8644,16163:8667,16177`, `B 8649,16158:8672,16181` |
  | l16 | `P 8643,16632:8661,16664`, `D 8644,16652:8660,16676`, `B 8641,16646:8664,16668` | `P 8658,16746:8670,16785`, `D 8644,16770:8667,16784`, `B 8649,16765:8672,16788` |
  | l17 | `P 8413,16762:8430,16795`, `D 8413,16783:8430,16808`, `B 8410,16778:8434,16800` | `P 8403,16876:8416,16913`, `D 8407,16899:8429,16912`, `B 8401,16895:8424,16915` |
  | l18 | `P 8413,16155:8430,16188`, `D 8413,16176:8430,16201`, `B 8410,16171:8433,16193` | `P 8403,16269:8416,16306`, `D 8407,16292:8429,16305`, `B 8401,16288:8424,16308` |

  Each box is drawn to its ring as measured (`tools/bc3_r35.py ring ua|ub`, below), which is `tl1`'s box moved by the copy's
  placing, within 3 px.
- **Equations** (`tools/unsure.py --equations`): all eight are FIRM (each was DEPENDS with no reading without the uncertain
  items):
  `eof_w16388` = NOT((`eof_w16000` AND `eof_w16040`) OR `eof_w16216`), `eof_w16216` = NOT((`eof_w15900` AND `eof_w16040`) OR
  `eof_w16388` OR `rst_a`) (l15); `eof_w16693` = NOT((`ck_out` AND `eof_w16607`) OR `eof_w16823`), `eof_w16823` = NOT((`ck_out`
  AND `eof_w16507`) OR `eof_w16693` OR `rst_a`) (l16); `eof_w17124` = NOT((`ck_out` AND `eof_w16737`) OR `eof_w16950`),
  `eof_w16950` = NOT((`ck_out` AND `eof_w16636`) OR `eof_w17124` OR `rst_a`) (l17); `eof_w16215` = NOT((`bc1_g6_out` AND
  `eof_w16040`) OR `eof_w16345`), `eof_w16345` = NOT((`eof_w16029` AND `eof_w16040`) OR `eof_w16215` OR `rst_a`) (l18).
  Whole trace: 1,496 of 1,648 firm (was 1,488); 378 uncertain items, as before (the cells keep theirs).

### How it was read

By numbers. `tools/bc3_r35.py` (new) prints one cut of the cells at several named copies side by side, in the master's
coordinates (`v`: down the rows, the mean of a west flank, the box's columns and an east flank; `h`: along the columns, the
mean of some rows; `ring`: where a box's four lines stand at each copy): `tools/bc4_flank.py` and `tools/bc4_cmp.py` for
several copies at once. The controls are the firm copies: under a thin metal `tl1`'s three latches (`tl1`, `tl1n`, `tl1s`;
`notes/blocks/tl1.md`, "The load ties, read at their own places") and `bc4`'s second latch (`lat2`; `notes/blocks/bc4.md`,
"Run 6"); in the open `tl3`'s latches A and B and `bc4`'s fourth, mirrored (`lat4`; `notes/blocks/bc4.md`, "Run 7"). Red
unless three numbers are given; "clean" is chip 1's clean shot; coordinates in this section are the master's unless they have
five digits. Views: `cache/scratch/bc3/r8/ov_open.png` and `ov_cov.png` (4x overlays: each box on its frame; too blurred to
decide a tie).

**The upper tie in the open, l17 and l18** (`bc3_r35.py v 4506 4540 2686 2696 2668 2672 2716 2722 --copies A,B,lat4,l17,l18
--layers metal,metal1,acid`; the matrices: `tools/bc4_cmp.py metal,metal1,acid,acid1b r 2668 2722 2 4484 4542 2 --at
1041,-1128 --at 1041,478 --at 5729,12276 --at 5729,11669`):

- Chip 2's metal shot, l17 (l18; A): the bar y 16764-16770 (127-158 on x 8415-8431; 131-171; 143-172), one band
  y 16776-16782 (lowest 26-36; 30-40; 30-37), the centre x 8417-8423, y 16786-16794 (136-151; 131-159; 154-167), a west
  outline x 8409 (39-42) and an east outline x 8431-8433 (43-53), east of that a cell of plain ground x 8437-8443 (94-148,
  at its middle 128-148) and then the plate's own line at x 8447-8449; plain ground west of the west outline. Nothing
  leaves the box west or east.
- **The flank test** (trap 24, R61). The strip's top line under the box's columns against the same line west of the box,
  where no box lies on it (the minimum, at y 4524): chip 2's metal 44 against 37 at l17, 50 against 42 at l18 (A 62 against
  48, B 68 against 50, lat4 56 against 36); chip 1's metal 55 against 36 and 62 against 34 (A 62 against 39, B 63 against
  37, lat4 69 against 37); chip 2's stripped shot 38 against 31 and 45 against 33 (A 68 against 50, B 62 against 51, lat4 45
  against 32). **South of that line the box's ring goes on inside the strip as a U**: a lower cell as wide as the box (y
  4528-4530: chip 2's metal 85-89 at l17, 97-99 at l18; A 112-122, B 116-118, lat4 87-96) and a bottom line at y 4532-4534
  (77-79 and 82; A 73-92, B 80-85, lat4 78) on rows where the west flank is plain strip (152-161 and 154-167; A 164-167, B
  169-175, lat4 158-161); plain under the box from y 4538. Chip 1's metal shot: cell 76 and 79, bottom 55 and 54 where the
  flank reads 129 and 125 (A 103, 63, 123; B 100, 61, 140). Chip 2's stripped shot: cell 106 and 123, bottom 61 and 69,
  flank 134 and 149 (A 153, 86, 158; B 143, 81, 163). A box that ended short of the strip would have the strip's line right
  across at full depth and nothing of its own inside the strip.

**The lower tie in the open, l17 and l18** (`bc3_r35.py h 2660 2722 4626 4632 --copies A,B,lat4,l17,l18 --layers
metal,metal1,acid`; `h 2660 2722 4650 4658 ... --layers metal,metal1`; `v 4596 4660 2678 2686 2664 2668 2706 2712 ...`):

- **Down the tab** (x 2678-2686), chip 2's metal, l17 (l18; A; B; lat4): the bar to y 4608 (148-156; 157-164; 134-156;
  156-172; 142-163), a band y 4612-4622 (lowest 31; 38; 38; 40; 31), the centre y 4626-4632 (137-151; 141-161; 149-164;
  149-166; 133-161), a second band y 4636-4644 (54-80; 60-87; 69-85; 77-91; 63-80), plain ground from y 4648 (137-162).
  Chip 1's metal shot and chip 2's stripped shot have the same five parts at every copy (in chip 1 the bands' lowest are
  40 and 51 at l17, 37 and 49 at l18, 33 and 59 at A). Two dark bands with a plain centre and ground south: a poly ending in a buried-contact
  box (trap 24); nothing goes on south.
- **Along the centre rows** (y 4626-4632), chip 2's metal, l17 (l18; A; B): the west outline x 2670-2672 (43-44; 53-57;
  57-74; 61-75), the centre x 2680-2688 (139-156; 137-160; 154-165; 163-168), one band x 2694-2700 (40-52; 36-51; 48-54;
  52-54) and the strip x 2706-2712 (139-159; 144-159; 136-169; 137-169). Chip 1's metal: band 49-65 at l17 and 54-67 at
  l18 over the same 10 px (A 33-50, B 33-55; shallower here, with a bump of 63-67 at x 2696-2698); chip 2's stripped shot:
  a line at x 2696 (46; 43; A 48; B 56), a lighter stripe at x 2700 (58; 71; A 102; B 111) and a line at x 2702 (61; 68; A
  91; B 104): `tl3` run 13's "line and stripe", weaker at these two copies.
- **The flank test, on the one flank there is** (the bar covers the north one). South of the box (y 4650-4658) the strip's
  own west edge is one line at x 2688-2692 in both metal shots (lowest, chip 2: 52 at l17, 64 at l18, 50 at A, 48 at B;
  chip 1: 44, 46, 40, 37), with plain ground west of it (155-172) and the strip east of it. On the box's rows the
  only line between the centre and the strip is the band x 2694-2700, 4-10 px east of that edge: the ring's line lies
  inside the strip's own width, so the box is on the strip. A and B read the same (`notes/blocks/bc4.md`, "Run 7", T10).

**The upper tie under the thin metal, l15 and l16** (`bc3_r35.py v 4484 4536 2688 2696 2670 2677 2708 2714 --copies
tl1,tl1n,tl1s,lat2,l15,l16`; `h 2664 2722 4510 4518 ...`, and with `--ch rg`), the clean shot:

- Down the box's columns, l15 (l16; `tl1`; `lat2`): the bar, salmon (198-214; 203-219; 207-234; 200-231), a top band y
  4498-4506 (lowest 95; 75; 92; 78), the interior y 4510-4518 (168-188; 182-195; 158-199; 174-195), a saddle at y 4522
  (**138; 123**; 148; 126; `tl1n` 137, `tl1s` 134), then the strip (183-184; 183-199; 187-192; 185-198). On the same row
  the strip's top line is heavy on both flanks: 50-53 and 77-80 at l15, 60-72 and 75-93 at l16 (`tl1` 33-41 and 67-88;
  `lat2` 35-37 and 62). The flank on the master's west side lies in the open at these two copies (die x 8669-8676, between
  the thin metal's margin and the rail's), the other under the metal's west edge. The saddle's lowest stands 61-88 above
  the flanks' lowest at l15 and 48-63 at l16 (`tl1` 81-115, `lat2` 64-91), and it keeps the interior's tint; 7-8 px leave
  no room for field between two outlines.
- The interior is cream with red over green (9 to 36 at l15, 13 to 44 at l16 on x 2690-2700; `tl1` 10 to 27): no green
  hole, no contact of the thin metal. Its die-east 4 px (x 2684-2688, die x 8658-8662) lie outside the metal's protected
  margin and read greenish (red 61-167, green over red by 2-23), as open ground and edges do there.
- West and east of the box (master) one outline each (34-49 at x 2680-2682; 57-82 at x 2702-2704), with field beyond
  on the east (green over red by 4-23 at x 2704-2708).

**The lower tie under the thin metal, l15 and l16** (`bc3_r35.py h 2662 2714 4626 4632 --copies tl1,tl1n,tl1s,lat2,l15,l16`;
`h 2662 2714 4650 4658 ...`; `v 4600 4654 2677 2682 0 0 0 0 ... --layers metal,metal1,acid`):

- **Along the centre rows**, the clean shot, l15 (l16; `tl1`; `tl1n`; `tl1s`; `lat2`): the interior (169-185 at x
  2688-2690; 189-203 at x 2686-2690; 188-189; 193-201; 202-204; 186), **a saddle** (117-126 at x 2694-2696; 121-130; 125-132
  at x 2692-2694; 138; 133; 118), the strip under the metal (180-185; 190-191; 187; 192; 189; 201) and the ring's far line as
  a second saddle (147-154; 154-167; 141-147; 144; 145; 138). An outline of these units reads 31-80. The interior is 4-6 px
  narrower at l15 and l16 than at `tl1`: the box's die-east part, with the tab on it, lies outside the metal's margin, where
  poly is dark in the clean shot (x 2672-2680: 33-74).
- South of the box (y 4650-4658) the strip's west edge is one line at x 2686-2690 (51-62 at l15, 76 at l16; `tl1` 82-85);
  the saddle on the box's rows lies 4-8 px east of it, inside the strip's width.
- **Down the tab** (x 2677-2682, die x 8664-8669, in the open east of the metal), chip 2's metal, l15 (l16; `tl1`): the bar
  (139-156; 127-146; 113-127), a band y 4614-4622 (33-54; 29-53; 23-43), the centre y 4626-4632 (124-146; 129-141;
  107-143), a second band y 4636-4644 (77-85; 69-83; 63-89), ground from y 4648 (155-168; `tl1` 112-149). Chip 2's stripped
  shot the same (bands' lowest 35 and 55 at l15, 43 and 50 at l16; centre 106-126). Chip 1's metal shot the same at l16 (bands 40-58 and 59-78, centre
  130-144); **at l15 it is dark over the bar** (36-74 on y 4600-4612: a blot of that shot, 29-63 right across x 8636-8672
  at y 16143, `px.py row 16143 8636 8696 4 metal,metal1,acid,acid1b`), and shows the band, the centre (122-144) and the
  second band (53-76) below it.

**Where each box stands** (`bc3_r35.py ring ua --copies A,B,lat4,l17,l18 --layers metal,metal1`; `ring ub ...`; `ring ua
--copies tl1,tl1n,tl1s,lat2,l15,l16`; `ring ub ...`), die coordinates, centre, then the west, east, north and south line:
l17 upper (8421,16791), x 8409, x 8433, y 16781, y 16800; lower (8413,16906), x 8401, x 8426, y 16896, y 16916. l18 upper
(8420,16184), x 8409, x 8431, y 16175, y 16193; lower (8412,16299), x 8400, x 8426, y 16288, y 16308. l16 upper
(8653,16660), x 8643, x 8663, y 16651, y 16668; lower (8657,16775), x 8650 (the saddle), x 8667, y 16766, y 16790. l15
upper (8653,16051), x 8643, x 8664, y 16043, y 16061; lower (8656,16167), x 8650, x 8667, y 16158, y 16183.

### Ambiguities (run 8)

1. **Not seen at any of the eight: poly through the box's own band** (10-12 px of dark between a poly and the box's
   centre). The standing of every buried contact in these photos (`tl1`, `tl3`, `tl5`, `tla`, `bc4`).
2. **At l17 and l18 the strip's top line under the upper box is only a little shallower than on the flank** (chip 2's
   metal 44 against 37 and 50 against 42, where A and B have 62-68 against 48-50); what carries the entry there is the U
   of the ring inside the strip, in three shots. The lower tie's entry has one flank, as at A, B and `lat4`
   (`notes/blocks/bc4.md`, "Run 7", Ambiguity 2).
3. **l15's and l16's entries rest on chip 1's clean shot and on `tl1`'s copies**, as `lat2`'s do (`notes/blocks/bc4.md`,
   "Run 6", Ambiguity 2); the metal shots have the thin metal over the boxes. The die-east third of each box lies outside
   the metal's protected margin.
4. **Chip 1's metal shot is dark over three of the bars** (corrected after review round 9). Over l17's upper bar it is
   black on (8404-8460, 16736-16772) (25-41 on the bar's rows where l18 has 102-165 and A 112-173; `bc3_r35.py v 4470 4498
   2688 2700 2668 2672 2716 2722 --copies A,B,l17,l18 --layers metal1,metal --step 4`), so l17's upper bar and top band
   rest on chip 2's two shots (bar 136-155 there). Over the lower bars of l15 and l16 chip 1 lacks the thin metal's bright
   body (`px.py col 8643 16125 16165 5 metal,metal1`: 51-86 on y 16135-16145 where chip 2 has 155-194; `col 8643 16730
   16772 6`: 47-68 against 151-190): the metal over a poly's edges, R41's ground; only the dark part over the tab's column
   at l15 (x 8656-8672) is that copy's own.
5. **The cell's own thin metal** (`tl1_ub`'s `M 2565,4352 y4775`, from the top pad to the lower gate's pad) is not read in
   this run at any of the four copies (R41). First numbers, for whoever reads it: its edge lines stand at x 8282 and x 8307
   at l17 and l18 and at x 8761 and x 8782-8783 at l15 and l16 (`tools/eof_edgepair.py 8283 8305 16640 17045 --brief`, `8283
   8305 16033 16438`, `8761 8784 16510 16915`, `8761 8784 15903 16308`); chip 1 has both lines on 315 and 273 of 406 rows at
   l16 and l15 but on only 74 and 57 at l17 and l18 (the east line on 170 and 194 more, neither on 78 and 59, longest run
   with neither 25 and 12), where the master itself has both on 130 (`eof_edgepair.py 2554 2576 4364 4769 --brief`).
   `tools/tl3_thin.py 8286 8302 16628 17051 --thr 176 --min 8` (l17): bars of 8-13 px and four of 16-17 px (the top pad's
   ring; y 16783-16799 and y 16803-16819 over the upper node's box); l18 the same (17, 14, 14); at l16 and l15 (`tl3_thin.py
   8764 8781 ...`) stretches of 20-36 px (y 16602-16623, 16671-16690, 16805-16921) and of 53 and 58 px (y 16199-16251,
   16257-16314). The metal is drawn at the mirrored copy's place at l15 and l16, x 8774-8788, about 10 px east of its body.

6. **l17's upper tie, the top band in chip 1's fringed stripped shot** (found by review round 9). On (8416-8428,
   16778-16781) that shot is green over red or neutral (63/83/44 at (8418,16779); red minus green -17 to +6: `tools/tl5_mat.py
   acid1 rg 8402 8448 2 16756 16790 1`), where l18, A, B and `lat4` are red over green on the same cut (+22 to +62 at l18:
   `tools/tcw_fringe.py col 8418 16165 16181 acid1`) and field 20 px east reads green. By trap 46's test a green stripe in
   such a band would be ground between the bar and the box. It is not taken so here: the stripe is closed by red on the
   west (x 8410-8414) and the east (from x 8430) and runs into the box's own centre without a line between (the centre
   reads neutral in that shot at every copy of the build, trap 27 (d)); chip 2's two shots have one flat band with no
   hump (metal 26-36; stripped 47-55, red over green by 7 to 16 right across: `tcw_fringe.py col 8418 16772 16788
   acid1,acid`), as at l18 and the controls; and chip 1's metal shot has the blot of item 4 over this very bar. The
   test has no control that passes at this place (the reviewer), so it decides nothing either way: the poly entry of this
   one tie rests on chip 2 alone and on the build. If a simulation check fails at `eof_w17124`, look here first.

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

Nothing undrawn is seen in x 7000-9000, y 16300-18550. Done for the region: R16 (run 3), R12 (runs 4 to 6: no `?` item of
`trace/eof.txt` left; this file has none beyond the cell `tl5_inv`'s), R11 and R53 (run 7), R31 (the full review of 2026-12-17),
R35's ties at the four latch copies l15 to l18 (run 8). Left, in the order to take it:

- R41 for the cells' own thin metal at the four copies (`tl1_ub`'s `M 2565,4352 y4775`, from the top pad to the lower gate's
  pad, over the two west boxes of the units): l17 and l18 at x 8287-8301 (edge lines x 8282 and x 8307), l15 and l16 drawn
  at x 8774-8788 with the body at x 8764-8781 (edge lines x 8761 and x 8782-8783). First numbers and the commands are in
  "Run 8", Ambiguity 5: at l17 and l18 chip 1 has both edge lines on only 74 and 57 of 406 rows. The other thin metals
  through these copies are read: `bc1_dec00_n`'s x 8643 over l15 and l16 (`eof` run 126), the plate-to-gate metals x 8594
  and x 8470-8475 (`eof`'s own; R53 in run 7).
- R102 has not been run for the region (`tools/bc1_r16.py`'s strong flags; `notes/blocks/bc4.md`, "Run 14"); the re-read list
  does not name `bc3` for it.
- run 3 did not read: the pads (poly squares under contacts), the insides of buried-contact boxes, what `bl0` draws in the region
  (the gate column under the rail x 7292-7342), and shapes that lie 3 px inside their edge lines (listed in "Run 3", Left as drawn).
- The window without poly or metal on the drain of `eof`'s piece `g174` (8247-8283, 17372-17406) is read in run 7 and stays
  undrawn: it joins nothing ("Run 7", the last piece).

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

**Round 6** (full review of run 5's batch, 2026-12-27, recorded 18:13 +0000; one fresh agent on Claude Fable 5.2, at commit
`d7bf9188`). Four re-read pieces in `trace/eof.txt`: the load ties of `nor17` (A, with the thin metal over it), of its mirror (B),
of `eof_w16737`'s load (C) and of `u5` (D). Told to suspect: at A the tab's rows, whether the tail runs into the box, where the
ring is, and above all the metal (a break inside the box's dark bars, a contact or pad, whether `tools/bc3_r12_m.py --cut` is a
fair measure and its two uncovered copies the same build); at B whether the tab reaches the box through one band and the tail
joins across the north band; at C the stem through the north band and the foot through the west band, and the box 1 px from the
plate; at D the tail's join to the floor and the floor's to the centre, the tail's north end, the tab through its band, where the
box is; in all, numbers the tools do not reproduce and "the same" without numbers, and whether each named copy is the same build.
Checked with 24 images (overlays, mosaics of the copies of A and C, brightened views of the metal at A and at `lc1`'s copy) and by
the notes' commands: A's tab on y 17216-17234 in three shots (no plate edge line at x 8623 on its rows, a ground-tinted cell
above); the tail tan into the box with no pink between; `--cut`, `--own`, the plain run, `tools/eof_greenw.py` with its end-pad
control and `tools/bc3_cls.py` all reproduce, and the cut is fair (the clean shot has the centre to x 8654-8656, the metal shots
cut it at x 8651); no pad (the margin's bar at x 8624 on the box's rows as on plain rows, the edge lines continuous in the
brightened views); all six copies of A one build, `lc1`'s and `bc4`'s without metal; B's single band, no edge line at x 8448 on
the tab's rows and one on y 17204, the tail's lines running on as the ring's; C's six copies one build, the foot's south edge
line running on as the ring's; D's tail opening onto the floor in the protected clean shot, its end line, its tab band as
`tl3`'s; every poly-diffusion overlap inside its `B`; both `sameconn.py` runs; the five equations FIRM; nothing undrawn. Not
checkable: poly through any ring; a break of the metal inside A's north bar (dark at all six copies); D's line between floor and
centre; copy e3 of A; D's three turned copies by image; whether the copies' own firmness is independent of each other. Three
findings, none a connection and none a shape:

1. A, Ambiguity 4 did not reproduce: on y 17211-17214 chip 1's fringed shot carries the east margin line only, and the east line
   is not the metal's own (`bc4`'s uncovered copy has it on 24 of 60 rows, west on none). Confirmed (`tools/t.sh bc3 bc3_r12_m.py
   --at bc4 --xw 8629 --xe 8658 --layers acid1 --win 1`; the row string at ours): the bullet and Ambiguity 4 of "Run 5" and the
   metal's comment in `trace/eof.txt` now say that only the west line discriminates (48 against 4 and 0).
2. B, "plate-tinted" overstated: the band's green over red, 0.60-0.72, is a ring line's too (the ring's field-facing west side
   0.47-0.68 on the same row). Confirmed (`tools/bc4_hue.py row 17226 8406 8422 metal1`): the tint bullet and the trace comment
   corrected; the join rests on the absent plate edge line, the single band and the copies.
3. C, "value for value" overstated: its west band is deeper than every copy's in chip 2's two shots, without the lighter stripe
   four copies have inside it, and the stem band's green stripe shows nothing; neither entry is shown at C's own place.
   Confirmed (`tools/bc1_r12.py metal,acid,metal1 row 16578 8422 8438 1` at the six): C's bullets, Ambiguities 1 and 5 and the
   trace comment corrected.

No geometry changed after the round: comments in `trace/eof.txt` and wording here. `tools/t.sh bc3 sameconn.py d7bf9188`:
`connections identical`; `.venv/bin/python tools/sameconn.py d7bf9188`: `connections identical`.

Round 6 (at d7bf9188): no findings that change a connection.

**Round 7** (full review of run 6's piece, 2026-12-27, recorded 19:25 +0000; one fresh agent on Claude Fable 5.2, at commit
`40ababa6`). One re-read piece in `trace/eof.txt`: the exit of the cell `eof_sdrv`, both placings (the two ties redrawn as one
buried-contact box). Told to suspect: whether the plate's poly reaches the tongue through the one band on the east (read in the
clean shot alone, its floor the hue of dimmed pink); whether the row reaches it on the west (two lines 11 px apart with a bright
cell between: a field gap's look; whether the cell is closed, whether the line x 7266-7270 is a poly's end); whether the centre is
a box at all or a bare tongue's end; one poly through or two ends; the drawn extents (the tongue, the box against other nets, the
row short of the active area); anything left out between the strip and the row; whether the placings are alike. Checked with 11
images (10x views of both placings, overlays) and by re-running `tools/tr1_band.py`, `tools/bc1_r12.py`, `tools/findcell.py`,
`tools/sameconn.py`, `tools/unsure.py`, with `tools/px.py` and a pixel-grid script of its own. Found correct: every number re-run,
at both placings; the line across the tongue (107-116 on x 7286-7294, the stripe above it tan, not pink); the west side (the
light line shallow and narrow, the cell closed south by a continuous line and not field in hue, the heavy line single); the
centre's open part not field (chip 2's stripped shot, red over green by 24-36 against -12 to 3); the extents (the box touches
no other net, the row ends 9 px short of the active area); nothing undrawn by `tools/opendiff.py`. Not checked: the tongue's way
from the strip in a second shot (Ambiguity 7); poly over the lines themselves; `tools/bc4_patch.py`, `tools/bc4_cmp.py` and
`tools/tcw_fringe.py` (their numbers checked with `tools/px.py`). Three findings, none changing a connection:

1. **A strip of poly south of the box was not drawn** (geometry only): y 16562-16566, from the plate's west end round the box's
   south-east corner to x 7292 (`ga`: to x 7283), poly-coloured in the clean shot, with the plate's south edge line in both metal
   shots; the notes' item 2 had field there. Confirmed (`tools/bc1_r12.py acid1b row 16564 7274 7322 2 --ch rgb` and the columns
   of item 2, both placings): drawn, `P 7292,16560:7310,16567`; item 2 and the trace comment corrected. The load is 131/37 as before.
2. **Item 3's width argument does not separate a tie from a gap** (evidence): the strip and the plate's north edge, drawn 7 px
   apart, read 8.7-9.9 px by the same measure; control (a) did not face field; no certain two-net control was given (trap 46).
   Confirmed (`tools/tr1_band.py col 7311 16514 16538 --half 1 --layers acid1b`: 9.0; 8.9 px, and 9.2; 9.5, 9.9; 8.7 at x 7308 and
   7314): item 3 rewritten, Ambiguity 2 says "unlikely, not excluded"; the east side rests on finding 1 and on the line across
   the tongue, as the reviewer put it.
3. **The east band is wider than T14's through-lines** (9.2-9.6 px against 5.9), so on the east "one poly through" is not
   decided against "the plate's end enters" (evidence; same net). Confirmed: Ambiguity 2.

One shape added after the round, a poly on the net it touches, and comments and wording. `tools/t.sh bc3 sameconn.py 40ababa6`:
`connections identical`; `.venv/bin/python tools/sameconn.py 40ababa6`: `connections identical` (2580 nets, 5421 transistors, 0
errors, 0 warnings).

Round 7 (at 40ababa6): no findings that change a connection.

**Round 8** (full review of run 7's batch, 2026-12-27, recorded 20:35 +0000; one fresh agent on Claude Fable 5.2, at commit
76ca4f5d; images and text outputs in `cache/scratch/bc3/review-8/`, 22 images). Pieces: R11's pad (7840,17648); R11's pad
(7746,16343) of the cell `bc3_late` at its three copies; the step of `eof`'s VSS rail at the contact (8350,17248) with its
redrawn outline; R53 for the region; the window on `g174`'s drain. Told to suspect: at the cell's pad, that the thin metal
ends short of it (its body is seen in neither chip for 25 px) and that the stretch beside the hole is the open gate row; the
rail's east edge and south end beside the contact, chip 2's dim spot, and what the new rectangle touches; in R53 the south
side of the pad (8381,17862), the north of (8100,16910), the east of (8098,17908) and of (7641,17908) (the clean shot green
for 37 px), the stretches that end on a pad, (7014, 16519-16542), and what the inventory cannot see; a poly end hidden in the
window's west side.

What it checked, at 4x to 5.5x in two to four shots with 2 px maps and reruns of the tools: piece 1, metal on both sides of
the ring in both chips, bare ground x 7859-7868 between the pad and `bl0`'s metal, open poly west; piece 2, at L0, L1 and L2,
the west edge line x 7716-7718 from the body to y about 16334 in both metal shots and absent from the clean shot, one bar of
6 px between, no other metal on the pad; piece 3, one `vss` metal round the contact, chip 2's dim spot bright in chip 1, the
patch south-east ground, `sameconn.py 9e374795` identical; piece 5, the window's outlines about 10 px on each side, the
darker west side a gap of 4-5 px to the L-metal's edge line, field above and below, no poly; piece 4, the tool's lists rerun
(174 pieces and 122 ends with the new rectangle), all eleven pads with metal on both drawn sides, 8 of the 25 one-chip
stretches and 8 both-chip ones rerun, the arm y 16614, the diagonal at (8791,17062), two free-end gaps, cuts every 30 px for
undrawn metal (26 hits, all pad edges or lines a few px off), `tools/eof_marm.py --all` (no hit in the region).

Findings, both geometry only, both confirmed:

1. **The rail's east edge beside the contact** (x 8377-8385, y 17250-17258): the new rectangle's east side followed the
   active area's outline (in the clean shot too); the rail's own edge line (x 8386-8390, both metal shots, not in the clean
   shot) runs straight on from the upper piece to y about 17258, so the drawn metal was up to 8 px short. Confirmed
   (`tools/t.sh bc3 px.py row` at y 17210, 17240, 17250, 17256, 17262, 17266: "Run 7"). Fixed: `M 8360,16300 y17258 w=44`
   (was y 17250), in `trace/eof.txt`, a commit of its own. Does not change a connection.
2. **R53's coverage**: the notes named this file's placed cells as outside the inventory and not `eof`'s three copies of
   `tl1`'s cells (l16, l17, l18); l16's thin metal is drawn about 10 px east of its body and is continuous by its edge lines.
   Confirmed (`trace/eof.txt` 1428, 2358, 2548; `eof`'s comment at 1426). Fixed in the notes ("Run 7", what R53 does not
   cover; Not done). No shape changed. Does not change a connection.

Not checked by the reviewer: 17 of the 25 one-chip stretches, most of the 122 ends and of the 163 ring stretches (sampled);
`follow.py`, `opendiff.py`, `unsure.py`; the arm scan for `bl0`, `regs`, `tl4`, `trunks`; l17's and l18's cell metals but by a
brightness test; undrawn features but at 1.2x in the metal shot; at piece 2 the body on y 16336-16362, seen in neither chip.

After the fix: `tools/t.sh bc3 sameconn.py 76ca4f5d`: `connections identical`; `.venv/bin/python tools/sameconn.py 76ca4f5d`:
`after   2580 nets, 5421 transistors, 0 errors, 0 warnings`, `connections identical`.

Round 8 (at 76ca4f5d): no findings that change a connection.

**Round 9** (full review of run 8's batch, 2026-12-27, recorded 21:22 +0000; one fresh agent on Claude Fable 5.2, at commit
54fb59e2). A batch of four re-read pieces (R35): the two load ties of each of `eof`'s copies l16, l15, l17 and l18 of `tl1`'s
latch cells (`trace/eof.txt`, commit f8b9ae97).

What it was told to suspect: at each of the eight boxes, whether the diffusion really enters (the strip ending at its own
edge line short of the box) and whether the poly really enters; at l17 and l18 the upper box's south side (the strip's line
only a little shallower under the box) and the lower box's one flank, and which shots can be trusted in the open; at l15
and l16 the mirror, the thin metal 6 px off the mirrored place, the die-east third of each box outside the protected
margin, the tab in the open, a contact of the thin metal on a box; chip 1's dark bar at l15; a firm `P` crossing a `D`
outside its `B`; anything left out near the ties.

What it checked, mostly by 1-2 px text maps of its own with nine views (3.6x: `cache/scratch/bc3/review-9/l17_nt.png`,
`l18_nt.png`, `l16_nt.png`, `l15_nt.png`): the extraction (`sameconn.py 8710bc6d` identical; every transistor's place, W, L
and kind the same in its own extraction of both trees; the eight equations as claimed and FIRM, 1,496 of 1,648; no firm `P`
across a `D` outside its `B`); l17 and l18 in both metal shots and chip 2's stripped shot, every cut against A, B and
`lat4` (the upper box's U inside the strip: line y 16808-16810, 73-81 against 127-156 on the flank; the lower box's east
band one minimum of 11 px, 37-45, against 16 px with a hump at the certain bar / field / strip junction 15 px east; the
stripe's tint in chip 2's stripped shot the strip's, red minus green about 12 against 0-2 for ground); l15 and l16 in the
clean shot against `tl1`, `tl1n`, `tl1s` and `lat2` (upper saddle 126-143 against 126-147; lower 111-119 against 115-131),
the tab in chip 2's shots against the open copies; each box within 3 px of its ring, the bars to their plates, outline or
field on every other side; no metal over l17's or l18's ties; at l15 and l16 no pad, the thin metal's east edge line
(x 8652-8654) straight across the boxes' rows, no green hole on its centre line, the green strip x 8636-8640 outside the
box's west outline.

Findings: none. Three observations, each checked by the tracer in the photos and written into "Run 8", Ambiguities: a
green or neutral stripe of 4-5 px in chip 1's fringed stripped shot in the top band of l17's upper tie, where the other
copies are red over green (Ambiguity 6: not decisive, no control passes there; chip 2's two shots have one flat band);
chip 1's metal shot black over l17's upper bar, so that bar and band rest on chip 2 (Ambiguity 4); the "blot" at l15 is
mostly the thin metal dark over the bar in chip 1, at l16 too (Ambiguity 4, corrected). No shape changed.

Not checked by the reviewer: poly through any box's top band (no shot shows it); the upper entries and lower saddles of
l15 and l16 in any shot but chip 1's clean one, and the die-east third of those boxes there; the cells' own thin metals
(R41, not in the batch).

Round 9 (at 54fb59e2): no findings.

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
