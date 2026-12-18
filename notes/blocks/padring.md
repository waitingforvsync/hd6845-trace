# padring: the pad ring

Package `padring`: the four bands round the core (0-19838 x 0-2650; 0-19838 x 18550-21025; 0-2400 x 2150-18900;
17700-19838 x 2150-5900): the 40 bond pads and the metal from each to its driver or protection cell, the supply
rings, the protection cells of the top inputs, and whatever else in the bands is untraced. Geometry:
`trace/padring.txt`. Ports: `ports.d/padring.txt`. Coordinates are metal-shot pixels.

## Status

Two groups are drawn and reviewed (7 transistors in the package's files and `inprot`'s, no uncertain item):

- **Run 1, the top band's middle, x 5000-9800, y 0-2180**: the LPSTB and RES bond pads, each with its tab, the
  contact on a diffusion box and the diffused series strip to its protection cell; the two protection cells between
  the pads (one poly plate tied to VSS over two active areas, each a grounded-gate transistor from the pin's node to
  VSS); the thin metal from each node to its input buffer (`trace/pads_in_top.txt`); the VSS ring's part there.
- **Run 2 (2026-12-17 -0600), the bottom band's five input pins, x 12900-18750, y 18520-20230**: the CLK, R/W, E, RS
  and CS bond pads, each with its tab, box, contact and **diffused series strip** into the node of its protection
  cell; the **tie of each cell's poly plate to the cells' rail**; the wires from the R/W, E, RS and CS nodes to
  their input buffers (`trace/inrow.txt`), so `rw`, `e`, `rs`, `cs` are each one net from the bond pad to the
  buffer's gate (`clk` too, through `trace/clock.txt`'s uncertain items); the rail's east end, which is the foot of
  `dpad`'s VSS rail; and the wide metal south of the cells, which is the foot of `dpad`'s VCC band.
  **`trace/inprot.txt`'s cell was re-read and corrected** (section "The bottom cells"): it is the build of the top
  cells, one grounded-gate transistor from the node to the rail with the plate as its gate, not a field device with
  a buried-contact comb.

Everything else of the package is untouched: 31 pad squares (MA3's and the VSS pad's are drawn by `pads_out` and
`amrs`), the rest of the supply rings, the die edge's stripes, and the bands' other undrawn spots (Not done).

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

## The bottom band's input pins (run 2)

Views: `cache/scratch/padring/o_west.png` (0.56x), `o_east.png` (0.39x), `o_rwcell.png` (2x, clean and metal shot),
`b_arm_e.png`, `b_arms_rscs.png`, `b_railE.png`, `b_gap2.png`. Edges are the centres of edge lines from cuts with
`tools/t.sh padring padring_runs.py row|col ... [--shot metal1|acid1b]`. Two tools of this run:
`tools/padring_cls.py row|col ...` classes the clean shot along a cut (under the supply metals here it has
fringes, and poly under metal is salmon, diffusion under metal cream); `tools/padring_hole.py X,Y ...` is the
contact test (below).

### Pads, boxes and series strips

| Pin | Pad square | Tab | Metal over the box | Box (diffusion) | Contact |
|---|---|---|---|---|---|
| CLK | 13154.5-13674 x 19709-20229 | north, 13154.5-13327 x 19515-19709 | 13166-13227 x 19462-19520 | 13157-13243.5 x 19448.5-19536 | (13197,19490) |
| R/W | 14153.5-14674 x 19709.5-20229 | east, 14674-14869.5 x 19710.5-19882.5 | 14860-14921.5 x 19723.5-19783.5 | 14853-14937.5 x 19709.5-19795.5 | (14889,19751) |
| E | 16278-16798 x 19710-20228.5 | north, 16623.5-16797.5 x 19536-19710 | 16635-16698 x 19462-19540 | 16626-16714 x 19448.5-19535.5 | (16666,19491) |
| RS | 17212.5-17732 x 19709.5-20228 | east, 17732-17926.5 x 19709.5-19903 | 17920-18000.5 x 19722.5-19782.5 | 17931-18017 x 19708.5-19795 | (17969.5,19750) |
| CS | 18207-18730 x 19709-20230 | north, 18382-18555.5 x 19536.5-19709 | 18393-18456 x 19460-19540 | 18384-18471.5 x 19448.5-19537 | (18424,19490) |

