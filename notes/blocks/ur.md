# ur: upper rows of the left array (x 2918-4240, y 6543-10924): two more counters

First traced 2026-11-16 (serial work). Trace: `trace/ur.txt` (the counter cell is `trace/mra.txt`'s, the clock
generator's cell `trace/wl.txt`'s). Views: `cache/scratch/ur/`. Tools: `tools/ur_strap.py` (run 2), `tools/ur_runs.py` (run 3), `tools/ur_colmap.py` (run 4), `tools/ur_rowlayer.py` and `tools/ur_rowgaps.py` (run 5), `tools/ur_rows_grid.py` (run 6).

## Status

(Rewritten 2026-12-24, run 8. The sections below this and Not done are the record, oldest first; the newest are
"Run 2" to "Run 8" at the end.)

The nine rows are **nine copies of the counter bit cell of the mid-right array** (`trace/mra.txt`,
`notes/blocks/mra.md`), placed by `@inst`, with their supply rails and through-lines drawn:

- a **4-bit counter**, rows u0-u3 (y 6543-8452): `c4l3` ... `c4l0` from the top, the **VSYNC width counter** (its
  outputs are compared with R3 bits 4-7 in `amr`);
- a **5-bit counter**, rows u4-u8 (y 8539-10924): `sl4` ... `sl0` from the top, the **scan line counter** (its
  outputs are drawn to the comparator of R5: `notes/blocks/slbus.md`, `notes/blocks/rdp1.md`);

with a channel between them (y 8452-8539), and **their clock generator**, a second copy of the row counter's
(`wl_ckgen`), in the left column beside rows u0-u2. The two counters share one master clock (`lc_ck_m`) and one
slave clock (`lc_ck_s`), made from the step pulse `lc_step`; they differ in their L3 line (`c4l_l3`, `sl_l3`) and
their pass-gate line (`rst_c`, `sl_gab` (old name) = `rst_b`).

- **Both carry-ins are a constant 1** (run 2), each from a depletion load of its own west of the rows (cell
  `ur_ciload`): `c4l_ci` = 1 and `larr_cin_s0` = 1, both firm; `larr_cin_s0` is also the carry into `larr`'s row
  s0. So `c4l` and `sl` increment on every pulse of `lc_ck_m` on which their L3 line is low (from the equations,
  not simulated).
- **The metal over the chain poly is one line per counter** (run 2): `c4l`'s touches nothing, `sl`'s is a spur of
  `vcc`. **Line A (x 3478)** is two pieces that touch nothing (`c4l_la`, `sl_la`); none over `sl0`.
- **The five thin through-lines are drawn on their metal** (run 3): in every row each has the shape of `mra`'s
  cells `mra_l123`, `mra_rstl`, `mra_thin`. The L2 position in the sl rows is a piece of its own that touches
  nothing (`sl_l2`); the thin line's position in the sl rows is a spur of `vss`. L1 (`lc_ck_m`) and `sl_l3` end on
  their contact pads in `sl0`.
- **The scan line counter has a second reset path that the VSYNC width counter has not** (run 4, "Run 4" below):
  `sl_gab` (old name) (= `rst_b`) runs on from its foot contact (4087,11005) east and north to a thin metal x 4425-4440 east
  of the sl rows, which is the gate of **five wide pull-downs (W 119, L 21), one per sl row, each from the bit's
  slave node `sl#_q` to `vss`**. The slave node reaches the transistor by a neck of diffusion from the east end of
  the cell's top arm. So in reset both nodes of each bit of `sl` are pulled low: `sl#_m` by the cell's own
  pass-gate (as in `c4l` and the mid-right counters) and `sl#_q` by this column. There is no such column at the
  c4l rows.
- **The pull-downs' `vss` is traced** (run 5, "Run 5" below): the band below the column runs into the VSS vertical
  x 4645-4695, drawn from `busl`'s foot; and the strip of diffusion from `sl4`'s box runs north under track A into
  a tongue of `lc2`'s `vss` box.
- **The rails' ends are read** (run 5). The VCC rail x 3630 has no metal north of y ~6585 and none south of
  y ~10897: it is fed only from its foot, an arm west into the top of `larr`'s rail C. The VSS band below `sl0`
  (y 10930-10978) is one metal from `larr`'s rail D to the rail x 3913. The rails x 3021, 3110 and 3283 (drawn at
  x 3274 until run 5) run on south into `larr`'s.
- **The five poly rows from the left column and over the top of the counters are poly, each without a break**
  (run 5: R44 and R50 for this block), and the nine copies' contacts lie where the cell puts them (R34).
- **The thin lines over the cell's boxes are pass-overs in all nine rows** (run 6, "Run 6" below: re-read item R63
  for this block, each stretch read at its own place with `mra` run 10's reading of the master as the method): the
  thin line x 3955-3976 over each row's `mgate` box and over the tie box at each row's foot (in the c4l rows the
  line is `rst_b`, in the sl rows a spur of `vss`), L3 over `_nx_n`'s box (`c4l_l3`, `sl_l3`), line A over
  `_q_buf`'s neck and the line on the L2 position (`sl_l3` through the c4l rows). No contact, no pad; the metal is
  shown on both sides of each box and over its centre. Not excluded by any shot: a break inside one of a box's
  outline bars (12-16 px), as in the mid-right array.
- **The top arm's east end in the four c4l rows ends on field** (run 6: R71 for this block): no neck, no tie.
- **Re-read item R11 is done for this file** (run 7, 2026-12-24; "Run 7"): the contacts that `tools/padjoin.py
  --file ur` lists with one of this file's or `larr`'s metal items (`rst_b`'s top pad, the VSS land in nine rows and
  the rail's foot contact, the VCC rail's foot and arm, L1's and L3's pads in sl4 and sl0, the clock generator's tab)
  are as drawn; the rest of the list is `mra`'s and `wl`'s cells, read in their masters. Nothing was redrawn.
- **Re-read item R16 is done for this file** (run 8, 2026-12-24; "Run 8"): the five reset pull-downs with their
  source boxes, the two carry-in loads, every channel of the nine cell copies and of the clock generator's copy are
  read in the two chip-2 shots (`tools/ur_r16.py`, `tools/wl_open.py`, `tools/wl_edges.py`). Every connection is as
  drawn. sl3's source box, paler in chip 2 than the others, is diffusion. Geometry: the pad (3968,6410) with its
  metal and contact moved 8 px east onto the metal, the contact (3968,6520) onto its hole.
- A ports file (`ports.d/ur.txt`), with the nine outputs since run 3.

Extraction (`tools/t.sh ur netlist.py`): 0 errors. Not traced: Not done, below.

## Not done

(What is left. Coordinates in metal-shot pixels. Rewritten 2026-12-24, run 8. **Nothing of the package's own tracing
is left, and nothing of R11 or R16**: the items below are a neighbour's side, geometry remarks and a limit of the
photos.)

1. **`larr`'s side of this block's south edge** (not this package's): rail H (x 4259-4301), on which the
   pull-downs' band ends in the west, and the VSS vertical x 4645-4695 south of y 11030 run into an undrawn gate
   group of `larr` at x 4200-4720, y 11040-11260 (contacts on the vertical at about (4665,11065) and (4662,11130));
   `larr` draws its rail A from y 10900 at x 2955-3003, where there is no metal north of y ~11003 (this block's
   rail x 3021 comes down beside it and widens onto it there: drawn, review round 4), and its rail B at
   x 3112-3148, where the metal is x 3088-3135 down to y ~11035: geometry only.
2. Seen and left, geometry only: `sl1`'s source box has a cut south-west corner and `sl0`'s south-east corner ends
   at y ~10912; the VSS band's top edge east of x 3845 lies about 5 px lower than drawn; `lc2`'s `vss` box
   (`D 4588,8354:4756,8424`) is drawn inside the clean shot's green, and its outline in the metal shots is
   y ~8343-8430; in the sl rows the top arm's north edge lies about 5 px north of the cell's (y 9999 against 10004
   in the master's coordinates: run 6, E); at sl0 the rail contact drawn (3261,10901) has its hole at about
   (3260,10895), and the rail bulges west round it to x ~3242, which is not drawn (`mra`'s cell; run 7); the master
   clock metal over the generator (y ~7000-7300) is x 2738-2757, about 6 px east of `M 2740 ... w=22` (run 8, E); the
   plate of `_co`'s load ends up to 6 px further east at c4l3, c4l0 and sl0 than in `mra`'s master (run 8, C).
3. What the photos do not give (run 6): whether a thin metal is whole inside the 12-16 px outline bars of a box as
   wide as itself (the thin line over `mgate`'s box, L3 over `_nx_n`'s box: nine and eight stretches); the thin
   line's box has no copy on the die without the line over it. Nothing suggests a break.
4. Not settled (review round 6; no connection): a bright patch in both metal shots at (3484-3497, 10853-10863), west of the
   VCC arm's upper strip, over a drawn poly end and tie box, where no metal is drawn; no ring or pad. If metal, it is the
   arm's (`vcc`).
5. What run 8's re-read (R16) does not cover: a channel's flanks where they lie under a metal or within 9 px of one
   (the stripped shot has the metal's ghost there; the cuts read the edge lines only), as `mra`'s Not done 7; and the
   necks, tails and side boxes of the pull-downs' sources under the gate line and track A (run 4).


## How it was found

`tools/findcell.py` with the master rectangle of each of the four columns of the counter
cell (chain, col2, col3, col4) against the left array: nine hits each at dx -8807,
dy -3339, -2862, -2384, -1907, -1343, -866, -389, +88, +566 from the master row, scores
0.88-0.92 in the clean shot (0.67-0.78 for two columns of the bottom row, where the
bottom row of a group differs as it does in the mid-right array). An overlay of a whole
instanced row on the metal shot sits on the photo (`row_chk.png`).

Mosaics of the nine row boundaries (`lk1.png`, `lk2.png`, `tb1.png`, `tb2.png`):

- carry links row N -> row N+1 exist below u0, u1, u2 and below u4, u5, u6, u7; not below
  u3 and u8. So the carry runs upward inside each group, bit 0 at the bottom, as in the
  mid-right array;
- no row has the drain-tab extension: there are **no look-ahead lines** here. The 5-bit
  counter is a plain ripple chain;
- at u3 and u8 a poly arrives from the left (the left column): the carry-in of each
  counter. Not drawn yet. (2026-12-12: drawn in run 2, A: each ends on a depletion load of its own, a
  constant 1.)

## Clock and control lines (read in the metal shot at 2.1x at both ends and in the channel)

| Line | 4-bit counter (u0-u3) | 5-bit counter (u4-u8) |
|---|---|---|
| master clock, L1 (x 3693) | `lc_ck_m` | the same line, unbroken through the channel |
| slave clock, rail x 4218 | `lc_ck_s` | the same rail, unbroken through the channel |
| L3 (second pull-down of `_nx_g`, x 3780) | `c4l_l3`: from the north, ends plainly at y 8500 | `sl_l3`: the line that passes the 4-bit rows on the L2 position steps right in the channel onto L3 |
| pass-gate line "gab" (x 4095) | `rst_c`: from the north, ends plainly at y 8505 | `rst_b`: the line that passes the 4-bit rows at x 3968 turns east in the channel and comes down the gab position |

So unlike the three counters of the mid-right array, **these two share one master and one
slave clock**; they differ in their L3 and gab lines.

(2026-12-12, run 3: the five lines are drawn on their metal, "Run 3". L1 and `sl_l3` do not run to the bottom of
row u8: each ends in `sl0` on the pad of that row's contact. Two more lines lie in the sl rows: the L2 position's
piece `sl_l2`, which touches nothing, and the thin line's piece, a spur of `vss`. The pad of `rst_b`'s foot contact
(4087,11005) has a poly that runs on east: Not done 1.)

Top ends (y 6330-6580): four horizontal poly lines come from the west along y 6365, 6410,
6455 and 6500.

- y 6500: ends on a contact (3715,6497) at the top of L1: the master clock.
- y 6455: runs on east to a contact (4212,6455) at the top of the slave rail.
- y 6410: contact (3757,6410) at the top of the line that becomes the 5-bit counter's L3;
  and a second contact (3968,6410) under a metal that arrives from the north.
- y 6365: not looked at.
- `rst_b`'s line starts on a contact (3968,6520) fed by a poly from the east along
  y 6510-6530, and ends at the bottom on a contact (4087,11005).

The supply rails are named by structure (the cells are identical to the mid-right
array's): VSS x 3021, 3274, 3913; VCC x 3110, 3630, 4150. At the bottom the VSS rail
x 3913 runs into a wide horizontal metal (y 10930-10975).

## The clock generator (left column, x 2262-2837, y 6719-7729)

`tools/findcell.py` with the rectangle of the row counter's generator (11090,7890 to
11665,8900) finds one copy at dx -8828, dy -1171 (score 0.83; 0.92 for its right-hand
part). `trace/wl.txt` now defines the generator as the cell `wl_ckgen`; this block
places the copy with tag `lc`. Overlays on both shots sit on the photo (`gen_chk_m.png`,
`gen_chk_a.png`). The MA bundle's vertical metals pass over its two wide drivers.

```
lc_ck_s = NOR(lc_ck_m_dly, lc_step)        slave clock: metal x 2696 up to (2695,6590), poly east along y 6455
lc_ck_m = NOR(lc_step_n, lc_ck_s_dly)      master clock: metal x 2740 up to (2742,6630), poly north and east along y 6500
lc_step_n = NOT lc_step
```

So both counters of the left array step **once per pulse of `lc_step`**, as the row
counter does once per pulse of `rc_step`. They do not run on every clock cycle.

**One difference between the copies**, found on the overlay: the pad where the step
signal reaches gate band Gp is one metal track further west here, at (2412,7188). The
cell's contact had landed on the neighbouring metal x 2457, which is `clk_tl`, and the
first extraction read "the counters are clocked by CLK". At 4x that metal passes over the
band with no pad. The pad and contact are now outside the cell, drawn per copy.

**Where `lc_step` comes from**: the metal x 2400-2425 from the pad up to a contact
(2412,6278); poly east along y 6268-6290 to a contact (3345,6278); 90 px of metal south
to a contact (3345,6368); poly east along y 6355-6380 over the top of the counters to
x 5012; south down x 5003-5022 into the **left-centre logic** (followed to y 6900; it
ends on something at about (5030,7000-7150)). Not traced there.

What is left of the left column near the generator: the cell at y 7790-8000 is the
`clk_tl` inverter (`notes/blocks/tla.md`); the cells below it are not traced.

## Correction from `lc1` (coordinator, from pull request #20, 2026-11-18)

- "Where `lc_step` comes from ... it ends on something at about (5030,7000-7150). Not traced there": it
  ends on the output box of `lc1`'s gate 1 at (5006-5053, 6985-7022); `lc_step` = NOT `lc1_w7040`, the
  output of latch D's upper unit (`notes/blocks/lc1.md`).
- `trace/ur.txt`: the poly `P 3355,6368 x5012 y6900 w=20` is drawn about 9 px west of the photo's band
  (x 5011-5031) over its last stretch. Geometry only; it still overlaps.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- From `tl3` run 11 (trace corrected, a1c5d8b): the 5-bit counter's L3 line is fed only from the west
  (the poly along y 6410 west of the pad (3757,6410)); the pad (3968,6410) is `r3_hi_zero`'s, with a poly
  leaving east. The 4-bit counter's L3 is `c4l_l3` (`tl4`'s latch inverted), its gab is
  `rst_c`. `c4l_l3` and `rst_c` are drawn 10-21 px off north of y 6700 in the old reading
  (corrected); `sl_l3`'s metal steps at y ~6665-6700 (drawn at 6560) and the `vcc` line x 3630 has no
  metal from y 6330 to about 6570 (not corrected: R44).

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- The pad (3968,6410)'s poly, "leaves east along y 6402-6422 (seen to x 4256; not drawn)", is drawn end to
  end by `busl` (piece `yc`): `r3_hi_zero`'s line, 7,700 px east by three poly rows and two metals (the
  metal y 6459) to a buried-contact box (11703,6556) on a diffusion band at the foot of `amr`'s slices.

## Corrections (coordinator, from the handoffs of `tla` runs 13-14, 2026-11-28/29)

- "y 6410: contact (3757,6410) at the top of the line that becomes the 5-bit counter's L3" and the Left list's
  "the 5-bit counter's L3 source ... not followed": followed from the west (`tla` run 13). The poly along y
  6403-6421 runs 860 px from a pad (2697,6413), under the VCC link, a thin vertical metal and a VSS rail
  without a break or contact, into this file's piece `P 3560,6400:3760,6420`; on that pad ends thin metal W,
  the output of the inverter whose output was labelled u3288_n at the top of the step logic's west column. So `sl_l3` = NOT
  `rcs_u3288` (marked: W's nineteen `?M`, AMB-033), resting also on this block's reading that the metal from
  (3757,6410) is the counter's L3 line (R44).
- The top row's carry out `c4l3_co` leaves north by a 20 px poly neck from its H1 end blob to a pad
  (3175,6542) and a thin metal x 3175: it is the selector's first data input in `tla` (`c4l3_co`; `tla` run
  13). This file draws none of the chain column's metal strips (`mra`'s `mra_link` and the "separate strip
  over r0's H1 blob and H2"): one begins on the top row's blob at y ~6584 and runs south (followed to y 6816),
  with no contact on the blob seen. The cell copy's blob `P 3153,6569:3191,6606` is about 8 px generous at its
  north-west corner.
- Geometry, not edited: the slave clock's poly column `P 2686,6455 y6580 w=20` lies about 14 px east of its
  drawing (poly x 2691-2709 at y 6480 and y 6530). The comment "supply rails (wide; continue north of y 6330
  ...)" in `trace/ur.txt` holds for none of the three rails drawn from y 6560: the ground rail x 3021 begins
  at the link from R1 (top edge y ~6505), the VCC rail x 3110 at the link from R2 (y ~6411), and only the
  ground rail x 3274 runs on north (into `tl2`'s piece); at y 6565-6575 the metals measure x 3002-3046 and x
  3266-3306 (drawn 2997-3045 and 3249-3299). `tla` run 14 draws the links (R44).

## Corrections (coordinator, from the handoffs of `mra` run 5 and `eof` runs 81 and 83, 2026-11-30)

- Not done, "everything the mid-right array's cell itself still lacks (the unresolved branch of the next-value
  network)": extracted by `mra` run 5 (`notes/blocks/mra.md`, "Run 5"; review rounds 1-2). The cell is `mra`'s by
  `@inst`, so this block's nine copies change with it (`trace/ur.txt` is unchanged; nine of the chip's 28 new
  transistors and nine of its new `_q_buf` nets are here): `sl#_nx` = `sl#_q` XOR carry-in, and `c4l#_nx` likewise,
  by a pass-transistor selector between `_q_buf` = NOT `_q_n` and `_q_n`; the master takes (`_q` XOR carry-in) AND
  NOT L3 on its clock; the nets called `_rb` until then (the bottom of R) are `_q_n`; each hold device is `_q <->
  _q_buf` (the old `_z` is `_q_buf`), so the slaves are static if that device is a depletion device (AMB-002). Every
  equation of the cell is still marked by the cell's `?` items of `mra`'s runs 1-4.
- Row `sl0` is the one copy of the cell over which line A (here the line x 3478, the "la" line) does not run: node
  `_q_buf` and the neck that joins it to the hold device's far side lie in the open there. `mra`'s review round 1
  found the join at this copy.
- The carry-ins of `c4l0` and `sl0` (Not done): with run 5 a counter's bit-0 carry-in is a count enable (low: the
  master reloads its own value on the step pulse). Their sources say when a step pulse counts.
