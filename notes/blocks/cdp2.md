# cdp2: central datapath, rows y 5700-8450 (x 7600-10850)

Trace: `trace/cdp2.txt`. Scratch: `cache/scratch/cdp2/`. Tools: `tools/cdp2_pt.py`
(colour at points, both chips; used to test for contacts), `tools/cdp2_map.py` (text map
of colour classes), `tools/cdp2_lines.py` (follow a horizontal poly line by colour),
`tools/cdp2_mo.py` (stripped shot with the metal outline), `tools/cdp2_cls.py` (false-colour
class map), `tools/cdp2_reg.py` and `tools/cdp2_cmont.py` (registration of the clean shot
against the metal shot), `tools/cdp2_w.py` (sharpened panels with the metal outline). `tools/rdp3_sharp.py` (unsharp
mask) at 3.3-5x on a median composite (`--comp cdp2_a`) is what made the junctions readable.

## Slice tags and array columns

**Tag sK of this block is array column cK** (K = 1..7; column c0, x 7605-7995, has no
cell in these rows). The column formula x = 7605 + 390.3 N gives the *left edge* of the
wide VSS rail of column N (c4: 9166); the first run's "VSS at x 9184 + 390 k" is the
*centre* of the same 46 px rail (s4: x 9161-9207). The two agree to 5 px: no conflict.
The numbering is also cdp4's (its s2 rail x 8381-8427 is this block's s2 rail at
x 8403). The rail at x 10744 is a ninth one, right of c7; it carries the pull-downs of
s7's cells. Rows A and B1/B2 occupy c3..c7, row C c1..c7, row D c2..c7.

Bit order (believed, from the direction of the chain in rows B, see Logic): **s3 is
the most significant of the five compared bits, s7 the least.**

## Status

State at the end of run 11, 2027-01-02 (159 transistors, 123 nets in `trace/cdp2.txt`; extracts clean; **no `?` item is
left in the file, and no item of the Re-read list that names it is open for it**).

- **Traced, nothing open in them**: row A (R11, five latch bits s3..s7), row C (R10, seven latch bits s1..s7),
  channel 1 (x 8480-10850), the chain output's line of channel 2, the supply rails.
- **Rows B1/B2, the 5-bit comparator of R10 with the row address**: one cell, five copies (and five more in `cdp1`'s
  rows D and E, the comparator of R11, placed by `trace/cdp1.txt`). The cell holds no `?` item: the join of `_p1` and the
  load ties were read firm on ten copies (commit b91d59f1; corrected here in run 6, this line still called them marked).
  **The chain input is VSS** (piece `cin`): no enable.
- **The logic left of rows B** (x 7645-8750): the inverter `ga`, the two series gates `gl`, `gu`, the load `gh`: all
  firm since run 7 (`ga`'s two boxes are buried contacts, by the five copies of its build in `rax`; `gh`'s tie is read
  on three points that agree, with the poly inside its entry band not seen).
- **The slice-0 position above it** (x 8330-9075, y 4757-5800, in `cdp1`'s region): the latch `s0l` (firm), the load
  `hl` of `cdp2_w7128` (firm).
- **Row C's two outputs to the west** (piece `r10`, firm): R10's bit 5 is `r10_b5_q`, bit 6 is `r10_b6_q`.
- **Track c has no contact on the q drain** in any copy of the latch cell (piece `r70`): the HSYNC latch's set line
  `tc2_sr_s` is the R2 match `h_eq_r2` (firm since run 7: the thin metal north of the cell is one line over piece
  `gl`'s and `gu`'s tabs).
- **Re-read item R6 is done for this file** (run 3, 2026-12-24): every rail, bus line, track and thin metal of the file
  re-read along its whole length. One connection changed: **track b ends on its pad at the top of row C** in s3..s7; the
  cell's metal at its place over row C is a piece on nothing (`cdp2_c_s#_bfloat`). Two rail stretches that no file drew
  are drawn (slice 1's VSS and VCC through channel 2). Everything else is one metal each, as drawn.
- **Re-read item R22 is done for the latch rows** (run 4, 2026-12-28): the write pass transistor of `cdp2_lat` is 64 wide,
  not 36, in all twelve copies (its land widens east of the bus line metal in the open and crosses the gate there); the
  two pull-downs and the two load strips lie on their edge lines as drawn. A size only; no connection changed.
- **Re-read item R22 is done for the rest of the file** (run 5, 2026-12-30): the ten pull-downs of the comparator cell
  `cdp2_cmp` (five copies), the five of the logic left of rows B and the four of the latch `s0l`, each read along its
  gate band against its edge lines. **One size changed: the comparator's series pair under gates `ne` and `p1` is 64
  wide, not 48** (ten transistors; the column had been drawn between the margin lines of two metals in the clean shot).
  Everything else lies on its lines as drawn (within 7 px). No connection changed.
- **Re-read item R11 is done for this file, and for `trace/eof.txt`'s two contacts in this region** (run 6, 2027-01-01):
  the 25 contacts that two metal items reach (five cases) and `eof`'s pads (8726,6176), (8727,6717) are each read at
  their place; every second metal is on its pad, as drawn. The VSS land of `cdp2_cmp` is drawn 18 px wider (an outline).
- **Re-read item R101 is done for this file** (run 6): the bus lines run through their pads at y 7789 and on south, all
  seven; track b arrives at its pad at the top of row C from the north and ends there (s3..s7), and runs through or ends
  at each of its pads in channel 1 as drawn; q's metal ends on its pad in row A, with open poly between it and the cell's
  piece of track c. All as run 3 drew them.
- **Re-read items R12, R90 and R96 are done for this file** (run 7, 2027-01-01): its seven `?` items are each read at
  their place and drawn firm ("Run 7"): the hold device's strip in the latch cell (twelve copies, `rdp3`'s tests), the
  two boxes of `ga` and the thin metal over its output box, the two stretches of the thin metal on x 8336, and the tie
  of `cdp2_b_hl`'s load. No connection changed.
- **Re-read items R54 and R55 are done** (run 8, 2027-01-02; "Run 8"): the through line of piece `ga` (`rst_b`) is one
  metal from the pad (7987,6845) to the pad (7878,8315), with no arm, no contact and no pad on the way; the row y 6845
  west of the knot is one poly from the pad (7335,6845) to its turn south at x 7808-7828 (`rst_cnt`), and there is
  field on y 6845 under `eofw`'s metal (x 7830-7850), as `busl` run 19 corrected it; the chain output's row y 6888
  begins at x 8672, and nothing lies on y 6888 between the knot (x 8090) and there but the pad (8552,6886) of the chain
  input. No connection changed; the south pad and the line's two horizontal legs are drawn onto their places.
- **Re-read items R68, R73, R74, R66 and R71** (run 9, 2027-01-02; "Run 9"): every vertical metal west of s3 lies
  where it is drawn across channel 2's rows, and no metal there is in no file (R68 is done with it); the latch cell's
  two metal pieces that are on nothing (track b's and track c's) have no arm, pad or contact in any of the twelve
  copies; the 27 long rows of the file are straight under all 124 rail crossings and of the layer drawn; the free poly
  ends and strip ends of the two cells are free, with field beyond each. One outline changed: node o2's strip in
  `cdp2_cmp` ends at y 7245, not y 7262 (ten copies), and the q metal of row A ends at its pad's ring, y 6062 (five; found
  by the review). No connection changed.
