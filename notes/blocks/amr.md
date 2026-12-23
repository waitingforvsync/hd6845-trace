# amr: R3's high nibble, its 4-bit comparator and its zero detector (x 11400-13060, y 5540-6600)

## Status

As of 2026-12-23 12:20 +0000 (run 6, a run of Tom Seddon's loop; Claude Fable 5.2). **The package is finished: its region and the
strip south of it are drawn, with no uncertain item, and every gate that lies in the open has been re-read in the two
chip-2 shots (Re-read item R16, run 6): every connection is as drawn.**

- **The slices** (y 5540-6440; `trace/amr.txt`, cell `amr_slice` four times; 57 transistors): R3 bits 4-7, the
  4-bit comparator against `c4l0`..`c4l3`, and the match line `amr_eq_r3` with its route to `tla`
  (`trace/amrw.txt`). All their equations are FIRM (`tools/unsure.py --equations`).
- **The band at the foot of the slices** (y 6400-6600; run 2, 5 transistors):
  **`r3_hi_zero` = NOR(`r3_b4_q`, `r3_b5_q`, `r3_b6_q`, `r3_b7_q`)**, firm: "R3's high nibble is zero".
- **The supplies** (`trace/amrs.txt`, run 5; metal only): the strip y 6600-6850 between the slices and `mra`'s
  columns, the VSS plane over the slices, the trunk x 11290-11610 it hangs from, the band along the top and the
  metal round the VSS pad.
- **R16** (run 6, 2026-12-23; "Run 6" below; review round 11): shapes changed, sizes only. The load block of the
  comparator's node `x` (L4) runs 14 px further east than it was drawn, through the gap between two thin metals
  (W/L 30/44, was 30/32), at all four copies; the big pull-down's channel runs 24 px further west, into the gap
  beside the VSS rail (W 260, was 236; bit 4: 156, was 132); the match line's diffusion is drawn with its two
  heights; the hold block's north edge and the east edge of the band of `amr_eq_r3`'s load are moved.

## The slice and its two ends: summary of the first runs (2026-11-17 19:25 +0000, contributor session; reviewed, Rounds 1-5)

**The slice is traced** (`trace/amr.txt`, cell `amr_slice`, placed four times; 57 transistors;
the full extraction has 0 errors, 0 warnings). Each slice is

- one **register bit of R3** (bits 4-7: columns at x 11490, 11880, 12270, 12660), the circuit
  of `rdp3_lat` in another layout, written from the slice's inner line (a data bus bit) on
  `wr_r3`; and
- one **comparator bit**: stored bit XOR the slice's outer line (an input here), whose
  output drives a big pull-down on one diffusion line through all four slices,
  `amr_eq_r3` = NOR of the four XORs. The line's load stands in the column at x 11490.

`tools/bust_fanout.py` lists `wr_r3` on data bits 4, 5, 6 and 7: the datasheet's R3
high nibble (vertical sync width).

**Both ends of the comparator are now joined** (the section "The inputs and the match line's route" below, `trace/amrw.txt`):

- the four outer lines are the outputs of the 4-bit counter in the left array's upper rows,
  bit for bit: `c4l0` with R3 bit 4, `c4l1` with bit 5, `c4l2` with bit 6, `c4l3` with bit 7
  (the extraction prints `r3c_b4_x = NOT((c4l0 & r3_b4_q) | r3c_b4_nor)` and so on);
- `amr_eq_r3` leaves the line through a buried contact under the foot of c0's outer metal
  ("Where `amr_eq_r3` leaves", below) and runs 12,000 px west and north to a gate in the
  top-left logic (`tla`'s first cluster, west side, at (2625,3461)).

(Several joins were marked `?` until run 3, 2026-12-12: none is now; "Run 3" below.)

**Images.** Views of the slice are in `cache/scratch/amrc/`, views of the exit and of the
routes in `cache/scratch/amr/` (`z1.png`, `z2.png`, `z3.png` and `k1.png` exist in both and
are different images). A bare file name below is in `cache/scratch/amrc/` in the slice's
sections and in `cache/scratch/amr/` in the section "The inputs and the match line's route";
where a slice section cites a route image the directory is named. `cache/` is not in git.

## Inventory

Four copies of one slice at the datapath pitch (offsets 0, -390, -781, -1171 from the
master, column c3). **The column at x 11490 (c0) is a full copy**, not a partial one:
`cellcheck.py amr_slice` gives 3-5 % bad blocks for c1, c2 and 15 % for c0, all of c0's at
the slice's edges and at the east end of the big pull-down (below). What made it look
partial is only that its two lines arrive in poly at the top (`notes/blocks/bust.md`). It also
differs under its outer line's foot, where the line `amr_eq_r3` has its exit ("Where `amr_eq_r3` leaves", below).

| y | What |
|---|---|
| 5545-6440 | VSS rail x 12603-12653 (hangs from the wide supply metal above), VCC rail x 12816-12870 (from y 5627; goes on south with a jog west at y 6340, not drawn) |
| 5620-5880 | the register bit |
| 5885-6130 | the comparator bit (two gates) |
| 6140-6275 | big pull-down and the line `amr_eq_r3` (diffusion, y 6246-6272) |
| 6312 | the three thin metals (data line x 12693, a metal on `n2` x 12735, outer line x 12782) end, rounded, on field: no contact (4x median, `cache/scratch/amrc/z5.png`), in c1..c3. In c0 the outer line's metal ends 10 px shorter, over the buried contact of `amr_eq_r3` (below) |
| 6330-6400 | the q line's arm to a pad (12957,6348) and a poly south: q leaves the slice |

A fifth rail (VSS, x 12998-13044) stands east of the last slice with the two lands that the
slice's east-side pull-downs end on (`east.png`).

The slices interlock: the pull-down of inverter 2 (T3), the q pull-down of the NOR (Tq1) and
the series pair use the VSS lands of the **next** slice east, across an open gap (x 12925-12995
in c3) in which two polys run north-south (PE = q, PF = the outer line).

## Logic of the slice (c3's coordinates; names of bit 7)

Traced (every device seen on a 3-6x sub-pixel median of the copies, `tools/cdp1_sr.py`, and
the overlay checked on each column; W/L as extracted):

```
T1    73/22   pass     gate wr_r3        data line (inner metal, contact (12692,5640)) <-> r3_b7_a
T2    58/22            gate r3_b7_a      vss <-> r3_b7_n2
L1    25/59   load                       r3_b7_n2     (gate tie: box at the end of the n2 band)
T3    58/22            gate r3_b7_n2     r3_b7_q <-> vss (land of the next slice)
L2    26/56   load                       r3_b7_q      (gate tie: box (12927-12951,5721-5751))
hold  24/77   gate vss (poly band on the VSS rail, contact (12631,5858))   r3_b7_a <-> r3_b7_q

To1   40/26            gate c (outer line, pad (12782,5928))    r3c_b7_nor <-> vss
Tq1   38/23            gate r3_b7_q (PE)                        r3c_b7_nor <-> vss (next slice)
L3    22/54   load                       r3c_b7_nor
Tx    38/25            gate r3c_b7_nor   r3c_b7_x <-> vss
Tc2   70/21            gate c (PF, from the outer line's pad (12784,6112))   r3c_b7_x <-> mid
Tq2   70/21            gate r3_b7_q (PE)                        mid <-> vss (next slice)
L4    30/44   load                       r3c_b7_x     (gate tie: box (12661-12695,6054-6088)) (30/32 until run 6 drew the block to its east end)
big  260/25            gate r3c_b7_x     amr_eq_r3 <-> vss     (156/26 in c0: its gate's east side is 42 px further west; 241/25 until run 3 redrew the east corner; 236/25 and 132/26 until run 6 drew the channel's west 24 px, review round 11)
load  69/36   (c0 only)                  amr_eq_r3
```

```
r3_b7_a    = data bit 7 while wr_r3 is high; held by the weak q -> a device otherwise
r3_b7_n2   = NOT r3_b7_a
r3_b7_q    = NOT r3_b7_n2
r3c_b7_nor = NOR(c7, r3_b7_q)
r3c_b7_x   = NOT(r3c_b7_nor + c7 . r3_b7_q)  =  c7 XOR r3_b7_q
amr_eq_r3  = NOR(r3c_b4_x, r3c_b5_x, r3c_b6_x, r3c_b7_x)     high when c = R3 bits 4-7
```

c4..c7 are the outer lines (`cdp1`'s through lines y 4544, 4588, 4632, 4676), which are the
counter bits `c4l0` ... `c4l3` (the section "The inputs and the match line's route" below). In every column each has exactly two
contacts in the slice, both to poly (green patch in the clean shot, no specks), and none to
diffusion: **inputs here**, not outputs as the first survey assumed.

**Where `amr_eq_r3` leaves (2026-11-17 13:20; drawn).** The review found that c0's outer metal
(x 11601-11621) ends on an outlined box and that a poly leaves the box. The box
(11601-11628, 6286-6307) is a **buried contact on the line `amr_eq_r3`**, and the outer
line has no connection there:

- under that metal the clean shot is flat tan (protected diffusion) from y 6243, the top of
  the line, to y 6305, the bottom of the box, crossed by two dark lines only (y 6276, where
  the line's south edge is in the other columns, and y 6287, the box's north side, which
  runs on east as the south edge of the line where it is stepped down, x 11640-11800): the
  box stands on the line's diffusion (`cache/scratch/amr/b5a.png`, `b5b.png` there at 5x in four
  shots; `cache/scratch/amr/z1.png` at 8x);
- inside the box: tan, no specks and no green patch. Beside known contacts at the same zoom
  (`cache/scratch/amr/cmp1.png`): a metal contact to diffusion has specks ((11521,5640)), a metal contact to
  poly a green patch ((11611,5928), (11613,6112), (11786,6348)); the box has neither;
- the metal is not widened over the box, and the dark stretch across it (12 px, y 6278-6289,
  the same in both metal shots) is what a buried contact's outline prints through a metal:
  10-12 px at the tie boxes (y 6106-6135) under the four data lines. So the metal goes on
  over the box and ends at y ~6305, 10 px short of where it ends on field in c1..c3;
- a poly leaves the box south (salmon bar y 6312-6320 in the metal's margin, then orange in
  both chip-2 shots), turns west at y 6338-6356, passes under c0's VSS rail and under the thin
  metal of `rst_cnt` (x 11396: no pad, no patch, metal unbroken, `cache/scratch/amr/z2.png` at 6x) and ends on
  a pad with a contact (11350,6347). From there: the section "The inputs and the match line's route" below.

The other reading, a metal contact from the outer line to the line's diffusion, would make
c0's compared bit the comparator's own output; nothing in the four shots supports a contact.
The piece of diffusion between the line and the box is `?D` (the two dark lines across it
are not explained in full); the buried contact is drawn firm.

`tools/unsure.py --equations`: the latch equations (`n2`, `q`) are FIRM for c1..c3 (c0's
`r3_b4_n2` DEPENDS on its `?P` gate run, which the review saw plainly at 3.4x); `nor`, `x` and
`amr_eq_r3` DEPEND on `?` items (Ambiguities 1-5). (2026-12-12, run 3: all of these are FIRM now but
bits 6 and 7's `nor` and `x`, which depend on `bust`'s two `?P` rows only.)

Traced: the outer lines are the 4-bit counter `c4l` (the section "The inputs and the match line's route" below). Believed: that
this counter is the datasheet's vertical sync width counter, which makes `amr_eq_r3` "sync
width reached". Two metals look like
leftovers of a through-track layout: the metal x 12735 has one contact (to `n2`,
(12742,5759)) and the metal x 12957 one (Ambiguity 3); neither takes its net anywhere. (2026-12-12, run 3:
the metal x 12957 has no contact at all and floats: `r3_b#_mfloat`, "Run 3", piece A.)

## The column at x 11490: the line's load

East of that column's VCC rail the rail has a pad with a contact (11690,6186) (ring in both
metal shots, `mb.png`, `c0b.png`) on a diffusion land (11677-11718, 6150-6221). A band runs
east from it under a poly block (11746-11782, 6136-6252; orange in both chip-2 shots) to a
region that turns down into the line: a depletion load, W/L 69/36. The block's foot stands on
the line in an outlined box (11760-11790, 6249-6280): the gate tie. One copy only, read at 3-4x
in four shots (`c0c.png`, `c0d.png`, overlay `c0o.png`).

## Method (for the next reader)

The four-copy plain median was too blurred; `tools/cdp1_sr.py x y w h --offsets "0,0 -390,0
-781,0" --layers acid1b,metal --up 4..6` (sub-pixel aligned median) at 125-160 px windows made
every junction under metal readable. `tools/classmap.py` and `tools/railprof.py` (text) gave
the diffusion / gate / field runs under each metal: good under metal, **wrong in the open gaps**
(they call open poly "dark" and open field "diffusion") and unreliable for channel against
poly-over-field (the comparator's `nor` poly reads "poly over field" where it is a gate). In
the open gaps the chip-2 shots decide: poly is orange in both. Views: `cache/scratch/amrc/`.

## Ambiguities

1. **Three joins lie under the 17-28 px gap between two metals**, where the clean shot shows
   only a dark bar: To1's source to the VSS arm ((12710-12726, 5938-5958): by elimination, that
   diffusion has no other exit); the `x` arm to the strip of the series pair ((12754-12770,
   6072-6110): the bar spans exactly the two pieces' heights, and below it the gap is green
   field, `j12.png`); the big pull-down's VSS diffusion to its land beside the rail
   ((12656-12684, 6176-6208): outline seen). All `?D`. What would settle them: the same
   spots in a shot of a die with the metal stripped and no residue, or the simulation.
   **Resolved 2026-12-12 (run 3, pieces B and C): all three are one diffusion, firm.**
2. **L3's gate tie.** The load block's poly goes north in the open gap into a green box with a
   ring at (12882,5927) on the edge of the `nor` arm, and beside it, under the q line, is a box
   with a heavy outline (12900-12925, 5932-5962). One of them is the buried contact: `?B` on
   the first, `?P` for the second. The q line shows a bright block between dark bars over the
   second box in both metal shots, but the clean shot has neither the green patch of a poly
   contact nor the specks of a diffusion contact there (`k34.png`): read as no contact. If it
   were one, the load's gate would be q, which gives no sensible gate.
   **Resolved 2026-12-12 (run 3, piece B): both are lobes of the tie, firm; no contact of the q line.**
3. **How q reaches PE.** PE's head lies on the east arm of the q land in an outlined box
   (4x median, `cache/scratch/amrc/z8.png`): `?B`; the short metal x 12957 has a bright block over the same box
   (`mo1.png`, `mo34.png`): `?C` (butting). Either alone makes PE = q. A second bright block
   on that metal at y 5857-5877 has no contact patch in the clean shot: not drawn.
   **Resolved 2026-12-12 (run 3, piece A): the box is a buried contact, firm; the contact is not there.**
4. **East of the big pull-down's east side** (x 12881-12906, y 6176-6250, open gap): an
   outline that runs down into the line; its colour is not readable. `?D`; without it the
   pull-down is 203/25 instead of 241/25.
   **Resolved 2026-12-12 (run 3, piece C): a diffusion strip x 12886-12903, firm; the pull-down is 236/25.**
5. **In c0, is PF separate from the load block below it?** Both are at x 11757-11782; PF's
   foot (y 6124) and the block's head (y 6136) are 12 px apart, with PF's green end-rim between
   (`c0d.png`). Drawn separate. If they were one poly, c0's outer line would be `amr_eq_r3`
   itself, and the comparator would have three bits and a feedback, which fits nothing.
   **Resolved 2026-12-12 (run 4): two polys, firm.** Plain ground of 8 px between two edge lines, in five shots.
6. c0's bottom run of `wr_r3` (T1's gate there) and its west corner are seen only at 1.4x: `?P`.
   **Resolved 2026-12-12 (run 3, piece D): seen at 3.3x and by profiles, firm.**
