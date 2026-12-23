# lc2: left-centre random logic, middle strip (x 4400-6450, y 8067-9233)

## Status

True after run 14 (2026-12-23 09:30 +0000, Tom Seddon's session, an unattended run; Claude Fable 5.2). One
Status and one Not done: each run rewrites them. What stood here for runs 1-10 is at the end of the file ("Record: the
status texts of runs 1-10").

- **What is here** (x 4400-6450, y 8067-9233; 78 transistors in this file): latches B and C (each two units, copies of
  `tl1_ub` and `tl1_ua`), latch D's lower unit (`tl1_ua`; the upper unit is `lc1`'s: the latch makes `lc_step`), the inverter
  below latch C (a copy of `tl5_inv`), the gate column south of latch B (an inverter and an AND-OR-INVERT), gate 9 of `lc1`'s
  column, the west gate cluster (two toggle flip-flops, the third and fourth stages of the five-stage ripple counter: the
  cell `lc2_ff` and its turned copy), the staircase of metals west of latch B, the bus fields and the through lines. In the
  strip `eof` drew or re-read the thin metals x 5626, 5756 and 5974, and `ur` the metal x 4425-4439 at the west edge and
  the VSS diffusion under tracks A, B and C (`trace/ur.txt`, its run 5, piece C).
- **The strip is traced.** No `?` item is in this file; nothing in the strip is known to be undrawn but one ringed box
  inside a poly block that joins nothing either way (Not done 2). What is uncertain is two ties of other packages'
  cells at their copies here (Not done 1).
- **Run 14** (section "Run 14"; Re-read item R16): every gate and diffusion of this file that lies in the open was
  re-read in the two chip-2 shots (`tools/wl_open.py`, `tools/wl_edges.py`, views at 2-5.5x): gate 9, the gate column
  south of latch B with its two loads, the flip-flop cell `lc2_ff` at the master and at the turned copy, the stack south
  of the copy. **Every connection is as drawn** (review round 23: no finding changes a connection). Six shapes
  changed, sizes only: the "plate's bar" on the upper load's strip is not poly (the load is 29/39, drawn 30/60); row
  1's channel begins at x 5640 (W 68, drawn 58); node B has a notch of field west of the rail; gate 9's tie box lies
  8-12 px further south and its drain band ends at y 8123 beside it; and the "dead-end tab" east of the rail in the
  stack south of the copy is the column of `lc3`'s stage E4, which runs on south under the gate (from the review).
  The cell `lc2_ff` is unchanged.
- **Run 13** (section "Run 13"): node D's output box and its poly stub are drawn (Ambiguity 9: a buried contact that
  joins nothing new); the gate of K3 is read from the edge lines that cross its poly, at all four placements of
  `lc2_ff` (Ambiguity 15 closed: it was inferred); `rst_ck`'s metal has no contact on latch C's data poly (Ambiguity 3
  closed, by the three stripped shots against the pad 40 px east) and is one metal through its east turn (Ambiguity 5
  closed); the diffusion under tracks A, B and C is `ur`'s drawing (Ambiguity 13 closed); the "strip under the VCC
  rail" of the old Not done is field. No net changed.
- Runs 11 and 12 (re-reads of T1's last stretch, the inverter's output box, five load ties, the five `?D` of `lc2_ff`):
  sections "Run 11", "Run 12".

```
lc2_w8552, lc2_w8725, lc2_w8298, lc2_w8692 (the flip-flop: K1-K4)      firm since run 12 (K2, K3 before)
lc2_w8992, lc2_w8914, lc2_w9034, lc2_w8862 (the turned copy)           firm since run 12
lc2_w8907 = NOT lc1_w7170                                             firm since run 11 (the ripple counter's clear)
lc2_w9125 = NOT( lc2_w9034 & lc2_w9079 | lc2_w9210 & r10_b5_q )      firm since run 11; lc2_w9185 (old name) is the same net without a ? item
lc1_w7928 = NOT( ck_out & lc1_w7780 | lc1_w7040 )                     firm since run 11 (latch D, lower unit)
lc1_w7862 = NOT lc1_w7780      rst_cnt = NOT lc1_w7990      lc2_w8532 = NOT eof_w16213      lc2_w9005 = NOT tl3_w3982      firm
lc2_w8688, lc2_w8822 (latch C)                                        firm since run 12 (both ties read at their own places)
lc1_w7733, lc2_w8215 (latch B); tl4_w4068 = NOT lc2_w8822             marked: the cell's ? tie at latch B's upper unit and at the tl5_inv copy (Ambiguity 18)
```

- The same cell's equations at `lc3`'s E4 and `eof`'s `s3` are firm with it (`lc3_w9644`, `lc3_w9696`, `lc3_w9774`,
  `lc2_w9210`; `eof_w9332`, `eof_w9472`, `eof_w9505`, `lc2_w8475`); of the counter's five stages only `lc3`'s folded
  stage B0 has marked equations left (`lc3_w10123`, `lc3_w10210`: `lc3`'s own items).
- Full extraction with every trace file (run 14): 2,564 nets, 5,418 transistors, 0 errors, 0 warnings.
  `tools/openports.py --prefix lc2`: no open end.


## Inventory (from `cache/scratch/lc2/survey.png` 0.62x, `sv_[abcd]_[am].png` 1.25x; coordinates +-20)

| Where | What | State |
|---|---|---|
| x 4400-4640, y 8067-8200 | `urch`'s five tracks (nested corners) | drawn by `urch` |
| x 4480-5330, y 8380-9160 | west gate cluster: rails at x ~4760, ~4930, ~5110 (which supply: not read), many horizontal poly rows with pads at x 4480-4560 and x 5230-5330, loads at x 4850-4900 and 5010-5060 | not traced, not tried at more than 0.62x |
| x 4450-5350, y 8180-8330 | horizontal poly rows / metals above that cluster with pads at x 4500-4530 and 5130-5220 | not traced |
| x 5200-5600, y 8067-9233 | vertical bus (metals and polys), staircases at y 8380-8480 and y 8700-8780 | not traced |
| x 5590-5895, y 8055-8560 | **latch B**: `tl1_ub` + `tl1_ua` upside down (below) | **traced** (`trace/lc2.txt`) |
| x 5840-6275, y 8525-9030 | **latch C**: `tl1_ub` at 3352,3999 rot=180 and `tl1_ua` at 3352,4439 rot=180 (latch B turned left-right), rows and pads east | **traced** (`trace/lc2.txt`), not reviewed |
| x 5836-6230, y 9040-9150 | **the inverter below latch C**: `tl5_inv` flipped top to bottom (`@inst tl5_inv 933,4239 mx=5082 rot=180 o=5082,4848`, findcell 0.86); its output on the thin metal x 5967-5981 | **traced** (run 4) |
| x 5887-6142, y 8067-8290 | **latch D's lower unit**: `tl1_ua` at 3351,3703 rot=180 (the upper unit is `lc1`'s copy of `tl1_ub`); VSS rail x 6015-6063 | **traced** (run 3) |
| x 5545-5848, y 8880-9256 | **the gate column south of latch B**: the inverter that makes latch B's data (row y 8948) and an AND-OR-INVERT gate (rows y 9034, 9079, 9166, 9210) on one diffusion column x 5620-5756 under the VSS rail and the two thin metals; loads east (plates (5798-5837, 8887-8972) and (5795-5831, 9060-9146)) | **traced** (run 5, corrected by review round 5) |
| x 6140-6490, y 8067-8560 | bus field east of the latches: seven vertical metals from the north (x 6168, 6212, 6256, 6297, 6341, 6431, 6471), two horizontal metals (A y 8250-8268, B y 8292-8310), three poly cross-unders, ten pads | **traced** (run 3) |
| x 6150-6450, y 8560-9233 | metals running diagonally south-west to north-east (x 6250-6450), pads at (6145,8725), (6145,8860), (6130,9080) | not traced |

`findcell` (clean shot, --region 4400,8067:6450,9233, --min 0.5), all hits:
`tl1_ua` (2535 4340 2790 4590): 3059,3963 mx=2662.5 rot=180 (0.82); 3351,4439 rot=180 (0.68);
3351,3703 rot=180 (0.68). `tl1_ub` (2535 4590 2790 4780): 3059,3523 mx=2662.5 rot=180 (0.85);
3352,3999 rot=180 (0.76). `tl1` inverter: 3306,4809 rot=180 (0.73); 3059,4663 (0.59).
`tl1` NOR (2535 3558 2842 3742): none. `tla` in3 (2840 5120 3070 5290): 2711,3439 mx rot=180
(0.50, not a copy by eye). `tla` in1: 2018,5006 mx=3970 rot=180 (0.79); 1774,4837 mx=3970 (0.53).

## Latch B (x 5590-5895, y 8055-8560): traced

`tl1`'s pair of units upside down: `@inst tl1_ub 3059,3523 mx=2662.5 rot=180 o=2662.5,4685`,
`@inst tl1_ua 3059,3963 mx=2662.5 rot=180 o=2662.5,4465` (findcell, clean shot, 0.85 / 0.82).
The copy maps master (x, y) to (x + 3059, 12893 - y). Overlay `ov_c.png` (2.5x clean shot, all
of the latch) and the earlier `b_ov_a.png`, `b_ov_m.png` (2.6x), `b4_1a.png`..`b4_3a.png` (4x
clean): every outline lies on a feature within about 5 px.

```
lc2_w8532 = NOT eof_w16213                                              FIRM
lc1_w7733 = NOT( eof_w16213 AND clk_lc  OR  lc2_w8215 )              DEPENDS (tl1's ? load tie)
lc2_w8215 = NOT( rst_c  OR  clk_lc AND lc2_w8532  OR  lc1_w7733 )  DEPENDS (tl1's ? load tie)
```

A latch open while the enable `clk_lc` is high: data `eof_w16213`, clear `rst_c`
(forces `lc2_w8215` low, so `lc1_w7733` high), outputs `lc1_w7733` (Na, taken west) and
`lc2_w8215` (Nb, not taken out: see (a)). Transistors (extraction): t129-t139 at
(5630-5808, 8132-8472); widths are the cell's (W/L 72/18 and 81-83/19-21 for the series
gates, 35-43/18-22 for the single pull-downs, loads 26-28/50-53).

What the copy has of its own (drawn by hand in `trace/lc2.txt`), and how each open item of the
survey was settled:

| Item | Reading | Seen |
|---|---|---|
| (a) the box (5603-5628, 8198-8228) on Nb | **no row leaves west**: the poly on the box is a stub with a closed rounded end at x ~5592 (dark outline x 5590-5598), as `tl5`'s latch b; the cell's poly (from x 5599) covers it, nothing more drawn | `px.py col 5585 8150 8460 4 acid`: poly (orange, red-green 40-55) on y 8162-8178, 8248-8264, 8336-8352, 8380-8394, 8424-8438 and **field (154/147/96) all through y 8186-8238**; `px.py row 8215 5570 5650`: dark edge 5590-5594, box from 5600 |
| (b) the six rows west of the cells (x < 5599) | enable y 8165-8185 to pad (5558,8169) and y 8383-8401 to pad (5558,8386), both on the metal x 5550-5571; clear y 8247-8266 to pad (5472,8254); Na y 8334-8354 to pad (5514,8341); data y 8423-8441 to the L-shaped pad (5558,8450); the Nb box: no row | `w4.png` 3.9x clean shot and chip-2 metal side by side (x 5450-5620, y 8150-8470): each row orange without a break from the cell to its pad, each pad a ring with a bright centre in the metal shot and a green speck on salmon in the clean shot; the column profile above |
| (c) gate widths | the cell's (profiled in `tl1`); here the rows' east ends were profiled along y 8128, 8178, 8259, 8392, 8432 (`px.py row`, chip-2 stripped, x 5596-5776): orange to x ~5710, the gap's edge lines at 5716-5728; the clear gate's row orange to 5638, edge 5644, poly again 5650 (ends ~5655, past the column's edge 5647) | weak: the stripped shot is noisy under the rail; the copy's widths are not measured independently |
| (d) dark vertical feature x 5722-5740, y 8040-8120 | **not poly**: two dark edge lines at x 5724 and 5740 with a lighter middle (144-171/125-157/88-99 at y 8075; 168/141/109 at y 8104 on the strip), never orange (poly is 174/134/70 with low blue); the etch lines beside the metals, as the survey thought | `px.py row 8075` and `row 8104 5700 5760 4 acid,acid1b` |
| (e) thin metal x 5801 and its pads | metal x 5790-5813 continuous from the ring at (5802,8188) to the ring at (5802,8393), bare ground north of y 8168 and south of y 8410; pads salmon boxes x 5785-5825, y 8170-8205 and y 8375-8410 in the clean shot with green specks; contacts moved 2-4 px to the rings | `tm5801.png` 4.8x, chip-2 metal, chip-1 metal, clean shot |
| (f) enable metal | x 5550-5571, bright without a break from y 8030 to the upper pad's ring (y 8150); drawn from the region edge y 8067 to the lower pad, where it ends (rings and dark y 8395-8443, bright metal again from y 8475: the data pad's own metal, going south) | `px.py col 5560 8030 8160 10 metal,metal1`, `col 5560 8395 8530 8`; survey `j_data_m.png` 5x |
| (f) clear, Na, data metals | drawn only over their pads (stubs); they run on, not followed | `bm.png` 2.4x metal |
| (f) rails | VSS x 5659-5705 (the stack's VSS boxes and contacts (5680,8088), (5687,8283), (5677,8475) under it), VCC x 5840-5890 (the loads' boxes; long contact ring x 5845-5870, y 8255-8350, drawn as `C 5857,8302 s=24x95`; ring (5862,8446) in the cell): which supply **by structure only** | `bm.png`, `ov_c.png` |
| the copy's own VSS box above the stack | D 5659-5714, 8062-8115, contact (5680,8088): ring in the rail, speck in the clean shot | survey `b4_1a.png`, `b4_1m.png` 4x |