Each box is a diffusion square with a heavy outline, cream with pits in the clean shot; the metal over it is smaller
than the box (two nested lines about 14 px apart), and the contact is a bright centre in a ring in both metal shots.

The strips are **diffusion**, 19 px between edge-line centres: chip 2's metal shot has blue 83-85 on a strip against
55-58 on the poly columns beside it, and chip 2's stripped shot red minus green 24-29 against 3 on field. Centre lines:

| Pin | Route from the box to the node |
|---|---|
| CLK | east along y 19492.5 to x 14417, north to y 19101.5, west into the node's east end (x 14264) |
| R/W | east along y 19752.5 to x 15110, south to y 19968.75, east to x 15348.75, north to y 19101.5, west into the node (x 15110) |
| E | north on x 16669 to y 19360, west to x 16130, north to y 19209, east to x 16303, north to y 19101, west into the node (x 15998) |
| RS | north on x 17974 to y 19514, west to x 17019, a diagonal north-west to (16955.5,19451) (`col 17000`: lines at y 19481.5 and 19509; `row 19460`: x 16951 and 16977.5), north to y 19100, west into the node (x 16888) |
| CS | east along y 19492 to x 18688, north to y 19275, west to x 18039, north to y 19101, west into the node (x 17562) |

**The strip and the node are one diffusion.** At the R/W cell `tools/t.sh padring px.py row 19100 15084 15136 3 all`
has no edge line across the mouth (x 15105-15135) in either metal shot or chip 2's stripped shot; the control row
19122 has the active area's edge at x 15108-15116 in all of them. The four copies the same: along y 19101 nothing
at the active area's east edge (x 14264, 15998, 16888, 17562), along y 19122 a dark line there
(`padring_runs.py row 19101|19122` across each).

### The bottom cells (`trace/inprot.txt`, re-read)

`inprot` drew its cell as a poly frame with a spine across the slots' mouths, the comb as buried contacts tying the
frame to the node, and a field device between rail and node (AMB-005), with the pad arriving in poly. Read again
at the R/W cell (`o_rwcell.png`; cuts below), it is the build of the top cells:

- **Slots and fingers.** `padring_cls.py row 19160 14650 15150`: ten cream slots (diffusion under the VCC band;
  x 14719-14735, 14759-14775, ... 15072-15090, pitch 39.5) between salmon poly fingers, the outer two being the
  left arm and the right arm. Down a slot (`col 14803`): cream y 19143-19173, the bottom bar's poly from y 19182, a
  dark line y 19197-19200 (the active area's edge under the poly), poly again to y 19212. Down a finger
  (`col 14823`): poly throughout.
- **No spine.** In the gap between the node's metal and the VCC band (y 19131-19140) chip 2's metal shot is plain
  ground at a slot's mouth (x 14803: 159-176/134/85-93) and poly on a finger (x 14823: 136-177/108-120/43-56). The
  dark bar the clean shot has there is the unprotected gap between the two metals, dotted at each slot's mouth. So
  each slot opens into the node's window (cream, x 14716-15105, y 19068-19128) and is not covered by poly.
- **One plate.** Band y 19026-19068 (x 14668-15126), left arm continuous y 19029-19218 (`col 14680`), bottom bar
  and right arm (salmon y 19141-19220 at x 15113-15130; it stops south of the strip's mouth). The active area's
  edges cross the plate as single dark lines at x 14692-14695, x 15111-15114 (`row 19160`) and y 19197-19202.
- **The plate is tied to the rail**, so it cannot also be tied to the node: a piece leaves the bottom bar at
  x 15035-15060 (salmon at `col 15048`, none at `col 15028`), a strip runs west under the cell along y 19242-19261
  and a column x 14513-14536 runs north (unbroken y 18945-19260, `col 14524`) to a contact under the rail at
  (14523,18969): bright centre in a ring in both metal shots and a green hole in the clean shot
  (`padring_hole.py 14522,18969`; `textmap.py 14480 18935 14545 19000 3`).

All five cells have the ten slots at the same offsets (`padring_cls.py row 19160` across each, CS's third slot at
`row 19150`) and the open mouth; offsets -846, 0, +888, +1778 (-1 in y), +2452 as `inprot` has them. The cell in
`trace/inprot.txt` was corrected in a commit of its own. **The ties differ from cell to cell** and are drawn in
`trace/padring.txt`:

| Cell | Piece from the bar (x) | Column (x) | Contact on the rail |
|---|---|---|---|
| CLK | 14165-14191 | 13733-13755 | (13740,18970) |
| R/W | 15035-15060 | 14513-14536 | (14523,18969) |
| E | 15901-15924 | 15424-15450 | (15434,18969) |
| RS | 16791-16824 | 16378-16405 | **none under the rail on the column** (`padring_hole.py 16388,18968`: none in any shot); the column passes under the rail, turns west as a row y 18914-18941 (`col 16330`, `row 18928`) and comes south at x 16265-16290 to the contact (16277,18969) (`textmap.py 16246 18905 16306 19000 3`: ring in both metal shots, the centre bright in chip 1 and dim in chip 2, green hole in the clean shot) |
| CS | 17463-17486 | 16987-17010 | (16996,18969) |

**The contact test and what it cannot do.** `padring_hole.py` reports a bright centre in a dark ring in each metal
shot and a green patch in the clean shot. Where a thin metal crosses a poly line the two metal shots give a
"centre" as well (the square between the metal's two edges and the poly's two edges, 16 x 13 px), with nothing in
the clean shot and no widening of the metal: (15304,18620), (15932,18620), (15932,18662), (15932,18709),
(17040,18840), (16952,18752), (16952,18840) are such crossings, not contacts. A contact here has all three: the
ring with its centre, the clean shot's hole, and a widened pad.

### Supplies

- **The rail is VSS, traced.** `inprot` took it to be VSS. Its east end is the foot of `dpad`'s VSS rail
  (`M 17690,6068:17765,18850`, joined to `dbus`'s VSS rail there): an L, metal without an edge line at the corner
  (`b_railE.png`; `follow.py 17500 18972 E` ends at x 17769; `row 18900 17640 17820`: metal x 17692-17772). Two
  lines cross the corner at y 18935 and y 18958 (`col 17727`): the edges of a poly row that passes under it
  (salmon in the clean shot, x 17590-17830; not read, no contact seen). West end x 13715, at the CLK tie's contact.
- **The wide metal y 19147-19427 is VCC**, if `dpad`'s band is: it is the foot of `dpad`'s VCC band
  (`M 17900,6000:18200,19150`), one metal along `col 18130` (y 19002-19425, but for the CS strip's two edges at
  y 19267 and 19285 under it) and along `row 19200` (x 17584-18206). East end x 18208. Along `row 19330` and
  `row 19400` (x 12900-18206) both metal shots have no pair of edge lines but those of the strips under it.
  It has no contact in the cells or on the strips. West of x 12900 it is not followed.

### Node wires to the input row

| Pin | Route | Evidence |
|---|---|---|
| R/W | the node's metal (y 19090-19114) west over the left arm to a contact (14609,19100); poly column x 14599-14623 north, under the rail with no contact (`padring_hole.py 14611,18968`: none), to a contact (14608,18860); metal north on x 14609 to `inrow`'s metal at y 18600 | `follow.py 14650 19102 W`, `14612 18700 N` (runs into (14675,18535)); `row 18900 14570 14650`, `col 14610 18840 18960` |
| E | an arm of the node's metal east along y 19047-19070, over the band's poly, to a contact (16124,19057) on a wide poly; poly x 16094-16140 north under the rail (no contact: `16115,18970`) to a contact (16124,18838); metal east along y 18829.5-18852 to x 17255 and north to `inrow`'s metal at y 18600 | `b_arm_e.png`; `textmap.py 16084 19034 16144 19078 2` (the contact is the east one of two bright patches: the clean shot's hole is at x 16118-16132); `follow.py 16500 18830 E` (ends (17253,18532)); `col 16105 18800 19090`, `row 18930 16050 16160` |
| RS | a piece north from the node's metal at x 16785-16809 and an arm east along y 19026-19048 to a contact (16948,19034); poly column x 16941.5-16964.5 north under the rail, under E's metal and under CS's metal (no contact at any) to a contact (16949,18708); metal west along y 18698.5-18721.5 to a contact (15300,18708); poly x 15292.5-15316 north, under `trunks`' metal y 18610-18628, as the gate poly of `inrow`'s RS buffer | `b_arms_rscs.png`; `follow.py 16800 19050 S`, `16400 18705 W|E`; `col 16949 18680 19070`, `col 15304 18520 18740` |
| CS | the node's metal west along y 19090-19114 over the left arm and north on x 17024-17050 to a contact (17036,19034); poly column x 17028.5-17052 north under the rail and E's metal to a contact (17037,18752); metal west along y 18741-18764 to a contact (15929,18751); poly x 15920.5-15944 north, under RS's metal and two metals of `trunks`, as the gate poly of `inrow`'s CS buffer | `follow.py 17036 19070 S`, `16400 18750 W|E`; `col 17036 18720 19070`, `col 15932 18520 18790` |
| CLK | not drawn here: `trace/clock.txt`'s six uncertain items (an arm y 19047-19070 from the node east to a contact, a wide poly north, a contact, metal to `inrow`). `padring_hole.py 14440,19051 14440,18858`: both contacts exist (clean shot's holes at (14455,19059) and (14455,18860)); `follow.py 14300 19051 E|W`: metal x 14168-14460. The node's metal also runs west (`trace/dpad.txt`, `M 12600,19093:13880,19115`). | |

**E's arm and the node's metal are one metal.** They touch along x 15921-15988: the only line between them is 4 px
(y 19066-19070, `col 15945 19020 19130`), where the metal steps off the band's south edge; `follow.py` turns south
out of the arm at x 15936 and at x 15980. CLK's arm is the same shape.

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

### Run 2

Extraction `tools/t.sh padring netlist.py` (with `inprot`, `inrow` and `clock` required): 0 errors, 0 warnings;
the whole trace 2535 nets (2539 before: `rw_p`, `e_p`, `rs_p`, `cs_p` are now other names of `rw`, `e`, `rs`, `cs`,
by `@alias`), 5354 transistors as before.

- `rw`, `e`, `rs`, `cs`: bond pad, tab, contact, box, series strip, the cell's node, the node's wire and the gate
  of the pin's buffer in `inrow`. One net each (the strip is a diffused resistor on the chip: about 2,000 px long
  for R/W, 1,600 for E, 2,300 for RS, 1,900 for CS, 1,650 for CLK, all 19 wide).
