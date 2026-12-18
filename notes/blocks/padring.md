# padring: the pad ring

Package `padring`: the four bands round the core (0-19838 x 0-2650; 0-19838 x 18550-21025; 0-2400 x 2150-18900;
17700-19838 x 2150-5900): the 40 bond pads and the metal from each to its driver or protection cell, the supply
rings, the protection cells of the top inputs, and whatever else in the bands is untraced. Geometry:
`trace/padring.txt`. Ports: `ports.d/padring.txt`. Coordinates are metal-shot pixels.

## Status

Run 1 (Matt Godbolt's session, Claude Fable 5.2; 2026-12-17, begun 19:43 -0600). **One group, drawn and reviewed:
the top band's middle, x 5000-9800, y 0-2180** (2 transistors, no new net, no uncertain item):

- the **LPSTB and RES bond pads**, each with its tab, the contact on a diffusion box and the **diffused series strip**
  from the box to its protection cell;
- the **two protection cells** between the pads (6380-6912 x 829-1293): one poly plate, tied to VSS, over two
  active areas. Each cell extracts as one grounded-gate transistor from the pin's node to VSS (`kind=clamp`, off in
  normal operation); the node's diffusion is a comb of ten fingers between poly fingers of the plate;
- the thin metal from each node to its input buffer's contact (`trace/pads_in_top.txt`), so `lpstb` and `res` are each
  one net from the bond pad to the buffer's gate;
- the part of the **VSS ring** along the top edge between x 5000 and x 9800, with the cells' two rail strips; it
  meets the VSS pad's metal (`trace/amrs.txt`).

Everything else of the package is untouched: the other 36 pad squares (MA3's and the VSS pad's are drawn by `pads_out`
and `amrs`), the rest of the supply rings, the die edge's stripes, and the bands' other undrawn spots (Not done).

## Inventory

Top band's middle (views `cache/scratch/padring/s_top_mid.png` 0.27x, `s_mid_clean.png` 0.48x; every edge below is the
centre of an edge line from a cut with `tools/t.sh padring padring_runs.py row|col ...`, which prints the dark
stretches along a cut and the mean colour of each stretch between them in three shots):

| What | Where | How read |
|---|---|---|
| VSS ring | y 280-691, x 5000-9800 (runs on both ways) | `col 7500 100 780`, `col 5440 380 760`, `col 9000 250 720`; unbroken along `row 400` and `row 620` (x 5000-9800: no stretch of bare ground, only pits of 6-18 px) |
| LPSTB pad | square 5627-6146 x 840-1361; tab 5930-6124 x 1361-1512; its end over the box 6045-6113 x 1500-1585 | chip 1's metal shot (the ball's smear hides the tab in chip 2): `row 845`, `row 1335`, `col 5650`, `col 6132`, `row 1450`, `col 5960`, each `--shot metal1` |
| LPSTB box and contact | diffusion box 6039-6125 x 1509-1598; contact (6080,1553) | `row 1585 6020 6140 --shot acid1b`, `col 6108`; ring and bright centre 28 px in chip 1's metal shot, pits in both stripped shots (`s_lbox.png`, `o_boxes.png`) |
| LPSTB series strip | 19 px between edge lines: from the box south on x 6085 to y 1946, east to x 6323, north to y 1381.5, east to x 6539.5, north into the left node's foot (y 1272) | `row 1700 5990 6330`, `col 6170 1880 2010`, `row 1700 6290 6360`, `col 6400 1330 1420`, `row 1283 6440 6860`, `col 6540 840 1420` (green in the clean shot where open: 118/139/90) |
| RES pad | square 7165-7684 x 840-1360; tab 7684-7836 x 1165-1360; its end over the box 7836-7910 x 1280-1348 | `--shot metal1`: `row 1100`, `row 900`, `col 7300`, `col 7190`, `col 7815`, `row 1220`, `row 1340` (`s_rpad.png`) |
| RES box and contact | box 7840-7926 x 1271-1358; contact (7879,1314) | `row 1292 7820 7945 --shot acid1b`, `col 7850`, `row 1313`, `col 7880` (`s_rbox.png`, `o_boxes.png`) |
| RES series strip | from the box south on x 7882.5 to y 1554.5, west to x 6972, north to y 1381.5, west (under the right rail strip) to x 6755.5, north into the right node's foot | `row 1420 7820 7930`, `col 7400 1480 1600`, `row 1450 6935 7010`, `col 6930 1340 1410`, `row 1283` |
| Protection cells | poly plate 6467-6829 x 829-1293; active areas 6383-6638 and 6658-6912 x 857-1272 | below |
| Rail strips | left 6380-6432, from the ring to y 1263; right 6856-6909, from the ring to y 1473 | `row 780 6340 6470`, `row 780 6820 6950`, `col 6405 400 880`, `col 6884 840 1480 --thr 130` |
| Plate's tie | poly 24 wide from the plate's bottom bar south on x 6648 to y 1640, east to x 6886, north to a pad under the contact (6882,1446) of the right rail strip | `col 6648 1286 1600`, `row 1640 6630 6905`, `col 6882 1400 1670 --thr 125`, `row 1446 6840 6920` |
| Node metals | left: strip 6511-6559 x 885-1266, widened to x 6590 from y 1154, thin metal x 6578.5 south to y 1577, east to x 7380, south to the contact (7381,1684); right: 6727-6775 x 888-1268, widened west to x 6697, thin metal x 6708.5 south to y 1512.5, east to x 7879, south to (7879,1684) | `tools/t.sh padring follow.py 6580 1400 S`, `... 6708 1400 S`; `row 1400 6555 6730`, `col 7000 1480 1600`, `row 1630 7350 7410`, `row 1600 7850 7910` |

