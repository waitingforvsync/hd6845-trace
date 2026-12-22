# rax: the five units east of the row address selector (x 7860-8110, y 4700-5470)

Trace: `trace/rax.txt` (cell `rax_inv` x5, the VSS rail). The units' east half is `trace/tc2.txt`'s
cell `tc2_rxl` (piece 8); the output pads' contacts and metals are `trace/ras.txt`'s. Measuring tool:
`tools/rax_join.py`. Run 1: serial work, 2026-11-16. Run 2: 2026-12-22 (Tom Seddon's runner, on Fable).

## Status

Done but for what Not done lists (run 2, 2026-12-22 14:33 +0000). Five units, one per selector output
(polys at y 4765, 4893, 5133, 5262, 5392), each read in place: an inverter, `rax_o#` = NOT `ras_o#`.
Drawn here: the pull-down (W/L 130/20: its diffusion runs from x 7888 to x 8016, 22 px east of the rail),
the VSS contact, the output band with its neck east to `tc2`'s load, the box under the thin metal x 7902 with
the buried contact of the output pad's poly (firm since run 2), the pad, the VSS rail. No uncertain item is
left in `trace/rax.txt`; `tools/unsure.py --names rax_o` lists none of the five nets as joined only through
uncertain items. AMB-011's four assumptions are settled (run 2, pieces A and B); AMB-028 (1) is settled
(`tc1_ns3`'s five `?M` over the boxes are firm, piece C), (2) is out of date (drawn by `tc2` piece 7; re-read,
piece D) and (3) stands as `tc2` drew it, with what was measured in piece D.

## Not done

- Nothing is undrawn in the region (`tools/undrawn.py 7860 4700 8110 5470`: 5 %, the field between the units;
  `tools/busl_mdrawn.py h Y 7860 8110` at y 4730, 4840, 5000, 5200, 5340, 5460: 0 undrawn metals).
- `trace/ras.txt` still has the five output pads as `?P` under this file's firm pad squares, and the contact of
  unit 1's pad 8 px south of the pad's centre ((7836,4945); the centre is (7834,4937), and the reviewer of round 1
  read the hole's centre at about (7835,4938)); it is still on the pad: geometry, `ras`'s file.
- `trace/tc2.txt`'s band `D 8040,5280:8066,5300` (cell `tc2_rxl`) is drawn 20 px tall; east of x 8018 the band is a
  neck with a body of about 10 px (y 5284-5292 in unit 3). Geometry only, `tc2`'s file.
- The load's tie (`tc2_rxl`'s `B`): measured in units 0 and 1 (piece D); the photos do not show the poly inside
  the box (trap 46), so it rests on the look of the box and on chip 1's fringed shot at unit 0.

## The unit (master: unit 3, the unit of `ras_o3`, poly y 5251-5273; copies at dy -497, -369, -129, +130)

From west to east (run 2 unless said otherwise; evidence under "Run 2"):

- **The output pad** (7818-7851, 5289-5320), a poly pad with a metal contact (ring and bright centre in both
  metal shots, green hole in the clean shot: `mos_w_a1b.png`, `mos_w_m.png`); its contact and its metal are
  `ras`'s. Its poly runs east, edge lines y 5294 and 5317, in the open from x 7851 to x 7877.
- **The box under the thin metal x 7902** (`tc1_ns3`, x 7890-7913): the output band's west end, x 7888-7916, widened
  south to y 5326. The pad's poly ends in it in a **buried contact** (frame: north line y 5294, west ring
  x 7877-7887, south ring y 5310-5327 with a green floor strip between its two lines, poly end about x 7904).
  The thin metal has no contact to it (`tc2`, piece 11; run 2, piece C).
- **The diffusion** runs from x 7888 (under the thin metal's west edge line) under the thin metal, the gap
  x 7917-7937 and the VSS rail (x 7931-7985) to x 8016. The selector output's poly (y 5251-5273) crosses it:
  the pull-down, W 128 between the edges, gate `ras_o#`. Above the poly: VSS (contact (7958,5222) to the rail, on
  a box that runs north under the rail to y 5205). Below: the output band (y 5275-5300).
- **The poly's end**: it runs on over field from x 8016 to its end at x 8036 (the "end cap"; under `hsw_eq_r3`'s
  thin metal x 8031 in units 2-4, where `tc2` piece 7 read it as no contact).
