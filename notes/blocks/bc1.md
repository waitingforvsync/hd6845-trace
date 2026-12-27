# bc1: bottom-centre random logic, upper left part (x 7000-9000, y 14050-16300)

Trace: `trace/bc1.txt`. Scratch: `cache/scratch/bc1/`. Coordinates are metal-shot pixels.

## Status

As of 2026-12-27 07:15 +0000 (run 8: a run of Tom Seddon's loop, Claude Fable 5.2). **The region is drawn: the survey
of run 2 found nothing undrawn in it** ("Run 2", below: what the statement rests on), **Re-read item R16 is done for
what `trace/eof.txt` draws in it** ("Run 3"), **R11 for `trace/eof.txt`'s seven contacts in it** ("Run 4": all
connected as drawn; this file has no such contact), **and R12 is done for the region** ("Run 5" to "Run 8": all 38
`?` items of `trace/eof.txt` in it and this file's one are read at their own places and drawn firm). **No `?` item is
left in the region**, in this file or in what `trace/eof.txt` draws here (its own lines; the tie items of the latch cells it places here,
l15 and the upper half of l18, were uncertain until `bc3` run 8, 2026-12-27, drew firm ties on them).

- **This file's own part** (`trace/bc1.txt`, drawn 2026-11-15 and 2026-11-27; 22 transistors): the strobe driver of
  `cdp4`'s 6-bit latch row D (`bc1_ld_n` = NAND(`lp_q3_n`, `lp_q2`), `cdp4_ld6` = NOT `bc1_ld_n`, its twin
  `bc1_ld_a`), column A's decode of R8's bits 5 and 4 (`r8_b5_q_n`, `r8_b4_q_n`, `bc1_dec00_n`, `bc1_dec10_n`,
  `bc1_dec01_n`), the weak inverter `bc1_g6_out` = NOT `bc1_g6_in`, the six data lines of row D and the channel's
  metals. All nine equations are FIRM (`tools/unsure.py --equations`). No uncertain item (the thin metal of
  `bc1_dec00_n` over inverter U's tie box was `?M` from run 2 to run 8: Ambiguity 7). Run 2 re-read this part and had it reviewed whole
  (Review, rounds 2-3); the ports are in `ports.d/bc1.txt` (34 lines; no open end).
- **Run 3 (R16)**: the 41 channels that `trace/eof.txt` draws in x 7200-8850, y 14950-16300 (the west gate column
  under RL1, the units under RL3, column B) and this file's load of `bc1_ld_n`, each cut along and across its gate in
  the chip-2 shots: all are channels as drawn. Sixteen shapes resized and one added, 4 to 16 px each (nodes and
  strips drawn past their edge lines into field, mostly in column B; `trace/eof.txt` as named fixes, 915b8ff5 and
  26f746e4); no connection changed (`tools/sameconn.py`). Review round 4: no finding that changes a connection, seven
  edges moved.
- **Run 4 (R11)**: the seven contacts of `trace/eof.txt` in the region that `tools/padjoin.py --file eof` lists (a
  metal item that only grazes a contact: trap 16): the six pads of the bus lines y 14699 (`rst_c`) and y 14742
  (`lc2_w8907`) at x 7792-8641, and gate X's pad (7742,15605) under RL3's east edge. At each, the pad's own line
  arrives and no other metal does; the neighbouring bus lines pass the pads with 8-11 px of open ground between.
  **All seven are connected as drawn.** One shape resized: the metal square of gate X's pad, 9 px wider on the west
  (`trace/eof.txt`, a named fix, 22d74cc0; review round 5; `tools/sameconn.py`: identical). `tools/padjoin.py --file
  bc1`: none.
- **Run 5 (R12)**: ten boxes of the west gate column under RL1 (rail x 7294-7342), the exit box and the load tie of
  five of its six units (u15260, u15500, u15760, u15960, u16175), each a `?D` with a `?B` in `trace/eof.txt`. Each
  unit turned out to be a copy of a build whose boxes are firm elsewhere (`tla`'s unit `sg` mirrored; a cell with
  firm copies in `wl`, `tl4`, `bl0`, `sel`; `bl1`'s cell `bl1_invb`), and reads value for value as those copies along
  the cuts that decide a box, in three or four shots. **All ten are drawn firm**, each box to its ring
  (`trace/eof.txt`, a named fix; `tools/sameconn.py`: identical; no transistor's size changed). `eof_w15262`,
  `eof_w15523`, `eof_w15998` and `eof_w16218` are FIRM now. `tools/bc1_r12.py` prints one cut at several copies.
- **Run 6 (R12)**: u15100's exit box and load tie (the sixth unit of that column, `eof_w15128` = NOT `rst_n`) and the
  ties of column B's inverters U and X (9 items). u15100 is the inverter build with six firm copies in the open
  (`bl0` twice, `cdp3`, `eof`, `sel`, `r9c`/`dbus`); U's and X's tie is one build with three firm copies (`lc1`'s
  under the same kind of thin metal, `lc1`'s in the open, this file's own in column A). **All four boxes are drawn
  firm** (`trace/eof.txt`, a named fix; `tools/sameconn.py`: identical; no transistor's size changed). **The VSS arm
  over u15100's tie has no notch**: its south edge is straight at y 15072 and it covers the box's north two thirds
  without a contact; the "line across the strip" that kept the tie uncertain is that edge. `eof_w15128`,
  `eof_w15781`, `bc2_p15520` (X) and `lc3_w9947` (U) are FIRM. `tools/bc1_hits.py` lists what is drawn at each hit
  of `tools/findcell.py`.
- **Run 7 (R12)**: the load ties of column B's units V, W and Y (7 items), all under the thin metal x 8637-8650.
  V's and W's are the two ties of `lc2`'s flip-flop cell `lc2_ff` (firm at its placings in `lc2` and `lc3`, in the
  open); Y's is `tl3`'s tie `tn1` (firm, under the same kind of thin metal) and `sel`'s cell `sel_wr`. Each is read
  in chip 1's clean shot where the thin metal protected it and against its copies. **All three are drawn firm**,
  each box to its ring (`trace/eof.txt`, a named fix; `tools/sameconn.py`: identical; no transistor's size changed).
  `eof_w15127` (V), `eof_w15300` (W) and `eof_w16000` (Y) are FIRM.
- **Run 8 (R12, R41)**: the three stretches of `bc1_dec00_n`'s thin metal (body x 8637-8650) that were `?M`, over
  the tie boxes of column B's U (this file's), V and X (`trace/eof.txt`'s), each box as wide as the metal. Read
  against the copies of each build that no metal covers (found by runs 6 and 7), chip by chip: at V the metal's west
  edge line cuts the box's bright interior short by about 4 px on the centre rows in both metal shots; at U and X
  chip 1's clean shot is protected over the whole box and its fringed shot has the metal's east margin line across
  it, and both metal shots have the east line 2-3 px east of the open copies' on the centre rows. No pad, no hole,
  no arm. **All three are drawn `M`** (no shape moved; `tools/sameconn.py`: identical). What a line does not show is
  in "Run 8", Ambiguities. `tools/bc1_r12_m.py` is the loop over the stretches and their copies.
- **The rest of the region is other files'**: column B, the west gate column under RL1 and the units under RL3
  south of y 15600 (`trace/eof.txt`), the gate column between RL2 and RL3 (`trace/bc3.txt`), the bus lines
  y 14394-14655 (`trace/bc2.txt`), the rows and tracks west of x 7550 (`trace/busl.txt`).

## Inventory

Survey views: `cache/scratch/bc1/sv_metal.png`, `sv_acid.png` (whole block, 0.6x).

The block has three parts.

**1. Routing field, y 14050-14900 (whole width).** Not logic.
- Six horizontal poly lines at y 14089, 14132, 14175, 14218, 14261, 14304 (pitch 43),
  the data lines of `cdp4` row D (traced in part; see Logic, "Row D data lines").
- The strobe `cdp4_ld6` and its twin `bc1_ld_a` cross the field in metal (traced; see
  Logic, "Strobe driver").
- Other metal seen at the top left (`s1.png`, `o6.png`), not traced: two wide
  verticals from above at x 7770-7815 and x 7860-7905; the first joins a wide horizontal
  band y 14110-14160 that runs left to a wide vertical x 7575-7622 (which becomes RL2's
  feed, so these are VCC), the second a band y 14200-14250 that runs left to a wide
  vertical x 7662-7710 (which becomes RL3, VSS). A wide vertical x 7488-7537. A thin
  line that arrives from the left along y 14176, goes down at x 7190 to y 14285, right
  to x 7230 and down.
- Supplies: the VSS rail x 8013 of `cdp4` ends in a wide horizontal metal band
  y 14250-14305 running right to x about 8300, where rail R1 goes down (seen at 0.6x and
  2x). The VCC rail x 8228 turns right at y 14170-14240 and feeds a wide vertical
  x 8405-8465 that comes down to y 14930 and widens right into rail R2 (seen at 0.6x and
  2x; the corner at y 14925-14985 is in `t1.png`).
- A bus of 13 horizontal metal lines, y 14354 to 14873 (pitch 43.5: 14354, 14397, 14439,
  14482, 14526, 14570, 14613, 14656, 14699, 14744, 14786, 14832, 14873), x 7780-8280.
  Left ends: contacts in two columns at x about 7790 and 7830 onto horizontal polys
  arriving from the left. Right ends: most lines end on contacts at x 8250-8290 and
  continue (in poly under the rails x 8300-8560, then metal again from x 8560) towards
  x 9000. **The two lowest lines turn down into the channel: y 14832 = `r8_b5_q`
  (turns down at x 8186), y 14873 = `r8_b4_q` (turns down at x 8143)** (traced, `t1.png`).
- Vertical metals x 7000-7760 crossing the field (bundle continuing from the left bus
  field), not examined.

**2. Right gate group, x 7850-8960, y 14900-16300.**
- Wiring channel x 7860-8250: vertical metal tracks at x 7882, 7924, 7969, 8012, 8056,
  8098, 8143, 8186, 8229 (measured), horizontal polys under them into the gates.
  Tracks 8012-8229 are traced as far as they serve column A. Not traced: track 7969
  (from a contact at (7880,14910) via a horizontal at y 14912, down the whole channel to
  a contact at (7968,16300)); track 8012 below y 15865 (starts at contact (8012,15865)
  on a poly going left along y 15865); tracks 7882 (from contact (7880,15510)) and 7924
  (from contact (7925,15700)).
- Rail R1 = VSS, x 8336-8384. Rail R2 = VCC, x 8510-8558. Rail R3 = VSS, x 8686-8731.
- **Column A** (between R1 and R2), top to bottom: gates 1-6, y 15070-15990 (traced).
  Below, y 16000-16300 and on below the block: a different, wider gate structure under
  R1 (diffusion x 8300-8395, polys at y 16032, 16107, 16125, 16170, 16215) with loads at
  x 8430-8500 (not traced; it continues below y 16300).
- **Column B** (right of R2, x 8560-8900): dense. Loads hang on the right side of R2
  (poly blocks at x 8570-8620: y 14975-15050, 15105-15140, 15450-15520, ...), pull-downs
  under and right of R3, horizontal polys going right to contacts on vertical metals
  x 8790, 8837, 8881, 8925. A thin vertical metal x 8642 runs down the whole column
  between R2 and R3 (it is `bc1_dec00_n`). Only its first gate is understood (see Logic,
  "inverter A, seen not traced").
- Right of x 8900: vertical tracks at x 8925, 8967, ... (boundary with `bc2`), not
  examined.

**3. Left gate group, x 7100-7860, y 14950-16300.**
- Rails (traced where used): RL1 = VSS, x 7296-7345 (comes from a wide vertical
  x 7380-7430 above y 15020; not drawn); RL2 = VCC, x 7470-7520 (top at y 14935, fed
  from the right by a wide horizontal band y 14933-14976); RL3 = VSS, x 7640-7692.
  RL2 is VCC because the loads hang on it; RL1 and RL3 carry the pull-down sources.
- **Right part, upper (x 7520-7860, y 14950-15600): strobe driver (traced)**: two
  strong inverters (`bc1_drv`, y 14978-15163 and 218 lower) and the NAND under RL3
  (y 15400-15600).
- **Left column, upper (x 7200-7520, y 15030-15560)**, between RL1 and RL2, the same
  style as column A (seen in `L2.png`, not traced): an inverter at y 15032-15146 (VSS
  contact (7310,15050), gate poly y 15077-15095 from the left, output buried contact
  7238-7283 x 15109-15146 with a poly going left, load block 7411-7461 x 15085-15146,
  VCC contact (7492,15100)); a 2-input NOR at y 15159-15359 (VSS contacts (7310,15180)
  and (7310,15335), gate polys y 15207-15226 and y 15292-15311 from the left, shared
  output node between them, tall load poly 7395-7435 x 15231-15322, VCC contacts
  (7490,15215), (7500,15255)); a wider structure at y 15400-15560.
- **Lower part (x 7190-7860, y 15570-16300)**: dense, large gates (`LL_a.png`, stripped
  shot at 1.5x). Not traced. `lp_q3_n` and the tap of `lp_q2` enter it as polys
  going left from (7838,15820) and (7880,16252).
- Wiring between the two groups (x 7700-7990): verticals x 7727 (from a contact at
  (7745,15610)), x 7795 (contact (7793,15655) down to contact (7793,15865)), x 7838
  (contact (7838,15915) to contact (7838,16080)), x 7925 (from contact (7925,15700)
  down past y 16300), x 7969; a poly along y 15860 from the contact (8012,15865) left
  past (7793,15865) (`m1.png`).

## Logic

### Strobe driver (traced)

```
bc1_ld_n = NAND(lp_q3_n, lp_q2)      gate under RL3, y 15442-15598
cdp4_ld6 = NOT bc1_ld_n                      inverter cell 2 (y 15196-15381)
bc1_ld_a = NOT bc1_ld_n                      inverter cell 1 (y 14978-15163)
```

So the row D latches of `cdp4` are transparent while `lp_q3_n` and `lp_q2`
are both high, and `bc1_ld_a` is an identical, separately buffered copy.

- **NAND.** VSS contact (7674,15560) on RL3; diffusion column x 7637-7752 (corrected 2026-12-19, run 2: it was
  drawn x 7637-7699, the width of RL3; the stack runs on east of the rail, "Run 2", piece `w`) crossed by
  band 2 (y 15514-15534, input 2, next to VSS) and band 1 (y 15467-15486, input 1,
  next to the output); output node y 15442-15464. Load: poly block 7523-7567 x
  15404-15483 over the strip y 15441-15481, land contacted by RL2 at (7485,15462), gate
  tie by a buried contact 7580-7610 x 15402-15436 on a bump above the strip. The output
  node runs right to a buried contact 7723-7772 x 15417-15453, poly to a pad, contact
  (7795,15435) to a vertical metal x 7795 (y 15076-15447) that feeds both inverters.
  - input 1: pad and contact (7838,15477), metal x 7838 down to contact (7838,15820),
    poly going left along y 15822 (followed to x 7750).
  - input 2: contact (7880,15522), metal x 7882 down past y 16300; on the way a contact
    (7880,16252) to a poly going left along y 16258.
- **Inverter cell `bc1_drv`** (two copies, 218 apart). One active area under and right
  of RL3 (7546-7758 x 15059-15163 in cell 1) contacted by RL3 at (7663,15131). An
  S-shaped gate poly (pad at (7795,15086) under the metal x 7795; band y 15075-15098
  across the top, down the left side x 7604-7634, band y 15111-15140 along the bottom
  to x 7532) separates the source (the land with the contact and a strip along the
  bottom) from the drain (a strip above the top band, y 15059-15075, plus the block
  7546-7600 x 15052-15111 left of the gate). Extracted W/L about 250/26. Load: a wide
  poly block 7540-7632 x 15006-15050 between the drain block and a VCC diffusion band
  above it (y 14978-15000, joined to a land contacted by RL2 at (7492,15005); in
  cell 2 contacts (7492,15215), (7500,15255)); current flows vertically, W/L about
  54/44. Two buried contacts sit on the drain strip: the left one (7618-7660 x
  15020-15060) ties the load gate, the right one (7717-7771 x 15028-15063) holds a
  poly patch.
  - Cell 1 output: a poly from the left buried contact goes up at x 7648 and left
    along y 14961 (under the RL2 feed) to a contact at (7338,14958); metal x 7338 up to
    y 14803, right to x 7427, up to y 14627, right to x 7448, up through the routing
    field (followed to y 14050; continues). The right buried contact of cell 1 has no
    wire (measured: no poly and no contact between it and the strobe metal).
    The corner of this poly (x 7610-7640, y 14950-14963, in the open between the RL2
    feed and RL3) was checked by a colour grid in both stripped shots: poly-coloured
    all the way, field-coloured just below it.
  - Cell 2 output: poly from the right buried contact to a contact at (7838,15260);
    metal x 7838 up to y 15045, left to x 7795, up to y 14913, left to x 7752, up to
    y 14283, right to x 7947, up into `cdp4` (`cdp4_ld6`). Cell 2 has no poly on its
    left buried contact other than the load gate.

**Believed, not traced:** `bc1_ld_a` goes up the bundle left of `cdp4` to the strobe of
its 8-bit row C latch (`bc1_ld_a`), so that rows C and D form one 14-bit register loaded
by one event; `cdp4.md` reports a contact near that strobe line at (7557,12975). The
six data lines of row D arrive on the poly lines y 14089-14304 (below).

### Source of `lp_q3_n` (seen at 2.3-2.9x in `n1.png`, `n2.png`; NOT traced)

Recorded so the next agent can start here; none of it is in the trace.

- The poly y 15818-15831 from the pad at (7838,15822) runs left to x about 7735 and ends
  against a narrow outlined strip (7706-7730 x 15790-15855) that continues the
  diffusion under RL3: taken to be a buried contact onto node N1, so `lp_q3_n`
  would be the output node N1 of the gate under RL3 at y 15745-15945.
- Under RL3 (diffusion x 7660-7708), top to bottom: VSS contact (7677,15745); poly A
  y 15768-15790; node N1 y 15792-15855; poly B y 15858-15877; node N2 y 15880-15899;
  poly C y 15901-15919; VSS land with contact (7672,15945). Read as
  N1 = NOT(A OR (B AND C)), if N1 has a load (not found yet).
- Poly B is the long poly along y 15860 that carries contacts at (8012,15865) (metal
  x 8012 going down) and (7793,15865) (metal x 7795 up to a contact at (7793,15655));
  it continues left of RL3 to about x 7527. Poly C comes from the contact (7838,15915)
  (metal x 7838 down to a contact at (7838,16080)).
- Poly A (y 15759-15790) runs left from RL3 to about x 7523, the edge of a large VCC
  land under RL2 (7475-7521 x 15723-15852, long contact). Between RL2 and RL3 there are
  poly blocks at 7525-7577 x 15724-15742, 15757-15776, 15800-15814, 15823-15842 and a
  poly pad with a metal contact at (7552,15872). So poly A is probably the output of
  another gate whose load sits there: two gates feeding each other, i.e. a latch. This
  is where the flip-flops of the strobe timing are.

### Row D data lines (traced in part)

Six poly lines at y 14089, 14132, 14175, 14218, 14261, 14304 from x 7000 eastwards.
Line 1 ends on the foot contact of `mac13` at (8075,14084). Line 2 steps up at
x 8118 to y 14087 and ends on the foot contact of `mac12` at (8463,14083). Lines
3-6 (`mac11`..`mac8`) step up in the same nested way (x 8150-8200) and continue
right past x 8500, in order, presumably to `mac11`..`mac8` (not followed). Each
line also has a contact to a vertical metal that arrives from above and ends on it:
(7188,14091), (7230,14131), (7274,14172), (7317,14217), (7361,14260), (7405,14304).
The lines continue left past these contacts to x 7000. Which end drives them is not
known.

### Column A (traced)

Structure of every gate: VSS contact on R1, the diffusion column under the rail crossed
by one or two horizontal gate polys that arrive from the channel, the output node
below them; from the node a diffusion strip runs right through a depletion load (poly
block 8448-8500, strip under it) to a land contacted by R2; the load gate is tied to
the strip by a buried contact on a hook-shaped bump (above the block; below it in
gate 6). The node also runs left to a buried contact (x 8271-8308) into a poly line
that goes to a contact on a channel track.

| Gate | y | Function | Inputs (track) | Output (track) |
|---|---|---|---|---|
| 1 | 15072-15196 | `r8_b5_q_n` = NOT `r8_b5_q` | s0: x 8186 above y 15089, x 8229 below; contact (8229,15128) | x 8186, y 15160-15617, contact (8186,15172) |
| 2 | 15203-15327 | `r8_b4_q_n` = NOT `r8_b4_q` | s1: x 8143, contact (8143,15262) | x 8098, y 15291-15739, contact (8098,15303) |
| 3 | 15335-15507 | `bc1_dec00_n` = NAND(`s1_n`, `s0_n`) | contacts (8098,15390), (8186,15433) | x 8056 up to contact (8056,14960) |
| 4 | 15507-15677 | `bc1_dec10_n` = NAND(`s1`, `s0_n`) | contacts (8143,15563), (8186,15605) | contact (8056,15652), metal left to x 8012, up to y 14913, right to contact (8100,14913) |
| 5 | 15676-15855 | `bc1_dec01_n` = NAND(`s1_n`, `s0`) | contacts (8186,15738), (8229,15780) | contact (8186,15823), metal to x 8143, down to y 16170, left to x 8056, down out of the block |
| 6 | 15853-15990 | `bc1_g6_out` = NOT `bc1_g6_in` | x 8143 from below the block, jog at y 16260 to x 8186, contact (8186,15910) | contact (8229,15956), x 8229 down to contact (8229,16107) on a pad; the pad's row leaves along y 16121-16139 into `eof`'s latch `lat18` (corrected 2026-12-19, run 2: a poly drawn east from the pad along y 16107 lay on field) |

- In each NAND the input nearer VSS is the first one listed.
- Low when: `dec00_n` s1=0,s0=0; `dec10_n` s1=1,s0=0; `dec01_n` s1=0,s0=1. There is no
  gate for s1=1,s0=1 in this column.
- Loads: gates 1-5 W/L about 26/52; gate 6 about 33/78 (weaker). Pull-downs (run 2): the inverters' 44-50/22, the
  NANDs' 66/22 (their stacks are wider than the rail: "Run 2", piece `w`).
- Where the outputs go (traced): `bc1_dec00_n`: poly from (8056,14960) right along
  y 14960, up at x 8255, right along y 14913 under R1 and the R2 feeder to a contact at
  (8642,14910) on the thin vertical metal x 8642 that runs down column B (it has no tap there and ends on the pad
  (8643,17560): `eof` run 126). `bc1_dec10_n`: poly from (8100,14913) right, up at
  x 8210, right along y 14870 under R1 to about x 8500, where it runs on east under the VSS band without a contact to the
  pad (8792,14870) (`eof` run 127).

**Believed, not traced:** a 2-to-4 decode of a two-bit register field that arrives on
the bus from the left (the widths suggest one of the two-bit fields of R8 or R10, but
the two bus lines have not been followed to a register).

### Inverter A at the top of column B (seen, not traced)

y 14940-15060. VSS contact on R3 at (8715,14965); gate poly y 14988-15009 from a
contact at (8838,14998) on the vertical metal x 8837; output node under R3 (y
15009-15033) runs left to a load at x 8572-8603 against R2 (VCC land 8515-8565 x
15008-15058) and right to a buried contact at 8768-8795 x 15025-15054, from which a poly
leaves right along y 15042 (seen to x 8892). The load's gate tie is a box at 8616-8651
x 14977-15006 that lies under the thin metal x 8642: whether that box is a buried
contact or a metal contact from x 8642 was not settled, so the gate is not in the trace.
The vertical x 8837 has further contacts at about y 15127, 15300, 15455, 15520.

## Ports

| Name | Layer | Where it crosses | Direction | What |
|---|---|---|---|---|
| `cdp4_ld6` | metal | x 7947, north of y 14050; the port is where it meets `cdp4`'s metal, (7947,13840) | driven inside | row D latch strobe = in1 AND in2 |
| `bc1_ld_a` | metal | x 7448, y 14050 (continues up) | driven inside | twin of the strobe; believed to go to `cdp4_ld` (old name) |
| `lp_q3_n` | poly | (7750,15822): the row west of the pad (7838,15820); `eof` draws it on | from outside | NAND input next to the output |
| `lp_q2` | metal | (7882,16300), south (`bc3`'s L1 output); the tap poly's end (7750,16258), which `bc3` draws on | from outside | NAND input next to VSS |
| `mac13` | poly | y 14089, x 7000; metal x 7189, y 14040; the foot (8073,14045) of `cdp4`'s track | unknown | row D data line 1 |
| `mac12` | poly | y 14132, x 7000; metal x 7231, y 14040; the foot (8465,14045) of `cdp4`'s track | unknown | row D data line 2 |
| `mac11`..`mac8` | poly | y 14175, 14218, 14261, 14304 at x 7000; drawn east to x 8040 (`bc2` draws them on); metal x 7274, 7317, 7360, 7404 at y 14040 | unknown | row D data lines 3-6 |
| `r8_b5_q` | poly | (7550,14827): the row from `busl` to the pad (7795,14828) and the bus line y 14832 (piece `s01w`) | from outside | decoder input s0: R8's bit 5 |
| `r8_b4_q` | poly | (7550,14870): the row from `busl` to the pad (7838,14871) and the bus line y 14875 (piece `s01w`) | from outside | decoder input s1: R8's bit 4 |
| `bc1_dec01_n` | metal | x 8056, y 16300 (continues down) | driven inside | low when s1=0, s0=1 |
| `bc1_dec10_n` | poly | (8500,14870); `eof` draws it on east | driven inside | low when s1=1, s0=0 |
| `bc1_dec00_n` | metal | (8642,15060); `eof` draws it on down column B | driven inside | low when s1=0, s0=0 |
| `bc1_g6_in` | metal | x 8143, y 16300 (continues down) | from outside (below) | input of inverter 6 |
| `bc1_g6_out` | poly | the pad (8229,16107), port (8229,16122); `eof`'s row y 16121-16139 leaves it | driven inside | the data of `eof`'s latch `lat18` |
| `vss` | metal | R1 x 8336-8384 and RL3 x 7641-7691 at y 16300 (`eof` and `bc3` draw them on) | - | rails |
| `vcc` | metal | R2 x 8510-8558 and RL2 x 7470-7520 at y 16300 | - | rails |

The same ports, one per line, are in `ports.d/bc1.txt` (since run 2 for the first run's; `tools/ports.py --prefix bc1`:
52 meetings, every name agreeing; `tools/openports.py --prefix bc1`: 30 joined, no open end). The 13 bus lines are
drawn by `bc2`, `eof` and piece `s01w`.

## Ambiguities

1. **Supply identity of the rails.** R1, R3, RL1, RL3 = VSS and R2, RL2 = VCC are taken
   from the circuits: every depletion load (gate tied to its output node by a buried
   contact) has its other end on a land contacted by R2 or RL2, and every pull-down
   source is contacted by R1, R3, RL1 or RL3. The low-zoom path of the rails up to the
   `cdp4` rails agrees for R1 (to the VSS rail x 8013 through the band y 14250-14305)
   and R2 (to the VCC rail x 8228 through the wide vertical x 8405-8465). None of these
   joints is drawn; the rails are joined by name only.
2. **Load hooks.** The hook between each load block and the strip is drawn as a
   diffusion bump with a buried contact at its end (as in the pilot example). It could
   equally be a poly stem with the buried contact on the strip; the connectivity (load
   gate tied to the output) is the same.
3. **Right end of `bc1_dec10_n`** (poly y 14870 at x about 8500): the poly appears to
   continue right underneath a horizontal metal line that starts at x 8510; a contact
   there was not looked for.
4. **Extent of the active areas of the strobe driver.** Open diffusion and open field
   have nearly the same colour in this part of the die in every shot, so the active
   areas right of RL3 are drawn from their outlines: the rectangle 7700-7758 x
   15098-15163 (and its copy) is taken as part of the source land because one closed
   outline surrounds both; the drain block 7546-7600 x 15052-15111 because it lies
   between the load gate and the bottom band of the gate. If the block were field, the
   inverter would have only the top band as its gate (W about 120 instead of 250) and
   the load would have no drain: so the drawn reading is the only one that gives the
   load a path. For the NAND the column was drawn only as wide as RL3 (x 7637-7699);
   whether it extends right of the rail under the two bands was not settled (width only). **Settled 2026-12-19
   (run 2, piece `w`): it does, to x 7752**; its outline is a line of its own there, which crosses both bands.
5. **Data lines between x 7430 and x 8040**: followed at 1.6x and 2x only
   (`topL.png`, `top2.png`): straight salmon bands at constant y in the clean shot,
   under seven vertical metals. No contact was seen on them there, but they were not
   examined at high zoom. The four `bc1_d` lines are not joined to their `cdp4` tracks.
6. **`lp_q2` at the contact (7880,16252)**: the vertical metal x 7882 appears to
   continue below this contact (bright in the metal shot to y 16320, 20 px gap in the
   automatic metal detection at the contact itself). Drawn as one line. (Run 2: `tools/tl5_tracks.py v 7882 15490
   16300` is without metal near the pad only on y 16238-16255 and 16265-16281, the two sides of its ring; the metal
   is there in both chips north and south of them.)
7. **The thin metal x 8642 (`bc1_dec00_n`) over inverter U's tie box** (8626-8650, 14973-15003): drawn `?M` for
   y 14969-15025 since run 2 (it was plain `M`, drawn before trap 27; R41). Over the box neither metal shot shows the
   metal's body (`tools/tl3_thin.py 8637 8650 14895 15065 --thr 176 --min 8`: dark in both for y 14971-14984 and
   14995-15010), and the box is as wide as the metal, so the two edge lines found on its rows are not shown to be
   the metal's own ("Run 2", piece `m`). Read as the metal passing over with no contact; a break inside the box's
   rows is not excluded. With a break `eof`'s NOR `u6` would lose its second gate; with a contact the decode line
   would be shorted to U's output. Of one kind with `eof`'s Ambiguity 359 (three more boxes under the same metal).
   What would settle it: another die, or a copy of U's build with no metal over its tie box.
   **2026-12-27 (run 8): read against the two copies of U's build with no metal over the box and drawn `M`** ("Run
   8"); what is left of the doubt is there (Ambiguities, run 8: the rows y 14995-15012 with no line of the
   metal's own).

## Not done

Nothing known undrawn in the region (x 7000-9000, y 14050-16300; run 2's survey), and no `?` item left in it
(`grep -n '^?' trace/bc1.txt`: none; `trace/eof.txt`'s 45 lie in other regions). What is left:

1. **Re-read items that name this region**: R41 and R46 are done for this file (run 2), R16 for `eof`'s channels in
   the region (run 3; R16 is done everywhere since 2026-12-26), R11 for `eof`'s seven contacts in the region (run 4),
   **R12 for the region (runs 5-8)**. Run 3 read only `eof`'s channels; what other files draw in the region was not
   cut.
2. **The same thin metal further south, in `bc3`'s region** (not this claim's): `trace/eof.txt`'s last `?M` of
   `bc1_dec00_n`'s metal, y 17199-17250, over the load's tie box of the NOR `nor17` (`eof_w17168`), which is itself
   still `?` (`?B 8628,17196:8662,17238` with its `?P` and `?D`; `eof`'s piece `nor17`, run 21). Its reading needs
   the tie read first, and a copy of that build with no metal over the box (`tools/findcell.py` on the tie's
   rectangle, then `tools/bc1_hits.py`; the method of "Run 8": `tools/bc1_r12_m.py --cut` for a box wider than the
   metal on one side, the fringed shot's margin line and the clean shot's outlines for one as wide as the metal).
3. **R11 for `trace/eof.txt` elsewhere**, each under the prefix of the region it lies in (`tools/padjoin.py --file
   eof`; `tools/bc2_r11.py X,Y --clean` reads a pad's four sides): `tr1`'s five (y 3765-3877), three in
   `lc1`-`lc3`, two in `cdp2`, one in `bc3` (8350,17248), ten elsewhere.
4. Not looked at again: the bus lines y 14354-14914 east of x 8040 (run 2 searched them only for undrawn features).

The list of 2026-11-15 that stood here is done, item by item: the sources of `lp_q3_n`, `lp_q2` (`bc3`,
`eof` run 131); `bc1_ld_a` above y 14050 (`busl`: it is `cdp4_ld` (old name)'s line, marked there); the left column of the left
group and column B (`eof`); column A below y 16000 (`eof`: latch `lat18`); the 13-line bus (`bc2`, `eof`, piece
`s01w`; R10); the channel tracks x 7924, 7969, 8012 below y 15865 (`eof`).


## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- "Believed, not traced: `bc1_ld_a` goes up the bundle left of `cdp4` to the strobe of its 8-bit row C
  latch (`cdp4_ld` (old name))" and Not done "Where `bc1_ld_a` goes above y 14050": traced (`busl`, piece `ctl`):
  x 7448 north to y 13982, east to x 7556, north over a box to the pad (7556,12983) on `bc1_ld_a`'s row.
  Marked (one `?M`; AMB-038).
- "the 13 bus lines at their left ends (x 7790)": the poly rows arriving there are identified for seven
  (`busl`, piece `lc9`): row y 14567 `lc2_w9125`, 14611 `lc2_w9079`, 14654 `r10_b6_q`, 14697 `rst_c`,
  14740 `lc2_w8907`, 14784 `lc3_w9947` (the ripple counter's clock), 14914 `rst_a`; row y 14523 is two
  nets (`rcs_e4` to the pad (7012,14522), another from the pad (7100,14522) east), as R10 says.
- Survey ("Not traced: track 7969 (from a contact at (7880,14910) via a horizontal at y 14912, down the
  whole channel to a contact at (7968,16300))") and Not done ("Channel tracks x 7924, 7969 and 8012 below
  y 15865"): track 7969 is drawn by `eof` (piece `isrc4`) and is `rst_a`; its top contact (7880,14914)
  is on the poly row y 14914 that `busl` brings from the west.
- The six verticals "from above ending on the lines" (x 7189 .. 7404, drawn from y 14040) are
  `mac13` .. `mac8`, line g of `cdp3`'s row A cells (`busl`, piece `d6`).
- A seventh track (x 7145 / 7187 / 7231 between y 13680 and 15000, running on to about (7100,16279)) is
  `ck_out` (`busl`, piece `sr`): it lies on line 3 at y 14176 (x 7145-7187) and crosses line 6 at
  (7231,14304) without a contact. Its driver is expected in the group x 7000-7860, y 15000-16300.

## Corrections (coordinator, from the handoffs of 2026-11-20)

- Survey, "Right ends: most lines end on contacts at x 8250-8290 and continue (in poly under the rails x 8300-8560, then metal again from x 8560) towards x 9000": not so for the line y 14786 (`lc3_w9947`): from its pad (8293,14785) the poly goes south 40 px and east along y 14816-14834 under the rails and the VSS band to a turn at x 8968 and a pad (8967,14870), with no metal between (`eof`, piece `ck6`).
- Ports, `bc1_g6_in` "from outside (below)": the metal continues 1,520 px down the bundle and by two pads and a poly row to the output of `eof`'s inverter `inv17` (`bc1_g6_in` = NOT `eof_w16823`; `notes/blocks/eof.md`, piece `o040`). The join passes three uncertain stretches of a thin metal (an alias, not a rename).
- Column B (x 8508-8940) is drawn by `eof` from y 14942 to 15472 and from y 15886 south; column A's VSS rail (R1) is drawn on south of y 16300 to its end at y 17568.

## Corrections (coordinator, from the handoff of `bl0` run 12, 2026-11-20)

- The six poly lines "line 1 .. line 6" (drawn from x 7000): believed to run on west to pads at about x 5760-5800, where six tracks start that `bl0` (run 12) draws from y 15000 south into the left array's six lower rows (follower only; not read; the stretch is in `busl`'s region).
- A poly row out of the gate group at y 15566 (it runs on east under the rail x 7292-7342) ends west on a pad (7143,15566): it is `h_eq_r1_n` (`bl0` run 12, piece `m7144`), a wire with no transistor that goes south and east to a poly row east of (8360,17821) in `bc3`. A second net lies beside it (pads (7186,15520), (7187,15696)), undrawn.

## Corrections (coordinator, from the handoff of `busl` run 14, 2026-11-21)

- Not done / the correction above ("The six poly lines ... believed to run on west to pads at about x 5760-5800"): drawn (`busl` run 14, piece `a6`): pads at (5757,14092), (5800,14136), (5756,14178), (5800,14223), (5757,14265), (5800,14308), no tap between; from them six nested Ls to `bl0`'s six tracks. The lines are `mac13`..`mac8` to the left array's six lower rows.

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- "The VSS plate at the foot of the s0 rail" / the wide metal over the row y 14870: it is VSS from `cdp4`'s plate (`busl`, piece `vb`) and leaves south at (7383-7432, 15000); RL2's top bar (y 14935-14970, east of x 7468) is separate from it.

## Corrections (coordinator, from the handoffs of `eof` runs 28-35, 2026-11-21)

- Ports, `bc1_dec01_n` "x 8056, y 16300 (continues down)": it continues to the pad (8010,17210) and is gate B of the NOR that makes `eof_w17338` (`trace/eof.txt`, piece `in207`; the neck at y 16613 uncertain, AMB-049). No other load was seen on the stretch south of y 16300.
- Ports, `bc1_g6_out` ("poly, y 16107, drawn to x 8300 ... into the untraced gates at y 16000-16300") and Not done "Column A below y 16000": the gate fed by `bc1_g6_out` is the data input of the latch `lat18` (`trace/eof.txt`), a copy of `tl1`'s latch at y 16015-16447; the poly leaves the pad as the row y 16120-16138, not along y 16107 (geometry only: `trace/bc1.txt`'s `P 8221,16107 x8300` is a stub that joins nothing else; the block's Ambiguity 114 in `eof`).
- The west gate column (rail x 7294-7342): four units are drawn by `eof` (y 15024-15900): `eof_w15128` = NOT `rst_n`; `eof_w15262` = NOR(`lc1_w7780`, `rcs_mv`); `eof_w15523` = NOR(`rcs_e4`, `eof_w16040`, `h_eq_r1_n`); `eof_w15781` = NOR(`eof_w15523`, `eof_w15262`, `eof_w15128`) (each marked by its two ties). The rail's north end turns east at y 15024-15069 onto the VSS metal x 7383-7432 (`busl`, piece `vb`). The box `D 7462,15194:7540,15284` also feeds the load of `eof_w15262` from its west side.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- Its west gate column (rail x 7294-7342) is drawn by `eof` from y 15024 to y 16930 (eight units: an inverter,
  three NORs, two wide inverters on `eof_w15781`, two select-line inverters); `bc1` draws none of them.

## Corrections (coordinator, from the handoff of `eof` run 69, 2026-11-24)

- `h_eq_r1_n`, gate 3 of the NOR `eof_w15523` in the west gate column, is NOT `h_eq_r1` (`eof` piece
  `ld566`, firm), so `eof_w15523` = `h_eq_r1` AND NOT `rcs_e4` AND NOT `eof_w16040` (marked, as that NOR is).

## Run of 2026-11-27, piece `s01w`: what the decode's two inputs are

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 09:02 -0600. Wiring only, x 7545-8045, y 14811-14888: no transistor, no
uncertain item; two joins (full extraction 2,513 nets, was 2,515; 4,838 transistors, 0 errors). Views in
`cache/scratch/bc1/s/`: `w` (x 7540-7870, 4x) and `e` (x 7860-8200, 3.8x), each metal over clean shot with every
package's trace.

**The wire `bc1` called s0 is the net `busl` calls the wire `tc2` called m6404, and the wire `bc1` called s1 is the wire `tl6` called p6187.** The bus lines y 14832 and
y 14875, which this block drew from x 8040, run on west as plain metals over field (pink in the clean shot under
their whole length; `tools/tl5_tracks.py h 14828 7540 8200` and `h 14872 ...`: metal in both chips from each pad
east) to a pad each, (7795,14828) and (7838,14871) (hole in the clean shot; ring and bright centre in chip 2's
metal shot for the first, in both for the second), and each pad is the east end of a poly row that `busl` draws to
x 7550 and gives a port: `r8_b5_q` at (7550,14827), `r8_b4_q` at (7550,14870). The rows are salmon and
unbroken in the clean shot from x 7550 to the pads under the vertical metals x 7575-7760 (view `w`), with no hole
(a dark speck at (7654,14872) lies under bright, unringed metal in both chips) and no branch (`tools/eof_tee.py`).

Both names were kept at first (two `@alias` lines in `trace/bc1.txt`, the wire `bc1` called s0 over `tc2`'s m6404 and
the wire `bc1` called s1 over `tl6`'s p6187), so the decode's equations read as before (merged by the refresh of
2026-11-29). Both wires come from the top-left logic across the left bus field (`busl`); the glossary has
`r8_b4_q` as one of three believed outputs of R8, and `r8_b5_q` enters `tl6` beside them (a metal along
y 2619 next to theirs at y 2530 and y 2573). `bc2`'s centre block has a second decode of the same build on the
other two, `r8_b6_q` and `r8_b7_q` (`bc2` runs 2-3, same day). So, believed: the two decodes are R8's two
two-bit skew fields, this one (which feeds the DISPTMG path through `bc1_dec01_n`) the display enable's.

Not done: the wires' north ends (in `tl6`, `tc2`, `tlb`); the other bus lines.

## Run 2 (2026-12-19): the survey, and the re-read of this file's own gates

Tom Seddon's loop, Claude Fable 5.2; 2026-12-19 14:30-15:15 +0000. The Queue row asked for one survey of the region
and for what it found undrawn. It found nothing undrawn, and that this file's own 22 transistors (drawn
2026-11-15, before reviews were required) had never been reviewed but for piece `s01w`. So the run's piece is a
re-read of them with the open re-read items that name them, and a full review in two halves (Review, rounds 2-3).

### The survey: nothing undrawn

What "nothing undrawn in x 7000-9000, y 14050-16300" rests on, for what it is worth (guide, trap 40):

- `tools/undrawn.py 7000 14050 9000 16300 --cell 100 --layers DPMBC` (no `TRACE`): 1 % of the region lies further
  than 40 px from drawn geometry, in six patches of field (x 7800-7999, y 14950-15450; x 8000-8099, y 15650-16050;
  and four cells at (7200,14950), (8200,14950), (8900,15050-15250), (7200,16250)).
- `tools/bd1_audit.py` (no `TRACE`) over four tiles of 1000 x 1125 px, its list 2 (metal seen in both metal shots
  more than 6 px from any drawn metal): none in any tile. With `--only bc1`: every contact of this file on a thin
  metal has its hole in the clean shot; the holes with no contact are the four patches over U's tie box (piece
  `m`); list 4 (field colour inside a drawn thin poly) has two patches, both on the stub of piece `p`.
- Five views of the clean shot with every package's trace outlined: the routing field at 0.65x and the gate groups
  in four tiles of 1000 x 700 px at 1.3x: every pad, row, box and track seen is outlined.
- `tools/tl5_tracks.py v` (metal in both chips) down the channel tracks x 8012, 8056, 8098, 8143, 8186, 8229
  (y 14880-16300) and along this file's other metals (x 7795, 7838, 7882, 7752, 7448, 7427, 7338; the legs y 15045,
  14913, 14283, 14803, 14627): each stretch without metal is a pad's ring, a bar of 8-13 px over an edge underneath,
  or a gap between two metals that the trace also has (x 7795: the strobe's leg ends at y 15045 and `bc1_ld_n`'s
  metal begins at the pad (7795,15086); x 8186: `r8_b5_q` jogs to x 8229 at y 15089 and gate 1's output begins at the
  pad (8186,15172), with open ground between in the clean shot).
- Not searched again: inside the gate groups of `eof` and `bc3` at more than 1.3x.

R10 (the 13-line bus): its last four lines are drawn end to end by `eof` (y 14698 and y 14741: run 108; y 14784,
`lc3_w9947`: piece `ck6`, run 15; y 14914, `rst_a`: `trace/eof.txt`, "D", "E"), each with its own review.

### Piece `w`: the four NANDs' stacks are wider than drawn (geometry only; R22, R23, R46)

`tools/bc1_stack.py` (new) prints, for rows or columns through a stack, the runs of the clean shot's protected
classes and the dark lines of both metal shots.

- **Column A, gates 3, 4, 5** (`tools/bc1_stack.py 8310 8425 15357 15390 15411 15433 15476`, and the like for gates
  4 and 5): on the gate rows the salmon of protected poly runs x 8328-8392 unbroken, on the band between the two
  rows the tan of diffusion x 8333-8393, and both metal shots have a second dark line at x 8398-8407 beyond the
  rail's own edge line (x 8384-8390): the box's edge (trap 28). The VSS land above is narrower (tan to x 8373, dark
  x 8377-8383, like the inverters). Down the column x 8388 (`bc1_stack.py v 15330 15990 8388 8331`) the wide part
  begins at y 15367, 15541 and 15713. Drawn: `D 8330,15366:8396,15491`, `D 8330,15540:8396,15662`,
  `D 8330,15712:8396,15840` beside the old columns. The six pull-downs are 66/22, not 50/22.
- **The inverters (gates 1, 2, 6)**: the channel is x 8334-8377 (salmon to x 8372-8376, the diffusion's edge line
  x 8377-8382 under the poly, poly over field beyond to x 8394). Drawn 8334-8384, left as it is (within 7 px).
- **The NAND under RL3**: both metal shots have a dark line at x 7749-7759 on the rows y 15477, 15500, 15524,
  15541, across both bands and the band between them, and none there on y 15560 (`bc1_stack.py 7600 7800 ...`); a
  bottom edge at y 15552-15559 on the columns x 7712, 7730, 7745; chip 2's stripped shot is red over green by 9-20
  between the bands inside that outline and by 1-5 east of it (`tools/px.py row 15500 7690 7772 4 all`). Four shots
  at 3.1x (`r2_nand_e.png`): one closed outline from RL3's edge to x 7754. Drawn: `D 7690,15442:7752,15552`. The
  two pull-downs are 115/20, not 62/20. This settles Ambiguity 4's last sentence.
  Corrected after review round 2 (2026-12-19): the stack also runs west of the rail, to an edge line at x 7618-7625
  that both metal shots have on the rows y 15477, 15500, 15524, 15545 (the rail's own edge line is x 7636-7641; trap
  28), with the bottom edge y 15552-15558 on the columns x 7628, 7631; chip 2's stripped shot is red over green by
  29-41 at x 7625-7631 and green over red west of x 7616 (`tools/px.py row 15500 7604 7646 3 acid,acid1b`). Drawn:
  `D 7622,15442:7645,15552`. The pull-downs are about 130/20.
- R46 for column A: no thin metal lies beside R1, and the stacks' edges are now read on both sides (west edge
  x 8329-8334 on every row).

### Piece `p`: a poly stub on field (geometry only)

`P 8221,16107 x8300` ("continues right into the gates below y 16000", drawn 2026-11-15) lay on field east of the
pad (8229,16107): on y 16107, x 8256-8280, chip 2's metal shot is plain (165/142/85, blue over 80), chip 1's
145/120/87, chip 2's stripped shot red over green by 7, the clean shot khaki (`tools/px.py row 16107 8236 8304 4
all`; `r2_pg.png`, 5x). The pad's row is the one `eof` draws, y 16121-16139 (on y 16130 all four shots have poly).
The stub joined nothing (it stopped 7 px short of `eof`'s diffusion and lay under `eof`'s thin metal x 8294 with no
contact). Replaced by the pad, `P 8214,16090:8247,16122`. Found by `tools/bd1_audit.py`'s list 4.

### Piece `m`: the metal x 8642 over inverter U's tie box is `?M` (R41)

`M 8642,14898 y15060` is now three items, the middle one `?M 8642,14969 y15025`. `tools/eof_edgepair.py 8633 8654
14965 15025 --shifts="-5,-3,-2,2,3,5"`: both edge lines on 32 of 61 rows in chip 2 and 45 in chip 1, neither on 9
rows running; a pair moved 3 px west fits better in both (46 and 54 rows), and the clean shot, where there is no
metal, has a pair of lines at 5 and 3 px west (29 and 24 rows) and none at the metal's own x. Control, a plain
stretch of the same metal (y 15065-15150): both lines on 66 and 82 of 86 rows. So the lines over the box are, or may
be, the box's own, as at `eof`'s three boxes further down. No contact: `tools/eof_greenw.py 8633 8654 14895 15065`
finds between the lines only patches 3-4 px wide over the box, against the end pad's hole (8635-8646, 14908-14923,
12 px wide); the wide greenish patch at y 15025-15040 is U's strip, wider than the metal. Ambiguity 7.

### Rows under wide metal (R74), read and found straight

- The six data lines y 14089-14304 from x 7010 to x 8030: column cuts every 30 px (`tools/bc1_stack.py v 14070 14322
  X`): the pink of field under metal lies in the same five bands (y 14101-14121, 14145-14165, 14188-14209,
  14231-14253, 14274-14296) at every cut that shows it, under the wide verticals and the two wide bands alike: no
  row steps a track.
- The three rows y 14825 (`lc3_w9947`, `eof`'s), y 14870 (`bc1_dec10_n`) and y 14913 (`bc1_dec00_n`) under R1, the VCC
  vertical x 8405-8465 and the VSS band (`bc1_stack.py v 14795 14935` at nineteen x from 8270 to 8745): salmon at
  y 14820-14833, 14863-14877 and 14906-14921 under R1 and the vertical, the first two with pink between them under
  the band: straight.

### Looked at and left as drawn

The five loads of gates 1-5 are one build (mosaics at 2.1x, clean and metal); both driver cells and the NAND's load
at about 3x (`r2_drv1.png`, `r2_drv2.png`, `r2_nand.png`); `tools/cellcheck.py bc1_drv`: copy 2 median 0.95.

## Run 3 (2026-12-26): R16 for what `trace/eof.txt` draws in the region (42 channels; sixteen shapes resized and one added, no connection)

2026-12-26 09:25 +0000 (a run of Tom Seddon's loop, Claude Fable 5.2). Re-read item R16 (trap 18: gates and channels in
the open are decided in the chip-2 shots) for the last block it names, `eof`, in this package's region: `eof` is a
closed prefix, so the region's claim was taken and `trace/eof.txt` corrected here as named fixes (commits 915b8ff5, and 26f746e4 after review round 4).
`tools/tla_r16.py 7200 14950 8850 16300 --file eof --channels` lists 42 channels (the numbers below are the tool's,
west to east); one of them, 18, is this file's own load of `bc1_ld_n`, which `eof`'s land under RL2 touches, and one,
26, is the top 6 px of a channel in `bc3`'s region (y 16294 on), not read here.

| unit | where | channels |
|---|---|---|
| **West gate column** (VSS rail RL1 x 7290-7340, VCC rail RL2 x 7465-7522) | | |
| inverter `eof_w15128` = NOT `rst_n` | y 15060-15150 | 7 (under RL1), 15 (load) |
| NOR `eof_w15262` (`lc1_w7780`, `rcs_mv`) | y 15190-15340 | 5, 6, 14 (load) |
| ring unit `eof_w15523` = NOR(`rcs_e4`, `eof_w16040`, `h_eq_r1_n`) | y 15400-15600 | 8, 9, 3, 16 (load) |
| ring unit `eof_w15781` = NOR(`eof_w15523`, `eof_w15262`, `eof_w15128`) | y 15660-15860 | 10, 11, 4, 17 (load) |
| inverter `eof_w15998` = NOT `eof_w15781` (an L-shaped gate, 259 wide) | y 15880-16040 | 1, 12 (load) |
| inverter `eof_w16218` = NOT `eof_w15781` (its copy, 217 px south) | y 16100-16260 | 2, 13 (load) |
| inverter `eof_w16009` = NOT `eof_w15912`, between RL2 and RL3 | y 15900-16020 | 20, 19 (load) |
| the load of `bc1_ld_n` (`trace/bc1.txt`) | y 15404-15490 | 18 |
| **Under RL3** (VSS rail x 7637-7699) | | |
| `lp_q3`'s stack: `eof_w16009`, `clk_w` in series | y 15590-15670 | 21, 22 |
| `lp_q3_n`'s pull-downs: `lp_q3`; `clk_w`, `eof_w15912` in series | y 15720-15930 | 23, 24, 25 |
| **Column B** (VCC rail R2 x 8510-8558, VSS rail x 8687-8737, thin metals x 8637-8650 and x 8789-8801) | | |
| inverter U, `lc3_w9947` = NOT `eof_w15127` | y 14940-15060 | 39, 28 (load) |
| V, `eof_w15127` = NOT(`eof_w15172` (two gates in series) OR `eof_w15300`) | y 15100-15285 | 40, 41, 33, 27 (load) |
| W, `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR `eof_w15127` OR `rst_a`) | y 15276-15430 | 34, 35, 32, 42, 29 (load) |
| X, `bc2_p15520` = NOT `eof_w15300` | y 15440-15530 | 36, 30 (load) |
| Y, `eof_w16000` = NOR(`bc2_p15520`, `eof_w16560`) | y 15640-15840 | 37, 38, 31 (load) |

**Method** (that of `bc2` runs 14-16, `larr` run 12 and `tr1` run 3, and one tool more). (1) The cuts of
`tools/tla_r16.py X0 Y0 X1 Y1 --file eof --all --layers metal,metal1,acid,acid1b` over the three clusters
(7200 15040 7600 16290; 7600 15560 7780 16000; 8520 14950 8850 15830): every channel along and across its gate in four
shots. (2) `tools/wl_open.py` over the same rectangles (39, 6 and 1 groups). (3) **`tools/bc1_r16.py`** (new): every
rectangle of `trace/eof.txt` on the diffusion or poly layer in a region, each outer edge cut across at three places in
four shots, the nearest dark line against the drawn edge. It cuts what the channel cuts leave out (a node's end, a
strip in a gap, a plate's far end, a box under a rail): 204 rectangles here; read were the edges with 8 px or more in
three shots, 10 px or more in two, or no line in any shot (about thirty), each by hand with `tools/wl_edges.py`.
(4) Views of the chip-2 shots with `eof`'s, `bc1`'s, `bc3`'s, `busl`'s and `bc2`'s outlines: the west column whole at
1.6x (`r3_wA.png` to `r3_wC.png`) and at 2.5x (`r3_u1.png`, `r3_u3.png`), column B whole at 2.3x (`r3_eA.png` to
`r3_eC.png`), the units under RL3 at 3x (`r3_mA.png`, `r3_mB.png`), and at 4-5.5x, two to four shots, every place
corrected or in doubt (`r3_u15450.png`, `r3_e_col.png`, `r3_m_ne.png`, `r3_eY_n.png`, `r3_eY_s.png`, `r3_eW_load.png`,
`r3_eV_strip.png`, `r3_eV_pocket.png`, `r3_eU_pad.png`, `r3_eV_node.png`); after the corrections `r3_fix_V.png`,
`r3_fix_XY.png`, `r3_fix_load.png`. All in `cache/scratch/bc1/`.

**Result: all 41 are channels as drawn** (26 not read): each gate is poly over a diffusion seen on both flanks, and every
channel boundary lies within 5 px of an edge line in at least three shots but for those explained under "Left as
drawn". No gate, contact or join changed. Sixteen shapes were resized and one added (twelve and the one in `trace/eof.txt`, four in `trace/bc1.txt`; seven of the edges are review round 4's, marked); no channel of `eof`'s changed its size:

| what | was | is | evidence (`tools/wl_edges.py`, four shots unless said) |
|---|---|---|---|
| V's node under the VSS rail (`eof`) | `D 8707,15111:8742,15246` | y0 `15127` | `px.py col 8716` and `col 8728 15060 15170 6 acid1b`: grey-khaki (157/141/113) and pink (190/122/127) field to y 15114, a dark line at y 15120-15126, tan (200/178/135) from y 15132; chip 1's metal shot has the line at y 15126; `r3_eV_node.png`. 16 px of field under the rail were drawn as diffusion |
| V's node in the gap east of the rail | `D 8738,15118:8780,15246` | y0 `15127` | `col 8745` and `col 8756 15095 15165`: one line at y 15123-15125 in all four, field colour north of it (stripped 136/129/70, red over green by 7) and diffusion south (135/111/63, by 24) |
| V's strip from the node west to the load | `D 8628,15120:8712,15146` | `D 8628,15120:8666,15146` and `D 8662,15127:8712,15153` | `col 8670` and `col 8680 15095 15185`: lines at y 15124 and y 15156 in all four; under the plate the same strip has them at y 15117 and y 15147 (`col 8573`, the channel's cut). The strip lies 7 px lower east of x ~8664. The step is in the open, 10 px east of the thin metal x 8637-8650 (review round 4; the run had put it under the metal): north line at y 15115-15117 at `col 8655`, y 15120-15121 at `col 8664`, y 15124 at `col 8672` (`r3_eV_strip.png`: the tan band in the clean shot) |
| W's plate, the widening above it | `P 8568,15262:8622,15300`; the arm's column `P 8597,15205:8612,15270` | y0 `15274`; the column to y1 `15280` | `col 8582 15240 15310`: the top edge at y 15271-15272 in all four (clean shot: pink field above, salmon below); `r3_eW_load.png`: the outline runs along y 15270 from x 8566 to the column and is a diagonal shoulder east of it. 12 px of poly were drawn on field |
| U's output, the pad round the box | `D 8738,15018:8800,15058` | `D 8760,15018:8800,15052` | `col 8745` and `col 8756 15000 15080`: the node ends at a line y 15041-15043, field below; `col 8768`, `col 8780`: the pad's foot at y 15052-15054 (`col 8772`, `col 8790 15030 15075`: y 15052-15057; the foot was left at y 15058 and moved after review round 4). `r3_eU_pad.png`: the outline steps down diagonally between x 8758 and x 8775. A corner of field 22 x 16 px was drawn as diffusion |
| W's diffusion in the gap east of the rail, rows 1 and 2 (review round 4) | `D 8738,15309:8780,15424` | y0 `15305` | `col 8746 15285 15325`: one line at y 15302 in three shots, y 15299 in chip 1's clean shot; drawn 7 px inside it |
| W's column in the open gap west of the rail (review round 4) | `D 8655,15318:8674,15358` | y1 `15362` | `col 8663` and `col 8668 15330 15385`: the south line at y 15365-15368 (the stripped shot 15373 at x 8668); drawn 7-8 px short. It does not reach the third gate's row: the reviewer's closed patch x 8670-8677, y 15367-15400 lies between |
| `clk_w`'s upper row, the part under RL3 (review round 4) | `P 7639,15647:7700,15666` | x1 `7710` | `col 7696`, `col 7703`, `col 7708 15625 15690`: the row's lines at y 15637-15642 and y 15668-15673 in the two metal shots and the stripped one, so it keeps its lower position to x ~7708; the east rectangle (`P 7692,15642:7750,15660`) had it 7 px higher from x 7700 |
| X's diffusion in the gap east of the rail | `D 8738,15458:8766,15514` | y0 `15452` | `col 8752 15290 15650` and `col 8760 15425 15475`: field (stripped 133/132/73) at y 15429-15443, a line at y 15448-15449, diffusion at y 15453-15460, the gate's line at y 15465 |
| Y's diffusion in the gap east of the rail | `D 8738,15655:8766,15830` | `D 8738,15664:8766,15816` | `col 8752` and `col 8760 15640 15860`: lines at y 15661 and y 15819 in all four, plain ground beyond both; `row 15824` and `row 15836 8690 8790`: field from x 8750 to the thin metal. `r3_eY_n.png`, `r3_eY_s.png`: the outline's arcs at both ends. 9 and 14 px of field were drawn as diffusion |
| Y's VSS box under the rail, south end | `D 8697,15640:8742,15834` | y1 `15839` | `col 8716 15780 15860`: the box's south line at y 15840-15843 in all four; `r3_eY_s.png`: the outline steps down by about 22 px where it goes under the rail |
| the load strip of `bc1_ld_n` (this file) | `D 7480,15441:7592,15481`; the output strip `D 7585,15441:7645,15461` | `D 7480,15441:7586,15474`; the output strip from x0 `7576` | `col 7540`, `col 7555 15400 15515` (under the plate) and `col 7575` (in the open east of it): lines at y 15438 and y 15475-15476 in all four. The strip narrows to the output strip's width at x ~7584 (review round 4; drawn at x 7592): south line at y 15475 at `col 7580`, y 15473-15475 at `col 7584`, y 15461-15464 at `col 7588` |
| its plate | `P 7523,15404:7567,15483` | y1 `15488` | the same cuts: poly colour at y 15479-15486 (metal 152/113/65, against field 154/139/85 from y 15495) and the plate's end line at y 15490-15491; `row 15483 7440 7600`: poly from x 7524 to x 7563 |
| the land under RL2 beside it | `D 7472,15436:7530,15490` | x1 `7524` | `row 15483`, `row 15500`, `row 15530 7440 7600`: the plate's west line at x 7520-7523, nothing of the land east of it (as `eof`'s `D 7468,15445:7524,15546`) |

`tools/sameconn.py 68d5863a` with every file, with `TRACE=eof` and with `TRACE=bc1`: `connections identical` each time
(run again after review round 4's fixes); full extraction 2,580 nets, 5,421 transistors, 0 errors, 0 warnings. The channel of `bc1_ld_n`'s load is 33 wide under a plate 44 long (drawn 40 wide before).

**Left as drawn**, each looked at:

- **Gate rows drawn 18-24 long between edge lines 26-29 apart** (the rows under RL3, +5 to +6 at their south edges; column
  B's rows 34-38, +5 to +7): lengths only (tracing guide, section 3). `clk_w`'s row lies 7 px higher east of RL3 than
  under it (`col 7680` and `col 7712 15620 15690`), as its two rectangles are drawn; where it steps is in the table.
- **The band from V's pocket east to the VSS box** (`D 8655,15240:8690,15257`): its north line is at y 15238-15240
  (`col 8670`, `col 8680 15215 15275`, four shots). The line at y 15231 at x 8664-8670 is the south edge of the arm's
  poly, which ends at x ~8672 (2026-12-26, review round 4: the run had read that line at `col 8664` as the band's and
  set y0 to 15235 in 915b8ff5; 26f746e4 put 15240 back).
- **Column B's load plates, west edges** (-5 to -7 in the two metal shots, 0 to +3 in the stripped ones): the metal shots'
  line is the 10 px gap between R2's edge and the plate; the stripped shots have the plate's own line at x 8568-8569. The
  same on their east side against the thin metal's edge (x 8631 in chip 2, the plate's own line at x 8623-8625 in the
  other three).
- **W's pull-down under the thin metal x 8637-8650** (channel 32): the tool's lines 7-8 px off are the metal's own edges;
  the column is tan in the clean shot from x 8626 to x 8660 at y 15340-15360 and from x 8621 to x 8661 at y 15408
  (`r3_e_col.png`; `wl_edges.py row 15350`, `15360`, `15408 8595 8690`).
- **The east edge of V's and W's stacks, x 8797** (-4 to -5 in all four shots at five gates): the edge line is at
  x 8792-8795 on eleven rows from y 15150 to y 15412, under the thin metal x 8789-8801 (`wl_edges.py row`), so the
  shapes reach 3 px past the line's centre: under the 6 px at which this run resized, said here and not redrawn. In the
  clean shot the rows are channel-bright west of the line and duller east of it.
- **The band between V's two gates of `eof_w15172`** (y 15188-15203; `tla_r16.py` and the stripped shot's colour call it
  field): trap 38's case, read as diffusion by `eof` runs 16 and 23 from the edge lines. `wl_edges.py row 15195 8680
  8815 --half 1`: no line between the rail's edge (x 8734) and the thin metal's (x 8784) in either metal shot; not read
  again beyond that.
- **The ring units' north edges** (lines at y 15396-15397 and y 15656-15658, drawn y 15404 and y 15664): 7 px inside the
  line's centre, 3-4 px inside its inner side; left.
- **`wl_open.py`'s groups**: the west cluster's "D-not-drawn" slivers 3-10 px wide at x 7352-7361 and x 7207-7215 are the
  etch line beside RL1 (clean shot 72-85/57-72/39-43 on them, khaki 150/136/98 beside them: `px.py pt`); (7351-7381,
  15561-15652) is field (`wl_edges.py row 15600`, `row 15620 7335 7430`: no line from x 7350 to x 7430); (7399-7425,
  15390-15452) is the ring's east arm, drawn. Its "D-on-field" groups lie on diffusions whose outlines close: the node
  of `eof_w15998` and of its copy (`row 15965`, `row 16180 7370 7475`, `col 7420 15880 16060`, `col 7440 16095 16275`:
  no line between the gate's edge and the load's; the clean shot there is green, 116-122/138-140/93-95), the NOR's
  strip west of RL1 (`col 7275 15190 15340`), the rings' islands' flanks (`col 7362`). The six groups under RL3 are
  field or edge slivers: the pocket (7708-7756, 15563-15581) is open to the east and has the field's colour in all
  three shots (`px.py pt 7730,15572 7785,15572`; `r3_m_ne.png`).
- **The stem south of `eof_w16009`'s island** (`D 7594,15984:7606,16012`, +8 at its foot): the foot is inside the tie
  box (7584-7616, 15994-16022), whose outline is the line found.
- Flags on tie boxes and their tails (the plates' north ends at (7414-7450, 15459-15492) and its copy, the tail
  `D 7266,15978:7280,16006` and its copy, column B's `?P`/`?B`/`?D` items): uncertain items or their neighbours, R12's
  matter, not read here.

**Limits.** `tools/bc1_r16.py` cuts rectangles only (two paths of `eof` in the region are listed, not cut), and an edge
inside a union of shapes is not cut. The west cluster's flags under 8 px in three shots were not read one by one. No
`?` item was re-read, and nothing was looked for outside the three clusters (run 2's survey stands for the rest).

## Run 4 (2026-12-27): R11 for `trace/eof.txt`'s seven contacts in the region (all connected as drawn; one pad's metal widened)

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad). `tools/padjoin.py --file
eof` lists the contacts that one metal item covers and another only grazes; seven lie in x 7000-9000, y 14050-16300.
`eof` is a closed prefix, so they are read under this one. `tools/padjoin.py --file bc1` lists none. **All seven are
connected as drawn.** Each is a thin metal ending in a pad's metal square: the square and the line are two items, which
is why the tool lists them. One square was drawn too narrow (piece C; geometry only, from review round 5).

Method, `bc2` run 17's: `tools/bc2_r11.py X,Y --clean` (four arms of 60 px into the pad's centre in both metal shots
and the clean shot: test (b)); `tools/t.sh bc1 follow.py X Y DIR` from each line's body toward its pad (test (a));
a view of each pad at 4x in both metal shots and the clean shot with every trace outlined (`TRACE=eof,bc1,bc2,busl,bc3
tools/t.sh bc1 quad.py X Y 107 104 --scale 4 --layers metal,metal1,acid1b --traceall`: `r4_padsW.png`, `r4_padsM.png`,
`r4_padsE.png`, `r4_padX.png`; gate X's pad also at 5x in four shots, `r4_padX5.png`); and `tools/px.py` at 2 px
on every arm with more than 21 px without bright metal (`bc2`'s figure for a pad's own line: 13-21 px).

### Piece A: the three pads of bus line y 14742 (`lc2_w8907`): (7792,14740), (8251,14739), (8597,14741)

The western metal (y 14736-14750) ends on a pad at each end; the eastern metal arrives at (8597,14741) from the east.

| Pad | Its line: side, px without bright metal (chip 2 / chip 1), clean shot | The other three sides |
|---|---|---|
| (7792,14740) | E: 12 then 3 px of metal and a second bar of 9 / 21 (two lines of 6 with 5 between); protected from the body to the hole | N, S: no metal within 60 px (the poly rows of lines y 14699 and y 14785). W: the pad's own poly row (orange); `bc1`'s thin metal x 7749-7755 (`trace/bc1.txt:225`) crosses the row 34 px off, no pad |
| (8251,14739) | W: 24 / 21, read at 2 px below; protected (pink) from x 8218 to the ring | N: line y 14699's metal passes 30 px off, 4 px of ground (143/130/83), clean shot green 10 px. S: line y 14785's metal 39 px off, ground 7 px, green 9 px. E: the pad's poly row (the hop under the rails), no metal |
| (8597,14741) | E: 20 / 21 (two lines of 6-7 with 3-5 between); protected | N, S: no metal within 60 px. W: the pad's poly row, open for 20 px, then the easternmost rail's east edge 38 px off |

(8251,14739) west, `px.py row 14741 8218 8254 2 metal,metal1,acid1b`: chip 1 has the body bright (209-215 / 174-206 /
85-92) to x 8228 and the ring dark on x 8232-8242 (11 px); chip 2's body is bright to x 8220 and dim yellow on x
8222-8230 (161-174 / 139-158 / 61-69: green over 139 and blue under 70, neither ground nor open poly), where chip 1
shows it bright: metal. The clean shot is pink (192/119/128) to x 8230, then the ring's line, then the hole.

`follow.py 8000 14743 W` ends at (7790,14741), `E` at (8254,14742), `follow.py 8800 14743 W` at (8592,14740): on the
pads' centres.

### Piece B: the three pads of bus line y 14699 (`rst_c`): (7836,14697), (8293,14696), (8641,14697)

| Pad | Its line: side, px without bright metal (chip 2 / chip 1), clean shot | The other three sides |
|---|---|---|
| (7836,14697) | E: 23 / 24, read at 2 px below; protected from the body to the hole | N: line y 14655's metal 30 px off, ground 5 px (140/129/76), green 11 px. S: line y 14742's metal 34 px off, ground 8 px, green 9 px. W: the pad's poly row (`busl`'s row of `rst_c`), no metal |
| (8293,14696) | W: 17 / 19; protected | N, S: no metal that both chips show within 60 px (chip 2 has two samples 39 px north; chip 1 none). E: the pad's poly row, then the westernmost of the three rails 41 px off |
| (8641,14697) | E: 20 / 28, read at 2 px below; protected | N: line y 14655's metal 29 px off, ground 5 px, green 10 px. S: line y 14742's eastern metal 35 px off, ground 8 px, green 8 px. W: the pad's poly row, no metal |

(7836,14697) east, `px.py row 14699 7834 7890 2 metal,metal1,acid1b`: the bright centre x 7834-7840, dark on x 7842-7860
in both chips (18 px), the body bright from x 7862. The 18 px are two lines run together: the contact's ring (clean
shot: hole green to x 7846, then cream) and the east outline of the pad's poly under the metal (clean shot dark red
102-108 / 33-40 / 49-56 at x 7860-7862, pink field from x 7868).
On the body 40 px east of the pad both chips have an orange-tinted stretch (chip 2 x 7876-7884: 176-199 / 116-169 / 52-97;
chip 1 x 7872-7878: 191-202 / 100-134 / 39-63), which `tools/bc2_r11.py` classes as open poly. It is metal: red stays at
176 or more in both chips with no dark bar (`textmap.py 7856 14684 7896 14716 1`: B to F across the line's rows without a
break; the open poly rows beside these pads are red 141-161 in chip 2 and 132-157 in chip 1), and the clean shot is pink
without a step (190/120/122).

(8641,14697) east, `px.py row 14699 8639 8690 2 metal,metal1,acid1b`: the ring x 8649-8653, a sliver x 8655-8657 (chip 2
118-130 / 84-95; chip 1 109-115 / 86-95), a second line x 8659-8663, the body from x 8667 in chip 2 and, after an orange
shoulder (130-182 / 82-128 / 43-63 at x 8665-8669), from x 8671 in chip 1. The second line is the east outline of the pad's
poly: the clean shot has it at x 8659-8661 (94-116 / 33-58 / 55-63), cream west of it and pink from x 8665.

`follow.py 8050 14700 W` ends at (7832,14697), `E` at (8296,14698), `follow.py 8800 14700 W` at (8638,14697).

### Piece C: gate X's pad (7742,15605) (connected as drawn; the pad's metal 9 px wider on the west)

The thin metal of gate X (`eof_w16009`; `M 7729,15612 y16010 w=16`, edge lines x 7718 and x 7740) covers 4 % of the
contact: it arrives from the south in the pad's west half, its east edge line in line with the hole's centre (bright
centre x 7737-7747, y 15601-15611 in both chips, green hole in the clean shot at y 15606-15612 on x 7738). The line lies
half on the stack's diffusion (clean shot cream on x 7716-7725, the diffusion's edge line x 7727-7732) and half on field
(pink on x 7734-7742), so its bright body is only x 7730-7735 wide.

- Along the body, `px.py col 7733 15598 15650 2 metal,metal1,acid1b`: bright at y 15626-15634 (chip 2 159-181 / 125-128 /
  78; chip 1 169-189 / 150-176 / 68-96), a dark bar y 15620-15623 (the south outline of the pad's poly: clean shot
  171-178 / 81-84 / 72-81 at y 15618-15620 on x 7738), dim on the pad's poly at y 15616-15618, then the contact's ring. From
  the body's last bright row to the bright centre: 14 px.
- The clean shot's protected strip is unbroken from the body to the hole: `px.py col 7738 15606 15646 2 acid1b` is pink
  (185-196 / 108-129 / 105-119) from y 15622 to y 15636 between the pad's poly and `clk_w`'s upper row, where 12 px east
  the ground is open (`px.py col 7750`: green 109/152/77 at y 15630-15638).
- Nothing else reaches the pad (`bc2_r11.py 7742,15605 --clean` and `7730,15605 --clean`): north, ground beyond the pad
  (23 px on the centre's x, 167/139/85; 17 px on the line's x) and no metal within 54 px, the clean shot green at y 15561-15570 on the line's own x
  (the metal does not run on north); east, ground for 34 px; west, the pad's own row (gate X) to the rail RL3.
- `follow.py 7729 15800 N` runs through to the pad and ends at (7739,15578), its north edge.

- **The pad's metal square** (review round 5; geometry only). It was drawn x 7727-7752 (`M 7727,15605 x7752 w=26`), as if
  the line ended at the pad's south side. The line's west half runs on up the pad's west side to the pad's top:
  `px.py row 15606 7700 7732 2 metal,metal1,acid1b` has the line's west edge line at x 7716-7718 (chip 2 75-78) and its
  lobe at x 7720-7722 (113-120), the same pair as on the body (`px.py row 15630 7712 7726 2 metal`: 83 and 119-134), and
  the clean shot is protected on x 7716-7724 (226-241 / 171-179 / 117-125) where gate X's row is open red-brown on
  x 7702-7712; `px.py col 7721 15560 15626 3 metal,acid1b` has it protected from y 15587 and green at y 15566-15569. East,
  the ring is dark on x 7752-7760 and the clean shot protected to x 7760 (`px.py row 15606 7746 7766 2`). Now `M 7718,15605
  x7754 w=26` (22d74cc0). No contact under the added part (solid salmon, no hole); the nets are the same.

**Limits.** At gate X's pad the line's body is never brighter than red 191 (it lies on an edge line for its whole
length); the reading rests on the clean shot's protected strip and on there being no other metal at the pad. The
pads' poly rows were not followed again (R10 and `eof`'s pieces `bus14742`, `clr14699`), and no `?` item was read.
The metal across the outline bar of each pad's poly (6 px at the bus pads, 8 px at gate X's) is dark in both metal
shots: each join rests on the bar being a single line, on the clean shot's protected colour and on there being no other
metal at the pad (review round 5 says the same).

## Run 5 (2026-12-27): R12 for ten boxes of the west gate column (five units' exit boxes and load ties, drawn firm)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 04:45 +0000. Re-read item R12 for `trace/eof.txt`'s `?` items in the
region (38 at the start; `eof` is a closed prefix, so they are read under this one). This run: the 20 items of five
units of the west gate column under RL1 (rail x 7294-7342; `eof` runs 32-36), each unit's **exit box** (the buried
contact by which the output node's diffusion reaches the poly row that carries the output west) and **load tie**. No
transistor and no net changed: `tools/t.sh bc1 sameconn.py 8124c824` and `.venv/bin/python tools/sameconn.py
8124c824` both end `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings), and no transistor's
W/L or position differs (`tools/netlist.py` before and after, compared by position). No box has a metal over it.

### What it establishes

Each of the five units is a copy of a build whose two boxes are drawn firm elsewhere, found with `tools/findcell.py`
(`--orient 0,m0,180,m180 --layer metal`) and `tools/busl_items.py` at each hit, and each box reads value for value as
those copies along the cuts that decide it (`tools/bc1_r12.py`: one cut, one line of numbers per copy; red, 3x3
means). Every box is redrawn to its ring, with the poly over the centre and the diffusion under it (they were `eof`'s
frame as a `P` rectangle with a `?D` and a `?B` inside it).

| Piece | Units | The build's firm copies | Boxes (as drawn now) |
|---|---|---|---|
| A | u15500, u15760 (260 px apart) | `tla`'s unit `sg`, mirrored (x = 10304 - x, y - 10498): tie `B 2858,4962:2886,4986` (`tla` review round 9), exit box `B 3042,5010:3071,5040` (`tla` run 15, round 19) | ties `B 7414,15461:7448,15487`, `B 7414,15721:7448,15747`; exit boxes `B 7234,15509:7264,15539`, `B 7234,15769:7264,15799` |
| B | u15260 | `wl` (+4142,-7505), `tl4` (-2562,-10194), `bl0` (-1278,413; the one at -4686,-954 for the exit box only), `sel` (+7116,+1387 and six more), `eof`'s own in `bc4`'s region (+3254,+2082; tie firm since `bc4` run 6) | tie `B 7383,15301:7414,15329`; exit box `B 7236,15246:7265,15279` |
| C | u15960, u16175 (217 px apart) | `bl1`'s cell `bl1_invb`, units B and C (-1278,+282 and -1278,+499), the same way up under the same kind of rail; for the tie also, turned over, `bc4`'s T16 and `eof`'s two `vsinv` ties | ties `B 7343,15988:7363,16017`, `B 7343,16205:7363,16234`; exit boxes `B 7232,15984:7262,16013`, `B 7232,16201:7262,16230` |

Equations (`tools/unsure.py --equations`): `eof_w15262` = NOR(`lc1_w7780`, `rcs_mv`), `eof_w15523` = NOR(`eof_w16040`,
`h_eq_r1_n`, `rcs_e4`), `eof_w15998` = NOT `eof_w15781` and `eof_w16218` = NOT `eof_w15781` are FIRM (were DEPENDS).
`eof_w15781` = NOR(`eof_w15128`, `eof_w15262`, `eof_w15523`) is INPUT?: its own two boxes are firm, and `eof_w15128`
(u15100, DEPENDS) is not read yet. Whole trace: 1,472 of 1,648 firm, 48 INPUT?, 487 uncertain items (20 fewer).

### Piece A: u15500 and u15760 against `tla`'s unit `sg`

`T="--at 0,0:u15500 --at 0,260:u15760 --at -4566,-10498,mx=7435:tla"` (`tools/findcell.py 7400 15450 7470 15570`:
u15760 0.97, `tla` 0.83; `bd2`'s two copies of the tie, 0.85, are `?B` themselves and were not used).

- **The tie** (centre x 7425-7439, y 15471-15480). `tools/bc1_r12.py metal,metal1,acid,acid1b row 15476 7400 7448 2
  $T` and `col 7432 15460 15502 2 $T`; the whole rectangle, `tools/bc4_cmp.py metal r 7404 7448 2 15464 15500 2`.
  Chip 2's metal shot along the row, from the ring's east band (the diffusion) through the box: u15500 170, 176, 171,
  155, 125, 94, 69, 57, 61, 70, 95, 133, 163, 179; u15760 172, 174, 166, 147, 118, 87, 67, 64, 70, 77, 99, 134, 159,
  169; `tla` 110, 148, 161, 154, 129, 89, 58, 49, 49, 51, 74, 109, 141, 155. Down the column from the centre into the
  plate: u15500 178, 157, 110, 63, 54, 83, 89, 71, 87, 139, 173; u15760 169, 151, 107, 56, 42, 73, 81, 66, 87, 142,
  177; `tla` 164, 144, 94, 54, 47, 73, 83, 65, 77, 128, 160: a line, a bump, a line, the plate. Chip 1's metal shot
  has one flat band there at all three (42-61; 47-62; 46-68), chip 2's stripped shot a bump (83, 105-109, 79; 75,
  97-102, 84; 101, 117, 80).
- **The diffusion's entry** (corrected after review round 6: the first write-up compared the box's rows with the
  ring's own corner rows, 54-57 against 23-35, which shows nothing). Down the band's east edge line, `col 7417 15440
  15500 2 $T`, against field rows of the same line (y 15440-15456): chip 2's stripped shot is lighter on the box's rows
  (u15500 73-91 against 60-70, u15760 75-99 against 56-72, `tla` 92-112 against 71-80); chip 2's metal shot is not
  (50-60 against 68-73) and chip 1's is not (33-40 against 55-61). The entry stands on that one shot, on the single
  band of 12-14 px between band and centre, and on `tla`'s copy.
- **The exit box** (centre x 7243-7255, y 15518-15532). `tools/bc4_cmp.py metal r 7228 7276 2 15506 15554 2` at the
  three; `tools/bc1_r12.py metal1,acid,acid1b row 15524 7222 7280 2 $T`, `col 7249 15502 15556 2`, `row 15538 7240
  7280 2`, `col 7260 15520 15556 2` (the last two also in `metal`). The band comes in under the box's south-east
  corner: down the column x 7260, where the ring's east line reads 35-48 beside the centre, chip 2's metal shot has
  58, 75, 83, 75 on y 15534-15540 (`tla` 78, 94, 98, 74), chip 1's 106, 98, 78 (`tla` 104, 101, 85) and the stripped
  shot 70, 97, 117, 107 (`tla` 97, 118, 125, 100); below it, on the diffusion's south edge line, the three fall to 37-45, 45-50
  and 33-50 (y 15544-15552), and that line reads 20-45 under the box's middle. The band's own west edge line (x 7264-7266)
  reads 26-44 south of y 15548 and 65-103 on y 15534-15544 at all three (the reviewer's cut). As in `tla` the box's south ring line (y 15534-15541) and that edge line (y 15542-15548) are two lines. The clean shot is
  dark and inverted over all three places alike (trap 28) and adds nothing.

### Piece B: u15260 against `wl`, `tl4`, `bl0`, `sel`

`T="--at 0,0:u15260 --at 4142,-7505:wl --at -2562,-10194:tl4 --at -4686,-954:bl0 --at 7116,1387:sel"` for the exit box
(`tools/findcell.py 7222 15236 7300 15292`: 0.95-0.98), and for the tie `--at 4143,-7505:wl --at -2561,-10194:tl4 --at
7116,1387:sel --at -1278,412:bl0 --at 3254,2082:eof_bc4` (`tools/findcell.py 7352 15286 7440 15340`: 0.97-0.99).

- **The exit box** (centre x 7243-7256, y 15257-15271). `row 15264 7226 7290 2`, `col 7250 15238 15292 2` in the four
  shots. Chip 2's metal shot along the row, from the poly row through the box to the wing: u15260 161, 146, 118, 84,
  68, 67, 56, 61, 95, 143, 175, 180, 174, 163, 147, 115, 69, 37, 33, 39, 55, 96, 141, 163; `wl` 168, 150, 120, 83, 60,
  51, 49, 55, 83, 126, 157, 172, 174, 165, 150, 127, 89, 54, 42, 43, 52, 82, 123, 152; `tl4`, `bl0`, `sel` the same
  within 20. **The wing's entry** (corrected after review round 6: the rows first taken as flanks were the ring's corner rows
  and poly-row edges), `col 7264 15232 15296 2`, down the wing's west edge line against field rows of it (y
  15238-15244): chip 1's metal shot 52-64 on the box's rows against 39-43 (`sel` 47-56 against 40-54 and `wl` 35-38
  against 39-49: neither copy shows it there); chip 2's stripped shot 66-82 against 55-59 (`sel` 68-87 against 59-63,
  `wl` 46-81 against 52-60); chip 2's metal shot shows no fading (35-39 against 45-49).