7. The VCC rail is drawn as one straight path x 12816-12870; between y 5705 and 5770 its east
   edge is cut back diagonally to x 12852 (`mt.png`). No contact is affected.
   **Resolved 2026-12-12 (run 4, review round 9): a notch x 12860-12870 on y 5705-5772, and a step of the west edge at y 5828, at all four copies; drawn.** Geometry only.

## The two lines of each slice north to the bus (first survey; the outer line turned out to be an input)

Each full slice has two vertical metals (x 12693 and 12782 in c3, -390 per column) that
run from y 6312 up to a contact to poly at y 5585 (`follow.py` from each contact: metal
straight down, 750 px). Their contacts inside the slice: the inner line one, to the pass
transistor's land (y 5640); the outer line two, to poly pads (y 5928, 6112). From each top contact a poly runs north
under the wide supply metal (y 5200-5550) to a pad on one metal line of a 13-line bus
(y 4657-5177, 43 px apart):

| Column | Inner line (x 12693 - 390k) | Outer line (x 12782 - 390k) |
|---|---|---|
| c3 | `db_b7` -> bus y 5177 | bus y 4742 = `c4l3` (an earlier reading that this line ends on `ra_eq_r9` was wrong: `notes/blocks/r9m.md`, correction) |
| c2 | `db_b6` -> bus y 5135 | `c4l2` -> bus y 4696 |
| c1 | `db_b5` -> bus y 5047 | `c4l1` -> bus y 4657 |
| c0 | poly from about (11497,5590) diagonally north-east, then north along x about 11645 to a pad near (11645,5005) | poly from about (11580,5590) diagonally, north along x about 11725, then diagonally north-west towards the pad (11650,4500) of `rab`'s bit 0 (`wt.png`, image not kept): drawn: it is `c4l0` = `c4l0` (section "The inputs and the match line's route") |

The bus lines run west to the staircase of pads at x 11650-11700 and on under the wide
supply metal x 11280-11600 (the same cross-under as `rab`'s and the strobe's), and
east for 1,400-4,750 px to a staircase of ends at x 13544, 13546, 13848, 14238, 14630,
15020, 15280, 15584, 16146, 16926 (y 4787-5196), i.e. into the right datapath at its
390 pitch. (Superseded: this survey ended "None of these lines is drawn yet". They are drawn
now: the slices' polys north in `trace/amr.txt`, the bus lines in `trace/bust.txt`, "Not
done" item 6.)

(Withdrawn: an earlier version said here that the input of `rcs_mu`'s inverter is c3's
outer output. An independent review showed two poly hops on that route step one track,
and that input is R9's match: `notes/blocks/r9m.md`, correction. c3's outer line is
`c4l3`; where it goes west of `cdp1` is in `notes/blocks/bust.md`.)

## R3's write strobe runs through the slices (2026-11-17)

`wr_r3` (R3's write strobe; `rdp1` drew it ending at (13310,6385)) goes on north along
x 13327 to y 5628, west to a contact (13125,5628), and a poly (22 wide, y 5625-5647) runs west
from there across all four slices. In each slice it detours south around the data line's
contact land: down the 28 px gap between the outer line and the metal x 12735 (x 12752-12772),
west along y 5667-5690 across the land's lower part (**the gate of T1**), and up again at
x 12642-12665 under the VSS rail's edge. The west corner is seen end to end on the 5x median
(`cache/scratch/amrc/t_12575_5600.png`); the east leg is an orange band from y 5622 to 5695 in both chip-2
shots in all four columns (`wl.png`). Drawn firm for c1..c3 and c0's leg; c0's bottom run and
west corner `?P` (Ambiguity 6). `tools/unsure.py` no longer lists `wr_r3`.

(The 4-bit counter in the left array, `c4l`, does not enter `amr` from the west at
y 6157-6280: open field there. It arrives on the four outer lines, through `cdp1`'s through
lines: the section "The inputs and the match line's route" below.)

## Run 2 (2026-12-12): the band at the foot of the slices, `r3_hi_zero`'s driver

Region x 11400-13050, y 6400-6600: the Queue row's "band at the foot of the slices" (`busl` run 19 found it
undrawn). One gate group, 5 transistors, drawn whole (`trace/amr.txt`, the section "Run 2"; cell `amr_zpd`
with master b6 and copies b7, b5; column b4 by itself). Full extraction with it: 2,449 nets, 5,113 transistors,
0 errors, 0 warnings.

**What it is (traced).** `r3_hi_zero` = NOR(`r3_b4_q`, `r3_b5_q`, `r3_b6_q`, `r3_b7_q`): high when R3's bits 4-7
are all 0. FIRM by `tools/unsure.py --equations r3_hi_zero`. With `tla`'s selector (`tla_w3417` =
NOT((`amr_eq_r3` AND NOT `r3_hi_zero`) OR (`c4l3_co` AND `r3_hi_zero`)), firm there but for the thin metal's `?M`
stretches) this is: with R3's high nibble zero the selector passes the 4-bit counter's carry out, otherwise its
match with the nibble. **Believed, not traced:** that this is the data sheet's "0 means 16" for the vertical
sync width (it needs `c4l` to be that counter, which the photos do not say by themselves).

**Inventory.**

