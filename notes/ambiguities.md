# Ambiguity register

Each entry: where, what is unclear, the candidate readings, the working assumption (if
any) and what would settle it. Status is open, assumed or resolved.

Every open or assumed entry ends with one line **Settle by: LABEL.**, followed by a sentence saying why (added
2026-12-20; the dashboard counts the labels):

- **trace**: more tracing, or a re-read of the photographs we have, can settle it. Every such entry names a
  Re-read item or an open Queue row that covers it, so that `/trace6845` reaches it.
- **simulate**: the readings make the chip behave differently in a way a program can observe. Simulate each
  reading and compare with the real chip: a test program on a real BBC Micro is the best reference, the
  datasheet, the CPC document and beebjit otherwise.
- **harmless**: the readings give the same behaviour; nothing needs deciding for the simulation.
- **new evidence**: only better photographs, another die or a physical measurement can settle it. These need
  people's time and some planning.

**When a label turns out wrong** (rules agreed with the user, 2026-12-20). Whoever finds it changes the label line
and adds a dated line under it saying why, with a journal line; a tracer proposes the change in their handoff
instead, since the register is the coordinator's file. For an entry labelled **simulate** that a BBC Micro
program cannot test (the BBC ties RESET, pin 2, high, for example):

1. Simulate each reading and compare what the chip's pins do.
2. No difference at any pin, in any operation: relabel it **harmless**.
3. A difference, but only under conditions a BBC Micro cannot produce: relabel it **new evidence**, and name what
   would test it (a bench rig, a machine that wires the pin).
4. Neither reading matches the real chip: the error lies elsewhere. Add the region to the Re-read list in
   `notes/work-packages.md` (the rule in `PLAN.md`, M5) and keep the entry open until the re-read is done.

**Closing an entry** (user, 2026-12-23): a tracer's handoff proposes it, or a read-only Fable check upholds the
coordinator's draft, or the user decides; the commit says which (`Closure-OK:`, asked for by `tools/ship.sh`).
Until the check, the entry stays open with a line `**Proposed resolved: DATE, awaiting Fable check.**`
(`notes/workflow.md`, "Closing an ambiguity").

## AMB-001  Structure of the RES/LPSTB input buffers  (resolved)

Where: 6950-8000 x 1640-2060, two identical cells.

Each cell has a small inverter (driver gate fed from a pad through the vertical metal
at x 7380, load block at 7304-7370 x 1942-1996) followed by a large two-finger
transistor (diffusion 7080-7234 x 1790-1986) and a second wide poly block at
7025-7060 x 1897-1965. Both stages sit between two wide rails (y 1834-1886 and
y 2004-2052) and much of the detail is under the upper rail.

Unclear: how the second block and the two-finger transistor connect near
7025-7110 x 1830-2000, and therefore which rail is VCC and which VSS here. One reading
has the box at 7040-7070 x 1837-1867 as a buried contact tying the output diffusion to
the poly that leaves through the contact at 7076,1684; the other has it as a metal
contact to the upper rail.

Resolved: the large two-finger transistor with its load is the same cell as the
second stage of the CLK and E buffers, flipped top to bottom (found by template
matching, confirmed by overlay). That fixes the upper rail as ground and the lower
as supply. The first stage is a small inverter whose gate wraps round a pocket of
diffusion. Each cell is a non-inverting two-stage buffer. Traced in
trace/pads_in_top.txt; left cell is LPSTB, right cell is RES.

## AMB-002  Depletion implant visibility  (open)

Loads are identified by topology (gate tied to source through a buried contact, other
end on the supply). Whether the implant outline is visible in either shot is not yet
known. Matters for transistors that are depletion-mode without being wired as loads
(for example always-on pass devices), which topology alone would miss.

To settle: compare known loads against known pull-downs at 4-5x in both shots for any
consistent outline or tint.

2026-11-15: this now matters in a concrete place. The static register cell of the
central datapath (`cdp1_reg`, notes/blocks/cdp1.md) holds its value through a long
transistor whose gate is grounded; the cell only works if that device is
depletion-mode. So there are depletion devices that are not wired as loads, and
topology alone will not find them all. Any transistor whose gate is tied to VSS or to
its own source should be listed as a probable depletion device.

2026-11-30 (`mra` run 5, with `eof` run 81): this decides two more things, in the counter bit cell (28 copies: `hc`,
`rc`, `hsw`, `sl`, `c4l`). (a) Whether the master is static outside reset: `rst_cnt` is a copy of the reset
(AMB-017), so outside reset `_mb`, the gate of the long device from `_d` back to `_m`, is an isolated node, and
whether that device then conducts depends on whether it is a depletion device. (b) The slave's hold device, `_q <->
_q_buf` with its gate on `vss` (W/L 16/82; `mra` run 5's review, re-read item R9): it holds the slave only if it is
a depletion device, as the register cell's above. Neither is visible in the photos; the simulation needs both
marked.

2026-12-10 (`mra` run 7): (a) is superseded where it turns on `_mb` being an isolated node. Node b is vss: the leg
of its poly ends in a buried contact on the east tongue of the row's vss box (`B 12775,10335:12803,10356` in
`mra_col3`, 28 copies; `notes/blocks/mra.md`, "Run 7", G5). The tie is drawn firm on the cell's standard for ties
(box and poly read at their place against a firm tie of the same cell; the overlap inside the box is seen at no tie
of the cell): review round 4 called it not proven and asked for an uncertain item, round 5 read all 28 copies
against a control and would make it firm. So the reset's transistor pulls `_m` to vss, and the master's feedback
device (`_d` to `_m`, 19/82) and the slave's hold device (`_q` to `_q_buf`, 16/82) are one build with the gate on
vss. Whether they conduct (depletion) is the one question for both; the simulation needs both marked.

Updated 2026-12-19 (from `larr` runs 3 and 8): two more hold devices of this kind in each of the fourteen rows of the left array,
gate on `vss`: in the reload latch (`larr_rl`, 17/84, `larr_ld_s#` back to `eof_nbox_s#`) and on line Y (`larr_yhold`, 20/87,
`eof_wstrap_s#` back to `larr_y_s#`). The same question: each holds its node only if it is a depletion device.

**Settle by: new evidence.** Whether the hold devices with their gate on `vss` are depletion-mode. The photos do not show the implant, and at the chip's own clock rate a program cannot tell a static node from a dynamic one; it would take a chip run with its clock slowed or stopped, or a stained cross-section. The simulation must choose meanwhile (depletion is the reading that makes the cells static).

## AMB-003  Data pad cell  (resolved 2026-11-17)

Where: D0 master, 17780-18760 x 7150-7560 (and the same place in D1-D7).

The output fingers and their two gate nets are understood. The logic that makes
those gate nets from the two lines that arrive from the bus interface is not. The
clean shot of chip 1 settled which shapes under the VCC band are poly, and showed
that the cell contains more than two inverters: at least one transistor gated by the
second line sits in series with the pull-up gate net, the first line is tied to a
diffusion row deep in the cell, and two large closed shapes under the band are of
unknown kind. Everything established, with coordinates, is in
notes/blocks/pads.md.

To settle: trace the bus-interface logic that drives the two lines (M2), so that
their meaning and polarity are known; then finish the cell from 4x views of the
clean shot, starting with the buried contact at 17835-17858 x 7440-7460 and the left
end of row H's metal. A tri-state pair needs both output gates low when disabled,
which is a strong check on any reading.

Resolved 2026-11-17 by `dpad` (dp111, `notes/blocks/dpad.md`): the output cell is traced and
placed on D0-D7. `d#_pu` = NOR(`d_hiz`, `d#_out_n`) and `d#_pd` = NOR(`d_hiz`, `d#_pu`) drive 3
pull-up and 5 pull-down fingers; `d_hiz` (the "P_x" above) high floats the pin, `d#_out_n` (the
"P_y") low drives it high. Both outputs low when disabled, as the check above requires. The
readings of `notes/blocks/pads.md`'s data pad section that this entry rested on were wrong:
rows G and K are the pull-up gate node, not VCC; H and J are VSS; I is the pull-down node; the
"green shapes" are field islands; the boxes at 18597-18632 x 7250-7298, 17835-17858 x
7440-7460 and strip 4's end are not buried contacts; "gate 7170" is a field strip. The thin
metal that carries D0's "P_y" is one line down the whole data bus column, D0's alone
(`dbus`, run 3): `d0_out_n` = NOT `rd_b0`.

## AMB-004  L-shaped poly on the input inverters  (changed 2026-11-17: wrong in the data bus column)

Where: 14626-14689 x 18286-18375 on the R/W group, and the same place in the RS and
CS groups (+628, +1256).

The input gate poly of the first inverter of each group continues past its diffusion
into an L that runs up beside the load and ends. It crosses no diffusion that I can
see, so it does nothing electrically as traced. It abuts the gate with no gap, so it
is drawn as part of the input net.

To settle: nothing needed unless a diffusion turns up under it. Worth a second look
if the input stage ever fails to simulate as a plain inverter.

