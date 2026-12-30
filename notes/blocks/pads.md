# Pad cells

## Output driver (`outdrv`, trace/pads_out.txt): done

23 instances: MA0-13, RA0-4, HSYNC, VSYNC, DISPTMG, CUDISP. Master is MA3.

- Pre-driver: two inverters in series under the inner VCC band. Input is a poly line
  from the core (`<pin>_drv_in`), first inverter output `<pin>_pu`, second `<pin>_pd`.
- Output pair: three pull-up fingers from VCC gated by `_pu`, three pull-down fingers
  to VSS gated by `_pd`. So the pad is the inverse of `_drv_in`.
- The pre-driver's ground reaches it through a wide diffusion tunnel under the pad
  neck (752-1027 x 3428-3568 on the master), because the VSS ring is on the far side
  of the pad from the core.
- The bond pads themselves are not in the cell: each pad sits differently relative to
  its driver. Only MA3's pad is drawn so far.

## Input pads

Bottom right (trace/inprot.txt, trace/inrow.txt):

| Pin | Path | Core-side nets |
|---|---|---|
| CLK | protection cell 1, then three-finger inverter, then two-finger inverter | `clk_n` = NOT clk, `clk_b` = clk buffered; `clk_b` leaves left along y 19070 |
| R/W | protection cell 2, then four inverters in a chain | `rw_a` = NOT rw, `rw_b` = rw, `rw_c` = NOT rw, `rw_d` = rw |
| E | protection cell 3, then three-finger and two-finger inverters | `e_n`, `e_b`; `e_b` goes up to the core in a wide poly line at x 16660-16705 |
| RS | protection cell 4, then four inverters | `rs_a` .. `rs_d` |
| CS | protection cell 5, then four inverters | `cs_a` .. `cs_d` |

In each four-inverter group the b and c outputs also connect to a large plain
diffusion rectangle (about 130 x 220 px), which looks like added capacitance.
One further inverter at the left end of the row (input from the core in poly,
output leaving left along y 18775) is not yet identified.

Top (trace/pads_in_top.txt):

| Pin | Path | Core-side net |
|---|---|---|
| LPSTB | left comb cell at 6380-6650 x 833-1280, then small inverter and two-finger inverter | `lpstb_b` = pin level, on the wire at y 1686 |
| RES | strip from the contact at 7880,1315, right comb cell, then the same two stages | `res_b` = pin level, on the wire at y 1730 |

Not yet drawn: the strips from the pads to the protection cells and from those to
the buffers, the two top comb cells, and the wiring below the buffer row.

## Data pad (D0-D7): in progress

**Superseded (coordinator, from the 2026-11-17 handoffs) by `notes/blocks/dpad.md`**, which traces the cell (AMB-003 closed). Several
readings below are wrong: rows G and K are the pull-up gate node, not VCC; H and J are VSS; I is
the pull-down node; the "green shapes" are field islands; the boxes at 18597-18632 x 7250-7298,
17835-17858 x 7440-7460 and strip 4's end are not buried contacts; "gate 7170" is a field strip
(items 3, 5 and 7 below). Kept as the record of the first reading.

Eight instances at dy = 0, 1735, 3470, 5054, 6637, 8242, 9847, 11452 from D0 (D0 at
the top, D7 at the bottom). Master rectangle 17600,5950:19200,7600. A median composite
of the eight (`tools/composite.py dpad ...`, view with `--comp dpad`) removes the etch
residue that hides the logic under the VCC band; raw metal of a clean instance
(`--shift 1,5054` for D3) shows where metal really is.

Read so far (D0 coordinates), all still to be confirmed by trace and extraction:

- Main fingers, top to bottom: A VCC (y 6757), B pad (6833), C VSS (6908), D pad
  (6983), E VCC (7058), F pad (7135). Gates between them at 6798, 6870, 6947, 7020,
  7097. A and E run on under the VCC band (x 17900-18200); C leaves to the right to
  the VSS ring.
- Right group below F (x 18740-19050): rows G' VSS (7215), H' pad (7290), I' VSS
  (7365), enclosed by one poly frame (strips at 7180, 7250, 7325). More pull-down
  fingers. The frame is fed from a poly bar at x 18684-18740 through three contacts
  on a metal column that comes from row I of the left group.
- Left group below F (x 18230-18660): rows G (7200), H (7275), I (7350), J (7425) and
  a three-contact row K (7517), with gate strips between them (T1 7237, 7312, 7386)
  joined into one spiral, and a separate strip P_y (7478) between J and K. Row G and
  row K are joined by a vertical metal at x 18228-18246.
- Left of the VCC band two metal straps collect the gate ends: S1 (x 17862-17883)
  takes the gates at 6798, 7020, 7097 and 7170, and S2 (x 17804-17825) the gates at
  6870 and 6947. So S1 is the pull-up gate net and S2 the pull-down gate net.
- Under the VCC band: three VCC contacts at (17977-18057, 7292) with a load block
  above (U', y 7225-7266) and below (L', y 7316-7359). Two poly lines enter from the
  bus-interface side: P_x (y 7399-7422, turning up at x 18170) and P_y (y 7465-7492).

Re-read from the clean shot of chip 1 with the eight-cell metal composite
(2026-11-14). Much more is now established, but the cell has more logic than the
"two lines in, two gates out" picture assumed, and it is still not traced. Parked
again (AMB-003); the facts below are the starting point for finishing it.

Established (D0 coordinates):

1. Straps. S1 (metal, x 17857-17882) collects the pull-up gates; S2 (x 17797-17822)
   the pull-down gates 6870 and 6947. Each also contacts a diffusion:
   - S1 at (17862,7208), box 17845-17887 x 7180-7247, and again at its lower end at
     (17855,7512), box 17840-17885 x 7495-7545.
   - S2 at (17815,7335), box 17800-17845 x 7310-7360, which extends right to x 17895.
   S1 crosses the line P_x at y 7365-7430 without a contact.
2. Line P_x. Arrives from the bus-interface side as poly along y 7378-7398, widens to
   a vertical piece at x 17855-17885 (y 7365-7430), runs right under the band along
   y 7405-7430, steps up at x 18160-18200 and becomes strip 3 (y 7380-7400, between
   rows I and J). At x 18635-18658 it turns up, runs to y 7228 and comes back left as
   strip 1 (y 7228-7250, between rows G and H), ending at x 18183. On the way it is
   tied to the right-hand end of row H by a buried contact (window 18597-18632 x
   7250-7298). Row H's metal (eight contacts) ends at x 18592 and does not reach the
   contact column.
3. Line P_y. Arrives along y 7460-7500, crosses the lower S1 diffusion box as a gate
   (y 7470-7492), runs right under the band and ends over row K with a buried contact
   at 18355-18387 x 7455-7500. So there is a transistor, gate P_y, between the
   S1-contacted diffusion below it and a diffusion above it (17840-17885 x
   7440-7468), which has a small buried contact at 17835-17858 x 7440-7460 to poly.
   Which poly is not resolved; if it is P_x this is a pass transistor from P_x onto
   the pull-up gate net.
4. Under the band. Poly bar U' (17920-18160 x 7227-7266) turns down at x 18140-18160
   and becomes strip 2 (y 7302-7322, between rows H and I, ending at x 18595). Bar L'
   is 17940-18112 x 7318-7355. A diffusion with three VCC contacts lies between the
   bars (17958-18092 x 7266-7318).
5. Two closed shapes with heavy outlines and green interiors, each crossing both
   bars: 17917-17945 x 7218-7368 on the left, and on the right 18097-18116 x
   7252-7368 joined to a box 18095-18200 x 7218-7258. In that box the end of U'
   (x 18160) and the end of strip 1 (x 18183) face each other across a 20 px green
   gap. The metal composite shows no gap in the VCC band here.
6. Row I's metal (three contacts) runs right along y 7335-7375 and up a column at
   x 18678-18722 whose three contacts land on the poly bar that feeds the frame gates
   of the right-hand group.
7. Rows: G VCC, J VSS, K VCC (three contacts). Row K with strip 4 over its top edge
   reads as a depletion load on P_y.