- `sl_l3` = NOT `rcs_u3288` is firm since `eof` run 83 (thin metal W's nineteen uncertain stretches drawn firm; the
  correction of 2026-11-28/29 above has "marked: W's nineteen `?M`, AMB-033"). It still rests on this block's
  reading that the metal from (3757,6410) is the counter's L3 line (R44).
- The pass-gate line of the 4-bit counter: the line of the same kind in the mid-right array, `rst_cnt`, is a copy of
  the reset (`eof` run 81: NOT `lc1_w7990`, firm). This line's own driver was not drawn then; it is `rst_c`, the
  same signal two inverters earlier (`eof` run 99: the correction of 2026-12-05 below).

## Corrections (coordinator, from the handoff of `mra` run 6, 2026-12-01)

- Wherever these notes say the equations of `sl` and `c4l` are marked by the cell's `?` items (the corrections of
  2026-11-30 above: "Every equation of the cell is still marked by the cell's `?` items of `mra`'s runs 1-4"):
  **firm since `mra` run 6** (merged 9994af1d; `notes/blocks/mra.md`, "Run 6"; review round 3) for `_ci_n`, `_co`,
  `_nx_n`, `_nx_g` = NOR(`_nx_n`, L3), `_m_n` and the bit lines, in this block's nine copies as in `mra`'s nineteen
  (the cell is `mra`'s by `@inst`; `trace/ur.txt` is unchanged). Still marked: `_q_n` and `_q_buf` (load 2's tie,
  AMB-074) and `_d` (its load's tie and two `?D`).

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The pass-gate line of `c4l` (this file's gab line of the 4-bit counter) has a driver (`eof` run 99): `tl4`'s thin metal x 4929 turns east 35 px below its pad (4929,6323) onto
  the metal y 6371, which is `rst_c` (the reset copy, NOT `rst_n`). So in each bit of `c4l` the reset pulls `_m` to vss
  (as `rst_cnt` does in `hc`, `rc`, `hsw`; the cell's node b is vss: `mra` run 7, 2026-12-10); `tcw_o3550` = NOT `rst_c`; `tl5`'s latch c is cleared by
  the reset. The line had a name of its own until the refresh of 2026-12-10 merged it into `rst_c`: where this file
  says that line "has no driver", read this.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- **`sl_gab` (old name), the pass-gate line of the 5-bit counter `sl`, is `rst_b`** (`eof` run 120): from the contact
  (3968,6520) east by two poly rows, a column and the thin metal y 6717, which `lc1`'s metal of `rst_b` joins at a
  T (5300,6717). `eof`'s port `rst_b` P (4260, 6510-6530) meets this package's poly end, which has no port line.

## Run 2 (2026-12-12): the two carry-ins, the chain column's metal, line A

Three pieces, read with the text tools (`tools/px.py`, `tools/textmap.py`, `tools/ur_strap.py`, which is
`tools/mra_strap.py` on this block's rows: every x and y it takes and prints is the master's, row r5 of the
mid-right array; a row's own place is the master's plus dx -8807 and the row's dy) and checked in views at 3.4-5x
in both metal shots and the clean shot. Each trace line in `trace/ur.txt` carries the command that gave it.

### A. The carry-ins of `c4l0` and `sl0`: a constant 1 each, from a depletion load west of the rows

What "How it was found" has as "at u3 and u8 a poly arrives from the left (the left column): the carry-in of each
counter. Not drawn yet" (2026-11-16) is this.

- **Route** (`c4l0`; `sl0`'s is the same 2472 px south). The chain poly (x 3160-3179) comes down out of the row,
  shifts about 8 px east at the end of the metal over it (foot `P 3168,8500:3188,8546`; `px.py row 8515 3144 3202
  3`: poly x 3171-3186) and turns west as a **row y 8528-8546** (edge lines y 8524-8528 and 8546-8550: `px.py col
  2940 8506 8560 2`), open at x 2890-2990, 3060-3070 and 3150-3186 and salmon in the clean shot under the VSS rail
  x 3021 and the VCC rail x 3110 (`px.py row 8534 2560 3180 10 metal,acid1b,acid`; ground at x 2880). It turns
  north at x 2888-2905 as a **column** (`px.py row 8300 / 8400 / 8480`: edge lines x 2884-2886 and 2906-2908) up to
  the load's plate. Nothing else is on the row or the column: no pad, no contact, no gate (the rails over the row
  have no ring; the column lies in open ground from y 8546 up to the load).
- **The load** (cell `ur_ciload`; `c4l0`'s at x 2806-2905, y 8053-8245, W/L 22/52 at (2851,8139); `sl0`'s the copy
  at 1,2472, at (2852,10611)). It lies in the open just east of the left column's VCC rail (x 2786-2834).
  - *Drain on VCC*: the diffusion box of `mal`'s contact (2802,8060) (`mal`: `D 2714,8030:2814,8090`, under the
    rail) runs on east under the rail's margin: `px.py col 2826 8020 8120 4 metal,acid1b`: clean tan 190-207 /
    164-178 for y 8028-8100, where the control row y 8300 is pink (field). Its edge lines at x 2826 are at y ~8022
    and ~8102 (the copy's at y ~10494 and ~10574): drawn y 8026-8100 since review round 1 (y 8053-8090 before). East of the rail it is an open diffusion
    x 2838-2907, y 8050-8104 (green in the clean shot; red over green by 18 in chip 2's stripped shot: `px.py row
    8072 2776 2916 4`).
  - *Strip*: x 2840-2862 (edge lines x 2833-2839 and 2863-2866: `px.py row 8120 / 8160 / 8175 / 8228`) from that
    diffusion south to a closed foot at y ~8245 (`px.py col 2851 8076 8262 3`: plain y 8175-8241).
  - *Plate* (the gate): poly y 8113-8165 across the strip (edge lines y 8106-8112 and 8166-8172 on `col 2851`).
    **Its west end is under the rail's east edge at x ~2818** and is 38 px short of `mal`'s poly row there (`px.py
    row 8122 / 8132 / 8142 / 8156 2752 2846 4 acid1b,metal,metal1`: salmon x 2824-2828, field x 2792-2812): it joins
    nothing in the left column.
  - *The plate's leg and the tie*: the plate's east part (x 2868-2888) runs down into a buried-contact box on the
    strip's east flank (`B 2858,8184:2890,8209`) and is the same poly as the column (east edge x ~2888 down to
    y ~8136, x ~2906 from there: `row 8120`, `row 8160`, `col 2897`). `px.py col 2877 8094 8236 3`: orange poly
    y 8115-8178, ONE dark band y 8181-8190, the box's interior y 8193-8200, its south line y 8202-8211. `px.py row
    8198 2828 2916 2` (all four shots): the strip plain x 2842-2852, ONE dark band x 2855-2868 with no ground
    colour in it, the interior x 2868-2880, the east line x 2882-2888, the column's poly x 2890-2904. One band on
    each of the two sides that matter, so the strip's tongue and the leg both reach the interior: **the load's
    source and its gate are tied, and the node is the column, that is the carry-in**. The clean shot is inverted
    over the box (tracing guide, trap 28) and was not used for it.
  - *Same build twice*: a mosaic of the two places in both metal shots and chip 2's stripped shot
    (`s_load_mos_m.png`, `s_load_mos_a.png`); the copy's offset 1,2472 is `mal`'s own between its cells there.
- **Equations**: `c4l_ci` = 1 and `larr_cin_s0` = 1 ("load only, no pull-down found"), both FIRM by
  `tools/unsure.py --equations` (no uncertain item is used). So `c4l0_ci_n` = NOT `c4l_ci` = 0 always and, by the
  cell's equations (`notes/blocks/mra.md`, "Run 5"), each counter increments on every pulse of `lc_ck_m` on which
  its L3 line is low, as `hc` and `rc` do (`mra` run 8). Not simulated.
- **`larr_cin_s0` is `sl0`'s carry-in and `larr`'s**: `sl0`'s row y 10998-11022 is the row `larr` draws as
  `P 2897,11010 x3262 w=24`, which bends down at x 3258-3295 into `larr`'s row s0 as its carry-in; `larr`'s corner
  `P 2885,10945:2910,11022` "leaves upward (not followed)" is the column to this load. The row is drawn again in
  `trace/ur.txt` (x 2888-3184) so that the file extracts alone. One load holds both counters' bit-0 carry-ins high.
- **Limits** (trap 42): the overlap of poly and diffusion inside the box is not seen; the tie is read from the two
  single bands. If the leg did not reach the strip, the column would have no driver at all and the plate would be a
  gate on a floating node, which fits nothing; if there were a second diffusion on the node it would show as a
  contact or a tongue on the 2,400 px of row and column, and none is seen in the open stretches.

### B. The metal over the chain poly: one line per counter (the mid-right array's "strap")

`mra`'s run 9 (L) found the straps of its rows to be one line, joined row to row by a thin neck (cell `mra_neck`).
Here too: `tools/ur_strap.py --min 8` lists only bars of 8-18 px in all nine rows (39 px at the jog, master
y 10241-10279, as in the master), so the neck is placed in all nine and each row's strap is the same metal as the
next row's.

- **`c4l`'s line** (net `c4l3_md`, with `c4l2_md`, `c4l1_md` as aliases): from a rounded top end at y ~6582 over
  `c4l3`'s H1 blob to a plain rounded end at y ~8505 over `c4l0`'s chain poly. `tla`'s pad (3175,6542) of
  `c4l3_co` is another metal: open poly y 6564-6573 between the two (`px.py col 3176 6528 6600 3`). No pad, ring
  or hole at either end (`s_u3junc.png`, 5x). **It touches nothing.**
- **`sl`'s line**: from a rounded top end at y ~8578 over `sl4`'s H1 blob down `sl0`'s strap into the lobe of
  `larr`'s VCC line at `sl0`'s foot (`larr`: `M 3105,10984:3178,11022`): bright without a bar from y 10966 to 11016
  on x 3173 in both metal shots, where the lobe's own north edge line is at y 10984-10988 on x 3150 (`px.py col
  3150 / 3168 / 3173 / 3177 10966 11024 2 metal,metal1,acid1b`; `textmap.py 3126 10950 3200 11030 2`). x 3173 is
  the strap's own centre; across the join itself (`px.py row 11006 / 11009 / 11012 / 11015 3148 3186 2
  metal,metal1`; review round 1) chip 1 is bright right through (R 193-220) and chip 2 dims to R 148-171 at
  x 3160-3168, a blot and not a gap (an edge line there is under 110): the join rests on chip 1. So it is
  **on `vcc`** (the four rows' `_md` are aliases of `vcc`); it has no contact anywhere, and the lobe has none on
  the poly row under it (the clean shot is uniform salmon there). A spur of the supply over the chain poly.
- Nothing changes in the logic: neither line has a contact. (In the mid-right array the same metal carries
  `rc_ci` to `hsw0`; here each carry-in has its own load.)

### C. Line A (x 3469-3487; this block's "line x 3478"): two pieces that touch nothing

Not drawn until this run (cell `ur_rowa`, the piece of one row, placed in eight rows; master in `sl1`).

- `c4l_la`: rounded top end y ~6580 over `c4l3`'s top poly row (`px.py col 3478 6560 6600 3 metal,metal1`: edge
  line y 6575-6584), rounded bottom end y ~8506 over field in the channel (`col 3478 8490 8590 4`).
- `sl_la`: rounded top end y ~8576, rounded bottom end y ~10503 just above `sl0` (`col 3478 10480 10520 3`).
  **No piece over `sl0`**: the foot of the VCC rail x 3630 lies there (and node `_q_buf` in the open, as `mra`'s
  review found).
- No pad, ring or hole at any of the four ends (`s_la_ends_m.png`, `s_la_ends_c.png`); the metal keeps its width
  through all eight rows (`s_la_rows_m.png`); no arm (`tools/ur_strap.py --flanks --x0 12272 --x1 12308 --fw 12264
  --fe 12312 --y0 9900 --y1 10520`: none in `c4l3`-`sl1`). The mid-right array's arm at the top of r10, which puts
  `rc0_q_buf` on its line A, has no copy here. In every row the line steps 10 px east for master y 10210-10298, as
  in the mid-right array.

### Ambiguities

- The tie of each load (A, Limits): drawn firm on the two single bands; the first thing for a reviewer.
- The through-lines' metal (Not done 1) is not redrawn; the undrawn L2-position and thin-line pieces of the sl rows
  are not in the trace.

## Run 3 (2026-12-12): the five thin through-lines on their metal

One batch of wiring pieces (A-D) and a lead (E). Until this run L1, the L2 position, L3, the thin line and the
reset line were each one straight line at its body position (x 3693, 3736, 3780, 3968, 4095), which is off the
metal wherever the line steps (79 stretches by `tools/bd1_audit.py`; the method of re-read item R64, as `mra`'s
runs 10-12). Read with `tools/ur_runs.py Y0 Y1 STEP X0-X1 ...` (new: the bright run of each line in both metal
shots per cut, die coordinates; windows L1 3672-3728, L2 3728-3772, L3 3772-3820, thin 3950-3992, reset 4066-4110),
`tools/px.py`, `tools/textmap.py`, `tools/ur_strap.py`, and views at 2.3-6x (`cache/scratch/ur/r3_*.png`).
`tools/t.sh ur sameconn.py 3faeb64` (the commit before): the one difference is the new name `sl_l2`; every
transistor's three nets and every equation are the same.

### A. The rows: `mra`'s cells

In every row each line has the shape of the mid-right array's cell: an east place at the row's top and foot, a body
place, and a diagonal (L1, L2, L3, the thin line) or a square dogleg (the reset line) between.

| Line | east place (top, foot, channel) | body | cell |
|---|---|---|---|
| L1 | x 3708-3722 | x 3686-3700 | `mra_l123` |
| L2 position | x 3752-3766 | x 3729-3743 | `mra_l123` |
| L3 | x 3796-3810 | x 3772-3786 | `mra_l123` |
| thin line | x 3968-3984 | x 3956-3976 | `mra_thin` |
| reset line | x 4078-4092 (a west place) | x 4088-4102 | `mra_rstl` |

Placed with dx -8807 and the row's dy: `mra_l123` in `c4l3`-`c4l0` and `sl3`-`sl1` (7), `mra_rstl` in all nine,
`mra_thin` in `c4l3`-`c4l0` and `sl3`-`sl0` (8). `sl4` and `sl0` are drawn out for L1, L2 and L3, and `sl4` for the
thin line, because lines begin and end there (C, D). Fit: `ur_runs.py 6480 6720 6 ...` (c4l3: L1 at 3712-3723 to
y ~6624 and 3688-3699 from 6648; L2 3755-3766 to ~6600, 3730 at 6672; L3 3798-3809 to 6654, 3776-3784 at 6708; thin
3971-3983 to 6630, 3959-3973 at 6654; reset 4080-4091 to 6576, 4091-4100 from 6624), the same at `c4l0`'s foot and
`sl4`'s top (`ur_runs.py 8440 8660 5 ...`) and through `sl0`; overlays `r3_o_top.png`, `r3_o_chan.png`,
`r3_o_sl21.png` (the foot of `sl2` and the top of `sl1`, where all five step), `r3_o_sl0.png`. After the redraw
`.venv/bin/python tools/bd1_audit.py 2900 6300 4260 11100 --only ur` has no stretch longer than 27 px on the five
lines except the thin line's 45-51 px at each row's foot (master y 10328-10364: two bars of 13-15 px with a bright
spot between, the same in all nine rows, `tools/ur_strap.py --min 8 --x0 12760 --x1 12792 --y0 9915 --y1 10403
--thr 170`; `mra`'s notes: the line over the vss box's east tongue), and no undrawn metal on the five tracks.
Contacts on the lines are the cell's only (L1's and L3's pad in each row, the reset line's in each row); the L2
position and the thin line have none in any row (the same bars in the sl rows as in the c4l rows).

### B. Top ends and the channel

- **Top.** L1 from its pad (3715,6497), `sl_l3` from its pad (3757,6410), `c4l_l3` (x 3794-3808, from `tl3`'s pad)
  and `rst_c` (x 4077-4091) each run straight down into `c4l3`'s piece at the line's east (the reset line's west)
  place: what `tl3` run 11 found as "steps" at y 6674-6698 and y ~6602 are the cell's own diagonal and dogleg.
  `rst_b`'s pad (3968,6520): ring x 3956-3990, y 6506-6540, bright centre x 3968-3976, y 6516-6526, the clean
  shot's hole x 3970-3982 (`textmap.py 3944 6496 3996 6584 2`); the line leaves it south at x 3968-3982, the thin
  line's east place (the ring's south side is 12 px of dark, as on L1's pad: `ur_runs.py` y 6510-6516).
- **Channel** (`r3_chan.png`, both metal shots at 3x; `ur_runs.py 8440 8660 5 ...`). L1 runs straight on at its
  east place. `sl_l3` comes out of `c4l0`'s foot at x 3755-3766 (the L2 position), runs to y ~8548, east along
  y 8530-8550 and south at x 3797-3810 (L3's east place) into `sl4`. `c4l_l3` ends rounded at y ~8504 (25 px of
  ground to `sl_l3`'s horizontal), `rst_c` at y ~8504. `rst_b` comes out of `c4l0`'s foot at x 3971-3984 (the thin
  line's east place), runs to y ~8548, east along y 8528-8550 and south at x 4078-4093 (the reset line's west
  place) into `sl4`.

### C. Two lines of the sl rows that were not drawn

- **`sl_l2`, the L2 position in `sl4`-`sl1`: touches nothing.** A rounded top end at y ~8577 (review round 2; first drawn at 8581), below `sl_l3`'s
  horizontal (`px.py col 3760 8540 8600 3 metal,metal1,acid1b`: the horizontal to y 8548, bare ground y 8555-8570,
  green in the clean shot, a dark end line y 8573-8579, bright metal from y 8585); the cell's shape through four
  rows; a plain end at y ~10500 at `sl0`'s top (`px.py col 3760 10480 10512 3`: metal to y ~10498, salmon poly
  under its margin to 10504, open field from 10507; no pad: `r3_sl0_l123.png`). No contact (the cell has none on
  L2). Like `mra`'s `cnt_l2_a`..`c`.
- **The thin line's position in `sl4`-`sl0`: a spur of `vss`.** A plain top end at y ~8578 (review round 2: the clean shot is
  protected from y 8574 at x 3976 and chip 1 yellowish at y 8580-8584; y 8585-8590 is a bar over an edge beneath; first
  drawn at 8590), below `sl4`'s top poly
  row (`px.py col 3977 8540 8610 3`: `rst_b`'s horizontal to y 8548, open poly y 8561-8570 (chip 2 147/111/44),
  dark y 8573-8588, bright metal from y ~8592); the cell's shape through all five rows; at `sl0`'s foot **it runs
  into the wide VSS band** (`eof`: `M 3895,10990 x4022 w=48`, y 10966-11014; `eof`'s port "`vss` M 3971,10960: an
  arm of the same metal north from the band; not followed" is this line). `px.py col 3970 10900 10990 4
  metal,metal1,acid1b`: chip 2 bright (R 185-226) from y 10932 to 10972 with no dark line (an edge line is under
  110); `px.py col 3979 10924 10980 4 metal,metal1`: both chips bright (R 196-237) from y 10948 to 10980, the line
  being at x 3976-3984 after the cell's step east at y 10946-10958 (chip 1 has a blot at x 3964-3972,
  y 10950-10956); the clean shot is protected pink from y 10932 to 10976 without a bar; `r3_thinfoot.png` (6x,
  three shots): the line's two edge lines (x 3958, x 3988) run into the band's north edge. No contact in the rows.
  In the mid-right array the same pieces end on a widened foot over field and float; here the foot lies in the
  band. Nothing changes in the logic: the line gates nothing.

### D. `sl0`: where L1 and `sl_l3` end

`r3_sl0_l123.png` (three shots, 2.5x), `ur_runs.py 10440 11030 6 ...`. L1 comes down at its east place, takes the
cell's diagonal (y 10518-10542) and **ends on the pad of the row's contact (3686,10607)** (no metal in its window
below y ~10622). `sl_l3` takes its diagonal (y 10580-10602) and **ends on the pad of the row's contact
(3785,10679)** (none below y ~10697). Both were drawn on to y 10915 over bare ground. The metal x 3812-3828,
y 10727-10830 east of L3 is the cell's own (`mra_col3`). The reset line (`rst_b`) has the cell's shape in `sl0`
and runs on from the row's foot at x 4079-4093 to its contact (4087,11005), as drawn before.

### E. Seen, not drawn: `rst_b` runs on from its foot contact

The pad's poly leaves east (three shots, `r3_gabfoot.png`). (2026-12-12, run 4: drawn, with what it reaches; the
45 px "not read" are one poly. "Run 4", D and E. The port `rst_b` P (4108, 10997-11015) is gone.)

### Ambiguities

- The join of the sl rows' thin line to the VSS band (C): read in both metal shots and the clean shot; the first
  thing for a reviewer. If it did not join, the line would float, as in the mid-right array: no connection of a
  transistor depends on it.
- The thin line's dark bars of 12-17 px in each row (over the row's `mgate` box and at the foot) are `mra`'s
  (re-read item R63): in the c4l rows the line is `rst_b`, so `rst_b`'s continuity from its pad (3968,6520) to
  the sl rows rests on the cell `mra_thin` there, as it did on the straight line before.

## Run 4 (2026-12-12): `rst_b`'s foot branch and the column it gates, five pull-downs on the slave nodes

2026-12-12 09:05 +0000. One gate group: five transistors and their wiring, east of the sl rows (x 4185-4500,
y 8656-10950) and south-east of `sl0` (x 4100-4652, y 10858-11040). It lies in `urch`'s and `larr`'s regions (the
claim was extended); it is drawn here because it is `ur`'s line's own end and takes each sl cell's diffusion on.
Views `cache/scratch/ur/r4_*.png`; survey with the commands, `cache/scratch/ur/survey.md` (not committed). New
tool: `tools/ur_colmap.py` (the chip-2 stripped shot along a cut as one character per step; open ground only).

Result (`tools/t.sh ur sameconn.py` against the commit before: 15 differences, all meant):

```
five transistors   gate rst_b : sl#_q <-> vss        (# = 4 .. 0; W 119, L 21)
sl#_d = NOT((lc_ck_s & rst_b) | sl#_m_n)             (was NOT sl#_m_n: the path to vss through the slave gate)
```

`sl_gab` (old name) is `rst_b`. While it is high the slave node of each bit of the scan line counter is held at vss, as its
master node `sl#_m` is by the cell's own pass-gate.

### D. The branch: from the foot contact (4087,11005) to the gate line's foot

- **Row y 10998-11018, east from the foot pad to a rounded corner at x ~4535.** Under the VCC rail x 4128-4172 and
  its lobe (`eof`: `M 4128,11040 x4217 w=36`): the clean shot is salmon from x 4121 to 4217 without a line across
  (`px.py row 11007 4100 4250 3 metal,metal1,acid,acid1b`). **The stretch x 4178-4222 that run 3 left unread is
  the same poly**: both metal shots are dark there because the lobe's north edge line lies lengthwise on the row's
  upper half. x 4222-4254 is open poly, plain in both chip-2 shots and chip 1's metal shot; the clean shot's dark
  ring at (4220-4245, 10995-11012) is the artefact of the 34 px gap between two metals (trap 2) and is in no other
  shot (`r4_gap4.png` 5x four shots, `r4_knot.png` 7x). Then under the metal x 4255-4305 and in the open just south
  of the band. `eof_tee.py h 10999 11017 4225 4535`: no branch on either flank. `eof_gb` (x 4338-4354) and `eof_ga`
  (x 4510-4527) begin with free north ends at y ~11046, 28 px south of the row.
- **Column x 4510-4531 north** under the band y 10945-10997 (salmon in the clean shot; field at x 4495:
  `px.py col 4495 10935 11000 4 acid1b`) to **a pad (4498-4540, 10858-10900) with a contact (4518,10879)** (ring
  in the metal, hole in both stripped shots: `r4_east3.png`). One hit of `eof_tee.py v 4509 4531 10900 11000` on
  the west flank (y 10951-10963) is a 6 px patch with field west of it: no branch.
- **Thin metal y 10877-10889 west** from the pad (`ur_runs.py --h 4424 4530 8 10860-10900`) to a corner at
  x 4432, where it turns north as the gate line. Nothing leaves the corner west or south (`r4_o_branch.png`).

### E. The column: gate line, five transistors, their way to VSS

- **Gate line**: thin metal x 4425-4440 from the corner (4432,10883) north to a free end at y ~8656, 35 px above
  `sl4`'s pad, with bare ground between it and `urch`'s pad (4420,8590). The clean shot is protected along it
  without a break from y 8657 to 10900 (`bl0_edges.py col 4430 8640 10900 acid1b --half 2`). South of each pad it
  lies on the source box (in `sl2`-`sl0` on the box's east edge, so both metal shots show only its west third
  bright: `px.py row 10700 4392 4452 3`). Its only contacts are the five pads'.
- **Each row** (given for `sl0`; `sl1` ... `sl4` are 476, 954, 1432 and 1908 px north, each measured in place):
  - a **neck of diffusion y 10568-10585** from the east end of the top arm of the cell's outer diffusion (`mra`'s
    cell: `D 12927,10004:12998,10107`, which the copy draws to x 4191; net `sl0_q`: `amr_at.py D 4185,10580`),
    east under `lc_ck_s`'s metal x 4205-4226 (and, in `sl1`-`sl4`, under the bit tracks of the rows below) to
    x 4265, where it widens into a strip along the north side of the gate row (`eof_edges.py v` at x 4192, 4241,
    4280 and `bl0_edges.py col 4216 / 4257 ... acid1b` in all five rows: two edge lines 17 px apart, tan between);
  - the **gate row y 10598-10619**, from a rounded west end at x ~4253 (it overhangs the diffusion's edge x 4265
    by 11 px) east to **a pad (4412-4452, 10594-10636) with a contact (4432,10614)** on the gate line;
  - the **source box** south of the row, x 4265-4435 (`sl2`-`sl0`) or 4265-4452 (`sl4`, `sl3`), down to
    y 10924; at its north-east corner it begins 26 px below the row east of x 4384, so the pad lies on field.
  No contact on the drain strip (text maps of `sl1` and `sl0` under the wide metal). The c4l rows have nothing of
  this: their top arm ends at the cell's edge and the ground east of it is `urch`'s channel (`r4_mos9a.png`).
- **`sl2`, `sl1`, `sl0`: the wide metal x 4344-4390** has seven contacts on each box (y 10660 ... 10924 in `sl0`;
  rings in both metal shots, pits in the clean shot: `px.py col 4366`, overlays `r4_o_box_sl0/1/2.png`), the last
  on a tab of the box below its bottom edge. Its north end is free at y ~9640, over `sl2`'s gate row (salmon
  without a hole). South it runs into **the band y 10945-10997**; on its centre line one thin dark line crosses
  at y ~10947, the edge of `sl0`'s tab beneath (`px.py col 4366 10822 10960 3 metal,metal1,acid1b`;
  `r4_wjoin.png`, 6x). The band runs east into the vertical x 4650-4700 with no edge line (`r4_band_e.png`), which
  `busl` has as `vss`; `ur` draws the band to x 4652 and names it.
- **`sl4`, `sl3` have no metal on their box**: each box runs on south as a tail under the gate line (to y ~9120,
  ~9597), turns east by a neck (x 4448-4460) into a side box under track A (`lc1_w7170`'s metal x 4466-4484; no
  contact: `textmap.py 4452 9076 4502 9256 3 --acid`, the metal keeps its width and the clean shot is plain tan),
  and the side box's foot joins the next row's box below that row's pad by a second neck (`r4_link3.png`,
  `r4_link2.png`, 7x four shots: in the 26 px gap between the two metals the ground is diffusion between the
  box's top edge line and the side box's bottom edge line, and field above). So `sl4`'s source reaches VSS
  through `sl3`'s box and `sl3`'s through `sl2`'s.
- **`sl4`'s box has a second way, north-east** (review round 3): from its top-east corner a neck (x 4448-4460,
  y 8744-8768: `px.py col 4455 8722 8800 4 metal,metal1,acid`, diffusion between two edge lines and field above;
  the box's east edge line is missing on rows 8746-8762) joins the foot of a strip of diffusion under track A
  (x 4459-4494, clean shot tan from y ~8340 to 8760: `px.py col 4476 8300 8800 12 metal,acid1b`; no contact;
  `r4_f1.png`, `r4_o_f1.png`). The strip runs on north of this block's rows to a wide diffusion with its top edge
  at y ~8343, which `lc2` has as `vss` east of x 4588 (`D 4588,8354:4756,8424`); drawn to y 8640, a port.

### Ambiguities

- **`vss` of the band is by name**, from the look of its east end; the vertical it runs into is undrawn for 245 px
  (Not done 1). If the band were not VSS the five sources would be on an unknown net. The strip from `sl4`'s box
  north to `lc2`'s `vss` diffusion (round 3) says the same from the other end, over a stretch that is also undrawn.
- **The necks in the gaps**: each tail-to-side-box neck (y 9085-9120, 9565-9597) and each side-box-to-box neck
  (y 9218-9248, 9696-9725) is read in a gap of 8-26 px between the gate line and track A. If a neck were field,
  `sl4`'s (or `sl3`'s) source would float and that transistor would do nothing.
