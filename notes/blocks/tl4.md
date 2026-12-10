# tl4: top-left random logic, the fourth strip (x 4250-4967, y 2500-6350)

Package `tl4` (part 4 of 6 of the top-left logic). Trace: `trace/tl4.txt`. Views:
`cache/scratch/tl4/`. The strip holds most of the vertical control's **right cluster**
(`tla`'s name for it): a bus field of vertical metals (x 4250-4680), a gate column on a rail
RA (x 4728-4775), loads between RA and a second rail RB (x 4905-4950).

## Status

2026-11-29 17:46 +0000, nineteenth run (Tom Seddon's session, Claude Fable 5.2): **the second latch's "lobe" is read at its own
place and drawn firm: it is the upper node's unused output box** (piece `lo`; the heavy box at (4684,3420) under
the metal of `tl4_w3245`, Ambiguity 4, AMB-034's first item). It is the build of the lower node's box 174 px south
under the same metal, where the row of `tl4_w3178` leaves: both stripped shots read the same sample for sample
through the two boxes. Here the row is cut back to a closed stub, as at the pair's box (`B 4675,4662:4702,4695`,
in the open) and as other packages drew the same thing (`cdp2`, `tl3`, `tla`, `eof`, `bd1`: "a poly cap that goes
nowhere"). It is not a contact of the metal (no hole in the clean shot, measured against the metal's two real
contacts and against the lower box) and nothing leaves it; the west column reaches the node beside it, so no
connection rests on it. Drawn as a box with its diffusion and a closed stub (`D`, `P`, `B`) in place of
`?D 4662,3404:4703,3438`. No transistor and no connection changes (`tools/sameconn.py 7ef1f8b7`: connections
identical, the package alone and every trace file); the uncertain items of the whole trace go 1,198 -> 1,197 and
**the strip has none left** (`grep -c '^?' trace/tl4.txt`: 0; the latch cells' own tie items are `tl1`'s). No
equation changes status (none depended on the lobe). What is seen and what is not is under Logic, "The upper
node's unused output box".

2026-11-29 17:01 +0000, eighteenth run (Tom Seddon's session, Claude Fable 5.2): **the pair's two joins that a
pad's outline was said to hide are read at their own places and drawn firm** (pieces `ja`, `jb`). `ja`, the upper
load's plate and the pad below it, is one poly: the line between them is the load strip's south edge under the
poly (one line of 8 px with orange poly on both sides in both metal shots, number for number the strip's north
edge line 30 px up under the same plate), and the build is `bl0`'s, `tc2`'s and `lc2`'s, each drawn as one poly.
`jb`, gate 5's column, is gate 4's pad's own poly going on south: each shot has one line there, and each line lies
where the other shots have poly. No transistor and no connection changes (`tools/sameconn.py a140ffd9`:
connections identical, the package alone and every trace file); two uncertain items are replaced by firm ones
(1,200 -> 1,198 in the whole trace). **The pair's two equations and the NOR's below it are FIRM**: `tl4_w4686` =
NOT(`tl5_w3245` AND `ck_out` OR `tl4_w4850`), `tl4_w4850` = NOT(`rst_a` OR `tl4_w4545` OR `tl4_w4686`) (with
`tl4_w4545` on two gates in series), `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`) (`tools/unsure.py --equations`:
1,046 of 1,464 firm, was 1,043). One uncertain item is left in the strip, the second latch's lobe. What is seen
and what is not is under Logic, "The pair's two joins".

2026-11-29 16:23 +0000, seventeenth run (Tom Seddon's session, Claude Fable 5.2): **the second latch's three load
ties are read at their own places and drawn firm** (pieces `sa`, `sb`, `sc`). They are three builds, each with a
firm copy elsewhere: `sa` (the data inverter's) is the build of the two inverters' ties (run 13) and of `tl1`'s
inverter tie, which is this one 2125 px west and 958 px south with its tail under thin metal W; `sb` (the upper
node's) is `tla`'s tie of `rcs_n4200`'s load mirrored in x, which lies under a thin metal; `sc` (the lower node's)
is the build of `tl1_ub`'s tie (`lb`, run 14), here in the corner of the node's patch with the node's diffusion
against the box on two sides. No transistor and no connection changes (`tools/sameconn.py 7895f382`: connections
identical, the package alone and every trace file); nine uncertain items are replaced by firm ones (1,209 -> 1,200
in the whole trace). **The second latch's three equations are FIRM**: `tl4_w3245` = NOT `tl3_e4243`, `tl4_w3390` =
NOT(`tl3_e4243` AND `clk_lc` OR `rst_a` OR `tl4_w3178`), `tl4_w3178` = NOT(`tl4_w3245` AND `clk_lc` OR
`tl4_w3390`) (`tools/unsure.py --equations`: 1,043 of 1,464 firm, was 1,040). What is seen and what is not is under
Logic, "The second latch's three ties".

2026-11-29 15:29 +0000, sixteenth run (Tom Seddon's session, Claude Fable 5.2): **the load ties of the NOR at
y 4990-5170 and of the strong inverter are read at their own places and drawn firm** (pieces `nb`, `si`). Each has
a copy in another package that lies under a thin metal and is firm there, found with `tools/findcell.py` on the
load's rectangle: `nb` is `tl3`'s tie `tn1` mirrored in x, `si` is `tla`'s tie of `sl_l3`'s load mirrored in
y. At `nb` the node's tail is seen widening east onto the box on the box's rows only (a tongue of 8 px, new: the
earlier drawing had the tail 7 px too wide all the way down), with a pocket of field between the tail and the plate
above it; at `si` the box hangs on the south side of the node's strip, with one band of a single line's width
between the strip and the box's centre. No transistor and no connection changes (`tools/sameconn.py c4484e6e`:
connections identical, the package alone and every trace file); five uncertain items are replaced by firm ones
(1,214 -> 1,209 in the whole trace). **`c4l_l3` = NOT `tl4_w4243` is FIRM** (`tools/unsure.py --equations`: 1,034 of
1,464 firm, was 1,033). `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`) no longer depends on its load's tie, only on
`?P 4620,4908:4642,4924` (gate 1's poly, which is gate 5's of the pair, under a pad's outline). What is seen and
what is not is under Logic, "The NOR's tie and the strong inverter's tie".

2026-11-29 14:46 +0000, fifteenth run (Tom Seddon's session, Claude Fable 5.2): **the three-input NOR's load tie
and the pair's lower load's tie are read at their own places and drawn firm** (pieces `na`, `pa`). They are two
builds, not one as the earlier notes had it. `pa` is the latch's tie `la` (run 14) upside down: the node's top edge
is seen at y 4846-4850 on both flanks of the box and the ring's second line lies 8-10 px inside the node's
diffusion. `na` is the build of Ambiguity 14 (the node's tail from the north, the plate's poly from the east); it is
read from one band of a single line's width between the tail and the box's centre, from the box on the pair's upper
leg as a control, and from the same build under thin metal W in `tla`, where chip 1's clean shot is protected and
reads tan from the tail to the centre. No transistor and no connection changes (`tools/sameconn.py efd3a07e`:
connections identical, the package alone and every trace file); four uncertain items are replaced by firm ones
(1,218 -> 1,214 in the whole trace). **`tl4_w4545` = NOR(`ck_out`, `rst_ck`, `tla_w3417`) is FIRM** (`tools/unsure.py
--equations`: 1,030 of 1,464 firm, was 1,029). `tl4_w4850` = NOT(`rst_a` OR `tl4_w4545` AND `tl4_w4545` OR
`tl4_w4686`) no longer depends on its load's tie, only on the join of gate 5's poly under a pad's outline
(`?P 4620,4908:4642,4924`); `tl4_w4686` still depends on the upper load's `?P 4850,4690:4900,4702`. What is seen
and what is not is under Logic, "The three-input NOR's tie and the pair's lower tie".

2026-11-29 14:10 +0000, fourteenth run (Tom Seddon's session, Claude Fable 5.2): **the two load ties of the latch
at y 3906-4390 are read at this copy's own place and drawn firm** (pieces `la`, `lb`: the copies of `tl1`'s cells
`tl1_ua` and `tl1_ub` at 2125,-434). As `trace/tl1.txt` does at its three places, each tie is drawn a second time,
firm, outside the cells, on the cell's uncertain items (the cells keep theirs for the copies in other packages).
Nothing lies over either box here (`tl1`'s lie under its thin metal W), so each is read in both metal shots and
chip 2's stripped shot. No transistor and no connection changes (`tools/sameconn.py 40998a3e`: connections
identical, the package alone and every trace file). **`tl4_w4113` = NOT(`tl4_w4025` AND `tl4_w4068` OR `tl4_w4243`)
and `tl4_w4243` = NOT(`rst_a` OR `tl4_w3928` AND `tl4_w4068` OR `tl4_w4113`) are FIRM** (`tools/unsure.py
--equations`: 1,029 of 1,464 firm, was 1,027; the uncertain items stay 1,218, the cells' own). What is seen and
what is not is under Logic, "The latch's two load ties". **A lesson for the ties still open**: in the open a
buried-contact box has a ring round its centre on every side the poly does not arrive from (a line as heavy as an
outline, a sliver of 4-6 px, a second line; 10-13 px in all), on the side a diffusion enters through and on the
sides that face field alike (two firm node boxes of this column; review round 15). So neither a light side nor the
ring shows an entry: what shows it is the diffusion's own edge on the flanks of the box, in line with the ring's
inner line or beyond it (Logic, "What shows the entry" at each tie; Ambiguity 15).

2026-11-29 13:32 +0000, thirteenth run (Tom Seddon's session, Claude Fable 5.2): **the load ties of the two
inverters are read at their own places and drawn firm** (pieces `ta`, `tb`: the inverter at y 3781-3911, `rcs_e3` =
NOT `bd1_n2`, and the inverter at y 5175-5312, `tl4_w4025` = NOT `tl4_w5068`, which is the first one moved by
1,1389). Each tie is `tl1`'s inverter tie (its run 9) 2,125 px east: a buried-contact box below the west part of the
load plate's lower band, with the node's tail beside it on the west. Here nothing lies over it (open ground between
RA and RB), so the tail's east side is read in three shots. No transistor and no connection changes
(`tools/sameconn.py 1dfbd2ff`: connections identical, the package alone and every trace file); four uncertain items
are replaced by firm ones (1,222 -> 1,218 in the whole trace) and **`rcs_e3` = NOT `bd1_n2` and `tl4_w4025` = NOT
`tl4_w5068` are FIRM** (`tools/unsure.py --equations`: 1,027 of 1,464 firm, was 1,025). What is seen and what is not
is under Logic, "The two inverters' load ties". The strip's other uncertain ties are not read yet (Not done): the
three-input NOR's is of another build (its tail arrives from the north, its plate's poly from the east) and was
looked at but not decided.

2026-11-20 12:31 -0600, twelfth run (Matt Godbolt's session, Claude Fable 5.2): **the wire `tc2` called sr_g, and with it the wire `tl4` called w4590, is
`ck_out`: the driver the queue asked for is the clock.** Two joins, both wiring:

- **The pad (8317,17863) at the end of run 11's metal is on `ck_out`'s poly.** Its poly goes south 30 px
  into the poly row y 17898-17916 (`px.py col 8320 17872 17912 3 acid,acid1b,metal`: salmon to y 17884, a
  6 px dark bar at y 17888-17893 that keeps poly colours in the clean and the chip-2 stripped shot, the gap
  between the pad's metal and a metal of another net that lies along the row, salmon again from 17896),
  and that row runs east without a break (`px.py row 17905 8296 8400 6`) onto the poly that `eof` draws
  west of its pad (8424,17908) and names `ck_out` (`trace/eof.txt`, piece `in350`, part C: "seen to
  x 8312, where it turns north"). The second pad 60 px east, (8380,17860), is another net: field between
  them (`cache/scratch/tl4/c7.png`, 7x).
- **A branch at the pad (7641,17908)** (found by review round 12): the metal on that pad turns north at
  (7558,17908), east along y 17824 (lengthwise on `bl0_w17687`'s poly row, no contact) and north on the
  track x 7840 onto the pad (7840,17648) that `bc3` draws as `ck_out`, the gate of its inverter
  (`tl5_tracks.py v 7558 17832 17900`, `h 17824 7566 7836`, `v 7840 17668 17812`: bars of 11 px or less).
  So `bc3_w17605` = NOT `ck_out`.

Names are joined by `@alias` (`ck_out` <- the wire `tc2` called sr_g <- the wire `tl4` called w4590, the wire `bc3` called w17646); the placeholders were
renamed by the refresh of 2026-11-20. **Equations that change, all by the name of one input** (was the wire `tl4` called w4590,
the wire `tc2` called sr_g or the wire `bc3` called w17646, now `ck_out`), eleven gates:

```
tl1_w3636  = NOR(ck_out, rst_ck)                         tl3_w4978  = NOR(ck_out, rst_ck)
tl3_w3373  = NOT ck_out                                  tl4_w4545  = NOR(ck_out, rst_ck, tla_w3417)
tl4_w4686  = NOT((ck_out & tl5_w3245) | tl4_w4850)       bc3_w17605 = NOT ck_out
lc1_w7040  = NOT((ck_out & lc1_w7862) | lc1_w7928 | rst_c)
lc1_w7928  = NOT((ck_out & lc1_w7780) | lc1_w7040)
tc2_r5589  = NOT((ck_out & lc1_w7170) | (lc1_w7170 & rst_ck))
tc2_sr_q_n = NOT((ck_out & tc2_sr_s) | tc2_sr_q)
tc2_sr_q   = NOT((hsw_eq_r3 & ck_out) | rst_c | tc2_sr_q_n)
```

No transistor is added or removed and no other net is joined (whole-die extraction: 2458 nets, 4590
transistors, 0 errors, 0 warnings).

2026-11-20 12:24 -0600, eleventh run (Matt Godbolt's session, Claude Fable 5.2): **the net of the wire `tl4` called w4590 is
the wire `tc2` called sr_g.** The queue asked for the driver of the wire `tl4` called w4590 (five gate loads in the top-left logic, no
driver). Its three long pieces have no missed tap; the net's way out is the metal x 6016 that `tl6` ends
at the foot of its strip, (6016,6350). That metal runs on south 550 px over the nine poly rows of the
band y 6350-6900 with no pad, and at (6016,6900) it is the metal that `lc1` draws as `ck_out`
(`tools/tl5_tracks.py v 6016 6340 6910`: no stretch without metal over 16 px in both chips; view
`cache/scratch/tl4/c1.png`). So the two are one net (an `@alias` of `tc2`'s sr_g and `tl4`'s w4590, until the refresh of 2026-11-20 gave both the name `ck_out`), with ten gate loads:
the five here, the two units of `lc1`'s latch, the two gates of `tc2`'s latch and row 2 of `eof`'s gate
at (7576,7718). **Still no driver.** Five equations change the name of one input and nothing else:

```
tl1_w3636 = NOR(rst_ck, ck_out)                    tl3_w4978 = NOR(rst_ck, ck_out)
tl3_w3373 = NOT ck_out                             tl4_w4545 = NOR(rst_ck, ck_out, tla_w3417)
tl4_w4686 = NOT((ck_out & tl5_w3245) | tl4_w4850)
```

**The net's last open end is followed into the bottom-centre logic** (wiring, 3,900 px, no transistor):
`busl`'s track x 7187 runs on from y 15000 to a corner at y 15480, west to x 7103, south to a pad
(7100,16303), under the wide bus metal as a poly column to a pad (7100,16432), south to a corner at
y 17262, west to x 7058, south to a corner at y 17908, east to a pad (7426,17908); a poly row runs east
under the supply rail to a pad (7641,17908); a metal runs east to a corner (8018,17904), north 40 px and
east along y 17864 to a pad (8317,17863), where it ends. Every straight piece passes the two-chip metal
test with bars of 14 px or less (row crossings); the five pads are rings with a bright centre
(`textmap.py`; the pad (8317,17863)'s centre is weak in chip 1); the follower's candidates on x 7103 at
y 15596-15660 have no ring. At y 17262 this track turns west 40 px north of the other net's corner
(7144,17305)-(7103,17304): bare ground between them at x 7103, y 17270-17295 (`px.py col 7103 17240
17320 5`). From the pad (8317,17863) a poly goes on east by a bend to a second pad at about (8378,17863),
which has a track north and a poly row east: **not read**; the driver is to be looked for there, in the
right gate group of the bottom-centre logic (`bc3`).

2026-11-18 15:39 -0600. **Everything in the strip is drawn** (nine units, 47 transistors, and the wiring
around them). Last piece, tenth run: **RA's supply**: the wide foot along y 2938-2997 runs into
RA's top end, and a wide vertical metal on the strip's east edge (x 4949-4995) takes it north
across all the rows to the band north of y 2500, the band that `tl5`'s rail RC ends on. So RA
is on the same supply as RC (both named vss from their boxes). No connection changes
(`tools/sameconn.py`: identical). What is open now lies outside the strip (Not done).

Before that, 2026-11-18 15:24 -0600: **the wiring south of the routing channel.** Traced in the
ninth run: **the strip south of the routing channel** (x 4250-4967, y 5790-6350: no device,
three pads). No gate changed and no equation prints differently. One join: **`rcs_x1` goes on
to `tl5`** (`rcs_x1`, its bus line x 5107): `tl3`'s metal of latch C's clear (`rcs_x1`)
runs east along y 5895 to a pad (4629,5891) whose row is `tl5`'s. A second metal from the west
(y 5939, source in `tl3`'s strip, not followed) ends on a pad (4583,5936) of `tl5`'s row
y 5936 (`tl3_w3982`, bus line x 5063). `tl5`'s thin metal `rst_c` (the clear of its latch
c) comes in along y 5984, turns south at x 4929, has a contact on a pad (4929,6323) whose row
runs west across the whole strip, and goes on south. The legs of the rails RA, RB and RC run
south out of the strip (no contact on them here).

Before that, 2026-11-18 15:01 -0600: **the wiring north of the units.** Traced in the
eighth run: **the tracks' north ends, the knot of pads at y 2740-2910 and the bus lines along
y 2500-2740** (x 4250-4967: no device, 16 pads; still 47 transistors). The tracks of the bus
field are now drawn to their north ends. **No gate changed.** It identifies five more inputs and
outputs, and nine merged equations print another name for one net (listed under "The tracks'
north ends" below):

- **`rcs_e3` = NOT `bd1_n2`**: the inverter at y 3781-3911 (`rcs_e3`) drives the track
  x 4496 north to the sixth bus line (y 2728) and west to `tla`'s pad (4270,2725), the top of
  `tla`'s bus line E. `rcs_e3` was an unidentified input of the step logic; its source is
  the bus line x 5412 of tl5 = `bd1_n2`, the south bus line x 5412.
- **`ck_out` is the gate of `tl3`'s inverter E1** (`ck_out`): `tl3_w3373`, the enable of
  `tl3`'s latch A, = NOT `ck_out`. The track x 4366 ends in the north on two pads whose rows
  both go west: (4366,3030), `tl3`'s row, and (4366,2812), a row on west at y 2801-2820
  (not followed: `tl3`'s strip). What drives the wire `tl4` called w4590 was not known then (runs 11-12: the clock buffer).
- **the wire `tl4` called w4718 is `tl5_w3245`** = NOR(`tl5_w3550`, `tl5_w4160`) (`tl5`'s NOR of its latches a
  and b): the track x 4581 ends on a pad (4648,2898) of `tl5`'s row y 2900. It is the set
  input of the pair here.
- **`tl3_e4243` goes on to `tl5`**: the track x 4321 runs north of the top NOR's pad to a pad
  (4410,2767), a poly link, a pad (4583,2811), a metal along y 2812, a pad (4866,2812) and
  `tl5`'s row y 2810: it is `tl3_e4243`, the enable of `tl5`'s latch c.
- `tl4_w3113` (the top NOR's output) goes to `tl5` the same way (two pads, a metal along
  y 2857, `tl5`'s row y 2855): `rc_l3` = NOT `tl4_w3113`.
- `tl4_w4068` (the upper latch's enable): `tl5`'s pad (4910,2767) has a second metal west
  along y 2771 to a pad (4539,2768), whose poly runs north out of the strip at y 2500.
- Passing: bus line 1 (`sl_eq_r5_n`, new), line 4 (`tl5_w4937` = NOT `tl4_w4068`, west to a pad
  (4279,2640) and a row on west), line 5 (`rc_l3`, west out of the strip as metal).

Before that, 2026-11-18 12:20 -0600: **nine units and the wiring south and west of them.** Traced
in the seventh run: **the bus field's wires west of the gate column and the routing channel south
of it** (x 4250-4967, y 4300-5790: no device, 17 pads, eight poly rows; still 47 transistors).
It joins seven nets of this strip to their names elsewhere. **No gate changed; three merged
equations print a different input name** (`tl3_e4243` for the wire `tl4` called w3070), and `tl3`'s
`tl3_w4978` prints `ck_out` for the wire `tl3` called e5114:

- `tl3_e4243` (the second latch's data, the top NOR's gate 1) **is `tl3`'s `tl3_e4243`** =
  NOR(`rst_ck`, `rcs_mv`): the track x 4318 leaves the strip west at (4250, 4236-4256).
- `bd1_n2` (the input of the inverter `rcs_e3`) **comes from the south bus**: `bd1_n2`.
- `ck_out` (an input of the three-input NOR and of the pair) is `ck_out` (gate 2 of
  `tl3`'s NOR e5, which makes its latch B's enable) and `ck_out`.
- `tl4_w5068` (the NOR's output) goes on east as `tl4_w5068`; `c4l_l3` (the strong
  inverter's row) as `c4l_l3`, and west.
- **`rcs_mv` passes through**: from `tl3`'s pad by a poly L in this strip, `tl3`'s metal
  x 4236 (`rcs_mv`), a pad and two rows to `tl5` (`rcs_mv`).
- Passing wires: `tc1_o3527` (the wire `tl5` called w5544) by a jumper to the row y 5718 west; `rst_ck`
  (`rst_ck`) straight across; `tl3_w4546` and `tl3_e4635` each from a row in the south to
  `tl3`'s gate row in the north; `tl3_w5025`, a row-metal-row loop that enters and leaves west
  (`tl3`'s run 8, merged while this piece was in review, has its north row as the gate of an
  inverter whose output is the south row of `tl3_e4635`: so **`tl3_e4635` = NOT `tl3_w5025`**,
  the join `tl3` left open as `tl3_e4635`, aliased here).
- Seen, not drawn (it is in `tl3`'s strip): the row of `rst_ck` runs on west to `tl3`'s pad
  (4104,5633), which `tl3` has as `rst_ck`. If so, **`rst_ck` is `tl3`'s track A
  and gate 2 of the three-input NOR here.**

Before that, 2026-11-18 07:24 -0600: **nine units.** Traced in the sixth run: the rest of the gate
column, y 3225-3765, which is **a second transparent latch with its data inverter** (11
transistors, 47 in all), laid out by hand and strapped by two short metals: `tl4_w3245`,
`tl4_w3390` and `tl4_w3178` below. Inputs identified, no merged equation changed: `tl4_w3178`
(the top NOR's second input) is this latch's inverse output; its data is `tl3_e4243` (the top
NOR's first input), its clear `rst_a` (the clear of the latch at y 3906-4390 and of `tl5`'s
latches a and b) and its enable `clk_lc` (`tl5`'s latch a's enable: one poly row along
y 2976-2996 from `tl5`'s pad (5494,2985) to the pad (4452,2985) here).
Before that, 2026-11-17 23:31 -0600: **eight units.** Traced in the fifth run: the three units
below the pair, y 4990-5450 (7 transistors, 36 in all): a two-input NOR (`tl4_w5068`), an
inverter (`tl4_w4025`: **the upper latch's data, now identified**) and a strong inverter on the
upper latch's output (`c4l_l3`). No merged equation changed.
Before that: **five units.** The fifth, traced in the fourth run, is a
cross-coupled pair at y 4645-5000 (9 transistors, 29 in all): `tl4_w4686` and `tl4_w4850` below.
Before that: **four units** (the fourth, a three-input NOR at y 4410-4645,
`tl4_w4545` = NOR(`tla_w3417`, `rst_ck`, `ck_out`), traced in the third run: 4 transistors, 20 in all).
Before that: **three units.** The gate column repeats the first cluster's west column
(`tl1`'s units on R1/R2) 2125 px east and 434 px north (the top unit 520 px north). Traced:
the NOR at the top (y 3012-3222), the inverter above the latch (y 3781-3911) and the latch
(y 3906-4390): 16 transistors, each unit with the rows that feed it, read here. Full
extraction: 0 errors, 0 warnings.

```
tl4_w3113 = NOR(tl3_e4243, tl4_w3178)                             firm   (tl3_e4243: the wire `tl4` called w3070 until the seventh run, an alias now)
tl4_w3245 = NOT tl3_e4243                                         marked: the load's tie
tl4_w3390 = NOT( tl3_e4243 AND clk_lc  OR  rst_a  OR  tl4_w3178 )   marked: the load ties (the lower one carries tl4_w3178 to this gate)
tl4_w3178 = NOT( tl4_w3245 AND clk_lc  OR  tl4_w3390 )         marked: the load ties (the upper one carries tl4_w3390 to this gate, the inverter's tl4_w3245)
rcs_e3    = NOT bd1_n2                                         firm (run 13: the load's tie is read at its own place)
tl4_w3928 = NOT tl4_w4025                                         firm
tl4_w4113 = NOT( tl4_w4025 AND tl4_w4068  OR  tl4_w4243 )         marked: the two load ties
tl4_w4243 = NOT( rst_a  OR  tl4_w4068 AND tl4_w3928  OR  tl4_w4113 )   marked: the two load ties
tl4_w4545 = NOR( tla_w3417, rst_ck, ck_out )                    marked: the load's tie   (rst_ck, tl3's alias since its run 9)
tl4_w4686 = NOT( tl5_w3245 AND ck_out  OR  tl4_w4850 )         marked: the lower load's tie carries tl4_w4850 to this gate   (tl5_w3245: the wire `tl4` called w4718 until the eighth run, an alias now)
tl4_w4850 = NOT( rst_a  OR  tl4_w4545  OR  tl4_w4686 )        marked: the load ties; tl4_w4545 on two gates in series (one join `?`)
tl4_w5068 = NOR( tl4_w4545, tl4_w4850 )                           marked: the load's tie
tl4_w4025 = NOT tl4_w5068                                         firm (run 13: the load's tie is read at its own place)
c4l_l3 = NOT tl4_w4243                                         marked: the load's tie
```

So the chain is: the three-input NOR `tl4_w4545` and the set/reset pair's `tl4_w4850` are OR-ed
(`tl4_w5068` and its inverter) into the data `tl4_w4025` of the latch at y 3906-4390; the
latch's output `tl4_w4243` is inverted by a strong inverter onto a poly row at y 5445-5465
(`c4l_l3`), which crosses the whole strip: east it is `c4l_l3` (to `tl5`'s track x 5581 and a row out of its strip at y 4520), west it goes on into `tl3`'s strip.

The pair at y 4645-5000 is a set/reset latch: `tl5_w3245` AND `ck_out` both high pull
`tl4_w4686` low, which lets `tl4_w4850` rise; `rst_a` (the clear of the latch above as well)
or `tl4_w4545` pull `tl4_w4850` low again. `tl4_w4850` leaves south on the
track x 4581; `tl4_w4686` goes no further than the pair (its thin metal ends on the lower gate's pad).

**The second latch (y 3225-3765)**: open while `clk_lc` is high, it takes `tl3_e4243`
(`tl4_w3390` = NOT data, `tl4_w3178` = data, when open and not cleared); `rst_a` high
forces `tl4_w3390` low. Only the side `tl4_w3178` leaves it, on the track x 4410 to the top
NOR, so `tl4_w3113` = NOR(`tl3_e4243`, `tl4_w3178`) is NOR(the latch's data, the latch's
inverse-side output). `tl4_w3390` and `tl4_w3245` go no further than the latch (their metals
end on its own pads). It is the same circuit as the latch below it and as `tl5`'s latch a, which
shares its enable and its clear.

A latch: open while `tl4_w4068` is high, it takes `tl4_w4025`; `rst_a` high forces
`tl4_w4243` low. The same build as the two latches in front of `rcs_e4` and the third latch
of the small cluster (`notes/blocks/tl1.md`). **Unlike in the first cluster, the inverter
above the latch does not feed the latch's data here**: its output `rcs_e3` leaves north on
the metal x 4496, and the latch's data `tl4_w4025` comes from the south on the metal x 4452.
(Fifth run: that metal comes from the inverter at y 5175-5312, so the data is `tl4_w4545` OR `tl4_w4850`; the output `tl4_w4243` goes to the strong inverter at y 5297-5465.) What the enable and the clear are is not known beyond `tl5`'s names for them (`tl4_w4068`, `rst_a`).

## Inventory

| Where | What |
|---|---|
| x 4250-4680, y 2700-5440 | bus field: nine vertical metal tracks, poly rows east into the column, pads. Drawn whole (seventh and eighth runs; the track x 4279 north of y 4073 is `tla`'s, the tracks x 4537 and x 4625 north of the units `tl5`'s) |
| x 4290-4967, y 3012-3222 | **the NOR** (`tl1`'s NOR at 2125,-520, findcell 0.77) |
| x 4300-4967, y 3225-3765 | **the second latch and its data inverter** (hand-traced; no cell matches), with the enable track's north pad (4452,2985) and its row east to the strip's edge |
| x 4400-4967, y 3781-3911 | **the inverter** (`tl1`'s inverter at 2125,-434, findcell 0.74) |
| x 4665-4967, y 3906-4390 | **the latch: this piece** |
| x 4250-4967, y 4410-4645 | **the three-input NOR** (hand-traced; no cell matches) |
| x 4347-4967, y 4645-5000 | **the cross-coupled pair** (hand-traced; no cell matches) |
| x 4560-4967, y 4990-5170 | **the two-input NOR** (hand-traced) |
| x 4437-4967, y 5175-5312 | **the inverter** onto the latch's data (the inverter at y 3781-3911 moved by 1,1389: `tl1`'s inverter at 2126,955, findcell 0.75) |
| x 4520-4967, y 5297-5465 | **the strong inverter** on the latch's output (hand-traced) |
| x 4250-4967, y 5440-5790 | **the routing channel**: eight poly rows (pitch 44) under the tracks' south ends and under RA and RB, eight pads. No diffusion: the green-rimmed strips between the rows in the clean shot are open field. Drawn (the row y 5585 is `bw`'s, the row y 5545 west and its pad `tla`'s) |
| x 4250-4967, y 5790-6350 | **south of the channel** (ninth run): two metals from the west (y 5895 `rcs_x1`, y 5939) ending on pads whose rows go east to `tl5`; `tl5`'s thin metal x 4929 and its pad (4929,6323) on the row y 6323; the legs of RA (x 4667-4715), RB (x 4754-4801, after a turn west along y 5806-5856) and RC (x 4841-4888, from `tl5`'s turned rail y 5891-5942). No diffusion. Drawn (the row y 5847 is `tla`'s, the metal L y 5982 / x 4628 `amrw`'s, the four rows y 6157-6281 and their pads `urch`'s and `amrw`'s) |
| x 4250-4967, y 2500-2910 | **the top of the strip** (eighth run): six metal bus lines along y 2512-2728 that step down one pitch (43 px) at x 4580-4712 and end on pads at x 4822-4912, whose poly rows go on east; the knot of eight pads at y 2767-2898 where the tracks end. Drawn (lines 2 and 3 are `r9m`'s, the pads (4910,2767), (4537,2940) and (4270,2725) `tl5`'s and `tla`'s) |
| x 4732-4995, y 2500-3004 | **the supply of RA** (tenth run): a wide vertical metal x 4949-4995 from the band north of y 2500 to a wide foot along y 2938-2997, which runs into RA's top end. Drawn as far as the strip's edge x 4967 |

## Logic

### The latch at y 3906-4390 (traced 2026-11-17: cells `tl1_ua`, `tl1_ub` at 2125,-434)

`tools/findcell.py` on the clean shot, restricted to 4600,2950:4967,5450: the master rectangles
2540-2842 x 4340-4590 and 2540-2842 x 4590-4800 both recur at 2125,-434 (scores 0.75, 0.80).
The two cells laid over the photos sit on the features: `b1.png`, `b2.png` (clean shot, 4x),
`b3.png` (metal, 2.5x): VSS boxes and contacts on RA, the gate bands, the two plates, the VCC
boxes under RB, the thin metal x 4682-4698 with its pads (4687,3925) and (4680,4333).

What the copy has of its own, read here:
- **Rows from the west** (`b4.png` clean 2.7x, `b5.png` metal and clean 2.2x with the trace).
  Each ends on a pad with a contact (ring in the metal shot, green centre in the clean shot) on
  a vertical metal:
  - `tl4_w4025`, row y 4016-4034, pad (4455,4025), metal x 4452: gate 1 of the three-input gate
    and the inverter's gate (the data).
  - `tl4_w4068`, metal x 4625 with two pads (4625,4068) and (4625,4285) and a row from each
    (y 4058-4076, y 4275-4293): the second series gate of both units (the enable). The metal
    between the pads is in view on `b3.png` and `b5.png`.
  - `rst_a`, row y 4190-4208, pad (4533,4198), metal x 4537: the single pull-down west of
    the rail in the lower unit (the clear).
  - `tl4_w4243`, row y 4234-4252 from the lower unit's node box west to a pad (4490,4243),
    metal x 4494: the latch's output.
  - The box poly of the upper unit's node (y 4103-4123) is a stub with a closed end at x 4657,
    as in the master.
  The rows pass under the metals x 4537 and x 4575-4590 at constant width, without pads.
- **Thin metal x 4860-4875** between pads with contacts (4866,4064) and (4866,4268)
  (`textmap.py 4846 4040 4890 4084 4` and `4846 4250 4890 4290 4`: bright centre B-D inside a
  dark ring in both metal shots, a green hole in the clean shot; `follow.py 4867 4150 N/S` ends
  at y 4040 and y 4272): `tl4_w4113`, the upper unit's plate to the third pull-down's gate.
- **VSS box below the stack** (4725-4782, 4344-4390) with a contact (4745,4368) on RA
  (`textmap.py 4712 4338 4796 4410 4`: bright centre in a dark ring, both metal shots).
- **The VCC box's contact**: one elongated ring on RB, x 4915-4945, y 3995-4200 (`b3.png`; review round 1).
- There is no thin metal at the place of the first cluster's thin metal W (x 4814-4828): bare
  ground between RA and the thin metal x 4867 (`b3.png`).

The rails are drawn only where looked at (y 3880-4392) and are **named from structure**: RA
carries the pull-downs' boxes (`vss`), RB the loads' boxes (`vcc`). Neither is followed to a
supply yet.

### The NOR at y 3012-3222 and the inverter at y 3781-3911 (traced 2026-11-17, second run)

Both are `tl1`'s geometry (its NOR at 2540-2842 x 3558-3742, its inverter at 2535-2835 x
4215-4345; plain items there, not cells), moved by 2125,-520 and 2125,-434 and laid over the
clean shot at 3.8x (`n1.png`, `i1.png`): columns, node boxes, gate bands, strips, plates, tie
boxes and VCC boxes sit on the features. Read here:
- **NOR.** The VSS box above the column (4722-4777, 3012-3062) with a contact (4742,3036) and
  the one below with (4747,3202) (`textmap.py 4730 3014 4770 3046 4`). Rows (`n2.png`,
  `n3.png`: clean and metal, 2.7x): gate 1 `tl3_e4243`, y 3062-3082, from a pad (4320,3070) on
  the metal x 4318; gate 2 `tl4_w3178`, y 3148-3168, from a pad (4413,3178) at the north end
  of the metal x 4410; output `tl4_w3113`, the node's box poly west along y 3105-3125 to a pad
  (4410,3113) at the south end of a metal x 4408. Between the two pads on x 4410 there is no
  metal (y 3130-3160 bare in both views; `follow.py 4414 3140 S`: no metal).
- **Inverter.** Output `rcs_e3`: the node box's poly west along y 3797-3815 to a pad
  (4495,3808) at the south end of the metal x 4496. Gate `bd1_n2`: row y 3841-3859 across
  RA from a pad (4455,3850), whose metal runs west along y 3852 and turns south at x 4402-4422
  (`i2.png`, `i3.png`). One VCC contact, a ring with a bright centre at (4926,3838)
  (`textmap.py 4908 3800 4952 3912 4`); `tl1`'s second contact has no counterpart here. The
  load's tie is `tl1`'s `?` item.
- The rows pass under the metals x 4537, 4580 and 4625 at constant width without pads.

### The three-input NOR at y 4410-4645 (traced 2026-11-17, third run)

Not a copy of anything in the first cluster (`findcell`: `tla`'s unit at 2124,-651 scores 0.61;
the first cluster has `tla`'s wide NOR at the matching place, `c1.png`). Read by hand on
`u2.png` (clean), `u3.png` (chip-2 stripped), `u4.png` (chip-2 metal), `u5.png` (chip-1
stripped), all 3.9x of 4648-4968 x 4395-4645; the tie on `tie1.png`, `tie2.png` (9x, four
shots); the rows on `r1.png` (2.7x of 4250-4700 x 4400-4650, stripped and metal); overlays
`oa1.png`, `oa2.png` (3.3x).

- **The stack is a column of diffusion in the open west of RA** (x 4677-4716, y 4420-4628),
  crossed by three poly rows from the bus field (orange in the stripped shot, each ending at
  x 4722): y 4452-4470, y 4492-4512, y 4578-4598.
- **The output node is a ring of diffusion**: the column's top (above gate 1), a strip east
  under RA (y 4420-4440), a leg south in the open (x 4808-4830), and a band back west under RA
  (y 4537-4558) onto the column between gates 2 and 3. In the metal shot the ring is the space
  between two nested outlines (outer 4675-4832 x 4418-4540, inner 4715-4805 x 4440-4535).
- **VSS**: inside the ring, under RA, a box (4735-4790, 4470-4518) with a contact (4757,4495)
  (ring with a bright centre in the metal shot, specks in the clean shot), joined to the
  column between gates 1 and 2 by a neck (y 4474-4488: two edge lines running from the column
  into the box's west side in the clean shot). Below gate 3 the column's foot (y 4603-4628)
  runs east onto a second VSS box under RA (4728-4777, 4605-4645, contact (4745,4627)).
  So each of the three gates lies between the node and VSS: a NOR.
- **The node's wire**: a buried contact on the column's middle (heavy box 4675-4702 x
  4530-4562, concentric rings in the clean shot), poly west along y 4537-4558 to a pad with a
  contact (4620,4545), and the metal x 4626 south from the pad (`follow.py 4625 4620 S`: ends
  (4623,4900); `N`: ends (4623,4544)). Its south end is not read yet.
- **Load**: plate x 4845-4900, y 4520-4610 over a strip y 4543-4566 from the leg's foot to a
  VCC box under RB (4908-4962, 4480-4608; one long ring x 4915-4940, y 4495-4590). The plate's
  tail runs west along y 4590-4612 onto a heavy box (4812-4838, 4588-4615) at the end of a tail
  of the node (x 4814-4836): the tie, drawn `?` as in the other loads until run 15, which read it at
  its own place and drew it firm ("The three-input NOR's tie and the pair's lower tie", piece `na`).
- **Inputs**:
  - gate 1 is `tla_w3417`: `tla`'s row y 4452-4470 from its pad (4410,4460), which `tla` drew
    to x 4520, runs on east without a break to the column (`r1.png`). **Input identified**: the
    selector's output (`notes/blocks/tla.md`) now has a destination; `tla`'s equation is unchanged.
  - gate 2, `rst_ck`: a row y 4492-4512 from the west, across the whole bus field under every
    track without a pad, and out of the strip at x 4250 (`r1.png`).
  - gate 3, `ck_out`: a row y 4578-4598 from a pad with a contact (4364,4590) on the track
    x 4362. `follow.py 4362 4500 N/S`: one metal from y 2810 to y 5682, with contact candidates
    (4364,3014), (4362,4607), (4367,4779), (4366,5125). Only a stub of it is drawn.
- **RA is wider from y 4392 south**: x 4732-4786 (`px.py row 4405 4715 4800 3 metal,metal1`),
  against x 4734-4776 at y 4300.

### The cross-coupled pair at y 4645-5000 (traced 2026-11-17, fourth run)

Not a copy (`findcell` under 0.6). Read by hand on `b_metal.png`, `b_acid.png`, `b_acid1b.png`
(3.3x of 4590-4970 x 4630-4920), `c_*.png`, `d_*.png`, `e_*.png` (5.6x), `f_*.png` (5x of
4775-4970 x 4730-4930), `g1.png`, `g2.png` (8x of 4778-4862 x 4692-4812, four shots), `h_*.png`
(4x of 4640-4970 x 4850-5020), `j1.png`, `j2.png` (6x of 4596-4706 x 4866-4996, four shots),
`t2a.png`, `t2b.png` (9x, the lower tie), `w_acid.png`, `w_metal.png` (2.8x, the rows in the bus
field), `k1.png`; overlays `ob1.png`, `ob2.png` (3.6x), `ob3.png` (2.8x).

- **The stack is one wide diffusion, x 4677-4764**, in the open west of RA and on under RA
  without an edge between: `px.py row 4740 4636 4736 4 acid1b,acid` has no dark value between the
  column (about 90 82 52) and the tan under RA (from x 4728), against the unit above, where
  `row 4525` has the edge (38 26 22) at x 4712-4716 and pink under RA. The same at y 4785,
  y 4910 and y 4955. So each row is one gate about 85 px wide. Down the stack
  (`px.py col 4745 4640 4925 5 acid1b`: tan = diffusion, salmon = gate): node `tl4_w4686`
  (y 4668-4706), gate 1 (y 4708-4728), middle, gate 2 (y 4752-4772), VSS (y 4776-4795, with a box
  under RA, 4735-4792 x 4790-4826, contact (4758,4806)).
- **Gate 3 (y 4797-4815) is on the column only**: its row ends at RA's edge (x 4730), west of
  the VSS box. South of it the column is the node `tl4_w4850`: a buried contact (ringed box
  4675-4712 x 4828-4872) onto a poly west along y 4840-4860 to a pad with a contact (4580,4850)
  on the track x 4581, and east, under RA, a segment y 4848-4875 (a field band y 4830-4845 under
  RA separates it from the VSS box above).
- **Gates 4 and 5** (y 4880-4900 and y 4925-4946 as first drawn; y 4880-4907 and y 4923-4951 west of RA and
  5-8 px further north under it since review round 19) cross the stack below that, in series, down to
  a second VSS (the column's foot y 4945-4965 and a box under RA with a contact (4747,4975)).
- **East of RA each node has a leg with one more pull-down, gated by the other node:**
  - `tl4_w4686` runs east under RA (y 4670-4705) into the open (x 4795-4848) and south as a leg
    x 4812-4848. On the leg a buried contact (ringed box 4815-4850 x 4705-4742) onto a poly pad
    with a contact (4868,4716): the thin metal x 4868, which runs south to a pad with a contact
    (4868,4930) (`follow.py 4868 4780 N/S`: ends y 4714 and y 4934). Below the box a poly crosses
    the leg (y 4752-4776), and the leg's foot is a band (y 4788-4801) west onto the VSS box.
    That poly is the lower load plate's: a stub from the plate north under the thin metal
    (rounded top at y 4750) with an arm west.
  - `tl4_w4850`'s segment under RA runs east into an open box (4795-4848, 4860-4908) and south
    as a leg x 4812-4850 to a VSS band (y 4950-4965) that runs west under RA onto the lower VSS
    box. The poly of the thin metal's south pad crosses the leg (y 4918-4946).
- **Loads**: upper: a strip y 4668-4690 from the node's open part under a plate (4848-4900,
  4648-4692) to a VCC box under RB (4905-4958, 4665-4730, one ring). Whether the plate and the
  pad below it are one poly cannot be seen (the pad's outline lies between): drawn `?P`; that
  join is the upper load's tie. **Run 18 read it: one poly, firm** (piece `ja`, below, "The pair's two joins":
  the line between is the strip's south edge under the poly, not the pad's outline). Lower: a strip y 4850-4875 from the open box under a plate
  (4850-4900, 4820-4878) to a VCC box (4908-4960, 4805-4878, specks (4935,4828), (4920,4843)).
  The plate's tail west ends on a heavy box (4803-4832, 4820-4848) on a tail of the node, as in
  the unit above: drawn `?` (AMB-026) until run 15, which read it at its own place and drew it firm
  (piece `pa`: the box sits on the top edge of the node's open box, which is at y 4846-4850, not on a
  tail; not the build of the unit above). **The gate across the upper node's leg reaches
  `tl4_w4850` only through that tie.**
- **Inputs** (`w_metal.png`, `w_acid.png`):
  - gate 1, `tl5_w3245`: a pad with a contact (4580,4718) at the south end of the north part of
    the track x 4581 (`follow.py 4581 4650 N`: north to a corner (4586,2896), east to (4652,2902)).
  - gate 2 is `ck_out`: a pad with a contact (4364,4762) on the track x 4362, the same metal
    as the three-input NOR's third input (`follow.py`, one metal y 2810-5682; now drawn y 4565-4785).
  - gate 3 is `rst_a`, the upper latch's clear: a pad with a contact (4537,4808) at the south
    end of the metal x 4537 (`follow.py 4537 4700 N/S`: one metal from y 2938 to y 4814, candidate
    (4536,4195), which is the upper latch's pad). **Input identified**; the metal is now drawn
    from y 3895 to y 4816. The upper latch's equation is unchanged.
  - gate 4 is `tl4_w4545`, the three-input NOR's output: the pad (4623,4893) where its metal
    x 4626 ends.
  - gate 5 is `tl4_w4545` as well: its row comes from a vertical poly x 4620-4642 that starts
    under that pad and runs south to about y 5030, where it turns east as a row y 5005-5030
    (`k1.png`, `s1.png`, `s2.png`: that row is a gate of the unit below, under RA at x 4725-4780;
    not drawn south of y 4992). First drawn as a net of its own (`tl4_w4935`), because one
    signal on two gates in series does nothing; review round 4 showed the junction has no gap
    in any shot and looks like the known joins, and the poly has no other driver in view. The
    join was drawn `?P` (the pad's outline hides it) until run 18, which read it at its own place and
    drew it firm (piece `jb`, below, "The pair's two joins"). Why the pull-down has two gates on one
    net is not understood.

### The NOR and the two inverters at y 4990-5465 (traced 2026-11-17, fifth run)

Views: `n_metal.png`, `n_acid1b.png`, `n_acid.png` (2.8x of 4590-4970 x 4960-5420), `p_*.png`
(6x of 4775-4975 x 5020-5170, the NOR's load), `q_*.png` (5x of 4540-4790 x 4985-5165), `r_*.png`
and `s_*.png` (4.8x of 4560-4820 and 4770-4980 x 5165-5425, three shots each), `v_*.png` (7x of
4785-4965 x 5285-5410, the lower load, `acid1b`, `acid`, `metal1`), `u_metal.png` (3x of
4240-4660 x 5150-5430, the rows' pads), `y1.png`, `y2.png` (2.6x, the tracks x 4452 and x 4496
from y 4380 to y 5350), `x_metal.png` (3x of 4560-4980 x 5350-5680); overlays `oc_*.png`,
`od_*.png`.

Down RA (`px.py col 4755 4990 5420 5 acid1b`: tan = diffusion, salmon = gate): the pair's lower
VSS box (to y 5010), gate (y 5015-5033), tan (y 5040-5095), gate (y 5103-5120), VSS box
(y 5125-5168, greenish contact at y 5140-5155), field (y 5180-5195), edge (y 5200-5205), tan
(y 5210-5225), gate (y 5232-5250), VSS box (y 5255-5310, contact y 5270-5290), gate
(y 5318-5337), tan (y 5345-5360), edge (y 5365), field (to y 5420).

**The NOR, y 4990-5170.** `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`).
- The stack is one diffusion, x 4703-4780: under RA and in the open west of it (the column
  x 4703-4725; `px.py col 4712 4980 5180 5 acid1b,acid`: in the chip-2 stripped shot diffusion
  y 4995-5005, poly y 5015-5030, diffusion y 5045-5090, poly y 5105-5115, diffusion y 5130-5140,
  field from y 5155). No field between the column and the part under RA is visible, only the
  single dark line at RA's edge that every shot has (`px.py row 5065 4650 4870 5 acid1b,acid`):
  taken as one diffusion, as in the pair. Its top is the pair's lower VSS box (contact
  (4747,4975)), its bottom a VSS box under RA with a contact (4750,5145).
- Gate 1 (y 5011-5033) is `tl4_w4545`: the vertical poly x 4619-4643 that starts under the pad
  (4623,4893) turns east at its south end (`q_metal.png`: an L, no break).
- Gate 2 (y 5100-5122) is `tl4_w4850`: its row starts at a pad with a contact (4583,5108), on
  which the south part of the track x 4581 ends (`q_metal.png`, ring in the metal, green hole
  in the clean shot; no metal south of the pad). **Input identified.**
- The node (y 5038-5098) has an arm west (y 5055-5083) with a buried contact (heavy box
  4675-4703 x 5053-5085, dark in the clean shot) onto a poly that runs west to a pad with a
  contact (4625,5068): the north end of the south part of the track x 4625
  (`follow.py 4625 5150 N/S`: (4626,5064) to (4624,5506), contact candidate (4625,5257)).
- Load: the node runs east from under RA as a strip y 5050-5086 (lines at y 5048 and y 5088 in
  `p_acid.png`) under a plate (4832-4873, 5032-5132) to a VCC box under RB (4905-4958,
  5040-5092, ring (4925,5068)). West of the plate a tail of the node runs south (x 4799-4820,
  to y 5140) and east under the plate's lower left corner, where a heavy box (4829-4858,
  5106-5134, ringed in the clean shot) sits: the tie, drawn `?` (AMB-026). **Read at its own place in run 16 and
  drawn firm** (below, "The NOR's tie and the strong inverter's tie"): the tail is x 4798-4813 and turns east only on
  the box's rows.
- Both rows end just east of RA (x 4791): row 2's end is 8 px from the tail (`p_acid.png`,
  `p_acid1b.png`: a rounded end, then the tail's own outline).

**The inverter, y 5175-5312.** `tl4_w4025` = NOT `tl4_w5068`. The same body as the inverter at
y 3781-3911, 1389 px lower (findcell: `tl1`'s inverter at 2126,955, clean shot, score 0.75), and
drawn as that body moved, with the VSS box, its contact and the VCC box set to what is measured
here. The rows are read here (`u_metal.png`, `r_*.png`):
- the gate row (y 5231-5251) starts at a pad with a contact (4625,5240) on the track x 4625,
  the metal that starts on the NOR's output pad: `tl4_w5068`;
- the output row (y 5186-5206) runs from the node's buried contact (box 4670-4698 x 5190-5215)
  west to a pad with a contact (4455,5197), where the track x 4452 ends. That track is one
  straight metal from the latch's data pad (4455,4025) (`follow.py 4453 5150 N`: 1150 px to
  (4451,4024), no candidate; `y1.png`, `y2.png`: no pad between, five rows pass under it).
  **So the latch's data `tl4_w4025` is NOT `tl4_w5068` = `tl4_w4545` OR `tl4_w4850`. Input
  identified; the latch's equations are unchanged.**

**The strong inverter, y 5297-5465.** `c4l_l3` = NOT `tl4_w4243`.
- One gate row (y 5316-5338) over a diffusion 133 px wide (x 4675-4808): a column in the open
  west of RA (in the chip-2 stripped shot red minus green is 18-25 on it at y 5305, against 0-6
  on the field east of x 4820: `px.py row 5305 4650 4960 5 acid1b,acid`), the part under RA, and
  a leg east of RA (outline 4786-4810 x 5297-5348 in `v_acid.png`, `s_metal.png`; the row ends
  20 px beyond it at x 4830). Above the row a strip y 5297-5315 on the inverter's VSS box (which
  reaches y 5312 under RA); below it the node (y 5340-5368). The strip's part east of RA is too
  small to tell from its colour and is taken from its outline; if it is not there the gate is
  only narrower.
- The row starts at a pad with a contact (4537,5325). The track x 4496 turns east onto that pad
  at y 5315-5340 (`u_metal.png`, `y2.png`); it is one straight metal from the latch's output pad
  (4490,4243) (`follow.py 4497 5250 N`: 1058 px to (4493,4216), no candidate; the follower's end
  (4507,5336) going south is the corner). **Input identified: `tl4_w4243`.**
- The node leaves west through a buried contact (heavy box 4664-4702 x 5356-5392) onto a poly
  x 4667-4691 that runs south into a row y 5445-5465 (`x_metal.png`: a T without an outline
  between). The row crosses the whole view, x 4560-4980, under RA and RB; only a stub is drawn.
- Load: east of RA the node is a strip y 5348-5375 to x 4853, where it turns north (x 4853-4873,
  to y 5303: the outline runs down x 4853 and turns WEST along y 5348, so the diffusion is on its
  south and east side) and runs under a vertical plate (x 4873-4908, y 5292-5385; its east 10 px
  salmon under RB's margin) to a VCC box under RB (4905-4958, 5303-5377, ring (4925, 5320-5360)).
  The channel is about 72 wide and 30 long: a strong load, against 25-37 wide and 40-50 long in
  the other units. The strip between x 4853 and the plate is 17 px between two outlines and
  cannot be classed by colour (`px.py row 5320 4830 4912 2 acid1b,acid`).
- The plate's foot (y 5380-5402) runs west to a heavy box (4808-4842, 5357-5394) on the node's
  strip: the tie, drawn `?` (AMB-026). **Read at its own place in run 16 and drawn firm** (below, "The NOR's tie and
  the strong inverter's tie").

### The second latch at y 3225-3765 (traced 2026-11-18, sixth run)

Views `h1`-`h7_*.png` (5.8-6x, the three shots, tiles of about 210 x 200 px), `h3_a/b.png`,
`h4_a/b.png` (4-5.4x, five shots), `k1`/`k2_*.png` (bus field, 2.75x), `m1`-`m4.png` (the
enable row's north pad and its way east); overlays `oe1`-`oe5.png`. No cell matches
(`tl1`'s column has a copy of its pair at the corresponding place). Not a row of units: one
circuit, whose two halves are joined by two short metals.

```
tl4_w3245 = NOT tl3_e4243
tl4_w3390 = NOT( tl3_e4243 AND clk_lc  OR  rst_a  OR  tl4_w3178 )
tl4_w3178 = NOT( tl4_w3245 AND clk_lc  OR  tl4_w3390 )
```

**What lies under the two metals** (`tools/railprof.py 4732 4772 3220 3790`, and
`4683 4703 3220 3790` for the metal x 4680-4704; `tools/px.py col 4738` and `col 4764 3262 3460 4
acid1b`: gate salmon 245-254/163-188, diffusion tan 200/180/137):

| y under RA | what |
|---|---|
| 3229-3249 | poly over field: the inverter's plate poly on its way west to the pad (4690,3247) |
| 3272-3326 | VSS box 1, contact ring (4745,3285) |
| 3327-3356 | gate: the data row |
| 3357-3378 | d1 |
| 3379-3393 | gate: the enable row |
| 3403-3453 | the node `tl4_w3390` |
| 3454-3467 | gate: east piece of the row y 3452-3472 (`tl4_w3178`) |
| 3496-3545 | VSS box 2, contact (4745,3512) |
| 3557-3626 | the lower node `tl4_w3178` (a bar and a strip; field in the middle, see below) |
| 3627-3651 | gate: the enable row again |
| 3652-3681 | d3 |
| 3682-3706 | gate: the row of `tl4_w3245` |
| 3707-3755 | VSS box 3, contact (4750,3725) |

The diffusion of the upper stack is wider than RA: x 4700-4776 from y 3300 (the gap between the
two metals, x 4705-4722, is green field at y 3255-3300 and at y 3510-3560 and has no green
at y 3300-3440 and y 3490-3508; row 2 is a gate at x 4712, 234/165/123).

**The data inverter** is east of RA, y 3229-3360. A diffusion band y 3283-3320 (y 3283-3314 under the plate) runs from VSS box
1 east under a vertical poly (x 4788-4812, y 3265-3357, joined at its south end to the data row's
east end: salmon to x 4786 under RA's margin, then open poly, `px.py row 3340 4756 4880 3`), to
a patch at x 4813-4845 (the node), under the plate (x 4847-4898) and into the VCC box under RB
(rings (4930,3257), (4926,3305)). The band's two edges show as dark lines across the vertical
poly (y 3283, y 3320) and across the plate (y 3283, y 3313) in all three shots: that is how the
band was found. The plate's poly goes on north and west, as a bar y 3229-3249 over field under
RA, to a pad with a contact (4690,3247) (green hole in the clean shot, bright centre in a ring
in both metal shots): the top of the metal x 4680-4707, which runs south to a second such pad
(4690,3703) (`tools/follow.py 4692 3330 S`: end (4688,3708)), whose poly row y 3681-3700 is the
last gate of the lower stack. So the inverter's output reaches that gate through its load's
plate and the plate's tie (drawn `?`: the plate's lower band hooks down onto a heavy dark box
(4838-4872, 3330-3360)).

**The upper node `tl4_w3390`** has four pull-downs: the data and enable rows in series (stack),
and two side by side under the row y 3452-3472, which is **two polys**: all three stripped
shots show field in a box (4722-4752, 3442-3488) between them (pink 199/124/125 in the clean
shot, green in both chip-2 and chip-1 stripped shots; `px.py row 3462 4660 4800 4`), and RA has
a notch or an elongated ring there in both metal shots. The west piece (it ends at x 4724; field to x 4743) comes from the pad
(4540,3462) on the track x 4537 (`rst_a`) and gates a column under the metal x 4680-4707
(bright gate salmon 249/181/124 at (4690,3462)); the east piece (x 4747-4800) comes from a
vertical poly east of RA (x 4793-4825, y 3449-3515) that is the foot of the lower load's plate
(`tl4_w3178`). Both columns end on VSS box 2. Load: a band y 3423-3443 from the node east
under the plate (x 4848-4900, y 3378-3463; its edges are the lines y 3420 and y 3450 across the
plate) to the VCC box under RB (elongated ring (4915-4945, 3415-3470)). The plate has a contact
(4863,3390) (green hole; bright blob in a ring) to the metal x 4851-4881, which ends in the
south on a pad (4863,3612) whose poly row y 3587-3610 runs west across the lower node's east
column: the cross-coupling gate.

**The lower node `tl4_w3178`**: east of RA a column x 4800-4843 from y 3520: a patch with the
load's band y 3523-3551 east under the plate (x 4847-4900, y 3497-3568; lines y 3522 and y 3552)
to the VCC box under RB (elongated ring (4918-4945, 3515-3640)); south of the patch the gate of
`tl4_w3390` (two orange blobs in the clean shot, x 4803-4840), then a J-shaped diffusion
(x 4820-4842 down to y 3730, west along y 3707-3730) onto VSS box 3. Under RA the node is a bar
west from the patch (y 3557-3582), a strip south (x 4740-4762) and a widening west above the
enable row to a column under the metal x 4680-4707 (x 4687-4714; `px.py row 3615` and `3655 4670
4730 3`); field inside (pink, x 4765-4790, y 3590-3660; `px.py col 4780 3640 3770 4`). The enable
row (y 3625-3645, from the pad (4455,3635), ends rounded at x 4772) crosses strip and column;
below it d3, the row of `tl4_w3245`, VSS box 3. The output leaves the column's top by a heavy
box (4673-4709, 3578-3607) (the metal above it is dark for 35 px with no bright centre: a
buried contact under the metal, guide trap 22) and a row y 3582-3602 west to the pad
(4413,3592), where the track x 4410 from the top NOR's pad (4413,3178) ends
(`follow.py 4410 3240 S`: end (4408,3598)).

**The rows** (`k1`/`k2_*.png`; salmon bands with `px.py col` at x 4500, 4590, 4690, 4740, 4766 and
`px.py row` at y 3372, 3416, 3462, 3592, 3635): the data row comes from a pad (4320,3372) on the
track x 4318 (`tl3_e4243`; `follow.py 4318 3240 S`: one metal), along y 3362-3382, up a riser
x 4558-4578 and east along y 3322-3342. The enable track x 4452 is a north piece of that track
(`follow.py 4452 3500 N` and `S`: (4451,2984)-(4452,3640); the south piece from y 4014 is
`tl4_w4025`) with three pads: (4452,2985), whose row y 2976-2996 runs east under the corner of
`tl4_w4068`'s metal and under a wide metal (y 2955-2997, east of x 4730) to the strip's edge and
on as `tl5`'s row to the pad (5494,2985) (`px.py row 2986 4700 4980 6 acid1b`: salmon throughout,
`m4.png`); (4455,3415), row y 3406-3427, riser x 4602-4622, row y 3366-3386; and (4455,3635).

Sizes: pull-downs 31-86 wide, loads 25-31 / 52; `tools/t.sh tl4 netlist.py`, t104-t115.

### The bus field's wires and the routing channel, x 4250-4967, y 4300-5790 (traced 2026-11-18, seventh run)

No device. Vertical metal tracks over horizontal poly rows; a track ends on a pad (a poly
square about 38 x 34 with a metal contact) and the pad's row carries the signal on. Views:
`n1_*.png` (1.9x, the channel), `n2_{w1,e1,w2,e2}.png` (3.8x, metal and clean shot),
`n3_pads1.png`, `n3_pads2.png`, `n5_pads3.png`, `n5_pads4.png` (5x mosaics of the 16 pads in
three shots, `tools/tl5_pads.py`), `n4_*.png`, `n6_*.png` (the bus field), `n7_b.png`,
`n7_c.png`, `n8_top.png`, `n9_join.png` (5-8x); overlays `of1.png`-`of6.png`, `of7_r5.png`.

How it was read:
- **Rows.** `tools/px.py col 4560 5436 5720 3 acid,acid1b,metal`: poly (chip-2 stripped shot
  about 150/125/60) at y 5449-5464, 5538-5550, 5583-5592, 5625-5637, 5670-5679, 5712-5720 and
  khaki field (155/150/95) between. The green-rimmed hollow strips that the clean shot shows
  between the rows are that field, bounded by the rows' rims and the metals' protected margins:
  not layout. Edges with `tools/tl4_edges.py col X 5430 5790` at x 4300, 4460, 4560, 4700, 4850
  (outline centres 5446/5468, 5489/5512, 5532/5555, 5576/5599, 5619/5643, 5663/5686,
  5707/5730, 5750/5774). They agree with `tl5`'s rows at x 4967.
- **Where each row runs.** `tools/t.sh tl4 tl5_tracks.py rows row 4150 4980 4 5435 5457 5478
  5500 ... 5783`: the clean shot along every row and between rows, 4 px a character (poly under
  metal, poly in the open, field under metal, other). Every row is unbroken where it is drawn
  and absent where it is not: the row y 5500 is two pieces (west of the pad (4321,5504), east of
  the pad (4625,5504), field between: the khaki box x 4345-4600); y 5545 two (`tla`'s west of
  the pad (4408,5545), this one east of the pad (4497,5547)); y 5675 starts at the pad
  (4411,5676); y 5718 is two (below); y 5761 two (pad (4410,5764) to the corner x 4555; pad
  (4626,5762) east). The rows y 5457, 5585 (`bw`'s) and 5631 cross the whole strip.
- **Metals and contacts.** `tools/follow.py` for each piece's ends and `tools/tl5_tracks.py
  v X Y0 Y1` (metal test in both metal shots; clean-shot red minus green under 24 on the line,
  the hole of a contact): on x 4321 (y 4350-5520) contacts at y 4374 and 5504 only; x 4625
  (y 5250-5520) 5504; x 4497 (y 5520-5740) 5547 and 5720; x 4366 (y 4780-5700) 5114; x 4583
  (y 5240-5780) none; x 4538 (y 4870-5250) 4896; x 4279 (y 2500-5440) 4332, 4570, 4636, 5200,
  5265, 5417 (the hits at 4604 and 5228 are open ground between pieces); x 4319 (y 3380-4262)
  and x 4411 (y 3890-4345) none but the end pads. Horizontal: (4410,5764), (4626,5762),
  (4411,5676). Every pad was then looked at in three shots (ring in the metal, green hole in
  the clean shot, pits in the chip-2 stripped shot): all 16 have a contact.
- **Under RA and RB** the rows are salmon between pink (poly on field under metal): no
  diffusion, no hole, so no gate and no contact (`n2_e1.png`, `n2_e2.png`). RA turns west at
  y 5715-5768 (a block x 4665-4786) and runs on south at x 4665-4718; the rows y 5718 and
  y 5761 pass under the block the same way. The dark specks on RA and RB in the chip-2 metal
  shot at (4761,5630) and (4942,5765) have nothing under them in the clean shot; the mark at
  (4683,5767) on RA's leg is in both metal shots (Ambiguities 10).

The wires (names as the full extraction prints them):

| Net | Path |
|---|---|
| `c4l_l3` | the strong inverter's row y 5447-5467, from the T at x 4667-4691 west to (4250,5457) and east to (4967,5457), where it is `tl5`'s row to the pad (5538,5457); under seven metals without a contact |
| `tl4_w5068` (= the wire `tl5` called w5500) | the track x 4625's south part ends on the pad (4625,5504); row y 5490-5510 east to (4967,5500): `tl5`'s row to the pad (5493,5500) |
| `tl3_w4546` | row y 5491-5510 from (4250,5500) to the pad (4321,5504); metal x 4321 north, one piece, to the pad (4321,4374); row y 4364-4381 west to (4250,4373): `tl3`'s gate row of the NOR that makes `rcs_mv`. (The other metal on this track, north of a 100 px gap, is `tl3_e4243`'s) |
| `tc1_o3527` (the wire `tl5` called w5544) | row y 5534-5553 from (4967,5543) west to the pad (4497,5547); metal x 4497 south over three rows to the pad (4497,5720); row y 5708-5727 west to (4250,5718). 45 px of bare ground between the pad (4497,5547) and `tla`'s pad (4408,5545) on the same line |
| `rst_ck` | row y 5621-5641 from (4967,5631) to (4250,5631), no pad in the strip. On west it reaches `tl3`'s pad (4104,5633) (`of7_r5.png`, 6x, three shots: unbroken under `tl3`'s two metals) |
| `ck_out` (= the wire `tl5` called w5674 = `ck_out`) | the track x 4366: south of the pad (4364,4762) a pad (4366,5112) whose row y 5102-5121 runs west to (4250,5112) (`tl3`'s gate 2 of e5), and at the south end an L east onto the pad (4411,5676); row y 5665-5684 east to (4967,5674) |
| `rcs_mv` | `tl3`'s poly in at (4250, 4733-4751), south at x 4276-4292 under the metal x 4279 (no contact), west again along y 4904-4925 out at (4250,4915) into `tl3`'s pad (4234,4918); `tl3`'s metal x 4236 back in along y 5764 to the pad (4410,5764); poly east along y 5752-5772 to a corner at x 4533-4555, north to y 5708, east as the row y 5708-5728 to (4967,5718) |
| `bd1_n2` (the row y 3850; also `tl5`'s bus line x 5412) | from the inverter's gate metal x 4410 (corner (4412,3852)) south to the pad (4410,4332); row y 4320-4338 west under the track x 4366 to the pad (4279,4332); metal x 4279 south to the pad (4279,4571); an arm east y 4555-4580 onto a poly x 4319-4337 that runs south under the metal x 4321 (no contact) to y 4902; row y 4884-4902 east to the pad (4538,4895); metal x 4538 south, a jog east at y 5236-5250 to x 4583, south to y 5764 and east onto the pad (4626,5762); row y 5752-5772 east to (4967,5762): `tl5`'s line to the bus line x 5412 |
| `tl3_e4635` | row y 4623-4642 from (4250,4633) to the pad (4279,4636); metal x 4279 south to the pad (4279,5200); row y 5189-5207 west to (4250,5198), which is the output row of `tl3`'s inverter at y 5180-5300 (`tl3_e4635` there, aliased in `trace/tl4.txt`): latch C's data is NOT `tl3_w5025` |
| `tl3_w5025` | row y 5233-5251 from (4250,5242) ending over the top of the pad (4279,5265); metal x 4279 south to the pad (4279,5413); row y 5403-5422 west to (4250,5412). Enters and leaves west: the row y 5242 is the gate row of `tl3`'s inverter at y 5180-5300, so the signal arrives on the row y 5412 |
| `tl3_e4243` (= the wire `tl4` called w3070) | the track x 4318 from the second latch's data pad (4320,3372) south without a contact to a corner (4318,4247) and west to (4250,4246): `tl3`'s e3 output |

Three metals lie one after another on the track x 4279 (y 4320-4585, 4622-5214, 5251-5427)
and two on x 4321 (to y 4252; y 4360-5518): bare ground between, 25 px or more in both metal
shots (`tl5_tracks.py`). Two polys run under tracks for hundreds of pixels (x 4276-4292
under x 4279, x 4319-4337 under x 4321): salmon under the metal, no ring and no hole on them.

**What decides connections here, and how each was settled:**
- *The pad (4497,5720) and the corner poly x 4533-4555 are apart.* 16 px of field: the pad's
  outline at x 4517-4519, the poly's at x 4533 (`tl4_edges.py row 5718 4380 4660`), khaki between
  in the chip-2 stripped shot, green in the clean one, ground colour in the metal shot
  (`n3_pads2.png`, first tile). If they touched, `tc1_o3527` would be `rcs_mv`.
- *The two under-track polys are apart* (x 4292 to x 4319, pink and green between at every
  level: `n7_b.png`, `of4.png`), so `rcs_mv` is not `bd1_n2`. The row y 4884-4902 ends on
  the east one (its bottom, y 4902); the west one turns west at y 4904-4925 just below.
- *The row y 5233-5251 and the pad (4279,5265)*: the row ends at x 4300 directly above the
  pad. In the clean shot there is no field between them (`px.py col 4284 5226 5290 3 acid1b`:
  open poly to y 5241, a transition at 5244, pad from 5247; nowhere green), `n9_join.png` 8x.
  The dark line between them in the chip-2 stripped shot is the pad's own outline, which that
  shot shows on every pad even across the side its row enters by. Drawn joined.
- *Every other row meets its pad from the side*, on the pad's own level, with no field between
  (mosaics).

Extraction: `tools/t.sh tl4 netlist.py` 933 nets, 1590 transistors, 0 errors; every file:
2357 nets, 4195 transistors, 0 errors, 0 warnings. `tools/sameconn.py` against the commit
before: the names joined above, the four equations that print another input name, nothing else.

### The tracks' north ends, the knot and the bus lines, x 4250-4967, y 2500-3070 (traced 2026-11-18, eighth run)

No device. Read on `g2_*.png` (3.1x, four shots, y 2740-3070), `g4_*.png` (5.6x, three shots:
the knot), `g5_w.png` and `g8_pads.png` (5x mosaics of eight pads in four shots), `g6_*.png`
(3.3x, the east pads), `g3_top.png` (the bus lines), `g8_col.png` (north of y 2500); overlays
`og1_*.png` to `og5_w.png`. Every metal was followed (`tools/t.sh tl4 follow.py X Y DIR
--trace`) and tested in both chips with a scan for contact holes (`tools/t.sh tl4
tl5_tracks.py v|h ...`): no stretch without metal in both chips except at pad rings and row
edges (under 20 px), and no hole except at the pads below.

**The tracks.**

| Net | Track | North of what was drawn |
|---|---|---|
| `tl3_e4243` | x 4321 | from the pad (4318,3070) north to a corner (4321,2771), east to pad A (4410,2767). `follow.py 4321 2900 N`; `tl5_tracks.py v 4321 2760 3075`: one hole, at y 3070 |
| `ck_out` | x 4366 | one metal from y 4572 north to its end on the pad (4366,2812), over the pad (4366,3030). `tl5_tracks.py v 4366 2795 4575`: holes at y 2815 and y 3031 only |
| `tl4_w3113` | x 4408 | north to a corner (4411,2858), east to pad C (4454,2857). `follow.py 4408 2950 N` |
| `rcs_e3` (`rcs_e3`) | x 4496 | north from the inverter's pad to a corner (4496,2728), west as bus line 6 to `tla`'s pad (4270,2725). `follow.py 4350 2727 E` turns south at x 4496 and ends at (4494,3813); `tl5_tracks.py v 4496 2715 3790`: no hole |
| `tl5_w3245` (the wire `tl4` called w4718) | x 4581 | north from the pair's pad to a corner (4582,2897), east to the pad (4648,2898). `follow.py 4581 3030 N`; `tl5_tracks.py v 4581 2885 4700`: no hole |

**The knot** (pads with a contact: a ring with a bright centre in both metal shots, a green
hole in the clean shot, a cross in the chip-2 stripped shot):

| Pad | Metal | Poly |
|---|---|---|
| A (4410,2767) | the track x 4321's corner piece, from the west | an arm east (y 2759-2776) to x 4468, south at x 4449-4468, east along y 2801-2821 under the track x 4496 to pad B |
| B (4583,2811) | east along y 2812 to the pad (4866,2812) | the link from A; nothing east of the pad |
| (4866,2812) | from B | a row east to x 4967: `tl5`'s row y 2801-2820 (`tl3_e4243`) |
| C (4454,2857) | the track x 4408's corner piece | a link east (y 2847-2864) under the track x 4496 to pad D |
| D (4538,2857) | east along y 2857 to the pad (4823,2855) | the link from C |
| (4823,2855) | from D | a row east to x 4967: `tl5`'s row y 2846-2865 (`tl4_w3113`) |
| E (4539,2768) | east along y 2771 to `tl5`'s pad (4910,2767), the top of `tl4_w4068`'s metal | a column x 4534-4550 north under the six bus lines and across y 2500; it goes on under the wide band to y ~2165 (`g8_col.png`) |
| (4648,2898) | the track x 4581's corner piece | on the row y 2890-2909, which runs east to x 4967 (`tl5`'s row); nothing west of the pad |
| (4366,2812) | the north end of the track x 4366 | a row west, y 2801-2820, across x 4250 |
| (4366,3030) | the track x 4366 passes | a row west, y 3018-3038, across x 4250: `ck_out` |

The track x 4496 crosses both links (A-B and C-D) and the track x 4321 both rows of
`ck_out` without a contact. The clean shot is covered by debris at x 4560-4690,
y 2770-2900 (pad B, the three metals east of the knot, the pad (4648,2898)): there the
reading is from the two metal shots and the chip-2 stripped shot.

**The bus lines** (metal, 13-20 px wide, pitch 43; each steps down one pitch on a 45-degree
diagonal, the diagonals 25 px further west from line to line; placed by `tl5_tracks.py v X
2495 2745` at ten columns x 4560-4740):

| Line | West | Diagonal | East end |
|---|---|---|---|
| 1, `sl_eq_r5_n` | across x 4250 at y 2512 | (4669,2512)-(4712,2555) | pad (4908,2551), row y 2542-2560 east across x 4967. The pad's metal ends 25 px short of the wide vertical supply metal x 4950-4995 (`tl5_tracks.py h 2551 4700 4965`: no metal at x 4911-4949 in either chip) |
| 2, 3 | `r9m`'s (`ra_eq_r9`'s line and `tc2_o5175`) | | pads (4867,2596), (4912,2641) |
| 4, `tl5_w4937` | pad (4279,2640), whose poly row comes from the west across x 4250 (y 2632-2650) | (4604,2641)-(4647,2684) | pad (4866,2681), row y 2675-2694 = `tl5`'s |
| 5, `rc_l3` | across x 4250 at y 2685 (the metal starts on a pad (4236,2683) in `tl3`'s strip, whose row goes on west: `og5_w.png`) | (4580,2685)-(4622,2727) | pad (4822,2723), row y 2714-2733 = `tl5`'s |
| 6, `rcs_e3` | `tla`'s pad (4270,2725) | none: it turns south at x 4496 | the track x 4496 |

**What it joins** (`.venv/bin/python tools/sameconn.py b4454bb`: only these joins; no
transistor's own nets change otherwise). No gate's logic changed; nine merged equations print
another name for one net:

| Join | Equations that print differently |
|---|---|
| `rcs_e3` (`tla`'s bus line E; this file's inverter output, formerly a placeholder) | `rcs_e3` = NOT `bd1_n2` (was printed under the placeholder): the input `rcs_e3` of `rcs_in3` and `rcs_bc3460` has its driver |
| `ck_out` = the wire `tl3` called e3028 | `tl3_w3373` = NOT `ck_out` (was NOT the wire `tl3` called e3028) |
| the wire `tl4` called w4718 = `tl5_w3245` | `tl4_w4686` = NOT(`ck_out` AND `tl5_w3245` OR `tl4_w4850`); `tl5_w3245` = NOR(`tl5_w3550`, `tl5_w4160`) is unchanged |
| `tl3_e4243` = the wire `tl5` called w4458 | `tcw_c` = NOT(`rst_c` OR `tl3_e4243` AND `tl5_w4318` OR `tl5_w4503`); `tl5_w4503` = NOT(`tcw_c` OR `tcw_m6320` AND `tl3_e4243`) (both had the wire `tl5` called w4458) |
| `tl4_w3113` = the wire `tl5` called w2855 | `rc_l3` = NOT `tl4_w3113` (was NOT the wire `tl5` called w2855) |

So `tl5`'s latch c is open while `tl3_e4243` = NOR(`rcs_mv`, `rst_ck`) is high, the same signal
that is the data of the second latch here and an input of the top NOR.

### South of the routing channel, x 4250-4967, y 5790-6350 (traced 2026-11-18, ninth run)

No device, no diffusion: an open field (x 4250-4660, y 5990-6130) and poly rows under metals.
Read on `h1_m.png`, `h1_a.png` (1.8x, whole area, every package's shapes), `h2_e.png` (3.1x,
metal and clean shot), `h2_s.png` (the row y 6323), `h3_pads.png` (5x mosaic of the three pads
and the thin metal's corner, four shots); overlays `oh1.png`, `oh2.png`, `oh3.png`.

| Net | What | Evidence |
|---|---|---|
| `rcs_x1` | `tl3`'s metal crosses x 4250 at y 5889-5901 and runs east to the pad (4629,5891); the pad's row (y 5880-5900) runs east under the legs of RA and RB and under RC's turned rail to x 4967 = `tl5`'s row to its bus line x 5107 | `tl5_tracks.py h 5893 4250 4640`: no stretch without metal over 15 px, one hole, at x 4626; `px.py col 4400 5870 5950 3 metal,acid1b`: metal y 5888-5902; pad: ring with a bright centre in both metal shots, green hole in the clean shot, nothing west of it in poly |
| `tl3_w3982` | a metal from the west along y 5939 (y 5933-5945) to the pad (4583,5936); row (y 5926-5946) east to x 4967 = `tl5`'s row to its bus line x 5063 | `tl5_tracks.py h 5935 4250 4600`: one hole, at x 4583; `oh3.png`: the metal goes on west of x 4250 |
| `rst_c` | `tl5`'s thin metal (the clear of its latch c) enters at (4967,5984), turns south at x 4929 (x 4922-4936), has a contact on the pad (4929,6323) and runs on south across y 6350; the pad's row (y 6313-6333) runs west across the whole strip and x 4250, nothing east of the pad | `tl5_tracks.py v 4927 5975 6340`: no stretch without metal in both chips over 16 px, one hole, at y 6326; `px.py col 4600 6296 6344 3 acid1b`: row y 6314-6332; `tl5_tracks.py h 6320 4250 4930`: no metal along the row (poly) |
| RA (vss) | the leg x 4667-4715 from the block at y 5715-5768 south across y 6350 | `px.py row 6050 4650 4960 3 metal` |
| RB (vcc) | from the rail (x 4906-4950) west along y 5806-5856 to x 4754, south as a leg x 4754-4801 across y 6350. The horizontal piece lies on `tla`'s row y 5838-5858 for 200 px without a contact (the dark line at y 5835-5838 in the metal shots is the row's north edge under the metal: review round 10) | `px.py col 4850 5796 5866 3 metal1,acid1b`: chip-1 metal bright at y 5808-5832 and 5841-5850, the row cream (under metal) in the clean shot, against dark red (open) at x 4735; `tl5_tracks.py h 5826 4750 4960`, `v 4778 5800 6350`: no hole |
| RC (vss) | `tl5`'s rail RC, turned west along y 5891-5942, turns south at x 4841-4888 across y 6350; no contact to the rows y 5890 and y 5936 under it | `px.py row 5915 4830 4966 4 metal,metal1`; `px.py col 4910 5868 5952 3 metal,metal1,acid1b` (top edge y 5891: review round 10); `tl5_tracks.py v 4866 5880 6350`: no hole |

The clean-shot scan lists a weak mark at y 6043-6045 on all three legs (red minus green about
0 at a red of 174-193): the centre of each wide leg is grey-olive there over its whole length
(`px.py col 4692 6032 6056 3 acid1b`: 151/142/110 at every sample), not a hole.
`.venv/bin/python tools/sameconn.py 83d70d4`: the only names joined are `rcs_x1`'s net and
`rcs_x1`; no equation differs.

### RA's supply, x 4732-4967, y 2500-3004 (traced 2026-11-18, tenth run)

Read on `g7_sup.png` (2.1x, every package's shapes), `i1_foot.png` (4.1x, metal and clean
shot); overlay `oi1.png`.

- **The foot**: a wide metal along y 2938-2997 (north edge: Ambiguity 12, review round 11) from x 4732 east across x 4967.
  `tl5_tracks.py h 2962 4732 4967` and `h 2985 4732 4967`: metal in both chips at every sample,
  no hole. It lies on the rows y 2976-2996 (`clk_lc`) and y 2930-2950 (`rst_a`) without a contact.
- **The foot runs into RA.** RA's metal (x 4729-4775, drawn from y 3000) is the foot's
  continuation south: `px.py col 4752 2925 3030 3 metal,metal1,acid1b` has metal in both chips
  from y 2958 to y 3009 except two dark lines of 6 px, at y 2973-2976 and y 2994-2997, which
  are the north and south edges of the row y 2976-2996 under the metal (the same in both);
  the clean shot at x 4729-4775 is pink (field that was under metal) on both sides of the row,
  y 2950-2975 and y 2998-3010, while east of x 4781 it is open field south of the row
  (`px.py row 3004 4718 4790 4 metal,metal1,acid1b`: metal x 4734-4778). Against that, RB's top
  end (y 3020) is 23 px of bare ground south of the foot. Drawn with a joint rectangle
  (4732-4775, 2990-3004).
- **The vertical**: x 4949-4995 (west edge `px.py row 2700 4930 4966 3 metal,metal1`: bright
  from x 4951), from the foot north to the band; its east part is in `tl5`'s strip.
  `tl5_tracks.py v 4958 2500 3000`: stretches without metal in both chips of 8-14 px at every
  row edge (the rows of the bus lines' pads and of the knot cross under it), none longer; no
  hole (the mark at y 2995 is the green rim of the foot's south edge in the clean shot). The
  pad (4908,2551) of bus line 1 ends 25 px short of it (eighth run).
- **The band's corner**: the band north of y 2500 comes down to y 2507 for x 4910-4948
  (`px.py col 4930 2488 2530 3 metal,metal1`, `px.py row 2507 4880 4966 4 metal,metal1`).

`.venv/bin/python tools/sameconn.py f3357ad`: `connections identical` (the new metal joins
only RA's net, which already has the name vss).

### The two inverters' load ties, read at their own places (traced 2026-11-29, run 13; firm)

The pieces `ta` (the inverter at y 3781-3911) and `tb` (the inverter at y 5175-5312, the same body moved by 1,1389).
Views: `a1.png` (5.3x, four shots), overlays `ov_a.png`, `ov_b.png` (6x, both chip-2 shots). At these zooms the
junctions are blurred, so they are read from numbers: `cache/scratch/tla/mat.py LAYER r X0 X1 2 Y0 Y1 2` (one
channel as numbers, 3x3 means as `tools/px.py`), `cache/scratch/tl1/r9_map.py` (character maps) and `tools/px.py`.
Below, three numbers a / b / c are red in chip 2's metal shot / chip 1's metal shot / chip 2's stripped shot.

**The clean shot is not used inside the boxes.** Its outlines agree in place with the other three shots (the tail's
west edge line x 4816-4824, the box's east outline x 4864-4874 on the row y 3872), but between them it is inverted
(trap 28): bright (131-164) at x 4838-4848, where the three other shots are dark, and dipping (80-85) at x 4854-4856,
where they have the box's bright centre. Nothing lies over either tie (open ground between RA, to x 4775, and RB,
from x 4905), which is where the clean shot does this.

**`ta`** (`mat.py metal|metal1|acid r 4814 4880 2 3856 3886 2`; `px.py row 3872 4812 4880 2 all`; `px.py col 4856
3830 3896 2 metal,metal1,acid`; `px.py row 3850 4818 4860 2 metal,metal1,acid`):

- **The plate and its lower band.** Down x 4856: the plate orange to y 3832, one edge line y 3836-3840 (6 px: the
  strip's lower edge under the plate), the lower band orange y 3844-3854 (chip 2 171-184/122-126/72, chip 1
  154-176/76-87/32-55). So the band is the plate's own poly.
- **The box** hangs below the band's west part: a dark band y 3856-3866 (43-68, 10-12 px), a centre x 4850-4862,
  y 3868-3878 that is plain, not orange (chip 2 145-160/124-136/71-87 with blue over 70, chip 1 126-148/114-131, red
  near green: poly on bare silicon, trap 24), a bottom band y 3880-3888, an east outline x 4866-4870
  (61-66 / 51-54 / 71). Outline about x 4838-4872, y 3858-3884.
- **The tail** of the node runs south from the strip (y 3835) beside the box: bright x 4824-4832 (150-170, pinker
  than the field: 166/117-135/81-86 against 161/142/83), west edge line x 4818-4822 (56-58 / 48-51 / 73), bottom at
  y 3879. It was drawn x 4824-4844; it is x 4823-4837. Beside the plate's band (row y 3850) its east edge line is
  heavy, x 4836-4840 (44 / 42 / 69), with the band's dim rounded end x 4842-4846 and orange poly from x 4848.
- **Between tail and centre, on the centre's rows (y 3868-3876), there is no heavy line**: the zone x 4836-4848
  reads 76-82 / 62-89 / 76-118, with two weak minima 8 px apart, x 4838 (79 / 78 / 100) and x 4846 (76 / 62 / 76),
  and a faint rise between them (82 / 89 / 118). Around it on the same rows: the tail's own west edge 56 / 50 / 73,
  the box's east outline against field 61-66 / 51-54 / 71, and on the rows above, the top band 22-45 and the tail's
  east edge beside the band 44 / 42 / 69. **The weak lines do not by themselves show an entry** (review round 14):
  the line at x 4846 is only 5-15 units lighter than the east outline, and the box's south side, which faces field,
  reads as light as the west zone in chip 2's metal shot (`px.py col 4860 3876 3892 2`: 77-91 at y 3882-3888; at
  `tb`, `px.py col 4856 5264 5280 2`: 70-83 at y 5268-5276).
- **What shows the entry.** (a) The tail's own east edge line fades beside the centre's rows: at x 4838 it reads
  44 / 42 / 69 beside the band (y 3850) and 79 / 78 / 100 on the rows y 3870-3874, in all three shots (`tb`: 43-53
  against 71-79 in chip 2's metal shot). (b) At `tl1`'s copy of this tie the tail lies under a thin metal, which
  protected the clean shot there: `px.py row 4304 2695 2727 2 acid1b` is tan from the tail to the poly's edge with
  no edge line (150-204 at x 2699-2719, lowest 150 at x 2711), where the band's row above it (`row 4280`) is dark
  and green from x 2711 (49-84). The copies here read like `tl1`'s in the three other shots (below), so what the
  clean shot shows there is taken to hold here.
- **Controls: firm node boxes of this column, where a diffusion certainly enters a buried contact in the open.**
  The top NOR's box (`B 4672,3100:4702,3132`, strip from the east; `mat.py ... 4664 4730 2 3098 3136 3`): centre
  160-166, an entry line x 4698-4700 at 45-51 / 28-37 / 58-63, a dim sliver x 4702-4704 (64-65), the strip from
  x 4708. Inverter A's own node box (`B 4663,3795:4707,3831`; `mat.py ... 4656 4730 2 3792 3836 3`): entry line
  x 4694-4696 at 47-53 / 35-40 / 58-62, sliver 60-76, the arm from x 4704. So the side of a box through which its
  diffusion enters carries a line and a dim sliver, and the tie's west side is lighter than both controls.
- **The same tie in `tl1`** (firm since its run 9; `mat.py ... 2689 2755 2 4294 4320 2`): the zone x 2709-2721 on
  the centre's rows reads 39-81 / 55-85 / 60-85, the same two weak lines. There the tail lies under thin metal W and
  the tongue was seen in chip 1 only; here it is in the open.
- **Nothing else leaves the box**: field east ((4886,3872): 163/139/84 in chip 2, the colour of the field west of
  the tail, (4806,3875): 161/142/83) and south (from y 3892: 158/146/91).
- Drawn: the tail `D 4823,3828:4837,3880`, a tongue east on the centre's rows `D 4831,3866:4856,3878`, the plate's
  poly down into the box `P 4848,3852:4866,3879`, and `B 4840,3860:4870,3883`.

**`tb`** (`mat.py ... 4815 4881 2 5235 5277 2`; `px.py row 5261 4813 4883 2 all`; `px.py col 4857 5215 5285 2`;
`px.py row 5241 4819 4861 2`): `ta` moved by 1,1389, number for number. Down x 4857: one edge line y 5223-5227, the
band orange y 5231-5241 (156-178/112-128/55-65), dark y 5245-5253 (41-70), the centre y 5257-5265
(134-161/122-142/56-90), the bottom band y 5269-5275, field from y 5281. The tail bright x 4825-4833 (158-176),
west edge line x 4819-4821 (51-56 / 55-57 / 74-76), bottom y 5266; beside the band (row y 5241) its east edge line
x 4837-4839 at 43-45 / 42-44 / 64-78. On the centre's rows (y 5257-5263) the zone x 4837-4847 reads 71-79 / 57-89 /
76-117: minima x 4837-4839 (71-73 / 64-72 / 95-100) and x 4845-4847 (73-75 / 57-62 / 76-80), a rise at x 4841
(77-79 / 78-89 / 110-117); the east outline x 4867-4871 reads 58-62 / 51-54 / 68-76. Field east ((4886,5262):
157/133/81) and south. Drawn: `D 4824,5217:4838,5267`, `D 4832,5254:4857,5266`, `P 4849,5241:4867,5267`,
`B 4841,5247:4871,5271`.

**Not seen at either tie**: poly through the dark band between the plate's lower band and the box's centre (10-12 px;
the standing of every buried contact in these photos: `tla` run 2, `tl1` run 9); the diffusion itself across the
two weak lines west of the centre (it rests on the faded edge line and on `tl1`'s copy); and the width of the poly
tab inside each box (the box's outline is about 10 px wide, x 4866-4874 and y 3880-3890 in chip 2's stripped shot,
so the tab may be as wide as the box; drawn x 4848-4866, inside the buried contact either way). **Believed** from that: each box is the buried contact of its plate onto its
node's tail. If a tie were not there the load's plate would hang, and nothing else is in reach of either box.

**The equations after it** (`tools/unsure.py --equations`): `rcs_e3` = NOT `bd1_n2` and `tl4_w4025` = NOT
`tl4_w5068` are FIRM (each was DEPENDS with no reading without the uncertain items). `bd1_n2` itself is still two
pieces without the uncertain items of other packages (`tools/unsure.py`: its join between `bd1` and the left bus
field), which this run does not touch.

### The latch's two load ties, read at their own places (traced 2026-11-29, run 14; firm)

The pieces `la` (the tie of the three-input gate's load, cell `tl1_ua`'s copy; output `tl4_w4113`) and `lb` (the
tie of the lower gate's load, cell `tl1_ub`'s copy; output `tl4_w4243`). Views: `c1.png` (3.6x, four shots),
`r14_lb.png` (9x, four shots), overlay `r14_ov.png` (6x, both chip-2 shots). At these zooms the junctions are
blurred, so they are read from numbers: `cache/scratch/tla/mat.py LAYER r X0 X1 2 Y0 Y1 2`, `cache/scratch/tl1/
r9_map.py` and `tools/px.py`. Three numbers a / b / c are red in chip 2's metal shot / chip 1's metal shot /
chip 2's stripped shot.

**Why outside the cells**: as in `trace/tl1.txt` (its run 9). `tl1_ua` and `tl1_ub` are placed by five packages; a
tie made firm in the cell would be firm in copies nobody has read. The firm items lie on the cell's uncertain ones
and join the same two nets.

**The clean shot is not used inside the boxes**: nothing lies over them here (open ground between RA, to x 4775,
and the thin metal x 4860-4875), and in the open it is inverted inside a box (trap 28): at `la` it is bright
(137-151) on the rows y 4084-4094 where the three other shots have a line, at `lb` bright (112-175) at x 4816-4826
where they have the box's east line.

**`la`** (`mat.py metal|metal1|acid r 4798 4856 2 4050 4126 2`; `px.py col 4816 4044 4126 2 all`; `px.py row 4082
4794 4860 2 all`):

- **The plate's top bar** is orange at y 4056-4064 from x 4810 to the plate (down x 4816: chip 2 174-188/115-140/
  55-77, chip 1 163-199/89-101).
- **The box** hangs below the bar's west end: 10 px of dark at y 4066-4076 (41-69 / 40-63 / 50-79), a centre
  x 4810-4822, y 4078-4088 that is plain (chip 2 155-169/130-136/72-85; chip 1 128-140/122-130/50-74, red near
  green: poly on bare silicon, trap 24), outlines at x 4804-4806 (51-64 / 36-51 / 60-76) and x 4826-4830 (55-68 /
  45-57 / 55-84).
- **South of the centre, two lines 10 px apart with a band between**: line 1 at y 4090-4092 (71 / 75 / 55 down
  x 4816), a band at y 4094-4098 (113-122 / 86-104 / 110-157), line 2 at y 4100-4102 (80-92 / 59-70 / 77-88), and
  the node's strip from y 4104 (175-184/140/90, plain) to its bottom edge at y 4120.
- **The lines are not lighter than the box's sides that face field** in chip 2's two shots (71 and 80-92 against
  51-68; 55 and 77-88 against 55-84), only in chip 1's metal shot (64-75 against 36-57). By itself that shows
  nothing (review round 14's lesson).
- **The two lines and the band are the box's own ring**, not a gap: the band runs x 4806-4828 and ends east at a
  short heavy line x 4830-4832 (33-68 at y 4092-4098) and west at a dip x 4802-4804 (69-91). Review round 15 saw
  the ring going round the box on the west, south and east at 7x (`review-15/la_7.png`), and at `lb` the same
  ring faces field on the south. So the ring shows no entry by itself.
- **What shows the entry.** (a) The node's top edge is at y 4091-4093 on both flanks of the box (`px.py col 4794
  4080 4110 2 metal,metal1,acid`: the edge line bottoms at y 4092, 40 / 39 / 32, and the strip is plain from
  y 4098, 136-176/135-140/86-95; `px.py col 4838 4086 4106 2`: 42 / 35 / 54 at y 4092, plain from y 4098), so line
  2, which exists only under the box (x 4804-4828; at x 4798-4800 the same rows read 132-143), lies 10 px inside
  the strip: the ring's south side is on the node's diffusion (review round 15). (b) The node's own top edge
  line fades under the box: on y 4090-4094 it reads 27-37 / 31-33 / 28-32 west of the box (x 4798-4802) and 31-44 /
  27-31 / 45 east of it (x 4830-4832), and 66-73 / 78-84 / 54-56 under it (x 4808-4822). (c) `tl1`'s master reads the
  same in chip 2's stripped shot, the one shot that sees under its thin metal W, feature for feature 434 px south
  (`mat.py acid r 2673 2731 2 4484 4560 2`, down x 2691: centre 149-194, line 1 at y 4524 93, band 174-201, line 2
  at y 4536-4538 102, strip 145-189; its north copy likewise), and there chip 1's clean shot, protected by W, is
  tan from the centre to the strip with two saddles (`mat.py acid1b r` the same: 184-201, 147-152, 182-189,
  148-154, 189-200, where the outlines beside read 24-70). `tl1`'s notes record the first saddle only.
- **Nothing else leaves the box**: plain field west (x 4798-4800, y 4050-4086: 150/152/86) and in the pocket east
  of it (4834-4842, 4078-4088: 146/156/73 in chip 2, 157/148/87 in the stripped shot). That pocket is dark in the
  stripped shot at `tl1`'s places (38-77), where it is the gap between two thin metals; the metal shots and the
  clean shot have field there too (`px.py pt 2713,4514 2713,3906 4838,4082`: 113/114/65, clean 132/169/92).
- Drawn: `P 4809,4054:4824,4085` (the bar's west end down into the box), `D 4810,4076:4826,4098` (the tail from
  the strip up into the box), `B 4806,4066:4828,4088`.

**`lb`** (`mat.py metal|metal1|acid r 4788 4848 2 4150 4226 2`, kept as `cache/scratch/tl4/lb-mats.txt`; `px.py row
4198 4786 4846 2 metal,metal1,acid`; `px.py col 4806 4160 4222 2`; `px.py col 4825 4184 4222 2`):

- **The bar** is orange at y 4162-4176 from x 4802 east (down x 4806: 151-190/95-129/50-75), with the third
  pull-down's poly arriving on it from the north at about x 4802-4816.
- **The box** hangs below the bar's west part: 10 px of dark at y 4180-4190 (46-106 / 43-63 / 60-112 down x 4806),
  a centre x 4800-4816, y 4192-4202 (peak 187 / 152 / 180 at about (4806,4198)), a dim band y 4204-4212 (82-101 /
  54-98 / 71-113) and field from y 4214 (141-168/154-159/77-85). West, a weak outline x 4796-4798 (71-86 / 63-67 /
  no line, 96-99) and plain field beyond (x 4788-4792: 143/144/80).
- **East, on the row y 4198**: a line x 4820-4822 (47-55 / 31-34 / 62-67), a sliver x 4824-4826 (58-60 / 41-62 /
  94-119; reddish in the stripped shot, 94/53/47 and 119/81/73), a shoulder at x 4828 (75 / 99 / 113), and the
  node's strip from x 4830 (full at x 4832-4838: 164-172/120-149/82-92), 12 px from the centre's edge.
- **The controls: two firm node boxes of this column, in the open, where a diffusion certainly enters from the
  east.** The top NOR's box (`B 4672,3100:4702,3132`; `px.py row 3116 4684 4716 2 metal,metal1,acid`): a line
  x 4698-4700 (45-51 / 28-30 / 61-77), a sliver x 4702-4704 (64-65 / 37-59 / 107-119; reddish, 107/59/57 and
  119/71/69), a shoulder at x 4706 (86 / 100 / 115), the strip from x 4708. The inverter's node box
  (`B 4663,3795:4707,3831`; `px.py row 3812 4680 4712 2`): a line x 4694-4696 (45-46 / 32 / 55-61), a sliver
  x 4698-4702 (58-63 / 40-91 / 87-110), the arm from x 4704. **`lb`'s east side is these, number for number.** So
  the side through which a diffusion enters such a box is not lighter than a side that faces field: it is as
  heavy as an outline.
- **The line and the sliver are the box's own ring, and show no entry by themselves** (review round 15, at 7x:
  `review-15/lb_7.png`): the ring goes round the centre on the west, south and east, and on the south it faces
  field (down x 4806 in the stripped shot: a line at y 4206, 71, a sliver at y 4210, 113, a second line at
  y 4212-4214, 103-105, field from y 4216).
- **What shows the entry: where the node's diffusion lies.** South of the box its west edge is at x 4812-4818
  (`px.py row 4208 4806 4832 2 metal,metal1,acid`: edge line 33-49 / 24-35 / 40-72 at x 4812-4818, diffusion from
  x 4820, 72-99 / 48-61 / 109-146, to the strip), in line with the ring's inner line (x 4820-4822), and it runs
  so from the box's bottom to the node box's west edge. So beside the box the 10 px between the centre's edge and
  the strip seen from x 4830 lie inside the node's diffusion: the ring's east side is on it, as the controls'
  rings are on theirs. The line is heavy only along the box's height (at x 4820-4822 south of the box, y 4206-4210:
  66-94 / 44-67 / 82-139). Down the sliver (x 4825): 42-68 / 37-53 / 87-116 beside the centre, 84-96 / 56-65 /
  124-143 at y 4204-4208, a dip at y 4210-4212 and the node box from y 4214.
- **`tl1`'s places** (the same tie under thin metal W): chip 1's clean shot, protected there, is tan from the
  box's interior to the strip (`mat.py acid1b r 2663 2723 2 4584 4660 2`, row y 4628: interior 176-195, a saddle
  x 2693-2695 at 128-130, the strip under W 164-184, x 2703 142, east of it 154-198; the west outline 44-49), and
  chip 2's stripped shot at its north copy has the same positions, paler under W's ghost (row y 4022: 147-179, 120
  at x 2695, 158-163, 130 at x 2703).
- Drawn: `P 4800,4166:4814,4202` (the bar's west part on south into the box), `D 4804,4192:4828,4203` (the
  node's strip widened west into the box), `B 4797,4184:4822,4205`.

**Not seen at either tie**: poly through the 10 px of dark between the bar and the centre (the standing of every
buried contact in these photos); which part of each centre the poly covers. At `lb` also: an opening in the east
line (there is none to see: it is as heavy as the controls' entry lines) and the sliver's own colour (4-6 px wide,
between two edge lines). **Believed** from that: each box is the buried contact of its plate's bar onto its node.
If a tie were not there the load's plate would hang and the latch's cross-coupling, which runs over the two
plates, would be cut; nothing else is in reach of either box.

**The equations after it** (`tools/unsure.py --equations`): `tl4_w4113` = NOT(`tl4_w4025` AND `tl4_w4068` OR
`tl4_w4243`) and `tl4_w4243` = NOT(`rst_a` OR `tl4_w3928` AND `tl4_w4068` OR `tl4_w4113`) are FIRM (each was
DEPENDS with no reading without the uncertain items). `c4l_l3` = NOT `tl4_w4243` still depends on the strong
inverter's own tie (Not done).

### The three-input NOR's tie and the pair's lower tie, read at their own places (traced 2026-11-29, run 15; firm)

The pieces `na` (the tie of the three-input NOR's load, y 4555-4618; output `tl4_w4545`) and `pa` (the tie of the
cross-coupled pair's lower load, y 4816-4862; node `tl4_w4850`). Views: `n1.png` (run 13: 5.3x, four shots, `na`),
`p1.png` (7x, four shots, `pa`), `na_m_clean.png`, `na_m_acid.png` (7x: `na` beside `tla`'s tie of the same build),
overlays `r15_ov_na.png`, `r15_ov_pa.png` (6.5x, both chip-2 shots). Read from numbers, as runs 13 and 14:
`cache/scratch/tla/mat.py LAYER r X0 X1 2 Y0 Y1 2` (one channel, 3x3 means as `tools/px.py`) and `tools/px.py`.
Three numbers a / b / c are red in chip 2's metal shot / chip 1's metal shot / chip 2's stripped shot. Nothing lies
over either box (open ground between RA and RB; the thin metal x 4861-4875 passes 30 px east of `pa`), and chip 1's
clean shot is inverted inside both (trap 28; `na_m_clean.png`, left panel) and is not used there.

**The two are not one build** (the earlier notes took them for one). In both the plate's poly arrives from the east.
At `pa` the box sits on the top edge of the node's wide open box, as `la`'s sits on its strip: the flank test of
run 14 applies as it stands. At `na` the node's tail is as narrow as the box and comes from the north, so there are
no flanks to read; it is read another way.

**`pa`** (`mat.py metal|metal1|acid r 4792 4858 2 4808 4876 2`; `px.py col 4798 4838 4868 2 metal,metal1,acid`, the
same down x 4814 and x 4836; `px.py row 4840 4790 4850 2`, the same on y 4853 and y 4857; `px.py col 4814 4804 4836
2`; `px.py row 4830 4800 4852 2`):

- **The plate's tail** is orange at x 4834-4848, y 4822-4837 (160-172/95-135/50-62), and on the row y 4830 dark
  orange on west to x 4826 (98/40/20, 90/41/29, 83/39/32, 66/29/24), where the frame's dark begins (32-53,
  x 4804-4824).
- **The box**: a frame x 4803-4830, y 4816-4850 round a centre x 4810-4820, y 4834-4844 (peak 169/129/68; chip 1
  126-154; stripped shot 156-168). Its north side is 16-18 px of dark (down x 4814: 108, 79, 71, 73, 67, 54, 51, 46,
  43, 66 from y 4814 to y 4832) with field north of it (y 4808-4812: 144/135/75); its west outline x 4804-4808 with
  field beyond (x 4796-4800, y 4810-4842: 131-154, green at least red); its east line x 4824-4832 on the centre's
  rows (36-51 / 33-56 / 39-81).
- **South of the centre, a ring** (down x 4814): line 1 at y 4846-4850 (92, 69, 68 / 73, 78, 90 / 85, 59, 72), a band
  at y 4852-4854 (97, 110 / 77, 58 / 114, 143), line 2 at y 4856-4858 (90, 77 / 68, 98 / 119, 76), and the node from
  y 4862 (142-165, plain). By run 14's lesson the ring shows nothing by itself.
- **What shows the entry: the node's top edge on both flanks of the box.** Down x 4798 (west flank) the edge line
  bottoms at y 4848 (33 / 30 / 34) and the node is bright from y 4856-4860 (132-158); down x 4836 (east flank) it
  bottoms at y 4848 (38 / 31 / 17) and the node is plain from y 4856 (145-161/129-138/77-83). North of that edge
  the flanks are field (west) and the plate's tail (east). Line 2 exists only under the box (row y 4857: 77-86 from
  x 4804 to x 4830, 138-142 at x 4796-4798, 131-152 at x 4834-4838), so it lies 8-10 px inside the node's
  diffusion: the ring's south side is on the node. The band (row y 4853: 103-129, x 4806-4826) is closed west by a
  dip (x 4800-4802, 78-87) and east by a short heavy line (x 4830-4832, 53-60). And the node's own edge line fades
  under the box: 33 / 30 / 34 and 38 / 31 / 17 on the flanks, 68-92 / 73-90 / 59-85 under it.
- **Against `la`** (firm, run 14; the same shape turned over): edge line on the flanks 27-37 / 31-33 / 28-32 and
  31-44 / 27-31 / 45, under the box 66-73 / 78-84 / 54-56; band 113-122 / 86-104 / 110-157; second line 80-92 / 59-70 /
  77-88, only under the box; the band closed by a short heavy line and a dip. `pa` is these, number for number.
- **The node's open box is 10 px taller than drawn**: its top edge is the line at y 4846-4850, and run 4 drew
  `D 4795,4860:4848,4908`. A second rectangle takes it to y 4851 (geometry; the tie's tongue crosses it).
- Drawn: `P 4808,4824:4832,4846` (the tail's west end on west over the centre), `D 4806,4832:4824,4862` (the node
  north into the box), `D 4797,4851:4842,4862` (the open box to its top edge), `B 4803,4820:4830,4848`.
- The plate's west edge is a vertical line x 4842-4846 from y 4852 to y 4876 (75 on the row y 4857), 5 px west of
  where run 4 drew it (x 4850): redrawn `P 4845,4820:4900,4878` after review round 16. The same round found the
  open box narrower below the strip (east edge x 4838-4840 at y 4880-4898): its rectangle is split.

**`na`** (`mat.py metal|metal1|acid r 4800 4850 2 4566 4624 2`; `px.py col 4819 4530 4626 2 metal,metal1,acid`;
`px.py row 4578 4798 4852 2 metal,metal1,acid`):

- **The tail** is plain and pinkish (175/130/87, blue 84-91: diffusion, not poly) without a break from the node's
  leg (y 4530) down x 4819 to y 4582, between a west edge line x 4810-4812 (64-70 / 42-50 / 78-94) and an east one
  x 4828-4832 (55-79 / 49-63 / 79-86). East of it at y 4572-4586 a pocket x 4834-4842 of field (148/146/81).
- **Between the tail and the box's centre there is one band**: y 4586-4596, down x 4819: 109, 61, 37, 33, 48, 91 /
  70, 36, 25, 32, 64, 107 / 120, 96, 77, 61, 64, 97. One minimum (33 / 25 / 61 at y 4590-4592), under 100 over about
  10 px, in each of the three shots; no second line, no sliver and no field colour in it.
- **The centre**: x 4814-4824, y 4598-4610 (152-171/128-134/75-83: plain, poly on bare silicon, trap 24; chip 1
  127-149), straight below the tail and as wide.
- **The tail's two edge lines run on south without a break as the box's side lines** to y 4612 (west, x 4808-4812,
  from y 4584: 54-59, 43-48, 33-36, 28-33, 29-37, 35-42, 50, 60-70, 69-77; east, x 4828-4830: 56-64, 46, 29-33,
  21-25, 20, 21-22, 27-31, 33-41, 41-51). In chip 1's metal shot the west side below the band is two lines, x 4804
  (90-99) and x 4812 (38-55); the outer one begins at y 4586-4588 (beside the tail x 4804 reads 149-158).
- **The other sides.** South (faces field), down x 4819: 137, 93, 77, 87, 84, 89, 121 from y 4612 to y 4624 and
  field from y 4626 (151/150/88); chip 1 78, 51, 49, 53, 68, 90, 111; stripped shot 96, 72, 93, 107, 88, 95, 129 (two
  minima: a ring), 12-14 px from the centre's last row to the field's first. East: a line x 4828-4832 (41-51), a
  dark orange sliver x 4834-4836 (63-88), and the plate's orange poly from x 4838-4840 (156-172) on the rows
  y 4598-4610.
- **What shows the entry.**
  (a) **One line's worth between the tail and the centre, and no field.** A tail's free end in this column, the
  bottom of inverter A's tail (`px.py col 4829 3862 3896 2 metal,metal1,acid`), is one line over about 8 px (111, 68,
  44, 60, 106 / 74, 46, 51, 79, 115 / 137, 96, 59, 60, 97 at y 3878-3886) with field after it (161-165/139-144/83-88).
  Here the band is of that width and what follows it is the box's centre. An end of the tail, a field gap and an
  outline of the box's own would need more than the 14 px there are between the tail's last plain row (y 4584) and
  the centre's first (y 4598): this box's own frame on its field-facing south side takes 12-14 px by itself.
  (b) **A box that certainly lies on its diffusion reads the same on those sides.** The box on the pair's upper
  leg, 120 px south in the same open ground (`B 4815,4705:4850,4742`, poly from the east; the leg runs on south
  past it to the gate y 4752-4776, and its west lane x 4810-4816, 131-149, is seen beside the box): `mat.py
  metal|metal1|acid r 4804 4858 2 4686 4760 2`, down x 4832: node bright to y 4704, one band y 4708-4714 (94, 50,
  42, 75 / 61, 49, 67, 99 / 101, 57, 45, 60), centre y 4716-4730, one band y 4732-4740 (85, 57, 45, 44, 67 / 46, 35,
  49, 86 / 73, 63, 79, 86, 80), the leg again at y 4742-4746. One band of 8-10 px, minimum 42-45 / 35-49 / 45-63, on
  each side where the leg's diffusion meets the box; `na`'s north band is such a band (10 px, 33 / 25 / 61).
  (c) **The same build under thin metal W**: `tla`'s tie of `rcs_in2`'s load (`B 2684,5237:2708,5266`, firm; read
  again in `tla`'s run 9, piece `in2l`, which found the same two faint lines), which lies at -2124,+648 from this one (centres (2695,5252) and (4819,4604), bottom lines
  y 5264 and y 4616). There chip 1's clean shot is protected (`px.py col 2695 5221 5277 2 acid1b`; `mat.py acid1b r
  2676 2726 2 5217 5277 2`): tan down the tail (205/168/128) to y 5229, a saddle at y 5233-5235 (173/142/103,
  163/130/96), 176-181/143-151/113-123 at y 5237-5239, a second saddle at y 5241-5245 (156, 136/114/86, 156), the
  centre 204-209/169-177/125-128 at y 5249-5255, the bottom line at y 5263-5267 (50-64/36-49), and south of it the
  pink of field under W (191/125/128). From the tail to the centre the colour stays tan (red over green by 25-37;
  the pink has 62-70), and the two saddles read 136-173 where the box's real lines read 38-64 (its side lines
  x 2686 and x 2706, its bottom line). Feature for feature the master lies where the copy does, to 2 px: tail
  x 2690-2702 (here 4814-4826), side lines x 2686 and x 2706 (4810, 4830), saddles y 5233-5235 and y 5241-5245
  (4585-4587 and 4593-4597: the two edges of the copy's band), centre y 5247-5257 (4599-4609), bottom line
  y 5263-5267 (4615-4619), the plate's tab salmon at x 2712-2716, y 5245-5257 (4836-4840, 4597-4609). In both metal
  shots W is dark there over y 5235-5243 (32-49), as long as the copy's band.
- **A difference between master and copy, recorded and not explained.** In chip 2's stripped shot the master
  (under W's ghost) has two dark lines, y 5233 (59) and y 5243-5245 (84-86), with a bright band between (131-163 at
  y 5237-5241; `na_m_acid.png`, right panel), as the clean shot has its two saddles; the copy, in the open, has one
  dark band in that shot (minimum 61 at y 4592-4594) and in both metal shots. So under W the box's north side is
  line, band, line over 12-14 px, and in the open one band over the same rows. (At `la` the ring is resolved in the
  open as well.) The entry does not rest on which of the two it is: (a) holds for either.
- **Nothing else is in reach of the box**: field west (x 4800-4802, y 4590-4612: 137-158), south (from y 4626) and
  in the pocket east of the tail.
- Drawn: `D 4812,4555:4829,4611` (the tail from the leg down through the box; it was x 4814-4836), `B 4806,4587:
  4832,4618` (the frame: west outer line to east line, band to bottom line; it was 4810-4840 x 4588-4614). The
  plate's poly `P 4812,4590:4850,4612` stays.

**Not seen at either tie**: poly through the box's east line onto the centre (4-10 px of dark between the orange
and the plain centre; the standing of every buried contact in these photos). At `na` also: the diffusion itself
through the band (it rests on (a), (b) and (c)). At `pa` also: which part of the frame's north side the poly covers.
**Believed** from that: each box is the buried contact of its plate's poly onto its node. If a tie were not there
the plate would hang (at `pa` with the gate across the upper node's leg, which is the same poly), and nothing else
is in reach of either box.

**The equations after it** (`tools/unsure.py --equations`): `tl4_w4545` = NOR(`ck_out`, `rst_ck`, `tla_w3417`) is
FIRM (was DEPENDS with no reading without the uncertain items). `tl4_w4850` = NOT(`rst_a` OR (`tl4_w4545` AND
`tl4_w4545`) OR `tl4_w4686`) still DEPENDS, now only on `?P 4620,4908:4642,4924` (without it gate 5's poly is a net
of its own and the equation keeps its shape); `tl4_w4686` = NOT(`ck_out` AND `tl5_w3245` OR `tl4_w4850`) still
DEPENDS on the upper load's `?P 4850,4690:4900,4702`; `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`) on its own NOR's
tie (Not done).

### The NOR's tie and the strong inverter's tie, read at their own places (traced 2026-11-29, run 16; firm)

The pieces `nb` (the tie of the load of the NOR at y 4990-5170; output `tl4_w5068`) and `si` (the tie of the strong
inverter's load; output `c4l_l3`). Views: `r16_nb.png` (6x, four shots), `r16_si9.png` (9x, four shots),
`r16_si_tla9.png` (9x, four shots: `tla`'s copy of `si`), overlays `r16_ov_nb.png` (6x) and `r16_ov_si.png` (8x),
both chip-2 shots. Read from numbers, as runs 13-15: `cache/scratch/tla/mat.py LAYER r X0 X1 2 Y0 Y1 2` (one
channel, 3x3 means as `tools/px.py`) and `tools/px.py`. Three numbers a / b / c are red in chip 2's metal shot /
chip 1's metal shot / chip 2's stripped shot. Nothing lies over either box (open ground between RA and RB), and
chip 1's clean shot differs from the other three shots inside both (trap 28; `r16_nb.png`, `r16_si9.png`, lower
right panels) and is not used there; what it shows is written down at each piece (review round 17).

**Each has a copy under a thin metal in another package, firm there.** `tools/findcell.py` on each load's rectangle
(`4790 5040 4960 5150` and `4790 5290 4960 5410`, region 2100-6400 x 2500-6350, four orientations, metal shot and
clean shot; the hits are kept in `cache/scratch/tl4/r16_findcell.txt`):

- `nb`: 0.60 / 0.63 (metal / clean) at `-972,-650 mx=4875`, which is `tl3`'s tie `tn1` (`B 3926,4456:3955,4491`, firm
  since its run 17), mirrored in x; and 0.55 / 0.74 at `-967,-1570 rot=180`, `tl3`'s `tn2` (`B 3926,3475:3955,3512`,
  firm, in the open). Map to `tn1`: x_t = 8783 - x, y_t = y - 650.
- `si`: 0.68 / 0.67 at `-2125,-2254 mx=4875 rot=180`, which is `tla`'s tie of `sl_l3`'s load
  (`B 2685,3052:2710,3076`, firm since its run 8), mirrored in y. Map: x_t = x - 2125, y_t = 8440 - y (the tie's
  features; the load as a whole fits best 6 px off that). A third copy at 0.51 / 0.61, turned by 180 degrees, lies
  in `tl5`'s strip at about (5050,3072) and was not looked at.

**`nb`** (`mat.py metal|metal1|acid r 4790 4878 2 5078 5148 2`; `px.py row 5100 4792 4840 2 metal,metal1,acid`,
`row 5122 4792 4870 2`, `row 5130 4806 4840 2`, `col 4816 5104 5146 2`; `px.py pt 4820,5100 4836,5122 4806,5110`):

- **The tail** leaves the node's strip at x 4800-4810, where the strip's lower edge line (y 5086-5090, from x 4814
  east) is absent (165-177), and runs south to its bottom edge line at y 5138-5140: plain x 4800-4810
  (159-161/118-130/75-82: diffusion), west edge line x 4794-4796, east edge line x 4814 (56-59 / 53-58 / 59-62 on
  the rows y 5094-5104). It was drawn x 4799-4820; it is x 4798-4813 above the box's rows.
- **A pocket of field** (4818-4826, 5094-5106) lies between the tail and the plate: 129/138/67 and 115/133/67 in
  chip 2's metal shot at x 4822-4824, 131/138/69 in chip 1's, 136/137/66 and 133/151/78 in the stripped shot (green at
  least red; the tail beside it has red over green by 29-43 on its centre). The plate's west edge is the line
  x 4828-4830 (87-89), and the plate is orange from x 4834 (176/105/58). Red minus green falls from west to east
  across every light feature here (the tail on the row y 5100: 54, 43, 29, 11, -5), so a feature is classed on its
  centre.
- **The plate's lower band** is orange at y 5092-5104 (145-186), **one band** y 5106-5114 lies below it (down
  x 4836: 85, 59, 55, 45, 46, 79; minimum 45 / 40 / 59), then **the centre** x 4832-4846, y 5118-5127 (157/120/75;
  chip 1 142/119/56; stripped shot 152/109/76: plain, poly on bare silicon, trap 24). East of the centre a line
  x 4848-4852 (42 / 42 / 69), a reddish sliver x 4854-4856 (73-82 / 59-88 / 88-101), and the plate's east arm
  x 4858-4868 (149-165, orange) down to the plate's bottom line y 5130-5134. South of the centre the dark runs from
  y 5130 to y 5141 (51, 50, 44, 36, 45 / 34-42 / 54, 62, 62, 48, 44), with field from y 5144.
- **On the box's rows the tail is wider: a tongue toward the box.** Row y 5122: plain from x 4802 to x 4816 (170,
  174, 169, 167, 169, 167, 162, 149) and 127 at x 4818, with no dip where the tail's east edge line runs above.
  Down x 4816: the pocket's bottom edge at y 5108-5110 (47 / 37 / 58), plain y 5118-5132 (134-153), the bottom
  edge at y 5138-5140 (46 / 37 / 50). So the diffusion is 8 px wider on the rows y 5114-5136, which are the box's
  rows: its top edge runs on east as the box's top band, and the tail's bottom edge line runs on east under the
  box to x 4850 without a step.
- **Between the tongue and the centre, two weak lines 8 px apart**: x 4822 (74 / 61 / 91), a rise at x 4826
  (74 / 76 / 116), x 4830 (77 / 61 / 81), the centre from x 4834. The outer one reads 72-81 / 58-76 / 87-95 down
  the box's rows (y 5120-5132), where the tail's own east edge line beside the pocket reads 56-59 / 53-58 / 59-62
  and the box's east line 40-51 / 32-44 / 50-69. By run 14's lesson a weak line shows nothing by itself.
- **Chip 1's clean shot does not show the tongue** (review round 17; `mat.py acid1b r 4796 4850 2 5092 5140 4`,
  the same with `rg`). In it a heavy line runs down the tail's east side at x 4816-4818 on the box's rows too
  (36-55 at y 5116-5132), so the tail widens there by 3-4 px only, and east of the line lies a bright strip
  x 4822-4828 (137-186 at y 5120-5124, red over green by 44-57) where the other three shots have the two weak
  lines. It is not simply the other shots inverted. The reviewer found the same pattern at `tl3`'s `tn2`, in the
  open (in `nb`'s coordinates a line 41-62 at x 4818-4820 and bright 119-176 at x 4824-4828), and chip 1's metal
  shot agrees with chip 2's (the tail plain to x 4816, 137-145; the zone 61-78), so it is what that shot does in
  the open and not a difference between the chips. The bright strip is not field of the pocket's kind: the pocket
  reads 80-92 in that shot (x 4822-4826, y 5100-5104) with red minus green -15 to +20. So (a) below holds in three
  shots and not in the clean shot.
- **What shows the entry.**
  (a) **The tongue**: the node's diffusion itself comes to the ring's outer line on exactly the box's rows, and
  no line as heavy as an edge lies between the tail and the centre on any of them (row y 5130, below the centre:
  81 / 76-90 / 95-111 at x 4822-4824, a rise at x 4826, the box's corner from x 4830). In both metal shots and
  chip 2's stripped shot; not in chip 1's clean shot (the bullet above).
  (b) **The inverters' ties** (run 13, firm), the same side of the same kind of box: at `ta` the zone between tail
  and centre reads 79 / 78 / 100 and 76 / 62 / 76 with a rise of 82 / 89 / 118 between. `nb`'s is these, number for
  number.
  (c) **`tl3`'s `tn2`**, the same build in the open (`TRACE=tl3 px.py row 3499 3930 3974 2`): between its centre
  (to x 3948) and its tail (from x 3964) one dark band, 44-63 / 28-61 / 56-96 at x 3952-3960. `nb`'s side is
  lighter than that one, which `tl3` draws firm.
  (d) **`tl3`'s `tn1`, the same build under a thin metal** (x 3948-3962, over the ring's side toward the tail and
  the centre's edge; `mat.py acid1b r|rg 3930 3990 2 4440 4496 2`). Chip 1's clean shot is protected there. On the
  row y 4470: the centre 163-195 (x 3938-3946), one line x 3950-3952 (140, 117: 0.6 of the centre), a floor
  x 3954-3958 (138, 174, 182), a shallow dip x 3960-3962 (156, 143), the tail x 3964-3970 (162-195); red over green
  by 17-43 all the way (tan: no pink of field, no green). The box's real lines read 45-67 there (the band between
  bar and centre, y 4458-4462). Feature for feature the copy lies where `nb` does, to 2 px: the centre 3937-3951 x
  4468-4477 (from `nb`'s 4832-4846 x 5118-5127; `tl3` has 3937-3949 x 4467-4477), the field cell 3957-3965 x
  4444-4456 (`tl3`: 3957-3965 x 4442-4457), the band y 4456-4464 (4456-4466), the tail 3971-3985 (3970-3984) and
  wider on the box's rows from x 3963 (`tl3`: from x 3964), the two weak lines and the rise at x 3953, 3961 and
  3957 (`tl3`'s line 3950-3954, dip 3961-3963, floor 3955-3960).
- **Nothing else is in reach of the box**: field south (from y 5144; (4870,5146): 163/137/84) and in the pocket.
- Drawn: `D 4798,5084:4813,5138` (the tail), `D 4808,5115:4842,5137` (the tongue, on east under the centre),
  `B 4822,5106:4854,5137` (the frame: outer west line to east line, top band to the bottom edge). The plate
  `P 4832,5032:4873,5132` stays as one rectangle over the box (its lower band, the centre and its east arm are one
  poly; the box's east line and sliver inside it are not drawn apart).

**`si`** (`mat.py metal|metal1|acid r 4796 4880 2 5340 5410 2`; `px.py col 4800 5340 5402 2 metal,metal1,acid`, the
same down x 4856 and x 4818; `px.py row 5374 4800 4856 2`; `px.py pt 4818,5355 4800,5358 4856,5362 4818,5374
4823,5376 4842,5373 4800,5388 4860,5392 4820,5398`):

- **The node's strip** has its top edge line at y 5348-5350 (41-58 from x 4810 to x 4848). West of the box (down
  x 4800) it is plain from y 5350 to y 5364 (166-171/135-137/78-83: diffusion), its lower edge bottoms at y 5372
  (37 / 50 / 50), and field follows from y 5378 (156/152/84; stripped shot 148/165/95). East (down x 4856) it is plain
  y 5352-5366 (164-170/128-135/80-90), its lower edge bottoms at y 5376 (44 / 61 / 49) and merges there with the
  foot's top edge (y 5380-5382); the foot is orange y 5388-5398 (160-163/112-119/54-61), bottom edge y 5402.
- **The box hangs on the strip's south side** (x 4806-4834, y 5360-5388). Down x 4818: the strip's top edge
  (42-45), 8 px of strip (y 5352-5358; 121-130 / 107-120 / 124-133 at y 5354-5356; 4-6 px of it in chip 1's metal
  shot, and none in chip 1's clean shot, which is dark, 65-83, from y 5348 to y 5358 and bright, 119-171, on the
  band's rows y 5360-5366: `px.py col 4818 5344 5372 2 acid1b`, review round 17), **one band** y 5360-5366 (64, 42, 41, 54 /
  36, 34, 46, 83 / 69, 71, 60, 58), **the centre** y 5368-5381 (159-168 / 141-146 / 155-163; x 4812-4826, its west
  part 162/128/78, its east part 140/142/76: plain), a south band y 5384-5388 (86, 57, 55 / 54, 60, 67 / 114, 97, 97),
  a dim sliver y 5390-5392 (76-80), a faint line y 5394 (67 / - / 73), a light band y 5396-5400 (118/91/52 at
  (4820,5398) in chip 2's metal shot), and the outline y 5402-5406. West line x 4806-4810 (35-51 on the row y 5374) with
  field beyond below the strip ((4800,5388): 148/147/79); east line x 4830-4834 (44-59).
- **East of the box a pocket of field** (4838-4846, 5370-5376; 136-144 on the row y 5374) between the strip's lower
  edge, which lies at y 5366-5368 right beside the box (down x 4840: 58, 49) and descends to y 5374-5376 by x 4850,
  and the foot's top edge (y 5380-5382). It is too small to class by colour (130/118/71; stripped shot 124/106/72).
- **The foot** is orange at y 5386-5398 from x 4838 east. West of x 4836 only its lower rows, y 5396-5400, stay
  light, on to x 4812 (84-133 on the row y 5398), under the box's south band. **Their colour does not decide**
  (review round 17): chip 2's metal shot has 118/91/52 at (4820,5398), but chip 1's has 98/91/53 there and 76/74/31
  at (4826,5398), red about equal to green, where the foot reads 168/79/44 at (4850,5392). What shows the poly west
  of x 4836 is its outline: the foot's bottom edge line (59-72 on the row y 5404 in chip 2's metal shot) runs
  unbroken west to x 4812 and turns north there into the box's west line x 4806-4810 (the reviewer's `review-17/
  si_q7.png`, `si_sw.png`).
- **What shows the entry.**
  (a) **One band of a single line's width between the strip and the centre.** The strip's last plain row above
  the box is y 5356-5358 and the centre's first y 5368-5370, 10-12 px apart, and what lies between is one band
  with one minimum (41 / 34 / 58), under 100 over about 10 px, in each of the three shots. A lower edge of the
  strip, a gap of field and an outline of the box's own do not fit there: the strip's own lower edge beside the
  box is one line of 8 px (down x 4800: 101, 58, 37, 63, 114) with field after it.
  (b) **On the west the band lies inside the strip's rows**: the strip's lower edge is at y 5372 west of the box,
  6-12 px south of the band, and the centre's rows y 5368-5372 are rows of the strip there. On the east this is
  not so: right beside the box the strip's lower edge is in line with the band (y 5366-5368), so the flank test
  of run 14 holds on one side only.
  (c) **A box that certainly lies on its diffusion** has such a band where the two meet: the box on the pair's
  upper leg (`B 4815,4705:4850,4742`; run 15's control), one band of 8-10 px on each side where the leg meets it,
  minimum 42-45 / 35-49 / 45-63.
  (d) **`tla`'s copy under thin metal W** (`mat.py acid1b r|rg 2672 2730 2 3040 3104 2`, `mat.py acid r` the same;
  `r16_si_tla9.png`). Chip 1's clean shot is protected there. Down x 2696: the band's poly 208-220 (y 3044-3048),
  the box's top band 81-109 (y 3052-3058), the centre 175-201 (y 3062-3070), one saddle 135-139 (y 3074-3076), the
  strip 171-201 (y 3078-3084); red over green by 14-41 from the centre to the strip (tan), where the box's side
  lines read 57-75 (x 2686, x 2708-2710) and the strip's edge on the flanks 19-65 (x 2672-2680, y 3070-3074). In
  chip 2's stripped shot there: the centre 143-189, one line at y 3076 (126, 99, 131), the strip 169-196. Feature
  for feature the copy lies where `si` does, to 2-4 px (y_t = 8440 - y): a line at y 3090 in the stripped shot (95; from `si`'s strip's
  top edge, 5348-5350), the strip y 3078-3088 (5352-5358), the saddle y 3074-3076 (the band 5360-5366), the centre
  y 3062-3072 (5368-5381), the top band y 3052-3058 (the south band 5384-5388), side lines x 2686 and x 2708-2710
  (4806-4810 and 4830-4834).
- **A difference between that copy and this one, recorded and not explained** (as at `na`, run 15): under W the
  junction between centre and strip is a saddle of about 4 px (135-139 in the clean shot, 99 in the stripped
  shot), and here, in the open, a dark band of 10 px (41 / 34 / 58) over the same rows. The entry rests on (a),
  which holds for either.
- **Nothing else is in reach of the box**: field west below the strip and in the pocket east; the foot south.
- Drawn: `P 4812,5383:4840,5401` (the foot on west under the box's south band), `P 4812,5366:4830,5388` (and north
  onto the centre), `D 4812,5358:4828,5381` (the strip south into the box), `B 4806,5359:4834,5389`. The strip's
  rectangle `D 4800,5348:4860,5375` stays (it is drawn over the pocket and to y 5375 above the box, where the
  strip is narrower: geometry of the fifth run, no item lies in the difference).

**Not seen at either tie**: poly through the band between the plate's poly and the centre (`nb`: the band
y 5106-5114; `si`: the south band y 5384-5388, with the foot's poly seen only in its lower rows beside it): the
standing of every buried contact in these photos. At `nb` also: the diffusion itself across the two weak lines
(it rests on the tongue, the inverters' ties, and `tl3`'s two copies). At `si` also: the diffusion itself through
the north band (it rests on (a), (c) and `tla`'s copy). **Believed** from that: each box is the buried contact of
its plate onto its node. If a tie were not there the plate would hang, and nothing else is in reach of either
box.

**The equations after it** (`tools/unsure.py --equations`): `c4l_l3` = NOT `tl4_w4243` is FIRM (was DEPENDS with no
reading without the uncertain items). `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`) still DEPENDS, now only on
`?P 4620,4908:4642,4924` (without it gate 1's poly is a net of its own and the equation keeps its shape:
NOR(that poly, `tl4_w4850`)); that item is the join of the pair's gate 5 under a pad's outline (Not done).

### The second latch's three ties, read at their own places (traced 2026-11-29, run 17; firm)

The pieces `sa` (the data inverter's tie; output `tl4_w3245`), `sb` (the upper node's; `tl4_w3390`) and `sc` (the
lower node's; `tl4_w3178`). Views: `r17_all_ma.png`, `r17_all_1b.png` (4.5x, four shots, 4785-4915 x 3300-3565),
overlays `r17_ov_ab.png` (6x) and `r17_ov_c.png` (7x), both chip-2 shots. Read from numbers, as runs 13-16:
`cache/scratch/tla/mat.py LAYER r|g|rg X0 X1 2 Y0 Y1 2` and `tools/px.py`. Three numbers a / b / c are red in chip
2's metal shot / chip 1's metal shot / chip 2's stripped shot. All three boxes are in the open (the two nodes'
boxes west of the thin metal x 4851-4881, which lies over their plates); chip 1's clean shot inside them reads
as it does at `nb` (run 16) and is not used there.

**The copies** (`tools/findcell.py` on the three loads' rectangles, `4790 3225 4960 3365`, `4790 3375 4960 3470`,
`4790 3490 4960 3575`, region 2100-6400 x 2500-6350, four orientations; kept in `cache/scratch/tl4/r17_findcell.txt`.
The sixth pass, the lower load in the clean shot, was stopped by a time limit and not repeated):

- `sa`: 0.61 (clean shot) at `-2125,958`, which is `tl1`'s inverter tie (`B 2712,4291:2748,4318`, firm since its
  run 9; itself a copy of `tla`'s inverter tie, box (2712-2748, 3250-3277)), not mirrored. Map: x_t = x - 2125,
  y_t = y + 958. In this strip the same build is `ta`, `tb` (run 13) and `nb` (run 16).
- `sb`: 0.60 / 0.75 (metal / clean) at `-2013,782 mx=4875` / `-2005,780 mx=4875`, which is `tla`'s tie of
  `rcs_n4200`'s load (`B 2900,4168:2940,4197`, firm since its run 7), mirrored in x, with the thin metal x 2914
  over the box (`tla`'s `?M 2914,4165 y4208`). Map: x_t = 7737 - x, y_t = y + 782.
- `sc`: the build of `tl1_ub`'s tie: `lb` of this strip (run 14, firm) lies 664 px south, feature for feature to
  2 px, and `tl3`'s copy (`B 3708,3486:3737,3521`, firm) at `-1085,-32` (0.61 in the metal shot).
- The other hits (`tl3`'s boxes (3722-3747, 3371-3407), (3723-3748, 4977-5013), (3716-3747, 4178-4210)) are ties of
  other builds beside plates of the same shape, and are not used.

**`sa`** (`mat.py metal r|rg`, `acid r 4814 4876 2 3306 3364 2`; `px.py row 3346 4816 4872 2 metal,metal1,acid,acid1b`,
`col 4852 3316 3362 2`, `col 4826 3300 3362 3`; `px.py pt 4826,3334 4826,3308 4854,3322 4800,3300 4840,3370`;
`mat.py acid rg 4862 4912 3 3324 3372 3`):

- **The tail** leaves the node's patch (plain to y 3312) southwards: plain x 4822-4832 down to y 3350, west edge
  line x 4818-4820 (65-68), east edge line x 4836-4840 (29-60 on the rows y 3322-3338), bottom edge y 3354-3358
  (36-49). It is diffusion, not poly (trap 28: in the clean shot it is a dark bar with green rims): chip 2's metal
  shot has 162/120/80 at (4826,3334) (the patch 168/132/82, the plate 185/120/69, the gate poly 158/133/60: blue
  77-84 against 60-69), chip 1's 138/97/72 (the patch 145/111/84, the plate 163/72/33).
- **The box hangs under the west part of the plate's lower band.** The plate is orange to y 3328 at x 4848-4864;
  **one band** y 3331-3342 follows (down x 4852: 76, 57, 52, 46, 51, 85 / 46, 42, 41, 38, 51, 73 / 78, 66, 65, 54,
  62, 95; minimum 46 / 38 / 54; `nb`'s: 85, 59, 55, 45, 46, 79), then **the centre** x 4850-4858, y 3344-3352
  (157-167 / 134-145 / 147-158; 160/118/82: plain, poly on bare silicon, trap 24). East line x 4864-4868 (57-69 /
  50-59 / 46-57), with field beyond (stripped shot red minus green -13 to +7 at x 4880-4898; a reddish fringe of
  6 px at x 4871-4876 beside the line, as `nb`'s sliver). Bottom line y 3354-3358 (82-84 / 66-68 / 80-94 under the
  centre), one line with the tail's bottom edge; field south ((4840,3370): 147/147/78).
- Between the tail's east edge line and the plate's lower band, on the rows y 3320-3330, a pocket x 4840-4846
  (49-99), as at `nb`.
- **On the box's rows the tail's heavy east edge line is missing: a tongue toward the box.** Row y 3346: the tail
  163-174 / 152-161 / 155-171 (x 4826-4830), an outer weak line x 4836-4838 (77-89 / 70-74 / 102-104), a rise
  x 4840-4842 (78-81 / 87-88 / 110-120), an inner weak line x 4844-4846 (79-84 / 63-64 / 81-85), the centre from
  x 4850. The tail's east edge line above the box's rows reads 29-46 in chip 2's metal shot and 38-49 in its
  stripped shot (y 3334, x 4838-4840), where the rows y 3344-3350 read 95-121 there. **Not "absent"** (review
  round 18): the two lines that remain are about as dark as the tail's own west edge, against field, on the same
  row (x 4818-4820: 68-71 / 60-68 / 84-98); what is missing is the heavy line. The inner one continues the plate's
  west edge (x 4844-4846).
- **What shows the entry.**
  (a) **The inverters' ties** (run 13, firm) and `nb` (run 16, firm), the same side of the same build: `ta`'s zone
  between tail and centre reads 79 / 78 / 100 and 76 / 62 / 76 with a rise of 82 / 89 / 118 between; `nb`'s 74 /
  61 / 91, 74 / 76 / 116, 77 / 61 / 81. `sa`'s is these, number for number.
  (b) **`tl1`'s copy with its tail under thin metal W** (x 2689-2703; `TRACE=tl1 px.py row 4304 2691 2747 2
  acid1b,acid,metal`). Chip 1's clean shot is protected over the tail and its east edge (the margin reaches about
  x 2713). On the row y 4304 (this piece's y 3346): the tail's west edge 94-98 (x 2693-2695), the tail 141-204
  (x 2697-2709; 198/158/114, tan), **one saddle at x 2711 (150, three quarters of the tail)** where the tail's east
  edge line would be, and tan again x 2713-2719 (159-187; 187/161/121) to the centre's west edge. The stretch
  x 2713-2719 lies at the margin's edge or beyond it, and the same columns are bright in that shot here in the
  open too (next bullet); what the protected shot adds is the tail's east side: no edge line there on the box's
  rows. Down x 2711 that shot reads 150-157 on the box's rows (y 4300-4304) against 110-138 on the rows above
  (y 4276-4296 at 4 px steps, `TRACE=tl1 px.py col 2711 4276 4310 4 acid1b`; the reviewer of round 18 had 74-138
  there): the difference is modest in this sampling. From x 2723 that shot has the centre dark (71-120), as it
  has here.
- **Chip 1's clean shot here** (row y 3346): a heavy line at x 4830-4834 (52-84) down the tail's east side on the
  box's rows too, a bright strip x 4836-4844 (117-188) where the other three shots have the two weak lines, and
  the centre dark (60-106). That is `nb`'s pattern (review round 17), which `tl3`'s `tn2` has in the open as well;
  so (a) holds in three shots and not in that one.
- **Nothing else is in reach of the box**: field east and south, the pocket north-west.
- Drawn: `D 4821,3310:4835,3355` (the tail), `D 4829,3342:4860,3354` (the tongue, on east under the centre),
  `P 4847,3324:4862,3353` (the plate's lower band down into the box), `B 4835,3331:4868,3359` (the frame: outer
  west line to east line, the band to the bottom line).

**`sb`** (`mat.py metal r|rg`, `acid r 4794 4852 2 3378 3432 2`; `px.py col 4810 3384 3432 2 metal,metal1,acid,acid1b`,
`row 3402 4794 4850 2`, `row 3421 4790 4850 3 metal,metal1,acid`; `mat.py acid1b r|g`, `metal1 r 4826 4872 2 3382
3418 3`):

- **The box** (x 4800-4826, y 3388-3415): top band y 3388-3396 (down x 4810: 75, 46, 38, 32, 52 / 58, 49, 52, 53,
  57 / 61, 50, 42, 40, 68), with field north; **the centre** x 4806-4814, y 3399-3407 (154-167 / 104-122 /
  153-162; plain); a weak west line x 4800-4804 (69-89 / 48-69 / 78-91) with field west of it.
- **The plate's arm** comes from the east: orange x 4830-4844, y 3394-3408 (129-171 / 124-169 / 123-160; chip 2
  165/108/58, chip 1 151/88/50), its edge lines at y 3388-3392 and y 3410-3414. Between the centre and the arm, on
  the row y 3402: **one line** x 4820-4824 (65, 50, 70 / 50, 49, 62 / 82, 63, 77) and a shoulder x 4826-4828
  (89-99 / 69-85 / 98-101): under 100 for about 10 px.
- **The arm is one poly with the plate.** Its orange runs to x 4844 (126/114/49 in chip 2's metal shot), and the
  dark at x 4848-4852 in both metal shots is the edge of the thin metal x 4851-4881 (it is there on every row,
  y 3382-3406). Chip 1's clean shot, protected from about x 4844, has no outline across the arm's rows: green on
  the rows y 3397-3403 reads 54-109 on the arm in the open, 94 at x 4844, then 118-127, 143-155, 153-169 (salmon),
  where the arm's own bottom outline reads 28-48 (row y 3406, x 4826-4838). **Chip 2's stripped shot does have a
  line there** (review round 18): 71-98 at x 4844-4848 on the arm's rows, against 130-149 on the arm and 144-200 on
  the plate (`mat.py acid r 4836 4858 2 3396 3406 5`). It is the ghost of the thin metal's edge, not the arm's
  end: the same line reads 49-62 over field beside the plate (y 3466-3487) and 68-78 where the lower plate's row,
  drawn firm in the sixth run, joins its plate (y 3499-3505).
- **South of the centre**, down x 4810: the box's south band y 3410-3414 (96, 61, 66 / 56, 58, 77 / 99, 73, 71),
  **a light patch** y 3416-3420, x 4804-4816 (100, 119, 99 / 75, 61, 67 / 110, 152, 151: in the stripped shot as
  light as the node's band, 152-163; chip 1's metal shot shows only a rise of 75-77 between dips of 56 and 61), a
  weak line (75 at y 3422 / 61 at y 3418 / 89 at y 3424), and the node's band, plain from y 3428 (160-170 / 162-163 / 152-163).
- **The band's top edge line is weak under the box and heavy on both sides of it.** Row y 3421: 32-45 / 38-53 /
  34-47 at x 4790-4799; 67-84 / 65-81 / 107-134 at x 4805-4817; 21-43 / 31-51 / 26-77 at x 4823-4850. The weak
  stretch is the centre's columns.
- **What shows the entry.**
  (a) **The neck**: the band's edge line gives way on exactly the centre's columns, and between the band and the
  box's south band lies a patch as light as the band in chip 2's stripped shot; one band of a single line's width
  (y 3410-3414) is all that lies between the patch and the centre.
  (b) **`tla`'s copy under the thin metal x 2914** (`TRACE=tla px.py col 2927 4166 4214 2 acid1b,acid,metal`; the
  metal's protected margin reaches x 2931). Down x 2927 (this piece's x 4810) chip 1's clean shot reads: the box's
  top band 75-114 (y 4168-4174), the interior 151-202 (y 4176-4188; 200/164/127, tan), a dip of 138-154
  (y 4190-4192: two thirds of the interior), tan again 184-199 (y 4194-4200; 199/161/125), a dip of 144-146
  (y 4202-4204), the strip 167-189 (from y 4206). Tan from the interior to the strip, with two mild dips where
  this piece has its south band and its weak line, 2-4 px from where the map puts them (y 3410-3414 and
  y 3422-3424 give y 4192-4196 and y 4204-4206). `tla`'s notes read it so (its run 7 and review round 9).
- **Chip 1's clean shot here**, in the open: the centre dim (69-86 at y 3398-3404) and a bright blob over the
  south band, the patch and down to y 3420 (122-167; 167/123/81), with the band's top edge heavy under it (61-65
  at y 3424-3426). `nb`'s pattern again: the neck's zone is bright in that shot.
- **Nothing else is in reach of the box**: field north and west; east only the arm; between the arm's bottom edge
  and the band's top edge east of the box a gap of field 4-6 px high (x 4828-4838, y 3414-3418: 60-85).
- Drawn: `D 4804,3397:4817,3427` (the neck, from the band up under the centre), `P 4804,3395:4852,3408` (the arm,
  from the plate west onto the centre), `B 4800,3388:4826,3415`.

**`sc`** (`mat.py metal r|rg`, `metal1 r`, `acid r 4790 4852 2 3500 3564 2`; `px.py row 3534 4794 4850 2
metal,metal1,acid,acid1b`; `px.py pt 4810,3548 4816,3548 4810,3560`):

- **The foot** of the vertical poly (`P 4793,3449:4825,3515`, firm) is orange at x 4802-4826 down to y 3510-3512
  (150-172, red over green by 40-60); the row east to the plate leaves it at y 3492-3515.
- **The box** (x 4797-4828, y 3516-3545) lies under the foot: **one band** y 3514-3526 (down x 4808: 144, 101, 57,
  47, 43, 37, 58 / 126, 70, 50, 58, 55, 43, 50, 74 / 146, 107, 62, 49, 45, 38, 56), **the centre** x 4804-4816,
  y 3528-3538 (149-159 / 122-152 / 136-153; plain), a west line x 4796-4800 (56-89; 8 px) with field west. East
  of the box (x 4830-4836) the same rows hold two lines, the row's bottom edge at y 3514 (65-72) and the patch's
  top edge at y 3522-3524 (34-40), with a rise of 82-90 between: the patch's top edge is in line with the lower
  part of the box's top band.
- **East, on the row y 3534**: one band x 4820-4826 (48, 42, 54, 61 / 31, 29, 39, 62 / 66, 52, 62, 73), a shoulder
  at x 4828 (80 / 98 / 77), and **the node's patch** x 4830-4840 (121-168 / 136-160 / 100-159; plain), 14 px from
  the centre's last plain column, with its own east edge at x 4842-4846. The band is under 100 for 10-11 px; the
  box's west line, which faces field, for 8.
- **South**, down x 4808: the box's south band y 3540-3544 (61-65 / 70-74 / 55-61), a sliver y 3546-3550 (103-119 /
  91-116 / 133-146), a second line y 3552 (75-80 / 63-73 / 89-93), and **the node's bar** from y 3556 (160-170),
  which spans x 4798-4834 there. The patch east of the box runs south into the bar without a line (down x 4830-4832:
  132-160 from y 3528 to y 3564).
- **The box's west line runs on south** (x 4796-4798, 32-63 from y 3518 to y 3554) into the bar's top edge, which
  turns west there (y 3556-3558 at x 4790-4796).
- **What shows the entry: where the node's diffusion lies** (run 14's test). The node's diffusion is against the
  box on two sides, the patch on the east and the bar on the south, and its outline is the box's own west line and
  top band continued: the box fills the north-west corner of the node's diffusion. The east band is of a single
  outline's width with no room for field and a second edge (as `tl3` reads its copy), and `lb`'s east side, 664 px
  south, is the same number for number (a line 47-55 / 31-34 / 62-67, a sliver, a shoulder 75 / 99 / 113, the
  strip 12 px from the centre). At `lb` the diffusion lies on one side only; `tl1`'s master of that tie, under
  thin metal W, has chip 1's protected clean shot tan from the interior to the strip (run 14).
- The sliver between the box's south band and the second line (22 x 5 px; 109/88/59, 76/76/58, 130/96/76) is part
  of the ring (a line, a sliver, a second line: run 14) and is not classed; `D 4800,3520:4843,3640`, drawn in the
  sixth run, covers it. Nothing rests on it.
- **Nothing else is in reach of the box**: field west; the foot north; the node's own diffusion east and south.
- Drawn: `P 4802,3510:4818,3540` (the foot on south into the box), `B 4797,3516:4828,3545`; the diffusion under
  the box is the patch's rectangle.

**Not seen at any of the three**: poly through the band between the plate's poly and the centre (`sa`: the band
y 3331-3342; `sb`: the line x 4820-4824; `sc`: the band y 3514-3526): the standing of every buried contact in
these photos. At `sa` also: the diffusion itself across the two weak lines (it rests on `ta`, `nb` and `tl1`'s
copy). At `sb` also: the diffusion itself through the south band (it rests on the neck and on `tla`'s copy).
**Believed** from that: each box is the buried contact of its plate onto its node. If a tie were not there the
plate would hang, and in this latch the plates carry the signals on (Ambiguity 6); nothing else is in reach of
any of the three boxes.

**The equations after it** (`tools/unsure.py --equations`): `tl4_w3245` = NOT `tl3_e4243`, `tl4_w3390` =
NOT(`rst_a` OR `tl3_e4243` AND `clk_lc` OR `tl4_w3178`) and `tl4_w3178` = NOT(`tl4_w3245` AND `clk_lc` OR
`tl4_w3390`) are FIRM (each was DEPENDS with no reading without the uncertain items).

### The pair's two joins, read at their own places (traced 2026-11-29, run 18; firm)

The pieces `ja` (the upper load's plate to the pad below it, `P 4850,4690:4900,4702`; `tl4_w4686`'s load tie
goes through it) and `jb` (gate 5's column to gate 4's pad, `P 4620,4908:4642,4924`; it puts `tl4_w4545` on gate
5 of the pair and on gate 1 of the NOR below). Both were `?P` since run 4, "hidden by the pad's outline". Views:
`r18_ja.png`, `r18_jb.png` (6x, four shots, 4826-4926 x 4640-4750 and 4586-4686 x 4864-4974), overlay
`r18_ov.png` (1.9x). Read from numbers (`tools/px.py`); three numbers a/b/c are red/green/blue of one shot. The
survey with every command is `cache/scratch/tl4/survey.md`, "run 18".

**`ja`: one poly from y 4648 to y 4737.** The plate (x 4848-4900) lies over the load strip (y 4668-4690) and the
pad's poly (x 4850-4900, y 4700-4737) in the pocket of field south of the strip, between the node's leg (east
edge x 4848) and the VCC box (west edge x 4905). The strip's south edge therefore exists only under the poly.

- East of the metal pad's ring the pad's poly is in the open in both metal shots. `px.py col 4892 4640 4752 2
  all`, chip 2's metal shot: plain field (166/150/87, y 4640); the plate's top edge (min 68/46/29, y 4646-4650);
  plate over field (157-169/122-127/54-65); **line N** y 4660-4668 (min 41/28/10 at y 4664); plate over the
  channel (141-181/121-148/51-66, y 4670-4688); **line S** y 4690-4696 (min 40/31/11 at y 4694; 104 at y 4690 and
  100 at y 4698); then orange poly without a break (132-169/102-119/45-58) to y 4728; the pad's bottom edge
  (64/40/26, y 4732-4734); plain field (131-161/122-137/73-78). Chip 1's metal shot: line N 45/21/25, line S
  43/17/12, orange between (111-165/74-88) and south of line S (117-155/66-92/21-55) to y 4726, the pad's bottom
  edge 70/47/32. The same down x 4888 and x 4896 (line S min 40/32/11 and 36/33/6 in chip 2, 40/19/19 and
  36/19/14 in chip 1; chip 1 orange directly south of it, 158/113/47, 167/119/53).
- **Line S is line N again**: the same depth, the same 8 px, and the same flanks in chip 2 (reddish on the north
  side, 124/76/23 and 104/64/12; green not under red on the south side, 47/51/22, 93/101/50 and 61/63/31,
  100/97/47). Line N is the strip's north edge under the plate; line S is its south edge under the same poly. A
  poly's own edge against field is lighter in both chips (the plate's top 68 / 87, the pad's bottom 64 / 70).
- `px.py row 4693 4836 4914 3 all`: line S is dark from x 4845 to x 4902 in both metal shots, from the leg to the
  VCC box, a little beyond the poly on each side.
- Through the metal pad (`col 4862`, `col 4878`) the metal shots have line S (45/31/5, 43/35/7), a lighter band
  y 4698-4700 (97-127/75-110) and then the ring; the band runs east into the pad's open part at x 4887-4899 with
  no line between (`r18_ja.png`). Chip 2's stripped shot has one dark stretch y 4692-4706 there (line S merged
  with the pad box's top outline), red over green by 14-44 down to y 4700 and near zero on the box's own outline
  (y 4702-4706; dark outlines read so, trap 34: no evidence either way); chip 1's clean shot has line S
  (73/51/37, y 4690-4696) and then red into salmon (137/57/64, 173/88/87, 201/121/103): the protected pad. Down
  x 4892 the clean shot is open-poly red-brown from the plate through y 4688-4702 (92-106/39-60/35-52) into the
  pad's salmon (from y 4706), with no khaki or green between, against khaki-green field north of the plate.
- **Control, a diffusion edge under one poly**: the lower load's plate (`P 4845,4820:4900,4878`, strip y 4850-4875),
  `px.py col 4890 4812 4886 2 all`: the strip's north edge under the plate is one line, min 30/16/7 (chip 2) and
  52/21/21 (chip 1) at y 4848-4850, with orange on both sides (137-146/75-91 north, 130-152/74-84 south).
- **Control, a real gap between two polys** (the smallest drawn nearby: the closed stub, to y 4692, and gate 1's
  row, from y 4708; `px.py col 4664 4680 4722 2 all`): poly to y 4684, an edge line (68-93, y 4688-4692), **plain
  ground** (126-157/143-157/69-81 in chip 2's metal shot, 112-138/103-128 in chip 1's, green over red
  106-159/116-164 in chip 2's stripped shot; y 4694-4702), a second edge line (59-74, y 4706-4710), poly from
  y 4714: 28 px from poly to poly. Line S is one line of 8 px with no plain ground on either side of it.
- **The copies** (`tools/findcell.py 4800 4640 4960 4745 --layer metal`, whole die; kept in
  `cache/scratch/tl4/r18_findcell.txt`): 0.80 at `2562,12753` (`bl0`: `P 7408,17403:7462,17490`, "load plate and,
  in one poly, the pad south of it"), 0.78 at `3298,1577` mirrored in y (`tc2`: `P 8150,6230:8197,6301`), 0.76,
  0.75 and 0.73 at `23,4028`, `23,4809`, `23,5590` mirrored in y (`lc2`'s flip-flop cell and its copies in `lc3`).
  In each the full extraction has the plate, the junction and the pad on one net through firm items
  (`cache/scratch/tl4/r18_items.py`). The same column through two of them reads as here: `px.py col 7454 17407
  17467 2 all` (`bl0`'s) line S min 47/46/10 and 39/26/10 with orange on both sides; `px.py col 8190 6248 6306 2
  all` (`tc2`'s, the pad north of the plate) 39/46/9 and 51/33/30. They are the same build in the same light, so
  they show that the build recurs and how four other packages read it, not a further view of the join.
- The plate has nothing else on it: plain field north (`px.py row 4641 4840 4912 6 metal,acid`), its east edge
  at x 4900-4904 before the VCC box (`px.py row 4678 4894 4912 2 metal,metal1`).

**`jb`: the column is the pad's own poly going on south.** The pad's poly (x 4610-4648, y 4878-4912) carries the
contact (4623,4893) of the metal x 4626 from the north; the column (x 4620-4642) runs south from under it to the
row y 5011-5033, gate 1 of the NOR below.

- `px.py col 4626 4868 4950 2 all`, `col 4634`, `col 4622 4898 4932`, `col 4638`. Chip 2's metal shot: the bright
  centre y 4890-4898, the ring's south side y 4902-4914 (min 36-62), then orange poly from y 4916 (127/89/49,
  147/109/55, 159-172/107-120/52-62 on to y 4950). Chip 1's metal shot: the ring y 4902-4912, orange
  (103-161/64-98) from y 4914. Chip 2's stripped shot: the pad's pale interior (182-215/141-167) to y 4910, **one
  line y 4912-4920** (min 69/22/21 at x 4626, 71/53/29 at x 4634, 51/14/17 at x 4622, 56/39/28 at x 4638; red over
  green), the orange column (146-180/100-121) from y 4922. Chip 1's clean shot: **salmon straight through
  y 4902-4916** (203-218/149-162/97-111 at x 4626, 196-239/160-180 at x 4634), then **a dip across the whole
  column** at y 4922-4926 (71/71/55 at x 4624, 81/51/33 at x 4628, 99/58/42 at x 4630, 102/52/39 at x 4632,
  107/58/48 at x 4636; at x 4638-4640 it lies at y 4932-4934, 98/49/35 and 92/52/32), red over green everywhere
  but on the west rim, then open-poly red-brown (120-178/57-102) from y 4928-4936. (Run 18 first wrote "at
  x 4626 only", from three columns; review round 19 measured the rest, confirmed.)
- **Each shot's line lies where the other shots have poly.** Chip 2's stripped shot has its line at y 4912-4920,
  where chip 2's own metal shot has the ring's outer edge (y 4914) and orange poly from y 4916 and chip 1's clean
  shot is salmon: it is the ghost of the pad metal's edge. The clean shot's dip is at y 4922-4926, 10 px beyond
  the pad's metal: the bar at the edge of the protected margin (trap 2), where both metal shots and chip 2's
  stripped shot have plain orange poly. **Control for the bar, a poly that is certainly one**: gate 1's row
  beside the metal x 4626 (`px.py row 4718 4630 4672 3 acid1b,metal`): salmon to x 4639, the bar at x 4645-4651
  (76/56/49 at x 4648), red-brown (136-154/79-109) beyond, with the row orange without a break in the metal
  shot. The bar has the same depth there as here. The metal shots' ring covers y 4902-4914, where the
  clean shot is salmon and chip 2's stripped shot the pad's interior (to y 4910).
- Registration, so that lines 8 px apart are not one line: `px.py col 4662 4868 4956 2 all` (rows 4 and 5, 36 px
  east): chip 2's two shots have the rows' edges at the same y (4880-4882, 4906-4908, 4924-4926, 4948-4950),
  chip 1's metal shot 2-3 px north, the clean shot's row centres within 2 px; the contact's hole is centred
  (4625,4896) in the clean shot and (4625,4894) in the metal shots.
- **Control, the same pad's east exit** onto gate 4's row (`px.py row 4890 4600 4672 3 all`): the ring x 4636-4645
  and orange from x 4648 (metal shots); one line x 4642-4648 (min 63/45/24) and poly from x 4651 (chip 2's
  stripped shot); salmon to x 4645, a dip (95/85/67) at x 4651, red-brown from x 4654 (clean shot). The south exit
  reads the same in all four shots.
- **Control, the pad's true edge** (west, field beyond; the same row): the ring x 4609-4618 and then plain ground
  (152/146/79) in the metal shots; in the clean shot salmon, a red outline (150/91/77, x 4615), pink
  (176/117/103, x 4612) and green field (129-131/156-168, x 4600-4603). The south side has none of that.
- **Control, a real gap at the column's own foot** (found by review round 19, confirmed): between gate 1's row
  of the NOR (the column's south end, to y 5033) and the pad of `tl4_w5068` below it (`px.py col 4630 5020 5062 2
  all`): an edge line (78-81, y 5034-5036), plain ground (121-142/116-143/77-86 in chip 2's metal shot,
  124-127/120-123 in chip 1's, khaki-green 80-86/79-105 in the clean shot; y 5040-5044), the pad's ring from
  y 5048: two edge lines 16 px apart with plain ground between, in all four shots. That is what the column not
  joined to a pad looks like; the junction with gate 4's pad has no plain ground in any shot.
- The control gap of `ja` (28 px, plain ground between two edge lines) applies here too: the metal shots have
  10-12 px of ring between the pad's centre and what lies beyond it, on the west, east and south sides alike.
- No copy search: a pad with a column leaving it is not a cell (`findcell` on 4596-4660 x 4866-4960 was stopped
  after eight minutes without a line of output).

**Gate rows 4 and 5 are longer than drawn and step north under RA** (review round 19, outside the two pieces;
geometry only). West of RA row 4's edge lines are at y 4880 and y 4906-4908 and row 5's at y 4922-4924 and
y 4949-4951 (`px.py col 4662`, `col 4700`, `col 4716`: both metal shots and chip 2's stripped shot), where the
trace had y 4880-4900 and y 4925-4946. Under RA the rows lie further north: row 4 at y 4876-4899 from RA's west
edge (clean shot down x 4740, x 4750, x 4764: red outlines at y 4876 and y 4898; the dark lines across RA in
chip 2's metal shot at y 4872 and y 4900-4902), row 5 at y 4918-4944 from x 4755 (`px.py row 4920` and `row
4948`: the outline's red at y 4920 from x 4751 east, diffusion's tan at y 4948 from x 4763 east; down x 4764 the
band is y 4918-4943, down x 4740 still y 4924-4950). Each row is now two rectangles (`P 4640,4880:4734,4907` and
`P 4728,4876:4786,4899`; `P 4640,4923:4757,4951` and `P 4750,4918:4786,4944`; overlay `r18_fix_rows.png`,
4.2x): gates about 24-28 px long, where 20-21 were drawn. The NOR's gate 1 row ends at x 4785 (clean shot, `px.py
row 5022`: salmon to x 4784, green from x 4788), drawn to x 4786 (was 4792).

**Seen and not seen.** `ja`: seen, orange poly on both sides of one 8 px line in both metal shots, the line's
likeness to the strip's other edge and to the control, open-poly colour through it in the clean shot. Not seen:
poly colour on the line's own 8 px (it is dark in all four shots, as every diffusion edge under poly is). `jb`:
seen, poly in at least two shots on every row from the pad's centre to the column, except y 4912-4914, where
only chip 1's clean shot has it (the metal shots have the ring, chip 2's stripped shot its line). Believed from
structure, not used as evidence: a plate must be tied, and the column has no other driver (review round 4).

**Result.** `tools/t.sh tl4 netlist.py`: 953 nets, 1,608 transistors, 0 errors (as before). `tools/sameconn.py
a140ffd9`: connections identical, the package alone and every trace file (2,528 nets, 4,931 transistors, 0
errors, 0 warnings). `tools/unsure.py --equations`: 1,046 of 1,464 firm (was 1,043): `tl4_w4686`, `tl4_w4850`,
`tl4_w5068`; 1,198 uncertain items in the whole trace (was 1,200).

### The upper node's unused output box, read at its own place (traced 2026-11-29, run 19; firm)

The piece `lo`: the heavy box under the metal x 4679-4707 (`tl4_w3245`) at the top of the upper stack's west
column, drawn since review round 7 as an uncertain lobe of the node's diffusion (`?D 4662,3404:4703,3438`). Views:
`r19_lobe_q1.png` (5.5x, four shots), `r19_lobe_q2.png` (3x, the trace outlined), `r19_mos_s.png` / `r19_mos_m.png`
(6x, the box beside the lower node's box, stripped shots / metal shots), `r19_mp_all.png` (5x, beside the pair's
box), `r19_corner.png` (7.5x), `r19_west.png` (3.2x), overlay `r19_lo_ov.png` (6x). Read from numbers (`tools/px.py`,
`tools/tl5_mat.py`); three numbers a/b/c are red/green/blue of one shot. The survey with every command is
`cache/scratch/tl4/survey.md`, "run 19".

**What it is: the box where a node's output leaves in poly, with the poly cut back to a stub.** The lower node
`tl4_w3178` has such a box at the top of its west column (`B 4673,3578:4709,3607`), where its row y 3582-3602
leaves west for the pad (4413,3592). The upper node `tl4_w3390` has the same box at the same place of its own west
column, 174 px north under the same metal, and no row.

- **The same box as the lower node's** (`px.py row 3420 4640 4730 2 all` against `row 3592 4656 4726 2 all`;
  `col 4686 3384 3456 2 all` against `col 4690 3566 3622 2 all`). Chip 2's stripped shot along the centre row:
  a heavy west line x 4670-4674 (74/30/30 here, 63/24/25 there), bright x 4678-4680 (192/143/114, 196/164/125 /
  184/136/112, 180/145/113), a grey centre x 4686-4692 (116/108/79 .. 97/85/79 / 101/87/69 .. 85/50/59), a line
  x 4694 (107/72/72 / 112/65/74), bright x 4696-4698 (150/113/94, 170/157/114 / 156/111/100, 174/151/113). The
  clean shot likewise (x 4678-4686: 187/146/88, 204/169/116, 202/176/134, 203/179/135, 201/179/131 here;
  179/136/90, 199/169/114, 198/178/127, 200/178/135, 196/177/135 there). Down the centre: a top line of 8 px
  (y 3404-3410 / y 3578-3584), the centre (y 3412-3428 / y 3586-3600), a line, a bright band of 6 px, a second
  line (y 3440 / y 3612-3614) and the column's diffusion below. A direct correlation of the two (grey, x 4670-4708,
  y 3400-3442 against the same moved by dx 0..1, dy 174) gives 0.83 in chip 2's stripped shot, 0.81 in chip 1's
  metal shot, 0.72 in the clean shot and 0.49 in chip 2's metal shot.
- **Chip 2's metal shot differs between the two, and that is the lower box's**: the metal is bright over this
  box's centre (226/215/109, x 4678-4690, y 3414-3426) and dark all over the lower one's (69/31/16, 35 px); chip
  1's metal shot has the same bright centre over both (227/187/78 / 224/189/75). The bright centre in a dark ring is
  what made run 6 draw a contact here (trap 26).
- **Not a contact of the metal** (`tl5_mat.py acid1b rg 4672 4700 2 3408 3432 2`; the same at y 3582-3606; at
  `4676 4704 2 3692 3716 2` and `... 3236 3260 2` for the metal's two real contacts, the pads (4690,3703) and
  (4690,3247)): the clean shot's red minus green inside the box is 5 to 61 except for a spot of 2 x 3 samples at
  -1 to -8 beside the centre's east line (149/157/134 at (4690,3420): grey, blue 134); the lower box has the same
  spot (-1 to -14). The real contacts have a green hole 12 px across at -17 to -40 and -12 to -29 (152/183/101:
  green, blue 101). Chip 2's stripped shot has no pits here. And the lower box, which reads the same, cannot be a
  contact: its row is the only thing that takes `tl4_w3178` out of the latch.
- **Closed on the west, as the pair's box is** (`px.py row 3414`, `row 3420`, `row 3426 4650 4680 2 all`,
  `col 4664 3394 3446 2`, against `row 4679 4648 4712 2 all` through the pair's `B 4675,4662:4702,4695` with its
  closed stub `P 4655,4665:4700,4692`, which is in the open): an outer line x 4658-4662 (54/52/21, 64/59/25 here;
  87/54/26, 108/57/24 there), a band, the box's heavy west line (from x 4668 here, x 4670 there); the outer line
  turns east at y 3404-3408 and y 3428-3432 into the box's top and bottom lines (`r19_mp_all.png`). At the pair's
  box the band is 8 px of orange poly (143/94/48, 152/126/64 in chip 2; 166/96/60, 170/109/70 in chip 1). Here it
  is 4-6 px and dark in the two metal shots as I sampled them (82/75/42, 75/69/39; 83/64/40, 65/49/24): its
  colour is not readable from those. Review round 20 read the band at x 4666 in the clean shot as red-brown
  (111/76/56), like the lower box's row at the same x (106/61/41): poly's colour in the open.
- **Nothing leaves it.** West: plain ground in both metal shots on x 4644-4656 at every row y 3392-3444 (blue
  77-88 and 74-89, `tl5_mat.py metal,metal1 b 4636 4724 4 3392 3448 4`), as far as the east edge line (x 4636-4640)
  of `tl5`'s thin metal x 4621-4636; the same north-west and south-west of the box. North, under the metal: the
  clean shot is protected field (pink, 175-193/102-122/94-117, y 3386-3394) between the enable row's edge (y 3384,
  salmon) and the box's top line. South: the column's drain (tan, 185-193/170-190/135-141, y 3442-3448), no gate
  colour before the clear row (y 3452). East: the node's strip.
- **No connection rests on it** (`px.py row 3445 4694 4750 2 all`, `row 3420 ...`, `r19_corner.png`): the column's
  drain (y 3442-3449) runs east under the metal's east edge into the strip x 4705-4716 beside the box, which is
  the node's diffusion west of the gap between the two metals (as drawn since run 6, `D 4700,3300:4776,3447`).
  The clear gate's drain reaches `tl4_w3390` without the box.
- **The same thing in other packages**, each drawn as a buried contact with a poly that goes nowhere (found by
  listing every `B` whose poly stays within 20 px of it): `cdp2` (`B 8463,7070:8500,7101`, "the unused output
  box"), `tl3` (`B 3580,4228:3614,4260`), `tla` (`B 2549,3066:2568,3086`), `eof` (`B 10486,15768:10518,15800`),
  `bd1` (`B 13766,15572:13802,15600`), `tl1`'s latch cells.

Drawn (in place of the `?D`): `D 4672,3404:4706,3441` (the box's diffusion, onto the node's strip),
`P 4660,3405:4694,3431` (the closed stub, its end in the box at the centre's east line) and
`B 4672,3404:4703,3440`. The poly lies on diffusion only inside the box, so no transistor is made.
`tools/t.sh tl4 netlist.py`: no change of nets or transistors; `tools/sameconn.py 7ef1f8b7`: connections identical,
both ways.

**Not seen**: the stub's own colour west of the box (above); the poly inside the box (it is under the metal in
the metal shots, and in the stripped shots the centre of a buried contact does not look like poly: it is the
lower box's centre, sample for sample); the diffusion through the ring's lines south and east of the centre (as
at every box of the strip). None of the three decides a connection.

## Ports

The wires drawn to the strip's edges (the same list is `ports.d/tl4.txt`; `tools/ports.py
--prefix tl4`: every east port meets `tl5`'s at 0 px, the west ones `tl3`'s where it has one):

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `tl3_e4243` | metal | (4250, 4236-4256) | in | `tl3`'s e3 output on the track x 4318 (alias `tl3_e4243`): the second latch's data, the top NOR's gate 1 |
| `tl3_w4546` | poly | (4250, 4364-4381) | ? | the row of the pad (4321,4374): `tl3`'s gate row |
| `tl3_w4546` | poly | (4250, 5491-5510) | ? | the row of the pad (4321,5504), the other end of the same metal: on west, not followed |
| `rst_ck` | poly | (4250, 4492-4512) | in | gate 2 of the three-input NOR |
| `tl3_e4635` | poly | (4250, 4623-4642) | ? | the row of the pad (4279,4636): `tl3`'s latch C data |
| `tl3_e4635` | poly | (4250, 5189-5207) | in | the row of the pad (4279,5200), the other end: `tl3`'s inverter output (`tl3_e4635`) |
| `rcs_mv` | poly | (4250, 4733-4751) | in | from `tl3`'s pad (4192,4743) |
| `rcs_mv` | poly | (4250, 4904-4925) | out | into `tl3`'s pad (4234,4918) |
| `rcs_mv` | metal | (4250, 5754-5774) | in | `tl3`'s metal x 4236 along y 5764 |
| `ck_out` | poly | (4250, 5102-5121) | ? | the row of the pad (4366,5112): `ck_out` |
| `tl3_w5025` | poly | (4250, 5233-5251) and (4250, 5403-5422) | ? | both ends of the loop on the track x 4279: the north one is `tl3`'s inverter's gate row, the south one goes on west |
| `c4l_l3` | poly | (4250, 5447-5467) | out | the strong inverter's row, on west, not followed |
| `rst_ck` | poly | (4250, 5621-5641) | ? | the row y 5631, on west to `tl3`'s pad (4104,5633) |
| `tc1_o3527` | poly | (4250, 5708-5727) | ? | the row of the pad (4497,5720), on west, not followed |
| `sl_eq_r5_n` | metal | (4250, 2506-2518) | ? | bus line 1, on west |
| `tl5_w4937` | poly | (4250, 2632-2650) | out | the row of the pad (4279,2640), the west end of bus line 4, on west |
| `rc_l3` | metal | (4250, 2679-2691) | out | bus line 5; it starts on a pad (4236,2683) in `tl3`'s strip |
| `ck_out` | poly | (4250, 2801-2820) | ? | the row of the pad (4366,2812), the north end of the track x 4366, on west |
| `ck_out` | poly | (4250, 3018-3038) | out | the row of the pad (4366,3030): `ck_out`, the gate of `tl3`'s inverter E1 |
| `tl4_w4068` | poly | (4534-4550, 2500) | ? | the column north of pad E (4539,2768), on north under the wide band |
| `sl_eq_r5_n` | poly | (4967, 2542-2560) | ? | the row of the pad (4908,2551), the east end of bus line 1 |
| `tl5_w4937` | poly | (4967, 2675-2694) | in | the row of the pad (4866,2681), the east end of bus line 4: `tl5`'s inverter 2 output |
| `rc_l3` | poly | (4967, 2714-2733) | in | the row of the pad (4822,2723), the east end of bus line 5 |
| `tl3_e4243` | poly | (4967, 2801-2820) | out | the row of the pad (4866,2812): `tl3_e4243`, the enable of `tl5`'s latch c |
| `tl4_w3113` | poly | (4967, 2846-2865) | out | the row of the pad (4823,2855): `tl4_w3113` |
| `tl5_w3245` | poly | (4967, 2890-2909) | in | the row of the pad (4648,2898): `tl5_w3245`, from `tl5`'s NOR |
| `rcs_x1` | metal | (4250, 5889-5901) | in | `tl3`'s metal of its latch C's clear (`rcs_x1`), to the pad (4629,5891) |
| `tl3_w3982` | metal | (4250, 5933-5945) | ? | the metal of the pad (4583,5936), on west |
| `rst_c` | poly | (4250, 6313-6333) | ? | the row of the pad (4929,6323), on west |
| `rcs_x1` | poly | (4967, 5880-5900) | out | the row of the pad (4629,5891): `rcs_x1` |
| `tl3_w3982` | poly | (4967, 5926-5946) | ? | the row of the pad (4583,5936) |
| `rst_c` | metal | (4967, 5977-5991) | ? | `tl5`'s thin metal, in along y 5984 |
| `rst_c` | metal | (4922-4936, 6350) | ? | the same metal, on south past the pad (4929,6323) |
| `vss` | metal | (4667-4715, 6350) | - | RA's leg, on south |
| `vcc` | metal | (4754-4801, 6350) | - | RB's leg, on south |
| `vss` | metal | (4841-4888, 6350) | - | RC's leg, on south |
| `vss` | metal | (4967, 2938-2997) and (4949-4967, 2500) | - | RA's supply: the foot, on east, and the vertical x 4949-4995, on north to the band |
| `clk_lc` | poly | (4967, 2976-2996) | in | the second latch's enable |
| `c4l_l3` | poly | (4967, 5447-5467) | out | `c4l_l3` |
| `tl4_w5068` | poly | (4967, 5490-5510) | out | `tl4_w5068` |
| `tc1_o3527` | poly | (4967, 5534-5553) | in | `tc1_o3527` |
| `rst_ck` | poly | (4967, 5621-5641) | ? | `rst_ck` |
| `ck_out` | poly | (4967, 5665-5684) | ? | `ck_out` |
| `rcs_mv` | poly | (4967, 5708-5728) | out | `rcs_mv` |
| `bd1_n2` | poly | (4967, 5752-5772) | in | `bd1_n2` |

The tracks, as far as each is drawn:

| Name | Track | Followed (`tools/follow.py`, not looked at) |
|---|---|---|
| `tl3_e4243` (the wire `tl4` called w3070) | metal x 4318 | north of the pad (4320,3070) to a corner (4321,2771) and east to pad A (4410,2767) (eighth run); from the pad (4320,3070) south through the pad (4320,3372), the second latch's data row, to a corner (4318,4247) and west out of the strip at (4250,4246): drawn whole |
| `tl4_w3178` | metal x 4410 | from the pad (4413,3178) south to the pad (4413,3592), the second latch's output row: drawn whole |
| `clk_lc` | metal x 4452 (north piece) | from the pad (4452,2985) south through the pad (4455,3415) to the pad (4455,3635): drawn whole, with the row east from the north pad to the strip's edge |
| `tl4_w3245` | metal x 4680-4707 | from the pad (4690,3247) to the pad (4690,3703): drawn whole; it passes over two heavy boxes, (4684,3420) (Ambiguities 4) and the buried contact at y 3593, with no contact |
| `tl4_w3390` | metal x 4851-4881 | from the plate's contact (4863,3390) to the pad (4863,3612): drawn whole |
| `tl4_w3113` | metal x 4408 | from the pad (4410,3113) north to a corner (4411,2858), east to pad C (4454,2857): drawn whole (eighth run) |
| `rcs_e3` (`rcs_e3`) | metal x 4496 | from the pad (4495,3808) north to a corner (4496,2728), west to `tla`'s pad (4270,2725): drawn whole (eighth run) |
| `bd1_n2` | metal x 4410 | from the corner (4412,3852) south to the pad (4410,4332), and on by the wire in the table of the seventh run to (4967,5762): drawn whole |
| `tl4_w4025` | metal x 4452 | from the pad (4455,4025) south to the pad (4455,5197), the inverter's output row: drawn whole (`y1.png`, `y2.png`) |
| `tl4_w4068` | metal x 4625 | north of the pad (4625,4068) to a corner (4630,2988), east and north to `tl5`'s pad (4910,2767) (`tl5`'s drawing), and from that pad west along y 2771 to pad E (4539,2768) (eighth run) |
| `rst_a` | metal x 4537 | y 2938 to y 4814, where it ends on gate 3's pad of the pair (4537,4808); candidates (4538,3782), (4540,4215); the pad (4540,3462) is the second latch's clear row. Drawn y 3440-4816 |
| `tl4_w4243` | metal x 4496 | from the pad (4490,4243) south to a corner at y 5327 and east onto the pad (4537,5325), the strong inverter's gate row: drawn whole (`y1.png`, `y2.png`) |
| `ck_out` | metal x 4362-4366 | y 2802 to y 5682 through the pads (4366,2812), (4366,3030), (4364,4590), (4364,4762) and (4366,5112), ending on the pad (4411,5676): drawn whole (eighth run) |
| `tl4_w4545` | metal x 4626 | from the pad (4620,4545) south to the pad (4623,4893): drawn whole |
| `tl5_w3245` (the wire `tl4` called w4718) | metal x 4581 (north part) | from the pad (4580,4718) north to a corner (4582,2897), east to the pad (4648,2898) on `tl5`'s row y 2900: drawn whole (eighth run) |
| `tl4_w4850` | metal x 4581 (south part) | from the pad (4580,4850) south to the pad (4583,5108), the NOR's gate 2: drawn whole |
| `tl4_w4545` (poly) | poly x 4619-4643 | from the pad (4623,4893) south past gate 5's row, then east as the row y 5011-5033, the NOR's gate 1: drawn whole |
| `tl4_w5068` | metal x 4625 (south part) | from the pad (4625,5068) south through the pad (4625,5240) to the pad (4625,5504), whose row runs east out of the strip: drawn whole |
| `c4l_l3` | poly row y 5447-5467 | from the T under the strong inverter (x 4667-4691) east and west across the whole strip: drawn whole |

## Ambiguities

1. **The two load ties are `tl1`'s `?` items** (in the cells; here at (4801-4821, 4186-4216) and
   (4806-4834, 4065-4086)). Until one is read, the cross-coupling is an assumption, here as in
   `tl1` (AMB-026).
2. **The supplies of RA and RB** are named from structure only.
3. A copy checked by overlay at 4x and 2.5x; the cells' small items (the third pull-down's
   diffusion to the VSS box, the gate caps) were not each measured here.
4. **The heavy box at (4684,3420) under the metal of `tl4_w3245`** (second latch): inner box
   (4677-4698, 3408-3432) in nested outlines, against the west edge of the node `tl4_w3390`'s
   diffusion. Both metal shots show a bright centre about 12 px across (x 4677-4689,
   y 3414-3426) in a dark ring (x 4662-4704, y 3403-3438) (`tools/textmap.py 4662 3396 4712 3446
   3`), which I first drew as an uncertain contact on an uncertain poly pad. Review round 7:
   **not a contact**. The clean shot has no hole there (centre 203/176/131, against
   161-178/180-193/98-108 in the four real poly contacts of the two metals), the chip-2
   stripped shot no pits; in both stripped shots it is the same kind of object as the
   buried-contact box at (4673-4709, 3578-3607), over which chip 1's metal shot shows the same
   bright centre (`textmap.py 4662 3572 4712 3614 3`: chip 1 A-E at x 4680-4689, y 3587-3599);
   the "widening" west of the metal is the box's outline (dark, not metal). Its boundary to
   the node's diffusion is one weak line. Drawn now as an uncertain lobe of the node's
   diffusion (`?D 4662,3404:4703,3438`), with no contact. No poly was seen leaving it (pink
   field at (4680-4686, 3396-3399) towards the enable row, rows y 3438-3444 read 0-3 towards
   the clear row), so what it is for is not known. **If it were a contact of the metal, it
   would short `tl4_w3245` to `tl4_w3390`** (the node would gate its own pull-down and carry two
   loads): anyone who re-reads it as one must explain the rest of the latch.
   **Run 19: read at its own place and drawn firm as the upper node's unused output box** (Logic, "The upper
   node's unused output box"; Ambiguity 20 for what it rests on). The poly no one saw leaving it is a closed stub.
5. **The field box (4722-4752, 3442-3488) in the row y 3452-3472** may be a substrate contact of
   RA (elongated ring in both metal shots, bright sliver x 4740-4748). Not drawn. Either way
   there is no poly and no diffusion in it, which is what makes the row two nets.
6. **In the second latch the load ties carry signals**: each cross-coupling gate and the
   inverter's output are taken from a load's plate, so the three equations hold only if each
   plate is tied to its node (the three `?` ties: heavy boxes at (4838-4872, 3330-3360),
   (4801-4826, 3388-3410) and (4801-4826, 3518-3547)). A depletion load needs the tie, and
   nothing else is on these plates but the contacts and rows drawn; but the three boxes were
   placed from outlines at 6x, not measured (AMB-026). **Run 17: the three ties are read at their own places
   and drawn firm** (Logic, "The second latch's three ties"; Ambiguity 18 for what they rest on).
7. **Read from outlines only** in the second latch: the J-shaped diffusion from the lower
   node's east column to VSS box 3 (between two heavy lines, x 4818 and x 4840, in the chip-2
   stripped shot); the junctions hidden by the dark line of the gap between the two metals
   (x 4714-4726: the west columns onto the stack and onto VSS box 2, taken as joined because
   the line looks the same at every diffusion level and there is no green field in the gap
   there); the band from the node `tl4_w3390` east across RA's edge line (x 4790-4797) to the
   load. A small ring at (4868,3435) on the metal of `tl4_w3390` lies over the load's channel and
   has no hole in the clean shot: not drawn as a contact.
8. **The row y 5233-5251 onto the pad (4279,5265)** (`tl3_w5025`): the row ends over the pad's
   top edge instead of entering it from the side. No field between them in the clean shot;
   one dark line in the chip-2 stripped shot, taken as the pad's outline (above). Drawn joined,
   without `?`. If it were not, the pad would have a metal and no poly leaving it.
9. **`rst_ck`**: the row y 5621-5641 is drawn here from x 4250 and by `tl3` up
   to x 4160; the 90 px between are in `tl3`'s strip and look unbroken (`of7_r5.png`).
   **Closed**: `tl3`'s run 9 drew them, so `rst_ck` is track A, `rst_ck`
   (gate 2 of the three-input NOR here).
10. **Marks on the metals that are not drawn as contacts.** (4536,4992) on the metal x 4538
   (field under it) and the specks at (4761,5630) on RA and (4942,5765) on RB are in the chip-2
   metal shot only. **The mark at (4683,5767) on RA's leg is in both metal shots** (review round
   8; `px.py row 5766 4670 4700 3 metal,metal1,acid1b`: dark at x 4679-4688 in both, 62/33/17
   and 91/66/41), right over the row y 5752-5772 of `bd1_n2`. Neither stripped shot has a
   hole, a pad or pits there (the clean shot is uniform salmon, 204-227/157-173/107-125, along
   the row), so it is not drawn. What it is is not known. If it were a contact it would tie
   `bd1_n2` (the row y 3850, and with it `tl5`'s bus line) to RA.
11. **Under the debris of the clean shot (x 4560-4690, y 2770-2900)** the clean shot cannot
   show whether the three metals east of the knot (y 2771, 2812, 2857) have a contact:
   `follow.py` lists candidates at (4650,2771), (4657,2815) and (4640,2858), all inside the
   debris. Neither metal shot has a ring on those metals between their end pads, and the chip-2
   stripped shot has no pad or poly under them there (`g2_acid.png`, `g2_metal.png`,
   `g2_metal1.png`): none drawn. Pad B (4583,2811) and the pad (4648,2898) are under the
   debris too: both read from the two metal shots (ring, bright centre) and the chip-2 stripped
   shot (pad with a cross) (`g8_pads.png`).
12. **The foot's north edge** (RA's supply): first drawn at y 2955, as `tl5` has it, because the
   two-chip metal test fails along y 2946 for most of x 4749-4947 (`tl5_tracks.py h 2946 4690
   4967`). **Settled in review round 11: y 2938**, the row y 2930-2950 (`rst_a`) is under
   the metal. `px.py row 2946 4704 4760 4 metal,metal1,acid1b`: the metal's west edge line is
   at x 4728-4731, as on y 2965; west of it open orange poly (clean shot dark, 80-110 red),
   east of it yellow metal in both chips and salmon in the clean shot (220/170/120); the
   outline's top-left corner is at (4730,2938) in both chips (`i1_foot.png`, the reviewer's
   `r1_ratop.png`). The metal test fails there because only about 6 px of clear metal lie
   between the row's edge line and the metal's own. No contact on that row
   (`tl5_tracks.py h 2945`: no hole), so nothing is joined.
13. **Run 13: what the two inverter ties rest on.** At (4840-4870, 3860-3883) and (4841-4871, 5247-5271) the
   join of the node's tail to the box is read from the tail's east edge line fading beside the box's centre and from
   `tl1`'s copy, where the clean shot is protected and shows no edge line (Logic, "The two inverters' load ties").
   The weak lines west of the centre are not evidence by themselves: the box's south side, facing field, is as
   light (review round 14). Drawn firm, as `tl1`'s and `tla`'s ties of the same build are. Poly
   through each box's top band is not seen. The clean shot is inverted inside both boxes (trap 28) and shows
   nothing there.
14. **Run 13: the three-input NOR's tie is of another build and is not decided** (still `?D 4814,4555:4836,4612`,
   `?B 4810,4588:4840,4614`). `mat.py metal|metal1|acid r 4800 4862 2 4558 4622 2`, `px.py row 4578` and `row 4604
   4798 4866 2`, view `n1.png` (5.3x, four shots): the node's tail (plain pink, 173/128/85; x 4814-4826, west line
   x 4808-4812, east line x 4828-4832 heavy at 65/32/12) comes down to y 4584 and the box's centre (x 4816-4824,
   y 4598-4610, plain, 165/127/79) lies straight below it, with a heavy band y 4586-4596 (26-38 in chip 2's metal
   shot, 8-10 px) between. The plate's poly (orange, 168/110/54) arrives from the east along y 4596-4612 to about
   x 4838, then a line x 4828-4832 (47-63) and a dark orange sliver x 4834-4836 (78-88). East of the tail at
   y 4572-4588 the pocket x 4834-4842 is plain with field colour (148/146/81), not poly; the plate's west edge line
   is x 4844-4848 there. So here the diffusion would enter through the heavy north band and the poly through a
   lighter east side: the reverse of the inverters' ties. In both builds the north band is the heaviest side.
   What would settle it: the same measurements at a firm tie of this build (tail from the north), if one exists in
   `tla` or `tl3`. **Decided in run 15** (item 16): one exists, `tla`'s tie of `rcs_in2`'s load, under thin metal W.

15. **Run 14: what the latch's two ties rest on.** `la` (4806-4828, 4066-4088): the node's top edge at y 4091-4093
   on both flanks of the box, so that the ring's lower line lies 10 px inside the strip, and that edge line fading
   under the box, with `tl1`'s master (the same in chip 2's stripped shot; tan across in chip 1's protected clean
   shot). `lb` (4797-4822, 4184-4205): the node's west edge south of the box in line with the ring's inner line, so
   that the ring's east side lies on the node's diffusion; its east side reading like the entry sides of two firm
   node boxes of this column; and `tl1`'s master, tan across in the protected clean shot. The ring itself (line,
   sliver, line) is on every side of a box and shows nothing (review round 15). At `lb` no shot of this copy shows
   the diffusion itself through the ring's inner line (an opening is inferred from where the diffusion lies, the
   controls and the master), and the sliver's colour is not readable (every light feature here has a red west
   margin, the field pocket included). Poly through each box's top band is not seen. Drawn firm, as `tl1`'s ties
   of the same cells are.
16. **Run 15: what the three-input NOR's tie and the pair's lower tie rest on.** `pa` (4803-4830, 4820-4848): the
   node's top edge at y 4846-4850 on both flanks of the box, so that the ring's second line (y 4856-4858, only
   under the box) lies 8-10 px inside the node's diffusion, and that edge line fading under the box; `la` reads
   the same, number for number. `na` (4806-4832, 4587-4618): no flanks (the tail is as narrow as the box); it rests
   on (a) one band of a single line's width (10 px; a tail's free end is one line of 8 px, with field after it)
   between the tail's last plain row and the centre's first, 14 px apart, where an end of the tail, a field gap and
   an outline of the box's own do not fit; (b) the box on the pair's upper leg, which certainly lies on its leg and
   has one such band on each of those sides; (c) `tla`'s tie of the same build under thin metal W, where chip 1's
   protected clean shot is tan from the tail to the centre with two saddles (136-173 against 38-64 for the box's
   lines). No shot of this copy shows the diffusion through the band. **Not explained**: under W (chip 1's clean
   shot and chip 2's stripped shot) the north side of `tla`'s box is line, band, line over 12-14 px, and here, in
   the open, it is one dark band over the same rows in all three shots. Poly through each box's east line is not
   seen. Chip 1's clean shot is inverted inside both boxes in the open (trap 28) and was not used. Drawn firm, as
   `tla`'s tie is.
17. **Run 16: what the NOR's tie and the strong inverter's tie rest on.** `nb` (4822-4854, 5106-5137): the node's
   tail seen 8 px wider on the box's rows only (a tongue to the ring's outer line, its edges in line with the
   box's top band and bottom line, no edge line between tail and centre on those rows); the zone between tongue
   and centre reading like the same side of the inverters' ties (run 13) and lighter than that of `tl3`'s `tn2`
   in the open; and `tl3`'s `tn1`, the same build mirrored in x under a thin metal, where chip 1's protected clean
   shot is tan from the centre to the tail (one line at 0.6 of the centre). No shot of this copy shows the
   diffusion itself across the two weak lines. `si` (4806-4834, 5359-5389): one band of a single line's width
   (10 px, 41 / 34 / 58) between the strip's last plain row and the centre's first, 10-12 px apart; the box on the
   pair's upper leg as a control; and `tla`'s copy mirrored in y under thin metal W, tan from the centre through
   one saddle (135-139, against 57-90 for the box's lines) to the strip. The flank test holds on the west side
   only (east of the box the strip's lower edge is in line with the band). **Not explained**, as at `na`: under W
   the junction is a saddle of 4 px, here in the open a band of 10 px. Poly through `nb`'s band y 5106-5114 and
   through `si`'s south band is not seen. Chip 1's clean shot differs inside both boxes in the open (trap 28) and
   was not used; it is not simply inverted (review round 17): at `nb` it has a heavy line down the tail's east side
   on the box's rows too (x 4816-4818) and a bright strip where the other shots have the two weak lines, so the
   tongue is seen in three shots and not in that one (`tl3`'s `tn2` in the open reads the same way in it); at `si`
   it shows no strip above the box. West of x 4836 the foot's poly at `si` is shown by its outline (the bottom
   edge line running on to x 4812 and turning north into the box's west line), not by colour. Drawn firm, as
   `tl3`'s and `tla`'s ties are.

18. **Run 17: what the second latch's three ties rest on.** `sa` (4835-4868, 3331-3359): the tail's heavy east edge
   line missing on the box's rows (two lines as dark as the tail's own west edge remain), the zone between tail and centre reading like the same side of `ta` and `nb` (two
   weak lines 8 px apart with a rise between), and `tl1`'s copy with its tail under thin metal W, where chip 1's
   protected clean shot has no edge line on the tail's east side on the box's rows (one saddle at three quarters
   of the tail). No shot of this copy shows the diffusion itself across the two weak lines, and chip 1's clean shot here
   has `nb`'s pattern (a heavy line down the tail's east side, a bright strip east of it). `sb` (4800-4826,
   3388-3415): the node's band's top edge line weak on the centre's columns only (67-84 / 65-81 / 107-134 against
   21-45 / 31-53 / 26-77 beside them), a light patch between the band and the box's south band, and `tla`'s copy
   mirrored in x under the thin metal x 2914, tan from the interior to the strip with two mild dips. The south
   band itself (61 / 56 / 71) is as heavy as a line; chip 1's metal shot shows the patch only as a rise of 75-77.
   The arm's join to the plate lies at the thin metal's edge and is read from the clean shot's protected rows (no
   outline across); chip 2's stripped shot has the metal's ghost edge across it, as it has over field and over the
   lower plate's row beside it. `sc` (4797-4828, 3516-3545): the node's diffusion against the box on two sides, east (the
   patch, beyond one band of a single outline's width) and south (the bar), with the box's west line and top band
   continuing as the diffusion's outline; `lb` as the same build. Poly through `sa`'s band y 3331-3342, `sb`'s line
   x 4820-4824 and `sc`'s band y 3514-3526 is not seen. Drawn firm, as `tl1`'s, `tla`'s and `tl3`'s ties are.

19. **Run 18: what the pair's two joins rest on.** `ja` (`P 4850,4690:4900,4702`): the dark line between the
   upper load's plate and the pad below it (y 4690-4696) is read as the load strip's south edge under one poly,
   not as two polys' ends: one line of 8 px with orange poly directly on both sides in both metal shots (east of
   the metal pad's ring, x 4887-4899), the same in depth, width and flanks as the strip's north edge line under
   the same plate, where a real gap nearby is two edge lines with plain ground between (28 px). Poly colour on
   the line's own 8 px is not seen in any shot. `jb` (`P 4620,4908:4642,4924`): the three lines between gate 4's
   pad and gate 5's column are each one shot's own (chip 2's stripped shot y 4912-4920, the clean shot y 4922-4926
   across the column, the metal shots' ring y 4902-4914) and each lies where other shots have poly; on y 4912-4914
   only chip 1's clean shot has it. Drawn firm. What would change it: a shot with the metal off and no ghost at
   the pad's edge.

20. **Run 19: what the upper node's unused output box rests on.** (4660-4706, 3404-3441), under the metal of
   `tl4_w3245`. That it is no contact: the clean shot has no hole (red minus green no lower than -8 on a grey spot,
   as the lower node's box; the metal's two real contacts have a green hole of 12 px at -29 and -40) and chip 2's
   stripped shot no pits. That it is the lower node's box (`B 4673,3578:4709,3607`): both stripped shots and chip
   1's metal shot read the same through the two (correlation 0.72-0.83); chip 2's metal shot does not (bright
   centre here, dark there). That its poly is a closed stub: the outline that closes it on the west is where the
   pair's closed stub has its end, but the band inside that outline is 4-6 px wide and dark, so the stub's poly is
   taken from the build, not from its colour; the poly inside the box is not seen either. If the outline were the
   edge of a diffusion instead, the box would be a lobe of the node with a poly cap or none: the nets are the same
   in every reading, since nothing leaves the box and the column reaches the node beside it. What would change a
   connection: a hole or pits found in the box (it would short `tl4_w3245` to `tl4_w3390`), or a poly found leaving
   it; neither is there in any of the four shots.

## Review

Round 1 (full review, 2026-11-17 23:21 +0000, a fresh agent on claude-fable-5-2, at commit
2a0c723; images in `cache/scratch/tl4/review-1/`). Piece: the latch at y 3906-4390 with its
rows, pads and tracks. Told to suspect: any difference between the copy and the master, the
node boxes west of RA, each row's pad and metal (trap 16) and contacts under the metals the
rows cross, the metal x 4625 between its pads, the pads of the thin metal x 4860-4875 and the
polys they lie on, the third pull-down's drain and source, the contact (4768,4354), anything
undrawn between RA and the thin metal.
It checked: copy against master side by side at 2x (clean and metal) and at 4x in three shots
(no extra or missing gate, pad or contact); no thin metal at x 4814-4828; all nine pads (ring
with a bright centre in both metal shots, green hole in the clean shot); the four rows to their
pads at 4x in both stripped shots, with no green hole under the metals x 4537, 4580, 4625; the
metal x 4625 between its pads; the thin metals x 4690 and x 4867 on their pads; the stub
y 4103-4123; both node boxes; the upper unit's third pull-down gate (one poly with the lower
plate's top bar, 5x); the lower third pull-down (pad, stem and band one poly; drain strip
unbroken, 6x; source strip diffusion through to the VSS box); the extraction.
Findings, all geometry only, each checked by the tracer:
1. The VSS contact drawn at (4768,4354) is at about (4745,4368): confirmed (`textmap.py 4712
   4338 4796 4410 4`: bright centre C-D inside a dark ring at x 4740-4748, y 4362-4370 in both
   metal shots; plain bright metal at the drawn place). Moved. The reviewer noted that the old
   rectangle began 1 px below the gate band of `tl4_w3928`.
2. The VCC contact on RB is one ring x 4915-4945, y 3995-4200, not 24 x 60: confirmed
   (`px.py col 4930 3980 4216 8`: no dark bar between y 4004 and y 4190); drawn 24 x 165 next
   to the cell's own.
3. The inverter's pull-down gate (the cell's `P 2651,4388:2663,4470`, here x 4776-4788) is
   about 22 px long here, not 12: confirmed for the copy (`px.py row 3987 4770 4812 3`: dark
   edges at x 4785-4788 and x 4800-4803 in the chip-2 stripped shot). Not changed: the item is
   `tl1`'s cell, and the master was not looked at; in the handoff for `tl1`.
Could not be checked: the two `?` load ties, the supplies of RA and RB, the tracks beyond the
piece, the neighbours' VCC boxes on RB (undrawn).
`tools/t.sh tl4 sameconn.py 2a0c723`: `connections identical`.
`.venv/bin/python tools/sameconn.py 2a0c723`: `connections identical`.

Round 1: no findings that change a connection.

Round 1 of the second run (full review of a batch of two pieces, 2026-11-17 23:42 +0000, a
fresh agent on claude-fable-5-2, at commit 204c586; 14 images in
`cache/scratch/tl4/review-2/`). Pieces: the NOR (y 3000-3232) and the inverter (y 3770-3911).
Told to suspect: differences from the masters (a third gate, anything west of the column), the
five pads and their metals (trap 16), whether the track x 4408-4410 is cut between the NOR's
output pad and its gate 2 pad, whether the inverter's gate pad is separate from the latch's
data pad on the same track and its output pad from the latch's output pad, the load strips and
VCC boxes, a second VCC contact near (4930,3874), contacts under the metals the rows cross,
the gate row y 3841-3859.
It checked at 4x-6x in two to four shots, with profiles and text maps: the NOR's column
(exactly two gate bands, both across the diffusion; node box; both VSS boxes; field west of
it); both load strips east of RA (plain diffusion, no poly across); the cut of the track
x 4409 (no metal y 3124-3172 in either metal shot, open green in the clean shot); the five
pads; the gate pad's L metal and the field on the track x 4452 from y 3882 to 4002; no metal
on the track x 4493 from y 3872 to 4220 (chip 2; chip 1 has dirt at y 4094-4184); no contacts
under x 4362-4625; the two rows; the extraction.
Findings, geometry only, checked by the tracer and fixed:
1. The inverter's VCC box is x 4908-4955, y 3815-3868, not one diffusion to y 3904: a field
   band lies at y 3870-3890 and a second box (4905-4960, 3893-3955) with its own contact about
   (4928,3922) begins below it: confirmed (`textmap.py 4908 3800 4952 3912 4`: edge bars at
   y 3868-3872 and y 3888-3892, plain bright metal between). The box is drawn to y 3868. The
   second box feeds a strip east under a plate at about x 4962-5015, y 3890-3925: the east
   neighbour's load, not drawn (Not done).
2. The NOR's VCC box is y 3068-3148 with one elongated ring y 3078-3140 (`a1.png`): drawn so.
The reviewer also read the inverter's tie box (4838-4872, 3857-3888) as a heavy-outlined box on
the tail in four shots; the `?` is kept, because the item is copied from `tl1`'s uncertain one
and was not measured by the tracer.
Could not be checked: the far ends of the followed metals; a greenish patch in the clean shot
at (4918-4940, 3878-3887) under RB with no ring in either metal shot.
`tools/t.sh tl4 sameconn.py 204c586`: `connections identical`.
`.venv/bin/python tools/sameconn.py 204c586`: `connections identical`.

Round 2: no findings that change a connection.

### Review of the three-input NOR (third run)

Round 3, full review of one piece (the unit at y 4410-4645), 2026-11-17 18:22 -0600, at commit
5775898, a fresh Fable agent, images in `cache/scratch/tl4/review-3/` (14). Told to suspect: the
ring being one diffusion (top strip, leg, band under RA); the inner area being field and the VSS
box touching the column only through the neck; the rows' east ends; the foot's join to the lower
VSS box; the node's buried contact; the continuity of rows 1 and 2 and the pad (4364,4590); the
load and its tie. It measured with `px.py` columns x 4712, 4744, 4780 and rows y 4453, 4495,
4552, 4572, 4584, `textmap.py` on the pads and along row 2, and views at 4.2-6.5x.
No finding changes a connection. Geometry only, all confirmed on `oa1.png`/`u4.png` and fixed:
1. The three rows end at x 4726-4733 (RA's edge), not x 4722: drawn to x 4728.
2. The foot's rectangle covered field at x 4712-4728, y 4630-4645: split into the foot
   (y 4605-4628) and the box.
It also reports the south end of the metal x 4626: a pad with a contact at about (4625,4892)
(ring with a bright centre, green hole in the clean shot). Not drawn: it belongs to the next
unit (Not done). And an undrawn pad with a contact at about (4278,4571) in the bus field, on
none of the three rows (Not done).
Found correct: the ring is one diffusion (the column's east edge line is open at exactly four
places: y 4426-4435, 4480-4486, 4540-4555, 4609-4621; the band under RA reads 199/176/135
against the VSS box's 200/175/140 and field's 175-200/120-135/120-130); the inner area is
field; the rows do not run on under RA; the foot joins the lower box; both VSS contacts, the
buried contact and the two pads' contacts; row 1 continuous from `tla`'s end, row 2 without a
pad from x 4252 to x 4600; the load's strip reaches the VCC box; the tie kept `?`.
Could not be checked: the stripped shot under RA (fringes); whether the tie box's poly overlaps
the diffusion; row 2 west of x 4250; the track x 4362 beyond the stub.
`tools/t.sh tl4 sameconn.py 5775898`: `connections identical`.
`.venv/bin/python tools/sameconn.py 5775898`: `connections identical`.

Round 3: no findings that change a connection.

### Round 4: full review of the cross-coupled pair (2026-11-17, commit 541081e, images `review-4/`)

Told to suspect: which of gate 4's row and the vertical poly the pad (4623,4893) feeds; the
stack's continuity between the open column and the part under RA; the three joins across RA's
east edge; the crossing poly's join to the stub and its separation from gate 2's row (and the
lower pad poly from gate 5's row); where the rows end; the buried contact on the upper leg; the
contacts on the tracks; whether the thin metal touches the lower plate.
Checked at 6-10x with `px.py`, `textmap.py --acid`, `follow.py` (13 images).

- **Finding 1, changes a connection, confirmed.** Pad (4623,4893) to the vertical poly: the
  trace had a gap (gate 5 a net of its own, `tl4_w4935`). No gap in any of four shots; the dips
  between pad and poly are at different y in the two stripped shots (y 4914-4918 `acid`,
  y 4920-4924 `acid1b`), as at the known-joined pad (4580,4850). Checked here from the south
  (`s1.png`, `s2.png`): the poly's far end is only a gate row, so it has no other driver.
  Fixed: `?P 4620,4908:4642,4924` joins them, the name `tl4_w4935` is gone, and
  `tl4_w4850 = NOT(rst_a OR tl4_w4545 OR tl4_w4686)` with `tl4_w4545` on gates 4 and 5.
- Geometry only, fixed: VSS contact centre (4758,4806); rows 4/5 end near x 4786; the crossing
  poly and the lower pad poly start near x 4800. Not changed: the thin metal is about 24 px wide
  over the lower plate (no contact there); the node segment enters the open box through an
  opening about 10 px high.
- Found correct: nine transistors; the six contacts; rows cross the other tracks without
  contacts; metals x 4537 and x 4364 continuous; no metal at x 4581 between its pads; field
  between gate 2's row and the crossing poly, gate 5's row and the lower pad poly, pad and
  stub, closed stub and gate 1's row; stub joined to the lower plate; foot joined to the VSS
  box; gate 3's row stops short of the box; the `?P` plate-to-pad join supported.
- Could not be checked: the column's continuity under RA and the three joins across RA's east
  edge (the rail-edge line is there over field too: inferred); crossing poly to stub rests on
  the clean shot alone; the lower tie stays `?`.

`tools/t.sh tl4 sameconn.py 541081e`: `CONNECTIONS DIFFER (7 differences)`, all of them gate 5's
net (`tl4_w4935` gone, two transistors and one equation renamed).

Round 4: one finding that changes a connection, fixed.

### Round 5: fix check of round 4's fixes (2026-11-17, against commit 541081e, images `review-5/`)

Covered: the `?P` join of the pad (4623,4893) to the vertical poly, the VSS contact's new place,
the rows lengthened to x 4786, the two polys now starting at x 4800. Checked at 5.3x in four
shots and with `px.py`/`textmap.py` (8 images). The join is right (the poly comes straight out
of the pad's ring; the dark stretch y 4912-4920 is a single outline, the same as at the pad's
east exit); the reviewer did not re-check the poly's south end, and the `?` stays. The geometry
items are right: the rows end at x 4774-4786 with field at x 4796 before the pad poly; both
polys cross their whole legs (edges about 4812 and 4848). `sameconn` (tl4 alone and all files):
7 differences, all intended.

Round 5: no findings.

### Round 6: full review of the NOR and the two inverters (2026-11-17, commit dd64e0f, images `review-6/`)

Covered: the three pieces at x 4437-4967, y 4990-5465 (one batch: 7 transistors). Told to
suspect: in the NOR, the pad (4583,5108) and the end of the track x 4581, the L of
`tl4_w4545`'s poly, the pad (4625,5068) and its buried contact, row 2's east end against the
tail, a third gate; in the inverter, the overlay of the copied body, the two long tracks
(x 4452, x 4496) and the output row's way under three metals; in the strong inverter, the
diffusion between x 4853 and the plate, the leg east of RA, the column west of RA, the corner
of the track x 4496 on the pad (4537,5325) beside the metal x 4583, the T into the row
y 5445-5465, and the dark spots on RA. Checked with 15 images (4.2x to 6x, `acid`, `acid1b`,
`metal`, the master of the inverter beside the copy) and with `px.py`, `textmap.py`,
`follow.py`, `railprof.py`, `tla_contacts.py`, `opendiff.py`, `unsure.py`.

Found correct: every item of the list. In particular: the track x 4581 is one metal from the pad
at y 4850 and ends on the pad (4583,5108); the metal x 4625 has contacts only at y 5068, y 5240
and its end pad (4627,5503); row 2's end abuts the tail's west edge and does not cross it; no
third gate; the copied body fits in both stripped shots; the tracks x 4452 and x 4496 are
straight with no pad or contact from y 4395 to their south ends; the output row has no contact
under the metals x 4496, x 4537 and x 4625; the corner of x 4496 lands on the pad (4537,5325)
with 15 px of bare ground to the metal x 4583 in both chips; diffusion edges cross the plate at
y 5306 and y 5376 (`px.py col 4888`), so the lower load is the wide transistor drawn; the leg
east of RA is outlined in three shots; the T has no line across it; the dark spots (4768,5195),
(4758,5337), (4755,5393) on RA and (4932,5285) on RB are not contacts.

Findings, both geometry only, both confirmed and fixed:
1. The upper inverter's arm `D 4666,5186:4728,5223`: next to RA the diffusion is only
   y 5205-5219 (my check: `px.py col 4714 5176 5230 3 acid1b,acid`, field to y 5185, edge
   y 5188-5200, diffusion y 5209-5217, edge y 5221). Drawn now as the box part to x 4708 and a
   neck y 5203-5223 to RA.
2. The upper inverter's tie box: the photo's box is about 4847-4875 x 5250-5283, against
   `?B 4832,5242:4880,5278`. Moved to `?B 4840,5244:4879,5282` with its `?P`.

`tools/t.sh tl4 sameconn.py dd64e0f`: `connections identical`.
`.venv/bin/python tools/sameconn.py dd64e0f`: `connections identical`.

Not checkable (reviewer): the three load ties (`?`, AMB-026: all the new equations stay
marked); whether the west columns join the diffusion under RA (RA's edge line hides x 4722-4732
in every shot; the reading does not depend on it); the leg's top and the 17 px strip west of
the lower plate by colour (read from outlines); the long tracks were looked at at 2.7x in the
chip-2 metal shot and otherwise with the text tools; the NOR's first input still rests on the
earlier `?P 4620,4908:4642,4924`.

Round 6: no findings that change a connection.

### Round 7: full review of the second latch (2026-11-18, commit cf49979, images `review-7/`)

A fresh reviewer (Fable 5.2), briefed with the claims (the three equations, every row with its
pad and track, each diffusion and plate, the two strap metals with their four contacts, the
three ties, the enable row to the strip's edge) and told to suspect: the ring at (4684,3420);
whether the row y 3452-3472 is two polys and what the box (4722-4752, 3442-3488) is; the
vertical poly east of RA and its band; the diffusion across the gap between the two metals; the
row y 3587-3610 and the J; the ties and the plates' other connections; the buried contact at
y 3593 and the follower's contact candidates on the strap; the enable row y 2976-2996 and the
metals over it; which rows are gates over which diffusions; anything left out. 20 images
(4.8x and more, the three shots and chip 1's metal), profiles and text maps.

Checked and found correct: two polys in the row y 3452-3472, the box is field; diffusion
crosses the metal gap at y 3356, 3412, 3420, 3496, 3612, 3655 (thin dark bar; the field gaps at
y 3482, 3520, 3552, 3590 read green); no poly crosses RA at y 3587-3610, the J is diffusion
into the third VSS box, no way round either gate end; the box at y 3593 is a buried contact;
the strap x 4680-4707 is one metal and the candidates y 3439, 3499, 3619, 3676 are edges
underneath; the east strap has only its two contacts and (4868,3435) is a blemish of chip 2;
the enable row is continuous to x 4967 with no taps; the node's band is continuous across RA's
edge; all four rows cross their diffusions fully; the five bus-field pads are real contacts,
no taps at the track crossings; RA has only its three VSS contacts; nothing undrawn
(`opendiff.py`). All eleven transistors and the three equations stand.

Findings, none changing a connection, all confirmed and fixed:
1. (4684,3420) is not a metal contact on a poly pad (Ambiguities 4 has the evidence; my check:
   `textmap.py 4662 3572 4712 3614 3` shows chip 1's bright centre over the y 3593 box too, and
   my own profiles had found no hole). The `?P` pad and `?C` were joined to nothing; replaced by
   `?D 4662,3404:4703,3438`, a lobe of the node's diffusion, no contact.
2. The clear row's west piece ends at x 4724, not 4718 (`px.py row 3462`: salmon to x 4720).
3. The inverter's band under the vertical gate reaches y 3320, not 3314 (`px.py col 4800 3272
   3332 3`: edges at y 3281-3284 and y 3317-3323). Drawn y 3283-3320 west of x 4832.
4. The second VSS box's west edge below y 3510 is x 4724, not 4705 (`px.py row 3520 4696 4736
   3`: pink to x 4708, green, tan from x 4729).
5. The row y 3587-3610 ends at x 4788, not 4797 (`px.py row 3598 4770 4812 3 acid1b,acid`).

`tools/t.sh tl4 sameconn.py cf49979`: `connections identical`.
`.venv/bin/python tools/sameconn.py cf49979`: `connections identical`.

Not checkable (reviewer): the three ties (each a heavy-outlined box at the drawn place; poly
over diffusion inside not resolvable: `?` stays, Ambiguities 6); the junction of the data row
with the vertical poly x 4788-4812 lies on RA's edge line (indirect evidence only: no field
colour between them in the clean shot, one continuous south edge).

Round 7: no findings that change a connection.

### Round 8: full review of the bus field's wires and the routing channel (2026-11-18, commit 90ec4f2, images `review-8/`)

Told to suspect: the join of the row y 5233-5251 to the pad (4279,5265); the separation of the
pad (4497,5720) from the corner poly x 4533-4555; the two polys under the tracks x 4279 and
x 4321 (poly or not, contacts to the metal above, their ends, their separation, the place where
the row y 4884-4902 ends beside the west one's turn); whether each metal is one piece between
its pads with no tap; the ring at (4536,4992); rows passing under a neighbouring track or under
RA's block; which side each row leaves its pad.
Checked at 4-6x in four shots with `px.py`, `textmap.py`, `tl5_tracks.py` (both chips), row
maps, the extraction, `sameconn.py`, `ports.py` (17 images).

- Geometry only, confirmed, fixed: both under-track polys were drawn about 6 px too wide on
  the west. `px.py row 4700` and `row 4820 4262 4344 3 acid1b`: the east one is cream at
  x 4322-4334 with pink at x 4313-4319, the west one cream at x 4277-4289. Now
  `P 4319,4555:4337,4902` and `P 4276,4733:4292,4925` (the gap between them is wider than drawn).
- Comment only, confirmed, recorded (Ambiguities 10): the mark at (4683,5767) on RA's leg is in
  both metal shots, not chip 2 only as the notes said; no hole, pad or pits under it in either
  stripped shot. Not a contact as far as the photos show; what it is is not known.
- Found correct: the row y 5233-5251 joins the pad (4279,5265) (no green or khaki between in
  the clean shot, one outline in the metal shot; the chip-2 stripped shot's dark line, minimum
  84/45/31, is like the one across the side entry of the pad (4411,5676), 73/28/20); the pad
  (4497,5720) and the corner poly are apart (ground colour at x 4520-4531 in four shots), and
  the corner stops short of the metal x 4583; no contact hole on either under-track poly
  (scans at x 4274, 4279, 4284, 4321, 4327), their ends at y 4557/4905 and y 4731/4927, field
  between them at every level including (4293-4320, 4880-4930); the arm from the pad
  (4279,4571) is poly in four shots; the east poly is 8-10 px clear of the pads (4364,4590) and
  (4364,4762); every metal is one piece with no tap, the gaps on the tracks x 4279, 4321, 4411,
  4538 and 4583 are bare for 37-120 px; the corner (4318,4247) reaches `tl3`'s pad; all 17 pads
  have ring, hole and pits and their rows leave on the stated sides; the rows run as drawn, none
  steps under RA or RB, no contact at any crossing (also under the neighbours' tracks x 4409,
  4453, 4496, 4236); RA's block and leg as drawn, no diffusion under the rails; the hollow
  strips are field; nothing left untraced in the region. Extraction 0 errors both ways; the
  connection differences against the commit before are the joins claimed; the east ports meet
  `tl5`'s at 0 px.
- Could not be checked: the chip-2 stripped shot under RA and RB (fringes only: "no contact"
  there rests on the clean shot and the two metal shots); the rows west of x 4250.

After the fixes: `tools/t.sh tl4 sameconn.py 90ec4f2` ends `connections identical`;
`.venv/bin/python tools/sameconn.py 90ec4f2` ends `connections identical`.

After the round, on merging main (2026-11-18 12:46): `tl3`'s run 8 had meanwhile drawn two rows
up to x 4250 that are the west ends of two wires of this piece, the row y 5231-5250
(`tl3_w5025`, the gate of its inverter at y 5180-5300) and the row y 5190-5205 (`tl3_e4635`,
that inverter's output, which `tl3`'s notes take to this strip's pad (4278,5198) and metal
x 4279 as an open join). No geometry of this piece changed: the wire named `tl4_w5243` in the
reviewed commit is now labelled `tl3_w5025`, and an alias was added (now gone: the open join was renamed in the refresh of 2026-11-19); both
rows were in the round's claims 9 and 10 and were found to run to x 4250 as drawn.
`tools/sameconn.py origin/main` lists, beyond the joins of this piece, only `tl3_e4635` +
`tl3_e4635` on one net (`tl3_e4635` = NOT `tl3_w5025`).

Round 8: no findings that change a connection.

### Round 9: full review of the tracks' north ends, the knot and the bus lines (2026-11-18, commit d737383, images `review-9/`)

A fresh reviewer (Claude Fable 5.2), 2026-11-18 15:20 -0600. One piece: the section "The tracks' north ends,
the knot of pads y 2740-2910 and the bus lines y 2500-2740" of `trace/tl4.txt` (x 4250-4967,
y 2500-3070, and the tracks it extends south to y 4700). It was given the thirteen claims
(five tracks, the knot's pads and links, bus lines 1, 4 and 5) and told to look hardest at:
the stretch under the clean shot's debris (pad B, the pad (4648,2898), the three metals
y 2771/2812/2857 at x 4560-4690); pad A's poly path and its separation from pad E; the track
x 4496 where it crosses the two links; which line each east pad belongs to; line 5's west
end; contacts missed on the long tracks; the corner (4496,2728).

Checked (16 images, 3.5x to 6x, with `follow.py`, `tl5_tracks.py`, `px.py`, `textmap.py`):
each of the five tracks is one metal in both chips with holes only at the known pads (dark
spots at (4496,3712), (4581,3345), (4581,3470) are chip-2 dirt or poly edges); the corner
(4496,2728) turns west, bare ground between it and line 5 in both chips; no ring, widening or
hole where the track x 4496 crosses the A-B and C-D links, poly continuous under it; pad A's
poly is one Z-shaped poly, about 10 px of field from pad E in both stripped shots; pad E has
nothing west or south and its column is continuous to y 2500; pad B and (4648,2898) are
contacts (ring and bright centre in both chips, pitted pad in the chip-2 stripped shot), B's
poly comes only from the west; under the three metals at x 4600-4810 the chip-2 stripped shot
reads ghost over field, no rings; the pad (4648,2898) is separate from `tl5`'s metal corner
(4690,2901) (no metal at x 4651-4683 in both chips); lines 1, 4 and 5 followed through their
diagonals to their pads, rows separate; line 1's pad does not reach the supply metal (bare
poly at x 4926-4941 in both chips); line 5 crosses x 4250 alone, line 4's pad poly comes from
the west; both pads of the track x 4366 are contacts with rows west only. Two dark blobs at
(4917-4935, 2784-2799) and (4908-4923, 2656-2668) are in the chip-2 shots only: not layout.

Findings: none. Tool caveat it reported: `follow.py` at its default `--gap 24` jumps from line
1's pad onto the supply metal and runs 33-46 px past pad A and line 5's pad over open poly
(with `--gap 16` it ends on line 1's pad); the trace follows the two-chip metal test, not the
follower's ends. Could not check: the clean shot under the debris (that stretch rests on the
two metal shots and the chip-2 stripped shot: Ambiguity 11); the east pads and pads B, D and
(4648,2898) were seen at 3.5x with text maps and profiles, not 4x.

Round 9: no findings.

### Round 10: full review of the strip south of the routing channel (2026-11-18, commit b433fa4, images `review-10/`)

A fresh reviewer (Claude Fable 5.2), 2026-11-18 15:35 -0600. One piece: the section "South of the routing
channel (x 4250-4967, y 5790-6350)" of `trace/tl4.txt`. It was given the five claims (the two
metals from the west with their pads and rows, `tl5`'s thin metal and the pad (4929,6323), the
three legs, nothing else in the area) and told to look hardest at: whether the two rows run
unbroken under the wide metals and whether either pad's poly goes west; a contact from RC's
horizontal metal to the rows under it; the thin metal's corner and its continuation south of
the pad; the row y 6313-6333 against the row y 6281; RB's horizontal piece against RA's leg and
RC; contacts on the legs; anything left out.

Checked (11 images, 3.1x to 5x, with `textmap.py`, `px.py`, `tl5_tracks.py`, `opendiff.py`):
both metals unbroken across x 4250, each with only its pad's contact (bright centre in both
chips, green hole), pink field west of both pads, both rows straight and unbroken to x 4967
and beyond; RC's horizontal has no contact to either row; the thin metal's corner is a plain
L, its only contact the pad (4929,6323), the metal present at y 6350 in both chips, the four
rows above crossed without pads; the row y 6313-6333 one poly from x 4250 to the pad, separate
from the row y 6281, nothing east of the pad; the three legs continuous, separated by bare
ground in both chips, no contact holes (nine line scans); RB's horizontal 35 px clear of RA's
leg and 34 px of RC; nothing left out (the `opendiff.py` groups are 10-14 px green rims).
Could not check: which supply each rail is (no device here); under the wide metals the
chip-2 stripped shot shows only fringes. Outside the strip it saw that the thin metal x 4929
ends or turns near y 6370-6415 (no metal in either chip at y 6377-6409, holes at y 6390 and
y 6414).

Findings, both geometry only, both confirmed and fixed:

1. **RB's horizontal piece was drawn too thin** (y 5806-5833): the metal runs y 5805-5856 and
   lies on `tla`'s row y 5838-5858 without a contact. Confirmed: `px.py col 4850 5796 5866 3
   metal1,acid1b` (chip-1 metal bright at y 5841-5850 below the dark line of the row's edge,
   the row cream in the clean shot there, dark red at x 4735 where it is in the open). Now
   `M 4754,5806:4950,5856`. No connection changes: metal over poly, no contact.
2. **RC's horizontal top edge is y 5891, not 5882** (`px.py col 4910 5868 5952 3
   metal,metal1,acid1b`: dark at y 5877-5892). Now `M 4841,5891:4967,5942` here; `tl5`'s own
   shape (`M 5127,5912 x4967 w=60`) and port keep 5882 (handoff). No connection changes.

`tools/t.sh tl4 sameconn.py b433fa4`: `connections identical`.
`.venv/bin/python tools/sameconn.py b433fa4`: `connections identical`.

Round 10: no findings that change a connection.

### Round 11: full review of RA's supply (2026-11-18, commit c4fd478, images `review-11/`)

A fresh reviewer (Claude Fable 5.2), 2026-11-18 15:49 -0600. One piece: the four metal rectangles under
"RA's supply" in `trace/tl4.txt`. It was given seven claims (the foot; the foot and RA one
metal; the foot clear of RB; no contact from the foot to the rows under it; the vertical metal
x 4949-4995 continuous from the foot to the band with no contact; the vertical clear of the
pads west of it; Ambiguity 12) and told to look hardest at whether the dark line across RA's
top is a row edge or a gap, at contacts on the foot and the vertical, and at the vertical's
continuity.

Checked (six images, 4x to 7x, with `px.py`, `textmap.py`, `tl5_tracks.py`): the dark line
across RA at y 2993-3001 is 8 px with a minimum red of 81-99 (chip 2) and 54-97 (chip 1), the
same as or lighter than the row's north edge under the foot, against 12 px and 61-66 followed
by bare ground at the real metal edge at x 4850; both chips have metal at y 3002-3010; the
west edge line x 4730 is unbroken from y 2938 to y 3035; the clean shot is pink there with no
gap strip: the foot and RA are one metal. The foot is continuous with no ring or hole; bare
ground at y 3000-3018 between the foot and RB in both chips; the vertical metal is continuous
from the band to the foot with only row-edge lines of 8-14 px, its single-chip dark spots
without a hole in the clean shot; bare ground at x 4922-4942 beside the three pads and the
thin metal. Not checked: the band north of y 2500 and its net; anything east of x 4967 beyond
text maps.

Finding, geometry only, confirmed and fixed: **the foot's north edge is y 2938, not y 2955**
(Ambiguity 12, above). Now `M 4732,2938:4967,2997`. `tl5` draws 2955 too (handoff). No
contact on the row, so no connection changes.

`tools/t.sh tl4 sameconn.py c4fd478`: `connections identical`.
`.venv/bin/python tools/sameconn.py c4fd478`: `connections identical`.

Round 11: no findings that change a connection.

### Round 12: full review of run 11 (the join with `ck_out` and its track) (2026-11-20 12:31 -0600, commit 76eb307, images `review-12/`)

Fresh Fable 5.2 reviewer. Told to suspect: the join at x 6016 as a whole; every corner of the track in the
bottom-centre logic, above all (7103,17262) beside the other net's corner; the metal at every pad's ring;
where the metal on the pad (7641,17908) starts; the poly column and the poly row; the follower's
candidates; the join with `busl`. Checked with the two-chip metal test, profiles, text maps and views:
the join (one metal x 6008-6024 from y 6280 to 6970, longest stretch without metal 16 px, the same track
at both ends, the track x 5972 separate); all seven corners; the five pads with metal only on the claimed
sides; the column pad to pad over field; the row continuous under the rail; no stretch of 20 px without
metal on the long pieces, no ring at any candidate; the join with `busl`. Not checked: the branch north
of y 17600; the clean shot east of the pad (7641,17908) (dirt); what leaves the pad (8317,17863).

Findings:

1. **Changes a connection.** The metal on the pad (7641,17908) does not start free at x 7560: at
   (7558,17908) it turns north, runs to a corner (7557,17824), east along y 17812-17832 to x 7845 and
   north on the track x 7828-7850 to `bc3`'s pad (7840,17648), net `ck_out`. Confirmed
   (`tl5_tracks.py` on the three pieces). Fixed: the branch is drawn and the names joined.

Round 12: one finding that changes a connection, fixed.

### Round 13: fix check of round 12's fix and of the join with `ck_out` (2026-11-20 12:39 -0600, against commit 76eb307, images `review-13/`)

Fresh Fable 5.2 reviewer. Checked at 5x or more with profiles in both metal shots and both stripped
shots and the two-chip metal test. **The join with `ck_out`**: the neck between the pad (8317,17863) and
the row is poly (open-poly orange in both metal shots at y 17888-17894, x 8311-8326, plain field at the
same y either side; the clean shot's bar there dark red where the same bar over field is olive; the
flanking lines 6-8 px each, no room for a separate poly end; the chip-2 stripped shot does not decide
it); the row unbroken salmon from x 8312 to 8412 with open poly at x 8398-8406 before `eof`'s pad; the
metal lying on the row has no contact and belongs to the pad (8380,17860), which is not joined to the
pad (8317,17863) (field between); the row ends at x 8310. **The branch to `ck_out`**: metal continuous
from the pad's ring west to x 7551, north to y 17817, east to x 7845 and north to the pad (7840,17648),
every bar 8-11 px on a poly edge; no metal west, south or past either corner; no contact to
`bl0_w17687`'s row; the pad (7840,17648) a real contact. `.venv/bin/python tools/sameconn.py 76eb307`:
118 differences, all of them the four names on one net and the equations that change by that name; no
other net joined or split.

Round 13: no findings.

### Round 14: full review of the two inverters' load ties, pieces `ta` and `tb` (2026-11-29 13:46 +0000, commit 22e2e8ba, images `review-14/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of two pieces of the same build (run 13). Told to
suspect: whether the tail is one diffusion with the box across the dark lines x 4836-4848; whether the box is a
buried contact of the plate's poly at all (the 10-12 px dark band, what the centre is); anything else leaving a box
or a tail, or a tail going on south; the tail's east edge and its distance from the plate's poly and the gate row;
the clean shot inside the boxes (trap 28); whether `tb` reads like `ta`.

Checked (views at 3x, 5x and 7.5x in four shots, both pieces and `tl1`'s copy side by side; `px.py` rows and
columns in all shots; `opendiff.py`; the extraction and `unsure.py --equations`): plate and lower band one poly
(the two lines across each plate continue the strip's edges; the poly's west edge x 4846 runs straight from the
plate's top to the box's bottom); the box centres plain, not orange (chip 1 green 113-136 against 76-85 on the
band), like the control box at (4685,3812); strip and tail one diffusion (no line down x 4829-4830; the tail is
not poly and not field); the tails end at y 3880-3884 and y 5268-5270 with field beyond; nothing else leaves
(field south, east from x 4876, and west between the gate row's end and the tail; the lower inverter's plate is
12 px south-east of `tb`'s box with field between); no poly crosses a tail; `tb` reads like `ta` (one blemish at
(4879,5235), chip 2's metal shot only); the clean shot unusable inside both boxes; no undrawn open diffusion.
Could not check: poly through the dark band; the diffusion itself across the box's west ring.

Findings, both confirmed by the tracer, neither changes a connection:

1. **The comment's argument for the entry was weak** (comment only). The "pair of weak lines" is not special to
   the west side: the box's south side, which faces field, reads the same in chip 2's metal shot (77-91 down
   x 4860 at y 3882-3888; 70-83 down x 4856 at y 5268-5276: confirmed, `px.py col`). What supports the entry is the
   tail's east edge line, heavy beside the band and weak beside the centre's rows in three shots, and `tl1`'s copy,
   where the clean shot is protected by a thin metal and is tan without an edge line from the tail to the poly's
   edge (confirmed: `px.py row 4304 2695 2727 2 acid1b`, 150-204; `row 4280`, 49-84 from x 2713). Fixed: the
   comments in `trace/tl4.txt` and the Logic and Ambiguities text here say so.
2. **The poly tab's width inside each box cannot be read** (geometry only; nothing to redraw). Chip 2's stripped
   shot has the box's outline out to x 4873-4877 and y 3886-3890 (confirmed: `px.py row 3872 4866 4882 2 acid`, dark
   x 4866-4874). The tab is drawn x 4848-4866 and crosses the tongue only inside the buried contact either way.
   Recorded under "Not seen".

No shape changed after the review (comments only). `tools/t.sh tl4 sameconn.py 22e2e8ba`: `connections identical`;
`.venv/bin/python tools/sameconn.py 22e2e8ba`: `connections identical`.

Round 14: no findings that change a connection.

### Round 15: full review of the latch's two load ties, pieces `la` and `lb` (2026-11-29 14:25 +0000, commit 65853ca8, images `review-15/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of two pieces (run 14; six shapes, no transistor).
Told to suspect: at `lb` whether the node's diffusion is continuous into the box across the dark line x 4820-4822,
and whether the comparison with the two node boxes (rows y 3116 and y 3812) is sound; at `la` whether the two lines
south of the centre bound a strip of field, and whether the node's top edge is at y 4093 or y 4103; whether each
box is a buried contact of the bar's poly at all; anything else touching a box (the pocket east of `la`'s, the dim
band and the patch south of `lb`'s); the clean shot inside the boxes; whether the cell copy sits on the features
here.

Checked (nine images: views at 3x and 7x, the two controls, an overlay, mosaics of copy and master in both
stripped shots; `px.py` rows and columns in all four shots; the extraction, `sameconn.py 40998a3e` both ways,
`unsure.py --equations`): the new poly and diffusion overlap only inside the new buried contacts; both centres read
like the control box (4672,3100)'s in chip 1's metal shot (red minus green 12-35, against 90-100 on the bars),
each with 10 px of dark to its bar; at `la` the node's top edge is at y 4091-4093, not y 4103 (down x 4794 and
x 4838 the edge line bottoms at y 4092 and the strip is plain from y 4098), so the lower line hangs 10 px inside
the strip; at `lb` the east side matches the control row y 3116 number for number in all four shots, that box
does sit inside its node's diffusion, row y 3812 fits too, and south of the box the diffusion's west edge is at
x 4815-4818 (rows y 4208, y 4222), in line with the inner line; `tl1`'s master in the clean shot under W has
saddles of 145-150 (`la`) and 128-142 (`lb`) where a true edge beside it reads 81-91 and the `lb` box's south side
39-49, and chip 2's stripped shot matches the copy line for line at `la`; nothing else touches either box (field
west of both, 12 px between gate 2's end and `la`'s bar; the pocket green and closed; field south of `lb` from
y 4214; no metal); the cell copy's bar, plate and strip outlines sit on the features. Could not check: poly
through the 10 px of dark north of each centre; an opening in `lb`'s east line (inferred from geometry, the
controls and the master); the sliver's colour (every light feature here has a red west margin, the field pocket
included).

The reviewer reported no findings and two remarks on comments. Both confirmed by the tracer, neither changes a
connection:

1. **"The band is closed" does not show an entry by itself** (comment only). The line, the sliver and the second
   line are one ring round each box on the west, south and east (`review-15/la_7.png`, `lb_7.png`, 7x), and at
   `lb` the same ring faces field on the south (confirmed: `px.py col 4806 4160 4222 2 acid`, a line at y 4206, 71,
   a sliver at y 4210, 113, a second line at y 4212-4214, field from y 4216). What shows the entries: at `la` the
   flank columns (confirmed: `px.py col 4794 4080 4110 2`, `col 4838 4086 4106 2`: the edge line bottoms at y 4092,
   40-42 in chip 2's metal shot, plain strip from y 4098); at `lb` the node's west edge south of the box
   (confirmed: `px.py row 4208 4806 4832 2`: edge line x 4812-4818, diffusion from x 4820). Fixed: the comments in
   `trace/tl4.txt`, and Status, Logic, Ambiguity 15 and Not done here, say so; the run's first wording (an entry
   side differs by "a sliver and the strip beyond the line") is withdrawn.
2. **Chip 1's clean shot shows nothing the trace ignores** (no change): at `lb` it reads as at both controls
   (centre dark, inner line bright), at `la` it is bright across the upper line.

No shape changed after the review (comments only). `tools/t.sh tl4 sameconn.py 65853ca8`: `connections identical`;
`.venv/bin/python tools/sameconn.py 65853ca8`: `connections identical`.

Round 15: no findings that change a connection.

### Round 16: full review of the three-input NOR's tie and the pair's lower tie, pieces `na` and `pa` (2026-11-29 15:04 +0000, commit 66466bf1, images `review-16/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of two pieces (run 15; six shapes, no transistor).
Told to suspect: at `na` whether the tail's diffusion goes on through the dark band y 4586-4596 into the box or
ends short of it, whether the tail is diffusion and not poly, whether the plate's poly enters the box from the
east, whether `tla`'s box (2684-2708, 5237-5266) is the same build and reads as the notes say, and whether the
unexplained difference between the two places in chip 2's stripped shot matters; at `pa` whether the node's top
edge is at y 4846-4850 on both flanks and the box overlaps the node's diffusion, whether `D 4797,4851:4842,4862`
covers field or runs under a poly, whether the plate's tail crosses a diffusion, whether the box could be tied to
something north or west of it; at both the clean shot inside the boxes and the outlines placed from profiles.

Checked (seven images: `na`, `pa` and `tla`'s box at 6x in four shots, two overlays on both chip-2 shots, the
south-east corner of `pa`'s open box; the rest with `px.py` and `mat.py`; the extraction and `unsure.py
--equations`): every number of the notes' section that it measured again agrees (band, centre, side lines and
south side at `na`; frame, ring and flanks at `pa`; the three controls). At `na`: the tail is diffusion
(174-178/126-135/85-91, the leg's colour, no line across at y 4560-4582); its side lines (minima x 4811 and x 4830)
run unbroken from y 4566 to y 4612; the band y 4586-4596 is the north edge of the plate's tab carried on west (the
row y 4591 is dark from x 4808 to x 4846); the tab reaches the box's east line with no field between (row y 4604);
field west and south of the box in both chip-2 shots. `tla`'s box is the same build (tail, pocket, tab and bottom
line all at -2124,+648; `tla`'s trace has the same three items) and chip 1's clean shot there is tan from tail to
centre (saddles 136-163 against lines 38-64). The unexplained difference does not matter, in its view: at the copy
chip 1's clean shot too has only a saddle between tail and box (82-105 at y 4580-4584, against side lines 23-45),
and it reads the master's bright band in chip 2's stripped shot as W's ghost (its interpretation, not a
measurement). At `pa`: the node's top edge is at y 4848 on both flanks in three shots and fades under the box
(52-69 in chip 2's metal shot); line 2 exists only at x 4802-4830; field north (y 4808-4814) and west (x 4796-4800)
of the box, so it has no other tie; field north of the tail, so it makes no transistor; `D 4797,4851:4842,4862`
covers no field and stops short of the plate. Chip 1's clean shot puts the node's top line at y 4858-4862 right
across `pa`, the flanks included; `la` (y 4100-4102) reads the same way there and its master under W is tan across
(saddles 139-157), so it took that for rendering. Extraction: 0 errors, no transistor at either box, `tl4_w4545`
FIRM, `tl4_w4850` depends only on `?P 4620,4908:4642,4924`. Could not check: the diffusion itself through `na`'s
band in the open; poly through either box's east line; whether either box is a buried contact and not poly over
thin oxide (no photo shows it at any box); `pa` has no copy under metal and rests on its match with `la`.

The reviewer reported no finding that changes a connection and two of geometry. Both confirmed by the tracer:

1. **The lower load plate's west edge is at x 4842-4846, not x 4850** (geometry only: the load's channel is about
   5 px longer, same nets; run 15 had seen it and left it). Confirmed: `mat.py metal r 4826 4862 2 4852 4916 4`
   has the edge line at x 4844 (69-82 on the rows y 4856-4872) and poly from x 4846, and `mat.py acid rg` the same
   is red over green by 32-67 from x 4846 on the rows y 4860-4868. Fixed: `P 4845,4820:4900,4878`.
2. **The node's open box is narrower below the strip** (geometry only; outside run 15's lines): at y 4880-4898 its
   east edge is at x 4838-4840 and a pocket east of it (4842-4852, 4884-4896) is not diffusion; `D 4795,4860:
   4848,4908` covered it. No poly lies on it. Confirmed: the same matrices, rows y 4884-4896: plain to x 4834, the
   edge line at x 4838-4840 (40-59), the pocket 60-102 with red minus green 0-24 in the stripped shot, and a line
   across x 4838-4856 at y 4876-4880 (the strip's lower edge) above it. Fixed: the rectangle is split,
   `D 4795,4860:4848,4878` and `D 4795,4876:4839,4908` (overlay `r15_ov_pa2.png`).

`tools/t.sh tl4 sameconn.py 66466bf1`: `connections identical`; `.venv/bin/python tools/sameconn.py 66466bf1`:
`connections identical`.

Round 16: no findings that change a connection.

### Round 17: full review of the NOR's tie and the strong inverter's tie, pieces `nb` and `si` (2026-11-29 15:48 +0000, commit 1ab7d965, images `review-17/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of two pieces (run 16; seven shapes, no transistor).
Told to suspect: at `nb` whether the tail really is wider on the box's rows or keeps its east edge line all the
way down, whether a diffusion enters the box through the two weak lines or the box faces field there, whether the
pocket (4818-4826, 5094-5106) is field, poly or diffusion, whether the plate's poly reaches the centre, whether
`tl3`'s copy under the thin metal is this build at the stated mapping and what the clean shot shows there, and
whether the clean shot here is inverted or shows a real difference; at `si` whether the box's north band lies on
the strip or is the strip's lower edge stepping round a box on field, whether the 8 px above the box are the strip,
whether the foot's poly runs west of x 4836 and north into the box, whether the foot overlaps the strip anywhere,
what the pocket east of the box is, whether `tla`'s copy is this build at the stated mapping, and the stated
difference between the two places; at both the widths and edges of the new items.

Checked (nine images: `nb` at 6x and `si` at 7x in four shots, an overlay of each, `si`'s context and its
south-west corner, `tl3`'s `tn1` at 7x, and the copies side by side at the stated mappings, `nb_copies.png`,
`si_copies.png`; the rest with matrices at 2 px, `px.py`, the extraction and `unsure.py --equations`). At `nb`: the
tail's east edge line at x 4814 ends at y 5110 and the tail is plain at x 4814-4818 on the box's rows; the pocket
is plain and greenish, not poly, in all four shots; the box has a ring on every side and its centre lies inside
the plate's outline; field south and east (stripped shot, red minus green -6 to +4); no poly crosses the tail.
At `si`: one band of about 9 px (41 / 34 / 58) with no room for an edge, a gap and an outline; the control box
`B 4815,4705:4850,4742` reads the same (one band, minimum 35-45); the pocket is not poly; field south of the foot
(red minus green -1 to +1), so no transistor even if the foot touches the strip; the poly cannot cross the strip
(the inverter's gate row ends 8 px north). The copies: `tn1`, `tn2` and `tla`'s tie are the same builds at the
stated mappings, to 2-4 px, and the clean shot's numbers under the thin metals are as stated (`tn1`'s line
117-140, `tla`'s saddle 136). Extraction: the two loads (36/41 and 73/35) have their gates on their own outputs,
no extra transistor; `c4l_l3` FIRM; `tl4_w5068` depends only on `?P 4620,4908:4642,4924`. Widths and edges of the
items within 3 px. Could not check: poly through `nb`'s band y 5106-5114 and `si`'s south band, and the diffusion
itself across `nb`'s west zone and `si`'s north band (in no shot of these copies); the findcell scores; `tl5`'s
third copy; the inverter tie `ta` (it measured `tb` again, which matches `nb`'s west zone).

The reviewer reported no finding: nothing that changes a connection and nothing of geometry. It made three remarks
on what the notes and one comment of the trace said. All three confirmed by the tracer, and the text corrected (no
shape changed):

1. **At `nb` chip 1's clean shot is not simply inverted, and the tongue is not seen in it** (text only). It has a
   heavy line at x 4816-4818 down the tail's east side on the box's rows too, and a bright strip at x 4822-4830
   where the other shots have the two weak lines; `tl3`'s `tn2` in the open shows the same; chip 1's metal shot
   agrees with chip 2's, so it is not a difference between the chips. Confirmed: `mat.py acid1b r 4796 4850 2 5092
   5140 4` has 36-55 at x 4816 and 44-51 at x 4818 on y 5116-5132, and 137-186 at x 4822-4828 on y 5120-5124 with
   red over green by 44-57 (`mat.py acid1b rg 4810 4832 2 5096 5132 4`); the pocket reads 80-92 there. The notes'
   section, Ambiguity 17 and the header sentence now say that the tongue is seen in three shots and not in the
   clean one.
2. **At `si` "poly's colour" for the foot's lower rows west of x 4836 was too strong** (text and a comment of the
   trace). Chip 1's metal shot has red about equal to green there (98/91/53 at (4820,5398), which the tracer's own
   `px.py pt` had and did not weigh). What shows the poly is the foot's bottom edge line running unbroken west to
   x 4812 and turning north into the box's west line. Confirmed: the tracer's matrix of chip 2's metal shot has
   59-72 along y 5404 from x 4812 to x 4836 and the west line x 4806-4810 from y 5360 to y 5394. Notes and the
   trace's comment corrected.
3. **At `si` the strip above the box is thinner in chip 1** (text only): 4-6 px in its metal shot (107-120 at
   y 5354-5356), none in its clean shot (dark from y 5348 to y 5358, bright 119-171 on the band's rows). Confirmed:
   `px.py col 4818 5344 5372 2 acid1b` reads 65-83 at y 5348-5358 and 119-171 at y 5360-5366. Written into the
   notes.

`tools/t.sh tl4 sameconn.py 1ab7d965`: `connections identical`; `.venv/bin/python tools/sameconn.py 1ab7d965`:
`connections identical`.

Round 17: no findings that change a connection.

### Round 18: full review of the second latch's three ties, pieces `sa`, `sb` and `sc` (2026-11-29 16:36 +0000, commit 46bfe74f, images `review-18/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of three pieces (run 17; nine shapes, no
transistor). Told to suspect: at `sa` whether the tail is diffusion or a poly, whether its diffusion reaches the
box's centre on the rows y 3342-3352 or an edge line with field separates them, whether the plate's poly reaches
the centre through the band y 3331-3342, and whether anything undrawn lies east of the box; at `sb` whether the
arm is one poly with the plate or ends at the plate's edge under the thin metal's edge, whether the patch
(4804-4816, 3416-3420) is diffusion joined to the band or a pocket of field, and whether the box's poly could come
from elsewhere; at `sc` whether the foot's poly enters the box, whether the diffusion east and south of the box is
one with the ground under it, and whether the new `B` or `P` covers or makes another overlap; at all three the
clean shot's behaviour in the open, whether the copies in `tl1`, `tla` and this strip are the same builds and
support the readings, and the widths and edges of the new shapes.

Checked (ten images: the three places at 7.5-8x in all four shots and an overlay of each, `sa_ov.png`, `sb_ov.png`,
`sc_ov.png`; the rest with matrices in both metal shots and chip 2's stripped shot, `px.py`, the extraction,
`sameconn.py 7895f382` and `unsure.py --equations`). At `sa`: the tail is diffusion (blue 77-88 / 72-88 / 89-99,
like the patch, against poly 49-69 / 40-47 / 53-68) and no line lies where it leaves the patch; field east and
south of the box (stripped shot red minus green -13 to +9 at x 4880-4898) and 4-6 px of field between the tail and
the vertical gate. At `sb`: the box's interior is plain and only the arm (orange, blue 34-63) reaches it; the
band's top edge reads 72-75 / 60-66 / 85-89 on x 4806-4816 against 28-39 / 33-37 / 51-55 under the arm 20 px east;
the south side (line, patch, line: 61-66, 100-119, 75) matches `sc`'s side that faces diffusion (64-73, 102-113,
78), not the field stripe under the arm; `tla`'s copy is the mirrored build, tan from interior to strip. At `sc`:
the foot is orange to y 3512 with one band of 12 px to the centre; patch and bar are one diffusion (no line down
x 4830-4832); `lb` matches on the east side; 5 px of field between the row and the patch's top. All three: every
poly-over-diffusion overlap lies inside its `B`; connections identical to 7895f382; the three equations FIRM; each
box sits on its node's side of the load with no other net's poly or diffusion in reach; the new shapes fit the
photos to about 3 px. Could not check: poly or diffusion through each box's bands (in no shot); chip 1's clean
shot inside the boxes (not used); `ta`, `tb`, `nb` and `tl3`'s copy were not read again and `findcell` not run again.

The reviewer reported no finding that changes a connection and none of geometry. It made two remarks on the
notes' wording. Both confirmed by the tracer, and the text and one comment of the trace corrected (no shape
changed):

1. **At `sb` chip 2's stripped shot has a line across the arm at the plate** (text only), x 4844-4848, y 3394-3408,
   which the notes' "no outline across" did not mention. It is the ghost edge of the thin metal x 4851-4881.
   Confirmed: `mat.py acid r 4836 4858 2 3396 3406 5` has 71-98 there (the arm 130-149, the plate 144-200), `...
   3466 3487 7` has 49-62 on the same columns over field, and `... 3499 3505 3` has 68-78 where the lower plate's
   row joins its plate. Written into the notes (`sb`, "The arm is one poly with the plate"; Ambiguity 18).
2. **At `sa` "the tail's east edge line is absent" overstated it** (text and a comment of the trace). On the row
   y 3346 the two lines read 77-84 / 63-74 / 81-104, about as dark as the tail's own west edge against field on
   that row; only the heavy line (20-45) is missing. Confirmed: `px.py row 3346 4814 4822 2 metal,metal1,acid` has
   68-71 / 60-68 / 84-98 at x 4818-4820. The reviewer's support for the reading as drawn: the lines are 8 px
   apart, the inner one continues the plate's west edge, and `tl1`'s protected copy has a saddle of 150-157 at
   x 2711 against 74-138 on the rows above (the tracer's `px.py col 2711 4276 4310 4 acid1b`: 150-157 against
   110-138). Notes (`sa`; Ambiguity 18) and the trace's comment now say "the heavy line is missing".

`tools/t.sh tl4 sameconn.py 46bfe74f`: `connections identical`; `.venv/bin/python tools/sameconn.py 46bfe74f`:
`connections identical`.

Round 18: no findings that change a connection.

### Round 19: full review of the pair's two joins, pieces `ja` and `jb` (2026-11-29 17:18 +0000, commit 07123c44, images `review-19/`)

One fresh agent (Claude Fable 5.2), a full review of the batch of two pieces (run 18; two items made firm, no
transistor). Told to suspect: at `ja` whether the dark line at y 4690-4696 hides a gap between two polys instead
of being a diffusion edge under one, whether what lies east of the metal pad's ring is the pad's poly, whether the
strip's south edge is at that line, whether anything else leaves the plate or the pad, and whether the copies
named in other packages are the same build; at `jb` whether the column starts at the pad or is a separate poly
ending short of it, the registration of the shots, another driver for the column (its south end and flanks), and
whether the pad's east exit is itself a join; at both, whether the photos support firm at all.

Checked (eight images; `px.py` profiles, overlays, the extraction, `unsure.py --equations`): `ja`: line S is one
line in both metal shots down x 4888, 4892 and 4896, equal in width and depth to line N, orange on both sides (the
trace comment's numbers reproduce); the pad's east part is poly over field (green 102-119, like the plate north of
line N), salmon to x 4897 in the clean shot; nothing else leaves the plate or the pad, and a real 13 px gap (pink,
192/117/127) separates the pad from the stub at y 4738-4750; a pinkish 4 px tint under the pad in the clean shot
(176/100/102, y 4698-4702) is a colour fringe (chip 1's metal shot has orange there, the mirrored copies have
none); the copies in `bl0`, `tc2` and `lc2` by overlay and both of `lc3`'s by profile are the same build with the
same single line. `jb`: the clean shot is flat salmon through y 4904-4918 at the column's width; chip 2's stripped
shot has one 8 px line at y 4912-4918 where chip 2's metal shot is orange from y 4916; registration within 2-3 px;
the east exit reads the same; no other driver (both flanks and the south end are field; rows 4, 5 and the NOR's
row end at x about 4785 with field beyond; row 5 is separate from the leg's gate, field x 4788-4798). The three
equations are as claimed and firm.

Findings, none of which changes a connection:

1. **The clean shot's dip at y 4922-4926 crosses the whole column, not "x 4626 only"** (the trace comment and the
   notes): 81/51/33 at (4628,4924), 99/58/42 at x 4630, 94/42/32 at x 4634, against 120-141 further south, red
   throughout; and it matches the margin's bar on a certainly continuous poly (gate 1's row beside the metal
   x 4626, 76/56/49 at (4648,4718) against 140/82/57 beyond). **Confirmed** (`px.py col` at x 4624-4640, y 4916-4942;
   `px.py row 4718 4630 4672 3`): my "none at x 4634 and x 4638" was wrong (at x 4638-4640 the dip lies 8 px
   further south). A statement, not a shape: the comment and the notes corrected; the reading (the protected
   margin's bar) is as it was and now has its control.
2. **A closer control for a real gap**: the column's foot to the pad of `tl4_w5068` (x 4624-4636, y 5034-5050),
   two edge lines 16 px apart with plain ground between in all four shots, which also shows that the column is not
   joined to that pad. **Confirmed** (`px.py col 4630 5020 5062 2 all`); added to the notes. Nothing drawn changes
   (the trace has the two apart).
3. **Outside the pieces, geometry**: the south edge lines of gates 4 and 5 are at y 4906-4908 and y 4949-4951,
   drawn at 4900 and 4946; the NOR's gate 1 row is drawn to x 4792 and its salmon ends at x 4785. **Confirmed, and
   more** (`px.py col 4700`, `col 4716`, `col 4740`, `col 4764`, `row 4877`, `row 4904`, `row 4920`, `row 4948`,
   `row 5022`): the edge lines are where the reviewer says west of RA, and under RA each row lies 5-8 px further
   north (row 4 from RA's west edge, row 5 from x 4755). Fixed: each row drawn as two rectangles, the NOR's row to
   x 4786 (Logic, "The pair's two joins", last paragraph but one; overlay `r18_fix_rows.png`). Sizes of two
   transistors change (gates 24-28 px long, were 20-21); no net and no equation.

Could not be checked (the reviewer's list): line S's own 8 px, dark in all four shots; chip 2's stripped shot
gives nothing at `ja` (one 14 px dark stretch under the pad, RB's ghost east of it), so `ja` rests on the 12 px
window east of the ring in both metal shots and on the clean shot; poly through the east line of the box on the
upper leg (x 4845-4852), on which the tie also depends (run 4's `B 4815,4705:4850,4742`, the control of runs
15-16; not this run's piece); chip 1's second stripped shot was not used.

`tools/t.sh tl4 sameconn.py 07123c44`: `connections identical`; `.venv/bin/python tools/sameconn.py 07123c44`:
`connections identical` (2,528 nets, 4,931 transistors, 0 errors, 0 warnings).

Round 19: no findings that change a connection.

### Round 20: full review of the upper node's unused output box, piece `lo` (2026-11-29 17:58 +0000, commit 3e69f968, images `review-20/`)

One fresh agent (Claude Fable 5.2), a full review of the one piece (run 19; one uncertain item replaced by three
firm ones, no transistor). Told the claims (no contact of the metal; a buried-contact box on the node's diffusion
with a closed poly stub; nothing leaves it; the build of the lower node's box and of the pair's closed stub; no
connection rests on it; the extraction unchanged) and told to suspect: a metal contact after all (the bright centre
in a dark ring), a poly leaving the box on any side, above all under the metal and at the corners, or a branch of
either poly row towards it; whether the outline x 4658-4662 is a poly stub's end, a diffusion's edge or something
else, and whether firm poly is supported; a transistor made or missed at the box; whether the west column joins the
node beside the box or only through it; whether the metal is one metal across the box; anything undrawn in
x 4630-4730, y 3380-3460.

Checked (13 images at 6x and 7.5x in the four shots; `px.py`, `textmap.py`, `tl5_mat.py`, `tl3_thin.py`,
`tl5_tracks.py`, overlays with every trace file outlined, `sameconn.py`):

- Not a contact: the box is the twin of the lower box (4690,3593) in both stripped shots; the real contacts
  (4690,3247) and (4690,3703) are wide pads with pits in chip 2's stripped shot and a green hole in the clean shot;
  the clean shot's red minus green is lowest at -8 here, -14 at the lower box, -36 to -40 and -29 in the contacts'
  holes.
- One metal across the box: `tl3_thin.py 4679 4707 3380 3460 --thr 150` has the metal dark across its full width
  only for 12 px (y 3402-3413) and 8 px (y 3429-3436), with full-bright metal between (220-230 in both chips).
  (`tl5_tracks.py v 4692` reports 38 px without metal, but that line misses the bright centre, x 4678-4690; on
  x 4684 and x 4688 the stretches are 11-13 px.)
- Nothing leaves the box: west, plain ground from y 3394 to y 3445 in both metal shots (`px.py col 4652`; blue
  77-84 and 69-85) between the two rows' edge lines, no branch from either row; north, the clean shot is pink
  field on x 4676-4694, y 3386-3398; south, uniform tan on y 3442-3448; east, the strip is uniform tan with no poly
  band.
- The stub: the outline x 4658-4662 is rounded at both corners; **the band at x 4666 is red-brown in the clean shot
  (111/76/56) and in chip 1's metal shot, like the lower box's real row at the same x (106/61/41)**: firm poly is
  supported, and no reading of it changes a connection. (This is more than I had: my notes say the band's colour
  is not readable, from the two metal shots. My check, `px.py pt 4666,3414 4666,3420 4666,3426 4666,3592
  acid1b,metal1`: clean shot 115/83/62, 114/84/66, 84/82/54 on the band against 111/89/53 on the lower box's row;
  chip 1's metal shot 70/52/28, 71/50/25, 59/42/28 against 87/52/23. As the reviewer says on two of the three
  rows; the band is still only 4-6 px wide.)
- The column joins the node beside the box: the strip x 4704-4710 runs from y 3390 to y 3448 with no line across it
  in either stripped shot or either metal shot; the box's east and south ring lines are weak (131-145 against 45-87
  for the node's west edge north of the box), so the box is on the same diffusion.
- The extraction: `sameconn.py 7ef1f8b7` says connections identical for the package and for every trace file; no
  transistor at the box, the stub's overlap with diffusion lies inside the `B`.
- Nothing undrawn in the region.

Findings: none.

Not fully checked (the reviewer's list): the node's strip joining the node's main body across the gap between the
two metals (x 4712-4728) is run 6's geometry, which claim 5 presupposes; sanity-checked only (the clean shot's dark
bar runs exactly y 3398-3440 with green field directly south, both metal shots have a bottom edge line across the
gap at y 3438-3442, chip 2's stripped shot separates weakly: red minus green 40-69 against 17-35 on field rows of
the same gap). The poly inside the box and the diffusion under the stub cannot be seen; neither decides a
connection. The notes' correlation figures were not re-derived; `unsure.py --equations` and `findcell.py` were not
run.

Round 20: no findings.

## Not done

- **After run 19: the strip has no uncertain item left** (`grep -c '^?' trace/tl4.txt`: 0). Read at their own
  places: the two inverters' ties (run 13), the latch at y 3906-4390 (run 14: its cells' own uncertain tie items
  stay in `tl1`'s cells, with the firm ties on them), the three-input NOR's tie and the pair's lower load's tie
  (run 15), the tie of the NOR at y 4990-5170 and the strong inverter's (run 16), the second latch's three ties
  (run 17), the pair's plate-to-pad join and gate 5's column (run 18), the upper node's unused output box, which
  was the lobe (run 19). The methods, the controls and the numbers are under Logic, the sections "... read at
  their own places" / "at its own place".
- **Gate rows' lengths, sizes only** (from review round 19): the pair's rows 4 and 5 were drawn 6-7 px short
  (20-21 px, real 24-28) and are redrawn; the pair's rows 1-3, the NORs' rows and the second latch's rows were
  not re-measured. The edge lines in the two metal shots decide a row's length where it is in the open or in a
  metal's margin (trap 28); under RA the clean shot's salmon band does. No net and no equation depends on it.
  **Measured in run 19, read-only** (`cache/scratch/tl4/r19_gatelen.py`: the darkest point of each of the two edge
  lines across the gate, on the channel's centre line, both metal shots, all 33 pull-downs of the strip): the two
  lines are 26-29 px apart at every gate, and the rows are drawn 18-24 px. The difference is one edge line's
  width, the same everywhere: the rows are drawn to the inside of their outlines, and rows 4 and 5 are now the two
  drawn to the lines' centres (27 px). A convention, not a misreading of single rows; nothing was redrawn.
- AMB-034's other two items (the mark at (4683,5767) on RA's leg, Ambiguity 10; the field box (4722-4752,
  3442-3488), Ambiguity 5) are as they were: not drawn, not looked at in run 19.
- Not looked at in run 16: the third copy of the strong inverter's load, in `tl5`'s strip at about (5050,3072)
  (findcell 0.51 in the metal shot, 0.61 in the clean shot, turned by 180 degrees).
- `ck_out`'s track x 7840 north of `bc3`'s pad (7840,17648) (`bc3` draws it to y 16640; the follower ends
  (7837,16386)); `eofw`'s open poly east of the corner pad (7446,8732) into `cdp3`'s gate column: more
  loads of the clock, in other packages' ground.
- West of x 4250 (`tl3`'s strip): where the rows of `ck_out` at y 2810, of `tl5_w4937` at
  y 2641 and the metals of bus lines 1 (y 2512) and 5 (y 2685, with its pad (4236,2683)) go;
  the rows y 5457 and y 5718.
- North of y 2500: the poly column x 4534-4550 of `tl4_w4068` (seen to y ~2165 under the wide
  band, `g8_col.png`). East of x 4967: the row y 2542-2560 of bus line 1 (`sl_eq_r5_n`).
- RA's supply east of x 4967 and north of y 2500: the east part of the vertical metal
  (x 4967-4995, `tl5`'s strip) and the band (y 2180-2507).
- South of y 6350: the three rails' legs and `rst_c`'s thin metal go on. West of x 4250:
  the metal y 5939 (`tl3_w3982`) and the row y 6323 (`rst_c`).
- The bus field's crossings were looked at only where a wire of the seventh or eighth run
  passes; the tracks between y 4320 and y 5440 were tested as each unit's run needed them.

## Corrections from `tl3` (coordinator, from the handoffs of 2026-11-18, second batch)

- Where this file has `rst_ck` as a "row from the west across the bus field": it is the row of
  `tl3`'s track A pad (4146,4510), net `rst_ck` (the east column's distributed line:
  latch C's enable, an input of e3 and e5).
- Ports: the rows at x 4250 (y 5412 `tl3_w5025`, 5457 `c4l_l3`, 5500 `tl3_w4546`, 5631 `rst_ck`) are
  drawn on in `tl3`; the wire `tl3` called e5240 is `tl3_w5025` (latch B's inverted output) and `tl3_w4546` is
  `tl3_w4546` (`tl3`'s NOR 3); aliases in `trace/tl3.txt`.
- AMB-034 records Ambiguities 4-7 and 10 of this file.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- Bus line 1 (`sl_eq_r5_n`), "source and loads not known": it is `sl_eq_r5_n` = NOT `sl_eq_r5` (`eof`);
  west of x 4250 it is `sl_eq_r5_n`.
- `c4l_l3` ("crosses the foot to a pad (4040,5458) and goes south on a metal, not followed") is the
  4-bit counter's L3 line `c4l_l3` (`tl3` run 11).
- `rst_a` (the clear of four latches) is a buffered copy of the reset NOR(`lpstb_b`, `res_b`)
  (`rst_a`; `eof` run 2).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The enable's poly north of y 2500 ("seen to y ~2165") ends on the pad (4540,2098) and is one net with the data of `tl1`'s third latch (the row y 3333 of `tl1`; `tlb` run 1, firm; also the enable of `tl5`'s latch b).
- The input of the inverter that makes `rcs_e3` (the row y 3850; "the south bus line x 5412, not followed") **is `bd1_n2`, the output of `bd1`'s latch on R4's match** (`eof` run 14, piece `n2n`, and `busl` run 7, piece `n2`: drawn end to end, no uncertain item on the join): `rcs_e3` = NOT `bd1_n2`.
- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn.
- `rcs_x1` = NOT `lc1_w7170`, and `lc1_w7170` = NOT `rst_c` (`eof` run 13, piece `rc`, firm): the clear of the step logic's five latches is the reset, two inverters later. Where these notes call its source open, it is found.

## Corrections (coordinator, from the handoff of `bl0` run 12, 2026-11-20)

- For the record (nothing here was wrong): the thin metal inside the L of the clock's metal at x 7103, y 17305-17866 and along y 17866, and the metal along y 17866 / 17824 between the pads (7602,17866) and (8272,17821), south of `bl0_w17687`'s row and north of the clock's, are one wire, `h_eq_r1_n` (`bl0` run 12).

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoff of `tl5` run 5, 2026-11-29)

- Logic, "The NOR's tie and the strong inverter's tie" (run 16), and Not done (runs 16-19): "A third copy [of `si`]
  ... lies in `tl5`'s strip at about (5050,3072) and was not looked at". It is `tl5`'s top inverter's tie, read at
  its own place and drawn firm by `tl5` run 5 (Matt Godbolt; `B 5033,3054:5054,3077`, `notes/blocks/tl5.md`, "Run
  5", piece `ti`), with `tla`'s tie of `sl_l3`'s load, its mirror image at the same y, as the control. So
  `rc_l3` = NOT `tl4_w3113` is firm.

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- The enable of this strip's upper latch (and of `tl5`'s latch a; the wire `tl5` called w3505), wherever its source is
  called open: it is `clk_lc` = NOT `ck_out` (`eof` run 79, piece `en`; firm, no uncertain item), from `cdp3`'s inverter by
  `lc2`'s metal x 6168 and `tl6`'s port (5972,6350).
- `tl4_w4068`, the enable of this strip's latch whose output inverted is `c4l_l3`: its driver is the inverter below
  latch C of the left-centre strip, `tl4_w4068` = NOT `lc2_w8822` (`eof` run 77; marked, AMB-072). Read from the
  equations, not simulated: the inverse of `lc_step` half a clock late, so the latch is open except during the late
  step pulse.
- `rc_l3` = NOT `tl4_w3113` (firm) is the row counter's line L3 and the data of `bc2`'s latch unit a (`eof` run 75).

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The pass-gate line of `c4l` (this file's gab line of the 4-bit counter) has a driver (`eof` run 99): `tl4`'s thin metal x 4929 turns east 35 px below its pad (4929,6323) onto
  the metal y 6371, which is `rst_c` (the reset copy, NOT `rst_n`). So in each bit of `c4l` the reset pulls `_m` to vss
  (as `rst_cnt` does in `hc`, `rc`, `hsw`; the cell's node b is vss: `mra` run 7, 2026-12-10); `tcw_o3550` = NOT `rst_c`; `tl5`'s latch c is cleared by
  the reset. The line had a name of its own until the refresh of 2026-12-10 merged it into `rst_c`: where this file
  says that line "has no driver", read this.
- `tl4_w5068`'s one load in the top-right row is the pull-down (14870,3756) of the inverter `eof_w14845`; it has no
  contact on the four cells of `tr1`'s row it crosses (`eof` runs 88, 89, 103; the wire has no uncertain item).