Not established: what the two green shapes are (item 5). Read as buried-contact
windows they tie U', L', strip 1 and strip 2 into one net, and then no assignment of
the rows gives a working circuit; so that reading, or one of items 2-4, is wrong
somewhere. Also open: where row H's metal goes at its left end, and what the frame
group does if row I is not simply the pull-down gate net.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- The DISPTMG driver's input `disptmg_drv_in` has its driver traced (`eof` run 27, 2026-11-20, firm): `disptmg_drv_in` = NOR(`eof_w17338`, `eof_w17168`, `eof_w17472`), a driver in the bottom-centre logic, by a wire with no tap. Geometry only, not changed: the input poly is drawn at x 5570-5595 from y 18912; the stripe in the clean shot is x 5578-5596 there (about 5 px east).

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- What feeds the sync pre-drivers: each input poly (`trace/pads_out.txt`) ends on a pad, (13214,2140) for HSYNC
  and (11458,2096) for VSYNC, whose thin metal comes from the small cell beside the die marking (x 11690-12080,
  y 2150-2800), drawn by `eof` run 92: `vsync_drv_in` = NOT `eof_w14708` (the VSYNC switch's line), and two inverters
  in series make `hsync_drv_in` from `tc1_ns3`. Geometry only, not edited: the `outdrv ... tag=vsync` instance draws
  the pre-driver's input poly south to about y 2155, where it ends on the pad at (11458,2096) (south edge y 2116;
  `eof` run 91). Joins nothing.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- `cudisp_drv_in` has its driver (`eof` runs 115-119): a three-input NOR under the E rail's south end of the
  bottom-centre logic (`cudisp_drv_in` = NOR(`bc4_e17127`, `bc4_w17127`, `eof_w17427`), marked by its load's tie),
  drawn to the pad (7730,18861) on the CUDISP driver's input poly. The join is by overlap at (7721-7742,
  18912-18920): `pads_out` has no port line for a driver's input. Proposed by the tracer: a port line for each
  `*_drv_in` poly end, so that the next such join shows in `tools/ports.py`.

## Corrections (coordinator, from the handoff of `r9c` run 3, 2026-12-27)

- Geometry, not changed: the RA0 pad driver's input poly (`ra0_drv_in`) is drawn on south to about y 2157, under RA1's metal at y 2142. The photos show it ending at its pad, about y 2113 (the clean
  shot down x 14937 is ground from y 2120). It joins nothing there.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- **The bottom input pads' protection** (`inprot`), and the order of the top inputs: the pad does not arrive in poly. It arrives in a diffused series strip that is one
  diffusion with the node; the frame is the gate of one grounded-gate transistor, tied to the VSS rail by a poly line round the cell; there is no buried contact (`padring`
  run 2, 2026-12-17; AMB-005).
- **RES**: from the contact (7879,1314) a diffused strip runs south, west along y 1554, north and west into the right cell's node (6726-6786 x 877-1272); the node's thin metal (x 6708
  south, east along y 1512, south on x 7879) feeds the buffer's contact (7879,1684). **LPSTB**: the tab ends on a box contact (6080,1553), a strip loops by
  (6085,1946) and (6323,1381) into the left node, whose thin metal feeds (7381,1684). The "comb cells" are one device pair: a poly plate on VSS over two active areas.
- All 40 pads are drawn (29 in `trace/padring.txt`). CLK's, R/W's, E's, RS's and CS's node wires are drawn to their buffers.
- `trace/inrow.txt`, geometry, not changed: the VCC band `M 13690,18130:17420,18258` covers 45-80 px of bare ground beside `busc`'s wide vertical (its top edge is y about
  18176 at x 16938, 18210 at x 17060) and runs to y 18277 at x 13760; the VSS rail has a tab at gate 0 (x 13734-13790, to y 18456; drawn by `padring`).

## Run 2 (2026-12-24): re-read items R11, R92 and R25 (in `inrow`)

Tracer: Matt Godbolt's runner, Claude Fable 5.2. Four pieces, one review (round 1, below). Tools as
`TRACE=pads_out,padring tools/t.sh pads ...` for the output driver and `TRACE=inrow,padring,busc tools/t.sh pads ...` for the
buffer row (`TRACE=pads` loads nothing: the package's files are `pads_out`, `pads_in_top`, `inrow`, `inprot`).

### Piece 1. R11 in `trace/pads_out.txt`: the output driver's seven contact rows (161 contacts = 7 x 23 copies). As drawn.

`tools/padjoin.py --file pads_out` lists every contact row of `outdrv`, because each is one long contact under a finger that
a second metal item touches. Trap 16's question at each is whether the second metal is the finger's own metal. Master (MA3):

| Rows (trace lines) | Second metal | Reading | Evidence (`px.py row Y X0 X1 4 metal,metal1`, both chips) |
|---|---|---|---|
| R1 (57), R3 (59), vcc | the inner VCC band (x 1591-1895) | **one metal** | y 3623 and y 3776: metal yellow right through x 1576-1592, where every other row has its gap (190-227/131-226 chip 2; chip 1 176-233, dim 116-164 at x 1576-1580 of R3 on a contact's ring) |
| R2 (58), R4 (60), R6 (62), pad | the finger bus (x 751-803) | **one metal** | y 3698, 3853, 4011: bus bright to x 808, the first contact's ring x 812-828 (bright centre 202-230 at x 820 in chip 1), finger beyond; no ground colour |
| R5 (61), R7 (63), vss | the strap `M 1500,3909:1582,4117` | **one metal** | `px.py col 1530 3930 4110 4`: bright (192-239) at y 3966-3978, 3994-4034, 4046-4058; the four dark bars (y 3958-3962, 3982-3990, 4038-4042, 4062-4066; 4-10 px) are the edges of the gate polys G5 and G6, which run on east under the strap to x 1950 |

And the places where a finger ends beside another net's metal, which is where a wrong join would be (all apart, bare ground
160/112-132/77-90 between two edge lines): R2 and R4 (pad) before the band, x 1576-1588; R5 (vss) before the band, x 1580-1590
(R5's metal ends at x 1575); R7 before the band, x 1560-1584;
R6 (pad) before the strap, x 1475-1480 (finger to x 1452, strap from x 1490); the bus (pad) and the west ends of R3 and R5,
x 812-824; the neck (pad) and R1's west end, x 948-956; R6 and the bus's foot above R7 (`px.py col 758|790|1200 4022 4072 3`:
open poly G6, orange 152-179/106-136/50-59, no metal; the poly begins west of its drawn end x 765).

**All 23 copies**: `tools/pads_r11.py` (new) makes the same fifteen cuts at every copy, each brought back into the master's
orientation, in both metal shots, and classes every 2 px as metal, bare ground, open poly or dark. Verdict (a gap: one chip shows
ground or poly for 4 px or more and neither reads as one metal; a join: one chip reads as one metal): **as the master at every
copy and every cut**, except cut W2 (bus into R2) at MA2, where chip 2 has a blemish on the first ring and chip 1 reads metal;
a 4x view of both chips there shows the bus and R2 as one metal. Where one chip does not show a gap's ground (chip 1 at fifteen
places, chip 2 at five) it is dark there, not metal, and the other chip shows the ground.
`tools/cellcheck.py outdrv --layer metal --bbox 1440,3590:1640,4150` scores MA11 at 78% bad blocks: the copy is as the master
(view with the trace outlined: the fingers and the strap within 5 px); the tool's number is not the trace's fault.

Corrected 2026-12-24 (review round 1): this section first said the clean shot is the same tan under metal over field and
over diffusion here. It is not: the tan under the strap and under the band is the rows' diffusion, which runs on east to
x 1872-1890 (field under the band's east edge is pink). The rows are redrawn (Review, round 1, finding 1).

### Piece 2. R11 in `trace/inrow.txt`: the six ground tabs under the VSS rail. As drawn.

Contacts (14786,18442), (14938,18442) and their copies at +628 and +1256: `M 14762,18425:14812,18466 # tab on the rail` covers
each, the rail `M 13707,18381:17480,18431` grazes it. The tab is the rail's own metal. `tools/textmap.py 14750 18400 14826 18474 2`
and, at all six, `px.py col XC-30|XC 18410 18446 2 metal,metal1`:

- 30 px west of the contact the rail is bright to y 18426, has one edge line y 18430-18436 and bare ground (140-166) from y 18438;
- on the contact's centre column the rail is bright to y 18418, then a dark line y 18420-18422, a lighter stripe y 18424-18428
  (chip 2 125-140/105-127/39-62, chip 1 109-186), a dark line y 18430-18434 in line with the rail's edge line, and the contact's
  bright centre from y 18436;
- the stripped shots (4x view) show the pull-down's diffusion box x 14770-14812, y 18420-18468 with the hole at about
  (14783,18445): the line at y 18420-18422 is the diffusion's top edge under the rail's metal (it is absent 30 px west, where
  there is no diffusion), the stripe is the rail's metal over the diffusion, and the line y 18430-18434 is the ring's top arc.

So from the rail's body to the contact's centre there are 16 px without a sample of ground, and the centre begins directly under
one 6 px line: there is no room for a rail edge, ground and a pad's edge (the gaps between two metals of this row and of the
driver cell are 16-25 px with their two edge lines). One metal at all six.

### Piece 3. R11 in `trace/inrow.txt`: the rail's east end, contact (17388,18395). As drawn.

`busc`'s arm `M 17400,18381:17518,18431` and the rail are one metal: `px.py row 18406|18420 17396 17524 4 metal,metal1` is metal
yellow in at least one chip at every x 17420-17512 (chip 2 has dirt at x 17484-17492, chip 1 at x 17496-17500), and the metal
turns north at x 17468-17518 and ends at x 17518. The 8 px dark line across the rail at x 17412-17418 is the east edge of the E
buffer's three-finger pull-down underneath (`px.py row 18420 17398 17430 2 ... acid1b`: tan 197/178/135 west of it, a dark red
line 82/43/37 at x 17414-17418, pink field east of it), not a break.

