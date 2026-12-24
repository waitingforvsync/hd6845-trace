# r9c: what R9 is compared with (x 10840-17660, y 2090-5900)

Serial work, 2026-11-16. Trace: `trace/r9c.txt`. Views in `cache/scratch/rax/`:
`r9cmp_a.png`, `r9cmp2.png`, `gap45.png`, `r9src_m.png`, `r9src_a.png`, `r9src2.png`,
`r9e.png`, `r9f.png` (the lines); `u9a.png`, `u9w.png`, `u9b.png`, `u9e.png`, `u9n.png`,
`u9s.png` (the units and their inputs); overlay check `chkD.png`.

## Status

- **Traced and extracted** (run 1, 2026-11-16; run 2, 2026-12-23): the five units' pull-downs (5 transistors; the
  loads are `dbus`'s cell `dbus_r9l`), each unit's output box, poly and pad, the five compare lines to `cdp1`,
  the five input lines from pads at x 17095 / 17141, and the RA0 and RA1 pad drivers' input lines. `ra#_cmp` =
  NOT `ra#_drv_in`, all five firm, and the ten equations of R9's comparator that take them
  (`cdp1_b#_n2`, `cdp1_b#_ne`) are firm too (`tools/unsure.py --equations`).
- **No uncertain item is left in `trace/r9c.txt`** (run 2, for Re-read items R12, R96, R97): the five output
  boxes are drawn firm to their outlines, and bit 4's input poly is read end to end. What the photos do not
  show is under Ambiguities.
- Not re-read in run 2: the routes of run 1 (the compare lines, the input metals, the RA0/RA1 lines), which
  rest on `tools/follow.py` and views of 1.9-2.6x (Re-read items R11, R13, R20 name them).

## Result (from the extraction)

    ra0_cmp ... ra4_cmp : each pulled to VSS by one transistor (W/L 50/18) whose gate is
                          the input line of the pad driver of RA0 ... RA4
    cdp1_b#_ne  = R9 bit XOR ra#_cmp              bits 4, 3, 2, 1
    cdp1_b5_ne  = cdp1_b5_a XOR ra0_cmp           bit 0, cdp1_b5_a from the island tc1
    ra_eq_r9   = NOR of the five

**R9 is compared with the row address as it goes to the pins**: the five lines that enter
the RA pad drivers (`ra#_drv_in`; the pad is the inverse of that line) are each taken to
a unit near the right edge, and the units' outputs run 6,500 px west to the comparator
above R9's register. With the units' loads (not traced) each `ra#_cmp` is the inverse of
`ra#_drv_in`, that is, the level of pin RA#. So this compare sits after the row address
selector, after the inverters `rax` and after the stage in front of the pad drivers
(`ral`), while R10's comparator takes the lines before that stage (`rax_o#`).

For RA0 and RA1 the join to the pad driver's input is drawn and extracted
(`ra0_drv_in`, `ra1_drv_in`: the same nets as the gates of the pad cells' first
inverters). For RA2, RA3, RA4 the units' input metals are drawn to where they were
followed and labelled `ra2_drv_in`, `ra3_drv_in`, `ra4_drv_in` (open joins then; all three are joined on firm geometry now): RA2's
ends on the pad (15210,4805) of the third poly that comes down from the pad drivers'
lines; RA3's and RA4's metals end at (16290,5109) and (16202,5153), not looked at.

## The five units (x 17290-17500, y 5190-5870)

One per bit, pitch 130; the top one (bit 0) is flipped upside down and shares its VSS
contact with the second. In each: a horizontal poly (the input) crosses the diffusion
under a wide rail; on one side of the crossing a box with a contact to the rail, on the
other the output band, which reaches west to a heavy dark box (read as a buried contact)
on a poly that goes to a pad with the output's metal.

| Bit | Input poly (gate at y) | Input arrives | Output pad |
|---|---|---|---|
| 0 | 5325 | pad (17135,4975), poly east and south along x 17318 | 17380,5195 |
| 1 | 5410 | pad (17095,5018), along x 17278 | 17335,5455 |
| 2 | 5540 | pad (17135,5062), along x 17238 | 17335,5585 |
| 3 | 5670 | pad (17095,5105), along x 17190 | 17330,5712 |
| 4 | 5805 | pad (17141,5152), south along x 17146, east along y 5805 (read end to end, run 2) | 17290,5845 |

