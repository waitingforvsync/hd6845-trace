# bc4: the bottom-centre logic south of `bc2` (9000-11000 x 16300-18550)

## Status

- **Everything in the region is drawn** (2026-12-17). `trace/bc4.txt` holds what runs 1-5 drew (2026-11-27): two decode
  lines of R8's bits 7,6 to their rows, the thin metal of `bc2_e15343` to its end pad, and the two NORs `bc4_w17127`
  and `bc4_e17127`. The region's logic is in `trace/eof.txt` (its runs 107-131: four latches of a chain on the W and E
  rails, the inverters between them, three NORs to `cudisp_drv_in`), with `bc2`'s capacitor `cap16b`. Whoever holds
  this claim corrects what `eof` drew here.
- **Runs 6 to 11 (2026-12-26; R12, R35, R96): sixteen boxes are firm, and no `?` item of `trace/eof.txt` is left in the
  region.** The second latch's three ties (run 6: `tl1`'s cells under a thin metal, read in chip 1's clean shot against
  `tl1`'s three firm copies), the fourth latch's three (run 7: the mirror image in the open, against `tl3`'s two firm
  copies), the three small inverters' (run 8), `bc4_e17127`'s load tie and the box of `cudisp_drv_in`'s NOR (run 9), the
  load ties of `eof_w17290`, `eof_w17427` and `eof_w16040` (run 10), and in run 11 the fourth latch's node box with its
  poly stub (T15) and the box at the south end of the second latch's lower node's upright (T14: one poly through an
  ordinary buried contact on a tab of diffusion). FIRM by `tools/unsure.py --equations`: `bc4_m17040`, `eof_w16522`,
  `eof_w16674`, `bc4_w17127`, `bc4_m17062`, `eof_w16652`, `eof_w16920`, `eof_w16562`, `eof_w16518`, `bc4_e17127`,
  `cudisp_drv_in`, `cudisp_pu`, `eof_w17290`, `eof_w16040` (= NOT `ck_out`, the latches' enable) and `eof_w17000` = NOT
  `eof_w16674`.
- **Run 12 (2026-12-26; R12, R41, AMB-065): the six `?M` of `bc2_e15343`'s thin metal are read at their own places and
  drawn `M`; `trace/bc4.txt` has no `?` item left.** The metal's two edge lines run on across five of them (a line
  that neither the clean shot nor the uncovered copy of the build has, but for the outline bars of what lies beneath:
  runs of at most 8 rows); over the sixth, the tie box of the latch's upper load, which is as wide as the metal, the
  reading rests on chip 1 (its lines, and the clean shot's protected centre). No pad, no hole ("Run 12"). `eof_w17427` = NOR(`bc2_e15343`, `eof_w17290`) is still INPUT?: the same
  wire has four `?M` in `trace/bc2.txt` (y 15840-16246, `bc2`'s region), over the same builds 608 px north.
- **Run 13 (2026-12-27; R53): no metal of the region is drawn through a gap or through a pad it does not reach.**
  Every flat metal of 40 px or less in x 9000-11000, y 16300-18550 (228 straight pieces, all files) had the two-chip
  test along its whole length and 30 px past each end (`tools/bc4_r53.py`): each stretch of 20 px or more without
  metal in both chips under drawn metal is a box or an edge that an earlier run read, a pad's ring, or one of two
  places read here (the thin metals x 9898 and x 9899 where they arrive at the pads of gate 2 and gate E'); the eight
  pads a line runs through have the ring and nothing else on both sides; R53's named suspects are gaps in the photos
  and gaps in the trace. Nothing changed for R53. Three shapes for R102 (geometry only): the E rail's step at
  y 17186-17230, and the M rail's two widenings over its lands at y 17206-17290 and y 17436-17500, drawn in
  `trace/eof.txt` after review round 14 ("Run 13").
- **Run 14 (2026-12-27; R102): the outlines.** The 105 strong flags of `tools/bc1_r16.py` on `eof`'s and `bc4`'s
  rectangles in the region were each cut again and looked at: 28 rectangles of `trace/eof.txt` redrawn to their own
  edge lines (3-14 px) and two added (the two latch columns' wider lower parts), the M rail's piece y 17312-17560
  redrawn, the other four rails as drawn. No connection changed. Sizes, second and fourth latch: gates A' 70/21 and
  B' 70/19 (were 70/18, 70/16), gate C' 53/21 and 51/21 (were 45/14) ("Run 14").
- Uncertain items left in the region: **T10**, the fourth latch's lower load tie (`?B 9772,16847:9802,16879`, `?D 9770,16857:9795,16869` in
  `trace/eof.txt`), back to `?` since 2027-01-01 by the owner's decision (R106): `eof_w16920` and `bc4_m17062` are DEPENDS by it, whatever
  the run sections below say. None in `trace/bc4.txt`; T14's tab onto `cap16b` is firm since `bc2` run 18.
- This file had no Status until run 6; its first line said "Nothing of this region's logic is traced yet", which had
  been out of date since `eof` run 109.

## Run 1 (2026-11-27), piece `dec`: two decode lines of R8's bits 7,6 to the rows they end on (wiring; no join, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 14:28 -0600. Views in `cache/scratch/bc4/d/`: `p142`, `p181` (the end pads, 7x,
metal over clean shot), `rowW`, `rowE` (the rows, 3.1x), `jog`, `jog_ov`. Connections unchanged against main
(`tools/sameconn.py`): both nets only grow.

- **`bc2_e15517`** (low for R8 bits 7,6 = 0,1). From `bc2`'s port (9142,16370) the thin metal x 9135-9149 runs
  south (`tools/tl3_thin.py 9133 9150 16360 17200 --thr 176 --min 8`: bars of 8 px only, at y 16473,
  16602, 16777, 16992, down to the pad's ring at y 17149-17166). **Not over plain field all the way** (review
  round 1; the tracer had written so): it crosses two diffusion rectangles, y 16477-16607 (`eof`'s
  `D 8908,16477:9254,16607`) and y 16782-16997 (x 9060 or less to 9255, drawn by no package), tan under the metal
  in the clean shot (190/168/126 against pink 181/116/122); the four bars are their edges. No contact on
  either (no dark stretch between the bars, constant width, flat tan without a hole). It
  **ends on a pad (9141,17171)**: a green hole
  in the middle of a salmon pad (9125-9158, 17155-17188) in the clean shot, ring and bright centre in the metal
  shot, bare ground south of the ring (view `p142`). The pad's poly row y 17160-17180 runs east
  (`tools/tl5_tracks.py rows row 9120 10210 8 17170`: poly from x 9128 to x 9456) under six thin vertical
  metals (x 9185, 9228, 9270, 9312, 9357, 9399) without contact (`h 17170 9150 9460`: no hole; the metals keep
  their width; no branch: `tools/eof_tee.py h 17160 17180 9165 9405`). Small dark dots on the row's edge at each
  crossing in the clean shot (about 8 px, at x 9148, 9190, 9230, 9272, 9315, 9357) are on the row above too
  (y 17120-17140) and have no pad: not holes. Drawn to x 9406 (port). Beyond, at x 9415-9460 against the west
  rail's edge, the row enters a structure that is not read.
- **`bc2_e15690`** (low for bits 7,6 = 1,0). From `bc2`'s port (10138,16300) the thin metal x 10131-10145 runs
  south (`tl3_thin 10130 10146 16290 16575`: no stretch dark in both shots) to a corner at y 16557-16571
  (`tools/px.py col 10160 16545 16595 3 metal,metal1,acid1b`), east to x 10182 and south on x 10174-10189
  (`tl3_thin 10173 10190 16575 17190`: nothing but the pad's ring at y 17147-17165 and y 17175-17190) to its
  **end on a pad (10181,17170)** (ring and bright centre in the metal shot; in the clean shot a mottled dark
  olive hole in the middle of a salmon pad (10163-10198, 17153-17186); bare ground south: view `p181`). The
  pad's poly row y 17159-17180 runs west under five thin vertical metals (x 10138, 10095, 10051, 10008 and
  9958-9972: review round 1) without
  contact (no hole: `h 17170 9930 10170`; no branch) to x 9954 (port). Beyond, at x 9860-9945 beside the east
  rail, it enters a structure that is not read.

So two of the three cursor-skew decode lines run as poly rows towards the two rails of the block below `bc2`,
both at y 17170: `bc2_e15517` towards the west rail (x 9463-9513, which runs on south from `bc2`), `bc2_e15690`
towards the east one. Believed, not read: that they end as gates there (review round 1: row A runs on in the
open to about x 9456, and the clean shot under the west rail at that height is field pink).

The third, `bc2_e15343`, is run 2.

## Run 2 (2026-11-27), piece `dec1`: `bc2_e15343` to its end pad (wiring; no join; 6 `?M`)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 14:46 -0600. Views in `cache/scratch/bc4/b/`: `s1`, `s2` (the metal from y 16370 to
y 17045 in both metal shots and the clean shot, 4x), `corner`, `pad`, overlay `ov_pad`, `end`. Connections and
equations unchanged against main (`tools/sameconn.py`; `bc2_e15343` stays firm: the `?M` lie beyond every drawn
gate of the net).

**`bc2_e15343`** (low for R8 bits 7,6 = 0,0). From `bc2`'s port (9551,16370) the thin metal (centre x 9552-9556,
10-12 px wide: measured on each bright segment) runs south past the gates east of the west rail and **ends on a
pad (9554,17518)**: a green hole (x 9545-9565, y 17508-17525) in the middle of a salmon pad (9530-9575,
17500-17532) in the clean shot; ring y 17497-17508 and y 17524-17536 round a centre in both metal shots
(`tools/px.py col 9552 17470 17560 3 metal,metal1,acid1b`; the centre is dim in chip 2, 99-153, bright in chip 1,
167-180); bare ground south of the ring at y 17538-17548.

- **`tools/follow.py` is wrong here**: it bridges from the pad onto another wire's horizontal metal
  (y 17550-17570, which has its own pad at about (9597,17558)) and reports a route "to y 17568, west to x 9358, north
  to y 17428". That is not this net; `bc2`'s notes and handoffs of runs 11-12 quote it as the follower's and
  should not be read as the wire's route.
- **No contact on the way** (tracer's test, each long dark stretch: the widest bright metal across it is
  14-20 px, never a pad's 34; of 120-140 clean-shot samples under each, 3-17 are hole-like, scattered at edges;
  views `s1`, `s2`: the clean shot under the metal is tan, salmon or pink, with framed "bottle" boxes at
  y 16455-16500 and y 16600-16650 and no hole).
- **`?M` by trap 27** (`tools/tl3_thin.py 9543 9562 16360 17575 --thr 176 --min 8`: dark in both metal shots
  for 14 px or more): y 16383-16418 (36 px), y 16449-16489 (41 px), y 16600-16614 and 16623-16638, y 16711-16747
  (37 px), y 16837-16858 and 16865-16879, y 16989-17026 (38 px). Six `?M` pieces; elsewhere bars of 8-13 px.
  What each lies over (boxes and node edges of gates that no package has drawn) is not read.
- The pad's poly is a column x 9524-9540 along its west side, y 17467-17546 (review round 2; the tracer had it
  leaving south-west only): south a 14 px foot that ends at y 17546 (field under the horizontal metal beyond);
  north to a rounded framed patch (9526-9540, 17466-17482), buried-contact-like, not read: port.

So all three decode lines of R8's bits 7,6 are followed to an end pad: `bc2_e15517` (9141,17171),
`bc2_e15690` (10181,17170), `bc2_e15343` (9554,17518).

### Ambiguities (run 2)

1. **Continuity of `bc2_e15343`'s thin metal over six dark stretches** (the `?M`). For: the metal keeps its line
   and width on both sides of each, and no hole lies under any. Against: the photos cannot show metal on a step
   (trap 27), and two stretches are 41 and 38 px long.
   **2026-12-26 (run 12): read at their own places and drawn `M`** ("Run 12": the metal's edge lines row by row
   against the clean shot and the uncovered copy of the build; its Ambiguities say what is not excluded).

## Run 3 (2026-11-27), piece `n17127`: the gate `bc2_e15517` ends in (3 transistors, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 15:02 -0600. Region x 9160-9700, y 17020-17250. Views in `cache/scratch/bc4/g/`:
`a_acid1b`, `a_metal`, `a_acid` (the gap west of the rail, 7x), `u_c`, `u_m` (the unit, 4.3x), `ld_acid1b`,
`ld_metal`, `ld_acid` (the load end, 8x), `west` (the rows' west ends, 7x), overlays `ov`, `ov_m`.

    bc4_w17127 = NOR(bc4_m17040, bc2_e15517)                    (firm)

**The first load of a cursor-skew decode line**: the output is low whenever R8's bits 7,6 are not 0,1
(`bc2_e15517` high) or `bc4_m17040` is high.

The unit has the build of `bc2`'s first two on this rail and is drawn as a copy of its cell
(`@inst bc2_wnor 0,2084`). Each part was measured here, not taken from the cell:

- **Gate rows** (`tools/px.py col 9376 17050 17200 3 metal`): poly at y 17077-17090, 17120-17133, 17164-17177:
  2,084 px below unit 1's three rows, each.
- **The column** in the gap between the thin metal x 9399 and the rail: its east edge line at x 9446-9449 in both
  metal shots across the upper row (`tools/px.py row 17090 9404 9466 3 metal,metal1`: 53-64 / 30-39 between
  poly at 128-167), the stretch below it (`row 17105`: 55-75), the stretch above the lower row (`row 17150`:
  57-75) and the lower row (`row 17170`: 57-65); absent on the upper arm (`row 17056`, `17060`: plain 150-174
  from x 9419 to x 9455, stripped red - green 16-27), on the lower arm (`row 17192`: plain 164-172 to x 9455)
  and where the strip leaves (`row 17128`: a frame line at x 9428-9434, plain from x 9440).
- **Lands** under the rail (`tools/bd2_umap.py 9446 17010 9530 17110 4 4`, `9440 17100 9530 17250 3 4`): above,
  y 17030-17068 with a contact (9478,17044); below, y 17188-17240 with a contact (9479,17210) (`padc`: hole,
  ring in both chips, each). Between them the rail lies over field (pink; a dark stripe x 9482-9494 down its
  middle is in the clean shot only, as further north).
- **Output**: the middle row's end in a framed box at the column (as unit 1's); the row runs west under the thin
  metals x 9399, 9357, 9312, 9270, 9228 without contact (`tools/tl5_tracks.py h 17127 9205 9400`: no hole; no
  branch) to a pad (9183,17127) (a green hole in a salmon pad (9165-9210, 17112-17140), ring and bright centre
  in the metal shot: view `west`); a thin metal x 9177-9191 runs south from the pad (`tools/tl3_thin.py 9177
  9193 17135 17480`: the pad's ring, then bars of 8-10 px; none north of the pad). Drawn to y 17200 (port).
- **Strip and load**: tan under the rail at y 17120-17132 (`tools/bd2_umap.py 9450 17106 9530 17146 3 3`),
  plain across the gap (`tools/px.py row 17127 9436 9660 4 metal,acid,acid1b`: blue 87-91, stripped red - green
  18-30), tan under the thin metal x 9545-9560, under a poly block x 9584-9628 (`col 9600 17085 17200 4`: poly
  y 17105-17189 with edge lines at y 17117-17121 and y 17145-17153), onto a land under the M rail
  (`tools/bd2_umap.py 9626 17090 9704 17170 3 4`: tan (9635-9690, 17122-17160); contact centred (9661,17143):
  hole, ring in both chips; review round 3 moved it from (9650,17150)).
- **Tie**: under the thin metal x 9545-9560 the strip's tan runs on south to y 17160, then a framed box
  (y 17162-17190) to which the block's bottom-left reaches (view `ld_acid1b`). **No contact of the thin metal**
  (`bc2_e15343`'s) there: it is not widened (17-19 px bright at y 17150-17158, none over the frame), the clean
  shot is tan without a hole; review round 2 judged this box (9551,17180) a pass-over independently.
- **The lower gate row is `bc2_e15517`'s row** (run 1; drawn on the 6 px to the cell).
- **The upper gate row** runs west under the same five thin metals without contact (`h 17084 9205 9400`: no
  hole; no branch) to x 9200, where it meets a poly column x 9178-9200 that comes from the north
  (`tools/tl5_tracks.py rows col 16980 17100 6 9189`: poly y 17052-17086; orange with an outline on its west
  and south in the metal shot: view `west`). **It ends on a contact pad (9183,17040)** (review round 3; the tracer
  had stopped the poly at y 17055 as a port "from the north"): pad 9166-9200 x 17023-17057, a hole in the clean
  shot and ring with a bright centre in both metal shots (`padc`), on which a thin metal x 9177-9193 from the north
  ends (`tools/tl3_thin.py 9176 9194 16700 17020`: bars of 8-9 px only down to the pad). Drawn to y 16990 (port):
  placeholder `bc4_m17040`.
- **Rails**: the wide metal x 9463-9513 is the west rail of `bc2` (it runs on south from there; its metal between
  y 16335 and y 17020 is not drawn) and the wide metal x 9642-9698 its M rail's line. They are labelled `vss` and
  `vcc` here by the gate's build, as in `bc2`: neither is followed to a supply.

## Run 4 (2026-11-27), piece `e17127`: the gate `bc2_e15690` ends in (3 transistors; 3 uncertain items, one tie)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 15:37 -0600. Region x 9680-10030, y 17000-17265. Views in `cache/scratch/bc4/e/`:
`a_acid1b`, `a_metal` (the gap east of the rail, 5.4x), `ld_acid1b`, `ld_metal`, `ld_acid` (the load side,
6.5x), `east` (the rows' east ends, 7x), overlay `ov_m`.

    bc4_e17127 = NOR(bc4_m17062, bc2_e15690)        (firm since run 9, 2026-12-26; it depended on the tie: Ambiguity 2)

The second load of a cursor-skew decode line, and the twin of `bc4_w17127`: the two NORs stand mirror-imaged
about the M rail's line (x 9663.5) and share its VCC land. The format has no mirrored instance, so every shape is
drawn from measurements here.

- **Gate rows** east of the rail (`tools/px.py col 9990 17040 17210 3 metal`): poly at y 17079-17090,
  17121-17130, 17163-17177: the heights of the west unit's rows.
- **The column** x 9884-9917 in the gap east of the rail (x 9810-9858): dark lines at x 9880-9883 (its rail
  side) and x 9916-9922 (its far side, in the open) in both metal shots on every row between the arms
  (`tools/px.py row Y 9856 9960 3 metal,metal1,acid` for Y = 17084, 17105, 17150, 17170), with plain ground
  between them reading diffusion on the stretches (y 17105: blue 77-86, stripped red - green 10-28; weaker at
  y 17150: 2-26, as in the master's lower stretch) and poly on the two gate rows (blue 49-68); west of the first
  line a pocket of field (y 17105, y 17150: stripped red - green -22..8) in which the two rows end with caps at
  x 9866; east of the second line field.
- **Upper arm**: at y 17060 plain from x 9868 to x 9913 with no line at x 9880 (172-175, blue 84-88, stripped
  red - green 17-22), from the land under the rail (`tools/bd2_umap.py 9796 17000 9880 17070 4 4`: tan
  y 17008-17066; contact (9842,17040): hole, ring in both chips).
- **Lower arm**: the land below (tan (9828-9880, 17188-17260), contact (9844,17205)) reaches east under a tab of
  the rail's metal (bright x 9862-9877 at y 17192-17198 in both chips, tan under it to x 9884:
  `tools/bd2_umap.py 9800 17180 9884 17264 4 4`); east of the tab's edge line (x 9880-9886) plain diffusion
  x 9889-9913 (stripped red - green 13-54). The 6 px under that edge line were drawn `?D`; review round 5 read
  them as joined on its own evidence, and they are firm now (Ambiguity 3, closed).
- **Output**: at y 17128 the column's rail side is plain (the strip leaving west), then a frame (x 9889-9901) and
  the box's interior, then poly from x 9925 east: the middle row's end in a framed box (9885-9923, 17114-17140),
  as in the west unit. The row runs east under the thin metal x 9958-9972 (salmon, no hole:
  `tools/tl5_tracks.py h 17127 9930 9995`; no branch) to a pad (10007,17127) (a green hole in a salmon pad, ring
  and bright centre in the metal shot: view `east`); the thin metal x 10008 runs south from it
  (`tools/tl5_tracks.py v 10008 16950 17260`: none between y 17066 and y 17122; metal from the pad south, with
  bars where it crosses the row of `bc2_e15690`). Drawn to y 17150 (port).
- **The upper gate row** runs east under the same thin metal (no hole: `h 17083 9930 9990`; no branch) to a pad
  (10005,17062) (a green hole in a salmon pad (9990-10022, 17045-17090); ring and centre in chip 1's metal shot,
  `padc`), on which a thin metal x 10008 from the north ends (`v 10008`: metal to y 17038, the pad's ring, no
  metal y 17066-17122). Drawn to y 17010 (port): placeholder `bc4_m17062`.
- **The lower gate row is `bc2_e15690`'s row** (run 1; drawn on from x 9954 to its cap at x 9866).
- **Strip and load** (`tools/px.py row 17130 9676 9892 4 metal,acid,acid1b`): west from the column plain
  diffusion across the gap (x 9868-9884), tan under the rail (x 9808-9860; `tools/bd2_umap.py 9796 17106 9870
  17146 3 3`: y 17121-17131), plain diffusion in the open west of the rail (x 9760-9800: blue 70-91, stripped
  red - green 17-29), under a poly block x 9700-9748 (`col 9722 17090 17200 4`: poly y 17102-17190 with edge
  lines at y 17114-17122 and y 17146-17150), to the VCC land under the M rail (tan to x 9684; the land of
  `bc4_w17127`'s load).
- **Tie**: in the open between the block and the rail a diffusion finger runs south from the strip
  (`col 9776 17110 17200 4`: plain, blue 82-88, stripped red - green 12-25, from y 17126 to y 17158) to a framed
  box (about 9762-9795, 17162-17192; interior plain at (9773-9781, 17174-17186)); the block's poly reaches the
  box's frame at x 9757 (`row 17180 9740 9806 3`). **What is inside the box is not resolved: `?`** (Ambiguity 2).
  *(2026-12-26: read in run 9 and drawn firm; "Run 9".)*
- **Rails**: the wide metal x 9810-9858 is the line of `bc2`'s E rail; `vss` by the gate's build only.

### Ambiguities (runs 3-4)

2. *(Closed in run 9, 2026-12-26: firm; "Run 9".)* **The tie of `bc4_e17127`'s load** (`?D 9766,17160:9790,17190`, `?P 9745,17174:9790,17189`,
   `?B 9762,17162:9795,17192`): a framed box where the mirror image of the west unit's tie belongs; nothing
   measured contradicts it, its inside is not read. Without it the load's gate has no connection.
3. *(Closed in review round 5: firm.)* **6 px of `bc4_e17127`'s lower arm** (x 9880-9888, y 17188-17202), under the
   edge line of the rail's metal tab.

## Run 5 (2026-11-27), piece `in2`: the two NORs' other inputs to their north ends (wiring; no join, no uncertain item)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 15:57 -0600. Views in `cache/scratch/bc4/n/`: `w_end`, `e_end` (the end pads, 7x), `w_row`,
`e_row` (the rows, 5x), `cand`. Connections unchanged (`tools/sameconn.py`): both nets only grow.

- **`bc4_m17040`**: the thin metal x 9177-9191 runs north from y 16990 (`tools/tl3_thin.py 9176 9194 16600 17000
  --thr 176 --min 8`: bars of 8-9 px only, at y 16777 and y 16992, the edges of the diffusion rectangle
  y 16782-16997 that it crosses: plain tan under it, no hole; the follower's "contact candidate" (9186,16887) is
  plain bright metal over plain tan with two specks in chip 2 only: view `cand`) and **ends on a pad
  (9184,16647)**: ring, bright centre, ring down the track in both metal shots and a green centre in the clean
  shot (`tools/px.py col 9184 16625 16700 3 metal,metal1,acid1b`), ground north of it. The pad's poly row
  y 16639-16659 runs east (`tools/tl5_tracks.py rows row 9190 9480 6 16649`: poly to x 9412) under the thin
  metals x 9221-9237, 9270, 9313, 9357 (four: review round 6) without contact (no hole: `h 16649 9210 9370`; no
  branch) to x 9372 (port). A 10 px dark spot on the metal at (9183,16926), in both metal shots, is not a contact
  (review round 6: opposite halves of the metal in the two chips, width kept, the clean shot uniform tan).
  Beyond, between x 9375 and the west rail, stands a structure that is not read.
- **`bc4_m17062`**: the thin metal x 10001-10014 runs north from y 17010 over field and, without contact, over a poly row y 16857-16872
  (review round 6; `tl3_thin 10000 10016 16730 17015`: bars of 10-11 px at y 16849 and y 16872, its edges;
  metal bright between them, salmon without a hole) and **ends on a pad (10007,16778)** (the same profile:
  `tools/px.py col 10007 16755 16830 3 ...`; a green centre in a salmon pad (9990-10025, 16762-16792): view
  `e_end`), ground north of it. The pad's poly row y 16767-16788 runs west under the thin metal x 9958-9972
  without contact (no hole: `h 16777 9930 9990`; no branch) to x 9930 (port). Beyond, at x 9870-9920 beside the
  east rail, stands a structure with a framed box that is not read.

**Believed, not read**: each of these rows is the output row of another unit of the same build on its rail (the
west one about 480 px north of `bc4_w17127`, the east one about 350 px north of `bc4_e17127`): in every unit of
this build traced so far the output leaves by the middle row to a pad and a thin metal going south, as here. So
`bc4_w17127` and `bc4_e17127` would each be the second gate of a pair on its rail. Nothing of those units is
drawn.

## Run 6 (2026-12-26): the second latch's three ties read at their own place and drawn firm (R12, R35)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 16:55 +0000. Re-read item R12 for the region (every `?` item: the
nets it joins, and the join read in a second shot or recorded as an assumption), and R35 for these copies of `tl1`'s
cells. Three boxes of `trace/eof.txt` (its run 109, piece `lat2`; `eof` is closed and the region's claim corrects its
file). No transistor and no net changed: `tools/t.sh bc4 sameconn.py bc8097a3` and `.venv/bin/python
tools/sameconn.py bc8097a3` both end `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings).

### What it establishes

- **The second latch is `tl1`'s pair of cells, not mirrored, at `tl1`'s master + (6857,12103)**, and the thin metal
  x 9547-9559 (`bc2_e15343`) lies where `tl1` has its thin metal W (x 2690-2703). `tools/t.sh bc4 findcell.py 9528 16583
  9640 16680 --min 0.6 --orient 0,m0,180,m180 --layer acid1b`: `-6857,-12103` 0.76, `-6857,-12710` 0.80, `-6856,-10758`
  0.81 (`tl1`'s master and its copies 608 px north and 1,345 px south), `0,-608` 0.94 (`bc2`'s pair); `findcell.py 9528
  16445 9640 16572` (the inverter's part): 0.87, 0.87, 0.88. `eof` run 109 copied the latch from `bc2`'s pair with that
  pair's marks; `tl1`'s three copies have had their ties firm since `tl1` run 9 (`notes/blocks/tl1.md`, "The load ties,
  read at their own places"), which gives three controls of the very build under the same kind of metal.
- **Traced, firm** (each reads as the three firm copies do, by the same command; numbers below):
  - T3, the upper load's tie (`tl1`'s `tua`): `B 9538,16599:9564,16627`, with the finger `D 9541,16603:9561,16631` from
    node X2's strip and the pad's top band's tab `P 9541,16597:9561,16621`. `bc4_m17040`'s load is tied to `bc4_m17040`.
  - T4, the lower load's tie (`tl1`'s `tub`): `B 9530,16722:9562,16742` (to its ring: review round 7), the tab `P 9532,16707:9544,16740` of gate C's
    row and the block's tip widened west into the box, `D 9536,16726:9557,16739`. `eof_w16674`'s load is tied to it.
    Redrawn to `tl1`'s geometry: it was a tab 26 px wide (`?P 9534,16707:9560,16743`) under `?B 9532,16721:9562,16748`.
  - T2, the inverter's tie and exit (`tl1`'s inverter output box, `B 2688,4350:2720,4374` there): `B 9548,16455:9568,16475`,
    the finger `D 9553,16469:9567,16507` from the node, the row's end `P 9538,16457:9556,16473` (to the pad (9420,16469))
    and the stem's tab `P 9562,16457:9582,16473` (the load's gate). `eof_w16522`'s load is tied, and the row carries it.
- **Equations** (`tools/unsure.py --equations`): `bc4_m17040` = NOT((`ck_out` AND `eof_w16562`) OR `eof_w16674`),
  `eof_w16522` = NOT `eof_w16562`, `eof_w16674` = NOT(`bc4_m17040` OR (`ck_out` AND `eof_w16522`) OR `lc2_w8907`) and
  `bc4_w17127` = NOR(`bc2_e15517`, `bc4_m17040`) are FIRM (the first three were DEPENDS with no reading without the
  uncertain items). Whole trace: 1,457 of 1,648 firm, 548 uncertain items (was 557).

### How it was read

By numbers (`tools/tl5_mat.py`, `tools/px.py`, and `tools/bc4_flank.py`, new: the line between a box and the diffusion
it may lie on against the same line on both flanks, at any copy). Red unless three numbers are given; "clean" is chip
1's clean shot. Views: `r6_w1.png`, `r6_ov1.png` (4x; too blurred to decide a tie; the overlay shows each box on its frame).

**T3** (`tl5_mat.py acid1b,acid r 9525 9577 2 16583 16641 2`, and `rg`; `px.py col 9549 16587 16637 2 acid1b,acid,metal,metal1`):

- The plate's top bar, salmon in the clean shot (200-229, red over green by 50-60), runs at y 16589-16597 from x 9543
  east without a break to the pad's band. The box hangs under its west end: top band y 16599-16609 (58-146), west
  outline x 9539-9541 (58-80), east outline x 9559-9561 (38-50), interior x 9545-9555, y 16611-16621, cream
  (176-200/153-174/126-130: no green hole; a contact's hole has blue 85-108, trap 26).
- **Its south side is open to node X2's strip**: `tools/bc4_flank.py v 4508 4532 2688 2696 2670 2677 2706 2711 --at
  6857,12103`: under the box the strip's top line is a saddle, lowest 122 at y 16625, where the same line reads 35-43
  west of the box (x 9527-9534) and 53-58 east of it (x 9563-9568). The same command at `tl1`'s three firm copies
  (`--at 0,0`, `0,-608`, `0,1345`): 144 against 33-38 and 54-57; 136 against 30-34 and 52-54; 127 against 35-40 and
  54-59. (`bc2`'s master, `--at 6857,11495`: 134 against 26 and 61.) **The flanks overstate the contrast** (review
  round 7): the west flank lies outside the thin metal's protected strip. A certain diffusion edge under the same
  metal on the box's own columns reads 82 (`px.py col 9549 16496 16510 2 acid1b`, the node's top edge at y 16504;
  `px.py col 9549 16651 16665 2 acid1b`, the strip's bottom edge at y 16659; `tl1`'s copies 77-103, the reviewer), so the
  saddle stands about 40 above an edge, not 65-85. It keeps the interior's tint right across (no pink, no green), and
  7-8 px leave no room for field between two outlines.
- Field west and east of the box: clean shot green over red by 37-50 at x 9525 and by 24-57 at x 9571-9575 (y 16609-16619).

**T4** (`bc4_flank.py h 2674 2708 4624 4630 0 0 4652 4660 --at 6857,12103`; `px.py col 9536 16703 16760 3 all`; `px.py row
16729 9518 9566 3 all` and `px.py row 4627 2661 2709 3 all`, `tl1`'s master):

- **The tab**: down x 9536, in the open west of the thin metal: the row's poly to y 16712 (chip 2's metal shot
  137-140/92-99/43-48, orange); 10 px of dark, y 16715-16724; poly on bare silicon at y 16727-16736 (chip 2
  95-125/69-93/44-64, less orange; chip 1 55-81/44-85/20-50, plain; chip 2's stripped shot 93-103/72-80/47-56); dark
  again, y 16739-16745; field from y 16748 (chip 2 139/128/71; the stripped shot green over red). Two dark bands with
  a plain centre: a poly ending in a buried-contact box (trap 24); nothing goes on south. `tl1`'s reads the same (its
  notes: bands y 4612-4624 and y 4636-4645, centre 119-148/100-112/65-77).
- **On the box's east side only a saddle lies between its interior and the strip under the thin metal**: along the
  centre rows y 16727-16733 the clean shot has the interior at 186 (x 9543), a saddle of 109 (x 9549), the strip at 197
  (x 9555) and a second saddle of 133 (x 9561). `tl1`'s master: 196, 113, 182, 133; its copy 1,345 px south: 211, 127,
  189, 137; `bc2`'s master: 189, 105, 193, 126. An outline of this unit reads 35-80 (the box's west outline here
  69-82 at x 9527-9533; green field west of it, 107/138/65 at x 9521); the reviewer's control under the metal, the
  same line 25 px south of the box, reads 80 against the saddle's 113 (round 7). **The second saddle is the ring's east
  line**: 140-143 at x 9561 on y 16727-16745 and no dip on y 16748-16751 (`tl5_mat.py acid1b,metal r 9539 9569 2 16715
  16753 3`), with chip 2's metal dark over x 9551-9563 on those rows only; the box is drawn to it, as `tl5`'s lower
  boxes are (its review round 4).

**T2** (`bc4_flank.py h 2676 2726 4358 4366 0 0 0 0 --layers acid1b,acid,metal,metal1 --at 6857,12103`; `px.py col 9561 16443
16513 3 all`; `tl5_mat.py acid1b r 9529 9605 2 16445 16513 2`, and `acid`):

- **Down the box's centre (x 9561)** the clean shot is pink field north of the box (186-190/127-136/119-122, blue equal
  to green), the top band at y 16452-16458, and **tan on the rows where the poly row lies** (y 16461-16470:
  191-200/162-169/120-128; salmon would be red over green by 50): a buried contact, the poly on the end of a
  diffusion with no diffusion north of it, as `tl1`'s notes read its copy (187-199/157-172/131-135). South of it the
  finger, x 9555-9567 between lines at x 9551-9553 and x 9569-9573, runs to the node with two saddles across it
  (133-154 at y 16473-16476, 150 at y 16488; the box's ring on the finger, as at T3).
- **Along the row** (mean of y 16461-16469) the clean shot reads, from the west: the row's end 197 (x 9541), a dip 121
  (x 9545), a bump 162 (x 9548), the box's west line 76 (x 9552), the interior 188 (x 9560-9562), the east outline 49
  (x 9572), the stem in the open from x 9578. `tl1`'s three copies by the same command: 181, 117, 155, 70, 194, 70;
  204, 121, 176, 81, 197, 53; 236, 111, 164, 65, 194, 51. `bc2`'s master: 178, 116, 154, 71, 190, 56. **Chip 2's
  stripped shot neither supports nor refutes the stem's tab** (corrected after review round 7; the first write-up
  called it the same as `tl1`'s): its bright patch is x 9552-9557 (160 at x 9554), 5 px west of where `tl1`'s copies
  have theirs (x 2699-2706, which is x 9556-9563 here), the box's real centre (9561,16466) reads 61-76 against 164-174
  at `tl1`, and the dark between patch and stem is 17 px (x 9560-9576, lowest 44 at x 9564, a bump of 84 at x 9572)
  against 10-12 px (`bc4_flank.py h 2692 2726 4358 4366 0 0 0 0 --layers acid`, with and without `--at 6857,12103`).
  What carries the east side is the clean shot (reviewer): one band of 8 px with no green where the north flank at
  the same x is green by 20-36, and red poly from x 9576 on the box's rows against x 9583 on the finger's row
  y 16483. The west side: poly tint through the dip at x 9545 (red over green by 47-51), a tan sliver at x 9547-9549
  with the interior's tint, nowhere blue equal to green; the line at x 9552 continues the finger's west edge.
- `tl1` draws this box with one poly through it from the pad to the stem; here the row's end and the stem's tab are
  two rectangles that both lie in the box. The same net either way.

### Ambiguities (run 6)

1. **Not seen at any of the three: poly through the box's own band** (10-12 px of dark between a poly and the box's
   centre). That is the standing of every buried contact in these photos (`tl1`, `tl5`, `tla`).
2. **T3's and T4's entries rest on chip 1's clean shot and on `tl1`'s copies.** Chip 2's stripped shot is dark over
   the whole of T3 (interior 77-98 where `tl1`'s copies read 160-190), and under the box the strip's top line reads
   38-62 there against 37-40 and 26-28 on the flanks: it does not show the saddle that it shows at `tl1` (82-104 against
   23-41). Chip 1's fringed stripped shot (`--layers acid1`) is dark over the box too (51-94) and has the line at 62-69
   under the box against 28-38 and 12-20 on the flanks: a saddle, weaker than `tl1`'s (103 against 18-23). Chip 2's
   metal shot has the thin metal dark over the boxes (AMB-065). `tl5`'s lower ties and `lc1`'s copy stand the same way.
3. **The thin metal over the three boxes** is `bc4`'s `?M` (lines 39, 41, 43 of `trace/bc4.txt`): not read in this run.
   No contact: each interior is cream or tan in the clean shot with no green hole.
4. T4's geometry was changed (tab 12 px wide at the box's west side, the box x 9530-9562): the 26 px tab `eof` copied
   from `bc2`'s pair covered the whole box. `bc2`'s master still has that shape (`trace/bc2.txt`, its Ambiguity 15).

## Run 7 (2026-12-26): the fourth latch's three ties read at their own places and drawn firm (R12, R35)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 17:59 +0000. Three boxes of `trace/eof.txt` (its run 114, piece
`lat4`), nine `?` items. No transistor and no net changed: `tools/t.sh bc4 sameconn.py f4e88040` and `.venv/bin/python
tools/sameconn.py f4e88040` both end `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings).

### What it establishes

- **The fourth latch is `tl1`'s pair of cells mirrored**: x = 12472 - (master x), y = (master y) + 12233. Its three boxes
  lie **in the open** (no thin metal: `tools/busl_items.py 9755 16575 9805 16885 --layer M`: none), so the clean shot does
  not read them (trap 28) and run 6's test does not apply. The firm copies in the open are `tl3`'s latches A and B (`tl1`'s
  master + (1041,-1128) and + (1041,478); `notes/blocks/tl3.md`, "The west column's load ties, read at their own places").
- **Traced, firm**:
  - T8, the upper load's tie (`tl1_ua`'s): `B 9768,16731:9794,16766`, the tab `P 9774,16725:9790,16753` of the pad's top
    band and the box's ground `D 9774,16741:9790,16762`, one with node X2's strip. `bc4_m17062`'s load is tied to it.
  - T10, the lower load's tie (`tl1_ub`'s): `B 9772,16847:9802,16879`, the tab `P 9780,16837:9796,16869` of gate C's row
    with its corner `P 9791,16865:9803,16878`, the ground `D 9770,16857:9795,16869`, one with the block. `eof_w16920`'s load
    is tied. The tab was `?P 9772,16837:9798,16873`, 26 px wide.
  - T9, the inverter's tie and exit: `B 9761,16586:9781,16606`, the finger `D 9764,16599:9776,16637` from the node, the
    stem's tab `P 9748,16587:9769,16603` (the load's gate) and the row's end `P 9772,16587:9794,16603` (to the pad
    (9899,16601)). `eof_w16652`'s load is tied, and the row carries it. It was drawn 3 px east of its frame.