| Piece | Where | What |
|---|---|---|
| band | y 6504-6523 inside a slice, y 6514-6535 between slices and under the VSS rails, y 6527-6547 west of x 11692; x 11438 to 13042 | one diffusion; both ends closed and rounded under a VSS rail, no contact (as `amr_eq_r3`'s line) |
| pull-down b5, b6, b7 (`amr_zpd`) | gate row y 6478-6498, x 12390-12617 in b6 (b7: +390, b5: -391) | source box y 6441-6473 north of the row, one diffusion with the land of the VSS contact (12627,6438) under the next rail east; the band south of the row and, as a strip x 12370-12390, up the west side of the arm to y 6441 (review round 7). W/L 254/20 as drawn |
| pull-down b4 | gate row y 6478-6498, x 11655-11859 | the same in another layout: the arm of the gate lies in the open east of the VCC rail, beside the box; the active area ends at x 11846 and the row 13 px further east, under the middle of the VSS rail (round 7; 20 px further in than in b5-b7); VSS contact (11850,6440). W/L 165/20 |
| q poly | b6: column x 12558-12581 from the slice's pad (12567,6348), west along y 6412-6429, arm x 12390-12409 south under the VCC rail, into the row | b4: column x 11778-11800, west along y 6415-6432, arm x 11655-11672 |
| load | plate x 11537-11575, y 6400-6497 (poly in the open); diffusion x 11513-11645, y 6412-6481 | VCC contact (11615,6444) on the jogged VCC rail of column b4; the strip x 11513-11530 down to the band; W/L 69/38 |
| tie | box (11529-11561, 6501-6539) at the plate's foot | heavy outline, lighter centre, no pits; in the open |
| exit | `busl`'s box (11690-11716, 6540-6578) | the band turns south at x 11683-11714 onto `busl`'s tongue |
| rails | VSS x 12628 - 390k (48) and x 13021; VCC x 12804 - 390k (52) below the jog y 6362-6418 (y 6362-6410 in b4) | ports at y 6600 |

**What decides each connection** (views in `cache/scratch/amr/`: `s1_w`, `s1_e` 1.55x three shots; `s2_b6` 2.9x;
`s3_b6w`, `s3_b6e` 4.2x three shots; `s4_b4` 2.75x; `s5_b4load` 4x; `s6_tie`, `s6_tie1` 5.2x five shots; `s7_b4gate`,
`s8_b4band` 4x three shots; `s9_wend`, `s9_eend`; overlays `o1_b4`, `o1_b6`, `o2_b5`, `o2_b7`):

1. *The classes.* `tools/px.py col 12520 6400 6600 3 acid1b,acid,metal`: chip 2's stripped shot has red minus
   green 19-22 on the source box, 28-47 on the row (orange; blue 57-63 in the metal shot), 14-25 on the band,
   -5..0 on the large area south of the band. The outlined areas north and south of the band between the rails
   (`busl`'s "outlined areas") are field: `px.py pt` at eight of them gives red minus green 1-5 in that shot against
   18-24 on box, band and strip; `tools/opendiff.py 11400 6400 13060 6600`: none.
2. *q poly to the gate (b5-b7).* Under the VCC rail the clean shot has salmon from the row y 6412-6429 down the
   arm into the gate row. Across the arm both metal shots have ONE dark line, y 6436-6442, and are bright at
   y 6428-6434, where 24 px further east (beside the arm) the row's south edge and the box's north edge make
   14 px of dark (`px.py col` at x 12009, 12400, 12790 against x + 24, in the three slices). So the poly is one
   piece from the row into the arm, and the line under the arm is the active area's north edge running on west (it
   ends 22 px west of the arm, where the band's strip closes: round 7): the arm
   lies on active area and is gate too (the clean shot is brighter on the arm, 248/176/130, than on the
   row over field, 222/166/118). `tools/eof_tee.py` on the row, the arm, the gate row and the column: no hit but
   the drawn joins.
3. *q poly to the gate (b4).* All in the open: orange in both chip-2 shots from the column round the corner
   (11655-11672, 6415-6432) into the row (`s7_b4gate`). Between the arm and the box 15 px of dark (two lines:
   `px.py row 6457 11645 11700 3`), and the box's west corners are rounded at x 11680: the arm is over field.
4. *Source box to VSS land.* `px.py row 6457 12380 12670 4`: diffusion from x 12416 to 12652. At the rail's west
   edge the clean shot has one bar at x 12593-12598 (the margin's) and tan from x 12600; chip 2's metal shot is
   plain to x 12600 and has the rail's edge line at x 12601-12607: no room for a gap. `tools/amr_band.py h 6457 ...`
   in the four slices shows the same pair and nothing else (b7: a blot at x 12931-12938 in the clean shot only).
5. *The band is one piece.* `tools/amr_band.py` along its centre line in eleven runs (h 6524 11430 11520; h 6537
   11505 11700; v 11698 6495 6585; h 6513 / h 6524 alternately east to x 13050): the only lines across it are the
   rails' edges (chip 2) with their margin bars 8-10 px outside (clean shot), the tie box's own outline, and the
   top line of `busl`'s box (y 6540-6549 in chip 2, y 6533-6537 in the clean shot, which lies about 5 px north of
   chip 2 here).
6. *The turn onto `busl`'s box.* The strip's south edge line turns south at (11715,6527) and runs down as the box's
   east side; the west band's north edge turns north at x 11680 and ends at the strip's; `px.py row 6532 11664
   11722 3`: plain diffusion from x 11667 to 11709 in both chip-2 shots.
7. *The load.* VCC contact (11615,6444): polygonal ring in both metal shots, pits in the clean shot, rainbow ring in
   chip 2's stripped shot. The plate is orange in both chip-2 shots and has the diffusion's south edge across it at
   y 6480; west of it the strip (red minus green 14-23, `px.py col 11524`) runs down to the band
   (`tools/amr_band.py v 11520 6405 6550`: clear from y 6442 to 6545). The tie box is seen in all five shots with a
   closed heavy outline and a lighter centre; it stands in the corner of strip and band, the band's south edge line
   running on 8 px below it.
8. *No contact at the band's ends, the row's end caps or on the q poly under the rail.* `tools/textmap.py 11430
   6500 11500 6548 2` and `12990 6470 13052 6546 2`: the rail is bright across the band between its two edge lines,
   no ring, and the clean shot has no hole. A row's end cap is 14 px of poly under the rail's edge (dark, a sliver,
   dark in the metal shots: the rail's edge and the poly's end).

**Geometry not settled (no connection depends on it).** The line inside each row's end cap (x 12606-12609 in b6), read as the active area's east edge;
the strip's width beside the plate (it is about 6 px wider below y 6470).

## Run 3 (2026-12-12): the slices' fifteen uncertain items, re-read at their own places

A batch of re-reads in four pieces (2026-12-12 17:45 +0000; Tom Seddon's session, unattended; Claude Fable 5.2).
The items were read on 2026-11-17 from sub-pixel medians of three copies; here each is read in single copies, at
every copy, in up to five shots, against a control of the same kind in the same cell. Coordinates are bit 7's
(the master); the copies are at -390, -781, -1171. Views are in `cache/scratch/amr/` (`r3_*.png`;
`tools/amr_grid.py` makes them: one rectangle at several copies in several shots). The metals of the master
slice, west to east: VSS rail x 12604-12652, data line 12687-12699, n2 metal 12725-12745, outer line
12776-12788, VCC rail 12816-12870, q line 12898-12922, the short metal 12946-12968.

**Result: no `?` item is left in `trace/amr.txt`. Fourteen items are firm; one is removed.** The one change of
a connection: the short metal x 12957 is no longer part of `r3_b#_q` (its contact is not there), and is a net of
its own that touches nothing, `r3_b#_mfloat`. No equation changes. The big pull-down is 236/25 (was 241/25).

### Piece A: how q reaches PE (Ambiguity 3)

`?B 12946,5824:12976,5850` is `B`; `?C 12957,5837` is removed. `r3_A.png` (the four copies in four shots, 4.6x).

- The box: a heavy frame x 12945-12973, y 5822-5850 at the end of the q land's east arm, PE's poly leaving it
  south, in all four shots at all four copies. Its centre in the clean shot is tan at every copy
  (193-200/174-178/127-130; `tools/t.sh amr px.py row 5837 12938 12982 3 metal,metal1,acid,acid1,acid1b`, and
  the same at each copy's x), as the centre of the cell's firm tie box under the data line is (200-202/174-180/
  123-136; `px.py row 6120 12680 12722 3 ...`).
- No contact of the short metal on it: a contact on poly has a green hole in both chip-1 stripped shots (the
  outer line's pad (12782,5928): clean 176-181/188/111, the fringed shot 152-162/197-202/110; `px.py row 5928
  12766 12800 3 ...`), a contact on diffusion has pits in chip 2's stripped shot (the q line's (12906,5822):
  44-75; `px.py row 5822 12890 12924 3 ...`). The box has neither at any copy (the fringed shot 180-189/155-172/
  110-127; chip 2's stripped shot varies by copy, pale to orange, without pits; b6's dark speck in the clean
  shot is absent from the fringed shot of the same die). The metal keeps its width (18 px bright at the box as
  beside it), and bright between two dark bars is what a metal over a box shows (trap 27).
- The metal has no contact elsewhere: over the q diffusion (y 5705-5760) the stripped shots are plain, and what
  dims the metal there is the east outline of L2's tie box under its west half (`r3_A2.png`); its top end at
  y 5620 is over `wr_r3`'s poly with no pad (`r3_A_short.png`). So it floats: `r3_b#_mfloat`.

### Piece B: L3's gate tie and To1's source (Ambiguities 2 and 1)

`?B 12874,5918:12898,5928` and `?P 12897,5932:12926,5964` are the two lobes of one tie, `B 12874,5918:12898,5942`
and `B 12897,5930:12926,5964`; `?D 12710,5938:12726,5958` is `D`. `r3_B1.png` (four copies, four shots, 3.9x).

- In the open gap between the VCC rail and the q line (`px.py col 12887 5892 5974 3 metal,metal1,acid,acid1,acid1b`):
  the `nor` arm's diffusion to y 5917 (chip 2's metal shot plain, blue 84-89), a line, a framed cell y 5926-5936
  (plain between two dark bands in both metal shots, 150/148/85; green in the clean shot, 101-129/112-164/66-74),
  a line, the load block's poly from y 5942 (orange, blue under 60). No poly colour lies on the cell: it is a
  buried contact's centre in the open (trap 24), between the block's end and the arm.
- Under the q line beside it (`px.py col 12910 ...`): the arm's tan to y 5928, a ring of 12 px (dark, a sliver
  167/144/108 that is not the pink of field under metal, dark), a framed box with a tan centre y 5944-5957
  (183-187/163-173/108-122), a line, pink field from y 5970. Across it (`px.py row 5949 12866 12932 3 ...`): the
  block's poly to x 12893, a line, the centre x 12908-12917 with no hole in any stripped shot (clean
  195-203/171-175/121-129, the fringed shot 186-194/162-168; the q line 18 px bright as at y 5928: no contact of
  the q line), a line, then **field** x 12929-12944 and PE from x 12950 (`px.py row 5949 12920 12998 3
  metal,metal1,acid,acid1b`): PE does not reach the box. The copies' centres: clean 201-212/178-180/125-143.
- Drawn as one buried contact in two lobes, with a tongue of the arm and a tab of the block under the q line.
  Whether it is one window or two is not seen; both lobes join the block's poly to the arm, and nothing else
  touches either. The same build as b4's load tie (piece D).
- To1's source (the gap between the data line and the n2 metal): `px.py row 5948 12686 12740 3
  metal,metal1,acid,acid1b` has plain ground x 12713-12722 with no edge line of its own in both metal shots and
  the clean shot tan up to both margins, as on the row where T1's wide diffusion certainly crosses the same gap
  (`row 5657`); where field lies in that gap (`row 5892`, west of To1's column) the clean shot is green
  (104-145/148/92-118) and an edge line stands in the gap. `px.py col 12712 5860 6030 4`: green field above and
  below the join in the same gap. The copies read the same (`row 5948` at each).

### Piece C: the x arm, the pull-down's land, the pull-down's east corner (Ambiguities 1 and 4)

`?D 12754,6072:12770,6110` is `D 12752,6076:12770,6110`; `?D 12656,6176:12684,6208` is `D 12656,6183:12684,6208`;
the three `?D 12852,6176:12906,6250` are `D 12852,6181:12904,6250` (and at -390, -781). `r3_C3.png`.

- The x arm (gap between the n2 metal and the outer line): `px.py col 12760 6050 6134 3 metal,metal1,acid,acid1b`
  has green field (clean shot) to y 6068, an edge line, one plain piece y 6077-6108 with no line across it in
  either metal shot (148-181/134-143/77-89), an edge line, green field. The arm's tan under the n2 metal reaches
  it at its own height (`row 6101`), the strip's tan under the outer line at its own (`row 6081`). The same at
  the three copies (`col` at each).
- The land (gap between the VSS rail and the data line, 35 px, so open ground shows): `px.py col 12670 6110 6230 4`
  has field y 6122-6170 and diffusion y 6186-6206 in the same column (chip 2's stripped shot red over green by
  -9..8 against 11-27; clean shot red equal to green against red over green by 30-55; chip 2's metal shot by 20
  against 40), an edge line between. `row 6192`: the only lines in the gap are the two metals' own edges (the
  rail's as wide as on the field row `row 6130`). The same at the three copies.
- The east corner: east of the gate's east side a strip x 12886-12903 lies in the gap beside the q line and under its edge.
  `px.py col 12892 6130 6290 5 metal,metal1,acid,acid1b`: field to y 6170, an edge line y 6175-6180 in both metal
  shots, one piece y 6185-6270 down into the line with no line across it (chip 1's metal shot 159-170 against
  141-148 on the field north of it; chip 2's stripped shot red over green by 15-25 against 0; the clean shot red
  over green against green), an edge line y 6275-6280, field. Under the q line the clean shot is pink (field).
  The gate's east side is channel: its poly is as bright in the clean shot (R 229-245, `px.py col 12866`) as the
  channel side (236-238, `px.py col 12782`), where the top side over field is 201-225. The same at b6 and b5.
  The strip's east edge is at x ~12904, under the q line's west edge (the clean shot has a tan stripe x 12898-12900
  and a dark line x 12904-12906 before the pink of field, `px.py row 6205 12884 12914 2 acid1b,acid1,metal --r 0`;
  first drawn here to x 12898, corrected by review round 8).

### Piece D: the column at x 11490 (Ambiguity 6; the load's tie, the line's step, two joins)

- `?P 11602,5679 x11482 y5636 x11445` (the strobe's bottom run and west corner, T1's gate in b4) is `P`:
  `r3_D1.png` (b4 beside b5, three shots, 3.3x, trace outlined); `px.py col 11481 5616 5700 4 acid1b,acid` has
  salmon without a break down the corner leg; `row 5636 11434 11500 3` the stub's end at x 11446 with the rail's
  field west of it; `row 5679` the active area's edge at x 11492-11502, as b5's at x 11887.
- `?D 11636,6248:11662,6284` (the line's step) is `D 11628,6264:11662,6284`. In the gap between the outer line
  and the VCC rail the west piece (y 6248-6276) ends at x 11636: an edge line in both metal shots and green
  field east of it (`px.py row 6257 11598 11668 3 metal,metal1,acid,acid1b`); the east piece's north edge is
  y 6264 from x 11638 (`row 6264 11622 11658 2`, `col 11641 6240 6296 3`); between the two there is no line
  (`row 6269`, `row 6273`, `col 11631 6226 6300 4`). One diffusion with a step. The cell's own `D` reaches
  15 px into the field corner there (the cell is shared; not redrawn; same net).
- `?D 11714,6152:11728,6220` (the VCC land to the load's band, a 17 px gap between the rail's pad and the q line)
  is `D`: `px.py col 11720 6120 6250 5 metal,metal1,acid,acid1,acid1b` has the land's two edge lines crossing the
  gap (y 6150-6155, 6220-6225), plain ground between them (chip 2's stripped shot red over green by 40-50
  against 5-30 on the field above and below; the clean shot not green, where the field is).
- `?B 11760,6249:11790,6280` (the load's gate tie) is `B 11760,6247:11790,6288`: a framed box x 11760-11788,
  y 6247-6288 at the block's foot, on the line, in the open, in all four shots (`r3_D3.png`, 6x). Inside it a
  cell that is plain between two dark bands (x 11766-11784, y 6252-6266) below the plate's end, whose orange stops at
  y ~6243 (the plate is drawn to y 6246 and its foot into the cell since review round 8): the build of the west lobe of
  L3's tie. One copy.
- `?D 11604,6266:11626,6305` (the line to the exit box under the outer line's foot) is `D`: the "two dark lines
  not explained" are the ring of the box's entry side. `px.py col 11612 6238 6322 3 ...` (under the metal) and
  `col 11622 6260 6316 3 acid1b,acid1,acid` (its east margin): the line's tan, a dip at y 6277, a sliver that is
  tan (178/167/127) and not the pink of field under metal, a dip at y 6286, the tan centre, 12 px in all. The
  cell's firm tie box under the data line has one dip there (`col 12695 6086 6142 3`); L3's box under the q
  line has the same two with a sliver.

### After run 3

Extraction, `amr` by itself: 42 nets, 62 transistors (the 4 errors are the contacts whose metal is in
`trace/bust.txt` and `trace/amrw.txt`); every file: 2,449 nets, 5,113 transistors, 0 errors, 0 warnings.
`tools/unsure.py --equations`: 1,234 of 1,544 firm; `amr_eq_r3`, `r3c_b4_nor`, `r3c_b4_x`, `r3c_b5_nor`,
`r3c_b5_x` FIRM; `r3c_b6_*`, `r3c_b7_*` DEPEND only for the names `c4l2`, `c4l3` (`bust`'s two `?P` rows).

## Run 4 (2026-12-12): three places doubted without a `?`, re-read

A batch of three re-reads (2026-12-12 18:30 +0000; Tom Seddon's session, unattended; Claude Fable 5.2): what run 3
left under Not done 3 and 4. No connection changes; one piece of geometry does (the VCC rail's outline). Views in
`cache/scratch/amr/` (`r4_*.png`).

### 1. b4's q line beside the rail's pad (x 11727-11751, y 6145-6235): present, plain metal, no contact

The stretch is where the q line crosses the band from the rail's VCC land to the load (y 6150-6221) and lies half
on the load plate's west edge (x 11745). Review round 8 saw no bright body there in either metal shot.

- **Why the body is dim** (`px.py row 6170`, `6186`, `6205` `11664 11830 3`, five shots): across the line both metal
  shots have three dark lines, at x 11730-11733, 11742 and 11751-11754, with two slivers of about 8 px between
  (chip 2 136-195 red against 185-227 on the plain line at y 6130 and y 6245). The outer two stand at the x of the
  line's own edge lines on the plain rows above and below; the middle one is the plate's edge underneath (the
  clean shot has its red outline at x 11745). It is trap 19's picture: a metal half on a poly column.
- **The two edge lines are the metal's own** (`tools/eof_edgepair.py 11731 11753 6140 6230 --shifts="-8,-5,-3,3,5,8"`):
  both on 88 of 91 rows in chip 2 and on 88 of 91 in chip 1 (the other three rows have the east one), spacing
  22-23 px with no row of 25 or more (no pad); pairs moved by 5 or 8 px are found on no row. The control of trap
  27(b), the same test on the clean shot (`--layers acid1b`): neither line on any of the 91 rows, so no feature
  underneath has a line at those x (the band under the line is one plain diffusion there, the plate's edge is
  between them). Plain stretches of the same line: both or the east one on every row (y 6030-6090, 6228-6260).
- **Chip 1's metal covered it**: the clean shot under the line is protected tan over the band (196-200/179-183/
  124-138 at x 11730-11736, as under the pad at x 11682-11712) and bright salmon over the plate's west 10 px
  (242-247/160-186 at x 11748-11754), where the plate in the open east of it is dark red-brown and the band in the
  open east of the plate is mauve (146-182/112-127/90-110). The fringed stripped shot of chip 1 shows the same
  footprint (`r4_q_a.png`).
- **No contact** (it would join `r3_b4_q` to vcc): the metal keeps its width; the clean shot down the west half
  is flat, 199-203/178-187/124-133 from y 6158 to 6212 with no pit (`px.py col 11734 6146 6226 2 acid1b,acid1 --r 0`),
  where the pad's own contact has pits (col 11692: 179/159/110 at y 6172-6178, 135/114/95 at y 6188-6194).
  `tools/eof_greenw.py 11731 11753 6140 6230` finds one green patch, 6 px wide, on y 6211-6218 against the band's
  south edge line; the same green lies at y 6214-6218 under the pad (col 11692), so it is the band along a
  diffusion's south edge, not a hole.
- What is not excluded: a break of the metal inside the two edge bars of the band (y 6148-6152, 6219-6224; 6-8
  rows each), as at any edge a metal crosses.

### 2. b4's PF and the load plate (Ambiguity 5): two polys

`px.py col 11764 6096 6156 2` and `col 11772` (five shots; both in the open): PF's band is orange to y 6114, an
edge line stands at y 6118-6122, then **plain ground on y 6124-6130** (chip 2 138-170/133-148/82-96 and chip 1
119-145/109-126/49-78, where the poly on either side has blue 55-75 and chip 1's green 64-90; chip 2's stripped
shot red equal to green, 121-156/126-151, against red over green by 40 on the poly; the clean shot khaki between
the two polys' green rims), an edge line at y 6134-6138, and the plate from y 6142. Under the q line (`col 11749`):
salmon, a red outline at y 6116-6118, **pink field on y 6120-6134** (192-199/102-119/110-124), a red outline at
y 6136-6138, salmon. Two edge lines with ground between, in the open and under the metal: two polys (trap 32).
The load's gate is tied to the line (`amr_eq_r3`) by its own box and nothing else.

### 3. The VCC rail's outline (Ambiguity 7): two steps, drawn

The rail is drawn as a polygon, `M [ 12816,5627 x12870 y5705 x12860 y5772 x12870 y6335 x12824 y5828 x12816 ]`
(corners not resolved, drawn square). The same at all four copies:

- **East edge, a notch on y ~5705-5772.** Rows 5716 and 5740 (`px.py row Y 12852 12882 2 metal,metal1,acid1b --r 0`,
  and the same at -390, -781, -1171): the bright body ends at x 12856-12858, the edge line stands at x 12862, and
  east of it is orange open poly in both chips (L2's pad), with no line at x 12874, where the edge line stands on
  rows 5650, 5780, 5800 and 5860. The clean shot is open (dark red-brown) from x 12864 on row 5716.
  *Corrected 2026-12-12 (review round 9): the notch begins at y ~5705, not y 5676 as first drawn.* On y 5676-5700
  the rail has its full width over the west 10 px of L2's block: the edge line is still at x 12874, the sliver
  x 12864-12870 west of it is metal in chip 1 at the three copies (row 5688: 147-223/122-192/52-100, against orange
  poly 107-162/53-97 east of the line), and the clean shot is protected salmon out to x 12878. The master's sliver
  is the dimmest (chip 1 120-132/52-58), which `px.py col 12866` had read as open poly. The line at x 12861 on
  those rows is the land's and the block's edge under the metal. No contact there (salmon, no hole).
- **West edge, a step east at y ~5828** (found by review round 9). The edge line is at x 12810-12812 from the top
  to y ~5824 (body from x 12815) and at x 12818-12821 from y ~5830 to the foot (body from x 12824-12827):
  `px.py row 5815`, `5840`, `5870`, `5980`, `6320`, `6345`, `6358` `12800 12832 2 metal,metal1,acid1b --r 0`, and
  `col 12820 5806 5850 2` (metal to y 5822, the edge line running lengthwise from y 5830). The clean shot's
  protected colour begins at x 12808 on row 5815 and at x 12816-12818 on row 5870. So the rail is 54 wide above
  and 46 below; the four pieces at the foot (y 6330-6370) are drawn 46 wide too.

No contact, no net and no transistor is touched: the rail's two contacts lie inside both outlines
(`C 12825,5680`, x 12810-12840, above the step; `C 12847,6028`, x 12832-12862, below it), and
`tools/t.sh amr sameconn.py c0ae0fdc` and `.venv/bin/python tools/sameconn.py c0ae0fdc` both end
`connections identical`.

### After run 4

Extraction unchanged: `amr` by itself 42 nets, 62 transistors (4 errors: the contacts whose metal is in
`trace/bust.txt` and `trace/amrw.txt`); every file 2,449 nets, 5,113 transistors, 0 errors, 0 warnings.

## Run 5 (2026-12-17): the supplies round the slices, and R76

Four wiring pieces, no transistor. Edges from cuts across every stretch in both metal shots (`tools/px.py row` /
`col` at 4 px; metal is red over 165 and green over 118 on the mean of 17 px across the cut), each stretch seen in
a view with the trace outlined (metal shot and clean shot at 1.6-2.3x; the trunk also at 0.4x in chip 1's metal shot).
Drawn to the dark edge lines, about 3 px. None of these metals has a contact in the stretches drawn: the dark
blots on them lie at different places on the two chips, and the clean shot shows field (pink, green) and the
crossing polys, without a hole or pits.

### s1: the strip y 6600-6850 (`trace/amrs.txt`)

The seven rails that leave the slices are the seven rails below. Three go straight, four step east by a strap:

| Rail at y 6600 | Route | Rail at y 6850 |
|---|---|---|
| VSS x 11433-11481 (b4) | straight | x 11434-11478 (`eof` run 104, `wl`) |
| VCC x 11607-11659 (b4) | straight | x 11605-11657 (`eof` run 104, `wl`) |
| VSS x 11825-11873 (b5) | straight | x 11824-11876 (`mra` run 13) |
| VCC x 11997-12049 (b5) | strap y 6800-6853 east to x 12462 | x 12412-12462 (`mra`) |
| VSS x 12214-12262 (b6) | strap y 6714-6766 east to x 12744, then south | x 12696-12744 (`eof`, the unit over `mra`) |
| VCC x 12388-12440 (b6) | strap y 6628-6680 east onto the next VCC rail; ends there | (none of its own) |
| VCC x 12778-12830 (b7) | through that strap to the strap y 6714-6766, east to x 12982, then south | x 12930-12982 (`eof`, `mra`) |

Between the VSS strap y 6714-6766 and the VCC strap at the same height lies open ground, x 12746-12776, in both
metal shots (the poly row y 6735 is orange there). `slbus`'s five poly rows and the row of `rc_eq_r7`
(y 6814-6834) pass under rails and straps with no pad.

### s2: the VSS plane and its trunk

The plane of `rdp1` (y 5246-5562, east of x 13350) goes on west over the slices: south edge y 5565 to x 12826, then
y 5545; north edge y 5247 to x 13150, then y 5226. Its west edge is x 11290. There it turns **north as a trunk
x 11290-11610 up to y 2190**. 34 poly rows of the bus fields (y 2717-5183) pass under the trunk, eight poly columns
under the plane; none has a pad there. Two arms leave the trunk east: y 2833-2882 to x 11856, the foot of the VSS
rail of the VSYNC and HSYNC inverters (`eof`'s `M 11829,2197 y2850`), and y 3743-3793 to `tr1`'s upper rail
(x 11940).

### s3: the band along the top, and the VSS pad

`tlb`'s plane (drawn to x 7240) goes on east as a band y 2190-2506 to the trunk. Between x 8344 and x 10544 the band
is one with the metal round the **VSS pad** (8950,1100): the block y 1515-2200, the columns west and east of the
pad's four cut-outs, and the pad's square (x 8708-9223, y 842-1358) with an arm on each side. The bond ball hides the pad's middle; its arms are seen on all four
sides. East of it that metal is one with the VSS strip of VSYNC's output driver (`trace/pads_out.txt`). From the band hang
four rails: x 7747-7816 (`tc1`'s strap y 2975-3040), x 9138-9207, 9917-9986 and 10698-10766 (`cdp1`'s rails, from y
about 2950). The ground rail of the RES and LPSTB buffers (`trace/pads_in_top.txt`, y 1834-1886) turns south at x
7987-8033 into the band. Not drawn: the peripheral ring north of y 690 and what hangs from it (`padring`).

What it settles: `tools/amr_supply.py` follows drawn metal alone, without the rule that all metal labelled `vss` is one
net. One piece now holds the VSS pad, `tlb`'s plane, `tc1`'s, `cdp1`'s, `tr1`'s, `rdp1`'s and `mra`'s rails and the left
array's: 168 of the trace's `vss` labels. Before, those lay on 18 pieces. Still apart and joined by label only: 113
more `vss` pieces and 91 `vcc` pieces (`tools/amr_supply.py --list vss`), most of them output drivers and the lower
halves of rails. No drawn VCC metal reaches the VCC pad (9000,19850).

### r76: `c4l2`'s and `c4l3`'s rows across the crossing field x 6450-6970 (`trace/bust.txt`)

Both `?P` rows are poly from pad to pad and are drawn firm. `tools/px.py row 4654` and `row 4699`, x 6400-7000: in each
gap between the five metals that cross (x 6537-6583, 6613-6633, 6687-6737, 6789-6805, 6840-6884) both metal shots are
orange (chip 2 green 93-135, blue 38-65; plain ground beside it has blue 80-95) and the stripped shots red-brown; under
the metals the clean shot is salmon (212-227/163-178/113-128) without a line across but the metals' own edges. The rows
keep their height: y 4655 and y 4699 on both sides of every metal, with the rows above and below (y 4612, y 4740) at the
same spacing. No pad under any of the five metals.

The four end pads were drawn 5-33 px off their places and are moved: (6492,4655) and (6970,4655) for the upper row
(`c4l2`), (6447,4699) and (6928,4698) for the lower (`c4l3`). Each has a ring in the metal shot and a hole in the clean
shot; the metals that end on them are lengthened or shortened to match. The connections are the same.

With this `r3c_b6_nor`, `r3c_b6_x`, `r3c_b7_nor`, `r3c_b7_x` are FIRM; no equation changed.

### After run 5

Every file: 2,516 nets, 5,240 transistors, 0 errors, 0 warnings, as before the run; `.venv/bin/python
tools/sameconn.py 44bacdb`: `connections identical`.

## Run 6 (2026-12-23): Re-read item R16, every gate in the open re-read in the chip-2 shots

2026-12-23 12:20 +0000, a run of Tom Seddon's loop (Claude Fable 5.2). R16 asks for every gate or channel that was
decided from `tools/classmap.py` or `tools/railprof.py` where no metal lies above it to be looked at in the two chip-2
shots, where open poly is orange. The trap was found in this block ("Method" above: the two tools were used under the
metals, and the open gaps were read in the chip-2 shots), so little was expected, and one shape was wrong: **L4's block,
cut off at a metal's margin**. No connection changed.

**What "in the open" is here.** A slice is crossed by two rails and four thin metals (data line x 12687-12699, the n2
metal x 12725-12745, the outer line x 12776-12788, the q line x 12898-12922, in the master's coordinates), with gaps of
26-35 px between them, and has one wide open gap east of the q line (x 12922-12998: PE, PF, T3's gate). South of the
slices the band's pull-downs lie in the open between the rails, and the two loads' plates (x 11537-11575 and
x 11746-11782) in the open altogether. `trace/amrw.txt` and `trace/amrs.txt` hold no transistor.

**Method.** Text first, at all four copies:

1. `.venv/bin/python tools/wl_open.py 11400 5250 13050 6850 --cal` (the chip-2 shots' classes in the open against the
   drawn shapes): drawn diffusion s median 62, undrawn ground 29, drawn poly blue 59. 61 groups, read below.
2. `.venv/bin/python tools/amr_r16.py` (new, committed): 25 cuts in the master's coordinates, each run at the four
   copies with `tools/wl_edges.py` in the two chip-2 shots, and nine cuts of the band's pull-downs and the two loads.
   A cut along a gate's poly shows the diffusion's two edge lines crossing it; a cut across it shows its flanks.
3. `.venv/bin/python tools/amr_r16.py --gaps` (the same tool): the poly's extent within 9 px of a metal, where
   `wl_open.py` does not look, from the two metal shots (poly colour in both, more than 5 px from any drawn poly; drawn
   poly on plain ground). 17 groups.
4. Views: the east gap of all four copies in both chip-2 shots at 2.2x (`r16_east_metal.png`, `r16_east_acid.png`), c3's
   middle columns with the trace outlined on both at 2.6x (`r16_c3_top.png`, `r16_c3_bot.png`), L4 at 4.4x in four
   shots and at the four copies (`r16_l4_a.png`, `r16_l4_b.png`, `r16_l4_m1.png`, `r16_l4_ov.png`); all in
   `cache/scratch/amr/`.

**The finding: L4's load block** (node `x`'s load; `P 12720,6008:12756,6058` until this run). Its east end lies in
the 30 px gap between the n2 metal and the outer line and was drawn to the n2 metal's margin. In that gap
(`tools/amr_r16.py l4`, row 6037; `tools/t.sh amr wl_edges.py col 12761 5950 6140`):

| Copy | Poly colour in the gap, chip 2 | chip 1 | the line east of it |
|---|---|---|---|
| b7 | x 12754-12768: 171/137/66 | 143/88/44 | 12773 |
| b6 | x 12364-12377: 174/133/56 | (col: 142/85/39) | 12382 |
| b5 | x 11974-11987: 170/139/66 | - | 11992 |
| b4 | x 11585-11598: 155/120/56 | - | 11603 |

Down the gap at x 12761 the poly runs from y 6007 to y 6064 (strong lines: its ends) with two shallower lines across
it at y 6022 and y 6051, the load strip's two edges: the channel goes on under it. North of it the gap holds field
(149/145/81; clean shot green), south of it the x arm's strip from y 6072. The line at x 12773 is the outer line's
west edge line; under that metal the clean shot is flat tan (196/176/131: the strip, no poly), so the block ends at
x 12770 +- 3. Drawn so: `P 12720,6008:12770,6058`, W/L 30/44 at each copy (30/32 before). The gap scan lists the same
four places and nothing else of that kind (below).

**The second shape**: the band of `amr_eq_r3`'s load (b4) has its east edge at x ~11804 on y 6152-6221 (a line at
x 11804-11805 on rows 6170 and 6200, field between it and the next rail's edge line at x 11824; drawn to 11814). The
piece down to the line is as drawn (`wl_edges.py col 11797 6200 6350`: plain from y 6200 to y 6284 without a line,
so band and line are one diffusion; its east edge at x 11808-11812).

**Each gate, as read** (master's coordinates; "four" = the same at all four copies, numbers from b7):

| Device | Cut | What the chip-2 shots show | Result |
|---|---|---|---|
| T1 (pass, `wr_r3`) | `t1`, col 12712 | the row y 5667-5687 poly (139/91/49); diffusion south of it to a line at y 5711; north of it the data line's contact pad | as drawn (four; b5's metal shot dark there, its stripped shot the same as the others) |
| T2 | `t2`, row 5780 | diffusion on both flanks of the a poly under the data line (158/130/84 west, 131/98/67 east) | as drawn (four) |
| L1 | `l1`, `l1c` | block poly in the gap x 12798-12805 and down it y 5712-5762; the tie box's plain centre y 5771-5789 below it | as drawn (four); the strip's edges lie under the two metals |
| L2 | `l2`, `l2r` | the strip's edge lines cross the block at y 5677 and 5705; strip plain east of the block | as drawn (four) |
| T3 | `t3` | poly from y 5697 to 5790; the q diffusion's lines cross it at y 5708 and 5761 | as drawn (four) |
| hold | `hold`, col 12803 | block poly y 5815-5872 with the strip's lines across it at y 5827 and 5848 | as drawn (four) |
| To1 | `to1`, `to1w` | column, row y 5915-5934 (poly), column, in both gaps; the source on the VSS arm | as drawn (four) |
| Tq1 | `tq1`, `tq1r` | the arm's lines cross PE at y 5886 and 5926; arm plain on both flanks | as drawn (four) |
| L3 | `l3`, col 12884 | arm, framed cell y 5926-5934, block poly y 5943-5992 over field | as drawn (four) |
| Tx | `tx`, col 12670 | diffusion (179/139/85), the nor row (173/138/59), diffusion (173/139/87) | as drawn (four) |
| L4 | `l4`, `l4c` | above | **block 14 px longer** (four) |
| Tc2, Tq2 | `tc2`, `tq2`, `pair` | the diffusion's lines cross PF and PE at y 6022 and 6091; the middle node plain between them | as drawn (four) |
| big pull-down | `big1`-`big4`, `bige` | top row over field (its own line at y 6170, the VSS diffusion's at y 6179); gate row with diffusion on both sides in every gap; east side as drawn | as drawn (four), but the channel's west 24 px were missing (review, below) |
| `amr_eq_r3`'s load | `c0load`, `c0loadc` | block poly x 11758-11781, the band's lines across it at y 6153 and 6222 | as drawn but for the band's east edge |
| zero pull-downs | `z7`-`z4`, `z4arm` | q row over field (lines at y 6431 and 6439), source box, gate row y 6479-6497, band strip | as drawn (four) |
| `r3_hi_zero`'s load | `zload`, `zloadc` | strip, plate x 11537-11572, channel side; the band's lines across the plate at y 6413 and 6481 | as drawn |

**`wl_open.py`'s 61 groups**, by kind:

- 30 "D-not-drawn": strips 4-12 px wide along a metal, 10-18 px outside its edge (east of the q line at x 12932-12938
  in every slice, east of each VSS rail at x 12663-12670, beside the VCC rails), with s 47-61. The ghost of the metal's
  edge in the stripped shot (trap 40): row 5980 east of the q line has metal 165/139/85, stripped 152/144/91 and the
  clean shot khaki 148/139/94; row 6350 east of the VSS rail 164/135/86, 152/146/92, khaki. Field. One wider group in
  b4 (11761-11806, 6302-6326) is field too (rows 6300 and 6315: stripped 154/150/92; clean shot khaki 150/138/95).
- 16 "P-not-drawn": lines 1-4 px tall along an edge (the line's south edge y 6270-6273, the gate rows' north edge
  y 6470, the band's edges y 6508 and 6530): reddish shoulders of edge lines. Two more: b4's (11788-11813, 6272-6285)
  is the load's diffusion where it meets the line (plain down col 11797, blue 85); (11740-11744, 6601-6629) is
  `slbus`'s poly corner, drawn about 11 px east of where it lies (handoff; another block's, geometry only).
- 12 "D-on-field": the margins of narrow drawn diffusions between two polys or beside a metal (the arm east of the
  q line, the middle node between PF and PE, T2's source beside the rail). Each has its two edge lines and plain ground
  between (cuts `tq1r`, `pair`, `t2`); the colour of a strip under 15 px between two lines is not a reading (the tool's
  own limit).
- 1 "P-on-ground": PF at b7, whose red minus green is 27 (the tool wants 30); poly by `tc2`.

**The gap scan's 17 groups**: the four of L4; two "P-on-ground" at the west lobe of L3's tie (a buried contact's centre
in the open, plain from above: trap 24); eleven strips 2-6 px wide along a metal's edge line (shoulders).

**From the review (round 11), all sizes only, drawn:**

- **The big pull-down's west 24 px.** `D 12656,6183:12684,6208`, the VSS diffusion in the gap between the rail and
  the data line, stopped 7 px short of the gate row, so the extraction had no channel under the row's west end. One
  line lies between that diffusion and the row (y 6215, the poly's edge; `tools/t.sh amr wl_edges.py col 12670 6170
  6285`, and the same column at the other copies in `tools/amr_r16.py big1`), where the top row has two lines with
  field between (y 6170 and 6179), and the match line lies directly south of the row: the gate crosses the
  diffusion here too. Drawn to y 6250; W 260 (bits 5-7) and 156 (bit 4), 236 and 132 before.
- **The match line's two heights.** One rectangle y 6246-6272 before. Its south edge line is at y 6265 from the data
  line east to the VCC rail's east edge (cols 12690, 12700, 12712, 12760, 12805, 12840) and at y 6277 in the gap
  beside the VSS rail (col 12670); in the gap between the VCC rail and the q line it is one piece with the strip
  north of it (plain to y 6272, col 12890); east of the q line and under the next rail it lies 10 px lower, between
  lines at y 6254 and 6276 (cols 12940, 12980, 13010, 13030; the same in bits 6, 5 and 4: cols 12550, 12600, 12159,
  12210, 11820, 11846). In bit 4 it is taller under the outer line and east of it to x 11636 (to y 6277, col 11612),
  where it meets the stepped piece. Drawn so (overlays `r16_line_b7.png`, `r16_line_b4.png`).
- **The hold block's north edge** at y 5810-5813 (drawn 5822), in its gap (col 12803) and under the rail in the
  clean shot (cols 12835, 12855: line, salmon, the strip's line at y 5826), all four copies. Drawn from y 5814.
- **L4's block** y 6010-6062 (its end lines at y 6007 and 6064 in the gap; drawn 6008-6058).

**Seen and not changed** (under 8 px): the n2 band's south edge beside T3 at y ~5790 (drawn 5796).

### After run 6

`tools/t.sh amr netlist.py`: 42 nets, 62 transistors (the 4 errors of the package alone are c0's contacts whose
metal is in `bust`'s and `amrw`'s files, as before). Every file: 2,564 nets, 5,418 transistors, 0 errors, 0 warnings.
`tools/t.sh amr sameconn.py 14007fc6` and `.venv/bin/python tools/sameconn.py 14007fc6`: `connections identical`,
before the review and after its fixes.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `db_b5` ... `db_b7` (aliases of the data lines, `notes/blocks/bust.md`); c0's is `db_b4` | metal | x 11916, 12304, 12693 (c0: 11522), y 5585-6312 | in | data bus bits 5, 6, 7 (c0: bit 4): written into R3 bits 4-7 through T1 |
| `c4l1`, `amr_ob_c2` (old name) (= `c4l1`, `cdp1_l4632` (old name)), `cdp1_l4676` (old name), c0's `c4l0` | metal | x 12001, 12390, 12782 (c0: 11611), y 5585-6312 | **in** | the four bits compared with R3 bits 4-7: `c4l1`, `c4l2`, `c4l3` and c0's `c4l0`, the 4-bit counter of the left array (the section "The inputs and the match line's route" below) |
| `wr_r3` | poly | y 5636, x 11445-13125 | in | R3's write strobe, from `rdp1`'s x 13327 line |
| `r3_b4_q` ... `r3_b7_q` | poly | from the pad (12957 - 390k, 6348) south | internal since run 2 | each is the gate of its slice's pull-down on `r3_hi_zero`'s band ("Run 2"); no other end |
| `amr_eq_r3` | diffusion; poly from the buried contact (11601-11628, 6286-6307) | y 6246-6272, x 11445-13047; pad (11350,6347) | out | to the top-left logic (the section "The inputs and the match line's route" below) |
| `vss` | metal | x 12628 - 390k and x 13021: y 5545 (to the wide metal above); the three west rails (x 11433-11481, 11823-11871, 12214-12262) run on south through the strip ("Run 5"); the two east ones end at y 6575 | | rails; each has the contact of a pull-down's source land at (12627 - 390k, 6438), the last at (13017,6438) |
| `vcc` | metal | x 12804 - 390k (52 wide), y 6600 | | each slice's VCC rail widens west at y 6362-6410 and goes on south 46 px further west, through the strip ("Run 5"); the west one carries the contact of the band's load (11615,6444) |
| `r3_hi_zero` | diffusion | the band y 6504-6547, x 11438-13042; `busl`'s buried contact (11703,6556) | out | joined to `busl`'s poly by overlap with its tongue (`D 11692,6510:11714,6566`): no port |

## Review

Independently reviewed (2026-11-17): all 14 transistors per slice confirmed on c3 at
3.4-6.5x (no missed or invented channel), the loads, the data inputs (bits 4..7) and
`wr_r3` as T1's gate; the three `?D` joins read as joined; PE = q in function. It found
the box and the poly under the foot of c0's outer line (read since as the exit of `amr_eq_r3`,
above) and corrected the overclaims.
Unsure: L3's gate tie (both candidates give gate = nor), the pull-down's east corner (W
only), c0's load (one copy).


Round 2 (2026-11-17, an independent agent, on the reorganised package after the merge with
main; poly rows x 5520-5945 and row y 5630 at 4x in both stripped shots, metal interiors
x 4628, y 5982, x 2240, y 6413 end to end, the c4l2/c4l3 rows, the bust alias commit): no
finding in the trace. Findings in the documents, fixed: `notes/operation.md` and two
glossary rows still called `c4l` unidentified and `amr_eq_r3`'s use not found; a stale
"Not done" item; the first survey's c0 row; a broken table cell; image paths; the floor
plan box for `c4l0`'s leg.

Round 3 (2026-11-17, an independent agent): checked the rows of `notes/operation.md` and
`notes/signals.md` about `amr`, `c4l` and `amr_eq_r3` against `tools/unsure.py`; the layers
under nine points of the trace with `tools/amr_at.py`; the note on the follower's two false
jumps; the weak runs that `tools/amr_row.py` reports; and the documents. Its findings were
in the documents and the floor plan only, fixed: two glossary rows (`c4l#` still "not
identified"; `db_b6` called an output of c2); the first survey's "none of these lines is
drawn yet"; image citations that did not resolve (two scratch directories, images not kept);
drawn geometry that no floor plan box covered (the slices' rails and foot, `wr_r3`'s metal,
four short stretches of the routes); the status lines; the length of the route's stretch in
`trace/amr.txt`; this file cited as if it were another.

Round 4 (2026-11-17, an independent agent: the Round 3 fixes, a shapely check of the floor
plan against every drawn item, the extraction, `unsure.py --equations`): no finding in the
trace or the floor plan; three small document items, fixed: `notes/operation.md`'s net
count for this branch, two comments in `trace/amr.txt`, and the comment above the two
aliases in `trace/bust.txt` ("outputs" -> inputs; a commit of its own, comment only).

Round 5 (2026-11-17, an independent agent: the three fixes against the trace, the
extraction, the gate, this section and the Status): no findings beyond recording Rounds 4
and 5 here.


After Round 5, main gained `tla`'s west column (commit 0cbaceb), whose input `amr_eq_r3`
is this route's end: merging main gave "carries several names: amr_eq_r3, amr_eq_r3", the
intended join, declared by one alias line in `trace/amrw.txt` (no geometry changed).

Round 6 (fix check of that join, 2026-11-17 19:27 +0000, a fresh agent on claude-fable-5-2): both blocks' items
lie on one metal x 2239-2240 from the contact (2240,5632) to the contact (2240,3463)
(4x quads at four places, follower end to end; the metals x 2199 and x 2283 are separate
lines throughout); the extraction has 0 errors and prints `tla_w3417 = NOT((amr_eq_r3 &
tla_w3505) | (r3_hi_zero & c4l3_co))`, FIRM; no other net merged.

Round 6: no findings.

Round 7 (full review, 2026-12-12 17:16 +0000; one fresh agent on Claude Fable 5.2; images `cache/scratch/amr/review-7/`, 19 used).
Covered: run 2's gate group, the band at the foot of the slices (x 11400-13050, y 6400-6600; commit 9554386f).
Told to suspect: the q poly's continuity into the arm under the VCC rail (b5-b7) and round b4's open corner; each
source box's join to its VSS land at the rail's edge; the band at each step, under each rail and at its two ends;
the load (tie box, strip, plate, VCC contact); the rows' end caps; the copies b5, b7 and b4's box; anything left
out. It checked at 4x in two to four shots with `tools/px.py`, `tools/amr_band.py`, `tools/eof_tee.py`,
`tools/opendiff.py` and overlays of the copies, and found correct: the q poly one piece into the arm in the three
copies (one line at y 6436-6442, salmon on both sides) and round b4's corner; b4's arm over field; all four source
boxes one diffusion with their lands; the band unbroken at every step and under every rail, both ends closed with
no ring or pits; the turn onto `busl`'s box; the load, its strip (a jog of 8 px at y 6464-6476), its contact and
its tie; four VSS contacts and no other contact on any rail; the copies' overlays; the outlined areas field; no
thin metal; the equation FIRM. Findings, all confirmed by the tracer in the photos, all geometry only:

1. *b5-b7: the active area runs on about 22 px west of the arm* (a closed outline at x 12362-12370 from y 6440 down
   into the band's north edge, a plain strip x 12372-12382 inside it; chip 2's stripped shot red minus green 11-26
   on the strip against -14..0 on field rows at the same x: `px.py row 6470/6490/6420/6570 12352 12394 3`, `px.py col
   12376 6426 6540 4`; the same at b5 and b7, `px.py row 6480`). It is drain, one piece with the band. Fixed:
   `D 12370,6441:12392,6510` in the cell (W 254 for 225). Same nets.
2. *b4: the gate row's east end was about 20 px short* (`px.py row 6487 11806 11872 3 metal,metal1,acid1b`: channel
   to x 11842, the active edge line at x 11844-11848, poly over field to x 11857, against x 12607 and 12618 in b6).
   Fixed: the diffusion to x 11846, the row to x 11859 (W 165 for 145). Same nets, no contact.
3. *The VCC block's south edge* is at y 6418 in b5, b6, b7 (`px.py col` at x 12071, 12462, 12850: the poly row's
   north edge line at y 6406-6410, dim metal, the metal's edge at y 6416-6420), drawn 6410; b4's is at y 6410
   (`px.py col 11682`), left. Fixed.

Could not check: the 8-10 px of band under the tie box's south frame (y 6534-6544; dim in all shots), and that the
band enters `busl`'s box, which rests on the standard reading of a tie box (as at every tie of the trace).

Connections before and after the fixes (commit 9554386f against the fixed files):
`tools/t.sh amr sameconn.py 9554386f`: `connections identical`;
`.venv/bin/python tools/sameconn.py 9554386f`: `connections identical`.

Round 7: no findings that change a connection.

Round 8 (full review of a batch of four pieces of re-reading, 2026-12-12 18:05 +0000; one fresh agent on Claude
Fable 5.2; images `cache/scratch/amr/review-8/`, 26 used). Covered: run 3's fifteen items (commit dc78e180; pieces A,
the q box and the short metal; B, L3's tie and To1's source; C, the x arm, the land, the east corner; D, the column
at x 11490), at the master and the copies. Told to suspect: the removed contact (the box, the second bright block,
the q diffusion, the metal's two ends; b6's speck); whether the box under the q line is a contact of the q line,
whether PE's jog reaches it, the west lobe, the poly tab; the joins read from profiles only (x arm, land, the 17 px
gap); the east strip (diffusion or not, its reach to the line, the east side over active area); the step, the foot
of b4's gate side, the load's tie and PF against the plate, the two lines north of the exit box. It checked at 6-7x
in three to four shots with `tools/px.py` (at 1 px on the rings), `tools/unsure.py`, `tools/opendiff.py` and the
extraction, and found correct: no pits or hole on the q box at any copy in any stripped shot against the control
contact (12906,5822), the speck in one shot only, no hole at the short metal's head on `wr_r3`'s poly (control
(13125,5628)), over the q diffusion, at the second block or at its south end; the east box of L3's tie without pits
at four copies, its ring's sliver tan with lines that dip to 137/163 against 76 for a real field edge, the block's
poly meeting the box across one line, field x 12930-12942 before PE's jog at all copies, the west lobe red over
green by 12-21 in chip 2's stripped shot against 0 for field; To1's source (the column's west edge line absent on
y 5940-5952 at four copies); the x arm and the land at four copies; the east strip one piece from y 6184 to 6270 with
no line where it meets the line, the gate's poly 240/173 over channel against 215/155 over field at b7, b6, b5, and
b4's east side over field; the stub's end without a hole; the step (the edge line at x ~11637 on y 6247-6265, gone on
y 6268-6277 in both chips; the foot gates nothing); the 17 px gap; 8 px of field between PF and the plate; the exit
box's sliver tan (186/171/126). Findings, both confirmed by the tracer in the photos, both geometry only:

1. *The load's plate ends at y ~6243, not 6252*, and the tie's plain centre is x 11766-11784, y 6252-6266
   (`px.py col 11775 6236 6290 2 metal,acid,acid1b --r 0`: orange to y 6242, dark y 6244-6252, plain y 6256-6264).
   Fixed: the plate to y 6246, its foot `P 11762,6242:11786,6268`. Same nets.
2. *The east strip's east edge is at x ~12902-12906, under the q line's edge, not 12898* (`px.py row 6205 12884 12914
   2 acid1b,acid1,metal --r 0`; b6 the same). Fixed at the three columns (to x 12904, 12514, 12123). Same nets, W 236.

Could not check: the poly inside the 10 px band between the plate's end and the tie's centre (as at every tie; the
plate has no other tie). Outside the fifteen items it noted that b4's q line has no bright body on y 6145-6235 in
either metal shot (`tools/follow.py` stops at (11737,6182)) while its two edge lines and both stripped shots'
footprint run on: read as present (trap 19); it is drawn as plain metal in the cell, and is not re-read here.

Connections before and after the fixes (commit dc78e180 against the fixed files):
`tools/t.sh amr sameconn.py dc78e180`: `connections identical`;
`.venv/bin/python tools/sameconn.py dc78e180`: `connections identical`.