### Piece 4. R92: gate 0's pull-down (`rst_ck` = NOT `rst_a_n`). Outline firm; the tie's entry is the one `?` left.

Views at 2.5x and 4x in all four shots (13722-13890 x 18262-18508) and at 6x of the tie box; edges from
`px.py row|col ... 2 metal,acid,acid1b`.

- **The box is seen whole in all four shots** and is as it was drawn within 4 px: west edge line x 13732-13734 (rows y 18320 and
  18475), top y 18276-18278 (columns x 13742 and 13810), bottom y 18492-18494 (columns x 13775 and 13831; drawn 18497, now
  18493), the drain strip's east edge x 13834 at y 18470. Inside it is diffusion, outside field: chip 2's stripped shot has red
  over green by 10-21 inside (NE part, column x 13810, y 18288-18294; SW part, column x 13775, y 18478-18484) and by -2 to -15
  outside (x 13726-13728 at y 18320; y 18502-18508 below the box); the clean shot is green in the open parts and tan under the rail.
- **The L gate divides it**: upper leg x 13752-13778 in from the north, jog y 18341-18367 (edge lines; it was drawn 8 px south
  of that: geometry), lower leg x 13797-13822 out past the bottom edge. Under the rail (`px.py row 18406 13726 13892 4 acid1b`):
  ground diffusion tan x 13742-13790 with the contact, the leg channel-bright (240/168/116) x 13798-13806, the drain strip tan
  x 13822-13834, an edge x 13842-13846, field beyond. So source (west strip, and all south-west of the gate, with the contact
  (13760,18405)) and drain (the part north-east of the gate, which is the load's output side, and the strip x 13822-13834 east
  of the lower leg) are as drawn. The two `?D` are now `D`.
- **Not seen: where the drain enters the load's tie box** (the box x 13838-13878, y 18356-18400 east of the strip). Between the
  strip and the box's inside there is one dark band, x 13836-13846, 10-12 px, on every row y 18352-18396 in the two chip-2 shots
  and chip 1's metal shot (`px.py row 18352|18362|18374|18388|18396 13818 13887 3 metal,metal1,acid,acid1b`; chip 2 at y 18362:
  65, 40, 28, 31, 44, 57), with no sample of ground colour in it, and it lies in line with the strip's east edge line above the
  box (the load gate's west edge) and below it (under the rail). A band of that width is a tie box's ring where a diffusion
  enters and equally a box's side beside another feature's edge (traps 24, 42 and 46); the clean shot is dark over the whole
  box in the open and has the margin bar of the rail across it at y 18371-18375. The trace now says so: the box `B` is drawn
  to its own outline (west edge x 13838; it was 13834, which touched the strip by itself), and the 10 px between strip and
  box are `?D 13831,18356:13848,18400`. `tools/unsure.py --equations rst_ck` is DEPENDS as before, now on this one item.
  The other reading (no entry) leaves the load's gate and the output poly on no diffusion, which is no gate at all: the
  join is believed, on that ground only. See Ambiguities.

### Piece 5. R25 for the R/W, RS and CS input inverters: **the L arm is a gate.** Three transistors added.

The input gate of inverter a comes up from below (x 14664-14689), crosses the pull-down under the rail, turns west along
y 18352-18375 and north along x 14626-14650 to y 18288. The trace had the L "crossing no diffusion". It lies on the active area:

- **The active area's top edge crosses the arm.** `px.py col 14630|14638|14646 18292 18316 2 metal,metal1`: a dark line at
  y 18302-18306 across the poly's whole width (red 39-44, 42, 27-37 in chip 2; 40, 33, 33 in chip 1), where the poly is orange
  (160-183) above and below; the same at the RS and CS copies (`px.py col 15266|15894 18290 18316 3`: 40 and 38). No other line
  crosses the arm down to its corner (`px.py col 14638 18276 18384 3`: 164-183 from y 18312 to y 18372). The line is the top of
  the output's diffusion (it runs on east to the load's tie box) and it does not go on west of the arm in the R/W copy
  (`px.py col 14608 18276 18384 4`: plain from y 18284 to the rail).
- **Diffusion lies against both edges of the arm, one edge line each** (`px.py row 18312|18338 14594 14666 2 metal,metal1,acid,acid1b`):
  west x 14600-14616 plain, the poly's edge line x 14620-14626 (8 px), poly x 14628-14646, its edge line x 14648-14652, plain from
  x 14654. Chip 2's stripped shot has red over green by 16 west and 18-24 east (field here is 0 or below, diffusion 10-21: piece 4's
  controls). At the RS and CS copies (`px.py row 18338 15222 15290 4`, `... 15850 15918 4`) the west side is a strip of its own:
  field (red minus green 0 to -10), an edge line at master x 14606-14610, 12-16 px of diffusion (red over green by 20-26), the
  poly. Mosaics of the three copies at 3.2x in chip 2's two shots show the same outline: a strip up the west side of the arm from
  the ground diffusion under the rail to y 18303, whose top edge turns east across the arm. In the R/W copy the strip is one
  with the east end of the CLK buffer's ground diffusion (`D 14383,18283:14616,18475`), which is why it has no west edge there.
- The horizontal part: the output band's south edge is the poly's north edge line (y 18349-18352) and the ground diffusion under
  the rail is tan directly south of the poly's south edge line at x 14657 (`px.py col 14657|14676 18340 18386 3 ... acid1b`), salmon
  channel at x 14676 (the gate under the rail). One line each side again.

Drawn in the cell `ingrp`: `D 14606,18304:14662,18383` (ground strip | L gate | the output's corner). The extraction gains one
transistor in each of the three groups, gate `rw` (`rs`, `cs`), `vss` to `rw_a` (`rs_a`, `cs_a`), W/L 83/24, beside the 45/25
one under the rail: the input inverters' pull-downs are about three times as wide as drawn. **No equation changes** (`rw_a` =
NOT `rw` as before; `tools/sameconn.py`: connections identical, three transistors added in parallel). Full extraction 2,574
nets, 5,421 transistors (5,418 before), 0 errors, 0 warnings.

R25 also names the RES/LPSTB buffers and the CLK and E buffers: not read in this run (Not done).

### Ambiguities (run 2)

1. **Gate 0's tie, (13836-13846, 18352-18396)** (AMB-081): does the pull-down's drain strip enter the load's tie box? Readings: (a) it
   does, the band is the box's ring: `rst_ck` = NOT `rst_a_n`; (b) it does not: the load gate and the output poly touch no
   diffusion and `rst_ck` has no driver. Working assumption (a), marked `?D`. Would settle it: a sharper stripped shot of the
   box, or a copy of this build under a thin metal (none looked for in this run: `tools/findcell.py` with 13722,18262:13890,18508).
   The R/W, RS and CS inverters' ties (`B 14662,18299:14696,18331` and copies) are of a different shape and were not re-read.

## Run 3 (2026-12-27): re-read item R21 (boxes at a row's end and strips between two metals, in the chip-2 shots)

Tom Seddon's session, Claude Fable 5.2. R21's lesson is `dpad`'s: in the clean shot a bright-green box at a row's end was bare
diffusion beyond the metal, not a buried contact, and a strip between two metals that looked like poly was diffusion. Re-read
here in the chip-2 shots (`metal`, `acid`), with chip 1's beside them: every buried-contact box of the four files at every
copy (15 masters, 81 places), the ends of the output driver's rows, and every poly or diffusion drawn in a gap between two
metals. Tool: `tools/pads_r21.py` (a cell's rectangle at every copy, brought into the master's orientation: `tiles`, `cut`,
`pt`; `TRACE=pads_out`, `inrow`, `pads_in_top` or `inprot` names the file with the `@inst` lines). Measures used throughout,
from the guide: in chip 2's metal shot open poly is orange with blue under about 65, bare ground has blue 75-90; in the clean
shot under metal diffusion is tan (red minus green 16-24), field pink (33-65), poly over a channel 235-243 in red.

### Piece 1. The output driver's rows: **the two "turn-round" polys do not exist; R1, R3 and R5 run west under the pad's metal.** Geometry only.

