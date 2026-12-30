# Clock block (9450-13100 x 18550-19950)

## Status

(Rewritten at every run; run 7, 2026-12-30 19:55 +0000.) `trace/clock.txt`: 48 transistors in four groups (gate row, wiring region,
driver logic, output stage), first read on 2026-11-14/15 mostly from the metal shot. **All four groups are re-read from the
stripped shots and reviewed** (R62: runs 1-4). Every contact has its hole and no crossing has one; no `?` item is left in the file.
The two-phase generator: `ck_a_pu` = NOR(`ck_g2`, `clk_b`), `ck_clkn` = NOT `clk_b`, `ck_b_pu` = NOR(`ck_clkn`, `ck_g4`), each
phase a pull-up of two channels on one gate (441/24 and 89/40, a field island between: AMB-007) with two pull-downs. The main
clock buffer: `ck_t` = NOT `clk`, `ck_n2` = NOT `ck_t`, `ck_ga` = NOT `ck_n2`, and `ck_out` pulled up by `ck_ga` and down by
`ck_n2`, so `ck_out` = NOT CLK. The three inverters' loads are each tied to their output by a buried-contact box at one end of
the gate poly, and `ck_ga` has a load of its own (run 4). The package extracted alone reports two errors, "no metal over it",
for the contacts (12690,19183) and (12690,19337): their metal is `padring`'s leg (piece `vcce`), and the full extraction has none.
Run 5: re-read item R11, the five contacts that two metal items touch: as drawn.
**Run 6 (2026-12-28): re-read item R21** ("Run 6" below): every drawn poly that shows in the open or in a gap between two
metals is poly in both metal shots (406 pieces read, `tools/clock_r21.py gaps`; the joining bands that lie under metal are poly
in the clean shot), and each of the eighteen buried-contact boxes (twelve drawn, six cell copies) is a framed box at a poly's end
in the chip-2 shots, none of them bare diffusion. No connection changed; review round 8 moved three things, geometry only: g5's
copy 4 px east, the lower edge of the pad joining s1 and s2, and the feet of s1 and s2.
**Run 7 (2026-12-30): re-read item R19** ("Run 7" below): every open area of the block scanned with every file loaded for
diffusion that no file draws, by the votes of four shots (`tools/clock_r19.py`; chip 2's stripped shot alone is no test in this
band). **Nothing is undrawn**: no group at three votes holds more than a residue patch on plain ground, and the sixty groups at
two votes are plain khaki ground in every shot, each beside a drawn diffusion that is green in the clean shot. No drawn open
diffusion reads as ground either. Two shapes added, geometry only: the lands round the VCC contacts of islands T1 and T2. The two
long metals east of x 12900 (`clk_b`, `clk`) are re-read: no contact, pad, arm or break on either.


## Not done

Nothing undrawn and no `?` item; nothing of re-read items R11 (run 5), R19 (run 7), R21 (run 6) or R62 (runs 1-4) is left in this file. What
is left is not decidable from these photos, or geometry only:

1. Not decidable: whether the phase pull-ups' second channels (89/40) are depletion devices (AMB-007), and the implant of any
   load: the photos do not show it.
2. Output stage: the tie of the `ck_n2` load (GC's box against the tail, (10150-10178, 19445-19468)) is drawn firm on the clean
   shot and chip 2's stripped shot and on the tail's edge lines; the metal shots do not decide it ("Run 4", Ambiguities 1; the
   reviewer of round 6 re-measured it and agreed). Geometry only: the big devices are one diffusion rectangle per group and one
   contact rectangle per column (the single rings were not drawn); the gate bar of group A and the fingers' feet to about 3 px.
3. Driver logic, geometry only: the VSS columns between b1 and b2 (and the mirror) run on north of the rail to y ~19355, drawn to
   the rail's edge y 19368; the gate node's column south of y 19505 is x 11289-11298, drawn to 11312; the green strips in the clean
   shot under the VSS rail in the three field gaps (x 11038-11054, 11459-11470, 11827-11843) are read as field between two
   diffusion edges, not as contacts ("Run 3").
4. Gate row, geometry only (no net differs): g6's tie box and strip (`eof`'s Ambiguity 233; the strip's lower end y about 18727,
   drawn to 18738; run 6: the framed box is x 12024-12048, y 18744-18766, between the neck x 12010-12022 and the arm, where
   one box x 12001-12040 with a poly over the neck is drawn; the strip's south-east corner is cut off by a line x 12024-12030
   on y 18728-18746, drawn square to x 12033, and the output's piece below it likewise to x 12033; the arm ends at y ~18766,
   drawn 18770); the VCC band's south edge line is y 18672-18676 (drawn 18668). Not
   seen directly by anyone: the plate's poly entering each tie box of g1-g4 (under and between lines A and B; the reviewer
   found no field colour between g1's plate and its box at 1 px in the clean shot; run 6: in the gap between lines A and B both
   chip-2 shots have one heavy line and no ground between each plate and its box).
5. Wiring region, geometry only: T2's strip's south edge line is y 19370-19372 at x 12700 (drawn 19365), a few px. (Run 7 drew
   the lands of T1's and T2's contacts and re-read the two long metals east of x 12900: nothing of either is left.)
6. Driver logic, geometry only, measured in run 7 and not redrawn (no net differs): the right half's gate-node column at y 19535
   is bright on x 11580-11586 between dark bands x 11564-11578 and 11588-11590 (drawn x 11571-11590), with 9 px of ground
   (x 11554-11562) between it and strip S's edge line; the bar joining a and c2 has its north edge line at y 19872-19880
   (drawn from y 19888).

## Summary

`trace/clock.txt` holds 45 transistors (the "335 transistors" this line gave until 2026-12-22 was the whole
trace of 2026-11-15); what is re-read and what is not is in Status above.

The block makes three clocks from the CLK pin:

| Net | What it is | Made by |
|---|---|---|
| `ck_out` | NOT CLK, heavily buffered | three-stage buffer in the two big arrays, fed straight from the pin node |
| `ck_a` | high only while CLK is low | left half of the driver logic: NOR(`ck_g2`, `clk_b`) |
| `ck_b` | high only while CLK is high | right half: NOR(`ck_g4`, `ck_clkn`) |

`ck_a` and `ck_b` are a two-phase non-overlapping pair: `ck_g2` is `ck_b` delayed by
two inverters and `ck_g4` is `ck_a` delayed by two inverters (gate row g1-g4), so
each phase waits for the other to have fallen. `ck_clkn` = NOT `clk_b` is made by an
inverter in the middle of the driver logic; `clk_b` is CLK through the two-stage
input buffer.

Two small inverters in the gate row also sit on the phase lines: g6 pulls line A
(`ck_a`) down when `ck_b` is high, and g5 pulls line B (`ck_b`) down when a third
signal, `rst_ck`, is high. Their depletion loads can pull a phase fully to VCC,
which a source-follower pull-up cannot.

**Correction (2026-11-15, from the trunks block, checked at 6x).** An earlier version
of this note said `rst_ck` was `ck_a` itself, joined by a link at y 18345. That link
does not exist: the line at y 18335-18358 is `ck_out` and neither contact is there.
`rst_ck` is the output of the lone inverter at the left end of the input buffer row
(`rst_ck`), whose input comes down from the core (followed back to about
(13565,15275); its source is not yet found). So `ck_b` is also held low whenever that
core signal is low, and the same inverted signal is distributed along the bottom
bus field and up the left bus field. What it is remains open; see
`notes/blocks/trunks.md`.

Where the clocks go (`notes/blocks/trunks.md` has the routes): `ck_a` and `ck_b` run
right along the gate row and turn up into the core at x 13090 and x 13010; `ck_a`
runs up the right edge of the mid-right array with a tap per row. `ck_out` leaves the
clock block four ways.

## Gate row (11150-12150 x 18600-19000): traced