Round 8: no findings that change a connection.

Round 9 (full review of a batch of three re-reads, 2026-12-12 18:39 +0000; one fresh agent on Claude Fable 5.2;
images `cache/scratch/amr/review-9/`, 7 used). Covered: run 4's three pieces (commit 8b6ed832): b4's q line beside
the rail's pad, b4's PF band against the load plate, the VCC rail's east edge at the master and the copies. Told to
suspect: a break of the q line on y 6140-6240, a contact of it on the band or the plate, a bridge to the rail's
pad, edge lines that are a feature's; the plate reaching the band at either end, a poly going on undrawn; where the
notch begins and ends and how deep it is, anything uncovered by the new outline, a step elsewhere in the rail's
outline. It checked with `tools/px.py`, `tools/eof_edgepair.py`, `tools/sameconn.py` and views of the copies, and
found correct: the clean shot's protected stripe unbroken at x 11737 and x 11748 through y 6124-6250 apart from the
band's two edge bars, the edge-pair counts (88 of 91 rows in both chips, none in the clean shot); every clean-shot
pixel in x 11730-11740, y 6157-6212 with red of 180 or more, where the q line's own contact (11735,5822) goes down
to 60 and the pad's to 112, no hole over the plate, and chip 2's teal stripe under the line also over the
series-pair diffusion (y 6022-6092), so no contact signature; bare ground on `col 11721` through y 6130-6250 in
both metal shots (no bridge); field between band and plate at x 11749, 11764, 11772 and 11779, and at x 11737 and
x 11785 (neither poly goes on undrawn); the notch, about 11 px deep with its bottom at y ~5770; nothing undrawn
in the regions of pieces 1 and 2. Findings, both confirmed by the tracer in the photos, both geometry only:

1. *The notch begins at y ~5705, not y 5676*: on y 5676-5704 the rail keeps its full width over the west end of
   L2's block (the edge line at x 12874, the sliver x 12864-12870 metal in chip 1 at b6, b5, b4, the clean shot
   protected to x 12878; `px.py row 5688` and `5694` at the four copies against rows 5716 and 5740). Fixed: `y5676`
   to `y5705` in the polygon. No contact there; same nets.
2. *The rail's west edge steps about 10 px east at y ~5830* and stays there to the foot (the edge line at x
   12810-12812 above, x 12818-12821 below; `px.py row 5815`, `5840`, `5870`, `5980`, `6320`-`6358`, `col 12820`,
   at the copies too). Fixed: the polygon's west side at x 12824 below y 5828, and the four pieces at the foot
   (y 6330-6370) 46 wide. No contact in x 12816-12824 below the step; same nets.

Could not check: a break of the q line inside the band's two edge bars (6-10 rows each); the q line outside
y 6090-6270 and the plate's tie box (not part of this batch); it did not run `tools/unsure.py` (no `?` item is in
the batch) and compared the copies by measurement and mosaics, not by a trace overlay.

Connections before and after the fixes (commit 8b6ed832 against the fixed files):
`tools/t.sh amr sameconn.py 8b6ed832`: `connections identical`;
`.venv/bin/python tools/sameconn.py 8b6ed832`: `connections identical`.