- **The wide metal's join with the band** (the dark line at y ~10947) is read as the tab's edge under one metal.
- **The neck's join with the cell's arm** at x 4185-4200 lies under the gap between the VCC rail x 4150 and
  `lc_ck_s`'s metal; the arm's own east end is `mra`'s cell (R71 for that cell).

## Run 5 (2026-12-12): the supply paths that were by name, the rails' ends, three re-reads

2026-12-12 10:10 +0000. A batch of four wiring pieces and re-reads; no transistor and no new name. Result:
`tools/t.sh ur sameconn.py` and `.venv/bin/python tools/sameconn.py` against the commit before (7082e38) both end
`connections identical` (supplies are joined by name), and the full extraction's supplies have fewer separate
pieces: `vss` 160 -> 158, `vcc` 114 -> 113. The claim was extended for the three places outside the block's
region (`larr`'s and `urch`'s). Views `cache/scratch/ur/r5_*.png`.

### A. The VSS vertical x 4645-4695 (the pull-downs' band is on `vss` by geometry)

One metal from `busl`'s foot (its polygon ends at y 10700; `N M 4672,10630 vss`) south past the band
y 10945-10997, which runs into its west side. `tools/t.sh ur tl5_tracks.py v 4675 10600 11500`: metal in both chips
without a break from y 10600 to 11041. `px.py col 4652 10930 11040 6 metal,metal1,acid1b` (the junction's column):
bright in both chips across the band's rows, but for chip 2's blot at y 10942-10954 and chip 1's corner at
y 10996-11002. Three shots at 2.6x (`r5_a1.png`): no edge line between the band and the vertical in either chip;
the dots on the metal lie at different places on the two chips; the clean shot under all of it is pink and
grey-khaki field with no feature. Drawn to y 11030, a port: it runs on south into an undrawn unit of `larr`
(a contact at about (4665,11065), where the two-chip test loses the metal for 43 px).

The band's west end (x 4255-4305, run 4's port at y 11040) is `larr`'s **rail H** (x 4259-4301 in
`trace/larr.txt`'s header): `tl5_tracks.py v 4280 10990 13000` has metal to y 13000 at least. `larr` does not
draw it yet; the port stays.

