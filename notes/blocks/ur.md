# ur: upper rows of the left array (x 2918-4240, y 6543-10924): two more counters

First traced 2026-11-16 (serial work). Trace: `trace/ur.txt` (the counter cell is `trace/mra.txt`'s, the clock
generator's cell `trace/wl.txt`'s). Views: `cache/scratch/ur/`. Tool: `tools/ur_strap.py` (run 2).

## Status

(Rewritten 2026-12-12, run 2. The sections below this and Not done are the record, oldest first; the newest is
"Run 2" at the end.)

The nine rows are **nine copies of the counter bit cell of the mid-right array** (`trace/mra.txt`,
`notes/blocks/mra.md`), placed by `@inst`, with their supply rails and through-lines drawn:

- a **4-bit counter**, rows u0-u3 (y 6543-8452): `c4l3` ... `c4l0` from the top, the **VSYNC width counter** (its
  outputs are compared with R3 bits 4-7 in `amr`);
- a **5-bit counter**, rows u4-u8 (y 8539-10924): `sl4` ... `sl0` from the top, the **scan line counter** (its
  outputs are drawn to the comparator of R5: `notes/blocks/slbus.md`, `notes/blocks/rdp1.md`);

with a channel between them (y 8452-8539), and **their clock generator**, a second copy of the row counter's
(`wl_ckgen`), in the left column beside rows u0-u2. The two counters share one master clock (`lc_ck_m`) and one
slave clock (`lc_ck_s`), made from the step pulse `lc_step`; they differ in their L3 line (`c4l_l3`, `sl_l3`) and
their pass-gate line (`rst_c`, `sl_gab` = `rst_b`).

Traced in run 2 (2026-12-12), review round 1:

- **Both carry-ins are a constant 1**, each from a depletion load of its own west of the rows and nothing else
  (cell `ur_ciload`, 2 transistors): `c4l_ci` = 1 and `larr_cin_s0` = 1, both firm (`tools/unsure.py --equations`).
  `larr_cin_s0` is one poly row for `sl0`'s chain poly and for the carry into the row s0 of `larr`'s counter below:
  the two counters' bit 0 share it. So, by the cell's equations, `c4l` and `sl` increment on every pulse of
  `lc_ck_m` on which their L3 line is low (read from the equations, not simulated).
- **The metal over the chain poly is one line per counter** (as in the mid-right array): `c4l`'s touches nothing,
  `sl`'s runs into `larr`'s VCC lobe at `sl0`'s foot and has no contact (a spur of `vcc`).
- **Line A (x 3478) is two pieces that touch nothing** (`c4l_la`, `sl_la`); none over `sl0`.
- A ports file (`ports.d/ur.txt`).

Extraction (`tools/t.sh ur netlist.py`): 0 errors. Not traced: Not done, below.

## Not done

(What is left, most useful first. Coordinates in metal-shot pixels.)

1. **The through-lines are drawn straight and lie off their metal** (L1 x 3693, the L2 position x 3736, L3 x 3780,
   the thin line x 3968, the reset line x 4095): `.venv/bin/python tools/bd1_audit.py 2900 6760 4260 11100 --only
   ur` lists 79 stretches. Surveyed in run 2, not drawn (a piece of its own; connections are as drawn wherever they
   were read). What to draw: per row the diagonals of `mra`'s cells `mra_l123`, `mra_rstl` and `mra_thin` (place
   them with dx -8807 and the nine rows' dy; `tools/ur_strap.py --centres --x0 .. --x1 ..` gives a line's place row
   by row in the master's coordinates), and
   - **top** (one metal view at 2.6x, `s_top_m.png`): L1 stays at x 3708-3722 from its pad (3715,6497) to y ~6615
     and goes west by a diagonal (drawn stepping at y 6560); `sl_l3`'s line stays at x 3750-3765 to y ~6640 (R44);
   - **channel** (one metal view, `s_chan_m.png`): L1 unbroken at its east position x 3708-3722; `sl_l3` comes down
     at x 3752-3768 to y ~8530, east along y 8530-8550 to x ~3810 and south at x 3795-3812; `c4l_l3` and `rst_c`
     end rounded at y ~8507; `sl_gab` turns east along y 8528-8550 to x ~4095 and goes south;
   - **undrawn metal in the sl rows**: a line on the L2 position (x 3731-3744, rounded top end y ~8572) and one on
     the thin line's position (x 3960-3977, top end y ~8573). Their south ends and whether they touch anything are
     not read (the pieces of the same lines float in the mid-right array: `cnt_l2_*`, the thin line outside r4-r10);
   - **`sl0`** (`s_sl0_l123.png`, `s_bot_l123.png`, metal and clean at 3.4x; not measured): L1 seems to end on the
     pad of its contact (3686,10607) and L3 on the pad of its contact (3785,10679); no thin metal is seen between
     x 3670 and 3835 from y ~10700 to the VSS band (y 10930). The drawn L1 and `sl_l3` run on to y 10915 over bare
     ground (163 px by the audit). `sl_gab` comes down x 4080-4097 to its contact (4087,11005) as drawn
     (`s_bot_gab.png`).
2. **The outputs' port lines.** The nine rows' output poly ends at the east edge (x ~4245-4262) are not in
   `ports.d/ur.txt`; `slbus` and `busl` draw them on. `c4l`'s four were "not followed" in this file's first run.