- **The neck**: east of x 8016 the band is narrow (north line y 5281, body y 5284-5292, south line merged with the
  north ring of the load's tie box, y 5292-5300) and runs to the load's diffusion at x 8062 (`tc2_rxl`).
- **The rail** x 7931-7985 is VSS (run 1): from y 4345 to y 5640, where it steps 45 px east to become the rail
  x 7995-8040 of the central datapath's first column (labelled `vss` in `trace/cdp3.txt`/`cdp4.txt`).

## Logic

`rax_o#` = NOT `ras_o#` (# = 0..4), extracted, firm (`tools/unsure.py --equations rax_o`): pull-down here
(W/L 130/20), depletion load in `tc2_rxl` (W/L 68/37, gate tied to the output). The outputs leave on the pads
at x 7834 to the nest of metals (`ras`), R10's and R11's comparators (`cdp2`) and the RA latch stage (`ral`).

## Ports (`ports.d/rax.txt`)

| Name | Layer | Place | Dir | What |
|---|---|---|---|---|
| `ras_o0`..`ras_o4` | P | x 7940, y 4754-4776, 4882-4904, 5122-5144, 5251-5273, 5381-5403 | in | the selector outputs' polys (`ras` draws them to x 7960) |
| `rax_o0`..`rax_o4` | P | pads (7834,4807), (7834,4937), (7834,5175), (7834,5304), (7834,5436) | out | the output pads; contacts and metals are `ras`'s |
| `rax_o0`..`rax_o4` | D | x 8048, y 4785-4800, 4913-4928, 5153-5168, 5282-5297, 5412-5427 | out | the neck, on to `tc2_rxl`'s band and the load |
| `vss` | M | x 7931-7985, y 4350 | - | the rail's north end, at `tc1`'s VSS bus |
| `vss` | M | x 7945-8035, y 5645 | - | the rail's step east, to `tc2`'s and the central datapath's rail |

## Run 2 (2026-12-22): four re-read pieces, one review

Method. The units were measured with text tools first (`tools/px.py`, `tools/rax_join.py`,
`tools/eof_edgepair.py`, `tools/eof_greenw.py`, `tools/tl3_thin.py`), then looked at: `s1_u3.png`, `s1_u3b.png`
(unit 3, 2.4x, four shots), `s2_u3w_a.png`, `s2_u3w_b.png` (its west half, 4.4x), `mos_w_a1b.png`, `mos_w_m.png`
(the west part of all five side by side), `s3_u0e_a.png`, `s3_u0e_b.png` (unit 0's east end, 5x), `s4_u0tie_a.png`,
`s4_u0tie_b.png` (unit 0's band and tie box, 7x), `s5_u3box_m.png`, `s5_u3box_a.png` (unit 3's box, 9x),
overlays `ov_u3.png`, `ov_u0.png` (all in `cache/scratch/rax/`).

**East of the rail in units 0 and 1 the clean shot is inverted** (tracing guide, trap 28): on the column x 8028
it is light where both metal shots have an edge line and dark red-brown on the features. There the reading is
from chip 2's two shots and chip 1's metal shot.

### Piece A: the pull-down's extent (AMB-011, assumptions 1 and 4; the coordinator's note of 2026-11-18)

- **One diffusion across the gap x 7917-7937**, above and below the poly. `tools/px.py col 7927 Y0 Y1 3
  metal,metal1,acid1b` down the gap, each unit (y0 = the poly's centre): the diffusion's top edge line at
  y0-31 (red 44-51 in chip 2, 42-45 in chip 1; field 160 above it), 9-12 px of plain ground (165-174, blue
  84-89), the poly (blue 47-62), 12-15 px of plain ground (170-175), the bottom edge line at y0+38 (38-51), a
  reddish shoulder of 12 px (the diagonal corner of the box's outline: `mos_w_m.png`), field. A top and a bottom
  edge line crossing the gap means diffusion in the gap; two separate diffusions would leave field with no such
  line. The dark feature run 1 saw in the gap is the gap's own bar over the band (trap 2) and that corner.
- **Nothing under the rail south of the band**: `px.py col 7948 5276 5342 3`: tan to y 5294, the edge, pink field
  y 5306-5327, the next unit's box from y 5330.
- **The diffusion's east edge is at x 8016, not at the rail's edge** (`tools/rax_join.py east`, all five units,
  both metal shots, 1 px). On the column x 8008, east of the rail's edge line (x 7994), the diffusion's top edge
  line is there at y0-31 (minimum red 34-50 in chip 2, 36-41 in chip 1) with 8 px of plain ground between it and
  the poly's edge line; on the column x 8028 it is not (160-230 down to the poly's own outline at y0-13). On the
  row through the poly's centre a line crosses the poly with its minimum at x 8015-8017 (34-59 in chip 2,
  37-62 in chip 1), the poly's body is bright again from x 8021, and its end outline has its minimum at x 8035
  (42-76). So the transistor is 128 wide between the edge lines (it was drawn 110), and the poly's last 20 px
  are an end over field, as `tc2` piece 7 read it.
- **The band east of x 8016 is a neck, and it is diffusion** (units 0 and 1, bare; columns x 8025, 8035, 8045,
  8055 at 1 px in both metal shots and chip 2's stripped shot; `tools/rax_join.py tie` prints x 8031). At x 8008
  the band is y0+16..+38; at x 8025-8045 a north line at y0+19, a body y0+23..+29 (peak red 133-151), then the
  dark north ring of the load's tie box (y0+30..+38); at x 8055 the body is y0+24..+34 and as bright as the wide
  band (166-171). Hue of the body: blue/red 0.48-0.60 in chip 2's metal shot (the wide band 0.50, the poly
  0.37), 0.35-0.48 in chip 1's (band 0.42-0.50, poly 0.26). No edge line crosses the band where it narrows
  (row y 4789, x 8005-8023: 179, 178, 171, 163, 146, 125, 111, falling without a minimum), where the line across
  the poly 24 px north has a minimum of 59. East of the load's tie box lies a pocket of field (x 8046-8056,
  y0+40..+50: green in chip 2's stripped shot).

Drawn: `D 7888,5235:8016,5300`, the poly to x 8036, the neck `D 8014,5282:8048,5297`.

### Piece B: the buried contact of the output pad's poly (AMB-011, assumption 3), five copies

The `?B` of run 1 is drawn firm, to the box's outline. Evidence (`tools/rax_join.py row`, `box`; J = the pad
poly's centre row: 4807, 4937, 5175, 5305, 5436, from `tools/rax_join.py ext`):

1. **A framed box under the thin metal, with diffusion's colour inside.** On the column x 7896 the clean shot
   has a line across the diffusion at J-12 (red about 100 against 200 on both sides), a plateau of 15 px (red
   195-205, 199/176/131: the band's tan 203/177/127, not the channel's salmon 245/173/107 of the selector's poly
   30 px north under the same metal) and the box's south line at J+12 (49-64); both metal shots have the same
   north line (69-77), a bright centre x 7892-7900 (200-230 in chip 2, 145-200 in chip 1; unit 1's is under a
   blemish in chip 2) and are dark lengthwise over x 7902-7912 on the box's rows (the poly's end). A line
   across a diffusion at the height of the pad poly's north edge line (y 5294 in the open at x 7866) is that
   poly's edge inside the box.
2. **The west ring is on the box's rows only.** Chip 1's metal shot along the row J: a line at x 7877 (red
   46-57), a sliver at x 7880 (72-80), a line at x 7884-7885 (40-48); on the band's row (F: the same diffusion
   edge facing field) and on the selector poly's row (P: a poly certainly running through over the same edge)
   there is one line with its minimum at x 7884-7886 and no line at x 7877 (98-126 there). Chip 2's metal shot:
   dark from x 7876 on J, from x 7881 on F and P.
3. **No room for a poly end and field.** In the clean shot the poly's own colour runs to x 7876 on J and the dark
   band begins at x 7877; on F field runs to x 7876 and the band begins at the same x. A poly end of its own,
   field and the box's edge would begin the band at least 10 px further west on J.
4. **The south ring**: below the box's south line (J+5..J+11 in the metal shots) a strip 20 px wide and 5-6 rows
   tall, green in the clean shot (red minus green -33 to -44: `tools/eof_greenw.py 7890 7913 J-16 J+30`), bounded
   east and west by the thin metal's own edge lines, then a second line (J+19..J+22) **in the metal shots
   only**: line, sliver, line, as a tie box has it (trap 24). `s5_u3box_m.png`, `s5_u3box_a.png` (9x). The clean
   shot has no second line: on the column x 7896 it goes from the dark line (minimum at J+11..J+12, red 53-64)
   through the green strip to field's pink (red over green from J+19 in unit 0, J+21 in unit 3; 185/125/126 by
   J+26) without a minimum (review round 1, 2026-12-22). So the box's south edge, drawn y 5326 in unit 3, is the
   metal shots' second line and the clean shot's change of colour, not a line of the clean shot.