### C. The diffusion under track A north of y 8640: a tongue of `lc2`'s `vss` box

The strip (x 4459-4494; run 4 drew it from `sl4`'s neck to y 8640) runs north into the foot of a **tongue
x 4440-4527, y 8430-8538**, the south part of a **wide diffusion x 4440-4598 and on east, y 8344-8430**, which is
one diffusion with `lc2`'s `vss` box (`D 4588,8354:4756,8424`). It lies under three vertical metals (track A
x 4466-4486, `lc1_w7170`; a second x 4510-4526; a third x 4554-4568) and in the gaps between them.

- Under the metals, clean shot (`px.py col 4476|4518|4562 8318 8560 6 metal,acid1b`): flat tan
  (196-203/171-182/132-139) from y ~8346 down to y ~8428 under the third, to y ~8536 under the second, and without
  an end under track A; pink (field) north of y 8343 under all three and south of those ends. Metal bright down
  each centre line; no hole, no pit: no contact.
- In the gaps (x 4448-4460, 4492-4504, 4536-4548) the clean shot has only the dark bar of a gap between two
  protected margins (trap 2), which says nothing. What says diffusion: both metal shots are plain there with no
  edge line but the metals' own (`px.py row 8390 4420 4620 4 metal,metal1,acid1b,acid`), red over green by 22-25
  where the field north and south of the diffusion in the same gaps has 11-14; and chip 2's stripped shot is red
  over green by 5 to 25 on the diffusion's rows and -1 to -17 on the field's (`px.py col 4456|4499|4543 8300 8600 8
  all`; the third gap is the weakest: +5 against -6). The field in the same gap, above and below, is the control.
- East: no edge line between the third metal's own (x 4572-4576) and the open bright green of `lc2`'s box
  (row 8390, x 4576-4620: plain 171-175/131-137/88-93 in chip 2). The clean shot's rounded dark outline at x ~4583
  is the edge of the metal's protected margin.
- Outline: west edge x ~4440 (dark x 4434-4446 with the edge of the thin metal x 4424-4432, which lies on field
  west of it: clean shot pink); top y ~8343, with a tab up to y ~8331 under track A (the edge line is 12 px higher
  there in chip 2's metal shot and in the clean shot); the tongue's east edge x ~4527, under the second metal's
  east margin (the metal looks 10 px narrow there in chip 2; field in the gap east of it: green in the clean shot,
  `px.py row 8480 4436 4540 3 all`); foot y ~8538, below it field in the gaps and under the second metal
  (`px.py row 8545 4436 4540 3 all`) and the strip alone under track A. No poly crosses it. `r5_c1c.png`,
  `r5_c1m.png` (2.1x, every package outlined), `r5_c2.png` (3.6x, two shots, with the drawing).

So `sl4`'s source box reaches `vss` two ways: south through `sl3`'s and `sl2`'s boxes (run 4) and north through
this tongue.

### D. The rails' south ends

- **The VSS band below `sl0`** is one metal y ~10930-10978 from `larr`'s rail D (x 3648-3697) to the rail x 3913.
  Its north 15 px lie on the poly row `sl0_nx` (y 10925-10945): the dark line along y ~10947 is the row's south
  edge under the metal, 6 px wide, with metal on both sides in both chips; the clean shot is protected right
  across (salmon on the row, grey-khaki under the band's middle, pink at its south margin:
  `px.py col 3740|3800 10908 10992 3 metal,metal1,acid1b`). `tl5_tracks.py h 10962 3600 4080`: metal in both chips
  from x 3653 to 3938; `h 10934 3560 3900`: from x 3689 to 3880 (the top edge east of x 3845 is a few px lower:
  `px.py row 10940 3830 3945 5`, metal to the rail at y 10940). No contact: the dots on it are chip 2's only.
  `r5_d2.png`, `r5_d4.png`.
- **The VCC rail x 3630 ends at y ~10897**, below its last contact (3620,10870), and its foot runs **west as an
  arm into the top of `larr`'s rail C** (x 3482-3528): y ~10853-10896 east of x 3524, y ~10870-10896 west of it.
  `tl5_tracks.py v 3630 10860 11010`: no metal from y 10892 on. `tl5_tracks.py h 10874|10884 3450 3615 --half 2`:
  metal in both chips from x 3507/3484 to 3597, the rest to the rail being its contact's dark box;
  `v 3485 10840 10930 --half 2` and `v 3503 10800 11010`: metal from y 10878 on south with one bar of 9 px at
  y 10896-10905, the south edge of the cell's diffusion beneath (the clean shot has that outline there; a break is
  25 px in both chips). The poly and diffusion under the arm are the cell's, with no contact under it.
  `r5_d5.png` (4x, three shots). **This arm is the rail's only supply** (E, below).
- The rails x 3021 (vss), x 3110 (vcc) and x 3283 (vss) run on south past y 10920
  (`tl5_tracks.py v X 10860 11010`: edge bars of 7-14 px only in both). Review round 4: x 3021 runs to y ~11036 and
  widens west from y ~11003 onto `larr`'s rail A (x 2958-3004), whose metal begins only there (`larr` draws it from
  y 10900); x 3110 runs to y ~11035 into `larr`'s VCC lobe; x 3283 runs on as `larr`'s trunk. Drawn so.
