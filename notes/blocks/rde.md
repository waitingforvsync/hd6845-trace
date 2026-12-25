# rde: the data bus through the central datapath's rows D and E (y 5150-5700), and to R10's two west slices

## Status

Run 2, 2026-12-24 20:30 -0600 (re-read item R17, with R20's and R41's places on these lines). Wiring only
(`trace/rde.txt`), no transistors, no `?` item. Drawn and firm: the five slice bit lines `db_b4`..`db_b0`
(data bits 4..0), one metal each from y 5140 to y 5710 (`cdp1` draws the same lines; AMB-019 resolved 2026-12-23);
data bit 6 from `bust`'s end (8075,5030) to `cdp2`'s `db_b6` (8118,7400); data bit 5 from `cdp1`'s tap (8727,5140)
by a poly hop along y 6087 to `cdp2`'s `db_b5` (8532,7400). Run 2 re-read every stretch where the follower's
metal test fails on these lines and every place where a line lies over another package's box: the metals are
continuous as drawn, with no contact and no arm on the way (section "Run 2"). Fourteen ports, all joined by drawn
metal, no open end (`tools/openports.py --prefix rde`).

Slices: `cdp1` c1..c5 = `cdp2` s3..s7, x = 8857 + 390 k (k = 0..4), data bits 4, 3, 2, 1, 0.

## Result

`tools/bust_fanout.py` on the full extraction:

| Data line | Write strobes |
|---|---|
| bits 0, 1, 4 | R0-R2, R4-R9, **R10, R11** (via the `?M` stretch) |
| bits 2, 3 | R0-R2, R4-R7, R9, **R10, R11** (via the `?M` stretch) |
| bit 5, bit 6 | R0-R2, R4, R6-R8, **R10** |
| bit 7 | R0-R2, R8 |

So `wr_r11` is on bits 0-4 and `wr_r10` on bits 0-6: the datasheet's R11 (cursor end
raster, 5 bits) and R10 (cursor start raster, 5 bits, plus bits 5-6, the blink mode).
`cdp2` row A is R11 with s3..s7 = bits 4..0; row C is R10 with s1 = bit 6, s2 = bit 5,
s3..s7 = bits 4..0. 3430 transistors before and after; 0 errors, 0 warnings.

What the check does and does not show: bits 5 and 6 arrive on firm geometry by routes
that have nothing to do with rows D/E, and they land on s2 and s1 in the order that
continues s3..s7 = bits 4..0. For the five lines the check is satisfied by any reading
in which the lines join at all; it does not test the `?M` stretch.

## The five lines through rows D and E

Method: `tools/rde_dim.py` (dark stretches along a thin line, per slice, both metal
shots), `tools/rde_edge.py` and `tools/rde_xs.py` (cross-profiles), sub-pixel medians of
the five slices (`tools/cdp1_sr.py`) at 4x-8x in four shots, and the five slices singly
at 5x. Images in `cache/scratch/rde/`.

- **y 5150-5542**: bright metal x (xc-7)..(xc+5), xc = 8856 + 390 k. Dark stretches of
  4-14 px in all five slices at y 5166, 5183-5196, 5385, 5403, 5413-5423, 5451-5460,
  5481, 5509-5517: edges of poly and diffusion underneath. The longest (y 5183-5196) is a
  thin poly; the metal's two edge lines run straight through it (`sr_5190.png`, 5x).
  No pad, ring or widening (`sv4.png`, `srm_5375.png`).
- **y 5596-5700**: bright metal x (xc-5)..(xc+11) (4 px east of the upper piece, and
  wider), crossings of 5-11 px at y 5601-5606, 5632-5639, 5670-5677, 5683-5690. No pad.