- **The tie** (centre x 7393-7407, y 15311-15322). `row 15316 7354 7436 2`, `col 7401 15290 15340 2`, `col 7382 15290
  15340 2` in `metal,metal1,acid`. Along the row: the strip 165-171, the ring's west band 52-61, the centre 148-167, a
  line 43-51 (x 7410-7412), a bump 59-70, the plate's east part 137-170; the five copies the same (`wl` 58-66, 135-161,
  56-58, 64, 127-173). **The strip's entry** (corrected after review round 6: `col 7382` is not on an edge line, it lies in the foot):
  the strip's east edge line is at x 7376 (`col 7376 15286 15340 2`: 57-59 on y 15286-15302) and ends at y 15306,
  where the strip widens into the foot (145-170 on y 15312-15326; `wl` the same); the foot runs into the ring's west
  band (x 7382-7390; 52-61 at its darkest on the centre's row, against 43 east, 46 north and 34 south). There is no
  edge line to fade and no flank: the entry stands on the five copies reading the same.

### Piece C: u15960 and u16175 against `bl1_invb`

`T="--at 0,0:u15960 --at 0,217:u16175 --at -1278,282:bl1_B --at -1278,499:bl1_C"`, and for the tie's plate side
`T2="--at 4510,-13728,my=16010:vsinv_a --at 4510,-13511,my=16010:vsinv_b --at 3254,2408,my=16010:bc4_T16"`
(`tools/findcell.py 7340 15975 7400 16045`: `bl1`'s 0.97-0.98, the turned ones 0.92-0.93).

- **The tie** (centre x 7348-7356, y 15997-16010; the box lies at the rail's east edge). `col 7353 15976 16040 2 $T
  $T2` and `row 16005 7330 7384 2` in `metal,metal1,acid`. Down the column in chip 2's metal shot: u15960 the band
  175-180, a line 31 (y 15992), the centre 136-155, a line 48 (y 16014), a bump 83-88, a line 70, the plate 141-173;
  u16175 179, 31, 141-153, 45, 73-76, 66, 137-164; `bl1`'s 178, 33, 145-165, 48, 74-75, 56, 136-165 and 164, 32,
  127-156, 45, 57-59, 51, 131-157. The turned copies (T16, the `vsinv` ties) have a line (43-46) and a rise into the plate on that side, with no bump.
- **The band's entry, in the clean shot under the rail's margin** (the box's west columns x 7343-7352 lie within 10 px
  of the rail's edge x 7342). `tools/bc4_flank.py v 15978 16000 7346 7352 7326 7336 0 0 --layers acid1b` (the box's
  columns against the same rows under the rail just west of it): under the rail the band's south edge is a heavy line,
  74-85 on y 15987-15991 (83/85/45 and 85/50/33, tan band north of it, grey field 160/140/118 south: `tools/bc1_r12.py
  acid1b col 7331 15972 16010 2 --ch rgb`); on the box's columns the same rows read 146-160, and the whole way from the
  band to the centre is two saddles with a tan stripe between (151/130/88, 163/158/108, 125/125/79, then the centre
  181-188/158-174/110-118: `col 7350 15972 16026 2 --ch rgb`). u16175: 71-86 against 143-160; `bl1`'s 65-90 against
  153-172 and 54-74 against 160-181. T16 and the `vsinv` ties were read by the same two saddles (`notes/blocks/bc4.md`,
  "Run 10").
- **The exit box** (centre x 7240-7252, y 15990-16008). `tools/bc4_cmp.py metal r 7230 7286 2 15974 16022 2 --at 0,0
  --at -1278,282`; `row 16000 7214 7284 2 $T` and `col 7246 15976 16024 2 $T` in `metal1,acid`. The band lies along the
  box's top (its south edge is the ring's north line, y 15983-15988, 13-43) and sends a tongue x 7264-7272 south past
  the box's east side. Between the centre and the tongue, along the row: chip 1's metal shot a line 54, a bump 89-91,
  a lighter line 81, the tongue 120 (u16175 57, 97, 87, 126; `bl1`'s 63, 91, 74, 126 and 58, 85, 71, 114); chip 2's
  stripped shot 59, 75-80, 68, 102-114 (`bl1`'s 47, 65-92, 74, 100-125); chip 2's metal shot 51 and a shelf 63-68.
  Where the row arrives from the west: two lines 7 px apart with a bump between (x 7229, x 7236-7237; 68, 75-76, 61).
  From review round 6: the band's south edge line (y 15988-15992 at x 7276-7290) turns south at x 7272-7277 round the
  tongue and closes at y 16010; down the tongue (`col 7268`) the band falls from 181 to 122 with no line across; the
  box's north ring is one line (37-46) on the band's edge. Both ways in are there.

### Ambiguities (run 5)

1. **Not seen at any of the ten: poly, or diffusion, through a box's own ring** (8-12 px of dark). The standing of
   every buried contact in these photos. Each box stands on reading as firm copies of its build do, in three or four
   shots, and where a shot shows it on the entering diffusion's edge line being light on the box's rows and heavy
   beside them.
2. **The copies are firm as drawn and reviewed with their blocks**; only `tla`'s two (run 7, run 15) and T16 with the
   `vsinv` ties (`bc4` run 10, `eof` run 92) have a reading at 1 px on record. What piece C's ties add of their own is
   the flank test under the rail's margin; what piece B's boxes add is the edge line's saddle in two shots.
3. **Piece C's exit boxes have no flank and no protected shot**: the tongue is as narrow as the box's side, and all
   are in the open. The entry is read from the line, bump and lighter line between centre and tongue (8 px, in chip
   1's metal shot and chip 2's stripped shot) and from `bl1`'s two copies reading the same. `bl1` draws the band's tab
   straight down under the box from its top frame and no tongue; `eof` drew the tongue. The photos have both (review
   round 6: the band lies along the box's top and the tongue runs down its east side); which of the two sides the
   box is entered from is not told apart, and it is one net either way.
4. **Piece B's exit box in chip 2's metal shot**: the wing's edge line is no lighter on the box's rows than on field
   rows (35-39 against 45-49). `wl`'s copy is flat in chip 1's metal shot instead. No one shot shows the entry at
   every copy. **Piece B's tie and piece A's ties have less than the write-up first said** (review round 6): the tie
   of piece B has no flank at all, and piece A's ties show the fading in chip 2's stripped shot only.
5. **Piece A's ties in chip 1's metal shot** have one flat band between centre and plate (no bump), as `tla`'s.
6. Noted and left: `eof`'s tongue `D 7266,15978:7280,16006` (and its copy 217 px south) is drawn 6-8 px wider on the
   east than the bright strip x 7263-7273 between its two edge lines; nothing lies under the excess.

## Run 6 (2026-12-27): R12 for u15100's two boxes and the ties of column B's inverters U and X (drawn firm; the VSS arm has no notch)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 05:36 +0000. Re-read item R12, continued: 9 of the 18 `?` items of
`trace/eof.txt` left in the region. No transistor and no net changed: `tools/t.sh bc1 sameconn.py ce950162` and
`.venv/bin/python tools/sameconn.py ce950162` both end `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings), and no transistor's W/L or position differs (`tools/netlist.py` before and after, compared by position).
`tools/unsure.py --equations`: 1,476 of 1,648 firm (4 more), 47 INPUT?, 478 uncertain items (9 fewer); `eof_w15128` =
NOT `rst_n`, `eof_w15781` = NOR(`eof_w15128`, `eof_w15262`, `eof_w15523`), `bc2_p15520` = NOT `eof_w15300` (X) and
`lc3_w9947` = NOT `eof_w15127` (U) are FIRM.

`tools/findcell.py` (`--min 0.7 --orient 0,m0,180,m180 --layer metal`) first, then `tools/bc1_hits.py FILE X0 Y0 X1 Y1`
(new: the `B` and `?B` items every package draws at the box's place in each hit, with the hit's offset as
`tools/bc1_r12.py` takes it), then the cuts.

| Piece | Boxes (as drawn now) | The build's firm copies (offset from the master) |
|---|---|---|
| A | u15100's exit box `B 7233,15109:7263,15146`; its tie `B 7397,15058:7431,15081` | the whole unit, exit box / tie: `bl0` (-1278,413 / -1278,415 and 0,2083 / 1,2084), `cdp3` (259,-7092 / 259,-7090), `eof` west of `cdp3` (258,-6702 / 259,-6700), `sel` (7115,173 / 7116,174), `r9c` (10151,-9284) with `dbus` for the tie (10151,-9282) |
| B | U's tie `B 8626,14974:8649,15008`; X's tie `B 8626,15452:8649,15486` (X is U moved by 1,476) | `lc1` under a thin metal as here (-2669,-7265: `B 5959,7711:5983,7745`), `lc1` in the open (-3756,-7309), this file's column A (-1043,427: `B 7580,15402:7610,15436`, reviewed in rounds 2-3) |

### Piece A: u15100 (the inverter `eof_w15128` = NOT `rst_n`)

`tools/findcell.py 7222 15098 7300 15152` (exit box: 0.93-0.97 at the six) and `7375 15046 7442 15096` (tie: 0.78 at
the same six places and nowhere else: the VSS arm over this copy lowers it). Mosaics of the unit at the seven places:
`cache/scratch/bc1/r6_um_a.png` to `r6_um_d.png`.

- **The exit box** (centre x 7242-7252, y 15121-15135). `T="--at 0,0 --at -1278,413 --at 0,2083 --at 259,-7092 --at
  258,-6702 --at 7115,173 --at 10151,-9284"`; `tools/bc1_r12.py metal,metal1,acid row 15128 7216 7300 2 $T` and `col
  7247 15100 15154 2 $T`. Chip 2's metal shot along the row, from the poly row through the box to the neck: 171, 164,
  158, 154, 146, 118, 78, 64, 70, 63, 56, 81, 130, 159, 166, 162, 156, 144, 113, 67, 44, 53, 57, 59, 86, 130, 151,
  144; `bl0`'s first 176 ... 145, 103, 79, 71, 58, 52, 76, 117, 149, 165, 169, 164, 151, 120, 84, 61, 53, 54, 64, 93,
  134, 162, 163; the other five the same within 25. Down the column: the north band 31-42 (y 15110-15118), the centre
  116-159, the south line 50-62 (y 15138-15146); the copies 31-54, 97-175, 48-68. Between the centre and the neck
  chip 1's metal shot has a line, a lighter shelf and the neck (52-60, 78-79, 100-137; the copies 37-69, 41-81,
  77-147) and chip 2's stripped shot 53, 69-76, 85-141.
- **The tie** (frame x 7378-7432, y 15058-15082: the strip's head x 7385-7394 and the tab's cell x 7409-7424).
  `tools/bc4_cmp.py metal,metal1,acid1b,acid r 7360 7438 3 15046 15094 2 --at 0,0` (the four matrices);
  `tools/bc1_r12.py metal,metal1,acid,acid1b row 15069 7372 7440 2`, `col 7416 15046 15100 2`, `col 7390 15046 15112
  2` at the seven (tie offsets); `col 7390 15040 15096 2 --at -26,0 --at -14,0 --at 0,0 --at 12,0 --at 26,0 --ch rgb`
  for columns through the lobe, the pocket, the strip, the gap and the tab.
  - **The VSS arm lies over the box; `eof`'s notch is not there.** In chip 2's metal shot one dark line y 15072-15074
    runs from x 7360 to x 7426: 54-60 where it is the arm's south edge over the field pocket (x 7360-7375: metal
    181-223 above it, ground 132-162 below), 57-71 across the strip, 26-39 across the gap, 58-63 across the tab's
    cell; it ends on the frame's east line (x 7429-7432). Chip 1's metal shot has it at the same rows (80-88 at the
    lobe, 67-86 across the strip, 59-66 across the cell), with the greenish fringe its metal edges have. Chip 1's clean
    shot is protected down to y 15076 over the whole of x 7360-7423: 180-188 (pink, 185/118/120) over the pocket, 184-201
    over the strip, 164-203 over the cell on y 15066-15070; it fades on y 15076-15080 at every column alike and has
    the margin bar on y 15082-15086 right across. With the edge at y 15057, as drawn, the cell and the strip would
    fade at y 15065-15069. Chip 2's stripped shot has the edge's ghost line on y 15074-15076 and cuts the cell short
    there (centre 100-125 on y 15066-15070, 78-92 on y 15072, 57-72 on y 15074; the copies' centres run to y 15074). The patch that
    fails the two-chip metal test (x 7381-7430, y 15056-15071) is the box under the metal: its north line (y
    15058-15062, 37-80) and two pockets of the metal 6 px tall (the head 132-172, yellowish 171/163/99; the cell
    150-169).
  - **No contact**: no ring; the cells are tan in the clean shot (197/158/127, 199/172/122), red over green by 27-41
    on y 15066-15070. Red falls to green by y 15074-15076 and below it by y 15078 as the margin ends; that fall is the
    same over the field pocket (181/111/114 on y 15072, 130/117/101 on y 15076, 100/120/89 on y 15078 at x 7376), so
    it is the margin's and not a hole.
  - **The strip is not cut.** The copies have the strip run up into the head with no line (165-180 from y 15068 on
    in chip 2's metal shot). Here the line on y 15072-15074 is the arm's edge (above); the clean shot has plain tan
    down the strip on those rows (184/141/118, 197/158/127, 196/164/123, 192/169/118, 191/174/114 on y 15066-15074).
    That shot's bar on y 15082-15084 is the margin bar; both metal shots have plain strip there (162-168;
    164-165). The frame's north line is at y 15060-15062 in all three shots, so the shots are in register. Every row
    of the strip is plain in one shot or the other.
  - **Between the head and the tab's cell** the copies have one dark band in the metal shots (x 7396-7406: 45-76
    here, 47-104 at the six). The protected clean shot has two light lines there (x 7399: 140, x 7408: 117, where the
    frame reads 45-88) and a tan sliver between them (x 7402-7405: 181/140/114, 179/146/116, 177/153/116); field
    under the same metal 26 px west is pink (181-185/111-115/112-115). No field between the head and the cell.
  - **South of the cell**: the arm's edge line (y 15072-15080), a bump (y 15082-15084: 72-85 in chip 2's metal shot,
    77-91 in its stripped shot), a line and the plate from y 15090; the copies have the same below their centre (a
    line 45-62, a bump 72-95, a line 61-80, the plate).

