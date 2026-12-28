# bc2: bottom-centre random logic, right part (x 9000-11000, y 14050-16300)

Scratch: `cache/scratch/bc2/`. Coordinates are metal-shot pixels.

## Status

**Nothing undrawn is left in the part, and no `?` item in `trace/bc2.txt`** (run 13, 2026-12-17; run 18, 2026-12-28): every gate under
its three centre rails and in the east gate column, the wires between them and the supply metal above and below are
drawn, here or in `trace/eof.txt` and `trace/bc1.txt`. Traced here: the latch units a and b (traced on claude-opus;
their Fable review is R31), the inverters and NANDs on the E rail, the six-input NOR `bc2_w15739` and the latch pair
`bc2_w16035` / `bc2_p16067` on the W rail (`tl1`'s cells `tl1_ua` + `tl1_ub` at `tl1`'s master + (6857,11495)), the bus
lines into them, the four data lines of R16's latch row over the top of the part, the capacitor `cap16b`, and the
supplies from the central datapath down to the VCC pad.

**Runs 14 to 18 were re-reads; none changed a connection.** R16 (runs 14-16, 2026-12-26) for what `trace/eof.txt`
draws in x 9000-11000, y 14050-18550: all 82 channels as drawn, 21 sizes corrected. R11 (run 17, 2026-12-26):
`trace/eof.txt`'s 17 contacts there and this file's ten, all as drawn; the M rail redrawn 6 px west. **R12 (run 18,
2026-12-28): the part's 20 `?` items read at their own places; 18 drawn firm**: the pair's three load ties (the
lower one redrawn to `tl1_ub`'s geometry), the four `?M` of `bc2_e15343`'s thin metal (AMB-065; with `bc4` run 12 the
wire is one metal from the decode to its end pad), the upper load tie of the latch `trace/eof.txt` draws east of the M
rail, and `cap16b`'s join to `eof_w16674`. **Two stay `?` as a recorded assumption**: that latch's lower load tie
(`?B 9772,16241:9802,16273`, `?D 9770,16251:9795,16263`). Four equations are newly firm (`bc2_w16035`, `bc2_p16067`,
`bc2_w15915`, `eof_w17427`). What each reading rests on, and what it does not exclude: "Run 18",
Ambiguities.

## Not done

- **R12 is done for the part** (run 18): no `?` item in `trace/bc2.txt`; of `trace/eof.txt`'s in x 9000-11000,
  y 14050-16300 two are left, read and recorded as an assumption: the lower load tie (9787,16257) of the latch east
  of the M rail (one flank only in the open; a second look could try chip 1's fringed shot and a 1 px comparison
  with a box that certainly faces field on that side). R16 (runs 14-16) and R11 (run 17) are done too.
- Re-reads that still name the part: **R31** (latch units a and b, x 10212-10779, y 14800-15752, traced on
  claude-opus: one full Fable review; take this next), **R35** (the pair's cells against `tl1`'s masters: the ties are
  done by run 18; left is (a), nothing here, and (b), the masters' sizes, `tl1`'s), **R41** (done for this file's thin
  metal by run 18; `tools/tl3_thin.py` on the part's other thin metals has not been run), **R46** (latch unit a's
  stack beside its rail), **R53** (metals drawn through a pad or past another line's end, x 9800-10850),
  **R102** (`tools/bc1_r16.py 9380 14600 10780 16340 --min 8` for the rectangles `trace/eof.txt` draws).
- Geometry only, for R102: the M rail's piece y 17540-18520 (drawn x 9642-9694) and the VCC lands under the rail
  (drawn x 9642-9696) were not measured when the rail above them was moved 6 px west (run 17); `eof`'s `D
  9758,16276:9791,16323` beside the lower tie of the latch east of the M rail is drawn to x 9791 where the block's
  east edge line stands at x 9782-9784 (run 18, piece C).
- Supplies: VCC from the pad east along y 19950-20226 and west along y 19104-19402 (the ring: `padring`).

## Inventory

(From the survey of 2026-11-18, read at 0.57-0.9x. What it calls not drawn has been drawn since.)

**Known cells (the result worth resuming from).** `tools/findcell.py` on the clean shot,
region 9000,14050:11000,16300, masters `tl1_ua` (2532-2838 x 4350-4600) and `tl1_ub`
(2535-2838 x 4347-4797); `bc1_drv` gave no hit; `tl5_inv` was not run to the end.

| Place (offset from tl1's master) | Score ua / ub | Overlay |
|---|---|---|
| 7940,10454 (unit at x 10472-10778, y 14801-15251) | 0.76 / 0.76 | fits at 2.7x on the clean shot and 2.55x on the metal shot (`ia.png`, `ma.png`) |
| 7941,10930 (same column, 476 lower) | 0.76 / 0.77 | fits (`ib.png`, `mb.png`) |
| 6857,11495 (x 9389-9695, y 15842-16292) | 0.84 / 0.83 | fits on the clean shot (`ic.png`); its VCC box is taller than the master's; metal not looked at |
| 7101..7104,11625 mirrored mx=2686 (centre 9788,16150) | 0.65 / 0.66 | not overlaid: unconfirmed |

So the east gate column is a stack of tl1's unit (inverter + two cross-coupled three-input
gates: the latch with enable and clear that `tl4` and `tl5` also place), pitch 476. Whether
there are more copies above y 14800 and below y 15750 in that column was not tested (no hit
at 0.5; the column's gates run from y 14600 to y 16100).

Seen for the copies at 7940,10454 and 7941,10930 (`ma.png`, `mb.png`, and `w_acid1b.png`,
`w_metal.png` at 3.4x), **not drawn, not verified**:
- rail over the pull-downs' boxes x 10540-10597 (VSS by structure), rail over the loads' boxes
  x 10718-10775 (VCC by structure); neither followed to a supply.
- a ring below the stack at (10558,15258) (the box the copy needs of its own, as in `tl4`);
  the loads' long ring on the VCC rail y 14988-15070 at x 10745.
- thin metal x 10682 from a pad (10681,14953) to a pad (10681,15156) (the master's thin metal
  x 2742).
- west of copy a, rows ending on pads with contacts: (10395,14912) row y 14912 (cell row
  4452-4470, data), (10441,14958) row y 14955 (enable), (10395,15000) row y 15000 (the
  ua node's row), (10395,15087) row y 15087 (cell row 4625-4643), (10441,15172) row y 15172
  (enable again; the two pads at x 10441 lie on one vertical metal). Metals at the pads:
  a metal from the north-west ends on the pad (10395,15000) by a corner at about (10350,15000);
  a separate metal x 10395 starts at the pad (10395,15087) and runs south.
- **copy b's inputs differ**: its rows y 15563 and 15606 run on west past x 10340 under two
  vertical metals without pads there, and its top row's pad is at about (10352,15388). Read
  each copy's inputs on its own (self-check item 5).

**Rest of the region** (survey scale):
- Supplies: wide vertical metals x 9466-9510 (y 14140 to the bottom; contacts along it: the
  west gate column's rail), x 9640-9684, x 9812-9857 (from y 14480 down), x 10543-10597 and
  x 10720-10770 (east column). Wide horizontal bands y 14080-14120 (x 10200-10600),
  y 14210-14250 (x 9640-10600), y 14490-14530 (x 9640-9850). Which is VSS and which VCC is
  not established.
- West gate column x 9380-9900, y 14880-16300: gates on the rails x 9488 and x 9660 / 9835,
  load plates (clean shot) at x 9640-9700 and x 9800-9870 about every 150-240 px, large pale
  diffusions x 9450-9560 at y 15350-15750 and y 15950-16250. Not read.
- East gate column x 10470-10780, y 14600-16100: see above.
- Bus of horizontal metal lines y 14590-14700 from x 9000 (continuing `bc1`'s 13-line bus)
  to about x 10300, lines turning south as nested L's at x 9050-9450 (y 14700-15100).
- Nested L's top left: horizontal lines y 14130-14530 from x 9000, turning south at
  x 9300-10100.
- Vertical thin metals: x 9092, 9136, 9178, 9221, 9265, 9353, 9396 (pitch about 43) west of the
  west column; x 9959, 10001, 10045, 10089, 10131, 10175, 10219, 10262, 10305, 10349, 10392,
  10437 between the columns, with poly rows and pads between x 10000 and x 10500
  (y 14950-16050); five thin verticals x 10806, 10848, 10892, 10935, 10978 on the east edge
  (inside `bw`'s field).
- Two contacts in a row at about y 14555, x 10500-10560, with a thin horizontal metal from
  there east across the east rails (y 14555).

## Ambiguities

- The rails over latch unit a are named VSS (x 10568) and VCC (x 10746) by structure (the pull-downs' boxes and the loads' boxes, as in `tl1`), not followed to a supply.

## Latch unit a (x 10380-10778, y 14800-15285)

`@inst tl1_ua 7940,10454` and `@inst tl1_ub 7940,10454` (tag a): both cells at one offset, as in
`tl1`, `tl5`. Overlay `a_c.png` (clean) and `a_m.png` (metal), 2.5x: every gate of the cells lies
on a poly row over diffusion, the cell's contacts sit on the rails (VSS x 10540-10597, VCC
x 10718-10775) or on rings. Drawn by hand: both rails over the unit (by structure, not followed to
a supply), the VSS box below the stack with its ring (10558,15258) (south edge 15279: `px.py col 10560`
and `col 10580` in acid1b, pale diffusion to y 15272, dark edge 15276-15284, copy b's top poly row from
15286; `s1_seam.png`, 5x; `sameconn.py` against 7fdf5b3: connections identical), the VCC long ring
(10745,14988-15070), the thin metal x 10682 between its pads (10681,14953), (10681,15156), and the
rows west of x 10484 to their pads (`a_w.png`, 4x, clean and metal side by side: each pad a ring
in the metal shot, each row continuous poly in the clean shot):

| Net | Row | Pad | Metal at the pad |
|---|---|---|---|
| `rc_l3` data (inverter and upper AND) | y 14905-14922 | (10395,14912) | goes west, not followed |
| `bc2_w14955` enable (both ANDs) | y 14947-14964 and y 15163-15180 | (10441,14955), (10441,15172) | one vertical metal x 10441; north of y 14940 not followed; south it runs to y 15398, jogs west along y 15386-15398 to the metal x 10398, which runs on south (not followed); see "Latch unit b" |
| `rst_a` clear | y 15079-15096 | (10395,15087) | metal x 10395 south, joined by `eof`'s piece `isrc` (2026-11-19) to the net that `trunks` and `bd1` call `rst_a`; renamed in the refresh of 2026-11-19 (glossary, Former names) |
| `bc2_w15000` output (upper gate's node) | y 14992-15010 | (10395,15000) | a metal from the north-west ends on it, not followed |

Equations (`unsure.py --equations`: the inverter FIRM, the two gates DEPENDS only by feedback):
- `bc2_w14876` = NOT `rc_l3`
- `bc2_w15000` = NOT( `rc_l3` AND `bc2_w14955` OR `bc2_w15029` )
- `bc2_w15029` = NOT( `rst_a` OR `bc2_w14955` AND `bc2_w14876` OR `bc2_w15000` )

The same D latch with enable and clear as `tl5` and `lc2` place. Widths: `px.py col 10554`
(acid) gives poly y 14905-14922 and y 14947-14966 at the two upper AND gates, matching the
cell's L 18; the other transistors' sizes are the master's, not profiled.

## Latch unit b (x 10212-10779, y 15277-15752)

`@inst tl1_ua 7941,10930` and `@inst tl1_ub 7941,10930` (tag b). Overlay `b_top.png`, `b_bot.png`,
`b_rail.png` (2.5x) and `b_cells_ov.png` (2x, clean + metal): every gate of the cells lies on a poly row
over diffusion and every contact on a box or ring. Drawn by hand: the VSS rail x 10568 (w 56) and the
VCC rail x 10746 (w 50) over y 15270-15746, the VCC long ring (10745,15505) (ring y 15470-15550), the
thin metal x 10682 y 15416-15644 with its contacts (10681,15429), (10681,15632), the copy's own VSS box
below its stack `D 10540,15706:10596,15752` with the contact (10558,15731) (`b_box.png`, 4x), and the
rows west of the cells to their pads.

Copy b was first held: copy b's top poly row (y 15280-15297) crossed unit a's VSS box, drawn to
y 15285. With that box ending at 15279 (unit a, above), the full extraction is 0 errors, 0 warnings,
4126 transistors (11 more).

**Rows west of copy b** (each read from its gate to its pad at 4.4-8x in acid1b and a metal shot, and
acid / metal1 where in doubt: `b_data.png`, `b_en1.png`, `b_clr.png`, `b_pads_w.png`, `b_r606.png`,
`b_out5.png`, `b_v8.png`, `b_mnorth.png`). Each pad: a ring in the metal shot and a green centre on a
poly pad in acid1b. Colour scans (acid1b G-R) along rows y 15389, 15563, 15607 find no contact but the
pads. The rows pass under the thin metals x 10310, 10355, 10398, 10441 without contacts (the dark bars
across them in the clean shot are the gaps between metals). **b's inputs are not a's.**

| Net | Cell row | Row (drawn) | Pad | Metal at the pad |
|---|---|---|---|---|
| `rc_eq_r6` data (inverter and upper AND) | master 4452-4470 | y 15381-15399 (`px.py col 10420`) | round, (10352,15388) | metal x 10353 south (not followed); the pad is NOT on the horizontal metal y 15392 just east of it (x 10374-10384 reads as poly under oxide: R+G ~270 like the bare row at x 10462-10480, metal 320-400) |
| `eof_w16040` enable (both ANDs) | 4492-4510 and 4708-4728 | y 15423-15441 and 15640-15658 (`px.py col 10466` acid) | (10441,15432), (10441,15650) | one metal x 10441 from y 15418 south past both pads, on south beyond y 15718 (not followed) |
| `rst_c` clear | 4625-4643 | y 15555-15573 (`col 10300`) | (10226,15565), x 10212-10246 | metal x 10226 north (not followed); it ends on the pad |
| `bc2_w15607` lower gate's node (output) | 4668-4688 (buried contact at x 10492 in the cell) | y 15599-15617 | (10267,15607), x 10250-10288 | metal x 10267 from the north (crosses the clear row with no contact) ends on it |

The upper gate's node (`bc2_w15476`, the cell's stub x 10473-10516, y 15467-15487) ends in a rounded
end at x ~10467 (`b_out5.png`, 6x): no row west, no pad, unlike unit a's output row y 15000. So unit b
takes out the other side of the latch from unit a.

**Unit a's enable metal does not reach unit b.** The metal x 10441 from a's lower enable pad
(10441,15172) is continuous south to y 15398 (stripe test, metal and metal1: the line 2-3x brighter
than its own edges at every y down to 15386; the dark band 15376-15384 is the data row's top edge
printing through, the line still brighter than its edges there). At y 15386-15398 it turns west to
x 10390 (both metal shots), into the metal x 10398 that runs on south (north of y 15386 the track
x 10398 is bare up to the L at y 15306). Between y 15400 and the outline of the pad ring (10441,15432)
at y 15414 there is no metal: at y 15408-15412 the line's place, its edges and the flanks read alike
(R+G 246-285, bare oxide) in both metal shots, whereas at a's pad (10441,15172) the metal runs straight
into the ring's outline (`b_x441k.png` against `a_x441k.png`, 6x, metal + metal1 + acid1b). The data row's
bottom edge accounts for y 15400-15406 only. So b's enable `eof_w16040` is a net of its own (the
previous drawing, one metal y 15180-15665, joined them).

Equations (`unsure.py --equations`: the inverter FIRM, the two gates DEPENDS only by feedback, as for a):
- `bc2_w15352` = NOT `rc_eq_r6`
- `bc2_w15476` = NOT( `rc_eq_r6` AND `eof_w16040` OR `bc2_w15607` )
- `bc2_w15607` = NOT( `rst_c` OR `eof_w16040` AND `bc2_w15352` OR `bc2_w15476` )

Sizes: the cells' (the master's). Checked against unit a rather than drawn anew: per transistor, the
normalised correlation of a 100x60 patch around each of b's 11 gates with the same patch of unit a
(476 px north) is 0.83-0.97 in acid1b, 0.74-0.93 in acid and 0.85-0.98 in the metal shot, all at one
offset (b = a + (0..1, 477)). `px.py row 15411` (between b's two upper AND gates t1898, t1899) gives
the diffusion x 10542-10580 between dark edges, the same as `row 14935` at unit a (x 10543-10580);
gate lengths at x 10554 / 10560 (acid): y 15383-15400, 15426-15442, 15497-15513, each L 16-18. The
channel widths of the master were not re-profiled here (t1898/t1899 are drawn W 72 over x 10519-10591;
the tan between their gates spans x 10542-10580, with a lighter strip x 10516-10524 west of a dark line
x 10528-10536: a question for `tl1`'s master, the same in a and b).

Not drawn: a dark V in the clean shot at x 10420-10445, y 15615-15635, between the row `bc2_w15607` and
the enable pad (10441,15650); acid reads bare field there (`b_v8.png`, 8x), so no poly joins them.

## Run 2 (2026-11-27): the centre block, piece `inv`

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 08:11 -0600. The centre block of the bottom-centre logic (x 9100-10250,
y 14650-16300) was untraced: three rails with gate columns between them and nested wires on both sides. This
piece is its first three units on the east rail, x 9640-10110, y 14815-15300: 6 transistors, 3 named outputs, no
uncertain item. Views in `cache/scratch/bc2/`: `m1_top`, `top_m`, `top2_m` (overviews), `u1_*`, `e1_*`, `e1e_*`,
`e1w_*`, `e1n_*`, `knot` (photos at 3-8x), `wire_e_m`, `ov23_c`, `ov_w` (overlays).

### The rails

Three wide metals run down the block: W (x 9440-9500), M (x 9640-9700), E (x 9806-9866).

- **M is VCC**: its top is the stem x 9550-9600 (the stem steps east at y 14700-14750 onto x 9640-9700) of the
  west piece, x 9347-9818, of the wide band y 14130-14180; that piece turns north at its east end as the
  datapath's rail x 9765-9818, which `cdp4` labels `vcc` (`N M 9789,11800 vcc`; metal down x 9790 from y 13990
  to y 14170 in both chips, crossed by poly rows). Every load of the block lies beside M. (The first version
  of this note said the band runs east to the rail x 10746: wrong, the band is two pieces with bare ground at
  x 9815-9941 and x 9987-10158; found by review round 2.)
- **E is VSS**: its top turns west at y 14500-14550 to x 9640-9690 and north into the band y 14222-14268, which
  is metal along y 14245 from x 9654 to x 10593 (three 4 px edge lines on the way), where the VSS rail x 10570
  stands. The units' pull-downs lie under E.
- **W** comes from the band y 14270-14300 from the west; not decided (it crosses the positions of both the
  VCC rail x 8534 and the VSS rail x 8712).

The two bands are not drawn: M and E are labelled `vcc` and `vss` over this piece's units (joined by name).

### Cell `bc2_einv`: an inverter on the E rail (master: the top unit, gate band y 14947-14963)

- **Pull-down** under the rail: VSS land (9828-9868, 14900-14945) with its contact (9843,14922) (pits in the
  clean shot, ring in both metal shots); gate band y 14947-14963 (salmon under the rail); output land
  y 14967-14998 (x 9805-9870). Channel 44 wide (the VSS land's width, x 9824-9868), 16 long.
- **Output**: the land has a tab east of the rail (bright green in the clean shot at (9879-9885, 14985-14990))
  into a framed box (9890-9928, 14980-15014: heavy outline, an L-shaped lighter interior, tan in chip 2's
  stripped shot), from which a poly leaves east.
- **Load** beside the M rail: the output land runs west as a band y 14978-15000 under a poly block
  (9698-9754, 14955-15022) to the VCC land under M (9642-9696, 14945-15005; contact (9668,14963)). In chip 2's
  stripped shot the block is three orange bands (y 14958-14970, 14978-15000, 15008-15020) separated by one dark
  line each (y 14970-14977, y 15001-15008): the band's two edges under one poly (view `knot`, 8x). Channel 22
  wide, 56 long.
- **Tie**: a diffusion wire x 9758-9776 leaves the band north (tan in the stripped shot, orange-west /
  plain-east in chip 2's metal shot down x 9762-9771 from y 14937 to y 14994) and turns west at y 14932-14950
  into a framed box (9726-9756, 14930-14952; pinkish window) on the block's top.

Copies at +130 and +260 (`tools/findcell.py` on the clean shot: 0.84 and 0.87); overlay `ov23_c`: lands, bands,
blocks and boxes lie on the features. Two more partial matches (+440: 0.60, +613: 0.62) are not placed: units of
another build.

    bc2_e14955 = NOT r10_b6_q
    bc2_e15085 = NOT r8_b7_q
    bc2_e15215 = NOT r8_b6_q

### Inputs and outputs (drawn to this piece's edges; view `wire_e_m`, overlay `ov_w`)

- **Unit 1.** Input `r10_b6_q`: the band's poly runs on east of the rail to x 9976 and north as a column
  x 9950-9976 **under the thin metal of the unit's own output** (clean shot salmon from y 14858 to y 14960, no
  hole; `cdp4_candh.py v 9963,14900 9963,14930`: plain) to the poly row y 14815-14832, which comes from the west
  (port at the rail's east edge). Output: the box's poly ends on a pad (9963,15000); a thin metal north to
  y 14870, west to a pad (9897,14869); its poly row y 14860-14878 leaves west under the rail (port). Between
  the band's end and the pad the clean shot is pink under the thin metal (y 14966-14980): field.
- **Unit 2.** Input `r8_b7_q`: the band ends east on a pad (9963,15087) of a thin metal that comes from the
  north on x 10007, turns west at y 15046 and runs on south on x 9963 through the pad (`tools/follow.py`: north
  to a corner (10004,14436) and west to a pad (9722,14437); south to y 15742). Output: the box's poly east under
  that metal (no contact) to a pad (10006,15131), the north end of a thin metal x 10007 south (follow: to
  y 15570). So x 10007 carries two nets: the input above y 15046, the output below y 15122.
- **Unit 3.** Input `r8_b6_q`: the band's poly east under the metals x 9963 and x 10007 (no contact) to a tap
  pad (10050,15217) on the thin metal x 10052, which runs through (follow: north to a corner (10052,14390) and a
  pad (9764,14394); south to y 15526). Output: the box's poly east under x 9963, x 10007 and x 10052 (no contact)
  to a pad (10094,15261), the north end of a thin metal south (follow: a corner (10089,15698), west to
  (10003,15696)); bare ground north of the pad.
- The four pads test as pads and the six crossings as plain (`cdp4_candh.py`: clean shot minimum R-G 32-47 at
  the crossings, -23 to -37 at the pads).

The pads (9722,14437) and (9764,14394) lie on two of the poly bus lines y 14354-14873 that `bc1` draws west of
x 9300: the two inputs come off that bus.

### Ambiguities (run 2)

1. **The pull-down's width** (settled by review round 2): east of the rail the gate band lies on field (north of
   it chip 2's stripped shot reads R-G +1 to +6 at x 9880; south of it the tab's edge y 14978 is a separate line
   from the band's edge y 14967), so the green strips beside it in the clean shot are the poly's rims. The channel
   is the VSS land's width, 44.
2. **The framed boxes** (three output boxes, three ties) are drawn `B`: heavy outline, lighter interior, at the
   end of a poly with no other driver (the load's gate) or of the output poly.
3. **W's supply** is not decided; nothing drawn rests on it.

## Run 2, piece `nand` (2026-11-27): three two-input NANDs on the E rail

Same run, after piece `inv`'s review. Region x 9640-10190, y 15290-15830: 9 transistors, 3 named outputs, no
uncertain item (full extraction 2,527 nets, 4,853 transistors, 0 errors). Views in `cache/scratch/bc2/n2/`:
`u4_c`, `u4_m` (2.8x), `k4` (the load knot, 7x), `b4` (the output box, 7x), `o5_m`, `o5_c`, `o6_m` (4x), sheet
`x1`, overlay `ov_c`.

    bc2_e15343 = NAND( bc2_e15215, bc2_e15085 )
    bc2_e15517 = NAND( r8_b6_q, bc2_e15085 )
    bc2_e15690 = NAND( bc2_e15215, r8_b7_q )

With piece `inv` (`bc2_e15085` = NOT `r8_b7_q`, `bc2_e15215` = NOT `r8_b6_q`): three of the four minterms of
the two wires `r8_b7_q` and `r8_b6_q`, each active low: `bc2_e15343` is low when both are low,
`bc2_e15517` when `r8_b6_q` is high and `r8_b7_q` low, `bc2_e15690` when `r8_b7_q` is high and
`r8_b6_q` low. A two-bit decode; what the two bits are is not known (they come off the poly bus above).

### Cell `bc2_enand` (master: the unit with bands y 15334-15352 and y 15378-15396)

Under the rail (`tools/bd2_umap.py 9796 15290 9960 15650 4 4`): VSS land y 15298-15332 with its contact
(9842,15311) | band 1 y 15334-15352 | strip y 15354-15376 | band 2 y 15378-15396 | output land y 15394-15436;
the diffusion is x 9805-9868 from y 15322 down (the land's top part x 9828-9868). The strip has no contact and
no exit east or west (closed outlines both sides): two pull-downs in series, about 78 wide (the diffusion's edge
lines cross both bands at x 9796-9800 and x 9876-9880: review round 3). The bands' west end caps
lie west of the rail at x 9782-9800. Output box (9896-9930, 15420-15446) on a tab of the land east of the rail,
its poly east along y 15424-15442. Load and tie are `bc2_einv`'s: block (9698-9754, 15397-15462) over the band
y 15417-15440 from the VCC land under M (9642-9696, 15380-15440; contact (9659,15399)), three orange bands with
one dark line between each in chip 2's stripped shot (view `k4`); tie wire x 9757-9773 north from the band into
the box (9728-9756, 15370-15396) on the block's top.

Copies at +174 and +347 (`tools/findcell.py`, clean shot: 0.93 and 0.89); overlay `ov_c`.

### Inputs and outputs

The four thin metals of piece `inv` run on south and each ends here on a pad at the east end of a band:

| Metal | Net | Tap | End |
|---|---|---|---|
| x 10093 | `bc2_e15215` | (10091,15345): band 1 of unit 15343 | south to y 15698, west to the pad (10006,15696): band 1 of unit 15690 |
| x 10007 | `bc2_e15085` | (10006,15391): band 2 of unit 15343 | the pad (10006,15566): band 2 of unit 15517 |
| x 10052 | `r8_b6_q` | (10050,15217): the inverter (piece `inv`) | the pad (10050,15522): band 1 of unit 15517 |
| x 9963 | `r8_b7_q` | (9963,15087): the inverter | the pad (9963,15738): band 2 of unit 15690 |

Outputs: `bc2_e15343`'s row y 15424-15442 east under all four metals to a pad (10137,15435), the south end of the
thin metal x 10137 (bare ground on x 10137 from y 15464 to y 15584), which runs north (`tools/follow.py`: to the
pad (10135,14783) of a bus row); `bc2_e15517`'s row y 15598-15616 east to a pad (10137,15608), whose metal goes
east and north on x 10172-10191 (seen on north to a corner at y 14735 and a pad (10092,14740)); `bc2_e15690`'s row
y 15771-15789 east to a pad (10006,15782), whose metal goes east and south on x 10050. Each is drawn to this
piece's edge (ports).

Crossings (`cdp4_candh.py`, and the four it flagged on a four-shot sheet, `x1`): every band and row under a thin
metal is a plain crossing (the row not widened, salmon, no hole). The test's flags at (9963,15563), (10007,15430),
(10093,15430), (10052,15343) were dark specks beside the row; its flags at (10007,15607), (10052,15607),
(9963,15780) are places with no metal at all (the open poly's green rim). The eight pads test as pads.

### Ambiguities (piece `nand`)

4. **The strip between the two bands** is taken as an internal node: no contact on it, closed outlines east and
   west of the rail. If it had an exit the gate would not be a plain NAND.
5. The boxes are drawn `B` as in piece `inv`.

### Left over by piece `nand` (all drawn since)

- The three outputs beyond their ports; the next unit down the E rail (from y 15830); the W rail's units; the M
  rail's west-side loads; the bus rows.

## Run 3 (2026-11-27), piece `bus2`: the decode's two inputs are `r8_b6_q` and `r8_b7_q`

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 08:47 -0600. Wiring only: two bus lines end to end, x 7545-10052, y 14377-14454,
and their thin metals down to piece `inv`'s (y 14660). No transistor, no uncertain item. Full extraction 2,525
nets (two joins), 4,853 transistors, 0 errors. Views in `cache/scratch/bc2/n4/`: `a` (west ends, 4x), `b`
(x 8220-8680), `c` (x 9340-9800), `w` (x 6700-7800 with `busl`'s rows), `gap` (x 7530-7790, 5x); each metal over
clean shot.

### What it establishes

The two wires that piece `inv` called `bc2_m10052` and `bc2_m10007` are **`r8_b6_q` and `r8_b7_q`**: the two
nets `busl` brought across the left bus field from the top-left logic to "a poly row at the field's foot toward
the bottom-centre logic's bus (y 14393, 14437)" (its ports (7550,14393) and (7550,14437)). So

    bc2_e15215 = NOT r8_b6_q          bc2_e15085 = NOT r8_b7_q
    bc2_e15343 = NAND(bc2_e15215, bc2_e15085)     low when both are low
    bc2_e15517 = NAND(r8_b6_q, bc2_e15085)      low when r8_b6_q = 1, r8_b7_q = 0
    bc2_e15690 = NAND(bc2_e15215, r8_b7_q)      low when r8_b6_q = 0, r8_b7_q = 1

all firm. The glossary has `r8_b6_q`, `r8_b7_q` and `r8_b4_q` as "believed three of R8's outputs" (north
ends not followed): if so this is the decode of a two-bit field of R8. The third, `r8_b4_q`, arrives at
y 14870, the height of `bc1`'s bus line `r8_b4_q` (y 14873), one input of `bc1`'s own three-NAND decode: a
lead, not followed here.

### The two lines

Lines 2 and 3 of the 13-line bus that `bc1` describes (its y 14397 and y 14439). Each is metal where it is free
and poly under the two groups of three wide vertical metals, with a pad and contact at each change:

| | `r8_b6_q` (y 14394) | `r8_b7_q` (y 14437) |
|---|---|---|
| poly row from `busl`'s end (x 7550) under `bc1`'s vertical metals | to the pad (7795,14394) | to the pad (7838,14438) |
| metal | x 7795-8250 | x 7838-8293 |
| pad, poly under `bc1`'s rails x 8335-8555, pad | (8250,14394) - (8598,14394) | (8293,14438) - (8641,14437) |
| metal | x 8598-9378 | x 8641-9421 |
| pad, poly under the W rail, M's stem and E's feeder (x 9455-9690), pad | (9378,14394) - (9764,14393) | (9421,14438) - (9722,14438) |
| thin metal east, south | to x 10052, down to the tap (10050,15217) and the end pad (10050,15522) | to x 10007, down, west at y 15046, down x 9963 to the pad (9963,15087) and the end pad (9963,15738) |

Evidence: `tools/tl5_tracks.py h 14394 7700 9800` and `h 14437 ...`: metal in both chips on the metal stretches
(no gap of 8 px), no metal on the poly stretches except the wide verticals crossing them, and in the clean shot
a hole (red minus green under 24) only at the eight pads and the two east ones; `cdp4_padc.py` on the ten pads:
hole, and ring with bright centre in at least one metal shot each ((9378,14394): chip 1 only; (9764,14393): a
small red-centred hole, ring and bright centre in both metal shots). Under the wide metals the rows are salmon
and unbroken in the clean shot (views `b`, `c`); the dark rings beside them at x 8320, 8400, 8480, 8560, 9520,
9610, 9700 lie in the gaps between two metals (the layers note's trap), not on the rows.
`tools/eof_tee.py` on the poly stretches: no branch.

**The join to `busl`'s rows** (x 7550-7778 / 7821): each row runs on east from `busl`'s drawn end under `bc1`'s
vertical metals x 7575-7760 to its pad: poly throughout (`tl5_tracks.py rows row 7520 7800 4 14392 14437`: poly
under metal or in the open at every sample but the 8-12 px dark edges of the metals; no pink field). No contact
to any of the verticals: chip 1's metal shot is plain bright metal over both rows. One place needs saying: under
the wide metal x 7664-7708 the clean shot shows the row y 14393 as three small patches of different colours
(grey, green, orange-red, 59-136 red against 200 or more for salmon) and chip 2's metal shot is dim there
(138-156 at x 7680-7688), while chip 1's is bright right across (201-219) with only the row's two edge lines
(down x 7685: dark at y 14380 and y 14404, 221-223 between). No ring in either chip: read as residue on the two
dies, not a contact (Ambiguity 6).

### Ambiguities (run 3)

6. **(7664-7708, 14393)**: residue or a contact of `r8_b6_q`'s row to the wide vertical metal there. Read as no
   contact (no ring in either metal shot). If it were one, `r8_b6_q` would be on that metal too (it is in
   `bc1`'s undrawn bundle; nothing else would change here).
7. **The pad (9768,14393)**'s hole is small and red-centred in the clean shot; the contact rests on both metal
   shots.
8. **(9476,14438)**, row B under the W rail's west margin (review round 4): the clean shot has a dark bar across the
   row, chip 1's other stripped shot a green spot with a ring, chip 2's stripped shot a small green spot at
   (9470,14431); neither metal shot has a ring and the row is not widened. The same kind of spot as Ambiguity 6: not
   a contact.
9. **(8940,14398)**: a dark notch on line A's metal in both chips; the metal is continuous beside it and the clean
   shot is plain field beneath: not a break or a tap.

## Run 3, piece `inv7` (2026-11-27): the inverter below the decode on the E rail

Same run. Region x 9640-10030, y 15805-16080: 2 transistors, no uncertain item. Views in `cache/scratch/bc2/n3/`:
`s_c`, `s_m` (2.5x), `u7_a` (4.4x, chip 2 stripped), `u7k` (the tie knot, 8x), overlay `ov7_a`.

    bc2_e15864 = NOT eof_w17000

- **Pull-down** under the rail (`tools/bd2_umap.py 9796 15796 9900 15950 4 4`): VSS land (9824-9868,
  15816-15852) with its contact (9843,15838); gate band y 15856-15872; output land y 15872-15908, which widens
  west to the rail's edge at y 15896-15912.
- **Input**: the band's poly runs east to a pad (10007,15867) (hole in the clean shot, ring in both metal
  shots), the north end of a thin metal x 10002-10014 that goes south (drawn to y 15960: port; seen to about
  y 16190, where it turns east). Placeholder `eof_w17000`.
- **Output**: a tab of the land east of the rail into a framed box (9898-9928, 15898-15928), its poly east to a
  pad (9963,15912), a thin metal south to a pad (9963,16062), whose poly is not drawn (port).
- **Load** beside M: a poly block x 9698-9782, y 15845-15912 over the band y 15862-15882 from the VCC land under M
  (9642-9696, 15850-15900; contact (9665,15877)): in chip 2's stripped shot three orange bands (y 15850-15858,
  15862-15882, 15888-15905) with one dark line between each (W 20, L 84: a weaker load than `bc2_einv`'s).
- **Tie**: the band's east end is the top of a diffusion strip x 9786-9800 between the block and the rail
  (chip 2's metal shot 133-179 / 104-137 / 73-91 down it at y 15866, 15876, 15895, 15925: pinker than field, blue
  above poly's; stripped R-G +15..+29), which runs south to y 15937 and widens west at y 15915-15937 into a framed
  box (9746-9772, 15912-15940) under a tab of the block's bottom (view `u7k`).
- **The strip meets the output land** at y 15896-15912 across the rail's west edge line (x 9800-9809): the land
  is tan to x 9804 under the rail there (`bd2_umap` rows 15900-15912) and the strip is diffusion to x 9800; the
  6 px between lie under the edge line (Ambiguity 10).

### Ambiguities (piece `inv7`)

10. **The join of the tie strip to the output land** rests on two diffusions meeting under the rail's 6-9 px
    edge line. If they did not meet, the load would have no connection to the output, which a gate cannot lack.

## Run 4 (2026-11-27): two more bus lines, and the W rail's first unit

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 09:46 -0600. Views in `cache/scratch/bc2/w1/`; survey notes `w1/notes.md`.

### Piece `bus3`: bus lines y 14611 and y 14655 end to end (wiring; no transistor, no uncertain item)

Lines 6 and 7 of `bc1`'s 13-line bus, built like lines y 14394 / y 14437 (piece `bus2`). Views `b_west`
(x 7540-7870, 4x), `b_mid` (x 8220-8690), `b_east` (x 8960-9220, 5x), `west` (the legs' ends), `row823`.

| line | from `busl` (x 7545) | pads | corner, leg south | ends |
|---|---|---|---|---|
| y 14611 | `lc2_w9079` (its row y 14611) | (7837,14611), (8292,14611), (8641,14611) | x 9184 | pad (9183,14977): the unit's upper gate row |
| y 14655 | `r10_b6_q` (its row y 14654) | (7794,14654), (8249,14653), (8597,14654) | x 9141 | through the pad (9140,14826), on to the pad (9141,15087): the unit's lower gate row |

- Each: a poly row from `busl`'s end under the vertical metals x 7575-7760 to its first pad (salmon, unbroken, no
  hole; `tools/eof_tee.py`: no branch); a metal east over field; a poly underpass under the three wide metals
  x 8330-8550 between two pads (salmon, no hole, no branch); a metal east to the corner and south.
  `tools/tl5_tracks.py h 14611 7540 9200` and `h 14655 ...`: metal in both chips except at the pads, the
  underpasses and 8 px ridges where the metal crosses `eof`'s poly columns (x 9000-9008; x 8999-9006, 9021-9029,
  9042-9050). All nine pads: hole in the clean shot, ring in a metal shot (`padc`; chip 2 shows none at
  (8597,14654), chip 1 does).
- East of x 9000 both metals lie lengthwise over poly rows that `eof` drew (`bc2_w15607`'s y 14600-14621,
  `eof_w15172`'s y 14644-14664) and cross its poly column x 9005-9023: no contact (`eof`'s reading, and here:
  salmon unbroken, no ring).
- **The pad (9140,14826)** lies on the leg x 9141, which passes through it (bright - ring - bright both ways). Its
  poly row y 14815-14832 runs east under the vertical metals x 9180, 9225, 9268, 9355, 9400 (plain salmon, no
  ring: view `row823`; the stretch x 9285-9340 is in the open), the three rails and the thin metal x 9552 to the
  input row of `bc2_e14955` (drawn from x 9872 in piece `inv`): `tools/tl5_tracks.py rows row 9120 9960 12
  14823`: poly all the way. So **the wire `bc2` called p14823 is `r10_b6_q`** (alias), and `bc2_e14955` = NOT `r10_b6_q`.
- `cache/scratch/cdp4/candh.py` is of no use at these crossings (a row's two edges under a vertical metal are
  its "pad" pattern: 7 of 25 plain crossings flagged); each crossing was read on a view instead.

### Piece `w1`: the W rail's first unit (3 transistors; no uncertain item since review round 6)

    bc2_w15042 = NOR(lc2_w9079, r10_b6_q)

Region x 9140-9700, y 14940-15170. Views `u1_acid`, `u1_acid1b`, `u1_metal` (5x), `col` (the column, both
stripped shots, 7x), `ld_*` (the load end, 8x, four shots), `x9399`, overlay `ov_m`.

- **Where it stands.** The pull-downs are in the open gap between the thin metal x 9390-9408 and the W rail
  (x 9463-9513). There the clean shot misleads (trap 28: rings, a khaki arm, green stripes at the rail's edge), so
  the column is read from the chip-2 metal shot and chip 2's stripped shot.
- **Lands.** Under the rail a land (9462-9506, 14944-14988) with a contact (9479,14965) and an arm west
  y 14968-14984 to x 9416 (stripped red - green 20-26 against -8..8 for the open field above it); 140 px south the
  next land (9458-9502, 15104-15158; contact (9480,15128)) with an arm y 15104-15118
  (`tools/bd2_umap.py 9450 15096 9530 15160 4 4`).
- **Gate rows.** y 14991-15008 from the pad (9183,14977) and y 15078-15095 from the pad (9141,15087): poly
  (chip-2 metal shot orange, blue 48-64) to end caps at x 9458 under the rail's edge.
- **The column** x 9416-9446 between the two arms. Its east edge is a dark line at x 9445-9448 in both metal
  shots that crosses both gate rows (`tools/px.py row 14999 ...`, `row 15086 ...`: 53-64 / 48-55 there
  between poly at 120-170) and both stretches between the rows (`row 15020`, `15024`, `15066`: 48-84), and
  is absent on the two arms (`row 14976`, `15110`), in the open field (`row 14952`) and at y 15042, where the
  strip leaves east. A line that prints through poly is a diffusion edge (trap 28). Which side of it is the
  diffusion: the rows end 12-14 px east of it (a gate's overlap) and run on west, so the channel is west of it.
  W 38, L 17 each (review round 6: the column's west edge is x 9408, under the thin metal's margin).
- **The two stretches between the gates and the box were drawn `?D`** (Ambiguity 11; firm since review round 6): chip 2's stripped shot reads
  red - green 8-15 on the upper (y 15012-15028) and -4..6 on the lower (y 15058-15072) at x 9426 / 9434, between
  the arms' 17-26 and the field's -8..8; both are 12-16 px between two dark lines.
- **Output.** In the column's middle a framed box (9412-9442, 15030-15056): the end of the middle poly row
  (y 15034-15051; poly at x 9416-9426 inside it, blue 60-67) on the column, a buried contact. The row runs west
  under the thin metals to a pad (9183,15043) (hole, ring), from which a metal x 9178-9192 goes south (drawn
  to y 15130: port; the follower runs it to y 15784 and east to x 9274). The upper leg x 9184 ends on the pad
  (9183,14977) 66 px north: no metal between the two pads.
- **Strip and load.** A diffusion strip y 15038-15058 leaves the column east (stripped red - green 19-26 at
  x 9441-9453; tan under the rail and under the thin metal x 9552: `tools/bd2_umap.py`), passes under a poly
  block (9578-9632, 15020-15100; its edges print through the block at y 15031-15038 and y 15060-15066) and ends
  on the VCC land under the M rail (contact (9662,15055), drawn in run 2). W 20, L 54.
- **Tie.** A finger of the strip runs south under the thin metal (x 9548-9558, to y 15077), then a framed box
  (y 15078-15106) to which the block's bottom-left corner reaches (open red-brown poly at x 9566-9580,
  y 15090-15105).
- **The thin metal x 9552 (`bc2_e15343`'s, not drawn here) has no contact there.** The clean shot over the box
  reads R 174-209, G 146-181 throughout, with no green centre and no dark core, where the certain pad on the
  same metal, (9552,14785), has both; the bright - dark - bright - dark - bright pattern of both metal shots is
  the metal lying over the box's frame. The same at the next unit's box (9552,15270). (`padc`'s hole count
  there, 502, counts tan pixels.) The thin metal x 9399 has no contact at the middle row either (no ring, plain
  salmon).
- **The rail is VSS** by the gate's build (pull-downs on its lands, the load's far end on the M rail, which is
  VCC by drawing). Its join to a ground rail is not drawn.

### Piece `w2`: the W rail's second unit and its inputs (3 transistors, no uncertain item)

2026-11-27 10:07 -0600. Views in `cache/scratch/bc2/w2/`: `west` (the rows' west ends, 4x), `p568a`, `p568c` (pads of the bus
line), overlay `ov_m`; unit 1's views `col2`, `u2k` in `w1/`.

    bc2_w15216 = NOR(lc2_w9125, bc2_e14955)        (lc2_w9125 is the wire busl also calls lc3_e9798 (old name))

With `bc2_e14955` = NOT `r10_b6_q`: high when `r10_b6_q` is high and `lc2_w9125` is low.

- **The unit is a copy of the first, 174 px south** (unit 1 is now the cell `bc2_wnor`; `sameconn` against the
  commit before: identical). Measured, not assumed: gate rows y 15165-15182 and y 15252-15269 and the middle row
  y 15208-15225 (`tools/px.py col 9376 ...`: 174 px below unit 1's, each); the same dark line x 9445-9448
  across both gate rows and both stretches between them, absent on the arms and at the strip (`tools/px.py row Y
  9406 9466 3 metal,metal1` for Y = 15150 arm, 15172 row, 15194, 15215 strip, 15240, 15260 row, 15283 arm); the
  middle row's poly end at x 9418-9424 inside the box and plain diffusion at x 9439-9457 east of it; the tie under
  the thin metal x 9552 (finger tan to y 15248, box y 15252-15279, no hole: `tools/px.py col 9552 15180 15300 4
  acid1b`).
- **Lands.** Upper arm: land 2's lower arm y 15142-15158 (land 2 has two arms west with field between them:
  stripped red - green -8..1 at y 15125-15137). Lower arm: the next land (9458-9502, 15278-15314) with a contact
  (9479,15292) (`tools/bd2_umap.py 9450 15262 9530 15340 4 4`; `padc`: hole, ring in both chips).
- **Load.** The strip ends on the VCC land of the inverter `bc2_e15215` under the M rail (contact (9668,15223),
  piece `inv`): `tools/bd2_umap.py 9626 15196 9704 15250 3 3`.
- **Upper gate row** from a pad (9227,15173), the south end of the leg x 9226 of **bus line y 14568**, built like
  the others: `busl`'s row `lc2_w9125` (port (7550,14567)) to a pad (7794,14569), a metal east, a pad
  (8250,14568), an underpass under the three wide metals, a pad (8597,14567), a metal east over field (nothing
  under it: `tools/tl5_tracks.py rows row 7540 9240 12 14568`) to the corner x 9226 and south
  (`tools/tl5_tracks.py h 14568 7540 9240`, `v 9226 14560 15180`: metal in both chips but for the pads, the
  underpass and 8-10 px ridges at the rows the leg crosses). No branch on the poly stretches.
- **Lower gate row** from a pad (9312,15261), the south end of a thin metal x 9307-9319 that starts on the pad
  (9314,14870) (`tools/follow.py 9312 15215 N`: ends there), which is the west end of `bc2_e14955`'s output row
  y 14860-14878: poly all the way from the row's drawn end at x 9872 (`tools/tl5_tracks.py rows row 9300 9890 10
  14869`), under the E, M and W rails and the thin metals x 9552, 9399, 9355 without contact (no branch).
- **Output.** The middle row runs west under the thin metals x 9399, 9355, 9313, 9269 to x 9222, below the pad
  (9227,15173) and 18 px clear of it, and turns south in the open as a poly column x 9222-9240 (drawn to y 15300:
  port).
- Not drawn: the W rail south of y 15330 (the next land down is 32 px tall and there is no third unit of this
  build under it).

### Ambiguities (run 4)

11. *(Closed by review round 6: both stretches are firm.)* **The column's two stretches between the gates and the box** (`?D` at (9416-9446, 15008-15034) and
    (9416-9446, 15054-15076)). For: the edge line x 9445-9448 runs the column's whole length between the arms; a
    gate row needs diffusion on both sides; the box sits in the column. Against: the stripped shot's colour is
    weak there (above). Without them the two pull-downs do not reach the output.

## Run 5 (2026-11-27): a six-input NOR under the W rail, and two more bus lines

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 10:57 -0600. Views in `cache/scratch/bc2/w3/` (`a_c`, `a_m`, `a_a`: y 15370-15595
in the clean, metal and chip-2 stripped shots, 5x; `b_c`, `b_a`: y 15590-15830; `ld`, `out_m`: the load end;
`j781`: the junction at (9245,15780); overlay `ov_a`) and `s1/` (the west channel south of unit 2).

### Piece `w3`: the NOR (7 transistors, no uncertain item)

    bc2_w15739 = NOR(bc2_p15520, cur_eq_q_n, tc2_r5718, bc2_w15216, eof_w16560, bc2_w15042)

- **Under the rail** (x 9463-9513; the clean shot is reliable there: `tools/bd2_umap.py 9440 15330 9580 15560 4 5`,
  `... 15560 ... 15750 4 4`, `... 15750 9660 15990 4 5`): one diffusion column x 9462-9506 from y 15382 to
  y 15830. Four lands with a contact to the rail: y 15382-15418 (9477,15400), y 15508-15547 (9478,15528),
  y 15638-15680 (9485,15660), y 15795-15830 (9475,15813) (`padc`: hole and ring each). Six salmon gate bands:
  y 15422-15440, 15482-15499, 15552-15570, 15612-15628, 15683-15702, 15770-15786. Between them three nodes: N1
  (y 15440-15482), N2 (y 15570-15612), N3 (y 15702-15770), each between two gates that lead to a land.
- **The three nodes are one.** Each has a diffusion neck east across the gap between the rail and the thin metal
  x 9545-9560: y 15461-15473, y 15591-15603, y 15734-15762 (in the gap, by trap 28's test on the centre line:
  `tools/px.py col 9530 15440 15492 3 metal,acid`, `col 9528 15570 15612 ...`, `col 9528 15700 15772 ...`:
  chip-2 metal plain with blue 80-93, stripped red - green 17-42, between two dark lines, field outside). The necks
  end in one wide diffusion strip x 9542-9590 from y 15457 south: tan under the thin metal
  (`bd2_umap`: `d` on x 9548-9566 from y 15460 to y 15790, pink field above y 15455), and east of the thin metal
  plain with stripped red - green 20-31 at x 9572-9584 (`tools/px.py row 15520 9516 9616 4 metal,acid`, `row
  15650`) inside an outline that starts at the corner (9597,15452) (`row 15440`: no line, field) and runs down
  x 9590-9597; field west of the thin metal (x 9524-9536: red - green -14..9).
  (Review round 8: the colour alone does not set the strip off from the ground east of it and above its outline,
  red - green 11-24 there against 17-29 inside; the closed outline, y 15455 and x 9594 into the tie box, carries
  the reading.)
- **No contact of the thin metal x 9552** (`bc2_e15343`'s) to the strip under it: the clean shot is plain tan at
  the follower's candidates (9552,15614) and (9552,15787) (R 192-200, G 166-180, no hole, no core).
- **Load** at the strip's south end: under the thin metal the strip runs to y 15797 and turns east at
  y 15770-15797 under a poly block (9572-9628, 15750-15818: three orange bands in chip 2's stripped shot, the
  strip's edges printing through at y 15768 and y 15800 and running on west of the block in the metal shot) onto
  the VCC land of the NAND `bc2_e15690` under the M rail (contact (9659,15746); `tools/bd2_umap.py 9626 15700 9704
  15810 3 4`: the land reaches x 9632 at y 15768-15790). W 27, L 56.
- **Tie**: a stem of the block runs north (x 9575-9598, open red-brown poly from y 15705) over the strip's
  south-east corner, in a framed box (9575-9598, 15722-15747) (views `ld`, `out_m`).
- **Output**: node N3 has an arm west out from under the rail, y 15733-15748 (`tools/px.py col 9447 15700 15776 3
  metal,acid`: plain, blue 88, red - green 20-34 between two dark lines), to a framed box (9402-9440,
  15727-15752) that holds the end of a poly row y 15732-15747 (`tools/px.py row 15740 9366 9470 3
  metal,acid,acid1b`: poly to x 9423 inside the frame, diffusion from x 9438: the same build as the first unit's
  middle box). The row runs west under the thin metal x 9399 (salmon, no hole) to a pad (9356,15739); a metal goes
  west and south from it (drawn to y 15800: port; `tools/follow.py 9330 15738 W`: south on x 9314 to y 15919,
  east to x 9363). No arm of this kind at N1 or N2 (the framed shapes in the gap there are in the clean shot
  only: plain in both metal shots).
- **The six gates' wires** (`tools/tl5_tracks.py rows row 9100 9470 8 15432 15491 15520 15562 15620 15651 15693
  15781`):
  1. y 15422-15440: a poly row from the west along y 15511-15530 (port at x 9160, placeholder `bc2_p15520`) to
     x 9320, north on x 9300-9320, east. It ends 20 px short of gate 2's pad (9357,15522).
  2. y 15482-15499: `cur_eq_q_n`: bus line y 14481's leg x 9357 ends on the pad (9357,15522); its row east to
     x 9440, north on x 9412-9440, east.
  3. y 15552-15570: `tc2_r5718`: bus line y 14524's leg x 9270 ends on the pad (9270,15566); its row east.
  4. y 15612-15628: `bc2_w15216`: the second unit's output column x 9222-9240 runs on south to a pad
     (9226,15391); a thin metal south to y 15652 and east to a pad (9268,15652); its row east to x 9440, north
     on x 9415-9440, east.
  5. y 15683-15702: a poly row from the west along y 15772-15790 (port at x 9160, placeholder `eof_w16560`),
     lengthwise under the metal of gate 6's wire without contact (salmon, no hole), to x 9242; north on
     x 9222-9242, east. It ends 13 px short of gate 6's pad (pink field between: view `j781`).
  6. y 15770-15786: `bc2_w15042`: the first unit's output metal x 9185 runs on south to y 15784 and east to a
     pad (9271,15784); its row east.
- The W rail is drawn on to y 15840; it goes on south (more lands and gate bands from y 15850: not drawn).

### Piece `bus4`: bus lines y 14524 and y 14481 end to end (wiring)

Built like the others (`tools/tl5_tracks.py h 14524 7540 9380`, `h 14481 ...`, `rows row ...`, `v 9270 14515
15575`, `v 9357 14472 15535`; `padc` on each pad): y 14524 is `busl`'s `tc2_r5718` (pads (7837,14524),
(8294,14524), (8641,14525); corner x 9270; south to the pad (9270,15566)); y 14481 is `cur_eq_q_n` (pads
(7794,14481), (8250,14481), (8597,14481); corner x 9357; south to the pad (9357,15522)). Nine of the 13 lines
are now drawn end to end.

## Run 6 (2026-11-27), piece `dec`: where two of the three decode lines go (wiring; no join, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 11:23 -0600. Views in `cache/scratch/bc2/w4/` (`e343`, `hop`: the south end of the
thin metal x 9552; overlays `ov_399`, `ov_517`) and `w1/` (`n_end`, `e_end`, `x9399`), `s1/` (`end399_m`,
`end399_c`). Connections unchanged (`tools/sameconn.py`): both wires only grow.

- **`bc2_e15517`** (low for R8 bits 7,6 = 0,1). Its metal x 10172-10191 runs on north from y 15290 to a corner at
  y 14740 and west onto a pad (10092,14740) (`tools/tl5_tracks.py v 10181 14720 15620`: metal in both chips from
  y 14740; it does not go on south of the turn at y 15608: `v 10181 15590 15720`). A poly row y 14731-14749 runs
  west (`tools/tl5_tracks.py rows row 8600 10200 12 14741`: poly from x 9416 to x 10150; no hole on it but the
  two pads': `h 14740 9380 10150`; `tools/eof_tee.py`: no branch) under the thin metals x 10052 and x 10007 and
  the E, M and W rails (review round 9: the M rail's metal is wide here, x 9552-9686 at y 14747 and north, undrawn
  north of y 14750; no thin metal x 9963 at this height) to a pad (9397,14740). **The bus metal of line y 14741 does not reach that pad**: no metal
  and no poly on the track from x 9106 to x 9390 (the bus line ends west of x 9100). A thin metal x 9392-9406 runs
  south from the pad (`v 9399 14725 15815`: no break in both chips at once), over the rows of the W rail's two
  units, of the six-input NOR and of its output without contact (review rounds 6, 7, 8), to y 15800-15814, west
  to x 9350, and ends on a pad (9357,15824) (hole in the clean shot, ring in both metal shots). The pad's poly
  goes south to a row y 15855-15875 that runs west (seen; not drawn: port).
- **`bc2_e15343`** (low for bits 7,6 = 0,0). Its metal x 10137 runs on north to a pad (10135,14783)
  (`v 10137 14760 15300`); a poly row y 14777-14793 west (`rows row 9540 10150 10 14785`: poly all the way; no
  branch) under the same thin metals and the E and M rails to a pad (9552,14785); a thin metal x 9545-9560 south
  (`v 9552 14770 15330`, `v 9552 15320 15800`: no break). It passes over the tie boxes of the W rail's units and
  lies lengthwise over the wide strip of the six-input NOR, without contact (review rounds 6, 7, 8). **Drawn to
  y 15835 (port).** Below that, measured but not understood: a contact pad at (9558,15860) (dark ring
  y 15845-15851, bright centre y 15857-15866 in both metal shots, a green centre in the clean shot) inside a
  framed box (9548-9568, 15848-15868) to which a poly row y 15847-15870 comes from a pad (9420,15862) in the
  west, and metal again on the same x from y 15884 to y 15932 over a diffusion. Whether the box is that row's
  end pad, a diffusion's contact, or both, is not read: the next piece.
- **`bc2_e15690`** (bits 7,6 = 1,0): not drawn further. Its metal x 10050 runs south to y 16125 and east along
  y 16118-16135 to x 10140, lengthwise over a poly row that runs from x 10040 to a pad (10180,16127); no hole
  under the metal's east end (view `e690`). Where its contact is, is not read.
- The other bus lines: the metals of lines y 14698 (`rst_c`) and y 14741 (`lc2_w8907`) end west of x 9100
  (`tools/tl5_tracks.py h 14698 8600 10200`: metal to about x 9079 and a leg at x 9093-9100; `h 14741`: to
  about x 9106), and line y 14785 (`lc3_w9947`) has no metal east of x 8600 but the piece `eof` drew: all three
  end in `bc1`'s region.

## Run 7 (2026-11-27), piece `w5`: an AND-OR-INVERT under the W rail (4 transistors; 3 uncertain items, one tie)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 11:42 -0600. Region x 9250-9700, y 15895-16140. Views in `cache/scratch/bc2/w4/`:
`s_c`, `s_m` (x 9390-9650, 4.9x), `w_c`, `w_m` (west of the rail, 5x), `l2_c`, `l2_m` (the load side, 6.5x),
`x2` (node X2), `pb_*` (the pad's south-west corner, 12x), `gc` (gate C's west end), overlay `ov5`.

    bc2_w16035 = NOT( bc2_p16067 OR (bc2_w15739 AND eof_w16040) )        (depends on the tie, Ambiguity 12)

- **Under the rail** (clean shot; `tools/bd2_umap.py 9424 15836 9534 16140 3 4` and a column classed at x 9470,
  9480, 9492): south of the six-input NOR's land 4 the rail lies over field from y 15866 to y 15900, crossed by one
  poly row (y 15848-15862: not a gate, field on both sides; not drawn). Then one diffusion column x 9458-9503:
  land 5 (y 15908-15942; contact (9473,15917)), **gate A** (y 15946-15960), node X1 (y 15964-15986), **gate B**
  (y 15988-16004), node X2 (y 16008-16058), **gate C** (y 16060-16074), land 6 (y 16078-16134; contact
  (9480,16107): ring in both metal shots, pits). X1 and X2 have no contact (`padc` counts metal at (9480,16030),
  but view `x2` shows bright unringed metal over plain tan in both shots). So X2 is pulled to land 6 through C and
  to land 5 through A and B in series.
- **Gate A is `bc2_w15739`.** The six-input NOR's output metal runs on from its port: south on x 9314 to
  y 15919, east to x 9356 and south through a pad (9356,15955) (hole, ring; `tools/tl5_tracks.py v 9314 15790
  15930`, `v 9357 15900 16150`: no break but the pad; the metal goes on south past y 16150: port). The pad's row
  y 15946-15960 runs east under the thin metal x 9420 (no pad pattern, no hole) to the rail and ends at x 9524.
- **Gate B**: a row y 15988-16004 from a pad (9312,15997) (hole, ring in chip 1), the north end of a thin metal
  x 9305-9320 that comes from the south (`tools/follow.py 9312 16060 S`: 2,150 px, to (9552,17868)); under the
  thin metals x 9357 and x 9420 without contact (`cdp4/candh.py` flags (9422,15997) as pad-like, clean-shot
  minimum +37: a row's edges, no hole). Placeholder `eof_w16040`.
- **Gate C** (corrected in review rounds 10 and 11): the band's west end is closed at x 9452 (field beyond); it
  runs on east past the rail's edge, turns south as a column x 9530-9549 (orange, unbroken in both metal shots,
  y 16062-16104) and east as a row y 16088-16106 under the thin metal x 9552 (no hole, no ring). **From x 9578
  to x 9631 that poly is the plate of another transistor** (review round 11): it runs on south to about y 16158,
  with one edge line at y 16110-16118 (the same in all four shots as the strip-edge line y 16016-16022 across the
  load above), channel-bright poly y 16118-16142, a second edge line y 16142-16148; a diffusion strip
  y 16116-16142 leaves it east onto the VCC land and west (tan x 9564-9574). So `bc2_p16067` is the gate of a
  pull-up from VCC, the load of the next gate south, whose tie and output are not read. Drawn to the plate's
  west edge x 9578 (port); the plate and its strip are the next piece.
- **Load.** X2 leaves the rail east at y 16022-16048 (`tools/px.py row 16035 9500 9650 3 metal,acid,acid1b`):
  diffusion across the gap (plain, blue 82-86), tan under the thin metal x 9545-9560, to x 9575; then under a
  poly x 9579-9628 (orange in the open, salmon under the thin metal x 9594-9608) onto a VCC land under the M rail
  (9635-9691, 16026-16072; contact (9663,16043)). W 26, L 49.
- **The load's gate** is the south part of a poly pad (9540-9628, 15978-16050): `tools/px.py col 9620 15970 16062
  3 metal,acid,acid1b` has poly from y 15982 to y 16045 with one dark line at y 16018-16021, the strip's north
  edge printing through (two polys would show a gap). The pad has a contact (9597,15995) (hole, ring in both
  chips), from which a thin metal x 9594-9608 runs south (`v 9600 15970 16210`: to about y 16173; drawn to
  y 16060: port).

### Ambiguities (run 7)

12. **The tie of the load** (**firm since run 18, 2026-12-28: read at its own place against `tl1`'s and `bc4`'s copies, "Run 18", piece A; the items were** `?D 9541,15996:9561,16024`, `?P 9541,15990:9561,16014`, `?B 9538,15992:9564,16020`;
    moved in review round 10). It is the framed box (9538-9564, 15992-16020) at the pad's south-west corner,
    under the thin metal x 9552: heavy east and west frames that the field control at y 15958 lacks, a weak
    south line onto the strip, the pad's top band on its north: the first unit's tie, mirrored. The overlap of
    poly and diffusion inside it cannot be resolved (its centre in chip 2's stripped shot is grey, not
    poly-coloured like the control), hence `?`. The first reading (a finger at x 9566-9578) was wrong: an edge
    line crosses its foot at y 16016-16022 and the pocket reads field.
13. *(Closed in review round 10.)* **X2's exit west**: the arm (x 9441-9457, y 16016-16047, no edge line inside,
    stripped red - green 16-37 as on the strip east) and the buried contact of the row y 16040's end on it are
    confirmed by the reviewer (the box has the x-structure of the six-input NOR's output box: frames x 9402-9414
    and x 9429-9438, interior x 9414-9426) and are drawn firm. So X2 leaves on the poly row y 16031-16049 west
    to a pad (9270,16041), the north end of a thin metal going south (`tools/follow.py`: to y 16351).
    **The thin metal x 9415-9430 has NO contact on that box** (drawn as one before the review: wrong).

**Read and NOT drawn** (measurements in `cache/scratch/bc2/w1/notes.md`, last sections; verdicts of review round
10 below): (a) the thin metal x 9552 of `bc2_e15343` passes over the tie box (9538-9564, 15992-16020) and over the
box (9548-9568, 15848-15868) further north **without contact** (reviewer; the tracer's first reading of both as
contact pads was wrong); its continuity over the first cannot be shown from the metal shots (dark y 15992-16006
and y 16010-16029). Whether it ends at y 16104 over gate C's poly row is not shown (review round 11): both
chips are dark from y 16104 to y 16142 and bright again on the same line from y 16142, over a dark-framed tan
block (9550-9558, 16118-16137); on the row itself nothing is visible (no hole, no ring, the metal not widened). (b) The vertical poly x 9507-9529, y 15895-15932
is one poly with gate A (reviewer: one 7 px line at y 15933-15939 with orange poly on both sides) and is a gate
between land 5 and the diffusion (9536-9575, 15885-15932): `bc2_w15739` gates a second pull-down, not drawn yet
(the next piece), whose node has a poly block (9579-9628, 15890-15935) and the M rail's land east of it and a
framed box (9548-9568, 15848-15868) north of it at which a poly row from the pad (9420,15862), the block's stem
and a diffusion finger meet.

## Run 8 (2026-11-27), piece `w6`: the second pull-down of `bc2_w15739` (2 transistors; 4 uncertain items, one box)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 12:36 -0600. Region x 9400-9700, y 15840-15945. Views in `cache/scratch/bc2/w4/`:
`k_acid1b`, `k_metal`, `k_acid` (8x), `pa_*` (the box, 12x, four shots), `hop` (the row from the west, three
shots), `r_c`, `r_m`, overlay `ov6`.

    bc2_w15915 = NOT bc2_w15739                 (depends on the tie, Ambiguity 14)

- **The gate** is a branch of gate A's poly north along the rail's east edge, x 9507-9529, y 15898-15946
  (`tools/px.py col 9516 15868 15972 3 metal,acid,acid1b`: salmon y 15901-15931, one dark line y 15934-15940,
  salmon again from y 15943: one poly, the line a diffusion edge; review round 10 read it so independently: one
  7 px line with orange poly on both sides at x 9524). West of it land 5 (tan to x 9503), east of it a node:
  `tools/px.py row 15915 9450 9644 3 metal,acid,acid1b`, `row 15903`, `row 15928`: tan from x 9536 to x 9573,
  the two dark lines inside it (x 9543, x 9564) being the edges of the thin metal x 9545-9562 that lies over it.
  The poly is brighter over the channel (241-243 at y 15904-15925 against 187-225 at its ends). W 31, L 22 (review round 13: the active strip is y 15901-15932; the branch has an end cap to y 15884).
- **The node** (9536-9574, 15898-15934): tan under the thin metal x 9552 of `bc2_e15343`, which has no contact
  to it (plain tan 186-198 / 152-174 down x 9558 from y 15884 to y 15926; the metal not widened; review round 10).
  Field south of it (pink under the metal from y 15941).
- **Load**: the node's band y 15907-15934 runs east under a poly block x 9579-9628, y 15890-15938
  (`tools/px.py col 9605 15880 15948 ...`, `col 9622 ...`: poly from y 15892 to y 15956 with two dark lines, y 15904-15910 and
  y 15934-15938, the band's two edges: corrected in review round 13, the tracer had the second as the block's bottom) onto the VCC land under the M
  rail (`tools/bd2_umap.py 9626 15880 9704 15975 3 4`: the land reaches west to x 9635 at y 15904-15932;
  contact (9662,15938), drawn in run 3, whose review noted it as "probably the supply end of an undrawn load
  west of the M rail"). W 27, L 49.
- **The block's stem** runs north, x 9579-9600, to y 15850 (`tools/px.py col 9588 15838 15945 ...`: orange poly
  from y 15853 to y 15901 without a line: one poly with the block); a dark frame closes it at y 15845.
- **The row from the west**: a pad (9420,15862) (hole in its middle, ring in both metal shots: `padc`; it is the
  north end of the thin metal x 9415-9430, which goes south: no metal north of it) with a poly row y 15849-15865
  east: open poly x 9440-9455, salmon under the rail (over field: land 4 ends at y 15830 and the column starts
  again at y 15908, so it is no gate), orange in the gap to x 9538
  (`tools/tl5_tracks.py rows row 9400 9560 5 15857`; `tools/px.py row 15858 9432 9582 3 ...`).

### Ambiguities (run 8)

14. **The box (9548-9568, 15848-15868): the node's tie and its exit** (**firm since run 18, 2026-12-28, both the row and the stem join: "Run 18", piece A; the items were** `?D 9553,15862:9567,15900`,
    `?P 9562,15850:9582,15866`, `?P 9538,15850:9556,15866`, `?B 9548,15848:9568,15868`). A diffusion finger
    runs north from the node (tan x 9555-9566 at y 15890; a pale box y 15870-15880; green in chip 2's stripped
    shot at (9557,15874)) into a framed box, at which the stem (from x 9578 in the east) and the row (to x 9538
    in the west) both arrive: 12 px of frame lie between the row's end and the box's middle, 15 px between the
    middle and the stem. Review round 10: "row, stem and a diffusion finger meet at it; whether row and stem
    each join cannot be told." Drawn: both join (the stem makes the block a tied load; the row takes the output
    west to the pad (9420,15862) and the thin metal x 9420). If only the stem joins, the gate has no exit; if
    only the row joins, the block is a pull-up gated by something else. The thin metal x 9552 passes over this
    box without contact (review round 10: no hole, the box's interior off-centre from the metal).

## Run 9 (2026-11-27), piece `w7`: a second NOR-AND gate on the W rail, cross-coupled with `bc2_w16035` (5 transistors; 3 uncertain items)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 13:01 -0600. Region x 9250-9640, y 15900-16365. Only what is firm is drawn; what is
seen and not read is listed at the end. Views in `cache/scratch/bc2/w7/`: `g_c`, `g_m` (the gates, 6.5x),
`gw_c`, `gw_m` (the rows' west ends), `end420` (the end of the thin metal x 9420), `p270`, `p600` (two end
pads), `e_acid1b`, `e_acid`, `e_metal` (east of the rail, 7x), overlay `ov7`.

- **Under the rail** (clean shot; `tools/bd2_umap.py 9424 16132 9534 16260 3 4`, `... 16256 ... 16330`, and
  columns classed at x 9470, 9482, 9494, 9504): south of land 6 the rail lies over field (y 16138-16168). Then a
  diffusion column x 9458-9508: a node (y 16170-16195), **gate D** (y 16198-16216), a node (y 16220-16242),
  **gate E** (y 16244-16264 at x 9490, stepped 6 px lower west of x 9475), land 7 (y 16268-16330 and on; contact
  (9476,16290): a dark dot in the clean shot, ring and bright centre in the metal shot, pits below it). The upper
  node has no contact (plain tan; bright mottled metal without a ring). So the upper node is pulled to ground
  through D and E in series (it has no name of its own: through the tie it is `bc2_p16067`).
- **Gate D is `eof_w16040`.** The thin metal x 9305-9320 (from the pad (9312,15997), gate B of `bc2_w16035`)
  runs on south (`tools/tl5_tracks.py v 9313 15990 16260`) through a pad (9313,16215): ring and bright centre in
  both metal shots, a green hole in the pad's middle in the clean shot (6 of 9 samples of the middle 7 x 7 px green,
  against 9 of 9 at the certain contact (9356,15955) and 0 of 9 at the pass-over (9421,16040)); the metal goes on
  south (port at y 16250; `tools/follow.py`: far south). The pad's row y 16204-16222 runs east
  (`tools/tl5_tracks.py rows row 9240 9470 6 16208`; no branch: `tools/eof_tee.py`) under the thin metals
  x 9357 and x 9420 without contact (no hole; the dark ring at (9378-9402, 16205-16220) in the clean shot lies in
  a gap between two metals and has plain orange poly in the metal shot) to the rail.
- **Gate E is `bc2_w15915`** (through run 8's `?B`). The thin metal x 9415-9430 from the pad (9420,15862) runs
  south (profile down x 9423 from y 16050 to y 16290 in both chips and the clean shot: metal but for 6-10 px
  ridges at the rows it crosses, over field or plain salmon, no hole; wider, 17-18 px, at y 16068-16074 over
  field) and ends by a step west on a pad (9407,16262): a green hole in the pad's middle (9 of 9), ring and bright
  centre in chip 2's metal shot. The pad's row y 16250-16270 runs east to the rail, stepping up 6 px at x 9475.
- **The node's neck east**: y 16170-16184 across the gap (`tools/px.py row 16176 9500 9584 3 metal,acid,acid1b`:
  plain, blue 83-91, stripped red - green 15-29 at x 9521-9539, against 7-10 at y 16150 and 1-9 at y 16232;
  `col 9528 16100 16220 4`: the two edge lines at y 16160-16168 and y 16184-16188) into a tan block under the
  thin metal x 9552 (`tools/bd2_umap.py 9504 16096 9584 16216 3 4`). Drawn to x 9542: port.
- **`bc2_w16035`'s two exits to their pads** (wiring): the thin metal x 9600 runs south to its end on a poly pad
  (9580-9625, 16180-16215) with a contact (9597,16197) (`v 9600 16000 16215`: ring y 16174-16192 and
  y 16201-16214 round a centre with a hole; 9 of 9); the thin metal from the pad (9270,16041) runs south to a pad
  (9270,16345) (ring, bright centre, hole: view `p270`), whose poly row y 16336-16354 goes east (drawn to
  x 9345: port).

### After review round 14: the rest of the node's gate (3 more transistors; 3 uncertain items)

    bc2_p16067 = NOT( bc2_w16035 OR lc2_w8907 OR (eof_w16040 AND bc2_w15915) )     (depends on the tie, Ambiguity 15)
    bc2_w16035 = NOT( bc2_p16067 OR (eof_w16040 AND bc2_w15739) )                   (run 7)

With `bc2_w15915` = NOT `bc2_w15739` the two gates are cross-coupled: **a latch** with data `bc2_w15739` (the
six-input NOR), enable `eof_w16040` and a third input `lc2_w8907` that forces `bc2_p16067` low; outputs
`bc2_w16035` and `bc2_p16067`. (As extracted; it stands on Ambiguities 12, 14 and 15.)

The reviewer of round 14 found two more pull-downs on the node; the tracer measured both again before drawing:

- **East, gated by `bc2_w16035`.** The neck enters a diffusion block under and east of the thin metal x 9552
  (`tools/px.py col 9566 16150 16300 4 metal,acid,acid1b`: tan y 16166-16234, a dark line y 16238-16242,
  channel-bright salmon y 16246-16258 (233-245 / 159-180), a line at y 16262, tan y 16266-16286, field from
  y 16290). South of the poly a diffusion arm y 16268-16288 comes east from land 7 (`row 16280 9496 9610 4`: tan
  under the rail's edge and under the thin metal; plain with blue 86-88 and stripped red - green 16-29 in the gap;
  it ends at x 9592). The poly is a row y 16243-16262 from x 9545 to x 9622 (`row 16252 9530 9640 4`: orange,
  blue 57-69, east of the thin metal), the foot of a poly that comes south on x 9600-9622 from the pad
  (9580-9625, 16180-16215) of `bc2_w16035`'s thin metal (`col 9612 16195 16275 4`: orange without a line from
  y 16215 to y 16259). `tools/eof_tee.py` finds that stem as the row's only branch. W 18, L 19.
- **West, gated by `lc2_w8907`.** Under the thin metal x 9415-9430 (`tools/bd2_umap.py 9400 16084 9448 16200 3
  4`): tan y 16100-16112, salmon y 16120-16132, tan y 16144-16152 at x 9415-9442, narrowing to x 9430-9438 down
  to y 16180: a diffusion strip crossed by a poly row. From the strip's foot an arm y 16166-16194 crosses the gap
  east to the node (`tools/px.py row 16180 9396 9470 3 ...`: stripped red - green 30-37 at x 9441-9456, against
  0-17 at y 16148). **North of the row the strip's join to land 6** across the gap at y 16096-16108 is weaker
  (`row 16101`: stripped red - green 19-29 in the gap against 15-23 on plain ground west of the thin metal):
  `?D` (Ambiguity 16). The row y 16119-16137 comes from a pad (9227,16130) (a green hole in a salmon pad
  9212-9245, ring and centre in the metal shot: view `r128w`), through which a thin metal x 9221-9236 passes;
  it runs east under the thin metals x 9270, 9312, 9357 over field (no hole: `tools/tl5_tracks.py h 16128 9240
  9460`; no branch) and ends with a cap in the gap at about x 9456. That thin metal, placeholder `lc2_w8907`,
  comes from the west along y 15815-15837 and turns south at x 9228 (view `top228`); it goes on far south
  (`tools/follow.py 9228 16160 S`). W 30, L 18.
- **Pull-up.** The block's north end (tan at x 9566 from y 16124, one faint line at y 16157: reviewer) is the west
  end of the strip y 16116-16142 under the plate (9578-9631, 16088-16158) of gate C's poly `bc2_p16067` (review
  rounds 11 and 12), which runs east onto the VCC land under the M rail (whose slot contact is 9652-9675,
  16040-16120). W 26, L 53.
- Bands D and E end at about x 9522 (reviewer: an end line at x 9523-9526 at the bands' heights, plain ground
  beyond; the rounded outline east of it is a field pocket).

### Ambiguities (run 9)

15. **The tie of the pull-up** (**firm since run 18, 2026-12-28, and redrawn as `B 9530,16115:9562,16135` with a 12 px tab: "Run 18", piece A; it was** `?P 9534,16100:9560,16136`, `?B 9532,16114:9562,16141`; the frame is
    x 9532-9562, y 16116-16140, 14 px further west than first drawn: review round 15). A framed box under the
    thin metal x 9552 at y 16106-16141: both metal shots dark for 34 px, dim tan inside, no hole
    (`tools/px.py col 9556 16100 16220 4 metal,acid,acid1b`), directly south of the poly row y 16088-16106 of
    `bc2_p16067` and on the block's tip. Reviewers of rounds 12 and 14: "probably a tie of the row, not
    provable". With it the node is `bc2_p16067` and the plate is its load; without it the node has only
    pull-downs and a pull-up gated by a net with no driver, which cannot be.
16. **The west pull-down's source** (`?D 9438,16096:9462,16108`): whether the strip north of the row meets
    land 6. If not, that transistor's other end is not found.
    Review round 15 reads it as joined (the gap band y 16094-16108 at x 9450 matches the arm and differs from the
    field between them: stripped red - green 21-36, 14-16, 22-37; no edge line at x 9443, where y 16150 has one;
    land 6's tan reaches x 9460 here against x 9468 at y 16128); round 14 had "probable". Kept `?`: the tracer's
    own measurement does not separate it from plain ground.

**Seen and NOT drawn**:
- a framed box (9391-9427, 16159-16188) at the west arm's west end, half under the thin metal x 9420: not a
  contact of that metal (the metal is not widened; reviewer: interior tan, no hole; the tracer's row at y 16180
  reads grey, 121-155 / 126-155, at x 9414-9426, which is not a pad's hole either). No poly is seen leaving it.
  Review round 15: frame x 9389-9430, y 16157-16189; it sits on this net's diffusion, tan inside, frame lines
  only towards the strip and the foot; field north, west and south; "a buried-contact-like box that joins nothing
  I can find; unresolved".
- the land's column south of y 16330: under a channel-bright band y 16338-16352 (the row from the pad
  (9270,16345): a gate of `bc2_w16035`) to diffusion y 16360-16390 (reviewer).
- a dark dot at (9447,16233) in chip 1's clean shot only; the patch there reads field (reviewer).
- the thin metal x 9552 of `bc2_e15343`: still not found where it makes contact.

## Run 10 (2026-11-27), piece `dec3`: the third decode line leaves south (wiring; no join, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 13:48 -0600. Views in `cache/scratch/bc2/e1/` (`end`: the east end, 8x; overlay
`ov`) and `w4/e690`. Connections unchanged (`tools/sameconn.py`).

**`bc2_e15690`** (low for R8 bits 7,6 = 1,0). Its metal runs on from y 15830: south on x 10044-10057 to a
corner at y 16128 (`tools/tl5_tracks.py v 10050 15820 16135`: metal in both chips but for an 11 px ridge at
y 16111-16122, where it steps onto a poly row's north edge), east along y 16120-16136 lengthwise over that poly
row (`rows row 10030 10200 6 16128`: poly from x 10036 to x 10162; salmon unbroken under the metal, no hole:
`h 16128 10040 10150`: no contact), to a corner at x 10138, and **south** on x 10131-10145
(`tools/px.py col 10138 16110 16180 3 metal,metal1,acid1b`: bright y 16125-16134, a 6 px ridge at y 16137-16140
where it leaves the row's south edge, bright again from y 16143 over pink field; `v 10138 16140 16320`: no break
in either chip). `tools/follow.py` had stopped at the corner (its "end 10144,16131"), which run 6's notes took
for the metal's end. Drawn to y 16300, the package's south edge (port); `tools/follow.py 10138 16155 S`: on
to y 16569, east to x 10182 and south to y 17173, in `bc4`'s region.

The poly row under the horizontal stretch ends east on a pad (10180,16127) (a green hole in a salmon pad, ring
and bright centre) that belongs to another thin metal, which comes onto it from the north on x 10170-10190; the
row's metal ends 20 px short of that pad's ring (orange open poly between, x 10150-10162). Neither is drawn.

So all three decode lines of R8's bits 7,6 leave the decode: `bc2_e15343` and `bc2_e15517` west across the block
and south along its west rail (run 6), `bc2_e15690` south out of the block.

## Run 11 (2026-11-27), piece `dec1`: `bc2_e15343`'s thin metal on south, out of the package (wiring; 4 `?M`)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 14:04 -0600. Views in `cache/scratch/bc2/w8/` (`end_metal`, `end_metal1`,
`end_acid1b`: the narrow stretch, 10x; overlay `ov1`) and `w4/` (`e343`, `pa_*`, `pb_*`). Connections and
equations unchanged (`tools/sameconn.py`; `bc2_e15343` = NAND(`bc2_e15085`, `bc2_e15215`) stays firm: the
`?M` lie beyond every gate of this net that is drawn).

**`bc2_e15343`** (low for R8 bits 7,6 = 0,0) has no load in this package south of its decode: its thin metal
x 9545-9562 runs from the port of run 6 (y 15835) south past the three gates on the W rail's east side and out
at y 16370 (the claim's edge). `bc4` run 2 follows it to its end on a pad (9554,17518). (`tools/follow.py 9554 16160 S
--gap 45` reports "to y 17568, west to x 9358 and north to y 17428": it bridges from that pad onto another wire's
metal; that route is not this net's.)

- **No contact on the way**: the clean shot under it has no hole (tan over the nodes of `bc2_w15915`,
  `bc2_w16035` and `bc2_p16067`, salmon over the rows, pink over field; profile down the metal from y 16096 to
  y 16420), and the metal is never widened into a pad (12-15 px, 8 px on the narrow stretch). The three framed
  boxes it lies over were each judged a pass-over by a reviewer (rounds 10, 13, 15).
- **`?M` by trap 27** (`tools/tl3_thin.py 9545 9562 15830 16375 --thr 176 --min 8`: dark in both metal shots for
  14 px or more): y 15842-15857 and 15866-15884 (the tie-and-exit box of `bc2_w15915`), y 15994-16006 and
  16010-16029 (the tie box of `bc2_w16035`'s load), y 16104-16139 (the tie box of `bc2_p16067`'s load), and
  y 16228-16244 (17 px: no box there, the south edge of `bc2_p16067`'s block and the north edge of the row
  y 16243-16262 follow each other). Elsewhere only bars of 8-13 px.
- **The narrow stretch**: from y 16188 to y 16228 the metal is about 8 px wide and 5 px further west
  (x 9545-9553), over field beside the block; bright in both metal shots (views `end_metal`, `end_metal1`),
  where `tools/tl5_tracks.py v 9552 16140 16700` reports "no metal" (its fixed column misses the jog).

So of the three decode lines of R8's bits 7,6 two leave the package south (and the third too: run 12).

### Ambiguities (run 11)

17. **Continuity of `bc2_e15343`'s thin metal over three boxes and one double edge** (**the four are `M` since run 18, 2026-12-28: "Run 18", piece B;** the four `?M`; `bc4`'s six of the same wire are firm since its run 12: last section of this file). For: the
    metal keeps its line and width on both sides of each; pass-overs by the clean shot. Against: the photos
    cannot show metal on a step (trap 27).

## Run 12 (2026-11-27), piece `dec2`: `bc2_e15517` on from its pad, out of the package (wiring; no join, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 14:16 -0600. Views in `cache/scratch/bc2/w9/` (`c`, `m`: 5x; overlay `ov`).
Connections unchanged (`tools/sameconn.py`).

**`bc2_e15517`** (low for R8 bits 7,6 = 0,1) does not end on the pad (9357,15824) of run 6. The pad's poly runs
south (x 9345-9369, open red-brown poly) into a row y 15860-15880 that runs west (`tools/tl5_tracks.py rows row
9180 9365 5 15867`: poly all the way; orange without a break in the metal shot; no branch:
`tools/eof_tee.py h 15857 15877 9205 9340`) under the thin metals x 9314 (`bc2_w15739`'s) and x 9228
(`lc2_w8907`'s) without contact (no hole on the row: `h 15867 9200 9350`; no ring or widening) to a pad
(9184,15869) (a green hole in the pad's middle, ring and bright centre in both metal shots). From the pad a thin
metal runs west to x 9142 and south (`tools/tl3_thin.py 9133 9150 15875 16375 --thr 176 --min 8`: no stretch
dark in both metal shots at all; pink field under it throughout, no hole-like spot). Drawn to y 16370, the
claim's south edge (port); `tools/follow.py 9150 15900 S`: on to y 17174.

**Not diffusion**: in the clean shot two tan patches lie north and south of the row at x 9250-9298
(y 15810-15848 and y 15888-15930). They are open field between the protected (pink) strips of the thin metals
x 9228 and x 9314: khaki by the legend for open field, plain ground with no outline in the metal shot. The row
is a wire there, not a gate.

So all three decode lines of R8's bits 7,6 cross the centre block without a load in it and leave south:
`bc2_e15343` at (9551,16370), `bc2_e15517` at (9142,16370), `bc2_e15690` at (10138,16300).

## Run 13 (2026-12-17): the part's survey, and what it found undrawn (wiring and supply metal; 1 uncertain item)

Survey: `tools/undrawn.py` on x 9000-11000, y 14050-18550 (poly and diffusion, then metal), and views of every gate
column at 1.25x with all traces outlined (x 9000-10000, y 14580-17650; x 10250-10950, y 14560-18630:
`w1`-`w3`, `ee1`, `ee2`). Undrawn: the items below, and an empty frame at about (9917-9960, 17326-17363) over the east edge of
`eof`'s NOR `cudisp_drv_in` (its diffusion ends at x 9947): a closed double outline, dark on every side in both metal shots
(`r3`, 4.4x; `v2`, 5x), plain inside, with no poly and no metal on it. It looks like a buried-contact frame without a poly: not a device, joins
nothing; not drawn.

### Piece `dline`: the data of R16's latch bits s3 to s6

`bc1` drew its lines 3-6 (`mac11` .. `mac8`) to x 8040. They go on east as four poly rows under the supply
metal to the feet of `cdp4`'s four data tracks:

| Line | Steps up one track (43 px) at x | Ends on the pad |
|---|---|---|
| 3, `mac11` | 8169, 8516 | (8855,14090): `cdp4_in6_s3` (old name) |
| 4, `mac10` | 8210, 8559, 8908 | (9245,14090): `cdp4_in6_s4` (old name) |
| 5, `mac9` | 8256, 8601, 8952, 9297 | (9635,14090): `cdp4_in6_s5` (old name) |
| 6, `mac8` | 8299, 8646, 8995, 9341, 9688 | (10025,14090): `cdp4_in6_s6` (old name) |

At every foot the northernmost row ends on the pad and the rest step up just east of it, as lines 1 and 2 do at
x 8075 and 8465. Read at 1.25x in the metal, stripped and clean shots (`st_a`, `st_b`, overlays `o1`, `o2`) and at 2.2x
in the metal shot (`k4`): the rows are orange in the open, salmon under the rails; some steps lie under a rail
(x 8210, 8256, 8299, 8601) and show in the clean shot. No row has a pad before its end. So **all six data inputs of
R16's latch row D are the lines `mac13` .. `mac8`**, firm (`notes/operation.md` had the last four as believed).

### Pieces `sup` and `supb`: the supplies

- **Between the central datapath and this logic** (y 14050-14980): the datapath's rails join in straps, and each strap
  feeds one rail of the gate columns. VCC: x 7795 to `bc1`'s RL2; x 8228 and 8623 to the rail x 8535; x 9011, 9401,
  9793 to the M rail; x 10181 and 10572 to the rail x 10746. VSS: x 7882 to `bc1`'s RL3; x 8011 to the rail x 8360;
  x 8793 to the rail x 8710 and the W rail; x 9963 to the E rail and the rail x 10572. The other VSS rails (x 8403, 9185,
  9572, 10355) end at y 14062. Views `s_a`-`s_e`, `k1`-`k4` (0.8-2.4x); overlays `o3`, `o4`.
- **Across the routing channel between `cdp2` and `cdp3`** (y 7820-8045): thirteen rails, each straight (`g12`).
- **At the foot**: the rails x 10572 and x 10746 between their drawn stretches; the M rail (x 9642-9694), the rail x 10746 and the rail x 8535
  run onto the VCC plane under the bottom bus (y 18517-18794), from which a trunk x 8646-9292 goes down to the VCC pad
  (about (9030,19980)), with arms to the clock driver (y 19099-19148) and to CUDISP's driver (y 19104). Views `k7`-`k11`, `o5`, `o6`.
- Every wide metal was joined to the labelled rail at each end and the extraction has no short: a rail on the wrong
  supply would be one. `tools/amr_supply.py --list`: 98 separate pieces of `vss` (114 before) and 67 of `vcc` (91);
  the VCC pad now reaches the central datapath's, the bottom-centre logic's and the clock driver's VCC.

- **The VCC contact of the island device on `ck_out`'s branch W** (`trunks`' strip x 10438-10497): the strip's north end
  (y 18731) lies under the plane with a contact at (10463,18753), a ring with a bright centre in both metal shots on tan
  diffusion in the clean shot (`v1`, 3x). `trunks` had the strip's supply by label only.

### Piece `pairw`: three points at the pair under the W rail (from `eof`'s review round 129)

1. The strip's join to land 6 (9438-9462, 16096-16107) is firm: at y 16098-16104 it reads as the arm at y 16176-16188
   does in both metal shots and chip 2's stripped shot (`px.py col` 9447 and 9451), with an edge line on each side.
2. The active area runs west of the rail to x 9433 from land 5 (y 15927) to the upper node and from the lower node to
   land 7 (y 16288): `px.py row` at y 15974, 16012 and 16234, the same profile as the copy's at y 16581 and 16841
   (`p2`, `p3`, 3.7x). Gates A, B, D, E are about 70 wide. Geometry only.
3. The lower node's arm has a framed box (9402-9440, 16164-16186) with a stub of poly that ends at x 9390: the place
   where the copy's row `eof_w16674` leaves. Here nothing is on it (`p1`, 5x).

### Piece `cap16b`: a large diffusion beside `eof_w16674`'s box

The rectangle x 9036-9250, y 16781-16996 is solid diffusion (flat tan in the clean shot, an outline all round) under five
thin metals, without a poly or a contact (`r1`, 2.2x): no transistor. It is like `eof`'s `cap16` 300 px north, on the same
node of the neighbouring latch. Its east edge meets the buried-contact box (9254-9299, 16908-16953) that joins `eof_w16674`'s
two polys.

### Ambiguities (run 13)

10. **Is `cap16b` joined to `eof_w16674`?** (**yes, firm since run 18, 2026-12-28, with the controls that were missing: "Run 18", piece D;** `bc4` run 11, 2026-12-26: reads joined; last section of this file) On the box's rows (y 16925-16940) the clean shot has one edge line of about
   7 px between the rectangle's tan and the island's (red 160 at x 9246, 63 at x 9252, 190 at x 9258: `px.py row 16932`);
   above and below it the dark is 14 px and more (under 60 from x 9249 to x 9262 at y 16880). No field is seen between
   them, and two diffusions 5 px apart would be no layout. Read as joined, drawn `?D`. If not, the rectangle is an unconnected island. Either way it
   only loads the node.

## Run 14 (2026-12-26): R16 for what `trace/eof.txt` draws in the part's own strip (25 channels; two sizes corrected, no connection)

Re-read item R16 (a gate or channel in the open decided from `tools/classmap.py` or `tools/railprof.py`) had one
block left, `eof`, which is a closed prefix; its Queue row gives what `eof` drew to whoever holds the region's claim.
`tools/bc2_r16eof.py` sorts the 382 channels of `trace/eof.txt` by region (`larr` 140, `bc4` 63, `tr1` 55, `bc1` 41,
`bc3` 29, `bc2` 17, eleven more places with 37). This run read those in x 9000-11000, y 14050-16500:

| group | where | channels (`tools/tla_r16.py X0 Y0 X1 Y1 --file eof --channels`) |
|---|---|---|
| E: five units on the VSS rail x 10548-10598 and the VCC rail x 10722-10770 (`eof` runs 17, 60-69) | x 10490-10772, y 14598-16636 | rectangle `10460 14600 10760 16600`, channels 1-12: unit T (y 14598-14790: 5, 6, 8), the unit at y 15751-15880 (4, 11), at y 15876-16052 (2, 3, 9), at y 16228-16357 (1, 12), at y 16496-16636 (7, 10) |
| W1: the latch of `eof` run 107 under the rail x 9806-9862, and the inverter below it (run 115) | x 9690-9940, y 15950-16500 | rectangle `9400 16000 9960 16600`, channels 7-19 (1-6 are the second latch's, run 109: not read here) |

The numbers are the tool's on the trace as it is now (it numbers west to east, so the corrections below moved three: review round 21).

**Method.** `tools/tla_r16.py ... --file eof --all --layers metal,metal1,acid,acid1b` cuts every channel along and
across its gate: each boundary of the drawn channel against the nearest dark line of each shot, and the class of each
drawn run that lies in the open, in the two chip-2 shots (poly orange, diffusion redder than field).
`tools/wl_open.py 9400 16000 9960 16600` and `10460 14600 10760 16600` list open ground whose class is not what is
drawn. Every hit and every boundary 6 px or more off in two shots was then read with `tools/px.py`,
`tools/wl_edges.py` and a view at 3.3-4.6x in the chip-2 shots (`s_T.png`, `s_e15800t.png`, `s_e15955.png`,
`s_e16290.png`, `s_e16540.png`, `s_wA2.png`, `s_h1.png`, `s_h2.png`, `s_stackW.png`).

**Result: all 25 are channels as drawn** (poly crossing a diffusion that is seen on both flanks, with the diffusion's
two edge lines across the poly within 9 px of the drawn boundary in at least three shots). No gate is poly over
field, no drawn diffusion is field, and nothing undrawn was found in the two rectangles. Four shapes were resized in
`trace/eof.txt` (named fixes, geometry only, `connections identical` three ways each time: the first two in commit
9e5a26b1, before the review; the last two in d36ee721, from the review, round 21):

| what | was | is | evidence |
|---|---|---|---|
| the load plate of the unit at y 15876-16052 (east channel 9) | `P 10652,15925:10712,16019` | `P 10662,...` (its tab `P 10640,16007` to x 10668) | `px.py row 15934 / 15961 / 15990 10640 10672 2 metal,acid,metal1`: the plate's edge line (red 71-99) at x 10658-10661 in all three shots at all three heights, poly colour from x 10664, field (160/139/84) or the bare strip (170/135/91) at x 10640-10654. The load's channel is 50 long, not 60 |
| the upper stack of the latch (west channels 17, 18: gates y 16077-16095 and 16119-16137) | `D 9824,16053:9896,16155` | `D 9832,...` | the cuts along both rows: a line at x 9830-9831 in all four shots; in the clean shot the rows are channel-bright (235-238/166-174/117-120) only from x 9835, and `s_stackW.png` (4.6x, four shots) has pink field west of the line from y 16095 to y 16140. Both pull-downs are 64 wide, not 72 (R35(b) says the same of the master) |
| the latch's upper node west of the stack (no gate on it) | `D 9784,16145:9874,16187` | `D 9784,16150:9874,16179`, and the third pull-down's `D 9822,16180:...` drawn up to y 16172 so that it stays on the node | `px.py col 9800 16136 16192 3` and `col 9816 ... 2` (`metal`, `metal1`, `acid`, `acid1b`): edge lines at y 16148-16151 and y 16181-16184, diffusion colour (170/131/83; tan in the clean shot) only between y 16154 and y 16177 |
| the foot of the latch's lower stack, south of gate 2 | `D 9817,16295:9894,16407` | `D 9817,16295:9894,16415` | `px.py col 9878 16392 16424 2 metal,metal1,acid1b`: gate 2's poly to y 16396, its edge line y 16400-16404, diffusion (173/138/82) y 16408-16414, the foot's edge line y 16418-16422. The 8 px drawn south of the gate were 16 |

**Looked at and left as drawn** (each would have been a size only):

- The plates of the units at y 15751-15880 and y 16228-16357 run 16 px south of their blocks, as `eof`'s comment says:
  `px.py col 10700 15830 15870 2` and `col 10700 16306 16346 2` have the block's edge line (y 15846-15851, 16322-16330),
  then 4-6 px of poly colour, then the poly's end line (y 15860-15862, 16336-16340). The view alone reads as plate and
  block ending together.
- `wl_open.py`'s "D-on-field" at (10673-10678, 15789-15837) and (10674-10678, 16266-16314) is the 13 px of each block
  west of its plate, between two edge lines: too narrow for the tool to class (its limits); the block's west edge line
  is at x 10666 (`s_e15800t.png`, `s_e16290.png`).
- `tla_r16.py`'s "reads diff" at (10608-10616, 16561), east of the rail beside the gate row of the unit at y 16496-16636:
  `px.py col 10612 16536 16600 3` has no line south of the band's edge (y 16542-16546) and the ground fades from the
  band's red to field's colour by y 16578 (the halo of trap 40). Field.
- "D-not-drawn" at (10465-10511, 15733-15757), (9758-9782, 16085-16099) and (9916-9937, 16028-16064): plain ground with
  no outline, a little redder than the tool's limit beside a rail or a diffusion (`s_h1.png`, `s_h2.png`). The others
  of the two lists are slivers 3-9 px wide along an edge line.
- Edges 4-5 px off, inside the 3 px of an edge line's uncertainty and the rule that a shape is drawn to the inside of
  its lines: the lower stack's sides (`D 9817,...:9894,...`: lines at x 9818-9820 and x 9898-9899), the east edge of
  `D 10540,16526:10592,16636` (line at x 10588-10591), the load plates of the latch (`P 9702,...`: line at x 9695-9696).

**Not read in this run** (R16, `trace/eof.txt`, same strip and south of it): the second latch (`eof` run 109, x 9290-9691,
y 16378-16937; channels 1-6 of the west rectangle and those south of y 16600) and the rest of `bc4`'s strip (63 channels
by the tool's count, x 9413-10722, y 16293-18524). The plate corrected here was copied from the unit at y 16613-16790
("piece u16692's moved by dy -737"), and that one has the same fault: `px.py row 16672 10644 10670 2` and `row 16728` have the
edge line at x 10658-10661, so `P 10652,16662:10712,16756` wants x0 10662 (not changed here: outside this run's claim).

## Run 15 (2026-12-26): R16 for what `trace/eof.txt` draws south of y 16500, the west column (35 channels; eight sizes corrected and a poly neck drawn, no connection)

2026-12-26 05:42 +0000. The same re-read as run 14, on in `bc4`'s strip (claim extended to x 9000-11000, y 16300-18550).
Read in this run, every channel of `trace/eof.txt` west of x 9960:

| piece | where | channels (`tools/tla_r16.py X0 Y0 X1 Y1 --file eof --channels`) |
|---|---|---|
| W2: the second latch (`eof` run 109) with the inverters north and south of it (`u1`, `u2`, run 111) | x 9290-9691, y 16322-17030 | rectangle `9400 16300 9960 17020`, channels 1-15: the latch 1-5, 7, 9, 12-15; `u1` 6, 10; `u2` 8, 11 |
| W3: the latch under the E rail x 9806-9862 south of run 14's inverter (`eof` run 114, piece `lat4`): W2's latch mirrored, x' = 19332 - x, y' = y + 130 | x 9690-9990, y 16580-17070 | the same rectangle, channels 17-19, 21, 22, 26-31 (16, 20, 23-25 were run 14's) |
| W4: the column on the W rail y 17230-17535 with its two loads (`eof` runs 112, 115), and the three-input NOR `cudisp_drv_in` (run 117) | x 9370-9990, y 17220-17545 | rectangle `9400 17220 9960 17510`, channels 1-9 (the NOR's three pull-downs are 7, 8, 9) |

**Method**: run 14's. `tools/tla_r16.py ... --file eof --all --layers metal,metal1,acid,acid1b` on both rectangles and
`tools/wl_open.py` on both; every boundary 6 px or more off in two shots, every `<<<` and every group of `wl_open.py`
was then read with `tools/px.py` and in views of the chip-2 shots (and the clean shot) at 2-4.5x with `eof`'s, `bc2`'s
and `bc4`'s outlines (`r15_wA.png`, `r15_wB.png`, `r15_v1.png`, `r15_v2.png`, `r15_v3.png`, `r15_v6.png`, `r15_e7.png`,
`r15_e7e.png`, `r15_sw.png`, `r15_sw2.png`, `r15_sw_pocket.png`). Beyond the cuts, each diffusion drawn in a gap beside
a rail was profiled along its length (run 14's reviewer found what the cuts miss there).

**Result: all 35 are channels as drawn**: each gate is poly over a diffusion seen on both flanks, no boundary of a
channel is more than 9 px from a dark line in at least three shots, and nothing undrawn was found but what `eof`'s
notes already record (below). Five diffusions were resized in `trace/eof.txt` before the review (commit 985703b9, a named fix, geometry
only; none carries a gate where it changed), and three load plates and a poly neck from it (commit d56cb359):

| what | was | is | evidence |
|---|---|---|---|
| W2: the widening of the column west of the W rail beside gates D' and E' | `D 9433,16795:9460,16937` | `...:9460,16894` | `px.py col 9446 16838 16946 3 metal,metal1,acid,acid1b`: gate E' y 16856-16874, diffusion (176/132/83; red over green by 15 in the stripped shot) y 16883-16892, an edge line y 16895-16901, then field (160/140/80; stripped 142/146/72; clean shot khaki 155/146/90) to the poly row at y 16943. `px.py row 16918 9396 9470 3`: plain from x 9396 to x 9452, no line at x 9433. `wl_open.py`'s "D-on-field" (9439-9452, 16906-16931); `r15_e7.png` (4x). 40 px of field were drawn as diffusion |
| W3: the same widening at the mirror copy | `D 9872,16925:9899,17067` | `...:9899,17024` | `px.py col 9886 17004 17076 3`: gate E' to y 17007, diffusion y 17013-17022, edge line y 17025-17031, field y 17034-17043, then the line y 17046-17052 of `bc4`'s own diffusion (`D 9858,17052:9920,17068` in `trace/bc4.txt`, which stays joined to the column under the rail); `r15_e7e.png`: the field runs on east past x 9899 with no outline |
| W2, W3: the upper widening's south end | `D 9433,16533:9460,16663`, `D 9872,16663:9899,16793` | y1 `16655`, y1 `16785` | `px.py col 9446 16606 16668 3`: diffusion to y 16651, the arm's edge line y 16654-16660 (the arm `D 9412,16623:9460,16654` ends there); `px.py col 9886 16736 16798 3 ... acid1b`: tan to y 16781, line y 16787-16790. They ran 8 px past the line, to 4 px from gate C''s row |
| W3: the three load plates' west edge (from review round 22) | `P 9704,16627:9753,16693`, `P 9704,16717:9753,16801`, `P 9701,16825:9754,16895` | x0 `9697` in all three | `px.py row 16658`, `row 16772`, `row 16866 9684 9710 2 metal,metal1,acid1b`: the edge line (red 32-60) at x 9688-9694, poly colour from x 9698 (126/83/41, then 164/108/53) in both metal shots on all three rows. The loads' channels are 56 long, not 49 (the tracer had taken the line for one with the M rail's edge and left 7 px) |
| W4: the neck of the lower load's plate (from review round 22) | no poly north of `P 9567,17396:9605,17468` but the tab `?P 9552,17372:9585,17398` | `P 9589,17372:9601,17398` (firm) and `?P 9568,17372:9591,17398` from it into the box; the tie `?B 9548,17365:9588,17399` as it was (2026-12-26: both firm since `bc4` run 10, `P 9568,17372:9591,17398` and `B 9552,17363:9588,17392`) | `px.py col 9595 17352 17404 3`: poly (150-177/118-128/61-68; clean shot red-brown) from y 17373 down into the plate, its end line y 17364-17367, field north of it; `px.py row 17381 9540 9614 3`: the box's lines x 9558-9567 and x 9579-9588, its centre bare between them, poly x 9591-9597, its east line x 9600-9606, field from x 9609. The plate reaches its tie box from the east; whether it enters is as unresolved as before |
| W4: the part of the column in the gap west of the W rail | `D 9440,17355:9512,17520` | `D 9458,17355:9512,17520` (under the rail) and `D 9440,17355:9460,17506` (the gap) | `px.py col 9449 17340 17532 4 metal,acid`: diffusion y 17492-17504, edge line y 17508-17514, field from y 17516 (180/161/82; stripped green over red); `px.py row 17498` against `row 17515 9428 9470 3` |

`tools/sameconn.py d44a29a1` with every file, with `TRACE=eof` and with `TRACE=bc2`: `connections identical` each time
(the five diffusions, commit 985703b9), and the same against 00915c6f for the plates and the neck (commit d56cb359: Review,
round 22); full extraction 2,580 nets, 5,421 transistors, 0 errors, 0 warnings.

**Looked at and left as drawn**:

- Gate C' of both latches (rows y 16667-16681 and y 16797-16811, 14 long) is drawn about 4 px short on its south side:
  `px.py col 9480 16654 16698 2` and `col 9852 16784 16828 2 metal,metal1,acid1b` have the two edge lines at y 16662
  and 16689 (16793 and 16818), 27 apart, and the clean shot channel-bright y 16670-16684 (16800-16814). A length only
  (tracing guide, section 3: a row is not redrawn for its length).
- The load plates of W2 (channels 10, 11, 13-15 of the north rectangle): the tool's west edges 6-9 px off are the
  edge lines of the thin metal x 9545-9557 beside them; the plates' own lines are within 5 px (`along` and `across`
  cuts of `cache/scratch/bc2/r15_wn_full.txt`; `r15_v1.png`, `r15_v2.png`). (Corrected 2026-12-26 06:15 +0000: this
  line said the same of W3's plates, channels 17-19; they were 4-7 px narrow in the west and are in the table above.)
- The foot gate of the second latch (channel 12): north of its row the block is a strip only 10 px tall between the
  pad's line and the gate's (`px.py col 9582 16790 16904 3`: plain y 16832-16838, red over green by 37 and 13); south of
  it diffusion x 9572-9590 and field from x 9605 (`px.py row 16886 9548 9644 3`). As drawn.
- `wl_open.py`'s "D-not-drawn" groups ((9412-9438, 16313-16323), (9404-9441, 16428-16443), (9600-9615, 16443-16473),
  (9900-9927, 16557-16574), (9918-9932, 16622-16652), (9581-9606, 16879-16906), (9572-9614, 17330-17399)): plain
  ground with no outline, a little redder than the tool's limit in the stripped shot only (`px.py col 9425 16298 16340 3`
  and `row 16318 9396 9460 4`: the metal shot uniform at 165/135/82; the others on the views).
- In the NOR, `tla_r16.py`'s `<<<` on the second gate ("open CH 9894-9943 field") is its cut: row 17379 lies on the
  north edge line of the row y 17376-17399; down the right leg (`across`, col 9891) the poly is seen y 17330-17396. The
  "D-on-field" groups inside the big diffusion are the shoulders of edge lines (`wl_open.py 9700 17225 9960 17520 --map 4`)
  and the framed box (9914-9945, 17322-17365) in the pocket east of the right leg, which `notes/blocks/eof.md` has as
  Ambiguity 350(c), not drawn: the pocket has diffusion's colour for 8 px beside the leg (`px.py row 17344 9898 9954 2`:
  174/131/86 at x 9908, as the body west of the gates, `row 17344 9744 9806 4`), so the leg's channel has its second flank.
- The `<<<` at x 9389-9395 (north rectangle, channel 1) and at x 9964-9971 (south, channel 9) lie outside the
  rectangles, where the tool draws nothing.

**Not read in this run** (R16, `trace/eof.txt`): the east column of the strip, x 10460-10760, y 16600-18540 (22 channels:
`tools/tla_r16.py 10460 16600 10760 18540 --file eof --channels`). Its flags are in Not done.

## Run 16 (2026-12-26): R16 for what `trace/eof.txt` draws south of y 16600, the east column (22 channels; nine sizes corrected, no connection)

2026-12-26 06:36 +0000. The last part of the same re-read in the claim x 9000-11000, y 16300-18550: every channel of
`trace/eof.txt` on the VSS rail x 10548-10598 and the VCC rail x 10722-10770 south of run 14's units
(`tools/tla_r16.py 10460 16600 10760 18540 --file eof --channels`: 22; the numbers are the tool's on the trace as it
is now, and three changed with the first correction below).

| unit (`eof`'s piece) | where | channels |
|---|---|---|
| NOR `eof_w16692` (`u16692`, run 64) | y 16606-16794 | 3, 4 (on the strip x 10500-10529 west of the rail), 21 (load) |
| NOR `eof_w16889` (`u16864`, run 62) | y 16812-16950 | 5, 13 (the poly column on the rail's east edge), 19 (load) |
| NOR `eof_w16996` (`u16996`, run 63) | y 16936-17068 | 6, 7, 14 (east of the rail), 20 (load) |
| NOR `bc2_w14955` (runs 52, 55) | y 17054-17240 | 8, 9, 17 (load) |
| NOR `eof_w17345` (runs 51, 58) | y 17227-17445 | 10, 11, 18 (load) |
| inverter `h_eq_r1_n` (runs 51, 69: `ld566`) | y 17443-17580 | 1, 22 (load) |
| inverter `eof_w17734` (`u17690`, run 70) | y 17634-17760 | 12, 15 (load) |
| the inverter of `ck_out` (`inv16040`) | y 18360-18545 | 2, 16 (load) |

**Method**: runs 14 and 15's. The cuts of `tools/tla_r16.py ... --all --layers metal,metal1,acid,acid1b` and the groups
of `tools/wl_open.py 10460 16600 10760 18540`; every boundary 6 px or more off in two shots, every `<<<` and every group
read with `tools/px.py` and `tools/wl_edges.py`; views of the chip-2 shots at 2x of the whole column (`r15_eA.png` to
`r15_eD.png`) and at 4-5x, four shots, of the loads (`r16_ld17170.png`, `r16_ld17345.png`, `r16_u16864e.png`,
`r16_u17700.png`, `r15_e17500.png`; after the corrections `r16_f1.png`, `r16_f5.png`), with `eof`'s, `bc2`'s, `bc4`'s and
`cdp4`'s outlines. Beyond the cuts, each diffusion in the gaps beside the VSS rail was cut along its length
(`tools/wl_edges.py col 10514`, `col 10524 16600 17080`; `col 10533 17060 17600`; `col 10612`, `col 10626 16600 17120`;
`col 10619 17670 17765`; `col 10520`, `col 10535`, `col 10670 18350 18560`) and across (rows below).

**Result: all 22 are channels as drawn**: each gate is poly over a diffusion seen on both flanks, with the diffusion's
edge lines across the poly within 9 px of the drawn boundary in at least three shots, and nothing undrawn was found
(y 17760-18360 holds only the bottom bus's poly rows under the two rails: `r16_mid.png`, every package's outlines;
`tools/undrawn.py 10460 16600 10760 18545`: 2 %, all of it east of x 10710 under and beyond the VCC rail). Five shapes
were resized in `trace/eof.txt` before the review (commit c1c65e60, a named fix, geometry only) and four from it
(commit 3d5ac874, the last three rows):

| what | was | is | evidence |
|---|---|---|---|
| the load plate of `eof_w16692` (channel 21; run 14 had measured it) | `P 10652,16662:10712,16756` | `P 10662,...`, and its tab `P 10640,16744 x10660 w=20` to `x10670` | `px.py row 16672`, `row 16700`, `row 16728 10640 10672 2 metal,acid,metal1`: the plate's edge line (red 64-96) at x 10658-10661 in all three shots on all three rows, poly colour from x 10664, ground (160/138/83) at x 10640-10650. `px.py row 16744 10616 10672 2`: the tie box x 10620-10652, then poly without a line from x 10654 east into the plate (the tab). The load's channel is 50 long, not 60 |
| the column from the node to the tie box in the loads of `bc2_w14955` and `eof_w17345` (no gate on it) | `D 10613,17152:10636,17240`, `D 10613,17327:10636,17415` | x1 `10629` in both; their tabs `D 10630,17214:...`, `D 10630,17389:...` from x `10622` | `px.py row 17200 10602 10650 2` and `row 17375 10604 10650 2 metal,acid,metal1`: the column's lines at x 10611-10613 and x 10630-10632, diffusion between (164/105-129/80), field (142/133/80; stripped 132/145/86) at x 10636-10640, the plate's line at x 10644. `wl_edges.py row 17227` and `row 17402 10600 10700`: the tab is plain from x 10615 to the box's ring at x 10644. 7 px of the notch between column and plate were drawn as diffusion (`wl_open.py`'s "D-on-field" (10622-10632, 17188-17234) and (10622-10632, 17363-17407) are this and the column's own 17 px) |
| the strip west of the rail south of the notch | `D 10521,17263:10546,17425` | y0 `17269` | `wl_edges.py col 10533 17060 17600`: the notch's lines at y 17250 and y 17266 in both metal shots (17251 and 17265 in the stripped shot), field between (stripped 143/161/94), diffusion from y 17270 |
| the gate row of `eof_w16996`'s third pull-down (channel 14), from the end pad (10683,17035) west | `P 10683,17036 x10622 w=22`, `P 10683,17036 x10600 w=22` | y `17031` in both | `wl_edges.py col 10634 17000 17075`: the row's two edge lines at y 17017 and 17045 (metal), 17016 and 17044 (chip 1), 17018 and 17044 (stripped), poly between y 17021 and 17040; the same at `col 10608` and, in the stripped shot, `col 10656`. Drawn y 17025-17047 it lay 5 px south |
| the south end of `eof_w16996`'s load plate (from review round 23) | `P 10660,16936:10714,16990` | y1 `17001` | `wl_edges.py col 10704 16905 17025`: the strip's lines at y 16963 and 16992, poly colour y 16996-17000 (139/87/59; salmon 199/136/108 in the clean shot), the plate's end line at y 17004-17005 in the metal, stripped and clean shots; `col 10690 16960 17025 --layers acid1b,metal1`: pink field from y 17008 under the output metal, before the end pad (10683,17035). The plate ran 11 px further past its strip than drawn, as the plates of run 14's units do |
| two poly caps east of `ck_out`'s inverter (from review round 23) | `P 10613,18501:10708,18524` (the L's bar), `P 10621,18394:10708,18429` (the load plate) | x1 `10715` in both | `px.py row 18512` and `row 18412 10694 10724 2 metal,acid,metal1,acid1b`: the diffusion's edge line at x 10704-10706, poly (145/82/49, 146/99/58) at x 10708-10714, its end at x 10716-10718, the rail's metal from x 10722 |
| the box of the VCC contact (10740,18386) (from review round 23) | `D 10640,18360:10768,18394` only | `D 10730,18390:10768,18409` added | `wl_edges.py col 10746` and `col 10760 18340 18440`: tan in the clean shot to y 18409 (184/165/117), an edge line at y 18412 in both metal shots and y 18414 in the clean shot (the line at y 18398 is the contact's ring); `px.py row 18403 10706 10776 3`: tan x 10733-10766 under the rail, the plate's cap ending at x 10715 west of it. No poly over it |

`tools/sameconn.py 77bf8e6c` with every file, with `TRACE=eof` and with `TRACE=bc2`: `connections identical` each time
(the five, commit c1c65e60), and the same against 25fdcf83 for the four from the review (commit 3d5ac874: Review, round
23); full extraction 2,580 nets, 5,421 transistors, 0 errors, 0 warnings.

**Looked at and left as drawn**:

- The strip x 10500-10529 west of the rail (channels 3-7): its west line is at x 10494-10499 on every row cut
  (`wl_edges.py row 16630`, `16760`, `16915`, `16925 10480 10600`), so the tool's "P|CH 10500: -5/-6" is the line
  itself. Between the units, y 16774-16811, it is field (stripped 144/143/76) as drawn. `wl_open.py`'s "D-on-field"
  (10517-10528, 16897-16933) is diffusion: bright green in the clean shot (113-127/140-155/92-99), red over green by 23
  in the stripped shot on the row (`row 16915`: 154/131/81 from x 10501 to x 10529), no line between it and the strip.
- The strip x 10521-10546 west of the rail (channels 8-11, 1): `col 10533` has every row, node and notch where they
  are drawn; the west line is at x 10515-10519 on seven rows (`wl_edges.py row 17105`, `17170`, `17190`, `17275`,
  `17340`, `17410`, `17540 10480 10560`). "D-on-field" (10527-10538, 17145-17193) is `bc2_w14955`'s node: green in the
  clean shot (111/147/88), red over green by 13 on the row; the stripped shot turns greener within 15 px of the rail
  (the same at (10522-10538, 18489-18539): `wl_edges.py row 18510 10455 10610`, diffusion 157/138/90 between the lines
  x 10490 and x 10547 against field 147/152/92 west of it; clean shot 112/145/88).
- Rows drawn 14-16 long whose edge lines are 26-28 apart (channels 9-12: -6 north, +4 to +6 south): lengths only
  (tracing guide, section 3).
- The loads of `bc2_w14955` and `eof_w17345` (`r16_ld17170.png`, `r16_ld17345.png`, 5x, four shots): band, plate, tab
  and tie box as drawn but for the column above. "P-on-ground" (10662-10682, 17332-17356) is the middle of the plate
  over its strip: paler and yellower in the stripped shot there than over field (156/154/77), orange in both metal
  shots, the plate's outline unbroken round it.
- The load of `h_eq_r1_n`: "P-not-drawn" (10650-10677, 17488-17537) and "D-on-field" (10674-10679, 17481-17529) are
  the block's west line (x 10664-10668), 10 px of block (x 10672-10678) and the plate's line (x 10682-10686):
  `px.py row 17508 10640 10724 2`. As drawn, and as run 14's two units of this build. The band under and east of the
  tie box is 12 px tall (lines y 17478 and 17498; `px.py col 10658 17466 17510 2`: diffusion 162-182/107-125/84-97) and
  20 px west of it (`wl_edges.py col 10611 17465 17565`); under the box it is dim (80-115) with diffusion's hue
  (`px.py col 10644`, `col 10636`). Drawn 17 tall throughout. The reviewer (round 23) read the dim zone
  (10625-10650, 17481-17496) at 1 px: uniform, no field's hue in either chip-2 shot, the south edge line unbroken, and
  the same at the copy 1,215 px north (run 14's unit at y 16228-16357); whether it is 12 px of plain diffusion or the
  end of the plate's bar lying on the band inside the tie box (the box then reaching y 17496) is not decided. The
  drawing has the first; the net is the node either way (the tie is a buried contact), so nothing is marked.
- `eof_w16692`'s load: the strip under the plate has its lines at y 16685 and 16714 (`wl_edges.py col 10680 16650
  16770`; the tool's +5 to +7 is the line); the neck to the tie box is diffusion from the band to the box
  (`col 10637 16670 16775`) between lines at x 10627 and x 10647 (`px.py row 16718 10600 10664 2`), field west of it.
- `eof_w16889`'s node east of the rail: one diffusion with the band from the rail to x 10648 at y 16830; south of the
  band its west line is at x 10613-10620 and the poly column's cap lies west of that (`px.py row 16830`, `row 16856`,
  `row 16864 10592 10664 3`). As drawn.
- Chip 1's metal shot is dark over the strip at x 10510-10524, y 16955-17020 (the framed box of `eof`'s Ambiguity 219
  and the node), which is why the tool finds no line there for channels 6 and 7 in that shot; `wl_edges.py col 10508
  16925 17075 --layers metal1` has them (y 16937/16954 and 17025/17052).
- `wl_open.py`'s "D-not-drawn" groups ((10608-10633, 17260-17319), (10608-10638, 17558-17585), (10608-10622,
  17971-18020) and the slivers beside the thin metal x 10476-10492 and the rail): plain ground with no outline, redder
  than the tool's limit in the stripped shot only, within 15 px of a metal's ghost (trap 40; `r15_eB.png`,
  `r15_eC.png`, `r16_mid.png`). The `<<<` of channels 8 and 10 are two of them.

**R16 for `trace/eof.txt` is now read in the whole of x 9000-11000, y 14050-18550** (82 channels in runs 14-16).
`tools/bc2_r16eof.py` (its tiles now overlap by 440 px: with 80 px it dropped a channel wider than that on a tile's
edge) lists what is left elsewhere.

## Run 17 (2026-12-26): R11 for `trace/eof.txt`'s 17 contacts in the strip and in `bc4`'s, and for this file's ten (all as drawn; the M rail redrawn 6 px west)

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad). `tools/padjoin.py --file eof`
lists 45 contacts that one metal item covers and another only grazes; 17 lie in x 9000-11000, y 14050-18550 and were
read here (`eof` is a closed prefix; the others lie in other packages' regions). **All 17 are as drawn; nothing in any
trace file changed.** Fifteen are a thin metal ending in, or running through, a pad's metal square (the square and the
line are two items, which is why the tool lists them); two are rail contacts where two files' pieces of one rail overlap.

Method, the same at each pad. `tools/bc2_r11.py X,Y --clean` (new, this run) reads both metal shots and the clean shot
along four arms of 60 px into the pad's centre, with `tools/larr_r11.py`'s classes, and prints what lies between the
centre's bright spot and the first metal outside it: test (b). Read with it: a view at 4x in both metal shots with every
trace outlined (`TRACE=eof,bc2,bc4,trunks,cdp4,bc1,bc3 tools/t.sh bc2 view.py X Y 158 H --scale 4 --layers metal,metal1
--trace --nofill`), and test (a), `tools/t.sh bc2 follow.py X Y DIR` from the line's body toward the pad. What the
numbers mean here: **a pad's own line** shows only the ring between its body and the centre, 13-21 px without metal in
either chip (one dark run in chip 2; in chip 1 often two lines of 5-7 px with 2-4 px between), and the clean shot stays
protected (pink, tan, salmon) from the body to the hole; **a metal that passes or ends beside a pad** lies 30 px or
more from the centre, with the ring, then 4-12 px of ground (chip 2 about 135-165 / 115-150 / 65-85) or the pad's own
open poly row (orange, blue under 57), then that metal's edge line, and where there is room the clean shot is green
between. No arm of the fifteen pads falls between the two cases but one, (10048,16172) east, read at 1 px below.

The follower, at its default gap, ended on the pad's centre from the body of each line but three, where it lost a thin
metal before the pad ((10397,18427): at the corner 40 px north; (9912,16391): over the edges under the line;
(10048,16172): at the corner 36 px east); from (10096,16800) it ran through the tap pad (10094,16866) to the end pad
(10139,17690), and from (9228,16680) through the tap pad (9227,16735) and round the corner to (9509,17689). From no
pad's line did it run onto a metal that passes.

### Piece A: the end pad of `ck_out`'s ring, (10439,17238) (as drawn)

`trunks`' line arrives from the south on x 10432-10450: ring 19 px (chip 2) and 20 px (chip 1), the clean shot protected
to the hole. North of the pad no metal for 60 px in either chip, and the clean shot is green for 10 px at y 17193-17202
(`eof` run 55's reading: the track's next metal begins beyond the open poly row). West, the thin metal x 10390-10405
passes 35 px from the centre with 6 px of ground between (148/134/78; chip 1 139/127/74; clean shot green 8 px); east,
the metal x 10476-10492 the same (6-7 px of ground, green 9 px).

### Piece B: the two pads on x 10397, (10397,16692) and (10397,18427) (as drawn)

- **(10397,16692)**: its line arrives from the north on x 10391-10403, ring 21 and 19 px, clean shot protected to the
  hole. South: ground. West: a metal on x 10353-10365 passes 34 px off, 7 px of ground between in both chips (chip 1
  has a blot on that metal at y 16690; chip 2 shows it). East: the pad's poly row runs under `ck_out`'s thin metal
  x 10432-10445, which passes 34-38 px off over open poly (160/97/50; chip 1 147/80/36): no pad, no contact, as drawn.
- **(10397,18427)**: the line comes down x 10350-10362 (body 13 px between edge lines at x 10341-10347 and 10365-10368,
  `px.py row 18372 10320 10412 3`), turns east at y 18380-18392 (`px.py col 10380 18362 18410 3`) and south on x 10397
  into the pad: ring 19 and 21 px, clean shot protected. West: ground. South: `ck_out`'s ring metal y 18473 passes
  37 px off (ground 4 px in chip 2, green 10 px in the clean shot). East: the pad's row under `ck_out`'s ring metal
  x 10442, 34 px off over open poly (154/96/46; chip 1 143/74/41), no contact, as drawn.

### Piece C: the eight pads of the thin metals in x 9890-10150, y 15970-17710 (as drawn)

- **(9902,15988)**, the top pad of the thin metal x 9890-9906: the bright spot lies at (9896,15990) in both chips (in
  chip 1 it is dim: no sample passes the metal test); the line leaves south, 22-23 px to its body (15 and 13 px of them dark, the rest a dim shoulder),
  clean shot protected to the hole (arms read at x 9896). North and east: ground (36-39 px and 23 px, then the next metal's edge line). West: the pad's row under the E rail.
- **(9912,16391)**, the pad of gate 2: the line arrives on x 9890-9906, in the pad's west half (it covers 13 % of the
  contact). Along it the body is last bright at y 16365-16368 in both chips (176-183 / 139-147 / 79-93; chip 1
  158-176 / 158-161 / 80-98), then the pad's ring (`px.py col 9903 16320 16400 3 metal,metal1,acid1b`; the column
  passes west of the hole); the clean shot keeps protected colours on x 9903-9906 from y 16322 to the pad (pink and salmon, red
  49 or more over green down to y 16385: `px.py col 9905 16316 16400 3 acid1b`; the column x 9890, on the line's west
  edge, is tan with red only 2-22 over green at y 16322-16330 and 11-23 at y 16362-16372 and does not carry the claim:
  corrected from review round 24), and
  across the line at y 16366 the protected strip is x 9885-9912 with open ground from x 9915 (`px.py row 16366 9870
  9930 3`). East: the metal x 9955-9965 passes 40 px off, ground 12-13 px. South: ground.
  The weakest place of the batch is on this line, not at the pad (review round 24): at y 16312-16334 neither metal shot
  shows its body for 22 px (chip 1 dark, chip 2 ground-coloured), and it rests there on the clean shot (pink on
  x 9902-9910 beside green at x 9915) and on `eof`'s reading of its two edge lines (its comment in `trace/eof.txt`).
- **(9962,16128)**: the line leaves south on x 9958-9970, ring 17 and 19 px, clean shot protected. North: no metal for
  53 px (the pad (9960,16058) is another net's, its line arriving from the north; the clean shot is green for 19 px
  between the two pads). East: the metal x 10003-10015 passes 38 px off over the pad's own row (open poly 161/104/50).
- **(10048,16172)**: the line leaves east and turns south on x 10088-10102. This is the one arm with more than 21 px
  without metal (25 px in chip 2). At 1 px (`textmap.py 10040 16150 10092 16196 1`, `px.py row 16170|16180|16182 10058
  10078 1`): the hole's bright spot is at x 10044-10048, the ring x 10052-10062, then a sliver x 10063-10068, a second
  dark line x 10069-10073, and the body from x 10075. The second line is the east edge of the pad's poly box under the
  metal: the clean shot has the poly's outline at x 10068-10072 (95/39/48) with salmon west of it and pink east. The
  sliver is metal on the box between the ring and that edge: chip 1 has it metal-yellow at y 16178-16183 (179/166/83 at
  (10064,16182); chip 1's open poly is 132-146 / 59-80 / 43-45), chip 2 half-bright across the line's width, y 16165-
  16177 (172/137/84: blue 76-84, where open poly, which is what bare ground on the box would be, has blue under 57). So
  the line is the pad's own; the hole sits 3-4 px west of the box's centre, which is what leaves room for the sliver.
  North and south: the metal that comes down x 10040-10052 turns east at y 16130-16140, and the one from x 10003-10015
  turns east at y 16205-16227: each passes 36 px off. North the ground between is 4 px in chip 2 (140/127/74) and 2 px
  in chip 1, and the clean shot is green for 10 px; south 6-7 px (154/132/76; chip 1 136/125/64), green 8 px. West: the metal x 10003-10015, 32-37 px off over the pad's row (162/107/51; chip 1 153/83/43).
- **(10094,16475)**: the line arrives from the north on x 10088-10102, ring 19 px in both, clean shot protected. South:
  ground. West: the metal x 10044-10056 passes 33 px off over the pad's row (161/107/50; chip 1 158/87/47). East: the
  metal x 10126-10140, 34 px off, ground 4-6 px, green 10 px.
- **(10005,16258)**: the line leaves south on x 10001-10015, ring 19 and 17 px, clean shot protected. **North is trap 16's
  picture**: the metal that comes down x 10003-10015, on the pad's own x, turns east at y 16205-16227 and its south edge
  line lies 30 px from the pad's centre; between that edge line (6 px) and the ring (14 and 19 px) both chips have
  ground (142/126/76 over 5 px; chip 1 148/117/85 over 4 px) and the clean shot is green for 10 px (y 16233-16242).
  29 and 32 px without metal, against 17-19 px on the pad's own side: two metals, as drawn. East: that metal's leg on
  x 10040-10052, 36 px off, ground 4-7 px. West: the pad's row.
- **(10094,16866)**, a tap pad on the line `M 10008,16258 ... x10096 y17260`: metal on both sides, ring 18-21 px north
  and 15-17 px south, clean shot protected on both: the line runs through the pad, as drawn. West and east: the metals
  x 10044-10056 and x 10126-10140 pass 32-36 px off (west over the pad's row, east with 4-6 px of ground).
- **(10139,17690)**, that line's end pad: it arrives from the north, ring 18 px in chip 1 (chip 2 has a blot on the
  hole: no bright spot; ring 21 px from the centre given), clean shot protected. **West is trap 16's picture again**: the
  leg y 17685-17699 of the metal `M 9964,16128 ... x10095 y17692 x9813` lies on this pad's poly row and ends at its
  corner, x 10089-10102; between the corner and the ring both chips have open poly for 8 and 12 px (150/103/44; chip 1
  148/81/46), 39 and 32 px without metal: two metals, as drawn (run 108's "no contact, trap 13"). South: a metal on
  y 17725-17740 passes 37-41 px off, ground 7 px, green 9 px. East: the metal x 10162-10178, ground 5-6 px.

### Piece D: the four pads of the line to the bus and of the bus rows y 14697 (as drawn)

- **(9509,17689)**, the end pad of `M 9509,17693 x9228 y15828 x9098 y14743 x8597`: the line arrives from the west on
  y 17686-17700, ring 13 and 19 px, clean shot protected. North: a metal on y 17647-17660 turns south at x 9545-9558;
  it passes 30 px off, ground 5 px (144/126/74; chip 1 130/125/65 over 3 px), green 10 px in the clean shot. East: its
  leg x 9545-9558 lies over the pad's row, 37 px off, open poly between (164/116/53; chip 1 149/80/43).
- **(9227,16735)**, a tap pad on that line: metal on both sides, ring 17-19 px north and 18 px south, clean shot
  protected: the line runs through, as drawn. West: a metal passes 30 px off, ground 7-8 px, green 9 px. East: the metal
  x 9262-9278 over the pad's row, 35-40 px off.
- **(9094,14697)**, the east end pad of `M 8641,14700 x9094`: the line arrives from the west, ring 15 px in both, clean
  shot protected. North: a metal on y 14645-14660 turns south at x 9130-9145; its edge line is y 14662-14668 and
  between it and the ring the clean shot is green for 8 px (y 14672-14679: 112-123 / 133-161 / 90; `px.py col 9094
  14656 14692 2`), the metal shots dim (chip 2 133-135 / 113-120 / 70): 33-35 px without metal. South: the bus line
  y 14736-14750 (this run's piece D line, turning south at x 9092-9105) passes 35-46 px off, ground 7-8 px, green 8 px:
  another net, as `eof`'s comment says. East: the pad's row.
- **(10135,14695)**: the line leaves east on y 14694-14706 and turns south at x 10217-10230. Ring 6-7 px, a sliver
  (chip 2 bright for 2 px; chip 1 142/130/52 over 4 px), a second line of 5-7 px, the body: 11 px without metal in chip
  2 and 25 px in chip 1, the same build as (10048,16172)'s east side. The clean shot is protected from the body to the
  hole but for 3 px of dark at the second line. North and west: no metal (the row). South: the bus line y 14736-14750,
  36-39 px off, ground 8-9 px, green 9 px.

### Piece E: the two rail contacts (as drawn)

- **(9664,16083)**, the slot contact of the VCC rail x 9642-9698 (the M rail): the three items are one rail drawn by two
  files (`bc2`'s pieces y 15980-16080 and y 16080-16160, `eof`'s y 16030-16300). Down the rail's body the metal is
  unbroken from y 15985 to 16300: `tools/larr_r11.py 9678,15985 9678,16300` has chip 1 as metal but for three edge bars
  of 9, 12 and 10 px (chip 2 has dim and orange stretches of up to 23 px on that column, blots: chip 1 is metal there);
  rows across the rail at y 16000, 16145, 16160 and 16280 are bright from x 9644 to 9684 in chip 1, and in chip 2 but
  where a contact's ring lies (`px.py row Y 9632 9708 4`).
  No cut at either piece boundary.
  **Geometry, from review round 24: the rail was drawn about 6 px east of its metal.** Its body is x 9638-9684 between
  edge lines at x 9633-9636 and x 9686-9690, with ground from x 9692, on every row read from y 14900 to 16290
  (`px.py row Y 9626 9704 2 metal,metal1` at y 14900, 15340, 15500, 15700, 15850, 16000, 16145, 16290; the rows between
  cross contacts and boxes). Redrawn x 9636-9690 where it was x 9642-9698: this file's five pieces y 14750-16160 and
  `eof`'s piece y 16030-16300. Nothing touched the 8 px taken off its east side; connections the same (Review, round 24).
  Not redrawn: the piece y 17540-18520 (drawn x 9642-9694; not measured here) and the VCC lands under the rail.
- **(9853,17256)**, on the E rail (vss): `bc4`'s piece is x 9810-9858 to y 17265 and `eof`'s x 9830-9884 from y 17225.
  It is one metal with a step: north of y 17222 the body is x 9814-9870, south of it x 9834-9878 (`px.py row 17205|
  17226|17236 9798 9894 4`); down x 9848 it is dark for about 9 px at y 17213-17222 (the ring of `bc4`'s contact above),
  bright y 17224-17236 and protected in the clean shot throughout (`px.py col 9848 17212 17244 3`). At y 17236 the
  clean shot is open at x 9814-9824: `bc4`'s piece overdraws x 9810-9830 south of the step by 40 px (in `notes/blocks/
  bc4.md` already, "geometry only"; not changed here: it is `bc4`'s file and joins nothing else).

### Batch 2: the ten contacts `tools/padjoin.py --file bc2` lists (all as drawn)

The same method ("Run 17" above): `tools/bc2_r11.py X,Y --clean`, views at 4x in both metal shots (3x in three shots
for the rails), `px.py` and `textmap.py` where an arm did not read at once. Six are the pads of latch units a and b
where a thin metal of `trace/eof.txt` arrives or this file's metal goes on; four are places where two pieces of one
rail meet at a contact. **All ten are as drawn; nothing changed.**

#### Piece F: latch unit a's five pads and unit b's lower pad

- **(10395,14912)**, the data pad (`rc_l3`): `eof`'s thin metal `M 10397,14569 y14906` arrives from the north on
  x 10390-10404, 21-22 px to its body, clean shot protected to the hole (chip 2 has a blot on the hole: no bright spot;
  chip 1 has it at (10390,14912)). South: ground. West: `eof`'s metal x 10348-10362 passes 31-36 px off, ground 7 px in
  both chips (141/129/74; chip 1 135/124/77), clean shot green 4 px. East: the pad's row under the thin metal x 10434-
  10448, 37-42 px off over open poly (145/97/50; chip 1 151/89/44).
- **(10441,14955)**, the upper enable pad (`bc2_w14955`): metal on both sides, as drawn (`eof`'s `M 10441,14738 y14946`
  from the north, this file's `M 10441,14940 y15188` on south). North, the line crosses the data row first: down
  x 10441 both chips are bright at y 14906-14918 (on the row), dark at y 14922-14926 (the row's south edge), bright
  again at y 14928-14936 (chip 1 189-220 / 117-204; chip 2 dimmer, 160-174 / 125-131), then 12 px of ring; the clean
  shot is pink or salmon on every sample (`px.py col 10441 14896 14956 2 metal,metal1,acid1b`). That is why chip 2's
  arm counts 32 px without metal where chip 1 has 19. South: ring 17 px in chip 2, then the body; chip 1 has an orange
  stretch of 5 px in the body beyond the ring (151/83/20) where chip 2 is metal: clean shot protected. West: ground.
  East: the pad's row.
- **(10395,15000)**, the output pad (`bc2_w15000`): `eof`'s `M 10355,14654 y15000 x10392` comes down x 10348-10362 and
  its foot arrives from the west: 21 and 16 px to the body, clean shot protected. The foot's body is y 14995-15010
  between edge lines at y 14990-14993 and y 15012-15014 (`px.py col 10372 14982 15020 2`); `eof` drew it on y 15000
  and it is now on y 15003 (review round 25; geometry only). North and south:
  ground for 35-39 px. East: the pad's row under the enable metal x 10430-10452, 34-42 px off over open poly
  (145/97/46; chip 1 147/83/45).
- **(10395,15087)**, the clear pad (`rst_a`): `eof`'s `M ... x10396 y15083` arrives from the south (body x 10390-10404
  between edge lines, `px.py row 15140 10372 10416 2`): ring 18 and 17 px, clean shot protected. North and west:
  ground. East: the pad's row under the enable metal, 37-41 px off (open poly 147/100/48, then 5 px of ground).
- **(10441,15172)**, the lower enable pad: metal on both sides, ring 18-19 px north and 22 and 18 px south, the bodies
  M40 and M36 beyond: the enable metal runs through the pad and on south to its corner at y 15392, as drawn. West:
  `eof`'s metal x 10390-10404 passes 31 px off, ground 6 px in both chips (145/136/79; chip 1 138/126/73), green 7 px.
- **(10441,15650)**, unit b's lower pad on the metal x 10431-10451 (`eof_w16040`): metal on both sides. South, `eof`'s
  `M 10441,15660 y15788`: ring 16 and 19 px, then the body. North, this file's `M 10441,15418 y15665`: from the pad
  (10441,15432) the body is unbroken for 90 px, then crosses two poly rows of the unit, the clear row y 15555-15573 and
  the node row y 15599-15617 (four edge bars of 7-13 px, body between them; "four rows" here before review round 25);
  the last bar is y 15616-15623, then 6 px of body at y 15624-15630 (chip 2 160-200, chip 1 176-190 in red;
  `textmap.py 10424 15606 10460 15652 1 --acid`), then the ring. **The clean shot does not show this**: it has a dark
  ring-shaped blot at (10430-10455, 15610-15635) with neutral and green inside, 20 px without protected colour on the
  metal's centre line. Chip 2's stripped shot has the metal's ghost (red over green by 18-30) on x 10428-10444 through
  those rows with greener ground on both sides, and both metal shots have the body: a blot on chip 1's clean shot
  (trap 15 (ii)), not a break. West: a metal passes 30-34 px off, ground 6-7 px, green 9 px.
  (The pad (10441,15432) at the metal's north end is not on the tool's list; read with it: the west-going leg
  y 15386-15398 of unit a's enable metal lies 33-34 px north of its centre, ground 4 px in chip 2, clean shot green
  7 px: two metals, as this file's comment says.)

#### Piece G: four rail contacts where two pieces of one rail meet

- **(10558,15258)**, VSS rail x 10540-10596, pieces y 14790-15270 and y 15270-15746. One metal: its west edge line is
  unbroken at x 10538-10546 on every row from y 15252 to 15294 in both metal shots (no ground level on it), chip 1 is
  metal-bright (208-230) on x 10566-10580 down to y 15272, and both are bright again from y 15288
  (`textmap.py 10532 15252 10604 15296 2 --acid`). The dark band y 15276-15284 between runs on past both edges of the
  rail (west of x 10538 and east of x 10590 the ground is dark on the same rows): it is beneath the rail, the south
  edge of the contact's box and the outline of copy b's top row. The clean shot is greenish on y 15271-15275 across
  x 10548-10588 (122/135/82): field under a wide rail, between the box and the row (trap 18's colour; the same rail
  colour as on plain field 15 px above the E rail's contact, below).
- **(10558,15731)**, the same rail, this file's piece to y 15746 and `eof`'s `M 10573,15740 y15850`: one metal
  (`px.py row 15745 10532 10604 4`: bright on x 10572-10584 in both chips, 189-210 and 193-237; the clean shot tan
  across x 10548-10584; view at 3x in three shots: the body runs on below the box in both chips).
- **(9842,15311)**, E rail x 9808-9864 (vss), pieces y 14560-15300 and y 15300-15830: one metal. Rows y 15285, 15300
  and 15330 (`px.py row Y 9792 9880 4`): bright on x 9816-9856 above the contact; on the contact's rows the rail's
  west flank x 9812-9820 stays bright in both chips (207/183/86; 219/185/111) beside the ring; bright x 9816-9836 below.
  (At y 15285 the clean shot is green under the rail's body, 96-137 / 128-165 / 72-86: field under a wide rail.)
- **(9843,15838)**, the same rail, pieces y 15300-15830 and y 15830-15950: one metal (`px.py row 15830 9800 9872 4`:
  bright at x 9812-9820 and x 9836-9848 in both chips on the boundary's row; view at 3x).

## Run 18 (2026-12-28): R12 for the part: 18 of the 20 `?` items read at their own places and drawn firm, two kept `?` as an assumption (no connection changed)

Matt Godbolt's checkout (an agent started by the owner's session for this one run), Claude Fable 5.2, 2026-12-28 16:25 +0000.
Re-read item R12 (every `?` item: the nets it joins, and the join read in a second shot or recorded as an assumption),
with R35 and R41 for the same shapes. Four pieces, one batch: **A** the three ties of the pair under the W rail (nine
items, Ambiguities 12, 14, 15); **B** the four `?M` of `bc2_e15343`'s thin metal (Ambiguity 17, AMB-065); **C** the two
load ties of the latch that `trace/eof.txt` draws east of the M rail (six items); **D** `cap16b`'s join (Ambiguity 10 of
run 13). No transistor, no net and no size changed: `tools/t.sh bc2 sameconn.py 18e5a107` and `.venv/bin/python
tools/sameconn.py 18e5a107` both end `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings), and
the sorted list of every transistor's place, W/L and gate (`tools/netlist.py`) is the same before and after. Numbers
in `cache/scratch/bc2/survey.md`; views in `cache/scratch/bc2/r18/` (`mo_top_m`, `mo_top_c`, `mo_bot_m`, `mo_bot_c`:
this pair, `bc4`'s and `tl1`'s master side by side at 4x in chip 2's metal shot and the clean shot; overlays `ov_a1`,
`ov_a2`, `ov_c`). No new tool: every command below is a shared tool's, run as `tools/t.sh bc2 ...`.

### What it establishes

- **The pair under the W rail is `tl1`'s pair of cells (`tl1_ua` + `tl1_ub`), not mirrored, at `tl1`'s master +
  (6857,11495)**, with `bc2_e15343`'s thin metal where `tl1` has its thin metal W; `bc4`'s second latch is the same
  pair 607-608 px south under the same metal (`bc4` run 6: `findcell.py` 0.94 between the two). The latch `eof` draws
  east of the M rail (x 9684-9940, y 15975-16420; its third) is the pair mirrored, **in the open**: x = 12472 - (master
  x), y = (master y) + 11625, which is `bc4`'s fourth latch 606-608 px north. So each of the five boxes has firm copies
  of its own build read by the same command: `tl1`'s three and `bc4`'s second latch under a thin metal (A), `tl3`'s
  latches A and B and `bc4`'s fourth latch in the open (C).
- **Traced, firm** (was `?`; each reads as its firm copies do, numbers below):
  - Ambiguity 12, the upper load's tie: `B 9538,15992:9564,16020`, the finger `D 9541,15996:9561,16024`, the top band's
    tab `P 9541,15990:9561,16014`. `bc2_w16035`'s load is tied to `bc2_w16035`.
  - Ambiguity 14, the inverter's tie and exit: `B 9548,15848:9568,15868`, the finger `D 9553,15862:9567,15900`, the
    row's end `P 9538,15850:9556,15866` and the stem's tab `P 9562,15850:9582,15866`. `bc2_w15915`'s load is tied, and
    the row carries it to the pad (9420,15862).
  - Ambiguity 15, the lower load's tie: redrawn to `tl1_ub`'s geometry as `bc4` run 6 drew its copy: `B
    9530,16115:9562,16135` (to its ring), the tab `P 9532,16100:9544,16133` of gate C's row on the box's west part and
    the block's tip widened west into the box, `D 9536,16119:9557,16132`. It was a tab 26 px wide (`?P
    9534,16100:9560,16136`) under `?B 9532,16114:9562,16141`. `bc2_p16067`'s pull-up is its load.
  - `eof`'s third latch: the upper tie `B 9768,16125:9794,16160` with the tab `P 9774,16119:9790,16147` of the plate's
    top bar and the ground `D 9774,16135:9790,16156`, one with the load strip (`eof_w16477`'s load is tied to it); the
    lower tie's tab `P 9780,16231:9796,16263` and its corner `P 9791,16259:9803,16272`. Both redrawn to
    their frames, as `bc4` run 7 drew T8 and T10 (they were 3-8 px off and the lower tab 18 px wide to y 16273).
  - **Kept uncertain, as an assumption** (after review round 26; "The rule for dropping a `?`" below): the lower
    tie's box and ground, `?B 9772,16241:9802,16273` and `?D 9770,16251:9795,16263`, taken as one with the block
    (`eof_w16303`'s load tied to it), which fits the build and every copy.
  - `bc2_e15343`'s thin metal: the four `?M` are `M`. It is one metal from the decode to its end pad (9554,17518)
    (`bc4` run 12 has the rest), with no pad and no contact on the way. **Geometry**: the "narrow stretch" (y
    16186-16246, drawn x 9545-9553) is full width, x 9547-9559 as drawn now: both edge lines stand at x 9542 and x 9564
    on 49 of 49 rows in chip 2 and 47 in chip 1 (`eof_edgepair.py 9543 9564 16184 16232`), the clean shot has neither
    line there (0 of 49), and the dark lengthwise line inside the body at x 9552-9554 is the block's west edge under
    the metal (trap 19).
  - `cap16b` is joined to `eof_w16674`'s tab: `D 9245,16922:9262,16942`.
- **Equations** (`tools/unsure.py --equations`): `bc2_w16035` = NOT(`bc2_p16067` OR (`bc2_w15739` AND `eof_w16040`)),
  `bc2_p16067` = NOT((`bc2_w15915` AND `eof_w16040`) OR `bc2_w16035` OR `lc2_w8907`) and `bc2_w15915` = NOT `bc2_w15739`
  are FIRM (each was DEPENDS with no reading without the uncertain items), and `eof_w17427` = NOR(`bc2_e15343`,
  `eof_w17290`) is FIRM (was INPUT?: the `?M`). `eof_w16303` = NOT((`eof_w15988` AND `eof_w16040`) OR `eof_w16477` OR
  `lc2_w8907`) and `eof_w16477` = NOT((`bc2_e15864` AND `eof_w16040`) OR `eof_w16303`) stay DEPENDS, on the lower
  tie's two items alone. Whole trace: 1,500 of 1,648 firm, 46 INPUT?, 102 DEPENDS, 360 uncertain items (was 1,496, 47,
  105, 378). No `?` item is left in `trace/bc2.txt`; of `trace/eof.txt`'s in x 9000-11000, y 14050-16300 those two.

### Piece A: how the three ties under the thin metal were read

By `bc4` run 6's commands at this pair (`--at 6857,11495`) and at the firm copies; red of chip 1's clean shot unless
three numbers are given.

**The upper tie (Ambiguity 12)**: `bc4_flank.py v 4508 4532 2688 2696 2670 2677 2706 2711 --at 6857,11495`. Under the
box the strip's top line is a saddle, lowest 135 at y 16017, where the same line reads 26 west of the box and 61 east
of it. `tl1`'s three firm copies (`--at 0,0`, `0,-608`, `0,1345`): 144 against 33-38 and 54-57; 136 against 30-34 and
52-54; 127 against 35-40 and 54-59; `bc4`'s (`--at 6857,12103`): 122 against 38 and 58. The flanks overstate it (the
west one lies outside the metal's protected strip), so the control is a certain diffusion edge under the same metal
on the box's own columns: 87 (`px.py col 9549 15888 15902 2 acid1b`, the node's top edge at y 15892) and 90 (`px.py col
9549 16043 16057 2 acid1b`, the strip's bottom edge at y 16051). The saddle stands 45 above an edge and keeps the
interior's tint; 7-8 px leave no room for field between two outlines. Chip 2's stripped shot is dark over the whole
box and shows no saddle (28 against 40 and 37), as at `bc4`'s copy.

**The lower tie (Ambiguity 15)**: `bc4_flank.py h 2674 2708 4624 4630 0 0 4652 4660 --at 6857,11495`; `px.py col 9536
16095 16152 3 all`; `px.py row 16121 9518 9566 3 all`; `tl5_mat.py acid1b r 9523 9571 2 16103 16149 2`.

- The tab, down x 9536 in the open west of the thin metal: the row's poly to y 16104 (chip 2's metal shot 150/99/55,
  orange), dark y 16107-16116, poly on bare silicon y 16119-16128 (70-138/63-93/39-67, less orange; chip 1 52-91/44-94;
  chip 2's stripped shot 59-116/51-78), dark y 16131-16137, plain ground from y 16143 (160/149/79). Two dark bands with
  a plain centre: a poly ending in a buried-contact box (trap 24); nothing goes on south. `bc4`'s and `tl1`'s read so.
- Along the centre rows the clean shot has the interior at 189 (x 9541; 188/161/120, a box's interior, not poly over
  field), a saddle of 105 (x 9549), the strip at 193 (x 9554-9555) and a second saddle of 126 (x 9561). `tl1`'s master:
  196, 113, 182, 133; its copy 1,345 px south: 211, 127, 189, 137; `bc4`'s: 186, 109, 197, 133. An outline of this unit
  reads 46-57 (the box's west outline at x 9531-9535; the line south of the box at x 9536), and the block's own west
  edge under the metal 25 px south of the box reads 79 (x 9547, the tool's south flank) against the saddle's 105.

**The inverter's tie and exit (Ambiguity 14)**: `bc4_flank.py h 2676 2726 4358 4366 0 0 0 0 --at 6857,11495`; `px.py col
9561 15835 15905 3 acid1b,acid,metal`; `tl5_mat.py acid1b r 9529 9605 2 15837 15905 2`, and `rg`.

- Down the box's centre (x 9561) the clean shot is pink field north of the box (188/123/118, blue equal to green), the
  top band at y 15844-15850, and tan on the rows where the poly row lies (y 15853-15862: 200/153/130, 186/171/130,
  167/172/126): poly on the end of a diffusion with no diffusion north of it. South of it the finger runs to the node
  between lines at x 9551-9553 and x 9569-9571 with two saddles across it (137-149 at y 15865-15868, 147-159 at y
  15877-15880).
- Along the row (mean of y 15853-15861) from the west: the row's end 178 (x 9541), a dip 115 (x 9544), a bump 154 (x
  9547), the box's west line 71 (x 9552), the interior 190 (x 9560-9562), the east outline 56 (x 9571). `tl1`'s three:
  181, 117, 155, 70, 194, 70; 204, 121, 176, 81, 197, 53; 236, 111, 164, 65, 194, 51; `bc4`'s: 197, 121, 162, 76, 188, 49.
- The west side: red over green by 46 falling to 8 from x 9541 to x 9553 on rows y 15853-15859, nowhere green and
  nowhere blue equal to green: no ground between the row's end and the box.
- The east side: on the box's rows the band x 9569-9573 has the interior's tint (red minus green +27 to -13 where the
  interior's lower rows read -2 to -8), where the north flank at the same x is field (green over red by 23-34 at y
  15837-15839); and red poly begins at x 9575 on the box's rows (red over green by 30-45) against x 9583 on the
  finger's rows y 15885-15895, where x 9575-9579 is green field (-16 to -33): the stem's tab reaches the box.
- **The interior's lower rows (y 15860-15864) are neutral, not tan** (red minus green -2 to -10), and
  `eof_greenw.py 9543 9565 15830 16375` lists them (49 px, lowest -13 on an outline pixel 82/95/80). It is not a
  contact's hole: `tl1`'s master and its copy 608 px north have the same neutral band on the same rows of the same
  box (`bc4_cmp.py acid1b rg 2694 2714 2 4354 4376 2 --at 0,0 --at 0,-608 --at 0,1345 --at 6857,12103 --at 6857,11495`:
  -3 to -17 at the master's east half, -3 to -11 at the copy north), and the end pad's hole is one patch of 110 px,
  149/178/103, green over red by 29 with green 75 over blue (`eof_greenw.py 9543 9565 17494 17540`).
- Chip 2's stripped shot has its bright patch at x 9556-9559 and 14 px of dark east of it (x 9563-9576): nearer
  `tl1`'s (10-12 px) than `bc4`'s copy (17 px), and like there neither for nor against the stem's tab.

### Piece B: how the four `?M` were read

By `bc4` run 12's method (tracing guide, trap 27's last paragraph) with `tools/bc4_r12_m.py --at bc2`, which reads
this pair's four stretches, the copies of `bc4`'s B to E: **B'** y 15839-15883 (the inverter's box, as wide as the
metal), **C'** y 15990-16032 (the upper tie box), **D'** y 16101-16141 (the lower tie box), **E'** y 16227-16273 (no
box: the block lengthwise under the metal's east half and the row y 16243-16262).

- **The metal's lines on plain stretches** (`eof_edgepair.py 9543 9564 Y0 Y1 --brief` at y 15800-15836, 15900-15940,
  15962-15986, 16040-16086, 16290-16360): west x 9542-9543, east x 9564-9565, 21-23 px apart, both on 35-71 of 37-71
  rows in each chip.
- **Across the stretches** (`bc4_r12_m.py --at bc2`: rows with both lines / west only / east only / neither, window 3
  px) and the same test on the clean shot (`--layers acid1b`), where there is no metal:

| | rows | chip 2 | chip 1 | clean shot at the same x |
|---|---|---|---|---|
| B' | 53 | 50 / 1 / 0 / 2 | 15 / 33 / 2 / 3 | west (x 9544-9545) on 23 rows, y 15844-15866; east on 2 |
| C' | 51 | 40 / 3 / 7 / 1 | 37 / 2 / 7 / 5 | west (x 9540) on 17 rows, y 15998-16014; east (x 9564) on 18, y 15994-15998 and 16016-16028 |
| D' | 49 | 43 / 0 / 6 / 0 | 41 / 0 / 4 / 4 | west on 4 rows (x 9546, y 16137-16140), none elsewhere |
| E' | 55 | 54 / 1 / 0 / 0 | 45 / 8 / 2 / 0 | none on 55 rows |

  The pair moved sideways (`--brief --shifts="-8,-5,5,8"`): chip 2 has both lines on 0-24 rows (24 at B' moved +5 and
  21 at C' moved -5: the boxes' own lines) where the metal's own places have 40-54.
- **Rows with a line of the metal's own** (`bc4_r12_m.py --own --at bc2 --xw 9543 --xe 9564 --win 1 --d 20`; in
  brackets the longest run without one): chip 2 26 of 53 (10), 32 of 51 (9), 38 of 49 (10), 49 of 55 (4); chip 1 19
  (21), 29 (13), 37 (10), 45 (8); either 32 (10), 37 (9), 41 (7), 51 (4). The figures move with the window (`bc4`'s
  review round 13) and are read beside the row strings:
  - **D' and E'**: the clean shot has no line at the metal's places, so the lines of both metal shots there are the
    metal's own; the runs without one are the rows that are dark right across (D': y 16109-16118 in chip 2, the box's
    north band under the row's south edge, 7 rows in either chip; E': 4 rows, the row's north edge).
  - **B' is the case of trap 27 (b)** (the box is as wide as the metal), and its ten rows y 15856-15865 are lines found
    and set aside by the tool because the uncovered copy has one within its window. At 1 px they are the metal's
    (`bc4_patch.py row metal 9534 9574 15852 15857`, and `... 15858 15865`): chip 2 has a minimum of 61-72 at x
    9541-9543, a ridge of 110-128 at x 9546, then the box's own west line (46-73 at x 9551-9552); the uncovered copy,
    mirrored (`bc4_patch.py row metal 9755 9795 16590 16595`, `... 16596 16603`; x' = 19329 - x), is flat (154-167) as
    far as x' 9788 and has its one minimum (38-43) at x' 9777-9778, which is x 9551-9552 here. Chip 1 the same (ours:
    73-95 at x 9543, ridge 127-164 at x 9548, 50-71 at x 9553; uncovered: flat 120-146, one minimum 30-39). So the line
    at x 9542 on the box's rows is not the box's. The east line there is the box's own. Left without any line in
    either chip: y 15847-15849, 15868-15872 and 15878-15880 (the box's two outlines and the finger's saddle).
  - **C' is `bc4`'s C**: on the box's 21 centre rows (y 15998-16018) chip 2's lines stand at the box's own places
    (`eof_edgepair.py 9543 9564 15998 16018 --win 1 --brief --shifts="-3,-2,-1,1,2,3"`: both lines on 0 rows at the
    metal's place, 13 with the pair moved -2 px, 8 at -3; the clean shot's own pair at -4 px on 15 rows), so **chip 2
    does not show the metal there**. Chip 1 has the pair at the metal's place on 7 rows and with the pair moved -1 px
    on 11 (9 at -2, 3 at +1, 0 at +2 and +3; west only 1, east only 9, neither 4): weaker than at `bc4`'s copy (14 of
    21). What shows chip 1's metal over the box is the clean shot's protected centre (`px.py pt 9550,16011
    metal1,metal,acid1b,acid1 --r 2`: 182/171/130; the covered copies 179-198/171-174/126-142, the three uncovered ones
    79-95/73-95/60-75: `bc4` run 12). The metal's lines reach the box's outline at both ends in both chips (the table).
- **The clean shot under the body** (`bc4_patch.py mean acid1b` at x 9548-9558 on each stretch's centre rows): 124/105/74,
  141/117/107, 163/136/100, 141/105/77: the "ours" and "covered" columns of `bc4` run 12's table, not the uncovered
  one (49-70 / 33-45 at B and C, 69-82 / 45-52 at E).
- **No pad.** The two lines stand 25 px or more apart on no row of C', D', E' in either chip and on 20 rows of B' in
  chip 2, where the east line found is the box's own (x 9567-9568; median spacing 24 there against 22); the mosaics
  show no square ring and no widening, and the same picture bar for bar at `bc4`'s copy and `tl1`'s master.
- **No contact.** `eof_greenw.py 9543 9565 15830 16375`: slivers of 16-25 px on outline pixels and the neutral band
  of the inverter's box (piece A), nothing like the end pad's hole. Under the body the clean shot is red over green
  by 14-33 at every stretch, green over red by 8 in the pad's hole (`bc4_patch.py mean acid1b,acid1,acid
  9549,9557,15854,15862 9549,9557,16004,16012 9549,9557,16120,16128 9549,9557,16246,16256 9549,9557,17514,17522`).
- Chip 1's fringed stripped shot (`bc4_r12_m.py --at bc2 --xw 9540 --xe 9569 --layers acid1 --brief`): both margin
  lines on 36, 17, 8 and 48 rows, neither on 0, 12, 23 and 0. Weak at D', as at `bc4`'s D: support, not proof.

### Piece C: how the two ties in the open were read (`trace/eof.txt`)

No thin metal lies over the two boxes (the metal x 9713-9727 lies over the plates, 40 px west), so chip 1's clean shot
does not read them (trap 28) and the reading is `bc4` run 7's: `tools/bc4_cmp.py` prints the same rectangle of `tl1`'s
master at `tl3`'s latch A (`--at 1041,-1128`), at `bc4`'s fourth latch (`--at 12472,12233,0`) and here (`--at
12472,11625,0`), feature for feature. Red, 3x3 means, chip 2's metal shot unless said.

**The upper tie** (`bc4_cmp.py metal r 2668 2722 2 4484 4542 2 ...`; `bc4_cmp.py metal1,acid r 2674 2716 2 4498 4542 2
...`): the plate's bar y 16113-16123, one band y 16125-16133 (lowest 32-36; `bc4`'s 30-37), the centre x 9776-9786, y
16135-16147 (165; 167), an east outline x 9794-9798 and a west outline x 9770-9774, west of that a cell of field x
9760-9764 (157-166) and the plate's own line at x 9754-9756. **The flank test**: the strip's north edge is one heavy
line at y 16151 on both flanks of the box (x 9798-9804: 34-43; x 9754-9764: 18-39); under the centre it is lighter
(y 16149-16151: 54-65 in these means; at 1 px, `tl5_mat.py metal r 9752 9808 4 16141 16167 1`, lowest 54-57 under the
centre against 39-42 at x 9760 and x 9800: a dark band does cross there, and it is not a saddle like those under the
thin metal) and the ring goes on inside the strip as a U (a cell y 16153-16157, 75-109, as wide as the
box; bottom y 16159, 79-83; plain strip from y 16163, where the flanks are plain from y 16157). Chip 1's metal shot
(centre 148-160, the line under it 72-88 against 27-40 on the flanks) and chip 2's stripped shot (centre 158-166, the
line 40-57, the cell 76-108) show the same. `bc4`'s fourth latch reads the same row for row (its numbers: `bc4` run 7,
T8).

**The lower tie** (`bc4_cmp.py metal r 2664 2716 2 4596 4654 2 ...`): the bar y 16221-16233, one band y 16239-16247
(20-50), the centre x 9783-9793, y 16251-16259 (165-169; 167), an east outline x 9798-9802 with ground beyond, a south
band y 16263-16271 and the tab's corner at (9798-9806, 16265-16269) (86-102; `bc4`'s 84-103). On the centre row (y
16257, master x 2690-2708 in steps of 2): 144, 110, 75, 63, 64, 66, 77, 107, 142, 164; `bc4`'s fourth latch 133, 104,
68, 53, 53, 56, 77, 111, 143, 167; `tl3`'s A 153, 129, 83, 53, 54, 56, 54, 77, 125, 158. West of the centre one band at
half height, x 9772-9778 (48-75), then the strip x 9758-9768. **The flank test on the one flank there is**
(`tl5_mat.py metal,metal1 r 9756 9808 2 16261 16289 2`; `tl5_mat.py acid rg 9756 9808 2 16249 16289 2`): south of the
box the block's own east edge is a line at x 9782-9784 on every row y 16275-16289 in both metal shots (49-59; 38-47),
with diffusion west of it (chip 2's stripped shot red over green by 21-37) and ground east of it (-9 to +10 at x
9794-9802). That line stops at the box's south band, and on the box's rows the only line is the band x 9770-9778,
4-12 px west of it: the ring's line lies inside the block's own width. At 1 px (`tl5_mat.py metal r 9760 9802 2 16237
16291 3`, and `metal1`, `acid`) that band is 10 px of dark between the block (x 9760-9766 on these rows) and the centre:
lowest 52-70 in chip 2's metal shot, 38-54 in chip 1's, 45-50 in the stripped shot. No shot shows diffusion through it.

### The rule for dropping a `?`, and why the lower tie's join went back to `?` (after review round 26)

The reviewer of round 26 had no finding but could not check the two diffusion joins of piece C at their own place:
"uncovered copies show a full dark band there, so these rest on likeness to the covered copies". The rules: the
guide's first rule ("If you cannot see how something connects, mark it uncertain (`?`) and write it down"); trap 17
(an item placed "by analogy" is an assumption and is written up as one until the stretch "has been read in a second
shot"); R12 (each join read in a second shot or recorded as an assumption); and for a tie in the open trap 24 (R61): a
ring is as heavy on an entry side as on a side that faces field, and "what shows an entry" is "the entering
diffusion's own edge on both flanks of the box, with the ring's inner line in line with it or inside it". Likeness to
a copy is the method trap 24 recommends for finding where to look, not what makes an item firm.

- **The upper tie (C1) stays firm**: it meets trap 24's test at its own place in three shots. The strip's north edge
  stands on both flanks (lowest 39 and 42 at x 9760 and x 9800 in chip 2's metal shot; 42 and 34 in chip 1's; 25 and
  58 in the stripped shot), and the ring's second line lies inside the strip under the box only: y 16158-16160 81-84
  against 151-171 on the flanks at the same rows in chip 2's metal shot; y 16154-16155 50-55 against 92-119 in
  chip 1's; y 16159-16160 73-88 against 109-148 in the stripped shot. The box's window reaches 8 px into the strip.
- **The lower tie (C2) goes back to `?B`, `?D`, recorded as an assumption**: its entry has one flank (north of the box
  is the poly bar), where the test asks for both; and what is there is one band whose place is inside the block's
  width south of the box. That fits a box on the block and is what `bc4`'s T10 and `tl3`'s copies show, but at its
  own place it is one flank and a likeness. The tab (`P`) stays firm: the bar and the tab's corner were read as
  such. The assumption: the box is on the block, so the load of `eof_w16303` is tied to it. If it were not, the
  load's gate would have no connection at all, which no load of this build has.
- `bc4`'s T10 (`bc4` run 7), the same build in the open 608 px south, is drawn firm on the same reading: for the
  coordinator (this run's handoff), not changed here.

### Piece D: `cap16b`'s join

The tab's rows (y 16925-16940) cross the 28 px gap between the thin metals x 9228 and x 9271 (edges x 9236 and x
9264), whose middle 8 px (x 9246-9254) no metal's margin protected: trap 2's gap bar. `bc4` run 11 read "joined" and
left it for want of a control. The controls, by the same command (`tools/bc4_patch.py row LAYER X0 X1 Y0 Y1`: R, red
minus green, green minus blue, 1 px):

| | clean shot, the bar | chip 2's stripped shot, red minus green across the gap |
|---|---|---|
| the tab's rows, y 16928-16936, x 9238-9266 | lowest 57 at x 9252, under 120 for 7 px (x 9248-9254), red over green by 5-16; tan on both sides (189, +20 to +25 at x 9258-9260, the capacitor's own tan) | 37 falling to 13, never under 13 |
| control, one certain diffusion: the capacitor's body across the gap between the metals x 9185 and x 9228 (`row acid1b 9190 9224 16928 16936`) | lowest 48 at x 9208, under 120 for 11 px, +10 to +16 | dips to 10-11 at x 9207-9208 |
| the same between x 9142 and x 9185 (`row acid1b 9147 9181 ...`) | lowest 68, under 120 for 10 px, +22 to +30 | - |
| the same gap north of the tab, y 16890-16900 (the capacitor's edge, ground, the box's frame) | dark (36-76) for 17 px, x 9248-9264 | dips to 0-1 at x 9250-9252 (y 16908-16918) |
| the same gap south of it, y 16946-16952 | dark (42-48) for 15 px | dips to -6 |

So on the tab's rows the only dark between the capacitor's tan and the tab's is a bar no wider and no deeper than the
one the same shot has over the capacitor's own solid body in the next two gaps, and chip 2's stripped shot, which
dips to ground's value north and south of the tab in this gap, does not dip on its rows. Chip 2's metal shot agrees
weakly: the capacitor's bright ground runs about 3 px further east on the tab's rows (107-114 at x 9250 and 79-85 at x
9252, against 73-80 and 44-48 on y 16890-16906; `tl5_mat.py metal s 9230 9272 2 16890 16970 4`); it does not show the tab
itself (dark at x 9256-9262: the edge line of the metal x 9271).

### Ambiguities (run 18)

1. **Not seen at any of the five boxes: poly through the box's own band** (10-14 px of dark between a poly and the
   box's centre). The standing of every buried contact in these photos (`tl1`, `tl5`, `tla`, `bc4`).
2. **Piece A rests on chip 1's clean shot and on the firm copies** (`tl1`'s three, `bc4`'s second latch): chip 2's
   stripped shot is dark over the upper tie and shows no saddle, and its metal shot has the thin metal over all
   three. `bc4`'s copy stands the same way (its run 6, Ambiguity 2).
3. **Piece C: the upper tie rests on trap 24's test in three shots (the ring's second line inside the strip, both
   flanks); the lower tie's join is an assumption and is drawn `?`** ("The rule for dropping a `?`"). Both read as
   `tl3`'s A and `bc4`'s fourth latch do, column for column. Trap 46's fringe test and the band's tint do not work at this build in the open (`bc4` run 7,
   "Tests that do not work at this latch"); they were not tried again here. The lower tie's diffusion entry has one
   flank.
4. **A break of the thin metal inside an outline bar is not excluded** (trap 27 (b)): where a horizontal line of what
   lies beneath is dark right across, neither metal shot has a line of the metal's own for at most 5 rows running at
   B', 7 at D' and 4 at E', against 12 px for the smallest gap seen between two metals' ends in this logic (trap 33).
5. **C' rests on chip 1, and more weakly than `bc4`'s C**: chip 2 does not show the metal on the box's 21 centre rows,
   chip 1's pair stands at the metal's place on 7 of them (11 with the pair moved 1 px), and the clean shot's
   protected centre says chip 1's metal lay over the box. Nothing says so for chip 2 but the lines reaching the box's
   outline at both ends. `tl1_ua`'s three tie boxes under W stand so (`eof` run 83).
6. **`cap16b`**: the join is one diffusion by the gap bar's width and by chip 2's stripped shot; a field strip under
   about 4 px inside the 7 px bar is not excluded by any shot. It only loads the node `eof_w16674`.

## Review

**Model note: latch unit a was traced AND reviewed on claude-opus, not claude-fable-5-2**
(the contributor's Fable allowance is exhausted). The survey was on Fable.

Round 1 (full review of latch unit a at commit c4baf0a, 2026-11-18 08:39 +0000, a fresh agent on claude-opus).
Checked at 3-5x in the clean, stripped and metal shots with profiles: each of the five rows
(y 14912, 14955, 15000, 15087, 15172) one poly from its pad to the cell, field between
neighbours, none continuing west past its pad; the pad (10395,15000) on `bc2_w15000` and
not on `bc2_w15029`; the metal x 10441 continuous between the two enable pads (it runs on
past both: drawn only between them) and touching no other pad; no further vertical metal
through the unit besides the cell's own; the thin metal x 10682 and its contacts on rings;
the VCC long ring on its rail; the VSS box and ring; the extraction (0 errors; the three
equations as stated). Not checked: gate overhangs of ten of the eleven transistors; the
copies' contact boxes one by one above 1.6x; the metal shot at 5x for x 10600-10800 above
y 14920. Note from the tracer of unit b (not yet merged): this unit's VSS box
`D 10530,15235:10586,15285` is about 5 px too long at its south edge (photo: y about
15279); geometry only here, but it blocks unit b's top row.

Round 1 (latch unit a): no findings.

### Latch unit b (also traced and reviewed on claude-opus)

Round 1 (full review of what changed since c4baf0a: unit a's VSS box south edge
15285 -> 15279, and all of unit b; 2026-11-18 09:05 +0000, a fresh agent on claude-opus). Two tracers had
disagreed on whether the metal x 10441 joins unit a's enable to unit b's; the reviewer
settled it independently and first: **separate**. Column and row profiles in `metal` and
`metal1`: the line is bright (R+G 350-440) at y 15250-15370 against 250-305 beside it; at
y 15386-15398 the bright stretch runs WEST to the metal x 10398 (x 10420 bright, x 10460
not); at y 15404-15412 there is no bright core and no side edges (flat 236-253, at or below
bare ground); b's pad has its own rounded outline at y about 15412 and the clean shot shows
the gap strip round it. The trace has the turn on `bc2_w14955` and b's enable as
`eof_w16040`. (The joined version was never on main.)
Also checked: each of b's rows to its own pad and no other, no contact at any metal
crossing (metal x 10267 passes over the clear row without one); the data pad separate from
the y 15392 metal; the dark V at (10420-10445, 15615-15635) rightly undrawn; b's two enable
pads on one metal touching no other pad; 4x overlays (every contact on a ring; boxes and
rings on their rails); the output row on the lower node `bc2_w15607`; the thin metal
x 10682 absent between y 15256 and 15412 (units a and b rightly separate there);
`tools/sameconn.py c4baf0a`: only additions, unit a's connections identical; extraction
0 errors; `bc2_w15352 = NOT rc_eq_r6` firm, the two latch equations depend only on the
master cell's `?` load ties. Geometry only: t1898/t1899 are drawn W 72 and read about 66
(the 38 px reading in the notes is the clean shot's margin effect beside the rail); it is
the tl1 master cell's width, unit a reads the same. Not checked: the gate widths of t1893
and t1894; anything beyond y 15746.

Round 1 (latch unit b): no findings.

### Round 2 (full review), 2026-11-27: run 2, piece `inv` (traced and reviewed on Claude Fable 5.2)

A fresh Claude Fable 5.2 agent, on commit e4d7fa8, 17 images in `cache/scratch/bc2/review-2/`. Told to suspect:
the load (one poly over one band, the tie wire), the output box's joins to the land and to each unit's pad, unit
1's input column under its own output metal, the gate band's east part (over diffusion or field), the two copies
against the master, each thin metal's ends and crossings (x 10007's two pieces), the supply claim for M and E,
anything undrawn.

**No finding changes a connection.** Three findings, all confirmed and fixed:

1. **M's supply evidence was wrong** (M = VCC holds): the band y 14130-14180 is two pieces; M's stem hangs on the
   west one, which turns north as the datapath's rail x 9765-9818 (`cdp4`: `vcc`), not on the piece that reaches
   the rail x 10746. Notes and trace comment corrected.
2. **Unit 2's VCC land** is taller (y 15033-15135) and has a second contact at (9662,15055) (pits, ring in both
   metal shots): drawn. Probably also the VCC end of an undrawn load west of M (open poly at x 9596-9628, y 15055).
3. **Pull-down width**: the VSS land's west edge is x 9824 (drawn 9828): channel 44, and the band east of the rail
   lies on field (Ambiguity 1 settled).

Checked and found correct by the reviewer: the load in all three units (one poly block with single 6-8 px dark
lines over one band; the tie wire diffusion, unbroken into the band; `tools/cellcheck.py`: 0.96 and 0.97 for the
copies); tab, box and poly to each pad joined in all three; unit 1's row y 14815-14832 ending at x 9977 into the
column, the column salmon with no hole under the metal, field between the band and the pad (9963,15000); 10-12 px
of bare ground at y 15023-15033 between that pad and unit 2's input corner; x 10007 two pieces with no metal at
y 15052-15126; nothing north of the pad (10094,15261); x 9963 and x 10052 through their pads; no contact at any
crossing; no hidden branch on eight polys; E's band continuous along y 14245 from x 9640 to x 10594; no contact
to E on the output lands. Could not check: the clean shot at the loads (displaced or inverted there: the load
reading rests on both chip-2 shots and chip 1's metal shot); diffusion continuity exactly under the rail-edge
lines; the wires beyond y 14660-15300.

Connections before and after the fixes (commit e4d7fa8 against the fixed tree):

    tools/t.sh bc2 sameconn.py e4d7fa8            ->  connections identical
    .venv/bin/python tools/sameconn.py e4d7fa8    ->  connections identical

Recorded 2026-11-27 08:25 -0600.

Round 2: no findings that change a connection.

### Round 3 (full review), 2026-11-27: run 2, piece `nand`

A fresh Claude Fable 5.2 agent, on commit 787a3c0, 28 images in `cache/scratch/bc2/review-3/`. Told to suspect:
series or parallel (the strip between the bands: a contact, an exit), which metal each of the eleven pads is
on and where each thin metal ends, the fourteen crossings (the tracer's pad test gave false alarms), the two pads
on x 10137, the copies against the master, the load and tie, anything undrawn.

**No finding changes a connection.** Three geometry remarks, confirmed and fixed:

1. The pull-down diffusion under the bands is x 9798-9878, not x 9805-9868 (edge lines across both bands and on
   the strip rows in three shots): W about 78.
2. Unit 2's output metal's north leg is x 10172-10191 (drawn centred on x 10176).
3. The output band east of the load is y 15425-15443 at x 9775-9800 (drawn y 15417-15440).

Checked and found correct by the reviewer: the series stack in all three units (no contact on the strip in the
clean shot or either metal shot; the strip closed at both rail edges with field outside; the west end caps
separate from each other and from the tie wire); two specks that are not contacts ((9831,15372), (9820,15770): one
chip only, no ring); all nine pads with their contacts; the metal ends (x 9963 at y 15743; x 10007 through its tap
to y 15571; x 10052 at y 15527; x 10093 through its tap, round the corner to (10006,15696), not joined to x 9963;
x 10137 on its pad at y 15435 with no metal from y 15442 to y 15604; unit 2's pad on the foot of the x 10181 metal
only; unit 3's output east and south on x 10050); all 14 crossings plain; the rows continuous with no branch
(`tools/eof_tee.py` on all nine); load, tie and output box identical in the three units, the VCC land joined to
the channel with no edge line, the band unbroken to the rail; `tools/cellcheck.py`: 0 of 44 blocks bad in two
shots; nothing undrawn at x 9700-9800 or x 9870-9950. Could not check: chip 2's stripped shot under the rail
(fringes: "no contact on the strip" rests on the clean shot and both metal shots); the tie wire's class by colour
(read as diffusion from its closed outline, as in `bc2_einv`); a green patch in the clean shot under the rail
between consecutive units (read as field between two closed lands).

Connections before and after the fixes (commit 787a3c0 against the fixed tree):

    tools/t.sh bc2 sameconn.py 787a3c0            ->  connections identical
    .venv/bin/python tools/sameconn.py 787a3c0    ->  connections identical

Recorded 2026-11-27 08:41 -0600.

Round 3: no findings that change a connection.

### Round 4 (full review), 2026-11-27: run 3, piece `bus2`

A fresh Claude Fable 5.2 agent, on commit b5d1c34, 23 images in `cache/scratch/bc2/review-4/`. Told to suspect: the
join to `busl`'s rows at the west end (the same row, no track step, no contact to the verticals there, the
coloured patches at (7664-7708,14393)), each of the ten pads (a contact; the metal leaving only as drawn; a
second poly), the metal stretches (a tap in mid-run, a break), the poly under the wide metals, the east pads'
joins to the thin metals, the thin metals to y 14660.

**No finding changes a connection.** One geometry remark, fixed: the pad drawn at (9764,14393) is about 5 px west
of its place (ring x 9750-9790, bright centre x 9763-9773 in both metal shots): moved to (9768,14393). Three
remarks for the notes, recorded as Ambiguities 6 (agreed: not a contact; the row y 14351 has the same green patch
under the same metal, chip 1's metal bright across, no ring, the row not widened), 8 and 9.

Checked and found correct by the reviewer: the west join (rows y 14393 and y 14437 unbroken from x 7300 to their
pads with no track step: column maps at 25 positions and row profiles in four shots; no ring or hole at the
metals x 7578-7622, 7664-7708, 7746-7757); the ten pads (ring and bright centre in both metal shots, except
(9378,14394), which rests on chip 1 and the clean shot's hole; the two east pads also pitted boxes in chip 2's
stripped shot; metal leaving only on the drawn side, bare ground north and south of each in all four shots); the
metal runs (no gap of 8 px in both chips; field under their whole length in the clean shot, so no poly passes
beneath; no tee); the poly under the six wide metals (salmon and unbroken, no ring in either metal shot; the gap
rings absent from both chip-2 shots; no branch); the east thin metals (continuous, clean corners, crossing the
poly rows y 14607 and y 14650 with edge bars only); the extraction. Not checked: `busl`'s own drawing west of
x 7545; under the wide metals chip 2's stripped shot is fringed, so those readings rest on the clean shot and
the two metal shots.

Connections before and after the fix (commit b5d1c34 against the fixed tree):

    tools/t.sh bc2 sameconn.py b5d1c34            ->  connections identical
    .venv/bin/python tools/sameconn.py b5d1c34    ->  connections identical

Recorded 2026-11-27 08:59 -0600.

Round 4: no findings that change a connection.

### Round 5 (full review), 2026-11-27: run 3, piece `inv7`

A fresh Claude Fable 5.2 agent, on commit 3370fb2, 12 images in `cache/scratch/bc2/review-5/`. Told to suspect:
the join of the tie strip to the output land under the rail's edge line (Ambiguity 10) and any other place the
load's band could meet the output, the strip and its box, whether the load is one poly block, the three pads and
their metals' directions, the band and the output poly east of the rail, and anything undrawn on these nets.

**No finding changes a connection.** Three geometry remarks, all fixed:

- the gate band is y 15857-15879, not 15856-15872 (clean shot at x 9844 salmon y 15858-15876; orange y 15860-15877
  east of the rail in chip 2's shots): L about 21, not 16;
- the load block's west end is x 9691 under M's margin, not 9698;
- the VCC land runs on south under M to about y 15966 with a second contact (9662,15938) (hole in the clean shot,
  ring in both metal shots; `tools/bd2_umap.py 9640 15896 9700 15984 4 4`): drawn; the M rail drawn on to y 15980.

**Ambiguity 10: the join stands**, on the reviewer's own evidence: chip 1's metal shot has no extra edge at the
junction (at y 15901 / 15907 the rail's edge line is no wider or darker than beside plain field, while at y 15876
and y 15928 it is 6 px wider westward); the clean shot's rows y 15901 / 15907 have no green field strip (the mirror
image of the tab's crossing at the rail's east edge); and the direct alternative is out (x 9808-9822,
y 15856-15880 is the band's poly end cap, the land's west edge x 9824 is dark in all shots, pink field at
y 15882-15896). The 6 px under the edge line themselves stay unseen.

Checked and found correct by the reviewer: the strip is diffusion y 15865-15928 with no crossing line; the tie box
and the output box match the pilot box; the load is one poly block and the VCC land enters under it with no field
between; no contact on the output land; three pads with contacts, no metal north of either upper pad, the x 9963
metal continuous y 15936-16042; field between the band and the output poly; nothing undrawn touches these nets.
Not checked: the x 10007 metal south of y 16000; the poly leaving the pad (9963,16062).

Connections before and after the fixes (commit 3370fb2 against the fixed tree):

    tools/t.sh bc2 sameconn.py 3370fb2            ->  connections identical
    .venv/bin/python tools/sameconn.py 3370fb2    ->  connections identical

Recorded 2026-11-27 09:17 -0600.

Round 5: no findings that change a connection.

### Round 6 (full review), 2026-11-27: run 4, pieces `bus3` and `w1`

A fresh Claude Fable 5.2 agent, on commit 1e94299, 19 images in `cache/scratch/bc2/review-6/`. Told to suspect, for
`w1`: whether there is a diffusion column at all and on which side of the line x 9445-9448; the two `?D`; the
middle box (buried contact, a third gate, or a row ending short); a contact of the thin metal x 9552 at
(9552,15097); the finger and the tab; the strip under the block to the VCC land; the lands; contacts of the
vertical metals to the three rows; no metal between the pads (9183,14977) and (9183,15043). For `bus3`: a step of
one track, each pad, contacts from the rows and underpasses to the metals above, the corners and legs, the pad
(9140,14826) on the leg, the row y 14815-14832.

**No finding changes a connection.** The extraction's `bc2_w15042` = NOR(`lc2_w9079`, `r10_b6_q`) stands.

- **The two `?D` are firm** (the reviewer's own evidence, by another route than the tracer's). The column's WEST
  outline is readable in the clean shot under the thin metal's margin: at y 15016, 15022, 15066, 15070 a heavy
  outline at x 9406-9410 and tan at x 9414-9418 (182/163/104, 167/158/114), identical to the arms (y 14976, 15110),
  where the field rows y 14950 and y 15126 are pink through x 9412 (`tools/px.py row Y 9398 9426 2 acid1b`;
  `tools/bd2_umap.py 9384 14936 9420 15130 3 4`). And there is no boundary against the strip:
  `tools/px.py col 9442 14960 15124 3 metal,metal1,acid` is unbroken plain from y 15017 to y 15068 in all three
  shots (minimum 128, an edge dips below 80): the line x 9445-9448 turns east into the strip's edges, so both
  stretches are one region with the strip. Drawn now as one `D` from arm to arm. Ambiguity 11 closed.
- **Column position: correct**, west of the line: the pocket x 9450-9460 is field, the rows' caps end at x 9460.
- **Middle box: a buried contact, not a gate**: its interior is plain (154/126/69, 136/121/59, against
  170/124/58 and 145/86/50 on the gate rows); east of it a neck x 9439-9446 is diffusion with no poly (blue 78-83),
  so the row does not cross the column; the row is salmon under the thin metal up to the frame.
- **(9552,15097): no contact**: the metal keeps its width there (bright x 9547-9557, as at y 15047); the clean shot
  has no hole or core (204/162/128 to 197/175/116) where the pad (9552,14785) has a 40 px ring and a dark core
  (77-103); chip 2's stripped shot shows the same orange ghost as over the finger, not a pitted box; the box at
  (9552,15270) looks identical. The finger is tan and continuous with the strip; the tab's open poly
  (x 9569-9580, y 15090-15105) reaches the frame.
- Geometry, all fixed: the column's west edge is about x 9408 (W about 38, not 30); the strip is y 15035-15053
  west of the thin metal and about y 15036-15063 under the block; the block's bottom is about y 15105; the pad
  (9183,14977) and its row overlapped by only 3 px as drawn.

Checked and found correct. `w1`: both lands and contacts, both arms joined; the strip unbroken under the rail, the
gap x 9520-9538 and the thin metal, with no contact; the block touches nothing else; no hole or pad at any crossing
of x 9225, 9268, 9311, 9355, 9399 or of x 9183 over the lower row; bare ground between the pads (9183,14977) and
(9183,15043); the leg x 9141 ends on (9141,15087); no poly west of the three pads. `bus3`: metals unbroken with no
step (only 8-9 px ridges); rows and underpasses straight, no break over 5 px, no branch; all pads contacts;
corners y 14611 at x 9184 and y 14654 at x 9141; no hole over `eof`'s rows or at the corners; the leg passes
through (9140,14826); the row y 14815-14832 unbroken to x 9872 with no hole. Not checked: that the W rail is
ground (only that it is separate from the M rail at y 14540-14880); the output metal south of y 15130; the thin
metal's other boxes; `busl`'s side of x 7545 and `eof`'s rows themselves.

Connections before and after the fixes (commit 1e94299 against the fixed tree):

    tools/t.sh bc2 sameconn.py 1e94299            ->  connections identical
    .venv/bin/python tools/sameconn.py 1e94299    ->  connections identical

Recorded 2026-11-27 10:03 -0600.

Round 6: no findings that change a connection.

### Round 7 (full review), 2026-11-27: run 4, piece `w2`

A fresh Claude Fable 5.2 agent, on commit 3e2c859, 20 images in `cache/scratch/bc2/review-7/`. Told that the
cell's master stands and that what is unchecked is whether the copy fits the second unit, and the unit's own
wiring; to suspect: every feature of the copy against the photo, the edge line x 9445-9448, both arms' joins to
their lands (land 2's second arm), the middle box, a contact of the thin metal at (9552,15270), the strip's end
on the M rail's land, anything the first unit does not have; bus line y 14568, its pads, its leg's crossings and
its end; the inverter's output row to the pad (9314,14870), the thin metal x 9313 and its crossings; the output
row's turn south and its clearance from the pad (9227,15173).

**No findings.** Geometry within 3-4 px everywhere measured; nothing changed in the trace.

Checked and found correct by the reviewer. The copy: the edge line dark in both metal shots at y 15172, 15194,
15240, 15260 and absent at 15150, 15215, 15283; the column tan in the clean shot under the thin metal's margin
on both arms, both stretches and the box, against grey field at y 15130 and y 15302 on; both arms join their
lands (the land's west edge line x 9454-9458 present on the field rows y 15128, 15306, absent on the arm rows
y 15150, 15284), field between land 2's two arms; the middle box a buried contact (poly ends at x 9418-9426
inside a heavy frame, plain diffusion east of it); the strip tan under the W rail and the thin metal, reaching
the M rail's land at x 9635-9645 only on rows y 15211-15232; no contact at (9552,15270) (tan, no hole or core,
the metal does not widen); nothing extra against unit 1. Upper input: three pads are contacts, row and underpass
straight on y 14568, metal continuous in both chips over x 7819-8229 and x 8623-9235 and down the leg to the pad
(9227,15173), no pad or hole at any crossing, no metal beyond the corner or south of the pad. Lower input: the
row poly and unbroken from x 9872 to the pad (9314,14870) with no hole or ring under the three rails and the
thin metals and no branch; the thin metal x 9313 continuous y 14891-15239, ending on both pads. Output: the row
turns south at x 9222-9240, plain field between it and the pad's ring at y 15198-15204 in all four shots, field
west of x 9218. Beyond the piece: the output column runs past its port to a pad with a contact at about
(9228,15388), a thin metal going on south. Not checked: `busl` west of x 7530; the thin metal x 9552's own
continuity over the tie box; the rails' supply identity; the W rail north of y 14860 and south of y 15330.

Recorded 2026-11-27 10:42 -0600.

Round 7: no findings.

### Round 8 (full review), 2026-11-27: run 5, pieces `w3` and `bus4`

A fresh Claude Fable 5.2 agent, on commit 6871ead, 24 images in `cache/scratch/bc2/review-8/`. Told to suspect,
for `w3`: the three necks and the wide strip (one net? diffusion or a poly wire? how wide), a contact of the thin
metal x 9545-9560 to the strip, whether all six bands are gates and the column continuous through them, the load,
the tie box and the stem, the output box (buried contact or gate) and any other exit of the net, the two gaps
(gate 1's corner against the pad (9357,15522); gate 5's row end against the pad (9271,15784)), the L turns, the
pads, contacts at the rows' crossings, and a missed transistor in the gap west of the rail. For `bus4`: pads,
track steps, contacts to the metals above, corners and legs.

**No finding changes a connection.** Verdicts, on the reviewer's own evidence:

- **Necks and wide strip: one net.** `tools/px.py row 15466 / 15595 / 15745`: the clean shot tan to x 9518 and
  from x 9542, and between them both metal shots plain with no edge crossing; the necks' centres are diffusion,
  not poly (chip 2 blue 81-93, chip 1 green 114-118). Under the thin metal the strip is unbroken tan y 15464-15784,
  pink field above y 15458; east of it no line crosses x 9580 from y 15464 to y 15710.
- **Thin metal x 9545-9560: no contact** (`tools/textmap.py` over y 15440-15830 against the pad (9552,14785): no
  ring, no widening, no hole; a dark notch at y 15533-15545 is in chip 2 only).
- **Gate 1's corner and the pad (9357,15522): separate** (plain ground at x 9330-9338 in both metal shots, green
  in the clean shot, unbroken y 15495-15550). **Gate 5's row and the pad (9271,15784): separate** (pink field at
  x 9247-9256 under the metal on rows 15776 / 15781 / 15786; the salmon poly ends at x 9235).
- **Output box: a buried contact; the arm is joined to N3** (both metal shots plain at x 9442-9457; the clean
  shot's dark line at x 9454 is the rail's margin edge, absent from the other three shots); the row ends on the
  pad (9356,15739), which has ring and hole.

Geometry, fixed: N1's neck is y 15458-15476 and N2's y 15587-15603 (drawn 12 px each); N3's neck has no south
edge in the gap: at x 9530-9545 diffusion runs y 15730-15795, round the east end of gate 6's poly (drawn; land 4
stays separate, field at x 9512 from y 15798); the tie box's frame is x 9568-9600, y 15718-15748 in three shots
and the "stem from y 15705" shows in the clean shot only (stem drawn from y 15718). And the notes' "field
outside" for the strip east of the thin metal was stronger than the colours allow (corrected above).

Notes: the pad (8641,14525) has no green hole in the clean shot; its contact rests on ring and bright centre in
both metal shots and a pitted box in chip 2's stripped shot. The thin metals x 9399 and x 9552 are drawn by no
package at y 15290-15840; x 9399 is dark over the output box's west frame at y 15720-15756 (trap 27) and has no
contact to any of the six rows or the output row.

Checked and found correct. `w3`: six gate bands, four contacts, no seventh band, no contact on a node; the
patches in the gap west of the rail are field (no missed pull-down); every pad has a contact and nothing leaves
it beyond what is drawn; no contact at any row crossing under x 9185, 9228, 9270, 9314, 9357 or on the
lengthwise row y 15772-15790; load, VCC land tab and the three L turns as drawn; no hidden branch
(`tools/eof_tee.py`). `bus4`: six pads with contacts, no track step, no contact to the metals over rows or
underpasses; corners at x 9270 (y 14524) and x 9357 (y 14481), nothing beyond; legs continuous to their end pads.
Not checked: poly continuity exactly under the rail's west edge line (x 9453-9462); the legs at 5x along their
length; the south ends of the thin metals x 9552 and x 9399; the sources of `bc2_p15520` and `eof_w16560` (both
run on west past x 9040); the rails' supply identities.

Connections before and after the fixes (commit 6871ead against the fixed tree):

    tools/t.sh bc2 sameconn.py 6871ead            ->  connections identical
    .venv/bin/python tools/sameconn.py 6871ead    ->  connections identical

Recorded 2026-11-27 11:14 -0600.

Round 8: no findings that change a connection.

### Round 9 (full review), 2026-11-27: run 6, piece `dec`

A fresh Claude Fable 5.2 agent, on commit c8ed645, 13 images in `cache/scratch/bc2/review-9/`. Told to suspect: a
contact from either poly row to a metal above it, a link between the two rows, a contact along the thin metals
x 9399 and x 9552 where earlier reviews had not looked (with the caveat that a thin metal over a row's edges or
a framed box looks like a pad in the metal shots), each of the five pads and what leaves it, the corner
(10181,14740), and the claim that the bus metal of line y 14741 does not reach the pad (9397,14740).

**No finding changes a connection.** Geometry, fixed: the arm of `bc2_e15517`'s metal west onto its end pad is
y 15797-15808 (drawn on y 15807; now y 15802). Description, corrected above: there is no thin metal x 9963 at
y 14740 / 14785, and row A lies under a wide metal from x 9552 to x 9686 (the M rail's metal, wider there), with
no contact (metal unbroken in both chips, no hole; a thin diagonal mark at (9670,14741) is in the clean shot
only).

Checked and found correct by the reviewer: all five pads are contacts, and nothing else leaves them (no metal
north or west of (9397,14740) or (9552,14785); only the undrawn poly south of (9357,15824)); no metal north or
east of the corner (10181,14740), the metal x 10181 continuous y 14737-15617 with no widening or hole and nothing
south of y 15618; about 10 px of bare ground between that arm and the pad (10135,14783); the two rows straight
under the E, M and W rails and x 10007, x 10052, field between them throughout, no branch, pad or channel; the
thin metal x 9399 never widened and without a hole from y 14760 to y 15800 (rows y 14823, y 14869 and
y 15280-15420 viewed); the same for x 9552, the boxes (9552,15097) and (9552,15270) passed over; the bus metal of
line y 14741 turns south at x 9085-9105, and from there to x 9390 the track holds only crossing vertical metals
and bare ground. Not checked: x 9552 below y 15835 and the poly south of (9357,15824); x 9399 at y 14990-15270
and y 15420-15790 by text scans only.

Connections before and after the fix (commit c8ed645 against the fixed tree):

    tools/t.sh bc2 sameconn.py c8ed645            ->  connections identical
    .venv/bin/python tools/sameconn.py c8ed645    ->  connections identical

Recorded 2026-11-27 11:34 -0600.

Round 9: no findings that change a connection.

### Round 10 (full review), 2026-11-27: run 7, piece `w5`

A fresh Claude Fable 5.2 agent, on commit 79b0b7e, 13 images in `cache/scratch/bc2/review-10/`. Told what was
drawn firm (the column and its three gate bands, the rows of A and B and their pads, gate C's band, the strip
east, the load, the pad and its contact), what was drawn `?` (the tie at x 9566-9578; the exit west with a
contact of the thin metal x 9420), and asked for independent verdicts on things read and not drawn (the thin
metal x 9552 at (9552,16007) and (9558,15860); the vertical poly beside land 5).

**Two findings change a connection; both fixed:**

- **F1. `C 9421,16040` was not a contact.** The "pad" is a framed box with the x-structure of the six-input
  NOR's output box, which has no metal over it; clean-shot interior tan (red - green +24..+33), only its south
  rim green (as that box's and the gate bands'), where the certain contact (9356,15955) has a 12 px hole of
  -10..-27 in a 34 px pad; chip 2's stripped shot centre red - green 57-68 (pass-over control (9552,15097): 72;
  certain contacts 4-32); the metal is 10 px wide at the box and 16 px at y 16067: no pad. The contact and the
  metal stub are taken out: the thin metal x 9420 is not on the row y 16040 or on X2. (The tracer's evidence had
  been `candh`'s flag and a clean-shot minimum of -17, which was the rim.)
- **F2. Gate C's open end was on the wrong side**: closed at x 9452 in the west; the band runs on east and south
  (now drawn: see the piece's notes). The port moved from (9447,16067) to (9632,16097).

Verdicts on the questions: the pad and the block are **one poly** (the line y 16018-16022 is 7 px, identical to
the strip's south-edge line y 16048-16052; geometry: the block ends at about y 16064); **no tie finger at
x 9566-9578** (field; an edge line across its foot): the tie is the framed box under the thin metal (moved, kept
`?`: Ambiguity 12); **the arm west and its buried contact: yes** (now firm: Ambiguity 13 closed); **no contact of
the thin metal x 9552 at (9552,16007)** (clean interior tan 186-194/151-172, no hole, where the certain contact
(9140,14826) reads green 105-142/111-141; metal 10-12 px, no pad) and **a pass-over at (9558,15860)** (the box's
interior is off-centre from the metal, no hole, stripped red - green 50-70); **the vertical poly beside land 5
is one poly with gate A and is a gate** (not drawn in this piece). Geometry, fixed: the arm is x 9441-9457,
y 16016-16047; the VCC contact is centred about (9660,16048).

Checked and found correct: the column under the rail (lands, A, X1, B, X2, C), its two contacts, no contact on
X1 or X2, no fourth band, field east and west of X1; the pads (9356,15955) (metal through), (9312,15997) and
(9270,16041) (metals' north ends); the row y 16040 ends at its box; no holes where the rows of A, B and y 16040
pass under x 9312, 9357, 9420; the strip east, the load (L about 54), the contact (9597,15995) at the metal's
north end. Could not check: the thin metal x 9552 at y 16104-16142; the pad (9420,15862); gate C's row east of
x 9630; land 6's contact (text map only).

Lesson for the tracer (also for the guide's trap 27): `candh`'s "PAD" and a negative clean-shot minimum are not a
contact when the box under a thin metal has a green RIM; the test is a hole in the box's middle and a widened
metal.

Connections before and after the fixes (commit 79b0b7e against the fixed tree; the removed contact joined
only a stub of its own, so the extraction's nets do not change):

    tools/t.sh bc2 sameconn.py 79b0b7e            ->  connections identical
    .venv/bin/python tools/sameconn.py 79b0b7e    ->  connections identical

Recorded 2026-11-27 12:05 -0600.

Round 10: two findings that change a connection (a contact that is not one; a wire's open end), fixed. Fix check next.

### Round 11 (fix check), 2026-11-27: run 7, piece `w5`

A fresh Claude Fable 5.2 agent, on the changes 79b0b7e..70a523a only, 12 images in `cache/scratch/bc2/review-11/`.
Asked to check: gate C's corrected route and its no-contact claims, and what is seen where the thin metal x 9552
ends; the load's gate poly to y 16064; the tie's box; the exit west drawn firm and the removal of the contact
(9421,16040); the VCC contact.

**One finding changes a connection, fixed:** the "row east" of gate C drawn to a port at x 9632 is not a wire.
Its east end is closed at x 9631, and from x 9578 to x 9631 the poly runs on south to about y 16158 as the plate
of a transistor: one edge line y 16110-16118 (width, depth and colours in all four shots those of the strip-edge
line y 16016-16022 across the load above: `tools/px.py col 9622`, `col 9601`), channel-bright poly
y 16118-16142, a second edge line y 16142-16148, a lip to y 16158, then field; a diffusion strip about
y 16116-16142 leaves it east onto the VCC land (whose edge steps from x 9646 to x 9634 there, as at the upper
strip) and west (tan x 9564-9574). So `bc2_p16067` is the gate of a second, undrawn pull-up from VCC. The row is
now drawn only to the plate's west edge (x 9578), and the port says what it is.

The rest holds: gate C's west end closed at about x 9450; band, column and row one poly (the column is
x 9530-9549: drawn so); no contact at x 9594-9608 and none visible at the thin metal x 9545-9560 on the row.
**B** correct (the plate ends at y 16062-16064, pink field y 16066-16084 before the row; the top band continuous
salmon x 9542-9590). **C**: the box is where drawn (frames x 9536-9544 and x 9556-9564, y 15994-16002 and
y 16012-16020), interior tan, no hole, the metal not widened: nothing contradicts a tie. **D** correct (the arm
x 9442-9456 matches the strip east in all four shots, tan on to x 9430; the row's poly orange to x 9400; the box's
centre without a hole and the metal 10 px wide: no contact; gate C's band stays clear). **E** correct
((9660,16048) lies inside the rail's slot contact (9652-9675, 16040-16120); the land runs on south past y 16150).

Connections before and after this fix (commit 70a523a against the fixed tree; a wire's drawn end moved, no net
changes):

    tools/t.sh bc2 sameconn.py 70a523a            ->  connections identical
    .venv/bin/python tools/sameconn.py 70a523a    ->  connections identical

Recorded 2026-11-27 12:22 -0600.

Round 11: one finding that changes a connection (a wire's end is a transistor's plate), fixed. Last fix check next.

### Round 12 (last fix check), 2026-11-27: run 7, piece `w5`

A fresh Claude Fable 5.2 agent, on the one change 70a523a..b13214a, 5 images in `cache/scratch/bc2/review-12/`.
Asked: is gate C's row right as drawn to x 9578 and free of contacts; is the statement about what lies beyond
(the plate of a transistor) right; is the column's new x right.

**No findings.** The column runs into the row with no edge line (x 9535, y 16076-16104 orange in both metal
shots); the row is continuous to x 9578 (salmon under the thin metal, orange in both metal shots at x 9568-9588);
the thin metal x 9552 has no contact on it (edge minima at x 9542 / 9564 at y 16060, 16097 and 16150: no pad; no
green hole, the same colours as at the x 9600 crossing); no branch (`tools/eof_tee.py`). Beyond x 9578: field
south of the row at x 9571 and x 9576, none at x 9583; poly y 16088-16158 at x 9583, 9602, 9622, crossed only by
single 6-8 px edge lines at y 16114 and y 16144, the band between brighter; tan diffusion west (x 9565-9574) and
east (x 9636 on): the net is that transistor's gate. The column's west edge is x 9528-9530. Noted for whoever
draws that transistor: the thin metal x 9552 is dark in both chips over y 16104-16140, over the strip's west
end, and no tie was looked for, so "load" is unproven. Nothing changed in the trace.

Recorded 2026-11-27 12:31 -0600.

Round 12: no findings.

### Round 13 (full review), 2026-11-27: run 8, piece `w6`

A fresh Claude Fable 5.2 agent, on commit 6783e1a, 17 images in `cache/scratch/bc2/review-13/`. Told to suspect:
whether the branch is one poly with band A and a gate with diffusion on both flanks; the load's band under the
block to the M rail's land; every drawn poly end (the tracer mis-ended wires in run 7); another exit or a contact
on the node; the uncertain box's three joins, each separately, against two certain boxes; the pad (9420,15862).

**No finding changes a connection.** Geometry, all fixed: the load block's poly runs to y 15956 (orange in three
shots at y 15941-15953, outline at y 15956, field from y 15962; nothing touches the extra strip); the branch has
an end cap to y 15884 and ends there (field y 15873-15879 between it and the row); the active strip is
y 15901-15932 (W 31).

Verdicts: the branch is **one poly with band A** (the lines y 15897-15900 and y 15934-15938 are the active
strip's two edges, 7 px each, orange poly beyond both) and **a gate** (land 5's tan reaches x 9503; the clean
shot brighter over the channel; the strip east of the gate pinker than field, bounded by the same two edge
lines, no vertical edge before the node); **no contact** of the thin metal on the node; the load's band correct
(both lines cross the whole block; tan reaches west to x 9635 only at y 15906-15930, the land's edge line absent
there); the stem one poly with the block, field above y 15842 and east of it; the pad (9420,15862) a real
contact with plain ground north and west; the row continuous under the rail with field south of it.

**The box** (Ambiguity 14; it is of the same kind as both reference boxes): the finger **yes** (tan continuous
from y 15884 to the node, field north of the box); the stem's poly **probably yes** (its west edge steps west at
the box's height only; the frame is 9 px, as on the reference tie's joined side); the row's poly **probably yes,
cannot be proved** (its two edge lines continue to x 9548 in both metal shots; the clean shot there is not field
pink but not salmon either); **no metal contact** (the metal keeps its edges, chip 2's stripped shot shows a
pink ghost without pits). "`?` on all four box items is right": they stay `?`.

Not checked: the thin metal's continuity over the box; the thin metal x 9420 south of y 15990.

Connections before and after the fixes (commit 6783e1a against the fixed tree):

    tools/t.sh bc2 sameconn.py 6783e1a            ->  connections identical
    .venv/bin/python tools/sameconn.py 6783e1a    ->  connections identical

Recorded 2026-11-27 12:52 -0600.

Round 13: no findings that change a connection.

### Round 14 (full review), 2026-11-27: run 9, piece `w7`

A fresh Claude Fable 5.2 agent, on commit e6e99e4, 19 images in `cache/scratch/bc2/review-14/`. Told that the
tracer drew only what it took for firm, and to test hardest the two kinds of claim it had got wrong in run 7
(contacts under thin metals, by the two-part test; poly ends); asked for verdicts on seven items and for a
reading of the undrawn block east of the rail.

**Nothing drawn was wrong; two findings change a connection by omission** (the node had two more pull-downs
than D and E), both drawn now, each after the tracer measured it again (see "After review round 14" in the
run's notes):

- **F1 (east)**: land 7 has an arm east y 16268-16288 to about x 9592; the poly row y 16243-16262 lies between it
  and the block the neck enters and is channel-bright there; that row is the poly leaving `bc2_w16035`'s pad
  south. A pull-down of the node gated by `bc2_w16035`. ("The notes' conditional NAND(D,E) does not hold.")
- **F2 (west, probable)**: a diffusion strip under the thin metal x 9415-9430 crossed by the poly row
  y 16118-16138 (tan on both flanks there, pink field on both flanks under the other three thin metals; the row
  channel-bright; chip 2's stripped shot red); its south end joined to the node by an arm y 16166-16194; its
  north end meeting land 6 "probable". A framed box (9391-9427, 16159-16188) on the arm's west end, not a
  contact, nature not read.

Verdicts on the drawn items: (1) two bands, no third, both across the column, no contact on either node, the
land's contact real (its centre nearer (9477,16303): geometry); the lower node's west patch is field, the dot in
chip 1's clean shot only. (2) correct: the contact passes both tests, metal on both sides of the ring, the row
unbroken with no hole under x 9357 or x 9420. (3) the contact real, the metal ends there and is continuous
without contact. (4) the neck is diffusion and joined, its edges y 16166-16188 (fixed). (5), (6) correct; the row
from the pad (9270,16345) runs on to the rail and is the band y 16338-16352 under it. (7) both bands end at
about x 9522. The block: one diffusion region joined to the strip y 16116-16142; a framed box under the thin
metal at y 16106-16141, "probably a tie of the row y 16088-16106, not provable". Not checked: the west box's
nature; the strip's join to land 6 beyond colour class; the row y 16118-16138 west of x 9250; the thin metal
x 9552.

The additions change the extraction (three transistors and two names more), so no "connections identical" line
belongs here; the fix check reads the additions against the photos.

Recorded 2026-11-27 13:24 -0600.

Round 14: two findings that change a connection (two pull-downs not drawn), fixed. Fix check next.

### Round 15 (fix check), 2026-11-27: run 9, piece `w7`

A fresh Claude Fable 5.2 agent, on the changes e6e99e4..8d840b9 only, 25 images in
`cache/scratch/bc2/review-15/`. Asked to check, each against the photos: (A) the neck and the block; (B) the east
pull-down (diffusion on both sides of the row, the arm, the row one poly with the stem and the pad, the row's
west end against band E); (C) the pull-up's strip and plate; (D) the tie's box; (E) the west pull-down, its foot
and arm, the `?D`, and the unread box; (F) the pad (9227,16130) and its row.

**No finding changes a connection.** A correct (the neck diffusion in three shots across x 9521-9536, no vertical
edge line; the block tan without a break from y 16118 to y 16236). B correct (tan / channel-bright salmon / tan
down x 9566; the arm diffusion across the gap, tan under the rail and the thin metal; **the row ends at x 9545
and does not reach band E**: plain ground at x 9527-9537 in both metal shots; stem, pad and row one poly; field
east of x 9624 and south of y 16262). C correct (the plate one poly y 16088-16158; the strip's two edge lines of
equal width with brighter salmon between; its west end continuous with the block, its east end onto the land;
field between plate and pad). D: nothing contradicts the tie (the box is there; under the metal it is tan like
the block, which adjoins it south and east across mild frame lines with no pink; a green field strip at
x 9519-9529 separates it from land 6; no contact of the thin metal: no bright centre, no hole, the metal keeps
its 14-15 px; poly continuity across the dark band y 16106-16116 not checkable). E correct (tan on both flanks
under the thin metal with channel-bright poly between; the arm diffusion from x 9442 to x 9457, abutting the
node's tan, level with the node and not with band D; the foot-to-arm junction at x 9437-9444 hidden behind the
metal's edge line, taken as joined; the `?D` read as joined; the box not a contact of the thin metal). F correct
(the contact passes both parts, the metal continues on both sides, the row unbroken to x 9455, edge bars only at
x 9270, 9312, 9357).

Geometry, fixed: the block's west edge is x 9551 at y 16142-16166; the block widens east under the row (an edge
line across the row at x 9594-9599 in both chips: the channel about 40 wide, drawn so); the tie box's frame is
x 9532-9562, y 16116-16140.

Connections before and after these fixes (commit 8d840b9 against the fixed tree):

    tools/t.sh bc2 sameconn.py 8d840b9            ->  connections identical
    .venv/bin/python tools/sameconn.py 8d840b9    ->  connections identical

Recorded 2026-11-27 13:43 -0600.

Round 15: no findings that change a connection.

### Round 16 (full review), 2026-11-27: run 10, piece `dec3`

A fresh Claude Fable 5.2 agent, on commit ba5aa8e, 3 images in `cache/scratch/bc2/review-16/`. Told to suspect:
each corner (one metal, or two that abut), the metal going on east of the east corner to the pad (10180,16127),
a contact between the horizontal stretch and the poly row beneath it, contacts on the two vertical stretches,
and the join to the earlier line at y 15830.

**No findings.** The start is the same metal (no break y 15790-16110, 13-14 px wide in both chips); the vertical
x 10050 crosses nothing (pink field throughout); the west corner is one metal (the dark stretch is 8 px,
y 16113-16120, against 5-7 px for the neighbouring through metal x 10010 over the same row edge; no stub south);
the horizontal is 9-12 px wide throughout without pad or ring, the clean shot unbroken salmon, no hole: no
contact; the east corner is one metal (6-7 px dark at y 16136-16142, the horizontal's end flush with the
vertical's east edge in both chips); east of it x 10153-10162 is open poly (as the open-poly control at
x 10028-10032), 32 px without metal before the pad's ring: not joined to the pad (10180,16127); the vertical
x 10138 is continuous over pink field with no contact from y 16143 to y 16480 and runs on past y 16300.
Geometry: the horizontal is y 16124-16137 (drawn 2-3 px north: moved). Could not check: chip 2's stripped shot
under the horizontal is fringed; south of y 16480 only `tools/follow.py`.

Connections before and after the geometry fix (commit ba5aa8e against the fixed tree):

    tools/t.sh bc2 sameconn.py ba5aa8e            ->  connections identical
    .venv/bin/python tools/sameconn.py ba5aa8e    ->  connections identical

Recorded 2026-11-27 13:56 -0600.

Round 16: no findings.

### Round 17 (full review), 2026-11-27: run 11, piece `dec1`

A fresh Claude Fable 5.2 agent, on commit 8f08e20, 12 images in `cache/scratch/bc2/review-17/`. Told that the
main question is a contact anywhere on the 535 px stretch (two-part test), then whether it is one metal (the
narrow stretch y 16186-16230; south of y 16246; a branch), and whether the `?M` are the right stretches.

**No finding changes a connection.** (1) No contact: the metal is never wider than about 14 px, nowhere a 34 px
ringed pad (the reference pad (9552,14785) has one, with a green hole and dark core); the box
(9548-9568, 15848-15868) has a bright centre of about 8 px at (9558,15860) in both metal shots but only a 4 px
greenish band along its bottom edge in the clean shot, no core, and is poly-pink in chip 2's stripped shot: a
pass-over; the other two boxes have no hole and no pad; green bands at y 15931-15936, 16045-16050 and
16186-16190 span 30-42 px across the track (block edges, not holes); the tan over the three nodes is uniform.
(2a) The narrow stretch is the same metal: an unbroken pink protected strip x 9544-9553 from y 16195 to y 16237 in
the clean shot, metal-yellow in chip 2 at y 16195-16219 and in chip 1 at y 16195-16198 and y 16210-16227.
Geometry remark, left as drawn: the narrowing is probably appearance (protected colour reaches x 9568; the
metal likely x 9546-9559 with its east part dark over the diffusion's west edge). (2b) South of y 16246: both-dark
bars of 8-13 px only. (2c) No branch. (3) The `?M` are right: they match `tools/tl3_thin.py`'s stretches and no
other reaches 14 px. Not checked: continuity over the four `?M` (cannot be shown); south of y 16500. Beyond the
port the metal runs on to at least y 16448, with a 30 px both-dark stretch at y 16385-16415 over another box.

Connections (a comment only was changed; commit 8f08e20 against the tree):

    tools/t.sh bc2 sameconn.py 8f08e20            ->  connections identical
    .venv/bin/python tools/sameconn.py 8f08e20    ->  connections identical

Recorded 2026-11-27 14:14 -0600.

Round 17: no findings that change a connection.

### Round 18 (full review), 2026-11-27: run 12, piece `dec2`

A fresh Claude Fable 5.2 agent, on commit 6a13e86, 7 images in `cache/scratch/bc2/review-18/`. Told to test:
whether the row is only a wire or also a gate (the two tan patches beside it at x 9250-9298), contacts under the
thin metals x 9228 and x 9314, the two pads and anything else leaving them, the thin metal from the west pad and
its corner.

**No findings that change a connection.** (1) A wire, not a gate: both patches read as field in all four shots
and equal the field controls at (9185,15915) and (9390,15905) (metal 168/138/86, chip 1 139/114/77; the
open-diffusion controls at (9530,15467) and (9450,15740) read 185/130/86 and 163/118/78: red minus green 46-55
and 38-45 against 30 and 25 for the patches); no outline at x 9248 or x 9296 in either metal shot or in chip 2's
stripped shot; pink under both thin metals; no edge line across the row's poly at x 9244-9300. (2) No contact at
x 9228 or x 9314 (uniform salmon, no hole, the metal keeps its width, no ring). (3) Both pads real contacts
(bright centre, ring of about 34 px, green hole); the stem continuous orange from the pad's ring into the row;
field east of x 9372 and south of y 15880; pink west of the pad (9184,15869); the metal y 15815-15838 north of
that pad separate (an open strip at y 15842-15848); no branch. (4) One metal with a plain corner (ground north
and west of it), no stretch dark in both chips, pink under it at every 2 px from y 15884 to y 16372; it runs on
past y 16370. Geometry, fixed: the stem is x 9349-9372 (drawn 3 px west). Not checked: poly under the pad rings;
the metal south of y 16370.

Connections before and after the fix (commit 6a13e86 against the fixed tree):

    tools/t.sh bc2 sameconn.py 6a13e86            ->  connections identical
    .venv/bin/python tools/sameconn.py 6a13e86    ->  connections identical

Recorded 2026-11-27 14:21 -0600.

Round 18: no findings that change a connection.

### Round 19 (full review), 2026-12-17: run 13, the five pieces

A fresh Claude Fable 5.2 agent, on commit dcbe71a6, images in `cache/scratch/bc2/review-19/`. Told to suspect: the steps of
`dline` under the rails and contacts to the straps it runs under, the four end pads; the gaps between opposite straps, three
steps of the rails, the rails across the channel; the joins at the plane; the diffusion beside the W rail; the join of `cap16b`.

Findings: (1) **an undrawn contact under the plane at (10463,18753)**, on the north end of `trunks`' strip x 10438-10497:
confirmed at 3x in both metal shots and the clean shot, drawn (a contact more: **changes a connection**, though the strip was
already `vcc` by label). (2) The outline near (9936,17345) is a closed frame and not an open notch: confirmed, notes reworded.
(3) The VCC pad's metal on east is undrawn: known, a port and in Not done. (4) `clock`'s two rails are drawn off their
metal (lines 305 and 308): geometry of another package, proposed in the handoff.
Checked and found as claimed: all 14 steps of `dline`, order and count on both sides of every rail, no tap, the four pads
(2.5x, clean and metal); every strap (a two-chip scan of each rectangle); the thirteen rails; the plane's joins, trunk and arms; the three
points of `pairw`; `cap16b` (`?` right). Not checked: the metal under the bond; the gate columns for undrawn items.

Round 19: one finding that changes a connection, fixed.

### Round 20 (fix check), 2026-12-17: the contact (10463,18753)

A fresh Claude Fable 5.2 agent, on commit cdec8a23, 6 images in `cache/scratch/bc2/review-20/`. The contact: a closed ring at about
x 10448-10478, y 18738-18767 with a bright centre in both metal shots (5x), and its centre differs from the strip 27 px
south in all three stripped shots. The diffusion's outline closes at y 18730 in all five shots and runs on into `trunks`' strip. No
neighbour disturbed; `sameconn.py dcbe71a6` says `connections identical` for `bc2` and for all files (the strip was `vcc` by label). The
frame near (9936,17345) is as the notes now describe it.

Round 20: no findings.

### Round 21 (full review), 2026-12-26: run 14, R16 for what `trace/eof.txt` draws in the strip (pieces E and W1)

One fresh reviewer (Claude Fable 5.2) on commit df7bfec6, with the brief of `/trace6845`: the 12 channels of piece E and
the 13 of piece W1 as claims, the two edges changed before the review, and the two changes altering no connection.
Told to suspect: the two changed edges (the plate's tab still on the plate and the tie box; the stack still on the VSS
box and the node); W1's channels 7-11 and 19, read by the tracer from the tool's cuts and one 2.6x view only; gates
partly under a rail; the edges found 4-5 px off and left; a diffusion beside a gate that does not reach the poly;
anything in the open in no trace file. It made 18 four-shot views at 3.2-6x (`cache/scratch/bc2/review-21/`) and used
`px.py`, `wl_edges.py`, `tla_r16.py`, `wl_open.py`, `railprof.py`.

Findings, all geometry or comment only (the reviewer's own words: "no findings that change a connection"):

1. **The channel numbers in "Run 14" were stale**: the two resizes changed the tool's west-to-east order (E: 8 is unit
   T's load and 9 the load at y 15946-15977; W1: 16 is the row y 16465-16485 and 17, 18 the upper stack). Confirmed
   (`tla_r16.py ... --channels` on the branch); the table and text are corrected. A comment.
2. **The latch's upper node `D 9784,16145:9874,16187` was about 7 px too tall each way west of the stack** (clean shot tan
   only at y 16154-16174 at x 9816). Confirmed with `px.py col 9800` and `col 9816` in four shots (edge lines y 16148-16151
   and y 16181-16184). Fixed: `D 9784,16150:9874,16179`, and `D 9822,16180:9864,16220` drawn up to y 16172 so that the
   third pull-down stays on the node. No gate lies on the part that changed. Geometry only.
3. **The lower stack's foot east of x 9866 runs to about y 16416**, drawn to 16407. Confirmed (`px.py col 9878 16392 16424
   2`: diffusion at y 16408-16414, its edge line y 16418-16422). Fixed: `D 9817,16295:9894,16415`. Geometry only.
4. **The plates of the units at y 15876-16052 and y 16496-16636 have their east edge line at x 10717-10718, drawn 10712.**
   Measured again (`wl_edges.py row 15961 10690 10740`, `row 16536`, and unit T's `row 14703` as the control): the line's
   centre is at x 10717-10718 in three shots and x 10715 in the clean shot, so its inside is x 10714; the plates are
   drawn 2 px inside that, within the 3 px of an edge and by the rule that a shape is drawn to the inside of its lines
   (unit T's, drawn to x 10716, has the same line). Not a fault: left as drawn.

Checked and found as drawn: the plate `P 10662,...` (edge line x 10659-10661 at three heights in three shots; at y 16007
poly unbroken from the tie box's east line into the plate); the stack `D 9832,...` (edge x 9830-9832 on both rows and
between them, tan on into the VSS box above and the node below); all 12 + 13 channels (edge lines across each gate within
5 px of the drawn extent, diffusion on both flanks; the load strips cut at two x per plate and beside it; the wide plate
at four x; the rail pull-downs channel-bright right across under the rail, the poly passing the diffusion's edge at each
end); the clear's row is a channel at x 9886-9921 only; no extra transistor (the rows y 16369-16391 and y 16373-16395 are
two polys with field at x 9792-9800; no poly on the strip x 9786-9800 beside the wide plate; no diffusion under the thin
metal x 10477-10491 at row y 16303); the three "D-not-drawn" patches are field. Not checked: the `?` ties of W1's loads,
the supply contacts beyond their rings, metal continuity, W1's channels 1-6; the narrow bands between a node box and a
gate row (unit T, y 14715-14727, and its like) and the 13 px west of the vertical plates cannot be classed by colour and
rest on the outlines running through.

The fixes of findings 2 and 3 (commit d36ee721) against the reviewed commit:

- `tools/t.sh bc2 sameconn.py df7bfec6`: `connections identical`
- `.venv/bin/python tools/sameconn.py df7bfec6`: `connections identical`
- `TRACE=eof tools/t.sh bc2 sameconn.py df7bfec6` (the file that changed): `connections identical`

And the two resizes made before the review (commit 9e5a26b1) against the tip before them: `tools/t.sh bc2 sameconn.py
48185836`, `.venv/bin/python tools/sameconn.py 48185836` and the same with `TRACE=eof`: `connections identical`, all three.

Round 21 (at df7bfec6): no findings that change a connection.

### Round 22 (full review), 2026-12-26: run 15, R16 for what `trace/eof.txt` draws west of x 9960 and south of y 16300 (pieces W2, W3, W4)

One fresh reviewer (Claude Fable 5.2) on commit 00915c6f, with the brief of `/trace6845` for a batch of three re-read
pieces: the 15 + 11 + 9 channels as claims, the five resized diffusions (commit 985703b9) and that they alter no
connection. Told to suspect: the five new ends and what lay on the old shapes (`bc4`'s diffusion at y 17052-17068, the
land under the W rail at y 17518-17533); other diffusions in a gap beside a rail or a thin metal (arms, tongues, the
widenings' north ends); the widening under gates A', B', D', E' against C'; C' drawn 14 long and the 6 px offset of the
rows of D', E'; the clear's gate under the thin metal and its mirror; the foot gates; `u1`, `u2` and W4's channels 1-6,
read by the tracer from the cuts and a 2x view; the NOR's gate ends and the pocket east of its second gate; anything
undrawn. It made 31 images at 4-6x (`cache/scratch/bc2/review-22/`) and used `px.py`, `wl_edges.py`, `wl_open.py`,
`tla_r16.py`, `amr_r16.py --gaps` and `sameconn.py`.

Findings, both geometry only (the reviewer's words: "no findings that change a connection"):

1. **An undrawn poly neck at x 9589-9600, y 17370-17396 (W4)**: the lower load's plate `P 9567,17396:9605,17468` runs
   north beside its tie box, on the box's east side, where the trace had the uncertain tab `?P 9552,17372:9585,17398`
   over the box's bare centre. Confirmed (`px.py col 9595 17352 17404 3`, `row 17381 9540 9614 3`: "Run 15", the
   table). Fixed: the neck is drawn (`P 9589,17372:9601,17398`), the `?P` now leads from it into the box, the `?B` is
   unchanged. The reviewer would also move the box's east edge to about x 9603: not done, the box's inside is as
   unresolved as before and the tie stays through `?P` and `?B`. Same net (the plate's), no new transistor.
2. **The three load plates of W3 have their west edge at x 9696-9698, drawn 9704, 9704 and 9701.** Confirmed
   (`px.py row 16658`, `16772`, `16866 9684 9710 2`). Fixed: x0 9697 in all three. The tracer's notes had called them
   within 5 px (corrected in "Run 15").

Smaller offsets it gave, checked and left: W2's lower column's east edge about x 9512 against 9508 (4 px); W3's
upper column's east edge "about 9867" against 9874: `px.py row 16804 9856 9884 2 metal,metal1,acid1b` has a line at
x 9866-9868 in the clean shot with channel-bright poly on both sides of it (253/180/124 west, 184-195/133-146 east to
x 9874) and the poly's end line at x 9878, the picture of the mirror at W2's gate C' (`row 16674`: a line at x 9464-9467,
bright to x 9455), where the line is the mark beside the rail's edge (trap 4); `tla_r16.py` has the boundary at +3 to +4
in four shots. As drawn.

Checked by the reviewer and found as drawn: the five resized diffusions (each ends at its edge line with field beyond;
`bc4`'s diffusion and the land under the W rail still joined); A', B', D', E' and their mirrors on the widening (poly
unbroken from x 9442 to the rail), C' narrow with field west of it, the 6 px offset real; every stack gate right across
its column; the clear's gate and its mirror, with field controls beside them; the pull-downs, foot gates, all loads,
`u1`, `u2`, W4's column gates; in the NOR the slot of field with both stubs ending in it, gates 2 and 3 past the east
edge x 9947, gate 1 past both ends; nothing else undrawn in four overviews. Not checked: the pocket east of the NOR's
second gate's right leg and its framed box (`notes/blocks/eof.md`, Ambiguity 350; a width only); channel boundaries
under the thin metals, readable in the clean shot only; the widenings' west edge at x 9433, merged with a thin metal's
edge.

The fixes of findings 1 and 2 (commit d56cb359) against the reviewed commit:

- `tools/t.sh bc2 sameconn.py 00915c6f`: `connections identical`
- `.venv/bin/python tools/sameconn.py 00915c6f`: `connections identical`
- `TRACE=eof tools/t.sh bc2 sameconn.py 00915c6f` (the file that changed): `connections identical`

And the five resizes made before the review (commit 985703b9) against the tip before them: `tools/t.sh bc2 sameconn.py
d44a29a1`, `.venv/bin/python tools/sameconn.py d44a29a1` and the same with `TRACE=eof`: `connections identical`, all three.

Round 22 (at 00915c6f): no findings that change a connection.

### Round 23 (full review), 2026-12-26: run 16, R16 for what `trace/eof.txt` draws in the east column x 10460-10760, y 16600-18540 (piece E2)

One fresh reviewer (Claude Fable 5.2) on commit 25fdcf83, with the brief of `/trace6845` for one re-read piece: the 22
channels by unit as claims, that nothing is undrawn, and the five resized shapes (commit c1c65e60) with what each must
still touch. Told to suspect: the five new edges (the tab into the plate, the two tabs between column and tie box, the
moved row against the node north of it); the west edge and the far ends of the other six load plates; every diffusion
in an open gap beside the VSS rail along its length (the strips west of it with their ends at the notches, the nodes,
necks and tabs east of it); `h_eq_r1_n`'s band under its tie box; channels 13 and 14's flanks; channel 1's two ends and
the box west of the rail at channel 2; the places `tools/wl_open.py` flagged that the tracer read as harmless; anything
undrawn. It made 17 images at 2.5-4.8x (`cache/scratch/bc2/review-23/`) and used `px.py`, `wl_edges.py`, `tla_r16.py`,
`railprof.py` and `sameconn.py`.

Findings, all geometry only (the reviewer's words: "no findings that change a connection"):

1. **The load plate `P 10660,16936:10714,16990` (channel 20) runs on south to y ~17002.** Confirmed (`wl_edges.py col
   10704 16905 17025`; `col 10690 16960 17025 --layers acid1b,metal1`: "Run 16", the table). Fixed: y1 17001. It does
   not reach the end pad (field y 17006-17018). Same net, same channel.
2. **Two poly caps of `ck_out`'s inverter end at x ~10715, drawn to 10708**: the L's bar and the load plate.
   Confirmed (`px.py row 18512`, `row 18412 10694 10724 2`). Fixed: x1 10715 in both. They end over field, west of the
   rail's edge.
3. **The VCC contact's box `D 10640,18360:10768,18394` is tan to y ~18408 under the rail**, edge line y ~18411; the
   reviewer called it less certain than 1 and 2. Confirmed in three shots (`wl_edges.py col 10746`, `col 10760 18340
   18440`; `px.py row 18403 10706 10776 3`). Fixed: `D 10730,18390:10768,18409` added. No poly over it; vcc as before.

An observation it left open, the net the same either way: `h_eq_r1_n`'s band under its tie box, (10625-10650,
17481-17496), a uniform dim zone, the same at the copy 1,215 px north; plain diffusion 12 px tall or the plate's bar end
lying on it inside the box. Written into "Run 16"; nothing marked.

Checked by the reviewer and found as drawn: all 22 channels (the tool's cuts in four shots and views at 4-4.8x of every
unit; under the rail the clean shot shows channels 8-13 and 1 as bright gate between tan flanks); the five resized
shapes, each at its edge lines and still joined as claimed; the plate of `eof_w16889` and its pad (10683,16889) one
poly, the pad into its tie box with no field in the band, the node and its tab one diffusion, field y 16850-16862 under
the rail between the node's band and the vss neck; channel 12's row ending at x ~10600 with field before the arm; the
box west of the rail at channel 2 diffusion in three shots; every flag of the brief harmless; y 17760-18360 eleven
drawn rows on eleven rows of the photo and only poly over field under both rails; nothing undrawn in five overviews.
Not checked: the overlap of poly and diffusion inside the tie boxes; the `?P`/`?D`/`?B` tie of `ck_out`'s inverter's
load; the rows west of x 10460; under the rails, chip 1's shots only.

The fixes of findings 1 to 3 (commit 3d5ac874) against the reviewed commit, run after `git diff --stat` showed the
edit:

- `tools/t.sh bc2 sameconn.py 25fdcf83`: `connections identical`
- `.venv/bin/python tools/sameconn.py 25fdcf83`: `connections identical`
- `TRACE=eof tools/t.sh bc2 sameconn.py 25fdcf83` (the file that changed): `connections identical`

And the five resizes made before the review (commit c1c65e60) against the tip before them: `tools/t.sh bc2 sameconn.py
77bf8e6c`, `.venv/bin/python tools/sameconn.py 77bf8e6c` and the same with `TRACE=eof`: `connections identical`, all three.

Round 23 (at 25fdcf83): no findings that change a connection.

### Round 24 (full review), 2026-12-26: run 17, R11 for `trace/eof.txt`'s 17 contacts in x 9000-11000, y 14050-18550 (pieces A to E)

One fresh agent (Claude Fable 5.2) at 851bc996, briefed with the five pieces' claims (each pad's own line and each metal
that passes it; the two rails as one metal each) and told to suspect: (10048,16172) east (25 px without metal in chip
2), (10005,16258) north and (10139,17690) west (a passing metal's corner 30-39 px off), the line into (9912,16391),
(10135,14695) east, (9094,14697) north, the 40 px leg into (10397,18427), a second metal or poly on a pad's empty side,
a through line that is two metals at a tap pad, and a cut of either rail. It looked at every pad at 4x in both metal
shots with every trace outlined, ran `tools/bc2_r11.py --clean` on all fifteen pads, and read the suspects at 1 px
(`textmap.py`, `px.py`) and in the stripped shots; 30 images, `cache/scratch/bc2/review-24/`.

**No finding that changes a connection; all 17 as drawn.** It agreed at each suspect: (10048,16172)'s sliver is
metal-coloured in both chips (chip 1 182/167/78 at (10064,16181)) and the second line is the poly box's outline in the
clean shot; ground between the corner and the ring north of (10005,16258); open poly at x 10110-10120 west of
(10139,17690) in both chips, no hole at the corner; the line reaches (9912,16391) (body bright to y 16370, a 6 px bar,
half-bright metal inside the pad in chip 1); chip 1 does show ground north of (9094,14697) (112-143 at y 14670-14674);
the leg into (10397,18427) is bright from y 18381 to 18404; `trunks`' line into (10439,17238) reads orange where it
crosses the row y 17290-17308 but keeps both edge lines; both rails one metal; both tap pads carry metal on both
sides; no pad has a second metal or a poly on a side the trace leaves empty.

Three things it reported, none a connection:
- **A write-up error** (confirmed, corrected in "Run 17", piece C): the notes said the clean shot on x 9890 is red over
  green by 12 or more from y 16320 to 16400; it is 2-22 at y 16322-16330. The column x 9903-9906 carries the claim.
- **The weakest evidence** (recorded in piece C): 22 px of the line into (9912,16391), y 16312-16334, with no body in
  either metal shot; continuity rests there on the clean shot.
- **Geometry only: the VCC rail's east edge** (confirmed: `px.py row` at eight rows, "Run 17", piece E). Drawn to
  x 9698, its edge line is x 9686-9690; the whole rail was drawn about 6 px east. Fixed: x 9636-9690 for this file's five
  pieces and `eof`'s piece. `tools/t.sh bc2 sameconn.py 851bc996`: `connections identical`;
  `.venv/bin/python tools/sameconn.py 851bc996`: `connections identical` (2580 nets, 5421 transistors, 0 errors,
  0 warnings before and after).

Not checked by the reviewer: the long runs between the pads, whether each contact exists, the extraction (no file had
changed).

Round 24 (at 851bc996): no findings that change a connection.

### Round 25 (full review), 2026-12-26: run 17's second batch, R11 for this file's ten contacts (pieces F and G)

One fresh agent (Claude Fable 5.2) at 40be28f8, briefed with the two pieces' claims and told to suspect: (10441,15650)
north (the clean shot's 20 px without protected colour), (10441,14955) and (10441,15172) as two metals meeting at a pad,
the gap north of (10441,15432), the foot at (10395,15000), (10395,14912)'s missing bright centre, a cut of the VSS rail
at y 15271-15284, and a second metal or poly on a pad's empty side. It looked at 4-6x in the metal shots, the clean
shot and the stripped shots of both chips, with `px.py`, `textmap.py`, `tools/tl5_tracks.py` and the extraction
(`tools/amr_at.py`); 13 images, `cache/scratch/bc2/review-25/`.

**No finding that changes a connection; all ten as drawn.** At (10441,15650) north it has metal between edge lines at
x 10430 and 10452 on y 15626 in both metal shots (187/149/71; 191/152/51) and the metal's two margin lines in chip 2's
stripped shot at y 15626 and 15630, as on the plain body, with the real gap at y 15411 as the control (they are absent
there); the clean shot's mark is irregular, covers half of the node row too and is absent from chip 1's fringed shot.
The gap north of (10441,15432) is real (ground at y 15408-15414 in both metal shots, the clean shot green right across).
(10441,14955) and (10441,15172) carry metal on both sides; no poly joins the rows to the pads between them. The VSS rail
is one metal at (10558,15258): both metal shots show metal at y 15272, where the clean shot is green, and the green
strip follows the box's outline round its corner. The other rail contacts and the three pads on x 10395 as claimed.

Two remarks, both confirmed, neither a connection:
- **A wording error**: the metal x 10441 crosses two poly rows between its pads (four edge bars), not four rows.
  Corrected in "Run 17", piece F.
- **Geometry only**: `eof`'s foot at (10395,15000) was drawn on y 14993-15007; its body is y 14995-15010. Moved 3 px
  south in `trace/eof.txt` (`M 10355,14654 y15003 x10392`). `tools/t.sh bc2 sameconn.py 40be28f8`: `connections
  identical`; `.venv/bin/python tools/sameconn.py 40be28f8`: `connections identical` (2580 nets, 5421 transistors,
  0 errors, 0 warnings before and after).

Not checked by the reviewer: `tools/unsure.py` (no trace change), `eof`'s metals beyond about 60 px from each pad, the
rows' east ends into the cells.

Round 25 (at 40be28f8): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-11-20)

- "Latch unit a", row `rc_l3` ("goes west, not followed"): the pad (10395,14912) is the south end of a thin metal x 10397 that comes from north of y 14570 (`eof` run 17, at 1.28x and by `tools/eof_mrun.py col 10395 14640 15030`; not read at high zoom).
- Not done 1 ("the metals at a's ... output pads ... x 10441 north of y 14940 ... x 10267 (output, north of y 15515). None is followed"): these three are followed (`eof`, pieces `in172`, `in390`): unit a's output `bc2_w15000` and enable `bc2_w14955` gate the NOR T at the top of this column (`eof_w15172`, the set of the latch behind the ripple counter's clock), and unit b's lower node `bc2_w15607` is one input of that latch's clear.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- The east column's VSS rail (`M 10568,15270 y15746 w=56` in `trace/bc2.txt`) runs on south as one metal to at
  least y 17590 (`eof` run 51; the reviewer agrees); `eof` draws y 17227-17590 of it. The stretch y
  15746-17227 is drawn by no one.
- An undrawn unit at about (10620-10780, 15750-15860): a depletion load from the VCC rail's contact box
  (10722-10775, 15782-15848), plate x 10685-10716, tie box (10622-10650, 15760-15790); its output is the track
  x 10808 (`cdp4_w10808`, `cdp4` run 12), which runs north into `tr1`'s gate row. Pull-downs not found.

## Corrections (coordinator, from the handoffs of `eof` runs 55-62, 2026-11-23)

- The table row of `bc2_w14955` ("south it runs to y 15398, jogs west along y 15386-15398 to the metal x 10398,
  which runs on south ...") and its Not done: the metal x 10398 is followed (`eof` runs 55, 56, 59): south to a
  corner (10398,15738), west to (10354,15738), south onto a pad (10354,15781), a poly hop to the pad
  (10354,15867) and the thin metal x 10353 / 10397 / 10441 to the output pad (10441,17168) of a NOR under the
  VSS rail x 10548-10598: **`bc2_w14955` = NOR(`rst_lat`, `ck_out`)** (firm; `bc2_w14955` is an alias). The
  port `bc2_w14955` M (10398,15440) in `ports.d/bc2.txt` is met.
- Copy b's enable `eof_w16040` ("it goes on south (metal shot continuous to y 15718 at least; not followed)"):
  followed by `eof` run 60 (piece `en432`) through the pad (10441,15650), corners (10441,15788), (10393,15788),
  (10393,15828), (10180,15828) to an end pad (10180,16128), whose row runs west (no driver yet). The port
  (10441,15665) is met.
- Copy b's data `rc_eq_r6` ("metal x 10353 from the pad south (not followed)"): followed by `eof` run 61
  (piece `d388`): corners (10353,15698), (10311,15698), (10311,15740), a pad (10268,15738), a poly hop to a pad
  (10268,15868), a metal x 10268 to an end pad (10268,16389), whose row runs east toward the rail column (no
  driver yet). The port (10353,15440) is met.
- R31: the lines `M 10441,15180 y15392`, `M 10441,15392 x10398`, `M 10398,15386 y15440` and the reading "not
  joined to copy b's pad" were confirmed on Fable by review round 72 of `eof`.

## Corrections (coordinator, from the handoff of `eof` run 70, 2026-11-24)

- The `bc4` part of the rail column: the unit at x 10420-10775, y 17630-17765 is `eof`'s piece `u17690`,
  `eof_w17734` = NOT `rst_lat` (firm; a weak load 24/94), on `rst_lat`'s branch row y 17682-17698; its output
  leaves west by a pad (10439,17734) and a thin metal x 10441 south (drawn to y 18010).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- "Latch unit a", row `rc_l3` ("goes west, not followed"), and the correction of 2026-11-20 above ("the south end
  of a thin metal x 10397 that comes from north of y 14570 ... not read at high zoom"): read and drawn by `eof` run 75
  (piece `rcl3`; review round 90). The pad (10395,14912) is the south end of a thin metal x 10391-10403 that arrives
  from the north (the pad's ring is closed on its west side: `cache/scratch/eof/r75_pad8.png`, 3.8x, four shots), over
  two poly rows of other nets (no contact), from a T (10397,14569) on the metal of the row counter's line L3. So the
  data of latch unit a is one net with `rc_l3` = NOT `tl4_w3113` (firm; an `@alias` in `trace/eof.txt` until the
  refresh), and `bc2_w14876` = NOT `rc_l3`. `ports.d/bc2.txt`'s line for the pad says so now.
- The thirteen-line bus: line 1 (y 14350) is drawn end to end by `eof` (piece `rcl3`: pads (9724,14351), (9422,14351),
  (8641,14350), (8293,14351), (7837,14351); poly under each group of wide metals), as lines 2 and 3 are by this block.
  Line 5 (y 14740) is `lc2_w8907`, the ripple counter's clear, since `eof` run 79 (it carried the label of latch B's data line, `lc2`'s w8450).
- Still open here: latch unit a's enable `bc2_w14955` and unit b's data and enable to their sources; the wide metals
  over the bus rows that no trace file has (this block's rails x 9462-9510, 9550-9598, 9638-9688 at y 14325-14375, and
  the VSS and VCC rails x 10548-10598, 10722-10770 north of y 14590).
- **A lead** (`eof`'s review round 90; not drawn): a wire of another net at (10100-10240, 14680-14760): a poly row
  y ~14688-14706 from the west on a pad with a contact at about (10140,14695), metal east to a corner near
  (10226,14700) and south on x ~10218-10234.
- The thin metal x 10484 beside the VSS rail column (AMB-060): `eof` run 79 drew its 38 px over the latch node's box
  (y 16977-17015) as `?M`; the metal is one net from the inverter `eof_w16213` = NOT `rst_lat` to `regs`' end pad, and
  on to latch B's data in the left-centre logic.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- the wire `bc2` called w15388 (port `M 10353,15440`, latch copy b's data) is R6's match `rc_eq_r6` (`eof` runs 61, 105; the alias is
  in `trace/eof.txt`, rename proposed for the refresh).
- `eof_w16040` (port `M 10441,15665`, copy b's enable) is followed by `eof` runs 60 and 106 to its source, an inverter
  of `ck_out` at 10486-10770 x 18358-18548: the wire `bc2` called w15432 = `eof_w16040` = NOT `ck_out` (renames proposed:
  the wire `bc2` called w15432, the bus line y 17866 -> `eof_w16040`; the second rests on Ambiguity 206's `?M` of `eof`).
- **The latch under the VSS rail x 9806-9862** (a mirrored copy of `tl1_ua`/`tl1_ub`) is drawn by `eof` run 107
  (x 9636-9940, y 15950-16470, 11 transistors): data `bc2_e15864`, enable `eof_w16040`, nodes `eof_w16477` /
  `eof_w16303`, clear `lc2_w8907` (its driver not found). The pad's poly of `bc2_e15864 P 9963,16062` is the latch's
  data row y 16077-16095. The E rail (VSS) and the M rail (VCC) are drawn on south by `eof` to y 16470 and y 16300;
  both run on.
- Still undrawn there: the unit south of the latch (x about 9690-9990, y 16460-16700; gate rows under the rail at
  y 16469-16482 and y 16687-16699, a wide plate x 9695-9788, y 16452-16518) that `eof_w16477` gates, and a VCC box
  (9640-9692, 16335-16388) with a contact (9665,16358) feeding a load west of the VCC rail (review round 127 of
  `eof`). `eof_w17000`'s thin metal from (10007,15960) is seen going on south on x 10003 to y 16195, a bend to
  x 10048 at y 16218, on south (not drawn).
- The master list's `bc2`, `bc3`, `bc4` row was cut to its status (2026-12-05); its history is in the journal.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- **The wire `bc2` called m16130 is `lc2_w8907`**, the ripple counter's clear (run 108; firm for the wire): driven from the north
  (port (9228,16100) `in` stands; port (9228,16160) is `out`: the metal runs on south to a tap pad (9227,16735) and
  a pad (9509,17689), drawn by `eof`). "North of here it turns west at y 15826" is right for 130 px only: the metal
  then runs north on the track x 9099 to line y 14742 of `bc1`'s 13-line bus.
- **the wire `bc2` called w15565, the clear of latch unit b, is `rst_c`** (run 108): from the pad (10135,14695), the east end of
  the poly row y 14696 whose west end is the pad (9092,14697); that row is drawn now.
- **The wire `bc2` called m15997, the enable of the pair under the W rail, is `eof_w16040` = NOT `ck_out`** (run 110): the port
  M (9312,16250) is met by `eof`'s metal, the bus line y 17866's second metal from the pad (9553,17866); the pair's
  equations read `eof_w16040` for it. The follower's route in the port's note holds.
- `bc2_w16035`'s second exit (port P (9345,16345), out) is the gate of `eof`'s inverter `u1` under the W rail and
  nothing else: no branch, no contact under the thin metal x 9357 (run 111). The pair and the latch `eof` drew
  607 px south of it (run 109) are a master and a slave on `bc2_w15739`.
- `bc2_w15739`'s thin metal x 9357 runs from the port (9356,15975) south over both latches to a pad (9357,17257),
  the gate of `eof`'s unit `u3` (`eof_w17290` = NOT `bc2_w15739`; run 112).
- **The wire `bc2` called m15867 is `eof_w17000`**, the output of `eof`'s inverter `u2` below the second latch (run 113, piece
  `m15867`: the port's "seen to about y 16190, then east ... not drawn" is drawn). So `bc2_e15864` = NOT
  `eof_w17000`, firm since run 128.
- **The wire `bc2` called p15781 is one net with `eof_w16560`, and `bc2_p15520` = NOT `eof_w15300`** (run 122; `ports.d/bc2.txt`,
  "poly row from the west": both rows meet `eof`'s ports at x 9160). The six-input NOR reads `bc2_w15739` =
  NOR(`bc2_p15520`, `bc2_w15042`, `bc2_w15216`, `cur_eq_q_n`, `eof_w16560`, `tc2_r5718`) (firm).
- `bc2_e15343`'s load at its south end is `eof`'s NOR `eof_w17427` = NOR(`eof_w17290`, `bc2_e15343`) (run 115).
- From review round 129 (run 109), **not edited here, to be read at the master's own place**: (1) the
  `?D 9438,16096:9462,16108` (the west strip's join to land 6) reads present in the copy 607 px south in three
  stripped shots and is drawn firm there: the master's is probably firm too. (2) The active area under the W rail
  is wider than the column `D 9458,...`: in the copy it runs west to x 9433 at land 5, at the node between gates A
  and B, at the node between D and E and at land 7, and the reviewer says the master reads the same at its D/E
  node (row 16234): geometry only (gate widths about 70, not 45-56). (3) The master has a blind poly stub with a
  box at (9390-9440, 16160-16190), undrawn.
- `ports.d/bc2.txt`: `vss` M (9488,16335), "the W rail, on south", is met by `eof`'s rail (run 109).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- `cur_eq_q_n`, an input of the NOR `bc2_w15739`, is the latched cursor match, active low (`cdp3`, 2026-12-17; marked only under one rail, AMB-046);
  `lc2_w9125` on `bc2_w15216` is the ripple counter's fourth or fifth output, chosen by R10's bit 5, and `r10_b6_q` (the inverter `bc2_e14955`) R10's bit 6 (`cdp2`).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "The strip `?D 10438,18800:10497,19005` can be firm": it is (`trunks` run 2, 2026-12-19). The two `vcc` ports at the ring are met (`padring` run 4).

## Corrections (coordinator, from the handoffs of 2026-12-26 and 2026-12-27: `bc4` runs 11-14)

- Ambiguity 10, `cap16b`'s join (`?D 9245,16922:9262,16942`): it reads joined: one bar of 5.8 px with no pink, in the middle of the 29 px gap between the thin metals x 9228 and x 9271, where the
  rows north and south have 14 px of dark with pink; chip 2's metal shot has the capacitor's body 3 px further east on the tab's rows. Not controlled against a gap bar across one certain diffusion, so
  left `?D` for a run of this block (R12; `notes/blocks/bc4.md`, "Run 11", Ambiguity 4).
- Ambiguity 17 and Not done: `bc4`'s six `?M` of the same wire are drawn `M` since `bc4` run 12, and `tools/bc4_r12_m.py --own --at bc2 --xw 9543 --xe 9564 --win 1 --d 20` reads this file's four
  (lines 820-828) with the same controls. Measured only, not looked at: a line of the metal's own on 42 of 53, 36 of 51, 47 of 49 and 55 of 55 rows in chip 2. The second is the copy of the stretch that
  chip 2 does not carry in `bc4` either.
- Geometry, measured, not edited (R102; `bc4` run 14): the M rail's piece `M 9642,17540:9694,18520` has its edge lines at x 9635-9637 and x 9689-9691 in both chips, so its east edge belongs at x 9686;
  `eof`'s `D 10490,16266:10618,16332` has a line at y 16250-16253 in four shots at x 10522, 14 px north of its drawn north edge (one column only).

### Round 26 (full review), 2026-12-28: run 18, R12 for the part's 20 `?` items (pieces A to D)

One fresh agent (Claude Fable 5.2) at 840b94bc. **The coordinating session started it from this run's brief
(`cache/scratch/bc2/brief-26.md`), unchanged, and sent its report back unedited**: the tracing agent of this run had no
Agent tool (the owner had agreed to this arrangement). Briefed with the four pieces' claims and told to suspect: field
between the finger and the strip under the upper tie (A1); whether the stem's tab and the row reach the inverter's
box, and the neutral patch in it as a contact hole (A2); the lower tab running on as a gate, and the box's join to the
block (A3); a break, a meeting of two metals, a pad or a contact of the thin metal over the three boxes, most of all
over A1, and the width of y 16186-16246 (B); the two ties in the open, each box's join to its strip or block (C1, C2);
a field strip in the gap on `cap16b`'s tab rows (D); the redrawn shapes touching or missing something. It looked with
`px.py` rows and columns at 2 px in five shots, `textmap.py --acid`, `eof_edgepair.py` over y 15800-16300, mosaics
against `tl1`'s three copies and `bc4`'s, mirrored comparisons of C1 and C2 with four or five uncovered copies, 1 px
profiles, both `sameconn.py` commands and `unsure.py --equations`; 14 images, `cache/scratch/bc2/review-26/`.

**No findings**, and no geometry corrections. Its checks, in short: A1 saddles at y 16016-16018 (136-146) and y 16028
(145) where an outline reads 35-60; A2 no field colour between box and stem (x 9566-9578) in any shot, the row red
over green through the box in chip 2's stripped shot, the greenish patch (166/172/124) no contact (both other stripped
shots solid, no pad: line spacing 26 against 25 at `tl1`); A3 a 4 px saddle at x 9548 (110-119) and open field south of
the box in three shots; B no break and no pad, chip 2 with both lines on 50 of 56 rows over A1 where two uncovered
copies have one line at a time, y 16186-16246 full width (about 5 rows, y 16235-16239, dark right across); C1 and C2
the same line sequence and depths as the copies in three shots; D one bar x 9248-9254 (8 px, lowest 60-79) against
10-12 px over the body and 16 px north and south.

**Not checked by the reviewer**: poly inside any box's entry band; a metal break confined to a box's wall bar (8-10
rows) over A1-A3; **C1's and C2's diffusion joins at their own place ("uncovered copies show a full dark band there, so
these rest on likeness to the covered copies")**; transistor sizes (`sameconn.py` does not compare them; the tracer
compared every transistor's place, W/L and gate before and after: identical); the plain framed area south of C2 (x
9786-9803, y 16270-16296), drawn only to x 9791 (older than this run; in Not done as geometry).

**After the round, on the coordinator's question about C1 and C2** (which rule lets a `?` be dropped): the tracer
read both again at 1 px and applied the guide's first rule, trap 17 and trap 24's test. C1 meets the test in three
shots and stays firm; C2 has one flank and went back to `?B`, `?D` as a recorded assumption ("Run 18", "The rule for
dropping a `?`"). Only `?` marks changed, so no further round: `tools/t.sh bc2 sameconn.py 840b94bc`: `connections
identical`; `.venv/bin/python tools/sameconn.py 840b94bc`: `connections identical` (2580 nets, 5421 transistors, 0
errors, 0 warnings before and after).

Round 26 (at 840b94bc): no findings.