- **y 5542-5596, the stretch in question.** In both metal shots and all five slices the
  bright metal fades out at y 5540-5547 (tapering to its west side) and comes back at
  y 5593-5600 as a blob x (xc-7)..(xc+11). In between there is no bright metal on the
  line. What is there:
  - Underneath (`acid1b`): a diffusion column x (xc-18)..xc, y 5512-5590 (flat tan, the
    colour of the VSS diffusion under the rail beside it), a heavy dark line along its
    east side x (xc-2)..(xc+4) from y 5545 to 5588, and east of that the poly pad
    (xc+6)..(xc+60) x 5548-5588 of the next track's contact (xc+42,5562). A thin bar
    crosses the column at y 5557-5567: black in `metal`, `metal1` and `acid` from
    x (xc-25) to (xc+3) (the column only; review), two faint lines with a pale band between in `acid1b`. Below
    y 5590 the line is over bare field (pink).
  - Metal layer: `metal1` is dark over x (xc-8)..(xc+2) (44-59, against 82-99 on the open
    part of the column at xc-14) where `acid1b` is flat; `metal` is dim there (62-106).
    The dip of the line's west edge at xc-10 is present above, in and below the stretch.
    A strip x (xc+6)..(xc+10) is bright (95-150, the level of poly in the open, below
    metal's 165-190) at y 5548-5556 and 5566-5590, and one 6-8 px edge line (not a
    metal-to-metal gap) separates it from the pad's metal.
  - At y 5557-5567 everything is black; nothing can be seen across the bar.

  Readings considered:

  1. **Continuous (adopted, drawn `?M` w=10).** The metal's west edge is seen on both
     sides of the bar (y 5547-5556 and 5570-5586, all five slices, both metal shots), so
     only y 5557-5568 (about 12 px) is unseen. Read as the line narrowing to about 10 px,
     x (xc-8)..(xc+2), to clear the pad metal of the contact at (xc+42,5562), whose west
     edge is at about xc+16; a 10 px metal is all edge line and reads dark. The bright
     strip is the poly pad seen in the gap. For it: the metal-layer darkness with nothing
     underneath, the continuous west edge, the taper at the top and the wide blob at the
     bottom, and that neither end can be an end: there is no contact pad, no room for one
     (the smallest contact metal seen elsewhere is 14 x 40), no contact marks on the
     column in `acid1b` (the VSS contacts at (xc-63,5430) and (xc-63,5655) show theirs
     plainly in the same median), and the lower piece's top is over bare field.
  2. One long narrow contact from the line to the column (a tap into row E). Same net as
     reading 1. Against: the bar crossing the column inside it.
  3. Two pieces, each with a small contact onto the column on either side of the bar,
     the bar being a poly finger from the pad: a transistor in series with the line,
     gate on the pad's net. **This is the reading that would make the join wrong.**
     Against: two contacts of about 10 x 12 and 10 x 16 px, with no pad; no contact marks;
     a per-slice gate for a bus switch. Not excluded by sight.

  The two honest passes (medians, then profiles and single slices) do not show metal
  across the stretch directly, so the join of each of the five lines is an assumption and
  is listed by `tools/unsure.py`. Do not rename the `cdp2` bus names on its strength.
  What would settle it: tracing row E's cell (what the column, the bar and the heavy
  line at xc-2..xc+4 are), or a sharper photo of one slice.

Independent review (2026-11-17): leaning continuous, about 80%. "Neck" is an
interpretation; the dimness is also explained by the column's heavy east edge printing
through. The bar is probably a thin poly across the column (far blacker than the thin
poly under the same line at y 5190; pale double line in `acid1b`, as protected poly): a
probable gate, and if so the island below it (y 5567-5590) needs a contact, which only
the bit line can give (chip 2's metal shows an oval at xc-8..xc+2, y 5565-5588). So the
column is probably row E's tap on the bit line (same net), and "no tap on these lines"
is not firm at this spot. A series transistor in the bus (two pieces, contacts either
side of the bar) is not excluded. Settling it needs row E's cell traced.

## Bit 6 to R10's s1

`bust` drew the metal (data bit 6: `db_b6`'s metal, with the contact (8078,5020) onto
`db_b6`) to (8075,5040). It runs on south along x 8075 to y 5848, steps east to x 8118
along y 5840-5856 and runs south along x 8118 to `db_b6`'s drawn top (y 7395).
The step lies on one of channel 1's poly lines with no contact (uniform salmon under it;
`cdp2` found the same at the line's lower jog). Views: `b6a.png`, `s1a.png`, `s1b.png`,
`s1jog.png`. Firm.

Possible taps, not established and not drawn:
- (8116,6120): a similar heavy-outlined tan box under the line, 8105-8128 x 6100-6140
  (review, `rv_rde/b6C.png`).
- (8118,7088): a rounder, wider blob (about 18 px) on the line between two poly
  crossings; `acid1b` has a small heavy-outlined box there (`s1pad.png`, `tap.png`).
  The line carries on both sides (dark stretches of 9-13 px).
- y 5110-5440: the line lies over three diffusion regions (x 8062-8085, pitch 130) of
  the logic west of rows D/E; `tools/follow.py` lists contact candidates at y 5111, 5161,
  5295, 5360, 5407. No pad or ring seen at 2.9x.

**Run 2 (2026-12-24): none of the three is a tap.** (8116,6120) is `tc2`'s tie box `B 8104,6113:8128,6134`,
(8118,7088) is `cdp2`'s `?B 8098,7076:8136,7092` (the tie of the load of `tc1_ns3`'s inverter; `cdp2`'s review round 1
removed a contact drawn there), and the three diffusion regions are the output nodes `rax_o2`, `rax_o3`, `rax_o4`
west of `tc2_rxl`'s load plates. The readings are in "Run 2" below.

