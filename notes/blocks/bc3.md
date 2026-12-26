# bc3: bottom-centre random logic (x 7000-9000, y 16300-18550)

Trace: `trace/bc3.txt`. Scratch: `cache/scratch/bc3/`. Coordinates are metal-shot pixels.

## Status

2026-12-26 10:30 +0000 (Tom Seddon, run 3, on Claude Fable 5.2). **The region x 7000-9000, y 16300-18550 has nothing undrawn that
can be seen** (run 2, 2026-12-17, Matt Godbolt: views at 0.65x of the whole region with every package's trace outlined, and
`tools/undrawn.py` on x 7440-7960). This file holds the gate column between the rails RL2 (VCC, x 7470-7520) and RL3 (VSS,
x 7641-7691) with its continuation north into `bc1`'s region: the **light pen synchroniser**, three D latches and two pairs of
inverters from the flag `lp_flag` to the strobe of R16's and R17's latches (31 transistors, "The gate column" below), the inverter
that makes its clock `bc3_w17605` = NOT `ck_out` (2 transistors), a capacitor on one node, and the two VCC rails to the supply
plane. No uncertain item except the cell `tl5_inv`'s own tie items, which lie under a firm tie. The rest of the region is in
`trace/eof.txt` and `trace/bl0.txt`. **Run 3: re-read item R16 for what `trace/eof.txt` draws in the region** (29 channels) **and for
this file's 24 channels south of y 16290**, and for the 31 of the cells placed there from `tl1` and `tl5`: every one is a channel as drawn; nine shapes resized, 3 to 14 px, no connection changed
("Run 3" below). Reviewed: rounds 2 and 3 (run 2), round 4 (run 3).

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

Nothing undrawn is seen in x 7000-9000, y 16300-18550, and R16 is done here for `eof`'s channels and this file's. Left, none of it
this file's geometry:

- the uncertain ties (`?` items) in `eof`'s copies of `tl1`'s latches and inverters in the region's right half (x 8380-8680,
  y 16430-17440) and at the two units `eof_sdrv` (x 7260-7315, y 16530-16550 and +325): R12's, not read in run 3;
- a dark-outlined box without a poly on the drain of `eof`'s piece `g174`, (8253-8283, 17373-17407), not drawn;
- `bc1`'s row, group (2): column A below y 16000;
- run 3 did not read: the pads (poly squares under contacts), the insides of buried-contact boxes, what `bl0` draws in the region
  (the gate column under the rail x 7292-7342), and shapes that lie 3 px inside their edge lines (listed in "Run 3", Left as drawn).
- R16 for `eof` goes on in the small places `tools/bc2_r16eof.py` lists (`busl` north, the die marking, `tlb`, `cdp2`, `mra`, ...).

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
