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

## Status

Current to run 2 (2026-12-24). One Status and one Not done: each run rewrites them.

- **Output driver** (`outdrv`, 23 copies, `trace/pads_out.txt`) and the **RES and LPSTB buffers** (`trace/pads_in_top.txt`): done.
  Re-read item R11 is done for `pads_out` (run 2, piece 1): each finger and the supply metal beside it at all 23 copies, as drawn.
- **Bottom-right input pads** (`trace/inprot.txt`, `trace/inrow.txt`): the strips, protection cells, node wires and all 40 bond
  pads are `padring`'s (2026-12-17 to 12-19). Every buffer equation is firm (`clk_n`, `clk_b`, `e_n`, `e_b`, `rw_a`..`rw_d`,
  `rs_a`..`rs_d`, `cs_a`..`cs_d`, `res_b`, `lpstb_b`). So "Not yet drawn: the strips ..." under Input pads no longer holds.
- **`inrow`, run 2**: R11 done (the six ground tabs and the rail's east end are one metal with the rail, as drawn). **The L arm
  of the R/W, RS and CS input gates is a gate** (R25): a second, wider pull-down in each input inverter, three transistors
  added, no equation changed. **Gate 0** (`rst_ck` = NOT `rst_a_n`; the "further inverter at the left end of the row"): its
  pull-down's outline is read and drawn firm (R92); the equation is still marked, now by one item, the 10 px band where the
  drain meets the load's tie box (`?D 13831,18356:13848,18400`; run 2, piece 4 and Ambiguity 1).
- **Data pads**: `notes/blocks/dpad.md` (done); the data pad section above is the first reading, kept as the record.

## Not done

1. **Gate 0's tie** (13836-13846 x 18352-18396): the one `?` item of `trace/inrow.txt`; not decidable from the views of run 2
   (piece 4). Next: look for a copy of the build (`tools/findcell.py 13722 18262 13890 18508`), or leave it for a sharper shot.
2. **R25, the rest**: the L arms or free ends of the first gates of the RES/LPSTB buffers (`trace/pads_in_top.txt`) and of the
   CLK and E buffers (`buf3f`, `buf2f` in `trace/inrow.txt`): what lies either side of each, by run 2's piece 5 method (an
   edge line crossing the poly, and one edge line on each flank with diffusion beyond).
3. **The horizontal part of the L in `ingrp`** is drawn as channel from x 14626 to 14662; whether the active area runs on under
   it to x 14689 is not read (width only, same transistor). Inverters b, c and d of each group have straight gates; their tie
   boxes were not re-read.
4. R21 (the data pad section's readings by colour) names this package; that section is superseded by `dpad`.
5. Geometry, not changed: `outdrv` draws gate G6's poly from x 765 where it begins further west; the rows' east ends under the
   band (x 1872 and 1885) are read on the master only, in the clean shot. `inrow`'s VCC band is drawn to y 18258 where its
   metal reaches y about 18275 at the CS group. Nineteen of the driver's copies were read by `tools/pads_r11.py` only.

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