## Bit 5 to R10's s2

`db_b5`'s tap metal at x 8727 runs from y 5150 straight down to a contact
(8728,6088) on a poly pad; the poly runs west along y 6079-6095, under the metals at
x 8687, 8620 (a VSS rail) and 8553 with no pad on any, to a pad with the contact
(8485,6087); that pad's metal has its line on the west side and goes south along x 8464
to y 6999, east to x 8532 and south to `db_b5`'s drawn top (y 7395). Views:
`s2top.png` (4x, three shots: both rings, both green patches, the poly end to end),
confirmed by the review. The poly under the x 8532 leg (y 6965-7135) is another net (from
a pad (8530,6950) on the x 8505 metal, turning west at y 7125), with no contact to this
line;
`s2c.png` (the pad and its line at 6x; the corner), `ov_s2.png` (overlay). Firm.
The follower's contact candidates on the x 8727 metal (y 5176, 5335, 5494): field or
poly under the line, no pad (`tap.png`). Run 2 (2026-12-24): the one at y 5494 lies on the east edge of `cdp2`'s
buried-contact box `B 8690,5462:8722,5500` (on a `vss` diffusion wire); no contact, see "Run 2".

## Run 2 (2026-12-24): R17, the follower's failures on these lines

Why: `tools/follow.py`'s metal test (median red > 177, green > 128 on the centre line; `tools/tl5_tracks.py v` is the
same test in both chips) reports no metal on these lines for up to 97 px at a time, and run 1 took the lines from
views and from `tools/rde_dim.py`. Each such stretch is now read by where the bright body lies across the whole
width in both metal shots and by the clean shot's protected colours (`tools/rde_r17.py XC Y0 Y1`, written for this;
`tools/tl3_thin.py`), each place over a box by the tests of traps 22, 26 and 27, and each end and corner at its place.

| Line | Centre-line test fails in both chips (8 px or more) | Longest stretch dark across the whole width in both chips | Body on full rows (chip 2 / chip 1) |
|---|---|---|---|
| bit 6, x 8075, y 5030-5848 | 20 stretches; 5096-5189, 5230-5319, 5354-5450 the long ones | 12 px (y 5437-5448) | 8067-8081 / 8069-8082 |
| bit 6, x 8118, y 5848-7400 | 42 stretches; 6121-6145, 6222-6255, 7023-7067 the long ones | 21 px (y 6225-6245), then 12 | 8110-8125 / 8112-8125 |
| bit 5, x 8727, y 5140-6094 | 14; 5457-5474, 5476-5495 | 11 px (y 5461-5471) | 8722-8734 / 8723-8734 |
| bit 5, x 8466, y 6088-6999 | 24, none over 15 px | 8 px | 8459-8473 / 8461-8473 |
| bit 5, x 8532, y 6999-7400 | 6, none over 13 px | 8 px (15 px in chip 1 alone, y 7069-7083; 11 in chip 2 alone, y 7143-7153) | 8527-8538 / 8528-8538 |

