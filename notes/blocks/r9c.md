# r9c: what R9 is compared with (x 10840-17660, y 2090-5900)

Serial work, 2026-11-16. Trace: `trace/r9c.txt`. Views in `cache/scratch/rax/`:
`r9cmp_a.png`, `r9cmp2.png`, `gap45.png`, `r9src_m.png`, `r9src_a.png`, `r9src2.png`,
`r9e.png`, `r9f.png` (the lines); `u9a.png`, `u9w.png`, `u9b.png`, `u9e.png`, `u9n.png`,
`u9s.png` (the units and their inputs); overlay check `chkD.png`.

## Status

- **Traced and extracted** (run 1, 2026-11-16; run 2, 2026-12-23; run 3, 2026-12-27): the five units' pull-downs
  (5 transistors; the loads are `dbus`'s cell `dbus_r9l`), each unit's output box, poly and pad, the five compare
  lines to `cdp1`, the five input lines from pads at x 17098 / 17142, and the RA0 and RA1 pad drivers' input
  lines. `ra#_cmp` = NOT `ra#_drv_in`, all five firm, and the ten equations of R9's comparator that take them
  (`cdp1_b#_n2`, `cdp1_b#_ne`) are firm too (`tools/unsure.py --equations`).
- **No uncertain item is in `trace/r9c.txt`** (run 2, for Re-read items R12, R96, R97).
- **The routes are re-read at their own places** (run 3, for Re-read items R20, R11 and R13: "Run 3" below): all
  48 contacts are contacts, no thin metal ends short of its pad or runs on past it, no line that passes a pad
  touches it, no poly row or column steps a track in any hop. No connection changed; the metals, polys and pads
  were moved onto their measured bodies (up to 10 px).
- What the photos do not show is under Ambiguities.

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
*Run 3 (2026-12-27): looked at. Both end on `ral`'s pads (16297,5108) and (16205,5153), each an end pad with one
metal (east) and one poly (north); so do RA1's metal y 4592 (pad (14776,4592)) and RA2's (pad (15209,4806)).*

## The five units (x 17290-17500, y 5190-5870)

One per bit, pitch 130; the top one (bit 0) is flipped upside down and shares its VSS
contact with the second. In each: a horizontal poly (the input) crosses the diffusion
under a wide rail; on one side of the crossing a box with a contact to the rail, on the
other the output band, which reaches west to a heavy dark box (read as a buried contact)
on a poly that goes to a pad with the output's metal.

| Bit | Input poly (gate at y) | Input arrives | Output pad |
|---|---|---|---|
| 0 | 5325 | pad (17142,4980), poly east and south along x 17318 | 17380,5195 |
| 1 | 5413 | pad (17098,5023), along x 17277 | 17335,5455 |
| 2 | 5543 | pad (17142,5067), along x 17235 | 17338,5587 |
| 3 | 5674 | pad (17099,5110), along x 17188 | 17338,5718 |
| 4 | 5805 | pad (17141,5152), south along x 17146, east along y 5805 (read end to end, run 2) | 17295,5847 |

The five input polys come down between the five output metals. The input pads are fed
by five metals from the west along y 4981, 5025, 5068, 5111, 5155. (Coordinates as measured in run 3; the
table had the first run's, up to 7 px off.)

## The compare lines (units to `cdp1`)

Each: metal north from the unit's pad along x 17383, 17341, 17297, 17255, 17211, west along y 4765, 4808, 4851,
4895, 4938, north along x 16555, 16512, 16469, 16426, 16383 to a pad (y 4395 / 4439); poly north under two
rails (five columns x 16384, 16427, 16470, 16514, 16557; pads at y 4178 / 4135); metal west in a nest
(y 4006, 4050, 4094, 4137, 4180) to pads at x 15382-15428, y 3918-4093; poly west under the three metals that
come down to the RA0-RA2 driver polys and under `bustop`'s vcc metal (no contact: the rings there are the gaps
between metals), bits 0 and 1 turning south to their pads; metal west 3,300 px along y 4005-4179; poly under
the supply metal x 11292-11606 and the four strobe lines (thin metals x 10850, 10894, 11068, 11199) into
`cdp1`'s channel B/C. (Coordinates as measured in run 3.)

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
   pads, so the metal is taken as another net lying on the poly (trap 13). *Read in run 3 (2026-12-27): the
   metal is `bustop`'s vcc piece (`M 14915,3914:15216,3964` and its feed x 15164-15216), 50 px wide, over both
   rows; no contact on either row under it ("Run 3", piece H2).*

## How sure

- Every metal stretch: `tools/follow.py`, corners seen on views. Polys: clean shot at
  1.9-2.6x.
- The extraction: five joins of one compare line with one `cdp1` comparator input each,
  in the order bit 0 = slice 5 ... bit 4 = slice 1, and two joins with pad driver
  inputs; nothing else merged. The order agrees with the columns (slice 5 stands in the
  column that is bit 0 in the block below).
- The overlay sits on all five units' pads, rail contacts and gate polys.

## Not done

- Nothing in the package's region is undrawn or uncertain in this file, and Re-read items R11, R13 and R20 are
  done for it (run 3). No open end (`tools/openports.py --prefix r9c`: 17 joined, 0 open).
- Not this file's, seen in run 3 and passed to the coordinator: `pads_out`'s input poly of the RA0 driver is drawn
  on south to about y 2157, under RA1's metal, where the photos show it ending at its pad (y about 2113); `ral`'s
  piece `P 14331,4480:14349,4525` lies 8-10 px west of the poly's body (x 14342-14358). Geometry only, both.
- Take next: nothing here. The package is finished.

## Ports (`ports.d/r9c.txt`)

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `ra0_cmp` ... `ra4_cmp` | P | x 10840, y 4006, 4049, 4092, 4136, 4180 | out | the compare lines into `cdp1`'s channel B/C (`cdp1_b5_b` ... `cdp1_b1_b`) |
| `ra0_cmp` ... `ra4_cmp` | D | x 17490, y 5290-5325, 5419-5447, 5549-5577, 5679-5707, 5814-5842 | out | each output band under the VSS rail, east to `dbus`'s load |
| `ra0_drv_in`, `ra1_drv_in` | P | (14929,2096), (16487,2096) | in | contacts on the pad drivers' input polys (`pads_out`) |
| `ra0_drv_in` | P | (14348,4520) | in | poly north from the pad (14344,4764), drawn to here (`ral` goes on) |
| `ra1_drv_in` | M | (14774,4592) | in | metal west from the pad (15340,4590) to `ral`'s pad (14776,4592) |
| `ra2_drv_in` | M | (15210,4807) | in | the unit's input metal, on the pad (15210,4805) |
| `ra3_drv_in`, `ra4_drv_in` | M | (16290,5111), (16202,5155) | in | the units' input metals, west ends, on `ral`'s pads (16297,5108) and (16205,5153) |
| `vss` | M | x 17441-17495, y 5150 and y 5900 | - | the rail over the units, as drawn (`bustop` goes on) |

`tools/ports.py --prefix r9c` (run 3): 12 meetings (`bustop`'s two rail pieces, `dbus`'s five output strips, `ral`'s
five lines: same names), 7 ports without a listed partner (`cdp1`'s five comparator inputs and `pads_out`'s two
driver polys, which have no port files); `tools/openports.py --prefix r9c`: 17 joined, 0 open ends.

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

## Run 3 (2026-12-27): the routes re-read at their own places (R20, R11 and R13 for `r9c`)

Five pieces, one review. No connection changed (`tools/sameconn.py 69f2c27a`, package alone and every file:
connections identical). Tools written: `tools/r9c_r20.py` (points as tiles in four shots), `tools/r9c_body.py`
(where each drawn metal or poly path has its body; `--tracks` runs `tools/tl5_tracks.py` along every piece).
Views in `cache/scratch/r9c/`, named below. The first run's views were 1.9-2.6x and its metals came from
`tools/follow.py`.

**Piece C, the contacts (R20).** All 48 contacts of the file (44 on the routes and the units' pads, four of the
rail). `tools/padring_hole.py` and `tools/trunks_holes.py` on all: each has a bright centre inside a ring in
at least one metal shot and a hole (green or neutral) in at least two of the three stripped shots. Chip 2 shows
no enclosed centre at (16424,4136), (16380,4178), (16380,4395) and (16487,2096), chip 1 none at (16510,4439):
on the views each is an ordinary pad whose ring is open towards its line. Every one was then looked at, 4x,
both metal shots and the clean shot (and chip 2's stripped shot for the RA0/RA1 pads): `a1.png` (x 11655 /
11698), `b1.png`, `b2.png` (x 14951-15428), `b3.png` (the RA0 and RA1 pads (15297,4135), (15340,4180)),
`c1.png`, `c2.png` (the ten of the cross-under x 16380-16553), `d1.png` (the five input pads), `e1.png`,
`e2.png` (the pads on the RA0/RA1 polys and the two driver contacts). Each is a widened pad (a square ring about
40 px across round one bright centre) with a cream box and a hole or pits in the clean shot. None is a
pass-over, and none was drawn from a dark stretch.

*The other way round* (a metal ending at a dark stretch, or a contact missed along a run): the two-chip test
along every thin metal on its measured body (`tools/r9c_body.py --tracks`, 67 pieces). Every stretch of 14 px
or more without metal in both chips lies at one of the piece's own end pads, but one: x 17297, y 4964-4978, where
the metal crosses bit 0's input poly (two edge bars; solid cream poly under it in the clean shot, `f2.png`).
The clean shot's low spots along the runs, each on a tile (`f1.png`, `f2.png`): (15955,4981) a green pit 10 px
across on chip 1 only; (16837,4981), (16585,4895), (16891,4895), (16383,4900), (16568,4938), (15696,4006)
residue. At all seven the metal keeps its width in both metal shots, with no ring, and chip 2's stripped shot
has nothing. The ends the first run left "not looked at" are `ral`'s end pads (`g2.png`): (16297,5108),
(16205,5153), (15209,4806), (14776,4592), each with one metal leaving east and one poly north.

**Piece J, lines that pass a pad or turn beside one (R11).** `tools/padjoin.py --file r9c` lists nothing (no
contact is reached by two metal items). The places where a line of this file passes a pad within 30 px, each
read with `tools/bc2_r11.py X,Y --len 60 --clean` on the arm towards the line, in both metal shots and the clean
shot: between pad and line there is open ground (green in the clean shot for 7-14 px) or open poly (orange, blue
39-57, for 7-12 px, where the pad's own poly arrives from under the line), 28-39 px without metal in all, against
13-20 px for a pad's own line.

| Pad | Line that passes | Between them |
|---|---|---|
| RA1's (15340,4180) | bit 4's corner (15385,4180) | ground, clean shot green 8 px |
| (15384,3918), (15382,4005), (15383,4093) | RA1's metal x 15342 | open poly 7-12 px (the pads' rows) |
| (15427,4981) | RA1's unit metal x 15385 | open poly 8-11 px |
| bit 1's (17336,5456) | bit 2's metal x 17297 | ground, green 8 px |
| `ral`'s (15209,4806), (14863,4635) | the metals y 4764, y 4592 | open poly 6-10 px |
| RA0's driver contact (14929,2096) | RA1's step x 14974 (`e3.png`) | ground, green 9 px |
| (15258,3872) (not this file's) | RA0's metal x 15299 | open poly, 7 px dark in the clean shot |
| (17098,5023), (17099,5110) | the input metals above and below | ground, green 8-14 px |
| (14993,4050), (15080,4049), (15122,4092) | the legs x 15040, x 15082 | ground, green 7 px |

Each pad's own line shows the ring only (`tools/bc2_r11.py`: 10-23 px), and at the three with a second bar
((15383,4005), (14343,4764), (15427,4981), and `ral`'s (16205,5153): 21-25 px) the bar is the pad poly's edge
under the line, with metal's yellow between the two bars and the clean shot protected but for 3-5 px.

**Piece H1, the poly rows under the supply metal (R13).** Five rows from `cdp1`'s edge (x 10840) to the pads
x 11655 / 11698, under four thin strobe metals (x 10850, 10894, 11068, 11199) and the supply metal x 11292-11606.
`tools/rab_cuts.py v 3972 4208 3` at nineteen x (10845 to 11640, every 45 px): five rows at y 4003, 4046, 4090,
4132, 4177 of the clean shot in every column. `tools/bust_runs.py h Y 10840 11640 row` along each: poly
throughout (dips of 2-3 only at the metals' margins); `... gap` along the six gap centres: nothing but the
metals' margins. Views at 4x under the supply metal: `h1.png`, `h2.png` (clean shot), `h2.png`, `h3.png` (chip 2's
stripped shot: fringes and residue, the rows' edge lines straight where they show). Five in, five out, no leg.

**Piece H2, bits 0 and 1 under the vcc metal, and the rows under the RA metals (R13).** `m1.png` (x 14930-15252,
y 3893-3990, three shots): bit 0's poly goes north from its pad along x 14955 and east along y 3917, bit 1's
along x 14998 and y 3962, both under `bustop`'s vcc metal y 3914-3964 (50 px), two rows 45 px apart with field
between, the upper staying the upper. No hole on either under the metal (`tools/tl5_tracks.py h 3917 14968 15370`,
`h 3962 15010 15412`: none but the open gap at x 15235). This is Assumption 4's "metal lying on the poly".
`m2.png`: bits 2-4 straight under the vcc feed x 15164-15216. `g1.png` (every trace outlined): six rows under the
three RA metals x 15255, 15299, 15342 (y 3872, another package's, then 3918, 3961, 4005, 4049, 4092), straight,
with no pad on a metal (the two-chip test down x 15299 and x 15342 gives only the rows' edge bars).

**Piece H3, the columns under the rails (R13).** The five columns x 16384-16557 between the pads y 4135 / 4178 and
y 4395 / 4439, under two rails (y 4212-4270, 4300-4360): `tools/rab_cuts.py h 16356 16580 3` at seventeen y: five
columns in every row; `k1.png` (clean shot) and `k2.png` (chip 2's stripped shot) at 4x, with the trace. A dark
blot 16 px wide against the second column's east edge, y 4219-4285, is on the clean shot only: chip 1's fringed
shot and chip 2's stripped shot have field there (`k3.png`, `k4.png`). The RA0 and RA1 columns x 15302 and x 15345
under the rails y 4224-4266 and y 4397-4439 and five thin metals: `tools/rab_cuts.py h 15270 15380 3` at 24 y, two
columns throughout; `n1.png` (three stripped shots, 4x). The four input L's between the unit metals: every piece
found at one x on cuts 15 px apart (`tools/r9c_body.py --poly --all --step 15`); corners on `q1.png`, `q2.png`.

**Geometry moved** (nothing else). `tools/r9c_body.py`: thirteen metal pieces lay 3-6.5 px off their bodies (the
nest y 4006 / 4050 / 4180, the units' lines y 4765 / 4895 and x 17383 / 17255, RA0's y 2098 and x 14735, RA1's step,
which is at x 14974, 12 px east of where it was drawn); `--poly`: the five columns of H3 were 2-7 px west of
theirs, the rows of H1 3-4 px north, the input pads' rows 5-6 px north, the gate rows of bits 1-3 3-4 px north
(now y 5413, 5543, 5674; W/L unchanged, 50/18). Thirty-three contacts and their pad boxes moved onto the centres
both metal shots give (3-10 px; RA0's pad (15297,4135) most). `ports.d/r9c.txt` follows. The clean shot lies
about 5 px north of chip 2's frame along H1 and 2 px east at H3; the trace is in chip 2's frame.

## Ambiguities

1. **The six items of run 1 that were uncertain are drawn firm** (run 2). Left unshown by the photographs, and
   said so above: the poly's body inside the west band of the boxes of bits 1-4, and what the 6 px neutral
   strip between each box's core line and its arm is (taken for the box's uncovered floor). Either would
   change a connection only if a poly end, ground and a box edge, or two diffusions, lay within 13 px and 6 px.
2. Assumption 4 above (bits 0 and 1: a metal lying on the poly north and east of the pads (14952,4003) and
   (14995,4048), taken as another net) has not been re-read. *Re-read in run 3 (2026-12-27) and settled: `bustop`'s
   vcc metal, no contact ("Run 3", piece H2).*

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

### Round 2: full review of run 3's batch (pieces C, J, H1, H2, H3), 2026-12-27, at 677c4112

One fresh reviewer (Fable), 23 files in `cache/scratch/r9c/review-2/` (its images and a scan script of its own),
the rest profiles, text maps and the shared tools. Told to suspect: in C, the pads where one chip's metal shot
has no enclosed bright centre ((16424,4136), (16380,4178), (16380,4395), (16487,2096) in chip 2, (16510,4439) in
chip 1), the clean shot's pit at (15955,4981) and low spots at (16837,4981), (16585,4895), (16891,4895),
(16383,4900), (16568,4938), (15696,4006), and two metals end to end or a pad along the long runs first drawn from
`tools/follow.py`; in J, the corner (15385,4180) 22 px from RA1's pad, RA1's metal x 15342 past three pads, the
step x 14974 beside (14929,2096); in H2, a contact to vcc, a leg between the two rows or a swap under the vcc
metal, and the nest's corners x 15385-15558; in H3, a step of one track under the rails, the blot (16444,4250),
the input L's corners between the thin metals; in H1, a step under the supply metal x 11292-11606; and the
geometry moved (gate rows of bits 1-3, RA1's step, the pads).

Checked (reviewer): all 48 contacts with `tools/padring_hole.py`, `tools/trunks_holes.py` and text maps, the five
doubtful pads at 4x in four shots; the seven low spots (full-bright metal of unchanged width in both chips: no
contact); `tools/tl5_tracks.py` along every straight piece (no break, no pad along a run) and flank scans for an
arm in both chips (none); every crossing over poly (pass-overs); the four port ends and (14344,4764) (one metal
east, one poly north each); every pair of J with `tools/bc2_r11.py --clean` (ground or open poly between ring and
passing metal in both metal shots; 8 px of ground between the corner (15385,4180) and RA1's pad; the step x 14974
clear of (14929,2096)); cuts of H1, H2 and H3 in the clean shot and chip 2's stripped shot (five rows or columns
at the same place on every cut, also x 15302 and x 15345; no leg, hole or swap under the vcc metal; the nest and
the output L's as drawn; RA1's column ends at y 4770 with ground below; each input L one poly);
`tools/r9c_body.py` (metals within 2 px, polys within about 3 px; x 17235 is 2-3 px east of its body: left).
`sameconn.py` against 4c9e2431, a commit of main before run 3: connections identical.

**No findings.** Seen by the reviewer and not a connection (the two measured again by the tracer afterwards):

- The blot at (16440,4250): chip 2 has marks there too (a dark spot at (16434,4257) in its metal shot, a streak
  at (16450,4253) in its stripped shot); columns 2 and 3 are whole with field between in both stripped shots.
- (15189,3961), bit 1's row under the vcc feed: chip 1's fringed shot has a 5 px green dot and its metal shot a
  dim dot; the clean shot is solid, chip 2's metal has no ring, the row does not widen. `tools/padring_hole.py
  15189,3961`: no centre in either metal shot; `tools/trunks_holes.py`: no hole in the clean shot (minimum +34).
  Not a contact.
- (15340,4590): the centre is dim in chip 2's metal shot; chip 1's has it (centre (15340,4590), area 96) and all
  three stripped shots have the hole (-33, -28, -12). A contact, as drawn.
- Bit 1's L corner is dark in chip 2's stripped shot; both metal shots show the poly.
- A comment of `trace/rad.txt` says metal reaches (16290,5109) from the north; it is poly from the pad
  (16297,4930), as `ral` draws it and as this file's end has it (passed to the coordinator).

Could not check (reviewer): the 4-6 px under a thin metal's edge line at each L corner; the rows under the vcc
metal in chip 2 (fringes; the clean shot and chip 1's stripped shot carry them); RA0's and RA1's metals at
y 2100-3800 by text only; `tools/unsure.py` not run (no `?` item in the file).

Round 2 (at 677c4112): no findings.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The rail over the five units, "Taken to be VSS ... ASSUMPTION": it is VSS by drawn metal (`bustop`, 2026-12-18, pieces `vsse`, `vsss`). The comment in `trace/r9c.txt` is corrected.
