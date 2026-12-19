# bc1: bottom-centre random logic, upper left part (x 7000-9000, y 14050-16300)

Trace: `trace/bc1.txt`. Scratch: `cache/scratch/bc1/`. Coordinates are metal-shot pixels.

## Status

As of 2026-12-19 15:40 +0000 (run 2: a run of Tom Seddon's loop, Claude Fable 5.2). **The region is drawn: the survey
of run 2 found nothing undrawn in it** ("Run 2", below: what the statement rests on).

- **This file's own part** (`trace/bc1.txt`, drawn 2026-11-15 and 2026-11-27; 22 transistors): the strobe driver of
  `cdp4`'s 6-bit latch row D (`bc1_ld_n` = NAND(`bc1_ld_in1`, `bc1_ld_in2`), `cdp4_ld6` = NOT `bc1_ld_n`, its twin
  `bc1_ld_a`), column A's decode of R8's bits 5 and 4 (`r8_b5_q_n`, `r8_b4_q_n`, `bc1_dec00_n`, `bc1_dec10_n`,
  `bc1_dec01_n`), the weak inverter `bc1_g6_out` = NOT `bc1_g6_in`, the six data lines of row D and the channel's
  metals. All nine equations are FIRM (`tools/unsure.py --equations`). One uncertain item: the thin metal of
  `bc1_dec00_n` over inverter U's tie box (`?M`, Ambiguity 7).
- **Run 2** re-read this part against the photos and had it reviewed whole, in two halves (Review, rounds 2-3: no
  finding that changes a connection; before that only piece `s01w` had had an independent review):
  the pull-downs of the four NANDs are wider than they were drawn (66 for 50 in column A, about 130 for 62 under RL3),
  a poly stub drawn on field is gone, the metal over the tie box is `?M`; no connection changed. The ports of the
  first run are in `ports.d/bc1.txt` (34 lines; no open end).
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
  shot at 1.5x). Not traced. `bc1_ld_in1` and the tap of `bc1_ld_in2` enter it as polys
  going left from (7838,15820) and (7880,16252).
- Wiring between the two groups (x 7700-7990): verticals x 7727 (from a contact at
  (7745,15610)), x 7795 (contact (7793,15655) down to contact (7793,15865)), x 7838
  (contact (7838,15915) to contact (7838,16080)), x 7925 (from contact (7925,15700)
  down past y 16300), x 7969; a poly along y 15860 from the contact (8012,15865) left
  past (7793,15865) (`m1.png`).

## Logic

### Strobe driver (traced)

```
bc1_ld_n = NAND(bc1_ld_in1, bc1_ld_in2)      gate under RL3, y 15442-15598
cdp4_ld6 = NOT bc1_ld_n                      inverter cell 2 (y 15196-15381)
bc1_ld_a = NOT bc1_ld_n                      inverter cell 1 (y 14978-15163)
```

So the row D latches of `cdp4` are transparent while `bc1_ld_in1` and `bc1_ld_in2`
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

### Source of `bc1_ld_in1` (seen at 2.3-2.9x in `n1.png`, `n2.png`; NOT traced)

Recorded so the next agent can start here; none of it is in the trace.