- **The three long failures on x 8075 (y 5096-5189, 5230-5319, 5354-5450)** are where the line lies over the output
  diffusions of `rax`'s inverters 2, 3 and 4 (west of `tc2_rxl`'s load plates, whose west edge is at x 8083). There the
  bright body is 6-8 px wide, x 8067-8074, in both chips (58, 44 and 59 rows running; what is left are the 10-13 px bars at each diffusion's north and
  south edge and one row at y 5279), where between the diffusions it is x 8068-8083; the
  east half is dark (red 77-90 at x 8077-8086, `tools/px.py row 5140 8050 8100 3`). The clean shot is protected under it
  all the way (tan 195-203/170-188/131-143 at x 8068-8080, no green, where the same ground at x 8047-8056 is open:
  104-139/134-188/51-87). The same picture stands over inverters 0 and 1 further north, in `bust`'s stretch of the
  line (rows 4773, 4901). So the metal is there and the centre-line test fails on its dark east half: trap 19's second
  case. No contact: no patch of green between the edge lines from y 5045 to 5848 (`tools/eof_greenw.py 8068 8083 5045
  5848`: none; the line's own pad (8078,5020) gives a hole 13 px wide, red minus green -37), no widening, no ring.
  A contact there would join `db_b6` to `rax_o2`, `rax_o3` and `rax_o4`.
- **x 8118, y 6225-6245 (21 px dark in both; the centre-line test fails y 6222-6255)**: the line passes over the west
  side of `tc2`'s box `B 8116,6220:8148,6251`. `tools/eof_edgepair.py 8108 8127 6214 6258` finds both edge lines on 36
  of 45 rows in chip 2 and 41 of 45 in chip 1 (never neither; a plain stretch, y 6275-6345, gives 63 and 64 of 71), but
  the same test on the clean shot, where there is no metal, finds the west line on 19 rows and the east on 20 (both on
  9): the box's own lines (trap 27(b)). Corrected by review round 1: **the metal's own lines stand on y 6219-6224 and
  6250-6258 in both chips (x 8105 and 8130) and the west one on y 6225-6235; on y 6236-6249 no line is certainly the
  metal's**, and the clean shot's tan does not show protection there (the same tan lies at (8139-8142, 6282), away from
  the metal). The line is drawn through as plain metal on these grounds: the same x and width directly above and below,
  the stretch darker in chip 2 (about 110/100/50) than bare ground or open poly would be, no green between the lines
  (the clean shot's centre is red over green by 36-48), no ring and no pad. Chip 2's west line stands 3 px further out
  on the box's rows (spacing 25 against 22); chip 1's does not (23).
- **x 8118, y 6105-6134**: `tc2`'s tie box `B 8104,6113:8128,6134`, as wide as the metal. One bar of 9 px dark in both
  (y 6105-6113), then the body at x 8110-8120. No hole: the clean shot's centre is red over green by 24-47 on the box's
  rows (`tools/textmap.py 8094 6086 8145 6152 3 --acid`), against the green hole of the pads (8728,6088) and
  (8485,6087); chip 2's stripped shot is green or neutral over the box's east half, which trap 27(d) says a tie box is
  with or without a metal. The metal keeps its width.
- **x 8118, y 7072-7107**: `cdp2`'s `?B 8098,7076:8136,7092`. Bars of 8 and 12 px with a bright stretch between
  (y 7083-7092, red C-E, 12 px across) in both chips: the picture of trap 27's second paragraph, which names this
  box. The clean shot has a green patch of a hole's size here, between the edge lines but for 4 px (x 8116-8129,
  y 7087-7100, 88 px, widest row 11, the size of the pad (8728,6088)'s hole; `tools/eof_greenw.py 8111 8125 5848 7400`),
  and chip 2's stripped shot is neutral to green at y 7092-7096. It is not a contact (review round 1, with its view
  `review-1/p2m_all.png`): the metal is as wide as the plain line (x 8112-8126 at y 7088 and at y 7160); chip 1's
  fringed stripped shot is red over green there, where a pad's hole is green; the upper half of the centre is cream;
  and the real contacts at the same place of the slices 780 and 1170 px east have a 40 px ring and a pitted green
  hole. So `cdp2`'s review round 1 stands.
- **x 8118, smaller green hits** (`tools/eof_greenw.py`): slivers at (8111-8115, 6009-6012) and (8111-8112, 6031-6037)
  and a band at y 6292-6297 that runs 17 px beyond the east edge line: edges, not holes (review round 1).
- **x 8727, y 5457-5503**: the line runs along the east edge of `cdp2`'s box `B 8690,5462:8722,5500`, which lies on a
  `vss` diffusion wire and takes a poly row (y 5470-5489) east under the line. Two bars (y 5461-5471, 11 px; 5486-5493)
  where the row's edges cross; green slivers 4-5 px wide at x 8724-8728 on y 5462-5470 and 5489-5501, north and south
  of the row: the box's floor beside its poly (trap 26, third paragraph), not a hole (the pads' holes are 11-13 px wide
  in a widened pad; here the body is x 8721-8733 above and below as elsewhere). A contact there would put `db_b5` on `vss`.