- `clk`: pad to node here; node to the buffer through `clock`'s uncertain items.
- The five cells (`inprot`'s, corrected): t(13858,19100) `clk`, t(14704,19100) `rw`, t(15592,19100) `e`,
  t(16482,19098) `rs`, t(17156,19100) `cs`: each gate `vss` (the plate, through its tie), pin <-> `vss`,
  `kind=clamp`: off in normal operation. Before the correction each was a `kind=field` device with its gate on the
  pin's node. The part that conducts from node to rail is the band: 417 wide, 41 long.

**No merged gate equation changes.** Connections that change in merged files: the gate of each of the five
protection devices moves from the pin's node to `vss` and its kind from field to clamp; four pairs of names
become one net each.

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

Run 2 (`ports.d/padring.txt`, 19 lines): the five strips' ends in `inprot`'s nodes (D, x 14261, 15107, 15995, 16885,
17559 at y 19101); the four node wires' ends in `inrow` (`rw` M (14609,18600), `e` M (17255,18600), `rs` P
(15304,18540), `cs` P (15932,18540)); the five ties where they leave `inprot`'s bottom bars (P, y 19215); the
rail's east end and its corner at `dpad`'s VSS rail; the VCC band at `dpad`'s band, its west end (x 12900, not
followed) and its leg south at x 12900-12937. `tools/openports.py --prefix padring`: no open end.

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