- **Re-read items R81 and R103, and the rest of R66 and R71** (run 10, 2027-01-02; "Run 10"): the box of `cdp2_cmp`
  where `_p1` and o2's load plate are joined is read again at its ten copies without the band's width (the sliver in
  the north band is not field by its tint, against a seen field between two lines elsewhere in the file; the plate is
  seen inside the box on the south): both joins stand. The end copies of rows A, C and B are as the middle ones except
  the VSS lands of the latch rows: a smaller land with a square hole at a row's west end (cells `cdp2_lat_vss`,
  `cdp2_lat_vssw`), a land 21 px shorter with a round hole east of s7. The five free ends left outside the cells are
  free (the pass gate's row in `s0l` ends 7 px short of the foot that was drawn: taken out). No connection changed.
- **Re-read items R28 and R33** (run 11, 2027-01-02; "Run 11"): the eight places where a wire of this file crosses
  into another block are each one wire for 100 px on both sides of the port (`db_b6`'s thin metal is dim for 45 px
  over the east end of piece `ga`'s gate row, 25 px south of its port, and has no contact there); the three gate columns
  read under rails with `tools/railprof.py` (`ga`, `gu`, `gl`) are as drawn, run for run, and what that tool called
  diffusion north and south of them is field. Four outlines moved (`db_b6`'s metal onto its body, the feet of the two
  columns, one box edge). No connection changed.
- What it does (believed; the equations are the extraction's, the reading of `cdp2_w7128` is not traced):
  `cdp2_w7272` is high while RA >= R10; `cdp2_w7128`, the line of the comparator of R11 in `cdp1`'s rows D
  and E, is high while RA <= R11; `cdp2_w7092` = their NAND is latched by `ral_stb` (the RA latches' strobe), and
  the latch's output `tc2_r5718` is an input of the cursor's NOR `bc2_w15739`: low while the raster is in the cursor.

## Conventions

- Master slice **s4** (VSS rail x 9161-9207, VCC rail x 9375-9425). Offsets from
  findcell: s3 -390, s4 0, s5 390, s6 780, s7 1170 (row C: -1171, -781, -391, 0, 390, 781,
  1171 for s1..s7).
- Rails: **VSS = the wide rail at x 9184 + 390k, VCC = the rail at x 9400 + 390k**
  (by the loads and pull-downs of rows A and B).
- Colours in the clean shot here (measured, `cdp2_pt.py`, `larr_px.py`). Under metal:
  poly over field salmon (221,164,120), **poly over a channel brighter (240,172,124)**,
  diffusion tan (196,178,134), field pink (195,117,126). In the open: poly dark orange
  and textured (over field and over channels alike), field khaki, diffusion mauve to
  light tan (not separable from field by colour: use the outline, and the metal shot,
  where open poly is orange-brown). The first run's contact test (greenish, speckled
  patch, s.d. over 12) also fires **where a metal line steps onto or off a poly block**
  and down the middle of the wide rails, so by itself it does not prove a contact; a
  contact also shows as a ring with a pad in the metal shot.
- **Metal looks narrow (an 8 px bright streak) where it runs over a poly block**, in
  both metal shots. It is not interrupted: the clean shot is protected (smooth salmon,
  tan) over the full width of the line there. This applies to the bus line at y 7180-7265
  and 7335-7372 (first run: "interrupted") and to track b over the latch's n2 load.
- Small dark rings on a poly line where it passes the gap between two metal lines
  (for example 9222,7248; 9275,7150; 9307,7392) are the metal-gap artefact, not contacts.
- Registration of the clean shot against the metal shot, checked on five contacts of the
  row B cell (`tools/cdp2_cmont.py`): within 2 px.

## Inventory (rows, top to bottom)

| y | What | Slices | State |
|---|---|---|---|
| 5720-6060 | channel 1: horizontal poly lines at y 5826, 5870, 5913, 5956, 6000 (long), 6042 and 5783 (short), pads at y 5740; they feed the through tracks; row A's q tracks cross them | - | traced between x 8480 and 10850 |
| 6020-6345 | **row A: five static latch bits** `cdp2_lat` | s3..s7 (x 8790-10745) | traced |
| 6000-6310, x 7700-8300 | random logic left of row A | - | not traced |
| 6314-6334 | row A's load strobe `wr_r11` (poly, loops through every cell) | - | traced inside the row; ends not followed |
| 6350-6900 | channel 2: 13 horizontal poly lines, pitch 43.3, at y 6366, 6410, 6456, 6498, 6542, 6584, 6626, 6672, 6714, 6756, 6802, 6844, 6888. Per-slice metal lines and rails cross over them | - | the chain output's line y 6888 here (east of x 8672); the others by `busl`, `amrw`, `slbus`, `fld`, `eof`, `bw` (Ports) |
| 6940-7480 | **rows B1/B2: 5-bit comparator**, cell `cdp2_cmp` (row C's register against the through tracks) | s3..s7 | traced |
| 6948-6966 | `cdp2_b_hl`: diffusion line along rows B, x 8705-10762 | - | traced; its metal exit at the left followed to y 7400 |
| 6900-7480, x 7900-8750 | irregular logic left of rows B | - | not traced |
| 7500-7825 | **row C: seven static latch bits**, same cell as row A (dy 1476; dx -1171, -781, -391, 0, 390, 781, 1171) | s1..s7 | traced |
| 7830-8030 | channel 3: five horizontal poly lines (y 7843, 7886, 7930, 7973, 8017); at the left (x 7650-7800) they turn down; only the bus lines and the rails cross it | - | not traced |
| 8040-8450+ | row D: large cell, six copies (s2's differs at the top), continues below y 8450 as cdp3's row A | s2..s7 | not traced |

Per-slice vertical metal in channel 2 (measured at y 6542/6563, master slice): VSS rail
x 9165-9205, line a x 9243-9252, a line at x 9333-9340, VCC x 9378-9402, a narrow line
at about x 9411-9420. Nothing between x 9423 and 9550.

## Logic

### Row A: five static latch bits (traced)

Cell `cdp2_lat`, master s4 at x 9160-9560, y 6020-6345. It is the cell of rdp3's row AR
(`rdp3_lat`) turned upside down: x' = x - 5379, y' = 19351 - y maps every feature of
that cell onto this one within a few px. Each feature was nevertheless placed from this
row's photos. Six transistors:

```
a   <- bus    pass transistor T1 (64/23 at 9260,6278; drawn 36/23 until run 4, 2026-12-28), gate wr_r11
n2  = NOT a   pull-down T2 50/22 at 9243,6175; load 16/51 at 9345,6224
q   = NOT n2  pull-down T1' 53/22 at 9534,6226; load 28/54 at 9445,6266
a  <-> q      hold device 15/83 at 9390,6120, gate tied to VSS
```

- **Bus** `db_b(7-K)` in slice K: vertical metal x 9238-9254 (16 wide), runs through the cell
  top to bottom. Contact (9244,6313) to a land; the strip from the land goes up through
  the strobe gate and ends on a buried contact (9226-9264 x 6208-6230) to the poly that
  runs up under the bus line (gate of T2, node a) and on to the right (y 6119-6139) to a
  second buried contact on the feedback land (9300-9346 x 6110-6138).
- **Strobe** `wr_r11`: one poly line, y 6314-6334, through the whole row. In each cell
  it turns up at x 9196-9219, crosses the strip at y 6266-6289 (T1's gate) and comes
  down at x 9298-9320, so the bus contact sits inside the loop. All five bits load
  together when it is high. The line runs on to the right past s7 (seen to x 10884 at
  least); at the left it reaches about x 8520. Ends not traced.
- **Loads**: both hang from the VCC land (9334-9412 x 6251-6302, contact 9378,6276).
  Load of n2: strip x 9337-9353 up to the n2 land; gate block 9322-9370 x 6198-6250,
  tied to n2 through the tab and the buried contact at 9281-9313 x 6183-6211. The same
  poly runs on under the VCC rail (x 9366-9398), right along y 6166-6189 and down at
  x 9523-9545 as the gate of q's pull-down. Load of q: strip y 6252-6280, gate block
  9418-9472 x 6203-6292 whose upper half is a contact pad; tied to q by a tab onto the q
  drain (buried contact 9476-9504 x 6203-6240) and, through the strap (contacts
  9446,6223 and 9460,6135), to the output land 9436-9490 x 6110-6160.
- **q's pull-down** has its source on the *next* slice's VSS land (x 9550-9611); s7 uses
  a sixth VSS rail at x 10744.
- **Output**: output land -> buried contact 9495-9524 x 6106-6133 -> poly strip up to a
  contact (9508,6044) -> metal x 9499-9519 going up out of the cell. q is in the same
  sense as the bus.
- **Track c** (metal x 9499-9519, y 6084-6338): passes over the q drain with **no contact** (corrected 2026-12-17,
  piece `r70`; the first run read a long narrow contact from a speckled strip in the clean shot). Its lower
  end lies over the strobe line with **no contact** (plain poly colour, s.d. 4-8, in all
  five slices, against s.d. 13-27 on the three known poly contacts of the cell). A dark
  line crosses the metal at y 6073-6082 between the output contact and the track; the metal
  is drawn cut there: the track is a piece on nothing, or, if it is not cut, the end of q's metal.
- **Track b** (metal x 9325-9347) is a **through track with no contact in the cell**
  (second run; the first run read a contact to the n2 land at 9337,6184 and a second
  metal piece contacted to the VCC land at 9338,6276; Ambiguities 3). It runs from
  channel 1 down through the cell, looking narrow over the n2 load (y 6191-6246), on
  through channel 2 and rows B to row C, where it ends on a pad north of the cell (corrected 2026-12-24, "Run 3": the
  cell's metal at this place in row C is a separate piece on nothing). n2 is used only inside the cell.
- **Hold device** (same structure as rdp3's AMB-1, same reading adopted): the poly band
  along the cell top (y 6082-6103, contact to the VSS rail at 9182,6096, confirmed by
  the contact test) widens under the VCC rail into a block (9348-9431 x 6083-6142) over
  a diffusion strip (y 6113-6128) that joins the feedback land (node a) to the output
  land (q). Vertical colour profile under the rail: poly over field 6084-6104, dark edge
  6106-6112, brighter "poly over channel" 6114-6126, dark edge 6128-6134, a thin poly
  overhang 6136-6140. In the open gap at x 9360 the poly is continuous over y 6086-6130.
  A gate at VSS only makes sense for a depletion device: a weak q -> a feedback that
  the bus overpowers while the strobe is high. Believed, not provable from the photos:
  the implant. The strip is drawn `?D`, the device is marked `A kind=hold`.
  (2027-01-01, run 7: the strip is read at both ends in all twelve copies and drawn `D`; piece `hold`. The implant is
  still believed.)

All five instances compared (cellcheck, both layers): s5, s6, s7 identical (0-3 % bad
blocks); s3 differs only above the cell (y 5985-6105), by the channel-1 wiring below.

### Channel 1: where row A's outputs go (traced)

Each crossing of a track with a poly line was tested with the contact test
(Conventions); the contacts listed are the only ones, and each also shows as a ring in
the metal shot.

| Slice | q (track c, x 9509 + 390(K-4)) | through track b (x 9336 + 390(K-4)), net `cdp2_trk_sK` |
|---|---|---|
| s3 | up to a contact at (9118,5740) | contact (8943,6044) to **line 6042**; top end contact (8943,5782) to a poly jumper (y 5783) that runs right to a contact (9332,5782) on the metal that comes down in s4's column from above y 5700 |
| s4 | up to (9508,5740) | starts at contact (9332,5869) on **line 5870**. Line 5870 also has a contact at (9463,5869) to a short metal link up to (9463,5782), from where a poly goes up out of the region at x 9463 |
| s5 | up to (9897,5740) | contact (9725,5916) on **line 5913**; runs on up to a contact at (9725,5740) |
| s6 | up to (10287,5740) | contact (10113,5958) on **line 5956**; up to (10113,5740) |
| s7 | up to (10677,5740) | contact (10502,6000) on **line 6000** (which ends there); up to (10502,5740) |

- So every bit sends q upward, and every through track has a contact to one long poly
  line of its own (s4: 5870, s5: 5913, s6: 5956, s7: 6000, s3: 6042) and also runs on
  upward (the pads at y 5740 lead, in poly, to the right and up across y 5700: seen at
  1x only, drawn as `?P` pads). **The five long lines carry a 5-bit value that is
  distributed to the comparators**: the tracks take it down to rows B (compared with
  row C's register) and up into cdp1's rows (where row A's q also goes). Which end
  drives the lines is not established here.
- Lines 5870, 5913, 5956 run on to the right past x 10850 and all four (with 6000) to
  the left past x 8480, where they jog up-left around the s2 VSS rail (x 8377-8427)
  and continue towards x 8150 at about y 5885, 5910, 5933. Not followed.
- Line 6042 (s3's n2) runs left to a contact at (8335,6042) on a metal line going down
  into the logic left of row A.
- **Line 5826 is not connected to row A.** In s3 an extra metal line e (x 8892-8908) has
  contacts to it at (8900,5825) and to a poly pad at (8900,5739), from which a poly
  band runs right to x 9086 and (seen at 1.4x) turns up across y 5700. Below the line
  e runs on as a stub to y 6115, where it ends over field just above the node-a poly of
  s3's latch: pink field colour under the end, no green speckle, metal ends 4 px short
  of the poly band in both metal shots. Named `rax_o4`.
- The bus lines cross channel 1 without any contact and leave the region upward.

Believed: a 5-bit register written from five bus lines when its strobe is high; its
outputs q feed a comparator in the rows above (cdp1), against the same 5-bit value that
rows B compare with row C's register. Which register it is is not established.

### Row C: seven more latch bits (traced)

`findcell` with the core of the row A cell finds seven copies at dy = 1476
(scores 0.92-0.94), and `cellcheck` on the core (master y 6080-6345) gives 0-6 % bad
blocks in both layers. The cell was therefore split: `cdp2_lat` is the core (everything
below the grounded band), `cdp2_lat_top` what joins it in row A, `cdp2_lat_ctop` what
joins it in row C. Nets of row C are R10's bits, slice K = bit 7-K: `r10_b#_a`, `_n2`, `_q`.

Tested in all seven slices (contact test): track b's contact to the n2 land, the long
contact of track c on the q drain, the band's contact to the VSS rail are there; track
c's lower end over the strobe line has no contact.

- Strobe `wr_r10`: poly line y 7790-7810, loops through the seven cells as in row A.
  By colour it runs from about x 7650 to past x 10885. Ends not traced.
- Top of the cell, s3..s7 (identical, cellcheck 0-6 %; from a 7-instance composite
  `--comp cdp2_ctop`): the **output q leaves upward in poly** (x 9502-9520, no metal, no
  contact) and crosses y 7425 into row B2. **Track b** (the through track, not n2) has
  a contact at (9334,7517) to a poly that runs right under the VCC rail (y 7506-7526)
  and then up at x 9453-9474 across y 7425: this is how the track's signal reaches the
  comparator's gates. The metal of track b comes down from rows B and **ends on that pad** (corrected 2026-12-24,
  "Run 3": until then it was drawn on into the cell's metal). The bus line runs on
  up: it is the same line as row A's.
- Top of the cell, **s1 and s2 are different** (traced from two views at 2.9x, every
  crossing tested, no contacts): the outputs leave **to the left** in poly. s2's output
  poly (x 8720-8740) turns left at y 7463-7481 (line L1) and runs across s1; s1's
  (x 8329-8349) turns left at y 7504-7522 (line L2). Both run on left of x 7990, where
  they join the bundle that bends down at x 7700-7950 (not followed). In s1 the metal
  on the track-c column also runs on up past y 7395 (q of s1 in metal), and so does
  track b (`cdp2_trk_s1`, a through track: where it comes from is not followed). s2's
  track b ends at the cell top (`cdp2_trk_s2`, an unused piece). Both bus lines jog right at y 7510-7528 (s1: x 8075 -> 8118, s2: x 8465 ->
  8535) and run on up; s1's jog lies on top of L2 without a contact.
- Bus lines: in s3..s7 the row C bus line is the row A bus line (one metal line per
  slice from above y 5700 to below y 7821; `cdp2_c_sK_bus` is an alias of
  the bus lines `db_b#`). The first run saw it "interrupted" inside row B2 at y 7190-7240 and
  7317-7371: there it runs over poly blocks and only looks narrow (Conventions). s1 and
  s2 have their own lines (`db_b6`, `db_b5`).

Believed: a 7-bit register of which two bits (s1, s2) are used to the left of the array
and five (s3..s7) are compared in rows B with the 5-bit value on the through tracks.
That 5 + 2 split fits **R10** (cursor start raster in bits 0-4, blink mode in bits 5-6)
better than R4, R6 or R7. A guess from widths only: the strobe `wr_r10` has not been
followed to a select line.

### Channel 2 (surveyed, tested; line 6888 traced)

13 poly lines at y 6366 ... 6888. In slices s3..s7 the per-slice metal over them is: VSS
rail, bus line (x 9243-9254), the through track b (x 9326-9346), VCC rail (x 9379-9421,
with a dark line down its middle). Every crossing of the bus line, track b and x 9415
with the 13 lines was put through the contact test in s3..s7 (first run): all plain
poly, **no contact**. So in the sliced part channel 2 only passes through.

**Line 6888 is the comparator's chain output** (`cdp2_b_s7_x`): s7's x comes up in poly
at x 10806-10817 (under a narrow metal line that is not connected to it) and joins the
line, which runs west across the whole array and turns down at x 8672-8692 to a pad with
a contact (8683,7018) to a metal line going down at x 8685 (overlay-checked). The
contact at (8548,6885) that the first run noted sits on a separate pad beside the line
(the chain input's, piece `cin`: VSS). **The line begins at x 8672** (run 8, 2027-01-02): west
of it y 6888 holds only that pad and field as far as x 8090, and west of x 8086 the row on
y 6888 is `rst_cnt`'s U round the pad (7987,6845) (`busl`, piece `ye`), another net. The line
y 6845 of the sliced part is `rst_cnt`.

### Rows B1/B2: 5-bit comparator (traced)

Cell `cdp2_cmp`, master s4, x 9150-9640, y 6940-7480, placed at s3..s7. `cellcheck` over
x 9215-9605: 1-4 % bad blocks against the master in both layers for all four other
slices. The strip x 9120-9225 (the cell's own VSS rail) differs in s3 only: s3 has no
VSS land at y 7010-7066 (that land takes the neighbouring slice's strip, so the cell
owns the land under the rail to its *right*). The ninth rail right of s7 has the same
lands and contacts as the others (seen). 14 transistors per slice:

| Net (tag = slice) | Gate | What |
|---|---|---|
| `cdp2_b_sK_y` | NOR(q, t) | pull-down gated by t at 9466,7344 (41/21) beside the VSS tab land (contact 9506,7340); pull-down gated by q at 9553,7344 (43/20) under the *next* slice's VSS rail; load 20/57 at 9376,7334 |
| `cdp2_b_sK_ne` | NOT(q.t + y) = q XOR t | t (70/20 at 9464,7452) and q (69/19 at 9511,7452) in series from the node to the next slice's VSS land; y (32/14 at 9253,7431, under the bus line) to the own VSS land; load 30/43 at 9284,7303 |
| `cdp2_b_sK_x` | NAND(ne, p1) | ne (48/18 at 9509,7091) and p1 (48/16 at 9509,7134) in series from the VSS strip; load 22/57 at 9472,7203 |
| `cdp2_b_sK_p1` (its driver, called o2 below) | NOT x of the slice to the left (s3: NOT `vss`, i.e. high) | pull-down 35/20 at 9238,7212; load 32/61 at 9314,7230 |
| `cdp2_b_hl` | wired, row-long | in each slice pulled to VSS through p1 (133/23 at 9358,6984) in series with y (133/26 at 9358,7027) |

q = `r10_b#_q` (bit 7-K), the row C latch output (poly up at x 9511); t = `rax_o#` (bit 7-K), the
through track of the column (tapped in row C's top at 9334,7517, poly up at x 9463).

    y(K)   = NOR(q(K), t(K))
    ne(K)  = q(K) XOR t(K)
    x(K)   = NAND(ne(K), p1(K))
    o2(K)  = NOT x(K-1)            o2(s3) = NOT cin, cin = vss (piece `cin`)
    hl     : pulled low when p1(K) AND y(K) in any slice K

**p1(K) = o2(K)**: marked, one `?P` per slice (Ambiguities 6, re-read 2026-12-17; until then not drawn), where
p1's poly steps down onto the buried-contact box at the end of o2's diffusion arm. With it:

    p1(s3)  = NOT cin              p1(K+1) = p1(K) AND ne(K)
    x(s7)   = NOT( NOT cin AND ne(s3) AND ne(s4) AND ne(s5) AND ne(s6) AND ne(s7) )
    hl      = low when NOT cin and, for some K, ne(j) for every j left of K and q(K) = t(K) = 0

Reading (believed, depends on the polarity of the through tracks, which is set where
the long lines of channel 1 are driven): if the tracks carry the complement of a value
N, then ne(K) is "bit K equal", the chain is "all bits to the left equal", y(K) is
"N has a 1 where the register has a 0", and

    x(s7) = NOT( enable AND N == register )         enable = NOT cin
    hl    = NOT( enable AND N >  register )         with s3 the most significant bit

an equality output and a greater-than output of one 5-bit comparison. If the tracks
carry N true the same hardware gives "N == NOT register" and no magnitude, which is
why the first reading is preferred.

How the nets are made (coordinates of the master):

- `hl`: one diffusion line y 6948-6966 from x 10762 (it ends under the ninth VSS rail,
  no contact there; rails cross it without contact: flat tan under the VCC rail and
  track b, s.d. 3-5) to a land left of s3's rail (8705-8752 x 6935-6975) with a contact
  (8727,6951) to a metal line x 8715-8735 that goes down to about y 7400 (Ports). In
  each slice the stack hangs from it: bar 1 (poly y 6972-6995), strip y 6998-7012, bar 2
  (y 7014-7040), VSS strip y 7048-7070, which runs on to the right under m4 to the VSS
  land under the next rail (contacts 9537,7030 and 9570,7030). Profile at x 9333: tan
  6952-6968, bright poly 6976-6990, tan 7000-7012, bright poly 7020-7032, tan 7044-7066.
- `p1`: bar 1, joined at its left end (the boxed piece 9266-9290 x 6968-6998 is bar 1 in
  the open between the bus line's protected margin and the diffusion edge at x 9290,
  which runs on down to y 7072: no buried contact) to the poly under the bus line
  (x 9240-9262, y 6972-7160, over field all the way), right along y 7142-7160, a step
  down at x 9300-9310 to y 7158-7171, under track b and the VCC rail, up at x 9398-9412,
  right along y 7126-7142: the lower gate of the NAND pair, ending in a cap at x 9547.
  No contact from the bus line, m3, track b or the VCC rail (field pink between the
  poly and the cap of o2's gate, 9230-9262 x 7163-7178, measured).
- `y`: the strip under the VCC rail (9408-9452 x 7285-7400, the line seen in it at
  x 9435 is the rail-edge artefact) with a foot (9360-9452 x 7366-7400); its land with
  m4's lower contact (9465,7273), the band y 7285-7300 to the right over the VSS tab
  land, and the piece under the next slice's VSS rail (9566-9597 x 7285-7365, no
  contact to the rail). m4 (metal x 9454-9472, continuous by profile) takes it up to bar
  2's pad (contact 9463,7016). Its gate on `ne`: poly from the load block left and down
  under track b (x 9333-9352, y 7302-7403), left along y 7385-7403, down under the bus
  line (x 9246-9260). (Corrected 2026-12-17, piece `cmp2`: the neck, the load's
  block and its tie, which is at the foot (9350-9390 x 7374-7404), are firm.)
- `ne` = metal m3 (x 9280-9298) with three contacts: (9289,7096) to the pad of the poly
  line y 7082-7100 (upper gate of the NAND pair), (9289,7342) to the load's gate pad
  (9255-9308 x 7322-7365; buried contact 9226-9254 x 7336-7362 to the load's output
  land), (9288,7430) to the diffusion land (9265-9312 x 7410-7452) from which the band
  y 7442-7462 runs right under track b and the VCC rail to the series pair
  (9437-9540 x 7405-7472: ne | t | middle | q | VSS land of the next slice). m3 passes
  over o2's arm at (9292,7182) without contact (flat tan, no ring).
- `x`: diffusion below the pair (9485-9533 x 7143-7176), down into a buried-contact box
  (9506-9548 x 7186-7228: a dark-outlined box without metal in both metal shots) where
  the load's gate block ties in. The block's body (textured, 9480-9545 x 7222-7272,
  wrapped round m4's land) runs on right along y 7243-7262 under the next VSS rail and
  becomes the gate of the next slice's inverter (x 9618-9638 there). s7's runs on under
  the ninth rail and up at x 10806-10817 to channel 2's line y 6888.
- `o2`: diffusion x 9251-9279, y 7176-7262 (the dark line seen inside it at x 9262 is
  the bus line's margin artefact) with an arm to the right under m3 (to x 9305). Its
  load's gate tie is read at the box at the arm's end (9272-9306 x 7170-7197; `?P`, 2026-12-17).
- VCC: land 9345-9435 x 7185-7260 (contact about 9395,7235) with an extension down
  (9362-9400 x 7250-7302) and left under track b (9320-9368 x 7265-7300); all four
  loads hang from it. The VCC metal is drawn narrow (x 9405-9425) for y 7255-7380; it
  is probably wider there (the load block of y is protected), which changes nothing.

### The logic left of rows B: piece `ga` (2026-11-20; traced)

Under the VSS rail (x 8030-8076 here; it widens onto row C's rail at y 7430-7470) lies a diffusion
x 7975-8105 with a source box and rail contact (8043,7008) (ring and bright centre in both metal shots,
`textmap.py 8020 6990 8066 7030 3`), a gate row y 7028-7050 across all of it (`railprof.py 8015 8065 6980
7120`: diffusion, gate, diffusion, field), and the node below (y 7050-7078). (2027-01-02, run 11, R33: read again
by profiles, as drawn; the tool's "diffusion" north of the box and south of the node is field: "Run 11".)

- **The gate row** runs west to a pad (7922,7040), on which the metal x 7913-7931 from the north ends: it is
  `tc2`'s metal of `tc2_sr_q` (drawn there to y 6400), one metal down to this pad (`tl5_tracks.py v 7922
  6400 7030`: bars of 14 px or less; `textmap.py 7902 7020 7944 7062 3`).
- **The load.** East of the rail the node narrows to a neck (y 7057-7088) and widens under a poly block
  (x 8169-8205, y 7012-7110; channel about 73 wide, 37 long) to a box with two contacts ((8225,7045),
  (8222,7105)) on the wide VCC metal x 8203-8253. The block's tail runs west (y 7092-7110) and ends in a
  small heavy-outlined box (8100-8134, 7080-7104) that abuts the neck with no outline and no field
  between (review round 1: the clean shot's minimum red there is 115-140 against 85-93 on the neck's
  north edge): the load's tie, a buried contact, drawn `?B`. (2027-01-01, run 7: firm, `B 8100,7076:8136,7102`;
  piece `ga` of run 7.)
- **The output.** The node's south-west tab (7975-8020, 7076-7100; 2027-01-01, review round 16: its east outline is at
  x 8008-8012, drawn to 8010) holds a second such box, on which
  the east end of a poly row y 7076-7096 lies (an orange row ending at the box in both chip-2 shots,
  `cache/scratch/cdp2/gA3.png`, 9x): the output's buried contact, drawn `?B` (2027-01-01, run 7: firm,
  `B 7966,7070:8002,7100`, and the thin metal over it is one line with no contact). The row runs west to a pad
  (7662,7083) (a 35 px pad, ring, green hole: `textmap.py 7640 7060 7690 7104 3`) on which a metal from
  the north ends (port).
- **Two thin metals pass over the two boxes and do not contact them** (review round 1, confirmed): at
  each the metal keeps its width with no ring across it (`px.py row 7088 8096 8134 3 metal` against `row
  7200`; `row 7084 7968 8008 3` against `row 7130`), and the clean shot's centre is tan, not the green
  hole of a contact (`px.py pt 8116,7088,2 7988,7086,2 7662,7084,2 acid1b`: 184/165/104 and 136/148/109
  against 168/186/110 on the real pad of the same row); the boxes are 20 px, the pads of these wires
  35 px. One is `db_b6`'s metal x 8111-8125 (2027-01-02, run 11: its body; this said x 8107-8121) (continuous to row C's piece at y 7395, and on north). The
  other, x 7978-8000, is a through line, `rst_b`: north it ends on a pad (7987,6845) whose poly row
  comes from the west on y 6802 and steps down to y 6845 at x 7855-7868 (`trace/busl.txt`, piece `yd`);
  south it runs by two jogs (x 7950 from y 7390 to 8214) to the pad (7878,8315) in `cdp3`'s ground, an
  input of the gate cluster beside `cdp3`'s row A. (Corrected 2027-01-02, run 8. This sentence had the
  pad's row running west on y 6836-6858 to the pad (7335,6845): that pad, its row and the metal from the
  west are another net, `rst_cnt`, with field between the two rows at x 7830-7850: `busl` run 19, "Run 8".)

```
tc1_ns3 = NOT tc2_sr_q            pull-down W 130; load 74/36       (marked: both ties are ?B)
```

(2027-01-01, run 7: both boxes are firm; the equation is no longer marked by them.)

### The logic left of rows B: piece `gl` (2026-11-20; traced)

(2027-01-02, run 11, R33: this column and `gu`'s read again by profiles, run for run as drawn; the feet of the two
columns and this box's west edge drawn onto their lines: "Run 11".)
Under the VSS rail x 8375-8425 (`railprof.py 8380 8420 7040 7420`): a top node y 7259-7292, a gate
y 7293-7316, a node with no contact, a gate y 7336-7360, and a diffusion y 7361-7419 with the rail
contact (8405,7380) (ring and centre in both chips, `textmap.py 8384 7362 8424 7400 3`). The column is
x 8365-8446. The two gate rows (y 7290-7311, y 7333-7354) end rounded just west of the diffusion at
x 8350 and run on east, in the open and under the thin metal x 8525-8540 without a pad. **Row 1** runs on
under the wide metal x 8595-8645 to a pad (8682,7300) (ring and bright centre in chip 2, a hole in the
clean shot: `textmap.py 8660 7280 8704 7322 3`), on which the metal x 8675-8695 from the north ends
(`tl5_tracks.py v 8685 7040 7290`: bars only; no metal south of the pad): the metal `cdp2` drew from the
pad (8683,7018) of the comparator chain's output line 6888, `cdp2_b_s7_x`. Row 2 runs on east into
the plate of piece `gh`.

- **Load.** The top node has a tab west (y 7255-7277; open diffusion green at x 8340-8348, tan under the
  thin metal x 8328-8345, which passes over it: the metal is dimmer there but has no ring, `px.py row
  7275 8320 8356 3 metal`), a strip under a poly plate (x 8265-8320; the strip's edges show across the
  plate at y 7251 and 7281, `px.py col 8290 7236 7330 5`) to a box with a contact (8226,7276) on the VCC
  metal (`textmap.py 8200 7240 8262 7310 4`). An L of diffusion runs from the tab down (x 8322-8345) and
  west into a heavy-outlined box (8296-8324, 7298-7322) under the plate's finger: the tie.
- **Output.** The top node has an arm east from the column (x 8444-8460, y 7252-7268; the band below
  it, y 7272-7288, is field: review round 3) into a tab (x 8455-8496) with a buried
  contact (8463-8500, 7244-7273); a poly leaves it east and turns north at x 8500-8518 (orange in the
  chip-2 stripped shot, `cache/scratch/cdp2/n3.png`, 9x), runs up to y 7170 and turns west as the row
  y 7160-7181: row 2 of the gate above (`cache/scratch/cdp2/n4.png`). Drawn to x 8445.

```
cdp2_w7272 = NOT( cdp2_b_s7_x AND cdp2_w7344 )        pull-downs W 82; load 27/54
```

The gate above is piece `gu`.

### The logic left of rows B: piece `gu` (2026-11-20; traced)

The same build as `gl`, 173 px north, under the same rail: column x 8365-8446 with the top node
y 7078-7115, row 1 y 7117-7139, a node with no contact, row 2 y 7160-7181 (the output of `gl`), and a
box with the rail contact (8413,7208). Load: the node's tab west (y 7081-7105), the strip under the
plate (edges at y 7078 and 7108 across the plate: `px.py col 8290 7056 7160 5`) on west into the VCC box
that piece `ga` drew, the L of diffusion x 8322-8337 down to y 7148 (`px.py col 8330 7076 7160 6`) and
the tie box (8296-8324, 7126-7150) under the plate's finger. Two things differ from `gl`:

- **The output does not leave east.** The arm and tab east of the column (chip-2 stripped red minus
  green 15-55 at y 7087, like `gl`'s arm: `px.py row 7087 8430 8462 4 acid`) end in a buried-contact box
  (8463-8500, 7070-7101) that has only a poly cap: a closed outline in both chip-2 shots, plain ground
  between it and the poly column at x 8520 (`cache/scratch/cdp2/u2.png`, 5x; `px.py row 7060 8500 8560 4`).
  Instead the load plate's poly runs on north as a column x 8283-8298 to a pad (8290,6997) (a 35 px
  pad, green hole in the clean shot, ring in both metal shots: `textmap.py 8270 6982 8312 7022 3`,
  `cache/scratch/cdp2/u3.png`), on which a thin metal from the north ends (`follow.py 8290 6975 N`: to
  (8290,5323)). The plate is tied to the node, so that metal carries the gate's output.
- **Row 1** runs east to x 8545 and up a poly column x 8520-8545 to a pad (8530,6955) (a real contact:
  ring and bright centre in chip 1, a hole in the clean shot; weak in chip 2). **The thin metal
  x 8525-8540 that lies lengthwise on the column does not reach the pad** (review round 4): it is
  `db_b5`'s, drawn by `rde`, and turns west at y 6999 to x 8464; between its corner and the pad there
  are 37 px without metal in both chips (`tl5_tracks.py v 8532 6930 7160`: none at y 6960-6997), open
  poly there. The pad's metal is x 8503-8517, from the north (`px.py row 6930 8494 8546 4`: metal at
  x 8506-8514), stepping onto the pad from the west. It runs north without a break (`tl5_tracks.py v
  8510 6340 6950`: bars of 14 px or less) to a pad (8508,6325) (ring, bright centre, hole: `textmap.py
  8486 6300 8530 6350 3`), the west end of a poly row y 6314-6334 that runs east to a second pad
  (8680,6324) (`textmap.py 8656 6300 8702 6346 3`; view `cache/scratch/cdp2/w2.png`) and ends there: it
  is not the strobe `wr_r11`, whose poly on the same y begins 95 px further east with field between. A
  metal from the north ends on the second pad (port; the follower runs it north past y 5481).

```
cdp2_w7092 = NOT( cdp2_w7128 AND cdp2_w7272 )        pull-downs W 81; load 27/55
```

Also drawn here: the thin metal x 8328-8345 that passes over both gates' tabs (a `?M` over each: dark for
55 and 58 px; 2027-01-01, run 7: both stretches firm `M`, piece `x8336`) starts on a pad (8332,6954) (ring and centre in both chips), whose poly row y 6942-6962
goes west (port). South of y 7395 it is the metal `cdp2` drew as "q of s1" on row C's track-c column.

### The logic left of rows B: piece `gh`, the load of `cdp2_b_hl` (2026-11-20; traced)

`cdp2_b_hl`'s metal (x 8715-8735, from the land at the west end of the row-long diffusion line of rows B)
ends on a contact (8712,7399); 115 px west a second contact (8598,7398) is on the wide VCC metal
x 8594-8644 (both: ring and bright centre in both metal shots, a hole in the clean shot: `textmap.py 8692
7380 8736 7420 3`, `8580 7380 8622 7418 3`). They are on one diffusion, x 8578-8745, y 7372-7420 (a closed
rounded outline in all shots; its north edge is y 7375 west of the plate and y 7383 under and east of it), and a poly plate lies across it between them (x 8632-8676 over the channel; only its head, y 7352-7378, runs on east to x 8692: review round 6): chip-2 stripped
red minus green 30-43 along y 7400 from x 8630 to 8672 and 14-25 to x 8690, about 5 on the diffusion at
both sides (`px.py row 7400 8570 8750 6 acid1b,acid`); down x 8670 the poly runs from y 7350 to 7432
with the diffusion's edge line across it at y 7380 (`px.py col 8670 7340 7446 5`). Under the VCC metal's
edge it is salmon (x 8636-8650), in the open dark red-brown. Views `cache/scratch/cdp2/x1_acid1b.png`,
`x1_metal.png`, `x1_acid.png` (6x), `o_gh.png`.

Row 2 of piece `gl` (y 7333-7354) runs east into the plate's north-west corner: one poly (orange without
a break round the corner in the chip-2 stripped shot). At the plate's north-east corner a small
heavy-outlined box (8690-8715, 7352-7372) sits on top of a tab of the line's diffusion (tan from y 7376
down, `px.py col 8705 7340 7392 4`): read as the load's tie, a buried contact, drawn `?B` (2027-01-01, run 7: firm,
piece `gh` of run 7; the tab's north edge is at y 7374-7375). With it:

```
load of cdp2_b_hl: about 37/42, gate tied to the line        cdp2_w7344 = cdp2_b_hl
cdp2_w7272 = NOT( cdp2_b_hl AND cdp2_b_s7_x )           (marked: the tie)
cdp2_b_hl  = NOT( OR over s3..s7 of (cdp2_b_s#_p1 AND cdp2_b_s#_y) )
```

Without the tie the plate would be a pull-up gated by an undriven poly, and the line would have no load
anywhere: the tie is the only reading that makes a circuit, but the box's inside cannot be seen.

### Piece `wn`: the upper series gate's two metals, north (2026-11-20; traced, wiring only)

`cdp2_w7092`: the thin metal x 8283-8297 runs north from the pad (8290,6997) without a break
(`tl5_tracks.py v 8290 5345 6975`: bars of 14 px or less; one stretch of 40 px at y 5682-5722 fails the
test in both chips: on a view the metal is there, dimmer, with one edge bar at y 5683-5690 and no ring or
widening: `cache/scratch/cdp2/y3.png`, 7x) to a pad (8290,5327) (ring and bright centre in chip
2, a hole in the clean shot, weaker centre in chip 1: `textmap.py 8270 5306 8312 5346 3`; view
`cache/scratch/cdp2/y1.png`), whose poly row y 5316-5336 runs 30 px east and ends on a heavy-outlined box (8335-8365, 5315-5345), not
read (port at x 8336).

`cdp2_w7128`: the metal x 8676-8690 runs north from the pad (8680,6324) (`tl5_tracks.py v 8684 4910 6300`:
bars of 13 px or less; at y 5456-5510, the follower's candidate, the metal narrows beside a second
bright stripe and has no ring: `textmap.py 8664 5456 8706 5512 3`), steps east by a square jog at
y 4862-4887 (`textmap.py 8668 4838 8722 4906 4`: one metal, x 8676-8712 wide at the step) and ends on a
contact (8705,4810) (ring and bright centre in both chips, a hole in the clean shot: `textmap.py 8684
4790 8728 4832 3`) on a diffusion land (8690-8726, 4778-4838; view `cache/scratch/cdp2/y2.png`), the west end of a band that
goes on east from x 8726 with field north of y 4776 (review round 7: chip-2 stripped red minus green
21 at (8740,4800), 2 at (8740,4760)). So the
upper gate's first input is the output node of something in the logic north of the datapath there.

### Run of 2026-12-17: where the open ends lead (pieces `cin`, `s0l`, `hl`, `r10`, `r70`, `cmp2`)

Measured with `tools/px.py`, `tools/textmap.py`, `tools/cdp2_medprof.py` (the median profile over the copies of a cell)
and 4x views in `metal`, `metal1`, `acid`, `acid1b`.

**`cin`: the chain input of rows B is VSS** (wiring, no uncertain item). From s3's inverter the poly row y 7243-7266 goes
west to a column x 8568-8590, north to a pad with a contact (8552,6886); a thin metal x 8546-8562 north over channel 2
and channel 1 without a contact to a contact (8552,5783) on a diffusion wire: east to x 8700-8718, north to
y 5104-5122, west under the VCC metal and round a hook at x 8332-8349 to a box with a contact (8420,5177) on the VSS
rail. On the way a buried contact (8706,5480) takes a poly row y 5470-5489 east: the chain input of the comparator in
`cdp1`'s rows D and E (port). So both comparators' chains start with "equal so far" true, and neither has an enable.

**`s0l`: the latch of the cursor's raster range** (x 8334-8622, y 5300-5722; 7 transistors, no uncertain item).

    cdp2_s0_a  <- cdp2_w7092    pass transistor, gate ral_stb (tc2's row y 5369)
    cdp2_s0_n   = NOR(cdp2_s0_a, tc2_r5589)
    tc2_r5718   = NOT cdp2_s0_n
    tc2_r5718  -> cdp2_s0_a     hold device, gate on VSS by the contact (8412,5551)

- Input: `cdp2_w7092`'s poly ends on a buried contact (8350,5330); the strip crosses `ral_stb`'s gate row to node a, which
  goes up to a second buried contact (8440,5330) under the VSS rail (no metal contact: no hole, rail unchanged over it) and
  by poly east and south, x 8502-8522, the gate of the first pull-down.
- Node n: both pull-downs hang from the VSS box (contact (8412,5455)). The second's gate row y 5479-5499 comes from a pad
  (8519,5486), joined by a metal strap x 8478-8498 to the pad (8487,5261) of `tc2`'s row y 5262 (`tc2_r5589`). The dark
  line between strap and pad at x 8497-8501 is the edge of the poly pad under the metal. The strap runs on south and ends
  over `tc2_r5718`'s poly at (8488,5718) with **no contact** (solid salmon in the clean shot, solid orange in the chip-2
  stripped shot, metal not widened). Load: plate 8550-8592 x 5344-5437, VCC contact (8596,5313), tie (8556,5430).
- Output inverter: gate from n by a buried contact (8558,5582) round to the row y 5649-5669; pull-down about 194 wide, VSS
  contact (8425,5605); load plate 8526-8569 x 5615-5720, VCC contact (8595,5662), one poly with the output row;
  the output leaves its diffusion by the buried contact (8410,5710) onto that row, which goes west to `tc2`'s row y 5718.

**`hl`: `cdp2_w7128`'s load** (x 8940-9075, y 4757-4842; 1 transistor, no uncertain item). The band east of (8705,4810)
runs under a plate to a box with a contact (9050,4797) on the tab of `cdp1`'s VCC rail x 8985-9032 (drawn here from
y 4600 to 5180); tie (8953,4830). From the band a contact (8933,4797) and a thin metal x 8944 go south to a contact (8943,5132)
on a diffusion line y 5168-5184, the row-long line of `cdp1`'s rows D and E (port; a gate row at y 5195 runs along its south edge, the first of two in series). It extracts as a load only until
those rows are drawn; the build of the row is that of rows B's `cdp2_b_hl`.

**`r10`: lines L1 and L2 on west** (wiring, no uncertain item): s2's output (L1, y 7474) turns north at x 7928 to the row
y 7257, which is `busl`'s `busl_y7432` (old name) = `r10_b5_q`; s1's (L2, y 7517) turns north at x 7884 to the row y 7301, `busl`'s
`r10_b6_q`. The two supply metals they cross (VSS x 7598/7576, VCC x 7728/7750) have no contact on them. With the
bit numbers of `notes/blocks/rde.md`: **`r10_b5_q` = R10 bit 5, `r10_b6_q` = R10 bit 6**, the datasheet's blink mode
bits: they go to the ripple counter's tap (`lc2_w9125`) and to the NORs `bc2_w15042`, `bc2_w15216` (by `bc2_e14955`) in front
of the cursor's NOR.

**`r70`: track c has no contact on the q drain** (re-read R70; closes AMB-075). In row C's seven copies and row A's five the
place (9495-9521, 6195-6250 of the master) is smooth tan in the clean shot with neither pits nor hole, while the cell's
certain contact beside it, (9460,6135), has pits or a hole; the metal is not widened there. The one feature under the metal is
the outline of the gate tie's box and tab (x 9500-9506), which may be the strip the first run read as speckled. The contact is
out of the cell. In row
C's s1 the track is a through metal x 8331-8345 from the pad (8332,6954) to `bw`'s pad (8340,8010), drawn whole: **`tc2_sr_s` =
`h_eq_r2`** (marked: between the pad and the cell the metal passes two stretches drawn `?M`, y 7096-7150 and
y 7268-7326, over piece `gu`'s and `gl`'s boxes; read as continuous and without contact, also by review round 10;
2027-01-01, run 7: both stretches re-read by trap 27's test and drawn `M`, so the equation is firm). In s2..s7 it is a piece of metal on nothing (`cdp2_c_sK_mfloat`). `eof`'s alias that joined `tc2_sr_s` to
the bit is taken out of `trace/eof.txt` (a commit of its own).

**`cmp2`: the cell of rows B, its `?` items read again** (coordinates of the master). o2's load: the tie is read
at the box at the arm's end (9272-9306 x 7170-7197), marked `?P`: the plate's top edge is at y 7201, with a light strip
y 7193-7200 between it and the box, where a firm tie (8556,5430) shows one dark band; x 9275-9287 is dark in all shots. y's load: the plate is one poly, x 9346 to 9401,
and from x 9333 at its foot (y 7341-7359); on its east side a U-shaped strip of field (x 9402-9408, with a pocket at (9401,7364)) parts it from y's
strip, so the tie first assumed there does not exist; the plate's gate poly goes down to the row y 7385-7403, whose east end
lies on a box on y's foot (9350-9390 x 7374-7404): the tie. y's neck (9440-9460 x 7285-7300): the dark line at x 9435 is the
west edge of m4's metal, the same over the uninterrupted VSS strip at y 7060; the diffusion is one piece. The equations
of rows B are the same as before; those of `_y`, `_ne`, `_x` are now firm.

### Run 3 (2026-12-24): re-read item R6, the vertical metals through the rows

R6 asks of every line drawn once at full length through many rows: one metal, or pieces on different nets (trap 11)? An arm
or a contact in one row that the others lack? Four pieces, all re-reads, by `rdp2`'s and `cdp1`'s method: `tools/rdp2_r6.py
dark` (stretches with no metal in either metal shot, slice against slice), `tools/eof_edgepair.py` (the two edge lines row by
row), `tools/eof_marm.py v` (a flank without an edge line is an arm), `tools/tl3_thin.py`, `tools/busl_mdrawn.py` (metal no
file draws), and a view where one slice differs or all differ from the drawing. Views in `cache/scratch/cdp2/r6/` (not in git).

**Piece `rails`: every supply rail is one metal; two stretches newly drawn; five pieces moved 10 px.**

- `.venv/bin/python tools/rdp2_r6.py dark 5700 7840 20 8794 9184 9574 9964 10354 10744 --min 14` (VSS): nothing. The same for
  the VCC rail's seven drawn stretches (x 9010 / 8999 / 9025 / 9009 / 8998 + 390 k, half 22 or 9) and row C's s1, s2 rails: one
  stretch, 16 px at y 7176-7191 at x 9400 and 9790 (9 px at the other three: the north outline of the pad over the VCC land).
  `tools/t.sh cdp2 tl3_thin.py` (`--thr 176 --min 14`) on the left logic's rails (x 8032-8074 y 5940-7470; 8206-8250 y
  6350-7450; 8378-8422 y 5830-7440; 8400-8444 y 4870-5780; 8598-8642 y 4870-7440; 7576-7620, 7554-7598, 7706-7750, 7728-7772):
  dark in both chips nowhere; in chip 1 alone 17 and 60 px at (8620, 7003-7118), a blot of chip 1 (`c1dark.png`, 3.6x).
- **In no file until now**: slice 1's VSS rail x 8030-8077 and VCC rail x 8204-8251 through channel 2, from `tc2`'s pieces
  (which end at y 6400) to this file's (from y 6960 / 6990). `.venv/bin/python tools/busl_mdrawn.py h 6500 7550 10850` (and `h
  6700`, `h 6920`) lists them UNDRAWN; `tools/t.sh cdp2 px.py row 6690 8016 8090 3 metal,metal1` and `row 6690 8186 8266`: metal's
  yellow from x 8031 to 8076 and from 8204 to 8249 between two dark lines, both chips; `s1rails_m.png` (1.9x, both chips, every
  trace outlined). Drawn: `M 8053,6395 y6965 w=46`, `M 8228,6395 y6995 w=46`. Geometry only (each is `vss` / `vcc` by its label
  at both ends). Left for whoever follows the supplies: `.venv/bin/python tools/amr_supply.py 8228,6700` gives a piece of
  drawn `vcc` metal of its own, x 7597-8254, y 3105-9760 (`cdp2`, `cdp3`, `tc2`, `tc1`), not joined by drawn metal to the main one.
- The VCC rail's pieces through channel 2 (y 6345-6900) were drawn 10 px west of the metal: `tools/t.sh cdp2 px.py row 6690
  8962 9046 3 metal,metal1` has the body at x 8986-9033 (s3), and the same row at s4-s7 at 9378-9424, 9768-9810, 10156-10203,
  10548-10590. Moved to x 9010 + 390 k (the x of the stretches north and south of them). Geometry only.

**Piece `bl`: the bus lines x 8857, 9247, 9637, 10027, 10417 (`db_b4`-`db_b0`) and s1's and s2's: one metal each.**

- `.venv/bin/python tools/rdp2_r6.py dark 5700 7835 9 8857 9247 9637 10027 10417 --min 12`: bars of 12-16 px at the same y in
  all or most (edges beneath); 27 + 22 px (52 at x 9637) at y 7318-7370, where the comparator cell's load strip and tie box lie
  under the line: `tools/eof_edgepair.py X-10 X+12 7314 7374 --win 3 --brief --layers metal,metal1,acid1b --shifts="-8,-5,5,8"`
  has both edge lines on 47-56 of 61 rows in chip 2 and 34-45 in chip 1, no row with neither, and the clean shot the pair on
  0 rows (`cdp1` run 3 read the same stretch in its copies and two of these). One or two slices alone: 14 px at (8857,
  6195-6208), 12 px at (9637, 6764-6775), 18 px at (10417, 7191-7208): both lines on 22-34 of 32-38 rows, never a row with
  neither in chip 2. 19 px at (8857, 7763-7781) and 22 px at (9637, 7797-7818) are the ring of the line's contact pad on the
  latch's pass-transistor land, which every slice has at y 7790 (`busC_all.png`, five slices in four shots, 3.4x).
- `.venv/bin/python tools/eof_marm.py v X 5705 7825 --w 20` at all five: no flank without an edge line.
- s1's and s2's lines (x 8075 / 8118, 8465 / 8535): `rdp2_r6.py dark 7515 7835 9 8075 8465 8857 --min 12` and `dark 6950 7530
  9 8118 8535`: bars of 12-15 px only (38 px at (8535, 6960-6997) is north of where the line reaches that x: `trace/rde.txt:65`
  is at x 8464 there). The R6 row's own item, `db_b6`'s line x 8075, y 7551-7770 ("dark centre stretches of 16-20 px"):
  `eof_edgepair.py 8065 8087 7560 7770 --win 3 --brief`: both lines on 172 of 211 rows in chip 2 and 179 in chip 1, longest run
  with neither 4 and 5; the same command at s2 (x 8465) gives 175 and 183, at s4 (x 9246) 174 and 189. One metal, like the others.
  `eof_marm.py v` on 8075 and 8465 (7560-7800), 8118 (6300-7500), 8465 (6120-6990), 8532 (7010-7500): no arm.

**Piece `tb`: track b ends on its pad at the top of row C (a connection changed).**

Since the first run the through track b of s3..s7 (x 8945, 9336, 9726, 10117, 10507) was drawn from rows B through the pad
(9334,7517) of `cdp2_lat_ctop` and on into the cell's metal at the same x (cell line `M 9336,6075 y6345`, here y 7551-7821).

- `.venv/bin/python tools/rdp2_r6.py dark 7490 7600 10 8165 8555 8945 9336 9726 10117 10507 --min 8`: **35 px without metal, y
  7523-7557, at all five** of s3..s7; s2 (x 8555) 69 px (y 7490-7558: its track has no pad and no metal north of the cell, as
  drawn); s1 (x 8165, `cdp3`'s through line) bars of 9-10 px only.
- `tools/t.sh cdp2 px.py col 9336 7500 7580 3 metal,metal1,acid1b,acid`: the pad's bright centre y 7515-7521 (191/160/72 in chip
  2), its ring to y 7539, then y 7542-7545 **bare ground**: 133-143/113-126/69-74 in chip 2 and 118-127/114-122/46-63 in chip 1
  (metal is 190-235/150-220 in both), and the clean shot **open field** there, 127-133/128-148/90-97, where under a metal it is
  pink; a dark line y 7548-7554 (the cell metal's top edge), bright metal from y 7560. Control, the same place of the same
  cell in row A, where the track does run through: `px.py col 9336 6024 6104 3 metal,metal1,acid1b`: metal 208-238 in red on
  every sample from y 6024 to 6072 in both chips, the clean shot pink (187-194/114-118/122-126) all the way.
- Views: `tbC_all.png` (2.4x: s3..s7 of row C and s4, s5 of row A side by side, four shots: pad, khaki ground, the cell
  metal's square top, alike in the five; one unbroken metal in row A's two), `tb_s4_after.png` (3.5x, four shots, with the trace).
- The piece left in the cell, y 7557-7809: `eof_marm.py v X 7562 7806 --w 22` at s2..s7: no arm; `rdp2_r6.py dark 7780 7900 10
  ...`: its south end at y 7809 in each. `eof_edgepair.py X-12 X+10 7650 7740` at 8947, 9337, 10117 (the stretches of 20-27 px
  one slice shows alone): both lines on 84-91 of 91 rows in chip 2, 75-85 in chip 1. Whether the cell has a contact under
  this metal was not read again (Ambiguities 3: none; the cell is row A's, where the metal is the through track).

Changed: `cdp2_lat_ctop`'s `M 9336,7425 y7556` ends at y 7530; the six pieces at track b's place over row C's s2..s7 are
labelled `cdp2_c_s#_bfloat` (s2's was a piece on nothing before, without a name). 118 to 123 nets; no transistor and no
equation changes: `tools/t.sh cdp2 sameconn.py a437bd55` and `.venv/bin/python tools/sameconn.py a437bd55` list the six
new names and nothing else. The comparator's input still reaches its gates as before, by the pad's poly.

**Piece `tracks`: the other vertical metals.**

- Track b north of row C: `rdp2_r6.py dark 5700 7262 10 8946 9336 9726 10116 10506 --min 12` and `dark 7240 7830 10 8947 9337
  9727 10117 10507`, read with the drawn ends: each track's top (the contact at y 5740 and the one on its channel-1 line; s4's
  two pieces with 77 px of ground between, y 5789-5865; s3's free piece between bare ground at y 6052-6084 and y 6335-6372,
  R68) is as drawn; south of there nothing but bars of 12-21 px down to the pad. Odd ones by `eof_edgepair.py X-12 X+10`: 14 px
  at (10116, 5810-5823): both lines on 34 of 34 rows in both chips; 30 px at (8947, 7242-7271) against 17 px at the others:
  both on 32 of 42 rows in chip 2, none with neither, the same as s4's 27 of 42; 20 px at (8947 and 10117, 7303-7322): 35 of 36.
  `eof_marm.py v` on 9336 (5880-7240), 9726, 10116, 10506 (5760-7240), 8942 (6400-7240) and all five on y 7275-7500: no arm.
  The edge lines of s3's track are at x 8933 and 8956 on both sides of the drawn 5 px step at y 7248-7262 (geometry, left).
- Track c in row A (x 9509 + 390 k): `rdp2_r6.py dark 5700 6360 10 9119 9509 9899 10289 10679 --min 10`: between q's metal
  (contact (9508,6044)) and the cell's piece there is no metal for 33 px at two slices and 19 + 13 px at three; `px.py col 9509
  6046 6094 3 metal,metal1,acid1b`: the ring to y 6064, y 6067-6073 orange (151-166/85-133/34-58 in chip 2, 116-143/77-87/29-51
  in chip 1: open poly, trap 16), a dark line, metal from y 6085 (`tcA_all.png`, 2.7x, five slices). Two metals, as drawn: the
  cell's piece is on nothing in row A too (five pieces, not named). Row C's (`cdp2_c_s#_mfloat`, piece `r70`): as drawn.
- The thin metals of the left logic and of channel 1, `tl3_thin.py X-9 X+9 Y0 Y1 --thr 176 --min 12` along each drawn length:
  x 8290 (y 5327-6997), 8510 (6325-6955), 8554 (5783-6886), 8683 (4874-6324), 8685 (7006-7300), 8725 (6938-7400), 7922
  (6400-7040), 7662 (6400-7083), 8114 (7000-7395), 8900 (5730-6392), 8338 (7395-8010), 8532 (7155-7395): a stretch of 15-20 px
  at each drawn end (the end pad's ring), three bars of 12-15 px on x 8900 over the cell's two tie boxes (R68, read then), 12 px
  at (8290, 6656-6667) and (8554, 6419-6430); in chip 1 alone 41 px at (8685, 7041-7081) and 18 px at (8114, 7032-7049), the
  blot. `eof_marm.py v` on each (and on 7988, 6860-7080): no arm. The two `?M` stretches of x 8336 were not re-read (R41). (Re-read in run 7, 2027-01-01: piece `x8336`.)

### Run 4 (2026-12-28): re-read item R22, the widths of the latch cell's transistors

One re-read piece: the six transistors of the cell `cdp2_lat` (master: row A slice s4, x 9160-9560, y 6075-6345; twelve
copies) against their edge lines. **One size changed, no connection** (`tools/sameconn.py` against fc496df4, the package
alone and every file: `connections identical`).

**The write pass transistor is 64 wide, not 36.** The cell drew its land as one strip `D 9228,6212:9264,6296`, the part
under the bus line metal (x 9238-9254). The land has three parts (master coordinates):

- **A head, x 9228-9292, y 6251-6308, that crosses the gate** (the strobe bar y 6266-6289). East of the bus line metal it
  lies in the open, a box with a closed outline in both metal shots: north line y 6247-6248, south line y 6310-6313, east
  line x 9295-9299 (`cache/scratch/cdp2/r22_pass5.png`, 5x, four shots; `r22_mosA.png`, `r22_mosC.png`, all twelve copies).
- **The east line crosses the gate poly**: `tools/t.sh cdp2 px.py row 6278 9218 9304 3 acid1b,metal,metal1,acid` has
  42 / 32 / 12 at x 9296 in chip 2's metal shot (55 / 20 / 17 in chip 1's) between poly at 157-178 / 131-145 / 56-64 on
  x 9266-9290 and poly again from x 9302. The same line stands on the rows y 6254 and y 6302 (north and south of the gate);
  on the control row y 6236, north of the head, there is none (169 / 141 / 85 straight through: field).
- **North and south of the gate the head is not poly**: blue 85-91 (north flange, (9278,6255)) and 78-85 (south,
  (9278,6302)) in chip 2's metal shot at the eleven copies in the open, against 55-62 on the gate between them
  (`tools/cdp2_r22.py`, columns flN, gate, flS; chip 1: 55-70 and 75-82 against 37-53).
- **The copy in slice s3 (`r11_b4`) lies under track b** (`M 8900,5730 y6392`, x 8892-8908), so chip 1's clean shot
  shows it protected: `tools/t.sh cdp2 px.py col 8895 6234 6316 2 acid1b` down track b's centre has pink field
  (190 / 122 / 124) to y 6240, a line at y 6244-6248, tan (192-204 / 137-190 / 131-139) to y 6262, channel-bright
  (238-244 / 155-183 / 115-129) on y 6270-6284, tan (197-208 / 156-182 / 126-143) on y 6292-6302, a line at y 6308-6312
  and pink below. The control, the same command down the bus line's centre over the strip (`col 8856`), has the same tan
  and the same channel-bright (236-242 / 146-183 / 115-134) on the same rows.
- **The head is one diffusion with the part under the bus line.** In the gate row no line stands between x 9233 and
  x 9290 in the clean shot (the lowest is 145 / 92 / 84 at x 9266, the edge of the metal's protected margin; the two real
  edges under the same poly are 85 / 62 / 25 at x 9227 and 56 / 24 / 21 at x 9296), and in both metal shots the only dark
  stretch there is the bus line's own east edge line (x 9257-9260). In s3, in the 28 px gap between the bus line and
  track b, the clean shot is green on the field row y 6236 (98 / 162 / 80 at x 8873) and dark without green on the head's
  rows (57 / 48 / 55 at (8879,6254), 93 / 59 / 48 at (8882,6302)): trap 2's test.
- **A neck, x 9233-9252, y 6230-6250**, as wide as the bus line metal over it: on the rows y 6228-6244 the clean shot is
  tan on x 9236-9248 only, with the outline at x 9254-9257 and green field at x 9263
  (`tools/t.sh cdp2 px.py row 6236 9218 9272 3 acid1b,metal1`). Drawn 36 wide before; no device is on it.
- The top (y 6212-6232, under node a's pad and its buried contact) is left as first drawn; it was not re-read.

`tools/cdp2_r22.py` (new) prints the three lines, the control row and the three patches for all twelve copies in the four
shots: the east line at x 9295-9299 on all three rows in every copy and shot (s3: 9297-9304 in the metal shots, where
track b's own east edge line lies beside it), the north line at y 6245-6248, the south line at y 6309-6313.
What does not fit: chip 2's stripped shot has red over green by only 0-10 on the north flange at the eleven open copies
(0-20 on the south one), where a large open diffusion has 13-17; the flange's plain interior is 8 px between two edge
lines, and strips under about 20 px read as field in that shot (tracing guide, section 2, on `tools/wl_open.py`).

Drawn: the strip is three rectangles in the cell, `D 9228,6212:9264,6232`, `D 9233,6228:9252,6253` and
`D 9228,6251:9292,6308` (6 px clear of the strobe's east leg `P 9298,6266:9320,6334`, whose own west edge line is at
x 9303 on the row y 6305; the land's and the leg's lines make one band of about 13 px there, with no box). The extraction
gives the twelve pass transistors W/L 64/23 (36/23 before). This is what `areg` found in `rdp3_lat`, of which this cell
is the turned copy (70), and `cdp1` run 4 in `cdp1_reg` (61).

**The cell's other transistors, by their edge lines** (`tools/t.sh cdp2 wl_edges.py`, master; the lines in all four
shots unless said):

| Transistor | Cut | Lines | Drawn | |
|---|---|---|---|---|
| pull-down T2 (gate under the bus line) | `col 9236`, `9244`, `9250` 6100-6240; flanks `col 9224`, `9262` | y 6149-6151 and y 6203-6205; channel-bright between in the clean shot (235 / 166 / 116 against 214 / 158 / 112 on the gate over field) | y 6150-6200 | fits |
| pull-down T1' (gate between track c and the VSS rail) | `col 9528`, `9534`, `9540` 6150-6285; flanks `col 9512`, `9553` | y 6197-6198 and y 6250-6252 | y 6200-6253 | fits (2 px over the south line) |
| load 2's strip | `row 6212`, `6225`, `6240` 9300-9385 | the clean shot: x 9333 and x 9357 (the metal shots have track b's own edges at 9332-9334 and 9345-9347) | x 9337-9353 | fits, inside the lines |
| load 1's strip | `col 9430`, `9445`, `9460` 6190-6305 | y 6252-6254 and y 6281-6283 | y 6252-6280 | fits, to the lines' centres |
| hold device | size not read (the strip is firm `D` since run 7, 2027-01-01) | | | |

### Run 5 (2026-12-30): re-read item R22 for the comparator cell, the logic left of rows B and the latch `s0l`

Three re-read pieces, one method: every pull-down and pass transistor is cut along its gate band, out past both drawn
ends of the channel, with `tools/t.sh cdp2 wl_edges.py row|col ...` (the dark lines along the cut in the four shots and
the colour between them), and the lines are compared with the drawn diffusion. **One size changed, no connection**
(`tools/sameconn.py` against 3d063eb0: Review, round 13).

**Piece `cmp`: the cell `cdp2_cmp`** (master s4, x 9150-9610, y 6940-7480; copies at dx -390, 390, 780, 1170). Master
coordinates.

| Transistor (extracted W/L) | Cut | Lines | Drawn | |
|---|---|---|---|---|
| bars 1 and 2, `p1` and `y` over the stack (133/23, 133/26) | `row 6984 9250 9450`, `row 7027 9262 9450` | x 9290 and x 9426 in all four shots (9289 and 9424 in the clean shot) | x 9292-9425 | fits |
| **the series pair under `ne` and `p1`** (48/18, 48/16) | `row 7091`, `row 7113`, `row 7134`, `row 7155 9440 9570` | **x 9472 and x 9541** in both metal shots and chip 2's stripped shot, nothing between | x 9485-9533 | **16 px narrow: now x 9475-9539, 64/18 and 64/16** |
| the inverter of the previous slice's x (35/20) | `col 9238 7160 7275` | y 7197 and y 7233; channel-bright between in the clean shot (229/163/117) | y 7195-7230 | fits |
| `c` gate of net y (41/21) | `col 9466 7300 7490` | y 7330-7331 and y 7367-7368 in four shots, all five slices | y 7324-7365 | 4 px wide: left (Not done) |
| `q` gate of net y (43/20), under the next VSS rail | `col 9553 7270 7410` | y 7329 and y 7369 (clean shot: channel-bright 232/165/121 between), all five slices | y 7322-7365 | 3 px wide: left |
| `y` gate of net ne (32/14), under the bus line | `col 9253 7375 7470`; `row 7431 9225 9280` | y 7413 and y 7451-7452; the gate between x 9242 and x 9265 | y 7415-7447; x 9246-9260 | fits (drawn inside the lines) |
| the series pair `c`, `q` of net ne (70/20, 69/19) | `col 9466 7300 7490`, `col 9511 7360 7490` | y 7405-7406 and y 7474-7475 | y 7405-7472 | fits |

**The series pair's column.** It was drawn `D 9485,7052:9533,7176`. Between m4 (x 9454-9472) and the next slice's VSS
rail (from x 9545) both metal shots and chip 2's stripped shot have one dark line at x 9470-9476 and one at x 9536-9545,
and between them one plain surface: on the row y 7113, between the two gates, `tools/t.sh cdp2 px.py row 7113 9464 9560 3
metal,metal1,acid,acid1b` reads 159-168 / 130-145 / 76-92 in chip 2's metal shot on every sample from x 9482 to x 9530,
and on the gate rows the open poly is as even (162 / 122 / 55 on x 9476-9536 at y 7091). The drawn edges had no line of
their own in those three shots. They are lines of the clean shot only: x 9485 is the end of m4's protected margin and
x 9538 that of the rail's (trap 2). Inside m4's margin the clean shot shows the column itself: tan 180 / 159 / 105 at
(9476,7113) against the pink of field under m4, 181 / 118 / 114 at (9464,7113), with the outline at x 9468-9470 between.
All five slices have the two lines at the same places (`row 7113` and `row 7091` at x 9050-9180, 9830-9960, 10220-10350,
10610-10740: 9083 / 9153, 9862 / 9931, 10252 / 10321, 10642 / 10712); in s7 the clean shot has no margin line and is one
dark surface from x 10644 to x 10707. Views: `cache/scratch/cdp2/r22c_nand.png` (3.5x, three shots, before) and
`r22c_nand_after.png`.

The column's foot: at x 9480 its south outline is y 7168 (`col 9480 7040 7200`), at x 9500 and x 9535 it runs on to
y 7185-7194 (node x's piece, as drawn). Drawn `D 9475,7052:9539,7166` and a foot `D 9506,7160:9539,7172`, clear of the
load's gate block (`P 9443,7176:9500,7246`). The extraction gives the ten transistors 64/18 and 64/16.

Also in the cell, geometry only: **the q gate's poly begins at y 7316, not y 7302** (it stood 2 px from the band
y 7285-7300 of net y). Down the rail at x 9553 the clean shot has the band (tan 173 / 151 / 120, y 7285-7298), a line,
pink field 191 / 108 / 117 on y 7307-7312, a weak line at y 7316-7317, poly over field 198 / 163 / 113 and the channel
from y 7329; the same in all five slices (`col 9163`, `9943`, `10333`, `10723 7270 7410 --layers acid1b,metal`).

**Piece `left`: the logic left of rows B.** All as drawn.

| Transistor | Cut | Lines | Drawn |
|---|---|---|---|
| `ga`'s pull-down (130/22) | `row 7039 7950 8130` | x 7972 and x 8104-8106 | x 7975-8105 |
| `gu` rows 1 and 2 (81/22, 81/21) | `row 7128`, `row 7170 8345 8465` | x 8366-8367 and x 8444-8445; channel-bright x 8369-8440 in the clean shot | x 8365-8446 |
| `gl` rows 1 and 2 (81/21, 81/21) | `row 7300`, `row 7343 8345 8465` | x 8366-8368 and x 8444-8447 | x 8365-8446 |

**Piece `s0l`: the latch at x 8334-8622, y 5300-5722.** All as drawn (view `cache/scratch/cdp2/r22_s0l.png`, 2x).

| Transistor | Cut | Lines | Drawn |
|---|---|---|---|
| the pass transistor of `ral_stb` (67/22) | `row 5370 8320 8440` | x 8340-8342 in four shots; east: x 8412 in the clean shot (channel-bright 236 / 173 / 119 on x 8392-8407 under the VSS rail, whose own west edge line stands at x 8397 in the metal shots) | x 8343-8410 |
| pull-down of node n, gate `cdp2_s0_a` (99/20) | `col 8512 5320 5460` | y 5338 and y 5438-5439 | y 5338-5437 |
| pull-down of node n, gate `tc2_r5589` (103/20) | `row 5489 8370 8520` | x 8390-8393 and x 8493-8495 | x 8394-8497 |
| the output inverter's pull-down (194/21), a row, a column and a row | `row 5584 8440 8580` (east end of the upper row), `row 5659 8380 8500` (west end of the lower) | x 8520-8522; x 8397-8400 | x 8520; x 8401 |

### Run 6 (2027-01-01): re-read item R11, the contacts that two metal items reach

R11 asks of every contact that one metal item covers and another only grazes (`tools/padjoin.py`): is the second metal on
the pad, or does it pass it or end short of it (trap 16)? `.venv/bin/python tools/padjoin.py --file cdp2` lists 25 such
contacts, five distinct cases (the rest are copies of the cells); `--file eof` lists two in this region. Five pieces, all
re-reads. **Every connection is as drawn**; one outline moved (geometry only). Views in `cache/scratch/cdp2/` (not in git).

**Piece `e1`: `eof`'s thin metal x 8727 between its pads (8726,6176) and (8727,6717)** (`trace/eof.txt`, piece `h0in`;
`tc2_sr_q` on its way east). The metal arrives at each pad and ends there; nothing else is on either pad.

- `.venv/bin/python tools/bc2_r11.py 8726,6176 8727,6717 --clean`. Upper pad: from the south the ring only (22 px in chip
  2, 17 in chip 1) and then the metal's body, the clean shot protected for 52 px up to the hole; nothing from the north; to
  the west 34 px with 8-10 px of open poly (the row that arrives: 154/116/53, 147/79/41) before `cdp2`'s thin metal x 8684;
  to the east bare ground (156/133/77) before the rail. Lower pad: from the north the ring (17, 21 px) then the body, clean
  protected for 56 px; nothing from the south or west; to the east 15-16 px of open poly (the row that leaves) before the
  VSS rail x 8771.
- `tools/t.sh cdp2 follow.py 8727 6450 N --gap 16` ends at (8727,6170), `S` at (8727,6720): on the two pads (test (a)).
- `.venv/bin/python tools/tl5_tracks.py v 8727 6150 6745`: between the pads only bars of 8-13 px (the edges of the eight
  rows it crosses: `tools/tl5_tracks.py rows col 6190 6700 3 8727` has eight poly bands in the clean shot), and the clean shot has a hole only at y 6175 and y 6716.
- Views `p1_top.png`, `p1_bot.png` (4.6-4.8x; both metal shots, clean shot).

**Piece `a`: s7's track b through the pad (10502,6000)** (two items, `M 10506,5730 y5990` and `M 10506,5985 y6080`, meet
10 px north of the contact). One metal through the pad.

- `.venv/bin/python tools/bc2_r11.py 10502,6000 10113,5958 --clean --len 70` (the second is s6's pad, the control): north
  19-20 px then metal, south 15-21 px then metal for 27 and 48 px; the control 19 and 16-18 px.
- The clean shot's north arm leaves its protected colour for 6 px at y 5968-5974. `tools/t.sh cdp2 px.py col 10506 5960
  5984 2 metal,metal1,acid1b` against `col 9726 5960 5984 ...` (s5's track b on the same rows, no pad near): the same dark
  line at y 5966-5972 in both metal shots at both slices (s7 93/69/40 and 64/58/31; s5 56/60/19 and 84/51/36), metal's
  yellow again at y 5974-5976 (188/190/104, 207/175/82) before the ring. It is the south edge of the poly row y 5956 under
  the metal, 7 px: too narrow for a gap, and there at a slice where the metal certainly runs on.
- View `a_pad.png` (4.2x).

**Piece `vss`: the comparator cell's two VSS lands** (`cdp2_cmp`, five copies here and five in `cdp1`'s rows D and E).

- **The tab over the left contact is the rail's own** (`C 9537,7030` under `M 9520,7012:9562,7050`, `C 9570,7030` under
  the rail x 9551-9597). `.venv/bin/python tools/lc3_r11.py row 7030 9495 9610 7000 9495 9610 5252 9495 9612 5252 10665
  10775 7030 10665 10775`: on row 7030 the left hole's bright centre x 9532-9544, a ring of 6 px, 5 px between the two
  rings (x 9554-9558: chip 1 213/178/119, metal; chip 2 159/131/71), a ring, the right hole's centre x 9567-9580; the clean
  shot stays protected from one hole to the other (x 9547-9560). On row 7000, above the tab, the rail's west edge line is
  at x 9542-9548 with bare ground west of it. `tools/t.sh cdp2 textmap.py 9510 6996 9610 7066 2`: chip 2 is full bright
  between the rings on y 7016-7020. Two rings and 5 px of metal leave no room for two edge lines and ground. The copy in
  `cdp1`'s rows (row 5252) and the two east end copies (x 10707 / 10740, where the rail is `cdp1`'s x 10712-10764) read
  the same. Views `b_tab.png` (4.6x, four shots), `b_end.png` (3.5x).
- Both contacts are on one land, so the tab decides nothing in the circuit.
- **The land is 18 px wider than drawn, to the west** (geometry only). `.venv/bin/python tools/lc3_r11.py row 7018 9480
  9530 7042 9480 9530 7058 9480 9530`: its west outline is x 9499-9506 in both metal shots and the clean shot on rows
  7018 and 7042, with plain ground inside (x 9507-9521: chip 2 151/121/83; clean 142/89/78, not the green of field) and
  field west of it (clean 69/100/69 on x 9489-9496, between the outline and the poly block that ends at x 9490); on row
  7058 there is no outline (the VSS strip joins there). The same line at x 9497-9505 on row 5252 and at the east end copy
  (x 10668-10675 = 9498-9505 in the master). `D 9523,7008:9605,7066` is now `D 9505,...`. The 9523 drawn was the west side
  of the tab's ring.
- **The rail is one metal where its two drawn pieces meet** (`C 9185,7430`; `M 9184,6345 y7430`, `M 9184,7425 y7830`).
  `.venv/bin/python tools/lc3_r11.py col 9166 7385 7475 9185 7385 7475 9203 7385 7475`: on the east flank (x 9203) metal
  without a break on y 7413-7457 in chip 2 and y 7411-7468 in chip 1; the west flank (x 9166) is dark for 27 px, the height of the
  contact: its ring's west side. The other five rails on their east flanks (`lc3_r11.py col 8813
  7400 7465 9593 ... 9983 ... 10373 ... 10763 ...`): chip 1 metal on every row below the land's north edge.
- 40 px south, a dark line crosses the rail at y 7470-7477 in both metal shots, and the clean shot is greenish for 6 px
  there (136/144/87): the south edge of the land under the rail (tan north of it, the pink of field under metal south of
  it), with the metal's body on both sides (`lc3_r11.py col 9166 7455 7560 9203 7455 7560`). Not a break.

**Piece `hl`: the pad (8933,4797) and the thin metal south from it** (`M 8933,4780 y4813 w=34`, `M 8944,4790 y5135 w=18`).
The metal is on the pad. Between the pad's ring and the metal's plain body lie 32 px (y 4814-4848) over the load's tie
box (`B 8940,4818:8966,4842`), dark in both metal shots at a glance (`bc2_r11.py 8933,4797 --clean --len 60`: 50 px
without metal south of the hole): the stretch of trap 27.

- `tools/t.sh cdp2 px.py col 8946 4806 4858 2 metal,metal1,acid1b,acid`: the ring y 4814-4822; **the metal's body over
  the box's centre, y 4824-4834** (chip 2 191/162/105 and 194/172/95, chip 1 159-174/128-170/66-101; an uncovered box
  centre is about 138/138/70, trap 27); two bars y 4836-4848 (the band's south edge and the plate's foot); the plain body
  from y 4850. `px.py row 4828 8900 8972 3 ...`: 215/186/98 at x 8948 in chip 2, 182/154/69 in chip 1.
- The two edge lines (x 8934 and x 8956 on the plain rows 4855 and 5070): `.venv/bin/python tools/eof_edgepair.py 8934
  8956 4806 4862` finds both on 31 of 57 rows and the west one on 17 more in chip 2 (neither on three: y 4816-4817, 4836);
  `--layers acid1b,acid`: the clean shot has a line near the west place only on y 4817-4822 and y 4834-4838 and never a
  pair, so the lines on y 4823-4833 are the metal's own; `--shifts="-6,-3,3,6"`: no pair 6 px west, 16 rows 6 px east.
  Chip 1's metal shot shows the pair only from y 4841 (its reading of the box's rows is the body's colour alone).
- What is not seen: the 9 px of the ring (y 4814-4822) and the two bars, each too narrow for a gap between two metals.
- Were the metal to end on the tie box instead, the net would be the same: box, band and pad are `cdp2_w7128`.
- Views `d_line.png` (3.1x, the whole metal to its south contact (8943,5132), three shots), `d_pad.png` (6x, four shots).

**Piece `bus`: the bus lines through the latch cell's contact in row C** (`C 9244,6313` at y 7789 in the seven copies;
the cell's line a to y 7821 and `cdp3`'s bit lines from y 7556 lie on one another). One metal each, through the pad and on
south. This is also the first of the three places re-read item R101 names in this file.

- `.venv/bin/python tools/rdp3_r6.py pad 8854 7789 S --line 8847 8868 --padl 8838 8871 --reach 55 --dx "-780 -390 0 391
  781 1172 1562"`: at all seven slices the pad's pair of lines for 22-25 rows south of the hole and the line's pair on
  every row after (rows without either: 0-6 in a run), none of them in the clean shot; `N --brief`: 0-5. No run of rows
  without the metal such as a gap leaves (6 or more in both metal shots).
- `.venv/bin/python tools/tl5_tracks.py v 8856 7740 8050`: south of the pad bars of 8-11 px over channel 3's rows; the 22
  px at y 7796-7817 are the pad's ring and the land's south edge.
- View `e_line_s3.png` (3.3x, three shots, every trace outlined): the clean shot's protected stripe x 8843-8868 runs
  unbroken from the pad to y 8040.

#### Run 6, second batch: re-read item R101, the other pads on track b, on q's metal and on track c

R101 asks of each pad on a line that run 3 said runs through it or onto it: is there a short gap between the pad's ring
and the metal, which a count of dark pixels reads as the ring (trap 11, last paragraph)? It names three places in this
file; the bus lines at y 7789 are piece `bus` above. The test is `tools/rdp3_r6.py pad X Y N|S --line XW XE --padl PW PE`
(row by row from the hole outward: the line's own pair of edge lines, the pad's, or the body's brightness; a gap is six
rows or more with none of them in both metal shots), with the colour down the centre line where that test cannot decide.
Three pieces, all re-reads. **Everything is as run 3 drew it.** Outputs and views in `cache/scratch/cdp2/` (not in git).

**Piece `tbc`: track b at its pad at the top of row C** ((9334,7517) and its copies at dx -391, 390, 781, 1171; cell
`cdp2_lat_ctop`). The track arrives from the north and ends on the pad.

- The lines: x 9324 and 9346 on the plain row 7480, x 9320 and 9348 on the pad's row 7517 (`tools/t.sh cdp2 px.py row
  7480 9316 9356 2 metal,metal1,acid1b`, `row 7517 9310 9360 ...`).
- `.venv/bin/python tools/rdp3_r6.py pad 9334 7517 N --line 9324 9346 --padl 9320 9348 --reach 50 --dx "-391 0 390 781
  1171"`: the pad's or the line's pair on every row at all five slices in both metal shots (rows without: 0-3), none of
  them in the clean shot. **It arrives.**
- The same with `S`: 15-20 rows running with neither pair nor body in both metal shots at all five, from about 19 rows
  south of the hole (y 7536-7553), before the pair of the cell's piece begins. **It ends on the pad**: run 3's reading
  (bare ground there by colour, 133-143/113-126/69-74 in chip 2) by a second method.
- View `tbc_s4.png` (4.4x, both metal shots and the clean shot, every trace outlined): khaki open ground y 7535-7548
  between the ring and the square top of the cell's piece.

**Piece `tbt`: track b's other pads, in channel 1** (the contact on each slice's poly line and the top contact at y 5740).
`rdp3_r6.py pad X Y N|S --line X-9 X+13 --padl X-14 X+15 --reach 40`, rows without pair or body in chip 2 / chip 1:

| Pad | North | South | Drawn |
|---|---|---|---|
| s4, (9332,5869) | 31 / 26 | 0 / 1 | the track starts at this contact |
| s5, (9725,5916) | 1 / 1 | 0 / 4 | through |
| s6, (10113,5958) | 0 / 0 | 1 / 2 | through |
| s7, (10502,6000) | 2 / 0 | 0 / 1 | through (piece `a` above) |
| tops (9725,5740), (10113,5740), (10502,5740) | 31 / 29, 25 / 36, 31 / 33 | 1 / 0, 0 / 0, 2 / 2 | the track ends on each |
| s3's metal x 8900: (8900,5825) (`--line 8891 8909 --padl 8886 8914`) | 3 / 3 | 4 / 1 | through |
| s3's top (8900,5739) | 28 / 31 | 5 / 3 | ends |

Each as drawn.

**Piece `tc`: q's metal on its pad (9508,6044) in row A, and the cell's piece of track c south of it** (s3..s7, dx -390, 0,
390, 780, 1170; `cdp2_lat_top`'s `M 9509,5730 y6070`, `cdp2_lat`'s `M 9509,6084 y6338`). Two metals, as drawn: q's arrives
from the north and ends on the pad; the cell's piece begins 20 px south of the ring and is on nothing.

- The lines: x 9497 and 9519 on row 5980, the pad's x 9494 and 9523 on row 6044.
- `.venv/bin/python tools/rdp3_r6.py pad 9508 6044 N --line 9497 9519 --padl 9494 9523 --reach 50 --dx "-390 0 390 780
  1170"`: a pair on every row but one at most, all five. It arrives.
- `S`: here the test does not decide: 4-12 rows without pair or body in chip 2 and 7-18 in chip 1, but one line is found on
  most of them (the output poly strip under the place, x 9502-9520, has its own edges within the window). What decides
  is the colour: `tools/t.sh cdp2 px.py col 9509 6056 6092 2 metal,metal1,acid1b` and `col 10289 ...` (s4, s6): the ring to
  y 6064; **y 6066-6074 orange in both metal shots** (chip 2 166/122/51 and 161/100/40, chip 1 125-147/81-87/33-50: open
  poly, green under 0.75 of red and blue under 60, where metal is yellow, trap 16); a dark line y 6076-6082, the north
  edge of the cell's piece; metal from y 6084-6086. The clean shot is salmon all the way and says nothing (8 px of open
  poly lie inside the two metals' margins).
- View `tc_s4.png` (4.4x).
- Row C's copies of the cell's piece (`cdp2_c_s#_mfloat`, piece `r70`) have no pad at their north end and were not read
  again here.

### Run 7 (2027-01-01): re-read items R12, R90 and R96, the file's seven `?` items

Re-reading only: no transistor, net or equation changed (`tools/t.sh cdp2 sameconn.py daa7bb37` and `.venv/bin/python
tools/sameconn.py daa7bb37`: both `connections identical`). All seven items are drawn firm; `tools/t.sh cdp2 unsure.py`:
0 uncertain items in the trace. Four pieces. Tools: `tools/cdp2_hold.py` (new: `tools/rdp3_hold.py`'s tests at this file's
copies), `tools/cdp2_r7.py` (new: one rectangle at several copies in four shots, one image), `tools/bc1_r12.py` (one cut at
several copies), `tools/eof_edgepair.py`, `tools/tl3_thin.py`, `tools/eof_greenw.py`, `tools/findcell.py`.

**Piece `hold`: the strip under the hold device's block, `D 9341,6113:9446,6128` in `cdp2_lat` (twelve copies).** The
cell is `rdp3_lat` upside down, and `rdp3` run 7 read this strip's two ends at its 21 copies; the same tests here
(a feature at (x, y) of `rdp3`'s master lies at (x - 5382, 19354 - y) of this one: measured on the text maps of both
masters at both ends of the strip, `tools/textmap.py 9414 6096 9458 6146 2` against `14792 13204 14838 13256 2`).

- **East end, seen in both chips.** Between the supply rail's east edge line (x 9424-9431) and the strap there is a
  ridge of bare ground (x 9436-9441). `.venv/bin/python tools/cdp2_hold.py east` prints the darkest column of x 9434-9442
  in each metal shot: beside the land south of the strip (y 6139-6155) it is the land's west outline, brightness 17-24
  at every copy in both chips; **on the strip's rows (y 6116-6126) there is no outline: 44-56 in chip 2 and 41-65 in chip
  1**, as on the rows north of the land (y 6095-6105: 42-59 and 48-56), where there is none either. In the gap (x
  9429-9435) the clean shot is green beside the land (red minus green -9 to -35) and not on the strip's rows (+10 to
  +26); on the rows north of the land, where the block's poly ends at the same x over field, it is -30 to +6, so what is
  positive on the strip's rows is not the poly's end. At the master (`tools/cdp2_hold.py rows 0 9422 9458 6104 6134
  metal`, and `metal1`): the ridge x 9436-9441 runs from the top line y 6108-6112, which the strip and the land share,
  down to y 6129 with no dark line across it between the rail's edge line and the contact's ring (x 9443-9453); rows
  6114-6117 have no dark line from x 9436 to x 9458 (brightness 48 and more). On y 6148-6158 the land's outline stands
  at x 9438-9443 (on y 6136-6146 it is one dark zone with the strap's edge, x 9434-9448).
- **West end, seen in the clean shot only** (chip 1; no shot of chip 2 shows it, as at `rdp3`). `tools/cdp2_hold.py
  west`, on the strip's rows y 6116-6125: the feedback land under track b is tan (red 181-198, red over green by
  16-30), the block from x 9346 is channel-bright poly (red 203-235, red over green by 58-92), and between them is
  **one line at x 9343-9345, red 119-173**. The same land's own outline against field, its south edge under the middle
  of the same track, is red 56-88, darker than the junction's line at every one of the twelve copies (the nearest:
  `r10_b5`, 119 against 88; `r11_b3`, 132 against 77; `r10_b6`, 133 against 87). So there is no diffusion outline
  between the land and the block, only the poly's edge on the diffusion.
- **Chip 1's fringed stripped shot** (`tools/cdp2_hold.py fringe`): the control passes at all twelve copies (field under
  the same track south of the land reads green or neutral, median -8 to +1), and no column between land and block has
  field's colour at eleven of them (lowest red minus green +11 to +24); at `r11_b0` the lowest is +5. At `rdp3` this
  test was mixed and not used; here it agrees, and is not leaned on.
- Not touched: whether the device is depletion-mode (the implant is not visible) and `kind=hold`. View `r7_hold_q.png`
  (3.2x, four shots).

**Piece `ga`: the inverter's two boxes and the thin metal over one (`B 7966,7070:8002,7100`, `B 8100,7076:8136,7102`,
`M 7988,7085 y7107`).** `tools/findcell.py 7950 7050 8040 7112 --min 0.66 --orient 0,m0,180,m180 --layer acid --over 7988`
finds the gate's build five times more under a thin metal, 87 px west and 1648 to 2277 px north: **`rax`'s five inverters
`rax_o#`** (scores 0.84-0.95; units 4, 0, 1, 3, 2 at offsets (-87,-1648), (-87,-2277), (-88,-2147), (-87,-1778),
(-87,-1909)), whose output box (`trace/rax.txt`, `B 7879,5422:7906,5456` and its copies) and load tie (`trace/tc2.txt`,
`tc2_rxl`'s `B 8022,5430:8046,5453`) are firm since `rax` run 2 (`notes/blocks/rax.md`, pieces B and D); and four times in
the open, `dbus`'s bus inverter `dbus_drv` ((+9328,+2385) and three more, 0.76-0.79; both boxes firm there too). Views
`r7_ga_rax.png` (the output box at `ga` and three of `rax`'s, four shots, 2.8x), `r7_ga_out.png` (beside `dbus`'s),
`r7_ga_tie.png` (the load tie at `ga`, `rax` units 4 and 0, `dbus`), `r7_ga_overlay.png`. With `AT` = `--at 0,0:ga --at
-87,-1648:rax4 --at -87,-1778:rax3 --at -87,-1909:rax2 --at -88,-2147:rax1 --at -87,-2277:rax0`:

- **The output box is `rax`'s, value for value** (`tools/bc1_r12.py metal,metal1,acid1b,acid,acid1 row 7084 7946 7992 2
  AT`, the poly row's centre row into the box): chip 1's metal shot has a line at x 7964 (66 here, 56-61 at the five), a
  sliver at x 7966-7968 (75, 73; 57-75) and a line at x 7972 (43; 42-47), then the bright centre; chip 2's a shoulder at
  x 7964-7968 (68-57; 79-54) and the line at x 7970-7974 (34; 25-46; unit 1 lies under a blemish there); the clean shot
  the box's west line at x 7970-7972 (64; 47-63) and the interior (187-193; 178-206); chip 1's fringed shot the same line
  at x 7974 (24; 18-26). `rax`'s two controls hold here too (`tools/bc1_r12.py metal1,metal row 7060 7956 7984 1` and
  `row 7039`, at `ga` and units 4 and 0): on the node's row, where the same diffusion edge faces field, and on the gate row, where a poly
  certainly runs through over it, there is one line at x 7971-7972 and none at x 7964 (148 and 115 there); chip 2 is
  dark from x 7963 on the junction's row and from x 7967-7968 on the two controls. Down the box's centre in the clean
  shot (`tools/bc1_r12.py acid1b col 7984 7054 7112 2 AT`): a weak line across the diffusion at y 7070 (red 110; 99-108
  at y 7070-7072), the interior (186-197 over y 7076-7084 here; 187-205 over y 7076-7088 there: here it ends 2-4 px
  sooner, next point) and the south line at y 7094 (54; 51-64 at y 7094-7096).
- **A caution for this place**: on that column the clean shot is green at y 7086-7090 here (139/152/111, 120/142/101)
  where `rax`'s copies are tan. It is not a hole: the green lies in a band along the north flank of the south line from x
  7976 to x 8006, 6 px beyond the metal and the box, with a red band on the line's other flank (x 8002: 127/145/93 at y
  7086, 63/38/36 at y 7096), and the weak north line has the same pair (red minus green -8 at y 7064-7066, +37 at y
  7074): the clean shot's red plane lies 2-3 px north of its green one here. Chip 1's fringed shot has no hole there
  either (`tools/bc1_r12.py acid1 col 7988 7070 7102 2 AT --ch rgb`: 137/114/121 at y 7084 here, 137/122/119 at unit 4).
- **The load tie is `tc2_rxl`'s at its three covered copies** (units 2-4; units 0 and 1 have no metal over the box).
  `tools/bc1_r12.py acid1b,acid1 col 8118 7052 7118 2 AT`: in the clean shot, under `db_b6`'s metal here and `tc2`'s thin
  metal there, the neck (red 155-178 here; 144-189), a weak line at y 7078-7080 (139; 126-129 at y 7080-7082), the
  interior (182-209; 179-209, red over green by 9-50 here, 20-35 there: diffusion's tan, not the salmon of the poly row
  below, 69-92), the south line at y 7100 (90; 92-108 at y 7102-7106) and the poly row; the fringed shot the same (weak
  line 105; 108-119; interior 143-201 here; south line 37; 46-57). `tools/bc1_r12.py acid1b row 7090 8090 8150 2` at `ga` and
  units 2-4: the frame at x 8098-8110 and x 8130-8134, the interior between, and the pocket of field east of the box,
  green at x 8138-8146 at all four (red minus green -48 to -50 at its lowest). The box is drawn to that frame (y 7076-7102). As at
  `rax`, the poly inside the south line is not seen (trap 46): the tie rests on the box's look at the copies of one
  build, and here on `ga` being that build.
- **The thin metal over the output box** (`rst_b`'s through line; its edge lines x 7978 and x 8000, both on 101 of 101
  rows of the plain stretch y 7130-7230 in both chips: `tools/eof_edgepair.py 7977 8000 7130 7230 --win 3`).
  `tools/tl3_thin.py 7981 7995 6870 7390 --thr 176 --min 8`: one stretch longer than an edge bar, y 7087-7105 (19 px;
  at `rax`'s five boxes 11, 12, 19, 18 and 19). `tools/eof_edgepair.py 7978 8000 7085 7117 --win 2`: both lines on 26 of 33
  rows in chip 2 and 24 in chip 1, no row with neither (the first rows, over the box's centre, have one line and the
  bright body), spacing 19-24 (21-23 on the plain stretch). Controls: the clean shot (`--layers acid1b`) has both on 0 of 33
  and neither on 21; the same box with no metal over it, `dbus_drv`'s (`tools/eof_edgepair.py 17306 17328 9470 9502 --win
  2`), both on 1 and 0 of 33 rows and neither on 26 and 29; the pair moved by +6 and +8 px fits no row of y 7064-7124, by
  -6 and -8 px 17-18 of 61 (the box's own west lines) against 34 and 39. No pad (the metal keeps its width on
  `r7_ga_rax.png`); no hole (above). Not excluded, as for every such stretch (trap 27 (b)): a
  break inside the box's own outline bar.

**Piece `x8336`: the thin metal x 8326-8348 over the tabs and Ls of `gl` and `gu` (`M 8336,7268 y7326`, `M 8336,7096
y7150`).** No box lies under these stretches: the tie boxes end at x 8324, beside the metal, and what lies under it is the
node's tab and the L of diffusion (x 8322-8337), whose east edge runs lengthwise under the metal's middle (trap 22's
lengthwise bar with half-bright flanks). The metal's edge lines are x 8325-8326 and x 8348 (`tools/eof_edgepair.py 8328
8345 7170 7240 --win 3`; `... 7330 7390`).

- `tools/tl3_thin.py 8329 8343 7060 7340 --thr 150 --min 4`: at that threshold nothing is dark in both chips but three
  edge bars of 6-7 px (y 7076-7082, 7249-7255, 7315-7320); the 48, 21 and 18 px of `--thr 176` are half-bright metal
  (chip 2 115-175, chip 1 123-175).
- `tools/eof_edgepair.py 8325 8348 7262 7330 --win 2` and `... 7090 7156`: **the east line is found on every row in both
  chips** (69 of 69 and 67 of 67), the west one on 28 and 44 of 69 and on 28 and 54 of 67 (on the other rows the ground
  west of it is dark: the finger and the box), no row with neither. The clean shot has the pair on 0 rows and the east
  line on none (`--layers acid1b`), so that line is the metal's own; the pair moved by -6 to +8 px fits no row, by -8 px
  5 and 0 rows in chip 2 and 25 and 34 in chip 1 (the plate's line and the L's).
- The clean shot's protected strip: along x 8346, under the metal's east edge over field, pink on the stretch's rows as
  on the plain row y 7330 (`tools/bc1_r12.py acid1b row 7284 8314 8364 2 --at 0,0:gl --at 0,-174:gu --ch rgb`, and rows
  7300, 7316, 7330: 188-201/115-125/111-124 at x 8346); from x 8352 on the rows 7284 and 7316 have open ground (green, or
  dark) and the row 7300 the west end of row 1's poly.
- No pad and no hole at the L's foot: `tools/eof_greenw.py 8326 8348 7262 7330 --layer acid1` finds only strips 4-13 px
  wide along the whole stretch (the L's east edge and the metal's margin over field), where the metal's end pad
  (8332,6954) has a hole 16 px wide (129/183/100); down x 8328 the fringed shot is diffusion's red-orange (85-119/44-72
  at the two) to the foot's south line. The clean shot's green band at y 7308-7318 there is the fringe of that south line (its red
  twin lies below the line, y 7322-7326), as at `ga`. The spacing of the two lines is 21-26 (22-23 on the plain
  stretches).

**Piece `gh`: the tie of `cdp2_b_hl`'s load, `B 8688,7352:8716,7376` (R90, AMB-048).** No copy of the build is known
(`tools/findcell.py 8626 7342 8740 7426 --min 0.62 --orient 0,m0,180,m180 --layer acid`: one hit, 0.77, in the left array
at (2871,15171): a poly row into a firm box on a land with a contact south of it, under a thin metal; like it in
arrangement, not the same cell, and not leaned on: `r7_gh_larr.png`). Read at its place; views `r7_gh_q.png` (4.8x),
`r7_gh_10x.png` (10x, four shots), `r7_gh_overlay.png`.

1. **A box with a ring on all four sides and a plain centre.** `tools/px.py col 8703 7340 7396 2 metal,metal1,acid1b,acid`
   and `row 7362 8664 8724 2`: north ring y 7350-7358 (red 32 / 42 / 34 in chip 2's metal shot, chip 1's, chip 2's
   stripped shot), facing field; east ring x 8710-8716 (30-36), against the line's metal; south ring y 7372-7384; west
   band x 8684-8698. The centre (x 8700-8706, y 7364-7366) is 155-162/123-126/74-80 in chip 2's metal shot and
   145-147/127-130/57-65 in chip 1's: the centres of the firm ties of `gl` and `gu` read 162-166/127-128/77-85 and
   144-150/121-129/53-79 by the same cut (`tools/bc1_r12.py metal,metal1,acid col 8309 7280 7334 2 --at 0,0:gl --at
   0,-174:gu --ch rgb`), where the head's open poly is orange (165/117-121/57-60; 156-170/86-97/44-48). A tab of plain diffusion
   would be open to the land; this is closed on the land's side too.
2. **The head is the only poly that reaches it, and its entry band reads like a firm entry.** North of the box is open
   field, east of it field under the line's metal (pink in the clean shot, x 8718-8735). Along y 7362 the head's orange
   runs to x 8682; the band is a line at x 8688, a sliver at x 8690-8692 and a line at x 8694-8696: 67 / 66-64 / 47 in
   chip 2's metal shot, 72 / 73-62 / 42 in chip 1's, 81 / 95 / 68 in chip 2's stripped shot, as the poly row's entry
   into the output box of `ga` reads, and of `rax`'s five (at `ga` 68 / 59-57 / 34; 66 / 75-73 / 43; 85 / 90 / 70). **The sliver
   is closed at both ends** (`tools/px.py col 8691 7340 7384 2 metal,metal1,acid --r 0`): north of it a wall at y
   7350-7354 (44 / 46 / 53, as dark as the head's own north edge line at x 8680, 51 / 77 / 63) between field (136-163)
   and the sliver (63-74 / 64-75 / 73-105), south of it the south ring; a gap between two features would run out into
   open ground. The ties of `gl` and `gu`, where the finger comes straight down into the box, have a single trough of
   10-12 px (34-36 at its lowest in chip 2); this band is 14 px.
3. **The box lies on the land's north edge.** Under the line's metal the land's north edge is at y 7374-7375, not at
   y 7383 (chip 1's metal shot down x 8720, 8725, 8731: a bar with its minimum 39-61 at y 7374-7376; the clean shot
   73-105 at y 7372-7374 between pink field and tan; `tools/px.py col 8725 7360 7396 2 metal,metal1,acid1b,acid`): drawn,
   `D 8713,7375:8736,7386`. The first line of the box's south ring stands in line with it (chip 1's metal shot: 43 at y
   7374 on x 8703 and 40 on x 8709), then a sliver (y 7378-7380) and a second line (44-46 at y 7382-7386) on the box's
   columns only: under the metal chip 1 has 143-232 at y 7382-7384 (`tools/px.py col 8720 7364 7392 2 metal1,acid1b --r
   0`, and 8725, 8731, 8703, 8709; its next line there, y 7388-7392, is the contact's ring). The ring's first line in line with the
   entering diffusion's own edge, and its second inside it, is how a box on a diffusion reads (trap 24).
4. **What does not decide.** The clean shot has no line at all between the box's centre and the land (red 80 to 194
   down x 8703, 118 to 197 down x 8709, without a minimum) where the other three shots have the ring: that shot renders
   a tie box in the open with a bright band in place of its outline (trap 28), so its "no outline" is not used. Chip 1's
   fringed shot is black across the south ring (red 5-25 over 10 px) and shows no ground there, which excludes nothing.
   The band's width decides nothing by itself (trap 46). **Not seen: the poly inside the west band.** The tie rests on
   points 1 to 3 together.

With it `cdp2_w7344` = `cdp2_b_hl` and `cdp2_w7272` = NOT( `cdp2_b_hl` AND `cdp2_b_s7_x` ) are firm for the gate.

### Run 8 (2027-01-02): re-read items R54 and R55, the through line and the knot

Re-reading only: four pieces, nothing drawn but three shapes moved onto their places. **No connection changed**
(`tools/t.sh cdp2 sameconn.py 256a31f7` and `.venv/bin/python tools/sameconn.py 256a31f7`: `connections identical`).
Why these were to be read again: the pass that drew the through line also drew the row y 6845 as one poly between two
pads on one line of sight, and it was two rows on two nets (`busl` run 19; tracing guide, trap 33). Views, in
`cache/scratch/cdp2/`: `r8_ov1.png`, `r8_ov2.png` (1.6x, every file's trace outlined), `r8_knot_a.png`, `r8_knot_b.png`
(4x, all four shots), `r8_nleg.png` (4x), `r8_corner.png` (3.4x), `r8_pads.png` (3x), `r8_sleg_a.png`, `r8_sleg_b.png`
(4x; each of these in both metal shots and the clean shot), `r8_westrow.png` (2.35x) and `r8_chainw.png` (2x; both in
chip 2's two shots and the clean shot), overlay `r8_pads_ov.png`.

**Piece `thru`: the through line `rst_b`, from the pad (7987,6845) to the pad (7878,8315)** (R54). One metal, as drawn.

| Stretch | What was measured | Result |
|---|---|---|
| north leg, x 7981-7996, y 6862-7385 | `tools/t.sh cdp2 tl3_thin.py 7979 7997 6862 7385 --thr 176 --min 8` | dark in both chips only on bars of 8-10 px at y 6873, 6897 (the two edges of `rst_cnt`'s row y 6888), 6938, 6961 (`eof`'s row of `tc2_sr_s`), 7007 (the source's north edge), 7023, 7050 (the gate row), 7066, and 19 px at y 7087-7105 (the output box: run 7, piece `ga`); no stretch dark in one chip only |
| south leg, x 7940-7954 (drawn 3 px east until review round 17), y 7392-8205 | `tl3_thin.py 7941 7959 7392 8205 --thr 176 --min 8` | bars of 8-10 px only: y 7459, 7482, 7502, 7526 (the rows of `r10_b5_q`, `r10_b6_q`) and eight at y 7828-7990 (the four rows of channel 3); none longer |
| pad leg, x 7873-7890, y 8220-8298 | `tl3_thin.py 7871 7889 8220 8298` | no dark stretch |
| the two horizontal legs | `tools/px.py col 7968 7368 7406 2 metal,metal1,acid1b`; `col 7915 8194 8232 2` | metal y 7381-7399 and y 8205-8224 between its edge lines, the clean shot pink (protected) on the same rows; views `r8_corner.png`, `r8_pads.png`: one metal round all four corners in both chips |
| an arm leaving the line (trap 41) | `tools/eof_marm.py v 7988 6865 7385 --w 14`, `v 7950 7395 8205`, `v 7880 8222 8296`, `h 8212 7890 7942` | no flank without its edge line on any leg |
| a contact on the way (traps 15, 22) | `tools/tl5_tracks.py v 7988 6862 7385`, `v 7950 7395 8203` | the clean shot is green or neutral under the line only at y 7022 (8 px), 7065 (16 px) and 7088 (28 px): the gate row's edge, the output box's north ring and its floor (run 7: no hole); nothing on the south leg. The metal keeps its width over every row (`r8_nleg.png`, `r8_sleg_a.png`, `r8_sleg_b.png`): no pad |
| the pad (7987,6845), all round (traps 16, 32) | `tools/bc2_r11.py 7987,6845 --clean`; `tools/px.py col 7988 6858 6882 3 acid1b,metal,acid`; `row 6845 8002 8034 3 metal,metal1,acid1b,acid` | metal arrives from the south only (ring 15-17 px, then the line); north none; west 33 px of open poly (the pad's own row, `busl`'s piece `yd`) before `tc2_sr_q`'s metal x 7913-7931; east ring, 8-11 px of bare ground (chip 2 155-166/136-149/88-93), then the VSS rail's edge. The poly does not go on under the line (clean shot pink, 197-204/107-124/106-127, at y 6864-6876) nor east (chip 2's stripped shot has green at or over red at x 8017-8023) |
| the pad (7878,8315), all round | `tools/bc2_r11.py 7878,8315 --clean`; `tools/px.py col 7880 8288 8344 3 metal,metal1,acid1b`; `row 8320 7850 7908 3` | metal from the north only (17-18 px); west, ground and a dark line before `cdp3`'s metal x 7827-7847, 39 px away; south and east none. The poly leaves west only (`eof`'s row, piece `p8315`) |
| the track x 7950 south of the corner (trap 33) | `tools/px.py col 7950 8218 8290 4 metal,metal1` | `cdp3`'s metal from its pad (7943,8300) lies on the south leg's track; between the corner's edge line (y 8226) and that pad's ring (y 8278) 45 px of bare ground in both chips (161-168/131-146/81-91 and 132-153/114-124/68-88) |

Geometry corrected (an outline each; `sameconn.py` above): the south pad is drawn where its hole is, `C 7879,8321` in
`P 7858,8305:7898,8335` (it stood 6 px north: bright centre y 8318-8326 in chip 2, 8321-8324 in chip 1, the clean shot's
hole y 8315-8327, x 7874-7886); the two horizontal legs 2 px south, and after the review the south leg 3 px west
(`M 7988,7103 y7390 x7947 y8214 x7880 y8321`). The
notes and `ports.d/cdp2.txt` go on calling the pad "(7878,8315)"; the port's line gives its extent.

**Piece `knot`: the rows at x 7780-8110, y 6780-6910** (R54's row, R55). As `busl` run 19 corrected it
(`trace/busl.txt`, pieces `yd`, `ye`; this file keeps the west row to x 7800).

- **Field on y 6845 under `eofw`'s metal.** `tools/px.py row 6845 7799 7880 3 acid1b,acid,metal,metal1`, with the
  rows y 6802 and y 6888 by the same command as the control: at x 7835-7847 the clean shot is pink on y 6845
  (197-200/118-124/118-123) and cream on both controls (211-220/153-170/108-116: poly under metal); both metal shots
  have the metal at x 7835-7841 (171-199 in red). Chip 2's stripped shot is grey-green there in `r8_knot_b.png`.
- **The west row turns south west of that metal**: open poly at x 7811-7820 on all three rows (chip 2
  about 121-161/112-128/45-64), the column x 7808-7828 from y 6836 to y 6897 in `r8_knot_a.png`; then east on y 6888 under
  `eofw`'s metal, `tc2_sr_q`'s and the through line (cream in the clean shot under each, no pad), under the VSS rail, north
  at x 8070-8087 and on east on y 6845.
- **The row y 6802 from the west is the pad's**: it turns south at x 7852-7876 and east on y 6836-6852 into the pad
  (7987,6845), in the open from x 7855 to `tc2_sr_q`'s metal (orange in both metal shots: chip 2 158-169/101-127/55-65
  at x 7856-7880). A second poly, nested inside that corner 20 px east (outline at x 7895), is the row y 6802 east of
  the knot (`fld`'s).
- **The west row, from its pad to the turn** (x 7352-7808, this file's `P 7335,6836:7800,6858`): one poly. `tools/
  tl5_tracks.py rows row 7290 7840 4 6802 6823 6845 6866 6888`: poly's colours along y 6845 under every metal and in the
  gaps, pink (field) under each metal on y 6823, 6866 and 6888 east of x 7416; `r8_westrow.png`: the row unbroken in three shots, cream under the metals
  x 7424, 7468, 7533, the rails x 7573-7623 and x 7704-7752, x 7662 and x 7791, with no pad at any of them. Its pad
  (7335,6845), all round (`tools/bc2_r11.py 7335,6845 --clean`): the metal from the west ends on it (ring 16-17 px),
  the row leaves east, nothing south; north a metal passes 31-33 px away with ground between.

**Piece `chainw`: the west end of the chain output's row y 6888** (R55). `tools/tl5_tracks.py rows row 8060 8720 4 6845
6888 6866` and `r8_chainw.png`: on y 6888 the clean shot has poly's colours at x 8064-8084 (the U's east column), at the
pad (8552,6886) of the chain input (x 8535-8590, piece `cin`) and from x 8684 on (the chain output, drawn from x 8672);
everything between is pink under a metal or open ground (single samples of another colour at x 8316, 8344, 8500 and
8592 are the rims of protected margins), and chip 2's two shots show plain ground in `r8_chainw.png`. Between that pad and
the row's corner lies the VSS rail x 8595-8645, pink beneath. So the chain output has no row west of x 8672, as drawn.

**The statements that joined the chain output to the west row** (R55). In these notes: "Channel 2 west of the slices: a
knot" (corrected at its head), the through line's paragraph in Logic (its row "runs west to a pad (7335,6845)":
corrected where it stands), the Inventory's row for channel 2 and the section "Channel 2" (a line added). The Ports
table has the two ports of `ports.d/cdp2.txt` it lacked. In the glossary the row `cdp2_w#` is brought up to date. The
master list's `cdp2` rows no longer carry the statement (`grep -n 6888 notes/work-packages.md`: R55's own row only);
`notes/blocks/fld.md`'s "every line of channel 2 steps down one position" is for the handoff (true of its three lines,
not of the line from the pad (7335,6845)).

Not read in this run: the rows y 6714 and y 6756 of the knot north of y 6780 (`fld`'s; outside both items' regions),
the blemishes on the rails' metal at (7607,6832), (7745,6890) and (8404,6898) (a dark ring each in chip 2's metal shot
over pink field in the clean shot; the rails are R6's, run 3).

### Run 9 (2027-01-02): re-read items R68 (west of s3), R73, R74, R66 and R71

Re-reading only: four pieces. **No connection changed**; one outline did (the strip of node o2 in `cdp2_cmp`, 17 px
shorter: `tools/t.sh cdp2 sameconn.py 8ba90da8` and `.venv/bin/python tools/sameconn.py 8ba90da8`: `connections
identical`). Three tools are new: `tools/cdp2_r68.py` (every drawn metal that crosses a row, against both metal shots
there, and the metal nobody draws), `tools/cdp2_ends.py` (the free ends of the poly and diffusion drawn in a window,
and what is drawn within 16 px of each: places to read, it reads no photo) and `tools/cdp2_cols.py` (one column or row
of pixels at every copy of a cell). Views in `cache/scratch/cdp2/r9/` (not in git).

**Piece `r68w`: the vertical metals west of s3 where they cross channel 2's rows. All as drawn.**

R68 was left with "the slices west of x 8244". West of s3 there is no row A: what crosses the top of channel 2 there
are s1's and s2's rails, the thin metals of the left logic and `tc2`'s pieces, which end at y 6400 where this file's,
`eof`'s and `eofw`'s begin. Read: every metal that any file draws across y 6340-6420 between x 7600 and x 8960.

- `.venv/bin/python tools/cdp2_r68.py 7600 8960 6345 6369 6388 6412` (on the line y 6366, where bare poly is orange,
  on the line y 6410, and on bare ground above and between them): 20 to 24 drawn metals a row, each with metal's
  yellow inside its drawn span in at least one chip, and **no yellow in both chips that no file draws**, on all four
  rows. Neither chip has a run at three places: (8510, 6345), 20 px below that metal's end pad (its ring); (8946, 6345),
  the south end of s3's free piece of track b, which ends at y 6335 (run 3; the cell draws it to y 6345); (8554, 6412),
  dim over the line y 6410 (171/151/57 and 184/127/57; run 3 has the bar at y 6419-6430). Where one chip alone fails, a
  thin metal lies on the poly line, and the clean shot under its centre is the protected salmon of poly under metal
  (210-224/162-177/110-120), not open poly.
- `tc2`'s pieces and those that take over from them at y 6400 lie on one x each: x 7600-7620 / 7600-7623, 7652-7670 /
  7655-7669, 7695-7752 / 7704-7752, 7782-7800 / 7785-7797 (`eof`), 7827-7847 / 7829-7843 (`eofw`), 7913-7931, 8030-8075 /
  8030-8076, 8206-8248 / 8205-8251.
- The whole channel, `cdp2_r68.py 7600 8760 6434 6456 6477 6499 6521 6543 6564 6586 6607 6629 6651 6673 6694 6716 6737
  6759 6781 6803 6824 6846 6867 6890` (on each of the other eleven lines and between them): no undrawn metal (the one
  run it prints, x 8550-8557 at y 6890, is the contact pad (8552,6886) on which the metal x 8554 ends); neither chip has
  a run at (8290, 6607) and (8554, 6629) of this file's, at `cdp3`'s (8335, 6694), its end pad, and (8161, 6737 and
  6803), and at `eof`'s pad (8727,6717).
- Views `r68_7590.png`, `r68_8040.png`, `r68_8490.png` (2.8x; both metal shots and the clean shot, every file's trace
  outlined; x 7590-8950, y 6322-6432): each metal's body lies between its outlines in both chips; the line y 6366 is open
  poly in the gaps without metal (x 7935-8030, 8130-8200, 8650-8715, 8740-8770); `tc2`'s metal x 7879 ends on its pad on
  the line at (7879,6369).

This file's metals there: x 8290 (piece `wn`), s2's VSS rail x 8400, x 8510, x 8554 (piece `cin`), s2's VCC rail x 8620,
s1's rails x 8053 and 8228 (from y 6395), and x 7611, 7662, 7728, 7922 of the left logic. With `cdp3`'s reading of s3-s7
(2026-12-17) **R68 is done**.

**Piece `r73`: the latch cell's two metal pieces that are on nothing. As drawn in all twelve copies.**

R73 asks of a metal drawn "dead" or in pieces through repeated rows: does one row have the arm or contact the others
lack? The cell `cdp2_lat` has two such metals: track b's piece (`M 9336,6075 y6345`) and track c's (`M 9509,6084
y6338`). As drawn, track b's is a free piece in row A's s3 (`cdp2_a_s3_mfloat`) and in row C's s2..s7
(`cdp2_c_s#_bfloat`), the through track in row A's s4..s7, and `cdp3`'s through line in row C's s1; track c's is a free
piece in row A's s3..s7 and row C's s2..s7 (`cdp2_c_s#_mfloat`), and `tc2_sr_s`'s metal in row C's s1.

- Flanks: `.venv/bin/python tools/eof_marm.py v X Y0 Y1 --w 20` on all 24 (track b: x 9336 + dx, y 6090-6330 in row A
  and y 7566-7806 in row C; track c: x 9509 + dx, y 6100-6325 and y 7576-7801): no flank without an edge line at any.
  The dark bars stand at the same place of the cell in every copy (track b: y 6101-6114, 6132-6143, 6187-6195,
  6245-6251, 6300-6305; track c: y 6104-6115, 6131-6141, 6163-6169, 6188-6200, 6249-6255, 6311-6317), none over 17 px.
- Ends, `.venv/bin/python tools/tl5_tracks.py v X Y0 Y1` ("no metal in both"): track c's south end in row A (x 9119,
  9509, 9899, 10289, 10679; y 6300-6380): no metal from y 6332-6334 to y 6379 at all five, and the clean shot open
  ground at y 6351; in row C (y 7776-7860): from y 7807-7809 on at s2..s7, and only bars of 10-12 px at s1 (x 8338: it
  runs on south, as drawn); its north end in row C (y 7500-7580): no metal to y 7556-7568 at s2..s7. Track b's south
  end in row C: no metal from y 7807-7810 on at s2..s7, bars only at s1 (x 8165: `cdp3`'s line runs on); s3's piece in
  row A: no metal at y 6051-6084 and from y 6335.
- Mosaics of the twelve copies, 1.7x: `r73_b_metal.png`, `r73_b_acid1b.png` (x 9306-9366, y 6055-6365 of the master),
  `r73_c_metal.png`, `r73_c_acid1b.png` (x 9479-9539, y 6060-6360): no ring, pad or arm on either metal in any copy;
  the copies differ at their ends only, as drawn; the clean shot is the same under all twelve.

**Piece `r74`: the long rows under the rails. Straight, and of the layer drawn.**

`.venv/bin/python tools/rdp3_r74.py --file cdp2 --byrow` (27 rows of 290 px or more, 124 crossings under metal of
38 px or more; each row placed by its two edge lines in both metal shots at seven columns across the metal):

- Channel 1's lines y 5783, 5826, 5870, 5913, 5956, 6000, 6042 (2 to 12 crossings each): no step, largest offset of any
  column 1-6 px (the lines are 43 px apart), clean shot red over green by 45-57 (poly; the strips drawn as diffusion
  17-29).
- The chain output's line y 6888 (11 crossings): no step (largest 6 px); `cdp2_b_hl`'s diffusion line y 6957 (11): red
  over green by 18-29, diffusion.
- The strobes' rows y 6324 (`wr_r11`, five pieces, 10 crossings) and y 7800 (`wr_r10`, seven, 14), and the rows y 6847,
  7086, 7300, 7344, 7472, 7513 of the left logic: offsets 0-8 px.
- `rdp3_r74.py --file cdp2` prints the eleven crossings flagged STEP: at each, one column of the seven has no pair of
  lines in either chip (the column 7 px inside the west edge of a VCC rail, beside the cell's VCC contact, or the
  column at the end of a cell's piece), and the columns on both sides of it stand at +0 to +2 px. No row leaves its
  place under a rail. Four crossings are flagged for the layer on the clean shot's blue alone (121-128 against a limit
  of 121, or 76 at the east end of the diffusion line); their red minus green is the drawn layer's.

Channels 2 and 3 are other files' rows (`bw` read channel 3's, 2026-12-22).

**Piece `ends`: the free ends of the two cells (R66, R71). As drawn, but node o2's strip is 17 px shorter.**

`tools/t.sh cdp2 cdp2_ends.py 9155 6075 9600 6345` (`cdp2_lat`, master s4) and `... 9150 6940 9605 7480` (`cdp2_cmp`)
list the ends that no box, contact or other shape of the layer takes up: nine and six, and eight gate ends. Most are
corners the tool does not see as joined, a pad's side, or a gate's end beside its own drain. Read in the photos:

- **`cdp2_lat`: the foot of n2's poly** (`P 9366,6166:9398,6245`) 6 px north of the VCC land, under the VCC rail.
  `tools/t.sh cdp2 px.py col 9384 6222 6272 2 acid1b,metal1,metal,acid`: salmon (216-218/166-174/110-115) to y 6228, the
  poly's end line at y 6236-6242 (78/50/45), a lighter band y 6244-6250 (141-171/107-132/97-122: blue 10-13 under
  green, where the poly has it 55 under), the land's own line at y 6252-6256, the land from y 6258. Two lines 15 px
  apart with ground between; the poly does not reach the land. `.venv/bin/python tools/cdp2_cols.py col 9384 6229 6262 3
  --off "<the twelve copies>"`: the same at all twelve (line at y 6235-6241, band 153-199/110-141/100-133, line at
  y 6253). **Free, as drawn.**
- **`cdp2_cmp`: the south end of node o2's strip** (`D 9251,7176:9279,7262`), between the bus line's metal (x 9238-9254)
  and m3's (x 9280-9298), 26 px north of the load strip of `ne`. `tools/cdp2_cols.py col 9256 7226 7271 3 --off "-390,0
  0,0 390,0 780,0 1170,0 -390,-1778 0,-1778 390,-1778 780,-1778 1170,-1778"` (the clean shot under the bus line's
  margin): tan (187-209/172-186/118-129) to y 7226-7229, the edge at y 7232-7247, then **pink, field**
  (180-206/92-120/105-129) from y 7250-7253 to y 7271, at all ten copies (five here, five in `cdp1`'s rows). Chip 2's
  metal shot at x 9266 (`--layers metal`): one edge line at y 7244-7247 in all ten, plain ground to y 7268, then the
  edge of `ne`'s load gate. View `ends_o2.png` (4.4x, the clean shot and both metal shots). **The strip ends at
  y 7245**, level with the south edge of o2's load strip, and nothing lies between it and `ne`'s load but field. Drawn
  17 px long since the first run; now `D 9251,7176:9279,7245`. A free end either way.
- **`cdp2_cmp`: the tops of the c gate and the q gate of net y** (`P 9456,7318:9477,7432`, `P 9543,7316:9563,7397`),
  16-18 px south of net y's own diffusion (y 7285-7300). `tools/cdp2_cols.py col 9553 7284 7335 3 --layers
  acid1b,metal,metal1,acid` (under the next slice's VSS rail): tan at y 7287-7293, the edge, pink field
  (191-194/95-121/109-128) at y 7305-7314, poly from y 7317. `... col 9466 ...` (in the open): tan to y 7293, the edge,
  khaki (107-146/101-151/62-100) at y 7308-7314 with bare ground in chip 2's metal shot (141/130/73) and red equal to
  green in its stripped shot (139/134/80), poly from y 7320. **Free ends with field beyond, as drawn.**
- The hold device's strip of `cdp2_lat` has no free end (both its ends read at the twelve copies in run 7).

Five ends outside the cells that the tool lists with a diffusion or a box within 14 px (`cdp2_ends.py 7640 6900 8760
7480` and `8330 4757 9075 5800`), by `tools/t.sh cdp2 px.py row Y X0 X1 3 acid1b,metal,metal1,acid`:

- the west ends of the two series gates' upper rows (x 8350; rows 7128 and 7300, x 8300-8372), 13 px east of the L of
  diffusion of each load's tie: tan under the thin metal x 8336 to x 8333, its edge at x 8336-8339, pink field at
  x 8342-8348 (181-192/110-129/97-124; chip 2's metal shot bare ground at x 8342, 169-175/138-159/85-91), the row's
  end line at x 8348, orange poly from x 8351 in both metal shots. Free, as drawn.
- the west end of `cdp2_b_hl`'s land (x 8705; row 6955, x 8664-8716), beside the chain output's poly column
  (x 8672-8692): the column's poly at x 8682-8694 in chip 2's two shots, its east line at x 8697-8700, the land's own
  line at x 8706-8709; ground west of the column. Between the two lines a half-bright neutral sliver at x 8701-8705
  (chip 2's metal shot 72-80/61-78/41-51) that opens into bare ground north and south of the land (`tools/cdp2_cols.py
  row 6955 8690 8714 3 --at "6920 6929 6955 6983" --layers acid1b,metal,acid`: 125-142/108-119/60-76 at x 8705-8708 on
  rows 6929 and 6983). Two nets, as drawn. (Corrected after review round 18: the clean shot's green at x 8698-8703,
  which this line first gave as the ground, is the column's own rim; the control row y 6920 has it too.)
- in the latch `s0l`: the west end of the gate row y 5489 (x 8376; row 5489, x 8340-8392), 8 px east of the hold
  device's strip (x 8349-8368): the strip plain at x 8352-8364 with no poly on it in any shot, and its east edge line
  (darkest at x 8370-8373) and its interior the same on the row as on the control rows y 5465 and y 5510, where ground
  follows (`tools/cdp2_cols.py row 5489 8343 8385 3 --at "5465 5489 5510" --layers acid1b,metal`); no box. The row does
  not cross the strip. Ground is not resolved in the band x 8367-8380 in either metal shot, and the khaki sliver of the
  clean shot at x 8373-8379 is probably the poly end's rim (review round 18): the reading rests on the strip, not on
  the band. And the west end of the row y 5659 (x 8386), 14 px east of the box (8342-8371, 5645-5674): the box's
  line at x 8367-8373, ground at x 8376-8382 in both metal shots (119-131/89-130/46-71) and green-khaki in the clean
  shot, the poly's end line at x 8385. Free, as drawn.

**The q metal of `cdp2_lat_top` ends at its pad's ring** (found by review round 18; geometry only): `M 9509,5730 y6070
w=20` was drawn 8 px past it. `tools/cdp2_cols.py col 9509 6040 6088 4 --off "-390,0 0,0 390,0 780,0 1170,0" --layers
metal,metal1`: bright to y 6048, the ring y 6052-6060, open poly (orange, 145-184/98-139/37-67 and 125-151/66-93/25-52)
at y 6064-6072, a dark line, the cell's piece of track c from y 6084, at all five copies. Now `y6062`. Run 3 had the
same picture and left the end as drawn.

Not read in this run: the other ends that `cdp2_ends.py` lists outside the two cells (Not done).

### Run 10 (2027-01-02): re-read items R81, R103 and the rest of R66 and R71

Re-reading only: three pieces. **No connection changed**; the VSS lands of the latch rows' end copies and one edge in
`cdp2_cmp` are drawn onto their lines (`tools/t.sh cdp2 sameconn.py 535384d0` and `.venv/bin/python tools/sameconn.py
535384d0`: `connections identical`; 159 transistors, 123 nets, W/L unchanged). Two tools are new: `tools/cdp2_r81.py` (a
cut at 1 px at every copy of a cell: the three planes, a class letter per pixel, and with `--sum --band A B` one line
per copy: the dark lines, the sliver between them, and each plane's own maximum between the lines) and
`tools/cdp2_r81map.py` (a rectangle at 1 px per copy as a brightness map and a tint map). Below, OFF is
`"-390,0 0,0 390,0 780,0 1170,0 -390,-1778 0,-1778 390,-1778 780,-1778 1170,-1778"` and TAGS
`"s3 s4 s5 s6 s7 r11s3 r11s4 r11s5 r11s6 r11s7"`: the ten copies of `cdp2_cmp` (the R11 five placed by `trace/cdp1.txt`).

**A lesson for cuts down columns in the clean shot here**: its colour planes lag one another down a column in these rows
(red and blue about 1.5 px north of green), so a 4 px sliver between two lines reads pink at its top and green at its
bottom whatever it is. A sliver's tint is taken from each plane's own maximum between the two lines (`--sum`'s "peaks"),
or from a plateau at least 6 px long, never from one pixel row.

**Piece `r81` (R81): the box `B 9272,7166:9309,7201` of `cdp2_cmp`, ten copies.** `_p1`'s poly enters it from the north
and o2's load plate from the south; `cdp1` piece `p1` (its notes, "the width does (round 2)") made the north join firm
on the width of the dark band, which trap 46 says decides nothing. Read again in the clean shot under m3's body:

- *Field's colour at the same x* (col 9292, y 7126-7137): 194-206/113-119/119-129, G/R 0.57-0.60, B/G 1.03-1.09.
- *North band* (`cdp2_r81.py col 9292 7120 7215 --offsets "$OFF" --tags "$TAGS" --sum --band 7162 7176 --ref
  field:7126:7137`): a line at y 7165-7166 (100-115/73-92/47-67), a sliver y 7167-7170 whose peaks are
  106-137/87-113/68-91 (G/R 0.73-0.92, B/G 0.70-0.83), a line at y 7171-7173 (69-104/48-71/45-61). Over line 1 the
  sliver rises by 4-22 in red, 5-29 in green and 12-33 in blue: red least at eight copies of ten, where field would add
  red most. **The sliver is not field at any copy.** Its map (`cdp2_r81map.py 9276 7160 9316 7178`, s4 and r11s7): it
  runs x 9288-9307 on rows 7167-7169, closed on the west by a wall x 9282-9286, and on the east it runs into `_p1`'s
  step (x 9309 on) with no line across it (r11s7) or a dip to brightness 7 of 25 (s4).
- *South band* (`... --sum --band 7187 7204`): a line at y 7191-7192 (87-126/77-93/37-49), then a strip y 7193-7199 at
  full brightness, 191-225/148-175/104-129, G/R 0.73-0.83, B/G 0.69-0.76: the plate's own tint (the plate at
  y 7205-7209: G/R 0.68-0.76, B/G 0.67-0.74), and a weak line at y 7201-7202 (162-200/85-99/61-82) that runs on east as
  the plate's north edge. The plate is seen inside the box at every copy.
- *Controls.* (1) Two nets 9-12 px apart inside the cell: `ne`'s row beside the VSS strip (col 9336, y 7050-7100, under
  track b) shows one band y 7071-7083 with one minimum and no sliver: the clean shot does not resolve a narrow field
  there, so "no pink seen" proves nothing by itself. (2) Two nets 9 px apart in the open part of this file: the pad
  `P 8499,5467:8541,5505` beside node n's strip (row 5486): the pad's edge (minimum x 8541, red 72), a bump x 8543-8547
  in red only (101-104/58/46-50, G/R 0.56), the strip's line x 8550-8552; chip 2's two shots and chip 1's metal shot
  have the two minima and the bump too. That is what a narrow field between two lines looks like here, and the north
  sliver is the opposite (blue and green rise, red least). (3) The box's east side facing open field (row 7184, four
  copies): one band x 9302-9312, one minimum. (4) An edge across a continuous poly (`y`'s gate under the bus line, col
  9250): one strong line at y 7412-7413.
- *Verdict*: both joins stand at all ten copies, and no longer on a width: the north one on the sliver's tint against
  control 2 and on its open east end, the south one on the plate seen inside the box. Not seen: poly inside line 1
  (4 px); a `_p1` that lay flush against the box along 24 px and round its north-east corner without entering it would
  look the same, and no cell of the chip is built so.
- Chip 1's fringed shot (`--layer acid1`, trap 46's other test) was left out by the tracer (its planes' lags fitted
  by `--align` differ between the R10 copies, 0, and the R11 copies, -1.75 to -2.5) and read by the review (round 19):
  green over red is 0.77-0.93 in the sliver at the ten copies, 1.13-1.22 on field at the same column, and 1.09-1.21 in
  a certain field gap of the cell (row 7205, x 9157-9166; five copies of six). **That is the firmer test**: the
  clean shot does not show that certain gap pink either.

**Piece `r103` (R103): the first and last copy of each row of cells.** Mosaics of the end copy beside a middle one
(`r103_latW_*.png`, `r103_latE_*.png`, `r103_cmpW_*.png`, `r103_cmpE_*.png`), then cuts.

- *West ends of the latch rows* (row A's s3, row C's s1). The cell's VSS land is shared with the slice on its west: at
  a west end there is none, and **the land is smaller**: its south line stands at y 6202-6208 (clean shot, col 8805 at
  s3; the middle copies' at y 6222-6230 on the same column of their frame), it has no lower corner (that corner is
  where the next cell's T1 ends), and its contact is a square hole (metal ring x 8776-8806, y 6159-6191) where the
  middle copies have an oval 26 x 46 (at s4: (9184,6185)). The strobe's loop runs on 30 px west of its west side along
  the row's line and ends free under the VSS rail at x 8776 (row 6324: end line x 8774-8776, pink field x 8767-8771,
  no ring in the rail's metal); the cell does not draw that stub. Nothing else differs: band and pad at the top as
  drawn, no extra contact. Drawn: the land and its contact are taken out of `cdp2_lat` into two small cells,
  `cdp2_lat_vss` (ten copies, as before) and `cdp2_lat_vssw` (the two west ends: `C 8793,6174 s=28x30`,
  `D 8770,6150:8831,6205`), and the two stubs (`P 8776,6314:8810,6334`, `P 7995,7790:8029,7810`).
- *East ends of the latch rows* (s7 of rows A and C): the closing land east of s7 was drawn as the cell's land. Its top
  is at y 6171, not 6150 (line y 6169-6174 on cols 10745 and 10767; a middle copy's at y 6145-6150), its east edge x 10774, its
  hole round, about 26 x 26 at (10741,6194) and (10744,7669). Drawn so. No band or pad lies east of s7, and none is drawn;
  the strobes run on east as drawn.
- *Rows B* (`cdp2_cmp`, s3 and s7): the end copies are as the middle ones, edge for edge (top land: north line
  y 7183-7189, south line y 7231-7238; bottom land: north line y 7401-7406; s7's closing contact `C 10745,7430` is drawn;
  no land of a next slice's inverter lies east of s7 and none is drawn). One edge is wrong at every copy, found on the
  way: **the upper VSS land's west edge is at x 9170, not 9160** (line x 9167-9174, pink field x 9157-9164, at s3, s4,
  s5). Drawn so. At s3 the bottom land's west edge is a band x 9146-9160; left as drawn (9150).
- The end copies of `cdp2_cmp` in rows D and E are `trace/cdp1.txt`'s placement and were not read here.
- After the edit: `tools/t.sh cdp2 netlist.py`: 123 nets, 159 transistors, 0 errors, 0 warnings; overlays
  `r103_ovW.png`, `r103_ovE.png`.

**Piece `ends` (R66, R71): the five free ends outside the two cells that run 9 left.** All free, as drawn.

- *The east end of the pass gate's row in `s0l`* (drawn with a foot `P 8412,5359:8427,5388` until this run): an end
  cap with its own outline in all four shots (`r71_foot.png`, 6x), and **it ends at y 5381 and x 8423, 7 px short of
  the foot** (review round 19): chip 1's fringed shot has field (green, 105/148-154/47-61) at y 5384-5386 on col 8418
  between the cap and the line y 5388-5392 of node a's diffusion, and east of the cap; both metal shots have a dark
  band y 5380-5383. No box round the end. The foot's line is taken out (`sameconn.py 0fe46512`: `connections identical`).
- *The pad* `P 8499,5467:8541,5505` *beside node n's strip*: field between, seen (control 2 above).
- *The load plates against their VCC boxes.* (8608,5401), the box's south end in `s0l`: one line y 5399-5404 and open
  green field (122/170/100) from y 5408. (8187,7110), the plate's south end in `ga`: its end line at y 7108-7110 in the
  clean shot and y 7116 in the two metal shots. **South of it the clean shot shows an outlined olive strip, x 8181-8196,
  from y 7118 to beyond y 7290: that is trap 2's residue in the 30 px gap between `cdp3`'s thin metal (east edge x 8172)
  and the VCC metal (west edge x 8202), not a poly**: on row 7180 the chip-2 metal shot, the stripped shot and chip 1's
  metal shot are flat between the two metals' edge lines (x 8174 and x 8200), with no line at x 8183 or x 8194
  (`cdp2_r81.py row 7180 8168 8206 --layer metal`, `acid`, `metal1`; `r66_gaS2.png`).
- *The west end of the line* `D 8799,5168:9040,5184` *of piece* `hl`: a rounded end, its line at x 8793-8797 on row
  5176, pink field under the thin metals west of x 8780 (`r66_hlW.png`). Its east end is a port to `cdp1`.

### Run 11 (2027-01-02): re-read items R28 and R33

Re-reading only: two pieces. **No connection changed**; four outlines are drawn onto their lines (`tools/t.sh cdp2
sameconn.py ee8ccf4a` and `.venv/bin/python tools/sameconn.py ee8ccf4a`: `connections identical`; 159 transistors,
123 nets). One tool is new, `tools/cdp2_r33.py` (profiles down or across a rail: the clean shot's colour with a class
letter, and the red of both metal shots, one line per sample).

**Piece `r28` (R28): the eight places where a wire of this file crosses into another block**
(`.venv/bin/python tools/r28_sheets.py --prefix cdp2 --out cache/scratch/cdp2/r28`, after `--control`; sheets
`cache/scratch/cdp2/r28/cdp2-1.png`, `control-1.png`). Each is one wire for 100 px on both sides of the port, or to
the pad that ends it inside that distance:

| # | Net, layer, port | What was read | Result |
|---|---|---|---|
| 1 | `tc1_ns3`, metal, (7661,6400) | `tl5_tracks.py v 7661 6290 6510`: bars of 8-11 px at the 22 px pitch of channel 2's rows, nothing longer | one metal |
| 2 | `tc2_sr_q`, metal, (7922,6400) | `tl5_tracks.py v 7922 6290 6510`: bars of 8-14 px | one metal |
| 3 | `db_b6`, metal, (8118,7000) (the sheet lists it at x 8114, where the line was drawn until this run) | `tl5_tracks.py v 8118 6890 7110` (on the body's centre): bars north of the port; south of it 45 px without metal in both chips, y 7023-7067: looked at closer, below | one metal, no contact |
| 4 | `tc2_r5589`, poly, (8275,5261) | view `r11_p4.png` (5x, both chip-2 shots and the clean shot): the pad (8248,5262), its row east with both edge lines and no line across to x 8380 | one poly |
| 5 | `ral_stb`, poly, (8250,5370) | view `r11_p5.png`; `px.py row 5370 8254 8346 3 metal,metal1,acid,acid1b` through the two dark rings the clean shot has on the row at x 8268 and x 8320: open poly in both metal shots there (chip 2 155-166/91-123/52-58, chip 1 124-166/56-97/29-53, blue under 62), so the rings are the clean shot's gap marks (trap 2) | one poly from the pad (8204,5371) to the pass transistor |
| 6 | `tc2_r5718`, poly, (8250,5718) | view `r11_p6.png` (4.5x): the row y 5705-5730 from x 8160 east, its turn north at x 8263-8282 and east again on y 5665-5685, one outline round both corners | one poly |
| 7 | `tc2_sr_s`, poly, (8270,6952) | `px.py row 6952 8236 8316 2 metal,metal1,acid,acid1b`: in the gap x 8260-8278 between two metals open poly in both metal shots (142-159/62-116/26-55 and 105-146/50-90/27-52); the clean shot's dark ring there is the gap's | one poly to the pad (8332,6954) |
| 8 | `rst_b`, poly, (7878,8321) | view `r11_p8.png` (5x): the pad with ring and centre, its row west under `cdp3`'s thin metal to the corner at x 7790 (`eof`'s piece `p8315`), field east of the pad | one poly |

*Place 3, closer: `db_b6`'s metal over the east end of piece `ga`'s gate row.* The row `P 7922,7028:8118,7050`
(`tc2_sr_q`) ends under the metal: its rounded end's outline is a heavy arc at x 8120-8130 in the clean shot, and the
diffusion's east edge line crosses it at x 8100-8108 (views `r11_dbb6.png`, 5x in four shots, `r11_dbb6z.png`, 9x;
`textmap.py 8096 7014 8140 7066 2 --acid`). Between the two lines the row's interior, x 8110-8118, y 7030-7048, is
solid cream in both of chip 1's stripped shots (`px.py row 7040 8094 8138 2 metal,metal1,acid,acid1,acid1b`: clean
213-229/150-175/90-124, fringed 187-207/136-163/43-88, red over green by 44-63 on it), with no green and no hole.
The control, the contact of the same row's west pad (7922,7040), has its ring of green in the clean shot, a bright
centre (red 208-230) in a dark ring 40 px across in chip 2 and a 35 px pad (`textmap.py 7900 7014 7944 7066 2
--acid`). Here the metal keeps its width (the clean shot's protected ground ends at x 8134 on row 7040 as on row 6952,
an ordinary crossing 88 px north), its west edge line runs straight on, and its body is bright only over the interior
(x 8112-8116, red 176-184 in chip 2) and dim over the end's outline: trap 26's picture of a metal over the end of a
poly. **No contact; the 45 px are the row's end and the neck's edge under the metal.** Chip 2's stripped shot is not
used here: its line along the metal's east margin (x 8120-8126 over field north and south of the row) lies at
x 8116-8122 on the row and leaves 8 px of interior between two dark lines.

With it one outline: **`db_b6`'s metal is drawn on its body**, `M 8118,7000 y7395 w=14` (was on x 8114; the body is
x 8111-8125 in both metal shots on rows 7010, 7140, 7200, 7240, 7330 and 7380; `rde` run 2 had said so). The port's
extent in `ports.d/cdp2.txt` moves with it, x 8111-8125.

**Piece `r33` (R33): the two readings under a rail that these notes took from `tools/railprof.py`** (piece `ga`'s
column under the VSS rail x 8030-8076; pieces `gu` and `gl` under the VSS rail x 8375-8425). Read again by profiles
down each rail at its centre and 13-15 px inside each edge, and across it on the rows named (the clean shot's colour;
an edge underneath is a dark line across the rail in both metal shots). Colours under these two rails: field
grey-khaki at the centre (135-149/135-163/85-116) and pink towards the edges (168-195/109-138/112-131), on rows
6971-6977, 7085-7145, 7036-7072, 7237-7246 and 7411-7444; diffusion tan from edge to edge (185-205/156-192/119-143);
a gate's band 229-248/135-188/110-135.

- *`ga`* (`cdp2_r33.py col 8040,8053,8066 6956 7146 3`; `row 6974,7022,7064,7110 8016 8090 3`): the source box's north
  line at y 6980-6983 (drawn from 6985), the contact's pit and ring y 6995-7016, the gate's two lines at y 7028-7031 and
  7049-7055 (drawn 7028-7050), the node to its south line at y 7076-7080 (drawn to 7078), field below. All as drawn.
  **`railprof.py` calls y 6971-6980 and y 7085-7139 "diffusion"; both are field** (the same colours as each other, no
  line across in 60 px; trap 18), and nothing is drawn there.
- *`gu` and `gl`* (`cdp2_r33.py col 8385,8400,8415 7036 7444 3`): field to the top node's north line at y 7075-7078
  (`railprof.py`: "7040-7118 diffusion"); `gu`'s rows at y 7114-7138 and 7159-7183 with one tan node between them from
  edge to edge (y 7144-7156); its box to the south line at y 7228-7234; field y 7237-7246 between the two units, with a
  line on each side (no strip joins `gu`'s VSS box to `gl`'s output node); `gl`'s top node from its line at y 7249-7252,
  rows at y 7288-7312 and 7333-7357, one node between them (y 7318-7330), the box to its south line at y 7402-7408, field
  from y 7411 (`railprof.py`: "7361-7432 diffusion"). Every run is where it is drawn, to within the edge lines.
- **Two outlines moved**: west of each box the column's foot ends on a line at y 7201-7204 (`gu`) and y 7375-7378
  (`gl`), 8-10 px below where it was drawn (`cdp2_r33.py row 7192,7196,7200 8356 8458 3`, `row 7366,7370,7374 ...`:
  tan from x 8371 on the first two rows, the line on the third): `D 8365,7078:8446,7198` (was to 7190) and
  `D 8365,7255:8446,7372` (was to 7365). And `gl`'s box begins at its west line, x 8390-8394 on row 7388
  (`cdp2_r33.py row 7214,7388 8374 8450 2`; `gu`'s box has the same line on row 7214 and was drawn so):
  `D 8392,7360:8437,7400` (was from x 8385). Overlay `r11_cols.png`. No gate is touched (the W/L of the four
  pull-downs are as before).
- A dark patch of the clean shot at (8384-8398, 7042-7048), under the rail north of `gu`, is in no other shot (chip
  1's fringed shot 141-158/88-128/83-102 there, both metal shots bright): a blot.

## Ports

| Name | Layer | Where it crosses | Direction | What |
|---|---|---|---|---|
| `db_b4`..`db_b0` (slices K=3..7) | metal | x 8856, 9246, 9636, 10026, 10416 at y 5700 (top edge, no contact in channel 1) and at y 7821 (down below row C: they cross channel 3 without contact in s4, s5 and enter row D; drawn to y 7821 only) | into the rows | data bus bit lines; one line per slice through rows A, B and C |
| `db_b6`, `db_b5` | metal | x 8118 and x 8535 at y 7395, going up; x 8075, 8465 at y 7821 going down | in | bus lines of row C's s1, s2 (jog at the cell top) |
| `r11_b4_q`..`r11_b0_q` (slices K=3..7) | metal, contact at y 5740 | (9118,5740), (9508,5740), (9897,5740), (10287,5740), (10677,5740); beyond the contact not traced | out, to the rows above | row A latch output, same sense as the bus |
| `rax_o4` | metal | x 9334, y 5700 (the metal in s4's column, via the jumper y 5783) | ? | through track of s3, upper end |
| `rax_o4` | metal | (8335,6066) going down | ? | same net, via line 6042, to the logic left of row A |
| `rax_o3` | poly | x 9463, y 5700 going up | ? | through track of s4 (line 5870) |
| `rax_o2`, `rax_o1`, `rax_o0` | poly pads | (9725,5740), (10113,5740), (10502,5740); poly on from there right and up, not traced | ? | through tracks |
| `rax_o3` | poly | line y 5870: x 8480 (continues left) and x 10850 (continues right) | ? | the long line of the track |
| `rax_o2` | poly | line y 5913: x 8480 and x 10850 | ? | |
| `rax_o1` | poly | line y 5956: x 8480 and x 10850 | ? | |
| `cdp2_trk_s7` (old name) | poly | line y 6000: x 8480 west to the row address units, east past x 10518 (first read as its end: wrong) to a pad (10975,6000) | `rax_o0`, `notes/blocks/rab.md` | |
| `cdp2_trk_s1` | metal | x 8165, y 7395 going up | ? | through track of row C's s1 |
| `rax_o4` | poly | line y 5826: x 8480 and x 10850; band at y 5730 to x 9086, then up across y 5700 at x 9080 (`?`) | unknown | not connected to row A |
| `r10_b5_q` (R10 bit 5) | poly | x 7600, y 7246-7266, onto `busl`'s row y 7256 (`busl_y7432` (old name)) | out | output of row C's s2, line L1 (piece `r10`) |
| `r10_b6_q` (R10 bit 6) | poly | x 7600, y 7290-7310, onto `busl`'s row y 7300 | out | output of row C's s1, line L2 (piece `r10`) |
| `tc2_sr_s` = `h_eq_r2` | metal | x 8338, through row C's s1 from the pad (8332,6954) to `bw`'s pad (8340,8010) | through | no contact on the bit (piece `r70`) |
| `cdp2_b_hl` | metal | x 8725, y 7400: ends on its load (piece `gh`) | inside | comparator's wired line: low when (believed) enable and N > register |
| `vss` (chain input, piece `cin`) | poly | x 8760, y 5470-5489, going east: the chain input of the comparator in `cdp1`'s rows D and E | out | that of rows B is the same wire |
| `cdp2_w7128` | diffusion | x 9040, y 5168-5184, going east: the wired line of `cdp1`'s rows D and E | in | pulled low there (undrawn); load here (piece `hl`) |
| `cdp2_b_s7_x` | metal | x 8685, y 7300 (seen to there; goes on down into the logic left of rows B). Route: poly up at x 10811, west along channel 2's line y 6888 across the whole array, down at x 8672-8692, contact (8683,7018) | out | chain output: low when (believed) enable and N == register |
| `wr_r10` | poly | y 7800, x 10850 (east edge). Ends 46 px beyond on a contact (10894,7801) to a metal line that goes south at x 10894 (metal unbroken to y 9400 at least by profile). West end: poly colour to about x 7650, not examined | in | load strobe of row C |
| `wr_r11` | poly | y 6324, x 10850 (east edge). Ends on a contact (10896,6325) to a metal line going south at x 10896 as far as y 7715, where it must step east (to about x 10940: the same staircase cdp1 and cdp3 report) to pass row C's contact. West end: s3's cell (x 8780); the poly seen at x 8518-8690 on the same y is a separate piece (field between, x 8704-8764) | in | load strobe of row A |
| `vss` | metal | x 8794, 9184, 9574, 9964, 10354, 10744 (46 wide) at y 5960 and y 7830; x 8013, 8403 at y 7425 and 7830 | - | rails, run on both ways |
| `vcc` | metal | x 9010 + 390k (50 wide) at y 5960; x 8997 + 390k (54 wide) at y 7830; x 8229, 8619 at y 7425 | - | rails, run on both ways |
| channel 2 and 3 lines | poly | y 6366-6888 and y 7843-8017 | - | drawn by `busl`, `amrw`, `slbus`, `fld`, `eof`, `bw`; no contact in s3..s7 |
| `rst_b` | poly | the pad (7878,8315), x 7858-7898 at y 8321: the through line's south end, on west as `eof`'s row (piece `p8315`) | ? | an input of `cdp3`'s gate cluster beside its row A; the line's north end is the pad (7987,6845), reached by `busl`'s row (piece `yd`) |
| `rst_cnt` | metal | x 7290, y 6840-6856: the metal west of the pad (7335,6845) (`busl`'s piece `hb`) | ? | the pad's row runs east to x 7800 here and on as `busl`'s piece `ye` |

## Ambiguities

1. **Hold device** (9341-9446 x 6083-6142): see Logic. Same open question as rdp3's
   AMB-1. Between the block's right end (x 9431) and the output land (x 9436) there is
   one dark line, at the edge of the VCC rail; read as the metal-edge artefact over a
   continuous strip. If the strip did not reach the land the latch would be dynamic.
   **Closed 2027-01-01 (run 7, piece `hold`)**: the strip reaches the land (the line is the rail's metal edge, and the
   clean shot has diffusion in the gap on the strip's rows only) and the block's west end, in all twelve copies.
2. **Load of n2** (9320-9366 x 6188-6247): in the clean shot the strip under the gate
   block is smooth bright salmon (243,170,122) although no metal covers it on either
   chip, while q's load, also in the open, is textured orange. The geometry is drawn as
   in rdp3's cell (strip, block, gate tie); the connectivity (n2 land - strip - VCC
   land, gate tied to n2) is the only one that gives n2 a load. A thin bright line
   (x 9335-9343, y 6191-6246) shows in both metal shots over the strip. Second run: it
   is the metal of track b, which looks narrow wherever it runs over a poly block
   (Conventions); that metal is also why the block is smooth salmon (protected), so the
   colour says nothing against the load.
3. **Track b in the latch cell: contact to n2 or not** (9337,6184; and 9338,6276 on
   the VCC land). The first run read both as contacts from the speckle test, with track
   b ending at y 6190 and a second metal piece below y 6252. Second run: (a) the metal is
   one line: it only looks narrow over the n2 load, where the clean shot is protected
   over x 9320-9350 (Conventions), and it is continuous on through channel 2 and rows B
   (protected colours under it all the way; dim over the poly blocks at y 7240-7270 and
   7300-7335) to its pad at the top of row C (2026-12-24: not into row C's cell, "Run 3"); (b) with both contacts VCC would be tied to row C's n2;
   with the n2 contact alone, row A's n2, row C's n2 and a long line of channel 1 would
   be one net, and the pair of transistors at (9464,7452)/(9511,7452) in rows B would
   have n2 and q of the same latch on its two gates, never both high; (c) the two
   speckled patches sit exactly where the line steps onto and off the n2 load's poly
   block, and the same greenish speckle is found at (9338,7300) in rows B where the
   line steps onto a poly and no contact is possible; (d) the agent of rdp3 came to the
   same reading for the same cell (its AMB-6) and cdp1 saw no contact on the
   corresponding metal of its register cell. **Working assumption: no contact; track b
   is a through track.** Evidence for the first run's reading that remains: the speckle
   itself, s.d. 17-22 at (9337,6184) in all slices. What would settle it: where the
   long lines of channel 1 are driven (if by a gate output, the tracks cannot also be
   latch nodes).
5. **End of line e in s3** (8900,6115): see channel 1. A metal line that ends is
   expected to end on a contact; none is seen, as with track c over the strobe line.
4. Small dark boxes in the open beside the strobe gate (9270-9297 x 6244-6260 and
   9277-9298 x 6288-6313): read as bulges of the strobe poly over field. No diffusion
   there, so no device.

6. **Rows B: is `p1` the net of `o2`** (per slice; re-read 2026-12-17). p1 (the poly of bar 1 and of the lower NAND
   gate) has no other contact along its length, and o2 (the inverter of the left neighbour's x) would drive nothing.
   o2's arm ends in a buried-contact box (9272-9306 x 7170-7197), 8 px north of the top edge of o2's own load
   plate: read as the load's tie too (8 below). p1's poly (row y 7142-7162, a step at x 9303-9312, row y 7158-7177) wraps the same box's north-east corner.
   Measured on the median of the five copies (`tools/cdp2_medprof.py`): between p1's body and the box's inside there
   is one dark band of 10-12 px, on the north side (x 9293, y 7164-7175) and on the east (y 7168, x 9302-9312), as wide
   as the box's own edge where it faces plain field (y 7184); p1's edge line facing field is about 7 px, so a separate
   p1 with field between would need about 20. Against it: a poly and a diffusion that are certainly apart (the foot of
   `ral_stb`'s gate and node a, x 8420, y 5387-5397) show about 12 px too. **Adopted: one net**, drawn `?P`, by the
   width and by function: p1 has no other driver and o2 no other load, with the chain input at VSS the first slice's p1
   is high, and the cell is then "all bits to the left are equal". Would settle it: a sharper photo of (9300,7168).
7. **Track c and q: closed 2026-12-17** (re-read R70, piece `r70`): no contact in any copy. (First run: long contact
   at 9508,6222 to the q drain.)
8. **Loads of rows B** (piece `cmp2`, 2026-12-17): y's tie is the box on its foot and y's neck is plain diffusion under
   the edge of m4's metal (both firm). **o2's tie is open**: read at the box at its arm's end, the only box the plate
   comes near, and drawn `?P` (a light strip parts plate and box at x 9288-9304; x 9275-9287 is dark in all shots).

Run of 2026-11-20:

- **The two small boxes of `ga`** (8100-8134, 7080-7104) and (7972-8002, 7072-7100): each lies under a thin
  metal and was first drawn as a metal contact (bright in the metal shots where the metal crosses the
  box). Review round 1 compared them with nine real contacts and four known pass-overs: 20 px boxes with
  a heavy outline, tan inside, no hole at the centre, metal not widened. They are read as buried
  contacts (the load's tie; the output onto the poly row) with the metal passing over, and drawn `?B`.
  The other reading (metal contacts) would put `db_b6` on the gate of a wide pull-up and the node on the
  through line `rst_b`; the photos do not exclude it outright.
  **Closed 2027-01-01 (run 7, piece `ga`)**: both boxes read value for value like the firm boxes of the same build at
  `rax`'s five inverters and `dbus_drv`'s four, and the metal over the output box is one line without a hole.
- **The tie of `cdp2_b_hl`'s load** (the box 8690-8715, 7352-7372 at the plate's north-east corner): drawn
  `?B`. It decides that row 2 of the lower series gate is `cdp2_b_hl` (and so `cdp2_w7272`'s equation).
  **Drawn firm 2027-01-01 (run 7, piece `gh`)**: ring on four sides with a plain centre, the head's entry like `ga`'s,
  the box on the land's north edge. The poly inside the 14 px entry band is not seen; no copy of the build exists.

## Not done

Nothing is undrawn in x 7600-10850, y 5700-8040 (`tools/undrawn.py`, 2026-12-17); `cdp1`'s rows D and E are drawn by
`trace/cdp1.txt`. No `?` item is left in `trace/cdp2.txt` (run 7). What is left is re-reading.

- **Next**: nothing. No item of the Re-read list that names this file is open for it (R28's and R33's rows go on
  naming other blocks). The package is finished but for the lines below, none of which is a task with a method.
- **Done for this file**: R6 (run 3), R22 (runs 4 and 5), R11 and R101 (run 6; R11 with `eof`'s two contacts in this
  region), R12, R90 and R96 (run 7), R54 and R55 (run 8), R68, R73, R74 and the cells of R66 and R71 (run 9), R81, R103
  and the free ends outside the cells of R66 and R71 (run 10), R28 (the eight places listed under this file by
  `tools/r28_sheets.py --count`) and R33 (run 11).
- Not read for R103: the end copies of `cdp2_cmp` in rows D and E (`trace/cdp1.txt` places them; `cdp1`'s).
- Sizes R22 did not read: the comparator's and the left logic's loads; the hold devices; the north edge of the land under
  the two pull-downs of net y in `cdp2_cmp` (drawn y 7322-7324, the lines across the two gates stand at y 7329-7331: 41 and
  43 drawn, 37 and 40 between the lines). The cell draws its pieces of tracks b and c 6-10 px past their south ends
  (to y 6345 and 6338; the metals end at y 6332-6335).
- The implant of the hold device (depletion, gate at VSS) is believed, not seen (Logic, row A).
- The strobes `wr_r10`, `wr_r11` east of x 10895 are `wrs`'s; channels 2 and 3 are drawn by `busl`, `amrw`, `slbus`,
  `fld`, `eof`, `bw`; row D is `cdp3`'s row A (R14).


## Review

(Earlier runs' reviews are in the journal; this section starts with the run of 2026-11-20.)

Round 1 (full review of piece `ga`; fresh Fable 5.2 reviewer; 2026-11-20 17:37 -0600; commit bdab944; images
`cache/scratch/cdp2/review-1/`). Told to suspect: the pad of `db_b6`'s metal (buried contact or plain
pad); the join of the west poly row to the node; the thin metal x 7978-8000 over its length; the metal
x 7922; diffusion round the gate's ends; anything left out. Checked: the metal x 7922 one metal from
y 6400 to its pad; the gate row across the whole diffusion; the rail contact, none on the node; the
block across the whole strip, both box contacts on the VCC metal, both rails joined to row C's; the
metal x 8114 continuous to y 7395 and on north; the thin metal 6845-8315 one metal through both jogs
with real end pads; the rows y 6845 and y 7086 continuous. Not checked: `tc2`'s side north of y 6400;
the metals beyond the two port stubs.

Findings:

1. **Changes connections.** `C 8112,7088` and `C 7990,7084` are not metal contacts: both boxes look like
   a thin metal passing over a buried-contact box (compared with five poly pads and four thin-metal
   diffusion contacts, which all show a 35 px pad, a hole or pits, a square ring; and with four known
   pass-overs, which look like these). The east box abuts the neck. Confirmed (`px.py` rows across both
   metals at the boxes and away from them; the clean shot's centres). Fixed: both contacts removed,
   both boxes drawn `?B`; the gate is `tc1_ns3` = NOT `tc2_sr_q`, and the two thin metals are no
   longer on it (`db_b6`; the through line renamed `rst_b`).
2. Geometry: the block's west edge is x 8169 (drawn 8160) and the diffusion's about 8149 (drawn 8140).
   Fixed.
3. Left out, no connection here: a thin metal x 8152-8166 crossing the gate (row C's track b's line).
   Recorded in Not done.

Round 1: one finding that changes connections, fixed; two geometry or notes findings.

Round 2 (fix check of round 1's fixes; fresh Fable 5.2 reviewer; 2026-11-20 17:53 -0600; against commit bdab944; images
`cache/scratch/cdp2/review-2/`). Checked at 5x or more with profiles and text maps: the east box (metal
of unchanged width, no pad, the clean shot's centre 195/180/123 with no hole, fringes in the chip-2
stripped shot against a pitted pad at the real contact (7922,7040); the tail open orange poly ending by
x 8104; one edge line only between box and neck); the south-west box (the row red-brown without a field
stripe up to the box, ending at about x 7992 inside it; metal not widened, no ring); no other pad or
contact on either thin metal between y 6990 and 7150; the row does not go on east (field, then pink
under the rail); block and tail touch only the box; nothing left unconnected; the geometry
(diffusion edge x 8148, poly edge 8169-8170). `.venv/bin/python tools/sameconn.py bdab944`: exactly the
four intended differences. One marking item, no connection change: the through line's metal is dark for
19 px over the node's box (y 7087-7105), which trap 27 wants drawn `?M` with an alias: done
(`cdp2_w6845s` aliased to `rst_b`). Outside the diff: a third thin metal (x 8154-8170, y 6714-7658)
passes over the load's strip and tail without contact; noted in the trace and in Not done.

The marking's effect, measured against the commit before it: with the `?M` stretch alone (the second
label and the alias line left out) `tools/t.sh cdp2 sameconn.py 64ffb1b` and `.venv/bin/python
tools/sameconn.py 64ffb1b` both end: connections identical. With the label and alias in, the only
differences are the two "names on one net" lines for `rst_b` / `cdp2_w6845s`.

Round 2: no findings that change a connection.

Round 3 (full review of piece `gl`; fresh Fable 5.2 reviewer; 2026-11-20 18:14 -0600; commit b67770e; images
`cache/scratch/cdp2/review-3/`). Told to suspect: the output path (box, poly east, north and west; the
strip); the thin metal x 8328-8345 over the tab and L (a real contact read as a pass-over); the plate as
one poly; the tie; contacts on the two nodes; the rows separate and without pads; anything left out.
Checked: no contact on the top or middle node; the rows across the whole column and separate (field
between them at three places), no pad under the thin metal x 8525-8540; no contact of the thin metal
x 8328-8345 (width unchanged, no ring, hole or pits); the tab joined to the column; the plate one poly
with the strip's edges at y 7252 and 7282; the tie box and the vcc contact; the output poly continuous
from the box east, north along x 8509 and west along y 7171, going nowhere else. Could not check: the
two buried contacts beyond their appearance (the output box's west outline is a double line 8 px apart);
the clean shot around the output box (inverted there, trap 28: read from the other three shots).

Findings, all geometry only:

1. The band `D 8438,7272:8520,7288` is field (chip-2 stripped red minus green -14..0, like the field
   between the rows), and the node reaches the tab by an arm x 8436-8458, y 7252-7268 that was not
   drawn; the false strip was the only join. Confirmed (`px.py row 7260 / 7280 / 7323 8430 8462 4 acid`:
   red minus green 12-57 on the arm, -14..9 on the band and on the control). Fixed: strip deleted, arm
   drawn. Same net.
2. The L is x 8322-8337 (drawn to 8345). Fixed.
3. The column's edges are x 8365 and 8446 (drawn 8358 and 8440). Fixed.
4. Left out: the two thin metals over the piece (now drawn; x 8328-8345 with a `?M` over y 7268-7326,
   where it is dark in both chips: trap 27); a poly column x 8565-8590 from the north ending at y 7266,
   not joined to row 1 (field between); a contact pad near (8605,7395). The last two are in Not done.

`tools/t.sh cdp2 sameconn.py b67770e`: connections identical. `.venv/bin/python tools/sameconn.py b67770e`:
connections identical.

Round 3: no findings that change a connection.

Round 4 (full review of piece `gu`; fresh Fable 5.2 reviewer; 2026-11-20 18:37 -0600; commit c30b7f3; images
`cache/scratch/cdp2/review-4/`). Told to suspect: the pad (8530,6955) and the metal on it; the plate's
poly north to its pad and the plate's tie; a poly leaving the east box; the thin metal over the tab; the
rows and nodes; the strip into the vcc box. Checked: both rows across the whole column, the only
contact the box's, an edge bar with field north of the top node; row 2 ending at x 8350; row 1's corner
and column; the strip into the vcc box, the L and tie like `gl`'s sample for sample; the plate's poly
continuous to the pad (8290,6997), a real contact with metal from the north only; field round the east
box, no poly leaving it; the pad (8332,6954) real, its metal starting there, a pass-over at the L. Not
checked: the far end of the north metal; the `?M` stretch's continuity.

Findings:

1. **Changes a connection.** The thin metal x 8525-8540 does not reach the pad (8530,6955): it turns
   west at y 6990-7012 (as `rde` draws `db_b5`), with open poly between its corner and the pad; the
   pad's metal is x 8503-8517 from the north. So row 1 is not `db_b5`. Confirmed (`tl5_tracks.py v 8532
   6930 7160`, `h 6999 8472 8524`, `v 8510 6340 6950`; `px.py row 6930 8494 8546 4`). Fixed: the wrong
   metal removed; the north metal, its pad (8508,6325), the poly row to the pad (8680,6324) and that
   pad's metal stub drawn; the net is `cdp2_w7128`.
2. Geometry: the output poly column is x 8286-8305 (drawn 8283-8298); the tab's lower edge is y 7098
   in the gap x 8345-8365 (drawn 7105). Fixed.

Round 4: one finding that changes a connection, fixed; geometry findings.

Added with the fixes, for the same fix check: the lower gate's row 1 is drawn on east to its pad
(8682,7300) and so joined to `cdp2_b_s7_x`. The row's placeholder name of the earlier merge, `cdp2_b_s7_x`,
is kept as an alias of `cdp2_b_s7_x` in the trace (it occurs in the coordinator's journal and master
list, which are not a tracer's to edit); the next refresh can rename it.

Round 5 (fix check of round 4's fix and of the added join; fresh Fable 5.2 reviewer; 2026-11-20 18:48 -0600; against
commit c30b7f3; images `cache/scratch/cdp2/review-5/`). Checked: the metal x 8503-8517 one straight track
from y 6340 to 6962 (bars of 8-14 px at the poly rows, no hole, the protected strip unbroken), ending on
both pads; `db_b5`'s metal stopping at its corner with about 20 px of open poly up to the pad's ring; the
poly row y 6314-6334 continuous between its pads, no contact under the metals crossing it, ending at the
pad (8680,6324) (bare ground and field east of it), that pad's metal from the north only; row 1 of `gl`
continuous from x 8540 to its pad, no contact to either crossing metal; the metal x 8675-8695 from the
pad (8683,7018) to the new pad, across the row y 7252 without contact, bare ground south of y 7324; row 2
parted from row 1 and the pad by field; the geometry. `.venv/bin/python tools/sameconn.py c30b7f3`:
exactly the expected differences. Weaker evidence, recorded: the pad (8530,6955) has no bright centre in
chip 2 and the pad (8682,7300) none in chip 1 (each has the clean shot's hole and the other chip's
centre); chip-1 debris over the metal x 8675-8695 at y 7026-7083.

Round 5: no findings.

Round 6 (full review of piece `gh`; fresh Fable 5.2 reviewer; 2026-11-20 19:05 -0600; commit 9a7c108; images
`cache/scratch/cdp2/review-6/`). Told to suspect: the tie (a buried contact at all; to which side); the
plate as one poly across the whole diffusion; the row and plate as one poly; both contacts and their
metals; which supply the wide metal is; anything left out. Checked: both contacts real; the thin metal
ending on its land (no metal y 7419-7469); the wide metal continuous y 7200-7660 and `vcc` by the older
label; the plate one poly (the dark line at x 8646-8650 is the metal's edge: the same where it crosses
row 1), across both diffusion edges, its foot an overhang going nowhere; the row and plate continuous
poly at x 8641 from y 7337 to 7376, no contact under the wide metal; the box at the head's east end in
all four shots, like the control box of piece `gl`, the diffusion's north edge line absent at
x 8704-8710 (open into the land), field north and east, nothing on the VCC side. Could not check: the
box's opening south in the chip-2 shots (dark there): `?B` stays; the rail's identity beyond the label.

Findings, geometry only:

1. The plate's east edge over the channel is x 8675 (drawn 8692); only its head runs on east into the
   box. L about 40. Fixed.
2. The diffusion's north edge under and east of the plate is y 7383 (drawn 7372); the west box's 7375.
   W about 38. Fixed.

`tools/t.sh cdp2 sameconn.py 9a7c108`: connections identical. `.venv/bin/python tools/sameconn.py 9a7c108`:
connections identical.

Round 6: no findings that change a connection.

Round 7 (full review of piece `wn`; fresh Fable 5.2 reviewer; 2026-11-20 19:21 -0600; commit 79d34e1; images
`cache/scratch/cdp2/review-7/`). Told to suspect both north ends (the metal reaching the pad; a real
contact; diffusion or poly), both metals over their length (the stretch y 5682-5722; the candidate
(8684,5481); the step), contacts at the many crossings, the pad's polys. Checked: the pad (8290,5327) a
real contact with metal from the south only and poly east only; wire 1 one metal at x 8290 throughout
(at y 5682-5722 its west edge lies on a poly L, the east half bright in both chips); the contact
(8705,4810) real and on diffusion, metal from the south only; neither arm continuing past the jog; at
(8684,5481) a box under the metal's east edge, a pass-over; no hole in the clean shot on either wire.
Not checked: most row crossings at 5x (hole scan and 1.6x views only).

Findings:

1. **A port's side** (counted as a connection by the workflow; no geometry of a net changes): the land
   of the contact (8705,4810) is the west end of a diffusion band that goes on EAST from x 8726; north
   of y 4776 is field. The port was given on the north edge. Confirmed (`px.py pt 8740,4800,3 8740,4760,3
   acid`). Fixed: the land drawn to x 8745, the port moved to the east edge.
2. Geometry: the step is a square jog y 4862-4887, not a diagonal. Fixed.
3. Geometry: wire 1's poly row is 30 px long and ends on a heavy-outlined box (8335-8365, 5315-5345).
   The port is now at x 8336 and the notes say what it meets.

Round 7: one finding on a port's side, fixed; two geometry findings.

Round 8 (fix check of round 7's fixes; fresh Fable 5.2 reviewer; 2026-11-20 19:25 -0600; against commit 79d34e1; images
`cache/scratch/cdp2/review-8/`). Checked: the band one piece from the contact's ring to x 8756, no poly
or edge line across it (row y 4808 flat over x 8728-8756 in both metal shots), its edges at y 4774-4778
and 4838-4842, field north, south and west of the land, going on east under the metal at x 8760; the
jog inside the metal in both chips, no metal at x 8725; the poly row x 8312-8331 running straight into
the west outline of a box (8332-8368, 5309-5347) that reads as a buried-contact box at the poly's end
(a gap under 10 px cannot be excluded). `.venv/bin/python tools/sameconn.py 79d34e1` and `TRACE=cdp2
.venv/bin/python tools/sameconn.py 79d34e1`: connections identical.

Round 8: no findings.

Round 9 (full review of the join with `tc1_ns3`; fresh Fable 5.2 reviewer; 2026-11-20 19:39 -0600; commit 496a9cf; images
`cache/scratch/cdp2/review-9/`). Checked: the metal continuous y 6380-7075 (bars of 8-12 px at the poly
rows, nothing in the hole scan; a dark blob in the clean shot at (7665,6467) with no ring, centre or pad
and field in the chip-2 stripped shot: a blemish); the same track throughout (row cuts every 12 px from
y 6226 to 7060: x 7656-7669 in both chips, no jog, branch or pad; in line with `tc2`'s metal from the pad
(7660,6193)); the metal reaching the pad (7662,7083) with no bare ground before the ring and nothing
south of it; extraction and `sameconn.py 30c94a3` (only the two names joined and their consequences).

Round 9: no findings.

Round 10 (full review of the run of 2026-12-17: pieces `cin`, `s0l`, `hl`, `r10`, `r70`, `cmp2`; fresh Fable 5.2 reviewer; 2026-12-17
10:45 -0600; commit 995b1d43; images `cache/scratch/cdp2/review-10/`). Told to suspect: in `s0l` node a's box under the VSS rail, the
strap's join and its south end, each buried contact, the gate rows' reach; in `cin` the buried contact (8706,5480) and the metal's
crossings; in `hl` the tie and the contact (8933,4797); in `r70` the place in every copy and the through metal; in `r10` the corners and
the supply metals; in `cmp2` the join of `_p1` to the box and the two ties. Checked, at 4x or more and by profile, and found correct: all
seven transistors and five buried contacts of `s0l` (box (8440,5330) without hole or pits; the strap joined; its end (8488,5718) on solid
poly, no contact), the whole of `cin`, `hl` and `r10`, no contact in any of `r70`'s twelve copies nor on s1's metal y 7395-8010, y's foot tie and
neck in `cmp2`. Not checked: wires beyond the ports; the foot tie closely on one copy and the median only. Findings, each checked again in
the photos by the tracer:

1. `cmp2`, the tie of the load at (9314,7230), drawn firm: the plate's top edge is at y 7201, not 7193, with a light strip between it and
   the box; a join there is neither shown nor excluded. **Confirmed** (`cdp2_medprof.py v 9297` and `v 9320`): the plate redrawn from y 7201, its
   join to the box a `?P`. No net changes; the tie is marked.
2. `r70`: `tc2_sr_s` = `h_eq_r2` was called firm, but the metal passes two `?M` stretches (y 7096-7150, 7268-7326). **Confirmed**: called marked
   here, in `notes/operation.md` and in the glossary. No geometry.
3. `cmp2`, y's load plate covered field at x 9333-9345, y 7303-7340. **Confirmed** (`cdp2_medprof.py h 7320` against `h 7350`), redrawn.
   Geometry only.

After the fixes, `tools/t.sh cdp2 sameconn.py 995b1d43`: connections identical; `.venv/bin/python tools/sameconn.py 995b1d43`:
connections identical.

Round 10: no findings that change a connection.

Round 11 (full review of run 3's batch of four re-read pieces, R6: `tb`, `rails`, `bl`, `tracks`; fresh Fable 5.2 reviewer; 2026-12-24 10:55 -0600;
commit 64a8725f; 23 images in `cache/scratch/cdp2/review-11/`). Told to suspect: in `tb` whether the ground south of the pad is without
metal in both chips at all five slices (the tracer had profiled s4 only), whether the pad is a contact in each and the track arrives from the
north, a contact or an arm on the piece left over the cell, s1's line and s2's missing pad; in `rails` a break or a second metal on the two
new stretches where channel 2's poly rows cross, and the VCC rail's x through channel 2 in every slice; in `bl` and `tracks` an arm or contact
that one slice has alone and that neither the arm scan nor the dark test sees. Checked and found as drawn: the break at all five slices by
text map (y 7538-7550 at ground level in both metal shots, open in the clean shot; the cell piece from y 7556) and at 3x in four shots; the
pad at every slice (ring and bright centre in both chips, a green hole in the clean shot, s5's weaker), the track joining it from the north;
s1's line continuous y 7400-7846, s2 without metal or pad y 7400-7556; the leftover piece without contact or arm (the patch (9337,7658) is tan
without hole, ring or widening, the same in s3, s5 and row A); the two new rail stretches, one metal each, x 8031-8076 and 8204-8250, by cuts
every 14 px; the VCC rail at x 9010 + 390 k at twelve heights in all five slices; the s1 and s2 jogs; the bus lines over the tie box; track
c's gap of open poly at five slices; s3's free piece; the thin metals at 1.35-2.6x; a slice-against-slice comparison of the bus lines and
track b in both chips; `sameconn.py a437bd55` (the six new names only). Looked at and not findings: 14 px dark in both chips on the VCC rail
at y 7177-7190 in all five slices (two edges beneath); mottled metal at (9332, 6708-6722) and (8857, 6842-6851) (solid poly under both in
the clean shot); a blot of chip 2 at (9247, 7477-7489). Not checked: the two `?M` stretches of x 8336; row A's cell under track b and x 8900
over its tie boxes; the leftover piece at s3 and s5-s7 and the rails at full length beyond mosaics and text tests; chip 1 for the left
logic's thin metals, x 8338 and the s1/s2 jogs; anything north of y 5700. No findings.

Round 11 (at 64a8725f): no findings.

Round 12 (full review of run 4's one re-read piece, R22: `pass`, the latch cell `cdp2_lat`; one fresh Fable 5.2 reviewer, **started by the
coordinating session from the tracer's brief** (`cache/scratch/cdp2/brief-12.md`, unchanged; in this environment the tracing agent has no Agent
tool), its report passed back unedited; 2026-12-28 18:27 +0000; commit 295a7ccc; 6 images in `cache/scratch/cdp2/review-12/`: `q1`-`q3`,
`mA`-`mC`). Told to suspect: whether the box east of the bus line metal is joined to the land under the metal or is a separate feature whose
west outline the metal's own edge line hides; whether the flanges are diffusion (chip 2's stripped shot has red over green by only 0-10 on the
north one); the head's east edge against the strobe's east leg (a second gate); the head's west edge; whether the south flange runs on south
of y 6308; the neck; the copies (read from one text tool and two mosaics; row C and the end slices without a view of their own); T2's and
T1''s channel ends and the two load strips, read from cuts without a view. Checked and found as drawn: the head's lines at x 9294-9298,
y 6246-6250 and y 6306-6312 in both metal shots and the clean shot (4.5x, `px.py` rows and col 9282), the east line crossing the gate band,
64/23 at all twelve; one diffusion with the land under the metal (the clean shot flat tan x 9236-9262 without an outline under the metal's east
edge; its dark bar at x 9266-9272 is the margin bar, the same at the same x on the control row 6172, T2's drain; both metal shots have only the
metal's own edge line, 5-7 px, no wider than the control; a loop over all twelve copies on rows 6257 and 6301 gives the same; in s3 under track
b, col 8895, pink field, tan north flange, channel-bright gate 244/174/120, tan south flange); the east edge against the leg (row 6300: two
lines with a green sliver between at x 9300-9304; field east of the leg and north of the gate east of x 9300; no second channel, no contact);
the west edge (line at x 9224-9228 on rows 6256 and 6278, field west of it); the south flange ending at y 6308 (field from y 6316 in three
shots; a dark blob in chip 2's stripped shot at (9282,6318) is in no other shot); the neck (lines at x 9226-9232 and 9252-9258 on row 6240,
green field east; col 9243 continuous tan from the pad to the gate, two faint dips at y 6241 and 6253 of red 131-140 against 95 or less for an
outline: not a break); the copies (`tools/cdp2_r22.py` and three mosaics of chip 2's metal shot: all twelve alike; s3 without pad, ring or hole
under track b); T2 (channel-bright y 6152-6198, flank edges y 6148 and 6203), T1' (the only lines across the gate at x 9534 are y 6197 and
6251), load 1 (y 6253 and 6282 at three columns), load 2 (bright band x 9336-9351, from the clean shot only); both `sameconn.py fc496df4` runs
`connections identical`. Its remark: chip 2's stripped shot does not class the flanges (red minus green -7 to +22 by row). **Not checked**:
load 2's east edge to better than about 4 px (a dark bar lies on it at x 9354-9364 and the metal shots are ambiguous there: a width only);
the neck's top and its entry into node a's buried contact; the hold device; row C's copies in the clean shot (text profiles only); track b's
and track c's own routes. No findings; nothing was changed after the round.

Round 12 (at 295a7ccc): no findings.

Round 13 (full review of run 5's batch of three re-read pieces, R22: `cmp`, `left`, `s0l`; one fresh Fable 5.2 reviewer, **started by the
coordinating session from the tracer's brief** (`cache/scratch/cdp2/brief-13.md`, unchanged; in this environment the tracing agent has no Agent
tool), its report passed back unedited; 2026-12-30 21:18 +0000; commit 63c42504; 11 images in `cache/scratch/cdp2/review-13/`: `nand_a`, `nand_b`,
`copies_metal`, `copies_acid1b`, `ga`, `gugl`, `pass`, `inv_a`, `inv_b` among them). Told to suspect: that the widened column's two new edges
(x 9472, x 9541) are the lines of m4 and of the next VSS rail and not the diffusion's; whether the added strips are diffusion and hold channel
on both gate rows; the west part's south end against the load's gate block and m4's pad; any other poly over the added strips; the q gate's
top, read at one column a slice; the land's north edge under the c and q gates of net y; that every "fits" came from one-dimensional cuts and
one low-zoom view a piece (a land widening beside the cut, an end hidden under a margin); `s0l`'s pass transistor's east end under the rail
and the output inverter's bent gate, checked at its ends only; the copies s3, s5, s6, s7, read from text cuts. Checked and found as drawn: the
column (`px.py row` at y 7068, 7091, 7113, 7134 in three shots: one plain surface x 9482-9533 in both chip-2 shots, dark lines only at
x 9470-9473 and 9539-9542, no line at 9485 or 9533; the clean shot's own outline at x 9470 and tan at 9476-9479; under m4 pink field between the
gates and poly over field on the gate rows, so no channel under m4; pink field under the rail east of x 9545; no other poly over the added
strips, 4x views); the four copies (the same two lines on y 7091, 7113, 7155; overlays); the west part's south end (a line at y 7166-7174 at
x 9480 and 9492 in four shots, the load block's poly from y 7176: not touched; m4's pad unchanged); the q gate's top (band to y 7298, pink
field y 7306-7314, poly from y 7316-7318, the diffusion edge y 7328, all five slices); the c and q gates of net y (edges y 7328-7330 and
7367-7368 at three columns: 37-40 against 41 and 43 drawn, geometry only, as the notes say); bars 1 and 2, the inverter, the y gate of ne, the
series pair c, q; `ga` (lines x 7972 / 8105 on four rows) and the `gu` / `gl` columns (x 8364-8367 / 8444-8448); `s0l`'s pass transistor (west
line x 8341, channel-bright to x 8406 under the rail, edge x 8410-8412; khaki field north of the gate at x 8418-8426, so the gate is not
bypassed), its two pull-downs of node n, and the output inverter's bent gate along its whole length at 4x in four shots (edges x 8401 and 8520,
turning at y 5625); the extraction (64/18 and 64/16 at the ten); both `sameconn.py 3d063eb0` runs `connections identical`. Its two remarks,
not findings, nothing changed for them: the y gate of ne is drawn 14 long (x 9246-9260) between edge lines at x 9242 and x 9265 (drawn to
the inside of the lines, tracing guide section 3); `ral_stb`'s row's foot ends at about x 8421 where x 8427 is drawn. **Not checked**: the gap
between m4's pad and the VSS strip (older geometry); chip 1's fringed stripped shot anywhere; `left` and `s0l` at more than 3-4x in a second
pair of shots, apart from the inverter and the pass transistor. No findings; nothing was changed after the round
(`tools/t.sh cdp2 sameconn.py 3d063eb0` and `.venv/bin/python tools/sameconn.py 3d063eb0`: both `connections identical`).

Round 13 (at 63c42504): no findings.

Round 14 (full review of run 6's batch of five re-read pieces, R11: `e1`, `a`, `vss`, `hl`, `bus`; one fresh Fable 5.2 reviewer,
started by the tracing session; 2027-01-01 22:46 +0000; 72 tool calls; images in `cache/scratch/cdp2/review-14/`). Told to suspect:
in `hl` the 32 px between the pad's ring and the metal's body over the tie box (the bright patch: metal or the box's own centre;
whose the edge lines are; a contact hole); in `vss` the 5 px between the two contacts' rings and the land's west outline on every
copy; in `a` the clean shot's dark 6 px north of the pad; in `bus` a short gap south of the ring that every slice shows alike; in
`e1` an end short of its pad or an arm; the line across the rail at y 7470-7477.

- **One finding, a comment** (geometry only, confirmed): the comment above `M 8727,6176 y6717 w=14` in `trace/eof.txt`, and this
  file's piece `e1`, said the metal crosses nine poly rows; it crosses eight (y 6360, 6399, 6446, 6489, 6532, 6577, 6617, 6664:
  `rst_c`'s, `amrw`'s, `busl`'s and `slbus`'s five). Checked: `.venv/bin/python tools/tl5_tracks.py rows col 6190 6700 3 8727`
  has eight poly bands in the clean shot. Corrected in both (`trace/eof.txt`: commit ba9a880e, the comment only).
  `tools/t.sh cdp2 sameconn.py 080ba1b6`: `connections identical`; `.venv/bin/python tools/sameconn.py 080ba1b6`:
  `connections identical`.
- Checked and found as drawn (4x and more, two to four shots, with measurements). `hl`: the patch (8946-8952, 4824-4834) is
  metal, 215/186/98 in chip 2 and 214/174/89 in chip 1, where about 70 box centres with no metal within 6 px (x 6500-12500,
  y 3500-9500) reach at most 181/139 and 168/136; chip 2 has the metal's west edge line at x 8932-8938 on those rows and the
  clean shot none; no contact (both chip-1 stripped shots solid there, 194/171/100 and 199/169/123, against 101/108/82 and
  82/74/53 in the pad's hole). `vss`: the left hole's centre reaches x 9544-9546, the rail's own west edge, with one ring of 6
  px before the rail's metal; all ten copies alike in four shots; the land's outline at x 9500-9504 and field in the sliver x
  9494-9498 (chip 2's stripped shot, red minus green about 0) at all ten; all six rails bright on the east flank across y
  7408-7468; the line at y 7470-7477 runs on past the rail's edges on both sides. `a`: the line at y 5965-5971 is 7 px with both
  edge lines and a brighter body across it; the dark stretches either side of the pad are equal, about 15 px. `bus`: at all
  seven pads a crescent of metal's colour (y 7805-7811; chip 1 167-209/158-194) between the ring and a bar of 4-6 px on the
  land's south edge. `e1`: the dark stretch is 16 px on every side of the upper pad and 14 px north of the lower; orange open
  poly between the upper pad and `cdp2`'s metal; no arm on either flank; the clean shot protected and without a hole from y
  6186 to 6710. Blots looked at, none hiding anything: chip 2 on x 8727 at y 6207-6220; chip 1 beside the rail at (10373,
  7480-7492); the clean shot under s7's bus line at (10418, 7950) (no ring, no hole in `acid1`); chip 2 on `hl`'s metal at y
  5038-5056.
- Could not check: in `hl` the bars y 4813-4822 and y 4838-4850 cannot be seen through (too narrow for a gap; no copy of the
  build exists, `findcell.py` best 0.57); in `bus` chip 2's crescent is at or below ground brightness at three slices, which
  rest on chip 1, and south of y 7830 the lines were tested with `tools/tl5_tracks.py` only; `tools/unsure.py` was not run.

Round 14 (at 080ba1b6): no findings that change a connection.

Round 15 (full review of run 6's second batch of three re-read pieces, R101: `tbc`, `tbt`, `tc`; one fresh Fable 5.2 reviewer,
started by the tracing session; 2027-01-01 23:02 +0000; 15 images, in `cache/scratch/cdp2/review-15/`). Told to suspect: in `tc` the 8 px
south of the pad's ring (orange open poly or dim metal), at each of the five slices; in `tbc` a gap hidden in the ring's north
side and whether the ground south of the pad is bare at every slice; in `tbt` the top pads at y 5740, s4's start, a one-sided
gap at a through pad; an arm or second metal that one slice has alone.

- No finding.
- Checked and found as drawn (4.4x mosaics of every slice in both metal shots and the clean shot, chip 2's stripped shot for
  `tc`; colour profiles at 1-3 px). `tc`, all five slices: q's metal arrives from the north (a yellow sliver y 6016-6022 in
  both metal shots, clean shot pink); the stretch y 6067-6072 is open poly, chip 2 152-171/112-130/49-62 and chip 1
  130-141/76-89/31-44, against open poly nearby (156-172/114-131/50-61 and 141-152/68-90/39-45) and metal slivers of the same
  size between a ring and a poly edge (183-209/150-189 and 172-213/145-199); chip 2's stripped shot orange there with no pale
  ghost; the dark line y 6076-6082 has no edge beneath it in the clean shot, so it is the lower piece's end. `tools/follow.py`
  at its default gap bridges the place at s3 and s5 (chip 2's poly reaches red 180): the follower, not metal. `tbc`, all five:
  metal at 190-230 down to the ring from the north, clean shot pink; row 7544 plain ground right across in both metal shots,
  no edge lines at the track's x, clean shot green over red; the lower piece starts at about y 7554. `tbt`: 12-14 px of bare
  ground north of each top pad's ring (at s5-s7 the metal that begins at about y 5700 is `cdp1_s3_mfloat`, a separate
  piece); s4 starts at (9332,5869) (ground, line 5826's open poly, ground, y 5806-5848); a bright sliver on both sides of each
  through pad's ring. No arm at any pad, no slice that differs; `tools/busl_mdrawn.py` on nine rows y 5712-6070 and on y 7490
  and 7544, x 8860-10760: no undrawn metal. The notes' `rdp3_r6.py` figures came out again.
- Could not check: the clean shot is protected through `tc`'s gap, so that reading rests on the two metal shots and chip 2's
  stripped shot; "on nothing" for the cell's pieces depends on their south ends (run 3, piece `r70`), not re-read; channel 1
  was checked for undrawn metal only along those cuts; `acid1` was not used.

Round 15 (at 864c1d7a): no findings.

Round 16 (full review of run 7's batch of four re-read pieces, R12, R90, R96: `hold`, `ga`, `x8336`, `gh`; one fresh Fable 5.2
reviewer, started by the tracing session; 2027-01-01 23:40 +0000; 10 images, in `cache/scratch/cdp2/review-16/`). Told to
suspect: in `gh` the poly's entry into the box (a 14 px band in which the poly is not seen; no copy of the build), whether
the box lies on the diffusion (the new `D` strip), a metal contact instead; in `ga` the clean shot's green band under the
thin metal at the output box (a hole or not), buried or metal contacts, the redrawn outlines; in `x8336` the west edge line
missing on many rows, a hole at the foot of each L; in `hold` the west end, read mostly from chip 1's metal shot, at every
copy, `r11_b0` and `r10_b5` in particular.

- No finding in the four pieces: nothing that changes a connection, and no item to go back to `?`.
- Two remarks outside the run's changes, both confirmed and fixed, geometry only. (a) `D 7975,7076:8020,7100`, the tab of
  `ga`'s node, ran about 10 px past the tab's east outline: both metal shots have the outline at x 8008-8012 on rows 7082
  and 7090 (56-78 against 126-161 at x 8014-8020, which is ground between the tab and the VSS rail's edge line at x
  8026-8028; `tools/px.py row 7082 7996 8030 2 metal,metal1,acid1b --r 0`, and 7090). Now `D 7975,7076:8010,7100`. (b) A
  comment called the thin metal x 8154-8170 over the gate "not drawn": it is `trace/cdp3.txt`'s `M 8161,6716 y7405`; the
  comment says so now. `tools/t.sh cdp2 sameconn.py 5e43dfe6`: `connections identical`; `.venv/bin/python
  tools/sameconn.py 5e43dfe6`: `connections identical`.
- Checked and found as drawn (1-2 px maps of all five shots; 6x views). `gh`: not a metal contact (the line's metal
  starts at x 8720 and the box's centre is plain); the head's north outline (y 7351-7354) runs straight into the box's
  north ring with no notch at x 8686-8694, at 1 px in both metal shots, chip 2's stripped shot and chip 1's
  fringed one, the south line (y 7374) likewise; the band's sliver (x 8689-8692) is closed at both ends; field to the north,
  pink under the metal to the east; the land's edge under the metal is one bar at y 7372-7376 in four shots, so the new `D`
  fits. `ga`: the green band (y 7086-7092) is no hole: it spans x 7978-8008, 8 px past the metal's edge, the clean shot's
  green channel agrees with `rax`'s unit 4 within about 8 and only red is displaced, and chip 1's fringed shot is solid;
  both boxes read as `rax`'s five do; `rst_b` and `db_b6` keep their width over the boxes; the edges 7966 and 7102 fit.
  `x8336`: the east edge line at x 8347-8350 on every row of both stretches in both chips, pink and no line there in the
  clean shot; no pad; the green at each L's foot is the same fringe of the red plane, chip 1's fringed shot solid. `hold`,
  all twelve copies: east, the land's outline (28-52 at x 9438-9442 on y 6142-6152) is absent on the strip's rows (99-143)
  and the clean shot has no green there, where the rows north and south of the strip do; west, one dip at x 9342-9345 (red
  121-182), then the block. `r10_b5` and `r11_b0` read the same (`r10_b5`'s dip is the darkest and nearly matches its
  land's weak north outline, 113; the land's south-east outline there is 30-50).
- Could not check: `gh`, the poly inside the 14 px band in any shot (chip 1's clean shot is unusable at the box). `ga`, a
  break of `rst_b` on y 7088-7096 by brightness (chip 2 dark right across, chip 1 half-bright only; the reading there is
  the edge lines', piece `ga`); in the tie box chip 2's stripped shot has a dark teal patch (8119-8128, 7078-7085) that
  `rax`'s copies lack, both chip-1 shots solid. `x8336`: `gl`'s y 7284-7290 and 7310-7316 and `gu`'s y 7110-7116 and
  7138-7144, where the edge line merges with dark ground (these rest on the half-bright body and the pink strip). `hold`:
  chip 2's stripped shot separates nothing, and the west end is chip 1 only.

Round 16 (at 5e43dfe6): no findings that change a connection.

Round 17 (full review of run 8's batch of three re-read pieces, R54 and R55: `thru`, `knot`, `chainw`; one fresh Fable 5.2
reviewer, started by the tracing session; 2027-01-02 03:20 +0000; 16 images, in `cache/scratch/cdp2/review-17/`). Told to
suspect: in `thru` the south leg (read from text tests, its middle only at 1.6x), the corner at (7950,8214) and the gap to
`cdp3`'s pad on the same track, the dark stretch over the box, a second poly at either end pad, a contact on the rows
y 6888 and y 6943-6962, the three shapes moved in the run; in `knot` the field on y 6845 under `eofw`'s metal, the turn
column in a 32 px gap between two thin metals, the west row (read at 2.35x under nine metals and two rails), the U's
east column; in `chainw` the stretch under the rail x 8595-8645 and the dark ring at (8404,6898).

- No finding that changes a connection.
- One geometry note, confirmed and fixed: the south leg was drawn x 7943-7957 and its body is x 7940-7954 in both metal
  shots (`tools/px.py row 7650 7932 7964 2 metal,metal1,acid1b`, and `row 8100`: bright at x 7942-7952, the edge lines at
  x 7936-7938 and x 7956-7958). Now `M 7988,7103 y7390 x7947 y8214 x7880 y8321 w=14`. `tools/t.sh cdp2 sameconn.py
  2d1100bb`: `connections identical`; `.venv/bin/python tools/sameconn.py 2d1100bb`: `connections identical`.
- Checked and found as drawn. `thru`: one metal from pad to pad (`tools/tl5_tracks.py` on all five legs: row-edge bars and
  the box's stretch only; the whole length at 3-5x in both metal shots and the clean shot); an edge line on both flanks
  of every leg (`tools/eof_marm.py`), both corners plain with bare ground beyond in both chips; bare ground y 8228-8278
  between the corner and `cdp3`'s pad; the rows at y 6888, 6952, 7039, 7472, 7517 and the four at y 7839-7980 solid poly
  through the centre in all three stripped shots, with the end pad's hole as the control, the metal keeping its width;
  the box y 7066-7106 the same picture, value for value, as `rax`'s master box under `tc1_ns3`'s metal (`tools/px.py col
  7902 5274 5338`); at both end pads the metal from one side only and the poly leaving west only; the moved shapes on
  their features (legs y 7384-7396 and y 8208-8223, hole y 8316-8327). `knot`: field on y 6845 at x 7834-7850 four ways
  (the clean shot pink 198/119/122 like the field row y 6822, against cream on y 6802 and y 6888; chip 1's fringed shot
  green over red; chip 2's stripped shot blue 85-96 like field; both metal shots bright down x 7838 from y 6818 to 6872
  with no edge line at y 6836 or 6858); the turn column x 7811-7825 poly without a break from y 6848 to 6892; the west
  row at 4.8x straight, without a pad, solid under both wide metals, and without a branch (`tools/eof_tee.py`); the U's
  east column and the pad (7335,6845) as claimed; 10 px of ground on y 6802 at x 7880-7888 and between the rows at
  x 7862. `chainw`: no poly on y 6888 from x 8090 to 8672 (under the rail x 8595-8645 no edge line at y 6876-6900 in
  either metal shot, the clean shot grey-khaki where the row y 6845 is cream; ground at x 8653-8668, the row from
  x 8678). The rings at (8404,6898) and the spot at (7605,6830) are on chip 2 only. The extraction has `rst_b` and
  `rst_cnt` as separate nets.
- Could not check: the metal across the box's north outline bar (y 7066-7075), where no shot shows the metal's own
  lines (the east line on y 7070-7092 is in the clean shot too, so it is the box's own; continuity there rests on
  `rax`'s copies and on the margin lines of the two fringed shots); the south leg y 7540-7820 was viewed at 3.5x, not
  4x; `tools/unsure.py` was not run.

Round 17 (at 2d1100bb): no findings that change a connection.

Round 18 (full review of run 9's batch of four re-read pieces, R68, R73, R74, R66 and R71: `r68w`, `r73`, `r74`, `ends`;
one fresh Fable 5.2 reviewer, started by the tracing session; 2027-01-02 03:59 +0000; 23 images, in
`cache/scratch/cdp2/review-18/`). Told to suspect: in `r68w` the thin metals x 8290 and x 8554 where they are dim over
the poly lines, a thin metal in the gaps that the text tests would miss, the hand-over at y 6400; in `r73` a contact or
an arm at one copy of twelve, the south ends of track c's pieces, row C's copy s2; in `r74` the crossings where one
column had no pair of lines; in `ends` the 9 px band between n2's poly end and the VCC land, o2's new south end, the
row y 5489's west end against the strip, the 6 px between the land (8705,6955) and the poly column.

- No finding that changes a connection.
- Three notes, geometry or evidence only, each confirmed in the photos. (1) The land (8705,6955) and the poly column:
  the clean shot's green at x 8698-8703 is the column's own rim (the control row y 6920 has it); what separates the two
  is a half-bright sliver at x 8701-8705 that opens to ground at y 6926-6932 and y 6980-6986. The run's section is
  corrected where it stands. (2) The row y 5489's west end: neither metal shot resolves ground in the band x 8367-8380,
  and the khaki sliver is probably the poly end's rim; the reading stands on the strip's east edge line and interior
  being those of the control rows y 5465 and y 5510, and on there being no box. Corrected likewise. (3) `cdp2_lat_top`'s
  q metal was drawn to y 6070 and ends at its ring, about y 6062, with open poly at y 6064-6072 in both chips at five
  copies: now `M 9509,5730 y6062 w=20`. `tools/t.sh cdp2 sameconn.py ffac531f`: `connections identical`;
  `.venv/bin/python tools/sameconn.py ffac531f`: `connections identical`.
- Checked and found as drawn. `r68w`: the clean shot's protected runs on thirteen ground rows (y 6345-6867, x 7580-8980)
  and on all thirteen poly lines each lie on a drawn metal, none in the gaps, no pad at any crossing (the only extras
  the pad ring (8683,6324) and open poly at (7812-7824, 6867)); the thin metals x 8290, 8554, 8510 by `tools/tl3_thin.py
  --thr 176`: edge bars of 8-12 px, the longest 16 px above the pad (8552,6886); the hand-over at y 6400 straight.
  `r73`: mosaics of the twelve copies and a numeric comparison of each copy with the median: the copies differ at their
  ends only, as claimed, no pad, ring or arm; track c's south end over the strobe row solid poly in both chip-1
  stripped shots, the metal keeping its width; both pieces free at row C's s2. `r74`: `tools/rdp3_r74.py` reproduced
  (eleven STEP flags, each one column only); a band tracker of the reviewer's own has each row within 8 px of its drawn
  y across every rail, the open stretches poly's orange in both metal shots, y 6957 plain. `ends`: the foot of n2's
  poly, 14 px of grey-khaki field at x 9392 in all twelve copies (the poly's end is diagonal); o2's strip ends at
  y 7244-7248, pink field under both metals' margins to y 7274 at all ten copies; the two gate tops, the row ends at
  x 8350 and the row y 5659 (a ground sliver in three shots) free.
- Could not check: `tools/unsure.py` was not run; not every one of the 124 crossings was viewed; the other ends that
  `tools/cdp2_ends.py` lists; `r73`'s copies other than the master above 2x.

Round 18 (at ffac531f): no findings that change a connection.

Round 19 (full review of run 10's batch of three re-read pieces, R81, R103 and the rest of R66 and R71: `r81`, `r103`,
`ends`; 2027-01-02 05:12 +0000; one fresh agent on Claude Fable 5.2, started by the tracing session; at 0fe46512;
images in `cache/scratch/cdp2/review-19/`, 24).

- Told to suspect: whether the sliver in the north band of the box of `cdp2_cmp` is field, and whether any copy
  differs; the west-end land's south edge, its missing corner, T2's source on it and the square hole; the two stubs'
  ends and what they touch; the east lands' top edge; whether the land's new edge x 9170 cuts it off anything; the
  foot's single line; the olive strip south of the plate (8187,7110).
- **Finding, geometry only, confirmed**: the foot `P 8412,5359:8427,5388` of `ral_stb`'s gate row in `s0l` was drawn
  about 7 px too long: the poly ends at y 5381 and x 8422, and y 5381-5388 is field (chip 1's fringed shot at 7x: a
  green J down the foot's east side and under its end, row 5386, x 8418-8423, 101-114/151-189, where the body is
  176/137/60; a dark band y 5380-5383 across the foot in both metal shots). Checked here: `cdp2_r81.py col 8418 5364
  5400 --layer acid1`: body to y 5378, green (105/148-154/47-61) at y 5384-5386, the line at y 5388-5392; `--layer
  metal`: bright to y 5380, dark from y 5382. The foot's line is taken out and the row ends at x 8423 (its cap). It
  makes the free end firmer: field is seen south and east of it. `tools/t.sh cdp2 sameconn.py 0fe46512`:
  `connections identical`; `.venv/bin/python tools/sameconn.py 0fe46512`: `connections identical`.
- **Note on `r81`, no change**: the join stands at all ten copies, but the clean shot's tint alone is weak: a certain
  field gap in the same cell (the x box against the upper VSS land, row 7205, x 9157-9166) does not read pink in the
  clean shot either. Chip 1's fringed shot separates them by green over red: the north sliver on col 9292 0.77-0.93 at
  the ten copies, field on the same column 1.13-1.22, the certain gap on row 7205 1.09-1.21 at five copies of six (s7:
  0.92). The north band mirrors the south one (red line, strip, greenish line toward the box's centre); no copy
  differs (`r81_mos_r10.png`, `r81_mos_r11.png`). This is the stronger evidence for the piece, and a ratio of two
  planes on one pixel row does not need the planes' lags that kept the tracer from that shot.
- Checked and found correct (4x and more at the junctions; the end copies against middle ones by mosaics at 1.3-1.5x):
  the west-end lands (south line y 6202-6207 and field below at both, no lower corner, T2's source on the land as in
  the middle copies, square holes); the stubs (ends x 8776 and x 7995, field beyond, no contact: uniform salmon where
  the rail's real poly contact (8792,6096) shows a patch and a ring); the east lands (top line y 6169-6174, corner and
  round holes; nothing else east of s7: the thin metal x 10808 is `cdp4`'s, a dark spot (10727,6110) is a blemish of
  chip 2's metal shot); the comparator's land (west line x 9167-9175 at ten copies, nothing west for it to reach);
  the pad and node n's strip (two lines, a sliver between, the strip's outline straight past the pad); the VCC box's
  end y 5401; the gap south of the plate (bare in both metal shots and chip 2's stripped shot, y 7126-7427, no line at
  x 8183 or x 8194); the line's end x 8799 (rounded, no contact); the extraction and `sameconn.py 535384d0`.
- Could not check: poly inside the north band's first line (4 px; chip 2 shows the band as one dark bar); the end
  copies above 1.5x; `cdp1`'s rows D and E beyond the box and the land's edge.

Round 19 (at 0fe46512): no findings that change a connection.

Round 20 (full review of run 11's batch of two re-read pieces, R28 and R33: `r28`, `r33`; 2027-01-02 05:47 +0000; one
fresh agent on Claude Fable 5.2, started by the tracing session; at 4b264abb; images in
`cache/scratch/cdp2/review-20/`, 13).

- Told to suspect: a contact of `db_b6`'s metal on the east end of `tc2_sr_q`'s gate row (read from chip 1's two
  stripped shots, chip 2's set aside), and what the moved `M 8118` touches; the two rings on `ral_stb`'s row; the
  corner of `tc2_r5718`'s row and the gap on `tc2_sr_s`'s, each read from one view or one profile; places 1 and 2,
  read by `tl5_tracks.py` only; whether grey-khaki under a rail's middle is field at y 7085-7145 (x 8030-8076) and
  y 7036-7072, 7237-7246 (x 8375-8425); the node between each pair of gate rows; the three moved edges; anything left
  out under either rail.
- **No finding.** Checked, all as drawn: place 3 at 8x in four shots with `textmap.py --acid` and `px.py` rows and
  columns (the row's interior solid in both of chip 1's stripped shots, clean 218-236/127-176, fringed
  175-219/135-170, no green; the control pad (7922,7040) green in both on row 7042; the protected strip ends at x 8134
  on row 7040 as on the field row 7016; chip 2's stripped shot has the same red-west, green-east pattern on field
  rows and decides nothing; the tie box y 7076-7102 under the same metal has no hole in either, the metal 14 px wide
  there; `M 8118` on the body in both metal shots); places 1 and 2 by `tl5_tracks.py v` and a view (no pad or arm;
  "chip 2 fails 6457-6476" on x 7661 is a dim crossing, chip 1 bright); place 4 (row 5262 orange without a dip
  x 8270-8390 in both metal shots and chip 2's stripped shot); place 5 (both rings are the clean shot's: open poly with
  no line across at x 8264-8278 and 8306-8336 in both metal shots, column 8271 blue 52-59 on the row against 78-85 on
  the ground beside it, no box outline in either chip-2 shot); place 6 (column x 8272 continuous y 5670-5724 in chip
  2's two shots; the lower row does not run on under the metal x 8283-8300, the upper one does); place 7 (the gap open
  poly in both metal shots; the pad with ring, centre and hole; field under the rail east of it); place 8 (one poly to
  the corner, bare ground east, protected colour unbroken from the metal onto the pad). Piece `r33`: `cdp2_r33.py`
  columns and rows and three views: diffusion tan from edge to edge under both rails (190-205/170-190/130-140), every
  stretch called field khaki at the centre and pink at the edges; rows 7240 and 7243 field across x 8377-8428 between
  two separate lines, bright in both metal shots, and in chip 1's fringed shot blue 84-91 against 113-125 on diffusion;
  no line inside either middle node; all five gate rows salmon right across; the three moved edges on their lines
  (y 7201-7204, y 7375-7378, x 8389-8392); nothing undrawn under x 8030-8076 (y 6950-7455) or x 8375-8425
  (y 6930-7450); the specks on `gu`'s top node without ring or hole, the patch at (8390,7045) in the clean shot only.
  Both `sameconn.py ee8ccf4a` commands re-run by the reviewer: `connections identical`.
- Comment level, done: the table's row 3 gave the port as (8114,7000). Noted, not changed: `tools/ports.py` lists this
  file's `db_b6` port as without a partner, because `trace/rde.txt` draws the same metal on to y 7400 (so before the
  run too).
- Not checked: `tools/unsure.py` (the pieces have no `?` item); anything outside the two rails' widths, and the gate
  rows' ends west of x 8365. Seen by the way, not this file's: `tc2`'s pad (8204,5371) is dim at its centre in chip 2's
  metal shot, the other three shots show the contact.

Round 20 (at 4b264abb): no findings.

## Correction from the coordinating session (2026-11-15)

Channel 3 (y 7830-8030) was read in the clean shot from x 7950 to x 11040 while following
its five lines from the east (`notes/blocks/bw.md`). There is no contact on any of them on
the way; the lowest (y 8006-8024, the R2 match) ends on a pad with a contact (8340,8010);
the other four turn **north** at x 7790-7930 (not down, as the Ports table above says).
Their nets: y 7840 bus line B's line, y 7882 `ck_a`, y 7926 the row counter's step `rc_stepreq_n`,
y 7971 band H1's line.

## Channel 2, five of its lines identified (coordinating session, 2026-11-16)

The lines at y 6498, 6542, 6584, 6626 and 6672 are the outputs `sl3`, `sl2`, `sl1`,
`sl4`, `sl0` of the 5-bit counter in the left array's upper rows, followed from the
west (`notes/blocks/urch.md`). They pass through this block unused and go on east to the
upper right datapath. Not drawn here yet.

## Where the long lines of channel 1 come from and go to (2026-11-16)

Traced from outside this block (`notes/blocks/ras.md`, `notes/blocks/rab.md`): the lines
at y 6000, 5956, 5913, 5870, 5826 are the outputs `rax_o0` ... `rax_o4` of the five units
that take the row address selector's outputs, bit 0 on slice s7 up to bit 4 on the line
that s3 does not tie to. East of this block each ends on a pad (x 10975-11150) and goes on
in metal to the logic in front of the RA pad drivers. So row B compares row C's register
with the row address (after the selector; polarity set by the units, not traced), and the
"through tracks" are driven from the west, not by row A.

## Which registers these are (2026-11-16)

By their load strobes, followed to the strobe tracks and joined in the extraction
(`notes/blocks/wrs.md`): **row A is R11, row C is R10.** The "guess from widths only"
above is now a traced result, subject only to the decoder's numbering of its select
lines. Row B therefore compares R10's five low bits with the row address lines `rax_o#`.

## Channel 2 west of the slices: a knot (2026-11-16)

**Corrected 2027-01-02 (run 8, re-read item R55; `busl` run 19 found it).** The paragraph below is the coordinator's of
2026-11-16 and is wrong in two places, both about the line y 6844. What the photos show ("Run 8", piece `knot`):

- The lines from the west on y 6714, 6756 and 6802 each step down one position at x 7855-7960 (`fld`'s two and
  `busl`'s piece `yd`). The one that arrives on y 6845 this way is `rst_b`, and it **ends on the pad (7987,6845)**,
  whose metal is piece `ga`'s through line.
- The line from the west on y 6845 (from the pad (7335,6845): `rst_cnt`) does **not** step down to stay on y 6888.
  It turns south at x 7808-7828, runs east on y 6888 only as far as x 8086, turns north there and goes on east on
  y 6845 through the whole sliced part: a U round the pad (7987,6845) (`busl`'s piece `ye`).
- So the line y 6888 of the sliced part, this block's chain output `cdp2_b_s7_x`, is **not** the line y 6844 west of
  the knot and has nothing to do with the pad (7335,6845): it begins at x 8672, where it turns down to the pad
  (8683,7018), and between x 8090 and x 8672 there is no row on y 6888.

Found while tracing two lines through it (`notes/blocks/fld.md`): at x 7860-7960 every
line of channel 2 steps down one position by nested bends (6714 to 6756, 6756 to 6802,
6802 to 6844, and by the same rule 6844 to 6888), and east of the knot the top position
(y 6714) carries other nets (a piece between pads at x 8165 and 8320; from x 8700 the line
of `wl_h0`, which ends on a pad (11060,6712)). Identified so far, east of the knot: y 6756
`rc0_n`, y 6802 `rc0_q_buf_n`. The line at y 6888 that this block traced as its
comparator's chain output is, west of the knot, the line at y 6844, which goes to a pad
(7330,6845) and on west and north along x 6840 (not drawn).

## Corrections (coordinator, from the handoffs of 2026-11-20)

- Not done, "Row D ... (it is cdp3's untraced row A)": traced as `cdp3`'s row A (2026-11-20): the comparator of line g with R14 (y 8040-8490) over R14's latch row. Whether the bit lines join this block's bus lines above y 8040 was not examined.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Not done / the coordinator's earlier correction "Whether the bit lines join this block's bus lines ...": they do (`cdp3`, 2026-11-20, firm): `cdp3`'s bit lines of columns c2-c7 are each one metal with this block's bus line of its slice (`db_b5`..`db_b0`). The latch cell draws the metal to y 7821; `cdp3` draws y 7556-8040.
- The bus line at x 8075 is `db_b6`; whether it is `cdp3`'s c1 line e (x 8076, drawn from y 9150 south) is open: the metal between is narrow and dim inside the cluster beside `cdp3`'s row A (y 8377-8768).
- A pad (7335,6845) with a metal from the west and a poly row y 6835-6858 east to a pad (7987,6845), whose metal runs down to the pad (7878,8315): an input of that cluster (seen by `cdp3`, not drawn).

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- `rst_b`, "the metal west of the pad (7335,6845) (follower: to (6142,6847))": drawn by `busl` (piece `hb`) to an end pad (6146,6847); the wire goes on west in poly to a pad (5668,6846) and in metal along y 6849 to about x 5339 (`lc1`'s band, undrawn).

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- The reviewer of `cdp4` run 12 notes that the chain's poly row drawn to x 10842 at about y 6880-7262 ends at
  about x 10821; the track x 10808 (`cdp4_w10808`) lies lengthwise on it with no pad (no connection).

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- "A through line ... a poly row y 6845 east to a pad (7987,6845)" from the pad (7335,6845) is **two nets**
  (`busl` run 19; `trace/cdp2.txt` corrected, c17ed61: `P 7335,6836:7987,6858` became
  `P 7335,6836:7800,6858`). The pad (7335,6845), its row (to x 7800 in this file) and the metal from the
  west (piece `hb`) are `rst_cnt`: the row turns south at x 7821 to y 6888, comes back up at x 8080 and
  runs east through channel 2 on y 6845 to `wl`'s band H4. The pad (7987,6845), its metal south and the
  pad (7878,8315) are `rst_b`, whose row comes from the west on y 6802 (`rst_b`), stepping
  down at x 7861. Evidence: field on y 6845 at x 7835-7847 in the clean shot (re-read items R54, R55).
- "Channel 2 west of the slices: a knot": the rule "6844 to 6888 by the same rule" and "the line y 6888
  that this block traced as its comparator's chain output is, west of the knot, the line at y 6844" are
  wrong: the west row goes down to y 6888 and back up to y 6845 at x 8080; the chain output's row y 6888
  starts at x 8672 and has no row west of it to x 8086 (R55).
- Ports: `ports.d/cdp2.txt`'s line `rst_b M 7290,6840-6856` is `rst_cnt`'s (renamed by the
  coordinator).
- "Channel 2 lines ... not drawn": the lines y 6456 (`r3_hi_zero`) and y 6844 east of x 8080 (`rst_cnt`)
  are drawn by `busl` (pieces `yc`, `ye`). With `amrw`'s y 6410, `slbus`'s five, `fld`'s two and the
  chain output, what is left undrawn of channel 2 is the line y 6366 and pieces of the line y 6714.
- Seen by `busl`'s round-19 reviewer: the "contact (8548,6885) on a poly pad beside line 6888" is the end
  of a thin metal x 8545-8558 from the north (to y 5778) on a pad with a contact (8552,6886), whose poly
  leaves east and south; the metal crosses the rows y 6456 and y 6845 without a contact. Drawn by no
  package.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The top line of channel 2 (the HSYNC latch's clear line) is `rst_c` (`eof` run 99), drawn east through the channel to x 11036.
- **Re-read R68** (from `eof` run 99, review round 119): `M 8942,6340 y7262 w=20` (track b of s3) is drawn straight
  across channel 2's rows where both metal shots have open poly at y 6369 (x 8920-8962); the metal that crosses there
  lies at x 8894-8908 (in no trace file) and reaches the track south of y 6398 by a jog on y 6386-6398. What
  `rax_o4` is joined to may be wrong; the other slices' crossings are to be read the same way.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- **Track c of row C's slice 1 does not stop at the foot of row C** (run 123): the thin metal x 8336 runs on
  south (y 7814-7990, drawn by no one) to `bw`'s pad (8340,8010) of the R2 match, and north to the pad
  (8332,6954), whose poly row west ("not traced" in Status) is drawn by `eof`: it is `tc2_sr_s`, the HSYNC latch's
  set line. With the cell's long contact at (8337,7698) that puts R10's bit 6 and the R2 match on one wire:
  **AMB-075**, and Re-read item R70 for that contact in all fourteen copies. Do not build on `tc2_sr_s`'s equation.
- `cdp2_w6845` (old name) is `rst_b` (run 120), and the pad (7878,8315) is, as `ports.d/cdp2.txt` says, an input of `cdp3`'s
  gate cluster beside its row A: its poly leaves west, turns south at x 7790-7806 and runs east along
  y 8507-8523 to x 7900 (run 121; run 120's doubt is withdrawn).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- **Rows D and E are drawn** (`cdp1`, 2026-12-17: R11's comparator with the row address). Status, "o2 below", the pieces `hl` and `cin`, the Ports rows
  of `vss` and `cdp2_w7128` and Not done say they are not. `cdp2_w7128` = NOT(OR over the five bits of `_p1` AND `_y`), high while RA <= R11. Ambiguities 6
  and 8 (the `_p1` join, that inverter's load tie) are settled, firm (`notes/blocks/cdp1.md`, pieces `de`, `p1`).
- The Ports rows of `cdp2_trk_s3` (old name) are `db_b7`'s. `rax_o4` **is** joined to row A: line y 5826 is s3's through track by the metal x 8900 (`cdp3`; R68;
  `trace/cdp2.txt` corrected in 3e2c6b13). `cdp2_trk_s1` (metal x 8165) is `db_b7`, and so is the thin metal x 8152-8166 left out of piece `ga`.

## Corrections (coordinator, from the handoffs of 2026-12-24, third pass)

- Geometry, not changed (`rde` run 2): piece `ga`, `M 8114,7000 y7395 w=14` (`db_b6`), lies 3-4 px west of the metal's body, x 8111-8125 in both metal shots
  (`tools/rde_r17.py 8118 7000 7398`). It overlaps `rde`'s line, so nothing depends on it. (2027-01-02, run 11: drawn on x 8118.)