What this does not show (trap 46): the poly inside the 10 px of the west ring. The width of that band decides
nothing by itself (the clean shot's band is as wide on F); the join rests on points 1 to 3 together. Chip 1's
fringed stripped shot does not help here: on the rows J its band x 7882-7888 is green or neutral in units 1, 3
and 4, neutral in unit 0 and red in unit 2, where the same shot is bluish on F and red on P: the thin metal's
edge lies on the junction, and that shot has its own line there (trap 4).

Drawn: the pad `P 7818,5289:7851,5320`, its poly `P 7845,5296:7904,5315`, the box `D 7888,5290:7916,5326`,
`B 7879,5292:7906,5326`.

### Piece C: `tc1_ns3`'s five `?M` over the boxes (Re-read item R88, AMB-028 (1)); `trace/tc2.txt`, piece 11

The thin metal x 7890-7913 is dark in both metal shots below each box's centre (`tools/tl3_thin.py 7895 7909
J-25 J+45 --thr 176 --min 8`: 11, 12, 19, 18 and 19 px dark in both, at y 4810-4820, 4940-4951, 5178-5196,
5310-5327, 5439-5457). Re-read as trap 27 asks:

- **Its two edge lines run through** (`tools/eof_edgepair.py 7890 7913 J+1 J+33 --win 2`; the lines' x from the
  plain stretch y 4990-5080: both on 91 of 91 rows in chip 2, x 7890 and 7913, spacing 23). Chip 2: both lines
  on 25, 25, 25, 26 and 27 of the 33 rows of each stretch, on every row from J+9, J+9, J+11, J+8, J+9 down; the
  rows above are the box's centre rows (one line found; the body is bright there); no row with neither.
  Controls (`tools/eof_edgepair.py 7890 7913 J-20 J+40 --win 2 --shifts="-8,-6,6,8"`, and `--layers acid1b`):
  the pair moved by -8, -6, +6, +8 px fits on 0-25 of 61 rows against 32-39; the clean shot, where there is no
  metal, has both lines on 0-1 of the 33 rows, a west line on 1-5 (the box's own corner) and neither on 14-21.
  Chip 1's metal shot: both lines on 17-28 of the 33 rows, neither on 0-3; its west line is not singled out on
  the plain stretch either (26 of 91 rows), so the pair is chip 2's reading alone.
- **No pad**: the spacing of the two lines stays 22-23 (a pad's ring 26-28); the metal keeps its width on
  `mos_w_m.png` and `s5_u3box_m.png`.
- **No contact**: no green patch of a hole's size inside the box (`tools/eof_greenw.py`: the end pad (7899,5633)
  has a hole of 13 x 13 px, red minus green -21 at 149/170/88; the boxes' interiors are tan, with two specks of
  12 and 14 px2 in unit 0). The green strip south of each box (20 x 5-6 px) is piece B's point 4: it lies
  between the two lines of the box's south ring, is bounded by the metal's own edge lines (a gap between two
  metal ends would be open to the ground on both sides), and chip 1's metal shot is light over it.
- Not excluded, as for every stretch of this kind (trap 27 (b)): a break inside the box's own outline bar.

The five `?M` are `M` since this run (a commit of its own); `tc1_ns3` is then one firm wire from `tc1`'s contact
(7905,4370) to the pad (7899,5633).

### Piece D: AMB-028 (2) and (3), re-read; nothing changed

- **(2) `hsw_eq_r3`'s thin metal x 8031 through units 2-4** is drawn (`tc2` piece 7, plain `M`, since `tc2`'s
  run 3; AMB-028's "nothing drawn" is older). Re-read: `tools/eof_edgepair.py 8021 8043 y0-20 y0+75 --win 2`
  (lines' x from the plain stretches y 5196-5226 and 5330-5356: both on every row in both chips): the east line
  on 96, 91, 96 of 96 rows in chip 2 and 90, 93, 95 in chip 1, both lines on 55-67, at most one row with
  neither; moved pairs on 0-18 rows; in units 0 and 1, where there is no metal, both lines on 10-12 rows (the
  tie box's own sides) and neither on 52-57. No hole under it at the tie boxes or the poly's ends
  (`tools/eof_greenw.py 8021 8043 y0-20 y0+80`: one patch of 6 px2, one of 36 px2 beyond the west line; its end
  pads (8031,5066) and (8031,5520) have holes of 11 and 13 px).
- **(3) the load's tie in units 0 and 1** (`tools/rax_join.py tie`; `s4_u0tie_a.png`, `s4_u0tie_b.png`). The box
  (interior x 8024-8040, y0+40..+54) hangs under the neck: between the neck's body and the box's interior one
  dark line of 8 px (red 30-41), no second line and no ground; the interior has the band's hue in both metal
  shots (168/136/85 in chip 2). Between the box and the plate's poly row (body y0+67..+73) chip 2 has a line,
  a stripe of 4 px (red 77-90), a line (12 px in all) and chip 1 9 px of flat dark: what trap 28 describes for
  the top-left ties whose box lies north of its plate. The same measure gives line, stripe (95-103), line in
  12 px between the poly's end and the neck, which are two nets (trap 46), so the widths decide nothing. Chip 1's
  fringed stripped shot at unit 0: red over green by 22-58 on every row from the box's interior to the poly
  row (x 8028, y 4819-4838), where the junction of the poly's end and the neck has a neutral stripe (red minus
  green 8-12 at y 4783-4786); at unit 1 the band is too dark to class (15-25). The tie stays as `tc2` drew it.

## Run 1 (2026-11-16): what was read, with run 2's corrections

- The selector output's poly was read as ending, rounded, at about x 8035, on diffusion from x 7888 to x 8000
  (class map). **Corrected 2026-12-22**: the diffusion runs to x 8016 (piece A).
- The band below the poly, y 5275-5300, "goes on east to x 8048". **2026-12-22**: as a neck from x 8016 (piece A).
- The band's west end is a box under the thin metal; the pad's poly ends at its west edge in a heavy dark box,
  read as a buried contact (`?B`). **2026-12-22**: firm, and the box runs to y 5326 (piece B).
- Assumption 2 (no contact of the thin metal to the box): `tc2` piece 11 and piece C.
- Assumption 4 (a load east of x 8048): `tc2` piece 8.
- "A poly pad under the thin metal x 8027 with a metal contact" and "a box with a metal contact at (8030, y+50)":
  the poly's end and the load's tie box under `hsw_eq_r3`'s metal, neither with a contact (`tc2` piece 7).
  "Thin metal x 8027 in short pieces": one metal over units 2-4 (piece D). Thin metal x 8068-8075: `db_b6`'s
  (`trace/bust.txt`, `trace/rde.txt`). The sixth pad (7832,5522): `hsw_eq_r3`'s (`tc2`).

## Ambiguities

None open in this file. See Not done for what rests in `tc2`'s and `ras`'s files.

## Review

(Run 1 was not reviewed by an independent agent: it predates the workflow.)

### Round 1: full review of run 2's batch (pieces A-D), 2026-12-22, at f8718ed4

One fresh reviewer (Fable), 20 images in `cache/scratch/rax/review-1/`, the rest 1-2 px profiles of all five
units. Told to suspect: the firm `B` (the poly not seen inside the box's west ring; each unit in place; unit
1's blemish in chip 2); the green strip south of each box (ring, contact or break of the thin metal); the five
`?M` made `M`; the diffusion's east edge at x 8016, the neck's layer and its run to `tc2`'s band, with the clean
shot inverted east of the rail in units 0 and 1; one diffusion or two across the gap x 7917-7937; the copies'
fit, and the pad squares against `ras`'s contacts.

Checked and found correct: A, the gap (no vertical line on the VSS or band rows in either metal shot, the top
edge line crosses it); the line across the poly at x 8016 (red 35-64), the poly's end at x 8034-8036 over field
(salmon, a pink stripe before the neck); the neck without a line across it to x 8060 (units 0-1 in the metal
shots, 2-4 in the clean shot), of diffusion's hue; 30 px of field under the rail between each band and the next
VSS box; the rail's step as one metal (`i_step.png`). B, all five: the box's centre tan in the clean shot
(195-202/175-178) like the band, not the gate's salmon (226-243/157-174); the poly's tip framed inside the box
(a north line at J-12 at x 7896 and not at x 7908, an end line at x 7903 on the J rows only); the pads'
contacts. The green strip: chip 1's fringed shot has it red (143/97/85) in all five, where the end pad's hole
(7899,5633) is green in both of chip 1's stripped shots: not a contact. C: on the strip's rows the east edge
line has the plain stretch's depth and position in both chips; no arm on either flank from y 4446 to y 5640;
the two metal shots agree except at unit 1's blemish. D: no hole at the poly ends or tie boxes of units 2-4,
the east edge line across the neck's rows (unit 3 read, units 2 and 4 by the hole test); no metal in units
0-1; the tie's band two lines 5 px apart with no pink (units 2-4). All five overlays fit (`j_ov_u0..4.png`),
nothing undrawn (`k_between.png`), five firm equations.

Findings, all geometry or comment only:

1. **The box's south ring** (piece B, point 4): the second line at J+19..J+21 is in the metal shots only; the
   clean shot goes from green to pink with no line (x 7896 and x 7908, all five), so the south edge y 5326 rests
   on the metal shots. *Confirmed* (`tools/px.py col 7896 J+4 J+26 1 acid1b,metal` at units 0 and 3: clean shot's
   minimum at J+11..J+12, green to J+18..J+20, pink after, no second minimum). Comment only: point 4 now says
   so; the drawn edge is where the clean shot's colour changes. Nothing changed in the trace.
2. **Unit 1 lies 1-2 px south of its copy** (band edges and neck at x 8010-8026). *Confirmed at 1 px*
   (`tools/px.py col 8010 y0+10 y0+44 1 metal,metal1`: the band's north line has its minimum at y0+15 in unit 1,
   y0+14 in unit 3; the pad row J is y0+44 against y0+43). Inside the outline lines' own width (6-8 px); the copy
   is left at dy -369, where the selector's poly fits. Nothing changed.
3. **`ras`'s contact of unit 1's pad**: the hole's centre is about (7835,4938), drawn (7836,4945); still on the
   pad. *Confirmed*, `ras`'s file: in Not done and in the handoff.

Could not check (reviewer): the poly inside the 8-10 px of the box's west ring (chip 2's stripped shot has a
red sliver there, +16 to +34, against green field on the control rows, barely brighter than its lines): the
join stays on piece B's points 1-3 (trap 46). A break of the thin metal inside the dark bars J+8..J+12 and
J+19..J+21, and whether the edge lines on the box's rows are the box's own, the box being as wide as the metal:
piece C's caveat; against the second, the clean shot, where the box's own sides would show as well, has both
lines on 0-1 of the 33 rows. Unit 1's box rows in chip 2 (blemish; chip 1 only). The ties of units 0-1
directly (they rest on units 2-4 and the build): AMB-028 (3), in Not done.

No trace file changed after the round (the notes only):

    tools/t.sh rax sameconn.py f8718ed4            -> connections identical
    .venv/bin/python tools/sameconn.py f8718ed4    -> connections identical

Round 1 (at f8718ed4): no findings that change a connection.
