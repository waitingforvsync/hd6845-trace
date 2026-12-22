# padring: the pad ring

Package `padring`: the four bands round the core (0-19838 x 0-2650; 0-19838 x 18550-21025; 0-2400 x 2150-18900;
17700-19838 x 2150-5900): the 40 bond pads and the metal from each to its driver or protection cell, the supply
rings, the protection cells of the top inputs, and whatever else in the bands is untraced. Geometry:
`trace/padring.txt`. Ports: `ports.d/padring.txt`. Coordinates are metal-shot pixels.

## Status

Drawn through run 7 (2026-12-19 UTC): 9 transistors in the package's files and `inprot`'s, no uncertain item.

- **All 40 bond pads** (here 29; MA3 by `pads_out`, VSS by `amrs`, VCC by `bc2`, D0-D7 by `dpad`), each output pad with
  its neck or tab onto its driver's pad metal; the LPSTB, RES, CLK, R/W, E, RS and CS pads with their boxes, diffused
  series strips, protection cells (the top two here; the bottom five are `inprot`'s, re-read) and node wires to the
  input buffers (runs 1-3; **CLK's node wire since run 7**, firm, in place of six uncertain items of `clock`).
- **The VSS ring, closed**: one drawn metal right round the die (top y 280-691; west side x 280-618, x 484 south of
  y 17327; bottom y 20381-20711, north edge y 20506 west of x 3381; east side x 19180-19528, west edge x 19315 north of
  y 3352), with the VSS pad's metal and every ground strip of the 27 output drivers on it.
- **The VCC inner band, all of it**: from the VCC pad west along the bottom, up the west side and along the top to the
  MA0 driver, and from there by a strip to the supply rail of the RES and LPSTB buffers; from the pad east and up the
  east side, round the corner (18205,2142) and back west along the top through the RA2, RA1, RA0, HSYNC and VSYNC
  pre-drivers, where it ends (x 10572). It is a horseshoe, not a ring: the VSS pad's metal lies between its two ends.
- The two supply bands at the core's foot west of x 4640 (run 4); the VSS band y 6630-6716 between `rdp1`'s plane and
  `dpad`'s rail (run 6); **two 45 degree supply metals west of the input row** (run 7): `busb`'s VCC band into
  `inrow`'s VCC band, `clock`'s VSS rail into `inrow`'s VSS rail.
- **Two capacitors** of `cap18`'s build: on `bl0_w14308` at (1964,14786) (run 3) and on `clk_n` at (14285,18645)
  (run 6), the second standing on a large VCC diffusion (x 13572-14240, y 18623-18819, with a leg x 13572-13700 south
  to three contacts under the VCC band).
- **Four plain diffusion rectangles** on `rs_b`, `rs_c`, `cs_b`, `cs_c` (x 15349-16410, y 18581-18796; run 7), each
  tapped from its bar in `inrow`'s group by a short metal: the RS and CS copies of `inrow`'s two on `rw_b`, `rw_c`.

By drawn metal alone (`tools/amr_supply.py --list vss|vcc`): `vss` 33 pieces, the largest holding 311 of the labels;
`vcc` 30, the largest 235. Left: the die edge's stripes, the alignment marks, and spots (Not done).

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
| CLK | since run 7 (piece `clkw`, below): an arm of the node's metal east along y 19047.5-19070.5, over the band's poly, to a contact (14455,19059) on a wide poly; poly x 14426-14471 north under the rail (no contact) to a contact (14455,18860); metal x 14447-14469 north to `inrow`'s metal at y 18600. Until then six uncertain items of `trace/clock.txt`, about 15 px west of the features. The node's metal also runs west (`trace/dpad.txt`, `M 12600,19093:13880,19115`). | the piece's write-up |

**E's arm and the node's metal are one metal.** They touch along x 15921-15988: the only line between them is 4 px
(y 19066-19070, `col 15945 19020 19130`), where the metal steps off the band's south edge; `follow.py` turns south
out of the arm at x 15936 and at x 15980. CLK's arm is the same shape.

## The top band's west and the west band (run 3)

Region x 0-5000, y 0-2650 and x 0-2400, y 2650-18900 (2026-12-17 21:35 -0600); the other eleven output pads, in
the bottom band west of x 8200, the top band east of x 9800 and the east band down to y 5900, are in "The other eleven
pads" below (21:44 -0600). Views: `cache/scratch/padring/t3_top_metal.png`,
`t3_top_clean.png` (0.27x), `t3_corner.png`, `t3_corner_sq.png`, `t3_ma1.png`, `t3_ma0.png`, `t3_ma2.png`, `t3_ma11.png`,
`t3_west_a.png`, `t3_west_b.png` and their clean-shot twins `t3_west_ac.png`, `t3_west_bc.png` (0.15x), `t3_cap.png`,
`t3_cap_e.png`; overlays `o3_top.png`, `o3_wa.png`, `o3_wb.png`, `o3_n6.png`, `o3_n10.png`, `o3_cap.png`. Edges are the
centres of edge lines from `tools/t.sh padring padring_runs.py row|col ... [--shot metal1]`; the pad squares from
`tools/t.sh padring padring_pad.py X0 Y0 X1 Y1`, a tool of this run: two cuts across each edge of a square, 45 px inside
its corners (where the ball does not reach in most pads), in both metal shots, each dark stretch with the red outside
and inside it.

What the two bands hold, from outside in: the die edge's stripes (not read), the **VSS ring**, a pocket of bare ground
with the bond pads and the output drivers (`trace/pads_out.txt`) in it, and the **VCC inner band**. Nothing else lies
in the pocket (the clean shot at 0.15x and 0.27x: pads, drivers, the nested L of an alignment mark at 745-930 x 808-995,
a blank pad site at y 12720-13380); nothing with an edge line lies under the ring or the band between the drivers.

### Supplies

| What | Where | How read |
|---|---|---|
| VSS ring, top | y 280-691, from the corner to x 5000 (run 1's piece goes on) | `col 1500 0 760`, `col 3000 0 760`, `col 4800 0 760`: metal from the line y 274-279 to the line y 688-697 |
| VSS ring, west | x 280-618 from the corner to y 17327; x 280-484 from there to y 18900 and on | `row 1300 0 800`, `row 2300`, `row 3000 240 700` and every 2,000 px to `row 17000`: lines at x 271-279 and x 614-627; `row 17500`, `row 18800`: x 481-490; the step `col 560 17200 17420`, `col 520 17200 17400`: line y 17325-17329 |
| Its corner | one metal round (617,691) | `t3_corner.png`, chip 2 only: chip 1's photo lacks x < 1300, y < 900 |
| VCC band, corner | a square x 1592-2370 from y 1124, with a notch of bare ground x 1894-2067 south of y 1426 | `row 1300 1500 2500`, `col 1750 1000 1560`, `col 2150 1000 2100`, `row 1200 2330 2410`, `row 1640 2330 2420`, `row 1500 1850 2120`, `row 1440`, `col 1980 1350 1500`, `col 1920`, `col 2040` |
| VCC band, top | y 1665-1969 from x 2067 east | `col 2420 1600 2010`, `col 2700 1300 2260`, `col 4250 1300 2260`, `row 1900 2030 2110`, `col 2100 1940 2000` |
| VCC band, west | x 1592-1894 from the square to y 18900 and on | `row Y 1500 2000` at y 2700, 4450, 6200, 6500, 8100, 9700, 11400, 12900, 13200, 14500, 16000, 17700: lines at x 1588-1595 and x 1890-1898 |

- **The ring is one metal.** Down `col 330`, `col 450` and `col 580` from y 260 to y 18950 (`--half 3`) chip 2 has no
  stretch of bare ground but two blemishes: a blob over x 0-500, y 1600-2090 and a fibre along y 16316-16365. Chip 1 has
  metal at both (`col 450 1500 2200 --shot metal1`: no dark stretch between y 1558 and 1982; `px.py pt 330,1900,3
  450,16340,3 metal1`: 218/178/105, 195/176/97). Lines across the ring that one cut finds and the next does not
  (x 330-339, 418-425, 514-530; y 415-418, 606-611) are pits.
- **The ring's inner edge steps west at y 17327**, from x 618 to x 484, beside MA11's pad; the MA12 driver's ground
  strap y 18339-18394 runs on west to the narrow part (`row 18375 240 700`: metal from x 280 to 700 with pits only, in
  both chips; `col 520 18280 18480`). `pads_out`'s copy of the strap begins at x 553, so a piece is drawn here.
- **The band is one metal, and the driver cells' pieces of it are parts of it.** `pads_out` draws the band only over
  each pre-driver (x 1591-1895, about 1,050 px per driver; x 2899-3949 and 4438-5488 along the top). `col 1612` and
  `col 1870` from y 1130 to y 18950: every stretch of 20 px or more that is not bright metal lies inside one of those
  pieces (contact rows and what shows through from the pre-driver); the gaps between the pieces are bright throughout.
  Along the top, `row 1700 2060 5000` and `row 1940 2060 5000` have no bare stretch either; the dim 130 px at
  (2498-2626, 1700) are pits (`t3_blem.png`, both chips and the clean shot's unbroken footprint).
- Which is VSS and which VCC is `pads_out`'s reading (the loads' side), as before; the ring is the one that run 1
  followed to the VSS pad.

### Pads

Each pad is one metal with its neck. The squares are 519-522 px; the line of the passivation opening lies about 35-40 px
inside each edge. All numbers are chip 2's unless said.

| Pin | Square | Neck or tab | Ends on the driver cell's pad metal |
|---|---|---|---|
| MA0 | 4085-4606 x 841-1361 | tab east, y 841-1036, to x 4800 | `pads_out`'s neck 4803-4940 x 921-1013 |
| MA1 | 2544-3066 x 841-1361 | tab east, y 841-1036, to x 3262 | 3264-3401 x 921-1013 |
| MA2 | 767-1287 x 1145-1665 | neck south, x 767-963, to y 1859 | 848-940 from y 1860 |
| MA4 | 767-1287 x 4399-4919 | neck south, x 767-964, to y 5113 | 848-940 from y 5113 |
| MA5 | 768-1288 x 6481-7000 | x 768-963, to y 7195 | from y 7196 |
| MA6 | 768-1288 x 8043-8562 | x 768-963, to y 8758 | 849-941 from y 8757 |
| MA7 | 769-1288 x 9604-10125 | x 768-963, to y 10320 | from y 10319 |
| MA8 | 769-1288 x 11339-11860 | x 769-962, to y 12056 | from y 12054 |
| MA9 | 769-1289 x 14355-14874 | neck north, x 769-964, to y 14160 | 850-942, to y 14156 |
| MA10 | 770-1289 x 15917-16436 | x 769-964, to y 15722 | to y 15717 |
| MA11 | 770-1290 x 17653-18171 | neck north in two widths: x 878-1072 to y 17456, x 770-1072 from there to y 17283 | to y 17288 |

- Squares: `padring_pad.py` with the square as guessed (its output names the cuts). Where the ball or its smear
  hides an edge in chip 2 the edge is chip 1's (MA9's and MA11's east edge) or the stripped shots' (MA1's and MA0's
  east edge below the tab: `px.py row 1250 3000 3120 4 acid1b,acid`, `px.py row 1250 4590 4625 3 acid1b,acid`; MA4's
  south edge: `px.py col 1200 4896 4940 3 acid1b,acid`).
- Necks of MA2 and MA4-MA8: `row (bottom + 90) 720 1020` for the two sides, `col 805` and `col 955` from 140 to 240 px
  below the square for the shoulder where the neck narrows to the cell's own neck (x 848-940). MA9, MA10: the same
  above the square. The shoulders lie within 2 px of where `pads_out`'s instances put the cell's neck end.
- MA1 and MA0: the tab is as tall as y 841-1036 up to its east edge (`row 875 3200 3420`, `row 1026 3200 3420`: edge
  x 3258-3266; `col 3262 800 1080`: an edge line from y 841 to 921 and from 1015 to 1045), from where the cell's neck
  y 921-1013 goes on (`col 3280`). The line x 3227-3231 across the tab is the edge of the cell's ground tunnel
  (diffusion) under it. MA0 the same 1,538 px east (`row 875 4740 4830`, `row 1026`, `col 4801`, `col 4819`).
- MA11 (`t3_ma11.png`): `row 17350 700 1120` (edges x 767-773, 1069-1076), `row 17550 800 1120` (x 876-882, 1070-1076),
  `col 800 17240 17500` (y 17280-17285 the top, 17452-17461 the step; the line y 17315-17321 is the ground tunnel's
  edge under the metal), `col 1030 17240 17700` (no edge between the neck and the square).

### The other eleven pads

Squares and necks only; the ring and the band beside them are not drawn (Not done). Views `t3_bot.png` (0.165x),
`t3_ma13.png`, `t3_ma13b.png` (chip 1's metal shot and the clean shot, 1.2x), `t3_ra12.png`, `t3_ra1.png`, `t3_ra2.png`
(chip 1, 1.2x: its RA2 ball is gone), `t3_ra3.png`, `t3_ra3n.png`; overlays `o3_bot.png`, `o3_tr1.png`, `o3_tr2.png`,
`o3_ra34.png`. The floor plan's coarse pad boxes are up to 200 px off for these.

| Pin | Square | Neck or tab | Ends on the driver cell's pad metal |
|---|---|---|---|
| MA12 | 770-1290 x 19387-19906 | neck north in two widths, as MA11's: x 878-1073 to y 19192, x 770-1073 from there to y 19018 | 851-943, to y 19013 |
| MA13 | 2918-3439 x 19712-20231 | tab east, 360 px long, in two steps: top y 19926 to x 3636 and y 19950 beyond; bottom y 20123 to x 3634 and y 20231 beyond; east end x 3806 above the neck's height, x 3828 below (corrected in review round 5: the line at x 3793-3797 is the edge of the cell's tunnel diffusion under the metal) | 3831-3968 x 20057-20149; the metal runs on at y 20059-20152 from the tab's upper end to it |
| DISPTMG | 5064-5585 x 19712-20231 | tab east, y 20037-20231, to x 5781 | 5784-5921 x 20057-20149 |
| CUDISP | 7212-7732 x 19711-20231 | tab east, y 20037-20231, to x 7926 | 7931-8068 x 20057-20149 |
| VSYNC | 11461-11980 x 840-1360 | tab west, y 840-1035, to x 11265 | 11128-11265 x 920-1012 |
| HSYNC | 13215-13735 x 840-1359 | tab west, y 840-1034, to x 13021 | 12885-13022 x 920-1012 |
| RA0 | 14930-15450 x 839-1359 | tab west, y 840-1034, to x 14736 | 14599-14736 x 920-1012 |
| RA1 | 16686-17208 x 839-1358 | west: y 948-1142 for 196 px to x 16490, then y 840-1122 to x 16296 (its lower part to x 16318 only) | 16160-16297 x 919-1011 |
| RA2 | 18509-19028 x 839-1358 | the same: y 948-1142 to x 18313, then y 840-1121 to x 18118 (lower part to x 18141) | 17983-18120 x 919-1011 |
| RA3 | 18509-19028 x 2510-3028 | south: x 18726-18919 to y 3224, then x 18747-19028 to y 3397 west of the cell's neck and y 3419 east of it | 18856-18948 from y 3420 |
| RA4 | 18509-19028 x 4461-4980 | neck south, x 18835-19028, to y 5176 | 18856-18948 from y 5176 |

- Squares: `padring_pad.py 780 19390 1300 19910 --win 110` (MA12), `2925 19700 3445 20220 --win 110` (MA13),
  `5079 19700 5599 20220 --win 110` (DISPTMG), `7215 19700 7735 20220 --win 110` (CUDISP), `11460 841 11980 1361`,
  `13217 841 13737 1361`, `14931 841 15451 1361`, `16688 838 17208 1358`, `18510 838 19030 1358`,
  `18509 2502 19028 3022`, `18509 4462 19028 4981` (`--win 60` or `80`). DISPTMG's east edge is under the ball's smear
  in both metal shots: from the clean shot's footprint (`padring_runs.py row 19900 5540 5640 --shot acid1b`: x 5581-5591).
- **RA1, RA2 and RA3 lie 197 px further from their drivers** than the other pads of their rows, on a longer neck with a
  step; nothing else differs. (RA2 and RA3 are the two nearest the die's top-right corner.)
- MA12's neck: `row 19100 700 1150` (edges x 767-772, 1070-1077), `row 19300 800 1150` (x 876-881), `col 800 18950
  20300` (top y 19015-19021, step 19190-19195, the square's top 19385-19393), `col 980|1055 18980 19070` (top
  19015-19021 east of the cell's neck too; a cut down x 1030 runs along the edge of the cell's tunnel diffusion).
- MA13's tab: `col 3550 19880 19960 --shot metal1` (top y 19920-19931), `row 19938 3590 3670 --shot metal1` (step
  x 3630-3643), `col 3700 19910 19990` (y 19948-19954), `row 19990 3760 3850` (east end x 3804-3808), `row 20190 3740
  3900` (metal to x 3824, edge x 3825-3831), `col 3500 20080 20160` (bottom y 20120-20125), `row 20180 3590 3680` (step x 3632-3636), `col
  3700 20190 20260` (y 20229-20234), `col 3815 19900 20290` (metal y 20062-20228: below the neck's height the tab reaches x 3828, above it x 3806).
  Where the tab leaves the square (y 19926-20123 at x 3439) is under the ball in chip 2 and clear in chip 1's metal
  shot and in the clean shot's footprint (`t3_ma13b.png`).
- DISPTMG's and CUDISP's tabs: `col 5690 19950 20290`, `row 20045|20215 5700 5830`, `col 5781 20000 20260`; `col 7800
  19950 20290`, `row 20045|20215 7850 7980`, `col 7928 20000 20260`.
- VSYNC, HSYNC, RA0: `row 875|1026` across the tab's west end (x 11263-11266, 13019-13022, 14733-14738), `col 11400|
  13150|14870 800 1080` (y 838-843 and 1031-1039).
- RA1, RA2: `col 16400 800 1160`, `col 16600 900 1180`, `row 890 16260 16520`, `row 1128 16290 16520`, `row 1060 16270
  16360`, `col 16310 800 1150`; `col 18220 800 1160` (chip 2 has a line at y 1005-1013 and dimmer metal below it that
  chip 1 lacks: `--shot metal1`), `col 18420 900 1180`, `row 890 18080 18340`, `row 1128 18110 18340`, `row 1060 18090
  18180`, `col 18131 800 1150`. The line 35 px inside each tab's west end is the edge of the cell's tunnel diffusion.
- RA3's neck (`t3_ra3n.png`, 1.6x, both chips): `row 3120 18680 18960`, `row 3300 18700 19070`, `col 18738|18980 3170
  3260`, `col 18800|19000 3370 3450`, `row 3240|3390 18700 18800`. RA4's: `row 5070 18760 19100`, `col 18850|19000 5130
  5220`.

### The capacitor on `bl0_w14308`

East of the band at y 14784 (`t3_cap.png`, `o3_cap.png`, 2.1x, chip 2's metal shot and the clean shot; `t3_cap_e.png`):
one transistor of the build of `eof`'s piece `cap18` and `rdp1`'s two (`rdp1_w9208`). The master list named the spot.

- **Diffusion box** x 1871-2029, y 14763-14810 (`padring_runs.py row 14770 1840 2060 --shot acid1b`: edges x 1865-1878
  and 2025-2033; `col 1925 14730 14830`: y 14759-14767 and 14806-14813). Between the band's tab and the island it lies
  open for 26 px (x 1916-1941): plain in chip 2's metal shot with blue 81-86 (diffusion; poly there has blue under 60).
- **West contact (1897,14785)**, under a tab of the band: a bright centre in a ring 40 px across in both metal shots
  and a hole in the clean shot (`padring_hole.py 1895,14785`; `textmap.py 1850 14744 2040 14826 3`). The band's edge
  elsewhere is x 1894; the ring reaches x 1914.
- **Gate**: the poly column x 1951-1976 crosses the box and ends at y about 14824 (`col 1960 14660 14840`, with
  `--shot acid1b`: salmon y 14765-14807). It comes south from the west end of a poly row y 14687-14708
  (`row 14697 1920 2000`, `col 2100 14660 14730`, `row 14740 1920 2000`).
- **The row is `bl0_w14308`.** It runs east to `bl0`'s row `P 2405,14687:2662,14708` (its port "runs on west, not
  read"), open poly between the tracks (`padring_runs.py row 14698 2200 2450`, both chips). Four thin metals cross it
  with no contact, at x 2241 (`mal`'s), 2285 (`tl1`'s), 2372 and 2415 (in no trace file at this y): each keeps its
  16-18 px, the clean shot is solid salmon across each (`px.py row 14698 2220 2440 4 acid1b`), and
  `padring_hole.py 2241,14698 2285,14698 2372,14698 2415,14698` finds no hole at any (the square between four edges
  in the metal shots only, as at the crossings of run 2), against the hole at `bl0`'s contact (2459,14700).
- **East end**: a contact (2001,14786) (ring and centre in both metal shots, red equal to green in the clean shot at
  x 1994-2000 where the diffusion beside it is 15-25 redder) under a **metal island** x 1947-2022, y 14756-14818
  that also covers the gate. No contact from the island to the gate: over the gate both metal shots are one bright
  patch 24 x 35 px with no ring, and the clean shot is solid salmon (the text map's third panel, 8-9 throughout).
  Nothing leaves the island (ground all round: `row 14784 1840 2060`, `col 2035 14730 14830`).

## The bottom band west of x 12900 (run 4)

Region x 0-12900, y 18550-21025 (2026-12-18 23:30 +0000). Four wiring pieces: metal only, but for one contact. Edges
are the centres of edge lines from `tools/t.sh padring padring_runs.py row|col ... --half 3` (the cut is named with
each number). Views in `cache/scratch/padring/`: `s4_m0.png`, `s4_m1.png`, `s4_m2.png` (0.3x, every trace outlined),
`s4_corner.png`, `s4_vcorner.png`, `s4_leg.png`, `s4_strap.png`, `s4_j7994.png`, `s4_j3895.png`, `s4_padE.png`,
`s4_ckc.png`, `s4_x4880.png`, `s4_bw_end.png`, `s4_be_end.png`; overlays `o4_vccb.png`, `o4_ring_top.png`,
`o4_step.png`, `o4_leg.png`, `o4_b188w.png`; the clean shot under every band, `c_ring.png`, `c_bands.png` (0.4x).
Bare ground reads 154/132/83 in chip 2's metal shot and 145/115/76 in chip 1's; metal 186-205/160-170/95.

Two tests are used for every band. **One metal**: long cuts along it with only the stretches of 14 px or more that
are not bright metal listed, each such stretch read in chip 1 (`tools/px.py pt` or `row`, `metal,metal1`); and
`tools/padring_xlines.py` (new in this run), which prints where a dark stretch recurs on every one of four or five
parallel cuts: a break, or an edge under the metal that crosses it, is dark on all of them, a pit on one. Its control
is the bar over the pre-drivers, where it finds the cells' polys and contact rows (75 places in x 3530-4489,
5482-6441, 7629-8589 with `row 1600 8660 19130,19200,19280,19380 metal1`) and nothing between the cells. **What
joins it**: a cut 10-13 px outside each edge, every stretch of metal or poly on it listed.

### Piece `ringb`: the VSS ring

| What | Where | Cut |
|---|---|---|
| west side, below run 3's piece | x 280-484 | `row 19200 0 760` (line 271-279, metal 280-481, line 482-491); `row 19800 240 560`, `row 20300 240 560` the same |
| bottom, west of the step | y 20506-20711 | `col X 20180 20780` at x 700, 1000, 2000, 3000, 3300: lines 20502-20511 and 20707-20716 |
| bottom, east of the step | y 20381-20711 | the same at x 3450, 4200, 5000, 6000, 6600, 7400, 8300, 9000, 9800, 10500, 11500, 12500, 12880: lines 20377-20386 and 20708-20718 |
| the step | x 3381 | `row 20450 3300 3470`: bare ground to x 3378, metal from 3384 (`o4_step.png`) |
| inner corner | (484,20506) | `s4_corner.png`: one metal round it; `row 20600 200 560` |

- **One metal.** `row 20600 285 12900`, `row 20690 285 12900`, `row 20450 3390 12900`, `col 330|380|450 18900 20700`:
  no stretch of bare ground. The stretches listed are pits and dim metal (red 165-188 against 154 for ground); chip 2
  has a blob at (3659-3760, 20450), where chip 1 is metal (`px.py row 20450 3600 3900 20 metal,metal1`).
  `padring_xlines.py row 290 12900 20420,20470,20560,20620,20680` (both metal shots), `row 290 3380
  20530,20580,20640,20690`, `col 18900 20700 300,350,400,460`: none.
- **What joins it.** `row 20368 3392 12940` (13 px north of the edge): six metals, x 3855-3933, 4430-4509, 5808-5883,
  6385-6463, 7953-8027, 8530-8598, the ground strips of the MA13, DISPTMG and CUDISP drivers, which `pads_out` draws
  down to y 20447; each runs into the ring as a T with no line across (`s4_j3895.png`, `s4_j7994.png`, 3x, both
  chips). `row 20494 492 3376`: nothing. `col 510 18880 20498` (26 px east of the west side): one metal, y 18930-18977,
  **the MA12 driver's second ground strap**: a neck y 18926-18981 from the ring's edge to x 535, where the metal
  widens to y 18908-18994 (`row 18918|18988 480 620`: line 531-538; `col 545 18880 19020`: lines 18904-18911,
  18991-18997); `pads_out`'s piece (y 18911-18988) begins at x 553 (`s4_strap.png`, both chips; `o4_ring_top.png`).
  Drawn `M 478,18926:540,18981` and `M 535,18908:560,18994` (the widening was drawn 18 px too far east until review
  round 6), like run 3's piece at y 18339-18394.
- Under it: the clean shot has only interference colours (`c_ring.png`, four strips, 0.4x).
- Outside it: a stripe y 20716-20753 and lines to y 20860, as along the other edges (Ambiguity 12). Not drawn.
- It runs on east of x 12900 (`col 12880`: the same edges): a port.

### Piece `vccb`: the VCC inner band

| What | Where | Cut |
|---|---|---|
| the block at the foot of the west side | x 1593-2743, y 19366-19668 | `row 19500 1500 2900` (lines 1590-1595, 2740-2746); `col 1750 18850 19750`, `col 2200 19000 19750` (lines 19363-19369, 19666-19671) |
| the bar | y 19105-19408, from x 2435 east | `row 19250 2350 2500` (line 2429-2441); `col X` at x 2600, 3200, 4450, 5200, 6500, 7000, 8400: lines 19102-19108 and 19405-19411 |

- The west side (run 3) comes down over the MA12 pre-driver (`pads_out`'s piece, to y 19378) and widens east into the
  block with no line across at y 19378 (`col 1620|1800|1870 19335 19400`). The bar leaves the block's north-east part
  (`s4_vcorner.png`, `o4_vccb.png`). `pads_out` draws the bar over each pre-driver (x 3466-4516, 5419-6469,
  7566-8616); drawn here: the block with the bar to x 3472, and x 4510-5425 and x 6463-7572 between the cells. `bc2`
  joins the last cell's piece to the VCC pad's trunk (`M 8600,19104:8650,19402`).
- **One metal**: `row 19250 2445 8660`, `row 19390 1600 8660`, `row 19120 2445 8660`, `row 19560 1600 2740`: between
  the cells only pits (two at (4884,19115-19131) and (4884,19379-19396): `s4_x4880.png`, not in chip 1, the clean shot
  plain). `padring_xlines.py` on the three stretches between the cells, on the block (`row 1600 2740
  19420,19480,19560,19640`) and across the bar's root (`col 19110 19660 2460,2550,2650,2720`): none.
- **What joins it**: `row 19095 2440 8600` and `row 19419 2750 8650`: only the pre-drivers' polys, inside the cells'
  pieces. `col 2752 19415 19670`, `row 19678 1585 2750`, `col 1584 19385 19672`, `row 19357 1900 2430`, `col 2426 19100
  19360`: nothing.
- Under it: interference colours only (`c_bands.png`, first two strips); a blob of residue on chip 1 at (3296-3437,
  19290-19392) that neither of chip 2's shots has (`px.py row 19340 3260 3460 20 metal,acid,acid1b`; its place
  corrected in review round 6).

### Piece `vcce`: the VCC metal east of the VCC pad

| What | Where | Cut |
|---|---|---|
| the band | y 19950-20229, from the pad to x 12937 | `col X 19850 20300` at x 9400, 10000, 11000, 12000: lines 19946-19955 and 20227-20233; `row 20100 12850 13200`: line 12934-12940 |
| the leg | x 12656-12937, y 19147 to the band | `row 19700|19500 12500 13000` (lines 12653-12659, 12934-12940); `col 12780|12920 19050 20300` (line 19144-19149, metal to y 20225) |

- **The pad's square is open to the east**: chip 1's metal shot has no line at x 9290 between y 19950 and y 20229,
  only the passivation opening's line at x 9258 (`s4_padE.png`; chip 2 has the ball's smear there). `bc2` draws the
  pad `M 8774,19740:9290,20226`; the band is drawn from x 9285.
- **The leg's top is the west end of run 2's band** (`M 12900,19147:18208,19427`): one metal, the inner corner at
  (12937,19427) (`s4_leg.png`, `o4_leg.png`). Run 2's two ports there are met.
- **One metal**: `row 20100|20210 9285 12935`, `row 19965 9285 12650`, `col 12700|12900 19150 20225`: no bare stretch
  (the ball's smear at (9571-9611,20100)). `padring_xlines.py row 9295 12930 19970,20040,20120,20200`, `col 19155 20220
  12680,12750,12820,12910`: none.
- **What joins it**: `row 19939 9292 12650`: one metal, x 12089-12138, `clock`'s VCC `M 12088,19156:12140,19960`, and
  the two edges of `clock`'s strip `D 12435,19640:12495,19960` at x 12429-12436 and 12491-12498. `row 20240`, `col
  12947 19432 20232`, `col 12646 19432 19945`: nothing. Under the leg's west edge the two contacts of `clock`'s
  islands T1 and T2, (12700,19185) and (12700,19337), which `clock` draws firm under a `?M`.
- **The strip's contact.** `clock`'s strip runs on under the band to a rounded foot at y 20008 and has a contact at
  (12461,19985): a ring about 38 px across with a bright centre in both metal shots, dark pits on plain diffusion in
  the clean shot (`s4_ckc.png`, 3.3x, three shots; `textmap.py 12425 19940 12505 20020 3`). `clock` has `?C
  12465,19945` ("not seen, band covers it") and `?M 12300,19932:12640,19990` for it; drawn here firm: `D
  12435,19950:12495,20008`, `C 12461,19985`. So island T3's far end is on VCC by a drawn contact.

### Piece `b188`: the two supply bands at the core's foot, west of x 4640

`bl1` draws both from x 4640 to x 6940 (`M 4640,18517:6940,18732`, `M 4640,18775:6940,18825`); west of that `larr` has
a 30 px sliver of the upper one (`M 2770,18520:4780,18550`) and nobody the lower one.

| What | Where | Cut |
|---|---|---|
| VCC band | y 18518-18733; west end x 2780 | `col 3000|3700|4600 18480 18860` (lines 18514-18522, 18731-18737); `row 18560|18725 2740 2830` (lines 2774-2783) |
| VSS band | y 18773-18826; west end x 2607, east end x 7438 | the same columns (lines 18769-18776, 18823-18830); `row 18800 2590 2640`; `s4_bw_end.png`, `s4_be_end.png` |

- **Which is which.** The upper band takes the VCC rails of `mal`'s last cell (x 2785-2831), of `larr` (x 3480-3527,
  4431-4479, and one at x 3131-3180: `row 18440 3090 3210`; `larr` draws it `M 3112,10900 .. 3148,18525`, 20 px
  west and narrower, which still reaches the band) and `bl1`'s plate (x 3933-4003: `row 18480 3900 4030`; a pit splits it on the cut at y 18508) on its north edge
  (`row 18508 2780 4640`). The
  lower band is the foot of `mal`'s VSS rail x 2610-2659, which turns east into it (`s4_bw_end.png`), and it ends east
  on the VSS contact (7398,18797) of `eof`'s inverter by the CUDISP pad (`s4_be_end.png`): it has no other feed.
- Nothing between or beside them from x 2850 to x 4640: `row 18751 2850 4640` (the gap), `row 18836 2600 4640`
  (below): nothing. `padring_xlines.py row 2850 4635 18540,18600,18660,18715` and `row 2850 4635 18785,18800,18815`:
  none. The clean shot under them: interference colours, and the lower band's footprint (`c_bands.png`, last strip).
- **The VSS band is drawn from x 2845 only, and that is a port.** `mal`'s copy m13 of `ral`'s cell draws its VCC rail
  piece to y 18793 (`trace/mal.txt:20`, metal 2788-2836 x 18301-18793), 60 px past the VCC band's south edge, across
  the gap of bare ground (y 18737-18769) and 20 px into the VSS band (`o4_b188w.png`). Drawn through, the VSS band
  would be shorted to VCC there by that piece. It is a rail piece inside a cell (the cell's length, right for the
  other five copies), so it is not corrected here: Not done.
- The VCC band is drawn from x 2830 (6 px over `mal`'s rail), not from its end at x 2780, which lies over `mal`'s cell.

## The bottom band east of x 12900 and the east side (run 5)

Region x 12900-19838, y 18550-21025 and x 17700-19838, y 2100-18900 (2026-12-19 03:06 +0000). Two wiring pieces, metal
only. Edges are the centres of edge lines from `tools/t.sh padring padring_runs.py row|col ... --half 3`. **Chip 2's
metal shot is stained brown at the die's bottom-right corner** (east of about x 17900 along the bottom, south of
about y 19300 on the east side: metal reads 105-150/50-100/12-35 there), so the cuts there are chip 1's (`--shot
metal1`, new in this run: the dark test and a fourth colour column from chip 1's metal shot, where metal is
186-207/155-172/83-104 and bare ground 142-145/115-119/72-76). `.venv/bin/python tools/padring_near.py X0 Y0 X1 Y1
[LAYER] [--min N]` (new) lists what every package draws at a place. Views in `cache/scratch/padring/`: `s5_m0.png`
(the bottom band, 0.19x, both chips, every trace outlined), `s5_e0.png`, `s5_e1.png`, `s5_e2.png` (the east side,
0.225x), `s5_step.png`, `s5_corner.png` (chip 1), `s5_d0j.png`, `s5_ra4j.png`, `s5_vtop.png`; overlays `o5_a.png`,
`o5_b.png`; the clean shot under the bands `c5_ringb.png`, `c5_ringe.png`, `c5_vcc.png` (0.38-0.55x). The two tests
are run 4's: one metal (`tools/padring_xlines.py`), and what joins it (a cut 12-29 px outside each edge).

### Piece `ringe`: the VSS ring

| What | Where | Cut |
|---|---|---|
| bottom | y 20381-20711 | `col X 20180 21000` at x 13000, 14000, 15000, 16000, 17000: lines 20376-20383 and 20707-20714; chip 1 at x 18000, 18600, 19000: line 20364-20378, metal from y 20378, line 20707-20715 |
| east side | x 19180-19528 | `row Y 18900 19560` at y 4300, 6300, 8200, 9900, 11500, 13200, 14750, 16400, 18050: lines 19177-19183 and 19526-19532; chip 1 at y 19500, 20000, 20300: line 19164-19182, metal x 19183-19526, line 19527-19533 |
| the step | (19180-19315, 3352) | `col 19250 2100 4400`: bare ground to y 3347, line 3348-3355; `row 2160|2300|3000|3300`: line 19301-19317, metal from x 19318; `row 3380|3600`: line 19176-19181 (`s5_step.png`, `o5_a.png`) |
| inner corner | (19180,20381) | `s5_corner.png` (chip 1, 0.66x): one metal round it; the edge line is wider for about 1,200 px either side of the corner (12-19 px against 5-7) |

- **One metal.** `padring_xlines.py`, chip 1: `row 12900 19520 20420,20470,20560,20620,20680`, `row 12900 19175
  20395,20440,20500`, `col 3365 20700 19200,19260,19330,19400,19470,19510`, `col 2150 3400 19335,19380,19440,19500`,
  and for a line along it `row 19190 19520 3500,5000,7000,9000,11000,13000,15000,17000,19000` and `col 20390 20700
  13500,14500,15500,16500,17500,18500,19100`: none on all six. Chip 2 the same outside its stain (its only hits lie at
  x 18228-19349 on the bottom and y 20160-20700 on the east side).
- **What joins the bottom's north edge**: nothing east of x 12900. `row 20352 12900 19175 --shot metal1` (29 px north
  of the edge): no metal; eleven dark blobs of 7-61 px on chip 1 where chip 2 has bare ground (151-156/129-134/81-85;
  the one at x 18519-18543 lies in chip 2's stain and is a speck of 25 px). The five pads CLK, R/W, E, RS, CS and the
  alignment mark (18859-19067 x 20063-20249) stand clear of it (`s5_m0.png`, `s5_corner.png`).
- **What joins the east side's west edge**: twenty metals on `col 19166 3360 20372 --shot metal1` (14 px west of the
  edge), two ground strips of each driver, and nothing else (nothing on `col 19300 2150 3346` north of the step).
  South of about y 19200 that cut lies on chip 1's widened edge line (x 19164-19182) and tests nothing (review round
  7); there the cuts are `col 19150 18840 20372 --shot metal1` and `col 19135 18840 20372 --shot metal1`: bare ground
  in chip 1 (140-144/114-117/74-76) and plain in chip 2's stripped shot from y 18857 to y 20364, with three specks of
  5-8 px:

  | Driver | Strip (y at x 19166) | Strip | Drawn by |
  |---|---|---|---|
  | RA3 | 3446-3521 | 4024-4101 | `pads_out`, into the ring (to x 19246) |
  | RA4 | 5203-5282 | 5779-5858 | `pads_out`, into the ring |
  | D0 | 6882-6939 | 7314-7385 | `dpad`: strip C to x 19150, strip I' to x 19090 |
  | D1 | 8616-8674 | 9050-9120 | `dpad` |
  | D2 | 10351-10410 | 10785-10854 | `dpad` |
  | D3 | 11936-11993 | 12368-12438 | `dpad` |
  | D4 | 13519-13577 | 13952-14023 | `dpad` |
  | D5 | 15123-15181 | 15558-15628 | `dpad` |
  | D6 | 16727-16785 | 17162-17232 | `dpad` |
  | D7 | 18335-18391 | 18766-18836 | `dpad` |

  Each runs into the ring as a T with no line across: two row cuts through every strip from x 19040 to x 19270 in both
  chips have no dark stretch at x 19175-19185 that is on both cuts or in both chips (single pits of 4-10 px at rows
  3500, 5225 and 16745 in chip 2 only); `s5_d0j.png` (2x, both chips), `s5_ra4j.png` (1.7x).
- **The sixteen necks.** `dpad`'s cell draws strip C (`M 18300,6885:19150,6932`) and strip I' (`M
  18745,7335:19090,7385`) short of the ring's edge (x 19180); the metal runs on (the table's cut is at x 19166), so
  each is joined here by a rectangle from 5 px inside `dpad`'s end to x 19185, as high as the strip's two edge lines on
  that cut (C 65-67 px, I' 77-79 px, against `dpad`'s 47 and 50 px). D3's strip I' has a pit on its north half
  in each chip at different rows (`col 19166|19120 12340 12460`: chip 2 dark at y 12368-12378 where chip 1 is metal,
  chip 1 at y 12379-12387 and 12408-12419 where chip 2 is metal).
- Under it: the clean shot has only interference colours (`c5_ringb.png`, `c5_ringe.png`); a blot on chip 1's clean
  shot at about (19054-19680, 10017-10645), over the ring's whole width and D2's strip C where it joins (its extent
  corrected in review round 7: it was given as 19170-19330 x 10100-10650, the part inside one strip of the view),
  where chip 2's two shots are plain (`px.py col 19230 10050 10700 50 metal,acid,acid1b`, `px.py row 10300 18980 19680
  50 metal,acid,acid1b`).
- Outside it: stripes x 19530-19600 and y 20716-20860 with the die edge's lines (Ambiguities 12, 17, 21). Not drawn.
- It runs on north of y 2150 at x 19315-19528 (`row 2160`: the same edges): a port.

### Piece `vccn`: the VCC band of the east side, north of y 6000

`dpad` draws the band from y 6000 (`M 17900,6000:18200,19150`), `pads_out` its two pieces over the RA3 and RA4
pre-drivers (x 17901-18205, y 3055-4105 and y 4811-5861), `bustop` the piece y 4585-4815 where its rail comes in
(`padring_near.py 17880 2100 18230 6150 M --min 100`). Drawn here, the three stretches between them:

| What | Where | Cut |
|---|---|---|
| the band | x 17903-18205 | `row 2700|4300 17750 18350`: lines 17901-17905 and 18203-18208 |
| its top: the east end of the top band | y 2142-2444, corner (18205,2142) | `col 17800 2100 2480`: lines 2139-2144, 2442-2447; `col 18050 2100 6150`: line 2139-2144; `s5_vtop.png` |
| the west edge's step | x 17925 south of y 5915 | `col 17914 5850 6000`: line 5912-5917; `row 5950`: line 17923-17927 |

- Drawn: `M [ 17700,2142 x18205 y3060 x17903 y2444 x17700 ]` (the corner and the band down to RA3's piece), `M
  17903,4100:18205,4590`, and the piece y 5856-6005 with the step. **The top band runs on west of x 17700** (not
  drawn: the next group); a port.
- **One metal**: `padring_xlines.py col 2150 3050 17930,18000,18080,18150,18190`, `col 4110 4580 ...`, `col 5866 5998
  17940,...`, both chips: none. `row 17705 18200 2160,2230,2300,2370,2425`: two lines, x 17719-17722 and 17742-17753,
  the edges of `rad`'s poly `P 17717-17737 x 2097-2485` (`ra2_drv_in`'s cross-under), which passes under the top band
  with its two contacts outside it, (17727,2097) and (17727,2485).
- **What joins it**: `col 17891` (y 2447-3053, 4108-4583, 5863-6010), `col 18218` (y 2130-3053, 4108-4583, 5863-6010),
  `row 2129 17700 18230`, `row 2449 17700 17897`: only that poly (x 17725-17740 on both rows) and `dpad`'s poly row
  y 5972-5986 (`P 17712,5975:17995,5995`, the clamp gate's run to its rail contact at (17727,6000)), which ends under
  the band at x 17995 on `dpad`'s strip x 17978-17995: two edge lines with dim metal between on `col 17960 5850 6010`,
  no ring. A speck at (18218, 2450-2467), chip 2 only.
- Under it: interference colours only (`c5_vcc.png`, 0.55x).

## The top band east of x 9800, and three spots (run 6)

Region x 5000-19838, y 0-2650, and the spots 17200-17700 x 6600-6740 and 13500-14460 x 18500-19240 (2026-12-19 03:55
+0000). Five pieces: four of metal only and one transistor. Edges are the centres of edge lines from `tools/t.sh
padring padring_runs.py row|col ... --half 3` (`--shot metal1` for chip 1, `--shot acid1b` for the clean shot); the two
tests are run 4's: one metal (`tools/padring_xlines.py`), and what joins it (a cut 12-31 px outside each edge). Views in
`cache/scratch/padring/`: `s6_t0.png`, `s6_t1.png` (the top band, 0.25x, both chips, every trace outlined), `s6_v1.png`
to `s6_v5.png`, `s6_ne.png`, `s6_w1.png`, `s6_tab.png`, `s6_p1.png`, `s6_cap_m.png`, `s6_cap_c.png`, `s6_cap_w.png`,
`s6_cap_wm.png`, `s6_leg.png`, `s6_cap_e.png`; the clean shot under the bands `c6_ring0.png` to `c6_ring2.png`,
`c6_vcc.png`; overlays `o6_a.png` to `o6_e.png`, `o6_cap.png`, `o6_capw.png`, `o6_b6634.png`.

### Piece `ringt`: the VSS ring, closed

`M [ 9795,280 x19528 y2155 x19315 y691 x9795 ]`: on from run 1's piece along the top, round the corner, down the east
side into run 5's piece (5 px of overlap at each end).

| What | Where | Cut |
|---|---|---|
| top | y 280-691 | `col X 100 800` at x 12000, 13800, 15300, 16900, 18200, 19000: lines 272-279 and 687-697 (680-693 at x 16900, 686-708 at x 19000); x 10200 lies over `amrs`'s plane (metal on south) |
| east part | x 19315-19528 | `row 450|800|1500|2100 19150 19720 --shot metal1`: lines 19308-19315 (19301-19315 at y 1500) and 19524-19533 |
| corners | outer (19528,280), inner (19315,691) | `col 19450 100 800 --shot metal1`: north line 272-278; `col 19250 560 2200 --shot metal1`: metal to y 686, line 687-718, bare from 719 (`o6_a.png`) |

- **One metal.** `padring_xlines.py row 9795 19525 300,380,460,540,620,670`, `col 285 2160 19335,19380,19440,19500`,
  and for a line along it `col 285 688 10500,11500,...,18500,19100` and `row 19322 19524 800,1100,1400,1700,2000`: none,
  in chip 2 and in chip 1.
- **What joins the top's south edge**, `row 722 9800 19312` and `row 706 9800 18300` in both chips: `amrs`'s plane east
  of the VSS pad (`M 9383,690:10600,1645`; its metal runs to x 10660, where it is one with VSYNC's first strip) and
  ten ground strips, two of each driver, all drawn into the ring by `pads_out` (to y 621-622):

  | Driver | Strip (x at y 722) | Strip |
  |---|---|---|
  | VSYNC | 10588-10660 (one with the plane) | 11158-11237 |
  | HSYNC | 12339-12418 | 12914-12993 |
  | RA0 | 14051-14131 | 14629-14707 |
  | RA1 | 15613-15690 | 16188-16267 |
  | RA2 | 17437-17516 | 18012-18090 |

  Every other dark stretch on those cuts is dark in one chip only and plain ground in the other: specks, and the tails
  of the RA1 and RA2 bond balls in chip 2 (x 16798-16849, 18859-18946). **Chip 1's edge line is widened near the corner**
  (y 687-718 at x 19250, as at the bottom-right corner in run 5), so chip 1's `row 706` tests nothing east of about
  x 17500; `row 722` is the cut there.
- **What joins the east part's west edge** (y 691-2150): nothing. `col 19296 700 2160` and `col 19280 725 2160`: chip
  2 bare but for three specks of 7-14 px; chip 1 has blobs and a scratch at y 1080-1130 where chip 2's two shots are
  plain (`s6_ne.png`, 0.8x, both metal shots and chip 2's stripped shot).
- Under it: interference colours only (`c6_ring0.png` to `c6_ring2.png`, 0.38x). Outside it: the die edge's stripes
  (y 110-277, x 19530-19690; Ambiguities 12, 21). Not drawn.

### Piece `vcct`: the VCC band along the top, east of the VSS pad

`pads_out` draws the band over each pre-driver (x 10580-11630, 12337-13387, 14051-15101, 15612-16662, 17435-18485;
y 1662-1967). Drawn here, the stretches between and beyond them:

| What | Drawn | Cut |
|---|---|---|
| between VSYNC's piece and HSYNC's | `M 11625,1663:12342,1967` | `col 11980 1500 2150` lies in `eof`'s leg (below); `s6_v2.png` |
| between HSYNC's and RA0's | `M 13382,1663:14056,1967` | `col 13720 1500 2150`: lines 1660-1666, 1965-1971; `s6_v3.png` |
| between RA0's and RA1's | `M 15096,1663:15617,1967` | `col 15350`: lines 1660-1665, 1964-1970 (a pit at y 1830-1839); `s6_v4.png` |
| between RA1's and RA2's, the leg, the lower band | `M [ 16657,1663 x17440 y1967 x17382 y2142 x17705 y2444 x17078 y1967 x16657 ]` | `col 16900`: 1660-1666, 1963-1971; `col 17230 1500 2600`: metal y 1667-2441, line 2442-2447; `col 17550 1900 2600`: lines 2139-2145, 2442-2447; `row 2050 16900 17600`: lines 17076-17080 and 17377-17385 (`row 2000|2100 --shot metal1`: 17379-17386); `s6_v1.png`, `o6_b.png` |
| the east end | `M 18480,1663:18552,1967` | `row 1750|1900 18380 18700 --shot metal1`: line 18548-18556; `col 18520 1640 1990`: lines 1658-1665, 1963-1969; `s6_v5.png` (1.9x, three shots) |

- **The band's shape.** It ends west at the VSYNC driver (`row 1800|1720 10480 10620 --shot metal1`: `amrs`'s plane ends at
  the line x 10545-10551, bare ground x 10552-10567 in both chips, the band's own line x 10568-10573: no join to the VSS
  pad's metal; corrected in review round 8, the first reading had taken a pit of chip 2 at x 10513-10521 for the plane's
  edge) and east at
  x 18552, 67 px beyond `pads_out`'s RA2 piece. Between RA1's driver and RA2's a leg x 17078-17382 goes south from it
  into the band y 2142-2444, which is the west end of run 5's corner piece (`M [ 17700,2142 ... ]`): that is how the
  top band is fed, from the east side.
- **One metal**: `padring_xlines.py row X0 X1 1690,1760,1830,1900,1950` along each stretch (11600-12360, 13360-14080,
  15080-15640, 16640-17460), `col 1670 2440 17100,17170,17240,17310,17360`, `row 17085 17720 2160,2230,2300,2370,2425`,
  `row 18440 18548 1680,1760,1850,1900,1940`, and lengthwise in each (`col 1668 1962 ...`, `row 17085 17380
  1990,2030,2070,2110`, `col 2146 2440 17100,17250,17450,17650`): none, both chips.
- **What joins it**: `row 1650` and `row 1982`, x 10400-18620 (12-15 px outside the band's edges): in the drawn
  stretches only **`eof`'s leg** x 11978-12026 on the south edge (`trace/eof.txt:6181`, `M` x 11975-12029 from y 1945
  south: the supply of the logic below, between the VSYNC and HSYNC drivers) and the band's own leg x 17082-17362. Round
  the corner piece and the east end, `--shot metal1`: `col 17064 1975 2470`, `col 17398 1975 2136`, `row 2128 17390
  17705`, `row 2458 17060 17705`, `col 18565 1640 1990`, `row 1650|1982 18480 18570`: nothing (blobs on one chip only at
  (17106-17158,1650), (16904-16929,1982), (17452-17473,2458)).
- Under it: interference colours only (`s6_v2.png` to `s6_v4.png`, `c6_vcc.png`); `rad`'s poly x 17717-17737 under the
  lower band (run 5).

### Piece `vccw`: the VCC strip east of the MA0 driver

`M [ 5483,1898 x5587 y2006 x6305 y2061 x5532 y1952 x5483 ]` (`s6_w1.png`, `o6_d.png`): a tab y 1898-1952 leaves the
east edge of `pads_out`'s piece over the MA0 pre-driver (x 4438-5488), a leg x 5532-5587 goes south from its end, and a
strip y 2006-2061 runs east into the supply rail of the RES and LPSTB buffers (`trace/pads_in_top.txt`, `M
6300,2004:7945,2052`, "extent approximate"). So that rail is fed from the west band, through the MA0 driver's piece.

- Cuts: `col 5510 1850 2100`: lines 1895-1901, 1950-1955; `col 5560`: 1895-1901, 2059-2064; `row 1930 5440 5660`: line
  5584-5590; `row 2025|1975`: lines 5530-5535, 5584-5591; `col 5900|6280|6400 1950 2100`: lines 2003-2009, 2058-2064.
- **One metal**: `padring_xlines.py col 1900 2058 5540,5555,5570,5582`, `row 5537 6310 2012,2025,2040,2054`, `col 2008
  2059 5650,5800,6000,6200`: only each cut's first rows (the edge lines). `row 5440 5585 1905,1920,1935,1945`: **one
  line, x 5456-5460, in both chips**, 30 px inside `pads_out`'s piece. It is the east edge of the pre-driver's diffusion
  box under the band, not a break: in the clean shot the box's tan ends there with an outline that turns the corner at
  (5458,1945), and both metal shots show the same L, with metal of one brightness on both sides and south of it
  (`s6_tab.png`, 4x, three shots; `px.py row 1925 5436 5500 3 metal,metal1,acid1b`: one dip of 9-12 px).
- **What joins it**: `row 1885 5470 5610` (only `pads_out`'s band, to x 5491), `col 5601 1885 2000`, `row 1994 5595
  6310`, `row 2074 5515 6310`, `col 5519 1958 2075`: nothing.

### Piece `b6634`: the VSS band east of `rdp1`'s plane

`M 17195,6630:17360,6716` (`s6_p1.png`, 1.7x, metal and clean shot; `o6_b6634.png`): the stretch between `rdp1`'s
plane (drawn to x 17200, its port "a band of the plane, on east") and the rail of the data pads' column (`trace/dpad.txt`,
`M 17355,6625:17765,6708`). `col 17280|17340 6560 6780 --shot metal1`: lines 6626-6633 and 6712-6720; `padring_xlines.py
row 17190 17365 6645,6665,6685,6700` and `col 6636 6706 17215,17260,17300,17340`, both chips: none; `row 6618` and `row
6722`, x 17190-17365: nothing but the edge of `dpad`'s leg x 17355-17400. Fringes only under it.

### Piece `capck`: the capacitor on `clk_n`, and the VCC diffusion it stands on

The master list's spot (14272,18642) and the earlier Not done item "west of the CLK cell, under the VCC band". One
transistor of the build of run 3's (`cap18`'s). `s6_cap_m.png`, `s6_cap_c.png` (3.2x), `s6_cap_w.png`, `s6_cap_wm.png`
(1.2x), `s6_leg.png` (1.95x), `o6_cap.png`, `o6_capw.png`.

- **The diffusion**: `D [ 13572,18623 x14268 y18617 x14345 y18673 x14268 y18667 x14240 y18819 x13700 y19212 x13572 ]`.
  An L in the open: a body x 13572-14240, y 18623-18819, and a leg x 13572-13700 south to y 19212, 67 px under the VCC
  band (`M 12900,19147:18208,19427`; its north edge line y 19140-19148). Edges, `--shot acid1b`: `row 18700 13520 14300`:
  lines 13565-13578 and 14228-14250; `col 14000 18570 18860`: 18615-18638 and 18812-18826; `col 13630 18570 19270`:
  18615-18630 and the foot 19210-19217; `row 18900|19130 13540 13730 --shot metal1`: 13567-13576 and 13695-13704.
- **That it is diffusion, and one.** The control is `inrow`'s two plain diffusion rectangles 600 px east (`D`
  14700-14830 and 14872-15002 x 18600-18820; `px.py row 18700 14560 15060 20 acid1b,acid,metal,metal1`): inside them the
  clean shot is green (109/157/92) and chip 1's metal shot 134/118/75, on the field beside them khaki (152/141/96) and
  145/116/76. The region reads as the rectangles do (`px.py pt 13700,18700 14000,18720 14150,18750`: 117-137/151-155/92-95
  and 131/118/74); khaki outside it (`pt 14300,18750 14330,18700`). **Chip 2's stripped shot does not separate the two
  here**: red minus green 0-4 inside the rectangles, inside the region and on field alike (the guide's trap 21 gives
  13-17 for diffusion elsewhere). Under every metal that crosses the region the clean shot is tan (185/169/125), and
  pink where the same metal lies over field. The leg crosses the two gaps between metals at y 19068-19092 and
  19112-19148 (`px.py col 13630 19024 19160 4 metal,metal1,acid,acid1b`: no edge line in either metal shot; in the
  wider gap the clean shot's middle is green inside the leg, 115-125/147-161 at x 13600-13670, and olive outside it,
  150/148/95 at x 13545).
- **Three contacts to the VCC band**, `C 13586,19188 13630,19187 13672,19187`: `row 19185 13540 13730 --shot metal1`
  and `col 13586|13672 19140 19230`: each a ring with a bright centre of 14-17 px in both metal shots (the middle
  one's centre is dark in chip 2 and bright in chip 1), and a greyer hole in the clean shot's cream (159-171/140-159
  against 187-194/166-175).
- **Nothing else on it.** Five thin metals of other nets cross it with no contact (x 13838-13850, `rst_ck`'s;
  x 14053-14076; y 18762-18786; the L x 13668-13683 / y 19052-19064; y 19096-19108): each keeps its width with no ring
  (`s6_cap_wm.png`, `s6_leg.png`), and the clean shot under each is plain tan. No poly reaches it: `padring_cls.py row
  18640 13575 14245`, `row 18803 13575 14240`, `col 13588 18630 19210`, `col 13686 18630 19210`, `col 14228 18630 18815`
  (`--half 2 --min 5`, cuts 5-16 px inside the outline): green, cream under the metals and the bars at their margins;
  no salmon, no red. The full extraction gains one transistor.
- **Tongue and box.** From the body's north-east corner a tongue y 18622-18667 (`col 14256 18600 18700`: lines
  18617-18626, 18663-18671) runs east into a box x 14268-14345, y 18617-18673 (`row 18645 14200 14380`, `col 14320 18590
  18700`).
- **Gate**: `P 14272,18546:14297,18679`, a poly stem 25 wide (`row 18590 14250 14330`: lines 14268-14277, 14292-14301)
  that crosses the box (under the island: salmon in the clean shot, x 14277-14300, y 18618-18670) and ends at its south
  edge. It comes south from the west end of an arm y 18546-18567 (`col 14350 18530 18600`: poly y 18552-18561 between
  the metal's edge and a line; `row 18559 14250 14420`: poly x 14277-14400 unbroken), which leaves the foot of `inrow`'s
  pad poly (`P 14381,18500:14406,18550`, contact (14391,18533) to the metal of `clk_n`). **The gate is `clk_n`**, by
  drawn poly from that pad. The copy of `inrow`'s cell at E's buffer (dx 2798) has neither arm nor capacitor
  (`s6_cap_e.png`).
- **East of the gate**: a closed end x 14300-14345 with one contact (14321,18643): ring x 14304-14339 with a bright
  centre x 14315-14328, y 18635-18651 in both metal shots, a grey-green hole in the clean shot's cream (156/149/112
  against 201/181/139). Over it and over the gate a **metal island** x 14270-14345, y 18620-18672. No contact from the
  island to the gate: both metal shots are bright without a ring over x 14277-14300 (24 x 36 px) and the clean shot is
  solid salmon. Nothing leaves the island: its outline is closed (`s6_cap_m.png`); the lines that reach the box from
  the west are the diffusion's.
- **A poly stub south of the box** (found by review round 8; `s6_r8_L_m.png`, `s6_r8_L_c.png`, 4.4x; `o6_stub.png`):
  `P 14272,18870:14425,18893` and `P 14272,18829:14296,18893`, a branch of `clock`'s poly column (`?P
  14412,18845:14452,19065`, CLK's node) west along y 18870-18893 and north at x 14272-14296 to a free end at y 18829.
  `row 18883 14240 14460 --shot metal1`: poly unbroken from x 14278 into the column; `row 18845 14230 14320`: lines
  14268-14277 and 14291-14301; `col 14280 18790 18910`: field to y 18821, the end's outline 18822-18842, poly to 18888.
  It crosses no diffusion and touches nothing: plain ground in both chips between its end and the diffusion's corner
  (14240,18819), 35 px away, and 150 px of field between it and the foot of the gate's stem, which stands at the
  same x. **Believed, not traced**: a link not made, by which the capacitor's gate could have been put on CLK's node
  instead of `clk_n`.

## CLK's node wire, four rectangles, two diagonal supply metals (run 7)

Spots in the bottom band east of x 12900, and x 13290-13800, y 18120-18550 north of it (2026-12-19 04:50 +0000). Three
pieces, no transistor, no new net. R = `tools/t.sh padring padring_runs.py row|col ... --half N` (edges are the centres
of its edge lines), H = `tools/t.sh padring padring_hole.py X,Y ...`, K = `tools/t.sh padring padring_cls.py`. Views in
`cache/scratch/padring/`: `s7_clk0.png`; `s7_rect0.png`, `s7_rect1m.png`, `s7_rect1c.png`, `s7_rect1e.png`,
`s7_rect2.png`; `s7_diag0.png`, `s7_diag_sw.png`, `s7_diag_ne.png`, `s7_diag_vssne.png`, `s7_diag_vssne4.png`;
`s7_rail0.png`; overlays `o7_clk.png`, `o7_rect.png`, `o7_diag.png`.

### Piece `clkw`: CLK's node wire

`trace/clock.txt` had it as six uncertain items (two `?M`, a `?P`, two `?C`, a `?M`), drawn from a low-zoom view about
15 px west of the features. They are removed there (a commit of its own) and the wire is drawn here to measure, the
build of E's (run 2):

- **The arm**: metal y 19047.5-19070.5 (R col 14300 19020 19140 --half 3: lines 19045-19050 and 19068-19073) from
  x 14162 (R row 19059 14150 14500: line 14160-14164; `follow.py 14300 19059 W` ends (14168,19061)) east to the pad at
  x 14472. **It is one metal with the node's** (`inprot`'s `M 13873,19074:14254,19124`) over x 14165-14254: R col
  14175|14195|14210|14240|14252 19035 19130 show one line of 4-6 px at y 19067-19071 between them (where the metal
  steps off the band's south edge) and the clean shot protected (cream) from y 19072 to y 19123; E's joint reads the
  same (R col 15944, col 15959). No contact of the arm on the plate's band below it: H 14180,19059 14200,19059
  14220,19059 14240,19059: none in any shot.
- **Contact (14455,19059)**: H: bright centre in a ring in both metal shots (67 and 73 px) and the clean shot's hole
  (139 px, 162/174/105).
- **The poly**: x 14426-14471 (R row 18920 and row 19015 14390 14500: lines 14423-14430 and 14467-14475), from y 18845
  (R col 14432 18820 18960: line 18845-18853) to y 19074 (R col 14455: the pad's ring to y 19080). Under the VSS rail
  (y 18948-18994) no contact: H 14448,18970 finds no ring (one bright patch of 1,552 px: the whole crossing) and no
  hole; the clean shot is poly under metal there (217/161/118).
- **Contact (14455,18860)**: H: 90 and 106 px in the metal shots, hole 121 px (137/154/89).
- **The metal north**: x 14446.5-14468.5 (R row 18700 and row 18640 14400 14500), from the pad to `inrow`'s `M
  14460,18522 y18600 w=22`; `follow.py 14458 18800 N` runs to `inrow`'s contact (14453,18530). Its "contact candidate"
  (14457,18640) is debris on chip 1 (`px.py col 14457 18610 18670 4`: chip 1's metal shot 82/63/61 at y 18622-18626,
  chip 2's 214-225, the clean shot pink throughout; H: none).
- **Run 6's stub is a branch of this poly**: R row 18881 14380 14480 has poly from the stub through to x 14444 with no
  line at the column's west edge (the control, row 18905, has the line at x 14423-14429). The stub is drawn 7 px on, to
  x 14432, to reach the column where it now stands.

`@alias clk clk_p` moves from `trace/clock.txt` to this file with the wire.

### Piece `rect`: the four diffusion rectangles of the RS and CS groups

`inrow` draws for its R/W group a tap on `rw_b` and on `rw_c`, each with a metal to "a large plain diffusion rectangle
(added capacitance, presumably a delay)"; its RS and CS groups are copies of the group cell, and their taps and
rectangles were in no file. Each of the four is: a poly tap box below the group's `_b` or `_c` bar (y 18502-18523), a
contact, a metal along y 18548-18570 west to a contact on a diffusion tab, and the tab's rectangle.

| Net | Tap box (poly) | Tap contact | Metal, x | Tab contact | Tab (diffusion), x | Rectangle, x |
|---|---|---|---|---|---|---|
| `rs_b` | 15479-15517 | (15495,18534) | 15412-15508 | (15430,18557) | 15410-15461 | 15348.5-15478 |
| `rs_c` | 15674-15712 | (15690,18534) | 15566-15703 | (15582,18556) | 15564-15615 | 15522-15651 |
| `cs_b` | 16148-16187 | (16167,18535) | 16063-16177 | (16080,18556) | 16061-16111 | 15998.5-16128 |
| `cs_c` | 16350-16385 | (16362,18535) | 16281-16375 | (16297,18556) | 16280-16327 | 16280.5-16410 |

- **Rectangles**: y 18580.5-18796 (R col 15380|15600|16040|16340 18550 18820 --half 3: lines 18577-18584 and
  18792-18800), x from R row 18780 and row 18590 (15320 15680; 15970 16440). Open diffusion: green in the clean shot
  between the crossing metals, cream under them. (`inrow`'s R/W pair lies 21 px lower, y 18602-18817: R col 14760.)
- **Each tab is one diffusion with its rectangle.** The rectangle's own top edge is one dark line at the same place in
  all four shots (`px.py col 15380 18562 18596 2 metal,metal1,acid,acid1b`: y 18576-18584, the clean shot 46/27/35).
  On a tab's column (`px.py col 15442 ...`) the metal shots and chip 2's stripped shot have a line 4 px further north,
  y 18574-18578 (the south edge of the pad's metal and its ghost), and the clean shot a weaker bar 8 px further south,
  y 18582-18586 (86/45/46: the bar at the edge of the pad's protected margin): a line at a different place in each
  shot, the guide's trap 32. R col 15442|15596|16100|16318 18515 18610 in both chips: one line y 18567/73-18578, plain
  from y 18577/79. The tabs' side outlines run into the rectangles' top outline (`s7_rect1m.png`, `s7_rect2.png`).
- **Contacts on the tabs** (H --r 22): bright centres of 186-267 px in rings in both metal shots, pits in the clean
  shot. **Tap contacts**: 85-136 px in both metal shots and the clean shot's hole (126-150 px) at each.
- **Tap boxes**: K row 18535 and K col through each: salmon and cream (poly where metal was above) from the bar into
  the box with no dark line between; the box ends at y 18549. Each lies under its own bar (`inrow`'s cell `ingrp`: `_b`
  x 14861-14992, `_c` x 15013-15144, plus 628 for RS and 1,256 for CS).
- **Metals**: R row 18557 (15390 15730; 16040 16400) for their ends, R col 15480|15650|16140|16345 18525 18585 for
  y 18548-18570. The pads over the tabs are drawn to the tabs' size (their rings hide their north edges).
- **The thin metals that cross the rectangles have no contact on them** (`trunks`' y 18610-18628 and y 18650-18672,
  RS's node wire y 18698-18722, CS's y 18741-18764): R row 18623|18710 15335 15665 and row 18623|18667|18710|18753
  15985 16425 --half 3 have only the rectangles' edge lines (3-7 px) along each metal.

### Piece `diag`: two 45 degree supply metals west of the input row

Review round 8's observation, and `busb`'s port "the VCC band ... runs on east of the region". Both are plain metal.

- **VCC**: `busb`'s band (`M 13045,18517:13300,18665`) runs on east to x 13325 along its top edge and x 13372 along
  its bottom edge, and from there north-east, 137 px wide, into the west end of `inrow`'s band (`M
  13690,18130:17420,18258`). Edges x + y = 31842.5 and 32037: R row 18280|18340|18400|18460 13150 13950 give the
  north-west edge at x 13562.5, 13502.5, 13442, 13382; R row 18340|18400|18460|18520|18580|18640 the south-east edge at
  x 13696.5, 13637, 13577, 13517.5, 13455.5, 13397. The north-west edge meets the band's top edge (y 18126) at x 13716
  (R col 13700 and col 13730 18100 18180); the east side is a vertical edge x 13732 from y 18305 up to the band's foot
  (R row 18290 13540 13780: metal to x 13730, open poly beyond; R col 13720 18100 18360: metal y 18130-18312 with no
  line). `s7_diag_sw.png`, `s7_diag_ne.png` (both chips).
- **VSS**: `clock`'s rail (`M 11160,18795:13380,18848`) runs on north-east, 53 px wide, into the west end of
  `inrow`'s rail (`M 13707,18381:17480,18431`). Edges x + y = 32129.5 and 32205: R row
  18460|18500|18540|18580|18640|18700|18740 give the north-west edge at x 13669.5, 13629.5, 13589, 13549.5, 13490.5,
  13429.5, 13389.5, and rows 18470|18500|18540|18580 the south-east edge at x 13734, 13706, 13665.5, 13626. At the
  rail the north-west edge runs into the rail's west end (R row 18425|18445 13640 13800: x 13703.5, 13683.5; R col
  13712 18360 18480: metal from y 18386 with no line), and the rail has a tab there down to y 18456 over x 13734-13790
  (R col 13745|13765|13785 18370 18480; R row 18440 13690 13830), over gate 0's ground contact; the tab is drawn with
  the diagonal. `s7_diag_vssne.png`, `s7_diag_vssne4.png`.
- **Nothing crosses the VCC one, and neither has a contact on it**: `tools/padring_diag.py 13340,18600 13690,18250
  -55,-35,-15,0,15,35,55` (seven lengthwise cuts, both chips' metal shots): no stretch dark in both chips on any cut;
  the blobs on it lie at different places on the two dies (`s7_diag_sw.png`), but for one between the cuts, found by
  review round 9: (13710,18173), about 12 px, dark in both chips, without ring, centre or hole (Ambiguity 37). `tools/padring_diag.py 13390,18776
  13715,18451 -18,-9,0,9,18`: one line on all five cuts in both chips, y 18761, the north edge of `trunks`' poly row
  of `rst_ck` (y 18762-18784), which passes under the metal (the cuts' own control); and one spot dark in both chips
  on one cut, (13697,18456), 8-10 px: H: no ring and no hole; chip 1 is marked all round it (`s7_diag_vssne4.png`);
  read as debris (Ambiguity 35).
- The VSS diagonal's south-east edge passes the corner (13572,18623) of run 6's VCC diffusion, 10 px over it as
  drawn, with no contact (round 8 looked there).

### `pads_in_top`'s two rails: read, nothing to draw

Not done item 5. R row 1860 6800 8300 and row 2030 6200 8300 --half 3; R col 6965, col 7930; `s7_rail0.png`.

- The ground rail (`M 6950,1834:8050,1886`): metal y 1832-1886.5, from a free west end at x 6947 to x 8036, where it
  turns south as the metal x 7982-8037 that `trace/amrs.txt` draws into its plane (`M 7987,1870:8033,2200`; R col
  8008 1800 2700: metal without a break from the rail to the plane). It is on VSS by drawn metal.
- The supply rail (`M 6300,2004:7945,2052`): metal y 2006-2061, east end free at x 7943.5 (R row 2028 7900 7990: line
  7940-7947, bare ground to the ground rail's leg at x 7982). Its west end is run 6's strip. Drawn 9 px narrow on its
  south side (geometry only; `pads_in_top`'s).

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

### Run 3

Extraction `tools/t.sh padring netlist.py` (with `pads_out` required as well): 0 errors, 0 warnings; the whole trace
2536 nets, 5355 transistors (2535 and 5354 before: one net and one transistor more, the island and the capacitor).

- `ma0`, `ma1`, `ma2`, `ma4` .. `ma13`, `disptmg`, `cudisp`, `vsync`, `hsync`, `ra0` .. `ra4`: each bond pad with its neck
  is on the pad metal of its driver cell (each name is one piece in the extraction). No net is added: the names are
  `pads_out`'s.
- `vss`: the ring's top-west part, corner and west side, one metal; every driver's ground straps reach it. `vcc`: the
  inner band's corner, its top part and its west side, one metal with the cells' pieces of it.
- t(1964,14786): gate `bl0_w14308`, `vcc` <-> `padring_isl14786`, W/L 47/25. The island's net has nothing else on it.
  **Believed, not traced**: a capacitor on `bl0_w14308` (= NOT(`larr_l0_g0` OR `lpstb_nres`), `bl0`'s gate at the
  left array's west edge), like the others of this build.

**No merged gate equation changes.** `bl0_w14308` gains one gate; no two named nets are joined.

### Run 4

Extraction `tools/t.sh padring netlist.py`: 137 nets, 323 transistors, 0 errors, 0 warnings; the whole trace 2536 nets,
5355 transistors, 0 errors, 0 warnings, as before. `tools/sameconn.py fb26e058` (every trace file, the commit before
the run): connections identical. Supplies only:

- `vss`: the ring is one drawn metal from x 9800 on the top edge, round the west side and the bottom-left corner, to
  x 12900 on the bottom edge, with every ground strap of the drivers MA0-MA13, DISPTMG and CUDISP on it.
- `vcc`: the inner band is one drawn metal from the MA0 driver round the west side and along the bottom to the VCC pad
  (through `pads_out`'s pieces and `bc2`'s trunk), and from the pad east and north into the east side's band (`dpad`).
  `clock`'s three islands T1, T2 and T3 have their VCC ends on it by drawn contacts (T3's is drawn here).
- By drawn metal alone (`tools/amr_supply.py --list vcc|vss`): `vcc` 44 pieces before, 39 now, the largest holding 208
  of the labels (182 before); `vss` 71 before, 64 now, the largest 256 labels (248). The lower band at the core's foot
  (2845-7436 x 18773-18826, with `bl1`'s and `eof`'s parts) is one of the `vss` pieces still apart (above).

**No merged gate equation changes**, and no two named nets are joined.

### Run 5

Extraction `tools/t.sh padring netlist.py`: 137 nets, 323 transistors, 0 errors, 0 warnings; the whole trace 2536 nets,
5355 transistors, 0 errors, 0 warnings, as before. `tools/sameconn.py cc3ce9d2` (every trace file, the commit before
the run): connections identical. Supplies only:

- `vss`: the ring is one drawn metal from x 9800 on the top edge, round the west side, the bottom and the east side,
  to y 2150 on the east side, with every ground strip of the drivers MA0-MA13, DISPTMG, CUDISP, D0-D7, RA4 and RA3 on
  it.
- `vcc`: the east side's band is one drawn metal from the bottom (run 2's band, the VCC pad) to its corner with the
  top band at (18205,2142), through `dpad`'s, `pads_out`'s and `bustop`'s pieces.
- By drawn metal alone (`tools/amr_supply.py --list vss|vcc`): `vss` 64 pieces before, 44 now, the largest holding 277
  of the labels (256 before); `vcc` 39 before, 37 now, the largest 224 labels (208).

**No merged gate equation changes**, and no two named nets are joined.

### Run 6

Extraction `tools/t.sh padring netlist.py`: 138 nets, 324 transistors, 0 errors, 0 warnings; the whole trace 2537 nets,
5356 transistors, 0 errors, 0 warnings (2536 and 5355 before: the island and the capacitor). `tools/sameconn.py 7911c03`
(every trace file, the commit before the run's drawing): two differences, the name `padring_isl18643` and the
transistor below; nothing else.

- t(14284,18645): gate `clk_n`, `vcc` <-> `padring_isl18643`, W/L 56/25. The island's net has nothing else on it.
  **Believed, not traced**: a capacitor on `clk_n` (= NOT `clk`, the output of the CLK buffer's first inverter), like
  the others of this build. E's buffer, the other copy of `inrow`'s cell, has none.
- `vss`: the ring is one drawn metal right round the die, with the VSS pad's metal and every output driver's ground
  strips on it; the band y 6630-6716 joins `rdp1`'s plane to `dpad`'s rail by drawn metal.
- `vcc`: the top band east of the VSS pad is one drawn metal with the east side's band, and so with the VCC pad; the
  supply rail of the RES and LPSTB buffers is on the west band by the strip from the MA0 driver's piece; the large
  diffusion west of the CLK cell is on the band by three contacts.
- By drawn metal alone (`tools/amr_supply.py --list vss|vcc`): `vss` 44 pieces before, 34 now, the largest holding 309
  of the labels (277 before); `vcc` 37 before, 31 now, the largest 233 labels (224).

**No merged gate equation changes.** `clk_n` gains one gate; no two named nets are joined.

### Run 7

Extraction `tools/t.sh padring netlist.py`: 138 nets, 324 transistors, 0 errors, 0 warnings; the whole trace 2537 nets,
5356 transistors, 0 errors, 0 warnings, as before. `tools/sameconn.py 2b4f189` (every trace file, and the package
alone): `connections identical`: no net's names and no transistor change. What changes is what the drawing rests on:

- `clk`: the pin's node reaches the CLK buffer's gates through firm items (697 uncertain items in the whole trace,
  703 before). `clk_n` = NOT `clk` and `clk_w_n` = NOT `clk` were firm by `tools/unsure.py --equations` already (the
  names met through the alias) and are so still.
- `rs_b`, `rs_c`, `cs_b`, `cs_c`: each gains a diffusion rectangle of 129 x 215 px to the substrate, as `rw_b` and
  `rw_c` have in `inrow`. **Believed, not traced**: added capacitance, a delay in each input chain (`inrow`'s reading).
  The CLK and E buffers have none.
- `vcc`: `busb`'s band and `inrow`'s band are one drawn metal; `vss`: `clock`'s rail and `inrow`'s rail likewise. By
  drawn metal alone (`tools/amr_supply.py --list vss|vcc`): `vss` 34 pieces before, 33 now, the largest holding 311
  of the labels; `vcc` 31 before, 30 now, the largest 235 labels.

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

Run 3 (`ports.d/padring.txt`, 66 lines added, one removed): the 22 necks where they end on the drivers' pad metal
(`ma#`, M, `in`: the driver drives the pad); the places where the ring's inner edge meets the drivers' ground straps
(two per driver down the west side, three along the top) and where the band meets the cells' pieces of it; the ring
and the band at y 18900, where both run on south (not drawn); `bl0_w14308` (P, (2405,14687-14708), `in`), which meets
`bl0`'s port of the same name. Run 1's port "the ring runs on west" at x 5000 is gone: the ring is drawn there.
`tools/ports.py --prefix padring`: 5 meetings (run 1's three, run 2's one, `bl0`'s), the rest without a partner
(`pads_out` has no ports file). `tools/openports.py --prefix padring`: no open end; `bl0`'s open end at (2405,14697)
is closed.

Run 4 (`ports.d/padring.txt`, 21 lines added, 4 removed): the ring at x 12900, where it runs on east; the six places
where the drivers' ground strips run into the ring's north edge and MA12's second strap; the bar at each cell's piece
of it (x 3466, 4516, 5419, 6469, 7566); the VCC pad's square at x 9290; `clock`'s rail at (12088-12140,19950) and its strip's diffusion at (12435-12495,19950); the
two bands at the core's foot at x 4640 (`bl1`'s pieces) and the lower one's west end at x 2845 (it runs on, not
drawn: `mal`'s rail piece). Gone: run 3's "runs on south" for the ring and the band at y 18900, and run 2's two
lines for the band's west end and its leg at x 12900 (all drawn now). `tools/ports.py --prefix padring`: 9 meetings; new: the VCC
band's two ends meet `bc2`'s two `vcc` ports and the two bands at the core's foot `bl1`'s two; `tools/openports.py --prefix padring`: no open end.

Run 5 (`ports.d/padring.txt`, 27 lines added, 1 removed): the ring at y 2150 on the east side, where it runs on
north; the four places where RA3's and RA4's ground strips run into its west edge and the sixteen where the data
pads' do (at the ends of `dpad`'s pieces, x 19150 and x 19090, which this file's necks join to the ring); the top band
at x 17700, where it runs on west; the east side's band at `pads_out`'s two pieces (y 3055, 4105, 5861), `bustop`'s
(y 4585) and `dpad`'s (y 6000). Gone: run 4's "the ring runs on east" at x 12900. `tools/ports.py --prefix padring`:
10 meetings; new: the band meets `bustop`'s port "runs on north" at (17895-18197,4585) (`dpad` and `pads_out` have
no ports files). `tools/openports.py --prefix padring`: no open end.

Run 6 (`ports.d/padring.txt`, 26 lines added, 3 removed, 1 reworded): the ten places where the ground strips of the
VSYNC, HSYNC, RA0, RA1 and RA2 drivers run into the ring's south edge, and `amrs`'s plane east of x 9800; the top band
at each end of `pads_out`'s five pieces (x 11630, 12337, 13387, 14051, 15101, 15612, 16662, 17435, 18485) and at
`eof`'s leg (11975-12029,1967); the strip at `pads_out`'s MA0 piece (5488,1898-1952) and at `pads_in_top`'s rail
(6300,2006-2061); the band y 6630-6716 at `rdp1`'s plane (x 17200) and at `dpad`'s rail (x 17355); `clk_n` (P,
(14381-14405,18550), `in`), where the capacitor's gate leaves `inrow`'s pad poly. Gone: run 1's "the ring runs on east"
at x 9800 and run 5's two (the ring at y 2150, the top band at x 17700): all drawn now.
`tools/ports.py --prefix padring`: 12 meetings; new: the band y 6630-6716 meets `rdp1`'s port "a band of the plane, on east" at
(17200,6672), and the ring's line at `amrs`'s plane east of x 9800 meets `amr`'s port (9472,690) as run 1's three do
(`pads_out`, `pads_in_top`, `dpad`, `inrow` and `amrs` have no ports files). `tools/openports.py --prefix padring`: no
open end.

Run 7 (`ports.d/padring.txt`, 9 lines added, 1 reworded): `clk` (M, (14458,18600), `out`), where CLK's node wire
ends on `inrow`'s metal; the four tap boxes where they hang from `inrow`'s bars (`rs_b`, `rs_c`, `cs_b`, `cs_c`, P,
y 18523, `in`); the VCC diagonal at `busb`'s band (13300,18517-18665) and at `inrow`'s band (13690-13732,18130-18258);
the VSS diagonal at `clock`'s rail (13380,18795-18848) and at `inrow`'s rail (13707-13790,18395-18431).
`tools/ports.py --prefix padring`: 13 meetings; new: the VCC diagonal meets `busb`'s port "the VCC band ... runs on
east" at (13300,18517-18665), names agreeing (`inrow` and `clock` have no ports files). `tools/openports.py --prefix
padring`: no open end.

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

Run 3:

12. **The die edge's stripes** outside the ring (y 110-277 along the top, x 103-277 down the west side): a bright smooth
    stripe 84 px wide, then lines at 194-199, 216-221, 232-238 and 274-277. In the clean shot (`t3_edge.png`) a cream
    band with specks at y 197-235 (it looks like a diffusion with contacts: a ring to the substrate) and a salmon band at
    y 240-270. Not read and not drawn; whether the ring's metal runs on over them is not decided. Nothing in the netlist
    depends on it.
13. **The pad squares under the bond balls** cannot be seen in either chip; each square is drawn whole from its corners
    and edges. The join of each square to its neck or tab is seen in at least one chip for every pad.
14. **MA1's and MA0's tab over the cell's ground tunnel**: the tab's metal crosses the tunnel's diffusion (a line at
    x 3227-3231 and x 4764-4769 across the metal) with no contact; the tunnel's two contacts lie north and south of the
    tab, under the ground straps (`pads_out`'s). Read as the cell has it.
15. **The capacitor's island** has no contact to its gate in any shot; were there one, the device would be a diode-tied
    load from VCC onto `bl0_w14308`. Same reading as `eof`'s and `rdp1`'s devices of this build, on the same evidence
    (no ring, no hole).
16. **The ring's outer edge** is drawn at 280 (the line at 272-279), as run 1 drew it.

Run 4:

17. **The ring's south edge** is drawn at y 20711, the line at y 20707-20716; outside it a stripe y 20716-20753 with
    metal's colour and the die edge's lines, as along the top and the west (Ambiguity 12). Whether the ring's metal runs
    on over the stripe is not decided; nothing depends on it.
18. **Features that lie wholly under a band** would be missed by the cuts along and outside its edges. The check is
    the clean shot at 0.4x (`c_ring.png`, `c_bands.png`): interference colours and no outline under the ring, the
    block, the bar between the cells, the metal east of the pad, and the two bands at the core's foot. A feature under
    about 25 px across could hide in that view.
19. **Which supply the lower band at the core's foot is** rests on `mal`'s VSS rail at its west end and `eof`'s
    inverter at its east end (both named from the cells' builds); it is on neither ring by drawn metal. `mal`'s rail
    pieces above y 18337 are separate copies of a cell, not followed here.
20. **The contact (12461,19985)** is drawn in this file on a diffusion of `clock`'s (`D 12435,19950:12495,20008` is the
    strip's foot, 10 px over `clock`'s `D`). `clock`'s own `?C 12465,19945` lies 40 px north of it, at the band's edge,
    where no shot has a ring.

Run 5:

21. **The ring's east edge** is drawn at x 19528 (the line at x 19526-19532); outside it a stripe x 19530-19560 with
    metal's colour and the die edge's lines, as along the other three edges (Ambiguities 12, 17). Not decided; nothing
    depends on it.
22. **The bottom-right corner is read in chip 1 only**: chip 2's metal shot is stained there (the ring east of about
    x 18230 on the bottom and south of about y 20160 on the east side reads dark on every cut). Chip 1's metal shot
    has one metal round the corner and nothing joining it; chip 2's stripped shot and the clean shot show nothing under
    it but interference colours.
23. **The necks' heights** are each strip's two edge lines on one cut (x 19166) and stand for the 30-95 px between
    `dpad`'s end and the ring; `dpad`'s own pieces are narrower (47 and 50 px) and are not changed here. Geometry
    only: the strips are VSS at both ends.
24. **Features wholly under the ring or the band**: as Ambiguity 18 (the clean shot at 0.38-0.55x; a feature under
    about 25 px across could hide; under chip 1's blot at about (19054-19680, 10017-10645) the reading is chip 2's two
    shots alone, and its stripped shot has fringes under the ring).

Run 6:

25. **The large diffusion west of the CLK cell is read from chip 1** (the clean shot's green against khaki, chip 1's
    metal shot, tan under every crossing metal) and from its outline, which all four shots have; chip 2's stripped
    shot gives the same red minus green (0-4) inside it, inside `inrow`'s two drawn diffusion rectangles and on field.
    The three contacts under the band and the capacitor's tongue are read in both chips.
26. **The five thin metals that cross that diffusion** are taken to pass without contact from views at 1.2-2x (width
    kept, no ring) and the clean shot's plain tan under each; none was put through a hole test of its own.
27. **The island's net** `padring_isl18643` has one contact and nothing else, as run 3's (Ambiguity 15): what the
    device is for is believed (a capacitor on `clk_n` to VCC), not traced.
28. **Other files' supply pieces are a few pixels off where this run met them** (geometry only, joined all the same):
    `pads_out`'s RA2 piece stops 67 px short of the band's east end (drawn here); `pads_in_top`'s supply rail is drawn
    y 2004-2052 where the strip is y 2006-2061; `rdp1`'s band y 6634-6710 and `dpad`'s y 6625-6708 where the metal is
    y 6630-6716; `amrs`'s plane to x 10600 where the metal runs to x 10660.
29. **Features wholly under the top ring or the top band**: as Ambiguities 18 and 24 (the clean shot at 0.38-0.6x shows
    interference colours only; a feature under about 25 px across could hide).
30. **The arm's join to `inrow`'s pad poly** (x 14381-14405, y 18546-18567) is read in the clean shot alone (solid
    salmon with one outline; review round 8): in chip 2's two shots the edge line of `clk_n`'s metal lies along it.
    Row 18559 has poly unbroken from the stem to x 14400 in all four shots.
31. **The stub's net** was `clk` only through `clock`'s uncertain column (`?P 14412,18845:14452,19065`). Corrected
    2026-12-19 (run 7): the column is drawn here firm (piece `clkw`) and the stub's join to it is measured (R row
    18881); the stub is on `clk` without an uncertain item.
32. **A tab's join to its rectangle** (piece `rect`) rests on the edge lines: no line at the rectangle's top edge on a
    tab's columns in either metal shot. The clean shot has a bar there 8 px south of where the rectangle's edge is
    (read as the bar at the edge of the pad's protected margin), and the line y 18574-18578 in chip 2's two shots is
    read as the pad metal's edge and its ghost. A tab cut off from its rectangle would leave the rectangle on nothing.
33. **The metal pads over the four tabs** are drawn to the tabs' size; their north edges are not measured (the
    contacts' rings are dark to the tabs' top edges).
34. **Features wholly under the VCC diagonal**: the clean shot shows interference colours only (as Ambiguities 18, 24,
    29); the lengthwise cuts are 15-20 px apart, so a contact between two cuts without a line across could hide.
35. **The spot (13697,18456) on the VSS diagonal**, 8-10 px, dark in both metal shots, 17 px inside the north-west
    edge where the diagonal runs into the rail: no ring, no bright centre, no hole in the clean shot, and field under
    it; chip 1's metal is marked all round it. Read as debris on both dies; a contact there would land on field.
    Chip 1's metal is damaged over x 13690-13725, y 18428-18460, so the diagonal's join to the rail rests on chip 2's
    metal shot (R col 13720: unbroken) and on the clean shot's protected colour (review round 9).
36. **Other files' pieces a few pixels off, seen in run 7** (geometry only, not changed): `inrow`'s VCC band is drawn
    to y 18258 where its metal runs to y 18277 at x 13760 (R col 13760 18100 18300); its VSS rail has a tab at gate 0
    (x 13734-13790, to y 18456) that it does not draw (drawn here with the diagonal); `busb`'s band ends at x 13300
    where the metal runs on (drawn here); `clock`'s rail ends at x 13380 likewise.
    So the metal x 13732-13745, y 18258-18278, east of the diagonal's vertical side, is in no file (review round 9:
    R row 18264|18272|18284 13700 13800, R col 13738 18230 18320): it is the foot of `inrow`'s band, on the same metal.
37. **A spot at (13710,18173) on the VCC diagonal, inside `inrow`'s band** (review round 9): about 12 px, dark and
    reddish in both metal shots at the same place within 2-3 px (`px.py row 18173 13696 13724 2 metal,metal1,acid1b`:
    chip 2 61-97 red at x 13706-13716, chip 1 61-87), with no ring and no bright centre (H 13710,18173 --r 20: none
    in either), and the clean shot plain there (interference green, no hole). Read as a pit, not a contact (a contact
    of this metal is 16 px or more with a bright centre); nothing is drawn under it, so no net depends on it. The
    reviewer's scan of both diagonals for pixels dark in both chips found no other within 6 px.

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

### Rounds 4 and 5: full review of run 3's group, in two halves (2026-12-17 22:02 -0600)

One full review by two fresh reviewers (Claude Fable 5.2) of commit bf432a75: round 4 the top band west of x 5000,
the west band down to y 12700 (ring, MA0-MA2, MA4-MA8), the VCC band over its whole length and the capacitor on
`bl0_w14308`; round 5 the west band from y 12700 to 18900 (the ring with its step, MA9-MA11, the MA12 strap's
piece) and the other eleven pads. Told to suspect: the capacitor (a contact from the island to the gate, both
diffusion contacts, the box under the gate, the column's end, the four metal crossings of the row); the ring's and
the band's continuity (chip 2's blob, the gaps between the drivers' pieces, the corner and its notch, the seam at
x 2899); every pad's join to its neck and the neck's to the cell; edges read from one chip only (MA9, MA11,
DISPTMG, MA13's tab at the square, RA1, RA3); MA13's tab end, RA1's and RA2's stepped tabs, RA3's foot, the wide
necks of MA11 and MA12; a pad touching a supply; the ring's step and the MA12 strap; the tunnel's edge lines under
the tabs. Checked with `padring_runs.py`, `padring_pad.py`, `padring_hole.py`, `px.py`, `eof_tee.py`, the
extraction, at up to 4x in two to four shots (27 and 14 images, `cache/scratch/padring/review-4/`, `review-5/`).

Both reported no finding that changes a connection. Findings, all geometry only:

1. (round 5) **MA13's tab, lower east end**: drawn x 3795 for y 20152-20231; the metal ends at x 3828 there (the
   line at x 3793-3797 is the edge of the cell's tunnel diffusion under it; DISPTMG's has the same 33 px). Confirmed
   (`padring_runs.py row 20190 3740 3900`: metal 3798-3824, edge 3825-3831; `col 3815 19900 20290`: metal
   y 20062-20228, no edge at 20152). Fixed; no contact under the extra metal (the reviewer's clean-shot check).
2. (round 4) **The capacitor's island and column**: the island's south outline is at y 14818 and the poly column
   ends at about y 14824 (drawn 14813 and 14822). Confirmed (`col 1995 14730 14840`: outline line y 14816-14821;
   `col 1963 14790 14850 --shot acid1b`: the poly's end line y 14818-14831; `row 14786 1925 2040`: outline
   x 1943-1951 and 2016-2028). Fixed: island `M 1947,14756:2022,14818`, column to y 14824.
3. (round 4) **The ring's seam at x 5000**: this run's piece and run 1's abutted with no overlap. Fixed (to x 5005).
4. (round 4) **The alignment mark** measures 745-930 x 808-995 (`row 900 700 980`, `col 850 770 1030`), not
   745-925 x 800-960. Notes and floor plan corrected; it is not drawn.

Found correct: both of the capacitor's contacts (ring and centre in both metal shots, hole in the stripped shots,
widened metal), no contact from the island to the gate, the box one diffusion, the island's outline closed, the row
continuous poly from x 1951 to 2405 with only the column on it, no contact at x 2241, 2285, 2372 or 2415; the ring
one metal (both chips where chip 2 is hidden) through the split at y 12700, the corner, the step at y 17327 and
down to y 18950, the fibre at y 16316-16365 chip 2 only; every ground strap joined to the ring, MA12's at x 484; the
band unbroken in every gap and at every seam, with nothing on its flanks but the drivers' pieces and the
capacitor's tab; all 22 squares within 3 px, each neck or tab continuous onto the cell's neck where `pads_out`
puts it; 17-20 px of bare ground between each neck and the ground straps; no contact from a pad to the tunnel
diffusion; nothing undrawn in the pockets. Not checkable or not checked: the ring's corner in chip 1 (off its
photo); MA7's west edge for 24 px under balls in every shot; the die edge's stripes (the stripe x 236-272 has
metal's grain and one dark line between it and the ring: Ambiguity 12 stands); ten necks' joins and the straps'
joins have no 4x image and rest on two-chip profiles and overlays.

`tools/t.sh padring sameconn.py bf432a75`: `connections identical`.
`.venv/bin/python tools/sameconn.py bf432a75`: `connections identical`.

Round 5: no findings that change a connection.

### Round 6: full review of run 4's batch (2026-12-18 23:54 +0000)

One fresh reviewer (Claude Fable 5.2; commit 7c2e7c2c; images `cache/scratch/padring/review-6/`, 31 used). Covered:
the four wiring pieces `ringb`, `vccb`, `vcce`, `b188`. Told to suspect: a break or a second net among chip 2's pits
and blobs on the ring, the step at x 3381, the six strips' and the strap's junctions, anything joining or under the
ring that the cuts missed; the block's join to the west side, the bar's edges, the "pits" at x 4884 and the residue;
the contact (12461,19985), the pad's junction with the band (chip 1 only), the leg's west edge and top, its join to
run 2's band; the lower band's identity and its two ends, anything bridging the gap between the two bands, the upper
band's west part; and whether `mal`'s metal x 2788-2836 is really absent at y 18737-18769.

What it checked and found as drawn: the ring is one metal (a scan of both chips for any stretch of 8 px or more with
under 40% metal across the width; strips of chip 1's metal shot and the clean shot at 0.5x), the step in three shots,
all six strips open T's in both chips (five column cuts each), cuts 9 px outside the north edge and 19 px east of the
west side (only the six strips and the strap), nothing under it; the block's join at y 19366-19378 at 3.5x in three
shots (a chip-2 pit at (1603-1615, 19367-19379)), the bar's edges on 11 cuts, both pits at x 4884 chip 2 only; the
contact (12461,19985) at 5x in four shots (ring and bright centre in both metal shots, pits in the clean shot, a pitted
box in chip 2's stripped shot, inside the strip's outline, the foot at y about 20012), no line at x 9290 in either chip
(column medians), 27 px of bare ground between the leg and `clock`'s metals, the leg one metal with run 2's band, both
island contacts; `mal`'s metal x 2788-2836 absent at y 18740-18768 in both chips at 4.5x (150-157/129-133/83, ground),
the lower band one metal with `mal`'s rail x 2610-2659 (metal over the poly row that crosses there, 191-212/135-186
against 154-175/91-116 for open poly beside it; the clean shot salmon), nothing in the gap from x 2580 to x 7480 but
poly columns east of x 4640. Not checked: that the rails are VCC or VSS beyond their junctions (taken from `mal`,
`larr`, `bl1`, `eof`); features under about 15 px beneath the bands; the die edge's stripes and the alignment mark;
`pads_out`'s own pieces.

Findings, all confirmed by the tracer, none changing a connection:

1. **The strap's widening** is at x 535 (line 531-538 on `row 18918|18988 480 620`), to y 18908-18994, not at x 553:
   the neck was drawn narrow 18 px too far. Geometry only. Fixed: `M 478,18926:540,18981`, `M 535,18908:560,18994`.
2. **The residue on chip 1** under the bar is at (3296-3437, 19290-19392), not (2940-3060, 19260-19350) (a grid misread
   on `c_bands.png`). The notes' text; corrected.
3. **`bl1`'s plate** meets the upper band on x 3933-4003, not 3977-4003 (a pit split the cut at y 18508). The notes'
   text; corrected.
4. **No port line** for the strip's diffusion at (12435-12495,19950) and `clock`'s contacts under the leg. A line
   added to `ports.d/padring.txt` (documentation: no port moved).

After the fixes: `tools/t.sh padring sameconn.py 7c2e7c2c`: connections identical. `.venv/bin/python
tools/sameconn.py 7c2e7c2c`: connections identical.

Round 6: no findings that change a connection.

### Round 7: full review of run 5's batch (2026-12-19 03:25 +0000)

One fresh reviewer (Claude Fable 5.2; commit 6d96d590; images `cache/scratch/padring/review-7/`, 27 used). Covered:
the two wiring pieces `ringe` and `vccn`. Told to suspect: the bottom-right corner, read in chip 1 alone (one metal
round it, nothing joining from the pads' side, nothing under it); a break, a slot or a second net among the pits and
blobs of 24,000 px of wide metal; the step at (19180-19315, 3352) and the ring's four edges; the sixteen necks (each
strip continuous to the ring at every pad, no neck over another net) and a twenty-first thing joining the west edge;
the band's corner with the top band, its joins to `bustop`'s piece at y 4585 and `dpad`'s at y 6000, a contact of
`rad`'s poly or `dpad`'s poly row to the band, anything else joining or under it.

What it checked and found as drawn: the ring's edges x 19180, x 19528, y 20381, y 20711 and the step on ten further
cuts; one metal (`padring_xlines.py` across and along in both chips and the clean shot: none outside chip 2's stain
and the blot; a scan for marks dark in both chips of 22 px or more found nothing under the ring or the band, with
`rad`'s poly as its control; chip 1's blobs at (18644-18834, 20395-20590) are debris); nothing joins the bottom's
north edge east of x 12900 (chip 1 and chip 2's stripped shot), and the ring is continuous across x 12900; exactly
twenty metals on the east side's west edge, nothing north of the step or on the step's north edge (a dark mark at
(19285-19312, 3170-3235) in both metal shots is dirt: a different shape in each, absent from both stripped shots);
the twenty T's have no line across at x 19175-19185 on two rows each in both chips (RA3's at 4x, the necks at
1.6-2.3x with the row cuts), and each neck touches only its own strip; the band's corner, edges and step, one metal
with `pads_out`'s, `bustop`'s and `dpad`'s pieces; `rad`'s poly under it with no contact in four shots at 3x, `dpad`'s
poly row likewise at 4x; nothing else joining or under it. The full extraction: 2536 nets, 5355 transistors, 0 errors,
0 warnings. Not checked: chip 2's metal in the stained corner (continuity there rests on chip 1's metal shot and both
stripped shots); features under about 22 px wholly beneath the metals; the die edge's stripes (x 19532-19569 reads as
metal in both chips: Ambiguity 21 stands); the necks' junctions at 4x.

Findings, all three confirmed by the tracer, none changing a connection and none changing the trace:

1. **The alignment mark's place** in the notes (Not done, item 8: 18640-18810 x 20060-20235) was wrong: it is at
   18859-19067 x 20063-20249 (`padring_runs.py row 20210 18780 19120 --shot metal1`: marks from x 18859 to x 19067;
   `col 18900 20020 20290`: y 20063 to y 20249), about 110 px clear of both of the ring's edges. A grid misread on
   `s5_corner.png`. The notes' text; corrected.
2. **The cut `col 19166 --shot metal1` tests nothing south of about y 19200**: it lies on chip 1's widened edge line
   (x 19164-19182). Recut by the reviewer and by the tracer at x 19150 and x 19135, y 18840-20372: nothing joins. The
   conclusion stands; the notes now cite these cuts.
3. **The blot on chip 1's clean shot** is wider than the notes had it: about (19054-19680, 10017-10645), over the
   ring's whole width and D2's strip C junction (`px.py row 10300 18980 19680 50 metal,acid,acid1b`: the clean shot
   9-57 from x 19130 to x 19680, chip 2's metal and stripped shots plain). The notes' text and Ambiguity 24; corrected.

No geometry changed (`git diff 6d96d590 -- trace/padring.txt` is empty). `tools/t.sh padring sameconn.py 6d96d590`:
connections identical. `.venv/bin/python tools/sameconn.py 6d96d590`: connections identical.

Round 7: no findings that change a connection.

### Round 8: full review of run 6's batch (2026-12-19 04:17 +0000)

One fresh agent (Claude Fable 5.2), a full review of the batch of five pieces (`ringt`, `vcct`, `vccw`, `b6634`,
`capck`) at commit c17149dc; images in `cache/scratch/padring/review-8/`. Told to suspect: in `capck`, whether the
large region is diffusion and one piece, the leg under the two thin metals and the band, the three contacts, a
contact of any crossing metal, a poly anywhere on the outline, the tongue, the arm's join to `inrow`'s pad, the
island (a contact to the gate, anything leaving it), the contact (14321,18643); in `vccw`, the line x 5456-5460
across the band at the tab, the corner, the east end; in `vcct`, the leg and its corners, the join at x 17700, the
west end against the VSS pad's metal, every meeting with a `pads_out` piece, `eof`'s leg; in `ringt`, the inner
corner, breaks, anything else on the south edge; in `b6634`, the two ends.

Checked by it and found correct (3.2-6.4x in four shots, text maps, `padring_runs.py`, `padring_xlines.py`,
`px.py`): `capck`: one L diffusion, no edge line at x 14240; the leg continuous under both metals and both gaps;
three foot contacts (rings in both metal shots, pits in chip 2's stripped shot, specks in the clean shot); no contact
on any of the five thin metals; cuts 13-15 px outside the whole outline with no poly; the arm on `inrow`'s pad poly
(the clean shot alone: Ambiguity 30); the stem across the whole box; the contact (14321,18643); no contact from the
island to the gate (no hole in the clean shot or chip 2's stripped shot, against the pad (14391,18533)); the island's
closed outline; the extraction. `vccw`: tab, corner, strip, east end; the line x 5456-5460 is the box's edge beneath.
`vcct`: no crossing line at any junction or in the leg, only `eof`'s leg joins, the east end free. `ringt`: no
crossing line; only the ten strips and `amrs`'s plane on the south edge (a blob of chip 1 at x 18905-18930 lies where
chip 2 has debris out of focus; chip 2's stripped shot is plain there); nothing on the east part's west edge.
`b6634`: both ends. Not checked by it: the die edge's stripes; the top band outside the five pieces.

Findings:

1. **A poly L in `capck`'s region that the trace left out** (y 18872-18893 from `clock`'s column west to x 14268,
   north to a free end at y about 18827). Confirmed (`s6_r8_L_m.png`, `s6_r8_L_c.png`, 4.4x; the cuts in the piece's
   write-up): the tracer had seen it on the survey views and taken it for `clock`'s. Drawn (two `P` lines). It crosses
   no diffusion and joins no named net. **Geometry only.**
2. **The notes' text on the band's west end**: "the plane ends at the line x 10513-10521" was a pit of chip 2; the
   plane's edge line is x 10545-10551 and the gap is bare in both chips. Confirmed (`padring_runs.py row 1800|1720
   10480 10620 --shot metal1`); the text is corrected, the trace is unchanged. **Geometry only** (a comment).
3. An observation outside the batch: the diagonal runs of `clock`'s VSS rail (north-east from about (13380,18820))
   and of `busb`'s VCC band are in no trace file; the VSS diagonal's edge reaches the diffusion's corner
   (13572,18623) with no contact (`review-8/c9_diag.png`). Seen there by the tracer too; into Not done.

After the fixes: `tools/t.sh padring sameconn.py c17149dc`: `connections identical`; `.venv/bin/python
tools/sameconn.py c17149dc`: `connections identical` (2537 nets, 5356 transistors, 0 errors, 0 warnings before and
after).

Round 8: no findings that change a connection.

### Round 9: full review of run 7's batch (2026-12-19 05:12 +0000)

One fresh agent (Claude Fable 5.2), a full review of the batch of three pieces (`clkw`, `rect`, `diag`) at commit
33201344; 30 images in `cache/scratch/padring/review-9/`. Told to suspect: in `rect`, each tab's join to its rectangle
(the line at the tab's foot, at a different y in each shot), each tap box's join to its bar and to the right bar,
a difference between the four, a contact of a crossing metal, a poly at a rectangle's edge, the `rs_b` tap box where
it stands 10 px west of its bar's end; in `clkw`, the arm's join with the cell's node metal, the poly under the VSS
rail, both contacts, the stub's join, the metal's north end, the spot (14457,18625-18640); in `diag`, all four ends,
the vertical side x 13732, the spot (13697,18456), blobs at the same place on both dies, what lies under the VCC one,
the diffusion's corner (13572,18623).

Checked by it and found correct (3-4x in two to four shots, text maps, `padring_runs.py`, `padring_hole.py`, a scan
of both polygons for pixels dark in both chips): `clkw`: the arm and the node's metal one metal (the line between
them 4-6 px on the plate's south edge, E's joint identical; chip 1 alone does not separate it from a free edge), no
contact on the plate, both contacts (ring, centre, hole), no ring or hole under the rail, the stub's join (row 18882
against row 18912) and its free end, the metal north at constant width to `inrow`'s, the spot on chip 1 only.
`rect`: all four taps and three tabs viewed (`rs_b`'s tab in part); each tap one poly with the bar named, the bar
ends measured on row 18511 (6-8 px of field between `rs_a`'s bar end and `rs_b`'s tap in three shots); all eight
contacts; each rectangle's top edge line open over exactly its tab's width in both chips (row 18581); no poly on any
flank; no contact of a crossing metal on either chip. `diag`: all four ends continuous; the lines at x 13750 and
x 13210 are poly edges under the bands; no contact on `rst_ck`'s row, at the diffusion's corner or at
(13697,18456); 40 px to the thin diagonals and 83 px between the two. The extraction: nets as claimed, nothing joined
through uncertain items. Not checked by it: what lies under the VCC diagonal beyond the absence of edge lines in both
metal shots; `busb`'s, `trunks`' and `inrow`'s own geometry.

Findings:

1. **A spot (13710,18173) on the VCC diagonal, dark in both chips**, where the notes said the blobs lie at different
   places on the two dies. Confirmed (`px.py row 18173 13696 13724 2`; `padring_hole.py`: no ring, no hole). The
   notes' sentence is corrected and Ambiguity 37 added; the trace is unchanged. **Geometry only** (a comment).
2. **Metal x 13732-13745, y 18258-18278 in neither the polygon nor `inrow`'s band.** Confirmed (R row 18264: metal
   to x 13745; R col 13738: metal to y 18275): it is the foot of `inrow`'s band, which that file draws 20 px short
   (Ambiguity 36, extended; in the handoff as a proposal for `inrow`). The trace is unchanged. **Geometry only.**
3. A remark: chip 1's metal is damaged where the VSS diagonal meets the rail; the join rests on chip 2 and the clean
   shot. Into Ambiguity 35.

No fix touched the trace: `tools/t.sh padring sameconn.py 33201344`: `connections identical`; `.venv/bin/python
tools/sameconn.py 33201344`: `connections identical` (2537 nets, 5356 transistors, 0 errors, 0 warnings before and
after).

Round 9: no findings that change a connection.

## Not done

Both supplies' rings are drawn and all pads and node wires. What is left in the package's bands:

1. **The poly row under the rail's corner** (y 18940-18958, x 17590-17830) and the two metals of `trunks` that
   cross the RS and CS gate polys (y 18610-18628, y 18650-18672): theirs, not followed here.
2. **The VSS band at the core's foot between x 2607 and x 2845** (y 18773-18826), where it runs into the foot of
   `mal`'s VSS rail: not drawn, because `mal`'s copy m13 of `ral`'s cell draws its VCC rail piece 60 px too long
   (`trace/mal.txt:20`: metal 2788-2836 down to y 18793; the VCC band's south edge is y 18733). The rails want taking
   out of `ral`'s cell, or the cell a short variant for that copy; then `M 2607,18773:2850,18826` joins the band to
   the rail. And `mal`'s VSS rail above y 18337 (separate copies' pieces) is not followed to a ring.
   **Done 2026-12-22 (`mal` run 3)**: both rails are out of the cell and drawn once, and `M 2606,18773:2850,18826` joins the band to
   the VSS rail, which is one metal from y 7938 down; north of y 7938 it is `tla`'s and `ur`'s, on the ring's piece by drawn metal.
3. **The die edge's stripes** (y 110-277 along the top, x 103-277 down the west side, y 20716-20860 along the bottom,
   x 19530-19690 up the east side; Ambiguities 12, 17, 21): not read. A dark line across the top ring's metal at
   y 272-277 is its drawn north edge.
4. **The alignment marks**, at 745-930 x 808-995, at 745-933 x 20030-20250 and at 18859-19067 x 20063-20249 (a
   nested L in several layers, joined to nothing): not drawn.
5. **Two thin metals that cross `bl0_w14308`'s row**, x 2361-2383 and x 2404-2427, in no trace file at y 14600-14740
   (`tools/follow.py 2372 14650 N|S`: y 13088 to 15070; `2415 14650 N|S`: y 13742 to 15314): wiring along the left
   array's west edge (`larr`'s or `mal`'s), not this package's.
6. **`dpad`'s ground strips are drawn short of the ring and narrower than their metal** (C to x 19150, 47 px high;
   I' to x 19090, 50 px high): joined by this file's necks; the cell could draw them to x 19185 at 60 and 78 px.
7. **Three uncertain supply items of `trace/clock.txt`** (`?C 12465,19945`, `?M 12300,19932:12640,19990`, `?M
   12650,19150:12900,19420`) stand where run 4 drew the band, a strip's foot and its contact firm: they can go, with
   the two `vcc` labels that sit on them moved onto `clock`'s own strips (`clock`'s file; not done here because the
   file must still extract by itself).
8. **The top band's other contents** are other packages': the die marking (11150-14700 x 2150-3050) and the test
   structures (15000-17500 x 2400-3600) are `teststr`'s; `tlb`'s band west of x 7240.

Done in run 7 and no longer here: CLK's node wire, the four rectangles x 15349-16410, the two diagonal supply metals,
`pads_in_top`'s rail ends (read: as drawn but for 9 px of width).

What to take next: items 3 and 4, which need a decision on whether the die edge's stripes and the marks are drawn at
all (they join nothing); item 2 once `mal`'s rail piece is corrected. Nothing else in the bands is known to be undrawn:
the package is done but for these.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Not done, item 5 (two thin metals x 2361-2383 and x 2404-2427 across `bl0_w14308`'s row, "in no trace file"): drawn since `larr` runs 5-6: source lines of the MA
  stages, which pass over the row without a contact (seen by the coordinator, 2026-12-19).
- Item 2 (240 px of VSS band, `mal`'s copy m13) has a Queue row, `mal` (continue). Items 3 and 4 (the die edge's stripes, the
  alignment marks) are to be drawn, last, in the Queue row `teststr` (decided by Tom Seddon, 2026-12-19).
- Geometry in other files, proposed and not changed: `trace/pads_out.txt`'s RA2 band piece stops 67 px short of the band's east end (x 18552; drawn here);
  `trace/amrs.txt`'s `M 9383,690:10600,1645` ends at x 10600, its metal at x 10660; `trace/pads_in_top.txt`'s supply rail is y 2006-2061 (drawn 2004-2052).

## Corrections (coordinator, from the handoff of `teststr` run 4, 2026-12-22)

- **The ring's metal runs on about 100 px past the edge drawn here** (Ambiguities 5, 12, 16, 17 and 21; the review lines that let 12 and 21
  stand): the dark line at y 272-277 (west x 274, south y 20712, east x 19529) is the inner edge of a band under the metal, and the metal's
  own edge is at y 174, x 173, y 20815, x 19633. The bright smooth stripe outside that is the scribe lane.
- Ambiguity 12's guess is right in substance: the cream band with specks is a contact window in which the ring's metal lies on an active
  area, all the way round the die. Evidence: `notes/blocks/teststr.md`, "The die edge"; what stays uncertain is AMB-079.
- Not done, items 3 and 4 (the edge's stripes, the alignment marks): done by `teststr` (runs 2 and 4). The metal's outer part is in
  `trace/teststr.txt`, not here; this file's seven ring pieces are left as drawn (coordinator, 2026-12-22: the two overlap by 5 px on one net).
