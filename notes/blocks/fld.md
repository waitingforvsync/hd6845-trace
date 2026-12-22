# fld: the logic west of the row address selector (region 6250-7100 x 3880-6200)

## Status

Done (run 2, 2026-12-22, with its review). `trace/fld.txt` holds 22 transistors of its own drawing: two
inverters (`tc1_g` = NOT `fld_a_in`, `tc1_i` = NOT `fld_b_in`), two copies of the comparator's XOR cell
(`fld_b_in` = `rc0_q_buf_n` XOR `tc1_g`; `ras_o0_alt1` = `rc0_n` XOR `fld_y_b`) and four pull-downs of the gate
group at y 3880-4200: three under the rail x 6505-6560 and, found by review round 1, **a fourth on a diffusion
strip under `tcw_b`'s thin metal, gated by `tcw`'s `rst_c` row**: `fld_a_in` = NOT((`rst_ck` AND `tcw_b`) OR
`tcw_o3820` OR `rst_c`), so the reset copy forces the cross-coupled pair `fld_a_in` / `tcw_o3820` to `fld_a_in`
low. `fld_y_b` = NOT `tcw_c`. Everything else with a transistor in the region is drawn by `tc2` (the NOR west of
the inverters), `tcw` (the group's loads and `fld_a_in`'s pull-down by `tcw_o3820`), `tc1` and `tl6`. Run 2 read
run 1's seven `?` items at their places: all seven are firm now (three boxes redrawn where they lie, same nets).
Two stretches of thin metal are `?M` by trap 27 (Ambiguities). `ports.d/fld.txt` written. Review: two rounds.

## Not done

- `tcw_b`: its thin metal is drawn north to y 3880, this region's edge; from there on it is `tcw`'s and in
  `tcw`'s Not done (to a pad (6460,3650), poly east from (6580,3647)). `tools/openports.py --prefix fld` lists it
  as the package's one open end.