### Piece B: the ties of inverters U and X (column B, under the thin metal x 8637-8650)

`tools/findcell.py 8560 14960 8665 15030`: X 0.95, `lc1`'s 0.92 and 0.84, column A's 0.77 (X's rectangle `8560 15445
8665 15500` finds the same). Mosaics `cache/scratch/bc1/r6_UX_m.png`, `r6_UX_c.png`: U, X and `lc1`'s first copy have
the thin metal over the box's east half; `lc1`'s second and column A's are in the open. `T="--at 0,0:U --at 1,476:X
--at -2669,-7265:lc1_metal --at -3756,-7309:lc1_open --at -1043,427:bc1_A"`.

- **Down the box under the metal, in the clean shot** (protected there; `tools/bc1_r12.py acid1b col 8636 14964
  15020 2 $T`): U 180 (field), 94 (the north line, y 14978), 177-206 (the centre, y 14982-14992), 147 (a light line,
  y 14994-14996), 181-203 (the box's floor south of the tab), 151-156 (a light line, y 15006-15008), 181-207 (the tail
  and the strip); X 181, 93, 165-212, 148, 164-203, 147, 168-206; `lc1`'s covered copy 189, 80, 157-197, 139, 157-189,
  156, 169-203. The two copies in the open are dark there (39-81 over the centre): that shot's rendering in the open.
  No heavy line lies between the centre and the strip (the box's outline reads 47-71): the tail runs up under the
  box.
- **The tab's way in from the west, west of the metal** (`row 14988 8598 8640 2 $T` in `metal,metal1,acid,acid1b`):
  in chip 2's metal shot the tab 148-179, one band x 8622-8630 (U 70, 60, 60, 59, 65; X 77, 76, 75, 71, 81; `lc1`'s
  73, 75, 81, 70, 65 and 82, 66, 69, 65, 59; column A's 97, 79, 75, 70, 70), the centre from x 8634; in chip 1's
  metal shot a line, a bump and a line (U 65, 69-81, 52; `lc1`'s 67, 82-83, 46 and 56, 68-79, 61; column A's 75, 73-78,
  43; X has no bump there: 72, 74, 70, 64, 57); chip 2's stripped shot 78-84, 64-86, 56-96, 86-99, 78-94.
- Matrices: `tools/bc4_cmp.py metal,acid1b r 8600 8668 3 14964 15024 2 --at 0,0 --at 1,478 --at -2669,-7265`. X's
  tail is drawn between its edge lines now (x 8627-8647; it was 8630-8652), and both tabs end at the centre's east
  end (x 8644); U's tab and its end stop at y 14997, inside its south edge line (review round 7).

### Ambiguities (run 6)

1. **Not seen at any of the four: poly through a box's own ring** (8-12 px of dark), as at run 5's ten. Each box
   stands on reading as firm copies of its build do. u15100's exit box has no flank (the neck is narrower than the
   box). U's and X's tab enters west of the thin metal, in the open: the protected clean shot shows the tail's side
   of the box, not the tab's.
2. **u15100's tie in chip 1's metal shot**: the head and the cell are dark orange there (95/46/13, 147/89/28), not the
   cream of that shot's metal, and a strong greenish fringe lies on y 15056-15060 over x 7384-7402, as at an edge of
   the metal. The arm over the box is read from the edge line at y 15072 in both metal shots, the clean shot's
   protected rows and chip 2's ghost line. Review round 7 found the same picture under the rail, where the metal is
   certain (column x 7326): each edge beneath the metal has a green fringe on its north side and orange south of it
   in that shot (131/149/67 at y 15026, 167/182/119 at y 15068, 138/72/25 after). Nothing but the metal's outline
   depends on it (no contact either way).
3. **The copies are firm as drawn and reviewed with their blocks.** `lc1`'s covered copy is under a thin metal like
   U and X and had the same limits when it was drawn; the two in the open are what the tab's side leans on.
4. The `?M` of the thin metal x 8643 over X's box and this file's own over U's are not touched (Not done, 2(b)).
5. Noted by review round 7 and left: a dark band x 7278-7284 across u15100's neck in chip 1's metal shot only; the
   other three shots are plain there.

## Run 7 (2026-12-27): R12 for the load ties of column B's units V, W and Y (drawn firm)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 06:25 +0000. Re-read item R12, continued: 7 of the 9 `?` items of
`trace/eof.txt` left in the region. No transistor and no net changed: `tools/t.sh bc1 sameconn.py 13981665` and
`.venv/bin/python tools/sameconn.py 13981665` both end `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings), and no transistor's W/L or position differs (`tools/netlist.py` before and after, compared by position).
`tools/unsure.py --equations`: 1,479 of 1,648 firm (3 more), 47 INPUT?, 471 uncertain items (7 fewer); `eof_w15127` =
NOT(`eof_w15172` OR `eof_w15300`) (V), `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR `eof_w15127` OR `rst_a`) (W)
and `eof_w16000` = NOR(`bc2_p15520`, `eof_w16560`) (Y) are FIRM.