Round 9: no findings that change a connection.

### Round 10 (2026-12-17 16:03 -0600, full review of run 5's batch, one fresh agent on Fable 5.2; commit 9ef65454)

Pieces: s1, s2, s3 (`trace/amrs.txt`) and r76 (`trace/bust.txt`). Told to suspect: the strap corners and a short of VSS
to VCC at x 12744-12780 (s1); the plane's north-west corner, breaks and contacts in the trunk's striped part, the arm over
the poly column x 11650-11668 (s2); the south ends of the four rails, the join to VSYNC's strip, the metal x 7987-8033
(s3); the moved pads and a swap of the two rows (r76). 18 images (3.2-4.5x, two or three shots) and measurements in
both metal shots.

Finding (geometry only): the VSS pad was drawn as a plain cross; the photos show a square body whose corners stick out
into the cut-outs, the west arm down to y 1294 and the east arm up to y 906. Confirmed (`tools/px.py` and a view of
chip 1's metal shot) and fixed: body x 8708-9223, y 842-1358, with four arms.

Checked and found right: all seven routes of s1, the open gap x 12746-12776 and the strap y 6800-6853 over the large
diffusion (no contact); no run of 11 px without metal across the trunk in either chip, 34 rows in photo and trace, no
contact hole on them; both arms; the band, the block, the four rails and the metal x 7987-8033 at both ends; no
further arm but the ring north of y 690; both rows of r76 continuous, without a track step, pads and pairing right,
"firm" supported. Not checked: the metal under the bond ball and its residue; the ring; the trunk's crossings but for y
4220-4420 in a view (the rest by a colour scan of the clean shot).

Connections before and after the fix (commit 9ef65454 against the fixed files): `tools/t.sh amr sameconn.py 9ef65454`:
`connections identical`; `.venv/bin/python tools/sameconn.py 9ef65454`: `connections identical`.

Round 10: no findings that change a connection.

### Round 11 (2026-12-23 12:40 +0000, full review of run 6's re-read, one fresh agent on Claude Fable 5.2; commit fa1d9f28)

Piece: the R16 re-read ("Run 6"): every gate, load and diffusion of `trace/amr.txt` in the open or in a gap between
two metals, at the four copies, with the two shapes run 6 changed. Told to suspect: L4's east end at each copy (the
block or a separate poly, whether it goes on under the outer line or joins the nor row); every other poly end drawn
at a metal's margin in a 26-35 px gap; the three narrow diffusions whose chip-2 colour is close to field's (the arm
between the q line and PE, the node between PF and PE, T2's source); the big pull-down's top row and the band's q
rows as lying over field; the strips beside the metals read as ghosts; the two new edges. It used 24 images
(`cache/scratch/amr/review-11/`), `tools/px.py` rows and columns, `tools/wl_edges.py`, text maps and a block
correlation of bits 6, 5 and 4 against the master, in `metal`, `metal1`, `acid` and `acid1b`.

Findings, all geometry only, all confirmed here and fixed ("Run 6", "From the review"):

1. The hold block's north edge is at y ~5811 at all four copies (drawn 5822). Confirmed (`wl_edges.py col 12803`,
   `col 12835`, `col 12855` in `metal1,acid1b`). Geometry only.
2. `D 12656,6183:12684,6208` stops 7 px short of the big pull-down's gate row: the VSS diffusion reaches the row
   in the gap between the rail and the data line (one line at y 6215), so the extracted W omitted about 24 px.
   Confirmed at all four copies (`amr_r16.py big1`; `wl_edges.py row 6228` along the row). The same transistor on
   the same three nets, wider: geometry only (W 260 and 156).
3. The match line's south edge is at y ~6265 for x 12700 on (drawn 6272) and 6277 at x 12670. Confirmed, and more:
   east of the q line the line lies 10 px lower. Redrawn in pieces. Geometry only.
4. L4's block is y ~6010-6062 (drawn 6008-6058). Confirmed. Geometry only.

Checked and found correct: L4's block ends at x 12770-12774 at every copy, with tan diffusion and no poly under the
outer line, about 9 px of field to the nor row and a field sliver before the x arm; bit 4's band ends at an edge
line at x ~11803 with field to the rail's edge, and is continuous into the match line at x ~11797; every gate of
"Run 6"'s table as drawn, the suspected poly ends each with field beyond; the strips of claim 4 and bit 4's patch
are field; nothing undrawn. Not checked, by its own account: L3's west tie lobe cannot be told from a framed field
cell by itself (the east lobe under the q line carries the tie either way); L4's continuity under the n2 metal
rests on the clean shot alone; features under metal were spot-checked only; bits 5 and 6 were compared by
profiles, text maps and correlation, not by full-zoom views of every quadrant.

