# ur: upper rows of the left array (x 2918-4240, y 6543-10924): two more counters

Serial work, 2026-11-16. Trace: `trace/ur.txt` (the clock generator's cell is defined in
`trace/wl.txt`). Views: `cache/scratch/ur/`.

## Status

The nine rows are **nine more copies of the counter bit cell of the mid-right array**
(`trace/mra.txt`, `notes/blocks/mra.md`). Instanced, with their supply rails and clock
lines drawn: 252 transistors, plus 16 for the clock generator; extraction clean. They form

- a **4-bit counter**, rows u0-u3 (y 6543-8452): `c4l3` ... `c4l0` from the top;
- a **5-bit counter**, rows u4-u8 (y 8539-10924): `sl4` ... `sl0` from the top;

with an 87 px channel between them (y 8452-8539).

**The 5-bit counter is the scan line counter** (`sl0`-`sl4`; its rows were first tagged
c5l): its five outputs are drawn all the way to the comparator of R5, vertical total
adjust, in the upper right datapath, bit for bit (`notes/blocks/slbus.md`,
`notes/blocks/rdp1.md`). The 4-bit counter (`c4l0`-`c4l3`) is not identified: it shares
the scan line counter's clocks, so it counts scan lines too (the vertical sync width
counter is the obvious candidate; its four outputs leave east along y 6157-6280 and are
not followed).

Also traced: **their clock generator**, a second copy of the row counter's
(`notes/blocks/wl.md`), in the left column beside rows u0-u2 (16 transistors by
instancing; see below).

Not done: the carry-ins of `c4l0` and `sl0` (they enter from the left column at rows u3
and u8), where the nine master outputs go (they leave the rows to the east), the sources
of the six clock and control lines, the pieces of the line x 3478 (the mid-right array's
"la" line), and everything the mid-right array's cell itself still lacks (the unresolved
branch of the next-value network).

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
  counter. Not drawn yet.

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
