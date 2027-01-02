# Signal names

Every named net in the trace is listed here, by name or by pattern. `tools/build.py`
checks this: a net name that no row of these tables covers is reported as
"not in notes/signals.md" in the build output and in `out/report.txt`.

In a pattern, `#` stands for a number and `*` for any run of letters, digits and
underscores. The first column of every table is read by the build, so keep each pattern
in backticks in the first column.

## Rules

1. **A signal is named for what it is** as soon as tracing shows what it is: pin names
   as on the datasheet (`e`, `rw`, `ma5`), register numbers (`r1_b3_q`, `wr_r6`), counter
   bits (`hc0`, `rc3_q`), results (`h_eq_r0`).
2. **A signal that is not identified is named for where it is**: a block prefix and a
   local name (`cdp3_h_c5_q`, `rcs_e4`). The table says what is known about it. When it
   is identified it is renamed everywhere with `tools/rename.py` (trace files, notes,
   floor plan) and its old name goes into "Former names" at the end of this file.
3. Suffixes: `_n` inverse (active low), `_q` output of a latch or register bit, `_b#` bit
   number (bit 0 = least significant), `_s#` slice number where the bit order is not
   established, `_dly` a delayed copy, `_buf` a buffered copy.
4. **`_u` marks an open join**: a piece of wire believed to be the same net as the name
   without the suffix, whose connection has not been drawn (`tc1_x1_u`). Every
   `_u` name is a task; the build lists them.
5. Rows and slices are places and keep their numbers in the notes ("row r18", "slice
   s3"); the tables below say which bit each one is.

## Where the bits are

Counters (mid-right array, rows r0-r18 from the top, `notes/blocks/mra.md`):

| Rows | Counter | Bit of row |
|---|---|---|
| r18 ... r11 | horizontal character counter, `hc0` ... `hc7` | r18 = bit 0 (carry enters there), r11 = bit 7 |
| r10 ... r4 | character row counter, `rc0` ... `rc6` | r10 = bit 0, r4 = bit 6 |
| r3 ... r0 | horizontal sync width counter, `hsw0` ... `hsw3` (4 bits, on the character clock; compared bit for bit with R3's nibble in the upper right datapath) | r3 = bit 0, r0 = bit 3 |

Counters in the left array's upper rows (rows u0-u8 from the top, `notes/blocks/ur.md`; the
same bit cell as the mid-right array's):

| Rows | Counter | Bit of row |
|---|---|---|
| u8 ... u4 | scan line counter, `sl0` ... `sl4` (5 bits; stepped by `lc_step`; compared bit for bit with R5) | u8 = bit 0 (the carry enters there from the left column), u4 = bit 4 |
| u3 ... u0 | 4-bit counter, `c4l0` ... `c4l3` (compared with R3 bits 4-7 in `amr`: believed the vertical sync width counter; same clocks as the scan line counter) | u3 = bit 0, u0 = bit 3 |

Right datapath, lower array (R0, R1, R2 and their comparators): slice s1 = bit 0, s2 =
bit 1, ... s7 = bit 6, **s0 = bit 7** (from the counter lines: `hc0` arrives at s1, `hc7`
at s0). Upper array (R4, R6, R7, R5 and their comparators): the slices that the notes of
`rdp2` call sm1, s0, s1, ... s5 (left to right) are **bits 0 to 6** (from the scan line
counter's lines at R5's comparator, `notes/blocks/rdp1.md`). R3's four slices (t0-t3 in
the first notes) are bits 0-3 of that nibble.

Central datapath (registers identified by their write strobes, `notes/blocks/wrs.md`):

| Rows | Register | Slices |
|---|---|---|
| `cdp1` row A | R8 (6 bits) | columns c2-c7 (cells a0-a5). Bit order from the data bus (`notes/blocks/bust.md`): slices 5, 4, 1, 0, 3, 2 are bits 0, 1, 4, 5, 6, 7 (`r8_b#_*`); bits 0 and 1 are the two whose AND is `ras_shift` |
| `cdp1` row C, comparator row B | R9 (5 bits) | slices 1-5 = columns c3-c7; slice k = bit 5 - k, from the data bus (`r9_b#_*`) |
| `cdp2` row A | R11 (5 bits) | s3-s7 = bits 4-0 (`r11_b#_*`): each cell loads on `wr_r11` from that bit's data bus line (firm; named by the refresh of 2026-12-19) |
| `cdp2` row C, comparator rows B | R10 (7 bits) | s1-s7; s3-s7 compared, s7 = bit 0 ... s3 = bit 4 (from the `rax_o#` lines); s1, s2 the two mode bits (bits 6 and 5). `r10_b#_*`: each cell loads on `wr_r10` from that bit's data bus line (firm; named by the refresh of 2026-12-19) |

## Supplies, pins and pad circuits

| Name | What it is |
|---|---|
| `vcc`, `vss` | supplies |
| `clk`, `e`, `rw`, `rs`, `cs`, `res`, `lpstb` | the pin itself (pad node) |
| `cs_p`, `e_p`, `rs_p`, `rw_p` | the pin's node behind its protection strip, at the input of its buffer |
| `clk_n`, `clk_b` | NOT CLK and CLK buffered (input row; `clk_b` feeds the phase generator) |
| `e_n`, `e_b` | NOT E and E buffered. `e_b` is the E that the bus control logic uses |
| `rw_a`, `rw_b`, `rw_c`, `rw_d`, `rs_a`, `rs_b`, `rs_c`, `rs_d`, `cs_a`, `cs_b`, `cs_c`, `cs_d` | the four inverters of each input chain: `_a` and `_c` inverted, `_b` and `_d` true. The core uses `_d` |
| `res_n`, `res_b` | NOT RES and RES buffered. `res_b` runs down the top-left logic to line 3 of the poly bus at x 5100-5290. `res_b` and `lpstb_b` go on south in `tl5`'s poly bus to pads (5190,6845), (5237,6803) and are the two inputs of `lc1`'s NOR: `rst` = NOR(`lpstb_b`, `res_b`), the reset (`notes/blocks/eof.md`, piece `x1`) |
| `lpstb_n`, `lpstb_b` | the same for LPSTB; `lpstb_b` ends on line 4 of that bus |
| `rst`, `rst_n`, `rst_a`, `rst_b`, `rst_c` | `rst` = NOR(`lpstb_b`, `res_b`): high while the RES and LPSTB pins are both low (traced, firm: `lc1`'s gate 3, its inputs joined by `eof` run 2). `rst_n` = NOT `rst` (gate 4); `rst_a`, `rst_b`, `rst_c` = NOT `rst_n` (gates 5-7), three buffered copies in `rst`'s sense. `rst_a` clears `tl4`'s and `tl5`'s latches (four) and `tl4`'s pair; `rst_c` clears latches B, C and D of `lc2` (D is the `lc_step` latch, so `lc_step` is high during it), and since `eof` run 99 (2026-12-05; firm for the wires) it is also the clear of the HSYNC latch (the top line of `cdp2`'s channel 2), the pass-gate line of the 4-bit counter `c4l` with the clear of `tl5`'s latch c and the input of `tcw_o3550`, gate Y of the latches of `tr1`'s row, and (`eof` run 108) the clear of `bc2`'s latch unit b: each of those wires had a name of its own until the refresh of 2026-12-10 merged the five into this one (Former names). **`rst` itself also runs from gate 3's poly row y 7388 east to an end pad (7076,7388) and down the whole left bus field to the bottom-centre logic** (`busl`, pieces `xn` and `x69`, 2026-11-21; the track `busl` called x6906): there it is the gate of the pull-down that clears the light pen flag, `bl0_w17610` = NOT(`bl0_w17440` OR `rst` OR (`bl0_w17337` AND `bl0_w17687`)) (firm). **Believed**: the chip's reset; the datasheet's wording on LPSTB during reset is not re-read. Named 2026-11-19 (`lc1_w7304` etc.: Former names). **line X (the first through line of the left-centre strips) is also `rst_a`** (`eof`'s piece `isrc5`, 2026-11-19; firm, no uncertain item): from its pad (5147,6803) a second poly runs south-east through `lc1`'s diagonal bundle and the crossing field to `lc2`'s first through line (x 6299 at the strip's south edge) and so to the bottom of the chip, where `rst_a_n` is made: read as NOT `rst_a` until `bd1` run 5 (2026-11-28) found it NOR(`rst_a`, `h_eq_r0_q_n`) (marked), so `rst_ck`, `rst_rc`, `rst_lat` = NOT `rst_a_n` are **not** copies of `rst`, whatever their names say (their rows say what they are; R59). A fourth copy in `rst`'s sense is `rst_ma` = NOT `rst_n` (`bl0`'s gate group), which forces the fourteen MA outputs (its own row). The extraction shows the net as `rst_a` (an alias (dropped at the rename) in `trace/eof.txt`) |
| `lpstb_nres` | **high while LPSTB is high and RES is low, and only then**: `lpstb_nres` = NOR(`bl0_lpstb_n`, `res_b`), the output of the NOR in the gate group that both buffered pins reach between the left bus field and the bottom-left logic (`notes/blocks/bl0.md`, piece `pin`, 2026-11-20; x 5895-6242, y 15571-15779). The condition in which `rst` is not given although RES is low. **Its one load** (piece `g1`): by a poly row y 15676, a track x 4867 and a poly row y 14436 across the left array it is one input of the NOR `bl0_w14308` in the address counter's left column, whose inverse is the carry into row s7: while it is high the counter's upper seven rows count on every step. Believed, not traced: the 6845 family's test mode |
| `bl0_lpstb_n` | NOT `lpstb_b`: the inverter above that NOR (`notes/blocks/bl0.md`); an L-shaped poly from its output's buried contact (5971,15538) to the NOR's upper gate band, no other load |
| `bl0_w#` | a wire of the gate group between the left bus field and the bottom-left logic (`notes/blocks/bl0.md`), by the y of its row: the line that passes north of the group at y 15088 (a metal y 15080-15100 between pads (5755,15088) and (6320,15088), each the end of a poly row; a track x 4909 from the north reaches the west row's end) **is `rst_n`** (`busl` run 9, 2026-11-20, drawn from `lc3`'s poly at (5475,10400) to the pad (4909,15087) and the row, no uncertain item; the block's own name for it is under Former names), `rst_ma` = NOT `rst_n` (a wide inverter on the same ground rail as the two gates of `lpstb_nres`; output on a poly row y 15412 west, a track x 4909 south and a poly row y 16086 west across the left array to a pad (2700,15999) on the thin metal between the left column's rails, run 7; **that metal is the MA cells' force line**: one net with the tabs that `mal` called frc_m0..frc_m9 and with `tl1_w5978`, the clear of the top-left latch that gates R5's match, drawn by `tl1` runs 6 and 7, 2026-11-29); `bl0_w14308` = NOT(`larr_l0_g0` OR `lpstb_nres`), a NOR under the vss rail of the address counter's left column at the gap between rows s6 and s7 (x 2517-2836, y 14209-14460): by a pad (2459,14307) and a metal x 2459 it gates the transistor that pulls `larr_l0_g1` to `vss` (second pad) and the inverter that makes `larr_cin_s7` (third pad, (2459,14700)); `bl0_w17085` = NOT(`lpstb_b` AND `res_b`), the gate both pin lines end on (two pull-downs in series under a rail x 7292-7342 in the bottom-centre logic, y 16941-17108), and `bl0_w17210` = NOT `bl0_w17085` = `lpstb_b` AND `res_b`, the inverter below it: the light pen strobe passed only while RES is high; it leaves on a metal x 7178-7198 south, which ends on its second pad: two loads, the third and the fourth unit under the same rail; `bl0_w17337` = NOT `bl0_w17210`, the third unit (y 17247-17356; run 3), on a thin metal x 7137-7152 that runs south from a pad (7144,17340) to a pad (7143,17647) and band C of the fifth unit; `bl0_w17440` = NOT(`bl0_w17210` OR `bl0_w17610`) and `bl0_w17610` = NOT(`bl0_w17440` OR `rst` OR (`bl0_w17337` AND `bl0_w17687`)), the fourth and fifth units (y 17370-17755; run 4): a cross-coupled pair, `bl0_w17610` the flag "a light pen strobe has been seen", set by `bl0_w17210` and cleared by `rst` or, once the strobe is low, by `bl0_w17687`, the first the left bus field's track `rst` (run 5: drawn from y 15000 to the gate), the second a row from a pad (7142,17713) whose metal comes from a pad (7424,17822), a poly row, a pad (7925,17821), a track x 7925 from the north and a pad (7925,15696) with a poly row out of `bc1`'s gate group (run 6; the group is not drawn); `bl0_w17610` leaves on a metal x 7178-7198 south of a pad (7188,17605) to a pad (7384,17779), then by poly, metal, poly and a track x 7882 north to a pad (7882,17389) and a poly row west into the gate column east of the supply rail x 7470-7520 (run 6; that column is not drawn); **run 12** (2026-11-20; wiring only): `bl0_w15522`, `bl0_w15999`, `bl0_w16649`, `bl0_w17126`, `bl0_w17603`, `bl0_w18081` are six thin metals that cross y 15000 at x 5714, 5671, 5627, 5584, 5540, 5496 (north of it in the left bus field they are drawn by `busl`, piece `a6`, 2026-11-21: **they are `cdp3_g_c7`, `cdp3_g_c6`, `cdp3_g_c5`, `cdp3_g_c4`, `cdp3_g_c3`, `cdp3_g_c2` in that order**, the six lines compared with R14, one net each with no uncertain item; aliases until the rename), step west as nested L's and end one by one on a pad whose poly row (at the y in the name) runs west into one of the left array's six lower rows, 150 px south of that row's `lc3_e#` diffusion wire; no tap on the way; believed, not traced: `cdp3_g_c7` .. `cdp3_g_c2` (the follower runs each north to an end at the y of one of `bc1`'s six poly lines). `h_eq_r1_n` (former `bl0_w15566`) has its own row |
| `ma#`, `ra#`, `hsync`, `vsync`, `disptmg`, `cudisp` | output pins (pad node) |
| `*_drv_in` | the signal from the core that an output pad cell receives (the pad is its inverse) |
| `*_pu`, `*_pd` | inside an output pad cell: gate of the pull-up fingers (first inverter) and of the pull-down fingers (second inverter) |
| `d#_in` | data pin D# behind its protection, at its input buffer. With the pad's series strip drawn it is the pad's own net: an alias of `d#` (`trace/dpad.txt`) |
| `d#` | data pins D0-D7: the bond pad, the metal of the output fingers, and the series strip, the protection node and the line to the input buffer (D0-D6 in `dpad` and `dbus`; D7's protection and line in `busc`, run 3). On the chip the strip is a diffused resistor between pad and node; the netlist has one net (`notes/blocks/dpad.md`) |
| `d_hiz` | output disable of the data pins, one line common to the eight pad cells (metal x 17631-17651, y 7374-18850, a contact in each cell): high turns off both output gates of every data pad. Driven by the block below the data bus column (`notes/blocks/busc.md`): `d_hiz` = NOT `rd_data_e`, buffered. The "P_x" of the first notes |
| `rd_data_e_n`, `rd_data_e_b` | inside `d_hiz`'s driver: NOT `rd_data_e` (the gates of the output stage's pull-ups) and its inverse (the gates of its pull-downs) |
| `d#_out_n` | the per-bit data line into data pad cell #, from the bus-interface column: while `d_hiz` is low the pin D# is its inverse. The "P_y" of the first notes. `d0_out_n` is the thin metal x 17438-17459 down the whole column, driven by an inverter at its foot (y 16415-16590); `d1_out_n` is drawn from D1's pad cell to the column's west edge at (16950,16344). **`d5_out_n`..`d1_out_n` = NOT `rd_b5`..`rd_b1`**: five inverters (cell `cdp4_ro`) south-west of the column, each gated by one read bus row (`cdp4` run 8, 2026-11-21, firm); **`d6_out_n` = NOT `rd_b6`**: a sixth copy of the cell further south-west, its output drawn by pads (16253,17602), (16905,18080), (17080,18078), (17427,18079), (17602,18078), (17599,17341) into D6's pad cell (`cdp4` runs 9-10, firm); **`d7_out_n` = NOT `rd_b7`**: `regs`' inverter output `d7_out_n` (renamed by the refresh of 2026-11-24, former name `regs_w17462`), drawn on from `regs`' port by pads (17080,18013), (17428,18014), (17557,18014), (17558,18146) and an 800 px poly column x 17595-17613 into D7's pad cell (`cdp4` run 11, firm). So `d#_out_n` = NOT `cdp3_n_c(7-#)` for all eight bits |
| `d#_pu`, `d#_pd` | inside data pad cell #: gate of the pull-up fingers, NOR(`d_hiz`, `d#_out_n`), and gate of the pull-down fingers, NOR(`d_hiz`, `d#_pu`) |
| `d#_a`, `d#_b`, `d#_c`, `d#_d` | the four inverters of data input buffer #: `_a`, `_c` inverted, `_b`, `_d` true. Buffers 0-5 are cell `dbus_in`, 6 and 7 cell `dbus_in2` (`notes/blocks/dbus.md`). `d#_d` feeds the input latch: in the data bus column for bits 0-3; `d4_d`..`d7_d` leave it west at x 16950 and enter the latches of bits 4-7 in the column x 16466-16848 (`notes/blocks/dlat.md`) |
| `rd_b0` | (at the data bus column; former name `dbus_do0_in`) input of the inverter at the foot of the data bus column that drives `d0_out_n` (`d0_out_n` = NOT `rd_b0`): a poly along y 16444-16463 from a pad (16993,16451), fed by a metal that leaves the column west at (16950,16712): **it is the read bus's column 7** (`cdp4` run 7, 2026-11-21, firm; one name since the refresh of 2026-11-24). The bit the chip puts on D0, in true sense |
| `dbus_cap#b` | # = 0-5: a plain diffusion rectangle beside data input buffer # with a contact that carries only a dot of metal, joined to nothing. The capacitor that a metal strap would have put on `d#_b` (whose pad nearby also has only a dot): a metal option not taken (`notes/blocks/dbus.md`, "The capacitor taps of chains 1-5") |
| `d#_d_n` | NOT `d#_d`: the inverter inside data input latch # (`notes/blocks/dbus.md`; bits 4-7: `notes/blocks/dlat.md`) |
| `dl#_q`, `dl#_q_n` | the data input latch of bit # in the data bus column: two cross-coupled AND-OR-invert gates, transparent while `dbus_le` is high. `dl#_q` follows pin D#; `db_b#` = NOT `dl#_q_n` (a static inverter drives the bus bit). Bits 4-7 are the same latch in the column west of it (cell `dlat_lat`), and their `dl#_q_n` run west and north to four inverters above the latches (cell `dlat_drv`) that drive `db_b4`..`db_b7` (`notes/blocks/dlat.md`); `dl7_q_n` and `dl6_q_n` are `dl7_q_n` and `dl6_q_n` (aliases in `trace/dlat.txt`) |
| `dbus_le` | enable of the data input latches: a vertical metal x 17243-17262 down the data bus column from y 8988 (to y 13614, then west); west of x 16950 it is the metal that runs south along x 16819 past the latches of bits 4-7 (a pad on each of their two gate bands) then turns west at y 15802 and runs on south along x 16774, out of that column, passing over the box ends of `d5_out_n`, `d4_out_n` and `d3_out_n` without contact (`notes/blocks/dlat.md`; followed to y 16104). Source not traced |

## Clocks

| Name | What it is |
|---|---|
| `ck_a` | phase high only while CLK is low (non-overlapping with `ck_b`). Slave clock of the horizontal and 4-bit counters |
| `ck_b` | phase high only while CLK is high. Master clock of the horizontal and 4-bit counters. Not held low by any further signal: until 2026-11-29 it was read as held low by gate g5 of the clock block (`rst_ck` until 2026-11-25, then `eof_w17734`), through a contact of line B on g6's gate poly that is not in the photos (`notes/blocks/eof.md`, run 73) |
| `ck_out` | NOT CLK from the big three-stage buffer: the main internal clock, distributed along the bottom and left edges. **It is also the gate line of the latches of the top-left, top-centre and left-centre logic** (`notes/blocks/tl4.md`, runs 11-12, 2026-11-20, firm joins; the three placeholder names it had there are under Former names): from `eof`'s poly west of its pad (8424,17908) by a pad (8317,17863), a metal west through the bottom-centre logic (pads (7641,17908), (7426,17908), a poly column between pads (7100,16432) and (7100,16303)) and up the left bus field's track x 7187-7209 (`busl`, piece `sr`, no tap) to `eofw`'s corner pad (7446,8732); from there by a metal staircase to `lc2`'s metal (6450,8259) and the pad (6213,7908), **the enable of `lc1`'s latch D**, and north on the metal x 6016 (one metal across y 6350-6900) into the top-left logic, where it is the gate row of `tl3`'s inverter E1 (`tl3_w3373` = NOT `ck_out`, latch A's enable), an input of `tl3_w4978`, `tl1_w3636`, `tl4_w4545` and `tl4_w4686` (the track x 4366 of `tl4`, the metal y 2812 of `tl2`, the metal x 2457 of `tl1`); from the staircase's row 2 pad by a poly row and the metal x 7837 north to **the common gate line of `tc2`'s latch** (the gates in series with `hsw_eq_r3` and with `tc2_sr_s`) and to row 2 of the gate on `rst_ck`'s tap row (`eof`'s `g7700`). Other loads on this branch: the wide inverter west of `cdp3`'s gate column (`clk_lc` = NOT `ck_out`, from the corner pad's poly east) and `bc3`'s inverter `bc3_w17605` = NOT `ck_out` (a branch from the pad (7641,17908) along y 17824 and the track x 7840 onto the pad (7840,17648); the track goes on north, not followed) |
| `clk_tl` | NOT `ck_out`, i.e. CLK polarity, for the top-left logic: made by an inverter at (2626,7908) in the left column beside upper row 2 of the left array, where the left-edge trunk of `ck_out` arrives, and run back north (thin metal x 2457, poly y 5587, bus lines D and B). In the step logic it enables the first term of `rcs_n4200` and gates units at y 3765 and y 4410 (those two contacts, (3150,3812) and (3150,4418), are not in the trace yet). It does **not** gate the band y 4535-4558 on `rcs_cond`'s column (once read as the pass transistor of `rcs_cond_inv`): that gate's row ends 14 px short of `clk_tl`'s pad (3152,4548) and is on `tl3_w3982`, and the band is a pull-down of `rcs_cond`'s gate (`notes/blocks/tl2.md`, runs 2 and 4) |
| `clk_lc` | NOT `ck_out`, i.e. CLK polarity, from the wide inverter west of `cdp3`'s gate column (`clk_lc` = NOT `ck_out`, firm): the enable of the left-centre strip's latches B and C (`notes/blocks/lc2.md`) and, by the metal x 6161-6175 north out of that strip, west along y 7475 and north on x 5973 through `tl6`'s port (5972,6350), of `tl5`'s latch a and `tl4`'s upper latch (`notes/blocks/eof.md`, run 79, piece `en`, 2026-11-30: one net, no uncertain item); also the input of `cdp3_w8063` = NOT `clk_lc`. So those four latches are open while CLK is high. Named by the refresh of 2026-11-30 after `clk_tl`, the same signal from another inverter; until then it had three placeholder names (the wires `lc2` called w8646 and w8169, `tl5` called w3505) |
| `clk_w` | **CLK in the pin's sense, two inverters late**: `clk_w` = NOT `clk_w_n`, `clk_w_n` = NOT `clk` (both firm), the output of the second inverter of the cell row by the CUDISP pad (`notes/blocks/eof.md`, run 80, pieces `drv1`, `drv2`, `s5756`, 2026-11-30). It leaves by a poly column north under the bottom bus field to a pad (6950,18038) on the thin metal y 18041, runs west to a corner (6755,18041) and north as the thin metal x 6754 (`bl0`), the left bus field's track x 6819 (the wire `busl` called x6820), `lc3`'s crossing row 10 and the thin metal x 5746-5766 through `lc3` and `lc2` (the wire `lc3` called m5756) to a pad (5756,7736) and the second gate of the NOR that drives `ral_stb` (`eof` run 78). One piece without uncertain items from the driver to `lc3`; north of that `lc2`'s four stretches of the thin metal over tie boxes, drawn plain since `eof` run 85 (2026-12-01; AMB-072, resolved as read). An east branch from the pad (6950,18038) is drawn (`eof` run 130, 2026-12-09, pieces `e1`, `c7970`, `pb`; no uncertain item): a metal and a poly hop under `bc1`'s rail RL2 along y 18040 to an end pad (7968,18037), a poly column and a thin metal north on x 7970 to a jog (7970,16370) and on x 8012 to an end pad (8011,15868), `bc1`'s "poly B" west through a pad (7795,15868) and a metal north to an end pad (7794,15653); the two rows are the gates of two pull-down stacks under `bc1`'s rail RL3 (`eof` run 131, pieces `us`, `ls`): `lp_q3` is pulled low while `eof_w16009` AND `clk_w`, and `lp_q3_n` while `eof_w15775` (old name) OR (`clk_w` AND `eof_w15912`), with `eof_w16009` = NOT `eof_w15912` (marked); the two nodes' loads are not drawn. Named by the refresh of 2026-11-30 (the tracer's proposal, after `clk_w_n`); other CLK-polarity lines are `clk_tl` and `clk_lc` (each NOT `ck_out`) |
| `clk_w_n` | NOT `clk` (the CLK pin node): the output of the first of the two inverters of the cell row by the CUDISP pad (x 6945-7548, y 18595-18956; `notes/blocks/eof.md`, run 80, pieces `drv1`, `drv2`, 2026-11-30), whose gate is the pin's poly from `trunks`' pad (7513,18773). It gates the second inverter, whose output is `clk_w` = NOT `clk_w_n`: **CLK in the pin's sense, two inverters late**, on a poly column north to the pad (6950,18038) and the thin metal that `bl0`, `busl`, `lc3` and `lc2` carry up the left bus field to the second input of the `ral_stb` NOR (the join up there is marked by `lc2`'s four `?M` stretches), and east to `bc1`'s unit under its rail RL3 (the wire drawn by `eof` run 130; its two gates there by run 131). See `clk_w` |
| `ck_a_pu`, `ck_b_pu` | gates of the source-follower pull-ups of the two phase drivers |
| `ck_g#` | outputs of the clock gate row: `ck_g1`, `ck_g2` = `ck_b` delayed by one and two inverters, `ck_g3`, `ck_g4` = the same for `ck_a`; `ck_g5` = NOT `eof_w17734` and `ck_g6` = NOT `ck_g5`, two slow inverters that are on neither phase line (`notes/blocks/eof.md`, run 73); `ck_g6` leaves the row on the bus line y 18455-18480 east to a pad (12739,18470) and runs by a poly column north under the bottom bus field onto **line L3 of the horizontal counter** (`notes/blocks/eof.md`, run 74, piece `l3h`; firm, no uncertain item on the wire): `hc#_nx_g` = NOR(`ck_g6`, `hc#_nx_n`), the counter's synchronous clear; `mra`'s label on the line, an open join named for `ck_a` until then, was renamed by the refresh of 2026-11-30 (Former names) |
| `ck_clkn` | NOT `clk_b` inside the phase generator |
| `ck_isl_*` | (clock block, wiring region) the stub of an island device: `ck_isl_t1`, `_t2`, `_b1`, `_b2`, `_b3`, `_bi`. Each is the far side of a transistor from VCC whose gate is a clock net (`ck_b`, `ck_a`, `ck_g4`, `clk_b`, `clk`, `ck_g2` in that order); the stub has one metal contact to a small pad that lies over stub and gate and reaches nothing else, and is not tied to the gate (`notes/blocks/clock.md`, "Run 2"; AMB-006). What the devices are for is not known |
| `ck_t`, `ck_n#`, `ck_ga` | internal nodes of the main clock buffer (first stage output, second stage output, gate of the output pull-up) |

## Line X and its inverses (`rst_a`, `rst_a_n`, `rst_ck`, `rst_rc`, `rst_lat`)

These five names were given on 2026-11-16 to "the inhibit" and on 2026-11-19 to what was then read
as five copies of the reset. `rst_a` is one (firm: NOT `rst_n`). The other four are not: since `bd1`
run 5 (2026-11-28; marked by a load's tie, AMB-068) `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`), so
`rst_ck`, `rst_rc` and `rst_lat` (each NOT `rst_a_n`) are high in reset and at every character but the
one in which the latched R0 match `h_eq_r0_q` is high, once per scan line, when they are low (R59).
**The names are kept for now** (refresh of 2026-11-29): which character that is rests on whether
`h_eq_r0` is high on a match (not re-read), and AMB-062 (what holds `ck_b` low) is open with `eof` run
73 on it; the names proposed (`eol` for `rst_a_n`, `eol_n_ck`, `eol_n_rc`, `eol_n_lat`) wait for those.
Read every `rst_ck`, `rst_rc`, `rst_lat` below and in the notes as "NOT `rst_a_n`", not as the reset.

| Name | What it is |
|---|---|
| `rst_a` | the signal itself: a bottom-bus line that reaches the gate of the driver of `rst_a_n`, a metal north along x 10225, a poly east into the bottom-centre logic at (10470,16950) and the bus further west than x 8978; **it is the first through line** of the left-centre strips (one net since `eof`'s piece `isrc4`, 2026-11-19), so it arrives down the left bus field from `lc2`'s east edge (6450,8630); **its source is found: it is `rst_a`**, the buffered reset NOR(`lpstb_b`, `res_b`) of `lc1`'s gate 5 (`eof`'s piece `isrc5`, 2026-11-19: an alias (dropped at the rename); the extraction prints `rst_a`). |
| `rst_a_n` | **NOR(`rst_a`, `h_eq_r0_q_n`) since `bd1`'s run 5 (2026-11-28; marked: a load's tie): high only while the latched R0 match `h_eq_r0_q` is high outside reset, so `rst_ck`, `rst_rc`, `rst_lat` below are high in reset and at every character except the one for which the latched R0 match is high, once per scan line** (`notes/blocks/bd1.md`, "Run 5"; the names kept by the refresh of 2026-11-29, as the section's head says). Read from 2026-11-19 to 2026-11-28 as NOT `rst_a` ("line X" of the notes; the four names said "inhibit" before that: Former names), so the three below were then taken for copies of the reset. Input of the lone inverter in the input buffer row |
| `rst_ck` | NOT `rst_a_n` from that inverter (so `rst_a` OR `h_eq_r0_q_n`, as above; not a copy of the reset): distributed (it does **not** hold `ck_b` low in the clock block, as read until 2026-11-25: that gate's bus piece is on `eof_w17734`; `notes/blocks/eof.md`, run 71) along the bottom bus field and up the left bus field ("S" in the notes). It goes on north as the top-left logic's track A (`notes/blocks/eof.md`, run 2: line S runs on from (6690,8366) up a staircase of metals to `tl6`'s metal x 6105 and on to the pad (6400,4005); one net on firm geometry; renamed 2026-11-19, see Former names): so it is also the enable of the vertical control's master/slave latch pairs and of `tcw`'s field latch path |
| `eof_w17734` | (bottom-centre logic's east column to the clock block) the output of a weak-load inverter under `bc2`'s VSS rail at y 17630-17765 (`notes/blocks/eof.md`, piece `u17690`): NOT `rst_lat` as that column's gate poly is named. By a thin metal x 10441 south, a pad (10482,18297), a poly row east under both rails, a poly column x 10898 south and a pad (10895,18468) it is the bus piece on the gate of the clock block's g5 (piece `o734`, 2026-11-25; firm; read until 2026-11-29 as `ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`)). The bus piece's east end is a pad (11852,18467) whose poly runs north into a box between two bus lines, with a plain diffusion rectangle on it (piece `cap5`, run 72: capacitance; no contact from `ck_out`'s line above it). **It does not hold `ck_b` low** (run 73, piece `g56`: g5's output is not on line B): `ck_g5` = NOT `eof_w17734`, `ck_g6` = NOT `ck_g5`, and `ck_g6` leaves the gate row east (the block's Ambiguity 226, resolved) |
| `eof_w16477` | (bottom-centre logic's centre block) the upper node of the latch under the block's VSS rail x 9806-9862, y 15950-16470 (`notes/blocks/eof.md`, "Run 107", piece `lat16240`; a mirrored copy of `tl1_ua` / `tl1_ub`, drawn flat): `eof_w16477` = NOT((`bc2_e15864` AND `eof_w16040`) OR `eof_w16303`) (marked: the load's tie), the inverse of the data while `ck_out` is low. Its wire (piece `q16477`): a poly row east to a pad (10048,16172), a thin metal east and south on x 10095, an end pad (10094,16475, by whose y it is named) and a poly row y 16466-16484 back west to a gate of the undrawn unit south of the latch under the same rail (port at the rail's east edge; the row ends under the rail's west margin). |
| `eof_w16303` | (bottom-centre logic's centre block) the same latch's lower node: `eof_w16303` = NOT((`eof_w15988` AND `eof_w16040`) OR `lc2_w8907` OR `eof_w16477`) (marked: the load's tie); no wire out of the cell (its poly ends on its buried-contact box at (9918,16303)). |
| `eof_w16674` | (bottom-centre logic's centre block) the lower node of the second latch on the block's west rail (`notes/blocks/eof.md`, "Run 109", piece `lat2`; x 9350-9700, y 16378-16940; a copy of `bc2`'s pair `bc2_w16035`/`bc2_p16067`, 607 px south; named by the y of its gate C): `eof_w16674` = NOT(`bc4_m17040` OR (`eof_w16522` AND `ck_out`) OR `lc2_w8907`) (firm since `bc4` run 6), so the data while the enable is high. The upper node is `bc4_m17040`. Leaves west by a row y 16772-16790, an upright south, a box (marked) and a row y 16943-16961 east to a gate under the rail below the latch (port; "Run 110", piece `q16781`). |
| `eof_w16562` | the same latch's data: `eof_w16562` = NOT `bc2_w16035` (firm since `bc4` run 8), the node of the inverter `u1` under the same rail between the two latches (`notes/blocks/eof.md`, "Run 111"), by a buried box (9399-9438, 16372-16408) onto the "[" poly of the latch's gate A (row y 16551-16569, by which it is named). |
| `eof_w17000` | the output of the inverter `u2` under the same rail below the second latch (`notes/blocks/eof.md`, "Run 111"; named by the y of its contact land (9402,16996)): `eof_w17000` = NOT `eof_w16674` (firm since `bc4` run 11, 2026-12-26, which read the box on its input's wire, `eof`'s Ambiguity 341), so it follows `bc4_m17040`. Out by a thin metal x 9394-9408 south, past `u3` (three stretches over box frames, `?M` until `eof` run 128, plain since), to a pad (9402,17516), and on by a poly row west, a metal, a second poly row y 17723-17741 east and a metal of 2,280 px east and north to `bc2`'s inverter: `bc2_e15864` = NOT `eof_w17000`, the data of the third latch ("Run 113"). The wire `bc2` called m15867 is this net (one name since the refresh of 2026-12-10). |
| `eof_w16518`, `eof_w16652`, `eof_w16920` | the fourth latch of `tl1`'s build, under the E rail of `bc2`'s centre block (`notes/blocks/eof.md`, "Run 114"; named by the y of the data's arm and of the two nodes): `eof_w16518` its data = NOT `eof_w16477`, the third latch's upper node (the inverter `u4` under the same rail, run 115), `eof_w16652` = NOT `eof_w16518` (the cell's inverter), `eof_w16920` its lower node = NOT(`bc4_m17062` OR `lc2_w8907` OR (`ck_out` AND `eof_w16652`)); the upper node is `bc4_m17062` = NOT(`eof_w16920` OR (`eof_w16518` AND `ck_out`)). `eof_w16518` and `eof_w16652` are firm since `bc4` runs 7 and 8; the two nodes are marked by the lower load's tie (R106, 2027-01-01). |
| `eof_w17290` | the output of a third unit `u3` under the same rail, south of `bc4`'s unit ("Run 112"; named by the y of its node): `eof_w17290` = NOT `bc2_w15739` (firm since `bc4` run 10). By a buried box (9400-9438, 17278-17314) onto a poly column x 9374-9390 south and a row y 17376-17394 to the rail: the upper gate of the NOR `eof_w17427` (run 115). |
| `eof_w17427` | the output of the NOR under the W rail south of `u3` (`notes/blocks/eof.md`, "Run 115"; named by the y of its middle row and pad): `eof_w17427` = NOR(`eof_w17290`, `bc2_e15343`), so high while `bc2_w15739` is high and R8's bits 7,6 are 0,0 (firm: its tie since `bc4` run 10, its input `bc2_e15343`'s metal since `bc2` run 18). By a pad (9357,17428), a thin metal south and east to a pad (9597,17560), a poly onto the row y 17592-17612 east, a pad (9790,17560), a thin metal east and a pad (9962,17560) to a poly that wraps as a U around the source of the NOR `cudisp_drv_in` under the E rail's south end: its third gate (run 117). |
| `cudisp_drv_in` | the CUDISP pad cell's input (`pads_out`'s name), and since `eof` run 119 known to be the output of the NOR under the E rail's south end (`notes/blocks/eof.md`, "Run 117"): `cudisp_drv_in` = NOR(`bc4_e17127`, `bc4_w17127`, `eof_w17427`) (firm since `bc4` run 9): the NOR of the three NORs on R8's bits 7,6, so the pin (its inverse) follows `bc2_w15739` with no delay, one master-slave pair or two, or stays low (bits 1,1). The wire ("Run 118", "Run 119"): the load's poly, a pad (9727,17560), a thin metal south to a pad (9727,18468), a poly bar under the M rail, a thin metal west to a pad (8641,18470), a wide poly south and west under the bottom band to a pad (8512,18861), a thin metal west to a pad (7730,18861) and its neck onto the pad cell's input poly. |
| `bc2_p15520` | gate 1's row of `bc2`'s six-input NOR `bc2_w15739` (`bc2`'s name, by the y of its row), and since `eof` run 122 the output of unit X of column B (x 8560-8860, y 15455-15540): `bc2_p15520` = NOT `eof_w15300` (firm since `bc1` run 6, 2026-12-27). By a buried box (8766-8802, 15497-15530) onto a row to the pad (8838,15520); east to `bc2`'s port (9160,15520), and by a metal x 8838 south to the pad (8838,15695), gate 1 of unit Y |
| `eof_w16560` (at `bc2`'s NOR) | gate 5's row of the same NOR (the wire `bc2` called p15781): since `eof` run 122 one net with the inverter's output `eof_w16560` (one name since the refresh of 2026-12-10), by a pad (9010,15781), a thin metal south and east to a pad (9509,17778) and a poly row to the end pad (9898,17777). The row also runs west to gate 2 of unit Y, whose output is `eof_w16000` = NOR(`bc2_p15520`, `eof_w16560`) (firm since `bc1` run 7, 2026-12-27) |
| `eof_w16522` | the same latch's inverted data: `eof_w16522` = NOT `eof_w16562` (firm since `bc4` run 6), by a pad (9420,16469) and a thin metal x 9420 to gate E'. |
| `ck_out` (at the fourth latch) | the same latch's enable, **the clock itself** (the wire `eof` called w16604; one name since the refresh of 2026-12-10; `notes/blocks/eof.md`, "Run 110", piece `en9313`): a thin metal x 9313 from its north end on the pad (9313,16605) of gate B' through the pad (9313,16822) of gate D', south, east on y 17605 and south on x 9596 to the pad (9596,17909) on `ck_out`'s line. |
| `eof_w15988` | (bottom-centre logic's centre block) the same latch's own inverter: `eof_w15988` = NOT `bc2_e15864` (firm), from the top row y 15978-15997 by the pad (9902,15988) and the thin metal x 9890-9906 to the pad (9912,16391) of the lower unit's second gate. |
| `lc2_w8907` (at the third latch) | (bottom-centre logic's centre block and the bus field east of it; the wire `eof` called w16259) the same latch's clear (a high level forces `eof_w16303` low): the row y 16250-16268 of the lower unit's column, a pad (10005,16258), a thin metal south by corners (10008,16651), (10096,16651), (10096,17260), (10139,17260) to an end pad (10139,17690), with a tap pad (10094,16866) in its run (`notes/blocks/eof.md`, "Run 107", piece `clr16259`); **it is `lc2_w8907`, the ripple counter's clear** (`eof` run 108, 2026-12-06: the end pad's row leads by a pad (9509,17689), the metal x 9228 (`lc2_w8907`), the track x 9099 and line y 14742 of `bc1`'s 13-line bus onto `busl`'s row of `lc2_w8907`, with no uncertain item; one name since the refresh of 2026-12-10); the tap pad's row is the gate of an undrawn pull-down east of `bc2`'s E rail, and a second tap pad (9227,16735) on the metal x 9228 has a row to an undrawn gate beside `bc2`'s W rail. |
| `tl4_w5068` (in the top-right logic's row) | the east part of its thin metal y 3827-3839, to the end pad (14950,3831), and the pad's poly, the gate of the row's last pull-down at (14870,3756) (`notes/blocks/eof.md`, piece `w5068r`, run 88). The part had a name of its own (the wire `eof` called w14953) so that `tools/unsure.py` listed the join while it ran through fourteen `?M` stretches; those are plain metal since `eof` run 103 (each re-read at its own place, trap 27 (a)-(d)); one name since the refresh of 2026-12-10 |
| `eof_w14845` | (top-right logic's row) **NOT `tl4_w5068`**: the output of the row's last inverter (`notes/blocks/eof.md`, pieces `w5068r`, run 88, and `inv14845`, run 89): pull-down at (14870,3756) on the upper rail, load at (14837,3880) on the lower rail with its tie box at (14887,3865); marked through run 88's fourteen `?M` stretches on the way to the pull-down's gate and through the tie's tab (`?P`, Ambiguity 293). Its diffusion also runs north out of the rail to a buried contact (14828,3689) and a pad (14822,3634), whose metal goes to the south side of the wide transistor T at (14728,3482) (gate `eof_w14604`, other side `eof_w14708`): T puts it on `eof_w14708` while neither select of the three-way switch is high (run 90) |
| `eof_r14900` | (top-right logic's row) run 88's name for the row's upper rail (edge lines y 3740 and y 3793) at its east end, x 14836-14926, with the contact (14897,3757) on the last pull-down's box. **An alias of `vss` since run 89** (`@alias vss eof_r14900`), by structure: the pull-downs' rail of an inverter whose load is on the other rail (`notes/blocks/eof.md`, Ambiguity 295); `tr1` labels the same rail's west end (x 11940-12330) `vss` the same way. The rail between is not read as one metal |
| `eof_w14604` | (top-right logic's row) **NOR(`eof_w14566` (old name), `tc1_m7056`)** (extracted since `eof` run 93 as NOR(`tc1_o3740`, `tc1_o4020`): the two selects are `tc1`'s bus lines), the gate of the wide transistor T at (14728,3482) (`notes/blocks/eof.md`, piece `w14604`, run 89, and piece `nor14604`, run 90): the node of a two-input NOR under the row's upper rail at x 14491-14763 (pull-downs at (14566,3742) and (14653,3742), each gate wrapped round its end of the VSS side; load at (14633,3886) on the lower rail), marked through the tab of the load's tie (`?P`, Ambiguity 296). From a buried contact (14608,3689) in the node a poly column, a pad (14603,3592), a metal and a pad (14604,3483) reach T's gate row. T is on while neither select is high |
| `eof_w14708` | (north of the top-right logic's row) the line onto which three wide transistors switch one of three signals (`notes/blocks/eof.md`, piece `t14700`, run 89, and pieces `t14415`, `t14155`, run 90): a thin metal y 3434-3446 with the north contacts of T (14710,3438), T2 (14413,3438) and T3 (14196,3438) on it. It gets `eof_w14845` through T (gate `eof_w14604`), `eof_w14477` through T2 (gate `tc1_o4020`) and `eof_w14149` through T3 (gate `tc1_m7056`). From T3's pad the metal runs on west (a jog at x 14040) to a pad (13214,3420), a poly column north under both select metals to a pad (13214,3246), a metal west and north over the open field south of the die marking to a pad (11656,2920), a poly column under the wide band's arm to a pad (11656,2792), a thin metal north to a pad (11654,2336) and a poly row east into the small cell beside the die marking (pieces `w14708w`, `w14708n`, run 91; no contact on the way), where it is the gate of the inverter that makes `vsync_drv_in` (piece `vsinv`, run 92: **`vsync_drv_in` = NOT `eof_w14708`**, firm) |
| `tc1_o4020` | (top-right logic's row) select A of the three-way switch onto `eof_w14708` (`notes/blocks/eof.md`, pieces `nor14604`, `sela`, `t14415`, run 90): the gate of the wide transistor T2 at (14424,3483) and one input of the NOR that makes T's gate `eof_w14604`. **The wire `eof` called w14566 is `tc1_o4020` = NOR(`tc1_g`, `tc1_x1`) since `eof` run 93** (piece `o4020e`, 2026-12-05: `tc1`'s bus line y 2641 drawn from x 8350 through its three poly hops, south on x 11155 and east along y 3333 to the pad (11241,3333); the NOR and this wire are firm; that the wire is the NOR's output rests on a `?D` in `tc1` at (6930-6952, 4014-4032), R98). From that pad west of the wide band x 11290-11608 a poly row under the band to a pad (11696,3333), a thin metal east along y 3327-3339 (piece `selaw`, run 91; a dark blot on it at x 13896-13910 in both chips, Ambiguity 298), a corner (14540,3333), a pad (14540,3397), a poly column under `eof_w14708`'s metal to the pad (14538,3484) at the east end of T2's gate row, a metal to a pad (14559,3636) and the NOR's gate column A (x 14556-14577) |
| `tc1_m7056` (the wire once labelled eof_w14652) | (top-right logic's row) select B of the same switch (pieces `nor14604`, `selb`, `t14155`, run 90): the gate of the wide transistor T3 at (14163,3483) and the NOR's other input. **An alias of `tc1_m7056` since `eof` run 93** (piece `m7056e`, 2026-12-05: `tc1`'s bus line y 2597 drawn from x 8350 through its three poly hops and south on x 11198 to the pad (11198,3289); firm for this wire), and `trace/tc1.txt` aliases `tc1_m7056` to `tc1_o3740` = NOR(`tc1_ns2`, `tc1_x1`) across an uncertain metal (`tc1`'s Ambiguity 20, join J6), so the extraction names the net `tc1_o3740` (marked). From that pad west of the wide band a poly row under the band to a pad (11653,3289), a thin metal east along y 3283-3296 (piece `selbw`, run 91), a pad (14279,3288), a poly column under select A's metal and under `eof_w14708`'s to the pad (14278,3485) at the east end of T3's gate row, a metal to a pad (14343,3552), a poly row east round T2's south contact box and the NOR's gate column B (x 14643-14663) (this row was headed `eof_w14652`: old name, renamed by the refresh of 2026-12-17) |
| `eof_w14477` | (top-right logic's row) T2's south side, the signal switched onto `eof_w14708` while select A is high (piece `t14415`, run 90): the contact (14477,3527), a metal to a pad (14387,3592) and a poly column south into the output box (14377-14407, 3676-3700) of an inverter under the row's upper rail (piece `inv14477`, run 94): `eof_w14477` = NOT `eof_w13995`, marked by the tab of the load's tie (the block's Ambiguity 302) |
| `eof_w14149` | (top-right logic's row) T3's south side, the signal switched onto `eof_w14708` while select B is high (piece `t14155`, run 90): the contact (14149,3527), a metal to a pad (14236,3549) and a poly column x 14254-14269 south into the output box (14248-14278, 3678-3700) of an inverter under the row's upper rail (piece `inv14149`, run 94): `eof_w14149` = NOT `eof_w13519`, marked by the tab of the load's tie (the block's Ambiguity 302) |
| `eof_w13519` | (top-right logic's row, `tr1`'s cell 3) the output of a gate under the row's upper rail (`notes/blocks/eof.md`, piece `g13519`, run 95): `eof_w13519` = NOT(`eof_w13468` \| (`eof_w13610` & `cdp4_w10808`)), marked by the tab of its load's tie (the block's Ambiguity 303). Taken out north by a buried-contact box (13512-13538, 3680-3704), a poly column, a pad (13519,3592) and a metal y 3594 to the inverter that makes `eof_w14149` (run 94), and west by the load plate's pad (13565,3877), a metal y 3883 and a pad (13365,3880), whose poly (a foot, a column x 13305-13323 north) is the gate of the west gate's third pull-down (run 96): the pair is cross-coupled |
| `eof_w13995` | (top-right logic's row, `tr1`'s cell 4) the same node of the next copy of the cell, 477-478 px east (piece `g13995`, run 95): `eof_w13995` = NOT(`eof_w13945` \| (`eof_w14088` & `rst_lat`)), marked by the tab of its load's tie (Ambiguity 303). Taken out north by a box (13991-14019, 3680-3704), a column, a pad (13995,3637) and a metal y 3637 to the inverter that makes `eof_w14477` (run 94), and west by the load plate's pad (14042,3877), a metal y 3883 and a pad (13841,3880), whose poly (a foot, a column x 13782-13800 north) is the gate of the west gate's third pull-down (run 96) |
| `eof_w13945` | (top-right logic's row, `tr1`'s cell 4) the output of the cell's west gate and gate A of the gate that makes `eof_w13995` (`notes/blocks/eof.md`, pieces `g13995`, run 95, and `gw13945`, run 96): `eof_w13945` = NOT(`rst_c` \| (`eof_w14125` & `rst_lat`) \| `eof_w13995`) (`eof_w14125` = NOT `eof_w14088`, the east gate's output, run 97), marked by its load's tie (the block's Ambiguity 306), for the third term by the node gate's (303), and for gate X by two `?M` (309): the two gates are a cross-coupled pair. One poly: a free north end (y 3726), gate A under the upper rail (x 13962-13983), a foot west toward the tie box (13908-13932, 3805-3837), a column x 13937-13954 south under `tl4_w5068`'s thin metal (no contact) and the plate of the west gate's load (x 13884-13955, y 3852-3905; firm) |
| `eof_w14088` | (top-right logic's row, `tr1`'s cell 4) gate C of the same gate, in series with `rst_lat`'s (piece `g13995`, run 95), the latch's data: its foot south of the rail runs on east as the gate of a second transistor, whose drain is `eof_w14125`. **It comes out of cell 2** (`notes/blocks/eof.md`, "Run 98", piece `c14088`): the poly column x 14079-14096 runs north to a pad (14083,3549), whose metal runs along the track y 3506 west to x 13422, south on a leg x 13431 and along the track y 3550 west to a pad (12910,3549); that pad's poly column runs south into the north band of a box of cell 2 (port (12906-12924, 3676)) that lies where cell 4 has the box on the west gate's output: the driver is in cell 2, not drawn (believed its west gate's output; the block's Ambiguity 312) **Its driver is drawn since run 100**: the column enters the box on the output of cell 2's west gate, `eof_w14088` = NOT(`rst_c` \| (`eof_w13170` & `tr1_w12220`) \| `eof_w13041`) (marked by that gate's ties and two `?M`, the block's Ambiguity 314): node A of cell 2's latch |
| `eof_w13468` | (top-right logic's row, `tr1`'s cell 3) the same in cell 3, 477 px west (pieces `g13519`, `gw13468`): `eof_w13468` = NOT(`rst_c` \| (`eof_w13647` & `cdp4_w10808`) \| `eof_w13519`) (`eof_w13647` = NOT `eof_w13610`, run 97), marked by its load's tie (Ambiguity 306), the node gate's (303) and two `?M` (309); gate A of the gate that makes `eof_w13519` |
| `rst_c` (in `tr1`'s row) | gate Y of the west gate of each of `tr1`'s four latch cells (cells 4 and 3: pieces `gw13945`, `gw13468`, `eof` run 96; the two wires had names of their own, under Former names): the gate of the pull-downs t (13914,3703) and t (13437,3703) between the gate's output (`eof_w13945`, `eof_w13468`) and the north arm of the west VSS box: high forces that output low. **One net for both cells, with taps at the same place of cells 2 and 1** (`notes/blocks/eof.md`, "Run 98", pieces `y13913`, `y11197`): the columns end on pads (13909,3461) and (13347,3463) of a metal track y 3463 that turns north on x 13172 and runs west along y 3376 (tap pads (12954,3377), (12478,3375)) to an end pad (11652,3376); a poly row under the wide band to a pad (11197,3376); a metal south on x 11198 to y 6305 and west to a pad (11025,6325), whose poly joins the east end of a poly row y 6360-6378. **That row is the HSYNC latch's clear, and its west end is driven by `lc1`'s gate 7** (`notes/blocks/eof.md`, "Run 99"; no uncertain item on the way; merged into `rst_c` by the refresh of 2026-12-10) |
| `eof_w13773` | (top-right logic's row, `tr1`'s cell 4) gate X of the west gate, in series with `rst_lat`'s second column (piece `gw13945`, run 96): a poly from a gate under the upper rail (x 13777-13800) north to a pad (13773,3690), the west end of the metal y 3695-3713 that runs east 400 px to the pad (14177,3698) on the output column of the cell's east gate (run 97, piece `m13773`). **An alias of `eof_w14125`**: the metal's two stretches over buried-contact boxes, `?M` at first, are plain metal since `eof` run 103 (the block's Ambiguity 309); the join still runs through the two `?P` crossings of the east gate's tie box (Ambiguity 308) |
| `eof_w13296` | (top-right logic's row, `tr1`'s cell 3) the same in cell 3 (pieces `gw13468`, `m13296`): pad (13296,3690), the metal east to the pad (13700,3699). An alias of `eof_w13647`; the metal's two `?M` stretches are plain metal since `eof` run 103 (Ambiguity 309), the join still runs through the tie box's two `?P` crossings (Ambiguity 308) |
| `eof_w13610` | (top-right logic's row, `tr1`'s cell 3) gate C of the same gate, in series with `cdp4_w10808`'s (piece `g13519`, run 95), the latch's data; its foot is also the gate of the transistor that pulls `eof_w13647` down. **It comes out of cell 1** (`notes/blocks/eof.md`, "Run 98", piece `c13610`): the poly column x 13601-13618 runs north to y 3497 and west as a row under `eof_w14088`'s metal (no contact) to a pad (13387,3506), whose metal runs along the track y 3506 west to a pad (12434,3506); that pad's poly column runs south into the buried-contact box (12426-12456, 3680-3704) on the node of cell 1's west gate. **Drawn since run 102** (piece `gw12513`, 2026-12-05): it is A of cell 1's latch, `eof_w13610` = NOT(`eof_w12564` \| (`eof_w12693` & `tr1_w11960`) \| `rst_c`), marked by its load's tie and two `?M` (the block's Ambiguity 315); the plate of its load is also gate A of cell 1's node gate |
| `eof_w14125` | (top-right logic's row, `tr1`'s cell 4) the output of the cell's east gate (`notes/blocks/eof.md`, "Run 95" after review round 112, and "Run 97", piece `ge14125`): `eof_w14125` = NOT `eof_w14088` (marked: the poly through the tie box's two bands is not seen and is drawn `?P`, the block's Ambiguity 308): pull-down t (14126,3792) on the east VSS box, a depletion load on the lower rail whose plate is tied to the node by a poly column through a buried-contact box under `tl4_w5068`'s thin metal. The column runs on north to a pad (14177,3698) and a metal west to gate X of the cell's west gate (`eof_w13773`, an alias through two `?M`), so the west gate takes the inverse of the node gate's data |
| `eof_w13041` | (top-right logic's row, `tr1`'s cell 2) node N of the cell's latch (`notes/blocks/eof.md`, "Run 100", piece `g13041`): `eof_w13041` = NOT(`eof_w14088` \| (`tr1_w12090` & `tr1_w12220`)), marked by the tab of its load's tie (the block's Ambiguity 314). Its north box (13036-13064, 3680-3704) has a free poly cap, so it leaves the cell by no wire; its one load is the west gate's third pull-down, by the load plate's pad (13087,3877), the metal y 3883 and the pad (12886,3878) |
| `eof_w13170` | (top-right logic's row, `tr1`'s cell 2) the output of the cell's east gate (piece `ge13170`, run 100): `eof_w13170` = NOT `tr1_w12090` (marked: the poly through the tie box's two bands is drawn `?P`, Ambiguity 314); by its pad (13222,3698) and the metal y 3695-3713, gate X of cell 2's west gate (`eof_w12818`, an alias; the metal is plain since `eof` run 103) |
| `eof_w12818` | (top-right logic's row, `tr1`'s cell 2) gate X of the west gate, in series with `tr1_w12220`'s gate (piece `gw12990`, run 100): a poly from the gate under the upper rail north to a pad (12822,3689), the west end of the metal y 3695-3713. An alias of `eof_w13170`; the metal's two `?M` stretches are plain metal since `eof` run 103, the join still runs through the tie box's two `?P` crossings (Ambiguity 314) |
| `eof_w12564` | (top-right logic's row, `tr1`'s cell 1) node N of the cell's latch (`notes/blocks/eof.md`, "Run 102", piece `g12564`): `eof_w12564` = NOT(`eof_w13610` \| (`tr1_w11960` & `tr1_w12090`)), marked by the tab of its load's tie (the block's Ambiguity 315). Its north box (12559-12587, 3680-3704) has a free poly cap, so it leaves the cell by no wire; its one load is the west gate's third pull-down, by the load plate's pad (12610,3877), the metal y 3883 and the pad (12409,3878) |
| `eof_w12693` | (top-right logic's row, `tr1`'s cell 1) the output of the cell's east gate (piece `ge12693`, run 102): `eof_w12693` = NOT `tr1_w12090` (marked: the poly through the tie box's two bands is drawn `?P`, Ambiguity 315); by its pad (12745,3698) and the metal y 3695-3713, gate X of cell 1's west gate (`eof_w12341`, an alias; the metal is plain since `eof` run 103) |
| `eof_w12341` | (top-right logic's row, `tr1`'s cell 1) gate X of the west gate, in series with the gate of the second enable column (`tr1_w11960`) (piece `gw12513`, run 102): a poly from the gate under the upper rail north to a pad (12345,3689), the west end of the metal y 3695-3713. An alias of `eof_w12693`; the metal's two `?M` stretches are plain metal since `eof` run 103, the join still runs through the tie box's two `?P` crossings (Ambiguity 315) |
| `tr1_w12220` (at `tr1`'s cell 2) | (top-right logic's row) the enable of the node gate: a poly column x 13079-13098, its gate in series with the data's under the upper rail (piece `g13041`, run 100; the wire `eof` called w13088). **The output of `tr1`'s gate C since run 101** (piece `e3420`, 2026-12-05: the column ends on the end pad (13085,3421) of the metal track y 3420, which comes from the pad (12217,3420) on the output column of `tr1`'s gate C; firm for the wire): NOT `rst_lat`. And the enable of the same cell's west gate: a poly column x 12862-12883, its gate in series with gate X's (piece `gw12990`, run 100; the wire `eof` called w12872), which hangs from the tap pad (12867,3420) of the same track y 3420 (firm for the wire), so cell 2's two enables are one net, as cell 4's are. Both one name since the refresh of 2026-12-10 |
| `tr1_w12090` (at `tr1`'s cell 2) | (top-right logic's row) gate C of the node gate, the latch's data: a poly column x 13124-13143; its foot is also the gate of the east gate's pull-down (pieces `g13041`, `ge13170`, run 100; the wire `eof` called w13133). **The output of `tr1`'s gate B since run 101** (pieces `d3463`, `t3550`, 2026-12-05: the column's pad (13128,3462), the east metal of the track y 3463 to a pad (12651,3463), a poly column to a second pad (12651,3550) and the track y 3550 from the pad (12087,3550) on the output column of `tr1`'s gate B; firm for the wire): NOT `c4l_l3`; one name since the refresh of 2026-12-10 |
| `eof_w13647` | (top-right logic's row, `tr1`'s cell 3) the same node of cell 3, 477 px west (piece `ge13647`): `eof_w13647` = NOT `eof_w13610` (marked the same way, Ambiguity 308); by its pad (13700,3699) and metal, gate X of cell 3's west gate (`eof_w13296`, an alias; the metal is plain since `eof` run 103) |
| `hsync_drv_in_n` | (the cell beside the die marking) the inverse of `hsync_drv_in`: the output of the small inverter at the foot of that cell (unit 3; pull-down at (11810,2726), load at (11955,2700)) and the gate of the large one above it, whose output is `hsync_drv_in` (`notes/blocks/eof.md`, piece `hsinv`, run 92): **`hsync_drv_in_n` = NOT `tc1_ns3`, `hsync_drv_in` = NOT `hsync_drv_in_n`**, both firm. From the output box (11758,2685) a poly west to a pad (11697,2683), a thin metal x 11690-11705 north to a pad (11697,2552) and its row east |
| `tc1_ns3` (the wire once labelled eof_w11065) | (top bus field, east end) the input of the HSYNC inverter pair (`notes/blocks/eof.md`, pieces `hsin`, `hsinv`, run 92): a poly row y 2717-2734 from a pad (11065,2725) east under four bus lines' legs, the wide band x 11289-11608 and `eof_w14708`'s metal (no contact) to the gate of the cell's small inverter under its west rail. **An alias of `tc1_ns3` since `eof` run 93** (piece `ns3e`, 2026-12-05: `tc1`'s bus line y 2727 drawn from x 8350 through its three poly hops to the pad; firm, no uncertain item; rename proposed): `hsync_drv_in_n` = NOT `tc1_ns3`, and `tc1_ns3` = NOT `tc2_sr_q` (marked), so the HSYNC pin carries `tc2_sr_q` (this row was headed `eof_w11065`: old name, renamed by the refresh of 2026-12-17) |
| `eof_w16009` | (the unit under `bc1`'s rail RL3 that `clk_w` gates; `notes/blocks/eof.md`, "Run 131", pieces `us`, `ls`, `m7729`) **`eof_w16009` = NOT `eof_w15912`** (firm since 2026-12-17: the load's tie box (7584-7616, 15994-16022) read at its place, `notes/blocks/bc3.md`): the output of an inverter west of the rail (pull-down at (7640,15952), an island (7590-7624, 15936-15968), a depletion load under a poly plate (7526-7582, 15914-15975) to a VCC land under RL2). From the tie box a poly row y 16001-16018 east under the rail to a pad (7730,16007), a thin metal x 7718-7740 north to a pad (7742,15605) and gate X of the upper stack, in series with `clk_w`'s upper row: `lp_q3` is pulled low while `eof_w16009` AND `clk_w`. Named by the y of that row. |
| `lp_q3` (the wire once labelled eof_w15775) | (the same unit, piece `ls`) gate A of the lower stack. **It is `lp_q3`** (2026-12-17, `notes/blocks/bc3.md`; firm; `@alias lp_q3 eof_w15775` in `trace/bc3.txt`): the row runs on west as the plate of that node's load and is tied to it. (this row was headed `eof_w15775`: old name, renamed by the refresh of 2026-12-17) |
| `eof_w15912` | (the same unit, piece `ls`) gate C of the lower stack, in series with `clk_w`'s "poly B", and the input of the inverter `eof_w16009` = NOT `eof_w15912` (its poly turns south at x 7630-7651 and gates the pull-down). A poly row y 15902-15920 east to an end pad (7837,15912), a metal south to an end pad (7838,16086), a poly row y 16077-16094 west to the output box of its driver, **`eof_w15912` = NOT `bc3_w16217`** (2026-12-17, `notes/blocks/bc3.md`; firm). Named by the y of the gate's row. |
| `rst_rc` | NOT `rst_a_n` from the upper inverter in the strobe channel (not a copy of the reset: the section's head): runs up the wiring channel, over the top of the counters, to the row counter's step gate (`rc_step` = NOR(`rst_rc`, `rc_stepreq_n`)) |
| `rst_lat` | NOT `rst_a_n` from the lower inverter (not a copy of the reset: the section's head): gates the latch in the strobe channel's gate column. It also runs up the whole east side of the central datapath: `trunks`' poly diagonal from its contact (11288,17517) bends into a row y 17643 through a pad (10852,17648), from which a thin metal on x 10852 runs 14,060 px north with no tap to a pad (10849,3592); a poly row east to a pad (11695,3592) and a thin metal east along y 3592 in the top-right logic's track field, with a tap at (12261,3593) onto the input of `tr1`'s gate C (the wire `tr1` called w12265, an alias until a refresh: `tr1_w12220` = NOT `rst_lat`), on to a corner (13475,3592), north and east along y 3550 to an end pad (14016,3551), with a tap at (13821,3549): two more gate inputs in the top-right gate row, at about x 13822 and x 14044 (gates not drawn) (`cdp4` runs 12, 14 and 15, 2026-11-21, firm for the joins) |

## Counters

For `<bit>` read `hc#` (horizontal), `rc#` (character row), `hsw#` (horizontal sync
width), `sl#` (scan line) or `c4l#` (the left array's 4-bit counter, compared with R3 bits 4-7 in `amr`: believed the
vertical sync width counter). Each
bit is a master-slave pair (`notes/blocks/mra.md`; the node letters used there are given
in brackets).

| Name | What it is |
|---|---|
| `hc#`, `rc#`, `hsw#`, `sl#`, `c4l#` | the bit as the rest of the chip sees it: the buffered **master** (node n1). The comparators compare this, not the slave |
| `hc#_q`, `rc#_q`, `hsw#_q`, `sl#_q`, `c4l#_q` | slave latch (q): takes `_d` on the slave clock |
| `*_q_n` | NOT `_q` (g1); also the selector's input for "toggle" (the bottom of the diffusion R ends in a buried contact on this poly: `mra` run 5) |
| `*_q_buf` | NOT `_q_n` (node X): the slave restored by a second inverter (load 1 and a pull-down under the metal of `_q`), the selector's input for "keep" (`mra` run 5, 2026-11-30). It is also the far side of the weak always-on device from `_q` (the wire called z until then: a tongue of line C's lower box and a neck join it to node X, found by the run's review), so the slave is fed back from its own restored copy; and it leaves the row east on the poly that carried the name z, which is a stub: it ends on field 25 px east of the rail x 13013-13037 in every row (`mra` run 11, 2026-12-12) |
| `*_m` | master latch node (a): takes `_nx_g` on the master clock; pulled to vss through the pass transistor that the counter's reset line gates. **The cell's node b (the notes' `_mb`: the far side of that pass transistor, and the gate of the feedback device from `_d` to `_m`) is vss in all 28 bits**: the foot of its poly's leg is a buried contact on the row's vss box (`notes/blocks/mra.md`, "Run 7", G5, 2026-12-10; firm). It had a net name of its own per bit (`<bit>_mb`) until the refresh of 2026-12-10 retired the 28 names (Former names) |
| `*_m_n` | NOT `_m` (p3) |
| `*_d` | NOT `_m_n`: the copy of the master that the slave gate passes to `_q` (d) |
| `*_nx` | next-value node of the bit (m): the output of a two-way selector on one diffusion, joined to `_q_buf` while `_ci_n` is high and to `_q_n` while the carry-in is high, so `_q` XOR carry-in; it has no pull-up of its own (`notes/blocks/mra.md`, "Run 5", 2026-11-30; marked by the cell's load ties) |
| `*_nx_n` | NOT `_nx` (nb) |
| `*_nx_g` | NOR(L3 line, `_nx_n`) (na): the next value, forced low while the counter's L3 line is high |
| `*_ci_n` | NOT carry-in of the bit (n2) |
| `*_co` | carry out of the bit = carry-in AND `_q` (x); carry-in of the next row up |
| `*_tab` | a diffusion tab pulled low by `_q_n` (spare finger); in rows r7-r10 and r15-r18 it is on the look-ahead line |
| `*_md`, `*_mt` | the labels of the metal over the chain poly in the counter cell's chain column, row by row (`_md` a row's strap, `_mt` the piece over a top row's H1 blob). In the mid-right array the straps are one line per stretch of rows (`mra` run 9, 2026-12-11: a thin neck joins each to the next): those of r0-r10 are aliases of `rc_ci`, those of r11-r14 of `hc7_mt` and those of r15-r18 of `hc3_mt`, two lines that touch nothing. In the left array (`ur` run 2, 2026-12-12) they are one line per counter too: `c4l3_md` (with `c4l2_md`, `c4l1_md`) touches nothing, and those of `sl4`-`sl1` are aliases of `vcc` (the line runs into `larr`'s VCC lobe at `sl0`'s foot; no contact on it) |
| `hc_ci`, `rc_ci` | carry-in of each counter's bit 0. `rc_ci` and `hc_ci` are a constant 1: each ends on a depletion load and nothing else (`mra` run 8, 2026-12-11, firm). `hsw_ci` is an alias of `rc_ci` (`mra` run 9, 2026-12-11, firm): the metal over the chain column joins the pad of `hsw0`'s chain poly to a contact on `rc_ci`'s poly at the foot of row r10 (`hsw_ci`: old name, now `rc_ci`; refresh of 2026-12-17) |
| `c4l_ci` | carry-in of `c4l0`, the VSYNC width counter's bit 0: a constant 1, the poly row y 8528-8546 and column x 2888-2905 from the row's chain poly to a depletion load at (2851,8139) and nothing else (`ur` run 2, 2026-12-12, firm). The scan line counter's is `larr_cin_s0`, the same row as the carry into `larr`'s row s0, a constant 1 from the load at (2852,10611) (firm) |
| `hc_lo4_set`, `rc_lo4_set` | look-ahead line: low while any of bits 0-3 is clear, i.e. high when `_q` of bits 0-3 are all 1 (group lines B and A) |
| `rc_ck_m`, `rc_ck_s` | master and slave clock of the row counter (bus lines E and D), made by the generator below |
| `rc_l3`, `hsw_l3` | the L3 line of the row counter (from the west along y 13005) and of the 4-bit counter (from the north). **`rc_l3` = NOT `tl4_w3113`** (firm), the output of the strong inverter of the top-left logic's fifth strip (the wire `tl5` called w2722: `notes/blocks/eof.md`, run 75, piece `rcl3`, 2026-11-30: the line runs on from `mra`'s metal by the track x 11592, a poly row y 14567 under the bus field and line 1 (y 14350) of the bottom-centre 13-line bus onto `busl`'s row and up the left bus field's staircase bundle to that inverter, no uncertain item); the same net is the data of `bc2`'s latch unit a (the wire `bc2` called w14912, by a thin metal from a T (10397,14569)), and `bc2_w14876` is its inverse. One name for the whole net since the refresh of 2026-11-30. So `rc#_nx_g` = NOR(`rc_l3`, `rc#_nx_n`): the row counter's masters are loaded with 0 while `tl4_w3113` is low, i.e. while `tl3_e4243` or `tl4_w3178` is high (marked by the counter cell's own uncertain items; what those two are high for is open). **`hsw_l3` = NOT `wl_h0_n` = `wl_h0` through two inverters** (`notes/blocks/eof.md`, run 76, piece `hswl3`, 2026-11-30: the line's metal ends on a pad (12651,7083) at the head of the mid-right array, on the output of a strong inverter under the array's VSS rail; firm); **`wl_h0` = NOT `tc2_sr_q`** (firm; `notes/blocks/eof.md`, run 104, 2026-12-05: an inverter at band H0's west end, its input drawn back to `tc2`'s latch), so `hsw_l3` = NOT `tc2_sr_q` through three inverters: the 4-bit counter is held at 0 while that node is low; for the horizontal counter L3 is `ck_g6` |
| `lc_ck_m`, `lc_ck_s` | master clock (line L1) and slave clock (rail x 4218) of both counters of the left array's upper rows: one line each through all nine rows. Made by a second copy of the row counter's clock generator, in the left column beside rows u0-u2: `lc_ck_s` = NOR(`lc_ck_m_dly`, `lc_step`), `lc_ck_m` = NOR(`lc_step_n`, `lc_ck_s_dly`) |
| `lc_step`, `lc_step_n` | the step pulse of those two counters and its inverse: both counters step once per pulse. `lc_step` comes from the left-centre logic (poly up x 5012, west along y 6368 over the counters, metal down x 2412); its gate is not traced |
| `lc_ck_m_n`, `lc_ck_m_dly`, `lc_ck_s_n`, `lc_ck_s_dly` | inverse and two-inverter delay of each of the two clocks, inside that generator |
| `c4l_l3`, `sl_l3` | the L3 lines of those two counters (while the line is high every bit's master is loaded with 0). The 4-bit one's comes from the north: its thin metal runs at x 3794-3808 from a pad (3801,6286) in `tl3`'s strip down to a diagonal step at y 6674-6698, and that pad is the end of a wire from `tl4`'s strong inverter, so **the bus-fan line y 2554 of `tc1` is `c4l_l3`** = NOT `tl4_w4243`, the inverse of the right cluster's latch (`notes/blocks/tl3.md`, run 11; an alias, `tl4`'s name is the net's until a refresh). The 5-bit one's comes from a pad (3757,6410) on a poly along y 6410 that arrives from the west; that poly does not run on east to the pad (3968,6410), which is another net (`r3_hi_zero`). **The poly is followed** (`notes/blocks/tla.md`, "Run 13", 2026-11-28): it runs 1,050 px west, under the VCC link and a VSS rail without a contact, to the pad (2697,6413) on which thin metal W of the step logic's first cluster ends, so **`sl_l3` = NOT `rcs_u3288`**: the net is the output of the inverter at the top of the west column of the first cluster (rail gate under R1 at (2626,3112), strong load; its load's tie firm since `tla` run 8), carried by thin metal W (x 2690-2703) from its contact (2738,3027) to that pad. W's nineteen stretches over tie boxes, inverters' boxes, lengthwise edges and gate rows' ends, drawn uncertain until then, were re-read and drawn firm by `eof` run 83 (2026-11-30; AMB-033; on seven boxes as wide as W continuity rests on the clean shot's protected centre, no pad and no hole), so the equation is firm; no pad, arm or contact of W was found on the way, and the scan line counter's L3 is the inverter's only load found. One name since the refresh of 2026-11-30: until then the inverter's output and W's lower piece had labels of their own, listed at the end of this file. **The lines on their metal** (`ur` run 3, 2026-12-12): `c4l_l3`'s x 3794-3808 is the line's east place and the step at y 6674-6698 the cell's own diagonal in `c4l3`; it ends rounded at y ~8504 in the channel. `sl_l3`'s metal runs from the pad (3757,6410) down the L2 position through the four rows of `c4l` without a contact, steps east in the channel (y 8530-8550) onto L3's place and ends in `sl0` on the pad of that row's contact (3785,10679) |
| `rst_b` (the wire once labelled sl_gab) | the pass-gate line of the 5-bit counter `sl`: the gates of the pass transistors between each bit's `_m` and the cell's node b, which is vss (`mra` run 7), so the line pulls every `_m` of the counter to vss. **It is the reset copy `rst_b`, and so is `cdp2_w6845`** (`notes/blocks/eof.md`, "Run 120", 2026-12-07: from `ur`'s contact (3968,6520) by two poly rows, a column, a thin metal y 6717 and a row onto `busl`'s end pad (6189,6716), with `lc1`'s metal of `rst_b` joining the thin metal at a T (5300,6717); aliases in `trace/eof.txt`, kept by the refresh of 2026-12-10 because the net also holds `cdp2_w6845s` through `cdp2`'s `?M`, though the three other names share one firm piece: the journal of that date). Its poly comes from the east along y 6520, ending on a contact at (4087,11005). **The 4-bit counter `c4l`'s line is the reset copy `rst_c`** (it had a name of its own until the refresh of 2026-12-10: Former names): its thin metal runs at x 4077-4091 from a pad (4083,6327) in `tl3`'s strip, shifts 11 px east at y ~6602, and the pad's poly row runs east through `tl4`'s strip to the pad (4929,6323) of the thin metal that clears `tl5`'s latch c (`notes/blocks/tl3.md`, run 11); that thin metal x 4929 turns east below the pad and runs along y 6371 to a pad (5711,6370), from which a metal goes south on x 5713 to `lc1`'s gate 7 (`notes/blocks/eof.md`, "Run 99", piece `c4929`; firm, one corner with a single bar across it, the block's Ambiguity 313). So the reset pulls `_m` of each bit of `c4l` and `sl` to vss, as `rst_cnt` does in the mid-right counters (this row was headed `sl_gab`: old name, renamed by the refresh of 2026-12-17) |
| `rst_cnt` | **the reset's copy for the mid-right counters and the RA latches**: `rst_cnt` = NOT `lc1_w7990`, `lc1_w7990` = NOT `rst_c` (both firm): `rst_c` two inverters later, the second a strong one (gate 9 of the left-centre gate column: pull-down 131/21, load 68/40), so in `rst`'s sense: high while the RES and LPSTB pins are both low, low otherwise (`notes/blocks/eof.md`, run 81, piece `gab`, 2026-11-30; firm, no uncertain item; AMB-017 resolved). **Its way**: from `lc2`'s pad (5127,8080), gate 9's output, the metal `lc1` called V5 runs north (x 5126, y 7911, x 5256, y 7565, x 5341) to a plain corner (5341,6849); a thin metal east along y 6849 to an end pad (5668,6847); a poly row under eight metals to `busl`'s end pad (6146,6847); a metal y 6848 to `cdp2`'s pad (7335,6845); round `cdp2`'s pad (7987,6845) in a U (y 6888) and east through channel 2 to a poly column x 11050, which by an L corner (11050,7211) is the west end of `wl`'s band H4 (`notes/blocks/busl.md`, pieces `ye`, `hb`, 2026-11-24; no uncertain item). **Its loads**: the gate line x 12902 of the reset transistors of all 19 bits of `hc`, `rc` and `hsw` (each between `_m` and vss: the cell's node b is vss, `mra` run 7, 2026-12-10), fed from the top by H4; and the line y 4354 through the five `ral` cells, where it gates one of the two pull-downs of each cell's NOR (`ral_n1_s#` = NOR(`ral_a_s#`, `rst_cnt`)), so a high level sets that RA output high (the cells only read it: from `wl`'s contact (11392,7210) on H4 north along x 11396 / 11242, through the cross-under at x 11243-11694, east along y 4287 and a poly L into the band; `trace/ral.txt`, firm). Outside reset it is low: the RA force is off and the counters' reset transistors do not conduct. Named by the refresh of 2026-11-30 after `rst_ma`; until then it was named for where it is, as the counters' gate line, and gate 9's output carried `lc2`'s own label (both are listed at the end of this file). The lines of the same kind in the left array are other nets: the 4-bit counter's is `rst_c` itself, the same signal two inverters earlier (`eof` run 99), the 5-bit counter's is `sl_gab` (old name), one net with `rst_b` (`eof` run 120; `notes/blocks/ur.md`) |
| `cnt_l2_a`, `cnt_l2_b`, `cnt_l2_c` | three pieces of the metal line L2 that passes through the rows without a contact |
| `cnt_la_b`, `cnt_la_c` | three pieces of the metal x 12285 through the rows. `cnt_la_a` is an alias of `rc0_q_buf` (`mra` run 9, 2026-12-11: an arm of metal at the top of row r10 joins it to the head of that row's line C; re-read item R8) and feeds an inverter west of the counters; `cnt_la_b` and `cnt_la_c` touch nothing (`cnt_la_a`: old name, now `rc0_q_buf`; refresh of 2026-12-17) |
| `c4l_la`, `sl_la` | the two pieces of the same line (line A, here x 3469-3487) in the left array, one over the rows of `c4l` and one over `sl4`-`sl1` (`ur` run 2, 2026-12-12): both touch nothing; none over `sl0` |
| `sl_l2` | the piece of the metal line on the L2 position over the rows `sl4`-`sl1` of the left array (`ur` run 3, 2026-12-12): free ends at y ~8577 and y ~10500, no contact; touches nothing, like `cnt_l2_a`..`c` (in the rows of `c4l` the L2 position carries `sl_l3`) |
| `rc0_q_buf_n` (the wire once labelled cnt_la_a_n) | NOT `cnt_la_a` (old name), that is NOT `rc0_q_buf` (the row counter's bit 0, slave side; `mra` run 9); leaves north (this row was headed `cnt_la_a_n`: old name, renamed by the refresh of 2026-12-17) |
| `r4_b0_q` (the line west of the right datapath, once labelled `cnt_bus_a` and `cnt_bus_b`: old names) | **one net since `mra` run 12 (2026-12-12).** The poly on track B (y 9222-9240) of the channel between the mid-right counters' rows r3 and r4 comes from the west (`wl`'s contact (11655,9228)), steps up one track under the vss rail x 12696-12744 and runs on east on track A (y 9178-9196) into the wiring channel (`mrach`, to (13425,9406)): read as two straight lines until then (`notes/blocks/mra.md`, "Run 12", U). **Identified 2026-12-19 (`rdp2` run 2, piece `cb`): it is `r4_b0_q`, the output of R4's bit 0** (no uncertain item): east of x 13425 the poly climbs a staircase, runs north under two supply metals to a pad (13670,9143), and the pad's metal is the strap of the latch `r4_b0` run on south. It runs from the datapath channel 3 to the upper right datapath. **It is also the thin metal x 6817 of `tc1`'s gate columns** (`busl` run 18, piece `yb`, 2026-11-24: from `bw`'s pad (7466,7343) north on x 7468, west along y 6718 to a pad (6538,6717) and a poly column onto `tc2`'s pad (6533,6152); firm; renamed by the refresh of 2026-11-24, former name `tc1_m6817`), so `tc1_o2950` = NOT `r4_b0_q` |
| `r7_b0_q` (the line west of the right datapath, once labelled `cnt_bus_c`: old name) | the poly on track C (y 9266-9284) of the channel between the mid-right counters' rows r3 and r4, west of the vss rail x 12696-12744: under that rail it steps up to track B (y 9222-9240) and runs on east into the wiring channel (`mrach`, to (13425,9447)). **It was read as `ck_a` from 2026-11-24 to 2026-12-12**, because track C was drawn straight through to the contacts (12784,9275) and (13021,9276) of `ck_a`'s strap; the poly from the west ends under the rail and does not reach that strap (`notes/blocks/mra.md`, "Run 12", U). In the west it is `wl`'s metal mC from the contact (11608,9272), `bw`'s line to the pad (7419,7387), `busl`'s piece `ya` (the thin metal north on x 7424 and west along y 6762 to the pad (6491,6759)), a poly column onto the wire `tc1` called p4308, `tc2`'s nest and a pad of `tl6` (6317,5000): **`tc1_o4280` = NOT `r7_b0_q`**. **Identified 2026-12-19 (`rdp2` run 2, piece `cc`): it is `r7_b0_q`, the output of R7's bit 0** (no uncertain item): east of x 13425 the poly runs through the nest to a pad (13717,9103) at the foot of the thin through line x 13714 (the wire `rdp2` called t13714), which runs north over R4's and R6's bit-0 cells without a contact and is bridged to the strap of the latch `r7_b0` at y 7381-7399 |

## Row address selector (`notes/blocks/ras.md`)

Eleven pass transistors between the scan line counter and five output nodes.

| Name | What it is |
|---|---|
| `ras_o#` | output bit # of the selector (# = 0-4). Expected to be the row address that goes to pin RA#; not yet followed to the pad |
| `ras_straight` | NOT `ras_shift` (made in the island `tc1`): gate line (left poly band) of the five pass transistors `sl`# to `ras_o`# |
| `ras_shift`, `ras_shift_n` | the mode line and its inverse: `ras_shift` = `r8_b1_q` AND `r8_b0_q`, R8's bits 1 and 0 (the interlace field: both set = interlace sync and video), made by a NAND and an inverter below R8's row (`notes/blocks/shm.md`). Gate line (right poly band) of the four pass transistors `sl`# to `ras_o`(#+1), and input of the island `tc1` |
| `ras_o0_alt1`, `ras_o0_alt2` | the two sources of `ras_o0` when `ras_shift` is high: `alt1` when R9's bit 0 is set, `alt2` when it is clear. `ras_o0_alt1` = `rc0_n` XOR `fld_y_b` (`notes/blocks/fld.md`). `alt2` runs from its pad (6928,4786) on a poly row west through the crossing field to a pad (6447,4786) and on west in metal past x 6400 (`notes/blocks/tc2.md`); not followed further (follower: end (6059,4876)) |
| `ras_o0_sel1`, `ras_o0_sel2` | made in the island `tc1`: `sel1` = `ras_shift` AND R9 bit 0, `sel2` = `ras_shift` AND NOT R9 bit 0. Gates of the pass transistors from `ras_o0_alt1` and `ras_o0_alt2` to `ras_o0`, and of the island's own AND-OR |
| `rax_o#` | output of the unit that takes selector output `ras_o`# (# = 0-4): pulled to VSS by a transistor gated by `ras_o`#; with the unit's load (`trace/tc2.txt`, piece 8: gate tied to the output, on the VCC rail x 8117-8163) NOT `ras_o`#, the complement of the row address (firm: the pad's buried contact on the output box re-read 2026-12-22, `notes/blocks/rax.md`, run 2). Each runs from its unit's pad at x 7836 through the nest of metals, along a line of the central datapath's channel 1 (the comparator's through track: `cdp2_trk_s7` (old name) is `rax_o0` ... `cdp2_trk_s3` (old name) is `rax_o4`), north along x 10981-11154, under the supply metal at y 4331-4500 and east to the logic in front of the RA pad drivers (`notes/blocks/rab.md`) |

## Row counter clock generator and step

| Name | What it is |
|---|---|
| `rc_stepreq_n` | request to step the row counter, active low. Made by a three-input NOR in the top-left logic |
| `rc_step` | NOR(`rst_rc`, `rc_stepreq_n`): the step pulse. The row counter's masters load while it is high |
| `rc_step_n` | NOT `rc_step` |
| `rc_ck_m_n`, `rc_ck_m_dly` | NOT `rc_ck_m`, and `rc_ck_m` delayed by two inverters; `rc_ck_s` = NOR(`rc_ck_m_dly`, `rc_step`) |
| `rc_ck_s_n`, `rc_ck_s_dly` | the same for `rc_ck_s`; `rc_ck_m` = NOR(`rc_step_n`, `rc_ck_s_dly`) |
| `rcs_in1`, `rcs_in2`, `rcs_in3` | the three inputs of the NOR that makes `rc_stepreq_n`. `rcs_in2` = NOR(`rcs_w2`, `rcs_e4`), `rcs_in3` = NOR(`rcs_e3`, `rcs_e4`). `rcs_in1` = NOT `rcs_mv` (`notes/blocks/tl3.md`, run 8; until then read as NOR(`rcs_mu`, `rcs_mv`)): it comes from the middle cluster by the bus field at x 4279 |
| `rcs_w2`, `rcs_c1`, `rcs_b1` | `rcs_w2` = NOT `rcs_c1`; `rcs_c1` = NOR(`rcs_a2`, `rcs_b1`); `rcs_b1` = NOR(`rcs_x1`, `rcs_a2`, `rcs_u3425`); since `tla` run 5 (2026-11-28) `rcs_b1` and `rcs_u3425` are drawn as a cross-coupled pair (**firm** since `eof` run 83, 2026-11-30; the `rcs_u#` row). The second gate of `rcs_u3425`'s unit is a vertical poly x 2950-2968, y 3447-3547, under the west edge of the VSS rail R3 (its diffusion link firm since `tla` run 5), on which no connection had been found until that run: its bottom end turns west as a foot (seen in both metal shots) onto the tie box of `rcs_b1`'s load plate arm. The foot through the box's east outline was one `?P` until it was re-read and drawn firm (`notes/blocks/eof.md`, "Run 83", piece `fb`; AMB-022 resolved), so the gate is `rcs_b1` and `rcs_u3425` = NOR(`rcs_bc3460`, `rcs_b1`); the label the gate had while it had no feed is listed at the end of this file |
| `rcs_cond_n` | NOR(`rcs_in2`, `rcs_in3`) = `rcs_e4` OR (`rcs_e3` AND `rcs_a2`): the step condition inverted (called m2 in the block notes) |
| `rcs_cond` | NOR(`rcs_cond_n`, `tl3_w3982`): the row counter's step condition apart from `rcs_in1`, held low while `tl3_w3982` is high (the second pull-down is the band `tla` had as a pass transistor: `notes/blocks/tl2.md`, run 4, AMB-009). On bus line A's piece A3; first gate of the series pair in `rcs_n4200`, and the input of the inverter that drives `rcs_cond_inv` **`tl3_w3982`'s driver is traced** (`notes/blocks/eof.md`, piece `d3982`, 2026-11-19): `tl3_w3982` = NOT `eof_w8298`, the third of three inverters in series from latch D's lower node (`lc1_w7928`), so `tl3_w3982` is NOT `lc1_w7928` three gates later |
| `rcs_cond_inv` | NOT `rcs_cond`: the output of an inverter between R2 and R3 at y 4005-4145 (its node, once named `tl2`'s w4080, joins it through the load's tie, read at its own place and firm since `tl2` run 6), on a poly row y 4011-4030, a metal x 3042 and two poly pads; gate of the lower pull-down of `rcs_bd3330`'s unit, so that the pair `rcs_n4200` / `rcs_bd3330` is a latch for `rcs_cond` that is open while `clk_tl` is high. **Not a latch node**, as its first name said and as `tla` first read it: the buried contact of AMB-009 is not there (`notes/blocks/tl2.md`, run 4); renamed by the refresh of 2026-11-29, as `tl2` run 6 proposed |
| `rcs_e3`, `rcs_e4`, `rcs_a2`, `rcs_x1` | inputs of the step logic. **`rcs_e3` = NOT `bd1_n2`**, R4's match as latched by `bd1` (`notes/blocks/tl4.md`, eighth run: the inverter at (4400-4967, 3781-3911) of the right cluster drives `tla`'s bus line E by the track x 4496 and the sixth bus line y 2728; its input, the row y 3850, is `tl5`'s south bus line x 5412, drawn from there south and east to the latch's output by `eof`'s pieces `n2n`, `n2w` and `busl`'s piece `n2`, 2026-11-19, with no uncertain item on the join; the equation is marked for the latch's load tie and an item at the inverter); `rcs_a2` is **not identified**. `rcs_x1` is one of three inputs of `rcs_n4200` = NOT((`clk_tl` AND `rcs_cond`) OR `rcs_x1` OR `rcs_bd3330`) (`tl2`'s run 3: the gate row `tla` had drawn as one poly on `rcs_x1` is two). `rcs_e4` gates everything except `rcs_in1`; it is a long control line (17,000 px, five gate loads) that runs beside `res_b` and `lpstb_b`. Its driver is in the west column of the first cluster: `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), at (2607,4890) (`notes/blocks/tl1.md`; **firm** since `eof` run 82, 2026-11-30); its second input's row in the cluster's foot is the south end of the middle cluster's thin metal x 3948-3962, whose north end is the load plate of `tl3_e3550` = NOR(`rcs_mu`, `tc2_o5175`), R9's match AND NOT `tc2_o5175` (row `tl3_e#`); `rcs_x1` clears five latches (latch C too); `tl1_w4678` is the output of two latches in series (open on `rst_ck` low-and-`ck_out`-low, then on `rst_ck` high; data `rcs_mn3852`; cleared by `rcs_x1`). **`rcs_x1` = NOT `lc1_w7170`** (`notes/blocks/eof.md`, piece `x1`): `tl5`'s bus line x 5107 ends on a pad (5105,6761) of `lc1`'s metal M_a, the output of the gate column's separate inverter (`rcs_x1`, an alias); its input arrives from `lc2`'s strip on a thin metal |
| `rcs_u#` | output of a unit of the step logic cluster that has no better name yet, by the y of its buried contact (`rcs_u3288` = NOR(`rc_l3`, `rcs_bd3330`), where `rcs_bd3330` is the node of the AND-OR-INVERT unit below `rcs_n4200`'s, NOT(`rcs_n4200` OR (`clk_tl` AND `rcs_cond_inv`)), cross-coupled with `rcs_n4200` through that unit's load tie (read at its own place and firm since `tl2` run 6): `notes/blocks/tl2.md`, run 3; `rcs_u3425` = NOR(`rcs_bc3460`, `rcs_b1`) since `tla` run 5 (2026-11-28; marked: the second gate's feed is drawn through one `?P`, the `rcs_iso#` row), a cross-coupled pair with `rcs_b1`, whose third input it is; read until then as NOT `rcs_bc3460` = `rcs_e3` OR `rcs_e4` OR `tl5_w4937` OR `clk_tl`, which it is while `rcs_b1` is low: `rcs_bc3460` is a four-input NOR, two pull-downs in `tla`'s unit at y 3892 and two in the unit above it, `notes/blocks/tl2.md`, run 3) |
| `rcs_n#` | output of an AND-OR-INVERT unit of the first cluster (`rcs_n4200` = NOT(`rcs_cond` AND `clk_tl` OR `rcs_x1` OR `rcs_bd3330`), the last through a load's tie, firm since `tl2` run 6: `notes/blocks/tl2.md`, runs 3 and 6); leaves on a metal strap x 2845-2885 |
| `rcs_ba#`, `rcs_bb#`, `rcs_bc#`, `rcs_bd#`, `rcs_be#`, `rcs_bf#`, `rcs_bg#` | a piece of bus line A-G beside the first cluster (x 3090-3380) whose driver was not known when it was named, by the y of its top end. Found since: `rcs_bc3460` = NOR(`rcs_e3`, `rcs_e4`, `tl5_w4937`, `clk_tl`); `rcs_bd3330` = NOT(`rcs_n4200` OR (`clk_tl` AND `rcs_cond_inv`)) (`notes/blocks/tl2.md`, run 3) |
| `rcs_bp#`, `rcs_bq#`, `rcs_br#`, `rcs_bs#`, `rcs_bt#`, `rcs_bu#`, `rcs_bv#` | the same for the second bus field (x 4140-4420; tracks P-V at x 4148, 4192, 4235, 4279, 4322, 4365, 4409) |
| `amr_oa_c#`, `amr_ob_c#` | the two vertical metals of `amr`'s slice in column # (c1 x 11880, c2 12270, c3 12660; c0's two are drawn in `trace/bust.txt` and carry the bus names `db_b4` / `c4l0`), named before the slice was traced. Inner (`oa`, x 11916 + 390(#-1)): **a data bus bit** (bits 5, 6, 7), written into R3 bits 5-7 on `wr_r3`. Outer (`ob`, x 12001 + ...): **an input**, the bit that R3's bit is compared with (aliases of `c4l1`, `c4l2`; c3's is `c4l3`, which west of `cdp1` is fed from the row y 4635, not `ra_eq_r9`: `notes/blocks/r9m.md`, correction). To bus lines y 5047/5135/5177 and 4657/4696/4742 (`notes/blocks/amr.md`) |
| `tc2_o5175` | the bundle's line 3: track P's lower piece (x 4148, y 3371-3596, contact (4148,3588) with a poly west into the middle cluster), the stub at y 3376, metal up x 4194, west along y 2641 / 2599, the pad (4912,2641), a poly stepping down to the pad (5405,2681), metal along y 2685 and down x 5848 to (5845,5045). Driven by `tc2_o5175` (joined by `tl6`, contact (5845,5043)) |
| `sl_eq_r5_n` | the metal from the pad (5400,2596) (whose poly goes north at x 5175, not followed) east along y 2599, down x 6022, across the crossing field to the pad (7855,4676) and the row y 4676, which turns south near x 8190 at `cdp1`'s west edge. Drawn on in `trace/tc2.txt` (piece 13): south along x 8186, east along y 4717 to the pad (8246,4716), a metal east and south to the pad (8290,4850), a poly east to (8352,4850), where it ends in a box read as a buried contact onto a diffusion at `cdp1`'s west edge. **That diffusion is the output node of an inverter (`trace/eof.txt`, piece `r5inv`): `sl_eq_r5_n` = NOT `sl_eq_r5`, R5's match inverted.** West of the pad (5400,2596) its poly runs on along y 2551 to `tl4`'s bus line 1 and by a cross-under at x 3606-3800 to `tl2`'s metal (piece `r5w`): `sl_eq_r5_n` are aliases of it in `trace/eof.txt`; it leaves the top-left strips north at (2493-2508,2500), loads not found. It does not become a line of `cdp1`'s channel |
| `rcs_mu`, `rcs_mv` | two bus pieces of the second bus field (x 4192), once read as the two inputs of the NOR that makes `rcs_in1`. **Since `tl3`'s run 8 only `rcs_mv` is an input of `rcs_in1`** (`rcs_in1` = NOT `rcs_mv`): the transistor under gate `rcs_mu` pulls down `rcs_mn3852` (the column `tla` drew from it to `rcs_in1`'s node is field for 70 px). `rcs_mu` = NOT `ra_eq_r9` (an inverter at y 3413; firm since `tla` run 2, 2026-11-28, which drew its load), an input of `rcs_mn3852` and of `tl3_e3550`; `rcs_mv` = NOR(`tl3_w4546`, `tl3_e4852`): a NOR under the middle cluster's east rail at y 4345-4514 drives its track by a contact (4193,4420) (`notes/blocks/tl3.md`, run 7; the 10 px link at the output box is firm since run 18); the poly of the track's south pad (4192,4743) goes on east across (4250,4744). **`rcs_mv` also leaves the top-left logic south** (`busl` run 11, piece `fc`; no uncertain item): `tl6`'s poly column x 6237 runs on to a pad (6232,6911), a metal east and south (x 7208), a poly column between two pads, a diagonal and the tracks x 7036 and x 6971 down the left bus field and out of it at (6971,15000), with no tap; its loads south of there are not read |
| `rcs_mn#` | output of a unit of the middle cluster, by the y of its output. `rcs_mn3852` = NOR(`tl3_e3712`, `rcs_in1`, `rcs_mu`) (`notes/blocks/tl3.md`, runs 7 and 8): the third pull-down is the transistor under gate `rcs_mu` at (4081,3940), which `tla` had on `rcs_in1`; its drain goes west under the VSS rail as a diffusion band y 3966-3984 and north under the thin metal x 3948-3962 to this unit's load strip. So `rcs_mn3852` = `tc2_o5175` AND `rcs_mv` AND R9's match. It leaves north on the bus piece x 4233 to y 2852 |
| `r3_hi_zero` (the wire once labelled rcs_thin_e) | **R3's bits 4-7 all zero**: `r3_hi_zero` = NOR(`r3_b4_q`, `r3_b5_q`, `r3_b6_q`, `r3_b7_q`) (firm; `notes/blocks/amr.md`, run 2, 2026-12-12; named by the refresh of 2026-12-17). Where it runs: thin metal E of the first cluster (x 2903-2923, y 2986-5400 and on south to about y 6036), over the east loads. Its north end is found: west along y 2986, north at x 2696 to a contact (2695,2768), poly west along y 2768, contact (2326,2768), metal x 2326 south to contacts (2326,3243) and (2326,3333). There it is the **select** of the mux unit `tla_w3417` and the input of the inverter `tla_w3505`. Its south end runs on to a pad with a contact (2913,6327), and a poly row leaves it east along y 6316-6337, across `tl2`'s strip and on in `tl3`'s to a pad with a contact (3973,6329), whose metal runs south to `ur`'s pad (3968,6410); that pad's poly leaves east along y 6402-6422. **That poly is drawn end to end** (`notes/blocks/busl.md`, piece `yc`, 2026-11-24; no uncertain item): 7,700 px east by three poly rows and two metals (the third line of `cdp2`'s channel 2 among them; pads (4972,6457), (5669,6457), (6188,6457), (7490,6457), (11066,6457), (11352,6455); no tap) to a buried-contact box (11703,6556) on a diffusion band along the foot of `amr`'s slices, drawn by no package. **The band is traced** (`notes/blocks/amr.md`, "Run 2", 2026-12-12; firm, no uncertain item): it is the output of a NOR with one pull-down per slice of `amr`, so `rcs_thin_e` = NOR(`r3_b4_q`, `r3_b5_q`, `r3_b6_q`, `r3_b7_q`): high when R3's bits 4-7 are all zero (a name for what it is is left to the refresh). It is not the 5-bit counter's L3 line, as `ur` had drawn it (`notes/blocks/tl3.md`, run 11) (this row was headed `rcs_thin_e`: old name, renamed by the refresh of 2026-12-17) |
| `tl1_w#` | a wire of the westmost strip of the top-left logic (`notes/blocks/tl1.md`), by the y of its defining contact or poly row. `tl1_w3636` = NOR(`rst_ck`, `ck_out`) (unit at y 3558-3742, output on the metal x 2283 to gates of the two units below); `tl1_w4243` = NOT `tl1_w4287` (inverter at y 4215-4345; the first latch's output and the second latch's data); `tl1_w4678` (= NOT(`rcs_x1` OR `rst_ck` AND `tl1_w4360` OR `tl1_w4703`), the unit at y 4590-4800; a buried contact puts it on a poly L to the NOR) and `tl3_e3550` (metal x 2370 from the row y 5460 under the foot, which comes from the east) are the two inputs of the NOR that drives `rcs_e4`; `rcs_mn3852`, `ck_out`, `rst_ck` enter on the poly rows y 2857, 2812, 2899 from the east; `rcs_x1` is the metal x 2457 (y 4012-5372) with the row y 5372 under the foot, and the gate of one pull-down in each of the units at y 3982 and y 4590; `tl1_w4070` = NOT(`rcs_x1` OR `tl1_w3636` AND `tl1_w3752` OR `tl1_w4287`) is the unit at y 3982-4215, a copy of the one at y 4590, and with `tl1_w4287` = NOT(`rcs_mn3852` AND `tl1_w3636` OR `tl1_w4070`) (y 3732-3982) the first latch; `tl1_w4360` = NOT `tl1_w4243` and `tl1_w3752` = NOT `rcs_mn3852` are the south and north pieces of the thin metal x 2557-2573 over the west column, each from the output of the inverter of the unit above (y 4345 and y 3737) to the second series gate of the unit below; `tl1_w4703` (= NOT(`tl1_w4243` AND `rst_ck` OR `tl1_w4678`), the other side of the second latch) and `tl1_w4287` are the two pieces of the thin metal x 2742, each from the load plate of the three-input gate of the unit above (y 4487 and y 3879) to the gate of the third pull-down of the unit below; the wire `tl1` called w4095 is `tl1_w4287` (one net through the tie of that plate, firm since `tl1` run 9; merged by the refresh of 2026-11-29); the west column of the small cluster (y 5690-6175) is a third latch of the same build (a second copy of the two units), open while `ck_out` is high: `tl1_w5706` = NOT `tl4_w4068` (the thin metal x 2557-2573, y 5697-6120), `tl1_w5841` = NOT(`tl4_w4068` AND `ck_out` OR `tl1_w6022`) (the thin metal x 2742, y 5829-6059), `tl1_w6022` = NOT(`tl1_w5978` OR `ck_out` AND `tl1_w5706` OR `tl1_w5841`) (the latch's output: metal x 2414 and the row y 6195 east out of the strip); `tl1_w5978` (pad (2326,5978), metal x 2326 on south) is its clear, and the common line of the MA output stages: the metal runs on to a pad (2326,7779), a poly row y 7770-7790 east to a pad (2697,7780) and a thin metal x 2690-2703 south, of which `rst_ma`'s pad is a tab (`tl1` run 6, 2026-11-29; one net with `rst_ma` through one uncertain stretch, an alias); **its driver is `rst_ma` = NOT `rst_n`** (run 7: the line is drawn on south past the pads of m1-m9 to `bl0`'s pad (2700,15999); `tl1_w5978` is an alias of `rst_ma`, which is what the extraction prints); `tl4_w4068`, its data, is a 4,700 px wire from a pad (2563,2550) at the top, by metal to (2197,3333) and by poly down the west side to the row y 5800; `tl1_w5936` (= NOT `tl2_w6070`, the third latch's output buffered by `tl2`'s two inverters) enters on the row y 6237 from the east and runs by the metal x 2500, the row y 5935 and a wire up the west margin (poly x 2094, metal x 1980, poly x 2137, metal x 2064: two cross-unders of the MA driver lines) to the poly along the strip's north edge (y 2506), which turns north out of the strip at x 2380; north of y 2790 only wiring: `tl4_w4068` leaves east by a metal from the pad (2826,2553), `ck_out` by a metal from the pad (2830,2811); `tl1_w2637` and `sl_eq_r5_n` are polys from the north (x 2455, x 2500) that turn into the rows y 2636 (to a pad (2827,2637) and a metal east) and y 2591 (east). Two wires of this strip have their own names since the refresh of 2026-11-30, both firm since `eof` run 82: the row y 2899 (this block's w3594: the enable of the two latches in series) is track A's signal, and the row y 5460 with the metal x 2370 (this block's w4937: the second input of the NOR that drives `rcs_e4`) is the output of the middle cluster's NOR on R9's match (row `tl3_e#`). The others: none identified |
| `tl2_w#` | a wire of the second strip of the top-left logic (`notes/blocks/tl2.md`), by the y of its defining strip or row. The wire `tl2` called w4260: the poly that is the gate of the load of `rcs_bd3330`'s unit and, by a vertical in the gap between thin metal E and R3 (x 2927-2947, y 4235-4300), the west gate of the third pull-down of `rcs_n4200`'s unit at (2970,4240); one net with `rcs_bd3330` across the load's tie (an alias until the refresh of 2026-11-29) (a buried-contact box at (2936,4315), read and drawn firm in run 6; Ambiguity 17 of the block notes), which makes the two units a cross-coupled pair. `rcs_cond_inv` = NOT `rcs_cond`: the node of the inverter between R2 and R3 at y 4005-4145 (box under thin metal E at (2915,4085)), aliased to `rcs_cond_inv` across its load's tie (run 4; the box at (2885,4130), read and drawn firm in run 6; Ambiguity 19). `tl2_w4452`: the node between the two series pull-downs of `rcs_bd3330`'s unit (gates `clk_tl` above it, `rcs_cond_inv` below), a diffusion under R3 at y 4425-4462. `tl2_w6070` = NOT `tl1_w6022`: the node between the two inverters of the small cluster's east half (drain strip y 6064-6084, buried contact (3053,6067), and the poly loop that is the gate of the inverter driving `tl1_w5936`). In the bus field east of the first cluster (run 2, wiring only): `tl5_w4937` is track F's upper piece (x 3326, y 2630-3732) with a row east along y 2639 from its top pad and a row west along y 3722 from its bottom pad, which is a gate of `rcs_bc3460` = NOR(`rcs_e3`, `rcs_e4`, `tl5_w4937`, `clk_tl`) at (3045,3722) (run 3); not identified. (Track F's lower piece, track G's lower piece and the U-shaped poly under track G carry tl3's names `tl3_w4546`, `tl3_w5025`, `tl3_w4373`: they are the far ends of tl3's rows.) The same run joined, on geometry without `?`, groups of names that are now aliases in `trace/tl2.txt`: `rcs_x1` (track I, x 3456: one signal that clears tl1's two latches and tl3's latch and is an input of `rcs_b1` and `rcs_n4200`), `rst_ck` = the wire `tl3` called w3722, `tl1_w2637` = the wire `tl3` called w3333, `rcs_a2` (so `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`)), `tl3_w3419` = the wire `tl3` called w3896; and where its rows meet tl3's at x 3533: `rcs_x1` (so `rcs_x1` also clears tl3's latch B and is an input of `tl3_w4243`), `tl3_w3982` = the wire `tl3` called w4290, `tl3_w3939` = the wire `tl3` called w4112, `tl3_w4373` = the wire `tl3` called w4503. `tl3_w3982` (not an alias: tl3's name kept for the whole net) is track F's middle piece (y 4278-4470), track J's lower piece (x 3499, y 3972-5374 and an arm east) and the rows y 4461 and y 4285; a poly under track A takes it to the gate of the pass transistor at (3046,4546), which `tla` had on `clk_tl` |
| `tl3_e#` | a wire of the middle cluster's east column (`notes/blocks/tl3.md`), by the y of its row or of its metal's corner: `tl3_e4243` = NOR(`rst_ck`, `rcs_mv`); `tl3_w4978` (latch B's enable) = NOR(`rst_ck`, `ck_out`); `rst_ck` is track A (x 4148, five gate pads) and the thin metal x 4105 north of it; **it is `rst_ck`** (run 9: the row of its south pad (4104,5633) is `tl4`'s row of `rst_ck`; an alias, with `tl4`'s `rst_ck`, the row of its pad (4146,4510) into `tl4`'s three-input NOR). The thin metal's north end is a pad (4103,2899) on the row y 2899, so **that row (the enable of `tl1`'s two latches and an input of `rcs_a2`; the wire `tl1` called w3594) is `rst_ck` too**: firm since `eof` run 82 (2026-11-30: the thin metal's six stretches over node boxes, drawn uncertain since run 10, were re-read and drawn firm; AMB-033), and one name since the refresh of that day. Latch C (y 4514-4970, the mirrored copy of `tl1_ua`, `tl1_ub`): `tl3_e4537` = NOT `tl3_e4635`; `tl3_e4720` = NOT(`tl3_e4635` AND `rst_ck` OR `tl3_e4852`); `tl3_e4852` = NOT(`rcs_x1` OR `rst_ck` AND `tl3_e4537` OR `tl3_e4720`): open while `rst_ck` is high, data `tl3_e4635` (from the east at (4250,4635)), clear `rcs_x1` (a metal x 4192 from the east at (4250,5895), with a second pad at (4192,5373) on the row y 5371 of `rcs_x1`: **the clear is `rcs_x1`**, run 9, an alias); the data's driver takes latch B's inverted output (the wire `tl3` called e5240 is `tl3_w5025`, by the row y 5415 across the foot), output `tl3_e4852` (track x 4236 to a row y 4460 west under the rail); the wire `tl3` called e4675 is the thin metal x 3908 on `tl3_e4720`'s load plate (aliased across the plate's tie; the two ties of latch C are firm since run 15, 2026-11-29); `rcs_mv` = NOR(`tl3_w4546`, `tl3_e4852`) (a NOR under the rail at y 4345-4514; `tl3_w4546` is a row from the east at (4250,4373), and is `tl3_w4546`, NOR 3's output, by the row y 5500 across the foot: run 9); `tl3_e3550` = NOR(`rcs_mu`, `tc2_o5175`) (the NOR under the rail at y 3450-3660; its only exit is its load plate, which carries the north end of the thin metal x 3948-3962; that metal runs the length of the east column between the rails, over the loads, from a pad (3930,3614) on the plate to a pad (3953,5458) on the row y 5458 in the cluster's foot (the wire `tl1` called w4937), so `tl3_e3550` is the second input of `rcs_e4`'s NOR: firm since `eof` run 82 (2026-11-30: the metal's six stretches over load-tie boxes, drawn uncertain since run 9, were re-read and drawn firm; AMB-032; the plate's tie firm since `tl3` run 17), and one name since the refresh of that day (the metal's two labels and `tl1`'s are listed at the end of this file); `tl3_e3712` = NOT `tc2_o5175` (the inverter at y 3655-3745), whose poly is the upper gate of `rcs_mn3852`'s unit; `rcs_mv` is a wire that only passes through the bus field (poly in at (4250,4915), a pad (4234,4918), metal x 4236 south and out at (4250,5766)). None identified |
| `tl3_w3373` | the top unit E1 of the middle cluster's east column (y 2950-3090, `notes/blocks/tl3.md`, run 8): `tl3_w3373` = NOT `ck_out`, an inverter under the east rail. Its node (once named `tl3`'s e3000) has its way out by its load plate, which is one poly with the row y 2957-2973 to the pad of latch A's enable: across the plate's tie (read at its own place and drawn firm in run 16, 2026-11-29; the two names merged by the refresh of 2026-11-29), so `tl3_w3373` = NOT `ck_out` (firm). The gate row comes from the east at (4250,3028), off the track x 4366 of `tl4`: the buffered clock (`tl4` runs 11-12, 2026-11-20; until then a net with five loads and no driver found) |
| `tl3_e4635` | `tl3_e4635` = NOT `tl3_w5025`: the inverter under the south end of the middle cluster's east rail (y 5180-5300, `notes/blocks/tl3.md`, run 8). Its output row leaves the strip east at (4250,5197) and ends on a pad (4278,5198) of a metal x 4279 whose north pad (4278,4636) is on the row of `tl3_e4635`, latch C's data: both pads measured, the track not drawn (it lies in `tl4`'s strip), hence `_u`. Its gate row, from the east at (4250,5240) (once named `tl3`'s e5240), is `tl3_w5025`, latch B's inverted output (`tl4`'s notes; merged by the refresh of 2026-11-29) |
| `tl4_w#` | a wire of the fourth strip of the top-left logic, the vertical control's right cluster (`notes/blocks/tl4.md`), by the y of its defining row or pad. A latch at y 3906-4390, a copy of `tl1`'s: `tl4_w4025` data (row y 4025, metal x 4452), `tl4_w4068` enable (metal x 4625; **its driver is the inverter below `lc2`'s latch C: `tl4_w4068` = NOT `lc2_w8822`, the inverse of the scan line step `lc_step` half a clock late**, marked only by the `?` tie of its driver's load, `lc2`'s copy of `tl5_inv` (AMB-026); the thin metal x 5967-5981 that brings it is firm over its five tie boxes since `eof` run 84, 2026-12-01: `notes/blocks/eof.md`, run 77, piece `s4068`, and "Run 84"), `rst_a` clear (metal x 4537), `tl4_w3928` = NOT `tl4_w4025`, `tl4_w4113` = NOT(`tl4_w4025` AND `tl4_w4068` OR `tl4_w4243`), `tl4_w4243` = NOT(`rst_a` OR `tl4_w4068` AND `tl4_w3928` OR `tl4_w4113`): the output, on the metal x 4494 south. Above it `tl4_w3113` = NOR(`tl3_e4243`, `tl4_w3178`) (unit at y 3012-3222, output north on the metal x 4408), and a second latch at y 3225-3765 with the same circuit, laid out by hand: data `tl3_e4243` (track x 4318), enable `clk_lc` (`tl5`'s latch a's enable: its row y 2976-2996 runs on west to the pad (4452,2985) of the track x 4452's north piece), clear `rst_a`, `tl4_w3245` = NOT `tl3_e4243` (metal x 4680-4707), `tl4_w3390` = NOT(`tl3_e4243` AND `clk_lc` OR `rst_a` OR `tl4_w3178`) (metal x 4851-4881), `tl4_w3178` = NOT(`tl4_w3245` AND `clk_lc` OR `tl4_w3390`): the output, on the track x 4410 to the NOR and `rcs_e3` = NOT `bd1_n2` (inverter at y 3781-3911, output north on the metal x 4496). Below the latch `tl4_w4545` = NOR(`tla_w3417`, `rst_ck`, `ck_out`) (unit at y 4410-4645; `rst_ck` a row from the west at y 4502, `ck_out` the track x 4362, output south on the metal x 4626). Below that a cross-coupled pair at y 4645-5000: `tl4_w4686` = NOT(`tl5_w3245` AND `ck_out` OR `tl4_w4850`) and `tl4_w4850` = NOT(`rst_a` OR `tl4_w4545` OR `tl4_w4686`); `tl5_w3245` from the north on the track x 4581, `tl4_w4850` out south on the track x 4581. Below that `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`) (unit at y 4990-5170, output on the track x 4625 south), its inverter, whose output is the latch's data `tl4_w4025` = NOT `tl4_w5068` (y 5175-5312, by the track x 4452), and a strong inverter on the latch's output, `c4l_l3` = NOT `tl4_w4243` (y 5297-5465), out on a poly row at y 5445-5465. Other sources and destinations not followed, except `tla_w3417` Seventh run (wiring only, `notes/blocks/tl4.md`): the wire `tl4` called w3070 is an alias of `tl3_e4243` (= NOR(`rst_ck`, `rcs_mv`): the track x 4318 leaves the strip west at (4250,4246)), so the second latch's data and the top NOR's gate 1 are `tl3`'s e3 output; `bd1_n2` (the input of the inverter `rcs_e3`) runs south by the track x 4279, a poly under the track x 4321 and the metal x 4538/4583 to the row y 5761 and is `bd1_n2` (alias); `ck_out` has the wire `tl3` called e5114 and `ck_out` as aliases (a pad (4366,5112) with a row west, and the row y 5675 east); `tl4_w5068` has the wire `tl5` called w5500, `c4l_l3` has `tc1`'s bus-fan line y 2554 (rows y 5500 and y 5457 east); `rcs_mv` passes through the strip (aliases `rcs_mv`); on the track x 4279 two more wires of `tl3`'s pass: `tl3_w5025` (the gate row y 5242 of `tl3`'s inverter, from a pad (4279,5265), a metal and the row y 5412, which leaves west again) and `tl3_e4635` (that inverter's output row y 5198, `tl3_e4635` in `trace/tl3.txt` and aliased here, up the metal y 4622-5214 to latch C's data row y 4633): so `tl3_e4635` = NOT `tl3_w5025`. Eighth run (the tracks' north ends and the bus lines y 2500-2740): the inverter's output is `rcs_e3` (renamed from its placeholder 2026-11-19; the inverter's output goes north on the track x 4496 and west on the sixth bus line to `tla`'s bus line E: `rcs_e3` = NOT `bd1_n2`); the wire `tl4` called w4718 is an alias of `tl5_w3245` = NOR(`tl5_w3550`, `tl5_w4160`) (the track x 4581 ends on a pad of `tl5`'s row y 2900); `ck_out` has the wire `tl3` called e3028 as an alias (the pad (4366,3030): `tl3_w3373` = NOT `ck_out`) and a second row west at y 2810; `tl3_e4243` has the wire `tl5` called w4458 (the enable of `tl5`'s latch c) and `tl4_w3113` has the wire `tl5` called w2855 as aliases (two pads and a metal each, to `tl5`'s rows y 2810 and y 2855); `sl_eq_r5_n` is the first of the six bus lines along the top of the strip (y 2512, to a pad (4908,2551) and a row east), source and loads not known. Ninth run (south of y 5790, wiring only): `rcs_x1` runs on into `tl5`'s bus line x 5107 (`tl3`'s metal of latch C's clear runs on along y 5895 to a pad (4629,5891) and `tl5`'s row y 5890, its bus line x 5107). `rst_a`, the clear, is the buffered reset NOR(`lpstb_b`, `res_b`) of `lc1`'s gate column (`notes/blocks/eof.md`, piece `x1`) |
| `lc1_w#` | a wire of the top strip of the left-centre logic (`notes/blocks/lc1.md`), by the y of its defining row or band. In the gate column x 4750-5100: `lc1_w7040` the poly row (y 7040, from the east) whose inverse is `lc_step`; `rcs_x1` = NOT `lc1_w7170` (input on the thin metal x 5038 from the south, output north on the metal x 5080); `rst` = NOR(`lpstb_b`, `res_b`) (two poly rows from the east); `rst_n` = NOT `rst` (on the metal x 5083, south); `rst_a`, `rst_b`, `rst_c` = NOT `rst_n`, three copies, each leaving east on its own poly row; `lc1_w7990` = NOT `rst_c`, leaving south under the metal x 5083. `lc1_w7040` is followed back to gate cluster E in the same strip (row y 7953), where it is the output of the upper unit of a latch (`tl1_ub` turned 180 degrees): `lc1_w7040` = NOT(`rst_c` OR `ck_out` AND `lc1_w7862` OR `lc1_w7928`), with `rst_c` the clear, `ck_out` the enable (a metal from the north at x 6016, through the pad (6213,7908) and on south), `lc1_w7862` (thin metal x 6111) and `lc1_w7928` (thin metal x 5931) the two lines from the latch's lower unit in `lc2`; `rst` also leaves east on a poly row at y 7388; `rst_a` and `rst_b` leave north on the metals x 5125 and x 5299, `rst_c` south on the metal x 5476. In cluster E: `lc1_w7780` = NOT `lc1_w7733` (input from the poly row y 7561 by the metal x 6298; output east on the row y 7780 and south on the metal x 6297). **`lc1_w7733` is the output Na of `lc2`'s latch B** (`notes/blocks/eof.md`, run 78, piece `s7733`, 2026-11-30: the row y 7561 west to a pad (5537,7561), a metal south through a pad (5470,7866) onto `lc2`'s metal (5516,8067), no uncertain item; the wire `lc2` called w8341, one name since the refresh of 2026-11-30); it also gates the NOR that drives `ral_stb`. Joined by `eof`'s piece `x1` (2026-11-19): the second through line is `res_b` and the third through line is `lpstb_b` (aliases), so `rst` = NOR(`lpstb_b`, `res_b`) and its three buffered copies are copies of the reset; line X (the first through line of the left-centre strips) is `rst_a`; `rcs_x1` is `rcs_x1` |
| `tl5_w#` | a wire of the fifth strip of the top-left logic, the gate column east of the rail RB and its bus field (`notes/blocks/tl5.md`), by the y of its defining row or pad. Three latches, mirrored copies of `tl1`'s. Latch a (y 3343-3803): `rc_eq_r7` data (row y 3461, track x 5451), `clk_lc` enable (track x 5494, y 2984-3728, and a row east out of the strip at y 3722), `rst_a` clear (track x 5233, also latch b's clear), `tl5_w3364` = NOT `rc_eq_r7`, `tl5_w3550` = NOT(`rc_eq_r7` AND `clk_lc` OR `tl5_w3680`), `tl5_w3680` = NOT(`rst_a` OR `clk_lc` AND `tl5_w3364` OR `tl5_w3550`): the output, by the track x 5581 to latch b's data. Latch b (y 3820-4280): `tl4_w4068` enable (track x 5538), `tl5_w3841` = NOT `tl5_w3680`, `tl5_w4027` = NOT(`tl5_w3680` AND `tl4_w4068` OR `tl5_w4160`), `tl5_w4160` = NOT(`rst_a` OR `tl4_w4068` AND `tl5_w3841` OR `tl5_w4027`): the output, north on the track x 5625 to the NOR above the latches: `tl5_w3245` = NOR(`tl5_w4160`, `tl5_w3550`) (unit at y 3142-3352, output north on the track x 5451). Latch c (y 4297-4757): `tcw_m6320` data (pad (5665,4395), track x 5667 from the north), `tl3_e4243` enable (track x 5407), `rst_c` clear (track x 5494, y 3860 on south, and a row east out of the strip at y 3872), `tl5_w4318` = NOT `tcw_m6320`, `tl5_w4503` = NOT(`tcw_m6320` AND `tl3_e4243` OR `tcw_c`) and `tcw_c` = NOT(`rst_c` OR `tl3_e4243` AND `tl5_w4318` OR `tl5_w4503`), both out east along y 4590 and y 4633. Below it two inverters: `ras_o0_alt2` = NOT `tl5_w4503` (y 4786-4912; both rows leave east) and `tl5_w4937` = NOT `tl4_w4068` (y 4916-5042; output on the track x 5407 south, the row y 5237 west, the thin metal x 5038 north over the whole column and the row y 2685 west out of the strip). Eight rows cross the west edge at y 2685-2985 to the tracks' north pads: `tl5_w4937`, `rc_l3` (track x 5364, y 2722-6114: the output of the strong inverter at the top of the column, y 3040-3156, `rc_l3` = NOT `tl4_w3113`), `tl4_w4068`, `tl3_e4243`, `tl4_w3113` (track x 5581, y 2843-3125: that inverter's input), `tl5_w3245`, `rst_a` (its track runs on south to y 6113), `clk_lc`. South of the column (wiring only, no device): `rst_c` leaves west in metal at y 5982, `rst_a`, `rc_l3` and `rc_eq_r7` go south in the poly bus (x 5150, 5365, 5453 at y 6350); `c4l_l3`, `tl4_w5068`, `tc1_o3527` are three rows from the east edge (y 4520, 4437, 4480) taken down the tracks x 5581, 5625, 5667 to rows that leave west at y 5457, 5500, 5544; `rst_ck` and `ck_out` rows from the west edge to pads on the east edge at (5666,5632) and (5667,6150); `rcs_mv` a row from the west edge that leaves east at y 6238; `bd1_n2`, `rcs_x1`, `tl3_w3982` rows from the west edge that turn south into the poly bus (x 5412, 5107, 5063 at y 6350). the wire `tl5` called w3982 is an alias of `tl4_w4068` (one net: the row y 2767 runs on to a pad (4910,2767) whose metal is `tl4`'s track x 4625; the extraction prints `tl4_w4068`); `rst_a` is an alias of `rst_a` (the row y 2940 runs on west to the north pad (4537,2940) of `tl4`'s track x 4537); `tcw_m6320` comes from the east edge along y 3659. The other sources and destinations beyond the strip not followed. line X (the first through line of the left-centre strips) is `rst_a`, a buffered copy of NOR(`lpstb_b`, `res_b`): the reset (`notes/blocks/eof.md`, piece `x1`); `tl3_w3982` runs on south past y 6880 beside `lc1`'s metal M_a **Two of its wires reach the first cluster through strips 3 and 2** (`tl3` run 12, firm; renamed at the refresh of 2026-11-20): `tl5_w4937` = NOT `tl4_w4068` runs by `tl4`'s bus line 4, the row y 2639 and `tl2`'s track F (x 3326, y 2630-3732; the wire `tl2` called w3722) to a gate of `rcs_bc3460`; `rc_l3` = NOT `tl4_w3113` by `tl4`'s bus line 5, the row y 2683 and track I's upper piece (y 2674-3256; `tla`'s input g3245) to a gate of `rcs_u3288` |
| `tr1_w#` | a wire of the first part of the top-right logic rows (`notes/blocks/tr1.md`), by the x of its defining poly in the gate row y 3650-3980. Inverter A (x 11940-12065): `cdp4_w10808` its input (poly x 11994-12016 from the north; `cdp4`'s tap, firm; former name `tr1_w12005`), `tr1_w11960` = NOT `cdp4_w10808` its output (poly x 11950-11972 north from the buried contact (11966,3688), not followed past y 3650). The load's gate tie to the output is marked uncertain. Gate B (x 12065-12200): `c4l_l3` its input (poly x 12124-12146 from the north; **the 4-bit counter's line L3 since `eof` run 93**, piece `c4l3s`, 2026-12-05: the column runs north under seven metals without a contact to a pad (12130,3244), a thin metal west, a poly row under the wide band and the leg x 11241 of the bus line y 2554; firm for the wire; former name `tr1_w12135`), `tr1_w12090` = NOT `c4l_l3` its output (poly x 12080-12102 north from the buried contact (12096,3688)), load tie uncertain likewise. Gate C (x 12195-12330): `rst_lat` its input (poly x 12254-12276 from the north; `cdp4`'s tap, firm; former name `tr1_w12265`), `tr1_w12220` = NOT `rst_lat` its output (poly x 12210-12232 north from the buried contact (12226,3688)), load tie uncertain likewise. **Since `eof` run 101 (2026-12-05) the three outputs are drawn on from their ports** along three metal tracks of the field north of the row (firm for the wires; `notes/blocks/eof.md`, "Run 101"): `tr1_w12220` is both enables of the row's second cell (track y 3420), `tr1_w12090` its data and a column at the place of the first cell's data (tracks y 3550 and y 3463), `tr1_w11960` two columns at the place of the first cell's enables (track y 3463) |
| `lc2_w#` | a wire of the left-centre middle strip (`notes/blocks/lc2.md`), by the y of its pad or defining row. Latch B (x 5590-5895, y 8055-8560, `tl1`'s latch upside down): enable `clk_lc` (metal x 5560, pads (5558,8169), (5558,8386), north into `lc1`: the wire this block called w8169, **one net with latch C's enable, NOT `ck_out`, and with the enable of `tl5`'s latch a** by `eof` run 79, 2026-11-30, piece `en`, no uncertain item; one name since the refresh of that day), `eof_w16213` data (pad (5558,8450), metal south; **NOT `rst_lat`, since `eof` run 79**: the line is driven from its far end in the bottom-centre logic, not by the inverter south of latch B; this block's own label of it, w8450, and `lc3`'s, m5626, went at the refresh of 2026-12-01: Former names), `rst_c` clear (pad (5472,8254)), `lc2_w8532` = NOT `eof_w16213` (the cell's thin metal x 5624; firm), `lc1_w7733` = NOT(`eof_w16213` AND `clk_lc` OR `lc2_w8215`): output Na, pad (5514,8341) (the wire this block called w8341; named for its row in `lc1`, where it is the data of latch D's inverter and a gate of the NOR that drives `ral_stb`); `lc2_w8215` = NOT(`rst_c` OR `clk_lc` AND `lc2_w8532` OR `lc1_w7733`): Nb, not taken out (stub on its box). Latch C (x 5840-6275, y 8525-9030, latch B turned left-right): `clk_lc` enable (metal x 6167, pads (6168,8646), (6168,8862)), `tl3_w3982` data (pad (6214,8906)), `rst_c` clear (pad (6257,8731)), `lc2_w9005` = NOT `tl3_w3982` (the cell's thin metal x 6106), `lc2_w8822` = NOT(`tl3_w3982` AND `clk_lc` OR `lc2_w8688`): output Na, pad (6257,8822); `lc2_w8688` = NOT(`rst_c` OR `clk_lc` AND `lc2_w9005` OR `lc2_w8822`): Nb (box poly stub (6105,8688)). Run 3 (bus field east of the latches): the fifth corner-bundle line of `lc3` is `rst_c` (latch D's clear, by a cross-under and a metal; the extraction prints `rst_c`); `clk_lc` runs north out of the strip on the metal x 6168 and east on a branch y 8301; `tl3_w3982` comes from the north on the metal x 6471 (pad (6470,8127)); `lc2_w8083` the row of latch D's lower node `lc1_w7928` (y 8083, north out at x 6408; an alias: one net through the cell's `?` tie); `lc2_w8474` the poly from the pad (6341,8214) (row y 8474, then y 8514, then west along y 8643; ends not found); `rst_ck` a metal x 6431 from the north that turns east at y 8172. Run 4: the output of the inverter below latch C (pad (6168,9124)), NOT `lc2_w8822`, on the thin metal x 5967-5981 north through latches C and D into `lc1`, **where it runs on through cluster E and by two pads and the track x 5800 into the top-left logic: the net is `tl4_w4068`** (`notes/blocks/eof.md`, run 77; the metal's five stretches over tie boxes are firm since `eof` run 84, and this block's own label of the output, w9124, went at the refresh of 2026-12-01: Former names); the fifth corner-bundle line of `lc3` is `rst_c` (latch B's clear: `lc1`'s metal runs on to the pad; the extraction prints `rst_c`); `lc2_w8474` goes on west by a pad (5428,8648) in the run of a metal x 5429 (pads (5428,8516), (5429,8994); the last one's poly is the first gate row of the NOR). Run 5 (as corrected by review round 5, and by `eof` run 79, 2026-11-30): **`lc2_w8907` = NOT `lc2_w8474`**, an inverter south of latch B (read until `eof` run 79 as latch B's data, by a metal contact of the thin metal x 5626 on the inverter's output box that is not there: the metal passes over the box); **`lc2_w9125` = NOT(`lc2_w9034` AND `lc2_w9079` OR `lc3_w9299` AND `lc2_w9210`)**, an AND-OR-INVERT gate below it (node D, no metal on it); `lc2_w9185` its output poly (row y 9185 east under the VCC rail, south at x 5932 into `lc3`; an alias, joined through uncertain items); `lc2_w9034`, `lc2_w9079`, `lc2_w9210` gate rows 2, 3, 5 (from the west); `lc3_w9299` row 4, an alias of `lc3_w9299`; the thin metal x 5756 through latch B carries `lc3`'s name `clk_w` (no contact found in the strip). Run 6: `lc2_w8474` is `lc1_w7170` (one metal up the staircase to `lc1`'s T1; the extraction prints `lc1_w7170`), so `lc2_w8907` = NOT `lc1_w7170`; `lc2_w8907` the poly row y 8907 from drain A's box west to the contact (5386,8951) of the staircase's fourth line (pad (5190,8258) to the strip's south edge on x 5386): the inverter's output (through an uncertain buried contact) and the clear of the ripple counter's stages; a net of its own since `eof` run 79 (until then one net with latch B's data line). Run 7: `lc2_w8298` the poly row y 8298 above the west cluster, from the fifth staircase line's pad (5234,8300) to the pad (4626,8301) of the track x 4562. Round 16: `lc2_w9034` (row 2 of the AND-OR-INVERT south of latch B) is the second flip-flop's slave output; `lc2_w9171` the top node of a stack under the east rail south of the cluster, pulled down by `lc2_w9034`, on into `lc3`. Run 10 (the east column: a second flip-flop, the cell `lc2_ff` turned 180 degrees, clocked by `lc2_w8298`): `lc2_w8992`, `lc2_w8914` (its master's outputs, the copies of `lc2_w8552`, `lc2_w8725`), `lc2_w9034`, `lc2_w8862` (its slave's, the copies of `lc2_w8298`, `lc2_w8692`); `lc2_w9034` leaves south into `lc3` at (5255,9233). Run 9 (gates K3, K4: with latch K a toggle flip-flop clocked by `lc2_w8475` and cleared while `lc1_w7170` is low): `lc2_w8298` = NOT(`lc2_w8692` & (`lc2_w8475` | `lc2_w8725`)) and `lc2_w8692` = NOT(`lc1_w7170` & `lc2_w8298` & (`lc2_w8475` | `lc2_w8552`)). `lc2_w8298` (K3's output node, its loads and thin metal) is an alias of `lc2_w8298` (track C), and `lc2_w8692` (K4's output node T, its load and K3's strip) an alias of `lc2_w8692` (K2's data row): the trace keeps both labels, the extraction prints the older names. Run 8 (west gate cluster, latch K): `lc2_w8552` = NOT(`lc2_w8475` & `lc2_w8298` | `lc2_w8907` | `lc2_w8725`) and `lc2_w8725` = NOT(`lc2_w8475` & `lc2_w8692` | `lc2_w8552`), a gated cross-coupled pair; `lc2_w8475` its enable (thin metal x 4648), `lc2_w8692` K2's data row (y 8692, source to the south not traced), `lc2_w8552` leaves on the thin metal x 4604, `lc2_w8725` on the poly x 4622-4640. Run 7: gate 9 of `lc1`'s gate column (the wire this block called w8127: output row y 8127 to the pad (5127,8080), metal north into `lc1`) makes `rst_cnt` = NOT `lc1_w7990`, the reset's copy for the mid-right counters and the RA latches (`eof` run 81, 2026-11-30). the net is `rst_ck` (`notes/blocks/eof.md`, piece `tcwa`: the metal from the north is `rst_ck`'s, and east of the strip it runs on to `trunks`' line S) `eof_w16213`'s second branch (the track x 4822 of the left bus field) runs on through the bottom-left logic (one gate band under the rail x 6008-6055) and along the bottom bus row y 18125 to the thin track x 10485 beside the bottom-centre logic's east gate column (`notes/blocks/regs.md`, piece `w8450`, 2026-11-20; loads there open). |
| `lc3_w#` | a wire of the left-centre bottom strip (`notes/blocks/lc3.md`), by the y of its pad or row. Gate pair x 5540-5900, y 9255-9520 (two inverters, mirror images): `rst_c` lower input (pad (5560,9470), metal x 5560 south), `lc3_w9432` (old name) = NOT `rst_c` (poly row y 9429 west, buried contact (5625,9432)), `r10_b5_q` upper input (pad (5560,9299), metal x 5560 north), `lc2_w9079` = NOT `r10_b5_q` (poly row y 9340 west). Boxes are buried contacts only, load gates tied to the outputs (review round 1). Followed in run 2b: `lc3_w9432` is `lc1_w7170` (the lower inverter drives it) and the wire `lc3` called w9337 is `lc2_w9079`; `rst_c` comes by crossing row 8 from a metal that enters at (6450,9455) and runs on south; `r10_b5_q`'s source side is drawn (`lc1` run 3, 2026-12-12): north through `lc2` into `lc1`, by a thin metal x 5387 to the end pad (5537,7432) of the poly row y 7431, which is `busl_y7432` (one net). **`r10_b5_q` is R10's bit 5** (`cdp2`'s row C, slice 2, the latch output `r10_b5_q`; piece `r10`, 2026-12-17; firm wire). **Two stages of the ripple counter** (`notes/blocks/lc3.md`, "The counter"): stage E4 (x 4990-5450, y 9150-9945, `lc2`'s cell `lc2_ff` turned): clock `lc2_w9034`, `lc3_w9774`, `lc3_w9696` its master latch's outputs, `lc3_w9644` its slave's second output; its slave's first output is `lc2_w9210`. Stage B0 (x 4440-5480, y 9940-10580, the same gates folded over both columns): `lc3_w9947` its clock (`lc2`'s through line `lc3_w9947`, by a poly row y 9936-9958 from the pad (6211,9948), the metal x 5292-5308 and the thin metal x 4641-4655), `lc3_w10123`, `lc3_w10201` its master latch's outputs, `lc3_w10210` its slave's second output; its slave's first output is `eof_w9255`, the clock of stage W3 (`eof`'s `ff3`) **`lc3_w9947` has its driver** (`notes/blocks/eof.md`, piece `ck6`, 2026-11-19): `lc3_w9947` = NOT `eof_w15127`, an inverter in the bottom-centre logic at (8733,15000), reached from `busl`'s row y 14784 by a bus metal, a poly row y 14825 and a metal x 8968 |
| `lc2_x#` | a metal line that passes through the south-east corner of the left-centre middle strip with no contact in it (`notes/blocks/lc2.md`, piece P), by its x at the strip's south edge: `res_b`, `lpstb_b`, `lc3_w9947` (they enter at the east edge at y 8692, 8756, 9165). the second through line is `res_b` and the third through line is `lpstb_b` (`eof`, piece `rl`); the wire `lc2` called x6432 is `lc3_w9947`, the ripple counter's clock, which is also `lc3_w9947` (`eof`, piece `ck5`: aliases of `lc3_w9947`). The first of the four (x 6299, entering at y 8630) is `rst_a` (`eof`, piece `isrc4`; renamed by the refresh of 2026-11-19), and line X (the first through line of the left-centre strips) is `rst_a` (`eof`, piece `isrc5`) |
| `busl_x#` | a metal track that crosses the left bus field (`notes/blocks/busl.md`) with no connection in it and whose ends are not read, by its x at the field's north edge y 10400 (**`rst`'s south end is read**, `bl0` run 5, 2026-11-20: it clears the light pen flag `lp_flag`, the gate of a pull-down at (7243-7278, 17549-17572) in the bottom-centre logic; **and its north end too** (`busl`, piece `xn`, 2026-11-21): **it is `rst`**, the output of `lc1`'s gate 3, from the east end pad (7076,7388) of `lc1`'s row y 7388 by a metal, a poly hop between pads (7077,8495) / (7077,8755) and a diagonal onto the track, no uncertain item; an `@alias` in `trace/busl.txt` until the rename): the wire `busl` called x6820, `rst` (run 7: the two tracks on either side of `trunks`' line in the nest of Ls at y 13247-13376; **the wire `busl` called x6820 is `clk_w`** (`busl`, piece `xm`, 2026-11-21): its track ends north on the pad (6817,9991) at the east end of `lc3`'s crossing row 10, the row of `clk_w`'s END pad (5646,9992); wiring, no uncertain item; an `@alias` in `trace/busl.txt` until the refresh of 2026-11-30; `bl0` draws it on south of y 15000); `r8_b4_q`, `r8_b5_q` (run 10: the next two Ls, corners y 13421, y 13463; each ends south on the pad of a poly row at the field's foot, y 14870 and y 14827, and runs north by a diagonal, a poly column and a metal to an end pad on a poly row at y 7214 and y 7171; **these rows are the feet of poly columns from `tl6`'s strip: the wire `busl` called x6949 is `r8_b4_q` and the wire `busl` called x6992 is `r8_b5_q`** (`busl`, pieces `cb`, `ca`, 2026-11-21; wiring, no uncertain item of that package; aliases in `trace/busl.txt` until the rename)); `cur_eq_q_n` (run 11: the third L east of those, corner y 13594; from a poly row y 8863 that comes out from under `cdp3`'s column 0 rail, by a pad (7423,8863), a diagonal, the tracks x 7122 and x 7058 and two jogs to the pad (7143,14481) of the poly row y 14480 at the field's foot; the row's east end is read, 2026-12-17: it is the output of the cursor match latch beside `cdp3`'s row A, the match active low: row `cur_eq_n` below); `r8_b7_q`, `r8_b6_q` (run 12: lines 12 and 13 of the staircase bundle that `lc3`'s nine metals and `rcs_e4` begin, beside line 11, which is `lc1_w7780`; each from the east end pad of a poly row of the crossing field north of the field, (6861,7257) on the row y 7258 and (6904,7301) on the row y 7300, by a metal, a poly column, a diagonal and three staircases to the west end pad of a poly row at the field's foot, (6407,14437) on the row y 14437 and (6365,14394) on the row y 14393, which run east toward the bottom-centre logic's bus; **the wire `busl` called x6559 is `r8_b7_q` and the wire `busl` called x6603 is the wire `tl6` called p6101** (`busl`, pieces `cc`, `cd`, 2026-11-21: the rows y 7258 and y 7300 run west under `eof`'s metals of `rst_a` and `tl3_w3982`, without contact, and turn north into the poly columns x 6324 and x 6280 onto `tl6`'s poly ends at y 6350; aliases until the rename)) |
| `busl_y#` | a horizontal metal or poly row of the crossing field and the band above it, north of the left bus field (`notes/blocks/busl.md`, runs 16-17), by its y, whose ends are not read. The row y 6805 (now `cdp2_w6845`) runs from an end pad (6189,6716) of a poly row from the west (seen to x 6040) south on x 6191 and east along y 6805, over seven vertical polys without a tap, to a pad (7380,6802) whose poly row goes on east to the knot at x 7861, steps down to y 6845 and ends on `cdp2`'s pad (7987,6845): **one net with `cdp2`'s wire** (run 19, piece `yd`; firm; renamed by the refresh of 2026-11-24); `busl_y7432` (old name) (run 17, piece `qb`) is the poly row y 7431 of the crossing field: from a pad (5536,7432) in `lc1`'s ground east under eighteen tracks without a tap, north in a poly column x 7318 under `eof`'s metal x 7315 and east along y 7256 past x 7600 (seen to about x 7930, where it turns south). **One net with `r10_b5_q`** (`lc1` run 3, 2026-12-12, traced: the pad has a contact, and its thin metal runs west and south onto `lc2`'s row 4 metal; `@alias r10_b5_q busl_y7432` in `trace/lc1.txt`): the row is the source side of `lc3`'s inverter input and of a select of `lc2_w9125`; it is driven by R10's bit 5 (`cdp2`, piece `r10`, 2026-12-17) |
| `lc3_e#` | a line that enters the left-centre bottom strip at its east edge (x 6450), by its y there (`notes/blocks/lc3.md`, "The wiring east of the counter"): poly rows 1-6 of the crossing field (now `cdp3_cw_c7` .. `cdp3_cw_c2`: `busl` run 18, piece `w6`, firm; renamed by the refresh of 2026-11-24), each ending on a pad at the top of a vertical metal that runs south and turns diagonal south-west (they cross y 10400 at x 5915, 5851, 5785, 5722, 5655, 5588); `r10_b6_q`, `lc3_e9798` (old name) are metals that turn south on x 6342 and x 6428. The six rows' metals run on through the left bus field (`busl` run 9, piece `e6`): a nest of Ls at y 10752-10928, then the tracks x 5322, 5279, 5235, 5192, 5148, 5105 south out of the field at y 15000, no tap in it (the sixth by a poly hop y 10750 between pads (5473,10707) and (5102,10750)). Sources and far ends not followed. **`lc3_e9798` is `lc2_w9125`** (`busl` run 17, piece `qc`: `lc2_w9125`'s poly ends on a pad (6514,9535) east of the strip, whose metal is this line; an alias until a refresh; the wire firm, the gate's output onto that poly marked in `lc2`). **`r10_b6_q` is line Q of the northern part** (`busl` run 17, piece `qa`): from the strip's edge north by the tracks x 6472 / 6516, a poly hop between pads (6687,8625) / (6687,8323) and the track x 6731 to an end pad (6731,7474), then the poly rows y 7474 and y 7300 east past x 7600. **It is R10's bit 6** (`cdp2`'s row C, slice 1, the latch output `r10_b6_q`; piece `r10`, 2026-12-17; firm wire). **The six rows `cdp3_cw_c7` .. `cdp3_cw_c2` are `cdp3_cw_c7` .. `cdp3_cw_c2`**, the west outputs of the register row C (R12's bits; `busl` run 18, piece `w6`, 2026-11-24: each poly row runs on east of x 6450, straight and without a tap, onto `cdp3`'s row at x 7600; firm; aliases of the `cdp3_cw_c#` names until a refresh) |
| `eof_w#` | a wire of the gate at the end of `rst_ck`'s tap row (`notes/blocks/eof.md`, piece `g7700`; x 7541-7775, y 7585-7860), by the y of its row at the gate: `tc2_r5589` = NOT(`eof_w7777` AND (`rst_ck` OR `ck_out`)), the output, west and north by two pads and a metal x 7272 to a pad (7272,6912), on north in poly; `ck_out` (row 2), from a pad (7267,7736) with a metal north to a pad (7313,7215) and one south; `eof_w7777` (row 3), a poly row from the west that enters at (6450,7821) from the left-centre strip (it is not `lc1_w7780`). **Piece `ff3`** (a third copy of `lc2`'s flip-flop cell `lc2_ff` in the left-centre strip's column A, x 4440-4990, y 9185-9990; names by the master's row y + 780): `eof_w9255` its clock (thin metal x 4648, pads (4648,9254) to (4648,9904); fed by an L-shaped metal from the south, x 4553-4575, source not traced), `eof_w9332` = NOT(`eof_w9255` AND `lc2_w8475` OR `eof_w9505` OR `lc2_w8907`) and `eof_w9505` = NOT(`eof_w9255` AND `eof_w9472` OR `eof_w9332`) (the master latch; the copies of `lc2_w8552`, `lc2_w8725`), `eof_w9472` = NOT(`lc2_w8475` AND `lc1_w7170` AND (`eof_w9255` OR `eof_w9332`)) (the slave's second output, the copy of `lc2_w8692`); the slave's first output is `lc2_w8475`, the clock of `lc2`'s first flip-flop **Followed on by `eofw`** (`notes/blocks/eofw.md`, `trace/eofw.txt`, 2026-11-19): the wire `eof` called w7818 is `tc2_r5589`, the wire `eof` called w7718 is `ck_out` (and the wire `lc1` called w7908: one net), `eof_w7777` is `lc2_w8474` (= `lc1_w7170` by `lc2`'s alias); gathered by `@alias` until the next refresh renames them **Piece `d3982`** (2026-11-19; three inverters in series at the foot of the gate column west of the central datapath, x 7416-7778, y 8068-8448, names by the y of the output box): `eof_w8168` = NOT `lc1_w7928` (U2: its input is `lc2`'s poly `lc2_w8083`, latch D's lower node, by a poly row y 8040 from (6408,8067)), `eof_w8298` = NOT `eof_w8168` (U3), and `tl3_w3982` = NOT `eof_w8298` (U4): the net that holds `rcs_cond` low and is latch C's data is the inverse of latch D's second output three gates later **Piece `ck6`** (2026-11-19; the inverter U under the east VSS rail of the bottom-centre logic, x 8508-8854, y 14942-15062): `lc3_w9947` = NOT `eof_w15127`, the driver of the ripple counter's clock; `eof_w15127` (named by the y of its pad (8833,15127)) is the output of the unit below (V) **Piece `vw`** (2026-11-20; the units V and W below U, x 8508-8940, y 15100-15472, a cross-coupled pair; names by the y of the wire's pad at the unit): `eof_w15127` = NOT(`eof_w15172` OR `eof_w15300`) (V), `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR `eof_w15127` OR `rst_a`) (W; pad (8835,15302), a metal south to a pad (8836,15456) at the next unit); `eof_w15172` V's one input (the pad (8880,15172) on a hairpin poly: a metal north and east to a pad (9054,14785), a poly on east along y 14653; source not traced), the upper gate of W's stack is `ck_out` (pad (8881,15351), a metal south: piece `in350`), the lower gate `bc2_w15607` (pad (8922,15392), a metal north to the pad (9008,14828), a poly on north: piece `in390`). Both equations rest on the load ties (`notes/blocks/eof.md`, Ambiguities 53, 56) **Pieces `in172`, `in390`** (2026-11-20): `eof_w15172` = NOR(`bc2_w14955`, `bc2_w15000`), the output of the NOR at the top of the bottom-centre logic's east gate column (unit T, x 10484-10770, y 14598-14790; firm), by a poly row y 14653 that steps to y 14696 at x 10293; the lower gate of W's stack is `bc2_w15607` (latch unit b's lower node: one net, by a poly row y 14610 to a pad (10092,14609) and a metal x 10268; renamed from a placeholder at the refresh of 2026-11-20) **Piece `in350`** (2026-11-20): the wire `eof` called w15350 is `ck_out` (one net: the metal of W's row-1 pad runs south through two pads (8882,16648), (8882,16867), whose rows go into the gate column, to a pad (8598,17908), and from there by a metal east, a poly hop between pads (9596,17909) and (9769,17910) and a metal onto `trunks`' `ck_out #1`; firm, no uncertain item; renamed from a placeholder at the refresh of 2026-11-20), so `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR `eof_w15127` OR `rst_a`) **Pieces `lat16`, `inv16`** (2026-11-20; the lower latch copy under column B's rail, x 8508-8815, y 16493-16975, and the inverter north of it, y 16317-16465; names by the y of the wire's row): `eof_w16693` = NOT((`ck_out` AND `eof_w16607`) OR `eof_w16823`) (the upper node; a row to the pad (9012,16693), a metal south, not followed), `eof_w16823` = NOT((`ck_out` AND `eof_w16507`) OR `eof_w16693` OR `rst_a`) (the lower node; a poly east of (9062,16735) and a branch south under the track x 8925 to a gate row y 16986-17003 of the unit below, neither followed), `eof_w16507` = NOT `eof_w16607` (the cell's inverter; top pad (8776,16511) and a thin metal to the lower gate's pad), `eof_w16607` = NOT `eof_w16388` (the latch's data, the output of the inverter between the two latch copies), `eof_w16388` the inverter's input (gate row y 16380-16400 from the pad (9010,16388), on which a metal from the north ends; source not traced). A transparent latch open while `ck_out` is high, cleared by `rst_a`; the three latch and inverter equations are firm since `bc3` runs 4 and 8 (2026-12-27) **Pieces `lat15`, `cap16`, `w16693`** (2026-11-20; the upper latch copy under the same rail, x 8508-8815, y 15886-16368, and the lower latch's outputs on east): `eof_w16388` = NOT((`eof_w16000` AND `eof_w16040`) OR `eof_w16216`) is the upper copy's upper node (a row to the pad (9007,16082) and the metal x 9011 south to the inverter's pad), `eof_w16216` = NOT((`eof_w15900` AND `eof_w16040`) OR `eof_w16388` OR `rst_a`) its lower node (no exit from the cell), `eof_w15900` = NOT `eof_w16000` its cell's inverter (top pad (8776,15904)), `eof_w16000` its data (the pad (8838,16000) in the run of the track x 8838, which comes from a pad (8880,15738) whose poly goes west into column B, and runs on south; source not traced), `eof_w16040` its enable (pads (8925,16040), (8925,16262) of one metal x 8925 that runs on south; source not traced). The upper copy is a transparent latch open while `eof_w16040` is high, cleared by `rst_a`; with the inverter it is in series with the lower one, so `eof_w16823` = `eof_w16000` passed through both. `eof_w16823` also ends by a buried contact (9080,16695) on a diffusion x 8908-9254, y 16477-16607 with no gate and no contact (believed a capacitor); `eof_w16693` runs by a pad (9011,17080) to a row y 17116-17135 into the unit south of the latch **Pieces `inv17`, `nor17`, `in212`** (2026-11-20; that unit, x 8508-8814, y 16960-17290, two gates): `bc1_g6_in` = NOT `eof_w16823` (this block's wire w17040: an inverter on the lower node; its output by a metal contact (8791,17040), a thin metal south over three other boxes, drawn uncertain there, a pad (8792,17561), a poly row and a pad (9008,17560), whose metal runs on by two more pads and the track bundle x 8012-8143 onto `bc1_g6_in`, the input of `bc1`'s inverter 6: piece `o040`, an alias through the uncertain stretches), `eof_w17168` = NOR(`eof_w16693`, the wire `eof` called w17212) (a NOR on the upper node; its output the row y 17169 to a pad (9007,17170), a metal to a pad (9055,17648), two poly rows west, a pad (8355,17649), the track x 8186 and a pad (8185,17428), whose poly row runs east into the pull-down column under column A's VSS rail, where it is the hairpin gate: pieces `o168`, `g174`), `bc1_dec10_n` the NOR's second input (this block's wire w17212, `bc1`'s decode line by `eof` run 127; the row y 17212 from a pad (9098,17210), the track x 9099 north to a corner (9097,15870), west and north to a pad (9053,15822), whose poly row goes west; source not traced). Both equations are firm since `bc3` runs 4-5 (2026-12-27). **The NOR driver that `eof_w17168` gates** (pieces `g174`, `g174e`; x 8222-8558, y 17263-17634; three pull-downs of W/L 12 on one active area under and east of column A's VSS rail and a load of W/L 1.8 under the VCC rail's edge, no uncertain item): `disptmg_drv_in` = NOR(`eof_w17338`, `eof_w17168`, `eof_w17472`), the unit's output: the diffusion strip east of the rail, the two nodes under the rail that reach it by necks, the load's poly and its tail south to a pad with a contact (8467,17603), whose metal goes on south into the bottom bus field and west along the bus line y 18473 **to the DISPTMG pad driver's input: the net is `disptmg_drv_in`** (`notes/blocks/eof.md`, piece `o362d`, run 27, firm; the block's own name for the NOR's output is under Former names) (the node under the lower bar had a name of its own until run 24: `notes/blocks/eof.md`, Status, run 24); `eof_w17338` row 1, a poly row y 17331-17351 across the active area that runs on round the strip's north end; **it is the output of a two-input NOR 170 px north** (`notes/blocks/eof.md`, piece `n338`, run 28; x 8274-8515, y 17054-17250, the mirror image of the NOR that makes `eof_w17168`): `eof_w17338` = NOR(`eof_w17124`, the wire `eof` called w17207) = NOR(`eof_w17124`, `bc1_dec01_n`) (firm since `bc3` run 5, 2026-12-27), reached from row 1 by a pad (8186,17338), a thin metal x 8186 and a pad (8184,17170); `eof_w17124` that NOR's gate A (the row y 17115-17135 from a pad (8184,17105), the south end of the track x 8186, whose north end is a pad (8186,16823)): **the upper node of a latch of `tl1`'s build under column A's VSS rail** (`notes/blocks/eof.md`, piece `lat17`, run 29; a copy of `tl1_ua` / `tl1_ub` at 5729,12276, x 8261-8567, y 16622-17075): `eof_w17124` = NOT((`eof_w16737` AND `eof_w16778`) OR `eof_w16950`) (firm since `bc3` run 8, 2026-12-27); `eof_w16950` that latch's lower node, = NOT(`rst_a` OR (`eof_w16778` AND `eof_w16636`) OR `eof_w17124`), with no wire out of the cell; `eof_w16636` = NOT `eof_w16737`, the cell's own inverter (its top pad (8291,16637) and thin metal x 8294); `eof_w16737` the latch's data (the gate row y 16727-16745, a column x 8224-8242 north under another net's metal and a row y 16553-16573 east into the buried-contact box of the inverter between the two latch copies: `eof_w16737` = NOT `eof_w16215`, piece `dinv17`, run 30); `eof_w16778` the latch's enable (two rows from pads (8229,16779), (8227,16994) on the track x 8229, which ends north on the upper pad and runs on south: **it is `ck_out`** (piece `en17`, run 30: one thin metal of 1,390 px to `ck_out`'s pad (8424,17908); an `@alias` holds the two names until the coordinator's refresh); **piece `lat18`** (run 30: the upper latch copy under column A's rail, `tl1_ua` / `tl1_ub` at 5729,11669, names by the row's y): `eof_w16215` its upper node (= NOT((`bc1_g6_out` AND `eof_w16172`) OR `eof_w16345`); the row y 16207-16226, a pad (8140,16215), the track x 8099 and a pad (8096,16517) onto the gate row of the inverter `dinv17`), `eof_w16345` its lower node, `eof_w16029` the cell's own inverter's output (NOT `bc1_g6_out`; the top pad (8291,16029) and the thin metal x 8294), `eof_w16172` its enable (two rows from pads (8229,16172), (8227,16387) on a track x 8229 that ends north on the upper pad and runs on south as the bundle's fourth L; source not traced); its data is `bc1_g6_out`; `bc1_dec01_n` the NOR's gate B (this block's wire w17207; the row y 17202-17222 from a pad (8010,17210), the south end of the track x 8013): **`bc1`'s decode line** (piece `in207`, run 29: the track runs north to a head (8013,16610) and by a thin neck onto the track x 8056 from `bc1`'s edge; the neck, drawn uncertain until `eof` run 128, is plain; one name since the refresh of 2026-12-10); `eof_w17472` the lower poly (a row y 17464-17486 from a west leg x 8226-8242 that comes from the south, an east leg, a bar y 17521-17543, a right leg and an arm; driver not found; its arm and `eof_w17168`'s end side by side on a field island, with no contact: `notes/blocks/eof.md`, Ambiguity 85, resolved) **Pieces `en18`, `cap18`** (run 31): **The wire `eof` called w16172 is `eof_w16040`** (one net: the track x 8229 runs on from `lat18`'s pads as the bundle's fourth L through a pad (8382,17862), whose poly row ends on a pad (8643,17865) of the metal that comes down from `lat15`'s enable pads by x 8925, y 17695 and x 8643; firm; an `@alias` holds the two names until the coordinator's refresh), the enable of the first latch of both pairs; from the pad the metal goes on west through a pad (8098,17908), by a poly row under the supply rail x 7468-7516 between pads (7555,17951) and (7382,17951), a poly column between pads (7057,16476) and (7056,16260) and a pad (7141,15437) to a gate row under the rail of `bc1`'s west gate column at y 15497-15521; every end was a gate, the driver not found, until `eof` run 106 (2026-12-05): **`eof_w16040` = NOT `ck_out`** (marked: the load's tie, and for the join of the bus line y 17866 to the pad (8643,17865) run 49's uncertain metal), an inverter of `ck_out` at the south edge of the bottom bus between `bc2`'s two rails (x 10486-10770, y 18358-18548; pull-down 254/24 wrapped round the node, load 61/34), whose node reaches the bus line y 17866 by a buried contact, a pad (10397,18427) and the metal x 10356 to the T (10356,17866); the same net is the enable of `bc2`'s latch unit b (below, `bc2_w#`), and the two enable rows of an undrawn latch under the rail x 9808-9860 of `bc2`'s centre block; `eof_w17970` the metal island of the device on the poly of the pad (8098,17908) (a transistor with its gate on `eof_w16040` between VCC and the island's closed diffusion box; nothing else on the island: believed a capacitor) **Piece `u15500`** (run 32): `eof_w15523` the output of the three-input NOR under the rail x 7294-7340 of `bc1`'s west gate column, **`eof_w15523` = NOR(`rcs_e4`, `eof_w16040`, `h_eq_r1_n`)** (firm since `bc1` run 5, 2026-12-27), from a box (7236-7263, 15510-15541) by a poly row, a pad (7186,15524), a thin metal x 7186 south and a pad (7187,15697) to a poly row y 15687-15704 into the next unit under the same rail (a gate row; port); the same gate's node, the diffusion ring round the field island east of the rail, is one net with it through the tie at the exit (firm since `bc1` run 5, 2026-12-27; the node's label had a name of its own, held by an `@alias`, until the refresh of that day) **Pieces `u15760`, `in15760`** (run 33): `eof_w15781` the output of the second three-input NOR of the same column, 260 px south of the first and of the same build, **`eof_w15781` = NOR(`eof_w15523`, `eof_w15262`, `eof_w15128`)** (firm since `bc1` runs 5-6, 2026-12-27), from a box (7231-7263, 15767-15800) by a poly row, a pad (7187,15782) and a thin metal x 7187 south through a pad (7187,15955) to an end pad (7187,16170), each of the two with a poly row east toward a unit further south under the same rail (ports); the same gate's node is one net with it through the tie at the exit (firm since `bc1` run 5; one name since the refresh of 2026-12-27); `eof_w15262` its gate 2's net: the row y 15727-15752, a poly column x 7092-7114 under `ck_out`'s metal (no contact), a pad (7100,15392), a metal north, a pad (7100,15262) and a poly row east to a box at about (7247,15262) (**its driver is drawn**, piece `u15260`, run 34: a two-input NOR under the same rail north of the first NOR, **`eof_w15262` = NOR(`lc1_w7780`, `rcs_mv`)**, firm since `bc1` run 5, 2026-12-27; that gate's node is one net with it through the tie at the exit, firm since the same run, and has one name with it since the refresh of 2026-12-27); `eof_w15128` its gate 3's net: the row y 15814-15838, a pad (7012,15822), a thin metal x 7014 north, a pad (7014,15128) and a poly row east to a box at about (7247,15128) (**its driver is drawn**, piece `u15100`, run 35: an inverter under the north end of the same rail, **`eof_w15128` = NOT `rst_n`**, a copy of the reset in `rst`'s sense, firm since `bc1` run 6, 2026-12-27; that inverter's node is one net with it through the tie at the exit, firm since the same run, and has one name with it since the refresh of 2026-12-27) **Pieces `u15960`, `u16175`** (run 36): the two units that `eof_w15781`'s two rows gate, two wide inverters of one build 217 px apart under the same rail: **`eof_w15998` = NOT `eof_w15781`** (the upper one's output: a box (7232-7265, 15987-16018), a poly row y 15989-16010 west to an end pad (7013,16000), a thin metal x 7014 south to a corner (7014,16262) and west as a bus metal; port at x 6990) and **`eof_w16218` = NOT `eof_w15781`** (the lower one's: a box (7232-7265, 16204-16235), a poly row y 16206-16227 west, a poly column x 7005-7025 south under the other's metal to a pad (7012,16303), a metal west along y 16303; port at x 6990), both firm since `bc1` run 5, 2026-12-27; the two nodes are each one net with their output through the tie at the exit (firm since the same run; each has one name with its output since the refresh of 2026-12-27) **Pieces `o998`, `o218`, `cap998`** (run 37): both outputs followed 5,000 px to the left array's east edge without meeting: `eof_w15998` by the bus metal y 16262, an end pad (6408,15800), a poly row y 15796-15812, a pad (5972,15803), a thin metal down a staircase (a tap pad (5627,16125) in its run), an end pad (5320,17212), a poly row y 17202-17222 and a pad (4778,17212) onto the thin track x 4780 north beside the array (port (4773-4786,17150)); `eof_w16218` one track south and west of it by pads (6364,15847), (5931,15848), (5320,17410) and (4735,17410) onto the track x 4736, which runs through that pad north and south (ports (4730-4742,17340), (4730-4742,17440)), and on west in poly (port (4700,17399-17420)); **`eof_w16168`** is the metal island of the device on `eof_w15998`'s tap pad (a transistor 46/35 between VCC and the island, gate `eof_w15998`, the build of `cap18`: believed a capacitor) **Pieces `t4736s`, `t4780n`, `cap218`** (run 38): the two tracks drawn to their ends: `eof_w16218` is the thin track x 4736 from an end pad (4736,14849) to an end pad (4737,17885), seven pads with contacts ((4736,15327), (4736,15804), (4736,16455), (4736,16932), (4735,17410) between), and `eof_w15998` the track x 4780 north to an arm at y 14159 onto a pad (4736,14155) and the track x 4736 on north to an end pad (4736,11292), seven pads ((4736,13680), (4736,13201), (4736,12724), (4736,12247), (4736,11771) between); from each of the fourteen pads a poly row leaves west into one row of the left array (ports at x 4700); **`eof_w16884`** is the metal island of a second such device, on `eof_w16218` (gate by a poly column and row from the pad (4736,16932); a transistor 46/30 between VCC and the island: believed a capacitor) **Run 69** (2026-11-24; three units of one build in `bc2`'s rail column, each an inverter with a load of 60/28): `eof_w16213` = NOT `rst_lat` (piece `u16303`; firm), the output on the pad (10440,16215) and the north end of the thin metal x 10476-10492 **(run 79, 2026-11-30: that thin metal is one line to the left-centre latch B's data pad, so `eof_w16213`, the latched R0 match outside reset, is latch B's data; the line's labels in `lc2`, `lc3`, `busl`, `bl0` and `regs` were aliases of it until the refresh of 2026-12-01 (Former names); the six stretches of thin metal over boxes are firm since `eof` run 84, and the net has no uncertain item)**; `eof_w15955`'s metal runs north to an end pad (10440,15825), the gate of the inverter that drives `cdp4_w10808` (piece `u15826`). |
| `rdp1_w9208`, `rdp1_w11659` | the far end of each of two devices on match lines (gate `h_eq_r0half` at (16018,9210); gate `h_eq_r1` at (14066,11661); other end VCC): a closed diffusion box with one contact under a metal island that covers the gate too; nothing else reaches it (`notes/blocks/rdp1.md`, run 2, 2026-12-17; the build of `eof`'s `eof_w16168`, `eof_w17970`; believed capacitors on the lines) |
| `padring_isl14786` | the far end of a device on `bl0_w14308`, east of the west VCC band at (1964,14786) (gate `bl0_w14308`, other end VCC by a contact under a tab of the band): a closed diffusion end with one contact under a metal island that covers the gate too; nothing else reaches it (`notes/blocks/padring.md`, run 3, 2026-12-18; the build of `rdp1_w9208` and of `eof`'s `eof_w17970`; believed a capacitor on the line) |
| `padring_isl18643` | the far end of a device on `clk_n`, beside the CLK buffer at (14285,18645) (gate `clk_n` by a poly arm from `inrow`'s pad, other end a large VCC diffusion): a closed diffusion end with one contact under a metal island that covers the gate too; nothing else reaches it (`notes/blocks/padring.md`, run 6, 2026-12-19; the build of `padring_isl14786`; believed a capacitor on `clk_n`) |
| `regs_w#` | a wire of the inverter south of the R13 select buffer (`notes/blocks/regs.md`, pieces `r9` and `n0`, 2026-11-21), by the y of its row: **the row y 17648 is bus N, column 0** (`rd_b7`: renamed by the refresh of 2026-11-24, former name `regs_w17648`; also `cdp4_n_s0`, the cell's own name, an alias in `trace/regs.txt`; the track x 11200 from the pads (11200,10664) and (11200,13330) down the bus field east of the central datapath, the bottom bus row y 17909, two hops and the row y 17648 to the gate of one pull-down; firm, no uncertain item); `d7_out_n` = NOT `rd_b7` is the inverter's output, the first stage of the read path of R12-R17 column 0, drawn east along the bus line y 17735 and south on the track x 16776 to a pad (16773,18012), its loads not followed |
| `eof_strap_s#`, `eof_nbox_s#` | the two ends of the pass transistor that the line `eof_w15998` (rows s0-s6) / `eof_w16218` (rows s7-s13) gates in row s# of the left array (`notes/blocks/eof.md`, piece `ld1`; cell `eof_ld`; s0 is the top row, `larr`'s tags). `eof_strap_s#`: the diffusion south of the gate, its contact, a thin metal x 4597-4613 (y 11522-11898 in row s1; its north end lies on a VSS-tied poly band, read as no contact: the block's Ambiguity 156) and the metal's south contact on a diffusion box that is the common end of two more pass transistors (piece `mx1`: to `eof_mxn_s#` and `eof_mxs_s#`, the row below). `eof_nbox_s#`: the diffusion north of the gate, which ends on a heavy-outlined box, the gate of the pull-down that makes `larr_rlq_s#` = NOT `eof_nbox_s#` (`larr`'s cell `larr_rl`; AMB-053). `eof_strap_s#` is driven through the selector of the row below |
| `eof_mxn_s#`, `eof_mxs_s#`, `eof_ga_s#`, `eof_gb_s#` | the two wide pass transistors on `eof_strap_s#` in row s# of the left array (`notes/blocks/eof.md`, piece `mx1`; cell `eof_mx`; master in row s1). `eof_mxn_s#`: the diffusion line that enters the row from the east 45 px south of the load line's pad and ends as a strip along the north side of the upper gate (**joined in every row to the bus field's diffusion row** by `eof`'s piece `rj`, run 43, firm: `eof_mxn_s0` .. `s7` are `cdp3_hw_c7` .. `cdp3_hw_c0`, R13's bits 0-7 (c7 = bit 0) as written, and `eof_mxn_s8` .. `s13` are `cdp3_cw_c7` .. `cdp3_cw_c2`; the cell's names stay `@alias`es of the bus field's names in `trace/eof.txt`: the cell labels carry the row's tag). `eof_mxs_s#`: the diffusion strip south of the lower gate and the poly band along the row's south edge that it joins by a buried contact (**joined in every row to the bus field's poly row** by piece `rj`, firm, straight on but for a jog in s1 and in s3: `eof_mxs_s0` .. `s7` are `mac0` .. `mac7`, the lines compared with R15, and `eof_mxs_s8` .. `s13` are `mac8` .. `mac13`, the lines compared with R14; aliases likewise; **west of the selector the band runs on, by a jog under rail H, to the foot of a poly column x 4152-4164 in the row's east cell, and from there west as `larr`'s line H of the row below**: piece `hj`, run 44, firm, eleven rows: `eof_mxs_s0` .. `s5` are `larr_h_s1` .. `larr_h_s6`, `eof_mxs_s7`, `s8` are `larr_h_s8`, `s9`, `eof_mxs_s10` .. `s12` are `larr_h_s11` .. `s13`; in s6, s9 and s13 the row west of the column goes into a gap and is a port; **the column is the node of a depletion load on rail G (`vcc`)**: piece `ol`, run 45, cell `eof_ol`; the pull-down is not drawn). `eof_ga_s#`: the upper gate (217/23, between `eof_strap_s#` and `eof_mxn_s#`), a Z-shaped poly with a pad on the thin metal x 4510-4527. `eof_gb_s#`: the lower gate (193/22, between `eof_strap_s#` and `eof_mxs_s#`), a band with a pad on the thin metal x 4338-4354. Each thin metal runs on through its pad; whether it is one line through the fourteen rows (two select lines) is not read, so the gates are named by row |
| `eof_wstrap_s#` | the node of the upper of the two depletion loads beside rail G in the east cell of row s# of the left array (`notes/blocks/eof.md`, piece `ol`; cell `eof_ol`; master in row s1; s0 is the top row, `larr`'s tags): the load's west diffusion with its tab and buried contact, a contact (4116,11633), the thin metal x 4101-4135 that `larr` calls the strap ("w" for west: `eof_strap_s#` is another metal, 490 px east) and a contact (4118,11928) on a diffusion box at the foot of the cell. = NOT `eof_pdg_s#` (`eof`'s piece `pd`), with a second path to `vss` through the pass gate of Vm6 and the stored bit's clear transistor. **It is `larr`'s line Z of the row** (`larr` run 8, 2026-12-19, cell `larr_yhold`, firm): the band along the foot of the row runs from Z's neck under rail F into the box, so the pass gate of Vm6 writes it into the stored bit `larr_g6_s#`; and from the same box a hold device (gate on `vss`, W/L 20/87) feeds it back to `larr_y_s#`. The lower load's node is the row's compared line (`mac#`) |
| `eof_pdg_s#` | the gate poly of the two pull-downs in the east cell of row s# of the left array (`notes/blocks/eof.md`, piece `pd`, run 46; cell `eof_pd`; master in row s1; s0 is the top row, `larr`'s tags): a row under rail F (y 11588-11607 in the master), a stem, a bar, the poly under the strap and a C wrapped round the tip of the compared line's diffusion. Both nodes of piece `ol` are its inverse: `eof_wstrap_s#` = NOT `eof_pdg_s#`, and the row's compared line (`mac0` .. `mac7`, `mac8` .. `mac13`) = NOT `eof_pdg_s#` (both firm). Its driver is west of x 3990 (not followed; believed the inverse of `larr`'s Y) **Its driver** (piece `yi`, run 47; cell `eof_yi`; firm): `eof_pdg_s#` = NOT `larr_y_s#`, an inverter west of rail F (a depletion load on the VCC rail's box whose block is the gate row itself, a pull-down whose gate is Y's poly), so the compared line and `eof_wstrap_s#` are `larr_y_s#` inverted twice |
| `mac_clr_y` (the line) | the common gate line of the fourteen pull-downs on line Y in the left array's east cells ("Y pull-down"; `notes/blocks/eof.md`, piece `yg`, run 48; cell `eof_yg`): `larr`'s "segmented" metal x 3948-3966, from a free end at (3957,11047) down the fourteen rows, in each row over a poly column (the gate of a 50/24 transistor between `larr_y_s#` and rail F's `vss`) to a pad with a contact (3958,11848 in row s1), and on to a foot pad (3957,18255) whose poly row leaves east (port (3996, 18247-18263)). While it is high every `larr_y_s#` is pulled to `vss`, so every compared line and strap node is low. **`mac_clr_y` = NOT `rst_n`** (firm; `notes/blocks/bl1.md`, unit F, 2026-12-17), in `rst`'s sense: the reset |
| `eof_ga`, `eof_gb` | the two select lines of the selector on `eof_strap_s#`, common to the fourteen rows of the left array (`notes/blocks/eof.md`, piece `sel`, run 41). `eof_ga` gates the fourteen upper transistors (the node to the diffusion line from the east, `eof_mxn_s#`: R13's bit in rows s0-s7, R12's in s8-s13, `eof` run 43, firm) and `eof_gb` the fourteen lower ones (the node to the row's south band, `eof_mxs_s#`); `eof_ga_s#` and `eof_gb_s#` are aliases of them (the cell's labels). Each is a thin metal through the rows (x 4510-4527; x 4338-4354) with a free north end, then metal and poly hops along the channel below the array, north on x 6322 / x 6280 and east along y 16478 / y 16435 to the two wide inverters that drive them (`notes/blocks/eof.md`, piece `selg`, run 42; x 7250-7525, y 16290-16925): **`eof_ga` = NOT `rcs_mv`, `eof_gb` = NOT `eof_ga`** (firm since `bc3` run 6, 2026-12-27), so the selects are complementary and the step logic's `rcs_mv` switches the selector in all fourteen rows |
| `eof_sdn_ga`, `eof_sdn_gb` | the output nodes of the two select inverters (cell `eof_sdrv`, piece `selg`): the diffusion on the far side of the wound gate from ground, with the load. Aliases of `eof_ga` and `eof_gb`: each is on its line through the buried-contact box at the end of the line's poly row (firm since `bc3` run 6, 2026-12-27; `notes/blocks/eof.md`, Ambiguity 172) |
| `tl3_w#` | a wire of the third strip of the top-left logic, the middle cluster's west column (`notes/blocks/tl3.md`), by the y of its row or contact. The latch at y 3212-3652 (copies of `tl1_ua`, `tl1_ub`): `tl3_w3233` = NOT `tl1_w2637`; `tl3_w3419` = NOT(`tl1_w2637` AND `tl3_w3373` OR `tl3_w3550`); `tl3_w3550` = NOT(`rcs_x1` OR `tl3_w3373` AND `tl3_w3233` OR `tl3_w3419`): open while `tl3_w3373` is high, data `tl1_w2637`, cleared by `rcs_x1`; `tl3_w3419` (the inverted output) leaves west. NOR units below it: `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`), `tl3_w3939` = NOR(`tl3_w3419`, `tl3_w3982`), `tl3_w4720` = NOR(`tl3_w3803`, `tc1_o3527`) (its output goes to the data row of the unit below). `tl3_w3803` is made by a cross-coupled pair at y 4046-4330: `tl3_w3803` = NOR(`tl3_w3939`, `tl3_w4243`) (the second input's join read at its own place and drawn firm in run 14, 2026-11-29), `tl3_w4243` = NOR(`rcs_x1`, `tl3_w3982`, `tl3_w3803`); below it an inverter `tl3_w4373` = NOT `tc1_o3527` and `tl3_w4546` = NOR(`tl3_w4373`, `tl3_w3803`). Latch B at y 4818-5258 is latch A again with data `tl3_w4720`, enable `tl3_w4978`, clear `rcs_x1`, outputs `tl3_w5156` and `tl3_w5025` (inverted, leaves west), inner nets `tl3_w4839`, `tl3_w5025`. `tl3_w3419` is the thin metal x 3783 inside the latch, aliased to `tl3_w3419` across a `?` tie. None identified Run 11 (`notes/blocks/tl3.md`, south of the foot): **the wire `tl3` called w4763 is `tc1_o3527`** (its metal ends on a pad (3565,5720) whose row runs east into `tl4`'s row of `tc1_o3527`; an alias), so `tl3_w4720` = NOR(`tl3_w3803`, `tc1_o3527`) and `tl3_w4373` = NOT `tc1_o3527`; **`tl3_w3982` is the wire `tl5` called w5936** (pad (3607,5938), a row, pad (3954,5938), a thin metal east into `tl4`'s metal y 5939; an alias), a bus line that leaves `tl5`'s strip south: its driver is south of y 6350 |
| `tla_w#` | a line of the west column of the first cluster (under rail R1, x 2558-2693), by the y at which its poly crosses the rail. `tla_w3417` = NOT(`r3_hi_zero` AND `c4l3_co` OR `tla_w3505` AND `amr_eq_r3`): the output of a two-way selector (inverting), leaving by the metal x 2326, the poly y 5543 east along the cluster's foot to (4408,5545), track V of the second bus field north to (4410,4460) and a poly east along y 4461 to gate 1 of `tl4_w4545` in the right cluster. `tla_w3505` = NOT `r3_hi_zero`. `c4l3_co`: input, by the metal x 2199, the poly y 5500 and the metal x 2870 south from (2870,5502); **an alias of `c4l3_co` since `tla` run 13** (2026-11-28; no uncertain item on the wire): the metal ends on a pad (2870,6370), a poly row, a second thin metal x 3175 and a pad (3175,6542) lead to the carry blob of the 4-bit counter's top row, so the selector passes either that counter's carry out or its match with R3's bits 4-7. `amr_eq_r3`: input, from the metal x 2239 whose south end (2239,5632) is on a poly that leaves east along y 5632; believed to be the vertical sync width match `amr_eq_r3` (an unmerged branch follows that line from `amr`; not joined here) |
| `rc0_n` | NOT `rc0`: output of the inverter I2 west of the counters, whose input was traced to the row counter's bit 0 on 2026-11-16 (its two nets had place names until then: see Former names). One input of the XOR that makes `ras_o0_alt1` |
| `wl_h#` | the horizontal poly band H0 above the counters (band H1's line had the same kind of name until the refresh of 2026-12-01: it is R7's match, the row of `rc_eq_r#`); its source is not identified. **`wl_h0` is the input of the two-inverter unit that drives the 4-bit counter's line L3** (`hsw_l3` = NOT `wl_h0_n`, `wl_h0_n` = NOT `wl_h0`; `eof` run 76, 2026-11-30, firm): the band's row runs east to x 12625 and into that unit, not into `amr`; **`wl_h0` = NOT `tc2_sr_q`** (`eof` run 104, 2026-12-05, firm): the band's west column does not leave north at (11353,6930), it ends at y 6942 and hooks east into a buried-contact box on the drain of an inverter under `wl`'s VSS rail (pull-down at (11456,6911), weak load east of it), whose gate row is the HSYNC latch's node `tc2_sr_q`. |
| `wl_h0_n` | NOT `wl_h0`: the output of the first inverter of the unit that drives the 4-bit counter's line L3 (`notes/blocks/eof.md`, run 76, piece `hswl3`: pull-down under the mid-right array's VSS rail at (12777,6910), weak load east of it); the gate of the second inverter, `hsw_l3` = NOT `wl_h0_n`. It carries a large diffusion with no gate and no contact (x 12094-12525, y 6999-7085), believed a capacitor; `wl_h0` carries its twin (y 6851-6932). Firm equations; `wl_h0` itself (band H0) has this one gate; its driver is the inverter on `tc2_sr_q` at the band's west end (`eof` run 104) |

## Registers, comparators and their results

| Name | What it is |
|---|---|
| `rsel#` | select line of register # from the address decode (high when the address register holds #) |
| `rsel#_n` | NOT `rsel#` |
| `rsel#_bn`, `rsel#_buf`, `rsel#_bufn` | buffer of a select line: first inverter and output (`rsel12_bufn` is the first inverter of R12's separately built buffer). **`rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` are the four select lines of `cdp4`'s selector, in that order (selects 1-4)** (`regs` run 2, firm; renamed by the refresh of 2026-11-19): each comes up the left bus field on a metal track from south of y 15000 and also feeds a poly row into the gate group at `cdp4`'s bottom-left corner (`busl`, piece `ctl`). So that selector is the read multiplexer of R14-R17 |
| `wr_stb_n` | common write strobe, active low |
| `wr_r#` | write strobe of register #: `rsel#` AND NOT `wr_stb_n`. Followed to their rows by `regs` (run 1): `wr_r13` is the write line of `cdp3`'s row H (so row H is R13), `wr_r14` the line into `cdp3`'s row A (six large cells), `wr_r15` the strobe of `cdp4`'s row R1 lower half (R15), all firm; `wr_r12` reaches the write line of `cdp3`'s row C (so row C is R12), firm since `regs` run 7 (2026-12-19; one `?M` until then) |
| `wr_r#_u` | the load strobe line at the register's latch row, where its join to `wr_r#` is not drawn |
| `r#_b#_a`, `r#_b#_n2`, `r#_b#_q` | register R#, bit #: storage node (loaded from the bus while the strobe is high), its inverse, and the output (= the stored bit) |
| `r#_b#_m#` | the metal straps of a register bit cell (in `cdp1`'s rows: `_m3`, `_m6`; `_m6` was drawn as one net with the output `_q` in row C until 2026-12-23; it lies 20 px south of q's pad and is a metal with no contact, as in row A: `notes/blocks/cdp1.md`, "Run 3", piece `m6`) |
| `r#c_b#_nor`, `r#c_b#_x` | comparator of R#, bit #: NOR(counter bit, register bit), and x = counter bit XOR register bit |
| `r#hc_s#_nor`, `r#hc_s#_x` | comparator of the horizontal counter against R0 shifted one place (R0/2), by slice |
| `sl_eq_r#` | high when the scan line counter equals R5 (vertical total adjust). Leaves the comparator northwards; not followed |
| `r3_b#_mfloat` | (`amr`'s slice, bits 4-7) a short metal x 12946-12968 (bit 7's; -390 per bit), y 5627-5880, that lies over the slice's q diffusion and over the buried contact of q's poly (12946-12976, 5824-5850) and has no contact: it touches nothing (`amr` run 3, 2026-12-12: no hole in any stripped shot at any of the four copies; drawn until then with an uncertain contact on that box, which made it part of `r3_b#_q`) |
| `amr_eq_r#` | high when the 4-bit counter `c4l0`..`c4l3` (on the lines `c4l0`..`cdp1_l4676` (old name)) equals R3 bits 4-7: the wired NOR of `r3c_b4_x` ... `r3c_b7_x` on a diffusion line y 6246-6272 through `amr`'s four slices, load in the first column. It leaves through a buried contact at c0 and runs west to a gate in `tla`'s first cluster (`notes/blocks/amr.md`). Named for the block until its use is traced |
| `hsw_eq_r#` | high when the horizontal sync width counter equals R3's nibble (the end of HSYNC). Not followed |
| `h_eq_r#` | high when the horizontal counter equals R# (R0: end of line; R1: displayed width; R2: sync position) |
| `h_eq_r1_n` | NOT `h_eq_r1` (`eof` run 69, piece `ld566`, 2026-11-24; firm): an inverter of R1's match under `bc2`'s VSS rail at y 17440-17560, the buried contact at the end of its row y 17473 being that unit's output. One wire from a pad (7143,15566), whose poly row comes out of `bc1`'s gate group, by a thin metal x 7144, a poly column under the wide bus metal, the thin metal on south and east to a pad (7384,17866), a poly row under the supply rail x 7470-7520, a metal east and a pad (8272,17821) to a poly row that runs on east to `bc2`'s rail column (`bl0` run 12, `eof` runs 49-52, 69). Inputs of `eof_w15523` = NOR(`h_eq_r1_n`, `eof_w16040`, `rcs_e4`) and `eof_w17345` = NOR(`h_eq_r1_n`, `eof_w16040`) (`notes/blocks/eof.md`). Former name `bl0_w15566` (refresh 2026-11-25) |
| `h_eq_r#half` | high when the horizontal counter equals R0/2 |
| `h_eq_r#_u` | a piece believed to be `h_eq_r#` whose join is not drawn (tracks k7, k8 of the strobe channel) |
| `rc_eq_r#` | high when the row counter `rc` (its seven lines through the upper right array, joined by `ucz`) equals R4 (vertical total), R6 (vertical displayed) or R7 (vertical sync position). `rc_eq_r6` goes down the wiring channel to the strobe channel (its track k4) and **is the data of `bc2`'s latch unit b** (`eof` run 105, 2026-12-05, pieces `r6a`-`r6d`: from the track's diagonal south on x 13175 to a pad (13173,17863), west along the bottom bus through a Z bend to a pad (11331,17690), north by a poly column and a thin metal x 11289 to a pad (11244,16389), and west as a poly row y 16377-16400 onto the end pad (10268,16389) of the latch's data metal; five pads, no gate, no uncertain item; the latch's own name for the line, w15388 of `bc2`, went at the refresh of 2026-12-10); `rc_eq_r7` leaves west along y 6820 and **is the data of latch a of the top-left logic's fifth strip** (`eof` run 86, 2026-12-01, piece `h1e`: one poly row y 6814-6834 from `rdp1`'s row west under the mid-right array's VCC rail to a corner (11984,6824) and south onto the poly above band H1's east pad, the horizontal poly band above the counters that `wl` drew; from the band's west pad `bw` takes the line west to a pad (7031,7560), and one wire runs on from there (a metal north on x 7034 and west along y 6957, the poly row y 6954, a diagonal and the poly column x 5454) onto `tl5`'s poly end at (5453,6350): `busl`, piece `ha`, 2026-11-21; no uncertain item on any of it; `tl5_w3364` = NOT `rc_eq_r7`, `tl5_w3550` = NOT((`clk_lc` AND `rc_eq_r7`) OR `tl5_w3680`), both firm, are its only loads; the band's and the latch's own names for the line are under Former names, renamed 2026-11-21 and 2026-12-01). `rc_eq_r4` is drawn end to end (`notes/blocks/eof.md`): down bundle tracks L2, L7, L6, L5, L9 to the strobe channel's track k15, where it is the data input of the latch gated by `rst_lat` and the input of inverter A (`rc_eq_r4` are aliases of it in `trace/eof.txt`) |
| `hc#_u` | the horizontal counter line at the comparators, where its join to `hc#` is not drawn |
| `db_b#` | **the internal data bus, bit #** (0-7). One net per bit across the chip: the right datapath's data lines (formerly `ubus_b#` in the upper array and `rbus_b#` in the lower one), the central datapath's bit lines (`notes/blocks/bust.md`), R3's data lines, `amr`'s inner lines. It writes R0-R11 by the register widths of the datasheet (`tools/bust_fanout.py`). The bit numbers rest on the counters' carry direction (the comparators) and on that fan-out; bits 0 and 1 also end in the D0 and D1 units of `dbus` (`notes/blocks/dbl.md`). Bits 0-3 are driven onto the bus by the input latches of pins D0-D3 in the data bus column (`dbus`: `db_b#` = NOT `dl#_q_n`), bits 4-7 the same way by the latches and inverters of `dlat` (`notes/blocks/dlat.md`). R10 and R11 are reached from the south (`cdp2`, `cdp3`, 2026-12-17), so no join of the bus rests on the five `?M` stretches in `cdp1`'s rows D/E any more (AMB-019, R85); `cdp2_a_s#_bus`, `cdp2_c_s#_bus` are aliases |
| `ar#`, `ar#_n` | address register bit # and its inverse (rows of the decode array) |
| `ar#_a`, `ar#_n2`, `ar#_q`, `ar#_trk` | nodes of address register bit #: storage node, its inverse, output, and the track that takes it to the decode |
| `ar_load`, `ar_load_n` | load strobe of the address register and its inverse; `ar_load_n` = NOT(`wr_data_e_n` OR (`e_b` AND `wr_addr_sel`)) (marked, `bd2` run 4): with `wr_data_e_n` a transparent latch of `wr_addr_sel`, open while `e_b` is high (`bd2` run 5) |

## Bus control

| Name | What it is |
|---|---|
| `wr_data_sel` | NOR(`rw_d`, `bd2_rs_n`, `cs_d`): a write to the data register is addressed |
| `wr_data_sel_n` | NOT `wr_data_sel` |
| `wr_data_lat`, `wr_data_lat_n` | transparent latch of `wr_data_sel`, open while `e_b` is high |
| `wr_data_e_n` | NOT(`ar_load_n` OR (`wr_addr_sel_n` AND `e_b`)): the upper gate of `bd2`'s gate group, the true side of the address strobe's latch (`ar_load_n` is the other). Marked: both terms come in through uncertain ties (`bd2` runs 4, 5). The name is from run 2's reading, NOT(`wr_data_sel` AND `e_b`), which run 5 withdrew; kept by the refresh of 2026-11-29 because what the net is rests on the marked latch (AMB-067; `ar_load_lat` was proposed) |
| `wr_addr_sel` | NOR(`rw_d`, `rs_d`, `cs_d`): a write to the address register is addressed |
| `wr_addr_sel_n` | NOT `wr_addr_sel`: an inverter south of `bd2`'s gate group (pull-down beside the ground land at (16374,15821), load on the VCC rail x 16491-16538); gates the upper gate's stack (`bd2` run 5; its way out is through an uncertain tie) |
| `bd2_rs_n` | NOT `rs_d` (an inverter under `bd2`'s ground rail; load traced by `bd2` run 3) |
| `bd2_rw_n` | NOT `rw_d`: the inverter below it; south on the metal x 16210 to the read gate |
| `bd2_e_n` | NOT `e_b`: an inverter in the same column (its gate band taps the `e_b` trunk at (16166,17037)); the second input of `dbus_le`'s NOR and an input of the read gate |
| `rd_data_e` | NOR(`bd2_e_n`, `cs_d`, `bd2_rw_n`, `bd2_rs_n`) = `e_b` AND NOT `cs_d` AND `rw_d` AND `rs_d`: a read of the data register, while E is high. Leaves `bd2` south and east to a pad (17080,17949) at the block below the data bus column |
| `bd2_x` | the band that gates the first pull-down of `ar_load_n`: the load poly of `wr_data_e_n`, an alias of it through an uncertain tie (`bd2` run 4); it has no other source |
| `bd2_w15872` | the poly row from the inverter's tie box west under the ground rail's south end to the pad (16274,15873), the thin metal x 16270-16284 and band G_a of the upper gate: an alias of `wr_addr_sel_n` through an uncertain tie (`bd2` run 5). Runs 1-4 had this metal as `wr_data_sel` |
| `bd2_cap#` | `bd2_cap16865`, `bd2_cap17060` (# = the y of the contact): a plain diffusion rectangle with a contact that carries only a dot of metal, joined to nothing, beside the metal of `d7_c` south-west of the data bus column. As `dbus_cap#b`: the capacitors a strap would have put on `d6_b` and `d7_b` (a metal option not taken); which is which is not known (`notes/blocks/bd2.md`, "Run 11") |
| `bd2_w15540` | the poly of the pads (16453,15539) and (16452,15740) and the thin metal between them: gate of the third pull-down of `wr_data_e_n` and of `ar_load_n`'s load; an alias of `ar_load_n` through an uncertain tie (`bd2` run 4) |

## Strobe channel gate column (`notes/blocks/bd1.md`)

| Name | What it is |
|---|---|
| `rc_eq_r4`, `bd1_an` | input and output of inverter A. `rc_eq_r4` is `rc_eq_r4`, R4's match (joined by `eof`; an alias until it is renamed), so `bd1_an` = NOT `rc_eq_r4` |
| `bd1_n#`, `bd1_q` | nodes of the latch on R4's match gated by `rst_lat`: `bd1_n1` the upper half's node (NOT the match while open), `bd1_n2` the lower half's (the match as latched); `bd1_q`, the poly of the upper half's gate G4 and of the lower half's load, is `bd1_n2` (`eof`'s piece `r4lat`: an alias, through the load's tie, firm since `bd1` run 8); `bd1_k`, the wire that leaves the latch west, is `bd1_n2` too (`eof`'s piece `n2out`, 2026-11-19: an alias on firm geometry; the strip under `rst_a`'s gate is a third pull-down of N2, so `bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1` OR `rst_a`)): the latch's output. **It is drawn end to end to its one load, the inverter of `tl4`'s right cluster that makes `rcs_e3`** (2026-11-19): `eof`'s piece `n2w` to (6711,15000), `busl`'s piece `n2` up the left bus field (x 6711, an arm at y 13247, x 6776; no pad, no tap) and `eof`'s piece `n2n` from (6775,10400) by a pad (6947,8710), the track x 6991, the row y 6996 of the left-centre diagonal bundle and `tl5`'s bus poly x 5412 to the row y 3850 of `tl4`; about 23,000 px of wire with no other gate. The names the far end had by place are under Former names (`bd1_k`: old name, now `bd1_n2`; refresh of 2026-12-17) |
| `h_eq_r0half_n`, `h_eq_r0half_q`, `h_eq_r0half_q_n`, `bd1_q2` | the latch on R0-half's match in `bd1`'s lower gate column (`notes/blocks/bd1.md`, "Run 4", 2026-11-28; a copy of the latch on R4's match, 955 px south): `h_eq_r0half_n` = NOT `h_eq_r0half` (inverter B; firm); `h_eq_r0half_q` the lower node N2 (the match as latched: transparent while `ck_out` is high, held low by `rst_a`); `h_eq_r0half_q_n` the upper node N1's diffusion (NOT the match while open), an alias of **`eof_w16432`**: the node's wire is drawn 4,900 px to `eof`'s metal of that name, and the alias runs through the load's tie, firm since `bd1` run 8 (2026-12-30); `bd1_q2`, the poly of gate G4 and of N2's load, is `h_eq_r0half_q` (an alias, through that load's tie, firm too). `eof_w16432` = NOT((`h_eq_r0half` AND `ck_out`) OR `h_eq_r0half_q`), `h_eq_r0half_q` = NOT((`h_eq_r0half_n` AND `ck_out`) OR `eof_w16432` OR `rst_a`) (the gates firm; `h_eq_r0half` marked: AMB-080) |
| `h_eq_r0_q`, `h_eq_r0_q_n`, `bd1_q3` | the latch on R0's match in `bd1`'s gate column, y 15860-16135 (`notes/blocks/bd1.md`, "Run 5", 2026-11-28; of the family of `rdp3_lat`, built to order): `h_eq_r0_q` the storage node, which takes `h_eq_r0` through a pass transistor while `ck_out` is high (CLK low) and is held by a weak device from `rst_a_n` (uncertain: its strip under the plate and one neck); `h_eq_r0_q_n` = NOT `h_eq_r0_q` (marked: the load's tie), the inverter's node; `bd1_q3` its load's plate, which runs south as the gate of the second pull-down of line X's driver (an alias of `h_eq_r0_q_n` through the uncertain ties): `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) |

## Central datapath (`notes/blocks/cdp1.md` ... `cdp4.md`)

None of these rows has a register number yet, so all names are by place. Columns are
`c#`, slices `s#`, counted from the left.

| Name | What it is |
|---|---|
| `r8_b#_*`, `r9_b#_*` | R8 (cdp1 row A) and R9 (cdp1 row C), static register bit cell `cdp1_reg`: `_a` storage node (the bit line while the write line is high), `_n2` its inverse, `_q` output, `_m#` metal straps. Bit order from the data bus (`notes/blocks/bust.md`): R8 slices 5, 4, 1, 0, 3, 2 = bits 0, 1, 4, 5, 6, 7; R9 slice k = bit 5 - k. Renamed from `cdp1_a#_*`, `cdp1_c#_*` (former names) |
| `r8_b4_q`, `r8_b5_q`, `r8_b6_q`, `r8_b7_q` (their routes); `r8_b4_q_n`, `r8_b5_q_n`; `r8_b0_q_n` | (`r8_b0_q_n` = NOT `r8_b0_q`, firm: `notes/blocks/cdp1.md`, piece `g0`, 2026-12-17; the line `tc1` called ns2, old name; its way is in the row of `tc1_ns#`.) R8's bits 4-7 beyond `cdp1`'s row A, each one wire of firm geometry from the bit cell's output line to its loads (`tc1` run 12, `bc1` piece `s01w`, `bc2` runs 2-3, `busl` pieces `ca`-`cd`, `tl6`, `tlb`; 2026-11-21 to 11-27). From the cell each goes west along the top bus field (tracks y 2814, 2858, 2899, 2943 and the rows y 2520-2540, 2568-2582, 2612-2626), down `tl6`'s strip (its tracks x 6059, 6103, 6146 and the crossing field's polys x 6101, 6143, 6187; bit 5 through `tc2`'s nest, pad (6404,6107)), south of y 6350 as poly columns, east as rows of the crossing field (y 7300, 7258, 7214, 7171), down the left bus field to its foot rows (y 14393, 14437, 14870, 14827) and on east as the bottom-centre bus. **Bits 6 and 7 feed `bc2`'s two-bit decode** (`bc2_e15215` = NOT `r8_b6_q`, `bc2_e15085` = NOT `r8_b7_q` and three NANDs; believed the cursor skew); **bits 5 and 4 feed `bc1`'s** (`r8_b5_q_n` = NOT `r8_b5_q`, `r8_b4_q_n` = NOT `r8_b4_q`, `bc1`'s inverters; `bc1_dec01_n` selects DISPTMG's delayed term; believed the DISPTMG skew). No tap on the way. The names gathered here were the track and pad names of the packages that drew the pieces (`tl6`'s p6101, p6143, p6187, `tc2`'s m6404, `tc1`'s bus2814, bus2858, `busl`'s x6603, `bc1`'s s0, s1, s0_n, s1_n), merged by the refresh of 2026-11-29 (Former names). As for every R8 bit, the join of the cell's output to its storage node is the cell's `?B` (`cdp1_reg`, "pt joined to the arm") |
| `wr_r8`, `wr_r9` | the write strobes of R8 and R9, which are the write lines of rows A and C: **row A is R8, row C is R9** (`notes/blocks/wrs.md`) |
| `cdp1_b5_a` | the register-side input of R9's comparator in slice 5 (bit 0): not the register bit but the output of the island `tc1` |
| `ra#_cmp` | the row-address-side input of R9's comparator for bit # (# = 0-4): output of a unit near the right edge whose pull-down is gated by `ra#_drv_in`; with the unit's load (traced in `trace/dbus.txt`, cell `dbus_r9l`), NOT `ra#_drv_in`, the level of pin RA# (firm for all five since `r9c` run 2, 2026-12-23; AMB-012, resolved; `notes/blocks/r9c.md`). The comparator cell's own name for the same net, `cdp1_b#_b` with # = 5 minus the bit, is kept as an alias |
| `ral_stb` | the strobe of the `ral` cells' input pass transistors (metal y 4548 under the band). Followed back and drawn (`trace/ral.txt`): north along x 13862, west along y 4245 (the sixth line of rab's bundle), a cross-under at x 11150-11650, north along x 11068, west along y 2768 with three poly hops, to x 8350, where it is `tc1`'s nested bus metal ns4 (old name under former names). That metal goes south past y 4450 to its end pad (8204,5672) (`trace/tc2.txt`, piece 9), with one contact on the way, (8204,5371), onto a poly that runs east past x 8250 (seen to x 8425, not drawn). From the end pad the line goes on: a poly row west along y 5673, the pad (7748,5673), a metal south, the pad (7750,6065), a poly to the pad (7488,6282), and a metal west along y 6328 past x 6400 (follower: to (6012,6068)). `tl6` drew it on to its port (5755,6350). **Source found** (`notes/blocks/eof.md`, run 78, pieces `stb`, `u7900`, 2026-11-30): from that port a metal staircase runs south (x 5755, y 7019, x 5712, y 7389, x 5625, an arm on `lc1_w7733`'s row, x 5582, y 7608, x 5516) to a pad (5516,7910), whose poly row ends in a buried contact on the output of a wide two-input NOR in the west half of `lc1`'s cluster E (x 5605-5895, y 7790-8065): **`ral_stb` = NOR(`lc1_w7733`, `clk_w`)** (firm; pull-downs 252/20 and 255/18, load 66/36). `lc1_w7733` is latch B's output; `clk_w` is the CLK pin through two inverters (`eof` run 80; its way up to this gate is firm since `eof` run 85, AMB-072), so the strobe can be high only while CLK is low (from the equations, not simulated) |
| `ral_a_s#` | `ral` cell s# (s0-s4 west to east; s0 is RA bit 0's cell), node a: the input pass transistor's far side (strobe `ral_stb`), the diffusion strip y 4479-4494 to the hold device (gate VSS), which joins it to the cell's output (`ra#_drv_in`), and the gate of one pull-down of the cell's NOR (a diffusion wire under the VSS rail, a buried contact, the poly bar y 4322-4344) |
| `ral_a_m#` | the same node in the fourteen copies of the `ral` cell in front of the MA pad drivers (`trace/mal.txt`, tags m0-m13 top to bottom; **copy m# drives MA#**: each output followed to its pad driver) |
| `rst_ma` | **the reset's copy that forces the fourteen MA outputs**: `rst_ma` = NOT `rst_n` (firm), made in `bl0`'s gate group (its gate row y 15412; the line was `bl0`'s w15412), so in `rst`'s sense; the gate of the force pull-down in each MA copy m# (`ral_n1_m#` = NOR(`ral_a_m#`, `rst_ma`)), whose tab `mal` drew as a pad of its own per copy (frc_m0..frc_m13). Followed by `tl1` runs 6, 7 and 8 (2026-11-29; firm): a thin metal x 2690-2703 from a pad (2697,7780) passes the pads of m0-m8 (each a tab) to a pad (2697,13852), a poly row west, a thin metal x 2285 and a poly row back east go round the cells between m8 and m9 (y 13852-14785), and a second thin metal on the track runs from a pad (2697,14785) past m9's pad onto `bl0`'s metal at the pad (2700,15999). **the tabs of m10-m13 are on the same net** (`tl1` run 8, 2026-11-29; firm): the metal runs on south of that pad past the pads of m10-m13 (each a tab) and ends at (2699,18731) over copy m13's output poly row, read as a stub with no contact (`notes/blocks/tl1.md`, Ambiguities, run 8). So all fourteen force pull-downs are gated by the reset copy. North of the pad (2697,7780) the line goes on to the clear of `tl1`'s latch that gates R5's match, `tl1_w5978`, only through one `?M` (AMB-069; `@alias rst_ma tl1_w5978`). Named by the refresh of 2026-11-29 (the line's names `bl0_w15412` and the tabs' are under Former names) |
| `ral_n1_s#`, `ral_n1_m#` | the output of the NOR of `ral` cell s# / MA copy m# (NOR of node a and `rst_cnt` / `rst_ma`): its diffusion (north of the bar, the drain of the `rst_cnt` pull-down, the band above that line's pad) and, through a buried contact, the Z-shaped gate poly of the output inverter; the cell's output = NOT this |
| `cdp1_b#_n2`, `cdp1_b#_ne` | NOR(a, b) and a XOR b |
| `ra_eq_r9` | R9's match: NOR of the five `_ne` of the comparator in `cdp1` row B, high when R9 equals the 5-bit value on the `_b` lines, which are the row address as it goes to the RA pins (`ra#_cmp`; firm, AMB-012 resolved). In slice 5 the register bit is replaced by `cdp1_b5_a`, made by `tc1`. It runs to the row counter's step logic, where it is the input of the inverter that makes `rcs_mu` (contact (4148,3335); AMB-013, resolved; `notes/blocks/r9m.md`) |
| `cdp1_l#` | horizontal lines of the data bus channel, named by their y (the two write-line links this block called lw1 and lw2 are `hsw_eq_r3` and `db_b6`: Former names). East of the block they cross under the supply metal and go on east as the bus to the right datapath (`notes/blocks/bust.md`): `c4l0`, `c4l1`, `cdp1_l4632`, `cdp1_l4676` are the four inputs of `amr`'s comparator (the 4-bit counter `c4l0`..`c4l3`, compared with R3's high nibble; the last two keep their positional names until `bust`'s two `?P` rows are firm); `sl_eq_r5` is R5's match (`sl_eq_r5`, alias); `db_b6` is `amr` c2's inner line, an input there (the data written into the slice's latch); the line between `db_b5` and `db_b6` is the R3 match `hsw_eq_r3` on its way west: its west end is the pad (8353,4981), joined by a metal, a poly row and a thin metal to row B of the latch `tc2_sr` (the latch's clocked clear; `notes/blocks/tc2.md`, piece 7; `eof` run 124) |
| `wr_r11`, `wr_r10` | the write strobes of R11 and R10, which are the load strobes of rows A and C: **row A is R11, row C is R10** (`notes/blocks/wrs.md`) |
| `cdp2_c_s#_mfloat` | the piece of metal on track c of row C's s2..s7, on nothing (the contact once read there is not one: piece `r70`, 2026-12-17) |
| `cdp2_c_s#_bfloat` | the piece of metal at track b's place over row C's latch cell in s2..s7 (x 8555 + 390 per slice, y 7557-7809), on nothing: the through track b ends on its pad (9334,7517) north of the cell, with 25 px of bare ground between (`cdp2` run 3, 2026-12-24, re-read R6; drawn until then as one metal with the track) |
| `cdp2_b_s#`, `cdp2_b_s#_*` | cdp2 row B comparator with a ripple chain, slice #: `_y` = NOR(q, t), `_ne` = q XOR t, `_x` chain output of the slice, `_p1` the inverse of the previous slice's chain output (the inverter's output was called `_o2` until 2026-12-17; its join to `_p1` is firm since that day, `notes/blocks/cdp1.md`, piece `p1`) |
| `cdp2_b_r11_s#_*` | the same nodes of the same cell in `cdp1`'s rows D and E, **R11's comparator** with the row address (`notes/blocks/cdp1.md`, piece `de`, 2026-12-17; firm); # is the array column, s3 = bit 4 .. s7 = bit 0. Its output line is `cdp2_w7128`; `cdp2_b_r11_s7_x`, the end of its chain, is unused |
| `cdp1_s#_mfloat` | three short metals x 9713, 10103, 10493, y 5153-5698, on track b of slices s3-s5 of rows D and E, on nothing (no contact; bare ground at both ends) |
| `cdp2_b_hl` | the row-long line of that comparator, pulled low per bit: believed low while RA > R10 (the complement of RA is on the through tracks). Its load is piece `gh` (its tie a `?B`), and its plate is the second gate row of `cdp2_w7272`: the placeholder `cdp2_w7344` is this net (alias). The comparator's chain input is `vss` (piece `cin`) |
| `cdp2_s0_a`, `cdp2_s0_n` | the two inner nodes of the latch of the cursor's raster range, in the slice-0 position north of the latch rows (x 8334-8622, y 5300-5722; `notes/blocks/cdp2.md`, piece `s0l`, 2026-12-17; firm): `cdp2_s0_a` takes `cdp2_w7092` while `ral_stb` is high and is held by a weak device from the output; `cdp2_s0_n` = NOR(`cdp2_s0_a`, `tc2_r5589`); the output is `tc2_r5718` = NOT `cdp2_s0_n` |
| `cdp2_w#` | a wire of the logic left of `cdp2`'s rows B (`notes/blocks/cdp2.md`, "The logic left of rows B"), by the y of its node or row: the inverter at x 7900-8253, y 6985-7140 (piece `ga`, 2026-11-20; its node was `cdp2`'s w7065), output on a poly row west to a pad (7662,7083) and a metal north, which is `tc2`'s metal of **`tc1_ns3`** (one net, firm; merged into that name by the refresh of 2026-11-29): `tc1_ns3` = NOT `tc2_sr_q` (firm since `cdp2` run 7, 2027-01-01: its two boxes are buried contacts); `rst_b`: the pad (7987,6845) and its thin metal x 7978-8000 south to the pad (7878,8315), an input of the gate cluster beside `cdp3`'s row A (one metal, no contact on the way: `cdp2` run 8, 2027-01-02). Its poly row comes from the west on y 6802, not from the pad (7335,6845) as first drawn (`busl` run 19, 2026-11-24): it is `rst_b`'s (a metal y 6805 from an end pad (6189,6716) in `lc1`'s band; traced to `rst_b` by `eof` run 120), and the pad (7335,6845) with its row and its metal from the west is `rst_cnt`; `cdp2_w7272` = NOT(`cdp2_b_s7_x` AND `cdp2_w7344`), the lower of two series gates at x 8205-8600, y 7230-7400 (piece `gl`), its rows `cdp2_b_s7_x` and `cdp2_w7344` from the east (not followed), its output the second row of the gate above; `cdp2_w7092` = NOT(`cdp2_w7128` AND `cdp2_w7272`), that gate (piece `gu`), its output on a thin metal north from a pad (8290,6997) (not followed); `cdp2_w7128` its row 1: a poly column from a pad (8530,6955), a metal x 8510 north to a pad (8508,6325), a poly row y 6324 east to a pad (8680,6324) and a metal north to a contact (8705,4810) on a diffusion land (piece `wn`; the land's gate is `cdp1`'s, undrawn); `cdp2_w7092`'s metal ends north on a pad (8290,5327) with a poly row east **to the pass gate of the latch `cdp2_s0_a`** (2026-12-17). **`cdp2_w7128` is the row-long line of the undrawn rows D and E of `cdp1`** (a metal x 8944 from its load, piece `hl`, to the contact (8943,5132)): believed R11's comparator, high while RA <= R11 |
| `cdp2_a_s3_mfloat` | a short metal x 8936-8956, y 6075-6345, over slice s3's latch cell in `cdp2`'s row A, at the place of the other slices' track b; bare ground at both ends, no contact: it touches nothing |
| `cdp2_ch#_#` | a line of channel 1, named by its y |
| `cdp3_c_c#_*`, `cdp3_h_c#_*` | cdp3 rows C (6 bit) and H (8 bit), static register bit in column #: `_x`, `_q1`, `_q` as in cdp1 |
| `cdp3_cw_c#`, `cdp3_hw_c#` | west outputs of those bits, in the sense in which the bus writes them (NOT `_q1`, which is NOT the written node `_x`; firm). `cdp3_hw_c7` .. `c0` reach the left array's rows s0-s7 (`busl`, piece `h8`) and `cdp3_cw_c7` .. `c2` its rows s8-s13 (`busl`, pieces `w6` and `e6`, by `lc3`'s six poly rows of the crossing field, renamed onto them by the refresh of 2026-11-24; `bl0`; `eof`'s `eof_mxn_s#`) |
| `cdp3_cq_c#`, `cdp3_hq_c#` | read outputs of those bits, to the pass transistors onto bus N |
| `rd_b#` | **the read bus of R12-R17, data bit #** (`cdp4` run 4, 2026-11-21, firm; named by the refresh of 2026-11-24, former names `cdp3_n_c(7-#)`: bus N of datapath column K is `rd_b(7-K)`, since `d#_out_n` = NOT `rd_b#` for all eight bits, firm). `cdp3`'s bus N row of column K `cdp3`'s bus N row of column # (R12 and R13 through the pass transistors gated by `rsel12_buf`, `rsel13_buf`) and `cdp4`'s selector output row of slice K (R14-R17) each end on a contact pad on one thin metal track east of the datapath (c7 x 10897 ... c0 x 11201, pitch 43.5): the track starts on `cdp3`'s pad (y 10360-10664), passes through `cdp4`'s pad (y 13333-13636) and runs south to a corner in the bottom bus (y 17910-18298), where it turns east; columns 1-7 are drawn on east through three poly hops and round a staircase of poly columns to six tracks x 16580-16798 that go north from y 17380 (columns 2-7) and a poly column into a gate group at (16148,17480) (column 1) (`cdp4` runs 5, 6); the six tracks run north to the data output units: columns 2-5 to end pads beside `d5_out_n`..`d2_out_n`'s, column 6 by a poly to the fifth unit, and **column 7 is `rd_b0`: `d0_out_n` = NOT `rd_b0`, so column 7 is data bit 0** (`cdp4` run 7, firm), column 0 by `regs` (piece `n0`) to the gate of the inverter `d7_out_n`. No other contact on any track. `cdp4_rst` pulls every one low while none of R12-R17 is read |
| `rsel12_buf`, `rsel13_buf` (in `cdp3`) | the read selects of R12 and R13 are the gates of the read pass transistors of `cdp3`'s rows E (row C onto bus N) and F (row H onto bus N) (`busl` run 8, 2026-11-20: one metal track each up the left bus field, no uncertain item; `cdp3`'s own names for the two gate lines are under Former names) |
| `cdp3_w#` | a wire of the logic west of `cdp3`'s large cells (`notes/blocks/cdp3.md`, "West logic"), by the y of its row: `cdp3_w8063` = NOT `clk_lc`, the unit U1 of the gate column x 7460-7800 (y 7940-8060; 2026-11-20); **U1's input is `clk_lc` = NOT `ck_out`** (the wide clock inverter at x 7475-7780, y 8660-8845, piece `ckb`: its output drives U1 by a pad (7400,8778), a poly column and a metal x 7316, and `lc2`'s latch C enable by a staircase line to (6450,8301)), so `cdp3_w8063` is a buffered `ck_out`; `cdp3_w8063` leaves on a metal x 7837 and is the enable of the cursor match latch beside row A |
| `cdp3_a_c#_ffloat` | the piece of metal at line f's place in row A and the top of channel B in column # (2..7; x 8513 + 390 per column, y 8052-8828), on nothing: it ends 16 px short of the pad of line f's link in c2, c3, c5, c6 (y 8862) and 290 px short in c4, c7 (y 9144), and line f begins on that pad (`cdp3`, 2026-12-24, re-read R6 and its review round 8; drawn until then as one metal with `cdp3_f_c#`). No contact and no arm on it |
| `cdp3_bl_c#`, `cdp3_f_c#` | column lines e (bit line), f and g. **The bit lines of c2..c7 are data bus bits 5-0** (`notes/blocks/cdp3.md`, 2026-11-20: each is one metal with `cdp2`'s bus line of its slice, so the bit lines of c2..c7 are `db_b5`, `db_b4`, `db_b3`, `db_b2`, `db_b1`, `db_b0`. Column c2's is named `db_b5` since the refresh of 2026-11-20 (a firm join). Those of c3..c7 are named `db_b4`..`db_b0` since the refresh of 2026-12-17. c1's is `db_b6` (one name since the refresh of 2026-12-23), one metal with `cdp2`'s bus line x 8076, and c0's (`cdp3_bl_c0` (old name)) is `db_b7`, followed from `cdp1`'s pad (9290,5070) round the west logic: both firm, 2026-12-17). Line g of columns c2..c7 is the memory address counter's bit 13..8 (`mac#`, its own row). **The bit lines `cdp3_bl_c0`..`c7` run on south through `cdp4`'s R15 comparator row without a contact to the data contacts of R15's latch** (`cdp4`'s in tracks; `cdp4` run 3, firm; one name since the refresh of 2026-11-20), so R12, R13, R14 and R15 are written from the same eight lines; the data bus, `db_b7`..`db_b0` (2026-12-17). **`cdp3_f_c2`..`c7` are the buffered outputs of R14's latch** (`cdp3` row A, firm) and one metal each with `cdp4_a_s2`..`s7`, the read selector's source a: both names are kept, the second being the selector cell's own pin name made from its template |
| `bus_eq_r15`, `g_eq_r14` | the match lines of the two comparators on R15 and R14 in the central datapath (firm; named at the refresh of 2026-11-20: `cdp3` had called them lines k_b and k_c of the NAND beside its row C, whose two inputs they are). `bus_eq_r15` = NOR(`cdp4_xr_s0_ne` .. `cdp4_xr_s7_ne`): high when all eight lines `mac0`..`mac7` equal R15's latch outputs (`cdp4` run 3); it leaves the comparator's diffusion line under column 0's VSS rail by a contact (7555,11118), a metal track north at x 7555 and a pad (7554,9450) onto the poly row y 9450 (`busl`, piece `kb`). `g_eq_r14` = NOR(`cdp4_xr_c2_ne` .. `cdp4_xr_c7_ne`): high when line g (`mac8`..`mac13`) equals R14's latch outputs in all six columns (`cdp3` row A); it runs by a buried contact, a poly, a pad and the thin metal x 8336 to the NAND's gate 2. "bus" and "g" stand for the compared lines, the memory address counter's bits (firm, 2026-12-19), so the NAND, NOT(`bus_eq_r15` AND `g_eq_r14`), is low while the counter equals R14 and R15. The NAND's output is `cur_eq_n` (next row) |
| `cur_eq_n`, `cur_eq`, `cur_eq_q`, `cur_eq_q_n` | the cursor match in `cdp3` (2026-12-17; firm as equations, "cursor" believed with the compared lines). `cur_eq_q_n` = NOT((`cdp3_w8063` AND `cur_eq`) OR `cur_eq_q`) (firm) is the latch pair's other output: the track that `busl` named by its x, busl_x7122 (old name, renamed by the refresh of 2026-12-17), and its poly into the bottom-centre logic. `cur_eq_n` = NAND(`bus_eq_r15`, `g_eq_r14`), low when all fourteen lines match R14 and R15; `cur_eq` = NOT `cur_eq_n`; `cur_eq_q` = NOT(`cur_eq_q_n` OR (`cdp3_w8063` AND `cur_eq_n`) OR `rst_b`): the match latched while `ck_out` is high, held while it is low, cleared by the reset. The other half of the pair, `cur_eq_q_n` = NOT(`cur_eq_q` OR (`cdp3_w8063` AND `cur_eq`)), is the same match active low and is what leaves the block (`notes/blocks/cdp3.md`, "The cursor match latch") |
| `db_b7` (the wire once labelled cdp3_k_a) | no longer in the trace (2026-12-17): the notes' name for a piece of `db_b7`, the metals x 7835 and x 7772 beside `cdp3`'s row C (`notes/blocks/cdp3.md`, "Data bus bit 7"); the documents keep it until the coordinator's rename (this row was headed `cdp3_k_a`: old name, renamed by the refresh of 2026-12-17) |
| `cdp3_l#` | a line of channel B, named by its y |
| `cdp4_lc_s#_*`, `cdp4_lr_s#_*`, `cdp4_ldr_s#_*` | cdp4 latch rows C (8 bit), R1-lower (8 bit, upside down) and D (6 bit), slice #: `_a` storage node, `_n2` inverse, `_q` output, `_x2` internal strap |
| `cdp4_ld6` | the load strobe of latch row D (6 bits); row C's (8 bits) is `bc1_ld_a`. The strobe of row R1's lower half is R15's write strobe `wr_r15` (`regs` run 1, firm; renamed by the refresh of 2026-11-19) |
| `cdp4_xr_s#_ne`, `cdp4_xr_s#_nor` | the comparator cell of slice # in the upper half of `cdp4`'s row R1 (`notes/blocks/cdp4.md`, run 3): `_nor` = NOR(`mac(7-#)`, `cdp4_lr_s#_q`); `_ne` = NOT((`mac(7-#)` AND `cdp4_lr_s#_q`) OR `_nor`) = the bus line XOR R15's latch output, the gate of that slice's pull-down on the match line `bus_eq_r15` |
| `cdp4_xr_c#_ne`, `cdp4_xr_c#_nor`, `cdp4_la_c#_*` | the same two cells of `cdp4` placed in `cdp3`'s row A, column # (2..7; `notes/blocks/cdp3.md`, "Row A"): `cdp4_la_c#_a`, `_n2`, `_q`, `_x2` are R14's latch (written from `cdp3_bl_c#` on `wr_r14`; `cdp3_f_c#` = NOT `_n2` is its buffered output), `cdp4_xr_c#_nor` = NOR(`mac(15-#)`, `cdp4_la_c#_q`) and `cdp4_xr_c#_ne` = `mac(15-#)` XOR `cdp4_la_c#_q`, the gate of that column's pull-down on the match line `g_eq_r14`. The `cdp4_` prefix is the cell's, not the place's |
| `cdp4_in_s#`, `cdp4_in#b_s#`, `cdp4_in#_s#` | data inputs of those rows |
| `cdp4_w#` | a wire of `cdp4`'s wiring east of the datapath, by the x of its track: `cdp4_w10808` is the thin metal x 10808 between pads (10804,3636) and (10808,15738), a through line with no tap (`cdp4` run 12); a poly row leaves each pad: east at the top, to a pad (11652,3635) and a thin metal along y 3636 with a tap at (12000,3636) onto the input of `tr1`'s inverter A (the wire `tr1` called w12005, an alias: `tr1_w11960` = NOT `cdp4_w10808`; `cdp4` run 14), a second tap (13345,3636) and an end pad (13560,3636), each with a poly into an undrawn gate of the same row (`cdp4` run 15); at the bottom, west under `bc2`'s VCC rail to the plate of a depletion load of an undrawn unit of `bc2` (read, not drawn): the net is that unit's output **`cdp4_w10808` = NOT `eof_w15955`** (`eof` run 69, piece `u15826`, 2026-11-24; firm): the undrawn unit of `bc2` is drawn; the row from the bottom pad is the head of its load's plate. |
| `cdp4_n_s#` | output node of the 4-way selector, slice #: one net with `rd_b(7-#)` (an alias since `cdp4` run 4, 2026-11-21: the read bus track joins the two rows) |
| `cdp4_a_s#`, `cdp4_b_s#`, `cdp4_c_s#`, `cdp4_d_s#` | the selector's four sources per slice |
| `cdp4_rst` | gate of the pull-down on every selector node `cdp4_n_s#`. **= NOR(`rsel14_buf`, `rsel13_buf`, `rsel17_buf`, `rsel12_buf`, `rsel16_buf`, `rsel15_buf`)**: the gate group at `cdp4`'s bottom-left corner (x 7550-7870, y 13640-14055; `notes/blocks/cdp4.md`, run 2, traced, no uncertain item). Its poly ends in a buried contact on the gate's output diffusion (AMB-038, reading (a)) |
| `rsel13_buf`, `rsel12_buf` (in `cdp4`'s corner NOR) | the second and fourth gate rows of that group (y 13759 and y 13873 at x 7550-7715). **Joined 2026-11-20 (`busl` run 8, pieces `r13`, `r12`, no uncertain item)**: they are `rsel13_buf` and `rsel12_buf`, each by a pad on its track in the left bus field ((6495,13744), (6452,13854)) and a poly row east. The open-join labels the rows had are under Former names (renamed by the refresh of 2026-11-20) |

## Left array (`notes/blocks/larr.md`): the 14-bit memory address counter

Row tags `s0` ... `s13` are rows from the top; which MA bit each is has not been fixed.

| Name | What it is |
|---|---|
| `larr_n#_s#` | inverters of the row: `_n2` = the stored bit Q, `_n3` = NOT(carry-in XOR Q), `_n4`, `_n5` = the value sampled into the latch part |
| `larr_g#_s#` | storage node of the bit (`g6`) |
| `larr_x#_s#` | `_x1` dynamic node that takes the incremented or the loaded value; `_x2` = NOT `larr_ld` |
| `larr_ld_s#` | value offered for loading, from the right: the output of the row's reload latch (cell `larr_rl`, `notes/blocks/larr.md`, "Reload latch"), = NOT `larr_rlq_s#` = `eof_nbox_s#` latched (a hold device, gate `vss`, joins it back to `eof_nbox_s#`) |
| `larr_rlq_s#` | the inner node of the row's reload latch: NOT `eof_nbox_s#` (pull-down under `eof_nbox`'s poly column, load under `eof_ga`'s metal); the gate of the pull-down of `larr_ld_s#` |
| `larr_y_s#` | line Y: the new value behind the pass gate of Vm5, pulled to `vss` by `mac_clr_y`, inverted by `eof_pdg_s#`, and held from `eof_wstrap_s#` (Y inverted twice) by a hold device (`larr` run 8, cell `larr_yhold`); line Z, the value written back to the bit through the pass gate of Vm6, is `eof_wstrap_s#` |
| `larr_a_s#`, `larr_mid_s#` | internal nodes of the incrementer |
| `larr_cin_s#`, `larr_cout_s#` | carry in and out of a row (the carry out of each group's last row, `larr_cout_s6`, `larr_cout_s9` and `larr_cout_s13`, ends on a poly band below the row that gates nothing: `larr` run 6, 2026-12-19) |
| `larr_h_s#` | line H along a row boundary: **the compared line of the row above** (`eof`'s piece `hj`, run 44, firm: `larr_h_s1` .. `s6` are `mac0` .. `mac5`, `larr_h_s8` is `mac7`, `larr_h_s9` is `mac8`, `larr_h_s11` .. `s13` are `mac10` .. `mac12`; the cell's own name, kept as an `@alias`). `larr_h_s7`, `larr_h_s10` and `larr_h_s14` are the same line in the two gaps between the carry groups and below row s13, drawn in place by `larr` run 6 (2026-12-19): `mac6`, `mac9` and `mac13`, the compared lines of rows s6, s9 and s13 (`@alias` in `trace/larr.txt`). The line's buried contact under rail E is firm since that run |
| `larr_l#_g#`, `larr_l#nc_s#` | group carry lines and their pieces |
| `larr_msrc_m#` | the source line of MA output stage m# (`mal`'s copy m#, which drives MA#): a thin metal of the bundle west of the left column (m0-m8), a pad and the poly row that is the gate of the stage's input inverter (cell `larr_mainv`); m0-m13 are one net each with `larr_h_s1` .. `larr_h_s14`, the compared lines of counter rows s0-s13 (`mac0` .. `mac7`, `mac8` .. `mac13`; `notes/blocks/larr.md`, "The source lines of m0-m4" and the sections after it, 2026-12-19; the cell's own name, kept as an `@alias`) |
| `larr_mdat_m#` | NOT `larr_msrc_m#`: the output of the input inverter of MA output stage m#, which is the data input of the stage's latch (the far side of its pass transistor, strobe `ck_out`) |
| `mac#` | **the memory address counter's bit #** (0-13), as the rest of the chip sees it: the compared line of row s# of the left array, = NOT `eof_pdg_s#` = line Y of the row inverted twice, so the new value in the stored bit's own sense (firm). Each is one net from the row's east cell to three places: `larr`'s line H (`larr_h_s(#+1)`) and the input of MA#'s output stage (`larr_msrc_m#`); the comparator with R15 (`mac0`..`mac7`) or R14 (`mac8`..`mac13`); the data of `cdp4`'s latch row C (bits 0-7) or D (8-13), the light pen's copy. Row s# is address bit # by the fourteen MA output stages (`larr` run 6, 2026-12-19, firm). Named by the refresh of 2026-12-19; until then `cdp4`'s channel-1 bus lines of slices s7..s0 and `cdp3`'s lines g of columns c7..c2 (Former names) |
| `mac_clr`, `mac_clr_y` | the reset of the memory address counter, two copies, each NOT `rst_n` (firm, `notes/blocks/bl1.md`): `mac_clr` (`larr`'s Vm1) pulls the stored bit of every row low, `mac_clr_y` (the segmented metal x 3948-3966) line Y of every row |
| `mac_cnt`, `mac_ld` | what the memory address counter takes next: `mac_cnt` (Vm2) passes the incremented value, `mac_ld` = NOT `mac_cnt` (Vm3) the value offered for loading (`larr_ld_s#`) onto the row's node X1. `mac_cnt` is `rst_lat`'s sense, four inverters late (firm; `notes/blocks/bl1.md`) |
| `mac_ck_lo`, `mac_ck_hi` | the memory address counter's two clock phases, made from `ck_out` so that they do not overlap (firm; `notes/blocks/bl1.md`): `mac_ck_lo` (Vm5) = NOT `ck_out_buf` AND NOT `mac_ck_hi_dly`, high while `ck_out` is low, passes the new value to line Y; `mac_ck_hi` (Vm6) = `ck_out_buf` AND NOT `mac_ck_lo_dly`, high while `ck_out` is high, writes it into the stored bit. `larr`'s Vm4 is tied to `vss` |
| `ck_out_buf` | `ck_out` through two inverters (`bl1_ck_n` = NOT `ck_out` between them), the clock of the two-phase driver of `mac_ck_lo` and `mac_ck_hi` (`notes/blocks/bl1.md`) |
| `bl1_ck_n`, `mac_ck_lo_n`, `mac_ck_hi_n` | the node between the two inverters of each of the driver's three inputs: NOT `ck_out`, NOT `mac_ck_lo`, NOT `mac_ck_hi` |
| `mac_ck_lo_dly`, `mac_ck_hi_dly` | `mac_ck_lo` and `mac_ck_hi` through two inverters, each back to the driver of the other phase, which it holds off |
| `bl1_w#` | a node of the bottom-left gate column (`notes/blocks/bl1.md`), by its y: `bl1_w16670` = NOT `eof_w16213` and `bl1_w16628` = NOT `bl1_w16670`, the two slow stages (each with a large diffusion as a capacitor) before `mac_cnt`; `bl1_w17430` = NOR(`mac_ck_hi_dly`, `ck_out_buf`) and `bl1_w17700` = NOR(`mac_ck_lo_dly`, `bl1_w17582`), the gates of the two pull-ups; `bl1_w17582` = NOT `ck_out_buf`; `bl1_w17301`, `bl1_w17690` the metal islands of the MOS capacitors on `mac_ck_lo` and `mac_ck_hi` |

## Top-centre island and bottom-centre block

| Name | What it is |
|---|---|
| `tc1_l4_out`, `tc1_r#_out` | the island's remaining internal outputs: `tc1_r1_out` = NOT R9 bit 0; `tc1_r2_out` = NOR(R9 bit 0, `ras_shift`); `tc1_r5_out` = NOT((`tc1_i` AND `ras_o0_sel1`) OR (`tc1_g` AND `ras_o0_sel2`)), `tc1_r4_out` its inverse; `tc1_l4_out` = NOR(`ras_o0_sel2`, `tc1_w1`), leaves west |
| `tc1_g`, `tc1_i`, `tc1_w#`, `tc1_x#` | the island's other inputs and channel lines. `tc1_w1` = NOR(`r8_b0_q_n`, `r8_b1_q`) = R8 bit 0 AND NOT bit 1, high in interlace mode 1, "interlace sync" (firm; `notes/blocks/cdp1.md`, piece `g0`, 2026-12-17). `tc1_g` and `tc1_i` are used where the selector uses `ras_o0_alt2` and `ras_o0_alt1`; each is the output of a small inverter west of the selector (`notes/blocks/fld.md`), and they are **not** shown to be the selector's two nets |
| `tc1_x1` | NOT `ras_o0_sel1` (an inverter below R8's row, `notes/blocks/shm.md`); runs west past the island and into the logic west of the selector (`notes/blocks/fld.md`), from the contact (7055,4478) by poly and metal to a gate of the NOR `tc2_o5175` at (6500,5132) (`notes/blocks/tc2.md`). Its channel metal x 7053 also runs north: the ring gate of the driver `tc1_o4020`. A small inverter there, `tc1_o4280` = NOT `r7_b0_q` (read as NOT `ck_a` until `mra` run 12, 2026-12-12: the row of `r7_b0_q`), may be on this line too; that join is not drawn (`notes/blocks/tc1.md`, Ambiguity 17; AMB-020; open join `tc1_x1_u`). The channel metal x 7053 runs north past the driver (contact (7054,4092)) to (7054,3134), with a tap at about (7055,3730) not looked at. The poly row y 4383-4401 that `tc1` labelled `tc1_x1_u` is the output of `tcw`'s last inverter, NOT `tcw_o3820` (`notes/blocks/tcw.md`, runs 2 and 6): if `tc1`'s assumed joins hold, `tc1_x1` has two drivers |
| `fld_a_in`, `fld_b_in` | gates of the two inverters whose outputs are `tc1_g` and `tc1_i` (`notes/blocks/fld.md`). `fld_a_in` = NOT((`rst_ck` AND `tcw_b`) OR `tcw_o3820` OR `rst_c`): pull-downs in the gate group west of the island (the one gated by `rst_c` on a strip under `tcw_b`'s thin metal, t (6475,3912): `notes/blocks/fld.md`, run 2), load and third pull-down east of the ground rail (`notes/blocks/tcw.md`, run 2); it is also the third gate input of `tcw_o3820` (supply assignment of the rails: AMB-014). `tcw_b` = NOT `tcw_c` (`tcw` run 6), so while `rst_ck` is high `fld_a_in` = `tcw_c`. `fld_b_in` = `rc0_q_buf_n` XOR `tc1_g` (output of the first XOR cell) |
| `fld_y_b` | the metal input of the second XOR cell west of the selector: `ras_o0_alt1` = `rc0_n` XOR `fld_y_b`. Pulled low through `tcw_c` in the gate group west of the island (`fld_y_b` = NOT `tcw_c`; load traced in `tcw` run 2; AMB-014) |
| `tcw_b`, `tcw_c` | with `rst_ck`, the three gate inputs of the group at x 6380-6700, y 3880-4220 (top-centre west), named by place: pads (6400,4005), (6455,4045), (6318,4135), each with a thin metal from the north. `rst_ck` and `tcw_c` are also gates of the AND-OR-invert above the group (pads (6400,3788), (6318,3740)). **`tcw_b` = NOT `tcw_c`**: an inverter east of the ground rail at y 3630-3750 (pull-down (6570,3706) on the east end of `tcw_c`'s gate row, load (6652,3711), output through a buried contact (6608,3650) onto the poly row to the pad (6468,3650) of the thin metal; `notes/blocks/tcw.md`, run 6, 2026-12-22). `tcw_c` is the true output of `tl5`'s latch c. The first input is `rst_ck` (renamed 2026-11-19, see Former names) (`notes/blocks/eof.md`, run 2): its metal x 6105 runs south from `tl6`'s strip to `trunks`' line S, the output of the lone inverter of the input buffer row; a contact (6427,7648) on the way taps it onto a poly row east to a gate group at (7540-7670, 7600-7750), not traced |
| `tcw_o#` | output node of a pull-down stack of the gate column west of the island, named by its y under the ground rail (`notes/blocks/tcw.md`). `tcw_o3820` = NOT(`fld_a_in` OR (`rst_ck` AND `tcw_c`)), leaving on a pad (6648,3785) and a thin metal to a pad (6646,3986), whose poly gates a third pull-down of `fld_a_in`: the two are a cross-coupled pair, a latch gated by `rst_ck`; with `tcw_b` = NOT `tcw_c` a D latch on `tcw_c` (`tcw_o3820` = NOT `tcw_c` while `rst_ck` is high). It is also the bus metal x 6362, y 3831-4266 (buried contact (6467,3833) on the node's west arm, `tcw` run 6), the gate of the column's last pull-down. `tcw_o3550` = NOT `rst_c` (an inverter), which leaves on the bus metal x 6362, y 3441-3570 (firm since `tcw` run 6). `tcw_o3326` (two stacks joined on their east side by a diffusion strip) is a node inside the gate `tcw_o3240`, not an output. **The four gates at y 2690-3460 are a master-slave toggle flip-flop** (`notes/blocks/tcw.md`, run 5, 2026-12-22; believed from the equations): master `tcw_m6362a` = NOT((`lc3_w9947` AND `tcw_m6320`) OR `tcw_o2993` OR `rst_c`) and `tcw_o2993` = NOT((`lc3_w9947` AND `tcw_o3240`) OR `tcw_m6362a`); slave `tcw_m6320` = NOT(`tcw_o3240` AND (`tcw_o2993` OR `lc3_w9947`)) and `tcw_o3240` = NOT(`tcw_m6320` AND `tcw_o3550` AND (`tcw_m6362a` OR `lc3_w9947`)). `tcw_m6320` changes at each falling edge of `lc3_w9947` and `rst_c` puts it low. `tcw_o3240` is the top node of the stack at y 3232-3410 and, by a buried contact (6462,3211) and the pad (6272,3178), the bus metal x 6276 that runs on north through `tl6` to the metal x 7100 of `tc1`'s island (gates of `tc1_o3095` and `tc1_o3353`). `tcw_o3115` is the node inside the gate `tcw_m6320` (between its two parallel pull-downs and the series transistor gated by `tcw_o3240`) |
| `tcw_m#`, `tcw_m6362a` | a thin vertical metal of the bus west of the gate column, named by its x (and a letter where one x holds two nets). `lc3_w9947`: pads at y 2745, 2915, 3135, 3393: gates four pull-downs (a common enable or clock); comes from the south: its metal ends on a pad (6275,4405) at the top of a vertical poly under the six bus metals; by `tl6`'s and `tc2`'s `lc3_w9947` and `eof`'s piece `ck5` it is one net with `lc3_w9947`, the clock of the left-centre ripple counter (one name since 2026-11-19; driven by the inverter `lc3_w9947` = NOT `eof_w15127`, firm since `bc1` run 6, 2026-12-27). `tcw_m6320`: pads at y 2787, 3263, 3655; the output of the toggle flip-flop of the column (its load and tie at (6654,3131), on it by the pad (6616,3272) and a thin metal; `tcw` run 5). `rst_c`: pads at y 2875 (a poly to the rail) and 3526. `tcw_o3240` (x 6276): pads at y 2958 and 3178, where the metal ends. `tcw_m6362a`: from the pad (6357,2833) to (6362,3356); the output of the top pair of the column (AMB-016). The two metals south of it on the same x are `tcw_o3550` (pads (6361,3441), (6361,3570)) and `tcw_o3820` (pads (6360,3831), (6362,4266)) |
| `cdp1_fx_n2`, `cdp1_fy_n2`, `cdp1_fx_b`, `cdp1_fy_b` | names that the comparator cell's template gives the two copies west of the selector: `_n2` the cell's internal NOR of its inputs; `cdp1_fx_b` is an alias of `tc1_g`, `cdp1_fy_b` of `fld_y_b` |
| `tc1_ns#` | north-south lines ns1-ns6 east of the island. `tc1_ns2` (old name: `r8_b0_q_n` since the refresh of 2026-12-17) = NOT `r8_b0_q` (firm; `notes/blocks/cdp1.md`, piece `g0`, 2026-12-17; x 8132-8148, from a poly out of that gate in the datapath's slice-0 position) runs north to the bus line y 2727, west through the top bus field in poly to a pad (6773,2790), and south on the thin metal x 6765-6785 (`tc1_ns2`, aliased to it) to gate 1 of the second driver `tc1_o3740`. `tc1_ns3` south of the island (`trace/tc2.txt`, piece 11): the thin metal x 7902 over `rax`'s five units without a contact to the pad (7899,5633), a poly row west along y 5632, a poly south along x 7605, the pad (7660,6193), a metal x 7661 south past y 6400 (not followed). North of the island `tc1_ns3` leaves east on the bus line y 2727 to the pad (11065,2725), the input of the HSYNC inverter pair (`eof` run 93; `eof_w11065` (old name) an alias until the refresh) |
| `tc1_o#` | output node of a gate in the columns west of the island's channel, named by its y (`notes/blocks/tc1.md`). `tc1_o4020` = NOR(`tc1_g`, `tc1_x1`): a wide driver at x 6800-6990, y 3925-4222 with a strong load; leaves on the channel metal x 7133-7152, a poly through the top bus field and the bus metal y 2641 going east over the datapath, by three hops to select A's pad (11241,3333) of the VSYNC switch (`eof` run 93; `eof_w14566` (old name) an alias until the refresh). `tc1_o3740` = NOR(`r8_b0_q_n`, `tc1_x1`) (gate 1 arrives on the thin metal `r8_b0_q_n`, gate 2 on the thin metal `tc1_x1_u`): the second driver, north of the first (x 6690-7035, y 3600-3900); leaves on a metal that runs north, west along y 3653-3665 and north again at x 6941-6956 to a contact (6948,2977) and, across an uncertain metal (`notes/blocks/tc1.md`, Ambiguity 20, join J6), on into `tc1_m7056` (aliased to it) and east on the bus line y 2598 to select B's pad (11198,3289) of the VSYNC switch (`eof` run 93). `tc1_o2950` = NOT `r4_b0_q`: cell D, a pull-down under the rail with a load of its own north of cell C (x 6690-6990, y 2800-2990); its output band ends in the box (6936-6974, 2944-2972), drawn as an uncertain buried contact onto `tc1_p3051` (aliased to it; join J4), which makes it gate row 1 of cell C. That the contact (6948,2977) of `tc1_o3740`'s thin metal is on the same band (J5) is not drawn. `tc1_o4280` = NOT `r7_b0_q` (NOT `ck_a` until `mra` run 12, 2026-12-12): the output node of a small inverter south of that driver (a strip under the rail, x 6803-6934, y 4270-4293). It runs up to `tc1_x1`'s pad (6962,4268); the join is not drawn (`notes/blocks/tc1.md`, Ambiguity 17), so it has no destination in the trace. `tc1_o3527` = NOR(`tc1_o3353`, `tc1_o3095`): cell B, the NOR north of the second driver (x 6690-7160, y 3405-3625); its poly runs south under the channel metal x 7048-7068 to the contact (7011,3852), and the channel metal x 7003-7023 takes it south out of the package at y 4450. `tc1_o3353` = NOR(`tc1_m7100`, `tc1_l4_out`): cell A, the next NOR north (x 6690-7160, y 3240-3420); its output is a C-shaped poly (y 3345-3362 / x 7137-7154 / y 3472-3492) that is cell B's gate row 1. `tc1_o3095` (formerly named as the channel metal x 7003-7023) = NOR(`tc1_p3051`, `tc1_x1`, `tc1_m7100`), with `tc1_p3051` = `tc1_o2950` if join J4 holds: cell C, the three-input NOR north of cell A (x 6690-7080, y 2940-3240); it leaves by the contact (7010,3093) on the channel metal x 7003-7023, which ends on cell B's gate row 2 |
| `tc1_m#` | a thin vertical metal of the gate columns west of the island's channel, named by its x. The metal x 6817 (now `r4_b0_q`, refresh 2026-11-24) passes over the driver `tc1_o4020`; no contact is drawn there (`notes/blocks/tc1.md`, Ambiguity 12), nor over cell B's buried contact (Ambiguity 18); its north end is a contact (6815,2833) on a pad whose C-shaped poly is the gate of cell D's pull-down (`tc1_o2950`); from its foot (6797,4372) it runs south to a pad (6796,4829), west on a poly row to a pad (6492,4828), by metal west, south along x 6364 and in three steps to a pad (6533,6152), and from there on a poly going south past y 6400 (`notes/blocks/tc2.md`): it is driven from the south: **it is `r4_b0_q`** (`busl` run 18, piece `yb`: the poly runs on to a pad (6538,6717), a thin metal y 6718 / x 7468 and `bw`'s pad of bus line B; an alias of `r4_b0_q` until a refresh). `tc1_m7056`: the L-shaped metal y 2933-2948 / x 7049-7063 from the box of Ambiguity 20 to the contact (7054,2812), with the poly from there to the contact (7425,2596) and the bus metal y 2598 going east over the datapath (drawn to x 8350; the follower ends it at (9056,2595)); aliased to `tc1_o3740` across an uncertain metal. `tcw_o3240`: the upper piece of the channel metal x 7091-7110, ending south on the contact (7100,3180), whose poly is gate row 1 of cell A (`tc1_o3353`) and a gate of the next cell north; the metal goes north to y 2769, west along y 2762-2776 and north to a contact (6946,2680) on a pad of the poly row y 2652-2666, which comes from the west under the rail x 6858-6906. It is the bus metal x 6276 of `tcw` (`tc1` run 12, 2026-11-27: its row y 2652-2666 runs west to a pad (6469,2661) and `tl6`'s metal), driven there: the inverse output of the toggle flip-flop (`tcw` run 5) |
| `tc1_p#` | a poly of the gate columns west of the island's channel, named by its y. `r8_b0_q_n`: gate 1 of the second driver `tc1_o3740`; its vertical poly under the supply rail's east edge (x 6725-6740) ends at a pad with the contact (6772,3591), from which the thin metal x 6765-6785 goes north to a contact (6773,2790) on the west end of `r8_b0_q_n`'s poly: the two names are aliased. `tc1_p3051`: gate row 1 of cell C (`tc1_o3095`); its poly runs north to a box (6936-6974, 2944-2970) at the east end of a diffusion band, beside a contact (6948,2977) of `tc1_o3740`'s thin metal; the band is cell D's output, and the box is drawn as an uncertain buried contact, the name aliased to `tc1_o2950` (`notes/blocks/tc1.md`, Ambiguity 20). The poly y 4308 (`r7_b0_q` since `mra` run 12, 2026-12-12; it was named `ck_a` by the refresh of 2026-11-24 from `busl` run 18, when the counter channel's track C was drawn as one line with `ck_a`'s strap) is the input of the inverter `tc1_o4280` (gate of its pull-down under the rail x 6858-6908); its poly runs south and then west along y 4428-4448 (drawn to x 6750) to a pad with a contact at (6620,4436), whose metal goes south along x 6621 into the logic west of the selector (seen, not drawn) (`notes/blocks/tc1.md`, Ambiguity 17) |
| `tc1_x1_u` | the thin metal x 6968 over the same driver: an open join of `tc1_x1` (aliased in `trace/tc1.txt`): it has a contact on the pad (6962,4268) at the end of a branch of `tc1_x1`'s ring poly, and the branch meets the pad across a gap drawn `?P`. Its south end is a contact (6947,4396) on a pad whose poly runs west along y 4385-4405 (drawn to x 6750; seen to about x 6445). Its north end turns east into the contact (7009,3789) on gate 2 of the second driver `tc1_o3740` |
| `tc2_o#` | output node of a gate in the top-centre logic's lower half, named by its y (`notes/blocks/tc2.md`). `tc2_o5175` = NOR(`tc1_x1`, `fld_b_in`): two pull-downs west of the ground rail x 6537-6583 at y 5132 and 5219, load east of it; leaves west on a poly along y 5173 past x 6400, not followed |
| `tc2_sr_q`, `tc2_sr_q_n` | the two nodes of a latch of two cross-coupled gates at x 7977-8198, y 5990-6300 (`notes/blocks/tc2.md`, piece 4): `tc2_sr_q` = NOR(`tc2_sr_q_n`, `rst_c`, `ck_out` AND `hsw_eq_r3`), `tc2_sr_q_n` = NOR(`tc2_sr_q`, `ck_out` AND `tc2_sr_s`); both depend on one `?` poly. `tc2_sr_q` leaves south on a metal x 7922 (past y 6400) and east on a poly y 6163-6180 (past x 8250: drawn on by `eof` run 104, 2026-12-05, by a pad (8726,6176), a thin metal x 8727, a poly row y 6707-6724 through the central datapath's channel 2 and a thin metal outside `slbus`'s corners to the gate of the inverter that makes `wl_h0`, so the sync width counter's line `hsw_l3` is NOT `tc2_sr_q` through three inverters; `cdp2`'s inverter on the same node makes `tc1_ns3`, the input of HSYNC's inverter pair); `tc2_sr_q_n` stays in the latch. Believed the HSYNC latch |
| `hsw_eq_r3` (at `tc2`'s latch) | **the latch's reset-side line is the sync width counter's match with R3** (`trace/tc2.txt`, piece 7; the names the latch and `cdp1` had for the line are under Former names): the line that, with `ck_out` high, pulls `tc2_sr_q` low (the latch's common gate line is `ck_out`: its row above). From row B's pad by a metal x 7836 north, the pad (7836,5520), a poly east, the pad (8031,5520), a thin metal x 8031 north over `rax`'s units 2-4 without a contact, the pad (8031,5066), a poly row east along y 5066, the pad (8291,5066) and a metal to the pad (8353,4981), the west end of `cdp1`'s line through the data bus channel. **Its east end is the R3 match line** (`eof` run 124; firm; one name since the refresh of 2026-12-10): `bust`'s metal ends on a pad (15580,5108), a poly column runs south under the supply metal into a buried-contact box (15573-15597, 5665-5690) on a neck of the R3 match line's diffusion strip (the build of `sl_eq_r5`'s end at (13545,5677)); the comparator's counter track of bit 0 (`hsw0`, `rdp1`'s metal x 15580) passes over the box without a contact. So the latch's reset-side input is the sync width counter's match with R3 |
| `tc2_sr_s` | with `ck_out` high, pulls `tc2_sr_q_n` low: the set input of the latch `tc2_sr`. Metal x 7791 south from the latch to an end pad (7790,6953), a poly row y 6943-6962 east onto `cdp2`'s pad (8332,6954) (`eof` run 123), then `cdp2`'s thin metal x 8338 south through row C's slice 1, with no contact, to the pad (8340,8010) of the R2 match: **it is `h_eq_r2`** (marked: two `?M` stretches; `cdp2`'s piece `r70`, 2026-12-17; an alias until a refresh. Until then a contact was read on the slice's output, R10's bit 6) |
| `rst_c` (at `tc2`'s latch) | **the latch's unconditional clear** (the name the latch had for it is under Former names): pulls `tc2_sr_q` low by itself. It is the top line of `cdp2`'s channel 2 (poly y 6367, from the pad (7490,6367) east past x 8250), with a metal from that pad west along y 6370 past x 6400. **It is the reset copy** (`notes/blocks/eof.md`, "Run 99", 2026-12-05; firm, no uncertain item; merged into `rst_c` by the refresh of 2026-12-10): the metal ends on a pad (6187,6370), a poly row leads to a pad (5711,6370) and a metal south on x 5713 to `lc1`'s gate 7 (`rst_c` = NOT `rst_n`); the row runs on east through the channel to x 11034, where the column of gate Y of `tr1`'s latches joins it. So the HSYNC latch is cleared by the reset |
| `tc2_r#` | a line through the top-centre logic's lower half, named by the y of its poly row (`notes/blocks/tc2.md`, piece 10). `tc2_r5718`: a poly row y 5718 from past x 8250 west to the pad (7791,5718), a metal south to the pad (7791,6152), a poly to the pad (7530,6324), a metal south past y 6400. **Driven by the latch `s0l` of `cdp2`** (2026-12-17; firm): `tc2_r5718` = NOT `cdp2_s0_n`, the cursor's raster range, believed low while R10 <= RA <= R11; its load is gate 3 of the cursor's NOR `bc2_w15739`. `tc2_r5589` (piece 12): from the pad (8248,5262) (its poly goes on east to a pad (8490,5262)) a metal south to the pad (8246,5589), the poly row y 5589 west to the pad (7488,5586), a metal south and west to the pad (7422,6065), a poly to the pad (7384,6282), a metal west along y 6283 to the pad (6840,6282), a poly south past y 6400, which `eofw` follows (2026-11-19) to the output of the gate on `rst_ck`'s tap row: **`tc2_r5589` = NOT(`lc1_w7170` AND (`rst_ck` OR `ck_out`))** (`eof`'s `g7700`; its name there `tc2_r5589`). Its east end gates the force input of the same latch (`cdp2_s0_n`). **`tc2_r5718`'s metal south of y 6400 is followed** (`busl` run 11, piece `fd`; no uncertain item): x 7533, x 7511, west along y 7453, x 7360, a poly column between the pads (7357,8667) and (7337,8798), a diagonal and the tracks x 7078 and x 7014 down the left bus field, two jogs and a pad (7098,14525) on the poly row y 14524 at the field's foot, which goes on east toward `bc1`'s bus (not drawn); no tap |
| `bc1_dec#_n` | decoder outputs, active low (00, 10, 01). `bc1_dec00_n` = NAND(`r8_b4_q_n`, `r8_b5_q_n`) also runs as one thin metal x 8643 from the pad (8642,14910) down column B to the second gate of the NOR `u6` (`eof_w17472`, DISPTMG's third term): firm from end to end since `bc1` run 8 and `bc3` run 5 (2026-12-27), and one name since the refresh of that day (the gate's row had a place name of `eof`'s, held by an `@alias`: Former names) |
| `bc1_ld_n`, `bc1_ld_a` | NAND output and twin output of the driver of the light pen latches' strobe (`cdp4`'s latch rows C and D, read as R17 and R16): `bc1_ld_n` = NAND(`lp_q2`, `lp_q3_n`), low from the fall of CLK after the flag was seen to the next rise of CLK; `bc1_ld_a` = NOT `bc1_ld_n` is row C's strobe, `cdp4_ld6` row D's (firm; `busl`, pieces `ctl`, `r10`) |
| `lp_flag` | **the light pen flag**: set by the strobe on the LPSTB pin while RES is high (`bl0_w17210`), held, and cleared by `rst` or, once the strobe is low, by `lp_q3`: NOT(`bl0_w17440` OR `rst` OR (`bl0_w17337` AND `lp_q3`)) (firm; `notes/blocks/bl0.md`, runs 3-5) |
| `lp_q1`, `lp_q1_n`, `lp_q2`, `lp_q2_n`, `lp_q3`, `lp_q3_n` | the flag after one, two and three latches, each with its inverse (the other side of the latch; `notes/blocks/bc3.md` calls the latches L2, L1, L0 in this order): the first is open while CLK is high (`bc3_w17605`), the second while it is low (`ck_out`), the third while `clk_w` is high. `lp_q2` AND NOT `lp_q3` is the strobe. Firm, every equation of the chain. Named by the refresh of 2026-12-19 |
| `bc1_d#` | data lines 3-6 into cdp4's row D; one net each with `mac11` .. `mac8` (`busl`, piece `d6`) |
| `bc3_w#` | a wire of the bottom-centre logic package bc3 (`notes/blocks/bc3.md`), by the y of its row (or the x of its rail). `bc3_w17605` = NOT `ck_out` (inverter at x 7475-7775, y 17575-17705, a copy of `tl5_inv`; each row ends east in a contact to metal, at (7795,17605) and (7840,17648); the output metal runs north on x 7795, the input on a vertical metal x 7839); its load box is on VCC (bc1's rail RL2, x 7470-7520), its pull-down box on VSS (RL3, x 7641-7691). **The chain from the light pen flag to the strobe of R16/R17's latches** (2026-12-17; all firm): `bc3_w17483` = NOT `lp_flag`; `lp_q1_n` / `lp_q1`, the two sides of latch L2 (NOT the flag / the flag, taken while `bc3_w17605` is high); `bc3_w16952` = NOT `lp_q1_n`; `bc3_w16822` = NOT `bc3_w16952`, the data of latch L1; `bc3_w16746` = NOT `bc3_w16822`; `lp_q2_n`, L1's other side (its output is `lp_q2`, taken while `ck_out` is high); `bc3_w16217` = NOT `lp_q2`, with a plain diffusion area of 195 x 173 px on it (a capacitor) |
| `bc2_w#` | a wire of the bottom-centre logic (`notes/blocks/bc2.md`), by the y of its pad or defining row. East column latch unit a (x 10380-10778, y 14800-15285, `tl1`'s unit at 7940,10454): data `rc_l3` (pad (10395,14912), a thin metal from the north: the row counter's line L3, `eof` run 75; the wire this block called w14912), `bc2_w14955` enable (metal x 10441, pads (10441,14955), (10441,15172)), `rst_a` clear (pad (10395,15087), metal x 10395 south), `bc2_w14876` = NOT `rc_l3` (the cell's thin metal x 10500), `bc2_w15000` = NOT(`rc_l3` AND `bc2_w14955` OR `bc2_w15029`): output, pad (10395,15000), metal from the north-west; `bc2_w15029` = NOT(`rst_a` OR `bc2_w14955` AND `bc2_w14876` OR `bc2_w15000`): the other side, not taken out; `bc2_w14955`'s metal x 10441 jogs west at y 15392 to x 10398 and runs on south (it does not reach unit b's pads). Latch unit b (x 10212-10779, y 15277-15752, the same unit at 7941,10930): data `rc_eq_r6` (pad (10352,15388), metal x 10353 south; this block's wire w15388, **R6's match**: `eof` run 105, 2026-12-05; one name since the refresh of 2026-12-10), enable `eof_w16040` (metal x 10441 from y 15418 south, pads (10441,15432), (10441,15650); this block's wire w15432, **= NOT `ck_out`**: `eof` run 106, 2026-12-05, one net with the bus line y 17866 on firm geometry; one name since the refresh of 2026-12-10), clear `rst_c` (pad (10226,15565), metal x 10226 north; this block's wire w15565, **the reset copy**: `eof` run 108, 2026-12-06, by a pad (10135,14695), a poly row west and line y 14699 of `bc1`'s 13-line bus onto `busl`'s row of `rst_c`, with no uncertain item; one name since the refresh of 2026-12-10), `bc2_w15352` = NOT `rc_eq_r6` (the cell's thin metal x 10500), `bc2_w15476` = NOT(`rc_eq_r6` AND `eof_w16040` OR `bc2_w15607`): the upper node, not taken out; `bc2_w15607` = NOT(`rst_c` OR `eof_w16040` AND `bc2_w15352` OR `bc2_w15476`): output, the lower node's row to the pad (10267,15607), metal x 10267 north. Sources and destinations not followed West rail, first unit (run 4, piece `w1`, 2026-11-27): `bc2_w15042` = NOR(`lc2_w9079`, `r10_b6_q`), out by the poly row y 15042 west to a pad (9183,15043) and a metal south; second unit (piece `w2`): `bc2_w15216` = NOR(`lc2_w9125`, `bc2_e14955`), out by the poly row y 15216 west and south on x 9222-9240; under the rail south of it (run 5, piece `w3`): `bc2_w15739` = NOR(`bc2_p15520`, `cur_eq_q_n`, `tc2_r5718`, `bc2_w15216`, `eof_w16560`, `bc2_w15042`), out by a poly row y 15739 west to a pad (9356,15739) and a metal west and south; next gate down (run 7, piece `w5`): `bc2_w16035` = NOT(`bc2_p16067` OR (`bc2_w15739` AND `eof_w16040`)) (its load's tie is `?`), out by a thin metal x 9600 south from the pad (9597,15995) and by the row y 16040 west to a pad (9270,16041); beside it (run 8, piece `w6`): `bc2_w15915` = NOT `bc2_w15739` (tie and exit in one `?` box), out by a poly row west to the pad (9420,15862) and the thin metal x 9420 south; and (run 9, piece `w7`) the gate that makes `bc2_p16067` = NOT(`bc2_w16035` OR `lc2_w8907` OR (`eof_w16040` AND `bc2_w15915`)) (tie `?`): with `bc2_w16035` a cross-coupled pair, a latch of `bc2_w15739` enabled by `eof_w16040` |
| `bc2_e#` | output of the inverter on the east rail of `bc2`'s centre block whose gate band is at y # (`notes/blocks/bc2.md`, run 2; cell `bc2_einv`): `bc2_e14955` = NOT `r10_b6_q`, `bc2_e15085` = NOT `r8_b7_q`, `bc2_e15215` = NOT `r8_b6_q`; and of the three NANDs below them (cell `bc2_enand`, by the y of the upper band): `bc2_e15343` = NAND(`bc2_e15215`, `bc2_e15085`), `bc2_e15517` = NAND(`r8_b6_q`, `bc2_e15085`), `bc2_e15690` = NAND(`bc2_e15215`, `r8_b7_q`); and the inverter below them, `bc2_e15864` = NOT `eof_w17000`: three active-low minterms of the two wires |
| `bc2_p#` | a wire of `bc2`'s centre block that is not yet followed to its driver, by the y of its poly row (the row y 14815-14832 from the west, the input of the inverter `bc2_e14955`, was `bc2`'s p14823: **it is `r10_b6_q`**, run 4, piece `bus3`, 2026-11-27: its row ends west on the pad (9140,14826) of bus line y 14655's leg; firm; merged by the refresh of 2026-11-29); `bc2_p15520` (run 5): a poly row that enters the centre block's west channel from the west at (9160,15520), gate 1 of the NOR `bc2_w15739` (= NOT `eof_w15300`, `eof` run 122; the row at (9160,15781), gate 5, was `bc2`'s p15781 and is `eof_w16560`: the refresh of 2026-12-10). The thin metals this block called m15867, m15997 and m16130 are `eof_w17000`, `eof_w16040` and `lc2_w8907` (`eof` runs 113, 110, 108; the same refresh). `bc2_p16067`: gate C of `bc2_w16035` and (run 9) the output of the gate south of it, whose load's plate it is (9578-9631, 16088-16158) |
| `bc4_w#`, `bc4_e#`, `bc4_m#` | wires of the bottom-centre logic south of `bc2` (`notes/blocks/bc4.md`), by the y of the pad or defining row: `bc4_w#` a gate's output, `bc4_m#` a thin metal that enters from outside what is traced, by the y of its pad. `bc4_w17127` = NOR(`bc4_m17040`, `bc2_e15517`): a NOR unit of `bc2`'s build beside the west rail at y 17030-17240 (run 3, 2026-11-27), out by the row y 17127 west to a pad (9183,17127) and a thin metal south; `bc4_m17040`: its upper gate row's wire: a poly north on x 9178-9200 to a pad (9183,17040) and a thin metal from the north `bc4_e#`: a gate's output at the east rail: `bc4_e17127` = NOR(`bc4_m17062`, `bc2_e15690`) (run 4; firm since run 9), the mirror image of `bc4_w17127`, out by the row y 17127 east to a pad (10007,17127) and a thin metal south; `bc4_m17062`: its upper gate row's wire, a thin metal x 10008 from the north onto a pad (10005,17062) |
| `bc1_g#_in`, `bc1_g#_out` | input and output of inverter 6 |

## Test structures (`notes/blocks/teststr.md`)

Probe pads of the process-monitor structures north of the top-right bus field. None of these nets reaches the circuit.

| Name | What it is |
|---|---|
| `teststr_e_gate`, `teststr_e_w`, `teststr_e_e` | structure E (one transistor, believed the enhancement monitor): the top pad with the gate poly and the letter E (metal over a diffusion, contacted); the west and east bottom pads, the transistor's two ends |
| `teststr_as_gate`, `teststr_as_w`, `teststr_as_mid`, `teststr_as_e` | structure A/S (two thick-oxide devices): the top pad with device A's metal stem, device S's poly plate and the letters A and S; the west bottom pad (device A's west diffusion), the middle one (device A's east diffusion and device S's west active area), the east one (device S's east active area) |
| `teststr_d_gate`, `teststr_d_e` | structure D (one transistor, believed the depletion monitor): the top pad with the gate poly, and through a poly serpentine also the west bottom pad and the transistor's west end; the east bottom pad, its other end |
| `teststr_d_ltr`, `teststr_d_ltr_dif` | the letter D beside structure D: its metal, and the diffusion of the same shape under it; no contact between them and no bridge to a pad |
| `teststr_sq12_poly`, `teststr_sq1_dif`, `teststr_sq2_m`, `teststr_sq3_dif`, `teststr_sq4_dif`, `teststr_sq5_m` | the five alignment squares south of structure A/S (box-in-box marks, none joined to anything): the poly figure with two openings round squares 1 and 2; the diffusion square in its upper opening; the metal square in its lower one; the active areas of squares 3 and 4 (the ring of each that is seen); the metal frame of square 5 |
| `teststr_mark_nw`, `teststr_mark_sw`, `teststr_mark_se` | the corner alignment marks: an L of metal at the north-west, south-west and south-east corners of the die, floating |
| `teststr_mk_*` | the die marking "HD46 / 505S": one letter's metal (`teststr_mk_h`, `_d`, `_4`, `_6`, `_5a`, `_0`, `_5b`, `_s`) and the diffusion of the same shape under it (`..._dif`); no contact between the two, all floating |
| `teststr_stk_x`, `teststr_stk_y`, `teststr_stk_mw`, `teststr_stk_me` | the stack east of the die marking (13946-14121 x 2421-2649; one transistor with its gate tied to its source by a buried contact, floating): the poly C, the active area's bar, stem and the part of its block inside the C, and the centre metal strip; the block outside the C, the transistor's other end; the west and the east metal strip, on oxide, joined to nothing |
| `teststr_plate`, `teststr_plate_5`, `teststr_plate_isl` | the plate east of the stack (14197-14609 x 2423-2659; the masks' identification figures, floating): the metal plate and the active area under it, joined by a contact figure; the poly figure 5 seen through the plate's opening; the island of metal in the loop of that opening |
| `teststr_edge_poly` | the die edge: a band classed as poly (by colour, drawn uncertain) under the outer part of the VSS ring's metal, between the lines L1 and L0: a square frame round the whole die, floating, no contact seen; the active area outside it is on `vss` by the ring's contact window (`notes/blocks/teststr.md`, "The die edge") |

## Odd ones

| Name | What it is |
|---|---|
| `rdp#_n#s#`, `rdp#_t#` | two short pieces of bundle wiring in the right datapath, named by track and position. `rdp2_t13714` (old name), the thin through line on the strap track of the upper array's slice sm1 (x 13714, y 7292-9114), is `r7_b0_q` (an alias in `trace/rdp2.txt` since `rdp2` run 2, 2026-12-19: bridged to the strap of R7's bit-0 latch, and its foot pad is the east end of `cnt_bus_c` (old name)) |

## Former names

Names used before 2026-11-16, for reading older commits; `tools/rename.py` adds a line for
every later rename. Row tags of the counter cells changed with the names: r18...r11 became
hc0...hc7, r10...r4 became rc0...rc6, r3...r0 became c4b0...c4b3; slice tags of the lower right
datapath s1...s7, s0 became b0...b6, b7.

| Old | New | Example |
|---|---|---|
| areg_load | ar_load | |
| bd2_a | wr_data_sel_n | |
| bd2_al_n | ar_load_n | |
| bd3_b12 | rsel12_buf | |
| bd2_c | wr_data_sel | |
| bd1_g | inh_src | |
| bd1_k7 | h_eq_r0_u | |
| bd1_k8 | h_eq_r1_u | |
| bd1_k5 | h_eq_r0half | |
| bd1_k14 | hc3 | |
| bd1_k17 | hc0 | |
| bd1_k9 | hc2 | |
| bd2_m255 | bd2_rs_n | |
| bd2_m210 | wr_addr_sel | |
| bd3_n12 | rsel12_bufn | |
| bd2_n1 | wr_data_lat | |
| bd2_nu | wr_data_e_n | |
| bd2_qb | wr_data_lat_n | |
| bd1_x | inh_n | |
| bd1_xn2 | inh_lat | |
| bd1_xn1 | inh_rc | |
| ck_src | inh_ck | |
| mra_a_r# | c#b#_m | mra_a_r0 -> c4b3_m |
| mra_a_r# | hc#_m | mra_a_r11 -> hc7_m |
| mra_a_r# | rc#_m | mra_a_r10 -> rc0_m |
| mra_b_r# | c#b#_mb | mra_b_r0 -> c4b3_mb |
| mra_b_r# | hc#_mb | mra_b_r11 -> hc7_mb |
| mra_b_r# | rc#_mb | mra_b_r10 -> rc0_mb |
| hc#_mb | vss | hc0_mb: node b of the counter cell, vss by a buried contact (`mra` run 7); retired 2026-12-10 |
| rc#_mb | vss | |
| hsw#_mb | vss | |
| sl#_mb | vss | |
| c4l#_mb | vss | |
| mra_busa | cnt_bus_a | |
| mra_busb | cnt_bus_b | |
| mra_busg | h_eq_r2 | |
| mra_cin_r3 | c4b_ci | |
| mra_cin_r18 | hc_ci | |
| mra_cin_r10 | rc_ci | |
| mra_cka2 | ck_a_u | |
| mra_ckb | ck_b | |
| mra_d_r# | c#b#_d | mra_d_r0 -> c4b3_d |
| mra_d_r# | hc#_d | mra_d_r11 -> hc7_d |
| mra_d_r# | rc#_d | mra_d_r10 -> rc0_d |
| mra_g#_r# | c#b#_q_n | mra_g1_r0 -> c4b3_q_n |
| mra_g#_r# | hc#_q_n | mra_g1_r11 -> hc7_q_n |
| mra_g#_r# | rc#_q_n | mra_g1_r10 -> rc0_q_n |
| mra_gab | cnt_gab | |
| mra_gla | rc_lo4_set | |
| mra_glb | hc_lo4_set | |
| mra_l2a | cnt_l2_a | |
| mra_l2b | cnt_l2_b | |
| mra_l2c | cnt_l2_c | |
| mra_l3m | rc_l3 | |
| mra_l3n | c4b_l3 | |
| mra_la | cnt_la_a | |
| mra_la2 | cnt_la_b | |
| mra_la3 | cnt_la_c | |
| mra_m7 | rc_ck_m | |
| mra_m_r# | c#b#_nx | mra_m_r0 -> c4b3_nx |
| mra_m_r# | hc#_nx | mra_m_r11 -> hc7_nx |
| mra_m_r# | rc#_nx | mra_m_r10 -> rc0_nx |
| mra_md_r# | c#b#_md | mra_md_r0 -> c4b3_md |
| mra_md_r# | hc#_md | mra_md_r11 -> hc7_md |
| mra_md_r# | rc#_md | mra_md_r10 -> rc0_md |
| mra_mt_r0 | c4b3_mt | |
| mra_mt_r# | hc#_mt | mra_mt_r11 -> hc7_mt |
| mra_n#_r# | c#b# | mra_n1_r0 -> c4b3 |
| mra_n#_r# | c#b#_ci_n | mra_n2_r0 -> c4b3_ci_n |
| mra_n#_r# | hc# | mra_n1_r11 -> hc7 |
| mra_n#_r# | hc#_ci_n | mra_n2_r11 -> hc7_ci_n |
| mra_n#_r# | rc# | mra_n1_r10 -> rc0 |
| mra_n#_r# | rc#_ci_n | mra_n2_r10 -> rc0_ci_n |
| mra_na_r# | c#b#_nx_g | mra_na_r0 -> c4b3_nx_g |
| mra_na_r# | hc#_nx_g | mra_na_r11 -> hc7_nx_g |
| mra_na_r# | rc#_nx_g | mra_na_r10 -> rc0_nx_g |
| mra_nb_r# | c#b#_nx_n | mra_nb_r0 -> c4b3_nx_n |
| mra_nb_r# | hc#_nx_n | mra_nb_r11 -> hc7_nx_n |
| mra_nb_r# | rc#_nx_n | mra_nb_r10 -> rc0_nx_n |
| mra_p#_r# | c#b#_m_n | mra_p3_r0 -> c4b3_m_n |
| mra_p#_r# | hc#_m_n | mra_p3_r11 -> hc7_m_n |
| mra_p#_r# | rc#_m_n | mra_p3_r10 -> rc0_m_n |
| mra_q_r# | c#b#_q | mra_q_r0 -> c4b3_q |
| mra_q_r# | hc#_q | mra_q_r11 -> hc7_q |
| mra_q_r# | rc#_q | mra_q_r10 -> rc0_q |
| mra_rb_r# | c#b#_rb | mra_rb_r0 -> c4b3_rb |
| mra_rb_r# | hc#_rb | mra_rb_r11 -> hc7_rb |
| mra_rb_r# | rc#_rb | mra_rb_r10 -> rc0_rb |
| mra_s7 | rc_ck_s | |
| mra_tab_r# | c#b#_tab | mra_tab_r0 -> c4b3_tab |
| mra_tab_r# | hc#_tab | mra_tab_r11 -> hc7_tab |
| mra_tab_r# | rc#_tab | mra_tab_r10 -> rc0_tab |
| mra_x_r# | c#b#_co | mra_x_r0 -> c4b3_co |
| mra_x_r# | hc#_co | mra_x_r11 -> hc7_co |
| mra_x_r# | rc#_co | mra_x_r10 -> rc0_co |
| mra_z_r# | c#b#_z | mra_z_r0 -> c4b3_z |
| mra_z_r# | hc#_z | mra_z_r11 -> hc7_z |
| mra_z_r# | rc#_z | mra_z_r10 -> rc0_z |
| rdp3_ar_ld | ar_load | |
| rdp#_ar_s#_a | ar#_a | rdp3_ar_s1_a -> ar0_a |
| rdp#_ar_s#_n# | ar#_n# | rdp3_ar_s1_n2 -> ar0_n2 |
| rdp#_ar_s#_q | ar#_q | rdp3_ar_s1_q -> ar0_q |
| rdp#_ar_s#_trk | ar#_trk | rdp3_ar_s1_trk -> ar0_trk |
| rdp#_bus_s# | rbus_b# | rdp3_bus_s0 -> rbus_b7 |
| rdp#_c_s# | hc# | rdp3_c_s0 -> hc7 |
| rdp#_c_s# | hc#_u | rdp3_c_s1 -> hc0_u |
| rdp3_ca_eq | h_eq_r1 | |
| rdp#_ca_s#_nor | r#c_b#_nor | rdp3_ca_s0_nor -> r1c_b7_nor |
| rdp#_ca_s#_x | r#c_b#_x | rdp3_ca_s0_x -> r1c_b7_x |
| rdp3_cb_eq | h_eq_r2 | |
| rdp#_cb_s#_nor | r#c_b#_nor | rdp3_cb_s0_nor -> r2c_b7_nor |
| rdp#_cb_s#_x | r#c_b#_x | rdp3_cb_s0_x -> r2c_b7_x |
| rdp2_cc_eq | h_eq_r0 | |
| rdp#_cc_s#_nor | r#c_b#_nor | rdp2_cc_s0_nor -> r0c_b7_nor |
| rdp#_cc_s#_x | r#c_b#_x | rdp2_cc_s0_x -> r0c_b7_x |
| rdp2_cd_eq | h_eq_r0half | |
| rdp#_cd_s#_nor | r#hc_s#_nor | rdp2_cd_s1_nor -> r0hc_s1_nor |
| rdp#_cd_s#_x | r#hc_s#_x | rdp2_cd_s1_x -> r0hc_s1_x |
| rdp2_ce_eq | uc_eq_r4 | |
| rdp#_ce_s#_nor | r#c_s#_nor | rdp2_ce_s0_nor -> r4c_s0_nor |
| rdp#_ce_s#_x | r#c_s#_x | rdp2_ce_s0_x -> r4c_s0_x |
| rdp2_ce_sm1_nor | r4c_sm1_nor | |
| rdp2_ce_sm1_x | r4c_sm1_x | |
| rdp3_n4 | rc0 | |
| rdp3_n5 | rc1 | |
| rdp3_n6 | rc2 | |
| rdp3_n8 | rc3 | |
| rdp3_ra_ld | wr_r1_u | |
| rdp#_ra_s#_a | r#_b#_a | rdp3_ra_s0_a -> r1_b7_a |
| rdp#_ra_s#_n# | r#_b#_n# | rdp3_ra_s0_n2 -> r1_b7_n2 |
| rdp#_ra_s#_q | r#_b#_q | rdp3_ra_s0_q -> r1_b7_q |
| rdp3_rb_ld | wr_r2_u | |
| rdp#_rb_s#_a | r#_b#_a | rdp3_rb_s0_a -> r2_b7_a |
| rdp#_rb_s#_n# | r#_b#_n# | rdp3_rb_s0_n2 -> r2_b7_n2 |
| rdp#_rb_s#_q | r#_b#_q | rdp3_rb_s0_q -> r2_b7_q |
| rdp3_rc_ld | wr_r0_u | |
| rdp#_rc_s#_a | r#_b#_a | rdp3_rc_s0_a -> r0_b7_a |
| rdp#_rc_s#_n# | r#_b#_n# | rdp3_rc_s0_n2 -> r0_b7_n2 |
| rdp#_rc_s#_q | r#_b#_q | rdp3_rc_s0_q -> r0_b7_q |
| rdp2_re_ld | wr_r4_u | |
| rdp#_re_s#_a | r#_s#_a | rdp3_re_s0_a -> r4_s0_a |
| rdp#_re_s#_n# | r#_s#_n# | rdp3_re_s0_n2 -> r4_s0_n2 |
| rdp#_re_s#_q | r#_s#_q | rdp3_re_s0_q -> r4_s0_q |
| rdp3_re_sm1_a | r4_sm1_a | |
| rdp3_re_sm1_n2 | r4_sm1_n2 | |
| rdp3_re_sm1_q | r4_sm1_q | |
| rdp2_rf_ld | wr_r6 | |
| rdp#_rf_s#_a | r#_s#_a | rdp3_rf_s0_a -> r6_s0_a |
| rdp#_rf_s#_n# | r#_s#_n# | rdp3_rf_s0_n2 -> r6_s0_n2 |
| rdp#_rf_s#_q | r#_s#_q | rdp3_rf_s0_q -> r6_s0_q |
| rdp3_rf_sm1_a | r6_sm1_a | |
| rdp3_rf_sm1_n2 | r6_sm1_n2 | |
| rdp3_rf_sm1_q | r6_sm1_q | |
| rdp3_s0 | inh_rc | |
| rdp#_ubus_s# | ubus_s# | rdp2_ubus_s0 -> ubus_s0 |
| rdp2_ubus_sm1 | ubus_sm1 | |
| rdp#_uc_s# | uc_s# | rdp2_uc_s0 -> uc_s0 |
| rdp2_uc_sm1 | uc_sm1 | |
| sel_b# | rsel#_buf | sel_b13 -> rsel13_buf |
| sel_bn# | rsel#_bn | sel_bn13 -> rsel13_bn |
| sel_n# | rsel#_n | sel_n0 -> rsel0_n |
| sel_stb_l | wr_stb_n | |
| sel_stb_r | wr_stb_n | |
| sel_w# | wr_r# | sel_w0 -> wr_r0 |
| t_g0_in | inh_n | |
| t_g0_out | inh_ck | |
| tla_a2 | rcs_a2 | |
| tla_b1 | rcs_b1 | |
| tla_c1 | rcs_c1 | |
| tla_e# | rcs_e# | tla_e3 -> rcs_e3 |
| tla_in# | rcs_in# | tla_in1 -> rcs_in1 |
| tla_m2 | rcs_m2 | |
| tla_thin | rcs_thin_e | |
| tla_thinw | rcs_thin_w | |
| tla_w2 | rcs_w2 | |
| tla_x1 | rcs_x1 | |
| wl_b | rc_stepreq_n | |
| wl_d_buf | rc_ck_s_dly | |
| wl_d_n | rc_ck_s_n | |
| wl_e_buf | rc_ck_m_dly | |
| wl_e_n | rc_ck_m_n | |
| wl_la_n | cnt_la_a_n | |
| wl_p | rc_step | |
| wl_pb | rc_step_n | |
| h_eq_r0_u | h_eq_r0 | |
| h_eq_r1_u | h_eq_r1 | |
| rcs_ba4100 | rcs_cond | |
| rcs_cm4028 | rcs_cond_lat | |
| rcs_m2 | rcs_cond_n | |
| rcs_bb3807 | rcs_stb | |
| rcs_stb_n | ck_out | |
| rcs_stb | clk_tl | |
| bd1_k4 | uc_eq_r6 | |
| c4b0 | hsw0 | |
| c4b0_ci_n | hsw0_ci_n | |
| c4b0_co | hsw0_co | |
| c4b0_d | hsw0_d | |
| c4b0_m | hsw0_m | |
| c4b0_m_n | hsw0_m_n | |
| c4b0_mb | hsw0_mb | |
| c4b0_nx | hsw0_nx | |
| c4b0_nx_g | hsw0_nx_g | |
| c4b0_nx_n | hsw0_nx_n | |
| c4b0_q | hsw0_q | |
| c4b0_q_n | hsw0_q_n | |
| c4b0_rb | hsw0_rb | |
| c4b0_tab | hsw0_tab | |
| c4b0_z | hsw0_z | |
| c4b1 | hsw1 | |
| c4b1_ci_n | hsw1_ci_n | |
| c4b1_co | hsw1_co | |
| c4b1_d | hsw1_d | |
| c4b1_m | hsw1_m | |
| c4b1_m_n | hsw1_m_n | |
| c4b1_mb | hsw1_mb | |
| c4b1_md | hsw1_md | |
| c4b1_nx | hsw1_nx | |
| c4b1_nx_g | hsw1_nx_g | |
| c4b1_nx_n | hsw1_nx_n | |
| c4b1_q | hsw1_q | |
| c4b1_q_n | hsw1_q_n | |
| c4b1_rb | hsw1_rb | |
| c4b1_tab | hsw1_tab | |
| c4b1_z | hsw1_z | |
| c4b2 | hsw2 | |
| c4b2_ci_n | hsw2_ci_n | |
| c4b2_co | hsw2_co | |
| c4b2_d | hsw2_d | |
| c4b2_m | hsw2_m | |
| c4b2_m_n | hsw2_m_n | |
| c4b2_mb | hsw2_mb | |
| c4b2_md | hsw2_md | |
| c4b2_nx | hsw2_nx | |
| c4b2_nx_g | hsw2_nx_g | |
| c4b2_nx_n | hsw2_nx_n | |
| c4b2_q | hsw2_q | |
| c4b2_q_n | hsw2_q_n | |
| c4b2_rb | hsw2_rb | |
| c4b2_tab | hsw2_tab | |
| c4b2_z | hsw2_z | |
| c4b3 | hsw3 | |
| c4b3_ci_n | hsw3_ci_n | |
| c4b3_co | hsw3_co | |
| c4b3_d | hsw3_d | |
| c4b3_m | hsw3_m | |
| c4b3_m_n | hsw3_m_n | |
| c4b3_mb | hsw3_mb | |
| c4b3_md | hsw3_md | |
| c4b3_mt | hsw3_mt | |
| c4b3_nx | hsw3_nx | |
| c4b3_nx_g | hsw3_nx_g | |
| c4b3_nx_n | hsw3_nx_n | |
| c4b3_q | hsw3_q | |
| c4b3_q_n | hsw3_q_n | |
| c4b3_rb | hsw3_rb | |
| c4b3_tab | hsw3_tab | |
| c4b3_z | hsw3_z | |
| c4b_ci | hsw_ci | |
| c4b_l3 | hsw_l3 | |
| c5l0 | sl0 | |
| c5l0_ci_n | sl0_ci_n | |
| c5l0_co | sl0_co | |
| c5l0_d | sl0_d | |
| c5l0_m | sl0_m | |
| c5l0_m_n | sl0_m_n | |
| c5l0_mb | sl0_mb | |
| c5l0_nx | sl0_nx | |
| c5l0_nx_g | sl0_nx_g | |
| c5l0_nx_n | sl0_nx_n | |
| c5l0_q | sl0_q | |
| c5l0_q_n | sl0_q_n | |
| c5l0_rb | sl0_rb | |
| c5l0_tab | sl0_tab | |
| c5l0_z | sl0_z | |
| c5l1 | sl1 | |
| c5l1_ci_n | sl1_ci_n | |
| c5l1_co | sl1_co | |
| c5l1_d | sl1_d | |
| c5l1_m | sl1_m | |
| c5l1_m_n | sl1_m_n | |
| c5l1_mb | sl1_mb | |
| c5l1_md | sl1_md | |
| c5l1_nx | sl1_nx | |
| c5l1_nx_g | sl1_nx_g | |
| c5l1_nx_n | sl1_nx_n | |
| c5l1_q | sl1_q | |
| c5l1_q_n | sl1_q_n | |
| c5l1_rb | sl1_rb | |
| c5l1_tab | sl1_tab | |
| c5l1_z | sl1_z | |
| c5l2 | sl2 | |
| c5l2_ci_n | sl2_ci_n | |
| c5l2_co | sl2_co | |
| c5l2_d | sl2_d | |
| c5l2_m | sl2_m | |
| c5l2_m_n | sl2_m_n | |
| c5l2_mb | sl2_mb | |
| c5l2_md | sl2_md | |
| c5l2_nx | sl2_nx | |
| c5l2_nx_g | sl2_nx_g | |
| c5l2_nx_n | sl2_nx_n | |
| c5l2_q | sl2_q | |
| c5l2_q_n | sl2_q_n | |
| c5l2_rb | sl2_rb | |
| c5l2_tab | sl2_tab | |
| c5l2_z | sl2_z | |
| c5l3 | sl3 | |
| c5l3_ci_n | sl3_ci_n | |
| c5l3_co | sl3_co | |
| c5l3_d | sl3_d | |
| c5l3_m | sl3_m | |
| c5l3_m_n | sl3_m_n | |
| c5l3_mb | sl3_mb | |
| c5l3_md | sl3_md | |
| c5l3_nx | sl3_nx | |
| c5l3_nx_g | sl3_nx_g | |
| c5l3_nx_n | sl3_nx_n | |
| c5l3_q | sl3_q | |
| c5l3_q_n | sl3_q_n | |
| c5l3_rb | sl3_rb | |
| c5l3_tab | sl3_tab | |
| c5l3_z | sl3_z | |
| c5l4 | sl4 | |
| c5l4_ci_n | sl4_ci_n | |
| c5l4_co | sl4_co | |
| c5l4_d | sl4_d | |
| c5l4_m | sl4_m | |
| c5l4_m_n | sl4_m_n | |
| c5l4_mb | sl4_mb | |
| c5l4_md | sl4_md | |
| c5l4_nx | sl4_nx | |
| c5l4_nx_g | sl4_nx_g | |
| c5l4_nx_n | sl4_nx_n | |
| c5l4_q | sl4_q | |
| c5l4_q_n | sl4_q_n | |
| c5l4_rb | sl4_rb | |
| c5l4_tab | sl4_tab | |
| c5l4_z | sl4_z | |
| c5l_gab | sl_gab | |
| c5l_l3 | sl_l3 | |
| hsw_eq_r3_x | hsw_eq_r3 | |
| r3_t0_a | r3_b0_a | |
| r3_t0_d | r3_b0_d | |
| r3_t0_n2 | r3_b0_n2 | |
| r3_t0_q | r3_b0_q | |
| r3_t1_a | r3_b1_a | |
| r3_t1_d | r3_b1_d | |
| r3_t1_n2 | r3_b1_n2 | |
| r3_t1_q | r3_b1_q | |
| r3_t2_a | r3_b2_a | |
| r3_t2_d | r3_b2_d | |
| r3_t2_n2 | r3_b2_n2 | |
| r3_t2_q | r3_b2_q | |
| r3_t3_a | r3_b3_a | |
| r3_t3_d | r3_b3_d | |
| r3_t3_n2 | r3_b3_n2 | |
| r3_t3_q | r3_b3_q | |
| r3c_t0_nor | r3c_b0_nor | |
| r3c_t0_x | r3c_b0_x | |
| r3c_t1_nor | r3c_b1_nor | |
| r3c_t1_x | r3c_b1_x | |
| r3c_t2_nor | r3c_b2_nor | |
| r3c_t2_x | r3c_b2_x | |
| r3c_t3_nor | r3c_b3_nor | |
| r3c_t3_x | r3c_b3_x | |
| r4_s0_a | r4_b1_a | |
| r4_s0_n2 | r4_b1_n2 | |
| r4_s0_q | r4_b1_q | |
| r4_s1_a | r4_b2_a | |
| r4_s1_n2 | r4_b2_n2 | |
| r4_s1_q | r4_b2_q | |
| r4_s2_a | r4_b3_a | |
| r4_s2_n2 | r4_b3_n2 | |
| r4_s2_q | r4_b3_q | |
| r4_s3_a | r4_b4_a | |
| r4_s3_n2 | r4_b4_n2 | |
| r4_s3_q | r4_b4_q | |
| r4_s4_a | r4_b5_a | |
| r4_s4_n2 | r4_b5_n2 | |
| r4_s4_q | r4_b5_q | |
| r4_s5_a | r4_b6_a | |
| r4_s5_n2 | r4_b6_n2 | |
| r4_s5_q | r4_b6_q | |
| r4_sm1_a | r4_b0_a | |
| r4_sm1_n2 | r4_b0_n2 | |
| r4_sm1_q | r4_b0_q | |
| r4c_s0_nor | r4c_b1_nor | |
| r4c_s0_x | r4c_b1_x | |
| r4c_s1_nor | r4c_b2_nor | |
| r4c_s1_x | r4c_b2_x | |
| r4c_s2_nor | r4c_b3_nor | |
| r4c_s2_x | r4c_b3_x | |
| r4c_s3_nor | r4c_b4_nor | |
| r4c_s3_x | r4c_b4_x | |
| r4c_s4_nor | r4c_b5_nor | |
| r4c_s4_x | r4c_b5_x | |
| r4c_s5_nor | r4c_b6_nor | |
| r4c_s5_x | r4c_b6_x | |
| r4c_sm1_nor | r4c_b0_nor | |
| r4c_sm1_x | r4c_b0_x | |
| r5_s0_a | r5_b1_a | |
| r5_s0_n2 | r5_b1_n2 | |
| r5_s0_q | r5_b1_q | |
| r5_s1_a | r5_b2_a | |
| r5_s1_n2 | r5_b2_n2 | |
| r5_s1_q | r5_b2_q | |
| r5_s2_a | r5_b3_a | |
| r5_s2_n2 | r5_b3_n2 | |
| r5_s2_q | r5_b3_q | |
| r5_s3_a | r5_b4_a | |
| r5_s3_n2 | r5_b4_n2 | |
| r5_s3_q | r5_b4_q | |
| r5_sm1_a | r5_b0_a | |
| r5_sm1_n2 | r5_b0_n2 | |
| r5_sm1_q | r5_b0_q | |
| r5c_s0_nor | r5c_b1_nor | |
| r5c_s0_x | r5c_b1_x | |
| r5c_s1_nor | r5c_b2_nor | |
| r5c_s1_x | r5c_b2_x | |
| r5c_s2_nor | r5c_b3_nor | |
| r5c_s2_x | r5c_b3_x | |
| r5c_s3_nor | r5c_b4_nor | |
| r5c_s3_x | r5c_b4_x | |
| r5c_sm1_nor | r5c_b0_nor | |
| r5c_sm1_x | r5c_b0_x | |
| r6_s0_a | r6_b1_a | |
| r6_s0_n2 | r6_b1_n2 | |
| r6_s0_q | r6_b1_q | |
| r6_s1_a | r6_b2_a | |
| r6_s1_n2 | r6_b2_n2 | |
| r6_s1_q | r6_b2_q | |
| r6_s2_a | r6_b3_a | |
| r6_s2_n2 | r6_b3_n2 | |
| r6_s2_q | r6_b3_q | |
| r6_s3_a | r6_b4_a | |
| r6_s3_n2 | r6_b4_n2 | |
| r6_s3_q | r6_b4_q | |
| r6_s4_a | r6_b5_a | |
| r6_s4_n2 | r6_b5_n2 | |
| r6_s4_q | r6_b5_q | |
| r6_s5_a | r6_b6_a | |
| r6_s5_n2 | r6_b6_n2 | |
| r6_s5_q | r6_b6_q | |
| r6_sm1_a | r6_b0_a | |
| r6_sm1_n2 | r6_b0_n2 | |
| r6_sm1_q | r6_b0_q | |
| r6c_s0_nor | r6c_b1_nor | |
| r6c_s0_x | r6c_b1_x | |
| r6c_s1_nor | r6c_b2_nor | |
| r6c_s1_x | r6c_b2_x | |
| r6c_s2_nor | r6c_b3_nor | |
| r6c_s2_x | r6c_b3_x | |
| r6c_s3_nor | r6c_b4_nor | |
| r6c_s3_x | r6c_b4_x | |
| r6c_s4_nor | r6c_b5_nor | |
| r6c_s4_x | r6c_b5_x | |
| r6c_s5_nor | r6c_b6_nor | |
| r6c_s5_x | r6c_b6_x | |
| r6c_sm1_nor | r6c_b0_nor | |
| r6c_sm1_x | r6c_b0_x | |
| r7_s0_a | r7_b1_a | |
| r7_s0_n2 | r7_b1_n2 | |
| r7_s0_q | r7_b1_q | |
| r7_s1_a | r7_b2_a | |
| r7_s1_n2 | r7_b2_n2 | |
| r7_s1_q | r7_b2_q | |
| r7_s2_a | r7_b3_a | |
| r7_s2_n2 | r7_b3_n2 | |
| r7_s2_q | r7_b3_q | |
| r7_s3_a | r7_b4_a | |
| r7_s3_n2 | r7_b4_n2 | |
| r7_s3_q | r7_b4_q | |
| r7_s4_a | r7_b5_a | |
| r7_s4_n2 | r7_b5_n2 | |
| r7_s4_q | r7_b5_q | |
| r7_s5_a | r7_b6_a | |
| r7_s5_n2 | r7_b6_n2 | |
| r7_s5_q | r7_b6_q | |
| r7_sm1_a | r7_b0_a | |
| r7_sm1_n2 | r7_b0_n2 | |
| r7_sm1_q | r7_b0_q | |
| r7c_s0_nor | r7c_b1_nor | |
| r7c_s0_x | r7c_b1_x | |
| r7c_s1_nor | r7c_b2_nor | |
| r7c_s1_x | r7c_b2_x | |
| r7c_s2_nor | r7c_b3_nor | |
| r7c_s2_x | r7c_b3_x | |
| r7c_s3_nor | r7c_b4_nor | |
| r7c_s3_x | r7c_b4_x | |
| r7c_s4_nor | r7c_b5_nor | |
| r7c_s4_x | r7c_b5_x | |
| r7c_s5_nor | r7c_b6_nor | |
| r7c_s5_x | r7c_b6_x | |
| r7c_sm1_nor | r7c_b0_nor | |
| r7c_sm1_x | r7c_b0_x | |
| sl_eq_r5_x | sl_eq_r5 | |
| ubus_s0 | ubus_b1 | |
| ubus_s1 | ubus_b2 | |
| ubus_s2 | ubus_b3 | |
| ubus_s3 | ubus_b4 | |
| ubus_s4 | ubus_b5 | |
| ubus_s5 | ubus_b6 | |
| ubus_sm1 | ubus_b0 | |
| uc_s0 | uc_b1 | |
| uc_s1 | uc_b2 | |
| uc_s2 | uc_b3 | |
| uc_s3 | uc_b4 | |
| uc_s4 | uc_b5 | |
| uc_s5 | uc_b6 | |
| uc_sm1 | uc_b0 | |
| cdp2_ch1_5826 | ch1w_5758 | |
| ch1w_5890 | cdp2_trk_s6 | |
| ch1w_5848 | cdp2_trk_s5 | |
| ch1w_5800 | cdp2_trk_s4 | |
| ch1w_5758 | rax_o4 | |
| cdp1_a_wr | wr_r8 | |
| cdp1_c_wr | wr_r9 | |
| cdp2_a_ld | wr_r11 | |
| cdp2_c_ld | wr_r10 | |
| tc1_b | ras_shift | |
| tc1_l2_out | ras_o0_sel2 | |
| tc1_l1_out | ras_straight | |
| tc1_l3_out | ras_o0_sel1 | |
| tc1_ns6 | cdp1_a5_q | |
| tc1_ns5 | cdp1_a4_q | |
| fld_x_a | cnt_la_a_n | |
| fld_y_a | rc0_n | via wl_i2_out |
| wl_i2_in | rc0 | |
| wl_i2_out | rc0_n | |
| h_eq_r2_u | h_eq_r2 | |
| wr_r0_u | wr_r0 | |
| wr_r1_u | wr_r1 | |
| wr_r2_u | wr_r2 | |
| wr_r4_u | wr_r4 | |
| rdp3_n1s4 | wr_r4 | |
| hc0_u | hc0 | |
| hc1_u | hc1 | |
| hc2_u | hc2 | |
| hc3_u | hc3 | |
| hc4_u | hc4 | |
| hc5_u | hc5 | |
| bd1_k11 | hc1 | |
| ra3_drv_in_u | ra3_drv_in | |
| ral_frc | cnt_gab | |
| ral_tf_s# | ral_n1_s# | |
| ral_tf_m# | ral_n1_m# | |
| tc1_ns4 | ral_stb | |
| ra2_drv_in_u | ra2_drv_in | |
| uc_b0 | rc0 | |
| uc_b1 | rc1 | |
| uc_b2 | rc2 | |
| uc_b3 | rc3 | |
| uc_b4 | rc4 | |
| uc_b5 | rc5 | |
| uc_b6 | rc6 | |
| uc_eq_r4 | rc_eq_r4 | |
| uc_eq_r6 | rc_eq_r6 | |
| uc_eq_r7 | rc_eq_r7 | |
| cdp1_l4719 | sl_eq_r5 | |
| rdp3_n2s1 | h_eq_r0 | |
| rdp3_n0 | h_eq_r0half | |
| cdp1_b_eq | ra_eq_r9 | |
| rcs_bq3335 | ra_eq_r9 | |
| cdp1_a0_x | r8_b5_a | |
| cdp1_a0_q1 | r8_b5_n2 | |
| cdp1_a0_q | r8_b5_q | |
| cdp1_a0_m3 | r8_b5_m3 | |
| cdp1_a0_m6 | r8_b5_m6 | |
| cdp1_a0_bl | db_b5 | |
| cdp1_a1_x | r8_b4_a | |
| cdp1_a1_q1 | r8_b4_n2 | |
| cdp1_a1_q | r8_b4_q | |
| cdp1_a1_m3 | r8_b4_m3 | |
| cdp1_a1_m6 | r8_b4_m6 | |
| cdp1_a1_bl | db_b4 | |
| cdp1_a2_x | r8_b7_a | |
| cdp1_a2_q1 | r8_b7_n2 | |
| cdp1_a2_q | r8_b7_q | |
| cdp1_a2_m3 | r8_b7_m3 | |
| cdp1_a2_m6 | r8_b7_m6 | |
| cdp1_a2_bl | db_b7 | |
| cdp1_a3_x | r8_b6_a | |
| cdp1_a3_q1 | r8_b6_n2 | |
| cdp1_a3_q | r8_b6_q | |
| cdp1_a3_m3 | r8_b6_m3 | |
| cdp1_a3_m6 | r8_b6_m6 | |
| cdp1_a3_bl | db_b6 | |
| cdp1_a4_x | r8_b1_a | |
| cdp1_a4_q1 | r8_b1_n2 | |
| cdp1_a4_q | r8_b1_q | |
| cdp1_a4_m3 | r8_b1_m3 | |
| cdp1_a4_m6 | r8_b1_m6 | |
| cdp1_a4_bl | db_b1 | |
| cdp1_a5_x | r8_b0_a | |
| cdp1_a5_q1 | r8_b0_n2 | |
| cdp1_a5_q | r8_b0_q | |
| cdp1_a5_m3 | r8_b0_m3 | |
| cdp1_a5_m6 | r8_b0_m6 | |
| cdp1_a5_bl | db_b0 | |
| cdp1_c1_x | r9_b4_a | |
| cdp1_c1_q1 | r9_b4_n2 | |
| cdp1_c1_q | r9_b4_q | |
| cdp1_c1_m3 | r9_b4_m3 | |
| cdp1_c1_m6 | r9_b4_m6 | |
| cdp1_c1_bl | db_b4 | |
| cdp1_c2_x | r9_b3_a | |
| cdp1_c2_q1 | r9_b3_n2 | |
| cdp1_c2_q | r9_b3_q | |
| cdp1_c2_m3 | r9_b3_m3 | |
| cdp1_c2_m6 | r9_b3_m6 | |
| cdp1_c2_bl | db_b3 | |
| cdp1_c3_x | r9_b2_a | |
| cdp1_c3_q1 | r9_b2_n2 | |
| cdp1_c3_q | r9_b2_q | |
| cdp1_c3_m3 | r9_b2_m3 | |
| cdp1_c3_m6 | r9_b2_m6 | |
| cdp1_c3_bl | db_b2 | |
| cdp1_c4_x | r9_b1_a | |
| cdp1_c4_q1 | r9_b1_n2 | |
| cdp1_c4_q | r9_b1_q | |
| cdp1_c4_m3 | r9_b1_m3 | |
| cdp1_c4_m6 | r9_b1_m6 | |
| cdp1_c4_bl | db_b1 | |
| cdp1_c5_x | r9_b0_a | |
| cdp1_c5_q1 | r9_b0_n2 | |
| cdp1_c5_q | r9_b0_q | |
| cdp1_c5_m3 | r9_b0_m3 | |
| cdp1_c5_m6 | r9_b0_m6 | |
| cdp1_c5_bl | db_b0 | |
| ubus_b0 | db_b0 | |
| rbus_b0 | db_b0 | |
| ubus_b1 | db_b1 | |
| rbus_b1 | db_b1 | |
| ubus_b2 | db_b2 | |
| rbus_b2 | db_b2 | |
| ubus_b3 | db_b3 | |
| rbus_b3 | db_b3 | |
| ubus_b4 | db_b4 | |
| rbus_b4 | db_b4 | |
| ubus_b5 | db_b5 | |
| rbus_b5 | db_b5 | |
| ubus_b6 | db_b6 | |
| rbus_b6 | db_b6 | |
| rbus_b7 | db_b7 | |
| r3_b0_d | db_b0 | |
| r3_b1_d | db_b1 | |
| r3_b2_d | db_b2 | |
| r3_b3_d | db_b3 | |
| amr_oa_c1 | db_b5 | |
| amr_oa_c2 | db_b6 | |
| amr_oa_c3 | db_b7 | |
| cdp1_lw2 | db_b6 | |
| tc1_x2 | db_b6 | |
| tc1_m7013 | tc1_o3095 | |
| tc1_o3740_u | tc1_p3051 | |
| tc1_b2554 | tc1_bus2554 | |
| tc1_b2684 | tc1_bus2684 | |
| tc1_b2814 | tc1_bus2814 | |
| tc1_b2858 | tc1_bus2858 | |
| cdp1_l4544 | c4l0 | |
| cdp1_l4588 | c4l1 | |
| amr_ob_c1 | c4l1 | |
| tla_w3461 | amr_eq_r3 | |
| areg_w6 | dl7_q_n | |
| areg_w7 | dl6_q_n | |
| tl1_w2506 | tl1_w5936 | |
| tl4_w3808 | rcs_e3 | |
| tl5_w5717 | rcs_mv | |
| tl5_w5890 | rcs_x1 | |
| tcw_a | inh_ck | |
| lc2_w8172 | inh_ck | |
| tl3_e4152 | inh_ck | |
| tl4_w4501 | inh_ck | |
| tl5_w5631 | inh_ck | |
| lc1_w7140 | rcs_x1 | |
| tl1_w4025 | rcs_x1 | |
| tl3_w3506 | rcs_x1 | |
| tl3_w4200 | rcs_x1 | |
| tl3_w5112 | rcs_x1 | |
| tl3_e4808 | rcs_x1 | |
| rcs_g4240 | rcs_x1 | |
| tl3_e4915 | rcs_mv | |
| tl3_w3765 | rcs_a2 | |
| lc1_w7343 | res_b | |
| lc1_w7257 | lpstb_b | |
| bd1_a | rc_eq_r4 | |
| rdp3_n7s9 | rc_eq_r4 | |
| tl4_w5455 | c4l_l3 | |
| tl5_w5457 | c4l_l3 | |
| tcw_m6232 | c4l_gab | |
| tl5_w4590 | c4l_gab | |
| r9m_l1w | sl_eq_r5_n | |
| tl4_w2512 | sl_eq_r5_n | |
| tl1_w2592 | sl_eq_r5_n | |
| lc1_w7304 | rst | |
| lc1_w7468 | rst_n | |
| lc1_w7606 | rst_a | |
| tl5_w3636 | rst_a | |
| tl4_w4198 | rst_a | |
| lc1_w7734 | rst_b | |
| lc1_w7864 | rst_c | |
| tl3_e4635_u | tl3_e4635 | |
| lc2_w8254 | rst_c | |
| lc2_w8731 | rst_c | |
| bc2_w15087 | inh_src | |
| lc2_x6299 | inh_src | |
| lc2_x6342 | res_b | |
| lc2_x6387 | lpstb_b | |
| inh_src | rst_a | |
| lc3_w9470 | rst_c | |
| cdp4_sel1 | rsel14_buf | |
| cdp4_sel2 | rsel15_buf | |
| cdp4_sel3 | rsel17_buf | |
| cdp4_sel4 | rsel16_buf | |
| cdp3_h_wr | wr_r13 | |
| cdp3_l8819 | wr_r14 | |
| cdp4_ld8b | wr_r15 | |
| bd1_n2_u | bd1_n2 | |
| tl4_w3850 | bd1_n2 | |
| tl5_w5761 | bd1_n2 | |
| tc1_bus2554 | c4l_l3 | |
| tc1_f | cdp1_b5_a | |
| tc2_sr_r | cdp1_lw1 | |
| cdp4_in6_s1 | cdp3_g_c2 | |
| cdp4_in6_s2 | cdp3_g_c3 | |
| bc1_d3 | cdp3_g_c4 | |
| bc1_d4 | cdp3_g_c5 | |
| bc1_d5 | cdp3_g_c6 | |
| bc1_d6 | cdp3_g_c7 | |
| cdp4_in_s0 | cdp4_bus_s0 | |
| cdp4_in_s1 | cdp4_bus_s1 | |
| cdp4_in_s2 | cdp4_bus_s2 | |
| cdp4_in_s3 | cdp4_bus_s3 | |
| cdp4_in_s4 | cdp4_bus_s4 | |
| cdp4_in_s5 | cdp4_bus_s5 | |
| cdp4_in_s6 | cdp4_bus_s6 | |
| cdp4_in_s7 | cdp4_bus_s7 | |
| cdp2_c_s2_bus | db_b5 | |
| cdp2_c_s1_bus | db_b6 | |
| lc2_w8857 | lc2_w8298 | |
| lc2_w8930 | lc2_w8692 | |
| lc3_w9337 | lc2_w9079 | |
| lc2_w9166 | lc3_w9299 | |
| lc2_x6432 | lc3_w9947 | |
| tc2_m6447 | lc3_w9947 | |
| tcw_m6404 | lc3_w9947 | |
| tl5_w4807 | ras_o0_alt2 | |
| tc1_p3698 | tc1_ns2 | |
| tl3_w4763 | tc1_o3527 | |
| tl3_w4414 | tc1_o3527 | |
| tl5_w5544 | tc1_o3527 | |
| tc2_m6490 | tc1_p4308 | |
| r9m_l3 | tc2_o5175 | |
| eof_w7818 | tc2_r5589 | |
| eof_w7718 | tc2_sr_g | |
| lc1_w7908 | tc2_sr_g | |
| tl5_w4633 | tcw_c | |
| tl5_w4395 | tcw_m6320 | |
| tl3_w3333 | tl1_w2637 | |
| tl4_w3070 | tl3_e4243 | |
| tl5_w4458 | tl3_e4243 | |
| tl3_w4112 | tl3_w3939 | |
| tl5_w5936 | tl3_w3982 | |
| lc2_w8906 | tl3_w3982 | |
| tl3_w4290 | tl3_w3982 | |
| tl3_w4503 | tl3_w4373 | |
| tl3_e4372 | tl3_w4546 | |
| tl5_w2855 | tl4_w3113 | |
| tl1_w3333 | tl4_w4068 | |
| tl5_w3982 | tl4_w4068 | |
| tl3_e5114 | tl4_w4590 | |
| tl3_e3028 | tl4_w4590 | |
| tl5_w5674 | tl4_w4590 | |
| tc1_bus2684 | tl4_w5068 | |
| tl5_w5500 | tl4_w5068 | |
| tl4_w4718 | tl5_w3245 | |
| tl5_w4850 | tl5_w4503 | |
| inh_n | rst_a_n | |
| inh_ck | rst_ck | |
| inh_rc | rst_rc | |
| inh_lat | rst_lat | |
| eof_w15350 | ck_out | |
| eof_w15390 | bc2_w15607 | |
| tl2_w3722 | tl5_w4937 | |
| rcs_g3245 | tl5_w2722 | |
| tl1_w3678 | tl4_w4590 | |
| tl1_w2857 | rcs_mn3852 | |
| cdp4_in8b_s0 | cdp3_bl_c0 | |
| cdp4_in8b_s1 | cdp3_bl_c1 | |
| cdp4_in8b_s2 | cdp3_bl_c2 | |
| cdp4_in8b_s3 | cdp3_bl_c3 | |
| cdp4_in8b_s4 | cdp3_bl_c4 | |
| cdp4_in8b_s5 | cdp3_bl_c5 | |
| cdp4_in8b_s6 | cdp3_bl_c6 | |
| cdp4_in8b_s7 | cdp3_bl_c7 | |
| cdp3_k_b | bus_eq_r15 | |
| cdp3_k_c | g_eq_r14 | |
| bl0_w14113 | larr_l0_g0 | |
| eof_w17552 | eof_w17362 | |
| tc2_sr_g | ck_out | |
| tl4_w4590 | ck_out | |
| bc3_w17646 | ck_out | |
| cdp3_bl_c2 | db_b5 | |
| cdp3_w7996 | lc2_w8646 | |
| eof_w17362 | disptmg_drv_in | |
| bl0_w15088 | rst_n | |
| rsel12_buf_u | rsel12_buf | |
| cdp3_gate_e | rsel12_buf | |
| rsel13_buf_u | rsel13_buf | |
| cdp3_gate_f | rsel13_buf | |
| bl0_w18081 | cdp3_g_c2 | |
| bl0_w17603 | cdp3_g_c3 | |
| bl0_w17126 | cdp3_g_c4 | |
| bl0_w16649 | cdp3_g_c5 | |
| bl0_w15999 | cdp3_g_c6 | |
| bl0_w15522 | cdp3_g_c7 | |
| busl_x6906 | rst | |
| busl_x6992 | tc2_m6404 | |
| busl_x6949 | tl6_p6187 | |
| busl_x6559 | tl6_p6143 | |
| tl5_w3461 | wl_h1 | |
| eof_w16778 | ck_out | |
| eof_w16172 | eof_w16040 | |
| cdp2_w7300 | cdp2_b_s7_x | |
| d6_out_n_u | d6_out_n | |
| busl_y6805 | cdp2_w6845 | |
| tc1_p4308 | cnt_bus_c | named `ck_a` from 2026-11-24 to 2026-12-12: the wire is not on `ck_a` (`mra` run 12) |
| tc1_m6817 | cnt_bus_b | |
| lc3_e9577 | cdp3_cw_c7 | |
| lc3_e9621 | cdp3_cw_c6 | |
| lc3_e9665 | cdp3_cw_c5 | |
| lc3_e9708 | cdp3_cw_c4 | |
| lc3_e9750 | cdp3_cw_c3 | |
| lc3_e9793 | cdp3_cw_c2 | |
| regs_w17462 | d7_out_n | |
| regs_w17648 | cdp3_n_c0 | |
| dbus_do0_in | cdp3_n_c7 | |
| eof_w17515 | h_eq_r1 | |
| eof_w17166 | bc2_w14955 | |
| tr1_w12265 | rst_lat | |
| tr1_w12005 | cdp4_w10808 | |
| cdp3_n_c0 | rd_b7 | |
| cdp3_n_c1 | rd_b6 | |
| cdp3_n_c2 | rd_b5 | |
| cdp3_n_c3 | rd_b4 | |
| cdp3_n_c4 | rd_b3 | |
| cdp3_n_c5 | rd_b2 | |
| cdp3_n_c6 | rd_b1 | |
| cdp3_n_c7 | rd_b0 | |
| bl0_w15566 | h_eq_r1_n | |
| tl6_p6101 | r8_b6_q | |
| tc1_bus2814 | r8_b6_q | |
| busl_x6603 | r8_b6_q | |
| tl6_p6143 | r8_b7_q | |
| tc1_bus2858 | r8_b7_q | |
| tl6_p6187 | r8_b4_q | |
| bc1_s1 | r8_b4_q | |
| tc2_m6404 | r8_b5_q | |
| bc1_s0 | r8_b5_q | |
| bc1_s0_n | r8_b5_q_n | |
| bc1_s1_n | r8_b4_q_n | |
| tcw_m6278 | tc1_m7100 | |
| tl1_w4095 | tl1_w4287 | |
| tla_w3376 | c4l3_co | |
| tl2_w4080 | rcs_cond_inv | |
| tl2_w4260 | rcs_bd3330 | |
| tl3_w3368 | tl3_w3419 | |
| tl3_w3896 | tl3_w3419 | |
| tl3_w4974 | tl3_w5025 | |
| tl3_e5240 | tl3_w5025 | |
| tl3_e4675 | tl3_e4720 | |
| tl3_e3000 | tl3_w3373 | |
| tl3_w3722 | tl1_w3594 | |
| rcs_cond_lat | rcs_cond_inv | |
| bl0_w15412 | rst_ma | |
| mal_frc_m0 | rst_ma | |
| mal_frc_m1 | rst_ma | |
| mal_frc_m2 | rst_ma | |
| mal_frc_m3 | rst_ma | |
| mal_frc_m4 | rst_ma | |
| mal_frc_m5 | rst_ma | |
| mal_frc_m6 | rst_ma | |
| mal_frc_m7 | rst_ma | |
| mal_frc_m8 | rst_ma | |
| mal_frc_m9 | rst_ma | |
| mal_frc_m10 | rst_ma | |
| mal_frc_m11 | rst_ma | |
| mal_frc_m12 | rst_ma | |
| mal_frc_m13 | rst_ma | |
| bc2_p14823 | lc3_e9756 | |
| cdp2_w7065 | tc1_ns3 | |
| ck_a_u | ck_g6 | |
| tl5_w2722 | rc_l3 | |
| bc2_w14912 | rc_l3 | |
| lc2_w8341 | lc1_w7733 | |
| lc2_w8169 | clk_lc | |
| tl5_w3505 | clk_lc | |
| lc2_w8646 | clk_lc | |
| lc3_m5756 | clk_w | |
| busl_x6820 | clk_w | |
| hc#_rb | hc#_q_n | hc7_rb -> hc7_q_n (`mra` run 5, 2026-11-30: the lower part of the diffusion R ends in a buried contact on the poly of `_q_n`) |
| rc#_rb | rc#_q_n | rc0_rb -> rc0_q_n (`mra` run 5, 2026-11-30: the lower part of the diffusion R ends in a buried contact on the poly of `_q_n`) |
| hsw#_rb | hsw#_q_n | hsw3_rb -> hsw3_q_n (`mra` run 5, 2026-11-30: the lower part of the diffusion R ends in a buried contact on the poly of `_q_n`) |
| sl#_rb | sl#_q_n | sl0_rb -> sl0_q_n (`mra` run 5, 2026-11-30: the lower part of the diffusion R ends in a buried contact on the poly of `_q_n`) |
| c4l#_rb | c4l#_q_n | c4l3_rb -> c4l3_q_n (`mra` run 5, 2026-11-30: the lower part of the diffusion R ends in a buried contact on the poly of `_q_n`) |
| hc#_z | hc#_q_buf | hc7_z -> hc7_q_buf (`mra` run 5, 2026-11-30: the far side of the hold device is one diffusion with node X; re-read item R9) |
| rc#_z | rc#_q_buf | rc0_z -> rc0_q_buf (`mra` run 5, 2026-11-30: the far side of the hold device is one diffusion with node X; re-read item R9) |
| hsw#_z | hsw#_q_buf | hsw3_z -> hsw3_q_buf (`mra` run 5, 2026-11-30: the far side of the hold device is one diffusion with node X; re-read item R9) |
| sl#_z | sl#_q_buf | sl0_z -> sl0_q_buf (`mra` run 5, 2026-11-30: the far side of the hold device is one diffusion with node X; re-read item R9) |
| c4l#_z | c4l#_q_buf | c4l3_z -> c4l3_q_buf (`mra` run 5, 2026-11-30: the far side of the hold device is one diffusion with node X; re-read item R9) |
| cnt_gab | rst_cnt | the gate line of the counters' reset transistors (`_m` to vss) and the RA latches' force line: the reset's copy from gate 9 of the left-centre gate column (`eof` run 81; refresh of 2026-11-30) |
| lc2_w8127 | rst_cnt | `lc2`'s label of gate 9's output; one firm net with the line above (`eof` run 81; refresh of 2026-11-30) |
| tl1_w3594 | rst_ck | `tl1`'s row y 2899, the enable of its two latches in series: track A's net by `tl3`'s thin metal x 4099-4111, firm since `eof` run 82 (refresh of 2026-11-30) |
| tl1_w4937 | tl3_e3550 | `tl1`'s row y 5460, the second input of the NOR that drives `rcs_e4`: one net with the NOR on R9's match by `tl3`'s thin metal x 3948-3962, firm since `eof` run 82 (refresh of 2026-11-30) |
| tl3_tm3955 | tl3_e3550 | the label of `tl3`'s thin metal x 3948-3962 (refresh of 2026-11-30) |
| tl3_tm3955_u | tl3_e3550 | the label on the load plate at that metal's north end (refresh of 2026-11-30) |
| rcs_thin_w | sl_l3 | the label of thin metal W's lower piece (x 2690-2704, y 4950-5640); W is one metal, firm since `eof` run 83 (refresh of 2026-11-30) |
| rcs_u3288_n | sl_l3 | the output of the inverter NOT `rcs_u3288` at the top of the first cluster's west column, carried by thin metal W to the scan line counter's line L3 (refresh of 2026-11-30) |
| rcs_iso2958 | rcs_b1 | the second gate of `rcs_u3425`'s unit, a poly with no connection found until `tla` run 5; its foot onto `rcs_b1`'s tie box is firm since `eof` run 83 (AMB-022; refresh of 2026-11-30) |
| wl_h1 | rc_eq_r7 | the poly band H1 above the mid-right array's counters and its line west to the data of `tl5`'s latch a: R7's match, by the poly row y 6814-6834 from the comparator's strip (`eof` run 86; refresh of 2026-12-01) |
| lc2_w9124 | tl4_w4068 | `lc2`'s label of the output of the inverter below latch C (NOT `lc2_w8822`), on the thin metal x 5967-5981: one net with `tl4`'s latch enable by `eof`'s piece `s4068`, its five stretches over tie boxes firm since `eof` run 84 (refresh of 2026-12-01) |
| lc2_w8450 | eof_w16213 | the label that `lc2`, `busl`, `bl0` and `regs` gave latch B's data line (the pad (5558,8450), the thin metal x 5626, the track x 4822, the bottom bus row y 18125, the thin metal x 10484): one net with the inverter NOT `rst_lat` in `bc2`'s rail column since `eof` run 79, with no uncertain item since `eof` runs 84-85 (refresh of 2026-12-01). Until `eof` run 79 the same label also stood for the ripple counter's clear, which is `lc2_w8907` |
| lc3_m5626 | eof_w16213 | `lc3`'s label of the same line's thin metal x 5615-5638 over its gate pair's two output boxes (no contact in it); the pattern `lc3_m#` has no net left (the other track it named is `clk_w`) (refresh of 2026-12-01) |
| eof_e17385 | bc4_w17127 | |
| eof_e17560 | cudisp_drv_in | |
| bc2_w15565 | rst_c | |
| eof_w13913 | rst_c | |
| eof_w13436 | rst_c | |
| c4l_gab | rst_c | |
| tc2_sr_c | rst_c | |
| bc2_m15867 | eof_w17000 | |
| bc2_m15997 | eof_w16040 | |
| bc2_w15432 | eof_w16040 | |
| eof_w17866 | eof_w16040 | |
| bc2_m16130 | lc2_w8907 | |
| eof_w16259 | lc2_w8907 | |
| bc2_p15781 | eof_w16560 | |
| eof_w16604 | ck_out | |
| eof_w17040 | bc1_g6_in | |
| eof_w17207 | bc1_dec01_n | |
| eof_w17212 | bc1_dec10_n | |
| bc2_w15388 | rc_eq_r6 | |
| cdp1_lw1 | hsw_eq_r3 | |
| tr1_w12135 | c4l_l3 | |
| eof_w12872 | tr1_w12220 | |
| eof_w13088 | tr1_w12220 | |
| eof_w13133 | tr1_w12090 | |
| eof_w14953 | tl4_w5068 | |
| cdp2_b_cin | vss | |
| hsw_ci | rc_ci | |
| cnt_la_a | rc0_q_buf | |
| cnt_la_a_n | rc0_q_buf_n | |
| cnt_bus_a | cnt_bus_b | |
| eof_w7777 | lc1_w7170 | |
| lc2_w8474 | lc1_w7170 | |
| lc3_w9432 | lc1_w7170 | |
| lc2_w8083 | lc1_w7928 | |
| lc2_w9185 | lc2_w9125 | |
| lc3_e9798 | lc2_w9125 | |
| busl_y7432 | lc3_w9299 | |
| tc1_a | r9_b0_q | |
| eof_w15775 | bl0_w17687 | |
| tc1_ns1 | tc1_w1 | |
| bd1_k | bd1_n2 | |
| sl_gab | rst_b | |
| cdp2_w6845 | rst_b | |
| eof_w11065 | tc1_ns3 | |
| eof_w14652 | tc1_m7056 | |
| cdp3_bl_c0 | db_b7 | |
| cdp3_bl_c3 | db_b4 | |
| cdp3_bl_c4 | db_b3 | |
| cdp3_bl_c5 | db_b2 | |
| cdp3_bl_c6 | db_b1 | |
| cdp3_bl_c7 | db_b0 | |
| cdp3_k_a | db_b7 | |
| rcs_thin_e | r3_hi_zero | |
| busl_x7122 | cur_eq_q_n | |
| tc1_ns2 | r8_b0_q_n | |
| cnt_bus_b | r4_b0_q | |
| cnt_bus_c | r7_b0_q | |
| rdp2_t13714 | r7_b0_q | |
| cdp3_c_wr | wr_r12 | |
| amr_ob_c2 | c4l2 | |
| cdp1_l4632 | c4l2 | |
| cdp1_l4676 | c4l3 | |
| eof_w14566 | tc1_o4020 | |
| cdp4_ld | bc1_ld_a | |
| cdp2_trk_s3 | rax_o4 | |
| cdp2_a_s3_bus | db_b4 | |
| cdp2_c_s3_bus | db_b4 | |
| cdp2_trk_s4 | rax_o3 | |
| cdp2_a_s4_bus | db_b3 | |
| cdp2_c_s4_bus | db_b3 | |
| cdp2_trk_s5 | rax_o2 | |
| cdp2_a_s5_bus | db_b2 | |
| cdp2_c_s5_bus | db_b2 | |
| cdp2_trk_s6 | rax_o1 | |
| cdp2_a_s6_bus | db_b1 | |
| cdp2_c_s6_bus | db_b1 | |
| cdp2_trk_s7 | rax_o0 | |
| cdp2_a_s7_bus | db_b0 | |
| cdp2_c_s7_bus | db_b0 | |
| lc3_w9299 | r10_b5_q | |
| lc3_e9756 | r10_b6_q | |
| cdp2_a_s3_a | r11_b4_a | |
| cdp2_a_s4_a | r11_b3_a | |
| cdp2_a_s5_a | r11_b2_a | |
| cdp2_a_s6_a | r11_b1_a | |
| cdp2_a_s7_a | r11_b0_a | |
| cdp2_a_c_s1_a | r10_b6_a | |
| cdp2_a_c_s2_a | r10_b5_a | |
| cdp2_a_c_s3_a | r10_b4_a | |
| cdp2_a_c_s4_a | r10_b3_a | |
| cdp2_a_c_s5_a | r10_b2_a | |
| cdp2_a_c_s6_a | r10_b1_a | |
| cdp2_a_c_s7_a | r10_b0_a | |
| cdp2_a_s3_n2 | r11_b4_n2 | |
| cdp2_a_s4_n2 | r11_b3_n2 | |
| cdp2_a_s5_n2 | r11_b2_n2 | |
| cdp2_a_s6_n2 | r11_b1_n2 | |
| cdp2_a_s7_n2 | r11_b0_n2 | |
| cdp2_a_c_s1_n2 | r10_b6_n2 | |
| cdp2_a_c_s2_n2 | r10_b5_n2 | |
| cdp2_a_c_s3_n2 | r10_b4_n2 | |
| cdp2_a_c_s4_n2 | r10_b3_n2 | |
| cdp2_a_c_s5_n2 | r10_b2_n2 | |
| cdp2_a_c_s6_n2 | r10_b1_n2 | |
| cdp2_a_c_s7_n2 | r10_b0_n2 | |
| cdp2_a_s3_q | r11_b4_q | |
| cdp2_a_s4_q | r11_b3_q | |
| cdp2_a_s5_q | r11_b2_q | |
| cdp2_a_s6_q | r11_b1_q | |
| cdp2_a_s7_q | r11_b0_q | |
| cdp2_a_c_s1_q | r10_b6_q | |
| cdp2_a_c_s2_q | r10_b5_q | |
| cdp2_a_c_s3_q | r10_b4_q | |
| cdp2_a_c_s4_q | r10_b3_q | |
| cdp2_a_c_s5_q | r10_b2_q | |
| cdp2_a_c_s6_q | r10_b1_q | |
| cdp2_a_c_s7_q | r10_b0_q | |
| larr_vm1 | mac_clr | |
| eof_ypd | mac_clr_y | |
| larr_vm2 | mac_cnt | |
| larr_vm3 | mac_ld | |
| larr_vm5 | mac_ck_lo | |
| larr_vm6 | mac_ck_hi | |
| bl1_vm5_n | mac_ck_lo_n | |
| bl1_vm5_dly | mac_ck_lo_dly | |
| bl1_vm6_n | mac_ck_hi_n | |
| bl1_vm6_dly | mac_ck_hi_dly | |
| cdp4_bus_s0 | mac7 | |
| cdp4_bus_s1 | mac6 | |
| cdp4_bus_s2 | mac5 | |
| cdp4_bus_s3 | mac4 | |
| cdp4_bus_s4 | mac3 | |
| cdp4_bus_s5 | mac2 | |
| cdp4_bus_s6 | mac1 | |
| cdp4_bus_s7 | mac0 | |
| cdp3_g_c2 | mac13 | |
| cdp3_g_c3 | mac12 | |
| cdp3_g_c4 | mac11 | |
| cdp3_g_c5 | mac10 | |
| cdp3_g_c6 | mac9 | |
| cdp3_g_c7 | mac8 | |
| cdp4_in6_s3 | mac11 | |
| cdp4_in6_s4 | mac10 | |
| cdp4_in6_s5 | mac9 | |
| cdp4_in6_s6 | mac8 | |
| larr_z_s0 | eof_wstrap_s0 | |
| larr_z_s1 | eof_wstrap_s1 | |
| larr_z_s2 | eof_wstrap_s2 | |
| larr_z_s3 | eof_wstrap_s3 | |
| larr_z_s4 | eof_wstrap_s4 | |
| larr_z_s5 | eof_wstrap_s5 | |
| larr_z_s6 | eof_wstrap_s6 | |
| larr_z_s7 | eof_wstrap_s7 | |
| larr_z_s8 | eof_wstrap_s8 | |
| larr_z_s9 | eof_wstrap_s9 | |
| larr_z_s10 | eof_wstrap_s10 | |
| larr_z_s11 | eof_wstrap_s11 | |
| larr_z_s12 | eof_wstrap_s12 | |
| larr_z_s13 | eof_wstrap_s13 | |
| bl0_w17610 | lp_flag | |
| bc3_w17165 | lp_q1 | |
| bc3_w17299 | lp_q1_n | |
| bc1_ld_in2 | lp_q2 | |
| bc3_w16430 | lp_q2_n | |
| bl0_w17687 | lp_q3 | |
| bc1_ld_in1 | lp_q3_n | |
| cdp3_bl_c1 | db_b6 | |
| tcw_o3437 | tcw_o3326 | |
| tcw_m6362b | tcw_o3550 | |
| tcw_o2823 | tcw_m6362a | |
| tcw_m6362c | tcw_o3820 | |
| tc1_m7100 | tcw_o3240 | |
| ra4_drv_in_u | ra4_drv_in | |
| eof_w15540 | eof_w15523 | |
| eof_w15800 | eof_w15781 | |
| eof_w15270 | eof_w15262 | |
| eof_w15120 | eof_w15128 | |
| eof_w15980 | eof_w15998 | |
| eof_w16197 | eof_w16218 | |
| eof_w17517 | bc1_dec00_n | |