What was drawn since 2026-11-14: R1 (supply) from x 962, R3 (supply) and R5 (ground) from x 832, and gates G2-G3 and G4-G5
joined by a poly strip x 808-828 round the west ends of R3 and R5, in the 25 px gap between the finger bus (pad, to x 803) and
the row's metal (from x 828). What the photos show, master and copies:

- **The strip is bare ground, not poly, in both metal shots.** (817,3772) and (817,3930), chip 2: 160-178/118-145/75-89 at nine
  copies (blue 75-89; two samples on dirt aside); poly in the same kind of gap, G2 and G3 at x 900 between two row metals:
  blue 48-58; bare ground at (1903,3700): blue 79-88. Chip 1 the same (blue 63-79 against 24-47 on poly). `tools/pads_r11.py
  --cut W3,W5` (run 2's tool, which classes the gap's pixels) prints a run of `g`, bare ground, 10-14 px long (with `p`,
  open poly, for at most 4 px at one edge) at 21 of 23 copies in each chip at W3 and at 22 and 18 at W5; the other copies are
  dark there (dirt, or the two edge lines merged), none reads poly. Control that the method sees a poly in such a gap in this cell: the four
  pre-driver polys where they cross the gap between the supply band and the thin metal (x 1904; y 3186, 3263, 3375, 3456) are
  orange at all seven copies read (blue 47-64; ground beside them at y 3220 and 3320: 73-89).
- **It is diffusion.** Red minus green in chip 2's metal shot: the strips 28-42 at nine copies; a gap between two metals over
  certain diffusion (the pre-driver's box in the gap x 1570-1591, (1581,3320)): 25-40; the same gap over certain field
  ((1581,3455) and (1581,3200)): 13-29, 16-23 at the first. Chip 2's stripped shot agrees (strip minus field +7 to +35 at each
  copy, diffusion minus field +5 to +24). The clean shot shows only the gap's dark bar there (trap 2).
- **Under the finger bus the clean shot is diffusion at every row's level, at all 23 copies**: (790,3772) and (790,3930) tan,
  red minus green +15 to +24 (red 186-201), as R1 under the neck ((800,3637), (900,3637): +6 to +21) and as R2, R4, R6 under the
  bus; field under the bus's west margin, (758,3772), is pink at fourteen copies (+33 to +47) and green or grey at the nine
  others, at none of them the rows' tan (red 108-179). Down the bus (`cut outdrv col 790 3600 4070`): tan alternates with six bands of
  235-243 in red (G1 3652-3666, G2 3728-3741, G3 3806-3820, G4 3885-3898, G5 3965-3977, G6 4044-4056): every gate crosses the
  diffusion there as it does at x 900 (234-240), and is 216-230 over the pink field at x 758. The rows' common west edge is
  one line x 765-770 from y 3620 to 4060 (`cut outdrv row 3772 745 875`).
- The gates end over field under the bus's west margin: along each (`cut outdrv row Y 715 800`, Y = 3660, 3734, 3814, 3892,
  3970, 4046) channel-bright from x 774, the edge line at 770, poly over field 742-765, the margin's line 738; in the metal
  shots bare ground west of x 745.
- R1's north-west corner is bare: the box x 772-842, y 3598-3625 has no metal in either metal shot ((806,3611): blue 77-88,
  red minus green +32 to +41 at nine copies: diffusion) and is bright green in the clean shot (open diffusion, trap 21). It was
  covered by a drawn metal. Under the neck R1's north edge is the line y 3596 and nothing crosses it down to G1 (3649).
  The gap between the neck (to x 940) and R1's own metal (from x 962) reads as the strips do (+29 to +35 at seven of nine
  copies, two on dirt); the clean shot is tan on both sides of its bar.