- The two `?M` stretches (Ambiguities 2, 3): the re-read that has made such stretches firm elsewhere
  (`tools/eof_edgepair.py` with its controls, trap 27's last paragraph) was tried at the first and does not find
  the east edge line with the default positions; not carried further.
- Widths not settled (same nets either way): gate 1's row is drawn at y 3986-4004 and reads y 3989-4007 under
  the rail and y 3994-4015 west of it; gate 2's is drawn y 4031-4052 and reads y 4038-4056. The cell's B metal
  at `fx` is drawn by the cell to y 5748 and ends at y 5690 in the photo (it touches nothing there; the cell is
  `cdp1`'s).

## Record of run 1 (2026-11-16)

Serial work, 2026-11-16. Trace: `trace/fld.txt` (two inverters and two XOR cells; the upper group's west part was not traced then: it is `tc2`'s NOR). Views in
`cache/scratch/rax/`: `fld_a.png`, `fld_m.png` (the upper group, clean and metal at 1.65x),
`fldR.png`, `fldM.png`, `fldL.png` (three tiles at 2.7x), `fldA1.png`, `fldA2.png` (chip-2
stripped shot at 3.4x: the clearest), `fldG.png`, `fldB.png`, `fldS.png`, `fldD.png`,
`fldE.png`.

## Why this block matters

The two signals that can become row address bit 0 in interlace sync and video
(`ras_o0_alt1`, `ras_o0_alt2`) and the two that switch the R9 comparator's bit 0
(`tc1_i`, `tc1_g`) all come from here. This is where the field (odd/even) logic is
expected. Most of it is not traced.

## Traced: two inverters at the east end (x 6700-7050, y 5020-5275)

    tc1_g = NOT fld_a_in        tc1_i = NOT fld_b_in

Each: VCC contact box under the rail x 6700-6750, a load (poly block x 6765-6825 over
the band, its tail tied back to the output through a buried contact), the output
band east as a thin diffusion to a buried contact at x 6975, and one pull-down under the
rail x 6880-6925 with a VSS contact box below the gate. 4 transistors. The rails' supply
assignment is by the layout rule, not followed.
(2026-12-22, run 2: both ties read at their places and firm; the pull-down column is x 6894-6940, not
x 6878-6932; "Run 2", piece `inv`.)

- Upper (output `tc1_g`): the buried contact (6975,5048) is on the poly that goes north to
  the pad (6985,4958); from that pad a metal goes to the pad (7050,4830) and the poly on
  to the island (`trace/ras.txt`), and **a second poly goes west along y 4958 to a pad
  (6660,4958)**, whose metal runs south along x 6660, then on a diagonal, to a pad
  (6752,5428) in the lower gate group. Gate `fld_a_in`: poly from the north along
  x 7020-7048, which comes from a horizontal poly along y 4910 from the west.
- Lower (output `tc1_i`): the buried contact (6982,5178) is on the island's input poly,
  which arrives from the east along y 5178 (`trace/ras.txt`). Gate `fld_b_in`: poly from
  the pad (7030,5215); metal south to a pad (7032,5345); poly west along y 5345 past
  x 6560.

## Traced: two copies of the comparator's XOR cell (x 6580-7030, y 5410-6100)

`tools/findcell.py` on the lower gate group: scores 0.88-0.91 against the five slices of
`cdp1`'s row B (and the comparator slices of the right datapath). The group is a copy of
the cell `cdp1_xor`, and 347 px below it stands a second copy. Both instanced
(`@inst cdp1_xor -2581,1758 tag=fx` and `-2581,2105 tag=fy`); the overlay sits on every
contact, pad, load block and gate of both (`fx_chk_a.png`, `fx_chk_m.png`, `fy_chk_m.png`).
Rails: west VSS x 6575-6625, VCC x 6800-6840, east VSS x 6978-7028 with the contact that
the next slice provides in the comparator rows ((7005,5615) and (7005,5962), rings in the
metal shot). 14 transistors. From the extraction:

    fld_b_in    = rc0_q_buf_n XOR tc1_g         (first cell)      tc1_i = NOT fld_b_in
    ras_o0_alt1 = rc0_n XOR fld_y_b       (second cell)

Ports:

| Cell | Input B (metal x 6754, two pads) | Input A (poly x 6919-6942) | Output "ne" |
|---|---|---|---|
| first | `tc1_g`: its metal from the pad (6660,4958) comes down x 6665, a diagonal, x 6753 onto the upper pad (6752,5428) | `rc0_q_buf_n`: pad (6925,5718), metal west and south along x 6885 to a pad (6880,6062), poly south along x 6882 | a poly comes down x 6665 from the line along y 5345 (`fld_b_in`, the lower inverter's gate line) onto the cell's output diffusion |
| second | `fld_y_b`: the metal goes on south to y 6085 and west to a pad (6660,6085), poly west | `rc0_n`: the poly goes on south along x 6930 | a poly comes down from the pad (6662,5712) at the end of `ras_o0_alt1`'s metal |

**Assumption (trap 17), both cells** (run 1): the buried contact between the poly that arrives
from above and the output diffusion is not resolved in any shot (`?B`). It is placed
where the original cell has its buried contact to the comparator's NOR gate, and in both
copies a poly ends exactly there. `tools/unsure.py` cannot see these two joins (the
cell's output diffusion carries no label of its own).
(2026-12-22, run 2: wrong in one point and no longer an assumption. Run 1's boxes stood on the cell's `ne`
diffusion, about 22 px south of where the comparator has its box; the box is resolved in both copies, at the
comparator's place, and is the same picture as the comparator's in three shots. Redrawn there, firm; "Run 2",
piece `xor`.)

So, as traced: the line that can become row address bit 0 when R9's bit 0 is set is
the XOR of two signals, and the comparator's bit-0 input for the same case is the XOR of
the upper inverter's output with a third signal. None of `rc0_q_buf_n`, `rc0_n`,
`fld_y_b`, `fld_a_in`, `ras_o0_alt2` is traced to its source.

## The XOR cells' A inputs, traced to their sources (2026-11-16; drawn, extracted)

    fld_b_in    = rc0_q_buf_n XOR tc1_g           tc1_i = NOT fld_b_in
    ras_o0_alt1 = rc0_n XOR fld_y_b              rc0_n = NOT rc0

**Row address bit 0, in shift mode with R9's bit 0 set, is the XOR of the inverted bit 0
of the character row counter with one more signal** (`fld_y_b`, not traced). That is
the shape interlace sync and video needs when a character row has an odd number of scan
lines: the parity of the lines flips from one row to the next.

Route of both inputs (views `fxs.png`, `fxs2.png`, `ch2lines.png`, `l6714a.png`,
`l6714c.png`, `l6756end.png`, `l6756w.png`, `knot_a.png`, `knot_c.png`, `l6802.png`,
`ch2e.png`, `ch2e_m.png`, `i2.png`, `i2in.png`, `i2end.png`):

1. From the cells the two polys run south (x 6882 and x 6930) to y 6600, south-east on
   parallel diagonals, and east as two lines of the central datapath's channel 2
   (y 6756 and y 6712).
2. **At x 7860-7960 every line of channel 2 steps down one position** (nested bends):
   6714 becomes 6756, 6756 becomes 6802, 6802 becomes 6844. Read at 6.5x in both
   stripped shots; the chip-2 shot shows the two lower bends plainly (orange poly with
   its outlines), the clean shot shows that the line at y 6756 west of the knot does not
   pass under the thin metal x 7910-7935 (pink there) while the one at y 6712 does. The
   first reading at 1.2x took each y for one line, which gave the two inputs the wrong
   sources (the same trap as R10: one y, two nets). East of the knot the top position
   (y 6714) carries other nets: a piece between pads (8165,6700) and (8320,6700), and from
   x 8700 the line of `wl_h0`.
3. East of the knot both lines run through the channel unbroken (strips at 1.2-1.5x) to
   pads at its east end: (11085,6800) and (11020,6755).
4. From (11085,6800) a metal south along x 11088 onto the metal of `rc0_q_buf_n`
   (`trace/wl.txt`: the inverter I1's output, NOT `rc0_q_buf`). From (11020,6755) a metal
   south along x 11025 to a pad (11022,7432) at the west end of the output poly of the
   inverter I2 of `wl`.
5. I2's input: from the pad (11022,7495) a metal runs south one track east of `wr_r8`
   (same nest, three 44 px steps and the long diagonal), down x 11592 to a pad
   (11585,12460) on the poly that `trace/mra.txt` draws from x 11690 as `rc0`. So I2's
   nets are `rc0` and `rc0_n` (renamed from the place names they had).

The extraction made exactly three joins (2,029 to 2,026 nets); `tools/unsure.py` finds
no `?` item on any of them.

**`rc0_q_buf` is the open end.** It is the top piece of the metal x 12285 through the
counter rows (re-read item R8: no contact found on it). That piece runs from y 7110 to
y 12885, which is the bottom edge of row r10, the row of `rc0`; in the same row the cell's
node `rc0_q_n` lies under it. If its source is in that row (the slave side of bit 0),
the two XOR cells take the two phases of the same counter bit. Not established: a 2.6x
look at the row in three shots (`la_r10.png`) does not show a pad on the metal.

## Followed, not drawn (run 1; since drawn by `tc2`, `tl6`, `ras` and by this file's later sections)

- `ras_o0_alt2`: from its pad (6922,4787) a poly west along y 4787 to a pad at about
  (6455,4787).
- The upper group's west part (x 6380-6700, y 5000-5290): two more VCC contact boxes
  (6540,5095), (6540,5255) with a poly foot beside each (from a pad (6447,5045) with a
  metal from the north, and from the south along x 6435), a buried contact box at
  (6495,5180) between them, polys under the thin metals x 6400 and x 6660.
- `rc0_q_buf_n` south of (6882,6220), `rc0_n` south of (6930,6220), `fld_y_b` west of
  (6560,6085), `fld_b_in`'s line west of (6560,5345), `fld_a_in`'s line (y 4910) west.

## Read on the way, not drawn (2026-11-16)

Views `yb1.png`, `yb2.png`, `yb3.png`, `rf.png`, `rfR_c.png`, `rfW_c.png`, `four_a.png`,
`pad4478.png`.

- `fld_y_b`: from the pad (6660,6085) a poly west to x 6558, north to a pad (6535,5848);
  metal north along x 6536 to y 5482, west, north along x 6404 to y 4869 (follower); its
  top end at about (6405,4870) not looked at.
- `tc1_x1` (= NOT `ras_o0_sel1`, `notes/blocks/shm.md`) arrives in the routing field as
  the poly x 7015 from the north, turns west at y 4865 and ends on a pad (6490,4893);
  metal from there to the pad (6447,5045) with a poly foot beside the VCC box
  (6540,5095): an input of the untraced west part of the upper group.
- `fld_a_in`'s line (y 4910) continues west past x 6600 (a small jog to y 4935) to a pad
  at about (6300,4930). **It is not `tc1_x1`**: the two lines run 45 px apart for
  400 px. (If they were one net the island's second AND term would be dead; that
  absurdity was the reason to look twice before joining them.)
- So the upper group's west part (x 6380-6700, y 5000-5290: two loads, a buried-contact
  box between them, gates under the thin metals) takes at least `tc1_x1` and makes
  something on the way to `fld_a_in`, `fld_y_b` or `ras_o0_alt2`. It is the next thing
  to trace here.

## The upper group's west part: first reading, not drawn (2026-11-16)

Views `fw1.png`, `fw2.png` (chip-2 stripped shot at 4x), `nor_cm.png` (class map with
`--open`), `nor_c.png`. **A reading from one class map and two views; nothing of it is in
the trace.**

- The wide rail x 6520-6580 has two diffusion boxes with contact pits under it,
  (6548,5097) and (6548,5257). By the alternation of the rails here (x 6725 carries the
  inverters' loads, x 6902 their pull-downs) this rail is VSS and the boxes are sources.
- West of the rail, between the boxes, two poly blobs (6480-6505, 5120-5140) and
  (6480-6505, 5210-5230) lie on what the class map gives as open diffusion running
  north-south at x 6480-6520; between them a small box (6480-6520, 5160-5195).
  Reading: two pull-downs with a common output node between them: a 2-input NOR.
- Its inputs: the upper blob is the foot of the poly from the pad (6447,5045), which is
  `tc1_x1`; the lower blob is the foot of a poly that comes up x 6425-6445 from the
  south (below y 5290, not followed; the gate line of the lower inverter, `fld_b_in`,
  passes there along y 5345).
- Its output: a poly along y 5172-5188 leaves the box both ways: east under the rail to a
  block (6648-6680, 5172-5195) that the class map gives as poly over a channel (the load,
  under the thin metal x 6660, towards the VCC box at x 6705-6755), and west along
  y 5175 past x 6400 (a poly along y 5170 is seen further west turning north at x 6260
  and west along y 5040).

If that reading holds the block makes NOR(`tc1_x1`, something) and sends it west, away
from the selector: it would not be the source of `fld_a_in`, `fld_y_b` or `ras_o0_alt2`
after all. Those three then come from further west or north (pads at x 6300-6500,
y 4780-4930), where the field of vertical polys x 6050-6400 passes.

## `fld_a_in` and `fld_y_b` traced to a gate group west of the island (2026-11-16; drawn, partial)

Views `w1a.png`, `w2m.png`, `w2a.png`, `w3c.png`, `w3a.png`, `w3m.png`, `w4.png`, `w5cm.png`
(class map), `jog.png`, `eq10.png`; overlay check `tcw_chk.png`.

Both lines go north-west to one gate group at x 6380-6700, y 3880-4220, down two of the
vertical polys that cross the six bus metals at y 4470-4745:

- `fld_a_in`: inverter gate, north along x 7034, west along y 4915, a jog to y 4937 under
  the rail x 6520-6585 (checked at 4.4x, `jog.png`), west to x 6320, north to a pad
  (6316,4437); metal north, west along y 4182, north along x 6276 to a pad (6272,3957);
  poly east along y 3957.
- `fld_y_b`: pad (6660,6085), poly west and north along x 6558 to a pad (6535,5848);
  metal north along x 6536, west along y 5482, north along x 6404 to a pad (6400,4870);
  poly north along x 6405 to a pad (6405,4437); metal north to a pad (6400,4180).

The gate group, as far as drawn: under the rail x 6505-6560 one diffusion column with
three gates (class map: poly over channel at y 3986-4004, 4031-4052, 4126-4143, diffusion
between; two contact pits to the rail at y 4078 and 4100). From the extraction:

    fld_a_in : pulled to the rail through two gates in series, rst_ck AND tcw_b
    fld_y_b  : pulled to the rail through one gate, tcw_c

With loads (traced by `tcw`, run 2, 2026-11-17, in `trace/tcw.txt`; `fld_a_in` has a third pull-down there, gate `tcw_o3820`) and the rail being VSS: `fld_a_in` = NAND(`rst_ck`, `tcw_b`),
`fld_y_b` = NOT `tcw_c`. (2026-12-22: `fld_a_in` has a fourth pull-down, gate `rst_c`, under the thin metal
x 6464-6476, which run 1 and `tcw` both missed: Run 2, piece `grp`.) The three inputs arrive on pads with thin metals from the
north: `rst_ck` pad (6400,4005), metal x 6403 to y 3786, and a poly on west along y 4000;
`tcw_b` pad (6455,4045), metal x 6465 (not followed); `tcw_c` pad (6318,4135), metal
x 6319 to y 3740, and a poly on west along y 4130. They end in the next rows of the same
untraced region (x 6200-6700, y 3600-3800).

**AMB-014** (assumptions): the rail is VSS; both nodes have loads (candidates east of the
rail); the buried contacts that tie `fld_a_in`'s poly to the node above the series pair
and `fld_y_b`'s pad poly to the node below the third gate; the node above the series
pair is cut off from the rail contact at y 3905 (a strip of field at y 3948-3956 in the
class map); a 12 px dark spot on the rail at (6548,4188) is not a contact.

So the chain for the comparator's bit-0 input in interlace sync and video now reads, as
extracted: `tc1_g` = NOT `fld_a_in`; `fld_a_in` pulled low by `rst_ck` AND `tcw_b`; and for
row address bit 0 (R9 bit 0 set): `ras_o0_alt1` = `rc0_n` XOR `fld_y_b`, `fld_y_b` pulled
low by `tcw_c`. **`rst_ck`, `tcw_b`, `tcw_c` are the open ends**, and the whole region
west of the island (x 6200-6700, y 2500-4450) is untraced logic: it has to be taken as a
block, not chased line by line.

(The "Not done" of run 1, "everything under Followed, not drawn; the routing field y 4720-4990", is closed:
`tc2`, `tcw`, `tc1` and `tl6` drew those since. The current list is at the top.)

## Note from `tc1` (coordinator, from the 2026-11-17 handoffs)

The thin metal that arrives from the north along x 6621 and ends at about (6622,5006) is
`ck_a`, the input of the inverter `tc1_o4280` (`notes/blocks/tc1.md`). What it lands on in
this block's upper group is the source of that input.

## Note (coordinator, from the handoffs of 2026-11-17/18)

The east ground rail ends at y 6036, not y 6110 (the trace is fixed: e1a1151, by `tc2`); bare ground
at y 6042-6096. `fld`'s VCC rail is joined by metal to `tcw`'s, its VSS rail to `tc1`'s (AMB-014).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `rst_ck` is `rst_ck` (`eof` run 2, firm).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn.

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- "`cnt_la_a` (old name) is the open end": closed. It is `rc0_q_buf`, the row counter's bit 0 buffered (`mra` run 9, 2026-12-11, R8), so the first cell's
  input `rc0_q_buf_n` is NOT `rc0_q_buf`, and `fld_b_in` = (NOT `rc0_q_buf`) XOR `tc1_g`.

## Run 2 (2026-12-22): the seven `?` items read at their places; R19, R23, R32 for this package

Survey: `tools/undrawn.py 6250 3880 7100 6200 --cell 125` (no `TRACE`) and three views with every trace outlined
(`cache/scratch/fld/s_low_m.png`, `s_low_c.png`, `s_up_m.png`): nothing with a transistor is undrawn. The work was
the `?` items. Text maps below are `tools/fld_map.py LAYER X0 Y0 X1 Y1 2` (brightness and colour class per 2 px;
written this run); numbers are `tools/px.py`. No connection changed in the run: `tools/sameconn.py 40ab40a6` and
`tools/t.sh fld sameconn.py 40ab40a6` both end `connections identical` after all of it.

### Piece `inv`: the two inverters' load ties and pull-downs (x 6700-7050, y 4990-5290)

Views `inv_q.png` (four shots, 2.1x), `inv_tieU.png`, `inv_tieL.png` (5.5x); overlay `ov_inv.png`.

- **Build**: the tie box lies under the plate's south edge (no separate tail is seen: the box's north band is the
  plate's edge); the output band leaves the plate eastwards and a hooked arm comes down x 6830-6848 beside the box
  and ends level with its south edge. Box centre x 6806-6818; arm x 6834-6844; between them x 6820-6832.
- **Lower tie, `B 6793,5230:6827,5257`: firm.** It lies under the widened VCC metal (metal's north edge y 5240,
  east edge x 6838), so the clean shot is protected here and shows field as pink (rows y 5254-5258 at x 6830-6846,
  class `p`). `fld_map.py acid1b 6786 5222 6858 5258`: on the rows y 5236-5242 the box centre (x 6806-6816,
  196-206/156-169/111-139), a weak line at x 6818-6822 (133-152/121-150/97-123), a cream sliver x 6824-6828
  (188-198/138-159/90-126: green 33-48 over blue, where pink has them equal), a fainter line at x 6830
  (151/148/120) and the arm (192-207/158-171/116-131). The box's field-facing sides on the same rows are 6 px of
  80-102/48-50/48-68 (west, x 6798-6802) and 8 px of dark (south, y 5246-5252). So nothing between the centre
  and the arm is as dark as an outline, and nothing is pink (`px.py row 5238 6786 6860 2 acid1b,acid,metal,metal1`).
  Chip 2's stripped shot has the same three bright cells (`fld_map.py acid`, same rectangle).
- **Upper tie, `B 6793,5100:6827,5127`: firm**, as the same build 130 px north, in the open. Both metal shots: one
  flat dark band x 6822-6830 (10 px) between centre and arm, no lighter middle; chip 2's stripped shot: dark
  x 6822-6826, a dim sliver at x 6828, dark x 6830-6832; no field colour (field beside the box is green there,
  brightness 128-135). Weaker than the lower one by itself (trap 46): it rests on the copy.
- R32(d): nothing leaves either plate or box beyond the tie (field south of the upper box, y 5125-5150).
- **R23, none**: `px.py row 5086 6856 6990 3 metal,metal1,acid1b` (and `row 5216`): the gate row's west end
  x 6868-6880, the column's west edge line x 6892-6897, channel, two lines at x 6931 and x 6940, then open poly to
  x 6988 with no edge line across it in either metal shot (chip 2 149-168, chip 1 121-172). No second patch.
- **Geometry**: the column under the rail is x 6894-6940 (the edge line x 6892-6897 runs from y 5068 to y 5148 in
  `fld_map.py acid1b 6866 5036 6950 5150 2 --r 0` and in chip 1's metal shot; west of it under the rail's margin is
  the gate row's end over field). Drawn x 6878-6932 by run 1; redrawn, W 54 -> 46. Contacts moved onto their rings
  ((6913,5124), (6913,5254)). The diffusion under `tc1_i`'s buried contact is drawn 6 px under the island's input
  poly, whose end it had only touched (x 6992).

### Piece `xor`: the two XOR copies' output ties and the pad between them

Views `xor_fx.png` (4.6x), `xor_fy.png` (4.4x), mosaics `xor_mos_acid.png`, `xor_mos_clean.png`,
`xor_mos_metal.png` (copies b2 and b3 of `cdp1`, then `fx`, `fy`); overlays `ov_fx.png`, `ov_fy.png`.

- **Run 1's boxes were in the wrong place.** They stood on the cell's `ne` diffusion (y 5434-5458 and y 5781-5805).
  The comparator's box is `cdp1_nor`'s `B 9234,3652:9266,3682` with a tongue of `ne` up into it
  (`D 9238,3658:9262,3700`), which at the two copies is (6653-6685, 5410-5440) and (6653-6685, 5757-5787); and
  that is where both copies have a heavy-outlined box at the end of the arriving poly, the same picture as the
  comparator's copies in the three mosaics. Redrawn there with the tongue: `B 6652,5411:6682,5437` and
  `B 6654,5760:6686,5784`. Same nets.
- **First copy (`fx`, under `ras_o0_alt1`'s thin metal): firm.** `px.py col 6665 5336 5440 4`: the poly from the
  row y 5345 is salmon without a break in the clean shot (225-239/150-174/105-123, y 5352-5404); the box's north
  band 88-124 (y 5412-5416); centre 207-209/157-168/125 (y 5424-5428); the line to the diffusion only 149/124/90
  (y 5432); diffusion 198/176/135 (y 5440). `fld_map.py metal 6636 5415 6700 5449` and `... acid ...` agree row
  for row with the master's (`fld_map.py metal 9217 3657 9281 3691`): centre x 6658-6674, y 5421-5431; south line
  5 px in the metal shot and half-dark only in chip 2's stripped shot.
- **Second copy (`fy`, in the open): firm, on the build.** `fld_map.py metal 6636 5736 6700 5812`: neck from the pad
  x 6660-6678 (walls x 6654-6658 and x 6680-6686), box's north band y 5756-5766 (10 px), centre x 6662-6678,
  y 5768-5776, south line y 5778-5784 (6 px; chip 2's stripped shot 5-8 of 31, darker than at `fx`, where the thin
  metal's ghost lightens it). That line is in line with the `ne` diffusion's top edge line on both flanks
  (`px.py col 6700 5764 5796 2`: dark y 5775-5783), so the box has no south wall of its own. Below the box's east
  half lies the cell's narrow passage, below its west half the wide part of `ne`. The clean shot is inverted here
  (trap 28) and was not used.
- **The pad (6662,5715): firm poly**, `P 6646,5698:6688,5738`. `fld_map.py acid 6630 5660 6700 5746`: closed walls
  west (x 6648-6656), east (x 6680-6690) and north (y 5698-5704), interior poly-coloured, one neck south
  (x 6660-6678; run 1 had it 7 px west). North of the pad under the thin metal the clean shot is pink
  (`px.py col 6665 5650 5712 4`: 186-193/118-129/127-132): field, no poly (trap 32).

### Piece `grp`: the three pull-downs under the rail x 6505-6560 (y 3940-4200)

Views `grp_n1.png`, `grp_n3.png` (3.1-3.4x, every trace), `grp_n1z.png` (6x), `grp_n3z.png` (5.5x); overlay
`ov_n3.png`.

- **`fld_y_b`'s tie onto N3: firm, redrawn** (`B 6446,4160:6486,4190`; run 1 had it 10-20 px west).
  `fld_map.py metal 6412 4150 6512 4204` (and `acid`): pad (6400,4180), poly east x 6426-6444, the box (west wall
  x 6446-6456, centre x 6458-6470 / y 4170-4184, east wall x 6472-6483, top wall y 4156-4168, bottom y 4184-4190),
  then the diffusion arm x 6484-6504 to the rail. What shows the entry (trap 24): the box's top outline runs
  straight on as the arm's top edge (one dark line y 4156-4158 from x 6454 to x 6510), and the arm's bottom edge
  is a diagonal from the box's bottom outline at (6486,4183) up to (6504,4171): the arm flares to the box's
  height where it meets it. The east wall is flat dark for 12 px in both metal shots (52-76 and 33-55, no lighter
  middle: `px.py row 4170 6464 6492 2 metal,metal1,acid`); a certain two-net gap beside it (gate 3's south edge,
  field, the box's top: `px.py col 6464 4140 4166 2`) is 20 px with a lighter middle in both. No thin metal is
  near (the metal x 6465 ends on the pad (6455,4045)). The arm is y 4160-4176 at the rail (run 1: y 4160-4195);
  south of its diagonal is field, continuous with the field south of the group.
- **N3 under the rail ends at y 4176**, not y 4195: `fld_map.py acid1b 6476 4104 6580 4212 3`: gate 3 y 4127-4141,
  N3 y 4148-4172, a dark line y 4176-4179, then pink (field under the rail) to y 4200. Redrawn. **The spot
  (6548,4188)** (AMB-014) lies on that pink, with no green hole: not a contact.
- **N1 is cut off from the rail contact above it** (AMB-014): under the rail the clean shot is pink at y 3936-3948
  and has N1's edge line at y 3950-3954 (`fld_map.py acid1b 6484 3944 6576 4124 3`).
- **`fld_a_in`'s tie onto N1: firm, redrawn under the thin metal** (`B 6450,3946:6482,3974`; review round 1,
  finding 2; before the review it stood as `?B 6481,3947:6510,3986` on the plain cell). Ambiguities, 1.
- **A fourth pull-down of `fld_a_in`, gate `rst_c`, t (6475,3912)** (review round 1, finding 1; W/L 30/18).
  A diffusion strip lies under the thin metal x 6464-6476 from y 3882 to the tie box. Evidence:
  `px.py col 6470 3866 3982 4 acid1b,metal,metal1`: the clean shot under the metal is tan at y 3886-3902
  (197/174/144, 193/179/142) and y 3934-3942 (204/173/141, 192/183/138), and where `tcw`'s `rst_c` row (y 3903-3921,
  `trace/tcw.txt`, drawn to x 6495 and gating nothing until now) crosses it, channel-bright (247/150/128 to
  241/191/143); the control `col 6403` (the metal of `rst_ck`, 60 px west, same rows) is pink (196-203/115-120/
  128-132) and the row under it 201-221/124-176/99-123. Chip 2's and chip 1's stripped shots have the same column
  (`px.py row 3892` and `row 3938 6444 6516 3 acid,acid1`: 188-193/161-177/111-126 at x 6468-6480 against
  118-123/151-161/81-88 on the field under the rail's place at y 3938). The strip is x 6460-6490 (`fld_map.py
  acid1b 6440 3924 6512 3992 2`). **Its north end is VSS**: at y 3884-3898 it runs east through the gap between
  the two metals into `tcw`'s land `D 6500,3870:6560,3925` (contact (6535,3905)). `fld_map.py metal 6440 3862 6520
  3992 2`: the dark band east of the thin metal is 6 px (x 6482-6486, the metal's own edge) on the rows y 3886-3894
  and 14 px (x 6482-6494, with the strip's edge line) on the rows y 3936-3948; the gap cell (6490-6504, 3886-3894)
  is 170/137/75 in chip 2's metal shot and 170/123/96 in its stripped shot, as N1's plain cell at y 3978
  (175/140/87; 170/126/97), where the cell at y 3940 is olive (145/141/87; 101/84/57) (`px.py col 6496 3862 3990
  3 metal,metal1,acid,acid1b`). **Its south end is N1**: south of the gate the strip runs into the tie box (one
  dim line y 3944-3950 between them in the clean shot, 96-120, not pink: the box's north wall). Views `f1_q.png`,
  `f1_acid.png`; overlay `ov_fix1.png`.
- **The thin metal over all this is `tcw_b`, passing without a contact**: it keeps its width, the clean shot under
  it is plain tan with no hole, and the dark blotch at (6468-6472, 3890-3898) in chip 2's metal shot is not in
  chip 1's (112-156 against 200-229). Drawn north to y 3880; `?M` for y 3966-4000 (Ambiguities, 2).
- **R23** (corrected 2026-12-22 after review round 1: the bullet said "nothing that changes a connection" and
  "no further unit lies west of the rail"; the fourth pull-down above is one, and the plain cells are the
  column's own diffusion, drawn `D 6488,3956:6504,4070`: the pull-downs of gates 1 and 2 are 72 wide):
  east of the rail is `tcw`'s (drawn, reviewed there). West of it
  the gate rows cross a strip x 6488-6506 between the thin metal's edge band and the rail: `px.py col 6497 3940
  4070 4 metal,metal1,acid`: poly (orange: blue 56-65 in chip 2, green 83-97 in chip 1) at y 3996-4014 and
  y 4040-4058, plain (blue 78-94, green 109-119) at y 3958-3986 and y 4022-4030. Whether the plain cells are the
  column's own diffusion (then the pull-downs are 72 wide, not 60) or field is not decided: chip 2's stripped
  shot is red over green beside a thin metal on any ground (trap 40) and the clean shot shows gap colours. No
  further unit lies west of the rail (pads and the thin metal only).
- **R32 (a), (b)**: the rows of gates 1 and 2 and `fld_a_in`'s row are poly on both sides of the thin metal
  x 6465 at one height (`px.py pt 6446,4004 6446,3962 6497,4004 6497,4048 metal,metal1`: orange at each; plain at
  (6446,4026) between the rows).

### R19 for this package

`tools/opendiff.py 6250 3880 7100 6200` lists 19 groups, the largest 632 px2, every one a strip 9-16 px tall in a
gap between bus metals or a sliver beside a rail (trap 3), and **none of the open diffusions that are drawn**
(the XOR copies' `ne`, the inverters' output bands): by the item's own precaution the tool does not see open
diffusion here, as in the top-left logic. What run 2 can say instead: each of this package's units was read in
chip 2's two shots in the four-shot views above, and the three survey views with every trace outlined show no
outlined area without a drawn shape. The areas this package calls field from a colour are under metal (pink in
the clean shot): the strip above N1 and the ground south of N3 under the rail.

## Ports

`ports.d/fld.txt` (written in run 2) is the table; `tools/ports.py --prefix fld`: 5 meetings (`rst_ck` and `tcw_c`
with `tl6` at the pads (6400,4005) and (6318,4135), `fld_b_in` with `tc2` at (6560,5345), `vss` with `tc2` at
(6902,4990), `rc0` with `mra` at (11700,12458)), names, layers and directions agreeing. `tools/openports.py
--prefix fld`: 1 open end (`tcw_b`, the thin metal at (6470,3880): the metal north of there is `tcw`'s).

| Net | Layer | Where | Direction | What |
|---|---|---|---|---|
| `tc1_g` | P | 6978-6996, 4958 | out | upper inverter's output, at the pad (6985,4958): to the island (`ras`, `tc1`) |
| `tc1_i` | P | 6996, 5170-5186 | out | lower inverter's output, buried contact onto the island's input poly |
| `fld_b_in` | P | 6560, 5336-5354 | out | first XOR copy's output and the lower inverter's gate; on west to `tc2`'s NOR |
| `ras_o0_alt1` | P | 7078, 5294-5312 | out | second XOR copy's output, to the selector (`ras`) |
| `fld_a_in` | D | 6560, 3960-3974 | ? | N1, east side of the rail: `tcw`'s load and third pull-down |
| `fld_y_b` | D | 6560, 4156-4176 | ? | N3, east side of the rail: `tcw`'s load |
| `rst_ck` | M, P | 6403, 3786; 6383, 4005 | in | gate 1: thin metal from the north, and `tl6`'s row from the west |
| `tcw_b` | M | 6470, 3880 | in | gate 2: thin metal from the north (not drawn beyond) |
| `tcw_c` | M, P | 6319, 3740; 6300, 4135 | in | gate 3: thin metal from the north, and `tl6`'s row from the west |
| `rc0_q_buf_n` | M | 11088, 6940 | in | onto `wl`'s metal (inverter I1's output) |
| `rc0_n` | P | 11025, 7432 | in | `wl`'s inverter I2, output poly |
| `rc0` | P | 11025, 7495; 11700, 12458 | out; in | `wl`'s inverter I2, input poly; `mra`'s row r10 |
| `vss`, `vcc` | M | the ends of the six rail pieces | - | see the file |

`rst_c` enters on `tcw`'s own row (`trace/tcw.txt`, `P` to x 6495 along y 3912): no port, the row's end is the gate.

## Ambiguities

1. **The tie of `fld_a_in`'s poly row onto node N1: settled 2026-12-22 by review round 1** (AMB-014). Run 2 had
   left it `?B 6481,3947:6510,3986`, on the plain cell between the two metals, with two readings. The box lies
   under the thin metal, at (6450-6482, 3946-3974): `px.py col 6470 3866 3982 4 acid1b`: cream at y 3954-3966
   (190-206/158-184/118-142) where gate 1's row under the same metal is salmon (225/171/121); a heavy west wall
   x 6448-6458; a green floor fringe y 3966-3970. The plain cell east of it (6488-6506, 3958-3986) is the
   column's diffusion. Same nets as before. What rests on outline and not on colour: that the box's diffusion
   and the plain cell are one under the thin metal's east edge band (x 6478-6487, 10 px, dark on every row).
2. **`tcw_b`'s thin metal over the tie box's south wall and gate 1's row, `?M 6466,4000 y3966`** (trap 27):
   `tools/tl3_thin.py 6456 6468 3880 4040 --thr 176 --min 14`: dark in both metal shots for y 3970-3997 (28 px).
   North and south of it the body is bright; a contact pad is not there (no widening, no hole).
3. **`ras_o0_alt1`'s thin metal over the first XOR copy's inner tie box, `?M 6663,5450 y5500`** (trap 27; review
   round 1, finding 6, which named the 12 px bar at y 5409-5420 over the output tie; that one is a bar and the
   box's centre under the metal is protected cream, 201-206/146-160/116-120). On the centre line x 6661-6665 the
   metal is dark in both metal shots for y 5450-5498 (49 px), over the cell's box `B 6639,5461:6667,5495` (cell
   coordinates shifted) and its poly row; the clean shot on that line is dark too (52-85/25-51/28-37). East of
   the line (x 6669) both metal shots have a bright body at y 5467-5482 (200/160/81; 218/169/70) and the clean
   shot is protected salmon (216-233/130-149/91-97): the metal is probably there, half over the box's east wall.
   `tools/eof_edgepair.py 6657 6669 5445 5505` finds the west line on every row and the east one on 8 of 61
   (chip 2) and 1 of 61 (chip 1). Marked; the nets are the same either way unless the metal ends on the box.

## Review

**Round 1: full review, 2026-12-22**, one fresh reviewer, of run 2's three pieces (`inv`, `xor`, `grp`) at commit
b23bcc7c; images `cache/scratch/fld/review-1/` (27). Told to suspect: the two inverters' load ties (the upper one
rests on the copy), the XOR copies' boxes moved 22 px, N3's tie and N1's `?B`, the pull-down column's west edge,
the gate rows' positions, the ports. It read every tie and junction at 4x or more in two or three shots with
`px.py` profiles, checked both XOR copies by overlay against the comparator's, and looked for undrawn units.

1. **An undrawn diffusion strip and transistor under the thin metal x 6464-6476** (y 3882-3970; gate `tcw`'s
   `rst_c` row): **changes a connection. Confirmed** (profiles and maps in piece `grp`): drawn
   (`D 6460,3882:6490,3972`, `D 6484,3884:6502,3898`); one transistor more, gate `rst_c`, `vss` <-> `fld_a_in`;
   `fld_a_in` = NOT(`rst_c` OR (`rst_ck` AND `tcw_b`) OR `tcw_o3820`).
2. **N1's tie box lies under the thin metal**, at (6450-6482, 3946-3974), not on the plain cell: same nets.
   Confirmed; `B` moved there and firm, the pad `P 6483,3957:6506,3984` removed, the row ended at x 6478.
3. The column's west edge is x 6488 for y 3955-4070: geometry only. Confirmed (`fld_map.py metal 6456 3984 6520
   4090 2`); `D 6488,3956:6504,4070` added (gates 1 and 2: W 60 -> 72).
4. The cell's B metal at `fx` is drawn to y 5748 and ends at y 5690: geometry only, the cell master's (`cdp1`);
   not changed (it touches nothing: 9 px from `fy`'s metal); in Not done and the handoff.
5. `ports.d/fld.txt` lacked `tcw_c`'s poly going west from the pad (6318,4135): added (it meets `tl6`'s port).
6. The thin metal x 6663 over `fx`'s output tie is plain `M` (trap 27). Re-read: that 12 px stretch is a bar and
   the box's centre is protected; but the same metal is dark for 49 px over the cell's inner box at y 5450-5498:
   that stretch is now `?M` (Ambiguities, 3). No net changes.

Checked and found correct by the reviewer: `inv` (both ties, the output boxes, the column's edge x 6893, no
second pull-down); `xor` (both copies by overlay, the boxes where the comparator's are, no contact hole at
`fx`'s box, field north of the pad); `grp` (N3's tie and its end at y 4176, the field above N1 under the rail,
the spot (6548,4188), the gate rows). Could not check: the joins under the two metal-edge bands at x 6478-6487
and beside the rail; `fy`'s tie rests on the build.

Made with the fixes, not asked for by a finding: `tcw_b`'s thin metal drawn on north from y 3990 to y 3880 over
the new strip (its port moved there), with `?M` for y 3966-4000 (Ambiguities, 2).

`.venv/bin/python tools/sameconn.py b23bcc7c`: `transistor after only: gate rst_c : areg_rail_r+eof_r14900+vss <->
fld_a_in`, `equation before only: fld_a_in = NOT((rst_ck & tcw_b) | tcw_o3820)`, `equation after only: fld_a_in =
NOT(rst_c | (rst_ck & tcw_b) | tcw_o3820)`, `CONNECTIONS DIFFER (3 differences)`: finding 1 and nothing else.
`tools/t.sh fld sameconn.py b23bcc7c` (without `tcw`'s row): `connections identical`.

Round 1 (at b23bcc7c): one finding that changes a connection, fixed.

**Round 2: fix check, 2026-12-22**, one fresh reviewer, of round 1's fixes (the strip and its transistor, the tie
box, the column's west part, `tcw_c`'s port, the `?M` at x 6663, `tcw_b`'s thin metal north to y 3880) at commit
f6aa7951; images `cache/scratch/fld/review-2/` (7). Told to look hardest at the strip's join to the VSS land
through the gap, its run into the tie box, the `rst_c` row as a gate across the whole strip, and any contact on
the thin metal between y 3880 and y 4000. It read each at 4x or more in the metal shots, the clean shot and the
stripped shots, with profiles, and ran `sameconn.py b23bcc7c` in both forms (the one intended transistor and
equation, nothing else). All six hold: on y 3886-3894 the strip has no east edge line in either metal shot (the
metal's own 5 px against 12 px on y 3932-3946) and the clean shot's tan reaches x 6506; the row is
channel-bright across x 6462-6486; tan with no pink between the gate and the box; no pad or hole on the thin
metal (the box is solid in both stripped shots, against the end pad's hole).

Findings, all geometry only:

1. `M 6462,4045 y3998` lay 9 px west of the metal's body (x 6465-6477 at y 4004-4026) and `?M 6466` 5 px.
   Confirmed (`f7_pad.png`); redrawn `M 6455,4045 x6471 y3998`, `?M 6471,4000 y3966`, `M 6471,3968 y3880`.
2. `tcw`'s `rst_c` row ends at about x 6504, not x 6495, and lies about 4 px south of where it is drawn:
   `trace/tcw.txt`'s, not changed (it crosses the whole strip either way); in the handoff.
3. At x 6663 the metal's body lies about 5 px east over the box and is bright on y 5466-5484, the dark being two
   bars (y 5450-5464, y 5486-5498): the `?M` is cautious. Kept `?M` (trap 27's rule for a first tracing).

`.venv/bin/python tools/sameconn.py f6aa7951`: `connections identical`. `tools/t.sh fld sameconn.py f6aa7951`:
`connections identical`.

Round 2 (at f6aa7951): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- `tcw_b`'s metal goes on north to its end pad (6468,3650), drawn by `tcw`: **`tcw_b` = NOT `tcw_c`** (`tcw` run 6). It is no open end any more, nor are `rst_ck` and `tcw_c`.
- Wherever this file says that `tcw_o3820`'s equation, or the latch, depends on an uncertain buried contact of `tcw`: that tie is firm since `tcw` run 7, and so are the equations of
  `fld_a_in` and `tcw_o3820`.
- The test that made `tcw`'s `?M` over its box firm was run at this block's `?M 6471,4000 y3966` too and is weaker there; it stays `?M` (R41).