Changed 2026-11-17 by `dbus` (Tom Seddon, `notes/blocks/dbus.md`, "The L arm"): in the data bus
column the L arm of every first input inverter is a **second pull-down** (gate the pin, between
VSS and the stage's output, W about 22-26), traced in all eight chains: under the metal that
crosses it the arm lies on a diffusion (channel colour in the clean shot, tan on both sides,
one outline with the VSS land in the chip-2 shots). The logic is unchanged. For the bottom-row
input inverters the assumption "crosses no diffusion" is now doubtful and untested: re-read
item R25.

**Settle by: harmless.** In the bottom-row input inverters the L arm is either nothing or a second pull-down in parallel on the same gate: the logic is the same. Whether it crosses a diffusion is still re-read item R25.

## AMB-005  Input protection cells: gate of the clamp, and the comb  (resolved 2026-12-17, `padring` run 2: a grounded-gate clamp)

Where: master 14667-15131 x 18943-19219 (R/W); also CLK, E, RS, CS cells.

The clamp is a 424/40 transistor from the input node to the rail at y 18950-18998.
Its gate poly forms a ring round the node and no contact or buried contact to it is
visible, so what it is tied to is unknown (ground is usual for such a clamp). The
rail itself is taken to be VSS but has not been followed to the ring. Under the VCC
band, below the node, there is a comb of ten small U-shaped features whose layer and
purpose are not worked out.

None of this affects logic: with any normal tie the clamp is off in operation.

Update, from 4x composite views of the comb and the right-hand end: the pad's strip
is poly and joins the frame at 15015-15035 x 19215-19262; the frame's right arm
feeds a thin spine at y 19128-19140, and the ten U shapes hang from that spine over
the lower edge of the node diffusion. Working assumption: the U shapes are buried
contacts, so pad poly, frame, gate band and node are one net, and the band over
y 19029-19070 is a thick-oxide clamp to the rail (gate on its own drain). This is
the textbook arrangement and it gives the pad net a junction to the substrate, which
a poly-only path would lack. Still to do: follow the rail to a supply.

Checked against the clean shot of chip 1: the frame is a poly plate
(14670-15130 x 19125-19215) with ten finger-shaped slots; ten fingers of the node
diffusion reach down into the slots. The band above the node is poly with no metal
over it. Nothing contradicts the working assumption; the trace still draws the comb
as a single strip.

Added 2026-11-17 by `dpad`: the data pads' protection is a thin-oxide grounded-gate clamp: the
poly frame is tied to VSS by an outer strip and a rail contact, and the pad reaches the
protected node through a diffused series strip.

**Resolved 2026-12-17** (`padring` run 2, Matt Godbolt, merged b8d9ebb7, review rounds 2 and 3). Each cell is one grounded-gate
transistor from the pin's node to the VSS rail (`kind=clamp`, off in normal operation). The frame is one poly plate, the gate,
tied to the rail by a poly line that runs round the cell, 150 px from it, to a contact under the rail; the rail is followed to
`dpad`'s VSS rail. The pad arrives in a diffused series strip that is one diffusion with the node, not in poly; the comb is the
node's diffusion between the plate's fingers, with no buried contact. The working assumption above (pad poly, frame, gate and
node one net) was wrong; `trace/inprot.txt` is corrected (93244532) and no gate equation changed. The LPSTB and RES cells are the
same build (`padring` run 1), and D7's, the last of the data pins', is drawn (`busc` run 3). Evidence:
`notes/blocks/padring.md`, "The bottom cells".

## AMB-006  Island devices in the clock block wiring  (resolved 2026-12-22, `clock` run 2: gate and stub are not tied)

Where: B1 12385-12447 x 18885-18975, B2 12563-12627 (same y), B3 12738-12802 (same y),
T1 12380-12456 x 19132-19202, T2 12380-12456 x 19302-19372, BI 12432-12497 x 19636-19726.

Each is a diffusion strip from VCC that passes under a poly gate and ends in a short
stub with one metal contact. A small metal pad, connected to nothing else, covers the
stub contact and the gate. The gate poly is on a signal net: B1 on `ck_n2`, B2 on
buffered CLK (`clk_b`), B3 on the CLK pin node (`clk_p`), T1 and T2 on line B, BI on
`ck_n1`. W/L is about 55/27 for T1/T2 and 52/22 for B1-B3.

Unclear:
1. How gate and stub are tied. An isolated pad is only useful if it joins them, but
   no separate poly contact is resolved; a buried contact at the poly edge would do
   the same job and then the pad would be redundant. Drawn as a buried contact,
   flagged.
2. What they are for. Gate tied to the stub with the far side on VCC is a pull-up if
   the device is depletion-mode, or a clamp to VCC + Vt if it is enhancement-mode.
   The implant is not visible (AMB-002). A pull-up on the CLK pin node would break
   the datasheet's input leakage figure, which argues for a clamp at least for B3.
   `ck_n1` and `ck_n2` so far have no other pull-up, which argues for pull-ups there.
3. Whether T2's gate line really joins line B's poly at 12288,19262. The strip is
   clearly poly from y 19285 down; its top end is not resolved. The alternative is a
   dead end, which makes no sense.

Effect on logic: none for `clk_p` and `clk_b` (both are driven anyway). For `ck_n1`,
`ck_n2` and line B it decides whether the nets have a static pull-up.

Update: `ck_n1` is the output of gate 2 and `ck_n2` the output of gate 4 in the gate
row, so every island sits on a net that already has an inverter's depletion load,
except B3, which sits on the CLK pin node (the pin, after its series resistor: see
AMB-005). A pull-up is therefore needed nowhere and is ruled out on the pin by the
leakage figure. Working assumption: all six are enhancement devices used as clamps
to VCC + Vt, on the nets that drive the bootstrapped driver logic. Marked
kind=clamp, which leaves them out of logic recovery.

Checked against the clean shot of chip 1: no buried contact at any of the six. Each
is a plain gate over the strip, with the stub's metal contact showing as a speck and
nothing visible on the gate. So if gate and stub are tied, it is by the metal pad
contacting both, and a contact onto poly leaves no speck to see. The tie is still
unproven. The nets involved are now known to be the clock phases, their delayed
copies and CLK, where overshoot above VCC from the wide drivers is plausible, which
suits a clamp.

**Resolved 2026-12-22** (`clock` run 2, Tom Seddon, merged 015f5d33; review round 2; `notes/blocks/clock.md`, "Run 2").
1. **Gate and stub are not tied.** The pad's one contact lies wholly on the stub: over each of the six gates both chip-1 stripped
   shots show solid poly, with a hole at every certain contact on poly of the region, and both metal shots have one ring only, on
   the stub. There is no buried contact either. The `?B` items and the `kind=clamp` marks are gone; the stubs are the nets `ck_isl_*`.
2. So each is a transistor from VCC to a node that is only a stub and a small pad: neither a pull-up nor a clamp. What they are for
   is not known (believed, no more: source followers to probe pads). No equation rests on them.
3. **T2's gate is `ck_a`**, not `ck_b`: its column joins line A's bar under V3; between it and line B's bar is field.
The nets of the gates, as they are now: T1 `ck_b`, T2 `ck_a`, B1 `ck_g4`, BI `ck_g2`, B2 `clk_b`, B3 `clk` (the lists above are out of date).

## AMB-007  Clock driver logic  (resolved 2026-12-22, `clock` run 3: a field island; whether the narrow channel is depletion is AMB-002's question)

Where: 10900-12000 x 19140-19890.

Resolved 2026-11-14 from the clean shot of chip 1: the block is the two-phase
non-overlapping clock generator (notes/blocks/clock.md). Its logic is traced and
extracts as two cross-coupled NORs.

Still open, neither affecting the logic:
1. A box at 10938-11003 x 19632-19668 on the left pull-up's gate, where the poly
   widens from x 10966-10992 to x 10950-10992 (mirror image at 11870-11936). It
   looks exactly like a buried-contact window in all five shots. A buried contact
   there would tie the gate to the diffusion on both sides, that is the VCC side and
   the output together, which cannot be. Candidate readings: (a) not a buried
   contact but some other mask feature; (b) a buried contact to the output side
   only, making the "pull-up" a large depletion load with its gate on its source
   and the whole half one ratioed NOR. Reading (b) gives the same logic. The trace
   leaves the box out and treats the gate as driven by the small NOR.
2. Whether the wide pull-ups are enhancement or depletion devices.

To settle: a delayered shot (poly removed), or measuring the phase lines' high level
on a real chip.

**Resolved 2026-12-22 as far as the photos go** (`clock` run 3, Tom Seddon, merged e05874bd; review rounds 3 and 4;
`notes/blocks/clock.md`, "Run 3"). The box on each pull-up's gate is **a field island**, neither a buried contact nor diffusion: the
poly crosses it as ordinary poly, its outline is one closed line like a diffusion edge, and both the VCC side and the output side
pass it in a column with no line across. So each pull-up is two transistors on one gate, 441/24 north of the island and 89/40 south
of it. Neither reading (a) nor (b) above ties the gate to anything. Item 2 stays unknown: no photo shows the implant (AMB-002).
If the 89/40 channel is a depletion device it holds the phase's high level at VCC; the logic is the same either way, so it
matters only to the levels in the simulation (M5).

## AMB-008: the pull-down line L3 of counter rows r4-r10 seemed to have no feed (resolved 2026-11-15)

Where: mid-right array, thin metal line L3, piece y 9440-13018.

It looked cut at both ends with no contact. At 6.5x in all four shots its lower end widens
into a foot that turns west onto the contact (12567,13005), which had been given to the
neighbouring line L2. Feed: a metal line from the west along y 13005, contact
(11765,13005), poly east, that contact. Lesson: a line that ends in a widened foot ends on
something; look at the foot at 6x before calling it free.

For the 8-bit counter L3 is `ck_a` (poly followed in the clean shot to clock.txt's bus
line), so there it is a clock phase, not a clear. What the L3 lines of the row counter
(from the west along y 13005) and of the 4-bit counter (north) carry is open until their
sources are traced.

## AMB-009: the top of the column at (3045,4515) in the step logic cluster: buried contact or VSS? (2026-11-16)  (resolved 2026-11-18: VSS, the other reading)

**Where.** `trace/tla.txt`, the column x 3028-3063 above gate E0. A poly band (gate
`clk_tl`, y 4535-4558) crosses the column between the node `rcs_cond` and the column's
top end (y 4512-4532). Directly above that end sits the poly pad (3024-3066, 4455-4522) at
the bottom of the metal `rcs_cond_inv`.

**Reading adopted (drawn `?B`).** The pad overlaps the column top and is tied to it by a
buried contact: the band is a pass transistor, and `rcs_cond_inv` is a dynamic latch that
takes `rcs_cond` while `clk_tl` is high. Evidence: the pad's lower edge is a much
heavier dark band than its other edges (clean shot, 5.8x); the pad has no other poly
leaving it, so without the tie the metal would end on nothing; and the circuit makes
sense.

**Other reading.** The column top joins the VSS box under the rail to its west (the class
map shows diffusion on both sides of the rail's edge at y 4515-4530, with two dark lines at
x 2998 and x 3018 between them that could be the rail's etch boundary rather than edges),
and a 5 px strip between pad and column measures as field (green; it lies in the margin
of the metal's end, so it may be an artefact). Then the band would be a second pull-down:
`rcs_cond` = NOR(`clk_tl`, `rcs_cond_n`), and the unit above,
NOT(`rcs_cond` AND `clk_tl` OR `rcs_x1`), would reduce to NOT `rcs_x1`: a gate
with a term that can never be true. That is why this reading was not adopted.

**To settle it.** Simulation will not distinguish them easily; find where `rcs_cond_inv`'s
other end goes (poly west along y 4010-4030 from the pad at (3040,4028)): a latch node must
end on a gate.

**Correction 2026-11-18 (`tl2`, Tom Seddon).** The pass transistor's gate is not `clk_tl`: the gate row
y 4535-4558 ends at x 3122, and the gate is `tl3_w3982` (`trace/tla.txt` fixed, 1915f94, fa2a849).
So "`rcs_cond_inv` takes `rcs_cond` while `clk_tl` is high" above is not supported; it is
sampled while `tl3_w3982` is high. The ambiguity itself (the `?B` at the column's top) is
untouched. `rcs_n4200` keeps its `clk_tl` gate (contact (3150,4160)).

**Resolved 2026-11-18, the other way (`tl2` run 4, Tom Seddon; `notes/blocks/tl2.md`, "The top of
`tla`'s column").** The column's top is a diffusion band y 4514-4530 that runs west to R3 and the VSS
contact (2990,4513); a strip x 3009-3019 of the VSS box lies in the open east of R3 and runs into it
without an edge. Between the pad's lower outline (y 4496-4504) and the band (y 4512-4516) the strip
y 4505-4511 reads field (red equal to green) in both metal shots and the chip-2 stripped shot; an
independent review confirmed the field strip and the band. Two of the three reasons for the tie no
longer hold: the pad has other polys (its west arm gates `rcs_bd3330`'s unit; the metal's north end
is on an inverter's load), and the "degenerate unit" argument assumed the gate was `clk_tl`. So the
band of `tl3_w3982` is a second pull-down: **`rcs_cond` = NOR(`rcs_cond_n`, `tl3_w3982`)** (FIRM),
and `rcs_cond_inv` is not a latch node: it is driven by an inverter of `rcs_cond` (AMB-031).
`trace/tla.txt` fixed (d64bc8c: the `?B` removed, the pad's poly ended at y 4504, the column begun
at y 4514).

## AMB-010: is the strip S1 of the row address selector tied to the metal that crosses it at (7207,4955)? (2026-11-16)  (resolved 2026-12-23, `ras` run 2: no contact)

`notes/blocks/ras.md`. The metal of `ras_o0_alt2` comes down x 7207 over the left end of
the poly strip S1 (gate `ras_o0_sel2`, y 4945-4970) and ends 45 px further on the contact
(7205,5000) of the diffusion below the strip.

- For a contact: a dark pit at (7207,4955) in the chip-2 stripped shot, and the strip's
  left end is wide enough for one.
- Against: no ring in either metal shot (the contact 45 px below has a plain one); the
  bright spots on the metal there are the stretches between the edge lines of the strip
  and of the diffusion finger above it.

**Adopted: no contact** (assumption). Then S1 is a third pass transistor into `ras_o0`,
gated by a poly that arrives from the north along x 7427. With a contact, gate and source
of S1 would be one net and the device a diode from `ras_o0_alt2` to `ras_o0`. Settle by
tracing `ras_o0_sel2` north and `ras_o0_alt2` north-west: if they turn out to be one net
anyway, the question is moot.

**Resolved 2026-12-23** (`ras` run 2, Tom Seddon, merged a55e2176; review round 1; R83): **no contact**, the adopted reading stands. Both
chip-1 stripped shots show solid poly at (7198-7222, 4950-4964) (clean 224-245/160-175/113-125; fringed 208-228/144-178/57-108), where the
contact of a thin metal on poly 220 px east, (7425,5090), has a green hole in each, as have all 33 contacts on poly of the file. The "dark
pit" is a dark red speck of about 6 x 10 px in chip 2's stripped shot, darker and redder than that contact's hole there; the metal keeps
its width over the strip and has no ring. The reviewer looked at the place in five shots and found none (`notes/blocks/ras.md`, "Run 2",
piece 5).

## AMB-011: the units east of the row address selector are taken to be inverters (2026-11-16)  (resolved 2026-12-22, `rax` run 2: they are)

`notes/blocks/rax.md`, "Assumptions". Drawn: one pull-down per unit, gate = selector
output, from VSS to the node that leaves on the unit's second pad (`rax_o#`). Not
traced: the load. Four readings carry the conclusion `rax_o#` = NOT `ras_o#`: one
diffusion under two metals with an unreadable gap between; no contact where the thin
metal x 7902 crosses the output's box; a buried contact at the pad poly's end; a load
somewhere east. **Adopted** because the result is the complement that the central
datapath's comparator needs, found independently. Settle by tracing the unit's east
half and the thin metal's two end pads.

**Resolved 2026-12-22** (`rax` run 2, Tom Seddon, merged a4a18a01; review round 1). All four readings hold: the pull-down's diffusion is
one piece from x 7888 across the gap and under the rail to x 8016, and reaches the load in `tc2_rxl`; the thin metal x 7902 has no
contact on the box; the buried contact at the pad's poly is firm. `rax_o#` = NOT `ras_o#`, no uncertain item.

## AMB-012: the units that make R9's compare value are taken to be inverters under a VSS rail (2026-11-16)  (resolved 2026-11-17; the ties 2026-12-23, `r9c` run 2)

`notes/blocks/r9c.md`, "Assumptions". Drawn: one pull-down per unit from the output to
the rail x 17440-17495, gate = an RA pad driver's input line. Not established: that the
rail is VSS (not followed to a labelled rail) and that the unit has a load. If the rail
were VCC the device would be a pull-up and `ra#_cmp` would follow `ra#_drv_in` instead of
inverting it. **Adopted: VSS and a load**, by the layout rule (gates under the ground
rail, load towards the other rail). Settle by tracing a unit's east half and following
either rail to a labelled one.

Resolved 2026-11-17 for the load and the rails by `dbus` (Tom Seddon, run 4, `notes/blocks/dbus.md`,
"The loads of R9's compare units"): each unit has a load to the rail x 17616-17667, which is
metal-continuous with `pads_out`'s `vcc`, with its gate tied to the output side (cell `dbus_r9l`).
So the units are inverters and the rail the pull-downs sit under is ground: `ra#_cmp` = NOT
`ra#_drv_in`. Left: `r9c`'s own `?B` at each unit's west end (the tie from the output band to the
poly that carries the output away): unit 1's (17380-17410 x 5440-5470) looks like a buried contact
at 5x in three shots, not measured; the other four not looked at.

**Resolved in full 2026-12-23** (`r9c` run 2, Tom Seddon, merged 5d04d7ac; review round 1 at 49f8a80f, no finding that changes a connection;
R96): all five ties are read and drawn firm (`notes/blocks/r9c.md`, "Run 2", piece OB), and `ra0_cmp`-`ra4_cmp` are firm. Two things the
photos do not show: the poly's body inside the 13 px west band of bits 1-4's boxes, and what the 6 px neutral strip between each box's
core line and its arm is in chip 2's stripped shot (taken for the box's floor).

## AMB-013: does R9's match line end on the step logic's input `ra_eq_r9`? (2026-11-16)  (resolved 2026-11-17)

`notes/blocks/r9m.md`. R9's match (`ra_eq_r9`) was followed 9,000 px from the comparator
to the middle cluster of the row counter's step logic. Its last metal comes down x 4192
from y 2598 and ends at y 3385 with a 25 px stub west (y 3368-3385, to x 4168). Twelve
pixels further west is the metal x 4148 that ends on the contact (4148,3335) of
`ra_eq_r9` (`trace/tla.txt`), and that metal is itself the end of **another** line of
the same four-line bundle (the one that is at y 2598 at x 4760).

- Reading A: the stub joins the metal x 4148 (the 12 px dark line between them is the
  edge of the poly pad underneath printing through). Then two lines of the bundle are one
  net, `ra_eq_r9`, which makes sense only if their two drivers are meant to be tied
  (a wired AND of two gate outputs), and `rcs_in1` = that AND, gated by `rcs_mv`.
- Reading B: the stub ends on a contact of its own that neither metal shot shows, and
  R9's match goes somewhere not found.

Both metal shots at 5x (`cache/scratch/rax/eq9.png`) and a profile (`--half 1`: metal at
x 4149-4157 and 4169-4196 on y 3376) do not decide it. **Not adopted either way; nothing
drawn.** Settle by tracing the other line (poly y 2595 at x 5400) to its driver: if that
is a second comparator's match, reading A is the design.

Resolved 2026-11-17 (contributor packages `r9m`, `bust`, merged; `notes/blocks/r9m.md`,
"CORRECTION"): neither A nor B. Track P (`trace/tla.txt`, x 4148) is two pieces, broken
at y 3341-3371 (a 30 px run with no metal in either metal shot; measured with the
follower's metal test against known poly crossings). The two poly hops under the metals
x 5078-5127 each step down one track, which an independent review found at 4-5x and the
coordinator saw in the chip-2 stripped shot. With both corrections, **R9's match
(`ra_eq_r9`) reaches the contact (4148,3335): `ra_eq_r9` is R9's match**, by firm
geometry, and `rcs_mu` = NOT R9's match. The stub and the lower piece of track P carry
another line of the bundle (`tc2_o5175`). The earlier statement that `amr` c3's outer output
drives `ra_eq_r9` is withdrawn.

**What follows from it, changed 2026-11-18 (`tl3` runs 8-9, Tom Seddon).** The join stands
(`rcs_mu` = NOT R9's match); what `rcs_mu` gates does not. The transistor under gate `rcs_mu` is a
pull-down of `rcs_mn3852`, not of `rcs_in1`: `trace/tla.txt`'s column `D 4052,3955:4090,4135` ran
through 70 px of field (split, e22fb03), and a diffusion branch of `rcs_mn3852`'s node runs under the
VSS rail onto that drain. So `rcs_in1` = NOT `rcs_mv` (was NOR(`rcs_mu`, `rcs_mv`)) and
`rcs_mn3852` = NOR(`tl3_e3712`, `rcs_in1`, `rcs_mu`). "The row counter steps when the scan line
equals R9, unless `rcs_mv`" is withdrawn. R9's match reaches the step request instead by
`tl3_e3550` = NOR(`rcs_mu`, `tc2_o5175`) and `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), marked on
AMB-032. `rcs_in1` = NOT `rcs_mv` rests on `tl3`'s split of `tla`'s column and on `tla`'s `?D` VSS
land below gate `rcs_mv`, which `tl3`'s reviewer doubts (re-read item R40).

Updated 2026-11-30 (`eof` run 82): the six uncertain stretches of the thin metal x 3948-3962 are drawn firm
(AMB-032, resolved as read for that metal), so `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`) is firm by `tools/unsure.py
--equations` and R9's match in the row counter's step request no longer rests on AMB-032.

## AMB-014: the gate group that makes `fld_a_in` and `fld_y_b` (2026-11-16)  (resolved 2026-12-22, `fld` run 2: `rst_c` is a third term)

`notes/blocks/fld.md`, last traced section. Three pull-downs under the rail x 6505-6560 are
drawn from a class map and 3.6-4.6x views in both stripped shots. Not established: that
the rail is VSS; the loads; the two buried contacts (`?B`) that put the two output lines
on their nodes; that the node above the series pair is separate from the rail contact
at y 3905; that the dark spot (6548,4188) is not a contact (if it were, `fld_y_b`'s node
would sit on the rail). **Adopted** as drawn: `fld_a_in` = NAND(`rst_ck`, `tcw_b`),
`fld_y_b` = NOT `tcw_c`. Settle when the region west of the island is traced as a block.

Added 2026-11-16: a poly from the lower pad (6232,3870) of the bus metal `rst_c` runs
east along y 3912 and reaches the rail at y 3910-3934, between the rail contact
(6535,3905) and the node of `fld_a_in` (which starts at y 3956 below a strip of field at
y 3948-3956; the clean shot is dull tan at y 3935-3947). If diffusion is continuous
under that poly, `fld_a_in` has a third pull-down gated by `rst_c`
(`fld_a_in` = NOT(`rst_c` OR (`rst_ck` AND `tcw_b`))); if the poly only passes over
field there, it goes on to the east side. Not decided; the trace stops the poly at the
rail's west edge.

Checked by colour the same day (clean shot, rows under the rail x 6514-6546, with the
known poly-over-field crossing of `tcw_b` at y 3641-3650 for comparison: salmon, about
(217,165,115)): at y 3911-3932 there is **no salmon row**; the middle of the rail is
tan-green there (the contact box reaches down to about y 3925). Across the rail at
y 3920 the bright salmon of the poly is at x 6480-6489 only, then dark, then the box. So
the poly **does not cross the rail and gates nothing under it**: the third pull-down is
out. It ends at the rail's west edge, 30 px above the end of `fld_a_in`'s poly. What it
ends on is open: if on the same node as `fld_a_in`'s poly, the bus net `rst_c` *is*
`fld_a_in` (and `tcw_o3550` its inverse). Not drawn; next thing to read there, at 5x in
the chip-2 stripped shot.

Updated 2026-11-17 by `tcw` (run 2): the loads of `fld_a_in` and `fld_y_b` are traced
(`trace/tcw.txt`, on the east rail, as the assumed supply assignment requires), and
`fld_a_in` has a third pull-down, gate `tcw_o3820` (a latch with `tcw_o3820`). Still open:
whether `rst_c`'s poly (ending at the rail's west edge at y 3912) is on `fld_a_in`'s node.

Updated 2026-11-18 by `tc2` (dp111): `fld`'s VCC rail is joined by drawn metal to `tcw`'s, and its VSS
rail to `tc1`'s east ground rail. The supply identity of both is still by the layout rule.

Updated 2026-11-27 by `tc1` (run 12, Matt Godbolt): `tcw`'s rail x 6507-6557 and `tc1`'s ground rail are one metal
by drawing (the branch y 2606-2670 turns south into it). Whatever supports `tc1`'s rail as VSS supports this one.

**Resolved 2026-12-22** (`fld` run 2, Tom Seddon, merged 74f90c55; review rounds 1 and 2; `notes/blocks/fld.md`, "Run 2"). `rst_c`'s row
y 3912 **is** the gate of a pull-down of `fld_a_in`, not under the rail but west of it: a diffusion strip under `tcw_b`'s thin metal
(x 6464-6476, y 3882-3972), VSS at its north end, `fld_a_in`'s tie box at its south end; t (6475,3912). So
`fld_a_in` = NOT((`rst_ck` AND `tcw_b`) OR `tcw_o3820` OR `rst_c`), firm since `tcw` run 7. The rail is VSS; the loads are `tcw`'s; both ties
are firm; the dark spot (6548,4188) is over field. The checks above that ruled the third pull-down out looked under the rail only (trap 47, R94).

## AMB-015: three joins on the east side of the gate column's middle stretch (2026-11-16)  (resolved 2026-12-22, `tcw` runs 5-6: all three hold)

`notes/blocks/tcw.md`, "Stretch B, east side". All three are in the trace as `?` items:

1. **The two output nodes at y 3326 and y 3437 are one** (`tcw_o3326`):
   a 24 px strip x 6588-6612 between their arms. Evidence: an outlined band
   there in both metal shots; in the chip-2 stripped shot it is plain tan (that shot's
   diffusion colour) while the two gate-poly ends beside it are orange; in the chip-1
   fringed shot khaki. Against: the clean shot's class map gives the neighbouring strip
   (x 6582-6598) as field with a line of poly on its west side, which would instead join
   the two gates' east ends (and with them two bus metals); the two readings differ by
   one strip's width, at the resolution limit.
2. **The inverter at y 3519 has a load** whose gate (block (6625-6680, 3540-3570)) is tied
   to the output at its west end. The block and the arm under it are plain; the tie is
   placed by analogy with the gate above.
3. **Its output leaves on the bus metal x 6362, y 3441-3570**: the node's west end meets the end
   of the poly from the pad (6385,3567). Both ends are seen (class map); the buried
   contact is not.

**Adopted as drawn.** With them: `tcw_o3550` = NOT `rst_c`, and it is the middle gate
of the first stack. Settle 1 with a profile across the strip in the chip-2 shots at
several y, and by finding the load of `tcw_o3326` (one load or two decides it).

Profile done the same day (sum of red minus green over the two chip-2 shots, 4 px
steps, x 6556-6626, at y 3345, 3365, 3380, 3395, 3415, 3440): the strip x 6594-6602 reads
as diffusion at every height; the space between the two gates' east ends (x 6572-6576,
y 3365-3395) reads as **field**, so the gates are not joined to each other (the
alternative reading is out). Still open: at y 3440 a dark line (x 6580-6588) lies between
the lower arm and the strip, and a dark line cannot show whether two regions meet. So
item 1 stands as "a diffusion strip runs between the two arms; that it joins them is
assumed".

Note 2026-11-17 from `tcw` (run 2): the tie of `tcw_o3550`'s load is probably a tab up to a box
at (6585-6650, 3495-3520) rather than the `?B` at the block's west end; the same net either way.

Updated 2026-11-18 by `tcw` (run 3): the first item (the strip joining the output arms at y 3326 and
y 3437) is supported again (`px.py row 3340`, `row 3390`: red minus green 19-33 at x 6596-6604
between dark edges) and stays `?`; the gate's equation `tcw_o3240` now rests on it. "The top node,
whose connection is not found" is settled: it is the output `tcw_o3240`.

**Resolved 2026-12-22** (`tcw` runs 5 and 6, Tom Seddon, merged 2c02986e, 5b56a075; review rounds 5 and 6). (1) The strip x 6588-6610,
y 3316-3447 is diffusion and joins the two arms. (2) The tie of `tcw_o3550`'s load is a buried contact (6615-6652, 3497-3526) north of the
plate, not at its west end: the same net. (3) The output's buried contact (6448-6486, 3548-3580) is firm, and so is the bus metal
x 6362, y 3441-3570. `tcw_o3240` leaves on the bus metal x 6276 to `tc1`; its equation is firm.

## AMB-016: two buried contacts in the gate column's top stretch (2026-11-16)  (resolved 2026-12-22, `tcw` run 4: both firm)

`notes/blocks/tcw.md`, "Stretch A". (1) Pair 1's output arm to the poly of the pad
(6355,2830): makes the output the bus net `tcw_m6362a`. (2) Pair 2's output arm to the
C-shaped poly: makes `tcw_o2993` the first gate of pair 3. In both the class map shows
an arm of open diffusion reaching west from the node to where a poly ends; the contact
itself is not resolved (`?B`). **Adopted.** `tools/unsure.py` lists the first (two
labels); the second has one label and is not seen by it.

**Resolved 2026-12-22** (`tcw` run 4, Tom Seddon, merged 5daa6bf8; review rounds 3 and 4; R84). Both are buried contacts, with the same
profile as the firm box of the column's last inverter; pairs 1 and 2 are a cross-coupled latch, `tcw_m6362a` / `tcw_o2993`.

## AMB-017: what drives `rst_cnt`, the counters' `_m`/`_mb` transfer gate line (2026-11-17)  (resolved 2026-11-30, `eof` run 81: the reset, buffered)

`notes/blocks/ral.md`, "Where `rst_cnt` is driven". The net as drawn: `wl`'s band H4 (poly
y 7200-7225, x 11043-12910), the counters' line x 12902 (y 7200-16943), the metal from
`wl`'s contact (11392,7210) north to the cross-under, the metal y 4287, and the line
y 4354 through the five `ral` cells, where it gates one pull-down per cell. Every end was
looked at and every stretch scanned for contacts (G minus R in the clean shot, then 3.4-4x
views): no gate output drives it, and nothing ties it to a supply.

- Reading A: a contact the colour test misses, under wide metal (for instance where the
  north branch passes under the supply metal x 11280-11600).
- Reading B: it is driven inside the `ral` cells' untraced part (inverter 1's region).

No assumption adopted. Settle by tracing `ral`'s inverter 1 (B), then by single shots at
5x under the supply metal (A).

Updated 2026-11-17 by `ral` (dp111): **reading B is struck**: inverter 1 is traced and nothing in
the cell drives `rst_cnt` (`ral_n1` = NOR(`ral_a`, `rst_cnt`): `rst_cnt` is a force input).
A line that forces every RA output high cannot pulse each character, so either it is low in
normal use, or band H4 and the line x 12902 are not the counters' per-character transfer line
that `wl` and `mra` took them for. The routes from the cells to H4 were re-read and are right,
so the question is H4 and x 12902 themselves.

Updated 2026-11-24 by `busl` run 19: **the source is half found**. H4's west end (11040,7211) is an
L corner onto a poly column x 11050 north to channel 2's row y 6845, which runs west through the
central datapath (round the pad (7987,6845)) to `cdp2`'s pad (7335,6845) and on by `busl`'s metal
(piece `hb`) to the end pad (6146,6847); its poly row goes on west into `lc1`'s band (to a pad
(5668,6846) and a thin metal along y 6849 to about x 5339; not followed). No driver drawn yet: the
lead is that row (the master list's `lc1` row).

**Resolved 2026-11-30 (`eof` run 81, piece `gab`; wiring only; review round 96, a full review: no findings).** The
driver is gate 9 of the left-centre gate column (`lc2`'s piece I; pull-down 131/21, load 68/40). West of `busl`'s
end pad (6146,6847) the poly row runs under eight metals, with no pad and no tap, to an end pad with a contact
(5668,6847); a thin metal runs west along y 6849 over three diagonal polys to a plain corner (5341,6849), and the
metal `lc1`'s notes call V5 runs south on x 5341, west along y 7565, south on x 5256, west along y 7911 and south on
x 5126 onto `lc2`'s pad (5127,8080), gate 9's output. The extraction prints `rst_cnt` = NOT `lc1_w7990`, `lc1_w7990`
= NOT `rst_c`, `rst_c` = NOT `rst_n`, `rst_n` = NOT `rst`, `rst` = NOR(`lpstb_b`, `res_b`), every one firm
(`tools/unsure.py --equations`), and the net is not among those joined only through uncertain items. So the line is
a copy of the reset in `rst`'s sense: high while the RES and LPSTB pins are both low, low otherwise. Reading A (a
contact under wide metal) and reading B are both struck: the driver lay beyond the net as it was then drawn. The
update of 2026-11-17 is decided: **the line is low in normal use, and band H4 and the line x 12902 are not a
per-character transfer line**: the pass transistor between `_m` and the cell's node b (vss: `mra` run 7, 2026-12-10)
in the nineteen bits of `hc`, `rc` and `hsw` conducts only in reset, and the RA latches' force acts only in reset.

What stays local to the block (`notes/blocks/eof.md`, Ambiguities 264-266; nothing is drawn `?`): nineteen crossings
of other nets' polys and metals read as no contact (264: a contact at `rst`'s row (5341,7388) would change what the
net carries, one at `rst_c`'s link (5341,7520) would not; both chip-1 stripped shots show solid poly there against a
hole at the control pad (5300,7520)); the name (265: the refresh's); what `_mb` does outside reset, and whether
`rst_c` in `ur` is this net too (266: `mra`'s and `ur`'s questions; AMB-002's update of this date). The reviewer
could not check `lc2`'s gate 9 itself, `busl`'s wire east of (6146,6847), and which nets the eight crossing metals
are.

2026-12-10: both questions of 266 are answered. Node b is vss (`mra` run 7; AMB-002's update of that date), so
outside reset nothing of the master hangs on this line. The 4-bit counter's line in `ur` is not this net: it is
`rst_c`, the same signal two inverters earlier (`eof` run 99); the 5-bit counter's is `sl_gab` (old name), one net with `rst_b`
(`eof` run 120).

## AMB-018: the `ral` cell: latch, and its device sizes (2026-11-17)  (resolved 2026-11-17)

`notes/blocks/ral.md`; copies in `trace/ral.txt` (RA0-RA4) and `trace/mal.txt` (MA0-MA13).
Traced: a pass transistor from the input to node a on the strobe (`ral_stb` for RA,
`ck_out` for MA), a long hold device (gate VSS) from node a to the output, a pull-down
on `rst_cnt` (RA) or `rst_ma` (MA), and inverter 2 (output = NOT `ral_n1`).
Inverter 1 (node a to `ral_n1`) is not drawn after three passes.

- Working belief (not extracted): `ral_n1` = NOT node a, so the cell is a static latch,
  transparent while the strobe is high; every MA output latched while CLK is low.
- Possibly `ral_n1` = NOR(node a, `rst_cnt`), making `rst_cnt` a force on the latch.

Device sizes: re-read item R14. Settle inverter 1 with single shots at 5-6x of
x 14195-14300, y 4280-4460 in copies s1 and m4.

Resolved 2026-11-17 by `ral` (dp111): inverter 1 traced, `ral_n1` = NOR(`ral_a`, `rst_cnt`) (MA
copies: NOR(`ral_a_m#`, `rst_ma`)), so out = node a OR force line: a static latch,
transparent while the strobe is high, forced high (and set, through the hold device) by the
force line. FIRM for all 19 copies. Sizes corrected in the cell: inverter 2's pull-down 199/22
(the whole Z poly is gate), its load 60/37, the pass transistor 68/25, Tf 94/20 (R14 done).

## AMB-019: the data bit lines 0-4 through `cdp1`'s rows D/E, y 5542-5596 (2026-11-17)  (resolved 2026-12-23 as reading 1, with a limit, `cdp1` run 3: one metal, no contact)

`notes/blocks/rde.md`, "The five lines through rows D and E". On each of the five bit lines
(x 8856 + 390 k, k = 0..4) the bright metal fades out at y 5540-5547 and comes back at
y 5593-5600; about 12 px across a thin dark bar (y 5557-5567) cannot be seen in any shot.

- Reading 1 (adopted, drawn `?M`): the line narrows to about 10 px to clear the next
  track's contact pad, and is continuous. Then R11 is written from bits 0-4 and R10 from
  bits 0-6, as the datasheet says.
- Reading 2: a long contact from the line to the diffusion column below it (row E's tap).
  Same net.
- Reading 3: two pieces, each contacting the column either side of the bar, with the bar
  a gate: a transistor in series with each bit line. The joins would be wrong.

The contributor's review leaned to continuous (about 80 %); the coordinator's look at 4x
in two shots agrees that it cannot be seen. Settle by tracing row E's cell. The `cdp2`
bus names are aliases, not renamed.

Updated 2026-12-20 (the coordinator, from `tools/unsure.py`): the five `?M` stretches stand and have not been re-read, but no join of named nets rests on them any more (`tools/unsure.py --names '^db_b[0-4]$'`: none joined only through uncertain items): the data bus reaches R10's and R11's cells from the south (`cdp2`, `cdp3`, 2026-12-17). What reading 3 would still change is the five lines' stretch north of the bar.

**The line of 2026-12-20 was wrong**: `trace/cdp1.txt` had drawn the five lines a second time, as plain metal (y 5140-5720), since
2026-12-17, over `rde`'s `?M`, and that is why the tools saw nothing. Without those pieces `db_b0`-`db_b4` are in two parts each: the data
bus, and every bit line of `cdp2`, `cdp3` and `cdp4`. As drawn, R10-R15 are written in bits 0-4 through this stretch and nothing else.

**Resolved 2026-12-23 as reading 1: one metal, no contact** (proposed by `cdp1` run 3's handoff; review round 3: "supported, with one
limit"; `notes/blocks/cdp1.md`, "Run 3", piece `bl`). The metal's two edge lines run through the stretch at the line's full width (not a
neck) on 81-86 of 91 rows in chip 2 and 70-82 in chip 1, at all five; the pair is on 0 of 57 rows in the clean shot and on 0 of 51 on a
track without metal. The bar is no gate: it is the tie box of `ne`'s load, a feature beneath the metal that runs on west past it (row E's
cell, traced 2026-12-17: against reading 3). No ring, pad or hole (against reading 2). The same picture at `cdp2`'s copies of the cell,
y 7318-7374. **The limit**: on the bar's ten rows (y 5556-5566) the west two thirds of the line are black in both chips, so a break
confined to those rows is not excluded by the photographs, and there is no copy of the cell without the line as a control. If a check
of R10-R15's bits 0-4 fails, look here first. `trace/rde.txt`'s five `?M` are removed (`cdp1` draws the stretch). R85 done.

## AMB-020: is the inverter `tc1_o4280` on the `tc1_x1` line? (2026-11-17)

Proposed by `tc1` (Matt Godbolt, `notes/blocks/tc1.md`). `shm` draws `tc1_x1` as NOT `ras_o0_sel1`
(inverter and load at x 8400-8650, y 4165-4280, joined to the `tc1_x1` poly through a `?B`).
1,500 px west, `tc1` finds the inverter `tc1_o4280` = NOT `ck_a`, whose output strip runs up
to a pad at (6962,4268). A branch of the ring poly of the driver `tc1_o4020` (on the `tc1_x1`
line by firm geometry) ends on that pad, and the pad's contact puts the thin metal x 6968 on it.
Three joins: J1, **not drawn**, strip to pad (x 6934-6957); J2, drawn `?P`, branch poly to pad
(6972-7000, 4254-4272); J3, `shm`'s `?B` at about (8370-8410, 4240-4270), not looked at. All three
true would mean two complete inverters on one line. The thin metal x 6968 is also one input of
the second driver `tc1_o3740` (firm, contact (7009,3789)), whose output does not return to
`tc1_x1`; and the pad's net has a second destination west, the poly row y 4385-4405. **No reading
adopted**; J1 is left out so that `tc1_x1`'s equation does not change on a guess. To settle: J3
in the clean shot (a re-read under R12), the thin metal x 6968's other ends, `ck_a`'s
source. Open join `tc1_x1_u`.

Updated 2026-11-17 (evening). `tc1` is done (runs 10-11): twice in its gate column a small gate's
output runs up to a contact of a line a larger gate already drives (`tc1_o4280` on `tc1_x1`;
`tc1_o2950` on `tc1_o3740`, the notes' J5), and both joins are left out; if one is ever shown,
the other becomes likely. J4 and J6 are drawn `?`. Then `tcw` (run 2) found that the row
`tc1_x1_u` (y 4383-4401) is the output of `tcw`'s last inverter, `tc1_x1_u` = NOT `tcw_o3820`.
Because `trace/tc1.txt` aliases `tc1_x1_u` to `tc1_x1` (through J2, `?P`), the extraction now
gives **`tc1_x1` = NOR(`ras_o0_sel1`, `tcw_o3820`)**: two inverters with their outputs on one
line, i.e. a wired NOR with two loads (DEPENDS: without the `?` items it falls apart). Either
that is the design, or J2 (or `shm`'s `?B`, J3) is wrong. First to re-read: the joins at `tc1`'s
pads (6962,4268) and (6968,3905).

Updated 2026-11-18: `tc1_x1` has a further gate, an input of `tc2_o5175` (`tc2`).

Updated 2026-12-17 (from `mra` run 12, 2026-12-12, review round 11): `tc1_o4280` is NOT `r7_b0_q`, not NOT `ck_a`. Bus
lines B and C of the channel below the mid-right array's row r3 step one track under the vss rail, so the wire that comes
west to `tc1`'s gate is the counter bus line `r7_b0_q`, which has no driver in the trace (its east end is `mrach`'s at
(13425,9447)). The three joins of this entry, J1 to J3, stand as they are.

Updated 2026-12-19 (from `rdp2` run 2, merged 1fa32041): `cnt_bus_c` (old name) has its driver: it is `r7_b0_q`, R7's bit 0, so
`tc1_o4280` = NOT `r7_b0_q`, and `tc1_o2950` = NOT `r4_b0_q` (`cnt_bus_b` (old name), R4's bit 0). Both stay marked by this block's own items.

Updated 2026-12-22 (`tcw` runs 6 and 7, Tom Seddon, merged 5b56a075, 110591db): the lower metal x 6362 is `tcw_o3820`, the inverse
output of the field latch, so `tc1_x1_u` = NOT `tcw_o3820`, firm: with the join, `tc1_x1` = NOR(`ras_o0_sel1`, `tcw_o3820`). The second
driver is real; only the join is in question.

Updated 2026-12-28 (`tc1` run 13, merged 31239bf8): J2 measured, not changed. The poly is in the gap, and the only dark line between it and the pad lies at a
different x in the metal shots (6980-6982) and in the clean shot (6972-6978), which by trap 32 is one poly. Left `?P` because the join gives `tc1_x1` two
drivers. Evidence, not a closure.

**Settle by: trace.** J3 re-read in the clean shot (R12), the thin metal x 6968's other ends, the open join `tc1_x1_u`. Re-read item R86.

## AMB-021: a contact from pin D6's input line to the `d0_out_n` inverter? (2026-11-17)

Proposed by `dbus` (Tom Seddon, the notes' Ambiguity 9). A possible contact between `d6_in`'s
metal (x 17290-17306) and the box 17294-17328 x 16474-16502 at the west end of the output node
of the inverter that drives `d0_out_n`. For: the metal is dim over y 16476-16512 in both chips
(R at most 160 and 141 against 200-226), deeper than over any buried-contact box on the same
line. Against: no pad, no bright centre, no specks; the clean shot is field colour under the
metal's west edge all the way; a contact would tie pin D6 to `d0_out_n`. Unexplained: the box's
interior is black in the chip-2 stripped shot. **Assumed: no contact**; nothing drawn. To
settle: a better photo of the spot, or behaviour (D6 and D0 would interfere on reads).

Updated 2026-11-17 (evening) by `dbus` run 7 (Matt Godbolt) and an independent reviewer: read by
two more readers side by side with chain 7's buried boxes (y 15975, 16130) and the real pad
(17297,16662) on the same metal. The box has none of a contact's marks (no pad, no bright centre,
no pit in the clean shot), the metal's west edge line is continuous through y 16480-16512 in both
metal shots, and the structure matches the pass-overs at y 15958-91 and 16110-43. **Assumption
(no contact) kept, now three readers.** Another look at these photos will not settle it.

**Settle by: simulate.** A contact would tie pin D6's input to `d0_out_n`, so D6 and D0 would interfere when a register is read (R14-R17 on a BBC Micro).

## AMB-022: the gate `rcs_b1` on `rcs_u3425` (2026-11-17)  (resolved 2026-11-30, `eof` run 83: the foot drawn firm)

Proposed by `tla` (dp111). A second transistor on `rcs_u3425` at (2959,3481): `rcs_u3425` =
NOR(`rcs_bc3460`, `rcs_b1`) as drawn. Its gate poly x 2950-2968, y 3449-3547 has no
connection found; its top end (2959,3447) abuts `rcs_u3425`'s diffusion with a single edge line
between. A tie there would make the gate `rcs_u3425` itself (a device that pulls its own gate
node, which does nothing useful). **No reading adopted.** To settle: the poly's other end, or a
profile across (2959,3447) against known buried contacts.

**Adopted (`tla` run 5, 2026-11-28; believed, one `?P`):** the poly's bottom end turns west as a foot at
y 3531-3547 (open poly at x 2942-2950 in both metal shots; one poly with the stub in the clean shot) onto
the east outline (x 2931-2938) of the tie box of `rcs_b1`'s load plate arm, with no field between; poly
through the outline is not seen (`?P 2928,3531:2944,3547`). The gate is then `rcs_b1`: `rcs_u3425` =
NOR(`rcs_bc3460`, `rcs_b1`), a cross-coupled pair with `rcs_b1` = NOR(`rcs_x1`, `rcs_a2`, `rcs_u3425`),
and the step request gains the latch's state (`notes/blocks/tla.md`, "Run 5"). The top end is an
overhang, not a tie (it ends flush on the strip's edge line; no box). The diffusion link is firm.
Confirmed by review round 7 against a control (a poly end in the same gap at (2950,4167)). The gate `tla` called iso2958
is now an alias of `rcs_b1` whose label sits on the `?P`. Run 12 (2026-11-28): the row y 3452-3470
(`rcs_bc3460`) was looked at as a second candidate feed; it ends at R3's east edge, 36 px of field short
of the stub's cap: not one. To settle the last 7-10 px: a sharper or delayered shot of (2935,3540), or
the row counter's observed behaviour.

Updated 2026-11-29 (`tl3` run 14): `tl3`'s mirror image of the join (AMB-030) is now drawn firm, from the hue of
the dark band between the foot and the box's centre (poly-orange: green over red 0.4-0.7 in the metal shots, where
a dark gap holding field reads 0.87-1.04) and from there being no room for a separate poly end with an outline of
its own. The same test may carry this `?P`; here thin E and the strap lie over the box (one look by `tl3`'s review
round 16 was inconclusive). Not tried; `tla`'s claim is released.

**Resolved 2026-11-30 (`eof` run 83, piece `fb`; review round 98, a full review: no finding that changes a
connection).** The `?P 2928,3531:2944,3547` is drawn `P` (`trace/tla.txt`, commit 240544dd; no coordinate changed).
Between the box's interior and the foot's poly there is one dark band: 10 px in chip 2's metal shot (x 2932-2941), 9
px in chip 1's, 5 px of dark in the clean shot (x 2932-2936), with poly colour directly east of it in the two metal
shots and both chip-1 stripped shots. The control (review round 98 corrected the run's first two, which were
narrower boxes with thin E's body in their band): the lone east outline of a box of the same build that faces field,
`rcs_n4200`'s (y 4186), is 8 / 7 / 5-6 px, with a field strip of 5 px after it that all three shots resolve. So the
band is about 2 px wider than a lone outline: no room for an end line of the foot's own (6-8 px) nor for a field
strip, and none is seen. **The hue test of the update of 2026-11-29 (AMB-030's) was tried and does not separate at
this place**: the band reads green/red 0.62-0.73 on the foot's rows and the control's outline facing field 0.44-0.64
(dark outlines are reddish here with or without poly); the reading rests on the band's width against the control and
on what lies each side of it. Not seen, as at any buried contact: poly inside x 2932-2936; a zero-gap abutment is
not excluded by measurement (`notes/blocks/eof.md`, Ambiguity 271). **`rcs_u3425` = NOR(`rcs_b1`, `rcs_bc3460`) is
firm**, and with `rcs_b1` = NOR(`rcs_a2`, `rcs_u3425`, `rcs_x1`) (firm before) the cross-coupled pair is firm. Thin
E's continuity over the same tie box stays `?M` (AMB-032).

## AMB-023: buried or metal contact under `amr` c0's outer line (2026-11-17)

Proposed by `amr` (dp111). At (11601-11628, 6286-6307) a box under the outer line of column c0.
Measured against known buried and metal contacts, it is a **buried contact** on `amr_eq_r3`'s
diffusion line; a metal contact would make c0's compared bit (`c4l0`) the comparator's own output.
**Assumed: buried** (measured; `notes/blocks/amr.md`). It corrects #14's lead of a "third
connection" of c0's outer line.

**Settle by: simulate.** A metal contact would make c0's compared bit `c4l0` the comparator's own output, which would show in the vertical sync width set by R3's upper bits.

## AMB-024: the wide NOR of `rcs_e4` across R1's west edge (2026-11-17)  (resolved 2026-12-27, `tl1` run 11: one diffusion, as drawn)

Proposed by `tl1` (dp111, `notes/blocks/tl1.md`). The diffusion of the wide NOR that drives
`rcs_e4` crosses the west edge of rail R1 at x 2600, where an etch line sits on the rail's edge,
so its continuity is not seen directly. **Drawn firm.** A break would cut the output contact off
from the load. To settle: the spot in both chip-2 shots, or the load's other connections.

**Resolved 2026-12-27** (`tl1` run 11, Tom Seddon, merged 1a189677; review round 11: no findings that change a connection): one diffusion, no change to the trace. (1) Control: the rail
box above the gate (y 4778-4845) has ground west of it on y 4794-4812, and its west outline stands there in every shot (chip 2's metal shot: darkest red median 35,
12 px under 96; at y 4978-4994: 42, 8 px). (2) On the output node's rows (y 4872-4916) that shot has no such line (median 94, 1 px under 96) and reads like three places where a
diffusion certainly crosses the same edge (y 4252-4264, 5032-5044, 3211-3223: median 82-95, 1-3 px). (3) Chip 2's stripped shot has red over green by 8 or more right across
the edge on y 4880 and y 4895, and by 8-20 on the south source rows y 4960-4964, against 0 to -20 west of the box on the control rows. (4) The clean shot has no line on the
gate and source rows (y 4829-4858, 4918-4945), and on the node's rows only the thin bar that it has at all three crossings. Not decided by: the two fringed stripped shots'
dark band, and chip 1's metal shot. The reviewer measured (1)-(3) independently and agreed. The load's other connections were read in run 10 (the load and its tie firm).
`notes/blocks/tl1.md`, Logic, "Run 11"; `tools/tl1_r87.py`. Re-read item R87, done.

## AMB-025: the source of `tl1_w4678` (2026-11-17)

Proposed by `tl1` (dp111). A tan box (2553-2573, 4655-4690) under the metal x 2557-2573 is either
the end of a buried contact or a pass transistor gated by `rcs_x1`. In the second case
`rcs_e4`'s first input (`tl1_w4678`) is a latched value. Two passes, **not resolved; nothing
adopted**. Also open there: whether thin metal W contacts `tl1_w4678` near (2693,4688) (a widened
head, no ring in either metal shot; not drawn).

Updated 2026-11-28 (`tla` run 10): thin metal W is drawn from its contact (2738,3027) to its pad
(2697,6413) with no contact on the way: between y 3527 and y 4950 it is 13-15 px wide at every y in both
metal shots, with no pad, side arm, ring or hole; so not at (2693,4688) either (AMB-033).

**Settle by: simulate.** A pass transistor would make `rcs_e4`'s first input a latched value, which changes when the row counter steps.

## AMB-026: the load-plate ties of `tl1`'s two latches (2026-11-17)

Proposed by `tl1` (dp111, third run). Four boxes, (2673-2697, 4622-4648), (2683-2708, 4500-4524)
and both 608 px higher, tie the load plates of the two cross-coupled pairs in the west column
(cells `tl1_ub`, `tl1_ua`). They have a buried-contact look (the same colour gradient as two
known buried contacts of the column; interiors 12-15 px) and are drawn `?`. The four latch
equations and the cross-coupling's last step rest on them (marked in `operation.md`); every
pull-down is firm, and the cross-coupling paths were seen in both copies independently. Thin
metal W lies over the lower ties, dark for 38 px, neither metal nor bare ground; W's pieces are
not drawn. To settle: profiles of the boxes against known buried and metal contacts.

Updated 2026-11-17/18. The same ties occur in every copy of the cells: `tl3`'s latch A at
(3715-3745, 3375-3400) and (3713-3737, 3492-3522), **in the open** (no thin metal over them), so
the chip-2 shots at 6x there may settle the tie for every copy (`tl3`'s reviewer's
`cache/scratch/tl3/review-1/mid3.png` shows heavy boxes at both, which fits the drawn reading);
`tl4`'s latch at (4801-4821, 4186-4216) and (4806-4834, 4065-4086), not readable there either;
`tl5`'s three latches and three inverters. In `tl1`, thin metal W over the three `tl1_ub` tie boxes:
the clean shot under W has contact-hole colour (red minus green -4 to +12, against about 30
where W surely passes over) and the metal is dark for 34 px with no bare ground; a contact would
join three latch outputs, a cut has no bare ground, a pass-over contradicts the clean shot.
Undrawn.

Updated 2026-11-18. More copies of the ties, all `?`: `tl4`'s second latch (y 3225-3765), where the
ties carry the cross-coupling and the inverter's output (each signal is taken from a load's plate);
`tl3`'s latch C ((3949-3977, 4673-4694), (3963-3987, 4794-4824)) and three more in `tl3`'s east
column; `tl2`'s inverter of `rcs_cond` (AMB-031); `lc1`'s latch D (the cell's tie, inherited). The
ties are not unreadable only because of the thin metals: `tl3`'s unit E1 has its tie in the open and
both chip-2 shots show a 7 px dark wall between the tab's box and the tail.

Updated 2026-11-28 (`tla` run 10; `notes/blocks/tla.md`, "Run 10"): thin W is now drawn over `tl1`'s
units, `?M` where neither metal shot shows it (AMB-033). At `tl1_ub`'s two tie boxes (y 4005-4040,
4607-4647) the box lies west of W and is seen in the open: its centre, x 2679-2691, shows in both metal
shots as plain half-bright patches with no metal over them, W's west edge is x 2690 above and below the
box and does not widen over it, so there is no pad for a contact; the clean shot's grey-green is in the
box, 2-10 px west of W's edge, and under W (x 2697) the clean shot is tan through the stretch. So W
passes the boxes without a contact; the ties themselves stay `?`.

Updated 2026-11-29 (`tl1` runs 9-10, `tl2` run 6, `tl3` runs 13-18; `notes/blocks/tl1.md`, "The load ties, read at
their own places", and the same in `tl2.md`, `tl3.md`): **every load tie of `tl1`, `tl2` and `tl3` is read at its own
place and drawn firm.** In `tl1` the four ties of the two R9-match latches and of the latch gating R5's match, the
inverter's between them and the wide NOR's (a strong load, 66/40; its tail runs east of W): `tl1_w4287`, `tl1_w4070`,
`tl1_w4243`, `tl1_w5841` firm; `tl1_w4678` and `tl1_w4703` marked only by the name of their enable (AMB-033),
`tl1_w6022` only by its clear's (AMB-069), `rcs_e4` only by its second input's (AMB-032). In `tl2` the two ties (AMB-029,
AMB-031 resolved). In `tl3` latch A's and latch B's (west column, in the open), the inverter's, latch C's two, the
pair's join (AMB-030), the six rail units' ties of the east column (three had been placed 15-25 px off under the thin
metal from low-zoom views; same nets) and the two `tl3_enor` copies'. The cells `tl1_ua` and `tl1_ub` keep their
uncertain tie items, because other files place them: the firm ties are drawn a second time beside each `@inst`.
**Left of this entry**: the copies in `tl4`, `tl5`, `lc1`, `lc2`, `bc2`, `bc3`, each to be read at its own place (R35).
Not seen at any tie box of these columns: poly through the box's own entry band (10-12 px); a field strip under about
3-5 px cannot be excluded there by measurement.

Updated 2026-11-29 (`tl5` runs 3-5, Matt Godbolt; `tl4` runs 13-18, Tom Seddon; `notes/blocks/tl5.md`, "Run 3" to
"Run 5", and `tl4.md`, Logic and Ambiguities 13-19): **every load tie of `tl4` and `tl5` is read at its own place
and drawn firm.** In `tl5` all twelve: the two inverters' (cell `tl5_inv`, the firm ties drawn outside the cell),
the three latches' six (outside `tl1_ua` / `tl1_ub`), the top inverter's (with its load's width, 64/35) and the
NOR's (drawn by analogy, found as drawn); the lower latch ties and the NOR's are believed to the extent the notes
say (chip 2 cannot show the lower boxes' west side under W; the NOR tail's entry rests on chip 1's clean shot and on
`tl3`'s copies). In `tl4` the two inverters', the latch's two (outside the cells), the three-input NOR's (another
build: tail from the north), the pair's lower load's, the NOR's at y 4990-5170, the strong inverter's and the second
latch's three, several read against a firm copy of the same build under a thin metal in `tla`, `tl1` or `tl3`; and
the pair's two joins under pads' outlines, one of them the upper load's plate to its pad (run 18). How a tie's entry
is read (the flank test; a light side or the ring's sliver is no evidence) is R61 and trap 24. **Left of this
entry**: the copies in `lc1`, `lc2`, `bc2` (`tl1_ua`, `tl1_ub`) and in `bc3`, `lc2` (`tl5_inv`), each to be read at
its own place (R35).

Updated 2026-12-17 (from the handoffs of 2026-12-12 and 2026-12-17): `lc1`'s copy of `tl1_ub` is firm since `lc1` run 4, read in
chip 1's clean shot alone; chip 2's stripped shot has a line of 45-57 on the open side, 60-95 at its controls
(`notes/blocks/lc1.md`, Ambiguity 9). Of `lc2`'s six copies four are firm (latch D's lower unit, on the same standing; latch
C's two and latch B's `tl1_ua`); latch B's `tl1_ub` and the `tl5_inv` copy were read and not decided: the shots disagree
(`notes/blocks/lc2.md`, Ambiguity 18). `bc3`'s copy of `tl5_inv` is firm, read at its own place. **Left**: `bc2`'s copies, and
those two of `lc2` (R35).

Updated 2026-12-26 (`bc4` runs 6-7, Tom Seddon): `trace/eof.txt`'s two flat copies of the pair in `bc4`'s region are firm. The second latch
(`eof`'s `lat2`, W rail) is read in chip 1's clean shot and against `tl1`'s three copies; chip 2's stripped shot is dark over its boxes and
decides nothing there. The fourth (`lat4`, mirrored, in the open) is read in chip 2's two shots and chip 1's metal shot against `tl3`'s latches
A and B, with the flank test for each diffusion entry; the poly entries are not seen, as at every buried contact (`notes/blocks/bc4.md`, "Run 6", "Run 7").

**Settle by: trace.** The copies still undecided (`bc2`'s, and two of `lc2`'s), each read at its own place (R35). Re-read item R35.

## AMB-027: the two `?P` joins of `tc2`'s set/reset latch `tc2_sr` (2026-11-18)

Proposed by `tc2` (dp111, `notes/blocks/tc2.md`). The latch at x 7760-8250, y 5960-6300 (reset
`hsw_eq_r3`) is cross-coupled through two joins drawn `?P`, dark in every shot; the evidence is edge
lines and the opening of the buried contact's rings. The latch rests on them (marked, not firm).
`q_n`'s join to its pad poly is one of them. **Drawn `?P`.** Not resolvable in these photos.

**Settle by: simulate.** Without the two joins `tc2_sr` is not a latch, and HSYNC would not be made as the chip makes it.

## AMB-028: `tc2_rxl`'s load tie in `rax`'s units 0 and 1 (2026-11-18; cut down 2026-12-22, `rax` run 2)

Proposed by `tc2` (dp111). (1) `tc1_ns3`'s metal crosses `rax`'s five unit boxes; drawn `?M` at the
five crossings, resting partly on the electrical argument (as AMB-011). (2) North of (8031,5468) the
follower takes `hsw_eq_r3`'s thin metal 440 px through `rax`'s units 3-5 over six contact-like spots,
while `rax`'s own profile says short straps: nothing drawn there. (3) `tc2_rxl`'s load tie (box
x 8021-8048, y +38..+61 per unit) is under metal in units 2-4 and flush under the band in units 0
and 1 (consistent, not proven); it decides the load's gate, not the equation. Also seen once: the
box (8355-8385, 4835-4865) at the end of `sl_eq_r5_n`'s L, read as a buried contact onto diffusion at
`cdp1`'s west edge.

**2026-12-22** (`rax` run 2, Tom Seddon, merged a4a18a01; R88 done): (1) settled: the five stretches of `tc1_ns3` are one plain metal,
no contact. (2) out of date: `hsw_eq_r3`'s metal is drawn through the units (`tc2` run 3) and has no contact there. (3) stands: the
tie is left as `tc2` drew it; the poly inside the box is not seen (trap 46).

**Settle by: harmless.** What is left decides only the load's gate, not the equation. (Was: trace, through R88, which is done; relabelled 2026-12-22.)

## AMB-029: the feedback of the pair `rcs_n4200` / `rcs_bd3330` through one load tie (2026-11-18)  (resolved 2026-11-29, `tl2` run 6: the tie drawn firm)

Proposed by `tl2` (Tom Seddon, `notes/blocks/tl2.md`, Ambiguity 17). Firm: piece 2's node is
`rcs_bd3330` (buried contact (3048-3072, 4362-4390); two readers), and `rcs_bd3330` is one poly, the
gate of piece 2's load and the west gate of `rcs_n4200`'s third pull-down. Assumed: the tie box
(2926-2950, 4298-4334; heavy outline, paler centre, four shots, not resolved at 10x) joins that poly
to the node, which makes the pair cross-coupled: `rcs_bd3330` = NOT(`rcs_n4200` OR (`clk_tl` AND
`rcs_cond_inv`)), `rcs_n4200` = NOT((`clk_tl` AND `rcs_cond`) OR `rcs_x1` OR `rcs_bd3330`). For: the
poly has no other end; without the tie two gates hang on an undriven net. Also in `tl2.md`: the
node crosses a 24 px gap between two metals at (3006-3032, 4390-4403), drawn firm (two readers);
`tla`'s VSS arm y 3818-3836 reads field-like in the chip-2 stripped shot, left as drawn (Ambiguity 18).
Updated 2026-11-18 (`tl2` run 4): with `rcs_cond_inv` = NOT `rcs_cond` (AMB-031) the pair reads as a D
latch for `rcs_cond` on `clk_tl`, with true and inverted data, open while `clk_tl` is high.

**Resolved 2026-11-29** (`tl2` run 6, piece `t2`; review round 10): the tie box, (2927-2948, 4304-4326) in the gap
between thin E and R3 (not 2926-2950, 4298-4334), is read at its own place: poly to y 4296, one dark band, a plain
tie-box centre in both metal shots, the node's diffusion reaching the box from the west on the lower cell's rows and
adjoining it to the south, field east. Drawn firm: `rcs_bd3330` and `rcs_n4200` are FIRM in `tools/unsure.py
--equations`. What remains unseen is what is unseen at every tie box (poly through the 10 px band), and what the bar
and lower cell inside this box are (`notes/blocks/tl2.md`, Ambiguities 24-25).

## AMB-030: `tl3`'s vertical gate under the rail joined to the lower unit's load-plate arm (2026-11-18)  (resolved 2026-11-29, `tl3` run 14: drawn firm)

Proposed by `tl3` (Matt Godbolt). A vertical poly x 3690-3712, y 4097-4196 (a second pull-down on the
upper node) and the buried-contact box of the lower unit's plate arm have only dark lines between
them for 10-12 px in all four shots at up to 6.6x. **Drawn joined, `?P 3704,4182:3728,4204`.** For: no
two polys lie that close elsewhere here; the poly runs 43 px past its channel with no other use;
without it the gate floats and the lower NOR drives nothing; with it the pair is a set/reset latch;
the poly's east edge steps east at the arm's level in three shots. Against: nobody has seen poly
continuous through the box's ring. `tl3_w3803` = NOR(`tl3_w3939`, `tl3_w4243`) rests on it. `tla` has
the mirror image of this pair east of R3 (`rcs_u3425` and `rcs_b1`); in `tl3`'s mirror the box that
`tla` could not place carries the poly to a metal pad, so these boxes are part of the unit's
pattern and are used or not per copy.

Updated 2026-11-28 (`tla` runs 5, 12 and 14): `tla`'s mirror image is now joined the same way, through
one uncertain poly at the same place of the unit (`?P 2928,3531:2944,3547`, AMB-022), so the two readings
agree; in `tla`'s copy the foot is seen in both metal shots, which makes one look at `tl3`'s (3704-3728,
4182-4204) with the same test worth while (`tools/px.py row` across the gap in both metal shots, against
a poly end in the same gap). The box that `tla` could not place, (3046-3066, 3411-3431) on `rcs_u3425`,
is drawn (run 12): a buried contact with a poly tab of 16 px that ends closed at x ~3082. The same build
is on the top unit's node west of R1 and (run 14, found by its review) on node N of `rcs_n4200`'s unit,
(3046-3084, 4191-4213) under the metal `rcs_cond_inv`: unused in these copies (R39).

**Resolved 2026-11-29** (`tl3` run 14, piece `pj`; review round 16, no findings): read at its own place, in the open,
in all four shots. The vertical poly ends in a foot (`P 3704,4183:3728,4201`, was `?P`) onto the tie box of the lower
unit's plate arm (`B 3716,4178:3747,4210`): foot, centre and arm lie in one bar between one top edge line and one
bottom line; over its last 18 px the poly is 5 px wider to the east in both chips; the band between the foot's edge
and the centre (12.5 px) has a poly-orange hue (green over red 0.48-0.70 in chip 2's metal shot, 0.39-0.64 in chip
1's), where a dark gap that holds field reads 0.87-1.04, and a separate poly end with an outline of its own would
need 15 px. **`tl3_w3803` = NOR(`tl3_w3939`, `tl3_w4243`) is firm**; `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`) is marked
only by AMB-033. Not seen: poly through the band itself; a field strip under about 3 px cannot be excluded by
measurement. The band's width and shape alone do not show a poly entering a box (the upper tie box has the same band
on its west side, where no poly enters). The same test is proposed for `tla`'s mirror image (AMB-022).

## AMB-031: `rcs_cond_inv` is the wire `tl2` called w4080 only through a load tie (2026-11-18)  (resolved 2026-11-29, `tl2` run 6: the tie drawn firm)

Proposed by `tl2` (Tom Seddon, run 4; `notes/blocks/tl2.md`, Ambiguities 19 and 22). The inverter of
`rcs_cond` between R2 and R3 at y 4005-4145 has its node `rcs_cond_inv` under thin metal E; its load's
plate is one firm poly with `rcs_cond_inv`'s row, pad and metal. The two are joined only by a
heavy-outlined box below the plate (x 2872-2900, y 4113-4141), drawn `?P`, `?D`, `?B`: that the
plate's tab enters the box and that the diffusion under it joins the node's strip 7 px east are read
from shape and place. **Aliased (an `@alias` line; merged by the refresh of 2026-11-29, after `tl2` run 6), not renamed.** For: the node has no
other exit and `rcs_cond_inv` no other driver. If wrong, `rcs_cond_inv` is driven by nothing and
The wire `tl2` called w4080 drives nothing. Rests on it: `rcs_cond_inv` = NOT `rcs_cond`, and AMB-029's reading as a
D latch. The name `rcs_cond_inv` is kept until the tie is settled (it is no latch node; `tl2`
suggests `rcs_cond_inv`).

**Resolved 2026-11-29** (`tl2` run 6, piece `t3`; review round 10): the box (2874-2898, 4114-4138) is read at its own
place: a tab of the plate across one band onto a tie-box centre (all four shots), and the node's narrow strip under
thin E opening west into the box with no edge line on the rows y 4120-4132 (both stripped shots; the reviewer
measured the same). Drawn firm: **`rcs_cond_inv` = NOT `rcs_cond` is FIRM.** The rename this entry held back is free
for a refresh (the master list's `rename` row; `rcs_cond_inv` is an alias of it).

## AMB-032: is the middle cluster's thin metal x 3948-3962 one metal? (2026-11-18)  (that metal resolved as read 2026-11-30, `eof` run 82; open for `tla`'s thin metal E)

Proposed by `tl3` (Tom Seddon, runs 6-9; `notes/blocks/tl3.md`, Ambiguities 6 and 11). The thin metal
runs from a pad on the load plate of `tl3_e3550`'s unit (3930,3614) to a pad on the row `tl1` called w4937
(3953,5458). **Assumed one metal, drawn with six stretches `?M`** (over load-tie boxes at y 3775-3826,
4272-4325, 4450-4497, 4668-4691, 4778-4810, 5098-5148), where neither metal shot shows metal for
14-38 px; names gathered by alias (the label tm3955 of `tl3`'s thin metal, that metal's second label, tm3955_u, the wire `tl1` called w4937). For: two real end pads
and no pad or widening between; metal brightness everywhere else; the signature is trap 22's
pass-over; `tools/tl3_thin.py` separates these stretches (14-38 px, all over tie boxes) from the
8-13 px bars of plain edges. Against: at y 4455-4492 nothing at all for 38 px, and a greenish band
across in the clean shot; the spot (3955,4541) over latch C's inverter node is taken as a pass-over
(two reviewers). Also assumed: the plate's tie to `tl3_e3550`'s node (`?`, AMB-026's kind). **Rests on
it: `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), i.e. R9's match in the row counter's step request**
(AMB-013). Would settle it: a third chip's metal shot; the simulation.

Updated 2026-11-28 (`tla` run 6; `notes/blocks/tla.md`, "Run 6", Ambiguity 2): `tla`'s thin metal E
(`r3_hi_zero`, x 2904-2924, y 2986-5400; 14 wide) is the same question: drawn `?M` at ten places (eight
load-tie boxes and the two gate-row ends of the step gate), where neither metal shot shows it; no pad,
widening or hole at any. The select of the selector `tla_w3417` reaches the wire from the far side of the
die (`busl`) only through them. Thin metal W is entered under AMB-033.

Updated 2026-11-29 (`tl1` run 10, `tl3` runs 17-18): every item of `rcs_e4`'s gate is now without `?` (`tl1` run 10
read the NOR's load tie), so **this entry is the only thing that marks `rcs_e4`**: `tools/unsure.py --equations
rcs_e4` gives NOR(`tl1_w4678`, `tl3_e3550`) with the uncertain items and NOR(`tl1_w4678`, the wire `tl1` called w4937) without. The
stretches y 3775-3826, 4272-4325, 4450-4497 and 5098-5148 lie over boxes now read at their own places (`tl3` runs 17-18:
the ties of `rcs_mn3852`'s load, of the NOR at y 4345-4514 and of the two `tl3_enor` copies); seen there and read as no
contact by the tracer and two reviews: a whitish bright centre under the metal at (3960,3798) in both metal shots, a
bright cell (3957,4482) in chip 2's metal shot only, a greenish patch in the clean shot at (3951-3969, 4300-4306) at e3
only; no hole, no pad, the metal not widened (traps 26, 27). Unchanged otherwise.

**Updated 2026-11-30 (`eof` run 82, piece `m3955`; review round 97, a full review: no findings that change a
connection): the thin metal x 3948-3962 is resolved as read: one metal, no pad, no contact.** Its six `?M` are drawn
`M` (`trace/tl3.txt`, commit ab3db5cb; no coordinate changed). Evidence (`notes/blocks/eof.md`, "Run 82"): the
metal's two edge lines (x 3944 and x 3966 on plain metal) run on across each box's rows in both metal shots
(`tools/eof_edgepair.py`; controls: boxes that no metal crosses, the pair moved sideways, a real 20 px break), and
the clean shot has no patch of a contact hole's size between them (`tools/eof_greenw.py`, against the end pads'
holes); the "Against" above (y 4455-4492) is a green band 35 px wide that runs beyond both lines and is red in chip
2's stripped shot, with the west line crossing the box's inner square where the clean shot has none (the reviewer).
**At three of the six tie boxes (y 3775-3826, 4272-4325, 5098-5148) the west line on the centre rows is the box's
own ring line** (the same test on the clean shot finds it) and chip 1's metal shot has no east line: there the metal
is shown by its east edge, which cuts 6-7 px off the box's bright interior in both metal shots; no copy of that
tie-box build without a metal over it exists to compare. At two boxes chip 1's metal shot does not single out the
metal's lines (a moved pair does as well): the reading there is chip 2's. Local to the block (its Ambiguities
268-270): the tie box of `rcs_mn3852`'s load at y 3793-3804, where chip 2 has the two lines 25-26 px apart on the
centre rows (the box's own ring; no hole). **Run 82's "no pad" paragraph argued from the spacing of the two lines,
which run 83's review (round 99) found a weak measure** (thin metal W's own end pad has 25 px or more on only 15 and
12 of 41 rows); its views and hole tests stand beside that, and a look at the twelve stretches of run 82 with those
views is re-read item R67. `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`) is firm; AMB-013 no longer rests on this entry.

**Open: thin metal E's ten `?M`** (the update of 2026-11-28), not re-read by runs 82-83; the select of the selector
`tla_w3417` reaches the wire from the far side of the die only through them, and E's stretch over the tie box of
`rcs_b1`'s load plate is one of them.

**Settle by: simulate.** A break in thin metal E would cut the select of the selector `tla_w3417`, which takes the VSW match: the vertical sync width would show it.

## AMB-033: is the middle cluster's thin metal x 4099-4111 one metal, without a contact on the way? (2026-11-18)  (resolved as read 2026-11-30, `eof` runs 82-83, with thin metal W)

Proposed by `tl3` (Matt Godbolt run 5, Tom Seddon runs 8 and 10; `notes/blocks/tl3.md`, Ambiguities 1,
12 and 13). The thin metal runs from a pad with a contact (4103,2899) on the row y 2899 to track A
(`rst_ck`). **Assumed one metal, no contact between its ends; six stretches drawn `?M`** (over node
boxes at y 2964-3021, 3381-3444, 3527-3574, 3686-3748, 3771-3969, 4051-4108), where neither metal shot
shows it for 40-55 px. For: two real end pads (full-bright centre 12 px across, green hole) and
nothing pad-like between; the row y 2899 has only gates on it, so its driver must arrive by this
metal; a contact on any box would short a unit's output to `rst_ck`; an unbroken pink protected strip
beside the line in the clean shot where one side lies over field. Against: small bright centres over
four boxes ((4104,2988), (4101,3719), (4102,4074), (4101,5202)). The most contact-like is (4102,4074),
on `rcs_in1`'s box (clean shot 186/182/139, neither a contact's green nor a pass-over's tan): a contact
there would make `tl3_e4243` constant; one at (4101,5202) would make latch C's data its own enable;
one at (4104,2988) would make the metal E1's second output. `rst_ck`'s source is not traced, so four
of the six have no electrical cross-check. **Rests on it: the wire `tl1` called w3594 = `rst_ck`** (`tl1`'s two latches
in series a master and a slave on `rst_ck`). Since `eof` run 2 (2026-11-19) `rst_ck` is `rst_ck` (firm), so the wire `tl1` called w3594 = `rst_ck` rests on this entry, and
`rst_ck`'s source is known: the cross-check this entry lacked is now possible from the driver's side. Would settle it: `rst_ck`'s source; a third chip's metal
shot; the simulation.

Updated 2026-11-28 (`tla` runs 8-10 and 13; `notes/blocks/tla.md`, run 10's Ambiguities 1-3 and run
13's): **the same question for thin metal W (x 2690-2703), from its contact (2738,3027) to its pad
(2697,6413)**, which now decides a named connection. Assumed one metal, no contact between its ends;
nineteen stretches drawn `?M` (y 3049-3108, 3374-3396, 3435-3454, 3503-3527, 3669-3714, 3738-3784,
3889-3931, 4003-4042, 4129-4175, 4347-4399, 4496-4539, 4605-4649, 4734-4781, 4905-4950, 5231-5276, and
four over `tl1`'s third copy of `tl1_ua` / `tl1_ub` south of y 5640), where neither metal shot shows it
for 14-41 px; names gathered by alias (`sl_l3`, the inverter's output label (u3288_n), thin metal W's lower label (thin_w)). For: one real contact with
a pad at each end and no pad, widening, arm or hole in 3,400 px; the clean shot protected under W
wherever one flank lies over field or open diffusion; every dark stretch lies over a box, a lengthwise
edge or a row's end; at `tl1_ub`'s tie boxes the box lies west of W and is seen in the open (AMB-026); a
contact on any latch node would join three latch outputs and an inverter's. Against: nothing shows the
metal at those places; the clean shot is grey-green in `tl1_ub`'s boxes beside W; chip 1's metal shot is
orange on W's centre line at y 4929-4935 over the end of `tl3_e3550`'s row, where chip 2 has metal colour
(a cut of 20 px there would be hidden by the clean shot's margins). **Rests on it: `sl_l3` = NOT
`rcs_u3288`** (`tla` run 13: W ends on the pad of the poly row that is the top of the scan line counter's
L3 line; the counter's masters are loaded with 0 while `rcs_u3288` is low), with `ur`'s reading of that
line (R44). Would settle it: a third chip's metal shot; the scan line counter's observed behaviour; the
simulation.

Updated 2026-11-29 (`tl3` runs 14 and 21, `tl1` run 9): `rst_ck`'s source is traced (`rst_ck` = NOT `rst_a_n`,
`bd1` run 5; R59), so a contact of the thin metal x 4099-4111 on any box it crosses would join two driven nets: the
electrical cross-check this entry lacked is there for all six stretches. `tl3` run 21 read two of the boxes the metal
crosses (the output boxes of the NOR at y 3450-3660 and of E1, whose polys are closed stubs): no pad or hole; the
metal stays `?M` over them. This entry is now
what marks `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`) (in the name of its first input; without it NOR(the wire `tl1` called w3594,
`tl3_w3803`)) and `tl1_w4678`, `tl1_w4703` (in the name of their enable); the photographs are as they were.

**Updated 2026-11-30 (`eof` run 82, piece `m4105`; review round 97): the thin metal x 4099-4111 is resolved as read:
one metal, no pad, no contact.** Its six `?M` are drawn `M` (`trace/tl3.txt`, commit ab3db5cb; no coordinate
changed). The two edge lines (x 4096 and x 4117 on plain metal) are found across all six stretches in both metal
shots, at least one of the two on every row in chip 2; at the five box centres they stand where the clean shot is
bright, and the boxes' own lines lie at x 4088-4091 and x 4108-4114 (the reviewer). The small bright centres listed
under "Against" are not holes (clean shot 191-209/168-175/134-140), and the clean shot's green strips at three box
outlines are solid in both other stripped shots (trap 26: a box's edge under a metal that keeps its width). Local to
the block (`notes/blocks/eof.md`, Ambiguities 267-269): a 5 x 6 px greenish spot at (4106,4075) on `rcs_in1`'s box,
read as no contact by the tracer and the reviewer (E1's box of the same build has none; chip 2 could not be checked
on it); chip 1's metal shot shows the lines less deep than chip 2's; what the test cannot see. `rcs_a2` =
NOR(`rst_ck`, `tl3_w3803`), `tl1_w3636`, `tl1_w4678` and `tl1_w4703` are firm, and the row y 2899 (the wire `tl1`
called w3594) is `rst_ck` on firm geometry. The "no pad" argument: as under AMB-032 (R67).

**Updated 2026-11-30 (`eof` run 83, pieces `w`; review round 99, a full review: no findings that change a
connection): thin metal W is resolved as read: one metal from its contact (2738,3027) to its end pad (2697,6413), no
pad, no contact.** The nineteen `?M` are drawn `M` (`trace/tla.txt`, commit f5f44837; no coordinate changed). On
twelve stretches the lines found in the metal shots are the metal's own (the clean shot has neither line there, or,
at the three inverter boxes, the west one only). **On the centre rows of seven boxes as wide as the metal** (y
3049-3108, 3669-3714, 4905-4950, 5231-5276 and the three `tl1_ua` tie boxes y 3889-3931, 4496-4539, 5842-5883) **no
line is certainly the metal's own**: continuity rests there on the clean shot's protected centre (cream where copies
of the build with no metal over them are dark), on the metal's own lines reaching the box's outline at each end, at
four of them on the east margin line of chip 1's fringed stripped shot (re-run by the reviewer, not independently
controlled), and on no pad's ring and no hole; a break would have to lie inside a box's own outline bar (8-12 rows)
at one of them. Local to the block (Ambiguities 272-275): the green band on the selector node's bulge (an arc along
the bulge's edge with a field pocket beside it); the seven boxes; chip 1's spacing at y 4917-4954 (the "Against"
above: the row's end under W is solid poly in the three stripped shots, and the "ring" is the rounded cap of the
gate row's end inside W's straight lines); green or neutral box centres in the two fringed stripped shots (the
build's own look: uncovered copies read the same; the clean shot is red far over green there). At `tl1_ub`'s three
tie boxes the box does not lie west of W, as the update of 2026-11-28 has it: it reaches x ~2691 and W's west edge
line crosses its interior; no contact. **`sl_l3` = NOT `rcs_u3288` is firm.** Thin metal E's ten `?M` (AMB-032) are
untouched.

## AMB-034: three ring-like marks in `tl4` not drawn as contacts (2026-11-18)

Proposed by `tl4` (Matt Godbolt, runs 6-7; `notes/blocks/tl4.md`, Ambiguities 4-7 and 10). (1) The
heavy box at (4684,3420) under the metal of `tl4_w3245`: bright centre in a dark ring in both metal
shots, no hole in the clean shot, no pits in the chip-2 stripped shot; drawn as an uncertain lobe of
`tl4_w3390`'s diffusion, no contact. A contact would short `tl4_w3245` to `tl4_w3390`, which the rest
of the latch contradicts; what the box is for is not known. (2) A mark at (4683,5767) on RA's leg,
in both metal shots, right over the row of `bd1_n2`; no hole under it in either stripped shot, so
not drawn; a contact would tie `bd1_n2` (and `rcs_e3`'s input) to VSS. (3) The field box
(4722-4752, 3442-3488) under RA (an elongated ring in both metal shots): perhaps a substrate contact
of RA; not drawn (no poly, no diffusion). The lesson (a metal about 25 px wide over a box shows a
bright centre in a dark ring; the clean shot's hole decides) is trap 26.

**Item (1) resolved 2026-11-29** (`tl4` run 19, piece `lo`; review round 20, no findings; `notes/blocks/tl4.md`,
Ambiguity 20): the heavy box at (4684,3420) is the upper node's unused output box, a buried contact on `tl4_w3390`'s
diffusion with a closed poly stub that goes nowhere: the build of the lower node's box 174 px south under the same
metal (correlation 0.72-0.83 in three shots), and not a contact of the metal (the clean shot's red minus green no
lower than -8 inside it, against -29 and -40 at the metal's two real contacts; no pits in chip 2's stripped shot).
Drawn firm (`D 4672,3404:4706,3441`, `P 4660,3405:4694,3431`, `B 4672,3404:4703,3440`); believed from the build, not
seen: that the outline closing it on the west is the stub's end. No equation depended on it; `trace/tl4.txt` has no
uncertain item left. Items (2) and (3) are as they were: neither drawn, neither looked at again.

**Settle by: trace.** Items (2) and (3) have not been looked at again. Re-read item R89.

## AMB-035: `tc2_o5175` reaches the gates of `tl3_e3550` and `tl3_e3712` only through `r9m`'s stub join (2026-11-18)

Proposed by `tl3` (Tom Seddon, run 7). The two gates are on the south end of `tla`'s lower piece of
track P (pad (4148,3592)). That piece is `tc2_o5175` (`r9m`'s line 3) only through `r9m`'s stub join at
y 3376: 5-6 px of dark, taken there as an edge under continuous metal (AMB-013's stub). If the join
is wrong the two gates are on an unnamed track piece with no driver. Rests on it: `tl3_e3550` =
NOR(`rcs_mu`, `tc2_o5175`), `tl3_e3712` = NOT `tc2_o5175`, and so `rcs_mn3852`'s first input.

**Settle by: simulate.** With the stub join wrong, two gates of the step logic would have no driver, and the row counter's step would show it.

## AMB-036: `rdp3`'s contact (13736,12826) on R4's match path (2026-11-19)

Proposed by `eof` (Tom Seddon, run 1). The top of track L9 on the east pad of the poly link y 12826:
ring and bright centre in both metal shots, the metal ends on the pad, a pale patch in the chip-2
stripped shot; but the clean shot shows a mottled red centre and no green hole (the link's west pad
has the usual hole). Tracer and reviewer both read a contact. **Drawn as a contact (as `rdp3` drew
it).** If it is not one, R4's match (`rc_eq_r4`) does not reach `bd1`'s latch and inverter A.

**Settle by: simulate.** Without the contact R4's match would not reach `bd1`'s latch and inverter, so the vertical total would be wrong.

## AMB-037: `rst_ck`'s staircase over other nets without contact (2026-11-19)

Proposed from `eof` run 2 (`notes/blocks/eof.md`, Ambiguities 5-7) and `lc2` (its Ambiguity 3). The
metal that carries `rst_ck` from `trunks`' line S north to the top-left logic lies on other
nets' poly at four places, and `lc2`'s metal x 6422-6440 lies 64 px along latch C's data poly
(6431, 8117-8181); none is drawn as a contact (trap 13; read from text maps by two packages). A contact
at the first would join `rst_ck` to latch D's output `lc1_w7040`; the one in `lc2` would join it to
latch C's data `tl3_w3982`. The join to line S also rests on `trunks`' reading of that line (R4).

**Settle by: trace.** Re-read item R4 (`trunks`' line S and the staircase); a contact would join `rst_ck` to a driven net. Re-read item R91.

## AMB-038: the box at (7535-7580, 13903-13940) under `bc1_ld_a`'s metal (2026-11-19)  (resolved 2026-11-20, `cdp4` run 2: reading (a); closed 2026-12-19, `busl` run 20)

Proposed by `busl` (richtw1, run 4; its Ambiguities 9 and 10). At the west edge of `cdp4`'s bottom-left
gate group. `cdp4_rst`'s poly ends on its west outline; the metal of `cdp4_ld` (old name) / `bc1_ld_a` (x 7556)
passes over its middle and is not seen in either metal shot for 51 px (y 13898-13949; drawn `?M`).
Readings: (a) a buried contact from `cdp4_rst`'s poly onto the group's node diffusion, the metal passing
over without contact; (b) a poly pad with a metal contact, making `cdp4_rst` and `bc1_ld_a` one net;
(c) a metal contact onto the diffusion. **Assumed (a)**: heavy outline and plain inside, unlike the
contact pad at the other end of the same poly; no bright centre in chip 2 and no green hole in the
clean shot. Against: a 9 x 10 px spot at (7557,13929), at ground brightness in chip 1's metal shot and
greenish in the chip-2 stripped shot, without a ring. `cdp4_ld` (old name) = `bc1_ld_a` holds under every reading
(a metal does not end without a contact). Settled by tracing the gate group (`cdp4` (continue)): if the
node the box sits on is a gate output with the selects as inputs, (a) is right.
**Resolved 2026-11-20 as reading (a)** (`cdp4` run 2, Matt Godbolt): the group is one gate, `cdp4_rst` =
NOR of the six select rows with one load, and the box sits on its output diffusion (the column's west
edge line is absent at y 13912-13930 in three shots; tracer and reviewer); `cdp4_rst`'s poly ends in it
as a tongue, and the east box of the same gate, with no metal near it, has the same look. `cdp4_rst` had
no driver before; readings (b) and (c) would now put two drivers on one net. Drawn in `trace/cdp4.txt`.
Still uncertain: `busl`'s `?M 7556,13895 y13953` itself is not seen in either metal shot (the reviewer
could not check it either), so `cdp4_ld` (old name) = `bc1_ld_a` rests on it as before.

Closed 2026-12-19 (`busl` run 20, piece `r10`): `bc1_ld_a`'s thin metal over the box is drawn firm, no contact, so `bc1_ld_a` =
`bc1_ld_a` no longer rests on an uncertain item.

Status recorded 2026-12-20: the heading said open; the entry has been resolved since 2026-11-20 and closed since 2026-12-19 (above).

## AMB-039: `ck_out`'s track over the poly row y 13744, at (7145,13728-13749) (2026-11-19)  (resolved 2026-11-20, `busl` run 8: reading (a), a plain crossing)

Proposed by `busl` (richtw1, run 6; its Ambiguity 13). Neither metal shot passes the metal test for
22 px along the track where it crosses this undrawn row (the other rows it crosses give 8-13 px edge
bars): chip 2 shows a dark patch with no bright centre, chip 1 a dim reddish stretch. Readings: (a) a
plain crossing with marks on the metal; (b) a contact, which would put `ck_out` (the enable of latch
D) on the row y 13744, which runs from west of x 6500 to a gate band of `cdp4`'s corner gate group.
**Assumed (a), drawn as a plain metal**: neither the metal nor the row is widened (every contact in the
field has a pad), the clean shot shows protected poly with no hole, the chip-2 stripped shot reads as at
the plain crossing 60 px north; tracer and reviewer agree. Against: both chips are dim at the same spot,
which dirt on one chip does not explain. Settled by the far ends of row y 13744 (`busl`) and the corner
gate group (`cdp4` (continue)).
**2026-11-19, later**: `regs` (run 3) reads row y 13744 as the read select of R13 (`rsel13_buf`), tapped at
(6492,13744) from the track x 6494 (read, not drawn). Under reading (b) latch D's enable would be on a
register read select: a further reason for (a). Still open until the row is drawn.
**2026-11-20, later**: the row has a second dim crossing, `cur_eq_q_n`'s track 87 px west (AMB-045); the resolution below stands.
**2026-11-20**: `cdp4` (run 2) drew the row's east end: it is gate 2 of the NOR that makes `cdp4_rst`,
with no other contact (the open join `rsel13_buf`). Under reading (b) latch D's enable would also be an
input of `cdp4_rst`. Not settled: the row west of x 7550 is `busl`'s and is not drawn.
**Resolved 2026-11-20 as reading (a), a plain crossing** (`busl` run 8, richtw1; reviewed, no findings):
its "settled by" is met from the other direction. The row y 13744 is drawn end to end: it has a driver
of its own, `rsel13_buf`, through a pad with a contact at (6495,13744) on the track x 6494, and ends in
gate row 2 of `cdp4`'s NOR. A contact at (7145,13738) would short latch D's enable `ck_out` to R13's
read select, two driven nets. Nothing new was read at the crossing itself.

Status recorded 2026-12-20: the heading said open; the entry has been resolved since 2026-11-20 (above).

## AMB-040: the structure at x 10530-11400, y 11740-12350 on the write strobes of R12 and R14 (2026-11-19)  (resolved 2026-12-19, `regs` run 7: two depletion loads, passed over)

Proposed by `regs` (Matt Godbolt, run 1; its Ambiguities 1). In `bw`'s region, undrawn: a wide
diffusion-coloured rectangle x 10530-11400, y 11915-12185 with seven contacts at x 10540 and two
mirrored units at its east end (plates y 11838-11893 and 12205-12260, a strip from the top unit north to
y 11757 and east along y 11748, a U-shaped strip below the bottom unit). `wr_r12`'s metal has a contact
at (11378,12297) onto the bottom unit's box (drawn); whether `wr_r14` has the mirror contact at
(11331,11810) onto the top unit's is open (drawn `?C`; the photos lean against it); `wr_r12`'s metal over
the top unit is `?M` (x 11376, y 11757-11905), so `wr_r12` = row C's write line is marked. Readings and
what would settle them: `notes/blocks/regs.md`, Ambiguities 1. Settled by tracing the structure (`bw`
(continue)).

Updated 2026-12-17 (from `mra` run 8, 2026-12-11, review round 6): the structure is drawn. It is two depletion loads on a VCC
diffusion (`trace/mra.txt`, block `mra_ciload`): the bottom one is the load of the counters' carry-in `rc_ci` (a constant
1), the top one that of the group line `rc_lo4_set`. The two boxes are their tie boxes and **neither write strobe contacts
them**: `regs`'s firm contact (11378,12297) and the `?C` at (11331,11810) are removed. What stays open is `wr_r12`'s metal
over the top unit (`?M 11376,11905 y11757`), on which `wr_r12` = row C's write line rests.

**Resolved 2026-12-19** (`regs` run 7, Tom Seddon, merged 307ba708, piece `m12`; review round 8): `wr_r12`'s metal at y 11757-11905
runs unbroken over the top load: both its edge lines in both metal shots, its protected footprint in the clean shot, no hole.
It is drawn firm, so R12 = `cdp3`'s row C by its write strobe is firm.

## AMB-041: the reset copy's track over latch C's data row, at (6558,7886) (2026-11-19)

Proposed by `eof` (Tom Seddon, runs 10-11; its Ambiguity 33). Where `rst_a`'s track x 6558 crosses the
poly row y 7878-7898 the clean shot has a hole-like olive patch (32 px, red minus green down to -3). The
row is `tl3_w3982` (latch C's data), so a contact there would short the reset copy to it. **Assumed: no
contact** (the tracer and two reviewers, rounds 12 and 13): no ring, bright centre or pad in either metal
shot, no pitted box in the chip-2 stripped shot, and the patch is wider than the metal. Against: on the
same row the pad (6513,7889), a real contact, shows no green hole in the clean shot either (the row's
colours there are abnormal from x 6500 to 6840), so the clean shot decides nothing on this row.

**Settle by: simulate.** A contact would short the reset copy `rst_a` to latch C's data `tl3_w3982`.

## AMB-042: the ripple counter's clock on `rst_c`'s poly, x 6466-6478, y 8945-9227 (2026-11-19)  (resolved 2026-11-20, from `eof` runs 15-18: reading (a))

Proposed by `eof` (Tom Seddon, run 13; its Ambiguities 43-45). Piece `ck5`'s metal (the clock of the
left-centre ripple counter, `lc3_w9947` = the wire `tcw` called m6404) lies on `rst_c`'s poly for 225 px (y 8945-9172),
and its corner stands 35 px north of the pad (6469,9209) of `rst_c`'s own metal on the same x. Readings:
(a) two nets, no contact along the overlap and two metals at the knot; (b) a contact or one metal, which
would make the ripple counter's clock the reset copy. **Assumed (a)**: no ring, widening or dark stretch
along the overlap in either chip; at the knot 27 px without metal in both chips north of the pad's
centre against a 13 px ring on the south, where the pad's own metal leaves. A dull patch at (6471,9045)
(clean shot dull over x 6456-6495, wider than the poly; chip 2's metal dim for 9 px, chip 1's whole) is
read as a stain. Three nets depend on it (`lc3_w9947`, `rst_c`, `lc1_w7170` = NOT `rst_c`). Settled by
the driver of the clock (`eof`: the row y 14784 east of x 7550), which must not be the reset.
**Resolved 2026-11-20 as reading (a)** (coordinator, from `eof` runs 15-18): the clock's driver is found
and is not the reset: `lc3_w9947` = NOT `eof_w15127`, an inverter on one side of a set/reset latch in the
bottom-centre logic (set by `eof_w15172`, cleared by `ck_out` AND `bc2_w15607`, or by `rst_a`). Every
other end of the net is a gate. Under reading (b) that inverter and `rst_c`'s driver would share a net.
The inverter's and the latch's equations are marked for load ties only.

Status recorded 2026-12-20: the heading said open; the entry has been resolved since 2026-11-20 (above).

## AMB-043: `eof`'s clock latch (units V, W): the stacks' diffusion in the open gap drawn against its colour (2026-11-20)

Proposed by `eof` (Tom Seddon, run 16; its Ambiguity 53). x 8742-8777, y 15160-15400, the 35 px open gap
between column B's rail and a thin metal in the bottom-centre logic. Edge lines in both metal shots and the
chip-2 stripped shot say both stacks' diffusions run through the gap (no edge across rows A, B, 1, 2;
single edge lines; a doubled line along row C's top west of x 8757, where the boundary turns west to the
rail). The colour of the three bands between the rows says field (stripped shot red minus green 2-11
against 19-25 for diffusion in the same gap; the clean shot likewise). **Assumed: diffusion** (drawn so;
two reviewers and the tracer on the edges). If field after all: each stack is two fingers (no equation
changes), except that the part between rows B and C under the thin metal would float and the `rst_a`
transistor would lie in series with V's input gates between the two nodes, so that the reset would clear
the latch only while `eof_w15172` is high. The equations at stake: `eof_w15127` = NOT(`eof_w15172` OR
`eof_w15300`), `eof_w15300` = NOT((`ck_out` AND `bc2_w15607`) OR `eof_w15127` OR `rst_a`), and through them
the ripple counter's clock `lc3_w9947`. **2026-11-20, later** (`eof` run 23): the bands were classed by
colour without a control band, and a like band elsewhere read both ways from single rows (trap 38): the
colour evidence is to be measured again with a control (Re-read item R49). What would settle it: that
measurement, or a sharper stripped shot of (8740-8780, 15185-15250).

**Settle by: trace.** The measurement with a control band (R49); failing that, a sharper stripped shot of (8740-8780, 15185-15250).

## AMB-044: `rsel12_buf`'s track over the poly row y 13375, at (6452,13372-13389) (2026-11-20)  (resolved 2026-12-19 as reading (a), as AMB-039 was: both nets have drivers)

Proposed by `busl` (richtw1, run 8; its Ambiguity 15). The same kind as AMB-039. The row is
`mac6`'s channel-2 row (a data line of latch row C). Neither metal shot passes the metal test for
18 px, the row's full height, where the track x 6452 crosses it; both chips are reddish and dim there
(chip 2 137/81/28, chip 1 130/54/27, against 206-212/159-171/79-89 on the track x 6494 over the same
row). Readings: (a) a plain crossing with a mark on the metal; (b) a contact onto the row, which would
put R12's read select on a data line of latch row C; (c) a break, which would leave row E's read gate
without a driver. **Assumed (a), drawn as a plain metal, no `?` item** (as AMB-039 was): the track's two
edge lines run unbroken through the patch in both chips (tracer and reviewer); no pad, no ring, no
widening of metal or row; no hole in the clean shot (222/165/121, as under x 6494); the track's real tap
480 px south has all of them; the row has its own pad at (5538,13375). The reviewer adds that the same
reddish patch occurs in one chip alone on unbroken crossings ((6452,14304) chip 1; (6494,13616) and
(7055,13852) chip 2). Against: both chips are dim at the same spot, as at AMB-039 (which the row's ends
settled as a plain crossing). Nothing in these photos can add to it. What would settle it: a sharper
metal shot of the spot, or simulation (reading (b) would drive a latch input whenever R12 is read).
**2026-11-20, later** (`busl` run 13, its Ambiguity 21): the next track west, x 6408 (`rc_l3`), has
a like mark over the same row at (6408,13357-13377): chip 2's metal is dim for the row's height with a
greenish patch of about 10 x 12 px in chip 2's stripped shot; chip 1's metal is bright between the
row's edge bars with no ring, the clean shot has no hole, the row is not widened. Read as a mark on
chip 2, a plain crossing, no `?` item. A one-chip mark, so weaker than this entry's two-chip one.

Resolved 2026-12-19, recorded 2026-12-20 (the coordinator, from the extraction): AMB-039 was settled because a contact would join two driven nets, and the same now holds here. The row is `mac6`, driven in its row of the left array (`mac6` = NOT `eof_pdg_s6`, firm since `eof` run 46 and named by the refresh of 2026-12-19), and the track is `rsel12_buf` = NOT `rsel12_bufn` (firm). Reading (b) would short R12's read select to the counter's bit 6. Nothing new was read at the crossing itself; no `?` item was drawn there.

## AMB-045: `cur_eq_q_n`'s track over the poly row y 13744, at (7058,13727-13761) (2026-11-20)  (resolved 2026-12-19 as reading (a): the row's far end, as the entry asked)

Proposed by `busl` (richtw1, run 11; its Ambiguity 16). The same kind as AMB-039 and AMB-044, and the
second dim crossing on AMB-039's row (`rsel13_buf`'s tap row; AMB-039 was 87 px east). Neither metal shot
passes the metal test for 18 px and again for 14 px where the track x 7058 crosses the row. Readings:
(a) a plain crossing with a dim surface in both chips; (b) a contact, which would put R13's read select
on `cur_eq_q_n` (the row y 8863 under `cdp3`'s column 0 rail to the row y 14480 of the bottom-centre
bus); (c) a break. **Assumed (a), drawn as a plain metal, no `?` item**: the track's edge lines run
through unbroken, neither metal nor row is widened, the clean shot is protected cream without a hole,
and the row's real tap 560 px west has pad, ring, bright centre and hole. The reviewer found the same
dim centre on the same track over `rsel12_buf`'s row at (7058,13852): one wire cannot be on both
selects. Against: two dim crossings on one row. AMB-039's resolution stands (the row has its own
driver). What would settle it: the driver of the row y 14480 (`bc1`) or the far end of the row y 8863
(the pad (7835,8862)'s metal north, `cdp3` (continue)).

Resolved 2026-12-19, recorded 2026-12-20 (the coordinator, from the extraction; date corrected 2026-12-23: 42 px of the row were still `?P` until `busl` run 20, AMB-046): the entry's "would settle it" is met. The row y 8863 is `cur_eq_q_n`, an output of `cdp3`'s cursor match latch (`cur_eq_q_n` = NOT((`cdp3_w8063` AND `cur_eq`) OR `cur_eq_q`), firm; `cdp3`, 2026-12-17, AMB-047), and the row y 13744 is `rsel13_buf` (firm, AMB-039). Reading (b) would join two driven nets. Nothing new was read at the crossing itself.

## AMB-046: the row y 8863 under `cdp3`'s column 0 rail, x 7550-7600 (2026-11-20)  (resolved 2026-12-19, `busl` run 20: one poly)

Proposed by `busl` (richtw1, run 11; its Ambiguity 17), with the correction of `db_b7` it led to.
The poly row y 8863 from the pad (7423,8863) runs east under the wide rail. Its two edge lines run on
under the rail in all four shots, but the clean shot's colour between them is dark red, not the cream
of poly under metal, up to a slanted boundary at x 7600-7608 (the clean shot is anomalous over that
patch). **Assumed one poly row through, drawn `?P`** (42 px in `trace/busl.txt`; east of x 7592 the row
is `cdp3`'s `?P` to the contact pad (7835,8862), drawn by the first run of `cdp3` from a single
observation). If the row is broken under the rail, `cur_eq_q_n` ends there on nothing and the pad
(7835,8862) with its metal north is a separate net. **`db_b7` is not on this row either way**
(coordinator, 2026-11-20, from `busl`'s handoff, both metal shots, `cache/scratch/refresh/h_k_a.png`):
`cdp3`'s first run had the pad's metal going south at x 7835 to the contact (7833,9165); there is no
metal at x 7835 between y 8880 and y 9160, the pad's metal goes north to a pad at about (7834,8645),
and `db_b7`'s metal starts at (7833,9165). `trace/cdp3.txt` corrected (`tools/sameconn.py`:
connections identical; no transistor is on either net there). What would settle the row: the pad's
metal north and what it reaches (`cdp3` (continue)).

Updated 2026-12-17 (from `cdp3`, merged c896c8b): from x 7592 to the pad (7834,8862) the row is one poly with a contact, firm.
Under the rail (x 7550-7592) it is still `busl`'s `?P`. For one poly: both edges are unbroken in all four shots, and the row
now has a driver at its east end (the cursor match latch, AMB-047) and a gate at its other; a break would leave the cursor
match unused and a gate of `bc2_w15739` floating.

**Resolved 2026-12-19** (`busl` run 20, Tom Seddon, merged 0b95fd66, piece `r17`; review round 20): one poly, drawn firm. The dark red
between the row's lines is the clean shot's colour of poly in the open; it runs unbroken across the rail's west edge line, and
both edge lines keep their y through x 7500-7644 in both metal shots and chip 2's stripped shot (`tools/busl_band.py 8851 8875
7500 7660 4`). Not established: why the poly is not protected there in chip 1.

## AMB-047: the gate cluster beside `cdp3`'s row A (2026-11-20)  (resolved 2026-12-17, `cdp3`: the latch that holds the cursor match)

Proposed by `cdp3` (Matt Godbolt, closing handoff 740bfe3). x 7780-8200, y 8260-8800: three gates on the
rail x 7986-8030 with three loads, about 14 transistors; inputs from U1 (`cdp3_w8063`, a buffered
`ck_out`, on two gate rows), from the end pad (7878,8385) of the x 7880 line (the output of the gate
beside row C) and from a pad (7878,8315) whose metal comes down from a pad (7987,6845). **Nothing of the
cluster is in the trace.** Five boundaries between diffusions lie in 20-25 px gaps between two metals; a
reviewer reads all five as joined (with controls in the same gap: field at y 8565-8628, the box
(7935,8648) against its neighbour); the row y 8502-8525 is two polys (firm; a break at x 7984-8005).
With that reading one transistor has its gate and its drain on one net, so a contact or a tie is still
misread. Candidates: the two boxes under the metal x 7927-7957 at (7937,8474) and (7935,8648), tan like
diffusion in the clean shot and orange like poly in the chip-2 stripped shot (contacts to diffusion, or
poly pads?). Two readings by the tracer and one by the reviewer give no consistent circuit. What is at
stake: where the cursor-match NAND's output goes, and the clocked logic it feeds. What would settle it:
those two boxes at 6x in all four shots, then the cluster redrawn from them (`cdp3` (continue); the
survey and the draft are in `notes/blocks/cdp3.md`, Not done). Trap 2's addition of the same date.

**Annotated 2026-11-21** (from `cdp2`'s handoff, piece `ga`): a third candidate reading of the two boxes. Small
heavy-outlined boxes under a thin metal were twice read as metal contacts in `cdp2` that day and are buried
contacts with the metal passing over (found by its reviewer). The two boxes at (7937,8474) and (7935,8648)
are very probably the same: no contact to the metal x 7927-7957. Re-read item R51 gives the test (pad or
land, hole or pits, widened ring; trap 27's addition). And the pad (7878,8315)'s metal from (7987,6845) is
`rst_b`, a through line from the west (a metal along y 6848), not the output of `cdp2`'s inverter.

**Annotated 2026-11-21 (evening)** (from `cdp3`'s handoff, merged 0d349fe): a poly row arrives at the box (7935,8648) from the west: the pad (7834,8647) at the end of `cur_eq_q_n`'s metal x 7835 carries a row east (y 8637-8658) under the x 7880 metal to x 7918, 15 px short of the box. A row arriving there fits the box being a poly pad of this row with a contact from the metal x 7927-7957 rather than a diffusion: a lead, not a finding (views `cache/scratch/cdp3/x7835_a.png`, `ov_x7835.png`; `tools/px.py row 8647 7790 7960 6 metal,metal1,acid1b`).

**Resolved 2026-12-17** (`cdp3`, Matt Godbolt, merged c896c8b). The two boxes under the metal x 7927-7957, (7938,8474) and
(7938,8650), are buried contacts with the metal passing over (no hole, against round holes at the metal's two end pads, in
five shots); the first is a closed stub, as in `tl4`'s latch. All five boundaries between diffusions are joined (clean shot,
red minus green +13 to +16, against -14 and -15 on field in the same gap: `tools/cdp3_gap.py`). The cluster is **the latch
that holds the cursor match** (the NAND of R14's and R15's match lines): `cur_eq_n`, `cur_eq`, `cur_eq_q`, `cur_eq_q_n`, with
`rst_b` (the reset) on one gate; its equations and evidence: `notes/blocks/cdp3.md`.

## AMB-048: the tie of `cdp2_b_hl`'s load (2026-11-21)

Proposed by `cdp2` (Matt Godbolt, piece `gh`, merged 5d52ee6). The depletion load of the comparator's row line
`cdp2_b_hl` (x 8578-8745, y 7352-7432) has its gate plate tied to the line by a buried contact drawn `?B`.
The plate is one poly with row 2 of the lower series gate left of rows B, so the same tie decides two
equations: that `cdp2_b_hl` is a gate at all (NOT(OR over s3..s7 of (`cdp2_b_s#_p1` AND `cdp2_b_s#_y`))),
and that `cdp2_w7272` = NOT(`cdp2_b_hl` AND `cdp2_b_s7_x`). **Adopted: tied** (the tracer's reading; a depletion load's gate
is normally tied to its output node). What would settle it: the box at 6x in all four shots.

**Settle by: trace.** The box at 6x in all four shots; failing that, simulate (two equations of the comparator rest on it). Re-read item R90.

## AMB-049: the neck between the tracks x 8013 and x 8056 (2026-11-21)

Proposed by `eof` (Tom Seddon, run 29, piece `in207`; the block's Ambiguity 102). x 8025-8050, y 16609-16619.
Candidate readings: (a) one metal, the bundle's outermost L with a thin neck, so gate B of the NOR that
makes `eof_w17338` is `bc1_dec01_n`; (b) two metals ending 25 px apart, both without a contact. For (a): a
band 9-10 px tall in both metal shots with its own lower edge line, absent at a control column; chip 2
without a gap; the clean shot protected under it; the chip-2 stripped shot's ghost unbroken; the next two
lines of the bundle step by the same kind of L. Against: chip 1's dark notch 6 px wide at x 8046-8051; the
arm thinner than the tracks and dimmer than the ground in chip 2. **Adopted: (a)**, drawn `?M`, names held
by an `@alias` line until the refresh of 2026-12-10. Rests on it: which decode line of `bc1` selects DISPTMG's delayed term.
Would settle it: a sharper metal shot, or the logic (each of `bc1`'s decode lines reaching one gate of
this group). Looked at by the coordinator at 6x in both metal shots (`cache/scratch/refresh/h9_neck.png`):
the reading is as described; it does not decide it.

**Settle by: simulate.** The neck decides which of `bc1`'s decode lines selects DISPTMG's delayed term, which each setting of R8's DISPTMG skew bits shows.

## AMB-050: the two ties of each unit of `bc1`'s west gate column (2026-11-21)  (resolved 2026-12-27, `bc1` runs 5-8 and `bc3` runs 4-8: all tied, as drawn; the contact question of `bc1_dec10_n` is AMB-082)

From `eof` runs 32-35 (Tom Seddon; the block's Ambiguities 120/121, 125/126, 131/132, 133/134). Four units
under the rail x 7294-7342 (`eof_w15523`, `eof_w15781`, `eof_w15262`, `eof_w15128`) are each drawn with two
uncertain items: the load's tie (`?B`, as every load of the build) and the tie at the node's exit (`?D` /
`?B`), where the node's diffusion band ends against the corner of a heavy-framed box with a pale centre from
which a poly row leaves west. Both metal shots show the box; the clean shot is inverted there (trap 28), so
how the active area gets under the poly is not seen. **Adopted: buried contacts** (the band has no other
end, the row no other driver; the reviewer of run 34 measured the pilot cell's accepted buried contact as a
control: the same 12 px dark line and plain centre). Rests on it: all four equations, and so the chain from
`rcs_e4`, `lc1_w7780`, `rcs_mv` and `rst_n` onward. Would settle it: a sharper shot, or the next units'
logic making sense with these inputs.

**Annotated 2026-11-21 (evening)** (from `eof` run 42, piece `selg`; the block's Ambiguity 172): two more units
of this build, `eof`'s cell `eof_sdrv` (x 7260-7325, y 16515-16570 and 325 px south), the select drivers
`eof_ga` = NOT `rcs_mv` and `eof_gb` = NOT `eof_ga`, are drawn with the same pair of ties (`?D` / `?B`). If the
west tie is not there the select line has no driver.

**Annotated 2026-12-10** (from `eof` runs 125-127; the block's Ambiguities 358-360): the units of column B
(x 8508-8940) are of this build and carry the same ties. The thin metal x 8636-8650 over their tie boxes is
drawn since `eof` run 126 (`bc1_dec00_n`, from `bc1`'s pad (8642,14910) to the pad (8643,17560)); three
stretches are `?M`, over boxes as wide as the metal (the block's Ambiguity 359). Column B's output boxes
under the thin metal x 8788-8802 (`bc1_dec10_n`, drawn since `eof` run 127) are read as passed over, with
no copy of the box free of metal to compare (the block's Ambiguity 360).

Updated 2026-12-19 (from `bc1` run 2): a fourth stretch of `bc1_dec00_n`'s thin metal x 8642, over inverter U's tie box (8626-8650,
14973-15003), is `?M` too, y 14969-15025: neither metal shot shows the metal's body over the box. Read as passing over without
contact (the metal is not widened; X's box at y 15467 under the same metal is the same picture). With a break, `eof`'s NOR `u6`
would lose its second gate; with a contact, the decode line would be shorted to U's output. Would settle it: another die.

Updated 2026-12-27 (from `bc1` runs 5-8, Tom Seddon; review rounds 6-9: no findings that change a connection). **The ties this entry was opened for are read at their own places and firm**: both boxes
of all six units of the west gate column (run 5: `eof_w15262`, `eof_w15523`, `eof_w15781`, `eof_w15998`, `eof_w16218`; run 6: `eof_w15128`), each against firm copies of its
build; and column B's U, V, W, X, Y (runs 6-7: `lc3_w9947`, `eof_w15127`, `eof_w15300`, `bc2_p15520`, `eof_w16000`). Of the four `?M` stretches of `bc1_dec00_n`'s metal three are drawn `M` (run 8: over U's box
y 14969-15025, V's y 15157-15198, X's y 15445-15492), read against copies of each build that no metal covers (U, X: `lc1`'s at U+(-3756,-7309), column A's at
U+(-1043,427); V: `lc3`'s at V+(-3582,-5531), `lc2`'s at V+(-3582,-6311)); what is left of the doubt at U and X: `notes/blocks/bc1.md`, "Run 8", Ambiguities 1 and 2.
**Left, all in `bc3`'s region** (R12): the ties of `eof_ga` and `eof_gb`; those of the units south of y 16300; and the metal's stretch y 17199-17250, over the tie box of
the NOR `eof_w17168`, itself still `?`.

**Resolved 2026-12-27** (concluded by the handoff pass of that day from `bc3` runs 4-6 and 8, Tom Seddon, review rounds 5-7 and 9: no findings that change a connection; checked by a read-only Fable 5.2
agent, upheld with corrections, which are in this text). **What was left is read at its own place and drawn firm**: the exits of `eof_ga` and `eof_gb` (run 6: at both placings one buried-contact box; the
output's poly row enters it from the west, firm; on the east, plate to box, a gap is unlikely, not excluded (`notes/blocks/bc3.md`, "Ambiguities (run 6)", 2): it would only untie the load's gate); the load ties
of column A's and column B's units south of y 16300 (run 4: `eof_w16607`, `bc1_g6_in`, and the NOR `eof_w17472`; run 5: `eof_w17168`, `eof_w17338`, `eof_w16737`, `eof_w17430`) and of the four latch copies l15 to
l18 (run 8; l15 lies north of y 16300); and `bc1_dec00_n`'s metal at y 17199-17250 (run 5: `M`). `tools/unsure.py --equations`: every equation this entry names is FIRM. Believed, as at every buried contact in these
photos: poly through a box's own dark band. Kept in the notes: the upper tie of `eof_w17124`'s latch rests on chip 2 alone (`notes/blocks/bc3.md`, "Run 8", Ambiguities 4 and 6). Not settled by these runs, and open
as AMB-082: whether `bc1_dec10_n`'s metal has a contact on one of the output boxes of column B that it crosses.

## AMB-051: the devices of `cap18`'s build (2026-11-21)

From `eof` runs 37-38 (Tom Seddon; the block's Ambiguities 116, 144, 150). Four devices of one build:
`cap18` on `eof_w16040`, its twin on `h_eq_r1_n` (drawn in run 49 as `cap18b`), `cap998` on `eof_w15998`
(tap pad (5627,16125)), `cap218` on `eof_w16218` (x 4850-5020, y 16700-16910). Each: a gate on the net, a
channel between VCC and a closed diffusion whose contact's metal island also covers the gate and has no wire.
Candidate readings: (a) a capacitor on the net; (b) a depletion load whose gate is tied to its source through
the island by a contact not seen in any of the four shots. For (a): no ring and no hole over any gate plate;
`cap998` sits on a net that has a driver with its own load. **Adopted: (a)**, drawn as transistors whose
island node has no other connection. Rests on it: whether `eof_w16040` (no driver found) has a pull-up. Would
settle it: the circuit (the driver of `eof_w16040` found), since no photo shows the cross-section.

Updated 2026-12-19: ten devices of this build are drawn now. Beside the four above: two by `rdp1` (`h_eq_r0half` (16018,9210),
`h_eq_r1` (14066,11661)), two by `bl1` (on `mac_ck_lo` (4914,17303) and `mac_ck_hi` (4914,17693)), two by `padring` (`bl0_w14308` (1964,14786),
`clk_n` (14284,18645), the only one on an input buffer). None has a visible contact from island to gate. `eof_w16040` has a
driver (NOT `ck_out`), as every net that carries one does, which speaks for (a).

**Settle by: harmless.** A capacitor or an extra depletion load: every net with such a device has a driver with its own load, so the logic is the same.

## AMB-052: the arm of the track x 4780 onto the pad (4736,14155) (2026-11-21)

From `eof` run 38 (Tom Seddon; the block's Ambiguity 147). 6-8 px between the pad's metal frame and the arm
at y 14159 are dim in both chips (chip 2 80-144, chip 1 48-112). **Adopted: one metal**, the pad poly's east
edge under it (the bar is as narrow as a row's edge bar, the frame is bright on that side only, and the track
would otherwise end on nothing). Drawn as plain metal. Rests on it: the join of `eof_w15998`'s track from the
south to the seven northern rows of the left array (s0-s6); without it those rows' line has no driver. Would
settle it: a sharper metal shot, or the north track's other end (it is a free end pad (4736,11292)).

**Settle by: simulate.** Without the arm the reload latches of rows s0-s6 (address bits 0-6) would have no enable.

## AMB-053: the strap's north end on the VSS-tied poly band, left array rows s0-s13 (2026-11-21)  (resolved 2026-12-17 as reading A: the box north of the gate is the reload latch's input, `larr`)

From `eof` runs 39-40 (Tom Seddon; the block's Ambiguity 156; master (4605,11536)). The thin metal x 4597-4613
of each row (y 11522-11898) carries the end of the transistor that the fourteen-row line gates (contacts
(4608,11757), (4607,11881)); its north end lies on a poly band y 11527-11545 that a pad with a contact
(4667,11540) ties to the VSS metal x 4647-4692. Candidate readings: (A) no contact: `eof_strap_s#` is a signal
node and the transistor a pass transistor; (B) a contact: `eof_strap_s#` is VSS and the transistor pulls
`eof_nbox_s#` low. For A: no hole in the clean shot (cream, uniform), the metal not widened (15 px), the band
18 px high where every contact of these thin metals stands on a 33-38 px pad, the two dark bars are the band's
edges. For B: the metal has no other connection north of the gate and ends exactly on the band; chip 2's
stripped shot is greenish there, but as greenish on the field south of the band (the metal's ghost). **Adopted:
A** (no `?` item drawn). Run 40 traced the group south of the metal: two pass transistors on the node with no
supply contact, so A is the reading that makes a circuit. Rests on it: the meaning of fourteen transistors.
Would settle it: what the box north of the gate (`eof_nbox_s#`) and its poly column drive.

Resolved 2026-12-17, recorded 2026-12-20: the entry's "would settle it" is met. `larr` ("Reload latch", cell `larr_rl`, fourteen copies) traced what `eof_nbox_s#` drives: the gate of the pull-down that makes `larr_rlq_s#` = NOT `eof_nbox_s#`, the input of a static latch whose output `larr_ld_s#` the counter's row loads under `mac_ld` (firm). Reading A makes that a latch fed from the selector; under B the fourteen-row line would only ever clear it. At the strap's north end itself, `larr`'s review round 1 read no contact in the master, row s1 (`notes/blocks/larr.md`, "Round 1"; the other thirteen rows were not checked in it).

Corrected 2026-12-23 (a Fable audit of the coordinator's closures): this entry said that round had read all fourteen rows. The audit read all fourteen: no contact in any. The coordinator's crops of the fourteen ends (clean shot and chip 2's metal shot) show the same: plain poly without a hole, the metal not widened. Upheld.

## AMB-054: the selector's band meets the poly column inside rail G's margin (2026-11-21)

From `eof` run 44 (Tom Seddon; the block's Ambiguity 181). In each row of the left array the lower band from
the selector meets the poly column x 4152-4164 inside rail G's protected margin: read from the clean shot
(cream into the column's red-brown, no pink, no green rim; a 2-4 px dip at x 4160-4164 whose depth differs by
row, none in s8); chip 2's shots show only the rail's edge line there. Other reading: the band ends a few px
short of the column (no room for a poly gap; it would leave the band a dead end). **Adopted: one poly**
(the reviewer agrees and adds s9 from chip 2's stripped shot). Rests on it: the eleven joins of the compared
lines to `larr`'s lines H, and all fourteen bands' loads. Also rests on `larr`'s H3 being poly in the eleven
rows (R50).

Updated 2026-12-19 (from `larr` runs 6 and 10): `larr`'s H3 is poly in every open stretch of all fourteen copies and runs straight
under every metal (`tools/larr_h3.py`), and line H's box under rail E is a buried contact (firm), so the last sentence's
condition is met. The band's own join to the column, this entry's question, stands as adopted.

**Settle by: simulate.** Without the join line H would have no driver in eleven rows, so those MA outputs would not follow the counter.

## AMB-055: the greenish box under rail G beside each load's buried contact (2026-11-21)  (resolved 2026-11-21, `eof` run 46: reading (a); the nodes are logic outputs)

From `eof` run 45 (Tom Seddon; the block's Ambiguity 185). Under rail G east of each buried contact of the two
loads lies a greenish box (x 4176-4197, y 11674-11714 and y 11820-11858 in row s1; clean shot 150/148/108; no
ring, specks or pits), between the buried contact (a dark bar 10-12 px) and the supply diffusion. Readings:
(a) field inside the buried contact's window; (b) bare diffusion of the buried contact's active area; (c) a
bump of the supply diffusion ending at the bar; (d) diffusion joining the buried contact to the supply
diffusion. (a)-(c) give the nets as drawn; (d) would put each compared line on `vcc`, so it is not believed.
**Adopted: (a)**; nothing is drawn of the boxes. Rests on it: all 28 loads. Settled by the pull-downs (run 46
drew them on one gate per row: the nodes are logic outputs, which (d) would contradict).

Status recorded 2026-12-20: the entry's last sentence already gives the settlement (`eof` run 46 drew the pull-downs, one gate per row, which reading (d) would contradict); run 46's reviewer also found the boxes field on firmer grounds (`notes/blocks/eof.md`, Ambiguity 185). Since 2026-12-19 the nodes are the counter's bits `mac#`, each NOT `eof_pdg_s#` (firm).

## AMB-056: `dbus_le`'s thin metal over the output boxes of the data output inverters (2026-11-21)

From `cdp4` run 8 (Matt Godbolt; the block's Ambiguity 15). The thin metal x 16768-16782 that `dlat` draws
south to (16774,15935) runs on south over five output boxes (buried contacts of `d5_out_n`..`d1_out_n`) and is
dark in both metal shots for 53-67 px over each (y 15802-15868, 15937-15990, 16067-16124, 16197-16255,
16323-16383), the clean shot greenish under it. **Adopted: one metal passing over the boxes with no contact**
(trap 27; the reviewer of round 7 checked each box against real pads: no pad, hole or pits). `dlat` draws the
stretch over the first box as plain metal; `cdp4` draws the other four `?M`, so `dbus_le` south of y 15990 is
joined only through uncertain items. Left as drawn: whether `dlat`'s stretch should be `?M` too is a question
of consistency only. Would settle it: the far end, traced by `cdp4` run 13 to the output box of a two-input
NOR under `bd2`'s VSS rail (PR #17 had a NOR as its driver); a NOR there makes one metal the reading.

Updated 2026-11-27 by `bd2` (run 3, Matt Godbolt): the far end is traced. `dbus_le` = NOR(`cs_d`, `bd2_e_n`)
(`bd2_e_n` = NOT `e_b`) is firm at the gate, a NOR as this entry's "would settle it" asks: support for one metal
passing over the boxes. The four `?M` stay as drawn, and they are now the only thing between the enable's traced
driver and the eight latches.

**Settle by: simulate.** A break would leave the eight data input latches without their enable, so register writes would fail.

## AMB-057: is the bottom bus line y 17860-17873 the east arm of `eof_w16040`'s pad (8643,17865)? (2026-11-21)  (resolved 2026-12-09, `eof` run 128: reading B, drawn plain metal)

From `eof` run 49 (Tom Seddon; the block's Ambiguity 206; proposed there as AMB-051). One `?M`
(`trace/eof.txt`, `?M 8643,17866 x8708 w=12`). Reading B (drawn): one metal from the pad east over
`h_eq_r1_n`'s poly column x 8680-8698. For it: chip 2's metal shot (bright metal from x 8668, 26-27 px from
the pad's centre, as at the control pads (8685,17821) and (8598,17908)); the clean shot's protected strip and
the chip-2 stripped shot's ghost band at the line's height; the follower from the east runs to the pad; under
the other reading the line would end 6-8 px from the pad's metal. Reading A: the line ends on the column,
short of the pad. For it: chip 1's metal shot is dark from x 8646 to 8686, where both control pads show their
line bright right after the ring. **Adopted: B.** Rests on it: that the line `eof` runs 50-51 drew east
(the bus line y 17866, gate of `eof_w17345`'s second pull-down) is `eof_w16040`. Would settle it: the line's east end
logic; a sharper chip-1 view.

Resolved 2026-12-09, recorded 2026-12-20: `eof` run 128 re-read the stretch east of the pad and drew it plain (`trace/eof.txt`: `M 8643,17866 x8708 w=12`, no `?`; `notes/blocks/eof.md`, Ambiguity 206). The bus line y 17866 is `eof_w16040` without an uncertain item, as `notes/operation.md` has said since that run.

## AMB-058: is the cap of `rst_lat`'s north gate row tied to the box north of it? (2026-11-21)  (resolved 2026-11-24 as far as the photos go, `eof` run 69; what is left is AMB-061)

From `eof` run 53 (Matt Godbolt; the block's Ambiguity 216; raised by review round 65, read again by round
66). The poly row y 16292-16314 from `rst_lat`'s end pad (10353,16345) ends in a cap x 10624-10640 east of
the diffusion it gates under the VSS rail x 10548-10598. Directly north, across a dark band y 16282-16290
(about 10 px), is a box (10622-10650, 16264-16282) that is dark in all four shots, on both chips, in a narrow
plain band that leaves the rail's north diffusion eastwards. **Assumed: no tie** (the cap is an end cap in
field): the box matches neither control (a buried contact's centre is light: 142-159 against about 100 here
in chip 2's metal shot), and the dark band is wider over the cap than east of it, so the cap has a north edge
of its own. Not strictly decidable: a dark line between poly and box is also what a buried contact shows.
Nothing is drawn for the box and the transistor is undrawn, so the extraction is the same either way. Would
settle it: tracing that unit (the band's ends; the poly that reads orange north of the box at y
16256-16259).

Updated 2026-11-23 (`eof` run 67, Kieran Connell): the "poly at y 16256" is the row of `eof_w16213`, from the
pad (10440,16215) south and east (y 16249-16267) toward `rst_lat`'s unit's west box (port at x 10481), with the
north end of the thin metal x 10476-10492 on the same net (AMB-060). Whether that poly joins the box is still
open; it is `eof`'s next work (`rst_lat`'s unit), whose output is probably `eof_w16213`.

Updated 2026-11-24 (`eof` run 69, richtw1's session): **settled as far as the photos go**. The unit is traced
(piece `u16303`): `eof_w16213` = NOT `rst_lat` (firm), its output leaving west by the cell's buried contact
onto run 67's row. The box north of the cap lies in the node's band directly south of the load's tie box and
is read as part of the tie's buried-contact window; the cap is an end cap. What is left is AMB-061.

Status recorded 2026-12-20: settled on 2026-11-24 (above); the one thing left, the dark box in each unit's node band, is AMB-061, which stays open.

## AMB-059: is the dark spot (10567,17178) on the VSS rail a contact onto the NOR `bc2_w14955`'s node? (2026-11-22)

From `eof` run 55 (Kieran Connell; the block's Ambiguity 217; the reviewer of round 68 measured the same and
agreed). Chip 2's metal shot has a dark spot about 10 px across (x 10564-10573, y 17173-17182) on the rail
x 10548-10598 over the node's diffusion y 17140-17199; run 51 had noted "a contact at about (10565,17175)" from
a low zoom. **Assumed: a blemish of chip 2, nothing drawn.** The spot has no ring; chip 1's metal shot is
uniformly bright over it and the clean shot uniformly tan (no greener patch, no specks), while both real rail
contacts 95 px north and 80 px south have the ring and the specks; a contact is a mask feature and would be on
both chips. A contact would put the node on `vss`: no gate, and `rst_lat`'s transistor between two grounded
diffusions; the node also has a load and an exit of its own, which a grounded diffusion would not. Rests on it:
`bc2_w14955` = NOR(`rst_lat`, `ck_out`). Would settle it: nothing more in these photos.

**Settle by: simulate.** A contact would put `bc2_w14955`'s node on `vss`, so the NOR could never go high.

## AMB-060: the thin metal x 10477-10491 beside `bc2`'s VSS rail column: one metal or two? (2026-11-23; restated 2026-11-24, `eof` run 70)  (reading adopted 2026-11-30, `eof` run 79: one metal, drawn `?M`; the wrong far reading was `lc2`'s contact (5622,8910))  (resolved as read 2026-12-01, `eof` run 84: the six stretches drawn `M`)

Restated 2026-11-24 (`eof` run 70, piece `t10484`; review round 84). Its north end is on the pad (10440,16215) of
`eof_w16213` = NOT `rst_lat` (`eof`, piece `u16303`, firm), its south end on `regs`' end pad (10484,17994) of
the line `lc2` called w8450 = NOT `lc1_w7170` (the reset in the other sense). `eof` run 70 read all of it: no stretch without
metal longer than 13 px except over the west exit boxes of five units (y 16241-16277, 16500-16537, 16977-17014,
17457-17492, 17716-17754), no contact, pad, hole or arm on it; over four of the boxes the clean shot shows the
metal was there at mid-box, over the fifth (the latch node `eof_w16996`'s stub box) the box's interior is
protected like the others'. So on the photos it is one metal, and then one of the two names is wrong
(candidates: `regs`' route of thirteen pads, the staircase bundle above the left bus field's track x 4822,
`lc2`'s uncertain output box, `rst_lat`'s identity at `cdp4`'s port (10789,17700); re-read item R56); or it is
two metals parted inside a box stretch, each a stub with no load. Assumption in the trace: none; the metal is
drawn from both ends up to the fifth box (`?M` over the other four) and not over it (y 16977-17015), so the two
nets stay apart and both equations stand. The uncertain contact of the latch node to this metal (the block's
Ambiguity 219, the question this entry first asked, below) is read as no contact and removed. Block:
`notes/blocks/eof.md`, Ambiguities 219, 222.

First asked 2026-11-23 as: is the box (10476-10518, 16980-17012) of the latch node `eof_w16996` contacted by the
thin metal x 10476-10492?

From `eof` run 63 (Kieran Connell; the block's Ambiguity 219; review round 77). The latch `eof_w16889` /
`eof_w16996` in `bc2`'s rail column has no other visible exit for `eof_w16996`: no poly leaves the box (rows
north and south, field west), and the thin metal x 10476-10492 passes over it. Over the box the metal is dark
for 39 px in both chips, with no bright centre, no widening into a pad, and tan with no green hole in the clean
shot: trap 22's marks of a pass-over, none of a contact. Against a pass-over: a node needs an exit, and metal
is present up to the box's edge on both sides. The metal is on the track of `regs`' line, which `lc2` called w8450, (pad
(10484,17994), drawn north to y 17760), and its north end is `eof_w16213` at the pad (10440,16215) (`eof` run
67), with a poly toward `rst_lat`'s unit. Readings: (a) a contact: `eof_w16996` leaves on this metal, which
then is not the line `lc2` called w8450 all the way (two metals end to end somewhere, trap 33; R53); (b) a pass-over: the
metal is another net and the latch's output leaves some other way not yet seen. **Drawn `?C`**: the metal
over the box only and unnamed, the name on the node's diffusion. Nothing rests on it: both latch equations
(`eof_w16889` = NOR(`bc2_w14955`, `eof_w16996`), `eof_w16996` = NOR(`rst_a`, `eof_w17345`, `eof_w16889`)) are
the same either way. Support for (b) (review round 79): the same metal is dark in the same way over the exit
box of `eof_w16560` (y 16500-16537), which has a poly exit of its own; the metal is dark over a box at each
unit along it (y 16240-16277, 16500-16537, 16977-17014, 17457-17492, 17716-17754). Would settle it: following
the thin metal both ways, stretch by stretch (a pink protected strip beside each dark stretch in the clean
shot, trap 27); finding `rst_lat`'s unit's output (probably `eof_w16213`), and what `eof_w16996` drives.

Updated 2026-11-24 (`eof` run 69): the metal's north end is the output of the inverter `eof_w16213` = NOT
`rst_lat` (piece `u16303`, firm), and its south end is `regs`' line, which `lc2` called w8450,: opposite senses of the reset, so
the track is not one metal on one net. The break or the wrong reading is at one of the four box stretches
y 16500-16537, 16977-17014 (this box), 17457-17492, 17716-17754; that is `eof`'s next item.

Updated 2026-11-25 (`eof` run 71, piece `o734`; the block's Ambiguity 226; review round 85): a second,
independent contradiction of the same kind. `eof_w17734` = NOT `rst_lat` (run 70, firm) runs on to the clock
block and is the third input of the gate g5: `ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`), firm as drawn.
With `rst_lat` as named (the reset copy, high only during reset), `eof_w17734` would be high whenever the chip
is not in reset, and `ck_b` would be held low all the time the chip runs. Candidate (a) of
the list above, "the poly that gates the units here is not `rst_lat`" (wrong sense), now explains two wires;
the photos of the thin metal and of this wire show no fault. What would settle it: R56, starting with
`trunks`' 1x line from `bd1`'s inverter 2 to the contact (11288,17517) and `cdp4`'s T2 pad row. See AMB-062.

Updated 2026-11-28 (`bd1` run 5, piece `eol`; review rounds 3-4; R59): `rst_lat` is not a reset copy. Line X's driver
has a second pull-down gated by the inverted latched R0 match, `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`), and `rst_lat` =
NOT `rst_a_n`: high in reset and at every character but the one in which the latched R0 match is high, once per scan
line. So `eof_w16213` = NOT `rst_lat` is not "the reset in the other sense" of the line `lc2` called w8450 but a different signal,
high only in that character outside reset. The two names on one metal are still two nets of different kind, and the
question (one metal with a wrong reading on one of the paths, or two metals parted inside a box) stays open in that
form. R56's first item is answered from the driver's side; its paths are still to be re-read.

Updated 2026-11-29 (`eof` run 72, piece `rl56`; review round 86): R56's first item is done: the line named `rst_lat`
is as drawn from `bd1`'s inverter 2 to `cdp4`'s port (10789,17700), so the north end's name stands on a wire read end
to end. Left for this entry: the line `lc2` called w8450's path from `lc2`'s output box to the pad (10484,17994) and the 38 px of the
thin metal over the latch node's box (y 16977-17015) (R56's other items).

**Adopted 2026-11-30 (`eof` runs 78-79, merged d0c4faa and 36467df; review rounds 93, 94): one metal, and the wrong
far reading was `lc2`'s contact (5622,8910).** Run 78 traced `lc1_w7733`, the data of latch D that makes `lc_step`, to
the output of `lc2`'s latch B and found a contradiction of the trace with itself (the block's Ambiguity 250, proposed
for this register and not entered, because run 79 resolved it first): latch B's data, then the line `lc2` called w8450 = NOT
`lc1_w7170`, was the reset two inverters late and its clear was `rst_c`, so latch D could never change and `lc_step`
and `ral_stb` could never pulse. Run 79 found the reading that was wrong: `lc2`'s metal contact `C 5622,8910` of latch
B's data metal (the thin metal x 5626) on the output box of the inverter NOT `lc1_w7170` (the block's Ambiguity 256).
The box (5608-5640, 8904-8930) is the inverter's buried-contact output box, the build of `lc3_inv`; `lc3`'s two boxes
of that build lie under the same thin metal 428 and 521 px south, the three are the same picture in all four shots
(a bright spot 8 px wide in a dark ring in both metal shots, no hole in the clean shot, a green patch beside an orange
blob in chip 2's stripped shot), `lc3` reads its two without a contact (its review rounds 1 and 5), and contacts on all
three would short `lc1_w7170` to its own inverse. The contact is taken out of `trace/lc2.txt` (commit 4f4b8aa8; the
stretch over the box is `?M`), so the inverter's output is only the ripple counter's clear `lc2_w8907` = NOT `lc1_w7170`
(marked by `lc2`'s `?P`/`?B`, its Ambiguity 11), and the line `lc2` called w8450 has no driver in the left-centre logic.
With that the two ends of this entry's thin metal no longer carry two drivers, and the 38 px over the latch node's box
(y 16977-17015) are drawn `?M`, like the other four boxes on the metal: **latch B's data is `eof_w16213` = NOT
`rst_lat`**, the latched R0 match outside reset, two inverters after `rst_a_n` (`lc1_w7733` = NOT((`eof_w16213` AND
`clk_lc`) OR `lc2_w8215`), marked).

What the adopted reading rests on, and does not (the block's Ambiguities 256, 258; review round 94): (1) "no contact at
(5622,8910)" rests on the build, on `lc3`'s reading of its two boxes and on the impossibility of three contacts on one
metal, not on the signs at the box itself, which are those of traps 26 and 36 (the "no hole" test used a pad on poly
as its control and barely separates a metal-to-diffusion contact, red over green 3-13, from `lc2`'s box, 17-28; chip
2's bright spot is larger and yellower at `lc2`'s box than at `lc3`'s two); (2) the join of latch B's data to
`eof_w16213` is a line of about 16,000 px through `regs`, `bl0`, `busl`, `lc3` and `lc2` with six `?M` stretches (five
on the thin metal x 10484, one over `lc2`'s box) and `lc3`'s two box crossings drawn firm where trap 27 would have
`?M` (R41); the reviewer could not check that the thin metal is continuous over the box at y 16977-17015 or over
`lc2`'s box (the photos do not show it), and the other packages' stretches of the line were not re-read (R56). **So
the join is an assumption, marked `?M`.** What it explains: with it `lc_step` goes low for one clock period per scan
line (from the equations, not simulated), where the reading before could never step. Would settle it: the simulation
(the scan line counter must step once per line), R56's remaining stretches, or another die.

**Re-read 2026-12-01 (`eof` run 84, pieces `m10484`, `m5626`; merged 65b9a6ae; review round 100, no findings that
change a connection): the six stretches are drawn `M`.** The five box crossings of the thin metal x 10477-10491 and
the stretch of the metal x 5618-5634 over `lc2`'s inverter output box were read at their own places by trap 27's
last paragraph; the reading adopted on 2026-11-30 (one metal, no contact on `eof_w16996`'s box or on `lc2`'s box)
stands and no longer rests on uncertain items: `lc2_w8532` = NOT `eof_w16213` is firm. Left: the box under x 5626 is
as wide as the metal, so no line on its centre rows is certainly the metal's own (the block's Ambiguity 279: the
weakest of the six); `lc3`'s two boxes under x 5626 are drawn firm and have had no re-read of their own (R41);
where the latch node `eof_w16996`'s output leaves is still not established; point (1) above (no contact at
(5622,8910), by the build) is as it was.

Status recorded 2026-12-20, as AMB-033 was: the adopted reading no longer rests on any uncertain item, so the entry counts as resolved as read. What the photos cannot exclude is listed above (the box under x 5626, `notes/blocks/eof.md`, Ambiguity 279; `lc3`'s two boxes, R41); where `eof_w16996`'s output leaves was a tracing question, not this entry's (it leaves through `eof_w16889`, whose NOR it feeds). The simulation checks the reading: `PLAN.md`, M5, "Checks from closed entries".

## AMB-061: the dark box in the node's band of the inverters in `bc2`'s rail column (2026-11-24)

From `eof` run 69 (richtw1's session; the block's Ambiguity 220, full text in `notes/blocks/eof.md`; review
round 83). In each of the three inverter units of one build (pieces `u16303`, `ld566` at y +1215, `u15826` at
y -477) a dark box (10620-10650, 16264-16284 in `u16303`) lies in the node's band directly south of the load's
tie box: poly's hue at half of poly's brightness in both metal shots, dark and slightly green in the clean
shot; the band's edge lines run through on both sides. Readings: (a) the uncovered south half of the tie's
buried-contact window, the band one diffusion through it; (b) a poly across the band, a transistor in series
between the node and the load (its gate on its own drain, or `rst_lat` in its own pull-up path). **Working
assumption: (a), drawn so, no `?`.** Either way the three static equations hold (`eof_w16213` = NOT `rst_lat`,
`h_eq_r1_n` = NOT `h_eq_r1`, `cdp4_w10808` = NOT `eof_w15955`); (b) would add a transistor per unit. Would
settle it: a sharper shot; the three copies agree, which only says it is layout.

**Settle by: harmless.** The three equations hold under either reading; (b) would add one transistor per unit.

## AMB-062: what holds `ck_b` low? (2026-11-25)  (resolved 2026-11-29, `eof` run 73: nothing does)

From `eof` run 71 (richtw1's session; the block's Ambiguity 226, local items 224, 225, 227; review round 85).
The gate is firm: g5 of the clock block pulls line B (`ck_b`) down, and its input is the bus piece L6-left,
reached by `eof_w17734`'s poly column x 10889-10907 into the pad (10895,18468). `trunks`' link that put
`rst_ck` on that pad is not there (10 px of open field, x 10870-10878, in both metal shots and the clean shot;
cut in b345eda). So `ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`). The signal's sense is open. Readings:
(a) a reset copy, made in `bc2`'s rail column by a weak-load inverter: needs the column's gate poly (named
`rst_lat`) to be low during reset (believed; the clock notes' old belief that g5 is driven by a reset); (b)
NOT `rst_lat` as named: excluded by function, the clock would not run outside reset; (c) this run's wire or the
cut link is wrong: each local item (no contact at the corner under `cdp4`'s `rd_b0` metal, the gap where the
link was drawn, L6's metal on the pad) was read in three or four shots and by the reviewer. **Working
assumption (a), not traced; the trace draws what is seen, so the extraction gives (b).** Would settle it: R56
(the sense of the column's gate poly); AMB-060 rests on the same question.

Updated 2026-11-28 (`bd1` run 5, piece `eol`; review rounds 3-4; R59): `rst_lat` = NOT `rst_a_n` = `rst_a` OR NOT
`h_eq_r0_q`, high in reset and low once per scan line, in the character of the latched R0 match. **Reading (b) is
no longer excluded by function**: `eof_w17734` = NOT `rst_lat` is high only in that character outside reset, so g5
would hold `ck_b` low for one character per line (believed, not traced: one `ck_b` pulse suppressed per line at the
latched R0 match, which would bear on how the horizontal counter is reset). Reading (a) now needs the column's gate
poly to be some other line than `rst_lat`. The extraction gives (b); no working assumption is kept between them
until R56's paths are re-read. The sense in R0's character rests on whether `h_eq_r0` is high on a match (not
re-read).

Updated 2026-11-29 (`eof` run 72, merged 3cf49cf; pieces `rl56`, `cap5`; review rounds 86-87): R56's first item is
done: the line named `rst_lat` is as drawn from `bd1`'s inverter 2's output contact (13695,15325) through `trunks`' 1x
line and `cdp4`'s pad row to the port (10789,17700), read by the tracer and by the reviewer of round 86. With `bd1`
run 5's NOR the path from `rst_a_n` to the gate poly of `bc2`'s rail column is read end to end, so **reading (b) rests
on a wire read twice and on `bd1` run 5's NOR**: `eof_w17734` = NOT `rst_lat`, `ck_b` = NOR(`ck_clkn`, `ck_g4`,
`eof_w17734`), both firm. Piece `cap5`: g5's input net (the bus piece y 18455-18480) has a second end, a pad
(11852,18467) with a poly into a buried-contact box and a plain diffusion rectangle on it (capacitance; no load, no
driver); a contact of `ck_out`'s bus line L3 on that box, which would have made `ck_b` = NOR(`ck_clkn`, `ck_g4`,
`ck_out`), was drawn for one commit on the branch and refuted (the block's Ambiguity 228; trap 26). Left open: gate
g5 and line B across g6 (AMB-071; the gate row is R62), piece `u17690`'s pad (10439,17734) against `ck_out`'s jog 45 px
north on the same track and its corner (10441,18306) against the ring's corner 25 px south, and `h_eq_r0`'s sense on a
match.

**Resolved 2026-11-29 (`eof` run 73, merged 02dc91e; piece `g56`; review round 88): nothing holds `ck_b` low.** The
clock gate row's g5 and g6 were re-read from the three stripped shots (R62): the contact of line B on the top end of g6's
gate poly (11985,18760), by which g5's output reached `ck_b`, and the wide contact of line A on g6's strip (11968-12028,
18703-18720) are not in the photos: no hole in any of the three stripped shots, where the certain contacts of the same
lines at (12170,18756) and (12235,18711) and of the capacitor's metal at (11940,18947) have one in each; the centre on the
poly end is dim and orange (red 117-139 in chip 2 against 176-220); no ring inside the strip's outline (the block's
Ambiguities 231, 232, read without `?`). Both are removed from `trace/clock.txt` (ec24d72). So `ck_g5` = NOT
`eof_w17734`, `ck_g6` = NOT `ck_g5` (firm), two slow inverters off the phase lines; the lines `ck_b` = NOR(`ck_clkn`,
`ck_g4`, `eof_w17734`) and `ck_a` = NOR(`ck_b`, `ck_g2`, `clk_b`) existed only through their depletion loads and are gone.
None of readings (a)-(c) as posed: the wire and its sense stand, the gate is not on `ck_b`. What remains of the entry is
`h_eq_r0`'s sense on a match, which now bears on when `ck_g6` is high: `ck_g6` leaves east on the bus line y 18455-18480
to an end pad (12733,18467) and a poly column north, believed the horizontal counter's L3 (then an open join, old name `ck_a_u`; `eof`
run 74 is drawing it).

Updated 2026-11-30 (`eof` run 74, piece `l3h`; review round 89, no finding that changes a connection): the wire is
drawn. `ck_g6`'s bus line ends on a pad with a contact (12739,18470); the pad's poly is a column x 12733-12756 north
under 32 metals of the bottom bus field, a row west along y 16952 and a contact pad (12634,16952) on the foot of line
L3 of the horizontal counter's eight rows (firm for the wire as drawn; `mra`'s own line above the foot is Re-read items
R63, R64). So `hc#_nx_g` = NOR(`ck_g6`, `hc#_nx_n`): the horizontal counter's masters are loaded with 0 in the character
after the one in which the latched R0 match is high, outside reset. What was left of this entry, `h_eq_r0`'s sense on a
match (not re-read), now decides in which character `hc` is cleared; AMB-068 (`rst_a_n`'s tie) marks the same line. Two
readings of that wire carry no `?` and are the block's Ambiguities 234 and 235, agreed by the reviewer and recorded here
rather than as entries of their own: no tap at any of the 32 crossings (read as none: no pad, and the chip-1 stripped
shots show no hole where a certain contact of the same poly has one); the pad (12634,16952) is on the metal beside it
(read as yes: a tab at the foot of L3's metal over the contact). The block's 236 and 237 are local.

## AMB-063: `rsel2`'s thin metal x 14347 over two boxes of the write-strobe gate column (2026-11-27)

From `sel`'s re-read R3 (Matt Godbolt; review round 1, the block's Ambiguity 4). The thin metal x 14347 (`rsel2`) is
dark in both metal shots over two framed boxes, (14347, 14984-15020) and (14347, 15116-15148) (chip 1 partly bright
over the second), and was drawn plain `M`; its continuity rests on the clean shot's unbroken protected strip. The
same case as AMB-056 (trap 27). **Adopted: one metal passing over the boxes**, drawn `?M` now, so `rsel2_n` = NOT
`rsel2` goes from firm to "depends" (976 -> 975 firm of 1,434 at that commit); the equation itself is unchanged.
Would settle it: a sharper metal shot; nothing else on the column joins the boxes (R41).

**Settle by: simulate.** A break would cut `rsel2` from `rsel2_n` and the write strobe gate column: writes to R2 would show it.

## AMB-064: the ties of the latch on `bc2`'s W rail (2026-11-27)

From `bc2` runs 7-9 (Matt Godbolt; the block's Ambiguities 12, 14, 15, 16; review rounds 10-15). Three gates under
the centre block's W rail make, as extracted, a latch of the six-input NOR `bc2_w15739`, enabled by `eof_w16040`:
`bc2_w16035` = NOT(`bc2_p16067` OR (`bc2_w15739` AND `eof_w16040`)), `bc2_p16067` = NOT(`bc2_w16035` OR `lc2_w8907`
OR (`eof_w16040` AND `bc2_w15915`)), `bc2_w15915` = NOT `bc2_w15739`. **All three depend on uncertain items**:
(12) the tie of `bc2_w16035`'s load, a framed box (9538-9564, 15992-16020) whose inside cannot be resolved (`?D`,
`?P`, `?B`); (14) the box (9548-9568, 15848-15868) where `bc2_w15915`'s node finger, its load block's stem and a
poly row from the pad (9420,15862) meet: drawn with both joined (the stem makes the block a tied load, the row
takes the output west); if only the stem joins the gate has no exit, if only the row the block is a pull-up gated
by something else; (15) the tie of `bc2_p16067`'s pull-up, a framed box (9532-9562, 16116-16140) under the thin
metal x 9552 ("probably a tie, not provable"; without it the node has a pull-up gated by a net with no driver);
(16) the west pull-down's source (`?D 9438,16096:9462,16108`; review round 15 reads it as joined). **Adopted: as
drawn** (each tie where the build puts it; nothing measured contradicts it). Would settle it: the latch's place in
the chip once its inputs are identified (`eof_w16040`, `lc2_w8907`, `bc2_p15520`, `eof_w16560`), or a sharper shot.

**Settle by: simulate.** The latch on the six-input NOR feeds CUDISP's pipeline; the cursor's timing on a real chip would show a wrong tie.

## AMB-065: `bc2_e15343`'s thin metal x 9552 over boxes and edges, `bc2` to `bc4` (2026-11-27)  (resolved 2026-12-28, `bc4` run 12 and `bc2` run 18: one metal, no contact, drawn `M`)

From `bc2` run 11 (the block's Ambiguity 17: four `?M`) and `bc4` run 2 (its Ambiguity 1: six `?M`; Matt Godbolt).
The cursor-skew decode line `bc2_e15343` (low for R8 bits 7,6 = 0,0) runs on a thin metal x 9552 from the row
y 14785 south past the W rail's gates to its end pad (9554,17518), over three framed boxes and one double edge in
`bc2` and six dark stretches in `bc4` (two of them 41 and 38 px long). For one metal: it keeps its line and width
on both sides of each, no hole lies under any, the clean shot shows pass-overs. Against: the photos cannot show
metal on a step (trap 27). **Adopted: one metal, no contact on the way**, drawn `?M` at each stretch. The reviewers
read the boxes at (9558,15860), (9552,16007) and (9551,17180) as pass-overs, not contacts (trap 27's addition of
2026-11-27). Would settle it: the line's load, which is not found yet (its pad's poly north end (9526-9540,
17466-17482)).

Updated 2026-12-27 (from `bc4` run 12, Tom Seddon, merged d8e71b46; review round 13, at 9f573654: no findings that change a connection). **The six stretches in `bc4` are read and drawn `M`**: at five
the metal's own edge lines run on across what lies beneath; at the sixth, over a box as wide as the metal, the reading rests on chip 1's lines and the clean shot's protected
centre against three uncovered copies (`notes/blocks/bc4.md`, "Run 12"). The line's load is found: `eof_w17427`'s gate (`eof` run 115). Open: `bc2`'s four `?M` alone (`trace/bc2.txt` lines 820-828, over the same builds
608 px north), by which `eof_w17427` is firm but for this input.

**Resolved 2026-12-28** (proposed by `bc2` run 18, merged 9de9f413; review round 26 saw no break and no pad). `bc2`'s four stretches are drawn `M`: both
edge lines (x 9542-9543, x 9564-9565) run across each in both metal shots; at the box as wide as the metal the line at x 9542 is apart from the box's own
at x 9551-9552 and absent from the uncovered mirrored copy; over the upper tie box chip 2 does not show the metal's own lines on the 21 centre rows, and
the reading rests on chip 1 and the clean shot's protected centre (182/171/130 against 79-95 at uncovered copies); no pad, no contact hole
(`notes/blocks/bc2.md`, "Run 18", piece B). `eof_w17427` is firm. Limit that stays: a break confined to a box's outline bar (at most 5-10 rows) is not
excluded by any shot.

## AMB-066: the tie of `bc4_e17127`'s load (2026-11-27)  (resolved 2026-12-26, `bc4` run 9: tied, as drawn)

From `bc4` run 4 (Matt Godbolt; the block's Ambiguity 2; review round 5). `bc4_e17127` = NOR(`bc4_m17062`,
`bc2_e15690`) is the mirror image of the firm `bc4_w17127` about the M rail's line (x 9663.5). Its load's tie is a
framed box (`?D 9766,17160:9790,17190`, `?P 9745,17174:9790,17189`, `?B 9762,17162:9795,17192`) where the mirror
image of the west unit's tie belongs; nothing measured contradicts it (the reviewer: "a buried contact, nothing
against it"); its inside is not read. Without it the load's gate has no connection. **Adopted: tied, as drawn.**
Would settle it: a sharper shot.

**Resolved 2026-12-26** (`bc4` run 9, Tom Seddon, merged 3ad65818; review round 10, at f150a2d4: no findings): read at its own place and drawn firm
(`B 9760,17163:9792,17197`, the tab `P 9745,17174:9786,17189`, the finger `D 9768,17160:9788,17190`). The north band and the west band read as those of
two firm copies of the build in the open (`tc1` `B 7722,3350:7752,3399`, `lc1` `B 4880,7340:4914,7376`) in both metal shots and chip 2's stripped shot;
the twin under the thin metal (`bc4_w17127`'s tie) is tan from the finger through two saddles (113-130 against edges of 46-88) into the centre in chip 1's
clean shot; the reviewer measured the north band at 10.5 px against 9.8 px for the same box's field-facing ring. Not seen: poly through the box's own
band, the standing of every buried contact (`notes/blocks/bc4.md`, "Run 9", "T12: how it was read" and Ambiguity 1).

## AMB-067: `bd2`'s address strobe latch rests on three ties and a pass-over (2026-11-28)

From `bd2` runs 4-5 (Tom Seddon; the block's Ambiguities 16-17 of run 4 and 21-22 of run 5; review rounds 3-4). The
gate group right of `bd2`'s bundle makes the address register's load strobe: `ar_load` = NOT `ar_load_n`,
`ar_load_n` = NOT(`wr_data_e_n` OR (`e_b` AND `wr_addr_sel`)), `wr_data_e_n` = NOT(`ar_load_n` OR (`e_b` AND
`wr_addr_sel_n`)), `wr_addr_sel_n` = NOT `wr_addr_sel`: a D latch of `wr_addr_sel`, open while E is high, the same
form as the write strobe's latch. It rests on: (a) the inverter's tie box (16400-16426, 15860-15892), `?B`, joining
the node's wire, the load poly's arm and the output row; window not resolved; (b) the thin metal x 16270-16284 over
the boxed cells at y 15548-15578 and y 15680-15713, `?M`: `tools/cdp4_candh.py` calls both pad-like; read as no
contact from the clean shot (centre 187/185/129 against holes of 150-181/176-195/101-109 at the metal's two real
contacts), from chip 2's stripped shot (pits at both contacts, none at the boxes) and from the metal's width (not
widened); a contact at either would short the inverter's output to a latch node; (c) run 4's two ties, `?B`:
(16381-16398, 15604-15624), the band of `bd2_x` onto `wr_data_e_n`'s wire, and (16391-16411, 15715-15737), the row
from the pad (16452,15740) onto `ar_load_n`'s arm, each read from a framed box at the end of a poly with no other
driver (both polys followed to all their ends by the tracer and the reviewer). **Adopted: as drawn.** Support: the
function is now the plain one. Would settle it: nothing more in these photos (a sharper shot; the simulation).

History: run 4 (merged cdf4ed2) read the upper gate's stack as gated by `wr_data_sel`, which made the pair a
set/reset latch cleared only by a data write (the address register would then follow the data input latches in
reads); it proposed an entry for that reading, not believed. Run 5 (a5ae9e1) found that run 2 had drawn that band
on into the pad (16274,15873) across 26 px of field (x 16226-16252) and withdrew the join (R57, R58); that question
was answered within the same group of handoffs and is not entered separately.

**Settle by: simulate.** The address register's load strobe: writes through the address register on a real chip would show a wrong reading.

## AMB-068: the hold device of the latch on R0's match (2026-11-28)

From `bd1` run 5 (Tom Seddon; the block's run-5 Ambiguity 1; review rounds 3-4). The latch on R0's match (x 13740-14055,
y 15860-16135) is of `rdp3_lat`'s family: a pass transistor on `ck_out`, an inverter, a second stage (`rst_a_n`'s
driver) and a weak hold device with its gate on `vss` between `h_eq_r0_q` and `rst_a_n`. Its diffusion strip under
the VSS-tied plate (x 13791-13875, y 15967-16023) is seen at both ends (against the storage node's wire in the west;
as a block in the gap east of the rail, (13882-13898, 15992-16008)) and not under the plate (two edge lines and a
brighter band, as in `rdp3_lat`); from the block a narrow diffusion runs north in the gap (x 13889-13897, measured,
firm) to the south-west corner of the contact box of line X's metal (13907-13958, 15892-15945), where one weak line
lies across the neck. **Adopted: strip and neck there** (`?D`), the device tagged `kind=hold`. It does not enter the
equations. Would settle it: the simulation (does the latch hold while `ck_out` is low), not these photos.

Updated 2026-11-30 (`eof` run 74): this number is also cited for "`rst_a_n`'s load tie" (the glossary, the master list,
`eof`'s notes). What marks `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) in the extraction is the tie box that joins the plate
of the latch's load, `bd1_q3`, to `h_eq_r0_q_n` (`@alias h_eq_r0_q_n bd1_q3`; `tools/unsure.py --equations rst_a_n`:
without the uncertain items the NOR reads NOR(`bd1_q3`, `rst_a`)), an item of the same latch; the hold device above
does not enter the equations. That tie now also marks the horizontal counter's clear: `ck_g6` = NOT `rst_lat` =
`rst_a_n` buffered, on line L3 of `hc`'s eight rows (the wire from `rst_a_n` to L3's foot is firm).

**Settle by: new evidence.** The same question as AMB-002 for this latch's hold device: whether it holds while `ck_out` is low cannot be seen by a program at the chip's clock rate.

## AMB-069: `tl1_w5978`'s thin metal over the tie of `clk_tl`'s load (2026-11-29)

From `tl1` run 6 (Tom Seddon; the block's Ambiguities, "Run 6"; review round 6, no findings), with run 7. The thin metal
x 2690-2703 that carries the MA force line from the pad (2697,7780) south passes over the tie of the load of `tla`'s
inverter that makes `clk_tl` at y 7889-7945, where it is dark for 22 and 18 px in the two metal shots and greenish
under it in the clean shot, with no ring, no centre and no widening (trap 27). Readings: (a) one metal, dark over the
box; (b) a contact onto the output of `tla`'s inverter (`clk_tl`). Against (b): no ring, no bright centre, no pad, the
metal's edges straight; (b) would join the reset copy to a clock line. **Adopted: (a), drawn `?M`**; the names are
gathered by `@alias` lines in `trace/tl1.txt` (`@alias rst_ma tl1_w5978` since the refresh of 2026-11-29). Rests on it (run 7):
it is the only uncertain item between `rst_ma` = NOT `rst_n` and the clear of `tl1`'s latch that gates R5's match:
`tl1_w6022` = NOT(`rst_ma` OR `ck_out` AND `tl1_w5706` OR `tl1_w5841`) is marked by it alone (the fourteen MA
stages are firm on the net's other side). Would settle it: a third chip's metal shot; the simulation (does the latch
clear in reset).

**Settle by: simulate.** Not by the clear in reset: on a BBC Micro the CRTC's RESET (pin 2) is tied high, so no program there can reset it (user, 2026-12-20). What a program can test is reading (b) outside reset: it joins `clk_tl` to `rst_ma`, which is held low there, and the simulation says whether that breaks the logic `clk_tl` clocks visibly. If it does not, the label becomes **new evidence** (a rig that drives RESET).

## AMB-070: the south end of the MA force line (2026-11-29)

From `tl1` run 8 (Tom Seddon; the block's Ambiguities, "Run 8"; review round 8). The thin metal of `rst_ma` = NOT
`rst_n` ends at (2699,18731) over the south edge of copy m13's output poly row (x 2556-2776, y 18713-18736), bare
ground south of it to the L-shaped rail's arm at y 18777. Is the end a contact onto that poly? For: the metal ends
exactly on the row, and chip 2's stripped shot has a bright yellow-green oval under the end (x 2695-2706,
y 18716-18731; its west third as pale as a pad's centre) that the plain crossings of the same row in copies m12 and
m11 do not have. Against: both stripped shots of chip 1 show protected poly without a hole there, exactly as at those
crossings (where the line's known pads have a hole); both metal shots show the end like a crossing (no ring, no
widening); the master ends the same way (`ral`'s `rst_cnt` stops over copy s4's output poly at about (16246,4353), no
pad, no oval: the reviewer's control); the line's ghost in chip 2's stripped shot is green for 45 px north of the row
too; and a contact would tie the reset copy's wide inverter to MA13's latch output and hold MA13's driver input low
outside reset. **Adopted: a stub with no contact**, as drawn. The line's last 30 px (y 18702-18731) are not seen to be
one metal with the rest. If it were a contact, the join at stake is `rst_ma` with copy m13's output
(`trace/mal.txt`). Would settle it: a third die.

**Settle by: simulate.** A contact would hold MA13's driver input low outside reset.

## AMB-071: line B (`ck_b`) across gate g6 of the clock block (2026-11-29)  (resolved 2026-11-29, `eof` run 73: reading (a))

From `eof` run 72 (richtw1's session; the block's Ambiguity 230, full text in `notes/blocks/eof.md`; looked at, not
drawn). `clock` drew line B as one metal `M 11105,18745:13010,18768`. Along it at g6: bright from the west to x 11968;
a ring x 11972-11998 with an orange centre on the top of g6's gate poly (`clock`'s contact (11985,18760), by which g5's
output reaches line B); then 35 px without metal brightness in either chip (x 11990-12025); a bright patch x 12026-12040
with a green hole in the clean shot over the buried-contact box of g6's load (12001-12040, 18738-18770); 11 px of dark;
line B on east. In the clean shot between ring and patch an olive strip between dark lines, the look of a gap between
two metals (tracing guide, trap 2). Readings: (a) one line, dark over g6's output strip and tie as it is dark for
30-58 px over every gate of the row, the green hole the tie box's bare floor under the metal (trap 26; as at the box of
the block's Ambiguity 228), as drawn; (b) two metals, the west one ending on g6's gate contact: then g5's output would
not be on `ck_b` at all (AMB-062 would fall away), and the east piece would need an end of its own. **Working
assumption (a)**, as drawn, no `?`; the olive strip is what (a) does not explain. Would settle it: the gate row g1-g6
re-read from the stripped shots (R62; `eof` run 73 claimed 2026-11-29).

**Resolved 2026-11-29 (`eof` run 73, merged 02dc91e; piece `g56`; review round 88): reading (a), one metal with no
contact, and without consequence for any net.** The olive strip and the missing brightness are what line B shows over
the tie boxes of g1 and g5 too, and the line's two edge lines cross the stretch in both metal shots; the bright patch east
of it is not a pad (the line's ordinary height, no hole in two of the three stripped shots). The contact on g6's gate poly
that reading (b) ended the west piece on is not there (AMB-062's resolution), so (b) would leave two free ends. Drawn plain
`M`, as `clock` has it over the boxes of g1-g5 (the block's Ambiguities 230, 231, 233).

## AMB-072: the left-centre strip's thin metals x 5967-5981 (`tl4_w4068`) and x 5756 (`clk_w`) over tie boxes (2026-11-30)  (resolved as read 2026-12-01, `eof` runs 84-85: both parts drawn `M`)

From `eof` runs 77 and 80 (richtw1's session; the block's Ambiguities 248 and 263; review rounds 92, 95; with `lc2`'s
Ambiguity 6 and Re-read item R41). Two thin metals of the left-centre strip are read as one metal each over boxes
where neither metal shot shows them (trap 27).

- **x 5967-5981, from the inverter below latch C to the top-left logic**: five stretches over tie boxes, `lc2`'s three
  (y 8097-8136, 8727-8759, 8833-8872) and two in `lc1`'s cluster E drawn `?M` by `eof` run 77 (y 7705-7750 over gate
  E1's load tie, y 7986-8022 over the tie of latch D's upper unit). On it rests `tl4_w4068` = NOT `lc2_w8822`, and so the
  enables of `tl4`'s latch and `tl5`'s latch b, the data of `tl1`'s third latch and one input of `rcs_bc3460`. For one
  metal: one track, the same x and width on both sides of each stretch, no pad, widening or hole at any would-be end;
  a cut would leave the net without a driver and the inverter without a load; a contact would put it on a node of
  latch D or on gate E1's output. Against: at y 7986-8022 neither chip passes the metal test for 35 px, and the 20 px
  that are not dark read orange (as open poly does), not yellow (the reviewer read it as an ordinary 12 px edge bar
  with the metal's west strip bright beside it; the tracer kept `?M`). With a known driver and known loads this is the
  best-constrained case of R41.
- **x 5756, from the cell row by the CUDISP pad to the NOR that drives `ral_stb`**: `lc2`'s four `?M` stretches. On it
  rests that the NOR's second input is `clk_w` (the CLK pin through two inverters, `eof` run 80), and so that
  `ral_stb` can be high only while CLK is low; `lc3`'s, `busl`'s and `bl0`'s parts of the wire were not re-read by
  run 80.

**Adopted: one metal each, drawn `?M`** (the names gathered by `@alias`). Would settle it: the simulation (`tl4_w4068`
must be the late inverse of `lc_step`; the RA latches must open once per scan line), or another die.

**First part re-read 2026-12-01 (`eof` run 84, piece `m5974`; merged 65b9a6ae; review round 100, no findings that
change a connection): x 5967-5981 is one metal, without a contact or a pad, across its five box crossings, drawn
`M` at all five** (`trace/eof.txt` two, `trace/lc2.txt` three). `tl4_w4068` = NOT `lc2_w8822` still depends on an
uncertain item, now only the `?` tie of its driver's load (`lc2`'s copy of `tl5_inv`; AMB-026). Left of this part:
at gate E1's tie box (y 7705-7750) the box is as wide as the metal and no line on its centre rows is certainly the
metal's own (the block's Ambiguity 276); on the 14 px bars at (5974, 8010-8018) and (5974, 8746-8756) both metal
shots are black and the reading rests on the margin lines of the two fringed stripped shots (trap 27 (f)).
**Second part (x 5756, `clk_w`): unchanged, open** (`lc2`'s four `?M`; long stretches, one 5 px off its line inside
latch B).

**Second part re-read 2026-12-01 (`eof` run 85, piece `m5756`; merged d5ab46cd; review round 102, no findings that
change a connection): x 5756 is one metal, without a contact or a pad, through `lc2`'s four stretches, drawn `M`
at all four.** The remark "5 px west of its line inside latch B" was the bright part of the body, which lies half
over lengthwise edges; the edge lines stay at x 5745 and x 5768. Neither metal shot shows the body for 14 px or more
at eleven places (latch B's two tie boxes and inverter box, the gate column's upper load tie, the gate rows' edges).
Left of this part: at `tl1_ua`'s tie box (y 8366-8392) the box is as wide as the metal and no line on its rows is
certainly the metal's own (the block's Ambiguity 280); at the upper load's tie box (y 8943-8974) chip 2's stripped
shot is blue-green at the centre, read as a fringe, and the clean shot's protected strip is not evidence there
(Ambiguity 281). `lc3`'s, `busl`'s and `bl0`'s parts of the wire are drawn without an uncertain item and were not
re-read. With this both parts of this entry are re-read: answered as far as these photos go. What stays is what
the photos cannot exclude: a break inside a box's own outline bar at the boxes of the block's Ambiguities 276,
280 and 282.

Status recorded 2026-12-20, as AMB-033 was: both parts were re-read and drawn as plain metal; no equation rests on an uncertain item of this entry. What the photos cannot exclude (a break inside a box's own outline bar, `notes/blocks/eof.md`, Ambiguities 276, 280, 282) is as above; the simulation checks the reading (`PLAN.md`, M5, "Checks from closed entries").

## AMB-073: the two large diffusions on the inputs of the unit that drives the 4-bit counter's line L3 (2026-11-30)

From `eof` run 76 (richtw1's session; the block's Ambiguity 242; review round 91). The unit at the head of the
mid-right array (x 12560-12990, y 6850-7120) is two inverters, `wl_h0_n` = NOT `wl_h0` and `hsw_l3` = NOT `wl_h0_n`
(firm). Each inverter's input carries a large diffusion (x 12094-12525; y 6851-6932 on `wl_h0`, y 6999-7085 on
`wl_h0_n`) joined to its net by a tail and a buried contact, with no gate on it and no contact under the two rails
that cross it. Readings: (a) capacitors: the unit is a delay of two slowed stages (believed; not simulated); (b) a connection not seen under the rails (a contact to a rail would
tie the node to a supply; a gate would make a device). **Adopted: (a)**, drawn as geometry (diffusion on the two
nets, no device). It changes no equation. For the simulation (M5, M7) the two nodes would have to be marked slow
(compare the plain diffusion on the input of the clock gate g5, `eof` run 72, piece `cap5`). Would settle it: nothing in these photos beyond what
was read; what `wl_h0` is (its driver is not drawn) would say whether a delay is wanted there.

**Settle by: harmless.** As capacitors the diffusions change no equation; the simulation marks the two nodes slow.

## AMB-074: the tie of load 2 in the counter bit cell (`_q_n`), all 28 copies (2026-12-01)

From `mra` run 6 (an agent-invoked run on Claude Fable 5.2; `notes/blocks/mra.md`, "Run 6", F5; review round 3). At
the master row r5, load 2 (12300-12330 x 10270-10310): the load's gate is tied to its output either (a) by a contact
window at the notch (12313-12325 x 10289-10298) on the output bar's north end, or (b) by the plate's stub (y
10276-10288, west to x 12311) ending on the east ring of the g1 poly's buried-contact box under line A. The re-read
did not decide between them. **Both put the gate on `_q_n`**, so the net is the same either way; what is open is the
geometry of the tie. Drawn `?B 12306,10301:12324,10332` (unchanged). `_q_n` = NOT `_q` and `_q_buf` are marked by
this item alone in the 19 copies of `mra` and the 9 of `ur`. Would settle it: a copy of the corner in the open
without line A over it (none of the 28 is; `sl0` lies under a wide metal), or the same build of load elsewhere on
the die (`tools/findcell.py`).

2026-12-12, `mra` run 13: `tools/findcell.py` over the whole die in the clean shot, eight orientations, finds the 28 known copies
(0.85-1.00) and nothing else over 0.61: no other load of this build exists. With no copy of the corner in the open either, the
photos at hand cannot settle it; the `?B` is now `?B 12306,10279:12324,10300`, on the corner both readings name (the plate is drawn
to its outline: channel from x 12326). A lead from the run's reviewer, which proves nothing: at `ur`'s `sl0`, under the foot of
`ur`'s VCC rail, the notch's centre reads as field under metal (dim pink) in the clean shot, which speaks for reading (b),
the stub's end on the g1 box's ring. Would settle it, now: a sharper stripped shot only.

**Settle by: harmless.** Both readings put the load's gate on `_q_n`: the net is the same.

## AMB-075: `tc2_sr_s`, the HSYNC latch's set line: the output of R10's bit 6, or the R2 match (2026-12-07)  (resolved 2026-12-17, `cdp2`: the R2 match; marked by two `?M`)

From `eof` run 123 (Matt Godbolt's session; the block's Ambiguity 356; review round 145). `cdp2`'s thin metal
x 8336 joins three things. North: the pad (8332,6954), and by `eof` run 123's poly row and metal the set input
`tc2_sr_s` of the latch `tc2_sr` (firm geometry, reviewed). In `cdp2`'s row C, slice 1: the slice's output
`r10_b6_q`, by the cell's long contact at (8337,7698). South: by a stretch y 7814-7990 that no package draws
(continuous, no contact, in both chips: `follow.py 8337 7740 S`, `tl5_tracks.py v 8337 7745 7985`, review round
145), `bw`'s pad (8340,8010), the west end of `h_eq_r2`'s line. A register bit's inverter and a comparator's NOR
cannot drive one wire. The photos show slice 1 like the other six (`tools/eof_cellcmp.py`), and the reviewer
found no pits in any of the seven boxes in the clean shot (least luminance 115-131) where the cell's three
certain diffusion contacts have them in 18 of 21 copies (40-98): the contact may be in none of them (Re-read
item R70). **Working assumption, not adopted in the trace** (the data sheet: HSYNC starts at the R2 match; the
clear is `hsw_eq_r3`, `eof` run 124): no contact in slice 1, `tc2_sr_s` = `h_eq_r2`. As drawn, the extraction
has `tc2_sr_s` = NOT `r10_b6_n2` (`@alias tc2_sr_s r10_b6_q`), and the stretch y 7814-7990 is left
undrawn so that `h_eq_r2`'s firm equation is not joined to the bit's: **do not build on `tc2_sr_s`'s
equation**. To adopt the assumption (`cdp2`'s edit): give row C's slice 1 a copy of `cdp2_lat` without
`C 9508,6222` (or mark it `?C` there), add `M 8338,7810 y7992 w=12`, and replace the alias by
`@alias h_eq_r2 tc2_sr_s`. Would settle it: a sharper photo of (8337,7698); the simulation; where `cdp2`'s poly
line L2 (port (7990,7513)) takes the bit's output.

**Resolved 2026-12-17** (`cdp2`, Matt Godbolt, merged f23f9ed; R70 done). There is no contact at (8337,7698), nor in the other
eleven copies: smooth diffusion in the clean shot where the cell's certain contacts have pits or a hole, and the metal is not
widened. The contact is out of the cell, `M 8338,7810 y8010 w=14` is drawn, and the alias is `@alias h_eq_r2 tc2_sr_s`: **the HSYNC
latch's set line is the R2 match**, the working assumption above. The join is still marked, by `cdp2`'s older `?M` stretches
(8336, 7096-7150) and (8336, 7268-7326), read as continuous.

## AMB-076: is the diffusion (9036-9250, 16781-16996) joined to `eof_w16674`'s box? (2026-12-17)

From `bc2` run 13 (Matt Godbolt; the block's Ambiguity 10; piece `cap16b`). A large diffusion rectangle without a
transistor lies beside the box of `eof_w16674` (9254-9299, 16908-16953). **Read as joined, drawn `?D`**: then it only
loads the node (capacitance), as the rectangles on `rw_b`, `rs_b` and `cs_b` do. Other reading: a separate diffusion
with no use. No equation rests on it. Would settle it: a sharper shot of the 4 px between the two.

**Settle by: harmless.** No equation rests on it.

## AMB-077: how test devices that the extractor has no kind for are represented (2026-12-22)

From `teststr` runs 1 and 3 (Tom Seddon; the block's Ambiguities 1 and 7). What the photos show is not in doubt, and none of it is
joined to the circuit. (a) **The thick-oxide device S** (15991-16473 x 2818-2957) is a poly plate over two active areas with 18 px of
field between; the extractor wants diffusion at both ends of a channel. Drawn: a bridging diffusion rectangle
(16356-16384 x 2890-2943) over the field with `A ... kind=field`, which gives one transistor marked thick-oxide. The alternative is no
device: delete the rectangle and the `A` line and cut the two `D` polygons back to x 16343 and x 16397. (Device A, a metal gate over
field, has no transistor either way.) (b) **The poly figure 5** (14412-14575 x 2439-2640) lies on one active area on every side: a
capacitor, which the extraction reports as a gate with one terminal. Drawn: the active area in seven pieces that stop at the poly. If
the visual 6845 wants it whole, the format needs a kind for a capacitor. **Adopted as drawn** until the visual 6845 (M7) needs otherwise.

**Settle by: harmless.** The structures are joined to nothing; how they are drawn is a choice for the visual 6845, not a reading.

## AMB-078: layers under the alignment marks and the test figures that the photos do not class (2026-12-22)

From `teststr` runs 2 and 3 (Tom Seddon; the block's Ambiguities 3-5 and 8). (a) Under each corner mark's metal L, a nested L, poly or
active area, with an L that has a contact's floor inside it. (b) Square 2's metal square stands on a floor mottled like a contact's,
with no active area or poly seen under it. (c) Square 4 has an outline 14 px inside its active area's, poly-coloured in chip 2's two
shots and not in chip 1's metal shot; the ring between the two outlines reads as active area in chip 1 and as field in chip 2's stripped
shot. (d) The outline of a figure 9 under the plate's metal (14217-14372 x 2443-2640), the same ground inside and out. **Drawn**: the
metal alone in (a), (b) and (d); in (c) the ring as one `?D` path. Would settle it: another photograph.

**Settle by: harmless.** All of it is floating and joined to nothing.

## AMB-079: the bands under the VSS ring's outer edge, round the whole die (2026-12-22)

From `teststr` run 4 (Tom Seddon; the block's Ambiguities 9 and 10). The ring's metal runs on to y 174, x 173, y 20815, x 19633 (traced), and from
the line Lm (y 216, x 212, y 20773, x 19585) outwards it lies on an active area in a contact window. Not certain: (a) the band 41-44 px
wide inside that has the clean shot's colour of poly under metal and is orange in chip 2's stripped shot. **Drawn `?P`**, floating,
clear of the active area (`teststr_edge_poly`); the other reading is a second kind of oxide. (b) Whether that poly meets the active
area or lies over its edge. (c) Whether the window and the active area (`?D`, `vss`) run on under the metal's last 20 px. The scribe
lane beyond is not drawn. Would settle it: another photograph.

**Settle by: harmless.** The active area is `vss` in every reading and the poly band joins nothing.

## AMB-080: comparator D's exit, the buried contact (14310-14346, 9520-9558) (2026-12-22)

From `rdp2` run 3 (Tom Seddon; AMB-1 in the block's notes since 2026-11-15, drawn firm until now, **drawn `?B`** in `trace/rdp2.txt`). It
decides whether `h_eq_r0half`'s NOR strip (the horizontal counter against R0 shifted one bit) is on the wire to bundle track L0, and so on
the latch in `bd1`'s column.

- **A (adopted)**: a buried contact, the poly row y 9523-9541 entering from the west. Poly's colour runs from the row into the box on the rows
  y 9526-9531 in five shots; the row's edge lines run on as the box's outlines; field north and east of the box, no other poly near; south of
  its centre the box reads as comparator C's exit box does. Without it the strip has a load and no user, and the latch no driver.
- **B**: the row ends 4-7 px short of the box. On the rows y 9534-9545 the sliver between the row's end and the box is neutral or green in both
  chip-1 stripped shots, which comparator C's certain entry does not show; the overlap inside the box is not seen.

Tracer and reviewer both read it at 1 px in five shots; these photographs do not settle it.

**Settle by: simulate.** Without the join the half-line match would never reach its latch, which would show in the vertical sync of an interlaced picture.

## AMB-081: `inrow` gate 0, does the pull-down's drain enter the load's tie box? (13836-13846, 18352-18396) (2026-12-24)

From `pads` run 2 (Matt Godbolt; `notes/blocks/pads.md`, piece 4; it takes the place of re-read item R92). The band lies between the drain
strip (x 13822-13834) and the box `B 13838,18356:13878,18400`, and is **drawn `?D 13831,18356:13848,18400`**. It alone marks `rst_ck` = NOT `rst_a_n`.

- **A (adopted)**: the drain enters the box: the band is the box's ring, and `rst_ck` = NOT `rst_a_n`.
- **B**: it does not: the load's gate and the output poly lie on no diffusion and `rst_ck` has no driver.

One dark band of 10-12 px on every row in the two chip-2 shots and chip 1's metal shot, no ground colour in it, in line with the strip's edge
above and below the box. A ring where a diffusion enters looks so, and so does a box beside another feature's edge (traps 24, 42, 46). The
clean shot is dark over the box. Review round 1 could not decide it either ("leans joined, `?D` is right"). Would settle it: a sharper
stripped shot, or a copy of the build under a thin metal (`tools/findcell.py` with 13722,18262:13890,18508: not tried).

**Settle by: harmless.** Reading B is not a circuit, and every load on `rst_ck` already assumes A.

## AMB-082: `bc1_dec10_n`'s thin metal x 8788-8802 over the output boxes of column B's units U, V, W, X, Y: contact or pass-over? (2026-12-27)

From `eof` run 127 (2026-12-09; the block's Ambiguity 360, which has the numbers), mentioned until now only in AMB-050. Entered by the handoff pass of 2026-12-27 because the Fable check of AMB-050's
closure asked for it: no later run touched it, and one of its readings changes a connection. The metal is drawn plain and without a contact.

- **A (adopted)**: it passes over all five boxes (`lc3_w9947`, `eof_w15127`, `eof_w15300`, `bc2_p15520` and `eof_w16000`'s units) with no contact. Chip 1's two stripped shots have no hole at X's box, the metal is
  not widened at any of them, and U's box, the same picture in chip 1, is solid in chip 2's stripped shot.
- **B**: there is a contact at X's box (8790,15520), which has a contact's look in both metal shots (a bright centre in a dark frame) and is green at the centre in chip 2's stripped shot. It would short the decode
  line `bc1_dec10_n` = NAND(`r8_b4_q`, `r8_b5_q_n`) to `bc2_p15520` = NOT `eof_w15300`.

No copy of the units' output box free of metal has been compared: none stands in column B, and column A's were not looked at. `inv17`'s output metal (x 8789-8803) over three boxes further south is the same question with
more evidence for no contact (the block's Ambiguity 361). Would settle it in the photographs: such a copy (`tools/findcell.py`), or another die.

**Settle by: simulate.** With the short, DISPTMG's skew of one character (R8 bits 5,4 = 0,1) and the logic on `bc2_p15520` would misbehave, which a program can see.

## AMB-083: two darker stripes across the hold device's channel band in the latch on R0's match, (13832-13854, 15990-16008) (2026-12-30)

From `bd1` run 8 (Matt Godbolt's checkout; `notes/blocks/bd1.md`, "Run 8", Ambiguity 1, which has the numbers; review round 7). Under the ground rail chip 1's clean shot has two stripes about 6 px wide down the
band, at x 13832-13838 and x 13850-13854 (125/92/50 and 132/102/63 in a band of 196-240 red); chip 1's fringed stripped shot has a yellow-green patch at x 13840-13850, and chip 2's stripped shot is near neutral
there. Neither metal shot has a ring, and the strip's two edge lines run unbroken across. The strip is the hold device of AMB-068, drawn `?D 13780,15990:13886,16010`.

- **A (adopted)**: the strip is whole and the stripes are something in the photographs only.
- **B**: a contact from the rail onto the plate. No connection changes: the plate is on `vss` already through (13870,15900). A contact over a channel, with no ring in the metal.
- **C**: the strip is two diffusions with 16 px between them. Then there is no hold device, and the latch on R0's match does not hold while `ck_out` is low.

The reviewer read neither a contact nor a break.

**Settle by: new evidence.** B changes nothing, and C is AMB-068's question (is there a device that holds `h_eq_r0_q`): a stripped shot of another die would show the strip. `bd1` run 8 proposed the simulation or a better photograph; the handoff pass
of 2027-01-01 keeps the label AMB-068 has, whose reason applies here too: at the chip's clock rate no program sees whether the latch holds.
