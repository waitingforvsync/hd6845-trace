# Journal

## 2026-11-14 19:28  M0: groundwork and pilot

Done
- Both shots converted to raw arrays; acid shot resampled into the metal frame
  (`tools/align.py`: affine fit over 270 patches, 0.57 px RMS, residual after
  resampling under 1 px almost everywhere, 2.5 px worst case).
- `tools/view.py` (two-layer views with grid and trace overlay), `tools/tracelib.py`
  (trace format, cells and mirrored instances), `tools/netlist.py` (extraction, rule
  checks, static gate recovery), `tools/build.py` (SVG, netlist, report, floor plan).
- Layer legend worked out on real structures (`notes/layers.md`). The process has
  buried contacts; loads are recognised by their gate-to-output tie.
- Pilot: `trace/pilot.txt`, two gates at 14280-14640 x 14880-15300. Extracts with no
  errors as `a_out = NOT in_a`, `b_out = NOR(a_out, in_c)`. The first overlay fitted
  without correction. A mirrored instance fits the right-hand half of the column.
- Coarse floor plan from a 12-tile survey at 0.2x (`floorplan.txt`, 68 blocks, all
  provisional) and repeat pitches by autocorrelation.
- Provisional pad table (`notes/pads.md`).

Found
- Automatic segmentation is not usable for geometry (reason in `notes/layers.md`).
- The first circuit tried, the RES/LPSTB buffers by the top pads, is a poor teaching
  example because it lies under wide rails; left as AMB-001.
- The die has two kinds of array: horizontal bit-slices at 390.3 px (central and right
  datapaths) and rows at 477 px (left and mid-right arrays). The left array is about
  25 rows tall, more than the 14 bits of MA, so it is not simply one bit per row.
- Rough size: about 26,000 px2 per transistor in dense logic, which puts the chip
  near 5,000 transistors.

Tracing rate
- Not yet representative. Understanding the legend took about 25 views. Once
  understood, a 380 x 380 px region with five transistors took one pass of entry and
  one overlay check. Estimate to be revised after M1 and M2: 300-ish unique dense
  regions after allowing for repetition, a handful of views each.

Not done yet (planned for later milestones)
- Image-space check of cell instances against their master (start of M3).
- Coverage checks (metal or contacts in the photo with no trace over them).
- Rule checks beyond the basics: floating gates, undriven nets.

Next: M1, the pad ring. Start by following the metal plane from the VSS pad and the
rail from the VCC pad to confirm which is which, then each pad's buffer or driver.

## 2026-11-14 20:07  M1 in progress: pad ring

Done
- VSS/VCC confirmed. The top-middle pad sits in the peripheral plane (outer ring =
  VSS). The bottom-middle pad feeds the band inside the pad ring (inner band = VCC).
  With pin 1 fixed, the mix of plain inputs, outputs with drivers and bidirectional
  pads round the die matches the pinout in only one orientation, so the pad table in
  `notes/pads.md` is now firm.
- Output driver cell traced once (MA3) and instanced at all 23 output pads
  (`trace/pads_out.txt`); every instance extracts as two inverters plus a push-pull
  pair, pad = NOT(core signal). Details in `notes/blocks/pads.md`.
- Input side: five identical protection cells under the bottom-right pads, in pad
  order CLK, R/W, E, then RS and CS (which of the last two is which is not yet
  followed to the pads). Each is a wide long-channel clamp to the rail at y 18968.
- Buffer row above them (`trace/inrow.txt`), traced from the left so far:
  gate 0 inverter (input from the core in poly, output leaves left along y 18775),
  gate 2 three-finger inverter fed by CLK, gate 1 two-finger inverter fed by gate 2
  (so gate 1 output is buffered CLK, leaving left along y 19070 towards the block at
  9550-12300 x 19050-19950), gate 3 R/W inverter, gates 4 and 5 inverters in a
  chain, giving both polarities of R/W.

New tools
- `findcell.py`: finds copies of a rectangle anywhere on the die in all eight
  orientations. It can lock onto the wrong finger of a periodic structure (MA11);
  check every placement by overlay.
- `cellcheck.py`: side-by-side picture of each instance against the master. The
  bad-block percentage is only a rough guide; look at the pictures.
- `composite.py` + `view.py --comp`: per-pixel median over all instances of a cell.
  Removes etch residue, debris and metal grain. This is what made the logic under
  the VCC band readable. Use it for every repeated cell.
- `view.py --shift dx,dy`: look at another instance in the master's coordinates. Raw
  metal of a clean instance shows where metal really is (grain = metal).

Things learned about reading the die
- Two logic-cell styles. Small gates: load is a tall poly block (about 70 x 105) over
  a 27 px diffusion strip coming down from a VCC contact, W/L about 0.25; the block
  is tied to the output by a buried-contact box at its lower corner; outputs often
  leave through a second buried contact into a poly bar that becomes the next gate's
  input. Big buffers: load block beside a VCC diffusion strip with the channel
  running sideways under it (W/L about 1.8), and a two- or three-finger pull-down
  with a metal strap joining the outer diffusions.
- Under wide metal the acid shot is unreliable in any single instance (residue,
  fringes). Dark lines seen through metal are edges of poly or diffusion beneath.
- Keep rendered views under about 1400 px wide; wider ones are downscaled on read.

Open
- AMB-003: data pad cell, layers under the VCC band (parked until M2).
- AMB-001 can now be re-read: the RES/LPSTB buffers use the same big-buffer cell as
  gates 1 and 2 of the buffer row.
- Pad squares and the two supply rings are not drawn yet (only MA3's pad).

Next
- Finish the buffer row to x 17500 and the wiring below it (bus lines at
  y 18620-18750, four large rectangles at y 18575-18794, links to the protection
  cells and pads). Then RES and LPSTB, then the block left of the CLK pad.

## 2026-11-14 20:20  M1 status

Traced and extracting cleanly (290 transistors, no rule errors):
- 23 output drivers (cell `outdrv`).
- Bottom-right inputs: five protection cells (`inprot`), CLK and E two-stage buffers
  (`buf3f` + `buf2f`), R/W, RS and CS four-inverter groups (`ingrp`), R/W taps and
  their two diffusion rectangles, one unidentified inverter at the left end.
- Top inputs: LPSTB and RES two-stage buffers (`topin` + flipped `buf2f`).

Still to do for M1, in the order I would take them:
1. The block left of the CLK pad (9550-12300 x 19050-19950) and the wiring between
   it and the input row (12400-13700 x 18500-19600). `clk_b` arrives there on the
   metal at y 19056 (ends at a contact at 12570,19055); the CLK node itself also runs
   left on the metal at y 19103 and turns down at x 12615. A U-shaped poly joins the
   contacts at 12570,19055 and 12852,19103, which cannot be a plain link between
   those two metals, so there are transistors here that need 2.4x views. The block
   has two large multi-finger arrays (9570-10650) and tall rectangles that look like
   bootstrap capacitors (10920-11700 x 19350-19850). This is where the internal clock
   phases are made.
2. Wiring below the input row: strips from pads to protection cells and on to the
   buffers, RS and CS taps and rectangles, and the lines that leave to the right at
   y 18615-18750 (`rw_d`, RS node, `rs_d`, CS node).
3. The two comb protection cells by LPSTB and RES.
4. Pad squares and the two supply rings as drawn metal.
5. Data pad cell (AMB-003), after the bus-interface logic that drives it.

## 2026-11-14 21:25  Clock block

Result
- The main internal clock is NOT CLK. The CLK pin node runs along the bottom of the
  block and drives, through a single contact, a three-stage buffer built from the
  two big arrays: inverter (3 fingers of W 480), inverter (2 fingers), then a
  push-pull pair whose pull-up gate is the inverse of its pull-down gate. No gating,
  no division. Output `ck_out` goes up into the core at x 10845-10870 and away to
  the left at y 19240-19262.
- A gate row of six inverters buffers a global signal `rst_ck` into both polarities
  (lines A and B). Those go right into the core, and down into a "driver logic" of
  two mirrored circuits together with CLK. `rst_ck` was followed 4000 px along the
  bottom bus field to the foot of the left bus field; its source is not known.
- The driver logic is not traced (AMB-007).

Traced: 321 transistors in total, no rule errors. New in the tools: an `edges`
layer in view.py (outlines present in both photos), an annotation layer for
devices that are off in normal operation (`A ... kind=clamp|field`), and `@alias`.

Corrections to earlier work
- Input protection cells redrawn from 4x composites: the pad arrives in poly, a comb
  of buried contacts ties it to the node, and the wide band above is a thick-oxide
  clamp (AMB-005). The previous drawing had the pad strip as diffusion.
- The six "island" devices in the clock wiring are taken to be clamps to VCC
  (AMB-006).

Method notes
- Following one metal line across the die by eye is slow (about one view per
  1300 px at full scale). Lines in the bus fields should be traced as bundles when
  those fields are done, not one at a time.
- Big multi-finger devices are quick: columns of contacts and gate strips read
  directly at 0.9x, and a schematic rectangle per group is enough for the netlist.
- The decisive questions were all junctions: which poly reaches which contact.
  Each took one 5-6x view. Deciding early which junctions matter, and looking only
  at those, would have saved many of the survey views.

Next
- M2: bus interface and register decode. `rw`, `rs`, `cs` and `e` are ready at the
  input row; the decode array is at 14180-15780 x 13480-14680.
- Carry AMB-007 and the source of `rst_ck` as open items to pick up from the core.

## 2026-11-14 23:19  Second die, clock generator, register decode

Three shots of a second die were added and registered into the reference frame
(`tools/align.py`, layers `metal1`, `acid1`, `acid1b`). `acid1b` (hd6845acid2.jpg) is
clean and changes what is readable; its colour legend is in `notes/layers.md`.

Done, in the order agreed
1. Legend for the clean shot, calibrated on six known places. Two lessons: metal
   protects a margin beyond its edges (narrow gaps between lines leave only a thin
   dark bar), and the colours shift across the die (open diffusion is green near
   the edge, pink in the decode array), so the legend must be re-checked locally
   against structure.
2. Clock driver logic: it is a two-phase non-overlapping clock generator.
   `ck_a` = NOR(delayed `ck_b`, CLK), `ck_b` = NOR(delayed `ck_a`, NOT CLK). Traced.
   The earlier reading of this block from the chip-2 shots was wrong in several
   places; the note in `notes/blocks/clock.md` replaces it.
3. Data pad cell: re-read, much more established, still not traced. It has more
   logic than two inverters. Parked again with the facts listed (AMB-003).
4. Existing traces checked against the clean shot: gate groups, protection cell and
   output pre-driver agree; the two inferred joins in the clock output stage are
   confirmed.
5. Register decode array read (`notes/blocks/decode.md`): 18 columns, each a 5-input
   NOR, selecting R7 R6 R4 R0 R2 R1 R10 R5 R3 R8 R9 R11 R13 R12 R14 R15 R17 R16 from
   left to right. Read by measuring colour at every crossing, with four independent
   consistency checks.

Trace: 443 transistors, no rule errors.

Method notes
- Regular arrays should be measured, not eyeballed: at 2.7x my impression of
  which crossings had transistors was wrong in places where the colour measurement,
  backed by the consistency checks, was right.
- Phase correlation fails inside regular arrays, so `acid1b` registration there is
  interpolated. Calibrate row and column positions from profiles before sampling
  (`tools/pla_read.py` hard-codes the measured ones).
- A cell that resists two passes should be left until its inputs are known. The
  data pad cell cost about 25 views over two sessions without a consistent reading.

Next
- M2: row drivers of the decode array and the address register; the cells above the
  array; where the 18 select lines go; then the bus interface that produces the two
  lines into each data pad cell, and back to AMB-003.

## 2026-11-15 18:48  Parallel round

Twenty-six agent runs on seventeen blocks, each working from `notes/tracing-guide.md`
on its own files. The round ended when the usage limit was reached; the last eleven
runs were resumed after it reset and all reported. By the user's instruction, work
is serial again from here.

All blocks together: 2,593 transistors, no rule errors, no warnings (443 before the
round). Cross-block joins are in `trace/zz_joins.txt`.

Established by tracing
- Register decode rows come straight from a 5-bit address register (five transparent
  latches above the decode array); five inverters right of the array make the
  complement rows.
- Register strobes: `wr_rN` = (register N selected) AND NOT `wr_stb_n` for R0-R15;
  R12-R17 also have a buffered select (believed read enables); R16/R17 have no strobe.
- `wr_stb_n` is the output of a latch, open while E is high:
  `c = NOR(rw_d, m255, cs_d)` with m255 believed NOT rs_d, `n1 = NOT(qb OR (E AND NOT c))`,
  `qb = NOT(n1 OR (E AND c))`, `wr_stb_n = NOT n1`. Nothing traced closes the strobe
  when E falls. The address register's load strobe is
  NOT(NOT(x OR (E AND NOR(rw_d, rs_d, cs_d)))), x unknown.
- Horizontal registers in the right datapath, identified by following their strobes:
  R0, R1, R2 (8 bits each) and R4 (7 bits), each with an equality comparator
  (true XOR per bit, wired-NOR line) against per-slice `c` lines. R0 has a second
  comparator against R0 shifted one place (R0/2), 7 bits. No `c` line is driven in
  the right datapath: all leave at its lower left.
- Central datapath: static register rows (6, 5, 6, 8 bits, the last two readable onto
  an 8-line bus), two 5-bit comparators (one plain equality with one bit's register
  input replaced by a three-term function from the logic beside it; one with a ripple
  chain between slices), a 4-way selector with three latch rows. No counter found.
- Left array: the 14-bit memory address counter (incrementer with carry groups of
  7, 3, 4; dynamic node taking the incremented value or a load value; static stored
  bit; clear device). Reload path and bit numbering not yet traced.
- Mid-right array: 19 rows in groups of 4, 3, 4, 4, 4; an AND chain over a per-row
  node q with group look-ahead, toggle-like logic, a stage clocked by `ck_a` and
  `ck_b`; right-hand columns not traced.
- Global wiring: `ck_out`, `ck_a`, `ck_b`, E, R/W, RS, CS, RES, LPSTB mapped to their
  first entries. The clock block's `rst_ck` is not `ck_a`: it is the inverse of a
  core signal X, whose driver is an inverter in the gate column left of the select
  logic; X also gates a latch there.

Corrections made during the round (each was a wrong statement at the time)
- `rst_ck` = `ck_a` (mine, from a 1.1x view): no such link.
- "strobe = NOT E" (one agent): the line it followed is broken; settled by a second
  agent's measurement.
- "this row is R0" (one agent): a track-scanning tool bridged a jog; two later runs
  agree it is R2.
- Several briefs of mine guessed structure wrongly (address register position, data
  bus units per pad, "logic" that was a routing channel, eight slices everywhere).

What worked
- One file prefix per block, `TRACE=` isolation, a locked commit script, and a ports
  table per block. Joins show up as multi-name errors in the combined extraction and
  are resolved in one coordinator file.
- Independent re-derivation: both wrong identifications above were caught because a
  second agent reached the same wires from another side.
- Measurement over impression: colour profiles for junctions, grain for metal breaks.

What did not
- Yield per run: 60-80 images buys one or two cells in an array (100-250 transistors
  with repetition) or about 25 transistors of random logic.
- Track-scanning tools are not safe for connectivity (bridges at jogs, false breaks).
- The clean shot's colours are local; three blocks needed their own legend.

Next (serial, in this order)
1. Mid-right array, x 12770-13040 and its wiring channel: is q the stored bit of a
   counter, and do its 19 outputs become the `c` lines the horizontal and vertical
   comparators use? (Groups 4+3, 4+4, 4 would fit a 7-bit, an 8-bit and a 4-bit
   counter; that is a hypothesis.)
2. Where the R0, R1, R2, R4 match lines go (tracks k7, k8 of the strobe channel and
   onward): the horizontal control logic.
3. The lower half of the top-centre logic (source of the three signals that modify
   one comparator bit), and the cross-coupled group below the central datapath.
4. Memory address counter: reload path and bit numbering.
5. Remaining rows of both datapaths; data bus; pad ring; then simulation (M5).

## 2026-11-15 21:05  Serial again: the counters

After the parallel round, back to one block at a time (user instruction). Two requests
from the user during the session, both recorded in `PLAN.md` and `CLAUDE.md`: a "visual
6845" as a deliverable (so every transistor is to be traced, M7), and schematics that
show registers, comparators and counters as blocks plus one gate-level sheet per kind.

**Established**

- The mid-right array is three synchronous counters built from one bit cell: 8 bits
  (rows r11-r18), 7 bits (r4-r10), 4 bits (r0-r3). The cell is a master-slave pair:
  `na = NOR(L3, NOT m)`, master `a` takes `na` on the master clock, `p3 = NOT a`,
  `d = n1 = NOT p3`, slave `q` takes `d` on the slave clock; `m` is the next value, made
  from `q` and the carry. Extracted, 629 transistors, all 19 rows checked against the
  master in two shots.
- **The 8-bit counter is the horizontal character counter.** Its master outputs `n1`
  are the `c` lines of the R0, R1 and R2 comparators: six of the eight joins closed by
  geometry when the wiring channel was drawn (rdp3's and bd1's ports met mine), the
  other two are named in both blocks' notes. Bit 0 is the bottom row; in the right
  datapath slices s1..s7 are bits 0..6 and s0 is bit 7.
- **The comparators see the master, not the slave.** What leaves each bit is `n1`, the
  buffered master latch, which already holds the next count during `ck_b`.
- **The three counters have separate clocks.** The horizontal and the 4-bit counter run
  on `ck_b`/`ck_a` every cycle. The 7-bit counter's master and slave clocks are two bus
  lines from the west (E and D of the routing channel between r3 and r4), so it steps
  only when the logic there pulses them. Its outputs go to the upper right array (the R4
  and R6 comparators): the character-row counter.
- rdp2's unidentified 7-bit register "RF" is **R6**: its strobe line runs down track T0
  of the wiring channel into bd1's `wr_r6`.
- `ck_a` reaches the 4-bit counter by a diffusion cross-under, a tapless line through
  rows r10-r4 and a bus line; the same bus line carries `ck_a` on west.
- Fourteen cross-block joins closed by geometry (`trace/zz_joins.txt`); full extraction
  2,745 transistors, 0 errors, 0 warnings.

**Corrections to what was reported before**

- "`q` is a line from outside, so the array is probably not a counter" (third mra run,
  repeated in my last summary): wrong. The `q` poly ends in a buried contact on the slave
  pass gate. My own hypothesis in that summary (8 + 7 + 4 counters) is what the trace
  now shows.
- "The line x 12902 is `ck_b`" and "the rail x 13025 is `ck_a` for all 19 rows" (third
  run and trunks): both wrong. The first ends free above the `ck_b` contact and is fed
  from the top; the second is three pieces on three nets.
- My first drawing of L3 for rows r4-r10 had no feed (AMB-008). It has one: its widened
  lower end turns onto a contact I had given to the neighbouring line.
- Twice in this session the eye joined two diffusions in the clean shot that a colour
  profile showed to be 20 px of field apart.

**Tools and method**

- `tools/classmap.py` and `view.py --layers class`: false-colour class map of the clean
  shot (poly / channel / diffusion / field). It made the fourth column readable in an
  afternoon. Limits are in its docstring and in `notes/blocks/mra.md`.
- `tools/strips.py`: a long channel as strips side by side, any layer, with the trace.
- **Wiring channels must be read in the clean shot.** Poly runs hidden under the metal
  tracks for hundreds of pixels; the metal shot shows none of it. bd1's and bd3's
  channels were read mostly from the metal shot and should be looked at again.
- Where no metal lies above, the chip-2 metal shot shows diffusion directly.
- A through-line drawn "once, full length" by an agent is a claim about every routing
  channel it crosses. Three of those claims were wrong here. Check each crossing.

**Open, in the order I would take them**

1. The logic west of the counters (x 10400-11700 and the bands above row r0): it makes
   the row counter's two clocks (bus lines D, E), its L3 line (metal along y 13005), the
   carry-ins of r10 and r18, `rst_cnt`, and it receives the R2 match (bus line F/G) and
   `ck_a` (bus line C). This is the end-of-line / end-of-frame control: M4.
2. The rest of the bit cell: node `m`'s pull-up and the unresolved branch (B3, B4, load
   1 in `mra_col2`). Until then "next = q XOR carry" is believed, not extracted, and how
   a counter is cleared is unknown (L3 is `ck_a` for the horizontal counter, verified by
   following its poly in the clean shot, so the clear is not there).
3. North of the array (y < 7130): the 4-bit counter's outputs, `wr_r3`, `wr_r5`, L3 of
   r0-r3 and the VSS/VCC rails all leave there (`amr`, `rdp1`).
4. The east ends of the wiring channel that rdp2 saw and did not draw (row counter bits
   r4-r6, bus lines A, B, F), and the stretch between rdp3 and bd1 (bits r13, r14, r17).
5. Then as before: remaining datapath rows, data bus and pad cell (AMB-003), bd1/bd2/bd3
   re-read in the clean shot, top-left / left-centre / bottom logic, pad ring.

## 2026-11-15 22:59  West of the counters: the row counter's clock generator

Serial. Blocks `wl` (new, complete) and `bw` (new, wiring part-way). Full extraction
1,669 nets, 2,768 transistors, 0 errors, 0 warnings.

**What was established**

- West of the counters there is almost no logic: x 10850-11700 below y 9450 is a bus field
  of about twenty vertical metals. The logic is one block beside the 4-bit counter
  (x 11080-11660, y 6950-9150), 23 transistors, all extracted (`notes/blocks/wl.md`).
- **The character-row counter's two clocks are made there from one step pulse `p`** by a
  non-overlapping generator: slave clock = NOR(buffered master clock, p), master clock =
  NOR(NOT p, buffered slave clock). The two NOR drivers are 350 px wide with strong loads.
  So the row counter's master latches take the next count while `p` is high and its slaves
  pass it on when `p` is low again: one step per pulse of `p`.
- **`p` = NOR(a, b).** `a` is `rst_rc`, the same core signal whose other copy (`rst_ck`)
  holds `ck_b` low in the clock block: one signal stops both the horizontal counter's
  master clock and the row counter's step. `b` comes from far away: followed west along the
  central datapath's channel 3, north in a nested bundle at x 7790-7930, west through the
  crossing field x 6330-7700 to a contact (5838,7470) and up a metal x 5841 that goes north
  into the top-left logic (`notes/blocks/bw.md`).
- `ck_a` and the R2 match (the horizontal sync position) are taken west on the same
  channel; `ck_a` then goes north at x 7421, the R2 match ends on a metal at x 8340.
- The VSS rail of the block feeds mra's "rail x 11828" (mra's open point A4, closed).

**Corrections**

- mra's line x 12285 (`rc0_q_buf`), "one metal through all nineteen rows, no contact", is
  three pieces cut at two of the four routing channels. The top piece feeds an inverter in
  `wl` and nothing found drives it: a contact has been missed in the rows (re-read R8).
- cdp2's note that the channel-3 lines "turn down" at their west end: they turn north.

**The user's instruction about revisits (2026-11-15)**

"Make sure the need to revisit is noted somewhere where it will be done later, and please
learn from this for the future." Done as: a **Re-read list** in `notes/work-packages.md`
(nine entries now, each a task with region and reason, to be worked off before M5), a
Re-read rule in `CLAUDE.md`, and traps 10-12 in `notes/tracing-guide.md`. A doubt about
earlier work goes on that list in the same commit; a remark in a report does not count.

**Tools and method**

- `tools/classmap.py --open`: where neither chip has metal, the class comes from the two
  chip-2 shots, which show open diffusion redder than open field. In the clean shot alone a
  wide open diffusion is only slightly greener than field (it had been read as field) and
  appears as pink boxes with heavy outlines between metals. With this the big drivers
  could be read in one pass.
- A crossing of a poly line under a metal in the clean shot shows a dark ring at each metal
  edge. That is the metal's margin, not a contact: a contact has a widened pad and a green
  dot. All five channel-3 lines cross twenty metals this way with no contact.
- Trap 11 struck again within the hour (`rc0_q_buf`). Any line longer than one row group gets
  looked at where it crosses each routing channel before it is used.

**Open, in the order I would take them**

1. The source of `b`: the metal x 5841 north of y 6300 (top-left logic, `tl`). That is
   where the row counter's step is decided (scan line count, end of line): M4.
2. What `a` / `rst_ck` is: bd1's `rst_a`, which comes from the bottom bus field.
3. Re-read R8/R9 in the counters (the line x 12285 and node `z`), then the rest of the bit
   cell (node `m`'s pull-up, B3/B4): the counters' next-state and clear are still not
   extracted.
4. North of the counters (`amr`): the 4-bit counter's outputs, bands H0/H1/H4, `la_n`.
5. The bus field's own lines; the ends of the other channel-3 lines; then as before.

## 2026-11-15 23:24  The row counter's step followed to its gate

Serial. Blocks `bw` (route completed), `tla` (new, three gates). Full extraction 1,676
nets, 2,778 transistors, 0 errors, 0 warnings.

**What was established**

- `rc_stepreq_n`, the row counter's step, was followed to its driver: up the metal x 5841 to
  (5838,5585), west as poly through a second crossing field to (3518,5587), by metal to
  (3283,5238) and by poly to a buried contact on the output node of a gate at (2975,5035)
  in the top-left logic. About 9,000 px of wire from the counters, all drawn.
- That gate: **`b = NOR(in1, in2, in3)`**. Beside it: `in3 = NOR(e3, e4)` and
  `m2 = NOR(in2, in3)`. All three extracted (`notes/blocks/tla.md`). So the row counter
  steps when `in1` or `in2` is high, or when `e3` and `e4` are both low.
- `in1`, `in2`, `e3`, `e4` each lead on into bus fields: `in1` up a 2,200 px bus line and
  east along the top of the logic to another field at x 4140-4420; `in2` to a poly going
  west at y 5411; `e3` and `e4` onto two more bus lines. None reached a gate yet.

**What it means for the plan**

The top-left "logic" (2100-6400 x 2500-6350) is gate clusters joined by bus fields whose
lines are in pieces. Chasing one signal at a time does not converge there. It has to be
traced whole: every cluster, and every bus piece with its contacts. That is the bulk of M4
and it is large (my estimate: 300-500 transistors and several hundred wire pieces). It
would divide well among parallel agents (one cluster or one bus field each), which by the
standing rule needs the user's word.

**Method notes**

- Under a wide rail the clean shot shows field as pink with an olive stripe down the
  middle, and the class map paints the stripe as diffusion. It is not: diffusion under a
  rail is the tan boxes only. (Read as a continuous column at first; it would have made a
  transistor with VSS on both sides.)
- A load plate in the open shows the edges of the diffusion strip under it as two dark
  lines across the plate, so one plate over a 28 px strip looks like two or three plates.
  The chip-2 shots show it as one piece of poly.
- A bus line piece and the next piece at the same x can be 40 px apart end to end. Every
  bus line is followed in both shots; a 1x metal view shows one line.

**Open, in the order I would take them**

1. The cluster x 2440-3090, y 4590-5330 in full (R1's columns, the remaining loads, the
   column above gate E0, the thin metal's taps), then the vertical bus x 3090-3380 piece by
   piece, then the clusters above and below it.
2. The rest as listed in the previous entry (what `a` is; re-read R8/R9; `amr`; the bus
   field between datapath and counters).

## 2026-11-16 00:25  The step logic, three levels deep

Serial, block `tla`. Full extraction after this entry: see the ship line. User: "carry on
serially for now please. The NOR gates are intriguing and I would love to know what they
are doing."

**What was established** (all extracted, `notes/blocks/tla.md`)

- step = in1 OR (NOT e4 AND ((x1 AND NOT a2) OR NOT e3)), from seven gates:
  b = NOR(in1, in2, in3); in2 = NOR(w2, e4); in3 = NOR(e3, e4); w2 = NOT c1;
  c1 = NOR(a2, b1); b1 = NOR(x1, a2); and m2 = NOR(in2, in3), the complement of the
  bracket, which feeds further logic in the same column.
- The cluster is two mirrored columns of small NORs either side of a VCC rail, each NOR on
  a diffusion column beside a VSS rail with its load between the rails. It runs from
  y 2940 to 5330.
- `e4` is a global: 7,000 px followed, from the cluster to the left bus field at x 6559,
  still going south. Every contact on it so far is a gate.
- `e3`, `a2`, `x1` all come from the east (y 2728, 3761, 3547); `in1` from the bus field
  at x 4279.

**Not established**: what any of the five inputs is. The reading "end-of-line strobe and
scan-line comparisons" is a guess from the formula's shape.

**Corrections**

- The round blob at each load's lower corner is the load gate's buried-contact tie, not a
  metal contact to the thin metal (I had drawn in3's node onto the thin metal).
- Bus line A's pieces A1 and A2 are 35 px apart end to end, with the gate poly visible
  between their pads: settled at 6.5x in both chips. Had they been one piece, c1's output
  would have been tied to its own input.

**Tools**

- `tools/tla_tracks.py`: where a track has metal; `tools/tla_contacts.py`: contact
  candidates on a track from the clean shot's colour. Both only say where to look.
  The contact finder missed A2's third contact (3103,3762) on the first pass because the
  line's x drifts 8 px along its length: profile at the measured x of each stretch.
- `strips.py --layer class`: 3,000 px of a bus in one image, pieces, crossings and contacts
  all visible.
- A net with gates on it and no driver means a contact is still missing: it found A2's.

**Open, in the order I would take them**

1. `e4`'s source: on south down the left bus field (x 6559 from y 8850); and from the
   other side the R0 match line on bd1's k7/k8 (re-read item R1 covers that channel).
2. The rest of this cluster: y 3400-4590 east, the west side above y 4940, b1's load.
3. `in1` (bus field x 4140-4420, then the middle or right gate column), `e3`, `a2`, `x1`
   to the east.
4. As before: what `a` (`rst_rc`) is; re-read R8/R9; `amr`; the bus fields.

## 2026-11-16 01:00  The chase of e4

Serial, blocks `tla`, `trunks`. Full extraction 1,683 nets, 2,789 transistors, 0 errors,
0 warnings. User: "shall we carry on then?"

**Aim**: name `e4`, the input that gates the whole step logic. **Not achieved.**

**What was established**

- `e4`'s net is drawn end to end: 17,000 px from the top-left cluster to a gate in bc1's
  left column at (7317,15435). It has five loads, all gates; its driver was not found.
- It is not RES and not `m2` (both looked possible; both refuted at high zoom).
- `res_b` and `lpstb_b` are traced to their ends: lines 3 and 4 of a five-line poly bus at
  x 5100-5290, where `e4` is line 5. From there all five go east together.
- bc1's 13-line bus line y 14526 is two nets split at x 7012/7100.

**Tools**

- `tools/follow.py`: follows one metal line through corners and diagonals using both
  chips' metal shots. Tested on four hand-traced lines. Two faults found and fixed in use:
  it bridged a gap before looking for a corner (stepping onto the next line of a
  staircase), and its corner test did not bridge the 4-8 px step line where metal comes
  off a poly edge. One fault remains: it can miss a corner right at a contact-rich end
  (it ended `res_b` 20 px short of its last turn). Ends are looked at by eye.
- `tools/xfield.py`: contact colours over a crossing field. Not usable where there are no
  pads (the colour drifts by the row); kept for fields with pads.

**What went wrong and what I changed**

- I followed the wrong net for 2,500 px (the eastern half of bus line y 14526) because a
  1.9x strip showed one continuous line; it is two pads 90 px apart. Caught when the
  metal shot at 5x showed the pads' metals going different ways.
- I nearly reported "e4 is RES" on the strength of a 217 px overlap and a tool's end
  point. Traps 13-15 in the tracing guide are from this.

**Assessment**

Chasing one signal from its loads does not find its driver in this part of the die: the
nets are long, cross three bus fields and have no landmarks. Two days of serial work have
given the step formula and five well-drawn but unnamed inputs. Naming them needs the
regions they come from traced as wholes: the top-left clusters (where the scan line
counter probably is), bc1/bc2 and the gate column of bd1. That is the same conclusion as
on 2026-11-16, now with tools that make the bus fields cheap.

**Open, in the order I would take them**

1. Finish the `tla` cluster as a block (about twenty gates), using the unit structure and
   `follow.py` for its bus pieces; then the cluster's twin columns at x 3450-3900 and
   x 4650-5050.
2. bd1's gate column (re-read R1): it holds what the R0 match feeds and what makes X.
3. The poly bus's other four lines east of the pads, and the diagonal fan.

## 2026-11-16 01:23  Signal names

The user asked whether signals were being renamed as they were understood (they were
not: only joined by alias), and then: "one of the aims here should be to ensure that all
labels are meaningful, or at very least are described in a table if it's hard to name
them. Make sure that all the documents reference the correct names."

Done, at the source:

- 672 net names renamed in the trace files (labels, templates, tags, aliases): counter
  bits (`hc0`-`hc7`, `rc0`-`rc6`, `hsw0`-`hsw3` and their nodes), registers and comparators
  by register number and bit (`r1_b3_q`, `r0c_b5_x`), match lines (`h_eq_r0`...), write
  strobes (`wr_r6`), the row counter's clocks and step (`rc_ck_m`, `rc_step`,
  `rc_stepreq_n`), the inhibit signal and its copies (`rst_a_n`, `rst_ck`, `rst_rc`,
  `rst_lat`), bus control (`wr_data_sel`...). Extraction unchanged: 1,683 nets, 2,789
  transistors, 0 errors, 0 warnings.
- The same table applied to every note, the plan, the instructions and the floor-plan
  descriptions (771 replacements). **This journal was rewritten too**: entries above use
  the new names. The old names are in "Former names" at the end of `notes/signals.md`.
- `notes/signals.md`: the glossary. Every one of the 1,526 named nets is covered by a row
  (name or pattern) saying what it is or, for a placeholder, what is known. `tools/build.py`
  checks it and reports names it does not cover (now 0).
- Convention `NAME_u` for a wire believed to be NAME whose join is not drawn. The rename
  exposed 14 such open joins that had been hidden behind unrelated-looking names; they
  are listed in `notes/work-packages.md`.
- Overlays and the SVG now show the canonical name of a net at every label.
- `tools/rename.py OLD NEW` for every later identification; `tools/signals.py` for the
  check on one block.

Not renamed: the central datapath rows, the left array and the two small logic blocks,
whose registers have no numbers yet. Their names stay by place and are described in the
glossary.

## 2026-11-16 02:03  Floor plan, names, and the step logic two more levels deep

Serial, no agents (user: "while unsupervised, just work serially"). The user asked for the
floor-plan labels to be tidied, for tracing to continue, and "let's see if later on new
discoveries reveal the nature of e4". Full extraction at the end: see the ship line
(2,810 transistors at the last build, 0 errors, 0 warnings).

**Housekeeping done**

- Floor plan: labels are placed inside their own block clear of smaller blocks and of each
  other; blocks too small for a name get a number and a legend panel; names made consistent;
  superseded coarse blocks dropped; `out/floorplan_legend.txt` lists every block as text.
- Signal names: see the entry above ("Signal names"). The glossary check is part of the
  build and stays at zero uncovered names.
- Two open joins closed by drawing them: `h_eq_r0` and `h_eq_r1` between the right
  datapath and the strobe channel. `h_eq_r1` and `rst_lat` followed on, through the bottom
  bus field, to poly lines entering the bottom-centre logic at (10940,17598).

**The step logic (block `tla`)**

- Corrected formula: **step = in1 OR (NOT e4 AND NOT (e3 AND a2))**. `b1` has a third
  pull-down that the first pass missed (a strap from an inverter of NOR(e3,e4) to a gate
  hidden under a thin metal), which removes `x1` from the step.
- `in1` = NOR(`rcs_mu`, `rcs_mv`) is made in the middle cluster (x 3450-4110), a twin of the
  first; `rcs_mu` is an inverter there.
- The step condition does not only go to the step gate. `rcs_cond` = NOT e4 AND NOT(e3 AND
  a2) is sampled by a pass transistor into a dynamic latch (`rcs_cond_inv`) and gated into
  an AND-OR-INVERT (`rcs_n4200`) by a strobe, `clk_tl` (one junction of this is
  AMB-009).
- That strobe was followed to its far end: 4,500 px, out of the cluster's foot and south
  down x 2457 to the **left column beside upper row 2 of the left array** (`larr`).
- So the vertical logic is: three gate clusters at x 2450-5050, y 2950-5450, plus the nine
  upper rows of the left array and their left column. About 34 of perhaps 75 gates of the
  clusters are not traced; the upper rows are not traced at all.

**e4**: still not identified. Nothing found today names it. Its driver is not in the
first cluster; every contact on its 17,000 px is a gate.

**Method notes**

- Where no metal lies over a structure, read it in the **chip-2 shots at 6-7x**: poly bands
  are crisp, and a diffusion edge shows as a dark line running across the bands. The clean
  shot is poor there (it is the shot for what was under metal).
- A poly that ends inside a diffusion without crossing it, inside a ring, is a buried
  contact; one that crosses with the diffusion's edge lines visible through it is a gate.
  Class runs down the diffusion (`classmap.classify` on a 7 px column) tell the two apart
  where a thin metal hides them.
- Check a newly extracted gate for sense. `rcs_cond` first came out as NOR(strobe, m2)
  feeding a gate with the term (strobe AND that NOR), which can never be true: that is
  what exposed the pass transistor reading.
- `tools/follow.py` now stops when it returns to a corner it has turned (it was started on
  a wide rail and looped).

**Open, in the order I would take them**

1. The left column beside the upper rows of the left array (x 2480-2860, y 6700-10900) and
   those nine rows: where `clk_tl` comes from. With them the scan-line side of the
   vertical logic should become nameable, and through it e3, a2 and e4.
2. The remaining units of the three clusters, unit by unit (first cluster: y 3690-3800,
   4320-4535, 4830-5330 east; the whole west column above y 4940).
3. The gate column of the strobe channel (y 15860-16125), where `h_eq_r0` is sampled on
   `ck_out`: observations are in `notes/blocks/bd1.md`.
4. The bottom-centre logic, which receives `h_eq_r1`, `rst_lat` and e4.

**Addendum, same session: the strobe has a driver.** The strobe (former name `rcs_bb3807`) is now `clk_tl`:
it is the output of an inverter at (2626,7908) in the left column beside upper row 2 of
the left array (traced, extracted: `clk_tl` = NOT `ck_out`). The left column there is
the downward continuation of the first cluster's west side (same VSS and VCC rails, same
"rail gate" inverter as `rcs_w2`). Its input `ck_out` comes down a metal at x 2370 from
a contact (2365,5847) at the foot of the first cluster and carries on south at x 2500.
A signal that is made in one place, run 2,000 px, inverted locally and run 2,200 px back
is being distributed like a clock; which signal it is, is the next thing to find, in the
small cluster at y 5650-6300.

**Second addendum: the strobe is the clock.** Following the inverter's input (not its
output) with `tools/follow.py` gave the answer in one call: the metal that leaves the
inverter's pad southwards runs 17,238 px down the left edge and along the bottom to the
clock block. It is the left-edge trunk of `ck_out`, which trunks had drawn only to
y 18300. So the inverter's input (former name `rcs_stb_n`) **is `ck_out`** and the strobe is `clk_tl` = NOT `ck_out` (CLK
polarity). Joined by geometry (the missing 10,300 px of trunk are drawn; the extraction
merged the two nets with no warning) and renamed everywhere.

What that settles: the step condition `rcs_cond` is latched while CLK is high. What it
does not settle: e3, e4, a2 and in1 are still unnamed.

Lesson: when a net has only gate loads, follow the *input* of whatever drives it before
giving up, and try the follower from the far end of any long line a trace left unfinished:
`ck_out`'s trunk "followed at 1x to y 18300" was 10,000 px short of its end.

## 2026-11-16 08:42  Two more counters, their clock generator, and the upper right datapath

Serial. New blocks `ur`, `urch`, `rdp1`, `slbus`. Full extraction 2,014 nets, 3,364
transistors, 0 errors, 0 warnings. User: "let's continue".

**What was established**

- **The nine upper rows of the left array are counter bits**: nine copies of the mid-right
  array's bit cell (`tools/findcell.py`, scores 0.88-0.92). A 4-bit counter (rows u0-u3)
  and a 5-bit one (u4-u8), plain ripple chains, sharing one master and one slave clock.
- **Their clock generator is a second copy of the row counter's**, in the left column
  beside rows u0-u2 (found the same way; the generator is now a shared cell). Both
  counters step once per pulse of `lc_step`, which comes from the left-centre logic.
- **The 5-bit counter is the scan line counter** (`sl0`-`sl4`). Its five output lines were
  followed and drawn 9,000 px east, through the central datapath's channel 2 (unused
  there), to the comparator of R5 in the upper right datapath.
- **The upper right datapath's top rows** (`rdp1`) are built from the cells of the rows
  below: R6's comparator, R7 and its comparator, and a top row holding **R5** (5 bits) and
  **one nibble of R3** (4 bits), each with a comparator. 284 transistors by instancing.
  Strobes `wr_r7`, `wr_r5`, `wr_r3` followed in; `rc_eq_r6` joined to the strobe
  channel's track k4.
- **The mid-right 4-bit counter is the horizontal sync width counter** (`hsw0`-`hsw3`):
  its four outputs end under the counter tracks of R3's comparator.
- **Bit order of the upper right array**: slices left to right are bits 0-6. Names of R4,
  R6, R7, R5, their comparators and the lines `ubus`, `uc` now carry bit numbers.

So the registers found so far: R0, R1, R2 (lower right), R4, R6, R7, R5, R3-nibble (upper
right), all with equality comparators. Still to find: R9 and the cursor and start-address
registers (central datapath), R3's other nibble, R8.

**Mistakes caught**

- Instancing the clock generator put its input contact on the neighbouring metal
  (`clk_tl`); the first extraction said "the scan line counter is clocked by CLK". The
  overlay showed the real pad one track to the west. Per-copy differences of an instanced
  cell must be looked for at every port, on the overlay, before the extraction is read.
- The last comparator slice of a group came out as "x = NOT nor": its series pair ends on
  a VSS land of the next slice's rail, absent at a group's right end.
- A straight "c track" profile showed a gap in every latch row; it is a jog of the track,
  the same in every row, not a break.

**Method**

- **`findcell.py` first.** Three blocks today (252 + 16 + 284 transistors) came from
  cells already traced. Before tracing any regular-looking region by hand, try every known
  cell against it, in all orientations.
- `tools/rowstrips.py`: the same strip for every row of an array in one image.
- Poly lines that change line position in a knot: check the result against an independent
  expectation (here: bits must come out in order across the slices).

**Open, in the order I would take them**

1. Where `lc_step` is made (left-centre logic, at about (5030,7000-7150)): the scan line
   counter's step. And the scan line counter's other comparators (R9 at least): its lines
   pass channel 2 unused, so R9's comparator takes them elsewhere, or they are tapped
   further west (the pads at x 4925-6196, and the vertical poly bus they cross).
2. `rdp2`'s routing zone (y 9080-9560): joins the row counter to the `uc` lines, closing
   `rc_eq_r4/r6/r7` against `rc`.
3. Where the match lines go: `sl_eq_r5` (north), `hsw_eq_r3`, `rc_eq_r7` (west),
   `rc_eq_r6` and `h_eq_r0` (strobe channel gate column), `h_eq_r1` (bottom-centre).
4. The rest of the step-logic clusters; the 4-bit left counter's outputs; `e4`.

## 2026-11-16 10:48  the row address selector; `rst_a` is a bus line

Questions from the user: is the scan line counter put out directly as RA0-4; how do the
R5 and R9 compares work; what makes VSYNC width 0 special. And two sets of questions on
jsbeeb issue 1866 (write strobe and E, R8 skew path, compare phase, shortest CLK pulse,
what `inh` does).

**Found**

- **The scan line counter does not go straight to the pins.** Its five lines are tapped
  at x 7120-7337 and feed a column of eleven pass transistors (`trace/ras.txt`,
  `notes/blocks/ras.md`): one gate line passes `sl` k to output k, the other passes `sl`
  k to output k+1, and output 0 has two more gated sources. A shift by one bit with a
  separate bit 0: the shape of interlace sync and video. 3,375 transistors, 2,025 nets,
  no errors.
- `rst_a` followed 3,700 px west from the strobe channel and drawn: a bottom-bus line
  with four branches, three still open (`notes/blocks/trunks.md`). Not made locally.
- RA0's and RA1's pad driver inputs followed from the pads to x 15300, y 4140-4800,
  where they meet metals from the west (not drawn; `notes/blocks/trunks.md`).

**Not found**

- The selector's outputs are not joined to the pads (gap: x 7860 to 11650 along
  y 4450-4800) nor to the central datapath's channel 1, towards which a nest of metals
  east of the column turns. If channel 1's lines are the selector's outputs, R9, R10 and
  R11 are compared with what goes to the pins, not with the counter. Open.
- R9's comparator: still not identified. Candidates are the central datapath's rows A
  (five latches) and B (5-bit comparator on the through tracks).
- R3's high nibble and the 4-bit counter `c4l`: nothing new.

**Method**

- A structure with no supply rail over it is worth a second look before assuming gates:
  this column is pass transistors only.
- The strip pattern was plain in the chip-2 stripped shot at 2.5x and unreadable in the
  clean shot at 4.4x (narrow diffusion fingers between two edge lines print black
  there). Try the other stripped shot before zooming further.

**Open, in the order I would take them**

1. The selector's five outputs to their ends, and the nest of metals at x 7530-7715 into
   channel 1; then the two gate lines and bit 0's extra sources (interlace logic).
2. Where `lc_step` is made; where `sl_eq_r5` goes.
3. `rst_a`'s three open ends.
4. As before: `rdp2`'s routing zone; the other match lines; the step-logic clusters;
   `c4l`'s outputs and R3's high nibble; `e4`.

**Later the same day.** All five selector outputs leave east as poly lines (y 4765, 4893,
5133, 5262, 5392) into a column at x 7860-8100 that is not traced. `ras_o3` also runs,
through the nest of metals east of the selector, onto a line of the central datapath's
channel 1; with the five channel lines drawn to `cdp2`'s, the extraction makes
`rax_o0` and `ras_o3` one net. So the central datapath's 5-bit comparator (rows B,
against row C's register) sees the selector's output on at least that bit. Lesson for
the method: a named net of one block turning out to be a named net of another is
reported by the extraction as "carries several names"; that message is the join being
confirmed, and the fix is one name (`tools/rename.py`, or `@alias` where the name comes
from a cell template).

## 2026-11-16 11:18  correction: `rax_o0` is not `ras_o3`

Yesterday's last commit joined `ras_o3`'s pad (7577,5262) to a metal that only passes it
(trap 16, R11). Corrected in the trace and in `notes/blocks/ras.md`. What stands:

- No selector output goes anywhere but into its own unit of a column of five identical
  units at x 7860-8100 (`rax`, not traced).
- Each unit has a second pad; the five lines from those pads are now all drawn and the
  extraction joins them to `cdp2`'s comparator tracks, bit 0 on slice s7 up to bit 4 on
  s3. That order is the one `cdp2`'s magnitude chain needs.

What made me look again: the result did not fit (output 3 on the slice that should be
bit 0), and the unit's second pad looked like an output. A result that breaks a regular
pattern is a reason to re-test the join that produced it before writing it up.

**Same day, later: the row address lines to the RA logic.** The five lines that feed the
central datapath's comparator (`rax_o0`-`rax_o4`) do not stop there: each goes on east of
the comparator, north 1,500 px, under a supply metal, east 2,000 px along the top of the
right-hand arrays and into a band of logic at x 13990-15500, y 4300-4520, out of which
the RA pad drivers' inputs come (`trace/rab.txt`, `notes/blocks/rab.md`). So the path of
a row address bit is: scan line counter, selector (`ras`), unit (`rax`), then both the
cursor-style comparator and, through one more band of logic (`ral`), the pin. Two blocks
on that path are untraced (`rax`, `ral`).

Mistakes of earlier blocks found on the way and corrected: `cdp2`'s line 6000 does not
end at x 10518. Method note: `tools/follow.py --gap 50` bridges real gaps (it joined a
pad at (7900,4372) to a rail 40 px away); keep the default 24 and look at every reported
corner near a rail.

**Same day: the units and the stage in front of the pads.** `rax`: the pull-down of each
unit drawn (five transistors); taken to be inverters (AMB-011), load not traced. `ral`:
the band in front of the RA pad drivers is five copies of one cell, and
`tools/findcell.py` finds the same cell fourteen times in the left array's untraced left
column, in front of the MA drivers. Ports read, cell not traced; it looks like the
register rows' static latch on a strobe line (`notes/blocks/ral.md`). `bd2`: looked for
where `wr_data_e_n` goes (the write-strobe question of jsbeeb issue 1866): it leaves on a
strap between two poly pads, destination not read.

**Open, in the order I would take them**

1. The `ral` cell (twenty copies: RA and MA outputs), then its strobe and force lines to
   their sources.
2. `bd2`'s gate group east of the rail: `wr_data_e_n`'s destination.
3. `rax`: the load and the east half of the unit.
4. The selector's two gate lines and bit 0's extra sources (interlace logic).
5. As before: `lc_step`; `sl_eq_r5`; `rst_a`'s three ends; `rdp2`'s routing zone; R3's
   high nibble and `c4l`; `e4`.

## 2026-11-16 13:15  R8, R9, R10, R11 identified by their write strobes

The user doubted that the 7-bit row with the comparator is R10. Settled by tracing
instead of by elimination: the four strobe tracks T3-T6 followed 11,000-14,000 px each
to the central datapath (`trace/wrs.txt`, `notes/blocks/wrs.md`). The extraction joins
`wr_r8` to `cdp1` row A (6 bits), `wr_r9` to `cdp1` row C (5), `wr_r11` to `cdp2` row A
(5), `wr_r10` to `cdp2` row C (7). 2,021 nets, 3,380 transistors, no errors.

So the 7-bit row is R10 (five raster bits and two cursor mode bits), and **R9's
comparator is found**: `cdp1`'s row B, traced weeks ago without a name. One of its five
bits does not take the register bit but the output of the island `tc1`, switched by
`ras_shift`: the place where interlace changes the R9 compare. Its compare value comes from
the RA pad drivers' input lines (followed, not drawn), not from the lines R10 uses.

**Method**

- An identification "by elimination" is a guess. Where a register row's strobe can be
  followed to a decoder line, do that first: here it took four follower runs.
- `tools/follow.py` does not report diagonals (tracing guide, tools).

**Open, in the order I would take them**

1. R9's five compare-value lines to their sources; `ras_shift`, `tc1_g`, `ras_o0_alt1`.
2. The `ral` cell (twenty copies) and its strobe.
3. `bd2`: `wr_data_e_n`'s destination.
4. The selector's gate lines; `rax`'s load; then as before.

**Same day: what R9 is compared with.** The five compare-value lines of R9's comparator
drawn end to end (`trace/r9c.txt`): they are the outputs of five units near the right
edge, below the RA4 pad driver, whose gates are the pad drivers' input lines. The
extraction joins each to one comparator input (bit 0 at slice 5 ... bit 4 at slice 1)
and, for RA0 and RA1, the unit's gate to the pad cell's own input net. So R9 is compared
with the row address at the pins, one stage later than R10. 2,024 nets, 3,385
transistors, no errors; three new open joins (RA2-RA4's lines to the pad cells).

Method: the same five-line bundle had been taken for "data bus interface" in the floor
plan because it ends beside the data pads' column. A coarse floor-plan label that
nobody traced is not evidence of anything.

**Open, in the order I would take them**

1. `ras_shift`, `tc1_g`, `ras_o0_alt1`: the three inputs that switch bit 0 of the R9 compare.
2. The `ral` cell (twenty copies) and its strobe: it sits between R10's and R9's view of
   the row address.
3. `bd2`: `wr_data_e_n`'s destination. Then the selector's gate lines, the loads of `rax`
   and of the R9 units, RA2-RA4's lines.

**Same day: the selector's controls are the island's outputs.** The five polys that leave
the nine-gate island `tc1` southwards are the selector's two gate lines, the gates of bit
0's two extra pass transistors and one of bit 0's alternative sources (`trace/ras.txt`,
last section; five joins in the extraction, 2,019 nets). The island's letters got the
selector's names. Result: `ras_straight` = NOT `ras_shift`; in shift mode R9's bit 0
selects which of two signals is put on row address bit 0 (`ras_o0_sel1` = shift AND bit,
`ras_o0_sel2` = shift AND NOT bit), and the R9 comparator's bit 0 is switched to the
inverse of the same signal. `notes/blocks/ras.md`.

Mistake found on the way: `ras_o0_sel1`'s metal had been drawn along a bus line the
follower jumped to (24 px gap). Tracing guide and R11 extended.

**Open, in the order I would take them**

1. The driver of `ras_shift`, and `ras_o0_alt1`, `ras_o0_alt2`, `tc1_g` to their sources:
   the interlace mode and the field signal.
2. The `ral` cell (twenty copies) and its strobe; the loads of `rax` and of the R9 units
   (they fix the polarity of the bit-0 compare).
3. `bd2`: `wr_data_e_n`'s destination.

**Same day: the mode line is the AND of two bits of R8.** `trace/shm.txt`: a NAND and an
inverter in the slice-0 position below R8's row; their inputs are the outputs of R8's
bits in columns c6 and c7, which reach the island's metals ns5 and ns6 along two of five
lines above the row (two poly cross-unders each). 2,019 nets, 3,390 transistors. The
chain is now extracted end to end: R8's two bits, the mode line, the selector's shift,
the choice of bit 0's source by R9's bit 0, and the switch of the R9 comparator's bit 0.

**Open, in the order I would take them**

1. `ras_o0_alt1`, `ras_o0_alt2`, `tc1_g`: the two signals that can become row address
   bit 0 (the field), followed only to pads at (7078,5303)'s metal, (6922,4787) and
   (6985,4958).
2. Where `ra_eq_r9` (R9's match) goes: leaves west along y 4459.
3. The `ral` cell and its strobe; the loads of `rax` and of the R9 units.
4. `bd2`: `wr_data_e_n`'s destination.

## 2026-11-16 16:04  correction: `tc1_i` is not `ras_o0_alt1`; two inverters west of the selector

Yesterday's "five joins" between the island and the selector were four. The fifth
(`tc1_i` = `ras_o0_alt1`) was a `?` poly of my own drawing, reported as extracted (trap
17, re-read item R12). Corrected in the trace, the notes and the glossary: the island's
input i comes from an inverter (`trace/fld.txt`), as does its input g:
`tc1_g` = NOT `fld_a_in`, `tc1_i` = NOT `fld_b_in`. 2,022 nets, 3,394 transistors.

So the statement "in shift mode the comparator's bit 0 is fed from the same signal that
becomes row address bit 0" is **not established**: the selector's two sources and the
comparator's two inputs are four nets, all of which lead into two untraced gate groups
west of the selector (`notes/blocks/fld.md`).

**Open, in the order I would take them**

1. `fld`: the upper group's west part and the lower gate group (field logic).
2. Where `ra_eq_r9` (R9's match) goes.
3. The `ral` cell and its strobe; the loads of `rax` and of the R9 units.
4. `bd2`: `wr_data_e_n`'s destination. R12.

**Same day: R9's match followed to the step logic.** `ra_eq_r9` runs 9,000 px west and
north-west (three poly cross-unders, the top line of the bus above the selector, up
x 5974, along y 2640) and comes down x 4192 into the middle cluster of the row counter's
step logic, ending 12 px from the metal of `ra_eq_r9`, the input of the term
`rcs_in1` of the step. Whether it is on that net is not decided (AMB-013): another line of
the same bundle ends on that contact. Not drawn (`notes/blocks/r9m.md`).

Also: `tools/unsure.py` (R12) finds 57 nets joined only through `?` items, among them
the four nets of the write-strobe latch in `bd2`.

## 2026-11-16 16:32  row address bit 0 in interlace sync and video comes from the row counter

`trace/fld.txt`, `notes/blocks/fld.md`. 2,026 nets, 3,408 transistors, no errors.

- The lower gate group west of the selector is **two copies of the comparator's XOR
  cell** (`tools/findcell.py`, scores 0.88-0.91); instanced, ports checked on overlays.
- Their A inputs traced end to end, 4,000-10,000 px each, through the central datapath's
  channel 2: `ras_o0_alt1` = `rc0_n` XOR `fld_y_b`, where `rc0_n` is the inverter I2 of
  the west logic and its input is **the character row counter's bit 0**; and the
  comparator's bit-0 input `tc1_i` = NOT(`rc0_q_buf_n` XOR `tc1_g`).
- Channel 2 has a knot at x 7860-7960 where every line steps down one position. Taking
  each y for one line gave the wrong sources at first; caught by looking at an apparent
  gap in one line (R10 extended).

Open ends on this path: `rc0_q_buf` (R8: the metal x 12285 through the counter rows; its
top piece ends at the bottom edge of `rc0`'s row), `fld_y_b`, `fld_a_in`, `ras_o0_alt2`.

**Open, in the order I would take them**

1. `fld_y_b`, `fld_a_in`, `ras_o0_alt2` to their sources; R8 in row r10.
2. R9's match (`r9m`): draw it, settle AMB-013 through the bundle's first line.
3. The `ral` cell and its strobe; loads of `rax` and of the R9 units; `bd2` (R12).

**Same day, later.** A third gate below R8's row: `tc1_x1` = NOT `ras_o0_sel1`
(`trace/shm.txt`), a line the island's notes had as "only passes through". It goes on
into the west part of `fld`'s upper group, which is therefore the next piece: it sits
between `tc1_x1` and the still unsourced `fld_a_in`, `fld_y_b`, `ras_o0_alt2`. I did not
join `tc1_x1` to `fld_a_in` although the first view suggested it: they are two lines.

## 2026-11-16 17:02  the bit-0 sources followed to a gate group west of the island

`trace/fld.txt`. 2,030 nets, 3,413 transistors, no errors.

- `fld_a_in` and `fld_y_b` drawn end to end (1,500 and 2,300 px, two poly cross-unders
  of the six-line bus each) to one gate group at x 6380-6700, y 3880-4220: a series pair
  pulls `fld_a_in` low, a single gate pulls `fld_y_b` low (loads untraced, AMB-014).
- The three inputs of that group (`rst_ck`, `tcw_b`, `tcw_c`) come on thin metals from the
  next rows north. The region west of the island is one untraced block (`tcw` in the
  queue); it is where the field flip-flop has to be, and it should be traced as a block.

Method: before joining the line along y 4937/4915 I looked at its unclear 80 px at 4.4x
(trap 17); it is one line with a jog under a rail.

**Open, in the order I would take them**

1. `tcw` as a block.
2. R8 in row r10 (`rc0_q_buf`); `ras_o0_alt2`.
3. R9's match (`r9m`, AMB-013); the `ral` cell; `bd2` (R12).

## 2026-11-16 17:31  first gate of the column west of the island

`trace/tcw.txt`, `notes/blocks/tcw.md`. 2,033 nets, 3,417 transistors, no errors.

- `tools/findcell.py` with six known cells: nothing in the column but weak matches of
  `fld`'s inverter. It is hand work.
- The row above the bit-0 source gates is an AND-OR-invert:
  `tcw_o3820` = NOT(`tcw_x3855` OR (`rst_ck` AND `tcw_c`)). `rst_ck` and `tcw_c` are shared
  with the group below, so the same two signals gate both the bit-0 source lines and
  this gate; neither is driven in the part traced.
- The class map with `--open` is not usable east of the rail at y 3940-4200 as it stands
  (uncalibrated there); the loads of the bit-0 source gates stay untraced.

**Open, in the order I would take them**

1. `tcw`: calibrate the class map, then the column in tiles from y 3690 up.
2. R8 (`rc0_q_buf`), `ras_o0_alt2`; `r9m` (AMB-013); the `ral` cell; `bd2` (R12).

## 2026-11-16 17:40  the gate column as text; its middle stretch drawn

- `tools/railprof.py` prints what lies under a rail from the clean shot's protected
  colours. For the ground rail of `tcw` it lists seventeen gates in five stretches of
  diffusion in one call, and finds the six already traced within 6 px. Contacts it does
  not find (two blob detectors tried, neither reliable).
- With it, a track profile of the six bus metals and one 2.4x view, the stretch
  y 3230-3620 is drawn as three pull-down stacks with their gate polys, pads and bus
  metals (`trace/tcw.txt`): 2,043 nets, 3,422 transistors, no errors. Outputs and loads
  are not traced, and the bus metals are marked uncertain.

Method: text first (rail profile, track profile), then one view per stretch to place
pads and polys, then an overlay on the metal shot to check pad rings and rail contacts.
That is three images for five transistors, against six or more by views alone.

**Open, in the order I would take them**

1. `tcw`: outputs and loads of the middle stretch (the arms east and the pads there);
   then stretch A (six gates) and E; then the second column.
2. As before: R8, `ras_o0_alt2`, `r9m` (AMB-013), `ral`, `bd2` (R12).

## 2026-11-16 17:45  the east side of the column's middle stretch, with all five shots

The two shots not used there before (chip 1's metal shot and its fringed stripped shot)
gave three joins, all drawn as uncertain items (AMB-015): the two upper stacks are one
gate; the inverter below them has its load; its output goes back up a bus metal to the
middle gate of the first stack. Extracted: `tcw_o3550` = NOT `rst_c`; `tcw_o3326` low
through `tcw_m6362a`, `lc3_w9947`, or `tcw_o3550` AND `tcw_m6320`. 2,041 nets, 3,423
transistors. Not found: the top node's connection, the load of `tcw_o3326`, where it goes.

Method: the chip-2 stripped shot's legend (diffusion tan, field greener, poly orange) is
the opposite way round from the clean shot's open-area legend (diffusion green). A green
patch means field in one and diffusion in the other; name the shot whenever a colour is
used as evidence.

## 2026-11-16 17:54  the gate column's top stretch drawn; a wrong doubt and a wrong profile

`trace/tcw.txt`: 2,047 nets, 3,429 transistors, no errors. The top stretch (six gates in
three pairs) is drawn with its pads, polys and bus metals; the overlay sits on every pad
ring. The first column of `tcw` now has sixteen of its seventeen gates in the trace.

- The bus metal `lc3_w9947` gates four pull-downs of the column: a common enable.
- The top pair's output is the bus net that gates stretch B's big gate (AMB-016).
- What I held this stretch back for yesterday (two NANDs feeding each other) came from
  assuming a poly reached a node; the class map shows 30 px of field between. Not drawn.

Method: `tools/tla_tracks.py` along a thin metal that horizontal polys cross reports
the crossings and misses the metal (unbridged) or invents continuity (bridged). For a
bus, look at the metal shots; the profile is not evidence either way.

**Open, in the order I would take them**

1. East of the rail for the whole column (loads, output arms), now that every node on
   the rail is named: start with pair 3's middle node and stretch B's big gate.
2. The sources of `lc3_w9947`, `tcw_m6320`, `tcw_o3240`, `rst_c` (their far ends).
3. The second column; then the standing list (R8, `ras_o0_alt2`, `r9m`, `ral`, `bd2`).

**Same day, later.** The bus metals followed south: the common enable `lc3_w9947` comes up
from the vertical poly field under the six bus metals (pad (6275,4405)); `rst_c`'s
lower pad sends a poly to the rail at the height where the profile had reported a dull
poly, right beside `fld_a_in`'s node (AMB-014 extended: possibly a third pull-down). A
third metal on the x 6362 track gates the column's last pull-down. 2,050 nets, 3,430
transistors; all seventeen gates under the first column's ground rail are in the trace.

## 2026-11-16 18:04  Dates repaired; `notes/operation.md`

The user: "the journal dates are nonsense", and the notes are too dense to read; wanted a
summary of what is certain.

- **Dates.** From the entry on the chase of `e4` onward I had been advancing the date by
  a day with each piece of work; the real commits all lie on 2026-11-14 to 16. Repaired
  from `git blame`: every date that lay after its own line's commit date (126 lines in
  the notes, trace comments and one tool) is replaced by the commit date, and the journal
  headings now carry the commit's date and time. Rule added to `CLAUDE.md`.
- **`notes/operation.md`**: clocks, counters, registers, comparators and the row address
  path, each statement marked firm, marked or open. "Firm" is a test, not a feeling:
  `tools/unsure.py --equations` extracts the netlist with and without every uncertain
  item; 683 of 1,013 equations are unchanged. The page says plainly that no counter's
  reset and no comparator's effect is established yet.


## 2026-11-17 11:48  Collaborator PRs #1-#12 merged

A collaborator (dp111) opened twelve PRs, all on 6101f6e: three stacks, merged as their
five tips (#4, #11, #5, #6, #9), which bring in the other seven. Before merging: each tip
and the trial merge extracted (0 errors, 0 warnings, 0 names outside the glossary);
`tools/unsure.py` on main and on the merge differ only in three nets, each disclosed in
its block's notes (`ra4_drv_in`, `wr_r3`, and `hc2`, whose uncertain stretch is old);
all eleven block notes read; three claims checked in the photos by me (r9m's two hops,
which step one track in the chip-2 stripped shot; ucz's hop at x 14544; mal's copy m7).
The packages had independent reviews on the contributor's side, which caught two errors
before the PRs were opened (r9m's hops, bust's staircase at cdp1's west edge).

Result: 2,090 nets, 3,525 transistors (+95: the `ral` cell, 5 RA and 14 MA copies);
open joins 15 -> 1 (`ck_a_u`, plus `ra4_drv_in_u` aliased across a `?`).

What it establishes (details in `notes/operation.md`):
- **R9's match drives the row counter's step request**: `rcs_mu` = NOT R9's match, so
  term 1 of the step request = R9 match AND NOT `rcs_mv` (AMB-013 resolved).
- The data bus joined across the chip; the register fan-out per bit is the datasheet's
  layout without having assumed it. R8 = cdp1 row A, R9 = row C, bit order settled, so
  the `rename` package is unblocked.
- R3's 4-bit row is the low nibble; `amr` is believed to be the high nibble.
- `uc` = the row counter (R4, R6, R7's comparators); `hc0`-`hc5` and the R0/R1/R2/R4
  strobes joined.
- RA and MA outputs pass through one cell (`ral`), believed a latch (MA on `ck_out`);
  its inverter 1 is not traced (AMB-018). `rst_cnt` has no driver on its drawn net
  (AMB-017).

Coordinator follow-up in the same push: conflicts in `signals.md` and
`work-packages.md` resolved by hand (row additions on both sides); stale former names and
"on branch X" wording fixed; Re-read items R13 (straight-drawn hops), R14 (`ral` device
sizes, x19), R15 (other blocks' notes the new packages contradict); trap 10 extended;
AMB-017, AMB-018; floor plan: the coarse "logic above the counters" block removed, the
top-right logic rows trimmed above the `ral` band; `out/` rebuilt.

Next: the `rename` package (now unblocked), then the queue as before.

## 2026-11-17 13:01  Parallel work for remote collaborators; the master list covers the die

The user: claims must show at once, by commit and push, so that several remote
collaborators can work in parallel; the workflow must be where they see it first,
including an independent review; we keep the master list. Then: "do we have the entire
die mapped out into blocks for tracing", and a `/trace6845` command that does a package
end to end. Collaborators will be given write access.

- **Claims**: `tools/claim.py take` pulls main into the checkout (fast-forward only,
  user: "Ensure that the remote is always pulled before claiming a task"), refuses a
  prefix the master list does not name, a taken prefix or an overlapping region, and
  pushes `claims/PREFIX.md` straight to main with git plumbing (the working tree is not
  touched; a race loses at the push and sees the winner's claim). `list`, `release`,
  and `done` (after a merge: the claim becomes "merged, awaiting coordinator" and holds
  the tracer's proposals for the coordinator's files). Tested against a local bare copy.
- **Work**: one branch and worktree per package (`tools/newwork.sh`); `tools/ship.sh`
  pushes the current branch and refuses main unless `HD_COORD=1`; its lock now works in
  worktrees.
- **Gate**: `tools/mergecheck.py PREFIX` (branch contains main; only own files, the
  glossary, `operation.md` and named trace fixes changed; extraction 0/0; glossary and
  former names clean; a Review section ending "Round N: no findings."; new `?`-only joins
  written up). Run on main for `wrj`: passes all but the review wording, as expected.
- **`/trace6845`** (`.claude/skills/trace6845/SKILL.md`): pull, choose the first free
  queue row, claim, worktree, trace by the guide, review rounds with a fresh agent each
  round until one finds nothing (at most five, else stop without merging), merge through
  the gate, push to main, hand off.
- Documents: `notes/workflow.md` (new), the top of `CLAUDE.md`, `README.md` (new),
  `.github/pull_request_template.md` (for those without write access), the tracing
  guide's sections 1, 9 and 10, the master list's header.

**Coverage.** `tools/coverage.py` (new) draws the die: traced, untraced inside some
package's region, untraced in none. Before: 28 % of the die rectangle in none. The gaps:
the pad ring (39 of 40 pad squares are not drawn: only MA3's is; the RA0-RA4 drivers are
traced but not their pad squares or the metal to them), the D0-D7 pad cells (named in
`dbus`'s row without a region), a bus field with a gate group at 13200-17750 x
16900-18560, a gate group at 4780-7000 x 15000-17000, the test structures, and seams
between regions. New queue rows `dpad`, `busC`, `bl0`, `teststr`; `padring` given
regions; seams closed. After: 0.0 % in none. About 54 % of the die rectangle is traced
(within 100 px), which overstates it inside partly traced arrays.

## 2026-11-17 14:24  PRs #13 (rde) and #14 (amr) merged

Both from dp111, both on b8e2524, independent of each other; merged onto main without
conflicts. Checks on the merged tree: 2,112 nets, 3,582 transistors (+57: `amr`'s slice),
0 errors, 0 warnings; glossary and former names clean; `tools/unsure.py`: five new nets
joined only through `?` items, `db_b4`..`db_b0` (rde's `?M` neck, disclosed,
now AMB-019). Notes read in full; the slice equations checked by hand (x = NOT(NOR(c, q) +
c.q) = c XOR q). Photo spot checks: `amr` c3 overlaid on the clean shot at 1.5x (every
outline on a feature); rde's neck at (9630, 5545-5595) at 4x in two shots: no metal can be
seen across it, as the notes say.

- **R3's high nibble is traced** (`amr`): four latches on `wr_r3` from data bits 4-7,
  and a 4-bit equality comparator, `amr_eq_r3`, against four lines from the west. Those
  lines are **inputs**; `bust` and the first survey had called them outputs (corrected
  in `bust.md` and the glossary; trap 20, re-read R18). Where `amr_eq_r3` goes and what
  drives the four lines: not found.
- **R10 and R11** take their data from the bus (`rde`): `cdp2` row A = R11 (bits 0-4),
  row C = R10 (bits 0-6), as the datasheet. Bits 0-4 marked (AMB-019).
- Method notes from both became traps 18-19 and re-read items R16-R17.

The PRs predate the claim workflow, so there were no claims to release.

## 2026-11-17 14:30  /refresh6845

User: a skill to regenerate `out/`, update `notes/operation.md` and rename the default
named signals whose purpose is now clear. `.claude/skills/refresh6845/SKILL.md`
(coordinator only, on main): baseline; renames in batches, each proved by
`tools/names.py compare` (transistors and connections identical, only names changed)
and the glossary checks, committed per batch; `operation.md` against
`tools/unsure.py --equations`; `tools/build.py`; journal. `tools/names.py` (new):
`candidates` lists placeholders and old `@alias` names beside a functional name, split
into firm (rename) and through `?` items (do not, trap 17), plus glossary hints;
`snapshot` / `compare`. On today's tree it lists, among others, `rc0`..`rc6` ->
`rc0`..`rc6`, `sl_eq_r5` -> `sl_eq_r5`, `h_eq_r0` -> `h_eq_r0`, and keeps rde's
data bits 0-4 apart (AMB-019). Not run yet.

## 2026-11-17 14:43  Refresh

The first run of `/refresh6845`. Every rename batch was proved by `tools/names.py
compare` against the snapshot taken first: 2,112 nets and 3,582 transistors before and
after, every transistor and connection identical, only names changed (86 nets).

- **Batch 1**: the upper array's counter lines `uc_b0`..`uc_b6` -> `rc0`..`rc6` (they were
  aliases); `uc_eq_r4/6/7` -> `rc_eq_r4/6/7`; `cdp1_l4719` -> `sl_eq_r5`; `rdp3_n2s1` ->
  `h_eq_r0`, `rdp3_n0` -> `h_eq_r0half`; R9's match `cdp1_b_eq` and its far end
  `rcs_bq3335` -> `ra_eq_r9`.
- **Batch 2**: the data bus is one name per bit, `db_b0`..`db_b7` (it had been `ubus_b#`,
  `rbus_b#`, `cdp1_*_bl`, `r3_b#_d`, `amr_oa_c#` and two link names: see Former names); R8 and R9's bits
  (`cdp1` rows A and C) are `r8_b#_a/_n2/_q/_m#` and `r9_b#_*`. The cell `cdp1_reg` now
  takes the whole stem as its tag, and no longer labels its bit line (the bus names it).
- Wording repaired where the renames made notes circular (ucz's route table, r9m's
  correction, bust's tables: a note at its top explains the old two-sided tables).
- **Not renamed, on purpose**: R10 and R11 (`cdp2` rows C, A), whose bits 0-4 rest on
  AMB-019 (their `cdp2_*_bus` names stay aliases of `db_b#`); R9's comparator cells
  (`cdp1_b#_*`); aliases that are a cell's own name for a pin (`ar#_q`, `*_tab`,
  `cdp1_b#_b`); `ra4_drv_in_u` (old name; joined only through `?`).
- `operation.md`: `ras_shift` = R8 bit 0 AND bit 1 (the bits' identity is now firm, the
  gate still marked); R9's bit 0 is what selects RA output 0's source in shift mode
  (firm); names current. 708 of 1,049 equations firm, as before.
- `out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary. Coverage: about
  54 % traced, 99.3 % of the die rectangle in some package, 0.0 % in neither.

Branches in flight that use an old name fail `tools/mergecheck.py` until they run
`tools/rename.py OLD NEW` after merging main (the former-names table has every pair).

## 2026-11-17 16:17  The review step made proportionate; review cost tracked

User: the review loop is a new requirement of `/trace6845`, "but maybe it's too slow and
expensive". Changed: round 1 is a full review (as before, with a budget of about 40 images and
text tools first); rounds 2 and 3 are fix checks, which a fresh agent does from the diff since
the previous round and the junctions it touches (about 15 images); at most three rounds, not
five; a package with confirmed errors after round 3 is not merged. `tools/costs.py` now marks
review agents by their brief and records review cost per package; the dashboard shows it.

Measured so far: no review agent has run on this machine. A first count that found five
(02) was wrong: it took tracing agents' "check ... against the photo" for review wording.
The reviews in the 2026-11-17 merges ran on dp111's machine and have no cost report. A
tracing agent run costs about $18 API-equivalent here, which is the only guide to what a full
review round may cost until `/trace6845` runs produce numbers.

## 2026-11-17 16:27  Claims no longer wait for the coordinator

A collaborator's agent pointed out that each `/trace6845` loop finishes only part of a package
and then left the package's name locked ("merged, awaiting coordinator") until this session
released it. Changed: `tools/claim.py done` writes the tracer's proposals to `handoffs/` on main
and, in the same commit, keeps the claim (`--continue`, for the next round of a loop) or releases
it. `take` of a package you already hold is a no-op; `tools/newwork.sh` reuses the worktree and
branch; `/trace6845` resumes a held claim first. The coordinator works through `handoffs/`
(`tools/claim.py handoffs`) and removes each file once applied; claims are the tracers' own.
The dashboard lists the handoffs waiting. Tested end to end in a scratch clone with its own
remote (take, take again, done --continue, done, someone else's prefix refused, two handoffs
in one second kept apart).

## 2026-11-17 20:35  Refresh

The second run of `/refresh6845`. Since the first (14:43): three collaborators merged through
the gate with the new claim and handoff flow: dp111 (`dpad`, the D0-D7 pad cells; `areg`;
`tla`; `amr`), Tom Seddon (`dbus`, twice) and Matt Godbolt (`tc1`, five merges in a loop, the
claim kept between them). Twelve handoffs wait in `handoffs/`.

- **Renames: none.** The candidates are deliberate aliases (`ar#_q`, `*_tab`, the data pins'
  `d0_in`/`d1_in`/`d6_in`, `cdp2_c_s#_bus` while R10/R11 stay unrenamed under AMB-019) or
  rest on uncertain geometry. One labelling to fix with the dpad/dbus handoffs: `d2_in_u` ..
  `d6_in_u` sit on the pad side, aliased to the pins, so they mark no open join; the open
  join is on the buffer side (`dbus`'s `d2_in` .. `d5_in`, `d7_in`: `d2_a = NOT d2_in`).
- **`operation.md`**: the collaborators had added their rows (data pins as outputs, the input
  latches, the latch cell's 70-wide pass transistor, the step logic's selector). Checked
  against the equations; one mark corrected: the input latches follow the pin itself only
  for D0 and D1, D2/D3's buffers take `d2_in`/`d3_in` whose join to the pin is not drawn.
  Header and counts current.
- **`out/`** rebuilt: 2,168 nets, 3,845 transistors, 0 errors, 0 warnings, 0 names outside the
  glossary, 772 of 1,117 equations firm. The coarse floor-plan blocks "D0-D7 pad cells" and
  "data bus interface column" removed: `dpad` and `dbus` cover them. Coverage: 60.0 % of the
  die rectangle traced (54.4 % at the first refresh), 99.3 % in some package, 0.0 % in none.
- Three pushes were rejected because collaborators merged meanwhile; each time pulled,
  re-checked, rebuilt and pushed (the protection on main doing its job).
- Open PRs from dp111 opened before write access: #15 (`amr`'s comparator inputs are
  `c4l0`-`c4l3`; `amr_eq_r3` drawn to `tla`), #16 (`ral`'s inverter 1: the RA/MA output
  cell is a latch with a force line; AMB-017/018, R14), #17 (`dbus`: all eight input latches,
  D6/D7 buffers, `dlat_en`'s driver). **#17 overlaps Tom Seddon's active `dbus` claim.**

## 2026-11-17 13:33 -0600  Process changes from a tracer's suggestions: batched reviews, the round rule, ports, shared tools

User: apply the suggestions of the `tc1` tracing session (eight runs, 2026-11-17; two of them
were already questions in its handoffs of `3c0efe1` and `48b43dd`). Done on a branch
(`process-suggestions`), not traced: no trace file changed.

- **Small pieces share a review.** One reviewer used about 250,000 tokens on a three-transistor
  NOR, most of it the fixed cost of reading the guide and calibrating. Two or three small
  cells of the same build may now be traced, each shipped as it is finished, and reviewed in
  one full round: at most three pieces and about a dozen transistors, one brief listing every
  piece's claims and suspicions (`notes/workflow.md` step 6, `/trace6845` steps 5 and 6).
- **Only findings that change a connection count against the three rounds.** `tc1`'s run 3
  was kept out of main by a third round of a rail's width, a diffusion's width and a comment.
  A geometry-only finding is fixed and recorded, and needs no further round if
  `tools/sameconn.py COMMIT` (new) ends `connections identical` for the package and for every
  file: it compares the nets' names, each transistor's three nets and the equations between
  a commit and the working tree, ignoring sizes and positions. (`tools/names.py compare` is
  the test for renames and fails when any transistor's size moves, so it could not serve.)
  Run on `tc1`'s history, the run-3 round-3 fixes (`92b9dcf` to `937a48b`) and run 6's width
  fix (`6b214a1` to `61e6cf2`) both read `connections identical`. A moved port is a changed
  connection that the extraction cannot see; the rule says so.
  The gate (`tools/mergecheck.py`, check 5) now reads the **last** `Round N:` line of the
  Review section: `Round N: no findings.`, or `Round N: no findings that change a connection.`
  with the words `connections identical` in the section. Before, "no findings" anywhere in the
  section passed, so an unfinished later cycle passed on an earlier one's clean round. Notes
  with no `Round N:` line pass as before. `--review-test FILE` runs that check alone.
  The gate now also **fails when the last `Round N:` line is not a clean one**
  (`STRICT_LAST_ROUND` in `tools/mergecheck.py`). This is stricter than before for every
  collaborator and was not among the suggestions; it was pushed switched off, and the user
  turned it on the same day ("yeah let's turn that on").
- **Ports are machine-readable**: `ports.d/PREFIX.txt`, one line per port (name, layer, place
  or range, direction, note), a tracer's own file (workflow step 3, guide sections 8-10, the
  gate, the pull request template; `tools/rename.py` and `tools/signals.py --docs` cover it).
  `tools/ports.py` lists the ports of different packages that meet within 40 px and whether
  names, layers and directions agree, names used by two packages at places that do not meet,
  and ports with no partner; `--near X,Y`, `--prefix P`. Seeded with `ports.d/tc1.txt`, 50
  lines transcribed from the tables in `notes/blocks/tc1.md`; with one file, nothing meets yet.
  Optional for blocks already traced, expected for new work.
- **Two traps** (guide, section 4): 21, bright green in the open is a large diffusion, which
  the class map paints as field; 22, a thin metal is dark for 35-80 px over a buried contact
  and that is not a contact. Both can have misled earlier blocks, so both are on the Re-read
  list: **R19** (areas called field from green or from the class map without `--open`: `tcw`
  first, then the rest of the top-centre and top-left logic) and **R20** (contacts on thin metals accepted from a dark stretch: `tcw`'s bus
  metals first). The layer tables did not need changing: they already give open diffusion as
  green and open field as khaki.
- **Shared measuring tools**, since six packages had each written their own: `tools/px.py`
  (colour profiles: rows, columns, points, any shots, composites), `tools/textmap.py` (text
  maps; `--acid` adds the chip-2 stripped shot), `tools/opendiff.py` (large open diffusions).
  Each prints the same as the tool it came from (`tc1_px.py`, `tc1_hex.py`, `tc1_green.py`) on
  the calls tried; the per-block tools stay, because notes cite them.
- **`/trace6845`**: the survey and a draft of the geometry are written to
  `cache/scratch/PREFIX/` before anything is drawn (it made resuming after a compaction a
  matter of reading two files); the point to compact or start afresh is right after a merge
  and handoff. The reviewer briefs carry the lines tracers had been adding by hand: `cd` into
  the worktree in every command, `--out cache/scratch/PREFIX/review-N/NAME.png` (a bare name
  lands in the tracer's folder), which N, do not read the Review section, no agents, no web.
- **`tools/costs.py` missed reviewers whose brief had been edited.** It matched two fixed
  phrases; the run-7 reviewer's brief began "You are reviewing one piece of a die trace" and
  two fix checks "You are checking one correction to a die trace", so three review agents
  counted as tracing (the review figure stood at $51.08 across run 7's review).
  It now goes by how the brief opens and by the description the agent was started with
  ("Review ...", "Fix check ..."). On this machine's transcripts, run back to back: review
  $57.55 before, $68.79 after, of $152.69. The committed cost reports are not regenerated
  here: the next `tools/costs.py` run will show the higher figure.
## 2026-11-17 20:46  Thirteen handoffs processed; PR #17 held

Handoffs taken in (all merged to main earlier today by their tracers): `dpad` (dp111, e3b6adf),
`areg` (dp111, 0d5e402), `tla` (dp111, 0cbaceb), `ral` (dp111, 8667009), `amr` (dp111, 8171755),
`dbus` runs 2 and 3 (Tom Seddon, c492bf6, c034e51), `tc1` runs 3-9 (Matt Godbolt, six handoffs,
3c0efe1 to 8650cb8). Extraction 2,169 nets, 3,849 transistors, 0 errors, 0 warnings; 773 of 1,119
equations firm; traced 60.0 % of the die, 0.0 % in no package.

- **Master list.** `dpad`, `areg`, `ral`, `mal`, `amr` done; `tla`, `dbus`, `tc1` partial (claims of
  `dbus` and `tc1` kept by their tracers). New package **`dlat`** (16450-16950 x 13900-15800, the
  input latches of data bits 4-7, proposed by `dbus` and `areg`), replacing the queue row `areg
  (continue)`. Notes for `tcw` (two poly rows from `tc1` at x 6750) and `tc2` (where `tc1`'s cell B
  output lands). Open join `tc1_x1_u` listed.
- **Re-read list** R21-R27 (after Matt Godbolt's R19, R20, which already cover `tc1`'s two lessons:
  bright green in the open, and a thin metal dark over a buried contact): `pads`' data pad readings
  (R21), pass-transistor widths on a widened land (R22), pull-downs on both sides of a rail (R23),
  gap artefacts not checked in the chip-2 shots (R24), the input inverters' L arm (R25), follower
  jumps at pads beside wide metal (R26), mixed medians (R27).
- **Ambiguities.** AMB-003 resolved (the data pad cell, `dpad`); AMB-004 changed (the L arm is a second
  pull-down in the data bus column); AMB-005 extended; AMB-017 reading B struck; AMB-018 resolved (the
  `ral` cell is a latch with a force line, FIRM in all 19 copies). New: AMB-020 (`tc1_x1`'s three
  joins), AMB-021 (D6's line and the `d0_out_n` inverter, assumed no contact), AMB-022 (`rcs_b1`),
  AMB-023 (`amr` c0's box, assumed buried).
- **Tracing guide.** Trap 2 extended (check a gap artefact in both chip-2 shots); traps 23 (the L arm) and
  24 (medians, widened lands, rails) new, after Matt's traps 21 and 22.
- **Other blocks' notes.** `rdp3` (T1 70/28), `dbl` (the unit drives the data line; the poly U is
  `dl1_q_n`), `bd2` (the metal at (16772,15800) is `dbus_le`), `bust` (`amr`'s lines are inputs),
  `mal` (the latch is traced; 98 transistors), `pads` (data pad section superseded by `dpad`), `dpad`
  (D6's line drawn by `dbus`), `tcw`, `fld`, `shm` (notes from `tc1`); glossary rows `db_b#`, `tc1_x1`,
  `d#_in_u`, `dbus_le`; `operation.md`'s RA and MA rows (the latch is firm). `trace/dpad.txt`: the labels
  `d2_in_u`..`d6_in_u` and their aliases dropped (Tom's run 4, which landed during this work, draws
  D2-D5's lines; D6's was drawn in run 3); `trace/mal.txt` header.
- **Not applied.** `notes/blocks/dbus.md`'s "depletion load on P_x / P_y" (from `dpad`): left to Tom,
  whose claim is active and whose run 3 already names P_x `d_hiz`. `bust`'s two `?P` rows (made firm
  only by tracing, noted in the `amr` row). Dropping `amr_eq_r3`'s redundant alias from `tla` (done in the refresh below): `tla`'s
  region is inside dp111's `tl1` claim, so it waits for the next refresh.
- **PR #17** (dp111's bits 4-7 latches) is kept open on purpose (user): an independent trace of what
  `dlat` covers, to compare when that package lands. Checked against main today: 222 of main's 236
  transistors in x 16300-17760 matched within 20 px, 81 nets mapped with 0 inconsistencies; #17 has 48
  transistors main has not (bits 4-7) and predates the `rdp3_lat` width fix.
- Two runs merged over the coordinator's earlier Opus session (`amr`, `ral`: mergecheck 8b) with the
  contributor's approval; the tracing and reviews were Fable 5.2.
- Matt's questions in the `tc1` handoffs (the colour trap, the review limit) were answered by his
  process change of 13:33 -0600 above; the `shm` `?B` re-look is in AMB-020 and `shm.md`; the west
  boundary at x 6750 is `tcw`'s (its row).
- `/refresh6845` step 0 now points at `tools/claim.py handoffs`.

## 2026-11-17 20:53  Handoff `dbus` run 4 (Tom Seddon, 9302a30); claim released

Arrived while the thirteen above were being pushed. Extraction 2,165 nets, 3,854 transistors, 0
errors, 0 warnings; 777 of 1,124 equations firm.

- **Master list.** `dbus` partial, 127 transistors, claim released by its tracer; the queue row
  `dbus (continue)` now lists only the wiring left (`d2_out_n`..`d7_out_n`, the drivers of
  `rd_b0` and `d1_out_n`, `d7_in`, the capacitor taps, `d_hiz`'s driver, AMB-021). `r9c`: its
  units' loads are traced (in `trace/dbus.txt`, cell `dbus_r9l`).
- **AMB-012** resolved for the loads and the rails (the east rail is VCC): `ra#_cmp` = NOT `ra#_drv_in`.
  Left: `r9c`'s `?B` ties at the units' west ends. Notes of `r9c`, its floor-plan line, the glossary
  row `ra#_cmp` updated.
- **Re-read.** R22 widened to pull-downs drawn from the land under a rail (`dbus_in`'s G1, G4: 60 ->
  94; `inrow`, `dbus_in`'s G2/G3, first-session blocks). New R28 (ports drawn to a region's edge
  without looking at the edge; `dbus`'s `d4_d`..`d7_d`, `dbus_le`, `d7_c` at x 16950, for `dlat`)
  with trap 25. Guide section 2: tools must load the aligned arrays, not `cache/acid.npy`.
- `dpad.md`: D2-D6's node contacts and D1's `d1_out_n` recorded. The `d#_in_u` aliases had already
  gone in the entry above.
- **PR #17** stays open: Tom's run 4 confirms the bits 4-7 latches are not in `dbus`'s region, so
  the comparison waits for `dlat`.

## 2026-11-17 22:45  Eight handoffs processed; Refresh

**Handoffs** (e125938, da0d0fd): `dbus` runs 5-6 (Tom Seddon; claim released), `tc1` runs 10-11
(Matt Godbolt; **done**, claim released), `tcw` run 2 (Matt Godbolt), `tl1` three runs (dp111;
claim kept).

- Master list: `dbus` down to AMB-021 and a look along `d_hiz` inside its region; what leaves it
  went to `busC` (`d6_out_n`, `d7_out_n`, `d7_in`, `d7_c`, `d_hiz`'s driver) and `bd2` (rest) (the
  drivers of `d1_out_n`..`d5_out_n` and `rd_b0`, a second staircase of pads). `tc1` done
  (54 transistors, 41 nets). `tcw`'s south end complete; its region is now x 6380-6760. `tl1`: the
  west column is two latches in series in front of `rcs_e4`'s NOR (marked).
- **AMB-020** grew: `tcw` drives the row `tc1_x1_u`, and with `tc1`'s alias the extraction gives
  `tc1_x1` = NOR(`ras_o0_sel1`, `tcw_o3820`) (DEPENDS): two inverters wired onto one line. Either
  the design or a wrong join (J2, J3); the pads (6962,4268) and (6968,3905) are first to re-read.
- AMB-014 (loads found by `tcw`), AMB-015 (a note); new AMB-024 (the wide NOR across R1's edge),
  AMB-025 (`tl1_w4678`'s source), AMB-026 (`tl1`'s load-plate ties). Re-read R29 (`tla`: track
  tool's false breaks, abutting VCC boxes, gate polys past the rail) and R30 (a "load" that
  reaches the VSS box is a pull-down; a thin metal's edge taken for a poly edge).
- Notes: `fld` (loads in `tcw`), `tc1` (the pointer to `tcw`'s driver), `dpad` (D2-D7 output
  lines), `tla` (thin W's "end" a follower stop; two VCC boxes to correct). Floor plan: the
  coarse top-centre block trimmed to its lower half (`tc2`).
- Not taken up: Matt's suggestions for the shared tools (`sameconn.py` telling "input renamed"
  from "logic changed"; asking that a gate's inputs be followed before it is merged). For the
  user. `build.py --help` was already fixed by Matt (f98bb29), and `build.py` now needs
  `HD_COORD=1`.
- **Tom claimed `dlat`** (22:3x): the independent trace of bits 4-7 that PR #17 (held) will be
  compared with.

**Refresh.** Renames (`names.py compare`: only names changed): the counter's lines on firm
geometry, `cdp1_l4544` -> `c4l0`, `cdp1_l4588` -> `c4l1`, `amr_ob_c1` -> `c4l1`; `tla_w3461` ->
`amr_eq_r3` (the alias in `trace/amrw.txt` dropped). Left on purpose: `c4l2`, `c4l3` (joined only
through `bust`'s two `?P` rows), and the deliberate aliases (`ar#_q`, `*_tab`, `d#_in`,
`cdp2_c_s#_bus` under AMB-019). Branches using the old names need `tools/rename.py` after merging
main. `operation.md`: the tracers had already added their rows (`tl1`'s latches, `tcw`'s field
latch); header and count updated. Extraction 2,191 nets, 3,890 transistors, 0 errors, 0 warnings;
779 of 1,136 equations firm. Coverage: traced 60.3 %, in a package 99.3 %, in neither 0.0 %.

## 2026-11-18 11:26  32 handoffs processed (overnight); Refresh

Merged overnight by their tracers: `dbus` run 7 (Matt Godbolt), `dlat` (Tom Seddon, done), `tc2`
(dp111, four runs, done), `tcw` run 3 (Matt), `tl1` (dp111, fourth run, released), `tl2` (Matt run 1,
Tom runs 2-3), `tl3` and `tl4` (Matt, claims kept), `tl5` and `tl6` (dp111, done), and five small
packages by dp111 on Opus (below). Extraction 2,347 nets, 4,156 transistors, 0 errors, 0 warnings;
822 of 1,222 equations firm; traced 62.2 %, in a package 99.3 %, in neither 0.0 %.

- **Opus work.** dp111's Fable allowance ran out (about a week). `bc2` (22 transistors), `bc3` (2),
  `lc2` (22), `lc3` (4) and `tr1` (6) were traced and reviewed on claude-opus and merged although the
  gate's model check (8b) failed; the handoffs said so. The user (2026-11-18): **keep them on main,
  have each reviewed on Fable (R31), and no more Opus merges** (dp111 to pause until Fable is back;
  a message drafted for the user). `bc4` is a survey on its branch only.
- **Master list.** `dbus` done (the `dbus (continue)` row dropped; AMB-021 kept by three readers);
  `dlat` done, so **PR #17 can now be compared** with it; `tc2` done as far as the photos allow;
  `tl1`-`tl6`, `lc1`-`lc3`, `bc2`-`bc4`, `tr1`/`tr2` now give each part's status; the `tcw` row's name
  and region repaired (my edit of 2026-11-17 had overwritten the name). `lc1` is claimed by Matt for
  scarybeasts (no write access yet). New in the `tl` row: the wide metal band y 2180-2500 north of the
  strips is drawn by no block.
- **Re-read** R31 (the Opus pieces, a Fable review), R32 (`tl2`'s five traps in the clusters: rows run
  onto a pad across a gap, one poly drawn across a rail/thin-metal gap, load ties by analogy, load
  gate polys stopped at the tie, NORs short of inputs), R33 (`railprof.py` under rails), R34
  (mirrored `findcell` copies may be re-drawn layouts), R35 (`tl1`'s cells omit the thin metal
  through each unit; their master geometry), R36 (rails drawn to a round coordinate), R37 (every
  `@alias`: it joins nothing). R20 and R26 extended.
- **Ambiguities.** AMB-009 corrected (the pass transistor's gate is `tl3_w3982`, not `clk_tl`);
  AMB-014, 015, 020, 021, 026 updated; new AMB-027 (`tc2`'s latch joins), 028 (`tc1_ns3` over `rax`;
  `hsw_eq_r3`), 029 (`tl2`'s pair through one load tie), 030 (`tl3`'s gate to the lower unit's arm).
- **Other blocks' notes**: `dbus`, `dpad`, `areg`, `bd2`, `rdp3`, `rax`, `fld`, `r9m`, `tc2`, `tl1`, `tl5`,
  `bust`, `tla` (a corrections section from `tl1`-`tl4`); glossary rows `r3_hi_zero`, `tla_w#`, `tc2_o5175`;
  `ports.d/tl1.txt` (`tl1_w5936` is an input). Floor plan: `areg`'s untraced strip removed and
  `bd2`'s right-hand column trimmed (both now `dlat`), the coarse lower top-centre block removed
  (`tc2`). `tools/ports.py --near` no longer crashes on two ports at equal distance (from `tc2`).

**Refresh.** Renamed (`names.py compare`: only names changed): `areg_w6` -> `dl7_q_n`, `areg_w7` ->
`dl6_q_n` (the bit 7 and bit 6 latch outputs, proposed by `dlat`); the glossary row `areg_w#` dropped.
Left on purpose: `rcs_a2` and `rcs_x1` gather placeholders of `tl1` and `tl3` but are themselves
unidentified, and `tl3` is claimed; the deliberate aliases as before. `operation.md`: the tracers had
added their rows (`tl2`'s step-logic gates, `rcs_x1` as the clear of four latches, `tl4`, `tl5`,
`tc2`, `dlat`); header and count updated.

## 2026-11-18 23:58  15 handoffs and pull request #20 processed

Pulled 110 commits: `tl1` run 5, `tl2` runs 4-5, `tl3` runs 5-10, `tl4` runs 6-10 (Tom Seddon,
Matt Godbolt), `lc1` (scarybeasts, pull request #20, merged by Matt as d1f70ac), and Matt's dashboard
fixes. Full extraction before any change: 2,363 nets, 4,224 transistors, 0 errors, 0 warnings; one
open join (old name `ck_a_u`). Claims now: `tl3` (Tom, run 11), `lc2` (Matt, continuing dp111's latches).

- **Done.** `tl4`: the whole strip x 4250-4967 (47 transistors, all wiring and rails; claim released).
  `tl2` done as far as its strip goes. `lc1` partial (24 transistors, Fable only): `lc_step` = NOT
  `lc1_w7040`, the output of a latch whose lower half lies in `lc2`.
- **What changed in the step logic.** AMB-009 resolved the other way: `rcs_cond` =
  NOR(`rcs_cond_n`, `tl3_w3982`), and `rcs_cond_inv` is an inverter's output (AMB-031), not a latch
  node. `rcs_in1` = NOT `rcs_mv` (`tla`'s column ran through field, split by `tl3`); R9's match is an
  input of `rcs_mn3852` and reaches the step request through `tl3_e3550` and `rcs_e4` (marked,
  AMB-032). The wire `tl1` called w3594 = `rst_ck` (marked, AMB-033): `tl1`'s two latches and `tl3`'s latches B and C
  are master/slave pairs on `rst_ck`. Latch C's clear is `rcs_x1`.
- **Master list.** Rows `tl1`-`tl6`, `lc1`-`lc3` and `tla` updated. New rows `decode`, `clock` and
  `pads`: blocks traced early that had no row, so the dashboard and `coverage.py` could not show them
  (Matt's handoff). New queue row `tlb`: the wide metal band y 2180-2500 north of the top-left strips,
  carved out of `padring`. Six wires of `tl1`/`tl2` and the rails RA and RC end on it.
- **Re-read** R38 (ends taken from `tools/follow.py`), R39 (poly stubs ending under rails; undrawn
  units), R40 (`tla`'s units in the middle cluster's east column), R41 (thin metals across tie boxes:
  `tools/tl3_thin.py`, `?M` with aliases), R42 (gates at a rail's edge from the clean shot). R20, R30,
  R34, R35, R36 extended; R35(b)'s inverter gate done at the master.
- **Traps 26-31** in the tracing guide: a bright centre without the hole; thin metals over boxes;
  the rail/thin-metal gap; wires under rails; where the follower ends; half a cell at a package
  boundary.
- **Ambiguities.** AMB-009 resolved; AMB-013, 026 and 029 updated. New: AMB-031 (`rcs_cond_inv` through
  a load tie), AMB-032 and AMB-033 (the middle cluster's two thin metals), AMB-034 (`tl4`'s ring-like
  marks), AMB-035 (`tc2_o5175` to `tl3`'s gates through `r9m`'s stub).
- **Other blocks' notes.** Corrections appended to `tla`, `tl1`, `tl2`, `tl4`, `tl5`, `r9m` and `ur`.
  `ports.d/tl1.txt` gains the VSS arm at x 2817. Not edited, because they are under active claims:
  `tl3.md` (`tl4`'s corrections on `rcs_mv`'s direction, `ck_out`, the rows at x 4250) and `lc2.md`
  (`lc1`'s latch D lower unit and the joins `rst_c`, `clk_lc`). Both are listed in the master list
  rows for their claimants.
- **Floor plan.** The coarse top-left block is trimmed to strip 3 (`tl3`); the fragments of
  `tl1`, `tl2` and `tl4`-`tl6` cover the rest.
- **Dashboard.** Matt fixed `read_master()`: it dropped the first row after each blank line, so
  eight packages were missing. It also gained legend hover. That was a Sonnet session doing tooling,
  not tracing, so the Fable rule does not apply.
- **`tools/costs.py` (Matt, 1add61d; with the user's approval).** A main session's response now counts
  as coordination unless the same transcript made a tracing call (`tools/t.sh`, `tools/ship.sh`, or an
  Edit/Write of `trace/*.txt` or `notes/blocks/*.md`) between it and the commit it would join. This is
  so that a second session under one git name no longer lands on another package's gate (`lc2` failed
  8b on nine Sonnet responses from dashboard work). Reviewed: the change is right for that case. One
  gap: a session that writes trace files through Bash (a heredoc, `sed -i`, a Python script) without
  `t.sh` or `ship.sh` is not seen as tracing, so another model's responses could pass 8b. A package whose
  responses are all coordination still fails 8b ("models seen: none"). Reported to the user, not
  changed. `lc2`'s claim was released, paused; run 3's piece is on its branch.


## 2026-11-19 00:06  Refresh

- **Renamed** (`names.py compare`: only names changed): `tl4_w3808` -> `rcs_e3`, `tl5_w5717` ->
  `rcs_mv`, `tl5_w5890` -> `rcs_x1` (`tl4`'s firm joins, runs 7-9). Three tautologies that the rename
  left in the prose (a name set equal to itself) were reworded by hand.
- **Left on purpose.** `tl3`'s firm renames wait for Tom's active claim to end, because they would
  rewrite `trace/tl3.txt` under his branch: `tl3_e5240` -> `tl3_w5025`,
  `tl3_e4372` -> `tl3_w4546`,
  and the open join of latch C's data. The joins through `?M` stay as aliases (AMB-032, AMB-033), and so does
  `rcs_cond_lat` (AMB-031). Placeholder-to-placeholder aliases such as `tl4_w3070` -> `tl3_e4243` are
  not renamed. All of this is listed in the master list's `rename` row.
- **`operation.md`.** The tracers had kept their rows current (AMB-009's resolution, `rcs_in1` = NOT
  `rcs_mv`, the foot's joins, the wire `tl1` called w3594 = `rst_ck`, the top of `tl4`'s strip, `lc_step`). I updated
  the header (2,363 nets, 4,224 transistors), the firm count (832 of 1,246 equations) and the ranges
  (AMB-001 to AMB-035, R1-R42).
- **`out/` rebuilt**: 0 errors, 0 warnings, 0 names outside the glossary; one open join (old name `ck_a_u`).
  Coverage: 62.6% traced, 99.7% in a package, 0.0% in neither.

## 2026-11-19 00:12  End-of-frame lead group at the head of the queue

On the user's request, a new queue row `eof` goes first, so `/trace6845` without a prefix takes it. It
holds the follow tasks that block the end-of-frame sequence, in order: where R4's match
`rc_eq_r4` goes (east of x 13425 at y 9663, from track T6 of the counter channel); where R5's match
`sl_eq_r5` goes (west of x 8340); `rst_ck`'s source (eleven gate loads, among them the master/slave
latch pairs and the field latch path); the driver of `rcs_x1` (beyond `tl5`'s bus line x 5107).
`bd1`-`bd3` moves up to second. `ck_out`'s driver (in `tl3`'s strip) and `lc2`'s latch D data wait
for their claims.

## 2026-11-19 00:16  The left bus field second in the queue

On the user's request, `busL` (4780-7550 x 10400-15000) is split from the `busL`, `busB`, `busT` row
and placed second in the queue, after `eof`. It is wiring with few or no transistors expected; the point
is the joins between the left array and the central datapath, so that names can be carried across the
two halves of the die. The row asks for `ports.d/busL.txt` at both edges and points at trap 10 and
R1-R4 (poly under the tracks). The floor plan's label names the package.

## 2026-11-19 10:11  Nine handoffs processed (eof, tl3, lc2, costs.py)

Pulled: `eof` runs 1-2 (Tom Seddon), `tl3` run 11 (Tom), `lc2` runs 3-10 (Matt Godbolt), and a second
change to `tools/costs.py` (Matt, at the user's instruction). Full extraction before any change: 2,379
nets, 4,282 transistors, 0 errors, 0 warnings. No active claims.

- **End of frame (`eof`, the lead group's first two runs).** R4's match `rc_eq_r4` is drawn end to end
  and is the data of `bd1`'s latch gated by `rst_lat` and the input of `bd1`'s inverter A (firm join;
  AMB-036 on one contact). R5's match `sl_eq_r5` drives one inverter in `cdp1`'s slice-0 position
  (`sl_eq_r5_n` = NOT `sl_eq_r5`, firm), whose output runs west through the top-left strips into the band
  `tlb`, where its loads must be. **`rst_ck` is `rst_ck`** (firm): `trunks`' line S climbs on to the top
  left, so the inhibit/strobe of the input buffer row is what opens the vertical control's master/slave
  latch pairs and the field latch path. **`rcs_x1` = NOT `lc1_w7170`**, and **`rst` =
  NOR(`lpstb_b`, `res_b`)** (firm; believed the reset), whose buffered copies clear `tl4`'s and `tl5`'s
  latches and latch D.
- **`lc2` is done but for its edges** (80 transistors, Fable): latch D, the `lc_step` latch, is
  complete (data `lc1_w7780`); and the west gate cluster is **a two-stage ripple counter** (two toggle
  flip-flops), held clear with `rcs_x1`'s input, clocked from `lc3`. A 2-bit counter beside the scan
  line counter's step latch is a candidate for counting the first cycles of a line (believed only).
  R31 done for `lc2`.
- **`tl3` run 11**: the 4-bit counter's L3 line is `tl4`'s strong inverter (`c4l_l3`; the first counter
  L3 with a traced driver), its gab is `rst_c`; `r3_hi_zero` is not `sl_l3` (`trace/ur.txt`
  corrected).
- **Master list.** The `eof` row gives the lead group's state and next steps in order: `tlb` (moved up
  to third), `rst_a`'s source, the gate group at `rst_ck`'s tap (7540-7780, 7600-7820), `lc3` (the
  counter's clock), `bd1`'s latch, `lc1_w7170`'s driver. Rows `tl1`-`tl6` (`tl3` released), `lc1`-`lc3`,
  `ur`, `r9m`, `trunks` (continue) updated. Re-read R43 (polys that go on below a pad), R44 (`ur`'s
  through lines and rows between pads), R45 (copies' pads); R4, R26, R31 (done for `lc2`), R36, R41
  extended. Traps 32-36 (look all round every pad; two pads on a line; rows beyond a rail's edge; a
  load's plate away from its output; bright stretches that are diffusion), trap 30 extended.
- **Ambiguities.** AMB-033 updated (track A is `rst_ck`); new AMB-036 (`rdp3`'s contact on R4's path),
  AMB-037 (`rst_ck`'s staircase over other nets).
- **Other blocks' notes**: corrections appended to `bust`, `cdp1`, `tc2`, `r9m`, `tl1`, `tl2`, `tl4`, `tl5`,
  `tl6`, `rdp2`, `rdp3`, `bd1`, `hcj`, `ucz`, `mrach`, `lc1`, `lc3`, `trunks`, `tcw`, `fld`, `ur`, `tla`,
  `urch`; `tl3.md` now that its claim has ended (including `tl4`'s corrections of 2026-11-18).
  `ports.d/tl6.txt` (`rst_ck` in) and `ports.d/tc2.txt` (`sl_eq_r5_n` in). Not changed: comments in
  `trace/bust.txt` and `trace/tc2.txt` that the notes now correct.
- **Floor plan.** The coarse left-centre block is split into what `lc1` and `lc3` have not drawn
  (`lc2` is its fragment); the top-left strip 3 block is cut to the rows above y 2890.
- **`tools/costs.py`, second change** (Matt, e836694, at the user's instruction): a main session is
  credited with a package only for its own calls on that package (`tools/t.sh PACKAGE`, `ship.sh` of its
  files, Edit/Write of them). It fixes the cross-session case. The gap noted on 2026-11-18 remains: a
  session that edits trace files through Bash is not seen as working on the package.
- **From `tl3`'s handoff, on the merge step:** main moved under the gate six times in a row during the
  last handoff pass and refresh. Each move meant a re-merge and a fresh cost-report commit. Proposal:
  the coordinator pushes its series as one push where it can, or `mergecheck.py` says at once that main
  has moved. Taken: from this pass the handoff work goes in one push and the refresh in as few as its
  steps allow.

## 2026-11-19 10:22  Refresh

- **Renamed** (`names.py compare` after each batch: only names changed; 26 nets). No claims were
  open, so `tl3`'s and `lc2`'s placeholders could be taken too.
  - Batch 1: `tcw_a`, `lc2_w8172`, `tl3_e4152`, `tl4_w4501`, `tl5_w5631` -> `inh_ck`.
  - Batch 2, firm joins into names already in use:
    `lc1_w7140`, `tl1_w4025`, `tl3_w3506`, `tl3_w4200` -> `rcs_x1`;
    `tl3_w5112`, `tl3_e4808`, `rcs_g4240` -> `rcs_x1`; `tl3_e4915` -> `rcs_mv`;
    `tl3_w3765` -> `rcs_a2`; `lc1_w7343` -> `res_b`; `lc1_w7257` -> `lpstb_b`; `bd1_a`, `rdp3_n7s9`
    -> `rc_eq_r4`; `tl4_w5455`, `tl5_w5457` -> `c4l_l3`; `tcw_m6232`, `tl5_w4590` -> `c4l_gab`.
  - Batch 3, new names: `r9m_l1w`, `tl4_w2512`, `tl1_w2592` -> `sl_eq_r5_n`; `lc1_w7304` -> `rst`,
    `lc1_w7468` -> `rst_n`, `lc1_w7606`/`tl5_w3636`/`tl4_w4198` -> `rst_a`, `lc1_w7734` -> `rst_b`,
    `lc1_w7864` -> `rst_c`; the open join `tl3_e4635_u` -> `tl3_e4635`.
  - `rst` is named for what its traced equation does (NOR of the two pins, clearing latches). That it
    is the datasheet's reset is believed, and its glossary row says so.
  - The renames left about 45 tautologies in the prose ("X = X") across notes, journal, trace
    comments and floor-plan labels. They were reworded by script and by hand. Older journal entries
    were reworded where the former-names check required it.
- **Left on purpose**: the joins through `?M` (AMB-032, AMB-033), `rcs_cond_inv` (AMB-031), and
  placeholder-to-placeholder aliases (listed in the `rename` row).
- **`operation.md`**: header (2,379 nets, 4,282 transistors), 839 of 1,261 equations firm, ranges
  AMB-001 to AMB-037 and R1-R45. The `rst_ck`, `rcs_x1` and reset passages were reworded after the
  renames (`rcs_x1`'s input is `lc2`'s staircase line, which also clears `lc2`'s counter). The
  "Not established" bullet on the end-of-frame sequence now says what the lead group has traced
  towards it.
- **`out/` rebuilt**: 0 errors, 0 warnings, 0 names outside the glossary, one open join (old name `ck_a_u`).
  Coverage: 63.0% traced, 99.7% in a package, 0.0% in neither.
- **Pushed in two pushes** (handoffs, then the refresh), following `tl3`'s request to spare the
  tracers' gate runs.

## 2026-11-19 10:32  Floor plan of the top-left logic brought up to date

The user asked whether the floor plan reflects the latest top-left findings. Every traced piece had
its box, but the labels lagged:
- `tl4`'s and `tl5`'s blocks were still drawn provisional although both packages are done. The
  `?` is dropped on all of them except `tl5`'s rail RC, which is VSS by structure only.
- Labels now say what is known: "latch that drives the 4-bit counter's L3 line", "c4l_l3 driver",
  "data inverter of the c4l_l3 latch", "inverter that makes rcs_e3", "latch c: field flip-flop
  candidate".
- `tla`'s fragment predated `tl1`-`tl5`. It drew coarse provisional blocks over the middle and
  right clusters ("not traced"), the second bus field and the small cluster; these are removed, since
  the strips' own fragments cover them. Its step-logic cluster, vertical bus and second crossing
  field are no longer provisional. The poly bus label now names its five lines (`eof`).
- Still provisional, rightly: `tla`'s rows along the top (y 2620-2900, `tl3`'s last item) and the
  diagonal fan in `lc1`'s strip.
- `out/` rebuilt.

## 2026-11-19 10:59  Queue: the central column's registers and the rest of the top left

The user asked for priority on the top-left random logic and on the registers and latches down the
central column (R12-R17). After `eof`, `busL` and `tlb` the queue now runs:
1. `regs`: a follow lead group. It takes `wr_r14`, `wr_r15`, `rsel12`, `rsel13` and the four read
   selects from `sel`'s bottom edge to the rows they strobe, to say which row is which register.
2. `tl3` (continue): the rows above y 2890, which hold the only way left to `ck_out`'s driver.
3. `cdp4` (continue), moved up.
4. `cdp3` (continue): row A's six large cells, with `cdp2`'s row D, the top of the same cells.
5. `tla` (continue): its Left list and R38-R42.
6. `cdp2` (continue).
7. `cdp1` (continue).

Floor plan: `ral`'s label was still "believed a latch per bit (partly traced)" and provisional,
although `ral` has been done since 2026-11-17 (a static latch per bit, firm in all 19 copies). The
label is corrected. `out/` rebuilt.

## 2026-11-19 11:08  Floor plan: a sweep for stale labels

The user asked for every stale label to go and for everything now identified to be named.

**Method.**
- Every block (628) that was provisional or whose text said "not traced", "believed", "unknown" or the
  like was checked against the master list and the notes.
- Every signal name in a label was checked against the netlist.

**Changed.**
- `mal`: was "believed a latch per bit (partly traced)"; now a static latch per bit, firm (as `ral`).
- `bd1`: its labels now name R4's match (`rc_eq_r4`), the latch gated by `rst_lat`, and the `rst_rc` /
  `rst_lat` inverters and `rst_a_n`'s driver, instead of "line X" and "NOT X".
- `cdp1`: R8 by its data bus joins, not "believed"; the data bus channel names `db_b0`..`db_b7`.
- `rdp2`: R4's comparator is against the row counter `rc0`..`rc6` (firm), not "believed the row
  counter", and its output goes to `bd1`.
- `amr`: the compared lines are `c4l0`..`c4l3`, not `cdp1`'s old line names.
- `dbus`: D7's input buffer is no longer provisional.
- `tl1`: two gates no longer provisional; the wide metal is labelled as the VSS arm onto R3's top.
- `tl3`: latch C's data join is drawn now.
- `tla`, `bw`: "the step signal b" is now `rc_stepreq_n`; the step formula uses the `rcs_` names.
- `tc1`: `l2_out`/`l3_out` are now `ras_o0_sel2`/`ras_o0_sel1`.
- `tcw`: its latch is marked as the field latch path.
- The input buffer row's extra inverter is named as `rst_ck`'s.
- New provisional block for the metal band north of the top-left strips (`tlb`).

**Removed as superseded** (another fragment now covers them):
- `tc1`'s four "gate columns, not traced" blocks at x 6400-6750 (`tcw`'s);
- `fld`'s "upper group (untraced)" (`tc2`'s);
- `fld`'s "bit-0 source gates, partial" (`tcw`'s latch).

**`operation.md`**: "`amr_eq_r3` is believed to be `amr_eq_r3` ... not joined" corrected: `amr` joined it
firmly on 2026-11-17.

**Still provisional, rightly** (not traced):
- the top-left's last rows, `lc1`'s rest and `lc3`, `tr1`/`tr2`;
- the bottom-centre and bottom-left logic;
- `bc3`'s groups, `bd1`'s two lower gate columns, `bd2`'s lower part;
- `cdp1`'s rows D/E and the large cells of `cdp2`/`cdp3`;
- `larr`'s middle and right columns and carry gaps;
- `tla`'s top lines and the diagonal fan, D7's protection;
- the comb cells by LPSTB/RES, the small cell by the die marking.

## 2026-11-19 11:17  Floor plan: the logic west of the large cells

The user saw untraced logic left of the row A cells with no block on the floor plan.

**New provisional blocks in `floorplan.txt`**, from views of the clean shot:
- a gate column x 7460-7800, y 7580-8440: about six units with loads; its top is the gate group at
  the end of `rst_ck`'s tap row, `eof` (c);
- gates below it at y 8620-8800;
- the cluster x 7850-8300, y 8260-8800 ("the logic beside row A" of `cdp3`'s notes).

**Master list.** The `cdp3` (continue) row now covers them: region 7460-10850 x 7580-8800.

**Labels.** `cdp2`'s "row of large cells" and `cdp3`'s "row A cells" are the same six cells cut by
the two packages' boundary. They are now labelled "six large cells, upper part (cdp2's row D)" and
"... lower part (cdp3's row A)".

`out/` rebuilt.

## 2026-11-19 11:23  Die coverage: a stricter check, and the gaps it found

The user asked for confirmation of full die coverage. `tools/coverage.py` said 0.0% "in neither", but
it counts a spot as covered if any region anywhere in the master list contains it, done packages
included. `/trace6845` picks only from the Queue, so a gap can hide inside a done or partial
package's region. That is how the logic beside the large cells went unnamed.

**The tool.** `coverage.py` now also prints "in a Queue row's region" and "untraced and in no Queue
row" (CLAUDE.md: the latter must hold only empty field, supply metal and the die marking). The first
run gave 0.8%.

**Fixed.**
- Twelve partial packages had no Queue row: `larr`, `bc1`, `rdp2`, `fld`, `tcw`, `bw`, `rdp1`, `ur`,
  `urch`, `mra`, `rax`, `clock`. Each now has a "(continue)" row at the end of the queue, with its
  Left list. `fld`'s old 6250-12480 x 3880-12480 blanket is cut to 6250-7100 x 3880-6200.
- `busL` gains its northern part, 6450-7600 x 6750-10400: the strip between the left-centre logic and
  the central datapath, with `bw`'s crossing field.
- `lc1`-`lc3` gains the band 4400-6450 x 6350-6900 above `lc1`.
- `mra` (continue) starts at y 6850, for three small gates at the counter array's top.
- `padring`'s west region now reaches x 2400, closing a 50 px sliver beside `larr`.
- `teststr` names the die marking.
- An untraced gate group at `cdp4`'s bottom-left corner (x 7560-7860, y 13650-14030) goes to `cdp4`
  (continue) and gets a floor-plan block.

**Now 0.4% is untraced and in no Queue row.** I looked at each piece:
- the wide supply plates east of the right datapath (x 16950-17700, y 2675-8375);
- the supply band at y 5325-5525;
- empty field east of `wl` and at `cdp4`'s bottom-right;
- a few slivers of wiring under 100 px.

## 2026-11-19 11:38  Pull requests #17 and #19; Refresh

Both reviewed at the user's request, and closed with the user's approval.

**#19** (Tom Seddon): adds a missing count ("29 meetings, 16 ports without a partner") to a `tl3`
handoff that was processed and removed on 2026-11-18. Merging it would have brought the file back.
Closed with the count noted in the comment.

**#17** (dp111, dbus-cont, open since 2026-11-17): compared with main as planned.
- The bits 4-7 latches and bus drivers (its `trace/dbus_h.txt`) against Tom's `dlat`: all 40
  transistors pair up within 25 px, and every gate and channel terminal is on the same named net. That
  is an independent confirmation of `dlat`.
- Its `dbus_n9` is `dbus`'s `d0_out_n` = NOT `rd_b0`, the same two transistors.
- Not merged:
  - it rewrites `dbus`'s files, which Tom has since traced;
  - dp111's cost report shows part of this work on Opus (Fable-only rule; no further non-Fable merges).
- Its one new piece is `dbus_le`'s route south from (16774,15935) to a NOR under `bd2`'s VSS rail,
  `dbus_le` = NOR(`cs_d`, X). It is recorded as a lead in the `bd1`-`bd3` row, to be traced again on
  Fable, and as "believed" in `operation.md`'s `dbus_le` row.
- The `dlat` row and `operation.md`'s data bits 4-7 row now note the confirmation.

**Handoffs:** none waiting. **Claims:** none.

**Refresh:**
- Renamed (`names.py compare`: only names changed): `lc2_w8254`, `lc2_w8731` -> `rst_c`.
- `operation.md`: totals unchanged (2,379 nets, 4,282 transistors; 839 of 1,261 equations firm).
- `out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary.
- Coverage: 63.0% traced; untraced and in no Queue row 0.4% (supply plates and empty field).

## 2026-11-19 12:26  Handoff: eof run 3, the NOR on R5's inverted match

Traced by this session with `/trace6845` (claim 6a6bfba, merged 17714ea, claim released); the handoff
processed at the user's request.

**What came in** (`notes/blocks/eof.md`, piece `r5nor`; 4 transistors, no uncertain items):
- The four polys that leave `tl1`'s strip north at x 2362-2515 end on one gate in the band, at
  x 2330-2550, y 2180-2470: `tl1_w2637` = NOR(`tl1_w5936`, `rcs_c1`, `sl_eq_r5_n`) (firm).
- So R5's match, inverted once, is gated by `rcs_c1` and `tl1_w5936` into the data of the middle
  cluster's latch A. It is the first load of `sl_eq_r5_n` that is drawn; its poly ends there.
- The load is fed by a diffusion strap from seven contacts under the plane north of y 1963, named
  `vcc` from the load's orientation only (its Ambiguity 8; for `padring`).
- Review: one full round on Fable, no finding that changes a connection; three geometry fixes (two
  pad edges, the head and its contacts), both `sameconn` runs identical.

**Checks:** overlay of the merged piece at 1.7x on the chip-2 metal and clean shots
(`cache/scratch/eof_handoff_ov.png`): every outline on its feature. Full extraction 2,379 nets,
4,286 transistors, 0 errors, 0 warnings; `tools/unsure.py`: 90 nets joined only through uncertain
items, none of them this piece's.

**Applied:**
- Master list: the `eof` row's task (a) marked done as a gate, with what is next on that path
  (latch A's enable `ck_out`, by `tl3` (continue)'s row (4250,2810)); the `tlb` row no longer
  leads the end-of-frame group and lists what is left of the band (four of its six edge wires closed).
- `notes/blocks/tl1.md`: the three ports north and the Not done entry now say where the polys end.
- `floorplan.txt`: the band's coarse block trimmed to x 2600-6400.
- `notes/operation.md`: totals (4,286 transistors; 840 of 1,262 equations firm).
- No Re-read item, no new AMB entry.
- `out/` rebuilt: 0 names outside the glossary. Coverage: 63.1% traced; untraced and in no Queue
  row 0.4%, as before.

**Handoffs:** none waiting. **Claims:** none.

## 2026-11-19 12:50  Handoff: eof run 4, rst_a's open ends (driver not found)

Traced by this session with `/trace6845` (claim 54fc826, merged a4d06bc, claim released); the handoff
processed at the user's request.

**What came in** (`notes/blocks/eof.md`, piece `isrc`; wiring only, no uncertain items):
- `rst_a` is the clear of `bc2`'s latch unit a (joined to that unit's clear pad by an alias; the unit still waits for R31).
- Its west bus line is drawn on from the pad (9770,18081) to a pad (8967,17735), from which a metal runs
  north along x 8968 for 2,470 px with two tap pads and an end pad, and a second metal west. Four polys
  leave those pads west into the gate column x 8650-8800: stubs and ports, not followed.
- The task's goal, `rst_a`'s driver, is **not found**: every end seen is a gate.
- Review: one full round on Fable, no finding that changes a connection; three geometry or comment fixes.

**Checks:** overlay of the metal x 8968 and its two tap pads at 1.3x
(`cache/scratch/eof_handoff_ov2.png`): on the features. Full extraction 2,378 nets (one fewer: the
join), 4,286 transistors, 0 errors, 0 warnings; `tools/unsure.py` does not list `rst_a`.

**Applied:**
- `trace/trunks.txt`: the metal x 10225 shortened from y 15886 to y 15905 (it ends on the ring of the
  pad (10226,15912); it was drawn 48 px over open poly). `tools/sameconn.py HEAD`: connections identical.
- Master list: the `eof` row's task (b) marked not found, with the six places to go on from; notes
  added to the `trunks` (continue), `bc1` (continue) and `bc2`/`bc3`/`bc4` rows.
- `notes/blocks/trunks.md` and `bc2.md`: the ends that are now followed.
- `notes/operation.md`: the net count.
- No Re-read item, no new AMB entry. The clear pad's placeholder name is left as an alias of `rst_a` for the next refresh.
- `out/` rebuilt.

**Handoffs:** none waiting. **Claims:** none.

## 2026-11-19 12:59  Refresh

At the user's request, after the two `eof` handoffs of today. **Handoffs:** none waiting. **Claims:** none.

**Renamed** (`names.py compare`: only names changed; one batch):
- the clear of `bc2`'s latch unit a (its placeholder is under Former names in the glossary) -> `rst_a`:
  a firm join, `eof`'s piece `isrc`, link G; the alias in `trace/eof.txt` is dropped by the rename.

**Left on purpose** (`names.py candidates`, section 1): `ar#_q`, `d#_in`, the `*_tab` cell pins (a
cell's own name for a pin), `db_b6`/`db_b5` (kept with their row under AMB-019).
Section 2 (joins through uncertain geometry) untouched, as the rule says.

**`operation.md`** (seventh refresh): header (2,378 nets, 4,286 transistors; 840 of 1,262 equations
firm, unchanged since `eof`'s run 3); the `rst_a` row now gives the equation of the latch it clears
(marked); R5's path (the NOR into latch A's data) was taken in with run 3. No equation changed status
(`eq_before` against `eq_after`). AMB-001 to AMB-037 and R1-R45 unchanged.

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 630 floor-plan blocks.
Coverage: 63.3% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-19 13:50  Bus-field packages renamed to lower case

At the user's request ("please sort out the issue with busL"). `tools/claim.py` accepts only lower-case
prefixes, and the master list named four packages with a capital, so none of them could be claimed
(found when `/trace6845` tried to take the queue's second row). A prefix names files and a branch,
which must not differ only by case, so the names changed, not the tool:

- busL -> `busl`, busB -> `busb`, busC -> `busc`, busT -> `bustop` (`bust` is taken: the contributor
  package that did busT's data bus part).
- Changed in `notes/work-packages.md` (with a paragraph on the rule), `floorplan.txt`,
  `notes/blocks/bust.md`, `dbus.md`, `dpad.md` and a comment in `trace/bust.txt`. Left as written:
  earlier journal entries, `notes/blocks/eof.md` (one mention; `eof` is claimed and being edited)
  and the waiting handoff.
- `out/` rebuilt: 2,382 nets, 4,290 transistors, 0 errors, 0 warnings (this takes in `eof`'s run 5,
  whose handoff `handoffs/eof-20261119-133240-431bea8.md` is still to be applied).

**Handoffs:** one waiting (`eof` run 5). **Claims:** `eof` (tom-seddon), `tlb` (this session; to be
released for `busl`, which the user wants done next).

## 2026-11-19 16:18  Handoffs: eof runs 5 and 6, busl runs 1 and 2, lc3 runs 2 and 2b, eofw; a test of effort

At the user's request ("apply waiting handoffs"). Seven handoffs, applied together.

**What came in**

- `eof` run 5 (richtw1; piece `g7700`, 4 transistors): the gate at the end of `rst_ck`'s tap row, one
  AND-OR-INVERT under column 0's VSS rail (firm).
- `eof` run 6 (Tom Seddon; piece `ff3`, 19 transistors): the clock of `lc2`'s first flip-flop is the
  slave output of a third copy of `lc2_ff` in `lc3`'s column A; `lc2_w8475` = NOT(`eof_w9472` AND
  (`eof_w9255` OR `eof_w9505`)) (firm).
- `lc3` runs 2 and 2b (Matt Godbolt; 37 transistors and the wiring): two more counter stages (E4 a
  turned copy, B0 folded over both columns, by hand): **the ripple counter has five stages**, clocked by
  `lc2`'s through line `lc3_w9947`; the gate pair: **`lc1_w7170` = NOT `rst_c`** (the driver `eof`
  (f) asked for) and `lc2_w9079` = NOT `r10_b5_q`, so `lc2_w9125` chooses between the counter's fourth
  and fifth outputs. R31 done for `lc3`. Released: done but for its edges.
- `busl` runs 1 and 2 (richtw1; wiring, 16 nets): `cdp3`'s row H west outputs reach eight diffusion rows
  of the left array (piece `h8`); `cdp4_bus_s#` = `cdp4_in_s#` for all eight slices, each also on a poly
  row of the left array (piece `ch1`). Claimed, continuing.
- `eofw` (richtw1; wiring, new package): the three wires of `g7700` followed to named nets:
  **`tc2_r5589` = NOT(`lc1_w7170` AND (`rst_ck` OR `ck_out`))**, and **`ck_out` is the wire `lc1` called w7908**, the
  enable of latch D. Two open ends at a corner pad (7446,8732) into `cdp3`'s gate column.

**The test of effort** (user: "test the results against a high effort trace"). `g7700` had been traced
in a 15-minute run. A fresh agent at high effort traced the gate again from the commit before that
run, without sight of it (39 minutes). On the gate the two agree in every connection: the same four
transistors and equation, and drawn together they merge net for net with no short (coordinates within
4 px; where they differ at the wires' ends the second is nearer the photos by 3-5 px). The difference
was how far the wires were followed: the first run left each at a port within 1,200 px, the second
reached a named net on each. That part became `eofw`, reviewed by a fresh reviewer at high effort
(round 1: no findings that change a connection). The user then asked for a high-effort review of the
other pieces claimed that day: `eof`'s `r5nor` and `isrc`, `busl`'s `h8` and `ch1`, each by a fresh
Fable reviewer at high effort. **None found anything that changes a connection**; the geometry and
notes items they found are in the master list's `eof` and `busl` rows for the claims' holders. One
sample, and the two tracing runs had different briefs, so "followed further" cannot be put down to
effort alone; the lesson taken is a rule for follow tasks (below).

**Checks:** overlays at 1.15-1.5x of `ff3` (`cache/scratch/handoff/h_ff3.png`), `lc3`'s stage B0 and its
wiring east of the counter (`h_b0.png`, `h_lc3e.png`): on the features; `eofw`'s joins at 3-4x
(`cache/scratch/eofw/join1.png`, `join2.png`). Full extraction 2,400 nets, 4,344 transistors, 0 errors,
0 warnings; `tools/unsure.py`: 90 nets joined only through uncertain items (none of them from these
packages' own geometry: the cell copies carry `lc2`'s `?D`).

**Applied:**
- Master list: `eof` row ((c) done, (d) done as far as `eof` goes, (f)'s driver found by `lc3`; what is
  left; the geometry fixes waiting in `trace/eof.txt`; the follow-task rule); `busl` row (status, what
  arrives from `lc3`, what `eofw` draws in the northern part, the second-look review's notes);
  `lc1`-`lc3` row (`lc3` done but for its edges; `lc1`'s corrections); `cdp3` (continue), `bl0`,
  `urch` (continue) rows; R31 (done for `lc3`), R45 (applied by `eof` run 6 and `lc3`). `eofw`'s row,
  added to the Queue at 15:25 so that it could be claimed, is moved to the contributor table as done.
- `notes/tracing-guide.md`: trap 30 gets `tl5_tracks.py`'s "hole" where a line has stepped off its
  track; new **trap 37** (a second copy of a cell may be folded: try the halves, read every row end);
  section 5 gets a paragraph on `@alias` (one canonical name per net, no chains; a label of the
  canonical name in one's own file) and one on follow tasks (finished at a drawn net, not at the first
  pad). No Re-read item: no earlier block is known to be affected by trap 37, and the first run of
  `g7700` misread nothing.
- `trace/cdp3.txt`: column 0's VSS rail `M 7623,8450 y11200 w=46` began 106 px too far north (bare
  ground at x 7612-7660 down to y 8548 in both metal shots; seen independently by both tracers of
  `g7700`); now from y 8556, its label moved onto it. `tools/sameconn.py HEAD`: connections identical.
- Corrections sections added to `notes/blocks/lc1.md`, `lc2.md`, `lc3.md`, `cdp3.md`, `cdp4.md`,
  `larr.md`, `tc2.md`. Not edited: `notes/blocks/eof.md` (claimed: Tom Seddon) and `busl.md` (claimed);
  what concerns them is in their master-list rows.
- `floorplan.txt`: the coarse block for the left-centre strip 3 removed (`lc3`'s and `eof`'s fragments
  cover it); the gate column west of the large cells trimmed to start below `eof`'s gate (y 7860).
- No new AMB entry (none proposed).
- `out/` rebuilt. Coverage: 65.5% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

**Handoffs:** none waiting. **Claims:** `busl` (waitingforvsync), `eof` (tom-seddon).

## 2026-11-19 16:20  Handoff: eof run 7, the latch on R4's match closes

It arrived (bb9af14) while the entry above was being pushed; applied in the same sitting.

**What came in** (Tom Seddon; piece `r4lat`, 1 transistor, three uncertain items): the load of the lower
half of `bd1`'s latch on R4's match, a block under `bd1`'s band east of the ground rail
(x 13937-13992, y 15630-15702), with a tie box (13889-13913, 15660-15682) drawn uncertain. With it
`bd1_q` is `bd1_n2` (alias) and the pair is cross-coupled: `bd1_n1` = NOT(`bd1_n2` OR (`rst_lat` AND
`rc_eq_r4`)), `bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1`) (marked: the two load ties): a
transparent latch of R4's match, open while `rst_lat` is high. Where its outputs go is not found.
Review: round 9 on Fable, no finding that changes a connection.

**Checks:** overlay at 4x, metal and clean (`cache/scratch/handoff/h_r4lat.png`): on the features.
Full extraction 2,399 nets (one fewer: the alias), 4,345 transistors, 0 errors, 0 warnings.

**Applied:**
- Master list: `eof` row ((e): the latch complete, what is left of it); `bd1` row and the `bd1`-`bd3`
  queue row; **R42 extended** in this commit: in an open group beside a rail the clean shot can be
  inverted as a whole and read as a misregistration; to re-read with that in mind: `bd1`'s gate column
  y 15850-16125, `bd2` (rest).
- `notes/tracing-guide.md`: trap 28 gets the same.
- `notes/blocks/bd1.md`: a corrections section; `floorplan.d/bd1.txt`: the lower half's line.
- `trace/bd1.txt`: the band `P 13896,15630:13996,15650` ends at x 13993 (`eof`'s review round 9);
  `tools/sameconn.py HEAD`: connections identical. Its two `?` items that `eof` re-read are left
  marked (`trace/eof.txt` draws firm items over both).
- No new AMB entry. `out/` rebuilt.

**Handoffs:** none waiting. **Claims:** `busl` (waitingforvsync), `eof` (tom-seddon).

## 2026-11-19 16:26  Refresh

At the user's request, after the eight handoffs above. **Handoffs:** none waiting. **Claims:** `busl`
(waitingforvsync), `eof` (tom-seddon).

**Renamed:** nothing. `names.py candidates`, section 1, lists only the deliberate aliases, as before
(`ar#_q`, `d#_in`, the `*_tab` cell pins, `db_b6`/`db_b5` under AMB-019).

**Left on purpose:** the day's new joins are placeholder to placeholder, kept as `@alias` until one
side has a functional name: `tc2_r5589` / the wire `eof` called w7818; `ck_out` / the wire `eof` called w7718 / `ck_out`;
`lc1_w7170` / `lc1_w7170` / `lc1_w7170` / `lc1_w7170`; `lc2_w9079` / the wire `lc3` called w9337; `lc3_w9947` /
`lc3_w9947`; `cdp4_bus_s#` / `cdp4_in_s#` (eight); `bd1_n2` / `bd1_q` (through an uncertain tie).
Section 2 (joins through uncertain geometry) untouched, as the rule says. The glossary rows of
`ck_out` and `tc2_r#` now say where those two lines go.

**`operation.md`** (eighth refresh): header (2,399 nets, 4,345 transistors; 847 of 1,276 equations
firm, from 840 of 1,262). Taken in: the gate on `rst_ck`'s tap row is named on every side,
`tc2_r5589` = NOT(`lc1_w7170` AND (`rst_ck` OR `ck_out`)) (firm, now also in the name `lc1_w7170`:
`lc3`'s gate pair ends on the same line); latch D's enable the wire `lc1` called w7908 is `ck_out`; "Not
established at all" no longer says the ripple counter's length and consumers are untraced (five
stages, clock `lc3_w9947` with its source open, `lc2_w9125` choosing between the fourth and fifth
outputs). The tracers had already written the counter's table, `lc1_w7170`'s driver and the latch on
R4's match. Against the last refresh's equations: 16 new (9 firm), two gone by name (`lc1_w7170`,
`lc2_w9079`, now `lc1_w7170` and `lc2_w9079`), none changed status. AMB-001 to AMB-037 and R1-R45
unchanged in range (R31, R42, R45 edited).

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 647 floor-plan blocks; the
floor plan looked at round the left-centre strips and the new routes (`cache/scratch/refresh/fp_crop.png`):
no label over another. Coverage: 65.5% traced; in some package region 99.9%; untraced and in no Queue
row 0.4%.

## 2026-11-19 18:36  Handoffs: eof runs 8 and 9, busl runs 3 to 6

At the user's request ("when this lands, please apply the handoffs and refresh"), after `busl` run 6
was merged (d911059). Six handoffs, applied together.

**What came in**

- `eof` run 8 (Tom Seddon; pieces `n2out`, `n2w`; no transistor): the exit of the latch on R4's match.
  `bd1_n2` is `bd1_n2` (alias): the strip under `rst_a`'s gate is a third pull-down of N2, so
  **`bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1` OR `rst_a`)** (marked: the load's tie): R4's
  match as latched, shown only while `rst_a` is low. The output is drawn 11,900 px, no gate and no
  tap, along the bottom bus field and up the left bus field to (6711,15000). Review round 10: no
  finding that changes a connection.
- `eof` run 9 (Tom Seddon; piece `isrc4`; wiring): **`rst_a` is `lc2`'s through line x 6299** (firm), by a poly row,
  `bc3`'s track bundle, `bc1`'s track 7969 and the row y 14914 onto `busl`'s row end. So the driver of
  `rst_a` is not in the bottom-centre logic: the line enters `lc2` from the east at (6450,8630).
  Review round 11: no findings.
- `busl` run 3 (richtw1; piece `lc9`): `lc3`'s nine metals at y 10400 down the field with `rcs_e4`;
  seven onto poly rows toward `bc1`'s 13-line bus (the ripple counter's clock, `rst_c`, the clear,
  `lc2_w9079`, `rst_a`'s line among them).
- `busl` run 4 (piece `ctl`): `cdp4`'s four selects come from south of y 15000 and each also feeds the
  corner gate group; `cdp4_rst` ends on a box of that group; **`cdp4_ld` (old name) = `bc1_ld_a`** (marked: one
  `?M` over the box), so latch rows C and D load together.
- `busl` run 5 (piece `d6`): **line g of `cdp3`'s row A cells is the data of `cdp4`'s 6-bit latch row
  D** (`mac13`..`mac8` onto `bc1`'s lines 1-6; firm).
- `busl` run 6 (pieces `sr`, `kb`): **`ck_out` runs from `eofw`'s corner pad down the whole field
  into `bc1`'s ground** (no tap; its driver is expected there); `bus_eq_r15` comes from a diffusion under
  `cdp3`'s column 0 rail. Review: no finding that changes a connection.

**Checks:** overlays of `isrc4`'s join on row y 14914 at 3x and of `n2out`'s links at 4.5x, metal and
clean shots (`cache/scratch/handoff/h_isrc4.png`, `h_n2out.png`): on the features; `busl`'s own overlays
(`cache/scratch/busl/sr_o1.png`, `sr_o2.png`, `kb_o1.png`). Full extraction 2,390 nets, 4,345
transistors, 0 errors, 0 warnings; `tools/unsure.py`: 92 nets joined only through uncertain items.

**Applied:**
- Master list: `eof` row (runs 8 and 9; what is left of (b) and (e)); `busl` row (status to run 6;
  next: `bd1_n2`'s metal north of (6711,15000), then `rst_a`'s line east of (6450,8630)); `bd1`,
  `bd1`-`bd3`, `bc1` (continue), `bc2`-`bc4`, `bl0`, `cdp4` (continue), `cdp3` (continue), `trunks`
  (continue), `lc1`-`lc3` rows; R4 (`ck_out #1` runs on west of x 10230, and lies on `bd1_n2`'s row).
  No new Re-read item (none proposed: the handoffs' cases fall under traps 2, 13, 30, 32 as written).
- `notes/ambiguities.md`: **AMB-038** (the box under `bc1_ld_a`'s metal at (7535-7580, 13903-13940)),
  **AMB-039** (`ck_out`'s track dark over the poly row y 13744 in both metal shots; drawn as a plain
  crossing).
- Corrections sections (third batch) in `notes/blocks/bd1.md`, `bc1.md`, `bc3.md`, `cdp3.md`, `cdp4.md`,
  `lc2.md`, `lc3.md`, `trunks.md`, `eofw.md`. `notes/blocks/eof.md` is not edited (claimed: Tom Seddon).
- `trace/bd1.txt`: the gate poly of `rst_a` lengthened from x 13805 to x 13812 (orange to x 13810 in
  the chip-2 metal shot, `tools/px.py row 15671 13796 13822 2`; `eof`'s review round 10);
  `tools/sameconn.py HEAD`: connections identical.
- `floorplan.txt`: nothing trimmed (the new fragments are routes inside coarse blocks that stay).
- `out/` rebuilt: 668 floor-plan blocks. Coverage: 66.5% traced; in some package region 99.9%;
  untraced and in no Queue row 0.4%.

**Handoffs:** none waiting. **Claims:** `busl` (waitingforvsync), `eof` (tom-seddon).

## 2026-11-19 18:42  Refresh

At the user's request, after the six handoffs above. **Handoffs:** none waiting. **Claims:** `busl`
(waitingforvsync), `eof` (tom-seddon).

**Renamed** (one batch; `names.py compare`: only names changed, 1 net): the first through line of the
left-centre strips -> `rst_a` (`eof`'s piece `isrc4`: a firm join, 4,700 px with no uncertain item, and
none on `busl`'s, `lc3`'s and `lc2`'s stretches). The old name is under Former names in the glossary;
the `@alias` in `trace/eof.txt` is gone. Sentences the rename made circular ("X is X") were reworded in
`notes/blocks/eof.md`, `busl.md`, `lc2.md`, `lc3.md`, `trunks.md`, the glossary, the master list,
`floorplan.d/eof.txt` and `ports.d/eof.txt`. **Tom Seddon's `eof` branch** uses the old name: after
merging main, `tools/rename.py` with the old and new names (as `/trace6845` step 7 says).

**Left on purpose:** `bd1_n2` / `bd1_n2`, `mac13`, `mac12` (two old names each), `mac11`..`mac8` /
`cdp3_g_c4`..`cdp3_g_c7` (placeholder to placeholder, kept as `@alias`); `bc1_ld_a` / `cdp4_ld` (old name) (joined
through an uncertain metal, AMB-038: section 2, not renamed); the earlier deliberate aliases, as before.

**`operation.md`** (ninth refresh): header (2,390 nets, 4,345 transistors; 847 of 1,276 equations firm,
unchanged). The tracers had already written the afternoon's results (`rst_a`'s line, the latch's
third pull-down, rows C and D loading together, row D's data from line g). Added: `ck_out`'s third
branch down the left bus field into the bottom-centre logic's ground (marked: AMB-039). Against the last
refresh's equations: one changed, `bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1` OR `rst_a`)
(still marked: the load's tie); none changed status. AMB-001 to AMB-039; R1-R45 unchanged in range (R4
edited).

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 668 floor-plan blocks; the floor
plan looked at beside the central datapath (`cache/scratch/refresh/fp_crop.png`): no label over another.
Coverage: 66.5% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-19 23:01  Handoffs: eof runs 10-14, regs runs 1-3, tlb, busl run 7

Eleven handoff files, ten pieces of work (one of `eof`'s, written 17:51 +0000, repeated run 8's, which
was applied at 18:36). Full extraction after them 2,375 nets, 4,351 transistors, 0 errors, 0 warnings;
849 of 1,279 equations firm. Spot checks: `busl`'s three tracks at the step and at both edges
(`cache/scratch/busl/n2_o1.png` .. `n2_o3.png`), `eof`'s inverter chain (`cache/scratch/refresh/spot_d3982.png`).

What they establish (each from the tracers' notes; marks as there):

- **The signal the notes called a strobe "once per scan line" is the reset** (`eof` run 10, firm): line
  X / track A is `rst_a`, the buffered NOR(`lpstb_b`, `res_b`) of `lc1`'s gate 5; `rst_ck`, `rst_rc`,
  `rst_lat` are further copies. The belief is withdrawn in `notes/operation.md` (by the tracer) and in
  eleven block notes (corrections sections).
- **The buffered pins RES and LPSTB** run down the left-centre strips and the left bus field as the
  second and third through lines and leave south at (6366,15000), (6408,15000) (`eof` run 11, firm).
- **`tl3_w3982`**, which holds the step condition low, is latch C's data and is driven by three
  inverters in series from latch D's lower node (`eof` runs 11-12; 6 transistors).
- **The left-centre ripple counter's clock is `lc3_w9947`'s net** (driver not found), and the fifth
  corner-bundle line is `rst_c`, so `rcs_x1`, the clear of the step logic's five latches, is the reset
  two inverters later (`eof` run 13, firm).
- **`rcs_e3` = NOT `bd1_n2`**: the latch on R4's match drives the step logic's inverter, wire only
  between (`eof` runs 8 and 14 and `busl` run 7, which drew the last 4,600 px: x 6711, an arm at
  y 13247, x 6776; no tap; the join has no uncertain item, the equation stays marked for the latch's
  load tie and an item at the inverter).
- **Registers** (`regs`, Matt Godbolt, runs 1-3; released): the write strobes of R13, R14, R15 reach
  `cdp3`'s row H, the line into row A's cells and `cdp4`'s row R1 lower half (firm), R12's reaches row
  C through one `?M` (marked); `cdp4`'s four-way selector is the read multiplexer of R14-R17 (firm);
  R12 and R13 are read through `cdp3`'s rows E and F by two tracks that cross `busl`'s region (read, not
  drawn: two open joins, now first in `busl`'s row).
- `tlb` (Matt Godbolt; done): the VSS plane north of the top-left strips and four joins under it.

Applied: master list rows `eof`, `busl`, `tlb`, `regs`, `bw` (continue), `tcw` (continue), `trunks`
(continue), `bl0`, `lc1`-`lc3`, `cdp3` (continue), `tl1`-`tl6`, `bd1`. Ambiguities: AMB-040 (the
structure on R12's write strobe, `bw`), AMB-041 (`rst_a`'s track over latch C's data row at
(6558,7886)), AMB-042 (the ripple counter's clock lying on `rst_c`'s poly, and the knot at
(6472,9161-9227)); AMB-039 annotated (row y 13744 is read by `regs` as R13's read select). No new
Re-read item. Guide: trap 26 gains "a real contact need not show the green hole in chip 1's clean
shot" (`eof`). Corrections sections in 23 block notes. No coarse floor-plan block trimmed (all pieces
are wiring inside regions that stay).

**A shared tool changed** (c4411de, 22:35): `tools/netlist.py` accepts an alias that reaches the net's
canonical name through another alias. Two packages met the case the same evening (a wire joining two
nets that each had aliases in other packages' files): `eof` run 13 worked round it by editing
`trace/tl6.txt`'s alias line, `busl` run 7 could not. The guide's section 5 says what to write now.
Not changed: `tools/signals.py` counts open joins by canonical names only (`eof`'s remark), so an
aliased `_u` name is not in its count.

## 2026-11-19 23:10  Refresh

Tenth refresh. Renames, in three batches, each checked with `tools/names.py compare` ("only names
changed"), `tools/signals.py` (0 outside the glossary) and `signals.py --docs` (no former names):

- `inh_src` -> `rst_a` (`eof` run 10, firm)
- `lc2_x6342` -> `res_b`, `lc2_x6387` -> `lpstb_b` (`eof` run 11, firm)
- `lc3_w9470` -> `rst_c` (`eof` run 13, firm)
- `cdp4_sel1` -> `rsel14_buf`, `cdp4_sel2` -> `rsel15_buf`, `cdp4_sel3` -> `rsel17_buf`, `cdp4_sel4` -> `rsel16_buf` (`regs` run 2, firm)
- `cdp3_h_wr` -> `wr_r13`, `cdp3_l8819` -> `wr_r14`, `cdp4_ld8b` -> `wr_r15` (`regs` run 1, firm)
- `bd1_n2_u` -> `bd1_n2`, `tl4_w3850` -> `bd1_n2`, `tl5_w5761` -> `bd1_n2` (`busl` run 7 with `eof` run 14, no uncertain item)
- `tc1_bus2554` -> `c4l_l3` (`tlb` run 1, firm)

**Branches in flight** (`eof`, tom-seddon; `busl`) must run `tools/rename.py` with these pairs after
merging main. Left on purpose (the master list's `rename` row has the reasons): `wr_r12` (R12's
strobe through one `?M`), `rsel12_buf` / `rsel13_buf` (open joins), the ripple counter's clock
(four placeholder names, driver not found), `tl3_w3982`'s and `tl4_w4068`'s families (placeholder to
placeholder), `bd1_n2`, `bd1_q`, and **`rst_ck`, `rst_rc`, `rst_lat`, `rst_a_n`**: they are now known to be
copies of the reset and their names say "inhibit"; they are distinct nets, so no rename is forced, and
better names are the user's call. The renames left about sixty circular sentences ("X is X") in notes,
glossary, master list and trace comments; each was reworded to name the old wire by what it was (the
first through line, the select of `cdp4`, the bus line x 5412 of `tl5`).

**`operation.md`** (tenth refresh): header (2,375 nets, 4,351 transistors; 849 of 1,279 equations firm);
the tracers had written their own rows (the reset identity, R12-R17, the ripple counter's clock);
`busl` run 7 changed three passages (R4's latched match is drawn to `rcs_e3`'s inverter). No equation
changed status against the baseline taken before the renames. AMB-001 to AMB-042; R1-R45.

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 707
floor-plan blocks. Coverage: 67.9% traced; in some package region 99.9%; untraced and in no Queue row
0.4%.

## 2026-11-19 23:27  Refresh, second pass: names consolidated

The user, on the refresh of 23:10: "rename / consolidate any signals which are known to be the same
with their proper name. I thought that was the point in the rename step." The first pass had renamed
only placeholders that sat beside a functional name and had left placeholder-to-placeholder aliases
and the "inhibit" names. Done now, each batch checked with `tools/names.py compare` ("only names
changed"), `tools/signals.py`, `signals.py --docs` and the extraction (2,375 nets, 4,351 transistors,
0 errors, 0 warnings; 849 of 1,279 equations firm, unchanged):

**Every net with several names on firm geometry has one name, its canonical one** (56 names, 44 nets):

- `tc1_f` -> `cdp1_b5_a`
- `tc2_sr_r` -> `cdp1_lw1`
- `cdp4_in6_s1` -> `cdp3_g_c2`
- `cdp4_in6_s2` -> `cdp3_g_c3`
- `bc1_d3` -> `cdp3_g_c4`
- `bc1_d4` -> `cdp3_g_c5`
- `bc1_d5` -> `cdp3_g_c6`
- `bc1_d6` -> `cdp3_g_c7`
- `cdp4_in_s0` -> `cdp4_bus_s0`
- `cdp4_in_s1` -> `cdp4_bus_s1`
- `cdp4_in_s2` -> `cdp4_bus_s2`
- `cdp4_in_s3` -> `cdp4_bus_s3`
- `cdp4_in_s4` -> `cdp4_bus_s4`
- `cdp4_in_s5` -> `cdp4_bus_s5`
- `cdp4_in_s6` -> `cdp4_bus_s6`
- `cdp4_in_s7` -> `cdp4_bus_s7`
- `cdp2_c_s2_bus` -> `db_b5`
- `cdp2_c_s1_bus` -> `db_b6`
- `lc2_w8857` -> `lc2_w8298`
- `lc2_w8930` -> `lc2_w8692`
- `lc3_w9337` -> `lc2_w9079`
- `lc2_w9166` -> `lc3_w9299`
- `lc2_x6432` -> `lc3_w9947`, `tc2_m6447` -> `lc3_w9947`, `tcw_m6404` -> `lc3_w9947`
- `tl5_w4807` -> `ras_o0_alt2`
- `tc1_p3698` -> `tc1_ns2`
- `tl3_w4763` -> `tc1_o3527`, `tl3_w4414` -> `tc1_o3527`, `tl5_w5544` -> `tc1_o3527`
- `tc2_m6490` -> `tc1_p4308`
- `r9m_l3` -> `tc2_o5175`
- `eof_w7818` -> `tc2_r5589`
- `eof_w7718` -> `tc2_sr_g`, `lc1_w7908` -> `tc2_sr_g`
- `tl5_w4633` -> `tcw_c`
- `tl5_w4395` -> `tcw_m6320`
- `tl3_w3333` -> `tl1_w2637`
- `tl4_w3070` -> `tl3_e4243`, `tl5_w4458` -> `tl3_e4243`
- `tl3_w4112` -> `tl3_w3939`
- `tl5_w5936` -> `tl3_w3982`, `lc2_w8906` -> `tl3_w3982`, `tl3_w4290` -> `tl3_w3982`
- `tl3_w4503` -> `tl3_w4373`
- `tl3_e4372` -> `tl3_w4546`
- `tl5_w2855` -> `tl4_w3113`
- `tl1_w3333` -> `tl4_w4068`, `tl5_w3982` -> `tl4_w4068`
- `tl3_e5114` -> `tl4_w4590`, `tl3_e3028` -> `tl4_w4590`, `tl5_w5674` -> `tl4_w4590`
- `tc1_bus2684` -> `tl4_w5068`, `tl5_w5500` -> `tl4_w5068`
- `tl4_w4718` -> `tl5_w3245`
- `tl5_w4850` -> `tl5_w4503`

**The four nets that said "inhibit" are named as the reset copies they are** (distinct nets, so four
names; the roles kept as suffixes):

- `inh_n` -> `rst_a_n` (NOT `rst_a`), `inh_ck` -> `rst_ck` (the copy that holds `ck_b` low and is the
  top-left logic's track A), `inh_rc` -> `rst_rc` (the copy at the row counter's step gate),
  `inh_lat` -> `rst_lat` (the copy that gates the latch on R4's match)

Left, each for a reason (the master list's `rename` row): 46 nets whose names meet only through an
uncertain item (trap 17: renamed when the item is settled); 17 where the second name is a cell's own
pin name made from a template; `rsel12_buf` / `rsel13_buf` (open joins). 98 `@alias` lines remain in
the trace files, all of those two kinds.

How the sentences were kept readable: where a note said "A is B" and both are now one name, the old
wire is described by its former owner ("the wire `tl5` called w5936 is `tl3_w3982`"); alias lines
quoted in notes read "an alias (dropped at the rename of 2026-11-19)"; rename records in this journal
(lines with an arrow) were left as written.

**Branches in flight** (`eof`, tom-seddon): after merging main, run these three commands in the branch
(each changes only what is still old there; then the extraction and `tools/signals.py --docs`):

```
tools/rename.py inh_src rst_a lc2_x6342 res_b lc2_x6387 lpstb_b lc3_w9470 rst_c cdp4_sel1 rsel14_buf cdp4_sel2 rsel15_buf cdp4_sel3 rsel17_buf cdp4_sel4 rsel16_buf cdp3_h_wr wr_r13 cdp3_l8819 wr_r14 cdp4_ld8b wr_r15 bd1_n2_u bd1_n2 tl4_w3850 bd1_n2 tl5_w5761 bd1_n2 tc1_bus2554 c4l_l3    # pairs: old -> new
tools/rename.py tc1_f cdp1_b5_a tc2_sr_r cdp1_lw1 cdp4_in6_s1 cdp3_g_c2 cdp4_in6_s2 cdp3_g_c3 bc1_d3 cdp3_g_c4 bc1_d4 cdp3_g_c5 bc1_d5 cdp3_g_c6 bc1_d6 cdp3_g_c7 cdp4_in_s0 cdp4_bus_s0 cdp4_in_s1 cdp4_bus_s1 cdp4_in_s2 cdp4_bus_s2 cdp4_in_s3 cdp4_bus_s3 cdp4_in_s4 cdp4_bus_s4 cdp4_in_s5 cdp4_bus_s5 cdp4_in_s6 cdp4_bus_s6 cdp4_in_s7 cdp4_bus_s7 cdp2_c_s2_bus db_b5 cdp2_c_s1_bus db_b6 lc2_w8857 lc2_w8298 lc2_w8930 lc2_w8692 lc3_w9337 lc2_w9079 lc2_w9166 lc3_w9299 lc2_x6432 lc3_w9947 tc2_m6447 lc3_w9947 tcw_m6404 lc3_w9947 tl5_w4807 ras_o0_alt2 tc1_p3698 tc1_ns2 tl3_w4763 tc1_o3527 tl3_w4414 tc1_o3527 tl5_w5544 tc1_o3527 tc2_m6490 tc1_p4308 r9m_l3 tc2_o5175 eof_w7818 tc2_r5589 eof_w7718 tc2_sr_g lc1_w7908 tc2_sr_g tl5_w4633 tcw_c tl5_w4395 tcw_m6320 tl3_w3333 tl1_w2637 tl4_w3070 tl3_e4243 tl5_w4458 tl3_e4243 tl3_w4112 tl3_w3939 tl5_w5936 tl3_w3982 lc2_w8906 tl3_w3982 tl3_w4290 tl3_w3982 tl3_w4503 tl3_w4373 tl3_e4372 tl3_w4546 tl5_w2855 tl4_w3113 tl1_w3333 tl4_w4068 tl5_w3982 tl4_w4068 tl3_e5114 tl4_w4590 tl3_e3028 tl4_w4590 tl5_w5674 tl4_w4590 tc1_bus2684 tl4_w5068 tl5_w5500 tl4_w5068 tl4_w4718 tl5_w3245 tl5_w4850 tl5_w4503    # pairs: old -> new
tools/rename.py inh_n rst_a_n inh_ck rst_ck inh_rc rst_rc inh_lat rst_lat    # pairs: old -> new
```

Until that is done such a branch fails the gate (a net carries two names where main dropped the alias;
former names in its documents). Work that reaches main with old names anyway is put right by running
the same commands on main. `out/` rebuilt.

## 2026-11-19 23:41  Floor plan labels; the data sheet on RES and LPSTB

Asked by the user. **Floor plan**: labels brought up to the day's identifications: `cdp3`'s row H is
"R13 register", row C "?R12 register" (marked), the six large cells "R14's cells" (both halves), rows
E and F "?read gates of R12 and R13"; `cdp4`'s rows are "R15 register (8-bit latch)", "read multiplexer
of R14-R17", "R17: 8-bit latch (?light pen, low byte)", "R16: 6-bit latch (?light pen, high bits)"; the
blocks on the reset copies say so (`bd1`, `wl`, `eof`). Coarse blocks: the band north of the top-left
strips removed (`floorplan.d/tlb.txt` replaces it; missed when `tlb`'s handoff was applied at 23:01); the
gate column west of the large cells trimmed to its one undrawn unit (U1); the left bus field, `lc1`'s
strip, `cdp4`'s corner group and the RES/LPSTB buffers reworded. `out/` rebuilt (706 blocks); the
central datapath looked at (`cache/scratch/refresh/fp_cdp2.png`): every new label fits its box.

**RES and LPSTB**: the Hitachi data sheet (`cache/ds/p-08.png`, "Reset (RES)") says "RES has capability
of reset function only when LPSTB is at Low level", which is what the trace has: `rst` = NOR(`lpstb_b`,
`res_b`), firm. It names no test mode. Added to `notes/operation.md`, "Reset from the pins", with the
belief (not traced, not in this data sheet) that RES low with LPSTB high is a test mode, and where to
look: the loads of the two buffered pins in the bottom-left logic.

## 2026-11-20 11:28  Handoffs: eof runs 15-23, cdp4 runs 2-3, cdp3 row A, tl3 run 12

Thirteen handoff files, thirteen pieces of work (Tom Seddon: `eof` runs 15-23, 2026-11-19 21:11 to
2026-11-20 07:51 +0000; Matt Godbolt: `tl3` run 12, `cdp4` runs 2 and 3, `cdp3` row A). Full extraction
after them 2,451 nets, 4,560 transistors, 0 errors, 0 warnings; 901 of 1,341 equations firm. Spot checks
of the overlays: `eof`'s clock latch and its unit of three pull-downs, `cdp4`'s NOR and one slice of its
comparator (`cache/scratch/refresh/spot_vw.png`, `spot_g174.png`, `spot_rst.png`, `spot_r15.png`).

What they establish (from the tracers' notes; marks as there):

- **The left-centre ripple counter's clock has its driver and its sources** (`eof` runs 15-18):
  `lc3_w9947` = NOT `eof_w15127`, one side of a set/reset latch in the bottom-centre logic's column B
  (`eof_w15127` = NOT(`eof_w15172` OR `eof_w15300`), `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR
  `eof_w15127` OR `rst_a`); marked for load ties, and AMB-043). The set is `eof_w15172` =
  NOR(`bc2_w14955`, `bc2_w15000`) (firm), from `bc2`'s latch unit a; the clear needs `ck_out` (firm join
  onto `trunks`' `ck_out #1`) and `bc2`'s latch unit b's lower node (firm join). What the two `bc2`
  latches store is open.
- **Two latches in series on `ck_out`'s metal** (`eof` runs 19-21; 29 transistors): copies of `tl1`'s
  latch under the rail x 8686-8731 with an inverter between, the second open while `ck_out` is high, the
  first while `eof_w16040` is high (not followed; believed the opposite clock level), both cleared by
  `rst_a`; an inverter and a NOR on the second latch's outputs. **The inverter's output is `bc1_g6_in`**
  (run 22; through three uncertain stretches of a thin metal: an alias), and the NOR's output gates a
  unit of three wide pull-downs under column A's rail (run 23; its east side is read, not drawn).
- **The six large cells are R14's latch under a comparator** (`cdp3` row A, 91 transistors, firm): line g
  (`cdp3_g_c#`) is compared with R14, match line `g_eq_r14`. **`cdp4`'s row R1 upper is the comparator of
  the eight bus lines with R15** (run 3, 65 transistors, firm), match line `bus_eq_r15`. The NAND beside
  `cdp3`'s row C takes both: NOT((`cdp4_bus_s#` = R15) AND (`cdp3_g_c#` = R14)). Believed: the cursor
  match, active low; where its output goes rests on an uncertain box.
- **`cdp4_rst` = NOR of six select rows** (`cdp4` run 2, 7 transistors, firm): four are the read selects
  of R14-R17; two are open joins (`rsel13_buf`, `rsel12_buf`) through `busl`'s region.
- `tl3` (run 12; done): four rows drawn through the strip; three step-logic gates have all inputs
  identified. **`ck_out` has five loads and no driver**: a queue row now (`tl4` (continue)).

Applied: master list rows `eof`, `busl`, `cdp2`, `cdp3`, `cdp4` (wave and continue rows), `tl1`-`tl6`,
`bc1` (continue), `bc2`-`bc4`, `trunks` (continue); the row `tl3` (continue) is replaced by `tl4`
(continue), the search for `ck_out`'s driver; two open joins added to the table. **Re-read list**:
R46 (bands between gate rows in an open gap drawn as field from colour: the latch units of `tl1`'s build),
R47 (pad joins accepted across a "dim metal" stretch: `tl2`-`tl4`), R48 (`cdp4`'s three strobe polys are
probably serpentines; geometry), R49 (`eof`'s own bands of AMB-043, to be measured with a control); R4, R17
and R44 extended. **Guide**: trap 38 (new: a band between gate rows in an open gap is not classed by
colour, nor from one row), additions to traps 2 (residue strips between close tracks), 16 ("dim is not a
colour"), 19 (a metal half over a poly column fails the metal test) and 33 (two metals end to end on one
track position). **Ambiguities**: AMB-038 resolved as (a); AMB-042 resolved as (a) (the clock's driver is
not the reset); AMB-039 annotated; AMB-043 new. Corrections sections in eleven block notes. Floor plan:
the coarse block of `cdp4`'s corner gate group removed, and the two "R14's cells" blocks that `cdp3`'s new
fragment lines replace. `trace/cdp3.txt`: fourteen uncertain metal pieces at y 11048-11200 removed
(`cdp4` draws the same metals firm; `tools/sameconn.py`: connections identical; 1,134 uncertain items).

**A shared tool changed**: `tools/rename.py` leaves records of renames as written (journal lines with an
arrow, lines that say "former name" or "old name", and pairs already in the glossary's Former names).
`eof` run 15 reported that the catch-up commands of 2026-11-19 23:27, run in a branch after merging main,
rewrote 240 places in main's own records; run now on main they change nothing.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 3 open joins, 732 floor-plan blocks.
Coverage: 68.7% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-20 11:42  Refresh

Eleventh refresh, after the thirteen handoffs of this morning. Renames in four batches, each checked with
`tools/names.py compare` ("only names changed"), `tools/signals.py` (0 outside the glossary) and
`signals.py --docs` (no former names):

- `eof_w15350` -> `ck_out`, `eof_w15390` -> `bc2_w15607` (`eof` runs 17-18, firm joins)
- `tl2_w3722` -> `tl5_w4937`, `rcs_g3245` -> `tl5_w2722`, `tl1_w3678` -> `tl4_w4590`, `tl1_w2857` -> `rcs_mn3852` (`tl3` run 12, no uncertain item on the joins)
- `cdp4_in8b_s0` -> `cdp3_bl_c0`, `cdp4_in8b_s1` -> `cdp3_bl_c1`, `cdp4_in8b_s2` -> `cdp3_bl_c2`, `cdp4_in8b_s3` -> `cdp3_bl_c3`, `cdp4_in8b_s4` -> `cdp3_bl_c4`, `cdp4_in8b_s5` -> `cdp3_bl_c5`, `cdp4_in8b_s6` -> `cdp3_bl_c6`, `cdp4_in8b_s7` -> `cdp3_bl_c7` (`cdp4` run 3: single metals)
- `cdp3_k_b` -> `bus_eq_r15`, `cdp3_k_c` -> `g_eq_r14` (the match lines of the two comparators, firm; proposed by the tracer)

On the last pair: each is named for what is traced (equal to R15, equal to R14); "bus" and "g" stand for
the compared lines, which are not identified. If they turn out to be the memory address the names can
become the address counter's. **Left on purpose** (the master list's `rename` row): `bc1_g6_in` /
`bc1_g6_in` (joined through three uncertain stretches; trap 17); `cdp3_f_c#` / `cdp4_a_s#` (a cell's
own pin name from a template); the latch nodes of R12-R17 (no `r14_b#_q` yet: which data bit each column
is has not been traced, and whether the bit lines are `db_b#` is open above y 8040); the two new open
joins `rsel13_buf`, `rsel12_buf` (`busl`); the ripple counter's clock `lc3_w9947` and the `eof_w#`
nodes behind it (what the counter is for is not established). The glossary row `rcs_g#` is removed (no
net matches it); rows for `bus_eq_r15` / `g_eq_r14` and `db_b7` rewritten. About forty sentences that
the renames made circular were reworded to name the old wire by its former owner.

**Branches in flight** (`eof`, tom-seddon; `busl`): after merging main, run in the branch (it now leaves
main's records alone: `tools/rename.py` was changed this morning):

```
tools/rename.py eof_w15350 ck_out eof_w15390 bc2_w15607 tl2_w3722 tl5_w4937 rcs_g3245 tl5_w2722 tl1_w3678 tl4_w4590 tl1_w2857 rcs_mn3852 cdp4_in8b_s0 cdp3_bl_c0 cdp4_in8b_s1 cdp3_bl_c1 cdp4_in8b_s2 cdp3_bl_c2 cdp4_in8b_s3 cdp3_bl_c3 cdp4_in8b_s4 cdp3_bl_c4 cdp4_in8b_s5 cdp3_bl_c5 cdp4_in8b_s6 cdp3_bl_c6 cdp4_in8b_s7 cdp3_bl_c7 cdp3_k_b bus_eq_r15 cdp3_k_c g_eq_r14    # pairs: old -> new
```

**`operation.md`** (eleventh): header (2,451 nets, 4,560 transistors; 901 of 1,341 equations firm; no
equation changed status against the baseline taken before the renames). The tracers had written their own
rows (the ripple clock's latch and what follows it, the two comparators, `cdp4_rst`, `tl3`'s four joins).
Changed here: the short answers (a sixth counter with a marked clock; the R14 and R15 matches meet in a
NAND), three "open" lists that named signals since found (`rcs_mn3852`, `tl5_w4937`, `rc_l3`, the
clock latch's three inputs), row H is R13, row A is R14's latch row, the Comparators section (R14 and R15
found; R11, R12, R13 not), "Not established at all" on the cursor. AMB-001 to AMB-043; R1-R49.

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 3 open joins (old name `ck_a_u`,
`rsel12_buf`, `rsel13_buf`), 733 floor-plan blocks (the NAND beside `cdp3`'s row C relabelled; one
route of `eof` split in two because its label covered the bottom-centre logic; looked at
`cache/scratch/refresh/fp_cdp34.png`, `fp_bc2.png`). Coverage: 68.7% traced; in some package region
99.9%; untraced and in no Queue row 0.4%.

## 2026-11-20 13:24  RES low with LPSTB high: `bl0` traced, merged and applied; `eof` run 24 applied

The user asked which block would show what the chip does while RES is low and LPSTB is high, and for it
to be traced next. It is `bl0`: the gate group between the left bus field and the bottom-left logic that
both buffered pins reach. The coordinating session put it at the top of the queue (93684dd), claimed it
and traced it (branch `bl0`, four pieces, 13 transistors, no uncertain item; merged ef7f510 through the
gate; claim released).

**What is traced** (`notes/blocks/bl0.md`; `notes/operation.md`, "RES low with LPSTB high"):

- `lpstb_nres` = NOR(NOT `lpstb_b`, `res_b`): high only while LPSTB is high and RES is low, the one case
  in which RES is low and the reset NOR gives no reset.
- Its one load is in the left column of the memory address counter, at the gap between rows s6 and s7,
  3,300 px away by a poly row, a track x 4867 and a poly row y 14436 across the whole left array:
  `bl0_w14308` = NOT(`larr_l0_g0` OR `lpstb_nres`); `larr_cin_s7` = NOT `bl0_w14308`; and
  `bl0_w14308` gates a pull-down on `larr_l0_g1` (the carry into s10). All three are joined to
  `larr`'s nets by drawn geometry.
- So while RES is low and LPSTB is high the carry into row s7 is forced on: the counter's upper seven rows
  count on every step whatever the lower seven hold. That this is the family's test mode is believed.
- Both pin lines go on from the gate group to pads (6882,16170), (6928,16217) and further south: not
  followed (the master list's `bl0` row, next step 1).

**Review.** Round 1 (pieces `pin`, `g1`): one finding that changes a connection, confirmed: the row
y 14105-14122 drawn as poly is a diffusion wire, one piece with `larr_l0_g0`'s contact box and joined to
the NOR's gate by a buried contact. Round 2 (the fix and the new pieces `s7`, `pe`): two geometry-only
findings, fixed, connections identical. **Re-read list**: R50 (new: long rows drawn as poly through rail
fields without an open stretch read; first `larr`'s gap rows), R49 extended (`tools/eof_band.py`).
**Guide**: trap 39 (new: a long row under rails is not poly because it is pale there); trap 38 extended
(from `eof` run 24: the band's own rows only; a poly's colour in the open does not class what lies under
it).

**`eof` run 24** (Tom Seddon, merged 4872929, claim kept): the unit that `eof_w17168` gates is whole,
`disptmg_drv_in` = NOR(`eof_w17338`, `eof_w17168`, `eof_w17472`) (firm), a driver whose output is drawn to a
pad (8467,17603); the block's Ambiguity 85 resolved (a field island: two nets). The label of the node
below the bar is dropped: `eof_w17552` -> `eof_w17362` (glossary's Former names; the master list's row;
one comment in `trace/eof.txt` reworded to say "former name"). Its next step, the output's thin metal
south and west towards `cudisp_drv_in`, is in the `eof` row.

Corrections sections in `larr`, `busl` and `trunks` notes. `out/` rebuilt: 2,455 nets, 4,574
transistors, 0 errors, 0 warnings, 0 names outside the glossary, 3 open joins, 738 floor-plan blocks.
Coverage: 69.1% traced; in some package region 99.9%; untraced and in no Queue row 0.4%. Spot checks:
`cache/scratch/refresh/bl0_check.png`, `eof_g174e.png`. Not done here: the refresh (the header counts of
`notes/operation.md` are the eleventh refresh's).

## 2026-11-20 15:18  Handoffs: `bl0` run 2, `eof` runs 25-26, `busl` runs 8-9

Five handoff files (Matt Godbolt: `bl0` run 2, merged 4c432de; Tom Seddon: `eof` runs 25 and 26, merged
a85229b and d3e9ceb, claim kept; richtw1's other session: `busl` runs 8 and 9, merged 5f91aa5 and 1aac536,
claim kept). Full extraction after them 2,453 nets, 4,579 transistors, 0 errors, 0 warnings; 909 of 1,349
equations firm; 96 nets joined only through uncertain items (1,134 items). Spot checks of the overlays:
`bl0`'s gate under the rail x 7292-7342, `eof`'s end pad (6322,18472), `busl`'s two taps and its pad
(4909,15087) (`cache/scratch/refresh/h_bl0_gate.png`, `h_eof_end.png`, `h_busl_taps.png`,
`h_busl_4909.png`): the drawn shapes lie on the features.

What they establish (from the tracers' notes; marks as there):

- **Where RES and LPSTB end** (`bl0` run 2; 5 transistors, firm): both buffered pin lines run on south
  and east to one gate in the bottom-centre logic, `bl0_w17085` = NOT(`lpstb_b` AND `res_b`), inverted
  once: `bl0_w17210` = `lpstb_b` AND `res_b`, the light pen strobe passed only while RES is high. So
  `res_b` has three uses and no more (`lc1`'s reset NOR, `lpstb_nres`, this gate). The loads of
  `bl0_w17210` are not traced (believed the light pen register's latch strobe).
- **R12 and R13 are read through `cdp3`'s rows E and F** (`busl` run 8; wiring, firm): `rsel12_buf` and
  `rsel13_buf` are drawn up the left bus field on one metal each to the rows' read gates, and each has
  one tap into `cdp4`'s corner NOR, so **`cdp4_rst` = NOR of the six read selects R12-R17** (firm). The
  two open joins of that NOR are closed (one is left, old name `ck_a_u`).
- **A fourth copy of the reset** (`busl` run 9; firm): `rst_n` runs from `lc3` down the west edge of
  the left bus field (the track x 4909) to `bl0`'s wide inverter: `rst_ma` = NOT `rst_n`. Its loads
  are open. `lc3`'s six diagonals are six through lines out of the field at y 15000 (no tap), and
  `eof_w16213` has a second branch down the track x 4822.
- **The end-of-frame lead group's NOR driver output is not CUDISP's by this route** (`eof` runs 25-26;
  wiring, firm): `disptmg_drv_in` is drawn 840 px south and 2,150 px west, the last 1,060 px on the bottom bus line y 18473,
  to the line's end pad (6322,18472) and 60 px of its poly row; it passes `cudisp_drv_in`'s label by
  1,400 px with no tap. No load reached yet; the row goes on west into the bottom-left logic.

Applied: master list rows `bl0` (run 2; next step 1 is now the loads of `bl0_w17210`; step 4 reworded,
the source being found; the seven tracks arriving from `busl`), `eof`, `busl` (status to run 9, the
registers step done, a new Next), `cdp4` (continue), `bc2`-`bc4` (the gate column under the rail
x 7292-7342 is in `bc3`'s region, two of its units drawn by `bl0`), `bl1`/`bl2` and `busb` (what
arrives and what was seen beside `eof`'s wire), the `rename` row (three renames wait for the refresh);
the Open joins row of the two read selects removed. **Ambiguities**: AMB-039 resolved as (a), a plain
crossing (the row y 13744 has its own driver, `rsel13_buf`); AMB-044 new (the track of `rsel12_buf`
over the row y 13375 at (6452,13372-13389): the same kind, assumed a plain crossing, no `?` item).
**Re-read list**: nothing new (`eof` run 26 met trap 39 once more, in a comment only: a column under a
thin metal called poly from its colour is a diffusion wire; nothing drawn was affected). Corrections
sections in `regs`, `cdp3`, `cdp4`, `bl0`, `lc3`, `bc3` and `busl` notes. `notes/operation.md`: the
tracers had written their own passages; here only the place of the fourth reset copy's bullet (last in
the list, with the sentence above it reworded) and the register's range. Floor plan: no coarse block is
replaced; the left bus field's line says fourteen pieces.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join, 748 floor-plan blocks.
Coverage: 69.4% traced; in some package region 99.9%; untraced and in no Queue row 0.4%. Not done here:
the refresh (three renames wait, in the master list's `rename` row; the header counts of
`notes/operation.md` are the eleventh refresh's).

## 2026-11-20 21:48  Handoffs: `bl0` runs 3-11, `tl4` runs 11-12, `cdp3` west logic, `eof` run 27, `busl` runs 10-13

Eighteen handoff files (Matt Godbolt: `bl0` runs 3-11, merged b3720ed to 7d797fe, claim released; `tl4`
runs 11-12, merged f4d4451, released; `cdp3`, three handoffs, merged 503941e, c29da4f, 740bfe3, released;
Tom Seddon: `eof` run 27, merged 81638e2, claim kept; richtw1's other session: `busl` runs 10-13, merged
384bd6a, c4e8d5c, 1c4c1b5, b13d34a, claim kept). Full extraction after them 2,455 nets, 4,594
transistors, 0 errors, 0 warnings; 914 of 1,354 equations firm; 96 nets joined only through uncertain
items (1,135 items). Spot checks of the overlays: `bl0`'s cross-coupled pair, `eof`'s wire into the
DISPTMG driver, `cdp3`'s clock inverter, `tl4`'s join onto `eof`'s row of the clock
(`cache/scratch/refresh/h3_flag.png`, `h3_disptmg.png`, `h3_ckinv.png`, `h3_ckjoin.png`): the drawn
shapes lie on the features.

What they establish (from the tracers' notes; marks as there):

- **The net with five loads and no driver is the clock** (`tl4` runs 11-12; wiring, firm): the enable
  of `tl3`'s latch A, the gate line of `tc2`'s latch and the enable of `lc1`'s latch D are one net, and
  it is `ck_out`: from the foot of the left bus field through the bottom-centre logic onto the row
  `eof` draws west of its pad (8424,17908). A branch reaches `bc3`'s pad (7840,17648). Eleven equations
  change the name of one input.
- **A clock inverter beside `cdp3`'s gate column** (`cdp3`; 4 transistors, firm): `clk_lc` = NOT
  `ck_out`, the enable of `lc2`'s latch C and the input of U1 (`cdp3_w8063`, a buffered `ck_out` into
  the cluster beside row A). **R14 is written from D5-D0**: `cdp3`'s six bit lines are `cdp2`'s bus
  lines. The cluster beside row A (about 14 transistors) is not in the trace: AMB-047.
- **DISPTMG's driver input is traced** (`eof` run 27; wiring, firm): `disptmg_drv_in` =
  NOR(`eof_w17338`, `eof_w17168`, `eof_w17472`), so DISPTMG = `eof_w17338` OR `eof_w17168` OR
  `eof_w17472`. One term is the second of two latches in series on `ck_out` (marked). What the terms
  mean is not traced.
- **A light pen flag** (`bl0` runs 3-6; 11 transistors, firm): the strobe gated by RES sets a
  cross-coupled pair, `lp_flag`; it is cleared by `rst` (a line from north of the left bus
  field) or, with the strobe low, by `lp_q3` (from `bc1`'s gate group). Its load is a unit of
  `bc3`'s gate column, undrawn. Believed: it times the latching of R16/R17.
- **The fourth reset copy crosses the left array** (`bl0` run 7; firm to the pad): `rst_ma` runs
  through Gap 2 to a pad on the thin metal between the left column's rails; believed `mal`'s force
  line (a tab to `rst_ma` seen; the thin metal is at the photos' limit and not drawn).
- **Nine tracks of the left bus field on south** (`bl0` runs 8-11): `rst_n`'s other ends, `clk_w`,
  `rcs_mv`, `mac7`, `eof_w16213`'s second branch, and `lc3`'s six through lines, which enter
  the left array as six diffusion wires about 478 px apart.
- **The left bus field's staircase bundle is complete, fourteen lines** (`busl` runs 10-13; wiring):
  `rcs_mv` leaves the top-left logic and runs down the whole field; `tc2_r5718`, `lc1_w7780` (latch
  D's data) and `rc_l3` (the input of `rcs_u3288`'s NOR) each run 9,000-11,000 px to the foot rows
  of the bottom-centre bus with no tap; five more lines whose ends are not identified
  (`r8_b4_q`, `r8_b5_q`, `cur_eq_q_n`, `r8_b7_q`, `r8_b6_q`).

**A correction to the trace by the coordinator** (proposed by `busl` run 11): `db_b7`'s metal x 7835
was drawn from the contact pad (7835,8862) south; both metal shots show no metal there between y 8880
and y 9160 (`cache/scratch/refresh/h_k_a.png`): the pad's metal goes north, and `db_b7` starts at its
contact (7833,9165). `trace/cdp3.txt`: the metal starts at y 9150, the `?P` of the row y 8864 is
lengthened 8 px west onto `busl`'s row (`cur_eq_q_n`, still through an uncertain stretch), a 76 px
stub of the pad's metal north is drawn. `tools/sameconn.py HEAD`: connections identical (no transistor
is on either net there). One comment in `trace/eof.txt` corrected (five polys, not ten).

Applied: master list rows `bl0` (mostly done; what is left is in other rows), `eof`, `busl` (status to
run 13, a new Next), `tl4` (continue) (done), `cdp3` and `cdp3` (continue), `cdp2` (continue),
`bc1` (continue) (five leads into its gate group; fourteen rows at x 7550; it does not hold the clock's
driver), `bc2`-`bc4`, `bl1`/`bl2`, `busb`, `larr` (continue), `lc1`-`lc3`, `tl1`-`tl6`, `tc2`, and
the `rename` row (what waits for the refresh). **Re-read list**: R26 extended (every thin metal joined
through a pad on the follower's word with `--gap` above the default: `bl0` run 3's reviewer found one,
taken out before the merge). **Guide**: trap 30 extended twice (a large `--gap` passes over a real
break beside a pad; a staircase whose arms lie on poly rows is not read from the follower's corners),
trap 2 extended (a dark bar in a gap between two metals is a crossing diffusion or two edges meeting:
a control in the same gap first). **Ambiguities**: AMB-045 (`cur_eq_q_n`'s track over `rsel13_buf`'s
row), AMB-046 (the row y 8863 under `cdp3`'s rail, with the correction of `db_b7`), AMB-047 (the
cluster beside `cdp3`'s row A); AMB-039 and AMB-044 annotated. Corrections sections in the notes of
`bc3`, `busl`, `mal`, `bl0`, `cdp2`, `cdp3`, `lc1`, `lc2`, `eof`, `eofw`, `tl1`, `tl2`, `tl3`, `tl5`,
`tl6`, `tc2`, `pads`; glossary rows `db_b7` and `mal_frc_m#`. Floor plan: no coarse block is
replaced; the left bus field's line says twenty-three pieces.

**A slip reported by a tracer** (`cdp3`, second handoff): main carried one extraction warning for about
three minutes (commit 95bbae7 pushed although the gate had printed FAIL: the push was chained after
`tail`, whose exit status hid the gate's); corrected by the next commit.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 786
floor-plan blocks. Coverage: 70.1% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. The refresh follows.

## 2026-11-20 22:08  Refresh

Twelfth refresh, after the eighteen handoffs of this evening. Renames in two batches, each checked with
`tools/names.py compare` ("only names changed"), `tools/signals.py` (0 outside the glossary) and
`signals.py --docs` (no former names):

- `tc2_sr_g` -> `ck_out`, `tl4_w4590` -> `ck_out`, `bc3_w17646` -> `ck_out` (`tl4` runs 11-12: three firm joins; the gate line of the latches of the top-left, top-centre and left-centre logic is the buffered clock)
- `cdp3_bl_c2` -> `db_b5` (`cdp3`: one metal with `cdp2`'s bus line); `cdp3_w7996` -> `lc2_w8646` (`cdp3`, piece `ckb`); `eof_w17362` -> `disptmg_drv_in` (`eof` run 27); `bl0_w15088` -> `rst_n` (`busl` run 9); `rsel12_buf_u` -> `rsel12_buf`, `cdp3_gate_e` -> `rsel12_buf`, `rsel13_buf_u` -> `rsel13_buf`, `cdp3_gate_f` -> `rsel13_buf` (`busl` run 8; the last three sets waited since this afternoon)

One open join is left (old name `ck_a_u`). **Left on purpose** (the master list's `rename` row): `cdp3_bl_c3`..`c7`.
Each is one firm metal with `cdp2`'s column lines `db_b4`..`s7_bus`, and those meet
`db_b4`..`db_b0` only through the narrow necks of AMB-019 (trap 17), so they join the column names
that already wait for that item; a rename onto another placeholder would have to be undone. `cdp3`'s
tracer proposed all six onto `db_b#`: only c2's join is free of an uncertain item. Also left:
`cdp3_bl_c1`, `db_b7` (not followed north); `bc1_g6_in` / the wire `eof` called w17040 and `bc1_ld_a` / `cdp4_ld` (old name)
(through uncertain stretches); the template pin names; the `eof_w#` terms of DISPTMG's NOR and the
light pen flag `lp_flag` with its clears (function not established). Glossary: the rows of
`ck_out` (rewritten: the whole route of the clock to the latches), `tl3_w3373`, `hsw_eq_r3` at
`tc2`'s latch (the row that was the gate line's), `bl0_w#`, `cdp3_w#`, `cdp3_bl_c#` and the two
rows of the R12/R13 read selects. About sixty sentences that the renames made circular or false
("the driver is not found") were reworded; nine and twenty-nine of them rebuilt from the committed
text with the old wire named by its former owner.

**Branches in flight** (`eof`, tom-seddon; `busl`): after merging main, run in the branch:

```
tools/rename.py tc2_sr_g ck_out tl4_w4590 ck_out bc3_w17646 ck_out cdp3_bl_c2 db_b5 cdp3_w7996 lc2_w8646 eof_w17362 disptmg_drv_in bl0_w15088 rst_n rsel12_buf_u rsel12_buf cdp3_gate_e rsel12_buf rsel13_buf_u rsel13_buf cdp3_gate_f rsel13_buf    # pairs: old -> new
```

**`operation.md`** (twelfth): header (2,455 nets, 4,594 transistors; 914 of 1,354 equations firm; no
equation changed status against the baseline taken before the renames). The tracers had written the
DISPTMG section, the light pen flag and the clock's second inverter. Changed here: the short answer
(DISPTMG is the OR of three signals, none yet traced to a comparator); the row on `ck_out` (the gate
line of the latches is the clock) and six rows and lists that still said its driver was open; latch D
is open while CLK is low and its data `lc1_w7780` runs down the left bus field; `rcs_mv`,
`rc_l3` and `tc2_r5589` leave for the bottom-centre logic (firm wires, loads open); the fourth
reset copy's route across the left array (believed the MA cells' force line); R14's data lines (firm
for bit 5, marked for bits 4-0); "Not established at all" on the light pen. AMB-001 to AMB-047; R1-R50.

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join, 789 floor-plan
blocks (two of `bl0`'s routes split because their labels covered the bottom-centre logic; `eof`'s
three routes named for DISPTMG; `cdp3`'s read gates of R12 and R13 no longer marked "?"; looked at
`cache/scratch/refresh/fp12_bl2.png`, `fp12_nw.png`). Coverage: 70.1% traced; in some package region
99.9%; untraced and in no Queue row 0.4%.

## 2026-11-20 23:00  Handoff: `bl0` run 12, six more lines into the left array; a tracer loop

The user set a loop going in the coordinating session (2026-11-20, minutes before the first claim): one fresh Fable 5.2 agent at
high effort per package, each following `/trace6845` for the first free Queue row, the next started
when the last has handed off and its handoff is applied. The first took `bl0` (run 12; claimed 22:17,
merged 8342270 at 22:55, claim released). The machine's `gh` login is `waitingforvsync`, so the loop's
claims carry that name, like the `busl` session's; `costs/richtw1.json` is shared with that session.

One handoff file. Full extraction after it 2,462 nets, 4,594 transistors, 0 errors, 0 warnings; 914 of
1,354 equations firm; 96 nets joined only through uncertain items (1,135 items): wiring only, seven new
nets, no transistor, no uncertain item. Spot checks of the overlays: the six-line bundle's staircases and
three of its pads at x 5050-5800, y 15450-16100, and `h_eq_r1_n`'s end pad (8272,17821)
(`cache/scratch/refresh/h4_t6.png`, `h4_m7144.png`): the drawn shapes lie on the features.

What it establishes (from the tracer's notes; marks as there):

- **Six more lines into the left array's six lower rows** (piece `t6`; wiring, firm): what the master
  list had as "one undrawn metal on `rst_n`'s row" is the first of six thin metals that cross y 15000 at
  x 5496-5714; each steps west and ends on a pad whose poly row runs west into one lower row of the array
  (`mac8`, `mac9`, `mac10`, `mac11`, `mac12`, `mac13`). **Believed,
  not traced**: they are `mac8`..`mac13`, the six lines compared with R14: the follower runs
  each track north to the y of one of `bc1`'s six poly lines; the stretch (x 5490-7000, y 14080-15000)
  is `busl`'s and undrawn. If so the left array's fourteen rows take `mac0`..`mac7` and
  `mac8`..`mac13`, the fourteen lines that R15 and R14 are compared with.
- **`h_eq_r1_n`** (piece `m7144`; wiring, firm): the thin metal x 7144 is one wire from `bc1`'s gate
  group (port (7260,15566)) to a pad (8272,17821) and a poly row on east into `bc3` (port
  (8360,17821)); no transistor, no branch, both ends open.

One review round (round 14, both pieces, 34 images): no findings.

Applied: master list rows `bl0` (done as far as the package reaches; nothing of its own left), `busl`
(the six tracks north of y 15000, to draw and join), `larr` (continue), `bc1` (continue), `bc2`-`bc4`,
`bl1`/`bl2`. **Re-read list**: nothing new. **Ambiguities**: none. Corrections sections in the notes of
`busl`, `bc1` and `tl4`. `notes/operation.md`: unchanged (nothing about clocks, resets, comparators
or outputs changes; the six lines' identity is believed only). Floor plan: no coarse block is replaced;
`floorplan.d/bl0.txt` has five more route lines, whose labels were not looked at.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 794
floor-plan blocks. Coverage: 70.3% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (the header counts of `notes/operation.md` are the twelfth refresh's).

## 2026-11-20 23:48  Handoff: `regs` run 4, the seventh row's wire is a reset copy

The loop's second tracer (a fresh Fable 5.2 agent, high effort) took `regs`, the first free Queue row
with work in its own region (`tlb` has none left): claimed 23:05, merged ffe5906 at 23:44, claim
released. One handoff file. Full extraction after it 2,462 nets, 4,594 transistors, 0 errors,
0 warnings; 914 of 1,354 equations firm; 96 nets joined only through uncertain items (1,135 items): no
count changes, the wire lies on a net that exists. Spot checks of the overlays: the wire's west end
(the corner (5845,16713), the pad (5909,16800), the band under the rail x 6008-6055) and its east end
(the diagonal, the pad (10484,17994), the track x 10485) (`cache/scratch/refresh/h5_w8450_w.png`,
`h5_w8450_e.png`): the drawn shapes lie on the features.

What it establishes (from the tracer's notes; marks as there):

- **The "seventh row's wire" on the bottom bus is `eof_w16213`, a reset copy, not a register's wire**
  (piece `w8450`; wiring, firm: thirteen pads, six poly links, no uncertain item): from `bl0`'s port
  (4930,16713) through the bottom-left logic, where it ends as a band under the rail x 6008-6055
  (believed the gate of one pull-down; the unit is not traced), and from a pad on that row by the
  track x 6408 and the bottom bus row y 18125 to the thin track x 10485 beside the bottom-centre
  logic's east gate column, drawn north to y 17760. Its loads there are open.
- The earlier reading of that row ("north on x 6711, `bd1_n2`'s track") was the follower jumping
  8-10 px of bare ground from the row's end pad (trap 30; R26 has the method; it was in notes only).

One review round (round 5): no finding that changes a connection; three geometry or notes findings
fixed (`tools/sameconn.py`: connections identical). **Not reached**: the ninth row y 17648, claimed in
this run; it stays in the `regs` row.

Applied: master list rows `regs` (run 4; what is left), `bc2`-`bc4` (the track x 10485 and its
loads), `bl1`/`bl2` (the pull-down under the rail x 6008-6055). **Re-read list**: nothing new.
**Ambiguities**: none. Corrections section in `bl0`'s notes; the glossary's row `lc2_w#` says where the
second branch goes. `notes/operation.md`: the tracer's paragraph after "Reset from the pins" stands.
Floor plan: the tracer's one route box covered the bottom-centre logic and is split in four
(`floorplan.d/regs.txt`), as it proposed; the labels were not looked at. A new package tool,
`tools/regs_polyy.py`.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 798
floor-plan blocks. Coverage: 70.4% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh. Next in the loop, at the user's word (2026-11-20 23:38): `busl`,
continued on its own branch by the loop's tracer.

## 2026-11-21 00:39  Handoff: `busl` run 14, R14's six compared lines reach the left array; the light pen flag is cleared by `rst`

The loop's third tracer (a fresh Fable 5.2 agent, high effort) continued `busl` on its branch, at the
user's word (the claim is the user's): run 14, two pieces, merged a2dc105 at 00:32, claim kept. One
handoff file. Full extraction after it 2,455 nets (seven joins: seven nets fewer), 4,594 transistors,
0 errors, 0 warnings; 914 of 1,354 equations firm; 96 nets joined only through uncertain items (1,135
items). Spot checks of the overlays: the six west end pads of piece `a6` (x 5757 / 5800, y 14092-14308)
and the poly hop of piece `xn` between the pads (7077,8495) and (7077,8755)
(`cache/scratch/refresh/h6_a6_pads.png`, `h6_xn_hop.png`): the drawn shapes lie on the features.

What it establishes (from the tracer's notes; marks as there):

- **The six lines compared with R14 reach the left array's six lower rows** (piece `a6`; wiring, firm,
  no uncertain item): each of `bc1`'s six poly lines `mac13`..`mac8` runs on west of x 7000 as one
  poly row under about thirty tracks, with no pad or tap, to an end pad, and by one of six nested Ls
  onto one of the six tracks that `bl0` run 12 drew from y 15000 south. What `bl0` believed from the
  follower is so, in that order: the wire `bl0` called w18081 = `mac13` .. the wire `bl0` called w15522 = `mac8`. So the
  left array's fourteen rows, north to south, carry `mac0`..`mac7` and `mac8`..`mac13`: the
  fourteen lines that R15 and R14 are compared with. **Believed, not traced**: the array's rows drive
  them (the memory address); no drawn end drives `cdp3_g_c#`.
- **The light pen flag is cleared by `rst` itself** (piece `xn`; wiring, firm): `rst`, the
  flag's clear, is `lc1`'s row of `rst` = NOR(`lpstb_b`, `res_b`), run on east to an end pad
  (7076,7388), south on the metal x 7078, through a poly hop and a diagonal onto the track x 6906. The
  extraction gives, firm: `lp_flag` = NOT((`bl0_w17337` AND `lp_q3`) OR `bl0_w17440` OR
  `rst`).

One review round (round 14 of the package, both pieces): no findings. The reviewer did not check
`a6`'s crossings one by one at 4x (3x and measured). Two readings are recorded in the notes without a
`?`: the pad (7077,8755) has a red centre, not a green hole, in the clean shot (taken as a contact:
ring and bright centre in both metal shots, the metal ends on it), and a greenish patch where
`clk_lc`'s metal crosses `rst`'s poly column (no contact).

Applied: master list rows `busl` (run 14; the two items done, the Next list), `larr` (continue) (the
six rows' names; the lines' driver to be found in the array), `bc1` (continue), `bl0`, and the
`rename` row (seven renames wait for the refresh: `bl0`'s w18081..w15522 onto `mac13`..`mac8`,
`busl`'s x6906 onto `rst`; aliases in `trace/busl.txt` until then). **Re-read list**: nothing new.
**Ambiguities**: none. Corrections sections in the notes of `bl0`, `lc1`, `bc1` and `eof`.
`notes/operation.md` and the glossary: the tracer's own edits stand (the fourteen lines; the flag's
clear). Floor plan: no coarse block is replaced; the left bus field's line says twenty-five pieces;
`floorplan.d/busl.txt` has five more lines, whose labels were not looked at.

Also on main since the last entry, not the loop's: Matt Godbolt's claim of `cdp2` (c6b3093) and his
change to the workflow, "the gate's result decides the push" (3ff2f92).

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 803
floor-plan blocks. Coverage: 70.4% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (seven renames wait).

## 2026-11-21 01:26  Handoffs: `busl` run 15, `cdp2` pieces `ga` and `gl`

Three handoff files (the loop's fourth tracer, a fresh Fable 5.2 agent at high effort: `busl` run 15,
merged f7b0f8e at 01:19, claim kept; Matt Godbolt: `cdp2` pieces `ga` and `gl`, merged 3cdd18c and
7e7cb96 on 2026-11-20 17:54 and 18:14 -0600, claim kept). Full extraction after them 2,456 nets, 4,599
transistors, 0 errors, 0 warnings; 915 of 1,356 equations firm; 97 nets joined only through uncertain
items (1,139 items). Spot checks of the overlays: the corner of `busl`'s four rows under `eof`'s metal
arms at x 6240-6540, y 7130-7350, and `cdp2`'s series gate at x 8190-8620, y 7150-7420
(`cache/scratch/refresh/h7_ca_corner.png`, `h7_cdp2_gl.png`): the drawn shapes lie on the features.

What they establish (from the tracers' notes; marks as there):

- **The main part of the left bus field has no undrawn row and no undrawn signal track** (`busl` run
  15): the Next list's "undrawn rows of the bands y 11850-12150 and below" were rows drawn before or
  since. Undrawn there: supply metals, the poly row y 10560 and the top band's ninth row, two spots not
  looked at.
- **Four wires from the top-left logic's sixth strip run the whole left bus field to the bottom-centre
  bus** (`busl` run 15, pieces `ca`-`cd`; wiring, firm in `busl`): the crossing field's rows y 7171,
  7214, 7258, 7300 run west under `eof`'s four metal arms (no contact) and turn north into four poly
  columns onto `tc2`'s and `tl6`'s poly ends: `r8_b5_q`, `r8_b4_q`, `r8_b7_q`, `r8_b6_q`
  are the wires on the foot rows y 14827, 14870, 14437, 14393. **Believed, not traced: four outputs of
  R8** (the skew bits would fit). Their top ends (x 6400-6750, y 2500-2630) would decide it: a task now
  in the `tcw` (continue) row.
- **`clk_w` is `clk_w`** (piece `xm`; firm in `busl`): the track ends on the east end pad of
  `lc3`'s crossing row 10. Neither end of the wire is identified.
- **`trunks`' line in the left bus field has no tap between y 8995 and y 15000** (R4, part done).
- **The logic left of `cdp2`'s rows B** (`cdp2`; 5 transistors): an inverter `tc1_ns3` = NOT
  `tc2_sr_q` (marked: two `?B`); a through line `rst_b` from the west to the pad (7878,8315), an
  input of the cluster beside `cdp3`'s row A (one `?M`); the lower of two series gates, `cdp2_w7272`
  = NOT(`cdp2_b_s7_x` AND `cdp2_w7344`) (firm), believed cross-coupled with the gate above it.

Reviews: `busl` round 15, no findings (every crossing read at 4x or 5x in the chip-2 metal shot and the
clean shot; chip 1's metal shot not by eye at the 64 column crossings). `cdp2` rounds 1-3: one finding
that changed connections in round 1 (two boxes drawn as metal contacts are buried contacts with the
metal passing over), fixed; the rest geometry.

Applied: master list rows `busl` (run 15; a new, short Next list: one more run could close the
package), `cdp2` (continue), `cdp3` (continue), `tcw` (continue) (the task on the four lines' top
ends), `bc1` (continue), `lc1`-`lc3`, `tl1`-`tl6`, `tc2`, `bl0`, `trunks` (continue), and the
`rename` row (five more renames wait, all onto names that are placeholders themselves). **Re-read
list**: R51 (new, proposed by `cdp2`'s tracer: a small box under a thin metal accepted as a contact
from the metal shots and the text map alone; first `cdp3`'s cluster beside row A); R4 part done for
the left bus field. **Guide**: trap 27 extended (a ring with a bright centre on a 20 px box under a
thin metal is not a contact; what a real one has). **Ambiguities**: AMB-047 annotated (the two boxes
are probably such pass-overs; the pad (7878,8315)'s line is `rst_b`). Corrections sections in the
notes of `lc3`, `bl0`, `tl6`, `tc2`, `eof`, `trunks` and `cdp3`. `notes/operation.md`: not changed
by the tracers or here (the four wires' identity is believed only; `cdp2`'s gates are not yet joined to
anything this page states). Floor plan: no coarse block is replaced; the left bus field's line says
thirty pieces; the new fragment lines' labels were not looked at.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 810
floor-plan blocks. Coverage: 70.4% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (twelve renames wait).

## 2026-11-21 02:23  Handoffs: `busl` run 16, `cdp2` pieces `gu` and `gh`

Three handoff files (the loop's fifth tracer, a fresh Fable 5.2 agent at high effort: `busl` run 16,
merged 2ddf89e at 02:14, claim kept; Matt Godbolt: `cdp2` pieces `gu` and `gh`, merged 2e8d6ef and
5d52ee6 on 2026-11-20 18:52 and 19:06 -0600, claim kept). Full extraction after them 2,457 nets, 4,603
transistors, 0 errors, 0 warnings; 915 of 1,358 equations firm; 98 nets joined only through uncertain
items (1,141 items). Spot checks of the overlays: the end pad (6188,6956) of `busl`'s piece `ha` with
its neighbours, and `cdp2`'s upper series gate at x 8230-8630, y 7050-7270
(`cache/scratch/refresh/h8_ha_pad.png`, `h8_cdp2_gu.png`): the drawn shapes lie on the features.

What they establish (from the tracers' notes; marks as there):

- **The data of `tl5`'s latch a is `rc_eq_r7`** (`busl` run 16, piece `ha`; wiring, firm): the third
  diagonal of `lc1`'s bundle, the row y 6953, the metal y 6957 and the track x 7035 are one wire from
  `tl5`'s poly end (5453,6350) onto `bw`'s pad (7031,7560), the line from the poly band H1 above the
  mid-right array's counters. What `rc_eq_r7` is at its other end is open.
- **The main part's supply metals** (`busl` run 16, pieces `va`, `vc`, `vb`): the wide metal
  x 4953-5018 is VCC, one metal with `lc3`'s two VCC metals; the wide metal over the foot rows is VSS
  from `cdp4`'s column-0 plate, not joined to `bc1`'s RL2.
- `rst_b` drawn west of `cdp2`'s port to an end pad (6146,6847) (it goes on west in `lc1`'s band);
  a new wire `rst_b`, neither end identified. Seven items of the old Next list read with nothing
  to draw (other packages' wires, or ghosts of a thin metal over field).
- **`cdp2`'s two series gates are a chain, not a pair** (pieces `gu`, `gh`; 4 transistors; correcting
  the entry of 01:26, which had them "believed cross-coupled"): `cdp2_w7272` = NOT(`cdp2_b_hl` AND
  `cdp2_b_s7_x`) (the comparator's row line and the comparator chain's output; marked: one `?B`) and
  `cdp2_w7092` = NOT(`cdp2_w7128` AND `cdp2_w7272`) (firm), whose output leaves north. The load of
  `cdp2_b_hl` is drawn, so that line extracts as a gate for the first time.

Reviews: `busl` round 16, no finding that changes a connection; three findings of completeness written
into notes (a row and a metal on west of `hb`'s pad, a plain crossing not listed, two thin metals drawn
by no package); four of `va`'s eight diffusion-row crossings were read by text only. `cdp2` rounds 4-6:
one finding that changed a connection in round 4 (a gate row drawn on `db_b5`, whose metal turns away
37 px short of the pad), fixed.

Applied: master list rows `busl` (run 16; the Next list is the northern part's leftovers, and the
package's northern region now starts at y 6400: the strip x 6450-7600, y 6400-6750 was in no Queue
row), `larr` (continue) (a thin track on its east boundary, x 4780, in no trace), `bl1`/`bl2`,
`bc1` (continue), `lc1`-`lc3`, `tl1`-`tl6`, `bw` (continue), `cdp4` (continue), `cdp2` (continue),
`wl`, and the `rename` row (three more wait: fifteen in all). **Re-read list**: R26 extended (proposed
by `cdp2`'s tracer: a pad joined to a track that runs toward it on the pad's own line, on the
follower's word or one off-centre profile). **Guide**: trap 30 extended (the same), trap 40 new
("nothing undrawn" holds only inside its cuts; a poly-colour mask of the chip-2 stripped shot takes a
thin metal's ghost for a row). **Ambiguities**: AMB-048 new (the tie of `cdp2_b_hl`'s load; adopted:
tied). Corrections sections in the notes of `bw`, `tl5`, `wl`, `lc1`, `lc3`, `cdp4`, `cdp2` and
`bc1`. `notes/operation.md`: the tracer's own change stands (latch a's data is `rc_eq_r7`). Floor plan:
no coarse block is replaced; the left bus field's line says thirty-six pieces; the new fragment
lines' labels were not looked at.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 820
floor-plan blocks. Coverage: 70.4% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (fifteen renames wait).

## 2026-11-21 10:40  The tracer loop stopped at the Fable limit; handoffs: `eof` runs 28-35, `cdp2` (`wn`, a join)

**The loop.** The coordinating session's loop (one fresh Fable 5.2 agent per package, 2026-11-20 22:15
to 2026-11-21 02:47) ran six tracers: `bl0` run 12, `regs` run 4, `busl` runs 14, 15 and 16 (merged,
applied above), and `busl` run 17, started at 02:23 and stopped at about 02:47 by the account's Fable
usage limit (it resets 2026-11-22 18:00 Europe/Madrid). Run 17 left one pushed commit on the branch `busl`
(71469a2, "draw line Q (`r10_b6_q`), `lc2_w9125`'s pad, row y 7432"), not reviewed and not merged, and
uncommitted changes in `../hd6845-trace-busl`; they are left as they are so the run can be resumed
(the master list's `busl` row says so). The user asked for the loop to stop at the limit. This entry and
the refresh after it are the coordinator's, on Opus 5.5 (coordination; no tracing).

Ten handoff files (Tom Seddon: `eof` runs 28-35, 2026-11-21 03:22 to 09:21 +0000, merged 519987d to
5f48624, claim kept; Matt Godbolt: `cdp2` piece `wn` and a join, merged 268252b and e745442 on
2026-11-20, claim released). Full extraction after them 2,472 nets, 4,644 transistors, 0 errors,
0 warnings; 917 of 1,370 equations firm; 103 nets joined only through uncertain items (1,176 items).
Spot checks of the overlays: the four units under `bc1`'s west gate column's rail (x 7160-7560,
y 15000-15900) and the neck of AMB-049 at 6x in both metal shots (`cache/scratch/refresh/h9_bc1col.png`,
`h9_neck.png`): the drawn shapes lie on the features; the neck is as ambiguous as the tracer says.

What they establish (from the tracers' notes; marks as there):

- **DISPTMG's terms reach two latch pairs in series** (`eof` runs 28-30). `eof_w17338` =
  NOR(`eof_w17124`, the wire `eof` called w17207) (marked); the wire `eof` called w17207 is `bc1`'s decode line `bc1_dec01_n`
  (marked: a `?M` neck, AMB-049); `eof_w17124` is a latch (a copy of `tl1`'s) enabled by `ck_out` (firm)
  whose data is a second latch copy fed from `bc1_g6_out`, i.e. column B's latch pair's value. So
  DISPTMG = (`eof_w16823` AND NOT `bc1_dec10_n`) OR (NOT `eof_w17124` AND NOT `bc1_dec01_n`) OR
  `eof_w17472`. **Believed, not traced**: the second term is the display enable one stage later,
  selected by `bc1`'s decode line 01: R8's DISPTMG skew.
- **The first latch of both pairs has one enable** (run 31, firm), `eof_w16040`, followed 9,000 px to
  seven ends, all gates; **its driver is not found** (believed: the clock level opposite to `ck_out`).
- **A chain of NORs under `bc1`'s west gate column** (runs 32-35; each marked by two ties, AMB-050):
  `eof_w15523` = NOR(`rcs_e4`, `eof_w16040`, `h_eq_r1_n`); `eof_w15262` = NOR(`lc1_w7780`,
  `rcs_mv`); `eof_w15128` = NOT `rst_n`; `eof_w15781` = NOR(`eof_w15523`, `eof_w15262`,
  `eof_w15128`). The row counter's step term and two of the wires that `busl` brought down the left
  bus field meet here. What the chain computes is open; `eof_w15781` gates two units further south.
- **`tc1_ns3` = NOT `tc2_sr_q`** (`cdp2`; marked): the inverter left of rows B drives `tc2`'s wire.

Applied: master list rows `eof` (runs 28-35; a new Next), `bc1` (continue), `bc2`-`bc4`, `bl0`,
`busl` (the meetings, and run 17's state), `cdp2` (continue) (claim released; what is left), `cdp1`
(continue), `tc2`, and the `rename` row (five more). **Re-read list**: nothing new. **Guide**: trap 18
extended (`railprof.py` calls field "diffusion" along a rail too; `eof` runs 32, 35). **Ambiguities**:
AMB-049 (the neck), AMB-050 (the column's ties). Corrections sections in the notes of `bc1`, `bc3`,
`bl0`, `busl`, `tla` and `tc2`. `notes/operation.md` and the glossary: the tracers' own edits stand
(DISPTMG's rows; the reset paragraph). Floor plan: no coarse block is replaced; `floorplan.d/eof.txt`'s
new lines were not looked at.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 834
floor-plan blocks. Coverage: 70.4% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. The refresh follows.

## 2026-11-21 11:00  Refresh

Thirteenth refresh (the coordinator, on Opus 5.5), after the handoffs since the twelfth: `bl0` run 12,
`regs` run 4, `busl` runs 14-16, `cdp2` (six pieces), `eof` runs 28-35. Renames in three batches, each
checked with `tools/names.py compare` ("only names changed"), `tools/signals.py` (0 outside the
glossary) and `signals.py --docs` (no former names). Only joins on nets that `tools/unsure.py` does not
list were renamed. Before each batch, the sentences that named both names were reworded to name the old
wire by its owner ("the wire `busl` called x6906 is `rst`"), so that the renames left none circular.

- bl0_w18081 -> cdp3_g_c2, bl0_w17603 -> cdp3_g_c3, bl0_w17126 -> cdp3_g_c4, bl0_w16649 -> cdp3_g_c5, bl0_w15999 -> cdp3_g_c6, bl0_w15522 -> cdp3_g_c7, busl_x6906 -> rst (`busl` run 14)
- busl_x6992 -> tc2_m6404, busl_x6949 -> tl6_p6187, busl_x6559 -> tl6_p6143 (`busl` run 15)
- tl5_w3461 -> wl_h1 (`busl` run 16), eof_w16778 -> ck_out (`eof` run 30), eof_w16172 -> eof_w16040 (`eof` run 31), cdp2_w7300 -> cdp2_b_s7_x (`cdp2`, piece `gu`)

**Left on purpose** (the master list's `rename` row): `clk_w` / `clk_w` and `r8_b6_q` /
`r8_b6_q` (`busl`'s joins are firm, but each net is joined elsewhere through uncertain items);
`cdp2_w7344` / `cdp2_b_hl` (AMB-048); the wire `cdp2` called w7065 / `tc1_ns3` (the two `?B` of `cdp2`'s piece
`ga`); the wire `eof` called w17207 / `bc1_dec01_n` (AMB-049); the node aliases of `bc1`'s west gate column (AMB-050);
`eof_w15128` (proposed `rst_d`, when its ties are accepted); and what the twelfth refresh left.
`names.py candidates` also lists `ar#` / `ar#_q`, `d#` / `d#_in` and the `_tab` names of the look-ahead
lines: the glossary gives the reason both names are kept (a cell's node, a pad's protected input, a
template's spare finger), as in earlier refreshes.

**Branches in flight** (`busl`, whose run 17 stopped at the Fable limit with work uncommitted in
`../hd6845-trace-busl`; `eof`, tom-seddon): after merging main, run in the branch:

```
tools/rename.py bl0_w18081 cdp3_g_c2 bl0_w17603 cdp3_g_c3 bl0_w17126 cdp3_g_c4 bl0_w16649 cdp3_g_c5 bl0_w15999 cdp3_g_c6 bl0_w15522 cdp3_g_c7 busl_x6906 rst busl_x6992 tc2_m6404 busl_x6949 tl6_p6187 busl_x6559 tl6_p6143 tl5_w3461 wl_h1 eof_w16778 ck_out eof_w16172 eof_w16040 cdp2_w7300 cdp2_b_s7_x    # pairs: old -> new
```

**`operation.md`** (thirteenth): header (2,472 nets, 4,644 transistors; 917 of 1,370 equations firm; no
equation changed status against the baseline taken before the renames). The tracers had written their own
rows (DISPTMG's inner NOR, the two latch pairs and the NOR chain under `bc1`'s rail; the light pen flag's
clear; the fourteen compared lines into the left array; `eof_w16213` across the bottom; latch a's data).
Changed here: the short answers (DISPTMG traced back through two latch pairs, marked; R9's match reaches
the bottom-centre logic through `rcs_e4`); "Not established at all" (the first latches' enable without a
driver, and the NOR chain); two "until the rename" remarks; AMB-001 to AMB-050, R1-R51. Not on the page:
`cdp2`'s gates left of rows B (`tc1_ns3` = NOT `tc2_sr_q`, the chain on `cdp2_b_hl`), whose
comparator and use are not identified.

**`out/`** rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 834
floor-plan blocks (looked at the bottom-centre logic and the left bus field's north part,
`cache/scratch/refresh/fp13_bc.png`, `fp13_busl.png`: numbered labels, no overlap). Coverage: 70.4%
traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-21 11:19  Floor plan: a sweep of the labels

At the user's request, every label of `floorplan.txt` and `floorplan.d/` was checked against what is now
established, and about 110 were renamed (commits 1a0292d and after; no coordinate changed). The rules
asked for: name a block by its function where the trace gives one; drop the datapath's row and channel
letters where the register is known; drop a '?' where the reading is now firm. What was done:

- **The 4-bit counter of the left array is the VSYNC width counter** (its outputs are compared with
  R3 bits 4-7, the vertical sync width, by `amr`'s firm joins); its clock generator, its L3 line's latch
  and driver in `tl4`, and four descriptions say so.
- The central datapath's registers by number: R12 (its read path is firm, so the '?' goes), R13, R14,
  R15, R16 and R17 as the light pen register's high and low parts, the cursor match (the NAND of the R14
  and R15 comparators), the NOR of the read selects R12-R17, the R16/R17 latch strobe in `bc1`; the
  left bus field's routes of R13's outputs and of the lines compared with R14 and R15.
- The top-left logic by the nets its blocks drive (from the extraction): the two R9-match latches and
  their enable, the step term `rcs_e4`, `rcs_e3`, the step condition latch and inverter, step input
  a2, the R5-match latch (latch A) and the latch that gates R5's match, latch C into `rcs_mv`, the
  clock inverters, `tl5`'s latches by their data and enables; the RA0 source select in `tc1`.
- The bottom-centre logic: DISPTMG's terms 1 and 2 and its two latch pairs, the NOR column under `bc1`'s
  rail by output; the left-centre ripple counter's five stages by the names of `notes/operation.md`.
- '?' removed from `eof`'s four routes of the latched R4 match (the 4,600 px between are drawn by
  `busl`'s piece `n2`), from the crossing field west of the datapath and from the diagonal fan.
- Three coarse blocks of `floorplan.txt` that fragments now replace were removed (strip 3's rows above
  y 2890, inverter U1, the gates below the column west of R14); "logic beside the large cells (row A)"
  is now the untraced gate cluster beside R14 (AMB-047, R51).
- Descriptions: R10 and R11 "not yet established" corrected (their write strobes, firm joins).
- `notes/operation.md`: one stale sentence corrected (the join of the latched R4 match up the left bus
  field "drawn by no one": `busl` has drawn it).

Kept as they are, for want of a function: the datapath's channels B, G and 2, `cdp1`'s rows D and E,
`larr`'s untraced columns, `tcw`'s gate column, the top-right gate rows, and the gate names of
`tc1`'s column (they already carry their equations). `eof` run 36 (merged during the sweep) added two
inverters on the NOR column's output; their labels were brought into line in the merge. Its handoff
is not applied yet. `out/` rebuilt: 2,474 nets, 4,648 transistors, 0 errors, 0 warnings, 833 floor-plan
blocks.

## 2026-11-21 18:59  Handoffs: `eof` runs 36-51, `cdp4` runs 4-15, `regs` runs 5-6, `cdp3`

Thirty-one handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing): Tom Seddon,
`eof` runs 36-49 (2026-11-21 10:17-21:16 +0000, merged 4c53c1a .. 964dc12, claim kept through them);
Kieran Connell's session, `eof` runs 50-51 (merged 3ef0a7a, 0e68afe, claim released) and `regs` runs 5-6
(merged 41e794f, c0cffa9; one of its three files, `regs-...-200605-c0cffa9`, repeated run 5's text by
mistake, as the run 6 file says, and was removed unused); Matt Godbolt, `cdp4` runs 4-15 (merged 7a4a3d8 ..
c44b6fd, claim released) and one item of `cdp3` (merged 0d349fe, claim released).
Full extraction after them 2,517 nets, 4,812 transistors, 0 errors, 0 warnings; 966 of 1,423 equations
firm; 109 nets joined only through uncertain items (1,212 items). Spot checks of the overlays (the drawn
shapes lie on the features): `regs`' inverter under `bd3`'s rail end at 2.5x in `metal` and `acid1b`
(`cache/scratch/refresh/h10_regs_inv.png`), and row s1 of the left array's east column at 1.4x in `acid1b`
(`h10_eof_s1.png`).

What they establish (from the tracers' notes; marks as there):

- **The read path of R12-R17 is complete, registers to pins** (`cdp4` runs 4-11 with `regs` runs 5-6;
  firm). `cdp3_n_c#` = `cdp4_n_s#` is one 8-bit bus on eight thin tracks east of the datapath, down to
  the bottom bus, east through three poly hops and north to the data output units: **`d#_out_n` = NOT
  `cdp3_n_c(7-#)` for all eight bits** (D0 `dbus`'s inverter, D1-D6 the new cell `cdp4_ro`, D7 `regs`'
  inverter under the stretch of `bd3`'s ground rail that `bd3` had not drawn). The datapath's column K is
  data bit 7 - K. With `d_hiz` low each data pin is one column of the read bus in true sense.
- **`dbus_le`** runs from `dlat` south over four output boxes (`?M`, AMB-056) to the output box of an
  undrawn two-input NOR under `bd2`'s VSS rail; believed NOR(`cs_d`, X), as PR #17 had it.
- **The two through lines east of the datapath** (`cdp4` runs 12-15): x 10852 is `rst_lat` (firm),
  x 10808 is `cdp4_w10808`, the output of an undrawn unit of `bc2`; both run 14,000 px north into `tr1`'s
  gate row, three gate loads each (`rst_lat` = `rst_lat`, `cdp4_w10808` = `cdp4_w10808`).
- **`eof`: the NOR column's output reaches every row of the memory address counter** (runs 36-38):
  `eof_w15998` = `eof_w16218` = NOT `eof_w15781` (marked: AMB-050's ties), seven rows each, on the tracks
  x 4736 / x 4780 (the arm onto (4736,14155): AMB-052), with two more capacitor-like devices (AMB-051).
- **`eof`: what each row of the left array's east column does** (runs 39-48, 14 cells per piece): the
  line gates a pass transistor onto a strap node (AMB-053); a two-way selector gives that node R13's
  inverted bit `cdp3_hw_c#` (or `cdp3_cw_c7` .. `cdp3_cw_c2` in rows s8-s13) while `rcs_mv` is low and the
  row's compared line `cdp4_bus_s#` / `cdp3_g_c#` while it is high (select drivers `eof_ga` = NOT `rcs_mv`,
  `eof_gb` = NOT `eof_ga`, marked); the compared line is `larr`'s line H of the row below (eleven rows
  firm; AMB-054), the node of a depletion load on rail G = `vcc` (AMB-055) pulled down by `eof_pdg_s#` =
  NOT `larr_y_s#` on rail F = `vss` (firm), so the compared line and the strap node are Y inverted twice;
  and a pull-down on every Y gated by one line `mac_clr_y` whose driver is open.
- **`eof` runs 49-51**: the twin of `cap18`; the bus lines of `h_eq_r1_n` and (through a `?M`, AMB-057)
  `eof_w16040` east to `bc4`'s ground, where `eof_w17345` = NOR(`h_eq_r1_n`, `eof_w16040`) waits for its
  load east of x 10600; `h_eq_r1_n` has a pull-down gated by `h_eq_r1`.

Applied: master list rows `eof` (runs 36-51; a new Next, released), `cdp4` (continue) (runs 4-15,
released), `regs` (runs 5-6), `cdp3` (continue) (only the cluster beside row A left), and the proposals
for `larr` (continue), `bc1` (continue), `bc2`-`bc4`, `bl0`, `busl`, `bl1`/`bl2`, `busc`, `bd1`-`bd3`,
`tr1`/`tr2`, `trunks` (continue), `lc1`-`lc3`, `dpad`, `dlat`, `bw` (continue) and the `rename` row (the
selector's and line H's aliases are to stay aliases). **Re-read list**: R50 gets `larr`'s H3 in the
eleven rows (it now carries eleven joins; one row sampled) and gap 1's band; R26 gets `eof`'s own piece
`en18` (`eof_w16040`'s eleven pads not read all round; `eof` run 49 found a line leaving one east).
**Guide**: traps 19 (the centre-line test loses a thin metal half on a poly; test the whole width),
24 (sub-pixel medians; a buried contact's centre does not look like poly), 25 ("runs on" at a port is a
claim about the next 100 px), 28 (class a narrow feature on its centre line), 29 (a rail drawn to a round
coordinate can hide a unit; read a diffusion's long edges before a port) and 32 (test a corner's far
side: it may be a T) extended. **Ambiguities**: AMB-047 annotated (`cdp3`'s lead on the box (7935,8648)),
AMB-050 extended (the two select drivers), AMB-051 to AMB-057 new (`eof`'s run 49 proposal "AMB-051"
is AMB-057). Corrections sections in the notes of `bd3`, `bw`, `cdp3`, `regs`, `dbus`, `dlat`, `dpad`,
`trunks`, `cdp2`, `tr1`, `busl`, `bc1`, `bl0`, `larr` and `bc2`. `notes/operation.md` and the glossary:
the tracers' own edits stand. Floor plan: the fragments' new blocks lie inside coarse blocks that they do
not replace whole (`bc3`'s north-west corner, x 7190-7530, y 16290-16930, is inside the large "bottom-centre
logic" block); nothing trimmed. `dlat`'s plain `M` over the first output box is left as drawn (AMB-056).

Tools, from the Windows runs (`regs`, `eof` 50-51): `tools/costs.py` now names the transcripts' folder as
Claude Code does on Windows too (`tools/regs_costs.py`'s one line; `regs_costs.py` itself is `regs`' and
stays), `/trace6845` runs `costs.py` with the venv's Python, and `notes/workflow.md` has a paragraph for
Windows collaborators (Developer Mode and `MSYS=winsymlinks:nativestrict`, `flock`, lone carriage returns).
**Not done, proposals left open**: `tools/claim.py done` refusing a handoff file older than the merged
commit (the cause of `regs`' mis-filed handoff); `tools/mergecheck.py` checking that the last "Round N:"
line of the notes is this run's (the slip `cdp4` run 15 caught before its push).

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 985 floor-plan
blocks. Coverage: 72.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-22 00:36  Handoffs: `eof` runs 52-54

Three handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing): Matt Godbolt's
session, on Fable, `eof` runs 52-54 (2026-11-21 21:20-22:39 -0600, merged fde9969, 6410bab, 74c859a; claim
released after each). Wiring only: three pads with contacts, no transistor, no uncertain item.
Full extraction after them 2,516 nets (one fewer than at the last handoffs: run 52's join), 4,812
transistors, 0 errors, 0 warnings; 966 of 1,423 equations firm; 109 nets joined only through uncertain items
(1,212 items). Spot checks of the overlays (the drawn shapes lie on the features): run 52's two pieces at 1.8x
in `metal` and `acid1b` (`cache/scratch/refresh/hR-20261122-eof52.png`), and `rst_lat`'s metal x 10353 with
its two pads and run 54's metal x 10397 at 1x (`hR-20261122-eof53.png`).

What they establish (from the tracer's notes; marks as there):

- **`h_eq_r1` is `h_eq_r1`** (run 52, firm): `h_eq_r1_n`, an input of the NOR `eof_w15523` in the chain
  whose output reaches every row of the memory address counter, is pulled to `vss` while the horizontal
  counter equals R1. The first traced use of R1's match.
- **`rst_lat` reaches the column of `bc4`'s VSS rail x 10548-10598** (runs 52-53): from `cdp4`'s port south,
  west and north to a pad (10352,17604), then a thin metal x 10353 north to an end pad (10353,16345) with a
  tap (10353,17127). It gates three transistors under that rail (y 16297-16316, 17119-17132, 17681-17696),
  none of them drawn; the box north of the north row's cap is AMB-058 (assumed no tie).
- **`eof_w17345`'s output metal** (run 54) runs north to an end pad (10397,17040); the pad's row goes east to
  a patch x 10530-10542 west of the rail, not read. A first belief (a buried contact onto the rail diffusion,
  with an equation on it) was withdrawn by review round 67; nothing of it was ever drawn.

Applied: master list rows `eof` (runs 52-54; a new Next, released), `cdp4` (continue) (`rst_lat` south of
its port drawn), `trunks` (continue) (`h_eq_r1`'s diagonal followed), `bc2`-`bc4` (the five undrawn gate rows
on the east column's VSS rail, the rail contact (10560,17083) in no trace file, the unit with `rst_lat`'s
pull-down, the metal round the end pad) and the `rename` row (`h_eq_r1`, an alias of `h_eq_r1`).
**Re-read list**: R52 new: follow-task wires drawn as one plain poly with no tap, flanks read by eye only
(`eof`'s own rows and columns, `busl`, `regs`, `tl4` runs 11-12; `cdp4`'s wires of 2026-11-21 and `bl0`'s
long segments already scanned by run 53, no branch). **Guide**: trap 13 (a poly row whose end is hidden under
a metal lying on it is not another net's until its end is seen; `tools/eof_tee.py`) and trap 24 (a framed
block is not a buried contact by position: compare the interior) extended. **Ambiguities**: AMB-058 new (the
block's Ambiguity 216). Corrections sections in the notes of `cdp4` and `trunks`. Floor plan: run 52-53's
route blocks lie inside the coarse bottom-centre block; nothing trimmed.

**Not done, proposals left open**: committing `cache/scratch/eof/teeall.py` (the tracer's loop of
`eof_tee.py` over a trace file's long straight `P` segments), offered by run 53 for R52.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 988 floor-plan
blocks. Coverage: 72.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-23 02:37 UTC  Handoffs: `eof` runs 55-62

Eight handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing): Kieran Connell's
session, on Fable, `eof` runs 55-62 (2026-11-22 23:17 to 2026-11-23 01:28 +0000, merged 1fa3bde, 545d59e,
188346b, 1e79cbf, 70cbb56, 4b24684, fc3f1f2, eb1f72e; claim kept through run 61, released with run 62).
4 transistors (run 55's NOR, run 58's load), the rest wiring; no uncertain item; review rounds 68-75, no
finding that changes a connection. Full extraction after them 2,517 nets (one more than at the last
handoffs: run 55's net, then run 59's join, then run 62's new net `eof_w16560`), 4,816 transistors, 0 errors,
0 warnings; 967 of 1,425 equations firm; 109 nets joined only through uncertain items (1,212 items). Spot
checks of the overlays (the drawn shapes lie on the features): run 55's unit in `metal` and `acid1b` at 1.6x
(`cache/scratch/refresh/hR-20261122-eof55.png`), and runs 56-61's metals x 10180-10441, y 15400-16400 at 0.9x
(`hR-20261122-eof59.png`).

What they establish (from the tracer's notes; marks as there):

- **`bc2_w14955` = NOR(`rst_lat`, `ck_out`)** (runs 55, 56, 59, firm): the unit under `bc2`'s east column VSS
  rail at y 17054-17250, its load on the VCC rail x 10722-10768, its output metal north 1,300 px and a poly hop
  onto `bc2`'s enable stub (10398,15440). The enable of the east column's latch unit a is NOT `ck_out` outside
  reset and low during reset; the same net is an input of the NOR `eof_w15172` (unit T, which sets the latch
  that clocks the ripple counter) and the gate of two rows west of the rail. `bc2_w14955` is an alias. The
  dark spot (10567,17178) on the rail is assumed a blemish (AMB-059).
- **`ck_out` #2 ends on the pad (10439,17238)** (run 55): `trunks` had drawn it on north through the NOR's
  output pad, joining the gate's output to its input; `trace/trunks.txt` was cut back by `eof` (cdc4d7d).
- **`eof_w17345` = NOR(`h_eq_r1_n`, `eof_w16040`) is complete** (run 58: its load, a copy of run 55's); it
  depends only through AMB-057's alias of the bus line y 17866.
- Wiring (runs 57, 60-62): `ck_out`'s branch north to an end pad (10311,15912); `bc2`'s copy-b enable
  `eof_w16040` and data `rc_eq_r6` followed south to end pads (10180,16128) and (10268,16389), no driver yet;
  `eof_w16560`, a metal of 1,560 px lying on `rst_a`'s poly twice without a contact, neither end read. Seven
  gate rows end west of the rail column x 10497-10600 in one build; their units are the package's next work.

Applied: master list rows `eof` (runs 55-62; a new Next, released), `bc2`-`bc4` (the drawn unit and load
strip, `bc2`'s three ports met, the seven gate rows on the rail column, what was seen and is in no trace
file), `trunks` (continue) (ck_out #2's end; `eof_w16560` on `rst_a`'s poly), the `rename` row
(`eof_w17166` -> `bc2_w14955`, a functional name due), R31 (`bc2`'s three enable lines of unit a confirmed on
Fable by review round 72 of `eof`) and R4 (pointer to R53). **Re-read list**: R53 new: `trunks` lines with
contacts "on it" not drawn by `trunks`, and `trunks` / `bc*` metals in the bottom-centre logic drawn at 1x
through a pad or past a line's end (six places where two metals lie end to end 12-40 px apart met by runs
55-62). **Guide**: trap 33 extended (a line drawn at 1x through a pad can be two metals meeting at it).
**Ambiguities**: AMB-059 new (the block's Ambiguity 217). Corrections sections in the notes of `trunks` and
`bc2`. Floor plan: the eight runs' blocks lie inside the coarse bottom-centre block; nothing trimmed.

**Not done, proposals left open** (tools): fold `tools/eof_costs.py`'s `HD_COSTS_ALSO` (earlier transcript
folders of a moved checkout) into `tools/costs.py`; `tools/netlist.py`'s report lists no named net without a
transistor, so a wiring-only net shows only as the count going up; `tools/t.sh eof` does not load `trunks`
(not in `eof`'s `@requires`), so a short through a `trunks` line shows only in the full extraction.
`ports.d/bc2.txt`'s three ports met by `eof` (lines 5, 8, 9) can go: for `bc2`'s next tracer.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 996 floor-plan
blocks. Coverage: 72.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-23 10:50 UTC  Handoffs: `eof` runs 63-68

Four handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing): Kieran Connell's
session, on Fable, `eof` runs 63-68 (2026-11-23 06:38 to 08:34 +0000, merged 573d43b, 19501dc, 1788e28,
85797e3; claim kept through run 66, released with runs 67-68). 15 transistors (run 63's latch 7, runs 64-65's
NOR and inverter 5, run 68's NOR 3), runs 66-67 wiring; one uncertain item (the latch's exit contact, AMB-060;
no equation rests on it); review rounds 76-82, three findings that changed a connection (rounds 76, 78, 81),
all fixed in the same runs. Full extraction after them 2,523 nets (six more than at the last handoffs: two in run
63, one each in runs 64, 66, 67, 68), 4,831 transistors, 0 errors, 0 warnings; 972 of 1,430 equations firm; 109 nets joined
only through uncertain items (1,213 items). Spot checks of the overlays (the drawn shapes lie on the
features): run 63's latch in `metal` and `acid1b` at 1.8x (`cache/scratch/refresh/hR-20261123-eof63.png`),
and runs 64-68's units and the pad group x 10360-10840, y 15840-16480 at 1x (`hR-20261123-eof67.png`).

What they establish (from the tracer's notes; marks as there):

- **A set/reset latch in `bc2`'s rail column** (run 63, firm): `eof_w16889` = NOR(`bc2_w14955`, `eof_w16996`),
  `eof_w16996` = NOR(`rst_a`, `eof_w17345`, `eof_w16889`). `bc2_w14955` (= NOR(`rst_lat`, `ck_out`)) sets
  `eof_w16996`; `rst_a` or `eof_w17345` clears it. Where `eof_w16996` leaves is open (AMB-060).
- **`eof_w16692` = NOR(`bc2_w14955`, `eof_w16889`), `eof_w16560` = NOT `eof_w16692`** (runs 64-65, firm): the
  driver of run 62's wire to the bus field, so `eof_w16560` = `bc2_w14955` OR `eof_w16889`. The latch node's
  "stub" is a poly column in a 26 px gap between two thin metals (new note in trap 38).
- **`eof_w15955` = NOR(`ck_out`, `eof_w16432`)** at the head of the rail column (run 68, firm), with
  `eof_w16432` from an undrawn bus metal y 18420-18440 by a 2,000 px thin metal x 10811, the row y 16432 across
  the column, and the tracks x 10439 / x 10397 (runs 66-67).
- **`eof_w16213`** (run 67): the pad (10440,16215), the north end of the thin metal x 10476-10492 (`regs`'
  `eof_w16213` track) and a poly toward `rst_lat`'s unit (AMB-058's "poly at y 16256"). A contact first drawn
  at (10441,16260) was a metal corner lying on a poly column's foot (trap 13, review round 81).
- The rail column's build is read: a gate row from the west, a diffusion strip x 10500-10529, a cap at the
  rail's edge, the node east under the rail to a load on `bc2`'s VCC rail. Every gate row from y 15911 to
  y 17040 is now read except `rst_lat`'s (y 16303).

Applied: master list rows `eof` (runs 63-68; a new Next; released), `bc2`-`bc4` (the rail column's rows read,
its build), `trunks` (continue) (`rst_a`'s row y 16950 is a gate of `eof_w16996`; the undrawn bus metal
y 18420-18440 east of x 10806). **Re-read list**: R53 extended (the thin metal x 10476-10492's dark stretches
over boxes, one of which may be two metals end to end; the tracks x 10397 at y 16486-16545 and y 16268-16298;
x 10441 at y 15790-15822). **Guide**: trap 13 (a metal's corner over a poly column's foot read as a pad with a
contact) and trap 38 (a 26 px gap between two thin metals can hold a poly column; no earlier block known to be
affected). **Ambiguities**: AMB-060 new (the block's Ambiguity 219); AMB-058 updated (its "poly at y 16256" is
`eof_w16213`'s row; the join to the box still open). Corrections sections in the notes of `trunks` and
`regs`. No rename proposals in these handoffs. Floor plan: the runs' blocks lie inside the coarse
bottom-centre block; nothing trimmed.

**Not done, proposals left open** (tools): `tools/sameconn.py` reports `connections identical` when a `C`
becomes `?C` (an item turned uncertain does not show as a difference). The earlier list's three (journal
2026-11-23 02:37) stand.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,002 floor-plan
blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-24 14:50 UTC  Handoffs: `busl` runs 17-18

Two handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), both for
waitingforvsync's claim, traced on Fable 5.2: `busl` run 17 (pieces `qc`, `qa`, `qb`; traced 2026-11-21
02:25-03:02 +0100 by the loop's tracer, which the usage limit stopped; finished 2026-11-24 in richtw1's
session: the reviewer's report taken from the transcript, the round recorded; merged ff08ad8) and `busl`
run 18 (pieces `w6`, `ya`, `yb`; richtw1's session, 2026-11-24 14:06 +0100 on; merged 3dc87fc). Claim
kept, continuing. Wiring only, no transistor, no uncertain item. Full extraction after them 2,515 nets
(eight fewer than at the last handoffs: run 17 one more and one fewer, run 18 eight joins), 4,831
transistors, 0 errors, 0 warnings; 972 of 1,430 equations firm; 109 nets joined only through uncertain
items (1,213 items): all as before. Spot checks of the overlays (the drawn shapes lie on the features):
piece `w6`'s six rows with `lc2_w9125`'s pad at x 6400-7100 (`cache/scratch/refresh/hR-20261124-busl18-w6.png`),
and pieces `ya`, `yb`'s end pads and thin metals at x 6440-7520, y 6650-6810
(`hR-20261124-busl18-yayb.png`).

What they establish (from the tracers' notes; marks as there):

- **`lc2_w9125` is `lc2_w9125`** (run 17, piece `qc`; firm for the wire): the stage-select gate's output
  (between the ripple counter's fourth and fifth stages) runs from its end pad (6514,9535) by the track
  x 6514 onto `lc3`'s metal y 9798, and so down the whole left bus field to the foot row y 14567. That it is
  that gate's output rests on `lc2`'s Ambiguity 8, as before.
- **Line Q is `r10_b6_q`** (piece `qa`; firm): one wire of about 3,500 px to the poly rows y 7474 / y 7300,
  drawn to x 7600, no tap; no driver or load drawn yet. **`r10_b5_q`** (piece `qb`; firm; new name): the
  row y 7431, column x 7318, row y 7256 to x 7600; neither end identified.
- **The six rows `cdp3_cw_c7` .. `cdp3_cw_c2` are `cdp3_cw_c7` .. `cdp3_cw_c2`**, the west outputs of row C
  (run 18, piece `w6`; firm for the six joins): each poly row runs 1,150 px from x 6450 to x 7600 without
  pad, contact or tee. So each bit of row C reaches the selector's upper pass transistor (gate `eof_ga`) in
  one of the left array's rows s8-s13, as R13's bits do in s0-s7. Believed: R12's bits 0-5 (row C is R12
  through AMB-040), so the fourteen rows take the display start address.
- **`ck_a` is `ck_a`, `r4_b0_q` is `r4_b0_q`** (pieces `ya`, `yb`; firm for the joins): `tc2`'s two
  polys end on pads (6491,6759), (6538,6717), whose thin metals run east and south onto `bw`'s metals. So
  `tc1_o4280` = NOT `ck_a`, `tc1_o2950` = NOT `r4_b0_q` (each inverter's own equation marked in `tc1`).
  `r4_b0_q` has no driver drawn. The two metals lie on `fld`'s rows without a contact (the block's
  Ambiguity 23).

Reviews: round 17 (full) and round 18 (full), fresh Fable 5.2 agents: no finding on the geometry; two and
three remarks on comments and notes, all fixed; `tools/sameconn.py` says `connections identical`.
`notes/operation.md`: the tracer's own change stands.

Applied: master list rows `busl` (runs 17 and 18; Next: the metal y 6459 and `rst_b`'s row east of
(7380,6802)), `lc1`-`lc3` (the six rows and `lc2_w9125` identified; for `lc1`, `r10_b5_q` west of x 6450
and the rows west of the pads (6146,6847), (6189,6716)), `cdp2` (continue) (the rows y 7256, y 7300 east
of x 7600 and the undrawn wide metal x 7577-7617), `larr` (continue) (the track x 4736 / x 4780 still on
`busl`'s list; drawn by `eof` as `eof_w15998`: check what is left), `tla` (continue) (the diagonal's 16 px),
`bw` (continue), `tc2`, and the `rename` row (nine more proposals: `lc2_w9125`, the six `lc3_e#`,
`ck_a`, `r4_b0_q`). No Re-read items, no traps, no new AMB entries (the block's Ambiguities 22-23
are local; `lc2`'s Ambiguity 8 now covers `lc2_w9125`'s net as well). Corrections sections in the notes
of `lc3`, `cdp3`, `tc1`, `tc2`, `bw`, `eof` and `tla`. Floor plan: the new fragment lines lie in strips
covered only by coarse blocks other pieces still need; nothing trimmed.

**Tools**: `tools/costs.py` changed on main (58a7d3e, richtw1 with the user's go-ahead, 2026-11-24): a Bash
command run as `HD_COORD=1 tools/ship.sh` names no package, so the coordinator's shipping of corrections
sections (a9f6a7b, 2026-11-21 10:40) is no longer counted against `busl`, `bc1`, `bc3`, `bl0`, `tla` and
`tc2` by the merge gate's check 8b. In `costs/richtw1.json` $10.93 of $1,902 moves from packages to
coordination; other contributors' reports change the same way when they next run `tools/costs.py`. No tool
proposals in these handoffs; the earlier list's (journal 2026-11-23 10:50) stand.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,010
floor-plan blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (the renames above wait).

## 2026-11-24 15:39 UTC  Handoff: `busl` run 19

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing): `busl` run 19
(pieces `yc`, `yd`, `ye`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session from
2026-11-24 15:42 +0100; merged e4d484b; **claim released**). Wiring only, no transistor, no uncertain
item; one correction to `trace/cdp2.txt` (c17ed61). Full extraction after it 2,514 nets (run 18: 2,515),
4,831 transistors, 0 errors, 0 warnings; 972 of 1,430 equations firm; 109 nets joined only through
uncertain items (1,213 items). Spot checks of the overlays: the knot at x 7700-8120, y 6760-6940 (the
west row's turn south and the field on y 6845 at x 7835-7847; `cache/scratch/refresh/hR-20261124-busl19-knot.png`)
and the box (11703,6556) (`hR-20261124-busl19-box.png`): the drawn shapes lie on the features.

What it establishes (marks as in the tracer's notes):

- **The metal y 6459 is a link of `r3_hi_zero`'s line** (piece `yc`; firm for the wire): from `ur`'s pad
  (3968,6410) 7,700 px east, no tap, to a buried-contact box (11703,6556) on an undrawn diffusion band at
  the foot of `amr`'s slices. Believed: `r3_hi_zero` (the select of `tla`'s selector) is driven there.
- **`rst_b` is `rst_b`** (piece `yd`; firm for the join).
- **`rst_cnt` comes from the west** (piece `ye`; firm for the wire): `cdp2`'s row from the pad (7335,6845)
  goes round the pad (7987,6845) in a U and east through channel 2 to `wl`'s band H4. With piece `hb` the
  net reaches the end pad (6146,6847); no driver drawn (AMB-017 updated: the source half found).
- **`cdp2`'s row y 6845 was two nets**, drawn as one straight poly through a knot: corrected by the
  tracer in `trace/cdp2.txt`.

Review: round 19 (full), a fresh Fable 5.2 agent: no finding that changes a connection; two geometry
remarks fixed (`tools/sameconn.py`: connections identical).

Applied: master list rows `busl` (run 19; done as far as the package reaches, claim released), `cdp2`
(continue) (the correction, the reviewer's thin metal x 8545-8558, channel 2's undrawn lines), `lc1`-`lc3`
(the row west of (6146,6847) is `rst_cnt`'s source side, first), `wl` (band H4 is `rst_cnt`), `amr`
(**the band at the foot of the slices, 11400-13050 x 6450-6600, added to its region**: it was in no Queue
row; it is the lead to `rcs_thin_e`'s driver) and the `rename` row (`busl_y6805` -> `cdp2_w6845`).
**Re-read items R54, R55 new** (`cdp2` piece `ga`'s other stretches; `cdp2`'s knot rule and whatever took
the chain output to the pad (7335,6845)), and the lesson added to trap 33 of the guide ("a knot hides a
break"). AMB-017 updated. Corrections sections in the notes of `cdp2`, `wl`, `ur`, `tl3`, `amr` and
`slbus`; `ports.d/cdp2.txt`'s stale port at (7290,6848) renamed to `rst_cnt` (`tools/ports.py` now
reports "same name"). Floor plan: nothing to trim. Coverage: 73.0% traced; in some package region 99.9%;
untraced and in no Queue row 0.4%. `out/` is rebuilt by the refresh that follows.

## 2026-11-24 15:58 UTC  Refresh

The fourteenth refresh (coordinator, on Opus 5.5), after the handoffs since the last one (2026-11-21
11:00): `eof` runs 36-68, `cdp4` runs 4-15, `regs` runs 5-6, `cdp3`, `busl` runs 17-19.

Renames (all on firm joins; `tools/names.py compare` against the snapshot before: 25 nets renamed,
"only names changed"; old names under the glossary's Former names):

- busl's joins: busl_y6805 -> cdp2_w6845; tc1_p4308 -> ck_a; tc1_m6817 -> cnt_bus_b; lc3_e9577,
  lc3_e9621, lc3_e9665, lc3_e9708, lc3_e9750, lc3_e9793 -> cdp3_cw_c7 .. cdp3_cw_c2.
- the read path: regs_w17462 -> d7_out_n (its met port in `ports.d/regs.txt` dropped); regs_w17648 ->
  cdp3_n_c0; dbus_do0_in -> cdp3_n_c7.
- eof and tr1: eof_w17515 -> h_eq_r1; eof_w17166 -> bc2_w14955; tr1_w12265 -> rst_lat; tr1_w12005 ->
  cdp4_w10808.
- **the read bus by data bit** (`cdp4`'s proposal of 2026-11-21): cdp3_n_c0 .. cdp3_n_c7 -> rd_b7 .. rd_b0.
  `d#_out_n` = NOT `rd_b#` is firm for all eight bits (the glossary still said columns 1-6 "end beside"
  their output units; `cdp4` runs 8-11 had joined them). Pattern references `cdp3_n_c#` became
  `rd_b(7-#)` in the notes.

Catch-up for branches in flight, after merging main:
`tools/rename.py busl_y6805 cdp2_w6845 tc1_p4308 ck_a tc1_m6817 cnt_bus_b lc3_e9577 cdp3_cw_c7 lc3_e9621 cdp3_cw_c6 lc3_e9665 cdp3_cw_c5 lc3_e9708 cdp3_cw_c4 lc3_e9750 cdp3_cw_c3 lc3_e9793 cdp3_cw_c2 regs_w17462 d7_out_n regs_w17648 rd_b7 dbus_do0_in rd_b0 eof_w17515 h_eq_r1 eof_w17166 bc2_w14955 tr1_w12265 rst_lat tr1_w12005 cdp4_w10808 cdp3_n_c0 rd_b7 cdp3_n_c1 rd_b6 cdp3_n_c2 rd_b5 cdp3_n_c3 rd_b4 cdp3_n_c4 rd_b3 cdp3_n_c5 rd_b2 cdp3_n_c6 rd_b1 cdp3_n_c7 rd_b0`   (pairs: old -> new)

Left on purpose (the master list's `rename` row): `lc2_w9125` / `lc2_w9125` (the net is joined elsewhere
through uncertain items, `lc2_w9125`); `cdp2_w6845s` (`cdp2`'s `?M`); a functional name for
`bc2_w14955` = NOR(`rst_lat`, `ck_out`) (what its latch holds is open); cell pin names made from a
template (`eof_mxn_s#`, `eof_mxs_s#`, `larr_h_s#`, `cdp4_n_s#`, `cdp4_a_s#`, `larr_cin_s10`,
`cdp1_fx_b`, `cdp1_fy_b`, `ar#_q`, `*_tab`, `d#_in`); and what the twelfth and thirteenth refreshes left.
A tool note: `tools/rename.py` skips a whole line that says "former name", so a glossary row that
mentions one keeps the old names elsewhere in it; three rows were fixed by hand (`d#_out_n`, `rd_b0`,
`regs_w#`).

`notes/operation.md`: the tracers had kept it current through every package; changed here: the header
(2026-11-24, 2,514 nets, 4,831 transistors), the firm count (972 of 1,430; was 917 of 1,370 on
2026-11-21), the closing ranges (AMB-001 to AMB-060, R1-R55) and one sentence the renames had made
circular. No equation changed status in the renames (`unsure.py --equations` before and after are
identical but for names).

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,013
floor-plan blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Cost report updated.

## 2026-11-24 16:28 UTC  Queue reordered: the frame's last line first

The user (2026-11-24, during `eof` run 69): "can you bump to the front of the queue anything which might
touch this logic", the logic being what the chip decides at the start of the frame's last scan line (R4's
row, before vertical adjust). Nothing in the handoffs of `busl` runs 17-19 or the fourteenth refresh bears
on it; what is known is unchanged (`notes/operation.md`: R4's match has two loads in `bd1`'s gate column,
an inverter and a latch gated by `rst_lat` that as read is open only during reset; the latch's output is
the step term `rcs_e3`; the step request has it as NOT `rcs_e4` AND NOT (`rcs_e3` AND `rcs_a2`), with
`rcs_a2` = NOR(`rst_ck`, `tl3_w3803`)).

Done by the coordinator's session (on Fable 5.2, the session that holds `eof`'s claim): in the Queue of
`notes/work-packages.md`, behind `eof`, now stand `bd1`-`bd3`, `tla` (continue), `tl1`-`tl6`, `mra`
(continue), `ur` (continue), `lc1`-`lc3`, `amr` and `rdp1` (continue), each with its reason as the first
sentence of its row; a paragraph above the table says what the order is. The other rows keep their order.
No region changed (`tools/coverage.py` as before). The choice is a judgment from the rows' open items and
the extraction's loads of `rc_eq_r4`, `bd1_an`, `rcs_e3`, `rcs_a2` and `rst_cnt`, not from new tracing.

## 2026-11-24 18:50 UTC  Handoffs: `eof` run 69

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing): `eof` run 69 (pieces
`u16303`, `ld566`, `u15826`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session from
2026-11-24 17:08 +0100; merged b65ea16; **claim released**). Three inverter units of one build in the column
of `bc2`'s VSS rail x 10548-10598: 5 transistors, no new net, no uncertain item. Full extraction after it
2,514 nets (as before), 4,836 transistors (run 68: 4,831), 0 errors, 0 warnings; 975 of 1,433 equations firm
(was 972 of 1,430: the three new inverters, each firm); 109 nets joined only through uncertain items (1,213
items): as before. Spot checks of the overlays: piece `u16303` (`rst_lat`'s row, the band, the tie box and
the dark box; `cache/scratch/refresh/hR-20261124-eof69-u16303.png`) and piece `ld566`
(`hR-20261124-eof69-ld566.png`): the drawn shapes lie on the features.

What it establishes (marks as in the tracer's notes):

- **`eof_w16213` = NOT `rst_lat`** (piece `u16303`; firm): `rst_lat`'s north gate row gates a pull-down
  under the rail; the node leaves west by the cell's buried contact onto run 67's row, so the pad
  (10440,16215) and the north end of the thin metal x 10476-10492 are this inverter's output. A strong load.
- **`h_eq_r1_n` = NOT `h_eq_r1`** (piece `ld566`; firm): the net that had one pull-down and no load is R1's
  match inverted. So `eof_w15523` = `h_eq_r1` AND NOT `rcs_e4` AND NOT `eof_w16040` (marked, as that NOR is)
  and `eof_w17345` = `h_eq_r1` AND NOT `eof_w16040`. Believed, not traced: the line into the fourteen rows
  of the memory address counter acts at the end of the displayed part of a scan line.
- **`cdp4_w10808` = NOT `eof_w15955`** (piece `u15826`; firm): `cdp4`'s "undrawn unit of `bc2`". So
  `tr1_w11960` = NOT `cdp4_w10808` = NOR(`ck_out`, `eof_w16432`) in the top-right gate row.
- AMB-058 settled as far as the photos go; what is left is the dark box in each unit's node band (AMB-061).
  The thin metal x 10476-10492 is `eof_w16213` at its north end and `regs`' `lc2_w8450` (old name; the reset in the
  other sense) at its south end: not one net (AMB-060 updated).

Review: round 83 (full), a fresh Fable 5.2 agent: no finding that changes a connection; three geometry
remarks fixed (connections identical). `notes/operation.md`: changed by the tracer on the branch (the NOR
`eof_w15523`'s third input is R1's match inverted); it stands.

Applied: master list rows `eof` (run 69; claim released; Next: the thin metal x 10476-10492 stretch by
stretch, the column's units south of y 17560, the bus metal y 18420-18440 east of x 10850, `rc_eq_r6`'s row
east of x 10335, `eof_w16040`'s driver), `cdp4` (continue) (the unit is drawn; the comment in
`trace/cdp4.txt` at `P 10808,15737` waits for `cdp4`'s next run), `bc2`-`bc4`, `tr1`/`tr2`, `bl0`, `regs`
and the `rename` row (`bl0_w15566` -> proposed `h_eq_r1_n`, firm). **AMB-061 new** (the block's Ambiguity
220); AMB-058 and AMB-060 updated; the block's Ambiguity 221 is local. No Re-read items, no traps.
Corrections sections in the notes of `cdp4`, `bl0`, `bc1`, `tr1` and `regs`. Floor plan: the three new
fragment lines lie inside `bc2` / `bc4`'s coarse blocks, which other pieces still need; nothing trimmed. Ports:
`cdp4_w10808` agrees with `cdp4`'s port (same name, same layer). No tool proposals.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,016
floor-plan blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (the rename above waits; `notes/operation.md`'s closing range still says
AMB-001 to AMB-060).

## 2026-11-24 22:50 UTC  Handoffs: `eof` run 70

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing): `eof` run 70 (pieces
`u17690`, `t10484`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session from 2026-11-24 20:11
+0100; merged 4e2871a; **claim released**). Full extraction after it 2,515 nets (run 69: 2,514), 4,838
transistors (4,836), 0 errors, 0 warnings; 976 of 1,434 equations firm (was 975 of 1,433: the new inverter,
firm); 110 nets joined only through uncertain items (was 109), 1,216 uncertain items (1,213: four `?M` added,
one `?C` removed). Spot checks of the overlays: piece `u17690` (`cache/scratch/refresh/hR-20261124-eof70-u17690.png`)
and the undrawn 38 px of piece `t10484` over the latch node's box (`hR-20261124-eof70-t10484.png`): the drawn
shapes lie on the features, and the gap is where the notes put it.

What it establishes (marks as in the tracer's notes):

- **`eof_w17734` = NOT `rst_lat`** (piece `u17690`; firm, no uncertain item): the unit of `rst_lat`'s branch row
  y 17682-17698 in `bc2`'s rail column (x 10420-10775, y 17630-17765, in `bc4`), a second inverter of the
  reset copy with a long weak load (24/94); its output leaves by a pad (10439,17734) and a thin metal x 10441
  south, drawn to y 18010 (seen beyond, not drawn: a pad (10482,18295) and a poly row east). `rst_lat`'s poly
  has three gates in this column, all drawn now.
- **The thin metal x 10477-10491** (piece `t10484`; wiring, four `?M`): on the photos one metal from the pad
  (10440,16215) (`eof_w16213`) to `regs`' end pad (10484,17994) (old name `lc2_w8450`), with no contact between and no
  break longer than 13 px outside five units' exit boxes. Its two ends carry opposite senses of the reset, so
  one reading on the paths behind the two names is wrong, or the metal parts inside a box. The 38 px over the
  latch node's box (y 16977-17015) are not drawn, so both nets and all equations stand; run 63's `?C` there is
  read as no contact and removed.

Review: round 84 (full), a fresh Fable 5.2 agent: no finding that changes a connection; three geometry
remarks fixed (`tools/sameconn.py`: connections identical). `notes/operation.md`: changed by the tracer on the
branch (the `ck_out` row: the thin metal followed, the second inverter `eof_w17734`); it stands.

Applied: master list rows `eof` (run 70; claim released; Next: the two names (R56), `eof_w17734`'s wire south
of (10441,18010), the column south of y 17765, the bus metal y 18420-18440 east of x 10850, `rc_eq_r6`'s row
east of x 10335, `eof_w16040`'s driver), `regs` (its port and Not done item on the track x 10485 are met),
`bc2`-`bc4` (the unit is drawn), `busb` (lead: `eof_w17734`'s metal into the bus field) and the `rename` row
(`eof_w17734` could take a name once its loads are read). **Re-read item R56** (a reading, not a method): the
line `eof_w16213` from `lc2` to the pad (10484,17994), and `rst_lat`'s poly at `cdp4`'s port (10789,17700).
**AMB-060 restated** (one metal or two; the first question, the node's contact, kept as history). The block's
Ambiguity 223 is local. No traps. Corrections sections in the notes of `regs` and `bc2`. Floor plan: the two
new fragment lines lie inside `bc4`'s coarse block, which other pieces still need; nothing trimmed. Ports:
`eof_w16213` meets `regs`' port (10485,17760), same name, same layer; `eof_w17734` (10441,18010) and the two
ports facing each other across the undrawn 38 px have no partner. No tool proposals.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,018
floor-plan blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. Not done here: the refresh (`notes/operation.md`'s closing ranges still say AMB-001 to AMB-060 and
R1-R55; the renames proposed in the `rename` row wait).

## 2026-11-25 13:11 UTC  Handoffs: `eof` run 71

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing): `eof` run 71 (piece
`o734`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session 2026-11-25 13:19 to 13:56 +0100;
merged 7598505; **claim released**). Wiring only: 0 transistors, no uncertain item. Full extraction after it
2,515 nets, 4,838 transistors, 0 errors, 0 warnings; 976 of 1,434 equations firm; 110 nets joined only through
uncertain items, 1,216 uncertain items (all as after run 70). Spot checks of the overlays: piece `o734`
(`cache/scratch/refresh/hR-20261125-eof71-o734.png`) and the cut link at y 18470 in the clean shot
(`hR-20261125-eof71-link.png`): the drawn shapes lie on the features, and the gap x 10866-10880 is open field.

What it establishes (marks as in the tracer's notes):

- **`eof_w17734`'s wire to its end** (firm): from run 70's port (10441,18010) the thin metal x 10441 runs south to
  a pad (10482,18297), a poly row y 18288-18306 east under both rails of `bc2`'s column (no gate) to x 10907,
  south as a poly column x 10889-10907 under bus line L4 and the bus metal y 18420-18438 into the pad
  (10895,18468): the west end of bus line L6's left piece, the input of g5 in the clock block.
- **`trunks`' poly link from `rst_ck`'s stem to that pad does not exist** (corrected in b345eda: 10 px of open
  field). So **`ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`)** (firm), not `rst_ck`.
- As named (`eof_w17734` = NOT `rst_lat`) the clock would be stopped whenever the chip is not in reset: a second
  wire out of `bc2`'s rail column that contradicts the name `rst_lat` on its gate poly. Believed, not traced:
  that poly is low during reset, and `eof_w17734` is a reset copy (the clock notes' old belief about g5).

Review: round 85 (full), a fresh Fable 5.2 agent: no findings; no trace line changed after the round.

Applied: master list rows `eof` (run 71; claim released; Next: the sense of the column's gate poly (R56), the
column south of y 17765, the bus metal y 18420-18440 east of x 10850, `rc_eq_r6`'s row east of x 10335,
`eof_w16040`'s driver, `rst_ck`'s first pads west of (10810,18470)), `trunks` (continue), `clock`
(continue), `bc2`-`bc4`, `busb` (the run 70 lead is drawn) and the `rename` row (`eof_w17734` gets a name
once its sense is settled). **Re-read items extended**: R56 (start with `trunks`' 1x line from `bd1`'s
inverter 2 to the contact (11288,17517) and `cdp4`'s T2 pad row; the equations with `rst_lat` in the column
carry the doubt) and R4 (one more 1x link was wrong; `trunks`' other 1x links on that line and the clock
notes' route of `rst_ck` to be read at 4x; trap 33 already covers it, no new trap). **AMB-060 updated**;
**AMB-062 new** (what holds `ck_b` low; working assumption a reset copy, not traced). The block's Ambiguities
224, 225, 227 are local. Corrections sections in the notes of `clock` (g5's input; the start of `rst_ck`'s
route), `trunks` (route items 4 and 5 of S, the L6 left piece's row) and `cdp4` (track c7's corner: no
contact). Floor plan: the new fragment line lies inside `bc4`'s and the bottom bus field's coarse blocks,
which other pieces still need; nothing trimmed. Ports: `eof_w17734`'s port moved to the end pad; no partner
(`trunks` and `clock` have no ports file). No tool proposals.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,019
floor-plan blocks. Coverage: 73.0% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.
The refresh follows.

## 2026-11-25 13:20 UTC  Refresh

The fifteenth refresh (coordinator, on Opus 5.5), after `eof` runs 69-71 (the last refresh was 2026-11-24
15:58 UTC). No claims active.

Renames (one batch; `tools/names.py compare`: 1 net renamed, only names changed):

- R1's match inverted: `bl0_w15566` -> `h_eq_r1_n` (`eof` run 69, piece `ld566`: `h_eq_r1_n` = NOT `h_eq_r1`,
  firm). Glossary: a row of its own (the text moved out of the `bl0_w#` row). Catch-up for branches in flight:
  `tools/rename.py bl0_w15566 h_eq_r1_n` (`bl0_w15566` -> `h_eq_r1_n`).

Left unrenamed on purpose: `eof_w16213` and `eof_w17734` (each NOT `rst_lat`, firm as drawn; `eof_w17734` is
the input of the clock gate g5): the sense of the poly named `rst_lat` in `bc2`'s rail column is in doubt
(R56, AMB-060, AMB-062), so they are named once it is settled; `cdp4_w10808` (NOT `eof_w15955`, whose input is
a placeholder). `names.py candidates` section 1 lists only cell pin names made from a template (`ar#_q`,
`d#_in`, `*_tab`, `cdp4_n_s#`), left as before; no placeholder aliases were added since the last refresh.

`notes/operation.md`: header (2026-11-25; 2,515 nets, 4,838 transistors), 976 of 1,434 equations firm (was 972
of 1,430: the three inverters of run 69 and the one of run 70, each firm), closing ranges AMB-001 to AMB-062 and
R1-R56, the Clocks row on `ck_b` cites AMB-062. The tracer had already written run 71 into the Clocks and
reset rows (g5's input is `eof_w17734`, not `rst_ck`); no equation changed status between the two snapshots
other than by the rename.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,019 floor-plan
blocks. The floor-plan label of `eof`'s new route said "reset copy to the clock gate", which is only the believed
reading: changed to "wire to clock gate g5 (AMB-062)". Coverage: 73.0% traced; in some package region 99.9%;
untraced and in no Queue row 0.4%. Cost report updated (`costs/richtw1.json`).

## 2026-11-29 20:10 UTC  Handoffs: Matt Godbolt's of 2026-11-27 (`cdp4`, `bd1`-`bd3`, `sel`, `busc`, `bc1`, `tc1`, `bc2` runs 2-12, `bc4` runs 1-5)

Twenty handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), all Matt Godbolt's
(mattgodbolt), traced on Fable 5.2 on 2026-11-27 from 05:18 -0600 and merged that day: `cdp4` housekeeping (merged
2a3d844), `bd1` run 3 (191a8e2), `bd2` run 3 (8b81a00), `bd3` R2 (cb72ecc), `sel` R3 (8b36dca), `busc` runs 1-2
(b854287), `bc1` piece `s01w` (ef181a1), `tc1` run 12 (673ea7b), `bc2` runs 2-12 (eight files, 5f66cee .. 3010c43)
and `bc4` runs 1-5 (four files, 24fa574 .. 6513f2c). The first eight were traced 05:18-09:00 and held on their
branches because the merge gate failed on main itself (check 4b, a line of the refresh of 2026-11-25 in this
journal); they merged within half an hour once Matt Godbolt's 8cf8aba (10:19 -0600) reworded that line as a rename
record. That edit of the coordinator's file was made at his direction to unblock the gate; its wording is right and
stands. All claims released (`bc2` at 15:38 -0600, `bc4` with its last handoff). One later `bc2` merge, e0dcc93
(a1e6c65: the follower's route of `bc2_e15343` beyond `bc2` pointed to `bc4`'s reading), came without a handoff
of its own; `bc4`'s file of 15:29 covers it. The later `bd1`-`bd3` handoffs (Tom Seddon, 2026-11-28) are left for
their own group.

Full extraction after the group (at 97d50ae, its last merge): 2,539 nets (was 2,515), 4,908 transistors (4,838:
70 new, `bd2` 13, `busc` 10, `bc2` 41, `bc4` 6), 0 errors, 0 warnings; 993 of 1,456 equations firm (976 of
1,434); 110 nets joined only through uncertain items (as before), 1,240 uncertain items (1,216). Main as it stands
(765020a, with the later groups' merges): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464
equations firm; 113 nets joined only through uncertain items, 1,192 uncertain items. Spot checks of the overlays
(`cache/scratch/refresh/hR-20261129-*.png`; the drawn shapes lie on the features): `bd1`'s tap of `rst_a` at
(13628,16626) (`bd1r3-tap`), `bd2`'s E inverter, NOR and read gate (`bd2r3-rdg`), `busc`'s driver at 1.4x
(`busc1-dhz`), `bc1`'s two west pads (`bc1-s01w`), `bc2`'s latch on the W rail with the `?` ties of AMB-064
(`bc2-latch`), `bc4`'s two NORs at y 17127 (`bc4-nor`).

What they establish (from the tracers' notes; marks as there):

- **The data bus control is complete for reads** (`bd2` run 3, `busc` runs 1-2; firm): `bd2_e_n` = NOT `e_b`,
  `bd2_rw_n` = NOT `rw_d`, `bd2_rs_n` = NOT `rs_d`; **`dbus_le` = NOR(`cs_d`, `bd2_e_n`)** (PR #17's lead traced
  again on Fable): the data input latches are open while E is high and the chip is selected; the read strobe
  **`rd_data_e` = NOR(`bd2_e_n`, `cs_d`, `bd2_rw_n`, `bd2_rs_n`)**, and below the data bus column its driver
  **`d_hiz` = NOT `rd_data_e`** (two inverters and a push-pull stage of wide transistors, its supply metals drawn
  to `inrow`'s ground rail and `dbus`' VCC rail). With `cdp4`'s read path the loop from the registers to the pins is
  closed: the chip drives D0-D7 exactly while E is high in a read of the data register by the selected chip (the
  pins' senses believed).
- **R8's bits 4-7 reach two two-bit decodes in the bottom-centre logic** (`bc1` piece `s01w`, `tc1` run 12, `bc2`
  runs 2-3; firm joins, all eleven equations firm): the wire `bc1` called s0 = the wire `tc2` called m6404 = `r8_b5_q`, the wire `bc1` called s1 = the wire `tl6` called p6187 =
  `r8_b4_q`, so `bc1`'s decode is of bits 5,4 and `bc1_dec01_n` (bits 5,4 = 1,0) selects DISPTMG's delayed term
  (`eof`'s open point "what `r8_b5_q` and `r8_b4_q` are" is answered); the wire `tl6` called p6101 = `r8_b6_q`, `r8_b7_q` =
  `r8_b7_q` feed `bc2`'s decode (`bc2_e15343`, `bc2_e15517`, `bc2_e15690`: low for 0,0, 0,1, 1,0; believed the
  cursor skew). Believed, from the datasheet's tables: the DISPTMG and cursor skew fields.
- **`bc2`'s centre block, y 14890-16370** (runs 2-12): besides the decode, `bc2_e14955` = NOT `r10_b6_q`,
  `bc2_e15864` = NOT `eof_w17000`, on the W rail `bc2_w15042` = NOR(`lc2_w9079`, `r10_b6_q`), `bc2_w15216` =
  NOR(`lc2_w9125`, `bc2_e14955`), a six-input NOR `bc2_w15739` (firm) and a cross-coupled pair with an inverter that
  as extracted latches `bc2_w15739` (marked: the ties, AMB-064). Seven bus lines of R10 end to end into it. The W
  rail is labelled `vss` by its gates' build only; its supply join is not found.
- **`bc4`** (runs 1-5): the three decode lines to their ends; two mirror-image NORs at y 17127, `bc4_w17127` =
  NOR(`bc4_m17040`, `bc2_e15517`) (firm) and `bc4_e17127` = NOR(`bc4_m17062`, `bc2_e15690`) (marked: its tie,
  AMB-066); `bc2_e15343` ends on its own pad (9554,17518) (ten `?M` on its way, AMB-065).
- **Re-reads**: R1 done above y 16740 (`bd1`), R2 (`bd3`) and R3 (`sel`) done, each found as drawn with
  `tools/bd1_audit.py` and a full review; `sel`'s re-read turned two stretches of `rsel2`'s thin metal into `?M`,
  so `rsel2_n` = NOT `rsel2` is no longer firm (AMB-063). `bd1` run 3 drew track k4 on to (13259,16738) and `rst_a`'s
  load at (13628,16626).

Reviews: `bd1` round 1, `bd2` rounds 1-2, `bd3` round 1 (no findings), `sel` round 1, `busc` rounds 1-2, `bc1` round
1, `tc1` round 1 (no findings), `bc2` rounds 2-18 (rounds 10-11 of run 7 changed connections, all fixed, round 12
clean; round 14 found two undrawn pull-downs, added and checked in round 15), `bc4` rounds 1-6; fresh Fable 5.2
agents; no other finding changed a connection. `notes/operation.md`: the tracers' own edits stand (the read strobe,
`d_hiz`'s driver, the two decodes); the three rows that `tc1`'s merge (673ea7b) dropped by a conflict resolution
were restored word for word by b69760d and are present.

Applied: master list rows `sel` (R3 done; geometry of its own cells to fix when the gate columns are opened, with
`bd3`'s reviewer's T15 contact), `bd1`-`bd3` (runs 3 and R2; the head's "undrawn" load and "start with R1, R2"
updated), `cdp4` (continue), `busc` (runs 1-2), `dbus`, `dpad`, `dlat`, `tc1` (run 12; its `?M` closed), `tcw`
(continue) (its "small task" done), `busl`, `eof` (`r8_b5_q` / `r8_b4_q`), `trunks` (continue), `bc1` (continue),
`larr` (continue) (a thin metal x 2453-2465 seen by `bd1`'s audit, drawn by no package), `bc2`-`bc4` (`bc2` runs
2-12 and `bc4` runs 1-5 with `bc4`'s Next in order of worth; the W rail's supply as an open item) and the `rename`
row (proposed: `tl6_p6101`, `tc1_bus2814`, `busl_x6603` -> `r8_b6_q`; `tl6_p6143`, `tc1_bus2858` -> `r8_b7_q`;
`tl6_p6187` -> `r8_b4_q`; `tc2_m6404` -> `r8_b5_q`; `tcw_m6278` -> `tc1_m7100`). **Re-read list**: R1 done above
y 16740 (the diagonals y 16740-17100 open), R2 and R3 done, R10 nine of 13 lines followed; R4 gets `bd1`'s read-only
survey of `trunks` as a starting point; R20 extended (a thin metal over a framed box or a row's two edges reads
like a pad; `follow.py`, `cdp4_candh.py`, `cdp4_padc.py` fire on it; `bc2` run 7 drew one); R26 extended (the
follower runs from an end pad onto another wire, and stops at a corner; `bc2`'s "(follower: ...)" ports); R41 gets
`rsel2`'s metal and `bc2_e15343`'s; R42 gets `bd2`'s left column (drawn without a "chips disagree" reading).
**Guide**: traps 27 (the bright - dark - bright pass-over) and 30 (the follower's end-pad jump and corner stop)
extended; `tools/bd1_audit.py` added to the per-block tools worth using anywhere. **Ambiguities**: AMB-063 (`rsel2`'s
two `?M`), AMB-064 (the ties of `bc2`'s W-rail latch: the block's 12, 14, 15, 16), AMB-065 (`bc2_e15343`'s thin
metal: `bc2`'s 17, `bc4`'s 1), AMB-066 (`bc4_e17127`'s tie: `bc4`'s 2) new; AMB-014 (`tcw`'s rail one metal with
`tc1`'s ground) and AMB-056 (`dbus_le`'s driver traced, a NOR, as its "would settle it" asked) updated. `bd2`'s
Ambiguities 11-14 and `busc`'s 1 (closed by run 2) are local. Corrections sections in the notes of `cdp4`, `dlat`,
`dbus`, `dpad`, `trunks`, `eof`, `busl`, `tl6`, `tc2`, `tlb`, `cdp1`, `tcw` and `bc1`; and `cdp4`'s proposal
done as given: seven citations of scratch scripts in the notes of `cdp3` and `eof` now point at
`tools/cdp4_*.py` and `tools/eof_tee.py`. Floor plan: `busc`'s new fragment and `bd2`'s replace no coarse block of
`floorplan.txt` (none covers x 15850-17450, y 16529-17965 any more); `bc2`'s and `bc4`'s lie inside the coarse
"bottom-centre logic" block, which other pieces still need; nothing trimmed. Ports (`tools/ports.py --prefix`, on
main as it stands): `bd2` 5 meetings (`dbus_le` meets `cdp4`'s, `rd_data_e` `busc`'s), 7 without a partner (the
risers' south ends, rails); `busc` 3 meetings, 4 without (`d_hiz` joins `dpad`'s line, which has no ports file; the
VCC vertical's south end; rails); `bc1` 8 meetings, none without (both ports at 0 px on `busl`'s; the "NAMES DIFFER"
lines are the aliases and neighbours 31-34 px away); `tc1` 38 meetings, 41 without; `bc2` 29 meetings, 17 without
(the latch's inputs, the rails' ends); `bc4` 3 meetings (the three decode lines on `bc2`'s), 10 without; `bd1` 3
meetings, 1 without (`rc_eq_r6` at (13259,16738)); `cdp4`, `sel`, `bd3`: no change.

**Not applied, for the owner**: (1) `bd3`'s two geometry-only proposals for other packages' trace files
(`trace/sel.txt`: the contact at T15's lower end and the metal's end; `trace/trunks.txt` line 159 drawn at y 16992,
its centre y 16998) and `busc` run 2's (`trace/inrow.txt` line 8's comment; `dbus`' VCC rail to y 17018): written
into the rows of `sel`, `trunks` (continue) and `busc` for whoever next opens those files. (2) Tool proposals:
`tools/mergecheck.py` to refuse a tracked note that cites `cache/scratch/.../*.py`, and the authors of about twenty
such scripts (in the notes of `eof`, `dbus`, `busl`, `bl0`, `tl2`, `tl3`) to commit them as `tools/PREFIX_*.py`
when they next open their package (`cdp4`); `tools/signals.py --docs` to skip a journal line that names
`tools/rename.py`, so that a refresh's catch-up line cannot block the gate (`cdp4`); the gate to warn, after "main
fast-forwards", of lines of `notes/operation.md` and `notes/signals.md` that are on origin/main and not on the
branch (`bc2` run 9, after the slip of 673ea7b). No shared tool was changed. (3) The renames above wait for the
refresh.

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931
transistors, 0 errors, 0 warnings; 0 names outside the glossary; 1 open join (old name `ck_a_u`); `tools/signals.py --docs`:
no former names in the documents. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue
row 0.4%.

## 2026-11-29 20:31 UTC  Handoffs: Tom Seddon's of 2026-11-28 (`bd2` runs 4-11, `bd1` runs 4-6, `bd3` runs 3-4)

Thirteen handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), all Tom Seddon's
(tom-seddon), traced on Fable 5.2 on 2026-11-28 from 03:06 (the claim of `bd2`) to 13:38 +0000 under one claim per package and merged that
day: `bd2` runs 4-11 (eight files, cdf4ed2 .. f63beb9), `bd1` runs 4-6 (4b81126, 9f351b0, c2b5513) and `bd3` runs 3-4
(c3af22f, 0947573). **All three claims released**: the Queue row `bd1`-`bd3` is done as far as the photos allow, except
R1 below y 16740, which lies in `eof`'s claimed region.

Full extraction after the group (at 8787cef, the handoff commit after its last merge): 2,547 nets (was 2,539 after
group 1), 4,930 transistors (4,908: 22 new, `bd2` 5, `bd1` 17), 0 errors, 0 warnings; 999 of 1,463 equations firm (993
of 1,456); 116 nets joined only through uncertain items (110), 1,240 uncertain items (as before: `bd2` and `bd1` added
some, `bd3` removed 24 and `bd1` run 6 three). Main as it stands (66c5b2a, with the later groups' merges): 2,528 nets,
4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm; 113 nets joined only through uncertain items,
1,192 uncertain items. Spot checks of the overlays (`cache/scratch/refresh/hR-20261128-*.png`; the drawn shapes lie on
the features): `bd2`'s inverter `wr_addr_sel_n` and its tie (`bd2r5-ggs`), `d7_c`'s capacitor and the two spare
rectangles (`bd2r11-d7c`), `bd1`'s latch on R0's match with the hold device's `?D` items (`bd1r5-eol`), `bd3`'s R13
select buffer (`bd3r4-rbuf`).

What they establish (from the tracers' notes; marks as there):

- **The address register's load strobe is a transparent latch of `wr_addr_sel`, open while E is high** (`bd2` runs
  4-5; marked: three ties and a pass-over, AMB-067): `ar_load_n` = NOT(`wr_data_e_n` OR (`e_b` AND `wr_addr_sel`)),
  `wr_data_e_n` = NOT(`ar_load_n` OR (`e_b` AND `wr_addr_sel_n`)), `wr_addr_sel_n` = NOT `wr_addr_sel` (a new inverter),
  `ar_load` = NOT `ar_load_n`. Run 4 first read it as a set/reset pair cleared only by a data write (not believed);
  run 5 found run 2's join of the upper stack to `wr_data_sel` drawn across 26 px of field and withdrew it.
- **Every part of `bd2`'s runs 1-2 has now been reviewed** (runs 6-10): found as drawn except that one join (R57);
  `wr_data_sel` = NOR(`rw_d`, `bd2_rs_n`, `cs_d`), `wr_addr_sel` = NOR(`rw_d`, `rs_d`, `cs_d`), the strobe latch and
  `wr_stb_n` = NOT `wr_data_lat` stand; `wr_data_sel_n`'s thin metal is `?M` over two boxed cells (run 8). Run 11:
  `d7_c` ends on a capacitor like `d0_c`..`d6_c`; two unstrapped spare rectangles; no transistor.
- **`rst_ck`, `rst_rc` and `rst_lat` are not reset copies** (`bd1` run 5, piece `eol`; marked: a load's tie): the dense
  group of `bd1`'s gate column is a latch on R0's match (pass transistor on `ck_out`, inverter, a hold device,
  AMB-068), and line X's driver is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`). So the three lines are high in reset and at
  every character but the one in which the latched R0 match is high, once per scan line, when they are low. This
  reinstates, with a trace behind it, the strobe once per scan line withdrawn on 2026-11-19, inverted and with the
  reset folded in; it changes AMB-060, AMB-062 (reading (b), one `ck_b` pulse held off per line, is no longer
  excluded) and R56's first item, and what several blocks concluded (R59). The sense in R0's character rests on
  whether `h_eq_r0` is high on a match (not re-read).
- **A second copy of the latch on R4's match, on R0-half's match** (`bd1` run 4), whose upper node runs 4,900 px to
  `eof`'s `eof_w16432`: `eof_w15955` = NOR(`ck_out`, `eof_w16432`) is the latched R0-half match passed while CLK is high
  (believed: the half-line point of the interlaced field's vertical sync). Run 6 re-read line X's driver; no change.
- **`bd3`'s units are all drawn from the photos** (runs 3-4): the R12 and R13 strobe pairs are `bd3`'s own cell with
  real loads, the R13 select buffer is drawn in place of `sel`'s schematic cell, inverter pull-downs are 43-44 wide
  where 123-134 were drawn (the bar lies on field outside the rail), the column's pitch is 304; no `?` item is left in
  `trace/bd3.txt` and no connection changed. `sel`'s own six cells above have the same faults (R60).

Reviews: `bd2` rounds 3-10, `bd1` rounds 2-5 (round 4 a fix check), `bd3` rounds 2-3; fresh Fable 5.2 agents; no
finding changed a connection (geometry-only fixes checked with `tools/sameconn.py`). `notes/operation.md`: the
tracers' own edits stand (`bd2` runs 8-10 on the common strobe; `bd1` run 4 on `h_eq_r0half` and `ck_out`, run 5 on the
Clocks rows and `h_eq_r0`; `bd3` run 4 on `wr_r#`); as `bd1` run 5 says, its other rows on `ck_b`, track A, `ck_out`,
the Counters, "Reset from the pins" and "Not established at all" still read the three lines as reset copies: for the
refresh.

Applied: master list rows `bd1`-`bd3` (runs 4-11, 4-6, 3-4; marked done but for R1 below y 16740; the head's question
on the latch gated by `rst_lat` answered), the Wave-1 rows `bd1`, `bd2`, `bd2` (rest) (done), `bd3` (its "strobe =
NOT e_b" marked withdrawn, as its notes have said since 2026-11-15), `areg`, `sel` (R60 and a proposal for its file),
`regs` (a proposal for its file), `dbus` (`d7_c` followed), `busc` (two leads done, new leads east of x 16490 and the
west-going bundle), `eof` (its bus metal y 18420-18440 drawn by `bd1`; R59), `trunks` (continue), `tr1`/`tr2`,
`tl1`-`tl6`, `tla` (continue), `mra` (continue), `tcw` (continue), `bc2`-`bc4` (each a pointer to R59) and the
`rename` row (proposed: `wr_data_e_n` -> e.g. `ar_load_lat`; `rst_a_n` -> e.g. `eol`, its inverses -> `eol_n_ck`,
`eol_n_rc`, `eol_n_lat`). **Re-read list**: **R57 new and done** (`bd2` runs 1-2 round the gate group: proposed by
run 4, worked off by runs 5-10, one join wrong); **R58 new** (a gate band drawn on to a pad at its own height across
unmeasured ground; blocks traced before reviews were required); **R59 new** (every package that reasoned from "`rst_ck`
/ `rst_rc` / `rst_lat` is a reset copy"); **R60 new** (`sel`'s right-hand gate column: schematic loads, pull-downs
three times too wide, a pitch of 300 for 304); R1 (its rest lies in `eof`'s region), R4 (`bd1` run 4's count of
`ck_out`'s contacts) and R56 (its first item answered from the driver's side) extended. **Guide**: trap 33 extended
(the band drawn to a pad at its own height, R57/R58); trap 28's inverted clean shot noted once more at `bd1`'s rail.
**Ambiguities**: AMB-067 (`bd2`'s address latch: three ties and a pass-over; run 4's set/reset reading kept as its
history, not entered) and AMB-068 (the hold device of the latch on R0's match) new; AMB-060 restated and AMB-062
updated for R59. The blocks' local ambiguities (`bd2`'s 16-44, `bd1`'s of runs 4-6, `bd3`'s of runs 3-4) stay local.
Corrections sections in the notes of `areg`, `dlat`, `dbus`, `eof`, `trunks`, and of `tl1`, `tl3`, `tl4`, `tl6`,
`tcw`, `fld`, `clock` (each carries the coordinator's correction of 2026-11-19 "track A / line X ... is the reset",
which `bd1` run 5 corrects in turn: of the three only the first through line is `rst_a`). `mra`'s and `tla`'s notes
state no `rc_step` equation (it is in `notes/operation.md`); nothing added there. Floor plan: the fragments of
`bd2` ("address load latch", "address decode inverter", D7's capacitor), `bd1` (the gate column's units) and `bd3`
(the strobe cells and the R13 buffer, re-bounded) replace no coarse block of `floorplan.txt` (none overlaps them);
nothing trimmed. Ports (`tools/ports.py --prefix`, on main as it stands): `bd2` 5 meetings (`dbus_le` with `cdp4`,
`rd_data_e` with `busc`, `d7_c` with `dbus` at 0 px; listed and not joins: `ar_load` against `dlat`'s `dl7_q_n`, 26 px,
and `d7_c` against `dbus`' `rd_b0`, 28 px, two parallel metals each), 7 without a partner (`wr_stb_n`, whose partner
`sel` has no ports file; the rails and the four inputs at y 17400); `bd1` 3 meetings (`eof_w16432` with `eof`'s at
0 px; against `eof_w17734`, 33 px, not a join; `vcc` with `bd3`), 1 without (`rc_eq_r6`); `bd3` (its ports file new)
11 meetings, all same name, 27 without (the west-going bundle at x 14090, the track entries from `sel`, the rails).

**Not applied, for the owner**: (1) edits to other packages' files, written into those rows: `trace/sel.txt` (R14's
and R15's pairs as `bd3_rwr` at 0,-304 and 0,-608: R60), `trace/regs.txt` line 372 (`rsel13_buf`'s poly about 8 px
east of its drawn line), `ports.d/dbus.txt` (`d7_c`'s direction `?` -> `out`), `ports.d/eof.txt` (`eof_w16432`'s
direction `?` -> `in`). (2) `notes/operation.md`'s rows that still call the three lines reset copies: for the
refresh. (3) The renames above wait for the refresh; `h_eq_r0`'s sense on a match bears on them. No tool proposals
(three remarks on tools' limits, in `bd2`'s notes: `tools/cdp4_candh.py` says PAD where a thin metal crosses an open
row's two edge lines, `tools/bd2_cmap.py` prints `o` for open diffusion in chip 2's metal shot, `tools/textmap.py
--acid`'s fourth map prints a dark-red outline as `F`).

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931
transistors, 0 errors, 0 warnings; 0 names outside the glossary; 1 open join (`ck_a_u`); `tools/signals.py --docs`: no former names in the
documents. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-29 20:50 UTC  Handoffs: Tom Seddon's of 2026-11-28/29 (`tla` runs 2-14)

Thirteen handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), all Tom Seddon's
(tom-seddon), `tla` runs 2-14, traced on Fable 5.2 under one claim from 2026-11-28 13:40 to 2026-11-29 01:47 +0000 and
merged as each run finished (8ffd7ea .. 5bb0522; review rounds 4-17, each a fresh Fable 5.2 agent). **Claim released**
with run 14: the package is finished as far as the photos allow. The runs worked off, in the master list's order, every
re-read item that names `tla` (R11, R19, R23, R29, R30, R32, R33, R38-R42), then followed the file's two wires south to
their ends and drew the supply metal at the rails' foot.

Full extraction after the group (at 8d3f99d, the handoff commit after its last merge): 2,543 nets (was 2,547 after
group 2), 4,931 transistors (4,930: run 2's load of `rcs_mu`), 0 errors, 0 warnings; 1,004 of 1,464 equations firm (999
of 1,463); 119 nets joined only through uncertain items (116), 1,257 uncertain items (1,240: thin E's ten `?M` and thin
W's nineteen, less the `?D`/`?P`/`?B` items made firm). Main as it stands (738f495, with the later groups' merges):
2,528 nets, 4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm; 113 nets joined only through
uncertain items, 1,192 uncertain items. Spot checks of the overlays (`cache/scratch/refresh/hR-2026112*-tla*.png`; the
drawn shapes lie on the features): run 5's `?P` foot of the gate `tla` called iso2958 onto the tie box of `rcs_b1`'s plate arm
(`tla5-iso`), run 13's end pad of thin W (2697,6413) with its poly row east and rail R2's foot (`tla13-wpad`), run 14's
box with a poly tab on node N under `rcs_cond_inv`'s metal (`tla14-nbox`).

What they establish (from the tracer's notes; marks as there):

- **R40 done** (runs 2-3): in the middle cluster's east column the "diffusion column just east of the rail" x 4052-4110
  was the open gap to the thin metal, which reads at 2.5x as an outlined box; units A and C are rail gates, so
  **`rcs_mu` = NOT `ra_eq_r9` has its load** (firm; the one transistor added) and **`rcs_in1` = NOT `rcs_mv` is firm**;
  `rcs_mn3852`'s lower pull-downs are 36 wide on the column x 4072-4108. In the first cluster the columns are real and as
  drawn; the VSS join (3020,3500) firm, so `rcs_b1` firm.
- **The gate `tla` called iso2958 has its feed** (run 5; believed, one `?P`; AMB-022 adopted): **`rcs_u3425` = NOR(`rcs_bc3460`,
  `rcs_b1`)**, a cross-coupled pair with `rcs_b1`, cleared while `rcs_x1` or `rcs_a2` is high, set while `rcs_bc3460` is
  high with both low. The step formula gains the latch's state: step = `rcs_in1` OR (NOT `rcs_e4` AND (NOT `rcs_e3` OR
  (NOT `rcs_a2` AND NOT `rcs_b1`))); it differs from the old one while `rcs_e3` is high and `rcs_e4`, `rcs_a2` low.
  `tl3`'s mirror image of the pair is read the same way (AMB-030).
- **The rail gates and loads** (runs 4-9; R23, R42, R30, R32): six pull-down widths, two with a second part beyond the
  rail (R23's method extended); all fifteen loads read at their own place: four ties drawn by analogy are boxes on the
  plate's top or bottom edge (same nets), so **`rc_stepreq_n` = NOR(`rcs_in1`, `rcs_in2`, `rcs_in3`) is firm**, and
  `sl_l3` = NOT `rcs_u3288` and `tla_w3505` = NOT `r3_hi_zero` are firm. Thin E is `?M` at ten places (run 6), so
  the selector's gates reach the wire from the far side of the die only through uncertain metal (AMB-032).
- **The bus field and the rest** (runs 11-12; R32(a), R38, R29, R39, R11, R19, R33): as drawn; the `clk_tl` link
  between bus lines B and D is one plate; the two "boxes without a poly" are buried contacts whose poly joins nothing;
  `tools/opendiff.py` does not see open diffusion in this region (R19's own check caught it).
- **Thin metal W is the top of the scan line counter's L3 line** (runs 8-10, 13; marked): one metal from its contact
  (2738,3027) to a pad with a contact at (2697,6413), `?M` at nineteen places, no contact on the way (at `tl1_ub`'s tie
  boxes the box lies west of W in the open: AMB-026); the pad's poly row runs 860 px east into `ur`'s piece and to the
  pad (3757,6410), so **`sl_l3` = NOT `rcs_u3288`** = `rcs_bd3330` OR NOT `tl4_w3113` (the inverter's output label, u3288_n, aliased onto it;
  AMB-033, and `ur`'s survey reading of the line, R44). Believed, not traced: this restarts the scan line count when the
  row counter steps.
- **The wire `tla` called w3376 = `c4l3_co`** (run 13; firm): the selector's first data input is the 4-bit counter's carry out, so
  **`tla_w3417` = NOT((`r3_hi_zero` AND `c4l3_co`) OR (NOT `r3_hi_zero` AND `amr_eq_r3`))**. Believed: if `c4l` is the
  VSW counter, the data sheet's "0 means 16", `r3_hi_zero` saying that R3's high nibble is zero.
- **Run 14**: the supply metal of the strip y 6350-6560 (rail R2, VCC, ends at y 6461 and is fed from `ur`'s VCC rail
  x 3110; R1 runs on into `ur`'s x 2634 and links east to x 3021), the outlines noted in passing, and an undrawn
  buried-contact box with a poly tab on node N of `rcs_n4200`'s unit (3046-3084, 4191-4213) under `rcs_cond_inv`'s
  metal, found by review round 16 against the copy 779 px north; it joins nothing.

Nothing in the group reasoned from "`rst_ck` is a reset copy" (R59): `rst_ck` appears only as the net a contact of the
thin metal x 4099-4111 would reach (AMB-033). Reviews: rounds 4-17; no finding changed a net (round 16's box added a
contact and changed no net). `notes/operation.md`: the tracer's own edits stand (run 2's row on `rcs_in1`, run 3's on the
first cluster's east column, run 5's and 7's on `rc_stepreq_n`, run 6's and 8's on the selector, run 13's on the resets,
"Reset", the selector and `amr_eq_r3`).

Applied: master list rows `tla` (Wave 1: done, its Left list worked off) and `tla` (continue) (**done 2026-11-29**, runs
2-14 as its history, what is left at the end; the handoff's proposal to remove the row not taken: done rows stay for
their notes; its `busl` run 17 item done), `tl1`-`tl6` (thin W done from `tla`'s side; the rails' feet; for `tl2` a
geometry and a port proposal, for `tl3` stale comments), `ur` (continue) (**`sl_l3`'s source followed**; `c4l3_co`'s load;
geometry seen in `trace/ur.txt`) and `ur` (Wave 1), `larr` (continue) (`clk_tl`'s driver, the left column's ground metal,
the rail gates beside the upper rows), `amr` (`c4l3_co`) and the `rename` row (the aliases noted for the refresh; no
rename proposed). **Re-read list**: **R29 and R40 done**; R11, R19, R23, R30, R32, R33, R38, R39, R41, R42 each marked done
for `tla`, with what was found; R19 gets `tools/opendiff.py`'s blindness in the top-left logic and the chip-2 rule; R23's
method gets the profile for a second part; R32's scope gets "the standard one" and its method the tie on the plate's
edge; **R39 extended** (a buried-contact box under a signal metal is not found by a sweep of views: compare each
box-with-tab with the same place in every unit of the build, `tl3`, `tl5`, the middle and right clusters); R41's method
gets `tools/tl3_thin.py`'s limits; **R44: `sl_l3`'s line moved to the front**, with `ur`'s slave-clock column and rails'
tops. No new item. **Guide**: traps 17 (a box drawn wider than its outline makes an uncertain join read firm), 27 (the
thin-metal tool's limits; a metal half on a poly column), 28 (the open gap between a rail and a thin metal reads as an
outlined box; a rail gate's box edge 9 px beyond the rail's; the pink beside a gate band) and 40 (the box under a signal
metal that a sweep misses) extended. **Ambiguities**: AMB-022 (reading adopted: the foot, `?P`), AMB-025 (W has no
contact on the way), AMB-026 (`tl1_ub`'s boxes lie west of W), AMB-030 (the two readings agree; the boxes of the
pattern), AMB-032 (thin E's ten `?M`) and AMB-033 (thin W's nineteen, on which `sl_l3` = NOT `rcs_u3288` rests: entered
there as runs 13-14 proposed, not as the new entry run 10 offered) updated; none new. The block's local ambiguities
(runs 2-14) stay local. Corrections sections in the notes of `tl1` (thin W, the `tl1_ub` boxes, the rails' feet),
`tl2` (the step formula's cancellation, the oval, the port `c4l3_co`, a geometry remark), `tl3` (stale comments,
Ambiguity 3, rail gates' sizes) and `ur` (`sl_l3`'s source, `c4l3_co`, the chain column's strips, geometry). Floor plan:
`floorplan.d/tla.txt`'s new lines (thin W, the row to `sl_l3`, `c4l3_co`'s route, the supply links) replace no coarse
block of `floorplan.txt` (none overlaps x 2440-5060, y 2940-6620); nothing trimmed. Ports (`tools/ports.py --prefix tla`,
on main as it stands): 8 meetings (the three supply ports at y 6350 with `tl1`'s and `tl2`'s at 0 px, `c4l3_co` with
`tl2`'s, `r3_hi_zero` with `tl2`'s; listed and not joins: `rcs_mn3852`'s top against `ck_out`'s row port of `tl3` and
`tl4`, 36 px, and `vcc` / `c4l3_co` against their neighbours, 37-39 px), 19 without a partner (the four supply ports
and `sl_l3` / `c4l3_co` at `ur`, which has no ports file; the rows from `tl2`, whose file has no line for them).

**Not applied, for the owner**: (1) edits to other packages' files, written into their rows: `trace/tl2.txt`
`P 2938,4107:2990,4130` about 5 px north of its band; `ports.d/tl2.txt` `tla_w3376` direction `?` -> in, and no partner
lines for the four rows at x 3395-3400; `trace/tl3.txt`'s two comments naming `tla`'s old rectangles; `trace/ur.txt`
(the slave clock's column 14 px east, the blob 8 px generous, the rails' comment and the rail x 3274 10 px west). (2) A
tool proposal: an option of `tools/opendiff.py` that drops the clean shot's green test (run 12); and a question for the
tools, not tested (run 5): whether a join made by `@alias` across a `?` with the alias's label on firm geometry reads
FIRM in `tools/unsure.py --equations`. (3) The glossary row `rcs_mu` could say "firm since 2026-11-28, load drawn" (run
2): for the refresh. (4) No rename proposed; the aliases (iso2958 of `tla`'s gate, thin_w of W's lower piece, u3288_n of the inverter's output, `c4l3_co`) are in
the `rename` row for the refresh's look.

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931
transistors, 0 errors, 0 warnings; 0 names outside the glossary; 1 open join (`ck_a_u`); `tools/signals.py --docs`: no former names in the
documents. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-29 21:06 UTC  Cost tool: two responses of `eof` run 72 excused from the model check

By the owner's decision (asked in the `/trace6845` session that resumed `eof`, on Fable 5.2): `tools/costs.py` has a
table `EXCUSED` of single API responses, by message id, that count as coordination whatever commit follows them, each
with what it did and why nothing rests on it; the report lists the ones it met under `"excused"`. It holds two
entries, both of `eof` run 72, 2026-11-25 22:43:57 and 22:44:16 UTC: in this checkout the turn started by review round
86's completion notification ran on Opus 5.5 (the model `.claude/settings.local.json` pins for coordination) instead
of the skill's Fable 5.2. The first response ran one read-only measurement (`tools/t.sh eof px.py col`,
`tl5_tracks.py h`); the second noticed the model and stopped. Nothing was edited or decided on that model: the
measurement was run again and the reviewer's finding judged again on Fable before the fix (run 72's handoff says so).

Why a table and not a waiver of the gate: with those two responses in the transcripts, check 8b of
`tools/mergecheck.py` failed `eof` from this account for good (run 72 stopped there on 2026-11-26 with every other
check passing but a former name in this journal, since corrected), and the rule it guards, that only Fable 5.2
traces, was kept in substance. The table is a record of exceptions, not a way round the rule: a response whose
result went into a trace or a note does not belong in it. Before: `eof` 791 Fable and 2 Opus responses; after: 791
Fable, and the two under coordination. No other package's record changes. Run 72 is merged through the gate next.

## 2026-11-29 21:14 UTC  Handoffs: Tom Seddon's of 2026-11-29 (`tl1` runs 6-10, `tl2` run 6, `tl3` runs 13-22)

Sixteen handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), all Tom Seddon's
(tom-seddon), traced on Fable 5.2 on 2026-11-29 from 01:50 to 13:18 +0000, one package after another, each merged as
its run finished: `tl1` runs 6-10 (486958a .. 79f8651), `tl2` run 6 (28e6b90), `tl3` runs 13-22 (ab2650b .. 6fecc74).
Review rounds: `tl1` 6-10, `tl2` 10, `tl3` 15-25, each a fresh Fable 5.2 agent; none found anything that changed a net
(`tl3` run 19's round 21 found one undrawn contact on a supply box, added; geometry-only fixes checked with
`tools/sameconn.py`). **All three claims released** (`tl1` with run 10, `tl2` with run 6, `tl3` with run 22): each
strip is finished as far as these photos go. The Queue row `tl1`-`tl6` is shared with `tl4`, `tl5`, `tl6`, whose
handoffs (Matt Godbolt's `tl5` among them, interleaved in time with `tl3`'s) are the next group's.

Full extraction after the group (at 6fecc74, its last merge, in a temporary worktree): 2,528 nets (was 2,543 after
group 3: fifteen joins, all `tl1` runs 6-8's force line), 4,931 transistors (as before: no transistor added in the
group), 0 errors, 0 warnings; 1,025 of 1,464 equations firm (1,004); 113 nets joined only through uncertain items
(119), 1,222 uncertain items (1,257). Main as it stands (3cf49cf, with `eof` run 72 and the next group's merges): 2,528
nets, 4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm; 113 nets joined only through uncertain
items, 1,193 uncertain items. Spot checks of the overlays (`cache/scratch/refresh/hR-20261129-*.png`; the drawn shapes
lie on the features): `tl1`'s pad (2697,7780) with the force line south of it and its `?M` over the tie of `clk_tl`'s
load (`tl1r6-pad`), `tl2`'s two tie boxes (`tl2r6-ties`), `tl3`'s foot of the pair's join onto the tie box
(`tl3r14-pj`).

What they establish (from the tracers' notes; marks as there):

- **The MA force line is the reset** (`tl1` runs 6-8): `tl1_w5978`, the clear of the latch that gates R5's match, runs
  south from the strip by a thin metal x 2327, a pad (2326,7779) and a poly row to a pad (2697,7780), and from there
  is the left column's thin metal x 2690-2705 past the force pads of all fourteen MA copies (each a tab), with a detour
  west round the cells between MA8 and MA9 (poly row y 13852, thin metal x 2279-2292, poly row y 14785), onto `bl0`'s
  pad (2700,15999), where **`rst_ma` = NOT `rst_n`** arrives, to its end (2699,18731). So `ral_n1_m#` =
  NOR(`rst_ma`, `ral_a_m#`) for m0-m13 (firm): **the reset forces the output stages of all fourteen MA outputs**,
  and `tl1_w6022` = NOT(`rst_ma` OR `ck_out` AND `tl1_w5706` OR `tl1_w5841`) (marked by one `?M` over the tie of
  `clk_tl`'s load: AMB-069). The end is read as a stub with no contact (AMB-070). The track x 2697 carries three metals
  end to end (R44); the thin metal `tla` run 12 took for the left column's ground there is this line.
- **Every load tie of `tl1`, `tl2` and `tl3` is read at its own place and drawn firm** (`tl1` runs 9-10, `tl2` run 6,
  `tl3` runs 13-18; AMB-026): firm now `tl1_w4287`, `tl1_w4070`, `tl1_w4243`, `tl1_w5841`; `rcs_bd3330`, `rcs_n4200` and
  `rcs_cond_inv` = NOT `rcs_cond` (AMB-029, AMB-031 resolved); `tl3`'s latches A, B, C, the inverter, the pair's join
  (`tl3_w3803`, AMB-030 resolved), the six rail units' ties (`tl3_w3373` = NOT `ck_out`, `tl3_e4635`, `tl3_e3712`,
  `tl3_e3550`, `rcs_mn3852`) and the link to `rcs_mv`'s output box (`rcs_mv` = NOR(`tl3_w4546`, `tl3_e4852`) firm). The
  cells `tl1_ua` and `tl1_ub` keep their `?` ties for the copies elsewhere; the firm ties are drawn beside each `@inst`.
  Three `tl3` boxes had been drawn 15-25 px off "under the thin metal" from low zoom (same nets; trap 29).
- **What still marks the step terms** is only the thin metals' `?M`: `rcs_e4` by AMB-032 (every item of its gate is
  firm, `tl1` run 10), `rcs_a2`, `tl1_w4678` and `tl1_w4703` by AMB-033 (in the name of `rst_ck`), `tl1_w6022` by
  AMB-069. `tl3` runs 19-22 drew supply geometry and cut all three rails end to end (one contact added); no net changed.

R59: none of the group's runs reasoned from "`rst_ck` is a reset copy". The "reset copy" of `tl1` runs 7-8 is
`rst_ma` = NOT `rst_n`, a different line (from the pin, `busl` run 9); `rst_ck` appears in the group only in
equations as an input name (latch C, `rcs_a2`, `tl1`'s enable), and `tl3` run 21 used the new reading (`rst_ck` = NOT
`rst_a_n`) for AMB-033. `notes/operation.md`: the tracers' own edits stand (`tl1` runs 7-10: "Reset from the pins", the
MA outputs, the latches' rows; `tl2` run 6: the step logic's east column; `tl3` runs 14-18: the rows on the pair, latch
C, the rail inverters, term 1, `rcs_mn3852`, `rcs_mv`); its header counts are the refresh's.

Applied: master list rows `tl1`-`tl6` (the parts of `tl1`, `tl2`, `tl3` brought to their final state: all three done
2026-11-29; a paragraph for the group's runs; `tl1`'s claim region, which could not be widened, noted), `tla` (continue)
(a test for AMB-022, two geometry remarks on `trace/tla.txt`, run 12's "ground" corrected), `larr` (continue) (the
force line; the small undrawn units east of it at fourteen places, the thin metals across the detour, the rail's arm
y 18777-18822), `mal`, `ral` and `bl0` (the force line drawn; `bl0`'s two ports met) and the `rename` row (`tl1_w5978`
and the tabs that `mal` called frc_m0..frc_m13 aliases of `rst_ma`, no name proposed; the wire `tl1` called w4095 = `tl1_w4287` firm, may be merged;
proposed `rcs_cond_lat` -> `rcs_cond_inv`). **Re-read list**: R32 done for (c) in `tl1`, `tl2`, `tl3`; R33 a further
instance (`railprof.py` under `tl3`'s west rail); R34 extended (the line through a turned copy; the copy's shorter VSS
box); R35 extended (the copies read at `tl1`'s and `tl3`'s places, the method, three (b) measurements; `tl1` run 10's
offer to close (b) as measured not taken: kept for a pass that corrects the masters); R44 extended (the track x 2697's
three metals). No new item. **Guide**: traps 1 (grey-khaki field under a rail's middle), 4 (the fringed stripped
shots' line beside a thin metal; chip 2's darker footprint), 8 (measure at 1 px where two lines may merge), 17 (a
band's shape does not show a poly entering a box), 27 (a bright box centre is not metal), 28 (inverted at one copy of
a build; the tie build in the four shots), 29 (a feature is not under a thin metal until the metal is shown there)
and 34 (`textmap.py --acid`'s fourth map) extended; the runs offered most of these for "the coordinator's choice" of
trap, and each went where it reads. **Ambiguities**: **AMB-069 new** (`tl1_w5978`'s thin metal over the tie of
`clk_tl`'s load, `?M`: the one item between the reset and the latch's clear) and **AMB-070 new** (the force line's
south end: a stub, or a contact onto MA13's output poly); AMB-029, AMB-030 and AMB-031 resolved (drawn firm);
AMB-022 (`tl3`'s test proposed for it), AMB-026 (all ties of the three strips firm; the copies elsewhere left),
AMB-032 (now the only mark on `rcs_e4`; bright centres read as no contact) and AMB-033 (`rst_ck`'s source known, so
a contact would join two driven nets; what it marks) updated. The blocks' local ambiguities (`tl1`'s of runs 9-10,
`tl3`'s 7, 15, 16, 17) stay local, as the runs offered. Corrections sections in the notes of `tla` (run 12's
"ground"; the tie of `clk_tl`'s load; run 10's "line at x 2685"; run 6's table row; AMB-022's test; a contact 6 px
off), `ral` (Not done 3), `mal` (Not done 2, the stale comment), `bl0` (its two ports), `larr` (the force line, the
undrawn units and metals) and `tl1` (the cells' rail-box contact 13 px south at `tl3`'s copy). `notes/signals.md`'s
row `mal_frc_m#` was brought up to date by the tracer. Floor plan: `floorplan.d/tl1.txt`'s route pieces of the force
line and `tl3`'s VSS feed replace no coarse block of `floorplan.txt` (none overlaps them); nothing trimmed. Ports
(`tools/ports.py --prefix`, on main as it stands): `tl1` 36 meetings (`rst_ma` with `bl0`'s two ports at 0 px), 2
without a partner (`rcs_e4` into `tla`'s pad, `vss` R1 on north); `tl2` 86 meetings, 1 without (`vss` (3110,2500), the
plane on north); `tl3` 96 meetings (the new `vss` feed with `tlb`'s at 0 px), 5 without (the ports at y 6350 into
`ur`, which has no ports file).

**Not applied, for the owner**: (1) edits to other packages' files, written into their rows: `trace/mal.txt`'s
comment "each tab is a pad of its own, wiring not followed" (out of date); `trace/tla.txt`'s `C 4030,3348` about
6 px south of its hole and the tie `D 2700,7890:2725,7930` of `clk_tl`'s load wider than drawn; and, in `tl1`'s own
cells (used by six packages), the rail-box contact 13 px south (R35(b)). Group 3's items for `trace/tl2.txt`,
`ports.d/tl2.txt` and `trace/tl3.txt`'s comments were not taken up by `tl2` run 6 or `tl3`'s runs and stand in the
row. (2) R35(b): `tl1` run 10 offers to close it as measured; kept open. (3) The notes of `tl1` and `tl3` cite more
scratch scripts (`cache/scratch/tl1/r6_tabs.py`, `r6_centre.py`; `cache/scratch/tl3/r15_raw.py`, `r19_col.py`,
`r13_ring.py`): further instances for group 1's tool proposal (the gate to refuse such citations). No tool proposal
of the group's own. (4) The renames above wait for the refresh. (5) Not entered as an item (offered as an observation,
`tl1` run 10): a load whose plate is taller than its drawn diffusion, with lines across it in line with the VCC box's
edges, is as wide as the lines are apart; not looked for elsewhere.

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931
transistors, 0 errors, 0 warnings; 0 names outside the glossary; 1 open join (old name `ck_a_u`); `tools/signals.py --docs`: no
former names in the documents. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row
0.4%.

## 2026-11-29 21:32 UTC  Handoffs: Matt Godbolt's `tl5` runs 3-5, Tom Seddon's `tl4` runs 13-19 and `tl6` run 2 (2026-11-29)

Twelve handoff files, applied by the coordinator (on Opus 5.5; coordination, no tracing), the rest of the strips
`tl1`-`tl6`, traced on Fable 5.2 on 2026-11-29 and merged as each run finished: Matt Godbolt's (mattgodbolt) `tl5` runs
3-5 (7aaec10, d794ca2, 19daf81; review rounds 3-5; **claim kept**, he goes on with R41), Tom Seddon's (tom-seddon) `tl4`
runs 13-19 (6b9ecec .. 9a99d0c; review rounds 14-20; **claim released** with run 19: the strip is finished) and `tl6`
run 2 (9261d37; review round 3; **claim released**). Each review a fresh Fable 5.2 agent; none found anything that
changed a net (geometry-only fixes checked with `tools/sameconn.py`). `tl5` has two handoffs for its merge 19daf81,
written a minute apart: the earlier (`tl5-20261129-123822-19daf81.md`) holds run 4's text again, word for word, and the
newer says so and replaces it (the tracer's session ran `tools/claim.py done` on an old scratch file after the write of
the new one failed); the newer, run 5's, is applied and the earlier removed without applying.

Full extraction after the group (at 9261d37, its last merge, in a temporary worktree): 2,528 nets, 4,931 transistors (as
before: no transistor added in the group), 0 errors, 0 warnings; 1,047 of 1,464 equations firm (1,025 after group 4);
113 nets joined only through uncertain items (113), 1,192 uncertain items (1,222). Main as it stands (ffab4cc, with
`eof` run 72 merged after 9261d37): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm;
113 nets joined only through uncertain items, 1,193 uncertain items. Spot checks of the overlays
(`cache/scratch/refresh/hR-20261129-tl*.png`; the drawn shapes lie on the features): `tl5`'s top inverter's tie box
under W (`tl5r5-ti`), `tl4`'s lobe box with its stub under the metal of `tl4_w3245` (`tl4r19-lo`, clean and metal
shots), `tl4`'s plate-to-pad join `P 4850,4690:4900,4702` on the dark line between plate and pad (`tl4r18-ja`), and
`tl6`'s crossing field's five polys on their columns after the move (`tl6r2-cross`).

What they establish (from the tracers' notes; marks as there):

- **Every load tie of `tl5` is read at its own place and firm** (`tl5` runs 3-5): the two inverters' below latch c
  (drawn outside the cell `tl5_inv`), the three latches' six (outside `tl1_ua` / `tl1_ub`), the top inverter's with its
  load's width (64/35; the first round's "field below y 3090" had been read on the strip's flank) and the NOR's (drawn
  by analogy since the first round, found as drawn). Firm now: `ras_o0_alt2` = NOT `tl5_w4503`, `tl5_w4937` = NOT
  `tl4_w4068`, `sl0` = NOT `sl0_m_n`, the six latch equations (`tl5_w3550`, `tl5_w3680`, `tl5_w4027`, `tl5_w4160`,
  `tl5_w4503`, `tcw_c`) and `rc_l3` = NOT `tl4_w3113`. Believed to an extent: the lower latch ties (chip 2 cannot
  show the box's west side under W) and the NOR's tail entry (chip 1's clean shot and `tl3`'s copies). `trace/tl5.txt`
  has no uncertain item of its own; W over the tie boxes (R41: fourteen stretches listed, not yet drawn `?M`; drawing
  them will mark `rcs_bc3460`) is the claim's next piece.
- **Every uncertain item of `tl4` is read at its own place and drawn firm** (`tl4` runs 13-19): the strip's load ties
  (the two inverters', the latch at y 3906-4390's two outside the cells, the three-input NOR's, the pair's lower load's,
  the NOR's at y 4990-5170, the strong inverter's, the second latch's three), several against a firm copy of the same
  build under a thin metal in `tla`, `tl1` or `tl3` found with `tools/findcell.py`; the pair's two `?P` joins "under
  pads' outlines", each one poly (run 18: the line between plate and pad is the load strip's edge under the poly; at
  gate 5's column each shot's line lies at a different place with poly in the others); and AMB-034's box (1), the upper
  node's unused output box, a buried contact with a closed poly stub and no contact to the metal (run 19). Firm now:
  `rcs_e3` = NOT `bd1_n2`, `tl4_w4025`, `tl4_w4113`, `tl4_w4243`, `tl4_w4545` = NOR(`ck_out`, `rst_ck`, `tla_w3417`),
  `c4l_l3` = NOT `tl4_w4243` (the counter's L3 line), `tl4_w3245`, `tl4_w3390`, `tl4_w3178`, `tl4_w4686`, `tl4_w4850`
  and `tl4_w5068`. `trace/tl4.txt` has no uncertain item left (47 transistors).
- **How a tie's entry is read** (`tl4` runs 13-17, from review rounds 14-15): a light side, or the ring's 4-6 px sliver,
  is no evidence of an entry: both are found on sides that face field. The entering diffusion's own edge on both flanks
  of the box, with the ring inside it, is (the flank test); where the tail is as narrow as the box, what lies between
  its last plain row and the box's centre against a free tail end nearby; and the same build under a thin metal. Ties
  drawn firm in `tl1`, `tl2`, `tla` and `tl3` on a "saddle" argument are now R61, one check each; no connection is known
  to be wrong.
- **`tl6` is found as drawn** (run 2): the whole strip re-read against R43 and traps 30, 32, 33, 40 (all 39 pads on four
  sides in four shots with a new `tools/tl6_padround.py`, every vertical metal by the two-chip test, cuts for undrawn
  metals, a sweep with every package's outlines): no row goes on beyond its pad, U1 is one metal through the pad
  (5757,5632) (the join that takes `rst_ck` into the row y 5632 stands), nothing undrawn; nine horizontal metal
  stretches, the crossing field's five polys and U5's north poly moved 3-7 px onto their features (connections
  identical); `tcw`'s and `fld`'s tracks inside the strip are as drawn. Three spots that look like contacts in one chip
  only are not.

R59: none of the group's runs reasoned from "`rst_ck` is a reset copy". `rst_ck` appears only as a net name: an input of
`tl4_w4545` (and of other equations quoted unchanged) and the line U1 carries in `tl6`; the tracers' conclusions are
about ties and joins, not about when a latch is open. `notes/operation.md`: the tracers' own edits stand (`tl5` runs
3-5: the rows on `tl5`'s gate column and on `ras_o0_alt2`; `tl4` runs 13-16: the two passages on `rcs_e3`, the fourth
latch's row, "The foot of the middle cluster ... closes five joins" on `tl4_w4545`, `c4l_l3`'s source; runs 17-19 and
`tl6` run 2 changed nothing there); its header counts are the refresh's.

Applied: master list rows `tl1`-`tl6` (the parts of `tl4`, `tl5`, `tl6` brought to their final state: `tl4` and `tl6`
done and released, `tl5` with its claim and R41 left; the `tl6` part's "U8's poly east" is drawn by `tlb` run 1; a
paragraph for the group's runs), `tl4` (continue) (a pointer to the runs, recorded under `tl1`-`tl6`), `tcw` (continue)
and `r9m` (`tl6` run 2's geometry for their files; `tcw`'s "own bus ... not re-read" done for the part inside `tl6`'s
strip) and the `rename` row (`tl6` run 2 repeats `tc1` run 12's R8 renames; nothing new). **Re-read list**: **R61 new**
(tie boxes drawn firm on a "saddle", "weak line" or "lightest side" argument: `tl1` runs 9-10, `tl2` run 6, `tla` runs
6-10, `tl3`'s tie boxes, as `tl4` runs 13-14 proposed, and `tl5` runs 4-5 added by the coordinator, whose wording of the
lower latch ties and the top inverter's tie uses such an argument beside the flank test); R32 done for (c) in `tl4` (and
in `tl5`, not in its list), with `tl5` run 5's `findcell` hits for `tla`'s five loads; R35 extended (the copies at `tl4`
and `tl5` read; the copies left: `lc1`, `lc2`, `bc2`, `bc3`; a lead for `bc3`'s `tl5_inv`); R41 extended (`tl5`'s W,
fourteen stretches); R43 done for `tl6`; R26 a line for `tl6`. **Guide**: traps 24 (a box's sides say nothing by their
weight; the flank test; the narrow tail; a copy under a thin metal via `findcell`), 27 (a copy under a thin metal
protects only about 10 px), 28 (chip 1's clean shot inside a box in the open is not simply inverted), 32 (each shot's
own line at a pad's exit; the plate-to-pad line that is a strip's edge under one poly) and 40 (the stripped shot's ghost
beside a thin metal, and its line along the metal's edge) extended; the runs offered these "for the trap text" and run
14's wording replaced run 13's as it asked. **Ambiguities**: AMB-026 updated (every tie of `tl4` and `tl5` firm; left:
the copies in `lc1`, `lc2`, `bc2`, `bc3`); **AMB-034 item (1) resolved** (the unused output box), items (2) and (3) as
they were. No new entry; `tl4`'s Ambiguity 14 (offered for AMB-026 or AMB-034) was settled by its run 15, and the
blocks' local ambiguities (`tl4` 13-20, `tl5` 6-16, `tl6`'s 2, read again and standing) stay local. Corrections sections
in the notes of `tl4` (the third copy of the strong inverter's load is `tl5`'s top inverter's tie, read by `tl5` run 5),
`tl1` (a second saddle at `tl1_ua`'s master, for the record; its saddle ties under R61), `tcw` (three geometry items and
the tracks inside `tl6`'s strip) and `r9m` (two metals 6 px off). Floor plan: no fragment changed
(`floorplan.d/tl4.txt`, `tl5.txt`, `tl6.txt` as they were); nothing trimmed. Ports (`tools/ports.py --prefix`, on main
as it stands): `tl4` 94 meetings, 5 without a partner (the supply legs and `rst_c` south of y 6350, RA's supply north
of y 2500); `tl5` 92, 2 (`tl4_w4068`'s other metal at (4898,2767), RC's north end on the undrawn band); `tl6` 66, 6
(`ral_stb`, `tl4_w4068` and the ground leg south of y 6350 into `lc1`'s band; `rst_c`, `tcw_c`, `rst_ck` onto drawn
pads of `tcw` and `fld`); as the handoffs say.

**Not applied, for the owner**: (1) edits to other packages' files, written into their rows and notes: `trace/tcw.txt`
(`M 6276,2700 y3225` about 35 px past its end; line 120's gate poly leg at x 6289 where it lies under the metal x 6320;
`lc3_w9947`'s last leg 6 px east of its metal) and `trace/r9m.txt` (U3's and U7's metals about 6 px off); `tcw`
(continue) is unclaimed, `r9m` done. (2) Gate sizes (`tl4` run 19, "for the coordinator to decide whether it is
anything"): `tl4`'s gate rows are drawn to the inside of their outlines (18-24 px where the two edge lines are
26-29 px apart, at all 33 pull-downs; the layer legend's "poly gate 20-22 long" is the same convention), `tl4`'s pair's rows 4 and 5 now to the lines' centres (27 px).
One convention for the simulation (M7) is a decision for the whole trace; nothing changed. (3) The notes of `tl4` cite
more scratch scripts (`cache/scratch/tl4/r18_items.py`, `r19_gatelen.py`; `cache/scratch/tla/mat.py`,
`cache/scratch/tl1/r9_map.py` from run 13): further instances for group 1's tool proposal. No tool proposal of the
group's own; `tools/tl5_mat.py` (`tl5` run 3) and `tools/tl6_padround.py` (`tl6` run 2) are new tools merged with their
packages. (4) No rename proposed; the R8 renames wait for the refresh.

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931 transistors,
0 errors, 0 warnings; 0 names outside the glossary; 1 open join (`ck_a_u`); `tools/signals.py --docs`: no former names
in the documents. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-29 21:49 UTC  Handoffs: `eof` run 72

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing), the last of the 2026-11-29 batch:
`eof` run 72 (re-read `rl56`, piece `cap5`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session
2026-11-25/26; stopped at the gate on 2026-11-26 and merged 3cf49cf on 2026-11-29 after the owner's exception for two
Opus responses (this journal, 21:06 UTC); **claim released** with it). waitingforvsync has since claimed run 73 (the
clock gate row's g5 and g6, line B; 12911d5): left as it is. Wiring and a plain diffusion only: no transistor, one
uncertain item (a `?B`; no equation rests on it); no connection differs from before the run (`tools/sameconn.py
076c631`). Full extraction on main (3cf49cf is in it and nothing traced has merged since): 2,528 nets, 4,931
transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm; 113 nets joined only through uncertain items, 1,193
uncertain items (all as after group 5). Spot checks of the overlays: piece `cap5` in the clean and metal shots
(`cache/scratch/refresh/hR-20261129-eof72-cap5.png`, `-cap5m.png`: the rectangle, the strip and the box between L3 and
L4, the column north from the end pad (11852,18467)) and the contact (11288,17517) of the re-read line
(`hR-20261129-eof72-rl56.png`): the drawn shapes lie on the features.

What it establishes (marks as in the tracer's notes):

- **The line named `rst_lat` is as drawn** (re-read `rl56`, R56's first item; review round 86): from the output
  contact (13695,15325) of `bd1`'s inverter 2 through `bd1`'s four pads, `trunks`' 1x line (contacts (13303,17688),
  (12850,17691), (11288,17517)) and `cdp4`'s pad row y 17643 to the port (10789,17700); every pad in three shots at
  3-4x, every metal by the two-chip test, the poly hop on fourteen cuts. With `bd1` run 5's `rst_a_n` = NOR(`rst_a`,
  `h_eq_r0_q_n`) the path to the gate poly of `bc2`'s rail column is read end to end, so **AMB-062's reading (b) is
  what the trace gives on a wire read twice**: `eof_w17734` = NOT `rst_lat`, `ck_b` = NOR(`ck_clkn`, `ck_g4`,
  `eof_w17734`), both firm: `ck_b` held low, outside reset, for the one character per line in which the latched R0
  match is high (believed, as geometry; the sense in that character rests on `h_eq_r0`'s sense, gate g5 and line B).
- **Piece `cap5`** (traced; the box's kind uncertain, the block's Ambiguity 229): the bus piece on the clock gate g5
  runs 80 px east of g5's contact to an end pad (11852,18467) that `clock` did not draw; its poly runs north under two
  bus metals into a buried-contact box between bus lines L3 (`ck_out`) and L4, and a plain diffusion rectangle
  (x 11510-11726, y 18282-18402) hangs on it: capacitance on g5's input. No new load or driver of `eof_w17734`.
- **A wrong join drawn and removed within the run**: the first commit (5ba538c, on the branch only) had a contact of L3
  on that box, which made `ck_b` = NOR(`ck_clkn`, `ck_g4`, `ck_out`); round 86 refuted it (the green under L3 in the clean
  shot is the box's bare floor, as under L4's edge over the box's south corners), round 87 checked the fix.
- **Looked at, not drawn**: line B across g6 (35 px without metal and an olive strip between g6's gate contact and the
  tie box of its load; the block's Ambiguity 230).

Review: rounds 86 (full; one finding that changed a connection, the L3 contact) and 87 (fix check, no findings), fresh
Fable 5.2 agents. `notes/operation.md`: the tracer's edits on the branch were taken back with the refuted contact
(round 86); nothing of the run changes it, and its `ck_b` row's wording waits for the refresh (R59).

Applied: master list rows `eof` (run 72; claim released; Next: what holds `ck_b` low with the wire excluded, the gate
row (R62), piece `u17690`'s pad and corner, `h_eq_r0`'s sense; R56's other items; items (2)-(6) after run 71; item (1)'s
gate row claimed as run 73), `clock` (continue) (g5's bus piece's east end, line B across g6, R62, a geometry remark on
`trace/clock.txt`) and `trunks` (continue) (the 1x line re-read and as drawn; no contact of L3 on the box). **Re-read
list**: **R62 new** (the clock block's gate row g1-g6 and the bus pieces above it, 11050-12450 x 18440-19060, from the
stripped shots: read from the metal shot before the traps, g5's bus piece's east end missed, AMB-062 rests on g5 and
line B; `eof` run 73 takes g5, g6, line B and line A's contact); R56's first item done (the line is right; left
`eof_w16213`'s path and the box y 16977-17015; the sentence "one wrong sense on the line ... explains both" now reads
"the line is right"); R4 extended (that 1x line read at 3-4x, as drawn; the bus piece's east end); R59 extended (`eof`'s
notes at the merge read Ambiguity 226 with the new reading; the rest of `eof`'s places stand). **Guide**: trap 26
extended (green under a metal over a buried-contact box's edge is the box's floor, not a contact; the control is
another metal over the same box). **Ambiguities**: **AMB-071 new** (line B across g6: one line or two; the block's
Ambiguity 230, offered by the run as a possible entry and taken because AMB-062 now rests on it; working assumption one
line, as drawn); AMB-062 updated (R56's first item done; reading (b) rests on a wire read twice and on `bd1` run 5's NOR;
left: g5 and line B, `u17690`'s pad and corner, `h_eq_r0`'s sense); AMB-060 given a short update (R56's first item done;
left: `eof_w16213`'s path and the box), though the handoff called it unchanged. The block's Ambiguities 228 (settled) and
229 stay local. Corrections section in the notes of `clock` (g5's bus piece runs east to the end pad; "neither contact
is there" confirmed at x 11850; line B across g6, R62). Floor plan: `floorplan.d/eof.txt`'s new line (11505,18277:
11885,18490, the east end of g5's bus piece) lies in the bus field of `floorplan.txt`, which other pieces still need;
nothing trimmed. Ports (`tools/ports.py --prefix eof`): 108 meetings, 133 without a partner, as the handoff says; none of
the run's.

**Not applied, for the owner**: (1) `trace/clock.txt`'s `M 11600,18455:11877,18480`, drawn 7 px past the end pad's ring
(geometry only; the handoff leaves it; written into the `clock` (continue) row). (2) `bd1` run 5's proposal for
`ports.d/eof.txt` (`eof_w16432`'s direction `?` -> `in`): still not applied, `eof`'s file, now under run 73's claim. (3)
`notes/blocks/eof.md`'s Ambiguity 230 does not yet cite AMB-071, nor its run 72 bullets R62: `eof`'s own notes, under an
active claim; for run 73. (4) The model slip the handoff reports (five responses on Opus 5.5, 2026-11-25 22:43:57-22:44:18
UTC, one a read-only measurement run again on Fable) is already recorded as the owner's exception (`tools/costs.py`'s
`EXCUSED`, two responses; the 21:06 UTC entry): nothing further. No rename proposed (`eof_w16213` and `eof_w17734` wait
for `h_eq_r0`'s sense and AMB-062). No tool proposals.

`out/` not rebuilt here: once after the last group. `HD_COORD=1 tools/build.py --check`: 2,528 nets, 4,931 transistors,
0 errors, 0 warnings; 0 names outside the glossary; 1 open join (old name `ck_a_u`); `tools/signals.py --docs`: no
former names in the documents.
Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.

## 2026-11-29 22:26 UTC  Refresh

The sixteenth refresh (coordinator, on Opus 5.5; coordination, no tracing), after the six handoff groups applied
today (66c5b2a .. 0299410; the last refresh was 2026-11-25 13:20 UTC). Active claims: `eof` (waitingforvsync,
run 73) and `tl5` (mattgodbolt); neither was touched, but the renames reach their files (catch-up below).

Renames, in five batches (`tools/names.py compare`: 19 nets renamed, only names changed; old names under the
glossary's Former names; sentences that named both an old and a new name were reworded first, "the wire `tl6`
called p6101", so that none reads "A is A"):

- R8's bits 4-7 (each one wire of firm geometry from the bit cell's output line to its loads; the cell's own
  `?B` between that line and the storage node is the one every R8 and R9 bit has carried since 2026-11-17):
  `tl6_p6101`, `tc1_bus2814`, `busl_x6603` -> `r8_b6_q`; `tl6_p6143`, `tc1_bus2858` -> `r8_b7_q`;
  `tl6_p6187`, `bc1_s1` -> `r8_b4_q`; `tc2_m6404`, `bc1_s0` -> `r8_b5_q`; `bc1_s1_n` -> `r8_b4_q_n`, `bc1_s0_n` -> `r8_b5_q_n`;
  and `tcw_m6278` -> `tc1_m7100` (firm net). Glossary: one row for the four routes; the rows `tl6_p#`, `tc1_bus#`, `tc2_m#`, `bc1_s#` matched no net any more and are gone.
- The top-left logic's aliases whose ties `tl1`-`tl3` and `tla` read firm: `tl1_w4095` -> `tl1_w4287`, `tla_w3376` -> `c4l3_co`, `tl2_w4260` -> `rcs_bd3330`,
  `tl3_w3368` -> `tl3_w3419`, `tl3_w3896` -> `tl3_w3419`, `tl3_w4974` -> `tl3_w5025`, `tl3_e5240` -> `tl3_w5025`, `tl3_e4675` -> `tl3_e4720`,
  `tl3_e3000` -> `tl3_w3373`, `tl3_w3722` -> `tl1_w3594`; and `rcs_cond_lat` -> `rcs_cond_inv`, `tl2_w4080` -> `rcs_cond_inv` (`tl2` run 6's proposal: no latch node).
- The MA force line, `bl0_w15412` = NOT `rst_n` (firm), is the reset's copy `rst_ma`: `bl0_w15412` -> `rst_ma`, `mal_frc_m0`..`mal_frc_m13` -> `rst_ma` (all on one firm piece).
  `tl1_w5978` stays an alias (`@alias rst_ma tl1_w5978`: one `?M`, AMB-069). The glossary's `rst` row no longer calls `rst_ck`, `rst_rc`, `rst_lat` copies of the reset.
- `bc2_p14823` -> `lc3_e9756` and `cdp2_w7065` -> `tc1_ns3` (firm joins; the second left by the refresh of 2026-11-21 on the stricter "whole net" rule, its glossary row asked for it).

**Left unrenamed on purpose**: `rst_a_n`, `rst_ck`, `rst_rc`, `rst_lat`. Since `bd1` run 5 they are not reset copies (R59), and the
proposal was `eol`, `eol_n_ck`, `eol_n_rc`, `eol_n_lat`; but `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) is marked (a load's tie, AMB-068),
the character it marks rests on whether `h_eq_r0` is high on a match (not re-read), and AMB-062 is open with `eof` run 73 on the
clock gate row (R62, AMB-071). The skill's "when in doubt, do not rename" applies: the glossary's section on them (retitled
"Line X and its inverses") says what they are, and `notes/operation.md` reads them as NOT `rst_a_n` throughout. `wr_data_e_n` (its
identity rests on the marked latch of AMB-067; `ar_load_lat` proposed): the glossary row says so. Through uncertain items (trap 17):
the gate `tla` called iso2958 / `rcs_b1` (AMB-022's `?P`), thin metal W's lower label (thin_w), the inverter's output label (u3288_n) / `sl_l3` (thin W, AMB-033), `bd2_x`, `bd2_w15540`, `bd2_w15872`,
`bd1_q2`, `bd1_q3`, `eof_w16432`'s alias, the wire `tl1` called w3594 / `rst_ck`; `eof_w16213`, `eof_w17734` wait for AMB-062. The older firm aliases
earlier refreshes left for their reasons (template pin names, `lc1_w7170`'s family, `tl3_e3550*`, `eof_ga_s#` / `eof_gb_s#`, ...) stand.

**Catch-up for branches in flight** (`eof`, `tl5`, any other): after merging main, run (each pair old -> new):
`tools/rename.py tl6_p6101 r8_b6_q tc1_bus2814 r8_b6_q busl_x6603 r8_b6_q tl6_p6143 r8_b7_q tc1_bus2858 r8_b7_q tl6_p6187 r8_b4_q bc1_s1 r8_b4_q tc2_m6404 r8_b5_q bc1_s0 r8_b5_q bc1_s0_n r8_b5_q_n bc1_s1_n r8_b4_q_n tcw_m6278 tc1_m7100` (-> R8 batch)
`tools/rename.py tl1_w4095 tl1_w4287 tla_w3376 c4l3_co tl2_w4080 rcs_cond_inv rcs_cond_lat rcs_cond_inv tl2_w4260 rcs_bd3330 tl3_w3368 tl3_w3419 tl3_w3896 tl3_w3419 tl3_w4974 tl3_w5025 tl3_e5240 tl3_w5025 tl3_e4675 tl3_e4720 tl3_e3000 tl3_w3373 tl3_w3722 tl1_w3594` (-> top-left batch)
`tools/rename.py bl0_w15412 rst_ma mal_frc_m0 rst_ma mal_frc_m1 rst_ma mal_frc_m2 rst_ma mal_frc_m3 rst_ma mal_frc_m4 rst_ma mal_frc_m5 rst_ma mal_frc_m6 rst_ma mal_frc_m7 rst_ma mal_frc_m8 rst_ma mal_frc_m9 rst_ma mal_frc_m10 rst_ma mal_frc_m11 rst_ma mal_frc_m12 rst_ma mal_frc_m13 rst_ma bc2_p14823 lc3_e9756 cdp2_w7065 tc1_ns3` (-> reset and the rest)
then remove any `@alias` line left aliasing a name to itself or doubled (`rename.py` drops self-aliases; in main two doubled lines were removed by hand, in `trace/tl3.txt` and `trace/tl1.txt`), and check the records: in a branch `rename.py` also rewrites this journal's, the master list's and the glossary's "Former names" records, which are taken from main as they stand.

`notes/operation.md`: header (2026-11-29; 2,528 nets, 4,931 transistors; sixteenth refresh); 1,047 of 1,464 equations firm (976 of
1,434 at the last refresh: 52 equations became firm, nearly all the ties of `tl1`-`tl5` and `tla` read at their own place, `rc_stepreq_n`,
`rcs_e3`, `wr_r12`, `wr_r13`; two stopped being firm, `rst_a_n` (`bd1` run 5) and `rsel2_n` (AMB-063); none changed status between this
run's two snapshots, only names). The rows that still read `rst_ck`, `rst_rc`, `rst_lat` as reset copies are rewritten with them as NOT
`rst_a_n`: the `ck_b` row (`ck_b` held low for the one character per line of the latched R0 match, AMB-062's reading (b), marked; the
gate row under R62), the row on the three lines (no longer "to be read with this row until the page is refreshed"), `rst_a`'s row
(`rst_a_n` no longer listed as firm NOT `rst_a`), track A (its latch pairs step once per scan line: the belief withdrawn on 2026-11-19
reinstated, inverted, with a trace behind it), the `ck_out` row (`bc2_w14955`, `eof_w16213`, `eof_w17734`), `rc_step` (firm for both
equations, marked for when `rst_rc` is low), `tl1_w3636`'s latch, the thin metal over six boxes (`rst_ck`'s source is known: AMB-033),
the latch on R4's match (holds through that one character, held low in reset), "Reset from the pins" (line X's bullet; `ck_b` is not
stopped by its gate in reset as extracted), "Not established at all" (the R4 latch, the latch pairs, the MA force); AMB-001 to AMB-071,
R1-R62. The tracers' own edits since 2026-11-25 stand.

`out/` rebuilt: 2,528 nets, 4,931 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`), 1,051
floor-plan blocks; crops of the top-left logic and the bottom row (`cache/scratch/refresh/fp_tl.png`, `fp_bottom.png`) show no
overlapping labels or misplaced blocks. Coverage: 73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.
`tools/signals.py --docs`: no former names in the documents.

**For the owner**: the cost report (`costs/Tom_Seddon.json`, regenerated as the skill says) now credits Opus 5.5 responses to
packages: 92 split over `tla`, `tl1`, `bl0`, `larr`, `mal`, `ral` and 2 over `tl4`, `tcw`, `r9m`, `tl1`, made after 18:54 UTC today. They
are the coordinating session's Edit calls on those blocks' notes (Corrections sections) while applying the handoffs of groups 4 and 5:
`tools/costs.py` counts an Edit of `notes/blocks/PREFIX.md` as working on PREFIX, and the HD_COORD exception covers only the ship
command. So check 8b of `tools/mergecheck.py` would fail a later merge of any of those packages by Tom Seddon (on this machine)
until the tool treats those edits as coordination or the responses are entered in its EXCUSED table. Not changed here (a shared tool).

## 2026-11-29 22:41 UTC  Cost report: coordination booked as tracing (`tools/costs.py` fixed)

The owner's decision on the refresh's "For the owner" item above (user, 2026-11-29: fix `costs.py` rather than
list the responses in `EXCUSED`, whose rule keeps out responses whose results went into a note). Coordinator, on
Opus 5.5.

The cause was not the one the refresh gave. All of the Opus responses booked to packages (154 in a fresh
count: 151 split over `tla`, `tl1`, `bl0`, `larr`, `mal`, `ral`, 3 over `tl4`, `tcw`, `r9m`, `tl1`) came from
one subagent, the one that applied group 4's handoffs (`tl1`-`tl3`). Its Corrections sections were written by
Python here-documents whose text quoted commands such as `tools/t.sh tl3 px.py ...`. `traces()` (is this subagent
tracing?) and `call_packages()` (which package does this call work on?) searched the whole command text, here-
document bodies included, so the subagent counted as tracing and its responses went to the packages its
coordinator commit touched. The other five agents' notes edits did not quote such a command and were already
counted as side tasks.

Changed in `tools/costs.py`:

- `shell_code(cmd)`: a Bash command without its here-document bodies (`<<EOF`, `<<'EOF'`, `<<-EOF`; not a `<<<`
  here-string). `traces()` and `call_packages()` read the command through it, so text a command writes into a
  note, brief, survey or handoff is no longer a run of `tools/t.sh`. In every transcript on this machine the matches
  this drops are of that kind (Python and `cat` here-documents writing notes, briefs and handoffs quoting
  `sameconn.py` and similar commands); none is a `bash <<EOF` body.
- `is_side()` now also covers a main session that shipped with `HD_COORD=1` and neither ran `tools/t.sh` nor
  edited a trace file: the coordinator applying handoffs or running a refresh, including its Edit calls on other
  blocks' notes. Subagents as before; reviewers never.

Before and after, on all 18,102 of Tom Seddon's responses: the 94 Opus responses the refresh found leave `tla`,
`tl1`, `bl0`, `larr`, `mal`, `ral`, `tl4`, `tcw`, `r9m` for coordination, and 4 Fable responses (3 of `tla`, 1
of `eof`) move to coordination too (they were followed only by a quoted command). No other package changes.
`costs/Tom_Seddon.json` regenerated: no package shows any model but Fable 5.2, so check 8b of the merge gate is
clear for them again. The copies `tools/eof_costs.py` and `tools/regs_costs.py` are not used by the gate and
are left. Other contributors' reports change only when they regenerate them.

## 2026-11-29 22:59 UTC  Handoffs: `eof` run 73

One handoff file, applied by the coordinator (on Opus 5.5; coordination, no tracing), alone after the refresh:
`eof` run 73 (piece `g56`; waitingforvsync's claim, traced on Fable 5.2 in richtw1's session on 2026-11-29; merged
02dc91e; **claim released** with it). waitingforvsync has since claimed run 74 (`ck_g6`'s wire north, 7a64ff8): left as
it is. No transistor added or removed, no uncertain item; **two contacts of `trace/clock.txt` removed, so two
connections change** (ec24d72), and one geometry fix there (2b8a0ae: g6's pull-down 130 wide, not 50; connections
identical). Full extraction on main: 2,530 nets (2,528: `ck_g5`, `ck_g6` new), 4,931 transistors, 0 errors, 0 warnings;
1,047 of 1,464 equations firm (as before: `ck_g5`, `ck_g6` firm in, the firm `ck_b` line and the `ck_a` line out); 113 nets
joined only through uncertain items, 1,193 uncertain items (as before). Spot check of the overlay: gates g5 and g6
(`cache/scratch/refresh/hR-20261129-eof73-g56.png`, and the metal and chip-2 stripped shots side by side,
`-g56m.png`): no contact drawn on the top of g6's gate poly (11985,18760) or on its strip at y 18703-18720, where the
photos show solid poly and an unbroken line; the new pull-down box lies on the diffusion either side of the gate.

What it establishes (marks as in the tracer's notes):

- **g5 and g6 of the clock gate row are on neither phase line** (traced; review round 88): the contact of line B on
  g6's gate poly and the wide contact of line A on g6's strip, drawn by `clock` from the metal shot on 2026-11-14/15, have
  no hole in any of the three stripped shots, where certain contacts of the same lines beside them have one. `ck_g5` =
  NOT `eof_w17734`, `ck_g6` = NOT `ck_g5` (firm), two slow inverters in series; `ck_a` and `ck_b` are pulled only by the
  driver logic, and the extraction prints no equation line for them (the NOR lines came from g5's and g6's loads).
- **Nothing gates `ck_b`**: AMB-062 resolved (the gate is not on `ck_b`; the wire and its sense stand). Line B is one
  metal across g6: AMB-071 resolved as reading (a).
- **Where `ck_g6` goes** (seen, not drawn; believed): the bus line y 18455-18480 east to an end pad (12733,18467) and a
  poly column north to the foot of the mid-right array, which is the open join old name `ck_a_u` ("believed `ck_a`"). So the
  horizontal counter's L3 is believed `ck_g6` = `eof_w17734` buffered twice: `hc`'s masters loaded with 0 in the
  character after the latched R0 match, outside reset (a synchronous clear; run 74 is drawing the column).

`notes/operation.md`: brought in line by the tracer on the branch (merge d6f1c37, on the refresh's rows): the first
two Clocks rows (`ck_b` not gated; `ck_g5`, `ck_g6`; L3 believed `ck_g6`), "How is each counter reset?", the `hc` paragraph
under Counters ("Since 2026-11-29 it is believed to be `ck_g6`", marked as believed), the `rst_*` row and "Reset from the
pins". Checked against `tools/unsure.py --equations` (`ck_g5`, `ck_g6` FIRM; no `ck_a`, `ck_b` line): it stands. The
second Clocks row keeps the withdrawn reading of runs 71-72 as a marked passage ("its statements about `ck_b` are
withdrawn"); left for the next refresh to shorten. No new AMB or R number, so its closing range (AMB-001 to AMB-071,
R1-R62) stands.

Applied: master list rows `eof` (run 73; claim released; Next: `ck_g6`'s wire north (claimed as run 74), R56's other
items, g1-g4 from the stripped shots, items (b)-(d) after run 72; the two leftovers for this package's own files,
`ports.d/eof.txt`'s `eof_w16432` direction and Ambiguity 230's AMB-071 citation, carried forward), `clock` (continue)
(the two contacts, the geometry the run left in `trace/clock.txt`, the wrong "which is ck_a" comment there), `trunks`
(continue) (`ck_a`'s "second route" is `ck_g6`'s), `mra` (continue) (`hc`'s L3 believed `ck_g6`), the open joins row
old name `ck_a_u` (the bus line is `ck_g6`'s) and the `rename` row (below). **Re-read list**: R62 done for g5 and g6; stands for
g1-g4 and **extended to every contact of `trace/clock.txt`** (the input row, the wiring region, the driver logic, read from
the metal shot before the traps; two of the two contacts tested were absent), as the handoff proposed, in the same row
(no new number). R4: no new instance. **Guide**: trap 26 extended (a dark frame with a lighter centre where a metal lies
over a poly end, or a strip's outline under a line, is not a contact; the test is all three stripped shots against a
certain contact of the same metal); its "probably the tie box of g6's load (AMB-071)" now "confirmed". **Ambiguities**:
AMB-062 resolved (nothing holds `ck_b` low; what remains is `h_eq_r0`'s sense, now bearing on when `ck_g6` is high); AMB-071
resolved (reading (a)); AMB-060 unchanged. The block's Ambiguities 231, 232 (the two absent contacts, read without `?`, agreed
by review) are written into AMB-062's resolution, not entered on their own; 233 stays local. Corrections sections in the
notes of `clock` (summary, gate table, the run 71 and run 72 corrections), `trunks` ("What S is", A1's last paragraph, the
`ck_a` second-route rows) and `mra` (L3 = old name `ck_a_u` believed `ck_g6`). Glossary: `eof_w17734`'s row still stated `ck_b` =
NOR(`ck_clkn`, `ck_g4`, `eof_w17734`) before the run's own correction: marked "read until 2026-11-29". Floor plan:
`floorplan.d/eof.txt`'s new line (11790,18610:12130,19040) lies inside `clock`'s gate row block, which still holds g1-g4;
nothing trimmed, and that block's "one pair sits across the two phase lines" now reads "the third pair, off the phase
lines, buffers the latched R0 match". Ports (`tools/ports.py --prefix eof`): 108 meetings, 134 without a partner (one
more: the new `ck_g6` port, the end pad (12733,18467); `clock`, `trunks`, `mra` have no ports file).

**Renames** (none done here): `ck_a_u` -> `ck_g6_u` proposed in the `rename` row (the run's proposal; moot if run 74
draws the join first). The refresh's waiting renames: AMB-062 resolved, so it is no longer a reason for leaving `rst_a_n`,
`rst_ck`, `rst_rc`, `rst_lat`, `eof_w16213`, `eof_w17734`; but they still wait for `h_eq_r0`'s sense on a match and
`rst_a_n`'s marked tie (AMB-068), and run 73 proposes no names: none becomes justified (noted in the `rename` row).

**Not applied, for the owner**: (1) two floor-plan proposals the owner asked about during the run, in other packages'
fragments: `floorplan.d/cdp1.txt`'s R9 comparator as one line (`8750,3440:10790,3990 array R9 comparator (5 bit) | ...`)
instead of two that make it look like a different structure; and `floorplan.d/rde.txt`'s route "data bus bits 4-0 through
rows D/E" narrowed to the five bit lines (or dropped) with `cdp1`'s `?array rows D and E` renamed to say what is known
("an untraced 5-slice cell (R11's comparator?)", a guess). Both are those packages' files; the handoff gives the exact
lines. (2) `trace/clock.txt`'s geometry left by the run (g6's tie box, the load gate's height, the strip's lower end,
`ckg_t`'s tie box 24 px too wide, g1-g5's pull-down widths, the bus metal y 18455-18480 drawn twice, the wrong "which is
ck_a" comment): `clock`'s file, written into its row. (3) `eof`'s own leftovers (the `eof_w16432` port direction, Ambiguity
230's citation): `eof`'s files, under run 74's claim. No tool proposals.

Cost report for the coordinator regenerated (`costs/Tom_Seddon.json`, after f1d368ff): every package shows Fable 5.2
only; the Opus responses are all under "(coordination)".

`out/` rebuilt: 2,530 nets, 4,931 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 1 open join (old name `ck_a_u`),
1,052 floor-plan blocks (306 labels in place, 746 numbered). Coverage: 73.9% traced; in some package region 99.9%;
untraced and in no Queue row 0.4%.
`tools/signals.py --docs`: no former names in the documents.

## 2026-11-29 23:39 UTC  Handoffs: `eof` run 74

One handoff file, applied by the coordinator (on Fable 5.2; coordination, no tracing): `eof` run 74 (piece `l3h`;
waitingforvsync's claim, traced on Fable 5.2 in richtw1's session on 2026-11-29/30; merged 7b73b4f; **claim released**
with it). Wiring only: no transistor added or removed, no uncertain item, **one join, which closes the master list's
last open join**. Active claims: `tl5` (mattgodbolt), not touched. Full extraction on main: 2,529 nets (2,530 before:
the open join's net is now `ck_g6`'s), 4,931 transistors, 0 errors, 0 warnings; 1,047 of 1,464 equations firm (as
before); 113 nets joined only through uncertain items, 1,193 uncertain items (as before); 0 names outside the glossary,
**0 open joins**. Spot check of the overlay against the metal shot and the clean shot: the two ends of the new wire
(`cache/scratch/refresh/hR-20261130-eof74-pad.png`: the end pad of the bus line y 18455-18480, a bright centre in a dark
ring at (12739,18470) and the poly column leaving north; `-l3foot.png`: the row along y 16952, the contact pad
(12634,16952) and the tab of L3's metal on it): as drawn.

What it establishes (marks as in the tracer's notes):

- **`ck_g6` is the horizontal counter's line L3** (traced; firm for the wire; review round 89, a full review, no
  finding that changes a connection). The bus line of the clock gate row's g6 ends on a pad with a contact
  (12739,18470); the pad's poly runs 1,520 px north on x 12733-12756 under 32 metals (thirty lines of the bottom bus
  field, the wide metal y 17040-17090, `ck_b`'s metal) with no tap, turns west at y 16952 and ends on a contact pad
  (12634,16952), a tab at the foot of the metal `mra` has as L3 of rows r11-r18. Extraction: `hc#_nx_g` =
  NOR(`ck_g6`, `hc#_nx_n`) for all eight bits (DEPENDS, on the counter cell's own items); `ck_g6` = NOT `ck_g5` FIRM.
- **The first counter clear traced to its source** (marked: the tie on `rst_a_n`'s NOR, `h_eq_r0`'s sense on a match
  (not re-read), the counter cell's own uncertain items): `ck_g6` = `eof_w17734` two slow inverters later = NOT
  `rst_lat` = NOT `rst_a` AND `h_eq_r0_q`. Outside reset it is high while the latched R0 match is high, so the
  horizontal counter's masters are loaded with 0 in the character after the one in which the count matched R0. During
  reset `rst_a` holds the line low: this line does not clear `hc` in reset (as extracted).

`notes/operation.md`: brought in line by the tracer on the branch (the `hc` paragraph under Counters: "It is `ck_g6`";
the first Clocks rows); checked against `tools/unsure.py --equations`; the header and the rest are the refresh's, which
follows this entry.

Applied: master list rows `eof` (run 74; claim released; Next: what the clear still rests on, `rc_l3` and `hsw_l3`,
R56's other items for AMB-060, g1-g4 from the stripped shots (R62), items (b)-(d) after run 72; the two leftovers for
this package's own files carried forward once more: `ports.d/eof.txt`'s `eof_w16432` direction, Ambiguity 230's
AMB-071 citation), `mra` (continue) (L3 of r11-r18 has its source; `rc_l3`, `hsw_l3` still open ends; R63, R64),
`trunks` (continue) and `clock` (continue) (the "second `ck_a` route" is `ck_g6`'s wire, drawn; the end pad's contact
is at (12739,18470)), the **Open joins** table (the horizontal counter's L3 row goes: none left; the two rows that
remain are aliased across a `?`), the `rename` row (the label goes onto `ck_g6`, not `ck_g6_u`: the refresh's).
**Re-read list**, both proposals taken, for `mra`: **R63** (lines L3, and by the same build probably L1 and L2, are
drawn plain over each row's buried-contact box, where both metal shots are dark for about 39 px; by trap 27 each such
stretch is `?M`; region 12480-12620 x 7130-16940; until done, "firm" for the wire from `ck_g6` to each bit's gate
means firm up to the array's foot) and **R64** (L1-L3 drawn straight at their x in a row's body while the metal steps
22-25 px east at each row's top and below the last row: the drawn L3 lies for 90 px on bare ground between the real
L2 and the real L3; geometry as far as known; trap 33). R4: one more stretch read as drawn (the bus metal y 18455-18480
from g6's pad to the end pad), written into its row. **Guide**: no new trap; trap 15 extended by the handoff's two
points (chip 2's stripped shot can render a poly column pale between two dark red edges along its whole length, so
its red minus green reads "hole" at every crossing and decides nothing: the chip-1 stripped shots with a certain
contact of the same poly as the control decide; a residue blot on chip 1's clean shot is read in chip 2's two shots).
**Ambiguities**: no new number. AMB-062 (resolved) gets the run's result and the block's Ambiguities 234, 235 (no tap
at any of the 32 crossings; the pad (12634,16952) is on the metal beside it: both read without `?`, agreed by review),
written into it as 231, 232 were, not entered on their own; 236, 237 stay local. AMB-068 gets a note (below).
Corrections sections in the notes of `mra` (L3 = `ck_g6`, "believed" withdrawn; the body's `ck_a` readings of L3; R63,
R64), `trunks` (the second-route rows; the coordinates) and `clock` (g6's Output; what is left in `trace/clock.txt`).
Floor plan: `floorplan.d/eof.txt`'s new line (12722,16930:12767,18492, the clear line) lies in the bottom bus field's
coarse block, which other pieces still need: nothing trimmed. Ports (`tools/ports.py --prefix eof`): 108 meetings, 133
without a partner (one fewer: run 73's `ck_g6` port is gone, the wire leaves the package nowhere).

**For the owner**: (1) the documents cite AMB-068 for "`rst_a_n`'s load tie" (the glossary, the master list, `eof`'s
notes, this journal), but the entry is the latch's hold device and says it "does not enter the equations". What marks
`rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) in the extraction is the tie box joining the load's plate `bd1_q3` to
`h_eq_r0_q_n` (`tools/unsure.py --equations rst_a_n`: without the uncertain items, NOR(`bd1_q3`, `rst_a`)). Written
into AMB-068 as an update rather than given a number of its own; say if it should have one. (2) `trace/mra.txt` is not
changed by the run (R63 and R64 are `mra`'s). (3) The two floor-plan proposals of run 73's handoff (`floorplan.d/cdp1.txt`,
`floorplan.d/rde.txt`) are still not applied.

Cost report for this machine regenerated (`costs/richtw1.json`): every package shows Fable 5.2 only; the Opus and
Haiku responses are all under "(coordination)".

`out/` rebuilt: 2,529 nets, 4,931 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,053 floor-plan blocks (307 labels in place, 746 numbered). Coverage: 73.9% traced; in some package region 99.9%;
untraced and in no Queue row 0.4%.
`tools/signals.py --docs`: no former names in the documents.

## 2026-11-30 00:02 UTC  Refresh

The seventeenth refresh (coordinator, on Fable 5.2; coordination, no tracing), after the handoffs of `eof` runs 73 and
74 (fb41954, f0fc85b; the last refresh was 2026-11-29 22:26 UTC). Active claim: `tl5` (mattgodbolt), not touched; the
rename reaches no file of its package, but the catch-up below applies to any branch cut before it. Dates in the texts
written by this refresh ("2026-11-30") are this machine's local date (+0100), as the handoff's.

Rename, one batch (`tools/names.py compare`: 1 net renamed, only names changed; the old name is under the glossary's
Former names):

- `ck_a_u` -> `ck_g6`: `mra`'s label on line L3 of the horizontal counter's rows, the last open join, drawn onto g6's
  output on firm geometry by `eof` run 74. The `@alias` line in `trace/eof.txt` and the label's glossary row are gone;
  rule 4 of `notes/signals.md` now gives `ra4_drv_in_u` (old name) as its example of the suffix. Run 73's proposal of a `_u`
  name is overtaken.

Sentences that named both were reworded first (`mra`'s body: the `na` bullet, the lines' table, the two L3 rows; the
Clocks and `hc` passages of `notes/operation.md`; the master list's `eof` and `mra` rows). Where a text records the
label as it then was (the run 73 Corrections of `mra`, `trunks`, `clock`; AMB-062; `eof`'s notes of runs 73 and 74; 33
lines of this journal, most of them "1 open join"), the line now says "old name" before it and is left as written.

**Left unrenamed on purpose**, as on 2026-11-29 and for the same reasons: `rst_a_n`, `rst_ck`, `rst_rc`, `rst_lat`,
`eof_w16213`, `eof_w17734` (not reset copies since `bd1` run 5, and AMB-062 is resolved, but what they mark still rests
on `h_eq_r0`'s sense on a match, not re-read, and on the marked tie on `rst_a_n`'s NOR; no run proposes names);
`ck_g5`, `ck_g6` (named for their gates, which stands whatever the signal comes to be called); `wr_data_e_n` (AMB-067);
the names joined only through uncertain items (section 2 of `names.py candidates`, trap 17); the template pin names
and the pad and register aliases whose glossary rows say why (`ar#_q`, `d#_in`, `*_tab`, `cdp4_n_s#`).

**Catch-up for branches in flight** (`tl5`, any other): after merging main, run
`tools/rename.py ck_a_u ck_g6` (-> the L3 label).

`notes/operation.md`: header (2026-11-30; 2,529 nets, 4,931 transistors; seventeenth refresh); 1,047 of 1,464
equations firm (unchanged; no equation changed status between the two snapshots, only the name). The second Clocks
row is rewritten, as the last handoff entry left for this refresh: the passage on `ck_b` held low for one character
per line, kept until now as a withdrawn reading, is gone (the history is in `notes/blocks/eof.md`, runs 71-73, and in
this journal); the row now reads in order g5 and g6 off the phase lines, their input `eof_w17734` and where it comes
from, their output `ck_g6` drawn to the foot of the horizontal counter's L3 (the end pad's contact at (12739,18470),
not (12733,18467)); its Mark column no longer says "Believed ... (not drawn)": firm for both wires, L3 above its foot
as `mra` drew it (R63, R64), marked for what the signal is. The comparator table's `h_eq_r0` row and the short
answer on comparators now say that R0's latched match is traced to the horizontal counter's clear line (the first
comparator traced into what it does besides the row counter's step). `rst_ck`'s row no longer waits for AMB-062. The
`hc` paragraph under Counters names R63 and R64. Closing ranges: AMB-001 to AMB-071, R1-R64.

**Floor-plan pass** (user, during this refresh: "a pass over the floorplan to make sure it's up to date with latest
deductions"). Read: every line of `floorplan.txt` and `floorplan.d/` that mentions the reset or the `rst` lines, the
clock phases and the gate row, a counter's L3, or is hedged ("believed", "probably", "unidentified") or provisional
(`?`), against the glossary, `notes/operation.md` and the extraction. Not a re-verification of all 1,051 blocks.
Changed (descriptions and names; no coordinates but `rde`'s):

- `rst_ck`, `rst_rc`, `rst_lat` no longer called reset copies (R59): `floorplan.txt`'s input-buffer row (the inverter
  that makes `rst_ck` "holds ck_b low": it does not), `floorplan.d/eof.txt` (nine lines: the staircase, `rst_lat`'s
  routes and its two inverters, the NOR with `ck_out`, the wire to g5: "the gate that holds ck_b low" is the first of
  the two inverters that buffer `eof_w17734` onto the horizontal counter's clear line), `cdp4.txt`, `wl.txt` (the row
  counter's step gate is `rc_step` = NOR(`rst_rc`, `rc_stepreq_n`), not a NOR with "a copy of the reset").
- `mra.txt`: the counter cell's `na` = NOR(L3, `nb`), L3 the counter's clear line, not `ck_a`; the horizontal
  counter's block says how it is cleared (`ck_g6`).
- `bl0.txt`: `rst_ma` is the MA cells' force line (was "the fourth reset copy ... believed"). `busl.txt`: the four
  poly columns from the top-left logic are R8's bits 6, 7, 4, 5 (was "believed four outputs of R8"); "rst (was rst)", a
  leftover of a rename, cleaned. `cdp4.txt`: `cdp4_rst` is the NOR of the six read selects of R12-R17 (two were
  "believed"); the data output units invert the read bus (firm for bits 1-5). `cdp3.txt`: rows C and H are R12 (marked,
  AMB-040) and R13 (firm) by their write strobes (were "Believed R12 or R14", "R13 or R15").
- The two proposals of run 73's handoff, left for the owner then: `cdp1.txt`'s R9 comparator is one block (it was two
  and looked like a different structure); the block of rows D and E is named "rows D and E: untraced (R11's
  comparator?)" (a guess, said so in its description), and `rde.txt`'s route over it is no longer a block: as one box
  it read as the structure's name, and as five thin boxes (tried) it left the structure with a number only; the five
  bit lines `db_b4`..`db_b0` are named in the block's description and in a comment of `rde.txt`.

Looked at and left: the coarse `?` blocks of `floorplan.txt` (the bottom-centre, bottom-left and top-right logic, the
left-centre strip: other pieces still need them), `bc3.txt`'s three untraced groups, `bw.txt`'s bus field, `larr.txt`'s
untraced columns, `tr1.txt`'s gate row; the lines whose "believed" still stands (R0/2's comparator, the cursor match,
R10's comparator outputs, `eof`'s capacitors, the address counter's lines and `larr`'s Z, `eof_w16040`, `tla`'s
`rcs_b1` latch and selector input, `bl0`'s six lines for R14's compare). `floorplan.d/tl5.txt` is under claim and was
not edited (nothing in it was found stale).

`out/` rebuilt: 2,529 nets, 4,931 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,051 floor-plan blocks (307 labels in place, 744 numbered; 1,053 before: R9's comparator one block, `rde`'s route
gone); crops of the central datapath's top rows and of the bottom bus field with the clock gate row
(`cache/scratch/refresh/fp_cdp1b.png`, `fp_bottom2.png`) show no overlapping labels or misplaced blocks. Coverage:
73.9% traced; in some package region 99.9%; untraced and in no Queue row 0.4%. `tools/signals.py --docs`: no former
names in the documents. Cost report regenerated (`costs/richtw1.json`): every package Fable 5.2 only.

**For the owner**: (1) AMB-068's citation, as in the handoff entry above. (2) The floor-plan pass edited descriptions
in other packages' fragments (`eof`, `mra`, `bl0`, `busl`, `cdp1`, `cdp3`, `cdp4`, `rde`, `wl`), on the owner's
request; none of those packages is under claim. (3) `mra`'s body still describes L3's pull-down under the heading
"`ck_a` pull-down of `na`" in one table row; the Corrections section covers it.

## 2026-11-30 00:18 UTC  Two decisions: gate lengths as drawn; the gate warns about scratch scripts

The owner's decisions (Tom Seddon, 2026-11-30: "I've made this decision myself, as it sounds like we can always revisit it
later if required"), on the two open questions the coordinator set out on a decision page
(https://claude.ai/artifact/K3jPVjcWGnRgfHeqcB1qnu, shared by link; now a record of both). Coordinator, on Opus 5.5.

- **Gate lengths: option A, as drawn.** Gate rows are drawn to the inside of their two edge lines, as most of the trace is,
  so the extracted `L` is about one edge line (about 5 px) short of the edge-line spacing, the same everywhere (`tl4` run 19:
  26-29 px apart at all 33 pull-downs, drawn 18-24; `tla`, `bd2`, `tl1`, `lc2` alike). The simulation (M7) uses strength
  classes (load, pull-down or pass, hold), not `W/L`. Nothing is redrawn; `tl4`'s pair rows 4 and 5 (drawn to the centres,
  27 px) stay and are named. Written into `notes/tracing-guide.md` section 3 (the transistor bullet: "Gate length 20-28 px"
  replaced by the two measures and the convention) and `PLAN.md` M7. Options left open for later: an offset in the
  extractor, or a pass that measures every gate.
- **Scratch scripts cited in notes: option A, warn now, refuse later.** `tools/mergecheck.py` check 5b lists every
  `cache/scratch/.../*.py` a package's notes cite, as a warning (`SCRATCH_FAIL = False`); it becomes a failure once the
  citations on main are gone. Tried on `eof` from main: the warning names its eight scripts and the gate still passes.
  The rule is in `notes/tracing-guide.md` section 10. On main now: 34 different scripts in 13 notes (`eof`, `tl3`, `tl4`,
  `tla`, `tl1`, `dbus`, `bd2`, `tl2`, `bc2`, `bd1`, `bl0`, `busl`, `tc1`); each owner commits theirs as
  `tools/PREFIX_*.py` on their next run.

The two other gate proposals from the handoffs (`signals.py --docs` to skip rename records; a warning when a merge drops
lines of `notes/operation.md` or `notes/signals.md`) are not done here: left for anyone to take, as issues #23 and #24 on
GitHub (opened by the owner, 2026-11-30); a fix comes as a pull request for the coordinator to merge.

## 2026-11-30 00:35 UTC  Tool fixes are GitHub issues (workflow step 1, README)

The owner's decision (2026-11-30): shared-tool fixes that the coordinator leaves for anyone to take are the repository's
open GitHub issues, and the workflow now says so. Until today nothing in `notes/workflow.md`, `/trace6845`, `CLAUDE.md` or
the README mentioned issues, so tracers (who pick work from the master list's Queue) never saw them: #21 and #22 had been
open 11 days with no comment. Added to `notes/workflow.md`, step 1 ("Pick a package"): tool work is the open issues;
comment on one to take it, fix it on a branch of its own, open a pull request naming it, which the coordinator merges
(the gate refuses shared tools in a package's merge); a tool problem found while tracing goes in a new issue or the
handoff, not in a fix on the package's branch. One line to the same effect in the README's Contributing section. Open now:
#21, #22 (merge-gate gaps), #23 (rename records in `signals.py --docs`), #24 (dropped lines of the shared notes).

## 2026-11-30 00:38 UTC  Tool fixes as GitHub issues: workflow step withdrawn

The owner withdrew the previous entry's change (2026-11-30): `notes/workflow.md` step 1 and the README's Contributing
line are back as they were before b4d6a161. The step told a tracer to take an issue by commenting on it, but an agent
may not be able to: this session's GitHub token (fine-grained) cannot create issues, and commenting needs the same
"Issues: write" permission; other contributors' agents use their own tokens, unknown here. So the step could stop an
agent at its first move. Issues #21-#24 stay open; how they get picked up is not settled (options discussed: a comment or
a draft pull request naming the issue as the way to take one; the owner's token given "Issues: write").

## 2026-11-30 12:25 UTC  Handoffs: `eof` runs 75-80

Six handoff files, applied together by the coordinator (on Fable 5.2; coordination, no tracing), oldest first: `eof`
runs 75 to 80 (waitingforvsync's claim, traced on Fable 5.2 in richtw1's session on 2026-11-30; merged c503220,
06b2291, 38811d1, d0c4faa, 36467df, cea9728; **claim kept** through all six, re-scoped for each run). The tracer is at
work on run 81 (`rst_cnt`'s driver, claimed 13:09 +0100) in its own working tree: not touched. `tl5` (mattgodbolt):
not touched. Over the six runs: 11 transistors added (4,931 -> 4,942), four nets fewer on balance (2,529 -> 2,525),
two uncertain stretches of thin metal added by run 77 and two by run 79, **one contact of another block removed**
(`trace/lc2.txt`, commit 4f4b8aa8, run 79: a connection changes). Full extraction on main: 2,525 nets, 4,942
transistors, 0 errors, 0 warnings; 1,051 of 1,469 equations firm (1,047 of 1,464 before); 112 nets joined only through
uncertain items (113), 1,197 uncertain items (1,193); 0 names outside the glossary, 0 open joins. Spot checks of the
overlay against the metal shot and the clean shot (`cache/scratch/refresh/hR-20261130-eof76-unit.png`, `-eof78-nor.png`,
`-eof79-box.png`, `-eof80-drv.png`): the two-inverter unit at the head of the mid-right array, the NOR in the west
half of `lc1`'s cluster E, `lc2`'s box (5608-5640, 8904-8930) with the thin metal over it drawn `?M` and no contact,
and the two inverters by the CUDISP pad: as drawn (the box itself cannot be decided from a view: AMB-060).

What they establish (marks as in the tracer's notes; nothing here is simulated):

- **Run 75** (piece `rcl3`; wiring only; review round 90): **the row counter's line L3 is `rc_l3` = NOT
  `tl4_w3113`** (firm for the wire and the two equations): `mra`'s metal along y 13005 runs on by the track x 11592,
  a poly row y 14567 under the bus field and line 1 (y 14350) of the bottom-centre 13-line bus onto `busl`'s row
  (7550,14350); a branch of the same line is the data of `bc2`'s latch unit a. So `rc#_nx_g` = NOR(`rc_l3`,
  `rc#_nx_n`) (marked by the counter cell's own uncertain items).
- **Run 76** (piece `hswl3`; 4 transistors; review round 91): **the 4-bit counter's line L3 is `hsw_l3` = NOT
  `wl_h0_n`, `wl_h0_n` = NOT `wl_h0`** (firm), a two-inverter unit at the head of the array that no package had
  drawn, each input carrying a large diffusion with no gate and no contact (believed capacitors). All three counters'
  L3 lines now have their drivers drawn; `wl_h0` itself (band H0 of `wl`) has no driver in the trace.
- **Run 77** (piece `s4068`; wiring only, two `?M`; review round 92, no findings): **`tl4_w4068` = NOT `lc2_w8822`**,
  the inverter below latch C, by the thin metal x 5967-5981 through `lc1`'s cluster E and the track x 5800 to `tl6`'s
  track U2 (marked: five `?M` stretches over tie boxes). Read from the equations: the inverse of `lc_step`, half a
  clock late.
- **Run 78** (pieces `s7733`, `stb`, `u7900`; 3 transistors; review round 93): **`lc1_w7733`, the data of latch D, is
  the output of `lc2`'s latch B**, and **`ral_stb` = NOR(`lc1_w7733`, `clk_w`)** (firm), a wide NOR in the west half
  of cluster E whose output runs to `tl6`'s port (5755,6350): the source of the RA latches' strobe, open until now.
- **Run 79** (pieces `d8450`, `en`; wiring only; review round 94): **`lc2`'s contact (5622,8910) of latch B's data
  metal on the output box of the inverter NOT `lc1_w7170` is not there** (the build of `lc3_inv`, as `lc3`'s two boxes
  under the same metal); the inverter's output is only the ripple counter's clear `lc2_w8907`, and **latch B's data is
  `eof_w16213` = NOT `rst_lat`**, the latched R0 match outside reset (marked: six `?M` stretches; an assumption the
  reviewer could not check). **Latch B's enable is `clk_lc` = NOT `ck_out`**, firm, and the same net is the enable
  of `tl5`'s latch a and `tl4`'s upper latch (the wire `tl5` drew as w3505). Read from the equations: `lc_step` goes low
  for one clock period per scan line, half a clock after latch B has taken the match.
- **Run 80** (pieces `s5756`, `drv1`, `drv2`; 4 transistors; review round 95): **`clk_w` is the CLK pin through
  two inverters** in the cell row by the CUDISP pad (`clk_w_n` = NOT `clk`, `clk_w` = NOT `clk_w_n`, firm; its
  way up to the NOR marked by `lc2`'s four `?M`). Read from the equations: `ral_stb` can be high only while CLK is
  low. An east branch of the wire to two gates of `bc1`'s group is seen and described, not drawn.

**Superseded within the batch** (what stands at the end is what was applied):

- Run 78 ended on a contradiction (as extracted then, latch B's data was the reset two inverters late, so `lc_step`
  and `ral_stb` could never pulse) and proposed a register entry ("AMB-072", the block's Ambiguity 250) and a re-read
  item ("R65": what the net `lc2_w8450` (old name) / `lc1_w7170` carries). Run 79 found the wrong reading (the contact above)
  before either was entered. **Neither is entered under those numbers**: the contradiction and its resolution are
  written into AMB-060, which they settle, and what is left of the re-read (the line's stretches through `lc3`,
  `busl`, `bl0`, `regs`, not re-read by either run) is in R56. `lc1_w7170` = NOT `rst_c` was not re-read and nothing
  calls it in question now.
- So the numbers are: **R65** is run 79's proposed "R66" (contacts of a thin metal on a small box); **AMB-072** is run
  77's proposed entry with run 80's Ambiguity 263 (the left-centre strip's thin metals over tie boxes); **AMB-073**
  is run 76's capacitors. `notes/blocks/eof.md` cites none of these by number.
- Run 78's "`clk_lc` seen, not drawn" and "`clk_lc`'s source open": drawn by run 79. Run 77's and run 78's
  "Next" lists: replaced by run 80's. Run 75's "`hsw_l3` the one L3 still open": done by run 76. The carried
  leftover "`ports.d/eof.txt`'s `eof_w16432` direction": done by run 75.

Applied:

- **Master list rows**: `eof` (runs 75-80 with their status lines, one Next list in the user's order of 2026-11-30,
  the lists carried from earlier runs, and what is left for the package's own files), `mra` (continue), `busl`,
  `bc1` (continue), `bc2`/`bc3`/`bc4`, `wl`, `bw` (continue) (`wl_h0`'s west end), `tl1`-`tl6`, `lc1`-`lc3`, `ral`,
  `padring`, `trunks` (continue), `busb`/`bustop`, `bl0`, `regs`, and the `rename` row (the runs' proposals, for
  the refresh that follows). The Queue keeps its order; its heading gains a sentence on the user's order of
  2026-11-30 inside `eof`'s row. No row added: every new spot lies in a row's region (`tools/coverage.py` below).
- **Re-read list**: **R65 new** (every metal contact of a thin metal on a small diffusion or buried-contact box read
  from a bright spot in a dark ring and a patch in chip 2's stripped shot: `lc2`, `lc3`, `lc1` first; the check is the
  same build elsewhere under the same metal). R56: the contradiction resolved from `lc2`'s end; the line's other
  stretches still to be re-read, now carrying the scan line counter's step. R41: the thin metal x 5967-5981 as its
  best-constrained case; `lc3`'s thin metal x 5626 drawn plain over its two output boxes, to be `?M`; `lc2`'s four
  `?M` on x 5756. R63: applies to the row counter's rows. R64: L3's top jog at y 7372-7384, `trace/mra.txt`'s
  `M 12587,7130` to begin at y 7378.
- **Guide**: trap 36 extended (one "contact" of the kind outlived `lc2`'s review; what decides is the same build
  elsewhere under the same metal, and a "no hole" test needs a control of the same kind). No new trap: runs 75-78 and
  80 report no method that misled (run 80's diffusion strip taken for a poly column is trap 39's case, not drawn).
- **Ambiguities**: **AMB-060 adopted as reading (a)** (one metal, the 38 px drawn `?M`; the wrong far reading was
  `lc2`'s contact), with the block's Ambiguities 250, 256 and 258 written into it and what the adopted reading does
  not rest on said plainly. **AMB-072 new** (the thin metals x 5967-5981 and x 5756 over tie boxes; the block's 248,
  263). **AMB-073 new** (the two large diffusions on the inputs of the 4-bit counter's L3 driver, read as capacitors;
  the block's 242; run 76 left it to the coordinator: entered because the simulation needs the two nodes marked slow).
  Stay local to the block (read without `?`, agreed by review, nothing rests on them beyond their own piece): 239-241,
  243-247, 249, 251-255, 257, 259-262.
- **Other blocks' notes**: Corrections sections in `mra`, `bc1`, `bc2`, `busl`, `wl`, `lc1`, `lc2`, `lc3`, `tl4`, `tl6`,
  `regs`, `bl0`, `ral`, `tc2`, `trunks`; the glossary's `wl_h#` row (`wl_h0` is the input of the 4-bit counter's L3
  driver). **Port lines** of other packages, as the handoffs give them: `ports.d/busl.txt` (the two lines of line 5
  renamed to `lc2_w8907`, the net their labels are on since run 79; `rc_l3`'s row met; `clk_w` `in`; latch
  B's data line reversed), `bl0.txt` and `regs.txt` (directions reversed for latch B's data line; `clk_w` driven
  from the south, the follower's coordinates corrected), `tl6.txt` (`ral_stb`, `tl4_w4068`, `clk_lc` at y 6350 are
  `in`), `bc2.txt` (latch unit a's data arrives from the north). **Comments** (dated, no geometry) in `trace/mra.txt`,
  `trace/lc3.txt`, `trace/lc1.txt`; `tools/sameconn.py HEAD`: `connections identical`.
- **Floor plan**: `floorplan.d/eof.txt`'s eighteen new lines (the row counter's clear line in four strips, the 4-bit
  counter's driver, capacitors and line, the wires of runs 77-79, the strobe driver, the CLK buffer and its route)
  lie inside coarse blocks that other pieces still need; one provisional block is replaced and removed:
  `floorplan.d/trunks.txt`'s `?logic` "cell row fed by CLK" (6945,18750:7540,18940), now `eof`'s CLK buffer. Nothing
  trimmed in `floorplan.txt` (the pad-ring block along the bottom edge holds much more than the buffer).

**Not applied**, with the reason:

- `notes/blocks/eof.md` and `floorplan.d/eof.txt` (the package is under an active claim; edits on main would meet the
  tracer's own in its next merge): Ambiguity 230 to cite AMB-071 and the run 72 bullets R62 (carried); Ambiguity 249's
  "contact at about (5685,7690)" (none: its Ambiguity 254); Ambiguity 32 and piece `in207`'s box position (run 80);
  "`eof_w16213` has a load now" at run 70's piece `t10484`; the floor-plan line `10474,16238:10494,17766`, which
  still says the 38 px are not drawn. All listed in `eof`'s row for the tracer.
- `notes/blocks/tl5.md` (`tl5` is under mattgodbolt's claim): where it calls the sources of `clk_lc` and
  `tl4_w4068` open; written into the `tl1`-`tl6` row instead.
- `lc2`'s Ambiguity 11 closed as a buried contact (run 79's proposal; it would make `lc2_w8907` = NOT `lc1_w7170`
  firm): a change of `trace/lc2.txt` that no reviewer has read; left as `lc2` drew it, as a task in the `lc1`-`lc3` row.
- `trace/mra.txt`'s `M 12587,7130 y9196 w=14` to begin at y 7378: `mra`'s geometry, R64's task; a comment says so.
- Renames (`rc_l3`, `rc_l3`, the alias families of runs 77-80, `clk_w`): the refresh's, which follows.
- The nine scratch scripts the merge gate's warning 5b names: not on this machine either; in `eof`'s row.
- No cost report regenerated here: `costs/richtw1.json` is also written by the tracer's session on this machine
  (run 81's own cost report will carry this session's coordination figures).

`notes/operation.md`: the tracer updated rows on the branch in runs 77-80; its paragraph on open items and the header
are behind. Left to the refresh that follows this entry.

`out/` rebuilt: 2,525 nets, 4,942 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,068 floor-plan blocks (306 labels in place, 762 numbered; 1,051 before). Coverage: 74.0% traced; in some package
region 99.9%; neither 0.0%; untraced and in no Queue row 0.4% (as before). Ports (`tools/ports.py --prefix eof`): 139
meetings, 144 without a partner. `tools/signals.py --docs`: no former names in the documents.

## 2026-11-30 12:58 UTC  Refresh

The eighteenth refresh (coordinator, on Fable 5.2; coordination, no tracing), after the handoffs of `eof` runs 75-80
(5870c099; the last refresh was 2026-11-30 00:02 UTC). Active claims: `eof` (waitingforvsync) and `tl5`
(mattgodbolt); neither was touched, but the renames reach their files (catch-up below). **`eof` run 81 was merged
while this refresh was running** (1348b6c, 13:38 +0100; its handoff waits in `handoffs/`, not applied: it arrived
after the batch above was pushed). The first push of the renames was rejected for it; the rename commits were
rebased onto it (three conflicts, in `floorplan.d/eof.txt`, `notes/blocks/eof.md` and `notes/operation.md`, each
resolved to main's side and renamed again with `tools/rename.py`), and `tools/names.py compare` was run again
against a snapshot of main as merged: 4 nets renamed, only names changed.

Renames, in three batches (old names under the glossary's Former names; sentences that named both an old and a new
name were reworded first, "the wire `tl5` called w2722", so that none reads "A is A"):

- The row counter's line L3, one firm net with the output of `tl5`'s strong inverter and the data of `bc2`'s latch unit a (`eof` run 75; `names.py candidates`, section 1): `tl5_w2722` -> `rc_l3`, `bc2_w14912` -> `rc_l3`.
- Latch B's output, one firm net from `lc2`'s latch to `lc1`'s gate E1 and the strobe NOR (`eof` run 78): `lc2_w8341` -> `lc1_w7733`.
- The NOT `ck_out` net of `cdp3`'s inverter, one firm net (no uncertain item) that enables latches B and C, `tl5`'s latch a and `tl4`'s upper latch (`eof` run 79), onto a name that says what it is, after `clk_tl`: `lc2_w8646` -> `clk_lc`, `lc2_w8169` -> `clk_lc`, `tl5_w3505` -> `clk_lc`.
- The CLK pin through two inverters (`eof` run 80's proposal; both names on one piece without uncertain items with the driver, both equations firm): `lc3_m5756` -> `clk_w`, `busl_x6820` -> `clk_w`.

Glossary: new rows `clk_lc` and `clk_w`; the rows of `rc_l3`/`hsw_l3`, `lc1_w#`, `lc2_w#`, `bc2_w#`, `lc3_m#` (one
name left under it), `busl_x#`, `clk_w_n`, `ck_out` and `ral_stb` say what is known now. North of `lc2`'s four `?M`
stretches the name `clk_w` rests on them (AMB-072), as the glossary row says.

**Left unrenamed on purpose**, each for a reason:

- The counters' pass-gate line (`cnt_gab` -> `rst_cnt` at the next refresh) and gate 9's own label, a firm alias of it:
  by `eof` run 81 the line is a reset copy in `rst`'s sense (= NOT `lc1_w7990`, firm) and the run proposes `rst_cnt`.
  Left for the refresh that follows that run's handoff, so that the rename comes with AMB-017's resolution and the
  corrections to the notes that call the line the counters' transfer gate line (in the `rename` row).
- `tl4_w4068` and the label of the inverter below latch C; `eof_w16213` and the two labels of latch B's data line:
  joined only across `?M` stretches (trap 17; AMB-072, AMB-060). The two labels of latch B's data line share one
  firm piece and stay two names, as the earlier refreshes left them (the net is joined elsewhere through uncertain
  items; R41 will put a `?M` between them).
- `lc2_w8907` (the ripple counter's clear: marked by `lc2`'s `?P`/`?B`); `lc1_w7170`'s family, as before.
- `tl3_w3373` (= NOT `ck_out`, firm: a local inverter with one load, latch A's enable): no `clk_*` name given; it is
  not part of what was merged. A doubt for the next refresh: whether it should have one, now that `clk_lc` has.
- `hsw_l3`, `wl_h0`, `wl_h0_n` (named for their places; what `wl_h0` is, is open).
- `rst_a_n`, `rst_ck`, `rst_rc`, `rst_lat`, `eof_w16213`, `eof_w17734`, `ck_g5`, `ck_g6`, `wr_data_e_n`, the names
  joined only through uncertain items, the template pin names and the older aliases whose glossary rows say why: as
  on 2026-11-29 and at the last refresh.

**Catch-up for branches in flight** (`eof`, `tl5`, any other): after merging main, run (pairs: old -> new)
`tools/rename.py tl5_w2722 rc_l3 bc2_w14912 rc_l3 lc2_w8341 lc1_w7733 lc2_w8646 clk_lc lc2_w8169 clk_lc tl5_w3505 clk_lc lc3_m5756 clk_w busl_x6820 clk_w` (-> the four nets),
then check that no `@alias` line aliases a name to itself, and take this journal's, the master list's and the
glossary's rename records from main as they stand. The merge itself can conflict where a branch has added lines
next to a renamed line (for `eof`: the ends of `trace/eof.txt`, `floorplan.d/eof.txt`, `ports.d/eof.txt`, the Next
lists of `notes/blocks/eof.md`; the rows of `notes/operation.md` and `notes/signals.md`): take main's line and
keep the branch's additions, then run the command.

`notes/operation.md`: header (2026-11-30; 2,524 nets, 4,942 transistors; eighteenth refresh); 1,051 of 1,469
equations firm (1,047 of 1,464 at the last refresh: five new firm equations, `hsw_l3`, `wl_h0_n`, `ral_stb`,
`clk_w_n`, `clk_w`; one stopped being firm, `lc2_w8532` = NOT latch B's data, whose data now comes across `?M`
stretches; none changed status between this run's two snapshots, only names). The rows on `lc_step`, latch B,
`ral_stb`, the buffered CLK, the three counters' lines L3 and `rst_cnt` are the tracer's own, written on the branch
in runs 75-81 and checked here against `tools/unsure.py --equations`: they stand, with what is inferred by hand
marked "from the equations, not simulated". Changed by the refresh: the short answers (the row counter's L3 traced
to `rc_l3` = NOT `tl4_w3113`; the counters' pass-gate line is a copy of the reset; R0's latched match also reaches
latch B, whose output makes `lc_step`'s latch input and the RA strobe: marked, AMB-060); `clk_lc` enables four
latches (it said latch C only); the `lc_step` row's Mark column no longer lists as open the sources of `ck_out`,
`lc1_w7733` and latch C's enable (traced: the clock buffer, latch B, `clk_lc`), and names what is open (the edge at
which `h_eq_r0_q` changes); the `tl5` column's "what any of the signals is" open no longer; `ral_stb`'s source
"was open until 2026-11-30"; **"Not established at all" no longer calls the enable of the step cluster's latch A
open** (`tl3_w3373` = NOT `ck_out`, firm since `tl3` run 16) and says how far `lc_step` and `ral_stb` are traced;
the latch node in `bc2`'s rail column: the thin metal over it passes without a contact as read (AMB-060, not "an
uncertain contact"); AMB-072 and AMB-073 cited where the page cited the block's Ambiguities 248, 263 and 242.
Closing ranges: AMB-001 to AMB-073, R1-R65.

`out/` rebuilt: 2,524 nets, 4,942 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,070 floor-plan blocks (306 labels in place, 764 numbered; two more than after the handoffs: run 81's lines); crops
of the left-centre strips and of the bottom edge by the CUDISP pad (`cache/scratch/refresh/fpB_lc.png`,
`fpB_clkw.png`) show no overlapping labels or misplaced blocks; the CLK buffer's block stands alone where the
provisional "cell row fed by CLK" was. Coverage: 74.0% traced; in some package region 99.9%; untraced and in no Queue
row 0.4%. `tools/signals.py`: 0 not in the glossary; `tools/signals.py --docs`: no former names in the documents.

**Not done, for the owner**: (1) no cost report was regenerated (`python3 tools/costs.py`, the skill's step 4):
`costs/richtw1.json` is written by the tracer's session on this machine too (last at 0484f98a), and a second
writer on main would meet it in its next merge; its next report carries this session's coordination figures.
(2) The handoff of `eof` run 81 waits (`handoffs/eof-20261130-133842-1348b6c.md`): AMB-017's resolution, the
`rst_cnt` rename, the rows of `lc1`-`lc3` and `mra`.

## 2026-11-30 16:50 UTC  Handoffs: `eof` runs 81-83, `mra` run 5

Four handoff files, applied together by the coordinator (on Fable 5.2; coordination, no tracing), oldest first and
each read before any was applied: `eof` run 81 (merged 1348b6c), `mra` run 5 (9637c52), `eof` run 82 (d97805a), `eof`
run 83 (13dc3e9), all traced on Fable 5.2 in richtw1's session on 2026-11-30 (13:19 to 16:43 +0100). **No tracer is
running**: the owner stopped the loop of rounds after run 83 (16:54 +0100). The claim `eof` is still held by
waitingforvsync (kept with `--continue`) and its working tree and `mra`'s left-over one were not touched; the `mra`
claim was released at a6a2698c. `tl5` (mattgodbolt): not touched. Over the four: 28 transistors added (4,942 -> 4,970:
load 1 of the counter cell, 19 here and 9 by `ur`'s copies), 56 nets fewer (2,524 -> 2,468: 28 `_rb` are their `_q_n`,
28 `_z` their `_q_buf`), **thirty-two uncertain items drawn firm in two other blocks' trace files** (`trace/tl3.txt`,
twelve `?M`; `trace/tla.txt`, one `?P` and nineteen `?M`; no coordinate changed) and one `?D` of `mra` drawn firm.
Full extraction on main: 2,468 nets, 4,970 transistors, 0 errors, 0 warnings; 1,058 of 1,497 equations firm (1,051 of
1,469 before); 108 nets joined only through uncertain items (112), 1,137 uncertain items (1,197); 0 names outside the
glossary, 0 open joins. Spot checks of the overlay against the metal shots and the clean shot
(`cache/scratch/refresh/hS-20261130-eof81-corner.png`, `-eof81-pad.png`, `-mra5-nx.png`, `-eof82-box.png`,
`-eof83-foot.png`, `-eof83-w.png`): the thin metal y 6849 with its end pad and plain corner, and V5's foot on gate 9's
pad with its hole, are as drawn; the selector's diffusion, load 1 and the tongue under line B lie where the photo has
them; at the box (4105,3550), the foot (2936,3539) and `tl1_ua`'s tie box under W the views show no pad and no hole,
and cannot show more (what the runs rest on there is row-by-row measurement, not a view).

What they establish (marks as in the tracer's notes; nothing here is simulated):

- **`eof` run 81** (piece `gab`; wiring only; review round 96, no findings): **`rst_cnt` is the reset, buffered**: the
  output of gate 9 of the left-centre gate column, reached from `busl`'s end pad (6146,6847) by a poly row, an end pad
  (5668,6847), a thin metal y 6849 and `lc1`'s metal V5. `rst_cnt` = NOT `lc1_w7990`, `lc1_w7990` = NOT `rst_c`, down
  to `rst` = NOR(`lpstb_b`, `res_b`): all firm. So the line x 12902 of the mid-right counters and the RA latches'
  force line are low outside reset: the pass transistor between `_m` and `_mb` conducts only in reset, and outside it
  R9's comparator sees the RA latches' node a alone (from the equations, not simulated).
- **`mra` run 5** (cell `mra_col2`; review round 1 found one thing that changes a connection, fixed; round 2, a fix
  check, no findings): **the counter cell's next-value network is extracted.** `_nx` is the output of a two-way
  selector on one diffusion, between `_q_buf` = NOT `_q_n` (a new inverter) and `_q_n`: `_nx` = `_q` XOR carry-in, and
  the master takes `_nx_g` = (`_q` XOR carry-in) AND NOT L3 on its clock. **The hold device's far side (R9's free
  stub) is `_q_buf`** (found by the review: a tongue under line B and a neck under line A's edge line), so the slave
  is fed back from its own restored copy. Every equation of the cell is still marked (the `?` items of runs 1-4). The
  handoff's paragraph on when a comparator sees which count is the tracer's reading of the equations and the clock
  generators, not simulated.
- **`eof` run 82** (pieces `m4105`, `m3955`; a re-read; review round 97, no findings that change a connection): the
  two thin metals of the middle cluster are one metal each across their twelve boxes, no pad, no contact; five
  equations firm: `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`), `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), `tl1_w3636`,
  `tl1_w4678`, `tl1_w4703`.
- **`eof` run 83** (pieces `fb`, `w`; a re-read; review rounds 98 and 99, no findings that change a connection): the
  foot of `rcs_u3425`'s second gate joins the tie box of `rcs_b1`'s load plate (**`rcs_u3425` = NOR(`rcs_b1`,
  `rcs_bc3460`)** firm), and thin metal W is one metal across its nineteen stretches (**`sl_l3` = NOT `rcs_u3288`**
  firm). On seven boxes as wide as W no line is certainly the metal's own; continuity rests there on the clean shot's
  protected centre, no pad and no hole.

**Superseded within the batch** (what stands at the end is what was applied):

- Run 82's handoff proposes for trap 27 "the x of a thin metal's two edge lines does not exclude a pad ...; the
  spacing of the two lines does". Run 83's review (round 99) found the spacing a weak measure too (W's own end pad has
  25 px or more on only 15 and 12 of 41 rows). **Applied as run 83 has it**: neither excludes a pad; the twelve
  stretches of run 82 get a re-read item (R67).
- Run 81's Next list ("(1) `mra`'s next-value network ...; (3) the marked joins of the step logic") is replaced by run
  83's; `mra` run 5 and runs 82-83 did its items (1) and (3). Run 81's "what `mb` does outside reset" stays open
  (`mra`'s Not done 2; AMB-002).
- The handoffs' counts for `notes/operation.md`'s header (run 81: 2,524 nets; runs 82-83: "1,051 of 1,469 is the
  refresh's") are the refresh's, which follows this entry.

Applied:

- **Master list rows**: `eof` (runs 81-83 with their status lines and one Next list in the user's order of
  2026-11-30), `mra` (continue) (run 5; what is left, with the region to claim for the cell's `?` items; runs 1-4
  never reviewed), `ur` (continue), `tla` (continue), `tl1`-`tl6`, `lc1`-`lc3`, `busl`, the wave rows of `mra`, `ur`,
  `wl`, `ral`, and the `rename` row (the runs' proposals, for the refresh). The Queue keeps its order; no row added:
  nothing new lies outside a row's region (`tools/coverage.py` below).
- **Re-read list**: **R9 done** (`z` is `_q_buf`). **R66 new** (`mra` run 5's proposal): every contact box, strip end
  or hold device's far side drawn as a free end between thin metals in the arrays (`larr`, `cdp1`-`cdp4`, `rdp2`,
  `rdp3` first), by a profile through the box out past both metals and a copy of the cell with different metal. **R67
  new** (run 83's proposal): run 82's twelve stretches looked at again for a pad, 3935-4130 x 2880-5470. R41: `tl3`'s
  two metals and W done, the method, and what is left of the item. R8: line A's dark 45 px at y 10102-10148 over the
  tongue and neck. R64: lines A and B inside the master row.
- **Ambiguities**: **AMB-017 resolved** (the reset, buffered; readings A and B struck). **AMB-022 resolved** (the foot
  drawn firm; the hue test proposed on 2026-11-29 was tried and does not separate there). **AMB-033 resolved as read**
  (the thin metal x 4099-4111 by run 82, W by run 83, with what the evidence is at the seven boxes as wide as W).
  **AMB-032 resolved as read for the thin metal x 3948-3962; open for `tla`'s thin metal E** (ten `?M`, not re-read).
  AMB-013: no longer rests on AMB-032. AMB-002: it now decides whether the counters' masters are static outside reset
  and whether the slaves' hold device holds. No new entry: none was proposed. Stay local to `eof`'s notes (read
  without `?`, agreed by review): its Ambiguities 264-275; to `mra`'s: E1-E7.
- **Guide, trap 27** (the change to a rule tracers work by; applied only as far as rounds 97-99 support). The rule
  itself is unchanged: on a first tracing such a stretch is drawn `?M`. The heading was: "**A thin metal over a
  load-tie or node box cannot be shown continuous from these photos; record it so the tools see it.**" It is now: "**A
  thin metal over a load-tie or node box cannot be shown continuous from its bright body in these photos; record it so
  the tools see it** (heading narrowed 2026-11-30: it read "cannot be shown continuous from these photos"; what else
  can show it, and how far, is this trap's last paragraph)." Nothing else of the trap's text is changed. One paragraph
  is added at its end, quoted in full below. Not taken from the proposals: run 82's "the spacing of the two lines does
  [exclude a pad]" (refuted by round 99), and any wording that the method shows such stretches to be pass-overs in
  general: the evidence is thirty-one stretches of three metals of one kind.
- **Guide, trap 29**: one paragraph added (a diffusion can leave a contact box as a tongue under one thin metal and
  turn as a 12 px neck under the edge line of the next; what found it; the method for a loose end on a box between
  thin metals), with R66.
- **Other blocks' notes**: Corrections sections in `lc1`, `lc2`, `busl`, `ral`, `wl`, `mra`, `ur`, `mrach`, `tl1`,
  `tl2`, `tl3`, `tla`. **`eof`'s own notes** (no tracer at work, so corrected on main this time): one Corrections
  section with what the last pass carried for the tracer (Ambiguity 230 is AMB-071, run 72's bullets R62; Ambiguity
  249's contact is none; Ambiguity 32's box; `eof_w16213` has a load; the register's numbers AMB-072, AMB-073, R65)
  and the numbers of this batch. **Port line**: `ports.d/busl.txt`, the note of `rst_cnt`'s row port at
  (6118,6836-6858): `in` is traced.
- **Floor plan**: `floorplan.d/eof.txt`'s two new lines of run 81 lie inside the left-centre blocks, which other
  pieces still need: nothing trimmed in `floorplan.txt`. One label of `floorplan.d/eof.txt` corrected (carried: the
  line `10474,16238:10494,17766` is one net since run 79).

**Trap 27's added paragraph, as it now stands in `notes/tracing-guide.md`:**

> And **what has made such a `?M` firm, and what cannot** (`eof` runs 82-83, 2026-11-30; review rounds 97-99;
> R41, R67). The rule above stands for a first tracing: the stretch is drawn `?M`. Thirty-one such stretches
> were drawn firm afterwards, each re-read at its own place and agreed by an independent review: those of three
> thin metals 13-15 px wide in the top-left logic (x 4099-4111 and x 3948-3962 in `tl3`, six each; W, x
> 2690-2703, in `tla`, nineteen), over boxes of `tl1`'s and `tl3`'s builds. That is evidence about those
> thirty-one, not a finding that such stretches are pass-overs elsewhere: every other `?M` of this kind stays
> `?M` until it has had the same re-read with its own controls. What the re-read was, and where it stops:
> (a) **The metal's body is not seen over a box; its two edge lines can be, row by row, in both metal shots.**
> `tools/eof_edgepair.py XW XE Y0 Y1` (the lines' x from a plain stretch of the same metal) prints for every
> row whether each line is found; `tools/eof_gamma.py` gives a brightened view. Controls, by the same command:
> a plain stretch (both lines on every row); a box that no metal crosses (both on 0 of 61 rows); the pair moved
> sideways (`--shifts`); a real break (neither line for 17 and 22 rows running across 20 px of bare ground
> between two metals on the track x 9099, y 15839-15860). Where chip 1's metal shot does not single the lines
> out (a moved pair does as well), the reading is chip 2's alone: say so.
> (b) **A line found on a box's rows can be the box's own ring line.** Where the box under the metal is as wide
> as the metal, or its ring lies at one line's x, the test finds the box's lines as "the metal's": a pair moved
> by 2 px to the box's own x fits better, and copies of the build with no metal over them show the same lines.
> Controls: the same test on the clean shot, where there is no metal (`--layers acid1b`), and small shifts
> (`--shifts="-3,-2,2,3"`). This was so at seven of W's nineteen stretches, and for the west line at three of
> the six tie boxes under x 3948-3962. **On the centre rows of such a box no line is certainly the metal's
> own**, and the reviewer could not check one. What was used there instead, and it is weaker: the clean shot's
> protected colour over the box's centre against copies of the same build with no metal (cream
> 149-172/105-143/98-125 against dark 39-60/27-31/26-31 at `tl1_ua`'s tie box); the metal's own lines reaching
> the box's outline at both ends; the metal's edge cutting the box's bright interior short in both metal shots
> (6-7 px at the three tie boxes); at four boxes the east line of the metal's margin in chip 1's fringed
> stripped shot (trap 4; re-run by the reviewer, not independently controlled). A break inside the box's own
> outline bar (8-12 rows) is not excluded by any of these.
> (c) **Neither the x of the two lines nor their spacing excludes a pad.** A pad's ring stands only 2-4 px
> further out on each side, inside the test's window (run 82's first argument, refuted by round 97); and the
> spacing (run 82's second: 19-23 px on its twelve stretches against 26-28 on the metals' end pads) is a weak
> measure: W's own end pad has 25 px or more on only 15 and 12 of 41 rows, and 21-23 across its centre rows
> (round 99). "No pad" rests on views (a pad of these metals is a square ring about 40 px across round a hole)
> and on the stripped shots. The twelve stretches of run 82 are to be looked at again for this (R67).
> (d) **"No contact" is a separate test**: no patch of a contact hole's size between the lines in the clean
> shot (`tools/eof_greenw.py XW XE Y0 Y1`, with the hole of the metal's own end pad as the control), and trap
> 26's look through the centre in all three stripped shots. A green strip at a box's outline that is solid in
> the other two stripped shots is the box's edge (trap 26). **A tie box of the `tl1_ua` build reads green or
> neutral at its centre in chip 2's stripped shot and in chip 1's fringed one with or without a metal over
> it**: not a hole; the clean shot decides (red far over green there, and no block of green such as the end
> pad's 12 x 9 px).

**Not applied**, with the reason:

- `notes/blocks/rdp2.md` and `notes/blocks/bd1.md` (`mra` run 5: "any note that follows a row's second east wire as
  z"): neither has such a passage (searched for `z`, the stub and x 13050); `mrach.md` has it and is corrected.
- `notes/blocks/tl5.md`, `trace/tl5.txt`, `ports.d/tl5.txt` (mattgodbolt's claim): nothing is proposed for them but
  the method of runs 82-83 for `tl5`'s own thin metal W; written into the `tl1`-`tl6` row for its owner.
- The bodies of `notes/blocks/mra.md` and `notes/blocks/eof.md` are not rewritten: corrections are appended as dated
  sections, as for every block. `mra`'s Not done 5 (its Ports table against the new `ports.d/mra.txt`) is the next
  tracer's and is in its row.
- Renames (`rst_cnt` and gate 9's label; the alias families that runs 82-83 made firm) and `notes/operation.md`'s
  header, counts and short answers: the refresh's, which follows.
- Seen, not proposed by any handoff and not changed: `ports.d/cdp2.txt`'s line for the reset copy's metal west of the
  pad (7335,6845) still has direction `?` (it is `in`: the driver lies west); for `cdp2` (continue).
- No cost report in this step: the refresh's step 4 decides it.

`out/` rebuilt: 2,468 nets, 4,970 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins, 1,070
floor-plan blocks (306 labels in place, 764 numbered; as before). Coverage: 74.0% traced; in some package region
99.9%; neither 0.0%; untraced and in no Queue row 0.4% (as before). Ports: `tools/ports.py --prefix eof`, 147
meetings, 142 without a partner; `--prefix mra` (its first ports file), 2 meetings, 57 without a partner; `--prefix
busl`, 240 and 84. `tools/signals.py --docs`: no former names in the documents. Commits: 5ae39300 (register, guide,
master list), fe5072b2 (blocks' notes, port note, floor-plan label), and this one (`out/`, the journal, the four
handoff files removed).

## 2026-11-30 17:22 UTC  Refresh

The nineteenth refresh (coordinator, on Fable 5.2; coordination, no tracing), after the handoffs of `eof` runs 81-83
and `mra` run 5 (3ceb49d3; the last refresh was 2026-11-30 12:58 UTC). Active claims: `eof` (waitingforvsync; no
tracer running, working tree not touched) and `tl5` (mattgodbolt); the renames reach files of both (catch-up below).
No handoff waits. Nothing was pushed by anyone else while it ran: every push was a fast-forward.

Renames, in three batches, each checked with `tools/names.py compare` against a snapshot taken before the first (5
nets renamed in all, only names changed; no transistor, connection or equation differs). Before them, as a commit of
its own (103e94c8), the sentences that named both an old and a new name of one net were reworded so that none reads "A
is A" (the old wire is described: "the wire `tl1` called w3594", "thin metal W's lower label"); the journal's own
rename records are left as written. Old names are under the glossary's Former names, each with a line saying what it
was.

- The reset's copy for the mid-right counters and the RA latches, one firm net from gate 9 of the left-centre gate column (`eof` run 81; `names.py candidates`, section 1): `cnt_gab` -> `rst_cnt`, `lc2_w8127` -> `rst_cnt` (the run's proposal; named after `rst_ma`).
- The two joins that `tl3`'s thin metals make, firm since `eof` run 82 (no uncertain item left on either): `tl1_w3594` -> `rst_ck`; `tl1_w4937` -> `tl3_e3550`, `tl3_tm3955` -> `tl3_e3550`, `tl3_tm3955_u` -> `tl3_e3550` (placeholder to placeholder, onto the alias lines' first name).
- Thin metal W's net and the feedback gate of the step request's latch, firm since `eof` run 83: `rcs_thin_w` -> `sl_l3`, `rcs_u3288_n` -> `sl_l3`; `rcs_iso2958` -> `rcs_b1`.

Glossary: `rst_cnt` has the row of the counters' gate line, rewritten (what it is, its way from gate 9 to band H4, its
two kinds of load); the rows of the labels that went are folded into the rows of `sl_l3`, `rcs_b1`, `tl3_e#`, `tl1_w#`
and `lc2_w#`, and the pattern rows that no longer match a net are removed. In `trace/tl3.txt`, `trace/tla.txt` and
`trace/eof.txt` a dated comment stands where each alias line went. The master list's `rename` row has the same record.

**Left unrenamed on purpose**, each for a reason:

- `lc1_w7990` (= NOT `rst_c`, firm; the inner node of the two-inverter buffer that makes `rst_cnt`, one gate load) and
  `tl3_w3373` (= NOT `ck_out`, firm; the doubt the last refresh left for this one): both are single-name nets whose
  equations the glossary gives, like `lc1_w7170` and `eof_w17734`, which the earlier refreshes left; no run proposed a
  name for either. **For the owner**: whether the firm inverse of a named signal is to get an `_n` or `clk_*` name of
  its own (it would be `rst_cnt_n` and something like `clk_tl3`).
- `rst_c` (the left array's line of the same kind as `rst_cnt`): its driver is not drawn, so whether it is the same
  net is not known.
- `tl4_w4068` and the label of the inverter below latch C; `eof_w16213` and the two labels of latch B's data line;
  `lc2_w8907`; `hsw_l3`, `wl_h0`, `wl_h0_n`; `rst_a_n`, `rst_ck`, `rst_rc`, `rst_lat`, `eof_w17734`, `ck_g5`, `ck_g6`,
  `wr_data_e_n`; the names joined only through uncertain items (`names.py candidates`, section 2: 27 nets); the firm
  aliases that section 1 still lists (`ar#_q`, `d#_in`, `hc#_tab`, `rc#_tab`, `cdp4_n_s#`: cell pin names made from a
  template, or older aliases whose glossary rows say why both names are kept): as at the last refresh, for the reasons
  given there.

**Catch-up for branches in flight** (`eof`'s and `mra`'s working trees predate the renames; `tl5`; any other): after merging main, run (pairs: old -> new) `tools/rename.py cnt_gab rst_cnt lc2_w8127 rst_cnt tl1_w3594 rst_ck tl1_w4937 tl3_e3550 tl3_tm3955 tl3_e3550 tl3_tm3955_u tl3_e3550 rcs_thin_w sl_l3 rcs_u3288_n sl_l3 rcs_iso2958 rcs_b1` (-> the five nets),
then check that no `@alias` line aliases a name to itself, and take this journal's, the master list's and the
glossary's rename records from main as they stand. A merge can conflict where a branch has added lines next to a
renamed or reworded one (for `eof`: the end of `trace/eof.txt`, `ports.d/eof.txt`, the Status and Next lists and the
new Corrections section of `notes/blocks/eof.md`; for `mra`: the new Corrections section of `notes/blocks/mra.md`; the
rows of `notes/operation.md` and `notes/signals.md`): take main's line, keep the branch's additions, then run the
command.

`notes/operation.md`: header (2026-11-30; 2,468 nets, 4,970 transistors; nineteenth refresh); **1,058 of 1,497
equations firm** (1,051 of 1,469 at the last refresh). Against that refresh's equations: seven changed status, all
from marked to firm and none in what it says (`rcs_a2`, `rcs_e4`, `rcs_u3425`, `sl_l3`, `tl1_w3636`, `tl1_w4678`,
`tl1_w4703`); 28 are new, all marked (`*_q_buf` = NOT `*_q_n`, one per counter bit); none stopped being firm; none
changed between this run's two snapshots but in names. The rows on the step cluster, on `rst_cnt` and on the counter
cell were written on the branches in runs 81-83 and `mra` run 5; each equation they cite was checked here against
`tools/unsure.py --equations`, and they stand. Changed by the refresh: the short answer on comparators (every equation
from R9's match to `rc_step` is firm; the comparator's own output is not); `rcs_b1` "is believed to be a latch"
becomes one side of a cross-coupled pair on two firm equations; `rcs_a2`'s equation is firm while what `tl3_w3803`
stands for is not identified; **the carry into bit 0 of each counter is a count enable by the cell's equations**
(marked with the cell; its sources open; it was "Open" without more); the slave's restored copy leaves the row by a
strip whose join rests on one uncertain item, to a poly that ends free by `mrach`'s reading; under "Reset", what a
counter's master loads while L3 is low is no longer "the open next-value network", and what joining `_m` and `_mb` in
reset brings about is said to be not worked out, with AMB-002 deciding whether the master is static outside reset;
`rst_cnt` has its bullet among the reset's copies under "Reset from the pins"; the row on `tl1`'s enable no longer
says the thin metal's lines "keep their spacing (no pad)": no pad is seen in the views, the spacing is a weak measure,
R67; "Not established at all" says what of the step logic is firm and that none of it is simulated. Behaviour that the
tracer inferred by hand (when a comparator sees which count; what the RA latches hold) stays worded "from the
equations, not simulated". Closing ranges: AMB-001 to AMB-073, R1-R67.

`out/` rebuilt: 2,468 nets, 4,970 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins, 1,070
floor-plan blocks (306 labels in place, 764 numbered; as after the handoffs). A crop of the left-centre strips
(`cache/scratch/refresh/fpC_lc.png`) shows no overlapping labels or misplaced blocks; the legend has `rst_cnt` on its
three route lines and on gate 9. Coverage: 74.0% traced; in some package region 99.9%; untraced and in no Queue row
0.4%. `tools/signals.py`: 0 not in the glossary; `tools/signals.py --docs`: no former names in the documents. **A cost
report was regenerated** this time (`python3 tools/costs.py`, the skill's step 4; no tracer's session is writing
`costs/richtw1.json` now): only the coordination figures changed (133 responses more, all on Fable 5.2). Commits:
103e94c8 (rewording), 3503ee9f, 54c60467, 324ae08a (the three batches), 9ed0b857 (the rename row), bccb942b
(`operation.md`), 5ca48add (`out/`, cost report), and this entry.

## 2026-11-30 18:12 UTC  Workflow: rounds as batches, a brief in place of the long files, a progress line

The user asked why the cost per transistor keeps rising with more people at work, and for the
workflow to be made cheaper where it can be. Measured today from the committed cost reports and
from the transcripts of this day's loop (ten tracing rounds, twelve reviews, one coordinator pass):

- The transistor count stopped measuring the work on 2026-11-21. 3,638 transistors came on
  2026-11-17 (the arrays: one cell drawn, placed many times) at 0.32 dollars each (API prices);
  from 2026-11-22 to 2026-11-28 about 1,400 dollars added 26. What is done now is wires between
  blocks, re-reads and uncertain items settled.
- A round of one small piece cost about 27 dollars whatever the piece: 53% review (the reviewer,
  and the tracer dealing with its report), 37% tracing, 7% reading in, 3% merge and handoff. A
  tracer held 125,000 to 170,000 tokens before it claimed anything and 300,000 to 440,000 at its
  peak; every turn re-reads all of it.
- The shared notes had outgrown a session: the master list 371 kB (the `eof` Queue row alone
  49 kB), `operation.md` 195 kB, `eof`'s notes 1.7 MB. The skill said to read them in full;
  tracers read them in part, by search, and said so in every report.

Changed (the full review, its brief, the three-round limit and the gate are as they were):

- **A round of small pieces is a batch with one review**: up to five wiring pieces or re-reads,
  which may follow from one another; small cells of one build stay at three and a dozen
  transistors. A batch stops at once when a piece shows the trace contradicting itself.
  (`/trace6845` step 5, `notes/workflow.md` step 6, `CLAUDE.md` step 5.)
- **`tools/brief.py`** prints the claims, the handoffs and the Queue in one line per row, and
  with a prefix the package's rows and the current Status and Not done of its notes. The skill's
  step 1 no longer says to read the master list, `operation.md` or whole notes files through.
- **Notes and rows state the present**: one Status and one Not done per block, rewritten at each
  run; a handoff summary of about 150 words; a Queue row of about 600 characters whose status a
  handoff replaces. Rows longer than that are cut down when next touched (none was cut today).
- **`tools/claim.py extend`** adds a region to a held claim in one commit (most rounds today
  released and re-took their claim two or three times). Tried as dry runs only so far.
- **`tools/openports.py`** asks the full extraction, for every signal port, whether another
  package's drawing continues the wire: of 1,125 signal ports 979 are joined (329 of them to a
  package whose ports file does not list its side: bookkeeping), 146 are open ends (47 on a net
  that other packages draw elsewhere, 99 on a net only the port's package draws), none lies where
  nothing is drawn. `--undriven`: 82 of 2,468 nets gate a transistor and have no channel
  terminal (input pins among them). Signals are joined by drawn geometry only (only `vss` and
  `vcc` by name), and the build's 0 errors and 0 warnings mean every meeting of two packages'
  drawings is already reconciled: no pass over the trace can merge more; the open ends are tracing.
- **`tools/progress.py --append`** writes one line per coordinator pass to `notes/progress.tsv`.
  The first: 4,970 transistors, 2,468 nets, 1,058 of 1,497 equations firm, 1,137 uncertain items,
  146 open ends, 82 undriven nets, 60 of 67 re-reads open, 34 of 40 Queue rows open.

Expected: 25 to 30% less per small piece from batching (an estimate: a longer session re-reads a
larger context, which takes back part of what the shared review saves), and about a dollar a
round from the brief. Not done: cutting the existing long rows and notes; a cheaper review for
plain wiring (it would weaken the review rule: the user's decision); a static check for nets that
can never change.

## 2026-11-30 18:31 UTC  Handoff: `tl5` run 6

One handoff file, applied by the coordinator (on Fable 5.2; coordination, no tracing): `tl5` run 6 (Matt Godbolt, on
Fable 5.2; traced 2026-11-30 10:54 -0600, merged 44ca5f9 at 11:27 -0600, handoff f95cb823). **His claim is kept and
he continues**: the claim, the branch and his files (`trace/tl5.txt`, `notes/blocks/tl5.md`, `ports.d/tl5.txt`,
`floorplan.d/tl5.txt`) were not touched. No other handoff had arrived. The claim `eof` (waitingforvsync, nobody at
work) and the working trees of `eof` and `mra` were left alone. Full extraction on main: 2,468 nets, 4,970
transistors, 0 errors, 0 warnings; 1,058 of 1,497 equations firm; 108 nets joined only through uncertain items, 1,137
uncertain items: all as after the last pass, as the handoff says (a re-read: one comment in `trace/tl5.txt`).
`tools/unsure.py` does not list `tl5_w4937`. Spot checks of the overlay against both metal shots and the clean shot
(`cache/scratch/refresh/hS-20261130-tl5r6-pad.png`, `-latcha.png`, `-tieb.png`): W lies where it is drawn (x
5031-5045), its north pad (5038,2685) has its hole in the clean shot, the latch-top box of latch a is as wide as W
and the upper tie box of latch b lies under it, with no ring and no widening in the views; they cannot show more
(what the run rests on is row-by-row measurement, not a view).

What it establishes (marks as in the tracer's notes; nothing simulated):

- **Thin metal W of `tl5`'s gate column (`tl5_w4937`, x 5031-5045) is one metal from its pad (5038,2685) to its pad
  (5038,5237), with no contact on the way**, as drawn since the first round. Re-read item R41 asked for its dark
  stretches over the tie boxes to be drawn `?M`; they were read instead, at the 22 places where neither metal shot
  shows the metal's body for 12 px or more, by the method of `eof` runs 82-83, and W stays plain metal. At sixteen
  the clean shot lacks at least one of the metal's two edge lines, so that line in the metal shots is the metal's
  own; the six over the three latch-top boxes (as wide as W) rest on chip 1's clean shot, the margin lines of chip
  1's fringed shot and brightness in both metal shots. No pad in the views, no hole. Review round 6 (full): no
  findings.
- So `tl5_w4937` = NOT `tl4_w4068` and `rcs_bc3460` = NOR(`clk_tl`, `rcs_e3`, `rcs_e4`, `tl5_w4937`) stay firm
  (both checked here in `tools/unsure.py --equations`): no equation changed and none became marked.

Applied:

- **Master list, the Queue row `tl1`-`tl6`: cut to the rule of today** (a row says what the package is, where it
  stands and what is left; a handoff's status line replaces the status): **18,965 characters before, 716 after**
  (its status cell 660). It names the five strips that are done and released, `tl5` with run 6's status line, and
  what is left: for `tl5` R39, R42, R43, R46 and its notes' Not done; for `tl3` R67; for `tl1` one `?M` (AMB-069).
  The Queue keeps its order; no row added. Where the removed text is recorded is the next section.
- **Re-read list, R41**: `tl5`'s part done 2026-11-30, by reading, not by `?M` (what was read, on what each kind of
  place rests, what was not read one by one, the two cautions); in the item's "Left" list, "the `?M` of `tl1`,
  `tl4`, `tl5` and `tl5`'s W" is now `tl1`'s one `?M` (AMB-069): `trace/tl4.txt` and `trace/tl5.txt` have no `?M`
  of their own (counted). Still open in R41, as the handoff lists: `tla`'s thin metal E, `tl2`'s thin metal, the
  latch thin metals of `lc2` and `bc2`, `lc3`'s x 5626, `sel`'s x 14347, `bc2_e15343`'s x 9552, `cdp1`'s slice-0
  data line. No Re-read item added: the run found no method of an earlier block to mislead.
- **Guide, trap 27** (the handoff's "proposed addition ... if `eof` runs 82-83's handoffs have not already brought
  it": they had brought the method, as the trap's last paragraph (a)-(d); what was new is added as (e), quoted
  below). Nothing else of the trap is changed; the rule for a first tracing (`?M`) stands.
- **Ambiguities**: none proposed, none entered. The register has no entry on `tl5`'s W (searched). Local to
  `tl5`'s notes: its Ambiguities 17-19 of run 6.
- **Other blocks' notes, other blocks' trace files, floor plan, ports**: nothing proposed, nothing changed
  (`floorplan.d/tl5.txt` as it was; `tools/ports.py --prefix tl5`: 92 meetings, 2 ports without a partner, as the
  handoff says; `tools/openports.py --prefix tl5`: one open end, `rst_a` at (4967,2940), drawn elsewhere by other
  packages).

**Trap 27's added paragraph (e), as it now stands in `notes/tracing-guide.md`:**

> (e) **A fourth metal read the same way, and two cautions from its review** (`tl5` run 6, 2026-11-30; review
> round 6, no findings; R41). `tl5`'s thin metal W (`tl5_w4937`, x 5031-5045; never drawn `?M`) was read across
> the 22 places where neither metal shot shows its body for 12 px or more, and stays plain metal:
> `tools/tl5_r6_w.py` is the loop over the stretches (the metal shots, `--layers acid1b`, `--shifts`). At
> sixteen the clean shot lacks at least one of the two lines, so that line in the metal shots is the metal's
> own; the six over the three latch-top boxes are the case of (b) (the box is as wide as the metal) and rest
> on the clean shot's protected colour against three copies with no metal, the margin lines of chip 1's
> fringed shot and the brightness of the box's centre in both metal shots. Again evidence about those 22, not
> about other metals. The cautions: **an uncovered copy of the box is a control for each chip separately**: on
> `tl4`'s copy of `tl1_ua`'s upper tie box with no metal over it, chip 2 has both lines on 0 of 36 rows at any
> shift within 6 px, but chip 1's metal shot gives a pair of lines of its own (21 of 36 rows at +8 px), so
> there chip 1 rests on the clean shot and the metal shots' reading is chip 2's alone; and **a blemish on one
> chip can remove the metal's body** (38 px at (5038,3603), chip 2 only): the other chip's metal shot is the
> second look before such a stretch is called dark.

**The `tl1`-`tl6` row before it was cut, and where its text is.** The row had a summary of each strip, edited in
place since 2026-11-18, and twelve paragraphs appended at the handoffs. The appended paragraphs are in the journal
entries of the passes that wrote them, and their detail in the strips' notes: "Queue reordered" (2026-11-24 16:28
UTC: the move to the front); the handoff entries of 2026-11-19 to 2026-11-21 (`tlb` run 1, `eof` runs 10-14, `busl`
runs 7, 11, 13, 15, 16; `tl4` runs 11-12); 2026-11-29 20:31 (`bd1` run 5: R59), 20:50 (`tla` runs 2-14), 21:14
(`tl1` runs 6-10, `tl2` run 6, `tl3` runs 13-22), 21:32 (`tl5` runs 3-5, `tl4` runs 13-19, `tl6` run 2);
2026-11-30 12:25 (`eof` runs 75-80) and 16:50 (`eof` runs 81-83). Checked before cutting: every signal name,
coordinate and commit of the old row was searched for in the journal and in `notes/blocks/tl1.md` to `tl6.md`,
`tla.md`, `tlb.md`; what was found in neither in those words is quoted here from the old row:

> **`tl1`** (2100-2817; and the MA force line, 2260-2720 x 6350-18735) **done 2026-11-29** (dp111 runs 1-4, Tom
> Seddon runs 5-10, released; 39 transistors): the west column y 3732-6175 (three latches, the wide NOR of
> `rcs_e4`, a NOR and an inverter copy), west tracks, north wiring, and `tl1_w5936` (the third latch's buffered
> output) up the west margin and out north at (2380,2498) (its pads and poly west of x 2100 lie in `padring`'s
> region and are `tl1`'s); left: the four polys north of y 2500 (`tlb`'s band, below); nothing else these photos
> settle [...] The claim's region stayed "2280-2760 x 6350-8300" outside the strip (`tools/claim.py take` cannot
> widen a held claim); runs 7-8 drew x 2260-2720, y 8250-18735, inside `larr`'s region.
>
> **`tl2`** (2817-3533) **done 2026-11-29** as far as the strip goes (Matt Godbolt run 1, Tom Seddon runs 2-6,
> released; 13 transistors; no `?` item left in `trace/tl2.txt`) [...] Left: nothing these photos settle (run 6,
> below); every wire that leaves the strip is met by another package's port but the VSS plane's edge on north.
> [...] Not done by the run (group 3's items, still for whoever opens the files): `trace/tl2.txt` `P
> 2938,4107:2990,4130` about 5 px north of its band; `ports.d/tl2.txt` `c4l3_co` direction `?` -> in, and no
> partner lines for the four rows at x 3395-3400.
>
> **`tl3`** (3533-4250) **done** (Matt Godbolt runs 1-5 and 12, Tom Seddon runs 6-11 and 13-22, released
> 2026-11-29; 74 transistors [...]): west column y 3212-5258 (latches A and B, NORs 1-4, a pair, an inverter;
> AMB-030); east column complete as gates [...] latch C (a mirrored copy written out: R34) [...] the foot y
> 5345-5660 (latch C's clear `rcs_x1`, data from latch B, enable `rst_ck`: B and C master and slave on `rst_ck`)
> [...] Left (after run 22): only the two thin metals' twelve `?M` (AMB-032, AMB-033) and a dim spot on the east
> rail at (4018,3305) that joins nothing (its Ambiguity 17); R40 done by `tla`. [...] Comments still naming
> `tla`'s old rectangles (group 3's item) are not edited.
>
> **`tl4`** (4250-4967) **done** (Matt Godbolt runs 1-12, Tom Seddon runs 13-19, released 2026-11-29; 47
> transistors: two latches, a set/reset pair, three NORs, three inverters, and all the strip's wiring and rails
> [...]); no uncertain item left in `trace/tl4.txt` ([...] AMB-034's marks (2) and (3) are undrawn and were not
> looked at again). Open ends, all outside the strip (`ports.d/tl4.txt`): [...] bus lines 1 (`sl_eq_r5_n`), 4 and
> 5 west into `tl3`; `tl4_w4068`'s poly north of y 2500; `tl3_w3982` and `rst_c` west and south.
>
> **`tl5`** (4967-5683) done (dp111 runs 1-2; Matt Godbolt runs 3-5, 2026-11-29, **claim kept**; 42 transistors:
> three latches, a NOR, six inverters, joins to `tl4` [...]); every load tie read at its own place and firm (runs
> 3-5, below), so `trace/tl5.txt` has no uncertain item of its own (the cell `tl5_inv` keeps two for `bc3`'s and
> `lc2`'s copies); left: thin metal W over the tie boxes (R41: fourteen stretches of 14 px and more listed by run
> 5, to be drawn `?M`), R39, R42, R43, R46 for the strip, rail RC's supply (the band, below); from `tl4`: RC's
> turned rail's top edge is y 5891, not 5882, and the row y 2930-2950 is under the wide metal foot from x 4732
> east (geometry, comments).
>
> **`tl6`** (5683-6400) **done** (dp111 run 1; Tom Seddon run 2, a re-read, released 2026-11-29; wiring: eleven
> joins between `tl5`, `tcw`, `tc1`, `tc2`, `fld`, `r9m`, `ras`; no uncertain item); left: only what leaves the
> strip (south of y 6350 in `lc1`'s band: `ral_stb` x 5755, `tl4_w4068` x 5799, the ground leg x 5882-5934; the
> pad (6413,2617): `tcw` (continue)); U8's poly east under the band y 2475-2500 is drawn (`tlb` run 1). Not in any
> part: **the wide metal band y 2180-2500 north of the strips**: package `tlb` (queue)

Of these, the thin metals' twelve `?M` of `tl3` and W's stretches of `tl5` are overtaken (`eof` runs 82-83; this
run), and `tl6`'s three south ends are drawn to their drivers (`eof` runs 75-79). Not in the new row, and still
tasks for whoever next opens those files (they are in the strips' notes too): the `tl2` items and the `tl3`
comments quoted above; AMB-034's two undrawn marks (`tl4`); the four polys north of y 2500 (`tlb`'s row); the pad
(6413,2617) (`tcw`'s row).

**For `tl5`'s owner** (his files are not edited; nothing here changes a connection):

- `notes/blocks/tl5.md`, "Run 6", says trap 27 "does not have yet" the method of `eof` runs 82-83: it has, since
  16:50 UTC today ((a)-(d)), and (e) is this run's.
- Carried from the old row: where `notes/blocks/tl5.md` calls the sources of latch a's enable and of `tl4_w4068`
  open, they are `clk_lc` = NOT `ck_out` (firm) and `tl4_w4068` = NOT `lc2_w8822` (marked: five `?M`, AMB-072), by
  `eof` runs 75-79; and from `tl4`: RC's turned rail's top edge is y 5891, not 5882, and the row y 2930-2950 is
  under the wide metal foot from x 4732 east (geometry, comments).
- Today's rules (the entry before this one) ask for one Status and one Not done per block, rewritten at each run:
  `notes/blocks/tl5.md` has five dated Status paragraphs. For his next run, not done here.
- His branch predates today's two later refreshes and the workflow commit: the catch-up `tools/rename.py` command
  is in the Refresh entry that follows this one.

**Not applied**, with the reason:

- The handoff's status line is not appended to the row but replaces the status, shortened (the new rule); its full
  text is in the handoff's commit (f95cb823) and in the summary above.
- `notes/operation.md`: the run's own sentence (W read across the 22 places) came in with its merge; the header and
  counts are the refresh's, which follows.
- No cost report in this step (the refresh's step 4 decides it), and `notes/progress.tsv` is written once, at the
  end of the pass, after the refresh.

`out/` rebuilt: 2,468 nets, 4,970 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,070 floor-plan blocks (306 labels in place, 764 numbered; as before; the only change in `out/` is the line
numbers of `trace/tl5.txt` after its new comment). Coverage, before and after the row was cut: 74.0% traced; in
some package region 99.9%; neither 0.0%; untraced and in no Queue row 0.4%. `tools/signals.py --docs`: no former
names in the documents. Commits: 426bfc32 (master list, guide) and this one (`out/`, the journal, the handoff file
removed).

## 2026-11-30 18:44 UTC  Refresh

The twentieth refresh (coordinator, on Fable 5.2; coordination, no tracing), after the handoff of `tl5` run 6
(b1f8bab0; the last refresh was 2026-11-30 17:22 UTC). Active claims: `eof` (waitingforvsync; no tracer running,
working tree not touched) and `tl5` (mattgodbolt, continuing). No handoff waits. Nothing was pushed by anyone else
while it ran: every push was a fast-forward.

**Renames: none.** What was merged since the last refresh is `tl5` run 6, which changed one comment in
`trace/tl5.txt`: `tools/names.py candidates` lists what it listed at the nineteenth refresh (section 1: only the
template pin names and the kept aliases `ar#_q`, `d#_in`, `hc#_tab`, `rc#_tab`, `cdp4_n_s#`; section 2: 27 nets
joined only through uncertain items), no `@alias` line is new, and what the run makes sure of, `tl5_w4937` = NOT
`tl4_w4068` (firm), is the inverse of a placeholder (`tl4_w4068` = NOT `lc2_w8822`, marked: AMB-072), so neither
gets a functional name. `tools/names.py compare` against the snapshot taken at the start: 0 nets renamed, only
names changed. The master list's `rename` row has a line for this refresh. **Left unrenamed on purpose**: all that
the nineteenth refresh left, for the reasons given there (its entry above), the owner's question on `lc1_w7990` and
`tl3_w3373` among them.

**Catch-up for branches in flight.** This refresh adds no command. For a branch that predates today's refreshes,
after merging main, the three of today in order (pairs: old -> new; `tools/rename.py` can be run again where a pair
is already applied):

- the seventeenth (00:02 UTC): `tools/rename.py ck_a_u ck_g6` (-> the L3 label);
- the eighteenth (12:58 UTC): `tools/rename.py tl5_w2722 rc_l3 bc2_w14912 rc_l3 lc2_w8341 lc1_w7733 lc2_w8646 clk_lc lc2_w8169 clk_lc tl5_w3505 clk_lc lc3_m5756 clk_w busl_x6820 clk_w` (-> the four nets);
- the nineteenth (17:22 UTC): `tools/rename.py cnt_gab rst_cnt lc2_w8127 rst_cnt tl1_w3594 rst_ck tl1_w4937 tl3_e3550 tl3_tm3955 tl3_e3550 tl3_tm3955_u tl3_e3550 rcs_thin_w sl_l3 rcs_u3288_n sl_l3 rcs_iso2958 rcs_b1` (-> the five nets);

or all at once: `tools/rename.py ck_a_u ck_g6 tl5_w2722 rc_l3 bc2_w14912 rc_l3 lc2_w8341 lc1_w7733 lc2_w8646 clk_lc lc2_w8169 clk_lc tl5_w3505 clk_lc lc3_m5756 clk_w busl_x6820 clk_w cnt_gab rst_cnt lc2_w8127 rst_cnt tl1_w3594 rst_ck tl1_w4937 tl3_e3550 tl3_tm3955 tl3_e3550 tl3_tm3955_u tl3_e3550 rcs_thin_w sl_l3 rcs_u3288_n sl_l3 rcs_iso2958 rcs_b1` (old -> new, the ten nets);
then check that no `@alias` line aliases a name to itself, and take this journal's, the master list's and the
glossary's rename records from main as they stand. **For `tl5`**: its merge 44ca5f9 has the nineteenth refresh's
last commit (a91c5933) as a parent, so a working tree at that merge already has all three and needs only `git
merge origin/main` (the workflow commit 4d5e31c1 and this pass; today's new rules are in `notes/workflow.md` and
the journal entry of 18:12 UTC); the branch as pushed (`origin/tl5`, e78fe7cb) does not have the nineteenth's
three batches, and a working tree started from it needs the nineteenth's command after merging main. A merge can
conflict in `notes/operation.md` (the row on `tl5`'s gate column, reworded below) and `notes/work-packages.md`:
take main's line.

`notes/operation.md`: header (2026-11-30; 2,468 nets, 4,970 transistors; twentieth refresh); **1,058 of 1,497
equations firm**, as at the last refresh; `tools/unsure.py --equations` before and after is the same file, so no
equation changed status. Changed, both in the row on `tl5`'s gate column: (1) the sentence on thin metal W that
came in with the run's merge is reworded (it had an unmatched bracket) and says what the extraction and the notes
support: one metal from its pad (5038,2685) to its pad (5038,5237) with no contact on the way, read across the 22
places and left plain metal, so the net has no uncertain item and `rcs_bc3460`'s input stays firm; at the three
latch-top boxes no edge line is certainly the metal's own, and the reading rests on chip 1's clean shot, the fringed
shot's margin lines and brightness; (2) the row's last clause, "one more join to the right cluster is probable and
not drawn (`tl5_w3245` to the wire `tl4` called w4718 ...)", was stale: the join is drawn by `tl4` and is the set
input of its pair, `tl4_w4686` = NOT((`ck_out` AND `tl5_w3245`) OR `tl4_w4850`), firm (the page's own row on the
top of `tl4`'s strip already said so). Nothing about behaviour was added. Closing ranges unchanged: AMB-001 to
AMB-073, R1-R67.

`out/` rebuilt: 2,468 nets, 4,970 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,070 floor-plan blocks (306 labels in place, 764 numbered): no file of `out/` differs from the rebuild of the
handoff pass. A crop of the top-left strips (`cache/scratch/refresh/fpC_tl.png`) shows no overlapping labels or
misplaced blocks. Coverage: 74.0% traced; in some package region 99.9%; untraced and in no Queue row 0.4%.
`tools/signals.py`: 2,129 named nets, 0 not in the glossary, 0 open joins; `tools/signals.py --docs`: no former
names in the documents (the full run after the handoff's journal entry; the lines added after it were checked
against the same patterns). **A cost report was regenerated** (`python3 tools/costs.py`, the skill's step 4): only
the coordination figures changed (91 responses more, all on Fable 5.2).

**Progress line** (`tools/progress.py --append`, `notes/progress.tsv`), the previous line and this pass's:

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-11-30 17:30  a91c5933  4970         2468  0       0         1058  1497       1137       146        82        60            67       34          40     0         8058
2026-11-30 18:43  58fc455b  4970         2468  0       0         1058  1497       1137       146        82        60            67       34          40     0         8086
```

Nothing but the cost moved: the pass took in a re-read that left a firm equation firm, which none of these numbers
counts (R41 is done in part, and a row done in part counts as open). The first Queue row cut to today's rule is
`tl1`-`tl6` (18,965 -> 716 characters; the entry above). **Not cut, and over the rule** (for the owner: the
instruction for this pass was to cut only that row): the `rename` row of the wave table, which this refresh touched
(21,845 -> 22,371 characters; it is not a Queue row, and its records are in the Refresh entries of this journal),
and the Queue rows `eof` (about 53,000), `busl` (25,000), `bc2`-`bc4` (17,600), `lc1`-`lc3` (11,300), `larr`
(7,000), `mra` (6,100). What the new rules left open in practice: a row for six packages does not fit 600
characters with a handoff's whole status line in it (the line alone was 480), so the line was shortened; and
checking that a long row's text is "in the journal or the notes" before cutting is a search, not a proof (what was
not found in those words is quoted in the entry above).

Commits: 8f39e617 (the rename row), a31672b8 (`operation.md`), 58fc455b (cost report; `out/` unchanged), and this
entry with `notes/progress.tsv`.

## 2026-11-30 21:22 UTC  Workflow: the length rule covers every row of the master list

The first pass under today's length rule (the entries above) showed two gaps in its wording, and the owner asked
for both to be closed.

- **The rule named only Queue rows.** The `rename` row of the wave table was appended to as before (21,845 ->
  22,371 characters). The rule now covers every table row of `notes/work-packages.md`: the waves, the contributor
  packages, the `rename` row and the Re-read list. The `rename` row holds what the last refresh renamed, what is
  left and why; the earlier refreshes are this journal's rename records. A Re-read row holds the task, its region
  and its reason, and when done `**done DATE**`, by which run, and what it found in a line.
- **A row for several packages did not fit.** The `tl1`-`tl6` row could not take a handoff's whole status line
  (480 characters) within 600. Such a row may take about 150 characters for each package where that comes to more
  than 600, and a package's status line for it is that long.

Changed: `CLAUDE.md` ("Progress and length"), `notes/workflow.md` ("The master list"), `/trace6845` step 8 (the
status line of a package that shares its row), `/refresh6845` step 2 (the `rename` row is rewritten, not appended
to). No trace file, tool or `out/` file changed.

**Not done:** no row was cut in this change. As of this entry `notes/work-packages.md` has 100 table rows over 600
characters (Queue 32, the longest 53,209; Re-read list 48, the longest 6,894; Wave 1 18, the longest the `rename`
row at 22,371; contributor packages 2). They are cut when next touched, as the rule says.

## 2026-11-30 22:25 UTC  `out/hd6845s.svg`: one shape per signal per layer

The owner saw wires in the SVG made of several overlapping shapes (the verticals over `cdp3_hw_c6`, the group
left of `lc3_w9947`, a cut along the y of t1174) and asked whether that affects the signals and whether they
can be merged.

- **The extraction was never affected.** `tools/netlist.py` unions all pieces of a layer before it forms nets,
  so pieces that overlap or share an edge are one shape whichever file drew them. The cuts are package seams:
  at y 10400 `lc3`'s and `regs`'s verticals meet `busl`'s, at y 14992 `busl`'s meet `bl0`'s. Every
  pair of pieces ending at the three places is one net (29 metal nets at y 14992, 15 at y 10400). On the whole
  die 6,174 metal pieces make 2,509 shapes, 16,891 poly pieces 5,077, 13,114 diffusion pieces 5,438 (diffusion
  after the channels are cut out), and no two shapes of different nets touch.
- **The picture drew the pieces, not the nets.** `tools/build.py` wrote one path per trace item at 40%
  opacity, so an overlap showed as a darker patch and an outline across the wire. It now writes diffusion, poly
  and metal as the extraction has them: one path per net per layer (`data-net` and the tooltip give the name,
  the number of pieces and the files that drew them), one path per transistor channel in the diffusion layer
  (`data-transistor`, tooltip with gate and terminals), and the uncertain pieces as yellow outlines on top.
  Contacts and buried contacts are unchanged.
- **Checked** by reading the new SVG back: metal 6,174 paths -> 1,386 (1,293 nets, 93 uncertain outlines), poly
  16,891 -> 2,231 (1,967 nets, 264 outlines), diffusion 13,114 -> 7,628 (2,204 nets, 4,970 channels, 454
  outlines); the drawn area differs from the trace's by about 1,000 px2 of 107 million on metal (coordinates
  are written to 0.1 px); no two paths overlap and no net is on two paths of a layer. The file went from 8.66
  to 8.16 MB. No other file of `out/` changed.

**Lost:** a piece's tooltip no longer gives its file and line, only the net's files. **Not done:** the converse
case, shapes of different nets drawn within 3 px of each other (24 pairs on metal, 48 on poly, nearly all a
supply rail beside a repeated cell's wire in `larr`, `cdp4`, `cdp2` and the R9 row), looks joined at
the SVG's stroke width and is not checked against the photos here.

## 2026-12-01 08:48 UTC  Workflow: `/trace6845` and `/refresh6845` can be invoked by agents

The owner asked for both commands to be runnable by agents. Until now both had `disable-model-invocation: true`:
only a typed `/name` ran them, the Skill tool could not load them (for a session or for an agent it starts), and
`/loop /trace6845` passed the words on as plain text. The loop of 2026-11-20 worked by telling each agent to follow
the file.

- **The flag is gone from both.** Their descriptions are now in every session's and agent's skill listing, so each
  says when it may be invoked: when the user asks or the session that started the agent says so, never on the
  model's own judgement; `/trace6845` never by a reviewer, `/refresh6845` never in a tracing run or a
  collaborator's checkout.
- **The model.** By Claude Code's documentation (read 2026-12-01) a skill's `model:` line applies only when a
  person types the command; when a model or an agent invokes the skill, the session keeps its model. In this
  checkout that default is the coordination model, not Fable 5.2. So `/trace6845` step 0 now begins with the
  model: on any other model the run changes nothing and stops (an agent reports that it must be started with
  `model: "fable"`), and the line is read again when a reviewer's report arrives (the lapse of 2026-11-25, `eof`
  run 72). The `model:` line stays for the typed command.
- **The reviewer.** A subagent may start subagents, three layers below the main conversation by default, so a
  tracer agent starts its own reviewer as a session does. Step 0 stops a run that has no Agent tool before it
  claims anything: it does not review itself and does not merge unreviewed.
- **"Who runs this"**, a new section in each file: for an agent "the user" is whoever started it, it cannot ask,
  "stop and report" ends its run with the report as its final message, and one invocation is one run of one
  package (one refresh). And how to start one: a fresh agent for each run, `model: "fable"` for tracing, no
  `isolation: "worktree"` (the tracing run makes its own working tree; the refresh works on main), one run at a
  time in a checkout, nothing committed in the checkout while a refresh agent runs.
- **`/refresh6845` stays the coordinator's.** Its step 0 stops, with nothing changed, unless `gh api user -q
  .login` is the owner of `origin`, the directory is the main checkout, and no tracked file is modified (step 2
  undoes a failed batch with `git checkout -- .`).

Checked: after the change both skills appear in this session's skill listing, and a fresh agent started for the
purpose reported a Skill tool and both skills in its listing (it invoked neither). Not run: neither command was
invoked by an agent end to end in this change.

Changed: `.claude/skills/trace6845/SKILL.md`, `.claude/skills/refresh6845/SKILL.md`, `CLAUDE.md` (the Fable rule,
the coordinator's section), `notes/workflow.md` (its opening). No trace file, tool or `out/` file changed.

## 2026-12-01 10:08 UTC  Handoff: `eof` run 84, the first run of `/trace6845` invoked by an agent

The owner asked for a Fable agent to run `/trace6845`. The coordinating session started one fresh agent
(general-purpose, `model: "fable"`, no worktree isolation, no package named) with a prompt that said only to invoke
the skill. It invoked it through the Skill tool, found this checkout's held claim on `eof` and continued it (claim
extended 09:18 UTC, merged 65b9a6ae, handoff 10:00 UTC, claim released, worktree removed): 104 tool calls, about 44
minutes. So the change of this morning works end to end: step 0's model check passed, the agent started its own
reviewer one layer down, and the gate printed PASS with only `claude-fable-5-2` seen for the package.

One handoff file. Full extraction after it 2,468 nets, 4,970 transistors, 0 errors, 0 warnings (unchanged); 1,059
of 1,497 equations firm (from 1,058); 1,126 uncertain items (from 1,137); 106 nets joined only through uncertain
items. Spot checks of the overlays at two of the eleven stretches, (5974, 8097-8136) and (10484, 16975-17017)
(`cache/scratch/refresh/h84_a.png`, `h84_b.png`, metal and clean shot at 5x): the drawn metal lies on the thin
metal's line on both sides of the box and no pad shows; that is a look at the drawing, not a second review.

What it establishes (from the tracer's notes; marks as there). A re-read, no shape moved: eleven `?M` stretches of
three thin metals are drawn `M` (seven in `trace/eof.txt`, four in `trace/lc2.txt`, commits 2a0e99ee and 818abf5f).

- **`tl4_w4068`'s wire** (x 5967-5981, five box crossings; piece `m5974`): one metal, no contact, no pad.
  `tl4_w4068` = NOT `lc2_w8822` still DEPENDS, now only on the `?` tie of its driver's load (`lc2`'s copy of
  `tl5_inv`, AMB-026, in `tl5`'s claim).
- **Latch B's data line** (x 10477-10491 over five boxes, x 5618-5634 over `lc2`'s inverter output box; pieces
  `m10484`, `m5626`): **`lc2_w8532` = NOT `eof_w16213` is firm.**
- Weakest: the two boxes as wide as the metal, under x 5626 and gate E1's tie box under x 5974 (the block's
  Ambiguities 279, 276).
- Review round 100 (one full review of the batch): no findings that change a connection; one remark, confirmed,
  which is now trap 27 (f).

Applied from the handoff:

- **Master list.** `eof`'s Queue row carries the handoff's status line. R41: the eleven stretches done 2026-12-01;
  left under it `tla`'s E, `lc2`'s four on x 5756 and `?M 5037,8150 y8067`, `lc3`'s two boxes under x 5626,
  `tl1`'s one, `tl2`'s, `bc2`'s x 9552, `sel`'s x 14347, `cdp1`'s lines, `mra`'s L1-L3.
- **Both rows were cut to the length rule of 2026-11-30**, being touched: `eof`'s from 53,209 characters to 706,
  R41 from 6,894 to 1,203 (its five columns; the status alone is about 620). What went was the run-by-run record
  (`eof` runs 1-83; R41's additions of 2026-11-27 to 2026-11-30), which the handoff entries of this journal and
  the block notes hold (`notes/blocks/eof.md`, "Run summaries, runs 1-83"; `notes/blocks/tl5.md`, "Run 6"; trap
  27). The rows as they were: `git show 8cbf9151:notes/work-packages.md`, lines 215 and 162. Checked before
  cutting: every open item of the old `eof` row's "Next" list is in the notes' Not done (`tools/brief.py eof`),
  and every item of R41's "Left of this item" is in the new row. Not compared line by line: the run summaries
  against the journal's entries.
- **Trap 27 (f)**, new: on a dark bar where a poly row's edge lies under the thin metal both metal shots can be
  black and `tools/eof_edgepair.py` on them does not discriminate; the margin lines of the two fringed stripped
  shots carry such rows, with a real break as the control. No Re-read item: the handoff proposes none, and the
  two places it names as never looked at (`lc2`'s firm metal x 5974 at y 8981-8995 and y 9010-9023; `lc3`'s two
  boxes under x 5626) are in R41's "Left" and in `eof`'s Not done.
- **AMB-060**: the six stretches drawn `M`; the adopted reading no longer rests on uncertain items. **AMB-072**:
  first part (x 5967-5981) re-read and drawn `M`; second part (x 5756, `clk_w`) open. No new entry.
- **`notes/blocks/lc2.md`**: a Corrections section (Ambiguity 6 and the x 5626 stretch are firm since run 84).
- Floor plan and ports: no change. `notes/operation.md`: the tracer's five passages are on main; not edited here.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary; only `out/hd6845s.svg` changed (eleven
uncertain outlines fewer). Coverage 74.0% traced, 99.9% in some package region, 0.4% untraced and in no Queue row
(unchanged). Progress line appended to `notes/progress.tsv`.

**Not done:** the next run of the loop was not started (the owner asked for one agent). `eof` is unclaimed; its
next item is `lc2`'s four `?M` on `clk_w` (x 5756).

## 2026-12-01 11:11 UTC  Handoff: `eof` run 85 (the second agent-invoked run)

The owner asked for another agent when the first was done. Started as the first was (one fresh general-purpose
agent, `model: "fable"`, the prompt only to invoke `/trace6845`): it took `eof`, the first Queue row and unclaimed
(claimed 10:08 UTC, merged d5ab46cd, handoff 11:06 UTC, claim released, worktree removed): 125 tool calls, about 50
minutes. Its first reviewer (round 101) ended on a server error (HTTP 529) without a report; it started a fresh one
with the same brief (round 102). Gate PASS, only `claude-fable-5-2` seen.

One handoff file. Full extraction after it 2,468 nets, 4,970 transistors, 0 errors, 0 warnings (unchanged); 1,059
of 1,497 equations firm (unchanged); 1,122 uncertain items (from 1,126); 105 nets joined only through uncertain
items (from 106). Spot check of one overlay, the thin metal x 5756 over `tl1_ua`'s tie box in latch B at
(5756, 8366-8392) (`cache/scratch/refresh/h85_a.png`, metal and clean shot at 5x): the drawn metal lies on the
line on both sides of the box; a look at the drawing, not a second review.

What it establishes (from the tracer's notes; marks as there). A re-read, no shape moved:

- **`clk_w`'s thin metal** (x 5749-5762, piece `m5756`): `lc2`'s four `?M` stretches (y 8114-8548, 8932-8984,
  9007-9110, 9140-9256) are drawn `M` (`trace/lc2.txt`, commit 1eb9f567). The metal is not 5 px off its line
  inside latch B: its edge lines stay at x 5745 and x 5768, and the bright part of its body shifts where it lies
  half over lengthwise edges. No contact, no pad. `clk_w` is one net without an uncertain item from the CLK
  buffer to the NOR that drives `ral_stb` (`tools/unsure.py --names clk_w`: none).
- **Re-read, no change** (pieces `m5974s`, `m5626s`): the metal x 5967-5981 over the inverter boxes of two
  `tl1_ua` copies, and latch B's data metal over `lc3`'s two inverter output boxes: one metal, no contact.
- **The user's item 1 of 2026-11-30 (the marked joins of the step logic) has no `?M` left.** Its equations still
  wait on the cells' load ties (AMB-026: `tl5_inv`, the `tl1_ua`/`tl1_ub` copies).
- Uncertain (the block's Ambiguities 280-283): at boxes as wide as the metal no line is certainly the metal's
  own, so a break inside a box's outline bar is not excluded; at the upper load's tie box chip 2's stripped shot
  is blue-green at the centre, read as a fringe; no uncovered copy of that box or of `lc3`'s boxes is known.
- Review round 102 (one full review of the batch): no findings that change a connection; two remarks on the
  evidence, confirmed and written into the notes; both `sameconn.py` proofs say connections identical.

Applied from the handoff:

- **Master list.** `eof`'s Queue row carries the new status line (it replaces run 84's). R41: `lc2`'s four on
  x 5756 done, `lc3`'s two boxes under x 5626 and the two inverter boxes under x 5974 re-read; left under it
  `tla`'s E, `lc2`'s `?M 5037,8150 y8067`, `tl1`'s one, `tl2`'s, `bc2`'s x 9552, `sel`'s x 14347, `cdp1`'s
  lines, `mra`'s L1-L3. R31: no change to the row (it has `lc3` done since 2026-11-19); the handoff's note on
  what this run's Fable re-read covered of `lc3` is in `notes/blocks/lc3.md`.
- **AMB-072**: second part annotated as the handoff proposes; the heading says both parts are re-read and the
  entry answered as far as these photos go. No new entry, no Re-read item, no trap.
- **`notes/blocks/lc2.md`, `notes/blocks/lc3.md`**: a Corrections section each.
- Floor plan and ports: no change. `notes/operation.md`: the tracer's passages are on main; not edited here.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary; only `out/hd6845s.svg` changed. Coverage
74.0% traced, 99.9% in some package region, 0.4% untraced and in no Queue row (unchanged). Progress line appended.

**Not done:** no third run was started. `eof` is unclaimed; its next items are the user's 2-4: `mra`'s counter
cell `?` items (its own prefix), the source of `wl_h1` (old name), `bd1`'s latch of the R0 match. `clk_w` beyond `lc2` (`lc3`'s
row 10, `busl`, `bl0`) was not re-read.

## 2026-12-01 16:06 UTC  Handoff: `mra` run 6, the counter cell's uncertain items (the third agent-invoked run)

The owner asked for `/trace6845` on a new agent. Started as the two before it (one fresh general-purpose agent,
`model: "fable"`, the prompt only to invoke the skill). **It did not take the first free Queue row**: `eof` was
first and unclaimed, but `eof`'s Not done named as its next item the counter cell's `?` items, which are `mra`'s
own prefix, and `mra` (continue) is the next open Queue row; it claimed `mra` (11700-13045 x 9880-10400) and said
so in its handoff. That is the command's step 2 read through the notes rather than to the letter; the choice is
the one the user's order of 2026-11-30 asks for. Claimed 15:10 UTC (`git log`, commit 3501874a), merged 9994af1d,
handoff 16:00 UTC, claim released, worktree removed: 102 tool calls, about 52 minutes. Gate PASS, only
`claude-fable-5-2` seen.

One handoff file. Full extraction after it 2,468 nets, 4,970 transistors, 0 errors, 0 warnings (unchanged);
**1,169 of 1,497 equations firm (from 1,059)**; 954 uncertain items (from 1,122); 77 nets joined only through
uncertain items (from 105). Spot checks of two overlays at the master row r5, the plate of `_ci_n`'s load
(11878-11940, 10207-10262) and `mgate`'s box (12755-12782, 10047-10068) (`cache/scratch/refresh/hm6_a.png`,
`hm6_b.png`, both stripped shots of chip 2 and the clean shot at 5x): the plate lies on the poly block and the box
on the box's outline; a look at the drawing, not a second review.

What it establishes (from the tracer's notes; marks as there). Five re-reads in the counter bit cell (19 copies in
`mra`, 9 in `ur`), no connection changed (both `sameconn.py` runs identical):

- Firm now, each a `?` item of runs 1-4: the tie of `_ci_n`'s load (the stem drawn `?P` is not there: the plate
  and the n2 trunk are one poly); load 3's tie (`_nx_g`); load 4's arm (`_nx_n`); `_m` onto the gate of `_m_n`'s
  pull-down (the box moved 3-8 px to its outline under the thin line x 12767-12782); the jog of the `_q_buf` strip.
- **So in all 28 copies `_ci_n`, `_co`, `_nx_n`, `_nx_g` = NOR(`_nx_n`, L3), `_m_n` and the bit lines are firm**
  (`sl2_nx_g` = NOR(`sl2_nx_n`, `sl_l3`), `sl2_co` = NOR(`sl2_ci_n`, `sl2_q_n`): FIRM). Still marked: `_q_n` = NOT
  `_q` and `_q_buf` (load 2's tie) and `_d` = NOT `_m_n` (its load's tie and two `?D`).
- Believed to the extent the notes say (F1-F3): poly is not seen through the 8-12 px band where it enters a tie
  box; drawn firm by the standard AMB-026's ties were read to.
- Review round 3 (one full review of the batch, 24 images): no findings that change a connection; three
  geometry or comment findings confirmed and fixed (na's west edge at x 12543; two comments).

Applied from the handoff:

- **Master list.** `mra`'s Queue row carries the handoff's status line, and was cut to the length rule, being
  touched (6,111 characters to 804; the row as it was: `git show 12cb6da3:notes/work-packages.md`, line 219; its
  run-by-run text is in `notes/blocks/mra.md` and in this journal's entries for `mra` run 5 and `bd1` run 5;
  its two remarks that are in no other list are kept in the row: runs 1-4 have had no independent review, and
  `rst_cnt`'s row ends 630 px from `busl`'s port). `eof`'s row: item 2 of the user's list done but for two ties,
  next item 3 (the source of `wl_h1`, old name). **R63 extended** to the thin line x 12767-12782 over `mgate`'s box in every
  row (region 12755-12790 x 7130-16940), and cut (1,459 characters to 1,373: five columns).
- **AMB-074**, new: load 2's tie in the cell, two readings, both with the gate on `_q_n` (the handoff offered the
  text "if the register wants an entry"; entered, because `_q_n` and `_q_buf` are marked by it in all 28 copies).
- **Trap 24**, one sentence: a median over rows flattens a narrow colour step (a 19-row median turned a greenish
  fall at a tie box's edge into red equal to green, corrected by the review); read single rows too. No Re-read
  item for it: the handoff names no earlier block whose reading rests on such a median, and none was looked for.
- **`notes/blocks/eof.md`** (Not done, item 2: done except the two ties; the next there is item 3) and
  **`notes/blocks/ur.md`** (a Corrections section: which of the cell's equations are firm now).
- Floor plan and ports: no change. `notes/operation.md`: the tracer's rows for the cell and the count of firm
  equations are on main; not edited here.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary (`out/hd6845s.svg`, `out/netlist.json`,
`out/report.txt` changed: geometry of the cell's five items). Coverage 74.0% traced, 99.9% in some package region,
0.4% untraced and in no Queue row (unchanged). Progress line appended.

**Not done:** no further run was started. `eof` and `mra` are both unclaimed. Next by the user's order: `mra`'s
load 2 tie (AMB-074) and `_d`'s load; then `eof`'s item 3, the source of `wl_h1` (old name).

## 2026-12-01 18:41 UTC  Handoff: `eof` run 86, `wl_h1` (old name) is R7's match (the fourth agent-invoked run)

The owner asked for `/trace6845` on a new agent. Started as the three before it (one fresh general-purpose agent,
`model: "fable"`, the prompt only to invoke the skill). It took `eof`, the first Queue row and unclaimed, at item
3 of the user's list of 2026-11-30 (claimed 17:53 UTC, merged c29f5429 at 18:32 UTC, handoff 18:35 UTC, claim
released, worktree removed; times from `git log`): 114 tool calls, about 43 minutes. Gate PASS, only
`claude-fable-5-2` seen.

One handoff file. Full extraction after it **2,467 nets (one fewer: the join)**, 4,970 transistors, 0 errors, 0
warnings; 1,169 of 1,497 equations firm (unchanged); 954 uncertain items (unchanged); 77 nets joined only through
uncertain items; 81 undriven nets (from 82). Spot checks of three overlays of the new poly (both stripped shots of
chip 2 and the clean shot at 5x; `cache/scratch/refresh/h86_a.png`, `h86_b.png`, `h86_c.png`): the corner
(11984,6824), where the column and the row lie on one poly that turns; the east end at x 13340-13350, where the row
runs on into `rdp1`'s; and the row at x 12600-12700, a band at y 6814-6834 between two dark lines. A look at the
drawing, not a second review.

What it establishes (from the tracer's notes; marks as there):

- **`wl_h1` (old name) is R7's match, `rc_eq_r7`** (traced, firm; piece `h1e`, two poly rectangles, no transistor, no
  uncertain item). The poly north of band H1's east pad runs up as a column x 11976-11992 to a corner
  (11984,6824), and from there one row y 6814-6834 runs 1,370 px east, lengthwise under the mid-right array's
  L-shaped VCC rail and across the wiring channel's six tracks (no contact, no branch, no crossing diffusion),
  onto `rdp1`'s row from the comparator's strip.
- The net's only loads are latch a's two gates in `tl5`: `tl5_w3364` = NOT `rc_eq_r7`, `tl5_w3550` =
  NOT((`clk_lc` AND `rc_eq_r7`) OR `tl5_w3680`), both FIRM. **Believed, not traced: this is where vertical sync
  starts.**
- Two re-reads, no shape moved: `rdp1`'s exit box of R7's comparator under the top end of `rc0`'s line (no
  contact); and, for item 4, the gate join of `bd1`'s pass transistor on the R0 match from T1's gate to
  `trunks`' contact (13715,16562) (piece `t1g`: as drawn).
- Uncertain (the block's Ambiguities 284-286; none changes a connection): the 6-8 px strip between the row and
  the large diffusion on `wl_h0`, read as field; "no contact" at `rdp1`'s exit box rests on comparison with R6's
  box and the absence of a hole; `trunks`' route of `ck_out` west of (13715,16562) not re-read.
- Review round 103 (one full review of the batch, 26 images): no findings that change a connection; one geometry
  finding, in `rdp1`'s own shape (below).

Applied from the handoff:

- **Master list.** `eof`'s row carries the handoff's status line. `rdp1` (continue): `rc_eq_r7` done; R5's and
  R3's matches remain; and the geometry finding entered there as a task (R7's comparator strip `D
  13378,6896:16144,6918` steps at the exit's neck where it is drawn straight; the row `P 13340,6812:13556,6828` is
  6 px narrow on its south side; R6's strip not looked at). **Not applied to `trace/rdp1.txt`**: the handoff
  proposes it, no one holds `rdp1`, and a change to a trace file goes through a claim and `sameconn.py`, not
  through the bookkeeping of a handoff.
- **R4** (`trunks`): `ck_out`'s rail x 13715 from the contact (13715,16562) north to the pad (13713,15931) is read.
  The row was 4,636 characters; its status (4,330) is moved whole, one paragraph for each addition, into
  `notes/blocks/trunks.md`, "Re-read R4: state", with the new paragraph, and the row now gives what is read and
  what is left in short (1,102 characters with its five columns) and points there. Nothing was dropped.
- **Corrections sections** in `notes/blocks/rdp1.md`, `wl.md`, `tl5.md`, `busl.md`, `bw.md`: the source of `wl_h1` (old name) is
  no longer open; it is R7's match.
- Ambiguities: none for the register. Re-read items: none new.
- Floor plan: `floorplan.d/eof.txt`'s new route line replaces no coarse block; `floorplan.txt` unchanged. The
  rebuilt `out/floorplan.jpg` was not looked at for overlapping labels.
- `notes/operation.md`, `notes/signals.md`: the tracer's changes are on main; not edited here.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary. Coverage 74.0% traced, 99.9% in some package
region, 0.4% untraced and in no Queue row (unchanged). Progress line appended.

**Not done:**

- **The rename `wl_h1` -> `rc_eq_r7`** is the refresh's (`@alias rc_eq_r7 wl_h1` in `trace/eof.txt`; the
  extraction already prints `rc_eq_r7`; `busl`'s and `tl5`'s ports at (5453,6350) still meet under the old
  name). `tl5` is claimed and in flight: after the rename its branch runs `tools/rename.py wl_h1 rc_eq_r7` (old -> new).
- A refresh is due: four handoffs since the last (2026-11-30 18:44 UTC), 111 more firm equations, this rename.
  Not run here: the owner asked for tracing runs, not for a refresh.
- No further run was started. `eof` and `mra` are unclaimed. Next: `mra`'s load 2 tie (AMB-074) and `_d`'s
  load; in `eof`, the pair that `tl5_w3245` sets, on to VSYNC, and `wl_h0`'s source.

## 2026-12-01 21:56 UTC  Refresh

The twenty-first refresh (run by an agent the coordinating session started, on Fable 5.2; coordination, no tracing),
after the handoffs of `eof` runs 84, 85 and 86 and `mra` run 6 (23951168; the last refresh was 2026-11-30 18:44 UTC).
Active claim: `tl5` (mattgodbolt, continuing); the renames reach its files (catch-up below). No handoff waits. Nothing
was pushed by anyone else while it ran: every push was a fast-forward.

Renames, in three batches, each checked with `tools/names.py compare` against a snapshot taken before the first (3
nets renamed in all, only names changed; `tools/unsure.py --equations` before and after is the same file). Before each
batch, as a commit of its own, the sentences that named two names of one net were reworded so that none reads "A is
A" ("band H1's line", "the line `lc2` called w8450"). Old names are under the glossary's Former names, each with a line
saying what it was; a dated comment stands in `trace/eof.txt` and `trace/lc2.txt` where each alias line went.

- R7's match, one firm net from the comparator's strip to the data of `tl5`'s latch a (`eof` run 86; `names.py candidates`, section 1): `wl_h1` -> `rc_eq_r7`.
- The output of the inverter below latch C, one net with `tl4`'s latch enable by the thin metal x 5967-5981, whose five stretches over tie boxes are firm since `eof` run 84 (placeholder to placeholder, onto the alias line's first name): `lc2_w9124` -> `tl4_w4068`.
- Latch B's data line, one net without an uncertain item since `eof` runs 84-85, from the inverter NOT `rst_lat` in `bc2`'s rail column through `regs`, `bl0`, `busl`, `lc3` and `lc2` (onto the alias lines' first name): `lc2_w8450` -> `eof_w16213`, `lc3_m5626` -> `eof_w16213`.

**More than a rename in the third batch, and why.** Until `eof` run 79 the label that `lc2` gave latch B's data line
also stood for the ripple counter's clear (the two were one net by a contact that is not there), and texts written
before that run use it for both. A blind rename would have put `eof_w16213` into the clear's equations. So before the
rename each use was read (about 300) and put one of three ways: where the text means the clear, the clear's current
name `lc2_w8907` (the equations of the ripple counter's stages in the notes of `lc2`, `lc3`, `eof`, `busl`, `bc1`,
`bc2`, in the glossary, in `notes/operation.md` and in a comment of `trace/lc2.txt`; line 5 of the 13-line bus in the
rows of `bc1` and `busl`; **three port lines of `ports.d/lc2.txt`** at (5386,9233), (5240,8950), (4517,8330), which
are on the clear's net and have no partner either way; two lines of `floorplan.d/lc2.txt`, of which "inverter of latch
B's data" is now "inverter that clears the ripple counter"); where it states the old belief that the two are one, or
sets the two names against each other (AMB-060's history, R56, the block's Ambiguities 222 and 250), a description
("the line `lc2` called w8450"); everywhere else the rename. Four route lines of `floorplan.d/regs.txt` and one of
`floorplan.d/busl.txt` said "reset copy" and "counter clear" of the line and say "latch B's data line" now. No label,
shape or alias but the three merged ones changed: `names.py compare` proves it for the trace files.

Glossary: the row of `wl_h#` describes band H0 only, and band H1's route west is in the row of `rc_eq_r#`; the row
of `tl4_w#` says `tl4_w4068` is marked only by the `?` tie of its driver's load (it said five uncertain stretches);
the row of `lc2_w#` gives latch B's data as `eof_w16213`; the row of `lc3_m#` is removed (no net left under the
pattern); `eof_w#`'s row says the line has no uncertain item. The master list's `rename` row is rewritten to this
refresh (22,371 characters to 687), and two rows said band H1's source was open and to be followed (`wl`, `bw`
(continue)): they say it is found.

**Left unrenamed on purpose**, each for a reason:

- `tl5_w3680` and `tl5_w3550`, latch a's two sides (firm): by their equations the first is R7's match as latched
  while CLK is high and the second its inverse, so they could be `rc_eq_r7_q` and `rc_eq_r7_q_n`. No run proposed
  it, the latch's use is open, and `tl5` is claimed and in flight. **For the owner**, with the question the
  nineteenth refresh left on `lc1_w7990` and `tl3_w3373`: whether a firm latch output or inverse of a named signal
  gets a name of its own.
- `eof_w16213` itself (= NOT `rst_lat`, firm) and `tl4_w4068` (= NOT `lc2_w8822`, marked by one tie) stay
  placeholders by position: the nets are consolidated, not identified beyond their equations.
- `wl_h0`, `wl_h0_n`, `hsw_l3` (band H0's source is open); `rst_c` (driver open); `lc2_w8907` (marked by `lc2`'s
  `?P`/`?B`); the 27 nets joined only through uncertain items (`names.py candidates`, section 2, as at the last
  refresh); the template pin names and kept aliases (`ar#_q`, `d#_in`, `hc#_tab`, `rc#_tab`, `cdp4_n_s#`,
  `eof_mx*_s#`, `larr_h_s#`, `cdp4_a_s#`, `cdp1_fx_b`, `cdp1_fy_b`, `bc4_w17127`, `larr_cin_s10`): as before.

**Catch-up for branches in flight** (`tl5`; any other): after merging main, run (pairs: old -> new) `tools/rename.py wl_h1 rc_eq_r7 lc2_w9124 tl4_w4068 lc2_w8450 eof_w16213 lc3_m5626 eof_w16213` (-> the three nets),
then check that no `@alias` line aliases a name to itself, and take this journal's, the master list's and the
glossary's rename records from main as they stand. For `tl5` the first pair is the one that matters (its label
`N P 5300,3461`, its port (5453,6350), a floor-plan line and its notes); a merge can conflict in
`notes/blocks/tl5.md` (the Corrections section of 2026-12-01, reworded here) and in `notes/operation.md` (the row
"East of that cluster's VCC rail"): take main's line. A branch older than 2026-11-30 runs the commands of the entry
of 2026-11-30 18:44 UTC first.

`notes/operation.md`: header (2026-12-01; 2,467 nets, 4,970 transistors; twenty-first refresh); **1,169 of 1,497
equations firm** (1,058 at the last refresh). Against that refresh's equations (extracted again from e72ce0f5 in a
temporary worktree): 111 changed from marked to firm and none in what it says, 110 of them the counter cell's
(`_ci_n`, `_m_n`, `_nx_n`, `_nx_g` in the 28 copies, `mra` run 6) and one `lc2_w8532` = NOT `eof_w16213` (`eof` run
84); none is new, none stopped being firm. The rows on the counter cell, on `clk_w`, on `tl4_w4068`'s wire and on
R7's match were written on the branches in those runs; each equation they cite was checked here against
`tools/unsure.py --equations`, and they stand. Changed by the refresh: latch B's data line is firm for the whole line
(it said "marked still: `lc3`'s two box crossings", which run 85 re-read as drawn, and "marked for the whole line");
what is not re-read on it (the stretches through `regs`, `bl0`, `busl`: R56) is said as that, not as a mark; the row on
`tl5`'s gate column says latch a takes R7's match in one clause; the first master stage of the ripple counter has
the clear under its own name; "Not established at all" says how far VSYNC is traced (R7's match into latch a, and
`tl5_w3245` = NOR(`tl5_w3550`, `tl5_w4160`) setting the pair in `tl4`'s strip, all firm; the use believed, not
traced); load 2's tie cites AMB-074. Closing ranges: AMB-001 to AMB-074, R1-R67.

`out/` rebuilt: 2,467 nets, 4,970 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,071 floor-plan blocks (305 labels in place, 766 numbered); `out/floorplan.jpg`, `floorplan.svg`,
`floorplan_legend.txt` and `hd6845s.svg` changed (names and the reworded lines), `netlist.json` and `report.txt` did
not (the extraction already printed the first name of each alias line). Crops of the band above the mid-right
counters and of the left-centre strip around latch B (`cache/scratch/refresh/fpD_r7.png`, `fpD_lc2.png`) show no
overlapping labels or misplaced blocks. Coverage: 74.0% traced; in some package region 99.9%; untraced and in no
Queue row 0.4%. `tools/signals.py`: 2,128 named nets, 0 not in the glossary, 0 open joins; `tools/signals.py --docs`:
no former names in the documents. `tools/ports.py`: 728 meetings before and after; the lines marked "NAMES DIFFER"
are the same pairs under the new names, less one (`lc2`'s and `lc3`'s ports of the metal x 5626 have one name
now). The cost report was regenerated (coordination figures only, all
on Fable 5.2).

**Progress line** (`tools/progress.py --append`, `notes/progress.tsv`), the handoff pass's and this pass's:

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-12-01 18:41  7d650d51  4970         2467  0       0         1169  1497       954        146        81        60            67       34          40     0         8200
2026-12-01 21:55  a4632880  4970         2467  0       0         1169  1497       954        146        81        60            67       34          40     0         8213
```

Nothing but the cost moved: a refresh changes names and the page, which none of these numbers counts.

**Not done, for the owner:**

- **Rows over the length rule were touched and not cut.** The renames and the rewording changed words in about
  fourteen rows of the master list, most of them long (`wl`, `eof`, `lc1`-`lc3`, `bl0`, `busl`, `regs`, `bc2`-`bc4`,
  `bl1`/`bl2`, `bc1` (continue), `bw` (continue), R10, R53, R56, R65); only the `rename` row was cut. Cutting a row means checking
  that every open item in it is in the notes, which is a pass of its own.
- **Old run texts were not all read.** Where a text written before `eof` run 79 uses the data line's label for the
  clear without an equation or a row number beside it, it now reads `eof_w16213`; the Corrections sections of
  `lc2`, `lc3`, `busl`, `regs` and `bl0` say which is which. The journal's own lines before today were renamed by
  the tool as always, except the nine marked "old name".
- The geometry finding on `rdp1`'s strip and row (the handoff of `eof` run 86) is still a task in `rdp1`'s row.

Commits: 0bb44775, 82afa6c5 (band H1's line), 46d34049, 4a0ec5af (the inverter below latch C), d4f6b150, 974ba461
(latch B's data line), 165fc29b (the rename row), 9a4f666e (`operation.md`), a4632880 (`out/`, cost report), and
this entry with `notes/progress.tsv`.

## 2026-12-02 09:05 UTC  Handoff: `eof` run 87, the NOR on `tl4`'s pair drawn into the top-right row (the fifth agent-invoked run)

The owner asked for `/trace6845` on an agent ("get an agent to do /trace6845 please"). Started as the four before it
(one fresh general-purpose agent, `model: "fable"`, the prompt only to invoke the skill). It took `eof`, the first
Queue row and unclaimed, at its first open follow task, "from latch a on to VSYNC" (claimed 08:26 UTC, traced
22a0f9fa at 08:43, merged 4096edc0 at 08:56, handoff 09:00 UTC, claim released, worktree removed; times from
`git log`): 133 tool calls, about 36 minutes. Gate PASS, only `claude-fable-5-2` seen.

One handoff file. Full extraction after it **2,467 nets, 4,970 transistors, 0 errors, 0 warnings (unchanged: the
piece adds geometry to one net)**; 1,169 of 1,497 equations firm (unchanged); 954 uncertain items (unchanged); 77
nets joined only through uncertain items. Spot checks of three overlays of the new wire (chip 2's metal shot and the
clean shot; `cache/scratch/refresh/h87_a.png`, `h87_b.png`, `h87_d.png`): the first poly hop, pads (9052,2684) and
(9246,2684) with the poly row between them under the rail; the nested corners at x 11030-11250, where the drawn
line is the innermost but one and turns south on x 11111; and the east end, where the thin metal y 3827-3839 runs
on past x 12310 over a gate group that is not drawn. A look at the drawing, not a second review.

What it establishes (from the tracer's notes; marks as there):

- **What leaves `tl4`'s cross-coupled pair (the one that `tl5_w3245`, the edge of R7's match, sets) is the NOR
  `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`)** (firm, unchanged); the pair's own nodes have no undrawn load.
- Its wire is drawn from `tc1`'s open end (8350,2684) to x 12310 in the top-right logic's row (piece `w5068e`; no
  transistor, no uncertain item): the fourth of six bus metals over the top of the central datapath, three poly
  hops under rails, south on x 11111 over three other nets' poly rows without a tap, a poly row under the wide band
  x 11290-11608, and a thin metal along y 3833 over `tr1`'s inverters A, B, C without a contact.
- **Not read: its end.** The metal runs on about 160 px over an undrawn gate group of `tr1`'s row (x 12318-12500,
  y 3700-3900), dim for 80 px, no contact seen (the block's Ambiguity 287). So the net has no new load, and
  `vsync_drv_in` is reached from neither end. **Believed, from position only: this is the way to VSYNC.**
- Review round 104 (one full review, 22 images): no findings. Two remarks on the notes' evidence, corrected in the
  text only (a chip-2 blemish on the foot's arm; the metal test started beyond the ring at two pads).

Applied from the handoff:

- **Master list.** `eof`'s row carries the handoff's status line. `tr1`, `tr2`'s row says that `tl4_w5068` enters
  `tr1`'s row and that the gate group at its end is what is left there first; the row was 1,564 characters and is
  cut to 923 with this (what it no longer carries is below, whole).
- **Corrections sections** in `notes/blocks/tr1.md` (the thin metal y 3827-3839 is one metal, not "many pieces",
  and carries `tl4_w5068`) and `notes/blocks/tc1.md` (its port at (8350,2684) is met; the wire leads to loads in
  the east); `ports.d/tc1.txt`: that port's direction `?` -> `out`. `tools/ports.py`: 731 meetings, 582 ports
  without a partner.
- Ambiguities: none for the register (the block's 287, 288). Re-read items: none.
- **Floor plan.** `floorplan.d/eof.txt`'s three route lines replace no coarse block. The handoff remarked that the
  block "die marking" (west edge x 11150) covers the bus corners; a view at 0.34x
  (`cache/scratch/refresh/h87_mark.png`) shows the marking's first letter at about x 12180, the wide band and the
  small cell west of it. The block's west edge is moved to x 12080, the east edge of the block "small cell by die
  marking" (the handoff proposed x 11290). The strip x 11150-11600, y 2150-3000 has no coarse block now: it is the
  wide band and the bus corners, which `eof`'s route lines mark.
- `notes/operation.md`: the tracer's change (the VSYNC sentence under "Not established at all") is on main; not
  edited here.

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary. Coverage 74.0% traced, 99.9% in some package
region, 0.4% untraced and in no Queue row (unchanged). Progress line appended.

**Found by the coordinating session while answering the owner (2026-12-01, before this run), not corrected here;
entered in the master list's `rename` row as work for the next refresh:**

- `notes/operation.md` states `tl4_w4068`'s sense backwards in the rows on `lc_step` and on `tl4`'s latch: "low for
  the late step pulse and during reset, high otherwise". The printed equations, evaluated half clock by half clock
  (latches B, D, C with a one-character match; a fixpoint at each half clock, not a timing simulation), give the
  opposite: **high for the one clock of the late step pulse, low at rest and in reset** (at rest and in reset
  latch D's `lc1_w7040` is low, so `tl3_w3982` is low and latch C's `lc2_w8822` is high). Two statements drawn from
  it are inverted with it: `tl4`'s latch and `tl5`'s latch b are open **only during** the late step pulse (not
  "except during"), and `rcs_bc3460` = NOR(`clk_tl`, `rcs_e3`, `rcs_e4`, `tl5_w4937`) can be high **only during**
  it (not "only outside"). "The inverse of `lc_step`, half a clock late" is right as it stands. The same sentences
  may stand in `notes/blocks/eof.md` (run 77) and the glossary: to be read at the refresh.
- The same page's row on `tl4`'s latch lists "what `tl4_w4025` is" as open; the extraction has
  `tl4_w4025` = NOT `tl4_w5068` (firm, `tl4` run 13).

The `tr1`, `tr2` row's text before this entry, from "From `cdp4` runs 14-15" on (history, moved here):

> **From `cdp4` runs 14-15 (2026-11-21)**: gate inputs identified: `rst_lat` (gate C) is `rst_lat`, `cdp4_w10808` (inverter A) is `cdp4_w10808`; in the row y 3690-3800 undrawn gates at about x 13822 and x 14044 take `rst_lat`, at about x 13346 and x 13560 `cdp4_w10808` (ports in `ports.d/cdp4.txt`). North ends of four other polys (the reviewer, 2.3x only): `tr1_w11960` on a pad (11958,3460) on the track y 3460; `tr1_w12090` on a pad (12087,3548) on the track y 3550; `tr1_w12220` on a pad (12218,3418) on the track y 3418; `c4l_l3` runs on north past y 3330. **From `eof` run 69 (2026-11-24)**: `cdp4_w10808` = NOT `eof_w15955` (firm), so inverter A's output `tr1_w11960` = NOT `cdp4_w10808` = NOR(`ck_out`, `eof_w16432`) (marked through inverter A's own items). **From `bd1` runs 4-5 (2026-11-28)**: `eof_w16432` is the upper node of `bd1`'s latch on R0-half's match, so `cdp4_w10808` = NOT `eof_w15955` carries the latched R0-half match (inverted) into this row; and gate C's `rst_lat` is high in reset and except in the character of the latched R0 match (R59).

**Not done:**

- The correction of `notes/operation.md` above (the next refresh's; in the `rename` row).
- No further run was started. `eof` is unclaimed. Next in it: the gate group at the wire's end (x 12318-12500,
  y 3700-3900, with the thin metal over it), then `vsync_drv_in` south from the pre-driver (11455,2125).

## 2026-12-05 21:37 UTC  Handoffs: `eof` runs 88-107 (Tom Seddon's loop), the VSYNC path end to end

Twenty handoff files, all `eof`, written 02:59-20:26 UTC by Tom Seddon's loop (Claude Fable 5.2; claim kept, it
continues). Applied in one pass on the owner's word ("apply handoffs and /refresh6845").

Full extraction after them **2,494 nets, 5,047 transistors, 0 errors, 0 warnings** (run 87's pass: 2,467, 4,970);
983 uncertain items (954); 83 nets joined only through uncertain items (77); 1,174 of 1,521 equations firm (1,169 of
1,497; run 107's count). Spot checks (a look at the drawing, not a second review): `tr1`'s four latch cells at 1x
on chip 2's metal shot and the clean shot (`cache/scratch/refresh/h102_cells.png`), the sync pre-drivers' cell beside
the die marking (`h92_cell.png`) and run 107's latch in `bc2`'s centre block (`h107_latch.png`): the drawing lies on
the photo's features.

What the twenty runs establish (from the tracers' notes; marks as there; the summary in `notes/blocks/eof.md`, Status):

- **From R7's latched match to the VSYNC pre-driver, drawn end to end** (runs 88-92): `tl4_w5068` runs over
  `tr1`'s row to its one load, the inverter `eof_w14845` = NOT `tl4_w5068`; a three-way switch of wide transistors
  puts `eof_w14477` (select A `tc1_o4020` high), `eof_w14149` (select B `tc1_m7056` high) or NOT `tl4_w5068`
  (neither; gate `eof_w14604` = NOR of the selects) on the thin metal `eof_w14708`, which goes to the small cell
  beside the die marking: `vsync_drv_in` = NOT `eof_w14708`, and two inverters there make `hsync_drv_in` from
  `tc1_ns3` (run 93: `tc1_ns3` = NOT `tc2_sr_q`, so the HSYNC pin carries the HSYNC latch's node).
- **`tr1`'s row is four copies of one latch cell** (runs 94-102), two master-slave chains passing NOT `c4l_l3`:
  cells 1 and 3 on `cdp4_w10808`, cells 2 and 4 on `rst_lat`, all cleared by `rst_c`; N of cells 3 and 4 feeds the
  switch through two inverters. The cells' equations are marked by their load ties.
- **`rst_c` is also the HSYNC latch's clear (`tc2`'s row C) and the pass-gate line of the 4-bit counter `c4l`** (run 99), so that line has its driver.
- Run 103: 22 `?M` stretches over `tr1`'s row re-read and drawn plain (R41).
- Run 104: **`wl_h0` = NOT `tc2_sr_q`** (firm); `wl`'s column for band H0 was 12 px long over field and is cut
  (commit e66d5425, in `trace/wl.txt`; it joined the new inverter's input to its output).
- Run 105: **R6's match `rc_eq_r6` is the data of `bc2`'s latch copy b** (the wire `bc2` called w15388). Run 106: that latch's
  enable the wire `bc2` called w15432 is `eof_w16040` = NOT `ck_out` (the "small device on `ck_out`" of `trunks`). Run 107: the
  third latch on that enable, under `bc2`'s VSS rail x 9806-9862 (data `bc2_e15864`, nodes `eof_w16477`,
  `eof_w16303`, clear `lc2_w8907`, whose driver is not found).

Applied from the handoffs:

- **Master list.** `eof`'s row carries run 107's status line. `tr1`, `tr2`'s row rewritten (what `eof` drew in it;
  927 -> 717 characters). `teststr`: the small cell (11600-12080 x 2150-2800) taken out, it is the sync
  pre-drivers' cell drawn by `eof` run 92. `bc2`, `bc3`, `bc4`: run 107's latch and what is left in the centre block;
  the row was 17,603 characters and is cut to 846 (its text below, whole). `wl`: band H0's driver (1,521 ->
  594). **Re-read list**: R41 gets run 103's 22 stretches as done and, as left, `ral`'s `rst_cnt` over the box
  (11372-11407, 6938-6968) (run 104's proposal); **R68 is new**: `cdp2`'s tracks where they cross channel 2's rows,
  first slice s3's track b (run 99's proposal; found by review round 119). Run 106's note for R4 (the contact
  (10358,18470) seen at 2.4x only) is in `trunks.md`'s corrections, R4's row is not changed.
- **Tracing guide**, the lessons the handoffs proposed: trap 2 (a dark bar under a thin metal is a margin bar only
  if it runs on past what it crosses; run 95), trap 11 (a track drawn through a channel at its place in other
  slices; run 99, R68), trap 27 (g) (a thin metal on a diffusion as wide as itself, small tie boxes, copies that
  differ in `acid`, the hole test's control; run 103), trap 30 (a thin metal "ending on a wide piece with no ring"
  after 80 px of dark; run 88), trap 32 (a poly "seen and not drawn" beside a drawn box; run 95).
- **Corrections sections** (2026-12-05) in the notes of `tr1`, `tc1`, `cdp4`, `pads`, `tc2`, `cdp2`, `tl3`, `tl4`,
  `tl5`, `tcw`, `ur`, `lc1`, `wl`, `bd1`, `bc2`, `regs`, `trunks`. Ports: `tc1_ns3` and `c4l_l3` at x 8350 and
  `bd1`'s `rc_eq_r6` `?` -> `out`; the notes of `tc1`'s, `cdp4`'s, `tc2`'s, `bc2`'s and `tr1`'s met ports say where
  they lead. Glossary: rows `tc1_o#`, `tc1_ns#` say where the bus lines end. `tools/ports.py`: 771 meetings, 570
  ports without a partner (731, 582 at run 87's pass).
- Ambiguities: none for the register (each run's are in `eof`'s notes, 289-337; the register has no entry for
  `tr1`'s ties that run 89's tie would join).
- **Floor plan**: the coarse block "small cell by die marking" removed (`eof`'s fragment draws the cell); the die
  marking's north edge moved to y 2170 (`hsync_drv_in` crosses at y 2122-2158).
- Renames the handoffs proposed are the refresh's (it follows this entry).

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary. Coverage 74.8% traced (74.0), 99.9% in some
package region, 0.4% untraced and in no Queue row (unchanged). Progress line appended.

The rows cut down in this pass, as they stood (history, moved here):

`wl` (status):

> done (serial; 23 transistors): the character-row counter's clock generator (two cross-coupled NOR drivers making non-overlapping master and slave clocks from one step pulse p), p = NOR(`rst_rc`, b), two inverters, the bands over the counters' top and the metals that cross the block. Left: nothing inside; its ports' far ends (see `bw`) **Band H1 is R7's match `rc_eq_r7`** (`eof` run 86, 2026-12-01, firm): it comes in by the strap (11978,7000) from R7's comparator, and its west end is the data input of `tl5`'s latch a in the top-left logic (`busl` run 16, 2026-11-21, firm). **Band H4 is `rst_cnt`** (`busl` run 19, 2026-11-24, firm for the wire): its west end (11040,7211) is an L corner onto a poly column x 11050 north to channel 2's row y 6845, which runs west through the central datapath to the pad (7335,6845) and the left-centre band. **Band H0 has its east end** (`eof` run 76, 2026-11-30, firm): the row does not go into `amr`; it runs east to x 12625 into a two-inverter unit at the head of the mid-right array, `hsw_l3` = NOT `wl_h0_n`, `wl_h0_n` = NOT `wl_h0`: the 4-bit counter's line L3. `wl_h0`'s driver is open: the band's other end is the port (11353,6930), going north (the `bw` (continue) row). **Band H4 carries a copy of the reset** (`eof` run 81, 2026-11-30): `rst_cnt` = NOT `lc1_w7990` (firm), driven by gate 9 of the left-centre gate column and low outside reset: not a per-character transfer line (AMB-017 resolved).

`tr1`, `tr2`:

> top-right logic rows (likely HSYNC/VSYNC: `hsync_drv_in`, `vsync_drv_in` run south towards it, not followed; `tl4_w5068`, the NOR on the pair that R7's match sets, enters `tr1`'s row from the west: `eof` run 87). **`tr1`** (11900-14150) partial (dp111; inverters A, B, C of about 16 gates, 6 transistors, on Opus: R31). Inputs known: inverter A takes `cdp4_w10808` (the latched R0-half match, inverted), gate C `rst_lat`; undrawn gates at about x 13346, 13560 take the first, at x 13822, 14044 the second (`notes/blocks/tr1.md`, Corrections; the row's earlier text: the journal, 2026-12-02). Left: the gate group x 12318-12500 under the east end of the thin metal y 3827-3839 (one metal, `tl4_w5068`, drawn by `eof` to x 12310; also `eof`'s next task), the load ties (`?`), polys north of y 3650, the track field y 3400-3650, the gates east. **`tr2`** (14150-16400) not started.

R41 (status):

> open. Done, drawn `M`: `tl3`'s two and `tla`'s W (`eof` runs 82-83), `tl5`'s W (`tl5` run 6); **2026-12-01**, `eof` runs 84-85 (review rounds 100, 102): the thin metal x 5974 of `tl4_w4068` (five boxes, and two inverter boxes re-read, no change), latch B's data line x 10484 (five) and x 5626 (`lc2`'s one; `lc3`'s two boxes re-read, no change), `lc2`'s four on x 5756 (`clk_w`). Left: `tla`'s E (ten `?M`, AMB-032); `lc2`'s `?M 5037,8150 y8067` (T1); `tl1`'s one (AMB-069); `tl2`'s; `bc2`'s x 9552 (AMB-065); `sel`'s x 14347 (AMB-063); `cdp1`'s lines; `mra`'s L1-L3 (R63).

`teststr` (region and text):

> 15000-17500 x 2400-3600; 11600-12080 x 2150-2800; the die marking 11150-14700 x 2150-3050 | the process-monitor structures and the small cell by the die marking: probably not connected to the circuit; trace them last, as unconnected devices, so that the transistor count is complete

`bc2`, `bc3`, `bc4`:

> rest of the bottom-centre random logic, by part (2026-11-18): **`bc2`** partial (dp111; survey on Fable; the east column's latch units a and b, 22 transistors, on Opus: R31); left: the metals beyond what is drawn (x 10441 north of unit a, x 10398, 10353, 10226, 10267), the mirrored candidate near (9788,16150), a hit at (6857,11495), the rest. **`bc3`** partial (dp111; survey and one inverter, 2 transistors, on Opus: R31); left: the output tap at (7795,17337), both metals beyond their ends, findcell hits (`tl5_inv` 0.79 at (8687,17305); `tl1_ua`/`ub` ~0.75 at (8414,16750)), the rest. **`bc4`** survey only (dp111, on Opus), on branch `bc4`, not merged: resume at the right column's load unit (10460-10760, 16480-16640), repeated at y ~16680 and 16850 From `eof` run 4 (2026-11-19): unit a's clear is `rst_a`; `rst_a` enters `bc3`'s ground on the rows (8930,16737) and the poly (8650,17732), and `bc4`'s as the gate row y 16950 at x 10540-10585: one of the units they lead into may hold its driver (end-of-frame lead group) From `eof` run 9 (2026-11-19): **four copies of `tl1`'s latch cells stand in the gate columns, each cleared by `rst_a`**: `@inst tl1_ua 5976,11539 mx=2685` with `@inst tl1_ub 5973,11539 mx=2686.5`, the same at 5976/5973,12146 (rail x 8686-8731; scores 0.67-0.73), and `tl1_ua` / `tl1_ub` at 5729,12275 (`bc3`'s survey, 0.76 / 0.75) with a fourth 606 px above it, about 5729,11668, which straddles y 16300 (not found by `findcell`; its clear row is drawn). None is placed or overlaid. Also `@inst tl5_inv 3603,12459 mx=5082 rot=180 o=5082,4848` (0.77); a diffusion-coloured area x 8000-8168, y 16600-16780 under the track bundle (not identified); the bundle's tracks step one position east going north at y 17250-17350 and two at y 16640-16750; the track that is x 8057 at y 17700 is `rst_a`, and the track x 8098 lies on `rst_a`'s poly row y 17736 from x 8096 to 8388 without contact. `rst_a`'s driver is not here (it is east of `lc2`'s edge (6450,8630)) From `eof` runs 15-23 (2026-11-20): **`bc2`**: the top unit of the east column (the NOR T, x 10484-10770, y 14598-14790) is drawn by `eof`; latch unit a's output pad (10395,15000) and enable metal x 10441 each have one more load (T's gate rows); latch unit b's output metal x 10267 runs north to (10268,14607), west to a pad (10092,14609) and by a poly row to `eof`'s latch. Seen, not drawn: unit a's data pad (10395,14912) is the south end of a thin metal x 10397 from north of y 14570; unit b's clear metal x 10226 comes from a pad at about (10137,14695), the east end of the poly row y 14696 whose west end is the pad (9092,14697) of `bc1`'s bus line y 14699; the band of poly rows y 14608-14826 between x 9000 and 10140 and the nested Ls at both its ends are otherwise undrawn. **`bc3`**: under the rail x 8686-8732 `eof` draws everything from y 15886 to y 17290 (two latch copies in series, two inverters, a NOR) and, under column A's rail, the unit at x 8222-8372, y 17266-17568 (three pull-downs; its east side x 8368-8520 is `eof`'s next piece) with the rail itself from y 16300 to its end at y 17568 (it steps west at y 17240-17270). Still undrawn there: the `tl5_inv` copy below the NOR (y 17229-17360, gate pad (8838,17298)) and the units south of it (a node box (8780-8800,17460-17490), a poly end (8778-8805,17503-17530)); the thin metals x 8637-8650 and x 8792; the through metals x 9056, 9012 north of y 15950, 9142, 9225; the nest of Ls south of column B (x 8584-8900, y 17600-17925: `ck_out`, `rst_a` and at least three other nets with pads at about (8640,17862), (8690,17815), (8720,17778)); `ck_out`'s second metal north of the pad (8424,17908); a diffusion with a contact (8348,17245) north of y 17266 under column A's rail. **`bc4`**: a large diffusion x 9042-9255, y 16778-16995, tied at its east edge by a box (9262-9290, 16910-16942) under the track x 9270 to a poly column from the north (another net; not drawn) From `bl0` run 2 (2026-11-20): **the gate column under the rail x 7292-7342** (bands at y 16866-16884, 16986-17051, 17160-17180, 17290-17310 and on south: `tools/railprof.py 7295 7340 16860 17400`) is in `bc3`'s region; its units at y 16941-17235 are drawn in `trace/bl0.txt` (`bl0_w17085`, `bl0_w17210`: the light pen strobe gated by RES), and the next unit south (source box y 17245-17285, band y 17290-17310) takes `bl0_w17210` and is not drawn (the `bl0` row's next step 1). The rail itself is not drawn by `bc3` (it draws x 7495 `vcc` and x 7666 `vss`); `bl0` draws the stretch y 16925-17240 and names it `vss` by the orientation of the gates only From `bl0` runs 3-6 and `tl4` runs 11-12 (2026-11-20): **the gate column under the rail x 7292-7342 is drawn in full by `bl0`** (five units, y 16941-17755, where the rail ends: the strobe gate and its inverter, `bl0_w17337`, and the cross-coupled pair of the light pen flag `lp_flag`); the band y 16866-16884 north of it is not. **`bc3`: the gate column east of the supply rail x 7470-7520 takes the flag `lp_flag`** on the poly row y 17378-17398 from the pad (7882,17389) (port (7760,17388)): the unit there is what the flag does; `rcs_mv` arrives on a poly row east of the pad (6968,16780) (port (7040,16770-16790)); **`bc3_w17605` = NOT `ck_out`** (the pad (7840,17648) is on the clock, by `tl4`'s branch along y 17824 and the track x 7840; the track north of the pad is drawn by `bc3` to y 16640, follower to (7837,16386): more loads of the clock); the clock's metal lies along `lp_q3`'s row at x 7545-7845 **From `bl0` run 12 (2026-11-20)**: `h_eq_r1_n` arrives in `bc3` on a poly row along y 17821 (port (8360,17821); seen as poly to about x 8690, then a metal from x 8711 to 8955): its end is open; the poly column x 7962-7983 from the pad (7968,17778), on which the wire's 44 px arm lies without a contact, is undrawn. **From `regs` run 4 (2026-11-20)**: `eof_w16213` (then read as a reset copy) arrives drawn at `bc4`'s thin track x 10485 from the pad (10484,17994) (port (10485,17760)); the track goes on north beside the east gate column (rail x 10550-10600) to about y 16340, over the units' boxes: its loads are open (the stretches to read are in `notes/blocks/regs.md`, Not done). **From `eof` runs 28-31 (2026-11-21)**: column A's VSS rail (x 8338-8382) is drawn by `eof` from y 16015 to y 17560: the NOR `n338` (y 17054-17352), the latch copy `lat17` (y 16622-17075), the inverter `dinv17` (y 16447-16622), the latch copy `lat18` (y 16015-16447); and the device `cap18` (x 8171-8560, y 17930-18005). What run 28 called "the unit above" is `lat17`'s lower stack: nothing of it is left. Not drawn: the track x 8012 north of y 16370; the diffusion-coloured area x 8000-8168, y 16600-16780 under the bundle (and a ring or box at (7985-8030, 16560-16600)); `ck_out`'s pad (8229,16990) in its run with a poly east; the twin of `cap18` (x 8560-8800, y 17930-18005) on `h_eq_r1_n`'s poly; the pads of the nest of Ls south of column B are now named: (8643,17865) is `eof_w16040`'s, (8688,17820) is `h_eq_r1_n`'s row end. **From `cdp4` run 12 (2026-11-21)**, for `bc2`: an undrawn unit at about (10620-10780, 15750-15860), a depletion load from the VCC rail's contact box (10722-10775, 15782-15848), plate x 10685-10716, tie box (10622-10650, 15760-15790), output the track x 10808 (`cdp4_w10808`, into `tr1`'s gate row); pull-downs not found. **From `eof` run 42**, for `bc3`: its north-west corner (x 7190-7530, y 16290-16930) is `eof`'s two select inverters; left there a third supply box under RL2 at y 16635-16697 (contact about (7491,16665)) and whatever the three boxes feed east of RL2 (rows at y 16450-16560, y 16640-16690). **From `eof` runs 49-51**, for `bc3` / `bc4`: the twin of `cap18` (x 8700-8820) and both bus lines y 17824 / y 17866 are drawn east to end pads (10311,17474), (10397,17410); `eof` draws a unit at x 10296-10600, y 17227-17592 (`eof_w17345`'s pull-downs, a pull-down on `h_eq_r1_n`); its load and the rest are east of x 10600. `bc2`'s east column VSS rail (`M 10568,15270 y15746`) runs on south as one metal to at least y 17590; `eof` draws y 17227-17590 of it; **y 15746-17227 is drawn by no one**. **From `eof` runs 52-54 (2026-11-21)**, for `bc2` / `bc3` / `bc4`: the east column's VSS rail x 10548-10598 carries, between y 16240 and y 17760, at least five undrawn gate rows besides `eof`'s unit `u17345`: y 16297-16316 (`rst_lat`; AMB-058 on the box north of its cap), y 17119-17132 (`rst_lat`), y 17206-17219 (not followed), y 17510-17521 (`h_eq_r1`, drawn by `eof` run 51), y 17681-17696 (`rst_lat`); `tools/railprof.py 10552 10592 Y0 Y1` lists them. The rail diffusion y 17054-17112 has a rail contact (10560,17083) in no trace file. Undrawn: the unit at x 10500-10760, y 17660-17760 with the pull-down `rst_lat` gates; a metal that jogs round `rst_lat`'s end pad (10353,16345) (from (10353,15865) down x 10353, east along y 16303, south on x 10398, east, south on x 10441 to about (10440,16626)), net not identified. **From `eof` runs 55-62 (2026-11-22/23)**, for `bc2` / `bc4`: drawn by `eof`: the unit x 10420-10775, y 17050-17260 (piece `u17170`, the NOR `bc2_w14955` = NOR(`rst_lat`, `ck_out`); of the three transistors `rst_lat` gates in the rail column the one at y 17119-17132 is now drawn) and the strip x 10600-10780, y 17300-17420 (the load of `eof_w17345`). `bc2`'s ports `bc2_w14955` (10398,15440), `eof_w16040` (10441,15665) and `rc_eq_r6` (10353,15440) are met and drawn on (`bc2_w14955`'s driver is found; the other two have none yet). The rail column x 10497-10600 has seven gate rows ending west of the rail in one build, their units undrawn: y 15911 (`ck_out`), y 16292-16314 (`rst_lat`), y 16378-16400 (`rc_eq_r6`), y 16508-16530 (`eof_w16560`), y 16651 and y 16864 (`bc2_w14955`), y 17040 (`eof_w17345`); the rail narrows to x 10545-10582 south of y 16850 beside a poly column x 10584-10597 (rail contact (10553,16907)). Seen and in no trace file: a thin metal on x 10260-10277 from the north that ends at y ~16874 and turns west; the pad (10441,15955) at the south end of the metal x 10441; the thin metal x 10476-10496; the inverter-like unit at y 17633-17760 with `rst_lat`'s third gate (`eof`'s Next (2)). A track position in this corner is reused wherever a line ends: R53. **From `eof` runs 63-68 (2026-11-23)**, for `bc2` / `bc4`: every gate row of the rail column from y 15911 to y 17040 is now read except `rst_lat`'s (y 16303): y 15911 and y 15998 (the NOR `eof_w15955`), y 16560 (the inverter `eof_w16560`), y 16651 and y 16734 (the NOR `eof_w16692`), y 16864, y 16950 (`rst_a`) and y 17040 (the latch `eof_w16889` / `eof_w16996`); the rows y 16389 (`rc_eq_r6`) and y 16432 (`eof_w16432`) are wiring across the column over field. The unit's build: a gate row from the west crosses a diffusion strip x 10500-10529 west of the rail and ends as a cap at the rail's edge; `vss` from the rail contacts' boxes; the node runs east under the rail as a band to a depletion load on `bc2`'s VCC rail. **From `eof` run 69 (2026-11-24)**: `rst_lat`'s row y 16303 is read too: the inverter `eof_w16213` = NOT `rst_lat` (piece `u16303`); the unit at y 17440-17560 is `h_eq_r1_n` = NOT `h_eq_r1` (piece `ld566`) and the unit at (10420-10775, 15730-15880) is `cdp4_w10808` = NOT `eof_w15955` (piece `u15826`, `cdp4`'s "undrawn unit of `bc2`"). Left in the column: the units south of y 17560 and the thin metal x 10476-10492 (`eof`'s Next). **From `eof` run 70 (2026-11-24)**: the unit at x 10420-10775, y 17630-17765 (in `bc4`) is drawn by `eof` (piece `u17690`): `eof_w17734` = NOT `rst_lat` (firm), weak load; the thin metal x 10477-10491 is drawn (piece `t10484`) but for the 38 px over the latch node's box (AMB-060). Left in the column: the units south of y 17765. **From `eof` run 71 (2026-11-25)**: `eof_w17734`'s poly rows cross the column at y 18288-18306 over field, no gate (the bus rows at y 18202-18222 and 18246-18264 likewise); not read: the diffusion under the VSS rail from y 18399 and under the VCC rail at y 18369-18393 and from y 18401. **`bc2` runs 2-12** (Matt Godbolt, 2026-11-27, on Fable; merged 5f66cee .. 3010c43, and a1e6c65 (the follower's route corrected); review rounds 2-18; claim released): the centre block (three rails x 9440-9880, untraced until then) from y 14890 to y 16370. **E rail** (VSS by the band y 14222-14268 to the rail x 10570): `bc2_e14955` = NOT `r10_b6_q` (the wire `bc2` called p14823 its alias); **the two-bit decode of R8's bits 7,6** (cells `bc2_einv`, `bc2_enand`): `bc2_e15215` = NOT `r8_b6_q`, `bc2_e15085` = NOT `r8_b7_q`, `bc2_e15343` = NAND(`bc2_e15215`, `bc2_e15085`) (low for bits 7,6 = 0,0), `bc2_e15517` = NAND(`r8_b6_q`, `bc2_e15085`) (0,1), `bc2_e15690` = NAND(`bc2_e15215`, `r8_b7_q`) (1,0) (believed: the cursor skew); `bc2_e15864` = NOT `eof_w17000`; all firm. **M rail**: VCC (by the datapath's rail x 9765-9818). **W rail** (labelled `vss` by its nine gates' build): `bc2_w15042` = NOR(`lc2_w9079`, `r10_b6_q`) (cell `bc2_wnor`), `bc2_w15216` = NOR(`lc2_w9125`, `bc2_e14955`), the six-input NOR `bc2_w15739` = NOR(`bc2_p15520`, `cur_eq_q_n`, `tc2_r5718`, `bc2_w15216`, `eof_w16560`, `bc2_w15042`) (firm), and a cross-coupled pair with an inverter, as extracted a latch of `bc2_w15739` enabled by `eof_w16040` and cleared by `lc2_w8907` (`bc2_w16035`, `bc2_p16067`, `bc2_w15915`; all three depend on the load ties, AMB-064). Seven lines of R10's bus end to end into the block. The three decode lines cross it without a load and leave south (`bc2_e15343`'s thin metal x 9552 with four `?M`, AMB-065). **Left in the centre block**: **the W rail's supply is not established by drawing**: the rail runs north into a band y 14262-14320 that turns south at x 8510-8558 into the east one of the three wide verticals and ends at y 14812 over field (not `bc1`'s R2, which is fed from x 8405-8465); the band has no contact (the dark pits on it are in chip 2's metal shot only); south it runs on through `bc4` with lands (rings at about (9478,16910), (9478,17040), (9478,17210)) to at least y 18500: its ground join is to be looked for at its south end (survey `cache/scratch/bc2/w1/notes.md`, section "The W rail's supply"); a framed box (9389-9430, 16157-16189) that joins nothing found; the E rail's group below `bc2_e15864` (survey `cache/scratch/bc2/n3/notes.md`); the inputs `bc2_p15520`, `eof_w16560`, `eof_w17000`, `lc2_w8907` from outside; the wide supply bands y 14130-14300. Routes in `ports.d/bc2.txt` marked "(follower: ...)" (`eof_w16040`, `lc2_w8907`, `bc2_w15739`'s metal south) rest on `tools/follow.py` alone (R26). **`bc4` runs 1-5** (Matt Godbolt, 2026-11-27, on Fable; merged 24fa574 .. 6513f2c; review rounds 1-6; claim released): the three decode lines of R8's bits 7,6 to their ends: `bc2_e15517` to a pad (9141,17171) and its row east, `bc2_e15690` to a pad (10181,17170) and its row west, `bc2_e15343` to its end pad (9554,17518) (six `?M`, AMB-065), whose poly column's north end (9526-9540, 17466-17482) is not read; two mirror-image NORs at y 17127 that share the M rail's VCC land and take two of them: `bc4_w17127` = NOR(`bc4_m17040`, `bc2_e15517`) (a copy of `bc2_wnor` 2,084 px south, every part measured in place; firm) and `bc4_e17127` = NOR(`bc4_m17062`, `bc2_e15690`) (depends on its tie, AMB-066); their other inputs' wires north to pads (9184,16647), (10007,16778) and rows toward the rails (ports (9372,16649), (9930,16777)). **Next for `bc4`**, in order of worth: (1) the units at the west rail y about 16650 and the east rail y about 16777 that drive `bc4_m17040` / `bc4_m17062` (the west one perhaps a copy of `bc2_wnor` about 1,607 px south of its master: measure before copying); (2) `bc4_w17127`'s and `bc4_e17127`'s metals south (ports (9184,17200), (10008,17150)); (3) `bc2_e15343`'s pad's poly north end; (4) the west and east rails' supply joins; (5) the rest under Not done in `notes/blocks/bc4.md` (the east rail's lower land to y 17270 and beyond with a second contact near (9853,17255) and another unit's pull-down against a poly (9725-9820, 17237-17262); a poly row y 17246-17263 under the west rail; a poly block east of the M rail from x 9698; the diffusion rectangle (9060-9255, 16782-16997), drawn by no package). Scratch surveys: `cache/scratch/bc4/e/notes.md`, `cache/scratch/bc2/w1/notes.md`. **From `bd1` run 5 (2026-11-28)**: `rst_lat` is not a reset copy (R59), so `bc2_w14955` = NOR(`rst_lat`, `ck_out`) and the enable of `bc2`'s latch unit a carry that reading (R56). **From `eof` runs 75 and 79 (2026-11-30)**: `bc2`'s latch unit a has its data source: the pad (10395,14912) is the south end of a thin metal from a T (10397,14569) on the row counter's line L3, **`rc_l3` = NOT `tl4_w3113`** (firm; `bc2_w14876` = NOT `rc_l3`); its enable `bc2_w14955` and unit b's data and enable are still to be followed to their sources. Line 1 (y 14350) of the 13-line bus is `eof`'s; lines 2 and 3 are `bc2`'s. The thin metal x 10484 beside the VSS rail column is one net from `eof_w16213` to `regs`' end pad (AMB-060 adopted as reading (a), the 38 px over the latch node's box `?M`). A lead (review round 90, not drawn): a wire of another net at (10100-10240, 14680-14760), a poly row y ~14688-14706 from the west on a pad with a contact at about (10140,14695), metal east to a corner near (10226,14700) and south on x ~10218-10234. Undrawn rails over the bus rows: x 9462-9510, 9550-9598, 9638-9688 at y 14325-14375; the VSS and VCC rails x 10548-10598, 10722-10770 north of y 14590. Corrections in `notes/blocks/bc2.md`.

## 2026-12-10 12:40 UTC  Handoffs: `tl5` run 7, `eof` runs 108-131 (Matt Godbolt's sessions)

Twenty-five handoff files, applied in one pass on the owner's word ("apply the handoffs"; coordinator on Claude
Fable 5.2, no tracing): `tl5` run 7 (Matt Godbolt, 2026-12-06, merged e85a048, claim released) and twenty-four of
`eof`, runs 108-131 (Matt Godbolt's sessions, runs 125-131 agent runs; written 2026-12-06 17:12 to 2026-12-10
00:38 -0600; run 124 released the claim, run 125 took it again, and it is kept: he continues). They had waited
since 2026-12-06: the master list's `eof` row still stood at run 107.

Full extraction on main **2,502 nets, 5,101 transistors, 0 errors, 0 warnings** (run 107's pass: 2,494, 5,047);
1,174 of 1,538 equations firm (1,174 of 1,521); 1,018 uncertain items (983); 0 names outside the glossary, no
former name in the documents. Open ends 96 (125), undriven nets 57 (73). Spot checks (a look at the drawing, not a
second review): the bottom-centre logic whole at 0.3x (`cache/scratch/refresh/h131_bc_all.png`), run 131's unit
under `bc1`'s rail RL3 (`h131_rl3.png`: metal shot and clean shot) and run 117's NOR under the E rail
(`h117_nor3.png`): the drawing lies on the photo's features.

What the runs establish (from the tracers' notes; marks as there; nothing simulated):

- **`tl5` run 7**: R39, R42, R43, R46, R61 read for the strip; no connection changed, two geometry corrections;
  42 transistors, 13 equations, all firm. The strip is finished.
- **The cursor's path to the pin** (runs 108-119): the six-input NOR `bc2_w15739` feeds four latches of `tl1`'s
  build on the two rails of the bottom-centre logic's centre block, two master-slave pairs in series (enables
  NOT `ck_out`, `ck_out`, NOT `ck_out`, `ck_out`; all cleared by `lc2_w8907`, the ripple counter's clear). Three
  NORs on R8's bits 7,6 (`eof_w17427`, `bc4_w17127`, `bc4_e17127`) pass it undelayed or after one or two pairs
  and meet at `cudisp_drv_in` = NOR of the three (marked by its load's tie), drawn to the CUDISP pad cell.
  the wire `bc2` called m16130 = `lc2_w8907`; the wire `bc2` called w15565 = `rst_c`; the wire `bc2` called m15997 = `eof_w16040`; the wire `bc2` called m15867 = `eof_w17000`.
- **`rst_b`, `rst_b` and `rst_b` are one net** (run 120; the T at (5300,6717) was found by review round
  141), drawn on into the edge of `cdp3`'s cluster beside row A (run 121).
- **The cursor NOR's two open inputs** (run 122): the wire `bc2` called p15781 = `eof_w16560`, `bc2_p15520` = NOT `eof_w15300`,
  and `eof_w16000` = NOR of the same two.
- **The HSYNC latch** (runs 123-124): the clocked clear line is `hsw_eq_r3` (firm; the first reading, a contact
  onto `hsw0`, was wrong and was caught by review round 146 before it reached main). The set line `tc2_sr_s` is
  drawn to `cdp2`'s pad (8332,6954), where `cdp2`'s geometry puts R10's bit 6 and the R2 match on one wire:
  AMB-075, R70; `tc2_sr_s`'s equation is not to be built on.
- **DISPTMG's three terms each end on a latch pair and a decode line of R8's bits 5,4** (runs 125-127):
  `eof_w17472` = NOR(NOT `eof_w16000`, `bc1_dec00_n`), `eof_w17168` = NOR(`eof_w16693`, `bc1_dec10_n`),
  `eof_w17338` = NOR(`eof_w17124`, `bc1_dec01_n`).
- **Runs 128-129**: every single `?M` of `trace/eof.txt` re-read at its own place and drawn plain (24 items, no
  connection changed); three `?M` of `bc1_dec00_n` over boxes as wide as the metal stay.
- **Runs 130-131**: `clk_w`'s east branch (3,300 px, seven pads) to the unit under `bc1`'s rail RL3, and that
  unit: `lp_q3` is pulled low while `eof_w16009` AND `clk_w`, `lp_q3_n` while `lp_q3` OR (`clk_w`
  AND `eof_w15912`); `eof_w16009` = NOT `eof_w15912` (marked). Review round 154 found a transistor the tracer
  had missed (a gate row turning south at its end under the rail's margin).

Applied from the handoffs:

- **Master list.** `eof`'s row carries run 131's status. `tl1`-`tl6`: `tl5` done, the row is done. `bc1`
  (continue) and `bc2`, `bc3`, `bc4` rewritten as what is drawn and what is left by group (10,300 -> 1,010 and
  846 -> 1,415 characters; the old rows below). The parts' own Not done lists are older than `eof`'s drawing, so
  the rows say to survey first; one group is certain: a gate column between and east of the rails RL2 and RL3,
  x 7500-8000, y 16050-17500, of which no poly or diffusion is drawn (`cache/scratch/refresh/h131_bc3_block.png`).
  **Re-read list**: R26 (`bc2`'s three follower routes read and drawn), R35, R39, R42, R43, R46, R61 (`tl5`'s
  part done in each), R41 (`eof`'s own stretches done; `bc1`'s metal over inverter U's tie box added); the five
  rows over 1,700 characters cut down (below). **R69 is new** (run 120's proposal: thin metals accepted on the
  follower and `tl5_tracks.py` where a "wide" note or a one-chip failure was dismissed; first `eof`'s wires of
  runs 113-119; run 121's sweep does not close it). **R70 is new** (run 123's proposal: `cdp2`'s long contact of
  track c in fourteen copies of `cdp2_lat`).
- **Tracing guide**: trap 18 (`railprof.py` calls a pale stripe under a rail's centre diffusion: `tl5` run 7,
  `eof` run 125), trap 27 (`eof_edgepair.py`'s "both" on rows dark right across; a corner's outer edge line;
  `eof_copies.py` as the control), trap 28 (olive in a 33 px gap over diffusion: run 111), trap 32 (a row's flank
  scan covers its ends: run 131), trap 38 (a stack's edge as a second line inside the rail's: `tl5` run 7), trap
  40 (`textmap.py --acid` on a gap's ghost: run 110; a cell search cut short: run 112), and **trap 41, new** (a
  branch hidden under one chip's blot: run 120; R69).
- **Ambiguities**: **AMB-075** (`tc2_sr_s`: R10's bit 6 or the R2 match; the block's Ambiguity 356, proposed in
  full by run 123); AMB-050 annotated for column B's units and the two decode metals over them (runs 125-127).
  The runs' other ambiguities (the block's 338-362) were offered "if wanted" or not proposed and stay in
  `notes/blocks/eof.md`.
- **Corrections sections** (2026-12-10) in the notes of `bc1`, `bc2`, `bc3`, `bc4`, `bl0`, `busl`, `bust`, `bw`,
  `cdp2`, `cdp3`, `lc1`, `lc2`, `pads`, `rdp1`, `tc2`, `tl1`, `ur`. Ports: `lc2_w8907` at (9228,16160) and
  `busl`'s `rst_c` at x 7550 `?` -> `out`; the notes of `bc2`'s, `busl`'s, `lc1`'s and `tc2`'s met ports say where
  they lead. `tools/ports.py`: 807 meetings, 545 ports without a partner (771, 570 at run 107's pass).
- `notes/operation.md`: the open question on the four outputs says that CUDISP's last steps are traced (run
  119's proposal). The other rows the handoffs named were already changed in the tracers' merges.
- **Floor plan**: nothing trimmed. Runs 112, 114, 115 and 125 asked for the coarse block under their new blocks
  to be trimmed; it is the one block "bottom-centre logic" (7000,14600:11000,18550), and the fragments lie
  inside it, where a rectangle cannot be cut round them. It goes when the four parts are done.
- **New shared tool, `tools/undrawn.py X0 Y0 X1 Y1`**: per cell of a region, how much lies further than 40 px
  from any drawn poly or diffusion; `--out` for a picture. Written for this pass to find what is left in the
  bottom-centre logic; the rows point at it for a part's first survey.

Left for the refresh (each is an `@alias` in `trace/eof.txt` now): `eof_w16259`, `bc2_m16130` -> `lc2_w8907`;
`bc2_w15565` -> `rst_c`; `eof_w16604` -> `ck_out`; `bc2_m15997`, `eof_w17866` -> `eof_w16040`; `bc2_m15867` ->
`eof_w17000`; `bc2_p15781` -> `eof_w16560`; `cdp2_w6845`, `cdp2_w6845s` -> `rst_b`, and `sl_gab` as `c4l_gab` was
treated for `rst_c`; `cdp1_lw1` -> `hsw_eq_r3`; `eof_w17517` -> `bc1_dec00_n`, `eof_w17212` -> `bc1_dec10_n`.
Not done: port lines for the `*_drv_in` poly ends in `pads_out` (run 119's proposal: the owner of the file's, or a
later pass).

`out/` rebuilt: 0 errors, 0 warnings, 0 names outside the glossary. Coverage 74.9% traced (74.8), 99.9% in some
package region, 0.4% untraced and in no Queue row (unchanged). Progress line appended.

The rows cut down in this pass, as they stood (history, moved here):

`bc1` (continue):

> what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): the group at x 7190-7860, y 15570-16300 that makes the NAND's two inputs (looks like cross-coupled gates), column B right of x 8560, column A below y 16000, the 13-line bus. See `notes/blocks/bc1.md`, Not done From `eof` run 4 (2026-11-19): `rst_a` enters column B on the rows (8930,16172) and (8930,15257) (ports in `ports.d/eof.txt`): end-of-frame lead group From `busl` runs 3-6 and `eof` run 9 (2026-11-19): the west ends of the 13-line bus are pads at x 7790 / 7835 (listed in `notes/blocks/busl.md`, piece `lc9`); rows y 14567-14914 carry the left-centre lines (`lc2_w9125`, `lc2_w9079`, `r10_b6_q`, `rst_c`, `lc2_w8907`, `lc3_w9947`, `rst_a`; ports in `ports.d/busl.txt` at x 7550): the way to the drivers of the ripple counter's clock and of `rst_c`; row y 14523 is two nets (R10). The track x 7969 is drawn (`eof`, piece `isrc4`: `rst_a`, pad (7880,14914) to pad (7968,16303)). The six verticals onto lines 1-6 are `mac13`..`c7` (`busl`, piece `d6`): lines 3-6 (`mac11`..`mac8`) east of x 8040 to the feet of `cdp4_in6_s3` (old name)..`s6` would make row D's bits s3-s6 firm. `bc1_ld_a` north of y 14050 is drawn (`busl`, piece `ctl`). **`ck_out` enters at (7187,15000)** on a thin metal (`busl`, piece `sr`; seen on to y 15482, west to x 7103, south, follower end (7100,16279)): its driver, found by no package, is expected in the group x 7000-7860, y 15000-16300 (end-of-frame lead group). Four copies of `tl1`'s latch cells stand in the gate columns, each cleared by `rst_a` (`findcell` lines in the `bc2`-`bc4` row and `notes/blocks/eof.md`) From `eof` runs 15-22 (2026-11-20): **column B (x 8508-8940) is drawn by `eof` from y 14942 to 15472** (the inverter U that drives the ripple counter's clock and the latch units V and W) **and from y 15886** (the upper of two latch copies, which reaches north of y 16300); undrawn between: the unit that takes W's output on the pad (8836,15456) (y 15440-15540) and the units up to y 15886, one of which drives `eof_w16000` at about y 15740 (box (8762-8795,15722-15757)). The eleventh bus line (y 14784, `lc3_w9947`) is drawn end to end ((7837,14784) to (8293,14785)); it does not come back to metal east of the rails: its poly runs under the VSS band to (8967,14870). The rail x 8510-8560 north of y 14816 turns east as a band y 14816-14878 and south again as column B's VSS rail x 8687-8737; R2 (VCC) is at the same x south of the band (where the two part, about y 14880-14930, was not read). Thin metals over column B's boxes without contact: x 8637-8650 (`bc1_dec00_n`) and x 8789-8801 (from the pad (8792,14870) at the east end of `bc1_dec10_n`'s row). The bus line y 14742 is one metal east over two poly columns to a corner (9097,14745), south on x 9099 to (9098,15827) and east (not followed; its row is `lc2_w8907` by `busl`'s port; pads (7790,14740), (8250,14740), (8600,14742) seen by text only). **`bc1_g6_in`'s source is found**: `eof`'s inverter `inv17` (= NOT `eof_w16823`, the second latch's lower node), by 1,520 px of the bundle x 8012-8229; `bc1_g6_out` beyond the poly east of (8229,16107) is wanted. Column A's VSS rail (R1) is drawn on south by `eof` from y 16300 to its end at y 17568 From the handoffs of 2026-11-20, third batch (`tl4`, `bl0`, `busl`): **the clock is not driven here**: the net that enters at (7187,15000) is `ck_out` (`tl4` runs 11-12 draw it through this region: corner y 15480, x 7103, a poly column under the bus between pads (7100,16303) and (7100,16432), on south into `bc3`); the group x 7000-7860, y 15000-16300 is to be read for what it is, not as the clock's driver. Leads into that group: (1) the gate at about (7745,15690) that makes **`bl0_w17687`** (the poly row y 15682-15702 that ends east on the pad (7925,15696)), the second clear of the light pen flag; (2) **`rst_n`** is the gate band of a pull-down under the rail x 7292-7342 at y 15088 (the row from `bl0`'s port (7280,15078-15098), ending at about x 7350); (3) **`rcs_mv`** arrives on a poly row east of the pad (6966,15305) (port (7030,15291-15311)); (4) **`lc1_w7780`** (latch D's data) arrives on a poly row y 15218 from the end pad (7100,15175), going east under `ck_out`'s track x 7187 toward the rail (open poly to x 7260; port (7170,15218)); a pad (7100,15262) below it is another net's; (5) an undrawn net on a poly row east of a pad (7141,15566) (its thin metal x 7137-7152 runs south past (7144,17340) to a corner (7102,17868)). **Fourteen rows now arrive at x 7550 for the 13-line bus and the rows above it**: besides piece `lc9`'s seven, y 14870 (`r8_b4_q`), 14827 (`r8_b5_q`), 14524 (`tc2_r5718`), 14480 (`cur_eq_q_n`), 14437 (`r8_b7_q`), 14393 (`r8_b6_q`), 14350 (**`rc_l3`**, port (7550,14339-14361), seen as poly on east to x 7630 under the wide metals x 7490-7535 and x 7575-7625 without a pad); the rows y 14870 and 14827 go on east to pads at about (7836,14872), (7794,14826); a wide metal x 7483-7535 lies over the rows y 14524 and 14480 (undrawn) **From `bl0` run 12 (2026-11-20)**: `h_eq_r1_n`'s poly row comes out of the gate group at y 15566 (port (7260,15566); it runs on east under the rail x 7292-7342): its gate or driver there is open, and a second net lies beside it (pads (7186,15520), (7187,15696)). The six poly lines "line 1 .. line 6" (drawn from x 7000 east) are believed to run on west to pads at about x 5760-5800 where `bl0`'s six tracks start (follower only; `busl`'s region). **From `busl` run 14 (2026-11-21)**: lines 1-6 are drawn on west of x 7000 by `busl` (piece `a6`) to end pads at (5757,14092)..(5800,14308), no tap between; in the chip-2 shots the rows' centres near x 7000 are y 14090.5, 14134, 14177, 14220, 14264, 14307, 2-4 px south of where `bc1` draws them (geometry only; they overlap). `bc1`'s contacts on the six lines were not re-read. **From `busl` run 15 (2026-11-21)**: the four foot rows y 14827, 14870, 14437, 14393 east of x 7550 carry named wires from the top of the chip (`r8_b5_q`, `r8_b4_q`, `r8_b7_q`, `r8_b6_q`; believed outputs of R8): their loads are in this package's bus. **From `busl` run 16 (2026-11-21)**: the wide metal over the row y 14870 is VSS from `cdp4`'s column-0 plate (`busl`, piece `vb`) and leaves south as a limb x 7383-7432 at y 15000 (undrawn south of there); RL2's top bar (y 14935-14970, east of x 7468) is separate from it. Also undrawn: a second wide metal x 7555-7600, y 14090 to about 14760, south of `cdp4`'s plate; the pad (7100,15262); `lc1_w7780`'s row y 15218 east of x 7170. **From `eof` runs 29-35 (2026-11-21)**: `bc1_dec01_n` is drawn on south of `bc1`'s end (8056,16300) to its load, gate B of the NOR `n338` (the neck at y 16613 `?M`, AMB-049); `bc1_g6_out` has its load (the data of the latch `lat18`: the pad (8229,16107) is one poly with the latch's data row; `trace/bc1.txt`'s `P 8221,16107 x8300` should leave the pad south-east as the row y 16120-16138, geometry only). **Four units of the west gate column** (rail x 7294-7342, y 15024-15900) are drawn by `eof`: an inverter on `rst_n` (y 15024-15145, with a supply box and contact (7491,15102) under RL2), a two-input NOR of `lc1_w7780` and `rcs_mv` (y 15140-15390; its load's band ends in `bc1`'s VCC box `D 7462,15194:7540,15284`), and two three-input NORs (y 15385-15655, y 15650-15890); the rail's north end turns east onto `busl`'s VSS metal x 7383-7432. Not drawn: the units south of y 15900 that `eof_w15781` gates (rows y 15957, y 16173; exit box (7247,16000)); the mirror-image column east of RL2 (x 7520-7660). **The open question behind DISPTMG's second term is what `r8_b5_q` and `r8_b4_q` are.** **From `eof` runs 36 and 42 (2026-11-21)**: the units south of y 15900 are drawn by `eof`: two wide inverters on `eof_w15781` (y 15880-16075, 16097-16290) and the two select drivers (y 16290-16930); the rail is drawn from y 15024 to y 16930, so eight units of the west column are `eof`'s. Not drawn there: a second box with a contact under RL2 beside each inverter ((7476-7520, 15900-15960), contact (7487,15925); (7476-7520, 16096-16172), contact (7487,16142)), read as supply contacts of the column east of RL2. **From `bc1` piece `s01w`, `bc2` runs 2-6 and `tc1` run 12 (Matt Godbolt, 2026-11-27, on Fable; merged ef181a1, 5f66cee .. 5052ad2, 673ea7b; reviewed)**: **the decode's two inputs are named**: the bus lines y 14832 (`r8_b5_q`) and y 14875 (`r8_b4_q`) are drawn west from x 8040 to their pads (7795,14828), (7838,14871) and joined to `busl`'s rows at x 7550: the wire `bc1` called s0 = the wire `tc2` called m6404 = `r8_b5_q`, the wire `bc1` called s1 = the wire `tl6` called p6187 = `r8_b4_q` (firm joins). So this decode is of R8's bits 5,4 and `bc1_dec01_n` (bits 5,4 = 1,0) is the line on the DISPTMG path. R10: nine lines followed end to end (y 14394, 14437, 14481, 14524, 14568, 14611, 14655 by `bc2`; y 14832, 14875); left: y 14698 (`rst_c`), 14741 (`lc2_w8907`), 14785 (`lc3_w9947`), 14914 (`rst_a`), which end west of x 9100 in this region (the metal of y 14741 turns south at x 9085-9105 and does not reach `bc2`'s pad (9397,14740)). The earlier-drawn parts of the lines y 14832 / y 14875 sit up to 4 px off their metal (geometry). The rows `bc2_p15520` and `eof_w16560` (two inputs of `bc2`'s six-input NOR) run on west past x 9040 into this region, and `lc2_w8907` comes from the west along y 15826. **From `eof` runs 75, 79, 80 (2026-11-30)**: R10: line 1 (y 14350) of the 13-line bus is drawn by `eof` end to end (`rc_l3`, to the row counter's L3 and `bc2`'s latch unit a); the line y 14741 is `lc2_w8907`, the ripple counter's clear (under the label of latch B's data line, `lc2`'s w8450, until run 79). Undrawn wide metals over the bus rows: x 7580-7620, x 7668-7708 (y ~14020-14900) and this package's rails x 8335-8385, 8420-8472, 8505-8555. **"Poly B" and the row y 15642-15668 from the pad (7793,15652), in the group x 7190-7860, y 15570-16300, are `clk_w`: the CLK pin through two inverters** (seen and described by run 80, not drawn; poly B ends at RL3's west edge, x ~7648, and the pad (7552,15872) is not on it): the gates of two pull-downs under rail RL3 in the undrawn group that makes `bc1_ld_in1`. Corrections in `notes/blocks/bc1.md`.

`bc2`, `bc3`, `bc4`:

> rest of the bottom-centre random logic, by part (2026-11-18): **`bc2`** partial (dp111 on Opus: R31; Matt Godbolt runs 2-12; much drawn by `eof`): the centre block to y 16470 (R8 bits 7,6 decode, the six-input NOR and its latch; `eof` run 107: the third latch on `eof_w16040`). Left: the unit south of that latch (9690-9990 x 16460-16700), a VCC box (9640-9692, 16335-16388), `eof_w17000`'s source, the W rail's supply, the inputs `bc2_p15520`, `eof_w16560`, `lc2_w8907`. **`bc3`** partial (dp111; most of columns A and B drawn by `eof`, `bl0`). **`bc4`** partial (Matt Godbolt runs 1-5; next the units driving `bc4_m17040` / `bc4_m17062`, `notes/blocks/bc4.md`). What is left in each, by place: the row's history in the journal, 2026-12-05.

`tl1`-`tl6`:

> top-left random logic, six strips (moved up by the user 2026-11-24: the step terms, latch A). **Done 2026-11-29, released**: `tl1` (and the MA force line, 2260-2720 x 6350-18735), `tl2`, `tl3`, `tl4`, `tl6`. **`tl5`** (4967-5683; claim kept): run 6 (Matt Godbolt, 2026-11-30; review round 6: no findings; merged 44ca5f9): thin metal W (`tl5_w4937`) read at the 22 places where neither metal shot shows its body: one metal, no contact, left plain (R41 for the strip); `rcs_bc3460` stays firm. **Left**: `tl5`: R39, R42, R43, R46, its notes' Not done; `tl3`: R67; `tl1`: one `?M` (AMB-069). History: the strips' notes; journal 2026-11-30, "Handoff: `tl5` run 6".

R26 (why suspect and status):

> `amr` (2026-11-17): two false jumps (x 5888 past the pad (6495,4568) onto the wide metal x 6530-6580; from the pad (7445,6410) onto the thin metal x 7532) | open Added 2026-11-18 (`tl6`): `tc2`'s west end of `ral_stb` at (6012,6068) was a follower jump onto `rst_ck`'s metal x 6105 (corrected in `tc2.md`) Added 2026-11-19: (`eof`) in `shm`'s and `cdp1`'s slice-0 logic the follower went along bare ground at y 4078-4089 that is bright in chip 2 (R 176-191, its threshold) and dark in chip 1: routes there from the follower alone need `tools/textmap.py`; (`lc2`) a pad can lie in the run of a metal: the follower stops at a pad's ring (trap 32) Added 2026-11-20 (`bl0` run 3, found by its reviewer): **every thin metal joined through a pad on the follower's word with `--gap` above the default** (the tracer does not know which blocks did so; `bl0`'s other pads were each read on a view or a map). `follow.py --gap 45` ran through the pad (7144,17340) from both sides; the metal from the north turns west 35 px short of the pad (another net: taken out of the trace before the merge). Check: a row profile just outside the pad's ring on each side; metal must be seen on both (trap 30). To find the candidates: `grep -n -- '--gap' notes/blocks/*.md` and each pad on those routes **Extended 2026-11-21** (proposed by `cdp2`'s tracer, the third case of that day: `bl0` run 3 round 4, `cdp2` round 4): every pad joined to a track on the strength of `follow.py` or of a single off-centre profile where the metal lies lengthwise on a poly column or runs toward the pad on the pad's own x: the metal turned away or stopped 20-40 px short and the pad's metal came from another side. Check with `tools/tl5_tracks.py` on the metal's own centre line over the last 60 px before the pad's ring, and a row profile across the pad on each side (trap 30's addition). In that tracer's pieces the reviewers checked every pad this way from `bl0` run 5 on **Added 2026-11-21 (evening)** (`eof` run 49, its own earlier work): piece `en18` (run 31) ended `eof_w16040`'s poly row on the pad (8643,17865) and drew its metal north only; the pad's east side was read by neither the tracer nor that round's reviewer, and a bus line leaves it east (AMB-057). The other pads of `en18`'s net were not looked at all round: (8382,17862), (8098,17908), (7555,17951), (7382,17951), (7057,16476) and the rest of its eleven. Check: trap 32 at each. **Added 2026-11-27** (`bc4` runs 2-3, `bc2` run 10, Matt Godbolt; trap 30's addition): the follower runs from a wire's **end pad** onto another wire that starts within its gap (24 px, 45 with `--gap`): `bc2_e15343`'s reported route beyond its end pad (9554,17518), "to y 17568, west to x 9358, north to y 17428", is a horizontal metal 12 px south of the pad's ring (corrected in `bc2`'s files, a1e6c65); and it stops at a corner whose far leg starts behind a 6 px ridge and reports the corner as the end (`bc2_e15690` at (10144,16131), `bc2` run 6). Candidates: every wire end or route in the notes that rests on the follower alone, without a pad looked at; in `bc2`'s ports those marked "(follower: ...)": `eof_w16040`, `lc2_w8907`, `bc2_w15739`'s metal south **`tl6` run 2 (2026-11-29)**: nothing in `tl6` rests on the follower now: every pad of the strip read all round with the two-chip test and profiles (`tools/tl6_padround.py`).

R35 (what, how, why and status):

> (a) the thin vertical metal that runs through each unit (`tl1`'s thin metal W; undrawn at both `lc2` latches, x 5748-5764 and ~5971): the cells do not carry it, so a copy silently omits a net; (b) the master's geometry: pull-down widths drawn 72, read ~66 (`bc2`); `tl1_ua`'s third gate's west end ~9 px further west and its south arm ~27 px wide, not 13 (`tl3`); the inverter's pull-down gate ~22 px long, not 12 (`tl4`); the inverter's vertical gate and the node's stub poly (`tl3`) | per copy, the clean shot along the unit; for (b) profiles at the master | `lc2`, `tl3`, `tl4`, `bc2` (2026-11-17/18). (b)'s inverter gate done at the master (12 -> 21, every copy follows; `tl1` run 5, Tom Seddon); the stack measures 70 against 72 drawn, 5-7 px further west (not changed); the third gate's west end and arm not re-read. (a): R41 | open **`tl1` runs 9-10, `tl3` runs 13-15 (2026-11-29)**: the ties of the copies at `tl1`'s three places and at `tl3`'s latches A, B (west column) and C are read at their own places and drawn firm as items beside each `@inst`; the cells keep their `?` ties for the copies in `tl4`, `tl5`, `lc1`, `lc2`, `bc2`, `bc3`, each to be read at its own place. Method (`notes/blocks/tl1.md`, "The load ties, read at their own places"): numbers, not views; `tl1_ua`'s tie by the box's centre, the bar on its north edge and the strip's top line under the box; `tl1_ub`'s by a column profile down the tab 10 px west of the thin metal and a row through the box to the strip; where no thin metal covers the boxes, chip 2's two shots and chip 1's metal shot read them better than the clean shot (trap 28); where the thin metal over the lower unit's node box has its edge line on the stack's join to the column, only the clean shot reads that join (`tl3` run 20). (b), measured, not changed in the cells: the third gate's arm in `tl1_ua` is one poly with the plate's top bar of the unit below, x 2673-2693, 20 px wide where drawn 13 (`tl1` run 9); `tl1_ub`'s node box covers field at x 3724-3734, y 3523-3542 at `tl3`'s latch A (`tl3` run 13); the cell contact on the rail box at the unit's top lies about 13 px south of its drawn place at `tl3`'s latch A, (3662,3292) (`tl3` run 19). `tl1` run 10 offers to close (b) as measured; kept open for a pass that corrects the masters and checks every copy with `tools/sameconn.py`. **`tl4` run 14, `tl5` runs 3-4 (2026-11-29)**: the copies' ties at `tl4`'s latch (y 3906-4390) and at `tl5`'s three latches and two inverters (`tl5_inv`) are read at their own places and drawn firm beside each `@inst`. The cells keep their `?` ties for the copies left: `tl1_ua` / `tl1_ub` in `lc1`, `lc2`, `bc2`; `tl5_inv` in `bc3` (at 2562,12797) and `lc2` (turned). A lead for `bc3`'s copy (`tl5` run 3's reviewer, a control, not a reading): box about (7560-7590, 17654-17679), the tail's west edge line absent on the tongue's rows in both metal shots. At `tl5` thin metal W lies 10 px further west (x 5031-5045) than the mirror of `tl1`'s gives (R35(a)).

R39 (why suspect and status):

> `tl2` (2026-11-18, Tom Seddon): `tla` drew `rcs_cond_inv`'s poly 80 px under R3 and stopped; 70 px on it is the plate of an undrawn load with its own VCC contact under R2 (missed by `tla`, `tl1` and two runs of `tl2`); `tla`'s inverter `rcs_cond` was an input short because a pull-down had been read as a pass transistor (AMB-009). Listing contact candidates on a rail (`tools/tla_contacts.py`) does not work (trap 29) | open. `tla` done (run 12, 2026-11-28: no stub ends under or beside a rail without its continuation, no pass transistor on a `?B`; the row y 3452-3470 is not a second feed of `rcs_b1`'s gate). **But a sweep of views does not find a buried-contact box under a signal metal of ordinary width** (`tla` run 14, found by review round 16): the box with a poly tab on node N of `rcs_n4200`'s unit (3046-3084, 4191-4213), under the 34 px metal `rcs_cond_inv`, was missed by run 12's sweep with every trace outlined, by `tl2` and by five earlier runs, and its north outline was read as the node's top edge; in the metal shots it is a dark ring with a bright centre 8 px wide on the metal. It joins nothing (no net changed); it was found by comparing the unit with the copy of the same build 779 px north, whose box (`rcs_u3425`'s) is in the open. **Added**: for each drawn box-with-tab of a cell, look at the same place in every other unit of that build, also under a metal (`tools/px.py row` through the box against the reference row): `tl3` (the mirror image of the pair, AMB-030), `tl5`, and the units of this build in the middle and right clusters (trap 40). Goes on with `tl1`, `tl3`, `tl4`, `tl5`

R42 (why suspect and status):

> `tl1` (2026-11-18, run 5): `tl1_ua`'s inverter gate was 12 long from the clean shot's bright band and is 21 (fixed at the master); `tl3` (run 7): a 12 x 80 px diffusion strip in such a gap read as a vertical gate **Added 2026-11-19 (`eof` run 7): in an open group of several features beside a rail the clean shot can be inverted as a whole** against the other three shots (edge lines light, plain features and box centres dark), which reads as a 10 px misregistration between the chips and is not one (east of `bd1`'s ground rail, x 13885-13950, y 15625-15700). Test: chip 1's metal shot against chip 2's, and a contact nearby in all four shots. **To re-read with that in mind**: `bd1`'s gate column y 15850-16125 (left undrawn after two passes), `bd2` (rest), and any group left undrawn or drawn `?` because "the chips disagree" in open ground beside a rail. No drawn geometry is known to be wrong from it | open. `bd2` run 3 (2026-11-27): the part of `bd2`'s left column that was undrawn (y 16529-17400) is drawn from numbers in all four shots; no "chips disagree" reading was needed `tla` done (runs 4-5, 2026-11-28): under R1 the box and channel of `rcs_w2` and `tla_w3505` are 44 wide where the rail's width (54-57) was drawn (the diffusion's edge is a line 8-12 px inside the rail's edge line at the gate and VSS rows); the step gate's box under R3 runs on west through the gap to thin E (69 wide), and g1/g2's stack is one diffusion 69 wide with bent bands (same nets).

R61 (how, why and status):

> the flank test: the entering diffusion's own edge on both flanks of the box; if the box's ring lies inside that edge (in line with its inner line or beyond), the box is on the diffusion (controls: `tl4`'s node boxes (4672-4702, 3100-3132) and (4663-4707, 3795-3831)); the entering wire's own edge line fading beside the box's centre rows; where the tail is as narrow as the box, what lies between its last plain row and the centre's first against a tail's free end nearby; and a firm copy of the same build under a thin metal (`tools/findcell.py`, orientations `0,m0,180,m180`; trap 27 for what such a copy protects). One check each (trap 24) | `tl4` runs 13-14 (2026-11-29, Tom Seddon; review rounds 14-15): run 13 first argued an entry from two weak lines between tail and box centre, and the reviewer showed that the same box's south side, which faces field, reads as light; run 14 first took the ring's sliver (4-6 px) for a mark of an entry, and the reviewer showed it on field-facing sides too. A box's sides differ in weight for reasons unrelated to what enters (the north band, where the poly arrives, is the heaviest). No connection is known to be wrong; `tl1`'s inverter tie and two latch ties were looked at again in `tl4`'s reviews through the protected clean shot and stand | open

## 2026-12-10 12:46 UTC  Workflow: `eof` closed, work by region in gate groups, one handoff per session

Matt Godbolt asked the owner whether it was right that "the eof thing is splintering into tiny pieces" after
"130+ iterations". Looked at from the committed record:

- `eof` was never a region. It was made on 2026-11-19, on the owner's word, as four follow tasks that blocked the
  end-of-frame sequence, and on 2026-11-30 took his list of marked joins. A follow task ends on a gate whose
  inputs are the next follow tasks, so the package grew at its edge, across the die: 131 runs, 152 recorded
  review rounds, a claim of 27 rectangles, each run starting cold in a new place.
- `/trace6845` caps a review at five wiring pieces or three small cells of about a dozen transistors, and ended
  a run at its handoff. The cap has a reason (a reviewer checks everything against the photos within about 40 to
  60 images; a misread piece is to be caught before the next is built on it; of the 152 rounds 22 changed a
  connection), but ten of the last 24 runs were one piece.
- Runs 108-131: 54 transistors in 24 runs of about 40 minutes, 15 of them with no transistor; about 2,195
  dollars for the package in the committed cost reports, 930 of it review; 24 handoff files waiting for one
  coordinator pass, each status line replacing the one before.
- The package's own Not done list said nothing bounded was left of the owner's list: what the runs were taking
  was the undrawn logic of `bc1` to `bc4`, one wire at a time under `eof`'s name.

Changed, on the owner's word ("yes, apply the handoffs and make changes 1 to 3"):

1. **`eof` is closed as a tracing package.** Its Queue row says so and names where each thing it left has gone:
   `bc1` (continue), group (1); `bc2`, `bc3`, `bc4`; `larr` (continue), group (1) (row rewritten, 7,046 -> about
   1,500 characters; the old row below); `cdp3` (continue); R70 and AMB-075; R41 and R69. `trace/eof.txt` and
   its notes stay. The claim (mattgodbolt) is his to release: step 2 of the command now says so for a closed
   package. The Queue's order is as it was, so with `eof` closed the first open row is `mra` (continue).
2. **Work by region, a gate group at a time.** `/trace6845` step 5: the normal piece in random logic is every
   unit between two rails or one column of a block, surveyed once (`tools/undrawn.py`, `tools/railprof.py`) and
   drawn whole before the review, up to about 30 transistors; a wire that leaves the group ends as a port.
   Step 6: a group of more than about a dozen transistors has its full review in two halves, two reviewers at
   once with a budget each, counted as one round with one verdict line (the gate's test is unchanged). A cell
   master that will be placed as copies is still reviewed before the copies. Smaller pieces are batched as
   before. Step 2 skips rows that are done or closed and allows a survey where a row asks for one.
3. **One handoff per session.** Step 7: after a merge the run goes on with the next piece (an agent: one group
   or up to three batches). Step 8: the handoff is a running file, sent once with `tools/claim.py done` when the
   tracer stops. Batches still pass the gate and reach main one by one.

The same in `notes/workflow.md` (steps 6 and 7), `CLAUDE.md` (steps 5 and 6; a standing rule) and the guide's
section 12 (compact after a merge). No tool's behaviour changed; `tools/undrawn.py` came with the handoff pass.

Expected, not measured: fewer cold starts, fewer reviews for the same transistors, and wires inside a group
closing themselves instead of becoming ports. The risk is rework: at one round in seven finding a wrong
connection, a larger piece will more often have something built on a misread. To be judged from
`notes/progress.tsv` and the cost reports after the first groups.

Not changed, the owner's to decide: whether the switch-level simulation starts on what is drawn before the
Re-read list is worked off (it would rank the open ends; the standing rule says the list first).

Coverage after the row changes: 74.9% traced, 99.9% in some package region, 0.4% untraced and in no Queue row
(unchanged).

The row cut down, as it stood (history, moved here):

`larr` (continue):

> what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): x 3900-4720 of the row (two passes gave no consistent circuit: the reload path), left-column cells, bit numbering (MA8 and MA9 lines reach the left column, rows not fixed), the 9 upper rows. **Next for the vertical logic**: the left column beside the nine upper rows (x 2480-2860, y 6700-10900) and those rows: the strobe `clk_tl` of the step logic ends at (2552,7872) beside upper row 2. See `notes/blocks/larr.md`, Not done From `bl0` (2026-11-20): two cells of the left column are drawn by `bl0` (x 2405-2876, y 14090-14770: the NOR `bl0_w14308` on `larr_l0_g0` and `lpstb_nres`, the pull-down it gates on `larr_l0_g1`, the inverter that makes `larr_cin_s7`); `larr_l0_g0` leaves its contact (2893,14114) west as a **diffusion** wire y 14105-14122; the band y 14425-14447 of Gap 1 is `lpstb_nres`'s poly; the rails are vss x 2605-2655 and vcc x 2783-2832 as further north. Open there: the pull-ups of `larr_l0_g0` and `larr_l0_g1`; a poly row y 14165-14182 from a pad (2567,14177); a pad (2708,14077) just north of the diffusion wire; a thin metal x 2688-2712 south from a pad (2700,14785) (it carries `rst_ma` from a pad (2700,15995)); re-read item R50 for the gaps' other bands From `bl0` runs 7-11 (2026-11-20): **seven wires enter the array from the east at x 4780**: six **diffusion** wires at y 15362-15382, 15841-15856, 16493-16508, 16970-16985, 17447-17461, 17924-17938 (`cdp3_cw_c7`, `cdp3_cw_c6`, `cdp3_cw_c5`, `cdp3_cw_c4`, `cdp3_cw_c3`, `cdp3_cw_c2`: the six through lines of `lc3`, about 478 px apart, believed one per row of the lower part) and `mac7`'s poly row y 15033-15053. `rst_ma` (= NOT `rst_n`) is drawn across Gap 2 (a poly row from the pad (4868,16086), no transistor) to a pad (2700,15999) on the thin metal x 2690-2710 between the left column's rails: **that thin metal is the next thing to read** (believed `mal`'s force line, the unconnected `mal_frc_m#` pads: a tab to `rst_ma`'s pad (2728,15583) is seen at y 15575-15581; `follow.py` passes it from y 15960 to 14782, `tl5_tracks.py v 2697 14700 18700` fails on long stretches where the metal is about 8 px wide, y 15852-15900 reads at bare-ground level in chip 2 and the metal runs over a diffusion strip of its own width at y 15845-15895: views at 6x, with the left column's cell). The pull-ups of `larr_l0_g0` and `larr_l0_g1` are still not found **From `bl0` run 12 (2026-11-20)**: six more poly rows arrive at x 4780, one into each of the array's six lower rows (y 15522, 15999, 16649, 17126, 17603, 18081; `mac8`..`mac13`, ports P; each 150 px south of that row's `lc3` diffusion wire; believed `mac8`..`mac13`): to be followed into the rows. **From `busl` run 14 (2026-11-21)**: those six rows are `mac8` (y 15522)..`mac13` (y 18081), firm; with `mac0`..`mac7` on the eight rows above, the array's fourteen rows carry the fourteen lines compared with R15 and R14. No drawn end drives `cdp3_g_c#` (only R14's comparator gates and row D's latch inputs load them): **their driver is expected in the array's rows; find it** (believed, not traced: the rows are the memory address). **From `busl` run 16 (2026-11-21)**: a thin track on the east boundary, not in any trace: the track x 4736 from the north (seen from y 11600) ends on a pad (4737,14160) with a poly west into the array; a metal from the pad runs 40 px east and south on x 4780 to about (4780,17190) (follower; candidates for its end (4779,15224), (4778,15380), (4780,15482), not read); it crosses `busl`'s row y 14202 and `bl0`'s row y 14436 (no ring at 3x). And the VSS foot x 4645-4698 south of y 10700 (`busl` draws `lc3`'s west rail's foot to there). **From `eof` runs 37-48 (2026-11-21)**: the thin track x 4780 and the track x 4736 on the east boundary are `eof_w15998` / `eof_w16218` (drawn by `eof`), one line into every row (fourteen pads, y 11292 .. 17885). **Most of the east column x 3874-4720 of the fourteen lower rows is drawn by `eof`**: the line's pass transistor (cell `eof_ld`), the two-way selector (`eof_mx`, with its select lines `eof_ga` x 4510-4527 and `eof_gb` x 4338-4354 the full height of the array), two depletion loads on rail G = `vcc` (`eof_ol`), their pull-downs on rail F = `vss` (`eof_pd`), an inverter of line Y (`eof_yi`) and a pull-down on Y (`eof_yg`, gate line `mac_clr_y` x 3957). **Line H is the compared line of the row above** (eleven rows firm: `larr_h_s#` aliased to `cdp4_bus_s#` / `cdp3_g_c#`); H3 ends on the foot of a poly column x 4152-4164, not at x 4277. In the Ambiguities, line H's candidate (b) (H tied to VSS under rail E) would ground eleven compared lines: keep (a). Left of the column: the knot at rail F's fifth ring (4012,11872), the strip west from the strap's south box (to Z?), `eof_nbox_s#`, the three gap rows' west rows (ports (4095, 14375-14393), (4096, 16023-16041), (4096, 18105-18123)) and gap 1 under rail E; Vm6 has a second pad at about (3912,18070) and its end pad at about (3915,18208). The channel below the array (x 4290-6200, y 18130-18480) is drawn by no one but for `eof_ga`, `eof_gb` and `mac_clr_y`'s foot. **From `busl` runs 17-18 (2026-11-24)**: `busl`'s Not done list still hands this row the thin track x 4736 / x 4780 from the pad (4737,14160) (drawn since as `eof_w15998` by `eof` runs 37-43; check what is left against `notes/blocks/eof.md`) and the run-16 list's item 5 (the west rail's foot, the rows west of x 4780). **Seen by `bd1`'s audit of `trunks` (2026-11-27, not reviewed)**: a thin metal x 2453-2465 from y 8549 to past y 12598, 35 px west of `ck_out`'s left-edge trunk, drawn by no package. **From `tla` runs 4 and 12 (2026-11-28)**: the driver of `clk_tl` at (2615,7908), beside upper row 2, is drawn in `trace/tla.txt` (a rail gate 66 wide with a second part west of its rail, R23; its input pad (2500,7910) on `ck_out`'s trunk joined as drawn, R11); the thin metal between the two rails at x ~2685-2710, y 7820-8020 that no file draws is the left column's ground; rail gates of the same build beside the upper rows (x 2600-2652, y 7800-8000 and on), if drawn as rail gates, are to be read with R23's test. **From `tl1` runs 6-8 (2026-11-29)**: the left column's thin metal on the track x 2690-2705 is the MA force line `rst_ma` = NOT `rst_n`, drawn by `tl1` from a pad (2697,7780) to its end (2699,18731) with a detour at x 2279-2292, y 13852-14785 (not the left column's ground, as the `tla` item above had it). Undrawn by any package (`notes/blocks/larr.md`, Corrections of this date): a small unit east of the line 267-317 px south of each MA copy's force pad (north of it for m11-m13), x 2664-2760, fourteen places; at y 10300-10380 and 11540-11640 nothing but the line is drawn; four thin metals across the detour's rows (x 2320-2465 at y 13850, two at y 14785); the wide rail x 2608-2658 at y 13850 (`bl0` draws it from y 14560) and its L-shaped arm y 18777-18822 below MA13.

## 2026-12-10 16:34 UTC  Refresh

The twenty-second refresh (run by an agent the coordinating session started, on Fable 5.2; coordination, no tracing),
the first since 2026-12-01 21:56 UTC: it takes in `eof` runs 87-131, `tl5` run 7 and `mra` run 7. Active claim: `eof`
(mattgodbolt; the package is closed, the claim his to release). **One handoff waits and was not applied here**:
`handoffs/mra-20261210-155809-8da8eec.md` (the coordinator's follow-up; only its request "for the refresh", the
`_mb` names, was taken). Nothing was pushed by anyone else while it ran: every push was a fast-forward.

Renames, in four commits, each checked with `tools/names.py compare` against a snapshot taken before the first (16
nets renamed in all, only names changed; `tools/unsure.py --equations` before and after is the same file). Before each
rename the sentences that named two names of one net were reworded so that none reads "A is A" (the old wire is
described: "the wire `bc2` called w15565", "the bus line y 17866", "the pass-gate line of `c4l`", "the latch's
clocked clear line"). Old names are under the glossary's Former names.

- The counter cell's node b, vss in all 28 bits by the buried contact of its poly's leg (`mra` run 7, G5): the label `{}_mb` of cell `mra_col4` and the 28 `@alias vss <bit>_mb` lines are taken out of `trace/mra.txt` (`hc0_mb`..`hc7_mb`, `rc0_mb`..`rc6_mb`, `hsw0_mb`..`hsw3_mb`, `sl0_mb`..`sl4_mb`, `c4l0_mb`..`c4l3_mb` -> vss).
- The reset copy `rst_c` (`eof` runs 98, 99, 108; firm, no uncertain item): `bc2_w15565` -> `rst_c`, `eof_w13913` -> `rst_c`, `eof_w13436` -> `rst_c`, `c4l_gab` -> `rst_c`, `tc2_sr_c` -> `rst_c`.
- The bottom-centre logic (`eof` runs 106-127; the two decode lines and `bc1_g6_in` firm since the `?M` of runs 128-129 were re-read): `bc2_m15997` -> `eof_w16040`, `bc2_w15432` -> `eof_w16040`, `eof_w17866` -> `eof_w16040`, `bc2_m16130` -> `lc2_w8907`, `eof_w16259` -> `lc2_w8907`, `bc2_m15867` -> `eof_w17000`, `bc2_p15781` -> `eof_w16560`, `eof_w16604` -> `ck_out`, `eof_w17040` -> `bc1_g6_in`, `eof_w17207` -> `bc1_dec01_n`, `eof_w17212` -> `bc1_dec10_n`.
- Two matches at the latches they feed, and `tr1`'s row (`eof` runs 88, 93, 101, 105, 124): `bc2_w15388` -> `rc_eq_r6`, `cdp1_lw1` -> `hsw_eq_r3`, `tr1_w12135` -> `c4l_l3`, `eof_w12872` -> `tr1_w12220`, `eof_w13088` -> `tr1_w12220`, `eof_w13133` -> `tr1_w12090`, `eof_w14953` -> `tl4_w5068`.

Glossary: the row of `*_mb` is folded into `*_m`'s; the rows that were headed by a renamed name are headed by the
net's name with its place ("`rst_c` (in `tr1`'s row)", "`rst_c` (at `tc2`'s latch)", "`hsw_eq_r3` (at `tc2`'s
latch)", "`ck_out` (at the fourth latch)", "`lc2_w8907` (at the third latch)", "`eof_w16560` (at `bc2`'s NOR)",
"`tl4_w5068` (in the top-right logic's row)", "`tr1_w12220` / `tr1_w12090` (at `tr1`'s cell 2)"); the rows
`bc2_m#` and the pattern `cdp1_lw#` are removed (no net left under them); the row of the pass-gate lines is
`sl_gab`'s alone. Three lines of the glossary carry the words "old name" or "former name" and are passed over by
`tools/rename.py`: they were renamed by hand. The Corrections paragraphs on the 4-bit counter's pass-gate line in the
notes of `tcw`, `ur`, `tl3`, `tl4`, `tl5` and three sentences of `notes/operation.md` said "`_m` and `_mb` are joined
only in reset" and say that the reset pulls `_m` to vss (the handoff's correction, made where the sentence was
reworded anyway; the same sentence in `notes/blocks/eof.md` (run 81), `notes/blocks/wl.md` and the glossary's row of
`rst_cnt` is left for the handoff pass).

**Left unrenamed on purpose**, each for a reason:

- **`rst_b` and `rst_b` (with `rst_b`), which the handoff pass of 12:40 UTC listed for this refresh.**
  `names.py candidates` has the net in section 2 (the command's rule: never section 2). `tools/unsure.py` shows why
  and how far: the three names `rst_b`, `rst_b`, `rst_b` are in one piece without the uncertain items, and only
  `cdp2_w6845s` (behind `cdp2`'s `?M`) is in another. So the join the runs found is firm and the tool's list is
  coarser than the pieces; an earlier refresh (2026-11-30) left two names of one firm piece for the same reason.
  **For the owner**: whether names that share a firm piece are consolidated when the net has an uncertain branch
  elsewhere (then also `tc1_ns3` with `tc1_ns3`, `eof_w14566` (old name) with `tc1_o4020`, `tc1_m7056` with `tc1_m7056`,
  and the older `clk_p`, `cdp1_b#_b`, `cdp2_trk_s#`, `lc2_w9125` / `lc2_w9125`, `lc1_w7170`'s three, `r9_b0_q` /
  `r9_b0_m6`), and `names.py candidates` changed to judge by piece.
- `eof_w17517` (old name) (with `bc1_dec00_n`: three `?M` over boxes as wide as the metal between them), `r10_b6_q` (with
  `tc2_sr_s`: AMB-075), `eof_w16432` / `h_eq_r0half_q_n` and the rest of section 2 (28 nets; 27 at the last refresh).
- The template pin names and kept aliases, as before (`ar#_q`, `d#_in`, `hc#_tab`, `rc#_tab`, `cdp4_n_s#`,
  `eof_mx*_s#`, `larr_h_s#`, `cdp4_a_s#`, `cdp1_fx_b`, `cdp1_fy_b`, `bc2_w17127`, `larr_cin_s10`), the supply
  aliases `areg_rail_r` and `eof_r14900`, and the single-name latch outputs no run has named (`lc1_w7990`,
  `tl3_w3373`, `tl5_w3680`: still the owner's to say).

**Catch-up for branches in flight** (`eof`, any other): after merging main, run (pairs: old -> new) `tools/rename.py bc2_w15565 rst_c eof_w13913 rst_c eof_w13436 rst_c c4l_gab rst_c tc2_sr_c rst_c bc2_m15867 eof_w17000 bc2_m15997 eof_w16040 bc2_w15432 eof_w16040 eof_w17866 eof_w16040 bc2_m16130 lc2_w8907 eof_w16259 lc2_w8907 bc2_p15781 eof_w16560 eof_w16604 ck_out eof_w17040 bc1_g6_in eof_w17207 bc1_dec01_n eof_w17212 bc1_dec10_n bc2_w15388 rc_eq_r6 cdp1_lw1 hsw_eq_r3 tr1_w12135 c4l_l3 eof_w12872 tr1_w12220 eof_w13088 tr1_w12220 eof_w13133 tr1_w12090 eof_w14953 tl4_w5068` (-> the nets above),
then check that no `@alias` line aliases a name to itself, drop any label `<bit>_mb` and any `@alias vss <bit>_mb`
line the branch still has, and take this journal's, the master list's and the glossary's rename records from main as
they stand. A branch older than 2026-12-01 runs the commands of the entry of 2026-12-01 21:56 UTC first.

`notes/operation.md`: header (2026-12-10; 2,474 nets, 5,101 transistors; twenty-second refresh); **1,203 of 1,538
equations firm** (1,169 of 1,497 at the last refresh). Against that refresh's equations (extracted again from a4632880
in a temporary worktree, the renames applied to them): 42 are new (5 firm: `vsync_drv_in` = NOT `eof_w14708`,
`hsync_drv_in` and its inverse, `wl_h0` = NOT `tc2_sr_q`, `eof_w15988`), one is gone under its name (`r10_b6_q`,
now `tc2_sr_s`), 30 changed from marked to firm (the 28 copies of `_d` = NOT `_m_n` and `hc_lo4_set`, `mra` run 7;
`eof_w17345`), none stopped being firm, and the 28 copies of `_nx_g` say more (one more path to vss, the master
clock AND the reset line; firm). The rows on those were written on the branches; the equations cited in what this
refresh changed were checked against `tools/unsure.py --equations`. Changed by the refresh:

- **The two corrections the entry of 2026-12-02 left for it.** `tl4_w4068` is high for the one clock of the late
  step pulse and low at rest and in reset (the page had it the other way round); checked again here from the printed
  equations (at rest and in reset `rst_lat` is high, so latch B's `lc1_w7733` is high, latch D's `lc1_w7040` low,
  `tl3_w3982` low, latch C's `lc2_w8822` high; not simulated). With it: `tl4`'s latch is open only during the late
  step pulse, and `rcs_bc3460` can be high only during it. And `tl4_w4025` = NOT `tl4_w5068` (firm) is no longer
  listed as open. The same backwards sentence was looked for in the glossary and in the notes of `eof`, `tl4`, `tl5`,
  `lc1`, `lc2`, `tl1` and not found.
- "Not established at all": VSYNC's wires are drawn from R7's match to the pre-driver (it said "only a first step
  is traced"); DISPTMG's three terms each end on a latch pair and one decode line of R8's bits 5,4; of the six
  decode lines all are followed to what they gate (it said only `bc1_dec01_n`).
- The counter cell: the open question on reset and the two rows that name the line of `rst_cnt` say that the pass
  transistor pulls `_m` to vss. `eof_w17345` is firm. Closing ranges: AMB-001 to AMB-075, R1-R70 (R71 is the `mra`
  handoff's proposal, not yet in the list).

`out/` rebuilt: 2,474 nets, 5,101 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,171 floor-plan blocks (299 labels in place, 872 numbered). Three route lines of `floorplan.d/eof.txt` whose
labels held a renamed name are reworded. Crops of the bottom-centre logic and of the band round the HSYNC latch
(`cache/scratch/refresh/fp22_bc.png`, `fp22_tc2.png`) show no misplaced block. Coverage: 74.9% traced; in some
package region 99.9%; untraced and in no Queue row 0.4%. `tools/signals.py`: 2,119 named nets, 0 not in the
glossary; `tools/signals.py --docs`: no former names in the documents. `tools/ports.py`: 807 meetings, 545 ports
without a partner (as before). The cost report was regenerated.

**Progress line** (`tools/progress.py --append`, `notes/progress.tsv`), the handoff pass's and this pass's:

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-12-10 12:43  aafd1c25  5101         2502  0       0         1174  1538       1018       96         57        63            70       33          40     0         9234
2026-12-10 16:34  30b4d52e  5101         2474  0       0         1203  1538       931        96         57        63            70       32          40     1         9290
```

What moved between the two is `mra` run 7 (28 nets fewer: node b is vss; 29 more firm equations, 87 fewer uncertain items), not
the refresh, which changes names and the page.

**Not done, for the owner:**

- The `mra` handoff (above): its status line, R71, the note on AMB-002, the corrections to `eof.md`, `wl.md` and
  the glossary's row of `rst_cnt`.
- The question on names that share a firm piece (`rst_b` / `rst_b` / `rst_b` first).
- **Old run texts were not all read.** Where an older text uses the pass-gate line's former label for "the line
  that has no driver", or a former label of `bc2` for a wire "not yet followed", it now reads the net's name; the
  Corrections sections of the blocks say which is which. The journal's own lines before today were renamed by the
  tool as always (lines with a rename arrow are kept).
- The master list's `rename` row is about 1,200 characters (the renames listed pair by pair); rows touched by the
  renames were not cut.

Commits: 9ebb9abf (`_mb`), 68b81cce (`rst_c`), 21d32117 (the bottom-centre logic), a620c736 (the matches and
`tr1`'s row), 10a83503 (the rename row), aae42ebc (`operation.md`), 30b4d52e (`out/`, cost report), and this entry
with `notes/progress.tsv`.

## 2026-12-10 16:47 UTC  Handoff: `mra` run 7, the counter cell's node b is vss

One handoff file, applied on the owner's word ("process the mra handoff when it's done", after the refresh of 16:34
UTC; coordinator on Claude Fable 5.2, no tracing): `mra` run 7 (the owner's own session, 2026-12-10, merged 8da8eecc,
claim released). The refresh had already taken the handoff's request "for the refresh" (the 28 names `<bit>_mb`
retired) and reworded the sentence on the 4-bit counter's pass-gate line in five blocks' notes and in
`notes/operation.md`; this pass does the rest.

Full extraction on main, unchanged by the pass: **2,474 nets, 5,101 transistors, 0 errors, 0 warnings**; 1,203 of
1,538 equations firm; 931 uncertain items; 0 names outside the glossary, no former name in the documents. Spot check
(a look at the drawing, not a second review): the tie box of node b at two copies that are not the master, a row of
the horizontal counter (12776-12804 x 14412-14433) and a row of `ur`'s copies (3968-3996 x 8428-8449), metal shot
and clean shot at 6x with the trace outlined (`cache/scratch/refresh/hmra7_tie_hc.png`, `hmra7_tie_ur.png`): in
both the drawn box lies on a closed dark-outlined box at the east end of the vss tongue, and the leg of the cell's
poly comes down onto its east line.

What the run establishes (from the tracer's notes; nothing simulated):

- `_d` = NOT `_m_n` is firm in all 28 copies (the load's tie and the neck of `_d` across the gap between the two
  rails; the second channel of the pull-down under its gate's left leg); `hc_lo4_set`'s load is firm (28/51).
- The two pieces of the thin line x 12767-12782 in rows r11-r18 float: free top ends, feet on field, no contact.
  The bright spot on the line at each row's foot is the line over an east tongue of the row's vss box.
- **Node b of the counter cell (`_mb`) is vss**, found by the run's review (round 4) and confirmed by its fix check
  (round 5): the leg of its poly, a free leg over field since the fourth run (2026-11-15), ends in a buried contact
  on that tongue (`B 12775,10335:12803,10356` in `mra_col3`; notes "Run 7", G5). So the transistor the reset line
  gates joins `_m` to vss, the master's feedback device has its gate on vss like the slave's hold device, and
  `_nx_g` = NOT(`_nx_n` | L3 | (master clock AND reset line)). The tie is drawn firm on the cell's standard for
  ties; the overlap inside the box is seen at no tie of the cell, and round 4's reviewer called it not proven
  (round 5's read all 28 copies against a control and would make it firm). Recorded under AMB-002, not as an entry
  of its own.

Applied:

- **Master list**: the Queue row `mra` (continue) carries the handoff's status line (cut to the row's length). R63:
  the thin line's two pieces in rows r11-r18 are read and float; the stretch over each row's `mgate` box is still
  not re-read for any of the line's four pieces. **R71 is new**: poly legs and stubs drawn as ending free beside the
  end of a diffusion, the arrays first (`mra`'s sections of runs 1-4, `ur`, `larr`, `cdp1`-`cdp4`, `rdp2`,
  `rdp3`).
- **Tracing guide**: trap 42 is new (a poly that ends beside the end of a diffusion with one dark band of 8-10 px
  between is a tie until field is seen in the band).
- **Ambiguities**: AMB-002 has an update of this date (its point (a), which turned on `_mb` being an isolated node
  outside reset, is superseded; the master's feedback device and the slave's hold device are one build with the gate
  on vss, and whether they conduct is the one question for both). AMB-017 (resolved): its sentence on the pass
  transistor names node b as vss, and a dated line answers both questions of `eof`'s Ambiguity 266 (node b; the
  4-bit counter's line in `ur` is `rst_c`, the same signal two inverters earlier, the 5-bit counter's is
  `rst_b`). AMB-074 unchanged.
- **Other blocks' notes**, corrected where they stand: `eof` (run 81's equations and three more sentences; the
  old list item on "what `mb` does outside reset" is marked answered), `wl`, `ur` (a sentence the renames had
  left reading "whether `rst_c` is that net too"), `ral`, `lc2`, `tl3`, `busl`: "the pass transistor between
  `_m` and `_mb`" is the reset transistor between `_m` and vss. Left as written: `ral`'s and `busl`'s
  sentences that quote the old title of AMB-017, and the heading of AMB-017 itself.
- **Glossary**: the row of `rst_cnt` (its loads are the reset transistors, each between `_m` and vss; the lines of
  the same kind in the left array are other nets) and its former name's row.
- `notes/operation.md`: the closing range of the Re-read list is R1-R71. The rest was written on the branch and by
  the refresh.
- Floor plan: no change (`floorplan.d/mra.txt` still describes the cell's column with "second ck_b gate a -> b":
  the package's own file, to be corrected at its next run). Ports: unchanged. `out/` rebuilt: no file changed
  (the refresh's build already held run 7). Coverage as at the refresh: 74.9% traced, 99.9% in some package region,
  untraced and in no Queue row 0.4%.

**Progress line** (`tools/progress.py --append`, `notes/progress.tsv`):

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-12-10 16:34  30b4d52e  5101         2474  0       0         1203  1538       931        96         57        63            70       32          40     1         9290
2026-12-10 16:48  8a0aa2dc  5101         2474  0       0         1203  1538       931        96         57        64            71       32          40     0         9290
```

Only the Re-read list moved (R71 added) and the handoff is gone; the run's own numbers were in the refresh's line.

**Not done, for the owner:** the refresh's two open points stand (names that share a firm piece, `rst_b` /
`rst_b` / `rst_b` first; the `rename` row's length). The Queue row `mra` is about 740 characters.


## 2026-12-17 21:43 UTC  25 handoffs applied: `mra` runs 8-13, `ur` runs 2-6, `lc1`-`lc3`, `amr`, `rdp1`, `cdp1`-`cdp3`, `bc3`

Coordinator pass (Tom Seddon's session, at the owner's request; `/refresh6845` was asked for too and stops at its step 0: richtw1 took the
lock, the claim `rename`, at 21:32 UTC, while this pass ran, so no names changed here; see the end). Handoffs from Tom Seddon (2026-12-11/12: `mra` runs 8-13
merged 1fbf686 to e6a1a8c, `ur` runs 2-6 84348a4 to 95207e9, `lc1` runs 3-4, `lc2` runs 11-13, `lc3` run 3, `amr` runs 2-4)
and Matt Godbolt (2026-12-17: `rdp1` run 2 6d6cac8, `cdp3` c896c8b, `cdp2` f23f9ed, `cdp1` 5746470, `bc3` 2279ab0). All claims
released; none is held. Checked: full extraction (no `TRACE`) 2,516 nets, 5,240 transistors, 0 errors, 0 warnings; `unsure.py`
728 uncertain items, 63 nets joined only through them; `signals.py` 0 names outside the glossary, 0 open joins; overlays with every
trace outlined at `bc3`'s gate column (7480-7960 x 15900-17540), `cdp3`'s latch (7700-8320 x 8250-9300), `amr`'s band (11380-13080
x 6380-6620), `cdp1`'s slices s3-s4 (8300-9600 x 5100-5750) and `ur`'s pull-down column (4080-4580 x 8640-11060), in the metal and
clean shots: every drawn feature on its own. The one yellow metal in `cdp1`'s view is `rde`'s `?M` of AMB-019, not `cdp1`'s.

What the runs establish (from the tracers' notes and reviews; nothing simulated):

- **The counters are done** as far as the photos go (`mra`, `ur`): all five carry-ins are a constant 1, each a depletion load with
  nothing else on it (`rc_ci` = `hc_ci` = `rc_ci`, `c4l_ci`, `larr_cin_s0`, the last shared by `sl0` and `larr`'s row s0); line A's
  top piece, the input of `wl`'s inverter I1, is `rc0_q_buf` (an arm at the top of row r10; R8); `_q_buf`'s poly east of the rail
  is a stub in all 28 copies; `ur`'s scan line counter has five reset pull-downs on `sl#_q`, gated by `rst_b` (= `rst_b`), that the
  cell does not carry (x 4245-4500, y 8656-10950). The one `?` item left is load 2's tie (AMB-074; no other copy of the build exists).
- **Bus lines B and C of the channel below `mra`'s row r3 step one track under the vss rail**: `r4_b0_q` was `r4_b0_q`, and the
  wire that the refresh of 2026-11-24 named `ck_a` from the counters to the top-centre logic is `r7_b0_q`. So `tc1_o4280` =
  NOT `r7_b0_q`, `tc1_o2950` = NOT `r4_b0_q`, and neither bus line has a driver in the trace (row `rdp2` (continue)).
- `regs`'s firm contact of `wr_r12` (11378,12297) and its `?C` of `wr_r14` lay on the tie boxes of two loads nobody had drawn
  (`mra` run 8): removed; the "undrawn structure" of AMB-040 is the loads of `rc_ci` and `rc_lo4_set`.
- `r3_hi_zero`, the select of the step logic's selector, = NOR(`r3_b4_q`..`r3_b7_q`), firm (`amr` run 2): R3's high nibble is zero,
  so the selector passes `c4l3_co` then (the data sheet's "0 means 16", believed). `amr_eq_r3` firm.
- The left-centre logic (`lc1`-`lc3`) is drawn with no `?` item in its files; the path to `lc_step` is firm. `r10_b5_q` (= `r10_b5_q`),
  the select of the ripple counter's output, is R10's bit 5 and `r10_b6_q` R10's bit 6 (`cdp2`).
- The central datapath is done: `cdp1` (R8, R9 and its comparator, R11's comparator with the row address, `cdp2_w7128` high while
  RA <= R11; `r8_b0_q_n` = NOT `r8_b0_q`, `tc1_w1` = NOR(`r8_b0_q_n`, `r8_b1_q`)); `cdp2` (R10, R11, R10's comparator, the cursor raster
  latch `tc2_r5718`); `cdp3` (R12-R14, the cursor match NAND **and the latch that holds it**: AMB-047 resolved, `cur_eq_q_n` = its
  inverse output, which `bc2_w15739` takes). R68: `cdp2`'s slice s3 track b was drawn where there is open poly, which had put data
  bit 7 on a comparator input (corrected by `cdp3`, 3e2c6b13: it is `rax_o4`).
- **`tc2_sr_s`, the HSYNC latch's set line, is the R2 match `h_eq_r2`** (`cdp2`; R70 done, AMB-075 resolved): none of the twelve copies
  of the cell has the long contact. The join is marked by two `?M` stretches of `cdp2`'s.
- `bc3`: the light pen synchroniser, three latches clocked by `ck_out` from `lp_flag` (the light pen flag), whose last output
  `lp_q3` clears the flag; 31 transistors and a capacitor, firm. `bc1`'s group (1) is done with it.
- `rdp1`: done; two capacitor devices of `cap18`'s build on `h_eq_r0half` and `h_eq_r1`; four more copies are undrawn.

Applied:

- **Master list**: first-table rows `cdp1`, `mra`, `ur`, `rdp1`, `cdp2`, `cdp3`, `bc1` replaced by the handoffs' status lines. Queue
  rows `mra`, `ur`, `rdp1`, `cdp1`-`cdp3` (continue) and `lc1`-`lc3` marked done; `amr`'s row is now `amr` (continue), **the supply
  strip x 11400-13350, y 6600-6850** between `amr` and `mra` (seven rails, the VCC metal y 6620-6660, the west part of `rdp1`'s VSS
  plane), which three handoffs said was in no row. `bc2`, `bc3`, `bc4`: `bc3` done. `bc1` (continue): group (1) done. `larr`
  (continue): group (4), the gate group x 4200-4720, y 11040-11260. `rdp2` (continue): the drivers of `r4_b0_q` and `r7_b0_q`.
  `urch` (continue), `bw` (continue) cut to what is left (`bw` takes `wl`'s two undrawn ends). `busb`: the VCC trunk x 12890-12978
  south of y 17100. `bl1`, `padring`: the four undrawn capacitor devices and the VSS band east of x 17200.
- **Re-read list**: R8, R63, R64, R70 done; done in part: R31 (`bc3`), R34 (`ur`, `rdp1`), R35 (`lc1`, four of `lc2`'s six copies,
  `bc3`), R41 (`lc1`, `lc2`, `cdp1`, `mra`), R43 (`lc1`), R44 (`ur`), R46 (`lc1`), R50 (`ur`), R51 (`cdp3`'s cluster), R65
  (`lc1`), R68 (s3-s7), R71 (`mra`, `ur`). **New: R72** (contacts of thin bus metals on boxes of structures nobody had drawn:
  `regs`, `bw`, `busl`, `bust`, `busc`; from `mra` run 8), **R73** (metals in arrays drawn dead or without a contact found;
  `mra` run 9), **R74** (rows drawn straight under a wide rail; `mra` run 12), **R75** (a placed cell's diffusion running on past the
  cell's edge; `ur` run 4), **R76** (`bust`'s two `?P` rows, on which R3 bits 6-7's input names rest; `amr`), **R77** (cells copied
  as text; `rdp1`), **R78** (long rows drawn as poly from a 3x view; `rdp1`), **R79** (load ties guessed at a corner; `cdp2`,
  `cdp1`).
- **Tracing guide**: additions to trap 10 (a row may step exactly one track under a rail), 11 (a metal with no contact in one row
  may have it in another), 39 (red over green under a rail, diffusion 23 against poly 50), 42 (a tie need not show the tail's fade; a
  placed cell's diffusion may run on past its edge); **new traps 43** (cells copied as text keep old marks) **and 44** (a hidden load
  tie is not at the plate's nearest corner because it must be somewhere); section 2: `tools/cdp1_ring.py`, `tools/rdp1_rings.py`,
  `tools/cdp3_gap.py`.
- **Ambiguities**: AMB-047 and AMB-075 resolved; dated updates to AMB-020 (`tc1_o4280` = NOT `r7_b0_q`), AMB-026 (the copies in
  `lc1`, `lc2`, `bc3`), AMB-040 (the structure drawn; no strobe contacts it), AMB-046 (only the 42 px under the rail left), AMB-074
  (`findcell` finds no other copy; the `?B` moved to the corner both readings name).
- **Other blocks' notes**: a dated Corrections section in `regs`, `bw`, `wl`, `fld`, `tc1`, `tc2`, `busl`, `ucz`, `mrach`, `eof`,
  `larr`, `mra`, `tla`, `tl3`, `tl2`, `urch`, `lc1`, `lc2`, `lc3`, `cdp1`, `cdp2`, `ras`, `bc1`, `bc2`, `bl0`, `rdp2`, `rdp3`,
  `shm`, `dbus` (one each, with what the handoffs say is stale in them). Comments corrected in `trace/wl.txt`, `trace/ucz.txt`,
  `trace/amr.txt` (comments only).
- **Ports**: the wire's ports named `ck_a` renamed `r7_b0_q` in `ports.d/busl.txt`, `tl6`, `tc2`, `tcw`, `tc1` (they meet one
  another as before); `tc1_a` -> `r9_b0_q` in `ports.d/tc1.txt`; `busl`'s ports of `busl_y7432`, `lc3_e9756` and `rcs_thin_e` given
  their drivers and directions; `eof`'s ports `lp_q3` and `eof_w15912` removed (drawn to their drivers by `bc3`); `lc2`'s missing
  line for `lc1_w7862` added. `tools/ports.py`: 868 meetings, 528 ports without a partner; `tools/openports.py`: no new open end.
- **Floor plan**: `floorplan.txt`'s "?logic gate cluster beside R14 (untraced)" removed (`floorplan.d/cdp3.txt` has the latch);
  `floorplan.d/cdp2.txt`'s load says R11's comparator. `out/` rebuilt. Coverage: 75.2 % traced, 99.9 % in some package region,
  untraced and in no Queue row 0.3 % (die margin, supply metal and the marking: no red in the picture).

**Progress line** (`tools/progress.py --append`):

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-12-10 16:48  8a0aa2dc  5101         2474  0       0         1203  1538       931        96         57        64            71       32          40     0         9290
2026-12-17 21:42  1673af87  5240         2516  0       0         1393  1584       728        46         33        68            79       25          40     0         9889
```

Open ends down from 96 to 46 and undriven nets from 57 to 33; 190 more firm equations, 203 fewer uncertain items. The Re-read list
grew by eight and lost four.

**Left for the refresh (richtw1's, under way: its lock `rename` is held)**, proposed in the handoffs: `hsw_ci` -> `rc_ci`, `cnt_la_a` ->
`rc0_q_buf` (and `rc0_q_buf_n`), `r4_b0_q` retired (`r4_b0_q`), the strap labels `<bit>_md` / `<bit>_mt` of `mra`'s rows (aliases now;
the cell `mra_link` is `ur`'s too), `larr_cin_s0` -> e.g. `sl_ci`, `rcs_thin_e` -> e.g. `r3_hi_zero`, `busl_x7122` -> `cur_eq_q_n`,
`cdp3_bl_c1` -> `db_b6`, `cdp3_bl_c0` and `cdp3_k_a` -> `db_b7` (`cdp3_k_a` is used only in documents now), `cdp2_trk_s3` -> `rax_o4`,
`lc3_w9299` / `busl_y7432` -> `r10_b5_q`, `lc3_e9756` -> `r10_b6_q` (and R10's and R11's other bits, `cdp2_a_c_s#_q`, `cdp2_a_s#_q`),
`tc2_sr_s` -> `h_eq_r2`, `cdp2_w7128` -> e.g. `ra_le_r11`, `tc1_ns2` -> `r8_b0_n`, `tc1_w1` / `tc1_ns1` -> e.g. `r8_ilace1`, and the light
pen synchroniser's nodes (`lp_flag` the flag, `lp_q1_n` / `lp_q1`, `lp_q2` / `lp_q2_n`, `lp_q3_n` / `lp_q3`) to a
common stem such as `lp_flag`, `lp_q1`..`lp_q3` with `_n`. `notes/operation.md`'s count of firm equations is the refresh's too
(1,393 of 1,584 now).

Not applied, for the owner: `cdp2`'s Queue row says "close it"; it is marked done, kept for its notes. `bc3`'s handoff has a note on
`tools/costs.py`: it books a response to the next commit, so when a run ships another block's file in a commit of its own seconds before its package's files, the work stands under that other block (`bc3`'s tracing is booked to `eof` in `costs/Matt_Godbolt.json`; all on claude-fable-5-2, checked). Proposed: ship the package's own files first, or let `costs.py` take commits a few seconds apart as one. Geometry left in other packages' files, not edited
(listed in their Corrections): `trace/lc2.txt`'s K3 tie box, `trace/urch.txt`'s six tracks, `trace/larr.txt`'s rails A and B, `trace/mra.txt`'s
`mra_thin`, `dbus`'s two boxes at x 16932.

Rows replaced or cut in this pass, as they stood before (history):

| `mra` | 11700-13040 x 7200-17050 | the counters: horizontal (8 bits, rows r11-r18), character row (7 bits, r4-r10), a 4-bit one (r0-r3) | mostly done (run 4, serial; 629 transistors): the bit is a master-slave pair (master on ck_b from `na`, slave on ck_a), outputs and clock lines traced; the three counters have separate clocks (the row counter's come from the west). Left: the toggle network on node `m` (its pull-up, the unresolved cin branch B3/B4, load 1), so the next-state function and the way a counter is cleared are not extracted; the chain link r4 -> r3 (A1); what the line x 12902 (`rst_cnt`) is; the array's top and bottom ends **Run 5 (2026-11-30)**: the next-value network is extracted (`_nx` = `_q` XOR carry-in; the master takes (`_q` XOR carry-in) AND NOT L3; the slave is static); 648 transistors; the line x 12902 is a copy of the reset (`eof` run 81). What is left: Queue row `mra` (continue). |

| `ur` | 2918-4240 x 6543-10924 | upper rows of the left array | mostly done (serial; 252 transistors by instancing): nine copies of the mid-right array's counter bit: a 4-bit and a 5-bit counter sharing one master and one slave clock; their clock generator (a second copy of the row counter's, 16 transistors) with its step input `lc_step` followed to the left-centre logic. Left: the two carry-ins, where the nine outputs go, the 5-bit counter's L3 source (`sl_l3`: the poly from the west of the pad (3757,6410), not followed) and the gab line's source (`rst_c`, driver open; the 4-bit counter's L3 is `c4l_l3`, from `tl3` run 11), the line x 3478. From `tl3` run 11 (R44): `c4l_l3` and `rst_c` corrected in `trace/ur.txt` (a1c5d8b), `sl_l3`'s metal steps at y ~6665-6700 not 6560, the `vcc` line x 3630 has no metal from y 6330 to about 6570 From `tla` run 13 (2026-11-28): `sl_l3`'s source and `c4l3_co`'s load are followed (Queue row `ur` (continue)). From `mra` run 5 (2026-11-30): the nine copies change with the cell (`sl#_nx` = `sl#_q` XOR carry-in, `sl#_q_buf`, `c4l#_q_buf`; 9 transistors more by instancing); Queue row `ur` (continue). |

| `cdp1` | 7600-10850 x 2950-5700 | central datapath, top rows | partial (runs 1, 2; 107 transistors): rows A and C static register bits (6 and 5 cells, columns c2-c7); row B a 5-bit equality comparator, per bit ne = A XOR B with neither input inverted. In one slice the comparator's register-side input is replaced by the output of tc1's island, which takes that register bit as an input. Compare-value lines, bit lines and write lines to the region's edges. Left: rows D and E, the write lines down to a strobe, slice-0 logic |

| `cdp2` | 7600-10850 x 5700-8450 | central datapath | partial (runs 1, 2; 142 transistors): row A five latch bits, row C seven latch bits; rows B1/B2 a 5-bit comparator with a ripple chain between slices (per bit: NOR, XOR, a NAND with the chain input) and a row-long line pulled low per bit, i.e. it yields more than equality; it compares row C's bits with a 5-bit value on per-slice through tracks. What drives the chain input and what the chain output drives meet at one hidden corner (9300,7168) and are not drawn. Left: channels 2 and 3, the strobes beyond x 10895 (row D, the six large cells, is `cdp3`'s row A and is done: `cdp3`, 2026-11-20) |

| `cdp3` | 7600-10850 x 8450-11200 | central datapath | partial (runs 1, 2; 159 transistors): row C (6 bits, columns c2-c7) and row H (8 bits) are static register bits, same circuit as cdp1's, each readable onto bus N through rows E/F and driving a line west; write lines traced to the region's east edge. Row A done (Matt Godbolt, 2026-11-20; 91 transistors): R14's latch row under the comparator of line g with R14 (`cdp4`'s two cells), match line `g_eq_r14`; row I is the top of `cdp4`'s R15 comparator (`cdp4` run 3). West logic (Matt Godbolt, 2026-11-20; 4 transistors): U1 and the clock inverter `clk_lc` = NOT `ck_out`; the bit lines of columns c2-c7 are `db_b5`..`db_b0`. Left: the gate cluster beside row A (AMB-047), and where the output of the NAND of the two match lines goes (extracted onto a bit line through an uncertain box) |

| `rdp1` | 13350-17050 x 5560-8050 | upper right datapath, top rows | mostly done (serial; 284 transistors by instancing): R6's comparator, R7 and its comparator, R5 and R3 (one nibble) with their comparators against the scan line counter and the horizontal sync width counter; strobes and counter lines joined. Left: the routing zone y 6365-6900 in full (R3's data lines, the tops of db_b5/b6, single-bit taps), where sl_eq_r5, hsw_eq_r3 and rc_eq_r7 go, the data lines north of y 5450 |

| `bc1` | 7000-9000 x 14050-16300 | bottom-centre logic, upper left part | partial (run 1; 22 transistors): the strobe driver of cdp4's 6-bit latch row (a 2-input NAND and two strong inverters, with a twin output going back up), a 2-bit decoder with gates for 00, 10 and 01 only, and the six data lines into that latch row (two joined, four drawn part way). Left: the group at x 7190-7860, y 15570-16300 that makes the NAND's two inputs (looks like cross-coupled gates), column B right of x 8560, column A below y 16000, the 13-line bus |

| `mra` (continue) | 11700-13040 x 6850-17050 | the counter bit cell and the mid-right array (`notes/blocks/mra.md`; `tools/brief.py mra`). partial (claim released): run 7 merged 8da8eecc: `_d` = NOT `_m_n` and `hc_lo4_set`'s load firm; **`_mb` is vss** (its poly's leg ends in a buried contact on the row's vss box, so the reset pulls `_m` to vss; notes "Run 7", G5); the thin line's pieces in rows r11-r18 float. Left: load 2's tie (`_q_n`, `_q_buf`; AMB-074), the one `?` item; each counter's carry-in; `_q_buf` east of x 13050; R8, R63, R64; the ports table. Runs 1-4 (2026-11-15): no independent review beyond the items re-read since (R71). `rst_cnt`'s row above r0 ends 630 px from `busl`'s port (11050,7211), across `wl`'s band H4. |

| `ur` (continue) | 2918-4240 x 6543-10924 | **Moved up 2026-11-24 (user: what may touch the logic of the start of the frame's last line goes to the front):** the scan line counter's and the 4-bit counter's carry-ins, `sl_l3`'s source and `rst_c`'s driver: what restarts the scan line count on the last line. what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): the two carry-ins, where the nine outputs go, the 5-bit counter's L3 source (`sl_l3`: the poly from the west of the pad (3757,6410), not followed) and the gab line's source (`rst_c`, driver open; the 4-bit counter's L3 is `c4l_l3`, from `tl3` run 11), the line x 3478. From `tl3` run 11 (R44): `c4l_l3` and `rst_c` corrected in `trace/ur.txt` (a1c5d8b), `sl_l3`'s metal steps at y ~6665-6700 not 6560, the `vcc` line x 3630 has no metal from y 6330 to about 6570. See `notes/blocks/ur.md`, Not done **From `tla` runs 13-14 (2026-11-28/29)**: **`sl_l3`'s source is followed from the west**: the poly row y 6403-6421 from `tla`'s pad (2697,6413) (thin W, the output of the inverter `sl_l3`) runs 860 px east, under the VCC link, a thin vertical metal and a VSS rail without a break or contact, into `ur`'s piece `P 3560,6400:3760,6420`, so `sl_l3` = NOT `rcs_u3288` (marked, AMB-033); that the metal from the pad (3757,6410) is the 5-bit counter's L3 line is `ur`'s survey reading (R44, now first). **The top row's carry out `c4l3_co`** leaves north by a 20 px poly neck from its H1 end blob to a pad (3175,6542) and a thin metal x 3175: it is the selector's first data input in `tla` (`c4l3_co`). Seen, not edited (`trace/ur.txt`, geometry only): the slave clock's column `P 2686,6455 y6580 w=20` lies about 14 px east (poly x 2691-2709); the cell copy's blob `P 3153,6569:3191,6606` is about 8 px generous at its north-west corner; the comment "supply rails (wide; continue north of y 6330" holds for none of the three rails (x 3021 begins at the link from R1, top edge y ~6505; x 3110 at the link from R2, y ~6411; only x 3274 runs on north, drawn about 10 px west of its metal x 3266-3306); `ur` draws none of the chain column's strips (one begins on the top row's blob at y ~6584, followed by `tla` to y 6816, no contact on the blob seen). **From `mra` run 5 (2026-11-30)**: the cell is `mra`'s by `@inst`, so the nine copies change with it (`trace/ur.txt` is unchanged): `sl#_nx` = `sl#_q` XOR carry-in, `sl#_q_buf` and `c4l#_q_buf` exist, the nets called `_rb` are `_q_n`, each hold device is `_q <-> _q_buf`. Row `sl0` is the one copy with no line A (the line x 3478) over the cell: node `_q_buf` lies in the open there. The two carry-ins (the chain poly of `sl0` and `c4l0`) are count enables: their sources say when a step pulse counts and when it only reloads. **From `eof` runs 81 and 83 (2026-11-30)**: `sl_l3` = NOT `rcs_u3288` is firm (thin metal W drawn firm; AMB-033 resolved as read), resting still on this block's reading that the metal from (3757,6410) is the counter's L3 line (R44); the counters' pass-gate lines are copies of the reset: `rst_cnt` in the mid-right counters, `rst_c` for `c4l` (`eof` run 99) and `rst_b` for `sl` (`sl_gab`, run 120); each pulls `_m` to vss (`mra` run 7). Corrections in `notes/blocks/ur.md`. |

| `lc1`-`lc3` | 4400-6450 x 6900-10400, in three parts; and the band above them, 4400-6450 x 6350-6900 (to `lc1`) | **Moved up 2026-11-24 (user: what may touch the logic of the start of the frame's last line goes to the front):** `rst_cnt`'s source side (the row west of the pad (6146,6847)), latch D that makes `lc_step`, and cluster E. left-centre random logic, by part (2026-11-18): **`lc1`** (4400-6450 x 6900-8067) partial (scarybeasts, Chris Evans, runs 1-2 on Fable, pull request #20 merged as d1f70ac; claim released; 24 transistors): the west gate column complete (eight gates: `lc_step` = NOT `lc1_w7040`, a NOR `rst` with its inverse and three inverters of that), each wire drawn to the strip's edge; `lc1_w7040` followed back to cluster E (x 5650-6320, y 7550-8067), where it is the output of latch D's upper unit (`tl1_ub` turned 180 degrees; clear `rst_c` = the column's buffered NOR, enable `ck_out` from the north; marked by the cell's `?` tie); the cluster's inverter `lc1_w7780` = NOT `lc1_w7733`. Believed (from the user): latch D's enable a chip-wide inverted clock (traced 2026-11-20: it is `ck_out` itself, the clock buffer's output), `rst_c` a chip-wide reset. Left: the latch's lower unit (in `lc2`: `@inst tl1_ua 3351,3703 rot=180 o=2662.5,4465`, with the data input), the west half of cluster E, the diagonal bundle's other nine lines and the crossing field, the metals of x 5100-5600, `urch`'s channel west of x 4750. **`lc2`** (4400-6450 x 8067-9233) **done but for its edges** (Matt Godbolt, runs 3-10 on Fable; dp111 runs 1-2; 80 transistors; released): latches B, C, D with their bus field (latch D is the `lc_step` latch, complete: data `lc1_w7780`, clear `rst_c`, which also clears B and C), the inverter of latch C's output onto its thin metal, the inverter and AND-OR-INVERT south of latch B, gate 9 of `lc1`'s column, the staircase lines (`lc1_w7170` = `lc1_w7170`), and **a two-stage ripple counter** in the west gate cluster (x 4440-5450, y 8350-9233: two toggle flip-flops, the second a turned copy `lc2_ff` of the first, clocked by `lc2_w8475` from `lc3` and by stage 1's slave output; held clear while `lc1_w7170` is low, i.e. with `rcs_x1`; stage 2's output `lc2_w9034` gates the AND-OR-INVERT `lc2_w9125` and a pull-down into `lc3`). R31 done for `lc2` (latches B and C reviewed on Fable). Left, at the edges: the wiring at x 4400-4460 (`urch`'s channel; a metal x 4420-4442 with pads (4432,8708), (4432,9186) drawn by neither), the stack south of the cluster and the tracks' and clock's continuations into `lc3`, the notes' Ambiguities 6-17. **`lc3`** partial (dp111; survey on Fable; one inverter pair, 4 transistors, on Opus: R31): everything else in the strip (the survey's inventory). **Now in the end-of-frame lead group** (`eof` (d)): the clock of `lc2`'s counter and its consumers; `lc2`'s ports at y 9233 give the joins (`lc2_w9034`, `lc2_w9079`, `lc2_w9210`, `lc2_w9171`, the rails); `lc3`'s metal x 5626 is latch B's data line, `clk_w` runs north through `lc2` into `lc1`; `lc2_w9125` enters at y 9233 and runs to about y 9540, then east along y 9525-9545 **Handoffs of 2026-11-19, second batch.** **`lc3`** **done but for its edges** (Matt Godbolt, run 2 on Fable; dp111 run 1; 41 transistors; released): two stages of the ripple counter (E4, a turned copy of `lc2_ff`; B0, the same gates folded over both columns, by hand), which with `eof`'s `ff3` (column A, y 9185-9990) has **five stages** in the order B0, W3 (`ff3`), `lc2`'s first, `lc2`'s second, E4; its clock `lc3_w9947` is `lc2`'s through line `lc3_w9947`; the gate pair: **`lc1_w7170` = NOT `rst_c`** (the driver `eof` (f) asked for) and `lc2_w9079` = NOT `r10_b5_q`, so `lc2_w9125` chooses between the counter's fourth and fifth outputs; all the wiring east of them. R31 done for `lc3` (round 5). Left: where the wires at its east and south edges go (`busl`), `r10_b5_q`'s source in `lc1`, the corner west of x 4580 (`urch`, `eof`). **`lc1`**: latch D's enable is the gate line of `tc2`'s latch (`eofw`) and is `ck_out` (`tl4` runs 11-12, 2026-11-20); the pad (6339,7824), its row east and its metal south are drawn by `eofw`; `lc1_w7780`'s row ends on a pad (6815,7778) whose metal goes south (nobody's); the poly at (6450,7812-7832) is another net (`eof`'s gate, row 3) From `eof` run 9 and `busl` run 3 (2026-11-19): **the first through line (x 6299) is `rst_a`** (renamed): in the bottom-centre logic and `bd1` it only feeds gates, so its driver is at or beyond `lc2`'s east edge (6450,8630); `lc2_w9125`'s "metal from the east" at (6450,9798) runs east only to x about 6515 and turns north there on a track x 6514 (followed to y 9532, end not read); it does not touch `rcs_e4`'s metal x 6552-6564 From `eof` runs 10-14 (2026-11-19): of `lc1`'s diagonal bundle, drawn by `eof`: the rows y 7170 (`lpstb_b`), 7214 (`res_b`), 7257 (`rst_a`), 7300 (`tl3_w3982`), 6996 (`bd1_n2`, to `tl5`'s bus poly x 5412), and `rcs_e4`'s by `tla`; left: the rows y 6953 and 7040. `lc2`: latch C's data is `tl3_w3982`, latch D's lower node inverted three times; through lines 1-3 are `rst_a`, `res_b`, `lpstb_b`; the fourth (the ripple counter's clock) comes from `lc3_w9947`. `lc3`: `rst_c`'s driver is found (`rst_c`); `r10_b6_q` and `lc2_w9125` are not followed east of x 6450 (R26) From the handoffs of 2026-11-20, third batch (`tl4`, `cdp3`, `busl` runs 12-13): **the enable of `lc1`'s latch D is the buffered clock** (`tl4`: the metal x 6016 from (6016,6900) is one with `tl6`'s at (6016,6350) and with the clock's net), and **the enable of `lc2`'s latch C, `clk_lc`, is NOT `ck_out`** (`cdp3`'s clock inverter, by a staircase line onto metal B at (6450,8301)). `lc1`: the port `lc1_w7780` (6450,7780) is met: the row ends on a pad with a contact (6819,7780) and the net runs down the left bus field to a pad (7100,15175) (`busl`, piece `ga`); it is not joined to the poly on the same line east of x 6870 (`eof`'s row of `lc1_w7170`). Of the diagonal bundle's other nine lines: the south-west diagonal from `tl5`'s poly x 5368 and its row y 7041 are drawn (`busl`, piece `gd`: `rc_l3`), and `rcs_mv`'s poly column x 6236 through the band above the strip to a pad (6232,6911) (`busl`, piece `fc`); the north-east one (x - y = -1306, in line with `rc_eq_r7`'s poly x 5453; seen as poly for y 6830-6950; the row y 6953 and the pad (6190,6955) lie where it would land) is not followed **From `busl` run 15 (2026-11-21)**: `lc3`'s crossing row 10 (y 9990) runs on east of its port to an end pad (6817,9991): `clk_w` goes down the whole left bus field on the track x 6819 / 6754 and on in `bl0`'s ground (its north end in `lc1`, the metal x 5756 at y 8067, is not identified). In `lc1`'s strip the four poly columns x 6280-6410, y 6350-7300 and the rows y 7171-7300 east of them are drawn by `busl` (pieces `ca`-`cd`). **From `busl` run 16 (2026-11-21)**: in `lc1`'s band the rows y 6953 (with the north-east diagonal) and y 7040 are drawn by `busl` (pieces `ha`, `gd`). New for the band, undrawn: a thin metal along y 6849 from a pad (5668,6846) west over the three diagonals to about x 5339, and the poly row from that pad east to `busl`'s pad (6146,6847) (`rst_b`'s west end; the metal crosses `ha`'s diagonal at (5540,6849), a plain crossing); the poly row west of the pad (6189,6716) (`rst_b`). `lc3`'s two VCC metals are one (a band y 10597-10645 joins their feet). **From `eof` run 43 (2026-11-21)**: the six lines `cdp3_cw_c7` .. `cdp3_cw_c2` each end on a wide pass transistor in rows s8-s13 of the left array, where rows s0-s7 have R13's inverted bits; their sources (east of x 6450, y 9577-9793) are believed R12's six outputs. **From `busl` runs 17-18 (2026-11-24)**: the six rows `cdp3_cw_c7` .. `cdp3_cw_c2` are `cdp3_cw_c7` .. `c2` (drawn from x 6450 to `cdp3` at x 7600; the run-43 belief confirmed: row C's outputs); `lc2_w9125` is `lc2_w9125` (one net, from `lc2_w9125`'s end pad (6514,9535)); `r10_b6_q` is line Q (drawn to x 7600). For `lc1`, undrawn: `r10_b5_q` west of x 6450 (the row y 7431 under `eof`'s `rst_ck` arm and `lc1`'s `ck_out` metal, no contact, to an end pad (5536,7432) whose metal arrives from the west along y 7432), and the rows west of `busl`'s pads (6146,6847) and (6189,6716). **From `busl` run 19 (2026-11-24)**, in priority order: **the row west of the pad (6146,6847) is `rst_cnt`'s source side** (not `rst_b`'s, as run 16 had it: `cdp2`'s row y 6845 was two nets; to the pad (5668,6846) and the thin metal west along y 6849 to about x 5339; AMB-017); the row west of the pad (6189,6716) is `rst_b`'s (`rst_b`). **From `eof` runs 77-80 (2026-11-30)**, the user's priority of that day (the logic at the start of the frame's last scan line): `eof` drew through this group's ground and changed one connection in it. **`lc2`'s contact (5622,8910) is taken out** (commit 4f4b8aa8, `trace/lc2.txt`; the stretch of the thin metal x 5626 over the box is `?M`): the inverter's output is only the ripple counter's clear `lc2_w8907` = NOT `lc1_w7170`, and latch B's data line (the thin metal x 5626 of `lc2` and `lc3`) is `eof_w16213` = NOT `rst_lat`, the latched R0 match outside reset (marked; AMB-060). Drawn in `lc1`'s strip by `eof`: the west half of cluster E (the NOR `ral_stb` = NOR(`lc1_w7733`, `clk_w`), firm; a third rail VSS x 5667-5713), `lc1_w7733`'s row and metal to latch B's output (`lc2`'s open end at (5516,8067)), the thin metal x 5965-5982 through cluster E (`tl4_w4068`, two `?M`; no contact at the candidates (5971,7883), (5973,7856)), latch B's enable from (5560,8067) by the row y 7639-7657 to the metal x 6168 (`clk_lc` = NOT `ck_out`, firm) and that metal north to `tl6`. `clk_w` (the thin metal x 5756 through `lc2` and `lc3`) is the CLK pin through two inverters (run 80). **Left for this group**: `lc2`'s Ambiguity 11 (the row y 8898-8915 into the inverter's output box, `?P`/`?B`: by the build of `lc3_inv` a buried contact; closing it makes `lc2_w8907` firm); `lc3`'s `M 5626,9255 y9520 w=24` drawn plain over its two output boxes (R41: `?M`); every small contact of a thin metal on a box in `trace/lc1.txt`, `lc2.txt`, `lc3.txt` (R65); a port line for `clk_w` at (5756,8067) in `ports.d/lc2.txt`; `lc1_w7170` = NOT `rst_c` (`lc3`'s lower inverter, `eof`'s piece `rc`) was not re-read and nothing calls it in question now; other packages' undrawn ground inside `eof`'s strips (the block's Ambiguities 249, 255). The row west of the pad (6146,6847), `rst_cnt`'s source side, is claimed as `eof` run 81. Corrections in `notes/blocks/lc1.md`, `lc2.md`, `lc3.md`. **From `eof` run 81 (2026-11-30, merged 1348b6cd)**: "`rst_cnt`'s source side (the row west of the pad (6146,6847))" is done: the band's row, the thin metal y 6849 and `lc1`'s metal V5 are drawn in `trace/eof.txt` onto `lc2`'s pad (5127,8080), gate 9's output: **`rst_cnt` = NOT `lc1_w7990`, the reset buffered** (firm; AMB-017 resolved). Gate 9's output metal north of y 8067 (`lc2`'s Not done) is thereby drawn. V5 does not come from the north, as `lc1`'s notes have it: it begins at a plain corner (5341,6849). Left in the band: the row y 6716 west of `busl`'s pad (6189,6716) (`rst_b`), the metal x 5713 north of y 6900 (`rst_c`'s branch), the wide metal x 5887-5930. Corrections in `notes/blocks/lc1.md`, `lc2.md`. |

| `amr` | 11400-13050 x 5250-6450; and the band at the foot of the slices, 11400-13050 x 6450-6600 | **Moved up 2026-11-24 (user: what may touch the logic of the start of the frame's last line goes to the front):** the band at the foot of the slices is the lead to `r3_hi_zero`'s driver, the select of the step cluster's selector. R3's high nibble and its comparator; **the band at the foot of the slices** (added 2026-11-24 from `busl` run 19, which found it in no Queue row): a diffusion band y 6507-6522 from about x 11445 to x 12560 and on, a poly row y 6485-6497 against its north edge, outlined areas south of it at x 11500-11600, 11720-11880, 11890-11990, and a second heavy-outlined box (11544,6520) with a poly from the north (x 11530-11575, y 6455-6500); `r3_hi_zero`'s buried contact (11703,6556) lands on the band, so it is the lead to `r3_hi_zero`'s driver (end-of-frame lead group). Undrawn; `notes/blocks/busl.md`, "After run 19", and `review-19/band_w.png`. The slices: done (dp111, merged 2026-11-17): the slice; the four compared lines are the 4-bit counter `c4l0`..`c4l3` (the VSW counter: believed, from the datasheet), so `amr_eq_r3` = (c4l = R3 bits 4-7); `amr_eq_r3` runs 12,000 px west to `tla`'s selector and is joined there (FIRM). Left: nothing in the block; `bust`'s two `?P` rows (y 4657, 4700) can be made firm (seen end to end by two reviews) **From `tla` run 13 (2026-11-28)**: the selector's other data input is `c4l3_co`, the 4-bit counter's carry out (firm), so by `r3_hi_zero` the selector passes `c4l3_co` or `amr_eq_r3` (believed, not traced: if `c4l` is the VSW counter this is the data sheet's "0 means 16", and `r3_hi_zero` says that R3's high nibble is zero); `r3_hi_zero`'s driver at the band stays the lead. |

| `rdp1` (continue) | 13350-17050 x 5560-8050 | where R5's and R3's matches leave the upper right datapath (moved up by the user 2026-11-24). `rc_eq_r7` is done (`eof` run 86, 2026-12-01: west along y 6814-6834 onto `wl`'s band H1, the data of `tl5`'s latch a). Left: the routing zone y 6365-6900 in full (R3's data lines, the tops of db_b5/b6, single-bit taps), where `sl_eq_r5` and `hsw_eq_r3` go, the data lines north of y 5450 (`notes/blocks/rdp1.md`, Not done). Geometry to correct, no connection changes (`eof`'s review round 103): R7's comparator strip `D 13378,6896:16144,6918` is drawn straight and steps at the exit's neck (y ~6910-6927 at x 13425-13562, y ~6888-6903 east of x 13562); the row `P 13340,6812:13556,6828` is 6 px narrow on its south side; R6's strip not looked at for the same step. |

| `cdp3` (continue) | 7460-10850 x 7580-8800 | **the logic west of and beside the large cells** (floor plan, 2026-11-19): a gate column x 7460-7800, y 7580-8440 (about six units with loads; its top is the gate group at the end of `rst_ck`'s tap row, `eof` (c), x 7540-7780, y 7600-7820), gates below it at y 8620-8800, and the cluster x 7850-8300, y 8260-8800; and the logic beside row A (x 7600-8400, y 8440-8800) (row A itself, the six large cells, and row I are done: the end of this row) From the handoffs of 2026-11-19: the top unit of the gate column (y 7585-7860) is drawn by `eof` (`g7700`); **two wires of `ck_out` enter the column** from a corner pad (7446,8732): a poly east at (7490,8722-8745) and a metal south at (7458-7474,8800) (`ports.d/eofw.txt`; end-of-frame lead group: the net's driver was not found then; it is the clock buffer, `tl4` runs 11-12); the VSS rail x 7552-7598 is drawn only for y 7585-7860 (it widens at y 8556 into column 0's rail, whose drawing now starts there) and the wide metal x 7725-7775 to y 7860 From `busl` runs 5-6 (2026-11-19): the open end south of the corner pad (7446,8732) is drawn (`busl`, piece `sr`: `ck_out` goes down the left bus field to `bc1`'s ground; the pad's poly on east is still open); line g of the row A cells (`mac13`..`mac8`) is what `cdp4`'s 6-bit latch row D latches (`busl`, piece `d6`), so believed an output of the cell; `bus_eq_r15` comes from a diffusion band at (7600, 11092-11127) that goes east under column 0's VSS rail (`busl`, piece `kb`; `ports.d/busl.txt`): undrawn in `cdp3` From `eof` runs 11-12 and `regs` run 1 (2026-11-19): the gate column x 7460-7800 is drawn for y 7585-7860 (`eof`'s `g7700`) and y 8068-8448 (`eof`'s `d3982`: three inverters in series, U2-U4, driving `tl3_w3982`); **left there: U1 (y 7940-8060)**, a copy of `eof_dinv` at 0,-390 (input pad (7313,7995), metal x 7316 to a pad (7316,8622), poly on east and south; output by the load's plate east to a pad (7838,8062), a thin metal south through a pad (7836,8428)), and a diffusion under the rail at y 7849-7907. Row H is R13 and the line into row A's cells is R14's write strobe (firm); row C is R12 (marked) From the handoffs of 2026-11-20 (`cdp3` row A and `cdp4` run 3, Matt Godbolt; released): **row A is done** (91 transistors, no uncertain item): each large cell is `cdp4`'s comparator cell over `cdp4`'s latch cell; the latch row is R14 (written from the bit lines on `wr_r14`, outputs on line f, the read selector's source a), the comparator row compares line g (`cdp3_g_c#`) with it, and its match line is `g_eq_r14`, gate 2 of the NAND beside row C. **Row I is the top of `cdp4`'s R15 comparator** (`cdp4` run 3), whose match line is `bus_eq_r15`, the NAND's gate 1. So the NAND is NOT((`cdp4_bus_s#` = R15) AND (`cdp3_g_c#` = R14)): believed the cursor match, active low. **Left**: the logic west of and beside row A (gate column x 7460-7800, y 7580-8440 with U1; gates y 8620-8800; the cluster x 7850-8300, y 8260-8800); **where the NAND's output goes**: it is extracted onto `db_b6` (now known to be the data line of R15's latch in slice 1) through `cdp3`'s uncertain box (8081-8105 x 9221-9254): a gate output on a register's data line is doubtful, so read that box and the line going up at x 7880 first; whether the bit lines join `cdp2`'s bus lines above y 8040; a diffusion tab of each match line under the first column's tap track (c2 here, s0 in `cdp4`: no contact read, both tracers and reviewers) From the handoffs of 2026-11-20, third batch (`cdp3`, Matt Godbolt, three handoffs, merged 503941e, c29da4f, 740bfe3; 4 transistors and wiring, no uncertain item; review rounds 2-4, no finding that changes a connection; claim released): **done**: U1 of the gate column (`cdp3_w8063` = NOT `clk_lc`, its output down a metal x 7837 to pads (7836,8430), (7838,8582), two gate rows of the cluster beside row A); **the clock inverter** west of the gate column (x 7475-7780, y 8640-8850): `clk_lc` = NOT `ck_out` (pull-down W about 260; its gate is the poly of `eofw`'s corner pad (7446,8732)), driving U1 and, by a staircase line of the bus field (nine corners), `lc2`'s metal B at (6450,8301): **the enable of `lc2`'s latch C is NOT `ck_out`**; the x 7880 line (the output of the gate beside row C) up to its end pad (7878,8385), whose poly row goes into the cluster; **the six bit lines are the data bus**: columns c2-c7 are `db_b5`..`db_b0` (each one metal with `cdp2`'s bus line of its slice), so R14 is written from D5-D0. **Left: the gate cluster beside row A** (x 7780-8200, y 8260-8800, about 14 transistors: three gates on the rail x 7986-8030 with three loads; AMB-047). Two readings by the tracer and one independent reading by a reviewer do not give a consistent circuit: start with the two boxes under the metal x 7927-7957 at (7937,8474) and (7935,8648) (contacts to diffusion, or poly pads?); the row y 8502-8525 is two polys (firm). Survey, draft and evidence: `notes/blocks/cdp3.md`, Not done; `cache/scratch/cdp3/survey.md`, `draft-ku.txt` (the tracer's machine). Its input from the pad (7878,8315) comes down a metal from a pad (7987,6845), whose poly row y 6835-6858 runs west to a pad (7335,6845) with a metal from the west (`cdp2` / `bw` ground). Also left: c1's line e north of y 9150 (possibly `db_b6`: `cdp2`'s bus line at x 8075; the metal between is narrow and dim inside the cluster, y 8377-8768) and the `?B` of the gate beside row C, both inside or beside that cluster; **the pad (7835,8862)'s metal north to about (7834,8645)** (the east end of `cur_eq_q_n`'s row y 8863; `busl` run 11: it is not `db_b7`, whose metal x 7835 starts at its contact (7833,9165): `trace/cdp3.txt` corrected by the coordinator, connections identical; a 76 px stub of the pad's metal is drawn) **From `cdp2` (2026-11-20)**: the "line from the north" onto the pad (7878,8315) of the cluster beside row A is `rst_b`, a through line whose source is west of the pad (7335,6845) (a metal along y 6848, follower to (6142,6847)); it is not the output of `cdp2`'s inverter. The cluster's two "contacts" under the metal x 7927-7957, at (7937,8474) and (7935,8648), are probably buried-contact boxes with the metal passing over (R51): that would remove the contradiction recorded there (AMB-047). **The pad (7835,8862)'s metal north is drawn** (Matt Godbolt, on Fable, 2026-11-21, merged 0d349fe; review round 5: no finding that changes a connection; claim released): it ends on a pad (7834,8647), whose poly row runs east to the box (7935,8648) of the cluster (port (7905,8647)). **Left: only the gate cluster beside row A** (AMB-047), with c1's line e and the `?B` of the gate beside row C inside or beside it. Lead: a poly row arrives at the box (7935,8648) from the west, so it is more likely a poly pad with a contact from the metal x 7927-7957 than a diffusion (AMB-047). |

| `cdp2` (continue) | 7600-10850 x 5700-8450 | channels 2 and 3 (row D is done: it is `cdp3`'s row A, R14's comparator and latch, 2026-11-20), the comparator chain's hidden corner (9300,7168) where its input's driver and its output's use meet, the strobes beyond x 10895 From `cdp3` (2026-11-20): `cdp3`'s six bit lines are this block's bus lines `db_b5`..`db_b0` (the latch cell draws the metal to y 7821, `cdp3` y 7556-8040); the bus line at x 8075 is `db_b6`: whether it is `cdp3`'s c1 line e (x 8076, drawn from y 9150 south) is open. Channel 3's five horizontal poly lines y 7843-8017 are drawn by `bw` (a claim for them was taken and released, 2026-11-20: re-scope before claiming). A poly row y 6835-6858 from a pad (7335,6845) east to a pad (7987,6845), with a metal down to the pad (7878,8315), is an input of the cluster beside `cdp3`'s row A **Claimed (Matt Godbolt, 2026-11-20; pieces `ga`, `gl` merged 3cdd18c, 7e7cb96; claim kept; 5 transistors, four uncertain items; review rounds 1-3: one finding that changed connections, in round 1, fixed)**: the first gate of the logic left of rows B is an inverter, `tc1_ns3` = NOT `tc2_sr_q` (marked: two `?B`); the through line `rst_b` (a metal from the west onto the pad (7335,6845), the poly row y 6845, a thin metal x 7978-8000 south to the pad (7878,8315), an input of the cluster beside `cdp3`'s row A; one `?M`); the lower of two series gates, `cdp2_w7272` = NOT(`cdp2_b_s7_x` AND `cdp2_w7344`) (firm), believed cross-coupled with the gate above it. Channel 3 is `bw`'s (drawn). **Left** in the logic left of rows B: the upper series gate (x 8255-8550, y 7075-7240; its output's poly not read), the unit at x 8140-8260, the gate at x 8560-8700, y 7370-7410, the rows' sources east of x 8600; channel 2; channel 1's left part. **Pieces `gu`, `gh` (Matt Godbolt, merged 2e8d6ef, 5d52ee6, 2026-11-20; 4 transistors, two uncertain items; review rounds 4-6: one finding that changed a connection, in round 4, fixed)**: the two series gates are a chain, not a cross-coupled pair: `cdp2_w7272` = NOT(`cdp2_b_hl` AND `cdp2_b_s7_x`) (the comparator's row line and the comparator chain's output; marked: the tie of `cdp2_b_hl`'s load, AMB-048) and `cdp2_w7092` = NOT(`cdp2_w7128` AND `cdp2_w7272`), whose output leaves north on a thin metal (follower: to (8290,5323)); the load of `cdp2_b_hl` is drawn, so the line extracts as a gate for the first time. **Left** in the logic left of rows B: the unit at x 8140-8260, the sources of `cdp2_w7128` (a metal north from the pad (8680,6324), follower past y 5481) and `rst_b` (drawn west by `busl` to the pad (6146,6847), on west in `lc1`'s band), the loads of `cdp2_w7092` and `tc1_ns3`; channel 2; channel 1's left part. **Pieces `wn` and the join (Matt Godbolt, merged 268252b, e745442, 2026-11-20; review rounds 7-9; claim released)**: `cdp2_w7092` runs 1,670 px north on a thin metal x 8290 to a pad (8290,5327) and a poly onto a box (8335-8365, 5315-5345) that reads as a buried contact (port x 8336); `cdp2_w7128` comes down a metal x 8683 from a contact (8705,4810) on the west end of a diffusion band y 4776-4838 (port D x 8745: `cdp1`'s); **the inverter's output is `tc2`'s `tc1_ns3`**: `tc1_ns3` = NOT `tc2_sr_q` (marked: the two `?B` of piece `ga`; an `@alias` until a refresh). **Status: partial, claim released** (9 transistors on 2026-11-20). **Left**: the unit at x 8140-8260, y 7000-7200; the box (8335-8365, 5315-5345) that takes `cdp2_w7092`; the source of `cdp2_w7128` (the diffusion band east of (8745,4808), `cdp1`); a thin metal x 8152-8166 over piece `ga`; channel 2; channel 1's left part; which registers rows A and C are. **From `busl` run 17 (2026-11-24)**: the rows y 7256 (`r10_b5_q`) and y 7300 (`r10_b6_q`, line Q) east of x 7600: each runs on under a wide metal x 7577-7617 (plain) to about x 7930 / x 7885 and turns south into a poly column, nested outside `bw`'s row y 7336 (which turns south at x 7841); the first corner lies inside `cdp2`'s claimed region. The wide metal x 7577-7617 itself (y 7225-7320) is drawn by no package (`notes/blocks/busl.md`, "After run 17", item 6). `rst_b`'s row east of (7380,6802) may lead here too. **From `busl` run 19 (2026-11-24)**: the row y 6845 from the pad (7335,6845) is two rows on two nets (`trace/cdp2.txt` corrected by `busl`, c17ed61; re-read items R54, R55): the pad (7335,6845) and its row to x 7800 are `rst_cnt`; the pad (7987,6845), its metal south and the pad (7878,8315) are `rst_b`, whose row comes from the west on y 6802 (`rst_b`). `ports.d/cdp2.txt`'s port at (7290,6848) renamed to `rst_cnt` by the coordinator. Of channel 2 only the line y 6366 and pieces of the line y 6714 are left undrawn. Seen by the round-19 reviewer and drawn by no package: a thin metal x 8545-8558 from the north (to y 5778) ending on a pad with a contact (8552,6886), whose poly leaves east and south (the notes' "contact (8548,6885) on a poly pad beside line 6888"); it crosses the rows y 6456 and y 6845 without a contact. |

| `cdp1` (continue) | 7600-10850 x 2950-5700 | rows D and E, the write lines down to a strobe, the slice-0 logic around `eof`'s inverter (`sl_eq_r5_n`) **From `cdp2` (2026-11-20)**: two leads at its south side: the diffusion band y 4776-4838 east of x 8745 is the node `cdp2_w7128` (an input of `cdp2`'s gate `cdp2_w7092`); the box (8335-8365, 5315-5345), between the rows y 5262 and y 5369, takes `cdp2_w7092` from the south-west. |

| `bc2`, `bc3`, `bc4` | 9000-11000 x 14050-16300; 7000-9000 x 16300-18550; 9000-11000 x 16300-18550 | rest of the bottom-centre random logic, by part. Much of all three is drawn by `eof` (`trace/eof.txt`) and each part's own Not done list is older than that: **start with a survey of the part** (`tools/undrawn.py` on its region, `tools/railprof.py` down each rail) that lists every undrawn unit, then take it group by group. **`bc2`** partial (dp111 on Opus: R31; Matt Godbolt runs 2-12): the centre block and the six-input NOR `bc2_w15739`; its inputs, clears and enables are all found (`eof` runs 105-122). Known undrawn: three points at the pair under the W rail (`notes/blocks/bc2.md`, Corrections 2026-12-10); x 10000-10500 has little poly drawn. **`bc3`** partial (dp111; columns A and B by `eof`, `bl0`). Known undrawn: **the gate column x 7500-8000, y 16300-17500** (it continues `bc1`'s group (1): one piece), the tap (7795,17337) on `bc3_w17605`, a poly column x 7938-7958 from y 16335, R35's copy of `tl5_inv`. **`bc4`** partial (Matt Godbolt runs 1-5; `eof` runs 109-119: two latches, the units under the W and E rails, the NOR that makes `cudisp_drv_in`). Known undrawn: the unit that `rst_lat`'s branch row gates east of (10572,17690), the diffusion (9060-9255, 16782-16997), the row y 17590-17612 west of x 9615 and its column, the M rail south of y 17560. History: journal 2026-12-05, 2026-12-10. |

| `bc1` (continue) | 7000-9000 x 14050-16300 | bottom-centre logic, upper left part: what `bc1`'s run 1 and `eof` leave. Drawn: the strobe driver; column A's decode of R8's bits 5,4, each line on to its gate on a DISPTMG term (`eof` runs 29, 126, 127); the west gate column under the rail x 7294-7342 (eight units) and column B (`eof`); under RL3 the two pull-down stacks that `clk_w` gates (`eof` run 131). **Left, by group: survey a group once (`tools/undrawn.py`, `tools/railprof.py`), then draw it whole.** (1) **The gate column between RL2 and RL3 and east of RL3, x 7440-7900, y 15560-16300**: the loads of `lp_q3_n` and `lp_q3`, the drivers of `lp_q3` and `eof_w15912`, the inverter's tie box (7584-7616, 15994-16022), all undrawn from y 16050; it runs on south as `bc3`'s column to y 17500: one piece with it. (2) Column A below y 16000 and the bus: which lines and units are still undrawn is not listed anywhere current (`notes/blocks/bc1.md`, Corrections). History: journal 2026-12-10. |

| `rdp2` (continue) | 13350-16950 x 8100-10700 | what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): routing zone y 9080-9560, upper bit order, x 16160-16950 above y 9440. See `notes/blocks/rdp2.md`, Not done |

| `urch` (continue) | 4240-4720 x 6140-10520 | what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): those lines beyond x 4720 (the 5-bit counter's were followed by eye through cdp2's channel 2 to the upper right datapath), the channel's other tracks, the logic block at x 4450-4780, y 8200-10500. See `notes/blocks/urch.md`, Not done From `eof` run 6 (2026-11-19): a diffusion wire under track A at x 4458-4495, y 9088-9250 and y 9570-9725 (the west neighbour of `eof`'s `ff3`), not drawn |

| `bw` (continue) | 10640-11480 x 6900-17200, and the lines that cross it west to x 5800 | what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): the bus field's own twenty lines (surveyed), the far ends of the five lines. See `notes/blocks/bw.md`, Not done From `regs` run 1 (2026-11-19): an undrawn structure at x 10530-11400, y 11740-12350 on the write strobes of R12 and R14 (a wide diffusion-coloured rectangle x 10530-11400, y 11915-12185 with seven contacts at x 10540 and two mirrored units at its east end, plates y 11838-11893 and 12205-12260, a strip from the top unit north to y 11757 and east along y 11748, a U-shaped strip below the bottom unit): **AMB-040** **From `busl` run 16 (2026-11-21)**: `rc_eq_r7`'s metal x 7025-7048 at the pad (7031,7560) ("direction not followed") goes north to a corner (7034,6957), west along y 6957 and by a poly row and a diagonal onto `tl5`'s poly end (5453,6350): it is the data of `tl5`'s latch a. Its other end (band H1's strap north at (11978,7000)) is followed by `eof` run 86 (2026-12-01): R7's match. **From `regs` run 6 and `cdp4` run 4 (2026-11-21)**: the eight-line bus of the survey is the read bus of R12-R17 (`rd_b(7-#)` = `cdp4_n_s#`), drawn; the lower staircase begins at (11200,13330), the upper ends at (11200,10664). The field's westmost two lines x 10809 and x 10853 are `cdp4_w10808` and `rst_lat` (drawn by `cdp4`). **From `busl` run 18 (2026-11-24)**: the metals of `ck_a` and `r4_b0_q` north of y 7150 are drawn (to end pads (6491,6759), (6538,6717) and `tc2`'s polys `ck_a`, `r4_b0_q`). `r4_b0_q` has no driver drawn. **From `eof` run 76 (2026-11-30)**: `wl_h0` (band H0) is the input of the unit that drives the 4-bit counter's line L3, and has no driver in the trace; its west end leaves `wl` at (11353,6930) going north (poly x 11345-11362). Following it from there is an `eof` follow task (after run 76); whose region the stretch north of y 6900 lies in (this package's, x 10640-11480 from y 6900; `amr` begins at x 11400) is to be looked up first. |

| R50 | every long horizontal row drawn as poly through a field of rails and tracks without an open stretch of it being read: first `larr`'s gap rows (Gap 1 y 14333-14549 and Gap 2 y 15981-16154, "horizontal poly bands"; `larr_cout_g0`'s band y 14389), then rows that `ur`, `mal`, `urch` and the bus fields carry to or from the left array; **and `larr`'s H3 in the eleven rows x 3345-4100** (added 2026-11-21 from `eof` run 44: they now carry eleven joins of the compared lines; one row, s2's, was sampled every 20 px, the other ten and the crossings under the rails and Vm lines are not read; AMB-054). In gap 1, whether the carry's band and the compared line's west row are one poly under rail E (`eof`'s Ambiguity 184; assumed two) | - | one open stretch of each row in the chip-2 metal shot (poly orange, blue under 75; diffusion plain, blue 85-95) and the clean shot (poly red-brown, diffusion green), and under a rail its colour against a known gate band and a known diffusion (trap 39) | `bl0` (2026-11-20, found by the reviewer): the row y 14105-14122 in the left column was drawn as poly from its pale colour under metal at 1-2x and is a diffusion wire, one piece with `larr_l0_g0`'s contact box; as poly it had a port where it has an end, and a join by overlap where there is a buried contact. `busl`'s ports already tell the two apart (`cdp3_hw_c#` D, `cdp4_bus_s#` P); `larr_cin_s7`'s row is checked (poly) | open |

| R65 | every metal contact of a thin metal on a small diffusion or buried-contact box that was read from a bright spot in a dark ring in the two metal shots and a patch in chip 2's stripped shot (traps 26, 36): first `trace/lc2.txt`, `trace/lc3.txt`, `trace/lc1.txt`, every `C` drawn under about 20 px on a thin metal over a box (`grep 'C .*s=1[0-9]x1'`); then any other block's contact kept on that description | the left-centre strips, 4400-6450 x 6900-10400; elsewhere by the grep | the same build elsewhere under the same metal (`tools/findcell.py`, a mosaic of the copies in all the shots); all three stripped shots through the centre against a certain pad of the same metal, with a control of the same kind (`tools/eof_map5.py`) | `eof` runs 78-79 (2026-11-30): `lc2`'s review round 5 removed four such contacts in the gate column south of latch B and kept one, (5622,8910), as "a pad, a cream box, a pit"; it was the same build as two boxes 428 and 521 px south that `lc3` reads without a contact, and it joined latch B's data to the ripple counter's clear, so that as extracted `lc_step` and `ral_stb` could never pulse (found only because the extraction contradicted itself). Proposed by run 79 as "R66" (run 78's proposed R65, "what the net of the line `lc2` called w8450 / `lc1_w7170` carries", was answered by run 79 before it was entered and has no row: what is left of it is in R56) | open (the one known case is fixed, commit 4f4b8aa8) |

## 2026-12-17 22:45 UTC  Refresh

The twenty-third refresh (richtw1's session, the owner's main checkout, Claude Fable 5.2; coordination, no tracing),
the first since 2026-12-10 16:34 UTC. It takes in `mra` runs 8-13, `ur` runs 2-6, `lc1`-`lc3`, `amr` runs 2-5,
`rdp1`, `cdp1`-`cdp3` and `bc3` (their handoffs were applied by the pass of 21:43 UTC; `amr` run 5's,
`handoffs/amr-20261217-160838-d568cd6.md`, waits and is not applied here). Active claims: `bc2` (mattgodbolt).

**Rule change, same day** (commit 930c4a3d; user: "please make a change so that anyone, not just me, can perform
/refresh6845"): step 0 of the command no longer asks for the owner's checkout. Anyone with write access may run a
refresh in their own main checkout; for the run they act as the coordinator for the files its steps name. One
refresh at a time: the claim `rename` (region `0-1 x 0-1`, a corner no package covers) is the lock, taken in step
0 and released in step 5. `CLAUDE.md`, `notes/workflow.md`, `/trace6845` step 2, the guide and the messages of
`tools/build.py` and `tools/ship.sh` say so. The lock was used at once: this run took it at 21:32 UTC and the
handoff pass's own refresh stopped on it. Main moved three times under the run (that pass, `amr` run 5's merge,
claims), so the rename batches were made from scripts (`cache/scratch/refresh/replay.sh`, `mark_old.py`) and
replayed on the new main, each batch with its checks.

Renames, in four commits, each checked with `tools/names.py compare` against a snapshot taken before the first (23
nets renamed in all, only names changed; 2,516 nets, 5,240 transistors, 0 errors, 0 warnings throughout). Before
each rename, every line of the notes that named both names of a pair was marked as a record ("`A` (old name) is
`B`"), so that the tool leaves it readable; a glossary row headed by an old name is headed by the net's name with
"the wire once labelled ...". Old names are under the glossary's Former names.

- The counters (`mra` runs 9 and 12; firm): `hsw_ci` -> `rc_ci`, `cnt_la_a` -> `rc0_q_buf`, `cnt_la_a_n` -> `rc0_q_buf_n`, `cnt_bus_a` -> `cnt_bus_b`.
- The left-centre wires, firm since `lc1`-`lc3`'s runs of 2026-12-12: `eof_w7777` -> `lc1_w7170`, `lc2_w8474` -> `lc1_w7170`, `lc3_w9432` -> `lc1_w7170`, `lc2_w8083` -> `lc1_w7928`, `lc2_w9185` -> `lc2_w9125`, `lc3_e9798` -> `lc2_w9125`, `busl_y7432` -> `lc3_w9299`.
- Other names on one firm piece with a named net: `sl_gab` -> `rst_b`, `cdp2_w6845` -> `rst_b`, `cdp3_bl_c7` -> `db_b0`, `cdp3_bl_c6` -> `db_b1`, `cdp3_bl_c5` -> `db_b2`, `cdp3_bl_c4` -> `db_b3`, `cdp3_bl_c3` -> `db_b4`, `cdp3_bl_c0` -> `db_b7`, `cdp3_k_a` -> `db_b7` (in the documents only: the label was gone), `tc1_a` -> `r9_b0_q`, `eof_w15775` -> `bl0_w17687`, `bd1_k` -> `bd1_n2`, `eof_w11065` -> `tc1_ns3`, `eof_w14652` -> `tc1_m7056`, `tc1_ns1` -> `tc1_w1` (an alias line with no label behind it).
- Three signals named for what they are, each on a firm equation: `rcs_thin_e` -> `r3_hi_zero` (NOR of R3's bits 4-7; `amr` run 2), `busl_x7122` -> `cur_eq_q_n` (the other output of the cursor match latch pair; `cdp3`), `tc1_ns2` -> `r8_b0_q_n` (NOT `r8_b0_q`; `cdp1`, piece `g0`).

**The question the last refresh left for the owner is taken as answered by the owner's word of 2026-11-19** ("rename /
consolidate any signals which are known to be the same with their proper name"): names that lie in one piece without
the uncertain items are consolidated even when the net has an uncertain branch elsewhere (old names: `sl_gab` and
`cdp2_w6845` with `rst_b`, `eof_w11065`, `eof_w14652`, `bd1_k`: old names all). `tools/names.py candidates` still puts
such nets in section 2; the pieces were taken from `tools/unsure.py` (`cache/scratch/refresh/aliasfirm.py`). A
name behind the uncertain item stays an alias (`cdp2_w6845s`, now of `rst_b`).

Glossary: the pattern row of the unidentified tracks of `bd1`'s channel is removed (no net left under it, and its
pattern collided with the former name of the latch node); the five alias lines of `cdp3`'s bit lines onto
`cdp2`'s bus names are taken out of `trace/cdp3.txt` (the labels are `db_b#` themselves now).

**Left unrenamed on purpose**, each for a reason:

- **R10's and R11's bits** (`cdp2`'s handoff: `r10_b5_q` is R10's bit 5, `r10_b6_q` bit 6; the rest are the
  template names `cdp2_a_c_s#_*` and `cdp2_a_s#_*`): a register is renamed whole, by changing the cell's template
  and every instance's tag, with the row's write strobe checked for each row. Not done in this run; it is the first
  item for the next.
- **The light pen flag and its three latches** (`bc3`'s handoff; old names `bl0_w17610`; `bc3_w17299` / `bc3_w17165`;
  `bc1_ld_in2` / `bc3_w16430`; `bc1_ld_in1` / `bl0_w17687`: old names; a stem such as `lp_flag`, `lp_q1`..`lp_q3`): the
  equations are firm, but which side of each pair is the true one has to be read from `bc3`'s notes before seven
  nets are named for it. The owner's, or the next refresh's.
- `cdp2_w7128` (`cdp1`'s handoff: "RA <= R11", with `cdp2_w7272` when AMB-048 is settled); `tc1_w1` (R8's bit 0
  AND NOT bit 1: a name for the interlace mode would rest on the datasheet); `larr_cin_s0` (a constant 1, the
  carry-in of the scan line counter and of the address counter's row s0: `ur`'s handoff proposes `sl_ci`).
- **Column c1's bit line in `cdp3` is not drawn onto `db_b6`**: the alias line joins the names, not the nets (renamed, the name
  `db_b6` stood on two unconnected nets, a warning; the batch was undone and redone without it). A tracing task
  for `cdp3`: draw the join, or say where the metal is one.
- Names joined only through an uncertain item (`names.py candidates`, section 2, 19 nets; `cdp2_trk_s#` with
  `rax_o#`, `tc2_sr_s` with `h_eq_r2` (AMB-075), `eof_w17517` (old name), `eof_w16432`, the `bd2` and `cdp1_b#_b`
  names, `clk_p`, `tl1_w5978`, `wr_r12`, `amr_ob_c2` (old name) and the `cdp1_l#` lines of `c4l2`, `c4l3`).
- Template pin names and kept aliases, as before (`ar#_q`, `d#_in`, `hc#_tab`, `rc#_tab`, `cdp4_n_s#`,
  `eof_mx*_s#`, `larr_h_s#`, `cdp4_a_s#`, `cdp1_fx_b`, `cdp1_fy_b`, `bc2_w17127`, `larr_cin_s10`,
  `larr_cout_g#`, `r9_b#_m6`, `cdp2_a_s#_bus`, `cdp2_c_s#_bus`, `cdp2_a_c_s#_q`), new among them the strap
  labels `<bit>_md` / `<bit>_mt` of the cell `mra_link` (aliases of `rc_ci`, `hc3_mt`, `hc7_mt`, `c4l3_md`
  and, for `sl1`..`sl4`, of vcc); the supply aliases `areg_rail_r` and `eof_r14900`.

**Catch-up for branches in flight** (`bc2`, any other): after merging main, run (pairs: old -> new) `tools/rename.py hsw_ci rc_ci cnt_la_a rc0_q_buf cnt_la_a_n rc0_q_buf_n cnt_bus_a cnt_bus_b eof_w7777 lc1_w7170 lc2_w8474 lc1_w7170 lc3_w9432 lc1_w7170 lc2_w8083 lc1_w7928 lc2_w9185 lc2_w9125 lc3_e9798 lc2_w9125 busl_y7432 lc3_w9299 tc1_a r9_b0_q eof_w15775 bl0_w17687 tc1_ns1 tc1_w1 bd1_k bd1_n2 sl_gab rst_b cdp2_w6845 rst_b eof_w11065 tc1_ns3 eof_w14652 tc1_m7056 cdp3_bl_c0 db_b7 cdp3_bl_c3 db_b4 cdp3_bl_c4 db_b3 cdp3_bl_c5 db_b2 cdp3_bl_c6 db_b1 cdp3_bl_c7 db_b0 cdp3_k_a db_b7 rcs_thin_e r3_hi_zero busl_x7122 cur_eq_q_n tc1_ns2 r8_b0_q_n`,
then check that no `@alias` line aliases a name to itself or puts a `db_b#` second, and take this journal's, the
master list's and the glossary's rename records from main as they stand.

`notes/operation.md`: header (2026-12-17; 2,516 nets, 5,240 transistors; twenty-third refresh); **1,397 of 1,584
equations firm** (1,203 of 1,538 at the last refresh). Against that refresh's equations
(`cache/scratch/refresh/eq_after.txt` of 2026-12-10): 54 are new (53 firm: R11's comparator in `cdp1`'s rows D
and E, the cursor match and its latch, `bc3`'s latches, the counters' carry-ins `rc_ci`, `hc_ci`, `c4l_ci`,
`r3_hi_zero`), 8 are gone under their names, **138 changed from marked to firm** (the right datapath's comparator
cells of R0, R3-R7 and of R0's half, 76 bit equations and their XORs, by `rdp1` run 2's reading of the cell's one
uncertain link; fourteen of the left-centre strips; R9's and R10's comparator cells; `ra_eq_r9`, `ras_shift`,
`amr_eq_r3`), none stopped being firm, and 13 read differently. The rows on these were written on the branches and
by the handoff pass. Changed by the refresh: the comparator section's sentence "R9's and R10's comparators are marked
throughout" (R9's and R11's are firm, bit 4's input line of R9's still marked; R10's firm but for the load of its
"greater" line) and the same in R9's row; closing ranges AMB-001 to AMB-075, R1-R79. **Not re-read from end to
end**: the page is long, and the rows on the counters' carry-ins, the light pen and the cursor were checked only
where a search for the changed equations led.

`out/` rebuilt: 2,516 nets, 5,240 transistors, 0 errors, 0 warnings, 0 names outside the glossary, 0 open joins,
1,197 floor-plan blocks (303 labels in place, 894 numbered). A crop of the central datapath
(`cache/scratch/refresh/fp23_cdp2.png`) shows `cdp2`'s new blocks in place and no label over another. Coverage:
76.4% traced; in some package region 99.9%; untraced and in no Queue row 0.3%. `tools/signals.py`: 2,132 named
nets, 0 not in the glossary; `tools/signals.py --docs`: no former names in the documents. `tools/ports.py`: 878
meetings, 510 ports without a partner. The cost report was regenerated.

**Progress line** (`tools/progress.py --append`, `notes/progress.tsv`), the handoff pass's and this pass's:

```
utc               commit    transistors  nets  errors  warnings  firm  equations  uncertain  open_ends  undriven  rereads_open  rereads  queue_open  queue  handoffs  cost
2026-12-17 21:42  1673af87  5240         2516  0       0         1393  1584       728        46         33        68            79       25          40     0         9889
2026-12-17 22:43  0a95bd65  5240         2516  0       0         1397  1584       726        46         33        68            79       25          40     1         9914
```

Four more firm equations and two fewer uncertain items than the handoff pass's line are `amr` run 5 and a commit
of `bust` merged between the two, not the refresh.

**Not done, for the owner:** `amr` run 5's handoff; R10's and R11's bits and the light pen names (above); the
join of `db_b6`; `tools/names.py candidates` judging by piece; the `rename` row is about 1,050 characters.


## 2026-12-19 21:40 UTC  Record: master-list rows cut today, their old text

For reference only; the next entry is the report of the pass. The rows stand as they were at 4e80a4b9.

| `larr` | 2400-4780 x 6450-18550 | left vertical array: the MA counter (14 lower rows), 9 upper rows of another type, a left column of output stages | partial (runs 1, 2; 350 transistors): incrementer and latch part of the counter row traced on all 14 rows (x 2860-3900); stored bit is static; rail E is VSS. Left: x 3900-4720 of the row (two passes gave no consistent circuit: the reload path), left-column cells, bit numbering (MA8 and MA9 lines reach the left column, rows not fixed), the 9 upper rows. **Next for the vertical logic**: the left column beside the nine upper rows (x 2480-2860, y 6700-10900) and those rows: the strobe `clk_tl` of the step logic ends at (2552,7872) beside upper row 2 |
| `mal` | 2540-2840 x 7960-18780 | the fourteen copies of the `ral` cell in front of the MA drivers | done (98 transistors, 14 copies x 7, with `ral`'s cell): copy m# drives MA#; strobe `ck_out`; each copy forced high by `mal_frc_m#` (probably one thin metal at x about 2700, not drawn). Left: each copy's input, the force line, the twentieth copy at (8449,5562) **The force line (`tl1` runs 6-8, 2026-11-29)**: drawn; the tabs that `mal` called frc_m0..frc_m13 are all `rst_ma` = NOT `rst_n` (firm, aliases in `trace/tl1.txt`): the reset forces every MA output stage. `trace/mal.txt`'s comment "each tab is a pad of its own, wiring not followed" is out of date (not edited). |
| `bc1` | 7000-9000 x 14050-16300 | bottom-centre logic, upper left part | partial (run 1; 22 transistors): the strobe driver of `cdp4`'s 6-bit latch row, the 2-bit decoder, the six data lines into that row; the rest by `eof` and `bc3`. What is left: Queue row `bc1` (continue). |
| `rdp2` | 13350-16950 x 8100-10700 | right datapath, middle rows | partial (run 1; 311 transistors): row RC **is R0** (strobe followed to wr_r0); above it comparator C (c against R0, 8 bits) and comparator D (7 slices: c of each slice against the R0 bit one place up, i.e. against R0/2, top bit of c not compared); upper array: row RE **is R4** with comparator E against seven other c lines, and an unidentified latch row RF. Nothing here drives the c lines: they come from rdp3's routing zone. Left: routing zone y 9080-9560, upper bit order, x 16160-16950 above y 9440 |
| `trunks` | whole die | routes of the global signals (clocks, E, R/W, RS, CS, RES, LPSTB) from where their traces end into the core | partial (run 1; serial additions 2026-11-16: `ck_out` left-edge trunk to its top at (2500,7907), `res_b`/`lpstb_b` to their ends, `h_eq_r0`/`h_eq_r1` joins, `h_eq_r1` and `rst_lat` into the bottom bus field): ck_out, ck_a, ck_b, e_b, rw_d, rs_d, cs_d, res_b, lpstb_b, clk to their first entries; left: source of X (input of input-row gate 0), end of S, clk_b, upper ends and taps |
| `eof` | spots across the die (lead group: end of frame, user 2026-11-19) | **Done as a package: closed 2026-12-10 (user). No new run under this prefix.** It was the lead group's follow tasks and re-reads across the die, 131 runs (`notes/blocks/eof.md`). `trace/eof.txt` stays; whoever holds a region's claim corrects what `eof` drew there as a named fix. What it leaves is in the rows of the regions it lies in: `bc1` (continue), group (1) (the loads and inputs of the unit under RL3); `bc2`, `bc3`, `bc4` (`rst_lat`'s branch row east of (10572,17690)); `larr` (continue), group (1) (`eof_nbox_s#`, `mac_clr_y`'s row, the gap rows); `cdp3` (continue) (`rst_b`'s load in the cluster beside row A); R70 and AMB-075 (`tc2_sr_s`: `cdp2`'s contact); R41 and R69 (re-reads). `tools/openports.py --prefix eof` lists its open ends by place. A claim still held on it is released by its holder. |
| `amr` (continue) | 11400-13350 x 6600-6850 | **the supply strip between `amr` and `mra`**, one small wiring piece: the seven supply rails that leave `amr` at y 6600, the VCC metal y 6620-6660 (x 12390-12840), the west part of the VSS plane `rdp1` drew to x 13350; `slbus`'s poly rows cross it, `mra`'s rails begin at y 6850. `amr` itself (11400-13050 x 5250-6600) is done (tom-seddon, runs 2-4, merged 8f51ad4, 2026-12-12; claim released; no `?` item): R3 bits 4-7, `amr_eq_r3`, and `r3_hi_zero` = NOR(`r3_b4_q`..`r3_b7_q`), all firm. The input names of bits 6 and 7 rest on `bust`'s two `?P` rows (R76). |
| `bl0` | 4780-7000 x 15000-15800; 6500-7000 x 15800-17000; and where its wires lead | **Was top of the queue (user, 2026-11-20): what the chip does while RES is low and LPSTB is high. Answered as far as this package reaches.** **done as far as this package reaches** (richtw1, run 1, merged ef7f510; Matt Godbolt, runs 2-11, run 11 merged 7d797fe; richtw1's session, run 12, merged 8342270; all 2026-11-20, claim released; 29 transistors, about 50,000 px of wiring; `notes/blocks/bl0.md`). **Done**: the gate group both buffered pins reach (x 5850-6330, y 15200-15800): `lpstb_nres` = NOR(NOT `lpstb_b`, `res_b`), high only while LPSTB is high and RES is low; its one load followed across the left array to the address counter's left column at the s6|s7 gap: `bl0_w14308` = NOT(`larr_l0_g0` OR `lpstb_nres`), `larr_cin_s7` = NOT `bl0_w14308`, and a pull-down on `larr_l0_g1` gated by `bl0_w14308`: **while RES is low and LPSTB is high the carry into row s7 is forced on** (`notes/operation.md`, "RES low with LPSTB high"); a third gate of the group, the wide inverter G1, whose input is `rst_n` (`busl` run 9, 2026-11-20, firm: the line comes from `lc3` down the track x 4909 onto the row y 15088): `rst_ma` = NOT `rst_n`, a fourth copy of the reset in `rst`'s sense; both pin lines on east and south to pads (6882,16170), (6928,16217). **Run 2** (three pieces, 5 transistors, no uncertain item; one review round, no finding that changes a connection): **both pin lines end on one gate** under a rail x 7292-7342 in the bottom-centre logic, at (7203-7522, 16941-17108) (each goes under the bus of five horizontal metals as a poly column to a second pad, south as a thin metal, east at a corner to a third pad and east as a poly row; no transistor, contact or branch on the way): `bl0_w17085` = NOT(`lpstb_b` AND `res_b`), and the next unit under the rail inverts it, `bl0_w17210` = `lpstb_b` AND `res_b`: **the light pen strobe passed only while RES is high**. It leaves on a metal x 7178-7198 south to a pad (7188,17300). So `res_b` has three uses (`lc1`'s reset NOR, `lpstb_nres`, this gate) and no second use of RES low with LPSTB high. The two units (y 16941-17235) lie in `bc3`'s region and are drawn in `trace/bl0.txt`. **Runs 3-11** (Matt Godbolt, nine runs on 2026-11-20, each one piece with one full review round, rounds 4-13: one finding that changes a connection, in round 4, fixed; no uncertain item). **The light pen flag** (runs 3-4; 11 transistors, firm): `bl0_w17210`'s metal x 7178-7198 ends on its second pad (7188,17472) and has two loads. The third unit under the rail x 7292-7342 is `bl0_w17337` = NOT `bl0_w17210`; the fourth and fifth (x 7172-7522, y 17370-17755; the rail ends at y 17755) are a cross-coupled pair, `bl0_w17440` = NOT(`bl0_w17210` OR `lp_flag`), `lp_flag` = NOT(`bl0_w17440` OR `rst` OR (`bl0_w17337` AND `lp_q3`)): **`lp_flag` is a flag set by the light pen strobe while RES is high**; it holds after the strobe ends and is cleared by `rst`, or by `lp_q3` once the strobe is low. Believed, not traced: it times the latching of the light pen register (R16/R17). Run 5: the clear `rst` drawn from `busl`'s port (6841,15000) to its gate (a pad (6842,16217), a poly column under the bus of metals, a pad (6842,16562), a thin metal south, east along y 17086, a pad (6970,17561), a poly row east); its source is north of the left bus field. Run 6: the flag leaves by pads (7555,17778), (7795,17778), (7880,17777), a track x 7875-7889 north to a pad (7882,17389) and a poly row west into the gate column east of the supply rail x 7470-7520 (port (7760,17378-17398): `bc3`'s, undrawn); `lp_q3` comes from `bc1`'s gate group by a poly row (port (7790,15682-15702)), a pad (7925,15696), a track x 7918-7932 south 2,125 px, a pad (7925,17821) and a poly row west. Run 7: `rst_ma` (= NOT `rst_n`) from its gate west to a pad (4909,15415), a track to a pad (4868,16086), a poly row across the whole left array in its Gap 2 (2,000 px, no transistor), north and west under the left column's supply rail to a pad (2700,15999) on the thin metal x 2690-2710 between the left column's rails (believed `mal`'s force line: a tab to `rst_ma`'s pad (2728,15583) is seen; the thin metal is not drawn: at y 15845-15895 it runs over a diffusion strip of its own width and is at the photos' limit). Run 8: `rst_n`'s row y 15078-15098 east from the pad (6320,15088) to x 7280 (port) and on under `bc1`'s rail x 7292-7342 as a gate band ending at about x 7350; its thin metal x 5750-5764 south from the pad (5755,15088) to a pad (5737,15759) and a poly column x 5725-5745 on south (port at y 15800). Runs 9-11: nine tracks of the left bus field on south of `busl`'s ports at y 15000: `clk_w` (pads (6754,16217) / (6754,16562), a thin metal drawn to y 17000; the follower runs it to a corner (6767,18040) and east past (7417,18035)); `rcs_mv` (a pad (6966,15305) with a poly row east, port (7030,15291-15311); pads (6970,16175) / (6970,16519); a pad (6968,16780) with a poly row east, port (7040,16770-16790)); the six through lines `cdp3_cw_c7`..`cdp3_cw_c2`, each onto a contact on a diffusion box ((5345,15371), (5299,15849), (5252,16496), (5211,16975), (5170,17453), (5126,17929)) and on west as a **diffusion** wire under the tracks into the left array (ports D at x 4780; believed one per row of the array's lower part); `mac7` (track x 5451, a pad (5364,15044), a poly row y 15033-15053 west into the left array); `eof_w16213`'s second branch (track x 4822 to a pad (4823,16713), a poly row east, port (4930,16703-16723)). **Run 12** (richtw1's session; two pieces of wiring, seven nets, no transistor, no uncertain item; review round 14: no findings): **six more lines into the left array's six lower rows** (`mac8`, `mac9`, `mac10`, `mac11`, `mac12`, `mac13`: six thin metals that cross y 15000 at x 5496-5714, each stepping west to a pad and a poly row at the y of its name, ports at x 4780; what this row had as "one undrawn metal of another net on `rst_n`'s row" was the first of them; believed, not traced: they are `mac8`..`mac13`, see `busl`), and **`h_eq_r1_n`** (the thin metal x 7137-7152: from `bc1`'s gate group, port (7260,15566), by pads (7143,15566), (7384,17866), (7602,17866) and (8272,17821) to a poly row on east, port (8360,17821); no transistor, no branch, both ends open). The south row of `bl0_w17337` was already drawn in run 4 (band C of the fifth unit; no port). **Left in `bl0`**: nothing of its own. What is open is in other packages' rows: `larr` (continue) (the pull-ups of `larr_l0_g0` / `larr_l0_g1`, the thin metal x 2690-2710, the seven wires that enter the array at x 4780 and run 12's six poly rows), `bc1` (continue) (the gate that makes `lp_q3`, `rst_n`'s gate, `rcs_mv`'s row, `h_eq_r1_n`'s row under its rail at y 15566 and a second net beside it: pads (7186,15520), (7187,15696)), `bc3` (the flag's load at (7760,17388), `rcs_mv`'s row at (7040,16780), the band y 16866-16884 under the rail, `h_eq_r1_n`'s row east of x 8360 on y 17821, the poly column x 7962-7983 from the pad (7968,17778)), `bl1`/`bl2` (the gate group south of y 15800; the tracks that join the six-line bundle from the east south of y 15800; a second poly row into each lower row of the left array: pads (5322,17213), (5322,17405) and their like), `busl` (the source of `rst`; the six tracks north of y 15000) **From `busl` run 14 (2026-11-21)**: the six lines of run 12 are `mac13`..`mac8` (firm; the wire `bl0` called w18081 = c2 .. the wire `bl0` called w15522 = c7) and the flag's clear the wire `busl` called x6906 is `rst`: `lp_flag` = NOT((`bl0_w17337` AND `lp_q3`) OR `bl0_w17440` OR `rst`), firm. The renames wait for the refresh (the `rename` row). **From `busl` run 15 (2026-11-21)**: the wire `busl` called x6820 (its port (6754,15000) and the thin metal south of the pad (6754,16217)) is `clk_w` (firm in `busl`; an alias until a refresh). **From `eof` runs 32-35 (2026-11-21)**: the ports `h_eq_r1_n` (7260,15566), `rcs_mv` (7030,15301) and `rst_n` (7280,15088) are met: they are gates of three units under `bc1`'s rail (gate 3 of the NOR `eof_w15523`; gate 2 of `eof_w15262`; the inverter `eof_w15128`). The metal x 7179-7197 from a pad (7186,15520) to a pad (7187,15696) is `eof_w15523`, the first NOR's output. **From `eof` runs 37-43 (2026-11-21)**: the two tracks that join the bundle from the east and the rows from the pads (5322,17213), (5322,17405) are `eof_w15998`, `eof_w16218` (drawn); the diffusion wire y 16056-16076 is the VCC feed of `eof`'s `cap998`; `rcs_mv`'s row east of (7040,16780) is drawn by `eof` to the lower select inverter (ports met); the thirteen row ends at x 4780 (`mac7`, `cdp3_cw_c7` .. `cdp3_cw_c2`, `mac8` .. `mac13`) are joined to the left array's selector (`eof_mx`). **From `eof` run 69 (2026-11-24)**: `h_eq_r1_n`'s driver is found: the inverter `h_eq_r1_n` = NOT `h_eq_r1` under `bc2`'s rail at (10480-10775, 17440-17560) (piece `ld566`, firm). **From `tl1` runs 7-8 (2026-11-29)**: both ports of `rst_ma` on the thin metal, (2700,15972) and (2700,16026), are met by `tl1`'s at 0 px: the metal is the MA force line, drawn from a pad (2697,7780) to its end (2699,18731); `rst_ma` forces all fourteen MA output stages (firm) and clears `tl1`'s latch gating R5's match (marked: AMB-069). **From `eof` runs 79-80 (2026-11-30)**: the second branch on the track x 4822 is driven from `regs`' end: it is `eof_w16213` = NOT `rst_lat` on its way to latch B's data (ports reversed). `clk_w` at the port (6754,17000) is `in`: the thin metal is drawn south to a corner (6755,18041) and its driver, the CLK pin through two inverters by the CUDISP pad (`clk_w` = NOT `clk_w_n`). Corrections in `notes/blocks/bl0.md`. |
| `busl` | 4780-7550 x 10400-15000; and its northern part 6450-7600 x 6400-10400 | **the left bus field, second in the queue** (user, 2026-11-19; the northern part added 2026-11-19: the strip between the left-centre logic and the central datapath, with `bw`'s crossing field x 6330-7700, y 6750-7700, the diagonal bundle's lines and a few small units at y 8400-8800, which no open row named): the dense horizontal wiring between the left array (`larr`, `ur`, `mal`; the MA counter's rows end at x 4780) and the central datapath (`cdp3`, `cdp4` from x 7600) and the bottom-centre logic, with `lc3` to the north and `bl0` to the south. Wiring, with few or no transistors expected (any gate found is traced as usual). The point is the joins: follow each line end to end, name it by the net it reaches at either side (the array's row outputs and the datapath's inputs), and write `ports.d/busl.txt` at both edges, so that `tools/ports.py` and the renames can join the left half of the die to the right. `trunks` already draws the bundle that climbs the field near x 6690-6870 (`notes/blocks/trunks.md`; re-read item R4 names it): take its lines as drawn and check their taps. Read the guide's trap 10 first: in a wiring channel poly runs under the metal tracks for hundreds of px (R1-R4); use the clean shot **Status** (handoffs to run 13, 2026-11-20): partial (richtw1 and the loop's tracers, runs 1-16; wiring and supply metal, 60 nets of this package's names in the full extraction, two uncertain items; claimed, continuing): surveyed (about 55 vertical tracks at 43.4 px, diffusion rows and poly rows from the left array, six poly bands). Pieces, all firm unless said: `h8` (`cdp3`'s row H west outputs `cdp3_hw_c7`..`c0` to the left array's diffusion rows y 11338-14894); `ch1` (`cdp4_bus_s#` = `cdp4_in_s#` for all eight slices, each also on one poly row of the left array; s0 leaves south at (5451,15000)); `lc9` (`lc3`'s nine metals at y 10400 down the field in one bundle with `rcs_e4`; seven onto poly rows y 14567-14914 drawn to x 7550 toward `bc1`'s 13-line bus: the ripple counter's clock `lc3_w9947` on row 14784, `rst_c` on 14697, the clear `lc2_w8907` on 14740 (its driver through `lc2`'s uncertain box), `lc2_w9079` on 14611, `rst_a` on 14914; `res_b`, `lpstb_b` leave south at (6366,15000), (6408,15000)); `ctl` (`rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` (`cdp4`'s selects 1-4) from the selector's rows to tracks that leave south at y 15000, x 6538-6668, and by a second pad each to poly rows into `cdp4`'s corner gate group; `cdp4_rst` to a poly that ends on a box of that group; `cdp4_ld` = `bc1_ld_a`, marked: one `?M` over the box, AMB-038); `d6` (`cdp3_g_c2`..`cdp3_g_c7`, line g of `cdp3`'s row A cells, by six tracks to `bc1`'s lines 1-6: the data of `cdp4`'s 6-bit latch row D); `sr` (`ck_out` from `eofw`'s corner pad (7446,8732) by a diagonal and the track x 7209 down the field, out at (7187,15000) into `bc1`'s ground, no tap: AMB-039; followed on from there by `tl4` runs 11-12 onto `eof`'s row of the clock: the net is the buffered clock); `kb` (`bus_eq_r15` from its row-end pad (7554,9450) by the track x 7555 to a diffusion at (7555,11118) that goes east under `cdp3`'s column 0 rail). `n2` (**`bd1_n2` from `eof`'s port (6711,15000) to its port (6775,10400)**: one metal, x 6711, an arm at y 13247, x 6776, no tap; with it `rcs_e3` = NOT `bd1_n2`, R4's match as latched, on firm geometry); `x68`, `x69` (two through lines beside it, `clk_w` and `rst`; their south ends are read and drawn by `bl0` runs 5 and 9: `rst` clears the light pen flag `bl0_w17610`; their north ends are not read). `wr_r15`'s row does not enter the field. **Run 8** (pieces `r12`, `r13`; the registers lead group's step, done): `rsel12_buf` and `rsel13_buf` from `regs`' ports at y 15000 to its tracks at y 10400, one thin metal each, no uncertain item (`rsel12_buf` on x 6452, arm y 12984, x 6516, arm y 12097, x 6690; `rsel13_buf` on x 6494, arm y 13028, x 6560, arm y 12141, x 6733): **R12 and R13 are read through `cdp3`'s rows E and F**; one tap each, (6452,13854) on the row y 13852 and (6495,13744) on the row y 13744, into gate rows 4 and 2 of `cdp4`'s corner NOR: **`cdp4_rst` = NOR of the six read selects R12-R17** (firm); AMB-039 is resolved by the row y 13744's ends, and AMB-044 is new (the track of `rsel12_buf` over the row y 13375). **Run 9** (pieces `e6`, `p2`): `lc3`'s six diagonals `cdp3_cw_c7`..`cdp3_cw_c2` from y 10400 by a nest of Ls (the staircases at x 5100-5700) to the tracks x 5322 .. 5105, out at y 15000 with no tap (the sixth by a poly hop y 10750); `rst_n` by the row y 10663, the track x 4909 and the row y 15088 onto `bl0`'s port (5700,15088): **`rst_ma` = NOT `rst_n`** (firm; the last 88 px of the track, the pad (4909,15087) and the row to x 5700 are drawn inside `bl0`'s region to close the join); `eof_w16213`'s second branch by the row y 10706 to the track x 4822, out at (4822,15000). **Run 10** (pieces `fb`, `fa`; merged 384bd6a): `r8_b4_q` and `r8_b5_q`, the foot rows y 14870 and y 14827 from x 7550 to their pads (6885,14871), (6927,14827), the pads' tracks north with one step each (y 13421, y 13463), out of the field at y 10400 to the diagonals, a poly hop under `eofw`'s staircase metals (pads (7121,8797) / (7121,8627) and (7163,8842) / (7164,8581)) and metals north to end pads (7120,7214), (7165,7170) on poly rows y 7214, y 7171 that go on west (drawn to x 7060); no tap; neither end identified. **Run 11** (pieces `fc`, `fd`, `fe`; merged c4e8d5c): **`rcs_mv` leaves the top-left logic and runs down the whole field**: from `tl6`'s port (6236,6350) by a poly column to a pad (6232,6911), a metal y 6913 / x 7208, a poly hop between pads (7207,8625) / (7206,8798), a diagonal and the tracks x 7036 / x 6971 (arm y 13507), out at (6971,15000), no tap in 9,700 px (its loads are south of y 15000: `bl0` run 9 draws it on); **`tc2_r5718`** from `tc2`'s port (7533,6400) by x 7533, x 7511, y 7453, x 7360, a poly hop between pads (7357,8667) / (7337,8798), a diagonal, the tracks x 7078 / x 7014 (arm y 13550), two jogs and the pad (7098,14525) onto the row y 14524, drawn to x 7550; `busl_x7122` from the row y 8863 under `cdp3`'s column 0 rail (one `?P`, 42 px under the rail; pad (7423,8863)) by a diagonal, the tracks x 7122 / x 7058 (arm y 13594), two jogs and the pad (7143,14481) onto the row y 14480, drawn to x 7550 (AMB-045, AMB-046). The row y 8863 east of the rail ends on a contact pad (7835,8862) whose metal goes north to about (7834,8645): it is not `cdp3_k_a` (corrected in `trace/cdp3.txt` by the coordinator, 2026-11-20). A new tool, `tools/busl_both.py` (runs along a cut where both metal shots pass the metal test). **Run 12** (pieces `ga`, `gb`, `gc`; merged 1c4c1b5): lines 11-13 of piece `lc9`'s staircase bundle, inside `rcs_e4`'s. **`lc1_w7780`** (latch D's data) from `lc1`'s port (6450,7780) by its row to an end pad (6819,7780), a metal x 6819 / y 8282, a poly hop between pads (6773,8323) / (6774,8625), a diagonal and the tracks x 6602 / 6516 / 6343 / 6278 (arms y 9886, 11923, 12813) to a pad (6364,14482), the row y 14480 to a pad (7057,14480), a metal x 7058 / jog y 14588 / x 7100 out at (7100,15000) to an end pad (7100,15175) and a poly row y 15218 east (drawn to x 7170; 176 px inside `bc1`'s region), no tap in 9,300 px; `r8_b7_q` from the end pad (6861,7257) of the row y 7258 and `r8_b6_q` from the end pad (6904,7301) of the row y 7300, each by a metal, a poly hop, a diagonal and three staircases to the pads (6407,14437), (6365,14394) of the rows y 14437, y 14393, drawn to x 7550; no tap; neither end identified. **Run 13** (piece `gd`; merged b13d34a): **line 14 of the bundle is `rc_l3`** (= NOT `tl4_w3113`, the input of `rcs_u3288`'s NOR in the step logic), drawn from `tl5`'s port (5365,6350): the column x 5367 south under nine metals to a bend (5367,6806), a diagonal (x - y = -1439) and the row y 7041 to an end pad (6188,7042), a metal y 7043 / x 6948 / y 8406 to a pad (6903,8408), a poly hop to a pad (6904,8669), a diagonal and the tracks x 6732 / 6646 / 6473 / 6408 (arms y 10015, 12054, 12943) to the pad (6408,14350) of the row y 14350, drawn to x 7550; no tap in 11,000 px. **The staircase bundle is complete (fourteen lines).** Drawn outside the claimed region in runs 10-13: everything north of y 10400 (the northern part, and for `rcs_mv` and `rc_l3` the band 4400-6450 x 6350-7065 that the master list gives to `lc1`). Reviews: one full round per run, no finding that changes a connection. **Run 14** (the loop's tracer, on Fable, 2026-11-21; pieces `a6`, `xn`; merged a2dc105; wiring, no transistor, no uncertain item, seven joins; review round 14: no findings; claim kept): **`cdp3_g_c2`..`cdp3_g_c7` run on west of `bc1`'s contacts**, each one straight poly row under about thirty tracks with no pad or tap, to six end pads (x 5757 / 5800, y 14092..14308) and by six nested Ls to `bl0`'s six tracks at y 15000: **the left array's six lower rows take `cdp3_g_c7` (y 15522)..`cdp3_g_c2` (y 18081)**, firm (the wire `bl0` called w18081 = `cdp3_g_c2`, the wire `bl0` called w17603 = c3, the wire `bl0` called w17126 = c4, the wire `bl0` called w16649 = c5, the wire `bl0` called w15999 = c6, the wire `bl0` called w15522 = c7; aliases until the refresh); **the wire `busl` called x6906 is `rst`** (from `lc1`'s port (6450,7388) by the row y 7388 to an end pad (7076,7388), the metal x 7078, a poly hop between pads (7077,8495) / (7077,8755), a diagonal and the track x 6906): **the light pen flag `bl0_w17610` is cleared by `rst`**, firm. Piece `xn` lies in the northern part. Seen beside it, drawn by no package: the track x 7036 over the row y 7388; two rows under the metal x 7078 at y about 7430 and 7474. **Run 15** (the loop's tracer, on Fable, 2026-11-21; pieces `xm`, `ca`, `cb`, `cc`, `cd`; merged f7b0f8e; wiring, no transistor, no uncertain item of the package, five joins; review round 15: no findings; claim kept): **the main part has no undrawn row and no undrawn signal track** (the old Next item "the bands y 11850-12150 and below" was empty: the rows it listed were drawn before or since; three checks in the notes' Status, the one that works being `tools/busl_mdrawn.py`); **the wire `busl` called x6820 is `clk_w`** (the track x 6819 ends on the pad (6817,9991), the east end of `lc3`'s crossing row 10; neither end of the wire identified); **the four wires on the foot rows y 14827, 14870, 14437, 14393 are `r8_b5_q`, `r8_b4_q`, `r8_b7_q`, `r8_b6_q`** (the wires `tc2` and `tl6` called m6404, p6187, p6143, p6101, and `busl`'s x6603; aliases until the refresh of 2026-11-29: the rows y 7171, 7214, 7258, 7300 of the crossing field run west under `eof`'s four metal arms, no contact, and turn north into four poly columns x 6410, 6367, 6324, 6280 onto `tc2`'s and `tl6`'s poly ends at y 6400 / 6350; **believed, not traced: four outputs of R8**, see `tcw` (continue)); **`trunks`' line has no tap between y 8995 and y 15000** (R4, the field's part). **Run 16** (the loop's tracer, on Fable, 2026-11-21; pieces `va`, `vc`, `vb`, `ha`, `hb`, `hc`; merged 2ddf89e; no transistor, no uncertain item, one join; review round 16: no finding that changes a connection; claim kept): **the main part's supply metals are drawn** (the wide metal x 4953-5018 is VCC, one metal with `lc3`'s middle rail and wide VCC metal through a band y 10597-10645; the wide metal over the foot rows is VSS, one metal from `cdp4`'s column-0 plate, not joined to `bc1`'s RL2; the foot of `lc3`'s west VSS rail to y 10700); **the wire `tl5` called w3461 (the data of `tl5`'s latch a) is `rc_eq_r7`** (the third diagonal, the row y 6953, the pad (6190,6955), the metal y 6957 and the track x 7035 are one wire onto `bw`'s pad (7031,7560); firm; an alias until a refresh); `cdp2_w6845` drawn west of `cdp2`'s port to an end pad (6146,6847); `cdp2_w6845` (the metal y 6805 between the pads (6189,6716) and (7380,6802)) new, neither end identified. Read, nothing to draw: the "poly row y 10560" (the ghost of `lc3`'s thin metal over field), the ninth row y 10317 (`regs`' `rsel13_buf` row), the two spots, the net at (7317,8623) (`cdp3`'s `clk_lc`), the pads (7419,7384), (7463,7343) (`bw`'s `ck_a`, `cnt_bus_b`), the pad (7270,6905) (`eof`'s `tc2_r5589`), the third staircase metal (`cdp3`'s). Of this row's older list "Still undrawn beside them": the metal x 6663-6678 is a leg of `cdp3`'s `clk_lc` line (drawn), the poly Ls are pieces `ca`, `cb`, `cd`, the track x 7035 is piece `ha`. **Run 15's "no undrawn signal track in the main part" holds east of x 4800 only** (where its cuts began): a thin track on the west boundary, x 4780, was found in run 16 (item (e)). **Next** (the northern part, whose region now starts at y 6400: the strip x 6450-7600, y 6400-6750 was in no Queue row; the main part has nothing of its own left but (e)): (a) the two undrawn poly rows of the crossing field, y 7432 and y 7474 (from about x 6420 and from a pad at about (6715,7470)), with the poly column x 7352-7372 (y 7380-7490) under `tc2_r5718`'s corner; (b) the pad (6690,8621) with a poly column north and a metal about x 6679 south; (c) line Q (the track x 6731, undrawn at y 7700 and y 8100), the poly x 6492 south of y 6400, the pads (6539,6719) and (6492,6760) with their thin metals east along y 6718 and y 6762 (past x 7440); (d) the poly row east of the pad (7380,6802) (`cdp2_w6845`, toward `cdp2`); (e) the thin track on the main part's west boundary: the track x 4736 from the north ends on a pad (4737,14160) with a poly west, and a metal from the pad runs 40 px east and south on x 4780 to about (4780,17190) (follower only; south of y 15000 it is in `bl0`'s old region: `larr` (continue) has it too); (f) in the strip y 6400-6750: the horizontal metals y 6373 ((6185,6370) to (7493,6369); `rst_c`'s by `tc2`'s port) and y 6459 ((6185,6455) to (7491,6458)), follower only; the tracks x 7421 (`ck_a`) and x 7467 (`cnt_bus_b`) north of y 7150. `busl`'s row y 14914 is 18-20 px wide in the open (drawn `w=24`; geometry only). **Arriving from `lc3`** (its ports; all of those at y 10400 are met as of run 9 but the VCC metal): at y 10400 metals at x 6082 (`rst_a`), 6125 (`res_b`), 6169 (`lpstb_b`), 6212 (`lc3_w9947`, the ripple counter's clock), 6257 (`lc2_w8907`), 6299 (`rst_c`, whose inverse is `lc1_w7170`: end-of-frame lead group), 6342 (`lc3_e9756`), 6386 (`lc2_w9079`), 6428 (`lc3_e9798` (old name)), six diagonals at x 5915-5588 (`cdp3_cw_c7`..`cdp3_cw_c2`), polys at x 5475 (`rst_n`) and 5541 (`eof_w16213`), the VCC metal x 5340-5390 and the rails at y 10600 (stage B0 of `lc3` reaches y 10580 inside this region, x 4440-5480); into the northern part at x 6450: poly rows y 9577-9793 (`lc3_e#`), y 9990 (`clk_w`), `lc2_w9125`'s poly y 9537, metals y 9455 (`rst_c`), 9756, 9798. **In the northern part, drawn by others**: `eofw`'s three wires (the poly y 6861-6879 and x 6834-6852; the metal staircase from (7273,7790) to (6445,8259) with its arm to the corner pad (7446,8732); `eof`'s gate wires at y 7600-7830); seen and not drawn: a poly under the metal x 7308-7327, y ~7250-7428 (no contact) (`lc1_w7780`'s row to its pad and that pad's metal south are drawn since, run 12). **From the second-look review at high effort (2026-11-19; no finding in `h8`, `ch1`)**, for the notes: Ambiguity 4 gives no measurement for the staircase x 6290-6740 over channel 1, and one patch at (6497-6515, 12044-12056) on `cdp4_bus_s3`'s row shows no poly colour in either stripped shot (metal bright in both chips, no ring: read as no contact, the weakest such reading); the comment on s0's column: the other net's metal is at x 7511 only from y 12830 to 13938 (above, to y 12745, x 7511 is s1's own track); c5's north contact (5953,10445) is dim in both metal shots but has ring, pad and a hole in both stripped shots **From `eof` runs 10-14 (2026-11-19)**: lines 1-3 of piece `lc9` are `rst_a`, `res_b`, `lpstb_b`; line 6 is `rst_c`; the clock on row y 14784 is `lc3_w9947`'s net, driver not found (east of x 7550). Northern part, drawn there by `eof`: `rst_a`'s wire (the poly x 6508-6528, y 8087-8538, the track x 6558, the metal y 7258), the tracks x 6514, 6602, 6645 with their Ls, pads and poly columns, the row y 7878-7898 from (6513,7889) to (7401,7888) with the metal x 7402, the poly row y 8030-8050 from (6408,8040) to (7440,8040), the poly x 6451 (y 6390-7127), the track x 6688 with its metal y 7128, the metal x 6472 (y 8801-9452, two nets), the track x 6775 (y 8780-10400) with its diagonal, pads (6947,8710), (6988,8427), the poly column x 6951, the track x 6991 (y 7000-8427) and the metal y 7000. Still undrawn beside them (drawn since by runs 12-13: the staircase's other pads (6815,8670), (6858,8715), (6905,8670) with their tracks and poly columns, and the track x 6948 from the corner (6948,7043)): the track x 7035 from the corner (7035,6957); line Q (the track x 6730); the polys x 6408 and x 6492 (`r8_b5_q`'s, `ck_a`'s); the pad (6535,6715); the metal x 6663-6678 (y 8455-8545); the poly Ls under the metals y 7173, 7216, 7303; of the twenty-one tracks over the row y 8040 fourteen (x 6688, 6731, 6818, 6861, 6905, 6948, 6991, 7078, 7121, 7164, 7208, 7273, 7316, 7359) From the handoffs of 2026-11-20 (`cdp4` runs 2-3, `eof` run 15): the rows y 13744 and y 13852 end as gates 2 and 4 of `cdp4`'s NOR `cdp4_rst` (drawn onto `cdp4`'s ports at x 7550 in run 8, above). `cdp4_rst`'s box at x 7550 (AMB-038) is drawn by `cdp4` as a buried contact onto the NOR's output (its tongue, contact and diffusion reach about 20 px into this region and overlap the end of the poly `P 7462,13906:7532,13927`); the `?M 7556,13895 y13953` of `cdp4_ld` over it stays uncertain. `bus_eq_r15`'s driver is `cdp4`'s R15 comparator (it meets the port at (7600,11109)). The row y 14784 (`lc3_w9947`) is driven from the east (`eof`'s inverter): its port at (7550,14784) can become `in`; its pad's contact is at (7837,14784) and the pad's poly reaches x 7863 (piece `lc9` has (7835,14784)) From the handoffs of 2026-11-20, third batch (`cdp3`, Matt Godbolt): one staircase line of the northern part is drawn by `cdp3` (y 8301-8757, x 6450-7400: `clk_lc` = NOT the clock, from the clock inverter west of `cdp3`'s gate column onto `lc2`'s metal B at (6450,8301)); `bl0` drew everything this package hands over at y 15000 west of x 7000 on south (its row) **From `bl0` run 12 (2026-11-20)**: the six tracks that cross y 15000 at x 5496..5714 are drawn north of it and joined since run 14 (piece `a6`; above). **From `eof` runs 34-35 (2026-11-21)**: `busl`'s port `lc1_w7780` (7170,15218) is met (gate 1 of the NOR `eof_w15262`), and the VSS metal of piece `vb` is drawn on south of y 15000: it is the ground rail of `bc1`'s west gate column. The pad (7100,15262) of Next is `eof_w15262`'s (drawn). **Run 17** (the loop's tracer, 2026-11-21 02:23-02:47, stopped by the Fable usage limit): one commit on the branch `busl` (71469a2, "draw line Q (`lc3_e9756`), `lc2_w9125`'s pad, row y 7432"), pushed, **not reviewed and not merged**, and uncommitted changes in the working tree `../hd6845-trace-busl` (`trace/busl.txt`, `notes/blocks/busl.md`, `floorplan.d/busl.txt`); left as they are for the run to be resumed. **From `eof` runs 37-43 (2026-11-21)**: Not done item 4 is drawn: the track x 4780 is `eof_w15998`, one metal from the pad (4778,17212) to an arm at y 14159 onto the pad (4736,14155) (AMB-052), on north on x 4736 to an end pad (4736,11292); the follower's candidates (4779,15224), (4778,15380), (4780,15482) are bars of rows crossed. A second metal on the same track position starts at another net's pad (4778,17365) (trap 33). The fifteen row ends at x 4780 (`cdp3_hw_c7` .. `c0`, `cdp4_bus_s7` .. `cdp4_bus_s1`) are joined to the left array's selector; `cdp4_bus_s6` and `cdp4_bus_s4` reach their bands by a jog at x 4703-4723. **Run 17 finished and merged** (pieces `qc`, `qa`, `qb`; traced 2026-11-21 by the loop's tracer, finished 2026-11-24 in richtw1's session for waitingforvsync, merged ff08ad8; wiring only, no uncertain item; review round 17: no finding that changes a connection; claim kept): `lc3_e9798` is `lc2_w9125` (the stage-select gate's output: from its end pad (6514,9535) by the track x 6514 onto `lc3`'s metal y 9798, and so down the field to the foot row y 14567; firm for the wire, the name resting on `lc2`'s Ambiguity 8); line Q is `lc3_e9756` (from `lc3`'s metal end (6450,9756) by x 6472 / x 6516, a diagonal, a poly hop between pads (6687,8625) / (6687,8323), the track x 6688 / x 6731 to an end pad (6731,7474), poly rows y 7474 / y 7300 to x 7600; no tap; no driver or load drawn); `busl_y7432` new (poly row y 7431 from x 6450, column x 7318, row y 7256 to x 7600; ends not identified). **Run 18** (pieces `w6`, `ya`, `yb`; richtw1's session, 2026-11-24, merged 3dc87fc; wiring only, no uncertain item; eight joins, firm; review round 18: no finding that changes a connection; claim kept): the six poly rows `cdp3_cw_c7` .. `cdp3_cw_c2` run from `lc3`'s ports at x 6450 to `cdp3`'s rows at x 7600 and are `cdp3_cw_c7` .. `cdp3_cw_c2` (row C's west outputs: row C's bits reach the left array's rows s8-s13; believed R12's bits 0-5 through AMB-040); the wire `tc1` called p4308 is `ck_a` and the wire `tc1` called m6817 is `cnt_bus_b` (poly columns from `tc2`'s ports (6492,6400), (6534,6400) to end pads (6491,6759), (6538,6717), thin metals y 6762 / y 6718 east and x 7424 / x 7468 south onto `bw`'s metals at y 7150), so `tc1_o4280` = NOT `ck_a`, `tc1_o2950` = NOT `cnt_bus_b` (marked in `tc1`). The block's Ambiguities 22-23 new (plain crossings of `w6`; the metals of `ya` / `yb` on `fld`'s rows y 6756 / y 6712 without a contact). **Run 19** (pieces `yc`, `yd`, `ye`; richtw1's session, 2026-11-24, merged e4d484b; wiring only, no uncertain item; one correction to `trace/cdp2.txt`, c17ed61; review round 19: no finding that changes a connection): the metal y 6459 is a link of `rcs_thin_e`'s line, drawn from `ur`'s pad (3968,6410) to a buried-contact box (11703,6556) on an undrawn diffusion band at the foot of `amr`'s slices (believed: `rcs_thin_e` is driven there, every other end of the net being a gate); the wire `busl` called y6805 is `cdp2_w6845` (row y 6802, a step at x 7861, `cdp2`'s pad (7987,6845)); the row of `cdp2`'s pad (7335,6845) is `rst_cnt` (a U round the pad (7987,6845), channel 2's row y 6845, a column x 11050, `wl`'s band H4), so `rst_cnt` comes from the west by piece `hb`'s metal; no driver drawn (AMB-017). The block's Ambiguities 24-26 new; R54, R55 new. **Done as far as this package reaches; claim released**: nothing of the package's own region is left. Its leads go to other rows: the rows west of the pads (6146,6847) (`rst_cnt`'s source side) and (6189,6716) (`cdp2_w6845`'s) to `lc1`; the band at the foot of `amr`'s slices (`rcs_thin_e`'s driver) to `amr`; the older lists' items to `cdp2` (continue), `larr` (continue), `tla`, and the run-16 list's items 5, 6, 7, 10, 11. **From `bc1`, `bc2` runs 3-5 and `tc1` run 12 (Matt Godbolt, 2026-11-27)**: nine of the port rows at x 7550 are met and followed east to their loads (R10): the wire `tc2` called m6404 (the wire `bc1` called s0, R8 bit 5), the wire `tl6` called p6187 (the wire `bc1` called s1, bit 4), the wire `busl` called x6603 / the wire `tl6` called p6101 (bit 6), `r8_b7_q` (bit 7), `busl_x7122`, `tc2_r5718`, `lc2_w9125` / `lc3_e9798`, `lc2_w9079`, `lc3_e9756`; the "four outputs of R8" are traced (`tc1` run 12). `tools/ports.py` reports NAMES DIFFER for neighbours 44 px apart (its 40 px window) and for the aliases: harmless. **From `eof` runs 75, 79, 80 (2026-11-30)**: the port `rc_l3` at (7550,14339-14361) is met: the row runs on as line 1 of the 13-line bus to the row counter's line L3 and `bc2`'s latch unit a. Line 5 of the bundle (the labels at (6256,10800) and (7400,14740)) is **`lc2_w8907`**, the ripple counter's clear, renamed in `trace/busl.txt` by `eof` run 79 (commit 4f4b8aa8) when `lc2`'s contact (5622,8910) was taken out; the two port lines are renamed by the coordinator. The package's other line that carried `lc2`'s label w8450 (from the end pad (5540,10165) by the row y 10706 and the track x 4822) is latch B's data line, `eof_w16213` = NOT `rst_lat` (through `?M` stretches until `eof` runs 84-85; one name since the refresh of 2026-12-01), driven from the south (port directions reversed); not re-read by run 79 (R56). The wire `busl` called x6820 (`clk_w`) is the CLK pin through two inverters (run 80), driven from the south (port (6754,15000) `in`). Corrections in `notes/blocks/busl.md`. **From `eof` run 81 (2026-11-30)**: the port `rst_cnt` at (6118,6836-6858) is met and its direction `in` is traced (it was believed): `eof` draws the row on west to the end pad (5668,6847), the thin metal y 6849 and `lc1`'s metal V5 to gate 9 of the left-centre gate column (`rst_cnt` = NOT `lc1_w7990`, the reset buffered). Corrections in `notes/blocks/busl.md`; the port line's note in `ports.d/busl.txt`. |
| `tlb` | 2100-6400 x 2180-2500 | The wide metal band north of the top-left strips (carved from `padring`'s region, 2026-11-18): the VSS plane and what crosses it. **Its west end is done by `eof`'s piece `r5nor`** (2026-11-19: the polys of `rcs_c1`, `tl1_w2637`, `sl_eq_r5_n`, `tl1_w5936` end on one NOR at x 2330-2550, y 2180-2470, with its VSS arm x 2270-2590, y 2347-2404, its VCC strap x 2288-2549, y 1915-2208 from the supply plane north of y 1963 and a metal island y 2184-2232), so the band no longer leads the end-of-frame group. Left: `tl4_w4068`'s poly (3460,2500) (the data of `tl1`'s third latch), the plane itself (lower edge y 2507, x 2600-3388, with R1, `tl1`'s wide metal and through it R3 hanging from it; above y 2465 it reaches further east); `tl4_w4068`'s poly column x 4534-4550 (seen to y ~2165); rails RA and RC feed from it at x 4910-4995; `tl6`'s pad (6413,2617) and U8's poly under y 2475-2500 **done** (Matt Godbolt, run 1 on Fable, 2026-11-19; wiring, no transistor, 5 nets; released): the VSS plane (x 2593 to past 7240, y 2193-2506) and the four polys under it; four firm joins: the wire `tl1` called w3333 = `tl4_w4068` (the data of `tl1`'s third latch is the enable of `tl4`'s latch and of `tl5`'s latch b), the bus-fan line y 2554 of `tc1` = `c4l_l3`, `tl4_w5068` = the wire `tc1` called bus2684, the wire `tl6` called p6101 = the wire `tc1` called bus2814 (the last through `tc1`'s own `?M`). Left: nothing in the region; the plane east of x 7240. The pad (6413,2617) is not in this region: `tcw` (continue) |
| `regs` | 14100-15850 x 16550-18600 and on west along the bottom bus to x 7600 (lead group: registers of the central column, user 2026-11-19) | **Which central-column row is which register.** Follow tasks, like `eof`: from `sel`'s bottom edge (y 16550) follow `wr_r14` (T9, x 15301), `wr_r15` (T10, x 15344), `rsel12` (T8, x 15258; contact (15258,16560), poly east along y 16560), `rsel13` (T7, x 15214), and the read selects `rsel14_buf` .. `rsel17_buf` (T14, T13, T11, T12) through `bd3`, `busc` and the bottom bus to the rows they strobe or read; join them to the write lines that `cdp1`-`cdp4` drew to their east edge (x 10850). R12 and R13 have no strobe gate in `sel` (their selects pass straight through): find where theirs is made. Draw in `trace/regs.txt` only what no package draws. Believed only (from widths, nothing traced): the 14-bit registers R12/R13, R14/R15 and R16/R17 are among `cdp3`'s rows C (6 bits) and H (8 bits, both readable onto bus N) and `cdp4`'s three latch rows (8, 8, 6 bits) **Status** (handoffs of 2026-11-19, runs 1-3): **done as far as the claims allow** (Matt Godbolt, on Fable, claim released; wiring, 12 nets): the write strobes of R12-R15 to their rows (`wr_r13` to `cdp3`'s row H, firm; `wr_r14` to the line into row A's six large cells, firm; `wr_r15` to `cdp4`'s row R1 lower half, firm; `wr_r12` to `cdp3`'s row C, marked: one `?M`, AMB-040); **the read selects of R14-R17 are `cdp4`'s four selects** (firm: `rsel14_buf` = sel1, `rsel15_buf` = sel2, `rsel17_buf` = sel3, `rsel16_buf` = sel4), so `cdp4`'s four-way selector is the read multiplexer of R14-R17: source a (6 bit) R14, row R1 lower half R15, latch row C (8 bit) R17, latch row D (6 bit) R16 (believed: C and D, loaded together, are the light pen register); `rsel12_buf` and `rsel13_buf` drawn along the bottom bus to the tracks x 6452 and x 6494 at y 14990, and two tracks from y 10400 north onto the wire `cdp3` called gate_e (pad (6730,10055)) and the wire `cdp3` called gate_f (pad (6730,10317)): R12 = row C and R13 = row H from two directions, the read side marked (two open joins through `busl`'s region). Left: those two joins (`busl`); the structure of AMB-040 (`bw` (continue)); the strobe's branches into row A; the ninth row y 17648 on the bottom bus. **Run 4** (richtw1's session, on Fable, 2026-11-20, merged ffe5906, claim released; wiring, no transistor, no new net, no uncertain item; review round 5, no finding that changes a connection): **the seventh row's wire is `eof_w16213`** (then read as a reset copy), not a register's wire: drawn from `bl0`'s port (4930,16713) through the bottom-left logic (poly row y 16713, a column x 5845, the row y 16800 ending as a band under the rail x 6008-6055: believed the gate of one pull-down, the unit undrawn), by a metal x 5910, a poly row y 17018, the track x 6408 and the bottom bus row y 18125 (three hops) to a pad (10484,17994) and the thin track x 10485, drawn north to y 17760. The earlier reading of this row ("north on x 6711, `bd1_n2`'s track") was the follower jumping 8-10 px of bare ground (trap 30; in notes only). **Left**: the track x 10485 north to about y 16340 and its loads (`bc4`'s east gate column; eight stretches without metal listed in the notes' Not done, two read as pass-overs); the pull-down under the rail x 6008-6055 (`bl1`/`bl2`); **the ninth row y 17648** through the rail hop (west pad (14500,17648), west end (13316,17803); claimed in run 4 and not reached) and two more undrawn rows through the same hop (y about 17780 and 17820); the structure of AMB-040 **Runs 5-6** (Kieran Connell's session, on Fable, 2026-11-21, merged 41e794f, c0cffa9; review rounds 6-7, no finding that changes a connection; claim released): **the ninth row y 17648 is bus N column 0**: `rd_b7` and `cdp4_n_s0` are one net on the track x 11200 down to the bottom bus, gating an inverter south of the R13 select buffer (x 15577-15895, y 17372-17491, under the stretch of `bd3`'s ground rail that `bd3` did not draw): `d7_out_n` = NOT `rd_b7` (firm), which `cdp4` run 11 carries into D7's pad cell (`d7_out_n`). The other seven columns are `cdp4` runs 4-11. **Left**: the track x 10485 north of y 17760; the pull-down under the rail x 6008-6055; the row y 17862 at the trunk hop (pads (12845,17862), (13172,17862)); the structure of AMB-040. **From `eof` run 69 (2026-11-24)**: the north end of the track x 10485 (piece J, the line `lc2` called w8450) is `eof_w16213` = NOT `rst_lat`, the reset in the other sense: the track is two nets, the break at one of its box stretches (AMB-060; `eof`'s Next (1)). **From `eof` run 70 (2026-11-24)**: the port "the track x 10485 on north" (10485,17760) is met by `eof`'s piece `t10484` (same name); the Not done item "`eof_w16213`'s track x 10485 north of y 17760" is done as far as the photos go: the track runs on north to the pad (10440,16215) with no load on it, one metal on the photos, and its north end is `eof_w16213` = NOT `rst_lat` (AMB-060; R56: re-read piece `w8450` and the line back to `lc2`). **From `bd3` run 4 (2026-11-28)**, a proposal for `trace/regs.txt`, not made (`regs`' file): line 372, `P 15512,17490 y17688` (`rsel13_buf`'s poly south of `bd3`'s port): the poly lies under T14's metal at x 15511-15529 at least down to y 17528 (review round 3: `tools/px.py row 17450 15490 15544 2 all`; no contact hole down to y 17528), centre about x 15520, 8 px east of the drawn line; geometry only as far as looked at; where it leaves T14's line further south, and its pad (15512,17688), were not looked at. `bd3`'s port moved to (15520,17500) and still meets this package's (10 px). **From `eof` run 79 (2026-11-30)**: piece `w8450`'s line is driven from the other end: it is `eof_w16213` = NOT `rst_lat` (the 38 px of the thin metal x 10484 over the latch node's box drawn `?M`; `lc2`'s contact that joined the line to the reset's copy taken out), on its way to latch B's data in the left-centre logic; port directions reversed. The piece's thirteen pads were not re-read (R56). Corrections in `notes/blocks/regs.md`. |
| `tc1` | 6400-8250 x 2500-4450 | top-centre random logic, upper half. **Done** (Matt Godbolt, runs 1-11 merged 2026-11-17; 54 transistors, 41 nets; claim released): the nine-gate island and its wiring, the bus field below it, ns1-ns6, the gate column on the rail x 6858-6906 (two wide drivers `tc1_o4020`, `tc1_o3740`, the inverter `tc1_o4280`, NOR cells A-D), the bus fan and all ten tracks of the top bus field. Every remaining wire end lies outside x 6750-8350, y 2500-4450 (ports in `ports.d/tc1.txt`). Open: AMB-020 (J4, J6 assumed; J5 not drawn), the notes' Ambiguities 12, 13, 17-19, a `?M` at (7152,2597) (plain `M` since run 12) **Run 12** (Matt Godbolt, 2026-11-27, on Fable, merged 673ea7b; piece `r8hi`; review round 1, no findings; wiring only, six joins, one uncertain item removed; claim released): the gap x 6400-6750 to `tl6` and the two poly ends east of x 8350 are drawn: **the four wires that end in the two two-bit decodes of the bottom-centre logic are R8's bits 4-7**: the wire `bc1` called s0 (the wire `tc2` called m6404) = `r8_b5_q`, the wire `bc1` called s1 (the wire `tl6` called p6187) = `r8_b4_q` (`bc1`'s decode: R8 bits 5,4, one line low for each of 00, 01, 10, the shape of the DISPTMG skew table), the wire `tl6` called p6101 (the wire `tc1` called bus2814) = `r8_b6_q`, the wire `tl6` called p6143 (the wire `tc1` called bus2858) = `r8_b7_q` (`bc2`'s decode: bits 7,6, the cursor skew), by aliases in `trace/tc1.txt`; `tcw_o3240` = the wire `tcw` called m6278; `tcw`'s rail x 6507-6557 and `tc1`'s ground rail are one metal (AMB-014); run 11's `?M` at (7140-7164, 2597) on bit 6's route is plain `M`. All eleven equations of the two decodes are firm. Open next: where the decode lines go (`bc1_dec00_n`, `bc1_dec10_n`; `bc2`'s three are followed by `bc2` / `bc4`); the wide vertical metal x 9130-9205 at y 2860-2950, drawn by no package; `tcw_o3240`'s source. |
| `tc2` | 6400-8250 x 4450-6400 | top-centre random logic, lower half. **Done as far as the photos allow** (dp111, four runs merged 2026-11-18; 17 transistors): one NOR `tc2_o5175` (one input `tc1_x1`), a set/reset latch `tc2_sr` with reset `hsw_eq_r3` (two `?P` joins: AMB-027), the five `rax` loads (`tc2_rxl`, AMB-011's loads), the crossing-field routes, rails and bands. Left: the latch's `?P` joins and `tc1_ns3`'s five `?M` crossings (AMB-028); two undrawn diffusion-coloured strips under the metal x 7195-7215 in `ras`'s selector ((7199-7224, 5711-5724), (7198-7224, 5885-5898)) and three small spots; the lines leaving the region (`ports.d/tc2.txt`) From the handoffs of 2026-11-20 (`tl4` runs 11-12, `busl` run 11): **the gate line of the latch `tc2_sr` is the buffered clock `ck_out`** (firm joins); the port `tc2_r5718` M (7533,6400) is followed by `busl` (piece `fd`) to the pad (7098,14525) and the row y 14524 at the foot of the left bus field (no tap; its north end, the poly row y 5718 east of x 8250, is not identified) **From `busl` run 15 (2026-11-21)**: the port `r8_b5_q` (6405,6400) is followed south (piece `ca`) to the foot row y 14827 of the left bus field, no tap. **From `cdp2` (2026-11-20)**: `tc2_sr_q`'s metal x 7922 south of y 6400 ends on a pad (7922,7040), the gate of `cdp2`'s inverter `tc1_ns3` = NOT `tc2_sr_q` (marked). **From `cdp2` (2026-11-20)**: `tc1_ns3`'s metal x 7661 south of y 6400 ends on the pad (7662,7083): its driver is `cdp2`'s inverter, `tc1_ns3` = NOT `tc2_sr_q` (marked). **From `busl` run 18 (2026-11-24)**: the wire `tc1` called p4308 is `ck_a` and the wire `tc1` called m6817 is `r4_b0_q` (the two polys south of y 6400 end on pads (6491,6759), (6538,6717)); `tc2` draws the two polys 4-5 px west of the clean shot (geometry only). |
| `dpad` | 17700-19838 x 5900-18900 | **done** (dp111, merged 2026-11-17; 119 transistors): the output cell placed x8 (`d#_pu`, `d#_pd`, push-pull fingers), input clamps x7 (grounded gate), the series strips, `d_hiz` end to end; AMB-003 closed. Left: the protection comb's inside, D7's protection and strip west of x 17920, `d#_out_n` outside the cells, `d_hiz`'s driver (probably the metal leaving it west at (17630,17085)) **From `cdp4` runs 7-11 (2026-11-21)**: all eight `d#_out_n` are driven by inverters of the read bus (D0 `dbus`, D1-D6 `cdp4`'s `cdp4_ro`, D7 `regs`), drawn into the pad cells' strip 4. **From `busc` run 1 (2026-11-27)**: `d_hiz`'s driver is traced (`d_hiz` = NOT `rd_data_e`, push-pull, below the data bus column); "probably the metal leaving it west at (17630,17085)" is right: the output joins `d_hiz`'s metal at (17641,17084). |
| `trunks` (continue) | whole die | **source of X** (`rst_a`: in the end-of-frame lead group, `eof` (b): S = `rst_ck` clocks the vertical control's latch pairs), clk_b, taps and upper ends; the end of S is found (`eof` run 2: on to `tl6`'s `rst_ck`) From `eof` run 4 (2026-11-19): `rst_a`'s three listed ends are followed and none is the driver (`notes/blocks/eof.md`, piece `isrc`) From `eof` runs 8-9 (2026-11-19): X (`rst_a`) is `lc2`'s first through line (x 6299): its driver is at or beyond `lc2`'s east edge (6450,8630); `ck_out #1` (`M 10320,17908 x10230`) runs on west of x 10230 to a pad at about (9770,17910) with a poly beyond to a pad (9595,17905): its end is not drawn From `eof` runs 10-11 (2026-11-19): **source of X: found**: it is `rst_a`, the buffered reset of `lc1`'s gate 5; `res_b` and `lpstb_b` do not end at `lc1`'s NOR but run on down the left-centre strips and the left bus field to (6366,15000) and (6408,15000) From `eof` run 18 (2026-11-20): **`ck_out #1` is drawn on west of x 10230 by `eof`** (piece `in350`): a pad (9769,17910), a poly to the pad (9596,17909), a metal to the pad (8598,17908), from which one metal goes north to unit W of the bottom-centre logic's column B (the latch behind the ripple counter's clock) and through the enable pads of a latch at (8882,16648), (8882,16867), and a poly west to the pad (8424,17908). **Four open ends of `ck_out`, not followed**: the metals north from the pads (9769,17910), (9596,17909), (8424,17908) (the last runs north to (8426,17693), west along y 17692 to (8142,17687) and north) and the poly west of (8424,17908) **From `busl` run 15 (2026-11-21)**: R4 is done for the one line in the left bus field between y 8995 and y 15000 (no tap); south of y 15000 and its poly cross-unders are open. **From `cdp4` run 12 (2026-11-21)**: `rst_lat`'s diagonal ends in a row y 17633-17653 through a pad (10852,17648) on the track x 10852 (drawn by `cdp4`); the row's west end turns south (port (10789,17700), not followed). The metal on the track position x 10810 south of y 16430 (a pad (10808,16430), south to `trunks`' piece at y 18458) is not `cdp4_w10808` (650 px of bare ground between); y 16430-18458 is undrawn. **From `eof` run 52 (2026-11-21)**: `h_eq_r1`'s diagonal to (10940,17598) is followed: a row y 17592-17612 west to a column x 10432-10448 north, the gate of the pull-down on `h_eq_r1_n` at (10548,17515) (`h_eq_r1` is an alias of `h_eq_r1`). **From `eof` runs 55 and 62 (2026-11-22/23)**: "ck_out #2" (`M 10311,17908 ... x10441 y16880`) ends on the pad (10439,17238); the stretch north of it was another metal, the output of the NOR `bc2_w14955` (the line was cut back to `y17238` by `eof`, cdc4d7d; R53). The metal `eof_w16560` lies on `rst_a`'s poly row y 17772 (x 10075 to the pad (10262,17770)) and column x 10225 (y 16820-16950) without a contact. **From `eof` runs 63-66 (2026-11-23)**: `rst_a`'s poly row y 16950 (drawn by `trunks` to x 10470) runs on to a cap at x ~10546 and is a gate of the NOR `eof_w16996` (drawn by `eof`); it does not cross under the rail. An undrawn bus metal at y 18420-18440 east of x 10806 (to x 10990 at least), between bus line L4 (y 18385) and L6 (y 18470): `eof_w16432` runs into it from the north at x 10811 (port (10850,18420-18440)); its source is open. **From `eof` run 71 (2026-11-25)**: the poly link from `rst_ck`'s stem foot to the pad (10895,18468) does not exist (`P 10796,18470 x10914` cut to `x10866`, b345eda); route items 4 and 5 of S are corrected in `notes/blocks/trunks.md`: the bus line L6 left piece (to x 11870) and gate g5 of the clock block are on `eof_w17734`, not `rst_ck`. `rst_ck`'s stem keeps the west pad (10810,18470) and the run west, whose first pads were read at 1x (R4). **From `bd1` run 3, `bd2` run 3 and `bd3` (2026-11-27)**: `rst_a`'s load at (13627,16626) is drawn (`bd1`); `cs_d`'s taps at about y 16815 and 17170 are (16384,16821) (band 1 of `dbus_le`'s NOR) and (16384,17169) (the read gate's band B), and `e_b`'s trunk has a tap at (16166,17037) (the E inverter), all drawn by `bd2`; `trace/trunks.txt` line 159 (line X) is drawn along y 16992 where its centre is y 16998 (`bd3`'s reviewer; geometry only, but a metal test along the drawn line reports false breaks). `bd1`'s survey of this package's lines for R4 is in the R4 row. **From `bd1` runs 4-5 (2026-11-28)**: of the `ck_out` rail x 13715's contacts, (13716,16490) and (13715,16711) are the enable gates of `bd1`'s latch on R0-half's match and (13716,16565) is the east end of this package's own wide poly row y 16520-16560 (R4's row has the count); line X is the output of `bd1`'s NOR `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`), so S (`rst_ck`) = NOT X is not a reset copy (R59). **From `eof` run 72 (2026-11-25/26, merged 2026-11-29)**: the 1x line from `bd1`'s inverter 2 by the contacts (13303,17688), (12850,17691) to (11288,17517) is re-read at 3-4x in three shots and found as drawn (piece `rl56`; R4, R56); L3 (`ck_out`) passes over the box (11833-11877, 18342-18386) between L3 and L4 with no contact (the block's Ambiguity 228): this package's correction of 2026-11-15 ("neither contact is there") stands at x 11850. **From `eof` run 73 (2026-11-29, merged 02dc91e)**: what this package's notes call `ck_a`'s second route (the L6 right piece x 12095-12740 from g6's output poly, the poly x 12733-12757 north, the contact (12631,16954) and the metal x 12603-12624 into the mid-right array's bottom row) is `ck_g6`'s, not `ck_a`'s: g6 is not on line A (believed until `eof` run 74 draws the column); gate g5 does not hold `ck_b` low (its output reaches g6's gate only). Corrections in `notes/blocks/trunks.md`. **From `eof` run 74 (2026-11-29/30, merged 7b73b4f)**: the route these notes took for a second `ck_a` entry at the mid-right array's bottom row is drawn by `eof` (piece `l3h`) and is `ck_g6`'s, no longer "believed": the end pad's contact is at (12739,18470), the poly column is x 12733-12756 with no tap under 32 metals, the pad at the array's foot is (12634,16952). R4: the bus metal y 18455-18480 from g6's pad to the end pad read by the two-chip test, as drawn. Corrections in `notes/blocks/trunks.md`. **From `eof` run 80 (2026-11-30, merged cea9728e)**: item 7 of this package's Not done ("the cell row at 6945-7540 x 18750-18940 that `clk` feeds") is done: two inverters, `clk_w_n` = NOT `clk`, `clk_w` = NOT `clk_w_n` (firm); the output goes north to the NOR that drives `ral_stb` and east (not drawn) to two gates of `bc1`'s group. Corrections in `notes/blocks/trunks.md`. |
| `bc2`, `bc3`, `bc4` | 9000-11000 x 14050-16300; 7000-9000 x 16300-18550; 9000-11000 x 16300-18550 | rest of the bottom-centre random logic, by part. Much of all three is drawn by `eof` (`trace/eof.txt`) and each part's own Not done list is older than that: **start with a survey of the part** (`tools/undrawn.py` on its region, `tools/railprof.py` down each rail) that lists every undrawn unit, then take it group by group. **`bc2`** partial (dp111 on Opus: R31; Matt Godbolt runs 2-12): the centre block and the six-input NOR `bc2_w15739`; its inputs, clears and enables are all found (`eof` runs 105-122). Known undrawn: three points at the pair under the W rail (`notes/blocks/bc2.md`, Corrections 2026-12-10); x 10000-10500 has little poly drawn. **`bc3`** done (Matt Godbolt, merged 2279ab0, 2026-12-17; nothing undrawn seen): the light pen synchroniser, three latches down the gate column x 7440-7960, y 15560-17500 (31 transistors and a capacitor, firm); left there: uncertain ties in `eof`'s copies of `tl1`'s units (x 8380-8680, y 16430-17430). **`bc4`** partial (Matt Godbolt runs 1-5; `eof` runs 109-119: two latches, the units under the W and E rails, the NOR that makes `cudisp_drv_in`). Known undrawn: the unit that `rst_lat`'s branch row gates east of (10572,17690), the diffusion (9060-9255, 16782-16997), the row y 17590-17612 west of x 9615 and its column, the M rail south of y 17560. History: journal 2026-12-05, 2026-12-10. |
| `bl1`, `bl2` | 4800-6500 x 15800-18650 | bottom-left random logic. **`disptmg_drv_in` no longer arrives undrawn**: `eof` run 27 drew it through this region's east edge to DISPTMG's pad driver (the poly row y 18462-18482 under the wide vertical metal x 6190-6238, a pad (6102,18472), a thin metal along y 18474, a pad (5583,18472), a poly column x 5578-5596 south). Seen beside it, other nets, not drawn: three poly columns under that thin metal at x 5773-5793, 5860-5878, 5950-5965 (south to pads at about (5775,18905), (5860,18855) and into a unit at x 5960-6060, y 18600-18900, the group that `trunks`' tap `P 6148,18962 y18850` enters); the wide vertical metal x 6190-6238 and the wide horizontal metal y 18515-18730 it joins; three horizontal metals y 18775-18820, 18850-18870, 18895-18915 (the last ends east on a pad at about (5770,18905)). Arriving from the north, drawn by `bl0` (runs 8-11, 2026-11-20) to where they enter: `rst_n` on a poly column x 5725-5745 at y 15800 (from the pad (5737,15759)); `eof_w16213`'s second branch on a poly row y 16703-16723 east of the pad (4823,16713) (port (4930,16713)); `clk_w`'s thin metal south of (6754,17000) (follower: a corner (6767,18040), east past (7417,18035)). The boxes, contacts and tracks of five of the six through lines `cdp3_cw_c6`..`cdp3_cw_c2` south of y 15800 (contacts (5299,15849), (5252,16496), (5211,16975), (5170,17453), (5126,17929); diffusion wires west into the left array) lie in this region and are drawn in `trace/bl0.txt`. The gate group south of y 15800 inside `bl0`'s U of supply metal is undrawn **From `bl0` run 12 (2026-11-20)**: six lines cross the region to the left array's lower rows (`mac8`..`mac13`, drawn). Seen beside them, not drawn: tracks that join the bundle from the east at y 15810-15850, 16240-16280, 16690-16740 and 16800-16900; a second poly row into each lower row of the array (pads (5322,17213), (5322,17405) and their like); a diffusion wire y 16056-16076 from a unit at x 5500-5560, y 16090-16190. **From `regs` run 4 (2026-11-20)**: `eof_w16213`'s second branch is followed from `bl0`'s port (4930,16713): the poly row y 16713, a column x 5845 and the row y 16800, ending as a gate band under the rail x 6008-6055 at y 16791-16810 (only the poly is drawn; the pull-down it gates is this package's), and from the pad (5909,16800) on south and east out of the region (the track x 6408). **From `busl` run 16 (2026-11-21)**: the VCC metal x 4953-5018 comes down the whole left bus field (one metal with `lc3`'s VCC, no contact in the field) and leaves at (4985,15000): undrawn south of there. **From `eof` runs 37-38 (2026-11-21)**: the two wires `eof_w15998`, `eof_w16218` cross this region (rows y 15796-15812, y 15840-15856, thin metals down the staircase x 5365-5677, rows y 17202-17222 / y 17399-17420) and two devices of `cap18`'s build sit on them (`cap998` on a tap pad (5627,16125), `cap218` at x 4850-5020, y 16700-16910), drawn by `eof`. Seen, not drawn: a pad (4778,17365) on the southern piece of the track x 4780, with a poly row y 17355-17375 east to the gate of a small transistor (box x 4850-4990, y 17275-17330, contacts (4865,17298), (4975,17300)). **From `eof` run 42**: a wide VSS metal y 16348-16391 leaves `bc1`'s west rail at (7294,16370) and crosses the bus field west (seen to x 6850; `eof` draws it to x 7200). **From `rdp1` run 2 (2026-12-17)**: two undrawn copies of the capacitor device of `cap18`'s build, at (4927,17300) (the transistor beside the pad (4778,17365), above) and (4927,17690), under the VCC rail x 4953-5018 (find them with `tools/findcell.py`, `notes/blocks/rdp1.md`, section B). |
| `tr1`, `tr2` | 11900-16400 x 3400-4500 | top-right logic rows: the VSYNC and HSYNC selection. **`tr1`** (11900-14150) partial: inverters A, B, C (dp111, on Opus: R31); the rest of its row is drawn by `eof` (runs 88-103): four latch cells x 12300-14208, two master-slave chains passing NOT `c4l_l3` (cells 1, 3 on `cdp4_w10808`, 2, 4 on `rst_lat`; cleared by `rst_c`), and `tr1`'s three outputs to them. Left: the cells' load ties (`?P`, `eof`'s Ambiguities 293-315); R31's review of A, B, C. **`tr2`** (14150-16400): `eof` drew x 14050-14970 (the VSYNC switch: wide transistors T, T2, T3, the NOR of the selects, two inverters, `tl4_w5068`'s inverter `eof_w14845`); the rest not started. Row history: the journal. |
| `busb`, `bustop` | 6500-13300 x 17000-18600; 11000-17000 x 3000-5300 | bus fields: follow the wiring between blocks and join their ports; `bustop`'s data bus part is done as `bust` (contributor packages, below); in `busb`, drawn by `eof` (runs 25-27, 2026-11-20): the DISPTMG driver's input (the NOR `disptmg_drv_in`) on the thin metal x 8468 (y 17603-18474), along the third bus line y 18473 west to (6262,18472) and on to the pad driver at (5587,18912); drawn by `tl4` (runs 11-12): the clock's metal from the pad (7641,17908) east to the pad (8317,17863), with its branch north along y 17824 to the track x 7840; `clk_w`'s thin metal arrives at (6754,17000) (`bl0`; follower: a corner (6767,18040), east past (7417,18035)); seen beside it and not drawn: the first of the three bus lines (y 18383; the middle one, y 18428, is `trunks`'), the rail x 7468-7516 and the wide metal south of y 18515 that it joins, the pads of the bus rows at x about 8424-8445, a diffusion wire x 6903-6917 and a poly column x 6943-6958 under the bus lines **From `eof` run 70 (2026-11-24), a lead**: a thin metal x 10441 enters from the north at (10441,18010) (`eof_w17734` = NOT `rst_lat`), turns east at y ~18295 onto a pad (10482,18295), poly row y 18286-18306 east under the rails x 10548-10598 and x 10722-10768 past x 10830; the corner of `ck_out`'s ring (10442,18342) is another metal 25 px south of it. **From `eof` run 71 (2026-11-25)**: the lead is drawn (piece `o734`): the poly row y 18288-18306 runs east under both rails (no gate) to x 10907, then a poly column x 10889-10907 south under bus line L4 and the bus metal y 18420-18438 into the pad (10895,18468), the west end of bus line L6's left piece (gate g5 of the clock block): all `eof_w17734`. Still not drawn: the bus metal y 18420-18440 east of x 10850 (`eof_w16432`). **From `eof` run 80 (2026-11-30)**: in `busb`'s field the thin metal y 18041 from the corner (6755,18041) to x 7000 and the poly column x 6953 from the pad (6950,18038) south through the field are drawn (`clk_w`, the CLK pin through two inverters). Not drawn: the metal's east part (end pad (7383,18037), a poly row to the pad (7557,18037), a metal to the end pad (7968,18037), a poly column north to the pad (7970,17775): the wire's east branch, seen); the column x 6790-6812; the strip x 6903-6922 from y ~18028 to a contact (6908,18555) on the upper supply band (a diffusion strip, not a poly column: review round 95; trap 39). **From `mra` run 13 (2026-12-12)**: the VCC trunk x 12890-12978 runs on south from `mra`'s port at y 17100 over the field's poly rows (seen to y 17340), undrawn. |
| `padring` | 0-19838 x 0-2650; 0-19838 x 18550-21025; 0-2400 x 2150-18900; 17700-19838 x 2150-5900 | the 40 pad squares (only MA3's is drawn) and the metal from each to its driver or protection cell; the supply rings; the two comb cells by LPSTB/RES (6380-6918 x 833-1280); whatever else in the bands is untraced. The output drivers in these bands are traced (`pads_out`); the bands overlap them **From `eof` run 80 (2026-11-30)**: the cell row at 6945-7548 x 18595-18956 (the three U-shaped poly gates above the CUDISP pad) is drawn by `eof`: two inverters, `clk_w_n` = NOT `clk` and `clk_w` = NOT `clk_w_n` (firm). The two supply bands over it are drawn only there, and which is which is named from the loads' orientation only (neither is followed to a pad: the block's Ambiguity 260). **From `rdp1` run 2 (2026-12-17)**: undrawn, one transistor each, of `cap18`'s build: (1951,14784) and (14272,18642); and the VSS plane's band east of x 17200, y 6634-6710. |
| `busc` | 13200-17750 x 16900-18560 | the bus field between the strobe logic (`bd1`-`bd3`) and the input buffer row, with a gate group at its east end (about x 16100-17000, y 16900-17500) and a block at x 17100-17700, y 17000-18400 below the data bus column; found by `tools/coverage.py` 2026-11-17, in no package before From `dbus` (2026-11-17): `d6_out_n` (west to a pad (17600,17340), then south by metal) and `d7_out_n` (north up the channel) leave the pad cells south of y 17000; `d7_in` south of y 17000 to D7's protection; `d7_c`'s metal west of x 16950; `d_hiz`'s driver, probably the metal leaving it west at (17630,17085). **From `cdp4` runs 5-13 (2026-11-21)**: `d6_out_n`, `d7_out_n` and the read bus through this field are drawn (`cdp4`, `regs`). Leads, undrawn: under the read bus a diffusion rectangle x 11513-11728 from y 18278 south, poly columns x 12732-12756 and x 13706-13730 (y 17750-18060); the poly from the west along y 18297 that turns south at (10897,18298) to `rst_ck`'s pad (10900,18470); a third line beside bits 6 and 7 (a pad (17065,17945), metal east along y 17950 to a pad (17430,17945), then north); `d7_c`'s metal west along y 16758 to a corner near (16838,16758) and south on x ~16840 to about y 17306; the gate cluster under `bd2`'s VSS rail at (15840-16260, 17100-17410) (readings in `notes/blocks/cdp4.md`, Not done) and the unit above `cdp4`'s `u6` (x 15840-16260, y 17260-17400). **From `busc` runs 1-2 (Matt Godbolt, 2026-11-27, on Fable; merged b854287; review rounds 1-2; claim released)**: the block x 17040-17450, y 17070-17965 is **the driver of `d_hiz`**, traced in full (10 wide transistors, no uncertain item; `notes/blocks/busc.md`): `rd_data_e_n` = NOT `rd_data_e`, `rd_data_e_b` = NOT `rd_data_e_n` (firm), `d_hiz` pulled up through three pull-ups gated by `rd_data_e_n` and down through two gated by `rd_data_e_b` (push-pull), so `d_hiz` = NOT `rd_data_e`: with `bd2` run 3, the chip drives the data pins exactly while E is high in a read of the data register by the selected chip (the pins' senses believed). Its supply metals are drawn (run 2): the VSS foot by the wide metal x 17468-17518 to `inrow`'s ground rail (which runs to x 17518, not 17480) and east to `dbus`' VSS trunk; VCC by the wide metal y 16974-17018 / x 16992-17060 to `dbus`' VCC rail (which runs to y 17018). Closed leads: the gate cluster under `bd2`'s VSS rail and the unit above `u6` (`bd2`'s E inverter and read gate), the third line beside bits 6 and 7 (`rd_data_e`). Left in the row: the VCC vertical south of y 17420 (unfollowed) and the other leads above. Proposals for other packages' files, not made: `trace/inrow.txt` line 8's comment "extent to the right not yet checked" (the rail ends at x 17518 on this metal); `dbus`' VCC rail could be drawn to y 17018. **From `bd2` run 11, `bd1` runs 4 and 6 and `bd3` runs 3-4 (Tom Seddon, 2026-11-28)**: the lead "`d7_c`'s metal west along y 16758 ... to about y 17306" is drawn (`bd2`: to a capacitor rectangle x 16824-16933, y 17213-17343); the poly column x 13706-13730 (y 17750-18060) is `bd1`'s wire `eof_w16432` (piece `out2`: on to a pad (13715,18078) and a diagonal thin metal). The R13 select buffer (x 15575-15895, y 17100-17376) inside this rectangle is `bd3`'s and is done. New leads: the column under `bd2`'s left ground rail below y 17400 (a land from y 17435 on); what lies under the supply rail x 16490-16541 south of y 17100 (`tools/railprof.py` says "diffusion" at y 17112-17251 and y 17282-17299, which it says of field too: trap 18); open green areas that no package draws at x 16990-17125, y 17150-17380 (`tools/opendiff.py 16940 17130 17130 17380` with every file loaded: six groups, 0% drawn), east of `d7_c`'s capacitor; the west-going bundle beyond x 14100 (`wr_r5`, `wr_r3`, `wr_r8`, `wr_r9`, `wr_r11`, `wr_r10`, `wr_r7`'s poly; drawn by `bd3` to x 14090, its ports). |
| `larr` (continue) | 2400-4780 x 6450-18550 | the left array: what the package's own row, `bl0`, `busl`, `tla`, `tl1` and `eof` leave. Drawn by others: two cells of the left column (`bl0`); the MA force line `rst_ma` on the track x 2690-2705 (`tl1`); most of the east column x 3874-4720 of the fourteen lower rows (`eof` runs 37-48: per row a pass transistor, a two-way selector, two loads and pull-downs, an inverter of line Y and a pull-down on it; line H is the compared line of the row above). **Left, by group** (survey a group once, then draw it whole): (1) **from `eof`: the cell north of each `eof_ld` transistor**, the box (4600-4635, 11662-11692 in row s1) and the poly column from it to the VSS-tied band y 11527-11545 (one cell, fourteen copies: the open ends `eof_nbox_s#`), with the three gap rows' west rows (ports (4095,14384), (4096,16032), (4096,18114)), the knot at rail F's fifth ring (4012,11872), `mac_clr_y`'s row east of the foot pad (3957,18255) and the channel below the array (x 4290-6200, y 18130-18480); (2) x 3900-4720 where two passes gave no consistent circuit (the reload path), and where `cdp3_g_c#`'s driver is; (3) the left column beside the nine upper rows (x 2480-2860, y 6700-10900) and those rows, a small unit east of the force line at fourteen places (x 2664-2760), the pull-ups of `larr_l0_g0` and `larr_l0_g1`, bit numbering. (4) **the gate group x 4200-4720, y 11040-11260**, south-east of `ur`'s `sl0`, between rail H (x 4259-4301, undrawn) and the VSS vertical x 4645-4695 (contacts about (4665,11065), (4662,11130)); `eof_gb`, `eof_ga` begin just south of it, `ur`'s `vss` ports are its north edge. `larr`'s row s0 carry-in is a constant 1 (`ur` run 2). Geometry: rails A and B are drawn beside their metal at the top (`notes/blocks/larr.md`, Corrections). R50 for the gaps' rows. History: journal 2026-12-10. |
| `bc1` (continue) | 7000-9000 x 14050-16300 | bottom-centre logic, upper left part: what `bc1`'s run 1 and `eof` leave. Drawn: the strobe driver; column A's decode of R8's bits 5,4, each line on to its gate on a DISPTMG term (`eof` runs 29, 126, 127); the west gate column under the rail x 7294-7342 (eight units) and column B (`eof`); under RL3 the two pull-down stacks that `clk_w` gates (`eof` run 131). Group (1), the gate column between RL2 and RL3, is done (`bc3`, 2026-12-17; drawn in `trace/bc3.txt` and `trace/eof.txt`). **Left: survey once (`tools/undrawn.py`, `tools/railprof.py`), then draw it whole**: (2) Column A below y 16000 and the bus: which lines and units are still undrawn is not listed anywhere current (`notes/blocks/bc1.md`, Corrections). History: journal 2026-12-10. |
| `rdp2` (continue) | 13350-16950 x 8100-10700 | routing zone y 9080-9560 and the upper bit order (`notes/blocks/rdp2.md`, Not done; x 16160-16950 above y 9440 is drawn); **what drives `r4_b0_q` and `r7_b0_q`**, two counter bus lines that have gates (`tc1_o2950`, `tc1_o4280`) and no driver: their east ends are `mrach`'s at (13425,9406) and (13425,9447), and `ucz`'s notes saw both go north through its nest (x 13590, x 13613-13655), undrawn. R77, R78. |
| `bw` (continue) | 10640-11480 x 6900-17200, and the lines that cross it west to x 5800 | the bus field's own twenty lines (surveyed; `notes/blocks/bw.md`, Not done), the far ends of the five lines from `wl`. Drawn since the survey: the read bus of R12-R17 (the eight-line bus; lower staircase from (11200,13330), upper to (11200,10664)), the lines x 10809 and x 10853 (`cdp4`), `rc_eq_r7` (`busl`, `eof` run 86), `wl_h0` (`eof` run 104), and the structure x 10530-11400, y 11740-12350 (`mra` run 8: two depletion loads, no contact of `wr_r12` or `wr_r14`; AMB-040). In `wl`, next to it, undrawn: bus line D's contact at about (11656,9317) and G's west end. To look at: `wr_r14`'s metal is dark at (11331, 12086-12098), unexplained. |
| `clock` (continue) | 9450-13100 x 18550-19950 | what the package's row above leaves (added to the queue 2026-11-19; a partial package with no queue row is picked by no one): the driver logic (the notes' first status line says surveyed, not traced; check against `trace/clock.txt`), the flagged joins (AMB-006, AMB-007), where `ck_out` goes left at y 19240-19262. See `notes/blocks/clock.md`, Not done **From `eof` run 71 (2026-11-25)**: g5's input is `eof_w17734`, not `rst_ck`: `ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`) (firm); the bus piece at y 18458-18480 is not on `rst_ck`, whose route west starts at the contact (10857,18383) on bus line L4 (corrections in `notes/blocks/clock.md`). What holds `ck_b` low is AMB-062. **From `eof` run 72 (2026-11-25/26, merged 2026-11-29)**: the bus piece y 18455-18480 on g5 runs 80 px east of g5's contact to an end pad (11852,18467) not drawn here (piece `cap5`, drawn in `trace/eof.txt`: a poly north into a buried-contact box between L3 and L4 and a plain diffusion rectangle, capacitance on g5's input; L3 has no contact on the box); line B across g6 shows 35 px without metal and an olive strip between g6's gate contact (11985,18760) and the tie box of g6's load (AMB-071, drawn as one line); the gate row g1-g6 and the bus pieces above it are R62 (from the stripped shots; `eof` run 73 has claimed g5, g6 and line B). For this package's file, geometry only: `M 11600,18455:11877,18480` is drawn 7 px past the end pad's ring. Corrections in `notes/blocks/clock.md`. **From `eof` run 73 (2026-11-29, merged 02dc91e)**: g5 and g6 are on neither phase line: the contact of line B on g6's gate poly (11985,18760) and line A's wide contact on g6's strip are not in the photos and are removed from `trace/clock.txt` (ec24d72); g6's pull-down drawn to its width, 130 (2b8a0ae); `ck_g5` = NOT `eof_w17734`, `ck_g6` = NOT `ck_g5` (firm); `ck_a` and `ck_b` are pulled only by the driver logic. R62 extended to every contact of this package's file (two of the two tested in g6 were absent). Left in `trace/clock.txt` for this package (geometry, no net differs): g6's tie box (the eof block's Ambiguity 233), the load gate's height, the strip's lower end (y ~18727, drawn to 18738), the cell `ckg_t`'s tie box (24 px too wide east at g1 and g5; three copies), the pull-down widths of g1-g5 (not looked at), the bus metal y 18455-18480 drawn twice (`M 12095,18455:12400,18480` and `M 12095,18455:12755,18480`, the second 10 px past the end pad's centre), no contact drawn on the end pad (12733,18467) (run 74's), and the comment near the file's end, "Gate 6's output does go up at x 12110 to the bus line below, which is ck_a": wrong (it is `ck_g6`). Corrections in `notes/blocks/clock.md`. **From `eof` run 74 (2026-11-29/30, merged 7b73b4f)**: the end pad's contact, at (12739,18470) (not (12733,18467)), is drawn by `eof` (piece `l3h`), with the poly column north to the horizontal counter's line L3; this package's bus metal y 18455-18480 drawn twice and 10 px past the pad's centre stands as geometry. Corrections in `notes/blocks/clock.md`. |
| `teststr` | 15000-17500 x 2400-3600; the die marking 11150-14700 x 2150-3050 | the process-monitor structures and the die marking: probably not connected to the circuit; trace them last, as unconnected devices, so that the transistor count is complete. The small cell once listed here (11600-12080 x 2150-2800) drives both sync pre-drivers and is drawn by `eof` (run 92); the wide band x 11289-11608 in the marking's west part is drawn by no package (`eof`'s Ambiguity 300) |
| R4 | `trunks` | whole die | every long run: taps and cross-unders along bus lines L3-L6 (y 18335-18470), the left bus field (x 6790-6870), the bottom trunk (y 18947), each "followed at 1x" stretch | read at 1x in the metal shot only; a tap in poly under a neighbouring line would not have been seen | open; what each partial pass read and every place still to read: `notes/blocks/trunks.md`, "Re-read R4: state" (moved there from this row 2026-12-01). Read so far: line S's contacts (`eof` run 2); the left bus field's line y 8995-15000 (`busl` run 15); the line from `bd1`'s inverter 2 to (11288,17517) (`eof` run 72); `clock`'s bus metal y 18455-18480 (`eof` runs 72, 74); `ck_out`'s rail x 13715 from the contact (13715,16562) north to the pad (13713,15931) (`eof` run 86). Left: taps in poly under neighbouring lines; four contacts bright in one metal shot only; `ck_out`'s open ends and its route west of (13715,16562); the left bus field south of y 15000; four 1x links on line S and `rst_ck`'s route west of (10810,18470); the stretches under interference colours; three diagonals to redraw. |
| R10 | `bc1` | the 13-line bus y 14354-14873, x 6400-9300 | each line end to end: where it changes between poly and metal and where one y holds two nets | line y 14526 is two nets split at the pads (7012,14522) and (7100,14522); bc1's notes treat each y as one line | open; **nine of the 13 lines followed end to end 2026-11-27** (Matt Godbolt, `bc1` piece `s01w` and `bc2` runs 3-5, reviewed): y 14394 (`r8_b6_q`, R8 bit 6), 14437 (`r8_b7_q`, bit 7), 14481 (`cur_eq_q_n`), 14524 (`tc2_r5718`), 14568 (`lc2_w9125`), 14611 (`lc2_w9079`), 14655 (`r10_b6_q`), 14832 (`r8_b5_q`, bit 5), 14875 (`r8_b4_q`, bit 4): metal with poly hops under the rails and wide metals, one net each, no tap; left: y 14698 (`rst_c`), 14741 (`lc2_w8907`), 14785 (`lc3_w9947`), 14914 (`rst_a`), which end west of x 9100 in `bc1`'s region. Same trap found again 2026-11-16 in the central datapath's channel 2 (every line steps down one position at x 7860-7960, and the top position holds three nets): any channel line used as a join must be followed through at 3x or more, not taken from its y |

## 2026-12-19 21:40 UTC  Handoffs applied: 27, of 2026-12-17 to 2026-12-19

Coordinator's pass by Tom Seddon's session (Claude Opus 5.5; coordination, no tracing). Applied and removed: `amr` run 5, `bc1`
run 2, `bc2` run 13, `bl1`, `busb`, `busc` run 3, `busl` run 20, `bustop`, `larr` runs 3-10, `padring` runs 1-7, `rdp2` run 2,
`regs` run 7, `tr1` run 2, `trunks` run 2. No claim is active: the last, `trunks`, was released at 21:15 UTC (Tom Seddon's
Fable quota is used up), although its handoff says it continues.

**Where the trace stands.** 2,518 nets, 5,401 transistors, 0 errors, 0 warnings; 1,466 of 1,643 equations firm (1,397 of 1,584 at
the refresh of 2026-12-17). Against the equations of that day's handoff pass none stopped being firm, renames apart. Open ends 46
to 13, undriven nets 33 to 4 (`tcw_b`, `tcw_o3240`, `tcw_o3820`, `tcw_m6320`: all in `tcw`'s and `fld`'s corner), uncertain items 726 to 655. Coverage: 92.3% traced, untraced and in no Queue row 0.2%; what the
picture still shows untraced is empty field, the die marking, the test squares and the die's edge.

```
utc	commit	transistors	nets	errors	warnings	firm	equations	uncertain	open_ends	undriven	rereads_open	rereads	queue_open	queue	handoffs	cost
2026-12-17 22:43	0a95bd65	5240	2516	0	0	1397	1584	726	46	33	68	79	25	40	1	9914
2026-12-19 21:38	4e80a4b9	5401	2518	0	0	1466	1643	655	13	4	68	82	11	41	0	10649
```

**What the batch established** (details: the block notes):
- The memory address counter is complete and firm: control lines from `rst_n`, `rst_lat` and two phases of `ck_out` (`bl1`), a
  static reload latch and a hold device per row, the carry between the groups, and the fourteen output stages each on its own
  row's compared line, so row s# is address bit # (`larr`).
- `r4_b0_q` and `r7_b0_q`, two lines with gates and no driver, are bit 0 of R4 and bit 0 of R7 (`rdp2`).
- All 40 pads, both supply rings and the input pins' protection are drawn; CLK's wire is firm (`padring`); D7 reaches its buffer (`busc`).
- R12's write strobe is firm, and with it all four of R12-R15 (`regs`).

**Applied**
- Master list: the rows of every package above, in the Queue and the first tables, replaced by what they are now; `bl0`, `tlb`, `tc1`,
  `tc2`, `dpad` and `eof` rewritten too, because `tools/brief.py` did not show them as done and every run read past them (several handoffs say so).
  **Open in the Queue: 11 of 41**: `cdp3` and `mal` (new work, below), `trunks` (re-reads: R4), `fld`, `tcw`, `bw`, `urch`, `rax`,
  `clock`, `teststr`, `verification`. The old text of the rows is in the entry before this one.
- Two small pieces put in the Queue: **`mal` (continue)**, the copy m13 whose VCC rail piece runs 60 px into the VSS band at the core's
  foot; **`cdp3` (continue)**, a 4 px gap between `cdp2`'s `db_b6` and `cdp3`'s bit line c1, one metal on the photo. Until that is drawn,
  bit 6 of the data bus is two nets in the netlist at R12-R15.
- Re-read list: R10, R76, R77 done; progress in R4, R6, R22, R31, R41, R46, R50, R52, R56, R66, R71-R75, R78, R79. New: **R80** (the thin
  track of the right datapath's latch cell: in which row is each column's bridged?), **R81** (joins made firm because a band is "too
  narrow for a gap"), **R82** (field called in the bottom band from chip 2's stripped shot).
- R81 takes in more than `larr`'s handoff asked: the 18 ties that `tr1` run 2 made firm rest on the same kind of measure, made two days before
  `larr` run 6 found that a certain two-net junction can be as narrow. They had a negative control, so nothing is said to be wrong.
- Tracing guide: the sentence on `tools/cdp1_ring.py` corrected; traps 11 and 21 extended; traps 45 (the protection cells' lesson) and 46
  (a narrow band is not a join) new; six tools listed.
- Ambiguities: AMB-005, AMB-040, AMB-046 resolved, AMB-038 closed; AMB-002, AMB-020, AMB-050, AMB-051, AMB-054 updated; AMB-076 new (`bc2`'s
  `cap16b`).
- Corrections in 33 block notes, in the port files of `mra`, `tlb`, `dbus`, `bd3`, `bl0`, `eof`, and in three trace files' comments (`mal`, `r9c`,
  `pads_in_top`: no geometry). `notes/operation.md`: D7's pin join and R3's bits 6 and 7.
- `clock`'s geometry list, until now spread over the master list and four handoffs, is at the end of `notes/blocks/clock.md`.
- Floor plan: 29 coarse pad boxes, the LPSTB/RES protection, the bottom-left and the top-right logic blocks out of `floorplan.txt`, D7's old
  line out of `floorplan.d/dpad.txt`; the fragments have them.
- `tools/bd1_audit.py` no longer stops on a contact within 4 px of its tile's edge (`bc1`'s report).

**Looked at on the photos** (`cache/scratch/refresh/h1219_*.png`): a row of `larr` with the reload latch and the hold device; the bridge in
`r7_b0`'s cell and the nest; `bl1`'s column; CLK's wire with the capacitor and the large diffusion; D7's protection: as drawn. And
the loose ends the handoffs left to anyone: the "hole" at (7144,15788) is a stain, no contact; the second contact at (8532,15510) is
there (same net); the two thin metals x 2372 and x 2415 that `padring` run 3 found undrawn are `larr`'s since its runs 5-6; `tc2`'s two
"undrawn strips" are the west ends of `ras`' selector diffusions (width only: R22).

**For the owner**
- Are the die edge's stripes and the three alignment marks to be drawn at all? They join nothing (`padring`).
- Two proposals from `tr1`'s handoff on the cost report, not applied, since they change the workflow or a shared tool's rule: that `/trace6845` ship
  a named fix to another block's file after the package's own files or in the same call; and that `tools/costs.py` skip commits that touch
  no package file when it books a response to "the next commit" (its gate check 8b had failed with "models seen: none").

**Left for the refresh** (`/refresh6845` was not run; names unchanged): `cnt_bus_b` -> `r4_b0_q`, `cnt_bus_c` -> `r7_b0_q`, `rdp2_t13714` -> `r7_b0_q`;
`cdp4_in6_s3`..`cdp4_in6_s6` -> `cdp3_g_c4`..`cdp3_g_c7`; `larr_z_s#` with `eof_wstrap_s#`, one net now; `larr_vm1` clear, `larr_vm2` count, `larr_vm3` load,
`mac_ck_lo`/`mac_ck_hi` the phases for `ck_out` low and high, `mac_clr_y` the reset's pull-down of line Y; with what the last refresh left (R10's and
R11's bits, the light pen latches). In `notes/operation.md`: the header's counts, the capacitor on `clk_n`, the rectangles on `rs_b`, `rs_c`, `cs_b`, `cs_c`.

## 2026-12-19 22:01 UTC  The die edge's stripes and the alignment marks are to be drawn

Answers the first question under "For the owner" in the entry before this one (Tom Seddon, 2026-12-19: "Add them"). They go into the
Queue row `teststr`, with the test structures and the die marking: drawn last, since as far as read they join nothing and change no
equation. The run that takes them first reads whether the stripes are separate from the VSS ring all the way round. `padring` now waits
only on `mal` (continue).

## 2026-12-19 23:26 UTC  Refresh

The twenty-fourth refresh, run by Tom Seddon (a collaborator's session, their main checkout, Claude Opus 5.5;
coordination, no tracing), the first since 2026-12-17 22:45 UTC. It takes in the 27 handoffs applied at 21:40
UTC. No one else pushed during the run.

**The lock**: `tools/claim.py take rename` was refused at first ("not on the master list"): it looks for the
name in backticks, and the master list's `rename` row had it without. The row has them now (d6260619).

Renames, in batches, each checked with `tools/names.py compare` against one snapshot taken before the first
(98 nets renamed in all, only names changed; 2,518 nets, 5,401 transistors, 0 errors, 0 warnings throughout).
Old names are under the glossary's Former names.

- Second names on firm pieces: `cnt_bus_b` -> `r4_b0_q`, `cnt_bus_c` -> `r7_b0_q`, `rdp2_t13714` -> `r7_b0_q`, `cdp3_c_wr` -> `wr_r12`, `amr_ob_c2` -> `c4l2`, `cdp1_l4632` -> `c4l2`, `cdp1_l4676` -> `c4l3`, `eof_w14566` -> `tc1_o4020`, `cdp4_ld` -> `bc1_ld_a`, `cdp2_trk_s3` -> `rax_o4`, `cdp2_a_s3_bus` -> `db_b4`, `cdp2_c_s3_bus` -> `db_b4`, `cdp2_trk_s4` -> `rax_o3`, `cdp2_a_s4_bus` -> `db_b3`, `cdp2_c_s4_bus` -> `db_b3`, `cdp2_trk_s5` -> `rax_o2`, `cdp2_a_s5_bus` -> `db_b2`, `cdp2_c_s5_bus` -> `db_b2`, `cdp2_trk_s6` -> `rax_o1`, `cdp2_a_s6_bus` -> `db_b1`, `cdp2_c_s6_bus` -> `db_b1`, `cdp2_trk_s7` -> `rax_o0`, `cdp2_a_s7_bus` -> `db_b0`, `cdp2_c_s7_bus` -> `db_b0`.
- R10's and R11's bits (the template of cell `cdp2_lat` now takes the whole stem as its tag; each cell checked in the extraction, its write strobe and its data bus line): `lc3_w9299` -> `r10_b5_q`, `lc3_e9756` -> `r10_b6_q`, `cdp2_a_s3_a` -> `r11_b4_a`, `cdp2_a_s4_a` -> `r11_b3_a`, `cdp2_a_s5_a` -> `r11_b2_a`, `cdp2_a_s6_a` -> `r11_b1_a`, `cdp2_a_s7_a` -> `r11_b0_a`, `cdp2_a_c_s1_a` -> `r10_b6_a`, `cdp2_a_c_s2_a` -> `r10_b5_a`, `cdp2_a_c_s3_a` -> `r10_b4_a`, `cdp2_a_c_s4_a` -> `r10_b3_a`, `cdp2_a_c_s5_a` -> `r10_b2_a`, `cdp2_a_c_s6_a` -> `r10_b1_a`, `cdp2_a_c_s7_a` -> `r10_b0_a`, `cdp2_a_s3_n2` -> `r11_b4_n2`, `cdp2_a_s4_n2` -> `r11_b3_n2`, `cdp2_a_s5_n2` -> `r11_b2_n2`, `cdp2_a_s6_n2` -> `r11_b1_n2`, `cdp2_a_s7_n2` -> `r11_b0_n2`, `cdp2_a_c_s1_n2` -> `r10_b6_n2`, `cdp2_a_c_s2_n2` -> `r10_b5_n2`, `cdp2_a_c_s3_n2` -> `r10_b4_n2`, `cdp2_a_c_s4_n2` -> `r10_b3_n2`, `cdp2_a_c_s5_n2` -> `r10_b2_n2`, `cdp2_a_c_s6_n2` -> `r10_b1_n2`, `cdp2_a_c_s7_n2` -> `r10_b0_n2`, `cdp2_a_s3_q` -> `r11_b4_q`, `cdp2_a_s4_q` -> `r11_b3_q`, `cdp2_a_s5_q` -> `r11_b2_q`, `cdp2_a_s6_q` -> `r11_b1_q`, `cdp2_a_s7_q` -> `r11_b0_q`, `cdp2_a_c_s1_q` -> `r10_b6_q`, `cdp2_a_c_s2_q` -> `r10_b5_q`, `cdp2_a_c_s3_q` -> `r10_b4_q`, `cdp2_a_c_s4_q` -> `r10_b3_q`, `cdp2_a_c_s5_q` -> `r10_b2_q`, `cdp2_a_c_s6_q` -> `r10_b1_q`, `cdp2_a_c_s7_q` -> `r10_b0_q`.
- The memory address counter's bits and control lines (`larr` run 6, `bl1`): `larr_vm1` -> `mac_clr`, `eof_ypd` -> `mac_clr_y`, `larr_vm2` -> `mac_cnt`, `larr_vm3` -> `mac_ld`, `larr_vm5` -> `mac_ck_lo`, `larr_vm6` -> `mac_ck_hi`, `bl1_vm5_n` -> `mac_ck_lo_n`, `bl1_vm5_dly` -> `mac_ck_lo_dly`, `bl1_vm6_n` -> `mac_ck_hi_n`, `bl1_vm6_dly` -> `mac_ck_hi_dly`, `cdp4_bus_s0` -> `mac7`, `cdp4_bus_s1` -> `mac6`, `cdp4_bus_s2` -> `mac5`, `cdp4_bus_s3` -> `mac4`, `cdp4_bus_s4` -> `mac3`, `cdp4_bus_s5` -> `mac2`, `cdp4_bus_s6` -> `mac1`, `cdp4_bus_s7` -> `mac0`, `cdp3_g_c2` -> `mac13`, `cdp3_g_c3` -> `mac12`, `cdp3_g_c4` -> `mac11`, `cdp3_g_c5` -> `mac10`, `cdp3_g_c6` -> `mac9`, `cdp3_g_c7` -> `mac8`, `cdp4_in6_s3` -> `mac11`, `cdp4_in6_s4` -> `mac10`, `cdp4_in6_s5` -> `mac9`, `cdp4_in6_s6` -> `mac8`, `larr_z_s0` -> `eof_wstrap_s0`, `larr_z_s1` -> `eof_wstrap_s1`, `larr_z_s2` -> `eof_wstrap_s2`, `larr_z_s3` -> `eof_wstrap_s3`, `larr_z_s4` -> `eof_wstrap_s4`, `larr_z_s5` -> `eof_wstrap_s5`, `larr_z_s6` -> `eof_wstrap_s6`, `larr_z_s7` -> `eof_wstrap_s7`, `larr_z_s8` -> `eof_wstrap_s8`, `larr_z_s9` -> `eof_wstrap_s9`, `larr_z_s10` -> `eof_wstrap_s10`, `larr_z_s11` -> `eof_wstrap_s11`, `larr_z_s12` -> `eof_wstrap_s12`, `larr_z_s13` -> `eof_wstrap_s13`.
- The light pen flag and its three latches (`bc3`): `bl0_w17610` -> `lp_flag`, `bc3_w17165` -> `lp_q1`, `bc3_w17299` -> `lp_q1_n`, `bc1_ld_in2` -> `lp_q2`, `bc3_w16430` -> `lp_q2_n`, `bl0_w17687` -> `lp_q3`, `bc1_ld_in1` -> `lp_q3_n`.

**Catch-up for branches in flight**: after merging main, run (pairs: old -> new) `tools/rename.py cnt_bus_b r4_b0_q cnt_bus_c r7_b0_q rdp2_t13714 r7_b0_q cdp3_c_wr wr_r12 amr_ob_c2 c4l2 cdp1_l4632 c4l2 cdp1_l4676 c4l3 eof_w14566 tc1_o4020 cdp4_ld bc1_ld_a cdp2_trk_s3 rax_o4 cdp2_a_s3_bus db_b4 cdp2_c_s3_bus db_b4 cdp2_trk_s4 rax_o3 cdp2_a_s4_bus db_b3 cdp2_c_s4_bus db_b3 cdp2_trk_s5 rax_o2 cdp2_a_s5_bus db_b2 cdp2_c_s5_bus db_b2 cdp2_trk_s6 rax_o1 cdp2_a_s6_bus db_b1 cdp2_c_s6_bus db_b1 cdp2_trk_s7 rax_o0 cdp2_a_s7_bus db_b0 cdp2_c_s7_bus db_b0 lc3_w9299 r10_b5_q lc3_e9756 r10_b6_q cdp2_a_s3_a r11_b4_a cdp2_a_s4_a r11_b3_a cdp2_a_s5_a r11_b2_a cdp2_a_s6_a r11_b1_a cdp2_a_s7_a r11_b0_a cdp2_a_c_s1_a r10_b6_a cdp2_a_c_s2_a r10_b5_a cdp2_a_c_s3_a r10_b4_a cdp2_a_c_s4_a r10_b3_a cdp2_a_c_s5_a r10_b2_a cdp2_a_c_s6_a r10_b1_a cdp2_a_c_s7_a r10_b0_a cdp2_a_s3_n2 r11_b4_n2 cdp2_a_s4_n2 r11_b3_n2 cdp2_a_s5_n2 r11_b2_n2 cdp2_a_s6_n2 r11_b1_n2 cdp2_a_s7_n2 r11_b0_n2 cdp2_a_c_s1_n2 r10_b6_n2 cdp2_a_c_s2_n2 r10_b5_n2 cdp2_a_c_s3_n2 r10_b4_n2 cdp2_a_c_s4_n2 r10_b3_n2 cdp2_a_c_s5_n2 r10_b2_n2 cdp2_a_c_s6_n2 r10_b1_n2 cdp2_a_c_s7_n2 r10_b0_n2 cdp2_a_s3_q r11_b4_q cdp2_a_s4_q r11_b3_q cdp2_a_s5_q r11_b2_q cdp2_a_s6_q r11_b1_q cdp2_a_s7_q r11_b0_q cdp2_a_c_s1_q r10_b6_q cdp2_a_c_s2_q r10_b5_q cdp2_a_c_s3_q r10_b4_q cdp2_a_c_s4_q r10_b3_q cdp2_a_c_s5_q r10_b2_q cdp2_a_c_s6_q r10_b1_q cdp2_a_c_s7_q r10_b0_q larr_vm1 mac_clr eof_ypd mac_clr_y larr_vm2 mac_cnt larr_vm3 mac_ld larr_vm5 mac_ck_lo larr_vm6 mac_ck_hi bl1_vm5_n mac_ck_lo_n bl1_vm5_dly mac_ck_lo_dly bl1_vm6_n mac_ck_hi_n bl1_vm6_dly mac_ck_hi_dly cdp4_bus_s0 mac7 cdp4_bus_s1 mac6 cdp4_bus_s2 mac5 cdp4_bus_s3 mac4 cdp4_bus_s4 mac3 cdp4_bus_s5 mac2 cdp4_bus_s6 mac1 cdp4_bus_s7 mac0 cdp3_g_c2 mac13 cdp3_g_c3 mac12 cdp3_g_c4 mac11 cdp3_g_c5 mac10 cdp3_g_c6 mac9 cdp3_g_c7 mac8 cdp4_in6_s3 mac11 cdp4_in6_s4 mac10 cdp4_in6_s5 mac9 cdp4_in6_s6 mac8 larr_z_s0 eof_wstrap_s0 larr_z_s1 eof_wstrap_s1 larr_z_s2 eof_wstrap_s2 larr_z_s3 eof_wstrap_s3 larr_z_s4 eof_wstrap_s4 larr_z_s5 eof_wstrap_s5 larr_z_s6 eof_wstrap_s6 larr_z_s7 eof_wstrap_s7 larr_z_s8 eof_wstrap_s8 larr_z_s9 eof_wstrap_s9 larr_z_s10 eof_wstrap_s10 larr_z_s11 eof_wstrap_s11 larr_z_s12 eof_wstrap_s12 larr_z_s13 eof_wstrap_s13 bl0_w17610 lp_flag bc3_w17165 lp_q1 bc3_w17299 lp_q1_n bc1_ld_in2 lp_q2 bc3_w16430 lp_q2_n bl0_w17687 lp_q3 bc1_ld_in1 lp_q3_n`, then restore the journal, the master list and the glossary's Former names from `origin/main` if the tool rewrote records there.

`notes/operation.md`: 1,466 of 1,643 equations are firm (1,397 of 1,584 at the last refresh); none stopped
being firm, 14 became firm and 59 are new, all firm. What changed on the page:

- **The fourteen compared lines are the memory address counter's bits, and the rows drive them** (firm;
  "believed" until now): so the NAND of the R14 and R15 comparators is the cursor match, and R12 and R13 are
  the address the counter reloads, by way of the rows' reload latches.
- **A correction**: the page, the glossary and `eof`'s notes called R13's lines `cdp3_hw_c#` (and R12's
  `cdp3_cw_c#`) "inverted". By the equations they carry the bit as the bus wrote it, the sense of the
  counter's bits and of R14 and R15. The page and the glossary are corrected; a line at the end of
  `notes/blocks/eof.md` says so for its older sections.
- R10's and R11's data joins are firm for all bits; the CLK pin's join to its buffer is firm; the light pen's
  third latch is complete.
- Still open there: in which character the address counter's reload choices are made, and the rest of "Not
  established at all".

Figures: coverage 92.3 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in no Queue row
0.2 %. 0 names outside the glossary, 0 open joins. `out/` rebuilt; the floor plan was looked at round the left
array and the bottom-left corner.

**Left unrenamed on purpose**:

- `cdp2_w7128`, `cdp2_w7272` ("RA <= R11": AMB-048); `tc1_w1` (the name would rest on the datasheet);
  `tc2_sr_s` (one label lies behind an uncertain item, AMB-075).
- `larr_cin_s0` (the constant carry into two counters); `cdp3`'s bit line c1 (drawn 4 px short of `db_b6`: geometry,
  the Queue row `cdp3`).
- Names joined only through an uncertain item (`names.py candidates`, section 2: `bd2_w15540`, `bd2_x`,
  `bd2_w15872`, `bd1_q2`, `bd1_q3`, `eof_w16432`, `cdp2_w6845s`, `tl1_w5978` and others), and pin names made
  by cell templates, which stay as aliases.

## 2026-12-20 21:31 UTC  Dashboard: finished packages shown as "to do" (issue #25); four master-list rows cut

Run by Tom Seddon's session (Claude Opus 5.5; coordination, no tracing), at the user's request.
[Issue #25](https://github.com/waitingforvsync/hd6845-trace/issues/25): the dashboard showed 42 packages to do,
22 partly done, 26 done and 82 of 82 re-read items open. `tools/dashboard.py` read an empty status for every row
of the Queue table, which has no Status column (all 41 rows "to do", 30 of them done), and did not recognise a
bold `**done**` status in the Wave 1 table or the Re-read list. Fixed: a Queue row is done when its text begins
with "done", the rule `tools/progress.py` uses; asterisks are ignored in a status; a partly done Queue row's entry
shows its text. Four Wave 1 rows whose Status began "partial" or "not traced" although their packages are done
(`tla`, `bd2` (rest), `bd1`, `bd2`) now begin with "done" and are cut to about 600 characters. The page should now
show 70 done, 20 partly done, 0 to do and 68 of 82 re-reads open. R1 stays "done above y 16740": its remainder is
in the rows of `bd1` and `bd1`-`bd3`.

Not changed (the issue's open points): the XP table counts a prefix once per row, and 23 prefixes are on two
rows, so its "packages done" rise (for example 17 to 57); "ambiguities open" (56 of 76) is read from the headings
of `notes/ambiguities.md`, not checked; whether the Wave 1 row `pads` is done, not checked.

The four rows as they stood at 606a0e43, for reference:

| `tla` | 2440-5060 x 2940-5640 | the three gate clusters of the vertical control and their bus fields | partial (62 transistors; dp111's run merged 2026-11-17): adds the west column's inverting two-way selector `tla_w3417` (one data input is `amr_eq_r3`, the VSW match), two inverters, a second transistor on `rcs_u3425` (its gate had no connection found then: AMB-022, resolved 2026-11-30, the gate is `rcs_b1`). Left: the west column y 3590-4940, thin W's contacts and end, that gate's feed, the far ends of `c4l3_co` and `tla_w3417`, a poly continuing `rcs_c1`'s line, the middle and right clusters, bus pieces (`notes/blocks/tla.md`) From `tl1` (2026-11-17): `rcs_e4`'s driver is the wide NOR in `tl1`; two of `tla`'s VCC boxes need correcting (`D 2785,4190:2842,4262` is the upper part of one diffusion y 4188-4338 with three contacts, `tl1` draws the lower part; `D 2785,3540:2842,3612` ends at about y 3590): geometry, to do when `tla` is next worked (R29). From `tl2`, `tl3` (2026-11-18): `rcs_cond` = NOR(`rcs_cond_n`, `tl3_w3982`) (AMB-009 resolved; `trace/tla.txt` fixed); `rcs_cond_inv` is the output of an inverter in `tl2` (AMB-031); `rcs_in1` = NOT `rcs_mv` and the transistor under gate `rcs_mu` is `rcs_mn3852`'s (`trace/tla.txt`'s column split; AMB-013); `rcs_mn3852`'s upper gate and load drawn by `tl3`; `rcs_mv`'s driver is `tl3`'s NOR at y 4345-4514; bus line E is driven from `tl4` (`rcs_e3`). Re-read items R38-R42 name `tla` first. Runs 2-14 (Tom Seddon, 2026-11-28/29, on Fable; claim released): **done** (Queue row `tla` (continue)); the Left list above is worked off: the west column's loads and thin metal W (runs 8-10, 13: W is the top of `sl_l3`'s line, `sl_l3` = NOT `rcs_u3288`, marked: AMB-033), the gate `tla` called iso2958 (run 5: its gate is `rcs_b1`, believed: AMB-022), the far ends of the wire `tla` called w3376 (`c4l3_co`, firm; run 13) and `tla_w3417` (`tl4`'s metal; run 11), the bus pieces (run 11), the poly beyond `rcs_c1`'s line (run 12: no poly runs on beyond a drawn end); nothing of the file's own is left (run 14). |
| `bd2` (rest) | 16370-16800 x 15400-16450 | the loads of the gate group right of the bundle, where `wr_data_e_n` goes, the gate band `bd2_x`, the right-hand column | not traced; observations of 2026-11-16 at the end of `notes/blocks/bd2.md`. **Decides what closes the write strobe when E falls** (jsbeeb issue 1866) From `dbus` (2026-11-17): the five `d#_out_n` polys (# = 1-5) and `rd_b0`'s metal arrive from the east at x 16817-16950, y 15826, 15954, 16085, 16214, 16344 and (16950,16712): their drivers are expected in the right-hand column; a second staircase of pads at about (16862,15990), (16905,16125), (16950,16255) not looked at; `d4_c`'s pad (16946,14345) and `d5_b`'s pad (16898,14757) with their capacitor rectangles lie on the boundary. From `dlat` (2026-11-17): `dbus_le` does not end at (16772,15800); it runs on south along x 16774 (seen to y 16104) over the west ends of `d5_out_n`, `d4_out_n`, `d3_out_n` (buried contacts onto diffusions leaving west: those lines' drivers' outputs); the enable's driver is further south. **Done 2026-11-28** (`bd2` runs 4, 5 and 11, Tom Seddon, with `dlat` and `cdp4`): the gate group's loads, `wr_data_e_n` (the true side of the address strobe's latch), `bd2_x` (that node's own load poly), the right-hand column (`cdp4`'s data output inverters, `dlat`'s latches, `d7_c`'s capacitor and two spare rectangles). See the Queue row `bd1`-`bd3`. |
| `bd1` | 13000-14100 x 14700-17100 | strobe channel of 18 vertical tracks plus one gate column at x 13700-14080 | partial (runs 1, 2; about 36 transistors of its own): strobes R0-R7 to the north edge; driver of line X and two big inverters of it; in the gate column y 15385-15850 an inverter and a latch gated by NOT X (upper half complete, lower half's load and the feedback link not traced). Left: gate column y 15850-16125 and 16280-16900 (everything ck_out feeds), tracks k7 and k8 (which carry the R0 and R1 match lines from rdp3) beyond their first jog; expect about 5 images per gate at 4-6x From `eof` run 7 (2026-11-19): the lower half's load and the feedback link are traced (`eof`, piece `r4lat`; tie uncertain): the latch is complete, `bd1_q` is `bd1_n2`; the gate column's untraced parts are y 15850-16125 and 16280-16900. "The features of the two chips do not line up within 10 px" east of the ground rail was the clean shot inverted (R42, trap 28) From `eof` run 8 (2026-11-19): the "pull-down of `bd1_k` (old name)" is N2's third pull-down and `bd1_k` is the latch's output `bd1_n2`: `bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1` OR `rst_a`); `rst_a`'s metal x 13630 has a contact `bd1` does not draw, at (13627,16626), with a poly east along y 16622 into the untraced part of the gate column; the dense group y 15880-16125 is not on the latch's path From `eof` run 14 and `busl` run 7 (2026-11-19): the latch's output `bd1_n2` is drawn to its one load, the inverter that makes `rcs_e3` (`tl4`); line X is the reset copy `rst_a` Runs 3-6 (2026-11-27/28): the gate column y 15100-16815 is done (Queue row `bd1`-`bd3`); line X (`rst_a_n`) = NOR(`rst_a`, `h_eq_r0_q_n`), so its three inverses are not reset copies (R59). |
| `bd2` | 15850-17000 x 14700-17100 | bus control logic right of the select gates | partial (runs 1, 2): the common strobe is the output of a D latch open while E is high, set by NOR(rw_d, NOT rs_d (believed), cs_d); the address register load strobe is gated by E AND NOR(rw_d, rs_d, cs_d) OR an unknown x. bd3's 'NOT e_b' reading refuted by measurement. Left: source of x, three loads, the column below y 16680, the right-hand column Runs 3-11 (2026-11-27/28): done as far as the photos allow (Queue row `bd1`-`bd3`); the address register load strobe is a latch of `wr_addr_sel` open while E is high (AMB-067); x is `wr_data_e_n`. |

## 2026-12-20 22:09 UTC  Ambiguity register: 11 entries marked resolved (56 -> 45 open)

Run by Tom Seddon's session (Claude Opus 5.5; coordination, no tracing), at the user's request; richtw1 told.
The dashboard showed 56 of 76 ambiguities open. It counts an entry as resolved only when its heading says
"(resolved". Every open entry was read against its own text, the block notes, the trace files and the
extraction (`cache/scratch/refresh/eq_after.txt`, `tools/unsure.py`). 11 are marked resolved, each with a
dated line saying how; the page should now show 45 of 76 (44 open, 1 assumed).

- Resolved in their own text, headings not updated: AMB-038, AMB-039, AMB-042 (2026-11-20), AMB-055
  (2026-11-21, `eof` run 46), AMB-058 (2026-11-24, as far as the photos go; its remainder is AMB-061, open).
- Resolved as read, as AMB-033 was (the adopted reading no longer rests on an uncertain item; what the photos
  cannot exclude stays written in the entry): AMB-060 and AMB-072 (`eof` runs 84-85, 2026-12-01).
- Settled by later tracing: AMB-057 (`eof` run 128 drew the stretch plain, 2026-12-09); AMB-053 (its "would
  settle it" met by `larr`'s reload latch, 2026-12-17); AMB-045 (the row y 8863 is `cur_eq_q_n`, driven,
  2026-12-17) and AMB-044 (the row is `mac6`, driven), both as AMB-039 was: a contact would join two driven
  nets.
- Updated, still open: AMB-019 (the five `?M` stand, not re-read; no join of named nets rests on them any
  more).
- Kept open on purpose: the photo-limit entries with `?` items still drawn (AMB-049's neck and AMB-056's four
  `?M` among them, though logic now supports their readings), AMB-051 (the capacitor reading, which the found
  driver of `eof_w16040` supports but does not prove), and entries in packages still open (`tcw`, `fld`,
  `rax`).

Also corrected to match: `notes/operation.md` (the DISPTMG rows' south node, AMB-053, no longer "marked"; the
line on the `ck_out` track's crossing no longer calls AMB-039 marked) and two glossary rows (`clk_w`'s way up
the left bus field, firm since `eof` run 85, not "marked by four `?M`").

## 2026-12-20 22:37 UTC  Ambiguity register: every open entry labelled by what will settle it

Run by Tom Seddon's session (Claude Opus 5.5; coordination, no tracing), at the user's request. Every open or
assumed entry of the register now ends with a fixed line **Settle by: LABEL.** and a sentence saying why; the
labels are defined in the register's header: trace, simulate, harmless, new evidence. The user's point that a
test program on a real BBC Micro is the ideal reference for the behaviour of the real silicon moved most
entries that need "a sharper shot" or "another die" into **simulate**: wherever the readings make the chip
behave visibly differently, a program can decide between them.

The 45: trace 14 (AMB-010, 011, 014, 015, 016, 019, 020, 024, 026, 028, 034, 037, 043, 048), simulate 21
(AMB-021, 023, 025, 027, 032, 035, 036, 041, 049, 050, 052, 054, 056, 059, 063, 064, 065, 066, 067, 069, 070),
harmless 8 (AMB-004, 006, 007, 051, 061, 073, 074, 076), new evidence 2 (AMB-002 and AMB-068: whether the hold
devices with their gate on `vss` are depletion-mode, which a program cannot see at the chip's own clock rate;
a chip run with its clock slowed or stopped, or a stained cross-section, would). The labels are a first
sorting by the coordinator; a tracer or reviewer who finds one wrong proposes the change in a handoff.

`tools/dashboard.py` reads the last **Settle by** line of each entry: a stat tile "ambiguities needing new
evidence", a Settle by column in the Open questions table and a line giving the count of each label. `PLAN.md`
M5 says how the simulate entries are settled.

## 2026-12-20 22:54 UTC  AMB-069: the BBC Micro cannot reset the CRTC

The user pointed out that the BBC Micro ties the CRTC's RESET (pin 2) high, so no program on it can reset the
chip. AMB-069's label reason assumed a test could; it now says what a program can test instead (reading (b)
joins `clk_tl` to `rst_ma`, held low outside reset) and that the label becomes **new evidence** if the
simulation shows that makes no visible difference. The other **simulate** entries were checked for the same
assumption: none rests on a reset.

## 2026-12-20 22:56 UTC  Rules: wrong Settle by labels; failed simulation checks reopen tracing

Agreed with the user. (1) When an ambiguity's **Settle by** label turns out wrong: whoever finds it changes
the label with a dated reason and a journal line (a tracer through their handoff). A **simulate** entry a BBC
Micro program cannot test becomes **harmless** if the simulated readings differ at no pin, **new evidence** if
they differ only under conditions a BBC Micro cannot produce, and a Re-read item if neither reading matches
the real chip (`notes/ambiguities.md`, header). (2) A failed simulation check that no open ambiguity's switch
explains puts the failing signal's region on the Re-read list, re-traced by `/trace6845`; the list is still
worked off before M5 starts, but M5 adds to it (`PLAN.md` M5; `CLAUDE.md`, Re-read rule;
`notes/work-packages.md`, Re-read list intro).

## 2026-12-20 23:03 UTC  Trace ambiguities on the Re-read list; /trace6845 falls back to it, then says when nothing is left

At the user's request (Tom Seddon's session, Claude Opus 5.5). Of the 14 ambiguities labelled **Settle by:
trace**, ten were reachable by no package `/trace6845` would take: five lay in packages marked done (AMB-019,
020, 026, 028's `tc2` part, 048), and the rest in no Queue row or Re-read item (AMB-010, 016, 024, 034, 037).
Re-read items R83-R91 now cover AMB-010, 016, 019, 020, 024, 028, 034, 048 and 037; AMB-026 is added to R35,
which already covered it. Each of those entries' Settle by line names its item. The register's header says
every trace entry names one. The page now shows 77 of 91 re-read items open.

`/trace6845` step 2: when no Queue row is left to take, it takes the first open, unclaimed Re-read item,
claims the prefix of the block it names and works it as a `(continue)` run (precedent: `trunks` for R4, `regs`
for R52 and R72); before this it only ever took Queue rows. When there is nothing left at all it claims
nothing and reports "Nothing left to trace ... Ready for simulation (M5)", or "Nothing free right now" when
the rest is only held by others' claims, and names any open trace ambiguity without an item. `PLAN.md` M5 says
that report is when M5 starts.

## 2026-12-20 23:28 UTC  tools/nextwork.py: whether there is work to take, for /trace6845 and a runner

At the user's request (Tom Seddon's session, Claude Opus 5.5). New tool `tools/nextwork.py`: reads main's
claims, Queue, Re-read list, handoffs and ambiguities (it fetches; `--local` reads the checkout) and prints
one line naming the first Queue row or open Re-read item that can be taken, exit status 0; `nothing free`, 3,
while claims are held or handoffs wait (either can bring work); `nothing left: ready for simulation (M5)`, 4;
or `nothing left to take, but not ready`, 4, when an open "Settle by: trace" ambiguity has no Re-read item.
`/trace6845` step 2 runs it instead of choosing from `brief.py`'s listing by hand, and when it says nothing,
makes its output the report, so the wording is fixed by the tool, not by the model. It is for a loop runner
too, to check before starting a run (notes for the runner's own session, not in this repository). `PLAN.md` M5
and `notes/workflow.md` step 1 name it. Tested on the present state (first: `cdp3` (continue); ten Queue rows
and 76 open Re-read items takeable) and on simulated states: a claim on the first row, a Re-read item named in
a claim's What, the Queue done, nothing open with and without claims, kept claims and handoffs.

## 2026-12-20 23:38 UTC  `pads` row marked done; R92 for `inrow`'s gate 0

At the user's request (Tom Seddon's session, Claude Opus 5.5); the point left open by the fix of issue #25.
The Wave 1 row `pads` said partly done; its work is finished: output driver and RES/LPSTB buffers here, the
bottom-right input pads' strips, cells and node wires and all 40 bond pads by `padring`, the data pads by
`dpad`, every buffer equation firm. Row rewritten as **done** (old text: "output driver done; input buffers
done; only MA3's bond pad drawn (the rest is `padring`). Its notes' data-pad section is superseded by `dpad`
(row added 2026-11-18)"). `notes/blocks/pads.md` gets Status and Not done sections: the inverter it called
unidentified is `inrow`'s gate 0, `rst_ck` = NOT `rst_a_n`, which rests on the two `?D` of the pull-down's
outline alone and which nothing tracked: new Re-read item R92.

## 2026-12-21 00:09 UTC  Issue #21: verdicts name the reviewed commit; merge gate check 5c (a warning)

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held, as the issue's notes
asked. **Verdict lines name the commit the round reviewed**: `Round N (at <commit>): ...`, a label allowed
first (`Round 2 (latch C, at 88bafbc): ...`). `tools/mergecheck.py`'s verdict pattern now accepts the
parenthetical (it already appears in seven notes files; no notes file's result changed: the same 26 old notes
fail `--review-test` as before). **New check 5c**: when the branch changed `trace/PREFIX*.txt`, the last
verdict must name a commit that is an ancestor of HEAD, and the package's connections now (`tools/sameconn.py`
with `TRACE=PREFIX`) must be those of that commit, allowing renames whose old names are under "Former names"
in `notes/signals.md` (only names that disappeared are mapped). **A warning for now** (`CHECK_5C_FAIL =
False`); the issue's rollout turns it into a failure once a few packages have merged with the new form.

`tools/sameconn.py` is refactored into `snapshot()`, `working_tree()`, `renamed()` and `differences()` for the
gate; its output is unchanged (byte-identical on `TRACE=tl5`, 731f5383 against be2c86bf). Documented in
`notes/workflow.md` steps 6 and 7, `/trace6845` step 6 and `.github/pull_request_template.md`.

Tested on a scratch working tree whose commits were never pushed: no commit named fails; geometry-only change
passes; connection change fails; `tools/rename.py rst_ck rst_ckx` passes; the same rename by hand, without a
Former names row, fails; a commit not on the branch fails. Replayed over the twelve merges the issue's
prototype flagged: busl, cdp3 (two), eof, tl5 be2c86bf pass; tc1 (rename plus a metal marked uncertain)
passes; the four post-merge joins (cdp2 2b03c5ef, cdp4 951d9e5b, tl2 414c4136, tl4 bdd02a32) fail, as they
should; tl5 29cc7206 fails on the prototype's wrongly found verdict commit (the repeated line), which an
explicit `(at ...)` avoids; lc2 skipped (its verdict was not on the branch). Full gate run on main for `dlat`:
PASS, 5c skipped. Left: tell the regular tracers (a run started before a `git pull` has the old instructions),
and switch 5c to a failure later.

## 2026-12-21 00:23 UTC  Issue #22: `claim.py take` updates a claim you already hold

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held. `tools/claim.py take`
of a claim you already hold (a kept claim, status "tracing (part merged ...)" included) changes nothing when
`--region` and `--what` are as the claim has them; when they differ it rewrites Region and What to the ones
given (so a region can shrink, which `extend` cannot do), adds or updates an "Updated" line, and pushes one
commit "Update claim PREFIX: ...", after the same overlap check against other claims as a new claim gets
(`--overlap-ok` as before). `/trace6845` step 3 already passes both every round; its text now says to give
this round's. Tested against a scratch bare repository (never the shared one): new claim; same again (no
commit); changed (updated, Updated line added); overlapping another person's claim (refused); with
`--overlap-ok` (updated, one Updated line); `--dry` (nothing pushed); someone else's prefix (refused); a kept
claim (updated, its Status kept). Closes issue #22 (its first proposed fix; `extend` had covered the overlap
half since 2026-11-30).

## 2026-12-21 00:29 UTC  Journal restored (truncated by seven commits)

Tom Seddon's session (Claude Opus 5.5) truncated this file in seven commits pushed to main between 2026-12-20
22:54 and 2026-12-21 00:23 UTC (b45c1db7, 2166b4d9, 907f79e1, 66a5927f, 97b61702, cd1a01a1, ed99bae6): its
append opened the journal for writing before reading it, so each commit left only its own entry (9 to 27 lines
in place of about 6,700). Restored here: the journal as it was at fc113aca, then each of the seven entries in
order, taken from its own commit. Nothing else was lost: no other file shrank in those commits. Anyone who
pulled main in that window and wrote to the journal should check their copy against this one.

## 2026-12-21 00:42 UTC  Issue #23: catch-up commands in the journal are rename records

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held. New shared module
`tools/records.py`: which lines of a document are rename records and keep an old name on purpose. As before, a
line that says "old name" or "former name", and a journal line with "->"; new, a journal line that names
`tools/rename.py`, and the whole paragraph or fenced block of a catch-up command `tools/rename.py OLD NEW
...`, so a command wrapped over several lines no longer has to be unwrapped onto one line with "->" to pass.
`tools/signals.py --docs` and `tools/rename.py` both use it, so a catch-up run in a branch still leaves main's
records as written. On the present journal it keeps all 318 lines the old rule kept and adds 66 (single lines
naming the tool, and fence lines). Tested on synthetic text (wrapped command, fenced command, prose naming the
tool, "->" line, a non-journal file) and end to end in a scratch working tree: after `tools/rename.py rst_ck
rst_ckq lp_q1 lp_q1z` a wrapped catch-up paragraph kept both lines as written, the prose beside it was
renamed, and `signals.py --docs` reported nothing. Closes issue #23.

## 2026-12-21 01:15 UTC  tools/shrinkcheck.py: ship.sh and the merge gate refuse lost content (issue #24)

At the user's request (Tom Seddon's session, Claude Opus 5.5), after the journal's truncation (restored in
be9d398f), while no claim was held. New tool `tools/shrinkcheck.py`: a shared file that lost content by
accident. Rules, for a file on both sides: (1) `notes/journal.md` may lose at most 5 lines net and
`notes/progress.tsv` none; (2) every AMB entry of the register, every Re-read item and every numbered trap of
the tracing guide must still be there, and three or more Former names rows or master-list row prefixes may not
go at once (one alone is a correction); (3) any other document (notes, trace files, `PLAN.md`, `CLAUDE.md`,
floor plan, ports, skills) may not lose more than 150 lines, nor half of itself at 200 lines or more.
`HD_SHRINK_OK="path ..."` lets a meant cut through, said why in the commit message.

Where it runs: `tools/ship.sh` refuses to commit such a file (`--worktree`, before the lock), on main and on
branches; `tools/mergecheck.py` check 2c fails a branch that lost content against main (`--against`), and
warns, as issue #24 asked, of lines of `notes/operation.md` and `notes/signals.md` that are on main, not on
the branch, and that none of the branch's own commits removed (lost in a merge's conflict resolution).

Tests: replayed over all 3,101 commits of main: the first rules fired 11 times (the two journal commits, and
nine legitimate edits: five single Former names rows withdrawn, three master-list rows merged or renamed, one
block notes rewrite); with the rules relaxed as above, only the journal's truncation fires (b45c1db7, and its
repeat at ed99bae6). `ship.sh` on a scratch clone: refused a truncated journal, a removed AMB entry, three
Former names rows, a removed R item and a trace file cut by 200 lines; let through a normal append, one Former
names row, and the truncated journal with `HD_SHRINK_OK`. Merge side, on a scratch clone: a merge whose
resolution dropped one row of main's `operation.md` was warned of that row alone (not of the line the branch
removed in its own commit); a branch that truncated the journal failed against main. Full gate for `dlat` on
main: 2c ok. Closes issue #24.

## 2026-12-21 02:35 UTC  Handoff applied: cdp3 (one join); ports.d/amr.txt fixed, and a field a tool reads is never a rename record

Coordinator (Tom Seddon's session, Claude Opus 5.5). One handoff: `handoffs/cdp3-20261221-021204-360cf14.md`
(Tom Seddon, Fable 5.2, merged 360cf14; a deliberately small test run of `/trace6845` after today's tool
changes). Bit line c1's metal in `trace/cdp3.txt` now begins at y 7805 and overlaps `cdp2`'s `db_b6` metal (x
8075, to y 7821): the 4 px join of the `cdp3` (continue) Queue row. Spot-checked in `metal` and `acid1b` at
5x: one metal through y 7805-7825. Full extraction 2517 nets (was 2518), 5401 transistors, 0 errors, 0
warnings; `tools/unsure.py` 55 nets joined only through uncertain items, 655 uncertain items (unchanged).
Applied: the Queue row marked **done** (the alias `cdp3_bl_c1` of `db_b6` is left for the next refresh:
`tools/rename.py cdp3_bl_c1 db_b6`); R6 gets the reviewer's note on `cdp2`'s own `db_b6` line north of the pad
(dark centre stretches of 16-20 px, y 7551-7770). No ambiguities, no Re-read items.

The handoff's one correction: `ports.d/amr.txt:14` read `amr_ob_c2 (old name)  M ...`, so `tools/ports.py` and
`tools/openports.py` printed `layer '(old' is not M, P or D` on every run. The coordinator's own mistake in
the refresh of 2026-12-19 (f49478a3): it put "(old name)" beside the port's name to get the line past
`signals.py --docs`, which passes over any line that says "old name". Fixed: the port is `c4l2` and its note
says "former name amr_ob_c2"; `ports.py` 0 errors. The same refresh's label in `floorplan.d/busl.txt`
("cdp4_ld (old name): track south ...", printed on the floor plan) now reads `bc1_ld_a`. Its other "(old
name)" phrases are in ports' notes and trace comments, where no tool reads them, and stay.

So that it cannot recur: (1) `tools/records.py` `data_span()`: the part of a line a tool reads (a port's NAME
LAYER X,Y DIR, a trace file's code before '#') is never a rename record, so `signals.py --docs` reports a
former name there whatever the line says, and `tools/rename.py` renames it; (2) `tools/build.py` (and
`--check`) reports the parse errors of every ports.d file and exits 1 if there are any (tested: the old `amr`
line gives `ports: 1 parse errors` and exit 1); `/refresh6845` step 4 requires 0 of them; (3) `/refresh6845`
step 2: an old name may stay only in prose or a note, never in a field a tool reads. `out/` rebuilt (2517
nets, 0 ports parse errors).

## 2026-12-21 02:47 UTC  shrinkcheck: deletions only where expected; a Shrink-OK line in the commit message replaces HD_SHRINK_OK

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held. Two changes to
`tools/shrinkcheck.py` and `tools/ship.sh`. (1) Deletions: `ship.sh` now accepts a named file that is gone
from disk if it is in HEAD (a path never committed is still "no such file"), and `shrinkcheck.py` (rule 0)
allows the deletion only where one is expected: a handoff (`handoffs/*.md`) committed on main with
`HD_COORD=1`, and on a package's branch its own helpers `tools/PREFIX_*`; any other deletion is refused.
`--against` (merge gate check 2c) now judges the deletion of a document too, where it used to pass it. (2) The
override is no longer the environment variable `HD_SHRINK_OK` (added this morning; an agent told by the
failure message could set it with no record): a deliberate cut or deletion carries `Shrink-OK: PATH: reason`
in the commit message, one line per file, reason required. `ship.sh` hands its message to `shrinkcheck.py
--message-file`; `--against` reads the lines in every commit of the branch (REV..HEAD), so a variable set in
the shell that runs the gate no longer passes it.

Documents: `notes/workflow.md` step 3 (the rules, the line's form, and that a refusal one cannot explain is
reported, not overridden); `/trace6845` step 5 (the same in three lines); `/refresh6845` step 0 (before every
push run `shrinkcheck.py --against origin/main`, since the refresh commits with `git commit`, not `ship.sh`; a
refresh never carries a `Shrink-OK:` line). Tested on scratch clones: on main with `HD_COORD=1` a handoff
deleted (plainly, and after `git rm`) is committed; a block's notes deleted is refused, and committed with a
Shrink-OK line; a path never committed is refused; on branch `tl5` its own `tools/tl5_mat.py` deleted is
committed and a handoff deleted is refused; a truncated journal is refused with a Shrink-OK line for another
file and committed with its own; `--against` reads the branch's line, and fails a branch that deleted its
trace file without one. `shrinkcheck.py --against origin/main` on main: exit 0.

## 2026-12-21 03:32 UTC  Handoff applied: trunks run 3 (R4: ck_b, ck_a as drawn)

Coordinator (Tom Seddon's session, Claude Opus 5.5). One handoff: `handoffs/trunks-20261221-032322-f0a6f01.md`
(Tom Seddon, Fable 5.2, run 3, merged f0a6f01e; a second small test run). One wiring piece of R4: `ck_b` and
`ck_a` from the clock block's lines B and A down to the mid-right array's foot (x 13000-13120, y 16940-18772),
read at 3-4x in three or four shots: as drawn, no tap; no geometry changed; three ports added to
`ports.d/trunks.txt` (they meet nothing yet: `clock` has no ports file, so `tools/openports.py`'s open ends go
from 12 to 13). Review round 2: no findings. Spot-checked `ck_b`'s top pad and `ck_a`'s jog in `metal` and
`acid1b`. Extraction 2517 nets, 5401 transistors, 0 errors, 0 warnings, 0 ports parse errors;
`tools/unsure.py` 55 nets, 655 uncertain items (unchanged). Applied: the `trunks` (continue) row's status
replaced by the handoff's; R4's status cut to the master list's length (what was read and by whom before run
3: line S by `busl` run 15, `eof` run 2 and `trunks` run 2; the rest by `trunks` run 2, as the entry of
2026-12-19 says), with `ck_b`/`ck_a` to y 16940 added. `out/` rebuilt (unchanged). The handoff's removal is
the first one committed through `tools/ship.sh` (rule 0 of `tools/shrinkcheck.py`).

## 2026-12-22 03:51 UTC  nextwork.py passes over packages whose handoff is waiting

At the user's request (Tom Seddon's session, Claude Opus 5.6), while the trace runner was working on `trunks`.
`tools/nextwork.py` listed the waiting handoffs but did not use them: once a run had finished a package and
released its claim, the package's Queue row still read as open until the coordinator applied the handoff, so
the tool offered the same package again, and told a loop runner that there was work. Now a Queue row is passed
over while a handoff of a prefix it names waits, and a Re-read item while a waiting handoff of a block it
names speaks of it ("Status line" and "Re-read items" sections); the detail lines list what was passed over.
With nothing else free the answer is `nothing free` (exit 3), not `work`. A package released with work left is
passed over too, until its handoff is applied; one asked for by name can still be taken, from its newest
handoff. `/trace6845` step 2 and `notes/workflow.md` step 1 say so.

Replayed with the old and the new tool: before `cdp3`'s handoff was applied (2fb006fa^) the old tool offered
`cdp3`, whose one join was drawn, and the new one `trunks`; before `trunks` run 3's (78e78b10^), `trunks` and
`mal`. Simulated from today's main: `trunks` released with its three handoffs waiting (old `trunks`, new
`mal`); only `trunks` and R4 left (old `work`, new exit 3; exit 0 again once they are applied); nothing left
(exit 4, both).

## 2026-12-22 21:55 UTC  Twenty-one handoffs applied: the Queue is finished but for `teststr`

Coordinator (Tom Seddon's session, Claude Opus 5.6), while the trace runner was working on `teststr` run 4. All the runs are Tom
Seddon's runner's, Fable 5.2, 2026-12-22: `trunks` runs 4-8, `mal` run 3, `fld` run 2, `tcw` runs 4-7, `bw` run 2, `urch` run 2, `rax`
run 2, `clock` runs 1-4, `teststr` runs 1-3. The runner took the Queue rows in their order. Merged: 4af66ebc, 5dc62571, 26b746d9,
1743fd1e, 13c3b8e9; e7aa4952; 74f90c55; 5daa6bf8, 2c02986e, 5b56a075, 110591db; 747c2b1f; 268d243f; a4a18a01; c52548c0, 015f5d33,
e05874bd, ca018b57; 4c8b83a9, 1a88c25c, 3c0c6ed3.

**What changed in the circuit** (the rest was found as drawn, or is geometry):
- `fld_a_in` has a term nobody had seen: NOT((`rst_ck` AND `tcw_b`) OR `tcw_o3820` OR `rst_c`). The pull-down lies under a thin metal
  (`fld` run 2's reviewer; AMB-014 closed, trap 47, R94). With `tcw_b` = NOT `tcw_c` (`tcw` run 6) the pair is a D latch on `tcw_c`.
- `tcw`'s north part is a toggle flip-flop on `lc3_w9947`, cleared by `rst_c` (believed the odd/even one; what `lc3_w9947` pulses on is not
  established). `tc1`'s metal x 7100 is its output `tcw_o3240`. Every equation of the column is firm.
- `tc1_x1`'s second driver is NOT `tcw_o3820`, firm; whether the join exists is still AMB-020 (R86).
- `clock`: the six islands are transistors to a stub, not tied, not clamps (AMB-006); T2's gate is `ck_a`; each phase's pull-up is two
  channels round a field island (AMB-007); `ck_ga` has a load of its own. No equation of the clocks changed.
- The VSS band at the core's foot is fed by drawn metal; `ral`'s cell no longer carries supply rails (R93 for the other cells).

**Applied.** Master list: the rows of the eight finished packages and their Queue rows are done; `teststr` partial, its stripes left. Re-read
list: R4, R62, R84, R88 done; R11, R16, R18, R19, R20, R23, R32, R33, R41, R44, R50, R53, R72, R74, R79, R86 brought up to date, the long
ones cut down (as they stood: `git show 93b8390d:notes/work-packages.md`); new R93 (cells that carry supply rails) and R94 (gate rows that end under a
thin metal); `ras`'s five `?P` pads added to R11. Ambiguities: AMB-006, 007, 011, 014, 015, 016 resolved; AMB-028 cut to one load's tie and
relabelled harmless; AMB-020 updated; new AMB-077 (test devices without a kind in the extractor) and AMB-078 (unclassed layers under
the marks), both harmless. Guide: trap 47. Floor plan: six coarse lines gone. Corrections in the notes of `ral`, `larr`, `bl0`, `bd1`, `wl`,
`tla`, `regs`, `tcw`, `cdp1`, `tc1`, `fld`, `tc2`, `ras`, `ur`, `amr`, `clock`, `padring`, in three ports files (notes only) and in two trace files
(comments only; `tools/sameconn.py HEAD`: connections identical).

**Checked.** Overlays against the photos at four places where connections changed: `fld`'s strip (6464-6476, 3882-3972), islands T1 and T2, the
output stage's load ties, `tcw`'s master latch: all as described. Extraction 2563 nets, 5418 transistors (2517 and 5401 before), 0
errors, 0 warnings, 0 ports parse errors; `tools/unsure.py` 47 nets, 622 uncertain items (55 and 655 before). Coverage: 93.3 % of the die
traced; what is left is empty field and the die edge's stripes, but for debris by a bottom pad. `rst_ck` = NOT `rst_a_n` still rests on R92.

For the next refresh: names for the field latch and the flip-flop wait on `lc3_w9947` and latch c; `tcw_o2823` is only an alias of
`tcw_m6362a`; `tools/rename.py cdp3_bl_c1 db_b6`; the ripple counter's row in `notes/operation.md` could name the sixth flip-flop.

## 2026-12-22 22:43 UTC  Handoff applied: teststr run 4 (the die edge); no tracing package is left in the Queue

Coordinator (Tom Seddon's session, Claude Opus 5.6), while the trace runner was working on R5 (`rdp2`). One handoff:
`handoffs/teststr-20261222-223529-c218ba5.md` (Tom Seddon's runner, Fable 5.2, run 4, merged c218ba5e). What was called the die edge's stripes
is the VSS ring's own metal, which runs on about 100 px past the edge `padring` drew (to y 174, x 173, y 20815, x 19633) and lies on an
active area in a contact window all the way round the die: the ring is tied to the silicon at the edge. Under it, further in, a band
classed as poly, floating. The review's first round found the contact window; the first drawing had left the active area floating.

Applied: the `teststr` row done; `padring`'s row and notes corrected (its Ambiguities 5, 12, 16, 17, 21, Not done 3 and 4); new AMB-079 (what lies
under the outermost bands), harmless. `padring`'s seven ring pieces are left as drawn: the outer metal is in `trace/teststr.txt`, on the same
net. `padring`'s floor-plan line for the north-west alignment mark is gone (`teststr` has the three marks). Looked at the overlay on the
west and south edges: the pitted window and the salmon band are where they are drawn.

Extraction 2564 nets, 5418 transistors, 0 errors, 0 warnings, 0 ports parse errors; 626 uncertain items (four more, all here).
Coverage: 95.5 % of the die rectangle traced; untraced and in no Queue row 0.2 % (empty field and bond debris).
**Every tracing row of the Queue is now done**; what is left before M5 is the Re-read list.

## 2026-12-22 23:59 UTC  Handoff applied: rdp2 run 3 (R5: the bundle lines and the routing zone, as drawn)

Coordinator (Tom Seddon's session, Claude Opus 5.6); the trace runner is stopped. One handoff: `handoffs/rdp2-20261222-235108-58c0861.md`
(Tom Seddon's runner, Fable 5.2, merged 58c0861e; claim `rdp2` kept). Re-read item R5 is done: bundle tracks L0-L2, both comparator exits, R0
bit 7's line and the rails through the routing zone are as drawn; no connection changed. One join lost its certainty: the buried contact where
comparator D's match strip leaves is `?B` now, and `h_eq_r0half` is one net only through it: new AMB-080, to be settled by simulation. Looked at the
overlay there: the poly row stops at the box's outline, as the handoff says.

Applied: `rdp2`'s rows, R5 done, R6, R73 and R74 cut back by what was read, new R95 (match strips drawn straight that are zigzags). **The handoff's proposal
for R95 was corrected on the way**: it named `rdp1` and `rdp3` as drawn the same way. `rdp1`'s strips are drawn in stepped pieces already, and `rdp3`'s have
the steps of the top edge but not those of the bottom edge (looked at on both, y 9530-9620 and y 11740-11830). R95 names `rdp2` and `rdp3`.

## 2026-12-23 00:25 UTC  Refresh

The twenty-fifth refresh, run by Tom Seddon (a collaborator's session, their main checkout, Claude Opus 5.6; coordination, no tracing),
the first since 2026-12-19 23:26 UTC. It takes in the handoffs applied since then: `cdp3`, `trunks` runs 2-8, `mal`, `fld`, `tcw` runs 4-7, `bw`, `urch`,
`rax`, `clock` runs 1-4, `teststr` runs 1-4 and `rdp2` run 3. The trace runner was stopped and no one else pushed during the run.

Renames, one batch, checked with `tools/names.py compare` (6 nets renamed, only names changed; 2,564 nets, 5,418 transistors, 0 errors,
0 warnings before and after). All are second names on firm pieces:

- `cdp3_bl_c1` -> `db_b6` (drawn onto `cdp2`'s metal by `cdp3`, 2026-12-21).
- In `tcw`'s column: `tcw_o3437` -> `tcw_o3326`, `tcw_m6362b` -> `tcw_o3550`, `tcw_o2823` -> `tcw_m6362a`, `tcw_m6362c` -> `tcw_o3820`, `tc1_m7100` -> `tcw_o3240`.

**Catch-up for branches in flight** (`rdp2` is claimed): after merging main, run `tools/rename.py cdp3_bl_c1 db_b6 tcw_o3437 tcw_o3326 tcw_m6362b tcw_o3550 tcw_o2823 tcw_m6362a tcw_m6362c tcw_o3820 tc1_m7100 tcw_o3240`.

`notes/operation.md`: 1,481 of 1,648 equations are firm (1,466 of 1,643 at the last refresh); none stopped being firm, ten became firm (`ck_n2`, `ck_t`,
`fld_a_in`, `fld_b_in`, `fld_y_b`, `tc1_g`, `tc1_i`, `tcw_o3240`, `tcw_o3550`, `tcw_o3820`) and five are new, all firm (`ck_ga`, `tcw_b`, `tcw_m6320`, `tcw_m6362a`,
`tcw_o2993`). The runs had brought most of the page up to date themselves. What changed on it:

- **The odd/even field chain**: the page said it was expected in a column still being traced. The column is finished: a toggle flip-flop, latch c
  after it and a second latch after that. **Latch c's enable, data and clear are known**, all firm (the page called them not identified): the enable `tl3_e4243` =
  NOR(`rcs_mv`, `rst_ck`) is one of the two terms that raise the row counter's clear line `rc_l3`, the data is the toggle, the clear is the reset. That this is the field
  signal stays believed: it is not shown that the toggle's clock `lc3_w9947` pulses once per field.
- The toggle is noted beside the ripple counter as a sixth flip-flop of the same cell on the same clock, not a stage of the chain.
- `fld_b_in`'s equation is firm; the clock block's six island devices are named; the AMB and Re-read ranges are current.

Figures: coverage 95.5 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in no Queue row 0.2 %. 0 names outside the glossary, 0 open
joins, 0 ports parse errors. `out/` rebuilt; the floor plan was looked at round the top-centre gate columns, the clock block and the north-west corner.
`notes/progress.tsv` has no new line: the refresh changes names only, and the line of 2026-12-23 00:00 holds.

**Left unrenamed on purpose**:

- The toggle (`tcw_m6320`, `tcw_o3240`), latch c (`tcw_c`, `tl5_w4503`) and the latch `fld_a_in` / `tcw_o3820`: named for the field when that is shown.
- `cdp2_w7128`, `cdp2_w7272` (AMB-048); `tc1_w1` (the name would rest on the datasheet); `tc2_sr_s` (AMB-075); `larr_cin_s0` (one constant carry into two counters).
- `tc1_m7056` / `tc1_o3740`, `tc1_p3051` / `tc1_o2950`, `tc1_x1_u` / `tc1_x1` (AMB-020), `eof`'s double names of its NOR nodes and the others of `names.py candidates`,
  section 2: each joined only through an uncertain item. Pin names made by cell templates stay as aliases.

## 2026-12-23 02:12 UTC  The coordinator's own work audited: what "firm" means, who closes an ambiguity, refreshes on Fable

Asked by the user: did it matter that handoffs and refreshes were often done on Opus? A read-only Fable audit went through the
eleven closures the coordinator had made on its own, the December names and the changes to `notes/operation.md`. All eleven closures
stand; two needed corrections. No connection in the trace changed, and no trace file is touched by this commit.

**"Firm" was overstated.** `tools/unsure.py --equations` compared each gate's equation with and without the `?` items, but not the wire
that brings an input from its driver: a gate stayed FIRM when that wire hung on a `?` item. The new class `INPUT?` says so. **The firm
count goes from 1,481 to 1,423 of 1,648 because of how it is counted**, not because anything was found wrong: 58 equations have a
firm gate and one such input (12 of them only through `rst_ck`, R92). The table at the top of `notes/operation.md` lists them with
what each rests on. Of the 20 inputs, those that no open item or ambiguity named closely are now **R96** (output boxes), **R97** (poly runs)
and **R98** (select A in `tc1`). The default output of the tool, which the merge gate reads, is unchanged.

**Corrected**: AMB-053 cited `larr`'s review round 1 for fourteen rows (it read one; the audit read all fourteen: no contact); AMB-045
was closed two days before its last `?P` was read (2026-12-19, not 12-17); "firm" for the field latch, the toggle and select A in
`notes/operation.md` and `notes/signals.md`; three glossary rows that were out of date (`eof_strap_s#`, `eof_ga`, `db_b#`). AMB-060 and
AMB-072 are named checks of M5 (`PLAN.md`).

**New rules** (user, 2026-12-23): `/refresh6845` runs on Fable 5.2 only (step 0 stops on any other model). An ambiguity is closed by a
tracer's handoff, by a Fable check of the coordinator's draft, or by the user, and the commit says which: `tools/ship.sh` refuses it
otherwise (`tools/closurecheck.py`; `notes/workflow.md`, "Closing an ambiguity"). Without quota the entry waits, open, and
`tools/nextwork.py` does not say "ready for simulation" while one does.

Not in this pass: the handoff `rdp2-20261223-014159-8e5a58d.md` still waits. Its proposed new Re-read item takes the next free number, R99.

## 2026-12-23 02:33 UTC  Handoff applied: `rdp2` run 4 (R6 and R73 done for `rdp2`, as drawn); R99

Tom Seddon's runner, merged 8e5a58d4, review round 3 (no finding changes a connection). Every line `trace/rdp2.txt` draws at full length
through the arrays' rows is one metal without an odd arm or contact. Geometry only: comparator E's seven T2 pieces run on to y 9067
(drawn to y 8839), and the upper piece of the rail x 13783 ends there too. Checked here: `tools/sameconn.py 4f76659e` over all files,
connections identical; an overlay at (13600-14900, 8780-9120), where the redrawn metals end over field as drawn.

Applied: the `rdp2` rows; R6, R73 and R80 (each still open for other blocks); **R99**, new: `rdp3`'s T2 pieces, probably drawn short in the
same way. No ambiguity was proposed or closed. `out/` rebuilt (2,564 nets, 5,418 transistors, 0 errors, 0 warnings). The claim `rdp2` is kept
by its owner. No handoff is waiting.

## 2026-12-23 14:24 UTC  Twelve handoffs applied: R16 at seven more blocks, R14 and R83 done, AMB-010 and AMB-012 closed

Coordinator (Tom Seddon's session, Claude Opus 5.6), while the trace runner was working on `tla` (R16; claim untouched). Twelve handoffs of
Tom Seddon's runner (Fable 5.2), all re-reads: `rdp2` run 5 (7dd8a171), `ras` run 2 (a55e2176), `r9c` run 2 (5d04d7ac), `rab` run 2
(a619d86d), `ral` run 2 (8f2c26f2), `wl` run 2 (23594d57), `lc1` run 5 (50eb0d1f), `lc2` run 14 (0d1c177b), `lc3` run 4 (1f41cdc6), `tl2`
run 7 (f5c325b1), `amr` run 6 (45384cc5), `mra` run 14 (93b16b25). **No connection changed in any of them**: `tools/sameconn.py 2eef85ab`
(the last handoff pass) over all files, connections identical. Sizes and positions changed; sixteen `?` items are gone (627 to 611).

**Re-read list.** Done: R14 (`ral`'s sizes at all 19 copies), R83. Cut back: R11, R12, R13, R15, R16, R18, R20, R22, R34, R66, R71, R74, R75,
R95, R96, R97. R16 is done at eight blocks; its row now names what is left (`tla`, `ur`'s source boxes, `eof`), and R12's names the files
that still hold `?` items, so that a tracer has a block to take. The other blocks that cite `classmap.py` or `railprof.py` were judged by
their citing lines only. R81 gains `ral`'s five input boxes (`rab`'s reviewer).

**Not applied as proposed**: `wl`'s new item (first-week blocks whose pull-downs are drawn only to the rail's width: `bw`, `busl`, `lc1`,
`amr`). `bw` and `busl` hold no transistor and were surveyed again on 2026-12-22 and 12-19; `lc1` and `amr` are done by these same
handoffs. The lesson is in R22, which already covers widths in the other first-session blocks.

**Ambiguities**, both closed as the tracers' handoffs proposed: AMB-010 (no contact at (7207,4955)) and what was left of AMB-012 (the five
output ties of `r9c`'s units are firm). `ra0_cmp`-`ra4_cmp` and R9's comparator are firm: 1,442 of 1,648 equations (1,423 before), 47 INPUT?,
159 DEPENDS.

Also: corrections in the notes of `mal`, `ral`, `ur`, `lc2`, `slbus`, `eof`, `bw`; the guide's traps 18 and 24 and its tool list; the
glossary's two rows on R9's compare value. `tla`'s box at (2966,3655) is in R16's row, since `tla` is being worked on. Nothing in
`floorplan.txt` to trim.

**Checked here**: overlays at `r9c`'s boxes of bits 1 and 2, the west end of comparator C's strip, (7207,4955) and `wl`'s first pull-downs, all
as described. Extraction 2564 nets, 5418 transistors, 0 errors, 0 warnings; no name outside the glossary, no former name left; coverage
95.5 %, 0.2 % untraced and in no Queue row, as before.

For the next refresh: `ra4_drv_in_u` (old name) is `ra4_drv_in` on firm geometry now: rename it and drop the alias in `trace/rad.txt`.

## 2026-12-23 21:33 UTC  Five handoffs applied: `tla`, `cdp1`, `sel`, `rdp3`; R60, R85, R99 done; AMB-019 closed

Coordinator (Tom Seddon's session, Claude Opus 5.6). Handoffs of Tom Seddon's runner (Fable 5.2), all re-reads: `tla` runs 15 and 16 (R16;
9b87242d, d411104a), `cdp1` run 3 (R6; c8f67144), `sel` run 3 (R11, R60; ecd64f5b), `rdp3` run 4 (R11, R99; 7d3b37b6).

**One connection changed**, in `cdp1`: the register cell's floating metal m6 had been drawn into row C's q pad since 2026-11-15 and is apart
from it (13 px of open poly between, in both chips, at all five copies). Five aliases gone, 2,564 to 2,569 nets, no equation changed but for
the name. `tools/sameconn.py 9f9bc2f8` over all files reports 85 differences: every one is those five nets (with `r9_b#_m6` read as
`r9_b#_q` nothing is left over).

**AMB-019 closed as `cdp1`'s handoff proposed**: the bit lines of data bits 0-4 through rows D and E are one metal each, no contact, with a
limit that stays written in the entry (ten rows where neither chip shows two thirds of the line). The register's line of 2026-12-20, that no
join rested on the five `?M`, was wrong: `cdp1` had drawn the lines a second time as plain metal, so the tools could not see the mark. R10-R15
get bits 0-4 through this stretch alone. `rde`'s five `?M` are removed (`cdp1` draws the stretch at its full width; `sameconn.py`: identical).

**Re-read list.** Done: R60, R85, R99. Cut back: R6, R11, R12, R16, R22, R61, R73, R80. R16's Block column now names what is left, `ur` and
`eof`, so that `tools/nextwork.py` can tell when a waiting handoff speaks of it. `sel`'s left gate column (sizes) went into R22, as
the handoff allowed. The Queue row `tla` (continue) held its runs' whole history; that is in `notes/blocks/tla.md`, and the row is one line now.

Also: corrections in the notes of `rde`, `cdp1`, `cdp3`, `bw`, `bd3`, `areg`, `tl1`, `tl3`; one line in the guide's trap on centre-line tests.
Nothing in `floorplan.txt` to trim.

**Checked here**: overlays at `r9_b4`'s pad and m6, `sel`'s R17 buffer, T2's south end (14673,12430), and the bit line x 8857 over the tie box, all as
described. 1,454 of 1,648 equations are firm (1,442 before; `sel`'s loads), 47 INPUT?, 147 DEPENDS; 558 uncertain items (611). Extraction 2569 nets, 5418 transistors, 0 errors, 0 warnings; no name outside the glossary, no former name left; coverage as before, 0.2 % untraced and in no Queue row.

## 2026-12-24 21:52 UTC  Refresh

The twenty-sixth refresh, run by Matt Godbolt (the owner's session, main checkout, Claude Fable 5.2), the first since 2026-12-23 00:25 UTC.
It takes in the handoffs applied since then (journal, 2026-12-23 02:33 to 21:33) and the ten re-read runs merged on 2026-12-24, whose
handoffs still wait: `cdp2` run 3 (R6; 6f23a9b3), `bd1` (R11; 06d72058), `bd2` (R11; efcd0287), `wl` (R11; 1a61fd6e), `clock` (R11;
8c7e2c7b), `rdp2` run 6 (R11; a4cb2e82), `pads` run 2 (R11, R25, R92; ba275b2d), `mra` run 15 (R11; f98be3b0), `ur` (R11; 99c42fd2),
`larr` run 11 (R11; 53eb12e8). No one else pushed during the run. No ambiguity waited for a Fable check.

Renames, one batch, checked with `tools/names.py compare` (1 net renamed, only names changed; 2,574 nets, 5,421 transistors, 0 errors,
0 warnings before and after):

- `ra4_drv_in_u` -> `ra4_drv_in`: the input line of `r9c`'s RA4 compare unit. Its poly south to `rad`'s contact (17335,5800) is firm since
  `r9c` run 2 (2026-12-23), so the open join is closed; the `@alias` in `trace/rad.txt` is dropped and the glossary's pattern row for it is removed.
  Rule 4 of `notes/signals.md` takes `tc1_x1_u` as its example now. In the master list the open-joins row for it is removed and the `r9c` row's
  last clause reworded: both said only that this rename was left for a refresh.

**Catch-up for branches in flight** (none is claimed): after merging main, run `tools/rename.py ra4_drv_in_u ra4_drv_in`.

`notes/operation.md`: 1,454 of 1,648 equations are firm, 47 INPUT?, 147 DEPENDS, as on 2026-12-23: the day's runs added five nets (`cdp2`'s
track b ends on its pad in s3..s7, and the cell's metal below is a piece on nothing, `cdp2_c_s#_bfloat`) and three transistors (a second
pull-down in each of the R/W, RS and CS input inverters, `pads` run 2) and changed no equation. `pads` run 2 had already brought the page's
line on `rst_ck` up to date (gate 0's pull-down firm; the mark rests on `?D 13831,18356:13848,18400`). Changed here: the header figures and
the dates of the two counts; the sentence that named both of RA4's names.

Figures: coverage 95.5 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in no Queue row 0.2 %. 0 names outside the
glossary, 0 open joins, 0 ports parse errors, 557 uncertain items. `out/` rebuilt; the floor plan was looked at round the RA output stage and
`r9c`'s lines, and round the select buffers and write strobes of `sel`. `notes/progress.tsv` has no new line: the refresh changes names only,
and the handoff pass for the ten runs will add one.

**Left unrenamed on purpose**, as at the last refresh:

- The toggle (`tcw_m6320`, `tcw_o3240`), latch c (`tcw_c`, `tl5_w4503`) and the latch `fld_a_in` / `tcw_o3820`: named for the field when that is shown.
- `cdp2_w7128`, `cdp2_w7272` (AMB-048); `tc1_w1`; `tc2_sr_s` (AMB-075); `larr_cin_s0`.
- Everything in `names.py candidates` section 2 (joined only through an uncertain item), among it `tc1_x1_u` / `tc1_x1` (AMB-020). Of section 1,
  what is left is pin names made by cell templates and the aliases whose glossary rows say why both names are kept (`cdp1_b#_b` beside `ra#_cmp`,
  the pad cells' `_p` and `_in` names, the counter cells' `_md`, `_mt` and `_tab` pins, `larr`'s and `eof`'s names beside `mac#`, `cdp4_n_s#` beside `rd_b#`).

**For the coordinator**: eleven files wait in `handoffs/`. One is stale and must be removed without being applied,
`handoffs/larr-20261224-142556-53eb12e.md` (the body of `larr` run 3, sent by mistake; `handoffs/larr-20261224-142630-53eb12e.md` is the right one).
`pads`' handoff proposes an ambiguity for gate 0's tie band.

## 2026-12-24 22:30 UTC  Cost reports no longer shrink (`tools/costs.py`); Matt's 17-21 November restored

The user noticed that the API-equivalent total was lower than the day before: 10,877 dollars on the dashboard against 11,757
on 2026-12-23. `tools/costs.py` rebuilt each report from the Claude Code transcripts still on the machine, and Matt's no longer
reach back before 2026-11-21 19:53 UTC. Claude Code deletes them after 30 days unless `cleanupPeriodDays` in
`~/.claude/settings.json` is longer (that this is what happened there is inferred from the dates). The first report of
2026-12-24 (6f23a9b3) so lost 1,125.44 dollars of 17-21 November. It is the only drop in the history of any report.

- **`tools/costs.py`** (the user's go-ahead) compares with the report already in `costs/`: what that one counted and the
  transcripts no longer hold goes into its `kept` block, which later reports carry on and every total and split includes. If the
  last two weeks are missing too (another machine under the same name), it warns and keeps nothing. With nothing lost
  the report is as before. Tested on this machine's responses with the older sessions left out, once and twice over: the totals, days, models and packages
  of the full report each time, where the old tool gave 3,642 dollars of 5,244.
- **`costs/Matt_Godbolt.json`** restored: 1,955.93 -> 3,081.37 dollars. The `kept` block is the report of 2026-11-21 (e7454424),
  which equals what was lost package by package, and 2.17 dollars of coordination after it, known only from the daily figures: its
  responses and tokens are not in the counts. All reports together: 12,002 dollars.
- The `cost` column of `notes/progress.tsv` was not affected: no line was written while the total was low.

**For contributors**: a longer `cleanupPeriodDays` still helps, since a report can keep only what an earlier one counted.

## 2026-12-24 22:40 UTC  Ten handoffs applied (`cdp2`, `bd1`, `bd2`, `wl`, `clock`, `rdp2`, `pads`, `mra`, `ur`, `larr`); R92 done; AMB-081 and R100 new

Coordinator (Tom Seddon's session, Claude Opus 5.6). Matt Godbolt's runs of 2026-12-24, all re-reads: `cdp2` run 3 (R6; 6f23a9b3) and, for R11,
`bd1` run 7, `bd2` run 12, `wl` run 3, `clock` run 5, `rdp2` run 6, `pads` run 2 (also R25, R92), `mra` run 15, `ur` run 7 and `larr` run 11.
An eleventh file, `handoffs/larr-20261224-142556-53eb12e.md`, was `larr` run 3's text of 2026-12-17, sent by mistake (the right one says so):
removed without being applied.

**What changed in the circuit**: one connection. In `cdp2` the through track b of s3..s7 had been drawn through its pad at the top of row C into
the cell's metal; it ends on the pad, and six pieces of metal hang on nothing (`cdp2_c_s#_bfloat`; 2,569 to 2,574 nets). In `inrow` the L arm of
the R/W, RS and CS input gates is a second pull-down (5,418 to 5,421 transistors). No equation changed. R11's contacts are as drawn in all nine files.
`tools/sameconn.py 244ab835` over all files: 20 differences, every one those pieces' names or the refresh's `ra4_drv_in`.

**Lists.** R92 done: gate 0's pull-down is firm, and what still marks `rst_ck` = NOT `rst_a_n`, the 10 px between its drain and the load's
tie box, is **AMB-081** (new, as `pads`' handoff proposed; settled by nothing but a sharper shot, and harmless). Cut back: R6 (left: `cdp3`, `cdp4`,
`rdp3`, `areg`), R11, R12 (557 `?` items), R25 (left: the RES/LPSTB, CLK and E buffers), R95. R11's Block column names the files that are left, with their
counts, as three of the handoffs asked, so that `tools/nextwork.py` can tell when a waiting handoff speaks of it. **R100 is new** and was not
proposed: `cdp2`'s handoff left slice 1's VCC rail, which no drawn metal feeds, "for whoever closes the supply metal", and no row held that.

Also: AMB-081 in `notes/operation.md`; corrections in the notes of `mra`, `wl`, `ral`, `wrs` (geometry only). Nothing in `floorplan.txt` to trim.
Not taken up: a port line for each `*_drv_in` poly end of `pads_out` (`pads`' proposal of 2026-12-10, still open).

**Checked here**: overlays at `cdp2`'s pad (9334,7517), the R/W input gate (14626-14689, 18286-18375) and gate 0's tie, all as described; the other
seven runs changed no connection and were not looked at. 2,574 nets, 5,421 transistors, 0 errors, 0 warnings; 1,454 of 1,648 equations firm, 47 INPUT?,
147 DEPENDS; 0 names outside the glossary, no former names in the documents.

`out/` is as the refresh of this evening built it (41ca4483): rebuilt here to check, it is the same circuit net for net and the same floor plan,
only numbered and ordered differently on this machine, so it is not committed again.

## 2026-12-24 23:07 UTC  A lock for applying handoffs

The user's decision: if two people start applying the handoffs through a miscommunication, the second must notice and stop.
`tools/claim.py take handoffs` is the first step of a pass now, and `tools/claim.py release handoffs` the last (`CLAUDE.md`, `notes/workflow.md`
step 8). It is a claim on main like the refresh's `rename`, so it holds across machines. For both locks `take` now says STOP whoever holds it: until
today it told a second session under the same name "you already hold rename: carry on". The two locks also refuse each other, since both jobs
edit the master list, `notes/operation.md` and this file. Neither blocks a tracer, and `tools/nextwork.py` words them apart from claims, so that a
loop does not take one for a package to carry on with. Tested on a copy of the repository: five races between two clones, one winner each time.

On one computer, a trace, a handoff pass and a refresh are not to run at the same time (user; `notes/workflow.md`, step 2). That is a rule for
people: no tool enforces it, and doing so has a low priority.

## 2026-12-24 23:43 UTC  Refreshes and tracing: three changes so that they interfere less

The user's decision, after a replay of the 17 past merges in which a branch took in a refresh that had renamed nets: 11 had text conflicts,
9 of them in `notes/operation.md`, 8 in `notes/signals.md`, 3 in trace files.

- **Tracers no longer edit `notes/operation.md`.** Their handoff says what the page should say, under a heading of its own; the handoff pass or
  the refresh writes it. The merge gate refuses the edit (new check 2d), but for what the branch's own renames change in the page. A branch in
  flight that has edited the page already moves its text into the handoff.
- **`tools/rename.py --catch-up`**, run on a branch after merging main, applies the renames recorded under "Former names" to the files the branch
  changed and to no others. Where main and the branch gave one net different new names, **main's name wins**, and the handoff says what each name
  says the signal is: if they mean different things, somebody has misread the circuit, and no tool notices that.
- **A refresh puts off renaming what a claimed package uses** (`tools/names.py inuse` and `putoff`; the list is `notes/renames-put-off.tsv`), looks
  again before it pushes, and renames all the same once two refreshes have put a name off. It cannot see work that is not pushed; the merge
  gate stops an old name left that way, and `--catch-up` clears it.

Tested on a throwaway copy with a remote of its own: a plain catch-up, a net renamed on both sides, a name that is another signal's on main, a
second name kept by an `@alias`, a name put off twice, and an edit of the page.

## 2026-12-25 00:06 UTC  /handoffs6845: a command for applying handoffs

At the user's request. The steps of a handoff pass stood partly in `CLAUDE.md`, partly in `notes/workflow.md`, and partly nowhere; they are now
in `.claude/skills/handoffs6845/SKILL.md`, and the other two only point to it. The user's decisions: **anyone with write access may run it**, as
with `/refresh6845`; not in the session that traced what it applies; and what is the owner's to decide (standing rules, the Queue's order, tasks to be
dropped, another's claim, pull requests) is listed in its report, not done. Written down for the first time: a handoff sent by mistake is removed
unapplied; every difference `tools/sameconn.py` shows against the last pass is explained; a Re-read item names the blocks still to do; what the pass
adds of its own is labelled so; `out/` is rebuilt only if what it is made from has changed.

`/trace6845` takes four lessons from earlier runs: a handoff file of its own for each run, read before it is sent; a review's number counted from the
notes too, not only from the local folders; no new label in a geometry-only fix; and the edit seen to have landed before `sameconn.py` is believed.

The command's checks were run once as written, without the lock and without applying anything. No pass has been made with it yet.

## 2026-12-25 00:16 UTC  Handoffs applied: `cdp3` (R6), `wrs` run 2 (R13, R11, R18, R20); R101 new

Coordinator (Tom Seddon's session, Claude Opus 5.6), the first pass made with `/handoffs6845`. Two handoffs of Matt Godbolt's (Fable 5.2):
`cdp3` (merged ae4830d1, review rounds 8 and 9) and `wrs` run 2 (merged 5554d59b, review round 1); both claims are released.

**Found.** `cdp3`: line f, R14 as read, is two metals in all six columns. The stub out of row A ends at y 8828 on nothing (`cdp3_a_c#_ffloat`, six
pieces) and `cdp3_f_c#` begins on the pad of its link: six nets more, no transistor and no equation changed. c0's and c1's VCC rails are drawn, which
joins three more pieces of VCC to the main one. `wrs`: the four write strobes are as drawn along their whole way, no row steps a track.
`tools/sameconn.py ec9cea72` over all files: 6 differences, the six floating pieces, all explained.

**Lists.** `cdp3` and `wrs` rows; R6 (left: `cdp4`, `rdp3`, `areg`), R13 (next `slbus`), R18 (left: `slbus`), R11 and R20 without `wrs`; R100 rewritten: two
VCC pieces and ten VSS pieces are left. The VSS list and the blocks named there are this pass's own reading of `tools/amr_supply.py`, not a handoff's.
**R101 is new**, as `cdp3`'s handoff proposed: a dark stretch at a pad that every column shows need not be the pad's ring; `cdp2`, `cdp1`, `rdp2`, `larr`
were closed with a tool that cannot tell. This pass asks for the same test in what is left of R6. Corrections in the notes of `cdp4` and `eof`.
Not applied, for the owner: the trap line proposed for `notes/tracing-guide.md`.

**Checked here**: line f's gap in c2, c3 (metal and clean shot) and c4 (both metal shots and the clean shot), and both VCC rails in overview, all as
described; c5-c7 and `wrs` (no connection changed) were not looked at. 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,454 of 1,648
equations firm, 47 INPUT?, 147 DEPENDS; 557 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced and in no Queue row.

`out/`: the netlist, the report and the SVG are rebuilt. The floor plan is left as it was: its sources have not changed, and this computer lacks the
font it was drawn with, which makes the labels much smaller.

## 2026-12-25 00:24 UTC  Trap 11: a dark stretch at a pad; the floor plan's labels on a Mac

Both decided by the user after the handoff pass above.

- `notes/tracing-guide.md`, trap 11, takes the line that `cdp3`'s handoff proposed: a dark stretch at a pad that every column shows is not thereby the
  pad's ring, with the test that tells them apart (R101).
- `tools/build.py` draws the floor plan's labels in Verdana where DejaVu Sans is missing (a Mac), which gives nearly the same picture; DejaVu is still
  tried first, so nothing changes on Linux. With neither font it warns not to commit the picture. `/handoffs6845` builds with
  `--no-floorplan` unless the floor plan's own files changed, since two computers' pictures still differ in small things.

`out/` is not changed by this.

## 2026-12-25 23:36 UTC  Handoffs applied: `mrach` (R15), `cdp4` (R6), `slbus` (R13, R18), `ur` (R16), `rde` (R17, R20), `r9m` (R19); R17 and R18 done

Coordinator (Tom Seddon's session, Claude Opus 5.6), with `/handoffs6845`. Six handoffs of Matt Godbolt's (Fable 5.2), all re-reads, all claims released:
`mrach` run 2 (merged 9b06d09a, review rounds 1-2), `cdp4` run 16 (e8baba11, round 17), `slbus` run 2 (ec93c8e6, round 1), `ur` run 8 (089eab49, round 7),
`rde` run 2 (de5be733, round 1), `r9m` run 2 (f7d63e62, round 1). None was sent by mistake.

**Found.** No connection changed anywhere: `tools/sameconn.py 5a194c40` over all files says `connections identical`. `cdp4`: every vertical metal of the
array is one metal and reaches its pads (R101's test); the one new piece of metal is the VSS strap x 7858-7906, y 13626-14060. `slbus`: no row steps a
track outside the knot at x 11735-11931. `ur`: sl3's source box, weak in chip 2, is diffusion. `rde`: what the follower could not see is metal lying half
over an edge. `r9m`: no undrawn open diffusion in x 4100-8340, y 2550-4540. `mrach` had its first independent review. Pads and legs moved by a few pixels
in `mrach`, `slbus`, `ur`, `rde`.

**Lists.** The six packages' rows; the Queue rows `ur` and `cdp4` (continue) are done (what `cdp4`'s long row told of the leads outside the array was in its
notes already). R17 and R18 done. R6 (left: `rdp3`, `areg`), R13 (next `r9m`, `bust`), R15 (left: `rdp3`), R16 (left: `eof`), R19 and R20 (their Block
columns now name only what is left), R74 without `mrach`, R100 (nine VSS pieces left, checked with `tools/amr_supply.py`). Corrections in the notes of
`rdp1`, `tcw`, `tc1`, `lc3`, `cdp2`. No ambiguity opened or closed; `notes/operation.md` has nothing to change.

**This pass's own.** (1) `rde` left it to the coordinator whether y 6236-6249 of `db_b6` (x 8118, over `tc2`'s box) should be `?M` by R41's rule, since no
edge line there is certainly the metal's. The trace is as merged, and the place is under R41's Left beside `ral`'s, which is the same case. (2) `rdp1`'s
notes said that `r5c_b3` and `r5c_b4` wait for uncertain pieces of `slbus`: they are FIRM, and the notes say so now. (3) R17 is closed as `rde`'s handoff
proposed; the routes and ends it might have been kept for are R11's, R20's and R38's.

**Checked here**: `cdp4`'s strap in chip 2's metal shot and the clean shot: as described, one metal with the s1 rail, field under it, no contact. Not looked
at: the places of the other five, where no connection changed. 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,454 of 1,648 equations firm,
47 INPUT?, 147 DEPENDS; 557 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced and in no Queue row, as at the
last pass (the Queue's regions have not changed; the largest patches are (17025,4075)-(17700,4475), (17050,6825)-(17250,8400), (11500,9525)-(11650,10525);
not looked at again).

`out/` is rebuilt whole: `cdp4`'s floor-plan fragment has a new block (the strap), so the picture is redrawn too, with this computer's font.

## 2026-12-26 13:57 UTC  Handoffs applied: `rdp3` (R6), `dpad` (R11), `r9m` (R13), `bc2` (three), `larr`, `tr1`, `bc1`, `bc3`, `busl` (R16); R16 done, R102 new

Tom Seddon's session (Claude Opus 5.6), with `/handoffs6845`. Eleven handoffs of Tom Seddon's runs on Fable 5.2, all re-reads, all claims released: `rdp3` run 5
(merged 0a00c781), `dpad` run 2 (f067d4e9), `r9m` run 3 (c77e0482), `bc2` runs 14-16 (20109001, c07b056d, 9c368d3a), `larr` run 12 (6564de64), `tr1` run 3
(4b0a0e6c), `bc1` run 3 (934294db), `bc3` run 3 (dc1fae58), `busl` run 21 (8aa20553). This session traced and reviewed none of it. None was sent by mistake;
`bc2`'s third replaces the status lines and the R16 text of its first two.

**Found.** No connection changed: `tools/sameconn.py 185e0518` over all files says `connections identical`. **R16 is done**: all 386 channels that `trace/eof.txt`
draws, and its copies of `tl1`'s latch cells, are channels as drawn; some seventy shapes round them moved 3-40 px to their edge lines. Two loads are narrower for it:
`clk_w_n`'s is 27/55 (was 53/44), `sl_eq_r5_n`'s 32/40 (was 38/40). `rdp3`: every vertical metal is one metal, seen up to the hole at 139 pad sides; the right datapath's first
ground and supply rails, drawn by nobody between y 13480 and y 14690, are drawn. With `dpad`'s row J into I' **all VSS is one piece of drawn metal**; VCC is two pieces, and the
second, (13571,5664)-(14046,16900), has no feed yet (R100). `r9m`: no row steps a track but the three of the knot, as drawn.

**Lists.** The packages' rows. R16 done; R6 (left: `areg`), R11 (without `dpad`), R13 (next `bust`), R35(b) (more readings of `tl1`'s masters), R93 (without `dpad`), R100, R101 (how to
read `rdp2`'s pads). **R102 is new**, as `bc1`'s handoff proposed: the outer edges of the rectangles `trace/eof.txt` draws in `bc2`/`bc4`'s, `larr`'s and `tr1`'s regions, which R16's cuts leave
out; `busl`'s handoff, which proposes R16 done, does not mention it, so it has an item of its own. Corrections in the notes of `eof` (24 sentences marked where they stand, and a section at the
end), `bust`, `rdp1`, `rdp2`, `bd1`. No ambiguity opened or closed; `notes/operation.md` has nothing to change.

**This pass's own.** (1) `eof` is a closed prefix, and five handoffs asked under which prefix its file is re-read: the rows `eof`, R11 and R12 now say "the prefix of the region", which is what R16's
runs did; R11's counts by region are this pass's reading of `tools/padjoin.py --file eof`. (2) The comment in `trace/eof.txt` that `tools/rename.py --catch-up` falsified in every branch (it
quoted a former name) no longer quotes the name; the tool is unchanged. (3) `rdp3`'s status line left out R80, whose row still has `rdp3`'s rows as left: kept in the row. (4) The comment in
`trace/bust.txt` on the end of `db_b7`'s metal says what `rdp3` found.

**Not taken up, for the owner**: `busl`'s line for the guide's section on resizing (begin the wider piece of a split strip clear of the poly, and read the W/L afterwards, since `sameconn.py` says nothing
about sizes).

**Checked here**: `rdp3`'s two rails, y 13400-14760, in chip 2's metal shot and the clean shot: each one metal, as drawn. `dpad`'s row J into I' at the first copy, in both metal shots and the clean
shot: metal on both sides of one dark line at y ~7392, as described; the other seven copies not looked at. None of the resized shapes was looked at, nor the flags of R102.
2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,454 of 1,648 equations firm, 47 INPUT?, 147 DEPENDS; 557 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced
and in no Queue row, as at the last pass (the picture not looked at again).

`out/` is rebuilt whole: `rdp3`'s floor-plan fragment has a new block (the two rails), and the numbers of the blocks after it move by one.

## 2026-12-26 14:11 UTC  The guide takes `busl`'s line on resizing

Decided by the user after the handoff pass above: `notes/tracing-guide.md`, section 5, says to begin the wider piece of a split strip clear of the poly, and to
read the W/L in the extraction afterwards, since `tools/sameconn.py` says nothing about sizes. Nothing else changes.

## 2026-12-26 14:27 UTC  Refresh

The twenty-seventh refresh, run by Tom Seddon (the owner's session, main checkout, Claude Fable 5.2), the first since 2026-12-24 21:52 UTC.
It takes in the 19 runs whose handoffs were applied since then (journal, 2026-12-25 00:16 to 2026-12-26 13:57), all re-reads: `cdp3`, `wrs` run 2,
`mrach` run 2, `cdp4` run 16, `slbus` run 2, `ur` run 8, `rde` run 2, `r9m` runs 2 and 3, `rdp3` run 5, `dpad` run 2, `bc2` runs 14-16, `larr` run 12,
`tr1` run 3, `bc1` run 3, `bc3` run 3, `busl` run 21. No handoff waited, no one else pushed during the run, and no ambiguity waited for a Fable check.

**Renames: none.** `tools/names.py candidates`, run on the tree of the last refresh's end (db1c63ba) and on this one, gives the same list line for line,
and the `@alias` lines of all trace files are the same set. The only names new since then are the six floating pieces `cdp3_a_c#_ffloat`, which have
their glossary row. None of the 19 handoffs proposes a rename, and no uncertain item was made firm (557 as before), so nothing in section 2 has
moved to section 1. Nothing is put off (`notes/renames-put-off.tsv` does not exist). The master list's `rename` row says so.

`notes/operation.md`: 1,454 of 1,648 equations are firm, 47 INPUT?, 147 DEPENDS, as on 2026-12-24; `tools/unsure.py --equations` differs from that
day's only in the numbers of two unnamed nets. Changed: the header figures (2,580 nets), the dates of the two counts, and the Re-read range (R1-R102).
The row on R14 was checked against `cdp3`'s finding that line f is two metals: `cdp3_f_c#` = NOT `cdp4_la_c#_n2` still reaches `cdp4`'s selector, so the
row stands. The two loads that R16 made narrower are not on the page.

Figures: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; coverage 95.5 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in
no Queue row 0.2 %. 0 names outside the glossary, 0 open joins, 0 ports parse errors, no former names in the documents. `out/` rebuilt: identical to
what the handoff pass of 13:57 committed, so only the cost report changed. The floor plan was looked at round `rdp3`'s new rails and `cdp4`'s strap:
nothing misplaced. `notes/progress.tsv` has no new line.

**Left unrenamed on purpose**, as at the last two refreshes:

- The toggle (`tcw_m6320`, `tcw_o3240`), latch c (`tcw_c`, `tl5_w4503`) and the latch `fld_a_in` / `tcw_o3820`: named for the field when that is shown.
- `cdp2_w7128`, `cdp2_w7272` (AMB-048); `tc1_w1`; `tc2_sr_s` (AMB-075); `larr_cin_s0`.
- Everything in `names.py candidates` section 2 (joined only through an uncertain item), among it `tc1_x1_u` / `tc1_x1` (AMB-020). Of section 1,
  pin names made by cell templates and the aliases whose glossary rows say why both names are kept (`ar#_q` beside `ar#`, `cdp1_b#_b` beside `ra#_cmp`,
  the pad cells' `_p` and `_in` names, the counter cells' `_md`, `_mt` and `_tab` pins, `larr`'s and `eof`'s names beside `mac#`, `cdp4_n_s#` beside `rd_b#`).

**Catch-up for branches in flight**: nothing to catch up with.

## 2026-12-26 21:52 UTC  Handoffs applied: `areg` (R6), `bc2` (R11), `bc4` (five: R12, R35, R96); R6 done, AMB-066 resolved

Tom Seddon's session (Claude Opus 5.6), with `/handoffs6845`. Seven handoffs of Tom Seddon's runs on Fable 5.2, all re-reads: `areg` run 3 (merged a553f6e3), `bc2` run 17
(445b745e), `bc4` runs 6-10 (834953f8, 8a042bb9, 3734c223, 3ad65818, dedcf80b; its claim is kept). This session traced and reviewed none of it. None was sent by mistake; `bc4`'s
fifth status line replaces the first four.

**Found.** No connection changed: `tools/sameconn.py 22adc46f` over all files says `connections identical`. **R6 is done** with `areg`: every full-length line of every array block is read. `bc2`:
R11's 27 contacts in x 9000-11000, y 14050-18550 are all as drawn. `bc4`: fourteen boxes (39 `?` items) are read at their own places and firm, so of the cursor's chain before the CUDISP pin
the second and the fourth latch, the inverters' ties, the three skew NORs' ties and the NOR `cudisp_drv_in` are firm, and so is `eof_w16040` = NOT `ck_out`, the enable of the latches open
while `ck_out` is low. Left on the chain: the first and the third latch's ties, the box on `eof_w17000`'s input (`eof`'s Ambiguity 341) and the thin metal of `bc2_e15343` (AMB-065).

**Lists.** The rows of `areg` and `bc2`-`bc4`. R6 done; R11 (without `bc2` and `trace/eof.txt`'s 17), R12 (518 items, new counts), R35 (left: `bc2`'s own pair), R61, R81 (a limit of the fringe
test), R96 (without `eof` and, done since 2026-12-23, `r9c`), R102 (the M rail south of y 17540, an E-rail piece). AMB-066 resolved, as `bc4` run 9 proposes; AMB-026 brought up to date. Corrections in the
notes of `eof` (marked where they stand, and a section at the end), `bc2`, `rdp3`, `bd2`, and in nine rows of `notes/signals.md`; `notes/operation.md` says firm where `tools/unsure.py --equations` does.

**This pass's own.** (1) `bc4` run 6 counts `bc4_w17127` among the equations it made firm; it was firm before (the comparison with the last pass's list): thirteen equations are newly firm, not fourteen, which is
what the runs' totals say too. (2) `areg`'s remark on rails' diagonals drawn from low-zoom views, left to the coordinator to take or not, is a sentence in R102 (`rdp3`'s three pieces) and not an item of its own:
geometry only. (3) `notes/operation.md` still called `bc2_e15864` = NOT `eof_w17000` and that metal's three stretches marked; they are plain since `eof` run 128 (2026-12-09), and the page says so now.

**Not taken up, for the owner**: a line on the fringe test's limit for trap 46 of the guide (`bc4` run 7); a change of `tools/costs.py`, or a line in `/trace6845`, for runs whose trace changes are all in
`trace/eof.txt`: check 8b then sees no model for the package unless its notes are shipped first (`bc4` run 6; the way round is in `notes/blocks/bc4.md`, Not done).

**Checked here** in the photographs with the trace over them: `bc4_e17127`'s tie (AMB-066) and the box of `cudisp_drv_in`'s NOR, both in the two metal shots and chip 2's stripped shot; `eof_w16040`'s tie in the
metal shots and the clean shot: each box lies on its ring with its poly and diffusion as described; and `areg`'s rails, y 12880-13780, in both metal shots: on the metal's edges. The other eleven boxes, `bc2`'s 27
contacts and its moved rail were not looked at.
2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,467 of 1,648 equations firm, 47 INPUT?, 134 DEPENDS; 518 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced
and in no Queue row, as at the last pass (the picture not looked at again).

`out/` is rebuilt whole (a line of `bc4`'s floor-plan fragment changed); the floor plan's picture is the same pixel for pixel.

## 2026-12-26 22:21 UTC  The guide takes the fringe test's limit; `tools/costs.py` books one shipping together

Both decided by the user after the handoff pass above.

`notes/tracing-guide.md`, trap 46: the fringe test's two-net control must pass in the shot used, at the place itself; where it fails the test says nothing (`bc4` run 7, with its figures and
what worked there instead). No Re-read item comes of it: R81 already asks for that control and carries the limit since the pass.

`tools/costs.py`: two faults behind the gate's "models seen: none" for `bc4` run 6 (check 8b). A response was booked to the packages of the next commit alone, so with `trace/eof.txt` committed 7 s before the
notes nothing went to `bc4`; and git's whole-second commit time lies before the response of the same second that made the commit. Now the commits up to 60 s after the next one count with it, only for a main
session and only for packages it worked on itself (`tools/t.sh`, an edit, a shipping), and times are compared to the second. Reviewers and other subagents are booked as before. Tested on this machine's
40,453 responses: at run 6's first gate the old tool sees no model for `bc4`, the new one 70 responses, all Fable 5.2; totals, models and days are unchanged, no package gains a model it did not have, and $76 of
$1,046 move from coordination to packages. `costs/Tom_Seddon.json` is written again with it; the other reports change when their owners next run the tool.

## 2026-12-27 14:05 UTC  Handoffs applied: bc4 (four), bc1 (five), bust, rdp3 (two), tl1, r9c, pads; R15, R78, R87 done, AMB-024 resolved

Run by Tom Seddon's session on Claude Opus 5.6, under the lock `handoffs`; the session traced none of it. Fifteen handoffs, all by Tom Seddon's runs, of 2026-12-26 23:16 to 2026-12-27 13:48 UTC:
`bc4` runs 11-14, `bc1` runs 4-8, `bust` run 2, `rdp3` runs 6-7, `tl1` run 11, `r9c` run 3, `pads` run 3. None was sent by mistake. All packages but `pads` are released; `pads` is still
claimed by its tracer (R25's rest).

**No connection changed**: `tools/sameconn.py` against the last pass (735ffcd9) says identical. All fifteen are re-reads. What they found: every `?` item in `bc1`'s and `bc4`'s regions and in `rdp3`
is read at its own place and firm, which makes twelve more equations firm (`eof_w17000`; the six units of `bc1`'s west gate column; `lc3_w9947`, `eof_w15127`, `eof_w15300`, `bc2_p15520`, `eof_w16000`);
no row of `bust` or `r9c` steps a track; `rdp3`'s rows run straight under the rails; nothing undrawn in the top-left strips; two poly pieces of the output pad driver were bare diffusion (widths only).

**Lists.** Re-read items done: R15, R78 (`rdp3` run 6), R87 (`tl1` run 11). Narrowed: R11, R12 (409 items; `bc1`, `bc4`, `rdp3` leave it), R13, R19, R20, R21, R41, R53, R66, R71, R73, R74, R80, R95, R102.
No new item. Queue row `bc1` done. AMB-024 resolved as `tl1` run 11 proposes. AMB-050 brought up to date: open for `eof_ga`, `eof_gb`, the units south of y 16300 and one stretch of `bc1_dec00_n`'s metal.
AMB-065 is open for `bc2`'s four stretches only, and its label goes from "simulate" to "trace" (R12, R41), as `bc4` run 12 suggests. Corrections in the notes of `eof` (marked where they stand, and a
section at the end), `bc2`, `cdp1`, `tla`, `bl1`, `ral`, `rad`, `bustop`, `pads`, `hcj`, `rdp1`, `rdp2`; in `notes/signals.md` (five rows) and `notes/operation.md`, which says firm where
`tools/unsure.py --equations` does.

**This pass's own.** (1) R20's Block column now names the blocks of the item's three kinds of place, taken from its own status, so that `tools/nextwork.py` can hand it out. (2) `bc1` run 8 counts 468
uncertain items where the tool now says 409: the difference is `rdp3`'s latch cell, placed 59 times, whose one `?D` run 7 made firm. (3) The geometry faults found in other packages' files are recorded in
those blocks' notes and not edited in the trace.

**Not taken up, for the owner.** (1) Sentences proposed for `notes/tracing-guide.md`: trap 27 (`bc4` runs 12 and 13, `bc1` run 8), trap 30 or 27 (`bc1` run 6), trap 39 (`rdp3` run 6), trap 2 (`tl1` run 11), the wording
of R21's trap (`pads` run 3), R102's lesson (`bc4` run 14). (2) R13: every block it named is done; close it, or name more. (3) `rdp3_lat`'s ground land at nine row west ends: a second cell, or a trace format in
which `@inst` can leave out and replace items (geometry only). (4) R21 is narrowed to `clock` and `busc`, as `pads` run 3 proposes, though the item once said "any block".

**Checked here** in the photographs with the trace over them: AMB-024's place (chip 2's metal and stripped shots), the box on `eof_w17000`'s input (chip 2's metal shot, the clean shot), the arm and tie of piece `u15100`
and the output pad driver's west row ends (both metal shots; chip 1's is too dark to say at the latter); `tla`'s long contact, and the poly ends of `cdp1`, `ral` and `pads`. All as the handoffs say. **Not looked
at**: the other boxes of `bc1` and `bc4`, their nine thin-metal stretches and 28 outlines, `bust`'s stretches, `rdp3`'s strips, hold device and rails, `r9c`'s contacts, `tl1`'s scan, the other places of `pads`' boxes.
2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,479 of 1,648 equations firm, 47 INPUT?, 122 DEPENDS; 409 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced
and in no Queue row, no red in the picture.

`out/` is rebuilt but for the floor plan, whose inputs have not changed.

## 2026-12-27 14:14 UTC  R103 added: the ends of rows of repeated cells

At the user's word, after the handoff pass above. The latch cell `rdp3_lat`'s ground land at nine row west ends stood at the end of R95 as "waits for the owner"; it is part (1) of R103 now, and R95 keeps its seven
tabs. No decision on the trace format is needed for it: the land and its hole can be small cells of their own (proposed, not tried). Part (2) is what the pass had left out: `rdp3` run 7's warning that other
arrays' cells may be drawn wrong at their row ends in the same way. No trace file changed.

## 2026-12-27 14:18 UTC  The guide takes the runs' sentences; R13 closed

Both decided by the user, from the list "Not taken up, for the owner" of the handoff pass of today.

`notes/tracing-guide.md`: trap 2 (bare diffusion that looks like a poly strip in a gap between two metals, `pads` run 3, R21; the dark bar at a wide rail's west edge, `tl1` run 11), trap 27 (three cautions: `bc4` runs 12
and 13, `bc1` run 8), trap 30 (a wide metal that looks notched over a box, `bc1` run 6), trap 39 (where red over green fails under a rail, `rdp3` run 6), and section 6, step 3 (an outline is drawn to its own line,
R102, `bc4` run 14).

R13 is done: `rab`, `wrs`, `slbus`, `r9m`, `bust` and `r9c` are read, and its general clause named no other block. Trap 10 stands for new work.

**No Re-read item comes of the red-only test** (`tools/tl3_thin.py`), and that was measured: over the 554 vertical metals up to 16 px wide that the trace draws plain, outside cells, asking for green as well lengthens a stretch dark in
both chips past 14 px at 17 places (`dbus` 5, `eof` 5, `tl1` 2, `cdp1`, `cdp2`, `lc2`, `mal`, `ur` 1 each), the longest 21 px, and red alone had most of each dark already (65-93 % of its rows). Horizontal metals and those inside cells
were not measured, and none of the 17 was looked at in the photographs. The tool itself is unchanged.

## 2026-12-27 14:25 UTC  The `pads` claim released

By the user's decision. Everything on the branch is in main (738704b6). The claim had been kept for R25's rest but still described its work as R21, so `tools/nextwork.py` offered R21 to nobody; now R21
(`clock`, `busc`) and R25 (the RES/LPSTB, CLK and E buffers) are both free to take.

## 2026-12-27 14:48 UTC  Refresh

The twenty-eighth refresh, run by Tom Seddon (the owner's session, main checkout, Claude Fable 5.2), the first since 2026-12-26 14:27 UTC.
It takes in the 22 runs whose handoffs were applied since then (journal, 2026-12-26 21:52 and 2026-12-27 14:05), all re-reads: `areg` run 3, `bc2` run 17,
`bc4` runs 6-14, `bc1` runs 4-8, `bust` run 2, `rdp3` runs 6-7, `tl1` run 11, `r9c` run 3, `pads` run 3. No handoff waited, no one else pushed
during the run, and no ambiguity waited for a Fable check.

**Renames: six aliases consolidated**, all in `trace/eof.txt`, the node labels of the six units of `bc1`'s west gate column onto their outputs' names.
Each pair was held by an `@alias` across the tie at the node's exit while that tie was drawn uncertain; `bc1` runs 5 and 6 read the six ties at
their own places and drew them firm, so each alias joined two names on firm geometry (the same classification of every `@alias` line on the tree of
the last refresh's end, c7c9acd1, and on this one differs in these six lines and in no other):

- eof_w15540 -> eof_w15523
- eof_w15800 -> eof_w15781
- eof_w15270 -> eof_w15262
- eof_w15120 -> eof_w15128
- eof_w15980 -> eof_w15998
- eof_w16197 -> eof_w16218

`tools/names.py compare`: 6 nets renamed, only names changed. `tools/names.py candidates` is otherwise line for line as at the last refresh, no net
name is new since then, and none of the 22 handoffs proposes a rename. All six were `free` (no claim is active); nothing is put off
(`notes/renames-put-off.tsv` does not exist). The sentences of `notes/signals.md` (the row `eof_w#`) and `notes/blocks/eof.md` that named both
halves of a pair are reworded to describe the node's label; the six pairs are in "Former names". The master list's `rename` row says so.

`notes/operation.md`: 1,479 of 1,648 equations are firm, 47 INPUT?, 122 DEPENDS, as the handoff pass of 14:05 left them; the renames change no
equation. Against the last refresh's tree 25 equations are newly firm and one (`eof_w17427`) went from DEPENDS to INPUT?; the page's rows on all 26
were checked against `tools/unsure.py --equations`. Changed: the header (2026-12-27, the 22 runs), the Re-read range (R1-R103), and in the row on
the ripple counter two notes that still called `eof_w16040` = NOT `ck_out` marked (firm since `bc4` run 10), three sentences that earlier renames
had left reading "A is A", and two statements that the enable of `bc2`'s latch unit a was not followed: it is `bc2_w14955` = NOR(`rst_lat`, `ck_out`)
(firm), as the row on `ck_out` has said since 2026-11-23.

Figures: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; coverage 95.5 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in
no Queue row 0.2 %. 0 names outside the glossary, 0 open joins, 0 ports parse errors, no former names in the documents. `out/` rebuilt: only
`out/hd6845s.svg` changed (the six labels). The floor plan's picture is unchanged; looked at round the bottom-centre logic: nothing misplaced.
`notes/progress.tsv` has no new line.

**Left unrenamed on purpose**:

- The toggle (`tcw_m6320`, `tcw_o3240`), latch c (`tcw_c`, `tl5_w4503`) and the latch `fld_a_in` / `tcw_o3820`: named for the field when that is shown.
- `cdp2_w7128`, `cdp2_w7272` (AMB-048); `tc1_w1`; `tc2_sr_s` (AMB-075); `larr_cin_s0`.
- Local inverters of named signals, newly firm among them `eof_w16040` = NOT `ck_out` and `eof_w15128` = NOT `rst_n`: considered for `ck_out_n` and
  a fifth name of `rst`, and left, as the earlier refreshes left `bc3_w17605`, `tl3_w3373` (both NOT `ck_out`), `tcw_o3550`, `lc1_w7170` (NOT `rst_c`)
  and `bl1_ck_n`: the page and the glossary give each one's equation. For the owner to decide if such copies should carry the signal's name.
- Everything in `names.py candidates` section 2 (joined only through an uncertain item), among it `tc1_x1_u` / `tc1_x1` (AMB-020). Of section 1,
  pin names made by cell templates and the aliases whose glossary rows say why both names are kept (`ar#_q` beside `ar#`, `cdp1_b#_b` beside `ra#_cmp`,
  the pad cells' `_p` and `_in` names, the counter cells' `_md`, `_mt` and `_tab` pins, `larr`'s and `eof`'s names beside `mac#`, `cdp4_n_s#` beside `rd_b#`).

**Catch-up for branches in flight**: no package is claimed; a branch that still has one of the six node names runs `tools/rename.py --catch-up` after merging main.

## 2026-12-27 14:57 UTC  Local inverters of named signals keep their place names for now

Decided by the user, on the question the refresh above left for the owner: "this can get fixed later". A local inverter or buffered copy of a named
signal that is a net of its own (`eof_w16040` = NOT `ck_out`, `eof_w15128` = NOT `rst_n`, `bc3_w17605`, `tl3_w3373`, `bl1_ck_n`, `tcw_o3550`, `lc1_w7170`)
is not renamed by a refresh until the whole circuit is known: a rename changes no connection and can be made in one step at any time, four nets are
NOT `ck_out`, so a good name says what each copy is for, and names given early have misled (`rst_ck`, `rst_rc`, `rst_lat`). `/refresh6845`, step 2,
"Leave alone", says so now; a refresh lists them as left on purpose and does not ask again. No trace file changed.

## 2026-12-27 21:50 UTC  Handoffs applied: tr1 (two), bc3 (five); R53, R81, R102 narrowed, R104 new, AMB-050 resolved, AMB-082 new

Run by Tom Seddon's session on Claude Opus 5.6, under the lock `handoffs`; the session traced and reviewed none of it. Seven handoffs, all by Tom Seddon's runs of 2026-12-27, 15:51 to 21:28 UTC: `tr1` runs 4-5,
`bc3` runs 4-8. None was sent by mistake. `tr1` was released by its tracer; `bc3`'s last handoff says "continuing", but the user stops tracing for a few days and the claim was released at 21:36 (05c06337).

**No connection changed.** `tools/sameconn.py` against the last pass (52a2e9e) lists 90 differences, all of them the six aliases that the refresh of 14:48 consolidated (its entry names them); against that refresh (36d733f6)
it says identical. All seven are re-reads. What they found: every `?` item that `trace/eof.txt` draws in x 7000-9000, y 14050-18550 is now firm, which makes 17 more equations firm: the two DISPTMG latch pairs
(eight), their inverters `eof_w16607`, `eof_w16737`, `bc1_g6_in`, the three terms of the pin's NOR with `eof_w17430`, and the select drivers `eof_ga`, `eof_gb`. So DISPTMG is firm from `eof_w16000` to the pad driver's input.
`tr1`'s row: its fifteen load ties stand, five contacts are as drawn, twelve outlines moved 4-8 px.

**Lists.** Rows of `bc2`-`bc4` and `tr1`. Narrowed: R11 (left of `trace/eof.txt`: 15 contacts, the ten outside a package now named by place), R12 (378 items; `bc3`'s region leaves it, `tr1`'s eight are not decidable), R35, R41,
R53 (left: `bc2`), R81 (left: `cdp1`, `cdp2`, `ral`), R102. R104 new, as `tr1` run 5 proposes: fringe tests made on raw row cuts. **AMB-050 resolved**: no handoff proposed it; this pass concluded it and a read-only Fable 5.2 agent
upheld it with corrections, taken over. Corrections in the notes of `eof` (marked where they stand, and a section at the end), `bc1`, `bc4`; in `notes/signals.md` (three rows), in six comments of `trace/eof.txt`, and in
`notes/operation.md`, which says firm where `tools/unsure.py --equations` does.

**This pass's own.** (1) **AMB-082**: `bc1_dec10_n`'s thin metal over the output boxes of five units of column B. It stood in AMB-050 and in `eof`'s Ambiguity 360 only, one of its readings is a short, and the Fable agent asked for
an entry of its own. (2) R102 names `bc3`'s region too: two handoffs say it was never run there. (3) R104: the cuts `tcw` run 7 quotes are columns, which the bias does not touch, so `larr` is the block to read first. (4) The Block columns of
R31, R35, R41 name only what is left, so that `tools/nextwork.py` does not hand out finished blocks. (5) One sentence of `notes/operation.md` still called the reload latches' enable marked; it is firm since `bc1` run 5.

**Moved here from three rows that had grown too long.** R11, done: `tla`, `trunks`, `ras`, `rab`, `sel`, `rdp3` (to 2026-12-23); 2026-12-24, Matt Godbolt: `bd1` run 7, `bd2` run 12, `wl` run 3, `clock` run 5, `rdp2` run 6 (with `rdp3`'s
fourteen), `pads_out` and `inrow` (`pads` run 2), `mra` run 15, `ur` run 7, `larr` run 11, `wrs`' routes (run 2); 2026-12-26: `dpad` run 2 (sixteen cases), `bc2` run 17 (its ten, and `eof`'s 17 in x 9000-11000, y 14050-18550); 2026-12-27:
`bc1` run 4 (`eof`'s seven in x 7000-9000, y 14050-16300; one pad metal widened), `r9c` run 3 (its `tools/follow.py` routes, no jump), `tr1` run 4 (`eof`'s five), `bc3` run 7 (its three and `eof`'s (8350,17248)). R35, done: the inverter's
gate at the master 12 -> 21 (`tl1` run 5); ties at `tl3`'s latches A, B, C, `tl4` (run 14), `tl5` (runs 3-5; run 7: `tl5_inv` at its two places, within tolerance), `lc1` (run 4), `bc3`'s `tl5_inv` (2026-12-17), `lc2` (runs 11-12), `bc4`'s two latches
(runs 6-7: the second on the W rail, the fourth, mirrored, east of the M rail; six ties). R41, done 2026-12-22: `tc1_ns3` over `rax`'s boxes (`rax` run 2), `tcw_b` over (6449-6485, 3816-3850) (`tcw` run 7, `tools/tcw_fringe.py`); 2026-12-27:
six stretches of `bc2_e15343`'s metal (`bc4` run 12), `bc1_dec00_n`'s over U, V, X (`bc1` run 8). R41's list named, besides what is left: `tl3`-`tl5`, `lc2`, `lc3`, `cdp1`'s slice-0 data line over `eof`'s inverter and the other slices' bit
lines, `mra`'s L1-L3. R81's `tr1` ties had a negative control for their width: 22 px with three lines against 12-15 px with two.

**Not taken up, for the owner.** Sentences for `notes/tracing-guide.md`: trap 46 (`tr1` run 5: align the colour planes of a row cut first; follow a sliver to its end; under a thin metal's margin the clean shot shows ground), and
trap 27 (`bc3` run 5: the margin-line test is good on a side only where the uncovered copies have no line on that side). The first is in R81's and R104's rows meanwhile.

**Checked here** in the photographs: `eof_sdrv`'s exit at its upper placing and the upper tie of `lat17` (chip 2's stripped shot, the clean shot), the VSS rail's step at (8350,17248) (both metal shots), all with the trace over them, and X's box under
`bc1_dec10_n`'s metal (four shots, no trace). The first and third read as the handoffs say; `lat17`'s tie is murky, as its handoff admits; X's box has a contact's look in three of the four. **Not looked at**: the other ties of `bc3` runs 4, 5 and 8,
`bc1_dec00_n`'s stretch, `bc3`'s other contacts and thin metals, and everything of `tr1`'s.

2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,496 of 1,648 equations firm, 47 INPUT?, 105 DEPENDS; 378 uncertain items; 0 names outside the glossary, no former names left; 0.2 % untraced and in no Queue row, no red in the picture.
`out/` is rebuilt but for the floor plan, whose inputs have not changed.

## 2026-12-27 22:31 UTC  The guide takes two sentences of today's runs; R105 added

Decided by the user, from the list "Not taken up, for the owner" of the entry above. `notes/tracing-guide.md`: trap 46 (align the colour planes of a row cut, follow a sliver to its end, ground under a thin metal's margin: `tr1` run 5)
and trap 27 (a margin line counts only on a side where the uncovered copies have none: `bc3` run 5).

**R105 is new, by the re-read rule**: `eof` run 83 leaned on the east margin line, without that control, at four of W's stretches in `tla` where the box is as wide as the metal. The other readings that quote margin lines were looked
through in the notes only: `bc1` run 8 has the control, `bc4` run 12 calls them support and no proof, and `eof` run 84's and `lc2`'s box have other evidence beside them; none is listed. No trace file changed.

## 2026-12-27 22:47 UTC  Refresh

The twenty-ninth refresh, run by Tom Seddon (an agent started by the owner's session for this one run, main checkout, Claude Fable 5.2), the second of the day.
It takes in the seven runs whose handoffs were applied at 21:50 UTC, all re-reads: `tr1` runs 4-5 and `bc3` runs 4-8. No handoff waited, no package is
claimed, no one else pushed during the run, and no ambiguity waited for a Fable check (`tools/closurecheck.py --waiting`: 0).

**Renames: one alias consolidated**, in `trace/eof.txt`:

- eof_w17517 -> bc1_dec00_n

The label on row 3 of the NOR `u6` (the second gate of DISPTMG's third term, `eof_w17472`) kept its place name beside `bc1`'s decode line, held by an
`@alias`, while three stretches of the thin metal x 8643 between them were `?M`. `bc1` run 8 drew two of them plain (over V's and X's tie boxes) and
`bc3` run 5 the third (over `nor17`'s, y 17199-17250), so the two labels stand on one net of firm geometry. Found by classifying every `@alias` line
with all uncertain items removed, on this tree against the last refresh's: three lines differ, this one and the two below. `tools/names.py compare`:
1 net renamed, only names changed. `free` (no claim); nothing is put off (`notes/renames-put-off.tsv` does not exist). `tools/names.py candidates` is
line for line as at the last two refreshes, and none of the seven handoffs proposes a rename. Reworded before the rename: eight sentences of
`notes/blocks/eof.md` (the heading of run 126 among them: "the second input of the NOR `u6` is `bc1_dec00_n`"), two comments of `trace/eof.txt` and
one sentence of `notes/operation.md`. The glossary's row `bc1_dec#_n` says where the line goes; the pair is in "Former names". Two sentences of
earlier Refresh entries in this journal that listed the name as left carry "(old name)" beside it. The master list's `rename` row says so.

`notes/operation.md`: 1,496 of 1,648 equations are firm, 47 INPUT?, 105 DEPENDS (378 uncertain items), as the handoff pass of 21:50 left them; the
rename changes no equation. Against the last refresh's tree 17 equations are newly firm (the two DISPTMG latch pairs, `eof_w16607`, `eof_w16737`,
`bc1_g6_in`, `eof_w17168`, `eof_w17338`, `eof_w17430`, `eof_w17472`, `eof_ga`, `eof_gb`) and none changed otherwise; the page's rows on them already
say firm (the handoff pass), and the cursor's first and third latch and `eof_w17427` are still marked, as the page says. Changed: the header
(the seven runs, twenty-ninth refresh), the row on DISPTMG's third term (one name for the decode line, one repeated equation dropped), and the
closing reference (AMB-001 to AMB-082; the Re-read range R1-R105 was current).

Figures: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings; coverage 95.5 % traced, 99.9 % in some package region, 0.0 % neither; untraced and in
no Queue row 0.2 %. 0 names outside the glossary, 0 open joins, 0 ports parse errors, no former names in the documents. `out/` rebuilt: the label
in `out/hd6845s.svg` and the text of floor-plan block 845 (`floorplan.d/eof.txt`); no block moved, and a crop of the picture round the bottom
bus field shows nothing misplaced.

**Left unrenamed on purpose**:

- `eof_sdn_ga`, `eof_sdn_gb` beside `eof_ga`, `eof_gb`: firm joins since `bc3` run 6, but they are pin names made by the template of the cell
  `eof_sdrv`, which the rules keep; the glossary row says what they are.
- The toggle (`tcw_m6320`, `tcw_o3240`), latch c (`tcw_c`, `tl5_w4503`) and the latch `fld_a_in` / `tcw_o3820`: named for the field when that is shown.
- `cdp2_w7128`, `cdp2_w7272` (AMB-048); `tc1_w1`; `tc2_sr_s` (AMB-075); `larr_cin_s0`.
- Local inverters of named signals (`eof_w16040`, `eof_w15128`, `bc3_w17605`, `tl3_w3373`, `bl1_ck_n`, `tcw_o3550`, `lc1_w7170`): the user's
  decision of 2026-12-27; `eof_w17430` = NOT `eof_w16000`, newly firm, is of the same kind.
- Everything in `names.py candidates` section 2 (joined only through an uncertain item), and of section 1 the template pin names and the aliases
  whose glossary rows say why both names are kept, as at the last refresh.

**Catch-up for branches in flight**: no package is claimed; a branch that still has the old row label runs `tools/rename.py --catch-up` after merging main.

## 2026-12-28 21:13 UTC  Handoffs applied: lc1, bc2, cdp1, dbus, clock, cdp2, tc1, urch, pads; R25 and R98 done, AMB-065 resolved, R106 new

Run by Matt Godbolt's session on Claude Opus 5.6, under the lock `handoffs`. The session traced and reviewed none of it, but it started the nine tracers and their reviewers (Claude Fable 5.2, one run after
another, 15:46 to 19:37 UTC) and passed the review reports on unedited. Nine handoffs, one a package, none sent by mistake: `lc1` run 6, `bc2` run 18, `cdp1` run 4, `dbus` run 8, `clock` run 6, `cdp2` run 4, `tc1` run 13,
`urch` run 3, `pads` run 4. All are re-reads.

**The circuit has not changed.** Against the last pass (dac22aa7) `tools/sameconn.py` lists 12 differences, all of them the refresh's rename eof_w17517 (old name) -> `bc1_dec00_n`; against the refresh's own commit (268fb1a7): connections
identical. Newly firm: `bc2`'s first cursor latch (`bc2_w16035`, `bc2_p16067`), `bc2_w15915`, `eof_w17427`, `tc1_o4020`. Two transistor sizes are much wrong in copied cells and are put right: the write pass transistor of
`cdp1_reg` (36/23 is 61/28, eleven copies) and of `cdp2_lat` (36/23 is 64/23, twelve copies).

**Lists.** Done: R25, R98. Narrowed: R11 (`lc1`), R12 (`bc2`), R19 (`cdp1`), R20, R28, R34 (`dbus`), R21 (`clock`; `busc` is left), R22 (`cdp1_reg`, `cdp2`'s latch rows; three places in `cdp2` added), R23, R33 (`tc1`), R24 (`urch`), R35, R41
(`bc2`), R94 (`lc1`). AMB-065 is resolved as `bc2` run 18 proposes, with its limit (a break confined to a box's outline bar is not excluded). AMB-020 has `tc1` run 13's measurement of J2, as evidence. Corrected: `bc4`'s Ambiguity 4 of run 11
(`cap16b`'s tab is firm), `eof`'s Ambiguity 233 (the rounded box's frame). `notes/operation.md`: counts, the row of `bc2_e15343` gone, the first cursor latch and `eof_w17427` firm.

**Added by this pass, not a tracer's finding:** R106 as an item (the question is `bc2` run 18's: T10 of `bc4` is firm on the reading that left its twin at (9787,16257) `?`; perhaps `tl3`'s latches A and B too); the Block columns of R19 (`inrow`, `clock`,
`regs` for "the bottom rows"), R23 (`larr` for the left column), R24 and R33 (a grep of the notes, R33's not checked for what rests on the tool); `t24`/`t20` of `tc1` put with R86.

**Not taken up:** an ambiguity number for the tie (9787,16257), which `bc2` run 18 leaves optional: R106 covers it. **For the owner:** whether T10 goes back to `?` (this pass recommends it); `tools/nextwork.py` does not see that a Block entry
such as `cdp1_reg` belongs to the waiting prefix `cdp1` (`cdp2` run 4); `tools/railprof.py` has no executable bit; `costs/Claude.json` holds these runs' costs under the container's git name; whether R28 is worth going on with.

**Checked here** in the photographs: one copy each of `cdp1_reg`'s and `cdp2_lat`'s pass transistor (chip 2's metal shot and the clean shot, trace over them): the land runs on east under the gate as redrawn. **Not looked at**: everything else, the
four stretches of AMB-065 among it; no handoff says that a connection changed.

2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,501 of 1,648 equations firm, 46 INPUT?, 101 DEPENDS; 355 uncertain items; 0 names outside the glossary, no former names left. `out/` is rebuilt but for the floor plan, which the
refresh redrew after its rename and whose inputs have not changed since. Coverage: 0.2 % untraced and in no Queue row.

## 2027-01-01 14:08 UTC  Handoffs applied: lc3, bd1, pads, clock, tla, busc, cdp2, larr; R21, R23 and R105 done, AMB-083 new

Run by Tom Seddon's session on Claude Opus 5.6, under the lock `handoffs`; it traced and reviewed none of it. Eight handoffs, one a package, all from Matt Godbolt's session of 2026-12-30 (Claude Fable 5.2), none sent by mistake: `lc3` run 5, `bd1` run 8,
`pads` run 5, `clock` run 7, `tla` run 17, `busc` run 4, `cdp2` run 5, `larr` run 13. All are re-reads.

**The circuit has not changed.** Against the last pass (126e9d18) `tools/sameconn.py` says: connections identical. Newly firm, by `bd1` run 8: the latches on R4's and R0-half's matches (`bd1_n1`, `bd1_n2`, `h_eq_r0half_q`), `eof_w15955`, and the eight comparator equations
that take `hc2`; `eof_w16432` is INPUT? now (was DEPENDS), by comparator D's exit (AMB-080). Sizes put right: the series pair of `cdp2_cmp` under `ne` and `p1` (48 wide is 64, ten transistors), `ingrp`'s four pull-downs (45/25 is 95/25, 39/25 is 61/25, twelve transistors),
`busc`'s load (59/37 is 68/38).

**Lists.** Done: R21 (`busc` was the last), R23 (`larr`'s left column), R105. Narrowed: R11 (`lc3` with `eof`'s two contacts, `busc`), R12 (`bd1` with `eof`'s three), R19 (`inrow`, `clock`; left `regs`), R20 (`tla`), R22 (`cdp2`, `inrow`), R72 (`busc`; left `bust`), R96, R97 (`bd1`). R94 has `lc3`'s
lead. AMB-083 is new: two stripes across the hold device's band in the latch on R0's match. `notes/operation.md`: the counts, the row of `hc2` gone from the INPUT? table, the two latches firm in the Comparators table, and the Re-read range (it said R105, R106 exists since the last pass). `notes/signals.md`:
the same latches' aliases run through ties that are firm now.

**Added or decided by this pass, not a tracer's finding:** AMB-083's label is **new evidence**, where `bd1` run 8 proposed the simulation or a better photograph: its one reading that matters is AMB-068's question, whose label says why no program sees it. `larr` run 13's two proposals for `wl_ckgen` (two U gates about 20 and
14 px wider, band Gq's end; nets unchanged) went to R22 as `wl`, since this pass edits no trace file. R22's Block column names prefixes now (`pads` for `inrow`'s bar, `dbus`, `sel`, `ras`), so that `tools/nextwork.py` connects them with a waiting handoff.

**Not taken up:** nothing. **For the owner:** `tools/nextwork.py` does not know that `inrow` is `pads`' file (`clock` run 7; avoided in R22 by the prefix); `tools/clock_r21.py gaps --block` leaves out cell copies though its docstring says otherwise (`busc` run 4); `tools/findcell.py` on the layer `acid` ran over ten minutes on a
4,400 x 8,000 px region (`tla` run 17); `costs/Claude.json` is folded into `costs/Matt_Godbolt.json` by a script that is not in the repository (`cache/scratch/coord/costs_cloud.py`); from the last pass, whether T10 goes back to `?` (R106) and whether R28 is worth going on with.

**Checked here** in the photographs (chip 2's metal and stripped shots, trace over them): one slice of `cdp2_cmp` (the column's edges are at x 9472 and x 9541 as redrawn), both load ties of the latch on R4's match in `bd1` (the upper box's ring goes on inside the strip, the lower box lies against it), and the master of `wl_ckgen` at the
upper U gate (the closed box east of the rail is there; `tools/wl_edges.py col 11503` and `row 8489` give `larr`'s lines again). **Not looked at**: everything else, `ingrp`'s pull-downs and the second latch of `bd1` among it; no handoff says that a connection changed.

2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,513 of 1,648 equations firm, 38 INPUT?, 97 DEPENDS; 328 uncertain items; 0 names outside the glossary, no former names left. `out/` is rebuilt but for the floor plan, whose inputs have not changed. Coverage: 0.2 % untraced and in no Queue row.

## 2027-01-01 15:00 UTC  T10 of `bc4` back to `?` (R106)

The owner's decision, asked for by the handoff pass above; done by the same session (Claude Opus 5.6) under the claim `bc4`. In `trace/eof.txt` the box and the ground of the fourth latch's lower load tie, (9787,16863), are `?` again, as at its twin (9787,16257).
Only the marks changed: nothing was re-read, no shape moved, connections identical. `eof_w16920` and `bc4_m17062` are DEPENDS now; no other equation changes. Changed with it: `notes/operation.md` (the cursor's chain; one sentence there still called the first latch and
`bc2_e15343` marked, which `bc2` run 18 made firm), the glossary, `bc4`'s notes, R12 and R106. R106 is left for `tl3`'s latches A and B, whose ties are firm on the same reading.

**Added by this session, not a tracer's finding:** four more ties to R106: `bc3`'s l17 and l18 and `bd1`'s two lower ties (on R4's and R0-half's matches), which the runs 8 of those packages made firm against A, B and T10's own latch (`lat4`), with one flank as well. None was changed: the decision was about T10.
Settled since the entry above: `costs_cloud.py` is in the repository, and `tools/nextwork.py` knows a block named in a waiting handoff (Matt Godbolt, main of today).

2,580 nets, 5,421 transistors, 0 errors, 0 warnings; 1,511 of 1,648 equations firm, 38 INPUT?, 99 DEPENDS; 330 uncertain items. `out/` rebuilt but for the floor plan.

## 2027-01-01 15:37 UTC  R28 rewritten: contact sheets for every wire between two blocks; PR 27 merged

By the session of the two entries above (Claude Opus 5.6), at the owner's word. It had advised closing R28, as no block but `dbus` was named; the owner asked about the others, and the advice was wrong: a wire drawn past its end onto another wire is `joined` to `tools/openports.py`
and one net to every check, so neither the count of open ends nor the netlist says anything about it. R28 now names its 59 packages (1,182 places), and the new `tools/r28_sheets.py` makes contact sheets of them, 16 places each, with a sheet of known ends to compare with.

**Tried first**: an automatic screen of about 1,070 of the places. With the cut set to flag a tenth of sound wires it caught 21 % of 400 known metal ends and 36 % of 400 poly ends, and flagged 14 % of the places: no sign of many false ends, and no proof. The sixteen worst-scored were looked at (one scale, three shots, no review): none is a false end.
**Estimates**: the owner leaves the question of how much work is left for after a few more runs. What was found for it: counted by block, the open Re-read items are 264 tasks (172 on 2026-11-30, 291 on 2026-12-26) with ten items that named none, and the last 46 handoffs closed 105 and added 76, so no figure can be given from it. R28's 59 blocks come on top.

PR 27 (Matt Godbolt: `/trace6845` from cloud sessions) is merged as a59ec3f9, by git, as the token of `gh` here may not merge; `tools/costs.py` gives the same report on this computer. No trace file changed, `out/` is as it was.

## 2027-01-01 16:03 UTC  tools/packages.py: one place that says which package owns a trace file

By the same session (Claude Opus 5.6), on a plan the owner approved. The owner asked where `tools/nextwork.py` should have read that `inrow` is `pads`'s. Nowhere: it stood in prose in the master list, and five tools each went by file names in their own way. `tools/packages.py` now says it: `PREFIX.txt`
and `PREFIX_*.txt` are PREFIX's; `inrow` and `inprot` are `pads`'s, `amrs` and `amrw` `amr`'s; `zz_joins` is shared. `mergecheck.py`, `nextwork.py`, `openports.py` and `dashboard.py` use it (the dashboard's GitHub Action checks out named files only: `packages.py` is on that list now).

**What was wrong**: check 5c of the merge gate loaded `trace/PREFIX.txt` alone. For `pads`, which has no such file, it compared nothing with nothing and said "connections identical"; for `amr` it left out `amrs` and `amrw`. It loads all of a package's files now, and says so if there is nothing to compare. Check 8b did not see work booked to `inrow`,
`inprot`, `amrs` or `amrw`. `mrach`, `urch`, `eofw` and `bustop` passed for files of `mra`, `ur`, `eof` and `bust`. New check 2e: a trace file the branch changes has an owner.
**Nothing got through for `pads`**: its four files give the same connections as on 2026-12-20, before the check existed (285 transistors became 288, the three in parallel with others), and the same as at 987a960a, the commit its last round reviewed.
**Cost reports are left as they are**: they record by file name, and the readers translate. Translating in `costs.py` would count work twice, since a report carries old figures on under the old names.

**Checked**: before and after, `nextwork.py` prints the same today; `openports.py` has the same verdict for every port, with other neighbour names, and four of `urch`'s ports now count as listed by their partner (`amr`); on the dashboard only the cost of `amr` and `pads` and the history of `pads` changed, and it builds from the Action's partial checkout.
In local clones: with a contact of `inrow` taken out, the old 5c said "identical" and the new one names the transistor; with `pads` claimed, an item naming only `inrow` is no longer offered. **Not changed, for the owner**: 5c only warns (`CHECK_5C_FAIL` is off since 2026-12-20), so that broken clone still ended in PASS; and it is
skipped when a run changes only another package's file, as the `bc4` runs that edit `trace/eof.txt` do.

## 2027-01-01 16:28 UTC  Merge gate: check 5c fails now, it no longer only warns

By the same session (Claude Opus 5.6), the owner's decision ("Test, then make strict"). A branch whose connections differ from those of the commit its last review round names does not pass any more (`CHECK_5C_FAIL = True`): it needs a review round or a fix check first.

**Tested before**: the check replayed on all 118 merges since 2026-12-20 that left a handoff, each at its merged commit, with all of the package's trace files (as of today: `tools/packages.py`): no alarm. In 56 of them the package's own files had changed after the review, in 22 only other files of `trace/`, in 40 none. Control: the last merges of 14
packages compared with the trace of 2026-12-05 instead gave 13 alarms. The whole gate in local clones, on `pads`: with a contact taken out of `inrow` it fails (5c, status 1), with the contact made 2 px narrower it passes.
**Still open**: 5c is skipped when a run changes only another package's trace file (`trace/eof.txt` under `bc4`, for instance).

## 2027-01-01 17:21 UTC  Merge gate: check 5d, connections unchanged since the review in every trace file

By the same session (Claude Opus 5.6), on a plan the owner approved ("Build it, strict"). Check 5c is skipped when a run changes only another package's file: 22 of the 118 merges since 2026-12-20, all of them in `trace/eof.txt`, and three more changed it beside their own. **None of the 25 had changed a connection after its review.**

**Check 5d** (`tools/mergecheck.py`, a failure from the start) merges the reviewed commit with main in a temporary working tree and compares the full extraction of that with the branch's. What main brought is on both sides, so a difference is the branch's own. A conflict in `trace/` fails too, as nobody has reviewed what was put together by hand. A fix check clears either.
It costs nothing when no trace file changed after the review, otherwise two extractions side by side.
**`tools/sameconn.py`** reports a name that sits on another number of separate nets than before. It went by the sets of names alone, so a net cut in two whose halves both carry its name was "identical" (found with a planted fault: the contact (10656,2554) of `c4l_l3`). The extraction warns of such a name, so the gate's check 3 caught it; a proof made with `sameconn.py` alone did not.
**Reviewers' briefs** (`/trace6845` step 6): both name every trace file the run changed, no longer `trace/PREFIX.txt` alone.

**Tested**: 39 past merges (those 25, and 14 that took main in after their review), no false alarm; the 118 merges again with the new `sameconn.py`, none. In local clones, as `bc4`: a size changed after the review while main changed a connection of `eof.txt`, passes the whole gate; a contact taken out instead, fails on 5d alone, which names that contact's transistor and not main's;
the same with main unchanged, and with no review in the run, fails; a conflict fails, and passes once a verdict names the merged commit; a rename on main followed by `rename.py --catch-up` passes. **Little tried by history**: only 2 of the 39 had trace changes coming in from main. A rename on main of a line right beside one the run changed gives a git conflict, so it asks for a fix check though only a name changed.

## 2027-01-01 20:01 UTC  `tools/clock_r21.py` lists the copies of other blocks' cells

Reported by `busc` run 4 and fixed at the owner's word by the session of the entries above (Claude Opus 5.6). `--block X` took the items whose cell belongs to X, so it left out, without a word, the copies of other blocks' cells that X's file places.
It now takes everything X's files draw or place, and the copies of X's own cells elsewhere as before; X may be a trace file or a package (`pads`: all its files), and a name that is neither is an error, where it printed zeroes.

Checked: `gaps` and `boxes` for `clock` print the same as before, byte for byte; `gaps --block busc` gives 111 pieces where it gave 76, the same pieces and figures as `tools/busc_r21.py`. **R21 stays done**: `clock` places only cells of its own, and `busc` was read with `tools/busc_r21.py`. No other tool selects by `block` in this way. No trace file changed.

## 2027-01-01 21:29 UTC  `tools/findcell.py`: searches in seconds, and `--over X` (which copies lie under a metal)

Reported by `tla` run 17 (a 58 x 44 px master over 4,400 x 8,000 px, stopped after ten minutes); changed at the owner's word by the session of the entries above (Claude Opus 5.6).

**Why it was slow.** It searched the whole die whatever `--region` said, and scanned the whole score map (18 ms) again for every candidate; a small master has tens of thousands. Now only the region's part of the map is made, with a margin of four masters round it, and the candidates are sorted once. `tla`'s search takes 6 s at 0.6 (4,559 hits: a warning on stderr now says to raise `--min` above 200 hits).
**The hits are the same**, so nothing found with it needs a re-read: 14 searches, most of them from the notes, give the same places, turns and scores as the old tool (nine compared directly; five through a trial version that had been compared with it). Ten searches in a region took 4-111 s and take 0.1-2 s; over the whole die a large master takes as long as before. The margin: 60 random regions with three small masters, cropped against not cropped, 0 differ.

**New: `--over X`**, for the comparison trap 24 and R105 ask for: each hit ends with the share of rows on which either chip's metal shot has metal at that place, and `open`, `covered` or `?`. It is `tools/tla_r105.py`'s measure (116 hits: the same figures on all), turned with the copy (tried in all eight orientations on a drawn line). A small master without it prints a reminder on stderr. Trap 24 has the command, and R61, R65 and R106 name it.
It finds places to look at: a metal that certainly runs over scores little more than 50 %, so the figures count, not the word. R106 has a lead from the first use of it, not looked at in the photographs. No trace file changed.

## 2027-01-01 21:42 UTC  `tools/brief.py` shows the status of an open Re-read item

Found at the owner's question whether the agent that takes R106 would see the lead left in its row: it would not. `brief.py PREFIX` cut every Re-read row at 400 characters, ending in "...", and in 56 of the 67 open items the status, which says what is left, came after the cut. Whether an earlier run missed something by it was not looked into.
Now an open item is printed with its status first, up to 3,000 characters, and a finished one in one line; a cut row says so and gives the command for the rest. `brief.py R<n>` prints one item whole, and `/trace6845` step 2 says to read it before claiming.
Checked on all 76 packages: every open item's status is there in full, nothing else in the briefs changed, and they grow by 4,500 characters in the median, 16,300 at most (`cdp4`). A `|` in the text of R101's status split it in two for every tool that reads the table; it reads "or" now.
Changed at the owner's word by the session of the entries above (Claude Opus 5.6). No trace file changed.