- **Equations** (`tools/unsure.py --equations 'bc4_m17062$|eof_w16652$|eof_w16920$|bc4_e17127$|eof_w16518$'`):
  `bc4_m17062` = NOT((`ck_out` AND `eof_w16518`) OR `eof_w16920`), `eof_w16652` = NOT `eof_w16518` and `eof_w16920` =
  NOT(`bc4_m17062` OR (`ck_out` AND `eof_w16652`) OR `lc2_w8907`) are FIRM (each was DEPENDS with no reading without the
  uncertain items). `eof_w16518` = NOT `eof_w16477` (T11) and `bc4_e17127` = NOR(`bc2_e15690`, `bc4_m17062`) (T12) still
  DEPEND. Whole trace: 1,460 of 1,648 firm, 539 uncertain items (was 1,457 and 548).

### How it was read

By numbers. `tools/bc4_cmp.py LAYERS r X0 X1 2 Y0 Y1 2 --at 1041,-1128 --at 1041,478 --at 12472,12233,0` (new) prints one
rectangle of the master at latch A, latch B and this latch as matrices in the master's order, so that a feature stands
in the same column and line at each. Red, 3x3 means; "A" and "B" are `tl3`'s copies. Views: `cache/scratch/bc4/r7/ov_all.png`
(5x overlay on chip 2's two shots: each box on its frame), `t10_q.png` and `t10_qA.png` (4.8x, four shots: too blurred to
decide anything, and they show chip 1's fringed shot as blots of colour at this latch).

**T8** (`bc4_cmp.py metal,metal1,acid r 2668 2722 2 4484 4542 2 ...`), chip 2's metal shot; A's value after each:

- The bar y 16719-16729 (161-170; 163-169), one band y 16731-16739 (lowest 30-37; 30-37), the centre x 9776-9788,
  y 16741-16751 (167; 167), an east outline x 9792-9796 and a west outline x 9766-9772; west of that a cell of field
  x 9756-9764 (158; 154: (9760,16747) 155/143/76, 168/146/82, 134/141/58 in chip 2's metal, chip 1's metal and chip 2's
  stripped shot) and then the plate's own line at x 9754. Nothing leaves the box west or east.
- **The flank test** (trap 24, R61). The strip's north edge is one heavy line at y 16757 on both flanks of the box (x
  9798-9804: 32-39; x 9754-9764: 20-37). Under the centre that line is at half depth (y 16755-16757: 51-57; A 66-76
  against 42-58 and 28-46), and south of it the box's ring goes on **inside the strip** as a U: a lower cell y 16759-16763
  as wide as the box (93-103; A 100-126), legs at x 9794 (60) and x 9766 (63), bottom y 16765 (67-83; A 74-78), plain
  strip from y 16767-16769, where the flanks are plain from y 16763. Chip 1's metal shot and chip 2's stripped shot
  show the same (chip 1 about 3 px further north: bar 62-74, cell 74-88, dip 55-68; stripped 40-63, 105-118, 77-89).
  A box that ended short of the strip would have the strip's line right across at full depth.

**T10** (`bc4_cmp.py metal,metal1,acid,acid1b r 2660 2722 2 4592 4654 2 ...`):

- The bar y 16825-16841, one band y 16845-16853 (26-33; A 18-37), the centre x 9780-9794, y 16857-16867 (167; 169), an
  east outline x 9797-9802 with field beyond, a south band y 16869-16877, and the tab's corner at (9798-9806,
  16871-16873) (orange: `px.py pt 9800,16872 metal,metal1,acid --r 1`: 104/65/45, 80/50/23, 75/61/35; `tl3` drew the same
  corner at latch A). On the centre rows all four shots agree with A and B column for column (the matrices' lines 16863, 3502 and 5108,
  master x 2690-2708 in steps of 2, from the centre's edge to the strip): chip 2's metal 133, 104, 68, 53, 53, 56, 77,
  111, 143, 167 (A 153, 129, 83, 53, 54, 56, 54, 77, 125, 158; B 162, 140, 94, 60, 54, 54, 52, 75, 127, 160); chip 1's
  metal 136, 114, 74, 43, 41, 47, 65, 95, 133, 159 (A 152, 113, 65, 39, 33, 38, 68, 110, 141, 157).
- **West of the centre one band, x 9771-9779, then the strip x 9758-9768**: 12 px at half height, as A's and B's. In
  chip 2's stripped shot it is a line (x 9777-9778, 53), a lighter stripe (x 9773-9774, 91-94) and a line (x 9769-9770,
  65); A has 49, 103-106, 87 and B the same (`tl3` run 13's "line and shoulder"; trap 28).
- **The flank test, on the one flank there is** (the bar covers the north one). South of the box the block's own east
  edge is a line at x 9782-9784 on every row y 16881-16893, in both metal shots (50-59 and 40-47; `tools/tl5_mat.py metal r
  9756 9808 2 16867 16893 2`, and `metal1`), with diffusion west of it (chip 2's stripped shot red over green by 14-40) and
  field east of it (-7 to +8; `tl5_mat.py acid rg 9756 9808 2 16855 16893 2`). That line stops at the box's south band,
  and on the box's rows the only line is the band x 9771-9779, 4-12 px **west** of it: the ring's line lies inside the
  block's own width, so the box is on the block. A reads the same (its line x 3729-3731, its band x 3735-3745).

**T9** (`bc4_cmp.py metal,metal1,acid,acid1b r 2676 2738 2 4340 4396 2 ...`; `tools/tcw_fringe.py row 16597 9742 9794
metal,metal1,acid,acid1b`, and `row 3236 3719 3771` for A):

- Field north (y to 16579), one top band y 16583-16589 (33-47 over the centre; A 34-48), the centre x 9764-9774,
  y 16593-16603 (171; 162).
- **South, the box lies on the finger**: under the centre one line at half depth (y 16605-16609: 46-54 at x 9768-9772;
  A 56-70), where the finger's two edge lines run down beside it at x 9778 and x 9760-9762 (15-36), then a cell
  y 16611-16613 (85-96; A 91-112), a second saddle y 16615-16617 (68-81; A 65-76) and the node. The build of T8's south
  side: the ring's U inside the entering diffusion.
- **East**, between the centre and the row's poly (orange from x 9786: 167/105/54): one band of 11 px, its lowest (44)
  next to the centre at x 9778 and a plateau of 56-73 at x 9780-9784. A, mirrored: 54 next to the centre, a shoulder of 85.
- **West**, between the centre and the stem (orange to x 9750): a band in three parts, a line x 9759-9762 (50), a stripe
  x 9755-9758 (81-86) and a line x 9752-9754 (71); A has 41-46, 77-78, 70. The stripe is trap 28's (not field by its
  colour at `tl3`; here its colour decides nothing, below).

**Tests that do not work at this latch**, each shown on a control of the unit: the gap between node X2's strip and
gate C's row at x 9800 (y 16784-16795: a diffusion's edge, about 5 px of field, a poly's edge: two nets for certain).

1. **Trap 46's fringe test.** `tools/tcw_fringe.py col 9800 16775 16805 acid1,acid,metal,metal1` gives that gap as flat
   dark in chip 2's two shots (38-54, red about equal to green) and dark red in chip 1's metal shot; in chip 1's fringed
   stripped shot its colour runs from green by 39 to red by 31 within 30 px along it (`tools/tl5_mat.py acid1 rg 9784 9832
   3 16780 16800 1`). So no shot shows ground in its own colour at 1 px here, and the fringed shot's green spot in T10's
   band (x 9774-9778, y 16860-16866, closed by red on all four sides: `tl5_mat.py acid1 rg 9764 9786 1 16851 16881 1`),
   which A and B do not show, is not evidence either way.
2. **The band's tint** (`tl3`'s review round 16). `tools/bc4_hue.py` (new) prints green over red along a cut. The control
   gap reads 0.77-0.94 and the darkest rows of T8's and T10's top bands 0.48-0.60 (`bc4_hue.py col 9800 16781 16799`, `col
   9781 16729 16745`, `col 9788 16841 16859`), which looks like poly's tint and no ground; but T8's west outline, which
   faces the cell of field and has no poly in it, reads 0.47-0.59 too (`bc4_hue.py row 16747 9748 9776`). The tint of a
   box's ring is its own. And along a row chip 2's two shots have red about 1 px west of green here (the tool measures
   0.75-1.0 px), so every west-facing slope reads red and every east-facing one neutral, whatever is there.
3. **Chip 1's clean shot**: dark and inverted over the open group, as at A (`tcw_fringe.py row 16862 9755 9802 acid1b`
   against `row 3502 3711 3758`): a bright cream band where the others have T10's dark one (185/166/111; A 182/161/114).

### Ambiguities (run 7)

1. **Not seen at any of the three: poly through the box's own band** (11-12 px of dark between a poly and the box's
   centre; at T9's stem 14 px with a stripe in it). The standing of every buried contact in these photos. With test 1
   and 2 failing here, the three poly entries rest on the bands being those of A and B column for column in three shots,
   and on the build (`tl1`'s cell, firm at `tl1`'s three places and at the second latch under a thin metal).
2. **T10's diffusion entry has one flank**, and A's and B's own east sides are still on R61's list (`tl3`'s boxes of runs
   13-18, "left"): the south-flank reading above is that test, made here for this box. One flank does not by itself
   exclude a notch in the block at the box (review round 8); what stands against one is the band's south-west corner,
   which brightens into the block with no line across (x 9770-9777, y 16875-16880), and the same build under the thin
   metal at the second latch, where the clean shot has one thin line with tan on both sides (the reviewer's two
   readings). In T9's stem band the stripe has poly's tint in chip 1's metal shot (0.63-0.75 against 0.82-0.95 in
   the gap between stem and finger 20 px south, certainly field): the reviewer's control, which works where run 7's
   tests did not.
3. T9's two polys are drawn as two ends in one box (6 px apart), as run 6 drew T2; `tl1`'s cell has one poly through.
   One net either way.

## Run 8 (2026-12-26): the three small inverters' ties read at their own places and drawn firm (R12)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 18:36 +0000. Three boxes of `trace/eof.txt` (its runs 111 and 115,
pieces `u1`, `u2`, `u4`), nine `?` items. No transistor and no net changed: `tools/t.sh bc4 sameconn.py 1f39d427` and
`.venv/bin/python tools/sameconn.py 1f39d427` both end `connections identical` (2580 nets, 5421 transistors, 0 errors,
0 warnings).

### What it establishes

- **One build at three places.** `u4` (T11, x 9690-9800, y 16450-16550, **in the open**: `tools/busl_items.py 9730 16505
  9800 16555 --layer M`: none) is `u1` (T1) mirrored: x = 19332 - x, y + 130; `u2` (T5) is `u1` + (0,607). `u1` and `u2`
  have the thin metal x 9547-9559 (`bc2_e15343`) over the west side of the box and the foot, not over the centre. No
  copy of the build was firm (`eof`'s two others, in `bc1`'s and `bc3`'s regions, are `?` too), so each entry is read
  against the firm boxes beside it, by one command for all: the fourth latch's T8, T9, T10 (run 7; 70-340 px from
  T11) and the second latch's T2, T4 (run 6; under the same thin metal, 60-330 px from T1).
- **The box**: a centre of about 12 x 10 px (T11: x 9752-9764, y 16530-16538; T1: x 9570-9580, y 16400-16408; T5:
  x 9570-9580, y 17007-17015) in a ring. The load's lower lobe (poly over field south of the band) sends a tab 16 px
  wide south into it; the node's foot (a diffusion about 18 px tall out of the strip, at T1 and T5 out of the block in
  the gap) enters it from the side away from the tab's west edge. Field on the two other sides.
- **Traced, firm**:
  - T11: `B 9743,16518:9777,16550` with the tab `P 9748,16511:9764,16540`, on the foot `D 9756,16520:9792,16546`.
    `eof_w16518`'s load is tied to `eof_w16518`.
  - T1: `B 9551,16388:9589,16420` with the tab `P 9568,16381:9584,16410`, on the foot `D 9540,16390:9576,16416`.
    `eof_w16562`'s load is tied.
  - T5: `B 9551,16995:9589,17027` with the tab `P 9568,16988:9584,17017`, on the foot `D 9540,16997:9576,17023`.
    `eof_w17000`'s load is tied.
  Each box was drawn 15 px wider than its ring, over the foot (`?B 9740-9792`, `?B 9540-9592`), with the tab as two `?P`
  (a neck and "its end on the diffusion"): now one tab over the centre and the box to its ring (trap 17).
- **Equations** (`tools/unsure.py --equations 'eof_w16562$|eof_w17000$|eof_w16518$'`): `eof_w16518` = NOT `eof_w16477` and
  `eof_w16562` = NOT `bc2_w16035` are FIRM (were DEPENDS). `eof_w17000` = NOT `eof_w16674` still DEPENDS, on its input's
  wire (the box T14, `eof`'s Ambiguity 341), not on its tie. Whole trace: 1,462 of 1,648 firm, 530 uncertain items (was
  1,460 and 539).

### How it was read

By numbers; red, 3x3 means, unless three numbers are given. Matrices of one rectangle at the three places in T11's
order: `tools/bc4_cmp.py metal,metal1,acid r 9732 9804 2 16500 16558 2 --at 0,0` (T11), `--at 0,-130,9666` (T1),
`--at 0,477,9666` (T5). Views: `cache/scratch/bc4/r8/t11_q.png` (5x, four shots, before), `t11_ov.png`, `t1_ov.png`,
`t5_ov.png` (7x overlays: each box on its ring, each tab on the centre).

