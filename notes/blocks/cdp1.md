# cdp1: central datapath, top rows (x 7600-10850, y 2950-5700)

**Slice tags and array columns.** This block's slices are tagged by position, `s0`..`s5`
left to right (cells `a0`..`a5`, `b1`..`b5`, `c1`..`c5`). The array's column cN has its
wide VSS rail starting at x = 7605 + 390.3 N; here the rails start at x 8377, 8770, 9161,
9551, 9941, 10331. So **s0 = c2, s1 = c3, s2 = c4, s3 = c5, s4 = c6, s5 = c7.** Row A
occupies c2..c7; rows B, C, D and E occupy c3..c7. Columns c0 and c1 do not exist in
this block (x 7600-8340 is random logic and belongs to tc1 / tc2).

## Status

Everything seen in the region is drawn and extracts without an error: R8 (row A), R9's comparator (row B), R9
(row C), the channels and the bus lines, rows D and E (R11's comparator, 70 transistors) and the two gates of the
slice-0 column on R8's bits 0 and 1. No uncertain item in this file. **Run 3 (2026-12-23), re-read item R6**: the
thirteen supply rails, the bit lines and the other vertical metals were read at every row and channel they cross
("Run 3"). Each is one metal where it is drawn as one, with one exception: **the cell's metal m6 is not joined to
row C's q pad** (five aliases removed; m6 floats in row C as in row A). The slice-1 VCC rail had 70 px in no file
(drawn). **The bit lines of data bits 0-4 are dark for 53 px over the tie of `ne`'s load in rows D/E (y 5540-5596,
AMB-019)**: this file draws them plain since 2026-12-17, `trace/rde.txt` drew the same stretch `?M` until the entry was
resolved (2026-12-23), and without this file's pieces `db_b0`-`db_b4` of `cdp2`-`cdp4` hung on the data bus by those five `?M` alone ("Run 3", piece
`bl`). **Run 4 (2026-12-28), re-read items R19 and R22** ("Run 4"): no open area of x 8340-10850, y 2950-5750 that
is drawn as nothing is a diffusion, with one exception found by the scan, which is a size and not a connection: **the
land of `cdp1_reg`'s write pass transistor runs on east of the bit line metal in the open, so its gate is 61 wide,
not 36** (one `D` added to the cell, eleven copies; connections identical). The cell's other five transistors are
within about 6 px of their edge lines. **Run 5 (2027-01-02), re-read item R22 for rows B, D and E** ("Run 5"): every
pull-down was cut along its gate at every copy. **One transistor's size changed much: in slices 2-5 the pull-down of
`ra_eq_r9` is 259/23, not 164/23**: the leg of its gate, drawn since the first session as poly over field, lies over
the active area between the VSS band and the line's "dead-end" stub, which is its drain (slice 1's leg, beside the
load's VCC land, is over field as drawn), and the arm's channel begins 14 px further west than drawn (slice 1: 28 px;
152/23, not 124/23; from review round 5). The XOR cell, `cdp2_cmp`'s five copies in rows D and E and the two slice-0
gates lie on their lines; two shapes that lay 1 px under a gate's edge are drawn clear of it (g2's upper gate 38/22,
the NOR's load 68/43). No connection changed. **Run 6 (2027-01-02), re-read items R74, R66, R71 and R103** ("Run 6"): no
poly row steps a track under a rail (31 long rows at 173 crossings, the six stepped lines of the big channel on both
sides of their staircase, and the staircase itself, six lines in and six out in the same order); the cells' free ends
are free; the end copies of every row of cells are as drawn, but **each write line runs on 28 px west of its first
cell as a closed stub under the rail** (two poly pieces added) and slice 0's ground rail widens 20 px further north
than drawn. No connection changed. **Run 7 (2027-01-02), re-read items R11, R101, R81 and R28** ("Run 7"): no
connection changed (one geometry fix from review round 7: the VSS band over slices 0 and 1 ends at slice 0's rail
edge, x 8378, not at x 8340). The fifteen contacts that two metal items reach are joined as drawn; at each of the 113 contacts
on a thin vertical metal the metal arrives from the sides it is drawn on and from no other (the q metals of row C end
on their pads 13 px short of m6, as run 3 drew); the tie of `pt` and the load ties of the two slice-0 gates stand, and
no longer on a band's width; the ten places where a wire of this file crosses into another block are one wire each.
Other blocks' drawings inside the region: `shm` (slice 0, y 3770-4280), `eof`
(slice 0, y 4700-4880), `cdp2`, `rde` and `wrs` (the wires through rows D and E and down the east edge).

## Inventory

In this region the array has six slice positions at a pitch of 390 px, left edges at
x 8380, 8770, 9160, 9550, 9940, 10330 (the wide VSS rail of each slice). Only row A
uses s0.

| Row | y | Slices | What | State |
|---|---|---|---|---|
| top wiring | 2950-3040 | - | VSS band and feeds, the q outputs of row A leaving upward | traced (to y 2950) |
| A | 3040-3330 | s0-s5 (6) | register cell `cdp1_reg` | traced |
| below A | 3330-3420 | all | two horizontal poly lines y 3340-3362 and 3385-3408, full width, one contact each at the right end | traced |
| B upper | 3440-3650 | s1-s5 | 5-input NOR `ra_eq_r9` | traced |
| B lower | 3650-3990 | s1-s5 | XOR cell `cdp1_xor` | traced |
| channel B/C | 3990-4230 | all | five poly lines from the east (the compare value), plus the poly that feeds a3's bit line from the west | traced |
| C | 4232-4524 | s1-s5 (5) | `cdp1_reg` again (dy = 1194) | traced |
| big channel | 4530-5150 | all | fourteen horizontal poly lines; bit lines cross in metal, one contact each | traced (lines and contacts; not the logic at x 8380-9080, y 4740-4870) |
| D, E | 5150-5700 | s1-s5 (5) | one cell over both rows, `cdp2_cmp`: R11's comparator with the row address ("Run of 2026-12-17", piece `de`) | traced |
| slice 0 | 3440-3790 | s0 | two gates on R8's bits 0, 1 (piece `g0`); `shm`'s three stand below them | traced |

Per slice, vertical metal: VSS rail (about 48 wide, left edge of the slice), bit line
(16 wide, 62 px right of the rail centre), VCC rail (50 wide, 214 px right of the VSS
rail centre). Slice s5 has one more VSS rail on its right at x 10711-10765. East of it
two thin metal lines run north-south at x 10808 and x 10850 (see Ports).

Left of x 8750 below row A (the slice-0 position), from the north: this block's gates g1 and g2 (y 3465-3780),
`shm`'s three (y 3770-4280) and `eof`'s inverter `sl_eq_r5_n` (y 4700-4880).

## Logic

### `cdp1_reg`: static register bit (traced; rows A and C)

Master: row A, slice 1, x 8745-9225, y 3040-3330. Six transistors:

| | Gate | Between | W/L | What |
|---|---|---|---|---|
| pass | row write line `wr` | bit line `bl` and `x` | 61/28 (36/23 until run 4: the land's open part east of the bit line metal was not drawn) | write (and the only access to the cell) |
| pull-down 1 | `x` | `q1` and VSS | 55/27 | |
| load 1 | `q1` | VCC and `q1` | 27/58 | depletion load |
| pull-down 2 | `q1` | `q` and VSS | 61/23 | shares the next slice's VSS diffusion |
| load 2 | `q` | VCC and `q` | 30/70 | depletion load |
| feedback | **VSS** | `q` and `x` | 25/82 | long, narrow, gate grounded |

    q1 = NOT x          q = NOT q1 = x
    x  = bl while wr is high; otherwise held from q through the feedback transistor

The feedback device has its gate tied to VSS through a poly line that does nothing
else, so it must be a depletion transistor used as a resistor (an enhancement device
there would never conduct and the poly line would be pointless). *Believed, not
visible*: the implant cannot be seen. With it the cell is a static latch that the bit
line overpowers when `wr` is high.

`q` (true data, same sense as the bit line when written) is the only output: it leaves
the top of the cell in poly (`pt`). `q1` is used only inside the cell.

How the nodes are made (so the next reader can check): `x` is one poly piece (gate of
pull-down 1, an arm to a buried contact at 8898-8928 x 3097-3130 on the feedback
diffusion, and a tail to a buried contact at 8836-8872 x 3202-3230 on a small diffusion
island that is the pass transistor's upper side; from y 3232 the island is 66 px wide, x 8838-8904: "Run 4"). `q1` is the diffusion right of the
gate (8868-8894 x 3133-3188), a narrow band along y 3152-3170 to the top of the load
strip at 8958-8985, a buried contact at 8896-8932 x 3174-3204 to the load's gate, and
that gate's poly running right along y 3150-3176 to the gate of pull-down 2
(9130-9153). `q` is the diffusion under m5's upper contact, m5, the big poly block
9028-9098 x 3185-3285 (load 2's gate), its buried contact at 9082-9112 x 3190-3224 and
the diffusion under m6 at 9104-9130.

### Row A (traced): 6-bit register, **believed R8** (interlace 2 bits, DISPTMG skew 2 bits, cursor skew 2 bits)

- Six cells `a0`..`a5`. Each `q` leaves upward on its own wire to the logic above and
  left of the array, not to a comparator.
- Bit lines (traced, see "Bit lines and the big channel"): a1, a4 and a5 share their bit
  line with row C's cell in the same slice; a0, a2 and a3 have bit lines of their own.
  That is what a register using data bits 0, 1, 4, 5, 6, 7 beside one using bits 0-4
  would look like (three shared, three not), which is R8's pattern; with the width of six
  it is the reason for the R8 belief. Not proven: the bus lines are not followed to the
  data pads, and the write line is not followed to a strobe.
- `wr_r8`: one poly line that meanders through the cells; its west end is the leg
  of cell a0 (8395-8445 x 3250-3322, nothing connected there); east of the block it
  ends on a contact at (10890,3308) to a metal line that runs south at x 10894 and
  shifts to x 10937 at y 4420-4440 (seen and scanned; outside the block).

### Row C (traced): 5-bit register, function not known (a 5-bit register compared for equality)

- Five cells `c1`..`c5`. `q` of c1..c4 goes up in metal from a poly pad at the top of the
  cell (9113+k*390, 4222) to the pad at the foot of row B (9113+k*390, 3958): the A input
  of that slice's XOR. c5's `q` goes up at x 10634 past row B to the lower poly line under
  row A and west out of the block (to tc1's island, which returns the bit for slice 5's
  XOR: see row B).
- `wr_r9`: the same kind of meander, y 4494-4516. West end: the leg of cell c1 under
  slice 1's VSS rail (x 8780), nothing connected. East of the block it ends on a contact
  at (10893,4505) to a metal line going south at x 10894 (below where row A's line has
  left that track).

### Row B upper half (traced): `ra_eq_r9 = NOR(cdp1_b1_ne .. cdp1_b5_ne)`

- The output is a diffusion line along the row, closed at both ends (x 8778 and
  x 10765). One pull-down per slice (W/L 259/23 in slices 2-5, where the gate is an L round the east end of the
  VSS band: corrected 2027-01-02, "Run 5", piece `nor`; it read 164/23; slice 1: 152/23, it read 124/23), one depletion load
  in slice 1 (68/43, VCC contact 9012,3605, gate tied to the line by the buried contact
  at 9070-9112 x 3505-3546).
- It leaves through a buried contact in slice 1 (8928-8962 x 3476-3510) into a poly
  line y 3424-3450 going left under slice 1's VSS rail to a pad at 8725,3437, and from
  there in metal downward (x 8727): see "`ra_eq_r9` (traced to the edge)".
- `cdp1_bN_ne` (N = 1..5) are the gates of the pull-downs; each comes up from the XOR
  of its slice through a buried contact at 9234-9266 x 3652-3682 (+390 per slice;
  slice 1: 8844-8876).
- `eq` = 1 exactly when no slice's `ne` is high: row C's value equals the compare value
  (with the fifth bit as modified by tc1's island).

### Row B lower half (traced): `cdp1_bK_ne = A XOR B`, cell `cdp1_xor`

Master slice 2 (x 9150-9560, y 3650-3990), placed five times. Seven transistors:

| | Gate | Between | W/L | Where (slice 2) |
|---|---|---|---|---|
| load of `n2` | `n2` | VCC and `n2` | 27/54 | strip x 9400-9427 under the block 9377-9452 x 3792-3846 (half under the VCC rail) |
| pull-down | A | `n2` and VSS | 37/23 | 9500-9523 x 3863-3900, VSS = the next slice's land |
| pull-down | B | `n2` and VSS | 50/27 | blob 9259-9328 x 3853-3880 over the column x 9268-9318 |
| load of `ne` | `ne` | VCC and `ne` | 23/49 | block 9272-9321 x 3727-3776 over the band y 3742-3765 |
| pull-down | `n2` | `ne` and VSS | 39/25 | west end of the n2 poly (y 3798-3823) over x 9204-9243 |
| series pair | B (upper), A (lower) | `ne` - mid - VSS | 69/22 each | x 9476-9498 and x 9521-9543 over the diffusion y 3699-3768 |

    n2 = NOR(A, B)        ne = NOT(n2 + A.B) = A XOR B       (extracted, all five slices)

- **A** is the poly that comes up from the pad at the foot of the slice (9503,3958): row C's
  `q` in slices 1-4, in the same sense as the bit written into the register. **B** is the
  thin metal line x 9325-9345 that comes up from channel B/C, with two poly taps
  (9336,3672 and 9336,3858). Neither input is inverted and the gate is symmetric, so
  `ra_eq_r9` = 1 exactly when the five A bits equal the five B bits.
- **Slice 5 is wired differently** (traced): its pad at the foot (10677,3958) is not fed
  from row C below but by a metal line x 10669-10689 going *up* through the cell to a
  contact (10680,3354) on the upper of the two poly lines under row A's foot
  (`cdp1_b5_a`, y 3340-3362); row C's fifth bit `r9_b0_q` goes up on the next metal line
  (x 10634, no contact in row B) to a contact (10634,3396) on the lower poly line
  (y 3385-3408). Both poly lines run left under the whole array, with no other contact
  between x 8340 and their pads (colour test along both lines), and leave the block at
  x 8340. So the comparator's fifth bit is `B5 XOR cdp1_b5_a`, where `cdp1_b5_a` is made
  from `r9_b0_q` (and whatever else) in the logic left of the array. Believed: this
  is where a mode bit modifies the comparison; the left logic must be traced to say how.
- How the nodes are made. `ne`: one diffusion: under `cdp1_nor`'s buried contact
  (9240-9265 x 3650-3675), down the left side x 9204-9243 to the n2 gate, a band right
  along y 3742-3765 through the load gate to the VCC land (9367-9427 x 3738-3786,
  contact 9398,3758), and a band right along y 3678-3712 (narrowing to y 3699-3712 at
  x 9318, passing under the B line and the VCC rail) to the series pair. The load's gate
  is tied to `ne` by a buried contact at the west end of its tab (9220-9248 x 3703-3737).
  `n2`: the load strip from the VCC land down to a band along the bottom (y 3885-3899 in
  the middle, y 3863-3900 at its east end), which ends in the A pull-down on the east
  and the B pull-down on the west; the load gate block is tied to it through the box at
  9452-9480 x 3822-3852 and a neck (9457-9472) down to the band; the same poly runs
  west along y 3798-3823 to gate `ne`'s pull-down.
- VSS: each slice has a land under its rail (9166-9243 x 3830-3900, contact 9183,3865),
  with a tab east under the bit line (y 3830-3848, source of the B pull-down), a west arm
  (y 3864-3900, source of the previous slice's A pull-down) and, from slice 2 on, a strip
  up under the rail (x 9158-9180, y 3702-3836, source of the previous slice's series
  pair). Slice 1's rail has no strip (pink field, seen). Slice 5's pair and A pull-down
  end on a wider strip and land under the extra rail at x 10716-10773.
- The bit line of row A runs over `ne`'s buried contact without touching it (no contact
  colour: 172/139/115 against 160/165/93 on the known contacts; the bright spot in the
  metal shots there is the metal riding over the box).

What rests on what (colour profiles are of the median of slices 2-4, `tools/cdp1_px.py`):

| Junction | Evidence |
|---|---|
| series pair, not two parallel pull-downs | the middle region between the gates is closed top (y 3697) and bottom (y 3768) by lines that cross both gates; no contact, nothing else reaches it (6x view of all four shots) |
| pair's east end is VSS | diffusion colour under the next rail (197/174/129 against field 185/116/122) continuous to the land with the rail contact |
| band y 3699-3712 passes under the B line and the VCC rail | diffusion colour between dark lines at y 3696 and 3714 under both |
| A pull-down of n2 | the band's top edge (y 3862) and bottom edge (y 3900) cross the A poly; poly brighter between them in all four shots |
| n2 load | poly-over-channel colour (239/170/125) under the block for x 9400-9423, plain poly (210/155/115) left of x 9399; diffusion colour below the block down to y 3897 |
| B pull-down of n2 | the bottom band reaches under the B line (diffusion colour y 3887-3897) to the column; the VSS tab reaches under the bit line (diffusion colour y 3834-3846). The column itself is in the open, where field and diffusion have the same colour: its sides are taken from outlines only |
| n2 poly ends past ne's diffusion | poly to x 9194, diffusion edge x 9202, field colour between it and the VSS strip |
| ne load gate tied to ne | tan box with heavy outline at the tab's west end, under the bit line |
| band y 3678-3712 joined to the diffusion under the buried contact | **inferred**, see Ambiguities 8 |

### Channel B/C, y 3990-4200 (traced)

Five horizontal poly lines, each 14-16 px wide, at y 4003, 4046, 4089, 4132, 4176. Each
one **starts at a pad under the B line of one slice and runs east out of the block**
(x 10850; scanned unbroken and without another contact to x 10900):

| Line y | Starts at (pad, contact) | Feeds |
|---|---|---|
| 4176 | 8928-8962, contact 8946,4180 | `ra4_cmp`, B input of slice 1 |
| 4132 | 9316-9352, contact 9336,4138 | `ra3_cmp` |
| 4089 | 9706-9742, contact 9724,4092 | `ra2_cmp` |
| 4046 | 10098-10132, contact 10116,4049 | `ra1_cmp` |
| 4003 | 10488-10522, contact 10506,4006 | `ra0_cmp` |

So the five-bit value that row C is compared with comes from the **east**, one bit per
line, the top line going to the rightmost slice. What drives them is outside the block.

A sixth poly net lies in the same channel and is **not** one of those: the bit line of
row A's slice 3 (`db_b6`) ends on a pad at 9620-9656 x 4078-4106 (contact
9637,4092); from there poly runs west along y 4090, down a hook at x 9243-9260, west
along y 4132, down at x 8656-8672 (in the open gap east of slice 0's VCC rail) and west
along y 4372 out of the block at x 8340. It is in line with two of the five lines but
separate from them: field under metal between x 9265 and 9315 on y 4132 (colour map),
open field between x 9656 and 9705 on y 4090.

### `ra_eq_r9` (traced to the edge)

From the pad at 8725,3437 the metal runs down x 8716-8738 past row B and channel B/C
with no contact (colour scan y 3440-4470), steps west at y 4460 to a contact at
8683,4460, and a poly line (y 4452-4466) runs west under slice 0's rails. It crosses
no diffusion between x 8340 and the pad and leaves the block at x 8340; a colour scan
shows it unbroken to x 7900 at least.

### The two poly lines under row A's foot (traced)

y 3340-3362 (`cdp1_b5_a`) and y 3385-3408 (`r9_b0_q`), from their pads at x 10660-10694
and 10612-10652 west under every rail and bit line (no contact: colour test at every
crossing) to x 8285, where they meet the two polys that `trace/tc1.txt` draws to
x 8290: **`cdp1_b5_a` is tc1's the wire `tc1` called f and `r9_b0_q` is tc1's `tc1_a` (old name)**. tc1's island
gives (its notes): `f = a.NOT b + b.NOT a.NOT g + a.b.NOT i`. So the fifth comparator bit
sees row C's fifth bit itself when `ras_shift` is low, and a modified bit when it is high.

### Bit lines and the big channel, y 4530-5150 (traced)

The bit lines are the per-column vertical metal lines at x 8857 + 390 k (16 wide). The
same lines run on down past y 5700, into cdp2, under the same names (`db_b#`). In the big
channel each one has exactly one contact, to a horizontal poly line that starts there
and runs **east** out of the block:

| Bit line | Serves | Route | Contact | Track at the east edge (x 10850) |
|---|---|---|---|---|
| `db_b5` | a0 | x 8466 under the cell, diagonal step at y 3350-3382, down x 8509 | 8509,4940 | y 4981 |
| `db_b4` | a1 and c1 | x 8857 straight | 8857,4893 | y 4937 |
| `db_b3` | c2 | x 9247, starts at the top of cell c2 | 9247,4852 | y 4893 |
| `db_b7` | a2 | x 9247, jog right at y 4047, down x 9290 over cell c2 without a contact | 9290,5070 | y 5110 |
| `db_b2` | c3 | x 9637, starts at the top of cell c3 | 9636,4850 | y 4850 |
| `db_b6` | a3 | x 9637 down to channel B/C, then poly west (see channel B/C) | 9637,4092 | leaves **west** at 8340,4372 |
| `db_b1` | a4 and c4 | x 10027 straight | 10027,4809 | y 4806 |
| `db_b0` | a5 and c5 | x 10417 straight | 10417,4765 | y 4764 |

Fourteen poly lines, 11-12 px wide on a 43.5 px pitch (which lines pass under each rail
and each bit line was measured with `tools/cdp1_under.py`; contacts by colour test along
every vertical line):

- y 4544, 4588, 4632, 4676, 4719 (`c4l0` ..): cross the whole block from x 8340 to
  x 10850 with no contact in it. Not identified.
- The six that exist at x 9412-9580 step down one track there (diagonals, 2.6x view):
  west of the step they lie at y 4850 (c2), 4893 (c1), 4937 (a0), 4981, 5024, 5068 (a2),
  east of it at 4893 .. 5110. Three more start east of the step, at c3's, c4's and c5's
  contacts. So at the east edge the order from the top is c5, c4, c3, c2, c1, a0,
  `hsw_eq_r3`, `db_b6`, a2.
- `hsw_eq_r3` (west y 4981, east y 5024) and `db_b6` (west y 5024, east y 5068) cross the
  whole block, west edge to east edge, with no contact in it.
- The a0 line (track y 4937 west of the step) has a second contact at (8727,4937): a
  metal line goes down from it at x 8727 into rows D and E's slice-0 position (drawn
  to y 5150, not followed further).

Believed, not traced: these are the internal data bus, c5..c1 = five adjacent data bits
in order and a0, a3, a2 the other three (a3 reaching its bus line west of the block,
perhaps as `hsw_eq_r3` or `db_b6`). Which end is bit 0 is not established here: the lines
have to be followed east.

## Ports

| Name | Layer | Where it crosses | Dir | What |
|---|---|---|---|---|
| `vss` | M | feeds at 9140-9197, 9900-9987, 10711-10765 x y 2950 (from the plane under the VSS pad); band continues left at 8340, y 2987-3037 | in | supply |
| `vss` | M | rails x 8796, 9187, 9577, 9967, 10357, 10738 at y 4530 (drawn to there; they continue down). All drawn to y 5980 since 2026-12-17; slice 0's to `eof`'s piece at y 4700 | - | |
| `vcc` | M | rails x 9010, 9400, 9790, 10180, 10570 at y 4530 (drawn to there; they continue down; top end is in row A). Slice 0's (x 8620) to y 4715 | in | supply, from below. VCC is identified by the loads hanging from it, not by following it to the pad |
| `r8_b5_q` | P | 8340,3024 going left | out | row A bit, slice 0 |
| `r8_b4_q` | P | 8340,2985 going left | out | row A bit, slice 1 |
| `r8_b7_q` | M | 9507,2950 (turns left at y 2940 just above) | out | row A bit, slice 2 |
| `r8_b6_q` | P | 9872,2950 (pad with metal contact at 9865,2940 just above) | out | row A bit, slice 3 |
| `r8_b1_q` | M | 10287,2950 going up | out | row A bit, slice 4 (x corrected 2026-12-23, review round 3: drawn at 10275) |
| `r8_b0_q` | P | 10665,2950 (pad with metal contact at 10655,2940 just above) | out | row A bit, slice 5 |
| `r8_b0_q_n` | P | 8290,3570 going west to `tc1`'s row (8250,3567) | out | NOT `r8_b0_q`, piece `g0` |
| `tc1_w1` | P | 8290,3701 going west to `tc1`'s row (8250,3701) | out | NOR(`r8_b0_q_n`, `r8_b1_q`), piece `g0` |
| `cdp2_w7128` | D | 9040,5168-5186, joined to `cdp2`'s piece | out | R11's comparator, its output line |
| `vss` | P | 8750-8765,5465-5484, joined to `cdp2`'s wire | in | the chain input of R11's comparator |
| `wr_r8` | P | 10850,3311 going east; contact (10890,3308) to metal south at x 10894, shifting to x 10937 at y 4420-4440; that line is at x 10937 at y 5700 | in | row A write line. Not followed to its strobe |
| `wr_r9` | P | 10850,4505 going east; contact (10893,4505) to metal south at x 10894; at x 10894 at y 5700 | in | row C write line. Not followed to its strobe |
| `cdp1_b5_a` | P | 8285,3351 (drawn to there to meet `trace/tc1.txt`) | in | = `cdp1_b5_a`. A input of slice 5's XOR |
| `r9_b0_q` | P | 8285,3396 (likewise) | out | = `tc1_a` (old name). Row C's fifth bit |
| `cdp1_bK_b` (K = 1..5) | P | 10850, y 4176, 4132, 4089, 4046, 4003 | in | the compare value, one bit per line; K = 5 is the top line |
| `db_b6` | P | 8340,4372 going west | in/out | bit line of a3 |
| `ra_eq_r9` | P | 8340,4459 going west (unbroken to x 7900 by colour scan) | out | 1 when row C equals the compare value |
| `c4l0`, `_l4588`, `_l4632`, `_l4676`, `_l4719` | P | 8340 and 10850 at those y | - | pass through |
| `db_b0`, `_c4_bl`, `_c3_bl`, `_c2_bl`, `_c1_bl`, `_a0_bl` | P | 10850, y 4764, 4806, 4850, 4893, 4937, 4981 | in/out | bus lines of the bit lines (c1, c4, c5 also serve a1, a4, a5) |
| `hsw_eq_r3`, `db_b6` | P | 8340, y 4981 and 5024; 10850, y 5024 and 5068 | - | pass through, one track lower on the east |
| `db_b7` | P | 10850,5110 | in/out | bus line of a2's bit line |
| `cdp1_cK_bl` (K = 1..5) | M | x 8857, 9247, 9637, 10027, 10417 at y 5150 (drawn to there), going down through rows D and E to cdp2 (`db_b#` at y 5700) | - | drawn through rows D and E by `rde` and, since 2026-12-17, a second time by this file as plain metal; no contact on them there (piece `b5`); the stretch y 5540-5596 is AMB-019 ("Run 3", piece `bl`) |
| `db_b5` | M | 8727,5150 going down (the tap at 8727,4937) | - | drawn on by `rde` |
| `db_b7` | M | x 9334 at y 5720, after its jog at y 5111 | - | drawn since 2026-12-17; no contact inside rows D and E |
| (not mine) | M | x 10808 from a contact at (10808,3637) on a poly line from the east (y 3625-3645); x 10850 from a contact at (10850,3590) on a poly line from the east (y 3580-3597); both run south past y 5750 | - | two trunks along the east edge; not drawn |

## Ambiguities

1. **m3 and m6 have no contact that I can see.** Each cell has two more vertical metal
   pieces that end inside it: m3 (8934-8956 x 3060-3168, a 10 px neck down to a pad at
   8936-8960 x 3288-3321) and m6 (9105-9127 x 3060-3322). Neither shows a contact ring
   or a widened pad, and `acid1b` shows no contact specks or patch under them, where
   every certain contact in the cell shows both. They are traced as floating metal
   (`cdp1_*_m3`, `cdp1_*_m6`). In row C m6 was drawn joined to `q` by the pad at the top of
   `pt`; **it is not** (2026-12-23, "Run 3", piece `m6`: 20 px between the pad's metal and m6's top, open poly in
   both metal shots, the same as in row A's a2 and a4). Candidates if they do connect: m3 to the feedback diffusion under it at
   8930-8955 x 3098-3125 (that is `x`); m6 to the diffusion arm under it at 9098-9132 x
   3098-3122 or the diffusion at 9104-9130 x 3185-3240 (both `q`). None of these would
   change the logic. What would settle it: a sharper metal shot, or finding the same
   cell elsewhere with m3/m6 used. The dark rings on the poly write line at 9133-9148 x
   3300-3318 and 8962-8975 x 3295-3318 are *not* contacts: they sit in the gaps between
   two metal lines (trap 2 of the guide).
2. (Settled 2026-12-17, firm: piece `pt`.) **`pt` to `q`** (buried contact at 9096-9134 x 3096-3126, drawn `?B`). `pt` ends on
   the arm of the q diffusion; a box with a heavy outline is there but lighter inside
   than the other buried contacts. Inferred: `pt` touches nothing else in the cell, and
   in row C it drives a gate of row B, so it must be an output.
3. **Feedback transistor.** Read as one diffusion 8905-9132 x 3099-3124 under a
   widening (8958-9040 x 3066-3128) of the grounded poly. The alternative reading, a
   separate poly strip 8958-9040 x 3100-3123 butted to diffusion at both ends, would
   make `x` = `q` by a plain wire and leave the grounded poly without any function, so
   it is rejected; the poly shows as one piece from y 3066 to 3120 in the 10 px sliver
   between m3 and the VCC rail (8960-8975).
4. **Load 1 geometry.** The load strip is taken as 8958-8985 under a poly block
   8933-9016 x 3176-3234; the block's left tie is the buried contact at 8896-8932.
   The strip's exact position under the block is not certain (it is hidden by m3's neck
   and the VCC rail); the connectivity (VCC - load - q1, gate = q1) does not depend on it.
5. Slice 0 of row A has no VSS diffusion tail to its left and no neighbour; the cell
   was drawn so that this needs no exception. The first cell's write-line leg is wider
   (8395-8445) than the others.

6. (Settled 2026-12-17, firm: piece `nl`.) **NOR load in slice 1** (`?D 9040,3575:9140,3640`): the diffusion between the VCC
   contact land and the gate bar is hidden by heavy outlines; drawn as inferred. The
   bar, its buried contact on the line and the diffusion on its right are clear.
7. (Settled.) The strip under each VSS rail in row B (x 9158-9180, y 3702-3836 in
   slice 2) is diffusion (197/174/129 against 185/116/122 for field under metal) and is
   the source of the previous slice's series pair. Slice 1's rail has none.
8. (Settled 2026-12-17, reading (a), firm: piece `xl`.) **Row B XOR: how the band to the series pair joins the output diffusion**
   (`?D 9258,3680:9308,3696`). The band y 3699-3712 under the B line and the VCC rail is
   diffusion-coloured and its lower edge runs on west as one line, curves up round the
   load gate's tab at x 9300 and runs along y 3696 to x 9250; above it a plain region
   reaches up to a heavy line at y 3676 (the region's top edge, from x 9200 to 9325).
   So the band widens to y 3678-3696 west of x 9318 and heads for the diffusion under
   `cdp1_nor`'s buried contact. Between the two, at x 9262-9272, all four shots show a
   narrow outlined strip coming down from the right side of the buried-contact box to
   y 3688, with about 8 px of plain colour between its end and the y 3696 line.
   Candidate readings: (a) the diffusion is continuous past the end of the strip
   (drawn); (b) the strip is part of the buried contact and joins both sides; (c) the
   band is a separate island. In (a) and (b) the pair hangs on `ne`. In (c) it would
   hang on nothing at all: there is no contact on it and the only poly near its west
   end is the load gate, itself tied to `ne`. So the logic `ne = NOT(n2 + A.B)` does
   not depend on the choice between (a) and (b); what is not directly seen is the
   8 px passage. A sharper shot of 9255-9280 x 3675-3700 would settle it.
9. **Row B XOR, B pull-down of n2** (column x 9268-9318, y 3828-3899). The column lies
   in the open between the bit line and the B line, where field and diffusion have the
   same colour (142/128/92 against 143/134/100), so its two sides were placed from
   outlines that coincide with the edges of the metal's protection margin. Both ends
   are measured (VSS tab under the bit line, n2 band under the B line) and the blob
   poly with the B contact has no other purpose, so the transistor is certain; its
   width (50) is not.

## Not done

- Nothing of the region is undrawn (`tools/undrawn.py 8340 2950 10850 5750`, run of 2026-12-17: the cells it still
  flags were looked at and are field). East of the last rail three metals (x 10808, 10850, 10894) pass; they are
  other blocks'.
- **R6 is done for this file's vertical metals** ("Run 3"), and **R74 for its rows under the rails** ("Run 6", piece
  `r74`: `tools/rdp3_r74.py --file cdp1`, `tools/cdp1_r74.py`). Not read there: the pieces of the cells shorter than
  290 px where they pass under a rail (gate strips, lands: the cells' own geometry, read in runs 4 and 5).
- **AMB-019 / R85: resolved 2026-12-23** on this run's evidence (`rde`'s `?M` removed): the five bit lines over the tie of `ne`'s load, y 5540-5596.
  What run 3 measured is in "Run 3", piece `bl`; `cdp2` draws the same cell's copies (y 7318-7374) plain as well.
- **R19 is done for this block** ("Run 4"): x 8340-10850, y 2950-5750 with every file loaded; the part west of x 8340 was
  `r9m`'s (run 2). **R22 is done for this file**: `cdp1_reg` (run 4, piece `pass`) and the pull-downs of rows B, D
  and E and of the slice-0 gates (run 5: `tools/cdp1_r22.py`). Sizes run 5 read and left, each within 8 px: slice 1's
  NOR pull-down ends at the line x 8967-8969 (drawn to x 8962); the west end of the NOR pull-downs of slices 2-5 lies
  somewhere in the dark band x 9208-9218 (drawn x 9214); the XOR's B pull-down is drawn 2 px outside each of its lines
  (x 9270, 9316); in `cdp2_cmp` (its master is `cdp2`'s) the `c` and `q` gates of net y are drawn 41 and 43 wide where
  their lines give 37-38. Not read: the loads of `cdp2_cmp` (as in `cdp2`), load 1's strip of `cdp1_reg`, gate lengths.
- **A gate's leg drawn "over field" beside the end of a source band was a gate** (run 5, piece `nor`). This file's
  other poly legs of that kind: `tools/cdp1_legs.py trace/cdp1.txt` lists three poly rectangles drawn between two
  diffusions with no channel (the register cell's write-line leg, which run 4's review saw with a field sliver on its
  west flank; slice 1's NOR leg, the control; the tab of `ne`'s load gate, between two pieces of `ne` itself), and the
  reviewer of round 5 found field on the flanks of the XOR cell's legs. The handoff of run 5 proposes a Re-read item
  for the other files (39 places in 15 files by that tool).
- **Floating metals**: m3 and m6 of the register cell in all eleven copies (Ambiguities 1), and the three pieces
  on track b of slices s3-s5 in rows D and E (`cdp1_s3_mfloat`..`cdp1_s5_mfloat`). None would change the logic.
- **R66, R71 and R103 are done for this file** ("Run 6", pieces `ends`, `r103`). Sizes read there and left: the ground
  contact of `cdp1_reg` (`C 8791,3163 s=28x44`) is a hole of about 30 x 30 at the two row-west-end copies (slice 0 of row
  A, slice 1 of row C) and at the last rail; at row A's master the land's southern part (x 8787, y 3211-3231) reads
  greenish in the clean shot as a contact hole does, where row C's middle copy is tan: whether the hole is longer there
  was not followed (rail and land are both VSS). The grounded poly's south edge reads y 3084 under the bit line that
  passes over row C's slice 2 (drawn 3092).
- **R11, R101, R81 and R28 are done for this file** ("Run 7", pieces `r11`, `r101`, `r81`, `r28`; `p1` of R81 was read
  with `cdp2_cmp`'s ten copies by `cdp2` run 10). What run 7 could not show: at the four copies of `cdp1_g1tie` chip 1's
  fringed shot is unreadable (interference colours in the open group), so that tie rests on chip 2's two shots; the
  10 rows of each ring and bar that every pad test leaves unseen. A size seen and left: `trace/shm.txt:85` draws the
  south leg of `r8_b1_q`'s metal at x 10282, 13 wide; its body is x 10281-10292 between edge lines at x 10277 and 10298
  (this file's `M 10287,3044 y2950 w=22` lies on it).
- **What to take next** (as of run 7, 2027-01-02): nothing. Every Re-read item that names this file has been worked for
  it (R6, R11, R19, R22, R28, R66, R71, R74, R81, R85, R101, R103). What stays open is listed above: the floating metals
  and the sizes read and left.
- The wires `r8_b0_q_n` and `tc1_w1` go on in `tc1`; their use is in its notes.

## Method notes for whoever continues

- Colours in `acid1b` here: diffusion is light tan with a heavy dark outline *whether or
  not metal was above*; poly is salmon under or near metal and dark orange-red, textured,
  in the open; field is pink under metal and olive in the open. Olive pockets with a
  thin outline and green rim are open field, not diffusion.
  (2026-12-28, run 4, R19: the last sentence holds at every such pocket east of x 8340, read in the chip-2 shots.
  The first is wrong for small diffusions in the open: there the clean shot is dark red-brown, 82-157 / 55-124 /
  53-98, like open poly, and the chip-2 shots tell the two apart. "Run 4".)
- `tools/cdp1_sr.py x y w h --offsets "..." --layers metal,acid1b,metal1,acid --up 5`
  aligns all instances of a cell to a fraction of a pixel and takes the median at 5x.
  It is much sharper than a single view or `composite.py` and is what resolved this
  cell. Offsets for `cdp1_reg`: `0,0 391,0 781,0 1171,0 1561,0 -391,0 0,1193 781,1192
  1172,1192 1562,1192` (acid1b offsets; the trace uses the metal-shot offsets).
- `tools/cdp1_tab.py` prints a brightness table of a strip; metal reads 60-75, bare
  field 45-55. It showed where a thin metal line really runs.
- `tools/cdp1_px.py` measures colours on the sharp median (boxes, profiles averaged over a
  band, and a text class map). Single-shot pixels are too grainy to profile; the median
  is not. In this area field and diffusion have the same colour *in the open*; under
  metal they differ plainly (pink against tan), and poly over a channel under metal is
  brighter than poly over field. That is what decided the XOR's junctions.
- `tools/cdp1_diff.py` prints where one copy of a cell differs from the median of the
  others; `tools/cdp1_line.py` classifies what lies along a track; `tools/cdp1_under.py`
  lists the poly lines passing under a rail (it gave the whole bus-line map of the big
  channel in two commands).
- Contact test used throughout: a metal contact is a greenish patch in the clean shot
  (R about equal to G, B under 100: 160/165/93, 143/135/80), plain poly under metal is
  216/160/115, a buried contact under metal 172/139/115.

## Which registers these are (2026-11-16)

By their write lines, followed to the strobe tracks and joined in the extraction
(`notes/blocks/wrs.md`): **row A is R8, row C is R9**, and row B is R9's equality
comparator. The five compare-value lines of channel B/C leave east along y 4003-4176 and
were followed 3,300 px east to the RA pad drivers' input lines (not drawn).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- The "more [logic] at y 4740-4870" in the slice-0 position is an inverter, `sl_eq_r5_n` = NOT `sl_eq_r5`
  (x 8330-8650, y 4700-4880; drawn by `eof` with slice 0's rails there). The row y 4719 does not end at
  x 8340, and it is 22-25 px wide, not 12 (R36).
- The slice-0 data line `M 8466,3325 8466,3350 8509,3382 y4952 w=16` crosses that inverter's tie box at
  (8508-8538, 4783-4815), dark in both metal shots: by trap 27 it should be `?M` there (R41).

## Corrections (coordinator, from the handoffs of `tc1` run 12, 2026-11-27)

- The wires `r8_b6_q`, `r8_b7_q`, `r8_b4_q`, `r8_b5_q` are R8's bits 6, 7, 4, 5 from this block's bit cells
  (`tc1` run 12 draws the two east poly ends to `r8_b6_q` / `r8_b7_q`; firm). `tc1`'s port list has the ends.

## Run of 2026-12-17: rows D and E, the slice-0 gates, the uncertain items

### Piece `de`: rows D and E are R11's comparator with the row address (traced)

Five copies of `cdp2_cmp` (`trace/cdp2.txt`, R10's comparator cell, master at x 9150-9640, y 6940-7480) at
(390 k, -1778), k = -1..3; tags `r11_s3`..`r11_s7` by array column (`cdp2`'s s3..s7 are this block's s1..s5).
Evidence: `tools/findcell.py` finds the five at that offset; correlation 0.80-0.93 in `metal`, `metal1`, `acid`,
`acid1b`; `tools/cellcheck.py cdp2_cmp`: bad blocks 0.9-6.5 %, median ncc 0.92-0.97 in four shots; overlays.

- Register side: R11's bits (`r11_b4_q`..`s7_q`) on the polys x 9110-9132 + 390 k down to `cdp2`'s channel 1.
- Address side: the through tracks `rax_o0`..`rax_o4`, polys x 9066-9087 + 390 k to the channel's pads: the same
  five lines as R10's comparator takes, the complement of the row address.
- Chain input: s3's is the poly (8750-8765, 5465-5484), `cdp2`'s wire to VSS: no enable. Chain output of s7: a
  poly stub that ends under the last rail, (10748, 5468-5488): **unused**.
- Output line: D y 5168-5186, x 8799-10746, closed at both ends; its load is `cdp2`'s (9040 and west).

    cdp2_w7128 = NOT( OR over s3..s7 of (cdp2_b_r11_sK_p1 & cdp2_b_r11_sK_y) )      firm

It was "load only" in the extraction before. By the same reasoning as for R10's line it is high while RA <= R11
(believed: the sense of a ripple chain read from the equations).

`db_b7`'s metal jogs at y 5111 from x 9290 to x 9334 and runs over the s4 cell without a contact.

### Piece `g0`: two gates on R8's interlace bits in the slice-0 column (traced, firm)

| Gate | Where | Equation |
|---|---|---|
| g1 | VSS contact (8435,3492), gate y 3515-3539, output band y 3547-3570, load plate (8534-8588, 3522-3592), VCC (8616,3543) | `r8_b0_q_n` = NOT `r8_b0_q` |
| g2 | a column x 8367-8405, y 3622-3779 with VSS at both ends (contacts (8436,3617) and `shm`'s (8432,3800)), gates y 3645-3667 and y 3731-3755, output between them on the band y 3692-3713, load plate (8534-8588, 3673-3768), VCC (8616,3715) | `tc1_w1` = NOR(`r8_b0_q_n`, `r8_b1_q`) = `r8_b0_q` AND NOT `r8_b1_q` |

So `tc1_w1` is high in interlace mode 1 (interlace sync only), as `ras_shift` is in mode 3 (interlace sync and
video). g1's output box (8354-8391, 3551-3588) takes the poly that goes west to `tc1`'s row y 3567 and, from x 8308,
south to y 3667 under `r8_b0_q`'s metal (no contact there) as g2's upper gate. Both nets had no driver before.

**The load tie of g1 and of `shm`'s three gates** is not at the plate's west end, where `trace/shm.txt` had a guessed
`?B`: the output band sends a tab north under the thin metal x 8509 and an arm east to a box on the plate's north
edge, (8529-8560, 3498-3529) in g1. Cell `cdp1_g1tie`, placed at dy 0, 352, 521, 694. Evidence: the gates match each
other at those offsets (load side 0.72-0.93, four shots); `tools/cdp1_ring.py 8545 3505 3545 --offsets "0,0 0,352
0,521 0,694"` with `--layer metal` and `--layer acid`: two lines with a grey sliver at y 3519-3531 in all four, and at
x 8575, beside the box, one line and no sliver. g2's tie is the box (8497-8527, 3738-3772) under the same metal, with
the plate's foot (8522-8540, 3745-3768) running into it. With this and the west output boxes moved to their places
`shm`'s six uncertain buried contacts are gone; `ras_shift` and `ras_shift_n` are firm, their equations as before.
(2027-01-02, run 7, R81: both ties read again at 1 px; "two lines with a sliver" is not what they stand on: "Run 7", piece `r81`.)

### The uncertain items of this block, re-read at their places

- **`p1`** (`cdp2_cmp`, ten copies): the poly `_p1` is joined to the box of the previous slice's inverter, and the
  load's tie to the same box. `tools/cdp1_ring.py 9292 5375 5403` (R11) and `9292 7153 7181` (R10): two lines with a
  sliver (G/R 0.73-0.94) in all ten. Positive controls, certain buried contacts under the same metal: (9247,
  3638-3668) and (8857, 3196-3218), same picture, G/R 0.75-0.87. Negative controls: the `_ne` row beside the VSS strip
  (9332, 5286-5309), one line, no sliver; `_p1` beside the VCC land (9385, 5390-5418), a pink field sliver, G/R
  0.61-0.75, or none. The two G/R ranges touch, so the
  sliver's colour alone does not decide: the width does (round 2): the band is 11-13 px where the poly enters, with two lines in it,
  no room for a poly end, field and a box edge; field-facing sides show one line of 13-14 px. The tie: strip y 5416-5421 has poly's colour and the box's east outline runs past it unbroken.
- **`pt`** (register cell): `cdp1_ring.py 9116 3070 3107`, eleven copies: two lines, sliver G/R 0.76-0.87. Firm.
  (2027-01-02, run 7, R81: the sliver's tint and the band's width decide nothing; what the tie stands on now is in "Run 7", piece `r81`.)
- **`xl`** (XOR, the passage y 3689-3695 at x 9261-9296): in the super-resolved median both metal shots are smooth
  there with no line across, and the clean shot shows no field (150/154/102; field there is 192/116/118). Firm.
- **`nl`** (the NOR's load in slice s1): one closed outline x 9005-9135, y 3567-3640 in both metal shots and `acid`. Firm.
- **`b5`** (R41): the thin metal x 8509 over `eof`'s tie box (y 4776-4818): `tools/eof_edgepair.py 8500 8518` finds
  both metal edges on 26 of 43 rows (chip 2), 22 of 43 (chip 1, 6 rows neither), no pad, no hole: no contact. The bit
  lines x 8857 + 390 k over the `_ne` ties (y 5538-5594): both edges on 45-52 of 57 rows in chip 2: no contact.

`tools/cdp1_ring.py` (new) prints the band between a poly and a box copy by copy; its docstring has the reading.

## Run 3 (2026-12-23): re-read item R6, the vertical metals through the rows

R6 asks for every line drawn once at full length through many rows to be looked at where it crosses each row and
channel (trap 11): one metal, or pieces on different nets? An arm or a contact in one row that the others lack?
Four pieces, all re-reads. Views in `cache/scratch/cdp1/r6/` (not in git); every number is from a tool in git.
The method is `rdp2`'s ("Run 4" of its notes): `tools/rdp2_r6.py dark` (stretches with no metal in either metal
shot, slice against slice), `tools/eof_edgepair.py` (the two edge lines, row by row), `tools/eof_marm.py v` (a
flank without an edge line is an arm), `tools/tl3_thin.py`, and a view of what one slice shows alone.

### Piece `rails`: thirteen supply rails, each one metal; 70 px of the slice-1 VCC rail drawn

- VSS x 8796, 9187, 9577, 9967, 10357, 10738: `.venv/bin/python tools/rdp2_r6.py dark 2960 6000 20 8796 9187 9577
  9967 10357 10738 --min 14` prints one stretch, y 2960-2986 at x 8796, 9577 and 10357: those three rails begin at
  the band y 2987-3037, the other three run on north as the feeds. Nothing else of 14 px or more down to y 6000.
- VCC x 9010, 9400, 9790, 10180, 10570: the same command over y 3040-6000: y 3040-3066 at all five (the rail's top
  end in row A's cell), 17 px at y 3686-3702 at all five and 16 px at y 5398-5413 at four (edges beneath, the same
  in every slice).
- Slice 0: `tools/t.sh cdp1 tl3_thin.py 8383 8423 2990 3440 --thr 176 --min 13`, `8420 8460 3440 4390`, `8402 8440
  4400 4900` (VSS, with its two steps) and `8600 8640 3040 4900` (VCC): no stretch but the VCC rail's top, y 3040-3067.
- **The VCC rail of slice 1 between y 4530 and y 4600 was in no file** (`tools/trunks_cross.py v 9010 2950 6000 M`:
  this file to 4530, `cdp2.txt:856` from 4600), so its upper part was an island of drawn metal (`tools/amr_supply.py
  9010,4000`: piece [8968,3065,9038,4530]). The metal is there in both chips (`vcc9010.png`, 2.8x; no dark stretch
  in the command above). Drawn: `M 9010,3290 y4610`. `amr_supply.py 9010,4000` now gives the main VCC piece.
  Geometry only (every `vcc` is one net by its label).
- The three VSS bands at the top and their feeds (band x 8340-9145 to the feed x 9140-9197; 9548-9905 to 9900-9987;
  10300-10720 to the rail x 10738): one sheet of metal each (`band_m.png`, `band_m1.png`, 2.5x). The dark line that
  crosses each band 10 px west of the join (`tools/t.sh cdp1 px.py row 3012 9118 9170 4 metal,metal1`: 78-109 at
  x 9130-9134, both chips) is the edge of a q poly under the band (a1's, a3's and a5's `pt`), 8 px wide.

### Piece `bl`: the bit lines x 8857, 9247 / 9290, 9637, 10027, 10417 and slice 0's 8466 / 8509

`.venv/bin/python tools/rdp2_r6.py dark 3040 5760 9 8857 9247 9637 10027 10417 --min 12`, read with the drawn ends:

- Ends as drawn: all five begin at y 3067 (dark 3040-3067); a2's line leaves the track x 9247 at the jog y 4047
  (no metal on x 9247 from y 4059 to 4261, where c2's own line begins); a3's ends on its pad (9637,4092) (no metal
  y 4100-4261); x 8857, 10027 and 10417 run through channel B/C without a break. One contact each in the big
  channel, as drawn (a ring's two bars round y 4765, 4809, 4852, 4850, 4893).
- Bars of 12-21 px at the same y in all five are edges beneath. The longest, y 3691-3711 and 3725-3742, are the tie
  box of `ne`'s load in row B's XOR (`B 9220,3703:9248,3737`) under the line: `tools/eof_edgepair.py X-10 X+12 3685
  3745 --win 3 --brief --layers metal,metal1,acid1b --shifts="-8,-5,5,8"`: both edge lines on 51-59 of 61 rows in
  chip 2 and 39-58 in chip 1, never more than one row with neither; the clean shot has the pair on 0 rows (the
  box's own pair lies 8 px east there, on 21-36 rows). One metal over the box, no pad.
- What one or two slices show alone, each with both edge lines or the east one on every row (`eof_edgepair.py
  ... --win 3 --brief`): 19 px at (10027, 4466-4484) (east line on 41 of 41 rows, both on 21-23); 21 px at (9637,
  5669-5689) (both on 34 of 39); 14 px at (10417, 3130-3143); 12 px at (10417, 3380-3391), (9637 and 10027,
  3792-3803), (10417, 5630-5641): both on 20-27 of 26-29 rows.
- Arms: `.venv/bin/python tools/eof_marm.py v X Y0 Y1 --w 22` on every stretch of every bit line (8857, 10027, 10417:
  3070-5720; 9247: 3070-4040 and 4262-5720; 9290: 4060-5075; 9637: 3070-4085 and 4262-5720; 8509: 3390-4945; --w 20):
  no flank without an edge line. Control: on x 10634 it finds the link to c5's pad (east flank, y 4217-4231, both chips).
- Slice 0: `rdp2_r6.py dark 3390 4960 9 8509 --min 12`: 37 px at y 4779-4815 (`eof`'s tie box, read on 2026-12-17,
  piece `b5`), the end contact's ring, three bars of 13-15 px.

**The stretch y 5540-5596 in rows D and E (AMB-019, re-read item R85).** The dark test gives 53 px at x 8857, 9637
and 10417, 35 + 19 at x 9247, 34 + 12 at x 10027. Under the line there lie, in `cdp2_cmp`'s copy, the south end of
`ne`'s load strip (the column `D 8842,5510:8860,5584`), its tie box (`B 8836,5558:8864,5584`) and the tab of the
load's gate poly (y 5560-5582). `trace/rde.txt` (2026-11-17) draws each line as two plain pieces and `?M` between
(y 5542-5596); the run of 2026-12-17 read the stretch under R41 ("both edges on 45-52 of 57 rows in chip 2", its
reviewer: chip 1 not fully checked) and drew each line a second time in this file as one plain metal y 5140-5720.
**That second drawing is what the tools see**: with those five lines taken out of this file (tried, not shipped),
`tools/sameconn.py` says `connections identical` and `.venv/bin/python tools/unsure.py --names '^db_b[0-7]$'` says
`5 nets joined only through uncertain items`: `db_b0`-`db_b4`, each in two pieces, the data bus proper (this
file's bus rows, `dbus`, `rdp1`-`rdp3`, `dlat`) and every bit line of `cdp2`, `cdp3` and `cdp4`. So the note in
AMB-019 of 2026-12-20, that no join of named nets rests on the five `?M`, holds only because of this file's
duplicate; the registers R10-R15 are written in bits 0-4 through this stretch and through nothing else that is drawn.
What run 3 measured, at all five unless said:

| Test | Result |
|---|---|
| `eof_edgepair.py X-10 X+12 5540 5596 --win 3 --brief --shifts="-8,-5,-3,3,5,8"` (x 8857, 9637) | chip 2: both lines on 46 and 47 of 57 rows, no row with neither, longest run without both 5 and 3; chip 1: 37 and 40, none with neither, longest 9 and 10. A pair 5 or 8 px east: 0 rows; 5 px west: 0; 8 px west: 18-20 rows in chip 2 (the box's own lines) |
| the same on y 5520-5610, all five lines | chip 2 both on 81-86 of 91 rows; chip 1 70-82; rows with neither: 0, but 2 at x 10417 in chip 1 |
| `--layers acid1b` (no metal in that shot) | the pair on 0 of 57 rows: the two lines are not the column's or the box's |
| control without metal: `eof_edgepair.py 9237 9259 4150 4200 --win 3 --brief` (the track x 9247 after a2's line has left it) | both on 0 of 51 rows in both chips |
| the lines' x | 8847 and 8869 in the stretch, 8846 and 8870 on the plain stretch y 5210-5280: the full width, not a neck |
| `--layers acid` (chip 2 stripped) | not usable: on the plain stretch y 5210-5280 it has both lines on 17 of 71 rows only |
| the bar y 5556-5566 (`tools/t.sh cdp1 textmap.py 8834 5530 8882 5604 2`) | black right across x 8836-8858 in both metal shots: on those ten rows "both" is not evidence (trap 27) |
| `tools/eof_greenw.py X-10 X+12 5536 5600` | green inside the lines at each, of a different size at each (100, 8, 16, 25, 156 px2): the dark greenish east edge of the column (`px.py row 5549 8836 8880 3 all`: tan 183-205/142-175 at x 8842-8848, 74/103/60 at x 8854, pink from x 8866), not a hole of one size as at the line's contact (8857,4893) (101 px2) |
| the same cell 1,778 px south (`cdp2`'s rows B, y 7318-7374, drawn plain in `cdp2.txt:465-`) | the same picture: 27 + 22 px dark (52 at x 9637); both lines on 43-51 of 57 rows in chip 2, 30-41 in chip 1 (`amb19_mos_m.png`, `amb19_mos_m1.png`: the five and two of `cdp2`'s side by side, 2.6x) |

Read from these: the metal's two edge lines run through the stretch at the line's full width in both chips, apart
from the bar's ten rows, where nothing shows in any shot; a break hidden in ten rows would be two metal ends 10 px
apart with no pad, where every other end-to-end pair of metals in this block is 18 px or more apart. No contact:
no ring, no pad, no hole. **This file keeps its plain lines** (the reading of 2026-12-17, now with chip 1 and the
controls). The body of the metal is not seen in either chip (`amb19_s1.png`, 3.5x, four shots; `amb19_s1_8x.png`).

### Piece `m6`: the cell's metal m6 is not joined to row C's q pad (a connection changed)

Since 2026-11-15 the q metal of c1-c4 (`M 9115,3945 y4258` and its copies) was drawn on south into the cell's m6
(top at y 4254), with `@alias r9_b#_q r9_b#_m6`; c5 had its own piece `M 10672,4235 y4257`. Row A's a2 and a4 have
the same pad on `pt` with a metal going north, and there m6 was drawn apart.

- `rdp2_r6.py dark 3040 4560 10 9116 9506 9896 10286 --min 12`: y 4228-4261 without metal at x 9506 and 10286 (34
  px), 19 + 12 px at x 9116 and 9896; y 3040-3067 in row A.
- `tools/t.sh cdp1 px.py col 9115 4226 4270 3 metal,metal1,acid,acid1b`: the pad's ring to y 4241 (72-81 in red),
  then y 4244-4253 **orange, not yellow**: 134-161/109-124/53-71 in chip 2 and 104-129/70-86/29-45 in chip 1 (trap
  16: open poly about 151/104-122/51-54 and 132-146/59-80/43-45; metal 187-203/152-174), a dark line y 4256-4259
  (m6's top edge: 84/33/27), bright metal from y 4262. Control with poly only, a1, where no pad stands above m6:
  `px.py col 9115 3036 3074 3 ...`: 139-151/93-114/44-61 and 120-146/75-95/43-54 at y 3042-3057, the same dark
  line y 3060-3063, the same top. The same numbers at x 9505, 9895, 10285 (y 4244-4253) and at c5 (`px.py col
  10675 4226 4268 3`: 112-145/72-93/44-53).
- Views: `m6pad_m.png`, `m6pad_m1.png` (3x: c1-c4, a2, a4 and a1 side by side, both chips: pad, 13 px of orange
  poly between two dark lines, m6's top, alike in all, a1 without the pad); `m6pad_c1_5x.png` (5x, four shots; the
  clean shot has the poly salmon, protected from both sides, through the 13 px).

Changed: the four q metals end on the pad (`y4236`), c5's piece `M 10672,4235 y4257` is gone, the five aliases
are gone. `r9_b0_m6`-`r9_b4_m6` are five nets of their own again, each a metal with no contact, like `r8_b#_m6`
(Ambiguities 1). No transistor and no equation changes but for the name. c5's link was redrawn with it (geometry):
the metal x 10634 ends at y 4233 (`px.py col 10634 4222 4266 3 metal,metal1`: bare ground 170/141/90 from y 4240;
drawn to 4257 before) and the link to the pad is y 4214-4234 (`tools/t.sh cdp1 textmap.py 10612 4196 10702 4270 3`;
`c5_after.png`, 5x with the trace).

### Piece `tracks`: the other vertical metals, and the tracks that hold several

- Track x 8945 + 390 k holds m3 of row A (to y 3321), the XOR's B line (y 3652 to its pad, y 4018-4192), m3 of row
  C (y 4254-4515) and the piece on the through track in rows D/E (from y 5132 / 5153). `rdp2_r6.py dark 3040 5760
  10 8945 9335 9725 10115 10505 --min 12`: no metal for 54 px or more between each pair (the shortest: (8945,
  4186-4239) between the B line's pad and m3 of c1; y 4512-4544 at all five below m3 of row C). In the open the
  test counts the bright poly rows as metal, so its list is long there; it was read only between the drawn ends.
- Track x 9116 + 390 k: m6 of row A (to y 3322), the q metal of row C (y 3945-4236), m6 of row C: piece `m6`.
- `eof_marm.py v` on x 9334 (5120-5715), 8943, 9723, 10113, 10503 (5135/5160-5695), 8727 (3430-4455 and 4935-5150),
  10634 (3400-4250), 10679 (3360-3965): no flank without an edge line but c5's link. The three pieces
  `cdp1_s3_mfloat`-`cdp1_s5_mfloat` have no arm; they stay metals with no contact.

## Run 4 (2026-12-28): re-read items R19 (east of x 8340) and R22 (`cdp1_reg`)

2026-12-28 17:04 +0000, Matt Godbolt's checkout, on Claude Fable 5.2. Two re-read pieces; one `D` added to the cell
`cdp1_reg`, nothing else changed. `tools/t.sh cdp1 sameconn.py c5d3efb0` and `.venv/bin/python tools/sameconn.py c5d3efb0`
(the branch before the run) both end `connections identical`.

### Piece `r19`: no open area drawn as nothing is a diffusion (x 8340-10850, y 2950-5750)

R19 (tracing guide, trap 21): an open area read as field from the clean shot's green, or from `tools/classmap.py`
without `--open`, may be a large open diffusion. This block's method note said "olive pockets with a thin outline and
green rim are open field". The rectangle was scanned **with every trace file loaded**, by `r9m` run 2's method.

| | Result |
|---|---|
| `tools/r9m_r19.py 8340 2950 10850 5750 --sheets DIR` (`opendiff.py` and `wl_open.py`'s `D-not-drawn`) | 120 groups; 21 of at least 13 px on both sides, in 20 clusters |
| `tools/opendiff.py 8340 2950 10850 5750` alone | 27 groups of 150 px2 or more; **3 are drawn diffusion** (96-100 %: (9130-9141, 3517-3536), (10106-10128, 3588-3597), (10226-10248, 3876-3894)), so the item's own precaution passes here; 24 at 0 % |
| `tools/r9m_slivers.py` (under 13 px on one side) | 99: 95 within 15 px of a drawn metal, 4 not (looked at); of the 95, the eight that are 8 px or more wide and lie against a drawn poly or diffusion were looked at as well |
| `tools/r9m_sens.py` (control: drawn open diffusion classed as diffusion) | 72 % of 117,087 px; of 185 drawn open pieces of 150 px2 or more, 168 would have been listed; the 17 missed are strips 4-14 px wide |

Local control, `tools/tl1_r19.py CLUSTERS.txt` (each group's median colour beside the three nearest drawn open
diffusions):

| | chip 2's metal shot | chip 2's stripped shot, red minus green | clean shot |
|---|---|---|---|
| the nine pockets in the middle of open ground (clusters 4, 5, 7-9, 11-14) | 165-172 / 136-142 / 87-90 | 1 to 6 | khaki, 147-156 / 137-150 / 95-102 |
| the drawn open diffusions beside them | 165-176 / 128-140 / 82-90 | 13 to 26 | dark red-brown to tan, 82-157 / 55-137 / 53-100 |
| the three strips beside a metal (clusters 2, 3, 17) | 160-169 / 135-138 / 87-88 | 11 to 15 | 138-150 / 128-132 / 76-83 |
| `opendiff.py`'s groups (clusters 1, 6, 10, 18-20) | metal, or an outline | 15 to 44 | green, 117-151 / 158-175 |

**What every cluster is** (numbers are `r9m_r19.py`'s; sheets `cache/scratch/cdp1/r19/sheet01`-`07.png`, 2x, chip 2's
metal shot, chip 2's stripped shot, the clean shot, every trace outlined):

| Kind | Clusters | What the photos show |
|---|---|---|
| Plain pocket of field between metals and poly rows | 4 (10436-10459, 3917-4031), 5 (9825-9874, 3921-4074), 7 (10045-10090, 4012-4074), 8 (10215-10264, 4018-4031), 9 (9435-9484, 4047-4075), 11 (10215-10246, 4200-4282), 12 (10435-10459, 4200-4252), 13 (10047-10091, 4201-4252), 14 (8877-8909, 4227-4252) | plain in both chip-2 shots with no outline of its own: bounded by the edge lines of the metals and rows round it. In the clean shot khaki inside a dark line 10 px outside each metal's edge (the edge of the protected margin, trap 2) with a green rim: the note's "olive pockets" |
| The first 10-15 px of open ground beside a metal | 2 (10212-10228, 3051-3089), 3 (10776-10791, 3181-3289), 17 (10045-10060, 4741-4788) | chip 2's stripped shot is red over green there (the metal's ghost, trap 40) and red equal to green from 8 px further on, with no line between: `tools/px.py row 3070 10150 10300 8`, `row 3235 10740 10850 8`, `row 4764 10010 10110 6` (metal,acid,acid1b) |
| Field under the middle of a wide metal | 1 (9944-9960, 2950-2976), 18 and 19 (8600-8623, 5406-5621, under the slice-0 rail) | green-grey in the clean shot between the two pink margins, plain grainy metal in chip 2, no outline: trap 1 |
| Rim of a pad, or the gap between two metals | 6 (10651-10695, 3981-3996), 10 (9307-9352, 4144-4168), 20 (9697-9710, 5587-5605) | green in the clean shot between a pad's ring and the next poly row, 12-15 px, a dark band in both chip-2 shots; cluster 20 is 12 x 10 px in the 25 px gap between the metals x 9670-9688 and x 9713-9733, between a pad and a poly row (trap 3; `tools/px.py row 5596 9676 9736 3`, `col 9703 5572 5620 3`) |
| **Diffusion, not drawn** | 15 (10047-10085, 4418-4437), 16 (9657-9694, 4419-4437) | the tab of `cdp1_reg`'s pass transistor land in two of row C's copies: piece `pass` below |

The four narrow groups away from a metal ((10239-10245, 3787-3819), (10460-10528, 4115-4117), (8348-8377, 5006-5014),
(10781-10783, 5625-5696); `cache/scratch/cdp1/r19/sl/gsheet01.png`) and the eight beside one
(`cache/scratch/cdp1/r19/sl8/gsheet01`-`02.png`) are each an edge line's shoulder or the strip 9-13 px from a metal
inside a plain pocket: the five from `wl_open.py` read red over green by 4-11 in chip 2's stripped shot but for one in a
pocket's corner ((10480-10503, 5132-5143): 29, plain khaki in the clean shot, no outline), and the three from
`opendiff.py` are rims.

**The limit.** What the scan covers is undrawn open diffusion of 13 px or more on both sides and 9 px or more from a
drawn metal. The one real hit, 34 x 15 px, was listed at two of its eleven copies.

### Piece `pass`: the write pass transistor of `cdp1_reg` is 61 wide (R22; a size, no connection)

The cell drew the pass transistor from the part of its land under the bit line metal: `D 8840,3206:8868,3282`, 28 wide
(master coordinates, row A slice 1; row C's copy of slice 4 is +1170,+1194). The land runs on east of the metal in the
open, on both sides of the write line, to x 8904:

- **North of the gate, a tab x 8870-8904, y 3232-3248** (clusters 15 and 16 are this tab at +780 and +1170,+1194). Not
  poly: chip 2's metal shot 172 / 140 / 92 against 173 / 129 / 59 on the write line below it and 170 / 141 / 86 on field
  above; chip 1's metal shot green 119-128 (poly 63-86). Diffusion and not field: chip 2's stripped shot red over green by
  12-18 (field 1-3), the clean shot dark red-brown 118-128 / 97-116 / 70-82 (field 152-158 / 143-160 / 87-96)
  (`tools/px.py row 4434|4412|4456 10046 10074 4 metal,metal1,acid,acid1b`).
- **It is one diffusion with the island under the metal.** The clean shot along the tab's row is protected tan
  (179-195 / 163-166 / 126-130) from x 10014 to x 10041 without a line, where on a row 24 px north, with field east of
  the island, the island's own outline stands at x 10032-10038 (`tools/px.py row 4434|4410 10002 10092 3`). The line at
  x 8868 in the metal shots is the bit line metal's edge.
- **South of the gate the bit line's side is as wide**: x 8872-8904, y 3278-3300 (`D 8838,3276:8882,3327` drew it to
  x 8882): chip 2's stripped shot red over green by 19, the clean shot 143 / 116 / 88, and tan without a line from under
  the contact's pad to x 8876.
- **The land's east edge crosses the gate**: `tools/t.sh cdp1 wl_edges.py row 3264 8826 8936` has a line at x 8905-8907
  in all four shots, in the write line's poly, in line with the tab's east edge (`row 3241`: 8906) and the south part's
  (`row 3289`: 8906); the control row 3215, above the tab, has field from x 8867 to x 8920.
- Every copy: `cache/scratch/cdp1/r19/mosB.png` (the eleven copies in chip 2's two shots and the clean shot);
  sub-pixel medians of rows A and C, `tools/cdp1_sr.py 8825 3195 110 140 --up 4` (`srA.png`, `srC.png`).

Drawn: `D 8866,3233:8900,3299` in the cell (5 px clear of the leg `P 8905,3250:8930,3322`, whose west edge line is at
x 8913 and the land's at x 8906, one band of 13 px; no box there). The extraction now gives the eleven pass
transistors W/L 61/28 (36/23 before). `tools/cdp1_r19at.py X0 Y0 X1 Y1` (new) lists the drawn items at a place.

**The cell's other transistors, by their edge lines** (`tools/t.sh cdp1 wl_edges.py`, master and the copies at
-391,0 and +1170,+1194; all three agree within 1 px):

| Transistor | Lines | Drawn | |
|---|---|---|---|
| pull-down 1 (under the bit line metal) | `col 8853`: 3134, 3190, channel-bright between (238 / 175 / 125 in the clean shot) | y 3133-3188 | fits |
| pull-down 2 | `col 9145`: 3182, 3236 (the gate poly's end at 3248) | y 3183-3242 (and 3180-3240) | 5 px long at the south end; not changed |
| feedback | `col 8985`: 3094-3098, 3117-3118 | y 3099-3124 | 6 px over the south line; not changed |
| load 2's strip | `col 9060`: 3237-3238, 3266-3268 | y 3234-3264 | fits within 4 px |
| load 1's strip | `row 3205`: under the VCC rail's west edge; not read | x 8958-8985 | - |

## Run 5 (2027-01-02): re-read item R22, the pull-downs of rows B, D and E

2027-01-02 10:56 +0000, on Claude Fable 5.2. Four re-read pieces, one method (that of `cdp2` run 5): every pull-down
is cut along its gate, out past both drawn ends of the channel, and the dark lines along the cut in the four shots are
read against the drawn diffusion, at every copy. `tools/t.sh cdp1 cdp1_r22.py xor|nor|de|g0` (new) prints the lines of
every cut at every copy in the master's coordinates (`-v`: with the colours between, as `tools/wl_edges.py` prints
them); `cdp1_r22.py leg` the clean shot down the NOR's leg. **Sizes changed (piece `nor`; after the review also
g2's upper gate and the NOR's load), no connection**:
`tools/t.sh cdp1 sameconn.py 69b38a9d` and `.venv/bin/python tools/sameconn.py 69b38a9d` (the branch before the run)
both end `connections identical`. Views in `cache/scratch/cdp1/` (not in git): `r22_nor2.png`, `r22_leg2.png`,
`r22_leg2e.png`, `r22_leg1.png`, `r22_nor2_after.png`, `r22_nor5_after.png`, `r22_xw.png`.

### Piece `nor`: the pull-down of `ra_eq_r9` is an L in slices 2-5 (259/23, not 164/23; a size, no connection)

The cell `cdp1_nor` (master slice 2) drew the gate as an arm y 3545-3568 over the channel x 9228-9392, a leg "down the
right side" x 9397-9420 and an arm "back left over field" y 3612-3632 to the tie on `ne`; east of the leg the row's
line has a stub, x 9428-9450, y 3510-3610, drawn outside the cell and called a dead end. **The leg is a gate as well**:
the active area runs on under it, from the arm down to y 3608, with the VSS band against its west edge and the stub
against its east edge. So the channel goes round the east end of the VSS band, and the stub is its drain there.

| What | Command | Reading |
|---|---|---|
| The leg is channel-bright, and an edge crosses it where the VSS band ends | `tools/t.sh cdp1 cdp1_r22.py leg`; `tools/t.sh cdp1 px.py col 9421 3536 3644 3 acid1b,acid,acid1` | clean shot, mean red: the arm over its certain channel (x 9385) 237-243; the leg on y 3574-3602 234-243; the same poly 10 px further south, the lower arm over field, 217-220 (210-219 at x 9385). Between the two a dark line across the leg's centre at y 3608-3614 (87-96 / 52-59 / 34-45 at y 3611 in b2..b5; chip 2's stripped shot 57 / 52 / 23, chip 1's fringed shot 49 / 41 / 26), at the y of the VSS band's south edge |
| **Control: slice 1**, whose leg stands beside the load's VCC land and must lie over field | `tools/t.sh cdp1 px.py col 8986 3542 3640 3 acid1b,acid,acid1` | one poly from y 3551 to y 3629, red 209-231 in the clean shot, **no line across it** at y 3605-3614 (212-223) in any of the three stripped shots; its certain channel (`px.py pt 8855,3556`) 234-236 |
| The VSS band runs up to the leg | `tools/t.sh cdp1 px.py row 3590 9370 9460 3 acid1b,acid,acid1`; `cdp1_r22.py nor` | clean shot: tan 193 / 175 / 130 from x 9373 to x 9406, one line at x 9409-9412, the leg from x 9415 (all four copies: the line at x 9408-9412 in both metal shots and the clean shot). Slice 1: the band ends at x 8961, then 13 px of dark (15 in chip 2's metal shot), then the leg from x 8982 |
| The stub lies against the leg's east edge | `tools/t.sh cdp1 px.py row 3590 9410 9466 2 metal,metal1,acid,acid1b` (and `row 3580`) | both metal shots: the VCC rail's edge x 9424-9428, open poly 9430-9434 (117 / 86 / 50: blue under 55), **one line of 3-4 px** at x 9436-9438, the stub's plain diffusion x 9440-9448 (158-167 / 122-132 / 83-87), its outline x 9450-9456, field beyond (155 / 131 / 84). The same lines in b3..b5 (`cdp1_r22.py nor`: 9426, 9437, 9452-9454) |
| The stub is one diffusion with the line | `tools/t.sh cdp1 px.py col 9445 3498 3560 3 metal,metal1,acid`; `row 3535 9424 9470 3` | plain 158-172 / 120-133 / 75-85 without a line from y 3519 (the link's north edge is y 3510-3516) down into the stub; on y 3535 plain from x 9430 to x 9448 |

**What the two fringed shots show between the band and the leg, and why it is not taken for field.** Chip 2's stripped
shot has a dark line at x 9400, a turquoise sliver x 9403-9406 and a second line at x 9409-9412 on the row y 3590, and
chip 1's fringed shot a greenish and then an orange sliver there; both lie under the VCC rail (x 9375-9425), where those
two shots carry interference colours (tracing guide, trap 5), and the clean shot has plain tan up to the one line at
x 9409. The reading rests on the clean shot there, on the line across the leg at the band's south edge in all three
stripped shots, and on slice 1, where neither is so.

Drawn, in the cell (slices 2-5): the arm `P 9205,3545:9436,3568`, the leg `P 9412,3545:9436,3632` (15 px east of where
it was drawn: its west edge line is x 9409-9412, its east one x 9436-9438), the lower arm to x 9436; the active area
`D 9228,3523:9436,3606`, the VSS band to x 9412, the line on east to x 9451, and the stub `D 9434,3512:9451,3606`,
moved into the cell (the four `D` lines outside it are gone). The extraction gave the four transistors 245/23 (one
channel each, arm and leg), and **259/23** with the arm's west end as below. Slice 1's leg and east end are unchanged
(its channel ends at the line x 8967-8969 where x 8962 is drawn).

**The arm's west end** (corrected after review round 5, whose finding 1 it is; the run had left it at x 9228, the clean
shot's line there). In slices 2-5 the open poly between the rail and the bit line is channel: down x 9224 both chip-2
shots have the line's diffusion and the VSS band plain right up to the gate, with one edge line of 7-8 px on each side
(y 3542-3546 and y 3570-3574), the same as down x 9290 over the certain channel, where a real field gap between a poly
and a diffusion is 14 px of dark with a lighter middle (`tools/t.sh cdp1 px.py col 9224 3532 3584 2 metal,acid`,
`col 9290` the same; the control `col 9290 3816 3840 2`, `n2`'s poly against the VSS tab). The clean shot's line at
x 9226-9230 stands on the rows y 3532 and y 3590 as well, where one diffusion runs through: it is the bit line's margin
line (`px.py row 3532|3590 9196 9240 2 acid1b`). Under the rail's margin the clean shot has the overhang: down x 9207
the line's edge at y 3534-3537, pink field, the poly at 206-212 in red (over field), pink field, the band's edge at
y 3579-3582 (`px.py col 9207 3528 3590 3 acid1b`). The edge is in the dark band x 9208-9218 (the rail's edge line
lies there too): drawn x 9214. **Slice 1 differs**: down x 8813, under its rail's margin, the clean shot has tan, the
gate channel-bright (241-250 / 152-185 / 117-130) and tan, and down x 8800 neither poly nor a diffusion on the gate's
rows (`px.py col 8813|8800 3528 3590 3 acid1b`; `row 3556 8806 8850 2 acid1b,metal`: channel-bright from x 8808). Its
poly ends at about x 8806 and its channel begins there: drawn `D 8810,3523:8962,3606`, the arm from x 8804; 152/23.
(**Corrected 2027-01-02, run 6, review round 6**: the line at x 8800-8806 is the active area's edge, not the poly's end.
The arm runs on over field to its own end line at x 8788-8792: `px.py row 3556 8772 8824 2 acid1b,metal,metal1` has
poly over field at x 8794-8798, salmon 195-205 / 130-149 / 90-96 and bright in both metal shots between the two lines.
Drawn from x 8790 again; the channel and 152/23 are unchanged.) The
reviewer placed slice 1's edge only by the other slices (x 8820-8826): the 14 px further west are the tracer's reading.

The load in slice 1: `tools/t.sh cdp1 wl_edges.py col 9095 3535 3660`: y 3568 and y 3637 (drawn y 3570-3638);
`row 3604 9025 9150`: the bar's edges x 9074 and x 9118 (drawn x 9074-9117). It extracted 82/36 because
`D 9116,3503:9140,3640` lay 1 px under the bar's east edge (review round 5, finding 3): drawn from x 9119, 68/43.

### Piece `xor`: the cell `cdp1_xor`, five copies, as drawn

`tools/t.sh cdp1 cdp1_r22.py xor`; master coordinates, and the five copies agree within 2 px in the chip-2 shots.

| Transistor (extracted W/L) | Cut | Lines | Drawn |
|---|---|---|---|
| A pull-down of `n2` (37/23) | `col 9511 3840 3925` | y 3864-3865 and y 3902 in four shots | band y 3863-3900 |
| B pull-down of `n2` (50/27) | `row 3866 9240 9345` | x 9257-9260 (the blob's west end), **x 9269-9272 and x 9315-9317** | column x 9268-9318: 2 px outside each line, left |
| `n2` pull-down of `ne` (39/25) | `row 3810 9185 9270`; `tools/t.sh cdp1 px.py row 3784 9150 9282 3 acid1b,metal,acid` | west: x 9201-9204 in four shots. East: hidden at the bit line's west edge in the metal shots (x 9237-9241); the clean shot has a line at x 9240-9243 across the gate and, 26 px north of it, tan from x 9207 to x 9237, the column's edge at x 9240-9246 and pink field under the bit line (165-179 / 122-134 / 117-124) | column x 9204-9243 |
| series pair, gate 1 (B) and gate 2 (A) (69/22 each) | `col 9487 3660 3800`, `col 9532 3675 3800` | y 3697-3700 and y 3767-3770 in the three chip-2 shots, both gates, five copies | y 3699-3768 |
| load of `ne` (23/49) | `col 9296 3720 3790` | y 3737-3739 and y 3766-3768 | band y 3742-3765 (inside the lines) |
| load of `n2` (27/54) | `row 3819 9380 9445` | x 9394-9398 (9391 once) and x 9425-9429 | strip x 9400-9427 |

The `ne` column lies in the gap between the VSS rail and the bit line (x 9213-9239), where the clean shot shows a
dark-outlined slot (the strip between the two metals' margins, trap 2) and not the column; its two edges were read under
the two margins, as above. The poly of `n2` ends at about x 9192, 10 px west of the column's edge, with grey-khaki field
(155-168 / 116-143 / 105-109, `row 3784`) between the column and the VSS strip under the rail.

### Piece `de`: `cdp2_cmp`'s five copies in rows D and E lie on the master's lines

The cell is `cdp2`'s, and `cdp2` run 5 (2026-12-30) read it at its own five copies and widened the series pair under
`ne` and `p1` (64 wide). `tools/t.sh cdp1 cdp1_r22.py de` repeats its cuts at this file's copies, 1,778 px further north
(the output is in the master's coordinates). Every line stands where `cdp2`'s table has it, in all five copies:

| Transistor | Lines here (s3..s7) | `cdp2` run 5 |
|---|---|---|
| bars 1 and 2 (`p1`, `y`) | x 9289-9291 and x 9423-9429 | x 9290, x 9426 |
| the series pair under `ne` and `p1`, three rows | x 9469-9475 and x 9539-9548 | x 9472, x 9541 |
| the inverter of x | y 7195-7198 and y 7232-7236 | y 7197, y 7233 |
| `c` and `q` gates of net y | y 7328-7333 and y 7366-7371 | y 7330, y 7367-7369 |
| `y` gate of `ne` | y 7412-7414 and y 7450-7452 | y 7413, y 7451 |
| the series pair `c`, `q` of `ne` | y 7403-7408 and y 7474-7478 | y 7405, y 7474 |

What joins the cell in this file (the stubs of x, the row-long line, the input polys) gates nothing.

### Piece `g0`: the two slice-0 gates, as drawn

`tools/t.sh cdp1 cdp1_r22.py g0`.

| Transistor | Cut | Lines | Drawn |
|---|---|---|---|
| g1's pull-down (gate `r8_b0_q`), under the VSS rail | `row 3527 8380 8500` | x 8412-8417 and x 8460-8463 (the clean shot, which has no rail: 8413, 8462); the rail's own east edge x 8471-8477, the poly's end x 8483-8484 | column x 8415-8463 |
| g2's upper and lower gate | `row 3656`, `row 3743 8340 8440` | x 8366-8368 and x 8402-8404 on both (chip 2's stripped shot lacks the east line on the lower) | column x 8367-8405. The upper gate extracted 47/18: the VSS box and its link reached 1 px under the gate (review round 5, finding 2); both end at y 3643 now, 38/22 |
| g1's load, g2's load | `col 8560 3530 3600`, `col 8560 3670 3780` | y 3545 and y 3575; y 3692-3694 and y 3720-3723 | bands y 3546-3576, y 3692-3722 |

## Run 6 (2027-01-02): re-read items R74, R66, R71 and R103

Re-reading only: three pieces. **No connection changed.** Six shapes did, none on a new net and none making a
transistor: two poly stubs added and one rail's end moved, and from review round 6 two diagonals of the staircase
moved 7-10 px east and slice 1's NOR gate arm drawn to its own end (`tools/t.sh cdp1 sameconn.py ba2bfa94` and `.venv/bin/python
tools/sameconn.py ba2bfa94`: `connections identical`, before the round; after it, against 5887e198: Review; 341 transistors and 256 nets in the file as before, the full
extraction 0 errors, 0 warnings). One tool is new, `tools/cdp1_r74.py`. Views in `cache/scratch/cdp1/r6run/` (not in git).

### Piece `r74` (R74): the poly rows under the rails. None steps a track; the layers are as drawn

R74 asks of a row drawn straight under a rail of 40 px or more from a low-zoom view: does it step one track there?
The channels of this block were drawn in the first session from `tools/cdp1_under.py` and 1x views.

- **The long rows**: `.venv/bin/python tools/rdp3_r74.py --file cdp1 --byrow` (rows of 290 px or more; each placed by its
  two edge lines in both metal shots at seven columns across every metal of 38 px or more): 31 rows, 173 crossings. The
  five through lines of the big channel (y 4544, 4588, 4632, 4676, 4719: 13 crossings each), the three straight bit-line
  rows (y 4764, 4806, 4850), channel B/C's five (y 4003-4176) and `db_b6`'s pieces (y 4090, 4132, 4372), the two lines
  under row A's foot (y 3351, 3396: 12 each), `ra_eq_r9`'s row (y 4459) and the write lines' pieces (y 3311, y 4505):
  the largest offset of any column from the drawn centre is 8 px on the poly rows and 10 px on the diffusion line y 5177
  (tracks are 43 px apart), and at the 155 crossings
  without a flag every column stands within 4 px of the crossing's median. Controls: `--row 9231 12600 12850` and `--row
  9275 12600 12850` (the mid-right array's two lines that do step) say STEP.
- **The 18 crossings flagged STEP** each have one to three columns without a pair of lines, and the other columns on
  the drawn track. Looked at:
  - Fourteen are the write line's piece from one cell to the next (y 3311 in row A, y 4505 in row C), at the column 6 px
    west of the VCC rail (the cell's VCC pad ends 8 px north of the row there) and at the two or three east columns under
    the next VSS rail, where the row turns north into that cell's leg. View `flagA.png` (4.3x, clean shot and chip 1's
    metal shot, x 8950-9240): one straight row y 3300-3322 from the elbow to the leg, field between it and the line y 3351.
  - y 3396 at x 8434, east of slice 0's rail: the rail's widened part begins on this row (below). `tools/t.sh cdp1
    textmap.py 8364 3330 8480 3450 2` and view `flagB.png`: both lines (y 3340-3362, y 3385-3408) run straight across
    x 8364-8478 in both chips.
  - y 4089 at x 10758 and 10771, the east edge of the last rail: `tools/t.sh cdp1 px.py col 10758 4030 4112 3
    metal,metal1,acid1b` and `col 10771`: chip 1 has a blot at y 4078-4090 on the first, both metal shots are dark on the
    second (the rail's edge band); the clean shot has the row at y 4084-4096 on both, as it has the row y 4046 above it.
  - y 4372 at x 8408: the rail's piece that steps back west begins at y 4382, on the row's lower line (`px.py col 8408
    4352 4400 2`: the row salmon at y 4366-4378).
- **The six stepped lines**, which `rdp3_r74.py` leaves out (it takes a row from its item's bounds, and these are paths
  with a diagonal): `.venv/bin/python tools/cdp1_r74.py segs` gives it each straight stretch as a row: twelve stretches,
  65 crossings, no STEP, largest offset 4 px.
- **The staircase** (x 9423-9580, between the VCC rail x 9375-9425 and the VSS rail x 9551-9603): `.venv/bin/python
  tools/cdp1_r74.py stair 9390 9624 6` finds the poly rows down a column every 6 px (in the open by chip 2's metal shot's
  colour, under the rails by the clean shot's). Six rows at every column that is not a rail's edge line, each moving
  down one track without a break:

  | Line | From track | To track | Its diagonal, by the cuts |
  |---|---|---|---|
  | `db_b7` (slice 2, row A) | 5068 | 5111 | x 9423 to x 9466 (5067 at x 9414, 5083 at 9438, 5101 at 9456, 5111 at 9468): it begins at the VCC rail's east edge, not under it. Drawn x 9412-9455 until review round 6 |
  | `db_b6` | 5025 | 5068 | x 9444 to x 9487 (5033 at x 9450, 5044 at 9462, 5060 at 9480). Drawn x 9437-9480 until review round 6 |
  | `hsw_eq_r3` | 4981 | 5024 | x 9468 to x 9510 |
  | `db_b5` (slice 0) | 4938 | 4981 | x 9492 to x 9534 |
  | `db_b4` (slice 1) | 4895 | 4937 | x 9510 to x 9558 |
  | `db_b3` (slice 2, row C) | 4852 | 4895 | x 9534 to x 9588: 4877 at x 9558, 4888 at 9570, 4892 at 9576, 4894 at 9582, under the VSS rail |

  Six in on tracks 4850-5068, six out on tracks 4893-5110, in the same order; no row on track 4850 under the VSS rail
  (slice 3's own line begins at its pad, x 9620). View `stair_a.png` (2.7x, chip 2's metal shot and the clean shot, the
  trace outlined): each outline on its line. The register bits agree with it: row A's six cells come out as data bits
  5, 4, 7, 6, 1, 0, the bits the datasheet gives R8, and row C's five as bits 4 to 0.
- **Layer** (R78's question, answered by the same run): 17 crossings are flagged. Fifteen are rows drawn poly whose
  clean-shot red minus green under the rail is 38-41 against a line at 42 (blue 104-120, poly's side); two of them
  read in the open beside their rail, `px.py row 4178 9140 9236 6 acid1b,metal,metal1` and `row 4590 9356 9446 6`:
  orange in both metal shots (chip 2 162-175 / 108-131 / 53-62, chip 1 133-161 / 66-81 / 29-48). Two are the row-long
  diffusion line of rows D and E (y 5177) under the VSS rails x 9162-9212 and x 9552-9602 (red minus green 40 and 35,
  blue 108 and 120): `px.py col 9187 5158 5198 2 acid1b,metal,metal1,acid`, `col 9577`, `col 9967` give the same line at
  all three (edges y 5166-5168 and 5186-5188, 190-201 / 146-164 / 113-132 between), and `px.py row 5177 9136 9250 4`
  and `row 5177 9916 10020 4` have it plain in both metal shots in the open on each side of the rail (chip 2 156-173 /
  123-138 / 74-89, chip 1 green 122-136, where the poly rows have 66-81): diffusion, as drawn.
- **Shorter rows outside the cells** (`rdp3_r74.py --file cdp1 --min 100 --byrow`): the output tap's poly under slice
  1's rail (y 3437), the links of `ra_eq_r9`'s line under each VSS rail (y 3512-3532), the three `t` input pieces
  (y 5740): no flag, offsets to 6 px. g1's and g2's gate rows end at slice 0's rail (flagged at their ends; read in run
  5). The other short items are pieces of the cells.
- **Found on the way, geometry only: slice 0's VSS rail widens east about 20 px further north than drawn.** Its piece
  x 8414-8466 was drawn from y 3425. `px.py col 8450 3368 3432 2 metal,metal1,acid1b` and `col 8440`: bright metal
  from y 3412 in both chips, the lower line's lower edge line at y 3406-3410, half-bright at y 3398-3404 (chip 2 168-184
  / 139-143 / 73-83; chip 1 orange, 129-147 / 66-107 / 24-42), and the clean shot protected from y 3388 (the row salmon
  to x 8474, `px.py row 3400 8420 8486 3`). Drawn from y 3405 now: the metal's north edge lies on the lower line's row,
  within about 8 px. No contact is there.

### Piece `ends` (R66, R71): the free ends of `cdp1_reg`, `cdp1_nor` and `cdp1_xor`. As drawn

`tools/t.sh cdp1 cdp2_ends.py 8745 3040 9225 3330` (the register cell), `9150 3440 9560 3700` and `8700 3415 9150 3700`
(the NOR cell, slice 1 and the load), `9150 3650 9560 3990` (the XOR cell) list the ends that no box, contact or other
shape takes up: four, none, three and two. Six of the nine are corners the tool does not see as joined (the load
strips' tops, the q1 row's end at its gate, the tap's poly, the A input's jog, the write line's end at the next leg).
Read in the photos:

- **The west end of `ra_eq_r9`'s line** (`D 8778,3512:8850,3540`, under slice 1's VSS rail): `tools/t.sh cdp1 px.py row
  3526 8736 8862 6 acid1b,metal,metal1`: tan (198-205 / 170-183 / 132-141) at x 8784-8820, an edge line at x 8778 in both
  metal shots 10 px inside the rail's own edge line, pink at x 8766, and bare ground in both metal shots in the open
  west of the rail (156-165 / 129-140 / 82-86). **Closed, as drawn.**
- **Its east end** (`D 10598,3510:10765,3530`, under the last rail): `px.py row 3520 10700 10812 7`: tan to x 10756,
  the edge at x 10763-10770, khaki field and bare ground from x 10777. **Closed, as drawn.**
- **The north end of the XOR's A gate** (`P 9521,3684:9543,3842`), 15 px beyond its diffusion: `.venv/bin/python
  tools/cdp2_cols.py col 9532 3652 3706 3 --off "-390,0 0,0 390,0 780,0 1170,0" --layers acid1b,metal`: chip 2 has bare
  ground (153-165 / 130-143 / 74-87) from y 3652 to y 3676, the end line at y 3679-3685, poly at y 3688-3691, at all five
  copies. **Free over field, as drawn.**
- **The two ends of the register cell's feedback diffusion** (`D 8905,3099:9132,3124`; R66's "far side of the hold
  device"), each drawn ending in a tie box. West (the box `B 8898,3097:8928,3130` under x's arm): `tools/cdp2_cols.py row
  3112 8832 8912 5 --off "<the eleven copies>"`: under the bit line the row is salmon at all eleven (x's poly, 217-235 /
  147-173 / 105-130), no tan. The copy with other metal over it is row C's slice 2, where row A's bit line passes over
  the box at x 9282-9298: `tools/t.sh cdp1 px.py col 9290 4280 4412 3 acid1b,metal,metal1`: pink field north of the box
  (master y 3086-3095), pink field between the box and q1's band (y 3128-3143), q1's band and the tab (y 3152-3173), the
  load's tie box, pink field south of it (from y 3203). East (the box `B 9096,3092:9134,3126` under `pt`): `cdp2_cols.py
  row 3112 9128 9178 5`: pink field (186-200 / 105-124 / 115-129) at x 9158-9178 under the next rail, at all eleven.
  **Both ends stop in their boxes, as drawn.**
- The end of q1's poly row at the second inverter's gate (x 9157) stands 1 px from the next slice's VSS land as drawn:
  that is the gate's own source side (its width was read in run 4).

The copy offsets: `"-391,0 0,0 390,0 780,0 1170,0 1560,0 0,1194 390,1194 780,1194 1170,1194 1560,1193"`.

### Piece `r103` (R103): the first and last copy of each row of cells. As drawn, but for two stubs

Mosaics of the rail at each row's end beside a middle one, in the clean shot (`r103_reg_clean.png`, with
`r103_reg_metal.png`: x 8736-8860, y 3050-3340 at the offsets -393,0 / 0,0 / 0,1194 / 390,1194 / 1942,0 / 1942,1193;
`r103_b_clean.png`: x 9128-9254, y 3486-3910 at -390 / 0 / 1170 / 1551; `r103_de_clean.png`: x 9128-9254, y 5150-5710 at
the same four), then cuts.

- **Rows A and C, west ends** (slice 0 of row A, slice 1 of row C). The cell's ground land under the rail is as the
  middle copies' (`tools/cdp2_cols.py col 8787 3056 3250 5 --off "-391,0 0,0 0,1194 390,1194"`: edge y 3131-3136, land to
  y 3186, field from y 3196), and the part south of it that the middle copies have (to y 3234) is the previous cell's
  source, drawn by that cell: absent at a west end, and not drawn there. The grounded poly and its contact are there as
  drawn. **The write line runs on west of the first leg**, along the row's own track, and ends closed under the rail:
  `tools/t.sh cdp1 px.py row 3311 8372 8394 2 acid1b,metal,metal1` (pink field x 8376-8384, salmon from x 8388; khaki
  field west of the rail) and `row 4505 8762 8784 2` (pink x 8768-8774, salmon from x 8780), `px.py col 8400 3288 3332 2`
  and `col 8790 4482 4526 2` (the row's two lines at its own y). The cell draws only the leg. **Drawn**: `P 8386,3300:
  8416,3322` (`wr_r8`) and `P 8777,4494:8807,4516` (`wr_r9`); overlays `ov_stubA.png`, `ov_stubC.png` (4.3x). Nothing
  else lies under either stub. (`cdp2` run 10 found the same stub on its strobes.)
- **Rows A and C, east ends** (the last rail, x 10711-10765). The closing land is drawn by itself, not as the cell's:
  `tools/cdp2_cols.py col 9177 3126 3250 4 --off "0,0 1560,0 1560,1193" --layers acid1b,metal,metal1`: its north edge at
  y 3154-3158 (drawn 3152), its south edge at y 3230-3238, where a middle copy's land begins at y 3134. The write lines
  run on east into `wrs`' poly (its ports at x 10782). As drawn.
- **Rows B** (the NOR and the XOR). Slice 1's rail: the line's closed west end, slice 1's own land, no VSS strip of a
  previous slice under it and no west arm on the bottom land, as drawn. The last rail: the line's closed east end,
  nothing below it to y 3695, then the wide ground diffusion with its contact at (10737,3864), to x 10773 at the
  bottom, as drawn. Slice 5's copy is as slice 2's.
- **Rows D and E** (`cdp2_cmp`; `cdp2` run 10 read its own rows B and left these). Slice 1's rail (west of `r11_s3`):
  the row-long line begins at x 8795, no land of a slice further west at y 5240-5300, the cell's own lands (y 5410-5460,
  west edge x 8780; y 5630-5700), the chain's poly arriving from the west at y 5465-5490. The last rail: the land of
  `r11_s7` at y 5240-5300, no middle land, the bottom land with its contact (10740,5653), the chain's stub ending under
  the rail at x 10747. As drawn by the run of 2026-12-17.
- **A size, left**: the ground contact of `cdp1_reg` is an oval of about 28 x 44 at the middle copies and a squarish
  hole of about 30 x 30 at the two west ends and at the last rail (the two mosaics). The cell draws `s=28x44` at all
  eleven; the hole lies inside the land at each. Not redrawn (Not done).

## Run 7 (2027-01-02): re-read items R11, R101, R81 and R28

Four re-read pieces, one batch. **Nothing in the trace changed** in the four pieces; review round 7 found the VSS band
over slices 0 and 1 drawn 38 px too far west (geometry only, fixed: "Review"). Views in `cache/scratch/cdp1/r11/`, `r101/`, `r81/`,
`r28/` (not in git); every number is from a tool in git. New: `tools/cdp1_r101.py`.

### Piece `r11` (R11, trap 16): the fifteen contacts that two metal items reach

`.venv/bin/python tools/padjoin.py --file cdp1` lists fifteen contacts in six cases. All are joined as drawn.

- **A, pad a4 (10287,3028)**, `r8_b1_q`: this file's metal north from the pad and `shm`'s piece of the same metal.
  `.venv/bin/python tools/bc2_r11.py 10287,3028 --clean --len 60`: from the north the ring (14 px) and then metal for
  39 px, the clean shot protected all the way; nothing from the south or the west; to the east a metal 38 px off behind
  10 px of bare ground (156/136/88). One metal, not two side by side: `tools/t.sh cdp1 px.py row 2990 10266 10310 2
  metal,metal1` and `row 2900 ...`: edge lines at x 10277 and x 10298 at both heights, in both chips.
- **B, a2's pad (9290,5070)**, `db_b7`: row A's line arrives from the north, the piece on the through track leaves
  south (this file's and `cdp3`'s drawing of it). Lines at x 9280 and 9301 north and south of the pad (`px.py row 5000
  9272 9310 2`, `row 5098 ...`), the pad's at x 9277 and 9303. `.venv/bin/python tools/rdp3_r6.py pad 9290 5070 N --line
  9280 9301 --padl 9277 9303 --reach 50`: a pair of the metal's own lines on every row in both chips; `S`: rows without
  pair or body 1 and 2. `px.py col 9291 5076 5124 2 metal,metal1,acid1b`: bright metal from y 5088, the jog y
  5088-5120. West of the pad a separate metal passes 32 px off, with green ground between in the clean shot.
- **C, (8616,3543)**, slice 0's VCC rail where its two drawn pieces meet (y 3520-3530): `.venv/bin/python
  tools/lc3_r11.py col 8600 3480 3610 8620 3480 3610 8640 3480 3610` and `c_rail.png` (3.6x, three shots): one rail; the
  line across it at y 3510-3515 is in the clean shot too (the north edge of the land beneath), the ring of the contact
  stands inside the rail.
- **D, (8987,4458) and its four copies in row C**: the cell's VCC contact under the rail's widening, where the cell's
  necked polygon and the straight rail line overlap. `d_rowA.png`, `d_rowC.png` (3.2x, three shots): the same sheet of
  metal with the same ring in row A, where the rail begins, and in row C, where it passes through.
- **E, (9180,5252) and three copies, (10707,5252) and (10740,5252)**: `cdp2_cmp`'s two ground contacts, the east one
  under the rail, the west one under the rail's tab (`cdp2` run 6 read them at its own rows). `.venv/bin/python
  tools/lc3_r11.py row 5240 9120 9220 5240 9510 9610 5240 9900 10000 5240 10290 10390 5240 10670 10775 5222 9120 9220
  5222 10670 10775`: on the tab's row no line where the rail's edge would be (x 9158-9162) and the west ring's outer side
  at x 9133-9158; on row 5222, above the tab, the rail's edge line at x 9153-9158 with ground west of it. The same at
  the last slice, where the rail is x 10719-10766. Both contacts are on one land.
- **F, (6755,5430)**: `fld`'s copy of `cdp1_xor` (its input B pad), on which `fld`'s metal arrives from the north. Lines
  at x 9323 and 9345 (master; `px.py row 3760 9316 9356 2`), the pad's at x 9321 and 9353. `.venv/bin/python
  tools/rdp3_r6.py pad 9336 3672 S --line 9323 9345 --padl 9321 9353 --reach 50 --dx "-390 0 390 780 1170 -2581" --dy
  "0 0 0 0 0 1758"`: the cell's line arrives from the south at all six (rows without pair or body 1-3; 6 in chip 2 and 2
  in chip 1 at slice 5). The same with `N --reach 45`: nothing north of the pad at this file's five (23-27 rows bare in
  both chips), `fld`'s metal on every row but one or two at its copy.

### Piece `r101` (R101): every pad on a thin vertical metal

R101 asks whether a metal said to run onto or through a pad stops short of it. `TRACE=cdp1 .venv/bin/python
tools/cdp1_r101.py` lists every contact of the file on which a drawn metal has a thin vertical arm (113, the cells'
copies included) and runs `tools/rdp3_r6.py`'s row test north and south of each, with the line's and the pad's edge
lines measured at the place: 95 agree with the drawing at once; the 18 it flags were read one by one (`--rows --region
X0 Y0 X1 Y1` prints the row strings). **Each is as drawn.**

- **Row C's q pads (9113 + 390 k, 4222) and c5's (10672,4221)**: the tool's "drawn to the south" is m6, whose top is
  at y 4254. At c4 and c5 15-19 rows are bare in both chips. At c1-c3 the row test finds lines there (`pt`'s own: the
  poly is as wide as the metal), and the colour decides, as in run 3: `tools/t.sh cdp1 px.py col 9505 4238 4264 2
  metal,metal1,acid1b`, `col 9895 ...`: orange on y 4244-4252 (chip 2 134-168/90-120/44-65, chip 1 119-144/77-90/35-50),
  m6's top line at y 4254-4258. **q's metal ends on the pad; m6 is apart.**
- **Row B's pads at the top of the q metals (9113 + 390 k, 3958), north side**: `px.py col 9117 3900 3946 3`, `col
  9897 ...`: orange open poly (157-168/104-120/55-64 in chip 2, 130-154/60-89/39-58 in chip 1): row B's poly, no metal.
- **(10680,3354), north**: m6 of row A ends at y 3322; 13 and 10 rows bare to the pad. Two metals, as drawn.
- **`cdp2_cmp`'s m4 at its lower contact (9075 + 390 k, 5495), south**: `px.py col 9072 5506 5548 3`, `col 9852 ...`:
  the ring, the land's edge, bare ground on y 5527-5533 (143/128/77; the clean shot green, 92/107/60), then an orange
  poly row. The line ends on the pad.
- **`cdp2_cmp`'s m3 south of its middle contact (8899 + 390 k, 5564)**: 7-13 rows without pair or body on y 5588-5607
  at all five copies. One metal. Its edge lines there are x 8886 and 8908 (`px.py row 5598 8876 8924 2`, `row 5614
  ...`; on row 5520 the tool had taken the load block's lines, x 8894 and 8916). `tools/t.sh cdp1 textmap.py 8872 5576
  8924 5616 2`, and rows 5586-5608 at dx 390, 780, 1170, 1560: two bars (y 5588-5590, the pad poly's south edge; y
  5602-5604, the north edge of the poly row y 5607-5625) with the metal's bright body between them on y 5594-5598 in
  both chips (160-207 in red), and in the clean shot a pink stripe x 8884-8912 between green ground on both flanks, of
  the same width on every row y 5590-5604 at all five: no neck and no open colour such as a gap leaves.
  `rdp3_r6.py pad 8898 5564 S --line 8886 8908 --padl 8883 8912 --reach 60 --dx "0 390 780 1170 1560"`: the pair on
  every row from y 5592. Views `m3_s3.png` (4x), `m3_whole_s3.png` (3.3x, three shots).
- **The XOR master's lower B pad (9336,3858), south**: `px.py col 9334 3820 3900 2 metal,metal1,acid1b`: the ring y
  3866-3872, the pad poly's end at y 3875, an edge beneath at y 3880-3884, and the metal's own pair of lines from y 3879
  (the clean shot has no pair on any row). Through, as at the four copies.
- The rail contacts the tool also lists are piece `r11`'s case D.

What the test leaves unseen at every pad: the ring's own rows (5-6) and any bar over an edge beneath (up to 8).

### Piece `r81` (R81, trap 46): the tie of `pt` and the two load ties

R81 asks for ties that were made firm on the width of a dark band to be read where field shows in its own colour,
beside a certain two-net junction. `p1` was read with `cdp2_cmp`'s ten copies by `cdp2` run 10. OFF is the eleven
copies of `cdp1_reg`: `"-391,0 0,0 390,0 780,0 1170,0 1560,0 0,1194 390,1194 780,1194 1170,1194 1560,1193"`.

**`pt`** (`B 9096,3092:9134,3126`, `pt` entering from the north, under m6). **The tie stands.**

- The band, clean shot: `.venv/bin/python tools/cdp2_r81.py col 9113 3060 3135 --offsets "$OFF" --sum --band 3084
  3108`: a line at y 3087-3089 (86-110/57-78/37-57), a sliver at y 3089-3092 (98-122/68-85/63-77), a line at y
  3093-3098, then the box's cream floor. The sliver's tint (G/R 0.66-0.81, B/G 0.80-1.03) decides nothing here: the two
  lines themselves have blue at or over green.
- Controls on the same column, under the same metal. (a) The box's south side, which faces field (`cdp2_r81.py col
  9113 3112 3158 --offsets "0,0 1170,0 390,1194"`): one band y 3113-3127 with one minimum, then pink field at full
  brightness (180-195/115-120/115-128). (b) A poly's edge facing field (q1's row, y 3150-3153 and y 3170-3171): a dip to
  174-187 in red, no dark line. (c) A certain two-net junction, q1's row beside q's diffusion (`col 9113 3120 3200
  --sum --band 3172 3190`, all eleven): salmon, 4-5 px of pink at 184-193 (y 3172-3176), one line (y 3179-3182), tan.
  So a poly that ended short of the box would show no line at its end and pink before the box's one line; `pt` shows
  two lines and no pink.
- Chip 1's fringed shot (`--layers acid1 --sum --band 3084 3098`): the sliver is red over green at ten copies (G/R
  0.69-0.86), and c1's band is dark right through with red over green; the gap of control (c) (`--layers acid1 --ref
  gap:3171:3175 --ref field:3132:3144`) is green over red at all eleven (G/R 1.15-1.65; field 0.95-1.08).
- The certain tie of the same cell, x's tail into its box under the bit line (`cdp2_r81.py col 8855 3186 3222
  --offsets "0,0 1170,0 390,1194" --layers acid1b,acid1`): the same picture in both shots: two lines 5 px apart, a
  sliver with red over green by 16-24 in the fringed shot, and 3-5 px of neutral colour just inside the second line
  (the box's floor), which `pt`'s box has too.

**g2's tie** (`B 8497,3738:8527,3772` under the thin metal x 8509; the plate's foot `P 8522,3745:8540,3768`). **Stands.**
`.venv/bin/python tools/cdp2_r81map.py 8510 3728 8544 3778 --layer acid` and `--layer metal` (chip 2, 1 px): on rows
3730-3739, above the foot, the diffusion column's outline (x 8518-8524), a sliver of ground 6 px wide (x 8526-8532, tan
or green, R+G+B 240-330), the plate's own edge line (x 8533-8536) and poly from x 8538; on the foot's rows,
3750-3762, one wall (x 8517-8527) and poly's colour from x 8529 on east, with no second line and no sliver.
`cdp2_r81.py row 3757 8498 8546 --layers acid1b,acid1,acid,metal`: red over green by 30-49 from x 8527 in chip 2's two
shots. The foot is there, on the box's rows only, and no ground lies between it and the box where the rows above show
ground at the same columns. View `g2tie.png` (3.6x, three shots).

**The tie of `cdp1_g1tie`** (`B 8529,3498:8560,3529` north of the plate's west end, in the open; copies at dy 0, 352,
521, 694, the last three `shm`'s gates). **Stands, on chip 2's two shots only.** `cdp2_r81map.py 8522 3494 8578 3540
--layer acid --offsets "0,0 0,352 0,521 0,694"`: the box's north wall has a black core (R+G+B 30-90), the plate's
north outline where it faces field east of the box (x 8562-8578) is one line of 90-120; on the box's columns (x
8541-8552), between its bright centre and the plate, nothing is darker than 120-180: a half-bright strip 8-10 px tall
with weak lines, inside one heavy outline that runs round the box and on as the plate's. `cdp2_r81.py col 8546 3504
3538 --offsets "0,0 0,352 0,521 0,694" --layers acid`: a bump between two weak minima (114/110 at g1, 108/83-84 at the
other three); the control, `col 8572 ...`, the plate's edge facing field: neutral field (152/151), one minimum of
46-61/24-41, the plate. That is a buried contact's look from the side its poly comes from (tracing guide, trap 24: no
core line on that side). **Chip 1's fringed shot does not help here**: inside the open group it shows interference
colours (at x1 a neutral blob at 161-169 on y 3529-3532, at g1 and nand red over green throughout, at inv dark), though
field east of the box reads neutral; R81's own test is therefore not made for this tie. Views `g1tie.png` (3.6x),
`g1tie_4.png`, `x1tie_4.png` (5x, four shots). The structure argues the same: a buried-contact box at the end of an arm
of the output band, with no poly near it but the plate.

### Piece `r28` (R28, trap 25): the ten places where a wire of this file crosses into another block

`.venv/bin/python tools/r28_sheets.py --control --out cache/scratch/cdp1/r28` (sixteen real ends, looked at first) and
`--prefix cdp1 --out cache/scratch/cdp1/r28`: ten places on one sheet. **Each is one wire for 100 px on both sides.**

| # | Net | Layer | Place | Read |
|---|---|---|---|---|
| 1 | `cdp2_w7128` | D | 9040,5177 | looked at closer, below |
| 2-5 | `r8_b4_q`, `r8_b5_q`, `cdp1_b5_a`, `r9_b0_q` | P | x 8285-8340, y 2985, 3024, 3351, 3396 | one salmon row across the tile in the clean shot, under the bus metals |
| 6, 9 | `r8_b0_q`, `r8_b1_q` | P | 8350,3527; 8350,3743 | `tc1`'s pad west of the port, the row on east as g1's and g2's gate |
| 7, 8 | `r8_b0_q_n`, `tc1_w1` | P | 8290,3570; 8290,3701 | from the gate's output box west across the port without a break |
| 10 | `db_b6` | P | 8340,4372 | one row across the tile |

Place 1 is a diffusion line that leaves the metal's cover at the port: under metal west of x 9034 (cream in the clean
shot), in the open east of it, where the clean shot has it dark red-brown as it has open poly. It is diffusion, and one
piece. `tools/t.sh cdp1 px.py row 5177 8960 9130 10 metal,acid,acid1b` and `col 9075 5150 5204 3`: east of the port
175-180/130-133/79-88 in chip 2's metal shot (open poly there has green under 125 and blue under 55) and red over green
by 23 in chip 2's stripped shot (field 0). `px.py row 5177 9026 9058 2 metal,metal1,acid,acid1b`: each shot has one
line across the strip, at a place of its own (the metal's edge at x 9034-9040 in the metal shots, x 9038-9040 in chip
2's stripped shot, the margin's bar at x 9044-9046 in the clean shot), with the strip's own colour at that place in the
others: no break. Run 6's review had read the same line under the rail x 9162-9212.

## Review

The runs of 2026-11-14/15 had no recorded review. The rounds below cover the run of 2026-12-17 (one full review in two halves,
two fresh agents started together on commit 3092667a), and the items of the older cells re-read in it.

**Round 1 (full review, west half: slices s3, s4, the line's west end, `db_b7`'s jog; piece `g0` and `shm`'s gates), 2026-12-17.**
Told to suspect: copies differing from the master, the jog, the line's join to `cdp2`'s piece, s4's t input, contacts of the thin
metals x 8314 and x 8509, `r8_b0_q_n`'s corner, the four north-edge ties. Checked by views at 2.3-5.5x in four or five shots,
correlation, profiles, the full extraction. One finding, geometry only: `shm`'s output bands were drawn 3-10 px too far north at the
loads (NAND: drawn from y 3888, edges y 3897 and 3927 under the plate). Confirmed by my own profiles at x 8497 and 8560 in `metal`
and `acid` and fixed in `trace/shm.txt`: all five loads of the column now extract at W 30.

**Round 2 (full review, east half: slices s5-s7, the line's and the chain's east ends, the floating metals; pieces `p1`, `pt`,
`xl`, `nl`, `b5`), 2026-12-17.** Told to suspect: copies differing from the master, the ends at x 10746, contacts under the floating
metals, whether the ring test proves the `p1` joins, the XOR's passage. Checked at 3.6-5x in four shots, `cellcheck`, medians,
profiles. Two findings, both geometry only, both confirmed and fixed: (1) s7's chain stub was drawn to x 10804, over field; it ends at
x 10746 (the cell's poly now stops at the rail and each copy that goes on has its own piece); (2) the tie of `ra_eq_r9`'s load was
drawn 10-16 px too far west: the box is (9086-9121, 3508-3546), the neck x 9092-9117. A caveat on the ring test is worked into piece
`p1`. Not fully checked: that the bit lines go on unbroken over the `_ne` ties in chip 1 (edges seen in chip 2).

The fixes change no connection, against the reviewed commit:

    tools/t.sh cdp1 sameconn.py 3092667a              connections identical
    .venv/bin/python tools/sameconn.py 3092667a       connections identical

Round 2: no findings that change a connection.

**Round 3 (full review of run 3's batch: pieces `rails`, `bl`, `m6`, `tracks`), 2026-12-23 16:30 +0000**, one fresh
agent on commit 50f66c00, 21 images (`cache/scratch/cdp1/review-3/`). Told to suspect: the bit lines at y 5540-5596
(supported, refuted or not decidable?), the gap between the q pad's metal and m6 in row C against a1, a2 and a4, the
rails where two drawn pieces meet and at the top bands, a contact or an arm in one row only, the ends of row A's
lines of slices 2 and 3. Checked at 4-6x in the metal shots and the clean shot, with `px.py`, `eof_edgepair.py`
(the counts above reproduced at all five lines), `rdp2_r6.py`, `trunks_cross.py`, `busl_mdrawn.py` on 23 cuts,
`sameconn.py 66f5f995` (only the five m6 splits), `unsure.py` (0 nets for `db_b#`, q, m6).

- Found correct: m6 apart from the q pad at c1-c5 (open poly: chip 2 118-157/73-114, chip 1 104-135/68-85, against
  metal 171-219/150-188; chip 2's stripped shot dark there at c2-c5), c5's link and foot; m6 and m3 alike in all
  eleven copies; no rail with more than 17 px without metal in either chip alone, the band joins (poly edges of 6-9
  px), slice 0's steps; eleven cell contacts and the channel contacts of the bit lines, the jog a corner, the tracks
  x 9247 and 9637 empty to y about 4258; the XOR's tie box and c2's box under x 9290 pass-overs; the tracks' gaps
  and free ends, no arm.
- **The bit lines at y 5540-5596: "supported, with one limit".** Beyond the counts: the east edge line (x + 11) with
  a dim stripe inside it crosses the bar's rows at all five in both chips (a brightened view at 6x); the bar spans
  only x - 22 to x + 3 and runs on west past the metal, so it is a feature beneath; the clean shot has protected poly
  at x + 8 to x + 14 on y 5546-5554 and open poly beyond; chip 1 has metal's yellow at x + 5 to x + 8, y 5566-5580.
  No contact (no ring with a bright centre, no widening, no hole on the poly; the green is a strip along the
  column's edge, 8-156 px2 by slice), no arm, all seven copies alike. The limit: on the bar's ten rows the west
  two thirds of the line are black in both chips, so a break confined to them is not excluded, and no copy of the
  cell without the line exists as a control.
- Finding 1, geometry only, not of run 3: a4's q pad, contact and metal were drawn 11-12 px west of the metal (body
  x 10280-10292, edge lines 10276 and 10298 in both chips). Confirmed (`tools/t.sh cdp1 px.py row 2970 10262 10304
  3 metal,metal1`: dark at 10274-10277 and 10295-10298; `row 3028`: the pad's bright centre x 10280-10292) and
  moved: `P 10272,3008:10302,3046`, `C 10287,3028`, `M 10287,3044 y2950`, the label with it (`a4_after.png`, 4x).
- Finding 2, geometry only, not of run 3: the third VSS band's west end is at x 10326, drawn 10300. Confirmed
  (`px.py row 3012 10294 10340 3 metal,metal1`: bare ground x 10312-10321, edge line 10324-10327) and redrawn.
- Not checked by the reviewer: slice 0's line over `eof`'s box (text map only), the rails south of y 5700 (scan
  only), the cells' transistors (not under review).

The fixes change no connection, against the reviewed commit:

    tools/t.sh cdp1 sameconn.py 50f66c00              connections identical
    .venv/bin/python tools/sameconn.py 50f66c00       connections identical

Round 3 (at 50f66c00): no findings that change a connection.

**Round 4 (full review of run 4's batch: pieces `pass` and `r19`), 2026-12-28 17:13 +0000**, one fresh Fable 5.2 reviewer on
commit f65ab1a4, 12 images in `cache/scratch/cdp1/review-4/`. The tracer was an agent without the Agent tool: **the
coordinating session started the reviewer, from the tracer's brief unchanged** (`cache/scratch/cdp1/brief-4.md`), and passed
its report back unedited. Told to suspect: whether the tab is diffusion, a poly tab or field; whether the line at x 8868
hides the island's outline; whether the land's east edge crosses the gate or the diffusion stops at the gate's edges; the
13 px band between the land and the leg, and the tab's corner at the `x` poly's tail; the copies at the row ends; in `r19`
the three strips beside a metal, (10480-10503, 5132-5143), cluster 20, and a second tab of the kind in rows B, D and E.

- **Checked, piece `pass`**, at every open copy (`tools/px.py` at 1 px, `tools/wl_edges.py`, views): the tab is diffusion
  (chip 2's metal shot plain, blue 77-88 against 54-61 on the write line; chip 2's stripped shot red over green by 10-20
  against -3 to +2 on field). **The copy at +390,+1194 is its strongest evidence, and not one the tracer had used**: row
  A's bit line x 9290 lies over the tab's east half there, so the clean shot is protected: tan on the tab (194 / 175 /
  137, `tools/px.py col 9287`, y 4431-4440) where the same metal 25 px north has pink field, then a channel-bright gate
  (240 / 179 / 120, y 4446-4461; 204 beyond x 9291, poly over field), then the tan south part. One diffusion with the
  island: unbroken tan on rows 3238-3248 at x 8854-8872 (minimum red 135-167) against 52-78 on the box's rows. The east
  edge crosses the gate: one line at x 8902-8910 in all four shots on the tab's, the gate's and the south part's rows, none
  on the control row. Between the land and the leg, south of the gate, a green or neutral sliver in the clean shot at
  every open copy (weakest at +1170,0 and +1560,+1193: still two lines with a lighter cell between); the tab's
  north-west corner faces its own net. The metal x 9290 over the copy at +390,+1194 has no contact there (width kept, no
  pad). Both `sameconn.py` runs `connections identical`; eleven transistors 61/28; the four `wl_edges.py` readings of the
  other transistors as stated.
- **Checked, piece `r19`**: the scan reproduces (120 groups, 20 clusters; 27 from `opendiff.py`); views of clusters 2, 3
  and 20 and of (10480-10503, 5132-5143): plain ground with no outline of its own. A scan of the reviewer's own (clean
  shot red-brown, chip 2 plain, stripped shot red over green) found only margin strips and line shoulders; it detects 5
  of the 11 tabs, so it is weak. Four transistors sampled for a second tab (`cdp1_xor`'s pull-downs at (8834,3810) and
  (9122,3882), the comparator's at (8848,5434) and (8863,5653)): channel and flanks end where drawn.
- **Remark, geometry only, not changed**: the south part's edge line is centred at y 3295, drawn to y 3299. The tracer
  read it again (`tools/t.sh cdp1 wl_edges.py col 8888 3266 3325`: 3296-3298 in the four shots; row C's copy 4488-4492,
  that is 3294-3298): 1-3 px past the line's centre, inside the 3 px an edge is known to. No file changed after the round.
- **Not checked by the reviewer, so not independently reviewed** (they rest on the tracer's reading alone): the other
  clusters of `r19` (its report says fourteen; by the list above they are 1, 4-14 and 17-19: all nine plain pockets, the
  strip of cluster 17, the "field under a wide metal" ones, and the rims 6 and 10) and the narrow groups one by one; rows B, D and E beyond those
  four transistors and one 1.6x overview of slice 1; load 1's strip; whether the tab at +390,+1194 runs unbroken through
  the 15 px gap between the two metals over it (a dark bar there, as over the gate).

Round 4 (at f65ab1a4): no findings.

**Round 5 (full review of run 5's batch of four re-read pieces, R22: `nor`, `xor`, `de`, `g0`), 2027-01-02 11:24 +0000**, one
fresh Fable 5.2 reviewer, started by the tracing session, on commit 235fc53c; 71 tool calls, 23 images in
`cache/scratch/cdp1/review-5/` (`n_west.png` among them). Told to suspect: in `nor`, that the leg is a gate at all (the small
colour margin; the line across the leg being a poly edge or a gap between two polys; the sliver between the VSS band and the
leg in the two fringed shots), the stub's side (field between leg and stub, whether x 9430-9435 is poly, whether the stub is
diffusion and joined to the line), the moved outlines at all four copies and beside slice 5's metal, the corner, whether
slice 1 differs, the arm's west end; in `xor`, that every "fits" came from one-dimensional cuts, the `ne` column's east edge
read from the clean shot only, the B column in the open, poly legs that might be gates like the NOR's; `de` read from text
cuts only; g1's column drawn to the rail's width.

- **Finding 1, geometry only, confirmed and fixed: the arm's channel begins further west.** The trace had x 9228 (slice 1:
  x 8838). The reviewer: at x 9220-9232 (slice 1: 8826-8842) the line and the VSS band lie against the arm with the same
  single edge lines as over the certain channel (7-8 px in chip 2's metal shot, 6-7 in its stripped shot, all four copies
  and slice 1; a real 7 px field gap gives 14 px: `n2`'s poly against the VSS tab); the clean shot's line at x 9228 is also
  on rows 3532 and 3590, so it is the bit line's margin line; under the rail pink field west of x ~9203; the edge lies in
  the dark band x 9208-9218, W about 253-260 (slice 1 about 136-142). Checked by the tracer with the commands now in "Run
  5", piece `nor`: so. Drawn x 9214 (259/23). In slice 1 the tracer's own cut under the rail's margin has the channel
  further west than the reviewer's estimate (x 8808): drawn x 8810, 152/23; that part was not seen by the reviewer.
- **Finding 2, geometry only, confirmed and fixed**: g2's upper gate extracted 47/18, not 38/22: `D 8367,3622:8415,3646` and
  `D 8412,3598:8465,3646` reached 1 px under the gate (poly from y 3645); the lines across the gate are at x 8366-8368 and
  8403-8404. Both end at y 3643 now; 38/22.
- **Finding 3, geometry only, confirmed and fixed**: slice 1's load extracted 82/36: `D 9116,3503:9140,3640` lay 1 px under
  the bar's east edge. Drawn from x 9119; 68/43.
- **Finding 4, nits**: the comment "dead-end stub" outside the cell (rewritten); in `de` the `c` and `q` gates of net y
  extract 41 and 43 wide where their lines (y 7329-7330 and 7367-7369, five copies) give 37-38: `cdp2`'s master, which
  `cdp2` run 5 read the same way and left; not changed here (Not done).
- **Checked and found as drawn.** The leg is a gate in slices 2-5: band against leg one line (5-6 px in chip 2's metal shot,
  4-5 in the clean shot, as arm against band; slice 1 has 14-21 px there); the line across the leg at y 3610 is single
  (6-8 px) with poly on both sides, in the open part too (x 9431, three copies), like a certain diffusion edge under open
  poly (col 9487, y 3768), where along the lower arm the band is 10-13 px; slice 1 has no line; the sliver at x 9400-9408
  moves between copies (its west line at x 9399, 9395, 9388, 9391 in chip 2's stripped shot) and is absent at b4 in chip
  1's fringed shot: interference; leg against stub one line at x 9437 in both metal shots, four copies; the stub is
  diffusion (chip 2's stripped shot red minus green 12 against 3 on field) and plain into the line from y 3519; overlays
  fit at all four copies, no contact to the metal x 10624-10644; both `sameconn.py 69b38a9d` runs identical, 245/23
  extracted. `xor`: the flanks listed are field; the `ne` column's east edge is at x 9242-9243; the five copies agree.
  `de`: overlays of all five copies at 1.5x and of s4 at 2.3-2.7x fit; the cuts agree. `g0`: g1's channel is x 8413-8462,
  with field slivers between gate and band at x 8400 and x 8474.
- **Not checked by the reviewer**: the arm-leg corner under the rail beyond the clean shot's uniform colour; slice 5's stub
  in the clean shot (it lies in a gap between two metals); `de`'s copies other than s4 above 1.5x; gate lengths. And, made
  after the round: slice 1's channel between x 8810 and x 8824.

After the fixes (`git diff 235fc53c -- trace/cdp1.txt`: the two channels' west ends, slice 1's arm end, the two boxes above
g2's gate, the load's side piece, two comments; no label added): `tools/t.sh cdp1 sameconn.py 235fc53c` ends
`connections identical`, and `.venv/bin/python tools/sameconn.py 235fc53c` ends `connections identical`.

Round 5 (at 235fc53c): no findings that change a connection.

**Round 6 (full review of run 6's batch of three re-read pieces, R74, R66, R71 and R103: `r74`, `ends`, `r103`), 2027-01-02
12:19 +0000**, one fresh agent on Claude Fable 5.2, started by the tracing session; 24 images in
`cache/scratch/cdp1/review-6/`. Told to suspect: the two ends of the staircase under the rails (`db_b3` landing on track
4893, track 4850 empty under the VSS rail, where `db_b7`'s diagonal begins); rows placed by a tool at seven columns a
rail; slice 0's rails, which step themselves; the line y 5177 under the rail x 9162-9212; the rail's new north end; the
feedback diffusion's ends, read on one row and one column; the NOR line's west end; whether the two stubs are the write
line's poly and end where drawn; the row ends read from 2.2x mosaics; the ground contact at the west ends.

- **What it checked**: the rows by a scan of its own, the clean shot every 2 px across all eleven rails and slice 0's
  two (big channel, channel B/C, row A's foot, y 4372, 4459, 4505), and their open stretches in chip 2: none steps. The
  staircase at 4x in the clean shot and chip 2's metal shot: six in, six out, in order; `db_b3` lands on 4893 under the
  VSS rail, track 4850 is empty there and in the gap to the pad (9637,4850). The line y 5177: diffusion under the rail
  x 9162-9212 (20 px wide, plain in the open on both sides). The rail's north end: half-bright metal from y 3400 in
  both chips across x 8428-8464, one metal, no contact. `ra_eq_r9`'s line closed at x 8776 and x 10766; the XOR's A gate
  free at five copies; the feedback diffusion at eleven copies and at row C's slice 2. Both stubs: one poly with the
  leg, closed at x 8386 and x 8778, field west, no contact (4.3x, three shots). Rings at the ground and grounded-poly
  contacts of both west ends. The east ends of rows A and C, rows B and rows D/E at both ends (3-3.5x, two shots).
  `sameconn.py ba2bfa94`: identical.
- **Finding 1, geometry only, confirmed and fixed**: `db_b7`'s diagonal was drawn about 10 px west of the poly
  ((9412,5068) to (9455,5110)), and `db_b6`'s 6-8 px west. The tracer's own cuts say the same (`tools/cdp1_r74.py
  stair`: 5083 at x 9438, 5101 at 9456, 5111 at 9468; 5044 at x 9462, 5060 at 9480, 5068 at 9492), and the tracer had
  read them as agreeing with the drawing. Drawn x 9423-9466 and x 9444-9487. The other four diagonals are within 3-5 px
  by the same cuts and stay.
- **Finding 2, geometry only, confirmed and fixed**: slice 1's NOR gate arm (`P 8804,3545:8998,3568`, run 5's shape)
  runs on west to its end line at x 8788-8792 as poly over field; the line at x 8800-8806, which run 5 took for its
  end, is the active area's edge. `tools/t.sh cdp1 px.py row 3556 8772 8824 2 acid1b,metal,metal1`: pink and grey field
  to x 8788, the end line, salmon poly over field at x 8794-8798 (bright in both metal shots), the edge line, channel
  from x 8808. Drawn from x 8790; the transistor is 152/23 as before. Run 5's text is corrected where it stands.
- **Not checked by the reviewer**: free ends of the three cells beyond the named ones and the tool's list; the interior
  of `cdp2_cmp` at the end copies beyond the four named items; the XOR's A end and the row-end views were below 4x
  (3.3-3.5x); the rows' placement under the rails rests on colour in the clean shot and chip 2, the edge-line placement
  in chip 1's metal shot was not repeated.

After the fixes (`git diff 5887e198 -- trace/cdp1.txt`: the two diagonals, the arm's west end, one comment; no label
added): `tools/t.sh cdp1 sameconn.py 5887e198` ends `connections identical`, and `.venv/bin/python tools/sameconn.py
5887e198` ends `connections identical`.

Round 6 (at 5887e198): no findings that change a connection.

**Round 7 (full review of run 7's batch of four re-read pieces, R11, R101, R81 and R28: `r11`, `r101`, `r81`, `r28`),
2027-01-02 13:07 +0000**, one fresh agent on Claude Fable 5.2, started by the tracing session; 26 images in
`cache/scratch/cdp1/review-7/`. Told to suspect: `cdp2_cmp`'s m3 across y 5588-5607 (no plain bright body in either
metal shot); the new tool's "ok" lines, which were not each looked at; the q pads against m6 at c1-c3, read by colour;
`cdp1_g1tie`, read in chip 2's two shots only; the undecided tint of `pt`'s sliver; whether g2's foot exists and reaches
its box; B's south side, F's copy outside the region and E at the last slice; place 1 of R28, a diffusion that looks
like open poly in the clean shot, and the nine rows read from one sheet at 1.4x.

- **What it checked**: m3 at five copies (2 px text maps, both metal shots at 4x): two bars with a yellow body on
  y 5594-5598 in both chips, both edge lines through at x 8885 and 8909, the clean shot pink x 8884-8912 between green
  flanks: one metal. The q pads against m6 at c1-c5 and the pads at y 3958 (orange open poly between); m6 against
  (10680,3354) (green ground y 3328-3334); m4's end at five copies; the XOR's lower pad at five copies; three bit-line
  contacts; the ends at (9637,4092), (8509,4940), (8727,4937), (8725,3437), (10506,4006); about fifteen of the tool's
  "ok" lines. `cdp1_g1tie` at four copies, 1 px maps in `metal`, `acid`, `metal1`: the sliver between box and plate is
  closed at its east end by a wall as dark as the box's own in both chip-2 shots; no ground at any copy. `pt` at four
  copies: the sliver red over green in `acid1` (G/R 0.69-0.85) where the control gap is green (1.3-1.5). g2's foot: it
  exists (poly from x 8524-8528 on rows 3752-3758, ground at x 8526-8530 on the control row 3734) and meets the box
  with one wall; the metal x 8509 keeps its width. R11's A-F, B's south side, E's last slice and F with the five copies
  among them. R28: place 1 is diffusion (chip 2 179/131/87, stripped red over green by 23), one piece across the
  metal's edge; the other nine rows continuous for 100 px on both sides at 4x in `metal` and `acid1b`.
- **Finding 1, geometry only, outside the four pieces, confirmed in part and fixed**: the VSS band over slices 0 and 1
  (`M 8340,2987:9145,3037`, "runs on to the left") ends at slice 0's rail edge and does not run on west.
  `tools/px.py row 3004 8316 8396 4`: bare ground x 8332-8368 (chip 2 148-160/131-150/84-93), the edge line
  x 8372-8376, metal from x 8380; on row 3030 open poly (`r8_b5_q`'s row, 152-165/100-128/44-61) to x 8369, the line
  x 8372-8375, metal from x 8378 (view `cache/scratch/cdp1/r11/vssband_w.png`, 4x, two shots). No contact lies under
  the 38 px taken off and no other file draws metal there. Drawn from x 8378, the comment corrected. Its second part,
  the band's north edge "about 10 px north of the drawn y 2987", is **not** taken: on six columns x 8450-9100 both
  metal shots have two dark lines there, y 2972-2974 and y 2982-2984, with a band of open poly's tint between them
  (chip 2 96-115/68-85/35-42, R/G 1.4 as the open row west of the band's end, where metal over poly is 1.1-1.2), and
  the upper line is at the y of the poly row's north edge where the row lies open (y 2975 on column 8355). The lower
  line is the metal's: the edge moved 3 px, to y 2984.
- **Noted by the reviewer, not an error**: chip 2's metal shot has a black stem below the pad (10506,4006), x 10498-10516,
  y 4020-4037; chip 1's metal and clean shots show ground there and chip 2's stripped shot no outline: an artefact.
- **Not checked by the reviewer**: the rest of the tool's "ok" lines; `pt` at the other seven copies; m3 between its top
  and middle contact beyond one view of one copy; E's ground contacts in more than chip 2's metal shot, but for the last
  slice; `cdp1_g1tie` in chip 1's fringed shot; no cell overlay was redone, since no geometry had changed.

After the fix (`git diff 46fafbd7 -- trace/cdp1.txt`: the band's west end and north edge, its comment; no label
added): `tools/t.sh cdp1 sameconn.py 46fafbd7` ends `connections identical`, and `.venv/bin/python tools/sameconn.py
46fafbd7` ends `connections identical`.

Round 7 (at 46fafbd7): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- "Not traced" and Not done of the early runs: the slice-0 logic at y 4740-5800 is drawn by `cdp2` (pieces `cin`, `s0l`, `hl`, with slice 0's two rails and
  slice 1's VCC rail from y 4600 to 5180). `db_b7`'s metal below (9290,5070) is drawn by `cdp3`.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- Geometry, not changed (`fld` run 2): in `fld`'s copy `fx` of the cell `cdp1_xor` the metal `M 9335,3652 y3990 w=20` ends 58 px early in the photo (y 5690, drawn y 5748); it touches
  nothing. Whether the comparator's own copies have the full length was not looked at.

## Corrections (coordinator, from the handoff of `bust` run 2, 2026-12-27)

- Geometry, not changed: the line y 4544 (`P 8340,4544 x10850 w=12`) begins at x 8351 in the photo, where `bust`'s L from the row y 4500 ends its foot (x 8351-8374); x 8336-8346 on y 4546 is field
  in the clean shot. The two still overlap, so nothing is joined or parted by it. Whoever next edits the file: start the line at x 8351.
