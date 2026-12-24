# Central datapath, rows y 8450-11200 (`cdp3`)

Region x 7600-10850, y 8450-11200. Trace: `trace/cdp3.txt`. Helpers: `tools/cdp3_prof.py`
(runs of metal-looking or poly-looking pixels along a scan line) and `tools/cdp3_px.py`
(classifies poly / diffusion / field along a scan line from colour, in the chip-2 shots
and in the clean shot; thresholds are local to this block).

## Columns and tags

Everything is tagged by the array's **column**: `cN` starts at its wide VSS rail,
x = 7605 + 390.3 N (left edge; the rail is about 45 wide), and ends at the next rail.
There is a ninth rail, "c8", at x 10720-10768, which only ends the array.

Inside a column, from the left (x for c5, add 390.3 per column):

| x (c5) | What |
|---|---|
| 9548-9592 | VSS rail ("rail d" in the first run's wording) |
| 9628-9648 | line e: the column's bit line (`cdp3_bl_cN`) |
| 9675-9692 | line f (`cdp3_f_cN`) |
| 9722-9740 | line g, only between the row A cell and channel B (`mac(15-N)`) |
| 9765-9815 at the top of row C and in channel B; 9725-9769 from y 9295 down through rows D-G | VCC rail ("rail a") |
| 9808-9826 | line b: west output of the row C cell (`cdp3_cw_cN`) |
| 9848-9865 | line c: read output of the row C cell (`cdp3_cq_cN`), jogging to 9812 above row E |
| 9890-9908 | line h: node N of the column (`rd_b(7-N)`) from row E down to its channel G track |

The first run numbered "slices" `s0..s7` by a 390-px window that started at the VCC rail.
Its slice sK is column cK for the VCC rail, lines b, c, h and the row E/F transistors,
but its "lines e, f, g of sK" lie right of the next VSS rail and are in column c(K+1).
All net names and tags in the trace are now column numbers; `sK` survives only in a few
comments of the trace file, with that meaning.

Which columns each row occupies:

| Row | Columns |
|---|---|
| A (large cell, cut by the top edge) | c2..c7 |
| C (register cell) | c2..c7 |
| E (pass transistor to bus N) | c0..c7 (c0, c1 pass VSS) |
| F (pass transistor to bus N) | c0..c7 |
| H (register cell, upside down) | c0..c7 |
| lines e (bit lines) | c0..c7 in row H; c1..c7 in rows D-G; c2..c7 in row C |
| lines f | c2..c7 only |

## Status

(2026-12-24.) Everything this package holds is traced: 0 errors, no open net, no open end
(`tools/openports.py --prefix cdp3`: 12 joined), no uncertain item on the parts of the run of 2026-12-17.
**Re-read item R6 is done for this file** (run of 2026-12-24): every rail, bit line, column line and thin metal read
along its drawn length.

- **Registers**: row C (R12, c2..c7) and row H (R13, c0..c7), cell `cdp3_reg`, with their write lines and the
  read gates of rows E and F onto bus N; row A (c2..c7), R14's latch and its comparator with line g,
  match line `g_eq_r14`.
- **Line f** (`cdp3_f_c#`, R14 as read) begins on the pad of its link in channel B (y 8862 in c2, c3, c5, c6; y 9144 in
  c4 and c7). The stub at its place in row A ends at y 8828 in every column and is a piece on nothing
  (`cdp3_a_c2_ffloat` .. `cdp3_a_c7_ffloat`).
- **The cursor match**: `cur_eq_n` = NAND(`bus_eq_r15`, `g_eq_r14`) beside row C, and the latch beside row A
  that holds it while `ck_out` is low: `cur_eq_q`, and its inverse `cur_eq_q_n`, which goes to the six-input NOR
  `bc2_w15739` at the head of the cursor's path (AMB-047 resolved; R51 done for the cluster).
- **The bit lines are the data bus**, all eight: c2..c7 are `db_b5`..`db_b0`, c1 is `db_b6`, c0 is `db_b7`.
- **Clocks**: `clk_lc` = NOT `ck_out` (the wide inverter x 7475-7780, y 8640-8850) and U1, `cdp3_w8063` = NOT
  `clk_lc`, the latch's enable.
- **Supplies**: nine VSS rails; VCC rails of c2..c7, and since 2026-12-24 c0's (the wide metal west of it, from `eof`'s
  piece at y 8460 down to row H) and c1's south of y 9760.
- The channels B, D and G with their tracks to both edges.

## Inventory

Rows (y), top to bottom:

| Row | y | What |
|---|---|---|
| A | about 8400-8790 (cut by the region's top edge) | large cell, six (c2..c7); x 7600-8300 holds other logic |
| B | 8790-9200 | channel: horizontal poly tracks and short poly links under vertical metal |
| C | 9195-9550 | register cell `cdp3_reg`, six (c2..c7); x 7780-8380 other logic |
| D | 9550-9810 | channel: six poly tracks, the west outputs of row C |
| E | 9828-10060 | one pass transistor per column, eight |
| F | 10088-10320 | one pass transistor per column, eight |
| G | 10300-10720 | channel: eight poly tracks in two pieces each |
| H | 10690-11050 | register cell `cdp3_reg` mirrored top to bottom, eight (c0..c7) |
| I | 11040-11200+ | next row, continues below the region |

Horizontal poly lines (y centres):

| y | Line |
|---|---|
| 8818 | `wr_r14`: poly line of channel B, y 8810-8826. East end: a pad with a metal contact at about (10893,8817), on a vertical metal line at x 10888 that comes up from the south and ends there. West end: x 8528 in c2 (field west of it to x 8440, measured). It passes 30 px below the bit-line contact of each row A cell (c5: 9636,8782); its branches into the row A cells are not traced |
| 8907 ... 9123 | channel B tracks onto line g of c7 ... c2 |
| 9533 | `wr_r12`, write line of row C: runs along y 9520-9546 and in every cell loops up (x 9581-9603 in c5), east along y 9476-9498 over the write transistor, and down again (x 9697-9719). West of c2 and east of c7 it runs straight on (seen to x 8355 and x 10900). The first run listed its two levels as separate lines "9493" and "9537". Its west end is the loop of c2 (x 8370; no poly at y 9533 west of that, measured). East end: a pad with a metal contact at about (10940,9531), on a vertical metal line at x 10935 that comes up from the south and ends there |
| 9581, 9624, 9668, 9711, 9754, 9797 | channel D tracks of c7 ... c2: from the west edge to the tap contact under line b |
| 10057, 10317 | gate lines of rows E and F |
| 10361 ... 10664 | channel G tracks of c7 ... c0, each in a west piece (to the row H cell) and an east piece (node N, to the east edge) |
| 10711 | `wr_r13`, write line of row H: the mirror image of row C's, along y 10700-10722 with a loop down to y 10746-10768 in every cell. Its west end is the loop of c0 (x 7605). It runs on east past x 10990, under five vertical metal lines (x 10803, 10848, 10888, 10935, 10975) without a contact |

## Logic

### Row C: `cdp3_reg`, a static register bit with two output buffers (traced)

Master in column c5, x 9545-9950, y 9195-9550; instances at dx -1171, -781, -390, 390,
781. Ten transistors (positions for c5):

| | Gate | Between | W/L | Where |
|---|---|---|---|---|
| write | `wr_r12` | bit line `cdp3_bl` and `x` | 72/22 | diffusion 9620-9692, write line across it at y 9476-9498; bit-line contact below at 9637,9527 |
| pull-down 1 | `x` | VSS and `q1` | 62/25 | x poly 9609-9634 over 9590-9657 x 9350-9412 |
| load 1 | `q1` | VCC and `q1` | 24/54 | strip y 9388-9412 under block C (9670-9724) |
| pull-down 2 | `q1` | `q` and next VSS | 50/19 | column 9914-9933, y 9216-9266 |
| load 2 | `q` | VCC and `q` | 33/54 | strip y 9229-9259 under block 9787-9845 |
| hold | **VSS** | `q` and `x` | 22/94 | L-shaped strip under the grounded block B (9664-9716 x 9241-9320) |
| pull-down W | `q1` | `cw` and next VSS | 79/19 | column, y 9308-9387 |
| load W | `cw` | VCC and `cw` | 26/16 | strip y 9378-9404 under poly 9782-9798 |
| pull-down R | `q1` | `cq` and next VSS | 79/19 | column, y 9415-9494 |
| load R | `cq` | VCC and `cq` | 26/16 | strip y 9448-9474 under poly 9782-9798 |

    x  = bl while wr_r12 is high; otherwise held from q through the hold device
    q1 = NOT x        q = NOT q1 (= x)
    cw = NOT q1       west output, line b -> channel D track -> west edge
    cq = NOT q1       read output, line c -> row E pass transistor -> bus N

So the cell stores the bit line's value in true form and gives it out twice through
separate strong inverters (loads 26/16 against 24/54 and 33/54 inside the latch). The
hold device has its gate on VSS through a poly that does nothing else (pad under a bulge
of the VSS rail, contact at 9592,9218): as in `cdp1_reg` and `cdp2_lat`, only a depletion
device makes sense there. *Believed, not visible.*

The cell is the same circuit as cdp1's `cdp1_reg` (x, q1, q, grounded-gate hold, write
pass from a bit line 62 px right of the VSS rail centre) with the two output buffers
added; the layout is different (findcell with cdp1's master finds nothing here), and it
was traced from this block's photos only.

How the nodes are made, for checking:
- `x`: vertical poly 9609-9634 x 9292-9453. Its top lies on the west end of the hold strip
  (buried contact, drawn `?B`, see Ambiguities); its foot on a small box of diffusion
  (buried contact 9614-9644 x 9430-9458) that is the top-left corner of the write
  transistor's diffusion.
- `q1`: diffusion right of the x gate (9634-9657); an arm at y 9350-9367 to the tie box
  9666-9694 x 9348-9369; the poly over the tie widens east (to x 9752, y 9346-9371), has
  a strip down through block C (the load gate), and climbs in a Z under the VCC rail to
  "band U" (y 9285-9303, then 9275-9300) and the "column" 9914-9933 x 9202-9498 at the
  cell's right edge, where it gates the three pull-downs onto the next column's VSS
  diffusion.
- `q`: diffusion 9843-9908 x 9228-9262, tie box 9850-9892 x 9198-9226 to the load block,
  and the poly band along the top of the cell (y 9199-9222) west to a buried contact
  9676-9706 x 9197-9221 on the top of the hold strip. That band is what the first run
  took for a chain along the row: it stays inside one column cell (field at x 9664-9674).
- `cw`: diffusion "R1" 9862-9912 x 9322-9388 and the lobe west of it round the tie box
  9828-9856 x 9370-9396; the poly on the tie is the foot of the pad that line b lands on
  (contact 9817,9343), and the same poly's strip 9782-9798 x 9350-9414 is the load gate.
- `cq`: diffusion "R2" 9862-9912 x 9442-9495 with the contact of line c (9882,9470), and
  its extension west to the load; tie box 9828-9856 x 9453-9478 to the poly band
  9775-9856 x 9480-9498, whose strip 9782-9798 x 9432-9485 is the load gate. The two
  strips at x 9782-9798 are separate pieces: field at y 9418-9430 (measured).
- The pull-downs through the column are at y 9216-9266, 9308-9387, 9415-9494 (dark bars
  across the column at 9214, 9268, 9304, 9388, 9412, 9496); between them is field.

Instances: c3..c7 match the master (cellcheck 3-5 % of blocks, the differing ones in
channel D below). c2 differs only at its VSS rail: no cell to its left, so the diffusion
under the rail is one box (8386-8440 x 9350-9412, one contact) feeding pull-down 1.

*Believed:* a 6-bit register written from the data bus through the bit lines, readable
on bus N, whose outputs go west. R12 (display start, high) and R14 (cursor, high) are
the 6-bit readable registers of this chip type; which one this is depends on where the
`cdp3_cw` lines go west of x 7600, and on which select line drives `wr_r12`.

### Row H: the same register cell, eight bits (traced)

`cdp3_reg` mirrored about a horizontal line (y' = 20244 - y) in c0..c7; findcell scores
0.82-0.89 (0.75 for c0), cellcheck 3-6 % of blocks for c1..c7. The first run's "variant,
score 0.40 at offset 0,1538" was the unmirrored cell locking onto the rails. Same
equations with

    x  = bl while wr_r13 is high
    hw = NOT q1       west output: line b up to the west piece of the channel G track
    hq = NOT q1       read output: line c up to the row F pass transistor -> bus N

- The bit line is the same line e as in row C (contacts at 9637,9527 in row C and
  9637,10717 in row H, c5): the two registers share bit lines in c2..c7. In c1 the line
  runs on up past y 9500 (not followed); in c0 it was seen only inside the cell (its
  contact at 7686,10717), because above the cell a wide rail lies at x 7680-7728.
- c0 differs only at its VSS rail (one box of diffusion, 7598-7650 x 10832-10894, one
  contact), like c2 in row C. In c0 and c1 block B lies in the open: no line f there.

*Believed:* rows C and H are one 14-bit read/write register pair, high 6 bits in row C
(c2..c7) and low 8 bits in row H, i.e. R12/R13 or R14/R15, with c0, c1 of the high byte
reading 0. Bit order within a byte is not established here.

### Rows E and F (traced)

    row E, c2..c7:  pass transistor, gate rsel12_buf, between cdp3_cq_cN and rd_b(7-N)
    row E, c0, c1:  pass transistor, gate rsel12_buf, between VSS and rd_b(7-N)
    row F, c0..c7:  pass transistor, gate rsel13_buf, between cdp3_hq_cN (row H cell) and rd_b(7-N)

All sixteen are W/L about 190/28. `rd_b(7-N)` leaves east on its channel G track. So N is
an eight-line bus that gets the six row C bits (and 0 on c0, c1) when `rsel12_buf` is
high and the eight row H values when `rsel13_buf` is high: a read bus, with the two
unused top bits of the 6-bit register reading 0. That makes c0, c1 the two most
significant bits if the order is monotonic (not established).

### Gate beside row C, c0-c1 (traced; x 7810-8360, y 9150-9500)

Where row C has no cells there is one gate. Its pull-down chain is a diffusion
7932-8062 x 9250-9372 with two poly gates across it in series and the contact of c1's VSS
rail at the bottom (8000,9378); its load is a poly block 8116-8150 over a strip to a VCC
contact (8178,9275) under a wide VCC metal that becomes c1's VCC rail.

    cur_eq_n = NAND(bus_eq_r15, g_eq_r14)        (until 2026-12-17 extracted as c1's bit line: see below)

- `bus_eq_r15` (gate 1, y 9279-9300): poly from the west edge along y 9450 to a contact
  (7765,9448), a metal bar east along y 9451, up the lower piece of the x 7880 line to
  the gate's pad (contact 7878,9297).
- `g_eq_r14` (gate 2, y 9328-9348): the gate poly runs down the left side and east along
  y 9423 to a contact (8335,9428) on a metal line at x 8327 that comes down from above
  y 9150 (not followed).
- Output: a buried contact at the top left of the chain (7924-7958 x 9238-9271) to a poly strip and pad, contact
  7878,9228, and up the upper piece of the x 7880 line to the pad (7878,8385) (the two pieces of that line are
  separate, poly lies between the two contacts). The load's plate is tied to the output strip by a buried
  contact at (8092,9233).
- **Line e of c1 only passes over that tie box** (corrected 2026-12-17; the first run read a metal contact there,
  "`?B`, one box joining metal, load gate and output strip", which put the NAND's output on c1's bit line). The box
  (8084-8105 x 9222-9250) has a flat tan floor in the clean shot and no hole, like the two boxes of the latch
  below and unlike the pads (7940,8300), (7945,8750), (7878,9228), whose holes are round and green in the same
  shot (`tools/cdp3_mos.py`, five shots, 7x; `tools/px.py row 9234`); both edge lines of the metal run on over
  it (chip 2, 58 of 61 rows).
- A piece of `db_b7` (`cdp3_k_a` (old name) in older notes) only passes: metal at x 7835 from a contact (7833,9165) on the poly line y 9168 (east end: the
  contact (8290,9165)) down to a contact (7835,9401), a poly cross-under below the metal bar of `bus_eq_r15` (no
  metal over it, checked at 4x in both metal shots), contact (7835,9490), metal west and then down at x 7772 to the
  contact (7771,10143): "Data bus bit 7" below.

### The cursor match latch beside row A (2026-12-17; traced; AMB-047 resolved)

x 7780-8260, y 8240-8830: three units on the VSS rail x 7990-8036, 11 transistors, with ck = `cdp3_w8063` (a
buffered `ck_out`):

```
cur_eq     = NOT cur_eq_n                                            unit a, y 8317-8411
cur_eq_q   = NOT(cur_eq_q_n OR (cdp3_w8063 AND cur_eq_n) OR rst_b)   unit b, y 8356-8594
cur_eq_q_n = NOT(cur_eq_q OR (cdp3_w8063 AND cur_eq))                unit c, y 8577-8808
```

A cross-coupled pair gated by ck: while `ck_out` is high `cur_eq_q_n` follows `cur_eq_n`, and it holds when
`ck_out` falls; `rst_b` high forces `cur_eq_q` low. So `cur_eq_q_n` is the cursor match, active low, held.
(That the comparators' lines are the memory address, so that this is the cursor, is believed as before.)

- **The same latch is drawn elsewhere, firm**: `tools/findcell.py` on the cluster's metal finds `tl4`'s latch
  (4646-4961 x 3217-3757) at offset (-3254,-5053), score 0.72, with the same devices, the same equations and the
  same closed poly stub on a buried contact that leads nowhere ((7938,8474) here).
- **The metal x 7927-7957 is `cur_eq`'s** and has two contacts, its end pads (7941,8301) and (7945,8752). The boxes
  under it at (7938,8474) and (7938,8650), on which the earlier runs' readings failed, are buried contacts with
  the metal passing over: no pad ring, no hole, a flat tan floor in the clean shot, against a round green hole in
  both end pads (`tools/cdp3_mos.py OUT 7940,8300 7938,8474 7938,8650 7945,8750 8092,9232`). The first is the closed
  stub; the second joins `cur_eq_q_n`'s row y 8647 to unit c's node.
- **The diffusion is one across each of the gaps between two metals** the earlier runs left open
  (`tools/cdp3_gap.py`, mean red minus green; field controls in the same gap):

  | gap x 7970-7980 | metal | clean shot | |
  |---|---|---|---|
  | 8466-8486 (stub box, unit b's node) | +30 | +13 | joined |
  | 8542-8550 (west finger, lower VSS box) | +11 | +15 | joined |
  | 8662-8672 (unit c's box, its node) | +17 | +14 | joined |
  | 8706-8716 (unit c's west side, its middle node) | +13 | +16 | joined |
  | 8570-8600 and 8600-8628 (controls) | +1, +14 | -14, -15 | field |

  The clean shot separates them; the metal shot alone does not (+14 on field). The two crossings of the
  other gap, x 8046-8058 at y 8480-8490 and 8616-8628, read +18 and +20 in the clean shot (field at
  y 8180-8270 and 8690-8730: -1, +1).
- Loads: L1 (8103-8157 x 8317-8384) tied at (8110,8400), L2 (8103-8157 x 8429-8518) at (8073,8457), L3
  (8103-8157 x 8548-8620) at (8065,8584); VCC contacts (8185,8362), (8183,8480), (8182,8580).
- Gate polys: `cur_eq_n`'s row from the pad (7878,8385) is unit b's first gate and, turning north east of the
  rail, unit a's; ck's row from the pad (7836,8430) is unit b's second gate, and its second row (pad (7838,8582),
  a column x 7788-7806, row y 8677-8698) unit c's first; the row y 8505-8525 is two polys, `rst_b` on unit b's
  west finger and `cur_eq_q_n` (L3's plate) on its east finger, with the gap x 7979-7997 between them; `cur_eq_q`
  goes by a metal from the pad (8120,8448) to the pad (8121,8664) and unit c's gate.
- `cur_eq_q_n` leaves west on the row y 8637-8658 to the pad (7834,8647), the metal x 7835 and the row y 8863
  (`cur_eq_q_n`'s section below). The row's `?` from x 7592 to the pad (7834,8862) is removed (2026-12-17): salmon
  between two unbroken edges from x 7610 in the clean shot, a round hole at (7836,8862). West of x 7592, under the
  wide rail, it is `busl`'s `?P` (AMB-046): the clean shot's dark red patch there has both edges unbroken in all
  four shots, and the latch gives the row the driver that the broken reading would deny it.

**c1's line e is `db_b6`**: the metal x 8064-8087 runs through the cluster from `cdp2`'s bus line (y 7805-7821) to row D.
(2026-12-21 01:43 +0000: until then this file's line began at y 7825 and `cdp2`'s cell line, `cdp2_lat` copy `r10_b6`, x 8075,
ends at y 7821: 4 px undrawn, two nets joined by `@alias` alone. The line now begins at y 7805. Evidence that it is one
metal across y 7821-7825: `tools/px.py col 8076 7790 7856 3 metal,metal1,acid1b` has bright metal in both chips at
y 7820-7826 (chip 2 201/170/90, 194/169/87, 195/167/70; chip 1 232/182/85, 220/187/95, 179/166/98); `px.py row 7823
8052 8100 3` and `row 7845` give the same metal, x 8067-8083 between edge lines at x 8064 and 8085-8088, in both chips
above and below the old gap, and the clean shot's pink protected strip x 8067-8088 at y 7823; the dark bars at y 7797-7805
(the south ring of the cell's contact pad at about (8080,7793)), y 7810-7817 (the south edge of the contact's land,
which `cdp2` draws to y 7817; corrected by review round 7) and y 7829-7838 (the north edge of a poly row, which runs
on past the metal on both sides) lie outside the 4 px and are in c2 and c3 at the same y (`tools/tl5_tracks.py v 8466
7770 7870`). View at 5x in both metal shots and the clean shot: `cache/scratch/cdp3/join-before.png`. c2..c7 were
already joined by drawn metal: this file's `M X,7556 y8040` lies on `cdp2`'s cell lines. c0's line comes in by its pads.)
Both its edge lines are there on every plain row tested (y 8120-8230, both chips) and on most rows over the ties
of L2 and L3 and over the NAND's box; `tools/tl5_tracks.py v 8076 7500 7840` gives only bars of 20 px or less.

### Data bus bit 7: from `cdp1` to the bit line of c0 (2026-12-17; traced, wiring only)

Columns c0 and c1 have no cell in rows A and C, so bit 7 goes round the west logic. From `cdp1`'s contact
(9290,5070) on the line `db_b7` (firm there), north to south:

| Piece | Where | Drawn in |
|---|---|---|
| metal | from the pad south, a jog on y 5101-5117 to x 9335, down to the pad (9332,5782) | `cdp3`, last 94 px `cdp2` |
| poly | the jumper y 5783 west to the pad (8943,5782) | `cdp2` |
| metal | x 8946 to the pad (8943,6044), where it ends | `cdp2` |
| poly | line y 6042 west to the contact (8335,6042) | `cdp2` |
| metal | x 8335 to the pad (8335,6714) | `cdp3` |
| poly | y 6715 west to the pad (8161,6716) | `cdp3` |
| metal | x 8162, over `cdp2`'s piece `ga` and through row C's slice s1, to the pad (8162,8060) | both |
| poly | y 8060 east to the pad (8291,8060) | `cdp3` |
| metal | x 8291 to the contact (8290,9165) | `cdp3` |
| poly, metal | y 9168, x 7835, the cross-under, x 7772 to the pad (7771,10143) | `cdp3` |
| poly | y 10141 west, x 7692 south to the pad (7687,10272) | `cdp3` |
| metal | x 7687 into the row H cell of c0 | `cdp3` |

- Pads: each of the six drawn here has a hole in the clean shot and a ring with a bright centre in both metal
  shots (`tools/cdp3_mos.py OUT 8335,6714 8161,6716 8162,8060 8291,8060 7771,10143 7687,10272`).
- Each metal is one piece: `tools/follow.py` from (8335,6650) N ends at y 6042, (8161,6760) S at y 8066, (8291,8100)
  S at y 9170, (9335,5130) S at y 5788, with `--gap` 40 or 60.
- Crossings without a contact, at the follower's candidates: (8161,7050), (8163,7610), (8165,7685), (8165,7735),
  (8292,8735), (9335,5536): no hole (same tool); the metal is narrow there because it runs over poly.
- **What made `rax_o4` look like this wire was an error in `cdp2`** (R68): its slice s3's through track was drawn
  straight from the pad (8943,6044) to row B. The metal ends on that pad (bare ground at y 6066-6078 in both metal
  shots, open poly at y 6340-6380); the track is another metal, x 8900, on line y 5826 (`rax_o4`), which jogs east
  at y 6386-6397 to x 8942. Corrected in `trace/cdp2.txt`, its own commit.

So `db_b7` writes bit 7 of R13 (row H, c0) and R15 (`cdp4`'s slice s0), and the same eight lines write R12-R15. The
widths agree with the data sheet, and c0 lies next to c1 = `db_b6`.

### West logic: U1 and the lines into the cluster beside row A (2026-11-20; traced)

**U1** (x 7296-7855, y 7940-8080) is the unit of the gate column between `eof`'s `g7700` and its three
inverters U2-U4: `eof`'s inverter cell `eof_dinv` moved by (0,-390), written out here and fitted (the
overlay `cache/scratch/cdp3/u1.png` fits; this copy's node has a poly cap on its buried contact that goes
nowhere, and its load plate's foot is the output):

```
cdp3_w8063 = NOT clk_lc          pull-down W 57; load 27/56
```

- **Input** `clk_lc`: the gate row y 7986-8006 runs west to a pad (7313,7995); a thin metal
  x 7309-7323 runs south from it to a pad (7313,8625) and ends on both (bare ground north of the first,
  `px.py col 7316 7950 7985 5`, and south of the second, `px.py col 7316 8636 8660 4`; `tl5_tracks.py v
  7316 8010 8610`: bars only). That pad's poly runs east and south (a column x 7393-7415, under a
  horizontal metal y 8700-8715 with no contact) to a pad (7400,8778), on which a metal from the west
  along y 8749-8765 ends (`textmap.py 7380 8762 7424 8802 3`; `px.py row 8757 7340 7400 6`). That metal is
  a line of the bus field's staircase (`follow.py 7340 8757 W`: corners (7146,8752), (7145,8714),
  (7013,8710), (7011,8628), (6843,8618), end (6843,8536)): drawn to x 7330 (port).
- **Output** `cdp3_w8063`: the plate's foot runs east to a pad (7838,8062); a metal x 7826-7848 runs
  south through a pad (7836,8430) to a pad (7838,8582), where it ends (`tl5_tracks.py v 7837 8080 8600`).
  The first pad's poly row goes east and the second's goes west and round into a row y 8675-8697: two
  gates of the cluster beside row A (ports).

**The output line of the gate beside row C** (the upper piece of the x 7880 line): one metal from
y 9150 north to a pad (7878,8385), where it ends (`tl5_tracks.py v 7879 8400 9240`: bars of 14 px or
less). The pad's poly row goes east into the cluster (port). A second metal on the same x comes from the
north and ends on a pad (7878,8315), 70 px away: another net (bare ground between,
`px.py col 7880 8330 8372 4`).

### The bit lines north of row A (2026-11-20; traced, wiring only)

`cdp2` draws each slice's bus-line metal to y 7556 at s2 and, through its latch cell placed at dy 1476, to y 7821 at s3..s7 with the contact at y 7789 (x 8465, 8855, 9246, 9636, 10026, 10416; review round 3: the lines drawn here duplicate that stretch); this file's
bit lines start at y 8040 (x 8466, 8857, 9248, 9638, 10028, 10419). Between the two each is one metal:
`tools/tl5_tracks.py v X 7560 8050` for the six x finds no stretch without metal over 21 px, and the
stretches over 14 px are the ring of the contact at y 7789 ON the line (bright centre and ring in both metal shots; at (8466,7604) and y 7700-7730 the dark stretches have no hole in the clean shot and are not breaks: review round 3), `textmap.py 8836 7754 8880 7824 3`, `8444 7574 8490 7620 3`): taps of
`cdp2`'s channel 3, which are that package's and are not drawn here. View `cache/scratch/cdp3/bl3.png`
(c3, 3.6x). The names are joined by `@alias` (the bus names are canonical):

| bit line | x | is |
|---|---|---|
| `db_b5` | 8466 | `db_b5` |
| `cdp3_bl_c3` (old name) | 8857 | `cdp2_c_s3_bus` (old name) = `db_b4` |
| `cdp3_bl_c4` (old name) | 9248 | `cdp2_c_s4_bus` (old name) = `db_b3` |
| `cdp3_bl_c5` (old name) | 9638 | `cdp2_c_s5_bus` (old name) = `db_b2` |
| `cdp3_bl_c6` (old name) | 10028 | `cdp2_c_s6_bus` (old name) = `db_b1` |
| `cdp3_bl_c7` (old name) | 10419 | `cdp2_c_s7_bus` (old name) = `db_b0` |

No gate's equation changes: six bus equations (`db_b#` = NOT `dl#_q_n`) gain the alias, and 108 transistor
terminals in this package now read `db_b#`. c1's line e (x 8076) is `db_b6` and c0's is `db_b7` (2026-12-17:
"The cursor match latch", "Data bus bit 7").

### The clock inverter (piece `ckb`, 2026-11-20; traced)

Under the VSS rail (x 7552-7645 at this height) and the wide VCC metal (x 7682-7770) lies one diffusion,
x 7494-7712, y 8658-8770 (it runs on 50 px west of the rail: review round 4) (`railprof.py 7560 7615 8640 8810`, `7685 7710 8640 8860`). The poly of `eofw`'s
corner pad (7446,8732), which is `ck_out`, enters from the west along y 8722-8745, turns north at
x 7625-7648 and east along y 8678-8698 to its end at x 7722: it parts the top-left of the diffusion (two
rail contacts, (7572,8680) and (7592,8688)) from the rest, the output node. East of the rail a second
poly (y 8772-8802) crosses the node's south end down to a diffusion that runs east to a box with a
contact (7755,8818) on the VCC metal: the load, its gate tied to the node by a tail west and a buried
contact (7598-7626, 8768-8798) on a tab. The thin outlined strip at x 7655-7672 between the two metals
is the usual artefact of a gap between metals (layers notes), not layout.

```
clk_lc = NOT ck_out            pull-down W about 260 (the poly's whole path across the diffusion); load 70/29
```

The node leaves west by a neck (y 8750-8764: a tab bounded by edge lines at y 8747 and 8765 in both
chip-2 shots, `cache/scratch/cdp3/w3.png`, 9x) into a buried contact (7495-7533, 8762-8792) under the end
of a poly row y 8768-8790, which runs west under the track x 7455-7475 (poly colours without a break,
`px.py row 8778 7400 7556 8`) onto the pad (7400,8778): the pad of U1's input wire. So the two pieces of
this run are one circuit: this inverter drives U1 and the metal that ends on that pad.

That metal is a line of the bus field's staircase. From the pad it runs west along y 8757, north at
x 7146, west along y 8713, north at x 7012, west along y 8621, north at x 6843, west along y 8541, north
at x 6667, west along y 8452 and north at x 6467 onto the metal that `lc2` draws as the branch of latch
C's enable (`M 6168,8301 x6450`). Every piece passes the two-chip metal test with bars of 14 px or less
(`tl5_tracks.py` on the ten pieces: the bars are the edges of the poly columns under the staircase). At
(6843,8533) the follower stops on such a bar; the metal turns west there (`px.py row 8541 6790 6850 4`:
metal at x 6794-6802, 6814-6830, 6838-6848 with two 8 px bars; `cache/scratch/cdp3/st2.png`, 6x).
With every package loaded the join gives:

```
lc2_w8822 = NOT((clk_lc & tl3_w3982) | lc2_w8688)        lc2's latch C, enabled while ck_out is low
lc2_w8688 = NOT((clk_lc & lc2_w9005) | lc2_w8822 | rst_c)
cdp3_w8063 = NOT clk_lc                                  U1
```

### `cur_eq_q_n`'s metal north of its pad (2026-11-21; traced, wiring only)

The pad (7835,8862) at the east end of `cur_eq_q_n`'s row y 8863 (uncertain west of x 7592, under the wide rail:
`busl`'s Ambiguity 17) carries a thin metal (12 px) that
runs north on x 7835:

- from the stub drawn before (to y 8800) on north to its end on a pad with a contact at (7834,8647)
  (`tools/follow.py 7835 8800 N --gap 16` ends at (7834,8642); ring, bright centre and a hole in the clean
  shot: `tools/cdp4_padc.py`). On the way it passes over U1's second row y 8675-8697 (two edge bars,
  `tools/tl5_tracks.py v 7835 8665 8850`; no hole): no contact.
- **It is not the metal of `cdp3_w8063`**, whose pad (7838,8582) lies 65 px further north on the same track
  position: between the two pads' rings (y 8600 and y 8630) there is bare ground (163-168 in the chip-2 metal
  shot at y 8610-8620, `tools/px.py col 7834 8590 8640 5`): two metals end to end.
- From the pad a poly row runs east (y 8637-8658): open poly at x 7850-7868, under the metal x 7874-7886
  (the x 7880 line of the gate beside row C's output) with no contact (bright metal between two edge bars,
  clean shot salmon with no hole), open poly again at x 7898-7918, and then the ring and bright centre of the
  box (7935,8648) under the metal x 7927-7957 (`tools/px.py row 8647 7790 7960 6`; `x7835_a.png`,
  `ov_x7835.png`). Nothing leaves the pad west or north (field).

The row runs on to the box (7938,8650), a buried contact on unit c's node of the cursor match latch, which drives
it (2026-12-17).

### Channel B (traced, wiring only)

- Six poly tracks from the west edge (y 8907 ... 9123) each end at a contact on line g of
  one column (c7 ... c2). Line g comes down from the row A cell and **ends at that
  contact** (checked in all six: no metal below it; the first run had drawn it down to
  y 9200). So each row A cell gets one line from the west.
- Six poly links join line f of a column (contact at x 9681 in c5) to the "x 9893" line of
  the same column, which comes down from the row A cell and ends at the link (links at
  y 8862 for c2, c3, c5, c6 and at y 9144 for c4, c7). Line f then runs down through the
  row C cell without a contact and on to the bottom edge.

### Row A: R14's latch row and the comparator of line g with R14 (2026-11-19; traced)

Row A is, in each of c2..c7, the cell pair of `cdp4`'s row R1, 3015 px north (`tools/findcell.py 8370
11060 8790 11490` and `... 8370 11495 8790 11845`: six hits each at dy -3015/-3016, scores 0.83-0.88; c2's
comparator 0.72, see below). It is placed from `cdp4`'s cells (`@requires cdp4`), and every copy was
checked with `tools/cellcheck.py`. The gates in full are in `notes/blocks/cdp4.md` ("Row R1 upper", "Row
C latch"); with this row's names:

    cdp4_la_c#_a   : storage node, written from the bit line cdp3_bl_c# while wr_r14 is high
    cdp4_la_c#_n2  = NOT cdp4_la_c#_a
    cdp4_la_c#_q   = NOT cdp4_la_c#_n2
    cdp3_f_c#      = NOT cdp4_la_c#_n2            (the buffered output: R14 as read, cdp4's selector source a)
    cdp4_xr_c#_nor = NOR(mac(15-#), cdp4_la_c#_q)
    cdp4_xr_c#_ne  = NOT((mac(15-#) AND cdp4_la_c#_q) OR cdp4_xr_c#_nor)        = mac(15-#) XOR cdp4_la_c#_q
    g_eq_r14       = NOR(cdp4_xr_c2_ne, ..., cdp4_xr_c7_ne)                     high when line g equals R14's q in all six columns

- **Latch row** (y 8490-8830): the latch cell upside down, strobe `wr_r14` (the poly y 8818 already drawn),
  data from the bit line (line e; contact (8466+dx, 8794)), buffered output by the land's contact
  (8712+dx, 8757) onto the metal x 8722 (the "x 9500 line") and the link poly to line f. So **row A is
  R14** (firm: `wr_r14` by `regs`), and line f is R14's buffered output.
- **Comparator row** (y 8040-8490): the bus-tap metal of the cell (x 8556+dx, top end y 8047) is line g,
  which the tracks of channel B bring from the west. Line f's metal runs on up through the row as a stub
  (top end y 8052, no contact above the link).
- **c2** has the short pull-down and, east of it, the match line's load, exactly as `cdp4`'s slice s0
  (hand-drawn, `cdp4`'s items moved by +782,-3015): poly A x 8407-8604 with its leg on field, VCC
  contact (8632,8175) under a pad of the rail, load gate x 8685-8727 with a buried contact on the line at
  its head, and the same tab of the line under the top end of the tap track (8548-8570, 8059-8099; no
  contact read, as `cdp4`'s Ambiguity 12).
- **West end of the match line**: the band ends in a framed box (8328-8368, 8098-8145) read as a buried
  contact; a poly runs south from it (x 8333-8350) to a pad (8323-8357, 8192-8227) whose contact
  (8334,8209) starts the thin metal x 8336. `tools/follow.py 8330 8260 S` follows that metal to (8336,9430),
  the contact of the NAND's gate 2: **the match line is `g_eq_r14`**. The one contact candidate on the way
  (8336,9090) is a crossing (`tools/textmap.py 8318 9072 8354 9110 3`: no hole).
- **East end**: the line stops under the ninth VSS rail; c7's comparator and latch take VSS from lands
  under that rail (contacts (10745,8443), (10745,8637)).

So the NAND beside row C is NAND(`bus_eq_r15`, `g_eq_r14`) = NOT((bus lines = R15) AND (line g = R14)): with
the bus lines and line g believed to be the low eight and high six address bits, **the cursor match,
active low** (believed for what the lines are; the gates are firm).

### Re-read item R6: the lines drawn at full length (run of 2026-12-24)

R6 asks of every line drawn once at full length through many rows: one metal, or pieces on different nets (trap 11)?
Method as `cdp2`'s run 3: `tools/rdp2_r6.py dark` (stretches with no metal in either metal shot, column against column),
`tools/eof_edgepair.py` (the two edge lines row by row), `tools/eof_marm.py v` (a flank without an edge line is an arm),
`tools/tl3_thin.py`, `tools/busl_mdrawn.py` (metal no file draws), `tools/cdp3_mrow.py` (new: a wide metal's body along
rows), and a view where one column differs. Views in `cache/scratch/cdp3/r6/` (not in git). Four pieces.

**Piece `f`: line f is two metals in every column (a connection changed: six pieces named).**

Corrected 2026-12-24 by review round 8: the tracer read the break in c4 and c7 only, where it is 290 px long. In c2, c3,
c5 and c6 the stub out of row A ends at the same place (y 8829-8832) and the pad of the link at y 8862 begins 16 px
further south: `tools/t.sh cdp3 px.py col 8513 8822 8856 2 metal,metal1,acid1b` has metal to y 8828, a dark line, then y
8836-8842 at 105-141/95-129/62-87 in chip 2 (bare ground; metal is 200 and more) and the clean shot **open green**
(121-147/132-165/93-102), where the control, the metal x 8722 running onto its pad (`col 8722 8822 8856 2`), stays
protected pink (187-205/110-118/125-133) all the way; `px.py row 8839 8496 8530 3`: the green runs right across x
8499-8526 with no edge pair in either metal shot; `col 9684 8826 8850 2` (c5) the same. The reviewer's views:
`review-8/f_c2.png`, `f_gap_metal.png`, `f_gap_metal1.png`, `f_gap_acid1b.png` (4.5x). So the stub is the row A cell's own
piece, the same in all six columns, and line f proper begins on the link's pad in each. What follows is the first
reading, of c4 and c7, which stands for those two.

Line f (x 8513 + 390 per column, c2..c7) was drawn as one metal from its top in row A (y 8052) through channel B, where
the link poly brings R14's buffered output onto it, and on down to `cdp4`.

- `.venv/bin/python tools/rdp2_r6.py dark 8052 11052 8 8512 8902 9293 9683 10073 10464 --min 12`: **no metal for 313 px,
  y 8828-9140, at x 10464 (c7), and for 162 + 38 + 106 px over the same stretch at x 9293 (c4)** (the breaks are the mac
  poly rows that cross there); the other four have bars of 15-31 px at the link's pad (y 8862) and nothing else there.
- `tools/t.sh cdp3 px.py col 9294 8790 8850 4 metal,metal1,acid1b`: metal to y 8826 (chip 2 180-223 in red, the clean
  shot pink 172-192/117-123/115-126: protected field, no poly or diffusion under the end, so no contact), a dark line at y
  8830-8834, then bare ground: 152-169/128-140/80-85 in chip 2, 120-142/112-119/52-75 in chip 1, and the clean shot **open
  field** (135-153/105-125/84-96). `px.py row 8950 9270 9320 3`: no metal at all across x 9270-9318 (chip 2 147-176/106-128,
  chip 1 green 67-90), where c3's line (`row 8950 8880 8930`) has 183-214/150-174 between two dark lines and the clean shot
  210-221/157-169 (salmon, the poly row under the metal). `px.py col 10465 8800 8850 5` and `col 10465 8900 9160 20`: the
  same at c7 (metal to y 8825; 156-164/125-138/78-89 and the clean shot khaki 156-161/131-145/100 from y 8940 to 9100),
  against c6 (`col 10074 8900 9160 40`: 181-217 in red, the clean shot pink).
- In c4 and c7 the link is at y 9144, not y 8862 (as drawn since the first run): the metal x 9503 / 10674 from the latch's
  output pad runs down to it, and line f **begins on the link's pad** (9291,9144) / (10462,9144) and runs south. The piece
  from row A is a stub that ends on nothing at y 8828.
- Views: `chB_c34.png` (1.8x, channel B of c3 and c4 with the trace), `f_c4.png` (3x, both metal shots and the clean shot),
  `f_c7_after.png` (3x, c7 with the corrected trace).
- The stub has no contact in row A either: `rdp2_r6.py dark 8052 8795 ...` has only bars of 12-20 px on all six;
  `tools/eof_marm.py v 9293 8070 8815 --w 18` and `v 10464 ...`: no arm; the one stretch c2 and c4 have alone, 19 px at y
  8476-8494, is a poly row under the line (`tools/textmap.py 9272 8466 9314 8504 3`: two bars with a half-bright stretch
  between, the clean shot poly's salmon without a hole).

Changed: each column's `M x,8790 y9200` is two pieces (to y 8828; from y 9126 in c4 and c7, from y 8846 in the other
four); the stubs with their parts in row A (`M x,8052 y8795`) are named `cdp3_a_c2_ffloat` .. `cdp3_a_c7_ffloat`, and the
labels of `cdp3_f_c#` moved to (x, 9180). 347 to 353 nets in the file; no transistor and no equation changes:
`tools/t.sh cdp3 sameconn.py ab12522` and `.venv/bin/python tools/sameconn.py ab12522` list the six new names and
nothing else. `cdp3_f_c#` = NOT `cdp4_la_c#_n2` reaches `cdp4`'s selector as before, in all six columns.

**Piece `vccw`: two VCC rails that no file drew (geometry only; R100).**

`.venv/bin/python tools/busl_mdrawn.py h Y 7600 10850` at 27 heights from y 8060 to 11150 lists as UNDRAWN (apart from
slivers under 12 px at edges) only metal at x 7686-7772 (y 8470-10000), x 7773-7812 (y 10660) and x 8164-8201 (y
9900-10660). Read with `.venv/bin/python tools/cdp3_mrow.py h 7650 7850 Y ...` and `h 8130 8280 Y ...`:

- **The wide VCC metal west of c0 is one metal from `eof`'s piece to row H.** Body x 7729-7773 at y 8440-8553 (`eof` draws
  it to y 8460 as x 7722-7776); it widens west to x 7684-7773 at y 8560 (this file drew the wide part from y 8640 only);
  south of the clock inverter and the poly row y 8853-8870 (from y 8872; review round 8) it is x 7687-7729 through channel B, past the NAND and rows D-F to y 10125; it
  crosses `db_b7`'s poly row y 10128-10146 without a contact (`tools/t.sh cdp3 textmap.py 7676 10100 7740 10172 3`: two
  bars y 10127-10133 and 10151-10157, the body B-E between them in both chips; `px.py col 7716 10100 10172 3`), then
  steps east twice: x 7687-7730 to y 10236 (over `db_b7`'s poly column x 7683-7700, no contact; review round 8), x 7705-7773 (y 10182-10240), x 7729-7773 (to y 10405), x 7729-7815 (y
  10355-10408), x 7773-7815 down to row H's c0 cell, whose own VCC piece (x 7776-7816) begins at y 10684. **It is c0's VCC
  rail**: the row H cell of c0 had no drawn feed. Drawn as nine rectangles after `M 7726,8640 y8850 w=88`. Views:
  `c0_n.png`, `c0_s.png` (0.85x, every trace), `c0jog.png` (2x, three shots), `vccw_n.png`, and the overlays
  `c0jog_after.png`, `vccw_n_after.png`.
- **c1's VCC rail runs on south of y 9760.** Drawn x 8206-8250 to y 9760; the metal is x 8163-8250 at y 9745-9800 and x
  8163-8207 from there down rows D-G into row H's c1 cell (its piece x 8165-8205 from y 10684): `cdp3_mrow.py h 8130 8280
  9745 ... 9820` and `... 9850 ... 10700`; views `c1jog.png` (2.8x, three shots), `c1jog_after.png`. Drawn: `M
  8163,9745:8250,9800`, `M 8185,9795 y10690 w=44`.
- The file's `vcc` metal is 11 pieces instead of 13 (`tools/t.sh cdp3 netlist.py`). Nothing these metals cross is
  joined to them: the two `sameconn.py` runs above list only piece `f`'s names.

**Piece `rails`: every other supply rail is one metal, as drawn.** `rdp2_r6.py dark 8040 11200 20 7623 8013 8403 8793 9184
9574 9964 10355 10743 --min 14` (VSS): nothing (x 7623 only north of y 8556, where it is not the rail, as drawn). VCC, upper
pieces (`dark 8040 9200 20 8618 9009 9400 9790 10180 10571`): one bar of 15 px at y 8265-8279 in all six; `dark 9150 9300`
at the stem into row C: a bar of 15 px at y 9285-9299 in all six; lower pieces (`dark 9280 11120 16 8576 8966 9357 9747
10137 10528`): nothing down to the pad at the foot of row H (y 11009 on: the stem is at x + 43, as drawn).
`tools/t.sh cdp3 tl3_thin.py ... --thr 176 --min 14` on the left logic's rails (x 8206-8252 y 8246-9155; 8206-8250 y
9390-9760; 8205-8255 y 7825-8260; 7552-7645 and 7682-7770 at the clock inverter; 7552-7598 and 7722-7776 y 7925-8060;
7990-8036 y 7825-8455): dark in neither chip anywhere.

**Piece `lines`: the other vertical metals, one metal each between their drawn ends.**

- Bit lines (x 8466 + 390 per column, y 7556-11060; c1's x 8076 from y 7805; c0's x 7687 from y 10272): `rdp2_r6.py dark
  ... 9 ... --min 12`. Bars of 12-22 px, alike in all or most columns. The longer ones: 35 px at y 9288-9322 and 33-56 px
  at y 9402-9457 inside the row C cell (and the mirror of the first in row H, y 10920-10954):
  `tools/eof_edgepair.py X-10 X+10 9282 9328` and `... 9398 9462 --win 3 --brief` at all six: both lines on 33-64 of 47-65
  rows in chip 2, at most 3 rows with neither (c5's second stretch has 15 rows with neither in chip 1 alone, a blot), the
  clean shot the pair on 0 rows. 17-19 px at y 10725-10743 in row H: the south side of the ring of the line's contact
  (8466,10720) and a poly row's edge, the same in the column that does not reach the threshold (`textmap.py 8445 10712 8484
  10754 3` and `8836 ...`; view `blH_c2.png`, 6x, four shots). c1's line alone: 39 px at y 8568-8606 and bars to 21 px at y
  9215-9287 (the latch and the NAND under it): both lines on 39 of 51 and 71 of 83 rows in chip 2, at most 3 with neither.
  The pads at y 7763-7818 (c3, c5) are `cdp2`'s contact (its run 3).
- Line g: in channel B each ends on its contact as drawn (the ring, then no metal: `dark 8770 9150 8 8560 8950 9341 9731
  10121 10512`). In row A (`dark 8040 8800 8 8558 ...`): two bars with a brighter stretch between at y 8441-8464 and y
  8256-8279 in all or half the columns, a poly row under the cell's metal (`textmap.py 8927 8432 8969 8472 3`); 26 px at
  (8558, 8592-8617) in c2 alone, where the metal is dim over a poly plate: `px.py row 8610 8540 8580 3`: a body 6 px wide,
  130-151/104-119 in chip 2 and 133/130/67 in chip 1 (yellow, not poly's orange), as c3's at the same height (185-191 in
  red, the same width). Read as one metal; the cell is `cdp4`'s (view `g_c2.png`, 4.4x, which does not resolve it).
- The metals from the latch's output pad to the link (x 8722 + 390): end at y 8874, and at y 9156 in c4 and c7, as drawn.
  Lines b (dark 9320 9510), c (9495 9800) and h, and the pieces into row H (9870 10420; 10170 10400): only the pads' rings,
  the drawn ends, and bars to 22 px at the same place in two columns (`textmap.py 10577 9386 10616 9434 3` against `10186
  ...`: an edge beneath, the same picture).
- (The metal "x 8327" has its body at x 8327-8348 and is drawn there since review round 8: `M 8337,9150 y9442 w=22`.)
- The left logic's thin metals (`tl3_thin.py X-w/2-2 X+w/2+2 Y0 Y1 --thr 176 --min 12` and `eof_marm.py v X ... --w W`
  along each drawn length): x 8327 (y 9150-9442), 7880 (8385-9242, 9285-9462), 7835 (9150-9414, 8640-8876), 8291
  (8060-9178), 8335 (8200-9160 and 6055-6714), 7837 (8062-8582), 7316 (7995-8625), 7772 (9490-10146), 8163 (7815-8060),
  8161 (6716-7405), 9335 (5109-5710), 7942 (8300-8752), 8121 (8448-8664): a stretch of 15-21 px at each drawn end (the end
  pad's ring) and bars of 12-15 px; no arm. The one bar off an end, 21 + 15 px at (7837, 8407-8450): both edge lines on 40
  of 57 rows in both chips, 7 rows with neither in chip 2 (the pad (7836,8430), drawn). `eof_marm.py --all trace/cdp3.txt`
  (the metals 14 px wide or less): no hit; two segments of the staircase drawn 5-6 px off their body (geometry, left).

Not read in this run: the poly rows under the rails (R74); the horizontal poly tracks of channels B, D and G.

## Ports

West edge, x 7600 (all poly, all continue west beyond x 7540):

| Name | y | Direction | What |
|---|---|---|---|
| mac8 .. mac13 | 8907, 8950, 8994, 9037, 9080, 9123 | ? | one line into each row A cell |
| cur_eq_q_n | 8864 | out | the cursor match latch's output (active low), from the pad (7834,8862) |
| bus_eq_r15 | 9450 | in | gate 1 of the NAND beside row C |
| cdp3_cw_c7 .. cdp3_cw_c2 | 9581, 9624, 9668, 9711, 9754, 9797 | out | row C register outputs (true), each from a 26/16 load |
| rsel12_buf | 10057 | in | read row C onto N |
| rsel13_buf | 10317 | in | read row H onto N |
| cdp3_hw_c7 .. cdp3_hw_c0 | 10361, 10404, 10447, 10490, 10535, 10577, 10621, 10664 | out | row H register outputs (true), each from a 26/16 load |

East edge, x 10850 (poly):

| Name | y | What |
|---|---|---|
| rd_b0 .. rd_b7 | 10361, 10404, 10447, 10490, 10535, 10577, 10621, 10664 | bus N. c7's track ends at a metal contact at about 10855,10355 and c6's at about 10900,10400, each on a vertical metal line that comes down from the north with a diagonal jog at y 10250-10330 (seen at 0.85x); the other six run on east at least to x 10960 |
| wr_r14 | 8818 | in (believed): line into the row A cells; ends 43 px east of the edge on a contact to the vertical metal line x 10888 |
| wr_r12 | 9533 | in: write line of row C; ends 90 px east of the edge on a contact to the vertical metal line x 10935 |
| wr_r13 | 10711 | in: write line of row H; runs on east past x 10990 |

The vertical metal lines east of the region (x 10803, 10848, 10888, 10935, 10975, seen at
y 8780-8860, 9490-9575, 10670-10750) are not in this block: 10888 and 10935 end at the
contacts above, coming from the south; 10803 and 10848 run on north past y 8780.

Top edge (y 8450) and bottom edge (y 11200), per column (x for c5):

| Line | x | What |
|---|---|---|
| VSS rail | 9548-9596 | contacts at 9568,8437 and 9568,8500 (row A), 9570,11200 |
| cdp3_bl_cN | 9628-9648 | bit line. Top edge: c2..c7 (through channel B; through the row A cells drawn `?`, each with a contact at about y 8782 that is not drawn). (c1 is `db_b6`, one metal with `cdp2`'s x 8076; c0 is `db_b7`, which comes in by the pads of "Data bus bit 7".) Bottom edge: c0..c7, drawn `?` through row I (metal present all the way, profile) |
| cdp3_f_cN (N 2..7) | 9675-9692 | from the row A cell (via the link in channel B: the line begins at the link's pad, 2026-12-24); no contact in rows C-H; drawn `?` through row I to the bottom edge |
| VCC rail | 9765-9815 at the top, 9770-9815 at the bottom | |

Other ports:

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `rst_b` | poly | (7900, 8505-8525) | in | `eof`'s row from the pad (7878,8315): gate of the cursor match latch |
| `db_b7` | metal | (9291, 5070) | in | from `cdp1`'s pad of `db_b7` |
| `db_b6` | metal | (8066-8086, 7805) | in | c1's bit line onto `cdp2`'s bus line (its cell line ends at y 7821); drawn metal since 2026-12-21 |

## Ambiguities

- **Top of the x poly** (9607-9637 x 9291-9319 in c5, drawn `?B`). The hold strip comes
  out of block B's left edge as a pale strip (9622-9664 x 9296-9314) and ends under the
  top of the x poly, where the clean shot shows only a dark blob in the gap between the
  VSS rail and line e. Read as a buried contact (strip to x), as in `cdp1_reg`. The
  alternative, the strip passing under the poly as a transistor, leads nowhere: nothing
  is west of the poly but the VSS rail's field.
- **Joint between the west buffer's tie and R1** (9855-9868 x 9374-9390, drawn `?D`). The
  tie box's right outline and R1's left outline merge into one dark line there in both
  stripped shots. Without the joint R1 would be a pull-down with nothing on it and the
  load would have no pull-down. The read buffer below, same layout, shows its joint
  plainly (continuous tan at y 9453-9462).
- **Line f over block B.** In the metal shots line f looks slightly wider at 9673-9691 x
  9287-9312 (between the two edges of the strip under it), in all six cells. Read as no
  contact: the line is no wider than elsewhere, and the clean shot shows unbroken poly
  below. A contact there would put line f on the grounded poly.
- (Closed 2026-12-17: "Pad of the NAND's load" and "A gate driving a bit line". The box is the load's tie with
  line e passing over it, no contact; c1's line e is `db_b6` and the NAND's output is `cur_eq_n`.)
- Rail identity. The rails are labelled from structure (loads hang from "rail a", pull-
  downs end on "rail d") and from their x matching the VSS / VCC rails that `cdp1`
  followed to the VSS pad plane at y 4530. Not followed through cdp2 here.
- The gate lines' east ends were seen at 0.85x only (row E's poly visible to about
  x 10690; row F's not visible east of c7's gate).
- Neighbours: `cdp4` (below) tags the column whose VSS rail is at x 8405 as its s2, so its
  sK is column c(K) here; `cdp2` (above) uses the same numbering as cdp4.

- **A tab of row A's match line under the top end of c2's tap track**, (8548-8570, 8059-8106), as in
  `cdp4`'s slice s0 (its Ambiguity 12). Both metal shots show a bright centre about 12-15 px across in a
  dark ring at (8557,8068); c3's track end is plain. Neither stripped shot shows a pit there (clean shot
  200/174/135, flat), while the known contacts (8712,8757) and (8632,8178) do. Read as no contact by the
  tracer and the reviewer; a contact would short `mac13` to `g_eq_r14`. The tab is drawn, no contact.

## Not done

Nothing of this package's circuits is left. Around it:

- `cur_eq_q_n`'s row under the wide rail, x 7550-7592 (`busl`'s `?P`, AMB-046): the readings above speak for one
  poly; the mark is `busl`'s to remove.
- The gate lines' east ends of rows E and F, seen at 0.85x only (no connection depends on them).
- Re-read items that still name this file: R11 (34 contacts), R12 (2 `?` items), R66, R71, R73, R74 (the poly rows
  under the rails, and the tracks of channels B, D, G), R93 (`cdp3_reg`'s rail pieces at the row ends). R6 is done.
- Supply metal (R100): c1's VCC rail north of y 7825 is `cdp2`'s and `tc2`'s; whether the wide VCC metal x 7722-7776
  that feeds c0's rail is joined by drawn metal to the main VCC is `eof`'s piece to follow north of y 7855.

## Tools and method notes

- The clean shot here: poly salmon under metal and dark red textured in the open;
  diffusion flat tan under metal and mauve-pink in the open; field pink under metal and
  khaki in the open. In a gap between two metal lines only a strip a few px wide is
  "open", so poly shows there as a dark red bar and field as a green one with a dark
  centre (the "rings" at 9660,9333 and 9705,9333 are field).
- The median composite over the six cells (`composite.py`, name `cdp3_col`, frame of
  column c5) at 4x in the clean shot was the most useful single view. Above 4x nothing
  more is resolved.
- `tools/cdp3_px.py` (colour classes along a scan line) settled several things a view did
  not: that the strips at x 9782-9798 are two pieces, where the pull-downs cross the
  column, that the stair between R1 and R2 is field. Letters next to an edge are noise.
- `tools/cdp3_strips.py` cuts a long horizontal strip into pieces and stacks them: one
  picture follows a through line across the whole array.
- `findcell.py` must be run without `--orient` restrictions: row H is the row C cell
  mirrored top to bottom, which the first run's search (two orientations) missed.
- `tools/cdp3_prof.py --mode metal` needs `--thr 150`; with a lower threshold plain field
  counts as metal.

## Corrections (coordinator, from the handoffs of 2026-11-19, second batch)

- The channel G west pieces (`cdp3_hw_c7` .. `cdp3_hw_c0`, x 7600, y 10361 .. 10664) have their far
  ends (`busl`, piece `h8`): each runs across the left bus field to a diffusion row of the left array at
  x 4780, y 11338, 11815, 12291, 12768, 13247, 13725, 14202, 14894 (c7 northernmost).
- The top unit of the gate column x 7460-7800 (y 7585-7860) is drawn by `eof` (piece `g7700`):
  `tc2_r5589` = NOT(`lc1_w7170` AND (`rst_ck` OR `ck_out`)) in the names `eofw` joined it to.
- Two wires of `ck_out` enter the gate column from a corner pad with a contact (7446,8732) (`eofw`): a
  poly east at (7490, 8722-8745) and a metal south at (7458-7474, 8800). Not followed.
- **Trace corrected** (geometry only): column 0's VSS rail `M 7623,8450 y11200 w=46` began 106 px too far
  north. At y 8500 the ground at x 7612-7660 is bare in both metal shots (163/135/85, 139/113/74) and the
  rail is the metal x 7552-7600; at x 7623 the metal begins at y 8556-8560 (`tools/px.py row 8500 7540
  7660 8 metal,metal1`, `col 7623 8500 8590 8 metal,metal1`; seen independently by `eof`'s run 5 and by
  `eofw`'s tracer). Now `M 7623,8556 y11200 w=46`; `tools/sameconn.py`: connections identical. The rail
  north of there is the metal x 7552-7598, drawn by `eof` for y 7585-7860 and by nobody between.

## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- Ports, "`mac8` .. `mac13` | 8907 .. 9123 | ? | one line into each row A cell": the other end of
  each is traced (`busl`, piece `d6`): a row-end pad just west of x 7600 (x 7336-7553), a track down the
  left bus field, and `bc1`'s row D data line of the same order (c2 to `mac13`). So line g is what
  `cdp4`'s 6-bit latch row D latches on `cdp4_ld6`; believed an output of the row A cell, not "a line in
  from the west".
- `bus_eq_r15` ("in", gate 1 of the NAND beside row C): its row y 9450 ends west on a pad (7554,9450)
  whose metal track runs south on x 7555 to a contact (7555,11118) on a diffusion pad; the diffusion
  runs east under column 0's VSS rail at y 11092-11127 (`busl`, piece `kb`; not drawn in `cdp3`). That
  diffusion is the net's only possible driver drawn so far.
- The metal south of `eofw`'s corner pad (7446,8732) does not enter the gate column: it is `ck_out`'s
  branch down the left bus field (`busl`, piece `sr`). The pad's poly on east is still open.

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- Row H's write line ("runs on east past x 10990 ... without a contact") ends on a pad with a metal contact at (11243,10705) on the write strobe of R13 (`regs` run 1, firm): **row H is R13**. The line into row A's six large cells is R14's write strobe (firm), and row C's write line is R12's (marked: one `?M` on the way).
- The gate column x 7460-7800 ("about six units with loads"): below `eof`'s `g7700` there are four inverters at a pitch of 130 (U1 y 7940-8060, U2, U3, U4); U2-U4 are drawn by `eof` (run 12, piece `d3982`: three inverters in series, `tl3_w3982` = NOT NOT NOT `lc1_w7928`); U1 is not drawn.
- `bus_eq_r15` comes from a diffusion band at (7600, 11092-11127) under column 0's VSS rail (`busl` run 6), undrawn here.
- `rsel12_buf` and `rsel13_buf` enter from the west on pads (6730,10055) and (6730,10317), each with a track from the south (`regs` run 3); believed the read selects of R12 and R13 (two open joins through the left bus field): rows E and F are then the read gates of R12 and R13.

## Review

### Row A (run of 2026-11-19)

Round 1 (full review, 2026-11-19 22:51 -0600; a fresh Fable reviewer, images in `cache/scratch/cdp3/review-1/`;
commit before the round e1b2cc7). Piece: row A, x 8280-10800, y 8030-8840, and the thin metal x 8336 to
y 9160. Told to suspect: the west end (box, poly, pad, the metal's start and run), the latch gates' poly
being `wr_r14`, the joins at y 8765-8795, line f's and the bit line's lack of contacts, c2's hand-drawn
part and its tab, c2's copy, the east end, anything left out. Checked at 4x or more in up to four shots
with profiles and text maps: the west end (pad contact with ring and bright centre in both chips, no metal
north of the pad, the metal continuous to (8336,9430), the crossing at y 9090 a poly-row edge); the copies
(c3..c7 at most 4 % bad blocks in three shots, c2's all in the hand-drawn part and the west rail edge);
c2's leg on field, load, head box, VCC contact; the metals' top ends and joins; the east end's lands and
contacts; the extraction (91 transistors, equations as claimed).

- Finding 1, **geometry only**: `wr_r14`'s poly (an older line, `P 8528,8818 x10850`) is not straight:
  under every bit line and line f metal there is field at y 8812-8830; the band is joined through each
  latch cell's loop. Confirmed (`tools/px.py row 8820 8826 8930 8 acid1b,acid`: pink 201/117/115 at
  x 8850-8866 and 8898-8906; view `strobe.png`). Redrawn as six segments, with the dead-end stub under c2's
  VSS rail.
- Finding 2, **geometry only**: the tab joined the pocket by a 2 px overlap. Lengthened to y 8106.
- Finding 3, **geometry only**: the six older `?M` bit-line pieces (y 8450-8795) doubled the firm metals.
  Removed.
- Ambiguity recorded: the tab under c2's tap track (no contact read by both).
- Not checked by the reviewer: c4..c7 individually above 1x (composite and `cellcheck.py` only); the
  masters' internals (reviewed in `cdp4`).

`tools/t.sh cdp3 sameconn.py e1b2cc7`: connections identical.
`.venv/bin/python tools/sameconn.py e1b2cc7`: connections identical.

Round 1: no findings that change a connection.

### West logic and the bit lines (run of 2026-11-20)

Round 2 (full review of the west-logic piece; fresh Fable 5.2 reviewer; 2026-11-20 13:46 -0600; commit 2eb4695; images
`cache/scratch/cdp3/review-2/`). Told to suspect the metal at every pad's ring, the inverter copy's fit,
contacts at the crossings, a pad on the x 7880 metal, anything left out. Checked at 4-6x in two or more
shots with `tl5_tracks.py` and `px.py`: the U1 copy (rail contact, gate row, node, the closed west box,
strip, tail, tie, VCC box); the pads (7838,8062), (7836,8430) (metal through, rings both sides),
(7838,8582) (metal ends), (7313,7995), (7313,8625), (7400,8778); the metal x 7837 over the rows at
y 8305-8330 and 8500-8522; the gate row under the metals x 7355 and x 7400; the row y 8615-8635 under
`tc2_r5718`'s metal (8 px of field from that metal's pad poly); the column under the metal y 8700-8715;
the metal x 7880 as one metal from y 9150 to the pad (7878,8385), bare ground y 8327-8382 to the next
pad. Not checked: the staircase metal west of x 7330; the polys beyond the ports.

Findings, geometry only: the load plate's lower-left corner steps in to x 7700 below y 8050 (over field;
left as drawn).

The same reviewer read the five undecided boundaries of the cluster beside row A independently (Not
done): all five as one diffusion each, against three controls in the same gap, and noted that the row
y 8502-8525 may be broken under the rail at x 7984-8005.

Round 2: no findings that change a connection.

Round 3 (full review of the six bit-line joins; fresh Fable 5.2 reviewer; 2026-11-20 13:46 -0600; commit c411e90; images
`cache/scratch/cdp3/review-3/`). Checked: all six lines continuous y 7480-8110 (no stretch without metal
over 21 px; every stretch of 15 px or more on 4x views of both metal shots, c2 and c5 at 6x in three
shots); the same track at both ends, no jog; no other metal joins or crosses; whole-die extraction 0
errors; `sameconn.py 2eb4695`: every difference carries `db_b5..7` or `db_b0..5`. Remarks, notes
only: `cdp2`'s cell already draws the metal to y 7821 with the contact at y 7789 (the notes said y 7556
and "taps not drawn"; corrected); c7's metal centre is x 10414-10416 (drawn 10419, overlapping).

Round 3: no findings.

Round 4 (full review of piece `ckb`; fresh Fable 5.2 reviewer; 2026-11-20 14:02 -0600; commit 8bfbad7; images
`cache/scratch/cdp3/review-4/`). Told to suspect the staircase line as a whole (nine corners, the wrong
neighbour, the corner at (6843,8541), the meeting with `lc2`'s metal), the neck and buried contact of
the output, diffusion round the gate poly's ends, the strip between the two metals, the load's tie.
Checked: all nine corners at 4x in both metal shots (one metal round each, nothing beyond, bare ground
to the neighbour); all ten pieces by `tl5_tracks.py` (bars of 15 px or less, no hole), three at 4.6-6x;
the poly across the whole diffusion with its east cap past the edge; the rail contact; no contact on
the node; the strip x 7655-7672 absent from three shots (the gap is diffusion there); the load, tail,
tie, VCC box and contact; the output row continuous to the pad; extraction and `sameconn.py`. Could not
check: diffusion under the rail's edge line at x 7547; the buried contacts' insides; `lc2`'s metal west
of x 6450 beyond the metal test.

Findings, geometry only:

1. The diffusion runs on west of the rail to x 7494 (an outlined box x 7494-7546, y 8658-8716, and the
   band south of the poly; chip-2 stripped red minus green 18-21 there against -3 to -16 on field): the
   pull-down is about 260 wide, not 210. Confirmed (`px.py row 8690 7476 7544 8 acid`); fixed.

`tools/t.sh cdp3 sameconn.py 8bfbad7`: connections identical. `.venv/bin/python tools/sameconn.py 8bfbad7`:
connections identical.

Round 4: no findings that change a connection.

### `cur_eq_q_n`'s metal north of its pad (run of 2026-11-21)

Round 5 (full review, 2026-11-21 18:46 -0600; a fresh Fable reviewer, images in `cache/scratch/cdp3/review-5/`, 5;
commit before the round a4ababb). Piece: the metal x 7835 from the stub at y 8800 to its end pad (7834,8647)
and the pad's poly row east to x 7905. Told to suspect: whether the metal from the south is separate from
the pad (7838,8582) of `cdp3_w8063` 65 px further north; whether the pad (7834,8647) is a real contact with
the metal on it; the crossing of the row y 8675-8697; the row east (one poly, a contact under the metal
x 7874-7886, anything else leaving the pad); the south pad.

It checked: bare ground at y 8606-8622 across the whole width x 7814-7860 in both metal shots (chip 2
155-170/140/88), khaki in the clean shot and red minus green about 0 in the chip-2 stripped shot (two metals
end to end, no off-centre link; 6x); the pad (ring with bright centre, dimmer in chip 1 than the north pad's;
a hole in the clean shot like that of (7838,8582); the dark stretch on the arrival side 12-14 px against a
14-16 px ring on the north); the metal continuous from y 8668 to y 8841 with no side arm, landing on the
south pad; the crossing (metal bright between two 4-6 px edge bars, no widening, no hole, no pits); the row
(one poly from the pad to x 7918, no ring, hole or widening under the metal x 7874-7886, field north and
south of it at the port); nothing else leaving the pad (field north; a field stripe x 7812-7816 against
`cdp3_w8063`'s poly strip on the west; field y 8662-8674 on the south); the extraction (the new pieces on
`cur_eq_q_n`'s net, apart from `cdp3_w8063` and c1's bit line).

No finding that changes a connection. Geometry only, fixed: the pad's south edge is at y ~8658 (drawn to
y 8664; now y 8660).

`tools/t.sh cdp3 sameconn.py a4ababb`: connections identical.
`.venv/bin/python tools/sameconn.py a4ababb`: connections identical.

Not checked by it: how the row meets the box (7935,8648) (out of scope: AMB-047).

Round 5: no findings that change a connection.

### The cursor match latch, data bus bit 7 and `cdp2`'s slice s3 (run of 2026-12-17)

Round 6 (full review, 2026-12-17 09:58 -0600; a fresh Fable reviewer, images in `cache/scratch/cdp3/review-6/`, about 35;
commit before the round 6cbb2524). Pieces: 1 the latch (11 transistors); 2 the NAND's tie box and the metal x 8076;
3 the route of `db_b7`; 4 `rax_o4` in `trace/cdp2.txt`; 5 the row y 8864 from x 7592 to its pad. Told to suspect:
the boxes (7941,8474), (7942,8649), (8092,9233) (contact or not); the diffusion across the gaps x 7960-7985 and
x 8046-8058; the row y 8505-8525 as two polys; the three load ties; the metal x 8066-8086 over the ties; the
crossings of x 8161-8165 and x 9335; three pads of piece 3; the free piece's ends, the boxes under the metal x 8900
and its jog; the dark patch at x 7592-7610.

It checked, at 4x or more in two to five shots with profiles and the metal tests, and found correct: both boxes and the
NAND's tie without a hole, with holes in the end pads in both chip-1 stripped shots; the gaps joined where drawn and
field between (clean shot); the two polys; the ties of L2 and L3, the gates and the supply contacts; the metal x 8076
as one piece with no contact; every pad of piece 3 with ring and hole, no metal running on past one, the crossings
passing over; bare ground at both ends of `cdp2`'s free piece, the jog continuous, no contact under x 8900; both edges
of the row y 8864 unbroken through x 7580-7640 in both metal shots and chip 2's stripped shot; the extraction.

Weaker: L1's tie (8110,8400) lies under residue in the clean shot (it rests on the other shots and the build); over
the tie boxes the metal x 8076 shows both edge lines mainly in chip 2 (NAND box, chip 1: 15 of 51 rows). Not opened by
it: `tl4`'s latch, the inside of the row H cell.

No finding that changes a connection. Comments only, fixed: two stale remarks in `trace/cdp3.txt` ("not followed" at
the metal x 7835, "port at x 7790"), and three more of the same kind found with them.

`tools/t.sh cdp3 sameconn.py 6cbb2524`: connections identical.
`.venv/bin/python tools/sameconn.py 6cbb2524`: connections identical.

Round 6: no findings that change a connection.

### Bit line c1 onto `cdp2`'s `db_b6` metal (run of 2026-12-21)

Round 7 (full review, 2026-12-21 02:01 +0000; a fresh Fable 5.2 reviewer, images in `cache/scratch/cdp3/review-7/`, 2;
commit reviewed 0543a89c, the commit before the piece c7c5f9ad). Piece: the join at (8076, 7805-7825), region 8040-8110 x
7780-7860. Told to suspect: two metals end to end on one track (trap 33) at the bars y 7810-7817 and 7829-7838; the line
not leaving the pad's south side (traps 16, 30); the extraction and the open ends. Checked: `tools/tl5_tracks.py v 8076
7760 7880` (no stretch without metal in both chips over 10 px); `tools/px.py row` at y 7807, 7813, 7833 (full metal between
ring and land edge in both chips; on the bar rows the metal's two edge lines stay at x 8064 and 8086 and the bar runs on
past the metal both ways); the pad has no arm east or west (`tools/textmap.py`, row 7790) and its south ring is 8 px like
its north ring; `tools/follow.py --gap 10` from the pad south to y 7878 and from y 7823 north through the pad; nearest
other metal x 8018-8031 with bare ground at x 8044-8058 in both chips; no contact hole in y 7805-7860; `tools/opendiff.py`
none; c2 and c3 the same bars at the same y; full extraction 0 errors, 0 warnings; `tools/openports.py --prefix cdp3` 12
joined, 0 far; `tools/unsure.py --names` for `db_b6` and c1's line 0; a view at 5.5x in four shots and an overlay of both files.

- Finding (comment only, confirmed by the tracer's own `px.py col 8076`: dark at y 7793-7802, bright at 7805-7808, dark at
  7811-7814 with the clean shot 92/62/51): the notes called the bar y 7810-7817 the pad's south ring; the ring is the bar
  y 7797-7805 and y 7810-7817 is the south edge of the contact's land. Neither is a break. Does not change a connection;
  the paragraph "c1's line e is `db_b6`" is corrected. The trace file is unchanged since the reviewed commit:
  `tools/t.sh cdp3 sameconn.py 0543a89c` ends `connections identical`, and `.venv/bin/python tools/sameconn.py 0543a89c`
  ends `connections identical`.
- What the piece itself changes, against the commit before it (`.venv/bin/python tools/sameconn.py c7c5f9ad`: 31 lines, all
  of them c1's bit line and `db_b6` becoming one drawn net, 2518 to 2517 nets): intended, and checked by the reviewer.
- Not checked: `cdp2`'s own line north of the pad (y 7551-7770; centre-line dark stretches of 16-20 px, e.g. y 7648-7668,
  where the body is narrow and lies west at x 8068-8078, protected cream in the clean shot: read as metal at one look, not
  reviewed), and `cdp2`'s cell geometry round the land.

Round 7 (at 0543a89c): no findings that change a connection.

### Re-read item R6 (run of 2026-12-24)

Round 8 (full review of the batch of four re-read pieces `f`, `vccw`, `rails`, `lines`; a fresh Fable 5.2 reviewer;
2026-12-24 17:30 -0600; images in `cache/scratch/cdp3/review-8/`; commit reviewed 5f7da5d9). Told to suspect: the stubs' ends and
a contact or arm on them in row A; thin dim metal in the 290 px gap; line f through its pad at y 8862 in the other four
columns (trap 33); the crossing of `db_b7`'s poly row and the contacts beside it; the two steps of c0's rail; arms on
the rail between y 8850 and 10125; c1's step; line g of c2 at y 8592-8617 and its bars at y 8441-8464; the bit lines' long
dark stretches; line b of c7; undrawn metal. Checked at 4.5x in four shots and by `px.py`, `rdp2_r6.py`,
`eof_edgepair.py`, clean-shot column scans, `busl_mdrawn.py` at 42 heights.

- **Finding 1 (changes a connection; confirmed).** Line f is two metals in c2, c3, c5 and c6 too: the stub ends at y
  8829-8832, bare ground y 8835-8842, then the pad's ring. Tracer's check: the `px.py` columns and row quoted under piece
  `f` above (open green in the clean shot across the line's width, against unbroken pink on the control x 8722). Fixed:
  the four lines split (to y 8828; from y 8846), four more stubs named. `tools/t.sh cdp3 sameconn.py 5f7da5d9` and
  `.venv/bin/python tools/sameconn.py 5f7da5d9`: the four new names and nothing else.
- Finding 2 (geometry only; confirmed by `px.py col 7690 10150 10260 10`: metal's yellow at y 10180-10230 in both chips,
  the clean shot salmon without a hole): c0's rail keeps its west edge at x 7684-7687 down to y 10236, over `db_b7`'s
  poly column. `M 7687,8845:7729,10150` now ends at y 10236.
- Finding 3 (geometry only; confirmed by `cdp3_mrow.py h 7650 7850 8862 8868`): the wide metal keeps x 7687-7770 to
  about y 8872. Added `M 7684,8845:7773,8872`.
- Finding 4 (geometry only; confirmed by `px.py row 9300 8300 8360 4`: body x 8330-8344 between lines at 8326 and
  8348): c1's step begins at y 9745 (was 9755); the thin metal "x 8327" is drawn at `M 8337,9150 y9442 w=22` (was
  8327, w=26).
- Found correct: c4's and c7's stub ends without a hole, the bare ground, the lower pieces without an arm; all six
  stubs free at y 8052 and without a hole along them; x 9503 / 10674 unbroken to y 9156; c0's rail y 8875-10125 without
  contact or arm; both new rails' joins to row H and to `eof`'s piece; every VSS and VCC rail; the bit lines in row C
  (c2, c5); line b of c7; line g's bars at y 8441-8464.
- Not checked by the reviewer: line g of c2 at y 8592-8617 beyond a six-column mosaic; lines c and h and the left
  logic's metals beyond dark and flank scans; the bit lines at row H's top (y 10700-10750: the edge-pair test fails on
  25 of 51 rows there; the tracer's reading is a contact ring, view `r6/blH_c2.png`); the metal x 7316.

Round 8 (at 5f7da5d9): one finding that changes a connection, fixed; three geometry-only findings, fixed.

Round 9 (fix check of round 8's four fixes; a fresh Fable 5.2 reviewer; 2026-12-24 17:34 -0600; images in
`cache/scratch/cdp3/review-9/`, 8; commit reviewed fadff3df). Checked: line f's split in c2, c3, c5, c6 by text maps and
mosaics at 3.8x in both metal shots and the clean shot (stub bright to y 8827, its end edge y 8830-8833, bare ground
across the full 50 px at y 8836-8839 in both chips, the clean shot open green y 8836-8842, the pad's edge from y 8845;
the control x 8722 bright and protected onto its pad; no ring, widening or hole at the stub's end); c0's rail edge (the
bright stripe x 7686-7695 to y 10233, bare ground y 10242-10254 before the pad of (7672,10265); the contacts (7755,10135)
and (7672,10265) off the metal); the wide metal over the poly row (x 7684-7771 at y 8854-8870, no hole, ground at x
7780-7810 before the pad (7834,8862)); c1's step (edge line y 9746-9752) and the thin metal's body x 8328-8346 with its
contact (8335,9428) on it and the metals x 8291 and x 8378 clear. `tools/t.sh cdp3 sameconn.py 5f7da5d9` and
`.venv/bin/python tools/sameconn.py 5f7da5d9`: the four new names and nothing else. Nothing found.

Round 9 (at fadff3df): no findings.

## Corrections (coordinator, from the handoffs of 2026-11-20)

- "Row I (y 11050-11200+) ... not traced" and Not done: it is the top of `cdp4`'s comparator row (the bus lines against R15), traced in `cdp4` run 3; lines e and f pass through it with no contact. The uncertain metal pieces of the bit lines and line f at y 11048-11200 were removed from `trace/cdp3.txt` (`cdp4` draws the same metals firm; `tools/sameconn.py`: connections identical).
- `bus_eq_r15` ("in"): its driver is `cdp4`'s comparator: `bus_eq_r15` = NOR of the eight "not equal" nodes `cdp4_xr_s#_ne`.
- Ambiguities, "A gate driving a bit line" (reading (a), the `?B` at 8081-8105 x 9221-9254): the NAND's output is extracted on `db_b6`, which is now known to run on south as `cdp4`'s in track of slice 1, the data line of R15's latch, and both NAND inputs are the two comparators' match lines. A gate output on a register's data line adds to the doubt on reading (a); the box is to be read again (the master list's row `cdp3` (continue)).

## Corrections (coordinator, from the handoffs of 2026-11-20, second batch)

- The gates of rows E and F ("drivers not known"): they are `rsel12_buf` and `rsel13_buf`, the read selects of R12 and R13 (`busl` run 8, pieces `r12`, `r13`: one thin metal each up the left bus field from `regs`' ports, no uncertain item). So R12 is read through row E (row C onto bus N) and R13 through row F (row H onto bus N). Seen in the extraction: in columns c0 and c1 the transistor gated by `rsel12_buf` lies between `vss` and `rd_b(7-#)` (t1523, t1977), in c2-c7 between `cdp3_cq_c#` and `rd_b(7-#)`: the two bits R12 does not have read as a fixed level. The two gate labels are renamed at the next refresh.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- "`db_b7` only passes: metal at x 7835 from channel B (contact on the y 8864 poly from the west edge ...) down to a contact (7833,9165)", and the two table rows for `db_b7`: the poly y 8864 and its contact pad (7835,8862) are there, but the pad's metal goes **north**, to a pad at about (7834,8645); there is no metal at x 7835 between y 8880 and about y 9160 (`busl` run 11 and its reviewer; the coordinator's view of both metal shots, `cache/scratch/refresh/h_k_a.png`). So `db_b7`'s metal starts at its contact (7833,9165), and the row y 8864 is another net, `cur_eq_q_n` (through the uncertain stretch under the rail: AMB-046). `trace/cdp3.txt` is corrected (2026-11-20): the metal starts at y 9150; the `?P` is lengthened 8 px west to meet `busl`'s row; a 76 px stub of the pad's metal north is drawn. `tools/sameconn.py HEAD`: connections identical (no transistor is on either net there).
- The proposed register entry for the cluster beside row A is AMB-047.

## Corrections (coordinator, from the handoffs of `cdp2`, 2026-11-20)

- Not done (the cluster beside row A): its "line from the north" onto the pad (7878,8315) is `rst_b`, a through line whose source is west of the pad (7335,6845) (a metal along y 6848, follower to (6142,6847)); it is not the output of `cdp2`'s inverter.
- The cluster's two "contacts" under the metal x 7927-7957, at (7937,8474) and (7935,8648), are very probably buried-contact boxes with the metal passing over (re-read item R51; trap 27's addition of 2026-11-21): that would remove the contradiction recorded here. Nothing of the cluster is drawn.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- Ports table, `rd_b0 .. rd_b7` ("c7's track ends at a metal contact at about 10855,10355 and c6's at
  about 10900,10400, each on a vertical metal line that comes down from the north ..."): the eight rows end on
  pads (10894,10360), (10938,10404), (10982,10446), (11025,10490), (11068,10534), (11112,10577),
  (11156,10621), (11199,10664), each the top end of a track that runs south; no metal comes from the north
  (the diagonals there are `regs`' and `wrs`' write strobes). `rd_b(7-#)` and `cdp4_n_s#` are one net per
  column (aliases in `trace/regs.txt` and `trace/cdp4.txt`), and `d#_out_n` = NOT `rd_b#` (`cdp4` runs
  4-11, `regs` run 6).

## Corrections (coordinator, from the handoffs of `busl` runs 17-18, 2026-11-24)

- Channel D's tracks `cdp3_cw_c7` .. `c2` ("from the west edge"): west of x 7600 each runs on straight as a poly
  row to `lc3`'s port at x 6450 (`cdp3_cw_c7` .. `cdp3_cw_c2`), and by `lc3`, `busl` (piece `e6`), `bl0` and `eof`
  to the left array's rows s8-s13, onto the selector's upper pass transistor (gate `eof_ga`) (`busl` run 18,
  piece `w6`; firm). `cdp3` has no ports line for them at x 7600.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- The cluster beside row A (AMB-047, R51): one of its inputs is now a named port, `rst_b` P (7900, 8507-8523)
  (`eof` runs 120-121: `cdp2_w6845` (old name) is `rst_b`, drawn from `cdp2`'s pad (7878,8315)). East of the port the row
  crosses tan areas at x about 7925-7975 and 7985-8045 and ends at x about 8045 (seen on
  `cache/scratch/eof/r121_b4.png`, not read).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "`busl`'s `?P` (AMB-046)" (lines 270, 554): firm since `busl` run 20 (2026-12-19).