Run 2:

7. **A thin line inside each tie's corner** (R/W: along y 19222 from x 14527, and `inprot`'s "second strip, dead end
   at x 15012"; CLK: x 13757, y 19230), 8-12 px inside the tie's poly: at x 14803 there is no separate line in either
   metal shot. Read as the tie's own margin, not a feature; it would join nothing either way.
8. **E's arm against the node's metal** (above): one metal is drawn. If they were two, the E pin's node would not
   reach its buffer at all.
9. **The RS tie's contact (16277,18969)**: its centre is bright in chip 1's metal shot and dim in chip 2's, the ring
   and the clean shot's hole are there in both. Drawn as a contact; without it the RS cell's plate would float,
   alone of the five.
10. **The VCC band's identity** rests on `dpad`'s (its band is identified by the loads contacted to it). The band
    makes no contact in the cells or on the strips, so nothing drawn here depends on it. It does make three contacts
    west of the CLK cell, at (13586,19188), (13630,19187), (13672,19187), on a diffusion that is not drawn (Not done
    2; review round 3).
11. **Dark dots at the slots' mouths in the clean shot** (y 19131-19140, one per slot): the unprotected gap between
    the node's metal and the band, on diffusion. Not contacts (no ring or centre in the metal shots, which have no
    metal there).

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

### Rounds 2 and 3: full review of run 2's group, in two halves (2026-12-17 21:12 -0600)