All three boxes lie under `bc1_dec00_n`'s thin metal (body x 8637-8650, edge lines x 8633 and x 8654), which is dark
over each in both metal shots; chip 1's clean shot is protected from x 8627 to x 8660. The copies come from run 6's
`tools/findcell.py` outputs through `tools/bc1_hits.py`; mosaics `cache/scratch/bc1/r7_V_m.png`, `r7_V_c.png`,
`r7_W_m.png`, `r7_W_c.png`, `r7_Y_m.png`, `r7_Y_c.png` (3x), overlays `r7_ov_VW.png`, `r7_ov_Y.png`.

| Piece | Boxes (as drawn now) | The build's firm copies (offset from ours) |
|---|---|---|
| V | `P 8612,15162:8642,15185`, `B 8620,15158:8651,15193` | the tie of gate K2's load in `lc2`'s cell `lc2_ff` (`B 4840,8673:4874,8707` there), at its placings `e` (-3582,-6311, `lc2`) and `e4` (-3582,-5531, `lc3`), in the open; the master and `eof`'s `ff3` are the same turned half round (`--at -3788,-6475,mx=8640,my=15170`, `-3788,-5695,...`: used through the box only) |
| W | `P 8616,15275:8640,15291` (the tab), `P 8637,15277:8658,15297` (inside the box), `D 8643,15279:8663,15306`, `B 8637,15273:8665,15312` | the tie of gate K1's load in `lc2_ff` (`B 4828,8553:4868,8589`), the same two placings (-3582,-6311; -3582,-5530), in the open |
| Y | `D 8657,15752:8672,15807`, `D 8624,15786:8660,15807`, `B 8614,15776:8643,15811` | `tl3`'s tie `tn1` (-4688,-11321: `B 3926,4456:3955,4491`), under the same kind of thin metal; `sel`'s cell `sel_wr`, six placings in the open (6073,-608 to 6073,910) |