The five input polys come down between the five output metals. The input pads are fed
by five metals from the west along y 4981, 5025, 5068, 5111, 5155.

## The compare lines (units to `cdp1`)

Each: metal north from the unit's pad, west along y 4770 ... 4938, north to a pad; poly
under two rails (five-wide cross-under at x 16382-16550, y 4130-4435); metal west in a
nest to pads at x 15380-15428, y 3915-4090; poly west under the three metals that come
down to the RA0-RA2 driver polys (no contact: the rings there are the gaps between
metals), bits 0 and 1 turning south to their pads; metal west 3,300 px along
y 4005-4179; poly under the supply metal x 11280-11600 and the four strobe lines into
`cdp1`'s channel B/C.

## Assumptions

1. **The rail the units sit under is VSS.** Followed north to y 4684, west along y 4670
   and up x 16606 to the rails of the band in front of the pad drivers, not to a labelled
   rail. Taken as ground because the gates cross the diffusion under it and the load
   blocks (poly at x 17550-17600) stand towards the next rail east.
2. **Each unit has a load**, so `ra#_cmp` = NOT `ra#_drv_in`. Traced by `dbus` (2026-11-17,
   cell `dbus_r9l` in `trace/dbus.txt`): a load to the rail x 17616-17667, which is VCC
   (metal-continuous with `pads_out`'s `vcc`), so assumption 1 holds too (AMB-012).
3. The buried contacts at the output polys' ends (`?B`). *Read in run 2 (2026-12-23) and drawn firm: "Run 2",
   piece OB.*
4. On bits 0 and 1's poly from the pads (14952,4003) and (14995,4048) north and east, a
   metal lies along the same path (bright in the metal shot); the follower ends at the
   pads, so the metal is taken as another net lying on the poly (trap 13).

## How sure

- Every metal stretch: `tools/follow.py`, corners seen on views. Polys: clean shot at
  1.9-2.6x.
- The extraction: five joins of one compare line with one `cdp1` comparator input each,
  in the order bit 0 = slice 5 ... bit 4 = slice 1, and two joins with pad driver
  inputs; nothing else merged. The order agrees with the columns (slice 5 stands in the
  column that is bit 0 in the block below).
- The overlay sits on all five units' pads, rail contacts and gate polys.

## Not done

- Nothing in the region of the five units (x 17100-17550, y 5100-5900) is undrawn or uncertain in this file.
- The routes of run 1 have not had a re-read at their own places: the five compare lines (x 10840-17400), the
  five input metals (y 4981-5155; `ra3_drv_in`'s and `ra4_drv_in`'s west ends at (16290,5111) and (16202,5155)
  "not looked at", both drawn on by other packages: `tools/openports.py --prefix r9c` has no open end), the
  RA0 and RA1 lines. Re-read items R11, R13 and R20 name them; take them with the pad list of `tools/padjoin.py`.
- RA4's unit input, an open join under a `_u` label until the refresh of 2026-12-24, is `ra4_drv_in`: joined by `rad`'s
  contact (17335,5800) on firm geometry since run 2.
- The first run's other pads (west of x 17100) are drawn to within about 6 px and were not re-measured:
  geometry only.

## Ports (`ports.d/r9c.txt`)

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `ra0_cmp` ... `ra4_cmp` | P | x 10840, y 4003, 4046, 4089, 4132, 4176 | out | the compare lines into `cdp1`'s channel B/C (`cdp1_b5_b` ... `cdp1_b1_b`) |
| `ra0_cmp` ... `ra4_cmp` | D | x 17490, y 5290-5325, 5419-5447, 5549-5577, 5679-5707, 5814-5842 | out | each output band under the VSS rail, east to `dbus`'s load |
| `ra0_drv_in`, `ra1_drv_in` | P | (14935,2092), (16496,2092) | in | contacts on the pad drivers' input polys (`pads_out`) |
| `ra0_drv_in` | P | (14340,4520) | in | poly north from the pad (14340,4764), drawn to here |
| `ra1_drv_in` | M | (14774,4592) | in | metal west from the pad (15345,4590) |
| `ra2_drv_in` | M | (15210,4807) | in | the unit's input metal, on the pad (15210,4805) |
| `ra3_drv_in`, `ra4_drv_in` | M | (16290,5111), (16202,5155) | in | the units' input metals, west ends |
| `vss` | M | x 17441-17495, y 5150 and y 5900 | - | the rail over the units, as drawn (`bustop` goes on) |

`tools/ports.py --prefix r9c`: 7 meetings (`bustop`'s two rail pieces, `dbus`'s five output strips: same names);
`tools/openports.py --prefix r9c`: 17 joined, 0 open ends.

## Run 2 (2026-12-23): the six uncertain items, re-read (R12; R96 and R97 for `r9c`)

Two pieces, one review. Tools: `tools/r9c_band.py` (1 px profiles in all five shots), `tools/r9c_map.py` (a
rectangle of one shot at 1 px), `tools/r9c_along.py` (a poly along a line), `tools/r9c_match.py` (the copies'
offsets), with `tools/px.py`, `tools/textmap.py`, `tools/tr1_band.py`, `tools/eof_tee.py`. m2, m1: the metal
shots of chip 2 and chip 1; a2, a1: their stripped shots; cl: chip 1's clean shot.

### Piece P4: bit 4's input poly, pad (17141,5152) to the gate under the rail (R97)

Was `?P 17135,5150 x17142 y5805 x17500`, "its run south not seen end to end". Now
`P 17146,5152 y5805 x17500 w=18`, with the pad moved to its hole (`P 17125,5135:17159,5169`, `C 17141,5152`).

- **The pad**: hole (green in cl, 161-167/154-177/78-98) and bright centre in both metal shots at x 17136-17148,
  y 5148-5158; ring x 17128-17132 and 17152-17160, y 5136-5144 and 5164-5168 (`tools/px.py row 5150 17108 17168
  4`, `col 17140 5124 5180 4`). Run 1 had it 6 px west.
- **The leg south**: body x 17138-17154 between two dark lines at x 17136 and 17156 (`tools/px.py row` at y
  5200, 5300, 5500, 5700, 5780). Open from the pad to y 5240 (red-brown in cl, orange in a2 155-176/118-141 and
  in both metal shots). From y 5244 it lies **under the wide metal** x 17085-17155 (top edge y 5243) and is
  salmon in cl: on the centre line x 17146, y 5244-5812 at 2 px, every sample has red 195 or more and red minus
  green 35-70 (`tools/px.py col 17146 5244 5812 2 acid1b`), so no contact of that metal lies on it. (Corrected
  by review round 1: the first write-up had the metal's east edge at x 17130 and the poly beside it, under its
  margin. Means over y 5300-5760: x 17143-17152 is metal's yellow in both metal shots, 179/148/76 and
  177/136/74, against open poly 165/116/63 and 138/80/44; the metal ends at x 17154-17157; the dark line
  x 17131-17137 is the poly's west edge under it.)
- **The one line across it**, y 5234-5240: the wide metal's top edge, 6 px, poly's
  colour directly on both sides (148/90/69 north, 206/156/112 south in cl); the same line lies over field at
  x 17116 (`tools/px.py col 17146 5226 5258 2`, `col 17116 ...`). Not a gap (trap 32: two edge lines with
  ground between).
- **The corner** (17146,5805) is a corner: south of it a dark line at y 5814 and pink field from y 5820; west
  a dark line at x 17134 (the poly's edge) and grey field under the wide metal (`tools/px.py col 17146 5808 5850 6`, `row 5805
  17104 17140 6`).
- **The leg east**, y 5797-5812: `tools/r9c_along.py h 5805 17146 17504 3` finds poly at every sample but
  single dark ones (6 px or less) at x 17167-17170, 17194, 17437-17440 and 17485-17488, each at the edge of a
  metal or of its margin (the wide metal, the thin metal x 17208, the rail's two edges), and `rad`'s pad
  x 17326-17359 (hole and ring: its contact (17335,5800)). Open and orange between (a2 149-165/129-140, m2
  140-174/99-123), salmon under the thin metal and the rail.
- **Flanks**: `tools/eof_tee.py v 17138 17154 5170 5790` and `h 5797 5813 17160 17500`: none on either flank.
  East of the leg south lies 12 px of field (pink, x 17158-17170: the wide metal's margin), then bit 3's input
  poly (x 17181-17199).
- Views: `p4a.png` (1.6x, three shots), `ovpad.png` (4.5x, overlay).

With it `ra4_cmp` = NOT `ra4_drv_in` and `ra4_drv_in` = NOT `ral_n1_s4` are firm (they depended on this item).

### Piece OB: the five output boxes (R96)

Were `?B`, 17-23 px wide, at the end of each output pad's poly. Now `B` to the box's outline, with the box's
diffusion and the arm drawn apart: bits 1-4 `B 17378,Y:17416,Y+40` with Y = 5434, 5564, 5694, 5825 (the copies
of bit 2's box lie at dy -130, +130, +261: `tools/r9c_match.py`, 0.90-0.98 in the metal shots); bit 0
`B 17375,5265:17416,5306`.

**The build, bits 1-4** (numbers of bit 2; `tools/tr1_band.py` and `tools/r9c_map.py a2 17372 5580 17422 5588
DY` give the same at the other three). Along the row y 5586: the pad's poly (y 5578-5594) in the open to
x 17377; a band x 17377-17390; the box's centre x 17390-17403, y 5578-5592; a band x 17403.5-17416; the
output's arm (plain diffusion, x 17416-17437, y 5567-5589, its south edge a diagonal that meets the box's
south-east corner). North of the centre a flat dark band y 5563-5575, then 4 px of lighter ground (y 5559-5562)
and the south edge line of the unit's gate poly (y 5554-5557).

1. **A framed box whose centre is not poly's colour.** The centre is plain in both metal shots (m2 165/130/77,
   m1 140/119/83, where the poly beside it is 165/119/59 and 173/85/40): the look of poly on bare silicon in a
   buried contact (trap 24), not a poly pad's orange. A dark line runs round it on the north, east and south
   (the core line: a2 red 30-45, at y 5571-5574, x 17406-17407, y 5593-5597: `tools/r9c_map.py a2 17398 5560
   17424 5600`).
2. **The poly crosses the west band; no line as dark as the ring's lies there.** On the poly's rows the band
   has two weak lines 7 px apart with a stripe between (m2: 67-73 at x 17380, 74-76 at x 17383, 44-53 at
   x 17387; a2: 70-87, 106-109, 82-98), in all four copies (`tools/tr1_band.py row 5586 17364 17397 --offsets
   "0,-130 0,0 0,130 0,261"`). In a2 the band never falls under red 70 where the core line on the other three
   sides is 30-45, and its red minus green stays +13 to +27, the poly's (+24), with no neutral sample. In both
   stripped shots poly's hue runs on into the west half of the centre and stops at x 17395-17396 (a2: +17 to
   +23 west, -7 to +4 east; a1: +6 to +30 west, -11 to -3 east: `tools/r9c_band.py row 5586 17368 17398`): the
   poly's tip inside the box.
3. **No room for a poly end and field** (rax's point 3). The poly's own colour runs to x 17377, where the band
   begins, and the band (12.5-13.0 px in m2, four copies) is as wide as the ring where it certainly faces field
   (north: 12-13 px flat dark, then the 4 px of ground and the gate poly's edge line, 24 px in all between two
   certain nets: `tools/r9c_band.py col 17396 5544 5588`).
4. **The arm and the box are one diffusion.** The arm's north edge line (y 5566) runs into the ring's north
   side and its south edge line (the diagonal) into the ring's south side at x 17406-17416, y 5589-5596, which
   is black right across (a2 red 30): no ground passes between box and arm at the south. Both metal shots have
   one flat line between centre and arm (m2 11.5-12.4 px with red 37-53 throughout; m1 10.0-10.7 px, a single
   minimum, 27-34; four copies: `tools/tr1_band.py row 5580 17395 17422 ...`), no wider than the ring's north
   side. The ring's core line lies 5 px inside the arm's north edge and in line with its south edge, as an
   entry has it (trap 24).
5. **What a2 shows in the east band, and what it is taken for.** At 1 px the band is the core line
   (x 17406-17407, red 30-40), a strip x 17409-17412 that is neutral and half bright (red 70-90, red minus
   green -1 to +4), a weak dip at x 17413-17414 (60-70) and the arm from x 17416 (160-170, +25 to +35), in all
   four copies. The strip is closed at its south end by the black line of point 4 and crossed at its north end
   (y 5565-5573) by red 50-60. cl has it as a cream arc round the north and east of the centre (152-180/123-160),
   with its own dark line (41-53) at x 17413-17417 before the arm's green. Taken for the floor of the box that
   the poly's tip does not cover (trap 26 knows it: green in cl, pale in a2), not for ground: it does not open
   to field at either end, the dip between it and the arm is weaker than the arm's own outline, and it is 6 px
   wide between two diffusions. The same strip lies between arm and core line at `dbus`'s firm tie box 180 px
   east (`tools/textmap.py 17522 5372 17600 5428 2 --acid`: three columns greener than red at x 17548-17552).
6. cl is not used inside the box: it has the centre dark and the ring's north and east sides bright (trap 28).
   a1 has the west band's inner half (x 17382-17388) dark and greener than red, which would be ground by
   `larr`'s reading of that shot; but the same shot has the certain 4 px of ground north of the box red (+29 to
   +39), so its hue is not read here.

**Bit 0** (its own build: the poly comes down from the pad (17380,5195) along x 17378-17394, the arm leaves
east, y 5284-5302). Read in place (`tools/r9c_band.py col 17389 5254 5290`, `tools/r9c_map.py a2 17374 5256
17416 5296`, `... a2 17398 5280 17440 5312`, `... m2 ...`):

- Down the poly: its body to y 5264; a line y 5265-5268 that is not black (m2 61, m1 69-74, a2 80); **a plateau
  y 5269-5275, x 17383-17399, of poly's colour** (m2 125-134/84-96/53-62, a2 133-143 with red minus green +23
  to +28, m1 122-128); a second line y 5276-5281 (m2 39-50, m1 46-52; a2 71-83, neutral); the centre
  x 17391-17402, y 5282-5292. So the poly is seen inside the box's first line: this is the same sequence as the
  west band of bits 1-4 (line, stripe, line), with a stripe wide enough to show its colour.
- West of the centre a strip x 17375-17385 of poly's hue runs down to y 5292 (a2 red 90-110): the poly's end
  covers the box's north and west.
- East: core line x 17405-17407, the neutral strip x 17409-17412 from y 5282 to y 5301 (brighter at its south
  end, a2 110-120), the dip at x 17413-17415, the arm x 17417-17438. The strip's south end is closed (a2 40 at
  y 5304-5306, as dark as the arm's own south outline, 50).
- The box's outline: x 17375-17415, y 5265-5306 (its south line runs into the edge line of the unit's gate
  poly, y 5308-5316).

**What this does not show** (trap 46): the poly inside the 13 px of the west band of bits 1-4 as a body of its
own (the join rests on points 1-3 and on bit 0's plateau), and the diffusion under the 6 px strip of point 5.
Views: `b2m.png`, `b2n.png` (8x, four shots), `b0m.png` (6x), `ov01.png`, `ov24.png` (overlays on chip 2's two
shots), `u2a.png`, `u2b.png` (2.6x).

Geometry besides: bit 0's output poly is `P 17386,5195 y5292 w=16` (x 17378-17394; was x 17371-17389); the
poly of bits 1-4 runs to x 17401 on y 5456, 5586, 5716, 5847; each arm is `D 17410,Y+3:17450,Y+26` and each box
`D 17380,Y:17416,Y+40` (the south outline: dark to y 5605 in m2 and y 5602 in m1 at bit 2, field from y 5609;
drawn to y 5599 before review round 1). The pads of bits 3 and 4 are on their holes since that round:
`C 17338,5718` (ring x 17324-17352, y 5700-5736) and `C 17295,5847` (ring x 17282-17310, y 5832-5864).

## Ambiguities

1. **The six items of run 1 that were uncertain are drawn firm** (run 2). Left unshown by the photographs, and
   said so above: the poly's body inside the west band of the boxes of bits 1-4, and what the 6 px neutral
   strip between each box's core line and its arm is (taken for the box's uncovered floor). Either would
   change a connection only if a poly end, ground and a box edge, or two diffusions, lay within 13 px and 6 px.
2. Assumption 4 above (bits 0 and 1: a metal lying on the poly north and east of the pads (14952,4003) and
   (14995,4048), taken as another net) has not been re-read.

## Review

(Run 1 was not reviewed by an independent agent: it predates the workflow.)

### Round 1: full review of run 2's batch (pieces P4 and OB), 2026-12-23, at 49f8a80f

One fresh reviewer (Fable), 14 images in `cache/scratch/r9c/review-1/`, the rest profiles and text maps. Told
to suspect: whether the poly enters each box (the west band of bits 1-4, trap 46; bit 0's band y 5265-5281)
and whether arm and box are one diffusion (the 6 px neutral strip of chip 2's stripped shot), each copy in
place; a contact where the thin metal x 17330-17345 crosses bit 4's output poly; the pads of bits 3 and 4; in
P4 the line y 5234-5240, the run under the wide metal, the single dark samples of the east leg, the corner and
the pad's place.

Checked and found correct (4x or more, two shots or more, with 1-2 px profiles): P4's pad (ring, bright
centre and hole in four shots; one metal arrives, nothing else leaves; `p4pad.png`); the line y 5234-5240
(poly's colour on both sides and through it in three stripped shots); the leg south (no poly west of it or in
the pink strip east; field to bit 3's poly); the corner, a corner (`p4corner.png`; a dark blob at (17122,5805)
is in chip 1's shots only); the east leg (poly at every sample, no hole under the metal x 17208, `rad`'s
contact (17335,5800) real and its metal ending there, the poly's end at about x 17498; `p4east.png`). OB, bits
1-4: the four copies agree within 1 px (`mos_m.png`, `mos_a.png`); the black core line (chip 2's stripped
shot, red 30-45) runs north, east and south of the centre and is absent west (red 70 or more, poly's hue); the
neutral strip x 17409-17412 has the arm's plain diffusion directly beyond it; `dbus`'s tie box (17555-17585,
5384-5409) shows both pictures, the same strip on its arm side and line / stripe / line where its plate's tab
enters (`dbtie.png`). The arms are diffusion and run tan into the band under the rail in all five. Bit 0: the
same sequences in place, ground between box, arm and the unit's gate poly (`ob0.png`). Bit 4's output poly
under the thin metal at (17338,5847): no hole, no widening, solid poly in three shots (`x4.png`, 7x). No metal
over any box; the framed rectangles between the units are field.

Findings, all geometry or comment only:

1. **The wide metal over P4** reaches x 17157, not x 17130: the poly lies wholly under it from y 5246 to the
   corner, and the line x 17130-17138 is the poly's west edge. Still no contact (the clean shot's centre line
   has red 204-229 and red minus green 46-61 on every row; chip 2's stripped shot has one neutral patch,
   y 5373-5381, beside metal pits, absent in chip 1). *Confirmed* (means over y 5300-5760 of both metal shots
   per column: metal's yellow on x 17143-17152, dark from x 17155). Notes only: piece P4 corrected where it
   stands.
2. **The pads of bits 3 and 4**: holes at (17338,5719) and (17295,5849), drawn `C 17330,5712` and
   `C 17290,5845` (both holes inside the drawn squares). *Confirmed* (`tools/px.py row 5719 17316 17360 4`,
   `col 17338 5696 5740 4`, `row 5849 17274 17316 4`, `col 17295 5828 5868 4`: centres (17338,5718) and
   (17295,5847)). Fixed: both pads and their contacts moved, each pad's poly starts on the new centre.
3. **The boxes' south outline** of bits 1-4 lies at about y 5606 (+dy), drawn y 5599; only field beyond.
   *Confirmed* (`tools/r9c_band.py col 17396 5588 5612`: dark to y 5605 in chip 2's metal shot, y 5602 in chip
   1's, field from y 5609). Fixed: `B` and the box's `D` drawn to Y+40; bit 0's to y 5306.

Could not check (reviewer): the poly as a body inside the 12-13 px west band, and the diffusion under the
6 px strip (both joins rest on the ring's asymmetry and on the `dbus` control: Ambiguities 1); chip 2's
stripped shot under the wide metal (fringes); the routes west of x 17100 and `dbus`'s loads (not in the batch).

The connections are the same before and after the fixes:

    tools/t.sh r9c sameconn.py 49f8a80f            -> connections identical
    .venv/bin/python tools/sameconn.py 49f8a80f    -> connections identical

Round 1 (at 49f8a80f): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The rail over the five units, "Taken to be VSS ... ASSUMPTION": it is VSS by drawn metal (`bustop`, 2026-12-18, pieces `vsse`, `vsss`). The comment in `trace/r9c.txt` is corrected.