After the fixes: `tools/t.sh amr sameconn.py fa1d9f28`: `connections identical`; `.venv/bin/python
tools/sameconn.py fa1d9f28`: `connections identical` (2,564 nets, 5,418 transistors, 0 errors, 0 warnings); the same
two commands against 14007fc6, the commit before the run: `connections identical`.

Round 11 (at fa1d9f28): no findings that change a connection.

## Not done

Nothing in the package's region (x 11400-13050, y 5250-6850), as of run 6 (2026-12-23). `trace/amr.txt`,
`trace/amrw.txt` and `trace/amrs.txt` have no uncertain item, and R16 is done for this block ("Run 6"). What is left
lies outside it and is other rows' work:

1. The supplies that are joined by label only (run 5, "What it settles"): the peripheral VSS ring north of y 690 with
   the output drivers' strips (`padring`), and VCC, which no package has followed to its pad (9000,19850).
   `tools/amr_supply.py --list vss` (or `vcc`) lists the pieces.
2. Where the selector's output `tla_w3417` goes on from `tl4_w4545` is `tl4`'s.

## The inputs and the match line's route (`trace/amrw.txt`)

### State of the route (2026-11-17 14:14 +0000, contributor session; independently reviewed, Rounds 1-5)

Wiring drawn (`trace/amrw.txt`; about the first 320 px of the result's route, from the box to the pad
(11350,6347), are in `trace/amr.txt`),
no transistors; the full extraction has 0 errors, 0 warnings and the same transistor count.

- **The four compared lines of `amr` are the 4-bit counter of the left array**, bit for bit:
  `c4l0` = `c4l0` (R3 bit 4), `c4l1` = `c4l1` (bit 5), `c4l2` = `cdp1_l4632` (old name) (bit 6),
  `c4l3` = `cdp1_l4676` (old name) (bit 7). The extraction now gives `r3c_b4_x = c4l0 XOR r3_b4_q` ...
  `r3c_b7_x = c4l3 XOR r3_b7_q` and `amr_eq_r3` = NOR of the four: **high when the 4-bit
  counter equals R3 bits 4-7**. That the counter is the datasheet's vertical sync width
  counter is what this says in the datasheet's words; nothing was assumed from it.
- **`amr_eq_r3` is followed to `tla`**: 12,000 px of wire to a poly crossing of the west
  column of `tla`'s first cluster, read as the gate of one transistor of a series pair under rail R1 at
  (2625,3461). `tla` has since traced that column: the line is its `amr_eq_r3`, a data input
  of the inverting selector `tla_w3417 = NOT(r3_hi_zero·c4l3_co + tla_w3505·amr_eq_r3)`
  (alias in `trace/amrw.txt`; the extraction prints that equation, FIRM).

### Route of `amr_eq_r3` (east to west)

| Stretch | Layer | Ends | Seen |
|---|---|---|---|
| buried contact on the line under c0's outer metal (11601-11628, 6286-6307); south, then west along y 6347 under c0's VSS rail and under `rst_cnt`'s metal | poly | pad (11350,6347) | the section "Where `amr_eq_r3` leaves" above; `f1.png` 4x, `z2.png` 6x, overlay `ov1.png` |
| west along y 6349, south at x 11068 | metal | pad (11027,6407) | follower; `w1.png` 3.5x |
| west along y 6408: the **second line of the central datapath's channel 2**, 3,580 px, no pad | poly | pad (7445,6410) | `st2.png`, `st3.png` 1.6x; `k1.png` 3x at x 7800-8220; `p1.png` 3.5x four shots |
| west along y 6413 over the crossing fields x 6330-7400 | metal | pad (6145,6410) | follower (1,284 px, no candidate); `w3.png` |
| west | poly | pad (5629,6412) | `st4.png`; `pads1.png` 3.8x |
| west over the vertical poly bus x 5000-5450 | metal | pad (4931,6412) | follower; `pads1.png` |
| west | poly | pad (4631,6411) | `w4.png` 2.7x: the pad is separate from the row y 6452's bend beside it |
| north along x 4628 to y 5982, west | metal | pad (3998,5979) | follower both ways; `n1.png`, `w5.png` |
| west | poly | pad (3740,5978) | `w6.png` |
| north along x 3738 | metal | pad (3739,5630) | follower; `n2.png` |
| west along y 5630 through `tla`'s second crossing field and under the foot of the step logic cluster, 1,500 px | poly | pad (2242,5632) | `st5.png` 1.65x, `w7.png` |
| north along x 2240, 2,170 px straight (the poly rows y 4540, 4980, 5500 pass under it with no pad) | metal | pad (2244,3463) | follower sampled every 400 px; `v1m.png`, `v1b.png` |
| east along y 3461 across the first bus field (six vertical metals, no pad) | poly | the diffusion column under rail R1, x 2596 | `t1.png` 3x, `d1.png` 4.5x |

The follower made two false jumps on these routes (trap 16; independent review): on this
route from the pad (7445,6410) east to the thin metal x 7532, and on `c4l0`'s route from
x 5888 past the pad (6495,4568) onto the wide metal x 6530-6580; both stretches are bare
poly in both chips. The metal x 2240 also crosses a poly row at y 4915 (no pad). The
profile tool (`tools/amr_row.py 4657 6512 6950`) shows three short weak runs on `c4l2`'s
row (x 6515-6524, 6659-6666, 6749-6759); at 4x the row is continuous in both stripped
shots (Round 2).

Every pad has a ring in both metal shots and a green patch on a poly pad in the clean shot.
Every poly row was also profiled in the clean shot against its two flanks
(`tools/amr_row.py`): no stretch on any of them where the row is missing.
`fld` found that the lower lines of channel 2 step down one position at x 7860-7960; the
three top rows (y 6365, 6409, 6452) do not: they are straight from x 7500 to 11000.

### Where it ends (seen at 2.75x and 4.5x, `d2.png`, `d1.png`; NOT drawn)

Under `tla`'s rail R1 (metal x 2603-2655) lies a diffusion column x 2596-2690 from y 3260 to
y 3570, with contacts to the rail near its top (specks at (2620,3280)) and near its bottom
((2612,3548)). Four horizontal polys cross it (brighter where they are over it):
y 3320-3340, y 3362-3385, y 3450-3472 (**`amr_eq_r3`**) and y 3493-3515 (from the pad
(2283,3505) of a metal that runs north along x 2283 to y 3198, not followed). Between the
second and the third the column is one node (y 3390-3445), with a box with a ring of poly
round it west of it at (2556-2590, 3395-3435). Read as: two series pairs from the rail to
one node, i.e. node = NOT(a.b + `amr_eq_r3`.d), if R1 is VSS here as `tla` found it at
y 5100-5300. Not drawn: the node's load, its exit and the other three gates are not read.

### The counter's four lines (west to east)

`trace/urch.txt` draws the four rows from the counter's tracks as far as x 4720.

| Stretch | `c4l0` | `c4l1` | `c4l2` | `c4l3` | Seen |
|---|---|---|---|---|---|
| poly east to a pad | y 6157, (5016,6153) | y 6197, (4977,6196) | y 6239, (5015,6240) | y 6281, (4977,6283) | `c4a.png` 1.85x; `pads2.png` |
| metal east over the poly bus, north by nested corners at | x 5450 | x 5495 | x 5540 | x 5582 | follower; `c4b.png`; overlay `ov2.png` |
| to a pad | (5537,5803) | (5580,5849) | (5537,5893) | (5582,5935) | `c4c.png` 2.7x |
| poly east to a pad | (5880,5805) | (5927,5850) | (5885,5893): `bust`'s | (5922,5935): `bust`'s | `c4c.png`: four straight rows, pad to pad |
| metal north, east at | x 5888, y 4572 | x 5933, y 4613 | (`bust`: x 5972, y 4660) | (`bust`: x 6016, y 4702) | follower; `vv.png`: four nested metals |
| west pad of the crossing field | (6495,4568) | (6454,4612) | `bust`'s | `bust`'s | `cf1.png`, `cf2.png`, `pads2.png` |
| poly east across the field | y 4568 | y 4612 | y 4657 | y 4700 | `cf2.png` 2.25x, both stripped shots: four straight rows |
| east pad | (6968,4570) | (6925,4612) | `bust`'s | `bust`'s | |
| metal east, north, east | y 4572, x 7492, y 4506 | y 4613, x 7536 (`bust`'s corner), y 4547 | `bust` | `bust` | follower; `cn1.png`, `z3.png` 4x |
| pad on the row into `cdp1` | (7860,4502) | (7810,4547) | (7848,4592) | (7830,4635) | `cn1.png` |
| `cdp1`'s line (after the stair at x 8215-8345, `notes/blocks/bust.md`) | `c4l0` | `c4l1` | `c4l2` | `c4l3` | |
| `amr` column, R3 bit | c0, bit 4 | c1, bit 5 | c2, bit 6 | c3, bit 7 | |

The four lines stay nested in the same order from the counter to `cdp1`; none crosses
another. That the counter's bits arrive in order on R3 bits 4-7 is consistent with the corrected
stair at `cdp1`'s west edge (`notes/blocks/bust.md`); it is not an independent check of it,
since the order is kept under any uniform shift.

`tools/unsure.py`: `c4l0` and `c4l1` are joined through firm geometry. `c4l2` and `c4l3`
pass over `bust`'s two `?P` rows across the crossing field (y 4657, 4700); here both rows
were seen end to end in both stripped shots (`cf2.png`), so those two can be made firm.
`amr_eq_r3` depends on one `?D` (the section "Where `amr_eq_r3` leaves" above).

### Names

The nets keep the counter's names (`c4l0` ... `c4l3`); `c4l0` ... `cdp1_l4676` (old name) and
`c4l1`, `c4l2` are aliases of them (`trace/amrw.txt`; the two alias lines in
`trace/bust.txt` now point at `c4l1`, `c4l2`). Renaming the counter for what it is (the
vertical sync width counter) and `amr_eq_r3` after it is left to the coordinator.

### Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `amr_eq_r3` | poly | (2596,3461), going east under `tla`'s rail R1 | out | gate of a transistor in `tla`'s west column (above) |
| `c4l0` ... `c4l3` | poly | x 4715, y 6157, 6197, 6239, 6281 | in | from `urch` |

### Ambiguities

1. The buried contact that starts the route (the section "Where `amr_eq_r3` leaves"
   above): read as a buried contact, not a metal contact, from four shots; the diffusion
   under it is `?D`.
2. `bust`'s west pads of the crossing field for `c4l2` and `c4l3` are drawn about 30 px from
   where the pads are ((6492,4655) and (6452,4700) in `cf2.png`, drawn at (6460,4657) and
   (6470,4702)); the connections are the same. (Moved to their places by run 5, 2026-12-17.)

### Review

Independently reviewed (2026-11-17): the box at (11601-11628, 6286-6307) measured as a
buried contact (colour against known buried and metal contacts; no ring, no widening, no
pit), so c4l0's line is not joined to `amr_eq_r3`; the four counter rows have no swap at
any corner; the 12,000 px route's every pad and the channel-2 row at 3x confirmed. Its
wording fixes are in.

### Left of the route (2026-11-17)

1. Where the selector's output `tla_w3417` goes (`notes/blocks/tla.md`: to the right
   cluster, not followed) and its other data input `c4l3_co`.

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- The row "y 6452" beside this block's lines (the top rows y 6365, 6409, 6452) is `r3_hi_zero`'s
  (`busl` piece `yc`). It ends on a buried-contact box (11703,6556) on a diffusion band y 6507-6522
  at the foot of the slices, which no package has drawn; the band, its poly row y 6485-6497, the
  outlined areas south of it and a second box (11544,6520) are now in this block's Queue row
  (2026-11-24).

## Corrections (coordinator, from the handoffs of 2026-12-22)

- Geometry, not changed (`urch` run 2): the port `c4l0 P 4715,6157` (`ports.d/amr.txt`): the poly is at y 6152.