Six inverters. Loads on the VCC band along the top, pull-downs under the VSS rail at
y 18795-18848. (Re-read 2026-12-22, "Run 1" below: the tall-load cell's tie box is 26 px wide, not 48, and
the short-load cell's pull-down runs on 28 px south of the rail: W about 72, against about 46 for the tall-load cell.) Two metal lines cross the loads: line A (y 18700-18722) and line B
(y 18745-18768).

| Gate | Input | Output | Notes |
|---|---|---|---|
| g5 | `rst_ck`: poly from a bus line at y 18455-18480 above the VCC band, which leaves left (not followed) | line B (`ck_b`) | tall weak load; output also tapped to a plain diffusion rectangle at 11728-11897 x 18975-19150 (added capacitance) |
| g6 | line B | line A (`ck_a`) | strong load (W/L about 68/26); output also goes up in poly at x 12098-12125 to a bus line at y 18455-18480 that leaves right (not followed) |
| g1, g2 | line B | `ck_g1`, `ck_g2` | so `ck_g2` = line B re-buffered |
| g3, g4 | line A | `ck_g3`, `ck_g4` | so `ck_g4` = line A re-buffered |

`rst_ck` is not `ck_a` (see the correction in the summary): g5's input is the output
of input-row gate 0. Lines A and B also continue right
along the row to x 13010 / 13090, where they turn up into the core (not followed).

## Wiring region (11950-12900 x 18850-19950): traced

Seven nets go down on vertical metals and enter the driver logic in metal at
x about 12000, each crossing the VCC metal at x 12088-12140 on a poly bar:

| Enters at y | Net | Via |
|---|---|---|
| 19254 | line B | V1 (x 12165-12190) |
| 19294 | line A | V2 (x 12208-12232) |
| 19490 | `clk_b` (CLK, buffered, same sense as the pin) | V5 (x 12557-12583) |
| 19532 | `ck_g4` (line A re-buffered) | V4 (x 12302-12318) |
| 19573 | `ck_g2` (line B re-buffered) | V3 (x 12255-12277) |
| 19900 | `clk_p` (the CLK pin node) | V6 (x 12600-12630), then along the bottom |

Six island devices to VCC hang on these nets. (Corrected 2026-12-22, "Run 2": they were drawn as clamps, gate
tied to the stub, AMB-006; the gate is not tied, and T2's gate is line A, not line B.) A plain
VCC diffusion block with nine contacts lies under the gate row's lines at
12375-12790 x 18598-18852.

## Driver logic (10900-12000 x 19140-19890): traced; re-read by run 3

**2026-12-22 (run 3):** this section is the reading of 2026-11-14. Run 3 re-read the group from all five shots ("Run 3"
below): the equations stand; what it corrects is marked here in dated lines.

Read from `acid1b` with `metal1` for contacts and `acid` for open areas (2026-11-14).
The earlier survey of this block from the chip-2 shots alone was wrong in several
places and is superseded.

**It is a two-phase non-overlapping clock generator.** Two cross-coupled NOR drivers
produce lines A and B from CLK:

```
A = NOR(ck_g2, clk_b)        ck_g2 = B through two inverters (gate row g1, g2)
B = NOR(ck_g4, N2)           ck_g4 = A through two inverters (gate row g3, g4)
N2 = NOT clk_b               inverter in the middle of the block
```

So A can only be high while CLK is low and B while CLK is high, and each waits for
the delayed copy of the other to fall. Lines A and B then go right along the gate
row into the core, and A (as the line first called `rst_ck`) is carried round the
bottom and left bus fields.

Left half (output A), with coordinates:
- Output pad: line A's metal contacts the output diffusion at (11030,19298).
  (Right half: line B contacts it at (11838,19250). Apart from that and the middle,
  the halves mirror each other about x = 11437.)
- Pull-up: long vertical poly, x 10980-11003 from y 19165, jogging at y 19545-19572
  to x 10966-10992, gate between the outer diffusion (x 10922-10978, contact to the
  top rail at 10937,19188) and the inner diffusion (x 11003-11033), which is the
  output. Width about 430. Its gate net is N1.
  **2026-12-22 (run 3):** two channels, not one: 441/24 down to the field island at y 19633-19667, and 89/40
  south of it under the poly's wide lower part (x 10950-10990, y 19669-19758).
- N1 = NOR(b, c): load is the diffusion finger x 11258-11318 coming down from the
  VCC diffusion, gate y 19218-19270 (W/L about 60/50), tied to its output by a
  buried contact at 11228-11258 x 19278-19312; the same poly runs up the leg at
  x 11228-11250 to the bar under the top rail (y 19165-19191) and left to the long
  vertical poly. Below the load N1's diffusion necks down (x 11285-11300,
  y 19325-19365) to a column at x 11283-11308 that ends at y 19548. Pull-downs:
  b2 (x 11259-11282, to VSS column 11192-11251, W about 177) and c1
  (x 11314-11340, to VSS column 11343-11378, which ends at y 19505, W about 135).
- **2026-12-22 (run 3):** a, b1 and b2 step sideways under the rail's north edge (y 19400-19410): a is x 11100-11125
  above it and 11108-11131 below, b1 11170-11195 and 11163-11186, b2 11247-11272 and 11259-11282; the blocks B and C
  are y 19333-19352, not to 19365; the output strip is y 19319-19335.
- **2026-12-22 (review rounds 3 and 4):** the three load gates are y 19227-19268 (about 60/41, not 60/50); the two
  left fingers' feet end at y ~19310 and the necks begin there; N2's column east of c2 ends at y ~19462 (c2 is about
  96 wide, not 135-147, and its pad lies on field); N2's poly east of x ~11472 is y 19244-19268 only.
- Output pull-downs: a (x 11109-11133) to VSS column 11058-11101, and b1
  (x 11160-11191) to VSS column 11192-11251; the output is the narrow column
  between them (x 11139-11159). All run down to y 19850: W about 480 each.
- Gate nets: b1 and b2 are joined above the rail by poly block B
  (11163-11272 x 19329-19365); b2 ends at a pad at 11259-11297 x 19551-19595 where
  the `ck_g2` metal line (y 19562-19585) ends. c1 and c2 (x 11388-11412) are joined
  by block C (11305-11410); c2 has a pad at 11382-11427 x 19470-19520 where the
  `clk_b` metal line (y 19479-19502) ends, and runs on down to a poly bar under the
  CLK metal line (11112-11412 x 19888-19906, no contact to that line) that also
  joins strip a. So a = c = `clk_b` and b = `ck_g2`.

Middle:
- Load 2: finger x 11401-11455, gate y 19218-19270, tied to its output N2 by a
  buried contact at 11366-11400 x 19275-19320. N2's column under the rail is
  x 11412-11450, pulled down through c2 to VSS column 11343-11378. So N2 = NOT clk_b.
- Load 2's gate poly continues right to x 11512, turns down at x 11490-11517
  (y 19270-19325), runs diagonally to (11525-11547, 19365) and becomes strip S
  (x 11523-11549), which runs the full height to a poly bar under the CLK line
  (11525-11763 x 19888-19907) and up strip a' (x 11742-11763). So N2 drives the
  right half's a' and c1'.

**2026-12-22 (run 3):** the right half is not a mirror of the left in one place: its second pull-down of the gate node is
the N2 poly along its bend (the vertical piece under line A, the diagonal, and strip S under the rail down to y 19427),
with a tongue of the VSS column on its west side and the load finger's foot and a wedge on its east; south of y 19428 S
has field on both sides. The neck is the wedge, x 11553-11567 at y 19352, not the mirror of the left half's. "Run 3".

Right half (output B): mirror of the left. b' = `ck_g4`, by a pad at
11579-11619 x 19549-19588 where the `ck_g4` metal line turns down and ends. The
`ck_g2` line jogs down round that pad (y 19607-19640 for x 11540-11658).

**2026-12-22 (run 3):** the box is a field island under the gate, read from four shots ("Run 3"); it is drawn. The output
strip was read at 3.5x and by profiles. What stays open of AMB-007 is only whether the second channel is a depletion device.

Not settled (AMB-007):
- A box, 10938-11003 x 19632-19668, on the pull-up's gate where the poly widens to
  x 10950-10992 (and its mirror at 11870-11936). It looks like a buried contact
  window, but one there would short gate, VCC side and output together. Left out
  of the trace. Whether the pull-up is enhancement (output high = VCC - Vt, topped
  up by the small inverters g5/g6 in the gate row) or depletion is also open.
  Neither affects the logic above.
- The path of the output diffusion from the pad to the column between a and b1 was
  seen only at 3.3x (a narrow strip along y 19318-19332 and down x 11150-11165).

Things that looked like structure and are not: "R2" and the lines flanking the long
poly are rims that follow any poly edge in open areas; dark boxes at the ends of
gates in `acid1b` are the gate overhang (check such spots in `acid`).

## Output stage: the two big arrays (9500-10730 x 19180-19815): traced schematically; re-read by run 4

(2026-12-22, run 4: this section is the first reading of 2026-11-14. Corrected by "Run 4" below: the widths (s1-s5 are about 521
wide, F1-F3 about 388, the loads 148/35, 178/35 and 130/36); the two load ties, which are at the far ends of the gates and firm; `ck_ga`'s load,
which is the small device named at the end of this section, so `ck_ga` is not bootstrapped; where the wires leave.)

The two arrays are one circuit, a three-stage buffer ending in a push-pull pair:

```
ck_p --> [inverter: s3,s4,s5, W 3x480] --> ck_t --> [inverter: s1,s2, W 2x480] --> ck_n2
ck_n2 --> [F3, W 345] --> ck_ga   (pull-up gate of the output)
ck_out:  pull-up  = group A, W 2x483 + 145, gate ck_ga, from VCC
         pull-down = F1 + F2, W 2x345, gate ck_n2, to VSS
```

So `ck_out` = NOT `ck_n2` = NOT `ck_p`, delayed by three stages.

`ck_p` is the CLK pin node itself. The gates s3-s5 are joined along the bottom and
continue down in poly at x 10650-10695 to a wide poly bar (10650-11000 x
19892-19935) lying under the metal line at y 19892-19912; a contact at 10985,19901
joins the two (seen clearly at 2.9x). That metal line is the one that arrives from
the CLK protection cell via the vertical metal at x 12600-12630, and it carries on
to the left past x 9420 (not followed).

Supplies: VSS comes down from the core on the wide metal at x 10755-10815, branches
right at y 19335-19375 into the driver logic's middle rail, and turns left at
y 19765-19815 as the bus under both arrays.
(Corrected 2026-12-22, run 1: that wide metal does not come from the core. It begins at y 18926, at the west end
of an arm of the gate row's VSS rail, which runs west along y 18926-18974 from the rail's turn-down at
x 11160-11200; no metal lies north of y 18924 at x 10735-10835. "Run 1" below.) VCC arrives twice: on the wide metal at
x 10652-10722 from the core (it feeds only the load of `ck_t`), and on a wide metal
from the left at y 19095-19145 that spreads along the top of the left array
(y 19245-19300).

Loads: `ck_t` has a 154/27 load at x 10652-10680; `ck_n2` has a 174/34 load (group C,
x 10130-10165). Both are about 5.5 squares wide, which is what first suggested that
the wide metal over group C is VCC and not a signal.

`ck_out` leaves the block two ways. Up the left side on a metal at x 9515-9545 and
away to the left at y 19240-19262 (not followed; it seems to reach a contact at
9340,19240). And downward at x 9848-9870 from the bus along the bottom, right along
y 19848-19865 to x 10850, up at x 10840-10870 to a contact at 10852,19422, under the
VSS branch in poly to 10852,19292, and on up into the core in metal (seen at 0.85x;
not yet in the trace).

Established by close-up (6x): the gate bar of group A (9640-9830 x 19195-19240)
continues down its right-hand side at x 9797-9830 to the contact at 9810,19337 on
the `ck_ga` metal; the bar that joins F1-F3 (y 19357-19372) is a separate piece of
poly just below that contact. This fixes the polarity of the output.

Checked against the clean shot of chip 1 (2026-11-14):
- s1 and s2 hang from one poly pad (10283-10372 x 19180-19218, an inverted U) that
  carries two contacts to the `ck_t` bus. Confirmed.
- F1, F2 and F3 hang from one poly band (9850-10010 x 19325-19372) that lies under
  the `ck_ga` metal without contacting it and is fed by the poly coming down at
  x 9975-10010 from the `ck_n2` pad. Confirmed.
- Group A's gate bar runs down its right-hand side to a contact on the `ck_ga`
  metal at (9810,19337). Confirmed.
- Still inferred: the two load gates being tied to their output sides.

Not yet traced here: the load of `ck_ga` (the small device at 10030-10160 x
19430-19680 is the candidate), and whether `ck_ga` is bootstrapped.

## Route of `rst_ck` to the left of the die

From the bus piece at y 18458-18480 (which g5's gate also hangs on): left to a contact
at 10897,18468; a short poly link to a contact at 10808,18470 and, by a branch up at
x 10850-10870, to a contact at 10855,18385 on the bus line at y 18375-18400. From
10808,18470 a metal runs down to 10808,18600, crosses under the wide metal at
x 10720-10770 in poly to 10685,18600, runs left along y 18590-18612 to x 10255, up at
x 10250-10290 to y 18425, and left along y 18410-18440 as one of the lines of the
bottom bus field: poly links under vertical metals at x 9740-9840, 8440-8560 and
7470-7510, ending at a contact at 6800,18420. A poly line runs up from there to a
contact at 6800,17990 at the foot of the innermost vertical line (x about 6790) of
the bundle that climbs the left bus field. Seen at 1x; not in the trace.

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn. (`rst_ck`'s source was open here.)

## Corrections (coordinator, from the handoff of `eof` run 71, 2026-11-25)

- The summary ("g5 pulls line B (`ck_b`) down when a third signal, `rst_ck`, is high") and the gate table's
  g5 row ("`rst_ck`: poly from a bus line at y 18455-18480 ... which leaves left (not followed)"): g5's input
  is not `rst_ck`. The bus piece's west end pad (10895,18468) is the foot of a poly column x 10889-10907 from
  the north, the net `eof_w17734` (`eof` piece `o734`, firm); so `ck_b` = NOR(`ck_clkn`, `ck_g4`,
  `eof_w17734`). What `eof_w17734` is (a reset copy, believed; or NOT `rst_lat` as named, which would stop the
  clock) is AMB-062. The "Correction (2026-11-15)" paragraph's "so `ck_b` is also held low whenever that core
  signal is low" is withdrawn with it.
- "Route of `rst_ck` to the left of the die" starts "From the bus piece at y 18458-18480 (which g5's gate also
  hangs on): left to a contact at 10897,18468; a short poly link to a contact at 10808,18470 and, by a branch
  up at x 10850-10870, to a contact at 10855,18385". True: the route starts at the contact (10857,18383) on bus
  line L4; its stem's foot is joined to the west pad (10810,18470) only (10 px of open field at x 10870-10878);
  the pad (10897,18468) and the bus piece are not on `rst_ck`. The rest of the route is still "seen at 1x"
  (R4). Evidence: `notes/blocks/eof.md`, "Run 71" (the table of the row y 18468), review round 85; the trace
  label `N M 11650,18467` is now `eof_w17734`.

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoff of `eof` run 72, 2026-11-29)

- The gate table's g5 row and "Route of `rst_ck` to the left of the die" describe the bus piece at y 18455-18480 as
  running from g5's contact west. It also runs 80 px east of g5's contact to an end pad (11852,18467), not drawn here,
  whose poly runs north under two bus metals into a buried-contact box between `trunks`' bus lines L3 (`ck_out`) and
  L4, with a plain diffusion rectangle (x 11510-11726, y 18282-18402) hanging on it by a narrow strip: capacitance on
  g5's input, as this block has on g5's output (`notes/blocks/eof.md`, "Run 72", piece `cap5`; drawn in
  `trace/eof.txt`). The correction of 2026-11-15 in the summary ("neither contact is there") is confirmed at x 11850:
  L3 passes over the box with no contact (the eof block's Ambiguity 228; review round 86). In `trace/clock.txt` the bus
  piece `M 11600,18455:11877,18480` is drawn 7 px past the end pad's ring (geometry only; left for this package).
- Line B (`ck_b`) across g6 (`M 11105,18745:13010,18768`, drawn as one line): between the contact on g6's gate poly
  (11985,18760) and the tie box of g6's load it shows 35 px without metal in either chip and an olive strip in the clean
  shot (AMB-071, working assumption one line). The gate row g1-g6 and the bus pieces above it, read from the metal shot
  on 2026-11-14/15, are Re-read item R62 (the stripped shots).

## Corrections (coordinator, from the handoff of `eof` run 73, 2026-11-29)

- The summary ("Two small inverters in the gate row also sit on the phase lines: g6 pulls line A (`ck_a`) down when
  `ck_b` is high, and g5 pulls line B (`ck_b`) down when a third signal ... is high. Their depletion loads can pull a
  phase fully to VCC") and the "Correction (2026-11-15)" paragraph's "So `ck_b` is also held low whenever that core
  signal is low": not so. **g5 and g6 are on neither phase line**: the contact of line B on the top end of g6's gate
  poly (11985,18760) and the wide contact of line A on g6's strip (11968-12028, 18703-18720) are not in the photos (no
  hole in any of the three stripped shots against the certain contacts (12170,18756), (12235,18711), (11940,18947);
  removed from `trace/clock.txt`, ec24d72). So `ck_g5` = NOT `eof_w17734`, `ck_g6` = NOT `ck_g5` (firm; two slow
  inverters in series), and nothing but the driver logic pulls `ck_a` or `ck_b` (AMB-062 and AMB-071 resolved). Evidence:
  `notes/blocks/eof.md`, "Run 73" (piece `g56`; its Ambiguities 231-233), review round 88.
- The gate table: g5's Output "line B (`ck_b`)" -> `ck_g5`, by the poly link y 18935-18960 to g6's gate only; g6's Input
  "line B" -> `ck_g5`, its Output "line A (`ck_a`)" -> `ck_g6`: up in poly at x 12098-12125 to the bus line y
  18455-18480, east to an end pad (12733,18467) and a poly column north (not drawn; believed the horizontal counter's L3,
  then the open join, old name `ck_a_u`; `eof` run 74). g6's pull-down is about 130 wide, not 50 (2b8a0ae).
- The correction of `eof` run 71 above (`ck_b` = NOR(`ck_clkn`, `ck_g4`, `eof_w17734`); "what `eof_w17734` is ... is
  AMB-062") and the line B paragraph of `eof` run 72's: withdrawn with the two contacts; line B is one metal across g6
  (AMB-071, reading (a)). Wherever these notes say the bus line g6's output reaches "is `ck_a`", read `ck_g6`; so too
  the comment near the end of `trace/clock.txt` ("Gate 6's output does go up at x 12110 to the bus line below, which is
  ck_a"), left in the file for this package.
- R62 stands for g1-g4 and is extended to every contact of `trace/clock.txt` (read from the metal shot before the traps;
  two of the two contacts tested at g6 were absent; trap 26).

## Corrections (coordinator, from the handoff of `eof` run 74, 2026-11-30)

- The correction of 2026-11-29 above, g6's Output ("east to an end pad (12733,18467) and a poly column north (not drawn;
  believed the horizontal counter's L3, the open join ...; `eof` run 74)"): the pad's contact is at (12739,18470), and
  the column is drawn by `eof` (piece `l3h`; `notes/blocks/eof.md`, "Run 74"; review round 89): x 12733-12756 north under
  the bottom bus field with no tap, west along y 16952 to a contact pad (12634,16952) at the foot of line L3 of the
  horizontal counter's eight rows. **`ck_g6` is the horizontal counter's L3** (firm for the wire): `hc#_nx_g` =
  NOR(`ck_g6`, `hc#_nx_n`), the counter's clear in the character after the latched R0 match (marked for what the line
  carries).
- Left in `trace/clock.txt` for this package (geometry, no net differs): the bus metal y 18455-18480 is drawn twice
  and the second piece runs 10 px past the end pad's centre; this file draws no contact on the end pad (it is in
  `trace/eof.txt`).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "CLK pin node to the CLK input buffer" is firm: the wire is drawn to measure in `trace/padring.txt` (run 7, piece `clkw`: contacts (14455,19059),
  (14455,18860), a wide poly north under the VSS rail between them); the six uncertain items here and `@alias clk clk_p` are removed (33201344).
- **Can go**, when this file is next opened (`padring` run 4 drew what they stand for): `?C 12465,19945` (the contact is (12461,19985) on `D
  12435,19950:12495,20008`), `?M 12300,19932:12640,19990` (partly over bare ground: the band's north edge is y 19950), `?M 12650,19150:12900,19420`; the
  two `vcc` labels on them move onto this block's own strips.
- **Geometry list** (no net differs; gathered from this file's Corrections, the master list's old row and the handoffs of `bc2`, `busb`, `trunks`): g6's tie
  box (`eof`'s Ambiguity 233), the load gate's height and the strip's lower end (y about 18727, drawn to 18738); the cell `ckg_t`'s tie box (24 px too wide
  east at g1 and g5; three copies); the pull-down widths of g1-g5 (not looked at); the bus metal y 18455-18480 drawn twice, the second piece 10 px past
  the end pad, and `M 11600,18455:11877,18480` 7 px past its ring; the comment "Gate 6's output does go up at x 12110 to the bus line below, which is
  ck_a" (it is `ck_g6`); line 305 (VSS, `M 10755,18800:10815,19815`) starts over bare ground, its metal at about y 18925; line 308 (VCC, `M
  10652,18800:10722,19410`) lies at x 10678-10730; line 11 (the VCC band) has its north edge at y 18517, not 18512, and does not stop at x 13050
  (`busb`, `padring` draw it on); line 262 (`M` x 9420-12063, y 19892-19912) begins 35 px west of its metal (none west of x 9455).

## Run 1 (2026-12-22): the gate row re-read from the stripped shots (R62), and three `?` items gone

Tom Seddon's session, Claude Fable 5.2, claimed 2026-12-22 15:17 +0000. Region 11040-12460 x 18430-19070 and the
VSS arm west of it to x 10755. No connection changed (`tools/sameconn.py`, under Review). Images
`cache/scratch/clock/` (`s1_*`, `g12*`, `mos*`, `sw_quad`, `g2out_quad`, `ov_pair1`, `west_metal`); the survey
with its commands is `cache/scratch/clock/survey.md`.

**What was re-read**: g1-g4 (cells `ckg_t` at g1, g3; `ckg_s` at g2, g4), the links inside the two pairs, the
inputs of g1 and g3 from the drops of lines B and A, the outputs of g2 and g4, every contact of the row, lines A
and B across the loads, the two bus pieces. g5 and g6 are `eof` run 73's (`notes/blocks/eof.md`, "Run 73").

**The circuit, as drawn before** (extracted; all firm): `ck_g1` = NOT `ck_b`, `ck_g2` = NOT `ck_g1`, `ck_g3` =
NOT `ck_a`, `ck_g4` = NOT `ck_g3`, `ck_g5` = NOT `eof_w17734`, `ck_g6` = NOT `ck_g5`.

**Contacts** (trap 26; `tools/clock_hole.py X,Y ...`, written this run: the greenest 5 x 5 patch near the
point in each stripped shot, and the brightest in each metal shot with the ring round it). Controls, `eof` run
73's: (12170,18756), (12235,18711), (11940,18947): a green hole in both chip-1 stripped shots (green minus red
+24 to +50 in `acid1`, +8 to +31 in `acid1b`, the patch bright, green 161-183), a bright near-neutral patch in
chip 2's (177-189/166-177), a centre of red 212-226 in a ring in both metal shots. Pass-overs for comparison
(g6's gate top end, line B over g1's tie box): the tool's greenest patch lies on the window's edge, in the open
gap beside the line, not at the centre, and the metal shots' centre is red 151-184.

| Contact | `acid1` | `acid1b` | `acid` (chip 2) | metal, metal1 centre |
|---|---|---|---|---|
| line B's drop on g1's input poly (11116,18879) | 147/187/101 | 157/168/112 | 194/175/102 | 193, 200 |
| line A's drop on g3's input poly (11072,18836) | 152/196/104 | 155/181/110 | 195/177/104 | 206, 226 |
| g2's output metal (11419,18947) | 119/170/86 | 146/173/100 | dark blot over the pad (53-97/37-57 on x 11419, y 18929-18950), a small near-neutral spot at y 18949-18955 | 220, 214 |
| g4's output metal (11681,19080) | 70/111/36 (green, dim) | 117/145/86 | no clean patch (the tool's is on the window's edge) | 217, 206 |
| line B on V1's poly, lower end (12176,18880) | 89/135/89 | 152/175/106 | 192/182/105 | 205, 212 |
| line A on V2's poly, lower end (12223,18928) | 121/150/81 | 131/161/95 | 173/155/90 | 205, 204 |

So all six have the hole in both chip-1 shots and ring and centre in both metal shots; chip 2's stripped shot
shows it at four and is blotted or unclear at g2's and g4's output pads, which rest on the other four shots and
on views (`g2out_quad.png`, 5x: a pad wider than its line, bright centre in a ring; the green hole in the clean
shot). The eight supply contacts (VCC (11265,18645), (11402,18645), (11526,18645), (11663,18645); ground
(11210,18825), (11340,18825), (11471,18825), (11601,18825)) are boxes 30-34 px square with a ring in both
metal shots and pits in the clean shot (`s1_w_metal.png`, `mosA_clean.png`, `mosC_metal.png`).

**No contact where a metal crosses** (views, and text maps against the contact beside each): line A over the
plates of g1-g4 and line B over the plates, tie boxes and strips (the metal keeps its width, no ring: dark frames
with a dim centre of red 114-158 over the tie boxes, bright metal 189-239 over plates and strips, the greenest
patch on the window's edge in the gap beside the line each time: `clock_hole.py 11308,18757 11372,18757 11569,18757 11633,18757 11256,18711 11400,18711
11517,18711 11661,18711 11409,18757 11670,18757`); line A's wide poly (x 12209-12259) under line B (`textmap.py
12200 18735 12270 18780 3`: metal C-D right across, the clean shot 6-8 with no `g`, where line B's contact 60 px
west has its ring and a `gg` hole at x 12173-12179); g3's input poly under g2's output metal at (11419,19010)
(solid salmon in the clean shot, `g2out_quad.png`); the VSS arm over the poly columns of lines A and B and over
`trunks`' wide `ck_out` poly (`px.py row 18946 10960 11070 5 metal,metal1,acid1b`: bright metal and protected
salmon across x 11000-11035; no ring on the arm in `sw_quad.png`, `west_metal.png`).

**Polys that lie close and are two nets** (chip 2's stripped shot, where poly is orange and field khaki; `px.py
row 18940 11232 11312 3 acid,metal` and the same at x 11493-11573): g1's input column x 11241-11256 and its
output column x 11283-11298 have edge lines at x 11259-11262 and 11280 and field between (144-154/139-152, red
minus green 0-5, x 11265-11277); g3's the same (field x 11526-11538). g1's input link (edge lines y 18958 and
18982) and g3's (y 19001-19003 and 19024) have field between at y 18985-18997 (`px.py col 11222 18940 19034 3
acid`). The tall-load cell's tie box and the next gate's: below.

**Geometry corrected** (no net differs):

- `ckg_t`'s tie box was drawn 24 px too wide east (x 11298-11346; the coordinator's geometry list). It is x
  11296-11322: `px.py row 18734 11284 11400 3 metal,metal1,acid1b` and `row 18757`: outline x 11290-11302,
  interior x 11302-11311, outline x 11314-11320, then field x 11325-11345 (chip 2 plain 163-168/142-148; the
  clean shot olive at y 18734 and pink under line B) and g2's box from x 11348. At g3 the east outline is x
  11575-11581 and field x 11587-11605; at g5 x 11921-11927 (`px.py row 18734 11551 11620 3`, `row 18733 11894
  11960 3`). The output diffusion below the plate ends at an edge line x 11310-11318 (`px.py row 18781 11230
  11350 4`), drawn to 11344 before. Chip 1's metal shot is dark at x 11332-11390 on these rows where chip 2's and
  the clean shot have field at x 11325-11345: read as dirt on that shot.
- **`ckg_s`'s pull-down is wider than `ckg_t`'s**: its channel runs on 28 px south of the rail. West of the gate
  a tongue of the ground box (x 11347-11366, y 18850-18876), east of it the output's diffusion; the edge across
  the gate poly is at y 18872-18878 in both metal shots (`px.py col 11379 18776 18904 3 metal,metal1,acid1b`:
  red 42-92 and 33-58 there; the same at g4, `col 11640`), where g1, g3 and g5 have no line south of the rail's
  edge (`col 11250`, `col 11511`, `col 11854`: red 149-176 from y 18857 to 18902). The tongue is diffusion:
  chip 2's stripped shot 155-163/122-138 on `px.py col 11356 18838 18892 3 acid,metal,acid1b`, the same as g1's
  output diffusion (`col 11287`: 156-164/133-143), against field 150-157/155-158 west of g1's gate (`col
  11226`). `D 11347,18840:11410,18876` added to the cell: W about 72 (g2, g4) against about 46 (g1, g3, g5; the
  channel's north edge is at y 18804-18807). The geometry list's "pull-down widths of g1-g5 (not looked at)".
- From review round 1 (below), in `ckg_s`: the load plate ends over the strip at the edge y 18712-18714, not at
  18722 (`px.py col 11410 18696 18732 2 acid1b,metal`, `col 11671`: salmon to y 18710, then tan), so the load is
  about 26/41, not 30/50; only its west part, x 11357-11373, runs on down as the tab to the box (`px.py row
  18719 11347 11400 3 acid1b,metal`: pink field x 11377-11384 between tab and strip); the strip's east edge line
  is x 11415-11424 (drawn to 11421); the box under the rail ends east at x 11417-11423 (`px.py row 18825 11390
  11446 3 acid1b,metal,metal1`; at g4 x 11678-11684), drawn to 11435 before; the output's diffusion south of the
  rail is x 11397-11416 at y 18862 (`px.py row 18862 11390 11446 3 acid,metal`). And the vertical VSS metal is x
  10765-10813 down to y 19700 (`px.py row 19300 10743 10830 4 metal,metal1`, `row 19500`, `row 19700`).
- The links' y: edge lines at y 18958 and 18982 in chip 2's stripped shot (drawn 18950/18952-18975/18980): now
  18959-18981, for g1's input link and both pair links.
- The VCC band's north edge line is y 18514-18518 in both metal shots (`px.py col 11700 18496 18532 2
  metal,metal1`, `col 12300`): drawn 18517 (was 18512).
- The bus metal y 18455-18480 of `ck_g6` was drawn twice (to x 12400 and to x 12755): one piece now, to x 12758
  (ring x 12724-12764, centre x 12740: `px.py row 18467 12700 12790 4 metal,metal1`). The bus piece of
  `eof_w17734` (to x 11877) is left: its end pad's ring is x 11836-11876.
- **The VSS rail's arm, "leaves left (not yet followed)", is followed**: from the turn-down x 11160-11200 west
  along y 18926-18974 (edge lines y 18924 and 18976: `px.py col 10850 18900 18990 4 metal,metal1`, `col 10950`,
  `col 11100`) to x 10765, where it turns south as the output stage's VSS metal x 10767-10811 (`px.py row 18946
  10735 10835 4`, `row 19000`, `row 19100`). No metal north of the corner (`row 18880`, `row 18910`: plain
  ground 149-164 from x 10739 to 10835), so line `M 10755,18800:10815,19815` ("VSS, down from the core") now
  begins at y 18926: **the output stage's and the driver logic's VSS comes from the gate row's rail** (whose
  east end `padring` joins to the VSS diagonal), not from the core.

**Three `?` items removed** (the coordinator's list; `padring` run 4, piece `vcce`, draws what they stood for):
`?M 12650,19150:12900,19420`, `?C 12465,19945`, `?M 12300,19932:12640,19990`. Their two `vcc` labels are now
three, on the VCC side of the strips of T1, T2 and BI. The contacts (12700,19185) and (12700,19337) stay in this
file and land on `padring`'s leg x 12656-12937: with `TRACE=clock` the extraction reports them as "no metal over
it" (two errors; `eof`'s contact on this file's bus pad is the same case); the full extraction has 0 errors.

**Ambiguities**: none new. Chip 2's stripped shot does not show the hole at the output pads of g2 and g4 (above).

## Run 2 (2026-12-22): the wiring region re-read from the stripped shots (R62, AMB-006)

Tom Seddon's session, Claude Fable 5.2. Region 11950-12900 x 18850-19950, and the two metals that leave it east.
Images `cache/scratch/clock/` (`w_n_*`, `w_s_*` at 1.4x; `t1_quad`, `t2_quad`, `bi_quad`, `b123_m`, `b123_a` at
4.4-6x; `gap34`, `bars_n_acid`, `bars_s_acid`, `bar_clk`, `vccd_clean`, `vccd_cont`, `v56_quad`, `east_lines`,
`east_diff`, `ov_t2`, `ov_b`); the survey with its commands is `cache/scratch/clock/survey.md`.

**What the region is** (as drawn before, confirmed): six nets come down on thin vertical metals and go west into
the driver logic on poly bars under the VCC metal x 12088-12140, each bar with a metal contact at both ends:

| Net | Down on | Bar (y) | Contacts |
|---|---|---|---|
| `ck_b` (line B) | poly x 12150-12197 under the rail, V1 x 12165-12190 | 19223-19264 | (12176,18880), (12181,19252), (12005,19254) |
| `ck_a` (line A) | poly x 12209-12259, V2 x 12208-12232 | 19282-19325 | (12223,18928), (12220,19294), (12048,19294) |
| `ck_g4` | bar y 19066-19090 from (12005,19077) to V4's top (12309,19078), V4 x 12302-12318 | 19521-19545 | (12310,19532), (12005,19532) |
| `ck_g2` | bar y 19109-19133 from (12048,19121) to V3's top (12263,19120), V3 x 12255-12277 | 19562-19586 | (12266,19573), (12048,19573) |
| `clk_b` | metal y 19047-19071 from `inrow`'s pad, V5 x 12557-12583 | 19478-19502 | (12569,19489), (12047,19490) |
| `clk` (the CLK pin node) | metal y 19093-19115 from the east, V6 x 12600-12630, west along y 19888-19912 | 19888-19912 | (12180,19900), (12050,19900) |

**Contacts** (trap 26; `tools/clock_hole.py X,Y ...` with the controls (12170,18756) and (12235,18711)). All 20
signal contacts of the region (the table's lower ends and bar ends, with (12309,19078), (12005,19077),
(12263,19120), (12048,19121), (12569,19057), (12857,19104)) have a bright green hole in chip 1's fringed
stripped shot (green minus red +33 to +61, the patch 105-152/150-196), a bright near-neutral patch in chip 2's
(161-213/165-187) and a bright centre in a dark ring in both metal shots (red 184-246 in a ring of 15-36). In
the clean shot 17 have the hole (green minus red -8 to +21 on ground of -9 to -60) and three do not
((12050,19900), (12263,19120), (12048,19573): `clock_hole.py ... --maps`), which trap 26 allows; they rest on
the other four shots. The islands' six stub contacts and the two strips' VCC contacts are rings with pits on
diffusion (the views; the strips' rings are at x 12690, drawn at 12700 before). The big VCC diffusion has nine
rings in both metal shots at y about 18623, x 12391 to 12741 (`vccd_cont.png`), now nine contacts instead of one
long box.

**No contact where a thin metal crosses** (`clock_hole.py` at 18 crossings, `--half 8`: V1 and V2 over the two
upper bars, V2 over line B's bar, V3 over four bars, V4 over three, the `clk_b` metal over B3's column, V5 and V6
over the two strips, the CLK metal over BI's strip): in chip 1's fringed shot the greenest patch lies on the
window's edge and is dim (red 63-149), the clean shot is solid (green minus red -30 to -49 over poly), and the
metals keep their width with no ring (`gap34.png`, `v56_quad.png`). The three southern bars cross the VCC metal
straight, three in and three out (`textmap.py 12060 19468 12170 19596 3`; `bars_s_acid.png`: chip 2's stripped
shot shows them through the metal's ghost), and the two wide polys of lines A and B cross the VSS rail straight
and apart (`textmap.py 12138 18686 12272 18952 4`).

**The six islands are not tied (AMB-006, point 1).** Each is as the trace had it but for the tie: a diffusion
from VCC, a gate poly across it, a stub beyond with one metal contact, and a small metal pad over stub and gate
that reaches nothing else. The tie was drawn as a `?B` at the gate's edge because "an isolated pad is only useful
if it joins them". The photos have neither way of joining them:

- *The pad has no contact on the gate.* `clock_hole.py 12440,19167 12440,19337 12420,18902 12597,18902
  12772,18902 12462,19710 --half 8`: over each gate both chip-1 stripped shots are solid poly (green minus red
  -19 to -44 in the fringed one, -49 to -53 in the clean one), where every contact on poly of this region has a
  hole (+33 to +61; -8 to +21). Chip 2's stripped shot does not separate the two here (bright orange poly under
  a pad reads like a hole by this tool's measure: 183-207/151-179) and is not used. In both metal shots the pad
  has one ring, about 35 px across, wholly on the stub, with 8-10 px of plain stub between the ring and the
  gate's edge line; over the gate the pad is mottled bright metal between the poly's two edge lines, no ring
  (`t1_quad.png` at 6x, `t2_quad.png`, `bi_quad.png` at 5x, `b123_m.png` at 4.4x).
- *There is no buried contact.* Under the pad the clean shot is protected and reads the build plainly: the gate
  is salmon from edge to edge, the stub flat tan with the contact's specks, and between them is one dark red
  edge line, no heavy-outlined box, at all six (`b123_a.png`, the quads). Chip 2's stripped shot agrees.
- The stub is closed on its other three sides (outline, field beyond) and the pad's metal is an isolated
  rectangle (`w_n_metal.png`, `w_s_metal.png`).

So each island is a transistor between VCC and a node that is only the stub and its pad: `ck_isl_t1` (gate
`ck_b`), `ck_isl_t2` (gate `ck_a`), `ck_isl_b1` (`ck_g4`), `ck_isl_b2` (`clk_b`), `ck_isl_b3` (`clk`),
`ck_isl_bi` (`ck_g2`): one on each of the six nets of the region. Traced: the six transistors and that the
stubs reach nothing. Not known: what they are for. Believed, no more: a source follower to a small pad is a way
to probe a clock net without loading it. They take no part in any recovered equation (they did not as clamps
either).

**T2's gate is on line A, not line B (AMB-006, point 3).** The poly column in the 25 px gap between V3 and V4
(x 12280-12296) was a `?P` from line B's bar at y 19258 down to the row y 19393-19412 that runs east to T2's
gate, "join at its top end not resolved". Its top end is at y 19285, and line B's bar is not what it joins:

- `px.py col 12287 19236 19424 4 acid,metal,metal1,acid1b`: line B's bar y 19244-19260 (orange in chip 2, blue
  under 65 in its metal shot); then y 19266-19280 **field** (chip 2's stripped shot green over red, 90/115/83 to
  145/142/86; chip 2's metal shot plain, blue 85-95; the clean shot's olive gap strip with its outline,
  `gap34.png`); an edge line at y 19284; then poly without a break from y 19288 to 19408.
- `px.py row 19292 12196 12310 3`: east of V2's foot pad (ring to x 12238) line A's bar goes on: poly in the 18
  px gap between V2 and V3 at x 12241-12250 (chip 2 stripped 143/100/59, chip 1's metal shot 134/88/45; the same
  columns are field on the rows above and below, `px.py col 12247 19230 19340 3`: poly y 19287-19302, field y
  19266-19278 and from 19311), salmon under V3 in the clean shot (217-222/165-172 at x 12253-12280, where V4 has
  pink field under it on the same row), and the column at x 12283-12292. The bar's edge lines cross V3 at y
  19283 and 19303 in the metal shot and do not cross V4 (`gap34.png`, `bars_n_acid.png`, `ov_t2.png`).
- What is not seen: the 5 px at x 12277-12281 where V3's edge line lies over the corner between the bar under V3
  and the column. The bar's top edge and the column's top edge are one line (y 19283-19285) on both sides of it,
  and there is no room for a gap.

So line A's bar runs on east under V3, turns south in the gap and gates T2: `ck_isl_t2` hangs on `ck_a`, T1 on
`ck_b`. The extraction said T1 and T2 both on `ck_b` until this run.

**Geometry corrected** (no net differs by these): line B's bar is y 19223-19262 (north edge line y 19217-19223,
`px.py col 12060 19196 19272 3` and `col 12152`; drawn 19238-19266); the `clk_b` metal from the east is y
19047-19071 (`px.py col 13000 19030 19124 3 metal,metal1` and `col 12700`; drawn 19040-19065); island B2's gate
column is x 12496-12518 (`px.py row 18980 12486 12546 3`; drawn 14 px east of it, half on field) and B3's x
12843-12865; the strips' VCC contacts; the VCC diffusion's outline (x 12372-12790) and its nine contacts. The
necks from that diffusion to B1-B3 are one diffusion with it (`px.py col 12420 18836 18894 3`: no edge line
between the rail's edge and the gate's, where `col 12500` has the outline at y 18860-18863).

**The two wires that leave east**: the `clk_b` metal (y 19047-19071 to x 13688, north to y 18852, east to x
14075, north onto `inrow`'s metal and its end contact (14063,18535)) and the CLK node's metal (y 19093-19115 to
x 13880, where the pin's node wire goes on). `tools/follow.py 12700 19052 E`, `13800 18863 E`, `12700 19104 E`
give the corners as drawn; `east_lines.png` (1x, three shots, every package's trace) shows one contact on the
two, B3's (12857,19104); both lines cross a diffusion of another package at x 13570-13700 with no ring and no
pit (`east_diff.png`, 3.5x). The full extraction names the two nets `clk_b` and `clk`; `clock.txt` now carries
both labels on V5 and V6.

**Extraction**: alone, 26 nets, 45 transistors, the two known errors; full, 0 errors, 0 warnings. No equation
changed (`ck_a_pu` = NOR(`ck_g2`, `clk_b`) and the others now print with `clk_b` and `clk` for `n13` and `n9`).

## Run 3 (2026-12-22): the driver logic re-read from the stripped shots (R62, AMB-007)

Tom Seddon's session, Claude Fable 5.2. Region 10850-12060 x 19100-19950: one gate group, 16 transistors as now
drawn (t9-t23 and the two loads in the package's own extraction). Images `cache/scratch/clock/` (`d_w_*`, `d_e_*` at
1.5x; `box_w`, `box_e`, `tie1_quad`, `q_a`, `q_b`, `q_c`, `q_d1`, `q_d2`, `q_e1`, `q_f`, `q_h`, `q_i`, `q_j` at 1.8-5x;
overlays `ov_s`, `ov_boxw`); the survey with its commands is `cache/scratch/clock/survey.md`. New tool:
`tools/clock_polyrow.py` (the poly runs along a row or a column: both metal shots in the open, the clean shot's
salmon under a metal).

**What stands.** The stack under the VSS rail is as drawn (`tools/railprof.py 10960 11960 19385 19440 --horizontal`):
pull-up | field | VSS | a | out | b1 | VSS | b2 | node | c1 | VSS | c2 | N2 | field | VSS | S | node | b2 | VSS | b1 | out
| a | VSS | field | pull-up. The equations are those of 2026-11-14.

**Contacts** (`tools/clock_hole.py`; controls (12170,18756), (12235,18711), (12048,19573)):

| Contact | On | Chip 1 fringed, clean (green minus red; ring) | Metal shots |
|---|---|---|---|
| (11277,19573) `ck_g2` on b2's pad | poly | +43 (-36), +15 (-34) | ring and centre in both |
| (11597,19573) `ck_g4` on the right b2's pad | poly | +37 (-27), +19 (-28) | ring and centre |
| (11405,19495) `clk_b` on c2's pad | poly | +49 (-8), +10 (-54) | ring and centre |
| (11030,19298) line A on the left output box | diffusion | +5, -9 (pits in the clean shot, `q_a.png`) | ring 35 px, centre 250/237 |
| (11832,19251) line B on the right output box | diffusion | two pits, y 19244 and 19262 (`q_f.png`) | ring, centre 240/221 |
| (10937,19188), (11922,19188) top rail on the pull-ups' VCC sides | diffusion | +24, -4; +3, -9 | ring about 36 px, bright centre (`tools/textmap.py 11896 19160 11966 19216 3`) |
| eleven VSS contacts under the rail | diffusion | (not separated in the stripped shots) | each a ring with a bright centre, 207-245 against 27-61 |
| the VCC diffusion's row under the top rail (drawn as one rectangle, "eight contacts") | diffusion | specks in the clean shot (`q_b.png`) | a row of rings with bright centres, eight or nine, not counted one by one (`tools/textmap.py 11262 19168 11614 19210 4`) |

The controls read +50/+8 and +24/+22 with rings -30 to -44. The east VCC contact was drawn 15 px east of its ring
(at the mirror of the west one): moved.

**No contact at any crossing** (the same tool; 36 places): line B over the two legs, the three load gates, the N2
poly, both pull-up gates; line A over the three tie boxes, the N2 poly, both pull-up gates and the right output box;
`clk_b`'s line over S, the right b2, b1, a and the pull-up gate; `ck_g4`'s over b1, a and the gate; `ck_g2`'s over
b1, a, the gate, c2, and three places on S where its jog's leg lies on S for 67 px; the CLK line over a, the two
bars, c2, S and the right a. In the clean shot each is solid salmon (red over green by 27-62) and the metal shots
have no ring (median red on the ring 78-126 against 55-76 at the contacts). The three **tie boxes under line A**
read as the gate row's tie boxes under the lines do (chip 1 fringed +16 to +49 on a patch of 8 x 10 px at the box's
floor beside the poly's edge, where a contact's hole is 16 x 18; line A dim there): trap 26's pass-over. A small
ring on line A at (11901,19300) is in chip 2 only (a blemish; chip 1's metal is bright through it, the clean shot
plain).

**The three load ties are entered by their diffusion.** A row through each box at y 19299 in the clean shot
(`tools/px.py row 19299 11224 11272 2 metal1,acid1b,acid,acid1`; the same at x 11356-11412 and 11600-11656): the
finger's own edge line, heavy on the gate's rows (y 19252: 90/50/27 at x 11260-11262; 73/38/37 at 11398-11400;
75/32/33 at 11608), is absent on the box's rows (no sample under 109, 113 and 116, which are the poly's edge inside
the box), and the box's far side is a heavy outline (70/47/66, 81/43/56, 50/39/66). The poly leg ends in the box
(x 11232-11246 in box 1). Not seen: the overlap itself.

**AMB-007: the box on each pull-up's gate is a field island** (`box_w.png`, `box_e.png`, four shots at 2.5x;
`ov_boxw.png`). West: outline x 10938-11003, y 19633-19667; east: x 11871-11934.

- The gate poly crosses it as ordinary poly. Down the poly's centre (`tools/px.py col 10978 19616 19684 3
  metal,metal1,acid1b,acid`; east `col 11896 19622 19680 4`): chip 1's metal shot 112-163/67-89/24-50 inside the box
  (east 112-147/62-101/34-62), red far over green, as above and below it; two dark lines of 6-9 px cross it at the
  box's north and south outline. The centre of a buried contact is plain there: 119-122/117-119/80 at the control
  (14536,14941) (`px.py row 14941 14510 14560 3`; trap 24).
- The ground beside the poly inside the box is not diffusion (`px.py row 19640 10926 11014 3`; east `row 19640
  11860 11950 3`): chip 2's stripped shot red minus green 0 (west) and 7-14 (east), where the field beside the
  pull-up reads -5 and 24-27 and its diffusion +16 and 36-39; chip 1's metal shot red about equal to green; the
  clean shot dark and neutral, neither khaki nor green.
- The two sides pass the island: the VCC side as a column x 10924-10935 (east: 11941-11950), the output side x
  11007-11026 (east: 11845-11866), each green in the clean shot on the box's rows.
- South of the box both flanks are diffusion (`px.py row 19712 10906 11046 4`): chip 2's two shots and chip 1's
  metal shot read as north of it; the clean shot's east flank on the west box is a dark blot (94/83/61), the west
  flank green.

So the gate is two channels: 441/24 from y 19203 to 19632, and 89/40 under the poly's wide lower part (x
10950-10990; east 11883-11923), y 19669-19758. Both lie between the same two diffusions on the same gate, so no
equation changes; the extraction has two transistors more. **Believed, not seen**: the long narrow one is a
depletion device that takes the phase to full VCC, and the island keeps its implant off the wide one (AMB-002: the
implant is not visible). What a buried contact there would do (gate, VCC and output shorted) was the 2026-11-14
argument for leaving the box out; the photos now say the same without it.

**The right half's second pull-down of `ck_b_pu` is the N2 poly along its bend** (`q_d1.png`, `q_d2.png`,
`q_e1.png`, `ov_s.png`). Drawn until now as strip S over the column under the rail, y 19368-19505, with a neck at
the mirror of the left half's (x 11574-11589).

- East of the poly: under line A the load finger's foot is tan from the poly's east edge to x 11612 (`px.py row
  19297 11476 11604 3 acid1b,metal`), and below line A a wedge runs down beside the diagonal to the column under
  the rail: x 11535-11565 at y 19326, 11547-11565 at 19338, 11554-11567 at 19352 (green in the clean shot, red
  minus green 22-37 in chip 2's stripped shot, where field has 3-14), without a line across (`px.py col 11561 19296
  19386 3`). At the mirror place (x 11577-11583) the ground is field-like, 8 px between two edge lines.
- West of the poly: a tongue of the VSS column (the one with the contact (11494,19397)): tan under line A at x
  11479-11488 from y ~19290 (`px.py col 11484 19206 19340 3`: field in the gap north of line A), a green triangle
  below it against the diagonal's west edge (x 11478-11487 at y 19326, 11477-11512 at 19352), one with the column
  under the rail (`px.py col 11490 19318 19392 3`: no line but the rail's own edge).
- Under the rail both sides end at y 19426-19432 (`px.py col 11500 19410 19462 3`, `col 11560 19420 19480 3`:
  grey-khaki and pink after an edge line), and under `clk_b`'s line S has pink field on its east (x 11551-11563)
  and the node's column is x 11573-11588, against b2 (`px.py row 19490 11542 11626 3 acid1b`).

So that transistor's channel runs from y ~19290 to 19427 along the poly (W about 150; extracted 152/24), and S
south of the rail is a wire to the bar. Its three nets are as before (`ck_clkn`, `ck_b_pu`, `vss`).

**Geometry corrected** (no net differs): the gates' steps under the rail's north edge and the blocks' height
(`tools/clock_polyrow.py row 19356 / 19395 --under / 19415 --under / 19520`, `col` at eleven x); the output strips
(y 19319-19335: `px.py col 11100 19306 19350 2`, `col 11774`); the right finger's foot (to y 19310); the VSS
rail's east end (x 11906: `px.py row 19420 11840 11996 4 metal,metal1`) and the tab on its north edge there (x
11866-11972, y 19339-19388, over the right pull-up, no contact: it is drawn so that the rail is not drawn 56 px
past its end); the left pad box (x to 11060).

**Geometry corrected after the review** (rounds 3 and 4; no net differs, "Review"): the three load gates' length
(y 19227-19268); `ck_clkn`'s poly east of the load-2 gate (y 19244-19268 from x ~11472, field north of it); the two
left fingers' feet (y ~19310); the `ck_clkn` column east of c2 (ends y ~19462; c2 extracted 96/24); the right
output pad box (up to y 19203, with the inner diffusion); the VSS feed's east end (x 11002, over the left pull-up's
VCC side and gate, no contact); the contact on the left b2's pad (centre (11272,19581)).

**Read and left as drawn:** the two necks west of S (continuous, `px.py col 11293 19300 19384 4`; 8-10 px of field
to either block at y 19345), the bars under the CLK line and the gates' feet on them (`q_j.png`), b1's and the
right b1's free ends at y 19868, c1's end at y 19522 with the node's column on its west and the VSS column on its
east down to y ~19505 (`px.py row 19470 / 19495 / 19535 11242 11386 3`), lines A and B's plain west ends at x
~10917 over the left pull-up's VCC side (no ring, no pits: `q_a.png`), the outer diffusion's west edge (x 10920 in
chip 2 on three rows; the clean shot's dark band 10907-10928 there is its margin), the six lines between x 11900
and 12060 (`px.py col 11960 / 12020 19228 19600 3`: each present, bare ground between).

**Green strips under the VSS rail.** In the clean shot each of the three field gaps under the rail (x 11038-11054,
11459-11470, 11827-11843) is a vivid green strip 9-12 px wide over the rail's whole width, and both metal shots
have the metal extra bright between two dark lines there (`tools/textmap.py 11440 19372 11530 19450 3`, and the
same at x 11026-11066 and 11814-11856). Read as how a narrow field strip between two diffusion edges looks under
this rail, not as slot contacts: the three are alike, the first and third lie between a phase's output and VSS, and
none has a ring across its ends. Not drawn. (`tl4`'s "field box under RA" may be the same thing.)

### Ambiguities (run 3)

- AMB-007's box: read as a field island (above). What would overturn it: a shot in which the poly inside the box
  is plain. Whether the 89/40 channel is depletion: open, and no photo here can settle it.
- The overlap of poly and diffusion inside the three tie boxes is not seen (as in every tie); the ties rest on the
  diffusion's entry and the heavy far side.
- The green strips under the rail (above): read as field.

## Run 4 (2026-12-22): the output stage re-read from the stripped shots (R62), the three load ties, `ck_ga`'s load

One gate group, 9380-11000 x 18790-19950: the main clock buffer. 14 transistors (13 were drawn; one is new). Method as runs 1-3:
every contact with `tools/clock_hole.py` against the controls (12170,18756) and (12235,18711), gate positions with
`tools/clock_polyrow.py`, bands of 8-12 px with `tools/clock_rows.py` (new: the mean of a strip of rows or columns at every pixel,
in any of the shots), views at 4-8x in four shots. Survey and draft: `cache/scratch/clock/survey.md`, `draft-output.txt`.

**Equations (extracted, all firm now):** `ck_t` = NOT `clk`, `ck_n2` = NOT `ck_t`, **`ck_ga` = NOT `ck_n2`** (new: it had no
load), and `ck_out` is pulled to VCC by three channels gated by `ck_ga` (493/25, 493/23 and the short third finger 137/40) and to
VSS by two gated by `ck_n2` (388/20 each: group B's active area is y 19372-19760, review round 5; 345 until then). So `ck_out` = NOT `clk`, as before. No `?` item is left in the group.

### The three loads are tied at one END of the gate poly, not at the plate's top corner

Until this run two `?B` stood at the top corners of the loads of `ck_t` and `ck_n2` ("box seen at the gate's top end", from the
metal shot), and `ck_ga` had no load. All three loads are one build: a gate 35-36 px long whose poly runs on past the channel over
field and ends in a buried-contact box that lies on the output side's diffusion (trap 44: the tie was looked for where the plate is
nearest its output, and was at the far end of the plate's own poly). In each case the net is the one the `?B` assumed.

| Load of | Gate (x), channel (y), W/L | Head | Tie box | What the box lies on | Evidence for the tie |
|---|---|---|---|---|---|
| `ck_t` | 10645-10680, 19262-19410, 148/35 | y 19243-19258, poly's end over field (salmon in a pink surround, `o_tieT.png`) | foot: (10640-10674, 19441-19463), below a block of poly over field y 19420-19437 | a tab of col 6's (`ck_t`) diffusion | col 6's east edge line (x 10636-10638: chip 2 red 61-71, chip 1 49-51 on y 19470-19485) is absent on the box's rows y 19446-19455 (136/104, 117/88) and a ring line stands 6 px further east; centre plain yellow in chip 1's metal shot (`o_tieTb.png`). The clean shot is shifted and inverted in this open corner (trap 28) and was not used |
| `ck_n2` (GC) | 10130-10165, 19242-19420, 178/35 | y 19222-19238, poly's end over field (`o_tieC.png`) | foot: (10150-10178, 19445-19468), below a neck y 19420-19445 | the foot of a tail of the `ck_n2` diffusion that leaves col C2 south, x 10178-10198, y 19420-19468 (green in the clean shot; no edge line across at y 19420 in either metal shot: `clock_rows.py col 10184 10192 19405 19480`) | below |
| `ck_ga` (new) | 10069-10105, 19528-19658, 130/36 | foot y 19658-19680 over field | head: (10066-10100, 19482-19504), above 24 px of poly over field | a tab of col B4's (`ck_ga`) diffusion | B4's east edge line at x 10062 is absent on the box's rows in three shots (clean shot red 63-76 on y 19488-19502 against 30-42 on y 19462-19480 and 19510-19520; chip 2 metal 118 against 48-61; chip 1 metal 98 against 42-55); centre plain in both metal shots (chip 1 140/115/45 against 130/54/28 for the poly over field 24 px south: trap 24); `o_galbox.png` |

**GC's box and the tail** (the weakest of the three, and the one to doubt first). Between the box's centre (to x 10164) and the tail
(from x 10178) lie 12 px: a shallow line at x 10166-10168, a cell at x 10169-10173, the tail's own west line at x 10176-10182. That
is the ring trap 24 describes on every side of such a box, so its shape decides nothing (trap 46). What decides is the cell's colour
against the same band 15 px north, between the neck and the tail, which certainly holds field (`tools/clock_rows.py row 19435
19440 10160 10180 acid1b,acid1,acid,metal,metal1` against `row 19457 19462 10154 10192 ...`):

| Shot | Field cell (rows 19435-19440, x 10166-10174) | Box's centre rows 19457-19462, x 10170-10174 |
|---|---|---|
| clean | green, 91-103/102-129/60-76 | tan, 152-167/135-139/88-100, like the box's centre |
| chip 2 stripped | neutral, 71-116/64-110/19-74 | red, 64-101/26-71/25-66 |
| chip 1 fringed | green-neutral, 100-110/85-111/37-54 | neutral, 74-95/68-91/26-51 |
| chip 2 metal | 80-91/82-85/42-53 | 57-64/38-47, darker; not resolved |
| chip 1 metal | 90-107/78-100/46-61 | 85-101/61-84/41-55: the same, decides nothing |

(Corrected 2026-12-22 by review round 6. The first table here compared rows 19450-19460, which include the box's top outline, y
19445-19454, dark in every shot, and so said "four shots dark" in the band; on the centre rows the two metal shots do not separate
the cell from field.) The tie rests on the clean shot and chip 2's stripped shot, which have diffusion colour and not field in the
cell, weakly on chip 1's fringed shot, and on two measurements of the reviewer's: the tail's west edge line steps about 3 px toward
the box on the centre rows and weakens (chip 1: 41-47 to 70-73; chip 2: 51 to 64-80) while its east line does not change (41-46
against 43-44); and no edge crosses the tail at y 19420-19426 in either metal shot or chip 2's stripped shot (the diffusion's bottom
edge is there only at x 10203-10209; the clean shot's bar at y 19421-19425 is the margin of C2's metal, which ends at about y
19411). The tail has no other purpose and the gate no other tie (trap 42). Both metal shots show one outline round tail and box
(`ov4_c.png`, left panel). Drawn firm.

### `ck_ga`'s load

The "small device at 10030-10160 x 19430-19680" is a depletion load, from VCC to `ck_ga`. West of the gate col B4's diffusion runs
on to the gate (rows 19570-19580, `clock_rows.py`: both metal shots have one plain band x 10055-10063 between B4's metal edge line
and the gate's edge line, with no third line; the clean shot's dark bar at x 10062 is the edge of B4's protected margin). The active
area's top and bottom edges cross the gate as dark lines at y 19524-19532 and 19658-19664 (`px.py col 10084`). East of the gate a
diffusion box x 10105-10158 carries three contacts (10128,19552), (10125,19590), (10128,19628) (specks in the clean shot, rings in
both metal shots) under a pad of the VCC metal, which is col C1's metal run on south: x 10086-10137 at y 19440-19480, x 10101-10146 at
y 19490, the pad x 10100-10152 from y 19515 (`px.py row`, both metal shots). Chip 2 has a blemish on that metal at (10130,19510),
where chip 1 is bright and the clean shot pink: no contact there. The metal does not reach the tie box (its west edge is x 10100 on
the box's rows), and the green spot of chip 1's fringed shot at (10080,19495) is the box's own centre (trap 27 d). So `ck_ga` is a
plain inverter's output: **the output pull-up's gate is not bootstrapped**.

### Contacts and crossings (R62)

Seven contacts on poly, each with a hole in the stripped shots (chip 1's fringed shot green over red by 34-61, the controls 24-50)
and a bright centre in a ring whose median red is 51-76 in both metal shots: the two of the s1/s2 pad on the `ck_t` bus
(10302,19195), (10352,19195); `ck_n2`'s pad (10005,19211); group A's gate end on the `ck_ga` metal (9810,19337); the bar on the CLK
line (10985,19901); the two of `ck_out`'s cross-under (10852,19422), (10852,19292) (their rings are centred 5 px west of where they
were drawn). The diffusion and supply contacts are the columns' rings in both metal shots; one more than drawn: col A3's top contact
(9755,19262) lies under the VCC spread (ring median 68/63).

No contact at 32 crossings (no hole block in the fringed shot's map, ring median red 86-198): the `ck_ga` metal over the F band at
(9860, 9930, 9990 x 19341); the VCC spread over `ck_n2`'s poly (9997,19272), over group A's fingers and gate end (9652, 9724, 9813 x
19272) and over col A2's `ck_out` diffusion (9688,19272); the VSS strap over F1, F2 (9860, 9930 x 19397) and over col B2's `ck_out`
diffusion (9892,19397); the `ck_n2` strap over s1 (10290,19248) and over col 1's VSS diffusion (10258,19248); the `ck_t` bus over
the tops of s3-s5 (10436, 10508, 10578 x 19205); the VSS bus over the feet of s1, s2 and the s3-s5 band and the `clk` column (10290,
10366 x 19775; 10436, 10508, 10578 x 19765; 10670,19790); the `ck_out` line over the `clk` column (10672,19857); the VSS branch
over `ck_out`'s poly (10857,19355); the VCC metal over the `ck_t` load's gate (10666,19336) and beside `ck_ga`'s tie box
(10092,19492); the `ck_n2` strap over GC's head (10147,19225); the `ck_out` bus over group A's feet (9610,19752), (9652,19755),
(9724,19755) and F1's (9860,19750); the VSS bus over F3's foot (9995,19765). A green strip about 4 px wide runs along the east edge
of each gate under metal in chip 1's fringed shot ((9664,19270), (9874,19397)): the shot's fringe at a poly edge, not a hole.

The gap under the `ck_ga` metal between group A's gate end (to x 9827) and the F band (from x 9849) holds 14 px of field (fringed
shot green 112-115/127-146 on x 9831-9844; `clock_rows.py row 19335 19347 9818 9858`): `ck_ga` and `ck_n2` are apart there.
The third finger of group A is a transistor: the active area's edges cross it at y 19594-19597 and 19729-19735 (`clock_rows.py col
9567 9580 19566 19772`), W 137, L 40.

### Geometry corrected (no net differs)

F3 is x 9989-10012 (drawn 9985-10005). The right array's diffusion begins at y 19222-19224 (drawn 19265; edge line in the clean
shot under cols 1, 3 and 4), so s1-s5 are about 521 wide, not 480; the tops of s3-s5 end at y 19205 under the `ck_t` bus's lower
edge; the band joining s3-s5 runs on east of the `clk` column to a round end at x 10725. Group A's and group C's diffusions begin at
y 19242. The VSS bus is y 19760-19805 west of x 10465; there its lower edge steps down to y 19822, and at x ~10550 its upper edge to y 19768. The VCC metal over the `ck_t` load is x
10678-10729 from the VCC plane's south edge (y 18795; `bc2` draws the plane and a tab onto this metal) and x 10655-10729 from y
~19183 over the load, to y 19408. `ck_out`'s metals are x 10843-10866 at the cross-under and x 9522-9542 up the left side; the VCC feed from the left
is y 19102-19148 and x 9576-9620. The CLK line's metal begins at x 9455, where `trunks`' vertical turns onto it (drawn from 9420).
The piece of `ck_out` north of the upper contact is now only that contact's pad (y 19270-19312): `trunks` draws the wire from y 19310.

After review rounds 5 and 6 (each checked by the tracer; the measurements are in the Review section): group B's active area is y
19372-19760 (drawn 19390-19735), so F1-F3 are about 388 wide, and their feet end at y ~19779 over field; the band joining F1-F3
is y 19325-19356 (its lower edge was drawn at 19372, which is the active area's top edge); the `ck_n2` pad's contact hole is x
9980-10001 and the pad's metal x 9965-10020, y 19193-19232; the `ck_n2` strap is y 19203-19231; the VCC spread is y 19246-19300
west of x ~9873, 19246-19307 to x ~9927 and 19254-19307 east of it (col C1's metal begins at its upper edge); the band joining
s3-s5 is y 19756-19782; `ck_out`'s lower run is y 19851-19872; the cross-under's two contacts are centred on x 10855.

### Ambiguities (run 4)

1. GC's tie (above): drawn firm on the clean shot and chip 2's stripped shot and on the tail's edge lines; the two metal shots do
   not decide it (corrected by review round 6, which agreed with the tie). If the box did not lie on the
   tail, GC's gate would be tied to nothing and the tail would end on nothing.
2. Not seen: the three ties' poly-on-diffusion overlap itself (never visible in a buried contact, trap 42); the implant of any load.
3. The clean shot of chip 1 in the open corner south of the `ck_t` load (10630-10700 x 19415-19470) is shifted about 10 px against
   the other three shots and inverted (trap 28); the `ck_t` tie rests on the two metal shots and chip 2's stripped shot.

## Run 5 (2026-12-24): re-read item R11, the five contacts that two metal items touch

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad) for this file.
`.venv/bin/python tools/padjoin.py --file clock` lists five contacts that one metal item covers and another only grazes.
Each was measured in both metal shots, the three of the output stage on one view of both metal shots at 1.9x
(`r11_top.png`, and `r11_top_tr.png` with the trace), piece D also at 5x (`r11_D.png`) and piece A at 3x (`r11_A2.png`), all
in `cache/scratch/clock/`. Five pieces, one batch. **All are as drawn; no connection changes and no geometry changed** by the tracing; the review (round 7) then moved two metal edges by 5-6 px (piece D's strap, column C2), geometry only.
Four of the five are a supply metal drawn as two rectangles (a rail and its turn, a column and the strap or spread it hangs
from); one, piece C, decides a signal's connection (`ck_n2` to group B's gate poly).

Commands, all run in the working tree: `tools/t.sh clock px.py row|col ...`, `tools/t.sh clock textmap.py X0 Y0 X1 Y1 2`,
`.venv/bin/python tools/tl5_tracks.py h|v ...`. Numbers are red/green/blue (or red alone), chip 2's metal shot first, then
chip 1's.

### Piece A: the VSS rail's turn-down over the ground contact (11210,18825) of g1's pull-down (as drawn)

The two items are the rail (`M 11160,18795:13380,18848`) and its turn-down at the left end (`M 11160,18795:11200,18974`).
The question is whether the turn-down is the rail's own metal.

- One metal: down the turn-down's centre line (`px.py col 11180 18790 18990 4 metal,metal1`) the metal is bright without a
  break from y 18798 to y 18954 (149-222 / 163-231 in red), through the rail's lower edge line y 18848, where it stays
  157-205 / 175-219. The top edge is one line at y 18794 and the arm's lower edge at y 18958-18962.
- The view shows one outline: the rail's lower edge ends at the turn-down's east edge (x about 11200) and does not cross it.
- The contact lies in the inner corner, under the rail: ring and centre in chip 1's metal shot (row y 18812: one edge line
  x 11188-11194, 69-110 in red, the pull-down's diffusion edge, then bright 157-204 to x 11226), and the hole in the stripped
  shots (`px.py row 18826 11190 11232 2 acid1b,acid,acid1`): greenish to neutral in the clean shot on x 11210-11218
  (162/158/120 to 128/134/101), green over red in chip 1's fringed shot on x 11210-11220 (97-137 / 103-141).

### Piece B: column C1 (VCC) and the VCC spread, contact strip `C 10088,19258:10113,19415` (as drawn)

The two items are the spread's east part (`M 9873,19254:10120,19307`) and column C1 (`M 10075,19254:10120,19440`). The
question is whether the column hangs from the spread or is a metal of its own beside the spread's end.

- The column's top is the spread's east end: one upper edge line (y 19254) from x 9927 to x 10120 and one outline in both
  metal shots (view); the spread does not run on east of the column, and nothing else reaches the column.
- On the rows between the column's first two holes the metal runs from the spread into the column with one dark line of
  4-6 px between: `px.py row 19288 10066 10104 2 metal,metal1` and `row 19290 ...`: chip 2 bright to x 10078 (202-233),
  x 10080-10082 at 106-115, bright again from x 10084 (157-217 to x 10098); chip 1 bright to x 10076 (157-194),
  x 10082-10084 at 45-59, 88-165 on x 10086-10096 of row 19290. That line is the west edge of the group's diffusion under the
  metal (trap 3).
- The control, the same columns south of the spread (`px.py row 19318 10060 10100 2 metal,metal1`): bare ground to x 10076
  (172-177 / 146-156 / 84-88 in chip 2), then 12 px of dark (48-67 on x 10080-10090: the column's own edge line and the
  diffusion's), then the column. So on the spread's rows the band is half as wide and half as deep, and what lies west of
  it is metal, not ground.
- The column's first hole, (10100,19270), lies on the spread's own rows (ring and bright centre x 10092-10108 in both metal
  shots, text map `textmap.py 10040 19236 10134 19330 2`): the spread is in contact with the diffusion there by itself.

### Piece C: the pad (9990,19212) of `ck_n2` on group B's gate poly, and the strap from column C2 (as drawn)

The two items are the pad (`M 9965,19193:10020,19232`) and the strap (`M 9990,19203:10215,19231`). This is the one piece
that decides a signal: the strap brings `ck_n2` from column C2, and the pad puts it on the poly that gates F1-F3. The
question is trap 16's: does the strap end on the pad, or stop short of it or pass it.

- Along the strap into the pad (`px.py row 19214 9956 10070 4 metal,metal1`; text map `textmap.py 9950 19184 10064 19244 2`):
  the strap's body from x 10028 (164-237 / 185-227), one dip x 10020-10024 (85-124 / 61-96), bright x 10008-10016
  (145-196 / 157-210), one dip at x 10004 (84 / 66: the hole's east wall), the bright centre x 9980-10000 (157-227 /
  118-211), the west ring x 9964-9976 (9-46 / 37-75 in chip 2), bare ground west of x 9960 (163-166 / 135-142 / 84-89,
  `px.py row 19213 9920 9972 4`).
- The dip x 10020-10024 is the east edge of the gate poly under the metal (`P 9975,19190:10013,19350`), not a gap: it is
  6 px and half bright, and the same line runs on south of the metal, in the open, at the same x (text map rows y
  19236-19242, chip 2: 3-4 on x 10012-10022 against 9-B either side). A strap that stopped short would leave bare ground
  of the layout's spacing (about 20 px, 165 in red here).
- The strap is whole from there to column C2: `tl5_tracks.py h 19216 10024 10200`: no stretch without metal in either chip.
- Nothing passes the pad: north of it bare ground (`px.py col 9992 19170 19250 4`: 163-170 / 135-140 / 76-90 on y
  19170-19190), west bare ground, south the poly itself in the open (169-181 / 101-124 / 46-61 on y 19242-19246).
- It is a contact: the hole on x 9980-10000 is green over red in chip 1's fringed shot (107-152 / 155-185 / 76-102) and
  neutral to greenish in the clean shot (152-189 / 156-185 / 87-108), where the poly beside it is red (204-224 /
  159-164 / 107-118 on x 10006-10010) (`px.py row 19213 9972 10010 2 acid1b,acid,acid1`).

### Piece D: column B3 (VSS) and the strap from column B1, contact strip `C 9947,19402:9973,19715` (as drawn)

The two items are the strap (`M 9805,19385:9980,19410`) and column B3 (`M 9940,19385:9980,19800`). The question is whether
the strap is one metal from B1 to B3 across the fingers F1 and F2.

- `px.py row 19400 9796 9992 2 metal,metal1` and `tl5_tracks.py h 19394 9800 9990`: bright from x 9808 (208-248 in chip 2)
  with four dips of 8-9 px and no more: x 9841-9849, 9869-9877, 9913-9921, 9938-9947 (minima 100, 76, 93, 45 in chip 2;
  61, 45, 65, 67 in chip 1). They are the four edges of the poly fingers F1 (x 9850-9870) and F2 (x 9920-9940) under the
  metal; between each pair the metal is bright over the finger (193-237 on x 9850-9866, 149-200 on x 9920-9938).
- Onto column B3 (`px.py row 19392 9930 9992 2`): after the last dip bright x 9948-9968 (152-233 / 178-236), to the
  column's east edge (x 9972-9980). On the column's centre line (`px.py col 9960 19370 19440 2`) the strap's rows y
  19388-19394 are bright (104-188 / 158-213) above the first hole's ring (y 19396-19400), whose centre is y 19402-19418.
- The view at 5x (`r11_D.png`) shows the band y 19387-19412 as one metal from column B1 to column B3 in both chips, with
  the fingers' edge lines across it.

### Piece E: column A3 (VCC) and the VCC spread, contact strip `C 9741,19252:9768,19712` (as drawn)

The two items are the spread's west part (`M 9580,19246:9930,19300`) and column A3 (`M 9738,19245:9773,19725`). The
question is whether the column hangs from the spread.

- `px.py row 19284 9716 9760 2 metal,metal1`: chip 1 is bright from the spread into the column with one dark line of 6 px
  between (190-233 to x 9730, 64-85 on x 9732-9736, 148-244 from x 9740); chip 2 the same with the line 10 px wide (x
  9728-9736, 54-83) and bright 206-225 from x 9740. The line is the east edge of group A's poly finger (drawn to x 9736).
- The control, south of the spread (`px.py row 19322 9716 9760 2`): west of the same line the open finger's poly (orange,
  172-179 / 113-130 / 56-59 in chip 2; 153-175 / 89-101 / 33-58 in chip 1) where the spread's rows have metal (203 / 178 /
  94; 224 / 185 / 111).
- The column's top contact, (9755,19262), lies on the spread's own rows (run 4), and the view shows the spread running
  through the column's top to x 9930 with one outline.

## Run 6 (2026-12-28): re-read item R21 (boxes at a row's end and poly strips between two metals, in the chip-2 shots)

Tom Seddon's checkout, an agent on Claude Fable 5.2, 2026-12-28 17:41-18:05 +0000 (`date` and `git log`). R21's lesson is `dpad`'s and `pads` run 3's:
in the clean shot a bright-green box at a row's end was bare diffusion beyond the metal, not a buried contact, and a strip in the
20-25 px gap between two metals that looked like poly was bare diffusion (the two metals' edge lines frame whatever lies in the
gap). `pads` run 3 named this file for it: drivers whose gates lie in the gaps between contact rows. Read here in the chip-2
shots (`metal`, `acid`) with chip 1's beside them. Tool: `tools/clock_r21.py` (`gaps`, `pt`, `boxes`; its docstring gives the
measures). **Result: every connection as drawn, both pieces.** Review round 8 found three places a few pixels off (the Review
section, Round 8), corrected with the connections shown identical.

### Piece 1. Every drawn poly in the open or in a gap between two metals: poly in both metal shots

Controls, this block's own (`.venv/bin/python tools/clock_r21.py pt NAME=X0,Y0:X1,Y1 ...`; median R/G/B of the rectangle):

| What | Rectangle | chip 2 metal | chip 1 metal |
|---|---|---|---|
| open poly: the wide bar south of the CLK line | 10700,19918:10980,19931 | 167/116/62 | 139/82/43 |
| open poly: the column down to that bar | 10658,19828:10684,19848 | 162/112/56 | 133/87/47 |
| poly in a 26 px gap (the `ck_out` hop between its pad and the VSS branch) | 10846,19317:10861,19333 | 165/110/59 | 140/79/44 |
| poly in the 23 px gap between lines A and B (V2's poly; g1's load plate) | 12216,18728:12252,18740; 11232,18728:11286,18740 | 155/115/55; 156/119/55 | 143/82/45; 146/90/45 |
| open poly, driver logic (gate a) | 11112,19560:11128,19880 | 173/126/64 | 150/87/47 |
| bare diffusion in the gap between lines A and B (the big VCC diffusion) | 12400,18728:12780,18740 | 167/134/82 | 141/123/72 |
| field in the same gap | 12300,18728:12365,18740 | 163/136/79 | 149/120/73 |
| bare diffusion in a 23 px gap (column 1's, between `ck_n2`'s strap and the column's metal) | 10243,19267:10275,19280 | 176/141/88 | 143/120/73 |
| open diffusion above columns 3 and 5 | 10386,19230:10420,19284; 10527,19230:10562,19284 | 176/139/86; 173/137/86 | 147/119/76; 158/135/73 |
| field in the 30 px gap between the VSS metal and `ck_out`'s vertical | 10818,19450:10839,19800 | 166/142/86 | 144/116/77 |
| open field east of the right array | 10650,19500:10750,19700 | 162/138/88 | 144/116/76 |
| open diffusion, driver logic | 11060,19600:11100,19840 | 164/138/88 | 134/117/76 |

So here poly has blue 55-64 in chip 2 and 43-47 in chip 1 (green 110-126 and 79-90), bare ground of either kind 79-88 and 72-77
(green 132-142 and 116-135), in gaps as in the open. The tool's limits lie between: blue 70 (chip 2) and 60 (chip 1). Chip 2's limit is tight in the driver logic, where certain
poly (gates a, b1, b2, c1) reads blue 70-72 on stretches: `--seg 20` lists 18 pieces against 6, every one of them poly in chip 1
(blue 39-53) or inside a box (review round 8). A listed piece is read in chip 1 before it is taken for bare ground.

`.venv/bin/python tools/clock_r21.py gaps`: every `P` item of the file, cell copies included, in pieces of at most 60 px; of each
piece the pixels 4 px or more inside the item, 5 px or more from every drawn metal, not metal-yellow and not dark. 497 pieces:

- **400 read (25 px or more in a shot) and below the limit in both shots**: poly. Among them every finger of the output stage
  along its whole length in its 20-27 px gap between two column metals (s1: 141-177/114-124/55-60 in chip 2, 145-162/84-101/45-52
  in chip 1, ten pieces; s2-s5, F1-F3, group A's two fingers and its short third finger alike), the column x 12280-12296 between
  V3 and V4 (165-169/118-119/58-59; 140-143/81-82/43-47), g6's load plate and its arm, the gates of the driver logic south of the
  rail, and group A's gate bar.
- **6 listed (median blue at or above a limit)**, each the part of a poly that lies inside its own buried-contact box, where
  poly on bare silicon reads plain (trap 24), or a pad with a contact: line 44 at g1 and at g5 (the output poly's head in the
  lower box, blue 73 and 76 in chip 2, 54 and 50 in chip 1), lines 548 and 570 (the legs into the tie boxes of load 2 and the
  right load: 71 and 70 in chip 2, 53 and 45 in chip 1), line 372 (the foot of `ck_t`'s load gate in its box: 74 and 66), line
  538 (c2's pad under the end of the `clk_b` line, 35 px beside the contact: 47 in chip 2, 68 in chip 1).
- **91 not read**: under drawn metal (0 px open at 84 of them; 4-22 px at seven, where a poly leaves a metal's edge). These are
  not R21's subject (nothing there is in a gap), but the bands that JOIN fingers under a metal are what `pads`' turn-rounds
  were, so they were read in the clean shot, where metal protected them: poly under metal 209/154/104 (the bar under the driver
  logic's top rail, 11040,19170:11200,19186), diffusion under metal 190/170/120 (11300,19205:11580,19214), field under metal
  162/132/118 (11650,19197:11830,19209). The band joining F1-F3 under the `ck_ga` metal (9876,19333:9914,19349 and
  9946,19333:9984,19349): 222/172/117 and 222/167/117; the join of group A's third finger to finger 1 under the `ck_out` bus
  (9600,19747:9634,19757): 211/158/101; the band joining s3-s5 under the VSS bus (10452,19761:10494,19777 and
  10524,19761:10564,19777): 217/162/110 and 214/157/104; the pad joining s1 and s2 under the top bus
  (10316,19186:10338,19208): 219/170/114. All poly (red over green by 49-55, as the control's 55; diffusion 20, field 30).

The other way round (poly the photos show and no file draws, within 9 px of a metal): `.venv/bin/python tools/amr_r16.py --gaps
9450 18440 13100 19950` lists 14 groups, thirteen "P-not-drawn" 1-8 px wide along an edge line (shoulders) and one "P-on-ground",
the inside of g1's lower box. Nothing undrawn.

### Piece 2. The eighteen buried-contact boxes: framed boxes at a poly's end in the chip-2 shots, none bare diffusion

`.venv/bin/python tools/clock_r21.py boxes` lists the twelve `B` lines and the six copies (g3, g4, g5): none is bright green in
the clean shot (0-8 % of its rectangle; `dpad`'s false box was all green); nine lie in the open (the gate row's six lower boxes, the output stage's three), six
under or between lines A and B, three under the driver logic's line A.

- **The six lower boxes of the gate row** (g1-g6, y 18872-18916, in the open south of the VSS rail; `box_g12_low.png` at 4.4x in
  three shots). Down each box's centre line (`.venv/bin/python tools/wl_edges.py col X 18852 18945 --layers metal,acid,metal1`,
  X = 11291, 11552, 11895, 11422, 11683, 12031) all six read alike within 1 px, in both chip-2 shots: the output's diffusion
  from the north, a heavy line at y 18881-18883 (17-24 in the metal shot, where a field edge is 40-60), a plain interior y
  18885-18900 (125-142/109-119/62-74; red equal to green in the stripped shot, 139-143/133-137/74-84), a double line y
  18905 and 18911-18913, and orange poly on south from y 18915 (155-165/107-116/56-61 in chip 2; 121-135/70-78/36-41 in chip
  1). A buried contact with its poly leaving south, as drawn.
- **The five upper boxes of g1-g5** (y 18721-18766, half in the 23 px gap between lines A and B, half under line B;
  `box_g12_up.png`, `box_g56_up_plain.png`). Along the gap (`wl_edges.py row 18733 ...`): at g1, g3, g5 the plate's poly (blue
  42-46 in chip 2) runs to one heavy line (x 11299, 11560, 11906: 23-30), then 10 px of dark box (73-79/52-57/36-40), a second
  heavy line (25-30) and bare ground (blue 57-74) beyond; no ground between plate and box in either chip-2 shot. At g2 and g4
  the tab on the box is dark (65-67/44-50/30-31 in the stripped shot, x 11359-11372 and 11619-11633) between two heavy lines
  (20-21), and east of it the bare diffusion of the output runs on into the strip with no line (132/103/64 in the metal shot,
  132/107/71 in the stripped shot at x 11380-11421: that stretch is the control for bare diffusion in this gap, and no box
  reads like it). Framed in all three shots at every copy. As drawn.
- **g6's upper box** (`B 12001,18738:12040,18770`; `eof`'s Ambiguity 233; `g6_tie_a.png`, `g6_tie_b.png` at 6.5x in four
  shots). All four shots show a rounded framed box x 12024-12048, y 18744-18766 between the output's neck (x 12010-12022,
  plain: 158-163/139-146/102-104 in the clean shot under line B) and the load plate's arm (x 12050-12058, poly: blue 55 in
  chip 2 in the gap above). `wl_edges.py row 18756 11990 12075`: lines at x 12023-12027 and 12048-12051 in all four shots,
  the interior plain (clean 177/168/123, stripped 166/147/99), one line and no ground between the interior and the arm. So
  the tie is there, a framed box and not a bare end, in the chip-2 shots as in the clean shot; which part of the drawn box
  holds the contact is Ambiguity 233, as it was (the same net either way), and the box and the poly over the neck are left
  as drawn (Not done 4). The bright-green patch at (12032-12038, 18732-18740) in the clean shot is **not** the strip's
  corner, as this said until review round 8: a dark line x 12024-12030 on y 18728-18746 lies between it and the strip in
  `metal`, `acid` and `acid1b` (`px.py row 18734 12000 12060 2 metal,acid,acid1b`: strip to x 12022, the line, then
  144/115/73 in chip 2 at x 12032-12036, the arm's edge at x 12040). It is 8 x 10 px of enclosed bare ground in the gap
  between lines A and B, not poly and joined to nothing; the drawn strip's edge (x 12033) is about 6 px east of the line
  (Not done 4; the same nets).
  **Why the box stays firm, not `?B`** (round 8 could not exclude 4-6 px of field in the 9 px band x 12043-12051 between
  the interior and the arm; trap 46). The guide's rule for one band of 8-10 px between a poly and a box is trap 42's (a
  tie until field is seen in the band), and what may carry it is trap 46's test: field's own colour, or its absence, in a
  shot that shows field, against a control at the place. Chip 1's fringed shot shows field green here: east of the arm,
  x 12060-12064 on y 18752-18760, green is over red by 12-25 (111-136/137-148); in the band on the same rows no sample is
  green over red, x 12046-12052 has red 55-105 over green 19-43 (`px.py row Y 12036 12072 2 acid1,acid --r 0`, Y = 18752,
  18756, 18760), and chip 2's stripped shot has no rebound in it either. So the control passes in the shot used and field
  is not seen; what is not seen is the poly inside the band, as at the tie boxes of g1-g5 (Not done 4), which are firm on
  the same ground. Nothing else ties this plate: its outline was followed all round by `eof` run 73 and run 1.
- **The three tie boxes of the driver logic** (y 19278-19312, under line A; `box_drv_l.png`, `box_drv_r.png`): under a metal,
  so not the picture R21 is about. A heavy frame with two tan cells in the clean shot and a dark frame on the line in both
  metal shots, the three alike. As drawn.
- **The three tie boxes of the output stage** (`box_out_c.png`, `box_out_t.png`, 4.6-5x in three shots; in the open but for
  `ck_ga`'s north edge). `ck_t`'s (10640-10674, 19441-19463): down x 10657 the gate's poly (116/85/42), a heavy line y 19440
  (25), a plain interior (121/128/77 in the stripped shot), a line y 19461, field. `ck_n2`'s (10150-10178, 19445-19468): down x
  10164 poly, a line y 19449 (22), interior (108/99/73), a line y 19468-19469; east of it the tail's two bright-green stripes
  in the clean shot are bare diffusion and are drawn as diffusion (the tail), not as part of the box. `ck_ga`'s (10066-10100,
  19482-19504): down x 10083 a line y 19482-19485 (23-26), interior (84/88/59), a double line y 19503 and 19510, and the gate's
  poly on south (129/91/37 in chip 2: blue 37): the gate row's lower boxes' pattern. As drawn.

### What the re-read rests on, and what it does not

Colour in the two metal shots for the strips, against controls of this block; the frame and the interior in chip 2's two shots
for the boxes in the open; the frame alone for the boxes under lines A and B and under the driver logic's line A, where chip 2's
stripped shot has the metal's ghost. It does not show a poly entering a box under a metal (Not done 4), and it does not decide
Ambiguity 233. The poly's extent under metal is the clean shot's, by colour.

## Run 7 (2026-12-30): re-read item R19 (open areas read as field), two contact lands, the two long metals

Three pieces, one review (round 9). No connection changed (`tools/sameconn.py f9f86585`, the package alone and every file:
connections identical); 48 transistors as before.

### Piece 1: R19 over the whole block (x 9450-13100, y 18550-19950), every file loaded

**The item's tools are not a test here.** `tools/pads_r19.py --sweep 9450 18550 13100 19950` prints its own control: chip 2's
stripped shot is red over green by 8 or more on 93.2 % of the drawn open diffusion and on 27.1 % of the bare ground (tracing
guide, trap 21, last paragraph: the bottom band); `tools/opendiff.py` asks for the same. `tools/wl_open.py 9450 18550 13100
19950 --cal` lists 108 `D-not-drawn` groups, slivers 2-15 px wide along drawn shapes and plain ground (drawn open diffusion
`s` median 49, undrawn ground 27, 90 % point 41).

**What separates them: four shots together** (`tools/clock_r19.py X0 Y0 X1 Y1 --cal`, medians over the block; red minus green):

| | chip 2 metal | chip 2 stripped | chip 1 clean | chip 1 metal |
|---|---|---|---|---|
| drawn open diffusion (151,346 px) | +31 (5-95 %: 19 to 48) | +18 (7 to 42) | -16 (-48 to 34) | +19 (7 to 32) |
| undrawn ground 8 px from any D or P (1,361,824 px) | +23 (20 to 30) | +3 (-3 to 21) | +17 (-5 to 30) | +28 (20 to 33) |

One vote each for metal >= 27, stripped >= 10, clean <= 4, chip-1 metal <= 23. **Control**: of the drawn open diffusion 79.9 %
has three votes or four and 97.9 % two or more; of the undrawn ground 2.3 % and 13.9 %. `--reverse` (drawn open diffusion with
one vote or none, holding a 9 x 9 or a 6 x 6 square): no group.

**At three votes** (`tools/clock_r19.py 9450 18550 13100 19950`): one group holding a 9 x 9 square, x 10887-10914, y 19864-19882
(253 px2), 109 px from any drawn diffusion. Plain ground with no outline in either chip-2 shot; chip 1's clean shot has a mottled
residue there, north of the CLK line's metal (view `r19_a1.png`, 2.6x, three shots). Field.

**At two votes** (`--votes 2`): 60 groups. Each was looked at in chip 2's two shots and the clean shot with every trace outlined
(fourteen sheets, 0.4-3x, `cache/scratch/clock/sh/`). All are plain khaki ground bounded by drawn metal or poly edges, without an
outline of their own; the clean shot is khaki with residue rings there and vivid green on the drawn diffusions beside them (the
pull-up and pull-down diffusions of the driver logic, on the same sheets). They fall in four kinds: (a) the large field pockets
of the wiring region and the driver logic (x 11950-12450, y 19320-19890; x 11420-11520 and 11554-11734, y 19512-19880), where
chip 2's two shots drift toward red (two votes, both chip 2's; chip 1's two shots read field: clean +17 to +23, metal +25 to
+29); (b) ground along a metal's or a poly's edge (the output stage, x 9487-10519, y 18815-19571); (c) the 25 px gap between the
CLK line's metal and the band along the bottom (y 19920-19944, x 9450-12640: narrow strips with dark outlines in the clean shot,
plain in chip 2's shots: the two metals' margins, trap 2); (d) pockets inside a ring of poly (x 11571-11610, y 18891-18952;
x 12252-12283, y 18860-18955).

**Three places measured** (`tools/clock_r19.py --cut`):
- The band y 19852-19878 south of the left pull-down diffusion (x 11139-11382), which the clean shot shows yellow-green at
  x 11140-11250: `--cut v 11200 19800 19890 4` has three votes on the diffusion (y 19800-19844), its edge line y 19848-19852,
  then 0-1 votes to y 19872 (chip 2 stripped +7 to +11, chip 1 metal +20 to +29) and the bar's edge line at y 19880;
  `--cut h 19862 11140 11380 12` has 0-2 votes all along with no edge line at x 11250. Field; the line round it (y 19872-19880,
  turning north at x 11135 and 11385) is the north edge of the poly bar joining a and c2 and of the two columns (4x, three shots,
  `r19_outer2.png`), drawn from y 19888.
- The strip x 11829-11838, y 19598-19764 (3 votes, 9 px wide) between the right half's lower diffusion and the pull-up's:
  `--cut h 19680 11796 11856 2`: diffusion to x 11818, an edge line x 11820-11828, 9 px of lighter ground, a second edge line
  x 11840-11848, diffusion from x 11850. Two outlines with ground between: the two diffusions are apart, as drawn (11821, 11841).
- The strip x 11554-11562, y 19512-19562 (9 px): `--cut h 19535 11544 11596 2`: strip S's edge line x 11546-11552, 9 px of
  ground, a dark band x 11564-11578, the gate node's column x 11580-11586. Too narrow for a feature and between two edge lines;
  the column is drawn x 11571-11590 (Not done, 6).

**Limits.** Nothing under metal or within 9 px of it; a strip under 9 px wide beside a drawn shape is seen only as a sliver
(the three above are those of 9 px); chip 1's shots are registered to about 1 px. The scan says nothing of poly.

### Piece 2: the lands of T1's and T2's VCC contacts (x 12680-12730, y 19160-19215 and y 19315-19365)

Both lie under `padring`'s VCC leg, the supply ends of the two island strips. Drawn until now as the plain strips' ends at
x 12712. Read in chip 1's metal shot and the clean shot at 3x (`r19_t12.png`, `ov_t12.png`) and by profiles
(`tools/t.sh clock px.py`, clean shot / chip 1 metal):
- **T1**: the strip widens east and south round the contact. East edge line x 12726-12730 (`row 19185 12704 12748 2`: tan to
  x 12722, dark 12726-12730, green beyond; the same at `row 19204`); north edge of the east part y 19162-19166
  (`col 12720 19146 19220 2`: pink field above, tan from y 19168), south edge y 19210-19214 (`col 12705` and `col 12720`), west
  edge of the south part x 12678-12680 (`row 19205 12664 12700 2`). At y 19150 the strip still ends at x 12712
  (`row 19150 12696 12740 2`). The line at y 19194-19198 on x 12705 is the contact's ring, not an edge (tan on both sides of it,
  and no line at y 19205 between x 12684 and 12700 in the clean shot). Drawn: `D 12681,19165:12726,19210`.
- **T2**: the strip runs on east to the edge line x 12726-12730 (`row 19340 12704 12748 2`), between edge lines y 19314-19316
  and y 19362-19366 at x 12722 (`col 12722 19300 19380 2`); no part south of the strip. Drawn: `D 12708,19318:12726,19362`.
Both are VCC diffusion on VCC diffusion: no net, transistor or port changes.

### Piece 3: the two long metals east of x 12900, re-read (Not done, 5, since run 2)

`clk_b`: from `inrow`'s end contact (14063,18535) south on x 14052-14075 to y 18875, west on y 18852-18875 to x 13663, south
on x 13663-13688 to y 19071, west on y 19047-19071 to V5's pad (12569,19057). `clk`: y 19093-19115 from x 13880 to V6.
- Two-chip metal test along every segment (`tools/tl5_tracks.py h 19059 12560 13690`, `v 13675 18850 19072`, `h 18863 13660
  14076`, `v 14063 18520 18876`, `h 19104 12600 13882`): no stretch of 25 px without metal in both; what it lists is the two end
  contacts, the poly column of island B3 under both lines (x 12836-12868), the corners, and edges beneath (8-10 px).
- Flanks (`tools/eof_marm.py h 19059 12600 13660 --w 23`, `h 19104 12880 13870 --w 22`, `v 13675 18880 19040 --w 25`,
  `h 18863 13700 14040 --w 23`, `v 14063 18560 18840 --w 23`): no flank without its edge line; no arm.
- Views in both metal shots and the clean shot: x 12800-13220 at 3x (`lm_a.png`), x 13200-13830 at 2x (`lm_c.png`), the two
  northern legs at 1.35x (`lm_d.png`). Both metals keep their width, with no pad and no ring. They lie over field (pink in the
  clean shot) to x 13570 and over `padring`'s diffusion from x 13572 (and `clk_b`'s legs over the same diffusion, y 18617-18819
  and x 13663-13700), where the clean shot is one flat tan under them (`px.py row 19059 13560 13700 10`, `row 19104 13560 13780
  10`: 191-199 / 173-178 / 124-133, no speck and no hole).
- The dark notch on `clk_b` at (13055-13060, 19042-19050) is a blemish of chip 2 alone (chip 1's metal shot is whole there;
  4x, four shots, `lm_b.png`). Chip 1 has one of its own at (13645,19065).
- `clk` crosses `padring`'s poly column x 13733-13750 without a contact: all three stripped shots are solid poly through the
  centre (`px.py row 19104 13722 13762 3` and `col 13744 19086 19122 3`: clean 222/169/114, chip 1 fringed 213/150/108, chip 2
  171/128/88; no hole), and the metal keeps its width.
- `clk` also crosses a second, wider poly of another package at x 13822-13868 before x 13880 (two bands; found by the reviewer
  of round 9): no contact there either (`px.py row 19104 13816 13874 4`: the clean shot solid salmon, 217-225/161-169/114-117 and
  237-245/166-175/111-122; the metal keeps its width).
Nothing changed.

### Ambiguities of run 7

None new. The scan's limits are under Piece 1.

## Ports

Runs 1 and 2 list the gate row's and the wiring region's, run 4 the output stage's. The driver logic has none of its own (run
3): its seven lines come from the wiring region and the gate row inside this package, its VSS from the vertical metal x
10765-10813 and its VCC from the top rail, whose west end (x 10905) is a plain end.
`ports.d/clock.txt` has the same lines.

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `ck_a` | M | 13070-13090,18711 | out | line A's east end; `trunks`' end contact (13085,18709) and its wire north |
| `ck_b` | M | 12985-13010,18757 | out | line B's east end; `trunks`' end contact (13000,18756) |
| `vss` | M | 13380,18795-18848 | - | the rail's east end; `padring`'s VSS diagonal |
| `vcc` | M | 10862,18517-18668 | - | the band's west end; `bc2`'s VCC plane |
| `vcc` | M | 13050,18517-18668 | - | the band's east end; `busb`'s band runs on |
| `eof_w17734` | M | 11600,18455-18480 | in | bus piece of g5's input; `trunks`' bus line L6 (left piece) from `eof`'s end pad (10895,18468) |
| `ck_g6` | M | 12739,18470 | out | the bus piece's end pad; `eof`'s contact and poly column north, the horizontal counter's L3 |
| `clk_b` | M | 14052-14075,18600 | in | buffered CLK: `inrow`'s metal from its end contact (14063,18535), which this package's metal continues |
| `clk` | M | 13880,19090-19115 | in | the CLK pin node's metal from the east (drawn to x 13880; the pin's node wire goes on) |
| `vcc` | D | 12690,19183 | - | island T1's strip: its contact lies under `padring`'s VCC leg (piece `vcce`) |
| `vcc` | D | 12690,19337 | - | island T2's strip, the same |
| `vcc` | D | 12435-12495,19960 | - | island BI's strip runs on under the VCC band; `padring`'s contact (12461,19985) |
| `vcc` | M | 12088-12140,19960 | - | the VCC metal of the wiring region meets the band along the bottom |
| `ck_out` | M | 9390,19240-19262 | out | the main clock leaves west; `trunks`' metal from x 9390 (its branches N and B) |
| `ck_out` | M | 10845-10865,19310 | out | the pad of the cross-under's upper contact; `trunks`' metal north to its corner contact (10853,19015) |
| `clk` | M | 9455-9475,19902 | in | the CLK line's west end: `trunks`' vertical x 9458-9478 turns onto it and goes north to the wide poly at (9467,19335) |
| `vcc` | M | 9385,19102-19148 | - | the output stage's VCC feed from the west; `bc2`'s `M 9285,19099:9390,19148`, the ring east of the VCC pad |
| `vcc` | M | 10680-10724,18795 | - | the VCC metal of the `ck_t` load begins at the south edge of `bc2`'s VCC plane (its tab `M 10680,18785:10720,18812`) |

`tools/ports.py --prefix clock`: `ck_a`, `ck_b` and `vss` meet `trunks`' and `padring`'s ports under the same
names. Two meetings it lists with differing names are not joins: the band's west end and `eof`'s pad
(10897,18469), which lies 48 px north of the band under a bus line; the band's east end and `trunks`' `ck_a`,
which is line A 32 px south of the band. `tools/openports.py --prefix clock`: no open end.

## Review

**Round 1: full review of the gate row** (run 1's piece; 2026-12-22 15:56 +0000; one fresh agent, Claude Fable 5.2, 27 images in
`cache/scratch/clock/review-1/`), at commit f585e98e. Covered: g1-g4 (both cells and their copies, g5 where
`ckg_t` changed), the links, the two drops, the contacts, lines A and B across the loads, the two line contacts
and their wide polys, the bus pieces, the VSS arm, the removed `?` items, the ports. Told to suspect: every
contact (drawn from the metal shot in November; trap 26), above all g2's and g4's output pads where chip 2's
stripped shot is unclear; hidden contacts of lines A and B on plates and tie boxes and at (12235,18757); the
load ties under and between the lines; the narrowed tie box of `ckg_t`; `ckg_s`'s tongue (diffusion or not, one
piece with the ground box, the edge across the gate, trap 29); the poly columns 16 px apart at g1 and g3 and
the links' neighbours; the VSS arm (one metal, no contact, its corner); anything undrawn.

What it checked (4x and more in two or more shots, `px.py`, `textmap.py`, `railprof.py`, `opendiff.py`,
`clock_hole.py`, the extraction) and found as drawn: the contacts (11419,18947) and (11681,19080) (ring and
bright centre in both metal shots, green hole in both chip-1 stripped shots; chip 2's stripped shot blotted
there); no contact of line A or B on any plate, tie box or strip of g1-g4 (line B dim, red 134-169, over the
boxes against 205-226 at the controls), none at (12235,18757) or (11419,19010); field between g1's and g2's
boxes, between the two wide polys at x 12197-12209, between the columns 16 px apart at g1 and g3, between the
two input links, and between line A's pad and `ck_out`'s poly; the tongue at g2 and g4 (chip 2's stripped shot
red minus green 18-28 against 0-5 on field; one piece with the ground box: a 4 px dark band at the rail's edge
against 10-12 px where field lies south), none at g1, g3, g5; the ties (under line B no field colour between
g1's plate and its box at 1 px; g2's box open east into the strip) and the output boxes; the copies g3, g4, g5
by overlay; the VSS arm (one metal to x 10766, bare ground west and north of the corner, no contact, nor on the
poly at (10725-10860, 18937-18955)); the bus pieces, the ports (the lines end at x 13092 and 13004), the removed
items (full extraction 0 errors); nothing undrawn in the region. Not checked: the poly's entry into the tie
boxes is not seen directly (chip 1's fringed shot has a green sliver at x 11286-11291 at g1 and g3, read by the
reviewer as poly on bare silicon); g5's input contact (11772,18467) has a dim centre in chip 2's metal shot and
a bright one in chip 1's (judged present; not this run's piece); the other three groups.

Findings, all three confirmed by the tracer with the profiles cited under "Run 1", all **geometry only**, fixed:

1. `ckg_s`'s plate `P 11355,18672:11445,18722` ends over the strip at y about 18713; only x 11357-11377 runs on
   down as the tab, and (11378-11392, 18714-18730) is field. Fixed: plate to y 18713, tab x 11355-11376.
2. `ckg_s`'s box under the rail `D 11322,18800:11435,18850` ends at about x 11420, and the strip's east edge is
   about x 11421, not 11425. Fixed (and the output's diffusion south of the rail narrowed to x 11396-11420).
3. The vertical VSS metal `M 10755,18926:10815,19815` is x 10767-10812. Fixed: x 10765-10813.

Proof that the fixes changed no connection (against the reviewed commit):

```
tools/t.sh clock sameconn.py f585e98e           -> connections identical
.venv/bin/python tools/sameconn.py f585e98e     -> connections identical
```

Round 1 (at f585e98e): no findings that change a connection.

**Round 2: full review of the wiring region** (run 2's piece; 2026-12-22 16:44 +0000; one fresh agent, Claude Fable 5.2, 25 images in
`cache/scratch/clock/review-2/`), at commit b1bfa27b. Covered: the six nets' routes with their 20 contacts, the
six islands, the big VCC diffusion and its necks, the crossings without a contact, the two metals that leave
east, the two new ports. Told to suspect: a contact of the pad on the gate or a buried contact at each of the
six islands (controls: certain contacts on poly, the gate row's load ties); T2's gate net (the corner under V3's
east edge line, the gap between V2's pad and V3, a join to line B's bar, the row going on); line B's thin poly
east to T1; the three-way pads at V4's top, V3's foot and B2's foot (B2's column moved 14 px); the three contacts
with no green hole in the clean shot; a one-track step of the bars under the VCC metal and of the wide polys
under the VSS rail; hidden contacts at the crossings; anything undrawn; the east metals, seen at 1x only.

What it checked (3.8-6x in four shots, `px.py`, `textmap.py`, `clock_hole.py`, `eof_tee.py`, `eof_marm.py`,
`busl_mdrawn.py`, `opendiff.py`, `follow.py`, the extraction) and found as drawn: all six islands (one ring,
wholly on the stub; both chip-1 stripped shots solid poly over each gate, green minus red -19 to -53, against
+26 to +61 at 18 certain contacts in the fringed shot; one edge line between gate and stub, unlike the
heavy-outlined boxes of the two load-tie controls; the pads isolated, the gate polys ending free with field
beyond); T2's gate on line A (10 px of field at y 19268-19278 between line B's bar and the column's top in all
five shots; line A's bar poly in the gap between V2 and V3 and salmon under V3 where V4 has pink; the row goes on
neither west under V3 nor east past x 12452); line B's thin poly continuous to T1 with no branch on 22 rows and
columns; all 20 signal contacts (a hole in chip 1's fringed shot and a ring in both metal shots, the three
without a hole in the clean shot among them); no contact at any crossing, nor between the VCC metal and the
bars; the bars straight under the VCC metal, three in and three out, and the two wide polys straight and apart
under the VSS rail; the pads at V4's top, V3's foot, B2's and B3's feet; the VCC diffusion (nine rings, one
diffusion through the metals' gaps, no edge line across the three necks against a control at x 12500); the two
east metals (no arm, no contact but (12857,19104); the follower's 19 contact candidates are edges underneath);
nothing undrawn on 15 cuts; the full extraction with 0 errors and the six island transistors as claimed. Debris,
not features: blobs on V6 at T2's strip (in both chips, at different x), on V1 at (12178,19194) in chip 2, and
between the wide polys at (12200,18782) in chip 1's metal shot. Not checked: the 5 px under V3's east edge line
at the corner (12277-12281, 19283-19304), seen in no shot (the join rests on the aligned edges and on the clean
shot having no dark line there); "no contact on the gate" in chip 2 rests on its metal shot alone (its stripped
shot does not tell a hole from poly under a pad); the east metals between x 12900 and 13540 were seen at 1.25x
and with the text tools; nothing west of x 11950.

Findings, all three confirmed by the tracer, all **geometry only**, fixed:

1. V6 `M 12600,19093:12630,19912` is x 12601-12624 (`px.py row 19600 12590 12640 3 metal,metal1`: edge lines at
   x 12599-12602 and 12623). Fixed.
2. The CLK metal along the bottom `M 12170,19888:12630,19912` is y 19893-19915 (`px.py col 12400 19878 19924 3`:
   edge lines at y 19890-19893 and 19914-19917). Fixed: y 19892-19915.
3. B3's strip `D 12745,18840:12800,18968` ends east at x 12790 (`px.py row 18870 12732 12812 4`: edge lines at x
   12744 and 12788-12792). Fixed: to x 12792.

Proof that the fixes changed no connection (against the reviewed commit):

```
tools/t.sh clock sameconn.py b1bfa27b           -> connections identical
.venv/bin/python tools/sameconn.py b1bfa27b     -> connections identical
```

Round 2 (at b1bfa27b): no findings that change a connection.

**Rounds 3 and 4: full review of the driver logic, in two halves** (run 3's piece, 16 transistors; 2026-12-22
17:25-17:46 +0000; two fresh agents started together, Claude Fable 5.2), at commit 6f3fef57. Round 3: the west
half, x 10850-11460 (21 images in `cache/scratch/clock/review-3/`); round 4: the east half, x 11440-12060 (13
images in `cache/scratch/clock/review-4/`); both checked the eight wires that cross the split at x ~11460 (top
rail and VCC diffusion, lines B and A, `ck_clkn`'s poly, the VSS rail, the `clk_b`, `ck_g2` and CLK lines) and the
field between `ck_clkn`'s column and the VSS tongue. Covered: both pull-ups with their field islands, the three
loads and ties, the necks, both output boxes and strips, the eleven gate columns and their steps, the pull-down
along `ck_clkn`'s poly, every contact, every crossing without one, the rail's east end and tab, the lines east to
x 12060. Told to suspect: the box on each pull-up's gate (buried contact, diffusion or field) and whether both
sides pass it; the three tie boxes under line A (a contact of line A; whether the diffusion enters); the redrawn
pull-down along the N2 poly (tongue, triangle, wedge, the mirror neck's place, where the channel ends under the
rail); the output strips; the necks between the poly blocks; the gates' steps; c1's end; the bar under the top
rail; the `ck_g2` leg lying on S; the contact (11922,19188); the green strips under the VSS rail; the rail's end.

Checked by them at 3.6x and more in two to four shots and with the text tools (`px.py`, `textmap.py`,
`clock_hole.py`, `clock_polyrow.py`, `railprof.py`, `opendiff.py`, `unsure.py`) and found as drawn: **both gate
boxes are not buried contacts** (the poly through them is ordinary orange in chip 1's metal shot, 145-146/64-79/
36-48, against 120-122/117-119/71-81 at the centre of the control box (14536,14941); the outline is 6-8 px like a
diffusion edge, against 9-14 px at the gate row's boxes; both columns pass each box with no line across; the second
channel exists); the three tie boxes carry no contact of line A (alike, unlike (11030,19298) and (12048,19295)),
and each is entered by its finger's diffusion; the pull-down along `ck_clkn`'s poly (tongue, triangle and wedge
are diffusion, the wedge one with the foot and the column with no line across, both sides end at y 19426-19432, S
over field south of it, the mirror-neck band field and closed at the top); two edge lines with field between at
the split on every row, so `ck_clkn` and vss are apart; the green strips are narrow field (greenish in the open
too, no ring); the left neck has field with two edge lines on each side on y 19334-19360; gate steps and column
order (five and six poly columns under the rail and south of it); c1 ends over field, both b2 on their pads, both
b1 free at y ~19866; the two bars under the top rail and the two under the CLK line each one poly with no contact;
every listed contact present, no contact at any listed crossing, under the tab, or on S under the `ck_g2` leg;
lines A and B end plainly at x ~10915; the rail's end, the tab, the six lines and the top rail east to their
contacts; nothing undrawn (`opendiff.py`), no uncertain net. Not contacts: a chip-2 blemish on the top rail at
(11848,19183), a speck in the clean shot at (11936,19251). Not checked by either: the overlap of poly and
diffusion inside the tie boxes; the ground inside the gate boxes by colour (it matches neither field nor
diffusion: the reading rests on the ordinary poly and the single closed outline; field or thin oxide gives the same
connections); poly continuity under the gate box's two outline bars (8 px each); continuity directly under the
edge lines of line A and the rail; whether the 89/40 device is depletion; the top rail's contacts one by one; the
contact (10985,19901) west of the group (the output stage's, Not done).

Findings, all eight confirmed by the tracer in the photos, all **geometry only**, fixed:

1. (Round 3) The VSS feed `M 10755,19338:10960,19385` runs on east to x ~11002 over the left pull-up's VCC side
   and gate (`px.py row 19350 / 19362 10940 11020 5 metal,metal1`: bright to x 11000 in both chips; `col 10985`:
   one metal from y 19340 into the rail), no ring or pit. Fixed: to x 11002.
2. (Round 3) The `ck_clkn` column east of c2 ends at y ~19462, not 19505 (`px.py col 11438 19440 19520 4`: tan to
   y 19456, edge line 19460-19472, pink field under the `clk_b` line; `row 19474`: no tan east of c2). Fixed: the
   diffusion under the rail is drawn to y 19464, and south of it only west of c2's pad; c2 is 96/24 (was 147/24).
3. (Round 3) The two left fingers' feet end at y ~19310, not 19325 (`px.py col 11270 / 11310 / 11420 19296 19332
   3`: edge line y 19308-19314), and only the necks go on (`col 11292`: redder than field below). Fixed: fingers
   to y 19312, necks from y 19308.
4. (Round 3) The contact on the left b2's pad is at about (11270,19582), not (11277,19573) (`clock_hole.py`: hole
   at (11266-11269,19585) in both chip-1 stripped shots, bright centre (11272-11275,19581-19583) in both metal
   shots). Fixed: (11272,19581); it is on the pad and under the line as before.
5. (Rounds 3 and 4) `ck_clkn`'s poly `P 11366,19218:11512,19270` is narrower east of x ~11472: y 19244-19266
   there, with field in the open north of it (`px.py row 19230 11440 11520 5`, `col 11484`). Fixed: two rectangles.
6. (Rounds 3 and 4) The three load gates' north edge is y ~19227, not 19218, and the south edge ~19266 (`px.py col
   11290 / 11450 / 11575 19210 19280 4`: tan to y 19222, poly from 19230 to 19262). Fixed: y 19227-19268 (41 long,
   was 52).
7. (Round 4) The right output pad box reaches up to y ~19203, not 19224: one diffusion with the inner diffusion
   up to the top rail's south edge (`px.py row 19212 11800 11875 5`: tan from x 11820 to 11862, pink west of it).
   Fixed.

(Round 3's item 5 and round 4's items 2 and 3 are items 5 and 6 here.) The first fix of item 2 let the lower
diffusion touch c2's pad (an extraction error, "1 diffusion terminals"); it now ends at x 11380, west of the pad.

Proof that the fixes changed no connection (against the reviewed commit):

```
tools/t.sh clock sameconn.py 6f3fef57           -> connections identical
.venv/bin/python tools/sameconn.py 6f3fef57     -> connections identical
```

Round 4 (at 6f3fef57): no findings that change a connection.

**Rounds 5 and 6: full review of the output stage, in two halves** (run 4's piece, 14 transistors; 2026-12-22 18:25-18:47
+0000; two fresh agents started together, Claude Fable 5.2), at commit 6eb8673d. Round 5: the west half, x 9380-10060 (groups A
and B, `ck_ga`'s load, the ports on the left; 17 images in `cache/scratch/clock/review-5/`); round 6: the east half, x
10060-11000 (group C, the right array, the `ck_t` load, the `clk` path, the cross-under, the supplies' north ends; 16 images in
`cache/scratch/clock/review-6/`); both checked the six wires that cross the split at x 10060 (the `ck_n2` strap, the VCC spread,
the VCC metal south of col C1 into `ck_ga`'s load, the VSS bus, `ck_out`'s lower run, the CLK line). Told to suspect, west: the new
load's tie box (a buried contact, and col B4's diffusion entering it) and whether B4's diffusion reaches the new gate or field lies
between; a contact of the VCC metal on or beside the box; group A's third finger (a channel or poly over field) and its join to
finger 1; the gap between group A's gate end and the F band under the `ck_ga` metal; the contacts on poly taken from the metal
shot, (9810,19337) and (10005,19211); every crossing of a metal over another net's poly or diffusion; the gap between `ck_out`'s
line and the VCC vertical at y 19240-19262. East: group C's tie (one diffusion with the tail, or a poly end beside a separate
diffusion) and the tail's join to col C2; the `ck_t` load's tie where chip 1's clean shot is shifted; the two gate heads where the
`?B` stood; the tops of s3-s5 under the `ck_t` bus, col 2's strap over s1 and col 1; the `clk` column under the VSS bus and the
`ck_out` line and the bar's contact; the cross-under's two contacts; the diffusion's top edge and each column's net; the north ends
of the VCC and VSS metals. Both: anything left out.

Checked by them at 4-7x in two to four shots and with the text tools (`clock_rows.py`, `clock_hole.py` against both controls,
`px.py`, `textmap.py`, `opendiff.py`, `unsure.py`, the extraction) and found as drawn: `ck_ga`'s load, its tie at the head on
B4's tab and the VCC metal over it without a contact off the VCC side; the third finger a transistor; field in the gap; every
listed contact present and no contact at any listed crossing; the metal gaps; the ports at x 9390 and 9455; **the `ck_t` tie**
(col 6's edge line x 10636-10638 absent on the box's rows in both metal shots and chip 2's stripped shot, one 7 px line and then a
plain centre); **group C's tie** (agreed; the evidence restated, finding 5); both gate heads solid poly with no box in all three
stripped shots; the tops of s3-s5 end at y 19203 under the bus with no hole and the diffusion's top edge is at y 19221; both pad
contacts of s1/s2; cols 4 and 6 continuous with the top bus, 3 and 5 stopping 40 px short of it, 1, 3 and 5 running into the VSS
bus, 2, 4 and 6 stopping short of it; col 2's strap continuous to C2 with no contact over s1 or col 1; the `clk` band, column and
bar one poly with no hole under the VSS bus or the `ck_out` line, and the contact (10985,19901) with a hole in all three stripped
shots; both cross-under contacts, solid poly under the VSS branch; the supplies' north ends; C1 fed by the spread and 12 px clear
of the `ck_n2` strap; the crossings at x 10060; nothing undrawn under the long metals. Not checked by either: the poly-on-diffusion
overlap inside any tie box; the implant; metal continuity directly under a few edge lines; chip 1's clean shot at the `ck_t` tie
(shifted, not used); chip 2 where it is dark over F1's foot; the chip-1 blot on `ck_out`'s vertical at y 19590-19670 (read from
chip 2 only).

Findings, all confirmed by the tracer in the photos, all **geometry only** (1-4 and 6-11) or evidence only (5), fixed:

1. (Round 5) Group B's active area is taller than drawn: its edges cross F3 at y 19368-19374 and 19758-19764, with nothing at y
   19735 (`clock_rows.py col 9996 10006 19350 19400` and `... 19722 19790`, `col 9955 9975 19722 19790`: tan in the clean shot to
   y 19760 under col B3; `fx_Btop.png`, `fx_Bbot.png`). The feet of F1-F3 end at y 19778-19780 (`col 9925 9935 19750 19795`).
   Fixed: `D 9805,19372:10048,19760`, the three fingers to y 19779 (388 wide, was 345).
2. (Round 5) The band joining F1-F3 ends at y ~19356, not 19372 (green field between the fingers on y 19356-19368 in the clean
   shot, `fx_Btop.png`). Fixed, with the `ck_n2` poly above it (x 9975-10013, to y 19350).
3. (Round 5) The `ck_n2` pad's contact hole is x 9980-10001, not 9993-10017, and the pad's metal begins at x ~9965
   (`clock_rows.py row 19208 19216 9950 10030`: ring lines at x 9978 and 10003; `fx_spread.png`). Fixed; the contact is on the
   poly and under the pad as before.
4. (Rounds 5 and 6) The VCC spread's upper edge is y ~19254 east of x ~9927 and its lower edge y ~19307 east of x ~9873
   (`clock_rows.py col 10000 10010 19185 19315`, `col 9880 9890 ...`, `col 9680 9700 19296 19346`; `fx_spread.png`). Fixed: two
   rectangles; col C1's metal from y 19254.
5. (Round 6; evidence only) The notes' table for group C's tie compared rows that include the box's top outline; on the centre
   rows y 19457-19462 the two metal shots do not separate the cell from field. Re-measured by the tracer (same numbers) and the
   table and the text corrected in "Run 4"; the tie stands on the clean shot, chip 2's stripped shot and the tail's edge lines.
6. (Round 6) The `ck_n2` strap is y 19203-19231 (drawn 19195-19228; `col 10070 10090 19185 19315`). Fixed.
7. (Round 6) The VCC metal over the `ck_t` load is already x 10655-10729 at y 19188-19200 (`row 19188 19200 10636 10740`); drawn
   wide only from y 19218. Fixed: wide from y 19183.
8. (Round 6) The band joining s3-s5 is y 19756-19782 (`col 10700 10712 19740 19795`: edge lines y 19756 and 19782-19784, the VSS
   bus's upper edge at y 19768-19770 between them). Fixed, with the three feet and the top of the `clk` column.
9. (Round 6) The VSS bus's upper edge steps down at x ~10550, not 10465 (`col 10500 10520 19750 19776`: edge y 19759; `col 10560
   10580 ...`: y 19769); its lower edge steps at x ~10465 as drawn (`col 10500 10520 19795 19830`: y 19823). Fixed: a third
   rectangle.
10. (Round 6) `ck_out`'s lower run is y 19851-19872 (`col 10200 10220 19838 19880`; drawn 19848-19865). Fixed, with the two
    verticals that end on it.
11. (Round 6) The cross-under's contacts are centred on x ~10855 (`row 19418 19426 10835 10875`: metal x 10843-10866). Fixed.

No finding shows a method misleading that the guide's traps do not already name (finding 5 is the outline of a tie box read as
its interior: trap 24). Proof that the fixes changed no connection (against the reviewed commit):

```
tools/t.sh clock sameconn.py 6eb8673d           -> connections identical
.venv/bin/python tools/sameconn.py 6eb8673d     -> connections identical
```

Round 6 (at 6eb8673d): no findings that change a connection.

**Round 7: full review of run 5's batch** (re-read item R11, pieces A-E; 2026-12-24 12:10 -0600; one fresh agent, Claude Fable
5.2, 7 images in `cache/scratch/clock/review-7/`), at commit 4f82c136. Covered: the five contacts of
`tools/padjoin.py --file clock` and the two metal items at each. Told to suspect: at piece C the 6 px dip x 10020-10024
between the strap and the pad (the poly's edge underneath, or a gap; trap 16's "dim is not a colour"), the strap's
continuity to column C2 and C2's top, anything else leaving the pad; at piece D the four dark lines across the strap and
whether the band is metal over the fingers; at pieces B and E the dark band between the spread and each column; at piece A
whether the rail's lower edge line crosses the turn-down. Checked, at 4x or more in two shots and by profiles and text maps:

- Piece C, correct: pad and strap one metal (row y 19223 metal-bright between the hole's wall and the dip, chip 2
  220-226/165-175/81-85 on x 10010-10014); the dip one 6 px line at x 10020-10022 in both chips on rows y 19209-19227, at the
  poly's east edge as chip 1's fringed shot has it and as it runs on south in the open. On rows y 19209-19216 chip 2 alone
  reads orange between dip and hole (148-171/89-114/45-47, like open poly); chip 1's fringed shot decides: pale salmon
  (202-223/133-164) across x 10004-10016 on every strap row, against 46-85/7-23 on the same poly in the open at y
  19234-19250. `follow.py --gap 16` from the pad runs east to a corner (10184,19220) and south into C2, and from x 10100
  west ends in the pad's centre; `tl5_tracks.py h` at y 19210 and 19216: no failure; C2 bright on y 19208-19236 with one 8 px
  line at y 19238-19244 (group C's diffusion top edge); the hole green in chip 1's fringed shot, on the poly; bare ground
  north and west of the pad, nothing undrawn.
- Piece D, correct: the four dips 6-8 px each at the fingers' edges as seen in the open on row y 19428; the band's two edge
  lines cross F1 and F2 in both chips and chip 1's fringed shot is pale on y 19388-19416; no hole over either finger; B3's
  top bright on y 19388-19394 above the first ring.
- Piece B, correct: one line x 10080-10082 on rows y 19288-19290 with metal both sides, against 12 px south of the spread;
  one top edge line. Piece E, correct: one 6-8 px line x 9732-9736 with metal both sides on rows y 19286-19290 in both chips
  (each chip has a blemish west of it, at different rows; the other chip is bright there). Piece A, correct: no edge line
  crosses the turn-down at y 18848; pits in chip 2's stripped shot and a ring in chip 1 at the contact.
- Not checked: the contacts of each column's strip below the first; anything outside the five places.

Findings, both confirmed by the tracer in the photos, both **geometry only**, fixed:

1. Piece D: the strap's lower edge line is y 19416-19418 (`px.py col 9895 19376 19426 2 metal,metal1`: bright y 19390-19412,
   edge lines y 19384-19386 and 19416-19418); drawn to y 19410. Fixed: `M 9805,19385:9980,19415`. (`padjoin.py --file clock`
   now lists a sixth contact, column B1's strip under the same strap: one metal, the strap's own end.)
2. Column C2: its west edge line is x 10168-10172 and its east one x 10214-10216 (`px.py row` at y 19250, 19288, 19325,
   19362); drawn x 10180-10215. Fixed: `M 10174,19195:10215,19400`; the east edge stays at 10215, where `ck_n2`'s strap to the
   left array (`M 10215,19235:10353,19262`) abuts the column. The contact strip is left as drawn (its first hole's centre is
   x about 10186, the reviewer's reading; the strip covers it).

Connections before and after the fixes:
`tools/t.sh clock sameconn.py 4f82c136`: `connections identical`;
`.venv/bin/python tools/sameconn.py 4f82c136`: `connections identical`.

Round 7 (at 4f82c136): no findings that change a connection.

**Round 8: full review of run 6's batch** (re-read item R21, pieces 1 and 2; 2026-12-28 18:05 +0000; one fresh agent, Claude
Fable 5.2, 13 images in `cache/scratch/clock/review-8/`), at commit b53d766f. **The coordinating session started the reviewer from
the tracer's brief** (`cache/scratch/clock/brief-8.md`, unchanged) and passed its report back unedited: in this environment the
tracing agent has no Agent tool. Covered: every drawn poly in the open or in a gap, the four joining bands under metal, the
eighteen buried-contact boxes. Told to suspect: the tool's limits and controls, a bare stretch hidden by a 60 px median, the
fingers' ends, s1 in the gap y 19212-19235, the joining bands read from the clean shot alone; g6's upper box (a tie at all? the
green patch), the upper boxes of g1-g5 and their copies, `ck_n2`'s tie against its tail, the three boxes under the driver logic's
line A. Checked and found correct, at 4x or more and by profiles:

- Every finger and the column x 12280-12296 by the reviewer's own centre-line medians every 8 px in both metal shots; s1 in the
  gap (salmon both sides of the margin bar in the clean shot); the four joining bands salmon throughout (red over green 50-60),
  the pad continuous at y 19184 and 19205; all feet end free, the gate bar ends at x 9640, the third finger's top is y ~19578,
  F1 does not run on under the `ck_out` branch, the 14 px field gap between group A's gate end and the F band stands;
  `wl_open.py` and `amr_r16.py --gaps`: only 1-3 px shoulders; the output strips y 19319-19335 are diffusion.
- The six lower gate-row boxes alike; g1/g3/g5 upper: chip 1's metal shot keeps poly tint up to the core line; g2/g4 alike; the
  three driver boxes alike, their legs poly in the gap; the three output-stage ties framed, none green, the green beside
  `ck_n2`'s box is the tail. g6's upper box: one 9 px band (x 12043-12051) between interior and arm, no rebound in five shots,
  dark red in chip 1's fringed shot where field east of the arm is green.
- **Not checked**: poly actually entering any box under lines A and B or under the driver logic's line A (these rest on the
  band alone); which part of g6's drawn box holds the contact (Ambiguity 233), and a 4-6 px field gap in that band is not
  excluded (trap 46): the box stays firm, for the reason written under "Run 6", Piece 2; the wiring region by image (text
  tools only).

Findings, all four confirmed by the tracer in the photos, all **geometry or wording only**:

1. The green patch at g6 (12032-12038, 18732-18740) is not the strip's corner: a dark line x 12024-12030 on y 18728-18746 lies
   between (confirmed: `px.py row 18734 12000 12060 2 metal,acid,acid1b`, `px.py col 12035 18722 18750 2 ...`). The notes'
   sentence is corrected; the strip's square corner (6 px) is left as drawn and listed in Not done 4 (the same nets; no poly
   or box lies in the patch).
2. g5 lies 4 px east of its `@inst ckg_t 604,-1` (confirmed: g5's edge lines along y 18732 are 606-609 px east of g1's along
   y 18733, g3's 261). Fixed: `@inst ckg_t 608,-1 tag=g5`; the links to its gate and from its output still overlap.
3. The pad joining s1 and s2: lower edge y ~19207 between the fingers (confirmed: `px.py col 10325 19176 19232 2 acid1b,metal`,
   salmon to y 19206, pink y 19208-19216); the feet of s1 and s2 end at y ~19784 (poly to 19782, edge line 19786). Fixed:
   `P 10283,19180:10375,19208`, s1 `P 10280,19200:10300,19785`, s2 `P 10355,19200:10378,19785`. g6's arm ends y ~18766, drawn
   18770: left, Not done 4.
4. The tool's chip-2 limit is tight in the driver logic: written into "Run 6", Piece 1, and the tool's docstring.

Connections before and after the fixes:
`tools/t.sh clock sameconn.py b53d766f`: `connections identical`;
`.venv/bin/python tools/sameconn.py b53d766f`: `connections identical`.

Round 8 (at b53d766f): no findings that change a connection.

**Round 9: full review of run 7's batch** (re-read item R19 over the block, the lands of T1's and T2's contacts, the two long
metals; 2026-12-30 20:02 +0000; one fresh agent, Claude Fable 5.2, 31 images in `cache/scratch/clock/review-9/`), at commit
e5cf6622. **The coordinating session started the reviewer from the tracer's brief** (`cache/scratch/clock/brief-9.md`, unchanged)
and passed its report on unedited: in this environment the tracing agent has no Agent tool. Told to suspect: for piece 1 the scan
itself (what lies within 9 px of a metal, strips under 9 px, a diffusion the thresholds miss among the two-vote groups, judged at
0.4-3x), the band y 19852-19878 at x 11140-11250, the two 9 px strips, the pockets inside a ring of poly; for piece 2 whether T1's
south part is one diffusion with the strip, the lands' edges under a wide metal, a south part at T2; for piece 3 a contact over
`padring`'s diffusion or over a poly column, the three corners, a branch on a flank, the stretch x 13800-13880 of `clk`.

Checked and found correct:
- Piece 2, at 4.5x in all four shots: T1 is one tan area with one outline in the clean shot (north edge stepping down at
  x ~12712 to y ~19164, east to the line x 12727-12732, south to y 19211, west to x 12680, back up into the strip), no line
  between strip and land but the contact's ring, nothing east of x 12730. T2 ends at the line x 12727-12731 between y ~19313 and
  19365, with no south part. Both `sameconn.py` runs: connections identical.
- Piece 3, the whole length at 3x in both metal shots and the clean shot, x 13700-13900 at 6x: both metals keep their width, no
  ring, pad, arm or break, the three corners plain, the flanks bare in both chips; over `padring`'s diffusion the clean shot is
  tan without pits; `clk` over the poly column x 13733-13750 solid salmon through the centre (214-224/158-171) against a
  near-neutral hole at V6; `clk_b` over B3's column solid, no pad; the notch at (13055,19045) in chip 2 only.
- Piece 1: the tool's figures reproduce exactly (79.9 / 2.3 %, 97.9 / 13.9 %, one group at three votes, 60 at two, `--reverse`
  none). The strip x 11829-11838: two separate edge lines (x ~11824 and ~11843) with lighter ground between on rows y 19490,
  19532, 19572 (under the metals), 19620 and 19700. The band y 19852-19878: a column at x 11215 matches certain field at x 11330
  in all four shots, below a full edge line at y 19847-19853. The strip x 11554-11562: between the poly column's east line and
  the diffusion's line (x 11565-11571), ground west of the poly plain, so no transistor either way. The pockets inside poly:
  the colour of the ground outside in all four shots. The wiring region's pockets, the output stage's groups, the square at
  x 10887-10914 and the gap y 19920-19944: plain ground with no outline in chip 2's shots. The left pull-down's outline in chip
  2's metal shot matches the drawing.

Findings: none. One remark, a comment only: `clk` crosses a second, wider poly at x 13822-13868 before x 13880 that the brief
did not name; no contact there (clean shot 214-242/158-175, solid; the metal keeps its width). Checked by the tracer
(`px.py row 19104 13816 13874 4`) and written into "Run 7", Piece 3. No file but the notes changed after the round.

Not checked by the reviewer: about 45 of the 60 two-vote groups one by one (seen only on views at 0.7-2x); anything under metal,
or in gaps under 9 px beside metals, but one gap (x 11218-11230, y 18900: field by chip 2); the top logic (y 18600-19150) only
at 2x in the clean shot.

Round 9 (at e5cf6622): no findings.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- The coordinator's geometry list above is worked off by runs 1-4, but for what Not done names.