3. **Top ends, R44**: the poly row y 6445-6465 (slave clock, `P 3560,6445:4205,6465`) is seen in every open stretch
   from x 3665 to the pad (4212,6455) in the metal shot (`s_top_m.png`); under the rails it is not checked in the
   clean shot. The row y 6510-6530 east of the pad (3968,6520) is seen to x 4255. Not checked: dark spots on the
   VSS rail x 3913 at about (3912,6368), (3912,6408), (3905,6443), (3905,6510), and a small ring at (3917,8508) on
   the same rail in the channel. The VCC rail x 3630 is still drawn from y 6330 (no metal north of about y 6570).
4. **The rails' south ends** (all drawn to y 10920 or so, not read): a VSS band y ~10930-10975 runs from x ~3640
   to ~4010 with legs south at x 3640-3690 and x 3990-4030; the foot of the VCC rail x 3630 turns west (x 3487-3605,
   y 10854-10896) into `larr`'s VCC line x 3480-3530. Neither is drawn.
5. **Re-read items that name this block**: R34 (two or three contacts of each copy by `tools/textmap.py`), R50
   (the poly rows from the left column: y 6268-6290, 6355-6380, 6445-6465, 6490-6510), R71 (legs drawn as ending
   free: the cell's are `mra`'s).
6. Geometry from `tla`'s run 14, not edited: the slave clock's poly column `P 2686,6455 y6580 w=20` lies about
   14 px east of its drawing; the rails x 3021 and x 3274 are 5-10 px off at y 6565-6575.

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
| pass-gate line "gab" (x 4095) | `rst_c`: from the north, ends plainly at y 8505 | `sl_gab`: the line that passes the 4-bit rows at x 3968 turns east in the channel and comes down the gab position |

So unlike the three counters of the mid-right array, **these two share one master and one
slave clock**; they differ in their L3 and gab lines.

Top ends (y 6330-6580): four horizontal poly lines come from the west along y 6365, 6410,
6455 and 6500.

- y 6500: ends on a contact (3715,6497) at the top of L1: the master clock.
- y 6455: runs on east to a contact (4212,6455) at the top of the slave rail.
- y 6410: contact (3757,6410) at the top of the line that becomes the 5-bit counter's L3;
  and a second contact (3968,6410) under a metal that arrives from the north.
- y 6365: not looked at.
- `sl_gab`'s line starts on a contact (3968,6520) fed by a poly from the east along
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
  (the poly along y 6410 west of the pad (3757,6410)); the pad (3968,6410) is `rcs_thin_e`'s, with a poly
  leaving east. The 4-bit counter's L3 is `c4l_l3` (`tl4`'s latch inverted), its gab is
  `rst_c`. `c4l_l3` and `rst_c` are drawn 10-21 px off north of y 6700 in the old reading
  (corrected); `sl_l3`'s metal steps at y ~6665-6700 (drawn at 6560) and the `vcc` line x 3630 has no
  metal from y 6330 to about 6570 (not corrected: R44).

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- The pad (3968,6410)'s poly, "leaves east along y 6402-6422 (seen to x 4256; not drawn)", is drawn end to
  end by `busl` (piece `yc`): `rcs_thin_e`'s line, 7,700 px east by three poly rows and two metals (the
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

- **`sl_gab`, the pass-gate line of the 5-bit counter `sl`, is `rst_b`** (`eof` run 120): from the contact
  (3968,6520) east by two poly rows, a column and the thin metal y 6717, which `lc1`'s metal of `rst_b` joins at a
  T (5300,6717). `eof`'s port `sl_gab` P (4260, 6510-6530) meets this package's poly end, which has no port line.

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

## Ports

`ports.d/ur.txt` (first written in run 2). In prose:

| Net | Where | Dir | What |
|---|---|---|---|
| `vss`, `vcc` | M, the rails' north ends: x 3021, 3110, 3274 at y 6560; x 3913, 4150 at y 6330 | - | `tla`'s links and `tl3`'s legs take over |
| `vss` | M 3889-3937, 10975 | - | the rail x 3913 in the wide band y 10930-10975 |
| `vcc` | D (2806, 8053-8090) and (2807, 10525-10562) | - | the two loads' drains: one diffusion with `mal`'s contact boxes under the rail x 2786-2834 |
| `vcc` | M 3105-3178, 10984 | - | the sl rows' chain metal into `larr`'s VCC lobe |
| `c4l_l3` | M 3794-3808, 6330 | in | from `tl3`'s pad (3801,6286) |
| `rst_c` | M 4077-4091, 6330 | in | from `tl3`'s pad (4083,6327) |
| `sl_l3` | P 3560, 6400-6420 | in | `tla`'s row from the pad (2697,6413) |
| `sl_gab` | P 4260, 6510-6530 | in | `eof`'s row: `rst_b` |
| `lc_step` | P 5003-5022, 6900 | in | the output of `lc1`'s gate 1 |
| `c4l3_co` | P 3169-3187, 6569 | out | the top row's carry out, onto `tla`'s neck and pad (3175,6542) |
| `larr_cin_s0` | P 3184, 10998-11022 | out | the constant 1 of `sl0`'s load, on east as `larr`'s row into its row s0 |

Not listed: the nine outputs at the east edge (Not done 2), the metal of the pad (3968,6410) (`rcs_thin_e`: `tl3`'s
and `busl`'s ports), the rails' south ends at y 10920 and the VCC rail x 3630's north end (Not done 3, 4).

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
