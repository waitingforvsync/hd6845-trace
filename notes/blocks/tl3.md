# tl3: top-left random logic, strip 3 (x 3533-4250, y 2500-6350)

Trace: `trace/tl3.txt` (`@requires tl1`, which requires `tla`). Views: `cache/scratch/tl3/`.
Started 2026-11-17 16:52 -0600 (Matt Godbolt's second session; the first holds `tl2`).

The strip holds the **middle cluster** of the row counter's step logic (`notes/blocks/tla.md`
names it: "the same construction 1042 px east"), the poly rows above it and the bus rows
below it. `tla` drew three things in it: the unit that makes `rcs_in1` (4081,4072), the
inverter `rcs_mu` (4050,3374) and the unit `rcs_mn3852` (4081,3852), with the VCC rail
x 3824-3868 and the east VSS rail x 3992-4041.

## Status

2026-11-29 12:56 +0000 (**run 22**, Tom Seddon, on Claude Fable 5.2; one piece, `er`). **The east VSS rail (x 3995-4045) is
cut end to end, y 2600-5320, as run 19 cut the other two rails: no box and no contact is undrawn under it, and no
connection changed.** Seven columns (x 3999, 4006, 4013, 4020, 4027, 4034, 4041) in the clean shot and both metal shots,
each dark line matched against the drawn edges of every trace file by a scratch tool, and the whole width scanned for
contact holes in the clean shot. All fourteen contacts on the rail have a ring and a bright centre in both metal shots
and a hole in the clean shot; every strip that enters the rail from the west is flat tan into its box. Two box ends
moved to their edge lines (geometry only): **the lower VSS box of the `tl3_enor` copy e5 ends at y ~5170 and its
contact is short** (the cell had copied e3's box, which runs on into the NOR's column, and its long contact: the two
lines are now drawn per copy), and the VSS box below gate 2 of the NOR at y 4345-4514 ends at y ~4518 (was 4512).
**One thing is not explained: a round dim spot about 15 px across at (4018,3305) in both metal shots**, on the rail over
field, with nothing under it in three stripped shots (Ambiguity 17; it joins nothing). No transistor, no net;
connections identical; 1,025 of 1,464 equations firm and 1,222 uncertain items, as before. Review round 25 (full): no
findings that change a connection (one more edge moved: the west edge of latch C's upper stack, x 4015, was 4008).
Details: Logic, "The east VSS rail end to end (run 22)". Left in the strip: what these photos do not settle (the twelve `?M` stretches of the
two thin metals: AMB-032, AMB-033).

Earlier status (2026-11-29 12:11 +0000, **run 21**, Tom Seddon, on Claude Fable 5.2; three pieces, `ocu`, `on2`, `oe1`). **The other three output boxes of
the east column are read from numbers at their own places: no connection changed.** They are the boxes whose poly is
only a stub: latch C's upper node box ((4081-4108, 4705-4736)), the box of the NOR at y 3450-3660 ((4074-4110,
3534-3572)) and E1's ((4076-4114, 2972-3010)). At each, three things were read: that the stub is closed all round (so
the box joins the node to nothing), that the box is open to the node, and what the thin metal over it shows. (1) **All
three stubs are closed**: an outline on every side, plain ground beyond the round end in both metal shots, the same on
the stub's rows and off them. **E1's stub reaches x ~4125, not 4110 as drawn, and begins at y ~2970, not 2981** (the second found by the review): redrawn (`P 4090,2970:4125,2999`;
geometry only, it meets nothing). (2) The NOR's box is open to its column as e3's, e5's and the link's are (line, cell,
line, centre in four shots; the column's field edge line absent on the box's rows). Latch C's upper box lies under
the thin metal x 4077-4089 like the lower one, and like it is read in the clean shot alone. **E1's box is the build
of the south inverter's box, and reads as that control does in four shots; the clean shot alone has 10 px of dark
where the control has a line of 4 px and a cell** (not explained; Ambiguity 16). (3) Nothing new on the thin metals over the
boxes: over latch C's upper box both metal shots have a bright stripe 4-5 px wide, the same one as over the lower box
(not a contact: no hole, no pad); the stretches over the other two boxes stay `?M` (AMB-033). No transistor, no net;
connections identical; 1,025 of 1,464 equations firm and 1,222 uncertain items, as before. Review round 24 (full): no findings that change a connection. Details: Logic, "The
output boxes of latch C's upper unit, the NOR at y 3450-3660 and E1 (run 21)". Left in the strip: the east VSS rail's
centre line not yet cut end to end, and what these photos do not settle (the twelve `?M` stretches of the two thin
metals: AMB-032, AMB-033).

Earlier status (2026-11-29 11:29 +0000, **run 20**, Tom Seddon, on Claude Fable 5.2; three pieces, `oe3`, `oe5`, `ocl`). **Three of the six output boxes of
the east column that were drawn firm from views are read from numbers at their own places, and found as drawn**: the
boxes of the two `tl3_enor` copies (e3's (4084-4110, 4225-4258), e5's 825 px south) and the node box of latch C's lower
unit ((4084-4108, 4837-4866)). All three are a box in a column east of the rail whose output row leaves east. At e3 and
e5 the column's west part (x 4068-4075) runs past the box unbroken from gate 1 to gate 2 in four shots, and the box's
west side is open to it (line, cell, line, centre, as at the two firm boxes that were run 18's controls; the column's
field edge is one line, 20-25 deeper in each shot). **At latch C's lower box the join of the stack's node to the column
lies under the west edge line of the thin metal x 4077-4089, which four shots carry the whole way along: the clean shot
decides** (the field edge, a deep line down to y 4839, is gone on the box's rows: tan right across). No geometry changed
(comments only in `trace/tl3.txt`, and one metal's width after the review: the leg of the arm over e5's box is 17 px wide, not 11), no transistor, no net; connections identical; 1,025 of 1,464 equations firm and
1,222 uncertain items, as before. Review round 23 (full): no findings that change a connection. Details: Logic, "The output boxes of e3, e5 and latch C's lower unit (run 20)". Left
in the strip: the other three output boxes (latch C's upper one, the NOR's at y 3450-3660, E1's: another build, a box
at the end of a node strip with a poly stub), the east VSS rail's centre line not yet cut end to end, and what these
photos do not settle (the twelve `?M` stretches of the two thin metals: AMB-032, AMB-033).

Earlier status (2026-11-29 10:45 +0000, **run 19**, Tom Seddon, on Claude Fable 5.2; three pieces of supply geometry, `nl`, `wr`, `vc`). **The small supply
items of the Not done list are read and closed; nothing found that changes a connection.** (1) The supply feed north of
the link is drawn: one metal x 3648-3762 from `tlb`'s tab at y 2500 down to the link (`M 3648,2495:3762,2600`; a new
`vss` port at the strip's north edge), with no contact on it. (2) **The grey-khaki patch under the west rail at
(3668-3684, 4098-4112) is field**: under the middle of this rail field reads grey-khaki and only toward the rail's
edges pink (the same grading in a certain field gap 170 px south); nothing drawn. (3) The west rail's centre line was
read end to end (y 2640-5340) and the VCC rail's (y 2900-5500): every edge line is the edge of a drawn box; no undrawn
box. One contact was undrawn, a second one on latch A's lower VCC box at (3846,3553): found by the review, added. (4) The VCC box of the west column's inverter ends at y ~4437, not 4470 (field
below it), and has one long contact; NOR 4's VCC box "south of the cell's box" was drawn by run 6 already (latch C's
box). Seven boxes' ends moved by 7-13 px to their edge lines. No transistor and no net added or removed, connections
identical (`tools/sameconn.py`, both ways); 1,025 of 1,464 equations firm and 1,222 uncertain items, as before. Review
rounds 21 (full) and 22 (fix check: no findings). Details: Logic, "The supply items (run 19)". Left in the strip: the five output boxes of the east column not yet re-read from
numbers, and what these photos do not settle (the twelve `?M` stretches of the two thin metals: AMB-032, AMB-033).

Earlier status (2026-11-29 10:12 +0000, **run 18**, Tom Seddon, on Claude Fable 5.2; three pieces, `lk`, `te3`, `te5`). **The link from
the rail NOR's column to its output box is read at its own place and drawn firm** (`D 4070,4412:4102,4427`; it was
`?D 4070,4408:4102,4428`, the notes' Ambiguity 9): on the box's rows the column's field edge line is absent in five
shots, and what lies between the column and the box's centre (two thin lines with a cell between) is the open west
side of an output box, as at the two inverters of this column whose node strips enter their boxes from the west. So
**`rcs_mv` = NOR(`tl3_w4546`, `tl3_e4852`) is FIRM** (`tools/unsure.py --equations`: 1,025 of 1,464 firm, 1,024
before; 1,222 uncertain items, 1,223 before). **The ties of the two `tl3_enor` copies (e3, e5) are read at their own
places and found as drawn** (they had been `tla`'s cell lines moved here): the tie of `rcs_mn3852`'s load mirrored
top to bottom. No transistor and no net added or removed, connections identical. Details: Logic, "The link to
`rcs_mv`'s output box, and the ties of e3 and e5 (run 18)". **No `?D`, `?P` or `?B` is left in `trace/tl3.txt`**: the
uncertain items left are the twelve `?M` stretches of the two thin metals (AMB-032, AMB-033; Not done).

Earlier status (2026-11-29 09:25 +0000, **run 17**, Tom Seddon, on Claude Fable 5.2; three pieces, `tn2`, `tmn`, `tn1`). **The last three
load-plate ties of the east column are read at their own places and drawn firm**: that of the NOR at y 3450-3660
((3926-3955, 3475-3512)), that of `rcs_mn3852`'s load ((3950-3974, 3784-3818)) and that of the NOR at y 4345-4514
((3926-3955, 4456-4491)). None is "another build under the thin metal", as the earlier runs' low-zoom drawings had
them: the first lies in the open (the thin metal ends south of it) and is the build of the tie of the inverter at
y 3655-3745; the third is the first mirrored top to bottom, with the thin metal over its east part; the second sits
on the north end of its tail and reads down its centre as latch C's upper tie does, with the plate's poly coming
onto it from the west. No transistor and no net added or removed, connections identical; `tl3_e3550` =
NOR(`rcs_mu`, `tc2_o5175`) and `rcs_mn3852` = NOR(`rcs_in1`, `rcs_mu`, `tl3_e3712`) are FIRM (`tools/unsure.py
--equations`: 1,024 of 1,464 firm, 1,022 before; 1,223 uncertain items, 1,230 before). `rcs_mv` =
NOR(`tl3_w4546`, `tl3_e4852`) still depends on one item, the link to its output box (`?D 4070,4408:4102,4428`).
Details: Logic, "The last three ties, read at their own places (run 17)". Left uncertain in this file: that `?D` and
the two thin metals' stretches (Not done).)

Earlier status (2026-11-29 08:35 +0000, **run 16**, Tom Seddon, on Claude Fable 5.2; three pieces, `te1`, `ts`, `ti`). **The load-plate ties of the
east column's three inverters under the rail are read at their own places and drawn firm**: E1's ((3909-3938,
3032-3067)), the south inverter's ((3909-3938, 5244-5279)) and that of the inverter at y 3655-3745 ((3909-3938,
3645-3678), which had been drawn under the thin metal: it lies west of it, above the plate). All three are the build
of latch A's lower tie (`tl1_ub`'s, firm since run 13): a box beside a tail of the load's strip, open to the tail.
No transistor and no net added or removed, connections identical; `tl3_w3373` = NOT `ck_out` (latch A's enable),
`tl3_e4635` = NOT `tl3_w5025` (latch C's data) and `tl3_e3712` = NOT `tc2_o5175` are FIRM (`tools/unsure.py
--equations`: 1,022 of 1,464 firm, 1,019 before; 1,230 uncertain items, 1,237 before). Details: Logic, "The three rail
inverters' ties, read at their own places (run 16)". Left uncertain in this file: the three ties of the east column's
NOR units and of `rcs_mn3852`'s load (done in run 17), one `?D`, the two thin metals' stretches (Not done).)

Earlier status (2026-11-29 07:56 +0000, **run 15**, Tom Seddon, on Claude Fable 5.2; two pieces, `cu` and `cl`). **Latch C's two load-plate ties
are read at their own places and drawn firm**: the upper one ((3954-3979, 4673-4709), `tl1_ua`'s tie mirrored) and
the lower one ((3963-3990, 4788-4823), `tl1_ub`'s mirrored), each in place of three uncertain items. No transistor and
no net added or removed, connections identical; `tl3_e4720` = NOT(`rst_ck` AND `tl3_e4635` OR `tl3_e4852`) and
`tl3_e4852` = NOT(`rcs_x1` OR `rst_ck` AND `tl3_e4537` OR `tl3_e4720`) are FIRM (`tools/unsure.py --equations`: 1,019 of
1,464 firm, 1,017 before; 1,237 uncertain items, 1,243 before). One thing is not explained at the upper tie: chip 2's
stripped shot shows a dark bar of 9-12 px under the box's centre where the other three shots show one line (Logic,
"Latch C's two ties, read at their own places (run 15)"). Left uncertain in this file: the six ties of the east
column's units under the rail (three of them done in run 16), one `?D`, the two thin metals' stretches (Not done).)

Earlier status (2026-11-29 07:13 +0000, **run 14**, Tom Seddon, on Claude Fable 5.2; one piece, `pj`). **The join of the
cross-coupled pair is read at its own place and drawn firm**: the bottom end of the vertical poly under the west
rail's east edge (the gate of the second pull-down on `tl3_w3803`) is a foot onto the tie box of the lower unit's
load plate, so that gate is `tl3_w4243` and the pair is a latch, as it was drawn "believed" since 2026-11-17. No
transistor and no net added or removed, connections identical; `tl3_w3803` = NOR(`tl3_w3939`, `tl3_w4243`) is FIRM
(`tools/unsure.py --equations`: 1,017 of 1,464 firm, 1,016 before; 1,243 uncertain items, 1,244 before), and
`rcs_a2` = NOR(`rst_ck`, `tl3_w3803`) is marked only in the name of its first input (AMB-033). Details: Logic, "The
pair's join, read at its own place (run 14)". Latch C's upper tie was looked at and not finished (done in run 15).)

Earlier status (2026-11-29 06:45 +0000, **run 13**, Tom Seddon, on Claude Fable 5.2; three pieces, `tua`, `tub`, `tinv`). **The five
load ties of the west column that were uncertain are read at their own places and drawn firm**: the two ties of
latch A, the two of latch B (copies of `tl1`'s cells `tl1_ua` and `tl1_ub`, whose own tie items stay uncertain:
AMB-026, re-read items R32(c) and R35) and the tie of the inverter at y 4345-4490. No transistor and no net added
or removed, connections identical; `tl3_w3419`, `tl3_w3550`, `tl3_w5025`, `tl3_w5156` and `tl3_w4373` = NOT
`tc1_o3527` are FIRM (`tools/unsure.py --equations`: 1,016 of 1,464 equations firm, 1,011 before). Details: Logic,
"The west column's load ties, read at their own places (run 13)". Left uncertain in this file: the pair's join
(`?P 3704,4182:3728,4204`; firm since run 14), the east column's ties and one `?D`, the two thin metals' stretches (Not done).)

Earlier status, as written then (where it calls these five ties uncertain, run 13 supersedes it):

Traced, extracting (69 transistors of its own, 0 errors), the west column and pieces of the east column:

- **latch A, y 3212-3652**, by placing `tl1`'s two unit cells, with its rows, its two thin
  metals and the cluster's west rail (merged 2026-11-17, db5ab84);
- **three NOR units** (cell `tl3_nor`, 3 transistors each): NOR 1 (y 3688-3872), NOR 2
  (y 3862-4046), NOR 4 (y 4643-4827), with their rows and two metals (2026-11-17 17:16 -0600);
- **the pair at y 4046-4330** (7 transistors): a cross-coupled NOR pair, which drives
  `tl3_w3803`; **the inverter at y 4345-4490** (2); **NOR 3** (y 4469-4653, 3), the fourth
  copy of `tl3_nor` (2026-11-17 17:48 -0600);
- **latch B, y 4818-5258** (11), `tl1`'s two unit cells again, with its rows and metals
  (2026-11-17 18:09 -0600);
- **two NOR units of the east column** (cell `tl3_enor`, 3 transistors each), y 4165-4335 and
  y 4990-5160, with their wiring in the bus field; the lower one drives latch B's enable
  (2026-11-18 07:43 -0600);
- **latch C, east column y 4514-4970** (11): the two unit cells a third time, mirrored, written
  out (not instanced) with its metal and contacts placed from this copy; its rows, tracks and
  thin metals in the bus field east of it, the stretch of the thin metal x 3948-3962 over it (no contact) and a wire that passes through the bus field (`rcs_mv`)
  (run 6, Tom Seddon, 2026-11-18 15:03 +0000).
- **the NOR under the east rail at y 4345-4514** (3): it drives `rcs_mv` (run 7, Tom Seddon,
  2026-11-18);
- **the NOR under the rail at y 3450-3660** (3) and **the inverter under the rail at y 3655-3745**
  (2), with the poly that takes the inverter's output to the upper gate of `tla`'s `rcs_mn3852`
  unit and the top of that unit (1) (run 7, 2026-11-18 16:13 +0000).

- **the inverter under the south end of the east rail, y 5180-5300** (2): it drives the row that
  runs, by a track in `tl4`'s strip, to latch C's data (run 8, Tom Seddon, 2026-11-18 17:08 +0000).
- **the top unit E1 of the east column, y 2950-3090** (2): an inverter under the rail whose load
  plate is one poly with the row of `tl3_w3373`: **it drives latch A's enable** (run 8,
  2026-11-18 17:16 +0000).
- **the load of `tla`'s unit `rcs_mn3852`** (1), **and a third pull-down of that unit**: a
  diffusion branch from its load strip leads to the transistor under gate `rcs_mu`, which
  `tla` had on `rcs_in1`. `rcs_mn3852` = NOR(`tl3_e3712`, `rcs_in1`, `rcs_mu`) and `rcs_in1` =
  NOT `rcs_mv` (run 8; found by its review; one line of `trace/tla.txt` corrected).

- **the foot of the cluster, y 5345-5660** (wiring only, no transistor): five poly rows between
  `tl2`'s strip and `tl4`'s, two pads, the metals that cross it. It closes four joins: latch C's
  clear is `rcs_x1`; the inverter that makes latch C's data takes latch B's inverted output; gate 1
  of `rcs_mv`'s NOR is NOR 3's output; track A (latch C's enable) is `rst_ck` (run 9, Tom Seddon,
  2026-11-18 19:14 +0000).

- **the thin metal x 3948-3962, end to end** (run 9, 2026-11-18 19:25 +0000): from its north pad
  on the load plate of `tl3_e3550`'s unit to its south pad (3953,5458) on the row `tl1` called w4937, firm
  but for six stretches over load-tie boxes, drawn uncertain. With it **`rcs_e4` =
  NOR(`tl1_w4678`, `tl3_e3550`)**: R9's match (AND NOT `tc2_o5175`) reaches the step logic
  through `tl1`'s NOR (marked: Ambiguity 11).

- **the row y 2899 and the thin metal x 4099-4111 north of track A** (run 10, Tom Seddon,
  2026-11-18 21:36 +0000; wiring only): `tl2`'s row of `rst_ck` runs on across the strip to a pad
  with a contact (4103,2899), the north end of the thin metal, which is drawn down to track A,
  firm but for six stretches over the units' node boxes (uncertain). With it **the wire `tl1` called w3594 is
  `rst_ck`** (marked: Ambiguity 13): the enable of `tl1`'s two latches, an input of `rcs_a2` and
  gate 1 of NOR 1.

- **south of the foot, y 5660-6350** (run 11, Tom Seddon, 2026-11-18 22:25 +0000; wiring only, no
  transistor, no diffusion): three metals from the foot to their pads, the rows from those pads, a
  wire of two metal pieces and two poly pieces that ends on the north pad of the 4-bit counter's
  L3 line, both rails to the strip's south edge, and the row y 6327 with its two pads. Five things
  follow. **the wire `tl3` called w4763 is `tc1_o3527`** (firm). **`tl3_w3982` is the wire `tl5` called w5936** (firm; a bus line
  that leaves `tl5`'s strip south, so still no driver). **The 4-bit counter's L3 line `c4l_l3` is
  `c4l_l3`** = NOT `tl4_w4243`, the inverse of `tl4`'s latch (firm for the join; the inverter
  and the counter cells are marked as before). **The 4-bit counter's pass-gate line `rst_c` is
  `rst_c`**, the clear of `tl5`'s latch c (firm for the join). **`r3_hi_zero`'s row y 6327
  ends on a pad whose metal goes south to `ur`'s pad (3968,6410); that pad is not on the 5-bit
  counter's L3 line** as `ur` had drawn it: three corrections to `trace/ur.txt` (a commit of
  their own, a1c5d8b).

- **the four rows above the cluster that were left, y 2639, 2683, 2813, 2857** (run 12, Matt Godbolt,
  2026-11-19 16:48 -0600; wiring only): each is one straight poly row from `tl2`'s stub at x 3533 under both VSS rails,
  the rails' link and the thin metals, with no contact on the way. Four joins (below, "Run 12").
  Full extraction 2372 nets, 4353 transistors, 0 errors, 0 warnings.

Nothing in the strip is left surveyed only.

## Inventory

Survey: `sv_top.png`, `sv_bot.png` (0.68x, metal and clean shot, all traces);
`tools/t.sh tl3 railprof.py 3992 4041 2900 5340` and `3645 3690 3180 3720`.

| Where | What | State |
|---|---|---|
| y 2580-2900 | horizontal poly rows above the cluster (`r9m`'s and `tla`'s lines cross here) | not traced here |
| x 3645-3695, y 2595 to beyond 4060 | **west rail: VSS**. One metal with the east VSS rail (x 3995-4045) through a wide link along y 2595-2648 (`top_m.png`, 2.2x metal; `follow.py 3667 3400 N`: corners (3680,2638) E, (4028,2638) S). The mirror of `tla`'s R1 | drawn to y 4060 |
| x 3575-3880, y 3212-3652 | latch A (below) | traced |
| x 3575-3880, y 3688-4046 and 4469-4827 | NOR 1, NOR 2, NOR 3, NOR 4 (below) | traced |
| x 3575-3880, y 4046-4330 | the cross-coupled pair (below): the mirror image of `tla`'s `rcs_u3425` and `rcs_b1` (`findcell` on the clean shot, window 3570 4040 3880 4345: -792,-651 mx=3725, 0.71) | traced |
| x 3575-3880, y 4345-4490 | the inverter (below): `tl1`'s inverter (2535 4215 2835 4345) at 1041,130 (`findcell` 0.76) | traced |
| x 3575-3880, y 4818-5258 | latch B (below): `tl1_ua` and `tl1_ub` again at 1042,478 (`findcell` 0.80, 0.82) | traced |
| x 3540-4250, y 5318-5342 | a poly row east from the pad (3540,5328) of latch B's enable metal, under the rail and across the cluster's foot. The outlined areas above and below it in the open stretches are the field slots between the foot's rows, not diffusions (run 9: `opendiff.py 3533 5300 4250 5660`) | drawn to its east pad (4148,5330) |
| east column, y 4165-4335 and 4990-5160 | the two NOR units (below) | traced |
| x 4099-4111, y ~3020-4152 | a thin metal down the east column over `tla`'s units, from a pad (4100,2900); it turns east at y 4152-4168 to the pad (4148,4200) and is track A from there. Bright most of the way (`px.py col 4101 3000 3880 20 metal,metal1`). Where it makes contact north of y 4106 is not read; over `rcs_in1`'s node box at (4102,4074) it has a bright centre in a dark surround in both metal shots and a patch in the clean shot that is neither a contact's green (186/182/139 against 140/150/85 at the contact (4146,4070)) nor a pass-over's tan (197/171/120 at (3606,5026)): undecided (`en_in1.png`, `en_in1b.png`, 9x) | drawn end to end (run 10): from its north pad (4103,2899) on the row y 2899, firm with six uncertain stretches over node boxes (Ambiguities 12, 13) |
| x 3870-4250, y 4514-4970 | **latch C** (below): `tl1_ua` and `tl1_ub` mirrored (`findcell`, clean shot: 1333,174 mx=2662.5, 0.75; 1334,174 mx=2662.5, 0.80) | traced |
| x 3948-3962, y 3616-5459 | a thin metal between the rails, over the east column's loads (the middle cluster's counterpart of `tla`'s thin metal E). **Its ends** (review 7, checked: `textmap.py 3906 3590 3972 3640 3`, `3920 5436 3980 5480 3`): north, it turns west at y ~3606 onto a pad with a contact (3930,3616), the foot of the load plate (x 3912-3950, y 3485-3600) of the rail unit at y 3440-3610; south, a pad with a contact (3953,5459) whose poly leaves west along y ~5450-5464. `follow.py 3955 4300 N` stops at y 3616 (its end), `S` at y 4454 (a stop only: it is there, bright, from y 4500 to 4960). Over latch C one contact-like spot, (3955,4541), taken as a pass-over (Ambiguity 6) | drawn end to end (run 9): firm, with six uncertain stretches over tie boxes (Ambiguity 11); no contact on the way |
| east column, y 3450-3660, 3655-3745, 4345-4514 | the units built under the rail (below) | traced |
| east column, y 5180-5300 | the inverter under the rail's south end (below) | traced |
| east column, y 2950-3090 | the top unit E1 (below): an inverter under the rail; its load plate is one poly with the row y 2957-2973 to latch A's enable pad (3606,2985) | traced |
| y 5345-5660 | the foot: a crossing field of poly rows (y 5371, 5415, 5458, 5500, and `tla`'s 5543, `bw`'s 5585, `amrw`'s and `tl4`'s 5631) under the cluster's metals; no diffusion (below) | traced (run 9) |
| y 5660-6350 | sparse wiring between the foot and the left array: the pads at the south ends of three metals, four poly rows (y 5718, 5936, 6065, 6327; `tla`'s y 5848 and `amrw`'s y 5979 were drawn by those blocks), the two rails' turns east (two Ls) and their legs south, the north pads of two of `ur`'s counter lines; no diffusion (`opendiff.py 3533 5660 4250 6350`: none) | traced (run 11) |

There is **no thin metal W** in this cluster's west column (the first cluster has one at
x 2689-2703): the middle of each unit, x 3700-3760, is in the open here, so the chip-2 shots
show its poly as orange.

## Logic

### Latch A (west column, y 3212-3652): traced

    tl3_w3233 = NOT tl1_w2637
    tl3_w3419 = NOT( tl1_w2637 AND tl3_w3373  OR  tl3_w3550 )
    tl3_w3550 = NOT( rcs_x1  OR  tl3_w3373 AND tl3_w3233  OR  tl3_w3419 )

A cross-coupled pair: open while `tl3_w3373` is high, when `tl3_w3550` takes `tl1_w2637`
and `tl3_w3419` its inverse; `rcs_x1` high clears it (`tl3_w3550` low). The same circuit
as `tl1`'s two latches and its third (`notes/blocks/tl1.md`). **Traced**: the equations, by
extraction. **Believed**: the cross-coupling from `tl3_w3419` to the third pull-down of the
lower unit, which runs over the upper unit's load plate and the thin metal x 3783 and so
rests on the plate's tie (`?` in `tl1`'s cell; an `@alias` line, merged by the refresh of 2026-11-29), and likewise
the other way through the lower unit's plate (AMB-026 covers `tl1`'s copies of the same tie).

How it was traced:

- `findcell` on the clean shot: `tl1_ua` (2535 4340 2790 4590) at 1041,-1128, score 0.79;
  `tl1_ub` (2535 4590 2790 4780) at 1041,-1128, score 0.80. Placed as `@inst`.
- `tools/t.sh tl3 cellcheck.py tl1_ua --bbox 2535,4340:2840,4595 --layer acid1b --only a`:
  8 of 61 blocks bad, median 0.93; `tl1_ub --bbox 2535,4590:2840,4800`: 8 of 52, 0.91. The
  tinted blocks are the unit's middle column (protected by thin W in the master, open here)
  and the VCC boxes' pits.
- The middle column at 4x in three shots (`la_mid1.png`, `la_mid2.png`): row y 3222-3245 with
  the buried box 3729-3761 on the node column, the plate's stem and plate (3763-3816 x
  3267-3332), the wide node y 3275-3312, the top bar y 3358-3371 with the thin metal's pad
  (3783,3368), the tie box (3715-3745, 3375-3400); in the lower unit the node strip
  x 3738-3757 widening at y 3606, the third gate's band y 3616-3638 with its rounded west end
  at x 3722. All as the master.
- Under the rail (`railprof.py 3645 3690 3180 3720`): gates at y 3325-3337, 3368-3381,
  3439-3445, 3577-3588, 3620-3641, as the cells' stacks; VSS box y 3651-3719 below, with a
  contact ring in both metal shots (`textmap.py 3636 3648 3704 3726 4 --acid`: ring
  3644-3700 x 3664-3692, bright centre x 3656-3668).
- Metal overlay `la_mov.png` (2.3x): the rail contacts (3661,3292), (3669,3482), the VCC
  contacts, the thin metals x 3605 (`follow.py`: y 3234-3650) and x 3783 (y 3370-3576).

Rows and wiring outside the cells (`la_west.png` 2.4x, `la_rows.png` 3.5x in three shots):

| Row | Net | Where it goes |
|---|---|---|
| y 3324-3342 | `tl1_w2637` (data) | west under the metal x 3540 (no pad) and out of the strip; it turns north at x 3510-3525 |
| y 3364-3382 and y 3580-3600 | `tl3_w3373` (enable) | each ends on a pad with a contact under the metal x 3531-3549: (3540,3372) and (3540,3590). The metal runs on north to y 2988 and east to a pad (3606,2985) (`follow.py 3540 3450 N`; `la_pad.png`, 4.5x four shots: ring and bright centre in both metal shots, green centre on a salmon pad). A poly row y 2955-2975 leaves that pad east: not drawn |
| y 3409-3429 | `tl3_w3419` (inverted output) | west under the metal x 3540 (no pad) out of the strip, to a pad (3495,3418) under a metal going south |
| y 3497-3515 | `rcs_x1` (clear) | west under the metal x 3540 (no pad) out of the strip, to a pad (3455,3503) |
| y 3540-3560 | `tl3_w3550` (output) | a stub: rounded end at x ~3570. The true output is not taken west here |

### Latch B (west column, y 4818-5258): traced

    tl3_w4839 = NOT tl3_w4720
    tl3_w5025 = NOT( tl3_w4720 AND tl3_w4978  OR  tl3_w5156 )
    tl3_w5156 = NOT( rcs_x1  OR  tl3_w4978 AND tl3_w4839  OR  tl3_w5025 )

Latch A's circuit again, 1606 px lower: open while `tl3_w4978` is high, when `tl3_w5156` takes
the data and `tl3_w5025` its inverse; `rcs_x1` high clears it. **Its data is NOR 4's
output**, `tl3_w4720` = NOR(`tl3_w3803`, `tc1_o3527`). Traced: the equations, by extraction.
Believed: the two cross-couplings, which rest on the plates' ties as in latch A (AMB-026;
an `@alias` line, merged by the refresh of 2026-11-29).

- `findcell` (clean shot): `tl1_ua` and `tl1_ub` at 1042,478 (0.80, 0.82). `cellcheck.py tl1_ua
  --bbox 2535,4340:2840,4595 --layer acid1b --only b`: 6 of 61 blocks bad, median 0.94;
  `tl1_ub --bbox 2535,4590:2840,4800`: 5 of 52, 0.94.
- Overlays `lb_ov1.png`, `lb_ov2.png` (3.4x, clean shot), `lb_m1.png`, `lb_m2.png` (3.3x,
  metal): the rail contacts, the pads, both thin metals (`follow.py 3605 5050`: y 4842-5256;
  `follow.py 3783 5080`: y 4972-5182).
- Under the rail (`railprof.py 3645 3690 4800 5400`): gates at y 4932-4953, 4975-4996,
  5047-5066, 5184-5204, 5233-5247, the cells' stacks; the VSS box below from y 5255, with a
  contact ring in the metal shot at (3662,5284).
- The VCC box of the lower unit is the cell's own here (clean shot tan y 5008-5126 down
  x 3847), not the longer box latch A has; one contact drawn at (3847,5030) (ring in both metal
  shots: `textmap.py 3826 4996 3870 5050 3`).

| Row | Net | Where it goes |
|---|---|---|
| y 4930-4948 | `tl3_w4720` (data) | the poly of the pad (3540,4912), NOR 4's output |
| y 4970-4988 and y 5186-5206 | `tl3_w4978` (enable) | each ends on a pad with a contact under the metal x 3534-3549: (3541,4980), (3541,5199). The metal (`follow.py 3540 5080`: y 4978-5332) has a third contact on a pad (3541,5328), whose poly runs east along y 5318-5342 under the rail and on across the cluster's foot: drawn to x 3640 (`lb_en.png`, 3x metal and clean shot; `textmap.py 3520 4964 3562 4992 2`, `3520 5182 3562 5210 2`, `3516 5310 3566 5350 2`: ring, bright centre and green hole at each) |
| y 5015-5035 | `tl3_w5025` (inverted output) | west under the metal x 3540 (no hole: `textmap.py 3522 5008 3560 5042 3`) out of the strip |
| y 5103-5121 | `rcs_x1` (clear) | from the west, under the metal x 3540 (no hole: `textmap.py 3522 5096 3560 5128 3`) |
| y 5146-5166 | `tl3_w5156` (output) | a stub on the node's box, as in latch A |

### The east column's two NOR units: traced

    tl3_e4243 = NOR(rst_ck, rcs_mv)        unit e3, y 4165-4335
    tl3_w4978 = NOR(rst_ck, ck_out)     unit e5, y 4990-5160: latch B's enable

The standard unit of `tla`'s east column (`rcs_c1`'s) again: a diffusion column east of the
rail (x 4072-4105) between two arms onto the rail's VSS boxes, two gate rows from the bus field,
the node between them with a buried contact to the output row, and the load west of the rail
(node strip under the rail and the thin metal x 3948-3962 to a plate x 3884-3939 and a VCC box
under the VCC rail, shared with the west column's loads; tail and tab tie). Cell `tl3_enor`:
`tla`'s lines for `rcs_c1`'s unit moved by 1042,1127; copy at 0,825.

- `findcell` (clean shot, 2778 3030 3088 3200): 1042,1127 (0.88), 1042,1952 (0.71). Overlays
  `en_ov.png` (2.9x, both stripped shots), `e5_ov.png` (2.8x, clean and metal).
- The VSS box above e3 (4008-4056, 4141-4190, contact marks at (4020,4150-4170) in both stripped
  shots) is the land `tla` drew as `?D 4005,4130:4092,4165` below `rcs_in1`'s gate `rcs_mv`
  with a `?C`: one box, so that land's VSS contact is now drawn firm.

Wiring (`en_bus.png` 3x, `en_padA.png` 6x, `en_w1.png`, `en_w2.png` overlays):

| Wire | Net | Where it goes |
|---|---|---|
| e3 gate 1, y 4191-4209 | `rst_ck` | east to a pad with a contact (4148,4200) on **track A**, a metal x 4141-4155 that runs south to y 5008 (`follow.py 4148 4290 S`) with four more pads, (4146,4510), (4146,4681), (4146,4900), (4147,5005), each with a hole in the clean shot and a poly row leaving it (`textmap.py 4130 Y-14 4168 Y+14 3`). North of the pad it turns west along y 4152-4168 and north at x 4099-4111 (`follow.py 4148 4290 N`) as the thin metal of the Inventory. Drawn from y 4106 to y 5012 |
| e3 gate 2, y 4280-4300 | `rcs_mv` | east under track A (no hole) to a pad with a contact (4190,4288) on `tla`'s track x 4192 |
| e3 output, y 4232-4252 | `tl3_e4243` | east under both tracks (no hole: `textmap.py 4128 4184 4256 4304 3`) to a pad with a contact (4236,4246); its metal leaves east into `tl4`'s strip (it turns north at x 4323 and runs to y 2772: `follow.py 4270 4243 E`) |
| e5 gate 1, y 5016-5034 | `rst_ck` | east to the pad (4147,5005), where track A arrives from the north. **The net goes on** (found by the review): a metal arm leaves the pad west along y 4996-5008 to x ~4106 and runs south at x 4100-4112, beside the metal x 4148 and apart from it, to a pad with a contact (4104,5633), whose poly leaves east along y 5620-5645, not followed (`arm1.png`, `arm_s.png`, 5x; `textmap.py 4084 5612 4130 5656 3`). It passes over e5's node box (y 5050-5083) and over a boxed poly end at 4088-4112 x 5188-5216 where the row y ~5195-5207 ends: neither has a hole in the clean shot (`px.py col 4104 5090 5622 3 acid1b`, and at x 4108, 4112: green only for 3-6 px at y 5183-5186), so both are taken as pass-overs (assumed, tracing guide trap 22) |
| e5 output, y 5057-5077 | `tl3_w4978` | east to a pad with a contact (4147,5070) at the north end of a metal x 4142-4155 (`follow.py 4148 5090`: y 5064-5332), which crosses three rows without a hole (`textmap.py 4124 5098 4262 5130 3`, `4130 5186 4168 5252 3`) and ends on a contact (4148,5330) on the east pad of latch B's enable row (`textmap.py 4126 5300 4172 5352 3`). That row, y 5318-5342, is one poly from x 3550 to x 4132: no break and no other hole (`px.py row 5330 3560 4160 3 acid1b`) |
| e5 gate 2, y 5105-5123 | `ck_out` | from the east, across the bus field under four tracks without a contact; out of the strip at x 4250 |

So latch B is open while `rst_ck` and `ck_out` are both low. `rst_ck` is the east
column's distributed line (five gate pads on track A, and a sixth pad at (4104,5633)).

### Latch C (east column, y 4514-4970): traced

    tl3_e4537 = NOT tl3_e4635
    tl3_e4720 = NOT( tl3_e4635 AND rst_ck  OR  tl3_e4852 )
    tl3_e4852 = NOT( rcs_x1  OR  rst_ck AND tl3_e4537  OR  tl3_e4720 )

The circuit of latches A and B a third time, as a mirror image east of the east rail: open
while `rst_ck` is high, when `tl3_e4852` takes the data `tl3_e4635` and `tl3_e4720` its
inverse; `rcs_x1` high clears it (`tl3_e4852` low). **Its enable is `rst_ck`, track A**:
both enable rows end on track A's pads (4146,4681) and (4146,4900). Latch B is open while
`rst_ck` and `ck_out` are both low (`tl3_w4978`), so B and C are never open together.
**Traced**: the equations, by extraction, and since run 15 the two cross-couplings, which run
over the load plates and rest on the plates' ties: both ties are read at their own places and
drawn firm (below, "Latch C's two ties, read at their own places (run 15)"; until then `?`, as
in `tl1`'s cells: AMB-026; an `@alias` line, merged by the refresh of 2026-11-29).

How it was traced (run 6):

- `findcell` (clean shot): `tl1_ua` at 1333,174 mx=2662.5 (0.75), `tl1_ub` at 1334,174
  mx=2662.5 (0.80). `cellcheck.py tl1_ua --bbox 2535,4340:2840,4595 --layer acid1b` on the
  mirrored copy: 5 of 61 blocks bad, median 0.91; `tl1_ub --bbox 2535,4590:2840,4800`: 5 of 52,
  0.92. The bad blocks: the two VCC boxes' pits; the strip the thin metal x 3948-3962 protects
  (7 px west of where the mirror puts thin W); latch B's VCC box at the copy's lower left, which
  the master does not have; a blemish of chip 1 on the output row at (3978,4533) (plain in the
  chip-2 stripped shot).
- Poly and diffusion are the cells' lines mirrored (x' = 6658 - x for `tl1_ua`, 6659 - x for
  `tl1_ub`, y + 174), checked on `lc_ov1.png`, `lc_ov2.png` (3x clean shot) and `lc_w1.png`,
  `lc_w2.png` (3x, metal, clean and chip-2 stripped with the outlines).
- **The metal and the contacts are not where the mirror puts them** (re-read item R34: the
  layout was drawn again). The rail is x 3992-4041 where the mirror gives 4004-4054; the unit's
  thin metal is at x 4077-4089 (mirror 4087-4101); the rail contacts are at (4031,4599) and
  (4022,4790) (mirror (4038,4594), (4031,4784)); the VCC contact at (3846,4616) (mirror
  (3855,4621)). So the units are written out in `trace/tl3.txt`, not instanced, and every
  contact is placed from a text map of this copy (`tools/t.sh tl3 textmap.py 4000 4570 4064 4626
  3`, `4000 4758 4064 4822 3`, `3818 4576 3886 4832 4`, `4056 4514 4126 4566 3`, `4062 4690 4126
  4960 3`, `3884 4656 3936 4700 3`, `3884 4852 3936 4900 3`: each a ring with a bright centre in
  both metal shots and a green hole in the clean shot). Metal overlay `lc_mov.png` (2.6x).
- The lower unit's gate 2 and its third gate's band are two polys: open field at x 3972-3990
  between the band's end and gate 2's rounded end at x ~4003 (`px.py row 4930 3936 4014 3
  acid1b,acid,metal`), as in the master.
- The stack's diffusion runs on below gate 2 onto e5's upper VSS box (`railprof.py 3992 4041`:
  diffusion y 4949-5013), which is also where the third pull-down's VSS strip y 4956-4970 lands.
- The VCC box of the lower unit and of the upper unit's three-input gate is one box
  y 4704-4818 with NOR 4's (west column), with a long contact ring y ~4744-4800 south of NOR 4's
  contact; the inverter's VCC box (y 4578-4646) has its own contact (3846,4616).

Wiring (`lc_e1.png`, `lc_e2.png` 2.3x metal and clean; `lc_bf1.png`, `lc_bf2.png` 3x in three
shots; the text maps named):

| Wire | Net | Where it goes |
|---|---|---|
| data, row y 4627-4642 | `tl3_e4635` | from the east: under track A, `rcs_mv`'s track and the track x 4236 without a contact (`textmap.py 4120 4618 4252 4652 3`: poly unbroken, no hole, no ring), out of the strip at x 4250. Its west end turns north along the rail's west edge as the inverter's gate |
| the inverter's output, row y 4527-4546 | `tl3_e4537` | west onto the node's buried contact box and the load plate's stem; east under the rail to a pad with a contact (4086,4540); a thin metal x 4077-4089 from it south to the pad (4097,4941) of the lower unit's gate 2 (`follow.py 4082 4600`: (4085,4536)-(4077,4702), a stop where the metal is dark over the node's box; `textmap.py 4062 4690 4126 4960 3`: metal on both sides of each dark stretch (y 4708-4735 over the upper node's box, y 4837-4866 over the lower node's box), no hole between the pads; the metal is 15 px wide over field at y 4744-4765) |
| enable, rows y 4666-4684 and y 4882-4902 | `rst_ck` | each ends on a pad of track A: (4146,4681), (4146,4900) (run 5's contacts) |
| the upper node, y 4705-4736 | `tl3_e4720` | the poly on its box is a stub (rounded end at x ~4125, `lc_bf1.png`). It leaves by the plate: the thin metal x 3902-3914 (`follow.py 3908 4780`: (3914,4646)-(3907,4880)) from a contact (3909,4674) on the plate to a contact (3908,4877) on the pad of the lower unit's third gate (`tl3_e4720`, aliased) |
| clear, row y 4800-4817 | `rcs_x1` | east under track A (no hole) to a pad with a contact (4190,4808), the north end of a metal x 4186-4199 on `rcs_mv`'s track (no metal between `rcs_mv`'s pad (4192,4743) and this one: `px.py col 4192 4290 4830 12 metal,metal1`: 160/144/88 at y 4770-4782; `lc_bf1.png`). The metal runs south to y 5896 and turns east out of the strip (`follow.py 4192 4870 S`: corner (4201,5896) E, on to (4629,5893); `textmap.py 4172 5874 4262 5916 3`: a plain corner, bare ground south and west of it, no hole). On the way it has **a second contact (4192,5373)** on a pad whose poly row y 5366-5376 runs west across the cluster's foot (`textmap.py 4170 5364 4216 5406 3`, `4100 5356 4262 5392 3`: ring, bright centre, green hole; the row passes under the metal arm x 4100-4112 of `rst_ck` without a hole): drawn to x 4124, not followed |
| output, row y 4843-4859 | `tl3_e4852` | east under track A and the clear's metal without a contact (`textmap.py 4120 4834 4252 4870 3`) to a pad with a contact (4234,4852), the south end of a metal x 4229-4243 (`follow.py 4238 4700`: (4234,4432)-(4235,4856); bare ground north of y 4440). Its north end has a contact (4236,4461) on a pad whose poly row y 4453-4466 runs west under two tracks without a contact (`textmap.py 4110 4440 4262 4482 3`) to the rail, where a gate lies under the rail at y 4453-4477 (the unit at y 4350-4514, not drawn): drawn to x 4118 |

Two wires of other nets drawn with it:

- **`rst_ck`'s pad (4146,4510)**: its row y 4496-4510 runs east under two tracks without a
  contact (`textmap.py 4126 4486 4254 4520 3`) and out of the strip at x 4250, where `tl4` has
  it as `rst_ck`, gate 2 of its three-input NOR `tl4_w4545`. One net (`@alias rst_ck
  rst_ck`; the geometry joins at x 4250).
- **`rcs_mv`'s track ends on a pad with a contact (4192,4743)** (`tla` had "bottom end not
  looked at"); the pad's poly leaves east along y 4736-4751 under the metal x 4229-4243 without
  a contact and crosses x 4250 (`textmap.py 4170 4722 4254 4762 3`). So `rcs_mv` comes from the
  east (the glossary already says: a poly that leaves the bus field at (4283,4745)).
- **`rcs_mv`, a wire that only passes through** (found by review 7): a pad with a contact
  (4234,4918) on the track x 4236, 60 px below latch C's output pad and apart from it (bare
  ground y 4877-4892 in both metal shots). The pad's poly leaves east across x 4250 along
  y 4904-4925; a metal x 4229-4243 runs south from the contact to y 5766 and turns east out of
  the strip (`follow.py 4236 4990 S`: corner (4245,5770) E, on to (4411,5762)). No hole under it
  on the way and a plain corner (`textmap.py 4204 4868 4264 4940 3`, `4224 4930 4251 5790 3`
  filtered for green samples, `4216 5744 4264 5790 3`). Both ends are in `tl4`'s strip.

### The NOR under the east rail, y 4345-4514: traced (its link firm since run 18)

    rcs_mv = NOR(tl3_w4546, tl3_e4852)

**This is the driver of `rcs_mv`**, the second input of the NOR that makes `rcs_in1` (so
`rcs_in1` = R9's match AND (`tl3_w4546` OR latch C's output `tl3_e4852`)) and gate 2 of e3.
A unit built under the rail: one diffusion column under the rail and east of it (x 4005-4076),
from e3's lower VSS box down to a VSS box of its own (contact (4028,4495)); two gate rows from
the bus field cross it, and the node is between them.

- Column and gates: `px.py col 4017 4340 4520 6 acid1b,acid` (clean shot under the rail: tan,
  gate y 4365-4381, tan y 4388-4442, gate y 4450-4470, tan to y 4512); east of the rail the
  chip-2 shots show the column plain between edge lines at x 4046 and x 4078 with both rows
  orange across it (`rn1_out.png`, 4.2x, three shots; `rn1_b.png`, 3.3x both stripped shots).
  The VSS contact: `textmap.py 3996 4474 4084 4522 3 --acid` (ring, bright centre, green hole).
- Gate 1, `tl3_w4546`: a row y 4366-4380 from the east, under track A and `rcs_mv`'s track
  without a contact, out of the strip at x 4250 (`textmap.py 4086 4352 4262 4396 3`: poly
  unbroken, no hole, no ring; no metal on the track x 4236 at this y).
- Gate 2, `tl3_e4852`: latch C's output row, the row of the pad (4236,4461), drawn in run 6 to
  x 4118 and here on west across the column.
- **Output.** East of the column a buried contact box: heavy frame 4083-4112 x 4402-4432, light
  centre 4090-4101 x 4413-4425, in both chip-2 shots (`px.py row 4420 4040 4146 3`, `col 4096
  4388 4446 3`; `rn1_box.png`, 6x four shots). A poly row y 4410-4426 leaves it east, passes
  under track A without a contact and ends on a pad with a contact (4193,4420) on `rcs_mv`'s
  track (`textmap.py 4104 4398 4262 4440 3`: ring and bright centre in both metal shots, a
  green hole 4191-4200 x 4416-4425 in the pad). **The link from the column to the box is
  uncertain** (`?D 4070,4408:4102,4428`): the column's east edge line and the box's west frame
  merge into 15 px of dark (x 4073-4088) and no shot resolves the 10 px of diffusion between
  them (Ambiguity 9). Without it the node has no output and the box hangs. **Read at its own place and drawn firm
  in run 18** (piece `lk`, below: "The link to `rcs_mv`'s output box"): the 15 px are two thin lines with a cell
  between, the open side of an output box, and the column's field edge line is absent on the box's rows.
- Load: the node's strip y 4402-4436 runs west under the rail, through the gap between the rail
  and the thin metal x 3948-3962, under that metal and under a plate x 3912-3948, y 4384-4444
  to the VCC box of the west column's inverter (`px.py row 4420 3870 4012 4`, `col 3925 4368
  4500 4`; `rn1_load.png`, 3x three shots). W/L 34/36. In the gap (x 3972-3986) the clean shot
  shows the strip only as a dark bar (trap 2) and I first took it for a vertical poly; the
  chip-2 metal shot is plain there, not orange (`px.py col 3976 4380 4504 4`, and the
  calibration `px.py pt 4100,4373 4120,4462 4095,4199 4064,4420 4066,4410 ...`: open poly
  169-171/129-139/53-74 in the chip-2 stripped shot, open diffusion 165-176/138-151/90-97).
- The tie (`?`): a tail of the strip runs down the gap (x 3966-3984, to y 4486) to a heavy box
  (3927-3970, 4455-4488) under the thin metal, where the plate's tab (x 3916-3938 down to
  y ~4480, then east) meets it. The standard tail-and-tab tie, read from outlines, drawn `?`. **Read at its own
  place and drawn firm in run 17** (piece `tn1`, below: "The last three ties"): the box lies west of the tail's end,
  at (3926-3955, 4456-4491), and what was drawn as a tab is the plate's bar and its west arm.

Overlay `rn1_ov.png` (2.4x, metal and clean shot).

### The NOR under the east rail, y 3450-3660: traced (its tie firm since run 17)

    tl3_e3550 = NOR(rcs_mu, tc2_o5175)

One diffusion under the rail (x 4005-4054) from a VSS box above (contact (4029,3468)) to a VSS
box below (a long contact, (4029,3637)), with a part east of the rail (x 4050-4082,
y 3468-3625); two gate rows from the bus field cross it and the node is between them
(`px.py col 4017 3440 3830 6`; `rn2_b.png`, 3.3x both stripped shots; `textmap.py 3999 3444 4089
3498 3`, `3999 3602 4089 3664 3`).

- Gate 1, `rcs_mu`: the row y 3497-3514 ends on a pad with a contact (4190,3506) on `rcs_mu`'s
  track (`textmap.py 4160 3482 4216 3526 3`; `rn2_bf.png`, 3x).
- Gate 2: the row y 3582-3600 ends on a pad with a contact (4148,3592), the south end of the
  metal x 4138-4160 (`tla`'s lower piece of track P; `textmap.py 4124 3570 4176 3700 4`). `r9m`
  joins that piece to its line 3 by the stub at y 3376 (its notes: 5-6 px of dark at the join,
  taken as an edge under continuous metal), and `tl6` joined line 3 to `tc2_o5175`: so the
  gate is `tc2_o5175` = NOR(`tc1_x1`, `fld_b_in`) in the full extraction. That rests on `r9m`'s
  stub; with `tl3` alone the gate is the unnamed track piece.
- The node's box east of the rail (4074-4110, 3534-3572) carries only a stub of poly ending at
  x ~4125. **The thin metal x 4099-4111 (`rst_ck`'s north part) passes over it without
  contact**: dark for 36 px (y 3532-3568) with no bright centre in either metal shot, protected
  poly and no hole in the clean shot (`textmap.py 4050 3514 4130 3584 3`; `rn2_east.png`, 5x
  four shots: the "ring" there is the stub's rounded end).
- Load: the node's strip y 3533-3566 runs west under the rail and the gap (not under the thin metal x 3948-3962,
  as this said until run 17: that metal begins at y ~3606; review round 19), under a plate x 3913-3950, y 3516-3600 to latch A's lower VCC box (`px.py row
  3550 3872 4010 4`, `col 3930 3470 3634 4`). W/L 33/37.
- **The plate's foot is a pad with a contact (3930,3614): the north end of the thin metal
  x 3948-3962** (`textmap.py 3906 3590 3972 3640 3`: ring, bright centre, green hole; the metal
  leaves east and south, none north of y 3600). So the node's way out is its load plate and
  that thin metal, if the plate is tied to the node.
- The tie (`?`): a tail of the strip runs up the gap, x 3966-3984 to y ~3486 (diffusion: `px.py
  col 3977 3476 3548 6`, no edge at y 3533; drawn firm since review 9), and beside it, under
  the thin metal, all shots are heavy dark over x 3928-3972, y 3486-3530 (`px.py row 3508 3900
  3996 4`, `col 3968 3480 3580 4`): the box where the plate's tab would meet the tail. The tab
  and the buried contact are drawn uncertain (Ambiguity 10). **Read at its own place and drawn firm in run 17**
  (piece `tn2`, below: "The last three ties"). "Under the thin metal" was wrong here: the thin metal's north end is
  the pad (3930,3614), south of this tie, which lies in the open; the box is at (3926-3955, 3475-3512), north of
  the plate's top bar and west of the tail.

**The thin metal x 3948-3962** was not drawn between y 3640 and y 4500 until run 9, because over
every load-tie box it crosses it is dark in both metal shots and the clean shot is greenish under
it (`textmap.py 3945 3625 3969 4500 3`; `textmap.py 3930 4440 3982 4506 2 --acid`). Run 9 drew it
end to end, with those stretches uncertain: "The thin metal x 3948-3962, end to end", below, and
Ambiguity 11.

### The inverter under the east rail, y 3655-3745, and `rcs_mn3852`'s upper gate: traced

    tl3_e3712  = NOT tc2_o5175
    rcs_mn3852 = NOR(tl3_e3712, rcs_in1)      (`tla`'s unit; its load is not drawn)

- The gate row y 3669-3688 is one poly with the pad (4148,3592): the pad's poly runs south
  (x 4146-4158) into the row's east end (`textmap.py 4124 3570 4176 3700 4`; `rn3_bf.png`,
  `rn3_polys.png`). The transistor is under the rail only, between the VSS box (4029,3637)
  and the node y 3693-3716: east of the rail there is field above the row (`px.py col 4066
  3655 3800 4`: chip-2 stripped shot red minus green 12 at y 3655-3659).
- The node goes east by a link y 3704-3718 into a buried contact box (frame 4079-4118 x
  3700-3738; `px.py row 3718 4040 4130 3`, `rn3_east.png`), whose poly is **one C-shaped line**
  round a field island (4118-4143, 3735-3795): east along y 3708-3734, south along
  x 4144-4168, back west along y 3799-3819, under the thin metal x 4099-4111 and across the
  column of `tla`'s unit `rcs_mn3852` as its upper gate, which `tla` had "not read yet"
  (`rn3_polys.png`, 4.6x: orange in both chip-2 shots; `rn3_bf2.png`; `px.py row 3808 4030 4130
  4`: the column's west edge at x 4070-4074 under the poly, bright salmon over the channel).
- The thin metal x 4099-4111 passes over this box too, read as a pass-over (review 9): about
  50 px of dark with a bright centre 8 px wide at (4101,3719) in both metal shots
  (183/163/76, 155/130/56), where `follow.py` stops, but the clean shot there is tan
  (200/169/132), not a contact's green hole (143/152/86, 154/166/99 at real contacts). The
  same signature as the undecided spot (4102,4074) of Ambiguity 1; no contact drawn.
- The top of that unit, drawn here: the rail's VSS box (contact (4027,3775): `textmap.py 4002
  3752 4062 3798 3`), an arm east y 3778-3794 (`px.py row 3786 4040 4124 4`) and the column
  x 4072-4106 down to `tla`'s node at y 3838 (`px.py col 4085 3764 3850 4`: arm, gate
  y 3799-3819, node from y 3826). Between the inverter's box and that arm, east of the rail,
  is field (y 3727-3767 at x 4066).
- Load: strip y 3700-3725 west under the rail, the gap and the thin metal, under a plate
  x 3884-3938, y 3680-3743 to a VCC box of its own (tan y 3674-3722, contact (3846,3695):
  `textmap.py 3820 3640 3884 3752 4`; `px.py col 3910 3640 3752 4`, `row 3711 3868 4012 4`;
  `rn3_load.png`). W/L 25/54. The tie: a heavy box x 3912-3944, y ~3655-3685 above the
  plate and diffusion colour under the thin metal beside it (`px.py row 3670 3880 3996 4`). **Read at its own
  place and drawn firm in run 16** (piece `ti`, below: "The three rail inverters' ties"); until then `?`, with
  the box drawn under the thin metal.

Overlay of both units: `rn23_ov.png` (1.6x, metal and clean shot).

### The inverter under the south end of the east rail, y 5180-5300: traced (its tie firm since run 16)

    tl3_e4635 = NOT tl3_w5025

**Its output is, by a track in `tl4`'s strip, the data of latch C** (believed: the track is
measured at both ends and not drawn, so the name carries `_u`).

- The east rail ends at y ~5296 (`textmap.py 3960 5176 4130 5316 4 --acid`: bright metal at
  x 3996-4004 down to y 5292). Under it one diffusion column x 4012-4054: the node
  (y 5202-5226), the gate (y 5231-5250, bright salmon 232-240/157-169 in the clean shot) and a
  VSS box (y 5254-5298) with a contact (4028,5278): ring with a bright centre x 4024-4032,
  y 5272-5284 in both metal shots (`px.py col 4017 5176 5330 4`, `row 5241 3984 4100 4`: a dark
  line at x 4008-4012 is the column's west edge under the gate; `row 5270 3990 4110 4`).
- **The transistor is under the rail only.** East of the rail, below the gate row, the rectangle
  x 4062-4092, y 5256-5308 is field: the same in all four shots as the field at (3895,5270)
  (`px.py col 4075 5250 5326 3`, `pt 3895,5270 4066,5185`; `opendiff.py 3870 5160 4130 5320`:
  none; `rg_se.png`, 4.4x three shots). Its four sides are the rail, the gate row, the thin
  metal x 4100-4112 and the row y 5318-5342.
- Gate, `tl3_w5025`: a row y 5231-5250 from the east, under the metals x 4105, 4148, 4192 and
  4236 without a contact (edge bars only, poly unbroken and no hole in the clean shot:
  `textmap.py 4110 5180 4480 5258 5 --acid`), across x 4250; in `tl4`'s strip it turns south at
  x ~4265-4290.
- **Output.** The node goes east of the rail as a diffusion y 5203-5222 (`px.py pt 4070,5213`:
  chip-2 stripped shot 167/143/95, diffusion; the gate row at (4064,5241) is 175/116/69, poly)
  into a buried contact box (heavy frame 4079-4113 x 5187-5218; `rg_box.png`, 4.7x three
  shots). A poly row y 5190-5205 leaves the box east (`px.py col 4126 5170 5262 3`, `col 4170`),
  under the same three tracks without a contact, across x 4250. **In `tl4`'s strip it ends on a
  pad with a contact (4278,5198)** (`textmap.py 4246 5168 4312 5232 3`: bright centre
  x 4273-4282, y 5195-5201 in a ring in both metal shots, hole x 4276-4282 in the pad), the
  south end of a metal x 4279 that runs north (`follow.py 4279 5165 N`: to y 4631) to **a pad
  with a contact (4278,4636) on the east end of the row y 4627-4640, which is `tl3_e4635`,
  latch C's data** (`textmap.py 4240 4606 4312 4664 3`: bright centre x 4273-4282, y 4633-4639,
  hole, the row's poly arriving from x 4240). The track and its two pads lie 28 px inside
  `tl4`'s strip, which is claimed, and are not drawn: the row is drawn to x 4250 and named
  `tl3_e4635`.
- The thin metal x 4100-4112 (`rst_ck`'s south arm) passes over the box: Ambiguity 12.
- Load: the node's strip y 5200-5226 runs west under the rail, through the gap (diffusion:
  `px.py row 5214 3816 4014 4`, chip-2 stripped shot blue 88-94 at x 3976-3984, where poly has
  53-74), under the thin metal x 3948-3962 and under a plate x 3884-3936, y 5182-5240 to a VCC
  box (x 3828-3880, y 5200-5260) with a long contact (3844,5226) (`textmap.py 3816 5172 4000
  5312 4 --acid`: bright centre x 3836-3852, y 5214-5238 in a ring; `px.py col 3908 5166 5250 3`:
  the plate is poly from y 5181 to y 5238 in both chip-2 shots, with the strip's edges across
  it at y 5196 and y 5224; `rg_load.png`, 4.2x three shots). W/L 24/52.
- The tie (`?`): a tail of the strip runs south **under the thin metal** (x 3946-3964, to
  y ~5272: tan in the clean shot, an outlined strip in the chip-2 stripped shot; in the other
  rail units the tail is in the gap), and a tab of the plate runs south (x 3915-3938) into a
  heavy box (3910-3944, 5244-5276) beside the tail's end. How the box meets the tail was not
  resolved until run 16 (piece `ts`, below: "The three rail inverters' ties"): **firm since then**.

Overlay `rg_ov.png` (2.9x, metal and clean shot).

### The top unit E1, y 2950-3090: traced (its tie firm since run 16)

    tl3_w3373 = NOT ck_out        (the node is tl3's e3000; the join to tl3_w3373 is the plate's tie)

**This is the driver of latch A's enable.** The same build as the inverter at y 5180-5300.

- Column under the rail, x 4012-4054: the node (y 2990-3014), the gate (y 3018-3038, 214-246/
  114-159 in the clean shot) and a VSS box (y 3042-3088) with a contact (4029,3064) (`px.py col
  4017 2940 3100 4`; `row 3063 3994 4064 4`: bright x 4026-4034 in a ring in both metal shots).
  East of the rail below the gate row is field (`px.py pt 4075,3060 3930,3080`: the same in four
  shots): the transistor is under the rail only.
- Gate, `ck_out`: a row y 3018-3038 from the east, under the thin metal x 4099-4111 and the
  metals x 4148, 4190, 4234 without a contact, across x 4250 and on beyond x 4327 (`textmap.py
  4044 3008 4262 3052 5`, `4216 3004 4330 3052 3`: poly unbroken, no hole, bright metal over it
  between edge bars). The ring at (4124,3027) in the clean shot lies in the gap between two
  metals and is in neither chip-2 shot (trap 2).
- The node east of the rail: diffusion y 2993-3008 (`px.py row 3000 4040 4124 4`: chip-2
  stripped shot 169/148/97 at x 4060-4072) into a heavy box (4076-4114 x 2972-3010) under the
  thin metal x 4099-4111. Inside it a pale square (4090-4106 x 2983-2998), drawn as a stub of
  poly; **nothing leaves the box** (field under the thin metal north of it; `e1_box.png`, 4.6x
  three shots), as at the box of `tl3_e3550`. The thin metal over it: Ambiguity 12. **Read from numbers in run 21**
  (piece `oe1`, below): the pale square is the box's centre; the stub runs on east of the box to a round end at
  x ~4125 (redrawn), with plain ground beyond; the box's west side is that of the south inverter's box in four
  shots (Ambiguity 16 for the fifth).
- Load: the node's strip y 2984-3008 runs west under the rail and through the open (the thin
  metal x 3948-3962 does not reach this far north) under a plate x 3884-3938, y 2968-3030 to a
  VCC box (x 3828-3880, y 2982-3042) with a contact ring about 20 x 30 px at (3846,3010)
  (`e1_a.png`, 2.8x three shots: the strip's edges cross the plate at y 2982 and y 3010 in the
  chip-2 metal shot). W/L 24/54. The VCC rail's metal is drawn here from y 2922 to `tla`'s
  start at y 3040 (`px.py col 3858 2920 3056 4`: bright, with bars of 4-12 px where the row's
  and the box's edges pass under).
- **The plate is one poly with the row y 2957-2973**, which runs west under the VCC rail,
  through the open and under the west rail to the pad (3606,2985) of `tl3_w3373` (`textmap.py
  3586 2944 3900 2996 5`: poly continuous from x 3606 to x 3896, no hole, no break; overlay
  `e1_ov.png`, 2.35x).
- The tie (`?`), in the open here (`e1_tie.png`, 5.5x three shots): a tail of the strip runs
  south (x 3948-3964, closed end at y ~3054) and a tab of the plate runs south (x 3916-3938)
  into a heavy box (3912-3944 x 3032-3058, light centre 3920-3935 x 3040-3052) beside the tail.
  Between the box and the tail both chip-2 shots show a dark wall 7 px wide; the diffusion's
  way into the box is not seen even here, where no metal covers it. So `tl3_w3373` = the node
  rests on this tie (an `@alias` line, merged by the refresh of 2026-11-29). **Read at its own place and drawn firm in run 16** (piece
  `te1`, below: "The three rail inverters' ties"): the "wall" is the one band that latch A's lower tie has
  between its centre and its strip, and chip 2's stripped shot resolves it into a line and a shoulder.

### The load of `rcs_mn3852`'s unit (y 3788-3882): traced (its tie firm since run 17)

    rcs_mn3852 = NOR(tl3_e3712, rcs_in1, rcs_mu)      (now printed by the extraction)
    rcs_in1    = NOT rcs_mv                           (was NOR(rcs_mu, rcs_mv) in `tla`'s drawing)

`tla` drew this unit's node and lower gate, run 7 its upper gate; the load was drawn by nobody.

**The third pull-down (found by review 10, confirmed by the tracer).** The diffusion under the
thin metal x 3948-3962 beside the plate is real and does not end at the load strip:

- `px.py col 3962 3832 3996 4`: the clean shot is tan (196-205/168-181/129-141) without a break
  from y 3832 to y 3976, with no edge where the strip's lower side would cross it (y 3864),
  and pink field from y 3992. Its edges are at x 3952 and x 3972 (`px.py row 3900 3936 3992 3`).
  (I had first taken this stripe for an effect of the metal's edge, because it goes on south
  of the strip: that was the error.)
- At y 3966-3984 it turns east as a band through the gap and **under the whole VSS rail**:
  `px.py row 3976 3940 4096 4` reads tan from x 3984 to x 4048 where the same row at y 4020 is
  pink, both metal shots have edge lines right across the rail at y 3966 and y 3984 (`textmap.py
  3940 3934 4124 4064 4 --acid`), and east of the rail the band is open diffusion to x 4084
  (chip-2 stripped shot 172-186/131-145/103-109). Views `fx_a.png` (3.4x), `fx_ov.png` (2.9x,
  overlay), the reviewer's `review-10/c_south.png`, `c_wide.png`, `c_band.png`.
- Its east end is the diffusion below `tla`'s gate `rcs_mu` (x 4052-4092, y 3955-3984).
  **Below y 3988 `tla`'s column is field**: `px.py col 4070 3944 4112 4` reads 151-158/135-143/
  97-106 (clean) and 156-160/147-158/97-103 (chip-2 stripped) from y 3992 to y 4056, the values
  of open field (`pt 3930,3080`), with an edge line across at y 3984-3988 in both metal shots,
  and diffusion again only from y 4080 (the strip to `rcs_in1`'s box). `trace/tla.txt`'s
  `D 4052,3955:4090,4135` is split there (commit e22fb03, a commit of its own).
- So the transistor under gate `rcs_mu` (4081,3940) is between VSS and `rcs_mn3852`, and
  `rcs_in1`'s only pull-down is the one under gate `rcs_mv`. In words: `rcs_mn3852` =
  `tc2_o5175` AND `rcs_mv` AND R9's match; `rcs_in1` = NOT `rcs_mv`.
- Not resolved: the inside of gate mu's transistor (`fx_mu.png`, 4.6x: an edge at x ~4072 runs
  through the gate, so its channel may be x 4072-4095 and not `tla`'s 58 px: a width); what
  gate mv's row does under the rail (`tla`'s note).

- The VCC diffusion under the VCC rail is **one box** from NOR 1's (cell `tl3_nor`, y 3757-3797)
  down to y ~3866, with a second contact ring at (3846,3838) (`mn_a.png`, 3.0x three shots: ring
  x 3835-3858, y 3824-3852 in the metal shot, specks in the clean shot; `px.py row 3856 3816
  4110 4`: tan from x 3832 to x 3876). This is the "more contacts south of NOR 1's box" of the
  earlier Not done list.
- The strip y 3838-3863 runs east under a plate x 3882-3938, y 3788-3882 (`px.py col 3912 3790
  3960 4`: poly in both chip-2 shots from y 3790 to y 3878, the strip's edges across it at
  y 3836 and y 3864), under the thin metal x 3948-3962, through the gap and under the VSS rail,
  where it is narrower (y 3846-3862: `px.py col 4017 3786 3950 4`), onto `tla`'s node box
  (x 4052-4110) across the rail's east edge line. W/L 25/56.
- The tie (`?`): a heavy box under the thin metal at (3945-3972, 3784-3815), beside the plate's
  top right corner, with diffusion colour under the metal from it down to the strip
  (`mn_tie.png`, 4.3x three shots; `px.py row 3826 3936 3992 3`). The tail is drawn firm from
  the strip up to the box (the same diffusion as the branch above); the box and the plate's
  tab into it are drawn `?`. **Read at its own place and drawn firm in run 17** (piece `tmn`, below: "The last
  three ties"): the box is at (3950-3974, 3784-3818), on the tail's north end.

Overlay `mn_ov.png` (2.9x, metal and clean shot).

### The NOR units of the west column: traced

    rcs_a2 = NOR(rst_ck, tl3_w3803)      NOR 1, y 3688-3872
    tl3_w3939 = NOR(tl3_w3419, tl3_w3982)      NOR 2, y 3862-4046
    tl3_w4546 = NOR(tl3_w4373, tl3_w3803)      NOR 3, y 4469-4653
    tl3_w4720 = NOR(tl3_w3803, tc1_o3527)      NOR 4, y 4643-4827

The unit is `tla`'s `in2` unit / `tl1`'s NOR (`tl1_w3636`) again: a diffusion column west of
the rail (x 3591-3633) between two arms onto the rail's VSS boxes, two gate rows across it,
the node between them with a buried contact (concentric box) to the output row, and the load
east of the rail (strip under a plate x 3763-3816 to a VCC box under the VCC rail; tail and
buried-contact tie at the plate's lower corner). Cell `tl3_nor`, master NOR 1: `tl1`'s
geometry moved by 1042,130; copies at 0,174, 0,781 and 0,955.

- `findcell` (clean shot, `tl1`'s NOR 2535 3558 2842 3742): 1042,130 (0.73), 1041,304
  (0.79), 1042,911 (0.74), 1042,1085 (0.73).
- Overlays `n12_ov.png`, `n34_ov.png` (1.42x, metal and clean shot): every outline on its
  feature in all four units. NOR 1 at 4x in both stripped shots: `n1_w.png` (column, gates,
  box, node strip under the rail), `n1_e.png` (load: the strip's edges show as lines across
  the plate at y ~3760 and ~3790 in the chip-2 stripped shot, so the strip is drawn 24 wide
  where `tl1`'s is 17; the tail x 3735-3752 and the plate's tab x 3735-3765, y 3805-3830).
- Metal overlay `n34_mov.png` (2.4x): the rail contacts (3664,4633), (3664,4807), the VCC
  contacts, the pads.
- **NOR 3 (y 4469-4653, at 0,781)**, placed 2026-11-17 17:48 -0600. It was left out of the
  first round because its top arm lands on the diffusion under the rail at y 4425-4488, then
  unread. That diffusion is the VSS box below the gate of the inverter above (contact ring in
  the metal shot at about (3660,4455); `px.py col 3668 4296 4500 4`: clean shot tan y 4432-4488,
  the gate y 4408-4424, the node y 4384-4400, and field y 4352-4372, where the chip-2 stripped
  shot is greener than red). `cellcheck.py tl3_nor`: n3 2 of 57 blocks bad, median 0.97 (n2 4,
  n4 6). Overlay `n3_ov.png` (3.4x, both stripped shots).

Rows and wiring (`n12_rows.png`, `n34_rows.png`, 3.3x in three shots; `trk_both.png`,
`trk4920.png`, 4x in four shots):

| Row | Net | Where it goes |
|---|---|---|
| y 3712-3732 | `rst_ck` (NOR 1 gate 1) | west out of the strip |
| y 3755-3775 | `rcs_a2` (NOR 1 output) | west out of the strip |
| y 3798-3818 | `tl3_w3803` (NOR 1 gate 2) | pad with a contact (3540,3803) at the north end of a metal x 3533-3548 (`follow.py 3541 3850`: (3543,3806)-(3542,4596)). The metal has two more contacts on pads: (3540,4068), whose poly goes east to the buried contact box on the node of the pair's upper unit (**the driver of `tl3_w3803`**, below), and (3540,4590) |
| the pad (3540,4590) | `tl3_w3803` | its poly is an L: south along x 3533-3555 and east along y 4667-4687 as **NOR 4's gate 1**; a row y 4579-4599 also goes east from the pad: **NOR 3's gate 2** |
| y 4493-4513 | `tl3_w4373` (NOR 3 gate 1) | west out of the strip |
| y 4536-4556 | `tl3_w4546` (NOR 3 output) | west under the metal x 3540 (smooth pale poly in the clean shot, no hole) out of the strip |
| y 3886-3906 | `tl3_w3419` (NOR 2 gate 1) | west under the metal x 3540 (no pad) out of the strip, to a pad (3497,3890) |
| y 3929-3949 | `tl3_w3939` (NOR 2 output) | west out of the strip |
| y 3972-3992 | `tl3_w3982` (NOR 2 gate 2) | west under the metal x 3540 (no pad) out of the strip, to a pad (3497,3978) |
| y 4710-4730 | `tl3_w4720` (NOR 4 output) | pad with a contact (3540,4720) (`textmap.py 3480 4690 3570 4750`: ring, bright centre, green hole); a metal south from it (`follow.py 3540 4718 S`) to a pad with a contact (3540,4912), whose poly goes on east along y 4930-4948: the data row of the unit below (`findcell`: `tl1_ua` again), not drawn |
| y 4753-4773 | `tc1_o3527` (NOR 4 gate 2) | west out of the strip |

So `tl3_w3803` gates NOR 1, NOR 3 and NOR 4, and NOR 4's output is the data of the second
latch, if that unit is the copy `findcell` says it is (believed).

### The cross-coupled pair (west column, y 4046-4330): traced (its join read in run 14)

    tl3_w3803 = NOR(tl3_w3939, tl3_w4243)              upper unit
    tl3_w4243 = NOR(rcs_x1, tl3_w3982, tl3_w3803)   lower unit

A set/reset latch: `tl3_w3939` high makes `tl3_w3803` low; `rcs_x1` or `tl3_w3982` high
makes `tl3_w4243` low and so (with `tl3_w3939` low) `tl3_w3803` high. `tl3_w3803` is the
metal x 3540 that gates NOR 1, NOR 3 and NOR 4. `tl3_w4243` goes nowhere else.

It is the mirror image of `tla`'s inverter `rcs_u3425` and NOR `rcs_b1` east of R3 (x 2778-3088,
y 3390-3695): the same column, rail boxes, node strips under the rail, loads with their plates,
the strap, and the vertical poly under the rail's edge. Drawn from this cluster's photos, with
`tla`'s lines mirrored as the first draft (x' = about 6650 - x, y + 651; the parts fit to
within 10 px, not as one rigid copy, so no `@inst`).

- **Upper unit.** Column x 3597-3630 west of the rail; one gate row y 4101-4120 from the west;
  above it the node, which goes east under the rail (strip y 4065-4092) to a box east of the
  rail (x 3712-3752, y 4065-4151) and the load (plate A x 3760-3812, VCC box under the VCC
  rail, contact (3842,4100)); below the gate the rail's VSS box (contact ring (3655,4152)).
  The node's buried contact box (3582-3612, 4056-4092) carries the poly that runs west to the
  pad (3540,4068) of the metal x 3540 (`g_m.png`, 3.6x metal: one outline from the pad to
  the box; `g_w2.png`, 4.4x both stripped shots). In `tla`'s mirror the same box has no poly
  leaving it.
- **Lower unit.** The column goes on down (y 4129-4313) with two gate rows from the west,
  y 4191-4209 and y 4281-4299; the node between them goes east under the rail (strip
  y 4228-4252) to a second box east of the rail (x 3712-3752, y 4215-4320). There the arm of
  the pad (3783,4290) crosses it at y 4268-4290: the third pull-down, to the rail's VSS box
  below (contact (3663,4330)) through the link y 4296-4320. The pad is the bottom end of the
  strap, the metal x 3765-3800, whose top pad (3782,4137) is plate A's pad, tied to the upper
  node's box by a buried contact: so the third gate is `tl3_w3803`. Load: plate B (x 3760-3812,
  y 4180-4248) over the strip y 4213-4243 to a VCC box with two contact rings ((3846,4222),
  (3843,4262)); the plate's pad has an arm west tied to the top of the box by a buried contact.
- **The node's buried contact box of the lower unit** (3580-3614, 4228-4260) is a poly patch
  from which nothing leaves (`px.py row 4243 3516 3640 3`: field under the metal x 3531-3552,
  field x 3558-3570). In `tla`'s mirror this is the box that carries `rcs_b1` out.
- **The vertical poly** x 3690-3710, y 4097-4196, under the rail's east edge: a second
  pull-down on the upper node, between the rail's VSS box (west) and the node's box (east). It
  is over a channel at y 4118-4153 (`px.py row 4135 3676 3764 2`: clean shot 230-244/165-177/
  115-125 across x 3692-3708, the VSS box's tan up to x 3684; `row 4108`: 178-194/155-175 over
  the field above). Its top is a cap 5 px below the upper node's strip, with no tie seen.
  **Its bottom end is taken as joined to the lower unit's plate arm** (`?P 3704,4182:3728,4204`),
  which makes its gate `tl3_w4243` and the pair a latch. Evidence: between the poly's end
  (x 3690-3710, to y 4196) and the arm's buried contact box (from x ~3712) no shot shows field,
  only dark lines for about 10 px (`px.py row 4184`, `4190`, `4196 3684 3770 3`; `g_j1.png`,
  `g_j2.png`, 6.6x four shots: at the limit of the photos); two separate polys do not lie
  that close anywhere else here (rows are 23 px apart or more); the poly runs 43 px past its
  channel for no other reason; and without the join the gate floats and the lower unit drives
  nothing. Without the `?`, `tools/unsure.py --equations` gives NOR(`tl3_w3939`, a floating
  gate). **Believed, not seen.** (So until run 14, which read the place and drew the join firm: "The pair's
  join, read at its own place", below. The foot is `P 3704,4183:3728,4201` now.)
- The metal x 3540 crosses the rows y 4101-4120, 4191-4209 and 4281-4299 without contacts. At
  (3542,4286) the chip-2 metal shot has a dark spot on the metal that looks like half a ring
  (`g_ov2m.png`); the clean shot has poly colour straight through and no hole, and the chip-1
  metal shot is plain there (`textmap.py 3518 4262 3566 4308 2 --acid`, against the real
  contact at (3540,4068): `textmap.py 3518 4050 3566 4088 2 --acid`). No contact.
- Which areas east of the rail are diffusion was taken from the chip-2 stripped shot (red over
  green by 22-31 in the two boxes down x 3732, against -5 to 6 for field: `px.py col 3732 4050
  4330 4 acid,acid1b`), because the clean shot's colours are ambiguous there.

Overlays: `g_ov2.png` (clean shot), `g_ov2m.png` (metal), 3.4x.

| Row | Net | Where it goes |
|---|---|---|
| y 4101-4120 | `tl3_w3939` (reset of `tl3_w3803`) | west under the metal x 3540 out of the strip |
| y 4191-4209 | `rcs_x1` (set) | west out of the strip |
| y 4281-4299 | `tl3_w3982` (set) | west out of the strip |

### The inverter (west column, y 4345-4490): traced

    tl3_w4373 = NOT tc1_o3527

A rail gate, `tl1`'s inverter `tl1_w4243` again (its lines moved by 1041,130 and fitted on
`h_ov.png`, 3.4x both stripped shots): the gate row y 4405-4423 comes from the west and
crosses under the rail; the node is the diffusion under the rail above it (y 4382-4402), with
a part west of the rail whose buried contact box (3579-3623, 4359-4395) carries the output
row y 4363-4383 west; below the gate the rail's VSS box (y 4425-4488), on which NOR 3's top
arm lands. Load: the node's strip east (y 4376-4399) under the plate (x 3763-3817) to a VCC
box (contact (3845,4395)); a tail x 3737-3757 down from the strip into the tab box below the
plate's left end (`h_tail.png`, `h_tailm.png`, 5x four shots). The tab's tie was `?`, as in
`tl1` (AMB-026), until run 13, which read it and drew it firm (tail x 3738-3753; "The west column's load ties"). Between this unit's node and the VSS box of the pair above there is field
(y 4352-4372).

| Row | Net | Where it goes |
|---|---|---|
| y 4363-4383 | `tl3_w4373` (output) | west under the metal x 3540 out of the strip |
| y 4405-4423 | `tc1_o3527` (input) | from the west |

### The row y 2899 and the thin metal x 4099-4111 north of track A: traced, six stretches uncertain (run 10)

**The row.** `tl2`'s row y 2890-2908 of `rst_ck` (from `tl1`'s pad (2502,2899), through `tl2`'s
track H pad (3410,2899); `tl2`: "every known end is a gate") enters at x 3533 and runs east
across the whole strip at y 2892-2906 to a pad with a contact (4103,2899). It is in the open
except under the west rail (x 3644-3704) and the east rail (x 3989-4049), where it is protected
poly at the same height with no hole; the VCC rail's top (y ~2922) is south of it. One poly, no
other pad (`textmap.py 3530 2881 4140 2918 3`, clean map and chip-2 metal map: the row is the
bright band between its two edge lines in the metal shot; the two dips at x 3641-3644 and
x 4052-4058 are the rails' margin lines; overlay `r10_row_ov.png`, 2x).

**The pad (4103,2899)**: poly x 4086-4126, y 2880-2913, orange in the chip-2 stripped shot;
ring with a bright centre at x 4100-4109, y 2893-2902 in both metal shots (B in chip 2, C-D in
chip 1), a hole x 4100-4109, y 2896-2908 in the clean shot; field east of it, then the metal
x 4142-4154 of another net (`textmap.py 4052 2866 4166 2962 3 --acid`; overlay `r10_pad_ov.png`,
4x). The pad's metal leaves south only: ring y 2905-2919, then the thin metal x 4099-4111,
bright (C-D) from y 2920.

**The thin metal from the pad to track A** (y 2905-4106, where run 5's drawing of track A
begins). It runs over the node boxes of the column's units, which sit at x 4076-4114 east of
the rail, and over the node diffusion of `rcs_mn3852`'s unit. `tools/t.sh tl3 tl3_thin.py 4095
4115 2905 4110 --thr 176 --min 8` lists 25 stretches where neither metal shot shows metal: eleven
of 8-12 px (plain edges) and fourteen of 15-39 px in six groups, each over a box. The six are
drawn `?M`; the rest firm:

| `?M` | What lies under it | What the shots show (`textmap.py 4088 Y0 4124 Y1 3`) |
|---|---|---|
| y 2964-3021 | E1's node box | dark y 2967-3018; a spot at (4103,2986-2992) bright in chip 1 only (B-C), dim in chip 2; no hole |
| y 3381-3444 | the box of `tla`'s inverter `rcs_mu` | dark y 3384-3440; a spot at (4101,3410-3419), A-B in both chips, clean 1-4, no hole |
| y 3527-3574 | the node box of `tl3_e3550`'s NOR | dark y 3530-3568, no spot (run 7: stub only, pass-over) |
| y 3686-3748 | the box of the inverter at y 3655-3745 | dark y 3689-3744; a spot at (4101,3716-3725), A-B; no hole |
| y 3771-3969 | the diffusion column x 4072-4106, y 3778-3842 east of the rail (run 7's; over it the line is narrow and dim from y ~3783, bars of 10-12 px: marked from here since review 13), then `rcs_mn3852`'s node column, lengthwise | the line is 6-9 px wide and dim (A-B in chip 2, 8-A in chip 1, about bare ground's level) with four bars of 16-29 px; at 5x it is a metal-coloured line in both metal shots, and the clean shot has an unbroken protected strip x 4108-4120 beside it for the whole 150 px (`r10_tmE.png`) |
| y 4051-4108 | `rcs_in1`'s node box | dark y 4054-4104; a spot at (4102,4072-4078), B-D in chip 2, 8-9 in chip 1; clean 0-2 with a few green samples, no round hole |

None of the six has a pad or a widening; the spots are those run 8 measured against this metal's
two real contacts (Ambiguity 12): 6-9 px, at or under the line's own brightness, with no hole in
the clean shot, where the contacts (4103,2899) and (4104,5633) have a 12 px centre in a ring and
a hole.

What follows, **marked** (Ambiguity 13):

    the row y 2899 (tl1's w3594) = rst_ck
    tl1_w3636 = NOR(rst_ck, ck_out)              tl1's first latch is open while rst_ck and ck_out are low
    tl1_w4678 = NOT(rcs_x1 OR rst_ck AND tl1_w4360 OR tl1_w4703)     tl1's second latch is open while rst_ck is high
    rcs_a2    = NOR(rst_ck, tl3_w3803)

so `tl1`'s two latches in series (whose output goes into `rcs_e4`) are a master and a slave on
`rst_ck`, like latches B and C here. The names are gathered by alias (`rst_ck`: the wire `tl1` called w3594,
the wire `tl1` called w3594, `rst_ck`), not merged. Firm without any uncertain item: the row is
on the pad, and the pad's metal is the thin metal down to y 2964.

### The thin metal x 3948-3962, end to end: traced, six stretches uncertain (run 9)

One metal, 13 px wide, from the pad with a contact (3930,3614) on the foot of the load plate of
`tl3_e3550`'s unit (east to x 3954, then south) down the column between the VCC rail and the east
VSS rail to the pad with a contact (3953,5458) on `tl3_e3550`'s row in the foot. Both ends are
real contacts on widened pads (review 7; `textmap.py 3906 3590 3972 3640 3`, `3940 5300 3972 5480
3`). Between them it has no pad and no widening.

**How its continuity was measured**: `tools/t.sh tl3 tl3_thin.py 3944 3966 3628 5450 --thr 176
--min 8` (a tool of this run: for every y the brightest 3x3 sample across the line's width in
each metal shot; it lists the stretches where neither shot reaches 176, which is above bare
ground there, 163 in chip 2 and 143 in chip 1 at (3978,5000-5050), and below metal, 192-240).
It lists 33 stretches:

- 27 of 8-13 px: the bar a metal shows over any edge that passes under it. The same line has
  the same bars over the foot's plain poly rows (y 5310-5320, 5335-5342, 5355-5363, 5399-5407,
  5420-5428: 8-11 px), where nothing can be in doubt.
- **six places of 14 px or more, each over a load-tie box**: y 3780-3796 and 3802-3821 (17 and
  20 px: the tie box of `rcs_mn3852`'s load), y 4277-4291 and 4305-4320 (15, 16: e3's),
  y 4455-4492 (**38 px**: the rail NOR's at y 4345-4514), y 4673-4686 (14; chip 1 dark to y 4706:
  latch C's upper tie), y 4783-4805 (23: latch C's lower tie), y 5103-5116 and 5129-5143 (14, 15:
  e5's). (A seventh, y 5437-5450, is the ring of the south pad's contact.)

Those six are drawn `?M` (y 3775-3826, 4272-4325, 4450-4497, 4668-4691, 4778-4810, 5098-5148);
everything else is drawn firm. Views of two of them, 6x, both metal shots and the clean shot:
`r9_tm_c.png` (y 4455-4492: no metal brightness at all over the box, two dim spots; the clean
shot has a pale box under it) and `r9_tm_f.png` (e5's: bright spots at y 5088-5100 and 5113-5128
on the line's east half between two bars). The two stretches over latch C were drawn firm by run
6; they are uncertain like the others now (same nets either way).

What follows, **marked** (the six `?M` and the plate's tie, Ambiguities 10 and 11; and it assumes no contact at the spot (3955,4541), Ambiguity 6, the most contact-like place on the line):

    rcs_e4 = NOR(tl1_w4678, tl3_e3550)          (tl1's NOR; its second input was tl1's w4937)
    tl3_e3550 = NOR(rcs_mu, tc2_o5175)          = R9's match AND NOT tc2_o5175

so `rcs_e4` is low while the row address equals R9 and `tc2_o5175` is low, or while `tl1`'s
latch output `tl1_w4678` is high. The names are gathered by alias (`tl3_e3550`: that metal's second label, tm3955_u,
the label tm3955 of `tl3`'s thin metal, the wire `tl1` called w4937), not merged (trap 17). Firm without any uncertain item: `tl3_e3550`'s
row is on the thin metal's south pad, and the thin metal's north pad is on that load plate.

The metal crosses node boxes too, with no contact drawn at any: latch C's inverter box at
(3955,4541) (Ambiguity 6) and the tie boxes themselves. Over y 3864-3984 it lies lengthwise on
the edge of the diffusion wire of `rcs_mn3852`'s node (run 8), which shows as a dark line down
its middle with the bright strip on its east half (`textmap.py 3940 3600 3972 4060 3`).

### The foot, y 5345-5660: wiring, traced (run 9)

A crossing field: poly rows run from `tl2`'s strip (x 3533) to `tl4`'s (x 4250) under the metals
that come down out of the cluster. There is no diffusion in it (`opendiff.py 3533 5300 4250
5660`: rims only; the outlined slots between the rows are open field, and what the Inventory of
run 5 took for "outlined areas the enable row may gate" are those slots). Views `r9_foot_sv.png`
(1.7x, metal over clean), `r9_pads.png` (5x, three shots), `r9_dip.png` (6x), overlay
`r9_foot_ov.png`.

How the rows were read: the clean shot as text at 3 px (`textmap.py 3530 Y-15 4258 Y+16 3` for
Y = 5371, 5415, 5458, 5500, 5630): protected poly under each metal, textured poly in the open,
no stretch of field on any row; and in the open stretches both metal shots (`px.py row` / `col`:
the chip-1 metal shot's green is 66-89 on a row and 124-139 on field). How the crossings were
read: a text map down each metal (`textmap.py X-15 Y0 X+16 Y1 3` for X = 3566, 3608, 3955, 4037,
4105, 4192, 4236): over each row the metal is bright over the row's middle with a 6-9 px dark bar
at each edge of the row, and the clean shot under it is protected poly with no hole: a pass-over
(trap 15: no widened pad on any row except the pads below).

| Row (y) | West end | East end | Net |
|---|---|---|---|
| 5365-5378 | `tl2`'s row of `rcs_x1` at x 3533 | the pad with a contact (4192,5373) in mid-run of latch C's clear metal; field east of the pad | `rcs_x1` (alias of `rcs_x1`) |
| 5408-5421 | `tl2`'s row from track G's bottom pad (3368,5414): `tl3_w5025` | x 4250, where `tl4` draws it on to its pad (4279,5413) and a metal north to the gate row y 5240 of the inverter under the rail's south end | `tl3_w5025` (alias of the wire `tl3` called e5240) |
| 5450-5465, west | `tl2`'s row of `tl3_e3550` at x 3533 (5 px higher west of x 3551) | a pad with a contact (3953,5458): the south end of the thin metal x 3948-3962 | `tl3_e3550` |
| 5450-5465, east | a pad with a contact (4040,5458), whose metal x 4036-4048 goes south | x 4250: `tl4`'s row of its strong inverter | `c4l_l3` |
| 5493-5508 | `tl2`'s pad (3518,5498) at the end of track F's arm: `tl3_w4546` | x 4250, where `tl4` draws it on to its pad (4321,5504) and a metal north to gate 1 of `rcs_mv`'s NOR | `tl3_w4546` (alias of the wire `tl3` called e4372) |
| 5621-5641, east | track A's south pad (4104,5633) (run 6) | x 4250: `tl4`'s row `rst_ck` | `rst_ck` |

The rows y 5535-5550 (`tla`: `tla_w3417`) and y 5576-5594 (`bw`: `rc_stepreq_n`) and the west
part of y 5621-5641 with its pad (3739,5630) (`amrw`: `amr_eq_r3`) were drawn by those blocks.

What follows (all four joins on geometry without an uncertain item; `tools/unsure.py` lists no
new net):

    tl3_e4852 = NOT(rcs_x1 OR rst_ck AND tl3_e4537 OR tl3_e4720)     latch C: cleared by rcs_x1, open while rst_ck is high
    tl3_e4635 = NOT tl3_w5025                                       latch C's data = latch B's true value
    rcs_mv    = NOR(tl3_e4852, tl3_w4546)                           gate 1 is NOR 3's output
    tl4_w4545 = NOR(rst_ck, ck_out, tla_w3417)                    (tl4's NOR: its second input is rst_ck)

- **`rcs_x1` clears a fifth latch** (latch C, beside `tl1`'s two and latches A and B).
- **Latch C takes latch B's value**: the inverter under the rail's south end is fed with latch
  B's inverted output. Latch B is open only while track A is low and latch C while it is high
  (run 6), so B and C are a master and a slave on the two levels of one signal, and that signal
  is `rst_ck` (believed a flip-flop: both latch equations are marked, the load ties).
- Track A's signal is `rst_ck`, the enable of `tcw`'s cross-coupled pair `fld_a_in` / `tcw_o3820`
  (the latch that takes `tl5`'s latch c, the candidate field flip-flop: `notes/operation.md`).
- **The two pads at y 5458 are two nets.** Between them, x 3975-4022, is plain field in the
  chip-2 metal shot, the chip-2 stripped shot and the clean shot (`r9_pads.png`; clean map values
  1-3 there, as on the large field at y 5615-5645; the hourglass outline is the two pads' rims).
  West pad: `tl3_e3550`'s row and the thin metal x 3948-3962 (ring, centre x 3946-3958,
  y 5453-5462 in both metal shots, hole x 3949-3958 in the clean shot: `textmap.py 3940 5300 3972
  5480 3`). East pad: `c4l_l3`'s row and a metal south (`textmap.py 4022 5440 4053 5600 3`).
- So **`tl3_e3550`, the second input of `rcs_e4`'s NOR in `tl1`, is the net of the thin metal
  x 3948-3962**, which is drawn end to end (above): `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`),
  marked.
- Things looked at and left: on row y 5371 the clean shot has a dark stripe at x 3881-3887; it
  is the VCC rail's margin line, which crosses the field above and below the row too (`px.py row
  5371 / 5415 / 5392 3866 3902 3 all`; both metal shots have poly there). On row y 5500 the
  same at x 3545-3551, the gap between `tl2`'s pad metal and the metal x 3566 (`px.py row 5500
  3530 3562 3 all`). The thin metal x 3948-3962 is dim in the chip-2 metal shot over row y 5415
  ((3955,5411-5417), R 80-130) and bright in chip 1, with protected poly and no hole under it: a
  blemish. In the gap between the metals x 4192 and x 4236 the three rows are poly (`px.py col
  4214 5400 5512 4 all`).
- Metals: `tl2`'s track J arm (`tl3_w3982`) turns south at x 3608 and its track H arm
  (`tc1_o3527`) at x 3566; both are drawn to y 5660 (`follow.py`: they end at (3608,5942) and
  (3563,5724)). The metal from the east pad is drawn to y 5660 (`follow.py 4037 5520 S` runs
  into the wide metal at y ~6100, not looked at). The west rail and the VCC rail are drawn on to
  y 5660; neither has a contact in the foot. South of y 5660 both rails turn east
  (`r9_south_sv.png`, 0.95x): not drawn.

### South of the foot, y 5660-6350: wiring, traced (run 11)

Sparse wiring between the cluster's foot and the left array's upper rows (`ur`). No device and no
diffusion (`tools/t.sh tl3 opendiff.py 3533 5660 4250 6350`: none; the outlined khaki areas in the
clean shot are the open field between the metals' protected margins). Survey `r11_sv.png`
(0.89x, all traces); `cache/scratch/tl3/inbox.py X0 Y0 X1 Y1` lists every package's items in a
rectangle. Read from text maps of both metal shots, the clean shot and the chip-2 stripped shot;
overlays `r11_ov_all.png` (0.89x), `r11_ov1.png`-`r11_ov4.png` (2.4-3.3x), `r11_Ls.png` (2.1x,
three shots, the rails).

How a crossing was read, as in the foot: under a metal that passes over a row the metal is bright
over the row's middle with a dark bar at each edge of the row, and the clean shot has protected
poly and no hole. How a pad's contact was read: a bright centre in a dark ring in both metal
shots and a green hole in the clean shot.

| Piece | What | Read from |
|---|---|---|
| S1 | The metal x 3560-3572 of `tc1_o3527` (`tl2`'s track H arm) ends on a pad with a contact (3565,5720). The pad's poly row, y 5708-5728, runs east across the whole strip under seven metals (x 3608, the west rail, `amrw`'s x 3738, the VCC rail, x 4042, x 4192, x 4236), with no pad, to x 4250, where `tl4` draws it on to the pad (4497,5720) of `tc1_o3527` | `textmap.py 3540 5690 3600 5744 3 --acid` (centre x 3561-3570, y 5717-5723 in both chips; hole x 3558-3567); `textmap.py 3590 5700 3922 5740 4 --acid`, `3918 5700 4262 5740 4 --acid` (edge lines at y 5704-5708 and y 5728-5732 unbroken in both metal shots; no hole on the row) |
| S2 | The metal x 3602-3614 of `tl3_w3982` (`tl2`'s track J arm) ends on a pad with a contact (3607,5938). Its poly row, y 5926-5946, runs east under the west rail, `amrw`'s metal and the VCC rail to a second pad with a contact (3954,5938); the poly ends there, and a thin metal runs on east along y 5933-5945 to x 4250, where `tl4` draws it on to the pad (4583,5936) of `tl3_w3982` | `textmap.py 3585 5915 3632 5960 3 --acid` (chip 2's centre is only 9-B, chip 1's B-C; hole x 3600-3615); `3930 5912 3990 5962 3 --acid`; `3616 5916 3948 5960 4 --acid`; `3960 5922 4262 5956 4` |
| S3 | The metal x 4036-4048 from the pad (4040,5458) (`c4l_l3`) runs south over the row y 5718 and `tla`'s row y 5848 to y 5882, west along y 5866-5882 to x 3904, and south at x 3904-3920 over the rows y 5936 and y 5979 to a pad with a contact (3910,6068). The pad's poly runs west under the VCC rail to x 3797, turns south (x 3797-3817), passes under the horizontal part of the VSS rail's L and ends on a pad with a contact (3801,6286). From that pad a thin metal x 3794-3808 runs south out of the strip: `ur`'s `c4l_l3` | `textmap.py 3890 5856 4060 5896 3`; `3780 6030 3945 6102 3 --acid`; `3770 6096 3850 6262 4 --acid`; `3760 6250 3850 6356 3 --acid`; the crossings `3594 5826 3624 5872 3`, `4028 5826 4058 5866 3`, `3896 5958 3930 6002 3` |
| S4 | The west rail (VSS) runs on south to y 6244, turns east along y 6198-6244 to x 3934 and goes south as a leg x 3888-3934 out of the strip (`ur`'s `vss` x 3913). The VCC rail runs on south to y 6157, turns east along y 6109-6157 to x 4174 and goes south as a leg x 4126-4174 (`ur`'s `vcc` x 4150). No contact on either | `px.py row 5900 3630 3710 4`, `row 6222 3630 3960 6`, `col 3670 6170 6270 4`, `col 3800 6180 6260 4`, `col 3910 6170 6360 6`, `row 6000 3806 3886 4`, `col 4000 6090 6180 4`, `row 6300 4110 4190 4` (all `metal`); `follow.py 3846 5680 S`; `r11_Ls.png` |
| S5 | The row y 6317-6337. West piece: `tl2`'s row of `r3_hi_zero` runs on east from x 3533, under the L3 metal and the VSS leg, to a pad with a contact (3973,6329) (pad A); its metal x 3967-3979 runs south out of the strip to `ur`'s pad (3968,6410). Bare ground from x 4004 to x 4064. East piece: a pad with a contact (4083,6327) (pad B), whose thin metal x 4077-4089 runs south out of the strip (`ur`'s `rst_c`) and whose poly runs east under the VCC leg to x 4250, where `tl4` draws it on to the pad (4929,6323) of `rst_c` | `textmap.py 3533 6300 3790 6346 4`; `3812 6300 3970 6348 4 --acid`; `3930 6290 4262 6352 4 --acid`; `3948 6296 4002 6548 3`; `4056 6296 4128 6356 3 --acid` |

What follows, in the full extraction (2,342 nets, 4,200 transistors, 0 errors, 0 warnings; four
nets fewer than before the run; `tools/sameconn.py dc5aba1` lists exactly these four joins and
nothing else; `tools/unsure.py`: no new net joined through an uncertain item, and no uncertain
item drawn):

    tl3_w4720 = NOR(tc1_o3527, tl3_w3803)        NOR 4's gate 2 is tc1_o3527   (firm)
    tl3_w4373 = NOT tc1_o3527                    the inverter's input too      (marked as before: its load tie)
    c4l#_nx_g = NOR(c4l#_nx_n, c4l_l3)        # = 0..3: the 4-bit counter's L3 line   (the cells are marked, as before)
    c4l_l3 = NOT tl4_w4243                    (tl4's strong inverter; marked: its load tie)
    c4l#_m <-> vss through gate rst_c        the 4-bit counter's pass gates ("gab"; the cell's node b is vss: mra run 7, 2026-12-10)

- **the wire `tl3` called w4763 is `tc1_o3527`** = NOR(`tc1_o3095`, `tc1_o3353`), cell B of the top-centre gate
  column (`notes/blocks/tc1.md`), which `tl6` and `tl5` had followed west as far as `tl4`'s pad
  (4497,5720). It is gate 2 of NOR 4 and the input of the west column's inverter: `tl3_w4373` =
  NOT `tc1_o3527`, and through it NOR 3 and `rcs_mv`: `tl3_w4546` = NOR(`tl3_w3803`,
  NOT `tc1_o3527`), `rcs_mv` = NOR(`tl3_e4852`, `tl3_w4546`). Alias in the trace (the canonical
  name is `tc1_o3527`). No uncertain item on the join.
- **`tl3_w3982` is the wire `tl5` called w5936**, the bus line x 5063 of `tl5`, which leaves that strip south at
  (5053-5073, 6350). So the net that holds `rcs_cond` low, gates NOR 2 and resets the pair still
  has no driver in the top-left logic: it comes from south of y 6350. No uncertain item.
- **`c4l_l3` is `c4l_l3`**: the L3 line of the left array's 4-bit counter is driven by `tl4`'s
  strong inverter, the inverse of the right cluster's latch output `tl4_w4243`. In every bit of
  that counter the value on its way to the master passes NOR(L3, ...) (`notes/blocks/ur.md`,
  `notes/blocks/mra.md`), so **while `tl4`'s latch is clear (`tl4_w4243` low) the 4-bit counter's
  masters are loaded with 0, and it can count only while the latch is set** (traced: the join,
  with no uncertain item on the wire; the two ends are marked as before, the inverter's load tie
  and the counter cell's uncertain items; believed: that the 4-bit counter is the vertical sync
  width counter, `notes/blocks/amr.md`, which would make `tl4`'s latch the "in vertical sync"
  flag). `tl4`'s name stays the net's (`tl4` aliases `c4l_l3` to it); `c4l_l3` is an alias.
- **The 4-bit counter's pass-gate line is the net that clears `tl5`'s latch c**: the gate line of that counter's
  pass gates on `_m` is that net (`tl6`'s join) and is the input of
  `tcw_o3550`. No uncertain item. Its driver was not found by this run: it is the reset copy `rst_c` (`eof` run 99; one name since the refresh of 2026-12-10).
- **`r3_hi_zero` does not reach the 5-bit counter's L3 line.** Its row ends on pad A, whose metal
  runs south to `ur`'s pad with a contact (3968,6410) (seen: `textmap.py 3948 6296 4002 6548 3`:
  one metal x 3967-3979 from pad A over `ur`'s row y 6362-6374 to the pad's centre (3973,6413);
  no metal from there to `ur`'s next pad (3973,6521)). `ur` had that pad on one poly with the
  pad (3757,6410) at the top of `sl_l3`; **there is no poly between the two pads** (below). The
  pad's poly leaves east along y 6402-6422, under `rst_c`'s metal and the VCC leg, seen to
  x 4256 (`textmap.py 4000 6384 4260 6440 4 --acid`); it is outside this strip (`urch`'s
  region begins at x 4240) and not drawn. So the select of `tla`'s selector goes south-east
  towards the channel east of the left array, and `sl_l3` is fed only by the poly that reaches
  the pad (3757,6410) from the west.

**Three corrections to `trace/ur.txt`** (commit a1c5d8b, a commit of their own; each blocked a
join of this piece or would have made a false one):

1. `c4l_l3`, drawn `M 3780,6330 y8500`: the metal is not at x 3780 north of the first counter
   row. From the pad (3801,6286) it runs at x 3794-3808 to y 6674 and steps west on a diagonal
   at y 6674-6698 onto the L3 position (`px.py row Y 3764 3816 4 metal,metal1` for Y = 6345,
   6380, 6420, 6500, 6540-6660, 6680, 6690, 6700, 6710, 6740; `textmap.py 3783 6345 3819 6700 3`:
   bright in both chips all the way, bars only at the edges of `ur`'s rows, field under it and
   no hole; `r11_l3step.png`, 5x three shots: the diagonal is there in both chips). At x 3780
   there is bare ground with an open poly beside the metal. Now `M 3801,6330 y6674 3781,6698
   y8500`.
2. `rst_c`, drawn `M 4095,6330 y8505`: the metal is at x 4077-4091 from the pad (4083,6327)
   down to y ~6602, where it shifts 11 px east (`px.py row Y 4066 4110 4 metal,metal1` for
   Y = 6352, 6400, 6500, 6600, 6660-6720, 6760, 6800, 6900, 7300; `r11_gabstep.png`). Now
   `M 4084,6330 y6602 x4095 y8505`.
3. `P 3560,6400:3985,6420`, the poly that joined the pads (3757,6410) and (3968,6410): between
   the pads there is no poly. `textmap.py 3700 6384 4012 6440 4 --acid`: the edge lines at y 6400
   and y 6424 that the row has west of the first pad (x 3700-3744) and east of the second
   (x 3992 on) are absent from x 3780 to x 3950 in both metal shots (bare-ground brightness on
   every row of the map at x 3820-3876); the clean shot has open field there (values 0-2, no
   poly) and field under the L3 metal and under the VSS leg; the chip-2 stripped shot has 2-7
   at x 3828-3876 where poly is F. Cut to `P 3560,6400:3760,6420`.

`TRACE=ur tools/t.sh tl3 sameconn.py dc5aba1` (`ur` alone, before and after the three edits):
`connections identical`, with one net more (the pad (3968,6410) and its metal are no longer part
of `sl_l3`'s net; alone in `ur` they carry no name and no transistor). With this piece the only
differences in the full extraction are the four joins above.

Things looked at and left as they are:

- **A dark blob on the VSS band where it lies over the vertical poly, (3805-3815, 6205-6235)**, in
  the chip-2 metal shot only (`px.py col 3800 6180 6260 4 metal,metal1`; `r11_Ls.png`,
  `r11_ov3.png`): chip 1 is bright there and the clean shot under it is protected poly with no
  hole (`textmap.py 3770 6096 3850 6262 4 --acid`). A blemish, no contact (a contact would
  ground the L3 line).
- The dark specks on both rails' Ls are at different places in the two chips' metal shots, and
  the clean shot under both Ls is field (pink, with the grey-green centre line every wide metal
  has here): no contact.
- The narrow outlined strip in the clean shot at y 6167-6182, x 3822-3945, between the two Ls, is
  the open field between their protected margins (trap 2), checked in the chip-2 shots as that
  trap asks: `px.py pt 3910,6174 3850,6174 3760,6174 3720,6120 acid,acid1b,metal,metal1` gives
  the colour of the open field beside it in all four (chip-2 stripped 158/155/95 against
  158/155/102 and 155/154/98).
- Pad A's centre is dim in the chip-2 metal shot (5-8 of 16 inside a ring of 2-3) and B-D in
  chip 1, with a hole x 3969-3981, y 6326-6335 in the clean shot: taken as a contact
  (Ambiguity 14).
- The horizontal piece y 5866-5882 of the L3 wire lies 8 px south of `tla`'s row y 5838-5858 and
  does not touch it; the metal x 4042 crosses that row as a pass-over.
- `ur`'s other lines here: the metal of `sl_l3` from the pad (3757,6410) is drawn stepping west
  at y 6560 and is still at x ~3757 at y 6650 (`r11_l3step.png`); `ur`'s `vcc` line x 3630 is
  drawn from y 6330, where there is no metal down to y ~6570 (`px.py col 3630 6330 6620 20
  metal,metal1`). Neither touches anything of this piece; not changed (handoff).

### Run 12: the rows y 2639, 2683, 2813, 2857 (wiring only)

Seven poly rows cross the strip above the cluster, 44 px apart. Three were drawn (y 2724 and 2768
by `tla`, y 2899 in run 10). The other four, each seen as one unbroken row from x 3533 to its east
end (`tl5_tracks.py rows row 3520 4270 5 ...`: poly all the way on the row, field on both sides
between the metals; 1.4x and 1.6x views of the whole length in `metal` and `acid1b`, 2.9x of the
east ends in both):

| Row | West (`tl2`) | East end | Join |
|---|---|---|---|
| y 2639 | `tl2`'s track F (its w3722; top pad (3324,2639)) | on across x 4250 to `tl4`'s pad (4279,2640): bus line 4 | the net is `tl5_w4937` = NOT `tl4_w4068` |
| y 2683 | `tla`'s input g3245 (track I's top pad (3454,2683)) | a pad with a metal contact (4233,2683); its metal runs east as `tl4`'s bus line 5 | the net is `rc_l3` = NOT `tl4_w3113` |
| y 2813 | `tl1`'s w3678 (the pad (3154,2813)) | on across x 4250 to `tl4`'s pad (4366,2812) | the net is `ck_out` |
| y 2857 | `tl1`'s w2857 | a pad with a metal contact (4233,2857), the top end of `tla`'s bus piece x 4233 | the net is `rcs_mn3852` |

The two pads' contacts: green holes in the clean shot (183/180/112 and 157/165/95) under bright
metal (`px.py pt 4233,2683 4233,2857`).

What the joins say (extraction; inputs identified, no gate's logic changed):
- `rcs_bc3460` = NOR(`clk_tl`, `rcs_e3`, `rcs_e4`, NOT `tl4_w4068`).
- `rcs_u3288` = NOR(`rcs_bd3330`, NOT `tl4_w3113`).
- `tl1`'s first latch takes its data from `tla`'s unit: `tl1_w3752` = NOT `rcs_mn3852`,
  `tl1_w4287` = NOT((`rcs_mn3852` AND `tl1_w3636`) OR `tl1_w4070`), with `rcs_mn3852` =
  NOR(`rcs_in1`, `rcs_mu`, `tl3_e3712`).
- `tl1_w3636` = NOR(`rst_ck`, `ck_out`): the enable of `tl1`'s first latch and the gate of E1
  (latch A's enable, `tl3_w3373` = NOT `ck_out`) are one net. **The net still had no
  driver** (it is `ck_out`: `tl4` runs 11-12): the row y 2813 was "the only way left" to it, and it leads only to more gates (five
  loads in all: `tl1_w3636`, `tl3_w4978`, `tl3_w3373`, `tl4_w4545`, `tl4_w4686`). Its driver must be
  on a tap not yet seen: on `tl1`'s metal x 2457 (y 2800-3690), `tl2`'s metal y 2812 (x 2848-3164)
  or `tl4`'s track x 4366 and its rows.

### The west column's load ties, read at their own places (run 13; firm)

Pieces `tua`, `tub`, `tinv`. Read from numbers (at 4x, 7x and 9x the four shots are too blurred to judge a 25 px
box by eye: `r13_A4.png`, `r13_Aub9.png`, `r13_inv7.png`): `tools/px.py`, and three scratch scripts in
`cache/scratch/tl3/`: `r13_map.py X0 X1 Y0 Y1 3` (character maps of several channels side by side), `r13_mat.py
LAYER CH X0 X1 XS Y0 Y1 YS` (one channel as numbers; both copies of `tl2`'s) and `r13_ring.py CX CY [W E N S]`
(the red channel along the row and the column through a box's centre in chip 2's metal shot, chip 1's metal shot
and chip 2's stripped shot). Numbers are 3x3 means of the aligned shots; three values a/b/c below are those three
shots in that order, colours are R/G/B, and four colours in a row are chip-2 metal, chip-1 metal, chip-2
stripped, clean. Overlays: `r13_ov_Aua.png`, `r13_ov_inv.png` (6x, chip 2's two shots).

**What differs from `tl1`.** In `tl1` these boxes lie under thin metal W and were read in the clean shot. This
cluster has no W: the boxes are in the open, chip 2's two shots and chip 1's metal shot show them, poly is orange
there, and the clean shot is dark over the whole group (trap 28) and is used only for the centres' colour. Its
registration is good here: the contact (3783,3368) has its bright centre at y 3370-3376 in both metal shots and
its green hole at y 3372-3376 in the clean shot (`px.py col 3783 3344 3396 2 all`).

**The centres are tie-box centres in all four shots** (`px.py pt 3733,3388 3734,4993 3725,3502 3726,5108 3770,4436
2743,4949 2730,4308 2885,4130 all --r 2`):

| Box | chip-2 metal | chip-1 metal | chip-2 stripped | clean |
|---|---|---|---|---|
| latch A, `tl1_ua`'s (3733,3388) | 163/134/75 | 146/128/63 | 162/145/89 | 91/75/61 |
| latch B, `tl1_ua`'s (3734,4993) | 166/137/73 | 148/128/66 | 155/147/75 | 69/63/54 |
| latch A, `tl1_ub`'s (3725,3502) | 163/129/75 | 143/124/66 | 159/144/87 | 96/84/73 |
| latch B, `tl1_ub`'s (3726,5108) | 169/133/73 | 147/128/69 | 159/144/78 | 109/77/64 |
| the inverter's (3770,4436) | 158/134/82 | 133/121/51 | 154/136/93 | 77/73/63 |
| control: `tl1`'s wide NOR's tie (2743,4949), in the open | 158/141/84 | 141/124/56 | 162/149/99 | 96/75/62 |
| control: `tl1`'s inverter tie (2730,4308) | 166/130/81 | 138/123/75 | 159/140/85 | 73/73/57 |
| control: `tl2`'s tie of `rcs_cond`'s inverter (2885,4130) | 169/122/82 | 131/117/67 | 167/138/96 | 86/75/55 |

For comparison here: field, the cell east of latch A's upper box (3753,3388), 149/142/71, 142/129/73, 138/136/82
(red minus green 7, 13, 2, where the centres have 29-36, 15-20, 8-17); the node's strip (3733,3414) 167/134/81,
151/119/71, 163/146/97; the bar's poly (3733,3364) 161/112/54, 171/78/49, 169/128/67.

**`tua`: the tie of the three-input gate's load (`tl1_ua`), at latch A; latch B's is the same 1,606 px south**
(`r13_ring.py 3733 3388` and `3734 4993` agree value for value; `r13_mat.py metal|metal1|acid r 3712 3762 2 3378
3416 2` and `... 4990 5014 2`). Coordinates of latch A.

- The plate's top bar is orange in the open, y 3359-3369, from x 3724 east to the plate.
- **The box hangs from the bar's west end**: one dark band y 3370-3380 (minimum 36-37/28-40/57-65), the centre
  x 3727-3739, y 3383-3392, a west outline x 3720-3724 (58/38/81) and an east outline x 3741-3749 (59/56/79).
- **East of the box is a cell of field** (x 3750-3757, y 3382-3392, colours above) and then the plate's own outline
  at x 3760: nothing leaves the box east. West of it field ((3711,3386) 155/145/73, 153/137/71, 134/134/75).
- **South, the box is open to the node's strip.** Under the centre: a bar y 3394-3398 (64-75/53-76/74-78), a lower
  cell y 3400-3404 exactly as wide as the box (x 3722-3744: 100-126/88-105/128-158), a dip y 3406 (74-78/64-70/
  94-100), and the strip from y 3408. Beside the box the strip's north edge is one heavy line at y 3396-3398
  (x 3712-3718 and x 3748-3756: 34-53/22-38/38-47), and it runs round the lower cell as a U (legs at x 3719 and
  x 3747, bottom the dip at y 3406). The two lines under the centre are 4-5 px each and about half as deep as the
  outline; two diffusions with field between would show 15 px of dark or a bright cell like the one east of the
  box. This is the build of `tl2`'s tie of `rcs_bd3330`'s load and of `tl1`'s wide NOR's tie (centre, bar, lower
  cell, shallow dip, node): the poly ends over the box and the box's uncovered part lies beyond it.
- Drawn: `P 3726,3358:3741,3392`, `D 3726,3381:3742,3410`, `B 3722,3371:3747,3407`; at latch B
  `P 3727,4964:3742,4998`, `D 3727,4987:3743,5016`, `B 3723,4977:3748,5013` (centre x 3728-3740, y 4989-4997; band
  y 4976-4986, 36/40/57; bar y 5000-5002, 73-81/70/66-72; lower cell y 5004-5008; dip y 5010-5012; strip from
  y 5014).

**`tub`: the tie of the lower gate's load (`tl1_ub`), at latch A; latch B's the same 1,606 px south**
(`r13_ring.py 3725 3502` and `3726 5108`; `r13_mat.py metal|metal1|acid r|acid rg 3710 3762 2 3480 3524 2`).

- The bar is orange, y 3466-3482, from x 3716 east; the third gate's arm of the unit above comes down onto its west
  end (as `tl1` run 9 found at the master).
- **The box hangs from the bar's west part**: one band y 3486-3494 (39/36/51), the centre x 3719-3733, y 3497-3507,
  a west outline x 3712-3716, a south band y 3508-3517 (70-77/54-55/77-98) and below it field ((3718,3523)
  155/142/83, 141/123/61, 143/152/91: green in the stripped shot). West of the box field ((3706,3502) 136/132/67,
  128/122/71, 98/104/66).
- **East, between the centre and the node's strip (x 3746-3757: 170/133/82, 164/128/69, 161/147/93), lies one
  dark band, x 3735-3745** (53-55/33-39/50), as wide as a single outline (the east outline of the upper box, with
  field beyond it, is x 3741-3749) and no darker than the band the poly comes in through. There is no room in it
  for field and a second edge, and no bright cell. In the stripped shot it resolves into a line x 3736-3738 (49-56)
  and a shoulder x 3740-3743 (83-102) before the strip. So the box's ground and the strip are one diffusion with
  the window's edge between them: `tl1` run 9 read the same place, under W in the clean shot, as two saddles 4 px
  wide at the master's x 2694 and x 2703 (here x 3735 and x 3744).
- **The tab's south-west corner** (review round 15): the orange goes on to x 3710 and y 3517 ((3714,3511) 112/69/59,
  130/75/56, 128/86/75; at latch B (3715,5117) 118/80/66, 120/73/47, 128/96/73; chip-2 stripped red minus green
  20-47 at x 3710-3722, y 5106-5120: `r13_mat.py acid rg 3704 3730 2 5106 5128 2`), with field west of it
  ((3706,3511) 138/127/76) and south of it from y 3522 ((3714,3524) stripped 141/149/89). It joins nothing.
- Drawn: `P 3717,3470:3733,3508`, `P 3710,3504:3722,3517`, `D 3718,3496:3748,3508`, `B 3708,3486:3737,3521`; at latch B
  `P 3718,5076:3734,5114`, `P 3711,5110:3723,5123`, `D 3719,5102:3749,5114`, `B 3709,5092:3738,5127` (centre x 3720-3734, y 5103-5112; band
  y 5092-5100, 40/45/50; east band x 3736-3744, 53-54/33-35/62, shoulder 102-112; strip from x 3746).

**`tinv`: the tie of the inverter's load** (`tl3_w4373` = NOT `tc1_o3527`; not a cell). It is `tl1`'s inverter tie,
firm since its run 9, moved by 1041,130: `r13_ring.py 3770 4435 40 30 34 26` and `r13_ring.py 2729 4305 40 30 34
26` agree along the column (chip 2's metal shot: plate's band 148-179, band 49-97, centre 122-173, bottom 87-94,
field 145-165, against 124-182, 36-87, 118-169, 72-89, 148-165) and along the row east of the tail. Here the tail
is in the open (`tl1`'s lies under W), so the tongue is seen in three shots (`r13_mat.py metal|metal1|acid r 3732
3792 2 4398 4452 2`):

- **The tail** is x 3740-3751, plain and bright from the load's strip (y 4398) to y 4441 ((3746,4436) 179/137/83,
  163/122/78, 170/150/96: blue 83, not poly), with a west outline x 3734-3737 and a bottom line y 4444-4446. It was
  drawn x 3737-3757 to y 4447.
- **Its east edge line** is at x 3754-3758 on the rows y 4404-4428 (23-61/22-50/27-63). **On the rows y 4432-4440
  that line is absent**: 84-93/79-87/110-133 there (a plateau; in the stripped shot a local maximum at x 3756),
  and the only line between the tail and the centre is the box's west outline at x 3760-3763, a saddle
  (67-78/56-65/67-69). That is the tongue of the tail into the box.
- **The plate's poly comes down into the box**: the lower band of the plate is orange to y 4419; at y 4416-4420 the
  orange narrows to x 3764-3782 (153-171 at y 4418 against 90-104 east of x 3784), and meets one dark band
  y 4420-4430 (49/31-37/56-62), below which the centre is x 3765-3777, y 4433-4442.
- **Nothing else leaves the box**: east outline x 3780-3788, then field (x 3794-3812: clean shot 141-155/138-151/
  90-96, khaki; chip-2 stripped 158-163/142-158); bottom y 4444-4448, then field (`px.py row 4456 3740 3830 6
  metal,acid`: stripped red minus green -31 to +15). `opendiff.py 3725 4390 3830 4470`: no open diffusion.
- Drawn: the tail `D 3738,4390:3753,4444`, the tongue `D 3746,4430:3776,4442`, the tab `P 3764,4415:3784,4441`,
  the box `B 3758,4421:3788,4455`, in place of the tail and the two uncertain items. The outline under the box is
  double (review round 15; `px.py col 3770 4440 4460 2 metal,metal1,acid`: lines at y 4446, 84/69/85, and at
  y 4452-4454, 90/77/103, with 100/67/118 between), where the tail has one line y 4444-4448 and field from y 4450;
  `tl1`'s tie has the same (72 and 95-96 down x 2729). The box is drawn to the outer line; what the inner stripe
  is (the poly's end over the window's south edge, the reviewer's reading) is not decided. Field below.

Not seen at any of the five boxes: poly through the box's own top band (10 px of dark between the bar or the
plate's band and the centre). That is the standing of every tie box in these columns (`tla` run 2, `tl1` run 9,
`tl2` run 6); the ties are drawn firm as theirs are. If a tie were not there, that load's plate would hang.

**After it** (before the review's two geometry fixes, which changed no connection; `tools/unsure.py --equations 'tl3_w(3419|3550|5025|5156|4373|3803)$'`): `tl3_w3419`, `tl3_w3550`,
`tl3_w5025`, `tl3_w5156`, `tl3_w4373` FIRM (each had no equation without the uncertain items); `tl3_w3803` still
DEPENDS on the pair's `?P`. 1,464 equations, 1,016 firm (1,011), 1,244 uncertain items (1,246).
`tools/t.sh tl3 sameconn.py 4f7d8f7c` and `.venv/bin/python tools/sameconn.py 4f7d8f7c`: connections identical.

### The pair's join, read at its own place (run 14; firm)

Piece `pj`: the bottom end of the vertical poly x 3690-3712 (gate of the second pull-down on `tl3_w3803`) and the
tie box of the lower unit's load plate arm, `B 3716,4178:3747,4210`. The place is in the open (the rail's edge is
at x ~3695; no thin metal here), so all four shots show it. Read from numbers, as run 13's ties (the view
`r14_j7.png`, 7x in four shots, is too blurred to judge a 12 px band): `tools/px.py` and run 13's scratch scripts
`r13_mat.py`, `r13_ring.py` (3x3 means of the aligned shots; three values a/b/c are chip 2's metal shot, chip 1's
metal shot and chip 2's stripped shot, red; colours are R/G/B). Overlay: `r14_ov_pj.png` (6.5x, chip 2's two shots).

- **Foot, centre and arm are one bar.** One top edge line y 4178-4183 runs from x 3715 to x 3765 and one bottom
  line y 4201-4205 from x 3698 to x 3760 (`r13_mat.py metal r 3676 3770 3 4160 4222 3`, the same for `metal1`):
  between them, west to east along y 4192 (`r13_mat.py metal|metal1|acid r 3700 3760 1 4184 4200 2`): the vertical
  poly's foot, bright to x 3715 (142-180 / 124-153 / 134-159); a dark band x 3717-3728; the box's centre
  x 3729-3738 (peak 170 / 151 / 174); a dark band x 3739-3750; the plate's arm from x 3751 (150-170 / 130-171 /
  149-181).
- **The foot.** Over its last 18 px (y 4182-4199) the vertical poly is 5 px wider to the east: its east edge is at
  x ~3711 on the rows y 4160-4178 (x 3712: 85-94, x 3715: 50-78 in chip 2; 68-73 and 58-69 in chip 1 above
  y 4170) and at x ~3716.5 on the rows y 4184-4196 (x 3712: 149-170, x 3715: 104-143; chip 1 132-151 and 88-107).
  The widening begins where the box's top line is. Review round 3 (2026-11-17) had seen the same ("at y 4183-4193
  those samples are poly-bright in all three"). The foot is poly: (3709,4190) 171/140/66, 145/75/36, 146/108/52,
  clean shot 81/59/43 (`px.py pt 3709,4190 3712,4192 3709,4168 3733,4192 3722,4192 3745,4192 3755,4192 3740,4168
  3710,4214 3716,4220 3738,4222 all --r 1`). The poly ends at y ~4200 (drawn to 4196 until now): its bottom line is
  weak (78-92 at y 4202-4205) and below it is field ((3716,4220) 169/157/83, 149/130/67, 161/161/100, clean
  145/132/88).
- **The centre is a tie-box centre**: (3733,4192) 170/138/82, 146/133/69, 174/150/85, clean 93/63/63, as run 13's
  table (163/134/75, 146/128/63, 162/145/89, 91/75/61). South of it the box is open to the node as `tua`'s is (down
  x 3733, `r13_ring.py 3733 4192 4 4 24 26 1`: a half-depth line y 4203-4204 (74), a lower cell y 4207-4209
  (108-112), a dip y 4212 (82), the node from y 4215); north of it one band y 4177-4188 (33), the bar's top edge.
- **The band between the foot and the centre** (its shape alone decides nothing: the correction two items below). x 3717-3728, 12 px at half
  height: a shallower line on the foot's side (x 3719: 66 / 71 / 81), a saddle (x 3721: 74 / 68-72 / 96) and the
  deepest line next to the centre (x 3725: 54 / 43; in the stripped shot a plateau 89-101 rising into the centre).
  The band on the other side, where the plate's arm comes in, is its mirror image: x 3739-3750, 12 px, deepest next
  to the centre (x 3742: 44 / 41 / 62), a shoulder on the arm's side (x 3745-3748: 69-75 / 39-50 / 85-91).
- **Controls: the ties drawn firm in run 13** (`r13_ring.py 3733 3388 30 34 32 26 1`, `3726 3502 28 34 40 26 1`,
  `3771 4437 36 30 34 24 1`; chip 2's metal shot, red). Where the bar's poly crosses into the centre: `tua`,
  y 3370-3381, 12 px, a shoulder on the bar's side (62 to 45) and the deepest line next to the centre (36; chip 1
  46-47 and 28); `tub`, y 3484-3496, 12 px, shoulder 64 to 48, deepest 39 next to the centre (chip 1 a double line,
  47, saddle 54, 34). Where a box's side has field outside: `tua`'s west side x 3718-3725, a V of 8 px, 55;
  `tub`'s west side x 3710-3717, a V of 8 px, 60; `tua`'s east side 10.5 px, flat 59-66, deepest on the outside,
  **and then a cell of field x 3750-3757 (peak 155) before the plate's own outline at x 3763 (57)**: 25 px from the
  centre's edge to the next poly, where the foot here is 12.5 px from the centre's edge, with no bright cell.
- **Correction from review round 16: the band's width and shape do not show a poly entering.** The upper tie
  box's west side, where no poly enters (the node's box lies west of it), has the same shape (`r13_ring.py 3743
  4138 30 26 4 4 1`: x 3725-3737, 12-13 px, a shoulder 70-72 on the outside, the deepest line, 55, next to the
  centre). So the two items above describe the band and are not the evidence. **What separates the cases is the
  band's hue and the missing cell** (the reviewer's test, repeated by the tracer: `px.py pt 3719,4192 3722,4192
  3725,4192 3705,4094 3705,4097 3705,4100 metal,metal1,acid --r 1`, `px.py col 3705 4086 4110 2 metal,metal1`):
  in the band here green over red is 0.52-0.70 in chip 2's metal shot (66/46, 72/45, 54/28) and 0.42-0.56 in chip
  1's (71/40, 61/32, 43/18), poly's orange darkened; in a dark gap that certainly holds field, the 5 px between
  the vertical poly's top cap and the upper node's strip (y 4096-4100, one dark band of 11 px), it is 0.88-1.0
  in chip 2 (41/36, 50/50, 82/79) and 0.73-0.86 in chip 1, and the reviewer measured the same on the 6 px field
  cell between the upper node's box and the gate row y 4101 (0.87-0.93; stripped red minus green -4). The
  reviewer's control of a poly certainly entering a box, the pad's poly into the upper node's box (3582-3612,
  4056-4092) on the rows y 4064-4073: 73 / 91 / 50 over 13 px, green over red 0.54-0.62. And a separate poly end
  (an end line of 7 px) with a box's field-side outline (a V of 8 px) needs 15 px; the foot's edge is 12.5 px
  from the centre's edge.
- **No field between the foot and the box in any shot.** Chip 2's stripped shot, red minus green in the band
  (x 3718-3727, y 4190-4199): 17 to 54, where field reads -22 to +6 (the rows y 4163-4169 east of the poly) and
  the foot 35-50 (`r13_mat.py acid rg 3676 3770 3 4160 4240 3`). In the clean shot the band is dark red-brown
  ((3722,4192) 49/32/28), and the green strip that runs along the vertical poly's east edge above (x 3710-3720,
  y 4160-4178) ends at the foot's top.
- **Not seen**, as at every tie box of these columns: poly through the band (12 px of dark). What is drawn is the
  reading that fits everything seen; the alternative, a poly that ends flush against the box's outline with no
  field between, is not a layout seen anywhere here.
- Drawn: the vertical poly to y 4201 (`P 3690,4097:3712,4201`), the foot `P 3704,4183:3728,4201` (was `?P
  3704,4182:3728,4204`), no other change at the box.
- **Geometry beside it** (no connection): the lower box's west edge above the node's strip is x ~3724, not 3712: a
  dark line down x 3724 from y 4205 to y 4230 in both metal shots (27-54, 34-39; `r13_mat.py metal|metal1 r 3700
  3760 3 4205 4240 3`), field west of it (stripped red minus green -9 to +8 at x 3712-3718, 9-36 east of the
  line), and the strip's top edge line y 4232-4235 from x 3700 to x 3718. Drawn: `D 3724,4215:3752,4240` and `D
  3712,4236:3752,4320` for `D 3712,4215:3752,4320`; the tie's diffusion `D 3724,4179:3747,4217` (was from x 3716).

**After it** (`tools/unsure.py --equations 'tl3_w(3803|4243)$|rcs_a2$|tl3_w4546$|tl3_w4720$'`): `tl3_w3803` =
NOR(`tl3_w3939`, `tl3_w4243`) FIRM (it was NOR(`tl3_w3939`, a floating gate) without the uncertain item);
`tl3_w4243`, `tl3_w4546`, `tl3_w4720` FIRM as before; `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`) DEPENDS only on the
six stretches of the thin metal x 4099-4111 (without them NOR(the wire `tl1` called w3594, `tl3_w3803`): AMB-033). 1,464
equations, 1,017 firm (1,016), 1,243 uncertain items (1,244). `tools/t.sh tl3 sameconn.py 5d55cdee` and
`.venv/bin/python tools/sameconn.py 5d55cdee`: connections identical.

**For `tla`** (its mirror image of this pair, `rcs_u3425` and `rcs_b1`, joined through one `?P` since its run 5):
the same reading there would need the same numbers at its own place, where thin metal E and the strap lie over
the box. Not done here; proposed in the handoff.

### Latch C's two ties, read at their own places (run 15; firm)

Pieces `cu` (the upper unit's tie, `tl1_ua`'s mirrored) and `cl` (the lower unit's, `tl1_ub`'s mirrored). Latch C is
the mirror image of latches A and B (x' = 7700 - x, y + 1302 from latch A), whose ties run 13 read in the open. Here
the thin metal x 3948-3962 lies over the west part of each box and the rail's west edge is at x ~3992-3998, so each
shot shows a part: both metal shots the strip x 3964-3990 between the two metals (open), the clean shot what lies
within about 10 px of the thin metal (to x ~3972; beyond it the gap is dark there), the stripped shots of both chips
everything, with the thin metal's ghost and a dark line along its east edge. Read from numbers, as runs 13 and 14:
`tools/px.py`, run 13's `r13_mat.py` (3x3 means) and `cache/scratch/tl3/r15_raw.py LAYER CH X0 X1 XS Y0 Y1 YS` (raw
pixels of one channel, also of chip 1's other stripped shot `acid1`). Colours are R/G/B; four in a row are chip-2
metal, chip-1 metal, chip-2 stripped, clean. Views: `r14_cu7.png`, `r14_cl7.png` (7x, four shots), overlays
`r15_ov_cu.png`, `r15_ov_cl.png` (8x, chip-2 metal and clean shot).

**`cl`: the lower tie** (`r13_mat.py metal|metal1|acid|acid1b r 3940 3996 2 4776 4830 2`; `r15_raw.py acid1|acid1b g
3940 3990 2 4784 4826 2`; `px.py col 3974 4778 4802 2 metal,metal1,acid,acid1b --r 1`). It is `tub` mirrored, feature
for feature:

- **The bar** of the plate, y 4761-4786, is orange in the open east of the thin metal, to x ~3982 ((3974,4780)
  150/105/41, 171/90/47).
- **The poly comes down from the bar through one band** y 4787-4797 onto the centre. Down x 3974 the band agrees value
  for value with latch A's firm one down x 3726 (`px.py col 3726 3478 3500 2 metal,metal1,acid --r 1`), red/green in
  chip 2's metal shot: 132/93, 95/63, 62/35, 54/27, 48/23, 36/22, 52/47, 102/94 here; 134/107, 100/80, 64/44, 51/27,
  45/17, 39/13, 57/37, 106/87 there; in chip 1's: 131/87, 76/61, 53/55, 50/57, 43/40, 52/31, 82/48 here; 102/83, 57/64,
  47/40, 54/42, 38/41, 38/26, 58/28 there. A shoulder on the bar's side, the deepest line next to the centre, no bright
  cell.
- **The centre is in the open in both metal shots**: x 3969-3981, y 4798-4810, (3974,4804) 178/141/79 and 152/136/67 (a
  tie-box centre: run 13's table has 163-169/129-137/73-75 and 143-148/124-128/63-69). The two stripped shots do not
  show its colour: chip 2's has a brown cast over the strip beside the rail (115/60/45 there; the field east of the
  upper box reads 93/82/53 in it), and the clean shot is dark outside the thin metal's margin (114/121/98; bright,
  173, only at x 3968-3972).
- **West, the box is open to the node's column** (under the thin metal: stripped shots only). From the centre
  westwards along y 4800-4806: one line x 3963-3967; a bright floor x 3956-3962 (clean green 161-173, chip-2 stripped
  red 171-181, chip 1's other stripped shot green 156-166); a shallow dip x 3952-3954 on the rows y 4796-4816 only
  (clean 122-130 against 160-185; chip-2 stripped 126 against 180; `acid1` 104-121 against 160-174), the window's
  edge; the node's column x 3943-3951. **The line**: in the clean shot a saddle, green 109-112 at x 3964-3966 between
  161-173 and 173 (0.65, 5 px). In the two shots with fringes it is merged with a dark line that runs along the thin
  metal's east edge everywhere, over the plain strip too (chip-2 stripped, rows y 4826-4830: minimum 57-62 at x 3970;
  `acid1`, row y 4826: 49 at x 3972), so those two shots (51-58 over 7 px; 30-51 over 10 px) do not add to it. What
  all three stripped shots agree on is the floor's east edge, x ~3962.5, and both metal shots give the centre's west
  edge, x 3968-3969: 6 px between them, one outline's width, no room for field and a second edge. This is `tub`'s
  east side mirrored (a line, a shoulder, the strip), with the floor fully bright because it lies under the metal's
  margin.
- **East**: the outline x 3982-3986 (46-61 / 50-58), then the rail's edge. Under the rail's edge the clean shot is
  pink, field ((3994,4814) 187/130/112, (3998,4814) 190/110/118; poly under the same rail, the third gate's band
  (4020,4886), is 249/184/130): nothing goes east.
- **South**: one band y 4811-4820, orange-dark (down x 3974 in chip 2: 110, 82, 85, 84, 71, 85; (3974,4815) 86/47/30),
  then field from y 4822 ((3976,4826) 169/145/86, 143/123/77).
- **The tab's south-east corner** (the mirror of the corner review round 15 found at latch A): orange south-east of
  the centre, x 3972-3981 in chip 2 and to x ~3985 in chip 1 (red minus green 35-50 at x 3976-3984, y 4808-4814:
  `r13_mat.py metal1 rg 3962 3998 2 4804 4828 2`); x 3982-3988 is plainer in chip 2 (118/97/64). Drawn to x 3986. It
  joins nothing: field south, the rail's field east.
- Drawn: `P 3967,4775:3983,4811`, `P 3976,4806:3986,4819`, `D 3952,4798:3982,4811`, `B 3963,4788:3990,4823`, in place of
  `?P 3965,4782:3983,4822`, `?D 3954,4798:3983,4822`, `?B 3963,4794:3987,4824`.

**`cu`: the upper tie** (`r13_mat.py metal|metal1|acid|acid1b r 3938 3992 2 4654 4720 2`; `r15_raw.py metal r|g 3952
3982 2 4680 4714 1`; `r15_raw.py acid g 3950 3980 1 4680 4714 1`; `r15_raw.py acid1 g 3950 3980 2 4676 4716 2`;
`r15_raw.py acid1b g 3950 3980 2 4676 4716 1`; `px.py col 3960 4676 4716 2 metal,metal1,acid,acid1b`, the same down
x 3970). It is `tua` mirrored. The thin metal's east edge (x 3962) runs through the box, so no shot shows it whole.

- **The bar** of the plate, y 4657-4672, ends at x ~3975 (clean shot; in chip 2's metal shot a bump x 3969-3975 in
  the open, (3972,4665) 148/121/64).
- **The poly comes down through one band** y 4672-4681: clean shot down x 3964, 120, 99, 93, 92, 121 between the bar
  (213) and the centre (187); chip 2's metal shot in the open strip down x 3970, 86/67, 54/35, 38/20, 29/11, 27/14,
  39/32, 63/60 (`tua`'s open band has a minimum of 36-37). No bright cell.
- **The centre**: clean shot x 3960-3973, y 4682-4695 (157-197); `acid1` x 3959-3967 (172). In chip 2's metal shot
  the thin metal has a bright floor under it, x 3956-3962, y 4683-4695 (to 217), and the part in the open, x 3968-3972,
  is dim (90-100; (3970,4689) 93/84/48). Chip 2's stripped shot shows it bright only at x 3958-3965, y 4682-4689
  (green 166) and dim (60-70) at x 3968-3973, y 4684-4693.
- **West**: the outline x 3952-3958, a cell of field x 3943-3950 ((3946,4687) stripped 144/147/78, clean 177/145/114),
  the plate's outline: `tua`'s field cell, mirrored. **East**: the outline x 3975-3981, then open field x 3982-3990
  ((3986,4688) 151/147/78, 125/114/59), then the rail; under its edge field ((3994,4688) clean 179/130/109). Nothing
  leaves either side.
- **South, under the centre**: the window's uncovered part y 4701-4707, as wide as the box (clean 174; chip-2
  stripped green 146-149 at x 3956-3962; chip-2 metal 203-215 under the thin metal, 108-126 in the open), a shallow
  dip y 4708-4710 **over the box's width only**, x 3952-3978 (chip-2 stripped 95-99, where the same row west of
  x 3950 reads 129-145: the strip), and the node's strip from y 4711: `tua`'s lower cell, dip and node, in all four
  shots. The window lies partly in the strip.
- **The line between the centre and that part, y ~4696-4700, is where the shots differ.**
  - Chip 1, three shots, a saddle: clean shot down x 3964 (raw green) 172, 139, 113, 109, 118, 147, 174 (0.64 of the
    centre, about 5 px); `acid1` down x 3962: 172, 120, 97, 93, 123, 158, 174 (0.54); chip-1 metal down x 3970: 91, 74,
    57, 66, 93, 101. Beside the box the strip's own edge reads 38-48, 27-31 and 34-36 in the same three.
  - Chip 2's metal shot, one line of about 6 px: under the thin metal (x 3958-3960, raw red) 203-217 down to y 4693,
    142-157 at y 4695, 65-67 at y 4698, 131-168 at y 4702, 203 at y 4704; in the open (x 3970) 97, 90, 79, 62, 52, 41
    (y 4698), 39, 49, 66, 84, 95, 109. The strip's plain edge under the rail (x 3986) is 131, 88, 48, 43, 74, 115 on the
    same rows: 7 px. So the line under the centre is as wide as one edge and, in the open, about as deep.
  - **Chip 2's stripped shot, a dark bar of 9-12 px**: down x 3960 (raw green) 147 (y 4687), 124, 103, 71, 42, 24, 18,
    17, 17, 22, 23, 21, 21, 26 (y 4700), 33, 60, 94, 129, 146; down x 3970, in the dim part, 67 (y 4688), 63, 59, 51,
    47, 41, 33, 34, 30, 27, 26, 25 (y 4700), 29, 41, 52, 62. One edge in that shot (the strip's, at x 3946) is 6.7 px
    at half depth, so the bar is 2.5 to 5 px wider than one line, and as dark as the strip's edge beside the box. The
    shot's centre ends at y ~4690 under the ghost, where the same die's metal shot has the floor bright to y 4695.
  - **The same shot shows the 4 px half-depth bar at the cell's other copies**: `tl1`'s master under thin metal W
    (`r13_mat.py acid r 2672 2716 2 4498 4544 2`: 91-93 between 194 and 201, with 22-37 beside the box), and latches A
    and B in the open (74-78, run 13). So the wide bar is at this copy only, in this shot only.
  - Read as: the box is open south to the node, as `tua`'s. Chip 1 shows it in three shots; chip 2's metal shot shows
    one line of an edge's width between the floor and the window's uncovered part; the window's part in the strip
    and its box-wide dip are in all four. **Not explained: the extra 2.5-5 px of dark in chip 2's stripped shot.** It
    is less than two edges with field between would need (15 px: run 13), and it is the width of the one dark band of
    run 14 that holds 5 px of field between a poly's end and a diffusion's edge (11 px). So from that one shot a
    strip of field of under about 5 px between the centre and the strip cannot be excluded (Ambiguity 7); the other
    three shots have no room for one.
- Drawn: `P 3959,4660:3975,4695`, `D 3959,4680:3975,4712`, `B 3954,4673:3979,4709`, in place of `?P 3953,4669:3973,4690`,
  `?D 3951,4678:3973,4704`, `?B 3949,4673:3977,4694`.

Not seen at either box, as at every tie box of these columns: poly through the entry band (10 px of dark). The thin
metal's two stretches over these boxes stay uncertain (`?M 3955,4668 y4691`, `?M 3955,4778 y4810`: Ambiguity 11,
AMB-032).

**After it** (`tools/unsure.py --equations 'tl3_e(4537|4720|4852|4675)$'`): `tl3_e4720` = NOT(`rst_ck` AND `tl3_e4635`
OR `tl3_e4852`) and `tl3_e4852` = NOT(`rcs_x1` OR `rst_ck` AND `tl3_e4537` OR `tl3_e4720`) FIRM (each had no equation
without the uncertain items); `tl3_e4537` FIRM as before. 1,464 equations, 1,019 firm (1,017), 1,237 uncertain items
(1,243). `tools/t.sh tl3 sameconn.py d5971f5c` and `.venv/bin/python tools/sameconn.py d5971f5c`: connections
identical. Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

### The three rail inverters' ties, read at their own places (run 16; firm)

Pieces `te1` (E1's tie), `ts` (the south inverter's) and `ti` (that of the inverter at y 3655-3745). Read from
numbers, as runs 13-15: `tools/px.py`, and the scratch scripts `cache/scratch/tl3/r13_mat.py LAYER r|rg X0 X1 2 Y0 Y1
2` (3x3 means), `r13_ring.py CX CY 24 40 N S` (the red channel along the row and the column through a box's centre in
chip 2's metal shot, chip 1's metal shot and chip 2's stripped shot) and `r15_raw.py` (raw pixels). Colours are
R/G/B; three or four in a row are chip-2 metal, chip-1 metal, chip-2 stripped, clean. Views: `r16_e1q.png` (4x, four
shots, E1), overlays `r16_ov_te1.png` (7x, chip 2's two shots), `r16_ov_ts.png`, `r16_ov_ti.png` (7x, chip-2 metal and
clean shot).

**All three are one build, and it is the build of latch A's lower tie** (`tl1_ub`'s; "`tub`", firm since run 13,
centre (3725,3502)): the box lies west of a vertical diffusion (there the node's strip, here a **tail** that the
load's strip sends past the plate's end), the plate's poly comes onto the centre through one band, east of the
centre lie one line, a shoulder and the diffusion, the far side is a band of 10-12 px with field beyond, and the
tab has an orange corner at the far west corner. E1's and the south inverter's are `tub` moved by (201,-454) and
(201,1758); the third is the same turned upside down (the box above its plate, the tail running north).

The red channel along the row through each centre, from 2 px west of the centre eastwards in 2 px steps
(`r13_ring.py 3725 3502`, `3927 3048`, `3927 5260`, `3926 3662`):

| Box | chip-2 metal | chip-1 metal | chip-2 stripped |
|---|---|---|---|
| `tub`, latch A (firm) | 165 161 156 153 129 82 53 54 55 53 76 125 157 170 | 146 157 164 152 112 65 39 33 38 67 110 140 157 | 161 157 150 130 94 62 50 70 100 97 92 122 152 162 |
| `te1` | 162 161 157 142 101 61 55 72 71 68 106 151 169 170 | 153 160 155 124 75 46 43 41 46 79 124 153 162 | 157 153 141 113 80 64 77 115 132 113 118 150 164 |
| `ts` | 172 165 156 139 102 59 43 49 58 75 126 171 185 | 152 157 151 121 71 44 54 68 67 78 137 195 | 164 155 138 111 77 59 51 67 114 123 100 130 177 |
| `ti` | 165 163 160 153 125 80 50 51 55 65 103 168 198 | 149 153 156 144 104 61 47 55 59 63 99 162 | 164 162 152 129 93 67 66 83 121 140 118 121 165 |

The centres are tie-box centres (run 13's table: 163-169/129-137/73-75, 143-148/124-128/63-69, 155-162/144-147/75-89,
clean 69-109): `te1` (3927,3048) 162/137/80, 153/131/67, 157/146/87, 81/75/58; `ts` (3927,5260) 172/130/75,
152/127/58, 164/141/91, 73/54/41; `ti` (3926,3662) 165/132/72, 149/119/65, 164/147/90, 98/72/54.

**`te1`: E1's tie**, in the open (no thin metal this far north; the clean shot is dark and inverted over the whole
group, trap 28, and is not used: it shows a bright cell where the other three shots have the box's outline).
`r13_mat.py metal|metal1|acid|acid1b r 3904 3972 2 3018 3066 2`, `r13_mat.py acid|acid1|metal|metal1 rg ...`.

- The plate's bottom edge is at y ~3030; **the poly comes down through one band** y 3032-3042 onto the centre (down
  x 3927 in chip 2's metal shot 138, 88, 60, 55, 49, 50, 80, 122; `tub`'s 130, 98, 63, 52, 45, 39, 57, 105). The
  centre is x 3920-3934, y 3044-3052.
- **East, between the centre and the tail, lies one dark band, x 3936-3946**: 12 px at half depth in both metal
  shots, where a single edge (the tail's east edge on the same rows) is 8 px; `tub`'s band is 10-11 px. Chip 2's
  stripped shot resolves it as it does `tub`'s: a line x 3936-3939 (62-65), a shoulder x 3940-3945 (120-129;
  (3943,3047) 132/84/82), a dip at x 3946 (104-111), the tail from x 3948 ((3953,3048) 170/133/83, 166/129/82,
  160/146/92). On the plate's rows above (y 3020-3030) the same columns are one wall of 75-88 with no shoulder (the
  plate's edge and the tail's edge). No bright cell of field, and no room for field and a second edge. This is the
  "7 px dark wall" that run 8 left as "the link is not seen": what it shows is what the firm tie shows.
- West: an outline x 3912-3916, then field ((3906,3046) 152/143/71, 135/127/67, 136/154/90).
- South: a band y 3054-3064 (down x 3927: 124, 87, 85, 102, 92, 86, 117, 148; `tub`'s 133, 98, 70, 74, 77, 70, 92,
  134), then field from y 3066 ((3927,3070) 162/143/82; stripped 149/155/96). The tail's closed end is at y ~3054.
- The tab's south-west corner is orange: (3914,3058) 126/86/71, 136/95/64, 137/109/96 (chip 1 red minus green 54-67
  at x 3912-3916, y 3052-3056). It joins nothing (field west and south).
- Drawn: `P 3918,3024:3934,3054`, `P 3911,3050:3923,3063`, `D 3919,3042:3952,3054`, `B 3909,3032:3938,3067`, in place
  of `P 3916,3026:3938,3052`, `?D 3918,3038:3952,3054`, `?B 3912,3032:3944,3058`.

**`ts`: the south inverter's tie.** Here the tail lies under the thin metal x 3948-3962 and the box in the open west
of it, so the clean shot shows the box's east part inside the metal's margin (good from x ~3930 east) and decides
the join. `r13_mat.py metal|metal1|acid|acid1b r 3904 3972 2 5230 5284 2`; `r15_raw.py acid1b g|r 3926 3966 2 5236
5280 2`.

- The plate's bottom edge y ~5240; one band y 5242-5254; the centre x 3920-3934, y 5256-5264.
- **East**: a line x 3936-3940 (chip-2 metal 43-59, chip-1 metal 44-54, stripped 51-65; in the clean shot a saddle,
  raw green 68-106 between 119-132 and 128-168), a floor x 3940-3945 (clean shot tan, (3942,5260) 194/161/121;
  stripped 114-130), a shallow dip x 3946-3948 (clean raw green 130-140, 0.78 of the tail; stripped 100-109: the
  window's edge) and the tail x 3950-3960 ((3955,5260) clean 199/174/130, tan).
- **The tail's west edge line is absent on the box's rows.** In the clean shot the column x 3944 reads (raw green)
  63, 66, 65, 64, 60, 54, 48, 41 on the rows y 5236-5250 (the tail's edge, beside the plate and the band) and 98,
  131, 150, 157, 162, 157 on y 5254-5264; x 3946 reads 65-77 against 118-137. This is what run 15 read at latch
  C's lower tie from the other side (a line, a floor, a shallow dip, the node's column).
- West field ((3906,5258) 148/148/71, 128/127/65, 141/159/92). South a band y 5266-5276, then field from y 5280
  ((3927,5284) 163/146/77, 148/118/67, 154/158/92). The tail ends at y ~5268; under the thin metal south of it the
  clean shot is pink, field ((3955,5280) 181/124/120).
- The tab's south-west corner is orange: (3915,5272) 127/88/73, 112/84/59, 149/113/88.
- Drawn: `P 3918,5234:3934,5266`, `P 3911,5262:3923,5275`, `D 3919,5254:3950,5266`, `B 3909,5244:3938,5279`, in place
  of `P 3915,5236:3938,5270`, `?D 3916,5248:3950,5272`, `?B 3912,5244:3944,5276`.

**`ti`: the tie of the inverter at y 3655-3745.** The same build turned upside down: the box is above the plate
(whose top edge is at y ~3680) and the tail runs north from the strip under the thin metal. Run 7 had the box under
the thin metal (`?B 3936,3656:3966,3686`); it lies west of it, in the open, as the other two. `r13_mat.py
metal|metal1|acid r 3900 3972 2 3640 3700 2`; `r15_raw.py acid1b g 3920 3970 2 3640 3700 2`; `px.py col 3955 3636
3704 4 acid1b,acid --r 1`.

- **The tail** under the thin metal: down x 3955 the clean shot is tan (207/153-174/141) from y 3660 to the strip
  (y 3700), with its end line at y 3650-3654 (90/55/57; the same line crosses the thin metal in both metal shots,
  44-85) and pink field north of it (188/125-133/120 at y 3640-3644). Drawn `D 3946,3656:3964,3702` (it was `?D`
  from y 3662).
- One band y 3668-3680 between the plate and the centre; the centre x 3920-3932, y 3658-3666.
- **East**: a line x 3936-3938 (50, 47, 66-67; clean shot raw green 88-111 between 111-135 and 140-172), a floor
  x 3940-3944 (clean shot tan, (3942,3662) 185/160/120; stripped 121-140), a shallow dip x 3946-3948 (clean 115-141,
  stripped 113-121), the tail from x 3950. **The tail's west edge line** (clean raw green 46-71 at x 3942-3944 on
  the rows y 3672-3690, beside the band and the plate) **is absent on the rows y 3658-3668** (136-169).
- North a band y 3648-3656, then field ((3926,3642) 155/142/71, 137/120/70). West field ((3906,3662) 156/141/81,
  142/126/71, 139/152/91).
- The tab's north-west corner is orange: (3914,3652) 95/56/43, 93/46/35, 118/79/68.
- Drawn: `D 3946,3656:3964,3702`, `P 3918,3656:3934,3686`, `P 3911,3647:3923,3660`, `D 3919,3656:3950,3668`,
  `B 3909,3645:3938,3678`, in place of `?D 3946,3662:3964,3702`, `?P 3912,3660:3950,3682`, `?B 3936,3656:3966,3686`.

Not seen at any of the three, as at every tie box of these columns: poly through the entry band (10-12 px of dark
between the plate's edge and the centre). The thin metal x 3948-3962 has no uncertain stretch at `ts` or `ti` (it
lies over the tails, which are plain diffusion, and is bright there but for the tails' end lines).

**After it** (`tools/unsure.py --equations 'tl3_(e4635|e3712|w3373)$'`): `tl3_w3373` = NOT `ck_out`, `tl3_e4635` = NOT
`tl3_w5025` and `tl3_e3712` = NOT `tc2_o5175` FIRM (each depended on its tie's items). 1,464 equations, 1,022 firm
(1,019), 1,230 uncertain items (1,237). `tools/t.sh tl3 sameconn.py fa5da00a` and `.venv/bin/python tools/sameconn.py
fa5da00a`: connections identical. Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

### The last three ties, read at their own places (run 17; firm)

Pieces `tn2` (the tie of the NOR at y 3450-3660), `tmn` (that of `rcs_mn3852`'s load) and `tn1` (that of the NOR at
y 4345-4514). Read from numbers, as runs 13-16: `tools/px.py` and the scratch scripts `cache/scratch/tl3/r13_mat.py`
(3x3 means), `r13_ring.py` (the red channel along the row and the column through a centre in chip 2's metal shot,
chip 1's metal shot and chip 2's stripped shot), `r15_raw.py` (raw pixels) and this run's `r17_mirror.py X0 X1 Y0 Y1
C` (the correlation of a patch with the patch mirrored about y = C/2, per shot). Colours are R/G/B; four in a row are
chip-2 metal, chip-1 metal, chip-2 stripped, clean. Views: `r17_n2q.png`, `r17_mnq.png`, `r17_n1q.png` (5.5x, four
shots); overlays `r17_ov_tn2.png` (6.5x, chip 2's two shots), `r17_ov_tn1.png` (6.5x, chip-2 metal and clean shot),
`r17_ov_tmn.png` (7.5x, chip-1 metal and clean shot). A 10x view (`r17_n1z.png`) is a blur and was not used.

Run 16's Not done expected "another build: the box under the thin metal, the tail in the gap east of it" at all
three. That came from the low-zoom drawings of runs 7 and 8 and holds for none of them.

**`tn2`: the tie of the NOR at y 3450-3660. It is in the open**: the thin metal x 3948-3962 begins at the pad
(3930,3614), south of it, so both chips' metal shots show the whole tie. **It is the build of `ti`** (the tie of
the inverter at y 3655-3745, firm since run 16), moved by (17,-168): the box north of the plate's top bar, west of
the tail. `r13_mat.py metal r|metal b|acid rg|acid r|metal1 r|metal1 rg 3904 3998 3 3472 3540 3`; `r13_ring.py 3943
3494 30 46 22 36` against `r13_ring.py 3926 3662 30 46 22 36`; `px.py pt 3943,3494 3920,3496 3975,3496 3906,3472
3961,3519 3935,3521 --r 1 all`.

| From the centre, 2 px steps | chip-2 metal | chip-1 metal | chip-2 stripped |
|---|---|---|---|
| `tn2`, east along y 3494 | 164 160 155 133 90 54 54 64 61 70 111 150 171 | 163 166 158 127 76 43 37 37 54 95 135 153 | 148 144 137 118 86 61 67 98 109 100 115 149 164 |
| `ti` (firm), east along y 3662 | 165 163 160 153 125 80 50 51 55 65 103 168 198 | 149 153 156 144 104 61 47 55 59 63 99 162 | 164 162 152 129 93 67 66 83 121 140 118 121 165 |
| `tn2`, south down x 3943 | 164 163 158 141 104 63 49 72 83 61 73 126 157 | 163 157 127 89 60 51 51 49 45 54 82 112 141 | 148 151 153 146 126 93 74 91 104 79 80 128 156 |
| `ti` (firm), south down x 3926 | 165 159 130 82 51 58 84 87 62 68 115 154 | 149 124 83 54 52 57 56 58 84 124 141 | 164 159 142 113 81 74 96 108 83 79 121 153 |

- The centre: x 3937-3949, y 3488-3500, (3943,3494) 164/141/70, 163/121/62, 148/151/80, 92/78/56 (`ti`'s 165/132/72,
  149/119/65, 164/147/90, 98/72/54). Chip 2's stripped shot is greener here than at `ti` (red minus green -3 against
  17); the field cell beside it reads 128/133/75 and the tail 161/145/94 in that shot.
- **The bar's poly comes onto the centre through one band** y 3503-3515 (the plate's top bar is y 3516-3527). Chip 2
  shows it in three parts (a line, a lighter stripe, a line), chip 1 as 12 px of flat dark: `ti`'s band value for
  value (the table), and what run 16's review saw at every tie whose box lies north of its plate.
- **East, one dark band x 3951-3962** (11-12 px at half depth in both metal shots; a single edge is 8), which chip
  2's stripped shot resolves into a line x 3953-3955, a shoulder x 3957-3959 and a dip x 3961, then the tail from
  x 3964: `ti`'s and `tub`'s east side. No bright cell of field and no room for field and a second edge.
- **The tail's west edge line is absent on the box's rows, seen directly in chip 2's metal shot**: on the rows
  y 3511-3526 the columns x 3967-3970 read 66-73 (the tail's edge, beside a cell of field) and on the rows
  y 3487-3502 they read 155-171; there the bright begins at x 3963.
- **A cell of field** x 3957-3965, y 3512-3527 lies between the bar's east end (x ~3953) and the tail: (3961,3519)
  147/142/77, 157/138/80, 128/133/75 (red minus green -5 in chip 2's stripped shot; the tail 16).
- **The plate has a west arm**: a stripe x 3915-3924 from the bar north to y ~3486, bright between two edge lines
  (x 3908-3914, x 3925-3935), one piece with the bar (no line across it at y 3514-3517). (3920,3496) 164/126/57,
  156/106/51, 152/140/62: its blue is poly's in three shots (the bar (3935,3521) 170/108/61, 189/88/50, 176/123/78;
  plain ground 70-78, 62-75, 80-95), its red minus green less than the bar's (it is 10 px wide between two lines).
  Field west and north of it. It joins nothing; `ti` has only an orange corner there.
- North: one outline y 3478-3484, field beyond ((3906,3472) 153/127/76, 144/111/73, 149/144/95).
- The tail: x 3970-3984 beside the field cell, from x 3964 on the box's rows, top y ~3484, no edge where it meets
  the strip (y 3529-3533 at x 3973-3979: 155-169); (3975,3496) 167/132/78, 152/114/75, 161/145/94.
- The clean shot is inverted over the whole group in the open (trap 28) and was not used.
- Drawn: `D 3970,3486:3984,3540`, `P 3935,3486:3951,3522`, `D 3936,3486:3972,3501`, `B 3926,3475:3955,3512`,
  `P 3915,3486:3925,3520` (the arm), in place of `D 3966,3486:3984,3540`, `?P 3944,3506:3970,3526`,
  `?B 3942,3500:3976,3532`.

**`tn1`: the tie of the NOR at y 4345-4514. It is `tn2` mirrored top to bottom** (y' = 7968 - y, x unchanged), with
the thin metal x 3948-3962 over the box's east part. `r17_mirror.py 3904 3944 3474 3534 7968` (the part west of the
thin metal): chip-2 metal 0.83 at C 7969, dx 0; chip-1 metal 0.85 at C 7968, dx -1; chip-2 stripped 0.74 at C 7968.
The tail's part (`3964 3992`): 0.88, 0.89, 0.78. The whole (`3904 3992`): 0.81, 0.83, 0.67. `r13_mat.py metal r|metal1
r|metal1 rg|acid r|acid rg|acid1b g|acid1b rg 3908 3995 3 4434 4500 3`; `r15_raw.py acid1b g|acid1b r|acid1 g|acid
r|acid g 3930 3978 2 4456 4492 2`; `px.py pt 3940,4473 3948,4471 3957,4482 3957,4470 3920,4460 3930,4468 3975,4460
3959,4448 3944,4448 --r 1 all`.

- **The plate goes on below the strip as a bar** y 4442-4455, x 3914-3953 (the strip's lower edge line y 4437-4440
  crosses the poly; chip-2 metal 157-179 at x 3917-3935; its east end line at x 3953-3956 under the thin metal),
  with **a west arm** x 3914-3925 down to y ~4480 ((3920,4460) 166/117/53, 181/101/58, 171/135/73) and **a cell of
  field** x 3957-3965, y 4442-4457 between its end and the tail ((3959,4448) clean shot 186/136/107, pink: field
  under metal). Runs 7 to 16 had the arm and the ground east of it drawn as one tab (`P 3916,4440:3938,4482`).
- One band y 4456-4466 between the bar and the centre (chip-2 metal 27-55 at x 3938-3941).
- The centre: x 3937-3949, y 4467-4477. In the clean shot cream ((3940,4473) 175/167/118), pinker at its top; in
  both metal shots only its west 6 px are in the open, between the box's west outline and the thin metal's edge
  line (x 3943-3946), and read dim ((3940,4473) 122/103/58, 113/106/63). Chip 2's stripped shot has a brown cast
  there (67/61/37) and was not used for it.
- **East, under the thin metal, the clean shot decides, and reads as it does at `ts` and `ti`** (raw green, 2 px
  steps): along y 4474 from x 3942: 178 179 177 159 120 **97** 119 151 157 143 **133** 157 179 183 168; `ts` (firm)
  along y 5260 from x 3932: 125 132 101 **98** 140 166 157 **130** 136 164 178 177; `ti` (firm) along y 3664 from
  x 3932: 135 135 **111** 122 157 169 153 **136** 147 169 174. One line x 3950-3954 (6 px at half depth, 0.53 of the
  centre), a tan floor x 3955-3960 ((3957,4470) 184/145/117), a shallow dip x 3961-3963 (0.73-0.85), the tail's
  part x 3964-3972 (red 189-201, green 172-183). Chip 1's other stripped shot the same (`acid1`, y 4470 from
  x 3946: 153 162 130 91 101 140 158 144 123 124 129: line 0.56, floor, dip 0.78).
- **The tail's west edge line is absent on the box's rows**: clean shot green 33-66 at x 3968-3971 on the rows
  y 4443-4458 (beside the field cell), 117-183 on the rows y 4464-4485.
- Not evidence either way there: both metal shots (the thin metal's own east edge line lies at x 3961-3967) and
  chip 2's stripped shot (the dark line along that metal's east edge, x 3962-3968 here, at x 3966-3970 over the
  field south of the box).
- The tail: x 3970-3984 beside the field cell, from x 3964 on the box's rows; its bottom end at y ~4486 (chip-2
  metal 117-134 at y 4485, 55-61 at y 4488, field 142-165 below).
- **South, one band** y 4479-4489 in both metal shots where the box is in the open (x 3932-3950: 23-54), field from
  y 4494. Under the thin metal's margin the clean shot shows that band in three parts: a dip y 4478-4480, a
  greenish stripe y 4482-4486 right across x 3938-3971 (green 113-181, red minus green -14 to -31) and the outline
  y 4487-4491; chip 2's stripped shot has the stripe too (x 3944-3960). It is the greenish band of Ambiguity 11
  (review 12 found it under this metal at the south edge of five diffusion features: a feature of the ground, not
  a contact hole). Over it chip 2's metal shot has a whitish bright cell (3955-3960, 4479-4486), (3957,4482)
  162/160/101, chip 1 half-bright (77-98): trap 26's bright centre over a box; the metal is not widened and the
  clean shot has no round hole. The thin metal's stretch stays `?M 3955,4450 y4497`.
- Drawn: `P 3913,4440:3953,4455` (the bar), `P 3914,4451:3925,4481` (the arm), `P 3935,4451:3951,4479`,
  `D 3970,4430:3984,4486`, `D 3936,4466:3972,4486` (to y 4479 until review round 19), `B 3926,4456:3955,4491`, in place of `P 3916,4440:3938,4482`,
  `D 3966,4430:3984,4486`, `?P 3930,4460:3968,4484`, `?B 3950,4456:3972,4488`.

**`tmn`: the tie of `rcs_mn3852`'s load.** Under the thin metal (chip 2 x 3947-3962). The box sits **on the north
end of the tail** (the diffusion under the thin metal, x 3954-3971, which run 8's review found running south from
the strip to the third pull-down). `r13_mat.py metal r|metal1 r|acid r|acid rg|acid1b g|acid1b rg 3926 3992 3 3768
3846 3`; `r15_raw.py acid r 3954 3964 2 3782 3830 2`, `acid1b g 3956 3970 2 3782 3830 2`, `acid1 g 3952 3970 2 3782
3830 2`; rows `r15_raw.py LAYER r|g 3930 3972 2 3788 3812 4` for all four shots and `acid1`.

- **Down its centre the clean shot reads as latch C's upper tie does** (`cu`, firm since run 15; raw green, 2 px
  steps): down x 3962 from y 3786: 40 53 98 140 160 170 175 168 137 **104** 116 151 169 178 168 143 **134** 153 163
  167 170; `cu` down x 3964 from y 4678: 57 83 114 138 157 165 171 164 139 **113** 118 147 169 174 167 152 **153**
  167 172 179. The centre (x 3956-3968, y 3791-3802; (3962,3796) 196/170), **one line** y 3803-3806 (0.59 of the
  centre; `cu`'s 0.66), **a lower cell** y 3807-3815 as bright as the centre (the window's uncovered part: tan,
  red minus green 28-31, as the tail's 33-39), a shallow dip y 3816-3819 (0.77), the tail from y 3820.
- The other two stripped shots agree: chip 1's (`acid1`, green down x 3960: 55 96 142 163 170 162 148 114 86 101
  145 172 172 151 128 122 137 156 168: line 0.5, dip 0.71) and chip 2's (red down x 3958: 59 62 113 159 182 191 190
  185 160 116 107 144 180 198 190 152 102 101 118: line 0.56 over 5 px, lower cell 198, dip 0.52). At `cu` chip 2's
  stripped shot had a dark bar of 9-12 px that was not explained; here it has one line. South of y 3822 that shot
  is dark along the thin metal's east edge (x 3959-3966, 24-58) and shows the tail at x 3952-3957 only; chip 1's
  two stripped shots have the tail under the cells, x 3956-3968.
- **The poly comes from the west, not from a bar north of the box.** The plate's east edge is at x ~3936 on the rows
  y 3806-3830, and between it and the tail the clean shot is khaki field there (row y 3808, red/green at x 3938-
  3948: 116/121, 131/129, 137/131, 118/110, 111/103, 99/96). On the rows y 3788-3800 the same stretch is reddish
  (row y 3796: 104/69, 154/119, 179/133, 144/92, 132/89, 165/146, 146/137; red minus green 35-56 at x 3940-3946 on
  all four rows): **a tab of the plate's top right corner**, x 3938-3951, y 3786-3802. It meets the centre through
  **one line** x 3952-3954: clean green 83-85 (0.5 of the centre), where the tail's own west edge at the same x on
  the rows y 3808-3812 reads 27-40 (0.2). Both metal shots along y 3796 (raw red from x 3930): chip 2 157 164 167
  154 151 128 91 75 120 136 109 69 71 119 168 179 152; chip 1 136 139 143 150 153 145 124 100 116 149 140 99 55 90
  147 156 120: the plate, a shallow dip at x 3944 (the thin metal's west edge line, there on every row), the tab
  x 3946-3951 (in chip 1 as bright as the plate), one line, the centre; on the rows y 3808-3812 both are dark from
  x 3938 to x 3955 (31-57).
- North: one outline y 3783-3789, then field (pink under the metal at y 3768-3777). East: the box's and the tail's
  east edge (x 3970-3976) lies in the gap beside the thin metal's own edge line (together 14 px of dark in both
  metal shots), then a narrow stripe of field (x 3979-3981, green in the clean shot) and the rail's edge.
- The centre under the thin metal is bright and whitish in both metal shots ((3960,3798) chip 2 red 179-196, green
  183; chip 1 147-156/156-158): trap 26's bright centre. The clean shot is tan there with no green hole and the
  metal is not widened: no contact. The stretch stays `?M 3955,3775 y3826`.
- Drawn: `P 3934,3787:3968,3802` (the tab), `D 3954,3790:3970,3842` (the tail into the box; it was drawn from
  y 3816), `B 3950,3784:3974,3818`, in place of `?D 3948,3794:3966,3820`, `?P 3930,3786:3962,3802`,
  `?B 3944,3784:3972,3814`.

Not seen at any of the three, as at every tie box of these columns: poly through the entry band itself. At `tmn`
the entry is one line of 5 px with the tab bright on one side of it and the centre on the other.

**After it** (`tools/unsure.py --equations 'tl3_e3550$|rcs_mn3852$|rcs_mv$|rcs_e4$|rcs_in1$'`): `tl3_e3550` =
NOR(`rcs_mu`, `tc2_o5175`) and `rcs_mn3852` = NOR(`rcs_in1`, `rcs_mu`, `tl3_e3712`) FIRM (each depended on its
tie's items); `rcs_mv` = NOR(`tl3_e4852`, `tl3_w4546`) still depends on the link `?D 4070,4408:4102,4428` alone;
`rcs_e4` on the thin metal's stretches. 1,464 equations, 1,024 firm (1,022), 1,223 uncertain items (1,230).
`tools/t.sh tl3 sameconn.py 5e474200` and `.venv/bin/python tools/sameconn.py 5e474200`: connections identical. Full
extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

### The link to `rcs_mv`'s output box, and the ties of e3 and e5, read at their own places (run 18; firm)

Pieces `lk` (the link from the rail NOR's column to its output box), `te3` and `te5` (the load-plate ties of the two
`tl3_enor` copies). Read from numbers, as runs 13-17: `cache/scratch/tl3/r13_mat.py` (3x3 means) and `r15_raw.py`
(raw pixels). Views: `r18_lkq.png` (6x, four shots: blurred, the numbers decide); overlay `r18_ov_lk.png` (6x, chip
2's two shots).

**`lk`: the link.** The unit's column lies under the rail and east of it (x 4005-4076); the output box is east of
the column (centre x 4089-4100, y 4413-4426), with the poly row to `rcs_mv`'s track leaving it east. No thin metal
lies over it (chip 2's metal shot is flat, 156-168, along y 4395 from x 4088 to x 4124). Run 7 drew the join `?D`:
"the column's east edge line and the box's west frame merge into 15 px of dark". They do not.

- **The column's field edge line, where field is certain** (above the box, y 4394-4400, and below it, y 4432-4440),
  is ONE line with its minimum at x 4079-4081, about 9 px wide at half depth: raw red 40-53 above and 28-37 below
  in chip 2's metal shot, 29-35 in chip 1's, 57-60 in chip 2's stripped shot, 32-34 in chip 1's other stripped
  shot, 18-28 in the clean shot (`r15_raw.py metal r|metal1 r|acid r 4066 4096 1 4392 4402 2`, `r15_raw.py metal r
  4066 4096 1 4432 4440 2`, `r15_raw.py acid1b r|acid1 r 4058 4108 1 4392 4440 3`).
- **On the box's rows (y 4414-4426) that line is absent.** There are two thin lines with a cell between, in five
  shots (`r15_raw.py metal r|metal1 r|acid r 4066 4096 1 4408 4430 2`, and the two commands above):

| Shot (raw red) | column | line 1 | cell | line 2 | centre |
|---|---|---|---|---|---|
| chip-2 metal | 165-175 | 68-83 (x 4078-4079) | 83-95 (x 4081-4082) | 71-78 (x 4085) | 160-177 |
| chip-1 metal | 135-142 | 54-59 (x 4077) | 73-78 (x 4080-4081) | 42-53 (x 4084) | 131-162 |
| chip-2 stripped | 155-170 | 81-88 (x 4077) | 125-131 (x 4080) | 55-73 (x 4085) | 160-171 |
| chip 1's other stripped shot | 157-174 | 39-45 (x 4076) | 63-108 (x 4079-4081) | 13-35 (x 4085-4087) | 150-190 |
| clean | 143-165 | 40-50 (x 4072-4073) | 127-158 (x 4079-4083) | 83-109 (x 4087-4090) | 99-129 |

  Row y 4420 from x 4070, 1 px: chip-2 metal 169 166 158 151 137 118 101 87 80 78 86 93 93 87 80 78 84 99 122 143
  157 165 171; chip-1 metal 140 136 124 110 95 78 62 55 58 63 70 73 68 59 51 56 72 96 120 138 151 159 162; chip-2
  stripped 161 159 155 148 135 112 90 81 92 111 125 123 110 91 73 67 70 81 98 114 131 145 156. The 12 px between
  the column and the centre (x 4075-4087) are not one dark band: 68-95 in chip 2's metal shot, where the field edge
  line alone reaches 40-53 above the box and 28-37 below it, and the box's closed north side 25-41. Each of the two
  lines is 4-5 px. The cell is about 4 px wide and as tall as the centre (y 4412-4427: at x 4081 chip 2's metal
  shot reads 63 at y 4412, 75-95 at y 4414-4424, 82 at y 4426, 62 at y 4428).
- **It is the open west side of an output box of this column.** Two firm links of the same kind are the controls:
  the south inverter's node strip into its box (`D 4050,5203:4084,5222`, box (4079-4113, 5187-5218)) and that of the
  inverter at y 3655-3745 (`D 4050,3704:4100,3718`, box (4079-4118, 3700-3738)). On the strip's rows each reads
  line, cell, line, centre, 3 px further east than here (`r13_mat.py metal r|acid1 r 4044 4116 2 5184 5228 3`, `...
  4044 4124 2 3696 3742 3`, `r13_mat.py acid1b r|acid r|metal1 r 4056 4108 2 5196 5220 3`, `... 3705 3729 3`; 3x3
  means):

| Control | shot | line 1 (x 4080-4082) | cell (x 4084-4086) | line 2 (x 4088-4094) |
|---|---|---|---|---|
| south inverter | chip-2 metal | 73-95 | 83-100 | 54-72 |
| inverter y 3655-3745 | chip-2 metal | 76-78 | 81-82 | 57-67 |
| south inverter | chip-2 stripped | 85-95 | 108-120 | 50-74 |
| inverter y 3655-3745 | chip-2 stripped | 85-90 | 110-120 | 37-60 |
| south inverter | chip-1 metal | 76-86 | 102-121 | 34-81 |
| inverter y 3655-3745 | chip-1 metal | 77-82 | 94-97 | 58-61 |
| south inverter | chip 1's other stripped shot | 43-52 | 54-100 | 19-47 |
| inverter y 3655-3745 | chip 1's other stripped shot | 64-69 | 88-104 | 42-56 |
| south inverter | clean | 38-50 (x 4076-4078) | 98-188 (x 4082-4094) | 111-135, shallow |
| inverter y 3655-3745 | clean | 44-67 (x 4076-4078) | 98-186 (x 4082-4088) | 118-129, shallow |

  Off the strip's rows the same box's west side is closed: one band of 28-46 from x 4074 to x 4096 in chip 2's
  metal shot (the inverter's box, y 3729), 12-23 in chip 1's other stripped shot. This link agrees with the controls
  value for value in chip 2's two shots and in the clean shot (there the first line is deep, 40-50, and lies 4 px
  further west than in the other shots, at the controls too: 38-67; it is not the field edge line, which the clean
  shot has at x 4081-4083 above the box). **In chip 1's metal shot this link is about 20 darker than the controls**
  at the first line and the cell (54-59 and 73-78 against 76-86 and 94-121), still lighter than the field edge line
  of the same shot (29-35).
- Drawn: `D 4070,4412:4102,4427` (the opening's rows), in place of `?D 4070,4408:4102,4428`. The box, the poly
  row and the contact are as they were.
- Not explained: what the two lines are (believed: the edge of the buried-contact window and the end of the poly;
  the cell the window's uncovered part). The reading does not rest on that, but on the controls.

**`te3`, `te5`: the ties of the two `tl3_enor` copies** (e3, y 4165-4335; e5, 825 px south). Drawn firm since
2026-11-18 as `tla`'s cell lines moved here (`findcell` 0.88 and 0.71, overlays), never read from numbers. **Both are
found as drawn: no geometry changed.** They are the tie of `rcs_mn3852`'s load (piece `tmn`, firm since run 17)
mirrored top to bottom, under the thin metal x 3948-3962: the tail runs south from the node's strip, the box sits
on its south end, and the plate's poly comes onto the centre from the west, by a tab of the plate's bottom right
corner. `r15_raw.py acid1b g 3930 3980 2 4262 4322 2` (e3), `... 5087 5147 2` (e5), `... 3778 3838 2` (`tmn`);
`r15_raw.py acid1b rg 3926 3972 2 4270 4314 2`, `... 5095 5139 2`, `... 3780 3824 2`; `r15_raw.py acid1 g 3952 3970
2 4266 4312 2`, `r15_raw.py acid r 3950 3968 2 4266 4312 2` and the same at `5091 5137`; `r15_raw.py metal r|metal1
r 3930 3972 2 4278 4302 4`, `... 5103 5127 4`.

| Down the centre, clean shot, raw green, x 3962, 2 px | tail | dip | lower cell | line | centre | outline |
|---|---|---|---|---|---|---|
| e3, from y 4270 south | 172 174 172 168 | 145 128 | 135 152 134 | 112 116 | 143 164 173 177 184 186 165 | 106 55 31 |
| e5, from y 5095 south | 171 172 173 170 | 147 125 | 138 151 134 | 109 123 | 155 169 172 174 174 175 155 | 97 46 33 |
| `tmn` (firm), from y 3826 north | 170 167 163 153 | 134 143 | 168 178 169 151 | 116 104 | 137 168 175 170 160 140 | 98 53 40 |

- e3: the dip y 4278-4281 (0.70 of the centre), the lower cell y 4282-4286 (0.83), one line y 4287-4291 (0.61), the
  centre x 3956-3968, y 4293-4303, the south outline y 4306-4310 (0.17). e5: y 5103-5106 (0.71), 5107-5111 (0.86),
  5112-5115 (0.62), 5117-5128, 5131-5135 (0.19). `tmn`: 0.77, 1.0, 0.59. The lower cell is shorter here (5-6 px
  against 8) and so less bright.
- Chip 1's other stripped shot (green, x 3960-3962): e3 tail 158-163, dip 115-131 (0.68), cell 119-129, line
  105-114 (0.62), centre 168-176, outline 27-33; e5 155-163, 110-114 (0.62), 130-137, 97-108 (0.56), 170-187, 13-24.
- **Chip 2's stripped shot is deeper at two places** (red, x 3958-3960): e3's line 67-82 (0.35-0.42 of the centre;
  `tmn`'s is 0.56), with its dip 93-102 (0.5, as `tmn`'s 0.52); e5's dip 65-67 at y 5103 (0.35), with its line 87-92
  (0.47). Its outlines there are 49-64 (0.27-0.3). That shot carries the line of the thin metal's east edge along
  this column (run 17); the join of tail and box rests on chip 1's two stripped shots, as at `tmn` and `tn1`.
- **The tab.** Clean shot, red minus green: on the centre's rows x 3938-3950 is reddish (e3 y 4288-4306, +15 to +58;
  e5 y 5113-5131, +25 to +80; `tmn` y 3786-3802, +20 to +61), on the rows of the cell and the dip x 3936-3942 is
  khaki field (-51 to +7; -49 to +14; `tmn` -22 to +14). The drawn tabs (y 4285-4307, y 5110-5132) are within 3 px
  of the rows seen. Between tab and centre one line x 3952-3954: e3 76-91 (0.45 of the centre), e5 55-98 (0.33-0.5),
  `tmn` 68-85; on the cell's rows the tail's west edge line at the same x reads 30-46, 34-42, 27-40 (0.2).
- The metal shots (under the thin metal; the centre's row, raw red from x 3930, 2 px). Chip 1: e3 y 4298 143 142 133
  130 138 131 101 72 105 163 160 125 81 82 150 181 150; e5 y 5119 134 124 117 126 144 152 135 90 100 158 156 114 74
  108 172 194 169; `tmn` y 3796 136 139 143 150 153 145 124 100 116 149 140 99 55 90 147 156 120: plate, the thin
  metal's west edge line, the tab, one line, the centre. Chip 2: e5 158 159 155 150 148 127 86 67 109 141 113 56 80
  153 191 185 146 (`tmn` 157 164 167 154 151 128 91 75 120 136 109 69 71 119 168 179 152); **e3's tab is dim in chip
  2's metal shot** (y 4298: 156 160 157 162 152 117 80 66 87 85 76 70 95 171 218 221; 76-105 on y 4294-4302 where
  e5 and `tmn` have 109-141), not in chip 1's. On the cell's rows both metal shots are dark right across
  x 3940-3972 (22-53): the thin metal's dark stretch over the box (AMB-032), which stays `?M`.

Extraction (run 18): `rcs_mv` = NOR(`tl3_e4852`, `tl3_w4546`) FIRM; `rcs_in1` = NOT `rcs_mv` and `tl3_e4243` =
NOR(`rcs_mv`, `rst_ck`) firm as before. 1,464 equations, 1,025 firm (1,024), 1,222 uncertain items (1,223).
`tools/t.sh tl3 sameconn.py e1f9c5da` and `.venv/bin/python tools/sameconn.py e1f9c5da`: connections identical. Full
extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

### The supply items (run 19): the feed north of the link, the west rail and the VCC rail end to end

Pieces `nl`, `wr`, `vc`. Geometry only: no transistor, no net, no connection changed. Read from numbers
(`cache/scratch/tl3/r13_mat.py`, 3x3 means; `r15_raw.py`, raw pixels) and with a scratch tool written for this run,
`cache/scratch/tl3/r19_col.py X Y0 Y1`: down the column x = X it prints the D, P, B and C intervals that every trace
file draws there, and the dark lines down the column in the clean shot and both metal shots (red below 0.62 of a 61 px
running median, mean of x-3..x+3). Views: `r19_sv1.png`, `r19_sv2.png` (1.9x, the west column with every trace),
`r19_patch_m.png`, `r19_patch_a.png` (6x, the patch in four shots), `r19_nl1.png` (1.8x, north of the link); overlays
`r19_ov_nl.png`, `r19_ov_a.png`, `r19_ov_b.png`, `r19_ov_c.png`.

**`nl`: the supply feed north of the link.** One metal x 3648-3762 from `tlb`'s tab (`M 3645,2455:3770,2500`, its port
`vss` at (3707,2500)) south to the link along y 2596-2648: in both metal shots its west edge line has its minimum at
x 3646 and its east edge line at x 3764-3766 on every row from y 2530 to y 2580, and the link's top edge east of it is
at y ~2590-2593 (`r15_raw.py metal r|metal1 r 3634 3670 2 2500 2600 20`, `... 3740 3780 2 2500 2600 10`). **No contact on
it**: the dark blobs differ between the chips (chip 2's at (3697-3706, 2541-2556) and (3700-3718, 2598-2607) are bright in
chip 1; chip 1's at (3667-3680, 2574-2586) is bright in chip 2) and the clean shot has no hole, only the grading of
field under a wide metal (`tools/t.sh tl3 textmap.py 3640 2520 3770 2656 3`). `eof`'s poly row of `sl_eq_r5_n`
(y 2495-2520) passes under it between its two pads (3600,2507) and (3795,2507). Drawn: `M 3648,2495:3762,2600`; and the
link is now `M 3645,2622 x4045 w=52` (it was drawn from x 3670 to x 4020 and left the two corner squares, 25 x 26 px each,
uncovered).

**`wr`: the west rail (x 3645-3695).**

- **The patch (3668-3684, 4098-4112) is field** (review round 16 had left it "not classed"). It is bounded north by the
  south edge line of the pair's upper node strip (y 4090-4092) and south by the top edge line of the VSS box
  (y 4112-4114, x 3662-3690), with the vertical poly's west edge (x ~3688) east of it. **It has no west edge**: the
  clean shot grades without a line from pink at x 3652-3660 (190-198 / 108-123) to grey-khaki at x 3672-3680 (151-165 /
  134-149); raw red along y 4102 from x 3654 every 2 px reads 196 199 196 192 189 184 182 176 172 163 155 155 158 165
  173 179 176 166; chip 1's other stripped shot has no boundary there either. **The control**: a gap that is certainly
  field under the same rail 170 px south (y 4267-4290, between the pair's lower node strip and the VSS box below it)
  has the same grading across the rail, 195-200 / 105-116 at x 3656 and 157-169 / 124-137 at x 3672-3680 (152-157 /
  143-150 on its last rows). So under the middle of this rail field reads grey-khaki and only toward the rail's edges
  pink; the patch is that. Nothing drawn. (`r13_mat.py acid1b r|g|rg 3640 3716 4 4084 4124 2`, `r13_mat.py acid1 r|g
  3644 3716 4 4086 4122 2`, `r15_raw.py acid1b r|g 3646 3700 2 4094 4116 2`; control `r13_mat.py acid1b r|g 3644 3700 4
  4260 4294 2`.)
- **Nothing is undrawn under the rail between y 2640 and y 5340**, on the three columns x 3656, 3670 and 3684
  (`r19_col.py 3670 2640 5340`; `r19_col.py 3656|3684 3640 4360`): every dark line of the clean shot is an edge of a
  drawn diffusion, and every ring in the metal shots lies on a drawn contact. The three bands that `tools/railprof.py
  3645 3690 4040 5340` calls "poly over field" under the rail (y 4185-4204, 4496-4512, 4580-4592, in line with gate rows
  that are drawn to x ~3638) are field: the clean shot there is the rail's grading, uniform down the rows, with no row
  in it (`r13_mat.py acid1b r|g 3620 3716 4 4488 4518 2`, `... 4574 4598 2`, `... 4184 4212 2`). The cuts are these three
  columns only; what lies under the rail's two edges (x 3645-3652, x 3690-3695) was not cut.
- Ends moved to their edge lines (clean-shot line, the same on all three columns; chip 2's metal shot within 3 px):

| Item | Was | Line seen | Now |
|---|---|---|---|
| the VSS box below latch A, `D 3641,3651:3698,...` | bottom 3719 | y 3709-3715 | 3712 |
| NOR 1's rail box (the cell's `D 3640,3827:3694,3872`) | bottom 3872 | y 3883-3888; tan to y 3878 | a piece added, `D 3640,3866:3694,3885` |
| NOR 3's rail box, `D 3640,4608:3694,...` | bottom 4653 | y 4665-4669 | 4666 |
| the pair's lower node strip, `D 3605,...:3716,...` | y 4228-4252 | y 4230-4233 and y 4257-4262, tan between | y 4232-4259 |
| the VSS box below the pair, `D 3640,...:3690,4348` | top 4306 | y 4296-4299 (chip 2's metal shot 4299-4303) | 4299 |

  NOR 2's top arm (y 3866-3878) lands on the part of NOR 1's box that the cell does not draw, and NOR 4's on NOR 3's;
  NOR 2's and NOR 4's own boxes end where the cell has them (lines y 4041-4045 and y 4824-4827). Left as drawn, under
  7 px: the cell's box tops (lines y 3820-3823 and 3993-3997 against 3827 and 4001) and its load strips.

**`vc`: the VCC rail (x 3824-3868).**

- **NOR 4's VCC box "runs on south of the cell's box with more contacts: not drawn"** (Not done since 2026-11-17) **is
  drawn since run 6**: it is latch C's lower VCC box, `D 3821,4739:3881,4822` with the long contact `C 3846,4772
  s=22x56`. One box from y 4699 to y 4826 (lines y 4696-4700 and y 4825-4828, none between). North of it is field from
  y 4654 to y 4696 (133-190 / 110-156, the rail's grading; `r13_mat.py acid1b r|g 3816 3888 6 4560 4720 4`), as drawn.
- **NOR 3's VCC box and latch C's upper VCC box are one box** (tan 190 / 170 unbroken from y 4560 to y 4644 down
  x 3846); they were drawn with 5 px between them. Latch C's now starts at y 4575.
- **The VCC box of the inverter at y 4345-4490 ends at y ~4437**; it was drawn to y 4470. A dark line y 4434-4442 runs
  right across x 3828-3876 in the clean shot (red 84-118), with tan above it (160-199 / 150-182) and field below
  (y 4444-4480: 140-190 / 112-146, the rail's grading); both metal shots have a line at y 4435-4440 (`r13_mat.py acid1b
  r|g 3812 3888 4 4416 4480 2`, the same with `metal r`, `metal1 r`). The lower edge of the strip of `rcs_mv`'s load
  (`D 3877,4402:4010,4436`), which enters this box from the east, is the same line. **Its contact is one long hole**:
  ring top y 4379-4388, bright centre y 4391-4421 (x 3838-3854), ring bottom y 4424-4428 in chip 2's metal shot (chip 1:
  4385-4391, 4394-4421, 4424-4427); a pit at (3848, 4394-4400) in the clean shot, pits at (3840-3844, 4391-4400) and
  (3848-3852, 4406-4421) in chip 2's stripped shot (`r13_mat.py metal r|metal1 r|acid1b g|acid r 3824 3872 4 4364 4434
  3`). Now `C 3846,4406 s=22x34` (it was `C 3845,4395`, 24 x 24). That is the "more contact marks than the one drawn" of
  the Not done list: one contact, not two. The dark blob in chip 2's metal shot at (3832-3840, 4462-4476) is a blemish
  (in chip 1 it is not there; the clean shot is smooth).
- No box is undrawn under the rail between y 2900 and y 5500 on the column x 3846, nor between y 3640 and y 4480
  on x 3834, 3858 and 3870 (`r19_col.py 3846 2900 5500`, `r19_col.py 3834|3858|3870 3640 4480`). **One contact was**:
  a second contact on latch A's lower VCC box at (3846,3553), whose ring's top line was in the tool's list (y 3538-3543)
  and was passed over; review round 21 found it (`C 3846,3553`). The same review found that the lower VCC box of latch
  C and NOR 4 has one long hole (now `C 3846,4768 s=22x70` over the cell's contact) and that the pair's three gate
  rows from the west end at x ~3648-3652 under the rail's edge (drawn to x 3648; they were at 3638).
- Ends moved to their edge lines: the VCC box of the inverter at y 3655-3745, `D 3822,3674:3880,3724`, to y 3665-3727
  (lines y 3662-3666 and y 3726-3730); the pair's lower VCC box, `D 3819,4195:3879,4290`, to y 4192-4282 (lines
  y 4190-4193 and y 4280-4284). Left as drawn, under 7 px: NOR 2's VCC box bottom (line y 3976-3980, the cell has 3972).

Extraction (run 19): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings, as before; 1,464 equations, 1,025 firm,
1,222 uncertain items, as before. `tools/t.sh tl3 sameconn.py edad00f2` and `.venv/bin/python tools/sameconn.py
edad00f2`: connections identical.

### The output boxes of e3, e5 and latch C's lower unit, read at their own places (run 20; as drawn)

Pieces `oe3`, `oe5` (the output box of the cell `tl3_enor` at its two copies) and `ocl` (the node box of latch C's
lower unit). They had been drawn firm from views (e3's and e5's are `tla`'s cell lines moved here, latch C's the
mirrored `tl1_ub`) and never read from numbers. **All three are found as drawn: no geometry changed.** Read with
`cache/scratch/tl3/r13_mat.py` (3x3 means), `r15_raw.py` (raw pixels) and a scratch tool written for this run,
`cache/scratch/tl3/r20_prof.py row Y X0 X1 [STEP]` / `col X Y0 Y1 [STEP]` (one row or column in all five shots, 3x3
means). Views: `r20_e3.png`, `r20_e5.png` (4x, chip-2 metal, clean, chip-2 stripped), `r20_cl.png` (3.6x, the same
with the trace); overlays `r20_ov_e3.png`, `r20_ov_e5.png` (6x, both metal shots).

The build of all three: a diffusion column east of the east rail (x ~4068-4105) under one or two gate rows, the box
in the column with the unit's output row leaving it east over the column's east edge, and the node reaching the
column from the west (from under the rail). What decides a connection is whether the box is open to the column and
the node, and where the poly on it goes.

**`oe3`, `oe5`** (`B 4084,4225:4110,4258` and 825 px south). `r13_mat.py metal|metal1|acid r 4044 4130 3 4204 4290
3`, `r13_mat.py metal|metal1 r 4044 4130 3 5029 5115 3`, `r13_mat.py acid1b r|g 4059 4128 3 4213 4273 3` and `...
5038 5098 3`; `r20_prof.py row 4246 4046 4130 2`, `row 5071 4046 4130 2`, `col 4092 4200 4290 2`, `col 4092 5025
5115 2`, `col 4072 4200 4290 2`, `col 4072 5025 5115 2`, `row 4240 4064 4112 1`, `row 5065 4064 4112 1`, `row
4223|4268|5047 4056 4082 1`.

- **Down the box's own column** (x 4092, chip-2 metal shot, e3): gate 1 to y ~4211, its edge line y 4213-4216, a
  diffusion band y 4219-4226 (151-180), the box's north line y 4228-4234 (minimum 44), the centre y 4236-4252
  (126-166; x 4088-4100), the south line y 4255-4264 (39-88), a band y 4266-4270 (121-145), gate 2's edge line
  y 4272-4276, gate 2. Both bands are one piece with the column's west part: row y 4222 reads 171-181 from x 4071 to
  x 4098 without a line, row y 4267 134-163. Chip 1's metal shot the same (bands 126-163 and 126-154, lines 51 and
  39-46, centre 123-146). e5: bands y 5041-5049 and y 5087-5093, lines y 5051-5057 and y 5077-5085, centre
  y 5059-5075.
- **The column's west part, x 4068-4075, runs past the box unbroken from gate 1's edge to gate 2's** (down x 4072):
  chip-2 metal 138-162 (y 4220-4268), chip 1 102-138, chip-2 stripped 145-170, chip 1's other stripped shot 117-156;
  at e5 131-156 (y 5043-5091), 103-137, 145-159, 93-134. Its field edge on the west is a line at x 4065-4068 above
  and below the node's strip and is open on y 4237-4252, where the strip arrives from under the rail (row y 4246:
  162-189 from x 4052 to x 4072 without a line; e5 row y 5071: 145-171 from x 4052 to x 4072).
- **The box's west side is open to the column: line, cell, line, centre**, as at the two firm boxes that were run
  18's controls (the south inverter's and that of the inverter at y 3655-3745). Along y 4240 (e3) and y 5065 (e5),
  1 px, red (chip 1's other stripped shot also in green):

| Shot | | line 1 | cell | line 2 | centre |
|---|---|---|---|---|---|
| chip-2 metal | e3 | 75-76 (x 4078-4079) | 79-80 (x 4081-4082) | 72 (x 4084-4085) | 150-161 |
| | e5 | 72-74 (x 4078-4079) | 76-77 (x 4081-4082) | 61-63 (x 4084-4085) | 94-105 (under the arm's margin) |
| | run 18's controls | 73-95 | 83-100 | 54-72 | |
| chip-1 metal | e3 | 68-71 (x 4076-4078) | 77-81 (x 4079-4081) | 51-57 (x 4083-4085) | 132-139 |
| | e5 | 67-73 (x 4076-4078) | 80-86 (x 4079-4081) | 59-62 (x 4084-4085) | 103-114 |
| | controls | 76-86 | 94-121 | 34-81 | |
| chip-2 stripped | e3 | 93-100 (x 4076-4078) | 113-121 (x 4079-4081) | 74-79 (x 4084-4086) | 149-159 |
| | e5 | 85-94 (x 4076-4078) | 101-109 (x 4079-4081) | 41-46 (x 4084-4086) | 59-68 (the arm's ghost) |
| | controls | 85-95 | 108-120 | 37-74 | |
| chip 1's other stripped shot | e3 | 58 (x 4076-4077); green 43-47 | 61-62 (x 4078-4079); green 72-76 | 40-42 (x 4083-4085); green 34 | 153-171 |
| | e5 | 39-44 (x 4075-4077) | 59-61 (x 4079-4080) | 19-21 (x 4086-4088) | (the arm's ghost) |
| | controls | 43-69 | 54-104 | 19-56 | |
| clean | e3 | 32-37 (x 4071-4074) | 101-113 (x 4078-4081) | 84-87 (x 4085-4087) | 93-105 |
| | e5 | 63-70 (x 4073-4075) | 181-191 (x 4080-4083) | 123-131 (x 4086-4088) | 195-203 |
| | controls | 38-67 (x 4076-4078) | 98-188 | 111-135 | |

  In the clean shot the first line is deep and lies 3-4 px further west than in the other shots, as at `lk` and its
  controls (run 18). In chip 2's metal shot the cell is hardly lighter than the two lines (80 against 75 and 72); it
  is plain in chip 1's (81 against 68 and 51), in chip 2's stripped shot (121 against 93 and 74) and in the green of
  chip 1's other stripped shot (76 against 43 and 34). In chip 1's metal shot both copies read about 20 darker than
  the controls at the cell, as `lk` did.
- **The column's field edge is another thing**: where field is certain (rows y 4223, 4268 and 5047, 1 px) it is ONE
  line, about 9 px at half depth, with its minimum at x 4066-4067: 52-54 in chip 2's metal shot (0.3 of its sides),
  23-48 in chip 1's, 68-73 in chip 2's stripped shot, 23-47 in chip 1's other one. Line 1 of the box is 20-25
  lighter in each shot, and the 12 px from x 4075 to x 4087 are as tall as the box and no taller (x 4077-4083 is
  dark from y 4231 to y 4264 and bright on the bands: 129-181 at y 4219-4225, 142-157 at y 4267): the box's west
  frame, not an edge of the column.
- **The row leaves east over the column's east edge**: one band of 8-10 px at x 4102-4110 (chip-2 metal 46-64 with
  blue 9-28, chip 1 49-58), then poly from x ~4112 (chip-2 metal 146-183 with blue 50-74, orange; the strip west of
  the box has blue 74-93, plain; chip-2 stripped shot red minus green -19 to -4 on the band, +15 to +58 from
  x 4108, 0-14 on the centre, which is poly on bare silicon and reads plain: trap 24).
- **e5 lies under the arm's leg** (the metal from track A's south pad west and then south to the pad (4104,5633);
  its edge lines are at x 4094-4096 and x 4116-4118 in both metal shots, `r15_raw.py metal r|metal1 r 4088 4124 2
  5130 5180 10`, `... 5300 5600 50` and `... 4088 4126 2 5024 5124 10`: bright x 4098-4114. It was drawn 11 px wide
  with the arm; since review round 23 the leg is `M 4106,4997 y5641 w=17` and the arm `M 4147,5002 x4106 w=11`, bright
  y 4997-5007 at x 4126). **The leg's two edge lines run on across the box's rows** in both metal shots (rows y 5064
  and y 5074: chip 2 62-70 at x 4094-4096 and 65-76 at x 4116-4118, chip 1 59-63 and 55-86; e3's uncovered box has no
  such lines: 158-161 at x 4094-4096 on row y 4240), and the clean shot is protected tan there. That the leg's west
  half is bright across the box's rows (chip-2 metal x 4098-4101: 106-144 on y 5059-5074) is not evidence of the
  metal, as I first wrote: e3's centre, with no metal over it, is as bright (review round 23). The leg's east half
  is dark there (44-100). **No contact**: the clean shot on the centre (x 4092-4101,
  y 5062-5074) is tan, 184-205 / 158-182, red over green by 22-28, with no hole; east of the column's edge it is
  salmon (211-226 / 152-168, the row's poly under the pad's margin), and north of the row pink (184-198 / 108-130,
  field under the arm).
- Not used: the clean shot at e3 beyond the row above. In the open there it shows concentric dark rings round the box
  and the node's strip bright green (94-107 / 95-147 at x 4059-4065, y 4243-4246). Chip 2's stripped shot has a dark blob at
  (4088-4096, 4216-4228), on the band north of e3's box (60-81 where the two metal shots and chip 1's other
  stripped shot read 151-180, 126-163 and 133-183): a blemish of that shot.
- Geometry: the frame is seen at x 4077-4107, y 4229-4263 (drawn 4084-4110, 4225-4258), the column's west edge line
  at x 4065-4068 (drawn 4072), the strip at y 4236-4254 (drawn 4232-4251), the row at y 4234-4255 (drawn
  4232-4252). All under 7 px: left.

**`ocl`** (`B 4084,4837:4108,4866`, latch C's lower unit; the mirror of `tl1_ub`'s box). `r13_mat.py
metal|metal1|acid r 4047 4128 3 4796 4880 3`, `r13_mat.py acid1b r|g 4047 4128 3 4817 4880 3`, `r13_mat.py acid1 r
4047 4128 3 4817 4880 3`, `r20_prof.py row 4850|4856 4064 4112 1`, `col 4082 4812 4874 2`, `col 4096 4812 4874 2`,
`r15_raw.py acid1b r|g 4060 4084 1 4824 4868 3`, `r15_raw.py metal1 r 4060 4084 1 4824 4868 3`.

The column comes down from the rail's VSS box through the clear row (y 4799-4817) to the box, and the stack's node
(`D 4002,4844:4079,4970`, with the load's strip west of the rail) joins it from the west on the box's rows. **The
thin metal x 4077-4089 (`tl3_e4537`) lies over the column's west part and the box's west side.**

- **Four shots cannot see the join.** The thin metal's west edge line is at x 4071-4073 in chip 2's metal shot on
  every row from y 4796 to y 4880 (58-67, on the box's rows and off them) and at x 4071-4076 in chip 1's; chip 2's
  stripped shot has a line at x 4067-4069 the whole way (20-70), and chip 1's other stripped shot one at x 4068
  (14-66; lighter on the box's rows, 50-66 against 22-32 above). None of them says whether a field edge lies under
  that line on the box's rows.
- **The clean shot does** (protected under the metal and its margin, x ~4067-4099; raw red):

| Rows | x 4068-4072 | x 4075-4077 | x 4079-4082 | x 4086-4087 | x 4091-4097 |
|---|---|---|---|---|---|
| y 4824-4836 (field west of the column: certain) | 62-75 at x 4068-4071, a deep line (the column's field edge) | 92-186 (rising) | 153-209 (tan: the column) | | |
| y 4842-4848 | 78-96, 110-134, 149-175 (the line ends) | 91-153 | 192-206 | | |
| y 4851-4863 (the box's rows) | 166-201 / 131-179 (tan) | 139-152 (a shallow dip, 0.72-0.76) | 174-201 (tan) | 108-122 (line 2, 0.57) | 176-205 / 163-183 (the centre) |

  So on the box's rows there is no field edge between the stack's node and the column: tan right across from
  x 4068 to x 4083 but for a shallow dip, where the certain field edge 15 px north reads 62-75. The strip
  x 4079-4082 is the column's west part and runs down from the clear row (179-202 on y 4822-4832, 158-160 at
  y 4834-4836, 175-194 on y 4838-4862), past the box's north line, which spans x 4086-4101 only (89-137 on
  y 4835-4839). Chip 1's metal shot agrees as far as it can: its line is at x 4071-4072 above the join (26-53 on
  y 4824-4839) and at x 4074-4077 on the box's rows (43-64), where x 4071-4074 reads 79-93 on y 4854-4857.
- The band north of the box (y 4823-4832) is tan from x 4077 to x 4098 (163-203 / 139-182) under the clear row
  (salmon, 152-173 / 99-118 at y 4817-4820). The frame: north line y 4835-4839, south line y 4862-4868 (50-87), line
  2 at x 4086-4087, east line x 4104-4108 (48-67): as drawn. The output row east of it: chip-2 metal 153-170 at
  x 4116-4128 on y 4844-4856, between lines at y 4838-4841 and y 4859-4862.
- **No contact of the thin metal on the box**: the clean shot under it (x 4079-4083, y 4842-4862) is tan, 164-206 /
  151-180, red over green by 8-40 on every pixel, with no hole; and the protected tan is unbroken under the metal's track from
  y 4817 to y 4865, so the metal was there (trap 27's test; the metal shots show it dim over the box's rows, 88-134
  in chip 2 against 175-231 over the clear row: `tools/tl3_thin.py 4076 4091 4690 4935 --thr 176 --min 8` gives one
  dark stretch of 52 px in both metal shots, y 4834-4885, the reviewer's measure; down x 4074 the clean shot is
  protected, tan and then salmon, from y 4860 to y 4900 without open colours). The metal stays drawn firm on that
  strip, which is chip 1's evidence only.
- Below the box the stack's east edge is at x ~4082 on y 4871-4880 (clean shot 55-78 at x 4083, tan 178-206 at
  x 4071-4077 on y 4874-4880); drawn 4079.

Extraction (run 20): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings; 1,464 equations, 1,025 firm, 1,222
uncertain items: all as before. `tools/t.sh tl3 sameconn.py 64c0fb84` and `.venv/bin/python tools/sameconn.py
64c0fb84`: connections identical (the trace file changed in comments only).

### The output boxes of latch C's upper unit, the NOR at y 3450-3660 and E1, read at their own places (run 21)

Pieces `ocu` (latch C's upper node box, `B 4081,4705:4108,4736`), `on2` (the box of the NOR at y 3450-3660,
`B 4074,3534:4110,3572`) and `oe1` (E1's, `B 4076,2972:4114,3010`). They had been drawn firm from views and never
read from numbers. All three hold only a **stub** of poly: nothing is driven from the box. So what decides a
connection here is (1) that the stub is closed all round, (2) that the thin metal over the box makes no contact,
and only then (3) whether the box is open to the node. **No connection changed; one stub's length did** (`oe1`).
Read with `cache/scratch/tl3/r13_mat.py` (3x3 means), `r15_raw.py` (raw pixels) and `r20_prof.py row|col` (one row
or column in all five shots). Views: `r21_cu.png`, `r21_n2.png`, `r21_e1.png` (4x, chip-2 metal, clean, chip-2
stripped, with the trace) and `r21_cu_b.png`, `r21_n2_b.png`, `r21_e1_b.png` (4x, chip-1 metal, chip 1's other
stripped shot, chip-2 metal); `r21_e1_mos_clean.png`, `r21_e1_mos_acid.png`, `r21_e1_mos_m1.png` (6x, E1 beside the
south inverter's box); overlay `r21_ov_e1.png` (5x, chip 2's two shots).

**`ocu`** (latch C's upper node box). `r13_mat.py metal|metal1|acid r 4044 4140 3 4690 4750 3`; `r20_prof.py row
4720|4700 4044 4142 2`, `col 4116|4129|4100 4690 4752 2`; `r15_raw.py acid1b r|rg 4060 4112 2 4686 4746 2`;
`r15_raw.py metal r|metal1 r 4064 4112 2 4684 4760 3`; controls `r15_raw.py metal r 4064 4112 2 4832 4872 3`,
`r15_raw.py metal1 r 4064 4112 2 4838 4866 4` (the lower box), `r15_raw.py acid1b r|rg 4072 4102 2 4526 4554 2`,
`r15_raw.py metal r|metal1 r 4066 4106 2 4522 4558 3` (the thin metal's real contact (4086,4540)).

- **The stub is closed** (`P 4083,4711:4126,4731`). Chip 2's metal shot: its north line y 4706-4708 (52-77 from
  x 4104 to x 4122), its south line y 4732-4735 (39-87), the round end's line x 4122-4126 (77-93; chip 1 85-92);
  inside, x 4112-4120, 139-162 with blue 54-74 (orange; chip 1 green 75-91). East of the end, down x 4129 from
  y 4696 to y 4752: chip 2 145-166 with blue 73-85, chip 1 127-147 with green 114-130: plain ground, the same on the
  stub's rows and off them. North of the stub (y 4696-4702) 132-170 with blue 67-84, south (y 4744-4750) 150-173
  with blue 81-88. Chip 2's stripped shot is red over green by 40-51 on the end's outline and falls to 4 by x 4134
  (39, 24, 13, 4), exactly as north of the stub's north line (51, 39, 18, 2 from y 4704 to y 4698), where the
  ground is bare in both metal shots: the outline's flank, not poly. Clean shot, in the open: poly red-brown
  x 4110-4118, a green rim x 4120-4127, then dark neutral ground to track A's margin.
- **The join lies under the thin metal x 4077-4089** (`tl3_e4537`), as at the lower box (run 20): the metal's west
  edge line is at x 4071-4076 in both metal shots on every row y 4705-4729 (42-67). The node here is the stack
  itself, below gate 2. **The clean shot** (protected, x 4067-4099; raw red): north of the box the stack's field edge
  is one deep line at x 4086-4089, 59-72 on y 4686-4702, with pink field east of it (148-179, red over green by
  59-77); on the box's rows (y 4714-4724) there is at the same x one line of 4 px, 111-122 (0.57 of the centre), with
  tan on both sides: the node x 4078-4082 (171-197) and the box's centre x 4092-4098 (193-206, red over green by
  35-44). A shallow dip at x 4074-4076 (134-157) is as tall as the box. That is the lower box's signature (run 20:
  dip 139-152, 174-201, line 108-122, centre 176-205); the box's other three sides are 8-10 px of 38-106.
- **The thin metal over the box: a bright stripe, not a contact.** On the box's rows (y 4711-4729) both metal shots
  read, from the west: the metal's west edge line x 4072-4076 (42-65), medium x 4078-4082 (chip 2 83-121, chip 1
  73-117), a dark line at x 4084 (60-73; 68-91), **a bright stripe x 4086-4090** (122-177, peak at x 4088; chip 1
  92-175), a dark line x 4092-4094 (34-83), then the centre in the open. The stripe is 4-5 px wide and 15 tall and
  lies on the clean shot's line. Read as the metal lying on the west end of the stub's poly, between the poly's
  edge and its own east edge. Not a contact: (a) **the same stripe lies over the lower box** under the same metal
  (x 4086-4090, y 4841-4859: 93-176 in chip 2, 94-161 in chip 1); (b) the metal's real contact (4086,4540) has a
  centre of 199-227 over 10 x 9 px in chip 2 (197-203 in chip 1) and a green hole in the clean shot (red minus
  green -13 to -22 over x 4082-4090, y 4536-4546); under the stripe the clean shot reads 99-122 with red over green
  by 1-18, a line the height of the box; (c) the metal does not widen. Under the metal's track the clean shot has
  no open colour from y 4686 to y 4746 (tan over the node and the box, the frame's south line, pink south of it), so the metal was there
  (trap 27's test; chip 1's evidence only, as at the lower box).
- Geometry: the stack's east edge north of the box is at x ~4087 (drawn 4080); box and stub within 4 px. Left.

**`on2`** (the NOR's box). `r15_raw.py metal r|metal1 r 4060 4136 2 3520 3586 3`; `r20_prof.py row 3550|3528 4058
4140 2`, `col 4131 3516 3590 3`, `col 4114 3516 3590 2`; `r15_raw.py acid1b r|rg 4062 4134 2 3520 3580 2`.

The node is the column between the two gate rows (plain, x 4060-4072); the box lies east of it, and the thin metal
x 4099-4111 (`?M` here, AMB-033) crosses the box's east part and the stub. The box's west side is in the open in all
shots.

- **The column's field edge, where field is certain** (row y 3528, above the box; the same below it): one line with
  its minimum at x 4080: 56 in chip 2's metal shot (raw 52-55), 40 in chip 1's, 66 in chip 2's stripped shot, 44 in
  chip 1's other stripped shot; a dark band x 4072-4084 (28-63) in the clean shot.
- **On the box's rows (y 3544-3553) that line is absent: line, cell, line, centre**, as at e3, e5 and the link:

| Shot | line 1 | cell | line 2 | centre |
|---|---|---|---|---|
| chip-2 metal (raw) | 71-78 (x 4078) | 74-83 (x 4080-4082) | 53-70 (x 4084-4086) | 93-116 (x 4088-4092, y 3547-3553: 5 px between line 2 and the thin metal's edge line) |
| chip-1 metal (raw, y 3547-3553) | 63-73 (x 4076-4078) | 82-92 (x 4080) | 52-64 (x 4084) | 102-126 (x 4088-4090) |
| chip-2 stripped (row y 3550) | 91 (x 4076) | 104-112 (x 4078-4080) | under the thin metal's edge ghost (34-49, x 4084-4092) | |
| chip 1's other stripped shot | 69-73 (x 4074-4076) | 91 (x 4078) | under the ghost (30-48) | |
| clean (raw) | 45-61 (x 4070-4074) | 125-194 (x 4078-4082, y 3540-3560) | 93-123 (x 4084-4086) | 158-203 (x 4088-4100) |
| run 18's controls | chip-2 metal 73-95, chip 1 76-86, chip-2 stripped 85-95, clean 38-67 | 83-100, 94-121, 108-120, 98-188 | 54-72, 34-81, 37-74, 111-135 | |

  Line 1 is 15-33 lighter than the field edge line in each shot (71-78 against 56, 63-73 against 40, 91 against 66,
  69 against 44). As at e3, the cell is hardly visible in chip 2's metal shot (74-83 against 71-78 and 53-70) and
  plain in chip 1's and in the clean shot.
- **The stub is closed** (`P 4080,3541:4125,3563`; most of it lies under the thin metal). Down x 4114, under the
  metal: its north line y 3532-3536 (chip 2 40-56, chip 1 48-59), the stub y 3540-3556 (93-133; 95-117), its south
  line y 3560-3564 (50-66; chip 1 43-48), then the metal over field (113-136; 114-125). The three stripped shots have
  poly colour on the stub's rows only: chip 2's red minus green -27 to -53 north of y 3532, +29 to +36 on
  y 3540-3552, -3 to -18 south of y 3564; chip 1's other stripped shot 131-186 over 98-137 on the rows, red at or
  under green north and south; the clean shot salmon (171-192 / 119-141) on the rows, pink (180-199 / 96-115) north.
  The end: a band x 4116-4126 in chip 2's metal shot (the metal's east edge line and the round end's outline run
  together, 50-98), plain from x 4128. Down x 4131 from y 3525 to y 3570: chip 2 149-160 with blue 74-86, chip 1
  145-163 with green 128-137, the same on the stub's rows and off them (chip 2's stripped shot red over green by
  16-27 on the rows, 14-35 off them): plain ground between the end and track P's metal (x 4138-4160).
- **The thin metal over the box** (stays `?M`): on its track no full-bright centre in either metal shot (chip 2:
  106-148 at x 4098-4102 with its peak 148 at (4100,3547), the frame's east line 60-79 at x 4104-4106, 61-141 at
  x 4108-4116; chip 1: 86-127, 43-66, 65-136; the metal reads 153-166 and 185-222 north of the box). The clean shot
  under the track on the box's rows is tan (176-203 at x 4098-4100), the frame's east line (44-66 at x 4104-4110,
  red over green by 1-29, a bar the height of the box) and salmon (179-228 at x 4114-4118, the stub): no hole.
  Protected colours are unbroken on x 4096-4118 from y 3520 to y 3580, so the metal was there (chip 1).
- Geometry: the frame's south side is at y 3558-3567 (the box is drawn to y 3572); the column's edge at
  x 4078-4080 (drawn 4082). Left.

**`oe1`** (E1's box). `r15_raw.py metal r|metal1 r 4046 4136 2 2960 3020 3`; `r15_raw.py acid1b r|rg 4062 4134 2
2958 3022 2`; `r20_prof.py row 3000 4066 4100 1` (and `row 5213`, `row 3709`: the controls); `r20_prof.py col
4064|4088|4122 2994 3026 1` (and `col 4088 5207 5239 1`: the control); `col 4106 2890 3030 4`; `row 2990|2978 4096
4136 2`; `col 4119 2958 3014 2`, `col 4129 2958 3014 4`; `r13_mat.py acid rg 4084 4132 3 2962 3013 3`; controls
`r15_raw.py acid1b r 4062 4116 2 5180 5226 2`, `... 3694 3742 2`.

**E1's box is the build of the south inverter's box** (2,213 px south; one of run 18's two controls): the node's
strip from the west (y 2993-3005) into a box that sits above the unit's own gate row. The three 6x pairs show the
two alike, part for part. The control's poly leaves east as the output row; E1's ends east of the box.

- **The box's west side on the strip's row** (row y 3000; the control's row y 5213; 3x3 means, 1 px):

| Shot | E1: strip, line 1, cell, line 2 | The control |
|---|---|---|
| chip-2 metal | 174, 92 (x 4081), 110 (x 4085), 28 (x 4095, with the thin metal's edge line) | 168, 77, 104, 27 |
| chip-1 metal | 156, 72 (x 4081), 102 (x 4086), 32 | 153, 67, 87, 29 |
| chip-2 stripped | 169, 106 (x 4080), 146 (x 4084), 45 (x 4090); centre 162 | 172, 82, 117, 52; 179 |
| chip 1's other stripped shot | 164, 69 (x 4079), 119 (x 4083), 27 | 160, 52, 105, 17 |
| clean | 164, then **dark 48-68 from x 4076 to x 4085**, 78 (x 4086), 120 (x 4088), 165 (x 4090) | 176, 38 (x 4077), then 76, 108, 121, 128, 143, 163 (x 4080-4090) |

  In four shots E1 reads line, cell, line as the control does, every value a little lighter than the control's;
  the strip's own field edges read 52-59, 35-40, 57 and 45 in those shots. **The clean shot does not show the cell at
  E1**: 10 px as dark as a field edge of that shot (46-53), where the same shot has a line of 4 px and a rising cell
  at the control. The place is in the open in the clean shot at both (between the rail's margin and the thin
  metal's). Chip 1's own metal shot and its other stripped shot have the cell (102 against 72; 119 against 69). Not
  explained; Ambiguity 16. The join stays drawn firm on the four shots and the control.
- **Below the box** the bottom line (y 3006-3009) and the gate row of `ck_out` (from y 3018) are 5-6 px apart, value
  for value as at the control, whose box and gate row are two nets (down x 4088, chip 2's metal shot, y 3004-3020:
  72 55 41 33 31 33 40 50 60 66 67 65 64 70 84 101 117; the control, y 5216-5232: 71 53 37 27 26 31 39 48 56 60 59
  56 54 61 78 99 118). The clean shot down x 4088: the line 41-49, khaki with red equal to green (49-99) on
  y 3012-3017, the row's poly red-brown from y 3018 (108-118 over 93-57). Down x 4122, between the stub's end and
  the row: plain ground on y 3003-3010 (chip 2 130-145 with blue 69-74, chip 1 126-138 with green 108-115).
- **North of the box, under the thin metal** (down x 4106, y 2918-2962): the metal bright in both shots (181-217,
  200-243); the clean shot pink without a break (185-197 / 114-128); chip 2's stripped shot red minus green -34 to
  +12; chip 1's other stripped shot red at or under green. Field: no poly under the metal between its pad
  (4103,2899) and the box.
- **The stub reaches x ~4125, not x 4110** (it was drawn as the "pale square" of run 8's view, which is the box's
  centre). Chip 2's stripped shot is red over green on y 2980-2995 by 28-33 at x 4114, 49-64 at x 4117-4120, 46-52
  at x 4123, 30-34 at x 4126, 9-16 at x 4129 and 1-9 at x 4132; chip 1's other stripped shot (row y 2990) reads
  59-94 over 23-72 on x 4114-4118, 79-104 over 39-64 at x 4124-4126, 109 over 122 at x 4130. In chip 2's metal
  shot the thin metal's east edge line is at x 4116-4118 and the round end's outline a dim band x 4120-4124 (66-86)
  on y 2972-2999, with plain ground from x 4128 (down x 4129, y 2958-3010: 141-164 with blue 74-83; chip 1 125-163
  with green 111-128; chip 1's other stripped shot red at or under green). Down x 4119 the poly lies on y ~2976-2996
  (chip 2's stripped shot 83-101, red over green by 48-67), with field from y ~2998 and north of y 2970. It is the
  end the other two stubs have (x 4126, x 4125). **Redrawn: `P 4090,2981:4125,2999`** (was `P 4090,2981:4110,2999`).
  It meets nothing: geometry only. **And it is taller** (review round 24): the round end's outline spans y 2971-2998
  and a band of poly colour lies on y 2968-2976 over x 4092-4112 (the control has the same band above its row): now
  `P 4090,2970:4125,2999`.
- **The thin metal over the box** (stays `?M`; AMB-033, Ambiguity 12): chip 1's metal shot has a spot at the
  metal's full brightness, raw 196-211 over x 4100-4104, y 2987-2993 (the metal reads 201-227 north of the box);
  chip 2's reads 93-114 at the same place (the metal 157-211). The clean shot under it is the box's centre, tan
  (147-205, red over green by 12-42), without a hole. The control's box has the same spot (Ambiguity 12). Nothing
  new: not drawn.

Extraction (run 21): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings; 1,464 equations, 1,025 firm, 1,222
uncertain items: all as before. `tools/t.sh tl3 sameconn.py 19fdfec9` and `.venv/bin/python tools/sameconn.py
19fdfec9`: connections identical.

### The east VSS rail end to end (run 22)

Piece `er`. Geometry only: no transistor, no net, no connection changed. The rail is the link's east end
(`M 3645,2622 x4045 w=52`), `M 4020,2622 y3060 w=50` and `tla`'s `M 4017,3050 y5300 w=50`; its south end is at y ~5296.
Read from numbers with run 19's `cache/scratch/tl3/r19_col.py X Y0 Y1 [HALF]` and three scratch tools written for this
run: `r22_match.py FILE TOL` (each dark line of `r19_col.py`'s output against the nearest drawn D, P, B or C edge, and each
drawn edge against the lines), `r22_holes.py X0 X1 Y0 Y1 THR MINAREA` (the clean shot's blobs with red minus green below
THR, each with the drawn contact it lies in) and `r22_rows.py X0 X1 XS Y...` (a row in the clean shot's red and green and
both metal shots' red). Outputs: `cache/scratch/tl3/r22_cols.txt`, `r22_cols2.txt`, `r22_edges.txt`, `r22_holes.txt`.
Views: `r22_spot.png` (5x, four shots, the dim spot and `tla`'s contact below it), `r22_e5box.png` (4x, four shots);
overlays `r22_ov_box.png`, `r22_ov_e5.png`.

**The cuts** (trap 40: the claim holds inside them). Columns x 4006, 4013, 4020, 4027, 4034 (each the mean of 7 px, so
x 4003-4037 without a gap) and x 3999 and x 4041 (3 px each), y 2600-5320, in the clean shot and both metal shots
(`r19_col.py X 2600 5320`, `r19_col.py 3999|4041 2600 5320 1`). Not cut for lines: x 3995-3997, x 4001-4002,
x 4038-4039 and x 4043-4045 (the rail's own edge lines lie at x 3993-3997 and x 4043-4047). The hole scan covers the
whole width, x 3992-4048, in the clean shot only (`r22_holes.py 3992 4048 2600 5320 -2 10`).

**Nothing is undrawn.** In the clean shot every dark line on the seven columns lies within 6 px of a drawn edge but
for the two box ends below and one speck ((3999-4005, 3731-3740), red 76-110, in the clean shot only: both metal shots
and chip 2's stripped shot are plain there). In the metal shots the lines that match no drawn edge are the sides of
drawn contacts' rings and blemishes that one chip has alone, each read in numbers against the other chip and the clean
shot (`r13_mat.py`, `r22_rows.py`): chip 2 only at (4031-4043, 2917-2929), (4008-4022, 5090-5097), (3994-4006,
4993-4999), (4038-4047, 3526-3533), (4038-4047, 4408-4416), and on x 3999 at y 3114-3125 and y 4273-4282; chip 1 only at
(3996-4011, 3134-3143), (4024-4030, 2964-2973), (4008-4020, 5047-5053: found by review round 25) and on x 3999 at
y 3228-3237. The clean shot is smooth at every one. The
exception is the dim spot (below).

**The contacts.** Fourteen are drawn on the rail (E1's (4029,3064); `tla`'s (4030,3348) and (4018,3910); (4029,3468),
(4029,3637), (4027,3775); e3's (4027,4162) and (4027,4327); (4028,4495); (4031,4599); (4022,4790); e5's (4027,4987) and
its lower one; (4028,5278)). Ten have a green hole in the scan; the other four ((4029,3468), (4029,3637), (4027,3775),
(4031,4599)) have a centre of red minus green 0-8 with single greener samples against 16-40 around it, and a bright
centre (red 176-232) in a dark ring (48-80) in both metal shots (`tools/t.sh tl3 textmap.py 3999 3444 4059 3498 3`,
`... 3999 3606 4059 3662 3`, `... 3999 3750 4059 3800 3`, `... 3987 4566 4062 4630 3`). `tla`'s contact (4030,3348) has
its bright centre at y 3333-3348 and its hole at (4029-4035, 3342-3351): about 6 px north of where `tla` draws it (not
changed: `tla`'s file, under 7 px). **The scan's other blobs are not holes**: they are the green rim on the north side
of every bottom edge line (thin, right across the rail: y 3713-3719, 3793-3797, 3859-3864, 3922-3931, 3977-3982,
4182-4189, 4247-4253, 4513-4520), a thin neutral line 5-10 px north of each gate row (183/187/133 at y 3487-3490,
3574-3577, 4442-4445, 4095-4097; it lies inside boxes that are certainly one diffusion, the VSS box and the gate of the
NOR at y 3450-3660 among them), and **field under the middle of the rail, which reads grey-green here**
(133-146 / 145-150 / 103-108 at x 4010-4029, y 3812-3839, 3992-4026, 4212-4232, 4263-4295, 4828-4837, 5186-5193), pink
only toward the rail's edges: the same grading run 19 found under the west rail, a shade greener.

**The strips from the west are joined to their boxes.** Along the centre row of each (y 2999, 3406, 3550, 3712, 3854,
3975, 4083, 4242, 4419, 4715, 4858, 4963, 5067, 5213) the clean shot is flat tan (red 186-203, green 150-180) from
x 3990 to x 4032 with no line across (`r22_rows.py 3984 4032 3 Y...`); on y 4596 the only line is the east edge of the
inverter's gate at x 4005-4008. The boxes drawn from x 4005 (the two NORs' and the inverter's at y 3655-3722) have their
west edge at x ~4008 in the clean shot and a line at x 4008-4014 in both metal shots: left as drawn (under 7 px).

**Two box ends and one box side moved to their edge lines.**

| Item | Was | Line seen | Now |
|---|---|---|---|
| the VSS box below gate 2 of the NOR at y 4345-4514, `D 4005,4490:4058,...` | bottom 4512 | y 4518-4524 on x 4013, 4020, 4034 (clean shot red 90-136; tan to y ~4514) | 4518 |
| the lower VSS box of the `tl3_enor` copy e5 | bottom 5186 (the cell's line) | y 5168-5176 on x 4013, 4020, 4034, 4041 in the clean shot, y 5168-5173 in both metal shots | `D 4008,5126:4056,5170` |
| e5's lower contact | 24 x 40 at (4027,5152) (the cell's line) | ring y 5135-5159, bright centre y 5141-5156 in both metal shots; hole and pits y 5138-5160 in both stripped shots | `C 4026,5149 s=24x22` |
| latch C's upper stack, `D ...,4602:4080,4704` (review round 25) | west edge x 4008 | a line at x 4014-4017 on y 4622-4695 in the clean shot and chip 2's metal shot, pink field west of it | west edge 4015 |

The cell `tl3_enor` had e3's lower box and contact, which fit e3 only: e3's box runs on into the column of the NOR
below it (no line down x 4020 from y 4299 to gate 1's top edge at y ~4358) and has one long hole (bright centre
y 4318-4347; `textmap.py 3999 4294 4059 4366 3`). The two lines are taken out of the cell and drawn per copy; e3's are
unchanged. Below e5's box is field to the top line of the south inverter's box (y 5199-5206): the rail's grading,
bright metal in both chips. The output row y 4527-4546 lies against the first box's bottom line with field south of it
(pink, 174-202 / 98-125 on y 4548-4557; `r13_mat.py acid1b r|g 4004 4052 4 4506 4580 3`): no transistor there.

**The dim spot at (4018,3305): not explained, joins nothing** (Ambiguity 17). On the rail, 12 px north of the top
line of `tla`'s box (y 3316-3319), both metal shots have a round dim spot: chip 2 red 80-125 over x 4012-4027,
y 3297-3312 (a darker rim round a centre of 102-124), chip 1 red 105-132 over x 4015-4021, y 3303-3312, against 190-240
around. The three stripped shots have nothing there: the clean shot is the rail's smooth grading (red 148-193 falling
to the middle, no line; green 3-10 higher at (4018-4021, 3306-3309), in that shot only), chip 2's stripped shot
117-164 without a shape, chip 1's other one 141-162 (`r13_mat.py metal r|metal1 r|acid1b r|acid1b g|acid r|acid1 r
4000 4040 3 3288 3320 3`; `r22_spot.png`). It is not a contact: no box, no poly and no hole under it, and it has no
bright centre; `tla`'s contact 37 px south in the same view is the control. Being at one place in two chips it is not
a blemish of one photo; what it is (a mark in the metal alone) these photos do not say.

Extraction (run 22): 2,528 nets, 4,931 transistors, 0 errors, 0 warnings, as before; 1,464 equations, 1,025 firm,
1,222 uncertain items, as before. `tools/t.sh tl3 sameconn.py cbd88fb4` and `.venv/bin/python tools/sameconn.py
cbd88fb4`: connections identical.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `tl1_w2637` | poly | (3533, 3324-3342) | in | data of latch A |
| `tl3_w3419` | poly | (3533, 3409-3429) | out | latch A's inverted output |
| `rcs_x1` | poly | (3533, 3497-3515) | in | clear of latch A |
| `ck_out` | poly | (4250, 3018-3038) | in | gate of the top unit E1, from the east (seen on to x 4327) |
| `rst_ck` | poly | (3533, 3712-3732) | in | NOR 1 gate 1 |
| `rcs_a2` | poly | (3533, 3755-3775) | out | NOR 1 output |
| `tl3_w3419` | poly | (3533, 3886-3906) | in | NOR 2 gate 1 |
| `tl3_w3939` | poly | (3533, 3929-3949) | out | NOR 2 output |
| `tl3_w3982` | poly | (3533, 3972-3992) | in | NOR 2 gate 2 |
| `tc1_o3527` | poly | (3533, 4753-4773) | in | NOR 4 gate 2 |
| `tl3_w3939` | poly | (3533, 4101-4120) | in | the pair: gate of the upper unit |
| `rcs_x1` | poly | (3533, 4191-4209) | in | the pair: lower unit gate 1 |
| `tl3_w3982` | poly | (3533, 4281-4299) | in | the pair: lower unit gate 2 |
| `tl3_w4373` | poly | (3533, 4363-4383) | out | the inverter's output |
| `tc1_o3527` | poly | (3533, 4405-4423) | in | the inverter's input |
| `tl3_w4373` | poly | (3533, 4493-4513) | in | NOR 3 gate 1 |
| `tl3_w4546` | poly | (3533, 4536-4556) | out | NOR 3 output |
| `tl3_w5025` | poly | (3533, 5015-5035) | out | latch B's inverted output |
| `rcs_x1` | poly | (3533, 5103-5121) | in | clear of latch B |
| `tl3_e4243` | metal | (4250, 4235-4255) | out | e3's output, on east into `tl4`'s strip |
| `ck_out` | poly | (4250, 5105-5123) | in | e5's gate 2, from the east |
| `rst_ck` | poly | (3533, 2892-2906) | ? | the row y 2899 from the pad (4103,2899) at the north end of the thin metal x 4099-4111 (track A's net), on west: `tl2`'s and `tl1`'s `rst_ck` (alias across six `?M`); driven from track A if the thin metal is one metal (Ambiguity 13) |
| `tl3_e4635` | poly | (4250, 4627-4642) | in | latch C's data, from the east |
| `rcs_x1` | metal | (4250, 5889-5901) | in | latch C's clear: the metal x 4192 from the pad (4190,4808), east out of the strip along y 5895 |
| `tl3_w4546` | poly | (4250, 4366-4380) | in | gate 1 of the NOR under the rail that drives `rcs_mv`, from the east |
| `rst_ck` | poly | (4250, 4496-4510) | ? | the row of track A's pad (4146,4510), on east: `tl4`'s `rst_ck` |
| `rcs_mv` | poly | (4250, 4736-4751) | in | the poly of the pad (4192,4743) at the south end of `rcs_mv`'s track, from the east |
| `rcs_mv` | poly | (4250, 4904-4925) | ? | the poly of the pad (4234,4918), on east |
| `rcs_mv` | metal | (4250, 5760-5772) | ? | the metal x 4236 from that pad, east out of the strip along y 5766 |
| `tl3_w5025` | poly | (4250, 5231-5250) | in | gate of the inverter under the rail's south end; in `tl4`'s strip the row turns south at x ~4277 |
| `tl3_e4635` | poly | (4250, 5190-5205) | out | that inverter's output row; in `tl4`'s strip it ends on a pad (4278,5198) of a metal x 4279 whose north pad (4278,4636) is on `tl3_e4635`'s row (not drawn: open join) |
| `rcs_x1` | poly | (3533, 5365-5378) | in | the row of latch C's clear (pad (4192,5373)), from `tl2`'s row y 5371 |
| `tl3_w5025` | poly | (3533, 5408-5421) | out | latch B's inverted output again: the row from `tl2`'s track G, across the foot |
| `tl3_w5025` | poly | (4250, 5408-5421) | out | the same row, on east to `tl4`'s pad (4279,5413) (`tl4`: `tl3_w5025`) |
| `tl3_e3550` | poly | (3533, 5450-5465) | out | the row of the pad (3953,5458) at the south end of the thin metal x 3948-3962 (`tl2`'s and `tl1`'s `tl3_e3550`); on west to `tl1`'s NOR of `rcs_e4`. Driven here if the thin metal is one metal (Ambiguity 11) |
| `c4l_l3` | poly | (4250, 5450-5465) | in | the row of the pad (4040,5458), from `tl4`'s strong inverter |
| `tl3_w4546` | poly | (3530, 5494-5508) | out | NOR 3's output again: the row from `tl2`'s pad (3518,5498), across the foot |
| `tl3_w4546` | poly | (4250, 5494-5508) | out | the same row, on east to `tl4`'s pad (4321,5504) (`tl4`: `tl3_w4546`) |
| `rst_ck` | poly | (4250, 5621-5641) | in | the row of track A's south pad (4104,5633), on east: `tl4`'s `rst_ck` |
| `tl3_w3982` | metal | (3533, 5367-5380) | in | `tl2`'s track J arm; turns south at x 3608 |
| `tc1_o3527` | metal | (3533, 5430-5442) | ? | `tl2`'s track H arm; turns south at x 3566 |
| `c4l_l3` | metal | (3794-3808, 6350) | out | run 11: the metal from that pad, by two metal pieces and two poly pieces, to the pad (3801,6286) and on south: `ur`'s `c4l_l3`, the 4-bit counter's L3 line |
| `tl3_w3982` | metal | (4250, 5933-5945) | ? | run 11: the metal runs south to a pad (3607,5938); a row east to a pad (3954,5938); a thin metal east out of the strip: `tl4`'s metal y 5939 to `tl3_w3982` (an alias). Every known end here is a gate, so probably in |
| `tc1_o3527` | poly | (4250, 5708-5728) | in | run 11: `tc1_o3527`'s metal runs south to a pad (3565,5720), whose row runs east out of the strip: `tl4`'s row of `tc1_o3527` (cell B of `tc1`); `tc1_o3527` is an alias |
| `vss` | metal | (3648-3762, 2500) | - | run 19: the supply feed down to the link along y 2596-2648; north of the strip it is `tlb`'s tab (`tlb`'s port `vss` (3707,2500)) |
| `vss` | metal | (3888-3934, 6350) | - | the west rail's leg, after its turn east along y 6198-6244; on south as `ur`'s `vss` x 3913 |
| `vcc` | metal | (4126-4174, 6350) | - | the VCC rail's leg, after its turn east along y 6109-6157; on south as `ur`'s `vcc` x 4150 |
| `r3_hi_zero` | poly | (3533, 6317-6337) | ? | the row y 6327 from `tl2`'s pad (2913,6327) at the south end of thin metal E, on east to pad A (3973,6329) |
| `r3_hi_zero` | metal | (3967-3979, 6350) | ? | pad A's metal, south out of the strip to `ur`'s pad (3968,6410), whose poly leaves east along y 6402-6422 (seen to x 4256, not drawn) |
| `rst_c` | metal | (4077-4089, 6350) | ? | pad B's (4083,6327) thin metal, south out of the strip: `ur`'s thin metal, the 4-bit counter's pass-gate line |
| `rst_c` | poly | (4250, 6316-6336) | ? | pad B's row, east out of the strip: `tl4`'s row to the pad (4929,6323) of `rst_c` (the clear of `tl5`'s latch c) |
| `tl5_w4937` (`tl2`'s w3722 until the refresh of 2026-11-20) | poly | (3533, 2630-2648) and (4250, 2630-2648) | through | the row y 2639, `tl2`'s stub to `tl4`'s pad (4279,2640) |
| `rc_l3` (`tla`'s g3245 until then) | poly, metal | (3533, 2674-2692); metal (4250, 2679-2691) | in from the east | the row y 2683 from the pad (4233,2683), where `tl4`'s bus line 5 starts |
| `ck_out` (`tl1`'s w3678 until then) | poly | (3533, 2804-2822) and (4250, 2801-2820) | through | the row y 2813 |
| `rcs_mn3852` (`tl1`'s w2857 until then) | poly | (3533, 2848-2866) | out | the row y 2857 from the pad (4233,2857) on `tla`'s bus piece |

## Ambiguities

1. The two cross-couplings of latch A rest on the load plates' ties, `?` items in `tl1`'s
   cells (AMB-026). Not read again here; in this cluster the ties are in the open (no thin
   W), so the chip-2 shots at 6x may settle them for all copies: (3715-3745, 3375-3400) and
   (3713-3737, 3492-3522).
2. `tl3_w3550`'s poly on the lower unit's box was read as a stub from one 3.5x view
   (`la_rows.png`): a rounded end at x ~3570 with nothing under the metal x 3540 at
   y 3540-3560.

3. **The bottom end of the vertical poly (3700,4190)**: joined to the lower unit's plate arm or
   not (see the pair, above). Drawn joined, `?`. The same structure in `tla` (the gate `tla` called iso2958,
   whose stub ends 4 px from `rcs_b1`'s plate arm in `tla`'s own geometry) is drawn unjoined
   there, "no connection found": the two readings should agree, and the join would make
   `rcs_u3425` = NOR(`rcs_bc3460`, `rcs_b1`), a latch with `rcs_b1`. Proposed in the handoff.
   **Read at its own place in run 14 and drawn firm** (Logic, "The pair's join, read at its own place"): the foot
   and the box's centre lie in one bar between one top and one bottom line, 12.5 px apart across one band of the
   kind a poly crosses into a box, with no field between in any shot. Left of this ambiguity: poly through the
   band's 12 px is not seen (it is seen at no tie box). `tla` joined its mirror image through one `?P` in its run 5.
4. The pair's column meets the rail's VSS box along a weak dark line at x 3628-3632
   (`px.py row 4160 3586 3700 3`: one sample 107/73/63, against 48/12/25 at the column's
   outer edge). Drawn joined: both units' pull-downs need it, and `tla` assumes the same.
5. The load-plate ties of the inverter (`?`, as `tl1`'s) and of the pair's plates (drawn firm,
   as `tla`'s) are buried contact boxes read from outlines.

6. **Does the thin metal x 3948-3962 make contact with latch C's inverter node at (3955,4541)?**
   **Working assumption: no, it passes over** (no contact drawn; the first drawing had a `?C`
   and an alias, removed after review 7). For a contact: both metal shots have a round bright
   centre 10-12 px across at the line's full brightness in a dark ring x 3940-3970, y 4523-4550
   (`px.py col 3955 4514 4562 3`, `row 4540 3934 3980 3`: 214-227/184-191/92-103 in chip 2,
   224-234/190-201/80-101 in chip 1; the master's W over the same box is dimmer, 151-186, and
   the pass-over at e3's tie box (3958,4299) too); the clean shot has a grey-green band under
   the metal (152-161/147-160/102-127, red minus green 0-4; `tm_inv.png`, 5x four shots).
   Against (the reviewer's points, each checked): the metal has **two real end contacts on
   pads**, (3930,3616) and (3953,5459), each with a widened pad, a ring and a green hole, and
   here there is no pad; the pale band runs the full width of the box (x 3944-3966,
   y 4540-4544), not a round hole, and the master's box under thin W has the same band
   (`px.py row 4366 2684 2722 3`: 160-183/142-172/99-141; the copy 608 px higher, `row 3758`:
   169-193/150-175/100-138), where `tl1` draws a pass-over; a real contact hole nearby is
   greener (164/175/95 at (3909,4675), 112/132/76 at (4190,4810)); and a contact would put the
   inverter's output on the net of the two end pads, the north one being on the load plate of
   another gate. If it were a contact after all, the thin metal would carry NOT `tl3_e4635`.
   What would settle it: reading the unit at y 3440-3610 (is the plate with the north pad tied
   to that unit's node?) and the row of the south pad; if the thin metal then has a driver of
   its own, the spot is a pass-over.
7. Latch C's two load-plate ties are the `?` items of `tl1`'s cells, mirrored: (3949-3977,
   4673-4694) under the thin metal x 3948-3962 (dark for 28 px over it, y 4676-4700, clean shot
   mostly tan: a pass-over by trap 22) and (3963-3987, 4794-4824), east of that metal. AMB-026.
   **Read at their own places in run 15 and drawn firm** (Logic, "Latch C's two ties"). Left of
   it: at the upper tie chip 2's stripped shot shows a dark bar of 9-12 px between the centre and
   the window's uncovered part (y 4691-4701), where chip 2's metal shot shows one line of 6 px
   and chip 1's three shots a saddle; the same shot shows the 4 px half-depth bar at the cell's
   other copies (latch A, latch B, `tl1`'s master under thin metal W). Not explained. What would
   settle it: nothing more in these photos; a field strip of under about 5 px there cannot be
   excluded from that one shot. **Narrowed by review round 17** (checked by the tracer,
   `r15_raw.py acid r 3956 3976 2 4686 4704 1`): the extra dark follows the thin metal's former
   footprint, not the layout. In that shot the bar's north edge at half depth is at y 4690-4691
   under the footprint (x 3956-3966) and at y ~4695.5 in the open part of the same centre
   (x 3970-3974: red 79, 76, 74, 69, 66, 64, 57, 47, 40, 31, 27 on y 4688-4699, then 39, 55, 70),
   where the bar is one line of 6 px, as chip 2's metal shot has it at every x; a strip of field
   would cross the whole centre. The reviewer also found the 2-6 px bar under this same thin
   metal at the ties of `tl3_enor`'s two copies ((3958,4290), (3958,5113)), so the thin metal
   alone does not make the wide bar.
8. The stub on the upper node's box (4083-4126, 4711-4731) was read as a stub from one 3x view
   in three shots (`lc_bf1.png`: rounded end at x ~4125, field east of it to track A).
   **Read from numbers in run 21** (piece `ocu`): closed on every side, plain ground beyond its end in both metal
   shots (Logic, "The output boxes ... (run 21)"). Closed.

9. **The link from the rail NOR's node to its output box** (4070-4088, 4408-4428): drawn `?D` until run 18.
   **Resolved (run 18, piece `lk`; firm)**: the band between the column and the box's centre is two thin lines with
   a cell between, the open side of an output box as at this column's two inverters, and the column's field edge
   line is absent on the box's rows in five shots (Logic, "The link to `rcs_mv`'s output box"). Left of it: in chip
   1's metal shot the link reads about 20 darker than the controls. The entry as it stood:
   The column's east edge line (x 4073-4078, continuous from y 4350 to 4490 in the chip-2
   shots) and the box's west frame are one 15 px dark band; whether the diffusion passes under
   it into the box cannot be seen (`rn1_box.png`, 6x four shots; `px.py row 4420 4040 4146 3`:
   two lighter samples at x 4079-4082 between the dark ones). For: a buried contact box holds
   diffusion, and the column is the only diffusion within 100 px; the same box sits on the
   column in e3, e5 and `tla`'s units. If it were not joined, `rcs_mv` would be driven only
   from the east (the poly of its pad (4192,4743)). Review 9 adds for the join: the column's
   edge line at x 4080 is absent at y 4416-4426 in three shots (`review-9/a_link.png`).

10. **The load ties of the rail units** ((3942-3976, 3500-3532), (3936-3966, 3656-3686),
    (3950-3972, 4456-4488), and since run 8 (3912-3944, 5244-5276) E1's (3912-3944, 3032-3058) and that of `rcs_mn3852`'s load (3944-3972, 3784-3814)) are drawn `?` from heavy boxes at the standard place of a tail-and-tab
    tie. **Three are resolved (run 16, firm)**: E1's, the south inverter's (3912-3944, 5244-5276) and that of the
    inverter at y 3655-3745 (drawn at (3936-3966, 3656-3686) until then; it lies at (3909-3938, 3645-3678)). **The
    other three are resolved too (run 17, firm)**: they lie at (3926-3955, 3475-3512), (3926-3955, 4456-4491) and
    (3950-3974, 3784-3818) (Logic, "The last three ties"); none is "a box under the thin metal with its tail in the
    gap east of it", as this entry had them until then. So no tie of this strip is drawn uncertain any more. Left of it at `ti` (review round 18): chip 2's two shots
    show the band between the plate and the box's centre in three parts (a line, a lighter stripe y 3673-3677, a
    line; 14.5 px) where chip 1 shows 12 px of flat dark; the same at `tla`'s tie (3926,3359) and, by the
    reviewer's median, at every tie whose box lies north of its plate. Not decided what the stripe is; poly through
    the band is seen at no tie box. For the NOR at y 3450-3660 the tie decides more than the load: the
    node's only exit is the plate (its foot carries the thin metal x 3948-3962), so
    the alias of the plate's label (tm3955_u) onto `tl3_e3550` rests on it.
11. **Is the thin metal x 3948-3962 one metal from its north pad (3930,3614) to its south pad
    (3953,5458)?** Working assumption since run 9: **yes**; drawn end to end, with the six
    stretches over load-tie boxes uncertain (`?M`: y 3775-3826, 4272-4325, 4450-4497, 4668-4691,
    4778-4810, 5098-5148). For: `tools/tl3_thin.py` (Logic, "The thin metal x 3948-3962, end to
    end") finds metal brightness in at least one metal shot everywhere else, with only the 8-13 px
    bars every edge makes; the line has no pad and no widening between its two end pads, and a
    piece of metal that stopped at a box would have to make contact there (trap 14), which trap
    22 says this signature is not; a buried-contact box under a wide metal is dark in the same
    way (`textmap.py 2597 7520 2658 7594 3`: the box (2615-2639, 7538-7576) of `ur`'s clock
    generator under a 50 px metal: dark for 12 px, partly bright, dark again for 10 px).
    Against: over the rail NOR's tie box neither metal shot shows any metal for 38 px
    (y 4455-4492) and the clean shot has a greenish band right across at y 4482-4487
    (`r9_tm_c.png`); over the others the dark stretches are 14-23 px. (Review 12: the same
    band lies under the line at y 4300-4306, 3714-3723, 3860-3866 and 3978-3982, always at the
    south edge of a diffusion feature and 16-40 px wide, wider than the metal: it is a feature
    of the ground, not a contact hole, so the band is weak evidence either way.) If it were broken at one of
    them, `tl3_e3550` would not reach `tl1`'s NOR and the piece south of the break would be
    driven by a contact not found. What would settle it: a third chip's metal shot, or the
    simulation (does the row counter step at R9's match without this path?).
    The equation it gives is `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`).

12. **Does the thin metal x 4100-4112 (`rst_ck`'s south arm) make contact with the box of the
    inverter at y 5180-5300, at (4101,5202)?** Working assumption: no (no contact drawn, as run 6
    had it). The metal is dark from y 5184 to y 5228 with a spot of R 160-185 about 6 x 9 px at
    x 4099-4102, y 5199-5205 in chip 2 (R 145-170 in chip 1), and the clean shot has no hole
    there (red minus green 8-32). The same metal's real contact (4104,5633) has R 190-220 over
    12 x 12 px in both chips and a hole 9 x 12 px (`textmap.py X-30 Y-30 X+30 Y+33 3 --acid` at
    both; the same for (4101,3719), (4102,4074), (4100,5066): the other boxes this metal
    crosses). If it were a contact, latch C's data would be its own enable line. The same kind
    of spot as (4101,3719) (Logic, the inverter at y 3655-3745) and (4102,4074) (Inventory).
    **And over E1's box, at (4104,2988)**, on the metal's north part: dark in chip 2
    (84/73/26), a spot of 172/126/37 in chip 1, and a pale patch in the clean shot
    (192/171/140, red over green, where the metal's real north contact (4102,2899) is green,
    155/164/91, with 173 and 206 in the two metal shots: `px.py col 4104 2880 3060 4`,
    `textmap.py 4060 2868 4150 2940 3 --acid`). E1's box holds only a stub, so a contact there
    would make the thin metal E1's second output. Not drawn.

13. **Is the thin metal x 4099-4111 one metal, without a contact on the way, from its pad
    (4103,2899) to track A?** Working assumption since run 10: **yes**; drawn, with six stretches
    over node boxes uncertain (`?M`: y 2964-3021, 3381-3444, 3527-3574, 3686-3748, 3771-3969,
    4051-4108; Logic, "The row y 2899 and the thin metal"). For: both ends are real contacts on
    pads and nothing between has a pad or a widening; the pad (4103,2899) has no other metal, and
    every known end of its row is a gate (`tl2`), so the row's driver must arrive by this metal;
    the boxes' interiors under the metal are red over green in the clean shot (194-207/172-174/
    132-138 at (4103,2989), (4101,3414), (4101,3720)) where this metal's two real contact holes
    are green over red with low blue (169/169/98, 158/172/102), and in the chip-2 stripped shot
    they look like the boxes at (4097,4241) and (4097,4417) that no metal crosses (review 13:
    `mosA.png`, `mosB.png`, `b3400.png`, `b3719.png`); for two of the boxes a contact would make
    a gate constant (E1's: latch B's enable NOR(`rst_ck`, `ck_out`) with `rst_ck` = NOT
    `ck_out`; `rcs_in1`'s: `tl3_e4243` = NOR(`rcs_mv`, `rst_ck`) with `rst_ck` = NOT `rcs_mv`);
    the dark stretches are trap 22's pass-over, as on the
    other thin metal (Ambiguity 11). Against: **`rst_ck`'s source is not traced** (in the full extraction it is
    only ever a gate, eleven loads), so logic does not exclude that one of the other four units
    drives it through a contact here (`rcs_mu`'s inverter, `tl3_e3550`'s NOR, the inverter
    `tl3_e3712`, `rcs_mn3852`): the no-contact reading rests on the two stripped shots. The
    most contact-like spot is (4103,4075), on `rcs_in1`'s box: as bright in chip 2 as a real
    centre (187/181/85), not in chip 1 (152/135/49), and red equal to green in the clean shot
    (172/172/132; the holes have blue 98-102). The metal shots show nothing of the metal for
    40-55 px over each box, and over y 3826-3969 it is at bare ground's brightness (the clean
    shot's protected strip and the line's colour at 5x are what show it there); four of the
    boxes have a small bright spot (Ambiguity 12). What it gives: the wire `tl1` called w3594 = `rst_ck` (the
    enable of `tl1`'s two latches, an input of `rcs_a2`, gate 1 of NOR 1). What would settle it:
    a third chip's metal shot; the source of `rst_ck` (if it is found driving a clock-like enable,
    the reading fits); the simulation.

14. **Pad A's contact (3973,6329), on the row y 6327 of `r3_hi_zero`.** Working assumption: a
    contact (drawn firm). In the chip-2 metal shot the centre is dim, 5-8 of 16 (80-140) inside a
    ring of 2-3, where the other pads of this piece have B-D; in chip 1 it is B-D, x 3969-3975,
    y 6326-6329, and the clean shot has a hole x 3969-3981, y 6326-6335 (`textmap.py 3948 6296
    4002 6548 3`). The metal that leaves the pad south is plain in both chips, and a metal that
    ends on a pad makes contact there (trap 14). If it were not a contact, the row of
    `r3_hi_zero` would end on nothing and `ur`'s pad (3968,6410) would be fed from pad A's metal
    alone. Pad (3607,5938) is a milder case of the same (chip 2's centre 9-B).

15. **Run 13: what is not seen at the five ties drawn firm** (Logic, "The west column's load ties"). (a) Poly
    through each box's top band, as at every tie box. (b) At `tl1_ub`'s box the join to the node's strip is one
    dark band 10 px wide (x 3735-3745 at latch A): read as the window's edge inside one diffusion because a single
    outline is as wide and field would need a second edge; the band itself shows no diffusion colour in the two
    metal shots. (c) A reddish patch at that box's south-east corner, about (3736-3744, 3508-3516) and
    (3737-3745, 5114-5122) ((3740,3513) 91/64/55, 45/39/27, 156/100/92): not identified; it lies between the box,
    the strip and the node box, all one net as drawn. (d) At `tl1_ua`'s box, what the bar y 3394-3398 and the
    lower cell are (read as the poly's end over the box and the box's uncovered part: `tl2`, Ambiguity 25).
    Ambiguity 1 above is answered by this run.

16. **E1's box in the clean shot** (run 21, piece `oe1`). On the row of the node's strip (y 3000) the clean shot
    has 10 px of dark (48-68, x 4076-4085) between the strip and the box, as dark as a field edge of that shot
    (46-53), where the same shot has a line of 4 px and a rising cell (76-128) at the south inverter's box, the
    same build 2,213 px south. The other four shots show line, cell, line at E1 as at that control, each value
    lighter than the control's (Logic, "The output boxes ... (run 21)"), among them chip 1's own metal shot and
    its other stripped shot. Working assumption: the box is open to the strip (drawn firm, as before); the clean
    shot is in the open there and is not followed (as at e3, run 20). What rests on it: nothing but the stub;
    the box holds no wire, so `tl3_w3373` = NOT `ck_out` does not pass through this join (it would matter only
    if the thin metal made contact on the box: AMB-033). What would settle it: a third chip's stripped shot.
17. **A round dim spot at (4018,3305) on the east VSS rail** (run 22, piece `er`). Both metal shots have it at the
    same place (chip 2 red 80-125 over x 4012-4027, y 3297-3312; chip 1 105-132 over x 4015-4021, y 3303-3312;
    190-240 around), on the rail over field, 12 px north of `tla`'s box. No stripped shot has anything under it:
    no box, no poly, no hole (Logic, "The east VSS rail end to end (run 22)"). Readings: a mark in the metal alone
    (a pit or a thin place), or a cut over field that reaches nothing. Working assumption: it joins nothing;
    nothing is drawn. Either reading leaves every connection as it is: under the spot there is nothing to join.
    What would settle what it is: a photo of a third chip's metal, or the same spot on other rails of this build.

## Review

**Round 1, full review of latch A** (2026-11-17 17:05 -0600, a fresh Fable 5.2 agent, 52 tool
uses, images in `cache/scratch/tl3/review-1/`; commit reviewed 19e1cd2). Told to suspect: a
cell copy differing from its master by one contact, box or poly end (the inverter's
pull-down, both third pull-downs); the three rows passing under the metal x 3540 and that
metal's three pads; the stub reading of `tl3_w3550`; the contacts (3670,3685) and
(3846,3477); the ports at x 3533; the rail link. It checked: `cellcheck` on the clean and
metal shots and master-against-copy mosaics at 4x in the chip-2 stripped shot; the
inverter's pull-down, both third gates and the stub with row and column profiles
(`tools/px.py`) and 4x views; the rows under x 3540 and the three pads with text maps; the
three ports at the boundary in both stripped shots; both thin metals (contacts real, none
between; the dark stretches of x 3605 over the two buried boxes are pass-overs); the rail
link with `follow.py` and a 2x view.

Findings, all geometry only, each checked by the tracer:

1. The lower VCC box is one box y 3363-3577 with one long contact ring y 3372-3504, where
   the cell's two pieces span y 3397-3520 and the contact was 24x44 at (3846,3477).
   Confirmed (`tools/t.sh tl3 px.py col 3846 3350 3592 8 acid1b,metal`: clean shot tan from
   y 3366 to 3566). Fixed: `D 3819,3363:3879,3572`, `C 3846,3438 s=24x120`. Still VCC.
2. The VSS contact's ring is centred nearer (3662,3680) than (3670,3685). Fixed.
3. In the cell `tl1_ua` (here): the third gate's west end is at x ~3638 against 3647 drawn,
   and its arm turning south is about x 3710-3737 wide against 13 px drawn. Not changed:
   the cell is `tl1`'s; passed on in the handoff.
4. The data row's corner north straddles x 3533 (x 3510-3535). The port stands.
5. North of the link the west rail continues as wider metal (x ~3648-3762 above y 2598):
   not drawn. Added to Not done.

Not checked by it: the two plate ties (AMB-026; in passing its `mid3.png` shows heavy boxes
at (3722-3745, 3372-3395) and (3716-3738, 3490-3512), which fits the drawn reading); the
masters; the rail outside y 3200-3725.

    tools/t.sh tl3 sameconn.py 19e1cd2             -> connections identical
    .venv/bin/python tools/sameconn.py 19e1cd2     -> connections identical

Round 1: no findings that change a connection.

**Round 1, full review of the three NOR units** (second piece; 2026-11-17 17:27 -0600, a
fresh Fable 5.2 agent, 19 images in `cache/scratch/tl3/review-2/`; commit reviewed f6d3984).
Told to suspect: a copy differing from the master by one contact, box, arm or poly end;
NOR 4's top arm and the box it lands on; the pad (3540,4590), its L poly and the gaps to the
pad and metal below; the six rows under the metal x 3540 and at x 3533; the load strip's
width and the tie; the contacts (3540,4068), (3540,4912). It checked: the three copies by
overlay in `acid`, `acid1b` and `metal` at 3.3-3.4x; all four arms onto their VSS boxes at 5x
in four shots, with the box 3640-3694 x 4608-4653's contact ring at (3662,4633); that
nothing joins NOR 1's box to NOR 2's strip under the rail (y 3894-3926 is field by profile;
`railprof.py` wrongly reports diffusion to y 3905 there); the five pad contacts with text
maps; the metal x 3540 continuous from y 3803 to 4598 with no contact at the rows it
crosses nor at a blemish (3540,4285); no metal at x 3540 between y 4598 and 4712 and field
between the L and the pad at y 4692-4697 (6x); the ports (rows 3722, 3765, 3939, 4763 run
on west past x 3440; 3896 and 3982 end on pads at x 3497); the extraction.

Findings, all geometry only, each checked by the tracer against `n1_e.png`, `n34_rows.png`
and `n34_mov.png`:

1. The load strip under the plate is about y 3758-3790 (30 px) in all three units, drawn 24.
   Fixed in the cell: `D 3747,3760:3827,3789`.
2. The contact (3540,3803)'s bright centre is at about (3541,3810). Fixed: `C 3541,3808`.
3. The L's vertical poly is x 3533-3560, drawn to 3555. Fixed.
4. The VCC diffusion at NOR 1 runs on south to about y 3880 with a second contact near
   (3845,3840); NOR 4's runs about y 4700-4810 with more pits. All VCC. Not drawn (not
   checked by the tracer): Not done.

Not checked by it: the `cellcheck` tint images; the west rail at y 4050-4650 beyond a 1.6x
view (continuous in both metal shots) and y 2622-3680; features at x 3870-3885 and the row
at y ~4825-4850, which belong to units not drawn.

    tools/t.sh tl3 sameconn.py f6d3984             -> connections identical
    .venv/bin/python tools/sameconn.py f6d3984     -> connections identical

Round 1: no findings that change a connection.

**Round 1, full review of the pair, the inverter and NOR 3** (2026-11-17 18:04 -0600, a fresh
Fable 5.2 agent, 78 tool uses, 21 images in `cache/scratch/tl3/review-3/`; commit reviewed
b5bd64c). Told to suspect: the join at the vertical poly's bottom end and its top end; the
poly from the pad (3540,4068) to the upper node's box; the column's join to the rail's VSS
box and the link y 4296-4320; which areas east of the rail are diffusion; whether the lower
node or plate B goes anywhere else; contacts where the metal x 3540 crosses the rows
((3542,4286) above all); the inverter's node against the VSS box above it, its gate across the
rail, its tab; NOR 3 by overlay and the box its top arm lands on; anything left out in
x 3533-3885, y 4040-4660. It checked each at 4x to 6.5x in two or more shots with row
profiles and text maps; `cellcheck` and master-against-copy mosaics for NOR 3; `follow.py`
on the strap; `opendiff.py` (no large open diffusion).

The join (Ambiguity 3) stays unproven: no shot shows a gap and none shows the poly passing
through the box's ring. The reviewer adds, for the join (`px.py` rows 4165-4198, `j_bot.png`
6.5x): above y 4178 the poly's east edge is a dark line at x 3712-3715 in both metal shots
and the chip-2 stripped shot, and at y 4183-4193 those samples are poly-bright in all three,
so the poly steps east at the arm's level; its bottom edge at y 4200 is in line with the
arm's; and the dark band to the box's interior is 12 px with no tan strip in it, where the
upper box (row 4138) has a tan strip between poly and ring.

Findings, all geometry only, each checked by the tracer (`px.py row 4135`, `row 4160`, pt
(3700,4308)):

1. The vertical poly's east edge is about x 3712 (drawn 3710). Fixed (and the arm's box and
   diffusion start at x 3716, so the join still rests on the `?P` alone).
2. The link strip is y 4302-4318 at x 3700 (drawn 4296-4320). Fixed.
3. The VSS box's east edge is about x 3678 at y 4160 (drawn 3688). Fixed; its upper part still
   reaches the poly.

Found correct: the vertical poly's top (a rounded cap at y 4094, a green rim between it and
the strip, no contact on the poly); the pad (3540,4068) and its poly into the node's box; no
contact at any of the seven crossings of the metal x 3540 ((3542,4286) and (3545,4548) are
blemishes of chip 2); the column and the VSS box are one outline (the weak line is the rail's
margin); the boxes east of the rail are diffusion, with diffusion east of the channel; the
link; the third gate across the whole box; nothing leaves the lower node's box; the strap
(no contact on plate B); three VCC contacts; the inverter (field y 4352-4376 above its node,
gate across the rail's diffusion, tab as the NOR cell's); NOR 3 (1.7 % and 3.5 % bad blocks,
top arm on a contacted VSS box). Not checked: whether any buried contact box ties (all read
from outlines); the rows west of x 3521; the plates east of the VCC rail at (3882-3940,
4215-4310), which are the east column's.

`tools/t.sh tl3 sameconn.py b5bd64c`: `connections identical`.
`.venv/bin/python tools/sameconn.py b5bd64c`: `connections identical`.

Round 1: no findings that change a connection.

**Round 1, full review of latch B** (2026-11-17 18:21 -0600, a fresh Fable 5.2 agent, 52 tool
uses, 20 images in `cache/scratch/tl3/review-4/`; commit reviewed 794186a). Told to suspect: a
cell copy differing from its master by one contact, box or poly end (the inverter's
pull-down, both third pull-downs, the buried boxes, the thin metal x 3605 and `follow.py`'s
contact candidates on it); whether the metals on x 3540 around y 4920-4972 are two; the
enable metal's three pads and any further contact on it; the data row and the pad (3540,4912)
against the enable pad 13 px below; the VCC box and contact, the VSS box below the stack, the
rail contacts; the stub reading of `tl3_w5156`; anything left out in x 3533-3885,
y 4818-5310. It checked with master-against-copy mosaics (2.1x) and 4x slabs in the clean and
chip-2 stripped shots, text maps and profiles at each pad and crossing, and 4x to 5.3x views
in two to four shots.

Findings, all geometry only or omissions, each checked by the tracer:

1. A box under the VCC rail, x 3825-3872, y 5192-5258, with a metal contact near (3845,5222),
   is not drawn. A strip leaves it east under a plate east of the rail: the VCC end of an
   east-column load; nothing goes west from it. Added to Not done.
2. The VCC contact (3847,5030), drawn 24x36, is one long ring y ~5025-5108 (the tracer's own
   `textmap.py 3826 4996 3870 5050 3` has the ring from y 5017 on). Fixed: `C 3847,5066 s=24x84`.
3. The stub of `tl3_w5156` is drawn from x 3582 (the cell's); the poly ends at the box's
   outline, x ~3590-3597. The stub reading is right. Not changed (`tl1`'s cell).
4. The cell's inverter gate is drawn x 3693-3705; the salmon runs x 3696-3706. The channel is
   there (`px.py col 3700`). Not changed (`tl1`'s cell); passed on in the handoff.
5. The VSS contact's ring is centred nearer (3663,5277) than (3662,5284). Fixed.

Found correct: two metals on x 3541 (no metal at y 4940-4962; the pads (3540,4912) and
(3541,4980) are separate polys with field between); the data row one poly with the pad
(3540,4912); the enable metal's three contacts and no others, nothing at the crossings y 5025
and 5112, both rows on west past x 3533; the thin metal x 3605 (contacts only at (3604,4839)
and (3597,5245); over the two buried boxes it has no hole, as in the master); the thin metal
x 3784 (two contacts); a field gap between gate 2's east end and the third pull-down band;
the upper third gate one poly with the lower plate's top bar; the rail contacts and boxes; the
rail to y 5325; the copies against the masters. Not checked: the plates' ties (AMB-026);
x 3533-3575, y 4818-4895 by image; a green strip at x 3881-3885, y 4867-4920 on the east edge.

`tools/t.sh tl3 sameconn.py 6f72ec6`: `connections identical`.
`.venv/bin/python tools/sameconn.py 6f72ec6`: `connections identical`.

Round 1: no findings that change a connection.

**Round 1, full review of the two east NOR units and their wiring** (2026-11-18 07:55 -0600, a fresh
Fable 5.2 agent, 52 tool uses, images in `cache/scratch/tl3/review-5/`; commit reviewed
fe3aa04). Told to suspect: whether track A is one metal and the metal x 4148 below it a
separate one; the L-shaped metal's join to the pad (4148,4200); every claimed contact and
every crossing without one; the long row y 5318-5342 for a break or a contact; the two cell
copies (gates, arms, the output box, the load under the rail and the thin metal x 3948-3962,
the tab); further connections of the outputs and gates; anything left out at x 4045-4250,
y 4130-4360 and 4960-5350. It checked with profiles, text maps and the follower, and 4x-6x
views in two or more shots.

Findings:

1. **Changes a connection.** `rst_ck` does not end at the pad (4147,5005): a metal arm goes
   on west and south to a contact (4104,5633) (above, in the wiring table). Confirmed by the
   tracer (`arm1.png`, `arm_s.png`; the contact's hole in `textmap.py 4084 5612 4130 5656 3`).
   Fixed: the metal, the pad, the contact and the start of the pad's poly are drawn. No
   equation of the package changes; the net gains a sixth pad. The reviewer left one point to
   the tracer: the boxed poly end at 4088-4112 x 5188-5216 under this metal. Read as a
   pass-over (no hole: profiles above), recorded as an assumption.
2. Geometry only: e3's bottom arm is at y ~4303-4316 (drawn 4296-4310). Fixed in the cell.

Found correct: track A one metal from (4148,4200) to (4147,5005) (the dark bands are 8-10 px
edge bars); the pad (4148,4200) is mid-metal and the L continuous with it, no contact along
the L; all nine contacts (ring, bright centre in both metal shots, green hole); no metal at
y 5010-5060, so the metal x 4148 is separate; no hole under track A, `rcs_mv` or the metal
x 4148 except at the pads; e3's output and gate 2 cross the tracks without contact; the row
y 5318-5342 one poly from x 3560 to 4132 with no hole under any metal; both cell copies at 4x
(the thin metal x 3948-3962 passes the load strip and tail without contact). Not checked:
north of y 4106; e5's gate 2 row inside the gaps between the tracks in the chip-2 stripped
shot; the loads' VCC end beyond x 3877; whether the long row gates anything.

Round 1: one finding that changes a connection, fixed.

**Round 2, fix check** (2026-11-18 07:59 -0600, a fresh Fable 5.2 agent, images in
`cache/scratch/tl3/review-6/`; changes since fe3aa04). Told what changed and to test: the
arm's join to the pad (4147,5005) and its continuity to (4104,5633); a contact anywhere on the
way (the node box at y 5050-5083, the boxed poly end at y 5188-5216, each row crossed); its
separation from the metal x 4142-4155; the south contact and where its poly leaves; anything
disturbed. It found the arm right (9 px of dark at the join against 15 px of ring where track
A arrives; the same streak between every dark bar in both metal shots), no contact on the way
(clean shot green only at the south pad; the two boxes read alike, tan centres 177/165/126 and
185/164/139 with metal centre R ~118, against 162/178/105 and R 208 at the real contact), bare
ground between the two metals on every row sampled, the contact (4104,5633) real with its poly
leaving east only, no metal south of y ~5650, and the bottom arm right (y 4303-4317).

Two notes, geometry only: the VSS box below the unit clipped gate 2 by 2x1 px (two sliver
warnings): fixed, box top at y 4301. The arm peaks at x ~4111 for y 5010-5130, drawn
4100-4112: not changed (same ends).

`tools/t.sh tl3 sameconn.py 945a512`: `connections identical`.
`.venv/bin/python tools/sameconn.py 945a512`: `connections identical`.

Round 2: no findings that change a connection.

**Round 1, full review of latch C and its wiring** (2026-11-18 15:25 +0000, a fresh Fable 5.2 agent, 89 tool
uses, images in `cache/scratch/tl3/review-7/`; commit reviewed b5c7392). Told to suspect: the
uncertain contact (3955,4541); anything in which the mirrored copy differs from its master (the
vertical inverter gate, the three buried boxes, the stub on the upper node's box, both third
pull-downs, the gap between gate 2's west end and the third gate's band); the stack's and the
strip's join to the VSS box below; the thin metal x 4077-4089 between its pads; the clear's
metal (its separation from `rcs_mv`'s pad, other contacts on the way south, the corner); the
output metal's ends; every row under a track; the contacts placed from text maps; anything left
out in x 3870-4250, y 4514-4970. It checked with text maps, profiles and the follower, a mirror
comparison with the master, and 2.7x-7x views in two or more shots.

Findings, each checked by the tracer:

1. **Changes a connection.** The `?C` at (3955,4541) is most likely a pass-over: the thin metal
   x 3948-3962 has two real end contacts on pads, (3930,3616) and (3953,5459), neither on latch
   C; the clean shot's pale patch is a band the box's full width, as under thin W in the
   master. Checked (`textmap.py 3906 3590 3972 3640 3`, `3920 5436 3980 5480 3`: both end
   contacts with ring, bright centre and green hole; `px.py row 4366 2684 2722 3`, `row 3758`:
   the master's band). The spot itself stays ambiguous (round bright centre at full
   brightness), so this is the better working assumption, not a proof: Ambiguity 6. Fixed: the
   `?C` and the alias of the thin metal's label onto `tl3_e4537` removed; the thin metal is a net of its own (`tl3_e3550` since the refresh of 2026-11-30).
2. **Left out** (a contact and two ports: counted as changing a connection). A pad with a
   contact (4233,4915) on the track x 4236, its poly east across x 4250 and a metal south from
   it. Confirmed (`textmap.py 4204 4868 4264 4940 3`: ring, bright centre, hole at (4234,4918);
   bare ground between it and the output pad) and followed: the metal runs to y 5766 and east
   out of the strip, no other contact. Drawn as `rcs_mv`.

Found correct: the three equations; the vertical inverter gate (joined to the data row, channel
y 4580-4608); the stub (ends at x ~4122, ground at x 4129-4135 in both metal shots); gate 2
and the third gate's band two polys (ground at x 3978-3987); the strip y 4956-4970 and the
stack onto the VSS box; the VSS arm; the upper third gate's turn south; pad, stem and band of
the lower third gate; all pads' contacts; no contact under any track on the five rows; the
data row, the row y 4496-4510 and `rcs_mv`'s poly across x 4250; the clear's metal (bare ground
at y 4767-4785 in both chips, one contact (4192,5373), a simple corner); the output metal (bare
ground north of y 4440); the mirror comparison. Not checked: the continuity of the thin metal
x 4077-4089 over the two boxes (dim in both shots at y 4706-4739 and 4835-4870, no bright
centre and no hole there); the two load ties (`?`); the north unit's plate tie; the VCC contact
(3846,4772) beyond a 2.7x view.

`tools/t.sh tl3 sameconn.py b5c7392` after the fixes: `CONNECTIONS DIFFER`, the intended ones
(`tl3_e3550` apart from `tl3_e4537`; the new net `rcs_mv`).

Round 1: two findings that change a connection, fixed.

**Round 2, fix check** (2026-11-18 15:34 +0000, a fresh Fable 5.2 agent, 8 images in
`cache/scratch/tl3/review-8/`; changes since b5c7392). Told what changed and to test: its own
judgement of the spot (3955,4541) against real contacts of thin metals on pads, the master's
box under thin W and a certain pass-over; `rcs_mv`'s pad, its separation from the output pad,
the metal's whole run south, the corner, where the pad's poly leaves; anything disturbed; both
`sameconn.py` runs. It found both changes right. The spot: the metal shots do not decide it (a
centre at full brightness, but between two straight bars along the poly row's edges, not in a
round ring, and the metal keeps its 13 px width); in the clean shot a grey band 4 px high
(y 4540-4543) across the box, red minus green 0-6, no pits, as in the master's boxes (-3..10 and
5-20), where real contact holes are round, about 8 px, red minus green -5..-16: a pass-over.
`rcs_mv`: the pad closed west, north and south, its poly on east past x 4250 along
y 4903-4928; bare ground y 4862-4898 between it and the output pad in both metal shots and no
poly there in either stripped shot; uniform poly, no hole and no widening at every row the
metal crosses (4x views of y 5040-5680); a plain corner. Not checked: that a contact would
short two outputs (it rests on the undrawn end pads; (3930,3616) confirmed as a contact).
`tools/t.sh tl3 sameconn.py b5c7392` and `.venv/bin/python tools/sameconn.py b5c7392` show only
the intended differences (`tl3_e3550` apart from `tl3_e4537`; the new net `rcs_mv`).

Round 2: no findings.

**Round 1, full review of the three units under the east rail** (pieces A y 4345-4514, B
y 3450-3660, C y 3655-3845; 2026-11-18 16:39 +0000, a fresh Fable 5.2 agent, 90 tool uses, 19 images in
`cache/scratch/tl3/review-9/`; commit reviewed 5629748). Told to suspect: A's `?D` link, the pad
(4193,4420) and its track, whether the strip in the gap is diffusion or a vertical poly, the
column's join to the VSS box above; B's diffusion east of the rail under both rows, the stub,
the thin metal x 4099-4111 over the box, the two pads, the plate's foot pad; C's pad poly into
the row, a second transistor east of the rail, the C-shaped poly (one line? touching the gate
row? through the box? across the column?), the column's joins, the thin metal over the box and
the band; the supply contacts; anything left out in x 3870-4215, y 3440-3850 and y 4340-4520.
It checked with profiles, text maps, the follower and `opendiff.py`, and 4x-5x views.

Findings, each checked by the tracer, all geometry only:

1. B's tail was drawn `?D 3954,3508:3972,3540`; the diffusion is at x ~3967-3983 from the strip
   up to y ~3485, with field at (3958-3964, 3520). Confirmed (`px.py col 3977 3476 3548 6`).
   Fixed: `D 3966,3486:3984,3540`; the tie still rests on the `?P` and `?B`.
2. C's pad poly was drawn 12 px wide; it is x ~4144-4164. Confirmed (`px.py row 3635 4132 4172
   4`). Fixed.
3. A gap in the notes: the thin metal x 4099-4111 over C's box (a bright centre at (4101,3719)
   in 50 px of dark, clean shot tan): a pass-over, now written under the inverter.

Found correct: A: two gates across the column with channel to x ~4077, the column continuous
to both VSS contacts, no contact under either track on the three rows, the pad (4193,4420) a
contact on a track that runs y 4112-4748, the gap strip and its tail diffusion, **the `?D` link
supported** (the column's edge line at x 4080 is absent at y 4416-4426 in three shots,
`a_link.png`; left `?` here). B: channel to x ~4077 under both rows, both pads contacts, the
box a stub ending x ~4121, the thin metal over it a pass-over, plate, neck and foot pad one
poly with the thin metal's north end on it. C: the pad's poly turns into the row as an L; 10 px
of bare ground between the row and the C-shape's top band in three shots; field east of the
rail above the row and under the rail between node and VSS box; the C-shape one poly, its
bottom band ending at x ~4051 and gating the column between the arm and `tla`'s node; the
contacts. Nothing left out in either window. Not checked: the three load ties (unresolved at
5x); the continuity of the thin metals x 3948-3962 and x 4099-4111; `r9m`'s stub at y 3376.

    tools/t.sh tl3 sameconn.py 5629748             -> connections identical
    .venv/bin/python tools/sameconn.py 5629748     -> connections identical

Round 1: no findings that change a connection.

**Round 1, full review of run 8's three pieces** (A the inverter at y 5180-5300, B the top unit
E1, C the load of `rcs_mn3852`'s unit; 2026-11-18 17:51 +0000, a fresh Fable 5.2 agent, 84 tool uses, 19 images
in `cache/scratch/tl3/review-10/`; commit reviewed 9754c80). Told to suspect: A: the thin metal
over the box at (4101,5202), the box's join of node and row, field or diffusion east of the
rail below the gate, the strip through the gap, contacts under the tracks; B: anything leaving
the box at (4076-4114, 2972-3010), the row y 2956-2973 under both rails and its joins to the
plate and the pad, the VCC rail over the contact; C: what the strip touches under the VSS rail,
the VCC box as one diffusion, the join onto `tla`'s node box; all: widths (a second patch
beyond the rail), contacts, anything left out. It used profiles, text maps, the follower,
`opendiff.py`, `unsure.py` and 4x-5x views.

Findings, each checked by the tracer:

1. **Changes a connection. Confirmed.** Piece C leaves out a diffusion branch of the node: from
   the load strip south under the thin metal (x ~3952-3968, y 3863-3982), east as a band
   y 3966-3984 under the VSS rail, onto the diffusion below `tla`'s gate `rcs_mu`; and `tla`'s
   column from there down to `rcs_in1`'s node is field at y 3988-4052. Checked: `px.py col 3962
   3832 3996 4`, `row 3976 3940 4096 4`, `col 4070 3944 4112 4`, `textmap.py 3940 3934 4124 4064
   4 --acid`, `fx_a.png`, `fx_mu.png`, `fx_ov.png` (Logic, "The third pull-down"). Fixed in two
   commits: `trace/tla.txt`'s column split (e22fb03), the branch drawn here. Result:
   `rcs_mn3852` = NOR(`rcs_in1`, `rcs_mu`, `tl3_e3712`), `rcs_in1` = NOT `rcs_mv`.
2. Geometry only. Confirmed. B's strip in the open is y ~2989-3010 (drawn 2984-3008): `px.py col
   3978 2974 3018 3`, `col 3910 2974 3018 3`. Fixed: y 2988-3010.

Found correct: A: no contact at (4101,5202) (a 9 px half-bright spot, no hole, no widening,
against the real contact (4104,5633)); the row y 5190-5205 ends in the box; both rows pass every
track and the thin metal without hole or ring; field east of the rail below the gate (clean
shot as field; the chip-2 stripped shot slightly redder, 8-13 against 2 for field and 24 for
diffusion); the strip continuous through the gap with no poly across; channel x 4010-4056; the
two pads in `tl4`'s strip are real contacts and the follower joins them (text only). B: no
hole at the box in either stripped shot, nothing leaves it, a field band y 3008-3017 between
it and the gate row; the row y 2956-2973 one poly from pad to plate under both rails; plate and
row one poly; the VCC rail continuous y 2924-3048; field east of the rail; the gate row on past
x 4250. C: the VCC box one diffusion y 3757-3866 with a real contact (3846,3838); the strip
under the rail y 3845-3865 with field above and below; the join at x 4048-4058 a single line
in each shot; no thin-metal contact at the tie box. Overlays fit; no open diffusion left out
in the three rectangles. Not checked: the three ties (uncertain; all three equations depend on
them); the thin metal x 3948-3962 beyond these crossings; the inside of gate mu's transistor.

    .venv/bin/python tools/sameconn.py 9754c80     -> CONNECTIONS DIFFER (6 differences): the transistor
        under gate rcs_mu moves from rcs_in1 to rcs_mn3852, and the two equations change as above

Round 1: one finding that changes a connection, fixed; one geometry finding, fixed.

**Round 2, fix check** (2026-11-18 18:07 +0000, a fresh Fable 5.2 agent, images in
`cache/scratch/tl3/review-11/`; changes since 9754c80 in `trace/tl3.txt` and the split line of
`trace/tla.txt`). Told what the three changes were for and to be hard on the first: the stripe's
continuity with the load strip and the band, the band as diffusion (not poly) and unbroken to
east of the rail, whether x 4055-4090, y 3990-4060 is field or a colourless diffusion wire,
what is left on `rcs_in1`'s node, whether the transistor under gate `rcs_mu` is there.

It found the three fixes right as drawn: the stripe x 3954-3970 protected tan with edges at
x 3953 and 3971 and no edge across at y 3864 or y 3966 in any shot, ending at y 3984; the band
diffusion and not poly (185/173/128 against gate mv under the same rail, 240/176/130), both its
edge lines unbroken from the stripe to east of the rail, the dark bar at x 3976 the gap's
artefact (the same on the load strip at y 3850, absent in both metal shots), no gate across
it, field between it and the VSS box above and everything below; x 4055-4090, y 3990-4060
field (flat in four shots, no inner edges, edge lines across at y 3986 and y 4064); no contact
of either thin metal onto the node; findings 2 and 3 as drawn. `sameconn.py 9754c80`, the
package alone and every file: only the intended differences.

No finding on the changes. Two observations on `tla`'s older geometry, not checked by me and
passed on in the handoff (same nets either way; `trace/tla.txt` is not changed for them):
gate `rcs_mu`'s channel is x ~4072-4108, not 4052-4110, and the piece below it an L; the
pull-down of `rcs_in1` under gate `rcs_mv` is under the rail, and east of the rail below that
gate reads field, so `D 4052,4066:4090,4135` should stop at y ~4096.

Round 2: no findings.

### Run 9: the foot's rows and the thin metal x 3948-3962 (one review for both pieces)

**Round 1 (full review), 2026-11-18 19:48 +0000**, a fresh agent on Claude Fable 5.2, commit before the
round 2e448e2, 25 images in `cache/scratch/tl3/review-12/`. Pieces: F (the foot, x 3533-4250,
y 5345-5660) and T (the thin metal x 3948-3962, y 3614-5468).

Told to suspect, piece F: a row broken or stepping a track under a rail or metal; the dark
stripe on row y 5371 at x 3881-3887; row y 5500 at x 3540-3556; poly between the two pads at
y 5458; whether row y 5371 ends on the pad (4192,5373); the dim spot (3955,5411-5417); the two
west metals' corners; the joins to `tl2`'s and `tl4`'s rows at x 3533 and x 4250; a tap under
a rail; metal north of the pad (4040,5458). Piece T: each `?M` stretch for a break or a
contact; the firm crossings ((3955,4541), y 3650, 3719, 4522, 4937); y 3864-3984 (one line or
two); how the metal leaves its north pad.

What it checked (4-6x views in the metal shots and the clean shot, `px.py`, `textmap.py`,
`follow.py`, `tl3_thin.py`, the full extraction, `unsure.py`) and found as drawn: every row one
poly at constant y, unbroken under every metal and both rails, uniform in height, no hole; the
stripe a margin line (`f_c5500.png` for row y 5500's west end, 6x); field between the pads and
no metal north of (4040,5458) (`f_pads.png`, 5x); row y 5371 ends on its pad (`f_east.png`);
the dim spot in chip 2 only; both corners are corners (`f_corners.png`); the joins at both
edges are the same polys (`f_west.png`, `f_east.png`, `f_tcwa.png`); no tap under either rail
(`f_westrail.png`, `f_vccrow.png`: dark blotches on the rails over rows y 5371 and 5458 in chip
2 only, no hole); the slots are field. Piece T: the north pad's metal leaves east then south
only (`t_north.png`); one line with no step and no second line over y 3864-3984 (161-229 in
chip 1 against 136-150 for bare ground); the 8-13 px bars need no `?M`; all six `?M` stretches
at 5-6x have no pad, no widening and no round hole with pits, each with a small bright spot
inside the box, like the reviewed pass-over at (4101,5200).

Findings, each checked by me:

1. `M 4037,5448 y5660` sits 4-5 px west of the metal, which is x 4036-4047. **Confirmed**
   (`px.py row 5565 4024 4054 3 metal,metal1`: metal 4036-4048 in both shots; I had read the
   columns of my text map one sample off). Geometry only: it overlapped the pad and contact
   either way. Fixed: `M 4042,5448 y5660 w=13`; the notes and `ports.d/tl3.txt` say x 4036-4048.
2. Ambiguity 11 named a greenish band in the clean shot only at y 4482-4487; the same
   east-west band lies under the line at y 4300-4306 (147/151/86 at x 3957), 3714-3723,
   3860-3866 and 3978-3982, each at the south edge of a diffusion feature and 16-40 px wide,
   wider than the metal: not contact holes. **Accepted** (notes only): it weakens the one
   point "against" in Ambiguity 11; added there.
3. (3955,4541) is the most contact-like spot on the line (full metal brightness in both
   chips, 219/194/98 and 236/193/82; clean shot 169/168/127; no pad, no pits; `t_4541.png`, 6x):
   Ambiguity 6 stands, and what `rcs_e4` rests on should name it. **Accepted** (notes only):
   added to the thin metal's section and to `notes/operation.md`.

It could not check: whether the metal is unbroken and without contact over the six boxes
(neither metal shot shows it: the `?M` stands); where the metal from (4040,5458) goes south
of y 5660; and the slots between the rows y 5543 and y 5585, which read 13-14 (red minus
green) in the chip-2 stripped shot against -1 to 6 in the slots further north, and khaki in
the clean shot. I measured them (`px.py pt 3750,5563 3910,5563 4000,5563 4070,5563 3750,5392
3910,5392 3750,5437 3950,5630 acid,acid1b,metal,metal1`): 8-25 in the stripped shot against 5-8
elsewhere; in the clean shot 95/90-95/53-57, darker than the other slots (132-137/118-121/83)
but not green (an open diffusion is 118/155/90 there); both metal shots as field
(155-160/130-135). The slot is 26 px high, the others 29-30, so the rows' rims fill it. Taken
as field; no poly crosses it, so it could not be a transistor either way.

Connections before and after the fix of finding 1:

    tools/t.sh tl3 sameconn.py 2e448e2             -> connections identical
    .venv/bin/python tools/sameconn.py 2e448e2     -> connections identical

Round 1: no findings that change a connection.

### Run 10: the row y 2899 and the thin metal x 4099-4111 north of track A

**Round 1 (full review), 2026-11-18 21:53 +0000**, a fresh agent on Claude Fable 5.2, commit before the
round d6e9b8a, 14 images in `cache/scratch/tl3/review-13/`. Piece N (x 3533-4130, y 2880-4108).

Told to suspect: a contact between the thin metal and one of the six boxes it crosses (the
bright spots at (4103,2986-2992), (4101,3410-3419), (4101,3716-3725), (4102,4072-4078)); a break
(a pad or widening; whether the line is there at all over y 3826-3969); the firm stretches (a
sideways step, another line); the pad (metal leaving another way, poly leaving north or east,
the row passing under it); the row (a break or tap under the two rails, the two dips, the join
at x 3533, a swap with the row y 2857).

What it checked and found as drawn. (a) No contact on any box: the spots are 6-8 px by 12-15,
on each box's floor; the metal shots alone do not settle it ((4103,4075) is as bright in chip 2
as a real centre), but in the clean shot every box interior is cream, red over green
(194-208/161-180/128-138), where the real holes at (4105,2899) and (4106,5633) are green over
red (155-160/169-173/102), and in the chip-2 stripped shot the boxes under the metal look like
the boxes at (4097,4241) and (4097,4417) that no metal crosses, while three real contacts
nearby show an olive patch in a salmon pad (`mosA.png`, `mosB.png`, 4x four shots; `b3400.png`
6x; `b3719.png` 5x). (b) No break: no pad or widening; over y 3826-3969 a 6-8 px strip at
x 4100-4104, metal-coloured in both chips (177/148/71, 171/170/62) between dark edges, and the
clean shot protected out to x ~4120 all the way (`dim.png`, 5x). (c) The firm stretches are
straight at x 4105 with row-edge bars only; `follow.py` finds no corner; its candidate at
(4101,3911) is a row-edge bar; it is the line that reaches (4105,4106). (d) The pad: ring and
centre in both metal shots, hole in the clean shot, metal south only, the row runs into it,
nothing leaves north or east (`pad.png`, 4x). (e) The row: one poly from x 3500 to the pad, at
`tl2`'s y, field between it and the row y 2857 throughout, salmon without a hole under both
rails (`wrail.png`, `erail.png`, 5x); two marks are dirt in one shot each; the VCC rail's top
is at y ~2912.

Findings: none. One remark, on marking only: the line is narrow and dim from y ~3783, where
the trace was firm to y 3828. **Accepted**: `tl3_thin.py 4095 4115 3750 3830 --thr 176 --min 3`
has three bars of 10-12 px there with one shot dark between them; the `?M` now starts at y 3771.
It could not check: the "no contact" reading has no electrical cross-check, because `rst_ck` is
only ever a gate in the extraction and its source is untraced, so a contact on one box would
make that unit the driver (taken into Ambiguity 13, with my own measurement of the same six
points: `px.py pt 4103,2989 4101,3414 4101,3720 4103,4075 4105,2900 4106,5633 4097,4241 4097,4417
acid1b,acid,metal,metal1`); the middle of the row (x 3710-3790, 3870-3985) was read from text
maps and 3x only.

Connections before and after the change of marking:

    tools/t.sh tl3 sameconn.py d6e9b8a             -> connections identical
    .venv/bin/python tools/sameconn.py d6e9b8a     -> connections identical

Round 1: no findings that change a connection.

### Run 11: south of the foot, y 5660-6350, and three corrections to `trace/ur.txt`

**Round 1 (full review), 2026-11-18 22:43 +0000**, a fresh agent on Claude Fable 5.2, commit before the
round 1ce8e16, 14 images in `cache/scratch/tl3/review-14/` (its report says 16). One piece: the
wiring of pieces S1-S5 (x 3533-4250, y 5660-6350) with the three lines of `trace/ur.txt` changed
in a1c5d8b (y 6330-6700).

Told to suspect: the cut of `ur`'s poly between the pads (3757,6410) and (3968,6410), decided
from text maps only; the bare stretch x 4004-4064 on the row y 6327; pad A's contact (dim centre
in chip 2) and the pad (3607,5938); the L3 metal from its pad to the step (a break, a contact on
a row, the diagonal, anything at x 3780); the gab metal's shift; the chip-2 blob on the VSS band
over the vertical poly; the specks on the rails; the 8 px between the horizontal metal and
`tla`'s row and the two corners; the pass-overs (x 4236 over the row y 5718, x 4042 over `tla`'s
row in particular); anything undrawn (the outlined areas, the strip y 6167-6182).

What it checked and found as drawn. (a) The cut: x 3780-3950, y 6400-6420 is bare ground in both
metal shots and both stripped shots, field under the L3 metal and the VSS leg; the poly reaches
the pad (3757,6410) from the west only; the pad (3968,6410)'s poly leaves east, unbroken to
x 4260 with no hole under the gab metal or the VCC leg; no metal between the pads (3968,6410) and
(3968,6520) (`U.png`, 4.4x four shots). (b) The gap between pad A and pad B is bare in all four
shots (`padAB.png`, 5.3x). (c) Pad A is a contact: bright centre in chip 1, green hole in the
clean shot, a pit in the chip-2 stripped shot; the pad (3607,5938) too (chip 2's centre is split
by a dark bar: `s2padw.png`); the other five pads have a bright centre in both chips and a hole.
(d) The L3 metal is one metal at x 3794-3808 from its pad to y ~6670 and a diagonal to x 3780, in
both chips, with no pad or hole on any row it crosses and nothing at x 3780 north of the step
(`l3run.png`, `l3step.png`); the gab metal shifts east at y ~6597-6606 in both chips
(`gabstep.png`). (e) The blob at (3808,6222) is in chip 2 only, over plain protected poly with no
hole and no pad (`s3poly.png`). (f) The rails' specks differ between the chips and the clean shot
under both Ls is field; `railprof.py` calls y 6091-6118 under the VCC rail "diffusion", which is
the grey-green centre band (the same colour at (3846,5800)), with no outline in either metal shot
(`Ls.png`). (g) The strip y 6167-6182 is bare in both chip-2 shots. (h) Field under the
horizontal metal y 5866-5882, no hole, corners as drawn (`s3corners.png`). (i) Pass-overs: x 4236,
4192, 4042, 3608 and both rails over the row y 5718; x 3608, 4042, 4192 and both rails over
`tla`'s row; x 3912 over the rows y 5936 and y 5979; the L3 metal and both legs over the row
y 6327: bright over the row, no hole. (j) S2's poly ends at the pad (3954,5938); the metal east is
unbroken (`follow.py`, 500 px) and separate from `amrw`'s. (k) Nothing undrawn (`sv.png`,
`sv2.png`; `opendiff.py`: none). (l) Extraction 2,342 nets, 4,200 transistors, 0 errors;
`unsure.py` lists none of the run's nets; `sameconn.py` on `ur`: connections identical.

Findings: none. One thing it saw outside this run's lines, geometry only, in `ur`: `sl_l3`'s
metal steps west at y ~6665-6700, not at y 6560 as drawn (`l3run.png`); not changed here (it is
in the handoff, with `ur`'s `vcc` line x 3630).

It could not check: where the pad (3968,6410)'s poly goes east of x 4260 (not drawn:
`r3_hi_zero`'s far end); `ur`'s cells south of y 6700; and a dark mark in the chip-2 metal shot
at (3536-3545, 5704-5716), beside S1's pad, which it judged from chip 1 and the clean shot only.
The last, checked after the round: `tools/t.sh tl3 px.py pt 3540,5710 3540,5760 3540,5680
acid,acid1b,metal,metal1`: chip-2 metal 52/34/15 at the mark against 152-158/128-131/77-87 beside
it, chip 1 the same at all three (138-142/114-129/77-80), the clean shot green open field
(123/158/82): dirt on chip 2, nothing drawn there.

Round 1: no findings.

### Run 12 (the rows y 2639, 2683, 2813, 2857)

**Round 1, full review, 2026-11-19 16:51 -0600** (fresh Fable reviewer; at commit 0889f34; eight images in
`cache/scratch/tl3/review-7/`). Told to suspect: that each row is one row under both rails (a step,
an end, another poly in line); a contact from the rails' link to the row y 2639; the east ends and
their two pads; contacts from the thin metals; the west ends; anything undrawn. Checked: the rows
under each rail at 4.5x in `acid1b`, `acid` and `metal1` (six in, six out, same y); the row y 2639
under the link at 3x in four shots with a profile every 10 px (uniform, no pad, ring or hole); the
open stretches at 3-5x; the west ends at 3x; the east ends at 5x in `metal` and `acid1b` and 3.6x
in `metal1` and `acid` (both pads are contacts, each with one metal, east and south as drawn; the
rows y 2639 and y 2813 run on without a pad); the thin metals by `tl5_tracks.py v` (no contact);
an all-package overlay at 1.7x (nothing undrawn). The thin metals here are at x 4147 and x 4190
(none at x 4103 north of the pad (4103,2899)). Not checked: other packages' geometry beyond
x 3533 and x 4262; `acid1`.

Round 1: no findings.

### Run 13 (the west column's load ties: pieces `tua`, `tub`, `tinv`)

**Round 15, full review** (2026-11-29 06:53 +0000; a fresh Claude Fable 5.2 agent, 53 tool uses, 9 images in
`cache/scratch/tl3/review-15/`; commit reviewed 19d8c3de). Pieces: `tua` and `tub` at latch A and latch B, `tinv`.
Told to suspect: at `tub`, whether the one dark band x 3735-3745 between the box and the node's strip hides field
(the box an island), what the reddish patch at the box's south-east corner is, and whether anything leaves the box
west or south; at `tua`, whether the strip is notched under the box (field in the lower cell) and whether the cell
east of the box is field; at `tinv`, whether the tongue is real, whether the plate's poly comes down into the box,
and whether the ground east of the box is field; the clean shot's inversion in this group (trap 28); whether any
`B` covers a real channel.

What it checked (text tools mostly, views at 4-8x in four shots, overlays of both latches and the inverter): an
independent control, the pilot cell's verified tie (tail x 14498-14522 into the box 14520-14550), which has the
same signature in all four shots (metal shot dark 51-56 over 11 px between tail and centre, the stripped shot a
shoulder and a line, the clean shot a bright tan band); at `tub`, the band reads 49-55 over 12.5 px in the metal
shot, tan 157-181 in the clean shot (which shows real field edges dark: the strip's west edge at x 3732, y 3526,
reads 35), and lies inside the strip's own footprint, so the box is no island; at `tua`, the two lines under the
centre are half-depth (70, 75 against 34-53) with the clean shot tan on the first, and the east cell is field in
three shots, closed off from the strip by a full edge; at `tinv`, the tail's east line is absent on the rows
y 4432-4440, one bottom line runs under tail and box, the ground east is field; latch B is latch A (correlation
0.96-0.99 in three shots at dy 1605); no `B` covers a channel. Could not check: poly through each box's top band
(visible in no shot); what the patch (3736-3744, 3508-3516) is (orange in the stripped shot, dark in chip 1's metal
shot; inside the strip's footprint). Not from this run: the cell's node box (3724-3757, 3523-3570) covers field at
x 3724-3734, y 3523-3542 (a cell master's geometry: handoff, R35(b)).

Findings, both geometry only, both confirmed by the tracer in the photos and fixed:

1. `tub`, both latches: a poly-coloured spot at the box's south-west corner, (3709-3719, 3506-3517) and
   (3710-3720, 5112-5123), undrawn (the tab ended at x 3717, y 3508). Confirmed (`px.py pt 3714,3511 3715,5117
   3706,3511 3707,5117 3714,3524 3715,5130 metal,metal1,acid --r 1`; `r13_mat.py acid rg 3704 3730 2 5106 5128 2`):
   orange to x 3710 and y 3517/5122, field west and south. Fixed: `P 3710,3504:3722,3517`, `P 3711,5110:3723,5123`,
   the boxes widened to `B 3708,3486:3737,3521` and `B 3709,5092:3738,5127`. It joins nothing: geometry only.
2. `tinv`: the outline under the box is 12 px thick (y 4443-4455, a second line at y 4454) against 7 px under the
   tail. Confirmed (`px.py col 3770 4440 4460 2 metal,metal1,acid` against `col 3746 4438 4456 2`). Fixed: the box
   drawn to the outer line, `B 3758,4421:3788,4455`. Field below: geometry only.

Proof that the fixes changed no connection (against the commit reviewed):

    tools/t.sh tl3 sameconn.py 19d8c3de                 ->  connections identical
    .venv/bin/python tools/sameconn.py 19d8c3de         ->  connections identical

Round 15: no findings that change a connection.

### Run 14 (the pair's join: piece `pj`)

**Round 16, full review** (2026-11-29 07:31 +0000; a fresh Claude Fable 5.2 agent, 36 tool uses, 6 images in
`cache/scratch/tl3/review-16/`: `a1.png`, `a3.png` four shots at 3.7x and 5.7x, `d1.png` overlay at 6.2x, `a2.png`,
`b1.png`, `c1.png`; commit reviewed b412274a). One piece, `pj`, x 3680-3770, y 4090-4250. Told to suspect: whether
the 12 px band between the foot and the box's centre hides field (two things, or one poly entering a buried
contact), with controls of its own choosing; whether the foot's widening is real in both chips; whether the centre
is a buried-contact centre and the arm enters the same box; whether the vertical poly is tied at its top end or
goes on anywhere; the clean shot's darkness over the group (trap 28); the diffusion edge at x ~3724.

What it checked (per-pixel means of rows and columns in all four aligned shots; views at 3.7x to 6.2x): the foot
is real in both chips (the poly's east edge line at x 3712-3715, 67-82 on y 4170-4180, is absent on y 4184-4196:
chip 2 138-163, chip 1 116-135 with green 73-91); the band has a poly-orange hue throughout (green over red
0.48-0.70 in chip 2, 0.39-0.64 in chip 1), like its control of a poly entering a box (the pad's poly into the box
(3582-3612, 4056-4092): 73 / 91 / 50 over 13 px, 0.54-0.62), where field in a narrow dark gap reads 0.87-1.04 (the
cap's top; the 6 px cell between the upper node's box and the gate row y 4101) and the upper box's free side has a
resolved 7 px cell; no room for a separate poly end (15 px needed, 12.5 there); the centre plain in chip 1
(140/125/71) and the arm's band of the same signature; the poly ends at y 4199-4201 across its width with field
below; no arm west at the foot or the cap (edge line x 3686-3688 in both metal shots), no box at the cap's top;
under the rail's edge the channel ends at y ~4155, poly over field from there to y 4196; the edge line x 3722-3726
(38 / 33) on y 4212-4226 with field west and diffusion east; the tie box open south (half-depth lines 64-95 against
16-47 for real edges on the same rows); no poly over diffusion outside a `B`; both equations FIRM; `sameconn.py
5d55cdee` identical.

Findings: none. One remark on the evidence, notes only: the band's width and shape do not by themselves show a
poly entering (the upper tie box's west side, x 3726-3737, y 4134-4143, where none enters, has the same shape);
hue and the missing cell do. Checked by the tracer (`r13_ring.py 3743 4138 30 26 4 4 1`; `px.py pt` and `px.py col
3705 4086 4110 2`: the numbers are in Logic) and taken into the Logic section as a correction. The trace is not
changed since the commit reviewed.

Could not check, by its own account: poly through the band itself (no shot resolves it; a field strip under about
3 px cannot be excluded by measurement); the clean shot at the junction (dark, not used); `tla`'s mirror copy (thin
metal over it: inconclusive); a grey-khaki patch under the rail at x 3668-3684, y 4098-4112, on the piece's west
edge (bounded by edge lines, separate from the cap, not classed); no control exists of a foreign poly end facing a
box less than 8 px away.

Round 16: no findings.

### Run 15 (latch C's two ties: pieces `cu`, `cl`)

**Round 17, full review** (2026-11-29 08:17 +0000; a fresh Claude Fable 5.2 agent, 43 tool uses, 7 images in
`cache/scratch/tl3/review-17/`: `cu_q1.png`, `cl_q1.png`, `au_q1.png`, `al_q1.png` four shots, `cu_ov.png`,
`cl_ov.png` overlays at 8x, `cu_ctx.png`; commit reviewed 5976f823). Two pieces: `cu`, x 3930-4000, y 4650-4720, and
`cl`, x 3934-4004, y 4760-4830. Told to suspect: at `cu`, whether the box's centre is joined to the node's strip south
of it or field lies between, all shots compared (chip 1's other stripped shot and chip 2's stripped shot named), with
controls of its own choosing; whether the bar's poly enters the box and the centre is a buried-contact centre; at
`cl`, whether the centre is joined to the node's column under the thin metal, what the bright column x 3956-3962
and the faint line x 3952-3954 are, whether the line x 3963-3967 is one edge or two; whether anything leaves east
under the rail or from the tab's corner, whether the south side is closed; at both, what the `B` rectangles cover
and whether the mirrored geometry sits on this copy's features; traps 2, 26, 27, 28. It was not told the tracer's
reading of chip 2's stripped shot. Budget given: about 20 images (two boxes of 25 px), not the template's 40.

What it checked (numbers from `px.py` and 2 px grids of all five shots; latch C against latch A, latch B and `tl1`'s
master, mirrored; views and overlays at 8x): `cu`'s entry band y 4672-4681 has the width and depth of the three
controls; its centre is plain, not open-poly colour, in both metal shots; south of it line, window band, dip and
strip, the line one of 6 px in chip 2's metal shot (0.37-0.44 of the centre; latches A and B 0.42-0.43) and a saddle
in the clean shot and `acid1` (0.64-0.77) with no pink; east the clean shot pink at x 3996-3999, y 4674-4692.
`cl`'s line x 3963-3967 in the clean shot is 121-124 over 5 px between 170 and 191 and brown, not pink, against its
own calibration under the same metal (field 186/117/120, diffusion 195/173/135, a closed box side 74-91 over 8 px):
one edge; the floor x 3956-3962 tan, the faint line a dip of 0.78; the two shots with fringes merge the line with the
metal's edge line and add nothing; the centre x 3969-3979, y 4799-4809 in the open in both metal shots; east pink at
x 3996-3999 for all of y 4776-4830, the VSS box from x 4004. Both `B` rectangles cover only the tab-over-diffusion
overlap, within 2-3 px of the outlines; this copy's features within 2-4 px of the mirror. Both equations FIRM;
`sameconn.py d5971f5c` identical.

Findings: none. Two remarks, neither a change to the trace:

1. `cu`, chip 2's stripped shot: it confirmed the dark bar (red 31-42 over 12 px at x 3956-3966, y 4691-4702, against
   2-6 px at 62-95 at five controls in the same shot: latch A, latch B, `tl1`'s master under W, and the ties of
   `tl3_enor`'s two copies under this same thin metal) and narrowed it: the bar's north edge is at y 4690-4691 under
   the thin metal's footprint and at y ~4695.5 in the open part of the same centre and in chip 2's metal shot at
   every x, so the extra 5 px follows the footprint, not the layout. Checked by the tracer (`r15_raw.py acid r 3956
   3976 2 4686 4704 1`: half depth at y 4690.5 down x 3958-3964, at y 4695.5 down x 3970-3974, lower edge y 4701-4702
   at both) and written into Ambiguity 7. Notes only.
2. `cl`, the south band: orange-dark y 4811-4821 from x 3972 to x 3990 in chip 2's metal shot, where the corner is
   drawn x 3976-3986; it joins nothing either way. Checked by the tracer (`px.py row 4815 3970 3994 2 metal,metal1
   --r 1`, green over red): orange at x 3972-3980 in both chips (0.44-0.68); x 3982-3986 plainer in chip 2 (0.78-0.83)
   and x 3984-3988 plain in chip 1 (0.89-0.93); x 3988-3992 orange-dark again in chip 2 (0.61-0.78), which is the
   rail's edge line there (chip 1 0.64 only at x 3992). Not confirmed as poly to x 3990: the corner stays as drawn,
   a stub over field between the two chips' readings. Geometry of a stub; no connection.

Could not check, by its own account: poly through either entry band (dark at every tie); `cl`'s centre colour in
the stripped shots; whether the plain area x 3972-3990, y 4822-4844 is field or part of the node (the same net
either way; the trace has `D 3943,4825:3976,4872` and `D 3957,4844:4009,4872` there); the `?M` pass-overs (not in
scope).

Round 17: no findings.

### Run 16 (the three rail inverters' ties: pieces `te1`, `ts`, `ti`)

**Round 18, full review** (2026-11-29 09:00 +0000; a fresh Claude Fable 5.2 agent, 58 tool uses, 9 images in
`cache/scratch/tl3/review-18/`: `te1_q.png`, `ts_q.png`, `ti_q.png`, `ctl_q.png` four shots, `te1_9x.png`, `ts_8x.png`,
`ti_9x.png`, overlays `te1_ov.png`, `ts_ov.png`, `ti_ov.png`; commit reviewed f40d2a48). Three pieces: `te1`,
x 3900-3972, y 3012-3072; `ts`, x 3900-3972, y 5224-5290; `ti`, x 3900-3972, y 3636-3706. Told to suspect: whether each
box's diffusion reaches its tail (at `te1` whether the dark band x 3936-3946 is one outline or two edges with field
between; at `ts` and `ti` whether what the clean shot shows beside the thin metal's west edge is real and the tail's
west edge is interrupted on the box's rows only); whether each tail is diffusion, one piece with its strip, and
where it ends; whether the thin metal x 3948-3962 makes a contact along y 3636-3706 or y 5224-5290; whether the
plate's poly reaches each centre and each box is a buried contact; whether anything is at `ti`'s earlier place
(3936-3966, 3656-3686); the tab corners; the clean shot at `te1`; anything left out; the copy claim against latch
A's lower tie. It was told not to read the tracer's reasoning (the run 16 section, the run 16 comments in the trace,
the scratch survey). Budget given: the template's 40 images.

What it checked (numbers from `px.py`, the scratch matrix scripts and correlations of its own, with latch A's tie
and places of certain field as controls; views at 8-9x): each box correlates with latch A's tie at the claimed
offset to within 2 px in all four shots (0.72-0.87 in the two metal shots), and the overlays fit. The join of box
and tail: in chip 2's stripped shot the columns x 3942-3944 read 115-129 (`te1`), 83-130 (`ts`), 111-141 (`ti`) on
the box's rows against 55-88, 27-54, 32-68 on the rows beside the box (latch A: 87-100 on the box's rows), the
tail's west edge line interrupted on the box's rows and replaced by a band that runs into the tail; one bottom edge
closes box and tail at `te1` (y 3056-3058, x 3932-3962); the band is 10-12 px in the metal shots at all four sites.
The clean shot at `te1` reads like latch A's row for row (a bright band, a dark centre): how it shows this build in
the open, not another layout. At `ts` and `ti` the bridge in the clean shot is tan (green minus blue 30-60) where
field under the same metal is pink (-11 to 10). Each tail is diffusion and one piece with its strip (clean shot
200/174/132 against the rail's diffusion 197/172/137 and a gate 239/168/119), ends `te1` y 3056, `ts` y 5268-5272,
`ti` y 3651-3654, pink field beyond. The thin metal makes no contact in either stretch (12-14 px wide throughout, no
ring, no hole, no pits), and there is no second box under it at `ti`. No poly leaves any corner; field west and
south (north at `ti`: the pad's poly north of it ends at y 3627, field y 3628-3646). Extraction 0 errors,
`sameconn.py fa5da00a` identical, none of the three nets in `unsure.py`.

Findings: none.

Could not check, by its own account, with what the tracer read at each afterwards:

1. **Poly through the band between plate and centre**, at any of the three (the standing of every tie box). At
   `te1` and `ts` the plate's bright edge steps 3.5-5 px toward the box over the box's width. **At `ti` it does not,
   and chip 2 shows the band in three parts**: a dark line y 3668-3672, a lighter stripe y 3673-3677 and a line
   y 3678-3680 on the plate's straight edge, 14.5 px in all, where chip 1 shows 12 px of flat dark. Checked by the
   tracer (`px.py col 3926 3664 3686 2 metal,metal1,acid --r 1`): chip-2 metal 82, 51, 58, **84, 87**, 62, 68 down
   y 3668-3680 (the stripe 84/56/39 and 87/65/36), chip-2 stripped 113, 81, 74, **96, 108**, 83, 79 (96/89/49,
   108/101/57: red over green by 7, where field there has green over red by 13 and open poly red over green by
   about 40), chip-1 metal 54, 52, 57, 56, 58, 84 (flat). The reviewer found the same three parts at every tie
   whose box lies north of its plate, in chip 2 only, on a median of six copies; the tracer read it at `tla`'s
   tie (3926,3359) (`px.py col 3926 3352 3378 2`: 65, 53, **75, 88**, 65, 66 and 97, 79, **97, 109**, 86, 78; chip 1
   flat 48-58). So it is a property of these boxes in chip 2's shots and not of `ti`; what the stripe is (the
   reviewer: mask alignment) is not decided. `ti`'s tab through the band rests on the build, as every tie's does
   (Ambiguity 10).
2. At `ts` and `ti` an etch line beside the thin metal (x 3938-3942) lies in the junction's stretch, so the
   stripped shots are less clean there than at `te1`; the clean shot's tan bridge and `te1` in the open carry it.
3. `ti`'s tail's north end: the clean shot is pinkish for 6 px south of the end bar (`px.py col 3955 3644 3664 2
   acid1b,metal,metal1 --r 1`: bar y 3650-3654, 162/107/110 at y 3656, 197/136/137 at y 3658, tan from y 3660),
   where both metal shots have the end at the bar. The tail is drawn from y 3656; the box's floor is on the rows
   y 3658-3668. No effect on the join.

Round 18: no findings.

### Run 17 (the last three ties: pieces `tn2`, `tn1`, `tmn`)

**Round 19, full review** (2026-11-29 09:50 +0000; a fresh Claude Fable 5.2 agent, 40 tool uses, images in
`cache/scratch/tl3/review-19/` (`tn2_*`, `tn1_*`, `tmn_*`); commit reviewed 509ea7b4). Three pieces: `tn2`,
x 3900-3996, y 3470-3545; `tn1`, x 3904-3996, y 4434-4500; `tmn`, x 3926-3992, y 3768-3846. Told to suspect: at `tn2`,
whether the dark band east of the centre hides a strip of field, whether the poly enters the box from the bar,
whether the stripe x 3915-3924 is poly and whether anything leaves its north end, whether the bar ends short of the
tail, the tail's extent; at `tn1`, whether there is field between the centre and the tail under the thin metal
(chip 2's stripped shot has a dark line at x 3962-3968), whether the greenish stripe y 4482-4486 or the bright cell
(3957,4482) is a contact of the thin metal, whether the ground between the arm and the box is poly, whether the
mirror claim holds; at `tmn`, whether the plate's tab exists and reaches the centre, whether the line y 3803-3806 is
field, whether the bright centre (3960,3798) is a contact, whether anything leaves east. It was given the claims and
the changed lines, not the tracer's reasoning. Budget given: the template's 40 images.

What it checked (views at 6-9x in four shots, profiles and text maps):

- `tn2`: the east band is 11-12 px (metal minimum 50-64), where the row of the field cell needs 22 px for an edge,
  field and an edge, so no strip of field fits; an independent control, the pilot cell's tie (14520-14550,
  14927-14955), has the same 12 px band between its centre and its joined diffusion; the tail's west edge is 8 px
  further west on the box's rows; the tail runs into the strip with no edge (down x 3977); the field cell is field
  in four shots, so the bar does not cross the tail; field north and west.
- `tn1`: the mirror correlation is 0.79 (chip-2 metal) and 0.82 (chip-1 metal) at zero offset; the arm is poly, with
  field south and west; the floor x 3954-3960 has diffusion's hue in chip 2's stripped shot (red minus green 20 to
  42, where field under the metal's ghost is -15 to -41); no contact: the bright cell (3957,4482) is 6 px across and
  in chip 2 only (red 162; chip 1 at most 97), the greenish stripe is 33 px wide and not a round hole (control: the
  pad (3930,3614)), the metal does not widen.
- `tmn`: the plate's east edge line is absent on the rows y 3788-3802 in both metal shots; the tab is orange in
  chip 1's metal shot, red in chip 1's other stripped shot and salmon in the clean shot, with field below it; the
  line y 3803-3806 is 5-6 px (0.52-0.68 of the centre) with diffusion's hue on both sides; no contact (the centre
  cream, 186-200/160-174/127-131, no hole, no pad; chip 1 only half-bright); the gap x 3976-3984 is unbroken green
  over y 3764-3834; field north.
- Extraction 0 errors, each of the three loads has its gate on its own node; `opendiff.py`: nothing undrawn.

Findings, all geometry or comment only, each checked by the tracer and fixed:

1. **`tn1`: the box's ground runs on south of the centre to y ~4486**; `D 3936,4466:3972,4479` stopped at y 4479.
   Confirmed (`r15_raw.py acid1b g 3938 3970 4 4470 4490 2`: down x 3954-3958 the floor reads 107-176 from y 4470
   to y 4484 with no line; `acid1` the same, 92-158). Inside the `B`. Now `D 3936,4466:3972,4486`. Geometry only.
2. **A stale comment** above `D 3877,3533:4010,3566` said the strip passes "under the thin metal x 3948-3962".
   Confirmed (`px.py col 3956 3520 3630 10 metal,metal1 --r 1`: no metal brightness north of y ~3608). The comment
   and the Logic paragraph on this unit's load say so now. Comment only.
3. **`tn2`'s arm: its north third (y 3490-3498) is not orange in chip 2's stripped shot** ((3920,3492) 151/150/74,
   against 159/130/72 at y 3514). Confirmed; that it is poly rests on its blue (55-62 against the tail's 73-86),
   on chip 1's shots and on there being no line between it and the bar. It joins nothing either way. Noted in the
   trace's comment. Comment only.

`tools/t.sh tl3 sameconn.py 509ea7b4` and `.venv/bin/python tools/sameconn.py 509ea7b4` after the fixes: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Could not check, by its own account:

1. `tmn`: the tab's reach across x 3948-3954 rests on one line of 7 px; chip 1's stripped shots show a tan-green
   sliver at x 3948-3951 before it (the tracer's "x 3948-3950, red minus green 9-19" on the tab's rows).
2. `tmn`: chip 2's stripped shot is black at x 3958 and east of it from y 3824, and its metal shot has a dim bar at
   y 3834-3842, so the join of the tail and the strip rests on chip 1's three shots.
3. `tn1`: chip 2's stripped shot has a line at x 3962-3966 (minimum 50), deeper than and 4 px west of the metal's
   edge ghost over the continuous strip (row y 4416: minimum 81-88 at x 3968). The join rests on chip 1's two
   stripped shots and on the floor's hue.
4. What a box's "centre" is physically cannot be resolved at 12 px.

Round 19: no findings that change a connection.

### Run 18 (the link to `rcs_mv`'s output box and the ties of e3 and e5: pieces `lk`, `te3`, `te5`)

**Round 20, full review** (2026-11-29 10:23 +0000; a fresh Claude Fable 5.2 agent, 46 tool uses, 8 images in
`cache/scratch/tl3/review-20/`; commit reviewed d2ddf169). Three pieces: `lk`, x 4040-4125, y 4385-4446; `te3`,
x 3925-3985, y 4255-4320; `te5`, x 3925-3985, y 5080-5145. Told to suspect: at `lk`, whether the 12 px between the
column and the box's centre are an open join or the column's field edge line and the box's frame with a sliver of
field between, the clean shot's deep line at x 4072-4073, chip 1's metal shot reading darker than at the controls,
whether the two controls are themselves certain, whether a certainly closed example exists nearby, whether anything
else touches the box, the link's rows; at `te3`, the tab dim in chip 2's metal shot and the deep line between cell
and centre in chip 2's stripped shot; at `te5`, the deep dip at y 5103 in chip 2's stripped shot; at both, the tab's
rows and whether the box is tied to something else. It was given the claims and where the tracer's measurements are
written (the Logic section of run 18), and told to form its own judgement from the photos. Budget given: the
template's 40 images.

What it checked (views at 4x and more, raw profiles, overlays of both copies and of `lk`):

- `lk`: at x 4080, where the column's field edge line has its minimum off the box (y 4394-4400, y 4432-4440: raw
  red 26-53 in chip 2's metal shot, 30-37 in chip 1's, 36-59 in chip 2's stripped shot), the box's rows y 4414-4426
  read 75-93, 70-78 and 120-131. Each of the two thin lines is shallower than one field edge in chip 2's metal shot
  (68-83): a field edge and a frame 6 px apart could not read lighter than either alone. The box's closed north
  side reads 25-37; its east side, where the poly certainly passes, 38-60, so a frame's depth does not mean closed.
  Chip 1's metal shot is darker here (the second line 42-53), but x 4080 still reads twice the field line. Nothing
  else touches the box: field north (y 4392-4400) and south (y 4438-4442), red minus green about 0 or negative in
  chip 2's stripped shot; no poly over the column on the link's rows; the node unbroken at x 4063 from y 4392 to
  y 4440. The rows y 4412-4427 are right.
- **The controls** show line, cell, line on their strips' rows (chip 2's metal shot 70-78 and 91-110 at the south
  inverter), but they lie under the thin metal x 4099-4111 and look different by eye: by its account they are the
  same pattern, not independent proof. (The tracer agrees: the absence of the field edge line on the box's rows is
  the ground that stands alone.)
- `te3`, `te5`: the tail is tan in the clean shot (190/172/122) against pink field south of the box (185/119/128);
  the dip and the line are 3-4 px each; in chip 2's stripped shot the dip runs on east past the tail to x ~3976,
  so it is the box's ring crossing the tail, not the tail's end. The tab is there at both: at x 3943 on its rows
  chip 1's other stripped shot is red (78/13/6) and the clean shot salmon, on the rows above green (55/108/39) and
  khaki; in both metal shots the plate's bright edge moves from x ~3936 to x ~3941 on those rows; e3 reads like e5
  there (chip 2's metal shot 68-80 against 75-79), and the dimness at x 3946-3952 is the metal above. Tab to centre:
  one line x 3952-3954, 0.45-0.5 in the clean shot. No other tie: the field strip x 3980-3988 runs unbroken past
  both boxes and south of each is pink field. No metal contact (the bright centre 6-8 px wide, the metal not
  widened).
- Equations firm (`unsure.py --equations`); full extraction 0 errors, 0 warnings; `opendiff.py`: nothing undrawn.

Findings: none that changes a connection. Two geometry points, each checked by the tracer and fixed:

1. **The tabs' top edges are at y 4288-4290 and y 5112-5114** (drawn y 4285 and y 5110). Confirmed (`r15_raw.py
   acid1b rg 3926 3972 2 4270 4314 2`: at x 3938-3948 the row y 4286 reads -16 to +7, y 4288 +2 to +25, y 4290 +19 to
   +46; e5 y 5111 -1 to +37, y 5113 +10 to +40). Now `P 3932,4288:3968,4307` in the cell. Geometry only.
2. **The boxes' rings reach x ~3978** (drawn to x 3974). Confirmed (`r15_raw.py acid1b g 3930 3980 2 4262 4322 2`:
   on the centre's rows the east line is x 3972-3980, 25-62 at e3 and 37-70 at e5). Now `B 3950,4282:3977,4309`.
   Geometry only.

`tools/t.sh tl3 sameconn.py d2ddf169` and `.venv/bin/python tools/sameconn.py d2ddf169` after the fixes: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Seen and not explained, by its own account:

1. At both copies chip 1's other stripped shot is deeper at the line between tab and centre (red 0.22 of the
   centre) and has a greenish cell of 2-3 px at x 3950 before it: too narrow for field.
2. e3 alone has a greenish patch in the clean shot at (3951-3969, 4300-4306), absent from the other two stripped
   shots (under the thin metal's uncertain stretch: AMB-032).

Could not check: a certainly closed example of a box beside a diffusion (none found nearby); the `?M` stretches
(not part of this review).

Round 20: no findings that change a connection.

### Run 19 (the supply items: pieces `nl`, `wr`, `vc`)

**Round 21, full review** (2026-11-29 11:02 +0000; a fresh Claude Fable 5.2 agent, 72 tool uses, 19 images in
`cache/scratch/tl3/review-21/`; commit reviewed f73004c6). Three pieces of supply geometry: `nl`, x 3620-4070,
y 2480-2660; `wr`, the west rail x 3645-3695, y 2640-5340; `vc`, the VCC rail x 3824-3868, y 2900-5500. Told to
suspect: at `nl`, a contact on the feed (the dark blobs), whether the feed is continuous on both chips, its east edge,
the link's two ends; at `wr`, the patch (a diffusion joined to the strip above and the box below would short
`tl3_w3803` to VSS; poly would be part of the vertical gate), whether any gate row runs on under the rail where
`tools/railprof.py` reports "poly over field", whether the added parts of NOR 1's and NOR 3's boxes touch anything,
the pair's node strip and the VSS box at their new places against the polys beside them, what lies under the rail's
two edges, contacts missed; at `vc`, whether the inverter's VCC box ends at y ~4437 or has a second box with a contact
below it, whether its contact is one hole or two, whether `rcs_mv`'s load strip still reaches the box, whether y
4654-4696 is field, whether NOR 3's VCC box and latch C's are one; everywhere, the tracer's statement that field under
the middle of these rails reads grey-khaki. It was given the claims and where the tracer's measurements are written,
and told to form its own judgement from the photos. Budget given: the template's 40 images.

What it checked (views at 3x and more in four shots, text maps, matrices, its own controls):

- `nl`: the feed is continuous on both chips, its edges at x 3646 and x 3762-3765 on every row y 2484-2592; no
  contact (the blobs differ between the chips, the clean shot's red and green are smooth); `eof`'s row passes under
  without a pad or a hole; the link ends at x 3645-3648 and x 4044-4047.
- The colour of field under a rail, on a control of its own (the west rail at y 3100 and y 3180, no edge in any
  shot): 187/111/120 at the rail's edges, 150/133/108 in its middle; diffusion is flat, about 194/176/130.
- **The patch is field**: 192/121/116 grading to 154/147/108; edge lines across its north (y 4091) and south
  (y 4112-4115) in the clean shot and both metal shots, the west open to field, the poly's edge at x 3688.
- Both rails end to end, in both metal shots, on a middle strip and two edge strips: every dark line matched against
  drawn edges and contact rings; nothing unmatched but finding 1 and blobs that one chip has alone, none with a hole
  in the clean shot. No gate row runs under the west rail (`railprof.py` is wrong there).
- `wr`'s box ends are on their lines (3712, 3885, 4666, 4232/4259, 4299); the added parts of NOR 1's and NOR 3's boxes
  touch only their own units' arms; the node strip and the VSS box's top are clear of the polys beside them.
- `vc`: the inverter's box ends at y 4437 in four shots with field below (the blob at (3835,4468) is in chip 2 only);
  its contact is one long hole; `rcs_mv`'s strip reaches the box (clean-shot tan to x 3877 at y 4418, against 3868 at
  y 4385); NOR 3's box and latch C's are one (the line at y 4572-4575 spans only x 3834-3854: a ring's bottom);
  y 4654-4696 is field.
- `sameconn.py edad00f2`: connections identical.

Findings on run 19's changed lines: none. Three findings on what the run claimed without changing it, each checked
by the tracer and fixed:

1. **A contact is not drawn at (3846,3553)**, on latch A's lower VCC box (`D 3819,3363:3879,3572`), below the long
   contact `C 3846,3438 s=24x120`. Confirmed: a ring x ~3834-3860, y 3539-3566 with a bright centre y 3548-3557 in both
   metal shots, a green hole (3843-3852, 3548-3554) and pits at (3844-3848, 3551-3557) and (3848-3852, 3560-3566) in the
   clean shot (green 99-148 against 175), pits in chip 2's stripped shot (`tools/t.sh tl3 textmap.py 3822 3500 3872
   3584 3 --acid`, `r13_mat.py acid1b g 3828 3868 4 3530 3578 3`). The tracer's column list had the ring's top line
   (y 3538-3543 in chip 2's metal shot, 3541-3546 in chip 1's) and passed over it. Now `C 3846,3553`. **A contact
   that exists and was not drawn: by the workflow's rule this counts as a finding that changes a connection**,
   although no net changes (VCC metal onto a box that is on VCC by the long contact).
2. The lower VCC box of latch C and NOR 4 (y 4699-4826) has one long hole, y ~4718-4802, where the trace drew two
   contacts 4 px apart. Confirmed (`r13_mat.py metal r 3828 3868 4 4700 4830 5`: ring top y 4715, bright centre
   y 4720-4800, ring bottom y 4805, no bar between). Now `C 3846,4768 s=22x70`, overlapping the cell's contact.
   Geometry only.
3. Gate 1's row of the pair (y 4191-4209) ends at x ~3648-3652, under the rail's west edge; it was drawn to x 3638.
   Confirmed, and the same holds for the pair's other two rows from the west (y 4101-4120 and y 4281-4299): the clean
   shot has an end line at x 3649-3652 on each row's own rows only (95-113 on y 4192-4204, against 133-159 and
   158-188 on the rows above and below it), with field east of it (`r13_mat.py acid1b r|metal r|metal1 r 3640 3684 3
   4186 4214 3`, `r13_mat.py acid1b r 3628 3660 2 4096 4126 3`, and the control print of run 19). Chip 2's metal shot
   has a dark blob at (3655-3664, 4198-4207) that chip 1 does not have. The three rows are now drawn to x 3648.
   Geometry only.

`tools/t.sh tl3 sameconn.py f73004c6` and `.venv/bin/python tools/sameconn.py f73004c6` after the fixes: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Could not check, by its own account: the outermost 5 px under each rail's own edge line; the junction of `rcs_mv`'s
load strip and the box at x 3877-3880 is read from the clean shot only.

Round 21: one finding that adds a contact (counted as changing a connection), fixed; two geometry points fixed.

**Round 22, fix check** (2026-11-29 11:09 +0000; a fresh Claude Fable 5.2 agent, 6 images in `cache/scratch/tl3/review-22/`;
commit checked 820741db, against f73004c6). Given the three findings of round 21 and the changed lines; told to check
whether (3846,3553) is a real contact on that box under that rail, whether each lengthened row now touches or comes
within 5 px of a diffusion it should not, and whether any of the three rows runs on under the rail.

- `C 3846,3553`: right. A ring (x ~3830-3861, y ~3540-3566) with a bright centre in both metal shots, a green hole
  and pits in the clean shot, four or five black pits in chip 2's stripped shot; on the tan box, which is continuous
  from the long contact down to its rounded bottom at y ~3572, with the rail's metal on both flanks; nothing else
  under it.
- `C 3846,4768 s=22x70`: right. One ring y ~4715-4805 with an unbroken bright centre in both metal shots, pits at
  y ~4725, 4750, 4767 and 4787 in both stripped shots; with the cell's contact the drawn hole is y 4716-4803, on one
  box, no poly under it.
- The three rows to x 3648: right. On each row the clean shot is salmon at x 3644, has a dark end line at
  x 3648-3652 and pink field from x 3654-3656; no row runs on under the rail (no outline in the clean shot, no edge
  lines across the rail at the rows' heights in the metal shots; for the row y 4191-4209 that rests on chip 1 alone,
  chip 2 having blotches on the metal there). The first row's end is about 6 px of pink field from `D 3662,4113:
  3690,4153`; the third row's south edge abuts `D 3640,4299:3690,4348`, its own source box; both node strips are 9 px
  or more away.
- `tools/t.sh tl3 sameconn.py f73004c6` and `.venv/bin/python tools/sameconn.py f73004c6`: connections identical
  (both); 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Round 22: no findings.

### Run 20 (the output boxes of e3, e5 and latch C's lower unit: pieces `oe3`, `oe5`, `ocl`)

**Round 23, full review** (2026-11-29 11:45 +0000; a fresh Claude Fable 5.2 agent, 48 tool uses, 8 images in
`cache/scratch/tl3/review-23/`, 4-7x: `e3_a`, `e3_b`, `e5_a`, `e5_b`, `e5_box6`, `cl_a`, `cl_b`, `cl_join7`; commit
reviewed 2846891a). Three pieces, one build (a buried-contact box in a column east of the east rail), no geometry
changed by the run: `oe3`, x 4040-4130, y 4150-4335; `oe5`, the same 825 px south; `ocl`, x 4040-4130, y 4760-4885.
Told to suspect: at `ocl`, the join of the stack's node to the column at x ~4066-4080, y 4840-4868 under the thin
metal's west edge (a field edge between them?), whether the column is continuous from the clear row to the box,
whether the thin metal has a contact there and is continuous; at `oe3` and `oe5`, whether the dark band on the box's
west side is the open frame of a buried contact or a field edge, whether the column is one diffusion from gate 1 to
gate 2, whether the node's strip joins the column; at all three, whether the poly on the box is one with the row
leaving east; at `oe5`, the metal over the box (contact, continuity, width); the clean shot's colours; anything
undrawn.

Findings: none that changes a connection. Three notes, each checked by me:

1. **The leg of the arm over e5's box is wider than drawn** (geometry only). The trace had `M 4147,5002 x4106 y5641
   w=11`; the reviewer found its edge lines at x 4094-4096 and x 4116-4118 on every row y 5024-5140 in both metal
   shots and one bright bar x 4098-4114 at y 5150: about 18-20 px. **Confirmed** (`r15_raw.py metal r|metal1 r 4088
   4126 2 5024 5124 10`: the two lines on every row, 19-78 and 36-80 in chip 2; my own measure in the run was 16 and
   I had left it). The arm west of the pad is 11 high as drawn (`r20_prof.py col 4126 4986 5018 2`: bright
   y 4997-5007). Fixed: `M 4147,5002 x4106 w=11` and `M 4106,4997 y5641 w=17`. Overlay `r20_ov_arm.png`.
2. **"The arm's west half stays bright across the box's rows" is not evidence of the metal** (a comment). e3's
   uncovered box centre reads the same at x 4099 (chip 2 138/138/70 against e5's 148/139/71; chip 1 118/115/55 against
   103/97/42). What shows the metal over the box is its two edge lines on the box's rows and chip 1's protected tan.
   **Confirmed** (rows y 5064 and y 5074: 62-70 and 65-76 in chip 2, 59-63 and 55-86 in chip 1; row y 4240 at e3:
   158-161, no line). The notes and the trace's comment are corrected.
3. **The thin metal over `ocl` is dark for 52 px in both metal shots** (y 4834-4885, `tools/tl3_thin.py 4076 4091
   4690 4935 --thr 176 --min 8`) and is drawn firm, where trap 27 asks for `?M` unless a protected strip shows the
   metal. The reviewer found the strip (clean-shot tan unbroken at x 4068-4082, y 4838-4891) and accepted the firm
   line, noting that it rests on chip 1 only. **Confirmed as it stands** (`r20_prof.py col 4074 4860 4900 2`: tan and
   then salmon without open colours; my rows y 4817-4865). Nothing changed in the trace; written into Logic and Not
   done.

Checked and found correct, by its account: at e3 and e5 the strip into the column (rows y 4247 and y 5072 without a
line from x 4052 to x 4072; the column's field edge at x 4064-4070, minimum 54-60, present on rows y 4225, 4263, 5050
and 5088 and absent on the strip's rows); the column from gate 1 to gate 2 down x 4072 without a line; the box's west
side a 12 px double band (71-98), shallower and wider than the field edge, with no poly bridge to gate 1 (the blob
at (4088-4094, 4218-4226) is in chip 2's stripped shot only); the output row at all three (the band at x 4102-4112
is 10 px against 6 px where the gate rows and the clear row cross the same edge; orange poly from x 4114; the row's
edge lines continuous); no contact at e5 (no hole; the leg and the pad's metal are separate, 107-146 at x 4120-4130);
the join at `ocl` (clean shot tan 171-195 at x 4068-4072 on the box's rows with a dip of 139-147 at x 4074-4076,
where three certain field edges under protection read 58-103; both metal shots' dark flank at x 4066-4068 matches
the leg's row, not a field row); the column at `ocl` tan from y 4822 to y 4862 at x 4078-4082 (dip 139-164 at
y 4834-4836); no contact at `ocl` (clean-shot red minus green -6 at its lowest, on line 2 only, against -12 to -21
over 12 px at the known contact (4086,4540)); `tools/opendiff.py` lists nothing in the three regions; nothing
visible is left undrawn.

Could not check, by its account: metal continuity over the boxes directly in the metal shots; e3 in the clean shot
(in the open, ringed); whether a buried-contact window's line conducts (it rests on the lines being 4-5 px with
diffusion colour on both sides).

`tools/t.sh tl3 sameconn.py 2846891a` and `.venv/bin/python tools/sameconn.py 2846891a` after the fixes: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Round 23: no findings that change a connection.

### Run 21 (the output boxes of latch C's upper unit, the NOR at y 3450-3660 and E1: pieces `ocu`, `on2`, `oe1`)

**Round 24, full review** (2026-11-29 12:33 +0000; a fresh Claude Fable 5.2 agent, 46 tool uses, 10 images in
`cache/scratch/tl3/review-24/`: `ocu_q1`, `ocu_ov`, `ocu_thin`, `on2_q1`, `on2_ov`, `on2_west`, `oe1_q1`, `oe1_ov`,
`oe1_mos_acid`, `oe1_mos_metal`; commit reviewed 11bab0c2). Three pieces, one build (a buried-contact box at the east
end of an output node east of the east rail, its poly only a stub): `ocu`, x 4040-4145, y 4685-4755; `on2`,
x 4040-4146, y 3512-3596; `oe1`, x 4040-4146, y 2950-3034. Told to suspect: at `ocu`, the bright stripe x 4086-4090
on the thin metal's track over the box (contact or not) and the join of node and box under that metal's west edge
line, read in the clean shot only; at all three, whether the stub ends at its round end or runs on east, and
whether anything leaves it north or south under a thin metal (the ends had been read on single rows and columns);
at `oe1`, the 5-6 px between the box's bottom line and the gate row of `ck_out`, the stub's new east end, the 10 px
of dark in the clean shot between the strip and the box, and the bright spot in chip 1's metal shot at (4102,2990);
at `on2`, whether the box's west side is open to the column or closed by its field edge.

Findings: none that changes a connection. One, geometry only, checked by me:

1. **E1's stub is taller than drawn.** The trace had `P 4090,2981:4125,2999`; the reviewer found poly colour in chip
   2's stripped shot (red over green by 27-54) on a band y 2968-2976 over x 4092-4112, and the stub's east part
   (x 4113-4126) on y 2970-3000. **Confirmed** (`r13_mat.py acid rg|r 4084 4132 3 2962 3013 3`: the band reads
   31-54 with red 103-140 on y 2971-2974, above the dark line y 2977-2980 that lies over the centre's north side,
   and the control 2,213 px south has the same band, `r13_mat.py acid rg 4084 4150 3 5175 5226 3`, 34-52 on
   y 5184-5187; `r13_mat.py metal b 4108 4132 3 2962 3013 3`: at x 4123 the round end's outline has blue 42-52 on
   y 2971-2998 and 65-81 above and below; my own column x 4119 has the stripped shot at half its height at
   y ~2973 and y ~2999). I had kept run 8's top edge. Fixed: `P 4090,2970:4125,2999`. It meets nothing (the
   reviewer: clean shot pink on y 2916-2966 under the thin metal, bare ground in chip 2). Overlay `r21_ov_e1b.png`.

Checked and found correct, by its account: **the three stubs closed** (plain ground east of each round end on every
row in both metal shots, chip 2 146-162 with blue 78-87 at x 4130-4134; under the next track the clean shot uniform
pink across the stub's rows, no salmon band; north and south under the thin metals pink field at `on2` (y 3518-3526,
y 3570-3578) and at `oe1` north; at `ocu` tan diffusion without poly north and pink south; each end at x 4125-4126,
E1's new one among them); **no contact on any box** (`ocu`: the stripe 4-5 px wide, 128-177, no pad, no hole, the
identical stripe over the lower box, the real contact (4086,4540) with a centre of 207-220 over 12 px and a green
hole; `oe1`: the spot (4102,2990) in chip 1 only, 205 against 83-114 in chip 2, narrower than the metal, no hole, no
pits; `on2`: no ring, pad or hole); **each node open to its box** (`ocu`: clean-shot tan unbroken down x 4068-4072
from the stack at y 4700 to y 4722, only shallow lines toward the box, 126-158 at x 4075 and 105-126 at x 4087
against 49-88 for the field edge; `on2`: the column's edge line, 46-56 at x 4079, absent on rows y 3545-3554 with a
cell of the column's colour in its place, in four shots; `oe1`: the shallow line at x 4080 and the cell at
x 4084-4088 in both metal shots and chip 2's stripped shot); **E1's box against the row of `ck_out`** (the poly's
south edge at y ~2997-2999, inside the box; field between the bottom line and the row: clean shot pink on
y 3014-3018, chip 2's stripped shot green at (4096-4116, 3014-3016)); the same build as the south inverter's box,
the poly's east end alone differing; nothing undrawn in the three regions (`tools/opendiff.py` lists none; the
yellow-green pockets beside `on2`'s box are bare field).

Could not check, by its account: the continuity of the thin metals over the boxes (at `ocu` both metal shots are
dark over y 4704-4742, 39 px at threshold 176, or two bars of 11 and 13 px counting the stripe; the plain `M` rests
on the clean shot's protected colours, which the frame's lines hide on y 4726-4738); whether the 4 px lines of a
window's edge conduct; `oe1`'s join of strip and box in the clean shot (10 px of dark, 48-78 at x 4076-4086, in the
open gap where that shot misleads; it contradicts the other three shots the reviewer read: Ambiguity 16).

`tools/t.sh tl3 sameconn.py 11bab0c2` and `.venv/bin/python tools/sameconn.py 11bab0c2` after the fix: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Round 24: no findings that change a connection.

### Run 22 (the east VSS rail end to end: piece `er`)

**Round 25, full review** (2026-11-29 13:10 +0000; a fresh Claude Fable 5.2 agent, 52 tool uses, 10 images in
`cache/scratch/tl3/review-25/`; commit reviewed d8e49328). One piece: `er`, the rail x 3995-4045, y 2600-5320, and what
lies under it. It was given the eight claims (nothing undrawn; the fourteen contacts and no fifteenth; e5's lower box
and contact as redrawn; e3's unchanged; the box below gate 2 to y 4518 and no transistor at the row y 4527-4546; the
fifteen strip joins; the dim spot; connections identical) and told to suspect: a contact or box there and not drawn
(the tracer's method was automatic: a ring whose lines fall within 6 px of drawn edges, or a contact without a green
hole, would pass it), with the stretches between the drawn units listed; the statement that grey-green under the
rail's middle is field; the dim spot as a contact; whether e5's box ends at y ~5170 with field to the inverter's node
box, across the rail and east of it; the row y 4527-4546 against the box's edge (trap 29); the four contacts with a
weak hole; the rail's outermost columns, which the tracer did not cut; gate rows crossing the rail outside a drawn
box. It was told to find its own controls for field and diffusion under this rail. Budget given: the template's 40
images.

What it checked (its own scan, text maps, views at 5.5x and 6.5x in four shots):

- A scan of its own over x 3994-4046, y 2590-5330: dark in both metal shots, or in the clean shot, and more than 7 px
  from a drawn D, P, B or C edge (12 px for contacts). The only compact feature is the dim spot; the rest are slivers
  of 1-5 px on drawn edge lines. A colour scan of the clean shot found no poly-coloured or tan area outside the drawn
  P and D. Text maps of every listed stretch: plain metal in both chips.
- Its field control: drawn diffusion is flat tan (about 195/175/133) across the whole width; every gap is pink at the
  edges grading to grey-green at the centre, the rows y 2630-2906 included. Every box edge that faces a gap is an
  unbroken dark line across x 4012-4042 in all three shots (26 edges measured): no neck joins two boxes.
- All fourteen contacts have ring and bright centre in both chips; the four weak ones were read with
  `textmap.py --acid`. No fifteenth.
- e5's box: bottom line y 5170-5174 in all three shots, the inverter box's top line at y 5203, bright metal and pink
  between; the box's east edge line (x 4056-4059) stops at y ~5170 and east of the rail is bare ground; the short
  contact's centre is y 5140-5155 (`e5box.png`). e3's box: tan without a line down to gate 1's outline at y 4362 on
  x 4020, 4034 and 4046 (`e3box.png`).
- The box below gate 2: bottom line y 4519-4524. The row y 4527-4546 reads red 210-220, as the seven rows over field
  do (209-228), against 236-251 for every gate over a drawn channel; south of it pink under the rail and bare field
  east of it (`i5_row.png`).
- All fifteen strip rows flat tan from x 3993 to x 4035; on y 4596 only the gate's edge at x 4005-4008. Latch C's
  column bottom and e5's upper box are one diffusion.
- The dim spot: 12-16 px across, in both chips, nothing under it in the clean shot or chip 2's stripped shot
  (`spot.png`, 6.5x). Not a contact.
- The rail's metal: no stretch over 13 px fails the metal test in both chips; it ends at y ~5294.
- `sameconn.py cbd88fb4`, both ways: connections identical.

Findings that change a connection: none. Two geometry points, each checked by the tracer:

1. **The west edge of latch C's upper stack, `D 4008,4602:4080,4704`, is at x 4014-4016 on y 4635-4675**, with pink
   field at x 3996-4008 (drawn 7 px too far west). Confirmed: the clean shot has a line at x 4014-4017 (red 84-103) on
   y 4622, 4635, 4655 and 4675, with salmon gate rows and pink field (200 / 115) west of it and tan or bright channel
   from x 4020; chip 2's metal shot has the line at the same x (42-77) (`r22_rows.py 3993 4029 3 4612 4622 4635 4655
   4675 4695`). The run's own hole scan had the corner of it (the green blob (4010-4019, 4609-4621) and a dot at
   (4014-4016, 4638-4641)) and had left it under "under 7 px". Now `D 4015,4602:4080,4704`: gates 1 and 2 of the
   upper unit are 7 px narrower; the stack still joins the rail's box above and the node below. Geometry only.
2. A blemish not in the notes' list: chip 1 only, (4008-4020, 5047-5053). Confirmed (chip 1 red 70-129, chip 2
   218-236, the clean shot smooth: `r22_rows.py 4002 4026 3 5044 5050 5056`). Added to the list. A comment.

`tools/t.sh tl3 sameconn.py d8e49328` and `.venv/bin/python tools/sameconn.py d8e49328` after the fix: connections
identical (both). Full extraction 2,528 nets, 4,931 transistors, 0 errors, 0 warnings.

Could not check, by its own account: chip 2's stripped shot under the rail is fringes only, and chip 1's other
stripped shot was not opened; the dim spot was not compared with other rails; nothing outside the rail's width was
re-read.

Round 25: no findings that change a connection.

## Not done

- **After run 22** nothing workable is left in the strip from these photos. What they do not settle stays: the twelve
  `?M` stretches of the two thin metals (AMB-032, AMB-033). (Done, run 22: the east VSS rail cut end to end; nothing
  undrawn.)
- Left of run 22: the rail's outermost columns (x 3995-3997, 4001-4002, 4038-4039, 4043-4045) were not cut for lines;
  the dim spot at (4018,3305) in both metal shots is not explained (Ambiguity 17); `tla`'s contact (4030,3348) sits
  about 6 px south of its hole and bright centre (`tla`'s file, not changed); the west edges of the boxes drawn from
  x 4005 are at x ~4008 and gate 1 of latch C's upper unit has its top edge at y ~4621 (drawn 4626): under 7 px, left.
  `notes/operation.md` and `notes/work-packages.md` were not read in full this run either (the Queue row and the
  latest handoff in place of them); `notes/operation.md` was not changed: nothing about clocks, resets, comparators
  or outputs changed.
- (After run 21, as written then:) the workable item left is the east VSS rail (x 3995-4045) cut on its centre line end to end, as
  run 19 cut the other two rails (`cache/scratch/tl3/r19_col.py`). All six output boxes of the east column are now
  read from numbers. What these photos do not settle stays: the twelve `?M` stretches of the two thin metals
  (AMB-032, AMB-033).
- Left of run 21: at `ocu` the join and the thin metal's continuity over the box rest on chip 1's clean shot alone,
  as at `ocl` (the metal's west edge line hides the join in the other four shots). Both metal shots are dark over
  the box for 39 px (y 4704-4742; two bars of 11 and 13 px counting the stripe), and the frame's lines hide the clean
  shot's protected colours on y 4726-4738 (review round 24, "could not check"). At `oe1` the clean shot does not
  show the opening that the other four shots show (Ambiguity 16). At `on2` the box's line 2 and centre cannot be
  read in the two stripped shots other than the clean one (the thin metal's edge ghost lies on them). The stubs'
  ends were read on single rows and columns (x 4129, x 4131 and the rows through the boxes' middles), not on every
  row. `notes/operation.md` and `notes/work-packages.md` were not read in full this run (the Queue row, the latest
  handoff, the glossary's and `operation.md`'s rows on `rst_ck` in place of them); `notes/operation.md` was not
  changed: nothing about clocks, resets, comparators or outputs changed.
- (After run 20, as written then:) the workable items left are: the output boxes of three units of the east column, drawn firm from
  views and not re-read from numbers (latch C's upper one (4081-4108, 4705-4736), the NOR's at y 3450-3660
  (4074-4110, 3534-3572), E1's (4076-4114, 2972-3010): each a box at the end of a node strip east of the rail with a
  poly stub, the build of `lk`, run 18); the east VSS rail (x 3995-4045) cut on its centre line end to end, as run 19
  cut the other two rails (`cache/scratch/tl3/r19_col.py`); and what these photos do not settle (the twelve `?M`
  stretches of the two thin metals). (Done, run 20: the boxes of e3, e5 and latch C's lower unit, found as drawn.)
- Left of run 20: at `ocl` the join of the stack's node to the column rests on the clean shot alone (the thin
  metal's edge line hides it in the other four), and so does the continuity of the thin metal x 4077-4089 over that
  box (52 px dark in both metal shots, y 4834-4885; drawn firm on the clean shot's unbroken protected strip, chip 1
  only). Metal continuity over the three boxes cannot be read in the metal shots themselves; whether the lines of a
  buried-contact window conduct rests on their being 4-5 px with diffusion colour on both sides (review round 23,
  "could not check"). At e3 and e5 the cell between the two lines of
  the box's west side is hardly visible in chip 2's metal shot (80 against 75 and 72).
- (After run 19, as written then:) the workable items left are the output boxes of five units of the east column, drawn firm from
  views and not re-read from numbers (e3's and e5's (4084-4110, 4225-4258) and 825 px south, latch C's two, E1's, the
  NOR's at y 3450-3660); and what these photos do not settle (the twelve `?M` stretches of the two thin metals).
  (Done, run 19: the patch under the west rail, field; the supply feed north of the link; the west rail's and the VCC
  rail's centre lines end to end; NOR 4's VCC box, drawn since run 6; the inverter's VCC box and its contact.)
- Left of run 19: the two rails were cut on their centre lines and on two or three columns beside them (x 3656-3684,
  x 3834-3870), not under their very edges; the east VSS rail (x 3995-4045) was not cut in this way (its units were
  read one by one in runs 7, 8 and 13-18). Box ends under 7 px from their edge lines were left (the cell `tl3_nor`'s
  box tops and load strips, NOR 2's VCC box bottom). `tl1`'s cell contact `C` at (3662,3292) in latch A (and 1,606 px
  south in latch B) has its ring at y 3292-3318 in chip 2's metal shot, about 13 px south of where the cell draws it
  (`tl1`'s cell, not changed here).
- From review round 19 (run 17), not checkable in these photos: at `tmn` the tab's last 6 px before the centre
  (one line of 7 px) and the join of tail and strip in chip 2's shots (it rests on chip 1's three); at `tn1` a line
  at x 3962-3966 in chip 2's stripped shot between the floor and the tail, deeper than the metal's edge ghost
  elsewhere (the join rests on chip 1's two stripped shots).
- **After run 18** the uncertain items left in `trace/tl3.txt` are the twelve `?M` stretches of the two thin metals,
  which these photos do not settle (below). (Done, run 18: the link `?D 4070,4408:4102,4428`, Ambiguity 9, firm;
  the ties of the two `tl3_enor` copies e3 and e5, read at their own places and found as drawn.) All load-plate
  ties of the strip are read at their own places (e3's and e5's in run 18; the last three of the rail units in run
  17; the three rail inverters', run 16; latch C's two, run 15; the pair's join, run 14; the west column's, run 13).
- From review round 20 (run 18), not explained: at both `tl3_enor` ties chip 1's other stripped shot has a greenish
  cell of 2-3 px at x 3950 and a deep line (red 0.22 of the centre) between tab and centre; e3 has a greenish patch
  in the clean shot at (3951-3969, 4300-4306) under the thin metal, in that shot only. No certainly closed example
  of a box beside a diffusion was found near `lk` to set against it; its two controls lie under the thin metal
  x 4099-4111 and are the same pattern, not an independent proof.
- Left of run 18: at `lk` chip 1's metal shot reads about 20 darker than the two controls at the first line and
  the cell; at `te3` the tab is dim in chip 2's metal shot (76-105 against 109-141 at e5 and `tmn`); at `te3` the
  line between cell and centre, and at `te5` the dip, are deeper in chip 2's stripped shot than at `tmn` (0.35-0.42
  and 0.35 against 0.56 and 0.52): those two joins rest on chip 1's two stripped shots.
- The output boxes of the other units of the east column (e3's and e5's (4084-4110, 4225-4258) and 825 px south,
  latch C's two, the two rail inverters', E1's, the NOR's at y 3450-3660) are drawn firm from views; the two rail
  inverters' were this run's controls and read as open boxes on their strips' rows. Not re-read from numbers: e3's,
  e5's, latch C's two, E1's, the NOR's at y 3450-3660. (Run 20: e3's, e5's and latch C's lower one are read, as drawn;
  three are left.)
- The tail of `tn2` and of `tn1` is drawn 14 px wide (x 3970-3984) with the box's ground reaching it from x 3964;
  its east edge under the rail's margin was taken from chip 2's metal shot only.
- (Done, run 19: the grey-khaki patch under the west rail at x 3668-3684, y 4098-4112 is field, the shade of field
  under the middle of this rail.)
- (Done, run 15: latch C's two ties. Left of the upper one: the dark bar of 9-12 px in chip 2's stripped shot,
  not explained: Ambiguity 7.)
- (Done, run 12: the rows above y 2890.) (Done by `tl4` runs 11-12: the driver of the net with five loads is the clock buffer; the net is `ck_out`.)
- (Done, run 11: south of the foot, y 5660-6350.) Left from it, all outside the strip: the poly
  that leaves `ur`'s pad (3968,6410) east along y 6402-6422 (seen to x 4256: `urch`'s region),
  which is where `r3_hi_zero` goes; `tl3_w3982`'s bus line south of y 6350 (the source of
  `tl3_w3982`); `rst_c`'s driver. In `ur` (not changed): `sl_l3`'s metal is drawn stepping
  west at y 6560 and is still at x ~3757 at y 6650; `ur`'s `vcc` line x 3630 is drawn from
  y 6330, with no metal there down to y ~6570; the poly that reaches the pad (3757,6410) from the
  west is drawn to x 3560 and not followed.
- The six uncertain stretches of the thin metal x 3948-3962 over tie boxes (Ambiguity 11).
- `rcs_mv`'s two ends east of x 4250 are `tl4`'s.
- The clear's metal east of (4250,5895) is `tl4`'s. `tl3_e4635` and `rcs_mv`'s poly east of
  x 4250 are `tl4`'s, and `ck_out`'s row (E1's gate).

- In `tla`'s units around the branch: the inside of gate mu's transistor (its channel is
  probably x 4072-4095, not 58 px); what gate `rcs_mv`'s row does under the rail; and whether
  any other of `tla`'s columns east of the rail is drawn through field (the unit at y 4165-4335
  was re-drawn by `tl3` as `tl3_enor`; `rcs_mu`'s inverter at y 3320-3436 was not re-read).
- **For `tl4`** (its strip, claimed; not drawn here): the pad with a contact (4278,5198), the metal
  x 4279 north from it to the pad with a contact (4278,4636) on `tl3_e4635`'s row (which closes
  the open join `tl3_e4635`), and `tl3_w5025`'s row east of x 4250, which turns south at
  x ~4265-4290 beyond y 5255.
- `rst_ck`'s source (east of the strip: the row y 5631 into `tl4`, `tl5`, `tl6`).
- Where the true outputs of latch A and latch B are taken (`tl3_w3550`, `tl3_w5156` end in
  stubs; only the inverted outputs leave west).
- Where the seven rows of the pair, the inverter and NOR 3 go west of x 3533 is `tl2`'s.
- The six uncertain stretches of the thin metal x 4099-4111 over node boxes (Ambiguities 12, 13).
- (Done, run 19: the supply feed north of the link, x 3648-3762, drawn.) The VCC rail's top (y 2918) is `tla`'s.
- (Done: the VCC box of NOR 4 south of the cell's box is latch C's lower VCC box, drawn in run 6 with its long
  contact; NOR 1's is drawn since run 8. Run 19: the inverter's VCC box has one long contact and ends at y ~4437.)
- (Done, run 19: the west rail's centre line read from y 2640 to y 5340; no box or contact undrawn.)
- The rows of latch A west of x 3533 are `tl2`'s.

## Corrections (coordinator, from the handoffs of 2026-11-18/19)

- `rst_ck` (track A) is `rst_ck` (`eof` run 2, firm): latches B and C, and through AMB-033 `tl1`'s two
  latches, are master/slave pairs on `rst_ck`.
- `rcs_x1` = NOT `lc1_w7170` (`lc1`'s gate 2; `eof` run 2).
- From `tl4` (2026-11-18), where this file still says so: `rcs_mv`'s poly at (4250,4736-4751) is an
  output (it leaves and comes straight back as `rcs_mv`, one L in `tl4`'s strip); `ck_out`, "gate
  of the top unit E1 ... from the east", is `ck_out`, which crosses x 4250 again at y 2801-2820 (the
  pad (4366,2812)): that row was thought the only way left to the driver of the net with five loads (it is `ck_out`: `tl4` runs 11-12).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn.
- `rcs_x1` = NOT `lc1_w7170`, and `lc1_w7170` = NOT `rst_c` (`eof` run 13, piece `rc`, firm): the clear of the step logic's five latches is the reset, two inverters later. Where these notes call its source open, it is found.
- `tl3_w3982` (= the wire `tl5` called w5936) is followed (`eof` runs 11-12): it is latch C's data in `lc2` (`tl3_w3982`) and is driven by the inverter U4 at (7575,8386): `tl3_w3982` = NOT `eof_w8298`, three inverters after latch D's lower node `lc1_w7928`.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- The net with five loads and no driver (`tl1_w3636`, `tl3_w4978`, `tl3_w3373`, `tl4_w4545`, `tl4_w4686`; "driver not found", "believed in `bc1`'s group"): the driver is the clock buffer. The net is `ck_out` (`tl4` runs 11-12, 2026-11-20, firm joins: the metal x 6016 across y 6350-6900, and from the left bus field's foot through the bottom-centre logic onto `eof`'s row of the clock). `tl3`'s latches A and B are latches on the buffered clock.

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- `r3_hi_zero`: `ur`'s pad (3968,6410)'s poly, "seen to x 4256, not drawn", is drawn end to end by
  `busl` (piece `yc`) to a buried-contact box (11703,6556) on a diffusion band at the foot of `amr`'s
  slices (undrawn; believed where `r3_hi_zero` is driven: every other end of the net is a gate).

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoffs of `tla` runs 2-14, 2026-11-28/29)

- `trace/tl3.txt`, comments only (not edited): "onto tla's node (D 4052,3838:4110,3910)" and "onto tla's D
  4052,3955:4092,3984" name rectangles that `tla` run 2 redrew: the node band is `D 4050,3847:4076,3862`, the
  column `D 4072,3838:4108,3982`, the foot band `D 4050,3968:4076,3982` (no diffusion column x 4052-4110 east
  of the rail: R40, done). This file's geometry still overlaps them; the extraction is unchanged.
- Ambiguity 3 ("The same structure in `tla` (`rcs_b1` ...) is drawn unjoined there"): since `tla` run 5
  it is drawn joined, `?P 2928,3531:2944,3547`, with the foot seen in both metal shots: `rcs_u3425` =
  NOR(`rcs_bc3460`, `rcs_b1`). The two readings agree (AMB-022, AMB-030). The box that `tla` could not place,
  (3046-3066, 3411-3431), is drawn (`tla` run 12): a buried contact whose 16 px poly tab ends closed; one more
  of that build lies on node N of `rcs_n4200`'s unit under `rcs_cond_inv`'s metal (`tla` run 14; R39 asks for
  the same look at this file's copies).
- Sizes only (`tla` run 2): a rail gate's box ends at a second dark line about 9 px beyond the rail's own edge
  line (x 4056 against 4046 at the middle cluster's VSS rail); unit 3 `tl3_e3712` (drawn x 4005-4054) and the
  inverter `tl3_e4635` (x 4012-4054) already reach it. No connection is in doubt.

## Corrections (coordinator, from the handoffs of `eof` runs 82-83, 2026-11-30)

- Status ("`rcs_a2` = NOR(`rst_ck`, `tl3_w3803`) is marked only in the name of its first input (AMB-033)"; "the only
  uncertain items left are the twelve `?M` stretches of the two thin metals"), the Logic paragraphs on the two thin
  metals ("What follows, **marked** (the six `?M` ...)"), Ambiguities 11, 12 and 13 ("drawn, with six stretches ...
  uncertain") and Not done: **the twelve stretches are firm since `eof` run 82** (`trace/tl3.txt`, commit ab3db5cb:
  twelve `?M` -> `M`, no coordinate changed; comments corrected in 2a590ac7; `notes/blocks/eof.md`, "Run 82"; review
  round 97, no findings that change a connection). Each metal is one metal across its six boxes, without a pad and
  without a contact, as this block read it: the metal's two edge lines run on across the boxes' rows in both metal
  shots (`tools/eof_edgepair.py`, with controls), and no hole lies between them in the stripped shots
  (`tools/eof_greenw.py`). Ambiguity 13's "What would settle it" is answered by the edge lines. `trace/tl3.txt` has
  no uncertain item left.
- At three tie boxes of the metal x 3948-3962 (y 3775-3826, 4272-4325, 5098-5148) the west line on the centre rows
  is the box's own ring line; there the metal is shown by its east edge, which cuts 6-7 px off the box's bright
  interior in both metal shots.
- So `rcs_a2` = NOR(`rst_ck`, `tl3_w3803`), `rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), `tl1_w3636`, `tl1_w4678` and
  `tl1_w4703` are FIRM. AMB-033 is resolved as read; AMB-032 is resolved as read for this block's metal and stays
  open for `tla`'s thin metal E.
- What is left at these places: `eof`'s Ambiguities 267-270 (a 5 x 6 px greenish spot at (4106,4075) on `rcs_in1`'s
  box; chip 1's metal shot shows the lines less deep than chip 2's; the tie box of `rcs_mn3852`'s load at y
  3793-3804), and **re-read item R67**: run 82 argued "no pad" from the spacing of the two lines, which run 83's
  review found a weak measure, so the twelve are to be looked at once more with the views. The method and its limits
  are trap 27's last paragraph.
- The older comments in `trace/tl3.txt` beside the twelve lines ("Those six are drawn UNCERTAIN (?M)", "names
  gathered by alias, not merged (trap 17)") are left as this block wrote them, under `eof`'s dated blocks. Not
  re-read by run 82: the firm stretches between the boxes, the end pads, the pass over latch C's inverter box at
  (3955,4541) (Ambiguity 6; run 82's reviewer looked: no pad, no hole), the tie of the plate under the pad
  (3930,3614), the first metal's leg south of y 4106.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The pass-gate line of `c4l` (this file's gab line of the 4-bit counter) has a driver (`eof` run 99): `tl4`'s thin metal x 4929 turns east 35 px below its pad (4929,6323) onto
  the metal y 6371, which is `rst_c` (the reset copy, NOT `rst_n`). So in each bit of `c4l` the reset pulls `_m` to vss
  (as `rst_cnt` does in `hc`, `rc`, `hsw`; the cell's node b is vss: `mra` run 7, 2026-12-10); `tcw_o3550` = NOT `rst_c`; `tl5`'s latch c is cleared by
  the reset. The line had a name of its own until the refresh of 2026-12-10 merged it into `rst_c`: where this file
  says that line "has no driver", read this.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- Run 11, the "steps" of `c4l_l3` (y 6674-6698), `rst_c` (y ~6602) and `sl_l3` (y ~6665-6700) are right as measured; each is the counter cell's own
  step, which every row has (`ur` run 3; R44 done for `ur`).
- Line 3829: `r3_hi_zero`'s driver is traced, NOR(`r3_b4_q`..`r3_b7_q`), firm (`amr` run 2).

## Corrections (coordinator, from the handoffs of 2026-12-23, evening)

- Slivers of 4-17 px that `tools/wl_open.py` lists in this file ("drawn diffusion on field" or "drawn poly on ground"; the
  kinds `tla` run 16 found harmless on its own shapes), seen and not read: (4068-4074, 3525-3573), (3902-3906, 3537-3555),
  (3940-3947, 3491-3500), (3927-3934, 3842-3858).