So the output pair is six straight gates across one block of seven rows, each row reaching from x about 772 to the band; the
pad's metal (neck and finger bus) lies over the west ends of R1, R3 and R5 without a contact (none on the bus between the
rows' own contact rows; none on the neck: the clean shot has no pits there). Drawn: R1, R3, R5 and the strips under G1-G5
from x 775; G1-G6 from x 745; the two turn-round polys removed; the pad metal `M 770,3600:941,3667` as the neck's run on
(`M 845,3600:941,3682`, into R2's metal) and the spread west (`M 751,3629:848,3667`), the bus from y 3629. Each pull-up finger is now W 1110
(1053, 1053 and 923 before), each pull-down 1097 (1040, 1040, 1097). G2-G3 and G4-G5 are joined by the bars under the straps
at the east end only, as G1 and G6 always were. No net and no transistor changes.

Also read: **the load-tie boxes** (`B 1787,3178:1820,3221`, `B 1787,3426:1820,3465`), under the supply band. In all three
shots an inverted U (box top y 3185-3189, legs x 1790 and 1815) inside the load gate's rows at all 23 copies (tile sheets of
chip 2's two shots): the output diffusion's tab under the load's plate. As drawn. Load U's gate ends at the line y 3205-3208
(five copies), with field between it and the pre-driver's box (north edge 3219) east of the tab; it was drawn to y 3220:
now 3206 (W/L 133/41, as load L's 133/42). **The rows' east ends**: beyond the band the ground is field. The green box
x 1940-1955, y 3670-3718 is the 12 px gap between the `_pd` metal and the pull-up strap; an olive patch under the `_pd`
metal at R3's level, (1927,3772), is the master's alone (174/160/83 there, pink at the other 22 copies as at R2's and R4's
levels): interference colour. As drawn.

### Piece 2. The RES and LPSTB buffers (`trace/pads_in_top.txt`): boxes as drawn; RES's link and both input stubs moved onto their bodies. Geometry only.

- Both boxes of `topin` lie in the open, so the chip-2 shots show them directly. `B 7325,1777:7358,1813`: the link's poly column
  (orange, 140/100/50, x 7330-7352) comes down from the north and ends on a box whose lines are heavier than a diffusion's own
  (22-37 against 50-65 for the field edges beside it: y 1784, x 7328, x 7356, y 1803), plain inside. `B 7346,1934:7399,1964`: at
  the east end of the load's block (126/99/50), lines x 7373 (32), x 7396 (26), y 1937 (27), y 1961, plain inside. Both copies
  agree line for line within 1 px (`cut topin ...`). Buried contacts, as drawn.
- **RES's link lies 22 px south of LPSTB's.** The poly from the first stage's box west to the second stage stood in the cell at
  LPSTB's height (y 1694-1716, north of the wire y 1731). At RES's copy that is bare field in three shots ((7748,1705):
  160/136/83 in chip 2's metal shot, red equal to green in its stripped shot), and the poly lies between edge lines y 1716 and
  1737 (163/107/61), from the box's column to x 7634, where it turns down. Drawn outside the cell, one per copy.
- **The two-finger inverter's input stub is at a different x in each of its four copies.** `buf2f`'s stub stood in the cell at
  CLK's place. At the two flipped copies here the poly that comes down to the fingers' bar is the link's west end: edge lines
  x 7135 and 7158 (LPSTB), x 7634 and 7656 (RES), 18 px west of the cell's stub. Drawn outside the cell.

### Piece 3. The input row (`trace/inrow.txt`): the eleven boxes as drawn; E's stub and contact moved onto their bodies. Geometry only.

- `ingrp`'s eight boxes at its three copies: each a heavy-lined box (lines 14-47 in chip 2's metal shot, a field edge 53-64)
  at the end of its poly, plain inside, the three copies within 2 px of one another on every line (`cut ingrp row|col`
  through each box; views of a's, b's and d's at 3.7x in four shots). a's and d's upper boxes are the same box (x 14666-14689
  and 15120-15143: the west line is double at d). As drawn.
- Gate 0's box and the boxes of `buf2f` (four copies) and `buf3f` (two) lie under the ground rail: a dark frame with a bright
  centre on the rail in both metal shots, a heavy-outlined box in the clean shot, the same lines at every copy (`buf2f`:
  x 14027-14031 and 14048-14051, y 18394-18405 and 18420-18427). Not the picture R21 is about (nothing here lies beyond a
  metal). As drawn. Gate 0's `?D` (AMB-081) is as run 2 left it.
- **E's copy of `buf2f`: the input stub and its contact lie 23 px east of where the cell put them** (edge lines x 16961 and
  16981 at y 18530, the pad's centre x 16973; the cell's stub, x 16938-16964, and `C 16950,18535` were on bare ground). The
  stubs and the three-finger inverters' output metals, which end on those contacts, are drawn outside the cells; the other
  contacts of the two pairs sit on their pads (centres within 3 px).

### Piece 4. The protection cells (`trace/inprot.txt`): as drawn.

The gate band in the 76 px gap between the rail and the node's metal is poly in chip 2's metal shot at all five copies
((14900,19050): blue 61-65); along the old "spine" (y 19134, the gap between the node's metal and the band) the fingers are
poly (blue 50-66) and the slot mouths bare diffusion (blue 81-89, red minus green +36 to +46), as `padring` run 2 redrew them.

### What the re-read rests on, and what it does not

Chip 2's stripped shot does not show poly under the supply band or the rail (fringes): there the boxes rest on their outline
in the two metal shots and the clean shot. Whether the diffusion is continuous across the two 21-25 px gaps (bus to R3 and
R5; neck to R1) rests on colour against two controls, not on an edge line being absent: the metals' own edge lines take up
all but 12 px of each gap, and chip 1's metal shot does not separate diffusion from field there (22 against 22), so the
reading is chip 2's two shots' and the clean shot's on either side (review round 2 says the same: a field sliver under about
6 px beneath a metal's edge line at x 803-808 or 826-832 is not excluded). A field gap there would leave R3 and R5 as drawn before for the nets (the pieces under the bus
would be loose islands between two gates); it would not change a connection either way.

## Run 4 (2026-12-28): re-read item R25, the rest (RES/LPSTB, CLK and E buffers)

R25 asks, for the first gate of each input buffer, whether a part of its gate poly that runs on past the drawn transistor lies on
a diffusion (trap 23). Run 2 did the R/W, RS and CS inverters. This run reads the other four buffers, each at its own place:
four pieces, two builds. **No connection changes; one outline and one poly corner are corrected in the cell `topin`.**
The measuring tool is `tools/pads_r25.py XC Y0 Y1` (a finger's centre line down a column: red of both metal shots, and chip 2's
stripped shot's red minus green on the centre line and on both flanks); the rest is `tools/px.py`.

### Pieces 1 and 2. The first stage of LPSTB's and RES's buffer (`topin`, both copies): the L is a gate, as drawn

The gate comes down x 7373-7397 across the ground rail, turns east along y 1886-1910 and south along x 7412-7438 to y 1974
(RES: 498 px east). The trace already had the L "round a pocket", cutting the pocket's diffusion; it is so in the photos:

- **No line crosses the arm between its corner and the pocket's south edge.** `px.py col 7424 1884 1984 3 metal,metal1,acid`:
  orange without a break from y 1893 to y 1953 (red 153-184 in chip 2, 131-169 in chip 1), one dark line y 1956-1962 (red 54-59;
  the active area's south edge), poly again to its end at y 1974. RES (`col 7922`): the same, line at y 1956-1962.
- **Diffusion lies against both edges of the arm.** `px.py row 1925 7310 7480 3 metal,metal1,acid,acid1b`: west of the arm plain
  ground from x 7328 to x 7403 with no line in it, the arm's edge line x 7406-7412, poly x 7415-7433, its edge line x 7436-7439,
  plain x 7442-7448, the pocket's east edge x 7454-7457, field beyond. Chip 2's stripped shot, red minus green (`px.py pt`): west
  of the arm +10, +15, +20 at (7380,1920), (7395,1925), (7360,1925); east +19, +21 at (7445,1925), (7445,1945); field -14, 0, 0 at
  (7475,1925), (7300,1905), (7480,1800). The clean shot has the west side bright green (open diffusion) and field khaki
  (156/143/97). RES: west +12, +10, +21, east +27, +31, field -19 and -3.
- **The east side is the ground diffusion under the rail, run on south.** In the clean shot the rail's protected south margin
  (y 1876-1890) is tan down to its end at x 7446 (192/170-176/130) exactly as at x 7358, where the output certainly crosses the
  rail's edge (188/171-177/128), and pink at x 7470 and x 7300, which are field (179/120/120, 185/111/118)
  (`px.py col X 1876 1900 1 metal,metal1,acid1b,acid`). RES: tan at x 7944 as at x 7856, not at x 7968. The metal shots have
  the rail's own edge line there in all four columns alike and decide nothing.
- **The west side is the output, and wider than drawn.** The trace had field between the load's strip (x 7325-7348) and the
  pocket (from x 7398) at y 1905-1936. It is one plain area from the outline at x 7319-7322 to the arm (the row above), diffusion
  by chip 2's red minus green. Drawn: `D 7346,1903:7400,1937`.
- The L's horizontal part: edge lines y 1884-1888 and y 1908-1912 (`px.py col 7402|7384 1884 1916 2`), poly between. It was
  drawn y 1889.5-1913.5; the path's corner is moved from y 1901.5 to y 1898. Ground (under the rail) lies north of it east of
  the column and the output south of it: a channel like the arm.

So the pull-down of each first stage runs round the L: `lpstb_n` = NOT `lpstb`, `res_n` = NOT `res`, as before; W/L in the
extraction 215/23 (197/24 before the two corrections). `tools/sameconn.py fab9e955`: connections identical, with the package's
files and with every file.

### Pieces 3 and 4. CLK's and E's buffers (`buf3f`, then `buf2f`): every finger ends free on field at both ends

There is no L in these cells: the gates are straight or hourglass fingers that leave the active area north (free ends) and
south (the bar that joins them). What R25 asks is whether either end lies on a diffusion the trace does not have.

- **North ends.** Down each finger's centre line (`tools/pads_r25.py X 18246 18300` for x 14438, 14484, 14580 at CLK and
  17236, 17282, 17378 at E): the supply band's edge line y 18260-18262, the finger's tip y 18264-18272 (orange, red 158-184 in
  chip 2), one dark line y 18274-18280 (the active area's north edge; it runs the length of the cell), and the finger over the
  active area from y 18282. On both flanks at y 18263-18268 chip 2's red minus green is -4 to -26 (field), and positive (10-24)
  from y 18282. Under the band's south margin the clean shot is pink from x 14370 to x 14630 at y 18252
  (173-198/117-134/120-128), on the fingers' lines and between them, against tan on the load's supply diffusion
  (190-195/165-178/123-133 at x 14310-14320) (`px.py row 18252 14300 14630 10 acid1b`; E: `row 18252 17170 17430 10`, pink
  from x 17200 to x 17410). No diffusion under the band there: the tips lie on field.
- **South ends.** `tools/pads_r25.py X 18452 18512` for x 14438, 14486, 14534, 14581 (E: 17236, 17284, 17332, 17379): one dark
  line y 18470-18476 across each finger (the active area's south edge), poly on to the bar's south edge y 18502-18508, field
  beyond. Between the fingers (x 14534) the active area's edge line and the bar's north edge line are one dark band y 18470-18480
  with no ground seen between them; the bar's south side is field at every x, so the bar gates nothing whichever way that band is
  read.
- **`buf2f`** (the second stage, same build with two fingers): the same at CLK (x 14113, 14160 north; 14113, 14186 south), at E
  (+2798) and at the two flipped copies by the top pads (free ends y 1990-1996 under the supply rail's edge, x 7126, 7173 and
  +498; bar y 1762-1786, x 7126, 7199 and +498): tip, one line, finger; field on both flanks of each tip; the clean shot pink
  under the band's or rail's margin beside every tip (`px.py row 18252 14060 14230 10 acid1b`, `row 18252 16860 17030 10`,
  `row 2012 7070 7240 10`, `row 2012 7568 7738 10`: 168-190/108-132/118-128; RES's row has a dark blot at x 7598-7608, clear of
  the fingers).

The active area's north edge line lies at y 18274-18280 where the cells' diffusions are drawn from y 18283: within the edge
line's width, not changed. Equations as before: `clk_n` = NOT `clk`, `clk_b` = NOT `clk_n`, `e_n` = NOT `e`, `e_b` = NOT `e_n`.

### Ambiguities (run 4)

None new. Not read: what lies under the poly of the column's foot at (7373-7397, 1890-1910) (the output is on its west and south
sides, so nothing depends on it).

## Run 5 (2026-12-30): re-read items R19 and R22 in the input row (`trace/inrow.txt`)

Region x 13690-17500, y 18130-18560, every trace file loaded. Two pieces, one review (round 4). No connection changed; five
pull-downs of the cell `ingrp` are wider than drawn (fifteen transistors with the copies).

**How open diffusion is told from field in this row** (calibration, `tools/t.sh pads px.py pt ... --r 3 all`):

| | chip 2 metal shot | chip 2 stripped shot (red minus green) | clean shot |
|---|---|---|---|
| drawn open diffusion: (14410,18350), (14085,18350), (14135,18450), (14410,18455), (13790,18315), (13755,18480) | 166-170 / 124-139 / 80-88 | 162-168 / 142-152 (+10 to +24) | anything: 132/138/106, 163/108/98, 107/164/88, 120/93/60 |
| field: (14260,18350), (13950,18330), (14260,18470), (14630,18470), (13950,18470) | 155-167 / 133-144 / 82-89 | 148-160 / 148-159 (-3 to +3) | 152-159 / 137-145 / 97-102 |

So chip 2's stripped shot separates the two here (trap 21's caveat for the bottom band begins south of this row), the metal
shot agrees (diffusion red 166-178 and red over green by 30-42, field 155-167 and 22-27), and **the clean shot's colour is no
guide in this row**: open diffusion is green, grey, pink or red-brown in it by the place, and under the VCC band and the rail
it has interference colours. `tools/opendiff.py 13650 18100 17520 18600` accordingly lists fringes under the band (0 % drawn)
and, in the open, only pieces of drawn diffusion (100 %): it is no test here in either direction.

### Piece 1. R19: every open area of the row scanned for undrawn diffusion. Six boxes found, all the south parts of drawn pull-downs.

Three scans, all with every file loaded, over x 13650-17520, y 18258-18600 (the band y 18130-18258 is metal throughout):

1. `.venv/bin/python tools/wl_open.py 13650 18258 17520 18600 --cal`: drawn open diffusion has s (its sum of the two shots'
   red minus green) 52 at the median, 36 at the tenth percentile; undrawn ground 24, 31 at the ninetieth. 29 `D-not-drawn`
   groups, all 2-15 px wide.
2. `.venv/bin/python tools/pads_r19.py 13650 18258 17520 18600` cuts each of those groups across at three places, at 1 px:
   the run of diffusion colour, what bounds it and what is drawn there.
3. `.venv/bin/python tools/pads_r19.py --sweep 13650 18258 17520 18600 [--core 5]`: a looser rule (chip 2's stripped shot
   red over green by 8 or more, not dark, not poly, not within 9 px of metal). **Control**: 88 % of the drawn open diffusion
   passes, 4.9 % of the undrawn ground 8 px or more from any drawn D or P. Before the fixes it listed 16 groups that hold a
   9 x 9 square; after them, with `--core 5`, 49.

What the groups are:

- **The pull-downs of the inverters a and d of `ingrp` run on south of the rail** (six boxes: R/W, RS and CS). The trace had
  each as `D 14606,18381:14719,18426`, the rail's width. Below the rail the box goes on: outline x 14637-14646 in the west,
  the gate x 14664-14689 across it, the output side x 14695-14725 down to the output's box and a strip of 6-8 px between the
  gate and that box below it, bottom edge line y 18476-18485 (views `g_a5.png`, `o_d5.png` at 5x in `metal`, `acid`,
  `acid1b`; `px.py row 18445|18465|18485 14600 14760 3 metal,acid`: red over green +8 to +28 at x 14648-14657 and
  x 14693-14726, field -4 to +4 at x 14621-14636 between this box and `buf3f`'s; `px.py col 14652|14698 18416 18494 2`:
  diffusion y 18440-18476). All three copies of each read alike (`tools/pads_r19.py` cuts; mosaic `mo_a.png`).
  **One box with the part under the rail**: down the west strip's centre chip 2's metal shot has the rail's own edge line
  and no more, 4-5 px under red 100 at x 14652, 15280, 15908 (a) and 15106, 15734, 16362 (d), as at x 14745 where field lies
  on both sides (4 px) and at x 14410 and x 14085, where `buf3f`'s and `buf2f`'s boxes certainly cross the edge (5 px each); where a diffusion ends at the rail's edge (x 14630: `ingrp`'s
  ground under the rail, field south of it) the dark is 10 px (`px.py col X 18422 18446 1 metal`). The clean shot agrees:
  a bar of about 5 px at the edge of the rail's margin at x 14652 (red 84), as at the certain crossings x 14410 and
  x 14085 (red 94-108), against 16 px at x 14630 (`px.py col X 18424 18450 2 acid1b`; trap 2, last paragraph).
  Drawn: `D 14646,18424:14727,18456`, `D 14646,18454:14707,18476` (a) and `D 15100,18424:15181,18456`,
  `D 15100,18454:15161,18476` (d). **W/L of a's and d's pull-down under the rail: 95/25, was 45/25** (a has its L arm besides,
  83/24, run 2).
- The other groups are not diffusion. (i) **Shoulders**: 1-9 px of diffusion colour directly east of an edge line (a poly's
  or a box's east edge), field beyond with no second line, the metal shot's red at field's level (157-165): chip 2's shots
  have red about 1 px west of green along rows (trap 46), so every east-facing slope reads red. All the tall thin groups
  (the E line's region x 16450-16720, the loads' east edges, the output polys). (ii) **Tints** in chip 2's stripped shot with
  no outline: the pockets between the loads of the RS group (x 15366-15452, 15541-15554, 15690-15719, y 18269-18371; view
  `g_rs_n.png`, 2.7x, three shots: plain ground between the plates, bounded only by the band's and the rail's edge lines)
  read +6 to +8 there where the same pockets of the R/W and CS groups read +2 to +4, and chip 2's metal shot is the same in
  all three (160/134/84; drawn open diffusion 167-171/131-135); likewise the ground beside RS's and CS's input polys below
  the row (x 15192-15337 and 15887-16004, y 18492-18599; views `g_rs_s1.png`, `g_cs_s1.png`).

**R19 for `inrow`: nothing else undrawn.** What the scans cannot see: anything under metal or within 9 px of it, and an
undrawn strip under about 10 px wide that lies against a drawn shape (piece 2 found two of those by the class map).

### Piece 2. R22: the pull-downs of `ingrp` against their edge lines. b and c have a foot; d's output strip stood under its gate.

- **b and c** (`D 14770,18423:14890,18462`, gate x 14817-14842): below the ground tab the ground side has a foot beside the
  gate, x 14799-14809 between edge lines at x 14788-14798 and x 14810-14818, down to a bottom edge line y 18486-18492; east of
  the gate a strip of 4-8 px of diffusion runs on south from the output between the gate and the output's box to the same
  line (`.venv/bin/python tools/wl_open.py 14752 18428 14902 18500 --map 3`; `tools/pads_r19.py --cut v 14807 18462 18496`:
  stripped red over green +10 to +15 at y 18470-18482, the metal shot 173-176/133-139; `--cut v 14848 ...`: +19 to +21 from
  y 18441 to 18482 without a line across; view `g_b5.png` 5x `metal`, `acid1b`; all six copies in `mo_b.png`). That the foot
  is one with the box under the tab is read in the clean shot, where the tab's margin protects the join: at x 14806 tan to
  y 18464 and a dip of about 5 px (red 69-84) at the margin's edge, against 9 px (red 46-56) at x 14780, where the box ends
  and field follows (`px.py col 14806|14780 18454 18494 2 acid1b`); the tab's own edge line hides it in the metal shots.
  Drawn: `D 14798,18460:14852,18484` and `D 14950,18460:15004,18484`. **W/L 61/25, was 39/25.**
- **d**: its output strip was drawn from x 15144, 1 px under the gate (x 15120-15145), which made a sliver of channel north of
  the rail (extracted 59/20). At y 18368 there are two edge lines between gate and strip in all three copies (x 15144 and
  x 15151; `tools/t.sh pads wl_edges.py row 18368 15095 15185 --layers metal,acid`), and field west of the gate: no channel
  north of the rail. Now `D 15153,18348:15173,18428`. In a the same cut has one line (x 14690): there the strip lies against
  the bar of the L, as drawn.
- **a's L, the horizontal part** (Not done 2 until now): no edge line crosses the bar between x 14627 and x 14685 in either
  metal shot or chip 2's stripped shot, at any of the three copies (`wl_edges.py row 18363 14610 14705`); the drawn channel
  ends at x 14662 on no line. Not changed: the bar has the output north and east of it and ground south-west, so the active
  area most likely runs on under it to x 14689, which would make one channel of the arm's and the rail's (same nets).
- Not re-read here: gate 0 (run 2, R92), `buf2f` and `buf3f` (run 4: finger ends and outlines); the north edge of a's and d's
  boxes under the rail's north edge line (drawn y 18381; width only, under 10 px).

**R22 for `inrow`: done** but for the bar of a's L.

### Ambiguities (run 5)

None new. The join of each south part to its box under the rail (a, d) or under the tab (b, c) rests on the width of the
dark at the metal's edge against a certain end and a certain crossing, not on a view of bare diffusion; if a part were an
island the transistor would be as drawn before (the nets are the same either way).

## Status

Current to run 5 (2026-12-30). One Status and one Not done: each run rewrites them.

- **Output driver** (`outdrv`, 23 copies, `trace/pads_out.txt`) and the **RES and LPSTB buffers** (`trace/pads_in_top.txt`): done.
  R11 done (run 2). R21 done (run 3). **R25 done (run 4)**: the first stage's L is a gate along its whole length at both
  copies (ground east, the output west), as drawn; the output's diffusion west of the arm was drawn too narrow (width only).
- **Bottom-right input pads** (`trace/inprot.txt`, `trace/inrow.txt`): the strips, protection cells, node wires and all 40 bond
  pads are `padring`'s. Every buffer equation is firm (`clk_n`, `clk_b`, `e_n`, `e_b`, `rw_a`..`rw_d`, `rs_a`..`rs_d`,
  `cs_a`..`cs_d`, `res_b`, `lpstb_b`) but gate 0's. R11, R21, R25 done. **R19 done for `inrow` (run 5)**: nothing undrawn in
  the open but the south parts of the pull-downs of `ingrp`'s inverters a and d, now drawn. **R22 done for `inrow` (run 5)**
  but for the bar of a's L: a and d 95/25 (were 45/25), b and c 61/25 (were 39/25), in all three groups.
- **Gate 0** (`rst_ck` = NOT `rst_a_n`): pull-down firm (R92); the equation is marked by one item, the 10 px band where the
  drain meets the load's tie box (`?D 13831,18356:13848,18400`; AMB-081; run 2, piece 4).
- **Data pads**: `notes/blocks/dpad.md` (done); the data pad section above is the first reading, kept as the record.

## Not done

1. **Gate 0's tie** (13836-13846 x 18352-18396): the one `?` item of `trace/inrow.txt`; not decidable from the views of run 2
   (piece 4). Next: look for a copy of the build (`tools/findcell.py 13722 18262 13890 18508`), or leave it for a sharper shot.
2. **The horizontal part of the L in `ingrp`** is drawn as channel from x 14626 to 14662; no edge line crosses the bar
   between x 14627 and 14685 at any copy (run 5, piece 2), so the active area probably runs on under it to x 14689 (width
   only, same nets; it would make one channel of the arm's and the rail's).
3. Geometry, not changed: the output rows' east ends under the band (x 1872 and 1885; R2's tan runs to the gap's bar at
   x 1905) are read on the master and four copies. `inrow`'s VCC band is drawn to y 18258 where its metal reaches y about 18275
   at the CS group. The driver's gates are drawn to x 745 from the master and one copy. The active area of `buf3f` and `buf2f`
   is drawn from y 18283 where its north edge line lies at y 18274-18280 (run 4). The north edge of the boxes of `ingrp`'s a
   and d under the rail (y 18381) is not read (run 5).