- **Ends and corners.** (8078,5020), `bust`'s contact: ring y 5032-5042, then the body; the clean shot is protected
  pink beyond the hole (`tools/px.py col 8076 5004 5060 2`). (8728,6088): the metal arrives from the north, ring
  y 6068-6080, clean shot protected through it (no green or khaki), hole y 6084-6095. (8485,6087): the line x 8459-8473
  begins at y 6081 beside the pad (bare ground north of it) and lies against the pad's west side, 9 px of ring between
  its body and the pad's bright centre, one outline round both (`r17_pad8485.png`, 5x, three shots). The step y 5846-5855
  from x 8067 to 8121: bright without a break in both chips on a poly row with no hole (`tools/textmap.py 8058 5822 8136
  5876`). The corner (8522,6999): one bar of 6-8 px (red 86 and 84 at the least) where the arm meets the leg, the west
  edge of the poly column under the leg (the clean shot goes from pink to salmon there, protected throughout;
  `r17_corner.png`), as deep as a bar of the same metal over a poly edge (67 and 52 at (8466,6400)).
- **Arms and branches**: `tools/eof_marm.py --all trace/rde.txt`: 11 segments, no hit. The poly hop y 6079-6095:
  `tools/eof_tee.py h 6079 6095 8500 8712`: none on either flank.