- The poly y 15818-15831 from the pad at (7838,15822) runs left to x about 7735 and ends
  against a narrow outlined strip (7706-7730 x 15790-15855) that continues the
  diffusion under RL3: taken to be a buried contact onto node N1, so `bc1_ld_in1`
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
Line 1 ends on the foot contact of `cdp3_g_c2` at (8075,14084). Line 2 steps up at
x 8118 to y 14087 and ends on the foot contact of `cdp3_g_c3` at (8463,14083). Lines
3-6 (`cdp3_g_c4`..`cdp3_g_c7`) step up in the same nested way (x 8150-8200) and continue
right past x 8500, in order, presumably to `cdp4_in6_s3`..`s6` (not followed). Each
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
| `bc1_ld_in1` | poly | (7750,15822): the row west of the pad (7838,15820); `eof` draws it on | from outside | NAND input next to the output |
| `bc1_ld_in2` | metal | (7882,16300), south (`bc3`'s L1 output); the tap poly's end (7750,16258), which `bc3` draws on | from outside | NAND input next to VSS |
| `cdp3_g_c2` | poly | y 14089, x 7000; metal x 7189, y 14040; the foot (8073,14045) of `cdp4`'s track | unknown | row D data line 1 |
| `cdp3_g_c3` | poly | y 14132, x 7000; metal x 7231, y 14040; the foot (8465,14045) of `cdp4`'s track | unknown | row D data line 2 |
| `cdp3_g_c4`..`cdp3_g_c7` | poly | y 14175, 14218, 14261, 14304 at x 7000; drawn east to x 8040 (`bc2` draws them on); metal x 7274, 7317, 7360, 7404 at y 14040 | unknown | row D data lines 3-6 |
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
6. **`bc1_ld_in2` at the contact (7880,16252)**: the vertical metal x 7882 appears to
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

## Not done

Nothing known undrawn in the region (x 7000-9000, y 14050-16300; run 2's survey). What is left:

1. **Uncertain, not decidable in these photos**: the thin metal x 8642 (`bc1_dec00_n`) over inverter U's tie box
   (y 14969-15025; Ambiguity 7), of one kind with `eof`'s three `?M` further down the same metal (its Ambiguity 359).
2. **Re-read items that name this region and are not this file's**: R41 and R46 are done for this file (run 2); the
   load ties of column B's units under the thin metal x 8642 and the units themselves are `eof`'s (`?` items there).
3. Not looked at again in run 2: the bus lines y 14354-14914 east of x 8040 and the gate groups of `eof` and `bc3`
   in the region (each reviewed with its own package); they were only searched for undrawn features.

The list of 2026-11-15 that stood here is done, item by item: the sources of `bc1_ld_in1`, `bc1_ld_in2` (`bc3`,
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
  `cdp3_g_c2` .. `c7`, line g of `cdp3`'s row A cells (`busl`, piece `d6`).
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

- Not done / the correction above ("The six poly lines ... believed to run on west to pads at about x 5760-5800"): drawn (`busl` run 14, piece `a6`): pads at (5757,14092), (5800,14136), (5756,14178), (5800,14223), (5757,14265), (5800,14308), no tap between; from them six nested Ls to `bl0`'s six tracks. The lines are `cdp3_g_c2`..`c7` to the left array's six lower rows.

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
  undrawn group that makes `bc1_ld_in1`. Believed until the branch is drawn (the block's Ambiguity 262 of `eof`: the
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
- **"Source of `bc1_ld_in1`"**: "poly B" and the row of the pad (7794,15653) are `clk_w` (CLK in the pin's sense,
  two inverters late; run 130), and the unit under RL3 is drawn in `trace/eof.txt` (run 131): `bc1_ld_in1` is
  pulled low while `bl0_w17687` OR (`clk_w` AND `eof_w15912`); its load is a diffusion strip west of RL3
  (y 15823-15843), not yet followed, so "no load found" stands for now. A second stack north of it on the same
  column pulls `bl0_w17687` low while `eof_w16009` AND `clk_w`, with `eof_w16009` = NOT `eof_w15912` (marked).
  What is left of the group is in the master list's row `bc1` (continue).
- Unit Y's VCC box (8514-8566, 15714-15758) under R2 is not one of this package's lands; `eof` draws it with its
  contact and R2's piece over it (run 122).
- Geometry only, not edited: the land `D 7637,15442:7699,15598` is wider at its south end than drawn (tan at
  x 7638-7696 and x 7714-7724 on row 15590; run 131).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- Status ("Not traced: the sources of `bc1_ld_in1` / `bc1_ld_in2`") and Not done, first item: traced by `bc3` (2026-12-17): two nodes of the latches of the light
  pen synchroniser in the gate column x 7440-7960 (`notes/blocks/bc3.md`).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Ports, `cdp3_g_c4`..`c7` ("drawn east to x 8040 (continue)", "believed `cdp4_in6_s3`..`s6`"): followed, and they are (`bc2` run 13, pieces
  `dline`, `sup`, 2026-12-17; firm).
- Two spots the reviewers of run 2 left, looked at by the coordinator (2026-12-19, 2.3x, three shots): the "hole" at (7144,15788) is none: the thin metal
  x 7144 is bright and unbroken there in both chips, without a ring; the green in the clean shot is the stain round the pad (7187,15782).
  The second contact on the VCC land of column A's gate 3 **is there**, at (8532,15510) (ring and bright centre in both chips, a hole in the clean
  shot): not drawn; the same net, so geometry only, for whoever next opens `trace/bc1.txt`.