## Review

### Round 1: full review of run 2's batch (2026-12-24)

One fresh reviewer (Claude Fable 5.2), a full review of the five pieces at commit 4d666ee9, images in
`cache/scratch/pads/review-1/` (20). Told to suspect: in piece 5 that the arm lies on field between two diffusions, the west
strip's ends at each copy, the output's identity, the horizontal part; in piece 4 the box's class in the open and under the
rail, a path round the gate's ends, the move of `B`, the band; in piece 2 the 16 px between rail and centre; in piece 1 R5's
end by the band, the strap, the worst copies and the tool's cuts at turned copies.

What it checked: `tools/pads_r11.py` re-run (every verdict as claimed; MA2's W2 looked at, joined) and the master's profiles
(R1 and R3 metal at x 1575-1590, R5 with 8-10 px of ground before the band, the strap's four 6-8 px bars, open poly under the
bus's foot), the cuts at the turned CUDISP copy; all six tabs in both metal shots and the clean shot (the box tan to y 18462
with pits, no bar at the rail's edge, the ring's north side on the rail's edge line); the rail's east end (a 6-8 px dip that
runs on outside the rail; ring and green hole at the contact; the blemish is chip 2's); gate 0's outline at three heights, the
west strip, both ends of the gate; piece 5 at all three copies (the line across the arm at y 18301-18307 in both metal shots,
one 6-7 px edge line on each flank with diffusion beyond, +10 to +24 against -5 to -22 on field, the west strip outlined at
RS and CS and running into tan under the rail with no edge at y 18370-18374, the east strip one with the band).

Findings, all three **geometry only**, all confirmed and fixed in `trace/pads_out.txt`:

1. **The driver's row diffusions run on east under the VCC band**; the trace stopped R2 and R4-R7 at x 1465-1575. Confirmed
   (`px.py row 3700|3853|3933|4011|4090 1840 1900 4 acid1b`: tan to an outline at x 1872-1876 on R5, R6 and R7 with khaki and
   pink beyond, tan to x 1896 on R2 and R4; `px.py col 1574 3900 4140 6 acid1b,acid` in the open gap: R7's row green, red over
   green 10-13, the field south of it -7 to -13). So run 2's "the clean shot is the same tan under metal over field and
   diffusion here" was wrong: it is tan there because it is diffusion. Drawn: R2 and R4 to x 1885 (as R1 and R3), R5-R7 to
   x 1872, the strips under G1-G3 to 1885 and under G4-G6 to 1872. The six output transistors are W about 920-1100, not 500-740.
2. **The strap's body is x 1478-1567**, drawn 1500-1582: now `M 1485,3909:1567,4117`, and R5's finger to x 1575.
3. **MA11's copy was about 10 px off along y**: `tools/pads_r11.py --only ma11 --cut S,B7` puts the strap's bars and the poly
   under the bus's foot 10-12 px late; `@inst outdrv 2,13482` (it was 13493) puts them where the master's and MA12's are.

Proof that no connection changed, against the reviewed commit:
`TRACE=pads_out .venv/bin/python tools/sameconn.py 4d666ee9`: connections identical;
`TRACE=inrow .venv/bin/python tools/sameconn.py 4d666ee9`: connections identical;
`.venv/bin/python tools/sameconn.py 4d666ee9` (every trace file): connections identical.

Not decided by the reviewer either: gate 0's tie band (one 8 px line at y 18388-18408 with tan west of it, grey-olive at
y 18376-18384, no field colour: "leans joined, `?D` is right"); the horizontal part of the L east of x 14662. Not checked: the
other nineteen driver copies by image (they rest on the tool). Seen: at the CS copy bright metal reaches y about 18275 where
`inrow`'s VCC band is drawn to y 18258 (geometry; Not done).

Round 1 (at 4d666ee9): no findings that change a connection.

### Round 2: full review of run 3's batch (2026-12-27)

One fresh reviewer (Claude Fable 5.2), at commit `0d599556`, for the four pieces of run 3 (R21): the output driver's rows,
ties and row ends; the RES and LPSTB buffers; the input row; the protection cells. Told to suspect: whether the two strips
x 808-828 are really not poly at the copies, and diffusion and not field; whether any gate stops short of the rows' west edge;
the gap x 940-962; a contact of the pad's metal on R1 (two dark spots on the neck); the links' and stubs' ends at both top
copies and a contact where the wire y 1731 crosses LPSTB's stub; E's stub, contact and metal; any of the fifteen boxes being
plain diffusion or a transistor. 55 images in `cache/scratch/pads/review-2/`: the master and six strip copies at 4x, the other
copies on tile sheets at 1-2x and by `tools/pads_r21.py pt` and `cut`, `tools/px.py`.

Checked and found as drawn: the strips are not poly at 23 copies in both metal shots (chip 2 about 173/137/84 against poly in
the 20 px east gap 150/135/60) and are diffusion by chip 2's red minus green (+28 to +43, as R1's bare corner, against 0 to
+26 for field in gaps); the clean shot tan under the bus at R3's and R5's levels at every copy; all six gates across the edge
line x 770 at 23 copies; the gap x 940-962 diffusion-coloured with nothing in it; no pad contact on R1 (the neck's spots
differ between the chips, no pits in the clean shot at any copy); the corner bare at all copies; both load-tie boxes with the
tab entering at 23 copies, load U's edge y about 3205; field east of x 1895; both links, stubs and columns of the top buffers,
no contact where the wire crosses LPSTB's stub or column, field at both ends of each link; the four boxes there; E's and
CLK's stubs, pads and metals, `buf3f`'s input stubs; all eleven boxes of the row at every copy; the protection cells' band,
fingers and slot mouths at five copies in both chip-2 shots; `sameconn.py 4f8873e1`: connections identical.

Findings, both geometry only, both confirmed and fixed:

1. `M 845,3600:941,3667` (the neck) stopped at y 3667 where the metal runs on into R2's (y 3680). Confirmed: down x 870 both
   metal shots are bright 3652-3669 and from 3678, with one line at 3674, G1's south edge beneath (`tools/wl_edges.py col 870
   3640 3700`). Now `M 845,3600:941,3682`. The same net either way (the neck reaches R2 through the finger bus as well).
2. RES's copy of the box's column (`P 7329,1710:7353,1810` in the cell) stood 6 px above its link's top edge (y 1716).
   Confirmed (`tools/wl_edges.py col 7839 1700 1740`: ground to the line 1716). The cell's column now begins at y 1730 and
   LPSTB's top end (`P 7329,1710:7353,1734`) is drawn outside the cell.

Not checked by the reviewer: a field sliver under about 6 px beneath a metal's edge line beside the strips (chip 1 does not
separate diffusion from field there); gate 0's `?D` entry (AMB-081, as before); the top buffers' boxes in the clean shot
(muddy; read in chip 2's shots); `ingrp`'s c and d only at 2.1x; the protection cells' slots under the lower metal.

Proof that no connection changed, against the reviewed commit:
`TRACE=pads_out,pads_in_top,inrow,inprot tools/t.sh pads sameconn.py 0d599556`: connections identical;
`.venv/bin/python tools/sameconn.py 0d599556` (every trace file): connections identical.

Round 2 (at 0d599556): no findings that change a connection.

### Round 3: full review of run 4's batch (2026-12-28)

One fresh reviewer (Claude Fable 5.2), at commit `d5ebc802`, one full review of the four re-reads of run 4 (R25): LPSTB's
and RES's first stage (`topin`), CLK's buffers (`buf3f`, `buf2f`), E's buffers and the two flipped copies of `buf2f`. **The
coordinating session started the reviewer from the tracer's brief, unchanged, and passed its report back unedited** (the
tracing agent had no Agent tool in this environment; the user had agreed to this arrangement before the run). Told to
suspect: that the area west of the arm is diffusion and has no field strip of its own; that the east side joins the ground
under the rail; that nothing crosses the arm; a channel under the load's plate from the new diffusion; a missed contact or box
in the pocket; RES's copy differing; in the buffers, the line y 18274-18280 being a gap in the poly, diffusion under the band's
margin at the tips, the merged band between the fingers at the bar, the east end of `buf3f`'s active area, and the copies read
by measurement only. 12 images in `cache/scratch/pads/review-3/` (3.6x and 5x in `metal`, `acid`, `acid1b`), `tools/textmap.py
--acid` at 3 px, `tools/px.py`.

Checked and found as drawn: the area west of the arm one diffusion without an edge line inside it (green in the clean shot,
red over green by 10-22 in chip 2's stripped shot, field under 0), nothing across the arm from y 1912 to 1954, one line at
y 1957-1963, the end on field; the east strip's outline x 7453-7456 continuous from under the rail to y 1957 and the clean
shot tan at x 7446 to y 1888 where x 7470 and x 7310 are pink; no contact or box in the pocket, no channel under the plate;
RES's copy the same by overlay, text map and profiles. In the buffers: the line y 18274-18280 is the active area's outline (it
runs on east of the strap and turns down at x 14615); the strip the tips lie on is field in both chip-2 shots; the clean shot
pink under the band for x 14372-14624 and x 14050-14236; field south of both bars; east of finger 3 diffusion to y 18464, then
field; E's copies and both flipped copies the same. Three blemishes of chip 1 named as such: (14478,18252), (16983,18255),
(7602,2016).

One finding, geometry only, confirmed and fixed:

1. `buf2f`, south-west corner: `D 14054,18283:14223,18475` ran 14 px too far west below the rail, and the output poly's wide
   part was drawn from y 18512. Confirmed at all four copies (`px.py row 18455 14046 14096 3 metal,metal1,acid`, the same at
   +2798, and `row 1811` at the flipped copies): the poly column's edge line x 14049-14052, field x 14058-14064 (chip 2's red
   minus green -2 to -10; diffusion +12 to +17 from x 14079), the pull-down's west outline x 14067-14072; at y 18492 the poly is
   wide, edge lines x 14028 and x 14080 (`px.py row 18492 14020 14096 4`), and the column x 14062 is field down to y 18472 with
   a line at y 18476-18480. Now `D 14054,18283:14223,18432` and `D 14070,18430:14223,18475`, and `P 14038,18482:14076,18514`
   added. The same poly and the same nets; no channel made or lost (W/L of both fingers as before: 192/23, 203/25).

Not checked by the reviewer: whether the ground diffusion reaches the L's north edge under the rail's own edge line in
`topin` (width only); finger 2's line under chip 1's blob at (14478,18252) (chip 2's stripped shot shows no poly there);
north of LPSTB's flipped bar (y 1743-1752) chip 2's stripped shot is red over green by 10-26 west of x 7190, read as the
ghost of the wire above (both metal shots plain, the clean shot pink under the wire, RES's copy without a wire is field), not
independently controlled.

Proof that no connection changed, against the reviewed commit:
`TRACE=pads_out,pads_in_top,inrow,inprot tools/t.sh pads sameconn.py d5ebc802`: connections identical;
`.venv/bin/python tools/sameconn.py d5ebc802` (every trace file): connections identical.

Round 3 (at d5ebc802): no findings that change a connection.

### Round 4: full review of run 5's batch (2026-12-30)

One fresh reviewer (Claude Fable 5.2), at commit `987a960a`, one full review of the two re-reads of run 5 (R19 over the input
row, R22 for the cell `ingrp`). **The coordinating session started the reviewer from the tracer's brief, unchanged, and passed
its report back unedited** (the tracing agent had no Agent tool in this environment; the user had agreed to this arrangement
before the run). Told to suspect: that a south part is cut off from its box by an outline hidden under the rail's or the tab's
edge line; a second poly, a contact or another box on the new diffusion; a's box touching `buf3f`'s below the rail; the strip
between gate and box being field or the poly's flank; the boxes' bottom edges and the width of b's and c's foot; that "nothing
else undrawn" rests on text tools and four views (the other pull-downs of the row, the north edge of a's and d's boxes); the
two lines at d's gate; the copies, read by the tracer on mosaics and 1 px cuts only. 17 images in
`cache/scratch/pads/review-4/` (5x and 6x in `metal`, `acid`, `acid1b`; six `acid` tiles at 2x with every trace outlined),
1 px row and column cuts.

Checked and found as drawn: a's and d's boxes south of the rail at 5x in three shots, and the RS and CS copies at 5x in both
chip-2 shots (outline, gate crossing, strip between gate and box, bottom line y 18478-18482, the same at all six; no second
poly, no contact, no other box); field between a's box and `buf3f`'s (two outlines, x 14616 and x 14641, chip 2's stripped
shot 0 between); the join under the rail (chip 2's metal shot dark for 5 px at all six against 10 px at x 14630; the clean
shot with no outline before its margin bar at any of the six, where x 14630 has a separate line at y 18428-18432); b's foot
x 14797-14810 and strip x 14845-14851 in both chip-2 shots, the bottom line y 18486-18490 crossing the gate, the join under
the tab's edge from the clean shot (a shallow 3 px bar at x 14804 against a deep 8 px one at x 14780); d's two minima at
y 18368 (x 15143 and x 15151-15153, a lighter sliver between, in three shots) and field west of its gate north of the rail;
both `sameconn.py` runs; the row at 2x for an undrawn outlined area (none; the slivers at x 16450-16714 are shoulders of drawn
poly columns; the RS pocket reads field in both metal shots; the strips east of RS's and CS's polys have no second line).

One finding, geometry only, outside the lines run 5 changed; confirmed and fixed:

1. `buf3f`, `D 14383,18283:14616,18475`: south of the rail the pull-down's west outline is at x 14393-14396 (E's copy
   x 17191-17194), with about 10 px of field between it and the load's poly column; the D was drawn over that strip. The same
   error as `buf2f`'s of round 3. Confirmed (`tools/pads_r19.py --cut h 18455 14372 14402`: edge to x 14382, field x 14384-14390
   with chip 2's stripped shot at 0 to +7, edge x 14392-14400, diffusion from x 14402; the same at y 18445 and 18468 and at
   +2798; `--cut v 14386 18425 18485`: field from the rail's edge line to the bar). Now `D 14383,18283:14616,18432` and
   `D 14397,18430:14616,18475`. No gate there; W/L of the three fingers as before (192/23, 213/24, 215/24).

Not checked by the reviewer: whether an outline hides exactly under the rail's own edge line in chip 2 (the join of a's and
d's south parts rests on the clean shot and on the bars' widths); the sweep for undrawn areas was at 2x in chip 2's stripped
shot only; under the band y 18130-18258; b's foot under the tab itself; c and the copies of b by view only; the older
geometry of gate 0 and the L gates at 2x only.

Proof that no connection changed, against the reviewed commit:
`TRACE=pads_out,pads_in_top,inrow,inprot tools/t.sh pads sameconn.py 987a960a`: connections identical;
`.venv/bin/python tools/sameconn.py 987a960a` (every trace file): connections identical.

Round 4 (at 987a960a): no findings that change a connection.