- **Geometry corrected (connections the same)**: the five bit lines are one `M` each at x 8857 + 390 k (they were two
  pieces, the upper drawn 3-4 px west of its body: body x 8851-8864 + 390 k above and below the stretch of AMB-019);
  bit 5's west leg x 8464 -> 8466. `tools/t.sh rde sameconn.py 7be21b1f` and `.venv/bin/python tools/sameconn.py
  7be21b1f`: both `connections identical`.

What this does not show: a break shorter than an edge bar (under about 13 px) inside one of the bars; trap 27(b)'s
limit on the centre rows of the tie box at y 6113-6134, where the box is as wide as the metal, and on y 6236-6249
over the box at y 6220-6251, where no line is certainly the metal's own.

## Ports

| Net | Layer | Where | Note |
|---|---|---|---|
| `db_b4`..`db_b0` | M | (8857 + 390 k, 5140): `cdp1`'s bit lines; (8857 + 390 k, 5710): `cdp2`'s bus lines | data bits 4..0; `cdp1` draws the same metals to y 5720 |
| `db_b6` | M | (8075,5030): `bust`'s metal runs on; (8118,7400): `cdp2`'s runs on | data bit 6 |
| `db_b5` | M | (8727,5140): `cdp1`'s tap metal runs on; (8532,7400): `cdp2`'s runs on | data bit 5; the poly hop y 6087 is inside the package |

The same, one per line: `ports.d/rde.txt` (run 2). Direction `?`: a data bus line is driven from either end.

## Ambiguities

None open (run 2, 2026-12-24). The list of 2026-11-17, with what became of each:

1. The stretch y 5542-5596 on the five lines (above): reading 1 adopted, reading 3 not
   excluded. Resolved 2026-12-23 (AMB-019, `cdp1` run 3): one metal, no gate.
2. Taps on bit 6's line (above). Run 2: none (the three places are other packages' boxes and nodes, passed over).
3. `cdp1`'s notes say of rows D/E "the column bit line x 9240-9256 straight through to
   y 5700": at 0.5-3x it looks so; at 5x and above the stretch is not plain metal.

## Review

Run 1's review (2026-11-17) is in "The five lines through rows D and E" and the sections on bits 5 and 6 above.

**Round 1 (full review of run 2's batch of re-reads, 2026-12-24 21:10 -0600; one fresh Fable agent; images
`cache/scratch/rde/review-1/`).** Pieces: bit 6's upper leg and step; bit 6's lower leg; bit 5's upper leg, pads and
poly hop; bit 5's lower legs and corner; the five bit lines as redrawn, and bit 7's metal at the follower's old stop.
Told to suspect: the half-width body over the three diffusions and a contact there; the 21 px at y 6225-6245; the
tie box as wide as the metal; the box at (8118,7088); the green slivers at y 5462-5501; the dark north of the pad
(8728,6088); whether the line x 8466 is on the pad (8485,6087); the corner (8522,6999); the drawn x of the lines.
It viewed bit 6's lower leg whole, the listed places at 4x or more in the metal shots, the clean shot and chip 1's
fringed shot, and ran `tools/eof_greenw.py`, `tools/eof_edgepair.py`, `tools/px.py`, `tools/eof_marm.py`,
`tools/unsure.py` and the extraction.

- Finding 1, (8118, 6225-6248): the notes overstated the edge-pair control (the clean shot has the box's own lines
  on 19 and 20 rows; no line is certainly the metal's on y 6236-6249). Notes only; confirmed from the tool's own
  output and corrected above. It read no break and no contact. Does not change a connection.
- Finding 2, (8116-8129, 7087-7100): a hole-sized green patch that the notes called "off the centre line". Notes
  only; corrected above with its four grounds for a pass-over. Does not change a connection.
- Finding 3, three small green hits on x 8118 not in the notes: edges. Added above. Does not change a connection.
- Found as drawn: all five pieces (the metal over the three diffusions with no ring, widening or hole; the step; no
  arm on the lower leg; the tie box; the slivers on x 8727, 4-5 px wide and red in chip 1's fringed shot; the arrival
  at the pad (8728,6088), north band 13 px like the south ring; the hop, one row; the line x 8466 on its pad, 8 px
  between body and centre against the pad's 13 px east ring; the corner bar, least red 97 in chip 2; the leg not
  reaching `cdp2`'s pad (8530,6955), open poly at y 6976-6984; the five lines' x; bit 7's metal with both edge lines
  on every row of y 5500-5560 in both chips).
- Not checked: breaks shorter than an edge bar; the controls north of piece 1 (y 4760-4900); the bit lines x 8857,
  9637, 10027, 10417 by view (text only; x 9247 viewed); bit 7 outside y 5440-5620; the stretch y 5542-5596.

No geometry changed after the round (the notes only), so no `sameconn` run is owed for it; run 2's own geometry
edits, made before the round and reviewed in it, were shown harmless by `tools/t.sh rde sameconn.py 7be21b1f` and
`.venv/bin/python tools/sameconn.py 7be21b1f`, both ending `connections identical`.

Round 1 (at f5bdaa19): no findings that change a connection.

## Not done

Nothing of this package is undrawn or uncertain. What the 2026-11-17 list had, and where it went:

- Rows D and E (the cells): traced by `cdp1` (R11's comparator; `notes/blocks/cdp1.md`).
- `db_b7`'s metal below its jog (9290,5070)-(9334,5111): drawn by `cdp1` (`M 9290,5070 y5111 x9334 y5720`) and `cdp2`
  (to the jumper contact at y 5794). The follower's stop at (9331,5516) was no end (run 2: no stretch dark across
  the width for more than 12 px in both metal shots from y 5111 to 5800; `tools/tl3_thin.py 9326 9344 5111 5800`).
- The s1 and s2 lines below row C and the five bus lines below `cdp2`: `cdp2`, `cdp3` and `cdp4` draw them, one net
  each with these (`db_b6`, `db_b5`, `db_b4`..`db_b0` are labelled in all four files).

For others, not this package: `cdp2` draws `db_b6`'s metal at x 8114 from y 7000 to 7395 (`trace/cdp2.txt`, piece
`ga`); its body is at x 8111-8125 (centre 8118) in both metal shots, so that piece is 3-4 px west of the metal
(geometry only; it overlaps this file's line).

## Corrections (coordinator, from the handoffs of 2026-12-23, evening)

- **The stretch y 5542-5596 is not a neck** (`cdp1` run 3): the metal's edge lines stand at the line's full width (x - 10 and
  x + 12 of x 8857 + 390 k) in both chips, and the bar at y 5556-5566 is the tie box of `ne`'s load beneath it, no gate.
  AMB-019 is resolved as reading 1, with the limit written there; the five `?M` are out of `trace/rde.txt`, and `trace/cdp1.txt`
  draws the stretch. The readings and the review's "about 80%" above are the state of 2026-11-17.