### The protection cells

Two cells, mirror images about x 6647.75 in poly and diffusion (the metal and contact layer sits about 4 px west of
that: the node contacts are at x 6535 and 6751.5, the rail contacts at x 6405 and 6881.5). Left serves LPSTB, right
RES. Calibration at the place: open diffusion is green in the clean shot (118/157/87 at (6448,1000)), protected
diffusion cream (195/180/135), protected poly salmon (245/180/125), open poly red-brown; in both metal shots poly
is orange (blue 55-60 in chip 2) and diffusion and field plain (blue 80-89).

- **One poly plate over both cells.** `row 843 6440 6860`: poly unbroken from x 6471 to 6825 (the top arm, over
  field); `col 6648 800 1320`: poly unbroken from y 833 down the centre and on south (the tie). The plate has a
  window over each node (left x 6510-6569, right x 6726-6786, from y 877 down, open at the bottom), a foot tab under
  each outer arm (to y 1293) and a bottom bar y 1272-1293 from x 6567 to x 6728, under both thin metals (`row 1283`:
  salmon in the clean shot under both).
- **Two active areas, 20 px apart under the plate.** Their edges cross the poly as dark lines: `col 6488` (the left
  arm), `col 6590`, `col 6627`: lines at y 853-861 and y 1268-1276, the same y as the top and bottom edges of the
  open VSS diffusion (`col 6448`); `row 868 6440 6860`: lines at x 6634-6641 and x 6656-6662 across the plate;
  `col 6648`: no line at all between y 833 and y 1320 (field under the plate's centre). So the active area runs on
  under the outer arm: **thin oxide, not a field device**.
- **VSS side**: diffusion from x 6383 to the arm's edge at x 6467 (left; 6829-6912 right), nine contacts to the rail
  strip at a pitch of 43.4 (`col 6410 840 1290 --thr 130`, `col 6884 ...`). The rail strip hangs from the ring
  (`col 6405 400 880`: metal unbroken from y 422 to y 852).
- **Node**: diffusion in the window, eight contacts to the node metal (`col 6540 840 1420 --thr 120`,
  `col 6752 860 1290 --thr 120`), and **ten fingers** that reach 46 px east (left cell; west in the right cell)
  into slots of the plate, at a pitch of 39.4 (`col 6590 800 1320`, `col 6703 860 1160`; the last three lie under
  the widened node metal: `tools/t.sh padring px.py col 6582 1140 1276 3` and `col 6712 1150 1275 3`, cream in the
  slots and salmon on the poly fingers between them). The slots are open to the node: under the metal the clean
  shot is one cream from the node into the slot with no line between (`px.py row 1203 6500 6640 3`), while it does
  show the slots' long edges there. In the open part the line at the slots' node end is the node metal's own edge
  line in the metal shots and the bar at the edge of the protected margin in the clean shot (guide, trap 2).
  The slots are not poly in any shot (`px.py pt 6590,966,1 6590,1005,1 6703,966,1 ... metal,metal1,acid,acid1,acid1b`:
  blue 83-89 in chip 2's metal shot against 57 on the plate, 112-117 against 52-64 in chip 1's fringed shot).
- The series strip enters the node's foot (x 6530-6549 left, 6746-6765 right), where the window is open.
- **The plate is tied to VSS**: its poly leaves the bottom bar at x 6636-6660, runs south under the left node's
  metal (salmon in the clean shot, solid orange in chip 2's stripped shot: no contact), east along y 1640 and north
  on x 6874-6898 under both node metals (the same) to an end pad under the end of the right rail strip, with a contact
  at (6882,1446): a ring with a bright centre in both metal shots and a green hole in the clean shot
  (`tools/t.sh padring textmap.py 6846 1255 6920 1480 3 --acid`). The poly's north end is at y about 1427; the RES
  strip passes under the same metal 37 px further north (y 1372-1391), so the poly does not cross it.

## Logic

Traced (extraction: `tools/t.sh padring netlist.py`, 3 nets, 2 transistors, 0 errors, 0 warnings):

- `lpstb`: bond pad, tab, contact, box, series strip, left node, node metal, `pads_in_top`'s contact (7381,1684)
  and the buffer's input gate. One net (the netlist has no resistors: the strip is a diffused resistor between
  pad and node on the chip, about 1,400 px long and 19 px wide).
- `res`: the same through the right cell to (7879,1684); its strip is about 1,600 px long.
- t(6604,1065): gate `vss` (the plate), `lpstb` <-> `vss`; t(6692,1065): gate `vss`, `res` <-> `vss`. Both
  `kind=clamp`: gate and source on VSS, drain the pin's node, off in normal operation. As drawn each is one
  transistor whose channel is all of the plate that lies on the active area (the outer arm between the VSS diffusion
  and the node, and the top, the inner band and the fingers round the node); the extracted W/L (1087/37) is the
  mean of the two diffusion boundaries and means little. The part that conducts from node to VSS is the outer arm:
  about 415 wide, 43 long.

Believed, not traced: the comb is there to lengthen the edge between the node's diffusion and the grounded gate (a
gated diode that breaks down early); nothing in the netlist depends on it.