A point (x,y) of `lc2_ff`'s master lies at (13492-x, 23865-y) here: the cell's two boxes come to
`8618,15158:8652,15192` (V) and `8624,15276:8664,15312` (W).

### What the protected clean shot shows under this metal (controls, `tools/bc4_patch.py mean acid1b ...`)

Field: pink, 185/120/112 (x 8640-8650, y 15264-15267, between V's column and W's box) and 178/115/120 (south of Y's
box): red over green by 62-65, green equal to blue. Diffusion: tan, 196/179/133 (V's tail), 195/168/128 (W's strip),
198/177/128 (Y's strip): by 16-27, green 39-48 over blue. Poly over field: 208/150/101 (W's tab), 216/152/107 (Y's
bar), 220/165/116 (V's pad under its own metal): by 54-64. A box's interior: 196/176/126 (V), 191/164/122 (W),
183/153/114 (Y; `tl3`'s 181/155/119): by 20-30. A box's outline against field under the metal reads 54-104 in red
(W's north, west and east lines); the lines inside a box (a poly's edge on the floor, the side a diffusion enters
by) 124-152 (Y's band where the bar's poly comes onto the centre 100-138). Edges carry colour fringes there (a west- or north-facing slope red, the opposite one green), so a line
3-6 px wide is not classed by colour; only plateaus are.

### Piece V

- **Down the box** (`tools/bc4_patch.py col acid1b 15150 15200 8630 8636`): the tail 181-199, a light line 124-149
  (y 15160-15167), the centre 158-206 (y 15168-15182), a light line 131-135 (y 15184-15185: the poly's south edge),
  the floor 145-183, a light line 138-152 (y 15191-15193), the column on south 150-192. East of the centre (`row
  acid1b 8624 8664 15172 15180`): a light line 131-136 (x 8640-8642), then plain diffusion 189-204 (x 8645-8648),
  which runs from the tail to the column with no line (`col acid1b 15150 15200 8645 8648`: 157-211 from y 15150 to
  y 15189). Matrix `tools/bc4_cmp.py metal,acid1b r 8600 8668 3 15136 15200 2 --at 0,0`: nothing under 109 under the
  metal on the box's rows. So the box lies on one diffusion with the tail north of it and the column south of it.
- **The pad's poly into the box, west of the metal** (`T="--at 0,0:V --at -3582,-5531:lc3_e4 --at
  -3582,-6311:lc2_e"`; `tools/bc1_r12.py metal,metal1,acid,acid1b row 15176 8592 8668 2 $T`): one band between the
  pad and the centre, x 8618-8626: chip 2's metal shot 86, 69, 56, 43, 41 here, 105, 88, 75, 61, 62 and 75, 65, 59,
  53, 69 at the copies; chip 1's 70, 64, 57, 44, 38 against 69, 69, 71, 58, 47 and 66, 64, 65, 54, 51. East of x 8628
  the thin metal's west edge line lies in the band here (50, 60, 80 at x 8628-8632, where the copies' centre begins:
  92, 138, 167 and 107, 151, 169). The clean shot has the band at x 8616-8624 (54, 51, 50, 48, 69; `lc2`'s copy 62, 57, 62, 58, 62): the
  open gap between the pad's metal and the thin metal, which shows nothing of what the band is.
- `lc2`'s copy reads in the clean shot as V does (centre 190-207, the same light lines) though no metal covers it
  (chip 1's metal shot is plain over its tail, 147-155); `lc3`'s is dark there (69-116). That shot differs between
  uncovered copies (tracing guide, trap 28); nothing is leant on it at the copies.

### Piece W

- **Classes** (above): the tab is poly over field (x 8627-8633, y 15276-15288), the centre a box's interior (x
  8648-8656, y 15286-15294). The oval ring at (8620,15283) in the clean shot is the open gap between V's output
  metal (x 8580-8604) and the thin metal, across the tab (both chip-2 shots have the tab plain there: 136-168 and
  123-172 at x 8616-8625, y 15278-15290).
- **The tab into the centre** (`tools/bc4_patch.py row acid1b 8622 8668 15285 15289`): the poly 215 (x 8630), a dip
  106 (x 8637), a sliver 133 (x 8640), the box's line 74 (x 8644), the interior 203 (x 8652); single rows 15286 and
  15288 of the matrix: 217, 120, 136, 89, 197 and 207, 104, 122, 84, 209. This is the sequence of a firm entry under
  a thin metal (`notes/blocks/bc4.md`, "Run 11": `bc4`'s T2 197, 121, 162, 76, 188; `tl1`'s three copies 181, 117,
  155, 70, 194; 204, 121, 176, 81, 197; 236, 111, 164, 65, 194). No plateau of field's colour lies between the poly
  and the interior; the narrow field cell beside Y's bar under the same metal (x 8639-8650, y 15766-15772) reads
  175-187 with red over green by 38-51 on its plateau.
- **Down the centre** (`col acid1b 15262 15320 8649 8655`): field 180, the north ring 87-135 (y 15272-15282), the
  centre 174-207 (y 15285-15295), a light line 140 (y 15299), the floor 190-197 (y 15303-15306), a light line 133 (y
  15311), the column 192-198. The south side has no outline; the east line reads 54-75 (x 8662-8665, where the field
  rows beside it read 134-146).
- **Flanks** (`tools/bc4_cmp.py acid1b,metal r 8604 8672 3 15262 15320 2 --at 0,0`, rows 15300 and 15302): the strip's
  top edge line stands west of the box (45-114 at x 8619-8640) and east of it (57-84 at x 8667-8670) and is absent on
  the box's columns (107-183 at x 8643-8658).
- **Chip 2's stripped shot against the two copies** (`tools/bc4_cmp.py acid r 8610 8672 3 15264 15318 2 --at 0,0 --at
  -3582,-6311 --at -3582,-5530`, row 15288): the tab 123-169 to x 8625 (copies 147-154, 151-170), half bright to x
  8634 (93-110 against 114-149, 127-154: the thin metal's ghost), the band x 8637-8646 78, 65, 62, 79 against 78, 71,
  71, 78 and 83, 85, 80, 75, the centre (x 8649-8652, y 15288-15294) 103-139 against 118-157 and 109-160. That shot
  has a dark line south of the centre at ours and at the copies alike (36-68, y 15298-15302): a ring on every side,
  which says nothing of where the diffusion enters (trap 24).
- Chip 2's metal shot is dark over the tab's end and the whole box (20-133 east of x 8628 on y 15274-15300), and chip
  1's has the thin metal's body over the tab's end (104-163, x 8637-8646, y 15270-15282) and the box dark (29-91) but
  for a half-bright centre (67-101 at x 8655-8661, y 15290-15294; `lc2`'s copy 93-151 at x 8649-8658; `tools/bc4_cmp.py
  metal1 r 8616 8670 3 15270 15304 4 --at 0,0 --at -3582,-6311`): nothing is read from them.

### Piece Y

- **Value for value as `tl3`'s** (`T="--at 0,0:Y --at -4688,-11321:tl3"`, with `--at 6073,0`, `6073,303`, `6073,-608`
  for `sel`'s): `tools/bc1_r12.py acid1b,metal,metal1,acid row 15793 8600 8684 2 $T`, `col 8631 15750 15816 2`, `row
  15768 8596 8684 2`, `row 15804 ...`, `col 8608 15750 15816 2`, `col 8649 15744 15820 2`, `col 8666 ...`.
  Clean shot along the box (row 15793): the west band 54-78 (x 8614-8622), the centre 155-188 (x 8626-8634), one
  light line 135 (x 8636-8638), the floor 163-194, a dip 135-142 (x 8648-8650), the tail 161-195; `tl3` 44-70,
  162-186, 121-139, 142-181, 145-156, 164-196. Down the centre (col 8631): the bar 185-231, one band 100-138 (y
  15774-15784; `tl3` 94-142), the centre 149-207, the south line 84-95 (y 15808-15810; `tl3` 73-88). Chip 2's metal
  shot down the same column (bar, band, centre, south line): 68-85, 23-48, 51-92, 25-44 here and 51-73, 21-49, 38-80,
  25-31 at `tl3`.
- **The tail** (col 8666, chip 2's metal shot): plain 164-179 from the strip to y 15804, its end line y 15806-15812
  (`tl3` the same). Its west edge line beside the cell between the bar's end and the tail (row 15768: 65, 55, 69 at x
  8654-8658; `tl3` 46, 45, 61) is absent on the box's rows (row 15793: 124-171 from x 8658): the floor runs east into
  the tail. The dip at x 8660-8662 on row 15793 in the clean shot (82-113; `tl3` 91-137) is the margin's bar: neither
  metal shot has a line there.
- **The cell (8642-8650, 15762-15776)** between the bar's end, the strip, the tail and the box is drawn as field, as
  `tl3` draws its own: 178/131/110 here and 157/114/90 there (between pink and tan, 8 px wide; its west slope reads
  pink, red over green by 43-65). `eof` had drawn the tail across it. The nets are the same either way.
- `sel`'s copies in the open have the centre, one line of 10 px (35-71 in chip 2's metal shot) and the tail; here and
  at `tl3` the thin metal's body lies over that line.

### Ambiguities (run 7)

1. **Not seen at any of the three: poly through a box's own ring**, as at runs 5 and 6. V and Y stand on reading as
   firm copies of their builds do; W on the entry's sequence under the metal, the classes on both sides of it, and
   the same band as its two copies in chip 2's stripped shot.
2. **W has no copy under a thin metal**, and its two copies in the open score 0.74-0.77 on the metal shot (the thin
   metal over ours). What the copies carry is chip 2's stripped shot alone; the clean shot's reading is W's own,
   with controls from V, Y and `bc4`'s T2.
3. **V's poly entry lies in an open gap** (x 8614-8626, between the pad's metal and the thin metal): the clean shot
   shows a dark bar there and decides nothing; the entry is read in the three other shots against the two copies.
4. **Where the poly ends inside each box is not seen**: V's tab is drawn to the light line east of the centre (x
   8640-8642), W's to the centre's east end (x 8658; west of the box the tab's south edge is at y 15291, review round
   8), Y's as `eof` drew the plate (one rectangle to y 15802; `tl3`
   draws a bar, a west arm and a stem onto the centre). No connection depends on it.
5. The `?M` of the thin metal over V's box is not touched (Not done).

## Run 8 (2026-12-27): R12 for the three `?M` of `bc1_dec00_n`'s thin metal over the tie boxes of U, V and X (drawn `M`)

Tom Seddon's loop, Claude Fable 5.2, 2026-12-27 07:15 +0000. Re-read items R12 and R41, the last `?` items of the
region: `?M 8642,14969 y15025` (this file; Ambiguity 7) and `trace/eof.txt`'s `?M 8643,15157 y15198` and `?M
8643,15445 y15492` (its Ambiguity 359). No shape moved; the three lose their `?`. `tools/t.sh bc1 sameconn.py
cf484812` and `.venv/bin/python tools/sameconn.py cf484812` both end `connections identical` (2580 nets, 5421
transistors, 0 errors, 0 warnings). `tools/unsure.py --equations`: 1,479 of 1,648 firm and 47 INPUT? as before, 468
uncertain items (3 fewer). `eof_w17472` = NOR(`bc1_dec00_n`, `eof_w17430`) still DEPENDS: the same metal's last `?M`
(y 17199-17250, in `bc3`'s region) and the ties of its own unit.

Method: tracing guide, trap 27's last paragraph, as `bc4` run 12 (`notes/blocks/bc4.md`, "Run 12"), with what runs 6
and 7 found and `eof` run 126 lacked: copies of each box's build that no metal covers. `tools/bc1_r12_m.py` is the
loop over the three stretches and their copies (`--at`, `--own`, `--cut`); commands run as `tools/t.sh bc1 ...`;
numbers in `cache/scratch/bc1/survey.md` ("Run 8"), views in `cache/scratch/bc1/r8/` (`g_U.png`, `g_V.png`,
`g_X.png`: `tools/eof_gamma.py`, 5x, both metal shots brightened and the clean shot; mosaics `mo_U_c.png`,
`mo_V_c.png`, `mo_V_m1.png`).

| | y | under the metal | copies of the build (offset from ours) |
|---|---|---|---|
| U | 14969-15025 | inverter U's tie box `B 8626,14974:8649,15008`, the tab `P 8616,14977:8644,14997` entering from the west | covered: X (1,478), under this metal; `lc1`'s (-2669,-7265), under `eof`'s thin metal x 5967-5981, firm since `eof` run 84. **Uncovered: `lc1`'s (-3756,-7309), column A's (-1043,427)** |
| V | 15157-15198 | unit V's tie box `B 8620,15158:8651,15193` (wider than the metal on the west), its pad's poly `P 8612,15162:8642,15185`, the column `D 8628,15140:8662,15256` | **uncovered: `lc3`'s (-3582,-5531), `lc2`'s (-3582,-6311)** (the cell `lc2_ff`) |
| X | 15445-15492 | inverter X's tie box `B 8626,15452:8649,15486` (U's build) | U (-1,-478); the same three others, 478 px less in y |

X's box is U's moved by (1,478): the boxes as drawn, and in both metal shots the centre's rows and the south ring
(`bc1_r12.py metal,metal1,acid1b col 8639 14970 15016 2 --at 0,0:U --at 1,476:X476 --at 1,478:X478`: the centre's
peak and the dip south of it fall on the same rows at 478). The north ring's line stands 476 px lower (y 14978 and y
15454: review round 7's point 2, and what `tools/findcell.py` fits), so the two boxes differ by 2 px north of the
centre. Run 8 first read X's rows at 476; review round 9 found it, and X's figures below are those read at 478 (none
changes what is concluded).

The metal's lines on plain stretches (`eof_edgepair.py 8633 8654 15065 15150 --brief --layers metal,metal1,acid1b`):
chip 2 west x 8631 (66 of 86 rows), east x 8654 (86); chip 1 x 8632 (82) and x 8653 (86); the clean shot has no
line there on any of the 86 rows. Its margin lines in the fringed stripped shots (`eof_edgepair.py 8629 8658 15065
15150 --brief --layers acid,acid1 --win 4`): chip 1's at x 8629 and x 8658 (east on 86 of 86 rows), chip 2's at
x 8631 and x 8655 (east on 66).

### What it establishes

- **Traced, firm: `bc1_dec00_n`'s thin metal is one metal from its pad (8642,14910) south across U's, V's and X's
  boxes** (and on, as `eof` run 126 drew it, to the last `?M` at y 17199 in `bc3`'s region), with no pad, no
  contact and no arm on the three stretches.
- Nothing else changes: no net, no transistor, no equation.
- **What is not shown**: on some rows of each box no line in either metal shot is the metal's own (U y 14995-15012,
  18 rows; X y 15469-15488, 20 rows, by `bc1_r12_m.py --own --win 1 --d 20`; V y 15186-15191, 6 rows). There the reading rests on chip 1's two stripped
  shots and on colour (below); a break shorter than the reach of a metal's protection (about 10 px from each end:
  `notes/layers.md`) is not excluded on those rows by the clean shot. Ambiguities 1-3.

### V: the metal's west edge line lies inside the box's bright interior

The box is 13 px wider than the metal on the west, so the metal's west edge line (x 8631-8632) falls inside the
interior, where the two copies in the open have none. `bc1_r12_m.py --cut --only V` (per row, the x where the
brightness falls half way from the centre's peak to the darkest sample on that side):

| centre rows, every second (chip 2: y 15169-15185; chip 1: y 15169-15183, where its centre ends) | ours | `lc3` | `lc2` |
|---|---|---|---|
| chip 2, west half-height x | 8633.1-8633.9 | 8629.3-8630.1 | 8628.5-8629.2 |
| chip 1, west half-height x | 8634.4-8635.2 | 8630.4-8630.9 | 8629.9-8630.7 |
| east half-height x (chip 2 / chip 1) | 8639.9-8642.6 / 8641.3-8642.0 | 8642.5-8643.6 / 8641.3-8642.3 | 8641.8-8643.3 / 8640.9-8642.1 |

So the interior is cut short on the west by about 4 px in both chips on every centre row (3.6-5.2 row by row: 17 rows
in chip 2, 15 in chip 1), and not on the east (the poly's own end). At 1 px (`bc4_cmp.py metal,metal1 r 8616 8661 1 15150 15202 2 --at 0,0 --at -3582,-5531 --r 0`)
chip 1 has a minimum of its own at x 8632 on those rows (65, 60, 56, 62, 81 at x 8630-8634 on y 15172, where `lc3`'s
copy rises 76, 98, 117, 129, 136); in chip 2 the line merges with the ring's band (39 to 79 from x 8626 to x 8632 on
y 15176, where the copy reads 59 to 170).

The east line is the box's own on the box's rows (the clean shot has it at x 8651-8654 on y 15162-15191, and both
copies have it: `bc1_r12_m.py --layers acid1b`, `--at lc3`, `--at lc2`). Outside them it is the metal's (`bc1_r12_m.py
--only V`, and the same at the copies): chip 1 has it on all 50 rows y 15153-15202 where `lc3` has one only on y
15178-15190 and `lc2` on y 15170-15189; chip 2 on y 15153-15165 and y 15176-15202 against `lc3`'s y 15168-15192 and
`lc2`'s y 15167-15189. Together with the cut, and counting a line as the metal's own only two rows clear of a copy's:
**rows with nothing of the metal's own: y 15184-15191 in chip 1, y 15166-15168 and y 15186-15193 in chip 2; in
neither chip, y 15186-15191 (6 rows)**. On those south rows the patch x 8642-8649, y
15186-15191 (`bc4_patch.py mean metal,metal1,acid,acid1b ...`) is brighter and yellower at ours in both metal shots
(104/85/48 and 100/93/62, green over blue by 36 and 30) than at the copies (59-61/35-44/28-32 and 72-73/48-53/37-44,
by 7-12), and brighter in chip 2's stripped shot (154/78/70 against 77-80/53-67/43-45).

Chip 1's stripped shots: the clean shot is protected round the box, where both copies have the heavy outlines of the
open (`bc1_r12.py acid1b row 15177 8626 8660 2 --at 0,0:V --at -3582,-5531:lc3 --at -3582,-6311:lc2`: 178, 152, 143,
149, 131 at x 8650-8658 against 134, 92, 51, 38, 49 and 139, 104, 69, 50, 51; `col 8647 15152 15200 2`: 134-211 from
y 15152 to y 15200 against 51-100 at the copies' north and south outlines). **`lc2`'s copy is bright at the centre
though no metal covers it** (183/175/134 against V's 169/167/134 and `lc3`'s 120/110/85; run 7): the centre's
brightness alone does not separate, the outlines do, at both copies alike. The fringed shot has the metal's east
margin line (x 8658 within 1 px) on 10 of 50 rows and with a 4 px window on 25 (y 15153-15168, 15176-15184), where
`lc3` and `lc2` have it on none: support only, since it is also missing on the plain rows south of the box.

### U and X: the box is as wide as the metal (trap 27 (b))

`bc1_r12_m.py --cut --only U`: the interior's two edges stand at the same x at the three covered copies and the two
uncovered (west 8633-8635, east 8643-8646), and with `--own --win 1 --d 20` neither metal shot has a line of the
metal's own for 18-22 rows running: the box's lines stand 2-4 px inside the metal's. What shows the metal, chip by
chip:

**Chip 1's clean shot: protected over the whole box** (mosaic `mo_U_c.png`; `bc1_r12.py acid1b row 14989 8632 8652
2 --at 0,0:U --at 1,478:X --at -2669,-7265:lc1m --at -3756,-7309:lc1o --at -1043,427:colA --at 0,-75:pad --ch rgb`):
the centre's plateau (x 8634-8640) is cream at U (183-193/172-186/106-141), X (160-185/171-180/120-138) and `lc1`'s
covered copy (186-196/158-167/113-134), and dark with heavy outlines at the two in the open (86-96/59-69/57-67 and
70-85/59-68/48-60). The floor south of the tab (x 8636-8643, y 15000-15005) likewise: 183/171/132, 164/161/136,
173/152/130 against 137/126/85 and 90/100/65. **By itself this is weaker than it looks** (review round 9): `lc2`'s copy
of V's box is as bright with nothing over it (183/175/134; Ambiguity 3), so a cream interior is not proof of a
metal; the outlines are what differ. Chip 1's other two shots separate the floor rows better (`bc4_patch.py mean
acid1,metal1` on the same patch): the fringed shot has 192/152/100, 178/150/113, 177/146/105 at the covered three
against 67/52/24 and 91/56/27 in the open, and chip 1's metal shot 98/97/52, 87/92/49, 99/101/52 (green level with
red) against 84/73/48 and 67/62/42.

**Chip 1's fringed shot: the metal's east margin line runs across the box** (`bc1_r12_m.py --at NAME --xw 8629 --xe
8658 --layers acid1 --win 1 --brief`; a line within 1 px of x 8658, which is 4 px outside the metal's edge line and
8 px outside the box's):

| | U's rows (65) | X's rows (56) |
|---|---|---|
| ours | 59 (not y 14996-15001) | 56 |
| `lc1`'s covered copy | 59 | 47 |
| `lc1`'s in the open | 6 | 0 |
| column A's in the open | 0 | 4 |

**Both metal shots: where the east line stands** (`eof_edgepair.py 8630 8651 Y0 Y1 --win 6 --brief --layers
metal,metal1`, the pair and the rows moved to each copy; x given in U's coordinates):

| rows | U | X | `lc1` covered | `lc1` open | column A |
|---|---|---|---|---|---|
| centre, y 14984-14996: east line, chip 2 / chip 1 | 8653 / 8652 | 8651 / 8652 | 8652 / 8652 | 8650 / 8650 | 8649 / 8649 |
| the same rows: west line | 8628 / 8630 | 8629 / 8629 | 8629 / 8630 | 8630 / 8631 | 8630 / 8631 |
| north ring, y 14974-14983: rows of 10 with an east line | 10 / 10 | 10 / 10 | 10 / 10 | 2 / 3 | 5 / 10 |
| south, y 14997-15010: east line | 8648 / 8648 | 8648 / 8647 | 8649 / 8650 | 8647 / 8647 | 8648 / 8647 |

On the 13 centre rows the east line stands 2-3 px further east at the three covered copies than at the two in the
open, in both chips: the metal's edge line (x 8653-8654 on plain rows) merged with the ring's (x 8649-8650); the
west line is the box's own at all five. On the north ring's rows the covered copies have an east line on every row.
**On the south rows (the floor south of the tab and the south ring) all five read alike: no line there is the
metal's own.** In chip 2 the band's outer flank still stands where the plain rows have it (`bc1_r12_m.py --cut
--flank --only U,X --layers metal`: half-height x 8656.1-8657.3 on U's rows y 14965-14995, plain and box rows alike, against 8654.5-8655.8 on the open
copies' centre rows; at X 8656.8-8657.2 on y 15459-15483 against 8649.9-8656.8, the two closest on the centre rows,
0.1 px apart; on U's rows y 14997-15011 the measure fails, the band being darkest further west): 0.3-2 px, of the
size of the registration between copies, so support only.

**Colour at the centre** (`bc4_patch.py mean acid1b,acid,acid1,metal,metal1` on x 8636-8644, y 14986-14992 moved to
each copy): chip 2's metal shot is yellow at the covered three (217/189/111, 204/162/83, 176/128/63: red over green
by 28-47) and near neutral at the two in the open (136/128/75, 139/125/73: by 8-13); chip 2's stripped shot is red
over green by 6 (U), 36 (X), 27 (`lc1`) against -3 and -1; chip 1's metal shot does not separate them (18-40 against
14-16). On the floor rows (x 8636-8643, y 15000-15005) both metal shots have green over blue by 34-48 at the covered
three and 19-25 at the two in the open, on dark values (red 67-123): weak.

### No pad, no contact, no arm (all three)

- **No pad**: where both lines are found they stand 21-23 px apart in chip 2 and 19-23 in chip 1 on U's and X's rows
  and 20-21 in chip 1 on V's, as on plain stretches (22-24, 20-22), on no row 25 or more (`bc1_r12_m.py`); the
  views `g_U.png`, `g_V.png`, `g_X.png` show no square ring and no widening.
- **No arm**: `eof_marm.py v 8643 14930 15520 --w 14`: no stretch of either flank without an edge line.
- **No hole**: `eof_greenw.py 8633 8654 14895 15065` (and `... 15140 15210`, `... 15435 15500`): between the lines
  green patches 4-6 px wide on a row (32, 24 and 45 px in all: U x 8641-8644, V x 8636-8639, X x 8640-8645; and a
  sliver as narrow down the same x on the floor rows south of U's and X's centres, 58 and 60 px) against
  the end pad's hole, 94 px and 12 wide (8635-8646, 14908-14923). Each lies on the falling east slope of a box's
  bright centre, and the rising west slope is red (U, row 14989 in the clean shot: 157/126/74 at x 8632, the
  plateau, then 146/168/140 and 88/118/108 at x 8642-8644): the colour fringe of an edge (run 7), not a block.
  `lc1`'s covered copy has neither tint (156/133/91; 179/158/131, 148/140/112). On the plateau chip 1's fringed
  shot is red over green by 32-44 at U and 49-68 at X where the pad's hole is green over red by 12-34 round its centre (`bc1_r12.py
  acid1 row 14989 ... --ch rgb`). Chip 2's stripped shot is green at x 8642-8646 at U (93-63/125-88/72-34: green over
  red by 25-40) and at X (by up to 20), and green too, less strongly, at the two copies in the open, where there is
  no metal to make a contact (130-90/152-102/87-63 and 125-75/146-81/78-44: by 12-26 and 6-22): the box's own floor
  east of the tab's end (trap 26), stronger under the metal (review round 9: run 8 had "as green"). The pad's real
  hole is not green in that shot (109-115/102-106/47-49 at x 8640-8642, y 14914), so this green says nothing of a
  contact either way. `eof_map5.py` maps of the pad, U, X and
  both `lc1` copies say the same.

### Ambiguities (run 8)

1. **Rows with no line of the metal's own in either metal shot**: U y 14995-15012 (18 rows) and X y 15469-15488 (20 rows:
   the box's floor south of the tab and its south ring; `bc1_r12_m.py --own --win 1 --d 20`), V y 15186-15191 (6 rows). At U and X they rest on chip 1's
   clean shot (protected) and its fringed shot's margin line (missing at U only on y 14996-15001), with chip 2's
   stripped shot, the flank and the colours as support; at V on the clean shot's light outlines and the brighter,
   yellower patch in both metal shots. Metal protects about 10 px beyond its ends, so a break of fewer than about
   20 px inside those rows would leave the clean shot as it is; nothing was found that suggests one. The fringed shot's margin line
   narrows it: unbroken on X's 56 rows, missing at U only on y 14996-15001. Review round 9 could not exclude a break
   shorter than about 10 px inside U y 14997-15001 or y 15006-15010, or X's rows 478 px south. This is the
   standing of `bc4`'s stretch C and of `eof` run 126's two latch node boxes.
2. **U and X rest more on chip 1 than on chip 2.** Chip 2's own evidence is the east line's place on the centre and
   north-ring rows (2-3 px, against a registration between copies of about 1 px, the west line agreeing within 1-2
   px at all five), the centre's colour in its two shots, and the lines reaching the box at both ends. Review round 9 agrees that chip 2 alone shows little (the east flank
   about 1.5 px east of the open copies', the floor 15-40 brighter).
3. **`lc2`'s uncovered copy of V's box is bright at the centre in chip 1's clean shot** (trap 28: that shot differs
   between copies in the open). V's reading does not use the centre's brightness.
4. The copies are firm as drawn and reviewed with their blocks; `lc1`'s covered copy stands on `eof` run 84's
   reading of its own thin metal.
5. Not this run's: the same metal's last `?M` (y 17199-17250, over the tie box of `nor17`'s load, in `bc3`'s region), which
   keeps `eof_w17472` from being firm for its input `bc1_dec00_n`.

## Review

### Round 1 (full review), 2026-11-27: piece `s01w`

A fresh Claude Fable 5.2 agent, on commit de735bd, 8 images in `cache/scratch/bc1/review-1/`. Told to suspect:
which row meets which pad (a step of one track under the vertical metals would swap or misname the inputs), a
contact from either row to a vertical metal (the speck at (7654,14872)), the two pads, the metal stretches to
x 8040 and their join to the earlier drawing, and which bus line turns south where.

**No finding changes a connection.** One geometry remark, fixed: the two new metals were drawn 14 wide and are
about 20 (y 14818-14838, y 14862-14882); the earlier-drawn parts sit up to 4 px off the metal (left as drawn).

Checked and found correct by the reviewer: `busl`'s rows end at x 7550 on the same bands (y 14816-14838 and
y 14859-14881) and each runs straight to its own pad (the field lines y 14806, 14849, 14892 carry no poly from
x 6860 to the pads: no track step); no contact to the vertical metals (no ring in either metal shot, no hole in
the clean shot, the rows keep their 18 px width; no branch); the speck at (7654,14872) an artefact (the same
pattern on the row y 14914 under the same step of that metal); both pads with ring and bright centre in both
chips, a hole in the clean shot, field north and south, open poly west and metal leaving east only; both metals
continuous in both chips over plain field; row 0 feeds the outer L (south at x 8186, `r8_b5_q`) and row 1 the
inner (x 8143, `r8_b4_q`), 24 px apart at the corner. Could not check: chip 2's stripped shot under the wide
metals (fringes), so "no contact" there rests on the two metal shots and the clean shot; the three vertical
metals over the rows are drawn by no package at this height.

Connections before and after the fix (commit de735bd against the fixed tree):

    tools/t.sh bc1 sameconn.py de735bd            ->  connections identical
    .venv/bin/python tools/sameconn.py de735bd    ->  connections identical

Recorded 2026-11-27 09:11 -0600.

Round 1: no findings that change a connection.

### Rounds 2 and 3 (one full review in two halves), 2026-12-19: the file's own gates, wires and ports (run 2)

Two fresh Claude Fable 5.2 agents started together on commit 96165f3b, the first full review of what this file drew
in 2026-11-15. **Round 2: the west half** (x 7000-7960): the NAND under RL3, the two `bc1_drv` cells, their output
wires, the NAND's inputs, the six data lines with their contacts; images in `cache/scratch/bc1/review-2/`.
**Round 3: the east half** (x 7960-8700): column A's six gates, the channel metals, the decoder's two output polys
and the thin metal x 8642, the data lines' east ends; 20 images in `cache/scratch/bc1/review-3/`. Both checked the
wires that cross x 7960 (the six data rows, the two bus metals). Told to suspect, west: the stack's east part, the
drivers' active areas and S-shaped gate, the load ties and buried contacts, two metals end to end on x 7795 and
x 7838, every pad all round, cell 1's output poly, the data rows under the wide metals (trap 10), the jogs of the
two long metals; east: which track feeds which gate row, the order of each NAND's rows, the stacks' edges, the six
load ties and hooks, the metals end to end on the tracks x 8012-8229, the seven jogs, the two nested output polys,
the contact (8642,14910) and the `?M`, the pad (8229,16107), line 2's step and both feet.

**No finding changes a connection, in either half.** Two geometry-only findings, both confirmed in the photos and
fixed:

1. (Round 2) **The NAND stack under RL3 also runs west of the rail**: the trace began it at x 7637; both metal shots
   have an edge line across both bands at x 7618-7625, and chip 2's stripped shot is red over green at x 7625-7632
   and green over red west of the line. Confirmed (`tools/bc1_stack.py 7590 7710 15477 15500 15524 15545`: the line
   in both chips on all four rows; `bc1_stack.py v 15430 15610 7628 7631`: the bands' edges and a bottom edge
   y 15552-15558; `tools/px.py row 15500 7604 7646 3 acid,acid1b`). Added `D 7622,15442:7645,15552`; the two
   pull-downs are about 130 wide. Overlay `r3_fix_w.png`.
2. (Round 3) **The hook legs of the NAND loads (gates 3-5) were drawn 10 px too far west**: drawn x 8422-8441, the
   leg lies between edge lines at x 8427-8434 and x 8444-8452 in both metal shots at y 15452, 15622, 15800, and the
   hook's top edge begins at x 8430-8431 (y 15416, 15590); field at x 8410-8425. The inverters' legs are where drawn
   (edges x 8426 and x 8442). Moved to x 8431-8446 (and the bar above to start at x 8431) in the three NANDs.
   Overlay `r3_fix_e.png`.

Also noted and left: the inverters' stacks are about 44 wide and drawn 50 (in the notes already, "Run 2").

Checked and found correct, west half: the stack's east part is diffusion and one piece with the stack under RL3
(the only edge across the bands east of the rail is x 7753-7756 in both metal shots; chip 2 stripped 14-25 inside
against 0-8 east; no other poly crosses); the drivers' active areas (16-17 against -8 to 6 on field), the S gate one
poly, master and copy differing only in the two output polys and the land's contacts; all three ties and the three
output boxes with plain centres and one dark band to their strip, each tie on the output side; 30 px without metal
in both chips on x 7795 at y 15053-15082 and none on x 7838 over y 15267-15474; all nine pads all round (no second
poly; metal runs on only through (7795,15304) and (7880,16252) as drawn; 8 px of ground between the pad (7795,15435)
and band 1); both bands reach their own pads; cell 1's output poly one poly with no tap; each of the six verticals
ends on its own row's pad with no hole at the crossings above, the six rows straight from x 7000 to 7960; all ten
corners are corners; RL2 joins the VCC feed and RL3 the VSS vertical; `tools/bd1_audit.py` a hole for every drawn
contact and no undrawn metal.

Checked and found correct, east half: `tl5_tracks.py` on all six tracks, all seven jogs and both bus metals (every
end-to-end pair has bare ground in both chips, 28-200 px; every corner a corner; contact holes only at the drawn
contacts; the bus metals plain across x 7960 and x 8040-8045); each gate row and output poly one poly from its drawn
pad to the stack or box, field under the neighbouring tracks west of each pad; the NAND rows' order, the series
bands (tan, no contact) and the equations; the NAND stacks' east edge line x 8398-8407; all six ties (plain centre
between two dark bands, the leg open into the strip on the output side; the hook's colour diffusion-like); six
output boxes of one build; the inner L from (8100,14913) to the row y 14870 and the outer from (8056,14960) to the
row y 14913 with ground between, the three rows straight under R1 and the VCC vertical with no contact; the pad
(8229,16107) (field east at y 16107, 6-9 px of ground to `eof`'s pad below); line 1 ending on the pad (8075,14084)
and line 2 on (8463,14083), lines 3-6 in order through x 7930-8060; nothing of `eof` or `bc2` contradicting the
photos where it touches.

Could not check: poly overlap inside the buried-contact boxes (trap 42); the 20 px strip below each driver's bottom
gate band reads between field and diffusion (it affects only W); the west reviewer's scan for metal arms was weak, so
"no arms" rests on the views and the audit; `cellcheck.py` was not run by the reviewer (the tracer's overlay of the
copy is in "Run 2"); the `?M` over U's tie box (no contact seen: the metal is not widened, and X's box under the same
metal is the same picture; continuity across the two dark bars is not shown: Ambiguity 7 stands); a possible second
contact on gate 3's VCC land at about (8528,15510) (the same net).

Connections before and after the fixes (commit 96165f3b against the fixed tree), and for run 2's own re-read fixes
(commit 98fd27c against 96165f3b):

    tools/t.sh bc1 sameconn.py 96165f3b            ->  connections identical
    .venv/bin/python tools/sameconn.py 96165f3b    ->  connections identical
    tools/t.sh bc1 sameconn.py 98fd27c             ->  connections identical
    .venv/bin/python tools/sameconn.py 98fd27c     ->  connections identical

Recorded 2026-12-19 15:40 +0000.

Round 3: no findings that change a connection.

### Round 4 (full review), 2026-12-26: run 3 (R16 for `eof`'s channels in the region)

One reviewer (a fresh agent, Claude Fable 5.2), commit 29f40886, a batch of three pieces: 1, the west gate column
(x 7200-7600, y 15040-16290); 2, the units under RL3 (x 7600-7780, y 15560-16000); 3, column B (x 8520-8850,
y 14950-15830). Images in `cache/scratch/bc1/review-4/` (22).

Told to suspect. Piece 3: whether V's node begins at y ~15127 under the rail and in the gap; whether V's strip is one
diffusion across the 7 px step and with the node; the band between V's two gate rows (trap 38); both ends of Y's column
in the gap and where X's begins; whether the widening `P 8568,15274` still meets the arm's column and the plate as one
poly, and its top edge across its width; U's pad corner; the east edge x 8797 left 3 px past its line. Piece 1: the ring
units' rows' east ends (x 7390) and north edges; the strip, step and plate of `bc1_ld_n`'s load; the loads' plates' far
ends (channels 12-17, 19). Piece 2: the rows' ends east of the rail and the lower stack's diffusion edge at x ~7706.
Everywhere: edges 5-7 px off, which the run had mostly left; diffusions in the open gaps that run past their edge lines,
node bands too tall, a stack's foot short, a plate's end off, a box's end under a rail.

Checked, at 4x and more in two to four shots with `tools/wl_edges.py` and `tools/px.py` cuts, and found correct: V's
node from y 15124 (field north of it); the strip one diffusion; the band between V's rows diffusion; Y's column's lines
at y 15661 and y 15819; X's at y 15449; the widening, the column and the plate one poly; the ring rows ending at
x ~7386; channels 5-7 and 12-20 real; piece 2's edges. Not checked: the `?` ties, the thin metals' contacts, channel 26,
the west column's flags under 7 px.

Findings: seven, none changing a connection. Each was cut again by the tracer (`tools/wl_edges.py col`, four shots; the
numbers are in the table and the list of "Run 3") and confirmed:

1. `D 8655,15235:8690,15257`, the pocket band: its north edge is y 15238-15239 at x 8668-8684; the line at y 15231 is
   the arm poly's south edge (the arm ends at x 8672). Geometry only. Confirmed (y 15238-15240 at x 8670 and x 8680):
   y0 back to 15240, as it was before the run.
2. `D 8655,15318:8674,15358`: the south edge is at y 15365-15366, drawn 7-8 px short; it does not reach the third
   gate's row. Geometry only. Confirmed (y 15365-15368): y1 15362.
3. `D 8738,15309:8780,15424`: the north edge is at y 15301-15302, drawn 7 px inside. Geometry only. Confirmed
   (y 15302): y0 15305.
4. `D 8760,15018:8800,15058`: the foot line is y 15052-15054, drawn 4-6 px past. Geometry only. Confirmed
   (y 15052-15057): y1 15052.
5. V's strip: the 7 px step is at x 8660-8668, in the open east of the thin metal, not hidden under it. Geometry only.
   Confirmed (north line y 15115-15117 at x 8655, 15120-15121 at x 8664, 15124 at x 8672): the two rectangles now meet
   at x 8662-8666, and the trace's comment and these notes say where the step is.
6. `clk_w`'s upper row: at x 7700-7708 its south edge is y 15668-15671, drawn y 15660; the bend lies further east
   than the two rectangles have it. Geometry only. Confirmed (y 15668-15673 at x 7696, 7703, 7708): the west rectangle
   to x 7710.
7. The strip of `bc1_ld_n`: the step is at x ~7584 (south edge y 15475 at x 7580, y 15462 at x 7588), drawn at x 7592.
   Geometry only. Confirmed: the wide part to x 7586, the output strip from x 7576.

Fixed in 26f746e4 (`trace/eof.txt`, findings 1-6) and in the commit of this record (`trace/bc1.txt`, finding 7).
Connections before and after the fixes (the reviewed commit 29f40886 against the fixed tree; `TRACE=eof` and against
the claim's commit 68d5863a the same):

    tools/t.sh bc1 sameconn.py 29f40886            ->  connections identical
    .venv/bin/python tools/sameconn.py 29f40886    ->  connections identical

Full extraction after the fixes: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings. The reviewer's own
`sameconn.py 68d5863a` (with `TRACE=eof,bc1`) at 29f40886: `connections identical`.

What the findings say about the method: a line read at one column beside a poly's end can be that poly's edge
(finding 1: cut a band at two or three columns clear of its neighbours), and five of the seven were edges 4-8 px off
that `tools/bc1_r16.py`'s filter (8 px in three shots) had passed over or that the run had left.

Recorded 2026-12-26 09:55 +0000.

Round 4 (at 29f40886): no findings that change a connection.

### Round 5 (full review), 2026-12-27: run 4 (R11 for `eof`'s seven contacts in the region; pieces A, B, C)

One fresh reviewer (Claude Fable 5.2), given the three pieces with their claims (each line's metal ends on its pad;
no other metal is on any pad; gate X's thin metal ends on its pad from the south and does not run on) and told to
suspect: gate X's pad (the line drawn 13 px off the contact's centre, dim for its whole length); (7836,14697) east
(23-24 px without bright metal, and the stretch x 7872-7884 that a class tool calls open poly); (8251,14739) west
(24 px in chip 2); (8641,14697) east (28 px in chip 1); a neighbouring line touching a pad. It read the pads at 4x to
6x in up to four shots (`cache/scratch/bc1/review-5/`: `c3.png`-`c5.png`, `b1.png`, `ab_mid.png`, `ab_east.png`,
`a_west.png`, `hop.png`, `strip_w.png`), took 1 px profiles on every arm, ran `tools/tl5_tracks.py h` between the rings
and `tools/follow.py`.

**One finding, geometry only, confirmed and fixed**: the metal square of gate X's pad is wider on the west than drawn:
the thin metal's west half runs on up the pad's west side to about y 15594 (chip 2's edge line x 7716-7718 and lobe
x 7720-7722 on every row y 15600-15612; clean shot protected on x 7714-7726, from y 15586 on x 7721; open green north
of it at y 15566-15572). Checked here (piece C's last item: the same rows and column, and the east side). `M 7727,15605
x7752 w=26` is now `M 7718,15605 x7754 w=26` (`trace/eof.txt`, 22d74cc0). No label added.

    tools/t.sh bc1 sameconn.py d9a4e869            ->  connections identical
    .venv/bin/python tools/sameconn.py d9a4e869    ->  connections identical

Full extraction after the fix: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings.

**Checked and found as drawn**: gate X's thin metal is one metal between its two pads (bright over field at
y 15705-15795 in both chips, an unbroken pink strip beside it in the clean shot); one bar of 6-8 px between its last
bright row and the ring (the pad poly's south edge, which shows outside the metal too); no other metal at the pad
(ground north and east, open poly west to RL3; the S-shaped dark line north of the pad is also in chip 2's stripped
shot: an outline); `follow.py`'s two contact candidates on the wire are pass-overs. All six bus pads: ring, the pad
poly's outline as one 6 px line, the body; a sliver of pad metal between ring and outline at (7792), (8597), (8641) and,
off the centre row, at (7836); (8251) west has a ring of 10-12 px; the stretch x 7872-7884 is a dim notch in the line's
north edge in both chips with bright metal on its south half (chip 1 212-230 / 179-207) and uniform pink in the clean
shot; no stretch without metal between the rings; 5 px or more of ground north and south of every pad across its whole
width, green in the clean shot. The two hops under the three rails are straight and continuous. Nothing undrawn on
x 7760-8240 or x 8566-8696 of the two lines.

**Not checked**: the metal across each outline bar (dark in both metal shots: the joins rest on the single line's
width, the protected colour and there being no other metal); the eastern metals beyond x 8700, and x 8696-8700 of
piece B; no `?` item.

Recorded 2026-12-27 04:05 +0000.

Round 5 (at d9a4e869): no findings that change a connection.

### Round 6 (full review), 2026-12-27: run 5 (R12 for ten boxes of the west gate column; pieces A, B, C)

One fresh reviewer (Claude Fable 5.2), the branch at ba6467f3, images in `cache/scratch/bc1/review-6/` (16 used).
Told to suspect: any box whose diffusion does not enter it (a field gap at the ring; traps 28 and 46), piece C's exit
boxes most (no flank, no protected shot, `bl1` drawing its copy without the tongue); piece C's ties, read in the clean
shot under the rail's margin with one heavy line in both metal shots; piece B's exit box in chip 2's metal shot;
whether each "firm copy" is the same build and is itself right; a poly lost under an old frame-sized rectangle, a `B`
that no longer covers its overlap, boxes off their rings; the plate's side of each tie.

What it checked: both `tools/sameconn.py 8124c824` runs (identical) and the equations' figures; every copy by overlay
or by cuts value for value (`tla` mirrored; `wl`, `tl4`, `bl0`, `sel`; `bl1` B and C), all firm in their files; piece
C's ties in the clean shot, with controls of its own on the same rail's margin where a band edge faces field (y
15280-15284, red 52-100, and y 15546-15548, 59-95: the line is kept there, and the margin is not inverted); piece A's
exit boxes (the band's west edge line 26-44 south of y 15548, 65-103 on y 15534-15544, at all three); the patch east
of piece A's exit box (7268-7279, 15508-15523: field) and the ground north of its tie (field to y 15380); u15760's and
u16175's shapes on their features; the plate reaching each tie's centre; each `B` covering its overlap and within 3 px
of its ring.

Findings, each checked by the same cuts and confirmed; none changes a connection:

1. **Piece A's ties, the statement of the diffusion's entry** (comment in `trace/eof.txt` and "Run 5"): "54-57 against
   23-35 north and south" compared the box's rows with the ring's own corner rows. Against field rows of the same edge
   line only chip 2's stripped shot is lighter on the box's rows. Confirmed (`tools/bc1_r12.py metal,metal1,acid col
   7417 15440 15500 2`: 50-60 against 68-73, 33-40 against 55-61, 73-91 against 60-70). Statement corrected in both
   places. Geometry only (a comment).
2. **Piece B, the same kind of flank.** Exit box: the rows used were poly-row edges and corner rows; on field rows the
   wing's edge line shows no fading in chip 2's metal shot, and does in chip 1's and in the stripped shot. Tie: `col
   7382` lies in the foot, not on an edge line; the strip's edge line is x 7376 and ends at y 15306. Confirmed (`col
   7264 15232 15296 2`; `col 7376 15286 15340 2`, `row 15300` and `row 15318 7356 7392 2`). Statements corrected in both
   places; the tie's entry is now said to stand on the copies. Geometry only (comments).
3. **Piece C's exit boxes: the tongue and the entry straight down from the band are both there**; `bl1_invb`'s
   polygon omits the tongue (`bl1`'s file: geometry, in the handoff). Confirmed from the matrix of "Run 5" (x
   7266-7270 bright from the band down to y 16008). Nothing to redraw here; the comment and Ambiguity 3 say so now.

Could not check: poly or diffusion inside any ring's 8-12 px; any copy of pieces A or B in a protected shot (all are
in the open, the clean shot inverted there); which side piece C's exit box is entered from.

The fixes are comments in `trace/eof.txt` and text in these notes. `tools/t.sh bc1 sameconn.py ba6467f3`: `connections
identical` (229 nets, 300 transistors before and after); `.venv/bin/python tools/sameconn.py ba6467f3`: `connections
identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings).

Round 6 (at ba6467f3): no findings that change a connection.

### Round 7 (full review), 2026-12-27: run 6 (R12 for u15100's two boxes and the ties of inverters U and X; pieces A, B)

One fresh reviewer (Claude Fable 5.2), the branch at c70a7396, images in `cache/scratch/bc1/review-7/` (20 used).
Told to suspect: piece A's tie most (the dark line across the strip at y 15072-15074 in the metal shots and the bar at
y 15082-15084 in the clean shot, either as a real field gap; whether the VSS arm is over the box, notched, or in
contact with it; chip 1's metal shot over the box; field between the strip's head and the tab's cell); the exit box
(no flank; whether u15100 is the copies' build and the copies right; a gap between the east ring and the neck); piece
B (the tab's way in, not seen; whether the five are one build and `lc1`'s covered copy under the same kind of metal;
a field gap in the tail under the box; X's narrowed tail, the tabs' ends, each `B` on its ring and over its
overlap); anything a redrawn shape now touches.

What it checked: the four equations (FIRM), both `tools/sameconn.py ce950162` runs (identical) and its own extraction
of ce950162 against the tree (all 5,421 transistors with the same position, W and L). Piece A's tie with controls of
its own in the field pocket (columns x 7364-7376): the metal shots' line y 15070-15076 has the same profile over the
pocket as over the strip (chip 2: 111, 59, 55, 91, 132 against 122, 65, 55, 91, 135), and both chip-1 stripped shots
have plain strip on those rows (clean 192-196); the bar y 15080-15086 of both chip-1 stripped shots crosses the
pocket too, where both metal shots have bare ground, and both metal shots have plain strip there; the frame's north
line is at y 15060-15062 in all shots and the strip's flank lines run unbroken to the band. Head to cell: the sliver
x 7402-7404 has the head's hue (176-180/131-134/111-113 against field 183/114/113), the lines beside it read 132 and
109 against 46-78 for the frame. The arm: the cells are protected in the clean shot (184-200 against 65-130 at the
six copies in the open) to the same row as the pocket; no contact (red over green by 20-50 in both chip-1 stripped
shots, where the ground contact (7308,15051) has green at or above red; no specks). Chip 1's metal shot over the box
against a control under the rail (Ambiguity 2 of "Run 6"). u15100 against the six copies value for value (rows 15127
and 15120, three shots; mosaics), all firm in their files. Piece B: the five copies one build (mosaics; `lc1`'s
covered copy under a thin metal); under the metal no heavy line and no pink between tail and centre at U, X and
`lc1`; ring centres x 8626 and x 8648; each `B` over its overlap, touching no other poly or diffusion.

Findings, each checked by a cut of my own and confirmed; none changes a connection:

1. **U's tab and its end in the box ran about 5 px south of the tab's south edge** (`P 8600,14975:8620,15003`, `P
   8616,14977:8644,15001`). The edge is the light line y 14994-14996 in the clean shot under the metal, and in the
   open chip 2's metal shot has the tab to y 14992 and its edge line from y 14996 (`tools/bc1_r12.py metal,acid1b col
   8612 14986 15006 2 --at 0,0 --at 25,0 --at 1,476 --at 26,476`: 152, 152, 152, 145, 119, 78, 55; X's tab ends 2 px
   later and was drawn to its line). Both now end at y 14997. Geometry only (inside the `B`; no channel).
2. **The comment at U's tie said X is "478 px south"**; the features align at 476 (the north line at y 14978 and y
   15454). Corrected. A comment.

Could not check: poly through a ring's dark band (the exit box's east line x 7254-7263, U's and X's band x
8620-8632, u15100's tab between cell and plate; each reads as the copies do and no field colour shows); the `?M` over
U's and X's boxes (not in this round).

The fixes are three lines of `trace/eof.txt`. `tools/t.sh bc1 sameconn.py c70a7396`: `connections identical` (229
nets, 300 transistors before and after); `.venv/bin/python tools/sameconn.py c70a7396`: `connections identical` (2580
nets, 5421 transistors, 0 errors, 0 warnings); no transistor's W/L or position differs from ce950162's.

Round 7 (at c70a7396): no findings that change a connection.

### Round 8 (full review), 2026-12-27: run 7 (R12 for the load ties of column B's units V, W and Y; one batch of three)

One fresh reviewer (Claude Fable 5.2), given the branch at a2560d46, the three pieces' claims and the changed lines of
`trace/eof.txt` (`git diff 13981665`). Told to suspect: W above all (no copy under a thin metal, both metal shots
dark, copies at 0.74-0.77: the tab's entry against a poly end, field and a box edge; the south side open to the
strip; the oval ring; the box's place; whether the copies are the build); V's entry in the open gap and the thin
metal's edge line in its band, the box on one diffusion, `lc2`'s bright copy; Y against `tl3`'s copy, the floor into
the tail, the field cell, the plate onto the centre; every box's outline and what it touches (trap 17); the figures.
It viewed 14 images (4x to 8x) and otherwise measured (`tools/px.py`, `tools/bc1_r12.py`, `tools/bc4_cmp.py`,
`tools/bc4_patch.py`, `tools/findcell.py`, `tools/sameconn.py`, `tools/unsure.py --equations`).

One finding, geometry only, confirmed and fixed:

1. **W's tab was drawn 6 px too far south west of the box** (`P 8616,15275:8658,15297`): at x 8628-8632 the clean shot
   is salmon to y 15288 (205-215), 172-178 at y 15290 and khaki 130-158 on y 15292-15297, as the field north of the
   tab; both copies end the tab's body at y 15290-15291 in chip 2's metal shot (col 8630). Confirmed in this run's own
   matrices (clean shot x 8628-8631: 163-176 at y 15290, 127-154 on y 15292-15296; chip 2's two shots at x 8625: 95
   and 103 at y 15294). Now `P 8616,15275:8640,15291` to the box's west ring and `P 8637,15277:8658,15297` inside the
   box (`trace/eof.txt`, a named fix). It had not reached the strip (y 15302); no net and no transistor was affected.
   `tools/t.sh bc1 sameconn.py a2560d46`: `connections identical`; `.venv/bin/python tools/sameconn.py a2560d46`:
   `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings); no W/L or position differs.

Checked and found as claimed: **V**: row 15176 against both copies in three shots (the extra 6 px of dark is the thin
metal's west edge line: its minimum lies at x 8626-8632 on plain rows 15130 and 15266 in both chips); the gap's bar
is not green on the entry rows (red minus green -1 to +23, where the field gap above it, y 15152-15158, reads -17 to
+3 and field south of the pad -20 to -60); the box's lines under the metal 124-152 against 91-97 for a field edge
under the same metal (V's strip's top edge, raw pixels); the column passes the box's east side with no line (x 8656:
149-187); nothing at V depends on `lc2`'s bright copy. **W**: the dip at x 8636-8637 runs on south across the strip
to y ~15308 and into the south line, so it is the box's outer ring and not the tab's end; the sliver is L-shaped
round the north-west corner and has green over blue by 39-43 (pink field 7, Y's narrow field cell 18); the strip's
top edge line is heavy on both flanks (37-99) and absent on the box's columns (134-153, raw); the oval ring is absent
from both chip-2 shots and chip 1's metal shot; columns 8624 and 8652 match both copies within 2 px, and `lc2`'s copy
at 8x has a dark red band and no field colour. **Y**: `tl3`'s copy value for value on rows 15768, 15793, 15800 and
columns 8631, 8646, 8666; `sel`'s open copies show the same single band; the tail's west edge line is absent on the
box's rows in three shots; the cell is closed by the strip's bottom edge line at every copy. Box outlines and what
each touches (trap 17): clean. Both `sameconn.py` runs, `unsure.py --equations` (1,479 of 1,648 firm; the three
equations FIRM), `findcell.py` (0.84/0.81, 0.78/0.77, 0.93) and about 25 quoted figures: as stated.

Could not check: poly through a ring at any of the three (W rests on its build and the clean shot alone); chip 1's
fringed shot gives no usable control (a green sliver at W, at both copies and at `sel`'s certain entry alike); the
copies' own firmness is taken from their files; the thin metal's `?M` and the absence of contacts were not reviewed
beyond seeing no green hole in the clean shot at V and W.

Round 8 (at a2560d46): no findings that change a connection.

### Round 9 (full review), 2026-12-27: run 8 (R12 for the three `?M` of `bc1_dec00_n`'s thin metal over the tie boxes of U, V and X; one batch of three)

One fresh reviewer (Claude Fable 5.2), given the branch at 7ba7b81b, the three stretches' claims (each drawn `M`, the
metal continuous over the box with no contact, pad or arm, the copies used as controls) and the changed lines of
`trace/bc1.txt` and `trace/eof.txt` (`git diff cf484812`). Told to suspect: U and X above all (the box as wide as
the metal; the rows where no line in either metal shot is the metal's own; two metals end to end on the track,
trap 33; whether the clean shot is really protected over the whole box; whether the fringed shot's line at x 8658
is the metal's margin line or something the open copies do not have beside them; how much chip 2 shows alone); a
contact after all at U or X (the bright centre in a dark ring, the green slivers, chip 2's green stripped shot,
against the end pad's real hole and every copy); V's cut of about 4 px (the copies' build, cover and registration
over 3,582 px; whose line x 8632 is; rows y 15184-15193; `lc2`'s bright copy); a side arm, a tap or a pad on the
three stretches; anything undrawn in the strip x 8600-8680, y 14950-15500; the tables' figures. It made 23 images
(4x to 8x, mosaics of the rows in four shots) and otherwise measured (`tools/px.py`, `tools/bc1_r12.py`,
`tools/bc1_r12_m.py`, `tools/bc4_patch.py`, `tools/eof_edgepair.py`, `tools/sameconn.py`, `tools/unsure.py
--equations`, two scripts of its own for column and row profiles of the raw arrays).

Three findings, none of them on a shape: the notes, a tool's table of offsets and two comments. All confirmed and
fixed:

1. **X's box is U's moved by (1,478), not (1,476)** as the run's table, `tools/bc1_r12_m.py` and the comment at X's
   metal had it: X's rows were read 2 px north at X and its copies. Confirmed (`bc1_r12.py metal,metal1,acid1b col
   8639 14970 15016 2 --at 0,0:U --at 1,476:X476 --at 1,478:X478`: the centre's peak and the dip south of it fall
   together at 478 in both chips; the drawn boxes are 478 apart), and round 7's point 2 holds too: the north ring's
   line is 476 px lower. The tool's offsets, the table and X's figures are now those at 478 (the centre's colours,
   the plateau row, the east and west lines, the margin line 56 of 56 rows against 47, 0 and 4, the flank, the rows
   without a line of the metal's own: X y 15469-15488, U y 14995-15012 by the same measure). No conclusion changes.
2. **"Chip 2's stripped shot is ... as green at the two copies in the open" overstated it**: U is green over red
   by 25-40 at x 8642-8646 where the open copies are by 6-26. Confirmed from the run's own row (U 93/125/72,
   77/117/53 against 130/152/87, 112/138/81 and 125/146/78, 99/121/64). Reworded; harmless, since the pad's real
   hole is not green in that shot (109-115/102-106/47-49).
3. **The clean shot's cream interior is weaker evidence of a metal than "protected over the whole box" says**
   (`lc2`'s open copy of V's box is as bright). Confirmed; the section now says so and gives what separates better,
   which the reviewer measured and this run re-measured: chip 1's fringed shot on the floor rows (192/152/100,
   178/150/113, 177/146/105 covered against 67/52/24 and 91/56/27 open) and chip 1's metal shot there (green level
   with red at the covered three).

   Geometry only, all three (no shape was touched: `git diff 7ba7b81b -- trace/` changes two comments).
   `tools/t.sh bc1 sameconn.py 7ba7b81b`: `connections identical` (229 nets, 300 transistors, 0 errors, 18
   warnings); `.venv/bin/python tools/sameconn.py 7ba7b81b`: `connections identical` (2580 nets, 5421 transistors,
   0 errors, 0 warnings).

Checked and found as claimed: no shape moved between cf484812 and 7ba7b81b, three `?M` became `M`, both
`sameconn.py` runs identical, `unsure.py --equations` 1,479 of 1,648 firm with 468 uncertain items. **The
controls**: each copy is the build and is covered or open as stated (west ring lines within 1 px). **U and X**: the
fringed shot's line at x 8657-8660 is the metal's margin line (on 86 of 86 plain rows of this metal, absent at the
open copies, unbroken across both boxes and shallower at U on y 14994-15002); at the real 20 px break of the track
x 9099 such lines turn round the metal's two ends (`brk.png`), and nothing like that is on either box. Chip 1's
metal shot separates the floor rows (U y 15002-15005: 106-112/115-125/56-69, green over red, covered, against
57-101/55-91/30-65 open). Chip 2 alone shows little: the east flank straight at x 8657, about 1.5 px east of the
open copies', and the floor 15-40 brighter. **V**: the bright interior is 9 px wide in chip 2 and 6 in chip 1
against 14 and 12 at the two copies, a measure that does not depend on registration; the clean shot has no west
line; rows y 15186-15190 are brighter at ours in both metal shots; `lc2`'s bright centre is not used. No contact,
pad or arm on any of the three (the slivers are fringes on east-facing slopes; no widening; both flanks have their
lines). The strip x 8600-8680, y 14950-15500: nothing undrawn. The figures re-run came out as written, but for X's.

Could not check: a break shorter than about 10 px inside U y 14997-15001 or y 15006-15010 (and X's rows 478 px
south), where neither a line of the metal's own nor the margin line decides and the clean shot's protection reaches
across (run 8, Ambiguity 1); `tools/mosaic.py` does not take `acid1`, so the fringed shot was read from profiles.

Round 9 (at 7ba7b81b): no findings that change a connection.

## Corrections (coordinator, from the handoffs of `bc2` runs 2-6, 2026-11-27)

- The 13-line poly bus runs on east of x 9300: the lines y 14394 and y 14437 end on pads (9764,14394) and
  (9722,14437) with thin metals south into `bc2`'s two-bit decode (R8's bits 6 and 7); the rows y 14728-14747,
  y 14772-14792, y 14815-14832 and y 14860-14878 east of `bc2`'s E rail are inputs and outputs of `bc2`'s units
  (pads (10092,14740), (10135,14783), (9897,14869)).
- R10: the lines y 14481, 14524, 14568, 14611, 14655 are followed end to end by `bc2` (runs 4-5) into the centre
  block's west channel; the lines y 14698 (`rst_c`), 14741 (`lc2_w8907`) and 14785 (`lc3_w9947`) end west of
  x 9100, in this region: the bus metal of y 14741 does not reach the pad (9397,14740) but turns south at
  x 9085-9105 (`bc2` run 6).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- "A bus of 13 horizontal metal lines, y 14354 to 14873": line 1 (y 14350) is `rc_l3`, drawn by `eof` end to end
  (run 75, piece `rcl3`): from `busl`'s row at (7550,14350) east by the pads (7837,14351), (8293,14351), (8641,14350),
  (9422,14351), (9724,14351) to the row counter's line L3 and the data of `bc2`'s latch unit a. Line 5 (y 14740) is
  `lc2_w8907`, the ripple counter's clear (it carried the label of latch B's data line, `lc2`'s w8450, until `eof` run 79). Wide metals in no trace file where
  they cross line 1 (none contacts it): x 7580-7620 and x 7668-7708 (y ~14020-14900, over all thirteen rows) and this
  block's rails x 8335-8385, 8420-8472, 8505-8555 at y 14325-14375.
- "Poly B is the long poly along y 15860 that carries contacts at (8012,15865) ... and (7793,15865) ...; it continues
  left of RL3 to about x 7527": by `eof` run 80 (seen and described, not drawn) it ends at the rail's west edge,
  x ~7648 (8 px of plain ground at x 7628-7636, y 15868, in both metal shots); the pad (7552,15872) is not on it. Poly B
  and the row from the pad (7793,15652) are one net, `clk_w`: **the CLK pin through two inverters** (`clk_w_n` = NOT
  `clk`, `clk_w` = NOT `clk_w_n`, by the CUDISP pad), arriving by the pad (8013,15865) from a metal on x 8012 and
  x 7972 from the south. They are the gates of two pull-downs under rail RL3 (y 15651-15674 and y 15860-15883) in the
  undrawn group that makes `lp_q3_n`. Believed until the branch is drawn (the block's Ambiguity 262 of `eof`: the
  metal passes over a buried-contact box at (7932-7975, 16540-16588), read as no contact).

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- **The 13-line bus**: the lines y 14699 (`rst_c`) and y 14742 (`lc2_w8907`) are drawn end to end by `eof` (run
  108): pads (7836,14697), (8293,14696), (8641,14697), (9094,14697) and (7792,14740), (8251,14739), (8597,14741);
  both hops under the rails x 8320-8560 are straight. The line y 14742 does not end at x 9000: it turns south at
  (9098,14743) onto the track x 9099.
- **The thin metal x 8642 (`bc1_dec00_n`) has no tap on column B's units** (run 126): it ends on the pad
  (8643,17560), the second gate of `eof`'s NOR `u6` (`eof_w17472` = NOR(`eof_w17430`, `bc1_dec00_n`), DISPTMG's
  third term). The boxes under it are the units' load ties (buried contacts, drawn `?` by `eof`). This answers
  the Inventory's "only its first gate is understood", Logic's "its taps not traced", the Ports row "continues
  down column B" and Not done's "buried contacts or taps of `bc1_dec00_n`?". `M 8642,14898 y15060` over inverter
  U's tie box (8626-8650, 14973-15003) is drawn plain and is on the Re-read list (R41).
- **`bc1_dec10_n`'s row does not end at x 8500** (run 127): the poly runs on east under the VSS band (metal
  y 14818-14878, x 8508-8731) with no contact from it, to a pad with a contact (8792,14870); the pad's thin metal
  x 8788-8802 runs 950 px south along column B's east flank to the pad (8837,15823), the second gate row of `eof`'s
  NOR `nor17` (`eof_w17168` = NOR(`eof_w16693`, `bc1_dec10_n`), DISPTMG's first term). Not seen: inside the band's
  west edge bar (8504-8510, 14860-14879) chip 1's stripped shots do not show the poly (review round 150;
  `notes/blocks/eof.md`, "Run 127", piece `r14870`).
- **"Source of `lp_q3_n`"**: "poly B" and the row of the pad (7794,15653) are `clk_w` (CLK in the pin's sense,
  two inverters late; run 130), and the unit under RL3 is drawn in `trace/eof.txt` (run 131): `lp_q3_n` is
  pulled low while `lp_q3` OR (`clk_w` AND `eof_w15912`); its load is a diffusion strip west of RL3
  (y 15823-15843), not yet followed, so "no load found" stands for now. A second stack north of it on the same
  column pulls `lp_q3` low while `eof_w16009` AND `clk_w`, with `eof_w16009` = NOT `eof_w15912` (marked).
  What is left of the group is in the master list's row `bc1` (continue).
- Unit Y's VCC box (8514-8566, 15714-15758) under R2 is not one of this package's lands; `eof` draws it with its
  contact and R2's piece over it (run 122).
- Geometry only, not edited: the land `D 7637,15442:7699,15598` is wider at its south end than drawn (tan at
  x 7638-7696 and x 7714-7724 on row 15590; run 131).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- Status ("Not traced: the sources of `lp_q3_n` / `lp_q2`") and Not done, first item: traced by `bc3` (2026-12-17): two nodes of the latches of the light
  pen synchroniser in the gate column x 7440-7960 (`notes/blocks/bc3.md`).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Ports, `mac11`..`mac8` ("drawn east to x 8040 (continue)", "believed `cdp4_in6_s3` (old name)..`s6`"): followed, and they are (`bc2` run 13, pieces
  `dline`, `sup`, 2026-12-17; firm).
- Two spots the reviewers of run 2 left, looked at by the coordinator (2026-12-19, 2.3x, three shots): the "hole" at (7144,15788) is none: the thin metal
  x 7144 is bright and unbroken there in both chips, without a ring; the green in the clean shot is the stain round the pad (7187,15782).
  The second contact on the VCC land of column A's gate 3 **is there**, at (8532,15510) (ring and bright centre in both chips, a hole in the clean
  shot): not drawn; the same net, so geometry only, for whoever next opens `trace/bc1.txt`.