- Geometry corrected, connections the same: the rail drawn at x 3274 is x 3260-3308 (`px.py row` at y 7000 ...
  10890; `mra`'s master rail `M 12090 w=52` is x 3283 here): drawn at x 3283; the slave clock's poly column is
  x 2690-2710 (`px.py row 6490|6540|6570 2664 2724 4 metal,acid1b`), drawn 14 px west before (`tla` run 13).

### E. The top ends, and three re-read items for this block

- **The VCC rail x 3630 has no metal north of y ~6585** (`tl5_tracks.py v 3630|3612|3648 6320 6640`; R44): a plain
  squared top end with bare ground north of it in both metal shots and nothing joining from a side (`r5_e4.png`,
  4x three shots; `r5_e1.png`). Drawn from y 6588 (from y 6330 before). No contact lay under the removed stretch.
- **The dark spots on the VSS rail x 3913** at about (3912,6368), (3915,6405), (3905,6443), (3905,6508) and the ring
  at (3915,8506) are on chip 2 only; chip 1 has spots of its own at other places ((3922,6430), (3918,8522)), and
  the clean shot under the rail is pink field and the two poly rows, plain (`r5_e2.png`, 4x four shots;
  `r5_e3.png`). Not contacts.
- **R44, the rows drawn between pads from a survey view**: each is poly without a break in the clean shot
  (`tools/ur_rowgaps.py X0 X1 Y ...`, which lists what `tools/tl5_tracks.py rows` does not class as poly: only
  stretches of 6-10 px where a metal's edge crosses): the slave clock's row on y 6453-6455 from x 2700 to the pad
  (4212,6455); `rst_b`'s row on y 6518-6520 from the pad (3968,6520) to x 4262; `lc_step`'s two rows (y 6278-6280,
  x 2434-3326; y 6366-6368, x 3366-5004); the master clock's row (y 6498-6500, x 2736-3566).
- **R50, poly or diffusion**: `tools/ur_rowlayer.py Y X0 X1` reads each row's open stretches in both metal shots
  and the clean shot. All five rows read poly on every open stretch (chip 2 blue 45-64, chip 1 green 50-99, clean
  shot red-brown; 144 to 1,048 px of open row each; one stretch of 12 px at `lc_step`'s corner, x 4986-4994, is
  not classed: it lies under the edge of a horizontal metal and is salmon in the clean shot), like the control row (`tla`'s y 6411, firm poly), and unlike
  the control diffusion (`lc2`'s box on y 8390: chip 2 blue 86, chip 1 green 116, clean shot green).
- **R34, the copies' contacts**: `tools/dbus_localmatch.py` with a 64 px square round four contacts of the master
  cell ((11765,10137), (12240,10254), (12629,10271), (12896,10035)) at each of the nine placements, in both metal
  shots: the best offset is within 2 px of the placement in x and in y at all 72 (scores 0.78-0.97). The
  copies are rigid and not mirrored; what differs per row (the through-lines, line A, the necks) was read in place
  in runs 2-4.

### Ambiguities

- The tongue's gaps are read from the metal shots and chip 2's stripped shot, not from the clean shot (C). If a
  gap were field, the diffusion would be cut into strips under the metals; the strip under track A would still
  reach the wide part, which is cut from `lc2`'s box only if the third gap or the open stretch east of it were
  field.
- That the vertical and `larr`'s rail H are `vss` further south is `busl`'s and `larr`'s reading.

## Run 6 (2026-12-12): the thin lines over the cell's boxes in the nine rows (R63), the c4l rows' arm ends (R71)

2026-12-12 10:43 +0000. A batch of five re-reads, each at its own places in the nine copies; **no geometry changed**
(the stretches are `mra`'s cells `mra_thin` and `mra_l123`, plain `M` since `mra` run 10's re-read of its nineteen
rows; this run reads `ur`'s copies the same way, with their own controls). Coordinates below are the master's
(row r5 of `trace/mra.txt`) where it says "master": a copy's are x - 8807 and y + dy (`c4l3` -3339, `c4l2` -2862,
`c4l1` -2384, `c4l0` -1907, `sl4` -1343, `sl3` -866, `sl2` -389, `sl1` 88, `sl0` 566). Tools: `mra`'s
(`tools/mra_rows_edgepair.py --ur`, `tools/mra_rows_px.py`), `tools/eof_greenw.py`, and `tools/ur_rows_grid.py`
(new: one place of the cell in the nine copies, one line of panels per shot, a control beside them). Views
`cache/scratch/ur/r6_*.png`; the long outputs `r6_thin_ep.txt`, `r6_foot_ep.txt`, `r6_l3_ep.txt` there.

What a contact at each place would do: A and B, in the c4l rows join `sl_gab` (old name) (= `rst_b`) to the bit's `mgate`
node or to `vss`, in the sl rows join `mgate` to `vss`; C, join `c4l_l3` or `sl_l3` to the bit's `_nx_n`; D, join
line A to `_q_buf`. A break would cut `rst_b`, `c4l_l3`, `sl_l3` or `lc_ck_m` between two rows.

### A. The thin line over `mgate`'s box (master `B 12755,10047:12782,10068`, y 10036-10082): a pass-over, nine rows

- The line's edge lines here: x 3954-3956 and 3976-3977 in every row (`tools/t.sh ur mra_rows_edgepair.py 12760
  12782 10082 10112 --ur`: both lines on 24-31 of 31 rows in both chips, spacing 20-22). Run 5's first look at
  `sl3` had the east line 3 px west of this and so lost it.
- `tools/t.sh ur mra_rows_edgepair.py 12762 12783 10036 10082 --ur --full --shifts="-6,-4,4,6"`: **chip 2 has both
  lines on 45-47 of the 47 rows in all nine rows**, chip 1 on 33-46, "neither" on no row of any; the pair moved by
  -6: 0 rows, by -4: 0-8, by +4: 0-21 (chip 1, `sl1`), by +6: 0-5.
- Whose lines: `... --ur --full --layers acid1b`: the clean shot has the west line on 5-11 of the first rows, both
  on the box's 16-19 rows, neither on the last 12-15. So south of the box both lines are the metal's own, north of
  it the east one, and on the box's rows they coincide with the box's own (the box is as wide as the metal: trap
  27 (b)). No copy of this box on the die is without the line (`mra`, O).
- On the box's rows (`r6_thin_grid.png`: nine rows by four shots at 2.8x, the line's own pad (3968,6520) beside
  them): the same picture in every row, a bright centre the width of the line between two dark bars (the box's
  north and south outline), no widening, no ring. The pad is a square about 40 px across with a dark ring and a
  round centre. `tools/t.sh ur mra_rows_px.py 12771,10046,3,2 12771,10058,3,3 12771,10070,3,2 metal,metal1,acid1b`:
  the centre is 140-222 red in chip 2 and 162-194 in chip 1 in the nine rows, the clean shot there cream
  (167-192 / 141-169 / 101-117: protected), the two bars 43-122 red.
- **No hole**: `tools/t.sh ur eof_greenw.py 3955 3976 Y0 Y1` on each row's stretch: none in `c4l0`, `sl4`, `sl0`;
  in the other six a strip in the box's lower half (master y 10059-10068), 3-10 rows tall and 6-23 px wide (19-104
  px; `c4l3`'s runs 11 px beyond the east line), green over red by 9-38, against the pad's hole of 13 x 13 px
  (`eof_greenw.py 3955 3980 6500 6540`: 141 px, 147/177/93). (Also listed, not in the box: the open field west of
  the line at the stretch's north end in `c4l2` and `sl1`, and a grey patch on `c4l3`'s north bar, 103/117/104.) The
  strip is the box's floor at its south edge (trap 26): the other two stripped shots are solid there
  (`mra_rows_px.py 12771,10055,3,2 12771,10062,3,2 acid1b,acid1,acid`: chip 1's fringed shot 99-162 / 82-131 /
  39-75 and chip 2's 147-190 / 90-146 / 42-102 on the lower patch, red over green in every row), and it varies
  from row to row where a contact's hole would not. Chip 2's stripped shot has a diagonal mark in `sl0`'s box
  (147/90/42): a blemish, absent in the other three shots.

### B. The same line at each row's foot (master y 10318-10372): over the `vss` tongue and node b's tie box, no contact

The bright spot between two bars at master (12777,10346), which `mra` reads as the line over the east tongue of the
row's `vss` box (`D 12750,10320:12776,10353`, `B 12775,10335:12803,10356`). In the c4l rows the line is `rst_b`,
so a contact here would ground it.

- Edge lines x 3957-3959 and 3980-3981 (`mra_rows_edgepair.py 12765 12787 10270 10320 --ur`). On the stretch
  (`... 12766 12788 10318 10372 --ur --full --shifts="-6,-4,4,6"`): chip 2 both on 40-53 of 55 rows, "neither" 0
  (`c4l2`: 3); the rows with the west line only are the tie box's (master y 10343-10355), where the box lies
  against the line's east edge. Spacing: median 20-23, 25 or more on 0-3 rows.
- `r6_foot_grid.png` (nine rows by four shots at 2.3x, the pad beside them): the same picture in all nine; the
  line keeps its width, no ring.
- **No hole, in chip 1's two stripped shots** (trap 26's test): `tools/t.sh ur mra_rows_px.py 12777,10346,3,3
  acid1b,acid1,acid` at the bright spot: the clean shot 131-147 / 118-133 / 78-90 and chip 1's fringed shot
  110-124 / 96-114 / 67-82 in the nine rows (red over green in every one), the same as the master's rows r5 and
  r12 (139/132/87, 153/133/88), where the line is `ck_a`'s feed-through and a floating piece; the pad's hole is
  green over red in both (`px.py pt 3975,6523 3976,6521`: 153-169 / 175-179 / 100-109 and 141-146 / 162-173 /
  80-93). Chip 2's stripped shot is dark at the spot (72-127 red) and reads either way from row to row, and its
  pad's hole is not green either (99/93/67): not used.
- **The green under the line's east side is the tie box's floor** (traps 26 and 27 (d)): `eof_greenw.py 3958 3980`
  on each stretch lists inside the lines only two slivers 5-6 px wide (`sl4`, `sl1`) and, in `c4l3`, `c4l2`,
  `sl3`, `sl2`, patches of 163-300 px that run 4-24 px beyond the edge lines, greenest at the box's south-west
  part (master (12783,10351): 104/147/103 in `sl2`). `mra_rows_px.py 12783,10351,2,2 12770,10351,2,2
  acid1b,acid1,acid` over all 28 copies: the clean shot there runs from red over green by 25 (`c4l1`) to green over
  red by 34 (`sl2`; `mra`'s r4 33, r10 28), row by row, while chip 1's fringed shot is solid in every copy but
  r18 (103-184 / 89-138, red over green by 10-62): a floor's colour that varies, not a hole of a contact's size.

### C. L3 over `_nx_n`'s box (master `B 12577,10267:12599,10299`, y 10250-10312): a pass-over, eight rows

`c4l_l3` in the c4l rows, `sl_l3` in `sl4`-`sl1`; `sl0` has no metal here (L3 ends on its pad north of the box)
and is the uncovered control.

- Edge lines x 3768-3769 and 3790-3792 on a plain stretch (`mra_rows_edgepair.py 12575 12597 10146 10186 --ur`:
  both on 41 of 41 rows in both chips in every covered row).
- `mra_rows_edgepair.py 12576 12598 10250 10312 --ur --full --shifts="-8,-5,-3,-2,2,3,5,8"`: chip 2 both on 56-62
  of 63 rows in the eight rows, chip 1 on 43-62, "neither" 0 (chip 1, `sl4`: 1); `sl0`: both on 31 and 21 (the
  box's rows), "neither" on 23 (the 10 rows north and 13 south of the box). The clean shot (`--layers acid1b`) has
  both on the box's 25-33 rows and neither north and south of it, in all nine. So the metal's own lines are shown
  north and south of the box in the eight rows; on the box's rows the test does not tell (a pair moved by -2 fits
  as well), as in the master.
- **The box's centre** (`tools/t.sh ur mra_rows_px.py 12587,10280,3,4 metal,metal1,acid1b,acid,acid1` and
  `... 12587,10280,6,6 metal,metal1 --max`): the clean shot is protected in the eight rows (171-186 / 155-159 /
  123-128) and etched dark in `sl0` (77/67/56); the brightest spot over the centre is 221-243 red in chip 1 against
  156 in `sl0`, and 193-248 in chip 2 against 170, **except `c4l2`: 122**. There chip 2 has no bright metal from
  y 7401 to 7437 (`px.py col 3780 7392 7446 3 metal,metal1,acid1b`: 79-122 on the centre rows y 7413-7422, where
  `c4l1` has 157-192 on its own, `px.py col 3780 7870 7924 3`), chip 1 is bright on the centre rows (169-214,
  y 7413-7419) and the clean shot protected (178-195 / 136-166): a blemish of chip 2 (trap 27 (e)); chip 2's edge
  lines are found on 58 of that row's 63 rows.
  `r6_l3_grid.png` (nine rows by three shots at 2.5x, L3's own contact pad beside them): a bright blob between the
  two bars in the eight rows (dim in chip 2's `c4l2`), `sl0` dull with none.
- **No contact**: `eof_greenw.py 3769 3791` on each stretch: slivers of 6-17 px on an edge line, nothing in the
  box's middle (the wide patches of `sl2` and `sl0` lie outside the lines, at the stretch's ends); L3's own contact
  170 px north in the same test: 143 px, 14 wide, 141/177/102 (`eof_greenw.py 3769 3795 6754 6794`). No pad, no
  ring, no widening in any row (the grid).

### D. Line A, the L2 position and L1 in the rows

- **Line A over the tongue and neck of `_q_buf`** (master y 10096-10148; `c4l_la`, `sl_la`):
  `mra_rows_edgepair.py 12274 12297 10096 10148 --ur --shifts="-6,-4,4,6"`: chip 2 both lines on 31-53 of 53 rows
  and the west line on every row, chip 1 both on 34-53, "neither" 0 (chip 1, `c4l3`: 5); the clean shot has both on
  0 rows in all nine; `sl0`, with no line A: both on 0 rows in the metal shots. `eof_greenw.py 3467 3490`: slivers
  of 7-22 px, 1-6 px wide, at the east edge line. One metal, no contact, eight rows.
- **The L2 position** (master y 10000-10078, along the west edge of the diffusion `D 12547,10012:12610,10088`;
  `sl_l3` through the c4l rows, `sl_l2` in `sl4`-`sl1`): `mra_rows_edgepair.py 12533 12553 10000 10078 --ur --win
  4`: both on 61-68 of 79 rows in chip 2 and 61-73 in chip 1, "neither" 0-2; `sl0`: both on 0. `eof_greenw.py 3726
  3746`: slivers of 2-3 px. One metal, no contact.
- **L1** (`lc_ck_m`): `tools/t.sh ur tl3_thin.py 3686 3722 6600 10640 --thr 176 --min 14` lists 21 stretches of
  14-27 px without bright metal in both chips. They are three places of the cell: the ring of L1's own contact
  (master y 10021-10040 and 10047-10066; `sl0`'s is the line's end pad, 27 px); the top of the row, where the line
  crosses two poly edges about 10 px apart with a strip of field between (master y 9942-9959: two bars with a dim
  sliver between, then the bright diagonal; and the next poly edge at y 9968-9982 in `c4l2` and `sl2`;
  `r6_l1_top.png`, 4x, `c4l3`, `c4l2`, `sl2`: the same picture in the three, the clean shot poly, field, poly); and,
  in `c4l1` and `sl3` only, master y 10324-10347, where two bars of about 10 px (a poly band's south edge and an
  edge line) have a sliver of metal between that is dim in chip 2 and bright in chip 1 in those two rows and
  bright in both in the others (`r6_l1_foot.png`, 4x, `c4l1`, `c4l0`, `sl3`, `sl2`). No box under L1 at any of
  them but its own contact. The clean shot is the same from row to row **except at `c4l0`'s top** (corrected
  2026-12-12, review round 5): chip 1 is disturbed at about x 3660-3800, y 8000-8095, so on the field strip under
  L1 (master (12523,9950), here (3716,8043)) the clean shot is green (85/131/87 against 123-141 / 91-102 / 80-92
  in the other eight rows) and chip 1's fringed shot magenta (127/69/79 against 55-76 / 73-100 / 29-53)
  (`tools/t.sh ur mra_rows_px.py 12523,9950,2,2 acid1b,acid1,acid,metal,metal1`). Not a contact: both metal shots
  have the same two bars and sliver there as in the other rows, with no pad or ring, and chip 2's stripped shot is
  as in the other rows (95/82/54 against 73-108 / 64-86 / 35-49). `c4l0`'s reading at the top rests on chip 2's two
  shots and chip 1's metal shot.

### E. The top arm's east end in the four c4l rows (R71): it ends on field

The east end of the top arm of the cell's outer diffusion (`mra`'s `D 12927,10004:12998,10107`), from which the
sl rows' necks leave east (run 4). In the c4l rows: `px.py row Y 4172 4244 3 acid1b,metal,acid` at master y 10019
(y 6680, 7157, 7635, 8112): the arm's tan (188-197 / 177-190 / 133-143) to x ~4181, its end outline x 4187-4196
(47-98, one band), **open field x 4196-4202** (green over red in the clean shot, 84-101 / 112-135 / 56-61; chip 2
plain, 142-163 / 127-138 / 71-79, not orange: no poly in the gap), then **pink field under `lc_ck_s`'s metal
x 4205-4229** (183-202 / 115-127 / 124-133) and open ground beyond. In `sl4` the same columns under the same
metal are tan (201-205 / 174-178 / 126-133 on y 8668): the neck. `r6_arm_grid.png` (2.5x, three shots, the four
rows and `sl4`): a closed end with a dark outline in each c4l row, nothing leaving it, no box and no poly beside
it. So nothing is tied or joined at the arm's end in the c4l rows; R71's case (a poly end beside a diffusion's
end) does not occur here. Seen: the arm's north edge is at master y ~10004 in the c4l rows, as in `mra`'s rows,
and about 5 px further north (y ~9999) in the sl rows (`mra_rows_px.py 12985,9994,2,1 ... 12985,10029,2,1
acid1b`): geometry, not redrawn.

### Ambiguities

- A and C: on the rows of a box as wide as the metal no line is certainly the metal's own, and a break inside one
  of the box's two outline bars (12-16 px) is seen in no shot. The reading rests on the metal's lines north and
  south of the box, the bright centre of the line's width between the bars, the clean shot's protected centre
  (against `sl0`'s etched one for C; no uncovered copy exists for A) and the absence of a pad, a ring and a hole
  against the line's own pad. The same limit as `mra`'s O and P.
- B: the clean shot at the foot's spot is dull (131-147 / 118-133 / 78-90), neither the cream of a protected box
  centre nor the green of a hole; it is the same in all 9 + 19 copies, among them the rows where the line is a
  clock phase's feed-through.

## Run 7 (2026-12-24): re-read item R11, the contacts that two metal items touch

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad) for this file.
`.venv/bin/python tools/padjoin.py --file ur` lists 68 contacts that one metal item covers and another only grazes.
Most are contacts inside `mra`'s cells and `wl`'s cell with two items of the same cell, read in the masters by `mra`
run 15 and `wl` run 3 (2026-12-24). What is this file's own are the contacts that one of **this file's or `larr`'s**
metal items touches: five pieces, one batch. Each was read in both metal shots and the clean shot (text maps and
profiles; nine views at 2.5-5x: `r11_A.png`, `r11_B_u0.png`, `r11_B_foot.png`, `r11_C.png`, `r11_C_tr.png`,
`r11_D_sl4.png`, `r11_D_sl0.png`, `r11_E.png`, `r11_E2.png` and the master's `r11_E2_master.png` in
`cache/scratch/ur/`). **All are as drawn: no connection changes, and no geometry was changed.**

Commands, all run in the working tree: `tools/t.sh ur textmap.py X0 Y0 X1 Y1 2|3` (map 1 chip 2's metal shot, map 2
chip 1's, red / 16 as a hex digit; map 3 the clean shot) and `tools/t.sh ur px.py row|col ...`. Numbers are
red/green/blue, chip 2's metal shot first, then chip 1's. Here bare ground reads `9`-`A` in map 1 and 7-9 in map 2,
metal `B`-`F` in both.

**Piece A: `rst_b`'s top pad (`M 3954,6506:3990,6536`) and its line south (`M 3975,6520 y6578 w=16`); contact
(3968,6520). One metal; as drawn.** `textmap.py 3940 6490 4000 6600 2`: bright centre x 3968-3976, y 6516-6526 in both
chips (`B`-`E`), the clean shot's green hole x 3970-3982, y 6516-6528; ring y 6506-6514 on the free north side and
y 6528-6540 on the south, and directly south of that ring the line's body, x 3968-3982, bright from y 6542 (`B`-`E` on
y 6544-6552 in both chips). The ring where the line arrives (12 px) is as long as the ring on the free side (8-10 px
with the poly pad's edge), so the line is the pad's own (trap 16, test (b)). Further south two bars across the line,
y 6556-6564 and y 6580-6594, each also across the bare ground west of it (x 3940-3964): the two edges of the cell's
top poly row beneath; the line is bright between them (y 6566-6578) and chip 1 has it bright at y 6586 inside the
second. Nothing bright leaves the pad north or west; east is the feeding poly (`P 3980,6510:4260,6530`).

**Piece B: the VSS rail x 3258-3308 (`M 3283,6560 y10920 w=50`) and the cell's VSS land (`mra_chain`) in the nine rows;
contacts (3311, 6724 / 7201 / 7679 / 8156 / 8720 / 9197 / 9674 / 10151 / 10629), and the rail's foot contact
(3261,10901) with `larr`'s trunk (`M 3259,10900:3310,11000`). One sheet in every row, and one metal into `larr`'s
trunk; as drawn.**
- Row u0 (`textmap.py 3236 6650 3400 6760 3`, view `r11_B_u0.png`): the hole's centre x 3305-3320, y 6719-6731, its ring
  x 3296-3302 on the west and x 3323-3326 on the east; the rail's body bright west of the ring (`D`-`E`, x 3269-3293)
  and the land's east of it. On the rows north of the ring, y 6704-6707, the metal is bright without a line from
  x 3257 to x 3326, across the rail's east edge (x 3308): `px.py row 6707 3284 3334 3 metal,metal1`: 189-232 /
  184-244 on every sample.
- The other eight rows (`textmap.py 3278 Y-26 3340 Y+24 3` for each contact's Y): the same picture in each: the
  ring with its centre at x 3305-3317, the rail bright west of it, the land east, and bright metal right across on
  the rows 20-26 px north of the centre. Blots on one chip only (chip 1 at x 3278-3293, y 9171-9180; chip 2 at
  x 3296-3302, y 8139; chip 1 at x 3314-3317, y 8139): the other chip is bright at each.
- The foot (`textmap.py 3230 10850 3336 11012 3`, view `r11_B_foot.png`): the contact's bright centre x 3254-3266,
  y 10889-10901, ring x 3269-3275 on the east with the rail's body bright east of it (x 3278-3302), bright metal across
  the rail on y 10910-10913 south of the ring. The rail bulges about 15 px west round this hole (its west edge at
  x ~3242 on y 10877-10915). Then one dark band across the whole rail, y 10918-10928 (`px.py col 3290 10906 10940 2
  metal,metal1,acid1b,acid`: under 100 in red on y 10918-10926 in both chips), and bright metal again from y 10930
  (x 3260-3296), into `larr`'s trunk. **The band is an edge beneath, not the rail's end**: the same band lies under
  the rail one row up, where the rail runs on for certain (`px.py col 3290 10429 10463 2 ...`: under 100 on
  y 10441-10451, the same 10 px), and the clean shot has a poly row's edge there (salmon from y 10930). A real end
  would leave two edge lines with ground between (14 px or more).
- Seen and left (the cell's, `mra`'s `C 12068,10335`; geometry only): at sl0 the hole's centre is about (3260,10895),
  6 px north of the drawn contact, and the rail's bulge west of it (to x ~3242) is not drawn; the contact lies 60 %
  under the drawn rail.

**Piece C: the VCC rail's foot (`M 3630,6588 y10897 w=50`) and its arm west (`M 3524,10853:3612,10876`,
`M 3482,10872:3612,10896`); contact (3626,10871). One sheet; as drawn.** `textmap.py 3466 10826 3672 10926 3`, views
`r11_C.png` (4.3x, three shots) and `r11_C_tr.png`. The hole: centre x 3619-3634, y 10862-10877, a wide ring
(x 3613-3640, y 10856-10886; a pit in the clean shot at (3630,10872)). West of the ring the arm's metal reaches it on
y 10871-10892 (x 3601-3610: `9`-`C`), and south of the ring (y 10889-10892) the metal is bright from the arm into the
rail's foot (x 3580-3650). The arm is one sheet from y ~10855 to y ~10894 with two bars across it, each on an edge the
clean shot shows beneath (`px.py col 3545|3592 10842 10900 2 metal,metal1,acid1b,acid`): y 10864-10869 (6 px; the
clean shot has one dark line there between two salmon poly bands) and its north and south edges. The strip north of
that bar (y 10855-10863) is metal: yellow at x 3592 (214/190/111, 196/171/66), dimmer at x 3545 (168/120/64,
195/149/61), and the clean shot is protected (salmon, 220/155/108) from y 10852 at x 3545, 19 px north of the lower
part's edge, which a margin of 10 px does not reach. A strip of 8 px with a 6 px bar is no second wire (signal metal
here is 14 px or more with 20 px between). Two lines of 6 px across the arm at x 3517-3520 and x 3574-3577, each on
all its rows: edges beneath. The rail ends at y ~10896 (bare ground from y 10910 at x 3585-3670), as run 5 read it.

**Piece D: L1's and L3's pads in rows sl4 and sl0, with this file's own lines (`M 3715,8572 ... w=14`, `M 3803,8572
... w=14`, `M 3715,10481 ... y10620 w=14`, `M 3803,10481 ... y10692 w=14`); contacts (3686,8698), (3785,8770),
(3686,10607), (3785,10679). Each line is its pad's own: through the pad in sl4, ending on it in sl0; as drawn.**
- sl4, L1 (`textmap.py 3660 8664 3726 8736 2`): body x 3684-3698 bright to y 8676, ring y 8678-8690, centre x 3682-3692,
  y 8692-8698 (chip 1: y 8696-8704), ring to y 8718, body again from y 8720 (`B`-`E`). Beside the ring on the pad's
  rows only ring and, from x 3708, bare ground.
- sl4, L3 (`textmap.py 3752 8736 3826 8806 2`): body x 3772-3786 bright to y 8738, ring y 8740-8760 (it takes in the
  poly pad's north edge, as in the master), centre x 3776-3790, y 8762-8776, the pad's own flank x 3796-3800 on
  y 8758-8784 behind a 4 px wall, ring y 8778-8784, body again y 8786-8790, a bar y 8792-8798 and the body dim over a
  poly row from y 8800 (`A`-`B` between its two edge lines at x 3768 and x 3790).
- sl0, L1 (`textmap.py 3660 10572 3726 10660 2`): body bright to y 10586, ring y 10588-10600, centre x 3680-3694,
  y 10602-10614, ring y 10616-10628, and from y 10636 bare ground on every column (`A`, no edge line): the line ends
  on the pad.
- sl0, L3 (`textmap.py 3752 10644 3826 10730 2`): body bright to y 10648, ring y 10650-10668, centre x 3776-3792,
  y 10670-10686, ring y 10688-10706. South of it a strip between two edge lines at x ~3768 and x ~3798 is **open poly,
  not metal** (`px.py row 10720 3758 3812 3 metal,metal1,acid1b,acid`: 176/125/64 and 160/80/45 at its centre, orange;
  red-brown in the clean shot, 186/92/61): the pad's poly going south, which the trace draws. No metal below y ~10697.
- Views `r11_D_sl4.png`, `r11_D_sl0.png` (2.5x, three shots).

**Piece E: the VSS rail x 2609-2659 (`M 2634,6560 y7790 w=50`) and the tab of `wl_ckgen` over the contact (2604,7284).
One sheet; as drawn.** `wl` run 3 read this copy on views only (its piece E). `textmap.py 2576 7236 2672 7330 2`: the
contact's bright centre x 2592-2608, y 7276-7290, its east wall x 2610-2614, then bright metal x 2616-2626 on every row
of the tab (y 7262-7300), joined to it north and south of the ring. East of that, two dark lines 10 px apart, x ~2631
and x ~2641 (`px.py row 7262 2622 2646 1 metal,metal1,acid1b,acid --r 0`: minima 75/65 and 89/78, 144/122 between),
and the rail's east part x 2642-2654 bright (`C`). **The two lines are edges beneath, not a gap between two metals**:
the rail is one metal 46-50 px wide where nothing lies under it (`textmap.py 2590 Y 2680 Y+5 2` at Y 6600, 6700, 7500
and 7760: `B`-`E` without a line from x 2608 to x 2650 in both chips); at the tab the clean shot has the east
outline of the contact's diffusion box at x ~2632 and the west edge of the poly column `lc_step_n` at x ~2640 (views
`r11_E.png`, `r11_E2.png`); and 10 px is no spacing between two metals. The master is the same picture
(`r11_E2_master.png`).

Not read in this run: `tools/rdp3_r11.py --file ur --on` (a different list: every drawn metal on a pad, read from the
pad's centre along the arm) prints `LOOK` for four places of this file's own metals that `padjoin.py` does not list:
(3968,6410) with line 195, (4432,10138) with line 434, the slave clock rail on the cell's contact (4210, ...) in the
nine rows (line 145) and (2739,7451) with line 268. The tool flags most pads of this dense cell (81 of 257 pairs), so
these are places to look at, not findings.

## Run 8 (2026-12-24): re-read item R16, the gates and diffusions in the open read in the chip-2 shots

Re-read item R16 (trap 18: `tools/classmap.py` and `tools/railprof.py` are wrong in the open; decide there in the two
chip-2 shots, where open poly is orange) for this file, and the four places run 7 left unread (its Not done 5). Five
pieces, one batch. **Every connection is as drawn. Three shapes moved (geometry only: the pad (3968,6410), its metal
and its contact 8 px east; the contact (3968,6520) onto its hole)**; `tools/t.sh ur sameconn.py 451590ee` and
`.venv/bin/python tools/sameconn.py 451590ee`: both `connections identical`. These notes cite neither tool for any
gate (runs 2 and 4 read this file's own gates from edge lines); what the item names is the cell copies and, from
`lc3` run 4, the source boxes of piece A. Text tools throughout (`tools/wl_open.py`, `tools/wl_edges.py`,
`tools/px.py`, `tools/textmap.py`, `tools/ur_r16.py`); six views in `cache/scratch/ur/` (`r8_sl0.png`,
`r8_ciload.png`, `r8_gates_m.png`, `r8_gates_a.png`, `r8_chan.png`, `r8_pad6410.png`). Numbers are red/green/blue;
"s" is `wl_open.py`'s measure, red minus green of chip 2's metal shot plus that of its stripped shot (diffusion 42
or more, field 34 or less).

### A. The five reset pull-downs and their source boxes (x 4185-4500, y 8656-10950): as drawn

- **Calibration** (`.venv/bin/python tools/wl_open.py 4180 8640 4500 11030 --cal`): drawn diffusion 166/132/83 in
  chip 2's metal shot and 155/135/85 in its stripped shot (s 47), drawn poly 165/120/57, nothing drawn 163/137/84 and
  148/147/88 (s 28). The tool's groups there are strips 3-9 px wide along the margins of the gate line, the wide
  metal and track A (its shoulder limit, and the ghost beside a thin metal, trap 40): none is a feature (`--map 4`
  over sl0's unit; `px.py row 10300` and `10780` east of the gate line: plain 158/132/82 and 145/145/87, khaki
  155/142/99 in the clean shot, so no diffusion east of the boxes of sl2-sl0).
- **The gates** (`tools/t.sh ur wl_edges.py row 10608+dy 4236 4460 --layers metal,metal1,acid,acid1b`, dy 0, -476,
  -954, -1432, -1908): in every row the poly's west end line x 4249-4252, 4-8 px of poly over field, the diffusion's
  west edge line across the poly at x 4265-4267, the channel orange (sl0: 171/122/59 for x 4269-4335), the
  diffusion's east edge line under the metal at x 4381-4383, and poly over field on to the pad (sl0: x 4398-4414,
  148/112/52). W 118, as drawn. Across each gate (`wl_edges.py col 4280` and `col 4320`, y 10540+dy to 10700+dy):
  field (161-170/133-138/80-85, stripped red equal to green), the strip's north edge line (y 10567 at x 4280, y 10578
  at x 4320: the notch), the strip, the gate's two edge lines (y 10594 and 10622), and south of the gate the box with
  no line for 80 px (166-171/132-140/85-87; stripped red over green by 15-37): the gate lies between the strip and
  the box in all five rows. Views `r8_sl0.png` (2.6x, both chip-2 shots), `r8_gates_m.png`, `r8_gates_a.png` (the
  five side by side).
- **sl3's source box (`D 4265,9216:4452,9493`) is diffusion** (the item's lead from `lc3` run 4, whose
  `wl_open.py` listed its strip x 4405-4414 as "D-on-field"). Its open part (x 4361-4416; three bit tracks lie over
  the rest) is paler in chip 2 than the other boxes: `wl_edges.py col 4405 9100 9720 --layers metal,acid,acid1b`
  gives 162/130/82 and 156/144/84 inside it (s 44), against 158/133/78 and 146/149/87 on the field north of it
  (y 9100-9158, s 22) and 159/136/80 and 145/151/89 south of it (y 9498-9637, s 17); sl2's box on the same column
  173/136/88 and 160/133/87 (s 64), sl0's 166/130/83 and 153/132/79 (s 57). The box's edge lines are at y 9218 and
  y 9494 in all three shots, and the clean shot is bright green inside (124/149/96; 117/158/87 on `px.py row 9350`)
  against khaki outside (151/146/96): an open diffusion (trap 21). The strip x 4407-4414 that the tool calls field
  is the 8 px beside the gate line's margin, where the stripped shot's red falls to green's (`px.py row 9350 4356
  4466 3`); "the edge line x 4421" is the gate line's own west edge, present in every row. Under the gate line the
  clean shot is tan (197/179/130) to x ~4447 at y 9350 and at y 9560 (the tail), as drawn.
- Not re-read here (under metal, not R16's): the necks, tails and side boxes under the gate line and track A
  (run 4, review round 3).

### B. The two carry-in loads (`ur_ciload`, x 2806-2905, y 8026-8546, and its copy 1,2472): as drawn

Run 2 read them in both metal shots and chip 2's stripped shot. `wl_open.py 2800 8000 2930 8560` and `2800 10470
2930 11030`: only shoulder strips. `wl_edges.py col 2851` (down the strip), `col 2877` (down the plate's leg into the
tie box), `row 8140` (across the plate) and `row 8198` (across the tie box), and the same four moved by 1,2472, agree
line for line: the strip between lines y 8053 and 8108, the plate orange (172/134/64) between lines y 8108 and 8168
with the strip's edge lines x 2834 and 2866 under it, the strip plain to its foot line y 8248; the leg poly
(157/108/59) to one line y 8187, the box's interior, its south line y 8207; across the box one band x 2858-2865, the
interior x 2868-2881, the box's east line x 2886 and the column's poly x 2898-2904. The copy: y 10581, 10640, 10720;
10660, 10679; x 2857-2866, 2887, 2895. View `r8_ciload.png` (4x, both chip-2 shots, the master).

### C. The nine copies of the counter cell: every channel has its edge lines where the master has them

`tools/ur_r16.py` (new) is `tools/mra_r16.py` run at this block's nine rows (dx -8807, dy -3339 ... 566): the 28
channels of the master row, each cut along and across its gate with `tools/wl_edges.py` in the two chip-2 shots.
`.venv/bin/python tools/ur_r16.py --rows all --brief` prints nine lines, all of the kinds `mra` run 14 lists for its
own nineteen rows (`tools/mra_r16.py --rows all --brief`: twenty lines) and none at a boundary that both chip-2
shots lack once the cut is read in full:

- channel 4 (`_co`'s load), the plate's east end at c4l3, c4l0 and sl0: the line is at x 3073-3076 (master x
  11880-11883) where `mra`'s rc5 has it at x 11874 and 11882; the plate is orange up to it (134-137/108-109/50-51).
  Up to 6 px of the cell's size between copies; the same net either way.
- channel 8, the patch west of the diagonal (master x 12040-12054, y 9993) "reads poly" at four rows here and at
  eight of `mra`'s: a sliver 10 px wide between two dark lines (`px.py row 7609|10081|10559 3220 3262 3`: centre
  165-169/142-149/80-83, stripped green over red), field, as `mra` run 14 read it.
- channel 8's south edge at sl3, channel 24's north edge at sl4: the line is there in chip 1's metal shot (+1, -6);
  chip 2 is dark along the cut there (`--cut col 12049 9943 10116`, `--cut col 12831 10005 10136 --layers
  metal,metal1,acid`).
- channel 18's north flank at sl1 (the strip y 10104-10116 in the gap between the L2 position and L3,
  x 3756-3774): 177-180/143-148/82-92 in the metal shot as at sl0 and sl2 (168-176/137-142/79-88); the stripped
  shot's red equals green there at sl1 only (157/158/92 against 159/147/76 and 160/138/86). The strip's two lines
  are in both shots at every row.
- channel 25's east flank at sl3 (a 7 px run, dim; `mra` has the same at hsw3).

`.venv/bin/python tools/wl_open.py 2918 6400 4240 11030 --min 150`: 20 groups, none a feature: strips 3-8 px wide
along a poly row's edge at master y 10344-10352, 10021-10024 and 9941-9945 in some rows (shoulders, as in `mra`),
and "diffusion" 6-25 px wide beside a metal above c4l3 and in the channel between the counters (x 3318-3337 and
3393-3417 at y 8487-8519, x 3488-3511 at y 8540-8560, x 3821-3834 at y 6400-6575, x 3996-4015 at y 8476-8522):
view `r8_chan.png` (1.3x, three shots) shows the channel's ground between the two poly rows as one plain area in
both chip-2 shots and khaki in the clean shot: field.

### D. The clock generator's copy (`wl_ckgen` at dx -8828, dy -1171): as the master

`.venv/bin/python tools/ur_r16.py --ckgen --rows rc,lc --brief` (the cell's 16 channels at the master and at this
copy): no boundary without its line at either; one run at this copy "reads poly" where the VSS rail x 2608-2660 lies
over it (the tool takes its metal mask from the master's place). `wl_open.py 2250 6700 2850 7740`: six groups, each
with its like at the master's place (`wl_open.py ... --map 3` on (2500-2620, 6735-6850) and on (11328-11448,
7906-8021): the same strips of one or two samples between two lines), and the band `D` y 7265-7298, x 2392-2437
reads diffusion up to the margin of the metal x 2457.

### E. The four places run 7 did not read (`tools/rdp3_r11.py --file ur --on`): three as drawn, one moved 8 px

- **The pad (3968,6410) and its metal from `tl3`'s pad (3973,6329): one metal, drawn 8 px west of where it is.**
  `wl_edges.py row 6370 3945 4000 --layers metal,metal1`: lines x 3965 and 3988 in both chips with bright metal
  between (190/155/79, 199/131/66); `textmap.py 3940 6316 3998 6440 2`: the pad's bright centre x 3968-3982,
  y 6406-6420 in both chips, the clean shot's hole there, and the clean shot protected (pink, cream over the poly row y 6358-6378) down the
  whole stretch between the two pads. The dark stretches the tool counted (51 px) are that row's two edges under the
  metal and the pads' rings, and its cut ran down x 3968, the metal's west edge. View
  `r8_pad6410.png` (4.4x, three shots). Now `M 3976,6330 y6426 w=18`, `C 3976,6412`, `P 3957,6393:3996,6430`; it
  still lies on `tl3`'s contact (3963-3983) and `busl`'s poly row (`P 3975,6412 x4564 ...`) still leaves the pad
  east.
- **The gate line through sl1's pad (4432,10138): as drawn.** `textmap.py 4410 10132 4456 10208 2` beside the same
  at sl0 (y 10608) and sl2 (y 9654): in all three the pad's south ring, 6-8 px of bright metal x 4424-4438, a bar
  across the line's west part where the source box's top edge lies under it (sl1 y 10172-10176, sl0 y 10648-10652,
  sl2 y 9694-9698), then the line with only its west third bright (x 4424-4430) on the box's east edge; the clean
  shot protected all the way. sl1's stretch is 27-29 px by the tool's count against 25 at the others.
- **The slave clock rail on the cell's contact (4210, nine rows): as drawn.** The rail is x 4207-4228 between lines
  x 4204-4206 and 4230-4231 at y 6600, 8500, 9400, 10800, 10970 (`wl_edges.py row`), and at a contact's row (y 6704,
  10609) bright from x 4193 to 4218 with the pad's east ring at x 4223 inside the rail: the pad is the rail's own
  widening west, and the tool's "arm east" is the rail's east half past that ring.
- **The master clock metal past the generator's contact (2739,7451): as drawn, and as the master.** `textmap.py 2700
  7380 2780 7500 3` beside the master's `11528 8551 11608 8671 3`: the same picture at both (bright body x
  2739-2754, a dark bar y 7422-7428, a bright band y 7431-7434, a dim one to the pad, the pad's centre and the clean
  shot's hole at about (2742,7448); at the master y 8593-8599, 8602-8605, the hole at (11569,8623)). Geometry, not
  changed: the metal is x 2732-2749 at y 6700, x 2738-2757 at y 7000 and 7300, x 2731-2751 at y 7600 and 7700
  (`wl_edges.py row`), so over the generator it lies about 6 px east of `M 2740 ... w=22`.
- The contact (3968,6520) is moved onto its hole, (3974,6521) (run 3's and run 7's measurements; review round 6).


## Ports

`ports.d/ur.txt` (first written in run 2). In prose:

| Net | Where | Dir | What |
|---|---|---|---|
| `vss`, `vcc` | M, the rails' north ends: x 3021, 3110, 3283 at y 6560; x 3913, 4150 at y 6330 | - | `tla`'s links and `tl3`'s legs take over |
| `vss` | M 3889-3937, 10975 | - | the rail x 3913 in the wide band y 10930-10975 |
| `vcc` | D (2806, 8053-8090) and (2807, 10525-10562) | - | the two loads' drains: one diffusion with `mal`'s contact boxes under the rail x 2786-2834 |
| `vcc` | M 3105-3178, 10984 | - | the sl rows' chain metal into `larr`'s VCC lobe |
| `c4l_l3` | M 3794-3808, 6330 | in | from `tl3`'s pad (3801,6286) |
| `rst_c` | M 4077-4091, 6330 | in | from `tl3`'s pad (4083,6327) |
| `sl_l3` | P 3560, 6400-6420 | in | `tla`'s row from the pad (2697,6413) |
| `sl_gab` (old name) | P 4260, 6510-6530 | in | `eof`'s row: `rst_b` |
| `lc_step` | P 5003-5022, 6900 | in | the output of `lc1`'s gate 1 |
| `c4l3_co` | P 3169-3187, 6569 | out | the top row's carry out, onto `tla`'s neck and pad (3175,6542) |
| `larr_cin_s0` | P 3184, 10998-11022 | out | the constant 1 of `sl0`'s load, on east as `larr`'s row into its row s0 |
| `c4l3` ... `c4l0`, `sl4` ... `sl0` | P 4245, the cell's output row: y 6578-6599, 7055-7076, 7533-7554, 8010-8031, 8574-8595, 9051-9072, 9528-9549, 10005-10026, 10483-10504 | out | the nine bits (run 3: listed; `urch` draws each on from x 4244) |
| `vss` | M 3968-3984, 10975 | - | run 3: the sl rows' thin line into the VSS band (`eof`'s port (3971,10960)) |
| `vss` | M 4646-4694, 11030 | - | run 5: the VSS vertical east of the band (`busl`'s foot at y 10700; the band joins its west side) runs on south into `larr`'s undrawn unit |
| `vss` | M 4255-4305, 11040 | - | run 4: the band's west end runs on south: `larr`'s rail H (undrawn) |
| `vss` | M 3660, 10932-10978 | - | run 5: the VSS band below `sl0` into `larr`'s rail D |
| `vcc` | M 3482-3528, 10910 | - | run 5: the foot arm of the VCC rail x 3630 into `larr`'s rail C: the rail's only supply |
| `vss`, `vcc`, `vss` | M 2958-3004 at y 11036, 3105-3134 at y 11035, 3258-3308 at y 10920 | - | run 5: the rails x 3021, 3110, 3283 into `larr`'s rail A (the foot widens west), VCC lobe and trunk |

Not listed: the metal of the pad (3968,6410) (`r3_hi_zero`: `tl3`'s and `busl`'s ports). The VCC rail x 3630 has no
north port: its metal begins at y ~6585 (run 5). Gone in run 5: `vss` M (4652, 10945-10997) and `vss` D (4457-4497,
8640), both drawn through.

## Review

Round 1 (2026-12-12, run 2; pieces A, B and C at commit f6a10181; one reviewer, 23 images in
`cache/scratch/ur/review-1/`). No finding that changes a connection. Three notes:

1. **B, the join of `sl`'s line to the VCC lobe**: the trace's comment cited column x 3173, the strap's own centre,
   which does not test the join. Across it chip 1 is bright right through and chip 2 dims at x 3160-3168 (a blot):
   the join rests on chip 1. Checked (`px.py row 11009 3148 3186 2 metal,metal1`: chip 1 R 193-220, chip 2 R
   148-171 at x 3162-3170) and written into the comment and section B. No geometry change.
2. **A, the VCC diffusion under the rail's margin**: edge lines at x 2826 at y ~8022 and ~8102, drawn y 8053-8090.
   Checked at both copies and redrawn (`D 2806,8026:2840,8100`); connections identical
   (`tools/t.sh ur sameconn.py f6a10181`: connections identical).
3. **C, line A's body** is dim in both chips for about 35 px per row (master y 10101-10135), where its east half
   lies over a box: the same in three rows here and two of the master's; continuity there is not shown
   independently and nothing depends on it. No change.

Checked and found correct: both tie boxes (one band of 10-12 px from strip to interior and from leg to interior in
four shots, no ground colour; the same build as `mra`'s tie under metal); the VCC end (clean tan to the margin bar;
`mal`'s contact has its hole at both copies); the plate's west end (field x 2797-2815 at both copies); rows and
columns (`tools/eof_tee.py`: only the expected hits; no hole or break under either rail on either row; nothing
crosses the column; both foot jogs one poly); the copy of the load by overlay; nine necks; no contact at `c4l0`'s
foot (clean shot R-G 56-65, like `mra`'s r6 pad and unlike r10's contact), at `sl0`'s foot or at either top end; 10
px of open poly between `tla`'s pad and `c4l`'s top end; line A's four free ends, bare ground through the channel,
no metal on the track over `sl0`, no arm. Not checkable: the overlap of poly and diffusion inside the tie boxes;
line A and the necks on their dark bars; the join of note 1 in chip 2.

The two geometry and comment fixes above are the round's only changes (`tools/t.sh ur sameconn.py f6a10181`:
connections identical).

Round 1: no findings that change a connection.

Round 2 (2026-12-12, run 3; a full review of the batch of four wiring pieces, "Run 3" A-D, at commit 793d1ea6; one
reviewer, about 31 images in `cache/scratch/ur/review-2/`). Told to suspect: the join of the sl rows' thin line to
the VSS band (chip 1's blot); the two free top ends at (3759,8581) and (3976,8590) and `sl_l2`'s south end (a pad, a
contact, a join to the horizontals above); the channel (`c4l_l3`'s and `rst_c`'s ends against the corners of
`sl_l3` and `rst_b`, a T or contact on the horizontals); `rst_b`'s pad (3968,6520) (trap 16); that L1 and `sl_l3`
end on their pads in `sl0`; any row off the cell's shape, any contact or arm in the sl rows. No finding that changes
a connection. Two geometry notes:

1. **The top ends of the two new lines in `sl4`** were drawn low: the thin line's at y 8590 where the metal begins at
   about y 8576 (clean shot protected pink at x 3976 for y 8574-8582 against open green at x 3999; chip 1 yellowish
   at y 8580-8584; y 8586-8590 an edge bar), `sl_l2`'s at y 8581 where it is about y 8574. Still two nets with the
   horizontals above: open poly (thin line) and bare ground (`sl_l2`) at y 8556-8570. Checked (`px.py col 3977 8540
   8610 3`, `px.py col 3760 8568 8590 2 metal,metal1,acid1b`: edge line y 8572-8580, protected from y 8572) and
   redrawn from y 8578 and y 8577. Geometry only.
2. The undrawn wide metal (3697-3889, 10930-10977), which joins the VSS rail's foot to `larr`'s rail D: Not done 3
   has it. No change.

Checked and found correct (4-6x, two or three shots, profiles and text maps): the foot join (no dark row between
line and band in either chip; chip 2 bright across the full width; chip 1's blot at x 3960-3974, y 10948-10956
with bright metal at x 3976-3984 beside it; clean shot pink throughout; the band's edge line stops where the line
enters); `sl_l2`'s two free ends (bare ground y 8556-8570 in three shots; no pad, ring or hole at y ~10499); the
channel (bare ground y 8512-8526 between each end and the corner below it, chip 2 167/142/85 like the controls; no
T, ring or hole on either horizontal); `rst_b`'s pad (a south ring of 12-14 px against 10-12 on L1's pad, the
protected pink continuous into the line, no other metal near) and the other four top ends; `sl0` (bare ground
south of L1's pad in three shots; open orange poly south of `sl_l3`'s pad where `sl1` has metal on the same poly;
`rst_b` to its contact (4087,11005)); the rows (bright-run centres on the cells' centre lines every 4 px in both
chips in all nine rows, `tools/ur_strap.py`'s bars the same in all rows, no undrawn metal on the lines by the
audit; overlays viewed for `c4l3`, `sl4`, `sl0`, the other six rows checked numerically); the extraction's nets as
claimed. Single-chip blemishes that are not breaks: chip 1, L1 dim for about 38 px at (3690-3712, 8053-8092) and
the clean shot green under intact metal at (4091-4109, 8712-8772) and (4084-4099, 7978-7993), a blot at the thin
line's `sl1` foot; chip 2, the thin line dark at (3958-3972, 10700-10714). Not checked: `tools/unsure.py` (the
diff has no `?` item); the cell's own pass-overs (the thin line over the `mgate` box and the two bars at each row's
foot) beyond comparing the rows (R63).

The fix of note 1 is the round's only change: `tools/t.sh ur sameconn.py 793d1ea6`: connections identical;
`.venv/bin/python tools/sameconn.py 793d1ea6`: connections identical.

Round 2: no findings that change a connection.

Round 3 (2026-12-12, run 4; a full review of the gate group "Run 4", D and E, at commit 6ee12fbe; one reviewer,
23 images in `cache/scratch/ur/review-3/`). Told to suspect: the four necks in the gap between the gate line
and track A, the side boxes (diffusion, no contact to the track) and any other way out of `sl4`'s and `sl3`'s
boxes; the wide metal's join with the band at (4366,10947) and the band's east end; the neck's join with the
cell's arm at x 4185-4200 in all five rows; the stretch x 4178-4254 of `rst_b`'s row; the corner (4432,10883) (a
T), the gate line's continuity and its free top end; the diffusion's east edge and the notch under each pad, the
gate rows' west ends; a contact of the wide metal on a strip or a gate row; the c4l rows. No finding that changes
a connection. One finding, geometry only:

1. **A diffusion that joins `sl4`'s source box was not drawn**: a neck at x 4446-4460, y 8742-8770 from the box's
   top-east corner into the foot of a strip under track A (x 4457-4497, y ~8327-8770), which is one with a wide
   diffusion to the north that `lc2` draws as `vss` (the reviewer: 1 px profiles on rows 8746-8762, the box's
   east edge line absent there and present on rows 8778-8794; the gap's ground 170/132/85 as at the drawn necks;
   clean shot tan from y 8340 to 8760 at x 4476). `vss` to `vss`. Checked (`px.py row 8754 / 8786 4436 4500 2`,
   `px.py col 4455 8722 8800 4 metal,metal1,acid`: 170/138/80 between edge lines at y 8738-8742 and 8770-8774;
   `px.py col 4476 8300 8800 12 metal,acid1b`; `r4_f1.png`, overlay `r4_o_f1.png` 6x): confirmed. Drawn: the neck
   and the strip from y 8640 (the claim was extended by x 4460-4500, y 8540-9730), with a port for its north end
   and the rest in Not done 1. The new port is a supply diffusion's undrawn continuation: no net, transistor,
   contact or equation changes, so it is taken as geometry only.

Checked and found correct (4x and more in two or three shots, profiles and text maps): the row, the column, the
pad and the corner of D (the clean shot's ring at x 4220-4245 is open poly, orange in both chip-2 shots; no
branch, no T); the gate line's free top end at y ~8658 in both chips, its metal along `sl2`-`sl0` by cross
profiles, contacts only at the five pads; each gate row's west end 9-13 px beyond the diffusion's edge in all five
rows, the east edge at x 4381-4386 with field beyond, the pads on field; no edge line at x 4182-4200 in any row,
tan under `lc_ck_s`'s metal, no contact; seven contacts per box; the dark line at y ~10948 is the tab's edge
(U-shaped in both stripped shots); the band into the vertical without an edge line at x 4600-4690; all four necks
(text maps of both metal shots), the side boxes closed on the east and without a contact to track A; no contact
of the wide metal on a strip or a gate row (a 5 px speck at (4356,9657) has no ring, pad or hole); no transistor
at the c4l rows. Not checked: `tools/unsure.py` (no `?` item); the cell's arm as `sl#_q` (`mra`'s cell); `sl1`'s
top at 4x (profiles and 1.45x); chip 1 reads the gate line dim for 14-21 px in places in `sl2`-`sl0`, where chip 2
and the clean shot carry it.

The drawing of finding 1 is the round's only change: `tools/t.sh ur sameconn.py 6ee12fbe`: connections identical;
`.venv/bin/python tools/sameconn.py 6ee12fbe`: connections identical.

Round 3: no findings that change a connection.

### Round 4 (2026-12-12 10:28 +0000): full review of run 5's batch (pieces A, C, D, E)

One fresh reviewer (Claude Fable 5.2), commit dfa377ea, images `cache/scratch/ur/review-4/` (27). Told to suspect:
the junction of the band and the vertical and the dots on both (A); the three gaps between the metals over the
tongue, the join with `lc2`'s box, the tongue's east edge and foot, a contact of a metal on the diffusion, a poly
hidden under a metal, three small marks (C); the dark line along y ~10947 in the VSS band, the band's two ends, the
arm's join with rail C across the bar at y ~10896-10905, a contact under the arm, where the rail x 3630 ends (D);
the rail's top and the spots on the rail x 3913 (E).

Checked and found as drawn (the reviewer's words, shortened): A, one metal through the junction at 5x in both chips;
chip 2's blot at (4632-4647, 10955-10964) is absent in chip 1; the dots differ between the chips, field beneath.
C, the tan under the metals is uniform from the strip through the tongue and the wide part to `lc2`'s box; the top
and foot edge lines cross all three gaps in both metal shots with no other edge line; chip 2's stripped shot red
minus green 13-25, 7-27 and 0-9 on the diffusion's rows of the three gaps against negative on field; no edge line at
x 4578-4600; no contact hole under any track, no poly across; the mark at (4512-4518, 8497) is a 7 px bar in chip 2
and a dash in the clean shot, chip 1's metal continuous, no ring or pad. D, the line y ~10947 in the band is 6-8 px
and stops where the poly row ends (x 3843); both ends continuous; a spot at (3896-3904, 10950) is on both chips with
field beneath and no hole; the arm is continuous into rail C, the 9 px bar is the diffusion's edge, no contact; the
rail x 3630 ends at y ~10897; the rail x 3283 is x 3260-3308. E, the rail x 3630's top is free at y ~6587; the spots
on x 3913 have solid poly and field in chip 1's two stripped shots; the rows' three longest unclassed stretches are
open poly in both chips; the poly column is x 2692-2708; all 342 contact places of the nine copies match within
3 px in both metal shots. Not checked: whether `lc2`'s box, `busl`'s foot and `larr`'s rails are supplies further
on; the rows end to end at high zoom; each copy by an overlay of its own; chip 2's stripped shot under the wide
rails; the third gap rests mainly on the metal shots.

Findings, both geometry only:

1. **The rails x 3021 and x 3110 at their south ends**: drawn to y 10920, where `larr`'s rails A and B are drawn from
   y 10900, but `larr`'s rail A (x 2955-3003) lies on bare ground down to y ~11003 and the join was a 6 px sliver.
   **Confirmed** (`tl5_tracks.py v 2979 10880 11200`: no metal in either chip from y 10880 to 11003;
   `v 3024`: edge bars only to y 11036, none beyond; `h 11010|11030 2930 3170 --half 2`: metal from x 2958 to 3046;
   `h 11050`: x 2959-3004 only; `v 3095|3120`: to y ~11035; `v 3142`: none from y 10880 to 11010). **Fixed**: the
   rail x 3021 is drawn to y 11036 with its foot `M 2958,11003:3046,11036` onto rail A, the rail x 3110 to y 11035
   into `larr`'s VCC lobe; the two ports moved. The double bar on x 3021 at y 10931-10953 is in every row at the
   same place of the cell (the reviewer): not a break.
2. **The arm's west part**: both chips bright at (3484-3496, 10857-10861), so the arm "probably also covers
   x 3482-3524 above y 10872". **Refuted**: the spot is 10 px by 5 px; `tl5_tracks.py h 10855|10863 3470 3530
   --half 1` has no metal in either chip from x 3470 to 3529, and on y 10859 both chips are dark from x 3498 to
   3518 between the spot and the arm; in the clean shot only the spot is tan (177-190/157-165/119-124 at
   x 3486-3494 on y 10859), with dark and open colours round it on y 10851 and 10865 and open poly east of it,
   where the arm's own rows (y 10884) are flat protected tan from x 3478 on (`px.py row 10851|10859|10865|10884
   3466 3500 4 acid1b,metal,metal1`). It is the centre of the cell's tie box in the open (trap 27: an uncovered
   box centre is as bright). No contact either way.

The fix of finding 1 against the commit before it (dfa377ea):

```
tools/t.sh ur sameconn.py dfa377ea             ->  connections identical
.venv/bin/python tools/sameconn.py dfa377ea    ->  connections identical
```

The whole batch against the commit before the run (7082e38), the reviewer's own run of both: connections identical.

Round 4: no findings that change a connection.

### Round 5 (2026-12-12 11:02 +0000): full review of run 6's batch (pieces A-E, re-reads; no geometry changed)

One fresh reviewer (Claude Fable 5.2), commit 5dd3bec5, images `cache/scratch/ur/review-5/` (23). Told to suspect:
a contact hidden in "a bright centre between two bars", the greenish strip in the box's lower half, a pad in any of
the nine rows, a break (A); the dull spot and the vivid green under the line's east side at the foot, above all in
the c4l rows (B); chip 2's dark stretch over `c4l2`'s box, a contact in any of the eight rows (C); line A's east
edge line where chip 2 loses it, L1's stretch (iii) in `c4l1` and `sl3` (D); a narrow neck, a poly or a small box
at the arm's end at another y than the tracer's one row profile (E).

Checked and found as claimed (the reviewer's words, shortened): A, nine rows at 3.6x in four shots with the pad
beside: no pad, ring or widening (the lines' spacing 22-25 against 30 on the pad); no hole (the box's centre cream
in the clean shot and red over green in chip 1's fringed shot, the pad's hole 147/180/99); the lower-half "green"
is dark pixels of the south outline (91-132 red). B, nine rows in five shots and `px.py col 3971` in the four c4l
rows: the spot is red over green in chip 1's fringed shot in every row; the vivid green in `c4l3` and `c4l2` is a
strip along the tie box's south edge, centred on the metal's east edge and running beyond it, absent in `c4l1` and
`c4l0`; all 28 copies give the same picture. C, eight rows: `c4l2`'s centre in chip 2 (72-99 red) is darker than
`sl0`'s bare box, so it is a blot and not missing metal; chip 1 is bright (214-221) and the edge lines are there;
no hole or pad against L3's own pad. D, line A in eight rows (the west line on every row in chip 2, slivers only);
the L2 position in nine rows (`c4l1`'s 30 px at y 7634-7663 is dim metal, 160-170, with edge lines on every row);
L1's stretch (iii) at 4.6x: both bars run on beyond the metal on both sides; L1's own pads show what a contact
looks like here. E, four c4l rows, profiles at master y 10006-10023: the end line at x 4187-4190 in both metal
shots, plain ground east of it, no horizontal line down the gap (the sl rows have two), no orange, a single
outline. Not checked: the metal inside a box's own outline bars (A, B, C); B in chip 2's stripped shot (dark at the
spot and at the pad's hole alike); E in chip 2's stripped shot (it does not separate the sl rows' neck from field
in that gap, so E rests on the metal shots' edge lines).

Findings, neither changes a connection:

1. **D, L1 at `c4l0`'s top: a sentence of the notes.** "The clean shot is the same from row to row" does not hold
   there: chip 1 is disturbed at about x 3660-3800, y 8000-8095 (the clean shot green, chip 1's fringed shot
   magenta on the field strip under L1). **Confirmed** (`mra_rows_px.py 12523,9950,2,2
   acid1b,acid1,acid,metal,metal1`: `c4l0` 85/131/87 and 127/69/79 against 123-141 / 91-102 and 55-76 / 73-100 in
   the other eight; chip 2's stripped shot and both metal shots as in the other rows). **Fixed**: the sentence in
   "Run 6", D, with what `c4l0`'s reading rests on. A comment; no contact either way.
2. **The cell `mra_thin` (`trace/mra.txt`) is drawn about 2 px west of the thin line's edge lines** (16 wide; the
   lines at x 3955/3977 at the `mgate` box and 3959/3981 at the foot). **Confirmed** from this run's own numbers
   (the cell's centre line is the master's x 12771 and 12775, here 3964 and 3968; the edge lines' mid is 3966 and
   3970). Geometry only, and `mra`'s cell: not changed here; in the handoff for `mra`.

Nothing of the trace's geometry changed in the round (the notes' sentence only). Against the commit before it
(5dd3bec5):

```
tools/t.sh ur sameconn.py 5dd3bec5             ->  connections identical
.venv/bin/python tools/sameconn.py 5dd3bec5    ->  connections identical
```

Round 5: no findings that change a connection.

### Round 6 (2026-12-24 13:59 -0600): full review of run 7's batch (pieces A-E, re-read item R11; no geometry changed)

One fresh reviewer (Claude Fable 5.2) at commit fe21aa4b, for the five pieces of "Run 7". Told to suspect: whether the
rail at the clock generator's tab is one metal or two side by side (E); whether the upper strip of the VCC arm is metal
of the same sheet and whether the arm reaches the foot's ring (C); whether the band y 10918-10928 is a break in the VSS
rail (B); the nine rows read from text maps, two with blots (B); metal south of the two sl0 pads and L3 south of its sl4
pad (D); whether the line from the south is the top pad's own (A). It used `tools/textmap.py`, `tools/px.py`,
`tools/follow.py` (on A) and 13 views at 4-5x in two to four shots (`cache/scratch/ur/review-6/`).

Findings: none. Found correct:
- E: the lines at x 2630-2632 and x 2640-2642 are the diffusion box's east outline and the poly column's west edge
  (clean shot: tan to x 2628, a line at 2632, grey to 2642, salmon to 2660; the 2632 line runs y 7245-7341 there and
  chip 1's metal is bright on both sides of it at y 7311-7326); the rail is bright right across at y 7221-7230 and
  y 7353-7359 in both chips; the strip between the lines has the colour of the metal beside it in chip 1.
- C: the upper strip is metal (214-222/184-191 and 198-200/161-175 at x 3590, against bare ground 165/141/84 just
  north); the clean shot is protected from y ~10850; the bar y 10864-10868 is the diffusion's north edge; the line
  x 3605-3608 is the VCC box's west edge; the lower arm runs unbroken into the foot south of the ring.
- B: all nine rows, both chips, 24 px above the ring: bright on x 3302-3314 with no line at the rail's east edge, the
  single-chip dips not coinciding; the band y 10920-10926 runs past both rail edges, shows no bare ground and has its
  control at y 10442-10452; the contact's sheet is continuous with the rail south of the ring.
- D: sl4's L1 and L3 have metal on both sides of their rings (L3 at its own width inside the pad in chip 1; metal over
  protected salmon south of it); bare field south of sl0's L1 pad and open poly south of L3's.
- A: the line's two edge lines run into the ring; the dark stretch is 10-13 px; bare ground west and north.

Remarks, geometry only, nothing changed: the top pad's hole is at about (3974,6521), 6 px east of `C 3968,6520`, which
covers it; the foot contact's ring is centred about (3262,10896), 4-5 px north of the cell's contact; at (3484-3497,
10853-10863), west of the arm's upper strip, both metal shots are bright (193/160/73 in chip 2) over a drawn poly end
and tie box where no metal is drawn, with no ring or pad: metal or a bare box centre, not settled (Not done, 6).

Not checked by the reviewer: views of rows 7201-10629 of piece B (text only); `tools/opendiff.py` and `tools/unsure.py`.

Round 6 (at fe21aa4b): no findings.

### Round 7 (2026-12-24 19:59 -0600): full review of run 8's batch (pieces A-E, re-read item R16; three shapes moved)

One fresh reviewer agent (Claude Fable 5.2), given the branch tip `edf5716f`, the five pieces' claims and
`git diff 451590ee -- trace/ur.txt`; 33 images in `cache/scratch/ur/review-7/`. Told to suspect: sl3's source box read as
diffusion from a weak colour difference; each gate's south flank and its 16-19 px north strip; the diffusion's east edge
under metal; the moved pad, contact and metal of piece E.1 and whether the metal is unbroken over the poly row
y 6358-6378; E.2-E.4 read from text maps only (trap 16); pieces C and D resting on a tool's cuts; piece B's tie box.

What it checked and found as drawn:

- **A**: all five gates by `wl_edges.py row` and columns at x 4280, 4330, 4372, 4398 (poly's west end x 4249-4252,
  the diffusion's edges x 4265 and 4382-4384, no line for 75 px south of the gate); in the clean shot the gate is
  channel-bright at x 4372 (236/169/121) and dull at x 4398 (174/131/103) with 20-25 px of field between gate and box
  top there; the north strip tan under the tracks (188/161/135 against field 141/149/107) with no line across it from
  x 4267 to 4380; 8-10 px of field between the gate row's west end and the cell's `lc_ck_s` pad at sl0, sl3 and sl4
  (1 px profiles); sl3's box tan under its two tracks where the same tracks lie on pink south of y 9495, green in the
  open against khaki (`a_sl3_box.png`); `wl_open.py`'s 30 px "field" strip in sl0's box (x 4305-4334) is not one
  (`px.py row 10780`: uniform across the box); field east of the boxes of sl2-sl0 at y 9900, 10300, 10780.
- **B**: master and copy line for line (`b_master.png`, `b_copy.png`, 1 px profiles); at the tie box the heavy line is
  the strip's own edge (x 2864-2865) and the interior starts 4 px east of it: no room for field and a second outline.
- **C**: mosaics of the master and the nine rows in both chip-2 shots for channels 20/21, 11/12/14/15 and 6/8; the
  listed exceptions at channels 24 (sl4) and 8 (sl3) have their lines in chip 1's metal shot and the clean shot.
- **D**: master and copy side by side in both chip-2 shots and the overlay (`d_metal.png`, `d_acid.png`, `d_copy_t.png`).
- **E**: 1. one metal x 3967-3985, bright across the poly row in both chips, a 10 px ring at each pad, the clean shot
  protected throughout, the hole at (3976,6412) in the clean shot and chip 2's stripped shot, field west of the pad;
  `C 3974,6521` on its hole. 2. the gate line south of sl1's pad continuous. 3. the rail enters and leaves each pad in
  line (`e3_c4l3.png`, `e3_sl2.png`). 4. an in-line pad, the same picture as the master's.

Findings: none. The run's three geometry changes were in the commit reviewed; before it, `tools/t.sh ur sameconn.py
451590ee` and `.venv/bin/python tools/sameconn.py 451590ee` both ended `connections identical` (the reviewer ran the
second again: the same).

Not checked by the reviewer: channels of pieces C and D under metal beyond the tool's output; piece C above about 1.4x
a row; piece D channel by channel by eye (1.15x only); E.3 at rows other than c4l3 and sl2; the necks, tails and side
boxes under the gate line and track A; the overlap inside the tie boxes.

Round 7 (at edf5716f): no findings.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Ports `vss` (4280,11040) and (4670,11030): met by `larr`'s rail H and VSS vertical x 4647-4693 (its run 3, 2026-12-17).

## Corrections (coordinator, from the handoffs of 2026-12-22)

- Geometry, not changed (`urch` run 2): this block's row ends at x 4245 are 4-5 px south of the poly in rows u1, u2, u4-u7 (poly centres y 7062, 7540, 8581, 9057, 9534, 10011).

## Corrections (coordinator, from the handoffs of 2026-12-23)

- Geometry, not changed (`wl` run 2; R34): the copy of `wl_ckgen` (`@inst wl_ckgen -8828,-1171 tag=lc`) sits about 5 px east of its photo at the
  d_buf wire (`tools/wl_open.py 2230 6680 2830 7750`: slivers at x 2541-2549).
- For R16 (`lc3` run 4, not checked further): the source box `D 4265,9216:4452,9493` and its like along x 4405-4414 read as field by colour in
  chip 2, as open diffusions there do; `tools/wl_edges.py row 9350 4380 4480` has plain ground to a line at x 4421.
- The two load plates `mra` run 14 corrected in its masters (load 4 shorter on the west, the carry-out load 7 px longer) were measured at this
  block's nine copies too and agree.