**The poly's entry** (the tab, the ring's north band, the centre), down the tab's centre line.

- Chip 2's metal shot, T11 at x 9756, y 16514 to 16534 in steps of 2: 173, 139, 84, 54, 51, 39, 39, 75, 124, 158, 175.
  T1 (x 9576, y 16384-16404): 174, 140, 89, 58, 49, 40, 38, 63, 103, 141, 157. T5 (y 16991-17011): 147, 123, 81, 51, 37,
  34, 40, 68, 106, 136, 151. One band of 12 px, a shoulder and the deepest line next to the centre. The tab is orange
  to the band (T11: 155-176/94-126/44-67; `tools/px.py col 9756 16504 16558 2 metal,metal1,acid`), 4-5 px further
  south than the lobe's edge on both sides of it (the lobe's edge at y 16513 at x 9740 and x 9770, the tab's at
  y 16517); the centre is less orange (175/118/83 at x 9756, 165/130/80 at x 9760: trap 24).
- **Chip 1's metal shot, against the firm ties** (`tools/bc4_hue.py col X Y0 Y1 metal1`; red, and green over red):

  | Box | poly | first line | bump | second line | red slope | centre |
  |---|---|---|---|---|---|---|
  | T11, `col 9756 16508 16532` | 176-184 (0.43-0.49) | 49 at y 16517 | 64-70 (0.86-1.06) | 48-50 at y 16523-16524 | 0.49-0.57 | from y 16529 |
  | T1, `col 9576 16378 16402` | 177-188 | 55 at y 16387 | 61-62 (0.83-0.97) | 41 at y 16393 | 0.40-0.44 | from y 16398 |
  | T5, `col 9576 16985 17009` | 171-178 | 60 at y 16994 | 69-70 (0.61-0.78) | 43 at y 17001 | 0.43-0.51 | from y 17005 |
  | T8, firm, `col 9782 16718 16744` | 174-180 | 59 at y 16730 | 61-63 (0.90-1.07) | 42 at y 16736 | 0.48-0.49 | from y 16741 |
  | T10, firm, `col 9788 16836 16860` | 182-189 | 61 at y 16845 | 69 (1.04-1.17) | 36 at y 16851 | 0.48-0.49 | from y 16856 |

  The five read alike: two lines 6 px apart with a bump of 61-70 between. **The bump is not field by being neutral**: the
  firm ties have it at 0.90-1.17. A certain field gap of the same column (the stem against the finger of T9's unit,
  `bc4_hue.py row 16622 9742 9770 metal1`) has its two edge lines 11 px apart (x 9750 and x 9761) and 88-92 between.

**The diffusion's entry at T11** (in the open), along the centre row east to the foot. The foot is as narrow as the box,
so there are no flanks (trap 24): the band between the centre and the foot is read against firm entries of the same
kind and against a certain gap.

- Chip 1's metal shot (`bc4_hue.py row 16534 9746 9790 metal1`): the centre 165-169, a line x 9766-9767 (39-47), a
  stripe x 9769-9772 (57-74; green over red 0.88-0.95), a line x 9774-9775 (61-70; 0.57-0.71), the foot from x 9778
  (141-162; 0.70-0.77): 11 px. The stripe is a closed cell (55-72 on y 16530-16536, 30-42 north and south of it:
  the matrix's columns x 9770, 9772).
- Firm entries, by the same command: T9's finger (`col 9770 16596 16626`): the centre 151-156, a line y 16605-16606
  (51-54), a stripe y 16607-16611 (64-76; 0.89-1.19), a line y 16612-16613 (60-69; 0.81 falling to 0.53), the finger.
  T8's strip (`col 9782 16744 16774`): a line y 16754-16756 (69-74), a stripe y 16757-16759 (77-82), y 16760-16762
  (49-63; green over red 1.0-1.3), the strip. T10's block (`row 16862 9758 9790`): one flat band, 34-51, no stripe. So
  T11's band is that of T9 and T8.
- A certain two-net gap (node X2's strip against gate C's row, `col 9800 16778 16800`): flat, 58-67, dark red
  (0.41-0.49), no stripe.
- **Chip 2's metal shot does not support the entry** (corrected after review round 9; the first write-up read its band as
  "at half depth, as T8's"). `bc4_hue.py row 16534 9746 9790 metal`: the band is flat, 49-51 on x 9767-9775, 9 px, with
  no cell in it. The firm entries have a line, a bump and a second saddle there (`col 9770 16600 16622 metal`, T9: 51-54,
  98-101, 69; `col 9782 16750 16772 metal`, T8: 53-55, 95-98, 80), and the certain two-net gap is flat like T11's
  (`col 9800 16778 16800 metal`: 43-49 on y 16788-16792). That the same columns north and south of the centre rows are
  darker (the foot's own edge lines running on west, 15-18 at y 16524-16526 and 25-31 at y 16540-16542) says little
  across 16 px. Chip 2's stripped shot has a line x 9768-9770 (38-41) and a stripe x 9772-9776 (58-68) before the foot
  (`tools/px.py row 16534 9734 9796 2 metal,metal1,acid`), chip 1's fringed one a stripe too (99, the reviewer). So at
  T11 the entry rests on chip 1's metal shot, the two stripped shots and the covered copies T1 and T5.
- **What the stripe is, from the covered copies**: at T1 and T5 the thin metal lies over this very band, and the clean
  shot has tan there (next paragraph). It is the strip of diffusion between the ring's two lines.

**The diffusion's entry at T1 and T5** (under the thin metal), in chip 1's clean shot, by run 6's test: `tools/bc4_flank.py
h 9534 9578 16401 16407 0 0 0 0 --layers acid1b` (the mean of the centre rows; T5: `17008 17014`).

- T1, from the foot east: the foot 194-200 (x 9541-9547), a saddle 135 (x 9552), 190 (x 9557), a saddle 111 (x 9562),
  the centre's protected part 188 (x 9568), dark from x 9573, where the metal's margin ends (the box's centre lies in
  the open and reads dark there, as every open box of this column does: trap 28). T5: 195-201, 135, 191, 109, 185.
- Tan all the way (`tools/px.py row 16404 9536 9578 2 acid1b`): 200/172/121 on the foot, 141/117/100 and 120/103/71 on
  the saddles, 186/151/117 between them, 189/174/122 at x 9568. Field under the same metal 20 px south is pink
  (`px.py col 9553 16424 16452 4 acid1b`: 183-187/118-123/121-128); nothing on the row has blue up at green.
- Edges under the same metal, on the box's own columns: the foot's south edge 80-82 (`px.py col 9548 16384 16424 2
  acid1b`, y 16414-16416) and 50-60 (`col 9556`, y 16414-16418), the north band 55-59 (`col 9556`, y 16394-16396). The
  saddles stand 30-80 above an edge, as at the firm T4 of the same metal (interior 186, saddle 109, strip 197, second
  saddle 133: "Run 6").

### Ambiguities (run 8)

1. **Not seen at any of the three: poly through the box's own band** (12 px of dark between the tab and the centre). The
   standing of every buried contact in these photos. The three entries rest on reading like T8's and T10's in chip 1's
   metal shot, line for line, and like one another in chip 2's.
2. **At T1 and T5 the poly's entry is read in the metal shots only**: the tab and the centre lie east of the thin metal's
   protected margin, where the clean shot is dark and inverted. **At T11 the diffusion's entry is read in the three
   shots of the open only**, with no flank (the foot is as narrow as the box). The two readings support each other
   only so far as the three places are one build, which their matrices show.
3. Whether the tab covers the whole centre is not seen: in chip 2's two shots the centre's west half is redder (T11:
   175/118/83 at x 9756 against 152/131/78 at x 9762; stripped 155/130/77 against 134/142/71). It is drawn over the
   whole centre; one net either way.
4. **The thin metal over T1's and T5's boxes** is `bc4`'s `?M` (lines 37 and 48 of `trace/bc4.txt`; AMB-065): not read
   in this run. No contact is seen: the ring's strip and the centre's protected part are tan and cream in the clean
   shot, no green hole.
5. The foot is drawn 26 px tall at each place where its two edge lines are 19-21 px apart: left as it was (no
   transistor's size depends on it).
6. **From review round 9, what the evidence does not carry.** (a) T11's diffusion entry is not shown by T11's own
   photos alone: no flank, the clean shot inverted, chip 2's metal shot flat like a two-net gap (above); it stands on
   the stripe in three shots landing on T1's and T5's tan strip (within 1-2 px once the mirror is taken as x = 19329 -
   x: T1 and T5 sit 3 px west of the nominal x = 19332 - x), and on the three places being one build. (b) The stripe's
   hue decides nothing in the open: T9's firm stripe is as neutral in chip 1's metal shot as the certain field sliver of
   row 16622; what separates them there is the spacing of the two lines (6 px against 11) and the bump's height. (c)
   Chip 1's fringed stripped shot is not red right across T11's poly band (`tools/px.py col 9756 16514 16530 1 acid1`:
   85/70, 81/79, 72/77 at y 16521-16523); the firm T10 reads the same and the firm T8 is red throughout, so that test
   does not decide here (run 7's test 1). (d) The thin metal's body over T1's box is dim brown in chip 2 (121/80/41) and
   dark in chip 1 over T5's: the `?M` there stay.

## Run 9 (2026-12-26): `bc4_e17127`'s load tie (T12) and the box by which `cudisp_drv_in`'s NOR reaches its wire (T13), drawn firm (R12, R96)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 19:28 +0000. Four `?` items: three of `trace/bc4.txt` (run 4's tie,
Ambiguity 2 of runs 3-4, AMB-066) and one of `trace/eof.txt` (its run 117's `?B`, a box of Re-read item R96). No transistor
and no net changed: `tools/t.sh bc4 sameconn.py d0f12c09` and `.venv/bin/python tools/sameconn.py d0f12c09` both end
`connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings).

### What it establishes

- **T12, traced, firm**: `B 9760,17163:9792,17197` (to its ring) with the block's tab `P 9745,17174:9786,17189` over the
  centre (x 9774-9782, y 17176-17186), on the finger `D 9768,17160:9788,17190`. `bc4_e17127`'s load is tied to
  `bc4_e17127`. The box lies **in the open** (`tools/busl_items.py 9756 17140 9796 17200 --layer M`: none).
- **T13, traced, firm**: `B 9720,17280:9752,17318` (to its ring; was `?B 9714,17278:9754,17316`), centre x 9728-9738,
  y 17292-17304. The load's plate enters it from the south and the big diffusion (the three pull-downs' drain) from
  the north, where a tongue as wide as the box stands on it (whether the body also lies against it on the east is
  not decided: Ambiguity 4). It is the NOR's only exit: the plate's poly runs on south as the column to the pad (9727,17560) of `cudisp_drv_in`'s thin metal.