One full review by two fresh reviewers (Claude Fable 5.2) of commit 590e86e5: round 2 the west half (x 12900-15400:
the cell master, the CLK copy, the CLK and R/W pads, strips and ties, R/W's node wire, the band), round 3 the east
half (x 15400-18750: the E, RS and CS copies, pads, strips, ties and node wires, the rail's corner, the band's join
to `dpad`'s). Told to suspect: the slots' mouths and the comb as buried contacts, the plate as one poly, the active
area under the bottom bar; every tie contact and each piece's join to its bar; the strips' layer and the mouths;
the RS tie (no contact on its column, the row north of the rail, the contact (16277,18969)); E's arm against the
node's metal; every crossing claimed to have no contact and every end contact; the gate polys; the rail's corner and
the band's join. Checked at 4-5x in two to four shots with `px.py`, `textmap.py`, `padring_cls.py`, `opendiff.py`,
the extraction and overlays of all four copies (27 and 31 images, `cache/scratch/padring/review-2/`, `review-3/`).

Both reported no finding that changes a connection. Findings:

1. (both) `ports.d/padring.txt`: the two ports with y 19101.5 were refused by `tools/ports.py` ("bad coordinate").
   Confirmed, fixed (y 19101). Not geometry.
2. (round 2) The band does make contacts in the region: three, west of the CLK cell, on an undrawn diffusion;
   Ambiguity 10 said it made none. Confirmed (`padring_hole.py 13586,19188 13630,19187 13672,19187`). Nothing drawn
   changes; Ambiguity 10 and Not done 2 corrected.
3. (round 2) The band's metal turns south at x <= 12937 (bright to y 19700). Confirmed (`col 12915 19380 19760`,
   `row 19600 12880 13000`: metal's edge at x 12937). Not drawn, at the claim's west edge: a port and Not done 5.
4. (both) Undrawn diffusion rectangles at y 18570-18790 (x 15349-16409), under RS's and CS's metals with no contact:
   `inrow`'s region, in no file. Not done 4 and the handoff.
5. (round 3) The E copy's fingers measure 3-4 px east of the drawn ones, RS's 2-3 px. Refuted as a fault of the
   copies: along y 19160 the slots of E and RS, less their offsets, fall on the master's within 2 px
   (`padring_cls.py row 19160` across each); the fingers are drawn to edge-line centres, about 2 px outside the
   salmon. No change.
6. (round 2) A blemish on the R/W strip under the band at (15348,19222), chip 1 only. Not a contact. No change.

Found correct: the ten open slots and nine poly fingers of all five cells (chip 2's blue 76-86 at the mouths
against 55-67 on the fingers), the plate one poly, the active edges; all five tie contacts and the RS tie's route;
the strips diffusion throughout with open mouths and nothing crossing; all end contacts and all crossings; E's
arm one metal with the node's (minimum red 87 on the line against 66 at a free edge); the gate polys into `inrow`;
the rail unbroken and its corner one metal; the band one metal, joined to `dpad`'s band. Not checkable: the centre
of contact (16277,18969) in chip 2 (ring and widened pad there, centre dim; chip 1 certain: Ambiguity 9); pad edges
under the bond balls; the supplies' identity beyond the region; at the slots' mouths the clean shot is a dark bar,
so "open" rests on the other three shots.

No geometry changed after the review (the ports file and the notes only):
`tools/t.sh padring sameconn.py 590e86e5`: `connections identical`.
`.venv/bin/python tools/sameconn.py 590e86e5`: `connections identical`.

Round 3: no findings that change a connection.

## Not done

The two groups drawn (top band's middle; bottom band's input pins) leave these in their regions:

1. **CLK's node wire** is `trace/clock.txt`'s, still six uncertain items (`?M 14200,19040:14452,19062`, `?M
   14200,19040:14225,19100`, `?C 14440,19051`, `?P 14412,18845:14452,19065`, `?C 14440,18858`, `?M
   14438,18600:14462,18872`). Both contacts pass the test here (holes at (14455,19059), (14455,18860)) and the
   metal runs x 14168-14460 along y 19059: they can be redrawn to measure and made firm.
2. **West of the CLK cell, under the VCC band**: a diffusion x 13570-13697 that runs north past y 19000, with three
   contacts to the band at (13586,19188), (13630,19187), (13672,19187) (`padring_hole.py`: ring and centre in chip
   1's metal shot for all three), and a thin line round it from (13560,18800) to y 19230. Not read. The CLK tie's
   column is 20 px clear of it.
3. **The poly row under the rail's corner** (y 18940-18958, x 17590-17830) and the two metals of `trunks` that
   cross the RS and CS gate polys (y 18610-18628, y 18650-18672): theirs, not followed here.
4. **Four diffusion rectangles with tabs, contacts and tap metals in no trace file**, x 15349-15479, 15522-15653,
   16001-16131, 16279-16409, y 18570-18790 (`inrow`'s region; it draws only the R/W group's pair). RS's and CS's
   metals cross them with no contact (review round 3).
5. The VCC band west of x 12900 and its leg south at x 12900-12937 (bright metal to y 19760 at x 12915; a port); the outer ring metal y 20350-20650 south of the pads; the alignment mark near
   (18900,20150); the die edge's stripes.
6. In the top group: the two buffer rails of `pads_in_top` ("extent approximate").

The package's other parts, none looked at yet:

1. **The other pad squares**: 31 of 40 (drawn: MA3's by `pads_out`, the VSS pad by `amrs`, LPSTB, RES, CLK, R/W, E,
   RS, CS here), each with the metal to its driver (`pads_out`, `dpad`). Pad centres: `notes/pads.md`. The squares
   are 519 px; the ball hides part of each in both chips, in different places: read each edge in the chip that
   shows it.
2. **The supply rings**: the VSS ring west of x 5000 and east of x 9800; the VCC ring and the VCC pad; the bands
   over the cell row by the CUDISP pad (the block's Ambiguity 260 of `eof`).
3. **The die edge's stripes** (y 100-280 along the top; presumably all round): not read.
4. Spots named by the master list's row: one transistor each of `cap18`'s build at (1951,14784) and (14272,18642);
   the VSS plane's band east of x 17200, y 6634-6710.
5. A group to take next: the bottom band's data pads east of x 17700 with the VCC band's foot and the D7-D0 pad
   squares (`dpad` draws the drivers), or the top band west of x 5000 (the MA0, MA1, MA2 pads and the ring).