No merged gate equation changes: no net is added, and `lpstb` and `res` gain a drain each.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `lpstb` | M | (7380,1655) | out | the pin's node on its thin metal; ends on `pads_in_top`'s metal `M 7381,1640 y1697` |
| `res` | M | (7879,1655) | out | the same for RES, on the copy 498 px east |
| `vss` | M | (5000, 280-691) | - | the ring runs on west |
| `vss` | M | (9800, 280-691) | - | the ring runs on east |
| `vss` | M | (8771-9138, 691) | - | the VSS pad's north arm (`trace/amrs.txt`) |
| `vss` | M | (9383-9800, 691) | - | the metal east of the VSS pad's cut-outs (`trace/amrs.txt`) |
| `vss` | M | (5402-5480, 691) | - | the VSS strap of the MA0 driver (`trace/pads_out.txt:124`, metal 5397-5480 x 623-1648) |
| `vss` | M | (8344-8550, 691) | - | the metal west of the VSS pad (`trace/amrs.txt`, `M 8344,690:8550,1525`) |

`tools/ports.py --prefix padring`: 3 meetings (all with `amr`'s port (9472,690), same name); the others have no
partner (`pads_in_top` and `pads_out` have no ports file; the ring's west end). Every `vss` line is a place where
the ring's metal overlaps a metal another file draws: the full extraction joins them there.

## Ambiguities

1. **What lies under the plate's poly fingers** (x 6569-6615 and 6680-6726): thin oxide (the active area's edges
   cross the plate at y 857 and y 1272 at x 6590, so the fingers lie inside the active rectangle) is drawn. Either
   way each finger has the node on both sides and no other diffusion beyond it, so no further transistor follows.
2. **The slots as buried contacts** (the reading `inprot` took for its comb: AMB-005) would tie the plate to the node;
   here the plate is tied to VSS by a drawn poly and a contact, so that reading would short each pin to ground. Set
   aside: the slots are open to the node and are not covered by poly in any shot (above).
3. **A dim patch on the right rail strip at (6883,1296)**, about 12 x 10 px, in both metal shots, with no ring; the
   clean shot has the grey-green of field under the middle of a wide metal there (trap 1). Read as a pit in the
   metal, not a contact. Nothing lies under it.
4. **Chip 2's metal shot has dark stretches on the right node's metal** along y 1512 at x 7349-7359, 7441-7460 and
   7574-7590; chip 1's metal shot is bright metal across each and the clean shot has unbroken protected field
   (`px.py row 1512 7436 7466 3 metal,metal1,acid1b` and the like): blemishes of chip 2.
5. **The ring's north edge.** Drawn from y 280: a dark line crosses the metal at y 272-277 and the die edge's
   stripes (y 100-270) follow; whether the ring's metal runs on over them, and what they are, is not read. A second
   line along y 532-540 crosses the ring's metal in the metal shots with nothing to it in the clean shot.
6. **The RES tab's metal crosses the box's west edge** (a dark line 6 px wide across the metal at x 7836-7841,
   `row 1313 7820 7940`): read as the box's edge under one metal (protected colours on both sides in the clean
   shot), not a gap between the tab and a separate piece over the box.

## Review