Rings and boxes in the latch with no drawn item of their own: the rounded outline x 5585-5600,
y 8195-8235 (the Nb stub's end, above); the poly L at x 5850-5900, y 8510-8560 south-east of
the cell (not the latch's, not followed).

## Latch D's lower unit and the bus field east of the latches (run 3): traced

Views in `cache/scratch/lc2/` (this machine): `d1_a.png`, `d1_m.png` (2x, every package's trace), `d2_a.png`,
`d2_m.png` (4x, the unit with the copy outlined), `e1.png` (3.8x, the field's top, metal over clean), `e2.png`
(4.6x, four shots), `e3_m.png`, `e3_a.png` (3.6x, the field's lower part), `e4.png` (3.8x, the strip's east edge),
`e5.png`, `e6.png` (the poly under the VCC rail), overlays `o1_m.png`, `o2_a.png`. Every measurement with its
command is in `cache/scratch/lc2/survey.md`.

**The unit** (x 5887-6142, y 8067-8290) is `tl1_ua` turned 180 degrees, `@inst tl1_ua 3351,3703 rot=180
o=2662.5,4465` (the placement `lc1`'s notes gave; master (x, y) -> (8676 - x, 12633 - y)). On the 4x overlay
the two stack gates lie on the rows y 8118-8135 and y 8161-8180, the VSS contact on the ring (6056,8213) under
the rail, the load plate on the plate x 5904-5954, the inverter's gate on the poly that turns south from the
data row. Its own wiring, drawn by hand:

| Item | Reading | Seen |
|---|---|---|
| `lc1_w7928`'s thin metal x 5918-5932 | on south from `lc1` to a pad with a contact (5927,8131) on the unit's load plate; ends there | `textmap.py 5900 8090 5960 8160`: dark ring with a bright centre in both metal shots, a hole of `g` in the clean shot; no bright metal south of y 8144 |
| the node's row (the poly on the buried contact of the node's east box, the cell's stub) | east along y 8075-8092 under five metals, no pad, to x 6415; north along x 6401-6415 out of the strip at y 8067 | `e1.png`; `px.py col 6276` and `col 6385` (orange in the chip-2 stripped shot at y 8078-8090), `px.py row 8050 6385 6425` (poly x 6403-6412); the dark dots on it at x 6190, 6234, 6276, 6321 lie in the gaps between the metals and have no ring (trap 2) |
| enable: gate 2's row | east to a pad (6212,8128) **in the run** of `ck_out`'s metal x 6203-6221, which goes on south and turns east along y 8250-8268 (metal A) out of the strip | `textmap.py 6180 8090 6330 8200`: ring, bright centre, `g` hole; bright metal on both sides of the pad; `tl5_tracks.py v 6212 8060 8275`, `h 8259 6195 6462` (A begins at x 6206: bare ground between it and the metal x 6168) |
| data: gate 1's row (also the inverter's gate) | east under the metals x 6168, x 6212, x 6256 to the pad (6297,8170) where `lc1_w7780`'s metal ends | the same text map: ring, centre, hole at the pad; under the three metals the clean shot has poly values and no hole, and the metals no ring; `px.py col 6150`, `col 6240` |
| VSS rail x 6015-6063 | one metal from `lc1`'s piece (y 8067) to latch C's (y 8530) | `tl5_tracks.py v 6039 8060 8540`: no stretch without metal longer than 21 px (the rows and boxes under it) |

**The bus field** (x 6140-6490, y 8067-8560), wiring only. Seven metals come down from `lc1`'s strip:

| Metal | What it is | Where it goes |
|---|---|---|
| x 6159-6177 | **latch C's enable `clk_lc`** | one metal from y 8067 to latch C's two pads (`tl5_tracks.py v 6168 8060 8590`: only the 8-12 px bars where rows pass under it; no hole); at y 8292-8310 a branch east (metal B), a T with no dark line across the join (`h 8301 6155 6462`), out of the strip at x 6450 |
| x 6203-6221 | `ck_out`, latch D's enable | through latch D's pad, then east as metal A (above) |
| x 6248-6264 | `rst_c`, latch D's clear | ends on a pad (6254,8214); a poly cross-under x 6247-6270 south beneath A and B to a pad (6256,8344); a metal x 6246-6266 south from it, continuous to latch C's clear pad (6257,8731) (`v 6256 8325 8750`). **Latch C's clear is `rst_c`** |
| x 6287-6307 | `lc1_w7780`, latch D's data | ends on the data row's pad |
| x 6332-6350 | `lc1_w7170` | ends on a pad (6341,8214); poly south under A and B (x 6333-6357), west along y 8462-8485 under the metals x 6256 and x 6168, down a link x 6078-6096, west along y 8506-8523 under the VSS rail and the thin metals, south under the VCC rail (x 5859-5877, salmon in the clean shot to y 8652: `px.py col 5868`) and west again from under it along y 8634-8652. Drawn to x 5835; **it runs on west** (`tl5_tracks.py rows row 5560 5900 4 8642`: poly to x 5560 and beyond) |
| x 6422-6440 | `rst_ck` | lies on the poly of the next line from y 8117, turns east at y 8163-8181 and leaves the strip. Not on anything here (Ambiguity 3) |
| x 6462-6480 (20 px east of the strip) | **latch C's data `tl3_w3982`** | ends on a pad (6470,8127); its poly goes west 25 px and south (x 6420-6443) under A and B to a pad (6429,8386); a metal south, south-west on a diagonal and west along y 8508-8528 to a pad (6298,8516); a poly link west to a pad (6212,8516); a metal x 6202-6222 south to latch C's data pad (6214,8906) (`v 6212 8500 8925`, `h 8518 6285 6415`, `v 6430 8375 8505`) |

The ten pads: each has a dark ring with a bright centre in both metal shots. Six have a hole of `g` in the
clean shot ((5927,8131), (6212,8128), (6297,8170), (6429,8386), (6298,8516), (6212,8516)); four do not
((6254,8214), (6256,8344), (6341,8214): centre values 1-3 against 5-8 around; (6470,8127): a red centre), and
were read in the chip-2 stripped shot, where each has a pit in the poly (`textmap.py ... --acid` on each).
No metal has a contact where it only crosses a poly: A and B over the three cross-unders, the metals x 6168,
x 6212 and x 6256 over the rows (no ring, no widening; the clean shot's colour under A and B drifts from cream
to yellow to red from one poly to the next, trap 15, and is not used).

## The inverter below latch C and its thin metal (run 4): traced

Views: `f1.png` (2.6x, clean over metal), `f2.png` (3.1x, the copy outlined), overlays `o3_m.png` (2.75x), `o3_a.png`
(3.1x); measurements in `cache/scratch/lc2/survey.md`.

**The inverter** is `tl5`'s cell `tl5_inv` flipped top to bottom (x' = x + 933, y' = 13935 - y): on the overlay the VSS
contact lies on the ring (6047,9051) under the rail, the gate on the row y 9072-9093, the plate on the plate
(x 5903-5950, y 9080-9140), the node's box on the ringed box (6094-6138, 9105-9141), the tab on the ringed blob
(5925-5950, 9050-9080). Drawn by hand:

| Item | Reading | Seen |
|---|---|---|
| the load's VCC box | diffusion x 5840-5896, y 9066-9144 under the VCC rail, one long contact (5858, 9062-9148) | `px.py row 9104 5826 5905`, `col 5850 9050 9160` (tan between dark edges); `tl5_tracks.py v 5858 9050 9150`: ring ends at y 9062-9084 and y 9127-9149 in both chips, a hole 52 px long in the clean shot |
| the rails | VCC x 5840-5890 on south through the strip's edge (metal to y 9245); VSS x 6015-6063 ends at y 9176 | `v 5865 9030 9245 --half 10`, `v 6039 9030 9200 --half 10` |
| input | latch C's Na metal: x 6250-6262 south from its pad to y 8958, west along y 8946-8958, south on x 6205-6220 to a pad (6211,9082) at the east end of the gate row: **the input is `lc2_w8822`** | `textmap.py 6196 8922 6277 8972`: one bright L in both chips, no dark line across either corner; `v 6213 8880 9100`: **no metal for 35 px (y 8911-8945) between latch C's data pad and this metal's start**, so it is not the data metal, which shares its x; pad: ring and hole (`h 9082 6140 6235`) |
| output | the cell's output poly east to a pad (6168,9124), the end of the thin metal | `v 6169 9100 9225`: ring, hole at y 9124; `h 9126 6130 6195` |
| the thin metal | from the pad south on x 6162-6176, west along y 9205-9219 round the VSS rail's end, north on x 5967-5981 to y 8067 and on into `lc1` | `h 9212 5960 6185`: no break; `tl5_tracks.py h Y 5945 6005 --half 1` at ten heights from y 8170 to y 9150: metal at x 5966-5981 in every one; `v 5972 8060 9215`: the stretches without metal in both chips are 8-15 px (edges underneath) except three (Ambiguity 6) |

## Latch B's clear and output, and the west end of `lc1_w7170` (run 4, piece F): traced

Wiring only. Views `g1_m.png`, `g1_a.png` (1.9x, every package's trace), overlay `o4_m.png` (2x).

| Wire | Reading | Seen |
|---|---|---|
| latch B's clear | `lc1`'s metal x 5466-5486 (`rst_c`, drawn by `lc1` to y 8067) runs on south to the clear pad (5472,8254): **latch B's clear is `rst_c`** | `tl5_tracks.py v 5476 8055 8262`: metal without a break to the pad's ring (y 8234-8257), hole at y 8255; `follow.py 5474 8100 S` ends at the pad |
| latch B's output Na | the metal x 5508-5524 runs north from the pad (5514,8341) out of the strip; the clear's row passes under it without a contact | `v 5516 8055 8350`: two 8 px bars at y 8241-8249 and y 8265-8273 (the row's edges), no hole; the ring at y 8321-8338 |
| `lc1_w7170` | the row y 8634-8652 from under the VCC rail west under five metals (no pad, no hole) to a pad (5428,8648) **in the run of** a metal x 5421-5437 (review round 3). North the metal passes a pad (5428,8516), turns west along y 8468-8484 and north on x 5379-5391 (drawn to y 8440); south it runs through the strip's edge with a third contact (5429,8994), whose pad's poly goes north to the row y 8939-8958: **the first gate row of the column south of latch B is `lc1_w7170`**. Poly west from the pad (5428,8516) along y 8509-8526 (drawn to x 5400; `tl5_tracks.py rows row 5150 5445 4 8515`: poly to x 5150 and beyond) | `h 8643 5420 5845`: the only hole is the pad's; `v 5429 8500 8660`: metal between the two rings; `textmap.py 5404 8626 5452 8666 --acid`: ring, bright centre and green hole at the lower pad; `textmap.py 5398 8494 5452 8536 --acid`: at the upper pad a ring with a bright centre in chip 1, a weak centre (6-7) in chip 2, no green hole, a pit in the chip-2 stripped shot |

## The gate column south of latch B (run 5, piece G; corrected by review round 5): traced

Views `h1_a.png`/`h1_m.png` (3.2x), `h2`-`h13`, `k1.png` (3.5-6.5x, the clean shot, both chip-2 shots, the second
chip-1 stripped shot), overlay `o8_a.png` (2.9x, the whole column as now drawn); the reviewer's images in
`cache/scratch/lc2/review-5/`; every measurement with its command in `cache/scratch/lc2/survey.md`.

**Structure.** A column of diffusion x 5620-5756 lies under the VSS rail (x 5665-5711) and under the two thin
metals beside it (x 5618-5634 and x 5749-5763). Five poly rows from the west cross it; `tools/railprof.py 5662 5702
8880 9240` and `9195 9320` give the stack under the rail:

| y | What | Net |
|---|---|---|
| 8913-8936 | drain A (a band; narrow arms west to its contact box and east to the upper load) | `lc2_w8907` |
| 8939-8958 | row 1 (ends, rounded, at x 5722; channel x 5640-5708: corrected 2026-12-23, run 14, it read x 5650-5708) | `lc1_w7170` |
| 8962-9027 | node B (west of the rail only a strip y 8962-8982 below row 1, then a notch of field to y 9005: run 14, 2026-12-23): one long contact under the rail (ring, bright blobs and green pits: `textmap.py 5660 8960 5722 9030 --acid`) | `vss` |
| 9024-9044 | row 2 | `lc2_w9034` |
| 9046-9066 | node C: the middle of the series pair of rows 2 and 3; nothing on it | (internal) |
| 9068-9090 | row 3 | `lc2_w9079` |
| 9092-9156 | **node D: no contact** (`textmap.py 5660 9088 5722 9162 --acid`: both metal shots plain bright over it, the clean shot one value, no ring, no pit); its diffusion runs east into the lower load's strip (`px.py row 9120`: tan without a break from x 5744 to x 5770) | `lc2_w9125` |
| 9156-9176 | row 4, with a pad (5560,9166) in the run of the metal x 5550-5568 | `r10_b5_q` |
| 9178-9198 | node E: the middle of the series pair of rows 4 and 5 | (internal) |
| 9200-9220 | row 5 | `lc2_w9210` |
| 9227-9282 | node F: one diffusion on south to the VSS contact (5680,9264) of `lc3`'s upper inverter | `vss` |

So row 1 with drain A and node B is an inverter, and rows 2-5 with node D are an AND-OR-INVERT gate: node D is
pulled low through rows 3 and 2 to node B, or through rows 4 and 5 to node F. Rows 2 and 3 end separately at
x 5768, as do rows 4 and 5 (`px.py row 9034`, `9056`, `9079` in `acid1` and `acid`; the reviewer's
`b1_rows23_east.png`). East of x 5710, below drain A's east arm, is field (`px.py col 5730`).

**The thin metals.** One contact: (5622,8910), the west thin metal on drain A's west box (`textmap.py 5602 8880 5650
8960`: ring y 8890-8937, centre y 8907-8913, the metal again from y 8940; a pad, a cream box, a pit). The pad lies
in the run of the metal: north it is latch B's data wire (from the pad (5558,8450) south, east along y 8607, south
on x 5626), south it runs on through the strip's edge into `lc3`'s `eof_w16213`. **No other contact of either thin
metal in this column.** The first drawing had four more, on nodes C and E and on drain A's east arm, read from a
bright stretch between two dark bars and a greenish patch in the chip-2 stripped shot; the reviewer showed that the
same signs are there wherever these metals cross a 20 px band (node D, where a contact is excluded), and that none
has a ring, a widened metal or a hole in the clean shot. The east thin metal therefore touches nothing here: it
comes from `lc1` through latch B (dim and 5 px west of its line there) and runs on into `lc3`'s `clk_w`.

**The loads.** Upper (the inverter's): drain A's east arm widens into a strip (y 8911-8940) under the plate
(x 5795-5838; corrected 2026-12-23, run 14: it read "under the plate's bar and the plate (x 5776-5837)", and the bar,
x 5776-5800, is bare strip) to the VCC box of latch C's cell, with a tail south (x 5762-5776) to a ringed box
(5757-5777, 8943-8972) on which the plate's foot lies (the tie, uncertain as in every load). Lower (the
AND-OR-INVERT's): node D's diffusion runs east as a strip (y 9104-9142) under the plate (x 5795-5831) to the VCC
box of the inverter below latch C; a tail north (x 5775-5791) to a ringed box (centre (5802,9053)) under the
plate's top bar (the tie; the mirror image, about x 5868, of the tie of the inverter below latch C).

**The AND-OR-INVERT's output.** Below the plate is a poly block (5797-5838, 9150-9198) with a second ringed box
(5813-5831, 9156-9178: a dark ring with a plain centre in both metal shots, green with a dark dot in the clean
shot, a pit in the chip-2 stripped shot). From the block a poly row runs east under the VCC rail (y 9176-9194) to
x 5940 and south on x 5924-5940 through the strip's edge (`tl5_tracks.py rows row 5790 5960 4 9184`, `rows col 9160
9270 4 5928 5936`). It is labelled `lc2_w9125` and joined to the plate, and so to node D, by one uncertain poly
(Ambiguity 8). Node D also has a box on its west lobe under the west thin metal (Ambiguity 9; drawn in run 13).

**Across the south edge.** `lc3`'s shapes begin at y 9255. Six items are drawn 23 px into `lc3`'s strip to meet them,
each seen without a break across y 9233-9255: the two rails, the two thin metals, the column (one diffusion
y 9227-9282 under the rail) and the metal x 5550-5568 (`tl5_tracks.py v 5560 9100 9320`: rings at y 9142-9187 and
y 9274-9293 with metal between: row 4's pad lies in its run). Two aliases recorded the joins: `lc3`'s label of the metal x 5626 was an alias of
`eof_w16213`; the wire `lc2` called w9166 is `r10_b5_q`. The east thin metal carries `lc3`'s name `clk_w`.

## The staircase of metals west of latch B (run 6, piece H): three lines traced

Wiring only. A bundle of metals comes from the north-west and steps east at right angles, each line one track at
a time (`b1_m.png` 1.1x, `b2_m.png` 3x, overlay `o9_m.png` 2.25x). Each leg was scanned with `tools/tl5_tracks.py v`
/ `h` (metal in both chips, holes in the clean shot); the commands and results are in `cache/scratch/lc2/survey.md`.

| Line | Path | Seen |
|---|---|---|
| row 4's metal, `r10_b5_q` | from `lc1` at x 5422-5438 south to y 8303; east to x 5475; south to y 8385; east to x 5518; south to y 8785; east to x 5560; south to the pad of gate row 4 (and on into `lc3`) | every leg without a break or a hole (`v 5426 8040 8306`, `h 8302`, `v 5474 8296 8396`, `h 8392`, `v 5517 8388 8792`, `h 8785`, `v 5561 8780 9150`: only the 8-15 px bars of the rows under it). It passes 26 px below latch B's clear pad and below its Na pad: bare ground between |
| `rst_n` | `lc1`'s metal M_c2 (x 5073-5093) south to y 8128; east along y 8120-8136 to x 5387; south to y 8340; east to x 5425; south to y 8430; east to x 5473; south through the strip's edge | `textmap.py 5062 8100 5160 8146`: the vertical ends in a dark bar y 8112-8118 (darker than bare ground: an edge underneath) and the horizontal starts flush with its west edge: an L; `h 8128 5076 5395 --half 5`: one 12 px dip; `v 5473 8425 9260`: no hole. A pad (5123,8080) beside the corner is on another metal: no metal between it and the horizontal (values 8-9 at y 8103-8112) |
| the fourth line, `lc2_w8907` (the line `lc2` called w8450 if Ambiguity 11's box is a contact) | a pad (5190,8258) (poly west from it), east along y 8251-8267 to x 5300; south to y 8439; east to x 5343; south to y 8520; east to x 5386; south through the strip's edge, with a contact (5386,8951) on a pad whose poly goes north under the metal and east as the row y 8898-8915 to drain A's box | `tl5_tracks.py h 8259 5150 5312`, `v 5300 8250 8446`, `h 8439`, `v 5343 8430 8530`, `h 8520`, `v 5386 8510 9256`: no break, one hole at y 8951; `textmap.py 5172 8236 5232 8282 --acid` (west pad: ring, centre, hole); `textmap.py 5362 8888 5416 8976 --acid` (the contact: centre in chip 1, hole 12 px, pit; the poly under the metal from y 8897 to y 8962); `tl5_tracks.py rows row 5360 5612 4 8907` (one poly x 5376-5612); `follow.py 5300 8300 S` (the metal runs on to y 9707 in `lc3`) |
| `lc2_w8474` (old name) = `lc1_w7170` | from (5385,8440) north to y 8385; west to x 5341; north to y 8214; west to the pad (5232,8214), which lies in its run; north to y 8172; west along y 8164-8180 to x 5037; north as `lc1`'s thin metal T1 | `v 5341 8208 8392`, `h 8386`, `h 8215`: no break; pad: `textmap.py 5196 8192 5262 8236 --acid` (ring, bright centre, green hole, pit; its poly leaves west along y 8205-8220); `textmap.py 5196 8150 5262 8204` (the metal y 8165-8180 turns south at x 5223-5238 into the pad); `h 8170 4960 5260` (metal x 5031-5241); `textmap.py 5016 8140 5074 8190` (an L at x 5031-5043); T1 above it is thin and dim (values 9-B, with dark bars where rows pass under it) and fails the metal test (`v 5038 8055 8190`), as `lc1` found |

## Gate 9 of `lc1`'s gate column (run 7, piece I): traced

The ninth gate of the column that `lc1` drew (its notes, "Inventory": VCC rail x 4755-4803, VSS rail x 4928-4980,
the column's build) straddles the strips' boundary. Views `n1.png` (3.3x), `n2.png`, `n3.png` (5.2x, clean and chip-2
stripped), overlay `o11_a.png` (3x).

| Item | Where | Seen |
|---|---|---|
| VCC contact box under rail 1 | (4758-4806, 8058-8132), contact (4777,8092) | tan box with specks in the clean shot, pitted in the chip-2 stripped shot |
| load | plate x 4808-4848, y 8045-8160, with a foot east along y 8132-8160 to a ringed box (4878-4905, 8115-8150): the tie | orange in the chip-2 stripped shot, nested outlines at the box in both shots |
| drain | a strip (4803-4866, 8060-8102) from the VCC box under the plate, then a band y 8102-8128 east under rail 2 to the output box | outlines in both shots |
| pull-down (131/21 after round 10: the diffusion is x 4910-5041, wider than the rail) | the gate row y 8071-8092 crosses the band's column under rail 2 (VSS contact (4955,8045) north of it, under `lc1`'s piece of the rail); the row runs from a rounded end at x 4893 east to `lc1_w7990`'s poly under the metal M_c2 (x 5072-5092) | `n2.png`: one salmon row into the poly from the north; 8 px of outline between it and the output's pad at x 5105 |
| output | box (5012-5043, 8108-8138; corrected by round 10), reaching under the thin metal T1 (no contact: review round 7); a row east along y 8118-8136 under `rst_n`'s horizontal metal (no ring, no hole) to x 5140; a neck north (x 5118-5132) to a pad (5127,8080) with a green centre; metal north out of the strip | `n2.png`; `tl5_tracks.py v 5127 7900 8100` (ring y 8059-8099, hole at y 8084); `follow.py 5127 8050 N` (the metal runs far north into `lc1`'s strip, to about (5669,6848)) |

Rail 1 is drawn on to y 8160 only: `tl5_tracks.py v 4779 8060 9240 --half 12` shows it with short bars to y 8198 and
then many bars and a 44 px stretch without metal at y 8259-8303; the rails through the west cluster are to be read
with the cluster.

## The three rows above the west cluster (run 7, piece J): traced

Wiring only. Views `w2.png` (1.42x, clean over metal), `w3.png` (4x, the west pads), overlay `o12.png` (1.5x).

| Row | From (east) | To (west) | Seen |
|---|---|---|---|
| A, y 8205-8220, `lc1_w7170` | the pad (5232,8214) in the run of `lc2_w8474` (old name)'s metal | a pad (4626,8213) on a metal that comes east along y 8203-8221 from a corner (4475,8212) of the track x 4466-4484 | `tl5_tracks.py rows row 4560 5260 5 8212` (poly all the way); `h 8212 4590 5240`: holes only at x 4627 and x 5232 (the pads); the row passes under a metal x 4668-4712 and both rails |
| B, y 8248-8263, `lc2_w8907` | the west pad (5190,8258) of the fourth staircase line | a pad (4583,8258) on the metal y 8250-8268 from the corner (4517,8259) of the track x 4508-4526 | `rows ... 8254`; `h 8254 4560 5200`: holes only at x 4584 and x 5190. **The two rails jog east over this row** (rail 1 at x 4757-4888, rail 2 at x 4929-5147: round 10; not drawn): no hole and no pad on the row under them (trap 13) |
| C, y 8291-8306, `lc2_w8298` | a pad (5234,8300), where a fifth staircase line begins (metal east 15 px and south on x 5249-5265; a stub drawn) | a pad (4626,8301) on the metal y 8292-8310 from the corner (4562,8301) of the track x 4553-4571 | `rows ... 8298`; `h 8298 4600 5250`: holes only at x 4627 and x 5233 |

The five pads: `textmap.py 4598 8194 4650 8232`, `4562 8238 4614 8276`, `4604 8280 4656 8318`, `5214 8278 5280 8334` (ring and
bright centre in both chips, green hole in the clean shot at each). The three tracks are drawn from y 8330: they run
on south down the west side of the cluster (`follow.py 4475 8400 S`: to y 9794, with eight contact candidates;
`4517 8400 S`: to y 9360; `4562 8400 S`: to y 8520). They are inside `urch`'s `sl4` track, which turns east 11 px north
of the first of them.

## The west gate cluster: supplies and latch K (run 8, piece K): traced

Views `w1_a.png`, `w1_m.png` (1.15x), `x3_c2.png` (chip-2 stripped, 1.38x), `x4_m.png` (2.3x, the feeds), `x1`-`x8`
(2.6-6x), `y1`-`y16` (1.6-10x: `y4` the stack, `y6`, `y9_m` K2's east side at 8x, `y8_a`, `y8_c` K1's east side at 10x,
`y11`, `y12_c`, `y13_c` the VSS fingers, `y14` K1's load poly and tail, `y15` the clear row at 9x, `y16` the tracks),
overlays `o14_a.png`, `o14_c.png` (4x, clean and chip-2 stripped), `o15_a.png`, `o15_m.png` (3.9x); measurements in
`cache/scratch/lc2/survey.md`.

**Supplies.** Three wide metals run down the cluster:

| Metal | Supply | How it is fed |
|---|---|---|
| middle, x 4924-4980 | VCC | `lc1`'s rail 1 (x 4755-4803) comes down to y 8205, jogs east (a band y 8205-8270 to x 4892), down x 4840-4892 to y 8350, east in a block (x 4840-4980, y 8324-8400) and south. `tl5_tracks.py v 4954 8230 8420 --half 12`: 41 px without metal (y 8283-8324, open ground in the clean shot) between this block and rail 2's piece above it |
| east, x 5104-5150 (x 5084-5150 from y 8368) | VSS | `lc1`'s rail 2 (x 4928-4980) comes down to y 8283 and jogs east (y 8228-8283, to x 5150) onto it. `h 8300 4920 5160 --half 2`: at y 8300 the only metal is x 5104-5148 |
| west, x 4752-4803 | VSS **by structure** | a block (x 4666-4803, y 8300-8348) joins it to a wide vertical metal x 4668-4712 that comes from the north through `lc1`'s strip (not drawn there). The pull-down stacks' top nodes are on it; the loads are on the middle rail |

The three are drawn to y 8770 (they run on south). The contact boxes under the middle rail at x ~4935-4955
(y 8440, 8580, 8690, 8840, 8985, 9110, 9225) are loads' VCC contacts.

**Latch K** (x 4500-4985, y 8350-8750): gates K1 (above) and K2.

```
lc2_w8552 = NOT( lc2_w8475 & lc2_w8298  |  lc2_w8907  |  lc2_w8725 )      K1
lc2_w8725 = NOT( lc2_w8475 & lc2_w8692  |  lc2_w8552 )                    K2
```

Under the west rail (`railprof.py 4758 4796 8340 8640`, `4756 4768 8590 8950`):

| y | K1 | y | K2 |
|---|---|---|---|
| 8352-8465 | VSS: the rail's contact column (contacts (4775,8362), (4775,8398-8442)) | 8594-8638 | VSS node (contact (4783,8605): `textmap.py 4764 8594 4800 8624`) |
| 8466-8492 | row 1, `lc2_w8475` | 8639-8660 | row a, `lc2_w8475` |
| 8493-8515 | node | 8661-8680 | node |
| 8516-8538 | row 2, `lc2_w8298` | 8681-8703 | row b, `lc2_w8692` |
| 8539-8564 | output node `lc2_w8552` | 8704-8740 | output node `lc2_w8725` |

| Item | Reading | Seen |
|---|---|---|
| `lc2_w8475` (the enable) | the thin metal x 4641-4655 with a pad on row 1 (4648,8474) and one on row a (4648,8647); it runs on south | `textmap.py 4634 8456 4668 8496`, `4634 8632 4668 8664`; `y5_m.png` (4.4x, both metal shots): one continuous metal through both pads |
| rows 1, 2, a, b **end at the rail's east edge** (x 4800-4812) | the pink column x 4800-4815 beside the rail has no row edge crossing it | `y4.png` (3.6x), `y8_a.png` (10x) |
| row 2, `lc2_w8298` | from track C's pad (4561,8516); track C runs on south past the pad | `textmap.py 4546 8496 4582 8534`; `y16.png` (3.3x metal) |
| row b, `lc2_w8692` | west to x 4580, then south on a vertical poly x 4578-4596 (to y ~8900: not followed) | `y3_a.png` (3.6x) |
| K1's third pull-down, gate `lc2_w8725` | a finger of the VSS column runs east at y 8443-8462 to x 4878 (tan against olive field in the chip-2 stripped shot, open to the west: `y11.png` 7x, `y12_c.png` 8x); a tongue (x 4842-4872) joins it to the output's open diffusion; across the tongue the poly of the pad (4892,8481) (orange-red, the colour of the gates west of the rail) | `y8_a.png`, `y8_c.png` (10x) |
| ... its gate's source | the pad (4892,8481) is the north end of the thin metal x 4882-4899, whose south end is the pad (4892,8694) on K2's load poly | `y7_m.png` (4.2x both metal shots); `textmap.py 4874 8676 4912 8712` |
| K2's third pull-down, gate `lc2_w8552` | a finger of K2's VSS node east at y 8606-8628 to x 4868, a tongue (x 4836-4866) down to K2's open diffusion; across it the end (x 4832-4876, y 8630-8658) of the tail of K1's load poly | `y9_m.png` (8x), `y6_a.png`, `y6_c.png` (8x), `y13_c.png`; `px.py row 8644 4826 4904` (the 10 px dark line at x 4865-4874 between the end and the tail is the tongue's edge under the poly, as at the column's edge under the rows) |
| K1's fourth pull-down, gate `lc2_w8907` (uncertain until run 12; firm since: "Run 12", piece `col`) | the row y 8596-8612 from track B's pad (4517,8604) crosses the column west of the rail (orange-red at x 4700-4738) between K1's output box and the strip above row a, and ends at x 4756 beside K2's VSS box | `y15.png` (9x), `textmap.py 4500 8588 4536 8622`, `y16.png`. See Ambiguity 12 |
| K1's output | under the rail y 8539-8564; east into an open diffusion (4820-4868, 8500-8562); west to a ringed box (4700-4730, 8540-8576), whose poly row runs west (y 8552-8572) to a pad (4604,8560) on the thin metal x 4598-4611, which runs on south | `textmap.py 4590 8542 4624 8580`; `opendiff.py` |
| K1's load | poly (4868-4922, 8520-8590) over a diffusion strip y 8537-8565 between the open diffusion and a VCC box (4925-4985, 8540-8595, contact (4955,8580)); a foot west onto a ringed box (4830-4862, 8555-8587) on the output diffusion (the tie); a tail south (x 4873-4897, to y 8656) to K2's third pull-down | `y14.png` (7.5x), `x7.png` |
| K2's output | under the rail y 8704-8747; east into an open diffusion (4810-4866, 8712-8745); west to a ringed box (4706-4736, 8711-8747), whose poly runs west and then south on x 4622-4640 (to a row y 8813-8829: not followed) | `px.py col 4775`, `col 4820`, `row 8728`; `y3_a.png` |
| K2's load | the poly of the pad (4892,8694) (box 4872-4920, 8674-8716) runs south over a diffusion strip y 8722-8745 (red-dotted) between the open diffusion and a VCC box (4930-4985, 8665-8745, contact (4948,8689)), and west onto a ringed box (4842-4872, 8677-8703) on the tongue (the tie) | `y6_a.png`, `y9_m.png` (8x); `textmap.py 4936 8672 4972 8740` |

**How the first reading went wrong** (c371889: K1 as a plain NAND with row 1 running on east to the pad (4892,8481)).
Row 1 and the poly of that pad are in line and 30 px apart, with the rail's edge between; the 2.8x overlay looked
continuous. The 9 px of "field" measured between that poly and the output diffusion were the dark edge line (dark
pixels read as red-minus-green near zero in the chip-2 stripped shot too). It came apart when the same thin metal's
other pad turned out to be on K2's load poly.

## The west gate cluster: gate K3 (run 9, piece L): traced

(Piece M found that this section's the wire `lc2` called w8857 is track C's net `lc2_w8298`, and the wire `lc2` called w8930 is `lc2_w8692`: the
extraction prints the older names; the two labels stay in the trace as aliases, and are used below for the places.)

Views `z1_a.png`, `z1_m.png` (2.9x), `z2_a.png`, `z2_m.png` (6x, east side), `z3_a.png`, `z3_m.png` (6x, the stack),
`z4_a.png`, `z4_c.png` (9x), `z4_m.png` (4.6x, both metal shots), `z6_m.png` (6.3x, both metal shots), `z7_a.png`,
`z7_m.png` (6.3x, south of it); overlays `o16_a.png`, `o16_m.png` (4.3x); measurements in `cache/scratch/lc2/survey.md`.

```
lc2_w8298 = NOT( lc2_w8692 & ( lc2_w8725 | lc2_w8475 ) )
```

The west rail is wider here: x 4741-4812 from y 8800 (`tl5_tracks.py h 8848 4690 4850 --half 2`: metal x 4753-4812;
`h 8950`: 4758-4813). Under it (`railprof.py 4758 4796 8750 9245`):

| y | What |
|---|---|
| 8773-8805 | VSS box (4752-4798, 8762-8806), contact (4768,8780) (`textmap.py 4752 8764 4790 8800`) |
| 8812-8825 | row c, `lc2_w8725`: K2's output poly (x 4622-4640 south from its box) turns east at y 8810-8829; it ends at x 4797 (pink under the rail at x 4800-4815) |
| 8835-8860 | node N; it runs on east under the rail's east part (E: x 4802-4816, down to y 8900; pale and continuous at y 8838-8856, `z3_a.png`) |
| 8867-8889 | row d, `lc2_w8475`: from a pad (4649,8865) on the thin metal x 4641-4655 (`textmap.py 4632 8848 4668 8884`); under the rail it steps down and ends at x 4789 (round 12: a plain end cap, no hook) |
| 8890-8940 | box S: contact (4752,8908) to the rail, so VSS (`textmap.py 4732 8840 4816 8950`, `z6_m.png`: the metal over the box is the rail's; the lines in it are R/16 = 7 dips, the features beneath) |

N is between two VSS nodes, so it is not an end of a stack by itself: its only way out is east.

| Item | Reading | Seen |
|---|---|---|
| the strip, `lc2_w8692` | a vertical poly x 4818-4838 from y 8812 to y 8943, where it ends (round 12: `px.py col 4828 8920 8962`: peach to y 8941, pink from 8944) and leaves by an arm east at y 8925-8945 (drawn to x 4876; under the output's thin metal without a contact). It lies along E's east edge; beyond it an open diffusion X (4842-4866, 8805-8900: a plain pinkish lens in both metal shots). Taken as a gate between E and X (channel y 8838-8900) | `z4_m.png`, `z4_a.png`, `z4_c.png`; `tl5_tracks.py rows col 8796 8960 4 4828`. **Not seen directly**: Ambiguity 15 |
| load | one poly: a ringed box (4865-4895, 8803-8832) on X (the tie), a plate (4868-4925, 8836-8876) over a diffusion strip y 8846-8868 from X to a VCC box (4930-4985, 8805-8885, contact (4946,8830)), and a pad box (4868-4900, 8872-8904) | `z2_m.png` (6x), `o16_m.png`; `textmap.py 4932 8812 4962 8842` |
| ... a second strip (**not there: removed in run 12**, "Run 12", piece `k3s`; the VCC box is closed along these rows) | the poly east of the ringed box (x 4898-4925, y 8805-8836) is as red as the plate (`px.py col 4912 8798 8884`: clean 130-187/58-104/28-84 against the plate's 132-178/81-115/46-65 and a pad box's 232/159/128): drawn as an uncertain second load strip. It only strengthens the load | |
| output | the pad (4882,8890) (`textmap.py 4864 8872 4900 8904`) on a thin metal that steps west to x 4859-4873 and runs south to a pad (4862,8998) (drawn to y 8975) | `z7_m.png` (6.3x) |

## The west gate cluster: gate K4, and the flip-flop (run 9, piece M): traced

Views `z8_a.png`, `z8_m.png` (2.9x), `z9_a.png`, `z9_m.png` (5.6x), `z10_a.png`, `z10_c.png`, `z10_m.png` (8x, east side),
`z12_a.png`, `z12_m.png` (8x, lower east side), `z13.png`, `z13_m.png` (8.8x, four shots, the head of the load),
`z14_a.png`, `z14_m.png` (2.95x, the west side), `z15.png` (5.5x, node T), `z16.png`; overlays `o17_a.png`, `o17_m.png`
(4.3x); measurements in `cache/scratch/lc2/survey.md`.

```
lc2_w8692 = NOT( lc1_w7170 & lc2_w8298 & ( lc2_w8475 | lc2_w8552 ) )
```

The west rail is x 4757-4808 here and x 4757-4820 from y 9045 (`tl5_tracks.py h` at y 8990, 9030, 9052 ... 9185).
Under it (`railprof.py 4758 4796 8750 9245`):

| y | What |
|---|---|
| 8961-8976 | node T, the output (`lc2_w8692`) |
| 8977-8991 | row, `lc2_w8298`: from the pad box (4845-4885, 8975-9018) of the pad (4862,8998), where K3's output thin metal ends, west across the column and on to the END pad (4560,8996) of track C |
| 9001-9019 | node |
| 9020-9034 | row, `lc1_w7170`: from a pad (4473,9038) on track A; it ends at x 4826 |
| 9043-9062 | node Z |
| 9063-9078 | row, `lc2_w8552`: from the END pad (4604,9080) of the thin metal x 4597-4611 |
| 9087-9128 | VSS node, contact (4775,9100) |
| 9135-9148 | row, `lc2_w8475`: from the END pad (4648,9124) of the thin metal x 4641-4655 |
| 9158-9174 | node Z again |

| Item | Reading | Seen |
|---|---|---|
| Z is one node | in the metal shot one outlined shape (4826-4856, 9042-9175: top line y 9040, right side x 4852-4858, bottom line y 9175) lies east of the rail; the nodes y 9043-9062 and 9158-9174 are pale (diffusion under metal) east to x ~4828, the VSS node between them only to x ~4808 (pink beyond). So a diffusion strip x 4838-4852 joins the two round the VSS node and the two rows' end caps | `z12_m.png`, `z12_a.png` (8x); `px.py row 9052`, `row 9166`, `row 9010 4796 4876` |
| the stack's outline | x 4708-4855, y 8975-9178 in the metal shot: the column runs west of the rail to x 4708 (rows orange-red from x ~4705) | `o17_m.png`, `z8_a.png` |
| the pads | track C ends on (4560,8996) (`textmap.py 4544 8978 4580 9012`; nothing of the track at y 9016-9031); track A (4473,9038) (`textmap.py 4458 9022 4494 9056`), and it runs on south; (4604,9080) and (4648,9124) (`textmap.py 4588 9064 4622 9096`, `4632 9108 4666 9140`) | `z14_m.png`, `z14_a.png` |
| the clock's source | at the pad (4648,9124) an L-shaped metal arrives: y 9112-9132 from x 4560, then south at x 4553-4575 (drawn to y 9190) | `z14_m.png`, `z8_m.png` |
| node T east | a pale band y 8956-8972 from under the rail east to x ~4900; at its end a ringed box (4880-4905, 8922-8950) to the north and a diffusion strip to the south | `z15.png` (5.5x, three shots), `z11.png`, `z13.png`; review round 14: `tband.png`, `head.png` |
| T's load | the strip runs south from the band's end, x 4886-4900 beside the pad box (14 px between two poly edges: drawn uncertain) and x 4878-4900 below it, under a plate (4857-4926, 9040-9098; channel colour, `px.py col 4890 9040 9100`: 157-197/81-134/40-69) into an open diffusion (4878-4985, 9102-9132; `opendiff.py`: 4883-4909 x 9108-9130) joined to a VCC box (4932-4985, 9085-9132, contact (4952,9108)). W/L 22/58 | review round 14 (`neck.png`, `east_strip.png`, `east_strip2.png`); `px.py row 9014 4846 4906` (pink field south of the pad box: no neck), `col 4894 8950 9046` (uniform y 8962-9034) |
| the load's gate, T's tie, and K3's gate | the plate is one poly with a long poly x 4904-4926 that runs north over field (`px.py col 4914`: 71-140/38-91, darker than the plate's channel) to the ringed box, where it is tied to T and is one with the arm of K3's strip (`lc2_w8692`): so K3's series gate is T | `z13.png`, `z13_m.png`; round 14: the green rim at x 4903 runs y 8960-9036 and is absent at y 9040-9092; one bottom outline at y ~9096 |
| node T west, and K2's data row | T's band runs west of the rail to a ringed box (4694-4724, 8920-8954); on it ends the row y 8897-8916 that comes from the vertical poly x 4578-4596, K2's row b (`lc2_w8692`) | `z14_m.png` (the box with its ring), `z15.png` |

**What the four gates are.** With `c` = `lc2_w8475`: while `c` is high the master is open (`lc2_w8552` = NOT
`lc2_w8298`, `lc2_w8725` = NOT `lc2_w8692`) and the slave holds (`lc2_w8298` = NOT `lc2_w8692` and back); while `c` is
low the master holds and the slave is open (`lc2_w8298` = NOT(`lc2_w8692` & `lc2_w8725`), `lc2_w8692` =
NOT(`lc2_w8298` & `lc2_w8552`)). Stepped by hand from `lc2_w8552` = 1: `c` low gives `lc2_w8298` = 1, `lc2_w8692` = 0;
`c` high then gives `lc2_w8552` = 0, `lc2_w8725` = 1: it toggles. Outputs seen leaving: `lc2_w8298` on track C north to
row C and the fifth staircase line (pad (5234,8300)); the rest not followed.

## The west gate cluster: the east column, a second flip-flop (run 10, piece N): traced

Views `e1_a.png`, `e2_a.png` (2.9x, the first overlay of the turned west geometry on the clean shot), `e3_m.png`,
`e4_m.png`, `e5_m.png` (3.4x, the copy on the metal shot, in three parts), `e6_m.png` (5.5x, where the output leaves),
`e7_a.png` (6x), `e8_m.png` (5x, the clock's join); measurements in `cache/scratch/lc2/survey.md`.

**The copy.** `tools/t.sh lc2 findcell.py 4700 8440 4952 9180 --region 4900,8250:5400,9260 --min 0.3`:
`rot=180 o=4826,8810`, moved by 258,-66, score 0.62 (the K1/K2 east side alone: 0.64). A point (x,y) of the master is
at (9910-x, 17554-y). The west column's sections were rewritten as the cell `lc2_ff` (192 lines; the master stands
where it stood) plus the master's own lines (supplies, the bus tracks north of the cell, the clock's L-shaped metal,
the top of K1's contact column with its two contacts, the large open diffusion): `tools/t.sh lc2 sameconn.py 87cff0c`
and `.venv/bin/python tools/sameconn.py 87cff0c` both ended `connections identical` after the rewrite and before the
copy was added. One edge of the master moved for the copy's sake: K1's VCC box, east edge 4985 to 4978 (its copy
then stays clear of the master's long poly x 4904-4926, as the box (4932-4985, 8958-9018) does in the photo).

What the copy lands on (metal shot, 3.4x): the VSS contact (5135,8454) on a ring at (5130,8448); contact
(5142,8774) on a ring (5135,8770); pads (5262,8430), (5306,8474), (5350,8558), (5261,8689), (5261,8907),
(5306,8994), (5350,9038), (5262,9080) on pads within 4-10 px; the rows, the boxes, the load plates and the VCC boxes
under the middle rail on theirs. The middle rail is shared; the copy's VSS rail is the cluster's east rail
(x 5097-5150, drawn on to y 9160: `tl5_tracks.py h` at y 8800, 8900, 9000, 9120).

**The copy's own wiring.**

| Item | Reading | Seen |
|---|---|---|
| clock | the fifth staircase line: from row C's pad (5234,8300) (`lc2_w8298`) the metal goes east and then south at x 5247-5263 to the copy's clock pad (5260,8431) | `e8_m.png` (5x): one bright strip from the pad (5232,8300) to the pad; `tl5_tracks.py v 5260 8300 8440`: hole at y 8431 |
| the clear's two forms | the copy's row of the slave's series input ends on the pad (5428,8516) of the metal x 5421-5437 (`lc1_w7170`, drawn in run 5); the copy's clear row meets the row y 8941-8958 from the pad (5386,8951) on the fourth staircase line (`lc2_w8907` = the line `lc2` called w8450, drawn in runs 6-7) | `e3_m.png`, `e5_m.png` |
| the bottom of the column | the master's stack hangs from K1's contact column; the copy's ends in a box with a contact (5133,9105) to the east rail | `e5_m.png`: ring (5115-5150, 9090-9125) |
| output `lc2_w9034` | from its end pad (5343,9038) the pad's poly also leaves EAST as row 2 of the AND-OR-INVERT south of latch B (piece P; review round 16); track C' (x 5335-5352) runs on south from the pad, turns west along y 9160-9178 to x 5248-5262 and south across y 9233 into `lc3`; in its run a pad (5254,9208) whose poly leaves west along y 9200-9220 (drawn to x 5215) | `e6_m.png` (5.5x), `e7_a.png` (6x) |

**South of the column** (review round 16). The east rail runs on south (x 5084-5148; the dark bars at y 9158-9161 and
9176-9179 are edges beneath it). Under it (`railprof.py 5114 5148 9080 9300`): field y 9148-9166, a node y 9167-9181
(`lc2_w9171`), a gate y 9182-9195, a VSS node y 9205-9251 with a contact (5124,9224), and in `lc3` a second gate
y 9252-9266 and a node below it. The first gate is the poly from the pad (5254,9208) on the output's L-shaped metal:
`lc2_w9034`. The node `lc2_w9171` runs west past the rail's edge to a strip x 5060-5078 that goes south beside the
rail (outlined in the metal shot, dull in the clean shot: `s3.png` 10x, `px.py row 9172 5052 5112`): taken as a
diffusion joining it to the node below the second gate, as node Z's strip does in the flip-flop (review round 17:
diffusion, chip-2 stripped red minus green +12 to +18 along y 9166-9286, no poly on it, ending about y 9290 where it
turns under the rail); drawn to y 9256. The node also has a dead-end tab east of the rail to x ~5202 (round 17). (Corrected 2026-12-23, run 14, review
round 23: it is not a dead end; the diffusion runs on south under the gate's diagonal to an edge line at x 5204: the
column of `lc3`'s stage E4 beyond the rail, "Run 14".) Where the node's load is, is `lc3`'s (a VCC box with a contact (4950,9225), a ringed box near
(5020,9203) and a red-dotted plate (5000-5045, 9235-9300) are there: not drawn).

**The counter.** Stage 1 (west) changes state once per pulse of `lc2_w8475`; its slave output `lc2_w8298` is stage 2's
clock, so stage 2 changes once per two pulses. Both are held clear while `lc1_w7170` is low.

## The strip's last wiring (run 10, piece P): traced

Views `r1_m.png`, `r5_m.png` (1.15x, the whole strip with the trace), `r2.png` (1.9x), `o18_m.png` (2.05x, the through
lines), `r3_a.png`, `r3_m.png` (3.8x), `o19_m.png` (4.4x, the row ends).

**Four through lines in the south-east corner** (x 6280-6450, y 8600-9233; metal, no contact in the strip). Named by
their x at the south edge.

| Line | Enters (east edge) | Path | Leaves (south edge) |
|---|---|---|---|
| `rst_a` | y 8630 | diagonal south-west to x 6342 at y 8738, south, west at y 9034 | x 6299 |
| `res_b` | y 8692 | diagonal to x 6385 at y 8757, south, west at y 9076 | x 6342 |
| `lpstb_b` | y 8756 | diagonal to x 6428 at y 8778, south, west at y 9121 | x 6387 |
| `lc3_w9947` | y 9165 | west to x 6432, south | x 6432 |

`tl5_tracks.py h Y 6280 6450 --half 2` at y 8600, 8640 ... 9150 (14 heights: the metals' x at each);
`follow.py 6298|6342|6385|6430 9220 N --gap 16` (corners at (6299,9034), (6346,9076), (6393,9120), (6436,9168)). The
diagonal poly of `rst_c` passes under the upper three: no contact (`textmap.py 6326 8800 6360 8832`,
`6366 8840 6402 8876`, `6412 8886 6446 8918`: metal bright, no ring, no hole). `follow.py` offered contact
candidates at (6384,8858) and (6471,9051): the first is that crossing, the second is outside the strip.

**The west ends of rows 2, 3, 5 of the AND-OR-INVERT south of latch B.**

| Row | West end | Seen |
|---|---|---|
| 2, `lc2_w9034` | runs west under the four staircase metals (no pad or ring on any) to the end pad (5343,9038) of the second flip-flop's output track | `r3_m.png`, `r3_a.png`, `o19_m.png`; `tl5_tracks.py rows row 5330 5560 5 9036`: poly all the way. The box above it at (5500-5540, 8960-9015) is open field (`px.py col 5520 8950 9066`), and the red-dotted stretch of the row there is the look of poly in a gap between metals, not a channel |
| 3, `lc2_w9079` | ends on a pad (5520,9081) of a thin metal x 5509-5527 that runs south into `lc3` | `textmap.py 5502 9060 5540 9096`; `tl5_tracks.py v 5518 9060 9233` |
| 5, `lc2_w9210` | runs west under the staircase metals to a pad (5341,9211) of a metal that starts there and runs south into `lc3` | `textmap.py 5324 9190 5360 9226`; `e6_m.png`: the pad is separate from the L-shaped metal above it |

## Run 11 (2026-12-12): five re-reads at their own places (R41, R35(b), Ambiguities 8 and 11)

Re-reads; no transistor, no new net, no connection changed (`tools/t.sh lc2 sameconn.py c03c8f53` and
`.venv/bin/python tools/sameconn.py c03c8f53`: `connections identical`). Seven `?` items became firm; four equations
became firm (`lc2_w8907`, `lc2_w9125`, `lc1_w7928`, `eof_w8168`). Every tool cited is in git. Images in
`cache/scratch/lc2/` (`r11_*.png`); the readings are by numbers, the views are for the eye.

### Piece `t1`: the last stretch of T1 (`lc1_w7170`, x 5028-5050, y 8067-8150): plain metal

It was `?M 5037,8150 y8067` since review round 7 ("bright only at x 5032-5037 and dark for 19 px over an undrawn box").
The box is gate 9's output box (`B 5010,8104:5047,8142`, drawn since run 7). Read as `lc1` run 4 read T1 north of the
strip (`notes/blocks/lc1.md`, "Run 4"):

- **Two edge lines at x 5028 and x 5050 from the corner (5039,8172) to the strip's edge.** `tools/eof_edgepair.py 5028
  5050 8040 8067` (in `lc1`): both lines on 28 of 28 rows in chip 2, 25 in chip 1. `... 8067 8100`: 31 of 34 and 29 of
  34. `... 8100 8145` (the box's rows): chip 2 both on 29 of 46, the east one alone on 15, the west alone on 2, neither
  on 0; chip 1 both on 23, one on 17, neither on 6 (two runs of 3). `... 8145 8185`: the east line stops at y 8159
  (the leg east along y 8164-8180), the west one runs to y 8181: the corner.
- **They are the metal's own.** `... 8067 8160 --layers acid1b`: a line on 2 of 94 rows. Moved by 5 and 8 px east
  (`--shifts`) the pair is on 0 of 46 rows in each chip; moved west, on 8-17 (the box's own lines, x 5020-5023).
- **No pad**: the lines are 22 px apart (21 in chip 1); 25 or more on 2 rows of 46 in chip 2, on none in chip 1.
- **No contact.** `tools/eof_greenw.py 5028 5050 8067 8160` in the clean shot: a lengthwise line 5 px wide (x 5037-5042,
  y 8095-8131: the drain's east edge) and one band 19 px wide and 8 rows high at the box's south edge (y 8138-8145,
  88/132/98). **It is the band `lc1` read at the boxes of gates 7 and 8 under this same metal** (`eof_greenw.py 5028 5050
  7840 8030`: y 7878-7885, 17 wide, 94/136/100; y 8008-8015, 18 wide, 91/137/97): the box's floor at its edge (trap 26).
  **On the band's own rows chip 2's stripped shot is not the same at gate 9 as at gates 7 and 8** (review round 19;
  the rows first compared here, 8143 against 8018 and 7886, lie off the band): `tools/lc1_mat.py acid rg 5030 5050 2
  8134 8146 2` gives red minus green -19 to +7 at x 5036-5044, y 8138-8142, where gate 8's band (`... 8004 8018 2`,
  y 8010-8014) reads +51 to +86 and gate 7's (`... 7874 7888 2`, y 7880-7884) +19 to +64 (gate 7 has such a greenish
  row too, 4 px south of its band: y 7888, -7 to -14). It is not taken for a contact: `tools/px.py row 8140 5028 5052
  2 acid,acid1` against rows 8011 and 7881 has chip 1's fringed shot solid at all three (red minus green +51 to +71
  at x 5036-5044; +47 to +69; +42 to +81), the clean shot's green band is the same at all three, and both metal shots
  have the two edge lines 20-22 px apart through the rows with no pad. Chip 2's stripped shot alone differs, and it
  differs from place to place under thin metals (trap 27 (g)). A contact here would join `lc1_w7170` to `rst_cnt`.
- Dark body in both metal shots (`tools/tl3_thin.py 5030 5048 8067 8160 --thr 176 --min 8`): 10, 11, 12 and 19 px, the
  last two over the box's two outline bars.
- Drawn `M 5039,8150 y8067 w=16`, centred as `lc1`'s T1 (it was at x 5037); the leg along y 8172 ends at x 5039.
  `r11_t1.png` (4.5x, both metal shots and the clean shot).

### Piece `a11`: the row y 8898-8915 ends in a buried contact on the inverter's output box (Ambiguity 11)

The box (5608-5640, 8904-8930) is the output box of the inverter `lc2_w8907` = NOT `lc1_w7170`; the row is its only way
out since `eof` run 79 took the metal contact off it. **The box and the row's end are the build of `lc3_inv`'s output**
(`trace/lc3.txt`: `P 5540,9418:5640,9440`, `B 5606,9414:5645,9448`, firm, reviewed in `lc3`'s rounds 1 and 5, and its
mirrored copy), 522 and 433 px south under the same thin metal x 5618-5634:

- `tools/px.py row 8907 5580 5648 2 acid,acid1,acid1b,metal,metal1`, and the same for rows 9429 and 9340: the three
  give one sequence. The row's poly to x 5596-5598 (chip 2 stripped 165-175 / 138-144; 163-168 / 133-139 at the
  copies); **one dark band, x 5600-5608 in the clean shot (8 px: 66-104 here, 47-74 and 62-110 at the copies)**,
  x 5604-5614 in chip 1's fringed shot, x 5600-5616 in chip 2's two shots, where the thin metal's west edge line adds
  to it; then the box's cream interior from x 5612 (185-195 / 156-162; 185-193 / 166-173; 184-196 / 168-173), a dip at
  x 5626 and cream again to x 5642. No field colour in the band in any shot at any of the three.
- `tools/px.py col 5620 8886 8944 2 acid,acid1b,metal`: outline y 8898-8902, an upper compartment y 8904-8916 in line
  with the row (y 8899-8914 at `col 5590`), a line y 8918, a lower cell y 8920-8924, outline y 8926-8934. `col 5620
  9408 9456 2`: 9418-9422, 9424-9434, 9436-9438, 9440-9444, 9448-9454, with the row at y 9420-9433. The same box.
- A poly that ends on a box behind one band of 8 px, with no field in it, is a tie (trap 42).
- Not seen, here as at the two copies: the poly inside the box (the standing of every buried contact). Chip 2's
  stripped shot differs between the three in the box's east half (neutral here, reddish at the copies): trap 27 (g).
- Drawn `P 5598,8899:5640,8916` (the row on into the box, as `lc3` draws it) and `B 5604,8897:5642,8932`.

### Piece `utie`: the tie of the inverter's load (the upper load), firm

The tail (`D 5762,8930:5776,8972`) runs south from drain A's arm under the thin metal `clk_w` and ends in a closed box;
the plate's foot comes from the east. The `?P` and `?B` are firm on the same rectangles.

- `tools/lc1_mat.py acid1b r 5744 5806 2 8926 8982 2`: the tail cream at x 5760-5772 (183-200) down to y 8934; a saddle
  y 8940-8944 (111-140) where it enters the box; the box's interior y 8946-8968 (129-201, with a faint line y 8952-8954);
  heavy lines south (y 8972-8976: 44-72), west (x 5756-5758: 58-88) and east (x 5776-5782: 30-66).
- `tools/px.py row 8960 5752 5806 2 acid1b,acid,metal,metal1`: interior 158-201 / 129-172 / 85-132 (red over green: no
  hole); **one dark band x 5776-5782 (43-66 / 36-59), 8 px**; the foot's poly from x 5784-5786 (109-174 / 61-100 in the
  clean shot, orange 159-174 / 113-128 in chip 2's stripped shot, 127-168 / 76-118 / 49-66 in its metal shot). In chip
  2's stripped shot the band is dim orange (64-94 / 52-76 / 21-52), not field. No field between foot and box in any shot.
- **The same build has a firm tie in two other packages** (`tools/findcell.py 5752 8884 5842 8978 --min 0.6 --layer
  acid1b`): `tla`'s load at (2738,7891), score 0.89, 3,059 px west and 1,040 px north (`trace/tla.txt`: `B
  2716,7896:2738,7928`), also under a thin metal; `lc1`'s gate E1 at (5938,7758), 0.74, turned by 180 degrees (`B
  5959,7711:5983,7745`; a point (x, y) here is at (11735 - x, 16689 - y) there). `px.py row 7920 2693 2747 2`: interior
  170-205 at x 2703-2713, one band 49-107 at x 2715-2721, poly from x 2723. `px.py row 7729 5929 5983 2` (read from
  the east): interior 112-151 at x 5963-5973, one band 51-72 at x 5953-5961, poly west of x 5951. Other hits, not
  looked at: (8551,4829) 0.82, (8607,15022) 0.75, (8608,15500) 0.71.
- By structure the plate has no other tie, and the tail no other end.
- Chip 2's stripped shot is greenish in the box's west half (red minus green -10 to -31 at x 5758-5766, y 8954-8962:
  `lc1_mat.py acid rg 5744 5806 2 8930 8984 2`), as the tie boxes of `tl1`'s cells are with or without a metal over
  them (trap 27 (d)); the clean shot has red over green by 26-33 there. `eof` run 85 read the thin metal over this box:
  no contact. `r11_utie.png` (3.7x, three shots).

### Piece `dtie`: the tie of latch D's lower unit, read at this copy's own place and drawn firm (R35(b))

The cell `tl1_ua` keeps its uncertain tab, tail and box; this file now draws the tie firm on top of them (`P
5974,8112:5991,8147`, `D 5976,8098:5990,8124`, `B 5972,8105:5993,8130`), as `tl1` (run 9, `tua`) did at its three
places. A point (x, y) of the master is at (8676 - x, 12633 - y) here; the copy's box lies about 5 px north of where
the cell puts it. The reading is `tl1`'s `tua` turned, by numbers (at 6x the four shots are a blur: `r11_dtie.png`,
`r11_ov_dtie.png`):

- **The box**: interior x 5980-5988, y 8109-8124 (`tools/px.py col 5984 8090 8150 2 acid1b,acid,metal,metal1`: cream
  182-199 / 151-163 / 111-133 at y 8110-8114, no green hole); heavy outlines west (x 5966-5970: 38-53) and east
  (x 5996-6000: 24-34); green open field east of the east outline (`px.py row 8116 5950 6016 3`: 77-100 / 100-137 /
  55-66 at x 6001-6007).
- **The plate's bar lies on its south band**: salmon in the clean shot at y 8136-8146 from x 5960 to x 5990
  (`px.py row 8140 5940 6010 4`: 214-228 / 148-161); the band between bar and interior (y 8126-8134) reads 100-126
  (the master's: 77-117). West of x 5960 the clean shot has the dark bar between the margins of the two thin metals
  (x 5950-5958), where both metal shots show open poly (131-181 / 97-128 / 50-67): the bar is one poly from the pad
  (5927,8131) of `lc1_w7928`'s thin metal to the box.
- **It is open to the node's strip on its north side.** `tools/lc1_mat.py acid1b r 5962 6002 2 8098 8116 1 --r 0`
  (single pixels): the strip reads 160-193 on y 8100-8104, the interior 150-204 from y 8109; between them, at
  x 5978-5988, **a saddle of 116-135 on three rows (y 8105-8107)**, where the strip's edge line beside the box reads
  55-64 (x 5966-5968 and x 5998-6000) and the box's side lines 24-53. The master turned (`lc1_mat.py acid1b r 2670
  2720 2 4481 4541 2 --rot180`): 142-150 against 25-73; `tl1`'s two copies 128-142 against 29-58; `lc1`'s copy of
  `tl1_ub` 107-119. The mild dip across the strip at y 8098 (148-153) is in the master too (y 4533-4535: 147-160).
- **What does not show it**: chip 2's two shots are dark here under the ghost of the thin metal x 5963-5985 (`lc1_mat.py
  acid r 5956 6006 2 8092 8140 2`), as at `lc1`'s copy (its Ambiguity 9). The reading is chip 1's clean shot alone.
  The ground between plate and box (x 5959-5965, open green field in the master) is under that metal's margin here and
  reads 145-175 / 132-145 / 98-113, neither pink nor tan; a diffusion there would join nothing new.
- Not seen, as at every buried contact: the poly through the box's own band.

### Piece `ltie`: the AND-OR-INVERT's load: its tie redrawn and firm, the block below the plate one poly with it (Ambiguity 8)

`r11_ltie.png` (3.7x, three shots), `r11_ltie_boxes.png` (`tools/lc1_tiles.py 5800,9052 5820,9168 5953,9065`: the tie
box, the second box and the tie of the `tl5_inv` copy, in four shots), `r11_ov_col.png` (the drawing on the clean shot).

- **(a) The block below the plate is the plate.** `tools/px.py col 5804 9086 9160 2 metal,metal1,acid,acid1b`: two dark
  lines cross the poly. Where the strip's upper edge lies under the plate: y 9102-9108, minima 30 / 38 / 85 / 60 in
  the four shots. Between plate and block: y 9140-9148, minima 28 / 31 / 66 / 54. Each is one line of 8-10 px with poly
  colour directly on both sides in all four shots (chip 2's metal shot 159-186 above the second and 133-158 below it;
  its stripped shot 183-193 and 126-166). A gap between two polys is two edge lines with ground between, 16 px or
  more (trap 32); this is the strip's lower edge under one poly, as at the upper load, whose plate runs on past the
  strip's edge (y 8940-8946) as its foot. So `?P 5797,9143:5831,9152` is firm, and the output row (`lc2_w9125`) is node
  D by the plate and its tie.
- **(b) The tie.** It was a top bar `P 5778,9034:5820,9062` lying on the tail's top inside `?B 5773,9036:5797,9078`.
  `tools/lc1_mat.py metal r 5764 5826 2 9030 9080 2` (and `acid r`, `acid1b r`): the box is a frame x 5790-5818,
  y 9040-9066 with a plain centre x 5796-5810, y 9048-9056 (chip 2's metal shot 112-164, its stripped shot 93-165; at
  the centre 159/131/70, 159/141/77, chip 1's metal shot 139/125/68): the end of the plate's poly in a buried-contact
  box, the mirror image of `tl5_inv`'s tie as `tl5` draws it firm. The tail (x 5774-5792) ends at y 9044 beside the
  box, and the frame's north band (y 9040-9046) runs from x 5774 to x 5818: one outline round the tail's top and the
  box, field north of it (stripped shot 141-153, plain). **Between the tail and the box's centre there is one dark band
  and no ground**: `lc1_mat.py metal r 5780 5800 2 9044 9088 2` on the box's rows (y 9048-9056): the tail 92-118 at
  x 5780, one band x 5786-5792 (49-71), the centre from x 5796 (92-162); the stripped shot: one band x 5790-5794
  (43-74). A poly's end beside a diffusion's end behind one band of 8-10 px is a tie (trap 42); a tail passing an
  untied poly would have its edge line, ground and the poly's edge line. **Withdrawn (review round 19): that the tail's
  east edge line fades beside the box.** The 23-31 and 22-33 first given for "south of the box" are rows y 9066-9070,
  the corner of the box's own south band. Beside the plate's neck (y 9074-9088) the line (x 5790-5792) reads 51-58 in
  chip 2's metal shot, 36-44 in its stripped shot and 45-52 in chip 1's metal shot; on the box's rows 49-64, 43-50 and
  40-54: the same. `tl5`'s inverter 1 (`B 4996,4857:5027,4882`; `lc1_mat.py acid r 4994 5050 2 4836 4888 2`) does fade
  (26-48 beside, 49-101 on the box's rows; the reviewer: 29-41 against 52-72), so this tie is not shown the way `tl5`'s
  is. Between box and plate chip 2 shows a line, a sliver and a line (y 9058-9069), as at every tie whose box lies
  north of its plate (trap 28). By structure the tail has no other end and the plate no other tie, and the output
  could not rise without it (`lc2_w9125` gates `bc2`'s transistor at (9427,15174)). Redrawn: the tail `D 5775,9044:5791,9145`, its tongue `D
  5786,9047:5808,9058`, the poly's end `P 5793,9040:5820,9066`, `B 5790,9040:5819,9066`. In the open the clean shot
  shows the box dark with a pale dot (72/60/52 at its centre): how that shot renders the build (trap 28).
- Not seen: the poly through the box's band, and the overlap inside the box. This tie is the weakest of the run's four:
  it rests on the one band, the common outline and the structure, with no fade of the tail's edge line and no copy of
  its own build to stand beside it.
- **(c) The second ringed box, (5810-5834, 9157-9180), is not drawn.** `px.py row 9168 5794 5852 2` and `col 5822 9146
  9200 2` in four shots: a frame with a plain centre (clean shot 71/68/50, chip 2's stripped shot 150/151/81, the metal
  shots 151/139/80 and 141/135/78: the tie box's centre reads 72/60/52, 159/141/77, 159/131/70, 139/125/68), poly on
  its west, north and south sides, and on the east the pink of field under the VCC rail's margin (187-194 / 115-118 /
  120-128 from x 5834). It reads as a second buried-contact box on the same poly with no diffusion entering it; if so
  it joins nothing. **Or it is a notch of field in the poly block** (review round 19): on row 9168 in chip 2's two shots
  its centre (x 5822-5826: 146-159 / 138-144 / 80-82 and 144-157 / 149-157 / 79-84) has the colour of the ground west of
  the block (x 5780-5784: 156-160 / 133-139 / 82 and 130-141 / 131-139 / 66), not the poly's (x 5798-5806: 148-154 /
  98-111 / 50-56) and not quite the tie box's centre (red over green by 28 and 18); its east side is one thin line at
  the rail's edge. In the clean shot it is dark (77-83 / 71-75), where that ground reads 121-130 / 121-123. Either way
  nothing enters it (pink field east at x 5836-5848 on rows 9160 and 9168; the line y 9140-9148 unbroken north of it)
  and the poly passes it on the west, so no connection depends on it. Not drawn (Not done 3).

## Run 12 (2026-12-12): the five `?D` items of the cell `lc2_ff`, read at all four placements (Ambiguities 12, 16)

Re-reads of the cell's uncertain diffusions, each at the master and at the three other placements of the cell: the
turned copy `e` in this file (a master point (x, y) at (9910 - x, 17554 - y); its lines lie 2 px east of that),
`lc3`'s stage E4 ((9906 - x, 18336 - y); its lines lie 6 px east of that) and `eof`'s `s3` (780 px south). All four
stand in the same metal (the cell's own rails and thin metals), so no copy is better protected than the master: the
readings are by edge lines in the two metal shots and the two stripped shots. Four items are firm; the fifth is not
there and is removed. No net changed; `tools/sameconn.py 7ef03dbe` (the package alone, and every file): `connections
identical`, with the note that the transistors removed lay in parallel with one on the same three nets (the second
strip of K3's load: one transistor at the master and one at `e`; at E4 and `s3` the extraction had merged it with the
load, 70/32, now 51/29 as at the master). Full extraction 2,449 nets, 5,109 transistors (5,111), 0 errors, 0
warnings; `tools/unsure.py --equations`: 1,223 of 1,543 firm (1,215), 902 uncertain items (922). Every tool cited
is in git; views `r12_col_m2.png` (4.2x, four shots), `r12_k3load.png` (4.6x, four shots), overlays `r12_ov_col.png`,
`r12_ov_loads.png` in `cache/scratch/lc2/`; the measurements with their commands in `cache/scratch/lc2/survey.md`.

### Piece `col`: the column west of the rail is diffusion, and the clear's transistor is there (Ambiguity 12 closed)

`D 4702,8444:4756,8540`, `D 4702,8564:4738,8634` (was `?D 4702,8570:4740,8634`), `D 4702,8630:4756,8712`.
After review round 20 also `D 4736,8618:4754,8632`: K2's VSS band (y 8619-8629) runs unbroken from the neck to the rail, the
x 4738 line stopping at y 8615 (red on row 8623 at x 4738: chip 2 152, chip 1 176, against 60 and 41 on row 8582; the
same at `e` row 8931, 141-148 against 51 on row 8972, at `s3` row 9403, 147-150, and at E4 row 9713, 141-144). The same
node, no poly there.

- **The column has an edge line of its own at x 4700, unbroken from y 8444 to y 8751**, across the five rows and the
  bands between them alike, in all four shots. `.venv/bin/python tools/eof_edgepair.py 4700 4737 8430 8760 --layers
  metal,metal1,acid,acid1b`: the west line on 308, 305, 293 and 289 of 331 rows, in both metal shots on every row
  from y 8444 to y 8751. On the bands, where there is no poly (`tools/px.py row 8495`, `8583`, `8624`, `8668`, each
  `4684 4764 2 all`), chip 2's metal shot reads 149-165 / 142-162 / 70-88 west of the line (green at or over red:
  field) and 170-180 / 139-148 / 82-90 east of it (red over green by 25-38), plain from x 4706 to the rail's own
  edge line (x 4750-4754) with no line between; in the clean shot the last 4 px before the rail, inside its
  protected margin, are tan (164-198 / 131-181 / 88-126: diffusion under metal) with no dark line toward the rail.
  So the diffusion under the rail runs on west to x 4702.
- **The bands class with diffusion, not field** (trap 38's measure, the whole band, with controls in the same
  call). `.venv/bin/python tools/eof_band.py h B12 4708 4746 8484 8512 Bclr_n 4708 4732 8570 8600 Bclr_s 4708 4732
  8606 8642 Bab 4708 4746 8654 8688 F12 4668 4694 8484 8512 Fclr_n 4668 4694 8570 8600 Fclr_s 4668 4694 8606 8642 Fab
  4668 4694 8654 8688 T_w 4728 4750 8950 8980 K4n1 4712 4750 8990 9024 K4n2 4712 4750 9034 9068 K3N 4710 4738 8825
  8870`, chip 2's metal shot, red minus green: the column's four bands +24.6, +17.0 (a band of 5 px), +24.3, +22.2;
  the same rows west of the line (field) +11.3, +10.2, +13.4, +10.9; bands that are certainly diffusion (node T's
  band west of the rail, K4's two nodes, K3's node N) +20.8, +23.5, +20.0, +21.9. Chip 2's stripped shot separates
  less (+5.8, +1.8, +3.9, -0.1 against -1.8 to -8.9 and +5.3 to +10.7): run 8's "near field" was read from it.
- **The clear's row crosses a neck of that diffusion.** On the row (`px.py row 8604 4670 4830 4 all`) the line x
  4698-4702 and a second line at x 4734-4738 (chip 2 84 and 68, chip 1 107 and 46) cross the poly, and the poly runs
  on 18 px past the second line over field to its end at x 4756 (137 / 72 / 36, 133 / 90 / 45: orange): a gate with
  its overhang. The second line is the neck's east edge: `eof_edgepair.py` finds it on y 8567-8615 (67 and 88 rows
  in the metal shots), it is on the band north of the row (`px.py row 8583`: 57-74 at x 4736-4740) and absent on
  the band south of it (`px.py row 8624`: plain to the rail), where the neck opens into K2's VSS node.
- **North of the row the neck joins K1's output node by a strip east of the output box.** `.venv/bin/python
  tools/lc1_mat.py metal r 4694 4762 2 8532 8620 2 --r 0` (single pixels; `metal1` and `acid` the same): the box's
  interior is x 4704-4716, y 8552-8568, its east ring x 4718-4728; **at x 4730-4732 every row from y 8550 to y 8584
  reads 108-160** (chip 1 117-143, chip 2's stripped shot 88-146), where the lines here read 30-60: no line crosses
  the strip between the node (y 8550-8560) and the band above the row (y 8580-8586). The node's south edge line
  (y 8562-8568) is there only east of x 4738, where it turns south as the neck's east line: one outline. (The box's
  own south ring line, y 8570-8578 at x 4702-4726, says nothing about an entry: trap 24.) So the transistor is K1's
  output to VSS, gate `lc2_w8907`, W 36.
- **The copies read the same.** `eof_edgepair.py 5173 5210 8794 9124` (`e`): the outer line (at x 5212) on 296 and
  297 rows of the metal shots, y 8816-9111 without a break, the neck's on 61 and 77 (y 8937-8989); `eof_edgepair.py
  5175 5212 9576 9906 --layers metal,metal1 --brief` (E4): 297 and 299, 77 and 73; `eof_edgepair.py 4700 4737 9210
  9540` (`s3`): 303 and 306, 75 and 76. `eof_band.py h` on the same four bands and two field bands (chip 2's metal
  shot): `s3` +23.9, +17.4, +20.4, +20.9 against +13.3, +11.6; `e` +20.5, +25.9, +20.1, +21.2 against +9.8, +8.9; E4
  +24.1, +28.4, +22.4, +23.4 against +16.1, +13.7. The strip beside the box: `lc1_mat.py metal r 4716 4744 2 9336
  9370 2 --r 0` (`s3`: 90-161 on every row at x 4730-4734), `5168 5196 2 8964 8998 2 --r 0 --rot180` (`e`: 116-173
  at x 5178-5180), `5168 5196 2 9746 9780 2 --r 0 --rot180` (E4: 127-180); chip 1's metal shot the same columns
  (94-171), no line across at any of them.
- What is not seen: under the rail's own edge line (x 4750-4754) the metal shots show nothing; that the two parts
  are one diffusion there rests on the clean shot's tan in the margin and on the absence of any second line. The
  clean shot in the open part of the column is dark and reads nothing (trap 28).

### Piece `k3s`: K3's load has no second strip (the `?D 4894,8805:4932,8836` is removed)

Run 9 drew a second, uncertain strip of the load under the poly east of the tie box, from the clean shot's colour
("as red as the plate"). It would have to enter the VCC box under the middle rail on that box's west side, and that
side is closed there. `tools/px.py col 4931 8798 8886 3 acid1b,acid1,metal1`: the box's west outline is dark on
y 8807-8837 (clean shot 85-98 / 59-78 / 54-68; chip 1's other stripped shot 32-43) and open only on y 8843-8867
(tan, 180-209 / 140-185 / 109-142), the rows of the plate's strip. `px.py col 4927` (between the poly's east edge
and the outline, inside the rail's protected margin): pinkish, 158-164 / 114-127 / 93-102, on y 8810-8834 (field
under the margin; green minus blue 20, where poly there is salmon with 40-50) against 197-211 / 135-162 / 107-122
on the strip's rows. `tools/lc1_mat.py acid1b r 4919 4943 2 8798 8886 4` and the same at `s3` (`... 9578 9666 4`),
at `e` (`4967 4993 2 8668 8756 4 --rot180`) and at E4 (`4963 4993 2 9450 9538 4 --rot180`): at all four the outline
column (67-98) runs along the upper block's rows and opens (200 and more) only along the plate's. The poly itself
is one block from the tie box to the pad (`px.py col 4908 8796 8884 2 all`), crossed by two lines, y 8838-8844 and
y 8868-8874: the edges of the one strip under the plate. Whether X's diffusion runs some way east under the block
beyond the tie box is not seen and joins nothing (the poly is X's own net).

### Piece `k4s`: the strip from node T to the plate of K4's load is diffusion (Ambiguity 16 (a) closed)

`D 4886,8970:4900,9020`. `tools/lc1_mat.py metal r 4870 4912 2 8948 9052 4 --r 0` (single pixels): one bright strip,
x 4888-4898 (145-164 at x 4890-4894), on every row from node T's band (y 8960-8968: 130-176 from x 4880 to x 4896)
to the open diffusion above the plate (y 9024-9032: 162-172 from x 4878 to x 4896), **with no line across it at
either end** (a diffusion's edge against field is a line of 19-50 here, as the band's own south edge beside the strip, x 4876-4884,
y 8976-8980). Chip 1's metal shot: 140-167 on every row of the same columns;
chip 2's stripped shot (`lc1_mat.py acid r 4878 4906 2 8952 9048 4 --r 0`): 110-143 at x 4888-4894 on every row;
the clean shot a bright stripe x 4896-4900 (162-194) from y 8960 to y 9036, unbroken. A strip of field between the
band and the open diffusion would be cut off from each by an edge line; there is none in any shot. Classed over
its whole width (`tools/eof_band.py v strip 4882 4904 8980 9012`): chip 2's metal shot 144 / 123 / 76, red minus
green +21.1, the stripped shot +9.5: with the diffusion bands of piece `col` (+20 to +25, +5 to +11), not the field
bands (+10 to +13, -2 to -9). Run 9's "field-like, -5 to -24" was the strip's east flank alone: across the strip
red minus green runs from +47 at x 4888 to -17 at x 4898 (trap 38). The copies (`lc1_mat.py metal r` and `metal1 r`):
`s3` `4880 4904 2 9732 9816 4` (142-174 on every row at x 4890-4896), `e` `5008 5032 2 8518 8602 4 --rot180`
(143-177 at x 5014-5018), E4 `5008 5032 2 9300 9384 4 --rot180` (144-175 at x 5016-5018): the same, no line across.
Not seen: the strip's own edges against the two polys beside it (each a single dark band of 10-12 px with the
poly's edge), and what lies under the ringed box's outline at the head of the long poly (Ambiguity 16 (b), as
before).

### Second batch: the cells' ties read at this file's copies (R35(b)): three firm, two left uncertain (Ambiguity 18)

The five load ties that this file has only as the cells' `?` items (`tl1_ua`, `tl1_ub`, `tl5_inv`), each read at its
own place by the method of "Run 11", piece `dtie`: number matrices of the copy against the master turned the same way
(`tools/lc1_mat.py`), colour profiles down and across the box (`tools/px.py`), in the clean shot and, where they read,
in the two fringed stripped shots and the metal shots. A tie is drawn firm, outside the cell and on the cell's
uncertain items, where the copy reads as the master does; two do not, and stay the cells' `?`. `tools/sameconn.py
da7f866a` (the package alone, and every file): `connections identical`. `tools/unsure.py --equations`: 1,225 of 1,543
firm (1,223): `lc2_w8688` and `lc2_w8822` (latch C) are firm. Overlays on the clean shot, 8x: `r12_ov_btua.png`,
`r12_ov_ctua.png`, `r12_ov_ctub.png`; every command and number in `cache/scratch/lc2/survey.md`, "Run 12, batch 2".

**Piece `ctua`: latch C's lower unit (`tl1_ua`), firm.** Latch D's copy 736 px north, number for number.
`P 5975,8848:5992,8883`, `D 5977,8834:5991,8860`, `B 5973,8841:5994,8866`.

| What | Reading | Command |
|---|---|---|
| the node's strip into the box | strip 170-195 (y 8832-8840); a saddle of 113-125 on y 8842-8843 at x 5979-5987 where its edge line would close the box; the same line beside the box 44-59 (x 5963-5967) and 30-51 (x 5993-6001) | `lc1_mat.py acid1b r 5961 6005 2 8832 8856 1 --r 0` |
| the box | interior cream x 5979-5987, y 8846-8858 (186-208/151-177/118-130), no green hole; outlines x 5972-5975 (68-90) and x 5993-5999 (49-63); green field east (x 6002-6008) | `px.py col 5985 8826 8886 2`, `row 8858 5951 6017 3` |
| the plate's bar on the south band | salmon y 8872-8880, x 5957-5989; orange poly in the open at x 5949-5957 in both metal shots | `px.py row 8877 5941 6011 4 acid1b,metal,metal1` |
| chip 2 | dark throughout (28-97) under the ghost of the thin metal, as at latch D: the reading is chip 1's clean shot | `px.py col 5985 ... acid` |

**Piece `btua`: latch B's lower unit (`tl1_ua`), firm.** The master flipped north-south ((x + 3059, 12893 - y)).
`P 5744,8372:5762,8405`, `D 5745,8358:5761,8384`, `B 5741,8365:5765,8390`.

| What | Reading | Command |
|---|---|---|
| the node's strip into the box | strip 150-180 (y 8356-8364, x 5741-5761); saddle 120-130 on y 8366-8367 at x 5747-5755; the same line beside the box 25-51 (x 5731-5741) and 40-66 (x 5761-5769) | `lc1_mat.py acid1b r 5731 5775 2 8356 8380 1 --r 0` |
| the box | interior cream x 5747-5757, y 8369-8384 (182-204/151-175/113-128), no green hole; side lines x 5739-5743 and x 5761-5765 (41-75); green field on both sides (x 5719-5722, x 5770-5776). About 5 px north of where the cell puts it | `px.py col 5751 8350 8410 2`, `row 8382 5719 5785 3` |
| the bar | salmon y 8396-8402, x 5745-5793, without a break east to the plate | `px.py row 8401 5725 5795 4` |
| chip 2 | reads here: strip 185-192, saddle 104, interior 154-198, south band 61-93, bar 170-197 | `px.py col 5751 ... acid` |

The thin metal `clk_w` (x 5749-5762) passes over the box; no contact (`notes/blocks/eof.md`, piece `m5756`).

**Piece `ctub`: latch C's upper unit (`tl1_ub`), firm.** `lc1`'s copy (latch D's upper unit; `notes/blocks/lc1.md`,
"Run 4", piece `tie`) 736 px south. `P 5990,8733:6003,8769`, `D 5977,8733:5999,8746`, `B 5982,8730:6005,8750`.

| What | Reading | Command |
|---|---|---|
| the tab | the bar's tab comes north out of the thin metal's cover as orange poly in the open, x 5990-5998 (141-179/105-138/58-70; chip 1 110-151/75-99/40-59), end x 6000-6002 | `px.py row 8763 5966 6010 2 metal,metal1,acid1b` |
| the box under it | down x 5998: field y 8706-8721; dark band y 8724-8733; plain centre y 8736-8742 (poly on bare silicon 135-137/109/49-54); dark band y 8745-8757; the bar from y 8760 | `px.py col 5998 8706 8770 3 all` |
| the node's strip into the box | on the box's rows (y 8734-8742): strip 175-202 (x 5974-5978), saddle 107-116 at x 5982 (129-144 at x 5980), interior 141-189 (x 5984-5990); north of the box the strip's east outline reads 53-78 (x 5986-5994, y 8712-8720) | `lc1_mat.py acid1b r 5966 6012 2 8712 8760 2 --r 0` |
| chip 2 | a line x 5984-5986 on the box's rows, 81-91 (60-87 one column on): within the thin metal's margin lines beside it (60-95; trap 4); `lc1`'s copy has 45-57 there | `lc1_mat.py acid r 5966 6012 2 8722 8752 2` |

**The saddles against the strip's own edge line under the same metal** (review round 21, note 1; confirmed by the
tracer). The lines "beside the box" in the tables above lie in the open gap between the rail's and the thin metal's
margins at `btua`'s west side (x 5731-5741) and `ctua`'s east side (x 5993-6001), where the clean shot is dark anyway:
they are poor controls. Against an edge line of the same strip under the same metal the saddle is still the weaker
and narrower line: `btua` 112-124 on two rows (y 8366-8367) against 82-93 with five rows under 110 (y 8334-8337,
`lc1_mat.py acid1b r 5745 5759 2 8328 8342 1 --r 0`); `ctua` 113-125 against 88-91 (y 8812, `r 5977 5989 2 8806 8816
1`); `ctub` 107-116 at x 5982 against 80-91 at x 5978-5980 (y 8636-8660, `r 5972 5990 2 8636 8660 6`). The firm ties
they are compared with read the same way (latch D's 117-126, `lc1`'s copy 107-114; the masters turned: `tl1_ua`
142-156, `tl1_ub` 108-139). `btua` has two more shots (chip 2's stripped shot, saddle 95-106; chip 1's fringed shot
88-114), `ctua` one (chip 1's fringed shot: saddle 90-118 at y 8844-8846, flanks 2-45); **`ctub` rests on the clean
shot alone** (note 2: chip 1's fringed shot has 30-45 at x 5986-5988 on the box's rows, and the same line over field
north of it, 28-56 on y 8628-8668: it shows nothing either way; in the clean shot the strip's edge line at x 5980,
42-54 north of the box, is absent on the box's rows, 129-135, and the interior is cream, 186-193/162-172, where field
under the same margin is 126/153/100). `ctub`'s "tab" is the cell's poly column from the lower unit's third pull-down
row (open orange poly x 5990-6001, unbroken y 8758-8800 in both metal shots: `px.py col 5996 8752 8804 4`); its join
to the bar under the metal's edge is seen in the clean shot only (salmon to red-brown, no outline): the same net
(note 3). At `btua` the plate's foot begins at x 5769 on y 8386-8394 (`px.py row 8390 5757 5793 3`), where the cell
draws x 5781: the same poly (note 4).

**Not firm: latch B's upper unit (`tl1_ub`) and the `tl5_inv` copy below latch C.** At both the shots disagree; the
cells' `?` items stay, and the numbers are in Ambiguity 18. They mark `lc2_w8215` (and with it `lc1_w7733`, the same
latch's other node) and `tl4_w4068`.

Not seen at any of the five: poly through a box's band (the standing of every buried contact).

## Run 13 (2026-12-12): node D's box drawn; four standing readings checked by measurement (Ambiguities 3, 5, 9, 13, 15)

One new pair of shapes (piece `boxd`) and four re-reads that change no geometry. No net changed: `tools/t.sh lc2
sameconn.py 3fa60834` and `.venv/bin/python tools/sameconn.py 3fa60834`: `connections identical` (the stub has no
name and no other end). Full extraction 2,449 nets, 5,109 transistors, 0 errors, 0 warnings; `tools/unsure.py
--equations`: 1,225 of 1,543 firm, 902 uncertain items (as before). Every tool cited is in git; views `r13_boxd.png`
(3.2x, four shots), `r13_boxd_copy.png` (the mirror box, the same), `r13_noded.png` (2.1x), `r13_sv1.png`,
`r13_sw1.png` (1.6x, 1.9x), overlay `r13_ov_boxd.png` in `cache/scratch/lc2/`; the measurements with their commands
in `cache/scratch/lc2/survey.md`.

### Piece `boxd`: node D's output box and its poly stub (Ambiguity 9): drawn

`P 5596,9112:5634,9134`, `B 5616,9106:5652,9140`.

- **What is there.** A rounded rectangle x 5592-5652, y 9108-9138, half under the west thin metal (x 5619-5633).
  `.venv/bin/python tools/lc1_mat.py metal r 5586 5660 2 9102 9144 2 --r 0`: the outline's west end x 5590-5596
  (65-88) on y 9112-9134, its north side y 9108-9112 (17-90) and south side y 9134-9140 from x 5596 east; on the east,
  dark from the thin metal's edge line to x 5650 on rows 9112-9132 (23-73), rising at x 5652-5654, where the rows of
  node D above and below the box read plain ground in that gap (125-162 at x 5644-5658 on rows 9100 and 9146;
  `lc1_mat.py metal r 5606 5670 2 Y Y 1`, chip 1's metal shot the same: 35-73 against 132-152).
- **Its west part is poly, and the poly runs on under the thin metal.** Interior x 5598-5610, y 9114-9132: red 99-167
  with blue 42-71 in chip 2's metal shot (`lc1_mat.py metal b 5586 5622 2 9102 9144 2 --r 0`; the ground west of it,
  x 5586-5588: blue 73-85). Under the thin metal, chip 2's stripped shot is red over green by 51-79 at x 5622-5628 on
  rows 9116-9132 and -42 to 6 at the same x on node D's rows north and south of the box (y 9102-9106, 9140-9144;
  `lc1_mat.py acid rg`, same window): poly on the box's rows only. It falls to 8-37 at x 5632 and to -9..20 at
  x 5634-5642.
- **The stub is closed.** West of the end's outline the clean shot has the green rim of open poly (x 5592-5596, red
  minus green -18 to -34) and field beyond; rows 3 and 4 (y 9068-9090, 9156-9176) are apart from it, with plain ground
  between on rows 9102-9104 and 9142-9144 (chip 2's metal shot 131-169 from x 5586 to x 5606).
- **The box lies inside node D.** Node D's diffusion is north, east and south of it: tan under the thin metal on rows
  9100 and 9146 (clean shot 144-193 at x 5624-5640) and plain between the box's east outline and the rail (x
  5654-5658, 116-153 on the box's rows, as on the rows above and below). A closed outline with diffusion on three
  sides and poly entering from the fourth is a buried contact's window.
- **The build.** It is the mirror image, about x 5869.5, of the output box of the inverter below latch C (the
  `tl5_inv` copy: the cell's `B 5161,4794:5205,4830` lands at (6094-6138, 9105-9141), its poly leaves east to a pad),
  as the AND-OR-INVERT's load and tie are the mirror image of that inverter's. Here nothing takes the output from the
  box (the output row leaves from the plate, piece `ltie` of run 11), so the poly is a stub, like the one on latch B's
  box.
- Not seen: the contact itself (the box's centre is under the thin metal; the clean shot is cream there, 146-203 at
  x 5624-5636, with no hole: run 5's and its reviewer's "no contact of the metal" stands; review round 22: the metal
  keeps its width, x 5622-5634, over and beside the box, and the box's centre is solid in all three stripped shots
  against the hole of the metal's own pad (5558,8450)). Over the box's north half the thin metal's centre is dim
  orange in chip 2's metal shot (`px.py col 5628 9110 9134 4 metal,metal1`: 126-142 / 78-89 / 52-54 on y 9114-9118)
  and bright in chip 1's (176-207 / 142-187): 8 px, a pass over the box's outline (trap 22), not a break. If the stub were not tied,
  it would be a poly island on node D's edge: no net depends on it either way.

### Piece `k3g`: the strip x 4818-4838 is a gate (Ambiguity 15 closed)

No geometry change. Run 9 inferred the channel (N has no other way out); it is now read.

- `.venv/bin/python tools/lc1_mat.py metal r 4796 4872 2 8804 8950 4 --r 0` (and `metal1 r`): along the strip the
  rail's metal ends at x 4812; then a line at x 4814-4816, a sliver x 4818-4822 (83-176), a line x 4824-4826 (66-102),
  the body (x 4830-4836: 115-169), a line x 4840-4844 (68-116), and X plain from x 4848 (135-174 at x 4848-4854). The outer two lines
  are 27 px apart, a gate's length, and the first of them is the rail's edge. **The sliver is open poly, not metal**
  (review round 22; `tools/t.sh lc2 px.py row 8868 4808 4846 2 metal,metal1`: 111-136 / 76-103 / 30-59 and 130-166 /
  80-110 / 36-51, orange), so the poly begins at the rail's edge. The middle line is as deep over field as over the
  channel (66-102 on every row from y 8816 to y 8940) and decides nothing; what it is, is not known (at the turned
  copy it lies 8 px further from the rail, the outer two staying 27 px apart).
- **E's two edge lines cross the poly.** Row 8832: dark right across, from under the rail to x 4842 (13-43 on the
  strip in chip 2, 25-67 in chip 1), X plain beyond (93-163 from x 4846). Rows 8900-8904: dark right across the strip
  (19-62; 24-51) and on across X's foot. Between them the body reads 115-169 on every row; south of them, where the
  strip runs over field to its end (rows 8908-8940), no row is dark. A diffusion edge under a poly is such a dip
  (trap 38); a strip lying in a field gap between two diffusions would have E's edge turn at its west flank.
- **One line on each flank.** E (under the rail's east part) lies against the strip's west line and X against its east
  line (x 4840-4844, 4-6 px) with no second line and no ground between. The west flank is under the rail's edge, so the
  metal shots show it only as that one line: there the reading is the clean shot's (review round 22: E tan on y
  8838-8894 down x 4808, pink north and south of it, no outline east of it before the poly; the east line single on
  the channel's rows and doubled north of y 8836, where X's edge and the poly's part).
- **The copies.** `eof`'s `s3` (`lc1_mat.py metal r 4800 4860 2 9600 9692 4 --r 0`, `metal1 r`): dark across on row
  9616 (22-41; 32-46) and row 9684 (27-45; 24-40). The turned copy (`metal r 5052 5112 2 8642 8734 4 --r 0 --rot180`):
  row 8722 (24-54) and rows 8654-8650 (28-52 on the part of the strip that the rail's metal does not cover, x
  5070-5078). `lc3`'s E4 (`metal r 5052 5112 2 9424 9516 4 --r 0 --rot180`): row 9504 (26-62) and row 9432 (23-74).
- The clean shot's peach on the strip (run 9's doubt) is the rail's protected margin, which covers the strip's west
  half; chip 2's stripped shot was not read again. The copies were read by these profiles, not by overlay.

### Piece `a3`: `rst_ck`'s metal on latch C's data poly: no contact, one metal (Ambiguities 3 and 5 closed)

No geometry change. The metal x 6422-6440 lies on the poly x 6420-6443 for y 8117-8181; a contact would join `rst_ck`
and `tl3_w3982`.

- **The three stripped shots through the centre, against a certain contact of the same poly** (trap 26): the pad
  (6470,8127), 40 px east, where the poly's top ends under the metal x 6462-6480. `tools/t.sh lc2 px.py col 6470 8100
  8154 3 acid,acid1,acid1b,metal,metal1`: a hole on y 8121-8130, chip 2's stripped shot 157-177 / 156-163 (red equal
  to green), chip 1's fringed shot 97-161 / 90-153; the clean shot is vivid orange there with no green (trap 26's
  converse). `px.py col 6431 8096 8190 3` (same shots): solid poly from y 8123 to y 8180, 161-208 / 108-155 and
  202-223 / 133-174, red over green by 30 or more and by 49 or more on every row.
- The same as maps: `.venv/bin/python tools/lc1_mat.py acid rg 6454 6488 2 8112 8144 4 --r 0` and `acid1 rg` (the
  pad): -14 to 17 at x 6468-6474, y 8124-8128, and -59 to -24 at the hole's centre (x 6472-6476, y 8124-8128), inside 40-90.
  `lc1_mat.py acid rg 6414 6448 2 8116 8184 4 --r 0` and `acid1 rg` (under the metal): chip 1's fringed shot 25-89 at
  every sample of x 6424-6436 from y 8120 to y 8184; chip 2's low only on two patches 4 px wide at the poly's west edge (x 6424-6426: 0-21
  at y 8128-8132, run 3's "paler spot", and 7-16 at y 8144-8148), where chip 1's is solid (37-57). No hole of a
  contact's size in either, and the metal keeps its width (run 3). **A third pale place in chip 2's stripped shot**
  (review round 22): a band across the poly at y 8156-8162, red over green by 13-33 at x 6428-6436 (`lc1_mat.py acid rg
  6424 6440 2 8152 8166 2 --r 0`), which runs on east along the north edge of the horizontal metal: the edge of the
  metal's ghost, not a hole (chip 1's fringed shot 33-73 on the same samples; no ring in either metal shot).
- **The line across the east turn is the poly's east edge** (Ambiguity 5). `lc1_mat.py metal r 6424 6470 2 8140 8200 4
  --r 0` (and `metal1 r`): on the turn's rows 8168-8176 the line's minimum is at x 6444 (52-68; 45-69), about 8 px
  wide with bright metal on both sides (183-214 and 166-234 in chip 2); south of the metal, in the open, the poly's
  east edge line has its minimum at the same x 6444 (rows 8188-8200: 44-70; 58-72), and north of the turn it runs under the metal's
  east edge. One line in line with an edge beneath, not two metals' edges with ground between.

### Piece `a13`: the diffusion under tracks A, B and C is `ur`'s drawing (Ambiguity 13, old Not done 3); two notes

No geometry in this file (a comment at `D 4588,8354:4756,8424`).

- `ur` run 5 (piece C; reviewed there, its round 4) and run 4 drew it in `trace/ur.txt`: the wide part `D
  4440,8344:4598,8430`, which overlaps this file's box by 10 px, the tongue `D 4440,8425:4527,8538`, the strip under
  track A `D 4459,8533:4494,8645` and `D 4457,8640:4497,8770` to `sl4`'s source box, and the side box under track A
  from y 9085 (review round 14's "diffusion under track A from y 9083 south"). `vss` to `vss`; no poly across, no
  contact of a track.
- This run's own cuts agree: `tools/t.sh lc2 railprof.py 4468 4482 8300 9233` (and `4510 4524`, `4555 4569`): diffusion
  under A y 8337-8778, under B y 8352-8546, under C y 8352-8438; `px.py row 8320`, `8390`, `8480` (`4440 4600 4 all`):
  the clean shot under each track pink at y 8320 and tan (200 / 179 / 133) at y 8390, at y 8480 tan under A and B and
  pink under C; in the gaps at y 8390 the clean shot has the dark bar of trap 2 (63-73 / 49-67 / 46-67) where at
  y 8320 it has the olive strip of field (92-110 / 102-123 / 48-58); no edge line between track C and the open green
  of this file's box (x 4576-4600).
- **Two green patches of the clean shot in the south-west corner are not diffusions** (`.venv/bin/python
  tools/opendiff.py 4400 8300 4760 9233`): (4535-4590, 9006-9027) is the 8 px rim between the outline of track C's end
  pad and the row y 9020-9034 (`px.py col 4560 9000 9120 4 all`: green only on y 9018-9026, an edge in the metal
  shots); (4603-4633, 9092-9110) is 12 x 16 px of ground between the ring of the pad (4604,9080) and the L metal
  (`lc1_mat.py acid1b rg 4580 4670 4 9056 9140 4`), touching nothing. The plain areas south of them ((4560,9085),
  (4640,9180), (4660,9160)) are field: clean shot 158 / 142 / 100, chip 2's stripped shot red equal to green.
- **The "strip under the VCC rail" (5857-5878, 8110-8152) of the old Not done is field** (trap 1). `lc1_mat.py acid1b r
  5836 5900 4 8092 8168 4` (and `rg`): on rows 8116-8148 pink within 12 px of the rail's two edges (179-202, red over
  green by 57-88) and grey-khaki along its centre (x 5860-5868: 137-164, -6 to 25); the VCC boxes north (to y 8104) and
  south (from y 8160) are flat tan (173-204, red over green by 15-49) behind a dark line each.

## Run 14 (2026-12-23): the open parts re-read in the chip-2 shots (R16)

Re-read item R16: gates and channels decided from `tools/classmap.py` or `tools/railprof.py` in an open area are to
be looked at in the chip-2 shots, where poly is orange. This file cites `tools/railprof.py` for every stack (under
the rails, where it is right), and each stack runs on beside its rail in the open; so everything of `trace/lc2.txt`
with no metal above it was re-read, as `lc1` run 5 did for its column. Method:

- `.venv/bin/python tools/wl_open.py 4400 8067 6450 9233 --cal` (the photo class of every open pixel against the
  drawn geometry; here drawn diffusion 166/132/84 in the metal shot and 155/136/83 in the stripped shot, drawn poly
  163/118/58, undrawn ground 163/138/85 and 149/144/90): 64 groups of 80 px2 or more. Those on a gate, a load or a
  node were each measured (below). The rest are the stripped shot's red shoulder beside a metal (trap 40): strips
  4-21 px wide along the east side of a thin metal or of a rail (x 6360-6373, 6187-6203, 6275-6293, 6074-6080,
  5776-5780; (4990-5008, 8155-8195) beside rail 2; (5147-5168, 8067-8108); (4813-4822, 8179-8195)), of which three
  were sampled: one stretch of plain ground with no line round it (`tools/wl_edges.py row 8088 5100 5200`, `row
  8187 4790 4850`, `col 5005 8030 8160`); and slivers 2-5 px wide along edges. On the copies of `tl1`'s and
  `tl5`'s cells (latches B, C, D and the inverter below latch C) there are only such shoulders: the slivers x
  5776-5780 beside `clk_w`, (6129-6140, 8776-8796) and (5993-6005, 8487-8495), the last in the 30 px gap between
  the thin metal x 5974 and the VSS rail, where `wl_edges.py col 5999 8290 8510` has one stretch of plain ground
  210 px long (169/144/86, stripped 160/145/94) with no line across.
- `tools/wl_edges.py col` down every load gate, tongue and strip and `row` along every gate row, in `metal` and
  `acid` (with `metal1`, `acid1b` where a reading rests on them): where the dark lines lie and the colour between.
- Views in both chip-2 shots with the trace outlined: `r14_g9.png` (2.35x), `r14_g9load.png` (5x), `r14_col.png`
  (2.35x), `r14_uload.png` (5.5x), `r14_k12.png`, `r14_k34.png`, `r14_copy_n.png` (2.1x); overlays after the
  changes `r14_o_colB.png` (2.5x), `r14_o_g9box.png` (6x). The measurements with their commands are in
  `cache/scratch/lc2/survey-run14.md`; every command is a shared tool.

**What changed**, all of it geometry (the same transistors on the same nets):

| Where | Drawn before | The photos | Evidence |
|---|---|---|---|
| upper load of the gate column (the inverter `lc2_w8907`'s) | a poly bar `P 5776,8909:5800,8942` on the strip west of the plate, one poly with it (channel L 60) | the strip is bare from the thin metal to the plate's edge at x 5795; the plate alone is the gate (W/L 29/39) | `wl_edges.py row 8925 5760 5850` (four shots): plain 162/127/83 in chip 2's metal shot (blue 83; stripped 152/127/80) from x 5771 to a line at x 5795, then the plate's orange (163/123/58) to x 5838. `col 5787 8880 8985`: field, a line at y 8904, the strip plain to y 8943 (158/133/81), the foot's poly from y 8953. `col 5818`: the strip's edges under the plate at y 8905 and y 8942. `r14_uload.png` |
| row 1 (the inverter's pull-down) | channel x 5650-5708 (W 58) | from x 5640, the thin metal's edge (W 68) | `wl_edges.py row 8948 5596 5740`: no line crosses the row in the gap x 5642-5659 in either chip-2 shot; `col 5650 8890 9245`: diffusion against both edges of the row there (the arm y 8914-8931, 156/128/82 and stripped 150/134/84; below it y 8968-8978, 155/126/74 and 148/126/79). The clean shot is not channel-bright under the west thin metal (214/159/112 at x 5611-5632 against 238/170/119 under the rail), so the edge is at the metal's east edge line (x 5638) |
| node B west of the rail | one box x 5640-5712, y 8962-9010 | a strip y 8962-8982 below row 1, then **field** at (5641-5661, 8984-9005), then the column | `wl_edges.py col 5650`: a heavy line at y 8983 (25), plain 159/144/79 with the stripped shot 144/145/82 (red equal to green: field) on y 8987-9001, a heavy line at y 9006; `col 5642`, `col 5658 8955 9030` the same two lines; `row 8994 5625 5770`: field x 5641-5658, a heavy line (18) at x 5663, the box under the rail east of it. No poly there: node B is one net either way |
| gate 9's tie box | `B 4878,8113:4907,8130`, inside the drain band | the box hangs below the band: ring x 4882 / 4908, y 8119 / 8142, interior x 4886-4903, y 8123-8137; the band runs along its north side, y 8104-8119 | `wl_edges.py col 4893 8095 8165`, `row 8131 4860 4925` (both chip-2 shots and the clean shot); `r14_o_g9box.png` |
| gate 9's drain band between the load's strip and rail 2 (review round 23) | south edge y 8128 | the line y 8124-8127; below it a sliver of 4 px and the foot's edge at y 8137 | `wl_edges.py col 4870 8092 8166`, `col 4878`, `col 4916`, `col 4930` (both chip-2 shots); the reviewer's `a_tie7.png` (7x). Drawn to y 8123; east of the rail the band ends at y 8132 (`col 5005`), inside the pull-down's own box as drawn |
| the stack south of the copy, east of the rail (review round 23) | a "dead-end tab" (5154-5202, 9163-9176) above the gate's diagonal, field below the diagonal (round 17; this run's first reading agreed, from `col 5168`: 145/125/85 below the diagonal against 149/117/84 on the tab) | the tab's east edge line, x 5204, runs on south across the gate's poly and the next row; the ground west of it below the diagonal is diffusion. It is the column of `lc3`'s stage E4 beyond the rail (the cell's `D 4708,8975:4752,9175`, which `lc3`'s `@inst lc2_ff ... tag=e4` draws here): this file's hand-drawn stack is the top of that copy | `wl_edges.py row 9210 5185 5250`, `row 9249 5140 5250` (a line of 24-27 at x 5204 with poly on both sides), `row 9230 5150 5250` in four shots: west of the line 155/131/85, 161/117/69, stripped 136/130/73; east of it 143/132/80, 144/121/63, 117/120/71 (red over green by 24, 44, 6 against 11, 23, -3). The reviewer's `d_stack.png`, `d_stack_e.png`. Drawn `D 5154,9163:5202,9256`. The transistor is the same one (gate `lc2_w9034`, `vss` to `lc2_w9171`): the full extraction had it at 111/22 already through `lc3`'s copy |

`tools/t.sh lc2 sameconn.py 10a1e0fa`: `connections identical`, and `.venv/bin/python tools/sameconn.py 10a1e0fa`
(every trace file): `connections identical` (2,564 nets, 5,418 transistors, 0 errors, 0 warnings before and after).
Sizes in the extraction: row 1's pull-down 68/19 (58/19), the upper load 29/39 (30/60).

**What is as drawn** (no change), piece by piece:

- **Gate 9** (`rst_cnt` = NOT `lc1_w7990`). Load gate: lines across it at y 8061 and y 8130 only (`col 4828 8035
  8165`), channel W 69. The strip east of it: lines at x 4848 and x 4865 on `row 8082`, at y 8061 and y 8132 on `col
  4857` with none at y 8100: one piece with the band, as `lc1` run 5 read the strips of its gates 1, 4, 5, 7. By
  colour the strip is not told from field (metal shot 154/140/87, stripped 147/148/90, clean 153/122/92 at
  (4857,8085)): it is diffusion by its outline, as there. Pull-down: a line across the row at x 4909 in all four
  shots and the east edge at x 5042 under T1 (`row 8082 4880 5070`; T1's own lines are x 5028 and x 5051); `col 5005`
  and `col 4916`: the tab above the row from y 8053, the band below it to y 8127-8132, east and west of rail 2 alike
  (W 131 as drawn; `lc1`'s gate 8, 150 px north, has no device east of the rail).
- **The gate column south of latch B.** Rows 2-5: the clean shot is channel-bright from x 5623 to x 5750 (235-240 /
  166-175 / 112-119) and not beyond the lines at x 5619 and x 5755; no line crosses a row inside either gap (x
  5642-5659, x 5722-5740) in chip 2's metal shot (`row 9036`, `9079`, `9166`, `9210`, each `5585 5790`): W 136.
  Nodes C, D, E (`row 9058`, `9125`, `9188`): tan x 5622-5751 in the clean shot, and in the gaps the stripped shot
  is red over green by 14-28. East gap above the column: field y 8931-9007 (`col 5730`). Lower load: the tail plain x
  5772-5787, the plate x 5792-5833 (`row 9123`), the strip's edges under it y 9106 and y 9143 (`col 5813`), the tail
  from y 9042 to y 9144 without a line across (`col 5783`).
- **The flip-flop cell `lc2_ff`, at the master.** K1's third pull-down: lines across its poly at x 4838 and x 4877
  (`row 8479 4796 4935`), the finger, the row, the tongue and the open diffusion in that order down `col 4857`. K2's:
  lines at x 4830 and x 4868 (`row 8645`); `col 4848`: finger, row, tongue, the tie box (y 8677-8703), the open
  diffusion to y 8750. K1's load: channel-bright y 8538-8560 between lines y 8534 and y 8565 in the clean shot (`col
  4912 8500 8600`). K2's load: lines across the plate at y 8720 and y 8749 (`col 4897`, `col 4912 8700 8765`). K3's
  vertical gate: lines across it at y 8833 and y 8903 (`col 4828 8795 8955`); the poly lies between lines at x 4825
  and x 4843 (`row 8820`, `row 8870`), about 5 px east of the drawn x 4818-4838 (left: the cell stands at four
  places, and it is inside what an edge allows). Node X: lines y 8801 and y 8902 on `col 4855`, x 4843 and x 4868 on
  the rows, dim plain ground between (139/123/69), tan under the output metal's margin in the clean shot (181/156/120
  on y 8877-8900). K3's load: lines across the plate at y 8842 and y 8871. K4's load: `row 9070 4836 4940` has poly
  x 4857-4869, a line at x 4874, poly x 4878-4899, a line at x 4904, poly x 4908-4920: one plate with the strip under
  its middle (W about 26, drawn 22); above the plate the strip is plain between lines x 4874 and x 4903 (`row 9028`),
  and down it (`px.py col 4890 8950 9040 6`) no dark line crosses between node T's band and the plate (beside the pad
  box, y 8980-9016, the 12 px between the pad's ring and the gate poly are dim, 141/97/66: run 12's reading of this
  strip stands on its four placements). Strip Z: lines at y 9042 and y 9175 only (`col 4845 9025 9190`), lines x 4834
  and x 4853 on the rows, field east of it; its colour is field's (stripped shot red equal to green), as every
  narrow strip here: diffusion by its outline. West of the rail every row has the diffusion's edge line across it:
  x 4700 on K1's and K2's five rows (the clear's also x 4738, the neck), x 4708 on K3's and K4's six (`wl_edges.py
  row Y 4670 4770` / `4680 4770`): run 12's reading, repeated.
- **The turned copy** (a master point (x, y) at (9910 - x, 17554 - y)): the same lines at the mirrored places: third
  pull-downs `row 9075` (x 5026, 5073) and `row 8909` (x 5043, 5081); K4's plate `row 8484` (x 5008, 5037); K3's gate
  `col 5084` (y 8651, 8723 in the stripped shot; channel-bright y 8656-8718 in the clean shot: here it lies under the
  east rail's edge, and chip 2's metal shot has three weak lines of 57-88 that neither stripped shot has); the edge
  line east of the east rail at x 5203-5212 on eleven rows; the loads (`col 5000 8954 9054` clean shot, `col 5015`).
- **The stack south of the copy** (the top of `lc3`'s stage E4: the cell's node Z, its last row and VSS node, drawn
  here by hand before the cell existed; its strip x 5060-5078 is the cell's strip Z). The gate is channel-bright x 5110-5155 between lines x 5106 and x 5160 (`row
  9190 5045 5215`, clean shot) under the rail, and east of the rail the diffusion runs on under the gate's diagonal
  to the line x 5204 (the table above; review round 23: the first reading here, field below the diagonal from one
  column's colour, was wrong); the strip x 5060-5078 is one
  outlined stretch from a line at y 9160 to the strip's edge (`col 5069`: 155/129/81, stripped +12, field north of
  it -9), with pink field between it and the VSS node on `row 9215` and tan from x 5075 on `row 9170`.

**Colour does not decide the open diffusions here.** The open diffusions east of the west rail read in chip 2's
stripped shot as red over green by 11-16 in their east parts (22-27 beside the rail, in the rail's shoulder; field -4 to
-8), and the narrow strips (gate 9's, Z) as field; the clean shot has the large ones green (116/157/86 at
(4850,8530), 137/150/95 at (4852,8728), against 151/124/82 on field at (4820,8755)). What was read is the lines: a
line across a gate poly at both ends of its channel, and an outline round plain ground. `tools/wl_open.py`'s groups
"D-on-field" on these are that colour, not field.

Not re-read by this run: the copies of `tl1`'s and `tl5`'s cells beyond the audit (their ties were read at their own
places by runs 11 and 12; their stacks are R46's and R35's); what lies under the rails and the thin metals (the clean
shot's part, not R16's); the wiring rows over field.

## Ports

`ports.d/lc2.txt` (kept in step with this). Latch B: enable `clk_lc` north on metal x 5560 at y 8067 (into
`lc1`; believed to run to (5558,7646)); clear `rst_c`, output `lc1_w7733` and data `eof_w16213` end on stubs
of their metals (pads (5472,8254), (5514,8341), (5558,8450): the metals run on, not followed); the rails vss
and vcc at y 8060/8067 and y 8560. Latch C's output Na `lc2_w8822` no longer leaves
the strip (run 4: it ends on the inverter below the latch); the VSS rail ends at y 9176.

Run 3 (latch D's lower unit and the bus field):

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `lc1_w7928` | M | 5918-5932, 8067 | out | the lower unit's node, by the thin metal to `lc1`'s upper unit (meets `lc1`'s port) |
| `lc1_w7928` (`lc2_w8083` (old name)) | P | 6401-6415, 8067 | out | the same node's row, north out of the strip (one net with the metal only through the cell's `?` tie) |
| `vss` | M | 6015-6063, 8067 | - | the east rail (meets `lc1`'s) |
| `clk_lc` | M | 6159-6177, 8067 | in | latch C's enable, north into `lc1`'s strip (no port of `lc1` there) |
| `clk_lc` | M | 6450, 8292-8310 | ? | its branch east (metal B) |
| `ck_out` | M | 6203-6221, 8067 | in | latch D's enable (meets `lc1`'s port) |
| `ck_out` | M | 6450, 8250-8268 | out | on east (metal A) |
| `rst_c` | M | 6248-6264, 8067 | in | latch D's and latch C's clear (meets `lc1`'s port) |
| `lc1_w7780` | M | 6287-6307, 8067 | in | latch D's data (meets `lc1`'s port) |
| `lc1_w7170` | M | 6332-6350, 8067 | ? | the metal of the pad (6341,8214) |
| `lc1_w7170` (`lc2_w8474` (old name)) | M | 5031-5047, 8067 | ? | run 6 (firm metal since run 11; edge lines x 5028 / 5050): the metal of the pads (5232,8214), (5428,8516), (5428,8648), (5429,8994), north as `lc1`'s T1 (meets `lc1`'s port) |
| `lc2_w8907` (the line `lc2` called w8450) | M | 5378-5394, 9233 | ? | round 7: the staircase's fourth line on south into `lc3` (to y 9707 by the follower) |
| `rst_cnt` | M | 5118-5136, 8067 | out | run 7: gate 9's output, north into `lc1` (no port of `lc1` there) |
| `lc1_w7990` | P | 5072-5092, 8067 | in | run 7: gate 9's input (meets `lc1`'s port) |
| `vcc` | M | 4755-4803, 8067 | - | run 7: rail 1 from `lc1` (run 8: on to the cluster's middle rail) |
| `vss` | M | 4928-4980, 8067 | - | round 10: rail 2 from `lc1` (run 8: on to the cluster's east rail) |
| `rst_n` | M | 5073-5093, 8067 and 5465-5481, 9233 | in, out | run 6: `lc1`'s M_c2 down the staircase and through the strip into `lc3` |
| `r10_b5_q` | M | 5422-5438, 8067 | in | run 6: row 4's metal, north into `lc1` (`follow.py`: to about (5541,7433)) |
| `lc1_w7170` | M | 5421-5437, 9233 | ? | round 3: the metal runs on south into `lc3` |
| `rst_c` | P | 6450, 8911-8936 | out | round 3: the poly from latch C's clear pad, south-east out of the strip |
| `lc1_w7733` | M | 5508-5524, 8067 | out | run 4: latch B's output Na, north into `lc1` |
| `rst_c` | M | 5466-5486, 8067 | in | run 4: latch B's clear (meets `lc1`'s port) |
| `rst_ck` | M | 6422-6440, 8067 | ? | from the north |
| `rst_ck` | M | 6450, 8163-8181 | ? | on east |
| `tl3_w3982` | M | 6462-6480, 8067 | in | latch C's data, north (20 px east of the strip) |
| `tl4_w4068` | M | 5967-5981, 8067 | out | run 4: the thin metal, NOT latch C's Na, north into `lc1` (`lc1`'s notes, Ambiguity 8: it crosses the upper unit) |
| `vcc`, `vss` | M | 5840-5890 and 5659-5705, 9256 | - | run 5: both rails drawn on to `lc3`'s pieces |
| `clk_w` | M | 5749-5763, 8067 | ? | run 5: the east thin metal, north through latch B into `lc1`; no contact found in the strip |
| `clk_w` | M | 5749-5763, 9256 | ? | run 5: the same metal on south (meets `lc3`'s) |
| `eof_w16213` | M | 5618-5634, 9256 | out | run 5: latch B's data, the west thin metal on south (joined to `lc3`'s metal x 5626) |
| `lc2_w9125` (`lc2_w9185` (old name)) | P | 5924-5940, 9256 | out | run 5: the AND-OR-INVERT's output poly, south into `lc3` (joined to the node through uncertain items) |
| `lc2_w9034`, `lc2_w9079`, `lc2_w9210` | P | 5545; y 9024-9044, 9068-9090, 9200-9220 | in | run 5: gate rows 2, 3, 5, drawn ends: they run on west |
| `vcc`, `vss` | M | 4924-4980, 4757-4820; y 9190 | - | run 9: the middle and west rails, drawn ends (they run on south into `lc3`) |
| `vss` | M | 4668-4712, 8067 | - | run 8: the west rail's feed, north into `lc1` (no port of `lc1` there); VSS by structure |
| `lc1_w7170` | M | 4466-4484, 9060 | ? | run 9: drawn end: track A runs on south past the pad (4473,9038) |
| `lc2_w8907` | M | 4508-4526, 8700 | ? | run 8: drawn end: track B runs on south (no pad to y 9150) |
| `lc2_w8475` | M | 4553-4575, 9190 | in | run 9: drawn end: the clock's L-shaped metal, from the south |
| `lc2_w9034` | M | 5247-5263, 9233 | out | run 10: the second flip-flop's slave output, south into `lc3` |
| `rst_a`, `res_b`, `lpstb_b`, `lc3_w9947` | M | 6450, y 8630, 8692, 8756, 9165 | ? | run 10: the four through lines at the east edge |
| the same four | M | x 6299, 6342, 6387, 6432; 9233 | ? | run 10: at the south edge, into `lc3` |
| `lc2_w9079` | M | 5509-5527, 9233 | in | run 10: row 3's thin metal, from `lc3` |
| `lc2_w9210` | M | 5334-5350, 9233 | in | run 10: row 5's metal, from `lc3` |
| `lc2_w9171` | D | 5062-5078, 9256 | ? | rounds 16-17: the top node of the stack south of the east column leaves by its strip, on into `lc3` |
| `vss` | D | 5104-5158, 9250 | - | rounds 17-18: that stack's VSS node, drawn to its end; `lc3`'s second gate starts at y 9252 |
| `vss` | M | 5084-5148, 9256 | - | round 16: the east rail on south into `lc3` |

Run 11 (2026-12-12): the rows "drawn end" of `lc1_w7170` (P 5400, 8509-8526), `lc2_w8907` (P 5240, 8941-8958; M 4508-4526,
8330, in the ports file only) and `lc2_w8298` (M 5249-5265, 8334) are taken out of this table and of `ports.d/lc2.txt`:
each wire is drawn on inside the strip since run 10 (the two rows into the east column's copy of `lc2_ff`, track B and
the fifth staircase line). `tools/openports.py --prefix lc2` listed the four as open ends; it lists none now.

## Ambiguities

1. The latch's load ties are `tl1`'s `?` items (in the cells), so `lc2_w8215` and
   `lc1_w7733` are DEPENDS in `unsure.py --equations`.
2. The gate widths are the cell's; the copy's rows were profiled only at their east ends in
   the noisy chip-2 stripped shot (Latch B, (c)).

3. **The metal x 6422-6440 over the top of latch C's data poly (y 8117-8181): no contact** (run 3). The metal
   comes from the north, lies on the poly x 6420-6443 for 64 px and turns east at y 8163-8181; the poly's top
   turns east to its own pad (6470,8127), on the metal x 6462-6480. A contact here would join `rst_ck` and
   `tl3_w3982`. Against one: both metal shots are bright along the 64 px with one dark bar at y 8110-8120 (the
   poly's top edge) and none below it, so no ring (`textmap.py 6396 8030 6462 8204 3 --acid`); the clean shot
   under it has values 3-5 and no hole; the poly is not a stub (it has its pad). For one: the clean shot under
   the metal is yellowish and speckled, not salmon (the clear's cross-under is the same colour under A and B,
   where a contact is impossible), and the chip-2 stripped shot has a small paler spot at (6426,8130), 6 x 9 px,
   at the poly's west edge. Working assumption: no contact. `e2.png` (4.6x, four shots), `e4.png`.
   **2026-12-12, run 13: closed, no contact. All three stripped shots through the centre line against the pad
   (6470,8127) of the same poly 40 px east: the pad has a hole in chip 2's and in chip 1's fringed shot, the poly under
   this metal has none along y 8120-8180 ("Run 13", `a3`). The paler spot at (6426,8130) is 4 px at the poly's west
   edge in chip 2 only.**
4. `lc1_w7928` and its row `lc2_w8083` (old name) are one net only through the `?` tie of the unit's load plate (the metal
   is on the plate, the row on the node's box): an alias, as `tl1`'s `tl1_w4287` / the wire `tl1` called w4095.
   **2026-12-12, run 11: the tie is read at this copy's own place and drawn firm outside the cell ("Run 11", `dtie`); the
   two names are one net without an uncertain item. The alias stays.**
5. The dark line 8 px wide at x 6439-6447 across the east turn of the metal x 6422-6440 (both chips) is read as
   the edge of the poly underneath, not a gap between two metals (bare ground between metals is 15 px or more
   here and 9-A in the chip-2 map; this is 3). If it were a gap, the piece east of it would be another net.
   **2026-12-12, run 13: closed. The line's minimum (x 6444) is in line with the poly's east edge line as it shows in
   the open south of the metal (x 6442-6446, y 8188-8200) and north of the turn: the poly's edge under one metal
   ("Run 13", `a3`).**

6. **The thin metal x 5967-5981 over three tie boxes: drawn uncertain, taken to pass over** (run 4). `tl5_tracks.py
   v 5972 8060 9215` finds no metal in either chip at y 8097-8136 (over the `?` tie box of latch D's lower unit, copy
   coordinates (5967-5995, 8113-8134)), y 8727-8759 (the tie box of latch C's `tl1_ub`, about (5988,8738)) and
   y 8833-8872 (the tie box of latch C's `tl1_ua`, (5968-5996, 8849-8870)). `textmap.py 5950 8090 5998 8150`, `5950 8718
   5998 8768`, `5950 8826 5998 8880` (with `--acid`): each is dark for the box's length; the first has a bright spot
   in chip 2 only (x 5974-5977, y 8111-8120; chip 1 has 4-6 there), the third a weaker one (chip 2 "CB" at y 8850,
   chip 1 none), the second none; the clean shot has no green hole on the metal's line in any of them. This is
   `tl1`'s open question about its thin metal W (re-read item R41): a contact on a tie box, a cut, or a metal that
   goes dark over the box. Here the metal's driver is known, which `tl1` did not have: it carries NOT `lc2_w8822`.
   A contact on the third box would tie the inverter's output to the plate of its own input's node, and one on the
   first to latch D's node `lc1_w7928`, another latch: neither is a circuit. A contact on the second (latch C's
   other node `lc2_w8688`, which is the inverse of `lc2_w8822` whenever the latch is settled) would be consistent
   but would make the inverter pointless. A cut at any of them would leave the stretch north of it without a
   driver here. Working assumption: one metal, no contact, as `tl3` drew its thin metals (its Ambiguity 11). The
   three stretches are `?M`, so the net's stretches north of each depend on them.

7. **Drain A: one diffusion, or a poly line with buried contacts** (run 5). The band under the rail (y 8913-8936)
   and its narrow arms (about 13 px between their edge lines) west to the contact box (5608-5640, 8904-8930) and
   east to the upper load are drawn as one diffusion. Against that: in the open gap at x 5730 the arm is dark
   red-brown in the clean shot and orange in the chip-2 stripped shot, as a poly would be, and the west box has
   poly values round its pit in the chip-2 stripped shot. For it: under the rail the clean shot shows one tan band
   with no line inside it (`h11.png`, 6.5x); a 13 px strip between two edge lines has no colour of its own
   (trap 4); and in the metal shots the gap's blue is 87-95, as diffusion (review round 5). Either way the same
   nets are joined.
8. **How the AND-OR-INVERT's output poly joins node D: not resolved** (run 5, after review round 5). The poly block
   below the lower plate (5797-5838, 9150-9198) is separated from the plate by a dark line at y 9143, which is
   also where the strip's lower edge runs under them (`px.py col 5818 9130 9210`: poly to y 9138, dark at y 9142-9146,
   poly again from y 9150). Either the block is the plate's continuation (drawn so, as an uncertain poly), or it
   is a separate poly whose ringed box (5813-5831, 9156-9178) is a buried contact onto a tab of node D's strip
   (not drawn). In both readings the row that leaves east carries node D, and the extraction joins them only
   through uncertain items (`lc2_w9125` is an alias). If neither holds, the row is another net and node D's only
   exits are its load and the box of Ambiguity 9. The plate's own tie is the box under its top bar.
   **2026-12-12, run 11: resolved for the join. The block is the plate's continuation: the dark line y 9140-9148 is one
   line of 8-10 px with poly directly on both sides in all four shots, the same as the line where the strip's upper edge
   lies under the plate ("Run 11", `ltie`). The `?P` is firm; `lc2_w9185` (old name) and `lc2_w9125` are one net. The ringed box
   reads like the tie box, has no diffusion entering it that is seen, and stays undrawn (Not done 3).**
9. **A box on node D under the west thin metal, (5594-5652, 9108-9138): not drawn** (run 5). A rounded rectangle in
   both chip-2 shots, poly-coloured west of the metal, diffusion tan under it, field west of it. It sits where the
   mirror image of the inverter below latch C has its output's buried contact, so it is probably node D's output
   box with a poly stub on it and no row leaving (as the stub on latch B's box). The thin metal over it is bright
   between two bars of 10-13 px with no hole and no widening: no contact (tracer and reviewer).
   **2026-12-12, run 13: drawn (`P 5596,9112:5634,9134`, `B 5616,9106:5652,9140`): the mirror image of the output box of
   the inverter below latch C, with a stub where that one has its row ("Run 13", `boxd`). It joins nothing new.**
10. **The east thin metal x 5749-5763** (`clk_w`) is drawn uncertain inside latch B (y 8114-8548: dim and 5 px
   west of its line, `textmap.py 5738 8108 5774 8206`) and over three stretches south of it where neither chip
   passes the metal test (`tl5_tracks.py v 5757 8920 9245 --half 6`). No contact was found on it anywhere in the
   strip, so its net is not known here.

11. **The row y 8898-8915 at drain A's box: a buried contact, drawn uncertain** (review round 7). The row comes from
   the pad (5386,8951) of the staircase's fourth line and ends at the west side of the box (5608-5640, 8904-8930),
   on which `eof_w16213`'s metal has its contact. The chip-2 stripped shot shows poly colour up to x 5596, a 3 px dip
   at x 5599 and tan-to-poly values on to the pit (`textmap.py 5590 8886 5626 8934 --acid`); the clean shot a dark
   line 7 px wide at x 5600-5607. A row that ends on a diffusion box behind the box's outline is how the outputs of
   `lc1`'s column leave their boxes, and the row has no other end here. Drawn `?P`/`?B`. If it is not a contact,
   the fourth line and the row are a net of their own with the pad (5190,8258)'s poly as their only other end.
   **2026-12-12, run 11: closed, a buried contact, drawn firm (`P 5598,8899:5640,8916`, `B 5604,8897:5642,8932`): the
   same profiles in five shots as `lc3_inv`'s two reviewed boxes of this build under the same thin metal ("Run 11",
   `a11`).**

12. **Latch K: the column west of the rail, and K1's clear** (run 8). **Closed, run 12 (2026-12-12): the column is
   diffusion, drawn firm, and the clear's transistor is there; read at all four placements of the cell ("Run 12",
   piece `col`). What follows is run 8's text.** Under the rail (x 4752-4800) the gates are certain
   (`railprof.py`). West of it, x 4702-4752, all five rows (1, 2, the row from track B, a, b) turn from peach to
   orange-red at x ~4700 in the clean shot, and are yellow-orange in the chip-2 stripped shot (the colours of the gate
   of K1's third pull-down); but the narrow strips between the rows measure near field there (red minus green -4 to
   +15 at x 4712 and 4728, y 8580-8628; 13-24 between rows 1 and 2), each being 10-15 px between two dark edge lines.
   Drawn as uncertain diffusion (`?D`). For rows 1, 2, a, b it only widens channels that exist under the rail. **For the
   row from track B it decides a transistor**: K1's output box to the strip above row a (K2's VSS node), gate
   `lc2_w8907`. Adopted because the row ends at x 4756 on nothing else (no pad, no box): without the column it
   would do nothing. `tools/unsure.py --equations lc2_w8552`: without the uncertain items the term goes.
13. **The west rail is VSS by structure only** (run 8): its feed x 4668-4712 comes from north of the strip. Also: a
   large open diffusion (4588-4741, 8354-8424; `opendiff.py`) beside the contact column is drawn as one with it (only
   the rail's etch line lies between them). **It is larger than drawn**: in the clean shot the area under tracks C
   (to y 8430), B (to y 8540) and A (the whole way south) is the pale tan of diffusion under metal, and the chip-2
   stripped shot has interference fringes there (`y16.png`, `y16_c.png`): not drawn, not understood (Not done).
   **2026-12-12, run 13: the diffusion under the tracks is drawn, by `ur` (its run 5, piece C, and run 4; `trace/ur.txt`):
   a wide part x 4440-4598, y 8344-8430 that is one with this file's box, a tongue x 4440-4527 down to y 8538 and a
   strip under track A on south to `sl4`'s source box; `vss` to `vss`, no poly across it, no contact of a track on it.
   This run's own profiles agree ("Run 13", `a13`). The rail's feed from the north is as it was.**
14. **Latch K, east of the rail** (run 8): two outlined shapes are taken as field: the strip (4812-4832, 8655-8705)
   west of K2's tongue (an outline that hooks from row a's end down to y 8708: `y9_m.png`), and the ringed end
   (4822-4842, 8466-8492) of the gate of K1's third pull-down, drawn as that poly's end over field. If either were a
   diffusion joined at both ends it would short an output to VSS, so neither can be.

15. **Gate K3: the strip x 4818-4838 as a gate** (run 9). That the strip crosses a diffusion joining E to X is inferred:
   N has no other way out (VSS above and below, no contact, nothing west), X has the load, and the edge lines of E
   (y 8834, 8904) run on under the strip. But the strip is peach there in the clean shot, not the orange-red of the
   other gates, and the chip-2 stripped shot is mixed (`px.py row 8855 4776 4876`). Drawn firm; if it is wrong, X has
   no pull-down at all. Also the second load strip (`?D`), above (run 12: not there, removed).
   **2026-12-12, run 13: closed, a gate. E's two edge lines (y 8832 and y 8900-8904) run on across the poly to X's west
   edge in both metal shots, at all four placements of the cell, and E and X each lie against the poly behind one
   line ("Run 13", `k3g`). The clean shot's peach is the rail's protected margin over the strip's west half.**

16. **Gate K4** (run 9, after review round 14). **(a) is closed, run 12 (2026-12-12): the strip is diffusion, firm
   ("Run 12", piece `k4s`); (b) stands.** (a) The diffusion strip from T's band south to the plate is 14 px wide
   beside the pad box, between two poly edges; chip-2 colours do not separate so narrow a diffusion from field (it
   reads field-like there, red minus green -5 to -24), the clean shot has it dull to tan and uniform down its length.
   It is drawn `?D` for y 8970-9020. It is adopted because the plate below has a channel, the plate's poly is tied to
   T at the ringed box, and there is no neck from the pad box (pink field at y 9014): the load's source must be T.
   (b) What is under the ringed box's outline (T's band, the gate poly, K3's arm) is not seen. (c) My first reading
   (shipped as 514d86b) had the plate as a second load on `lc2_w8298` and the long poly as a 14/175 load: wrong.

17. **The east column as a copy** (run 10; run 12: the cell's five uncertain diffusions were read at this copy's own
   place too, and none is left). The copy is exact geometry turned, so it carries the master's uncertain items
   to the same places (the diffusion west of the rail, here east of it; the strip to the slave's second load) and
   its fit is to within 4-10 px. Not separately read: every transistor of the copy. Read separately: its pads, its
   contacts, its clock, its clears' pads, its output's way out, the bottom of its column.

18. **Two cell ties whose shots disagree at this file's copies** (run 12, second batch; R35(b)). Both stay the
   cells' `?P`/`?D`/`?B`; a load's gate has no other way to its node at either, so the tie is believed, not read.
   **(a) Latch B's upper unit (`tl1_ub`; the cell's box at about (5731-5754, 8254-8274)).** The tab and box read as
   at the master (`px.py col 5738`: field north of y 8245, dark band y 8248-8257, plain centre y 8260-8266, dark band
   y 8269-8281, the bar from y 8284). On the side where the node's strip must enter, the clean shot has a line as dark
   as an outline and a green patch: interior x 5741-5749 (160-207), x 5753-5755 47-76, x 5757-5761 82-125 and green
   (93/109/79, 104/109/81 on row 8264), tan from x 5765; the master has a saddle of 92-136 at x 2694 and the strip
   137-197 at x 2698-2700, with a dip of 102-149 at x 2702-2704 (`lc1_mat.py acid1b r 5725 5771 2 8240 8288 2 --r 0`
   against `r 2672 2716 2 4615 4645 2 --r 0`). Chip 1's fringed shot, of the same die, reads as the master does:
   interior 144-172, saddle 84-115 at x 5751-5753, strip 138-193 (master 118-172, 86-115, 120-181;
   `lc1_mat.py acid1 r 5737 5771 2 8252 8276 2 --r 0` against `r 2678 2712 2 4617 4641 2 --r 0`); chip 2's stripped
   shot has a dip of about 20 where the master has none (63-80 at x 5753-5755 between 80-107 and 90-166). The thin
   metal `clk_w` (x 5749-5762) lies over the place, and `eof`'s piece `m5756` read the green patch as the outline
   between the tie box and the strip under that metal. What would settle it: nothing more in these five shots.
   **(b) The `tl5_inv` copy below latch C (`tl5`'s firm items of its own inverter map to a box (5929-5960, 9053-9078),
   a tongue (5945-5967, 9058-9071) and the tail x 5963-5980).** The clean shot reads as the master number for number
   (on the box's rows y 9059-9067: interior 102-144, a salmon patch 162-204 at x 5957-5961, a dip to 141-153 at
   x 5963-5965, the tail 171-209 from x 5967, no dark line between tail and box; the rows beside the band, y 9075-9095,
   31-83 dark and green; master 160-183, 143-149, 168-205 and 49-108). But two of the three supports of `tl5`'s own
   reading are absent here: chip 2's stripped shot does not fade on the box's rows (44-76 at x 5955-5965 against 18-49
   beside; the master 117-141 with nothing under 109), and chip 1's metal shot does not either (x 5963: 40-53 against
   36-50; the master x 5028: 90-98 against 48-60). Chip 1's fringed shot is dark at both (20-37; master 8-21).
   (`lc1_mat.py LAYER r 5925 5983 2 9049 9099 2 --r 0` against `r 4992 5050 2 4836 4886 2 --r 0`; `metal1 r 5945 5983 2
   9053 9095 2` against `r 5012 5050 2 4840 4882 2`.) The tail lies x 5965-5981 here, 6-8 px east of where the cell
   has it, as `tl5` found at its own inverters.
   Review round 21 found nothing that decides either: at (a) the two lines sit at the master's positions and both
   fringed shots show bright strip where the clean shot is green; at (b) chip 2's band on the box's rows (44-62) is no
   darker than its margin line over field north of the box (28-51 at x 5959-5963, y 9043-9047), so it is not evidence
   against the tie, but the master's does fade.

## Not done

True after run 14 (2026-12-23). **The strip is traced; nothing here is ready to be taken next.** What is left waits for
another direction (item 1) or joins nothing (item 2). `tools/undrawn.py 4400 8067 6450 9233 --layers DPM`: 1 %. The
lists of runs 1-10 are at the end of the file ("Record: the Not done lists of runs 1-10"); what is still open of them
is here.

1. **Two cell ties are still the cells' `?` items** (Ambiguity 18; they mark `lc1_w7733`, `lc2_w8215` and `tl4_w4068`):
   latch B's upper unit (`tl1_ub`, box about (5731-5754, 8254-8274)) and the `tl5_inv` copy below latch C (box
   (5929-5960, 9053-9078)). Both were read in run 12 and the shots disagree: not to be read again from these five
   shots; they wait for another direction (the pass over the masters, R35(b), or simulation). The other three ties of
   this file's copies are firm ("Run 12", second batch).
2. **One box seen and not drawn**, joining nothing that is seen: the second ringed box inside the output's poly block,
   (5810-5834, 9157-9180) ("Run 11", `ltie` (c): a second box on the poly, or a notch of field in it: nothing enters
   it either way). Read by run 11 and its reviewer; not to be read again without a new shot.
3. Geometry noted and left (same nets): latch B's VSS box's diffusion runs on north of y 8062 (`lc1`'s strip); the upper
   load's channel may be y 8889-8935 (drawn 8911-8940); t132's poly is about 18 long (the cell gives 12); the copy of
   `tl1_ua` in latch D lies 5-7 px north of where the cell puts it (the firm tie of run 11 is drawn at its own place);
   the thin metal of the cell `tl1_ub` lies 8-10 px east of the real one at `lc1`'s copy (R35(b), for the pass over the
   masters); at latch B's `tl1_ua` the plate's foot begins at x 5769 (the cell draws 5781); the clear's row of `lc2_ff`
   measures y 8590-8614 between its edge lines (drawn 8596-8612, inside the lines as the guide asks); what is under
   the ringed box at the head of K4's long poly (Ambiguity 16 (b)) is not seen, as at every buried contact; the two
   outlined shapes of Ambiguity 14 are taken as field. From run 14: K3's vertical gate lies about 5 px east of the
   drawn x 4818-4838 (the cell `lc2_ff`, four placements); K4's load strip measures about 26 wide under the plate
   (drawn 22); the open diffusions' colour in chip 2 does not tell them from field ("Run 14", last paragraph).
4. Not this package's: where the through lines and the staircase's metals go beyond the strip is in `lc1`, `lc3`, `busl`,
   `eof` and `ur` (`tools/ports.py --prefix lc2`: 93 meetings, 10 ports without a partner, all through lines and rails at
   the south and east edges whose neighbours have no port line there; the extraction joins them). Two small green
   patches of the clean shot in the south-west corner are not diffusions ("Run 13", `a13`).

## Review

**Model note: latch B was traced AND reviewed on claude-opus, not claude-fable-5-2** (the
Fable allowance ran out; the survey before it was on Fable). The project's rule is Fable
for both: this piece wants a Fable review before it is relied on.

Round 1 (full review of latch B, 2026-11-18 04:02 +0000, a fresh agent on claude-opus). Told to suspect the gap
on the metal x 5560 (enable against data), the five input rows to their pads, the two cell
copies against the photo, the unmeasured gate widths, the VCC contact and VSS box. Checked:
the gap in both metal shots (dark at y 8394-8406, no metal to the data pad's ring at
y 8446: separate nets); all five rows unbroken to their pads with field between them and
none continuing west; no west row on the Nb box and none drawn; both copies overlaid at 3x
on the clean and a metal shot (every contact on a ring or box); widths within about 10 px
for t129-t132 and t136-t139; the VSS box, its contact and the long VCC ring; the dark bars
at x 5722-5740 not poly; the full extraction (0 errors, same 11 transistors, no merges).
No finding changes a connection of what is drawn. Two findings, both recorded in Not done:
an undrawn thin metal through the latch at x 5748-5764 (a net missing from the region; no
contact to the latch seen), and t132's channel length (12 drawn, about 18 in the photo;
geometry only). Not checked: the loads' width profiles; where the thin metal ends.

Round 1: no findings that change a drawn connection; one net (the thin metal) is missing
and is listed in Not done.

### Latch C (also traced and reviewed on claude-opus)

Round 1 (full review of latch C, added in 4dbf2e4; 2026-11-18 08:45 +0000, a fresh agent on claude-opus).
Checked at 4-5x in the clean and both metal shots with profiles: each of the five rows from
x 6120 to its own pad only, none joining a neighbour; the enable, Na and data pads closed
on the east; the enable metal joining its two pads, ending at y about 8872 and touching no
other pad; the clear and Na metals separate (field at x 6257, y 8772-8796 in both metal
shots); both cell copies (every gate over diffusion, every contact on a box); the thin
metal x 5928 with its two contacts; the extraction (0 errors; t1140-t1150 give the stated
equations; internal nodes are latch C's own; nothing merged with latch B).
No finding changes a connection. Geometry only, not changed: the VCC long contact at
(5858,8781) probably sits 5-8 px further east (x about 5850-5878; it is on latch C's box);
the VSS rail's west edge is about x 6014-6017 and the rail runs on south past y 9030; the
strip at x 6066-6090 is not metal. Recorded in Not done: clear's poly goes on south-east
from (6260,8752) toward (6350,8850), not followed; Na's metal turns west at y about 8935;
the undrawn thin metal at x about 5971 through the latch is continuous with no contact on
it (the counterpart of the one through latch B). Only roughly checked: gate widths of
t1142/t1143 and t1148/t1149; not checked: the other widths, and where the four pad metals
go beyond what is drawn.

Round 1 (latch C): no findings.

### Run 3: latch D's lower unit and the bus field (traced and reviewed on Fable 5.2)

Round 2 (full review of run 3's piece, 2026-11-18 16:47 -0600, a fresh agent on claude-fable-5-2, at commit bf266fb;
images in `cache/scratch/lc2/review-2/`, 13 used). The rounds of this section are counted through the package:
round 1 was each of the two Opus reviews above. Told to suspect: a contact of the metal x 6422-6440 on latch C's
data poly (Ambiguity 3); the dark line at x 6439-6447 across that metal's turn; the four pads with no green hole;
the T of metal B and the corner of metal A; the three cross-unders under A and B; `lc1_w7170`'s link, its row
under the VSS rail and its path under the VCC rail; the cell copy and which row is which gate; the node's row;
anything left out. Checked at 4-5.6x in the metal shots, the clean shot and the chip-2 stripped shot, with
`px.py`, `textmap.py`, `railprof.py`:
- Ambiguity 3: no contact (no ring or widening in either metal shot, no hole in the clean shot, no pit in the
  chip-2 stripped shot, where the pad (6470,8127) beside it has one; the yellowish colour is not evidence: the
  poly x 6258 is yellower still under A and B). The dark line at the turn is the poly's edge underneath (its
  profile matches the same edge under A and B). The poly arm to the pad (6470,8127) is joined.
- All ten pads: ring and bright centre in both metal shots and pits in the chip-2 stripped shot.
- B is a T on the metal x 6168 with no line across; A starts at x 6203 with 25-30 px of bare ground to x 6168.
- The three cross-unders are straight, pad to pad, without taps. `lc1_w7170`: the link is continuous, the lower
  row has field between x 6104 and x 6148 (it does not reach the pad (6212,8516)), poly over field under the VSS
  rail with field above latch C's box, plain salmon without a contact under the VCC rail, and on west.
- The cell copy: every item on a feature; the inverter's gate is on the lower row (data), the upper row goes to
  the pad (6212,8128). The node's row is one poly to x 6415 and north, with no contact under the five metals.
  The VSS rail is one metal. Nothing left out but the known thin metal.

Findings, all geometry only, each checked by the tracer:
1. The copy's gate 2 is drawn at y 8123-8141 and lies at y 8116-8136 in the photo. Confirmed (`px.py col 6150`:
   the row at y 8118-8134). It is the cell's item in this copy (5-7 px); the hand-drawn row y 8118-8135 east of it
   is right. Not changed: a cell copy is not redrawn item by item (re-read item R35 covers the masters).
2. The copy's VCC contact of the inverter's load is drawn at (5873,8186); the ring's centre is at x 5857-5872,
   y 8173-8197. Confirmed (`textmap.py 5842 8164 5890 8206`); the drawn contact overlaps the ring and is on the rail
   and the box. Not changed (the cell's item).
3. In `lc1`'s instance, not this package: the pad of `lc1_w7862` has its hole at (6105,8265) against (6115,8272)
   drawn. For the handoff.
Notes from the reviewer, in Not done: the thin metal x 5962-5982 is dark for about 35 px over the cell's `?` tie box
at about (5978,8118), with a bright spot in chip 2 only (read as a pass-over); a strip under the VCC rail at
x 5857-5878, y 8110-8152 reads as diffusion and is not drawn (it would join VCC to VCC).
Not checked by the reviewer: north of y 8067, east of x 6450, `lc1_w7170` west of x 5835.

No trace file changed after the review, and the connections are as reviewed:
`tools/t.sh lc2 sameconn.py bf266fb`: `connections identical`;
`.venv/bin/python tools/sameconn.py bf266fb`: `connections identical`.

Round 2: no findings that change a connection.

Round 3 (full review of run 4's pieces E and F and the first review on Fable 5.2 of latch C, re-read item R31;
2026-11-18 17:48 -0600, a fresh agent on claude-fable-5-2, at commit 9c85272; images in `cache/scratch/lc2/review-3/`). Told to
suspect: a contact of the thin metal x 5967-5981 on any of the three tie boxes or a break in it; the corner of Na's
metal and the gap between it and the data pad's metal; the inverter's copy; latch C's two copies, its five rows,
the two contacts of its thin metal and whether its clear and Na pads share a metal; the pad (5428,8516), the metal
x 5421-5437 between the two pads, taps on the row y 8634-8652; the metal x 5466-5486 to latch B's clear pad.
Checked at 4-4.4x with `px.py`, `textmap.py`, `tl5_tracks.py`, `follow.py`: latch C's copies, rows (each to its own
pad, no hole under the metals x 6167 and x 6212), thin metal x 5928 (two contacts, nothing between), clear and Na
pads on separate metals (75 px of open ground), the equations; the inverter (gate row from the pad (6211,9082),
output box joined to the pad (6168,9124), load strip into the VCC box, VSS rail's end y 9175); Na's metal one L,
bare ground y 8929-8937 between it and the data pad; the thin metal x 5967-5981 without a green hole anywhere on
its run (tie boxes 1 and 3 show a bright spot in chip 2 only, box 2 none); the metal x 5466-5486 unbroken to the
clear pad; x 5508-5524 over the clear row without a hole; the row y 8634-8652 one poly without pad or hole under
six metals. Findings, each checked by the tracer:
1. **The metal x 5421-5437 has both pads in its run** (changes a connection: where `lc1_w7170` leaves, and one
   more contact). Confirmed: `tl5_tracks.py v 5429 8440 8520` (metal at y 8470-8493 directly above the upper pad's
   ring), `textmap.py 5370 8456 5448 8500` (the metal turns west along y 8468-8484 and north on x 5379-5391),
   `v 5429 8640 9240` (metal to the strip's edge, a ring and a hole at y 8994), `textmap.py 5404 8972 5455 9016
   --acid` (ring, bright centre, green hole and pit at (5429,8994) on a poly pad), `tl5_tracks.py rows` (the pad's
   poly runs north under the metal to the row y 8939-8958, which runs east past x 5545: the first gate row of the
   column south of latch B). Fixed: the metal drawn from (5385,8440) through both pads to y 9233, the third pad
   and contact, its poly and the row to x 5545.
2. **A poly leaves latch C's clear pad (6257,8731)** south and diagonally south-east under three metals, out of
   the strip at x 6450 (changes a connection: a further branch of `rst_c` leaves the strip). Confirmed on
   `r3_clr.png` (2.5x, clean and metal: one poly from the pad to the view's edge at (6470,8950), no pad where the
   three metals cross it). Fixed: drawn to the strip's edge (path corrected by the fix check, round 4).
3. Geometry only: latch C's copy of the cell's thin metal `lc2_w9005` lies at x 6096-6110 (drawn 6105-6119), its
   contacts at (6104,9002) and (6117,8600) against (6115,9008) and (6122,8602) drawn; on the same pads. The cell's
   items in this copy: not changed (as lc1's copy, round 2).
4. Recording: `tl4_w4068` had one label, so `tools/unsure.py` did not list its dependence on the three uncertain
   stretches. Fixed: a second label at (5974,8080).
Not checked by the reviewer: whether the thin metal is continuous across its three dark stretches; the pad
(5428,8516) (ring in both chips, centre in chip 1 only, no green hole: probably a contact, not proven); which
supply each rail is.

Round 3: two findings that change a connection, fixed (a fix check follows).

Round 4 (fix check of round 3's fixes, 2026-11-18 17:54 -0600, a fresh agent on claude-fable-5-2, against commit 9c85272, at
commit b14ffdb; images in `cache/scratch/lc2/review-4/`). Checked: the metal's corner (one metal x 5381-5437 along
y 8476 and up x 5385; bare ground x 5437-5466); its run y 8660-9233 (no branch; the only holes at y 8648 and y 8994);
the contact (5429,8994) (ring and bright centre in both chips, green hole) and its poly (north to the row
y 8939-8958 only, field between that row and the row y 8895-8915); the row y 8939-8958 (west end x 5425, one poly east
past x 5545 over field, no contact under the metals x 5472 and x 5560); the diagonal poly (leaves the pad itself,
one poly to x 6450, no hole, ring or pad where the three metals cross it); the second label; `sameconn.py` both ways.
One finding, geometry only, checked by the tracer:
1. The diagonal poly was drawn beside the real one: it runs east from the pad's foot along y 8750-8768 to about
   x 6285 and then at 45 degrees (centre y = x + 2473), 14-24 px north of the drawn line. Confirmed (`px.py col 6350`:
   the poly at y 8814-8834; `px.py row 8760`). Fixed: `P 6258,8742 y8758 x6285 6450,8923 w=20`; the port moved to
   (6450, 8911-8936).
After the fix: `tools/t.sh lc2 sameconn.py b14ffdb`: `connections identical`;
`.venv/bin/python tools/sameconn.py b14ffdb`: `connections identical`.

Round 4: no findings that change a connection.

Round 5 (full review of run 5's piece G, 2026-11-18 18:28 -0600, a fresh agent on claude-fable-5-2, at commit ea007da; images
in `cache/scratch/lc2/review-5/`, 19 used). The piece as reviewed claimed one five-input NOR whose three drains were
strapped by both thin metals. Told to suspect the five contacts of the thin metals and the places said to have
none, the VSS contacts of nodes B and D, drain A, the rows, row 4's pad, the joins across y 9233, the lower load's
link, the box in node D, the thin metal through latch B. Findings, each checked by the tracer:
1. **Node D (y 9092-9156) is not on VSS** (changes connections). Confirmed (`textmap.py 5660 9088 5722 9162 --acid`
   against `5660 8960 5722 9030`: plain bright metal and one clean value over node D, ring, blobs and pits over
   node B; the tracer's "hole 55 px long" was the plain diffusion under the rail). Its diffusion runs east into
   the lower load's strip (confirmed: `px.py row 9120`). So rows 2-5 are an AND-OR-INVERT gate on node D, and the
   uncertain link from the lower load to node C was field. Fixed: the contact and the link removed, node D joined
   to its strip.
2. **Four contacts of the thin metals were unsupported**: (5758,8923), (5757,9058), (5759,9189), (5626,9189)
   (changes connections). Confirmed: none has a ring, a pad or a hole; the greenish patch in the chip-2 stripped
   shot is also there where the metals cross node D; and with finding 1 nodes C and E are the middles of series
   pairs, where a strap makes no circuit. Fixed: removed. The east thin metal now touches nothing in the strip
   (label `clk_w`); `lc2_w8907` = NOT `lc1_w7170`.
3. **The box on node D** (Ambiguity 9) now bears on where node D goes; the reviewer could not settle it. The tracer
   looked for another exit and found the poly block below the lower plate with its row east and south
   (`k1.png`, `textmap.py 5792 9140 5846 9204 --acid`, the two `rows` scans): drawn, joined to the plate by an
   uncertain poly (Ambiguity 8).
Geometry only: the VSS rail is x 5668-5713 (drawn 5659-5705: redrawn at x 5665-5711, as `lc3` has it); node B's
east edge is x 5710 above y 9005 (redrawn); the column narrows to x 5642-5723 near y 9240 (redrawn); the upper
load's channel may be y 8889-8935 (not re-measured: Not done).
Found correct by the reviewer: node B's contact; node F into `lc3`'s contact; rows 2-5 crossing the column and
ending separately; no other contact on a row; the contact (5622,8910) and the west metal through it to y 9300; row
4's pad and its metal to `lc3`'s pad; the lower strip into its VCC box; no contact where either metal crosses node
D or the west one node C; Ambiguity 7 (diffusion). Not checked: the thin metal through latch B beyond one 2.5x
view; the upper load's tie and strip end; the rails across y 9233 above 3.3x.

Round 5: three findings that change a connection, fixed (a fix check follows).

Round 6 (fix check of round 5's fixes, 2026-11-18 18:44 -0600, a fresh agent on claude-fable-5-2, against commit ea007da, at commit
7930f31; images in `cache/scratch/lc2/review-6/`, 8 used). Checked: node D (rail plain bright over it in both chips,
node B's contact with ring and holes; the strip unbroken tan x 5744-5768 at y 9120, its south edge line unbroken
x 5764-5836, its north edge open only at x 5774-5788 where the tail joins; the tail is diffusion); the four removed
contacts (no hole, ring or widening at any; nodes C and E end at x 5754 east and x 5617 west with field beyond;
rows 2/3 and 4/5 not joined at their east ends); the new output poly (block, row and leg one poly; the leg runs on
south to about y 9540 and turns east; no contact under the VCC rail; the dark line at y 9143 has the same place and
width inside the poly as the strip's edge beside it, so it is the diffusion's edge under one poly, which supports the
uncertain join; the ringed box has a plain centre with nothing visible under it or leading to it; the area below
the block is field; rows 4 and 5 end 20 px short of the block); the geometry changes; the labels and aliases; both
`sameconn.py` runs (only the intended differences).

Round 6: no findings.

Round 7 (full review of run 6's piece H and the first review on Fable 5.2 of latch B, re-read item R31; 2026-11-18 19:10 -0600,
a fresh agent on claude-fable-5-2, at commit 5d95658; images in `cache/scratch/lc2/review-7/`, 18 used). Told to
suspect every corner of the three staircase lines, the corner (5083,8128) and the pad beside it, the corner
(5037,8172) and the dim T1, the turn at the pad (5232,8214), contacts in mid-run; latch B's copies, rows, pads,
the end of the enable metal, the clear pad, the Nb stub. Found correct: every corner and step (no bridge, no
swap); the corner (5083,8128) an L (the bar y 8110-8118 is the top edge of the row beneath) with no metal from the
pad (5123,8080) to the horizontal; both metals arriving on the pad (5232,8214); row 4's metal apart from
`rst_c`'s jog at the north edge; the long runs without pad or hole; latch B's two copies (clean shot 3.9x,
metal 2.75x) and its three equations; its five rows each to its own pad; no row from the Nb stub; the enable
metal ending on the lower pad (no metal y 8404-8436); the clear metal ending on its pad; the thin metals x 5801
and x 5624 (holes only at their pads). Findings, each checked by the tracer:
1. **An undrawn poly row y 8898-8915** from drain A's contact box west to x 5377, south under the metal x 5378-5394
   (changes a connection if its join is one: `lc2_w8907` gets a branch). Confirmed, and followed: it ends on a
   pad with a contact (5386,8951) in the run of the staircase's fourth line (`textmap.py 5362 8888 5416 8976
   --acid`), which was read leg by leg from its west pad (5190,8258) to the strip's edge. Fixed: the row, the pad,
   the contact and the fourth line drawn; the row's end on the box drawn uncertain (Ambiguity 11).
2. **T1 between y 8067 and y 8150 should be marked uncertain** (no netlist change): it is bright only at x 5032-5037
   and dark for 19 px at y 8130-8148 over an undrawn diffusion box, with green under it in the clean shot; the
   reviewer reads one metal with no contact (same width and brightness either side, unbroken east edge line, no
   bright centre, no hole, the same signature over `lc1`'s gate 8 box). Fixed: that stretch is `?M`.
3. Omissions near piece H, no connection of the three lines changed: gate 9 of `lc1`'s column and its output row
   under `rst_n`'s horizontal to the pad (5123,8080). Listed in Not done as the next piece.
4. Geometry only, not changed: latch B's VSS box's diffusion runs on north of y 8062; a green patch
   (5858-5872, 8228-8236) under the VCC rail.
Not checked by the reviewer: gate widths inside the cells; poly under the rails in the chip-2 stripped shot; where
the row of finding 1 goes south (followed by the tracer, above); the thin metal x 5749-5763.

Round 7: one finding that changes a connection, fixed (a fix check follows).

Round 8 (fix check of round 7's fixes, 2026-11-18 19:21 -0600, a fresh agent on claude-fable-5-2, against commit 5d95658, at commit
98f72a2; images in `cache/scratch/lc2/review-8/`). Confirmed: the fourth line one metal with every corner intact and
open ground to each neighbour; its west pad (5190,8258) a contact where the metal ends; (5386,8951) its only contact
from y 8520 to y 9233, and the metal running on south; the row y 8898-8915 one poly from x 5377 to x 5600 with field
on both sides and no pad or hole under the three metals; its east end abutting the box behind one 8 px edge line,
with no field or green rim, not passing on ("buried contact is likely; uncertain is fair"); T1's `?M`; both
`sameconn.py` runs (only the name `lc2_w8907` added). Findings, each checked by the tracer:
1. **The pad (5386,8951) has a second poly, west** (changes a connection: another branch of the net leaves): a row
   y 8943-8958 joins the pad with no outline at x 5372 and runs under the metals x 5342, 5300 and 5258 and on as
   open poly to at least x 5152, into the undrawn gate cluster. Confirmed (`q1.png`, 3.9x; `px.py col 5280` and
   `col 5240`: dark red-brown at y 8943-8955; `tl5_tracks.py rows row 5040 5380 4 8950`). Fixed: drawn from the pad to
   x 5240, a drawn end.
2. Geometry only: the fourth line's step drawn along y 8439 lies at y 8425-8441 (the 12 px dark stretch was its
   south edge). Confirmed (`tl5_tracks.py h 8432 5290 5352`: no gap). Fixed: redrawn at y 8432.

Round 8: one finding that changes a connection, fixed (a fix check follows).

Round 9 (fix check of round 8's fixes, 2026-11-18 19:26 -0600, a fresh agent on claude-fable-5-2, against commit 98f72a2, at commit
499c804; images in `cache/scratch/lc2/review-9/`). Checked: the row y 8941-8958 (one poly, joined to the pad's contact
hole with no line between; salmon under the three metals and orange between two edges in the three gaps; no tap
where the metals x 5258, 5300, 5342 cross it; green field at x 5406-5416 between the pad and `lc1_w7170`'s row; no
other poly from the pad: pink field south of it; open poly on west of x 5240, as declared); the step at y 8432 (metal
bright y 8426-8438, clear of the line above and the pad ring below); both `sameconn.py` runs (connections identical).

Round 9: no findings.

Round 10 (full review of run 7's pieces I and J, 2026-11-18 19:50 -0600, a fresh agent on claude-fable-5-2, at commit d00fad9; images
in `cache/scratch/lc2/review-10/`, 22 used). Told to suspect swaps, taps and pads in mid-run on the three rows, the
metal along row B, every end pad all round, the three west tracks' corners and `urch`'s `sl4` beside them; gate 9's
tie box, the gate row's join and its clearance from the output's pad, the output box, the pad (5127,8080), the VSS
contact, contacts from T1 or the horizontal metal. Found correct: rows A, B, C straight and continuous with no
swap, tap, pad or branch, and no hole or ring under either rail (a blotch on row C at (4820,8296) is residue in
chip 1 only); the six end pads, one poly and one metal each; the west tracks (each corner one metal, about 30 px of
ground between neighbours, each ending at its pad; track A clear of `sl4`); gate 9's tie box a ringed buried
contact in both chips, the gate row joined to `lc1_w7990`'s poly and clear of the pad (green ground at
x 5094-5104), the neck and pad carrying only the metal north, the VSS contact, no contact from T1 or from the metal
y 8120-8136. Findings, all geometry or comment, each checked by the tracer:
1. Gate 9's pull-down is about three times wider than drawn: the diffusion spans x 4910-5041 on both sides of the
   gate row (drawn x 4942-4985). Confirmed (`px.py row 8098`: tan from x 4920 under the rail, and tan again under T1
   at x 5022-5034; `lc1`'s gates 7 and 8 have the same east part). Fixed: 131/21.
2. Gate 9's load channel is 66 wide, not 42 (edges at y 8060-8064 and y 8128-8132, none at y 8102). Confirmed
   (`px.py col 4840`). Fixed: 68/40.
3. The output box was drawn about 15 px too far west: it is x 5012-5043, y 8108-8138, reaching under T1 (the
   "undrawn box" of round 7). Fixed.
4. The "metal along row B" is two metals, the rails jogging east: rail 1 (VCC) x 4757-4888 at y 8208-8265 and on
   south at x 4840-4888; rail 2 (VSS) x 4929-5147 at y 8228-8290 and on south at x 5105-5147 across row C; no metal at
   x 4888-4929. Comment and notes corrected; rail 2's metal at y 8067-8160 added (it was missing). The jogs
   themselves are not drawn (Not done).
Also from the reviewer: `urch` draws `sl4` 10 px south of the metal (photo y 8164-8180): for the handoff.
Not checked: whether the drain has a field notch at x 4992-5015, y 8102-8112 (W only); `lc1` draws nothing to
receive `rst_cnt` north of y 8067.

After the fixes: `tools/t.sh lc2 sameconn.py d00fad9`: `connections identical`;
`.venv/bin/python tools/sameconn.py d00fad9`: `connections identical`.

Round 10: no findings that change a connection.

Round 11 (full review of run 8's piece K: the west cluster's supplies and latch K, 2026-11-18 21:15 -0600, a fresh agent
on claude-fable-5-2, at commit 5145fc0; images `cache/scratch/lc2/review-11/`, 19 of them). Told to suspect: the VSS
fingers east of the rail and whether the polys across the tongues are gates; whether rows 1, 2, a, b end at the rail's
edge; the thin metal x 4882-4899 between its two pads; the pad (4892,8694)'s poly and K2's load; the row from track B
and the column west of the rail; the two outlined shapes taken as field; the large open diffusion; whether the west
rail is VSS; anything left out.

Checked and found correct (4-6.5x in two or more shots, with `px.py`, `textmap.py`, `follow.py`): both equations, all
nine transistors, the three rail feeds. Rows 1, 2, a, b end at the rail's east edge (row 1: a field stripe x 4814-4822
in both chip-2 shots and chip-1 metal, on four rows, `j1_k1east.png`; row a: pink field x 4802-4816). The fingers: tan
unbroken past the rail's edge at y 8452 and 8617, stopping 5 px short at y 8415 where field lies outside; chip-2
stripped red minus green 13-20 on the fingers, 0-2 on field; neither reaches the middle rail. Both tongue gates are
orange like the row gates, not olive like the tie boxes. The gate to the pad (4892,8481): one piece. The arm to the
tail: one piece (`j3_k2east.png`). The thin metal x 4882-4899 ends on both pads, no ring or hole between, bare ground
north of 8461 and south of 8704 (`j2_thin.png`). The pad (4892,8694): one line to the load poly below and one to the
tie box (`j5_k2load.png`); K1's tie and foot likewise (`j9_k1tie.png`). The track-B row: the column's edge lines at
x 4700 and 4736-4740 run through every gap; its east end overhangs a field pocket and stops short of K2's VSS box
(`j6_clear.png`). Both outlined shapes are field. The large open diffusion: only the rail's margin line between it and
the contact column. Pads on tracks B, C and both thin metals real; no contact at any crossing, none on tracks A-C over
the pale diffusion (`w1_tracks.png`, `w2_tracktop.png`). Nothing left out beyond the Not done list.

Findings, all geometry only, all confirmed by my own measurements and fixed:

1. K2's third pull-down gate: the poly's west end is at x ~4817 (drawn 4832), the tongue's west edge ~4830 (drawn 4836)
   (`px.py row 8646 4808 4842`: poly stripe x 4817-4826 in the clean shot and chip-2 metal, edge line 4829-4832).
2. The VCC block `M 4840,8324:4980,8400`: west of x 4924 the metal ends at y ~8368 (`tl5_tracks.py v 4880 8320 8420
   --half 4`: no metal 8368-8419). Now to y 8370.
3. The east rail is wider from y 8368: x ~5084-5150 (`tl5_tracks.py h 8500 5060 5170`: metal from x 5084). Added.
4. K2's output node under the rail ends at y ~8740 (drawn 8747) (`px.py col 4770`: tan to y 8736, pink from 8748).

Could not check: the 12 px gap at y 8578-8590 between K1's output box and the track-B row reads field-like in colour
(fringe), so the clear transistor's north end rests on the column's edge lines alone: `?D` stays (Ambiguity 12). West
rail as VSS: its feed runs north to y ~5741 (`follow.py`), drawn by no package; nothing in view contradicts it. Track A
at y 8560-8696 seen only at 3x. The extent of the diffusion under tracks A-C, the east column and everything south of
y 8750 were not reviewed.

After the fixes: `tools/t.sh lc2 sameconn.py 5145fc0`: `connections identical`;
`.venv/bin/python tools/sameconn.py 5145fc0`: `connections identical`.

Round 11: no findings that change a connection.

Round 12 (full review of run 9's piece L: gate K3, 2026-11-18 22:00 -0600, a fresh agent on claude-fable-5-2, at commit
8c767ac; images `cache/scratch/lc2/review-12/`, 16 of them). Told to suspect: the strip x 4818-4838 as a gate and
whether X is diffusion; N one with E; box S's contact and the rail; row d's hook and row c's end; the load poly, its
ringed box and second strip; the output's thin metal; the column west of the rail; anything left out.

Checked and found correct: the equation and all five transistors. The strip is a gate (clean-shot means 247/176/122
beside E against 229/170/120 and 227/166/115 over field; row c reads 242/172/120 on its gate and 220/157/117 on its
end cap); lower X is diffusion (`b2.png`, `e1.png`). N is one with E (tan continuous at y 8838-8852, x 4735-4815, no
contact on either; `d1.png`). Row c ends at x 4797 (20 px of pink field before the strip's top; `k1.png`). Box S and
the VSS box contact the same rail (`h1.png`, `k1.png`). The contacts at (4646,8865) and (4881,8890) are real. The load
is one poly, the VCC contact real, no other contact on the thin metal to y 8975 (`g1.png`).

Findings, each confirmed by my own measurement and fixed:

1. **Where a wire goes on** (not the equation): `lc2_w8692` does not come from the south. The strip ends at y ~8943
   (`px.py col 4828 8920 8962`: clean peach to y 8941, pink from 8944; `z11.png` 9x) and leaves by an arm east at
   y 8925-8945, one poly with the strip in both chip-2 shots (reviewer: `px.py row 8935`, `i1.png`), under the output's
   thin metal without a contact. Drawn now, to x 4876; the port moved from (4818-4838, 8950) to (4876, 8925-8945).
   In the clean shot a ringed outline (4832-4850, 8920-8942) lies between strip and arm: taken with the reviewer as
   one poly.
2. Geometry: the stack's diffusion runs west to x ~4707 from y 8786 to 8895 (rows c and d about 72 wide). Added.
3. Geometry: K2's output poly south was drawn at x 4613-4631; it is x 4622-4640.
4. Geometry: the strip's channel and X reach y 8900, not 8880.
5. Geometry: the load poly's lower part (the pad box) reaches x 4925, not 4900.
6. Geometry: row d ends at x ~4789 in a plain end cap; no hook.
7. Geometry: the rail's corner (4741-4757, 8938-8960) is bare; the output metal leaves the pad's south-west corner.
8. The second load strip's evidence does not discriminate (poly over field at (4912, 8877-8901) is as red): stays `?D`.

Could not check: X's upper part (4846-4858, 8806-8838) reads like field in chip-1 metal and chip-2 stripped, though
closed by an edge at y 8801 with no edge against lower X: the ringed box rests on its outline. A long buried contact
under the strip cannot be excluded by colour alone (Ambiguity 15). Metal continuity over y 8971-8990, beyond the drawn
end. Undrawn and not followed (Not done): a poly row y 8898-8920 ending at x ~4705, a box (4698-4712, 8928-8948),
polys at (4880-4925, 8925-8960), a line at y 8954.

After the fixes: `tools/t.sh lc2 sameconn.py 8c767ac`: `connections identical`;
`.venv/bin/python tools/sameconn.py 8c767ac`: `connections identical`.

Round 12: one finding that changes where a wire leaves (the port of `lc2_w8692`), fixed; seven geometry-only, fixed.

Round 13 (fix check of round 12's fixes to gate K3, 2026-11-18 22:13 -0600, a fresh agent on claude-fable-5-2, changes
since 8c767ac; images `cache/scratch/lc2/review-13/`, 9 of them). All seven corrections hold in the photos and none
changes a connection. The arm is one poly with the strip: the clean shot's ring (4832-4850, 8920-8942) is absent from
both chip-2 shots and both metal shots (row 8934 continuous poly x 4830-4850), so it is not a buried contact; no
contact and no diffusion under the thin metal. The wider diffusion's edge is at x 4706-4708 in all four shots (top
y 8786, bottom ~8897; chip-2 stripped red minus green +11 to +13 inside, 0 to -9 outside) and stays clear of the row
y 8898-8920, the box (4698-4712, 8928-8948) and K2's box. The vertical poly's edges are x 4620 and 4639. One edge line
at y 8902-8905 from E to X. The pad box reaches x ~4922, crosses no diffusion, stays off the VCC box. Row d: a plain
end cap at x ~4790. The rail's corner and the thin metal's diagonal: right. Note: east of x 4876 the arm's band has
cross lines at x ~4880-4886 and 4902-4906 before the vertical poly x 4908-4922 (now drawn in piece M as the ringed
box at the head of K4's load: for piece M's review). `tools/t.sh lc2 sameconn.py 8c767ac` and
`.venv/bin/python tools/sameconn.py 8c767ac`: both `connections identical`.

Round 13: no findings.

Round 14 (full review of run 9's piece M: gate K4, 2026-11-18 22:45 -0600, a fresh agent on claude-fable-5-2, at commit
514d86b; images `cache/scratch/lc2/review-14/`, 14 used). Told to suspect: Z as one node; T's band east; the ringed
box, the head diffusion and the long strip as a load; the west box and the row from the vertical poly; the second
load; the pads and the tracks' ends; row 1's length; anything left out.

Checked and found correct: the equation and both merges of names. Z is one node (closed outline, tan strip
x 4838-4852, `z_strip.png`; the VSS node ends at x ~4806 with pink beyond; rows 3 and 4 end at x 4820-4824, row 2 at
~4828; green field between the strip and the plate). T's band is continuous east, diffusion-tan under the thin metal,
clear of the arm and of row 1 (`tband.png`, `head.png`). The long poly does not touch K3's pad box. The west box, the
row and the vertical poly x 4578-4596 are one poly with no contacts (`westbox.png`, `west_m.png`). All five pads, both
contacts, the end of track C and the L-shaped metal are as drawn; no other contact on tracks A, B, C or the thin
metals.

Findings:

1. **Changes a transistor's nets** (not the equation): the plate (4864-4902, 9040-9098) is T's load, not a second load
   on `lc2_w8298`, and the 14/175 load does not exist. No neck or buried contact at (4868-4890, 9012-9044): the clean
   shot has field directly south of the pad box's poly, which ends at y ~9010 (`px.py row 9014`: pink
   186-201/103-125/98-122 at x 4850-4878; mine agrees). The diffusion under the plate runs north as a strip
   x 4886-4900 into T's band (`px.py col 4894`: uniform y 8962-9031). Plate and long poly are one poly (the green rim
   at x 4903 stops at y 9036; one bottom outline). The long poly lies over field (`px.py col 4914`: 71-140/38-91; my
   plate channel reads 157-197/81-134). The head "open diffusion" (4880-4925, 8905-8922) is a poly-to-poly field gap
   (`opendiff.py` does not list it). Confirmed and fixed: neck, second load, long strip and head diffusion removed;
   the strip from T's band to the plate drawn (`?D` beside the pad box, Ambiguity 16); the plate joined to the long
   poly. Load of `lc2_w8692` now 22/58.
2. Geometry: the west rail reaches x ~4820 at y 8960-8966. Added.
3. Geometry: the pad box's poly ends at about x 4880, y 9012. Fixed.
4. Geometry: the north-east corner of the row y 8897-8916 is chamfered (not drawn).

Left out, no connection found inside the piece (Not done): a VCC box (4932-4985, 8958-9018) with a contact
(4950,8990), probably the east column's; a diffusion under track A from y 9083 south with no contact to the track.
Could not check: poly continuity across the two ringed boxes' outlines; overlaps under 4 px; chip-2 colours do not
separate narrow diffusion from field (finding 1 rests on the clean shot and on edges).

After the fixes: `tools/t.sh lc2 sameconn.py 514d86b` and `.venv/bin/python tools/sameconn.py 514d86b`: both
`connections identical` (4263 transistors became 4262; each one added or removed lies in parallel with one on the
same three nets). The tool calls it the same, because both outputs keep a load; the plate's gate and source did move
from `lc2_w8298` to `lc2_w8692`, so it is counted as a change.

Round 14: one finding that changes a transistor's nets, fixed; three geometry-only.

Round 15 (fix check of round 14's fixes to gate K4, 2026-11-18 23:05 -0600, a fresh agent on claude-fable-5-2, changes
since 514d86b; images `cache/scratch/lc2/review-15/`, 8 of them; 5-6x in three or four shots with `px.py` and
`textmap.py`). Finding 1 of round 14 is right: no neck (the pad box's bottom edge line is unbroken from x 4848 to 4886
at y 9016 in both chips, field below it); the strip runs from T's band (y 8962) to the plate's top edge (y 9036) with
no line across it at x 4893; below the pad box it has its own west edge at x 4873, the line that continues under the
plate and down the open diffusion; plate and long poly are one poly (a single 8 px line at x 4901-4905 between them);
the plate's channel lies only between the strip and the open diffusion, which is continuous south of the poly's foot
to the VCC box; the long poly is over field from y 8958 to 9040; the undrawn VCC box (4932-4985, 8958-9018) has its
own west outline and does not reach under the long poly; the former head diffusion is a field gap; T's band still
joins the ringed box, which is still under the poly; the strip abuts the pad box's poly and the long poly without
crossing either and is 26 px clear of the node-Z strip. Findings 2 and 3 right. `lc2_w8692` has one load (22/58 at
(4889,9069)), `lc2_w8298` two.

Geometry or notes only: (1) keep the `?` on the narrow strip: peak red minus green reads as diffusion in chip 1 (+33
metal, +27 clean) but as field in chip 2 (+19 metal, -7 stripped; the node-Z strip reads +33, +14): kept (Ambiguity
16). (2) The plate's west edge is at about x 4857 (drawn 4864), beside the node-Z strip, not across it: fixed.

After the fix: `tools/t.sh lc2 sameconn.py 8159796`: `connections identical`;
`.venv/bin/python tools/sameconn.py 8159796`: `connections identical`.

Round 15: no findings that change a connection.

Round 16 (full review of run 10's piece N: the east column, 2026-11-18 23:38 -0600, a fresh agent on claude-fable-5-2,
at commit d197845; images `cache/scratch/lc2/review-16/`, 25 used). Told to suspect: where the copy does not fit;
things the east column has that the master lacks, or the reverse; collisions with earlier geometry and with the
master under the shared VCC rail; the clock; the clears; the output's way out; the copied uncertain items.

Checked and found correct: `sameconn.py 87cff0c`, both forms: additions only, 19 transistors, the four equations. The
stack order under the east rail is the master's reversed (`railprof.py`); T and box S are separate. Overlay at 4-5x,
metal and clean shots: all 21 contacts on rings or holes, all seven buried-contact boxes, every row on its pad; the
shared VCC boxes are one box with one long contact each; the copy's long poly clears the master's K1 box. The clock:
one metal from the pad (5234,8300) to the pad (5255,8431) (8x, `follow.py`); the thin metals and track C' continuous
through their pads. The fourth staircase line is separate from the pads (5258,8427), (5302,8473), (5341,8560). The
`lc1_w7170` row reaches the pad (5428,8516) under the staircase metal with no contact; the clear row is one with the
pad (5386,8951)'s row. The output's L-shaped metal is one piece; the pad (5340,9208) is separate from it. No copy of
the master's large open diffusion or L-shaped metal. The copied uncertain items measure the same as in the master.

Findings:

1. **Changes a connection**: the pad (5349,9038) on track C' has a poly leaving east as well: the row y ~9025-9046 to
   x 5545, where it meets the drawn end of gate row 2 (`lc2_w9034`); under the metals x 5386, 5429, 5473 with no pad
   or ring (`row9038.png` 5.4x in three shots; `px.py row 9036`, `col 5368`). So the second stage's slave output is
   an input of `lc2_w9125`. Confirmed (I had the same row in a scratch draft, read independently while the review
   ran: `r3_m.png`, `r3_a.png`); drawn in piece P; the label `lc2_w9038` (never on main) is replaced by `lc2_w9034`.
2. **A transistor the trace lacked**: the east rail does not end at y 9160; under it south of the column,
   `railprof.py`: diffusion 9167-9181, gate 9182-9195, diffusion 9205-9239 with a contact ring (5127,9225); the gate
   is the poly from the pad (5254,9208), `lc2_w9034` (`south.png`). Confirmed (`railprof.py 5114 5148 9080 9300`;
   `s1.png`, `s2_a.png`, `s2_c.png`) and drawn: rail, column, contact, gate, the node `lc2_w9171` and its uncertain
   strip (section above). Also undrawn, `lc3`'s: a VCC box (4950,9225), a ringed box near (5020,9203).
3. Geometry: the east rail at y 8640-8750 reaches x ~5160 (added); the bottom VSS box runs to y ~9135 (fixed); the
   copy's rows for `lc1_w7170` and `lc2_w9034` east of the rail lie ~8 px north of where the copy puts them (photo
   y 8507-8528 and 8550-8571): both still meet their pads; left as the cell has them (Ambiguity 17).

Not checked: whether the two copied uncertain items are diffusion at all; the pad (5428,8516) is dark in the chip-2
metal shot (accepted from chip 1 and both stripped shots); load-tie junctions seen only at 4-6x; whether the pad
(5340,9208)'s poly reaches row 5 (it does: piece P).

Round 16: two findings that change connections (a row, a transistor), fixed; geometry fixed.

Round 17 (2026-11-18 23:56 -0600, a fresh agent on claude-fable-5-2, changes since d197845; images
`cache/scratch/lc2/review-17/`, 16 of them): a fix check of round 16's fixes to piece N, and the first review of
piece P (the four through lines, the west ends of rows 2, 3, 5).

Piece N's fixes, confirmed: the gate y 9182-9198 is one poly from the pad (5254,9208) by the diagonal, crosses the
column (edge line at x 5104 under it) and ends at x 5086, short of the strip; the contact (5124,9224) is rail to the
VSS node (ring in both metal shots, pits); the rail is continuous (its dark bars are 7-9 px in both chips); the node
is separate from the box above (two edge lines, field y 9143-9158); the strip x 5062-5078 is diffusion (chip-2
stripped +12 to +18 along y 9166-9286, no poly), joins the node at its top and ends about y 9290 in `lc3`; the rail
reaches x 5162 at y 8715; the box bottom is y 9136.

Piece P: no findings. B1: the four lines as drawn, separate, no pad, ring or hole (the dark patch at (6422,8653) is
in chip 2 only, the speck at (6432,8776) in the clean shot only); nothing else in the corner. B2: one poly from the
pad (5343,9038) to x 5545, no contact under the metals at x 5386, 5430, 5473; the box above is field. B3: pad and
contact (5520,9081) present, no metal north of it, no other contact to y 9233. B4: one poly, no contacts, pad and
contact (5341,9211) present; field at y 9183-9189 separates the pad from the L-shaped metal.
Both `sameconn.py d197845` runs showed only the intended differences.

Findings:

1. **Where a wire leaves, in the ports file only**: `ports.d/lc2.txt` had `lc2_w9171 D 5104-5158,9256`; the column at
   that edge is the VSS node, as the extraction has it; `lc2_w9171` leaves only by the strip. Fixed in the ports file
   and the Ports table (the port is `vss`). No geometry change.
2. Geometry: the node `lc2_w9171` also runs east of the rail to x ~5202 (chip-2 stripped row 9172, x 5162-5183: red
   minus green +20 to +26 against -5 on field; chip-2 metal 169/131/92, like known open diffusion), a dead-end tab
   above the diagonal poly. Added. The strip's `?` dropped on the reviewer's reading.

Not checked: the ringed box (5020,9203) and the VCC box (4950,9225) (Not done: with that stack's load).

Round 17: one finding on a port's name, fixed; one geometry-only.

Round 18 (fix check of round 17's two fixes, 2026-11-19 00:08 -0600, a fresh agent on claude-fable-5-2, changes since 2e4732c; images
`cache/scratch/lc2/review-18/`, 4 of them). (a) One transistor in the box, gate `lc2_w9034`: `lc2_w9171` <-> `vss`;
both port lines match the drawn nets; under the rail the order is node 9167-9181, gate 9182-9195, diffusion 9205-9251
with the contact (ring in the metal shot, specks in the clean shot), so the column's port is `vss`. (b) The tab is
diffusion (chip-2 stripped red minus green about +20 against about 0 on the field east of it), its top edge
continuous with the node's; south of the diagonal poly is field in both chip-2 shots: no transistor; it touches
nothing else. (c) The strip has two edges (x 5058 and 5077) in all four shots and no poly on it, reads plain down to
y 9288, and the node band runs into it at y 9170 without an edge. Both `sameconn.py 2e4732c` runs:
`connections identical`.

Geometry only: the real tab deepens eastward to the poly's edge (about y 9190 at x 5195; drawn to 9176, kept clear
of the poly); the drawn column ended at y 9256, 4 px inside `lc3`'s second gate (9252-9266): now y 9250; a single edge
line at x 5203-5207 runs south through the poly to about y 9290 with field on both sides, unexplained: for `lc3`.

After the fix: `tools/t.sh lc2 sameconn.py ed86acc`: `connections identical`;
`.venv/bin/python tools/sameconn.py ed86acc`: `connections identical`.

Round 18: no findings that change a connection.

### Run 11's batch (pieces `t1`, `a11`, `utie`, `dtie`, `ltie` and the four removed port lines)

Round 19 (full review of the batch, 2026-12-12 13:07-13:25 +0000, a fresh agent on claude-fable-5-2, commit fc4a29b1,
changes since c03c8f53; images `cache/scratch/lc2/review-19/`, 20 files). No finding that changes a connection; three
notes, each checked in the photos by the tracer and taken into the section "Run 11". The trace was not changed after
the review (`trace/lc2.txt` is as at fc4a29b1; both `sameconn.py c03c8f53` runs: `connections identical`).

1. **`ltie` (b), evidence only: the tail's edge line does not fade beside the box.** The notes' 23-31 / 22-33 were rows
   y 9066-9070, the corner of the box's south band; beside the neck (y 9074-9084) against the box's rows the line reads
   51-56 against 55-64 (chip 2 metal), 34-44 against 43-50 (stripped), 45-50 against 46-47 (chip 1 metal); `tl5`'s
   control 29-41 against 52-72. Confirmed (`lc1_mat.py metal|acid|metal1 r 5780 5800 2 9044 9088 2`); the claim is
   withdrawn in "Run 11". The reviewer holds the tie on: one top band y 9040-9044 from x 5774 to x 5816 in four shots;
   one band x 5784-5794 between tail and centre with no room for field (trap 42); the gate's only way out. The box is
   at (5790-5819, 9040-9066), not at the old place; the transistor list is unchanged (the load 38/36).
2. **`t1`, notes only: chip 2's stripped shot differs at gate 9.** On the band's rows (y 8138-8142, x 5036-5048) red
   minus green is -19 to +7; gates 8 and 7 read +45 to +89 on theirs; the notes had compared rows off the band.
   Confirmed and corrected in "Run 11". Not a contact: chip 1's fringed shot solid at all three, the clean shot's green
   band the same at all three, both metal shots the same (dim body 84-128, edge lines 20-22 px apart, no pad).
3. **`ltie` (c), geometry only (nothing is drawn there): the second "box" may be a notch of field**: its centre has the
   ground's colour in both chip-2 shots. Confirmed on row 9168; both readings are now in "Run 11" and Not done 3.
   Nothing enters it either way.

Checked and found correct: `ltie` (a) (one line of 8-10 px in line with the strip's south edge outside the poly, poly
on both sides); `a11` (rows 8907, 9429, 9340 one sequence; no hole or pad; the box joins the arm east); `utie` (one
band x 5776-5782 in chip 1, none in chip 2, no field; `tla`'s copy the same picture; no hole under `clk_w`); `dtie`
(saddle 123-144 against 43-98 beside it; the bar continuous, orange at x 5946-5958 in both metal shots; the master
turned, about 5 px north); `t1` (edge lines 5028 / 5050 on every row in chip 2); the four removed port lines (each
place inside a drawn wire that goes on; `openports.py`: 0 open; full extraction 0 errors).

Not checked: the poly inside any box; `dtie` in chip 2 (dark there; both metal shots have a heavy band y 8098-8106 on
the box's north side, as at the master); `tl1`'s own firm copies and `lc1`'s gate E1 tie (the controls of `dtie` and
`utie` in the notes).

Round 19: no findings that change a connection.

### Run 12's first batch (pieces `col`, `k3s`, `k4s`: the five `?D` items of the cell `lc2_ff`)

Round 20 (full review of the batch, 2026-12-12 14:02-14:17 +0000, a fresh agent on claude-fable-5-2, commit e559889e,
changes since 7ef03dbe; images `cache/scratch/lc2/review-20/`, 18 files). Told as most likely wrong: the neck's east
line and the strip east of K1's output box (`col`), the removal of K3's second strip (`k3s`), the classing of the
strip `k4s` (trap 38). No finding that changes a connection; one geometry-only note.

1. **`col`, geometry only: the corner (4738-4752, 8618-8630) was left undrawn.** K2's VSS band runs unbroken from
   x 4705 to the rail on y 8621-8627 in both metal shots; the x 4738 line is absent there. Confirmed by the tracer
   (`px.py row 8623` against `row 8582`: red 152 / 176 against 60 / 41 at x 4738; `px.py col 4745`: the band y 8620-8628
   between lines at y 8616 and 8631; the same at the three other placements, piece `col`). Fixed: `D 4736,8618:4754,8632`
   added to the cell. `tools/t.sh lc2 sameconn.py e559889e` and `tools/sameconn.py e559889e`: `connections identical`
   (959 nets, 1748 transistors; 2449 nets, 5109 transistors, 0 errors, 0 warnings).

Checked and found correct, at the master, `e`, E4 and `s3`: `col`: the x 4700 line continuous through rows and bands in
both metal shots, crossing every gate row, field west of it; the x 4738 line crosses the clear's row, a single 8 px
line with plain ground east of it; the strip east of K1's output box unbroken at every placement (chip 2 red 112-160
against 40-60 for an edge; E4 chip 1 94-124); the row ends at x 4752-4756 against the VSS box, no poly north or under
the rail; full extraction 0 errors, the four equations as claimed, `unsure.py --equations` firm. `k3s`: the VCC box's
west outline (x 4932) dark on y 8808-8838 and open on y 8844-8866 in all five shots at the master and `s3` (in both
metal shots too, 8 px inside the rail's edge), at `e` and E4 in chip 1's two stripped shots; x 4928 is field between
poly and box; block, plate and foot one poly. `k4s`: the column profile down the strip (x 4893, y 8960-9032) uniform in
both metal shots and both fringed stripped shots, no line at either end, blue 75-89 in chip 2 (not poly); the same at
the three copies.

Not checked: the strip east of the output box and the strip `k4s` in the clean shot (dark or inverted there in the open
beside the rail and the pad box); that the open diffusion joins the stack under the rail's edge line (rests on the clean
shot's margin colours alone); the clear's row's far ends and pads at the copies (unchanged in this run).

Round 20: no findings that change a connection.

### Run 12's second batch (pieces `btua`, `ctua`, `ctub`: three cell ties drawn firm at their own places)

Round 21 (full review of the batch, 2026-12-12 14:31-14:48 +0000, a fresh agent on claude-fable-5-2, commit 55834fc9,
changes since da7f866a; images `cache/scratch/lc2/review-21/`, 8 files). Told as most likely wrong: `ctub`'s entry
from the west (the shallowest saddle; chip 2's line), `ctua` (the clean shot alone), `btua` (the thin metal over the
box, the bar's way to the plate), and the boxes' places. Also asked, as secondary: whether anything decides the two
ties of Ambiguity 18. No finding that changes a connection, and none that changes the geometry: the trace was not
changed after the review (`trace/lc2.txt` is as at 55834fc9; both `sameconn.py da7f866a` runs: `connections
identical`). Four notes, each checked in the photos by the tracer and taken into "Run 12", second batch:

1. **`btua`, `ctua`, evidence only: the flank controls are poor** (they lie in the open gap between two metals'
   margins, dark anyway). Against the strip's certain edge under the same metal the saddle is still a distinct, weaker
   line (112-124 against 82-93; 113-125 against 81-92; `ctub` 104-116 against 75-79). Confirmed
   (`lc1_mat.py acid1b r 5745 5759 2 8328 8342 1 --r 0`, `r 5977 5989 2 8806 8816 1`, `r 5972 5990 2 8636 8660 6`).
2. **`ctub` rests on the clean shot alone**: chip 1's fringed shot has its line over field too. Recorded.
3. **`ctub`'s tab** is the cell's column from the lower unit's third pull-down row; its join to the bar is seen in the
   clean shot only. The same net. Confirmed (`px.py col 5996 8752 8804 4`).
4. **`btua`, geometry of the cell only**: the plate's foot begins at x 5769, the cell draws 5781. The same poly.
   Confirmed (`px.py row 8390 5757 5793 3`); in Not done 4.

Checked and found correct: both `sameconn.py da7f866a` runs `connections identical`; `unsure.py --equations`:
`lc2_w8688`, `lc2_w8822` firm; the boxes' positions and closed sides at all three, no second diffusion or poly into
any; the bars unbroken to their plates (rows 8399 and 8876; open orange poly in both metal shots); `btua`: no green
hole under `clk_w`, chip 2's stripped shot and chip 1's fringed shot agree (saddle 95-106 and 88-114); `ctua`: chip
1's fringed shot agrees (saddle 90-118, flanks 2-45); the comparisons (latch D's tie number for number, `lc1`'s copy,
the masters turned). Ambiguity 18: nothing decides either tie; both stay uncertain.

Not checked: poly through any box's band (the standing limit); `ctua` in chip 2 (dark); `clk_w`'s continuity over
`btua`'s box (`eof`'s piece).

Round 21: no findings that change a connection.

### Run 13's batch (pieces `boxd`, `k3g`, `a3`, `a13`)

Round 22 (full review of the batch, 2026-12-12 15:22-15:37 +0000, a fresh agent on claude-fable-5-2, commit 32c7d99a,
changes since 3fa60834; images `cache/scratch/lc2/review-22/`). Told as most likely wrong: `boxd` (a buried contact
on node D, or a poly tab on or beside the diffusion, or a box cut off by field; the stub's closed west end; a poly
leaving north or south; a contact of the thin metal; the `P`'s extent under the metal, from colour only); `k3g` (what
the dark rows across the strip are; a field strip between E and the poly under the rail's edge; read from matrices
with no image); `a3` (whether the pad is a fair control; the pale patches at the poly's west edge; the turn); `a13`
(the green patches, classed from profiles only). The reviewer reported no findings: nothing that changes a
connection, and no geometry to move. The trace was not changed after the review (`trace/lc2.txt` is as at 32c7d99a;
`tools/t.sh lc2 sameconn.py 3fa60834`: `connections identical`; `.venv/bin/python tools/sameconn.py 3fa60834`:
`connections identical`). Three notes, each checked in the photos by the tracer and taken into "Run 13":

1. **`a3`, evidence only: a third pale place in chip 2's stripped shot**, a band across the poly at y 8156-8162 that
   runs on east along the horizontal metal's north edge; chip 1's fringed shot is solid there and neither metal shot
   has a ring: the ghost's edge line. Confirmed (`lc1_mat.py acid rg` and `acid1 rg 6424 6440 2 8152 8166 2 --r 0`:
   13-33 against 33-73).
2. **`k3g`, a wrong sentence of the write-up**: the sliver x 4818-4822 is open poly (orange in both metal shots), not
   the rail's metal, so the rail's edge is the line x 4814-4816 and the middle line, as deep over field as over the
   channel, decides nothing. Confirmed (`px.py row 8868 4808 4846 2 metal,metal1`) and corrected where it stood; the
   gate does not rest on it.
3. **`boxd`, evidence only**: chip 2's metal shot is dim orange on the thin metal's centre over the box's north half,
   chip 1's bright. Confirmed (`px.py col 5628 9110 9134 4 metal,metal1`); recorded.

Checked and found correct (the reviewer's zooms and files: 4-6x, four shots; `boxd_q1.png`, `boxd_ctx.png`,
`boxd_copy.png`, `k3g_q1.png`, `k3g_q2.png`, `a3_q1.png`, `a3_ov.png`, `a13_green.png`, `a13_vcc.png`). `boxd`: the
stub is poly (151-165 / 99-124 / 53-57 against ground with blue 78-82), its west end closed, ground beyond in both
metal shots and chip 2's stripped shot; no poly leaves north or south, in the open or under the metal; the box lies in
node D (the column's west edge is under the thin metal's west line, no edge crosses rows 3 and 4 at x 5642-5658, the
rail plain over node D); no contact of the thin metal. `k3g`: bars at y 8830-8836 and y 8900-8906 across the whole
strip (down x 4833: 31-43, 8 px, poly on both sides); the east line single on the channel's rows (68-93) and doubled
north of y 8836; E tan on y 8838-8894 with no east outline before the poly; row c ends at x 4797 with pink field to
x 4814; bars at the three copies (y 9612-9618 / 9682-9688, 8648-8656 / 8718-8726, 9430-9436 / 9502-9508); the
extraction gives the equation. `a3`: the pad is a fair control (the same poly, the same metal width, a hole in both
fringed shots); the column solid in chip 1; the west-edge patches lie on the metal's edge; the line at the turn is
5-6 px at x 6442-6444 with metal on both sides, at the open poly's edge. `a13`: tan under track C at y 8390 and pink
at y 8450, C's east line the same on field and on diffusion rows, the north and south edge lines cross the gap
between B and C; both green patches are rims of 6-8 px, the plain areas field against controls; the VCC strip
grey-khaki with no outline.

Not checked: the buried contact itself under the thin metal (no net depends on it); `k3g`'s copies by overlay
(column profiles only) and its west flank in the metal shots (the clean shot only); the extraction tools were not
re-run by the reviewer (the tracer's runs are above).

Round 22: no findings that change a connection.

Round 23 (full review of the batch, 2026-12-23, about 09:30-09:51 +0000, a fresh agent on claude-fable-5-2, commit
130da0cd, changes since 10a1e0fa; images `cache/scratch/lc2/review-23/`). Run 14's four re-read pieces (R16): gate 9;
the gate column south of latch B; the cell `lc2_ff` at the master; the turned copy and the stack south of it. Told
as most likely wrong: whether poly lies on the upper load's strip at x 5776-5797 (the bar removed by this run);
whether (5641-5661, 8984-9005) is field; where row 1's channel ends in the west; an edge line across a row inside a
gap (trap 38); the narrow strips and open diffusions whose colour in chip 2 is field's (gate 9's drain strip, strip
Z, node T's strip, node X, the east parts of K1's and K2's open diffusions); K4's plate, one poly or two; K3's
vertical gate; a row running on east of the west rail across a tongue; gate 9's tie box and its pull-down's east
edge under T1; any difference of the copy from the master; the strip x 5062-5078 and the gate's diagonal in the
stack; anything in the open that is not drawn. The reviewer looked at `metal` and `acid` at 3.2-7x with profiles in
four shots (83 tool calls). Two findings, both geometry only, both confirmed by the tracer in the photos and fixed:

1. **The stack south of the copy: the ground east of the rail below the gate's diagonal is diffusion, not field**
   (5160-5198, 9225-9235 and on south): the tab's east outline runs on as one line at x 5204 across the gate's poly
   and the next row; it is the column of `lc3`'s stage E4 beyond the rail, which `lc3`'s `@inst` already draws.
   Confirmed (`wl_edges.py row 9230 5150 5250`, `row 9210 5185 5250`, `row 9249 5140 5250`: "Run 14", table);
   `D 5154,9163:5202,9176` is now `D 5154,9163:5202,9256`. Geometry only: the same transistor on the same nets (the
   full extraction had W/L 111/22 before and after).
2. **Gate 9's drain band beside the tie box**: its south edge west of the box is y ~8122, drawn 8128; the box hangs
   wholly below the band with one 9 px line (y 8114-8122) between and no field in it; the redrawn box fits its ring.
   Confirmed (`wl_edges.py col 4870`, `4878`, `4916`, `4930`, each `8092 8166`: the line at y 8123-8127); the band is
   now `D 4850,8102:5030,8123`. Geometry only.

After the fixes: `tools/t.sh lc2 sameconn.py 130da0cd`: `connections identical`; `.venv/bin/python tools/sameconn.py
130da0cd`: `connections identical` (2,564 nets, 5,418 transistors, 0 errors, 0 warnings before and after).

Checked and found as claimed. Gate 9: the load's lines y 8061 / 8130, the drain strip one outline with the band, the
pull-down x 4910-5042, one transistor. The gate column: the removed bar is right (the strip bare x 5771-5795, blue
83 against the plate's 58, both chips); row 1's channel from x 5640; the notch is field; rows 2-5 have no line
inside either gap and are channel-bright under both thin metals; the east gap y 8931-9005 is field; the lower load.
The cell: field gaps between the rows' ends at the rail and the third pull-downs' polys (rows 8479, 8645; rows c
and d); strip Z without a line on y 9046-9170 and no row across it; K4's plate one poly over a strip x 4876-4902;
node T's strip plain and continuous y 8962-9030, not poly; K3's gate with lines at y 8833 / 8903; node X with a hue
step at y ~8842 and no line across in three shots, the copy's X diffusion-coloured throughout; the west columns'
edge lines x 4700 / 4708 and the clear's neck x 4702-4738. The copy: three overlays at 2.6x and the mirrored lines
agree with the master, also in the gaps hidden under its rail (clean shot); the strip x 5062-5078 is diffusion,
joins the top node, and no poly crosses it.

Not checked: the poly inside any tie box; what lies under the rails beyond the profiles; the cell's placements in
`lc3` and `eof`; the wiring rows over field; the copy by `tools/cellcheck.py` (overlays and profiles only).

Round 23 (at 130da0cd): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-11-19, second batch)

- "The clock's source ... an L-shaped metal ... then south at x 4553-4575 (drawn to y 9190)" and the
  port `lc2_w8475` (in): the metal is the slave-output track of a third copy of `lc2_ff`, `eof`'s piece
  `ff3` (x 4440-4990, y 9185-9990); the driver is that flip-flop's gate K3 (`eof` run 6).
- Not done, "tracks A and B south of their drawn ends (y 9060, 8700)": track A (`lc1_w7170`) ends on
  the pad (4473,9818); track B (`lc2_w8907`) has a pad (4517,9384) and runs on to about (4518,10170)
  (`eof` run 6).
- **The ripple counter has five stages**, in the order B0, W3, this strip's first, its second, E4
  (`lc3` run 2; W3 is `eof`'s `ff3`). `lc2_w9210` ("row 5's metal, south into `lc3`", an input) is stage
  E4's slave output. The "stack under the east rail south of the east column" with the node `lc2_w9171`
  is the top of stage E4 (its gate K4's clock row and VSS node); this file's hand-drawn lines there
  duplicate `lc3`'s instance and extract as one transistor with it (left as they are).
- `lc2_w9079` ("row 3's thin metal from its pad (5520,9081), south into `lc3`", an input) is the output
  of `lc3`'s upper inverter: `lc2_w9079` = NOT `r10_b5_q`. So `lc2_w9125` = NOT(`lc2_w9034` AND NOT
  `r10_b5_q` OR `lc2_w9210` AND `r10_b5_q`): a choice between the counter's fourth and fifth outputs.
- `lc3_w9947` is the ripple counter's clock (`lc3_w9947`, by a poly row and one pad in `lc3`).
- `lc2_w8474` (old name) / `lc1_w7170` ("its driver is not found"): driven by `lc3`'s lower inverter, `lc1_w7170`
  = NOT `rst_c`. Its metal north of (6341,8067) ends on a pad (6339,7824) whose poly is row 3 of
  `eof`'s gate `g7700`: a load (`eofw`).
- `ck_out`'s metal east of (6450,8259) is drawn by `eofw`: it is `ck_out` (see `lc1`'s corrections).
- `rst_n`'s metal ends on a pad (5473,10207) with a poly south; `eof_w16213`'s metal ends
  on a pad (5540,10165) with a poly south; `clk_w` ends on a pad (5646,9992) whose poly row runs
  east out of `lc3` (`lc3` run 2b).

## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- The first through line (x 6299 at the south edge; "through line", direction `?`) **is `rst_a`** (`eof` run 9, piece `isrc4`; renamed by
  the refresh of 2026-11-19): from `lc3`'s south edge it runs down the left bus field (`busl`, piece
  `lc9`) to the row y 14914 and `bc1`'s track x 7969. In the bottom-centre logic and `bd1` it only feeds
  gates, so its driver is at or beyond this block's east edge (6450,8630).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- Latch C's data the wire `lc2` called w8906 is `tl3_w3982` (`eof` run 11, piece `w5936`: the metal x 6471 runs on north to an L at y 7978 and the track x 6514), and that is latch D's lower node inverted three times (`eof` run 12). The second and third through lines are the buffered pins RES and LPSTB (`res_b`, `lpstb_b`; `eof` run 11, piece `rl`). The first is `rst_a` (run 10).
- The fourth through line (the ripple counter's clock, "enters at the east edge at y 9165") comes from `lc3_w9947` (`eof` run 13, piece `ck5`). The reset copy `rst_c`'s diagonal poly out of the strip at (6450,8923) ends on a pad (6469,9209) whose metal turns west at y 9452 onto `lc3`'s fifth corner-bundle line: that line is `rst_c` (piece `rc`).

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Latch C's enable `clk_lc` (metal x 6168 with its branch east along y 8301 "out of the strip"): its driver is found (`cdp3`, piece `ckb`, 2026-11-20, firm): a wide inverter of the clock west of `cdp3`'s gate column (x 7475-7780, y 8640-8850), **`clk_lc` = NOT `ck_out`**, by a staircase line of the bus field onto metal B at (6450,8301). The same net is the input of `cdp3`'s U1.
- Latch D's enable, the gate line that `tc2`'s latch shares ("driver not found"): it is the buffered clock `ck_out` (`tl4` runs 11-12, firm joins). So latch C is open while the clock is low and latch D while it is high (in `ck_out`'s sense).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- "The thin metals. One contact: (5622,8910), the west thin metal on drain A's west box ... a pad, a cream box, a pit",
  and every "the line `lc2` called w8450 = NOT `lc1_w7170`" / "latch B's data: row 1; drain A": **there is no contact there** (`eof` run
  79, commit 4f4b8aa8 in `trace/lc2.txt`; review round 94 agreed, on the build). The box (5608-5640, 8904-8930) is the
  inverter's buried-contact output box, the build of `lc3_inv`; `lc3`'s two boxes of that build lie under the same thin
  metal 428 and 521 px south and are the same picture in all four shots, and `lc3` reads them without a contact;
  contacts on all three would short `lc1_w7170` to its own inverse. So the inverter's output is `lc2_w8907` = NOT
  `lc1_w7170` (by the row y 8898-8915 alone: the ripple counter's clear; marked by this block's `?P`/`?B`, Ambiguity
  11), and **latch B's data line (this block's w8450) is another net: `eof_w16213` = NOT `rst_lat`**, the latched R0 match outside
  reset, which reaches the thin metal x 5626 from the bottom-centre logic through `regs`, `bl0`, `busl` and `lc3` (six
  `?M` stretches; AMB-060). The stretch of the thin metal over the box is `?M` now. What that rests on and what it does
  not: `eof`'s Ambiguities 256, 258.
- Ambiguity 11 (the row y 8898-8915 ends on the box behind a dark line: `?P`/`?B`): `eof` run 79 proposes to close it
  as a buried contact, the box being the build of `lc3_inv`'s `B 5606,9414:5645,9448` where the row's poly enters the
  box (it would make `lc2_w8907` = NOT `lc1_w7170` firm). **Not changed** (this block's trace; a task for its next run).
- Ambiguity 6 ("A cut at any of them would leave the stretch north of it without a driver here"; the thin metal
  x 5967-5981): the metal's far end and loads are known now (`eof` run 77): it runs north through `lc1`'s cluster E to
  `tl6`'s track U2, and its loads are the seven gates of `tl4_w4068` in `tl1`, `tl4` and `tl5` (AMB-072).
- Ports / latch B: "`lc1_w7733` ... north into `lc1`" and "(f) clear, Na, data metals drawn only over their pads
  (stubs); they run on, not followed": Na's metal is followed (`eof` run 78, piece `s7733`): it is `lc1_w7733`, the
  input of gate E1 and of the NOR that drives `ral_stb`. "w8169 [latch B's enable metal] ... believed to run to (5558,7646)": drawn (`eof`
  run 79, piece `en`): latch B's enable is `clk_lc` = NOT `ck_out` (firm), one net with latch C's enable; `clk_lc`
  at (6168,8067) ("lc1 has no port there") is drawn north by `eof`. This block has no port line for the thin metal
  `clk_w` at (5756,8067): it runs north to a pad (5756,7736) and the NOR's second gate.
- `clk_w` ("no contact found on it in the strip"; ends unknown): the net is the CLK pin through two inverters
  (`eof` run 80); its join to the NOR's gate is marked by this block's four `?M` stretches of the thin metal x 5756.

## Corrections (coordinator, from the handoff of `eof` run 81, 2026-11-30)

- Ports, the row of gate 9's output ("M | 5118-5136, 8067 | out | run 7: gate 9's output, north into `lc1` (no port
  of `lc1` there)"), and Not done, "Its output's metal north of y 8067": drawn by `eof` run 81 (piece `gab`;
  `notes/blocks/eof.md`, "Run 81"). The metal runs north by `lc1`'s V5 to a plain corner (5341,6849), by a thin
  metal along y 6849 to an end pad with a contact (5668,6847) and by a poly row onto `busl`'s end pad (6146,6847):
  gate 9's output is `rst_cnt`, the force line of the five RA latches and the gate line of the reset
  transistors (`_m` to vss) of the mid-right counters. `eof`'s port M (5126,8067) meets this block's (0 px). The label this block
  gave gate 9's output is an alias of that net in `trace/eof.txt` until the refresh renames it.
- So gates 8 and 9 (NOT `rst_c`, and its inverse by the strong inverter: pull-down 131/21, load 68/40) buffer the
  reset for that line; both equations are firm. The reviewer of `eof` run 81 did not re-read gate 9 itself.

## Corrections (coordinator, from the handoff of `eof` run 84, 2026-12-01)

- Ambiguity 6 and the status text of run 4 ("The thin metal x 5967-5981 over three tie boxes: drawn uncertain, taken
  to pass over"; "it is drawn uncertain there and taken to pass over"): **the three stretches are drawn `M` since
  `eof` run 84** (commit 2a0e99ee in `trace/lc2.txt`; `notes/blocks/eof.md`, "Run 84", piece `m5974`; review round
  100): one metal, no contact and no pad, read at each box by trap 27's last paragraph. `tl4_w4068` = NOT
  `lc2_w8822` now depends only on the `?` tie of the load of the inverter below latch C (this block's copy of
  `tl5_inv`, AMB-026).
- The corrections of 2026-11-30 above ("The stretch of the thin metal over the box is `?M` now"; "six `?M`
  stretches; AMB-060"): **the stretch of the metal x 5618-5634 over the inverter's output box is drawn `M` since
  `eof` run 84** (commit 818abf5f; piece `m5626`), and so are the five on x 10484: `lc2_w8532` = NOT `eof_w16213`
  is firm. The box is as wide as the metal (`eof`'s Ambiguity 279): the weakest of the run's eleven.
- Not changed in `trace/lc2.txt`: the comment above the cell's output ("Over three tie boxes ... drawn uncertain;
  notes, Ambiguity 6") and the comment of the label `N M 5974,8080 tl4_w4068` ("north of the uncertain stretches");
  a dated comment block above each changed group says what changed.
- Still open here: Ambiguity 10's four `?M` on the east thin metal x 5749-5763 (`clk_w`); the firm metal x 5974 is
  dark in both metal shots for 15 and 14 px at y 8981-8995 and y 9010-9023 (never `?M`, not looked at).

## Corrections (coordinator, from the handoff of `eof` run 85, 2026-12-01)

- Ambiguity 10 and every place that calls the east thin metal x 5749-5763 (`clk_w`) uncertain or "dim and 5 px west
  of its line" inside latch B, and the correction of 2026-11-30 above ("its join to the NOR's gate is marked by this
  block's four `?M` stretches of the thin metal x 5756"): **the four stretches are drawn `M` since `eof` run 85**
  (commit 1eb9f567 in `trace/lc2.txt`; `notes/blocks/eof.md`, "Run 85", piece `m5756`; review round 102). The
  metal's edge lines stay on its line (x 5745, x 5768); what moved was the bright part of its body, which lies half
  over lengthwise edges there. No contact, no pad. `clk_w` is one net without an uncertain item from the CLK buffer
  to the NOR that drives `ral_stb`.
- The metal x 5967-5981 over the inverter boxes of latch C's and latch D's lower units (dark bars y 8981-8995 /
  9010-9023 and y 8246-8258 / 8275-8286): re-read by `eof` run 85 (piece `m5974s`): one metal, no contact; the ring
  there is the box's own arch. No change in the trace.
- So both halves of "Still open here" in the section above are answered. Left in this block from R41:
  `?M 5037,8150 y8067` (T1).

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- `lc2_w8907` (NOT `lc1_w7170`, the ripple counter's clear) has loads outside the ripple counter (runs 107-114):
  it clears the four latches on the two rails of the bottom-centre logic's centre block (`bc2`'s pair under the W
  rail, under the name `lc2_w8907`, and the three `eof` drew), by line y 14742 of `bc1`'s 13-line bus and the
  track x 9099.

## Record: the status texts of runs 1-10

Moved here from the Status section by run 11 (2026-12-12), unchanged. Where a later section or a Corrections section
says otherwise, that holds (the contact (5622,8910), the thin metals, the names).

2026-11-18 23:15 -0600 (run 10, Matt Godbolt, on Fable 5.2). **Partial: the west cluster's east column: a second
toggle flip-flop, clocked by the first** (piece N, 20 transistors; 80 in the package; reviewed, rounds 16-18), **and the strip's last wiring** (piece P: four
through lines in the south-east corner, the west ends of three gate rows; reviewed, round 17). Run 9 is on main (87cff0c).

```
lc2_w8992 = NOT( lc2_w8298 & lc2_w9034 | lc2_w8907 | lc2_w8914 )          master   (depends: the lc2_w8907 term, as in the first)
lc2_w8914 = NOT( lc2_w8298 & lc2_w8862 | lc2_w8992 )                      master   FIRM
lc2_w9034 = NOT( lc2_w8862 & ( lc2_w8298 | lc2_w8914 ) )                  slave    FIRM
lc2_w8862 = NOT( lc1_w7170 & lc2_w9034 & ( lc2_w8298 | lc2_w8992 ) )      slave    (depends only on old uncertain metal of lc1_w7170)
```

The east column is the west column turned 180 degrees: the west column's own geometry is now the cell `lc2_ff`
(nothing of it changed: `sameconn.py`), and the east column is a copy of it with its own supplies and bus wiring.
Its clock is `lc2_w8298`, the first flip-flop's slave output (track C north to row C, then the fifth staircase line
south to the copy's clock pad): **the two are a two-stage ripple counter**, both cleared while `lc1_w7170` is low. The
second stage's slave output `lc2_w9034` **is row 2 of the AND-OR-INVERT south of latch B** (`lc2_w9125` =
NOT(`lc2_w9034` & `lc2_w9079` | `lc2_w9210` & `r10_b5_q`): its first input is now identified), is the gate of a
pull-down under the east rail south of the column (`lc2_w9171`, on into `lc3`), and leaves south into `lc3`. Full
extraction: 2379 nets, 4282 transistors, 0 errors, 0 warnings.

Earlier:

2026-11-18 22:15 -0600 (run 9, Matt Godbolt, on Fable 5.2). **Partial: the west column of the west cluster is
traced: gates K3 and K4** (pieces L and M, 11 transistors; 60 in the package; L reviewed, rounds 12-13; M reviewed, rounds 14-15). Run 8 is on main (bd81e81). **With latch K they are a toggle flip-flop**:

```
lc2_w8552 = NOT( lc2_w8475 & lc2_w8298 | lc2_w8907 | lc2_w8725 )          master, K1   (depends: the lc2_w8907 term)
lc2_w8725 = NOT( lc2_w8475 & lc2_w8692 | lc2_w8552 )                      master, K2   FIRM
lc2_w8298 = NOT( lc2_w8692 & ( lc2_w8475 | lc2_w8725 ) )                  slave, K3    FIRM
lc2_w8692 = NOT( lc1_w7170 & lc2_w8298 & ( lc2_w8475 | lc2_w8552 ) )      slave, K4    (depends only on track A being lc1_w7170)
```

`lc2_w8475` is the clock: the master follows the slave while it is high, the slave follows the master while it is
low, and each takes the other's outputs crossed, so the pair changes state once per pulse. `lc1_w7170` low clears it
(`lc2_w8907` = NOT `lc1_w7170` on the master, `lc1_w7170` itself in series in the slave: cleared, `lc2_w8552` = 0,
`lc2_w8692` = 1, `lc2_w8298` = 0). **Two names became one net each**: K3's output (`lc2_w8298`) is track C,
`lc2_w8298`; K4's output (`lc2_w8692`) is K2's data row, `lc2_w8692`. The older names are kept (`@alias`). The clock
arrives from the south-west on an L-shaped metal (not followed). Full extraction: 2366 nets, 4262 transistors,
0 errors, 0 warnings.

Earlier:

2026-11-18 20:56 -0600 (run 8, Matt Godbolt, on Fable 5.2). **Partial: the west gate cluster begun: its supplies and its
first latch** (piece K, 9 transistors; 49 in the package; reviewed, round 11: no findings that change a connection). Runs 4-7 are on main (a243a9d).

```
lc2_w8552 = NOT( lc2_w8475 & lc2_w8298  |  lc2_w8907  |  lc2_w8725 )     depends on uncertain items (the lc2_w8907 term)
lc2_w8725 = NOT( lc2_w8475 & lc2_w8692  |  lc2_w8552 )                   FIRM
```

The cluster (x 4580-5330, y 8330-9240) is two gate columns that share a VCC rail in the middle (x 4924-4980: `lc1`'s
rail 1, which jogs east above the cluster) with VSS rails outside (east, x 5104-5150: `lc1`'s rail 2 after its jog;
west, x 4752-4803: named by structure). The top two gates of the west column are a **gated cross-coupled latch**: two
AND-OR-INVERT gates, each with a series pair under the west rail (enable `lc2_w8475` and a data row) and a third
pull-down east of the rail gated by the other gate's load poly. Gate K1 has a fourth pull-down, `lc2_w8907`
(= NOT `lc1_w7170`, by track B): a clear. `lc2_w8298` (track C) sets it, `lc2_w8692` is the other data row (its source is
south, not traced). (The first reading of K1, shipped as c371889, was a plain two-input NAND: wrong, see the section.)
Full extraction: 2363 nets, 4252 transistors, 0 errors, 0 warnings.

Earlier:

2026-11-18 19:28 -0600 (run 7, Matt Godbolt, on Fable 5.2). **Partial: gate 9 of `lc1`'s gate column drawn** (piece I, 2 transistors,
hand-drawn on the pattern of `lc1`'s gates 7 and 8; 40 in the package; not yet reviewed):

```
rst_cnt = NOT lc1_w7990          FIRM
```

Its output row runs east under `rst_n`'s horizontal metal to a pad (5127,8080), whose metal goes back north
into `lc1`'s strip (not drawn there). Same run (2026-11-18 19:31 -0600), piece J (wiring only): **the three poly rows above the west
cluster** (y 8205-8306). Each runs from the west pad of a staircase line to a pad on a metal track that comes up
the west side of the cluster: `lc1_w7170` (`lc2_w8474` (old name)) goes to the track x 4466-4484, which runs down the cluster to
about y 9794; the fourth staircase line (`lc2_w8907`) to the track x 4508-4526; a fifth line (`lc2_w8298`, begun at
its pad (5234,8300)) to the track x 4553-4571. So the signals that go to latch B's inverter and to `lc1`'s gate 2
come from, or go to, the west gate cluster. Full extraction: 2362 nets, 4243 transistors, 0 errors, 0 warnings.

Earlier:

2026-11-18 18:47 -0600 (run 6, Matt Godbolt, on Fable 5.2). **Partial: three lines of the staircase of metals west of latch B
drawn** (piece H, wiring only). Two joins to `lc1`, without an uncertain item:

- **`lc2_w8474` (old name) is `lc1_w7170`**, the input of `lc1`'s gate 2: its metal runs on from the pad (5232,8214), north, west
  along y 8172 and north as `lc1`'s thin metal T1. So latch B's data the line `lc2` called w8450 = NOT `lc1_w7170`, and `rcs_x1`
  is the same inverse made a second time. The extraction prints `lc1_w7170` for the net.
- **`rst_n`** (`lc1`'s metal M_c2) comes down the staircase and runs south through the whole strip without a
  contact, into `lc3`.
- Row 4's metal (`r10_b5_q`) is drawn up the staircase to `lc1`'s strip at x 5422-5438.
- After review round 7: a fourth line of the staircase (from a pad (5190,8258) to the strip's south edge on x 5386) and
  a poly row y 8898-8915 from its contact (5386,8951) to the output box of the inverter that makes latch B's data. The row
  ends on the box behind a dark line: read as a buried contact, drawn uncertain (Ambiguity 11). If it is one, the
  fourth line carries the line `lc2` called w8450. `lc1`'s T1 between y 8067 and y 8150 is now marked uncertain, so `lc1_w7170` =
  `lc1_w7170` rests on it.

Full extraction: 2361 nets, 4241 transistors, 0 errors, 0 warnings.

Earlier:

2026-11-18 18:28 -0600 (run 5, Matt Godbolt, on Fable 5.2). **Partial: the gate column south of latch B drawn** (piece G:
8 transistors, hand-drawn; 38 in the package), **as corrected by review round 5**. Under latch B's VSS rail
(x 5545-5848, y 8880-9256) are two gates on one column of diffusion:

```
lc2_w8907 = NOT lc1_w7170                                               DEPENDS (the load's tie, as every load)
lc2_w9125 = NOT( lc2_w9034 AND lc2_w9079  OR  r10_b5_q AND lc2_w9210 )   DEPENDS (the load's tie)
```

**Latch B's data is the inverse of `lc1_w7170`** (the net from `lc1`'s metal x 6341, run 4): an inverter (58/19,
load 30/60) whose drain is contacted by latch B's data metal, the thin metal x 5618-5634, which runs on south into
`lc3` (`eof_w16213`). Below it an AND-OR-INVERT gate (four pull-downs of 136/20 in two series pairs, load 38/36):
its inputs are three rows from the west and the net of `lc3`'s upper inverter's input `r10_b5_q` (one metal
through row 4's pad and on south); its output node has no metal on it and leaves, as far as found, on a poly row
east under the VCC rail and south into `lc3` (`lc2_w9125`, joined to the node through uncertain items:
Ambiguity 8). The first drawing of this piece (one five-input NOR strapped by both thin metals) was wrong: the
node between rows 3 and 4 has no VSS contact, and four contacts of the thin metals were not there (review round
5). The thin metal through latch B (x 5749-5763) has no contact found anywhere in the strip; it is `lc3`'s
`clk_w`. Full extraction: 2366 nets, 4239 transistors, 0 errors, 0 warnings.
Run 4's pieces are reviewed (rounds 3 and 4) but **not yet on main**: the merge gate's model check fails on one
Sonnet response of another session (the branch is `lc2`).

2026-11-18 17:22 -0600 (run 4, Matt Godbolt, on Fable 5.2). **Partial: the inverter below latch C and the thin metal
it drives drawn** (piece E: 2 transistors, a copy of `tl5_inv`, and wiring):

```
tl4_w4068 = NOT lc2_w8822        DEPENDS (the cell's ? load tie); the pull-down and its gate's join are firm
```

Latch C's output Na goes by its metal (south from the pad (6257,8822), west, south) to the inverter's gate row, and the
inverter's output is on **the thin metal x 5967-5981 that runs north through latch C and latch D's lower unit** and out
of the strip at y 8067: the counterpart of `tl1`'s thin metal W. Over three tie boxes of the latches' cells neither
metal shot shows it for 33-40 px; it is drawn uncertain there and taken to pass over (Ambiguity 6). Full extraction:
2362 nets, 4232 transistors, 0 errors, 0 warnings. Run 3's piece is on main (b2a42d5).

Same run, piece F (wiring only): **latch B's clear is `rst_c` too** (`lc1`'s metal x 5466-5486 comes south
without a break to the clear pad), so one signal clears latches B, C and D; latch B's output Na leaves north on
the metal x 5508-5524; `lc1_w7170`'s row is drawn on west to a pad (5428,8648) in the run of a metal x 5421-5437 (corrected by review
round 3: the metal runs on both ways, has a pad (5428,8516) with a poly west and a third contact (5429,8994) whose poly is
the first gate row of the column south of latch B); a poly from latch C's clear pad leaves the strip south-east. One merged equation prints another name: `lc2_w8215` (latch B's Nb)
reads `rst_c` where it read `rst_c` (input identified; no logic changed). Full extraction: 2361 nets,
4232 transistors, 0 errors, 0 warnings.

2026-11-18 16:28 -0600 (run 3, Matt Godbolt, on Fable 5.2). **Partial: the lower unit of latch D and the bus field
east of the latches drawn** (piece D: 6 transistors in one copy of `tl1_ua`, and wiring). Latch D is the latch
whose upper unit `lc1` drew: its output's inverse is `lc_step`, the step pulse of the scan line counter. With
the lower unit it extracts in full (full extraction: 2365 nets, 4230 transistors, 0 errors, 0 warnings):

```
lc1_w7862 = NOT lc1_w7780                                         FIRM (the data's inverse)
lc1_w7928 = NOT( lc1_w7040  OR  lc1_w7780 AND ck_out )          DEPENDS (the cell's ? load tie)
lc1_w7040 = NOT( lc1_w7862 AND ck_out  OR  rst_c  OR  lc1_w7928 )   DEPENDS (as before, in lc1)
lc_step   = NOT lc1_w7040
```

So latch D is open while `ck_out` is high, takes `lc1_w7780` (= NOT `lc1_w7733`, `lc1`'s gate E1) and is
cleared by `rst_c`: `lc_step` is the inverse of what it holds, and high while the clear is high. The bus
field gives three joins, none through an uncertain item: **latch C's clear is `rst_c`**, the clear of latch D
(a poly cross-under and a metal); latch C's enable `clk_lc` runs north out of the strip and has a branch
east; latch C's data `tl3_w3982` comes from the north on a metal 20 px east of the strip (Logic, "Latch D's
lower unit and the bus field"). One merged equation prints another name for one net: `lc2_w8688` (latch C's
Nb) now reads `rst_c` where it read `rst_c` (input identified; no logic changed).

Earlier runs (dp111):

2026-11-18 03:53 +0000. **Latch B traced** (`trace/lc2.txt`, 11 transistors, all in `tl1`'s
cells). 2026-11-18 04:35 +0000. **Latch C traced** (11 transistors, t1140-t1150, all in two
`tl1` cell copies; hand-drawn: the rails, the VSS box and contact, the long VCC contact, the thin
metal x 5928 with its two contacts, the five input rows with their pads); no reviewer yet. The
rest of the region is surveyed only (inventory below). Both pieces were traced on
**claude-opus** (Opus 5.5), not Fable 5.2: the project's rule is Fable; the coordinator
discloses it. The inverter below latch C was not started. Four equations (two per latch) are
DEPENDS only because of `tl1`'s `?` load ties in the cells.

Before this package only `urch` had geometry in the region: the tracks of `sl0`..`sl4` at
x 4258-4640, y 8067-8200 (north-west corner) and the pads (4420,8590), (4380,9066) at the west
edge.

## Record: the Not done lists of runs 1-10

Moved here from the Not done section by run 11 (2026-12-12), unchanged; the current list is "Not done".

Run 5:

- (Done: the gate column south of latch B, latch B's data wire, the thin metal through latch B.)
- The ringed box (5813-5831, 9156-9178) in the output's poly block and what lies under it (Ambiguity 8); the box on
  node D's west lobe (Ambiguity 9); the area (5785-5830, 9200-9265) below the block is field (round 6: red minus green 0-2 in the chip-2 stripped shot).
- The output poly's leg x 5924-5940 runs on south in `lc3`'s strip to about y 9540 and turns east along y 9525-9545 (round 6; not drawn by `lc3`).
- (Done, run 10: rows 2, 3 and 5 west of x 5545; the fifth staircase line is the second flip-flop's clock, and the pads near it are the flip-flop's.)
- (The VCC box (4932-4985, 8958-9018) seen by review round 14 is the copy's: drawn in run 10.) Seen by review round 14, not drawn: a diffusion under track A from y 9083 south (no contact to the track down to y 9199).
- (Done: both columns of the west cluster, the through lines, the row ends.) Left at the strip's edges: tracks A and B south of their drawn ends (y 9060, 8700) and the first stage's clock metal south of y 9190 (into `lc3`); the stack under the east rail south of y 9160 beyond its first gate, with its load (`lc3`'s: VCC box with contact (4950,9225), ringed box near (5020,9203), plate (5000-5045, 9235-9300)); a vertical metal x 4420-4442 at the west edge with pads (4432,8708) and (4432,9186), the upper pad's poly leaving west along y 8693-8710 (in `urch`'s channel, whose region overlaps this one: `urch`'s `sl4` pad (4420,8590) is just north of it); what the other outputs of the two stages reach, if anything.
- **The diffusion under tracks A, B, C** (Ambiguity 13): pale tan under the three tracks from y 8340, to y 8430 (C), 8540 (B) and on south (A); what it joins and whether any poly crosses it is not read.
- (Done, run 7: gate 9 of `lc1`'s column.) Its output's metal north of y 8067; rail 1 south of y 8160 and rail 2 south of y 8067.
- Geometry from round 7, not changed: latch B's VSS box's diffusion runs on north of y 8062 (tan to y 8050 at x 5682); a green patch (5858-5872, 8228-8236) under the VCC rail between two VCC boxes, no ring.
- Geometry noted by review round 5 and not re-measured: the upper load's channel may be y 8889-8935 (drawn
  8911-8940).

Run 3 (2026-11-18 16:28 -0600):

- (Done, run 4: the inverter below latch C and the thin metal x 5967-5981.) North of y 8067 the thin metal runs on
  through `lc1`'s upper unit (not drawn there). **A poly passes under the VCC rail at y 9178-9196** (salmon from
  x 5830 to x 5890) and goes on east in the open to x 5945, where it turns south (`o3_a.png`, `o3_m.png`): not drawn,
  part of the cluster that runs on into `lc3`.
- **`lc1_w7170`'s poly west of (5400,8517)** (run 4: drawn to there; it runs on west past x 5150), and its
  metal x 6332-6350 north of y 8067 (`lc1` has no port there).
- North of y 8067 (in `lc1`'s strip, not drawn by it): latch C's enable metal x 6159-6177, the node's row
  x 6401-6415 (`lc1_w7928`), the metal x 6422-6440 (`rst_ck`), latch C's data metal x 6462-6480.
- East of x 6450: metals A (`ck_out`), B (`clk_lc`) and the turn of `rst_ck` (y 8163-8181).
- The thin metals through latch B (x 5748-5764) and the one drawn `?` here: R41's question (Ambiguity 6).
- From review round 2: the thin metal x 5962-5982 is dark for about 35 px over the `?` tie box of latch D's lower
  unit at about (5978,8118), with a bright spot in chip 2 only (x 5975-5981, y 8109-8121), none in chip 1 and no
  hole in the clean shot: to be measured as `tl1`'s thin W was when the metal is drawn. A strip under the VCC
  rail at x 5857-5878, y 8110-8152 reads as diffusion and is not drawn (VCC to VCC). The copy's gate 2 lies
  5-7 px north of where the cell puts it, and the copy's VCC contact about 8 px west (geometry of the cell copy).
- **R31**: latches B and C were traced and reviewed on Opus and still want a Fable review; run 3's review covers
  only run 3's piece.

- **An undrawn thin metal through latch B** (review round 1): x about 5748-5764, from north
  of y 8040 to south of y 8560, the copy's counterpart of tl1's "thin metal W" (the cells
  do not carry it). Continuous in both metal shots (`cache/scratch/lc2/review-1/m5750.png`,
  `w_south.png`); no contact ring seen on it inside the latch (a dark speck at (5758,8438)
  in the clean shot has no ring in either metal shot). Not drawn: follow it north into
  lc1's region and south into lc3's, and look for its contacts, before drawing it.
- t132 at (5716,8472): the cell gives L = 12 (poly x 5710-5722); the photo shows the poly
  at x about 5708-5727 (about 18 px). Geometry only; the cell copy was not changed.
- Gate-width profiles of the three loads (t133-t135) were not taken.

1. Latch B's tracks: clear and Na are drawn (run 4). **Data**: the metal from the pad (5558,8450) goes south to
   y 8607, east to x 5626 and south to a ring at about (5621,8908) at the top of the gate column under the VSS
   rail (x 5625-5760, y 8915-9240: five gate rows at y 8942-8955, 9028-9041, 9072-9085, 9159-9171, 9202-9214,
   `railprof.py 5662 5702 8880 9240`; two loads at (5800-5838, 8905-8968) and (5800-5840, 9060-9130) on the VCC
   boxes that latch C's cell and the inverter use): not drawn; it is the next piece. The thin metal x 5750-5763
   through latch B (dim and 5 px west of its line inside the latch, `textmap.py 5738 8108 5774 8206`) runs on
   south over that column's load tab at about (5770,8960) and on to y 9240: not drawn. The staircase of metals
   west of the latch (x 5400-5560) is not drawn (`follow.py 5421 8100 S`: south, east at y 8308, south, east at
   y 8387, south on x 5517 to y 8785, east, south on x 5559 to y 9142).
2. Latch C (x 5840-6275, y 8525-9030): **traced 2026-11-18 04:35 +0000 on claude-opus, not
   reviewed.** Cells: `@inst tl1_ub 3352,3999 rot=180 o=2662.5,4685`, `@inst tl1_ua 3352,4439
   rot=180 o=2662.5,4465` (master (x, y) -> (8677 - x, 13369 - y)), overlaid at 4x. Hand-drawn,
   each seen in both metal shots (`cache/scratch/lc2/vss.png`, `vbox.png`, `vcc.png`, `thin.png`,
   `east.png`, `mid.png`): east rail x 6019-6061, y 8530-9030 (VSS by structure: the pull-downs'
   boxes; the "dark" readings at y 8700 / 8990 of the earlier session are the dark bands where
   the metal steps over poly; a dark line at x 6065 in every row is its edge or a diffusion edge
   under it); its box D 6026-6076, 8543-8592 with the contact ring (6048,8566); west rail x
   5840-5890 (VCC by structure) through y 9030; the long VCC contact ring x 5848-5868, y
   8736-8826; the thin metal x 5928, y 8655-8872 with rings (5928,8665), (5928,8862). Rows (px.py
   col 6145 / 6235, chip-2 stripped) east from x 6120: enable y 8638-8654 and 8856-8870 to the
   pads (6168,8646), (6168,8862) on the metal x 6160-6175 (drawn y 8580-8880; north of 8580 not
   followed); clear y 8724-8742 to the pad (6257,8731); Na y 8812-8829 to the pad (6257,8822);
   data y 8899-8914 to the pad (6214,8906). Topology and equations match latch B's one for one.
   Still to do:
   - The pads (6257,8731) and (6257,8822) are on two separate metals (4x, `pads.png`: field,
     no metal, at x 6250 between y ~8750 and ~8800 in both metal shots): clear's metal runs on
     north from its pad, Na's south (x ~6250-6265). The data pad's metal x ~6203-6222 runs on
     north. A poly also leaves the clear pad to the south-east (acid1b, ~(6265,8755)): not followed.
   - Where the clear, Na, data and enable metals go (not followed).
   - An undrawn thin metal x ~5970-5985 runs through latch C from y 8525 to 9025, bright in both
     metal shots (`mid.png`): latch B's undrawn x 5748-5764 mirrored; no contact on it seen.
   - A bright strip x ~6066-6090 east of the VSS rail (segmented, `mid.png`): part of the rail
     or a separate metal: not read; nothing connects there in what is drawn.
   - Gate-width profiles (none taken); the inverter hit 3306,4809 rot=180 (0.73) not overlaid.
3. The west gate cluster (x 4480-5330, y 8330-9240): the largest piece; not a known cell. Survey of run 7
   (`w1_a.png`, `w1_m.png` 1.15x; `x1_a.png`, `x1_m.png` 2.6x; `x2.png` 5.2x; `x3_c2.png`, the chip-2 stripped shot at 1.38x):
   two gate columns, roughly mirror images. Left: poly rows at x 4630-4750 and x 4800-4880 either side of a wide metal
   x 4752-4800 (contacts under it at about y 8355-8440, 8590, 8770, 8910, 9110, 9220). Middle: a column of contact boxes
   at x ~4935 (y 8440, 8565, 8700, 8840, 8985, 9110, 9225) under the wide metal x 4926-4978. Right: rows at x 5080-5230
   with contacts at about (5125,8440), (5140,8640), (5120,8770), (5115,8950), (5140,9110) under the wide metal x 5095-5148
   and pads at x 5245-5300. The left column's rows come from pads on the tracks A, B, C of the rows above the cluster
   (track C ends on a pad (4562,8513); track B has a pad at about (4517,8607)) and on thin metals x ~4605 and x ~4648.
   At the top of the left column a diffusion column x 4700-4747 is crossed by two rows in series (y 8462-8485 from the pad
   (4648,8475); y 8505-8525 from track C's pad), with a ringed box below (4702-4728, 8540-8575); a large open diffusion
   (4575-4728, 8350-8425) lies above them. Which wide metal is which supply is not settled (their feeds above y 8330
   are the jogs of the rails noted above).
4. The bus fields and the unit halves on the north and south edges (with `lc1` / `lc3`).

Tool note: `view.py` has no `--notrace`; images wider than about 1300 px (6x of 130 px in two
panels) are downscaled and wasted.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- `lc1_w7040`'s equation is firm since `lc1` run 4 (the upper unit's tie). `r10_b5_q`'s source is the row `busl_y7432` (old name), and its driver R10's bit 5 (`cdp2`).
- "Run 12", the cell's five items read "at all four placements": `lc3`'s stage B0 is a fifth, drawn by hand, read with the same result (`lc3` run 3).
- Geometry of the cell `lc2_ff` (not edited): K3's tie box `B 4863,8801:4898,8836` and the diffusion under it are drawn 9 px past their frame on the plate's side.
  The `vss` box `D 4588,8354:4756,8424` has its outline at y ~8343-8430 and runs on west to x 4440 (drawn by `ur` run 5).

## Corrections (coordinator, from the handoffs of 2026-12-23)

- Geometry, not changed (`lc3` run 4): the cell `lc2_ff` draws node T's box `B 4694,8920:4724,8954` about 12 px inside its ring's outer line on the
  west (the ring spans x 4682-4722 at the master). Corrected at stage B0's hand-drawn copy in `trace/lc3.txt` only.