- **Equations** (`tools/unsure.py --equations 'bc4_e17127$|cudisp_drv_in$|cudisp_pu$'`): `bc4_e17127` = NOR(`bc2_e15690`,
  `bc4_m17062`), `cudisp_drv_in` = NOR(`bc4_e17127`, `bc4_w17127`, `eof_w17427`) and `cudisp_pu` = NOT `cudisp_drv_in` are
  FIRM (were DEPENDS, DEPENDS and INPUT?). `eof_w17427` still DEPENDS (its own tie T7 and `eof_w17290`'s T6). Whole
  trace: 1,465 of 1,648 firm, 46 INPUT?, 526 uncertain items (was 1,462, 47 and 530).

### T12: how it was read

Red, 3x3 means, unless three numbers are given. Views: `cache/scratch/bc4/r9/t12_q.png` (4x, four shots), `t12w_q.png`
(the west twin), `t12_ov.png` (7x overlay). Matrices: `tools/bc4_cmp.py metal,metal1,acid r 9740 9802 2 17136 17202 2
--at 0,0`; the same rectangle `9744 9798 2 17156 17196 2` at the copies `--at -2042,-13794` and `--at -4883,-9825`.

- **The build** is `bc2_wnor`'s load and tie mirrored about the M rail's line (x = 19327 - x), as run 4 said. Its twin,
  `bc4_w17127`'s tie (`B 9544,17162:9562,17190` of the placed cell, firm since run 3), lies under the thin metal
  x 9545-9560. `tools/findcell.py 9690 17098 9800 17202 --min 0.55 --orient 0,m0,180,m180 --layer metal` (and
  `--layer acid`) finds the build all over the die; **two copies are firm and in the open, unmirrored**: `tc1`'s load of
  R2 (0.97 / 0.95; `B 7722,3350:7752,3399`) and `lc1`'s load of gate 3 (0.97 / 0.95; `B 4880,7340:4914,7376`). They are
  firm as drawn and reviewed with their blocks; neither has a 1 px reading on record.
- **The layout round the box** (chip 2's metal shot): the block's east edge line x 9752-9754; the strip y 17119-17139
  east from x 9757; the finger's interior x 9770-9782 (163-176) between lines at x 9768 and x 9787, south from the strip;
  between block, strip, finger and tab a pocket of field (x 9756-9764, y 17154-17162: 150-167; green in the clean shot
  at the twin, (9570,17158)). The box: north band y 17164-17172, centre (peak 173), west band x 9760-9770, east band
  x 9786-9792 with field from x 9796, south band y 17190-17198. The tab is orange at x 9740-9756, y 17174-17186.
- **The diffusion's entry** (from the north; the finger is as narrow as the box, so there are no flanks: trap 24).
  Down the finger into the centre, chip 2's metal shot at x 9776, y 17160-17178 in steps of 2: 161, 132, 92, 53, 33, 37,
  63, 103, 136, 157. `tc1`'s copy (x 7734, y 3366 on): 155, 122, 76, 42, 35, 42, 75, 121, 147. `lc1`'s (x 4893, y 7335
  on): 149, 116, 73, 42, 31, 38, 73, 117, 147. One band, 10 px at half height, at all three. At 1 px
  (`tools/bc4_hue.py col 9778 17150 17184 metal1`, `col 7736 3356 3390`, `col 4895 7325 7359`): chip 1's metal shot
  37-50 on y 17164-17170, 30-40 on y 3370-3375, 22-35 on y 7340-7344; chip 2's stripped shot (`... acid`) flat 50-54 on
  y 17165-17171, 46-61, 36-53. No stripe is resolved in the band in any of the three shots, here or at the two copies.
- **What the band is, from the twin under the thin metal** (`tools/px.py col 9550 17104 17206 2 acid1b`, chip 1's clean
  shot): pink field north of the strip (177-181/121-126/107-120), the strip's north edge 87-88, the strip tan
  (198-203/165-175/120-133), the finger tan (170-184/154-164/97-108, y 17140-17156), **a saddle 130/113/65 (y 17162), a
  tan stripe 169/146/106 (y 17166), a saddle 113/94/65 (y 17172)**, the centre 176-186/152-167/97-109, the box's south
  edge 46-65 (y 17190-17194), pink field (182/122/124). Saddles of 113-130 against edges of 46-88 under the same metal,
  tan without a break: run 6's test. The two saddles lie 10 px apart on the rows where T12 has its one band.
- **The poly's entry** (from the west, along the tab). Chip 2's metal shot, row y 17182, x 9756-9776: 156, 132, 94, 69,
  67, 60, 50, 65, 111, 155, 173: a band of 12 px, a shoulder and the deepest line next to the centre; `tc1`'s (row 3386):
  142, 127, 101, 74, 67, 62, 55, 68, 108, 153, 165; `lc1`'s (row 7355): 140, 121, 88, 66, 70, 71, 60, 70, 109, 149, 158. At
  1 px in chip 1's metal shot (`tools/bc4_hue.py row 17181 9744 9786 metal1`; `row 3387 7708 7736`; `row 7356 4867
  4895`): the tab 150-181 (green over red 0.49-0.55), a line 57 (x 9761-9762), a bump 79-80 (x 9764-9765; 0.71), a line
  41 (x 9770), the centre from x 9775; `tc1`: 52, 73-74, 53; `lc1`: 61, 73, 45: the two lines 8 px apart at all three.
  Chip 2's stripped shot: 67, 80, 62 (x 9762, 9765, 9768); 81, 92, 78; 75, 93, 80.
- The clean shot in the open differs at each of the three places (`tools/bc4_hue.py col 9778 17150 17184 acid1b` and
  the copies: the finger 249/183 here, 130/125 and 173/154 there): it decides nothing (trap 28).

### T13: how it was read

Views: `cache/scratch/bc4/r9/t13_q.png` (4x, four shots), `t13_z.png` (7x, three shots), `t13_ov.png` (overlay).
Matrices: `tools/bc4_cmp.py metal,metal1,acid r 9702 9766 2 17262 17330 2 --at 0,0`; at 1 px across, `metal1,metal r
9737 9759 1 17274 17332 2` (east side) and `r 9708 9732 1 17268 17312 2` (west side). In the open: the M rail's metal
ends at x about 9706 (edge line x 9710-9712).

- **The layout** (chip 2's metal shot). The first gate's band ends at y 17262-17264. South of it the diffusion: its
  north-west corner is cut (a line from (9733,17264) to (9723,17276)), its west edge is a line at x 9722-9724 (41-48 on
  y 17274-17282) with bright field west of it (x 9714-9720: 136-165), and the strip y 17272-17280 is plain from x 9738
  east (172-186, no line): one with the body. The box: north band y 17282-17290, centre (peak 176 at (9732,17300)), east
  band x 9741-9750, the body plain from x 9752; south band y 17306-17316; the plate bright from y 17320 (166-193), with
  the load band's north edge under it at y 17328-17330. The box's west ring line stands at x 9722-9723 (53-58 on
  y 17296-17302), **in line with the tongue's west edge above it**.
- **The poly's entry** (from the south). Chip 2's metal shot at x 9730, y 17304-17320: 145, 93, 53, 52, 69, 74, 69, 91,
  138: 13 px, the deepest line next to the centre, a shoulder outside (as T11, T1, T5). Chip 1's metal shot
  (`tools/bc4_hue.py col 9731 17298 17324 metal1`): the centre 147-151, a line 36-37 (y 17306-17307), a bump 56
  (y 17310-17311, green over red 0.40-0.46: poly's tint), a line 43 (y 17314), the plate 156-174 from y 17320: the lines
  7.5 px apart. Run 8's firm T8 and T10 have 6 px and a bump of 61-70; its certain field gap 11 px and 88-92.
- **The diffusion's entry from the north.** `tools/bc4_hue.py col 9732 17270 17298 metal1`: the strip, then one band,
  57, 47, 40, 35, 31, 27, 31, 44 (y 17280-17287), then the centre. Chip 2's metal shot at x 9732, y 17278-17294: 151, 125,
  79, 46, 38, 49, 80, 121, 154: 9.5 px at half height from the tongue's plain diffusion to the centre. That is one ring
  and nothing more: a ring that faces field measures the same or more by the same reading (T12's east side, row
  y 17182: 10 px; its south side, column x 9776: 13 px), so there is no room between the tongue and the centre for an
  edge line of the tongue's own and field. The tongue is as wide as the box (x 9722 to the body) and its west edge runs
  into the box's west ring line (above): trap 24's test on the one flank there is.
- **The east side** (`tools/bc4_flank.py h 9734 9762 17294 17302 17272 17278 17320 17326 --layers metal,metal1,acid`:
  the box's rows against the strip north of it and against the rows y 17320-17326 south of it, where the plate's east
  edge, a sliver of field and the body's west edge are for certain two features with field between; both are
  `cudisp_drv_in`, which matters nothing for the test). Chip 2's metal shot: the box's rows are
  flat, 47-56, on x 9743-9749 and rise from x 9750; the south flank falls from 80 to its lowest, 47-48, at x 9749-9750
  (the body's edge) and rises one pixel later; the strip is plain (172-179). Chip 1's metal shot: 49-51 (x 9741-9743),
  62-67 (x 9744-9746), 49 (x 9748-9749) on the box's rows; 58-60, 71, 33-35 (x 9751-9752) on the south flank: the box's
  outer line is 3 px inside the body's edge line and shallower. Chip 2's stripped shot: 57, 103, 80 on the box's rows
  and 70, 105, 91 on the flank, **the same shape**; its red minus green (`--ch rg`) is +38 to +43 on the box's stripe
  (x 9744-9747) where the flank's sliver has +13 to +20 and the body +28 to +36. By width the east band (11.5 px) is not
  told from the poly, field and diffusion junction beside it (12.5 px): trap 46. So the east side is not what the join rests on.
- **The copies.** `tools/findcell.py 9696 17262 9770 17345 --min 0.6 --orient 0,m0,180,m180 --layer metal` (and `acid`):
  the mirror image in `bc3`'s region (0.81 / 0.85; x = 18202 - x, y + 43), the tie of `eof`'s DISPTMG NOR, `B
  8458,17330:8482,17354`, firm since `eof` run 24 from views; and a box of `tc1` (0.85; `B 6764,3988:6796,4018`, firm).
  Their bands read as T13's in chip 1's metal shot (`bc4_hue.py col 8470 17313 17341 metal1`: 25-28 on y 17325-17329;
  `col 6780 3975 4003`: 34-37 on y 3987-3991; `col 8471 17341 17367`: a line 34 and a slope 39-63; `col 6779 4003 4029`:
  40, 42-64).

### Ambiguities (run 9)

1. **Not seen at either box: poly, or diffusion, through the box's own band.** The standing of every buried contact in
   these photos. T12 rests on reading like the two firm copies in the open, line for line in three shots, and on the
   twin under the thin metal; T13 on its north band being no wider than a ring, on the tongue above it, and on the
   poly's entry reading as the firm ones do. Review round 10: both poly entries rest on the build (the tab and the
   plate are the only polys at their boxes); chip 1's fringed stripped shot decides nothing at either.
2. **T12's own photos show no stripe in the north band**, as T11's did in three shots (run 8): the open copies show none
   either. That the band is the twin's two saddles with tan between is taken from the twin, 228 px west, and holds only
   so far as the two are one build mirrored (the matrices; run 4's measurements of every other part).
3. **`tc1`'s and `lc1`'s boxes are firm as drawn, not as read at 1 px**; nor is `eof`'s mirror copy of T13. They show
   that T12 and T13 are what was drawn firm elsewhere, not more.
4. **T13's east side**: whether the body lies against the box there (as drawn: `D 9722,17264:9752,17310` beside `D
   9750,17262:...`) or a slot of field about 5 px wide stands between them from y 17282 to the notch at y 17318-17328 is
   not decided: in chip 2's stripped shot the box's rows and the rows that certainly hold field read alike in red, and differ in
   tint only, in a shot whose red lies about 1 px west of its green (run 7). Geometry only: the tongue joins box and
   body either way.
5. **T13's west side is not classed.** Between the box's west ring line and the line at x 9710-9711 the metal shots are
   half-bright (60-77 in chip 2, `bc4_cmp.py metal r 9708 9732 1 17268 17312 2`), where the field column above the north
   band is 136-165 between the same two lines. `eof` run 117 drew it as poly (`P 9704,17290:9720,17314`, "the salmon
   part", from the clean shot under the rail's margin); it is the plate's net either way and was left.
6. The mirror copy's tints differ from T13's in chip 2's stripped shot (its stripe +5, its diffusion -5: `bc4_flank.py
   ... --ch rg --at -1263,44,9733`): tint is compared within one place only.

## Run 10 (2026-12-26): the load ties of `eof_w17290` (T6), `eof_w17427` (T7) and `eof_w16040` (T16), drawn firm (R12)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 20:20 +0000. Three boxes of `trace/eof.txt` (its runs 112, 115 and
106: pieces `u3`, `n17427`, `inv16040`), eight `?` items. No transistor and no net changed: `tools/t.sh bc4 sameconn.py
622314fe` and `.venv/bin/python tools/sameconn.py 622314fe` both end `connections identical` (2580 nets, 5421
transistors, 0 errors, 0 warnings).

### What it establishes

- **Each of the three is a build with firm copies elsewhere on the die**, found by `tools/findcell.py` with the
  load-and-tie rectangle (`--min 0.55 --orient 0,m0,180,m180`, `--layer metal` and `acid`) and `tools/busl_items.py` at
  each hit's box, and read against them by the same commands (run 9's method).
- **T6, traced, firm**: `B 9567,17227:9603,17255` (to its ring; was `?B 9563,17223:9604,17256`), the load plate's neck
  `P 9580,17236:9596,17259` north into it over the centre (x 9580-9592, y 17238-17244), on the node block's north-east
  corner `D 9572,17233:9596,17247`. `eof_w17290`'s load is tied to `eof_w17290`. The thin metal x 9547-9559 lies west of
  the box, over the block; the box's centre is in the open east of its margin.
- **T7, traced, firm**: `B 9552,17363:9588,17392` (to its ring; was `?B 9548,17365:9588,17399`), the plate's head
  `P 9568,17372:9591,17398` over the centre (x 9568-9576, y 17372-17382), on the head of the node's lobe `D
  9530,17365:9562,17392`. `eof_w17427`'s load is tied to `eof_w17427`. The thin metal lies over the box's west ring.
- **T16, traced, firm**: `B 10596,18409:10618,18441` (to its ring; was `?B 10596,18407:10620,18441`), the finger `P
  10601,18400:10617,18432` of the plate's top bar south into it over the centre (x 10602-10608, y 18418-18428), on the
  tab `D 10600,18414:10616,18450` north from the node's strip. `eof_w16040`'s load is tied to `eof_w16040`. The box
  lies at the east edge of the VSS rail x 10548-10598, half under its margin.
- **Equations** (`tools/unsure.py --equations`, before and after): `eof_w17290` = NOT `bc2_w15739` and `eof_w16040` = NOT
  `ck_out` are FIRM (were DEPENDS with no reading without the uncertain items); `eof_w17427` = NOR(`bc2_e15343`,
  `eof_w17290`) is INPUT? (was DEPENDS): its tie is firm, and `bc2_e15343` reaches its gate through the `?M` of its thin
  metal (AMB-065). The latches that `eof_w16040` enables stay DEPENDS on their own items. Whole trace: 1,467 of 1,648
  firm, 47 INPUT?, 518 uncertain items (was 1,465, 46 and 526).

### T6: how it was read

Red, 3x3 means, unless three numbers are given. Views: `cache/scratch/bc4/r10/t6_q.png` (4.5x, four shots), `t6_ov.png`
(7x overlay). Matrices: `tools/bc4_cmp.py metal,metal1,acid r 9540 9612 2 17212 17270 2 --at 0,0`.

- **The build and its copies.** `tools/findcell.py 9538 17212 9642 17326`: `shm`'s tie of `cdp1_g1tie` (`-1043,-13035`:
  0.93 in chip 2's metal shot, 0.89 in its stripped shot; `B 8529,4192:8560,4223`, one of the ties re-read under R79),
  `cdp1`'s (`-1044,-13730`: 0.93 / 0.89), `lc3`'s inverter (`-3797,-7960`: 0.92 / 0.91; `B 5778,9269:5807,9297`), three
  of `larr` (`-6854,304`, `955`, `-347`: 0.93-0.90; `B 2722,17530:2750,17559`), `dbus`'s (`7896,-805`: 0.89 / 0.85), and
  more below 0.8. Every one has a firm `B`. `lc3`'s copy has a thin metal (x 5746-5766) where T6 has its own; `shm`'s
  and `cdp1`'s have a rail's east edge there (x 8517); `larr`'s are in the open.
- **The layout** (chip 2's metal shot): north band y 17228-17234, centre peak 176 at (9586,17242), west band
  x 9562-9578 with the thin metal's east edge line in it, east band x 9596-9602 and field from x 9606, south band
  y 17248-17258, the plate from y 17260.
- **Chip 2's metal shot, value for value as the copies** (`tools/bc4_cmp.py metal r 9560 9608 2 17224 17264 2 --at
  -1043,-13035 --at -3797,-7960 --at -6854,304`). The row through the centre, from the metal's edge east: T6 140, 80,
  44, 47, 61, 66, 66, 64, 62, 79, 119, 152, 170, 176; `shm` 136, 77, 50, 56, 65, 72, 77, 79, 75, 80, 106, 137, 162,
  171; `lc3` 115, 75, 48, 48, 55, 56, 59, 61, 63, 78, 110, 138, 156, 163; `larr` 141, 87, 57, 53, 60, 66, 66, 69, 73,
  86, 118, 148, 165, 170. The column through the centre, south into the plate: T6 176, 160, 114, 70, 51, 64, 83, 80,
  79, 109, 155, 182; `shm` 171, 149, 104, 57, 43, 66, 88, 76, 72, 112, 156, 186; `lc3` 163, 156, 129, 85, 54, 55, 75,
  73, 54, 67, 114, 151; `larr` 170, 166, 125, 72, 47, 66, 89, 79, 67, 97, 140, 167. At 1 px (`tools/bc4_hue.py col
  9587 17238 17268 metal`): a line 46 (y 17250), a bump 85-86 (y 17254-17255, green over red 0.43-0.55), a line 72
  (y 17258), the plate. Chip 2's stripped shot: 81, 109 (0.71-0.77, the plate's own 0.76), 75.
- **Chip 1's metal shot** (`tools/bc4_hue.py col 9587 17240 17266 metal1`; the copies `col 8544 4205 4231`, `col 5790
  9278 9304`, `col 2733 17544 17570`): T6 has one flat band, 47-60 on y 17247-17254, dark red (0.45-0.54), then the
  plate's paler rim (105-131) and the plate. `lc3`'s is flat, 45-53 on y 9286-9295; `larr`'s flat, 38-48 on
  y 17552-17559; `shm`'s has a line 39, a bump 58-61 and a line 46. So this shot does not show two lines and a bump here
  as it does at T8 and T10 (run 8), and does not at two of the three firm copies either.
- **The diffusion's entry, in chip 1's clean shot under the thin metal's margin** (`tools/bc4_flank.py h 9536 9594
  17238 17244 17214 17222 17262 17270 --layers acid1b`: the box's rows, the rows north of the box, the rows south of
  it). On the box's rows: the block tan, 196-204 (x 9559-9563; 198/168/121), a saddle 135 at x 9568 (138/121/108), tan
  again, 194 at x 9573 (184/163/114), dark from x 9577, where the margin ends. The same command `--at -3797,-7960`
  (`lc3`, under its thin metal): 196-203, a saddle 135 at x 5770, 189 at x 5775, dark from x 5779; `--at -1043,-13035`
  (`shm`, under its rail's margin): 196-204, a saddle 147, 189, dark. The block's west edge under the same metal reads
  83-90 (x 9551-9552). North of the box the margin holds pink field (177-184) to x 9564 and falls to 73 at x 9574;
  south of it the block's east edge falls to 55 at x 9573, at the margin's rim, so that flank is not a clean control
  for "heavy": the copies are.
- Chip 2's stripped shot has, on the box's rows, a line at x 9566, a stripe at x 9572 (95-109 on y 17238-17246, closed
  north and south) and a line at x 9576-9578 before the centre: the ring's two lines with a strip between, as at T11.

### T7: how it was read

Views: `cache/scratch/bc4/r10/t7_q.png` (4.5x, four shots), `t7_bl0_q.png` (the copy), `t7_ov.png`. Matrices:
`tools/bc4_cmp.py metal,metal1,acid r 9528 9614 2 17354 17406 2 --at 0,0`; the copy, `metal,metal1 r 9540 9612 2 17358
17404 2 --at -6855,-3123`.

- **The build and its copy.** `tools/findcell.py 9524 17352 9612 17472`: one firm copy, `bl0`'s load at the foot of
  the left array (`-6855,-3123`: 0.84 in chip 2's metal shot, 0.72 in its stripped shot; `B 2704,14241:2735,14267` with
  the plate's finger `P 2706,14243:2733,14268`), **in the open** (`tools/busl_items.py 2670 14232 2752 14275 --layer
  M`: none). The other hits are `eof`'s own `?B` of the same build (`8632,17410:8652,17438`, mirrored, in `bc3`'s
  region; `8615,15776:8660,15808`, turned, in `bc1`'s).
- **The layout** (chip 2's metal shot): north band y 17362-17368, centre peak 178 at (9572,17376), east band
  x 9580-9588, then the plate's neck x 9590-9598 (`bc2` review round 22), its east line x 9602-9604 and field; south
  band y 17386-17396, the plate from y 17398. The lobe x 9530-9545 west of the thin metal; the metal's east half is
  dark over the box's west ring. An outline runs round the box's top and down its east side, outside the neck: the
  plate's poly encloses the box on the north and east at T7 and at the copy alike. The half-bright patch at the box's
  south-east corner, (9580-9584, 17390-17392), has poly's tint (110/63/45 in chip 2's metal shot, 125/97/68 stripped;
  the copy's 101/68/45 and 107/89/63; field 155/123/85).
- **The plate's side, line for line as the copy** (`tools/bc4_hue.py`, red at 1 px). South, `col 9572 17378 17402`
  against `col 2715 14255 14279`: chip 1's metal shot a line 29, a bump 56 (green over red 0.65-0.70), a line 44, 7 px
  apart, against 37, 52, 42; chip 2's metal shot 49, 77, 67 against 39, 89, 59; its stripped shot 77, 94, 61 against 72,
  108, 72. East, `row 17378 9572 9608` against `row 14254 2715 2751`: chip 1's metal shot a line 51 and a shoulder 58-63
  up to the neck (143-152) against 40 and 44-70 (141-143); chip 2's 56, 63, 57 against a line 53 and a slope; the
  stripped shot 71, 83, 77 against 73, 87, 75. The south side reads as the firm poly entries of this column do (T8, T10:
  two lines 6 px apart, a bump of 61-70; a certain field gap has them 11 px apart with 88-92 between: run 8).
- **The lobe's entry, in chip 1's clean shot under the thin metal** (`tools/bc4_flank.py h 9526 9582 17374 17380 17348
  17354 17400 17406 --layers acid1b`). On the box's rows: the lobe 179-198 (x 9541-9549; 197/181/122), a saddle 135 at
  x 9553 (141/134/108), 180-191 at x 9556-9558 (184/160/110), a saddle 102 at x 9562 (109/110/66), the centre's
  protected part 173-190 at x 9566-9570 (188/180/120), dark from x 9573. It is `u1`'s and `u2`'s row of run 8 under the
  same metal, column for column (foot, 135 at x 9552, 190, 111 at x 9562, 188 at x 9568). The rows north of the lobe,
  field under the same metal, are flat pink, 180-186 from x 9546 to x 9565 (180/123/114), with no line at x 9553 or
  x 9562: the two saddles are the box's, not the metal's. Edges under the same metal: the neck's east edge 70 (x 9549,
  rows y 17400-17406), the lobe's north edge 60 and south edge 50-54 (`tools/px.py col 9553 17340 17420 2 acid1b`), 77
  and 41-48 at x 9562.

### T16: how it was read

Views: `cache/scratch/bc4/r10/t16_q.png` (4.5x, four shots), `t16_ov.png`. Matrices: `tools/bc4_cmp.py
metal,metal1,acid,acid1b r 10586 10636 2 18388 18456 2 --at 0,0`.

- **The build and its copies.** `tools/findcell.py 10590 18386 10722 18452 --layer metal` (the search in the stripped
  shot ran past its time limit and was not repeated): `eof`'s two inverters beside the die marking, piece `vsinv`'s
  units 2 and 1 (`1256,-15919`: 0.97; `1256,-16136`: 0.95; `B 11853,2494:11874,2517` and `B 11853,2277:11874,2300`),
  each with a rail's east edge where T16 has the VSS rail's; `bl1_invb` (0.92, turned; `B 6063,16268:6088,16303`). The
  two `vsinv` ties were read in the clean shot under their rail's margin in `eof` run 92 ("the tab joins the strip")
  and checked there by review round 109.
- **Down the box's centre column, value for value as both** (`tools/bc4_hue.py col 10605 18398 18448`; the copies `col
  11861 2479 2529` and `col 11861 2262 2312`). Chip 1's metal shot: the bar 167, a line 52, a bump 73, a line 38 (7 px
  apart), the centre 122, the ring's south line 42, a plateau 64-66, 59, and a rise into the strip (159); the copies
  143, 51, 56, 36, 138, 47, 74, 58, 158 and 130, 52, 59, 43, 120, 49, 64, 43, 160. Chip 2's metal shot: 166, a shoulder
  59-45 with the deepest line 37 next to the centre, 154, a line 43, a bump 93, a saddle 73, the strip 165; the copies
  140, 60-47, 37, 155, 55, 100, 76 and 144, 60-40, 36, 155, 53, 95, 72.
- **The strip's entry, in chip 1's clean shot** (`tools/px.py col 10604 18398 18450 2 acid1b`; the copies `col 11860
  2479 2531` and `col 11860 2262 2314`): the centre 202/168/117, a saddle 147/124/85 (y 18428-18430), a tan stripe
  189/151/107 (y 18434-18436), a saddle 139/143/107 (y 18440-18442), the strip. The copies: 159/149/115, 129/109/71,
  194/168/127, 122/123/102, and 172/156/118, 137/113/73, 191/165/122, 124/124/104 (their strips lie in the open). The
  strip's own north edge under the rail just west of the box reads 66-88 (x 10586-10592, y 18438, the matrix).
- **The flank** (`tools/bc4_flank.py v 18424 18450 10602 10608 0 0 10618 10628 --layers metal,metal1,acid,acid1b`):
  east of the box the strip's north edge is a line of 37 in chip 2's metal shot (y 18440-18441), 35 in chip 1's and 50
  in chip 2's stripped shot; on the box's columns the same rows read 68-70, 60-70 and 76-79.

### Ambiguities (run 10)

1. **Not seen at any of the three: poly, or diffusion, through the box's own band.** The standing of every buried
   contact in these photos. Each stands on reading like firm copies of its build, in three shots, and on the clean
   shot's saddles where a metal's margin protects the entry.
2. **T6: the copies are firm as drawn and reviewed with their blocks**; none but `shm`'s (R79) has a reading at 1 px on
   record. The clean shot at `lc3`'s and `shm`'s copies shows the same saddle as at T6; that the saddle is a ring line
   on one diffusion and not the block's edge is run 6's reading (a saddle of 110-150 against edges of 50-90 under the
   same metal), not something these copies add.
3. **T6: chip 1's metal shot shows no bump in the plate's band** (one flat dark red band of 8 px), as at `lc3`'s and
   `larr`'s copies; a certain two-net gap of this column is flat too (run 8). The poly's entry rests on chip 2's two
   shots (a bump with the plate's tint between two lines 8 px apart) and on the build.
4. **T7: which way the plate's poly comes into the box is not told apart** (from the south, where the lines read as a
   poly entry, or across the east line from the neck, as `eof` run 115 and `bc2` round 22 had it): one net either way.
   `bl0` drew a finger from the south over the whole box. The head is drawn over the centre, joined to both.
5. **T7's copy in `bl0` is firm as drawn and reviewed there** (2026-11-20), not as read at 1 px. T7's diffusion entry
   does not lean on it: it rests on the clean shot under the thin metal, as `u1`'s and `u2`'s (review round 9).
6. **T16: the clean shot's column x 10604 is at the rim of the rail's protected margin**; the second saddle and the
   strip south of it read greenish (139/143/107, 176/176/139), as the copies' open strips do. The first saddle and
   the stripe are protected at all three places.
7. **The thin metal over T7's box** (and beside T6's) is `bc4`'s `?M` (AMB-065): not read in this run. No contact is seen
   at either: tan and cream in the clean shot where the metal protects them, no green hole.
8. **T15 was looked at and not read** (read in run 11, 2026-12-26: firm). It is `tl1_ub`'s node box mirrored (`trace/tl1.txt`, `B 2551,4663:2575,4692`,
   firm there; here x 9897-9921, y 16896-16925, under the thin metal x 9894-9913). In `tl1` the row `tl1_w4678` leaves
   it; here the poly is a stub (bright at x 9930-9934, its end line at x 9938, field from x 9944). No equation depends
   on it. T14 is not a feature of `tl1`'s cells (`tl1` has `tl1_w4678`'s column at that place).

## Run 11 (2026-12-26): the fourth latch's node box (T15) and the box on `eof_w17000`'s input (T14), drawn firm (R12)

Tom Seddon's session, Claude Fable 5.2, 2026-12-26 22:47 +0000. Re-read item R12, the last two boxes of `trace/eof.txt` in
the region (T14 is its run 110's, `eof`'s Ambiguity 341; T15 the fourth latch's). No transistor and no net changed: `tools/t.sh bc4 sameconn.py
3675a24b` and `.venv/bin/python tools/sameconn.py 3675a24b` both end `connections identical` (2580 nets, 5421
transistors, 0 errors, 0 warnings). Numbers are red unless three are given; "clean" is chip 1's clean shot. Views:
`r11/t15_q.png`, `r11/t14_q.png` (5x, four shots; too blurred to decide anything), `r11/t14_ov.png`, `r11/t15_ov.png`
(6x, the overlays). `tools/bc4_patch.py` is new (mean colour of rectangles; a row or column at 1 px with red minus
green and green minus blue).

### What it establishes

- **T15, firm**: `B 9899,16894:9927,16926` (to its ring) and the stub `P 9906,16898:9937,16919`, in place of `?B
  9892,16901:9930,16923` and `?P 9906,16902:9940,16920`. It is `tl1_ub`'s node box mirrored (`trace/tl1.txt`: `B
  2551,4663:2575,4692` with `P 2540,4668:2573,4688`; x = 12472 - x, y + 12233), a poly end on the foot of the node's
  column. The poly is a stub: nothing leaves it. No equation depends on it.
  The node's arm is split so that its part under the box ends at the box's south outline (`D 9895,16901:9920,16926`;
  review round 12).
- **T14, firm**: `P 9264,16906:9281,16944` (the upright on south through the box; its west edge is x 9264-9265 there:
  review round 12), `D 9256,16924:9285,16942` (a tab of
  diffusion under it), `B 9254,16908:9299,16956` (to its frame) and the corner `P 9264,16942:9290,16961`, in place of two
  `?P`, an island `D 9256,16912:9285,16950` and `?B 9254,16908:9299,16953`. **One poly**: the upright of `eof_w16674`
  runs on through an ordinary buried contact and turns east into the row to `u2`'s gate; the diffusion under the
  contact is a tab that comes from the west, from the capacitor `cap16b`. `eof` run 110 had read two poly ends on an
  island; the nets are the same.
- **Equation**: `eof_w17000` = NOT `eof_w16674` is FIRM (it was DEPENDS). Whole trace: 1,468 of 1,648 firm, 47 INPUT?,
  133 DEPENDS; 513 uncertain items (was 518).

### T15: how it was read

- **Four firm copies of the build, one of them the same stub.** `tl1`'s master, its copies 608 px north and 1,345 px
  south, and the second latch's node box (`B 9402,16771:9440,16793`, plain in `trace/eof.txt`; `tl1` + (6857,12103)).
  `tl1`'s copy 608 px north has no row either (`tools/busl_items.py 2515 4050 2560 4090`: only the cell's `P
  2540,4060:2573,4080`), and both metal shots and chip 2's stripped shot show its end line at master x 2532-2535 where
  ours is at x 9937-9940 (master 2532-2535).
- **The thin metal is not where `tl1` has it**: here x 9894-9904 (`px.py row 16870 9880 9925 2 metal,metal1`: bright x
  9894-9905), over the ring's west side; `tl1`'s, x 2558-2572, lies over the box's centre. So the centre (x 9906-9916)
  is protected in the clean shot and half uncovered in the metal shots, and the metal shots are compared with the
  copies only east of x 9917 (the entry and the stub).
- **Clean shot, the whole box** (`tools/bc4_cmp.py acid1b r 2528 2596 2 4654 4702 2 --at 0,0 --at 6857,12103 --at
  12472,12233,0`): the same at all three. Interior x 9906-9916, y 16903-16915 (185-205; 200/181/122, no green hole).
  West of it a saddle at x 9902 (119-129; master 116-140, the second latch's 105-116) and the column's body beyond
  (165-195): the ring's line inside the diffusion. North a saddle too, y 16895-16899 (112-117; master 97-110; 109-114):
  the box is open to the column. South the box's own outline, y 16921-16927 (45-60; master 40-60), field after it.
- **The stub's entry, five copies by one command** (`tools/bc4_flank.py h 2526 2566 4673 4679 0 0 0 0 --layers
  acid1b,metal,metal1,acid --at` 0,0; 0,-608; 0,1345; 6857,12103; 12472,12233,0). Clean: the stub 108-116 (x 9930-9932), a
  floor of 58-60 over x 9919-9925, the interior 200; the copies' floors 64-80, 57-69, 70-96, 66-101. Chip 1's metal shot:
  a line (66, x 9926), a bump (73, x 9923), a line (57, x 9921), the centre (125, x 9914); the copies 56 | 67 | 55, 58 |
  62 | 49, 54 | 61 | 57, 59 | 67 | 54 at the same master columns: two lines 5 px apart, as run 8's poly entries (6 px,
  bump 61-70) and unlike its certain field gap (11 px, bump 88-92). Chip 2's metal shot: one V, lowest 53 at x 9922,
  9.5 px at half height; the stub twin 608 px north the same from its end line to the band. Chip 2's stripped shot: a
  band of 55-74 over x 9919-9926 (the twin 62-73).
- **No field tint in the band** (`tools/bc4_hue.py row 16909 9904 9948 metal1 --half 2`): green over red 0.28-0.51 on x
  9919-9927, 0.83-0.86 on the field east of the stub's end (from x 9942).
- **The stub is closed** (`tools/bc4_cmp.py metal r 9914 9952 2 16878 16940 2 --at 0,0`; `metal1 ... 3`): body x
  9928-9934, y 16900-16916 (146-152; 145/109/56, orange, where the ground beside it is 155-165/132-137/80-82), its north
  line y 16894-16896, south line y 16920-16922, end line x 9936-9940 (lowest 59-66 at x 9938), and plain ground beyond
  each (134-170, 143-170, 150-158). Chip 1's metal shot the same.

### T14: how it was read

No copy of this build was found; the box lies lengthwise under the thin metal x 9264-9278, so chip 1's clean shot is
protected over it (about x 9256-9288).

- **Down the metal's centre** (`tools/bc4_flank.py v 16898 16970 9270 9276 9256 9260 9290 9296 --layers acid1b`, and with
  `metal,metal1` and `acid,acid1`): the upright (211-228) to y 16906; a dip, 123 at y 16910; a sliver, y 16913-16918
  (192-221); **one line**, 73 at y 16923, under 150 for 6.7 px; cell B, y 16928-16936 (179-196); **one line**, 77 at y
  16942, 6.6 px; a sliver, y 16946-16951 (173-221); a dip, 151 at y 16954; the row's south half (187-207); its south
  edge (135, y 16962); pink field from y 16967. The same five bars lie across the thin metal in both metal shots (chip
  2: 80, 55, 63, 81, 57; chip 1: 110, 61, 62, 101, 88) and in both fringed stripped shots.
- **Cell B is a contact's interior, not a channel** (`tools/bc4_patch.py mean acid1b,acid1` with the rectangles named
  here). Under thin metals the clean shot reads: a channel 240/170/112, 233/160/107, 238/175/127 (the clear's gate of
  the second latch, x 9416-9424, y 16731-16741; of the fourth, x 9895-9903, y 16861-16871; `tl1`'s `rcs_x1` gate, x
  2560-2570, y 4629-4639): red over green by 63-73. A firm box's interior 192/173/114, 200/173/128, 200/181/122 (the
  second latch's node box, `tl1`'s, T15): by 18-27; plain diffusion 191/174/122. Poly over field 216/161/105 (the
  upright): by 55. Field 188/114/121. **Cell B: 192/169/120, by 23**; the bare tab west of the poly 188/166/117. The
  north sliver is 215/164/102 (poly over field), the south one 211/175/116 (by 36, between). Chip 1's fringed stripped
  shot, the same rectangles: channels 217-231 (by 56-77), interiors 164-182 (by 4-25), cell B 176/168/107 (by 7). Chip
  2's stripped shot gives no classes here (channels 97-211, interiors 78-158) and its metal shot has the metal.
- **Each entry is a firm entry's sequence.** Run 6's T2, along its row: the row 197, a dip 121, a bump 162, the box's
  line 76, the interior 188 (`tl1`'s three copies: 181/117/155/70/194, 204/121/176/81/197, 236/111/164/65/194). Here
  from the north 218, 123, 221, 73, 192, and from the south 207, 151, 221, 77, 192. The dips are the window's frame (a
  light line), the heavy lines the diffusion's edges under the poly; the frame's north line runs on east of the poly as
  the north edge of the "lobe" (x 9288-9299, y 16912-16938; `eof`'s review round 130), which is therefore the frame
  over field and not diffusion (its north edge would be at y 16925).
- **The diffusion is a tab on cell B's rows only.** West flank of the same command (x 9256-9260): dark (36-62) from y
  16898 to 16924, bright (127-184; 188/166/117, tan) on y 16926-16939, dark again to y 16952. Along cell B's rows
  (`tools/bc4_patch.py row acid1b 9244 9290 16929 16935`): the capacitor bright to x 9246; a bar, 57 at x 9252, under 100
  for 5.8 px; the bare tab 191 (x 9258-9260); a dip of 108 at x 9265; 182-197 (x 9270-9279); the east edge 43-50 (x
  9284-9286). **The dip at x 9265 is the poly's west edge lying on the tab**, in line with the upright's west edge above
  and the corner's below: that is what shows the poly over cell B and not two poly ends with bare diffusion between
  (bare diffusion and a box's interior have one colour). On the rows north of the tab (`... row acid1b 9244 9290 16914
  16917`) the same columns are dark from x 9249 to x 9263 (37-87, 14 px, pinkish at x 9249-9258).
- **Why the two lines are not gaps.** Each is one edge line (6.6 and 6.7 px at half height) with poly's colour directly
  on one side and the interior's on the other; a poly end, field and a diffusion's edge need 11-12 px (trap 46). No
  pink anywhere in either (`tools/bc4_cmp.py acid1b rg 9240 9312 2 16890 16972 2 --at 0,0`: red over green by 7-26 on
  y 16922-16924 and 9-21 on y 16940-16942, x 9264-9278), where the field 20 px south under the same metal is pink (by 74).

### Ambiguities (run 11)

1. **Not seen: poly through the bands** (T15's entry band; T14's two lines), the standing of every buried contact in
   these photos. T14's poly over cell B rests on the edge at x 9265 and on the frame; with two poly ends on the tab
   instead the nets are the same.
2. **T14's class of cell B rests on chip 1's two stripped shots.** Chip 2's metal shot has the thin metal over it and
   its stripped shot is dark or ghosted there (as at run 6's boxes). The five bars are in all five shots.
3. **T14's slivers**: the north one has poly-over-field colour in the clean shot and reads nearer an interior in chip
   1's fringed shot (201/179/110); the south one is between in both. Whether the window reaches under them is not
   told apart; nothing depends on it.
4. **The tab and the capacitor** (`bc2`'s `?D 9245,16922:9262,16942`, `trace/bc2.txt`; not edited, and no equation
   depends on it). (**Settled 2026-12-28**, `bc2` run 18: the control is measured, firm; see Corrections at the end.) It reads joined: on the tab's rows one bar of 5.8 px lies between the capacitor's body and the
   bare tab, with no pink (green 1-13 over blue), in the middle of the 29 px gap between the thin metals x 9228 and
   x 9271 (trap 2's gap bar), where the rows north and south have 14 px of dark with pink in it; and in chip 2's
   metal shot the capacitor's bright body runs 3 px further east on the tab's rows (100-110 at x 9252 against 59-67).
   Not controlled against a bar across one certain diffusion in such a gap: for `bc2`'s R12.
5. **The thin metal x 9271 over T14** has no contact there (`eof` review round 130: no widening, no hole; here cell B
   is tan with no green hole). The metal over T15's ring is `eof`'s `M 9899,16655 ...`, plain.
6. `eof`'s Ambiguity 341 is settled by this for the join of upright and row; its second half (the capacitor) is item 4.

## Run 12 (2026-12-26): the six `?M` of `bc2_e15343`'s thin metal read at their own places and drawn `M` (R12, R41, AMB-065)

Tom Seddon, on Claude Fable 5.2, 2026-12-26 23:28 +0000. A re-read: no shape moved, six `?M` of `trace/bc4.txt` lose
their `?` (lines 37-48 of run 2's piece `dec1`). Method: tracing guide, trap 27's last paragraph (`eof` runs 82-83,
`tl5` run 6). Commands run as `tools/t.sh bc4 ...`; numbers in `cache/scratch/bc4/survey.md` ("run 12"), views in
`cache/scratch/bc4/r12/`. `tools/bc4_r12_m.py` is the loop over the six stretches (its docstring names them and the
copies).

### What it establishes

- **Traced, firm: `bc2_e15343`'s thin metal is one metal from `bc2`'s port (9551,16370) to its end pad (9554,17518)**,
  with no pad and no contact on the way (run 2 and its review round 2 had the second half; the first was the six `?M`).
- Nothing else changes: no net, no transistor, no equation (`tools/sameconn.py`: the `?` marks are not connections).
  `tools/unsure.py --equations eof_w17427`: still `INPUT?` ("input cut off from its driver without ?: bc2_e15343"),
  now for `bc2`'s four `?M` of the same wire alone.
- **What is not shown, here as at every such stretch** (trap 27 (b)): a break inside an outline bar of what lies
  beneath, where both metal shots are dark right across: at most 8 rows running at A, B, D, E and F and 11 at
  C (5, 5, 11, 8, 2, 4; table below), against 12 px for the smallest gap seen between two metals' ends in this logic
  (trap 33). And at C chip 2
  does not show the metal on the box's 21 centre rows at all.

### The stretches and what lies under them

`tools/tl3_thin.py 9543 9562 16360 17060 --thr 176 --min 8` (neither metal shot shows the bright body for 14 px or
more) and `.venv/bin/python tools/busl_items.py 9536 16375 9572 17035`:

| | y | under the metal |
|---|---|---|
| A | 16381-16420 | the west part of `eof_w16562`'s load tie and the plate's foot (T1: `B 9551,16388:9589,16420`, inverter `u1`) |
| B | 16447-16491 | the second latch's inverter's output box, as wide as the metal (T2: `B 9548,16455:9568,16475`), and its finger `D 9553,16469:9567,16507` |
| C | 16598-16640 | the tie box of the latch's upper load (T3: `B 9538,16599:9564,16627`; `tl1_ua`'s build), two bars (y 16600-16614, 16623-16638) |
| D | 16709-16749 | the tie box of the latch's lower load (T4: `B 9530,16722:9562,16742`; `tl1_ub`'s build) |
| E | 16835-16881 | no box: the lower node's strip lengthwise under the metal's east half (`D 9556,16727:9574,16899`) and the west end of the gate row `P 9545,16850:9622,16869`; two bars (y 16837-16858, 16865-16879) |
| F | 16987-17028 | the west part of `eof_w17000`'s load tie (T5: `B 9551,16995:9589,17027`, inverter `u2` = `u1` moved 607 px south) |

Copies of what lies under B-E (run 6: the pair is `tl1`'s cells `tl1_ua` + `tl1_ub`, the metal at W's place): `bc2`'s
pair 608 px north under the same metal (its four `?M`); `tl1`'s master and two copies under thin metal W, moved by
(-6857,-12103), (-6857,-12711) and (-6857,-10758), firm since `eof` run 83; and **with no metal over it, the fourth
latch**, the mirror image (x' = 19329 - x, y' = y + 130; run 7), whose T11 is also the uncovered copy of `u1`'s build
(A; F is read against it at y' = y - 477), and `tl3`'s latches A and B.

### How it was read

**The metal's lines.** On plain stretches (`eof_edgepair.py 9544 9563 17060 17150 --brief`, and `... 16510 16590`,
`... 16900 16980`): west line x 9542-9543, east x 9564-9565 in both metal shots, 21-23 px apart, both on 76-88 of
81-91 rows, neither on 0 or 1.

**Across the stretches** (`bc4_r12_m.py`, 4 rows of plain metal at each end; rows with both lines / west only / east
only / neither, window 3 px), and **which lines are what lies beneath** (`bc4_r12_m.py --layers acid1b`: the same test
on the clean shot, where there is no metal):

| | rows | chip 2 metal | chip 1 metal | clean shot at the same x |
|---|---|---|---|---|
| A | 48 | 40 / 8 / 0 / 0 | 29 / 17 / 1 / 1 | east line (x 9562) on 21 rows, west on 5 |
| B | 53 | 50 / 1 / 2 / 0 | 31 / 17 / 2 / 3 | west line (x 9545) on 24 rows, y 16451-16473; east on 2 |
| C | 51 | 42 / 0 / 7 / 2 | 38 / 1 / 10 / 2 | west (x 9540) on y 16608-16622, east (x 9563) on y 16601-16607 and 16625-16635 |
| D | 49 | 42 / 3 / 3 / 1 | 35 / 5 / 9 / 0 | east on y 16707-16719 (the row y 16695-16713), then none |
| E | 55 | 55 / 0 / 0 / 0 | 50 / 5 / 0 / 0 | none on 55 rows |
| F | 50 | 44 / 6 / 0 / 0 | 25 / 25 / 0 / 0 | east (x 9562) on 21 rows, west on 5 |

Controls, by the same commands: the pair moved sideways (`bc4_r12_m.py --brief --shifts="-8,-5,5,8"`): chip 2 has
both lines on 0-21 rows (the 21 at C, moved -5; 12 and 14 at B, 13 at D) where the metal's own places have 40-55; the
uncovered copy (`bc4_r12_m.py --at lat4 --brief`): both lines on 0-11 rows in chip 2 and 0-12 in chip 1, neither on
31-44 and 9-37. With the window at 3 px the uncovered copy does show single lines at these x on some rows (the boxes'
own), so the next test takes the window at 1 px and the controls row by row.

**The rows with a line of the metal's own** (`bc4_r12_m.py --own --xw 9543 --xe 9564 --win 1 --d 20`: a line within
1 px of the metal's place and at least 20 deep that neither the clean shot at ours nor the same metal shot at the
uncovered copy has on that row or the next; in brackets the longest run of rows without one; `either`: in either
metal shot):

| | chip 2 | chip 1 | either | the longest run lies on |
|---|---|---|---|---|
| A | 34 of 48 (5) | 30 (12) | 35 (5) | y 16386-16390, the box's north outline and the plate's foot |
| B | 44 of 53 (5) | 33 (15) | 44 (5) | y 16475-16479, the box's south outline |
| C | 31 of 51 (8) | 25 (12) | 31 (8); **11 without chip 2 on the box's rows** | y 16601-16611 and y 16623-16630, the box's north and south bands (see below) |
| D | 37 of 49 (8) | 32 (10) | 40 (8) | y 16716-16723, the box's north outline under the row's south edge |
| E | 48 of 55 (3) | 44 (4) | 53 (2) | y 16843-16844, the gate row's north edge |
| F | 42 of 50 (5) | 23 (20) | 45 (4) | y 16994-16997, the box's north outline |

**What that test is worth** (review round 13, findings 1 and 2; the first write-up gave it at the default depth of 6
as "runs of at most 6" and leaned on it). (i) On rows that are dark right across in chip 2 (y 16716-16723 at D:
every sample from x 9536 to x 9572 under 45; y 16842-16845 and y 16870-16873 at E) it still finds "lines" 7-18 deep,
which are no evidence (trap 27's last paragraph); `--d 20` drops them, and the figures above are with it. (ii) The
figures move with the window and the places: the pair moved 1 px, or a window of 3 px, gives runs of 12-26 rows in
one chip or the other at A, B, C, E and F; they are read beside the row strings, chip by chip, not as a measure.
(iii) The reviewer, with 1 px text maps of both metal shots and the clean shot at ours and at the mirrored uncovered
copy, found no run over 6 rows (A, y 16386-16391) on which nothing in either chip shows the metal, C's centre rows
apart.

**C is the case of trap 27 (b)** (review round 13, finding 1; the first write-up had only B so). On the box's centre
rows (y 16608-16628) chip 2's two lines stand at x 9540 and x 9563 (`eof_edgepair.py 9543 9564 16606 16628 --win 5
--rows`), the west one where the clean shot has the box's own (x 9540-9541; its east one at x 9560-9561): with a 1 px
window chip 2 has both lines on 2 of 21 rows at the metal's place and on 14 with the pair moved by -2 px
(`eof_edgepair.py 9543 9564 16606 16626 --win 1 --brief --shifts="-3,-2,-1,1,2,3"`), and the clean shot has its pair
at -3 px on 15 rows (`... --layers acid1b --shifts="-4,-3,-2,-1,1"`). The `--own` test counts chip 2's east line
there as the metal's because the clean shot's is 3 px inside it; it is not shown to be. The mirror mapping is also
not right to the pixel at this box (the uncovered copy's own pair fits best 7 px off; `eof` draws the two boxes 3 px
apart). **So on those 21 rows chip 2 does not show the metal.** What does: chip 1's metal shot has the pair at the
metal's own place (both lines on 14 of 21 rows, 15 with the pair moved by -1 px, 6 at +1, 0-3 at -3, -2, +2, +3; its
west line is weak, 7-15 deep); and the clean shot at the box's centre is protected, as at the four copies under a metal
and not as at the three with none (`px.py pt 9550,16619 metal1,metal,acid1b,acid1 --r 2` and the same point at each
copy): 198/172/126 at ours, 179-190/171-174/130-142 covered, 79-95/73-95/60-75 uncovered. Chip 1's metal shot at
that point reads 223/189/82 at ours against 111-149 at the uncovered copies, but 141-184 at the covered ones: it
does not separate the two groups (trap 27: a box's centre is bright with or without a metal). The lines reach the
box's outline at both ends in both chips. This is the standing of `tl1_ua`'s three tie boxes under W (`eof` run 83,
review round 99).

**B is the case of trap 27 (b)**: the box is as wide as the metal, and its own lines stand 3-4 px inside the metal's.
Where no metal covers the build they are at x 9545-9546 and x 9567-9568 (mirrored back; `eof_edgepair.py 9764 9786
16580 16606 --rows --win 6`, both chips; the clean shot at ours: x 9545). At ours chip 2's west line stays at x 9542
on every row from the field north of the box (y 16445-16452) through the box's rows to y 16476, and at 1 px (the mean
brightness of rows y 16458-16463 and y 16464-16471, x 9534-9574) it is a minimum of 33-34 at x 9542, then a ridge of
74-119 at x 9545-9548, then the box's own west line (30-32 at x 9551-9552); the uncovered copy, mirrored, is flat
(100-110) to x 9541 and has its one minimum (32-36) at x 9545-9546. So the line at x 9542 is not the box's. The east
line is the box's own on rows y 16464-16471 (x 9567).

**The clean shot under the metal's body** (`bc4_patch.py mean acid1b`, x 9548-9558 on each box's centre rows, and the
same rectangle at each copy): chip 1's metal lay over each.

| | ours | covered copies (`bc2`, `tl1` x3) | uncovered (fourth latch, `tl3` A, B) |
|---|---|---|---|
| A, y 16398-16410 | 150/130/103 | - | 107/99/77 (T11) |
| B, y 16460-16470 | 122/102/71 | 124-133 / 105-113 / 74-77 | 53-70 / 33-45 / 27-37 |
| C, y 16610-16620 | 146/125/107 | 142-169 / 118-147 / 107-123 | 49-66 / 41-45 / 41-44 |
| D, y 16728-16738 | 165/137/95 | 156-163 / 126-136 / 97-100 | 116-144 / 101-132 / 71-91 |
| E, y 16852-16867 | 145/105/77 | 142-146 / 105-122 / 77-85 | 69-82 / 45-52 / 34-40 |
| F, y 17005-17017 | 151/133/98 | - | (T11, as A) |

D separates least (red over green by 27 against 11-17), A and F against one copy only.

**The margin lines of chip 1's fringed stripped shot** (trap 4; on a plain stretch x 9540 and x 9569:
`eof_edgepair.py 9540 9568 17060 17150 --layers acid1 --brief`; `bc4_r12_m.py --xw 9540 --xe 9569 --layers acid1`):
both on 30, 30, 21, 13, 45, 36 rows and neither on 0, 3, 3, 10, 0, 0 (A-F); at the uncovered copy both on 0-9 and
neither on 13-42. Weak at D, and the uncovered copy has single lines there too (32 rows at B): support, not proof.
**At C it is no evidence**: that shot is blotted over the box at ours (75/65/23 at (9550,16619), where `bc2`'s and
`tl1`'s copies read 181-197/151-165/106-117; review round 13).

**No pad.** The two lines stand 25 px or more apart on no row of A, C, D, E, F in chip 2 and on 13 rows of B, where the
east line found is the box's own at x 9567-9568 (above); the views (`r12/g_A.png` to `g_F.png`: `tools/eof_gamma.py`,
five shots at 5x, the metal shots brightened) show no square ring and no widening, and the mosaics `r12/mo_bc_m.png`
and `mo_de_m.png` (chip 2's metal shot at 4x: ours, `bc2`'s and `tl1`'s three) show the same picture at all five
copies, bar for bar.

**No contact.** `eof_greenw.py 9543 9565 16375 17035` (the clean shot, green over red between the lines): four dark
slivers 2-4 px wide (80/97/67, outline pixels) and nothing else, where the end pad's hole is one patch 14 px wide of
109 px, 149/178/103 (`eof_greenw.py 9543 9565 17494 17540`). Under the body on the centre rows the clean shot is red
over green by 19-38 at every stretch and green over red by 8 in the pad's hole (`bc4_patch.py mean acid1b,acid1,acid
9549,9557,17514,17522 ...`). The two fringed stripped shots decide nothing here: chip 1's is green under plain
stretches of this metal too (392 px at y 16904-16931), and both read green or neutral at the centre of the `tl1_ua`
box (C: `eof_map5.py 9534 16596 9570 16632 2` against `eof_map5.py 9536 17500 9572 17536 2`), as trap 27 (d) says
they do with or without a metal.

**`bc2`'s four stretches of the same wire** (not this claim's file; measured for whoever takes them, not looked at in
views and not reviewed): `bc4_r12_m.py --own --at bc2 --xw 9543 --xe 9564 --win 1` gives a line of the metal's own on
42 of 53, 36 of 51, 47 of 49 and 55 of 55 rows in chip 2 (longest runs without: 8, 7, 2, 0) and 33, 39, 45, 52 in chip
1 (9, 9, 4, 3), for the copies of B, C, D and E.

### Ambiguities (run 12)

1. **A break inside an outline bar is not excluded** (trap 27 (b)): where a horizontal line of what lies beneath is
   dark right across, neither metal shot has a line of the metal's own for 5, 5, 11, 8, 2 and 4 rows running (A-F, at
   20 deep, C without chip 2 on the box's rows; at the default depth chip 1's weak west line covers C's north band.
   The reviewer's own reading: no run over 6 rows, C's centre apart).
2. **C rests on chip 1** (above): chip 2 does not show the metal on the box's 21 centre rows; chip 1's pair there has
   a weak west line, and its fringed shot is blotted. The clean shot's protected centre says chip 1's metal lay over
   the box; nothing says so for chip 2 but the lines reaching the box's outline at both ends.
3. **The "own" test rests on the registration of the shots** (about 1 px here) and on its window: at B the metal's
   west line (x 9542) and the box's own (x 9545-9546) are 3-4 px apart, and the 1 px profile is what separates them
   (the reviewer read the same in both chips: the uncovered box is dark at x 9544-9552 and bright at x 9542).
4. **A and F have one uncovered copy** (T11) and no firm covered copy of `u1`'s build; their reading rests on the west
   line, which the clean shot lacks on all but 5 rows and T11 lacks on the box's rows.
5. Chip 1's metal shot is the weaker one at A and F (its east line is missing on 17 and 25 rows: as on plain
   stretches of W, `eof` run 83): there the reading is chip 2's west line and chip 1's west line. A bright spot at
   about (9558,16416) is chip 2's alone and has no hole under it (the reviewer).

## Run 13 (2026-12-27): R53 for the region (no metal is drawn through a gap), and the E rail's step redrawn (R102)

Tom Seddon, on Claude Fable 5.2, 2026-12-27 01:47 +0000. One batch: a re-read in three pieces (the whole region by
measurement; two places read at their own rows) and one geometry fix. Views in `cache/scratch/bc4/` (`r13_*.png`, not in
git); every figure names its command. Commands are run from the repository's root without `TRACE` unless they say so.

### What it establishes

- **R53 for x 9000-11000, y 16300-18550: as drawn.** No drawn metal of 40 px or less (any file's: `eof`, `bc4`, `bc2`,
  `trunks`, `regs`, `cdp4`, `bd1`) has a stretch of bare ground under it, and no line is drawn through a pad from which
  its metal stands off. Traced, by measurement; two places also in views.
- **The thin metal x 9887-9909 runs onto the pad of gate 2 (9912,16391)** (`eof`'s `M 9898,15988 y16391`), across 82 px
  where neither metal shot shows its body: its two edge lines are found down to the pad's ring. Traced.
- **The thin metal x 9888-9909 runs onto the pad of gate E' (9913,17001)** (`eof`'s `M 9899,16655 y16998 x9913`), the
  same way. Traced.
- **Geometry (R102's named item): the E rail's step.** `M 9810,17000:9858,17265` is now `M 9810,17000:9858,17190` and
  `M [ 9810,17186 x9884 y17230 x9830 y17223 x9810 ]`: the rail widens to x 9809-9884 round the land's contact
  (9844,17205) at y 17188-17222 and goes on south as x 9829-9884 (`eof`'s `M 9830,17225:9884,17530`). The old piece
  drew metal at x 9810-9828, y 17226-17265, where there is none, and left out x 9858-9884, y 17188-17225. No
  connection changed (below).
- **Geometry (review round 14): the M rail's two widenings east over its lands**, in `trace/eof.txt`:
  `M 9682,17206:9707,17290` and `M 9686,17436:9707,17500`. The rail (drawn x 9640-9686 and x 9640-9690) has its east
  edge line at x 9708-9711 in both chips on y 17218-17282 and on y 17440-17496, and at x 9689-9692 above, between and
  below (`tools/areg_r6.py ext 17170 17330 8 9620 9730` and `ext 17400 17560 8 9620 9740`; the rows y 17448-17472 cross
  the oval contact's ring). No other metal touches either widening. No connection changed ("Review", round 14).

### How it was read (R53)

`tools/bc4_r53.py` (new) reads the flat `M` and `C` items of every trace file (no placed cell has metal in the
region) and works on the straight pieces of paths, rectangles and polygons 40 px wide or less: 226 pieces when the
run was reviewed, 228 with the M rail's two widenings. The counts below are of the tool as it stands after round 14
(its `--best` test asks for yellow, red and green: below).

- **`list 9000 16300 11000 18550`**: 13 contacts lie on a piece 30 px or more from both ends of its path (a line drawn
  through a pad). In the region: `eof`'s seven, (10353,17127), (10441,16650), (9962,16344), (10094,16866),
  (9227,16735), (9313,16822), (9965,16952), and `trunks`' two, (10358,18470) and (10075,18080) (its run 6: R53's test
  there). The others are `cdp4`'s at y 13549-13636 and `bc2`'s (9227,16130). With them the pad (10441,16864), where two
  paths of one net meet end to end.
- **`tools/bc2_r11.py X,Y --clean` at those eight pads of `eof`'s** (`bc2` run 17's tool: four arms of 60 px in both
  metal shots and the clean shot; that run read (10094,16866) and (9227,16735) for R11). On both sides where the line
  is drawn through, each chip has the ring and then metal: 15-22 px without metal (north then south, chip 2 / chip 1:
  18/20 and 19/17 at (10353,17127); 18/19 and 19/18 at (10441,16864); 18/21 and 19/18 at (9962,16344); 18/21 and 17/15
  at (10094,16866); 17/19 and 18/18 at (9227,16735); 18/22 and 16/18 at (9313,16822); 21 and 17 in chip 1 at
  (10441,16650); 20 and 20 in chip 1 at (9965,16952)), and the clean shot is
  protected from the body to the hole. Chip 2 has no bright centre at (10441,16650) and (9965,16952) and is dark for
  44 px across each (24 and 21 px, 23 and 22 px to the body): there the reading is chip 1's and the clean shot's. A
  pad's own line gave 13-21 px in `bc2` run 17, a metal that passes 30 px and more with ground between; the other
  two sides of the pads show that where a metal lies there (30-41 px, ground or open poly between).
- **`ends 9000 16300 11000 18550`**: 122 ends of paths that no other drawn metal covers; for each the nearest drawn
  metal on the same line within 80 px beyond it and the follower's test over the gap. No gap has metal in it: bare on
  all but the 0-12 px the end's own pad reaches past the path's end point (the one line the tool flags, the west side
  of the pad square (9227,16735), is 17 bare px of 20 to `bc4`'s metal x 9184).
- **`test 9000 16300 11000 18550`** runs the follower's metal test (median of 7 px across, red over 177 and green over
  128, as `tools/tl5_tracks.py`) along each piece and 30 px past its ends, and prints the stretches of 20 px or more
  where neither chip passes and 20 px or more lie under drawn metal: 82. That test fails on a thin metal that lies
  half on an edge, so the same with **`--best 176`** (some 3x3 mean across the drawn width with red of 176 or more
  **and green of 128 or more**: `tools/tl3_thin.py`'s test with the follower's green added after review round 14,
  because chip 1's open poly reaches 171-189 in red with green 96-104, as at x 9250-9256, y 16735; bare ground,
  126-165 in red, fails it too): 38 stretches of 20 px or more, at these places in the region:

  | Place | Stretches (y) | What it is |
  |---|---|---|
  | `bc2_e15343`'s metal x 9551-9555 | 16383-16418, 16449-16489, 16711-16747, 16837-16858, 16989-17026 | A, B, D, E, F of run 12 (C is 15 and 16 px), firm since then |
  | the same, 17496-17517 | 22 px | the end pad's ring (run 2: the metal ends on it) |
  | the thin metal x 10477-10491 | 16500-16537, 16977-17014, 17457-17492, 17716-17754 | over four boxes: `eof` run 84 (AMB-060, resolved); the fifth, 16247-16277, is in `bc2`'s region |
  | the thin metal x 9391-9413 | 17283-17321 | over `u3`'s west box (`eof`'s comment at `trace/eof.txt` 7840-7846). Run again: `tools/eof_edgepair.py 9391 9412 17276 17328 --layers metal,metal1,acid1b`: both lines on 53 of 53 rows in chip 2, 36 in chip 1; the clean shot has the east line on 1 row |
  | the thin metal x 9887-9909 | 16309-16337, 16340-16364, 16370-16391 | **beside the pad of gate 2: read here** (below) |
  | the thin metal x 9888-9909 | 16977-17027 | **at the pad of gate E': read here** (below) |
  | `bc4`'s metal x 9184 | 17017-17036 (20 px) | the ring of its end pad (9183,17040): `bc2_r11.py`: 22 and 21 px (a ring of 16 and 15 with a dim shoulder inside), the clean shot protected to the centre; south of the pad open poly, no metal |

  At 14 px or more the same test gives 189 stretches: the rings of the pads (14-22 px, on the side a line arrives
  from), the bars over boxes above, and bars of 14-19 px over rows' edges. None of 25 px or more lies beside a pad
  but the two read here.
- **One chip alone** (`--best 176 --chip 1 --min 20`, then `--chip 2`: 94 and 69 stretches, the both-chip ones and
  the pads' among them; chip 2 has bare ground that passes the test,
  trap 30, and either chip has blots). Where one chip is dark for 20 px or more away from a pad and the other is not,
  the other chip's two edge lines were read across the stretch (`tools/eof_edgepair.py XW XE Y0 Y1 --layers
  metal,metal1,acid1b`, the lines' x from a plain stretch beside it; `tools/eof_hpair.py` for the two rows):

  | Metal | Dark in | Both lines, rows | The clean shot there |
  |---|---|---|---|
  | x 10311, y 16846-16900 (`eof`'s NOR output) | chip 1 (a blot; chip 2's centre 217/187/112) | chip 2: 53 of 55 | no pair; west line on 7 rows |
  | x 9600, y 16660-16700 | chip 1 | chip 2: 40 of 41; chip 1: 37 | no pair; 3 rows |
  | x 9228, y 17150-17192 | chip 2 | 43 of 43 in both | no pair; 6 and 3 rows |
  | x 9553, y 17670-17712 | chip 2 | 43 of 43 in both | no pair; west line on 14 rows, east on 4 |
  | x 9551, y 16300-16345 (`bc2`'s piece to the port) | chip 2 | chip 2: 46 of 46; chip 1: 45 | no pair; 10 rows |
  | x 9012, y 16776-16806 | chip 1 | chip 2: 31 of 31 | a pair on 5 rows (an outline beneath) |
  | x 9056, y 16665-16720 | both, by the median test only | west line on 56 of 56 rows in both; body never dark (`tools/tl3_thin.py 9048 9064 16660 16725 --thr 176 --min 8`) | east line on 13 rows |
  | y 17605, x 9330-9415 | chip 1 (a blot, 74 px) | chip 2: 86 of 86 columns, body bright throughout | - |
  | y 17562, x 9365-9395 | chip 1 | chip 2: 26 of 31, body bright throughout | no pair; north line on 4 columns |
  | x 10484 (lines x 10474, 10495), y 16625-16658 | chip 2 (16631-16652) | 34 of 34 in both | east line on 34 rows (its own, x 10493-10494), west on 10: no control here |
  | x 10484, y 16685-16715 | chip 2 (16690-16710) | 31 of 31 in both | east line on 31 rows, west on 0: no control here |
  | x 10484, y 17172-17208 | chip 2 (17177-17203) | 37 of 37 in both | no pair; east line on 10 rows, west on 1 |
  | x 10484, y 16280-16312 (across the region's north edge) | chip 1 (16282-16304) | chip 2: 28 of 33; chip 1: 15; the west line on all 33 rows in both, no row with neither | none |
  | x 9271 (lines x 9258, 9283), y 16902-16932 | chip 2 (16908-16927) | chip 2: 31 of 31; chip 1: 24, the east one alone on 7 | - |
  | x 9142 (lines x 9131, 9153), y 16685-16723 | chip 1 (16690-16718) | chip 2: 39 of 39; chip 1: 30, the east one alone on 9 | none |
  | x 9899, y 16695-16805 | chip 2 (16700-16727, 16759-16801), chip 1 (16734-16755) | chip 2: 111 of 111; chip 1: 75 | - |
  | x 9899, y 16886-16946 | chip 2 (16891-16944) | chip 2: 56 of 61; chip 1: 48 | - |
  | x 10008 (lines x 9997, 10019), y 16452-16482 | chip 1 (16458-16477) | 31 of 31 in both | none |

  The last nine rows were added after review round 14, which found the table short of what the two lists hold (the
  reviewer read x 10484, x 9271, x 9142, x 9552 and x 9899 itself, all continuous: at x 10484 with the lines of the
  `acid` shot's margins as well, 60 of 61 rows, and the gap at x 10397 as the control, where the lines break for 22-26
  rows). The table now holds every stretch of the two lists that is not at a pad, not one of the both-chip table's and
  not on `bc2_e15343`'s metal (run 12's A-F, C among them: x 9552, y 16623-16649), but for `bc2`'s part of x 9898
  north of y 16300 and the track x 9099 at y 16666-16718, which is `eof` run 127's reading (the same blot of chip 1;
  `trace/eof.txt` 1729-1736). The thin metal x 9898 at y 16285-16305 is the north end of the stretch read below.
- **R53's named places** (`tools/tl5_tracks.py v X Y0 Y1`): no metal in both chips at x 10397, y 16485-16557 and
  y 16267-16299; x 10268, y 16875-16904; x 10311, y 16918-16947; x 10441, y 17175-17230; and x 10441, y 15790-15822
  (`bc2`'s region). At none of them does any file draw metal (a point test against every drawn `M`: (10397,16520),
  (10397,16285), (10268,16890), (10311,16932), (10441,17200), (10441,15800) and (10441,15810)): each is two metals in
  the trace, as `eof` runs 55-68 drew them. The thin metal x 10476-10492 is the third row of the table.

### The two places beside a pad

- **x 9898 to the pad of gate 2** (the pad's metal `M 9895,16374:9933,16410`). `tools/eof_edgepair.py 9887 9909 16296
  16378 --brief --layers metal,metal1,acid1b --shifts="-6,-4,-2,2,4,6"` (83 rows, down to the pad's ring): chip 2 has
  both lines on 65 rows and the east one alone on the other 18 (runs of 6 rows at most; no row with neither); chip 1
  both on 69, one on 13, neither on 1. The clean shot has neither line on 81 rows and the west one on 2, so the lines
  are not the diffusions' beneath (the clear's column x 9886-9921 above y 16317, the stack's east edge x 9894 below);
  it has a pair of its own 6 px further west on 33 rows. Pairs moved 4 and 6 px: both on 0, 1, 5 and 0 rows in chip 2
  and 0, 0, 19 and 0 in chip 1 (at 2 px they fit about as well, 61 and 74 rows in chip 2: the window is 3). On
  y 16379-16400 (the same command, 22 rows) the west line runs on, on 22 rows in each chip, and the east one is gone (1
  and 0 rows): the pad's metal reaches east to x 9933. View `r13_p2.png` (4x, both metal shots and the clean shot):
  the two lines with bright dashes between them come down into the pad's ring in both chips, and the clean shot's
  pink strip under the metal runs unbroken to the pad's salmon with its green hole. `bc2` run 17 read this pad's
  four sides for R11 (as drawn) and called y 16312-16334 its weakest place; this is the row-by-row reading of it.
- **x 9899 to the pad of gate E'** (`P 9902,16986:9930,17014`, `C 9913,17001`). `tools/eof_edgepair.py 9888 9909 16930
  16988 --brief --layers metal,metal1,acid1b --shifts="-6,-4,-2,2,4,6"` (59 rows): chip 2 both lines on 59; chip 1 both
  on 48 and one on 11; the clean shot neither on 57 and the east one on 2 (a pair of its own 6 px west on 21 rows).
  Pairs moved 4 and 6 px: 0, 0, 2 and 0 rows in chip 2, and 0, 0, 14 and 4 in chip 1. On y 16989-17010 the west line
  alone (22 and 17 rows; the east one on 1 and 3): the metal turns east onto the pad there. View `r13_p3.png`: as at
  gate 2. `eof` run 128 read this stretch the same way (`trace/eof.txt` 7977-7984).

### The E rail's step (R102)

`tools/areg_r6.py ext 17150 17290 6 9790 9905` (a wide metal's bright extent and its edge lines, row by row, both
chips): edge lines at x 9808-9810 and x 9863-9867 on y 17156-17174 (the rail; drawn x 9810-9858); x 9808-9809 and
x 9884 on y 17192-17198 (bright x 9814-9875 with the contact's ring inside); x 9813-9818 and x 9882-9884 at y 17222;
x 9828-9832 and x 9884 from y 17228 on (`eof`'s piece, drawn x 9830-9884). Views `r13_erail.png` (3.4x, three shots,
every trace outlined, before) and `r13_erail_ov.png` (4x, both metal shots, after): the block's south-west corner is
at about (9829,17222). `C 9844,17205` and `C 9853,17256` lie inside the metal as before.

    tools/t.sh bc4 sameconn.py e99d944f            ->  connections identical
    .venv/bin/python tools/sameconn.py e99d944f    ->  connections identical

`.venv/bin/python tools/amr_supply.py 9834,17100`: the piece is one with the VSS net by drawn metal (407 labels).

The rail's south port moved with the piece's end (`ports.d/bc4.txt`, after review round 14, which checked the outline):
`vss M 9830-9884,17230`, was `9810-9858,17265`, where the piece no longer has metal. Same rail, same side; it meets
`eof`'s port `vss M 9857,17225` at 5 px where it met it at 40 (`tools/ports.py --prefix bc4`: 13 meetings, no port
without a partner, before and after).

### Ambiguities (run 13)

1. **The test's floor.** A gap between two metal ends shorter than a pad's ring or a bar over an edge (under about
   14 px) is not told from them by any test used here; R53's own shortest gap, 12 px at (10441,15400-15412), is of that
   size (`bc2`'s region). What was excluded is bare ground of 14 px or more under drawn metal away from boxes and
   rings, and of 20 px or more anywhere.
2. **Over a box the metal's body is not seen** (trap 27): the rows of the first four table rows rest on the runs
   named there, not on this one.
3. **Chip 2 shows no bright centre at the through pads (10441,16650) and (9965,16952)**: the rings there are chip
   1's, with the clean shot's protected strip.
4. **Other files' lines in the region were measured, not read in views**: `regs`' and `trunks`' rows that end on the
   pads at x 9764-9777 (y 18081-18425) show their ring on the line's side as two dark lines of 4-7 px with a lighter
   sliver of 4 px between (19-24 px in all; `tools/bc2_r11.py 9764,18167 9764,18255 9764,18342 9777,18425 9770,18081
   --clean`, E arm), where a pad's own line usually has one. The clean shot is protected through it and has one dark
   line there: read as the east edge of the pad's poly box under the arriving metal (as `bc2` run 17 found at
   (10048,16172)). Not excluded by a view; those wires are `regs`' and `trunks`'.
5. Not tested: pieces that lean more than 4 px (`trunks`' 35 px diagonal at (10253,18070): the reviewer of round 14
   looked at it, continuous), metals wider than 40 px, and metal in placed cells (none in the region).
6. **The rails' outlines were not surveyed** (round 14): the two widenings of the M rail were found by the reviewer in
   a view, not by a tool of this run. The rails wider than 40 px, the horizontal rails among them, may have other
   widenings and steps that are not drawn: R102's kind, geometry, for the run that takes R102 here
   (`tools/areg_r6.py ext` down each rail).
7. At x 10484, y 16625-16715 the clean shot has an east line of its own within 2 px of the metal's, so the clean shot
   is no control for the east line there; the west line (which the clean shot has on 10 of those 65 rows) and the
   reviewer's control at the gap x 10397 carry it.

## Run 14 (2026-12-27): R102 for the region: the strong flags of `tools/bc1_r16.py` read, 28 outlines redrawn; the rails' outlines

Tom Seddon, on Claude Fable 5.2, 2026-12-27 02:58 +0000. One batch of re-reads in five pieces (the W column, the E
column, the east rail column, the rails' outlines, the flags left as drawn). Views in `cache/scratch/bc4/r14/` (not in
git); every figure names its command. Commands are run from the repository's root without `TRACE` unless they say so.

### What it establishes

- **R102 for x 9000-11000, y 16300-18550: geometry only, no connection wrong.** `tools/bc1_r16.py 9000 16300 11000
  18550 --file eof` cuts 436 rectangles of `trace/eof.txt` (616 flags), `--file bc4` 36 (43 flags), `--file bc2` 4 (4
  flags). Strong by R102's rule (8 px or more in three shots with one sign, 10 or more in two, or no line in all four):
  99 on 69 rectangles of `eof`, 6 on 6 of `bc4`, none of `bc2` (`tools/bc4_r102.py FLAGS --all`, new, lists them with
  what every file draws along the same cut). Each was cut again with `tools/wl_edges.py` (through
  `tools/bc3_lines.py`) at two or more columns or rows clear of its neighbours, and looked at in a 3x view with every
  trace outlined. Traced, by measurement.
- **28 rectangles of `trace/eof.txt` and one rail piece are redrawn, and two rectangles added** (the table below):
  each stood 6-14 px past or short of a line of its own that three or four shots show at two cuts or more (the gates
  A' and B', 3-7 px: drawn with gate C'). `tools/t.sh bc4 sameconn.py 7902a987` and `.venv/bin/python
  tools/sameconn.py 7902a987` both end `connections identical`, before and after review round 15's fixes. Seven sizes
  change in the extraction (positions as it prints them now): second latch, gate A' (9468,16562) 70/18, now 70/21;
  gate B' (9468,16604) 70/16, now 70/19; gate C' (9484,16676) 45/14, now 53/21; gate E' (9470,16862) 81/20, now
  84/19; fourth latch, gate A' (9864,16692) 70/21, gate B' (9864,16734) 70/19, gate C' (9848,16806) 51/21, from the
  same old sizes. No other transistor's W/L moves.
- **The fourth latch is the second's mirror image to within the line positions** (x_E = 19323 - x_W, y_E = y_W + 130),
  and the two were drawn with the same offsets: the column's north end 7-10 px short (y 16504-16505 / 16633-16635),
  gate C' 14 px long between lines 27 px apart, the tongue under the rail 10 px too far south and the block in the gap
  8 px short. One side's flag is the other side's check; where the mirror's edge was not flagged it was cut as well.
  The mirror is not exact in the columns' lower parts (review round 15): the second latch's column has its east edge
  line at x 9513-9515 south of X2's strip, which mirrors to x 9809, and the fourth's has its west line at x 9819-9820.
- **The rails wider than 40 px are as drawn but for the M rail's piece y 17312-17560** (`tools/areg_r6.py ext`, every
  fourth row down each of the five): W rail edge lines x 9461-9463 / 9512-9516 (drawn 9463-9513), VSS rail x 10573
  10545-10547 / 10598-10601 (drawn 10548-10598), VCC rail x 10746 10718-10720 / 10773-10775 (drawn 10722-10770), E rail
  9808-9809 / 9862-9863 down to y 17190 and 9830-9832 / 9884 below (drawn 9806-9862, 9810-9858, 9830-9884). No run of
  12 px or more has both chips bright 6 px beyond a drawn edge. The M rail (lines 9634-9637 / 9689-9690) has its east
  line at x 9699-9701 on y 17316-17412 in both chips, where `eof` drew one piece to x 9690 for y 17312-17560: now
  `M 9640,17312:9686,17560` with `M 9682,17312:9696,17440`.
- **Measured, not edited (`bc2`'s file): `trace/bc2.txt` line 961, `M 9642,17540:9694,18520`.** The M rail's edge
  lines there are x 9635-9637 and x 9689-9691 in both chips in every band of 160 px (bright x 9641-9684): its east
  edge is drawn 8 px east of where the pieces north of it stand (x 9686), its west edge 2 px in. R102's item expected
  6-8 px; it is the east edge only.

### The shapes redrawn (`trace/eof.txt`, commits cd6d4f05 and 788fe084)

Lines are the centres of the dark edge lines `tools/wl_edges.py` finds (m, m1, a, c = chip 2 metal, chip 1 metal,
chip 2 stripped, chip 1 clean); a shape is drawn to about 3 px inside its line.

| Shape (line of the file before the fix) | Was | Now | The line, and where it was cut |
|---|---|---|---|
| second latch's column, north end (7582) | `D 9458,16515:9503,16741` | N 16508 | y 16504-16505 in m, m1, a, c at x 9470 and 9492, in m1, c at x 9480 (the contact's ring y 16509-16515 beside it); field under the rail north of it (c 146/145/107) |
| fourth latch's column, north end (7920) | `D 9829,16645:9874,16871` | N 16638 | y 16633-16635 in four shots at x 9836, 9846, 9863, 9870 |
| second latch's column south of X2's strip (new, after 7582) | (column drawn to x 9503) | `D 9499,16653:9511,16741` added | east edge line x 9513-9515 in four shots on rows 16670, 16680, 16690, 16700, 16710, 16720, 16735, 16738; the clean shot has none on rows 16640-16660, where X2's strip `D 9500,16629:9645,16655` crosses, so it is the diffusion's edge and not only the rail's (x 9512-9516). North of the strip the column's line is x 9502-9507 (clean shot), as drawn. Review round 15 |
| fourth latch's column south of X2's strip (new, after 7920) | (column drawn from x 9829) | `D 9823,16783:9833,16871` added | west edge line x 9819-9820 in four shots on rows 16810, 16840, 16868 (the rail's own line x 9808-9810 beside it); x 9830-9832 on rows 16680-16750, as drawn. Review round 15 |
| gate A', second latch (7591) | `P 9350,16551:9524,16569` | S 16572 | N 16547-16549 (c 16552), S 16573-16576 in four shots at x 9400, 9440, 9470, 9485, 9495: the upright `P 9350,16378:9372,16572` already ended there |
| gate B', second latch (7595) | `P 9312,16595:9512,16611` | S 16614 | N 16590-16596, S 16614-16619 in four shots at x 9340, 9365, 9415, 9440, 9455, 9470, 9485, 9495 |
| gate A', fourth latch (7928) | `P 9808,16681:9979,16699` | S 16702 | N 16678-16680 (c 16682), S 16703-16706 at x 9840, 9855, 9865, 9900 |
| gate B', fourth latch (7932) | `P 9820,16725:9965,16741` | S 16744 | N 16721-16723 (c 16725), S 16747-16749 at x 9840, 9855, 9865, 9880, 9895, 9915 |
| gate C', second latch (7598) | `P 9452,16667:9549,16681` | `16665..16686` | N 16659-16663, S 16687-16690 in four shots at x 9460, 9475, 9490, 9505, 9518, 9525, 9540 |
| its south arm (7599) | `P 9530,16667:9549,16713` | N 16663 | N 16658-16660 at x 9535, 9540 |
| gate C', fourth latch (7933) | `P 9783,16797:9880,16811` | `16795..16816` | N 16792-16793 (c 16796), S 16818-16819 at x 9856 |
| its south arm (7934) | `P 9783,16797:9802,16843` | N 16792 | y 16788-16789 in m, m1, c (a 16792) at x 9792, 9797: one line with the south edge of X2's strip (`D 9687,16759:9832,16785`); poly's orange begins at y 16793 |
| row to gate E', second latch (7650) | `P 9407,16857:9482,16877` | E 9490 | the step up is at x 9490-9493 (row y 16874, four shots) |
| gate E', second latch (7651) | `P 9468,16851:9514,16871` | `P 9480,16848:9514,16868` | east of the step N 16844-16847, S 16869-16871 (x 9500); west of it N 16850-16855, S 16877-16879 (x 9445-9485) |
| u1's tongue under the W rail (7743) | `D 9502,16376:9530,16404` | `16373..16394` | N 16368-16372, S 16393-16396 at x 9505, 9509, 9517 |
| u1's block in the gap (7744) | `D 9526,16338:9547,16404` | S 16410 | S 16409-16416 at x 9527, 9533, 9540; between x 9517 and 9527 the south edge runs down from y 16396 to 16410 (a slope of 12 x 14 px that the two rectangles do not draw) |
| u2's tongue (7767) | `D 9502,16983:9530,17011` | `16980..17001` | N 16975-16979, S 17001-17004 at x 9505, 9509, 9517 |
| u2's block (7768) | `D 9526,16945:9547,17011` | S 17017 | S 17016-17022 at x 9527, 9533 |
| u3's block under the thin metal (7813) | `D 9546,17233:9578,17294` | S 17299 | S 17297-17300 at x 9552, 9558; 17304-17306 at x 9566, 9574 |
| the land south of u4's (8113) | `D 9655,17453:9712,17500` | W 9667 | x 9663-9666 in four shots on rows 17465, 17488; grey-pink field west of it under the M rail (c 146/113/96) |
| the fourth latch's VSS box (7424) | `D 9818,16400:9866,16460` | W 9826 | x 9823-9825 on rows 16425, 16455 (m, m1, a) and 16445 (a, c); the rail's own edge line is x 9808-9810 |
| the E inverter's strip (8062) | `D 9785,16468:9800,16534` | S 16539 | y 16542-16546 at x 9790, 9796 |
| its node under the E rail (8060) | `D 9796,16506:9830,16534` | `16503..16522` | N 16500-16501, S 16523-16525 at x 9812, 9820, 9827 (u1's tongue mirrored) |
| load plate of `eof_w16560`'s gate (5085, 5086) | `P 10676,16496:10712,16598`, `P 10664,16556:10712,16598` | S 16584 | y 16585-16587 in m, m1, a at x 10676, 10685, 10688, 10694, 10700, 10703; c 16579-16583, then the poly's green rim to y 16593 |
| its strip east of the rail (5087) | `D 10600,16518:10716,16554` | W 10656 | west of the tie box the strip is N 16522-16524, S 16542-16546 (x 10606-10632: `D 10503,16520:10716,16548` draws it); the north line stays at y 16523-16524 to x 10652 and steps to 16516-16519 at x 10656-10664 (review round 15: W 10636 of the first fix drew 20 px of it 6 px outside); under the plate N 16516-16518, S 16553-16557; at x 10640-10656 the south side is the tie box's `D 10640,16540:10656,16584` |
| the box of the rail contact south (5024) | `D 10532,16752:10586,16794` | W 10538 | x 10541-10545 on rows 16772, 16780, 16790 (m, m1, a), c 10537-10538; the strip's end `D 10500,16750:10540,16768` goes to x 10544 with it |
| the arm west of the rail (4731) | `D 10502,17056:10548,17068` | W 10492 | its N and S lines (17050-17053, 17070-17073) are still there at x 10495; end line x 10489 (c; 10489-10491 in the metal shots, with the thin metal's edge) |
| the node of the gate south of it (4997) | `D 10630,16966:10654,16992` | W 10626 | x 10622-10624 on rows 16972, 16980 |
| M rail, y 17312-17560 (8116, 8117) | `M 9640,17312:9690,17560`, `M 9686,17436:9707,17500` | `M 9640,17312:9686,17560`, `M 9682,17312:9696,17440`, `M 9682,17436:9707,17500` | east edge line x 9699-9701 on y 17316-17412, 9694-9696 on 17420-17432, 9689-9690 from y 17500 (`tools/t.sh bc4 areg_r6.py ext 16300 18540 4 9612 9713`) |

### The strong flags left as drawn

- **The nearest line is another feature's.** The rail's edge line beside a column or a box: `eof` 7641 E (x 9516), 7647
  W, 7986 E (x 9862-9863; the column's own east edge is the line x 9873-9877 in the clean shot and chip 2's stripped
  shot, field east of it: `tools/wl_edges.py row 17040 9845 9900 --layers acid1b,acid`), 7990 W, 8199 W (the E rail's
  step, x 9884), 7744 and 7768 W (x 9515-9517, where the tongue joins), 7585 N (the cut at x 9453 lay on the W rail's
  edge line; the box's line is y 16531-16533 at x 9438-9449). A thin metal's edge line: 7771 W; 8093 W
  (the lower row's west end, `P 9397,17462:9526,17480`: the line x 9390-9393 is in both metal shots on rows 17450-17496,
  with the poly and without; the poly's own end is the line x 9394-9395 that chip 2's stripped shot has on rows
  17466-17479 only, so x 9397 fits. The first fix moved it to x 9390; review round 15, moved back). The gate row's south
  edge under the rail: 4636 N (y 17310-17314; the strip's own line is y 17324-17326). The east strip's west edge under
  the clear's gate: 8024 W (x 9884-9888; the poly's own end lies at the rail's edge line and cannot be told from it).
- **Not an edge of the shape**: a notch of 6-10 px where two rectangles of one diffusion or one poly meet (7654 N,
  7998 N, 5021 W, 7991 S, 8093 E, `bc4` 86).
- **Pads** (the lines are the pad metal's ring: R16's and R102's rule leaves them): `eof` 4743, 4884, 4933, 5102, 5382,
  7593, 7879, 8179, 8260; `bc4` 58, 125, 151.
- **Inside or on a buried-contact box**: `eof` 1587, 4752, 5073, 7324, 7631, 7678, 7752, 7753, 7801, 7935, 7956, 7972, 8014,
  8096, 8129; `bc4` 139.
- **Cut again, on its line**: 7410 E (x 9774-9776), 7815 W (the flagged cut lay on the band's south edge line; the plate
  is N 17256, S 17320-17321, W 9575-9577), 7939 E (x 9753-9754 on rows 16770, 16790; its upper rows lie beside the tie box),
  7957 N (y 16619-16622), 7959 N (y 16633-16635), 5294 N (y 17718-17720),
  `bc4` 138 W (x 9768-9769 at y 17156).
- **Not separable**: 5046 E (the neck's east line and the plate's west line, 16 px apart, read as one dark band), 7770
  E (the load gate's end at the M rail: lines x 9628 in three shots and 9621 / 9641 in the clean shot, signs mixed).
- **In `bc2`'s region**: 5193 N (`D 10490,16266:10618,16332`: a line at y 16250-16253 in four shots at x 10522, 14 px
  north of the drawn edge). Not edited: y 16266 is north of this claim's region.

### Limits

- `tools/bc1_r16.py` cuts rectangles only: 52 paths of `eof`'s in the region are listed, not cut. Cells placed from
  another file (`tl1`'s latch cells in the second latch) are not rectangles of `eof`'s and are not in the list.
- The 517 flags under the strong rule were not read one by one. Where a mirror image or a neighbour of a strong flag
  was cut, edges 4-6 px off were left: the fourth latch's column at its head, west edge (y 16638-16670: drawn 9829,
  line x 9822-9824); the two lower columns' nodes between gates D' and E' (rail-side
  edge line x 9515 and x 9819-9820 in the clean shot, drawn 9508 and 9824); its
  gate E' (3 px south of its lines); the E rail's two `eof` pieces (drawn on their edge lines, 4 px wider on each
  side than the convention).
- A slope is drawn as two rectangles at the three tongues; the triangle left out is about 100 px2 at each.

### Ambiguities (run 14)

None new. No reading here joins or parts two nets.

## Ports

In `ports.d/bc4.txt`.

## Not done

Nothing is left for this claim: no `?` item of `trace/eof.txt` or `trace/bc4.txt` is in the region (runs 6-12; `T`
numbers are run 6's), R53 is done for it (run 13) and R102 (run 14). The methods, for the same work elsewhere: "Run 6"
to "Run 11" (a tie or node box read at its own place: under a thin metal, in the open, with and without a firm copy),
"Run 12" (a thin metal over such boxes: its two edge lines row by row), "Run 13" (R53: `tools/bc4_r53.py
list|test|ends X0 Y0 X1 Y1`), "Run 14" (R102: `tools/bc1_r16.py`, then `tools/bc4_r102.py FLAGS --all`, then each strong
flag cut at two or three columns with `tools/bc3_lines.py`; `tools/areg_r6.py ext` down each rail).

1. **For a run of `bc2` (its file, in or beside this region; R102, R12, R41).**
   - `trace/bc2.txt` line 961, `M 9642,17540:9694,18520` (the M rail over the bottom bus): edge lines x 9635-9637 and
     x 9689-9691 in both chips in every band (`tools/t.sh bc4 areg_r6.py ext 16300 18540 4 9612 9713`), so its east
     edge belongs at x 9686, 8 px west ("Run 14"). The VCC lands under it were not measured.
   - `eof`'s `D 10490,16266:10618,16332`, north edge (y 16266, in `bc2`'s region): a line at y 16250-16253 in four
     shots at x 10522 (`tools/wl_edges.py col 10522 16240 16292`), 14 px north of the drawn edge; not looked at further.
   - The four `?M` of `bc2_e15343`'s thin metal in `trace/bc2.txt` (lines 820-828: y 15840-15886, 15994-16031,
     16104-16141, 16228-16246), over the same builds as this file's B, C, D and E, 608 px north. `tools/bc4_r12_m.py
     --own --at bc2 --xw 9543 --xe 9564 --win 1` reads them as it reads ours ("Run 12", last paragraph: measured, not
     looked at in views, not reviewed, not edited). Until they are read `bc2_e15343` stays joined through `?` items and
     `eof_w17427` INPUT?. And `bc2`'s `?D 9245,16922:9262,16942` (the tab of T14 onto `cap16b`; "Run 11", Ambiguity 4:
     reads joined, wants a control).
2. **What R102 here did not read** ("Run 14", Limits): `eof`'s 52 paths in the region (the tool cuts rectangles), the
   cells placed from `tl1`'s file, the pads and the insides of boxes, and the 517 flags under the strong rule, among
   them edges 4-6 px off that were seen and left (the fourth latch's upper column, west edge; its gate E'; the E rail's
   two `eof` pieces).
3. (**Done**: the ties named here are firm since `bc3` run 4 (`B 8613,16432:8651,16464`, `B 8613,17039:8651,17071`, `B 8613,17405:8651,17434`) and `bc1` runs 5-7, 2026-12-27.)
   `eof`'s other copies of builds read here, `?` when this was written, which the same commands read as they stand: the small
   inverter's (`?B 8618,16433:8660,16465` and `?B 8618,17040:8660,17072`, under the thin metal x 8636-8650; `u4` moved
   by (-1131,-86) and (-1131,521)); T7's build (`?B 8632,17410:8652,17438`, mirrored, in `bc3`'s region;
   `?B 8615,15776:8660,15808`, turned, in `bc1`'s); T16's build (`?B 7346,15990:7362,16014`, turned, in `bc1`'s
   region).

## Review

### Round 1 (full review), 2026-11-27: run 1, piece `dec`

A fresh Claude Fable 5.2 agent, on commit f32c9a1, 16 images in `cache/scratch/bc4/review-1/`. Told to suspect: the
two end pads (two-part test; anything else leaving them; the metals going on), a contact from either row to a
thin metal above it (the dark dots at the crossings), a contact or branch along the three vertical stretches and
at the jog, the rows (one poly, no branch, no gate), and the joins with `bc2`'s metals.

**No finding changes a connection; no geometry moved.** Three corrections to the notes and comments, made:
wire A does not run over plain field (it crosses two diffusion rectangles without contact: see the run's notes);
row C passes under five thin metals, not four (the fifth at x 9958-9972, no contact: same width at y 17130,
17170, 17195, bright through the row in both chips, salmon without a hole); and "end as gate rows at the two
rails" was not read (now worded as believed).

Checked and found correct: pad A a contact (a green hole 14 px across in a salmon pad, ring with a 10 px bright
centre in both metal shots, the metal ends there, open ground west and south; the pad at (9098,17210) is
separate); pad C a contact (its hole olive, not green; accepted on ring and bright centre in both metal shots
and a pale centre in chip 2's stripped shot like pad A's; the metal ends there, 35 px without metal to a
separate metal at y 17205-17225; nothing leaves east); no contact at any of the eleven crossings (no ring, no
hole, no widening; the large dark marks in the clean shot are open poly in the gaps between the metals; a dark
blemish on the metal x 9228 over row A is in chip 2 only); the rows one poly each, no branch, plain ground
between row A and the row north of it, pink field on both sides under every metal (no gate); the jog one metal
round both corners with no T; wire C's verticals over field throughout; the same metal across (9142,16370) and
(10138,16300). Could not check: anything beyond the two drawn row ends.

Connections (comments only changed; commit f32c9a1 against the tree):

    tools/t.sh bc4 sameconn.py f32c9a1            ->  connections identical
    .venv/bin/python tools/sameconn.py f32c9a1    ->  connections identical

Recorded 2026-11-27 14:41 -0600.

Round 1: no findings that change a connection.

### Round 2 (full review), 2026-11-27: run 2, piece `dec1`

A fresh Claude Fable 5.2 agent, on commit 72500b7, 19 images in `cache/scratch/bc4/review-2/`. Told to test,
hardest first: a contact anywhere on the 1,150 px (two-part test; every dark stretch of 14 px or more and every
pair of bars 10-16 px apart), one metal on one line, the end pad and its separation from the horizontal metal
south of it, the `?M` stretches, the join with `bc2`'s metal.

**No finding changes a drawn connection.** One finding changes the port: the pad's poly leaves NORTH as well as
south: one column x 9524-9540 from y 17467 to y 17546 along the pad's west side (orange in both metal shots with
no edge line across), its south arm a 14 px foot that ends, its north end a rounded framed patch (9526-9540,
17466-17482), buried-contact-like, not read. Drawn now, with the port at its north end. Geometry: at
y 16804-16834 the visible metal is x 9546-9552 (drawn so). Notes: the other wire's pad is at about (9597,17558).

Verdicts: (1) no contact: a green-patch scan of the clean shot under x 9546-9560 from y 16360 to y 17540 finds
only the end pad's hole (12 x 13 px); the bright metal is never wider than 14 px; the closest look-alikes,
(9551,16617) and (9551,17180), are framed boxes of about 26 x 30 with tan interiors, no pit in chip 2's stripped
shot and no widening, like `bc2`'s tie box under this same metal. (2) One metal on one line, x 9546-9561
throughout, no neighbouring metal within 30 px. (3) The end pad a real contact and the metal ends on it: the
strip y 17540-17548 is at bare-ground level in both chips and green in the clean shot; no metal leaves east or
west. (4) The `?M` are right: every stretch of 14 px or more is covered. (5) The same metal as `bc2`'s (overlap
y 16360-16370). Not checked: continuity through the six `?M` (the photos cannot show it); what the column's
north end joins.

Connections before and after the fixes (commit 72500b7 against the fixed tree; the added poly column joins
nothing else):

    tools/t.sh bc4 sameconn.py 72500b7            ->  connections identical
    .venv/bin/python tools/sameconn.py 72500b7    ->  connections identical

Recorded 2026-11-27 14:58 -0600.

Round 2: no findings that change a connection.

### Round 3 (full review), 2026-11-27: run 3, piece `n17127`

A fresh Claude Fable 5.2 agent, on commit 3874460, 19 images in `cache/scratch/bc4/review-3/`. Told that the cell's
master stands and the copy's fit is unchecked; to suspect each shape of the shifted cell, the column and its side
of the edge line, the arms and lands, the middle box, the strip to the VCC land, a contact of the thin metal
x 9552, the block, the crossings, the output pad, the upper row's corner and what lies beyond it, and anything
the cell does not have.

**The gate and its equation stand. One finding changes where a wire ends, fixed:** the upper input's poly column
does not come "from the north" past y 17055: it ends on a contact pad, centre about (9183,17040), on which a thin
metal x 9177-9193 from the north ends (`tools/tl5_tracks.py v 9184 17000 17260`: metal to y 17016, ring
y 17017-17036, bright centre y 17037-17043 in both chips, no metal y 17044-17121, a clean-shot hole at y 17039).
The tracer checked it (`padc`: hole, ring in both chips) and drew the pad, the contact and the metal to y 16990;
the net's placeholder is now `bc4_m17040` (it had a poly-row placeholder before, which never reached main).

Geometry, fixed: the VCC contact is centred about (9661,17143), not (9650,17150); the M rail is x 9638-9686 here.
For the record (in "Not done"): from x 9698 an undrawn poly block (y 17102-17190) carries the same two edge
lines, a mirror-image load, so the VCC land is probably shared eastwards; and a poly row y 17246-17263 crosses
under the west rail directly against the lower land's south edge (tan, salmon, tan down x 9490 with no field
between): a pull-down with that land as its source, not this gate's.

Checked and found correct: the copy against the master (row profiles at seven heights and side-by-side views:
every cell shape within about 3 px at +2,084); the column (the edge line x 9446-9449 across both gate rows and
both bands, absent on the arms and where the strip leaves; field east of it); both arms continuous tan into
their lands, each land one region with one contact; the box a buried contact, no third gate; the strip unbroken
from x 9442 to the VCC land with no poly and no contact under the rail or the thin metal; the tie a pass-over
(the metal stays 12 px wide, no hole); no contact at any crossing, including the output's metal over the lower
row at (9184,17170); no link between the rows, no branch; the pad (9183,17127) a real contact with the metal
leaving south only; the corner one poly with the upper row, nothing west or south. Could not check: the
column's bands between the gate rows are diffusion by edge lines only (chip 2's stripped colour reads
field-like there, in the master too); the strip under the load block is inferred from the two edge lines; poly
continuity across the 8 px dark lines at x 9408-9414 and at the tie box's frame.

The fix adds a pad, a contact and a metal to one net and renames it, so no "connections identical" line belongs
here; the fix check reads the addition against the photos.

Recorded 2026-11-27 15:17 -0600.

Round 3: one finding that changes a connection (a wire's end: a pad and its metal not drawn), fixed. Fix check next.

### Round 4 (fix check), 2026-11-27: run 3, piece `n17127`

A fresh Claude Fable 5.2 agent, on the changes 3874460..677970d only, 5 images in `cache/scratch/bc4/review-4/`.
Asked: is (9183,17040) a real contact, the pad one poly with the column and the row, the metal ending on it from
the north, nothing else leaving it, and no link to the output's pad 87 px south; the supply contact's centre
and the rail's width; the label's point.

**No findings.** The pad: a ring of about 40 px with a yellow centre in both metal shots, a dark hole mid-pad in
both chip-1 stripped shots (93/82/44 against salmon 182/145/89) and a pit in chip 2's; one poly (salmon to
y 17061, then open poly to the row, orange in both metal shots with no cross line); the metal yellow at
x 9178-9193 from y 17002 to y 17017 and north of y 16990 (the 8 px bar at y 16992-17000 crosses the neighbouring
metals and ground too: an edge underneath), none from y 17044 to y 17121; nothing else leaves the pad; plain
ground between the two pads at y 17098-17104. The supply contact's centre (9660,17142), the land
(9635-9690, 17121-17162) and the metal's edges x 9637 / 9686 as drawn. The label lies on the metal; the
extraction gives `bc4_w17127` = NOR(`bc2_e15517`, `bc4_m17040`). Nothing changed in the trace.

Recorded 2026-11-27 15:26 -0600.

Round 4: no findings.

### Round 5 (full review), 2026-11-27: run 4, piece `e17127`

A fresh Claude Fable 5.2 agent, on commit 47a222a, 12 images in `cache/scratch/bc4/review-5/`. Told that the gate
was drawn shape by shape as a mirror image by a tracer who had made several mistakes that day in this kind of
structure (a pass-over drawn as a contact, poly wires ended in the wrong place, transistors missed), and to check
everything: the column and its two edge lines, the arms and lands, the box, the three pads and the two metals on
x 10008 (one metal through both pads, or two?), the crossings, the strip to the western land, the block, the tie.

**No findings.** The equation and its three transistors stand.

- **The lower arm's 6 px: joined** (the reviewer's own evidence): the clean shot is unbroken tan under the tab to
  x 9884-9886 at y 17191-17199, then a dark bar at x 9888-9892, then plain diffusion from x 9890; the same bar
  appears at x 9870-9876 where the upper arm and the strip certainly leave the rail; in chip 1 the line at
  x 9882 is weak here (67-101, like a bare metal edge) against 26-40 on the column's edge above; the arm has no
  other exit. With the tracer's measurements two independent readings: drawn firm now.
- **The tie box: a buried contact, nothing against it**: frame 9760-9792 x 17163-17197, interior
  9772-9784 x 17174-17188, plain in both metal shots and chip 2's stripped shot; the finger runs into it from the
  strip with no line at y 17140-17160; the block's poly is orange up to the west frame; the block touches
  nothing else. Whether poly covers the interior cannot be read: it stays `?` (Ambiguity 2).
- Geometry, fixed: the column's edges are x 9882 and x 9920 (W 38); the finger is x 9768-9788, with a field
  pocket (9755-9765, 17150-17165) between it and the block; the upper land's west edge under the rail is x 9826.

Checked and found correct: both column edge lines across both gate rows, open only at the upper arm and the
strip, field in the pockets west and on the ground east; the rows end at the rail's edge (no salmon under the
rail at their heights); the output box with a plain interior and the strip plain to its west (the middle row
ends in it: not a third gate); both pads real contacts (green hole, ring and centre in both chips, pits in chip
2's stripped shot), nothing else leaving either; **x 10008 is two metals** (56 px bare in both chips at
y 17066-17122, the clean shot open there), the south one crossing the lower row with no hole and no widening;
no contact of the thin metal x 9965 on any of the three rows; the strip continuous tan under the rail without
contact and diffusion in the open; no branch on the rows or the block. Could not check: the 10 px between the M
rail's edge (x 9686) and the block (x 9697), dark in every shot (the strip's top edge line runs straight into
the land's); the clean shot in the gap and the tie area (read from the other three shots); the lower row east
of x 9954.

Connections before and after the fixes (commit 47a222a against the fixed tree):

    tools/t.sh bc4 sameconn.py 47a222a            ->  connections identical
    .venv/bin/python tools/sameconn.py 47a222a    ->  connections identical

Recorded 2026-11-27 15:51 -0600.

Round 5: no findings that change a connection.

### Round 6 (full review), 2026-11-27: run 5, piece `in2`

A fresh Claude Fable 5.2 agent, on commit fe6a495, 11 images in `cache/scratch/bc4/review-6/`. Told to test: the two
end pads (two-part test; the metals ending; anything else leaving), a contact on the way (wire W over the
diffusion rectangle; the spot (9186,16887)), each metal one piece and the same as the earlier-drawn part, the
rows (one poly, no contact at the crossings, no branch, not a gate; the drawn ends short of the unread
structures).

**No finding changes a connection.** Notes corrected: row W crosses four thin metals, not three (the fourth at
x 9221-9237, no contact); wire E is not over field all the way (a poly row y 16857-16872 under it, no contact);
a 10 px dark spot on wire W at (9183,16926) is not a contact. Geometry: row E's drawn end moved from x 9925,
which sat on the frame line (x 9918-9926) of the box beyond, to x 9930.

Verdicts: both pads real contacts (a green hole in a salmon pad; ring with a bright centre in both metal shots),
each metal ending there with bare ground north for 50 px or more, nothing else leaving either pad; no contact
on the way ((9186,16887) is a chip-2-only speck); each metal one piece across y 16990 and y 17010, no branch;
each row one poly, no contact at any crossing, no branch, field on both sides; x 9372 is 26 px short of the
change at about x 9398. Not checked: the structures beyond both ports.

Connections before and after (commit fe6a495 against the fixed tree):

    tools/t.sh bc4 sameconn.py fe6a495            ->  connections identical
    .venv/bin/python tools/sameconn.py fe6a495    ->  connections identical

Recorded 2026-11-27 16:05 -0600.

Round 6: no findings that change a connection.

### Round 7 (full review), 2026-12-26: run 6, the second latch's three ties (T2, T3, T4)

2026-12-26 17:23 +0000. One fresh reviewer (Claude Fable 5.2), the round-1 brief, the commit reviewed `10dd0eb4`, images in
`cache/scratch/bc4/review-7/` (8; views at 4-6x were too blurred to decide anything, every decision is from numbers).
Told to suspect: T2's west side (a dip, a bump and a line between the row's end and the interior: row entering, or a
poly end, field and an outline) and its east side at the edge of the thin metal's margin; that T3's and T4's entries
are read in chip 1's clean shot only; T4's redrawn geometry; a contact of the thin metal on a box; another poly or
diffusion in a box's rectangle; whether the latch is `tl1`'s build at these boxes.

Findings, none of which changes a connection, all confirmed by the tracer and fixed:

1. **T2 in chip 2's stripped shot is not "the same as `tl1`'s"**, as the notes said: the bright patch lies 5 px west, the
   real centre is dark, the dark between patch and stem is 17 px against 10-12. Confirmed (`bc4_flank.py h 2692 2726
   4358 4366 0 0 0 0 --layers acid` at both places). The shot decides nothing for the stem's tab; the notes say so now.
   A statement in the notes; nothing drawn.
2. **The flank comparison overstated T3's and T4's saddles**: a certain diffusion edge under the same metal reads 78-82,
   so the margin is about 40 (T4: 113 against 80). Confirmed (`px.py col 9549`, above). The reading stands (tint
   unchanged across each saddle; no room for field). Notes and two comments in `trace/eof.txt`.
3. **T4's box drawn narrower than its ring**: a faint line at x 9561 on the box's rows only. Confirmed (`tl5_mat.py`,
   above); `B 9530,16722:9552,16742` is now `B 9530,16722:9562,16742`. Geometry only: the same nets.

`tools/t.sh bc4 sameconn.py 10dd0eb4`: `connections identical`. `.venv/bin/python tools/sameconn.py 10dd0eb4`: 2580
nets, 5421 transistors, 0 errors, 0 warnings before and after, `connections identical`.

Checked and found correct (the reviewer, by numbers in the clean shot, both metal shots and chip 2's stripped shot):
T2's west and east sides as joins (no field tint in either band); the poly bands over T3 and T4 against a certain
row-to-tip gap 15 px east of T4 (blue minus green -6 to -27 against +6 to +17); field south of T4 in both chips; no
contact of the thin metal on any box (clean shot red over green by 10-31 in all three interiors, a green block at
the end pad (9554,17518)); the build (the thin metal's edges at x 9542 and 9564.5 against 2685 and 2708 at `tl1`,
profiles in three shots within 1-2 px); nothing else in a box's rectangle; `sameconn.py bc8097a3` identical; the four
equations FIRM; `tools/bc4_flank.py` reproduced from the raw array; nothing undrawn in x 9500-9610, y 16440-16760 (two
rings and a brown patch in the clean shot are plain ground in chip 2). Not checked: poly inside each box's own band;
T3's and T4's diffusion entries in chip 2; the `?M` stretches over the boxes.

Round 7 (at 10dd0eb4): no findings that change a connection.

### Round 8 (full review), 2026-12-26: run 7, the fourth latch's three ties (T8, T9, T10)

One fresh reviewer (Claude Fable 5.2), at e71790fb; images in `cache/scratch/bc4/review-8/` (11). One batch of three
pieces of one build. Told to suspect: every one of the nine former `?` items as a join that could be absent (a poly
ending short of its box, a box ending short of its diffusion; traps 24, 28, 46); T10's one band toward the block and
its single flank; T9's stem band of 14 px with a stripe and its row band of 11 px, and the finger; whether T8 lies on
the strip or stops at its edge line; the moved and resized shapes touching something they should not; a metal contact
on a box; anything undrawn.

What it checked, at 4-6x in three shots (`metal`, `metal1`, `acid`) and by 1 px matrices of the same three:

- **The copies**: all three boxes match `tl3`'s latches A and B and the sister latch feature for feature
  (`t8_copies.png`, `t10_copies.png`, `t9_copies.png`).
- **T8**: the strip's north edge line (y 16756-16757) is 19-36 on both flanks and 44-55 under the centre; below it the U
  inside the strip (cell y 16760-16763, 85-105; legs x 9766 and x 9794; bottom y 16764-16767), the flanks plain from
  y 16764; the same in all three shots. The bar ends at x 9790-9792 with field to the rail, and the cell x 9756-9764 has
  field's colour: nothing else leaves the box.
- **T10**: the metal shots show one flat band (x 9772-9777); chip 2's stripped shot a core line, a half-bright strip
  closed at both ends and a line, trap 24's entry-side pattern, as A and B at 1 px. The band's south-west corner
  brightens into the block with no line across (x 9770-9777, y 16875-16880). At the second latch, under its thin metal,
  the clean shot has one thin line with tan on both sides and no pink (`t10_prot.png`). The corner: field east of it
  under the rail's margin (clean shot 184/125/117 at x 9813) and south from y 16881; it joins nothing.
- **T9**: the stripe x 9754-9757 has poly's hue on the box's rows in chip 1's metal shot (green over red 0.63-0.75),
  where the same gap 20 px south, between the stem and the finger and certainly field, reads 0.82-0.95. The finger's
  edge lines (x 9760, x 9779) run unbroken up into the box's sides, and the line under the cell (71-80) is far weaker
  than a diffusion edge here (20-45). The row is salmon under the whole rail at y 16595 with pink field above and below.
- **Extraction**: `sameconn.py f4e88040`, connections identical; the three equations FIRM. No metal over any box;
  nothing undrawn in the three regions but pockets of field.

Findings: none. Its limits, which stand as the piece's (Ambiguities, run 7): poly is not seen through any box's own
band, so the firm marks rest on the build matching firm copies and on the readings above; A's and B's own readings in
`tl3` are still on R61's list; chip 1's clean shot and fringed shot were not usable; tint at 1 px in chip 2's shots is
weak (the channels are about 1 px apart, and the stripped shot has steps of about 5 in red minus green every 8 px in x);
T10's diffusion entry has only the south flank, which does not by itself exclude a notch.

Round 8 (at e71790fb): no findings.

### Round 9 (full review), 2026-12-26: run 8, the three small inverters' ties (T11, T1, T5)

One fresh agent (general-purpose, Claude Fable 5.2), at 2e5ac0e8, images in `cache/scratch/bc4/review-9/` (11). A batch of
three pieces of one build. Told to suspect: T11's diffusion entry (a band of 10-12 px with a stripe in it, no flank);
the poly's entry at all three (12 px of dark; at T1 and T5 outside the thin metal's margin); the two saddles under the
thin metal at T1 and T5 (an edge, or pink between?); the boxes redrawn 15 px narrower and the tabs made one poly (on
the ring? another poly at a box? every overlap of tab and foot inside the `B`?); a contact of the thin metal on T1's or
T5's box; whether `u4` is `u1` mirrored feature for feature.

What it checked, at 1 px profiles and views of 4x and more in the four shots and chip 1's fringed one: the extraction
(`unsure.py --equations`: `eof_w16518`, `eof_w16562` FIRM, `eof_w17000` DEPENDS; `sameconn.py 1f39d427` identical; each `B`
covers the whole overlap of tab and foot, no new transistor); the three places as one build (`bc4_cmp.py`; T1 and T5
3 px west of the nominal mirror); T1's and T5's diffusion entry in the clean shot (foot 200/172/120, saddle 141, stripe
187/151/117, saddle 120, cream 189/174/122; T5 141, 189, 116, 185; no pink, field under the same metal 185/125/125;
edges on the box's own columns 47-91; the firm T4 by row 16730: 188, 118, 200/168/118, 140); T11's stripe x 9770-9775
(chip 1's metal 71, chip 2's stripped 68, chip 1's fringed 99) on T1's tan strip; the poly bands of 10-11 px, in chip
1's metal shot line, bump, line as T8's and T10's; the plate (no other exit); field west and south of T11, east and
south of T1 and T5; no hole in any stripped shot over foot or stripe at T1 and T5, no pad; the overlays.

Findings: none. Three remarks on what the write-up leaned on that does not carry (chip 2's metal shot at T11's
diffusion entry; chip 1's fringed shot on T11's poly band; the stripe's hue in the open): each checked by its command
and true, and the write-up is corrected ("Run 8", the bullet on chip 2's metal shot, and Ambiguity 6). No shape changed.
Not checked, because the photos do not show it: poly inside any box's band; T11's diffusion entry from T11's photos
alone; T1's and T5's poly entry outside the two metal shots; the thin metal's continuity over the boxes (`?M`, not
this round).

Round 9 (at 2e5ac0e8): no findings.

### Round 10 (full review), 2026-12-26: run 9, a batch of two re-reads (T12, T13)

A fresh Claude Fable 5.2 agent, on commit f150a2d4, 11 images in `cache/scratch/bc4/review-10/`. Given the claims of
the two pieces and `git diff d0f12c09 f150a2d4`. Told to suspect: at T12 the finger's entry (no flanks, one band of
10 px with no stripe, the clean shot unreliable in the open; whether the copies are the build) and the tab's entry
(two lines 8 px apart in chip 1's metal shot); at T13 the north side (one band of 9.5 px; whether the tongue is
diffusion, one with the body and as wide as the box), the east side (reads like the rows south of it that hold
field; whether a slot could run round the box on the north and the east), the plate's entry and what lies west of the
box; at both, anything left out and whether each box is drawn to its ring.

What it checked (6x views and mosaics in `metal` and `acid`, 1 px profiles in four shots, the clean shot at the twin):

- T12: the box, pocket, finger and tab match `tc1`'s and `lc1`'s open copies feature for feature (`t12_mos_metal.png`,
  `t12_mos_acid.png`), and the twin is the build mirrored (`t12_twin.png`; `bc4_cmp.py acid ... --at 1,0,9663`). The
  finger is one with the strip (column x 9777, y 17126-17158: 165-175, no line) and its west edge line x 9768 runs
  straight on through the box's rows. The north band is one line, 10.5 px at half height, against 9.8 px for the same
  box's east ring, which faces field: no room for a finger's end and field. At the twin the clean shot is tan through
  two saddles (113-150 against 46-65 for the box's south edge, columns x 9550 and x 9556), chip 2's stripped shot the
  same (66-83, the stripe 92-101), and on the tab's row (y 17182, 1 px) the centre is tan, then one line of 5 px, then
  poly red, with no pink or green, where the pocket's row beside it shows green field. The centre is not poly on oxide
  (chip 1's green over red 0.84 against the tab's 0.50). No metal, plain ground east and south.
- T13: the tongue is diffusion (chip 2's stripped shot, red minus green +32; the body +21, field 0) and plain into the
  body on y 17272-17278. The north band is 9.7 px at 1 px in chip 2, with no stripe in four shots; a single diffusion
  edge (the tongue's west edge) measures 8.7 px the same way, and that edge line (x 9722-9724) runs on as the box's west
  ring line. On the east chip 1 at 1 px resolves a stripe (x 9743-9747, 61-79) that opens into a bright spot at the
  north-east corner (96-120) and meets the tongue across a dip of only 74, with no edge line; west of x 9740 the north
  band is solid (33-46). **A slot cannot run round onto the north, so the north side carries the join.** West of the box
  the clean shot is salmon at x 9706-9712, continuous with the plate, its top at y about 17287 (`t13_ctx.png`); no poly
  links the first gate's band to it (column x 9717, y 17264-17276: bright ground, blue 78-86). The plate's overlap with
  the tab lies inside the box: no transistor. `tc1`'s copy is the same build (`t13_mos_metal.png`).
- Both overlays fit the rings; `sameconn.py d0f12c09`: connections identical; the three equations FIRM.

Findings: **none.** Two remarks on the notes' wording, taken (not findings): "What it establishes" said the body "lies
against it on the east" where Ambiguity 4 leaves that open; and the rows y 17320-17326 were called "two nets" where
plate and body are both `cudisp_drv_in` (two features with field between).

Could not check: poly through T12's west band or T13's south band (in no shot; in chip 1's fringed stripped shot
T12's sliver x 9763-9766 is green like a certain 5 px field sliver, but the box centres are green too and `tc1`'s
copy is reddish, so that shot decides nothing: both entries rest on the build, the tab and the plate being the only
polys at their boxes); T13's east side (slot or box floor: undecided, Ambiguity 4 of run 9); the mirror copy of T13 in
`bc3`'s region (not viewed).

Round 10 (at f150a2d4): no findings.

### Round 11 (full review), 2026-12-26: run 10, a batch of three re-reads (T6, T7, T16)

A fresh Claude Fable 5.2 agent, on commit 2b5516fa, 12 images in `cache/scratch/bc4/review-11/`. Given the claims of
the three pieces and `git diff 622314fe 2b5516fa -- trace/eof.txt`. Told to suspect: at T6 the diffusion's entry (the
rim of the thin metal's margin at x 9570-9575; chip 1's metal shot flat there) and the neck's; at T7 the two dips at
x 9553 and x 9562 under the thin metal, which side the poly enters by, and whether the thin metal has a contact on
the box; at T16 the 13 px dark band y 18430-18443 at the rim of the rail's margin; at all three whether the copies
named are the same build and believable, anything left out, and whether each box is drawn to its ring.

What it checked (mosaics of the copies in three shots, 1 px profiles, the clean shot raw):

- T6, the diffusion's entry (clean shot, rows y 17233-17248): tan 200 at x 9561, a saddle 133-138 at x 9568, tan
  185-200 at x 9572-9573; below the box (y 17251-17256) the same columns are dark from x 9571, and the field rows north
  turn green by x 9568. The patch is less red than the block (not poly) and no pink lies between; the north line on
  the same columns is heavy (52-65). The copies in `shm`, `lc3` and `larr` are the same picture in three shots, their
  saddles 135, 147, 147 with the same flanks. The poly's entry: the south band is a line (47, y 17250), a red bump
  (85-87, green over red 0.45-0.58) and a line (72, y 17258) in chip 2's metal shot, where the north ring, which
  faces field, is one trough with no bump, and a certain field gap of the same width (T16's east flank, x 10625) reads
  85-88 at 1.05-1.09.
- T7, the lobe's entry: lobe tan, a saddle 135-140 (x 9552-9553), a strip 195-207 (x 9555-9559, green minus blue
  32-59, where pink field has 7-21), a saddle 98-113 (x 9562-9563), cream centre; edges under the same metal read
  52-80. No contact of the thin metal on the box: the metal is not widened, the centre is solid in the clean shot and
  in chip 2's stripped shot, and the green at x 9562-9565 is the ring's 4 px line. `bl0`'s copy is the same build in
  four shots, in the open.
- T16, the tab: the strip's north edge is heavy on both flanks (clean shot 75-97 west; chip 2's metal 19-31 east, chip
  1's 26-35) and weak on the box's columns (132-150, 70-75, 67); the stripe is tan (196/169/124), not pink. The
  finger: no field between bar and box in the clean shot (x 10598-10602); both `vsinv` copies show the same build.
- No `B` touches another net's poly or diffusion; nothing undrawn seen near the boxes. `sameconn.py 622314fe`:
  connections identical; `unsure.py --equations`: FIRM, FIRM and INPUT? as claimed.

Findings: one, **geometry only**, confirmed and fixed.

1. T16's box was drawn to its ring's inner line on the south (`B 10596,18409:10618,18436`), where T6 and T7 are drawn
   to the outer one. The ring there is an inner line (y 18429-18433), a sliver (y 18432-18437) and an outer line
   (y 18440-18442; clean shot 132-150 at x 10600-10604, chip 2's metal 70-75), and the box's west outline (x
   10594-10597) runs to y 18437. Checked (`tools/t.sh bc4 px.py col 10602 18422 18448 3 acid1b,metal,metal1`, and
   `col 10610`): clean shot 127 and 137 at y 18428-18431, 177-180 at y 18434-18437, 150 at y 18440, then 167-193;
   chip 2's metal 52 and 39 at y 18431-18434, 60 at y 18437-18440. **Confirmed.** Now `B 10596,18409:10618,18441`
   (the south side as the old `?B` had it). No connection changes: the tab `D 10600,18414:10616,18450` spans both
   lines. After the edit (`git diff --stat trace/eof.txt`: one line):
   - `tools/t.sh bc4 sameconn.py 2b5516fa`: `connections identical`
   - `.venv/bin/python tools/sameconn.py 2b5516fa`: `connections identical` (2580 nets, 5421 transistors, 0 errors,
     0 warnings)

Could not check: poly or diffusion inside any ring band (in no shot; each entry rests on the build and on the two
sides seen); which way T7's poly enters (the east band is flat dark for 9-10 px, and hue along a row is confounded by
the red channel's displacement: Ambiguity 4 of run 10); T6's poly entry in chip 1 (flat in its metal shot; the fringed
shot did not discriminate); the copies' own firmness beyond their being the same picture (the `vsinv` copies by
mosaic only); the `?M` over T7 (not this round).

Round 11 (at 2b5516fa): no findings that change a connection.

### Round 12 (full review), 2026-12-26: run 11, a batch of two re-reads (T15, T14)

One fresh reviewer (Claude Fable 5.2), at 95e187f3, images in `cache/scratch/bc4/review-12/` (five; the rest by text
tools: `px.py` at 1 px in five shots, `bc4_cmp.py`, `bc4_flank.py`, `bc4_patch.py`). **Told to suspect**, T14: that cell B
is a channel and not a contact; that either dark line across the poly holds field; that upright and row are two poly
ends; diffusion going on east (the lobe, under the thin metal x 9306-9320), north or south; a contact of the thin
metal x 9271; the box touching another net; and to say which shots carry each reading. T15: that the poly ends short
of the box; a poly leaving the stub; a contact of the thin metal; the box off its ring. Both: `sameconn.py 3675a24b`.

**Checked and found as drawn** (5x and 6x four-shot views, 3x context; numbers at 1 px). T14: cell B is not a channel
(clean 187/167/118, red over green by 19, against channels 233/160/107 and 240/170/112, by 70-73, and T15's interior
189/172/121; chip 1's fringed shot 11 against 56-77); the poly lies over cell B (a dip at x 9264-9266 on the tab's rows
only; field rows under the same metal rise without one); the two lines hold no field (single minima, 79 at y 16923 and
81 at y 16942, no pink); the frame's south line (y 16953) runs east to x 9291 and turns at about x 9295 in both metal
shots, so the window takes in the row's north half; the row is continuous east across the open gap x 9284-9302 (chip
1's fringed shot poly-red on every column, chip 2's metal shot unbroken on y 16955-16959); nothing leaves (the lobe
closed by a line at x 9298, green field at x 9300-9302, pink under the metal x 9306-9320; field in the gap north and
south; no line across the capacitor's open strip x 9244-9250); no contact of the thin metal (it keeps its width, no
green hole; the pad (9553,17866) has one, with a ring); the box touches no other net. T15: the stub is closed (north
line y 16894-16896, south y 16920-16922, end x 9936-9938, plain ground beyond each in both chips); the entry band in
chip 2 as the copies' (lowest 53, about 9 px; master and twin 40-41, about 11 px); the box matches the twin 608 px
north feature for feature (clean shot and chip 2's metal); it lies on its diffusion (saddles north and west, 118-143;
a heavy outline south, 49); no contact. `bc2`'s `?D`: one bar x 9248-9254 on the tab's rows (lowest 63, neutral), and
the capacitor's edge line at x 9253, distinct on rows south of the box, is no separate minimum there in either metal
shot: "reads joined; not settled". Both `sameconn.py` forms and the FIRM equation confirmed.

**Findings**: two, both geometry only, both checked by the tracer and fixed.

1. **T14: the poly's west edge is x 9264-9265** in the clean shot (the upright at y 16916, the dip on the tab's rows, the
   corner at y 16948) and was drawn at x 9259 (the corner at x 9262), over the bare tab. Tracer: `tools/bc4_patch.py row
   acid1b 9254 9272 16914 16917` and `... 16947 16950`: half height at x 9265 in both. Confirmed; the piece through the
   box and the corner begin at x 9264. (The upright north of the box, `eof`'s `P 9259,16772:9281,16908`, was not
   re-read and is left.) Inside the box; no connection.
2. **T15: the arm `D 9870,16901:9920,16931` ran about 4 px past the box's south outline** (y 16921-16927; field from y
   16930 at x 9903-9910). Tracer: `tools/bc4_patch.py col acid1b 16916 16938 9904 9912`: the outline 45-64 on y
   16921-16926, then 158-185 with red over green by 46-63 from y 16931, where the node's body at x 9886-9892 stays tan
   (by 10-16). Confirmed; the arm split, its part under the box to y 16926. No connection.

Proof for the two fixes (after `git diff --stat trace/eof.txt`: 6 insertions, 3 deletions): `tools/t.sh bc4 sameconn.py
95e187f3`: `connections identical`; `.venv/bin/python tools/sameconn.py 95e187f3`: `connections identical` (2580 nets,
5421 transistors, 0 errors, 0 warnings). Every transistor's W/L in `tools/netlist.py` is as before the fixes.

**Not checked** (the reviewer's list): poly inside the bands (no shot shows it); T14's cell B in chip 2 (the metal
over it; the stripped shot ghosted: red over green 10-21 on field, lobe and poly alike in the east gap).

Round 12 (at 95e187f3): no findings that change a connection.

### Round 13 (full review), 2026-12-26: run 12, a batch of six re-reads (the `?M` of `bc2_e15343`'s thin metal, A-F)

A fresh Claude Fable 5.2 agent, on commit 9f573654, images in `cache/scratch/bc4/review-13/` (70 tool calls). Told the
claims (each of the six stretches continuous, with no pad and no contact; no arm; one metal from (9551,16370) to the
end pad) and to suspect, hardest first: B (the box as wide as the metal: whose line is x 9542; the 13 rows with the
lines 25 px apart); C (the bright centre in a ring at (9550,16617); rows y 16620-16628); A and F (the west line alone,
chip 1's missing east line, the bright spot at (9558,16416), one uncovered copy); D (y 16715-16723, the weakest colour
separation); E (rows dark right across); the `--own` test itself (the 1 px window, the mirror mapping, other windows
and shifts; any run of 12 rows or more; a break on an outline bar; a side arm; a contact without a pad). It read 1 px
text maps of both metal shots and the clean shot at ours, at the mirrored uncovered copy and at `bc2`'s, pairs of
views at 4-5x in four shots (`pA`, `pAF`, `pB_bc2`, `pC_bc2`, `pD_bc2`, `pE_bc2`), and re-ran the run's tools with
other windows and shifts.

Findings, all three about the write-up's evidence; **none changes a connection** (no shape is touched by any):

1. **C (y 16608-16628): chip 2 does not show the metal there, and the "own" count for it was wrong; C is trap 27 (b)'s
   case, not only B.** With a 1 px window chip 2 has both lines on 2 of 21 rows at the metal's place and 14 at -2 px;
   the clean shot has its pair at -3 px on 15 rows (lines x 9540-9541 and x 9560-9561); the mirror mapping is 7 px
   off for this box's own pair. C rests on chip 1 (its pair at the metal's place, its body over the centre) and the
   clean shot's cream centre; chip 1's fringed shot is blotted at ours, so its margin lines are no evidence at C.
   **Geometry only (evidence and wording). Confirmed** (`eof_edgepair.py 9543 9564 16606 16626 --win 1 --brief
   --shifts="-3,-2,-1,1,2,3"`: metal 2 of 21, -2: 14; `--layers acid1b --shifts`: -3: 15; `--win 5 --rows`: chip 2 at
   x 9540 and x 9563; `px.py pt 9550,16619 ... --r 2` at ours and seven copies). One part I do not take over as the
   reviewer put it: chip 1's bright body over the centre (223/189/82) stands above the uncovered copies (111-149) but
   also above the covered ones (141-184 at my points), so it does not separate the groups; the clean shot does
   (198/172/126 against 79-95/73-95/60-75). Fixed: "Run 12" (the paragraph "C is the case of trap 27 (b)", the
   margin-line paragraph, Ambiguity 2), Status, the trace file's comment.
2. **The "longest run" figures are not robust**: the pair moved 1 px, or a 3 px window, gives runs of 12-26 rows at A,
   B, C, E, F in one chip or the other; and rows dark right across in chip 2 were counted as "own" (D y 16716-16723,
   8 rows where the notes said 4; E y 16842-16845 and y 16870-16873, where they said 0). With both chips together
   the reviewer finds no run over 6 rows (A, y 16386-16391) on which nothing shows the metal. **Geometry only.
   Confirmed** (the `--rows` depths on those rows are 7-18; chip 2's brightness from x 9536 to x 9572 on y 16716-16723
   is under 45 throughout). Fixed: `tools/bc4_r12_m.py --own` takes `--d N` (the least depth of a metal shot's line)
   and prints the rows with a line in either shot; the table is given at `--d 20` (runs 5, 5, 8 (11 without chip 2 on
   C's rows), 8, 2, 4), with a paragraph on what the test is worth; Ambiguity 1; Status; the trace file's comment
   ("runs of at most 6" is gone).
3. **The table's C row** gave 48/0/7/2 and 44/1/10/2 for fewer rows than that. **Geometry only. Confirmed**, and not C
   alone: the first two columns of every row were from a first run on other row ranges. Fixed: all six rows from
   `bc4_r12_m.py --brief` (4 rows of padding: C is 42/0/7/2 and 38/1/10/2 of 51), with a column for the rows; the
   shift control's "36-51" is 40-55.

Checked and found correct by the reviewer: B's line at x 9542 is the metal's own (the uncovered box is dark at x
9544-9552 and bright at x 9542; ours has the line at x 9542 and a ridge of 85-99 at x 9545-9548, in both chips), and
its 25 px spacings are the box's east line at x 9567, no ring; at A, F, D and E a line of the metal's own on the box
rows, with no pair in the clean shot or at the uncovered copy at any shift; no pad, no widening, no arm on either
flank; no hole (the clean shot red over green by 15 or more at every centre, the pad's hole -6; `eof_greenw.py` finds
only the four slivers); A's spot at (9558,16416) is chip 2's alone, with no hole; C's bright centre is the box's own,
as at the uncovered copy; `sameconn.py`: connections identical; nothing undrawn in the strip x 9520-9590. Could not
check: a break under about 6 rows on an outline bar; `bc2`'s four stretches.

Connections before and after the fixes (commit 9f573654 against the fixed tree; the fixes change notes, a comment in
the trace file and the helper tool):

    tools/t.sh bc4 sameconn.py 9f573654            ->  connections identical
    .venv/bin/python tools/sameconn.py 9f573654    ->  connections identical

Recorded 2026-12-26 23:57 +0000.

Round 13 (at 9f573654): no findings that change a connection.

### Round 14 (full review), 2026-12-27: run 13, a batch of four pieces (R53 for the region; the two places beside a pad; the E rail's step)

A fresh Claude Fable 5.2 agent, on commit dfb02e25, images in `cache/scratch/bc4/review-14/`. Told the claims (piece
1: no drawn metal of 40 px or less in the region lies over bare ground or runs through a pad it stands off from, with
the ten through pads, the end pads and the counts of `tools/bc4_r53.py`; pieces 2 and 3: the thin metals x 9898 and
x 9899 continuous onto the pads of gate 2 and gate E'; piece 4: the E rail's step as the polygon) and to suspect,
hardest first: piece 2 (traps 30 and 27 (b): 82 rows where neither chip shows the body, the lines perhaps the edges
of what lies beneath); piece 3's corner onto the pad; whether the tool sees every thin metal and every pad a line
passes; the through pads (10441,16650) and (9965,16952), which have no bright centre in chip 2; the bus-row pads at
x 9764-9777 with their double ring line; `bc4`'s end pads; the test's floor; piece 4's outline. It re-ran the run's
tools with other thresholds and a scan of its own that asks for yellow in both chips, read `eof_edgepair.py`,
`bc2_r11.py` and `areg_r6.py ext` at the places named, and looked at 17 views (`p2_*`, `p3_*`, `p4_*`, `tp_10441`,
`tp_9965`, `bus_pads`, `b10484`, `c10484`, `m9899`, `diag`, `rail9663`).

Findings, two; **neither changes a connection**:

1. **The M rail has two widenings east over its lands that `trace/eof.txt` did not draw** (not of this run's
   commit): at y about 17208-17286 (east edge x 9708-9711; drawn x 9640-9686, `eof.txt` 7817) and y about 17440-17497
   (edge x 9711; drawn to x 9690, `eof.txt` 8114). **Geometry only** (the rail's own metal over its own land; no other
   metal touches either: `review-14/rail9663.png`). **Confirmed** (`tools/areg_r6.py ext 17170 17330 8 9620 9730`: the
   east edge line at x 9704 and 9701 at y 17210, x 9708-9711 on y 17218-17282, x 9689 from y 17298; `ext 17400 17560 8
   9620 9740`: x 9704 and 9702 at y 17432, x 9709-9711 at y 17440, 17464 and 17480-17496, x 9669-9690 from y 17504;
   the west edge x 9634-9635 throughout). Fixed in `trace/eof.txt`, a commit of its own (981ebe0d):
   `M 9682,17206:9707,17290` and `M 9686,17436:9707,17500`.
2. **The brightest-across test asked for red alone, and the one-chip table was short.** Chip 1's open poly reaches
   171-189 in red (green 96-104, blue 48-51; x 9250-9256, y 16735), so `--best 176` could pass open poly as metal;
   and the lists hold one-chip stretches the table did not name: x 10484 at y 16631-16652, 16690-16710 and
   17178-17203, x 9271 at y 16908-16927, x 9142 at y 16690-16718, x 9552 at y 16623-16649, x 9899 at four places. The
   reviewer read each: continuous. **Notes and tool only. Confirmed.** Fixed: `tools/bc4_r53.py --best` asks for green
   of 128 or more as well (the lists run again: 82, 38 and 189 where the notes had 81, 38 and 184; the both-chip table
   is unchanged); every stretch of the two one-chip lists away from a pad read with `tools/eof_edgepair.py` and
   entered in the table (nine rows added, two of them not in the reviewer's list: x 10484 at y 16282-16304 and x 10008
   at y 16458-16477), all continuous; Ambiguities 6 and 7.

Checked and found correct by the reviewer: pieces 2 and 3 (the two edge lines down to each pad's ring in both chips,
none of them the clean shot's); piece 4 (the block's west strip ends at y about 17216, drawn 17223; its east edge
x 9881-9884; both `sameconn.py` forms identical); piece 1: the same ten through pads, each with the ring and then
metal on the drawn sides; the bus-row pads' second line is the poly pad's outline; `bc4`'s three end pads have rings
of 20-23 px; no free end with metal beyond it; the diagonal the tool does not test is continuous (`diag.png`). Could
not check: the centre rows over boxes (trap 27), gaps under about 8 px, the rails wider than 40 px and the horizontal
rails for further widenings.

Connections before and after the fixes (commit dfb02e25 against the fixed tree: two rectangles added to
`trace/eof.txt`; the notes; the helper tool):

    tools/t.sh bc4 sameconn.py dfb02e25            ->  connections identical
    .venv/bin/python tools/sameconn.py dfb02e25    ->  connections identical

(916 nets and 1658 transistors, and 2580 nets and 5421 transistors with 0 errors and 0 warnings, before and after.)

Recorded 2026-12-27 02:28 +0000.

Round 14 (at dfb02e25): no findings that change a connection.

### Round 15 (full review), 2026-12-27: run 14, a batch of five re-read pieces (R102: the W column, the E column, the east rail column, the rails' outlines, the flags left as drawn)

One fresh reviewer (Claude Fable 5.2) at 05a1a85d, images in `cache/scratch/bc4/review-15/`. It was given every
redrawn shape with its old and new edge and the line claimed for it, and told to suspect: gate C' of both latches
(14 px to 21: poly or poly and a rim; the fourth latch's arm 7 px from X2's strip), the three tongues shortened and
their blocks lengthened (do they still join), the rail contact's box (west edge 10538 against `C 10553,16775`), the land's
west edge 9667 under the M rail, the arm lengthened west to x 10492 under a thin metal, the plate's south edge 16584,
the M rail's new piece, the flags 7986 E, 7641 E, 8024 W, 5046 E, 7770 E and 7939 E among those left, and any outline
8 px or more off that nothing names. It re-cut all 26 redrawn lines (`tools/wl_edges.py`, `tools/bc3_lines.py`,
`tools/px.py`), ran both `sameconn.py` forms and looked at each suspicion at 4x or more in two shots.

Findings, none of which changes a connection; each checked here by cuts of my own:

1. **The lower row's west end, `P 9390,17462:9526,17480` (moved from x 9397 by this run's first fix): the line at
   x 9390 is the thin metal's.** Confirmed: `tools/bc3_lines.py row 9370 9420` on rows 17450-17496 has the line
   x 9390-9393 in both metal shots on every row, with the poly (y 17462-17480) and without; chip 2's stripped shot
   has a second line, x 9394-9395, on rows 17466-17479 only. Geometry only. Fixed: back to x 9397.
2. **The strip `D 10636,16518:10716,16554`: its wide part begins about x 10658, not at x 10636.** Confirmed: the north
   line is y 16523-16524 at x 10625-10652 in four shots, 16522 at x 10656, 16519 at 10660, 16516-16517 from 10664
   (`r14/f2.png`, 5x, both chips). Geometry only. Fixed: `D 10656,16518:10716,16554`.
3. **The second latch's column south of X2's strip (y 16660-16741) has its east edge at the line x 9513-9515, not
   at x 9503; the fourth latch's mirrors it (line x 9819-9820, drawn 9829).** Confirmed: the clean shot, which has
   no rail, has the line on rows 16670-16738 and none on rows 16640-16660 where the strip crosses; north of the strip
   its line is x 9502-9507, as drawn. East side: x 9819-9820 in four shots on rows 16810-16868, x 9830-9832 on rows
   16680-16750. Geometry only (gate C' is wider: 53/21 and 51/21, were 45/21). Fixed: `D 9499,16653:9511,16741` and
   `D 9823,16783:9833,16871` added (`r14/f3w.png`, `r14/f3e.png`).

A note of the reviewer's under R102's rule, taken up: both B' gates have their lines 26-27 px apart and were drawn 16
long, the south edge 7 px short. Confirmed at six to eight columns each, and gate A' of both latches the same by 3-4
px: the four rows' south edges are redrawn (table in "Run 14"; 70/21 and 70/19, were 70/18 and 70/16).

Found correct by the reviewer: all 26 lines reproduced; both C' gates lie inside lines 26-27 px apart; the fourth
latch's arm clear of X2's strip (the strip plain to y 16783, one 13 px band, orange from y 16796); tongues and blocks
join (the block's west line is absent on the tongue's rows at u1; u2 by mosaic); `C 10553,16775` and the strip's joint
inside the box; field west of the land at x 9667; the arm's end x 10492; the plate's south edge y 16584; the M rail's
new piece one metal body in both chips, touching no contact; the other four rails without an undrawn widening; flags
7986 E, 7641 E, 7939 E, 7410, 7957, 7959, 5294 and 7585 N as stated; nothing undrawn. Not checkable: 8024 W (one
13-14 px band between land 6' and the poly's end; no poly over the land, but a join cannot be excluded from width: as
the notes have it), 5046 E and 7770 E (not separable), the 517 weaker flags, and the E inverter's tongue's join, which
rests on the west side's mirror because the rail's edge line hides it.

Fixes: commit 788fe084 (`trace/eof.txt`). After it, against the commit the round reviewed:
`tools/t.sh bc4 sameconn.py 05a1a85d`: `connections identical` (916 nets, 1658 transistors, 3 errors, 70 warnings
before and after). `.venv/bin/python tools/sameconn.py 05a1a85d`: `connections identical` (2580 nets, 5421
transistors, 0 errors, 0 warnings before and after).

Round 15 (at 05a1a85d): no findings that change a connection.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- **`bc4_m17040` has its driver** (run 109): the port (9372,16649) is met by `eof`'s row from the buried-contact
  box (9402-9440, 16637-16659); it is the upper node of the second latch, a copy of `bc2`'s pair 607 px south
  ("a structure against the west rail, not read" no longer holds). **`bc4_m17062` is the upper node of the fourth
  latch** (run 114): `bc4_m17062` = NOT(`eof_w16920` OR (`eof_w16518` AND `ck_out`)).
- `M 9463,17020:9513,17250` (W rail) and `M 9638,17100:9686,17180` (M rail) are one metal with `bc2`'s rails
  through `eof`'s pieces: `vss` / `vcc` by the metal, not only by the gate's build.
- The port `bc2_e15343` P (9532,17467), "north end: a framed patch (9526-9540, 17466-17482), not read": it is
  where the lower gate row (y 17462-17480) of `eof`'s NOR `eof_w17427` joins the pad's poly column (run 115,
  review round 135). The first unit of the block under the W rail south of y 17330 is that NOR (x 9340-9705,
  y 17332-17612).
- **`bc4_w17127` and `bc4_e17127` are drawn to their load** (runs 116-118): the ports M (9184,17200) and
  M (10008,17150) run on to the second and first gates of `eof`'s NOR under the E rail's south end, which with
  `eof_w17427` makes `cudisp_drv_in` (run 119: drawn to the CUDISP pad cell's input).
- `M 9810,17000:9858,17265` (E rail): south of a step at y 17215-17225 the rail's metal is x 9830-9884, and the
  land `D 9828,17188:9880,17260` has a second contact at (9853,17256), drawn by `eof` run 117. Geometry only.
- Seen in this ground and drawn by no package (runs 108-117): the large diffusion (9060-9255, 16782-16997),
  under the metal x 9228 with no contact, probably a tab of `eof_w16674` (its Ambiguity 341); the row
  y 17590-17612 west of x 9615 with a thin metal on it and its poly column x 9617-9630 south to the row
  y 17640-17658; a pad (9357,17432), the north end of a metal going south; an isolated box (9920-9950,
  17328-17358) inside the NOR's output diffusion; the M rail south of y 17560; the unit that `rst_lat`'s branch
  row gates east of (10572,17690).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The first line ("Nothing of this region's logic is traced yet") and Not done ("Everything else ..."): out of date. All is drawn, by `eof`, `bc4` and
  `bc2` run 13 (2026-12-17); the diffusion rectangle "drawn by no package" is `bc2`'s `cap16b` (AMB-076).

## Corrections (coordinator, from the handoffs of 2026-12-28: `bc2` run 18)

- "Run 11", Ambiguity 4 (the tab and `cap16b`; "wants a control"): the control is measured. The same kind of gap over the capacitor's own body, between the
  metals x 9185 and x 9228, has a bar of 11 px, lowest 48, against 7 px, lowest 57 on the tab's rows, and 15-17 px of dark north and south of the tab. The
  join is drawn firm in `trace/bc2.txt`.
- Not done, item 1: the four `?M` of `bc2_e15343` and the tab are read and firm; `eof_w17427` is FIRM. The M rail's east edge and `eof`'s
  `D 10490,16266:10618,16332` are still open (R102).
- "Run 7", **T10**: questioned, not changed (re-read item R106). Its diffusion entry has one flank, and `bc2` run 18 kept its twin at (9787,16257) `?` on the
  same reading. Whether T10 goes back to `?` waits for the owner. (Decided: the section of 2027-01-01 below.)

## T10 back to `?` (coordinator, 2027-01-01, the owner's decision; re-read item R106)

`trace/eof.txt`: the box `B 9772,16847:9802,16879` and its ground `D 9770,16857:9795,16869` are `?` now, as at the twin (9787,16257) 608 px north, which `bc2` run 18
kept so on the same reading: the diffusion entry has one flank only. The tab `P 9780,16837:9796,16869` and the block stay firm. Nothing was re-read and no shape moved.
**Assumption: tied** (a depletion load's plate is on its own node). `tools/sameconn.py`: connections identical; `tools/unsure.py --equations`: `eof_w16920` and
`bc4_m17062` go from FIRM to DEPENDS, no other equation changes (1,511 firm, 99 DEPENDS, 330 uncertain items).