**Round 1, full review, 2026-12-17 20:16 -0600** (one fresh reviewer, Claude Fable 5.2; commit 3b3b66b6; images
`cache/scratch/padring/review-1/`, 18 used). Covered: the whole group x 5000-9800, y 280-2180. Told to suspect:
which pad serves which cell and which node metal goes to which buffer; the comb's slots (node diffusion, buried
contacts or poly); the plate as one poly and its tie contact (6882,1446); whether the tie's north leg reaches the RES
strip; the RES strip under the right rail strip and by the tie's column; the LPSTB pad's edges (chip 1 only) and the
line across the RES tab; the dim patch (6883,1296); chip 2's dark stretches on the right node's metal; the
follower's dismissed contact candidates; anything left out, and the line under the ring.

Checked at 4x or more in two or more shots, with cuts and colour profiles, and found as traced: the slots are node
diffusion (clean shot, row 1204: one cream from the window into the slot on both sides, no outline at the mouth;
poly-end lines at x 6566-6571 on the finger rows only); one plate over two active areas (poly unbroken on x 6648
from y 833 to 1300; the active edges cross x 6625, 6670 and both outer arms, not x 6648); the tie contact (ring and
bright centre in both metal shots, hole in both of chip 1's stripped shots, pits in chip 2's); the tie's poly
unbroken in three shots and ending at y about 1427, field between it and the RES strip's edge at y 1391; the RES
strip unbroken under the right rail strip with no ring (a mark at (6878,1381) in chip 2 is not in chip 1); no
contact at (6648,1577), (6886,1577), (6886,1512), (6972,1512), (7877,1550), (6994,1512), (7701,1514), (7756,1512);
LPSTB's strip into the left foot and RES's into the right, no poly across any segment of either; both node metals
to their buffer contacts with no branch in either chip, and no metal north of the corner (7879,1502); both boxes,
tabs and contacts; the patch (6883,1296) a pit; the ring unbroken and joined to both rail strips and to `amrs`'s
metal, nothing but metal reaching it from the south; in the full extraction `lpstb` and `res` each reach one clamp
and one buffer gate.

Could not check: the die edge's metal north of y 280; the pad squares under the bond balls (the LPSTB pad's join to
its tab rests on the clean shot's footprint and chip 1's metal shot); the ground under the ring along its whole
length (medians only; chip 1's metal shot is dark at x 5000-5330, y 300-500, so that stretch is chip 2's alone).

One finding, **geometry only** (no net, transistor or equation changes; no drawn item changes):

1. The ports file and table left out two places where metal hangs from the ring: x 5402-5482 (a VSS strap) and
   x 8339-8549 (`amrs`'s `M 8344,690:8550,1525`). **Confirmed** (`padring_runs.py row 708 5350 5540`: metal
   5402-5483; `row 708 8300 8600`: metal 8339-8550; `col 5442 660 1100`: metal unbroken from the ring to y 836). Both
   are drawn by other files, which the ring's rectangle overlaps (the strap is `trace/pads_out.txt:124`, metal
   5397-5480 x 623-1648), so the full extraction already joined them. Fixed: two `vss` lines added to
   `ports.d/padring.txt` and the table. The trace file is unchanged since the reviewed commit:
   `tools/t.sh padring sameconn.py 3b3b66b6`: `connections identical`
   `.venv/bin/python tools/sameconn.py 3b3b66b6`: `connections identical`

Round 1: no findings that change a connection.

## Not done

Nothing of the group x 5000-9800, y 280-2180 is left undrawn except the die edge's stripes (below) and the two
buffer rails of `pads_in_top` ("extent approximate": `M 6950,1834:8050,1886`, `M 6300,2004:7945,2052`).
`tools/undrawn.py 5000 0 9800 2180 --cell 400 --layers DPM` (every file loaded): what it still shows there is
field (x 7930-8344 between RES's box and the VSS pad's block; round the LPSTB strip's loop) and the die edge.

The package's other parts, none looked at yet (`tools/undrawn.py 0 0 19838 2650 --cell 500 --layers DPM` shows the
top band 62% undrawn):

1. **The other pad squares**: 36 of 40 (drawn: MA3's by `pads_out`, the VSS pad by `amrs`, LPSTB and RES here), each
   with the metal to its driver (`pads_out`, `dpad`) or protection cell (`inprot`: "the pad-side strips ... are not
   drawn"). Pad centres: `notes/pads.md`. The squares are 519 px; the ball hides part of each in both chips, in
   different places: read each edge in the chip that shows it.
2. **The supply rings**: the VSS ring west of x 5000 and east of x 9800; the VCC ring; the bands over the cell row
   by the CUDISP pad (the block's Ambiguity 260 of `eof`).
3. **The die edge's stripes** (y 100-280 along the top; presumably all round): not read.
4. Spots named by the master list's row: one transistor each of `cap18`'s build at (1951,14784) and (14272,18642);
   the VSS plane's band east of x 17200, y 6634-6710.
5. A group to take next: the top band west of x 5000 (the MA0, MA1, MA2 pads and the ring) or the bottom band's
   input pads with `inprot`'s pad-side strips.
