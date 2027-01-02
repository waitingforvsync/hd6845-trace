# tla: top-left logic, the gate cluster x 2450-3100, y 4600-5320 and its bus

Serial work, started 2026-11-15. Trace: `trace/tla.txt`. Views: `cache/scratch/tla/`.

## Names

In this note `in1`, `in2`, `in3`, `e3`, `e4`, `w2`, `c1`, `a2`, `b1`, `x1` are the signals
`rcs_in1` ... `rcs_x1` (`rcs_` = row counter step logic), `m2` is `rcs_cond_n`, and the
step signal is `rc_stepreq_n`. Bus line letters (A-G) and unit names are places, not signals.

## Status

As of run 18 (2027-01-02). `trace/tla.txt` holds the row counter step logic's first cluster (x 2440-3130, y 2940-5640:
the rail gates and loads on R1, R2 and R3, the pull-down column east of R3, the selector on `r3_hi_zero`), three units
in the middle cluster's east column (x 3815-4125, y 3300-4170), `clk_tl`'s driver at (2530-2845, 7840-8000), the bus
pieces and thin metals W and E, and the wires that leave them: 56 transistors on its own diffusion, extracted with no error. Nothing of the
file's own is undrawn (run 14); its only uncertain items are thin E's ten `?M` stretches (AMB-032), which the photos
do not decide.

Re-read items done for this file, none of which changed a connection: R16 (runs 15, 16: every gate in the open, in
the chip-2 shots; sizes corrected), R20 (run 17: all 121 contacts are contacts, no thin metal ends free), R105 (run
17), **R24** (run 18: the dark bar in the gap between bus lines A and B is the gap's own, on every row that crosses
it, and both chip-2 shots have the four rows through; the halo under the thin metal x 2283 is in chip 1's clean
shot alone) and **R61** (run 18: the fourteen load ties of runs 6-9 each pass the flank test, or the free-end
control where the tail is as narrow as the box; `rcs_in2`'s in the clean shot only). Records: "Run 15" to "Run 18";
"Review", rounds 18-23.

## Earlier runs' status lines (runs 1-14: history, each superseded by its run's section and by Status above)


Twenty-one gates and one latch traced and extracted (62 transistors, no errors) in the first and middle
clusters; the rest is surveyed only. The first cluster runs from y 2940 to y 5330. Added
2026-11-17: the west column y 3170-3590 (a selector and its inverter, below), the north end of
thin metal E, and a second transistor on `rcs_u3425` whose gate has no connection found.

**Run 2 (2026-11-28): the three units in the middle cluster's east column are re-read (R40)**: `rcs_mu` = NOT
`ra_eq_r9` has its load now and is firm, `rcs_in1` = NOT `rcs_mv` is firm, and three pull-downs drawn on field are
drawn where they are (units A and C are rail gates; unit B's column is x 4072-4108). See "Run 2" at the end; the
lines for `in1`, `rcs_mu` and `rcs_mn3852` in the table below are as first read and are superseded there.

**Run 3 (2026-11-28): the units on the columns beside R3 and R1 are re-read (R40's second half) and found as
drawn**: the fifteen pull-downs of the east column and the two of the west column are where this file has them, no
gate row runs on under a rail, and the one uncertain item among them, the VSS join at (3020,3500), is drawn firm
(`rcs_b1` is firm now). See "Run 3" at the end.

**Run 4 (2026-11-28): the cluster's rail gates are re-read (R23, R42)**: no connection changed; six pull-downs
changed width. The step gate's three are 69, 69 and 70 wide (were 52, 52, 38: the box under R3 runs on west to thin
metal E, and gate `in3`'s pull-down has a second part east of the rail); `rcs_w2` and `tla_w3505` under R1 are 44
(were 54, 57); the pull-down of `clk_tl`'s driver at (2626,7908) is 66 (was 52: a second part west of its rail). See
"Run 4" at the end.

**Run 5 (2026-11-28): the last rail-edge units are re-read (R23, R42, R32(b), R32(d)), and the gate called
the gate `tla` called iso2958 has a feed.** Its stub turns west as a foot at the height of the arm of `rcs_b1`'s load plate and
reaches that arm's tie box: drawn joined through one uncertain piece, so **`rcs_u3425` = NOR(`rcs_bc3460`,
`rcs_b1`) (marked), a cross-coupled pair with `rcs_b1`** = NOR(`rcs_x1`, `rcs_a2`, `rcs_u3425`), as `tl3` reads
its mirror image of the pair (AMB-030). **The step formula below assumed that gate low and is superseded by the
one in "Run 5"** if the join is real. The transistor's diffusion link is firm now. The AND-OR-INVERT's stack under
gates g1 and g2 is one diffusion x 2971-3040 across the gap (69 wide; drawn 56), the two bands bent; same nets. See
"Run 5" at the end.

**Run 6 (2026-11-28): the six loads between R2 and R3 that were drawn as "the standard one" are read at their own
place (R32(c), R32(d), R30), and thin metal E is drawn in pieces (R41).** Five ties are as drawn (`rcs_c1`,
`rcs_u3288`, `rcs_cond`, `rcs_cond_n`, `rcs_in3`). **The sixth, `rcs_bc3460`'s, is built differently**: the tail, tab
and tie box drawn below its plate by analogy are not there (field), the plate is 33 px shorter, and the tie is a box
on the plate's top edge, on a tongue of the node strip that runs west under thin E. Same nets, same equation. Thin
metal E is uncertain (`?M`) at the ten places where neither metal shot shows it, so that the selector's gates are on
the wire from the far side of the die only through those. No connection changed. See "Run 6" at the end.

**Run 7 (2026-11-28): the three loads that are not of the standard build are read at their own place (R32(c)-(e),
R30).** The step gate's load tie is not where it was drawn uncertain (a box on the node strip at (2885-2908,
4958-4996): that is plain strip): **it is a buried-contact box on the plate's top edge**, x 2857-2887, y 4960-4987,
with a short tongue of the node strip into it, the build run 6 found at `rcs_bc3460`. Drawn firm, so
**`rc_stepreq_n` = NOR(`rcs_in1`, `rcs_in2`, `rcs_in3`) is firm**; the load is 36/36 (was 29/30). `rcs_n4200`'s
load and `rcs_u3425`'s pad tie are as drawn in their connections (outlines corrected). The step request's exit box
and gate `in3`'s row, 6-9 px apart, are two separate lines. No connection changed. See "Run 7" at the end.

**Run 8 (2026-11-28): the three north loads east of R1 are read at their own place (R32(c)-(e), R30), with thin
metal W over them (R41, y 3020-3540).** The two uncertain ties are as drawn in their connections and are firm now:
the top unit's (a box under thin W at (2685-2710, 3052-3076), open to the node's strip on its south side, the
plate's band on its north edge), so **`sl_l3` = NOT `rcs_u3288` is firm**, and the inverter's (**a box on the
plate's bottom edge**, x 2712-2748, y 3250-3277, with a tongue of the tail into it from the west: the build of runs
6 and 7 upside down), so **`tla_w3505` = NOT `r3_hi_zero` is firm**. The selector's load is as drawn (it is 35/37,
was drawn 43/42) and its diffusion is one piece through the gap between R1 and thin W. Thin W is uncertain (`?M`) at
four places. No connection changed. See "Run 8" at the end.

**Run 9 (2026-11-28): the two south loads east of R1 are read at their own place (R32(c)-(e), R30), with thin metal
W's lower piece (R41).** `rcs_w2`'s tie is not where it was drawn by analogy (a box under thin W): **it is a box on the
plate's bottom edge east of W**, x 2712-2748, y 5074-5099, with a tongue of the node's tail into it from under W, the
build run 8 found at `tla_w3505`'s. Same nets. `rcs_in2`'s tie is as drawn: the standard build of the loads west of
R3, mirrored. Both loads are 28/53 (were drawn 18/53 and 17/53). Thin W's lower piece is drawn from y 4950 to this
file's south edge at y 5640 (was y 4940-5330), uncertain (`?M`) over `rcs_in2`'s tie box; **neither drawn end is an
end of the metal**, and the stretch y 4000-4950 between the two pieces is still not drawn. No connection changed. See
"Run 9" at the end.

**Run 10 (2026-11-28): thin metal W is drawn through between its two pieces, y 3527-4950 (R41, R38).** It is one
metal 13-15 px wide with no pad, no side arm and no hole over `tl1`'s units; neither metal shot shows it at ten places
(over `tl1`'s tie boxes, its inverters' boxes, a strip's edge and a gate row's end), which are drawn `?M`. So **the
lower piece (label thin_w) is on the inverter's output (label u3288_n) now, through uncertain metal only** (by an alias of the one label onto the other): the
one connection this run changes. No contact of W is found anywhere between its contact (2738,3027) and y 5640. At the
two tie boxes where `tl1` left a contact of W open, the box lies west of W and is seen in the open. See "Run 10" at
the end.

**Run 11 (2026-11-28): the gate rows' ends on the bus pads, the bus pieces' ends and the tracks are re-read (R32(a),
R38, R29), and found as drawn.** Each of the sixteen rows that this file draws under a bus metal onto a pad of bus lines
A-G is poly in every gap it crosses and ends on its pad; so are the rows of the west bus and of the middle cluster's
bus. Every bus piece ends on pads with contacts where this file has them, with no side arm and no contact that is not
drawn (the four on the middle cluster's tracks that this file lacks are `tl3`'s). The link between bus line B's bottom
pad and bus line D's top pad (`clk_tl`) is one plate about 46 px tall, not a row; bus line G lies 6 px east of where it was
drawn; the row y 5318-5338 was drawn 6 px high. No connection changed. See "Run 11" at the end.

**Run 12 (2026-11-28): the last re-read items that name this file are worked through (R39, R11, R19, R33), and found as
drawn.** No poly of this file runs on beyond its drawn end (every end measured), nothing lies undrawn under or beside
its rails (views with every package's trace outlined), no large open diffusion is undrawn in the whole region, both
pads that two metals of the trace reach are joined as drawn, and the middle cluster's rails end where they are drawn or
are carried on by `tl3`. **The two "boxes without a poly" are drawn**: each is a buried-contact box on a gate's node
with a poly cap that joins the node to nothing (the east column's has a tab of 16 px with a closed end; `tl3`'s mirror
image of that unit uses the same box, AMB-030). Outlines corrected at four places. No connection changed. See "Run 12"
at the end.

**Run 13 (2026-11-28): the two wires that left this file south are followed to their ends.** Thin metal W runs on
over `tl1`'s third latch (four more uncertain stretches) to a pad with a contact at (2697,6413), whose poly row runs
860 px east into the piece `ur` draws to the top of the scan line counter's L3 line: **`sl_l3` = NOT `rcs_u3288`,
through W's uncertain stretches only**. `c4l3_co`'s thin metal ends 20 px south of `tl2`'s piece on a pad, a poly row
and a second thin metal lead to a pad whose poly lands on the carry blob of the 4-bit counter's top row: **`c4l3_co`
is `c4l3_co`, with no uncertain item, so the selector is `tla_w3417` = NOT((`r3_hi_zero` AND `c4l3_co`) OR (NOT
`r3_hi_zero` AND `amr_eq_r3`))**. See "Run 13" at the end.

**Run 14 (2026-11-29): the outlines "seen in passing" in runs 4-8 are measured, and the supply metal at the foot of
the cluster's rails is drawn.** Of the outlines, three are changed (thin metal E is 14 wide, not 20; the arm of
`rcs_b1`'s plate ends 5 px higher; node N of the AND-OR-INVERT is an L, its west part under R3 beginning 18 px lower)
and four are as drawn (what the earlier runs noted was the interior between the edge lines, or a thin metal's
protected margin). The supply metal of the strip y 6350-6560, which no file drew: R1 and the ground rail x 3284 run
through to the left array's rails, R1 links east to the array's ground rail x 3021, and **rail R2 (VCC) ends at
y 6461 and is fed by a link from the array's VCC rail x 3110**. No connection changed. See "Run 14" at the end.

```
rc_stepreq_n = NOR(in1, in2, in3)        the row counter's step request (active low)   (2975,5035)
in2        = NOR(w2, e4)                 west column                                   (2571,5197)
in3        = NOR(e3, e4)                 east column                                   (3046,5197)
w2         = NOT c1                      pull-down under rail R1 itself                (2625,5066)
c1         = NOR(a2, b1)                 east column, top of the cluster               (3046,3115)
b1         = NOR(x1, a2, rcs_u3425)      east column; third pull-down west of the rail (3046,3590), (2920,3628)
rcs_u3425  = NOR(rcs_bc3460, rcs_b1) inverter; its output goes by a strap to b1's third gate. rcs_b1 is a
                                         gate poly with no connection found (2958,3481): see "The west column" below
                                         (run 5: its feed is believed to be rcs_b1's load plate: NOR(rcs_bc3460, rcs_b1))
tla_w3417  = NOT(r3_hi_zero AND c4l3_co OR tla_w3505 AND amr_eq_r3)   west column, selector (2626,3418)
tla_w3505  = NOT r3_hi_zero              west column, rail gate under R1               (2626,3243)
sl_l3 = NOT rcs_u3288              west column, top unit: rail gate with a strong load; drives thin metal W (2626,3112)
rcs_bc3460 = NOR(e3, e4)                 a second copy of in3's function               (3046,3892)
rcs_cond_n = NOR(in2, in3)               "m2": the step condition inverted              (3046,4765)
rcs_cond   = NOT rcs_cond_n              inverter on the column above; on bus piece A3   (3046,4636)
rcs_cond_inv <- rcs_cond while clk_tl  pass transistor latch (AMB-009)                (3046,4546)
rcs_u3288  = NOR(rc_l3, rcs_bd3330)                                                (3046,3288)
rcs_n4200  = NOT(rcs_cond AND clk_tl OR rcs_x1)   AND-OR-INVERT under the rail (3008,4200)
in1        = NOR(rcs_mu, rcs_mv)         middle cluster                                (4081,4072)
rcs_mu     = NOT ra_eq_r9              middle cluster, inverter                      (4050,3374)
rcs_mn3852 = NOR(?, in1)                 middle cluster; second gate not read
```

Put together, taking `rcs_b1` as low (b1 = NOT x1 AND NOT a2 AND NOT e3 AND NOT e4, so c1 = NOT a2 AND (x1 OR e3 OR e4)):

**step = in1 OR ( NOT e4 AND NOT (e3 AND a2) )**

and `m2` = e4 OR (e3 AND a2) is the complement of the bracket. `x1` cancels out of the step
(it still matters for `c1`, which also leaves the cluster westwards on the poly y 2985).
So: while `e4` is high only `in1` can step the row counter; while `e4` is low the counter
steps unless `e3` and `a2` are both high.

(Before the third pull-down of `b1` was found, on 2026-11-16, the formula read
`in1 OR (NOT e4 AND ((x1 AND NOT a2) OR NOT e3))`. That is superseded.)

What the inputs **are** is not known. None has reached a named signal yet:

| Signal | Followed to |
|---|---|
| `e4` | **17,000 px, all drawn, driver not found.** Bus line C middle piece (x 3196, y 3944-5677), east along y 5677, south at x 3527, contact (3565,5848), poly east along y 5847 to x 5285, south as line 5 of the poly bus x 5100-5290 to y 6850, diagonally to (5560,7122), east to a contact (6140,7124), metal east along y 7084, south at x 6769, contact (6730,8275), poly under six horizontal metals, contact (6730,8580), metal diagonally to x 6558, south down the left bus field (two steps west: x 6471 from y 9848, x 6300 from y 11880, x 6236 from y 12772), east at y 14528 to a contact (6411,14526), poly east to a contact (7012,14522), metal south to a contact (7055,15345), poly to the gate of a pull-down under the rail x 7290-7345 at (7317,15435) in bc1's untraced left column. **Five loads, all gates** (four in this cluster, one in bc1). See "The chase of e4" below |
| `e3` | bus line E, one piece y 2710-5166 with three contacts: (3283,5152) gate of in3; (3283,3852) a second gate (below); top (3283,2725), from which a poly runs east along y 2715-2735 to a pad (4270,2725) and a metal runs on **east along y 2718-2738** (pieces seen to x 5366; the three metals at y 2640, 2683 and 2728 run east in pieces, with cross-unders at the rails, as far as x 11700-12050, but tc1's notes show that pieces on one y are different nets) |
| `a2` | bus line A piece A2 (y 3166-3778): contacts (3108,3180) gate of c1, (3100,3632) gate of b1, (3103,3762) a poly that leaves **east along y 3752-3770** |
| `x1` | poly y 3538-3556 from the **east**, across the whole bus without a contact |
| `in1` | bus line G (x 3369, y 2754-4952), top contact (3368,2768), poly east along y 2768 to a contact (4225,2765), metal east and **south at x 4268-4290** (profile: unbroken to about y 4072; contact candidates at y 3898 and y 4090): into the middle or right gate column |

More of the east column (added 2026-11-16, extracted):

```
rcs_bc3460 = NOR(e3, e4)          unit at y 3892: a second copy of in3's function; its output
                                  goes up bus line C's upper piece to the unit at y 3425
rcs_u3425  = NOT rcs_bc3460       = e3 OR e4. An inverter: one pull-down, nothing above the node.
                                  Its load and its destination are in the dense part west of the rail
rcs_u3288  = NOR(rc_l3, rcs_bd3330)   unit at y 3288. Output up bus line C's top piece and west
                                  along y 2728 to about x 2822 (not looked at). rc_l3 comes from
                                  the east; rcs_bd3330 is a piece of bus line D (y 3330-4380)
```

Bus pieces now drawn: A1, A2, B (two pieces), C (top, upper, middle), D (y 3330-4380),
E (one piece y 2722-5158, three contacts), G upper.

**Where `in1` comes from (2026-11-16, extracted).** `in1`'s metal (bus line G of the first
field, the poly y 2768, then down the second bus field at x 4268-4290) ends on the output
of a unit of the **middle cluster** (x 3450-4110, the same construction 1042 px east: VCC
rail x 3824-3868, thin metal x 3948-3962, VSS rail x 3992-4041, units on a column east of
the VSS rail):

```
in1        = NOR(rcs_mu, rcs_mv)      unit at (4081,4072), with its load
rcs_mu     = NOT ra_eq_r9           inverter at (4050,3374): one gate, under the rail and on the column
rcs_mn3852 = NOR(?, in1)              the unit above in1's: in1 is one of its gates; output up x 4233 to y 2852
```

`rcs_mv` is a bus piece (x 4192, y 4112-4748) whose far end is a poly that leaves east and
south at (4283,4745); `ra_eq_r9` is a bus piece (x 4148, y 3320-3596). `e3`'s metal goes
east along y 2728 to x 4496, south to a contact (4490,3805), and on east in poly along
y 3805: towards the **right cluster** (x 4650-5050).

**What the step condition feeds (2026-11-16, extracted; one junction is AMB-009).**

```
rcs_cond     = NOT rcs_cond_n           = NOT e4 AND NOT (e3 AND a2): the bracket of the step formula
rcs_cond_inv <- rcs_cond while clk_tl is high      pass transistor: a dynamic latch
rcs_n4200    = NOT( rcs_cond AND clk_tl  OR  rcs_x1 )
```

`clk_tl` is **the clock**: NOT `ck_out`, i.e. CLK polarity (identified 2026-11-16 by
following it to its driver and the driver's input to the clock trunk; before that it was
the placeholder with the former name `rcs_bb3807`). Its route: bus line B (y 3807-4552; gate contacts at y 3810,
4160, 4410, 4548), a poly east onto a piece of bus line D down to (3240,5587), a poly west
along y 5587 under the cluster's foot to (2458,5587), a thin metal 2,240 px south at
x 2457 to (2456,7822), and a poly into the output node of an **inverter** at (2626,7908)
in the left column beside upper row 2 of the left array (traced: a "rail gate" like `w2`'s,
load to the VCC rail x 2780-2832). The inverter's input pad (2500,7907) is on the
left-edge trunk of `ck_out`: `tools/follow.py` from there south follows one metal 17,238 px
down the left edge and along the bottom to the clock block's branch contact (8567,18946).
The trunk also goes on from the pad, west and 2,050 px north at x 2370, to a contact
(2365,5847) and a poly that gates a unit of the small cluster below this one and ends on a
contact (2745,5842): more `ck_out` loads, not followed.

So:

- the step condition is sampled into `rcs_cond_inv` **while CLK is high**, and in that same
  phase it can pull `rcs_n4200` low;
- the row counter's step request itself (`rc_stepreq_n`) is combinational in `in1`, `e3`,
  `e4`, `a2`.

The column was read from the chip-2 shots at 7x: where no metal lies over it, they show
the poly bands and the diffusion edges (as lines across the bands) far more clearly than
the clean shot.

So the step logic is spread over all three clusters. They are one block of about 75 small
gates and three bus fields, and they are being traced unit by unit from here on (no more
chasing of single signals).

## How the row counter's step signal gets here

`rc_stepreq_n` (see `notes/blocks/wl.md`, `notes/blocks/bw.md`) was followed from the block west of
the counters: west along the central datapath's channel 3, north, west through the crossing
field x 6330-7700, up the metal x 5841 to a contact (5838,5585), west as poly along y 5585
through a second crossing field to a contact (3518,5587), by metal west and north to a
contact (3283,5238), by poly east, north (under a bus line) and west along y 5018 to a
buried contact at (3056,5030) on the output node of the gate below. About 9,000 px of wire.

## Layout of the cluster

Three vertical rails: R1 x 2590-2640, **R2 x 2775-2830 = VCC**, **R3 x 2950-3000 = VSS**
(R1 not yet read). Pull-downs sit on diffusion boxes under R3, each box tied to the rail by
a contact, with horizontal poly gates; a second column of pull-downs lies just east of R3
(x 3030-3063) between arms of those boxes. Loads lie between R2 and R3: a diffusion strip
from a VCC box under R2, under a poly plate in the open (bright orange-red, textured), to
the gate's node. East of the cluster a vertical bus of seven metal positions (x 3097-3375,
pitch 43) carries signals between this cluster, the ones above and below it, and the poly
lines that run east. **The bus lines are in pieces**: each piece joins two or three poly
lines by contacts and ends plainly; two pieces can share one x.

Under the wide rails the clean shot shows field as pink with an olive stripe down the
middle (the class map paints it olive): that stripe is not diffusion. Diffusion under a
rail is the tan boxes only.

## The step gate (traced)

- Output node: a U of diffusion round the VSS contact box of R3 at y 4950-4998: top part
  y 4903-4927, strip x 2888-2905 on the west, bottom part y 5022-5050. So the three
  pull-downs are: `in1` (gate y 4929-4947, above the box), `in2` (gate y 5001-5020, below
  the box), `in3` (gate y 5055-5075, onto the next box down, contact (2987,5108)).
- Load: strip y 5018-5047 from the VCC box under R2 (contact (2805,5030)), plate
  x 2845-2875. The plate's poly runs up to y 4962; its tie to the node (a dark box at
  (2885-2908, 4958-4996) on the strip) is drawn uncertain.
  **Superseded by run 7**: the plate is x 2843-2879, y 4995-5064, the strip y 5012-5048, and the tie is a
  box on the plate's top edge at (2857-2887, 4960-4987), drawn firm ("Run 7" at the end).
- The node goes east in the open to a buried contact (box x 3045-3068, y 5015-5047) with the
  poly that carries `rc_stepreq_n` away.

Inputs (pieces of the vertical bus):

| Input | Gate poly | Bus piece | Other contacts on the piece |
|---|---|---|---|
| `in1` | y 4929-4947, pad contact (3360,4937) | line G, upper piece, x 3352-3378, y 2754-4952 | top contact (3368,2768): poly east along y 2758-2778 to a contact (4225,2765) on a vertical metal of the next bus field (x 4140-4420). Not followed further |
| `in2` | y 4970-4992 then south at x 3000-3012 into the band y 5001-5020; pad contact (3148,4976) | line B, y 4705-5428 | (3150,4719): gate E1 of `m2`; (3150,5412): poly west along y 5400-5422, not followed: its driver |
| `in3` | y 5055-5075, pad contact (3108,5068) | line A, y 4790-5212 | (3108,4805): gate E2 of `m2`; (3108,5197): the output of the gate `in3 = NOR(e3, e4)` |
| `e3` | y 5147-5167, pad contact (3283,5152) | line E, upper piece, ends here; comes from the north (seen from y 5060) | not followed |
| `e4` | y 5230-5250, pad contact (3192,5237) | line C; another contact on it at (3192,5325), and it turns east at y 5665-5690 | extent not read |



## The small NOR `m2` (traced)

Column x 3030-3063 east of R3, between the east arms of two VSS boxes (y 4690-4707 and
y 4820-4842). Gates E1 (`in2`, y 4709-4734) and E2 (`in3`, y 4796-4817); the node between
them has a buried contact (box x 3045-3068, y 4750-4780) to a poly that runs east along
y 4753-4772, north under bus line C (x 3186-3206) and back west along y 4626-4645, where it
is gate E0 on the upper part of the same column (VSS below it; what is above: next piece).
No load has been found on `m2`.

## The gate that makes `in3` (traced)

Same construction as `m2`, one rail box further down (column x 3030-3063, y 5122-5266,
between the east arms of the VSS boxes at y 5080-5140 and y 5258-5297). Gates E3 (`e3`,
y 5147-5167) and E4 (`e4`, y 5230-5250). The node between them goes three ways: a buried
contact (box x 3042-3068, y 5181-5214) to the poly that runs east to bus line A's bottom
contact; a diffusion strip **west under the VSS rail** (y 5186-5208, tan between two thin
dark lines in the clean shot) to a box under the thin metal; and from that box, by a contact
(2915,5250), up the thin metal x 2903-2923. The load is on the far side of that box: a strip
y 5188-5216 under a poly plate x 2842-2897 to the VCC box under R2 (contact (2805,5212)).
The plate is one piece of poly from y 5168 to y 5265 (it looks like two plates in the clean
shot because the strip's edges show through it); its tie to the node is drawn uncertain.

## The gate that makes `in2` (traced)

The west side of the cluster is the mirror image of the east side: R1 (x 2600-2650) is a
second VSS rail, the small NORs sit on a column just **west** of it (x 2550-2592), and
their loads lie between R1 and the VCC rail R2 under a second thin metal (x 2688-2708).
`in2`'s gate: column y 5120-5282 between the rail boxes at y 5080-5142 and y 5258-5297;
gates `w2` (y 5142-5164) and `e4` (y 5230-5250, from a pad with a contact (2497,5238)
under a metal that comes round from bus line C by the poly y 5312-5332 and a contact
(2565,5321)); output by a buried contact (box x 2548-2578, y 5182-5214) and a poly west to
a contact (2412,5196), metal south and east along y 5411, contact (2565,5410), poly east
along y 5400-5422 under the whole cluster to bus line B's bottom contact (3150,5412).
Load: strip east under R1, box under thin metal W, plate x 2722-2775, VCC box under R2.

## The west column y 3170-3590: a selector and its inverter (traced 2026-11-17)

R1 (x 2600-2650) is one VSS rail from above y 3000 to the foot (0.7x overview). Under it and on
both sides of it, between two VSS boxes of the rail (contacts (2620,3277) and (2612,3550)), lies
one diffusion x 2558-2693, y 3300-3535. Four poly lines from the west cross all of it
(W/L 135/22 each); the part between the second and the third (y 3388-3449) is the node:

```
VSS (2620,3277) - gate r3_hi_zero (y 3319-3343) - gate c4l3_co (y 3364-3387) - NODE
                - gate amr_eq_r3 (y 3451-3473) - gate tla_w3505 (y 3494-3515) - VSS (2612,3550)

tla_w3417 = NOT( r3_hi_zero AND c4l3_co  OR  tla_w3505 AND amr_eq_r3 )      firm
tla_w3505 = NOT r3_hi_zero                                                    firm since run 8 (was marked: load tie)
```

So the unit is an inverting **two-way selector**: while `r3_hi_zero` is high the output is
NOT `c4l3_co`, while it is low NOT `amr_eq_r3`.

- Between the gates of each pair there is plain diffusion only (no contact, three shots).
  The dark ovals at x 2665-2680 between the polys are the 35 px gap between R1 and thin
  metal W showing through (layers.md), not layout.
- Node exit: a buried contact (concentric box x 2558-2594, y 3398-3438) with the poly
  y 3406-3430, west to a pad with a contact (2326,3418); metal x 2326 south 2,130 px (follow.py),
  east along y 5545 to a contact (2562,5545); poly east along y 5535-5550 at the cluster's
  foot, straight under R1, R2, R3 and the bus (read at 3x to 5.6x from x 2580 to x 3720: no pad,
  no step) and on through the second crossing field beside the step signal's poly (2.1x in
  three shots, x 3700-4400: at the same y under every metal) to a pad with a contact
  (4408,5545). There a metal on **track V of the second bus field** (x 4409) takes it north
  1,085 px (follow.py: no contact candidate) to a contact (4410,4460), whose pad's poly leaves
  **east along y 4452-4470 towards the right cluster** (drawn to x 4520; not followed).
  The poly that goes on east along y 5543 is another net: it starts on its own pad
  (4497,5545) with a metal going south, 45 px of bare ground from the first pad (4.2x).
- Load: the node bulges east under thin W (x 2693-2730) and runs on as a strip y 3400-3443
  under a plate x 2735-2777 (W/L 43/42) to the VCC box (contact (2805,3440)) that also feeds
  `rcs_u3425`'s load from its other side. A tail x 2714-2729 runs up to a box (2714-2757,
  3337-3360) where the plate's stem is tied to it (heavy box in four shots).
- A poly of **another net** lies under the output metal x 2326 from y 4540 to y 4985 (it comes
  from the west along y 4547 and leaves west along y 4980). No pad, no ring in the metal
  (5x): not joined (tracing guide, trap 13).

The four gate lines:

| Gate | Line | Followed to |
|---|---|---|
| 1, y 3331 | `r3_hi_zero` | pad contact (2326,3333) at the bottom of a metal x 2326 (y 2754-3347). The same metal has a contact (2326,3243) on the pad of the inverter's gate poly, and its top contact (2326,2768) is on a poly that runs east along y 2759-2777 to a pad with a contact (2695,2768). From there a thin metal goes south at x 2688-2705 and at y 2975-2997 turns east: **it is thin metal E** (one bright L at 4x; the earlier trace began E at x 2740 and said it came from the west). So thin E's north end is these two gates. Its driver is not found: thin E runs south over the east loads to about y 6036 (follow.py; contact candidate (2912,5983)), into the small cluster below |
| 2, y 3376 | `c4l3_co` | pad contact (2239,3376); metal west to x 2199 and south to a contact (2199,5502); poly east along y 5492-5508, straight under R1 and R2 (3.5x, 5.6x), to a pad with a contact (2870,5502); metal south at x 2865-2877 to about y 5977 (follow.py; that end not looked at): from the small cluster below |
| 3, y 3462 | `amr_eq_r3` | pad contact (2239,3463); metal x 2239 south to a contact (2239,5632) on the pad of a poly that leaves east along y 5622-5642 (seen to x 3450 at 1.45x, drawn only at the pad). **Believed** to be the vertical sync width match `amr_eq_r3`: an unmerged branch follows that line here from `amr`. Not joined on this branch, so the name is a place name |
| 4, y 3505 | `tla_w3505` | pad contact (2283,3506) at the bottom of a metal x 2283 (y 3188-3518); its top contact (2283,3202) is on the output poly of the inverter |

**The inverter** (y 3170-3255) is a "rail gate" like `rcs_w2`'s. Node: diffusion under R1 at
y 3207-3233 and a part west of the rail (x 2540-2602, one outline in both stripped shots) with
the buried contact (concentric box x 2548-2578, y 3195-3222) to the output poly y 3192-3212.
Gate: poly y 3234-3252 (W/L 57/18) from the pad (2326,3243); below it the VSS box it shares
with the selector. Load: strip east under thin W and under a plate (x 2722-2776; channel
y 3200-3228) to a VCC box of its own under R2 (contact (2805,3230)); tail x 2699-2719 down to
the tie box (2712-2752, 3248-3282). That the tie's tab is one poly with the plate is not
resolved (a dark line lies between them in both metal shots), so the tie is drawn `?`. (Superseded by run 8: the
tie is a box on the plate's bottom edge and is drawn firm.)

**The top unit of the west column (y 3010-3178): `sl_l3` = NOT `rcs_u3288`, driving thin
metal W.** (traced 2026-11-17)

- Input: `rcs_u3288`'s metal (bus line C's top piece, north to y 2728 and west) ends on a
  contact (2828,2726); a poly runs west along y 2717-2735 (3.9x: one straight line, pad to
  pad) to a contact (2562,2725); metal west along y 2727 to x 2292 and south at x 2283 to a
  contact (2283,3112) (follow.py; its one contact candidate (2286,2797) is fringe, no pad);
  poly east along y 3103-3122 to the gate under R1 (W/L 57/19).
- Node: diffusion under R1 at y 3080-3103 with a part west of the rail (x 2538-2602,
  y 3058-3098) carrying a concentric box (2545-2575, 3062-3092) to which **no poly comes**
  (4.6x and the 3.3x strip of the pads: nothing at y 3075 west of x 2535). The east column's
  inverter `rcs_u3425` has the same box without a poly at (3045-3070, 3415-3440): it seems
  to belong to this kind of unit. Below the gate: the rail's VSS box (contact (2620,3150)).
- Load: **strong** (W/L about 47/33; the standard load is about 28/55). The node's strip runs
  east at y 3080-3097 and turns down as the west side of a diffusion x 2728-2790, y 3092-3138;
  the plate (x 2745-2778) crosses it north-south (no diffusion edge crosses the plate in the
  metal shots, unlike the standard loads) to the VCC box under R2 (contact (2805,3110), shared
  with `rcs_c1`'s load). The plate continues at its top as a band going west (y 3040-3068) with
  a pad above it, and the pad has a **metal contact (2738,3027) to thin metal W**, which goes
  west 40 px and south at x 2689-2703 over the west loads (follow.py: to y 4002; contact
  candidates at y 3690, 3786, 3825, 3925, 3949, in units not traced). The band's west end is
  tied to a tail of the node by a buried contact (box 2690-2712, 3056-3080) right under thin
  W's metal: drawn `?`, so "thin W is this inverter's output" is **marked**. The piece of thin
  W drawn earlier (y 4940-5330, `sl_l3`) is not shown to be the same metal. (Run 8: the tie is drawn firm; thin W
  south of the box is joined to it through `?M` stretches.)
- Not resolved: a heavy-outlined box west of the rail below the gate (2545-2598, 3128-3150).
  If it is diffusion joined to the VSS box, the gate is twice as wide; the logic is the same.

**If `amr_eq_r3` is the vertical sync width match**, this unit chooses between it and a signal
from the small cluster below, under control of the net on thin metal E, which runs the length
of the cluster. Nothing more is claimed.

**A second transistor on `rcs_u3425` (dense part west of R3).** A vertical poly x 2950-2968,
y 3447-3547, under the west edge of R3, crosses a diffusion (y 3462-3500) between the column
under thin E (`rcs_u3425`'s node) and the rail's VSS box (contact (2990,3500)). Measured in the
clean shot: 245/178/128 on the poly over y 3466-3496 (a gate over its channel under this rail
measures 238/176/128) and 221/167/118 over y 3508-3540 (poly over field: 214-220/165/117); dark
lines cross it at y 3462 and y 3502. West of the poly the link runs through the 27 px gap
between thin E and the rail: a dark bar in the clean shot, plain tan in the chip-2 shot (the
field just below is green there). Drawn `?D`. The poly has a rounded cap at the top (15 px
above the diffusion) and a 45 px stub over field at the bottom. **No connection to it was
found** in two passes (four shots at 5-6x; no pad, no paler patch, no arm, no ring that can be
told from the poly's own edges under the rail). It is named `rcs_b1`. If the rail above
contacts the stub, the gate is on VSS and the transistor is always off (an unused input tied
off), and `rcs_u3425` = NOT `rcs_bc3460` as before; the step formula above assumes that.

## The chase of `e4` (2026-11-16)

`e4` gates the whole step logic, so naming it was the first aim. Result: its route is
drawn end to end and it is **not identified**. What was learnt on the way:

- **It is not RES**, though it looked like it for an hour. The RES line (`res_b`, metal
  x 5266-5290 from the pad buffers at the top) comes down the whole top-left logic without
  a tap and from y 5857 to y 6075 lies exactly on top of `e4`'s poly (bus line 5). Five
  shots at 5-9x and a colour profile every 6 px show no contact; the metal's last 20 px
  turn **west** along y 6055-6080 to a contact (5190,6065) on the pad of bus line 3. The
  overlap is routing (tracing guide, trap 8). `lpstb_b` ends the same way one line over:
  contact (5232,6105), bus line 4. Both are now drawn in `trace/trunks.txt`.
- So the poly bus x 5100-5290 (y 6060-6850) carries, west to east: two unidentified
  lines, `res_b`, `lpstb_b`, `e4`. All five fan out diagonally at y 6850-7350 to
  horizontal metals going east (pads at x 6130-6165). `e4` travels with the two input
  pins' signals from the top-left to the centre, which suggests (no more) that it is a
  signal of the same standing: a chip-wide control line.
- It is not the neighbouring gate's output either: `m2`'s poly runs under bus line C for
  120 px (y 4636-4762) with no contact (6.4x, three shots).
- The two crossing fields it passes in the left bus field (y 9560-9780 and
  y 10340-10660) give it no tap. In those fields the clean shot's colour under a metal
  varies from salmon to yellow-green from crossing to crossing, on whole rows at a time,
  so the contact-colour test (`tools/xfield.py`) is not usable there; a real tap has a pad.
- The 13-line bus of bc1 (y 14354-14873): its line y 14526 is **two nets**. The poly from
  the west ends on the pad (7012,14522) and goes south (`e4`); the line's continuation
  east starts on a separate pad (7100,14522) fed by a metal from the north. (I followed
  the eastern piece to a gate at (9480,15560) before noticing: not `e4`.)

Where its driver can still be: on one of the poly stretches as a branch I did not see
(the diagonal fan and y 7122, x 5560-6128, were only read at 1.1x), or at a contact with
a pad on the 4,000 px of metal in the left bus field that the profile tools did not flag.

## The thin metals and the dense part (open, 2026-11-16)

- **Thin metal E: north end found 2026-11-17** (see "The west column"): it is the net of the
  selector's first gate and of the inverter's gate, by the metal x 2696 (y 2754-2986), the
  poly y 2768 and the metal x 2326. Thin metal W's top end is a contact (2738,3027) on the
  load gate of the top unit of the west column: W carries that inverter's output
  (`sl_l3`, marked).
- **Thin metal E (x 2903-2923)** shows dark stretches of 40-60 px wherever it passes a
  load's tie (the buried contact between the load plate's tab and the tail of the node's
  box), at y 3164, 3337, 3530, 3620, 3820, 4202, 4313, 4640, 4813, 4935, 5011, 5246. Neither
  metal shot shows bright metal there. Read as: the metal is continuous and dips over the
  buried contacts (if those were metal contacts, the outputs of several different gates
  would be shorted together). So where thin E really makes contact is still not found;
  `tools/tla_contacts.py` is no help on it (it passes over tan diffusion boxes all the way).
- **The dense part west of the rail, x 2835-2975, y 3395-3665: resolved 2026-11-16.** It is
  two loads and a strap. The inverter `rcs_u3425`'s node strip runs west under the rail to a
  diffusion column under thin E (x 2900-2940, ending at y 3500); its load plate
  (x 2845-2895) continues downwards as a pad with a metal contact (2865,3488) and a
  buried-contact tie to that column. A **metal strap** (x 2850-2886) takes the node from
  that contact down, over `b1`'s load plate, to a second pad (contact (2865,3640)) whose
  poly arm crosses `b1`'s box under thin E at y 3617-3638 **as a gate** (9x: bright over a
  channel, diffusion on both sides, and the part below links east to the VSS box). So
  `b1` has three pull-downs. How the two crossings were told apart: class runs down
  x 2912-2928 show plain diffusion with a box at its edge at the top crossing (a tie) and
  a bright band right across the diffusion at the bottom one (a gate).
- **Two kinds of non-standard unit** in this cluster, both now traced once: the strap
  (an output carried over a neighbouring load to a gate), and the AND-OR-INVERT unit
  whose diffusion is one wide area under the VSS rail and under a signal metal beside it
  (`rcs_n4200`, y 4045-4320), with series gates.

## Reading aids for this region

- **The loads' ties.** Each load plate has a tab at its lower corner that is tied by a
  buried contact to a tail of the node's box, right under the thin metal. In the metal
  shot the tie looks like a metal contact (a round blob). It is not one: all the loads of
  a column have it and the thin metal runs on past them. So the thin metals (x 2903-2923
  and x 2688-2708) do not join the loads' nodes; what they do connect is not read yet.
- **Under a wide rail** the clean shot shows field as pink with an olive stripe down the
  middle; the class map paints the stripe as open diffusion. Diffusion under a rail is the
  tan boxes only.
- **The bus as a class map** (`strips.py --layer class`): metal shows as white bands (field
  that was under metal), gaps between pieces as olive blocks, poly crossings as red bars,
  contacts as yellow-green blobs in a red pad. One image shows 3,000 px of the bus.
- `tools/follow.py` follows one metal line from a point through corners, jogs and
  diagonals, using both chips' metal shots, and prints it as a trace line. It turned a
  4,000 px bus-field run from an afternoon into a minute. Its ends and its staircases must
  still be looked at: see its docstring for the two mistakes it made here.
- `tools/tla_tracks.py` (where a track has metal; splits at gaps) and
  `tools/tla_contacts.py` (contact candidates on a track from the clean shot's colour).
  Both are for knowing where to look. A dark band across one chip's metal with nothing
  under it in the clean shot is dirt: check the other chip's metal shot (`metal1`).
- Not every part of the column is the simple NOR unit: y 4235-4620 on the east side has
  diffusion strips under the thin metal with gates across them (pass transistors or a
  latch). Not traced.

## What the chase showed about this part of the die

The top-left "logic" is gate clusters joined by bus fields: the vertical bus x 3090-3380
beside this cluster, seven horizontal poly lines along its top (y 2630-2900), another
vertical bus field at x 4140-4420, the poly bus x 5100-5300 / y 5840-6850 with its
diagonal fan, and the left bus field x 6300-6900 that runs the height of the die. Signals
such as `e4` are global: they have a dozen taps. Following one at a time costs a handful
of views per hop. The region has to be traced whole, cluster by cluster and bus by bus.

My guess, **not shown by anything yet**: this is the vertical control. In a 6845 the
character row counter steps at the end of a scan line when the scan line counter has
reached R9. The formula has that shape if `e4` is an end-of-line timing strobe (active
low), `e3` or `x1`/`a2` are scan-line comparisons, and `in1` is a separate cause. The way
to prove or refute it is to reach a named signal: the R0 match line from the right
datapath (bd1's tracks k7/k8, not followed past their first jog) is the best candidate
for `e4`, and it would arrive up the left bus field, which is where `e4` comes from.

## Not done

The list as it stands after run 14 (2026-11-29) is "Not done after run 14" at the end of this file. In short: nothing
of this file's own is left but the uncertain stretches of thin metals W and E (not decidable from these photos); `ur`
has three items from run 13. What this list held until then is answered:
`rcs_b1`'s top end and its connection (run 5: the cap is an overhang, the feed is the foot, AMB-022); `rcs_c1`'s
poly west of x 2330 (`tl1` draws it on; port); the inputs' sources (found by `tl1`, `tl2`, `tl3`, `busl`:
`notes/operation.md`); the west column y 3590-4940 (`tl1`'s units; thin W over them in run 10); the three boxes (run
12); the far ends of `tla_w3417`, `amr_eq_r3` and thin E (`tl4`, `amrw`, `tl2`: ports); `c4l3_co`'s far end and thin
W's (run 13); `tla_w3505`'s load tie (run 8, firm); y 3700-4590 on the east side (`tl2`'s units); the bus pieces (run
11: every piece of lines A-G is drawn, F by `tl2`); the outlines seen in passing and how R2 is fed (run 14).

## Review

Round 1 (full review, 2026-11-17 19:00 +0000, a fresh agent on claude-fable-5-2, at commit fff417a). Told to
suspect the poly row y 5543 (read at 2.1x), the corner (2696,2986), a swap or tap among the
four parallel metals x 2199-2326, the two contacts on x 2326, the AOI's series order and
node box, the inverter ties, the joins across R1's edge and the `?D` link. It read the row
y 5543 over its whole length at 3.3x (constant y, no pad or step), the metals and their
contacts in both chips, the AOI's four gates with a rail profile and views, the corner and
both routes at y 2726 / y 2768, and the foreign poly under x 2326. No wrong connection.
Findings, each checked by the tracer:
1. The pull-down of `sl_l3` also runs west of the rail (closed outline 2550-2600 x
   3098-3148 with the gate across it): confirmed on `review-1/j1.png`; drawn, W 57 -> 105,
   same nets.
2. `rcs_b1`'s top end may be tied to `rcs_u3425`'s diffusion: undecidable at 6x;
   recorded under Not done.
3. An untraced poly continuing `rcs_c1`'s line west and north: recorded under Not done.
Could not be checked: the joins across R1's edge at x 2600 (the etch line sits on the rail
edge; supported by outlines continuing across), the `?D` link, the top unit's pad-to-plate
join, the row y 5543 in a second shot.

Round 2 (fix check, 2026-11-17 19:04 +0000, a fresh agent on claude-fable-5-2, against commit fff417a). The
added west patch is right (diffusion on both sides of the gate, joined to the rail's VSS
box; the netlist differs only in that one transistor). One finding: the same pull-down
also runs east of the rail, a mirror-image closed patch at (2655-2683, 3125-3147):
confirmed by the tracer at 6x (`chk_east.png`) and drawn; W 105 -> about 133, same nets.

Round 3 (fix check, 2026-11-17 19:07 +0000, a fresh agent on claude-fable-5-2, against commit 90ea353). The east
patch is diffusion below the gate, joined to the VSS box, ends at x 2681-2684 short of thin
W, and is 44 px clear of the load; the overlap above the gate is the same node. The full
extraction of both versions differs only in that transistor (105/19 -> 134/19); the node
and `vss` stay separate.

Round 3: no findings.

**Note from `tl1` (coordinator, 2026-11-17).** Thin metal W's "end at y 4002" is probably a
follower stop: `tl1` found no stretch of it fully dark for more than 20 px from y 3030 to y 5952.
`rcs_e4`'s driver is the wide NOR in `tl1` (`notes/blocks/tl1.md`). Two VCC boxes here need
correcting (master list, `tla` row; R29).

Round 4 (full review, 2026-11-28 14:20 +0000, a fresh agent on claude-fable-5-2, at commit 072f3ba5; images in
`cache/scratch/tla/review-4/`, 11 used). Piece `r40` of run 2 only: the three units of this file in the middle
cluster's east column (x 3820-4300, y 3300-4170). Told to suspect: "field east of the rail" at units A and C;
unit B's column edges and its continuity; the arm and the two bands against the gate rows (an extra channel at
x 4050-4072); the two ties drawn firm and a contact of the thin metal x 3948-3962 on unit C's tail; the joins
under the rail's east edge line; the channel under the rail at unit C; the pad (4192,3413) against the diagonal
metal north of it and the pad (4148,3335); anything undrawn. It read the junctions at 4.5-5x in two to four shots
and measured with `tools/px.py` rows and columns, `tools/tl3_thin.py` and the extraction with every file.
Found correct: the field pockets east of the rail at A and C (they match certain field in all four shots; chip-2
stripped red minus green 0-11 against 29-41 on the strips in the same gap); unit B's column (an edge line across
both gate rows at x 4068-4074, absent at y 3917 where the arm passes; continuous to y ~3980; field west of it
between the three bands); all five joins under the rail's edge; both ties (box and tail share one outline, the
tail runs into the strip with no edge, the plates have no other exit); no contact of the thin metal x 3948-3962
on unit C's tail (edge bars of 8-9 px only, no ring, hole or widening); the pads (4192,3413) fed from the south
only and (4148,3335) from the north only; no undrawn tap on the three metals inside the region; nothing undrawn
with every package outlined; the extraction and `tools/unsure.py` as claimed. Three findings, each checked by
the tracer, **all geometry only**:
1. The rail gates of units A and C are about 44 wide, not 38: the box's and the channel's east edge is a second
   dark line at x ~4056 in both metal shots, east of the rail's own edge line at x 4046. Confirmed (`px.py row
   3340 / 3374 / 4113 / 4136 4038 4066 2 all`: minima at x 4046 and x 4056 with a hump between in both chips, and
   the chip-2 stripped shot dark at x 4050-4058; the node rows 3407 and 4088 have the one line). Fixed: both
   diffusions drawn to x 4056. Same nets.
2. Unit B's VSS box was drawn 10 px too far east (to x 4050, touching gate `rcs_in1`'s poly): outside the arm's
   height its east edge is x ~4040. Confirmed (`px.py col 4036 / 4043 / 4047 3878 3936 3 acid1b,acid`). Fixed:
   box to x 4040, the arm from x 4034. No transistor had been extracted there. Same nets.
3. The contact (4270,3893) on `rcs_in1`'s metal is at about (4277,3898). Confirmed (`tools/textmap.py 4248 3872
   4296 3918 3`: bright centre x 4272-4281, y 3893-3902 in both chips, hole x 4272-4284). Moved; same pad and metal.
Connections before and after the fixes (against 072f3ba5):
`tools/t.sh tla sameconn.py 072f3ba5`: `connections identical`;
`.venv/bin/python tools/sameconn.py 072f3ba5`: `connections identical`.
Could not be checked: the inside of the buried-contact boxes; the thin metal x 4099-4111 over the three output
boxes (`tl3`'s `?M`: at `rcs_in1`'s box it reads as a pass-over, at `rcs_mu`'s only one row was read, `rcs_mn3852`'s
was not examined; Ambiguities 3 and 4 of run 2); the three metals beyond the region.

Round 4: no findings that change a connection.

Round 5 (full review, 2026-11-28 15:07 +0000, a fresh agent on claude-fable-5-2, at commit 556b4842; images in
`cache/scratch/tla/review-5/`, 21 used). Piece `r40b` of run 3 only: the nine units on the columns beside R3 and R1
(x 2940-3090, y 3000-5310; x 2520-2660, y 5095-5310). Told to suspect: the join at (3010-3026, 3478-3530), made
firm in this run (one diffusion, or two facing each other across the rail's edge; whether the open area east of it
is diffusion at all); the same at the fourteen arms; a gate row running on under the rail, or a tap or second
transistor between the rail's edge and the column or between the column and bus line A; the column's edges, a side
branch, a column continuing through a field pocket; "nothing above the node" of `rcs_u3425`; the top of
`rcs_cond`'s unit. It read the join at 5.5x in four shots and rows y 3486-3522, each arm at 4.2x in three shots
with a row across it, all seventeen gate rows under the rails, column profiles down x 3078, x 3018 and x 2535 for
undrawn rows, the field pockets, the node strips, `rcs_u3425`'s node and `rcs_cond`'s top at 5.5x, the extraction,
`tools/unsure.py` and `tools/sameconn.py f5adf76a`.
Found correct: the join (clean shot tan to x 3018, chip-2 metal plain from x 3021, both stripped shots one box
colour up to the line; the open area is diffusion, chip-2 stripped red minus green 22-28 against 2-8 on the field
east of the column); all fourteen arm joins (one edge line; where a box ends against field the line is double, 14
px); no gate row under R3 or R1 (pink and olive at all seventeen rows, control rail gates 240/175; no lines across
the rail in chip 2's metal shot); exactly two edge dips on every row, no undrawn poly row; every field pocket
field; the band y 3824-3838 between `tl2`'s gate and gate `rcs_e3` diffusion; the node strips diffusion with no
contact on `rcs_u3425`'s; field above `rcs_u3425`'s node (its box's poly is a closed cap ending at x ~3084, short
of bus line A: still AMB-030); `rcs_cond`'s top; the nine equations.
Findings, each checked by the tracer, **all geometry only**:
1. Two node strips were drawn about 8 px north of where they are: `rcs_b1`'s (`D 2935,3575:3048,3600`) and
   `rcs_bc3460`'s (`D 2925,3882:3048,3901`). Confirmed (`px.py col 3018 3566 3620 2 metal,metal1`: edge lines at
   y 3582-3584 and y 3606-3608; `col 2980 3566 3620 2 acid1b`: tan y 3586-3604 under the rail; `col 3018 3872 3920
   2`: lines at y 3890 and y 3908-3910; control `rcs_c1`'s strip, lines at y 3107 and y 3126 against 3105-3124
   drawn). Fixed: y 3583-3607 and y 3890-3909. Same ends.
2. Several arms were drawn 5-8 px off in y. Each arm measured (`px.py col 3018 Y0 Y1 2 metal,metal1` at the eleven
   east arms, `col 2575` at the two west ones). Off by 7-12 px and fixed, with the column's end: `rcs_c1`'s lower
   arm (lower edge line y 3194-3196, drawn to 3183), `rcs_u3288`'s upper (y 3208-3210, drawn from 3218), `rcs_b1`'s
   lower (y 3670-3672, drawn to 3662), `rcs_cond`'s lower (y 4670-4672, drawn to 4663), `rcs_in3`'s lower (y 5276,
   drawn to 5266), `rcs_in2`'s lower (y 5274-5276 with field from y 5280, drawn to 5282). Within 4 px and left: the
   other seven. Left on purpose: `rcs_bc3460`'s upper arm (upper edge line y 3824, drawn from 3818): its top is
   where `tl2`'s column meets it. Same ends.
3. An observation, no change: at the join the rail's metal bulges east round its contact (chip 1's metal bright to
   x 3012 at y 3488-3497), so every shot's edge line lies about 10 px east of its place at the arms; R3 is drawn
   straight. This is why the line at the join is at x 3016-3026 (run 3's text above) and supports reading it as the
   rail's edge line.
Connections before and after the fixes (against 556b4842):
`tools/t.sh tla sameconn.py 556b4842`: `connections identical`;
`.venv/bin/python tools/sameconn.py 556b4842`: `connections identical`.
Could not be checked: the 2-4 px directly under each edge line (the joins rest on diffusion seen on both sides:
Ambiguity 1 of run 3); chip 2 under the rail by colour (fringes), only its metal shot's absence of lines; the
loads west of R3, the rows east of x 3090 and the column outside the units' y ranges, which are outside the piece.

Round 5: no findings that change a connection.

Round 6 (full review, 2026-11-28 15:30-15:45 +0000, a fresh agent on Claude Fable 5.2, at commit b218b14e; images in
`cache/scratch/tla/review-6/`). Piece `rg` of run 4: the six rail-gate pull-downs (the step gate's three under R3,
`rcs_w2` and `tla_w3505` under R1, `clk_tl`'s driver at (2615,7908)). Told to suspect: whether the gap stretch
(2932-2948, 4955-4992) is diffusion or field and whether the U's inner field is under thin metal E; whether the two
gate rows reach the box's west edge; whether the line at x 3038-3040 crosses `rcs_in3`'s row and whether the patch
below the gate is diffusion on `vss`; the east edge at x 2648 of the R1 gates and whether they have a part west of
the rail after all; the line and patch of `clk_tl`'s driver; any gate that fits its old drawing better. It looked at
each unit at 4.5-5x in four shots with profiles (`tools/px.py row / col`, `tools/textmap.py`).

- Finding 1, **geometry only, confirmed**: the step gate's two rows end further west than drawn (2924), under thin
  metal E: `rcs_in1`'s at x ~2913 and `rcs_in2`'s at x ~2919 (tracer: `px.py row 4938 / 4972 / 5010 2906 2930 2
  acid,acid1b`: chip-2 stripped red over green by 16-42 on row 4938 over x 2912-2924 and by 13-21 on row 5010 over
  x 2920-2924, green over red by 5-12 between the rows; clean shot salmon 201-220/141-147/88-109 on the rows at
  x 2920 against 179/140/118 between). Both rows pass the box's edge (x ~2927-2930) by 8-14 px: run 4's Ambiguity 2
  is settled. Drawn to x 2913 and x 2918.
- Finding 2, **geometry only, confirmed**: `rcs_w2`'s rail box `D 2598,5080:2652,5142` was still drawn to x 2652; its
  east edge is the line at x 2647-2650 (pink field at x 2656 down to y 5130: `px.py col 2656 4980 5130 6`). Drawn to
  x 2648, and the box shared by `tla_w3505` and the selector (`D 2600,3254:2652,3305`) likewise.
- Found correct: the gap stretch is diffusion (like the bands, unlike the field in the same gap, in four shots;
  tan unbroken from x 2948 under the rail), the inner strip is field under E, and no poly crosses the U's west
  strip; the box's east edge at x 2998 and no part east of it; `rcs_in3`'s line across the row in all four shots,
  the patch like the node strip and with only `vss` neighbours (the rail box and the arm at y 5122); the R1 gates'
  line at x 2647-2650 at gate and VSS rows only, no line across either row west of the rail; `clk_tl`'s driver as
  drawn; four marks on the rails ((2982,5066), (2972,4904), (2623,5068), (2623,7858)) are blemishes of one chip, not
  contacts.
- Could not check: the joins across a rail's own edge line (the second parts of `rcs_in3` and of `clk_tl`'s driver,
  the step gate's box): one line either way, same nets (run 4, Ambiguity 1); the gap east of R1 at `rcs_w2` in the
  chip-2 stripped shot (murky; "no part there" rests on both metal shots); and, outside this piece, the 6-9 px
  between the node's buried-contact box (3042-3071, 5012-5049) and `rcs_in3`'s row, dark throughout in both metal
  shots (noted under "Not done after run 4").
- After the fixes: `tools/t.sh tla sameconn.py b218b14e`: `connections identical`; `.venv/bin/python
  tools/sameconn.py b218b14e`: `connections identical` (2,547 nets, 4,931 transistors, 0 errors, 0 warnings before
  and after).

Round 6: no findings that change a connection.

Round 7 (full review, 2026-11-28 16:15-16:37 +0000, a fresh agent on Claude Fable 5.2, at commit 26f28ec5; nine images
in `cache/scratch/tla/review-7/`). Pieces `iso` and `aoi` of run 5 (eleven claims: the transistor under R3's west
edge, its diffusion link, its free top end, the foot, the join to `rcs_b1`'s plate arm through the `?P`, no contact
on the poly; the stack as one diffusion across the gap, its two edges, each gate band one poly across it, the series
order, no contact of the thin metal). Told to suspect: the join of the foot to the tie box (poly, field, or two
polys' ends), whether the foot exists and is one poly with the stub, the box's east outline and the arm's entry,
anything else at the stub's bottom end (`rcs_x1`'s row); the link in the gap between thin metal E and R3; the cap
against the strip above; the gap between R3 and the thin metal x 3026-3062 between the gate rows and above g1; the
stack's edges; the bands through their bends and whether they touch; g2's west end; a contact of the thin metal. It
looked at both pieces at 5-8x in four shots with profiles and text maps (`tools/px.py`, `tools/textmap.py`) and the
extraction.

- Finding 1, **geometry only, confirmed**: the VSS box `D 2968,3470:3035,3528` (a line from before run 5): below
  the channel its west edge is at x ~2979, not 2968 (tracer: `px.py row 3516 2964 2990 2 acid1b,metal`: dark
  x 2968-2978, tan from x 2982), so the drawn box lay against the stub's east edge where the photo has field; and
  its top is y 3482 east of x ~2997 (`px.py col 3010 3462 3492 3 acid1b`: pink to y 3471, line y 3480-3483, tan
  from y 3489; drawn 3470). Redrawn as the box `D 2979,3482:3035,3528` and its part beside the channel `D
  2968,3464:2996,3502`. The transistor is 39/18 before and after.
- Found correct. `iso`: the channel y 3466-3499 with edge lines in all four shots, cap and lower stub poly over
  field; the link's bottom edge one line from under E through the gap to the poly, the gap's interior red over green
  by 31-47 in the chip-2 stripped shot against 7-23 on field, no vertical line between column and link, tan east of
  the poly from x 2974 into the box; the cap ends flush on the strip's edge line with no box and no poly over the
  strip, field west of it; **the foot is orange at x 2942-2950, y 3531-3546 in both metal shots** (chip 2
  151/113/58, chip 1 173/90/54), the stub's west edge line (red 61-80 at y 3522-3528) is absent there and only R3's
  edge line remains, the clean shot salmon from x 2948 with no pink; **the join, against a control**: at g2's west
  end (y 4167), where a poly certainly ends, there are a bare strip x 2944-2948 and pink field x 2952-2958, and the
  foot has neither; the box's interior ends x ~2930, outline x 2932-2937, red from x 2938; the arm enters from the
  west; no ring in chip 1 and no green hole on the poly (a dark blob at (2962-2974, 3536-3550) is in chip 2 only);
  `rcs_x1`'s row ends at x ~3010 with pink field under R3. `aoi`: against a real edge in the same gap (row 4070: a
  dark line x 3016-3020 in both metal shots) the rows 4094 and 4135 read like node N's row 4200, no line in either
  metal shot, tan to x 3010 and from x 3022; edges x 2968-2972 and ~3041; both bands continuous orange through the
  gap in both metal shots, never touching; g2 ends at x ~2960; both pads real contacts; no ring or hole on the thin
  metal; pink field east of x 3046.
- Could not check: poly through the box's east outline (x 2931-2938), invisible in every shot ("`?P` is right to
  stay"); the chip-2 stripped shot does not resolve the foot; a faint tan streak under R3 at x 2976-2988
  (y 3448-3458, 3546-3576) without outline or ring in any shot, read as tint.
- After the fix: `tools/t.sh tla sameconn.py 26f28ec5`: `connections identical`; `.venv/bin/python tools/sameconn.py
  26f28ec5`: `connections identical` (2,546 nets, 4,931 transistors, 0 errors, 0 warnings before and after).

Round 7: no findings that change a connection.

Round 8 (full review, 2026-11-28 17:05-17:21 +0000, a fresh agent on Claude Fable 5.2, at commit e405a349; 16 images
in `cache/scratch/tla/review-8/`; the brief is `cache/scratch/tla/brief-8.txt`). Covered: run 6's two pieces, `lt`
(the six loads between R2 and R3) and `te` (thin metal E, y 2986-5400).

- Told to suspect: all of `rcs_bc3460`'s redrawn load (whether the box at (2868-2900, 3835-3860) is a buried
  contact of the plate's poly, whether the tongue is continuous to the strip under E's edge line, whether the oval
  (2909,3868) is field, a tie box or a contact of thin E, a contact of E at (2912,3848), whether the plate ends at
  y 3928 and what lies below it, anything missed round the unit); each standard tab under E's west edge line,
  `rcs_cond_n`'s tab, anything leaving a tie box east or south, a tail cut from its node box; on thin E a real
  contact or break at any dark stretch, a dark stretch of 14 px or more inside a firm piece, a `?M` that does not
  cover its stretch.
- Finding 1, **geometry only (marking)**: `?M 2914,4291 y4313` stops short. E stays dim to y ~4334: chip 2 passes
  the tool's test there only on a 4 px sliver at x 2908-2911 (161-189), chip 1 fails it at y 4322-4333;
  `tools/tl3_thin.py 2903 2925 4280 4345 --thr 190`: dark y 4293-4325 and y 4329-4334; the clean shot under it a
  grey-green strip at x 2907-2911, y 4312-4330 (155-160/160-163/127), no pad, no widening, no round hole.
  **Confirmed** (`tools/px.py col 2916 4286 4342 4 metal,metal1`: E's centre line reads 27-134 in chip 2 and 44-134
  in chip 1 from y 4294 to y 4334, bright from y 4338; `col 2910` shows the sliver). Fixed: the `?M` runs to
  y 4337. Same net.
- Finding 2, **a note only**: `rcs_cond_n`'s tab is not taller (run 6, Ambiguity 3): at x 2904 chip 1's metal shot
  shows the poly band at YT+6 to YT+18 as at the other four, and the plate's east edge line is there at y 4796 in
  both metal shots. **Confirmed** (`px.py col 2904 4794 4832 3 metal1,metal,acid`: red over green by 31-66 at
  y 4812-4824, red equal to green at y 4794-4800). Ambiguity 3 is answered; nothing redrawn.
- Finding 3, **a record only**: `ports.d/tla.txt` had no line for `r3_hi_zero` at (2914,5400), where this file's
  metal ends and `tl2`'s `M 2913,5395` takes it on. **Confirmed**; the line is added (direction `?`) and is in
  "Ports of run 6" below. The wire is not redrawn.
- Checked and found correct, at 5-8x in four shots and by `px.py`, `textmap.py`, `opendiff.py`, the extraction:
  `rcs_bc3460`'s box centre reads like the buried contacts at (3055,3894) and (3055,3590), not like poly or field;
  field north and west of the box, no other exit; the tongue tan from x 2908 into the strip with no line across,
  the strip's west edge line absent at y 3840-3854; the strip unbroken from y 3761 to y 3899; the oval field (clean
  shot pink, chip-2 stripped smooth green, no pits); thin E 13 px wide at y 3848 as at y 3960, no hole; the plate
  ends at y ~3928 with field to y 4000 (`opendiff.py` finds nothing); only the two strips cross the gap at x 2941;
  NOR of four inputs with a load 27/50. All five standard loads: tab poly-coloured through x 2896-2908 in both
  metal shots and the chip-2 stripped shot against field 10 px above, tail tan from the node box into the box
  centre with no heavy line, pink field south of each box and field east, only the node strips at x 2941, no poly
  leaving west under R2. Thin E: every stretch of 12 px or more at threshold 176 lies inside a `?M`; no pad,
  widening or green hole at any of the ten; the bright centres at `rcs_u3425`'s pad tie and `rcs_cond_n`'s box no
  wider than E, over tan; the corner (2914,2986) one metal.
- Could not check: poly through any tie box's outline (at `rcs_bc3460`'s the 12 px band y 3855-3867); E's
  continuity inside the `?M` stretches; earlier runs' geometry elsewhere in the region.
- After the fixes: `tools/t.sh tla sameconn.py e405a349`: `connections identical`; `.venv/bin/python
  tools/sameconn.py e405a349`: `connections identical`.

Round 8: no findings that change a connection.

**Round 9 (full review), 2026-11-28, run 7's three pieces (`sg`, `n4`, `u34`).** One fresh reviewer (Claude Fable
5.2), commit before the round b85afde5, images in `cache/scratch/tla/review-9/` (10 used). Told to suspect: for
`sg`, whether the box at (2858-2886, 4962-4986) is a buried contact of the plate's poly at all (12 px of dark between
its centre and the plate), whether the node's strip opens into it (a tongue of 6-8 px), whether it belongs to
another poly, anything on the strip where the old uncertain contact was, the plate's and the strip's extents, and
the exit box against `rcs_in3`'s row (its west 6 px); for `n4`, the neck from the strip under E's east edge, the
arm through the line at x ~2911, a contact of thin metal E; for `u34`, the arm through the thin line at
x 2900-2903, the box against the column above it, the box's east side against the link in the gap. It looked at
8-9x in four shots and measured with `tools/px.py`, `tools/opendiff.py` and `tools/sameconn.py`.

- Finding 1, **geometry only**: the strip of `rcs_u3425`'s load (`D 2836,3422:2946,3446`, not touched by run 7)
  lies 13 px south of where it was drawn: edge lines at y 3431-3434 and y 3461-3464, green field at x 2837,
  y 3410-3428. **Confirmed** (`tools/px.py col 2862 3404 3472 3 all`: lines at y 3431-3434 and y 3461-3464 in all
  four shots; `col 2837` and `col 2900 3404 3472 4 acid1b,metal`: tan y 3436-3456 between them, green above).
  Fixed: `D 2836,3433:2946,3461`; the load is 28/50 (was 24/50). Same nets (the VCC box, the plate and the column
  cover both positions).
- Finding 2, **geometry only**: `rcs_n4200`'s neck is x ~2923-2936, not from x 2914, and the strip east of the
  plate is y ~4205-4220, not y 4203-4228. **Confirmed** (`px.py row 4198 2908 2942 2 acid1b,acid,metal`: clean shot
  153-194 at x 2922-2934, dark at x 2914-2918; `col 2916` and `col 2940 4198 4236 3 all`: the strip's edge lines at
  y ~4203 and y ~4221). Fixed: the neck `D 2921,4186:2936,4212`, the strip in two parts (under the plate y 4203-4228,
  east of it y 4204-4220). Same nets.
- Checked and found correct: the step gate's box centre plain in all four shots, not poly, like `rcs_bc3460`'s box
  (9x); the plate's top edge line interrupted under the box in the chip-2 stripped shot (row 4992: 79-89 at
  x 2866-2872 against 40-53 west of it); the clean shot's cream patch at x 2881-2888 against the arm, the same
  patch that the exit box, `n4`'s box and `u34`'s box each show on the side their diffusion enters; the arm plain
  from y 4952 to y 4990 with nothing on it; field north and west of the box; plate x 2843-2879, y 4995-5064 and
  strip lines at y 5011 and y 5048 (36/36). The exit box not joined to `rcs_in3`'s row (the two-level dark profile
  and the row's green rim at x 3051-3066, 8x). `n4`: the strap's contact real (ring and green hole), the arm salmon
  without a line to x 2908 and orange in both metal shots, the box's interior plain in the gap, the neck tan
  without a line at x 2926, field north and east of the box, thin E not widened and without a hole. `u34`: the arm
  passes x 2896-2904 (chip-2 stripped red over green by 33-49 against a heavy 29-44 on the control row), the box's
  top line at y 3478-3482 under E, the column tan down its east side, no poly in the gap at x 2936-2940, no contact
  of E. `tools/opendiff.py`: nothing undrawn in the three regions.
- Could not check: poly through the 12 px band between the step gate's box and its plate, and the tongue, in either
  metal shot (the same 11 px dark band is there at y 5002, where plate and arm do not touch: the stripped shots are
  the only evidence; run 7, Ambiguity 1); `n4`'s neck in the metal shots (a line at y 4192-4196 crosses x 2932 in
  three shots, read as the box's ring; Ambiguity 2); the exit box's west 6 px (Ambiguity 3).
- After the fixes: `tools/t.sh tla sameconn.py b85afde5`: `connections identical`; `.venv/bin/python
  tools/sameconn.py b85afde5`: `connections identical`.

Round 9: no findings that change a connection.

**Round 10 (full review), 2026-11-28, run 8's three pieces (`tu`, `inv`, `sel`) and thin metal W, y 3020-3540.** One
fresh reviewer (Claude Fable 5.2), commit before the round b815f896, images in `cache/scratch/tla/review-10/` (12
used). Told to suspect: for `tu`, whether the box under thin W is a buried contact or a contact of W (its bright
centre), whether the node's strip opens into it from the south and the band's west end reaches its top edge, a
poly running on west through the gap or south to the gate row, W's corner as a T; for `inv`, whether the box
below the plate's lower band is the plate's (10-12 px of dark between), whether the tail opens east into it (the
chip-2 stripped shot's line at x 2709-2712), anything else owning or leaving the box, the tail's width and end; for
`sel`, the weak line at x 2731-2734 inside the box, the bands of the selector's diffusion in the gap between R1 and
thin W, gate 2's and gate 3's row ends against the bulge, a gate row running on east of W; on W, the four `?M`
stretches, the stretch left firm at y 3243-3279, any pad, widening or hole. It looked at 4-8x in four shots and
measured with `tools/px.py`, `tools/textmap.py`, `tools/tl3_thin.py`, `tools/opendiff.py`, `tools/sameconn.py`.

- Finding 1, **geometry only**: the VCC box under R2 beside the selector's load (`D 2785,3400:2842,3470`, a line
  from an earlier run) has two contacts, at about (2793,3412) and (2802,3452), where the file had one
  (`C 2805,3440 s=24x30`). **Confirmed** (`tools/textmap.py 2778 3392 2832 3474 3 --acid`: green holes in the clean
  shot at (2793-2796, 3410-3416) and (2799-2802, 3440-3446); `tools/px.py pt 2794,3413 2800,3443 2794,3428 all
  --r 2`: clean 168/175/118 and 126/134/102 against the box's tan 200/177/133; `px.py col 2795 3396 3466 3
  metal,metal1,acid`: pits in the chip-2 stripped shot at y 3411-3417 and y 3447-3450, a ring round each in both
  metal shots). Fixed: `C 2794,3413 s=20x20` and `C 2801,3446 s=20x20`. Same box, same rail, same net (R29's second
  point, "one contact where there are three", is this kind of finding; the master list calls it geometry).
- Finding 2, **geometry only**: the top unit's node strip under thin W is tan only at y 3078-3086; at y 3088-3094
  both stripped shots read neutral (clean 147-151/143-147/100-104, chip-2 stripped red minus green -13 to +10); it
  stays joined to the strip east of W (clean 137-166 at x 2706-2712, y 3086-3090, no line). **Confirmed as an
  observation, and not decidable as an edge**: it is run 8's Ambiguity 4 (this run's own matrices read the same),
  and chip 2's metal shot has no edge line at y 3090 in the gap west of W. Not redrawn (`D 2650,3080:2745,3097`
  covers both readings; the strip's existence is not in doubt, so no `?`); stays in the Ambiguities.
- Checked and found correct. `tu`: the box is not W's contact (centre 196/158/128 down to 174/169/134, never
  green, where the contact (2738,3027) reads to -22; W keeps x 2691-2703); it opens south (136-154 under W at
  y 3073-3076 against 61-85 for its top outline); the band continuous from pad to box (clean shot salmon
  x 2691-2754, chip-2 stripped red at y 3045-3054); no poly in the gap x 2664-2679 (plain, blue 73-92) or south
  under W; W's corner is a corner; no poly leaves the pad east; R2 ends at y 3018 over field and the VCC box and
  its contact are real. `inv`: the tongue in the clean shot (146-199 at x 2709-2718, y 3259-3267, against 60-93 at
  y 3241); the dark between band and box red-brown, not green; field south, east and on to the selector's box
  (chip-2 stripped red minus green -17 to +5, y 3286-3328); the tail ends at y 3273 without a hole; chip 1 shows W
  at x 2701 (150-196) through y 3236-3268; the inverter's gate row ends at x 2670 with bare ground before W. `sel`:
  the tail runs into the box with no line across (column x 2723); gate 1's end separated from the frame by green
  field (x 2710-2714, y 3329-3337); no gate crosses the tail or the bulge; gates 1/2 and 3/4 not linked under W
  (pink); no edge line crosses any gate row in the gap, and every band of the gap reads red over green by 15-52 in
  the chip-2 stripped shot; field south of the plate. W: `tools/tl3_thin.py` gives the four `?M` stretches; no pad,
  widening, hole or branch from y 3026 to y 3540; `tools/opendiff.py` lists nothing undrawn.
- Could not check: poly through the dark between each plate and its box's centre (10-12 px, in no shot: run 8,
  Ambiguity 1); W's continuity at the four `?M` stretches (Ambiguity 3); the inverter's tongue in chip 2 (half-dark
  in the metal shot, W's ghost line in the stripped one: it rests on the clean shot); field between gate 1's end
  and the selector's frame at y 3339-3343 (4 px); the weak line at x 2731-2734 in the selector's box (seen, cannot
  be classed: Ambiguity 2).
- After the fix: `tools/t.sh tla sameconn.py b815f896`: `connections identical`; `.venv/bin/python
  tools/sameconn.py b815f896`: `connections identical`.

Round 10: no findings that change a connection.

### Round 11 (full review of run 9's three pieces), 2026-11-28

A fresh reviewer agent (Claude Fable 5.2), on commit 4fc27368, briefed with the pieces `w2l`, `in2l` and `wl`
(y 4940-5640 between R1 and R2) and told to suspect: at `rcs_w2`'s load whether the box east of W is the plate's,
whether the tail opens into it or a field line separates them, whether there is a box or contact under W after all,
what else leaves the box, whether the pull-down's gate row reaches the tail, the strip's width; at `rcs_in2`'s load
whether the box under W is a buried contact or a contact of W, whether the tab runs from plate to box, what leaves
the box west or south, whether gate rows run on east of R1, the strip's width; on thin W any pad, widening, hole or
arm from y 4950 to y 5640, the stretch over `rcs_w2`'s tail, the two stretches where chip 2 alone fails the metal
test, the length of the `?M`, the metal's place and width; and anything undrawn between R1 and R2. Nine images at
5.8-6.5x in four shots (`cache/scratch/tla/review-11/`: `w2_box4.png`, `w2_overlay.png`, `in2_box4.png`,
`r2_vcc.png` and others); the rest by `tools/px.py`, `tools/textmap.py --acid`, matrices, `tools/tl3_thin.py`,
`tools/opendiff.py`, the extraction, `tools/unsure.py`, `tools/sameconn.py 9445ad3d`.

- Finding 1, **geometry only**: `rcs_in2`'s plate has its top edge line at y 5170-5173 in both metal shots; drawn
  from y 5176. **Confirmed** (`tools/px.py col 2750 5164 5276 3 metal,metal1,acid1b`: dark at y 5170-5173, poly from
  y 5176). Fixed: `P 2722,5172:2775,5264`.
- Finding 2, **geometry only**: the heavy line at the bottom of `rcs_in2`'s box and tail is y 5262-5271; the box
  was drawn to y 5262 and the tail to y 5260. **Confirmed** (run 9's matrices: clean shot 50-85 at y 5262-5268 under
  W, both metal shots dark at y 5262-5271). Fixed: `B 2684,5237:2708,5266`, `D 2690,5214:2706,5263`.
- Finding 3, **an observation, nothing to change**: over `rcs_w2`'s tail chip 2's metal shot alone is dim for about
  15 px (y 5085-5099) and reads orange there (151/106/52 at (2700,5086)); chip 1 is yellow to y 5088 and the clean
  shot is protected throughout. The reviewer's conclusion is that the firm metal stands; so does this run's (one
  11 px bar at the tail's bottom edge across the width).
- Checked and found correct. `w2l`: no box under W (the tail unbroken tan to y 5093 in the clean shot and unbroken in
  the chip-2 stripped shot, 157-180 at y 5065-5089); the box (2712-2748, 5074-5099) with a plain centre in both
  chip-2 shots and chip 1's first stripped shot; the tongue (the tail's east edge line weaker at y 5083-5089 than
  above in five shots: clean 158-193 against 51-86, chip 1's metal 69-86 against 34-47, chip-2 stripped 84-97
  against 41-54; the chip-2 stripped shot's dark line at x 2711 is also there over plain field at y 5107, so it is
  W's ghost); the poly neck x 2726-2740 below the plate's bottom edge (red-brown to y 5077 in the clean shot); field
  south and east of the box; the gate row ends at about x 2668 with plain field at x 2676-2682. `in2l`: the box is a
  pass-over (W bright x 2690-2702 at y 5221 and y 5251 in both chips, no green hole, no pits); the tab orange from
  the plate to x 2714 at y 5251 in both metal shots, field at y 5230; the gap x 2674 field for y 5218-5296; neither
  gate row runs on east of R1. The strips: edge lines at y 5022-5024 and y 5052, y 5190 and y 5220, 28 wide. The VCC
  contacts are single rings. `wl`: W's width row by row in both metal shots from y 4950 to y 5660 never exceeds
  15 px (no pad, widening or arm); the clean shot protected throughout without a hole; the two stretches dim in
  chip 2 alone are metal in chip 1; the `?M` covers both bars; x 2697, 14 wide fits; the firm metal rightly starts
  at y 4950; W runs on south to at least y 5692. The rectangles x 2715-2775 at y 5100-5165 and y 5270-5320, a third
  at y 4950-4995 and the gaps west of W are field (`tools/opendiff.py`: nothing undrawn).
- Could not check: the tongue's diffusion and the plate's poly through the box's outlines at `rcs_w2`'s (in chip 1's
  first stripped shot the box's west outline, x 2717-2723, is as heavy as its other sides: run 9, Ambiguity 1; the
  reading rests on the clean shot and on there being no other diffusion near the box); W's continuity in chip 2 over
  `rcs_in2`'s box (`?M`). `tools/ports.py` did not run for the reviewer (the file is not executable; it runs with
  `.venv/bin/python`). Not reviewed, by the brief: W at y 4907-4950; the node strips between R1 and W (run 4).
- After the fixes: `tools/t.sh tla sameconn.py 4fc27368`: `connections identical`; `.venv/bin/python
  tools/sameconn.py 4fc27368`: `connections identical`.

Round 11: no findings that change a connection.

### Round 12 (full review of run 10's piece), 2026-11-28

A fresh reviewer agent (Claude Fable 5.2), on commit 8a4b173e, briefed with the piece `wm` (thin metal W, y 3527-4950;
the units under it are `tl1`'s and were not under review) and told to suspect: a contact of W that the trace does not
draw (the two `tl1_ub` tie boxes at (2684-2697, 4620-4650) and 608 px north: a pad, a ring, a hole, a widening, or the
box beside W in the open; the boxes at (2696,3690), (2696,3900), (2696,4508); the buried-contact boxes at (2700,3754),
(2700,4362); the gate rows' east ends at (2692,4935) and (2692,4852)); a cut or an end hidden in a dark stretch
(open colours in the clean shot under W's track, poly orange or plain ground across W's width; y 4605-4649,
y 4003-4042, y 4905-4950 with chip 1's orange at y 4926-4941); a firm stretch that should be uncertain or the reverse
(y 3944-3985, y 4552-4593, y 4096-4122, y 4700-4734); a side arm, or a second metal on the same track; the two joins
at y 3527 and y 4950. Ten images (`cache/scratch/tla/review-12/`: `col0.png`-`col2.png`, `ubm.png` (2 px maps of all
four shots), `box3690.png`, `wcontact.png`, `row4852.png`, `row4935.png`, `z3985.png`, `z4335.png`); the rest by a
scan of both metal shots (red over 172, green over 128, 3x3 means), `tools/tl3_thin.py 2686 2708 3500 4980 --thr 176
--min 8`, `tools/px.py`, `tools/textmap.py`, `tools/unsure.py`, `tools/sameconn.py 46f86677`.

- **No findings**: nothing that changes a connection, and no geometry corrections.
- Checked and found as drawn. The connection change (`tools/sameconn.py 46f86677`: only thin metal W's lower label (thin_w) and
  the inverter's output label (u3288_n) becoming one net; `tools/unsure.py` lists it as joined only through uncertain items; the label
  (2696,3600) is on a firm stretch). The ten `?M` extents and the sixteen bars of 8-13 px (`tools/tl3_thin.py`
  reproduces them). No pad, widening or side arm: no bright run of 16 px or more on W's track in either metal shot;
  flank patches that pass the test do so in chip 2 only and are bare diffusion or poly (176-179/131-140; chip 1
  139-166). The `tl1_ub` tie boxes: no contact; neither metal shot is metal-bright anywhere in the box (chip 2 at most
  164/130/88, chip 1 125/103 with red equal to green); the clean shot's green patch (x 2684-2690, y 4631-4636) lies on
  the falling edge above the box's bottom outline (red drops from 164 to 80), where W's real contact hole at
  (2741,3026-3036) is a 12 px plateau at 173-189/175-199/104-116; under W's track (x 2696-2709, y 4622-4640) the clean
  shot stays protected, so there is no 40 px cut. The box (2696,3690): centre metal-bright in both chips (200-215,
  194-244) with the clean shot tan under it (206/177/129), the only green a 4 px band at the bottom edge. The boxes
  (2696,3900), (2696,4508), (2700,3754), (2700,4362): no hole, only edge lines. The node box (2693,4688) and its copy
  (2693,4080): W full-bright with no ring, the green an edge band. The row ends (2692,4852) and (2692,4935): 17-19 px
  tall, salmon in the clean shot, no hole, no pad; at y 4852 the west sliver is metal in both chips (firm holds), at
  y 4942 chip 2 is poly-orange (156/114/57), so `?M` is right there. The firm stretches in doubt: y 4096-4122 and
  y 4700-4734 have a metal-yellow west sliver at x 2690-2694 in at least one chip with pink beneath; y 4552-4593 and
  y 3944-3985 have metal in chip 1 (184-188/162-177) at x 2700-2704 with an unbroken pink strip. The joins at y 3527
  and y 4950: the same track within 2-3 px on both sides.
- An observation, nothing to change: **y 4295-4318 is marginal** (chip 2 dark for 22 px, chip 1 dim, 144-183): firm
  by the rule (two bars of 8 and 10 px in both shots). Recorded as run 10's Ambiguity 5.
- Could not check: W's continuity across the ten `?M` stretches (no shot shows metal there); a cut of under about
  20 px hidden inside the clean shot's margins, notably at y 4931-4948 and at the two `tl1_ub` boxes; pits in the
  chip-2 stripped shot at the boxes (not resolvable).

Round 12: no findings.

### Round 13 (full review of run 11's piece), 2026-11-28

A fresh reviewer agent (Claude Fable 5.2), on commit 188a92b0, briefed with the piece `rp` (the sixteen rows onto the
pads of bus lines A-G, the plate between B's and D's pads, the bus pieces' ends and contacts, G's centre line, the row
y 5318-5338; `trace/tl2.txt` named as the neighbour, not under review) and told to suspect: a row that stops in its
last gap or two polys end to end in a gap (the clean shot's dark bar in the gap between A and B across the rows
y 3320-3340, 3452-3470, 4929-4947, 5147-5167); the row y 4929-4947 in the gap between E and F (dark in chip 1); the
plate (one poly with both pads? anything else reaching it under C or from the west? the field at x 3128-3136); the pads
of C at (3192,3892) and (3197,3958); the rows y 3882-3902 and y 3930-3950 in the open west of B; a contact on a bus
piece that the trace lacks, or the reverse; the facing ends of two pieces of one line (A at y 3128/3166, C at
y 3302/3446 and y 3906/3944). Eighteen images (`cache/scratch/tla/review-13/`: among them `plate_a.png`, `plate_b.png`
at 5x, `ab_gap_1.png`, `ab_gap_2.png` at 4.6x, `in1_efg.png` at 4.7x in four shots, `c3892_e3852.png` at 3.6x in four
shots, `rows_west.png` at 5.2x, five overviews at 2x with `tla`, `tl2` and `bw` outlined); the rest by four-shot class
strings along each row, `tools/textmap.py 3093 4492 3270 4580 3 --acid`, `tools/px.py`, `tools/tl5_tracks.py v` on all
seven lines, `tools/sameconn.py 26c1e5ec`.

- **One finding, geometry only: the plate's north-west corner.** The trace drew poly at x 3141-3150, y 4514-4530; the
  clean shot is pink there (field under B) and the plate starts at x about 3150 down to y about 4531; chip 2's dark
  line at x 3141-3144 is B's own edge at every height. **Confirmed** (`mat.py acid1b r` and `g` over x 3138-3165,
  y 4504-4540: at x 3141-3147 red 174-200 with green 97-127 from y 4504 to y 4528, the pink of field under a metal;
  salmon, green 136-172, from x 3150 at y 4520 and from x 3147 at y 4532). Redrawn `P 3149,4516:3254,4562`: the field
  between the plate and the foot of `tl2`'s poly is wider than the notes of run 11 say, not narrower. It changes no
  connection: `tools/t.sh tla sameconn.py 188a92b0`: `connections identical`; `.venv/bin/python tools/sameconn.py
  188a92b0`: `connections identical`.
- Checked and found as drawn. The plate: one outline holding both pads, a contact at each, none to C; pink under C
  north and south of it; the field at x 3128-3136 (chip 2 126-145/118-126/72-78 and chip 1 122-132/103-126/59-74 at
  x 3130-3134, against 154-162/125-130/54-62 and 110-124/73/30 on the rows y 4154 and y 4981 in the same gap; the
  clean shot green). All sixteen rows: poly in both metal shots in every gap, salmon under every metal, field east of
  every pad. The dark bars of the clean shot in the gap between A and B (also on the row y 3278-3298): chip 2 has each
  row's two edge lines straight through with no end caps. The row y 4929-4947 between E and F: continuous in chip 2,
  dark in chip 1, the ground plain above and below. The pads (3192,3892) and (3197,3958): separate; the rows west of B:
  two rows, one poly each. Pads that sit close to other nets are apart from them: E (3283,5152) from `bw`'s column
  under F, C (3192,5237) from `bw`'s pad, D (3240,5587) from `bw`'s metal corner, C (3192,3288) from the row
  y 3320-3340, B (3150,4719) from the loop's arm. The bus pieces: ends, contacts and gaps as claimed; every dark bar
  inside a piece is a drawn row or a ring; the clean shot's lows at (3108,4249) and (3152,4251) are a row's edge
  without a ring; no metal arm in any gap except `bw`'s and `tl2`'s; no undrawn poly lengthwise under any line. G is
  centred on x 3369. The row y 5318-5338: edge lines at y 5316 and y 5338-5340 at twelve places, continuous to the pad
  (2565,5329), no break at the rail's edge x 3008; the arm y 5320-5338. Nothing undrawn in x 3085-3405, y 2940-5645.
- Not checked, by the reviewer's own account: the chip-2 stripped shot is of no use between the bus metals (ghost
  fringes), so the gaps rest on the two metal shots and the clean shot, and the row y 4929-4947 between E and F on
  chip 2's metal shot alone; most contacts were seen at 2x and by the text scan (E's and G's top contacts at 4.4x in
  two shots); the ten direct rows and the four through rows at 2x only; the long row between x 2720 and x 3000 by text
  only. **Not reviewed, outside the brief: the west bus, the middle cluster's rows and tracks, `clk_tl`'s thin metal,
  and R29's three points** (run 11 found each as drawn and changed nothing there but the contact (2412,2986), the pad
  (2565,5329) and its arm).

Round 13: no findings that change a connection.

### Round 14 (full review of run 12's piece), 2026-11-28

One fresh agent (general-purpose, Claude Fable 5.2), started for this round only, on commit 99605f2b; images in
`cache/scratch/tla/review-14/` (14). The piece: `st`, everything `git diff 2417026a -- trace/tla.txt` changed (the two
buried-contact boxes, the node part west of R1, gate `in2`'s corner piece, the row y 4796-4817, the pad (2500,7910)
and its arm, `rcs_e4`'s diagonal) and three "as drawn" claims (no poly beyond a drawn end, the row y 3452-3470 against
the stub's cap in particular; nothing undrawn along the first cluster's rails; the middle VSS rail's south end).

- Told to suspect: whether the east box's tab ends at x ~3082 or runs on, and whether another poly reaches the box;
  whether anything leaves the west box, and whether either box is something else; whether the arm from the west and
  the trunk reach the pad (2500,7910) (the first test's 30 px without metal); the pad (2497,5238) with chip 2's dark
  spot; whether gate `in2`'s corner piece crosses a diffusion or touches the node below; the row y 3452-3470 and the
  stub's cap under R3.
- Checked, and found as drawn: the east box at 5x and 8x in four shots (the tab is poly at x 3074-3080, chip 2
  148/106/61, chip 1 150/80/48, closed by an outline at x 3082-3086 with plain ground beyond and pink under the bus
  metal; north and south plain; the "ring" is the cap's rim round the window, nothing leaves it, no metal over it);
  the west box at 5.5x in four shots (outer outline closed; west, north and south plain in both chip-2 shots and chip
  1's metal shot; the band x 2538-2542 dull, not orange; the cut corner as drawn); gate `in2`'s corner at 5.5x
  (`px.py col 3017`: poly continuous y 4973-5015 in both chips with no edge line across it, ending at y ~5018; the
  diffusion begins at y ~5035, a field band between them at x 3024); the row y 4796-4817 (poly x 3013-3022, pink
  under the rail); the pad (2500,7910) at 5.7x (along y 7913 the arm is yellow to x 2478, then a ring of 10-14 px
  with no orange; the trunk's ring 10-12 px, as on the pad's free north side: both metals on the pad); the pad
  (2497,5238) at 6x (chip 1 has the north metal bright across its width at y 5212-5220; rings 14-16 px north, 12-14
  px south); the diagonal at 3.6x; the row y 3452-3470 at 5.5x (`px.py row 3455`: pink at x 2990-3008, no salmon, no
  edge at x 2978-3002 in either metal shot: it does not reach the stub); the rails on four views at 2x with every
  trace, and `tools/railprof.py` down R1, R2 and R3 against all drawn poly and diffusion (no undrawn unit; the eight
  foot rows drawn); the middle VSS rail's rounded end at y ~5298 in both chips. `tools/t.sh tla sameconn.py 2417026a`:
  connections identical.
- Not checked, by the reviewer's own account: the general claim that no poly runs on beyond a drawn end (the named
  row, and a colour test of its own beyond the free ends of 93 long rectangles: no hit; "that test is weak"); under
  thin metals W and E, where `tools/railprof.py` is unreliable (of its flagged strips only E at y 4956-5039 was looked
  at: field between two diffusion edges); the long metal of `rcs_e4` beyond the diagonal; `tl1`'s metal north of
  y 5120. **Not reviewed, outside the brief**: R19's scan and the units in the middle cluster and at `clk_tl`'s driver
  (run 12 changed nothing there but the pad and its arm, which were reviewed).

Round 14: no findings.

### Round 15 (full review of run 13's two pieces), 2026-11-28

One fresh agent (general-purpose, Claude Fable 5.2), started for this round only, on commit d5a86876; images in
`cache/scratch/tla/review-15/` (18). The pieces, reviewed together (two wiring pieces of one build in one strip, no
transistor): `ws` (thin metal W from y 5640 to its pad (2697,6413), the pad, the row y 6403-6421 east to `ur`'s piece)
and `w33` (`c4l3_co` south of `tl2`'s piece: pads A, B, C, the row between A and B, the thin metal between B and C,
the neck onto the carry blob of `ur`'s top counter row); everything `git diff e1d5b99b -- trace/tla.txt` added, as nine
claims with the two joins they give (`sl_l3` = NOT `rcs_u3288`; the wire `tla` called w3376 = `c4l3_co`).

- Told to suspect. `ws`: the row under the VCC metal x 2780-3138, read from the clean shot alone (a break, a contact
  to the metal, a step onto the row y 6447-6465); the 12 px between the pad and the row south of it; a pad or contact
  of W at the four `?M` places or on the three poly rows, and whether the firm stretches are seen in both metal shots;
  the dark speck at (3178,6412). `w33`: whether the neck (3169-3187, 6560-6580) is poly or field; whether the thin
  metal ends on pad C or runs on through it into the metal south of it; whether that metal has a contact on the blob;
  whether the blob is where the cell copy puts it; pad A.
- Checked, and found as drawn. W from y 5640 to y 6392: one metal, no pad, arm or hole (`tools/tl3_thin.py`,
  `tools/textmap.py` over the four `?M` places and the three rows); the copy under W matches the master and the copy
  608 px north of it in the metal and clean shots; where the centre-line test fails (y 5897-5937, y 6037-6127) the
  full-width test leaves only bars of 7-10 px. The pad (2697,6413): a contact; about 10 px of field south of it in all
  four shots (chip 2 128/127/81, clean shot 111/150/84); ground west; the poly leaves east with no field gap. The row
  y 6403-6421: cream without a break in the clean shot under the VCC metal, field between it and `ur`'s row (a control
  rail over field reads the same grey centre), so no step; no green hole anywhere along it (`tools/tl5_tracks.py h` at
  y 6408, 6412, 6416); poly in three shots through the gap x 3140-3160. The speck (3178,6412): in chip 1's clean shot
  only; both metal shots full-bright there, no ring, no pad. Pads A, B, C: contacts in three shots, ground round each;
  the row between A and B orange at every 8 px in three shots. The neck: poly (orange in both metal shots, chip 2
  141/118/42-58, chip 1 147/92/38, against plain ground in a field gap of the same width; the clean shot salmon with no
  dip at x 3172; the side outlines run from pad to blob); as a control, the top-row blob of `mra` (the master array,
  which has no neck) shows a closed top outline with field above, at 6x. The thin metal ends on pad C (35 px without
  metal in both chips); the metal south of it has no ring, hole or pits on the blob. The extraction: 0 errors, both
  equations as claimed, `tools/unsure.py` lists `sl_l3` as joined through uncertain items.
- Findings in this file's items: none. Two remarks on `ur`'s items, geometry only, for the handoff: `ur`'s VCC rail
  `M 3630,6330 y10920 w=50` is drawn over the row y 6403-6421 where there is no metal (both metal shots bare ground at
  y 6434 and y 6540 across x 3590-3670; the metal starts at y ~6585: the case re-read item R44 already names; the
  row is open poly from x 3310 to the pad (3757,6410), no contact is involved); and the cell copy's blob
  `P 3153,6569:3191,6606` is about 8 px generous at its north-west corner (field at x 3153-3163, y 6567-6576; same net).
- Not checked, by the reviewer's own account: W's continuity at the four `?M` places (neither metal shot shows it);
  the row under the VCC metal rests on chip 1's clean shot (chip 2's stripped shot has dirt at x 3010-3033); not
  followed: `sl_l3`'s metal south of (3757,6410), `tl2`'s metal north of y 6345, the strip south of the blob.

Round 15: no findings.

### Round 16 (full review of run 14's two pieces), 2026-11-29

One fresh agent (general-purpose, Claude Fable 5.2), started for this round only, on commit 16ed5630; images in
`cache/scratch/tla/review-16/` (24). The pieces, reviewed together (supply metal and outlines, no transistor): `r2f`
(the seven supply metals of the strip x 2600-3310, y 6340-6570) and `ol` (thin metal E's width, the arm of `rcs_b1`'s
plate, node N's outline, and the four outlines left as drawn); everything `git diff 5676809f -- trace/tla.txt`
changed, as ten claims.

- Told to suspect. `r2f`: that every item is `vss` or `vcc` and joined by name, so that a wrong name or two metals end
  to end would not show in the extraction: R2's end at y ~6461 and its turn east, the VCC link's turn south over two
  poly rows into `ur`'s rail, the VSS link over the two poly columns at its west end and at its east end, the 43 px
  between the VSS link's corner and the VCC vertical, breaks in the two through rails; the greenish drifts in the
  clean shot under the wide metals read as field and not as contacts; the VCC link's north edge on the row y 6403-6421.
  `ol`: node N's west corner (field or diffusion), whether stack and node are one diffusion, whether narrowing E loses
  an overlap, the arm's bottom edge read from one profile.
- Checked, and found as drawn. R1 and the rail x 3284: continuous y 6328-6584 in both chips (`tools/tl5_tracks.py v
  --half 6` on three lines each; dark bars 8-12 px at the poly rows' edges). The VSS link: one metal with R1 across
  both poly columns (6x) and with `ur`'s rail x 3021; 30 px of bare ground to the VCC vertical. R2 ends at y ~6462
  with bare ground to y 6487; the link turns south at x 3087-3135 into `ur`'s rail; on the dim stretch y 6462-6520
  chip 1 reads 196-208/167-183 and the clean shot's protected strip is unbroken. No contact: a mark at (2862,6445)
  and the blobs on R1 are 8-10 px defects without ring or pad (`tools/textmap.py`). Nothing undrawn in the strip
  (`tools/busl_mdrawn.py` on 13 rows and 17 columns, two views, `tools/opendiff.py`). E: bright x 2907-2921 at six
  heights, the leg continuous. The arm: bottom edge ~3548, field at y 3550-3554 (`px.py col 2901`, four shots). Node
  N: the corner is pink field to y ~4195, the stack runs into the node with no line (`px.py col 2958 / 2990`). The
  tabs at YT 3158 and 4631, the strip `D 2720,3200:2785,3228` and the column's east edge: as drawn. Both `sameconn.py`
  runs: `connections identical`.
- **Finding 1: an undrawn buried-contact box with a poly tab on node N (`rcs_n4200`), at about (3046-3086,
  4187-4214)**, under the metal `rcs_cond_inv`; no file had a `B` or `P` there. The same structure as this file's
  `B 3046,3411:3066,3431` / `P 3048,3413:3082,3429`, 779 px north (6x side by side in both metal shots and the
  chip-2 stripped shot; 8x in four shots): outline, plain centre x 3052-3058, y 4194-4210, a poly tab x ~3074-3084,
  y 4191-4209 closed at x 3084-3088 with plain ground beyond, so that it joins the node to nothing; not a contact of
  the metal (no green hole). The line "y 4184-4190 at x 3058" that this run took for node N's top edge is the box's
  outline. The reviewer called it geometry only (no net joined). **Confirmed** (`r16_box.png`, `r16_boxref.png`, 7x,
  four shots; `px.py row 4201 3040 3096 3 metal,metal1,acid,acid1b` against `row 3421 3030 3096 3`: outline
  x 3043-3049, centre x 3052-3058, outline x 3061-3076, poly x ~3077-3081 (chip 2 133/93/57, chip 1 98/58/42), closed
  x 3082-3085, plain x 3088-3094, the reference's profile 2-4 px east; `mat.py metal r / b 3034 3098 4 4176 4224 4`:
  the tab closed north and south; `px.py pt`: the clean shot's centre is cream, 188-199/149-173/117-127, where the
  metal's own contact (3040,4028) is green, 151-166/156-173, and the metal keeps its width). Fixed: `B 3046,4191:
  3068,4213`, `P 3048,4193:3084,4210`, and node N's east edge at x 3066 (drawn 3072; the line x 3067-3070 in the
  clean shot), so that the tab crosses no diffusion outside the box. **Taken as a finding that changes a connection**:
  the extraction's connections are the same (below), but a buried contact and a poly on a gate's node that were not
  in the trace are in it now, and the rule counts whether a contact exists. So a fix check follows.
- **Finding 2: the VSS link's north edge is y ~6499, drawn 6505.** Geometry only. **Confirmed** (`px.py col 2900
  6484 6522 2 metal,metal1,acid1b` against `col 3068`, where `ur`'s row y 6490-6510 is open: at x 2900 the row's
  south half is metal-coloured at y 6502-6506, chip 1 186/145/66 against open poly 163/73/37, and the clean shot has
  the row salmon over its whole height). Fixed: `M 2631,6523 x3024 w=48`, `M 3024,6499 y6570 w=44`.
- After both fixes: `tools/t.sh tla sameconn.py 16ed5630` ends `connections identical`, and `.venv/bin/python
  tools/sameconn.py 16ed5630` ends `connections identical` (881 nets, 1,520 transistors alone; 2,543 nets, 4,931
  transistors, 0 errors, 0 warnings with every file).
- Not checked, by the reviewer's own account: the strip under thin W (claim 9's fourth item); the tabs at YT 3331,
  4806 and 5240; `ur`'s own column positions.

Round 16: one finding that adds a buried contact (fixed), one geometry only (fixed); a fix check follows.

### Round 17 (fix check of round 16's two fixes), 2026-11-29

One fresh agent (general-purpose, Claude Fable 5.2), started for this round only, on commit b9d77c86; images in
`cache/scratch/tla/review-17/` (7). It covered what `git diff 16ed5630 -- trace/tla.txt` changed: the box and tab on
node N with the node's east edge, and the VSS link's north edge.

- Told: the two findings of round 16 and the fixes' claims (a box joining a tab to node N; the tab closed north, east
  and south; not a metal contact of `rcs_cond_inv`; node N's east edge at x ~3066 and no diffusion under the tab
  outside the box; the link's edge at y ~6499, clear of the VCC metal and without a contact to the row under it).
- Checked, and found right. The box: the build of the reference (3046,3411) in all four shots (outline, plain centre
  x 3052-3058, orange tab x ~3072-3080: chip 2 121-136/94-111, chip 1 97-103/65-73). Closed on three sides: on the
  column x 3078 plain ground at y 4174-4182 and y 4218-4224 in both metal shots and field in the chip-2 stripped
  shot; east a closure x 3082-3086 and plain ground x 3088-3094 over the whole of y 4176-4226; no pad or ring on the
  metal x 3097-3119; nothing leaves north or west under `rcs_cond_inv`. Not a metal contact: the metal's east edge is
  x ~3059 above the box and at it (no pad), the clean shot's centre 182-203/177-185/130-143 against 149-164/168-183/
  97-105 at `C 3040,4028`, no pits in the chip-2 stripped shot, the bright centre 8 px wide against a round 18 px
  one. The east edge: at y 4222 a second dark line x 3064-3071 beside the metal's own edge line; field north and
  south of the tab. The link: at x 2670, where no poly lies under it, the edge line is y 6494-6500 and the metal
  bright from y 6503 in both chips, and the line runs straight to the corner at x 3046; the VCC link's south edge
  line is y 6461-6467 with plain ground y 6470-6482 throughout; no ring, pad or hole over x 2745-3046 (a dim stretch
  at x 2948-2966 is a blemish of chip 2, absent in chip 1).
- `tools/t.sh tla sameconn.py 16ed5630` and `.venv/bin/python tools/sameconn.py 16ed5630`, run by the reviewer: both
  `connections identical`.
- Findings: none.

Round 17: no findings.

### Rounds 18 and 19 (full review of run 15's group in two halves), 2026-12-23

Two fresh agents on claude-fable-5-2, started together at commit `30bf4aeb`, each with the round-1 brief for one half
of the group x 2835-3135, y 3000-5340: round 18 the north half (y 3000-4000, 16 transistors; 13 images in
`cache/scratch/tla/review-18/`), round 19 the south half (y 4000-5340, 18 transistors; 21 images in
`cache/scratch/tla/review-19/`). Each was given the half's transistors with their nets, the equations, the node
boxes and the shapes run 15 changed, and was told to suspect: the narrow bands between a gate row and a node box
(read from the column's side lines, not from colour), the band below `rcs_u3425`'s small box above all; whether each
arm from the column to R3 is one diffusion ((3020,3500); the speck at (3026,5263)); the gap gate at (2900-2940,
3617-3638) and the poly column at R3's west edge; the two moved load strips; the 20 px gap between R3 and
`rcs_cond_inv`'s metal with the stack and the row y 4230-4250; the step gate's rows and output box; the gate row
y 4535-4558; every gate row's west end; the plates' ends; anything undrawn in the open.

**What they checked and found as drawn** (4x and more, two to four shots, with 1-2 px profiles and text maps): all ten
loads (orange plates with the strips' lines across, tan under R2's margin up to each plate; round 19 found the moved
strips' lines at y 4583/4612 and y 4757/4786 in all four shots, each strip tan under R2 and under thin E); all
fifteen gates on the column, with the column's side lines across every row and through every band, the band
y 3432-3451 included, against controls of their own where the column is absent (y 3198-3207, 3675-3685, 4676-4684,
4848-4860, 5282-5290; the field band north of the step gate's box) that have no such lines; no line across any arm
((3020,3500) one diffusion; the speck at (3026,5263) in chip 2's stripped shot only); the transistor at (2959,3481)
and the gap gate (no bypass: pink field under R3 at y 3614-3644); in the gap x 3003-3025 the stack's diffusion and
both gate rows cross, and on the row y 4230-4250 the two polys end at x about 3001 and 3018 with field between; the
row y 4535-4558 has its channel on the column and does not reach bus line B's pad; the step gate's rows are poly
across the gap and no poly joins them under E; track A, bus line B and `rcs_cond_inv`'s metal have contacts only at
their pads; nothing undrawn in the open; the full extraction gives the ten equations.

**Findings: nine, all geometry only, all confirmed here in the photos; eight fixed, one is another file's.**

| Round | Finding | Check here | Fix |
|---|---|---|---|
| 18 | the column `D 3030,3402:3063,3482` begins at the node strip's edge y ~3411, not y 3402 (field above, no side lines) | `wl_edges.py col 3040 3380 3425 --half 1`: 148/127/74 and stripped 143/138/87 to y 3408, line y 3412-3414; `row 3400 3010 3090`: one flat stretch | `D 3030,3411:3063,3482` |
| 18 | the column south of y ~3510 lies about 5 px east of its drawing (east line x 3066-3070, drawn 3063) | run 15's rows 3547, 3638, 3852, 3940: east line x 3068-3069, west line x 3030-3032; `row 3760` and `row 3590`: x 3069 | east edge x 3066 on `D 3030,3478:..,3671`, `D 3030,3818:..,3972` and the three arms on them; the pull-downs on `rcs_x1`, `rcs_a2`, `rcs_e3`, `rcs_e4` are 36 wide (were 33-34) |
| 18 | the arm `D 3000,3648:3063,3671` abuts the south edge of the `rcs_a2` row | `wl_edges.py col 3020 3600 3680`: the row's south line y 3650, the arm y 3654-3665, line y 3670 | `D 3000,3653:3066,3671` |
| 18 | the arm `D 2995,3818:3063,3836`: the plain band is y ~3826-3838 | `col 3020 3795 3870` and `col 3045`: lines y 3822-3824 and y 3840-3841 | `D 2995,3824:3066,3838` |
| 18 | plate 4 (`rcs_b1`'s load) ends at y ~3600, drawn 3597 | run 15's cut `col 2890`: line y 3602 | `P 2845,3528:2895,3600` |
| 19 | the gate rows y 4535-4558 and y 4626-4646 are drawn 10-14 px short in the west: all six rows of the half end at R3's edge line | `px.py row 4546|4636|4721|4806 2998 3034 2 metal,metal1,acid1b`: orange poly from x 3012 on all four (159-177/106-119/54-67), the rail's line x 3006-3010, pink under the rail | `P 3012,4535:3122,4558`; `P 3048,4762 x3196 y4636 x3012 w=19` |
| 19 | node N's south edge in the gap is y ~4218; `D 2969,4187:3066,4230` runs 10 px into the field island x 2990-3030 | `wl_edges.py col 3008|3015|3022 4180 4262 --half 1`, four shots: line y 4221-4225; `px.py row 4224 2960 3070 4`: tan to x 2984 and from x 3032, not between; overlay `r15_o_nodeN.png` (4.4x) | `D 2969,4187:3066,4220`; the two columns under the row drawn up to y 4210 to meet it. The pull-down on `rcs_bd3330` is 40 wide (was 41), `rcs_x1`'s 36 (37) |
| 19 | the step gate's output box is about y 5010-5040; the line y 5044-5048 is the node diffusion's south edge | `px.py col 3056 5004 5058 2 metal,metal1,acid,acid1b`: ring y 5008-5018, centre y 5020-5032, ring y 5034-5038, a lighter sliver y 5040-5042 in the clean shot, line y 5044-5048 | `B 3042,5010:3071,5040` |
| 19 | `trace/bw.txt:46`, the poly leaving that box east: edge lines y 5011 and y 5035 at x 3078-3088, drawn y 5009-5027 | not this file's; no connection rests on its width | in the handoff, for `bw` |

`tools/t.sh tla sameconn.py 30bf4aeb`: `connections identical` (814 nets, 1545 transistors before and after);
`.venv/bin/python tools/sameconn.py 30bf4aeb` (every trace file): `connections identical` (2,564 nets, 5,418
transistors, 0 errors, 0 warnings before and after).

**What they could not check**: the poly inside the dark bands at buried contacts (the foot into load 4's tie box at
x 2932-2941, load 5's box-to-plate band y 3854-3866, the step gate's load tie: one dark band of 10-12 px, no field
seen; the ties are runs 6 and 7's readings, not this run's); thin E's `?M` stretches and the standard loads' ties
under E; the west-side diffusion of the transistor at (2959,3481) by colour in the metal shots (the stripped shot's
colour and the edge lines support it); the wires beyond x 3135; and everything under metal rests on chip 1's clean
shot and on edge lines.

Round 19 (rounds 18 and 19, at 30bf4aeb): no findings that change a connection.

### Rounds 20 and 21 (full review of run 16's group in two halves), 2026-12-23

Two fresh agents on claude-fable-5-2, started together at commit `97fd4716`, each with the round-1 brief for one half
of the group: round 20 the north part of the column on R1 (x 2520-2810, y 3030-3560: `sl_l3`'s inverter,
`tla_w3505`'s, the selector) and `clk_tl`'s driver (x 2530-2845, y 7840-8000), 11 transistors (16 images in
`cache/scratch/tla/review-20/`); round 21 the south part of the column (y 4990-5290: `rcs_w2`'s inverter, `rcs_in2`)
and the middle cluster's east column (x 3815-4125, y 3300-4170: `rcs_mu`, `rcs_in1`, `rcs_mn3852`'s two gap gates),
11 transistors (16 images in `cache/scratch/tla/review-21/`). Each was given its units with their shapes, sizes and
equations, and was told to suspect: the two loads redrawn wider in this run (`sl_l3`'s strip y 3074-3138 or from
about y 3090; where `clk_tl`'s widens) and the strips under every other plate; every gate row in the open on either
side of its rail (diffusion on both sides out to the drawn edge, a row short of or beyond it); the 20 px bands
between the selector's rows and the 13-17 px bands of `rcs_in2`'s column (active area or field); the two arms of
that column; the gap gates' column, its west edge and the VSS arm between the rows; the plates' ends, in the middle
cluster at the VCC rail's edge; the rail gates' ends east of the VSS rail and `rcs_in1`'s node strip against the
gate row; `clk_tl`'s pull-down west of its rail; any box or poly end in the open that no file draws.

**What they checked and found as drawn** (4x-6x in the two chip-2 shots with the clean shot and chip 1's metal shot,
`tools/wl_edges.py`, `tools/px.py`, `tools/railprof.py`, `tools/wl_open.py`, `tools/amr_r16.py --gaps`,
`tools/opendiff.py`, the full extraction, `tools/unsure.py --equations`): `sl_l3`'s strip has its lines at y 3070-3071
and y 3139-3140 at x 2752, 2762 and 2772 in the metal shot, chip 1's and the stripped shot with none between, and the
pocket x 2728-2745 is diffusion (stripped red minus green +7 against -5 to -9 on the field beside it); `clk_tl`'s
strip has its lines at y 7864-7865 and y 7902 at x 2745, 2758 and 2770 and widens between x about 2705 and x 2725;
the other six strips at their drawn lines at three or four columns each (3201/3230, 3402/3439, 5023/5052, 5190/5220,
3393/3423, 4069/4098), tan with no line from each VCC box to its plate; `sl_l3`'s row crossed by the diffusion's
edges at x 2549 and x 2683 with diffusion north and south on both sides of R1; the selector's west edge x 2560 on
all four rows and its east edge x about 2694 under W (clean shot tan to x 2690, pink from x 2700); its two bands
diffusion (the line x 2560 continuous, stripped +26 to +34 east of R1 against +1 to +6 on field in the same gap, tan
under R1): two pairs in series; no channel of `tla_w3505`'s gate west of the rail; `clk_tl`'s pull-down from x 2579 to
x 2648; `rcs_in2`'s column lines x 2553 and x 2591 unbroken through both bands in three shots and across both rows in
four, the bands redder than the field band west of the column between the same polys, both arms without a box-edge
line; the rail gates' diffusion ending at the second line x 4056 on gate and box rows; field south of `rcs_in1`'s row
east of the rail (no transistor on the node strip) and no poly on that strip at x 3965-3990; the gap column's line
x 4070-4073 across both rows in four shots, field in the pockets x 4052-4068, the clean shot under the thin metal
reading box, tan, gate, tan, gate, tan, edge, field down x 4100, and no line across the arm on row 3917; no hole in
the output boxes under the thin metal x 4099-4111 in chip 1's fringed stripped shot; nothing undrawn in the four
rectangles (views with every package outlined); all nine equations, the four of round 20's half FIRM.

**Findings: none changes a connection. Five geometry-only items, all confirmed here in the photos and fixed; one
comment corrected; one observation recorded.**

| Round | Finding | Check here | Fix |
|---|---|---|---|
| 20 | the VSS box of `clk_tl`'s driver, `D 2600,7888:2648,7990`, ends at y 7969-7972; field under the rail from there to a poly's edge at y 7990 (it was drawn to within 5 px of a placed `ral_cell` copy's shapes) | `wl_edges.py col 2625 7930 8010` and `col 2640 ... --layers metal,acid,acid1b`: line y 7969-7972 in four shots; clean shot tan 201/175/135 to y 7967, pink 167/131/114 on y 7976-7987, line y 7992, salmon after | `D 2600,7888:2648,7970` |
| 20 | the tie box of the driver's load, `B 2716,7896:2738,7928`, lies about 18 px east of its outline: the box is x 2697-2722, y 7905-7935, on the tail under `tl1`'s thin metal; the tab is the plate's lower band run west at y 7914-7931, with a field wedge (2725-2738, 7903-7911) above it | `wl_edges.py row 7926 2680 2750`: lines x 2695-2699 and x 2718-2724 in four shots, cream 195/168/124 on x 2703-2714 in the clean shot, open poly east of x 2723; `col 2706|2712 7880 7945`: lines y 7910-7913 and y 7934-7935, tan to y 7900 at x 2706 (the tail); `col 2732`: lines y 7902 and y 7912, poly 7916-7929, line 7934; the reviewer's 6x `review-20/d_tie_ab.png`, `d_tie_mm.png`; overlay `r16_o_tie.png` (4x) | `D 2700,7890:2720,7932`, `P 2706,7913:2745,7931`, `B 2698,7906:2722,7935`: the same three shapes on the same nets (plate tied to `clk_tl`) |
| 21 | `rcs_in2`'s two gate rows end at x about 2607 under R1's margin (drawn 2598) | `px.py row 5153|5240 2588 2620 2 metal,metal1,acid,acid1b`: clean shot salmon 187-191/119-139/81-105 at x 2602-2604, end line x 2608, pink field from x 2612; the metal shots are dark there (R1's edge line) | `P 2346,5142:2606,5164`, `P 2490,5230:2606,5250` |
| 21 | the rail-gate rows of `rcs_mu` and `rcs_in1` begin at x about 3988 and 3985 (drawn 3995) | `px.py row 3374|4113 3974 4006 2 ...`: clean shot field to x 3978, line x 3982-3988, bright from x 3992; the metal shots dark on x 3986-3994 | `P 3988,3364:4142,3385`, `P 3988,4102:4182,4124` |
| 21 | `rcs_w2`'s rail-gate row is channel-bright in the clean shot at x 2655-2664 (235/176/125), east of the channel's edge line x 2647-2650, with pink field south of it: no second transistor | `px.py row 5066 2640 2676 2 metal,metal1,acid1b` (line x 2648-2650, 209-242/135-176/81-126 on x 2654-2664, open field from x 2668); `col 2659 5046 5100 3` (node's line y 5049-5055, bright y 5061-5076, pink 181/110-131/102-131 from y 5079 with no line) | none: a strip of the node's diffusion may run under the row there for about 10 px, with field beyond; one-sided, so no device, and not drawn |
| 20 | (could not check; a comment) the trace comment on `sl_l3`'s tie says the node strip's top line is absent under W's centre; it is half-weight there | `px.py col 2696 3060 3090 2 metal,metal1,acid,acid1b` against `col 2716`: stripped 99-131 and clean 138-139 at y 3074-3078 under W, 40-50 at x 2716 | the comment corrected in `trace/tla.txt`. The tie stays as run 8 and its review left it; a line of that weight on a box's entry side is what trap 24 describes, and Re-read item R61 names this file's ties of runs 6-10 for the flank test |

`tools/t.sh tla sameconn.py 97fd4716`: `connections identical` (814 nets, 1545 transistors before and after);
`.venv/bin/python tools/sameconn.py 97fd4716` (every trace file): `connections identical` (2,564 nets, 5,418
transistors, 0 errors, 0 warnings before and after). The same two commands against `fa43dc4e` (the run's start):
`connections identical`.

**What they could not check**: the gates' wiring west of x 2520 and east of x 4125; poly inside any tie box (at
`rcs_in2`'s box under W one dark band of 8-10 px, the same in four shots as `tl1`'s copy at y 3689); the gap column's
east edge, which lies under the thin metal's own edge; the thin metals' continuity over the boxes; `sl_l3`'s tie
under W beyond the half-weight line above.

Round 21 (rounds 20 and 21, at 97fd4716): no findings that change a connection.

### Round 22 (full review of run 17's batch: R20 and R105), 2026-12-30

One fresh agent on claude-fable-5-2 at commit `d93ee181`, with the round-1 brief for the batch of three pieces
(`cache/scratch/tla/brief-22.md`). **The coordinating session started the reviewer from the tracer's brief,
unchanged, and passed its report on unedited** (the tracing agent has no Agent tool in this environment). 24 images
in `cache/scratch/tla/review-22/`.

**Told to suspect**: piece A, a contact beside a box whose "hole" is the box's floor or rim, most of all (2865,3488),
(2862,4172), (4143,4070), (2738,3027); the three pale holes; the 73 poly contacts seen only at 2.4x; a pass-over box
that does carry a contact ((2920,4182), (3057,4202)). Piece B, the moved wire's x and the jog's y, whether it now
touches anything; the green patch under E at (2914,4220). Piece C, whether `tl3`'s three boxes are the build and
without metal, their placement to the pixel, whether the east line under W could be something else, and the claim
that the other two builds have no uncovered copy.

**Checked and found as drawn**: all 85 poly contacts in four shots (the twelve beside boxes at 4x, the three pale
ones in five shots with the hole green in the fringed shot, the other 70 at 3x): each a ring, a single centre, a hole
in a widened pad, pits; the five diffusion contacts; the ten pass-overs without ring, pad or hole (clean-shot maps at
1 px: (2920,4182) frame lines only, (3057,4202) a green line along the box's east rim that runs on south, not a
hole). The moved wire's body x 6768-6782 on every bright row from y 7096 to y 8228 in both chips, no arm or pad (a
1 px scan), both corners on the overlay, the jog's body y 8232-8247; both `sameconn.py` runs identical; no free end.
E at y 3856-3881 over the edge of a field notch; at y 4222-4238 the green a diagonal band 37 px or more wide past
both of E's lines, no ring. The five boxes of piece C one build, the three in `tl3`'s column without metal (five
shots); every count quoted reproduced, and the `--rows` readings at y 4920/4930 and y 3055-3090; W at its own width
with no hole at all four stretches.

**Findings: none changes a connection; two about the evidence, both confirmed here, the notes corrected, no shape
changed.**

| Finding | Check here | Outcome |
|---|---|---|
| piece C, y 5231-5276: on the box's centre rows y 5252-5260 the east line of the fringed shot is at x 2710-2711, 2-3 px from the box's own line, and the uncovered copies lack the line at the margin's place only by 3 px of placement; the spacing against the clean shot (24-25 against 22 under W, 20-21 against 21 at the copies) still supports the claim, more weakly | `eof_edgepair.py 2682 2713 5231 5276 --layers acid1 --rows`: x 2710-2711 on y 5252-5260, x 2713-2715 on y 5248-5251; the spacing test re-run: 24/22 and 25/24 under W, 20-21/20-21 at the copies | confirmed; evidence only. "Run 17", piece C has a paragraph saying so |
| piece C, y 3049-3108: the search prints 63 hits, eight `open`; the notes named only the best. Six of the open ones viewed by the reviewer: none is the build | the count is as the tool prints | confirmed; the notes say it now |

No shape changed after the review. The run's one geometry change (the wire of trace line 202, before the review):
`tools/t.sh tla sameconn.py c2cc5e01`: `connections identical`; `.venv/bin/python tools/sameconn.py c2cc5e01` (every
trace file; 2,580 nets, 5,421 transistors, 0 errors, 0 warnings before and after): `connections identical`.

**What it could not check**: W's continuity on the boxes' centre rows (not decidable); two `open` hits and the `?`
hits of the search for y 3049-3108; the open hit (3939,3354) for y 4905-4950 seen only at 3x (a wider loop, not the
build); the free ends, by the tool only; the file's boxes under other packages' metals (x 4076-4116 at y 3398-3432,
3836-3870 and 4056-4094; x 2698-2722, y 7906-7935); which metal reaches the pad (4192,3413).

Round 22 (at d93ee181): no findings that change a connection.

### Round 23 (full review of run 18's batch: R24 and R61), 2027-01-02

One fresh agent on claude-fable-5-2 at commit `0e4398d8`, started by the tracing session with the round-1 brief for
the batch of three pieces (`cache/scratch/tla/brief-23.md`). 17 images in `cache/scratch/tla/review-23/`.

**Told to suspect**: piece `gap`, the row y 3320-3340 in chip 2's stripped shot, anything the metal shots would not
show, whether the control rows are the same picture, anything undrawn in the gap. Piece `halo`, an edge of anything
under the metal in a chip-2 shot. Piece `ties`, `rcs_in2`'s (chip 2's stripped shot), `rcs_n4200`'s neck (its colour,
and the strip's top edge on the neck and the flanks), `rcs_u3425`'s line under E, the step gate's in chip 2's metal
shot, and what lies between the two lines across the tail at the six of one build.

**Checked and found as drawn**: the four rows orange poly with unbroken edge lines under A, across the gap and under
B in both metal shots, the controls y 3247, 3289, 3547, 4246 the same picture; every dark line down the gap's centre
column from y 3296 to y 5195 in both metal shots matched to a drawn item, nothing bridging from A's five pads. The
metal x 2283 (and its neighbour) 9-12 px wide through y 2748-2892 with no ring and no line across. All fourteen
ties by matrices in two to four shots; the extraction has each load's gate on its output; `rcs_in2` matches its
twin `rcs_in3` in both chip-1 stripped shots; `rcs_u3425`'s column runs into the box at x 2925-2928 with no line
(158-178); `tools/opendiff.py` over the region: none.

**Findings: none changes a connection and no shape moves; four about the notes' wording, all confirmed here and the
notes corrected.**

| Remark | Check here | Outcome |
|---|---|---|
| `halo`: "in chip 1's clean shot and in no other" is not so: chip 1's fringed stripped shot has it too | `tools/px.py col 2277 2764 2824 6 acid1,acid,metal1`: red 111-155 over green on y 2776-2812, green over red outside | confirmed; the notes say "on chip 1's stripped die" |
| `gap`: y 3330 is not the one place; the control row y 3547 is darker still in chip 2's stripped shot, and the gap has a dark patch over field at (3126-3138, 4521-4533) | `tools/tla_mat.py acid r 3118 3144 2 4515 4537 2`: 39-62; `metal b`: 77-85 | confirmed; both support residue; the notes say so |
| `rcs_n4200`: the metal shots' "78-91, 68-76" on the neck are at y 4200; on the line's own rows they are half weight, not absent | `tools/tla_r61.py cut x 2896 2954 4202 4204`: 65-75 and 63-77 against 34-37 and 46-48 | confirmed; the notes say so. Both stripped shots carry the tie |
| step gate: chip 1's metal shot has the strip's edge line displaced on all the box's rows, walls included, so its "93 against 41" is not the tongue's; chip 2's stripped shot at 1 px and chip 1's fringed shot are | `tools/tla_mat.py metal1 r 2876 2896 2 4952 4992 4`; `tools/tla_r61.py cut x 2878 2894 4972 4979 --step 1 --layers acid,acid1` and the flank rows | confirmed; the notes drop chip 1's metal shot and cite the two |

No trace file changed in this run, before or after the review: `tools/t.sh tla sameconn.py 0e4398d8`:
`connections identical`; `.venv/bin/python tools/sameconn.py 0e4398d8` (every trace file): `connections identical` (2,580 nets, 5,421 transistors, 0 errors, 0 warnings).

**Seen in passing by the reviewer**: chip 2's dim spot on the metal x 2283 at y 2828-2837 (noted under piece
`halo`); `trace/bw.txt` line 46's row is drawn y 5009-5027 and lies y 5016-5031 in the gap between A and B (another
package's file, geometry: in the handoff).

**What it could not check**: poly's entry through each box's own band; `tools/unsure.py` was not run; the `ties`
region was not surveyed again for undrawn features.

Round 23 (at 0e4398d8): no findings that change a connection.

## Corrections from `tl1`-`tl4` (coordinator, from the handoffs of 2026-11-17/18)

Each is in the named block's notes in full; the trace fixes are on main.
- `rcs_c1`'s poly is drawn (by `tl1`). `ck_out`'s row y 5849 ends at R1's east edge (x ~2658), not on
  the pad (2745,5842), which is the top of thin metal x 2742 (fixed, ee9c0d0).
- The middle cluster's east VSS rail runs up to y 2595 and joins the west rail there (`tl3` draws
  y 2622-3060).
- The pass transistor of `rcs_cond_inv` is gated by `tl3_w3982`, not `clk_tl` (fixed, 1915f94,
  fa2a849; AMB-009). So "`rcs_cond_inv` <- `rcs_cond` while `clk_tl`" and "the step condition is
  sampled while CLK is high" are not supported. `clk_tl`'s gate contacts: (3150,3812) and
  (3150,4418) are pads with rows west into what `tl2` traced; (3152,4548) gates nothing.
- `x1`'s row ends at x 3470 on the pad (3454,3504) of the bus metal x 3456 (which also carries
  `rcs_x1`); the poly that leaves east along y 3752-3770 (`a2`) is the
  output of `tl3`'s NOR 1.
- Bus pieces: D upper and F are drawn by `tl2`, as is D middle's bottom contact (3237,4376).
- `rcs_bc3460` = NOR(`rcs_e3`, `rcs_e4`, `tl5_w4937`, `clk_tl`): two inputs more than this file says
  (so `rcs_u3425` is not simply `rcs_e3` OR `rcs_e4`); the step formula stands. `rcs_bd3330` has its
  driver (`tl2`'s piece 2, AMB-029). `rcs_n4200` has a third input, `rcs_bd3330` (marked), on the west
  part of g3, which is two polys (fixed, 0239da7).
- `c4l3_co`'s metal does not end in the small cluster: it passes over it and leaves the strip at
  y 6350. Thin E south of y 5400 is drawn by `tl2` (to a pad (2913,6327), row east along y 6316-6337).
- `tla_w3417`'s poly along y 4461 ends on gate 1 of `tl4_w4545` (`tl4`).
- The right cluster (x 4650-5050) is the same column build as the first cluster's west column,
  2125 px east and 434 px north; there is no thin metal at the place of thin metal W (`tl4`).
- The buried-contact box at (3045-3070, 3415-3440): in `tl3`'s mirror of that unit it carries the poly
  to a metal pad; part of the unit's pattern, used or not per copy (AMB-030).
- Re-read items R29, R30, R32, R33 apply here.

## Corrections from `tl2`-`tl4` (coordinator, from the handoffs of 2026-11-18, second batch)

- **`rcs_cond` and `rcs_cond_inv`** (`tl2` run 4, Tom Seddon; AMB-009 resolved the other way): wherever
  this file gives `rcs_cond` = NOT `rcs_cond_n` and `rcs_cond_inv` <- `rcs_cond` through a pass
  transistor (AMB-009), "the step condition is sampled into `rcs_cond_inv` while CLK is high", and the
  correction above that the pass transistor is gated by `tl3_w3982`: the band of `tl3_w3982` at
  (3046,4546) is a pull-down to VSS, so **`rcs_cond` = NOR(`rcs_cond_n`, `tl3_w3982`)**, and
  `rcs_cond_inv` = NOT `rcs_cond` by an inverter in `tl2`'s strip at y 4005-4145 (through its load's
  tie, AMB-031). `trace/tla.txt` was fixed in `tl2`'s commits d64bc8c and d362cb4. The statement that
  `rcs_cond` = NOT `e4` AND NOT (`e3` AND `a2`) gains the factor NOT `tl3_w3982`; the step formula does
  not use `rcs_cond` and stands.
- The unit of `rcs_n4200`: the diffusion under the g1 band is drawn from x 2990; its west edge is at
  x 2968-2971, and g1's poly runs on west over field to the gap and north (drawn in `trace/tl2.txt`).
  A width only.
- **`rcs_in1` and `rcs_mn3852`** (`tl3` runs 7-8, Tom Seddon; AMB-013): `rcs_in1` = NOT `rcs_mv`, not
  NOR(`rcs_mu`, `rcs_mv`); its node is the load strip y 4070-4096 and the box, its only pull-down under
  gate `rcs_mv`. The transistor under gate `rcs_mu` belongs to `rcs_mn3852` = NOR(`tl3_e3712`,
  `rcs_in1`, `rcs_mu`), by a diffusion branch under the thin metal x 3948-3962 and the VSS rail.
  `D 4052,3955:4090,4135` ran through 70 px of field and was split (e22fb03). `rcs_mn3852`'s upper gate
  (the bottom band of `tl3_e3712`'s poly), its VSS box, arm, column and load are drawn in
  `trace/tl3.txt`; "its other gate (above the node) is not read yet" in this file and in
  `trace/tla.txt` is out of date. Not checked, from `tl3`'s reviewer (R40): gate `rcs_mu`'s channel is
  x ~4072-4108, not 4052-4110, and the piece below it an L; east of the rail below gate `rcs_mv` reads
  field, so `D 4052,4066:4090,4135` may stop at y ~4096 and the `?D` VSS land may not exist.
- **`rcs_mv`**: its track ends on a pad with a contact (4192,4743), whose poly leaves east (`tl3`), and
  it is driven at (4193,4420) by `tl3`'s NOR `rcs_mv` = NOR(`tl3_e4852`, `tl3_w4546`) at y 4345-4514.
  It has a second gate: `tl3`'s unit e3, pad (4190,4288).
- `rcs_in1`'s unit: the VSS land below gate `rcs_mv`, drawn `?D 4005,4130:4092,4165` with
  `?C 4018,4148`, is the rail's VSS box above `tl3`'s unit e3, which `tl3` draws firm (Matt Godbolt).
- The bus piece `M 4148,3371 y3596`: its south end is a pad with a contact (4148,3592) (in
  `trace/tl3.txt`), gate of `tl3_e3550`'s NOR and of `tl3_e3712`'s inverter.
- **Bus line E is driven from `tl4`**: its top pad's poly to the pad (4270,2725) is under the sixth bus
  line, which comes down the track x 4496 from `tl4`'s inverter: `rcs_e3` = NOT `bd1_n2`. The pad
  rectangle `P 4250,2708:4290,2742` is about 8 px west of the pad (x 4258-4298): geometry only.
- The VCC rail `M 3846,3040 y5497` goes on north to y ~2922 (drawn in `trace/tl3.txt`, with E1's VCC
  contact); the VSS rail `M 4017,3050 y5300`'s south end is at y ~5296, as drawn.
- Re-read items R38 (the follower's ends here), R39, R40, R41 (thin metal E), R42 apply here.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `r3_hi_zero`'s south end: its row y 6327 ends on the pad (3973,6329), whose metal goes south to `ur`'s
  pad (3968,6410) and a poly east along y 6402-6422 (`tl3` run 11; not `sl_l3`).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- `tl3_w3982`'s driver is `eof`'s inverter U4 at (7575,8386) (run 12). For the reader of `rcs_e4`'s line through the nest at y 7888-8275: the tracks west of it are named (x 6645 `lpstb_b`, 6602 `res_b`, 6558 `rst_a`, 6514 `tl3_w3982`; `eof` runs 10-11).

## Corrections (coordinator, from the handoffs of 2026-11-20)

- The input of `rcs_u3288` that this file called g3245 ("comes from ..."): it is `rc_l3` = NOT `tl4_w3113` (`tl3` run 12: its row y 2683 is drawn through strip 3 onto `tl4`'s bus line 5; renamed at the refresh of 2026-11-20).
- The third input of `rcs_bc3460` (`tl2`'s w3722): it is `tl5_w4937` = NOT `tl4_w4068` (`tl3` run 12: the row y 2639 onto `tl4`'s bus line 4; renamed).
- The data of `tl1`'s first latch (`tl1`'s w2857) is `rcs_mn3852` (the row y 2857 is one poly from `rcs_mn3852`'s unit to the latch; renamed).

## Corrections (coordinator, from the handoffs of `eof` runs 28-35, 2026-11-21)

- `rcs_e4`'s wire ("the gate of a pull-down under the rail x 7290-7345 of bc1's untraced left column ... the poly ends at x 7370 ... its driver is NOT found"; also the comment in `trace/tla.txt`, not edited): the poly ends at about x 7390 over a field island; the pull-down is gate 1 of the NOR `eof_w15523` = NOR(`rcs_e4`, `eof_w16040`, `h_eq_r1_n`) (`eof`, piece `u15500`); the driver has been found since (`rcs_e4` = NOR(`tl1_w4678`, `tl3_e3550`), `tl1`).

## Corrections (coordinator, from the handoffs of `busl` runs 17-18, 2026-11-24)

- Geometry only, same ends: the diagonal of `rcs_e4` south of its pad (6730,8580), drawn `6732,8655 6560,8828`,
  lies 16 px west of its metal (x + y = 15403; `tools/busl_mdrawn.py h 8700`, `h 8760`; `busl` run 17).

## Run 2 (2026-11-28): re-read item R40, the three units in the middle cluster's east column

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 13:40 +0000. Piece `r40`: this file's three units
east of the middle cluster's VSS rail (x 3992-4041), re-read at their own place as R40 asks: unit A, the inverter
that makes `rcs_mu` (y 3300-3450); unit B, `rcs_mn3852`'s two lower pull-downs (y 3836-3990; its top gate, load
and the branch under the rail are `tl3`'s); unit C, `rcs_in1` (y 4040-4170). Region x 3820-4300, y 3300-4170.
Scratch: `cache/scratch/tla/survey.md`, `draft-r40.txt`, images `s1`-`s8`, overlays `o1`-`o3`.

**Result: no connection of the netlist changed except that `rcs_mu`'s load is now drawn** (it was "not drawn": the
net had a pull-down and no load, so the extraction printed no equation for it). Two pull-downs were drawn where
there is field and are now drawn where they are, on the same nets; three widths changed.

```
rcs_mu     = NOT ra_eq_r9                       unit A: pull-down 44/21 under the rail, load 24/56     firm
rcs_mn3852 = NOR(tl3_e3712, rcs_in1, rcs_mu)    unit B: the two lower pull-downs are 36/20 (were 58)    marked (tl3's load tie)
rcs_in1    = NOT rcs_mv                         unit C: pull-down 44/22 under the rail, load 25/56     firm
```

(`tools/unsure.py --equations NAME`: `rcs_mu` and `rcs_in1` FIRM; `rcs_mn3852` DEPENDS, on `tl3`'s uncertain tie
of its load.) Full extraction: 2,547 nets, 4,931 transistors (one more: the load), 0 errors, 0 warnings.

### What was wrong: the "diffusion column just east of the rail"

This file drew every unit of the column on a diffusion column x 4052-4110 directly east of the rail, "as in the
first cluster". `tl3` run 8 found 70 px of it to be field. The rest, read here:

- **East of the rail the open gap x 4050-4070 is field everywhere in this piece.** The gap between the rail (east
  edge x 4047) and the thin metal x 4099-4111 shows the clean shot's open colours between two protected margins,
  which at 2.5x looks like an outlined box. It is not one: `tools/px.py col 4070 3200 3316 8 acid1b,acid` reads
  the same khaki (152-156/133-142/93-102; chip-2 stripped 151-155/142-152/89-100) for 150 px north of unit A's
  gate without a line across, and the gap's values are those of the field below each unit, not of the diffusion
  strips in the same gap (chip-2 stripped red minus green 3-11 against 14-15 on unit A's node strip; clean shot
  8-16 against 22-36).
- **The column exists only at unit B, and is x 4072-4108**, its east third under the thin metal (R40's guess
  "an edge at x ~4072" is right). Rows through it (`px.py row 3875 / 3895 / 3917 / 3941 / 3960 / 3976 4042 4126 3
  all`): a diffusion edge crosses both gate rows at x 4069-4075 (chip-2 metal 59/26/5 and 59/21/5 on a poly that
  reads 150-180 either side); west of it the rows lie on field (row 3875, x 4054-4066: 158-165/146-163/78-80,
  chip-2 stripped green over red; row 3960 likewise); under the thin metal the clean shot is tan between the
  rows (167-204/153-184) and bright salmon under them (219-249/146-188, a gate over its channel), and the
  column's east edge is a dark line at x 4108-4111 at every height. Down it (`px.py col 4082 3838 3998 3
  metal,acid`, `col 4101 ... acid1b,metal1`): node, gate `rcs_in1` y 3886-3906, the VSS arm y 3909-3926, gate
  `rcs_mu` y 3929-3950, the branch's end y 3952-3981, pink field from y 3988.
- **Units A and C are rail gates** (the build of `tl3`'s units 3 and of the inverter at the rail's south end):
  the pull-down is under the rail only, between the rail's VSS box and the node, which is the load's strip
  passing under the rail on its way to the output box east of it.

### Unit A: `rcs_mu` = NOT `ra_eq_r9` (traced; firm)

- Under the rail (`px.py col 4028 3306 3440 4 acid1b,metal1`; `row 3340 / 3374 / 3400 3980 4062 3
  acid1b,metal1`): the VSS box x 4012-4056, y 3322-3348 with its contact (4030,3348); the gate y 3364-3385,
  bright salmon 229-244/156-181 over x 4013-4051 with an edge line across the poly at x 4007-4010 and paler
  salmon (poly over field, 211-229/152-169) west of it; the node, tan, y 3388-3412. The box and the channel end in the east at a second dark line at x ~4056 in both metal
  shots, 9 px beyond the rail's own edge line (review round 4; `px.py row 3340 / 3374 4038 4066 2 all`; the node's
  row 3407 has the rail's line only). **Pull-down 44/21** (was 84/22, half of it on the field east of the rail).
- East of the rail the node is a narrow strip (light interior y 3402-3412 between two edge lines; `px.py col 4070
  3316 3452 4 all`) from under the rail, with no edge line at the rail's edge, to the output box
  (4078-4116, 3398-3432). The gate poly runs on east over field to its stem and pad (4148,3335).
- **The load, new** (`s3_mu_load.png`, 4.6x, four shots; `px.py row 3404 3856 4056 4 acid1b,acid`, `col 3928 3336
  3450 3 all`): the strip runs west from under the rail through the open gap (x 3944-3984, chip-2 stripped red
  minus green 18-24) and under a plate x 3882-3938, y 3378-3440 onto the VCC box that `tl3` draws under the VCC
  rail (x 3819-3879, y 3363-3572). The strip's edges cross the plate at y 3390-3396 and y 3420-3426: **load
  24/56**.
- **The tie is read in the open** (nothing lies over it): a heavy-outlined box (3914-3946, 3345-3378; plain
  centre x 3923-3932, y 3357-3363: chip-2 metal 147-160/120-141/72-77, chip 1 red equal to green) sits on the
  plate's upper edge at its east end, with one 12 px dark band (y 3366-3378) between its centre and the plate's
  upper bar, so there is no room for field between them; east of the box the tail, a diffusion x 3945-3962
  (chip-2 metal plain, blue 80-92; `px.py row 3358 3896 3980 3 all`), runs from y 3354 down into the strip with
  no edge line across (`px.py col 3951 3336 3430 4 all`: light from y 3356 to y 3416). The plate's outline is
  closed on its other three sides. Drawn firm (Ambiguity 1 below).
- The output pad (4192,3416), R38's "top end not looked at": `tools/tl5_tracks.py v 4192 3300 3470` and
  `tools/textmap.py 4160 3330 4222 3440 3`: ring y 3402-3411, bright centre y 3414-3423 in both metal shots, a
  green hole in the clean shot; north of the ring 9 px of bare open ground (y 3393-3399: 8-9 and 6-7 in the two
  metal maps, green in the clean shot). The metal arrives from the south only; the diagonal metal that passes at
  y 3366-3386 (from the track x 4192 north of here to the lower piece of the track x 4148) is another net, 16 px
  from the ring. As drawn.

### Unit B: the two lower pull-downs of `rcs_mn3852` (traced; widths only)

- The column as above; both pull-downs **36 wide** (were 58): gate `rcs_in1` 36/19, gate `rcs_mu` 36/20.
- The node's band y 3847-3862 comes from under the rail (`tl3`'s strip) to the column; between it and gate
  `rcs_in1`'s row west of the column is field (`px.py col 4063 3830 3996 3 all`, y 3872-3878 green over red in
  the chip-2 stripped shot), and under the rail there too (pink, 188/127/118 at (4042,3875)).
- The rail's VSS box x 4002-4040, y 3888-3928 (`px.py row 3895 3984 4056 4`, `col 4020 3830 4000 4`; its east
  edge from review round 4: `px.py col 4043` and `col 4047 3878 3936 3` are tan only at the arm's height), contact
  (4018,3910) as before; its arm east, interior y 3912-3924, joins the column between the two gate rows with no
  edge line from the box to x 4090 (`px.py row 3917`).
- Below gate `rcs_mu` the column ends at y ~3982 and a band y 3968-3982 leaves it west onto `tl3`'s band under
  the rail (`px.py row 3976`: plain from x 4051 to x 4090 without an edge), the branch that makes this the third
  pull-down of `rcs_mn3852` (`tl3` run 8, unchanged). West of the column between the band and the gate row:
  field. "The piece below it an L" (R40): yes.
- Gate `rcs_in1`'s row lies at y 3886-3905 along its length (`px.py col 4135` and `col 4215 3872 3916 2`); it was
  drawn 3 px north. Its west end is at the rail's edge (x ~4050); the VSS box under the rail has no poly across
  it (`px.py row 3895`: tan x 4004-4036).

### Unit C: `rcs_in1` = NOT `rcs_mv` (traced; firm)

- **The pull-down is under the rail** (`px.py col 4026 4050 4182 4 acid1b,metal1`): node (the load's strip) tan
  y 4082-4098, gate `rcs_mv` y 4103-4122 bright salmon 235-240/149-171 (a gate over its channel), tan again from
  y 4130: the rail's VSS box, which `tl3`'s cell `tl3_enor` draws with its contact (4027,4162). The channel is
  x 4013-4051 (`px.py row 4112 3980 4062 3 acid1b,acid,metal1`: an edge line across the poly at x 4007-4010,
  poly over field west of it; `row 4136`: the box x 4013-4051, pink field west of it), and its east edge, like unit A's, is the second dark line
  at x ~4056 (review round 4; `px.py row 4113 / 4136 4038 4066 2 all`). **44/22.** This is what
  this file's old comment meant by "the poly runs on west under the rail and is bright there: it also gates
  something under the rail (not read)".
- **East of the rail below gate `rcs_mv` is field** (`px.py col 4068 4046 4180 3 all`: y 4133-4160 reads as the
  open field at y 4046-4058 in all four shots; `s7_c_east.png`, 4.5x: the "box" there is bounded by the rail's
  edge, the thin metal's edge, the gate row and the next unit's arm). The transistor drawn there (38/22, on a
  `?D` land with a `?C`) did not exist; the land's part under the rail is `tl3`'s VSS box. Same nets, and the
  equation no longer rests on an uncertain item.
- East of the rail the node's strip (y 4079-4095) runs from under the rail to the output box (4076-4114,
  4056-4094), as before.
- The load (`s8_c_load.png`, 4.4x, four shots; `px.py row 4084 3820 3996 4 all`, `col 3927 4040 4160 3 all`):
  VCC box x 3824-3878, y 4071-4130 with one contact (`tools/textmap.py 3818 4040 3884 4180 3`: ring, bright
  centre x 3839-3851, y 4088-4112; R29's question about VCC boxes: one box, one contact here); plate x 3882-3938,
  y 4048-4118 with the strip's edges across it at y 4067-4073 and y 4094-4100: **load 25/56**.
- **The tie, re-read** (it was drawn `?P`/`?B` "as in the first cluster", 12 px east of where it is): the same
  form as unit A's, turned over. A heavy box (3912-3944, 4120-4150; plain centre x 3920-3932, y 4130-4136) hangs
  on the plate's lower edge at its east end (one 10 px dark band, y 4118-4127, between the plate's lower bar and
  the centre); east of it the tail lies under the thin metal x 3948-3962, where the clean shot is tan without a
  break from the strip down to y 4134 (`px.py col 3956 4050 4166 4 acid1b,acid`: 195-202/147-180/133-143, no
  edge at the strip's lower side; pink above y 4062 and below y 4150), x 3943-3963 (`px.py row 4133 3890 3984 3
  all`). Drawn firm (Ambiguity 1).

### Ports of run 2 (`ports.d/tla.txt`, started with this run)

| Name | Layer | Place | Direction | What |
|---|---|---|---|---|
| `ra_eq_r9` | M | (4148,3320) | in | north end of the bus piece x 4138-4160 above unit A's gate pad (4148,3335); R9's match, from `r9m` |
| `rcs_mn3852` | M | (4233,2852) | out | top of the bus piece x 4222-4245 from unit B's output pad (4225,3852); `tl3`'s row y 2857 lands on its top pad |
| `rcs_mv` | M | (4192,4748) | in | south end of the bus piece x 4183-4205 from unit C's gate pad (4195,4112); `tl3` draws its pad (4192,4743) and its driver's contact (4193,4420) |

`tools/ports.py --prefix tla`: 2 meetings, both the same place and **not a join**: `rcs_mn3852` M (4233,2852) against
`tl3`'s and `tl4`'s `ck_out` P (4250,2810), 36 px, names differ. The bus piece ends on its pad (ring y 2841-2850,
bright centre y 2853-2859, hole in the clean shot) and there is no metal north of it (`tools/tl5_tracks.py v 4233
2780 2900`: no metal in either chip y 2780-2851); `ck_out`'s row y 2808-2817 passes 25 px north of the ring with
open ground between (`tools/textmap.py 4206 2796 4262 2880 3`). Two ports without a partner (`ra_eq_r9`: `r9m` has no
ports file; `rcs_mv`: `tl3` lists the pad's poly at x 4250, not the pad).

### Ambiguities of run 2

1. **The two ties are drawn firm**, unlike most load ties of these clusters. What is seen: the box directly on
   the plate's edge (one outline band between the plate's bar and the box's centre, 10-12 px, the width of the
   box's other sides), the tail beside the box (one band between), the tail running into the strip without an
   edge, the plate closed on its other sides. What is not seen, as for every buried contact: the poly and the
   diffusion inside the box's outline. Unit A's is in the open in all four shots; unit C's tail is under the thin
   metal x 3948-3962 (read from the clean shot's protected colours). If either were not a tie, the plate would
   float; no other reading was found. The thin metal over unit C's tail is `tl3`'s item (`?M` there, AMB-032).
2. **The joins under the rail's east edge line** (x 4045-4051): unit A's and unit C's node from under the rail
   to the strip east of it, unit B's arm and band. Each is read from diffusion colour within 3 px either side and
   no line across in the chip-2 stripped shot (the rail's own edge line lies there in the metal shots). If unit
   A's or C's were cut, the unit's output box would be on nothing.
3. **Unit A's output box under the thin metal x 4099-4111** ((4101,3413): a bright spot in a dark stretch, in
   both metal shots): `tl3` draws the metal `?M` there and reads no contact (trap 26). Not re-read here; a
   contact there would put `rst_ck` on `rcs_mu`.
4. `rcs_in1`'s box under the same thin metal ((4102,4074)): `tl3`'s `?M`, "not decided" in its comment. Not
   re-read here.

### Not done after run 2

- R40 for the middle cluster is done with this run. **R40's second half, "the same check in `tla`'s first
  cluster"** (every unit drawn on "a column just east of R3", x 3030-3063, and its mirror west of R1), is not
  done: that is the next piece. Start with `px.py col` down x 3046 and x 2571 (the gaps beside R3 and R1) from
  y 3000 to y 5330 against this run's field values, then each unit as here.
- The rest of this file's Not done list above is unchanged (R29, R30, R32, R38's other ends, R39, R41, R42;
  `rcs_b1`; the west column y 3590-4940; thin metal W).
- `ports.d/tla.txt` holds only this piece's three wire ends; the file's other ports are still only in the tables
  of "Status" and "The west column".

## Run 3 (2026-11-28): re-read item R40's second half, the columns beside R3 and R1

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 14:28 +0000. Piece `r40b`: "the same check in `tla`'s
first cluster" (R40): every unit drawn on the column just east of R3 (x 3030-3063) and on its mirror west of R1
(x 2550-2592). Regions x 2940-3090, y 3000-5310 and x 2520-2660, y 5095-5310. Scratch: `cache/scratch/tla/survey.md`
("run 3"), images `r40b_s1`-`r40b_s8` (`s3`-`s7` with every package's trace outlined).

| Unit | y | Pull-downs (gate, y) |
|---|---|---|
| `rcs_c1` | 3039-3183 | `rcs_b1` 3074, `rcs_a2` 3157 |
| `rcs_u3288` | 3218-3372 | `rc_l3` 3246, `rcs_bd3330` 3330 |
| `rcs_u3425` | 3402-3482 | `rcs_bc3460` 3461 (its second transistor, the gate `tla` called iso2958's, is under the rail: not this piece) |
| `rcs_b1` | 3478-3662 | `rcs_x1` 3547, `rcs_a2` 3638 (its third, under thin metal E: not this piece) |
| `rcs_bc3460` | 3818-3972 | `rcs_e3` 3852, `rcs_e4` 3940 (`tl2` draws the two above, y 3722 and 3808) |
| `rcs_cond` | 4514-4663 | `tl3_w3982` 4546, `rcs_cond_n` 4636 |
| `rcs_cond_n` | 4690-4842 | `rcs_in2` 4722, `rcs_in3` 4806 |
| `rcs_in3` | 5122-5266 | `rcs_e3` 5157, `rcs_e4` 5240 |
| `rcs_in2` (west) | 5120-5282 | `rcs_w2` 5153, `rcs_e4` 5240 |

**Result: found as drawn. No connection changed; one item lost its `?`; review round 5 moved two node strips and six arm ends by 7-12 px (geometry only).** `rcs_b1` =
NOR(`rcs_a2`, `rcs_u3425`, `rcs_x1`) is firm now (`tools/unsure.py --equations rcs_b1`; 1,002 of 1,464 equations
firm, was 1,001; uncertain items 1,235, was 1,236). Full extraction 2,547 nets, 4,931 transistors, 0 errors, 0
warnings; `tools/t.sh tla sameconn.py f5adf76a` and `.venv/bin/python tools/sameconn.py f5adf76a`: connections
identical.

### Why the middle cluster's mistake is not repeated here

In the middle cluster (run 2) the "column just east of the rail" lay in a 50 px gap between the rail and a thin
metal, where the clean shot's open colours between two protected margins pass for an outlined box. **Here nothing
lies east of R3 before bus line A (x 3097): the column is in the open**, and both chip-2 shots show it plainly
(outline, gate rows, node boxes: `r40b_s2.png` at 4x, `s3`-`s6` at 2.7-3x). Measured all the same, as R40 asks:

- **Every column end to end** (`tools/px.py col 3046 3000 3700 6 acid1b,acid,metal`; `col 3036 3784 4004 4`,
  `col 3036 4496 4860 4`, `col 3036 5104 5304 4`, `col 2571 5104 5304 4 metal,acid,acid1b`). In the chip-2
  stripped shot red minus green is -9 to +6 on the field between the units (y 3198-3204, 3378-3396, 3678-3684,
  3976-4000, 4672-4680, 4848-4860, 5284-5304), 15-30 on the column's diffusion and 30-45 on the gate rows. Each
  unit reads arm, gate, node, gate, arm, as drawn. The VSS section between `rcs_u3425`'s gate and `rcs_b1`'s gate
  `rcs_x1` (y 3478-3530) is a large open diffusion (clean shot green, 133-143/140-164/84-104; chip-2 stripped
  165/141/99: trap 21).
- **Each gate's channel** (`px.py row Y 2952 3084 3 metal,metal1,acid,acid1b` at the fifteen gate rows; `row 3074 /
  3246 / 3547 / 4722 3016 3074 1 metal`): a diffusion edge line crosses every gate row on each side of the column,
  at x 3027-3028 and x 3064-3065, and at x 3031-3032 and x 3068-3069 for the four rows of `rcs_b1` and `rcs_bc3460`
  (those two units lie 4 px east, in both chips). 37 px centre to centre; drawn x 3030-3063 (33). Each edge is
  within 2-5 px of its line: **not redrawn**. The west unit (`row 5153 / 5240 2528 2612 3`): lines at x 2549-2552
  and x 2588-2591, about 39; drawn 42. Gate lengths (`px.py col 3052 Y-22 Y+22 1 metal`): the two edge lines are 28
  px apart centre to centre at every gate (a bright band of about 20); drawn 16 to 25, not redrawn.
- **What the gate rows do under the rail: nothing.** Each row comes from the east, crosses the column, lies on
  field for x 3009-3021 and ends at the rail's edge line (x 3004-3009). Under R3 at every one of the fifteen rows
  the clean shot is the rail's field (pink 184-205/115-128 with the olive stripe 152-170/139-157 down the middle),
  never the salmon of a poly: no rail gate like units A and C of the middle cluster. The west unit's two rows end
  at R1's west edge likewise (`px.py row 5153 / 5240 2594 2662 3 acid1b,metal1`: pink and olive under R1; the rail
  gate of `rcs_w2` at y 5066, for comparison, 238-250/168-183).
- **The nodes' strips west under the rail** are the pale bands of the chip-2 stripped shot at y 3105-3124,
  3278-3297, 3412-3445, 3882-3901, 4578-4600, 4755-4772 and 5186-5208 (east) and y 5193-5207 (west, eastwards), as
  drawn. Their loads west of R3 are not part of this piece (R30, R32(c)-(e), R41).
- Nothing is undrawn inside the units' own rectangles (x 2940-3080 at y 3000-3195 on `r40b_s1.png` with this
  file's trace; y 3195-3675, 3770-4015, 4490-4870 and 5095-5310 on `s3`-`s6`, and x 2520-2660, y 5095-5310 on
  `s7`, with every package's trace outlined), except the node box without a poly at (3045-3070, 3415-3440), which
  is AMB-030. The stretches of the column between those cuts (y 3675-3770, 4015-4490, 4870-5095) hold other units
  (`tl2`'s, the AND-OR-INVERT, the step gate) and were not looked at in this piece.

### The VSS join at (3020,3500): `?D` made firm

`?D 2968,3470:3035,3528` was the box under R3 with the contact (2990,3500) and "its join to the column's top (join
seen only as a heavy line at the rail's edge: assumed, as in the other units)". Read (`r40b_s8.png`, 4.2x, three
shots; `px.py row 3490 / 3500 / 3515 2986 3040 2 all`; `px.py col 3008 / 3014 / 3040 3462 3544 2 acid,acid1b`):

- under the rail the clean shot is tan (195-204/150-183) without a break from x 2986 to x 3018; then one line (red
  83-94 at x 3024, 3-5 px under 110); then the open diffusion. In the chip-2 stripped shot the line is at
  x 3016-3022 (red 60, 7-9 px under 100), with red minus green 16-25 west of it and 23-46 east of it;
- the box's upper and lower edges under the rail are at y 3482 and y 3532, the open part's at y 3477 and y 3535
  (the two gate rows);
- one line of 6-9 px cannot be two diffusion edges with field between.

So it is one diffusion with the rail's edge line across it, and it is drawn `D`. **The same is true of every arm of
these columns** (fourteen joins of an arm to its box under the rail, drawn firm from the start). The line's depth
does not tell a join from a gap: across x 3000-3030 the chip-2 stripped shot's darkest red is 39-84 at the arms,
60 at this join, and 31 and 83 at two places with field on both sides (y 3390, y 3290); 42 over 14 px where a box
under the rail ends against field (y 3200). What is read is what lies either side of the line.

### Ambiguities of run 3

1. **The joins under R3's east edge line and R1's west edge line**: every arm of the columns to its VSS box under
   the rail, and the join at (3020,3500). Each is read from diffusion on both sides up to one line of 6-9 px at the
   rail's edge, and edges that agree within 5 px; under the line itself nothing is seen in any shot (the rail's
   edge in the metal shots, the etch line in the stripped ones). If one were cut, that unit's column would have no
   VSS at that end. This is Ambiguity 2 of run 2 for this cluster.
2. `rcs_u3425` = NOR(`rcs_bc3460`, `rcs_b1`) stays marked: `rcs_b1`'s transistor rests on the link
   `?D 2936,3462:2972,3500` in the gap between thin metal E and the rail, and its gate has no connection found
   (Not done, above). Not re-read here.

### Not done after run 3

- R40 is done for `tla` with this run (both halves).
- Next for this file, in the order of the re-read list: **R23 and R42 for the first cluster's rail gates** (the
  step gate's three pull-downs at y 4938, 5010, 5065 under R3; `rcs_w2` at (2625,5066) and `tla_w3505` at
  (2626,3243) under R1): a second patch of the same device beyond the rail, and the box's edge at the second dark
  line about 9 px beyond the rail's own (run 2, review round 4). Then **the loads west of R3 and east of R1 of the
  units of this piece** (R30; R32(c)-(e): the ties at y 3134, 3307, 4615, 4790, 5216 drawn by analogy, each
  load's gate poly beyond its tie box; R41: thin metal E over the tie boxes), R32(a) (the gate rows' ends on the
  bus pads), R29, R38's other ends, R39.
- The rest of this file's Not done list is unchanged (`rcs_b1`; the west column y 3590-4940; thin metal W;
  the boxes without a poly; bus pieces; `ports.d/tla.txt` for the file's older wires).

## Run 4 (2026-11-28): re-read items R23 and R42, the first cluster's rail gates

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 15:14 +0000. Piece `rg`: the pull-downs of this file that
sit under a rail ("rail gates"), re-read for R23 (a second closed patch of the same device beyond the rail) and R42
(the box's edges against the rail's own edge lines; poly against diffusion in the gap between a rail and a thin
metal): the step gate's three under R3 (x 2880-3080, y 4890-5150), `rcs_w2` (x 2530-2700, y 5000-5110) and
`tla_w3505` (x 2560-2700, y 3190-3300) under R1, and, of the same build in this file though outside the package's
region, the pull-down of `clk_tl`'s driver (x 2525-2700, y 7845-7970). Not in this piece: the top unit
`sl_l3` (found on both sides of R1 in 2026-11-17's review rounds 1 and 2), the selector (drawn across R1 from
the start), the AND-OR-INVERT's gates under R3 (R32(b); `tl2` re-read its g3) and `rcs_b1`'s transistor.
Scratch: `cache/scratch/tla/survey.md` ("run 4"), images `rg_s1`-`rg_s5`, overlays `rg_o1`, `rg_o2`;
`tools/tla_mat.py` prints a matrix of `tools/px.py`'s numbers (the commands below give the same numbers row
by row).

**Result: no connection changed; six widths.** `tools/t.sh tla sameconn.py 73f39883` and `.venv/bin/python
tools/sameconn.py 73f39883`: connections identical. Review round 6 (full): no finding that changes a connection; two
geometry-only fixes (the two gate rows' west ends, two rail boxes' east edges). Full extraction 2,547 nets, 4,931 transistors, 0 errors, 0
warnings.

| Pull-down | Gate | Was | Is | What was found |
|---|---|---|---|---|
| step gate, (2964,4938) | `rcs_in1` | 52/18 | 69/18 | the box runs on west of R3 to thin metal E |
| step gate, (2964,5010) | `rcs_in2` | 52/19 | 69/19 | the same box |
| step gate, (3004,5065) | `rcs_in3` | 38/20 | 70/20 | a second part east of R3 (R23) |
| `rcs_w2`, (2626,5066) | `rcs_c1` | 54/18 | 44/18 | the box's east edge is 12 px inside R1's edge line |
| `tla_w3505`, (2626,3243) | `r3_hi_zero` | 57/18 | 44/18 | the same |
| `clk_tl`'s driver, (2615,7908) | `ck_out` | 52/24 | 66/24 | a second part west of its rail (R23); east edge as `rcs_w2`'s |

### The rails' own edge lines

Under a rail a diffusion's edge and the rail's edge are two lines, and which is which is read from a row where the
rail lies on field. R3's east edge line is at x 3006 (`px.py row 4882 2984 3030 2 metal`: bright to x 3000, 62-70 at
x 3006, 143 at x 3012; the same at y 4876-4894, above the step gate); its west edge line at x 2950-2954, thin metal
E's east edge line at x 2926-2928, and the open gap between them x 2930-2948. R1's metal at these units is bright
x 2608-2650 with edge lines at x 2601 and x 2659.

### The step gate's box under R3: gates `in1` and `in2` (traced; 69 wide)

- **East edge, as drawn** (x 2998): a second line 8 px inside the rail's own (`px.py row 4912 / 4936 / 5008 2984
  3030 2 metal`: red 83-92, 65-75 and 72-119 at x 2998, a bump at x 3000-3002, the rail's line at x 3006; clean shot
  dark at x 2996-2999, then the margin's pink or salmon). It is absent at y 5038-5044, where the node's strip goes
  on east, and at gate `in3`'s rows. East of the rail above `in1`'s row and between the two rows is field (chip-2
  stripped red minus green -4 to +8 at y 4915 and y 4960), and no edge line crosses `in1`'s row there (`px.py row
  4936 2984 3030 2 metal`: 145-178 over x 3012-3030). No second part in the east.
- **West: the box runs on out of the rail through the gap to thin metal E** (`rg_s4.png`, 5.5x, three shots). The
  trace had its west edge at x 2947, the rail's. Read:
  - in the gap (x 2932-2948) the two gate rows are poly (chip-2 metal blue 35-61) and the stretches above, between
    and below them are plain (blue 78-92): the U's top band (y 4904-4916), **the stretch between the rows
    (y 4955-4992)** and the U's bottom band (y 5030-5042). The three read alike and unlike the field in the same
    gap above and below the gate, in all four shots (`px.py pt 2940,4860 2940,4884 2940,4910 2940,4972 2940,4982
    2940,5036 2940,5092 2940,5112 2940,5180 2940,5300 all --r 3`): chip-2 stripped red minus green 28-47 against
    4-13; clean shot red over green by 30-40 against green at or above red; chip-2 metal 170-172/133-136 against
    162-164/139-145;
  - no edge line crosses either gate row between E's edge line and the rail's (`px.py row 4934 / 5006 2922 2962 2
    metal,metal1`: chip-2 red 154-168 flat over x 2934-2946) (trap 38's test);
  - the U's inner field is the strip x 2906-2926, y 4920-5027 **under thin metal E**: a closed rounded outline,
    green inside in the chip-2 stripped shot, pink in the clean shot (193/140/112 at (2918,4972), against
    158/164/101 on the top band under E at (2914,4915)). The gap's stretches lie outside that outline.
- So the VSS box and both channels are x 2930-2998. The gate rows go on under E past the box's edge, to x ~2913
  and x ~2919 (review round 6).
- Gate lengths in the open gap (`px.py col 2940 4898 5054 6 metal`): edge lines at y 4922 and y 4952, y 4994 and
  y 5024 (30 centre to centre, poly about 22); drawn 18 and 19, not redrawn.

### Gate `in3` (traced; 70 wide): a second part east of the rail

`rg_s2.png` (5.5x, four shots); `px.py row 5066 / 5090 3004 3064 2 metal,metal1`.

- **One heavy line, in both metal shots and the chip-2 stripped shot**, comes down x 3038-3040 from the node's
  buried-contact box, **crosses the gate row** (chip-2 metal red 47-62, chip 1 35-45, on a poly that reads 150-188
  either side, blue 47-71), goes on to y 5096, west along y 5098-5100 to x 3018, south along x 3017 to y 5120 and
  east along y 5121 as the upper edge of the unit's arm. East of it and in the pocket x 3020-3060, y 5104-5118 is
  field (chip-2 stripped red minus green -8 to +6; clean shot khaki, green 131-143).
- Inside it, below the gate, is a plain patch x 3012-3036, y 5084-5096: not poly (chip-2 metal blue 74-88); chip-2
  stripped red minus green 13-28 at y 5092 and 7-16 at y 5086 (a 12 px band between two edges: trap 38's flanks);
  in the clean shot red-brown like the arm at y 5128-5134 (green 66-100, red over green by 23-54).
- Above the gate the node's strip (y 5030-5048) lies against the row from the rail to the same line.
- Between the patch and the box under the rail lies the rail's own edge line (x 3006; clean shot tan to x 3008,
  dark x 3011-3017): one line, the standing of every arm of this column (run 3, Ambiguity 1).
- The box's west edge under the rail is the dark line x 2966-2968 of the clean shot (`px.py row 5088 / 5064 2944
  2990 2 acid1b`: tan, and at the gate rows bright salmon 213-252, from x 2972; pink field west of it); the poly
  runs on over field to x ~2956 (paler salmon x 2956-2962).
- So the channel is x 2969-3039: the pull-down drawn 38 wide under the rail is 70.

### `rcs_w2` and `tla_w3505` under R1 (traced; 44 wide each)

`rg_s3.png` (4x, four shots; `rcs_w2`); `px.py row 5040 / 5064 / 5096 2584 2692 3 metal,acid1b` and `row 3216 / 3244
/ 3264 2581 2692 3 metal,acid1b`.

- **East edge**: a line at x 2647 in the chip-2 metal shot, 12 px inside the rail's edge line, and dark x 2647-2650
  in the clean shot, **at the gate rows and the VSS rows and not at the node rows** (y 5036-5044; y 3212-3220: tan
  through to x 2662, the node's strip going east to the load). East of it under the rail's margin the gate rows are
  salmon (poly over field, 215-240/135-176 at x 2656-2662) and the VSS rows pink (`px.py col 2656 4980 5130 6
  acid1b,metal,acid,metal1`: 186-197/105-131/100-128 beside the VSS box as above the unit, where the rail lies on
  field; at 4x the pink strip beside the salmon looks like more of the gate). The poly ends at x ~2672, as drawn.
- **West edge**: one line at x 2599-2602, bright salmon from x 2605.
- **No second part** (R23). West of R1 below each gate is field (chip-2 stripped red minus green -18 to +7 at
  y 5084-5108 and -22 to +7 at y 3264-3294; chip-2 metal plain from the row's lower edge down, with no line), and no
  edge line crosses either row west of the rail (`px.py row 5066 / 3244 2560 2612 3 metal,metal1`: chip 2 151-169
  flat). In the gap east of R1 (x 2662-2680) below each gate the chip-2 stripped shot reads about 0-20 (a streak of
  12-29 at x 2668 at both units), against 22-52 on the node strips (y 5042, y 3220) and on the selector's diffusion
  in the same gap (y 3308-3340).
- So each channel is x 2604-2648, 44 wide, like units A and C of the middle cluster (run 2). The node above each
  gate is drawn across the rail as before (it joins the part west of the rail to the strip east of it).

### The pull-down of `clk_tl`'s driver (traced; 66 wide): a second part west of its rail

In this file since 2026-11-16 ("a rail gate like `rcs_w2`'s"), at (2626,7908), outside the package's region.
`rg_s5.png` (4x, four shots); `px.py row 7908 2562 2612 2 metal,metal1`; `px.py col 2590 7890 7952 2 all`.

- **West**: the same figure as gate `in3`'s east part. One heavy line comes down x 2576-2580 from the node's
  buried-contact box, crosses the gate row (60-66 in chip 2, 42-60 in chip 1, on a poly reading 155-173 either
  side), goes on to y 7940 and east along y 7940-7944 to the rail. Inside it below the gate a plain patch
  x 2584-2599, y 7926-7938 (chip-2 metal 136-178/112-144/62-96; chip-2 stripped red minus green -9 on its north
  flank and +35 on its south, against -34 to -11 on the field below the line). The rail's edge line (x 2604-2606)
  lies between the patch and the box under the rail.
- **East**: as `rcs_w2`'s: dark x 2650 in the clean shot at the gate rows and the VSS rows, pink field at x 2656
  below the gate, tan through at the node rows (y 7880-7884).
- So the channel is x 2582-2648, 66 wide (was 52).

### Ambiguities of run 4

1. **The second parts join the boxes under their rails across the rail's own edge line** (gate `in3` at x 3006,
   `clk_tl`'s driver at x 2604-2606), and the step gate's box crosses R3's west edge line (x 2950-2954) into the
   gap. Each is read from diffusion on both sides of one line, as every arm of the columns is (run 3, Ambiguity 1).
   If `in3`'s or the driver's were cut, the patch below the gate would be a diffusion on nothing and the device
   would be the width it was drawn before; the gate, the node and the supply are the same either way.
2. **Where the step gate's two gate rows end in the west**: settled by review round 6. They end under thin metal
   E, at x ~2913 (`rcs_in1`) and x ~2919 (`rcs_in2`), 8-14 px past the box's edge (chip-2 stripped shot: red over
   green on the rows, green between them). Drawn so.
3. **The patches below the gates are 12 px bands between two edge lines**, classed by the heavy line that bounds
   them and crosses the gate row in three shots, by the chip-2 metal shot's blue (not poly) and by the chip-2
   stripped shot against the field beyond the line; the two flanks of such a band read differently there (trap 38).

### Not done after run 4

- R23 and R42 are done for the rail gates named above. **Left of R23 / R42 / R32(b) in this file**: the
  AND-OR-INVERT's gates under R3 (g1, g2 at y 4116, 4162, with the metal of `rcs_cond_inv` beside the rail) and
  `rcs_b1`'s transistor under R3's west edge (y 3462-3500).
- Next, in the order of the re-read list: **the loads west of R3 and east of R1 of the first cluster's units**
  (R30; R32(c)-(e): the ties at y 3134, 3307, 4615, 4790, 5216 drawn by analogy, each load's gate poly beyond its
  tie box; R41: thin metal E over the tie boxes), the step gate's load and its uncertain tie at (2885-2908,
  4958-4996), R32(a) (the gate rows' ends on the bus pads), R29, R38's other ends, R39.
- From review round 6, not looked at further: the 6-9 px between the node's buried-contact box (3042-3071,
  5012-5049) and `rcs_in3`'s row (y 5055) are dark throughout in both metal shots, so their separation is not
  resolved there (the box is the step request's exit to `bw`'s poly; a join would tie `rcs_in3` to the node). Read
  it in the stripped shots with the step gate's load.
- Seen in passing, not drawn: gate `in2`'s poly east of the rail is a curved band from the row y 4970-4992 down to
  the gate band (x ~3005-3035 on `rg_o1.png`), drawn as a straight stub x 3000-3012; same ends.
- The rest of this file's Not done list is unchanged (`rcs_b1`; the west column y 3590-4940; thin metal W;
  the boxes without a poly; bus pieces; `ports.d/tla.txt` for the file's older wires).

## Run 5 (2026-11-28): the AND-OR-INVERT's gates under R3, and the gate called `rcs_b1`

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 15:54 +0000. Two pieces, what run 4 left of R23 / R42 /
R32(b): piece `aoi`, gates g1 and g2 of `rcs_n4200`'s unit and the stack under them (x 2930-3140, y 4080-4190),
and piece `iso`, the second transistor on `rcs_u3425` (x 2890-3010, y 3440-3560), which also falls under R32(d)
(a load's gate poly beyond its tie box). Scratch: `cache/scratch/tla/survey.md` ("run 5"), `draft-aoi.txt`,
`draft-iso.txt`, images `aoi_s1.png` (3x, four shots), `iso_s1.png` (5x), `iso_s2.png` (7x), overlays `aoi_o1.png`,
`iso_o1.png`; `tools/tla_mat.py` prints the matrices cited as "mat.py" (the same numbers as
`tools/px.py`).

**Result.** One connection changed, through an uncertain piece: the gate of the second transistor on `rcs_u3425`
is drawn onto `rcs_b1`'s load plate. One `?D` became firm. Two pull-downs changed width. Full extraction 2,546
nets (one fewer: the gate's net is `rcs_b1`'s), 4,931 transistors, 0 errors, 0 warnings; `tools/unsure.py
--equations`: 1,002 of 1,464 firm (was 1,002: `rcs_u3425`'s equation DEPENDS before and after, on a different
item), 1,235 uncertain items (one `?D` fewer, one `?P` more).
Review round 7 (full): no finding that changes a connection; one geometry-only fix (the VSS box's outline beside
the channel; `tools/sameconn.py 26f28ec5`: connections identical, package alone and every trace file).

```
rcs_u3425 = NOR(rcs_bc3460, rcs_b1)                  marked: the ?P through the tie box's east outline (was NOR(rcs_bc3460, iso2958), iso2958 being a gate with no feed)
rcs_b1    = NOR(rcs_x1, rcs_a2, rcs_u3425)           firm, as before
rcs_n4200 = NOT((clk_tl AND rcs_cond) OR rcs_bd3330 OR rcs_x1)   as before (marked through tl2's item); g1, g2 80/20 along the bent bands (69 across; were 60/23, 56/25)
```

### Piece `iso`: the gate has a feed (believed), and the pair is a latch

What was drawn: a vertical poly x 2950-2968, y 3449-3547 under R3's west edge, "rounded cap at the top, a 45 px
stub over field at the bottom, no connection found" (AMB-022), over a diffusion link drawn `?D`.

- **The poly, end to end** (`tools/px.py col 2958 3436 3680 4 all`, clean shot): cap y 3448-3458 (poly over
  field, 198-223/112-174/90-120), edge line y 3460-3464, channel y 3468-3496 (245-253/164-184/125-130), edge
  line y 3500-3504, poly over field y 3508-3544 (210-228/124-174/108-124), end at y ~3547, pink field
  y 3552-3576 (195-201/110-128/120-132), `rcs_b1`'s strip from y 3588. The cap ends 15 px above the channel
  and 2-4 px below the lower edge line of `rcs_u3425`'s strip: an ordinary overhang.
- **The bottom end turns west as a foot** (`iso_s2.png`, 7x, four shots; `px.py row 3518 / 3534 / 3540 / 3546 /
  3552 2900 2982 3 all`; `col 2940 / 2945 3504 3562 3 all`). At y 3531-3546, x 2942-2950, in the gap just west
  of R3's edge line, **both metal shots show open poly**: chip 2 128-146/98-116/44-63, chip 1 145-178/75-95/43-56
  (control, the row of `rcs_cond_inv` crossing the same gap over field at y 4020, `px.py row 4020 2915 2960 3
  all`: chip 2 163-170/125-132/60-65, chip 1 134-149/67-82/34-48). Above the foot, y 3507-3528, the same x is a
  dark line (59-67/50-68/25-36), the stub's west edge; below it, y 3549-3552, the gap is green in the clean shot
  (113/112/55, 111/124/67).
- **Foot and stub are one poly**: in the clean shot row 3540 is salmon without a line from x 2948 to x 2963
  (194-228/126-183); the dip at x 2951-2954 in the metal shots (85-93) is R3's own edge line, the same as at
  y 4020 (91-97), where a poly certainly runs on under the rail.
- **West of the foot lies one dark band, then the tie box of `rcs_b1`'s load** (`px.py row 3540 2876 2932 3 all`
  with the row above; `col 2925 3512 3572 3 all`). From the plate eastwards along y 3540, clean shot: the arm
  (salmon to x 2903, dark red in the open sliver between the strap and thin metal E, x 2891-2897), the box's
  west outline x 2906-2917, its interior x 2919-2929 (tan 192-205/162-172/115-141; y 3533-3546), **its east
  outline x 2931-2938 (62-65/63-91/45-69)**, the foot (dark red x 2939-2946 in the open sliver, salmon from
  x 2948). The east side reads as the west side does: outline band, then poly. The foot's height (y 3530-3547)
  is the height of the arm inside the box (y 3533-3546).
- **No field between the foot and the box**: in the gap at y 3534-3546, x 2930-2939 is dark in both metal shots
  (35-88) where the field of the same gap, 20 px north (`col 2940`, y 3510-3519), is plain and bright
  (133-138/127-134/72-78).
- **What is not seen**: poly through the 7-10 px of the box's east outline, as at every buried contact (run 2,
  Ambiguity 1). So the arm is drawn firm into the box (`P 2888,3531:2930,3553`), the foot firm from x 2942
  (`P 2942,3531:2968,3547`), and the stretch through the outline uncertain (`?P 2928,3531:2944,3547`). The tie
  box was drawn to x 2946, over the foot; it is drawn to its outline (x 2938) with its diffusion (x 2936), so
  that without the `?P` the stub is an unnamed gate again and `tools/unsure.py --equations rcs_u3425` says
  DEPENDS (`without ?: NOR(n…, rcs_bc3460)`). The poly's old name `rcs_iso2958` is kept as an alias of
  `rcs_b1`, with its label on the uncertain piece.
- **For the join**, beside the photos: the stub runs 45 px past its channel to exactly the arm's height and
  ends there; the same unit mirrored in the middle cluster has the same vertical poly ending at its lower
  unit's plate arm (`tl3`, AMB-030: drawn joined, `?`); and the unit below this one in the same column has the
  build once more, a load plate's poly that runs on past its tie box to a gate under R3 (`rcs_bd3330`, the west
  gate of `rcs_n4200`'s third pull-down: firm poly, uncertain tie). **Against**: nothing but the unseen 7-10 px.
  Without the join the gate has no feed at all, in a unit with no other spare device.
- **The diffusion link is firm** (was `?D 2936,3462:2972,3500`; `px.py row 3470 / 3488 / 3516 2924 2974 2 all`;
  mat.py over x 2898-3010, y 3436-3536). In the 24 px gap between thin metal E and R3, x 2934-2940: the chip-2
  stripped shot reads red over green by 34-45 at y 3470 and y 3488 against 8-10 on the field of the same gap at
  y 3516; the clean shot a dark bar (54-61) against an olive strip (91-110/103-118/52-67) (trap 2's pair); the
  metal shots are plain in both places and decide nothing. The diffusion's top edge is one line y 3460-3464
  from x 2938 across the poly to x ~2994, its bottom edge one line y 3500-3504 from under thin E to x 2974, and
  no line lies between the column under thin E and the gap at y 3464-3472. East of the poly the VSS box has a
  part x 2972-2994 that reaches up to the top line (under the rail's middle the box's top is y 3482; tan from
  y ~3476, the clean shot's green minus blue 33-61 against -9 to +14 on the pink field above the line). Channel
  y 3464-3500: 36-38 wide, as drawn (39/18). The box itself is drawn to its outline since review round 7: west edge
  x ~2979 below the channel, top y 3482.

**What the pair does (traced equations; the reading is a consequence, marked like them).** With S = `rcs_bc3460`
= NOR(`rcs_e3`, `rcs_e4`, `tl5_w4937`, `clk_tl`) and R = `rcs_x1` OR `rcs_a2`:

```
rcs_u3425 = NOT S AND NOT rcs_b1
rcs_b1    = NOT R AND NOT rcs_u3425 = NOT R AND (S OR rcs_b1)
```

`rcs_b1` is a latch: cleared while `rcs_x1` or `rcs_a2` is high, set while `rcs_bc3460` is high with both low
(that needs `clk_tl` low: CLK low), holding otherwise. The step request, with `rcs_c1` = NOT `rcs_a2` AND NOT
`rcs_b1` (unchanged):

**step = in1 OR ( NOT e4 AND ( NOT e3 OR ( NOT a2 AND NOT rcs_b1 ) ) )**

Without the join (the gate taken as low, as "Status" did) `rcs_b1` is combinational, NOT `rcs_x1` AND NOT
`rcs_a2` AND `rcs_bc3460`, and the bracket reduces to NOT (e3 AND a2): the old formula. The two differ while
`e3` is high, `e4` and `a2` low: the old formula steps; the new one steps only if the latch has been cleared
(by `rcs_x1` or `rcs_a2`) since it was last set. `rcs_cond_n` = NOR(in2, in3) follows the same bracket.

### Piece `aoi`: the stack under g1 and g2 (traced; one diffusion 69 wide, bands bent)

`aoi_s1.png` (3x, four shots). The metals here: R3 with edge lines at x 2950-2954 and x 3006; the thin metal of
`rcs_cond_inv` with edge lines at x 3026 and x 3062; the gap between them x 3008-3024.

- **West edge x 2968-2972**: one dark line in the clean shot and both metal shots at y 4122, 4144 and 4167
  (`px.py row 4122 / 4144 / 4167 2946 2980 2 acid1b,metal,metal1`), from the VSS box down to y 4194 (mat.py
  `acid1b r 2942 3078 4 4086 4194 6`). West of it the rail lies on field (pink, 195-203/117-134/122-129 at
  y 4144), except `tl2`'s poly (g1's west end) and g2's own end: salmon x 2960-2966 at y 4167, pink west of
  x 2958. The stack was drawn from x 2990 ("the bands' west ends bend"); `tl2` run 4 had the edge at
  x 2968-2971.
- **East edge x 3038-3044**: one dark line in all three shots at the same rows (`px.py row … 3030 3050 2`),
  under the middle of the thin metal, from y 4086 to y 4182; east of it the gate rows are poly over field
  (217-234 against 240-254 over the channel) and pink between and above. Drawn to x 3046 before.
- **The gap is diffusion from above g1 to node N** (R32(b); `px.py col 3012 / 3016 / 3020 4080 4272 4 all`).
  Both gate rows cross it as poly (chip-2 metal blue 46-72 between edge lines at y 4100 and y 4126-4128, y 4146-
  4148 and y 4180-4182). Between the rows (y 4132-4140): chip-2 metal 163-173/129-153/75-91, the chip-2 stripped
  shot bright (105-141) with red over green by 9-46, the clean shot a dark bar without green: **like node N in
  the same gap** (y 4188-4212: 175-182/138-144/85-91; stripped 140-154/107-114; clean 49-59) **and unlike the
  field island under g3** (y 4232-4252: metal dim 75-100/68-89/31-38, stripped green over red, clean green
  100-131/153-166/85-96). No vertical line between the two metals' edge lines at y 4092, 4134 or 4194.
- **The bands are bent** (edge line to edge line, `px.py col 2982 / 3000 / 3030 / 3054 4096 4184 2 acid1b`):
  g1 lies at y 4113-4135 under R3 west of x ~2995 and at y 4101-4123 from there east; g2 at y 4157-4178 under R3
  and at y 4145-4167 from the gap east (in the gap the chip-2 metal shot shows poly y 4147-4181). Both were
  drawn straight (y 4103-4128, y 4150-4175). g2's west end is at x ~2960; it was drawn from x 2985, which only
  worked because the stack was drawn from x 2990.
- **R23**: nothing of the stack beyond the two edges (field west of x 2968 and east of x 3044 at every row).
- Node N's rectangle now starts at y 4182 (was 4176: g2's west part reaches y 4178). Its own outline was not
  re-read (Not done).

### Ambiguities of run 5

1. **The join of the gate `tla` called iso2958's poly to `rcs_b1`'s plate arm** (`?P 2928,3531:2944,3547`): believed, not seen;
   the evidence is above. This is AMB-022, with a reading adopted. What would settle it: nothing more in these
   photos that the tracer can think of (the stretch is a buried-contact box's outline in a 24 px gap between
   two metals); a delayered or sharper shot of (2935,3540), or the behaviour of the row counter's step.
2. **The stack's part east of R3 reaches VSS only through the gap stretch above g1** (x 3008-3024, y 4088-4098,
   10-12 px between the east column's top edge line at y ~4086 and g1's top edge): read as diffusion (both metal
   shots plain and bright, 162-178/142-144/84-92, with no vertical line; the clean shot red-brown at x 3020, not
   olive). If it were field, g1 would be 37 wide and not 69, g2 unchanged; same nets, same equation.
3. In the full extraction g1's channel is 84/20 and not 80/20, because `tl2`'s piece of the same band (`P
   2938,4107:2990,4130` in `trace/tl2.txt`) is drawn 5 px north of where the band lies west of x 2990. Not
   edited (another package's file); geometry only.

### Not done after run 5

- **R23, R42 and R32(b) are done for this file** (runs 3-5). R32(d) is done for `rcs_b1`'s load (this run) and
  open for the other loads.
- Next, in the order of the re-read list: **the loads west of R3 and east of R1 of the first cluster's units**
  (R30; R32(c)-(e): the ties at y 3134, 3307, 4615, 4790, 5216 drawn by analogy, each load's gate poly beyond
  its tie box; R41: thin metal E over the tie boxes), the step gate's load and its uncertain tie at (2885-2908,
  4958-4996) with the 6-9 px between the step request's buried-contact box and `rcs_in3`'s row (run 4), R32(a),
  R29, R38's other ends, R39.
- Seen in passing, not drawn: the arm of `rcs_b1`'s plate is drawn y 3531-3553 and lies at y ~3531-3547; node
  N's outline (its east part's top edge is a line at y ~4186, drawn 4182; whether it reaches x 2950 in the west
  above y 4226 was not read: the clean shot is pink at x 2954-2958, y 4176-4194).
- The rest of this file's Not done list is unchanged (the west column y 3590-4940; thin metal W; the boxes
  without a poly; bus pieces; `ports.d/tla.txt` for the file's older wires). **`rcs_b1`'s two entries in
  the old "Not done" list above are answered by this run** (the cap is an overhang; the feed is the foot).

## Run 6 (2026-11-28): the "standard" loads between R2 and R3, and thin metal E over their boxes

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 16:46 +0000. Two pieces, the next of the re-read list
after run 5: piece `lt`, the six loads west of R3 that this file drew as "the standard one" (R32(c): four of their
ties were drawn by analogy with `rcs_c1`'s; R32(d): each load's gate poly beyond its tie box; R30: each load's far
side), and piece `te`, thin metal E where it passes over the boxes (R41). Scratch: `cache/scratch/tla/survey.md`
("run 6"), `draft-lt.txt`, `draft-te.txt`; `tools/tla_ld.py YT` prints the profiles of one tie (YT = the
tab's top as drawn: 3158, 3331, 4631, 4806, 5240) and `mat.py` the matrices, both the same numbers as
`tools/px.py`. Images `ld_s1_c1.png` (5x, four shots), `ld_s2_bc.png`, `ld_s3_bc_n.png` (4x), `ld_s4_bc_tie.png`
(8x), `ld_s5_bc_tie3.png` (5.9x), `ld_m1_metal.png`, `ld_m2_acid.png` (the four other standard loads side by side,
2.6x), overlay `ld_o1_bc.png` (5x).

**Result.** No connection changed (`tools/sameconn.py b2b4a85b`: connections identical, package alone and every
trace file). One load redrawn: `rcs_bc3460`'s (27/50, was 27/55). Ten stretches of thin metal E are `?M`. Full
extraction 2,546 nets, 4,931 transistors, 0 errors, 0 warnings; `tools/unsure.py --equations`: 1,002 of 1,464 firm,
as before; 1,245 uncertain items (ten more, the `?M`); `tools/unsure.py` lists `r3_hi_zero` as joined only
through uncertain items (Ambiguity 2).
Review round 8 (full): no finding that changes a connection; one `?M` lengthened and a port line added
(`tools/sameconn.py e405a349`: connections identical, package alone and every trace file).

### Piece `lt`: five standard ties, read at their own place (as drawn)

The loads of `rcs_c1` (tab top y 3158), `rcs_u3288` (3331), `rcs_cond` (4631), `rcs_cond_n` (4806) and `rcs_in3`
(5240) are one build, and each reads the same way (`ld.py YT`; `mat.py LAYER CH 2884 2950 3 YT-22 YT+38 3`; the
two mosaics):

- **The tail** under thin metal E, x 2913-2927 between edge lines at x 2910 and x 2931-2937: in the clean shot tan
  (190-205/156-175) from the node box down with no dark line across (`col x 2918`: only dips to 135-160 where the
  tab's top edge crosses, at YT-6 and YT+3; an edge there reads 40-90), a bright centre at YT+8 to YT+18
  (199-213/150-179), a heavy line at YT+20 to YT+26 (43-86), and below it pink field (188-195/125-128/126), green
  in the chip-2 stripped shot (red minus green -20 to -50).
- **The tab** runs east from the plate's lower corner at about YT+5 to YT+20. Both metal shots show poly colour to
  x ~2899 (chip-2 blue 48-58, like the plate's 43-66); then come E's own edge line and the box's west outline
  (dark x 2901-2913). The chip-2 stripped shot stays red over green from the plate into the box (`rcs_c1`: 29, 17,
  12, 8, 18, 22 at x 2895-2910; `rcs_u3288` 15-20; `rcs_cond` 3-10; `rcs_cond_n` 8-26; `rcs_in3` 15-25) where 12 px
  above the tab the same stretch is green field (-6 to -30, -8 to -30, -5 to -19, -1 to -17; not at `rcs_cond_n`'s,
  where it reads 0-11 there too: Ambiguity 3). In the clean shot the stretch x 2898-2907 at the tab is salmon or
  tan (162-193/106-147/69-110), not pink.
- **East of the box** (R32(d)): its outline x 2931-2937, then the open gap to R3, x 2940-2948, is field at every
  one of the five (clean shot olive 82-101/67-103, chip-2 stripped red minus green -3 to +10, both metal shots
  plain with blue 72-84). No foot like `rcs_b1`'s: the plate's poly ends in the box. Below the box: the heavy
  line, then field.
- **The far side** (R30; `ld.py YT d`, the gap's column x 2941): only the node strip crosses the gap (y 3108-3124,
  3281-3297, 4585-4597, 4760-4772, 5190-5206: red minus green 20-52 between two lines), field above and below it.
  No load of the five reaches a VSS box.
- **The plates** are closed on the west, north and south (mosaics; `rcs_c1`'s down x 2870: edge lines at y 3086-3089,
  3107-3110, 3134-3137, 3179-3185, so plate y 3088-3182 and a channel 28 wide, as drawn).

What is not seen, at any of the five: poly through the 6 px of the box's west outline, which lies under E's edge
line. That is the standing of every buried contact (run 2, Ambiguity 1); the ties stay drawn firm.

### Piece `lt`: `rcs_bc3460`'s load is not the standard one (traced; same nets)

This file drew it as the others, "the standard one": plate y 3867-3960, a tail down from the node box, a tab at
the plate's lower corner and a tie box at (2908-2932, 3932-3959). `tl2` (run 3) had met "an oval at (2909,3868)
that this run read as the load's tie box and the reviewer as an island of field" and left it `?D`.

- **Nothing is below the node box** (`tools/px.py col 2918 3896 3976 4 all`): the box's bottom line at y 3908-3912,
  then from y 3916 to y 3976 the clean shot is pink (181-200/108-129/112-131: field under metal), the chip-2
  stripped shot green from y 3932 (red minus green down to -53), and E is bright throughout in both metal shots.
  No tail, no box, no tab.
- **The plate ends at y 3928** (`px.py col 2870 3826 3990 4 all`): top bar y 3866-3876, the strip's edge lines at
  y 3878-3882 and y 3906-3910 (channel 28 wide, as drawn), bottom bar y 3914-3922, the plate's edge y 3926-3930,
  then open field to y 3990 (chip-2 metal 160/137/87, chip-2 stripped 151/148/96, clean shot khaki 155/140/100).
  North of the unit, x 2840-2895, y 3700-3830: field, no poly (`ld_s3_bc_n.png`).
- **The tie is a box on the plate's top edge**: a heavy rounded outline x 2868-2900, y 3835-3860 over the east part
  of the plate, with one dark band of 10-12 px (y 3855-3866) between its centre and the plate's top bar. Its
  centre (x 2878-2892, y 3845-3852) reads as the centres of the middle cluster's tie boxes do, in all four shots,
  and not as poly (`px.py pt 2884,3848 3927,3360 3926,4133 2870,3871 2880,3872 2868,3166 all --r 2`):

  | | chip-2 metal | chip-1 metal | chip-2 stripped | clean |
  |---|---|---|---|---|
  | this box's centre (2884,3848) | 153/118/78 | 120/110/56 | 163/139/91 | 89/71/59 |
  | run 2's tie boxes (3927,3360), (3926,4133) | 155/134/71, 169/134/83 | 130/130/73, 135/122/58 | 159/144/83, 166/148/102 | 100/79/61, 89/79/59 |
  | plate poly (2870,3871), (2880,3872), (2868,3166) | 156/115/58, 141/97/44, 158/107/60 | 145/81/42, 139/76/39, 138/77/45 | 137/114/58, 146/100/47, 169/126/72 | 114/73/49, 139/95/48, 187/96/63 |

- **The box is open to the east: a tongue of the node strip.** Along y 3845-3848 the clean shot has no dark line
  from the centre to the node strip under E's east half (`mat.py acid1b r 2869 2938 3 3827 3893 3`: 74-105 on the
  centre, 135-142 at x 2890-2896, 182-187 at x 2899, a dip to 145-163 at x 2902-2905, 188-208 from x 2908 to
  x 2926). The tongue is y 3841-3855 (its edges at x 2899-2914: dark at y 3836-3839 and y 3857-3860); the chip-2
  stripped shot is red over green along it (12-42). The strip it leaves is the one `tl2` draws down from the unit
  above (`D 2915,3757:2935,3890` there). In the metal shots only E's own edge line (x 2896-2905) lies between
  box and strip.
- **Thin E passes over the tongue**: bright in both metal shots at y 3842-3854, x 2908-2920, the width it has
  everywhere (`tools/textmap.py 2884 3824 2938 3892 3 --acid`), tan under it in the clean shot, no hole.
- **The oval is an island of field**, as `tl2`'s reviewer read it: x 2899-2916, y 3858-3878, between the tongue
  (north), the strip (east), the node box (south) and the plate's top bar (west), with a line on each side. Its
  interior (x 2905-2911, y 3863-3873) is green in the chip-2 stripped shot (98-147/106-162), like the field under
  E below the node box, and bright under E in both metal shots. Not a tie, not a contact.

Drawn: the plate to y 3928, the plate's poly up into the box, the box, the tongue and, so that the file extracts
by itself, the strip from the tongue down to the node box (the same strip as `tl2`'s). Removed: the tail, the tab
and the box below. `rcs_bc3460` = NOR(`rcs_e3`, `rcs_e4`, `tl5_w4937`, `clk_tl`) as before (firm), load 27/50.

"Reading aids" above says every load plate of a column has its tab at the lower corner: five of the six between
R2 and R3 do.

### Piece `te`: thin metal E over the boxes (R41)

`tools/tl3_thin.py 2903 2925 2996 5400 --thr 176 --min 8` lists 43 stretches where neither metal shot shows
metal anywhere across E's width. Bars of 8-10 px lie over single edges. Stretches of 14 px or more, or pairs of
bars round a half-bright centre, lie at ten places, now drawn `?M` (the metal between them is firm):

| `?M` | dark in both metal shots | what lies under E |
|---|---|---|
| y 3146-3193 | y 3148-3191 (44 px; half-bright centre y 3163-3178) | `rcs_c1`'s tie box |
| y 3321-3366 | y 3323-3338, y 3349-3364 | `rcs_u3288`'s tie box |
| y 3473-3565 | y 3475-3483, y 3499-3512, y 3522-3563 (42 px) | `rcs_u3425`'s pad tie and `rcs_b1`'s tie box |
| y 4165-4208 | y 4167-4178, y 4189-4206 | `rcs_n4200`'s tie box |
| y 4291-4337 | y 4293-4311 at the tool's threshold; on E's centre line to y 4334 (review round 8) | the tie box of `rcs_bd3330`'s load (`tl2`) |
| y 4623-4669 | y 4625-4640, y 4653-4667 | `rcs_cond`'s tie box |
| y 4797-4842 | y 4799-4811, y 4827-4840 (full-bright between) | `rcs_cond_n`'s tie box |
| y 4914-4956 | y 4916-4931, y 4935-4954 | the step gate's top band and the west end of gate `in1`'s row |
| y 4989-5035 | y 4991-5004, y 5016-5033 | the west end of gate `in2`'s row and the bottom band |
| y 5231-5275 | y 5233-5245, y 5259-5273 (chip 1: y 5233-5273) | `rcs_in3`'s tie box |

At none of them is there a pad, a widening of the metal or a green hole in the clean shot (the box centres are
tan: 199-213/150-179), and a contact on any tie box would short that gate's output to the select line. The reading
stays "one metal that passes over"; the photos do not show it there. Over `rcs_bc3460`'s tongue and island E is
not dark (8 px at y 3835-3842 only). The label `r3_hi_zero` moved from y 5000 (now inside a `?M`) to y 5100, and
the north piece carries the name too (`N M 2800,2986`), so that `tools/unsure.py` lists the join and the
selector's equation keeps its form without the uncertain items.

### Ports of run 6

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `r3_hi_zero` | M | (2914,5400) | ? | thin metal E, the south end of this file's drawn length; `tl2` draws it on (`M 2913,5395 y6334`) to the pad (2913,6327). Every end in this file is a gate |

### Ambiguities of run 6

1. **`rcs_bc3460`'s tie**: the plate's poly through the 10-12 px band between the plate's top bar and the box's
   centre is not seen (as at every tie box: run 2, Ambiguity 1), nor is the tongue under E's own edge line
   (x 2896-2905) in the metal shots; the clean shot shows the tongue there. Drawn firm. If the box were not the
   plate's, the load would have no tie at all (the plate has no other exit: field north, west and south, the
   strip's VCC box and node box at its ends).
2. **Thin metal E at ten places** (`?M`; AMB-032 and AMB-033 are the same question on `tl3`'s two thin metals):
   that it is one metal without a contact from its north end (the selector's gates, by the metal x 2696, the poly
   y 2768 and the metal x 2326) to `tl2`'s piece south of y 5400 is believed, not seen. `tools/unsure.py` lists
   `r3_hi_zero` as three pieces joined only through uncertain items (the north piece; the piece y 5033-5231; and the
   south end with `tl2`'s, `tl3`'s and `busl`'s stretches of the wire). What rests on it: that the selector
   `tla_w3417`'s select and the gate of `tla_w3505` are the wire `busl` followed to the far side of the die
   (`notes/operation.md`). What would settle it: nothing more in these photos; a contact would show a pad.
3. At `rcs_cond_n`'s tie the stretch between plate and tail 12 px above the tab is not green in the chip-2
   stripped shot (red minus green 0-11 at x 2899-2911, y 4794) as it is at the four others: the tab may be taller
   there (its top nearer y 4795 than y 4806). Geometry only; not redrawn. **Answered by review round 8: it is not
   taller** (chip 1's metal shot at x 2904: the poly band at y 4812-4824, red equal to green above it).
4. `tl2`'s `?D 2903,3845:2917,3890` (in `trace/tl2.txt`) covers the island of field and the tongue's east end. It
   joins nothing that is not joined anyway. Not edited (another package's file); in the handoff.

### Not done after run 6

- **R32(c) is done for this file** (the five ties drawn by analogy, and `rcs_bc3460`'s), **R41 for thin metal E**,
  and R30 and R32(d) for these six loads.
- Next, in the order of the re-read list: the loads that are not of the standard build, each with its tie:
  the step gate's load and its uncertain tie at (2885-2908, 4958-4996), with the 6-9 px between the step request's
  buried-contact box and `rcs_in3`'s row (run 4); `rcs_n4200`'s load and its pad's arm (B 2896,4158:2940,4200);
  `rcs_u3425`'s pad tie (B 2893,3474:2928,3501); then the loads east of R1 (R30, R32(c)-(e) for the west column:
  `rcs_in2`'s, `rcs_w2`'s, the selector's, `tla_w3505`'s uncertain tie, the top unit's) with thin metal W over
  them (R41: W is drawn in two pieces, y 3027-4002? and y 4940-5330, not shown to be one metal); R32(a), R29,
  R38's other ends, R39.
- Seen in passing, not drawn: thin metal E is drawn 20 wide and is about 14 (bright x 2908-2920 in both metal
  shots; `tl2` draws its south part 14 wide); the standard tabs are drawn y YT to YT+22 and lie at about YT+5 to
  YT+20.
- The rest of this file's Not done list is unchanged.

## Run 7 (2026-11-28): the loads that are not of the standard build (the step gate's, `rcs_n4200`'s, `rcs_u3425`'s)

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 17:32 +0000. Three pieces, the next of the re-read list
after run 6 (R32(c): ties drawn by analogy or uncertain; R32(d): each load's gate poly beyond its tie box; R32(e)
and R30: the box's edges and the load's far side): piece `sg`, the step gate's load with its uncertain tie and the
gap between the step request's exit box and gate `in3`'s row (left open by run 4); piece `n4`, `rcs_n4200`'s load
and its pad's arm; piece `u34`, `rcs_u3425`'s pad tie. Scratch: `cache/scratch/tla/survey.md` ("RUN 7"),
`draft-sg.txt`, `draft-n4.txt`, `draft-u34.txt`; `tools/tla_mat.py LAYER CH X0 X1 XS Y0 Y1 YS` prints one
channel of a rectangle as a matrix (the same numbers as `tools/px.py`). Images `sg_s1.png` (5x, four shots),
`sg_s2.png` (10x), `sg_s3.png` (8x, the exit box), `n4_s1.png` (5x), `n4_s2.png` (10x), `u34_s1.png` (5x), overlays
`sg_o1.png`, `n4_o1.png`, `u34_o1.png` (5x on the two stripped shots).

**Result.** No connection changed (`tools/sameconn.py 09bab7d1`: connections identical, package alone and every
trace file). The step gate's tie is redrawn where it is and without `?` (two uncertain items fewer: 1,243), and its
load is 36/36 (was 29/30). Review round 9 (full): no finding that changes a connection; two outlines corrected
(`rcs_u3425`'s load strip, 13 px south of where it was drawn: the load is 28/50, was 24/50; `rcs_n4200`'s neck and
its strip east of the plate), `tools/sameconn.py b85afde5`: connections identical, package alone and every trace
file. Full extraction 2,546 nets, 4,931 transistors, 0 errors, 0 warnings;
`tools/unsure.py --equations`: 1,003 of 1,464 firm (was 1,002): **`rc_stepreq_n` = NOR(`rcs_in1`, `rcs_in2`,
`rcs_in3`) is firm**, as `rcs_in1`, `rcs_in2`, `rcs_in3`, `rcs_w2`, `rcs_c1` and `rcs_b1` already were. Of the step
request's cone in this file only `rcs_u3425` = NOR(`rcs_b1`, `rcs_bc3460`) is still marked (the feed of its second
gate, run 5's `?P`, AMB-022).

### Piece `sg`: the step gate's load (traced; the tie is a box on the plate's top edge)

This file drew the plate as x 2845-2875 with a neck up to y 4962, an uncertain poly east from the neck onto the
node strip (the U's west arm, x 2888-2905) and an uncertain buried contact on the strip at (2885-2908, 4958-4996).

- **Nothing is on the strip there.** The arm is a plain strip between its two edge lines (x 2886-2890 and
  x 2900-2906) at every height from y 4950 to y 5010 (`mat.py metal r 2836 2914 3 4950 5010 3`: 119-162 at
  x 2893-2896 throughout, blue 52-85).
- **The plate** is x 2843-2879, y 4995-5064 (`tools/px.py col 2862 4986 5076 3 all`; `row 5032 2826 2912 3 all`;
  `row 5003` and `row 5058 2832 2896 3 all`), and the strip's edge lines cross it at y 5010-5013 and y 5046-5049
  in all four shots: the channel is 36 wide and 36 long.
- **The tie is a box on the plate's top edge**: a heavy outline x 2857-2887, y 4960-4987, with field north of it
  (plain, 160/139/82 in chip 2's metal shot) and west of it. Its centre (x 2862-2876, y 4972-4981) reads as the
  centres of tie boxes do and not as poly (`px.py row 4976 2872 2902 2 all`, against run 6's table):

  | | chip-2 metal | chip-1 metal | chip-2 stripped | clean |
  |---|---|---|---|---|
  | this box's centre (2872,4976) | 159/139/77 | 156/134/57 | 163/154/86 | 84/73/57 |
  | run 6's tie-box centres | 153-169/118-134/71-83 | 120-135/110-130/56-73 | 159-166/139-148/83-102 | 89-100/71-79/59-61 |
  | plate poly here (2862,5001) | 174/114/56 | 162/49/31 | 169/122/64 | 140/73/45 |

- **Between the centre and the plate** lie 12 px of dark in both metal shots (y 4983-4994, a half-bright orange
  row at y 4989 in chip 2), as at `rcs_bc3460`'s box. The chip-2 stripped shot has no heavy line there: 76-128
  from y 4983 to y 4995 with red over green by 8-32 all the way from the centre into the plate, where the box's
  top outline reads 33-55.
- **A tongue of the node strip enters the box from the east.** The strip's west edge line (x 2886-2890) is there
  above and below the box (`px.py row 4952` and `row 4990 2872 2902 2 all`) and absent at the box's height
  (`row 4970`, `4976`, `4980`) in three shots: the chip-2 stripped shot reads 94-109 at x 2886-2890 (47-93 on the
  other rows) and is dark only at x 2880-2884; the clean shot reads 171-190 (tan) at x 2882-2886 and green at
  x 2888 (125/143/113), where the line reads 37-59 at y 4952; chip 1's metal shot reads 86-93 at x 2890 (45-47).
  Chip 2's metal shot has one dark band x 2880-2889 (45-57) between the centre and the strip. The tongue's
  uncovered part is 6-8 px (x 2882-2890, y 4970-4984). (The dark line x 2891-2895 that the clean shot has at
  every height is the open part of the narrow strip itself, trap 4; it is tan from x 2898, under E's margin.)

Drawn: plate, its poly up into the box, the box, the tongue, the strip y 5012-5048. `rc_stepreq_n`'s load is tied
to its node as before, now without an uncertain item.

**The exit box and gate `in3`'s row** (run 4's open point: the 6-9 px between the box (3042-3071, 5012-5049) and
the row y 5055-5075 are dark in both metal shots). They are two lines (`px.py col 3048`, `3056`, `3064 5028 5082 2
all`; the control `col 3085 5036 5082 2 all`, where the row passes over field east of the box; `mat.py LAYER CH
3030 3090 3 5034 5064 2`):

- In both metal shots the box's bottom outline is a deep minimum at y 5044-5048 (chip 2: 19-35 over x 3045-3063),
  which the control does not have (146-170, plain field). The stretch y 5050-5056 after it is a plateau (47-70) at
  the level and height of the row's north edge line at the control (56-70 at y 5054-5056).
- In the clean shot the box's interior is tan down to y 5042, its bottom line is y 5046-5052 (41-77), and between
  that line and the row, at y 5054-5056 over x 3051-3066, lies a greenish band (red 68-90, green over red by
  2-16): the green rim of open poly, as at the control (92-105, by 3-11). The row's poly begins at y ~5060.
- At the box's west end (x 3042-3048) the band is red and not green: the corner where the heavy edge line of gate
  `in3`'s pull-down comes down from the box and crosses the row (run 4). Not a poly joined to the row.

No change to the drawing.

### Piece `n4`: `rcs_n4200`'s load and its pad's arm (as drawn; outlines corrected)

Read at its own place (`mat.py LAYER CH 2878 2950 3 4148 4236 3` for `acid1b r`, `acid1b rg`, `acid r`, `acid rg`,
`metal r`, `metal b`, `metal1 r`, `metal1 rg`).

- **The pad and its contact**: salmon under the strap in the clean shot, x 2843-2893, y 4157-4197, with a green
  hole at (2866,4177); a ring with a bright centre in both metal shots. The strap's contact is real.
- **The arm** leaves the pad's east edge at y 4172-4192: in the clean shot salmon from the pad to x 2908 with no
  line across (183-236; the pad's own edge line at x 2896-2899 is there above the arm, 90-139 at y 4157-4169);
  orange in chip 2's metal shot at x 2896, y 4175-4190 (125-164, blue 53-60).
- **The box** is x 2900-2940, y 4168-4197. In the open gap east of thin metal E (x 2929-2935) both metal shots show
  its top line (y 4170-4178, 25-63), a plain interior (y 4181-4190: 83-143, blue 43-76) and its bottom line
  (y 4193-4196); its east outline is x 2938-2944. Under E the clean shot has a line at x 2911, a dark stretch
  x 2917-2920 and a cream patch x 2923-2929, y 4175-4187 (190-204).
- **The diffusion comes up into the box from the strip** at x ~2918-2932: in the clean shot the columns x 2923 and
  x 2926 run from the cream patch down to the strip (y 4208) with two mild dips (103-134 at y 4190, 151-154 at
  y 4202) where a line reads 35-100, tan throughout. The chip-2 stripped shot has two weak lines there (44-77 at
  y 4190-4193, 65-100 at y 4205) with a red-over-green patch between (109-148, by 20-47). The metal shots do not
  show it (it lies under E's east edge).
- **Nothing leaves the box** (R32(d)): pink field under E north of it, the gap east of it plain in both metal
  shots (x 2944-2947: the same 111-146 with blue 55-72 from y 4148 to y 4199), and run 5 read pink field at
  x 2954-2958, y 4176-4194 and gate g2's west end at x ~2960.
- **The far side** (R30) is node N under R3 (the strip is plain and unbroken to x 2947 at y 4208-4214), not a VSS
  box.

Redrawn, same nets: the arm y 4172-4192 to x 2924 (was y 4162-4196 to x 2936), the box (2900-2940, 4168-4197) (was
(2896-2940, 4158-4200)), the diffusion in the box and its neck x 2914-2936 (was x 2898-2938). After review round 9:
the neck is x 2921-2936 below the box, and the strip east of the plate is y 4204-4220 (y 4203-4228 under the plate).

### Piece `u34`: `rcs_u3425`'s pad tie (as drawn; outlines corrected)

`mat.py acid1b r` / `rg`, `acid r` / `rg 2881 2947 3 3452 3512 3`; `px.py row 3490` and `row 3468 2878 2912 2 all`;
`col 2924` and `col 2912 3456 3508 3 all`.

- **The pad and the strap's contact**: salmon to x ~2887 in the clean shot with a green hole at (2868,3487), a ring
  with a bright centre in both metal shots. Real.
- **The arm**, y 3484-3497: in the clean shot salmon from the pad to x 2898 (129-173, red over green by 41-81),
  one thin line at x 2900-2903 (72), then the box's bright interior from x 2906. On the control row y 3468, above
  the arm, the same stretch is dark from x 2892 to x 2902 (59-70). In the chip-2 stripped shot x 2896-2904 reads
  81-133 with red over green by 31-54 on the arm's row and 29-56 with 4-11 on the control row. The metal shots say
  nothing either way (E's edge line lies at x 2897-2903 on both rows).
- **The box** is x 2899-2935, y 3477-3503; under E its interior is bright in all four shots (clean 171-212, red
  over green by 30-55, as the standard ties' centres under E), with the top outline y 3477-3483 under E's centre
  (clean 105-146, chip-2 stripped 90-96), a heavy bottom line y 3500-3506 and the east outline x 2932-2935.
- **The node's column enters the box from the north** without a line at x 2923-2926 (`col 2924`: clean shot
  196-204, 186, 160, 163, 159, 144, 143, 148, 148, 136 from y 3471 to y 3498, then the bottom line 87 and 48). Its
  west edge steps east from x ~2897 to x ~2906 between y 3458 and y 3473.
- **Nothing leaves the box**: field under E south of it (run 5), the link to `rcs_b1`'s channel east of it
  (run 5, firm).

Redrawn, same nets: the box (2898-2935, 3478-3501) (was (2893-2928, 3474-3501)), the arm y 3484-3497 to x 2920 (was
y 3478-3498 to x 2926). After review round 9: the load's strip under plate A is y 3433-3461 (was drawn y 3422-3446;
the reviewer's finding, on a line this run had not touched), so the load is 28/50.

### Ambiguities of run 7

1. **The step gate's tie**: the plate's poly through the 12 px band between the plate and the box's centre is not
   seen as poly in the metal shots (as at every tie box: run 6, Ambiguity 1), and the tongue's 6-8 px lie under the
   box's east outline there; the chip-2 stripped shot and the clean shot are the evidence. Drawn firm. If the box
   were not the plate's, the load would have no tie (field north and west of the box, the VCC box and the node at
   the strip's ends), and nothing else is near enough to own the box.
2. **`rcs_n4200`'s box: the neck from the strip** is read from the clean shot (no line) against two weak lines in
   the chip-2 stripped shot; drawn firm, as before this run. If it were cut, the load's plate would be tied to
   nothing (the box has no other diffusion: pink field at x 2954-2958 east of it).
3. **The exit box and gate `in3`'s row at x 3042-3048**: over the box's west 6 px the clean shot's band between
   the two lines is red, not green (the pull-down's edge line crosses there). Read as no join; a join would tie
   `rcs_in3` to the step request's node, shorting two gate outputs.

### Not done after run 7

- **R32(c)-(e) and R30 are done for the loads between R2 and R3** (runs 6 and 7): the five standard ones,
  `rcs_bc3460`'s, the step gate's, `rcs_n4200`'s, `rcs_u3425`'s; `rcs_b1`'s in run 5.
- Next, in the order of the re-read list: **the loads east of R1** (R30, R32(c)-(e) for the west column:
  `rcs_in2`'s, `rcs_w2`'s, the selector's, `tla_w3505`'s uncertain tie at (2712-2752, 3248-3282), the top unit's)
  with thin metal W over them (R41: W is drawn in two pieces, y 3027-4002? and y 4940-5330, not shown to be one
  metal); then R32(a) (the gate rows' ends on the bus pads), R29, R38's other ends, R39.
- Seen in passing, not drawn: thin metal E is drawn 20 wide and is about 14; the standard tabs are drawn y YT to
  YT+22 and lie at about YT+5 to YT+20 (both from run 6); `rcs_u3425`'s column under E is drawn x 2900-2940 and
  its tan is x 2899-2929 at y 3452, its west edge stepping east to x ~2906 by y 3473 (same nets).
- The rest of this file's Not done list is unchanged.


## Run 8 (2026-11-28): the three north loads east of R1 (the top unit's, the inverter's, the selector's) and thin metal W over them

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 18:21 +0000. Three pieces, the next of the re-read list
after run 7 (R32(c): ties drawn uncertain; R32(d): each load's gate poly beyond its tie box; R32(e) and R30: the
box's edges and the load's far side; R41: thin metal W where neither metal shot shows it): piece `tu`, the load of
the top unit (`sl_l3`, y 3010-3145); piece `inv`, the load of the inverter `tla_w3505` (y 3180-3280); piece
`sel`, the load of the selector `tla_w3417` (y 3335-3455) with the selector's diffusion in the gap between R1 and
thin W; and thin metal W from its contact (2738,3027) to y 3540. Scratch: `cache/scratch/tla/survey.md` ("RUN 8"),
`draft-w8.txt`; matrices by `tools/tla_mat.py LAYER CH X0 X1 XS Y0 Y1 YS` (the same numbers as
`tools/px.py`). Images `w8_o0.png` (2.7x, the column with the trace), `w8_s1_top.png`, `w8_s2_inv.png`,
`w8_s3_sel.png` (4.6x, four shots), overlays `w8_o1_tu.png` (4.4x), `w8_o2_inv_sel.png` (4x), both stripped shots.

**Result.** No connection changed (`tools/sameconn.py d88f8505`: connections identical, package alone and every
trace file). Two ties lost their `?` (five uncertain items fewer), four stretches of thin W are `?M` (four more):
1,242 uncertain items (was 1,243). Review round 10 (full): no finding that changes a connection; one fix, geometry only
(the VCC box beside the selector's load has two contacts, not one; `tools/sameconn.py b815f896`: connections
identical, package alone and every trace file). Full extraction 2,546 nets, 4,931 transistors, 0 errors, 0 warnings;
`tools/unsure.py --equations`: **1,005 of 1,464 firm (was 1,003): `sl_l3` = NOT `rcs_u3288` and `tla_w3505` =
NOT `r3_hi_zero` are firm**; `tla_w3417`'s equation was firm and stays so. `tools/unsure.py` lists `sl_l3` as
two pieces joined only through uncertain items (the inverter's node, and thin W south of y 3527).

### Piece `tu`: the top unit's tie (traced; as drawn, now firm)

This file had the tie as an uncertain poly (the band's west end), an uncertain diffusion (the tail) and an
uncertain buried contact at (2686-2716, 3052-3080), "right under thin W's metal ... it cannot be told there from
the metal's own marks". The stripped shots show it under W (`mat.py` for `acid1b r`, `acid1b rg`, `acid r`,
`acid rg`, `metal r`, `metal b`, `metal1 r`, `metal1 g` over x 2661-2790, y 3031-3103; `tools/px.py col 2696 3010
3160 3 all`).

- **The pad and W's contact** (2738,3027): salmon in the clean shot (x 2727-2757, y 3031-3052) with a green hole
  (x 2733-2742, y 3031-3037, red minus green down to -22), a ring with a bright centre in both metal shots. Real.
- **The band** runs west from the pad. The two metal shots have it at y 3046-3058 (orange: chip 2 88-156 with blue
  17-62, chip 1 87-153 with green 53-91, at x 2712-2733) under a dark band y 3037-3046, the south edge of W's
  horizontal run. The clean shot shows it salmon at y 3043-3049 from x 2691 to x 2757 without a break (195-230),
  that is only its part under the metal's margin (trap 28), with pink field north of it. Its south half reaches
  x 2700-2715 at y 3052-3058 (chip-2 stripped 97-113, clean 119-142, against 40-62 and 61-115 west of that).
- **The box** is x 2685-2710, y 3052-3076: a heavy rounded outline in all four shots (top y 3052-3058: clean 71-115,
  chip-2 stripped 43-62, metal 50-77), with a centre at x 2691-2703, y 3061-3073 that reads cream in the clean shot
  (196-204/158-177/128-133), as the tie boxes under thin E do (199-213/150-179; run 6), bright in the chip-2
  stripped shot (160-192) and bright under W in both metal shots (144-199, 146-215) for 10 px. No green hole, W
  keeps its width (bright x 2691-2703): not a contact of W (trap 26).
- **The tail**: the box is open to the south onto the node's strip. Under W's centre the clean shot reads 142-154
  and 136-137 at y 3073 and y 3076 (x 2691-2700) and 184-203 on the strip (y 3079-3085), where on the same two rows
  the strip's top line reads 34-67 west of W (x 2676-2679) and 39-57 east of it (x 2712-2721). The chip-2 stripped
  shot: 137-153, 96-103, then 152-192 (its lines read 32-62 here).
- **Nothing else leaves the box** (R32(d)): the open gap west of it (x 2664-2676) is plain in chip 2's metal shot
  at every row from y 3031 to y 3067 (142-165, blue 74-88; a row crossing would be orange between two lines) and
  the chip-2 stripped shot reads red minus green -7 to 0 at x 2676; east of it is green open field (clean shot,
  x 2715-2724, y 3061-3070, red minus green -62 to -15); north of the band pink field.
- **The node's strip east of W** is an open strip y 3083-3093 between lines at y 3076-3082 and y 3094-3100
  (x 2709-2733) to the diffusion west of the plate, as drawn.
- **The far side** (R30): diffusion under R2 from y ~3076 (clean shot tan at x 2788-2791, 196-197/157-172, against
  pink field at y 3031-3037): the VCC box with the contact (2805,3110).

What is not seen: poly through the box's top outline (y 3052-3058), the standing of every tie box (run 6,
Ambiguity 1). Drawn firm: the band's west end onto the box, the tail, the box. `sl_l3` = NOT `rcs_u3288` is
firm, and the contact (2738,3027) puts thin W on that net firmly as far as y 3049.

Not decided, geometry: under W and in the gap west of it the band between the lines y 3075 and y 3098 is tan in its
upper half (y 3079-3086) and greenish below (clean 147-151 with red equal to green; chip-2 stripped red minus green
about 0 from y 3091), while chip 2's metal shot has no line at y 3090 in the gap. The strip may be 11 px tall
there and not 17. It is the pull-down's drain either way (reviews 1 and 2 drew the east patch).

### Piece `inv`: the inverter's tie is a box on the plate's bottom edge (traced; now firm)

This file had a tail x 2699-2719 down to an uncertain tab and an uncertain buried contact at (2706-2754, 3246-3282),
because "a dark line lies between them [tab and plate] in both metal shots". Read with `mat.py` (the eight
matrices over x 2679-2763, y 3223-3292):

- **The plate** is x 2722-2776, y 3180-3250, with the strip's edge lines across it at y 3197-3203 and y 3226-3232
  (channel as drawn). Its lower band, y 3233-3248, is poly in chip 2's metal shot (100-176, blue 44-74) from a
  rounded end at x ~2723 to x 2775.
- **The box** is x 2712-2748, y 3250-3277, below the west part of that band: a heavy outline in four shots (top
  y 3249-3258: metal 21-57, clean 45-104, chip-2 stripped 23-83). Its centre (x 2724-2736, y 3262-3268) reads as
  tie-box centres do and not as poly:

  | | chip-2 metal | chip-1 metal | chip-2 stripped | clean |
  |---|---|---|---|---|
  | this box's centre | 120-159, blue 69-84 | 107-150, green 81-131 | 125-155 | 51-120 |
  | run 6's tie-box centres | 153-169/118-134/71-83 | 120-135/110-130/56-73 | 159-166/139-148/83-102 | 89-100/71-79/59-61 |
  | the plate's lower band above it | 100-176, blue 44-74 | orange | 135-167 | dark red-brown |

- **The tail** under thin W is x 2696-2710: tan in the clean shot (195-207, red minus green 37-45) without a break
  from the strip (y 3223) to y 3265, a bottom line at y 3272-3277, pink field below.
- **A tongue of the tail enters the box from the west** at y 3257-3269. The tail's east edge line (x 2712-2715:
  clean 47-138 at y 3232-3253) is absent there: 151-168 at x 2709-2712, 174-198 at x 2715, 138-174 at x 2718, 84-120
  at x 2721-2727, tan (red minus green 23-42). In both metal shots the line is half-dark at that height (chip 2
  54-73, chip 1 59-85) against 21-51 and 23-61 above it. The chip-2 stripped shot cannot say: x 2709-2712 is W's
  ghost outline there (26-91 at every row, the field rows y 3283-3292 included).
- **Nothing else leaves the box** (R32(d), (e)): south of it field (chip-2 stripped red minus green -18 to 0 at
  y 3283-3292; chip 2's metal shot plain, 155-165, blue 85-91), east of it field (x 2751-2763: -11 to 10; plain
  121-167, blue 70-90). Between the tail and the band's west end (x 2709-2722, y 3232-3248) the clean shot is green.
- **The far side** (R30): tan under R2 east of the plate (`tools/px.py row 3215 2706 2800 3 metal,acid1b`:
  204/177-182/126-139 at x 2781-2790): the VCC box with the contact (2805,3230).

So this is the build of `rcs_bc3460`'s and the step gate's ties (a box on an edge of the plate, a tongue of the
node's diffusion into it from the side) upside down: the box hangs below the plate. Not seen: poly through the
10-12 px of dark between the band (to y 3247) and the box's centre (from y 3260). Drawn firm: the tail, the tongue,
the plate's poly down into the box, the box. `tla_w3505` = NOT `r3_hi_zero` is firm.

### Piece `sel`: the selector's load (as drawn; outlines corrected)

Firm before this run; read at its own place (`mat.py` over x 2703-2766, y 3328-3403; `tools/px.py col 2756 3384
3466 3 metal,metal1,acid1b`; `row 3420 2706 2800 3 all`).

- **The box** is a heavy frame x 2714-2759, y 3337-3362 in four shots. **The tail** (a narrow diffusion in the
  open, plain in chip 2's metal shot: 143-150, blue 76-86, x 2716-2729) runs from the strip (y 3403) up to y 3364
  and on into the box (93-117 at y 3343-3361) with no line across at y 3362; the clean shot has its cream patch
  inside the box at x 2722-2731 (154-199), the chip-2 stripped shot 107-161 all the way.
- **The stem** (poly, x 2736-2757; chip 2's metal shot 108-173 with blue 34-76 from y 3366 down) comes up from the
  plate. Between it and the box's east centre (x 2736-2748, y 3343-3352: 111-152 with blue 54-77) lie a line at
  y 3355, a half-bright orange row at y 3358-3361 and a line at y 3364: 12 px, the picture of the step gate's and
  `rcs_bc3460`'s boxes. The chip-2 stripped shot reads 72-87, 75-108, 51-72 there (the box's top outline 36-53).
- A weak line at x 2731-2734 inside the box, between the tail's top and the east centre (chip 2 70-75, chip 1
  57-62, chip-2 stripped 55-58; the tail's own edge line below the box 19-63, 26-63, 29-53; a dip to 102-115 in the
  clean shot): read as the stem poly's west edge on the box's diffusion (Ambiguity 2).
- **Nothing else leaves the box** (R32(d)): field north of it (chip 2 plain, 152-157, blue 73-83, at y 3328) and
  east of it; gate 1's row ends under W (x <= 2708) with a line at x 2712-2718 between it and the box.
- **The plate** is x 2735-2771 at y 3420 (edges at x 2730-2733 and x 2772-2775) and the strip's edge lines cross it
  at y 3399-3405 and y 3436-3442 in both metal shots: the load is about 35/37 (was drawn 43/42).
- **The bulge under W** is y 3401-3437: tan in the clean shot (190-209) from x 2685 to x 2709 with no line at
  x 2691-2694, where at every other row from y 3301 to y 3535 the selector diffusion's east edge shows as a line
  (50-90). Between the bulge and the ends of gate 2's and gate 3's rows lie 6 px of pink field (y 3391-3394,
  y 3445-3448): neither gate crosses the load's diffusion.
- **The far side** (R30): tan under R2 (clean 194-206/176-181/130-138 at x 2778-2787): the VCC box, contact
  (2805,3440).

**The selector's diffusion in the gap between R1 and thin W** (x 2664-2679; R32(b), trap 38). In the clean shot the
bands of the gap are red-brown at the node's rows (red minus green 27-66) and olive between the gates of each pair
(-2 to 10), which reads as field between the gates. Both metal shots say otherwise (`mat.py metal r` and `metal1 r
2640 2715 3 3301 3541 4`): every band between the gate rows' edge lines is plain and alike (chip 2 134-171 on the
gate rows, between the gates and on the node), **no edge line crosses any of the four gate rows in the gap**, and
the diffusion's own top and bottom edges cross the gap (y 3301-3305: 46-76; y 3537: 51-54). The chip-2 stripped
shot is red over green by 13-59 on every band. One diffusion through the gap, as drawn (135 wide).

Redrawn, same nets: the bulge (2688-2730, 3401-3438), the strip under the plate y 3403-3438, the plate
x 2735-2772 to y 3452, the tail from y 3340.

### Thin metal W, y 3020-3540 (R41)

`tools/tl3_thin.py 2686 2708 3020 4010 --thr 176 --min 8` lists the stretches where neither metal shot shows metal
anywhere across W's width; down to y 3540 those of 14 px or more are:

| `?M` | dark in both metal shots | what lies under W |
|---|---|---|
| y 3049-3108 | y 3051-3065, y 3074-3088, y 3091-3106 (bright 3066-3073 over the box's centre) | the top unit's tie box, the node's strip, the top edge of the gate row |
| y 3374-3396 | y 3376-3394 | the end of the selector's gate 2 and its bottom edge |
| y 3435-3454 | y 3437-3452 | the bulge's bottom edge and gate 3's top edge |
| y 3503-3527 | y 3505-3525 | the end of gate 4 and its bottom edge |

Only the first lies over a box. At `--thr 150` the other three are bars of 9-13 px (y 3384-3392, 3439-3451,
3515-3523), each one or two edges, with half-bright metal (150-175) over a gate row's end beside them: weaker
cases, drawn `?M` by the rule's letter (trap 27: 14 px at threshold 176), as run 6 drew thin E over the step gate's
row ends. Over the inverter's tail the tool has two bars (y 3245-3257, 13 px; y 3267-3276, 10 px) and chip 1 shows
the metal bright between them (180-191 at y 3259-3265, x 2700): left firm. Nowhere on the stretch is there a pad,
a widening (bright x 2694-2703 throughout) or a green hole in the clean shot, and under W the clean shot has
protected colours without a break from y 3040 to y 3541 (pink over field, salmon over the gate rows' ends, tan over
the strips, the tail and the bulge). W's corner at (2696,3026-3043) has one 9 px bar over the band's top edge.

The name `sl_l3` is on the inverter's plate (`N P 2760,3100`) and on W south of the last `?M`
(`N M 2696,3700`, moved from y 3500), so that `tools/unsure.py` lists the join. W south of y 3540 (to y 4000 as
drawn, with twelve more stretches of 9-19 px) is not read in this run.

### Ports of run 8

None new: nothing drawn in this run leaves the file. (W's south end at (2696,4000) is where `tools/follow.py`
stopped in 2026-11-17, not a port: Not done.)

### Ambiguities of run 8

1. **The top unit's and the inverter's ties**: at each, poly through the 6-12 px of dark between the plate's band
   and the box's centre is not seen (run 6, Ambiguity 1; run 7, Ambiguity 1). At the inverter's the tongue is read
   from the clean shot and from the edge line being half-dark in the metal shots; the chip-2 stripped shot cannot
   say (W's ghost outline). Drawn firm. If either box were not its plate's, that load would have no tie: field
   surrounds each box but for its plate and its node's diffusion.
2. **The selector's box**: the weak line at x 2731-2734 inside the frame, read as the stem's west edge. If it were
   a diffusion edge, the tail's top and the stem's end would be two boxes in one frame and the load untied; the
   frame is one outline in four shots. Drawn firm, as before this run.
3. **Thin metal W at four places** (`?M`; AMB-032 and AMB-033 are the same question on `tl3`'s thin metals, run 6's
   Ambiguity 2 on thin E): that W is one metal from the contact (2738,3027) to y 3540 is believed, not seen, at
   the top unit's tie box (y 3051-3106); the three places along the selector are weaker cases (above). What rests
   on it: that whatever W reaches south of y 3540 is driven by `sl_l3`. Nothing more in these photos would
   settle the first.
4. The node's strip of the top unit under W: 11 or 17 px tall (above). Geometry. Review round 10 read the same
   (tan at y 3078-3086 only, joined to the strip east of W); not redrawn.
5. The 4 px between the end of the selector's gate 1 (`r3_hi_zero`) and the frame of the selector's box at
   y 3339-3343, x 2708-2714: the reviewer saw green field at y 3329-3337 and could not check the last 4 px. Read
   as no join (a line at x 2712-2718 lies between; a join would tie the select line to the selector's output).

### Not done after run 8

- **R32(c)-(e) and R30 are done for the three north loads east of R1; R41 for thin W down to y 3540.**
- Next, in the order of the re-read list: the two south loads east of R1 (`rcs_w2`'s, tie box (2690-2716,
  5072-5100); `rcs_in2`'s, tie box (2684-2708, 5237-5262); both drawn firm by analogy: R32(c)) with thin metal W's
  lower piece over them (`sl_l3`, y 4940-5330: R41, and its ends); thin W from y 3540 to y 4000 and where it
  ends (R38; `tl1` draws the units under it from y 3558); then R32(a) (the gate rows' ends on the bus pads), R29,
  R38's other ends, R39.
- R29's third point for the selector (gate rows drawn on past the rail's east edge): the four rows end under W at
  x ~2706-2708 in the clean shot (drawn to x 2703), past the diffusion's east edge at x 2692; not looked at in the
  chip-2 shots, where W covers them.
- Seen in passing, not drawn: the top unit's strip under W may be 11 px tall (Ambiguity 4); the inverter's strip
  under the plate is y 3203-3226 (drawn y 3200-3228).
- The rest of this file's Not done list is unchanged.

## Run 9 (2026-11-28): the two south loads east of R1 (`rcs_w2`'s, `rcs_in2`'s) and thin metal W's lower piece

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 19:09 +0000. Three pieces, the next of the re-read list
after run 8 (R32(c): both ties were drawn firm by analogy; R32(d): each load's gate poly beyond its tie box; R32(e)
and R30: the box's edges and the load's far side; R41: thin metal W where neither metal shot shows it): piece `w2l`,
the load of `rcs_w2` (y 5000-5105); piece `in2l`, the load of `rcs_in2` (y 5170-5270); piece `wl`, thin metal W's
lower piece (`sl_l3`), drawn now from y 4950 to y 5640. Scratch: `cache/scratch/tla/survey.md` ("RUN 9"),
`draft-w9.txt`; matrices by `tools/tla_mat.py LAYER CH X0 X1 XS Y0 Y1 YS` (the same numbers as
`tools/px.py`). Images `w9_m1.png`, `w9_m2.png` (1.75x, metal, every package's trace outlined, the column y 3960-5460),
`w9_s1_w2.png`, `w9_s2_in2.png` (4.6x, four shots), `w9_s3_wsouth.png` (3x, W y 5265-5655 in three shots),
`w9_s4_vcc.png` (4.4x, the VCC boxes under R2), overlays `w9_o0.png` (2.4x, before), `w9_o1.png` (4.2x, both stripped
shots, after).

**Result.** No connection changed (`tools/sameconn.py 9445ad3d`: connections identical, package alone and every
trace file). One tie redrawn at another place (`rcs_w2`'s), two load strips widened (28/53 each; were 18/53 and
17/53), one VCC contact lengthened, thin W's lower piece redrawn 14 wide and 310 px longer with one `?M`: 1,243
uncertain items (was 1,242). Full extraction 2,546 nets, 4,931 transistors, 0 errors, 0 warnings;
`tools/unsure.py --equations`: 1,005 of 1,464 firm, as before (`rcs_w2` = NOT `rcs_c1` and `rcs_in2` = NOR(`rcs_e4`,
`rcs_w2`) were firm and stay so). `tools/unsure.py` now lists `sl_l3` as two pieces joined only through an
uncertain item (Ambiguity 2).
Review round 11 (full): no finding that changes a connection; two outlines corrected at `rcs_in2`'s load (the
plate's top edge, the bottom of the box and tail; `tools/sameconn.py 4fc27368`: connections identical, package alone
and every trace file).

### Piece `w2l`: `rcs_w2`'s tie is a box on the plate's bottom edge, east of thin W (traced; same nets)

This file had the tie as the standard one turned round: a tail under thin W down to a buried contact under W at
(2690-2716, 5072-5100), reached by a poly from under the plate. Read with `mat.py` (the eight matrices over
x 2679-2763, y 5040-5106):

- **Under W there is only the tail**: tan in the clean shot (x 2697-2709: 187-208, red minus green 23-43) without a
  break from the strip (y 5040) to y 5091, a bottom line at y 5094-5100 (80-104), and pink field under W from y 5103
  (159-193, red minus green 49-72). Its west edge line is at x 2691-2694 (85-136), its east edge line at x 2712-2715
  (63-80 at y 5058-5076). No box, no cream centre, no heavy line across.
- **The box** is x 2712-2748, y 5074-5099, below the west part of the plate's lower band and east of W: a heavy
  outline in four shots (top y 5073-5079: chip 2's metal shot 21-54, chip 1's 22-47, clean 41-98, chip-2 stripped
  20-58; bottom y 5094-5100; east x 2739-2748). Its centre (x 2724-2736, y 5085-5091) reads as tie-box centres do
  and not as poly:

  | | chip-2 metal | chip-1 metal | chip-2 stripped | clean |
  |---|---|---|---|---|
  | this box's centre | 106-165, blue 44-84 (67-84 at x 2727-2733) | 96-153, green 72-136 | 119-152, red minus green -3 to 20 | 63-126 |
  | run 6's tie-box centres | 153-169/118-134/71-83 | 120-135/110-130/56-73 | 159-166/139-148/83-102 | 89-100/71-79/59-61 |
  | the plate's lower band above it (y 5058-5067) | 107-180, blue 39-71 | 111-182, green 58-95 | 135-172 | red-brown |

- **A tongue of the tail enters the box from the west** at y 5082-5091. The tail's east edge line is absent there:
  the clean shot reads 159-198 at x 2712-2718 (tan, red minus green 29-46) and 95-128 at x 2721-2727, where 6 px
  higher (y 5073-5076) the same columns read 47-89. In both metal shots the line is half-dark at that height (chip 2
  52-74, chip 1 51-86 at x 2712-2718) against 22-43 and 26-34 above it; in the chip-2 stripped shot 56-95 against
  20-32 (W's ghost line lies at x 2709-2712 there, as at `tla_w3505`'s).
- **The plate's lower band** is y 5056-5068 (to y 5070 at x 2724-2739, where the poly turns down). Between it and the
  box's centre lie 9 px of dark (y 5072-5080): poly through them is not seen, as at every tie box.
- **Nothing else leaves the box** (R32(d), (e)): south of it a doubled bottom line (y 5097-5104) and then field
  (chip 2's metal shot plain at y 5106, 131-148, blue 82-88; chip-2 stripped red minus green -5 to -12); east of it
  field (x 2751-2763, y 5076-5100: chip 2 plain, 136-169, blue 80-92; clean khaki; chip-2 stripped -16 to 17); the
  open gap west of W (x 2682) is green in the clean shot at y 5055-5076 (red minus green -15 to -24).
- **The plate** (`tools/px.py col 2750 4992 5084 3 metal,metal1,acid1b`; a 1 px profile over x 2735-2765 in both
  metal shots): top edge y ~5004, the strip's edge lines across it with their minima at y 5023 and y 5052 (chip 2;
  y 5022 and y 5051 in chip 1), lower band to y 5068. So the strip under the plate is y 5023-5051, **28 wide**, as
  `rcs_c1`'s is (run 6); it was drawn 18, from the clean shot's bright band (y 5031-5046), which shows only the
  channel's middle. The plate is x 2724-2775 (`px.py row 5040 2706 2800 3 metal,acid1b`).
- **The far side** (R30): tan under R2 (x 2781-2790: 202-216/173-182/126-144): the VCC box, whose contact is one oval
  ring y 4998-5068 in both metal shots with pits down to y 5068 in the clean shot (`w9_s4_vcc.png`; drawn 50 tall,
  now 64).
- **Thin W over the tail**: `tools/tl3_thin.py` has one bar (y 5089-5099, 11 px: the tail's bottom edge). On W's
  centre line the metal test fails for 55 px (`tools/tl5_tracks.py v 2697 4850 5700`: y 5047-5101), because W's west
  half lies on the tail's west edge line; 3 px east it is bright from y 5040 to y 5088 in both shots (chip 2 167-208,
  chip 1 160-192 at x 2700-2703). Left firm (trap 19).

So this is the build of `tla_w3505`'s tie (run 8), the same way up: a box hanging below the plate, a tongue of the
tail into it from the side. Redrawn: the tail (`D 2694,5048:2711,5096`), the tongue (`D 2704,5081:2732,5093`), the
plate's poly down into the box (`P 2722,5062:2746,5092`), the box (`B 2712,5074:2748,5099`), the strip under the plate
(`D 2706,5023:2782,5051`). Removed: the poly `P 2700,5075:2745,5098` and the box `B 2690,5072:2716,5100` under W.
`rcs_w2` = NOT `rcs_c1` as before (firm); the load is 28/53.

### Piece `in2l`: `rcs_in2`'s tie (as drawn; the standard build mirrored)

Read with `mat.py` (the eight matrices over x 2673-2742, y 5208-5283). With YT = 5240 it reads as run 6's five
standard ties do:

- **The tail** under W, x 2691-2703: tan (170-206, red minus green 24-38) from the node's strip down, dips to
  136-182 at y 5232-5244 (the tab's top edge: two faint lines, at y 5235 and y 5243), a cream centre at y 5247-5256
  (187-207, red minus green 31-36; no green hole), a heavy line at y 5262-5268 (50-85), and pink field under W from
  y 5274 (170-193, red minus green 45-68).
- **The tab** runs west from the plate's lower corner at y 5244-5257. Chip 2's metal shot has poly colour from the
  plate to x ~2715 (111-175, blue 45-68), then W's own edge line and the box's east outline (dark x 2703-2712). In
  the clean shot the stretch x 2712-2721 is salmon at the tab (135-180, red minus green 28-55) and **green field
  above and below it** (y 5226-5238: -19 to -32; y 5259-5268: -24 to -46). The chip-2 stripped shot is red over green
  by 10-48 along the tab and -7 to 15 twelve px above it.
- **The box** under W is x 2685-2706, y 5238-5262: in both metal shots dark at y 5235-5241 and y 5262-5271 with a
  bright centre at y 5247-5259 (chip 2 149-219, chip 1 137-229); W keeps its width, and there is no hole: W passes
  over (trap 26).
- **Nothing else leaves the box** (R32(d)): the gap west of it (x 2673-2676) is plain in chip 2's metal shot
  (144-162, blue 76-83) at every row from y 5220 to y 5260, and olive-grey in the clean shot; south of it field.
- **The plate** (`px.py col 2750 5164 5276 3`; the 1 px profile): top ~5173, edge-line minima at y 5190 and y 5220
  (chip 1: y 5189, y 5219), lower band y 5224-5258, bottom y 5262-5266. The strip is y 5191-5219, **28 wide** (drawn
  17). The plate is x 2724-2772.
- **The far side** (R30): tan under R2 (`px.py row 5206 2706 2800 3`: 198-205/173-178/129-137 at x 2781-2793): the
  VCC box, contact (2805,5212), one ring.

Not seen: poly through the box's east outline under W's edge line (run 6, as at every standard tie). As drawn in its
connections; redrawn, same nets: the tail (`D 2690,5214:2706,5263`), the tab (`P 2688,5244:2726,5258`), the strip
under the plate (`D 2706,5191:2782,5219`), and after review round 11 the plate from y 5172 and the box to y 5266. `rcs_in2` = NOR(`rcs_e4`, `rcs_w2`) as before (firm); the load is 28/53.

### Piece `wl`: thin metal W's lower piece, y 4950-5640 (R41)

This file had `M 2698,4940 y5330 w=20`, "ends not yet read". `w9_m1.png` and `w9_m2.png` show one thin metal at
x 2690-2704 down the whole column from y 3960 to y 5460, drawn by no package between y 4000 and y 4940 or south of
y 5330.

`tools/tl3_thin.py 2688 2708 4860 5800 --thr 176 --min 8` (dark across W's whole width in both metal shots):

| stretch | px | what lies under W | drawn |
|---|---|---|---|
| y 4907-4924, y 4931-4948 | 18, 18 | the east end of `tl1`'s gate row y 4926-4946 (`tl3_e3550`) and the tie of `tl1`'s wide NOR's load | **not drawn: not read in this run** |
| y 5089-5099 | 11 | the bottom edge of `rcs_w2`'s tail | firm |
| y 5186-5194 | 9 | the top edge of `rcs_in2`'s node strip | firm |
| y 5233-5245, y 5260-5274 | 13, 15 | `rcs_in2`'s tie box, a bright centre between | `?M` y 5231-5276 |
| y 5312-5320 ... y 5638-5647 | 8-11, every 21-23 px (sixteen bars) | the edges of the poly rows of the cluster's foot | firm |

- **y 4950-5231 and y 5276-5640 are one metal each**: bright x 2691-2703 in both metal shots between the bars, no
  pad, no widening. Under W's centre the clean shot is protected without a break (`tools/px.py col 2698 4950 5330 4
  acid1b`: pink y 4950-5018, tan y 5022-5098, pink y 5102-5186, tan and cream y 5190-5274, pink y 5278-5330), and
  `tools/tl5_tracks.py v 2697 4850 5700` finds no hole south of the box (its six low spots are the stretch not read,
  at y 4902 and y 4932, and four edge lines). Over the foot (`w9_s3_wsouth.png`) the protected strip alternates pink
  and cream by the row, and the open gap west of W has a rounded olive pocket between every two rows.
- **Over `rcs_in2`'s box** the metal is not seen for 13 and 15 px on either side of a bright centre: `?M`, by the
  rule run 6 applied to thin E over `rcs_in3`'s box (y 5231-5275 there).
- **The north end as drawn (y 4950) is not an end.** The metal is visible on north of it. From y 4907 to y 4950 it is
  dark in both shots; under it the clean shot is grey-green at y 4926-4935 (114-122/111-117/77-90) and at
  y 4908-4911, and chip 1's metal shot is orange on W's centre line (88-130/48-65/40-51 at y 4926-4941): the picture
  `tl1`'s notes describe at its three `tl1_ub` tie boxes ("the photos and the circuit disagree"). It is left for the
  piece that reads W from y 3540 to y 4950; the firm metal starts at y 4950, where pink field under W begins.
- **The south end as drawn (y 5640) is not an end**: this file's region ends there. `tl1`'s notes follow the metal
  to a pad with a contact at about (2695,6410).

The name `sl_l3` is on both firm pieces (`N M 2697,5100`, `N M 2697,5500`), so that `tools/unsure.py` lists
the join.

### Ports of run 9

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `sl_l3` | M | (2697,5640) | ? | thin metal W, south out of this file's region; runs on over the foot's rows (`tl1`'s notes: to a pad about (2695,6410), drawn by nobody) |

### Ambiguities of run 9

1. **`rcs_w2`'s tie**: poly through the 9 px of dark between the plate's lower band and the box's centre is not seen
   (run 6, Ambiguity 1; run 8, Ambiguity 1), and the tongue is read from the clean shot and from the edge line being
   half-dark in the two metal shots and the chip-2 stripped shot. Drawn firm. If the box were not the plate's, the
   load would have no tie: field lies south and east of the box, and under W there is no other box. Review round 11
   could not see it either: in chip 1's first stripped shot the box's west outline is as heavy as its other sides.
2. **Thin metal W over `rcs_in2`'s tie box** (`?M` y 5231-5276; the question of AMB-032 and AMB-033, and of run 8's
   Ambiguity 3): one metal passing over is believed, not seen. What rests on it: that the part of W south of
   y 5276 is the same net as the part north of it. No gate or contact of this file is on either part yet.
3. **Thin W at y 4907-4950** is not drawn and not read (above). Until it is, thin metal W's lower label (thin_w) is not shown to be
   the inverter's output label (u3288_n).
4. The doubled line at the bottom of `rcs_w2`'s box (y 5097-5104): read as the box's outline and the rim of the
   open poly; field begins at y 5106. Geometry.

### Not done after run 9

- **R32(c)-(e) and R30 are done for the five loads east of R1; R41 for thin W from y 3020 to y 3540 and from
  y 4950 to y 5640.**
- Next, in the order of the re-read list: **thin W from y 3540 to y 4950** (R41, R38; `tl1` draws the units under it
  from y 3558 and stopped on W after two passes: its notes' Not done), beginning with the stretch y 4907-4950 at the
  top of this run's piece, then the dark stretches listed in run 8's survey (y 3671-3782, y 3891-3929, y 4005-4040)
  and those of y 4131-4948 (`tools/tl3_thin.py 2686 2708 3980 4960 --thr 176 --min 8`: among them y 4349-4397,
  y 4607-4647 (41 px), y 4736-4779); then R32(a) (the gate rows' ends on the bus pads), R29, R38's other ends, R39.
- Thin W south of y 5640 to its pad at about (2695,6410) lies outside this file's region (`tl1`'s strip to y 6350).
- R29's third point for the selector, and the two items "seen in passing" of run 8, are unchanged.
- The rest of this file's Not done list is unchanged.

## Run 10 (2026-11-28): thin metal W between its two pieces, y 3527-4950

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 19:46 +0000. One piece, `wm`, the next of the re-read list
after run 9 (R41: a thin metal where neither metal shot shows it; R38: a metal ended where the follower stopped): thin
metal W from the end of run 8's reading (y 3527) to the top of run 9's piece (y 4950). This file had it as
`M 2696,3527 y4000`, firm, ending where `tools/follow.py` stopped in 2026-11-17, and nothing from y 4000 to y 4950. The
units under it are `tl1`'s (the NOR copy, the cells `tl1_ua` and `tl1_ub` twice each, the wide NOR); `tl1` made two
passes on W and drew nothing. Scratch: `cache/scratch/tla/survey.md` ("RUN 10"), `draft-wm.txt`; scratch tools
`tools/tla_wm.py Y0 Y1 STEP` (per y: each metal shot's bright run at W, both flanks, the clean and the chip-2
stripped shot under W), `mat.py` (as before), `under.py X0 Y0 X1 Y1` (every package's items in a rectangle). Images
`w10_col_a.png`, `w10_col_b.png`, `w10_col_c.png` (2.6x, both metal shots and the clean shot, no trace, y 3520-4970),
`w10_s1_ubm.png`, `w10_s3_nor.png` (5x, four shots), overlays `w10_o1.png`, `w10_o2.png` (1.75x, metal).

**Result.** One connection changed, as intended: thin metal W's lower label (thin_w) and the inverter's output label (u3288_n) are one net (`tools/sameconn.py
46f86677`, package alone and every trace file: that pair of names on one net, and nothing else). Twenty new metal
items, ten of them `?M`: 1,253 uncertain items (was 1,243). Full extraction 2,545 nets (one fewer), 4,931 transistors,
0 errors, 0 warnings; `tools/unsure.py --equations`: 1,005 of 1,464 firm, as before; `tools/unsure.py`: 119 nets joined
only through uncertain items (was 120: the inverter's output label (u3288_n) and thin metal W's lower label (thin_w) were two entries and are one, in four pieces).
Review round 12 (full): no findings.

### Piece `wm`: what the whole stretch shows

- **One line, no pad, no arm** (`wm.py 3527 4950 0`; `w10_col_a/b/c.png`). The bright run (red over 170) at W is never
  wider than 15 px in chip 2's metal shot and 14 px in chip 1's, at any y. At x 2681 and at x 2712, 16 px either side
  of W's centre, neither metal shot is metal-bright for 6 px anywhere: nothing leaves W sideways, and no pad of 30 px
  sits on it. A contact of these thin metals has a pad (W's own, at (2738,3027), is about 35 px).
- **Ten places where neither metal shot shows it** (`tools/tl3_thin.py 2686 2708 3530 4960 --thr 176 --min 8`,
  stretches of 14 px or more, grouped by what lies under them; `under.py 2686 3530 2708 4960`):

  | `?M` | dark in both metal shots | under W (all `tl1`'s) |
  |---|---|---|
  | y 3669-3714 | y 3671-3684, y 3698-3712 (bright centre y 3686-3696, both chips) | the NOR copy's standard tie box (2683-2707, 3675-3700) |
  | y 3738-3784 | y 3740-3755, y 3764-3782 (chip 1 dark between) | `tl1_ua` copy: the inverter's box (2688-2720, 3742-3766) and its column |
  | y 3889-3931 | y 3891-3908, y 3914-3929 (half-bright y 3908-3912) | `tl1_ua` copy's tie box (2681-2709, 3891-3912) |
  | y 4003-4042 | y 4005-4040 (36 px) | `tl1_ub` copy's tie box (2672-2696, 4012-4042): `tl1`'s undecided place |
  | y 4129-4175 | y 4131-4143 (13 px), y 4158-4173 | `tl1_ub` copy: the node strip's west edge, the third pull-down's band, the VSS strip |
  | y 4347-4399 | y 4349-4366, y 4372-4397 | `tl1_ua` master: the inverter's box (2688-2720, 4350-4374) and its column |
  | y 4496-4539 | y 4498-4511, y 4521-4537 (chip 1 half-bright y 4514-4518) | `tl1_ua` master's tie box (2681-2709, 4499-4520) |
  | y 4605-4649 | y 4607-4647 (41 px) | `tl1_ub` master's tie box (2672-2696, 4620-4650): `tl1`'s undecided place |
  | y 4734-4781 | y 4736-4752, y 4764-4779 | `tl1_ub` master: the third pull-down's band (y 4744-4766), the VSS strip |
  | y 4905-4950 | y 4907-4924, y 4931-4948 | the bottom edge of the wide NOR's node strip, the east end of `tl1`'s gate row y 4926-4946 |

  The copy's stretch y 4129-4175 is drawn like the master's although its first bar is 13 px: the two are one cell.
- **The other sixteen dark stretches are bars of 8-13 px** (y 3625, 3830, 3871, 3944, 3975, 4186, 4295, 4309, 4438,
  4479, 4552, 4582, 4695, 4792, 4837, 4877): edges underneath. Drawn firm, by trap 27's measure.
- **Where W lies half on a poly column** (y 4552-4593, and the copy y 3944-3985) chip 2 shows no bright metal for 42 px
  and the rule still says firm, because chip 1 does. Read there (`mat.py metal r`, `metal1 r`, `acid1b r`, `acid1b rg`
  over x 2673-2718, y 4545-4599): the arm of `tl1`'s third gate (x 2680-2693) is salmon in the clean shot under W's
  west half (190-230), its east edge a line at x 2694-2697, then **pink at x 2700-2709 (140-199, red minus green
  65-91: field under metal) and green from x 2712 (73-127, red minus green -13 to -53: open field), without a break
  from y 4560 to y 4590**. Chip 1's metal shot is bright at x 2700-2703 (151-186); chip 2's is dim there (97-158) with
  the dark line at x 2694-2697: trap 19's two dim halves.
- **The grey-green of the clean shot under W** (red minus green under 15 with red over 135, on x 2694-2700) comes at
  seventeen places, 4-7 px each (among them y 3692-3696, 3825-3830, 3907-3911, 3923-3928, 3940-3944, 4033-4037,
  4640-4644, 4905-4908): each is an edge line of a box or strip, grey across the whole width (at y 4641-4644 red minus
  green is 7-14 from x 2670 to x 2703). They are the "contact candidates" this file listed in 2026-11-17 (y 3690, 3786,
  3825, 3925, 3949, from `tools/tla_contacts.py`): the bright centre over the NOR copy's tie box, the inverter's
  column, and three edge lines. None has a pad.

### The two tie boxes of `tl1_ub` (y 4607-4647 and y 4005-4040)

`tl1`'s notes (Not done, thin metal W) leave three readings open here: one metal that is dark over the box, a cut, or
a contact of W on the box, the last because "the clean shot's colour under W there is that of a contact hole". Read
again with `mat.py` (`metal r|g|b`, `metal1 r|g`, `acid1b r|rg`, `acid r|rg` over x 2670-2718, y 4596-4704) and
`wm.py 4598 4664 3`, `wm.py 3990 4056 3`; `w10_s1_ubm.png`. The copy reads like the master row for row.

- **The box lies west of W, and its centre is seen in the open.** North of the box (to y 4608) and south of it (from
  y 4650) W is bright at x 2691-2703 (chip 2 160-215, chip 1 182-223). The box's interior, x 2679-2691, y 4626-4635,
  shows in both metal shots as two half-bright plain patches with a line at x 2685 between them (chip 2: 101-149/
  94-113/68-80 at x 2679, 104-163/106-130/63-88 at x 2691; chip 1: 106-114/99-101 at x 2682, 94-128/97-107 at x 2691,
  red equal to green): what a buried-contact box's centre looks like with no metal over it (trap 24). Nothing
  metal-bright lies over x 2676-2690 at any row of the box. **So W does not widen over the box: there is no pad, and a
  contact of W on the box's centre would have no metal above it.**
- **`tl1`'s grey-green patch is beside W, not under it.** In the clean shot the box's interior at x 2682-2690 is
  salmon at y 4623-4626 (158-198, red minus green 37-57) and grey-green at y 4629-4635 (132-190, -13 to 28), above a
  heavy bottom line (y 4638-4644, 40-55); that is 2-10 px west of W's edge (x 2690), at the limit of the margin a
  metal protects. Under W itself (x 2697) the clean shot is pink at y 4623 and tan from y 4626 to y 4638
  (156-192, red minus green 29-56), then the grey edge line at y 4641-4644, then the node box's tan.
- **Not a cut.** Red minus green in the clean shot falls with the distance from W on every row from y 4626 to
  y 4638: 29-56 under W at x 2697 (tan, 156-192), 17-53 at x 2706-2709 (inside W's margin), 4-45 at x 2712, and 38
  falling to -7 at x 2715 (grey-green, outside the margin). The ground under W was protected through the 40 px; a cut
  that long would leave 20 px unprotected in the middle (`tl1` found the same from x 2706).
- **Still not seen: the metal.** From y 4611 to y 4623 a heavy line lies right across x 2670-2718 (20-35: the top
  edges of the strip and the box), and from y 4626 to y 4647 W's track reads 31-138 in chip 2 and 39-95 in chip 1,
  never metal-bright; the east outline of the box and the west edge of the node's strip run lengthwise under W there.

Drawn `?M` at both, no contact. What this adds to `tl1`'s reading is the first two points; the question itself
(AMB-032's and AMB-033's kind) stays, and `tl1`'s `?` ties of the cell stay as they are.

### The stretch y 4905-4950, where run 9 stopped

`mat.py` (the nine matrices over x 2676-2721, y 4899-4956); `w10_s3_nor.png`.

- Under W from the north: the wide NOR's node strip (tan to y 4905), its bottom edge (y 4908-4914), then the
  **rounded east end of `tl1`'s gate row y 4926-4946** (`tl3_e3550`): salmon in the clean shot at x 2686-2695 (182-225,
  red minus green 26-73), dark at x 2697-2706 (the end's outline and the line of W's margin), pink under W from y 4941.
- Chip 2's metal shot has W as a sliver, x 2689-2697, over the row's end: metal yellow at y 4926-4932 (171-200/
  119-187/41-113), dimmer below (152-162/116-150/56-72 at y 4935-4941), with its east half very dark (26-59). Chip 1:
  102-163/70-157 at x 2691-2694 (red equal to green at y 4926, orange 153/81 at y 4932) and dark orange at
  x 2697-2703 (56-130/29-73).
- It is the picture of the row above: `tl1_w4678`'s row y 4843-4862 also ends under W, with the same west sliver and
  dark east half (`wm.py 4830 4956 3`), and `tools/tl3_thin.py` has only an 11 px bar there.
- No pad (the row's end is 17 px tall), no hole (the clean shot at x 2697, y 4929-4935, is 114-121: dark, where a hole
  reads 140-178/150-193). In the chip-2 stripped shot x 2697-2700 is green over red by 3-19 from y 4914 to y 4947, as
  x 2700-2703 is under the certain metal at y 4950-4956 (1-21): field under W east of the row's end.

Drawn `?M` y 4905-4950. Not explained: chip 1's orange on W's centre line at y 4929-4935, where chip 2 has metal
colour (run 9 noted it).

### Ports of run 10

None new. The port of run 9 changes its direction and note, in `ports.d/tla.txt` too:

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| Thin metal W's lower label (thin_w) | M | (2697,5640) | out (was ?) | thin metal W, south out of this file's region; now on the inverter's output label (u3288_n) (an inverter's output in this file) through `?M` stretches only; runs on to a pad at about (2695,6410), drawn by nobody |

### Ambiguities of run 10

1. **Thin metal W at ten places between y 3669 and y 4950** (`?M`; AMB-032's and AMB-033's question, run 8's
   Ambiguity 3, run 9's Ambiguity 2). One metal from the contact (2738,3027) to y 5640 is believed, not seen, at
   fifteen places in all (four of run 8, among them the top unit's tie box; ten of this run; one of run 9). For: no pad, no
   arm, no widening in 2,600 px; the clean shot protected under W wherever one flank lies over field or open
   diffusion; every dark stretch lies over a box, a lengthwise edge or a row's end. Against: nothing shows the metal
   at those places. **What rests on it: that thin metal W's lower label (thin_w), and whatever W reaches at its pad (about (2695,6410),
   outside this file), is driven by the inverter's output label (u3288_n).** No gate or contact of any file is on W south of (2738,3027).
2. **A contact of W on `tl1_ub`'s tie boxes** ((2684,4631) and (2684,4023); the third copy, (2684,5976), is outside
   this file): read as none (above). If there were one at each, the outputs of `tl1`'s latches and `sl_l3`
   would be one net (`tl1`'s notes: not a circuit). `tl1`'s cell keeps its `?` tie.
3. **Chip 1's orange on W's centre line at y 4929-4935** (above): not explained. If W were cut there, the gap would be
   about 20 px, which the clean shot's margins would hide; chip 2 has metal colour on W's west half at those rows.
4. The copy's `?M` y 4129-4175 follows the master's extent, not the rule's letter (its first bar is 13 px).
5. **W at y 4295-4318** (review round 12): chip 2's metal shot is dark for 22 px and chip 1's dim (144-183) over the
   edges at `tl1`'s `?B` (2706-2754, 4287-4323); `tools/tl3_thin.py` has two bars of 8 and 10 px there in both shots,
   so it is drawn firm by the rule. If the rule were chip 2 alone it would be an eleventh `?M`.

### Not done after run 10

- **R41 is done for thin W from its contact (2738,3027) to y 5640; R38 for W's ends in this file** (neither drawn end
  of the old pieces was an end; W leaves south at the port (2697,5640)).
- Thin W south of y 5640 to its pad at about (2695,6410): outside this file's region (`tl1`'s strip to y 6350, and
  60 px beyond it); in no package's trace. Until it is drawn, what `sl_l3` drives is not known.
- Next, in the order of the re-read list: R32(a) (the gate rows' ends on the bus pads from the west), R29 (track pieces
  from `tools/tla_tracks.py` at x 2457 and x 2500; the VCC boxes under R2 that abut or have three contacts; R29's third
  point for the selector), R38's other ends (the bus-piece ends taken from `tools/follow.py`; the tracks x 4192 and
  x 4233), R39.
- The two items "seen in passing" of run 8, and the rest of this file's Not done list, are unchanged.

## Run 11 (2026-11-28): the gate rows' ends on the bus pads, the bus pieces' ends, the tracks (R32(a), R38, R29)

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 21:01 +0000. One piece, `rp`, the next of the re-read list
after run 10. R32(a): every poly row drawn onto a pad from the far side of a neighbouring bus metal, its last stretch in
the gap between two metals (`tl2` found one of this file's rows, y 4535-4558, drawn 18 px too far onto `clk_tl`'s pad).
R38: the bus-piece ends taken from `tools/follow.py`, the tracks x 4192 and x 4233. R29: the track pieces taken from
`tools/tla_tracks.py`, the VCC boxes under R2, and its third point for the selector's gates. Scratch:
`cache/scratch/tla/survey.md` ("RUN 11"); scratch tools `rp.py Y0 Y1 XA XB` (a row's last stretch, per x: both metal
shots' colour on the centre line, the darkest red at each edge line, the ground 13 px above and below; the two stripped
shots), `rc.py Y0 Y1 XA XB` (a row's centre line as three class strings, 3 px a character), `arm.py X Y ...` (the rows
through a pad, 66 px either side, metal test in both chips), `mat.py`, `under.py` (as before). Images `rp_ov1.png` ..
`rp_ov4.png` (1.9x, chip 2's metal shot and the clean shot with `tla` and `tl2` outlined, x 3070-3400, y 2940-5630),
`rp_z1_link.png`, `rp_z2_in1.png`, `rp_z3_pad.png`, `rp_z4_2283.png` (4.2-5x, four shots), `rp_r2_1.png` ..
`rp_r2_4.png` (2.2x, R2 from y 3030 to y 5320), `rp_clk7.png` (2.8x, three shots), overlays `rp_o1_plate.png`,
`rp_o2_pad.png`, `rp_o3_g.png`, `rp_o4_c1.png` (4.5x).

**Result.** No connection changed (`tools/t.sh tla sameconn.py 26c1e5ec` and `.venv/bin/python tools/sameconn.py
26c1e5ec`: `connections identical`). Outlines corrected at five places (below). Full extraction 2,545 nets, 4,931
transistors, 0 errors, 0 warnings, as before; no uncertain item added or removed. Review round 13 (full, of the first bus
field): one finding, geometry only (the plate's north-west corner), fixed.

### The measure, and its controls

In a gap between two bus metals (9-23 px here) the clean shot is no witness (a dark bar, trap 2); the two metal shots
are. Controls, read with `rp.py`:

| | chip 2 metal shot | chip 1 metal shot | clean shot |
|---|---|---|---|
| a row certainly there (the through row y 3237-3255 in the gap x 3127-3133) | 150-173/117-130/58-59, an edge line (47-74) above and below | 143-174/65-84/39-44 | salmon where the gap is under 20 px |
| a gap certainly empty (x 3127-3133 at y 3195-3213; x 3169 at y 3400-3418; x 3258-3264 at y 3900-3918) | 139-167/111-144/77-90, no edge line across the last two (134-165) | 120-150/106-127/68-83 | green, red minus green -51 to -12 |

So poly in a gap is blue under 66 in chip 2 and green under about 104 in chip 1, between two edge lines; empty ground
is blue 77-90 and green 106-127 without them.

### Piece `rp`: the sixteen rows onto the pads of bus lines A-G (as drawn)

Bus metals: A x 3097-3119, B 3141-3163, C 3186-3206, D 3229-3249, E 3272-3294, F (`tl2`'s) 3317-3335, G 3360-3378.
`rp.py` over each row's last gap and `rc.py Y0 Y1 3040 3400` over each whole row:

| Row | Onto | Under | Last gap: chip 2 / chip 1 on the centre line | Reading |
|---|---|---|---|---|
| y 3066-3082 (`rcs_b1`) | B (3150,3067) | A1 | x 3127-3133: 147-170/112-130/48-62; 141-159/85-94 | poly; clean shot salmon to the pad |
| y 3278-3298 (`rcs_u3288`) | C (3192,3288) | A2, B1 | x 3169-3175: 132-152/104-114/51-53; 123-169/69-92 | poly |
| y 3320-3340 (`rcs_bd3330`) | D (3237,3328) | A2, B1 | open x 3169-3220: blue 40-56; green 69-95 | poly, 57 px in the open |
| y 3452-3470 (`rcs_bc3460`) | C (3192,3462) | A2, B1 | x 3169-3175: 129-161/95-120/39-50; 147-159/83-89 | poly |
| y 3580-3600 (`rcs_b1`'s node) | B (3150,3590) | A2 | x 3124-3133: 94-164/64-121/25-53; 83-127/53-72 | poly |
| y 3843-3862 (`rcs_e3`) | E (3283,3852) | B, C, D | x 3256-3262: 119-148/88-109/37-52; 125-145/75-80 (and the gaps x 3169-3181, x 3211-3223) | poly |
| y 3882-3902 (`rcs_bc3460`) | C (3192,3892) | B | x 3169-3175: 132-156/111-130/57-69; 117-132/70-94 | poly; the hole is y 3891-3905, 6 px south of the row's centre |
| y 3930-3950 (`rcs_e4`) | C (3197,3958) | B | open x 3169-3202: 128-163/94-122/43-61 | poly; enters the pad from the north-west |
| y 4145-4167 (g2, `clk_tl`) | B (3150,4160) | A3 | x 3124-3133: 107-164/82-129/40-63; 88-135/55-71 | poly |
| y 4535-4558 (`clk_tl`) | from B (3152,4548) to D (3239,4548) | C | x 3172-3181: 123-175/94-135/51-63; x 3211-3220: 105-160/77-124/37-57 | poly, **a plate** (below) |
| y 4929-4947 (`rcs_in1`) | G (3367,4939) | A-F | x 3343-3349: 136-161/101-123/50-57; 118-158/51-86 | poly |
| y 4970-4992 (`rcs_in2`) | B (3148,4976) | A | x 3124-3133: 106-157/76-118/31-51; 92-166/47-89 | poly |
| y 5147-5167 (`rcs_e3`) | E (3283,5152) | A-D | x 3256-3265: 116-165/83-124/37-61; 97-141/58-86 | poly |
| y 5230-5250 (`rcs_e4`) | C (3192,5237) | B | x 3169-3178: 126-155/88-119/42-53; 144-158/73-102 | poly; hole centre y 5243 |
| y 5318-5338 (`rcs_e4`) | C (3192,5329), from the west pad (2565,5329) | B | x 3169-3175: 113-140/93-112/51-61; 110-133/84-88 | poly; **drawn 6 px high** (below) |
| y 5576-5598 (`clk_tl`) | D (3240,5587) | C | x 3211-3220: 104-147/69-111/29-51; 114-140/64-80 | poly |

Under each metal on the way the clean shot is salmon without a break (`rc.py`: `S` runs, against `K`, pink, where a
metal has no row under it), and in every gap both metal shots class the row as poly. Each row ends on its pad: the
clean shot's hole (red minus green -23 to 2) is at the pad, and east of the pad the ground is open field.

- **In the wider gap between A2 and B1 (x 3119-3141, 22 px) the clean shot has a dark bar across four rows**
  (y 3320-3340, 3452-3470, 4929-4947, 5147-5167 read `g` at x 3124-3130: red minus green under 8), where both metal
  shots have the row (`#PPPP#`). Trap 2's bar; the metal shots decide.
- **`rcs_in1`'s row in the gap between E and F (x 3301-3313) is dark in chip 1's metal shot** (43-128/20-81) and in the
  clean shot (82-161/60-110), which is the same die; chip 2 has it orange between its two edge lines
  (146-157/107-117/51-53; `rp_z2_in1.png`). A blot on chip 1.
- The ten rows that reach a pad of line A, or of B where A has no piece, with no bus metal between (y 3103-3125,
  3148-3166, 3628-3648, 4101-4123, 4580-4600, 4709-4734, 4796-4817, 5055-5075, 5186-5208, 5400-5422) and the four
  through rows (y 3237-3255, 3538-3556, 3752-3770, 4230-4250) were looked at on the four overviews only: each outline
  sits on its row.

**The plate between pad B and pad D** (`rp_z1_link.png`, `mat.py metal r` and `acid1b r` over x 3126-3264,
y 4500-4576). `rp.py` found no top edge line at y 4535. Chip 2's metal shot has one outline: a top edge line at
y 4512-4516 from x 3144 to x 3252 (33-109), a bottom one at y 4560, the west edge at x 3138-3144 and the east at
x 3252-3258, with the two pads' rings inside it. The clean shot is salmon over it under B and C (183-236) and dark
red-brown where it is in the open east of C (x 3222-3252, y 4512-4524: 77-141; D's metal starts at the pad). So the
two pads and the link are one plate, x 3149-3254, y 4516-4562 (the west edge by review round 13: under B the clean
shot is pink at x 3141-3147 above the pad, and chip 2's line at x 3138-3144 is B's own edge there). Under C north of it (y 4500-4508) and south of it the
clean shot is pink: nothing arrives. West of it x 3132 is plain ground at every row (138-161) between the pad's edge
and the edge of the foot of `tl2`'s poly under bus line A: the field `tl2` found (its run 3), which keeps band 1 off
`clk_tl`. D's contact is at (3239,4548): bright centre x 3234-3246, hole x 3232-3244 (was drawn at (3228,4548)).

**The row y 5318-5338.** Its edge lines are at y 5316-5318 and y 5338-5340 in chip 2's metal shot at fourteen places
from x 2592 to x 3172 (a column of red through the row at each): drawn y 5312-5332. Its west pad is x 2550-2582,
y 5310-5346 with its bright centre at x 2560-2568, y 5324-5332 and the clean shot's hole at x 2564-2572, y 5324-5336;
the metal's arm onto it is y 5320-5338 (`rp_z3_pad.png`). Redrawn: the row at y 5318-5338, both pads' contacts at
y 5329, the arm at y 5329.

### Piece `rp`: the rows of the west bus and of the middle cluster's bus (as drawn)

`rc.py` over each row from 20 px west of its pad to the column; `rp.py` where a class was in doubt.

- **West bus** (thin metals x 2199, 2239, 2283, 2326, 2371, 2414, 2457, 2500; pads at the rows' west ends): the rows
  y 2759-2777, 2977-2995, 3103-3122, 3192-3212, 3234-3252, 3319-3343, 3364-3387, 3406-3430, 3451-3473, 3494-3515,
  5057-5075, 5187-5207, 5230-5250, 5400-5422, 5492-5508, 5576-5598 and 5622-5642. Each has the hole at its pad, poly in
  the gap between the pad and the next metal east (`P` in both chips) and salmon under each metal on the way; west of
  each pad the ground is field (pink under the next metal west, where there is one).
- **`rcs_c1`'s top pad**: centre and hole at x 2406-2421, y 2980-2992 (`px.py row 2986`, `col 2412`): the contact
  is at (2412,2986), was drawn at (2405,2985).
- **The long rows** y 2977-2995 (to bus line A's top pad), y 5318-5338, y 5400-5422, y 5492-5508 and y 5576-5598 are
  poly without a break from pad to pad under R1, thin W, R2, thin E and R3 (`rc.py` in two halves each).
- **Middle cluster** (bus pieces x 4148, 4192, 4233, 4277): the rows y 3364-3385, 3408-3428, 3842-3860, 3886-3905,
  3930-3950, 4102-4124 reach their pads. Two of them pass under a bus metal first: y 3408-3428 under the piece x 4148
  (gap x 4166-4172: 137-152/93-124/42-56; chip 1 168-184/96-101/51-55, orange at the class's limit; clean shot salmon
  220-224), y 3842-3860 under the piece x 4192 (gap x 4208-4217: `PP.P`, `PPPP`).

### R38: the bus pieces' ends, and the contacts on them (as drawn)

`tools/t.sh tla tl5_tracks.py v X 2600 5720` on each line (x 3108, 3152, 3196, 3239, 3283, 3368), `arm.py` at each of
the 34 pads.

| Line | Pieces (metal in at least one chip, both ends on a pad) | Holes in the clean shot on the piece |
|---|---|---|
| A | y 2983-3122, 3179-3772, 4111-4597, 4806-5204 | 2988, 3117; 3182, 3637, 3767; 4114, 4593; 4809, 5069, 5200 |
| B | y 3069-3597, 3807-4552, 4718-5420 | 3074, 3595; 3811, 4159, 4418 (`tl2`'s contact), 4549; 4723, 4983, 5416 |
| C | y 2723-3265 (from the metal along y 2728), 3458-3900, 3958-5684 (turns east) | 3291; 3464, 3898; 3963, 5243, 5330 |
| D | y 3331-4381, 4544-5591 | 3335, 4375 (`tl2`'s contact); 4549, 5590 |
| E | y 2723-5158 | 2727, 3854, 5156 |
| G | y 2766-4943 | 2771, 4940 |

- Every hole is a contact this file or `tl2` draws; no piece has another. Between two pieces of one line there are 56
  to 338 px without metal in either chip. No stretch of 20 px or more inside a piece fails in both chips (the rows
  crossing under give bars of 8-19 px, the longest at a pad's ring).
- **No side arm at any pad** (`arm.py`): on the three rows through each pad, 6 px apart, the only metal within 40 px is
  the pad's own centre (9-12 px), and the neighbouring lines 43 px off. The metal along y 5587 east of D's bottom pad
  starts at x 3281, beyond 36 px without metal in either chip (x 3245-3278): the step request's metal, which turns
  north on x 3283 (as drawn).
- **Bus line G lies at x 3361-3377** (`px.py row 3600` and `row 4500`: bright from x 3363 to x 3375 in both chips; the
  two-chip test passes all along x 3368 and fails all along x 3358): it was drawn centred on x 3363. Its bottom
  contact's hole is x 3361-3374, y 4930-4950 (`rp_z2_in1.png`). Redrawn at x 3369, the contact at (3367,4939).
- **The middle cluster's tracks** (`tl5_tracks.py v` on x 4192, 4233, 4148, 4277, 4409): x 4192 is two pieces
  (y 3416-3952 and y 4098-4748), x 4233 one (y 2852-3866), x 4148 two (to y 3338 and y 3374-3596, `r9m`'s split),
  `rcs_in1`'s metal x 4277 one, x 4409 one (y 4447-5560). Holes on them that this file does not draw: (4192,3508),
  (4192,4288), (4192,4419), (4148,3594), each a pad with a contact in `trace/tl3.txt` (`under.py`). No break, no other
  hole.
- **`clk_tl`'s thin metal x 2457, y 5573-7836** (the "six contact candidates at y 7041-7416 not looked at" of this
  file's comment): `tl5_tracks.py v 2457 5560 7850` has no stretch over 12 px without metal in both chips, and holes
  only at its two ends. The six places (y 7035, 7097, 7146, 7286, 7342, 7411) are where the metal passes over the
  diffusion bands and gate rows of `ur`'s cells: the clean shot under it is tan there (201-205/176-187/130-134 at
  y 7135-7147, red minus green 14-29, where a hole reads negative), the metal is 9-12 px wide at each as elsewhere
  (`arm.py`), and `rp_clk7.png` shows one straight line with no pad. No contact (trap 36).

### R29: the track pieces, the VCC boxes, the selector's gates (as drawn)

- **Track pieces** (`tl5_tracks.py v` on x 2199, 2239, 2283, 2326, 2414, 2457, 2499). This file's pieces: x 2199
  y 3373-5476, x 2239 y 3462-5608, x 2283 y 2724-3094 and y 3198-3482, x 2326 y 2764-3308 and y 3416-5553, x 2414
  between its pads (2412,2986) and (2414,5067): each continuous in at least one chip, a hole only at each drawn contact. The two breaks that
  `tools/tla_tracks.py` reported are `tl1`'s ground now: x 2457, y 4683-4869 is inside `tl1`'s one metal y 4012-5372
  (`rcs_x1`; chip 2 alone fails at y 4744-4771), and **x 2500, y 5196-5238 is the metal from `tl1`'s pad (2500,4894)
  down to this file's pad (2497,5238)**, drawn by `tl1` (y 4882-5232), which overlaps this file's metal (from y 5224):
  one net, `rcs_e4`, from `tl1`'s wide NOR to gate w3 and round to bus line C. Between `tl1`'s upper piece of x 2500
  (to y 4725) and that pad are 166 px without metal in either chip.
- **VCC boxes under R2** (`rp_r2_1.png` .. `rp_r2_4.png`): each of this file's eleven boxes (y 3072-3150, 3200-3258,
  3265-3320, 3400-3470 with two contacts, 3540-3612, 3849-3927, 4190-4262, 4588-4627, 4763-4802, 4990-5080,
  5193-5237) sits on a tan box of the clean shot with a contact ring in the metal shot. Where a box of this file and
  one of `tl1` share a tan area (y 3802-3927, 4190-4338, 4525-4648) the two files' boxes overlap and both are VCC: the
  three-contact box that `tl1` found is y 4188-4338, with this file's contact and `tl1`'s two. Not redrawn.
- **The selector's four gates in the gap between R1 and thin W** (R29's third point; `rp.py` over x 2661-2685 on each
  gate and on the bands between): on the gate rows chip 2's blue is 43-66 and chip 1's green 78-111 (gate 1 is dark there at
  x 2664-2670), on the bands between them 73-84 and 112-133. Poly through the gap on all four, with an edge line above and below; run 8 read
  the diffusion there. The inverter's gate y 3234-3252 ends at x 2670 with plain ground east of it (122-142/110-141/
  69-80 at x 2676-2682), the top unit's gate y 3103-3122 ends under W: as drawn.

### Seen in passing

- **A halo in the clean shot under the thin metal x 2283 at y 2775-2815** (`rp_z4_2283.png`; `px.py col 2283`,
  `row 2795`): green for 41 px under the metal (135-145/171-177/78-85) with a yellow and then a pink ring round it, an
  ellipse 40 px wide. Both metal shots have the metal there as everywhere (chip 2 172-223, chip 1 167-215, 9-12 px
  wide, no ring, no widening) and the chip-2 stripped shot has the metal's ghost over field (151-164/116-135). An
  artefact of chip 1's stripping, not a contact. It is north of this file's region, on the metal of `rcs_u3288`.

### Ports of run 11

The wires of the first bus field and the west bus that leave this file, added to `ports.d/tla.txt` (each is picked up
by the named piece of another file, which overlaps it):

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `rc_l3` | P | (3400, 3237-3255) | in | through row across the bus, from `tl2`'s piece; gate of `rcs_u3288`'s NOR |
| `rcs_x1` | P | (3400, 3538-3556) | in | through row, from `tl2`'s piece; gate of `rcs_b1` |
| `rcs_x1` | P | (3400, 4230-4250) | in | through row, from `tl2`'s piece; gate g3 of `rcs_n4200`'s unit |
| `rcs_a2` | P | (3400, 3752-3770) | in | row from `tl2`'s piece onto bus line A's piece A2 |
| `rcs_c1` | P | (2330, 2977-2995) | out | `rcs_c1`'s row west of its pad (2412,2986); `tl1` draws it on |
| `rcs_e3` | M | (4330, 2718-2738) | in | the metal east of the pad (4270,2725); `tl4`'s metal carries on |
| `rcs_bd3330` | M | (3239, 4390) | in | south end of bus line D's upper piece; `tl2` draws its contact (3237,4376) |
| `amr_eq_r3` | P | (2300, 5622-5642) | in | the row east of the pad (2239,5632); `amrw` draws it on |
| `c4l3_co` | M | (2871, 5975) | in | south end of the metal from the pad (2870,5502); `tl2`'s metal carries on |
| `tla_w3417` | P | (4520, 4452-4470) | out | the selector's output east of the pad (4410,4460); `tl4`'s row carries on |

### Ambiguities of run 11

1. **The clean shot's dark bar in the gap between A2 and B1** across four rows (above): read as trap 2's artefact on
   the two metal shots. If a row were cut there, `rcs_bd3330`, the row y 3452-3470, `rcs_in1` or `rcs_e3` would lose
   its bus piece.
2. **`rcs_in1`'s row in the gap between E and F**: dark in both of chip 1's shots, an ordinary row in chip 2's metal
   shot. Read as a blot on chip 1.
3. **The halo under the thin metal x 2283 at y 2775-2815** (above): read as an artefact. A contact there would need
   something under the metal to land on; nothing is drawn or seen there in chip 2.
4. The ten direct rows and the four through rows were read on overviews at 1.9x only, not measured.

### Not done after run 11

- **R32(a) is done for this file; R38 for the bus pieces, the tracks x 4192 and x 4233 and `clk_tl`'s thin metal; R29
  for the track pieces, this file's VCC boxes and the selector's gates.** With runs 2-10 that leaves, of the re-read
  items that name this file: R39 (every poly stub drawn "not followed" or "seen going on" that ends under or beside a
  rail; the pass transistors whose far side rests on a `?B`), R33 (what this file took from `tools/railprof.py`
  alone), R19 (open areas called field from a green colour) and R11 (`tools/padjoin.py`'s cases in this file).
- Thin W south of y 5640 to its pad at about (2695,6410): as after run 10.
- The two items "seen in passing" of run 8, and the rest of this file's Not done list, are unchanged.

## Run 12 (2026-11-28): the last re-read items that name this file (R39, R11, R19, R33), and the two boxes without a poly

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 21:48 +0000. One piece, `st`: what was left of the re-read
list for this file after run 11. R39: every poly stub drawn "not followed" or "seen going on" that ends under or beside
a rail, and the pass transistors on a `?B`. R11: the contacts that two metal items of the trace reach
(`tools/padjoin.py`). R19: open areas called field from a green colour. R33: what was taken from a rail profile alone.
Scratch: `cache/scratch/tla/survey.md` ("RUN 12"), `draft-st.txt`; scratch tools `stub.py` (every end of a poly item of
this file that no drawn poly continues, with class strings of the three shots from 9 px inside the end to 45 px beyond
it), `tee2.py` (the flanks of this file's long rows), `od.py` (open areas that read as diffusion or poly in the chip-2
stripped shot and that no file draws), `under.py` (as before). Images `st_v1.png` .. `st_v4.png` (2x, the clean shot
with every package's trace outlined, x 2530-3080, y 2940-5640), `st_v5.png` .. `st_v7.png` (2.5x, the same for the
driver of `clk_tl` and this file's units in the middle cluster), `st_boxA.png`, `st_boxC.png` (6x, four shots),
`st_pad5238.png`, `st_pad7907.png` (5x, both metal shots), `st_mrail_s.png`, `st_mrail_n.png` (2x), `st_od_a.png`,
`st_od_b.png`, `st_tee6748.png` (4x), overlays `st_o12.png`, `st_o3_in2.png`, `st_o45.png` (6x), `st_o6_diag.png` (3x).

**Result.** No connection changed (`tools/t.sh tla sameconn.py 2417026a` and `.venv/bin/python tools/sameconn.py
2417026a`: `connections identical`). Two buried-contact boxes drawn (two `B`, two `P`: no transistor, no net, no name
added); outlines corrected at five places (below); nine comments of the trace file brought up to date. Full extraction
2,545 nets, 4,931 transistors, 0 errors, 0 warnings, as before; no uncertain item added or removed. Review round 14 (full, of this piece): no findings.

### R39: nothing undrawn along the rails, no poly beyond a drawn end

- **Views with every package's trace outlined** (the item's method): four of the first cluster at 2x (R1, thin W, R2,
  thin E, R3 and the columns on both sides, y 2940-5640), one of the driver of `clk_tl` (x 2440-2870, y 7820-8020), two
  of this file's units in the middle cluster (x 3800-4300, y 3290-3460 and y 3810-4190). Everything visible in them
  has an outline, of this file or of `tl1`, `tl2`, `tl3`. (At the driver of `clk_tl` a thin metal x ~2685-2710 runs
  north-south between the two rails with no outline: it is `larr`'s ground, the left column beside the upper rows.)
- **Every end of a poly item** (`stub.py`; 202 ends of the 101 items at least 1.5 times longer than wide): 102 are
  continued by drawn poly, 32 end on a contact or a box, 53 end just past a diffusion (gate ends), 15 are free ends
  (plates' bottoms, corners of the west bus's U, the stub of `rcs_b1`, band 1's east end). Beyond each of the 100
  ends that nothing continues, the three shots were classed for 45 px (poly under metal by the clean shot's salmon;
  poly in the open by chip 2's blue under 66 and chip 1's green under 96, the classes of run 11). Eight were flagged
  and measured (`tools/px.py row`):

  | End | What lies beyond | Reading |
  |---|---|---|
  | row y 3452-3470 (`rcs_bc3460`), west end x 3012 | the rail's edge line, then under R3 pink and the olive stripe (166-204/119-150/113-129 at y 3452-3458, x 2978-3006) as far as the cap of `rcs_b1`'s stub (salmon, x 2950-2968), with the cap's edge line at x 2970-2974 | ends at the rail; **the row does not reach the stub's cap** (36 px of field under the rail between them) |
  | row y 3886-3905, middle cluster, west end x 4050 | the VSS box under the rail with its contact (tan 196-202/158-168/137-144; chip 2 dark in the hole) | ends at the box's edge (run 2) |
  | row y 3930-3950 (`rcs_e4`), east end | its own pad | as drawn |
  | `rcs_n4200`'s plate, north end y 4155 | `tl2`'s uncertain tie of the load above (y 4106-4141), then 14 px of field | as drawn |
  | band 1's row y 4535-4558, west end x 3018 | 6 px of poly to the rail's edge line, pink under R3 | ends at the rail |
  | **row y 4796-4817 (gate `in3` of `rcs_cond_n`), west end x 3028** | poly x 3013-3022 west of the column's edge line (x 3025-3028), then the rail's edge line (`px.py row 4806 2998 3036 3 metal,metal1`: 120-169/76-117/42-57; chip 1 green 34-90) | **redrawn to x 3012** (it lay 16 px short of the rail, like no other row of the column; poly over field, same nets) |
  | **gate `in2`'s band y 5001-5020, east end x 3012** | poly x 3012-3024 at y 4997 and y 5010 in both metal shots (127-163/89-122/43-63; chip 1 87-174/54-100): the piece that joins the row y 4970-4992 to the band | **the piece redrawn x 3000-3025** (was x 3000-3012, on the rail's edge line; run 4 had seen "a curved band"); it lies on field, 10 px above the node's way east |
  | gate w3's row y 5230-5250, east end x 2598 | R1's edge line; pink and the olive stripe under R1 (run 3) | ends at the rail |

- **The flanks of the long rows** (`tee2.py`: 8 px outside each long edge of the 42 rectangle polys of 120 px or more,
  25 px in from each end; a hit is 9 px of salmon in the clean shot or of orange in both metal shots where no file
  draws poly): four hits, each the diffusion of a gate under metal, which reads salmon by that rule (tan,
  206/170/134): south of the rail gates' rows y 3103-3122, y 3234-3252, y 5057-5075 under R1 and south of gate g3's row
  y 4230-4250 under the signal metal of `rcs_n4200`'s stack. `tools/eof_teeall.py trace/tla.txt` (the 17 path
  segments, which are `rcs_e4`'s chase outside this region): two hits, one looked at (`st_tee6748.png`: the gap
  between `rcs_e4`'s poly column x 6721-6741 and its neighbour x 6765-6785 under two metals, both columns' edge lines
  unbroken: no branch), the other the gate's own channel at (7317,15435), which `eof` draws. A weak aid here
  (`tools/eof_tee.py` does not find the corner piece of gate `in2`, 12 px wide): the views are the evidence.
- **No pass transistor on a `?B` is left in this file**: the one there was (band 1 of `rcs_cond`'s unit) is a pull-down
  since `tl2`'s run 4 (AMB-009), and the file has no `?B`; its one uncertain poly is the foot of `rcs_b1`'s stub
  (run 5).
- **The stubs named in the trace file's comments**, each now said there: `rcs_cond_inv`'s poly under R3 (the plate of
  the load `tl2` drew: the case R39 was written for), `rcs_in1`'s, `rcs_e3`'s, `rcs_a2`'s, `c4l3_co`'s, `amr_eq_r3`'s
  and `clk_tl`'s ways on (ports, or drawn since), the six "contact candidates" on `clk_tl`'s thin metal (run 11).

### The two boxes without a poly (traced; each a buried contact whose poly goes nowhere)

Both have been in this file's Not done list since 2026-11-17 ("a concentric box to which no poly comes"); `tl3` found
that the mirror image of the east one carries a poly on to a metal pad in its unit (AMB-030).

- **East column, on `rcs_u3425`'s node: box x 3046-3066, y 3411-3431, with a poly tab east of it that ends at
  x ~3082** (`st_boxC.png`, `st_o12.png`; `px.py row 3422 3030 3100 3` and `col 3076 3390 3452 3` in four shots, `col
  3055 3396 3452 3`). Both metal shots: the box's outline at x 3036-3045 and x 3063-3072 (10-12 px), a plain centre
  x 3048-3060, y 3417-3426 (chip 2 145-155/126-135; chip 1 red equal to green, 132-152/121-132: poly on bare silicon,
  trap 24), and east of the outline **poly x 3073-3080, y 3411-3426** (chip 2 146-159/97-120/50-71, chip 1
  147-161/74-100), closed by an outline north (y 3402-3408), south (y 3429-3432) and east (x 3081-3084). Beyond: plain
  ground (150-165/131-148/82-91) on all three sides, and under bus line A (x 3099-3117) the clean shot is pink
  (183-196/117-125/119-131). The tab joins the node to nothing. Drawn `B 3046,3411:3066,3431`,
  `P 3048,3413:3082,3429`.
- **West column, on the top unit's node west of R1: box x 2549-2568, y 3066-3086, nothing leaves it** (`st_boxA.png`,
  `st_o12.png`; `px.py row 3077 2522 2606 3`, `col 2542 3040 3105 3`, `col 2558 3050 3104 3` in the two metal shots
  and the chip-2 stripped shot). Plain centre x 2552-2566, y 3071-3080 (chip 2 138-161/116-141; chip 1 red equal to
  green) in a heavy outline (x 2546-2551, x 2567-2576; y 3065-3068, y 3083-3089). North (y 3040-3052), west
  (x 2522-2531) and south (y 3092-3098, the node's strip above the gate row) are plain; east is the node's own part
  toward the rail. No tab is resolved: the box's west outline and the part's are one dark band x 2534-2549 with no
  orange in it (a column down x 2542 is dark from y 3055 to y 3088). **The clean shot is displaced here** (its bright
  centre at x 2567-2576, 12 px east of the box in the three other shots: trap 28) and is not used. Drawn
  `B 2549,3066:2568,3086`, `P 2551,3068:2566,3084` (the cap only).
- The node's part west of R1 has its north-east corner cut off: its outline steps down from y 3058 at x ~2580 to
  y 3082 at x ~2595 (`px.py col 2594 3050 3104 3`: ground to y 3074, edge line y 3080-3083, the part y 3086-3095).
  Redrawn as two rectangles (was one, x 2538-2602, y 3058-3098).
- The third box of the old list, "west of the rail below the gate (2545-2598, 3128-3150)", is the top unit's pull-down
  west of R1, drawn since review round 1 (`D 2550,3098:2602,3148`).

### R11: the two contacts that two metal items reach (joined, as drawn)

`.venv/bin/python tools/padjoin.py --file tla` (every trace file loaded) lists two.

- **(2497,5238), the pad of gate w3's row**: `tl1`'s metal x 2500 from its pad (2500,4894) and this file's metal round
  to bus line C. `st_pad5238.png` (5x, both metal shots): one metal x 2494-2506 through the pad, bright on both sides
  of the ring; the dark stretch north of the centre is y 5218-5236 (18 px) and south of it y 5246-5263 (17 px)
  (`tools/t.sh tla tl5_tracks.py v 2500 5150 5300`; `px.py row 5190 / 5205 / 5215 / 5222 2476 2526 3`). Chip 2 has a
  dark spot on the metal's east half at y 5215 (54-99 at x 2500-2509); chip 1 is bright there (184-202). Joined.
- **(2500,7907), the input pad of `clk_tl`'s driver on `ck_out`'s trunk**: the arm from the west and the trunk south.
  The test along the arm as it was drawn (`tl5_tracks.py h 7907 2380 2500`) gave 30 px without metal in either chip
  west of the pad, which is trap 16's sign of a metal that stops short. It ran along the arm's north edge: **the arm's
  centre line is y 7912** (`px.py col 2420 / 2470 7895 7928 3`: bright y 7907-7919 in both chips). On y 7912 the dark
  stretch is x 2481-2495 (14 px; `tl5_tracks.py h 7912 2376 2500`, `px.py row 7912 2444 2516 3`), against 12 px for
  the trunk's side (y 7917-7929, `px.py col 2500 7890 7950 3`): a ring on each side, no bare ground. Joined
  (`st_pad7907.png`). Redrawn: the arm on y 7912 (was y 7907), the contact at (2500,7910).

### R19: no large open diffusion is undrawn

`.venv/bin/python tools/opendiff.py 2440 2940 5060 5640` lists 49 groups, each 150-630 px2 and none drawn as
diffusion: the gaps between bus metals and between rows (trap 3). **It is blind here**: it does not list the one large
open diffusion this file has, the VSS section of the east column (x 3030-3063, y 3478-3530), whose clean-shot colour
(131-156/128-158) fails the tool's green test in two of three samples (`px.py pt 3046,3490 3046,3505 3050,3520`). The
chip-2 stripped shot separates the two here (the diffusion 164-165/140-141, red minus green 24; open field at six
places 139-160/130-148, red minus green 2-11), so `od.py` uses that alone: red minus green of 16 or more and red of
145 or more (the dark strips beside edge lines read 20-30 too, at red 95-133), not within 8 px of metal (chip 2's
metal test), not within 4 px of a poly, diffusion or contact item of any file, at least 11 px across. Control: the
rule holds on 98% of the known diffusion and on 0-1% of three field pockets. Over this file's whole region:

- x 2440-3420 (the first cluster, the west bus and the first bus field): **no group** of 150 px2 or more.
- x 3420-5060: four groups of 12-20 px, at (4127-4139, 4036-4051), (4273-4293, 4213-4228), (3563-3576, 4469-4487)
  and (4062-4075, 5605-5619): each is plain ground in three shots at 4x (`st_od_a.png`, `st_od_b.png`): beside a pad,
  in the inner corner of a metal, between a thin metal and a box, between a metal and a pad.

Its limits: nothing under metal, nothing narrower than 11 px (a diffusion wire in the open is not found this way).

### R33: the middle cluster's rails (as drawn)

Neither this file's notes nor its trace cite `tools/railprof.py`. What rested on a profile or an overview alone were
the extents of the middle cluster's two rails. **The VSS rail (x 3992-4042) ends at y ~5300 as drawn**, just below its
last contact (4022,5278): no metal in either chip from y 5263 on (`tools/t.sh tla tl5_tracks.py v 4017 5150 5700 --half
10`), open ground in the clean shot from y 5300 (`st_mrail_s.png`); north of y 3050 `tl3` draws it on. **The VCC rail
(x 3824-3868) runs on at both ends** and `tl3` draws those pieces (y 2922-3044 to its top end; y 5490-5660 and
y 5655-6157 over the foot's rows; `st_mrail_n.png`, `st_mrail_s.png`): rows only cross under the stretch south of this
file's piece, no unit.

### Other outlines corrected

- `rcs_e4`'s diagonal south of its pad (6730,8580), which `busl` (run 17) found 16 px west of its metal: the metal's
  centre is at x 6722 at y 8680 and x 6573 at y 8830 (x + y = 15402-15403; `px.py row 8680 / 8830 metal`), its corners
  at (6732,8671) and (6559,8844) (`px.py row 8660 / 8856`). Redrawn `6732,8671 6559,8844` (was `6732,8655 6560,8828`);
  same ends (`st_o6_diag.png`).

### Ports of run 12

None added or changed (`ports.d/tla.txt` as after run 11).

### Ambiguities of run 12

1. **The east box's tab is read as ending at x ~3082** from the closed outline in both metal shots and the pink under
   bus line A. The clean shot shows the same loop with a green band and a red spot inside it (not classed). If the tab
   went on under bus line A it would meet no pad there: piece A2's contacts are at y 3182, 3637 and 3767 (run 11).
2. **The west box is drawn as a buried contact with a cap** by its likeness to the east one (heavy outline, plain
   centre with chip 1's red equal to green); a poly on it is not seen as such. It joins nothing either way.
3. **The pad (2497,5238)**: chip 2's dark spot on the metal at y 5215 (15 px short of the ring) is read as a blemish on
   chip 1's evidence.
4. `od.py` and `stub.py` are aids with stated limits; "nothing undrawn" holds for the open ground of the whole region
   at 11 px or more, for the views named above, and for the ends and flanks of this file's own polys.

### Not done after run 12

- **The re-read items that name this file are all worked through** (R23, R29, R30, R32, R38, R40, R41, R42 in runs
  2-11; R39, R11, R19, R33 in this run).
- **Thin W south of y 5640 to its pad at about (2695,6410)** (`tl1`'s strip; in no package's trace): until it is
  drawn, what `sl_l3` drives is not known. The master list's row for this file names "thin metal W's contacts
  and end": the next piece.
- Geometry only, seen in passing in runs 5-8 and not drawn: the arm of `rcs_b1`'s plate (drawn y 3531-3553, lies at
  y ~3531-3547); node N's outline (run 5); thin metal E is drawn 20 wide and is about 14; the standard tabs are drawn
  y YT to YT+22 and lie at about YT+5 to YT+20; `rcs_u3425`'s column under E (drawn x 2900-2940, tan x 2899-2929);
  the top unit's strip under W may be 11 px tall; the inverter's strip under its plate is y 3203-3226 (drawn
  y 3200-3228).
- How rail R2 (VCC, top end y 3018) is fed: it runs on south (`tl1` draws it to y 6350); not followed further.

## Run 13 (2026-11-28): thin metal W's south end (it is `sl_l3`), and the wire `tla` called w3376's (it is `c4l3_co`)

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-28 22:36 +0000. Two pieces, both follow tasks of wires of this
file that leave it south into the strip between the top-left logic and the left array (`tl1`'s and `tl2`'s strips to
y 6350, then the 200 px north of `ur`'s rows; nobody claims there): `ws`, thin metal W from this file's edge (y 5640)
to its end, and `w33`, `c4l3_co` from the end of `tl2`'s piece (y 6350) to its end. Wiring only: pads, poly rows,
thin metals. Scratch: `cache/scratch/tla/survey.md` ("RUN 13"), `draft-ws.txt`, `draft-w33.txt`; scratch tools `row.py
YC HALF XA XB` (a poly row along x: a class per shot, and every x where no shot, or only one, says poly), `wm.py`,
`mat.py`, `rp.py`, `under.py` (as before). Images: `ws_v1.png` (1.25x, metal and clean shot, every package's trace
outlined, x 2600-3620, y 6330-6545), `ws_v2.png`, `ws_v3.png` (2.5x, three shots, the row), `ws_pad.png` (5x, four
shots), `ws_col_a.png`, `ws_col_b.png` (2.6x, W's column in three shots), `w33_v1.png`, `w33_v2.png` (2.2x, 3x),
`w33_padA.png`, `w33_padB.png`, `w33_padC.png` (5x, four shots); overlays `ws_o1.png` .. `ws_o4.png`, `w33_o1.png`
(3.3x), `w33_o2.png` (6x).

**Result.** Two connections changed, as intended (`tools/t.sh tla sameconn.py e1d5b99b` and `.venv/bin/python
tools/sameconn.py e1d5b99b`: the two joins and what follows from them, nothing else): **thin metal W is `sl_l3`, the
L3 line of the 5-bit (scan line) counter, so `sl_l3` = NOT `rcs_u3288`, through W's uncertain stretches only**; and
**The wire `tla` called w3376, the selector's first data input, is `c4l3_co`, the carry out of the 4-bit counter's top bit, with no
uncertain item on the wire**. Twenty-two new items (nine metal, four of them `?M`; seven poly; three contacts; labels):
no transistor. Full extraction 2,543 nets (two fewer), 4,931 transistors, 0 errors, 0 warnings; 1,257 uncertain items
(was 1,253); `tools/unsure.py`: 119 nets joined only through uncertain items, as before (the entry of the inverter's output label (u3288_n) is
`sl_l3`'s now, in five pieces); `tools/unsure.py --equations`: 1,004 of 1,464 firm (was 1,005: the inverter's own
equation is unchanged and has no uncertain item, but it carries the name `sl_l3` now, which reaches it only through
W's `?M`, so the tool lists `sl_l3` = NOT `rcs_u3288` as depending; `tla_w3417` = NOT((`amr_eq_r3` AND `tla_w3505`) OR
(`c4l3_co` AND `r3_hi_zero`)) is firm). Review round 15 (full, of both pieces): no findings.

### Piece `ws`: thin W from y 5640 to its pad

- **One line, no pad, no arm** (`wm.py 5640 6392 0`; `ws_col_a.png`, `ws_col_b.png`): the bright run at W is never wider
  than 15 px in chip 2's metal shot and 13 px in chip 1's; at x 2681 and x 2712 neither metal shot is metal-bright for
  6 px anywhere.
- **Four places where neither metal shot shows it** (`tools/t.sh tla tl3_thin.py 2686 2708 5630 6460 --thr 176 --min
  8`; `under.py 2670 5640 2725 6480`). Under W here lies `tl1`'s third copy of `tl1_ua` / `tl1_ub`, 1,345 px south of
  the master, and the four places are those of the master (run 10's table):

  | `?M` | dark in both metal shots | under W (all `tl1`'s) |
  |---|---|---|
  | y 5690-5736 | y 5692-5708, y 5714-5734 | the inverter's box (2688-2720, 5695-5719) and its column |
  | y 5842-5883 | y 5844-5857, y 5867-5881 | `tl1_ua`'s tie box (2681-2709, 5844-5865) |
  | y 5951-5995 | y 5953-5976, y 5978-5993 | `tl1_ub`'s tie box (2672-2696, 5965-5995): the third copy of `tl1`'s undecided place |
  | y 6080-6128 | y 6082-6097, y 6105-6126 | the third pull-down's band (y 6089-6111) and the VSS strip |

  At the third (`wm.py 5943 6003 3`) the picture is the master's (run 10): no bright metal from y 5955 to y 5993 in
  either chip, the clean shot under W's centre tan (122-191/95-162, red minus green 19-44) with no grey-green patch.
- **The other dark stretches are bars of 8-10 px** (y 5640, 5783, 5824, 5897, 6138, and six at the edges of the three
  poly rows y 6186-6289): firm, by trap 27's measure. Three more are dark in one chip only (chip 2 y 6050-6059 and
  y 6190-6198; chip 1 y 6070-6081).
- A dark spot of about 10 px in the clean shot beside W at (2692,6205) (77/58/62; `px.py pt`) lies on the field between
  two rows; both metal shots have W at its width there. Dirt.

### Piece `ws`: the pad (2697,6413)

`ws_pad.png` (5x, four shots); `tools/t.sh tla px.py col 2697 6340 6480 4 metal,metal1,acid1b,acid`.

- W is bright to y 6388. Ring x 2680-2715, y 6392-6432; a full-bright centre (2693-2700, 6410-6418) in both metal
  shots (185-194/165-189 chip 2, 170-187/158-179 chip 1); the clean shot a salmon box x 2683-2716, y 6400-6425 with a
  green hole at its centre (130-158/150-163/75-95, red minus green -5 to -20). A contact.
- **W arrives from the north only, and no metal leaves the pad.** West: plain ground to R1. South: 12 px of plain
  ground, y 6433-6443, in all four shots (chip 2 111-127/110-120, chip 1 red equal to green, clean shot green
  117-124/141-161), then `ur`'s row y 6447-6465 (the slave clock `lc_ck_s`), which turns south at its west end. The
  pad and that row are two polys.
- **The pad's poly leaves east**: the row y 6403-6421.

### Piece `ws`: the row y 6403-6421 from the pad to `ur`'s piece

`ur` draws `P 3560,6400:3760,6420`, "comes from the west", onto the pad (3757,6410) at the top of `sl_l3`'s metal; the
master list's rows for `ur` have "the poly from the west of the pad (3757,6410), not followed" as `sl_l3`'s source.
The row was read from W's pad to x 3745 (`rp.py 6401 6420 2712 3572 10`; `row.py 6412 3 2712 3745`, with the field
strip y 6433 and `ur`'s row y 6456 as controls; `ws_v2.png`, `ws_v3.png`):

| x | above the row | the row |
|---|---|---|
| 2716-2780 | nothing | open poly: orange in both metal shots (154-170/111-125/57-68; chip 1 130-158/72-89), edge lines above and below |
| 2780-3138 | VCC metal: R2's foot (x 2780-2835) and a horizontal metal y ~6411-6463 from it east to x 3138, where it turns south into `ur`'s VCC rail x 3110 | the metal's north edge lies on the row, so both metal shots are dark on its centre (58-94) and bright on its south half (y 6414-6420); **the clean shot has the row salmon without a break** (y 6405-6418; red 207-228 and red minus green 39-62 for nine tenths of the samples; pink field, 157-178/111-145, between it and `ur`'s row); the chip-2 stripped shot a pale band between its two edge lines |
| 3140-3166 | nothing | open poly |
| 3166-3182 | a thin vertical metal (piece `w33`, below) | salmon; the metal keeps its width (bright x 3171-3180 on the row as beside it), dark bars of 9 and 12 px at the row's two edges; no pad, no hole (a dark speck at (3178,6412) in the clean shot: red minus green 20, red 104; a hole reads 133/153) |
| 3182-3255 | nothing | open poly |
| 3255-3308 | the VSS rail from R3's foot (`tl2`) to `ur`'s rail x 3274 | salmon (207-223 red, red minus green 40-63) |
| 3310-3745 | nothing | open poly, orange in three shots |

- **No break**: the only places where no shot says poly are 3 px at x 3189-3191 and 2 px at x 3312-3313, the edge
  lines of the thin metal and of the rail; `ur`'s row has the same two; the field strip reads field in every shot.
- **No contact under the VCC metal** (trap 13: 360 px of a supply metal lying on the row): a scan of the clean shot on
  the row's inner band (y 6407-6416, every x from 2786 to 3134) finds no column with three samples that are not salmon
  (red minus green under 25, or red under 170); the same on `ur`'s row. Neither metal shot has a ring on the metal.
- **No step**: two rows (this one and `ur`'s y 6447-6465) enter under the metal at x 2780 and leave it at x 3138 at
  the same y, and the clean shot shows both straight between (trap 10).

Drawn `P 2706,6403:3566,6421`, labelled `sl_l3`, overlapping `ur`'s piece by 6 px. `ur`'s pad (3757,6410) has its
contact (clean shot 135/146/78; metal 194/186 and 159/144).

### What piece `ws` says, and what it rests on

**`sl_l3` = NOT `rcs_u3288`** (the inverter's output label, u3288_n, is aliased onto it; the name of the counter's line is the canonical one, so
`ur`'s equations keep their names). With the gates as extracted: `rcs_u3288` = NOR(`rcs_bd3330`, `rc_l3`), where
`rcs_bd3330` = NOT((`clk_tl` AND `rcs_cond_inv`) OR `rcs_n4200`) is one side of the latch of the step condition
(`tl2`) and `rc_l3` = NOT `tl4_w3113`. So the scan line counter's L3 line, which loads every bit's master with 0
while it is high (`ur`, marked), is `rcs_bd3330` OR NOT `tl4_w3113`. Traced: the wire. Believed: that this is what
restarts the scan line count when the row counter steps.

It rests on: (1) W being one metal from its contact (2738,3027) to this pad, which is not seen at nineteen places
(`?M`: fifteen of runs 8-10 and the four above; AMB-032's and AMB-033's question); (2) `ur`'s reading that the metal
from the pad (3757,6410) is the 5-bit counter's L3 line. That metal was drawn at survey zoom and re-read item R44
names it (its step west is at y ~6665-6700, not at y 6560 as drawn). Looked at here only as far as: on x 3757 from the
pad to y ~6650 (`tools/t.sh tla tl5_tracks.py v 3757 6380 6575`: metal between the pad's ring and the rows' bars;
`px.py row` at y 6600, 6650: bright x 3750-3762), at x 3738-3742 at y 6800, 7300, 8400, and across to x 3780 at
y 8545. Inside the rows the two-chip test does not see these thin metals (the control, `c4l_l3` at x 3781, reads "no
metal" for the same stretches), so the line was not followed through the 4-bit rows.

### Piece `w33`: `c4l3_co` from y 6350 to the 4-bit counter

`tl2` draws this file's thin metal x 2865-2877 on south to y 6350 ("thin metal on south", direction not known).

- **Pad A (2870,6370)** (`w33_padA.png`; `px.py col 2871 6326 6398 4`, `px.py row 6367 2838 2906 4`): the metal is
  bright to y 6346; ring x 2853-2890, y 6350-6390; a full-bright centre (2866-2874, 6366-6374) in both metal shots; a
  green hole in the clean shot's box (153-169/164-179). West and south plain ground (13 px of field between the ring
  and the row `sl_l3`). The pad's poly leaves east.
- **The row y 6360-6378 from pad A to pad B**, 265 px in the open, no metal over it (`row.py 6367 3 2884 3160`: poly in
  at least two shots at every x from 2892; the field strip y 6388 reads field; `px.py col 2950 / 3100 6346 6392 3`:
  orange y 6364-6376 between edge lines).
- **Pad B (3173,6368)** (`w33_padB.png`): ring x 3155-3195, y 6348-6388, bright centre in both metal shots, the clean
  shot's box with a green centre (`tl5_tracks.py v 3171 6350 6530`: red minus green -13 over 19 px at y 6370). The row
  arrives from the west; the metal leaves south; plain ground north and east.
- **The thin metal x 3168-3182 from pad B to pad C** (`tools/t.sh tla tl5_tracks.py v 3171 6350 6530`): no metal in
  either chip only at the two rings (y 6375-6391, y 6520-6529) and for 8-12 px at the edges of the three rows it
  crosses (y 6397-6405, 6419-6430, 6441-6450, 6464-6474, 6484-6492, 6505-6515); no hole in the clean shot between the
  pads. It passes over `sl_l3`'s row and `ur`'s two clock rows without a contact (bright x 3169-3181 at y 6450 in both
  chips, the same on the rows).
- **Pad C (3175,6542)** (`w33_padC.png`; `mat.py acid1b rg`, `metal r`, `metal1 r` over x 3150-3198, y 6530-6662):
  ring x 3157-3197, y 6522-6560; bright centre (3170-3178, 6538-6546) in both chips (chip 2 165-207, chip 1 to 231); green hole
  there in the clean shot (red minus green -4 to -27). The metal arrives from the north.
- **The neck: pad C's poly goes on south, x 3169-3187, y 6560-6580, onto the H1 end blob of `ur`'s top counter row**
  (`mra_chain`, tag `c4l3`: `P 3153,6569:3191,6606`, on the row `c4l3_co`; in the other rows "the chain poly of the row
  above lands here"). Both metal shots: orange between two dark lines (chip 2 122-168/104-133/48-68 at x 3174-3182,
  y 6565-6571, against plain ground 160-173/133-141/83-90 at x 3200 and x 3158; chip 1 130-144/79-84/39-44); the dark
  lines are the ring's (y 6554-6562) and the end of the next metal (y 6577-6580). Clean shot: a salmon neck
  (207-225/147-168, blue under green) between green flanks at x 3158-3166 and x 3186-3190, one piece with the box
  above and the blob below. Chip-2 stripped shot: a dark band y 6561-6576 across the neck (55-136), which is what the
  ring of a pad leaves on a poly that goes on (controls: 13 px at pad A's east side, 12 px at W's pad's east side, where
  the rows certainly leave).
- **No metal on the neck, and the metal that begins below it is not this wire's.** From y 6549 to y 6585 neither chip
  has metal on x 3174 (37 px; a ring is 10-17), and the neck's colour is poly's, not dim metal's (blue 48-59; trap 16).
  A second thin metal begins on the blob at y ~6584 (bright x 3170-3178, y 6586-6602 in both chips) and runs south
  (`tools/t.sh tla follow.py 3174 6594 S`: to y 6816). The clean shot has no hole under it on the blob (red minus green
  32-66 over x 3166-3182, y 6586-6602). It is the chain column's strip: `mra` has the same over its top rows' blobs
  ("separate strip over r0's H1 blob and H2", `hsw3_mt`; "no contact to it is visible anywhere except in row r3").
  `ur` does not draw its strips; not drawn here either.

Drawn: `M 2871,6345 y6374`, pads A, B, C with their contacts, the row, `M 3175,6362 y6546`, the neck
`P 3169,6555:3187,6585`; an `@alias` line (merged by the refresh of 2026-11-29).

### What piece `w33` says

**The wire `tla` called w3376 = `c4l3_co`** = NOR(`c4l3_ci_n`, `c4l3_q_n`) (`ur`'s cell, marked there by the cell's items): the carry
out of the top bit of the 4-bit counter `c4l`. So the selector reads **`tla_w3417` = NOT((`r3_hi_zero` AND `c4l3_co`)
OR (NOT `r3_hi_zero` AND `amr_eq_r3`))**: by `r3_hi_zero` it passes either the 4-bit counter's carry out or the match of
the same counter with R3's bits 4-7. Traced: the wire, with no uncertain item from the selector's gate to the blob
(this file's part to y 5975, `tl2`'s to y 6350, this piece). Believed, not traced: if `c4l` is the vertical sync width
counter (`amr`'s reading), this is the data sheet's "0 means 16" for the vertical sync width, and `r3_hi_zero` would
say that R3's high nibble is zero (its driver lies at the foot of R3's comparator slices: `busl`, the queue's row
`amr`).

### Seen in passing (other files; nothing changed)

- `ur`'s poly column below W's pad (`P 2686,6455 y6580 w=20`, the slave clock's) lies about 14 px east of where it is
  drawn (`px.py row 6480 / 6530 2664 2730 3 metal,metal1`: poly x 2691-2709). Same ends; R44's kind.
- Undrawn metal in the strip y 6350-6560, all supply: the VCC link from R2's foot to `ur`'s rail x 3110 (x 2780-3138,
  y ~6411-6463), and a second horizontal metal at y ~6500-6540 west of x 3040 (`ws_v1.png`; not read).
- `ur` draws none of the chain column's metal strips (above).

### Ports of run 13

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `sl_l3` | P | (3566, 6403-6421) | out | the row from thin W's pad (2697,6413), where `ur`'s piece `P 3560,6400:3760,6420` takes over; replaces the port `sl_l3` (2697,5640) |
| `c4l3_co` | M | (2871,6345) | in | this piece takes over from `tl2`'s metal (`M 2865,5970:2877,6350`) |
| `c4l3_co` | P | (3169-3187, 6585) | in | the neck from pad C onto the H1 end blob of `ur`'s top counter row |

`tools/ports.py --prefix tla`: 4 meetings (was 2), 15 ports without a partner. The two new meetings are at (2871,6345):
`tl2`'s port `c4l3_co` 5 px away (same name: the metal this piece takes over), and `tl1`'s `vcc` port (2806,6350),
39 px away with another name: R2's foot, a separate metal (18 px of plain ground between its east edge x 2835 and pad
A's ring, `px.py row 6367 2838 2906 4`). `ur` has no ports file, so `sl_l3` and `c4l3_co` show no partner.

### Ambiguities of run 13

1. **Thin W at four more places** (`?M`, y 5690-6128): as run 10's Ambiguity 1; nineteen in all now. What rests on it:
   `sl_l3` = NOT `rcs_u3288`.
2. **A contact of W on the third copy of `tl1_ub`'s tie box** ((2684,5976)): read as none, as at the two copies in
   run 10 (Ambiguity 2 there).
3. **The neck between pad C and the blob** is read as poly from 9 px of orange between two dark lines in the two
   metal shots and from the clean shot's salmon neck; the chip-2 stripped shot shows only a dark band there, read as
   the ring's mark by two controls. Drawn firm. If it were field, pad C's poly would join the thin metal to nothing.
4. **The strip on the blob** is read as having no contact from the clean shot alone (no hole), with `mra`'s strips
   as the pattern. With a contact the strip would only add metal to the same net (`c4l3_co`).
5. **That `sl_l3`'s metal is the 5-bit counter's L3 line** is `ur`'s reading, not re-read here (above; R44).

### Not done after run 13

- **This file's Left list is worked off**: every wire of the file is followed to a drawn net or a port another file
  takes up.
- Thin W's `?M` stretches (nineteen) and `tl1`'s `?` ties under them: not decidable from these photos (AMB-032,
  AMB-033).
- For `ur`: `sl_l3`'s metal from its pad through the 4-bit rows (R44); the chain column's strips; the slave clock's
  column 14 px east of its drawing.
- Geometry only, seen in passing in runs 5-8 and not drawn: as listed under "Not done after run 12".
- How rail R2 (VCC) is fed: its foot is at y ~6465, where a horizontal metal links it to `ur`'s VCC rail x 3110
  (seen in this run; not drawn).

## Run 14 (2026-11-29): the outlines seen in passing, and the supply metal at the rails' foot

Tom Seddon's session, on Claude Fable 5.2, from 2026-11-29 00:55 +0000. The last piece of this claim, in two parts:
`ol`, the outlines that runs 4-8 noted "in passing" and did not draw (this file's Not done list after run 12), and
`r2f`, the supply metal of the strip between the top-left logic and the left array (x 2600-3310, y 6350-6560), which
run 13 saw and no file drew ("how rail R2 is fed"). No transistor, no metal contact, no new name. Scratch:
`cache/scratch/tla/survey.md` ("RUN 14"), `draft-ol.txt`, `draft-r2f.txt`; scratch tools `medge.py h|v` (the runs of
a cut where the median red along a wide metal is over a threshold, per chip: the grain of a wide metal drops out),
`tab.py X` (the five standard tabs side by side down one column), `mat.py` (as before). Images: `r2f_s1.png` (1.4x,
metal and clean shot, the traces of `tla`, `tl1`, `tl2`, `ur` outlined, x 2440-3340, y 6320-6620), `r2f_v2.png` (2.5x,
both metal shots and the clean shot, x 2580-3080, y 6440-6625), `r2f_v3.png`, `r2f_v4.png` (2.5x, metal and clean
shot, the rails' feet west and east); overlays `r2f_o1.png` (1.65x, both metal shots), `ol_nodeN.png` (4x),
`ol_arm.png` (5x).

**Result. No connection changed** (`tools/t.sh tla sameconn.py 5676809f` and `.venv/bin/python tools/sameconn.py
5676809f`: both `connections identical`). Twenty-five items changed in their outline (the twenty-one of thin metal E,
one poly, three diffusions, one of them new), seven metal items added (all supply), and, from review round 16, a
buried-contact box and its poly tab on node N that no file had (they join the node to nothing). Review: round 16 (full), then round 17 (fix check): no findings. Full extraction 2,543 nets, 4,931
transistors, 0 errors, 0 warnings, as before; 1,257 uncertain items, 119 nets joined only through uncertain items,
1,004 of 1,464 equations firm: all as before. The master list's note from `busl` run 17 (the diagonal of `rcs_e4`
south of its pad (6730,8580) "16 px west of its metal") is already answered in this file: the line is
`M 6732,8566 6732,8671 6559,8844 ...`, on x + y = 15403, where `busl` measured the metal.

### Piece `ol`: three outlines changed

- **Thin metal E is 14 wide** (drawn 20; `tl2` draws its south part 14). `medge.py h Y 2894 2936 2 170` at twenty
  heights from y 3020 to y 5380: bright x 2907/9 to x 2919/21 in both metal shots at seventeen (9-14 px), nothing at
  three (y 3800, 4400, 5380: over what lies beneath). The horizontal leg is bright y 2984-2993 (`medge.py v 2830 /
  2880 2966 3006 2 170`). All twenty-one items of E (`M` and `?M`, x 2914, and the leg y 2986) are `w=14` now; the leg
  still overlaps the piece from the north (`M 2696,2754 y2986 x2750 w=16`).
- **The arm of `rcs_b1`'s plate ends at y 3548** (drawn 3553; run 5 saw "y ~3531-3547"). `tools/t.sh tla px.py col
  2900 3518 3564 2 metal,metal1,acid,acid1b`, in the 10 px between the plate and E: an edge line y 3526-3529, poly
  y 3532-3546 (chip 2 100-118/75-88/35-43; the clean shot salmon, 204-230 red), then one broad dark band y 3548-3562,
  which is the arm's bottom edge and the top edge of the load's strip below (`D 2836,3562:2905,3590`) with 12 px of
  field between. `P 2888,3530:2930,3548`: the height of the foot east of the box (`P 2942,3531:2968,3547`).
- **Node N of the AND-OR-INVERT is an L** (one rectangle `2950,4182:3072,4230` before). `mat.py acid1b r / rg`,
  `metal r`, `metal1 r 2942 2982 3 4172 4236 4`; `px.py col 3020 / 3058 4170 4200 2 acid1b,metal,metal1`.
  West of the stack, under R3 (x 2950-2969): the clean shot is pink field at x 2951-2963, y 4172-4192 (red 164-210,
  red over green by 40-83; run 5 had seen it at x 2954-2958), a dark line crosses x 2942-2966 at y 4196-4200 (both
  metal shots: y 4200-4204, from x 2942 to x ~2966 and not east of x 2969), and below it the clean shot is tan (red
  175-205, red over green by 1-36) down to g3's edge. So the west part begins at y ~4200, and an 18 x 19 px corner of
  field was drawn as diffusion. East of the stack (x 3058) there is a line y 4184-4190 in both metal shots and
  the clean shot, taken in this run for the node's top edge (drawn 4182); **review round 16 found that it is the
  north outline of a buried-contact box that nobody had drawn** (next item). In the gap at x 3020, inside the stack,
  the only line is g2's bottom edge (y 4178-4182): the stack runs through into the node. Drawn `D 2969,4187:3066,4230`
  and `D 2950,4200:2975,4230`, the stack `D 2971,4088:3040,4192`. Gate g2's band (y 4157-4178) and g3's
  (y 4230-4250) cross the same diffusions as before; no transistor's size changed.
- **Node N has a buried-contact box with a poly tab at its top right corner** (found by review round 16; `B 3046,4191:
  3068,4213`, `P 3048,4193:3084,4210`), under the metal `rcs_cond_inv` (x 3025-3059): the build of `rcs_u3425`'s box
  779 px north (run 12), 2-4 px east of it in every outline (`px.py row 4201 3040 3096 3 metal,metal1,acid,acid1b`
  against `row 3421 3030 3096 3`). The tab is closed on three sides with plain ground beyond: it joins the node to
  nothing, as there. It is not a contact of the metal over it: the metal keeps its width, and the clean shot's centre
  is cream where the metal's own contact (3040,4028) is green (trap 26). Node N's east edge is x 3066 (drawn 3072).
  The earlier runs' "two boxes without a poly" (run 12) are three with this one.

### Piece `ol`: four outlines as drawn

- **The standard tabs** (five: `P 2890,YT:2926,YT+22` at YT = 3158, 3331, 4631, 4806, 5240; run 6: "lie at about YT+5
  to YT+20"). `tab.py 2901` (the column between plate and E, all five side by side, both metal shots, both stripped
  shots): the dark edge lines are centred at YT+0..2 and YT+22..24 at every one, with the poly between at YT+6..18
  (chip 2 red 74-104, blue 18-30). Run 6's figures were the interior between the lines. As drawn within 2 px.
- **The inverter's strip under its plate** (`D 2720,3200:2785,3228`; run 8: "y 3203-3226"). `mat.py acid1b r / metal r
  / metal1 r 2730 2780 10 3190 3238 2`: edge-line centres y 3200-3202 and y 3229-3231 in all three shots at
  x 2730-2770. The interior again. As drawn within 2 px.
- **`rcs_u3425`'s column under E** (`D 2900,3420:2940,3500`; run 7: "its tan is x 2899-2929"). `px.py row 3440 / 3452
  / 3473 / 3490 2886 2956 3 metal,metal1,acid,acid1b`: in both metal shots E is bright x 2907-2921, its edge line at
  x 2925, then a plain strip x 2928-2935 (chip 2 91-149, chip 1 104-143) and a second edge line at x 2937-2940
  (y 3452; x 2943 and on at y 3440). The column's east edge is that second line, x ~2939, as drawn; the clean shot's
  tan ends at x 2929 because that is the edge of E's protected margin (trap 28). Its west edge lies inside E's west
  edge line (x 2895-2904) and is not separable from it. As drawn.
- **The top unit's strip under W** (11 or 17 px tall): run 8's Ambiguity 4, read the same by review round 10; not
  decidable as an edge. Unchanged. And gate `in2`'s turn east of the rail ("a curved band", run 4) was drawn in
  run 12.

### Piece `r2f`: the supply metal of the strip y 6350-6560

`tl1` draws R1 (`M 2625,5320 y6350 w=50`, VSS) and R2 (`M 2806,5320 y6350 w=52`, VCC) to its strip's edge, `tl2` the
ground rail from R3's foot (`M 3160,6265 x3281 y6350 w=52`); `ur` draws its rails from y 6560 (`M 2634,6560`,
`M 3021,6560`, `M 3274,6560` VSS; `M 3110,6560` VCC). Between lies 210 px that no file drew. `.venv/bin/python
tools/busl_mdrawn.py h Y 2440 3340` at nine heights from y 6360 to y 6558: every run of metal that no file draws
belongs to one of the four metals below (from y 6575 on everything is `ur`'s).

| Metal | Where | Read from |
|---|---|---|
| R1 (VSS) on south | x 2609-2654, y 6350-6560 and on | `medge.py v 2630 6330 6610 5 160`: chip 1 bright without a break (chip 2 dips for 14 and 13 px at y 6389, y 6500: pits on the metal, `r2f_v2.png`); `medge.py h` at y 6340-6580: x 2609/10-2652/54 at every height |
| the VSS link | from R1 east along y 6499-6547 (its north edge on the south half of `ur`'s row y 6490-6510: review round 16; drawn 6505 at first) to x 3046, south at x 3002-3046 into `ur`'s rail x 3021 | `medge.py v 2665`: both chips y 6503-6546; `h 6530 / 6545`: chip 2 x 2760-3045, chip 1 x 2779-3046, and x 2610-2682 from R1; between x 2684 and x 2760 the metal is dim over `ur`'s two poly columns (x 2691-2709, the slave clock's, and x 2725-2745): `tl5_tracks.py h 6525 2640 3045 --half 6` has no metal in both chips only for 9-14 px at each column's two edge lines; `medge.py v 3020`: both chips y 6515-6578 |
| R2 (VCC), its foot, and the VCC link | R2 x 2784-2828 down to y 6461; the link east along y 6411-6461 to x 3133; south at x 3089-3133 into `ur`'s rail x 3110 | `medge.py v 2806`: both chips bright to y 6395, y 6408-6419, 6429-6439, 6449-6454, then nothing to the VSS link at y 6514 (dark 9-12 px at the edges of the two rows beneath: `tl5_tracks.py v 2806 6340 6470 --half 6`); `px.py col 2950 6396 6470 3 metal,metal1,acid1b`: metal bright y 6417-6420, 6429-6438, 6450-6459, open green field in the clean shot from y 6462; `medge.py v 3110`: chip 1 y 6427-6439, 6449-6461, 6471-6481, 6499-6504, 6518-6578 (dark 9, 17, 13 px at the edges of `ur`'s rows y 6447-6465 and y 6490-6510; neither chip without metal for more than 12 px: `tl5_tracks.py v 3111 6405 6570 --half 6`) |
| the VSS rail x 3284 | x 3262-3306, y 6350-6560 and on | `medge.py v 3283`: chip 1 y 6343-6395 and on in pieces to y 6578, the dark gaps 9-14 px at the three rows' edges; `h 6355 / 6375 / 6535 / 6550`: x 3262-3306 |

- **So R2 does not run on south: it is fed from the left array.** Its metal ends at y ~6461, turns east as a link
  50 px wide over the rows y 6403-6421 (`sl_l3`, run 13) and y 6447-6465 (`ur`'s slave clock row), and at x 3089-3133
  runs south into `ur`'s VCC rail x 3110. Chip 1 has no metal at x 2806 between y 6461 and the VSS link, nor
  from the link to y 6610 (`ur` draws a VCC metal at x 2802 from y 6719: not looked at here). `tl1` and `ur` name the
  link's two ends `vcc` independently, and the link agrees with both.
- **R1 has a second way to ground**: besides running on south as `ur`'s rail x 2634 it links east to `ur`'s VSS rail
  x 3021, which begins at that link.
- **No contact on any of the four** in the strip: under them the clean shot is field (pink, with greenish drifts 20-150
  px across and no outline: `r2f_v2.png`, `r2f_v3.png`, `r2f_v4.png`) and the poly rows and columns that cross
  (salmon without a hole); no ring or pad in either metal shot. Gaps to each other: R2's foot to the VSS link 40 px;
  the VCC link's south edge to the VSS link's north edge 38 px; the VSS link's turn (x 3046) to the VCC vertical
  (x 3089) 43 px.

Drawn: seven `M` items (`M 2631,6340 y6570 w=44`; `M 2631,6523 x3024 w=48`, `M 3024,6499 y6570 w=44`;
`M 2806,6340 y6461 w=44`, `M 2784,6436 x3133 w=50`, `M 3111,6411 y6570 w=44`; `M 3284,6340 y6570 w=44`), labelled
`vss` / `vcc`, each overlapping the neighbour's rail by 10 px at either end.

### Ports of run 14

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `vss` | M | (2609-2653, 6350) | - | R1, from `tl1`'s rail |
| `vcc` | M | (2784-2828, 6350) | - | R2, from `tl1`'s rail |
| `vss` | M | (3262-3306, 6350) | - | the ground rail from `tl2`'s piece |
| `vss` | M | (2609-2653, 6570) | - | R1 on south: `ur`'s `M 2634,6560` |
| `vss` | M | (3002-3046, 6570) | - | the VSS link's south end: `ur`'s `M 3021,6560` |
| `vcc` | M | (3089-3133, 6570) | - | the VCC link's south end: `ur`'s `M 3110,6560` |
| `vss` | M | (3262-3306, 6570) | - | `ur`'s `M 3274,6560` |

`tools/ports.py --prefix tla`: 8 meetings (was 4), 19 ports without a partner. The four new meetings: the three
supply ports at y 6350 meet `tl1`'s `vss` (2625,6350), `tl1`'s `vcc` (2806,6350) and `tl2`'s `vss` (3281,6350), same
names, 0 px; and this file's `vcc` (2806,6350) lies 37 px from `tl2`'s `c4l3_co` (2871,6350), names differing: the
thin metal beside R2, a separate metal (run 13: 18 px of plain ground between). `ur` has no ports file, so the four at
y 6570 show no partner.

### Ambiguities of run 14

1. The west edge of `rcs_u3425`'s column under E, and the top unit's strip under W (11 or 17 px), are not separable
   from the thin metals' own edge lines. Geometry; nothing rests on them.
2. `ur`'s rails x 3021 and x 3274 are drawn 3 px and 10 px west of where these metals measure at y 6565-6575
   (x 3002-3046, x 3266-3306); they overlap this file's pieces all the same. For `ur` (R44's kind).

### Not done after run 14

- **Nothing of this file's own is left to trace.** Every wire of the file is followed to a drawn net or to a port
  another file takes up; every re-read item that names the file is worked through (runs 2-12); the outlines noted in
  passing are measured (this run).
- Not decidable from these photos: thin W's nineteen `?M` stretches and thin E's ten, and `tl1`'s `?` ties under W
  (AMB-032, AMB-033); the two edges of Ambiguity 1 above.
- For `ur` (not this package's): `sl_l3`'s metal from its pad through the 4-bit rows (R44); the chain column's
  strips; the slave clock's column 14 px east of its drawing; its rails' x at their top ends (Ambiguity 2).


## Run 15 (2026-12-23): Re-read item R16, group 1: the column between R2 and R3 and east of R3, re-read in the chip-2 shots

Tom Seddon's runner, on Claude Fable 5.2, from 2026-12-23 13:50 +0000. Re-read item R16: gates and channels decided
from `tools/classmap.py` or `tools/railprof.py` in an open area are to be looked at in the chip-2 shots, where poly is
orange. `tla` is the last block of the item (`tl2` run 7 left this file's gates in its strip unread). The first
cluster was read in November from the clean shot, and nearly all its gates stand in the open beside their rails, so
every channel the file draws is re-read, in two groups. **This run is group 1**: x 2835-3135, y 3000-5340, the loads
between rails R2 (x 2778-2833) and R3 (x 2953-3003), the gates in the gap between thin E (x 2907-2921) and R3, the
rail gates under R3 where they run out into the open, and the pull-down column x 3030-3063 east of R3: 34 transistors
(the channels 15-48 of `tools/tla_r16.py`'s list). Group 2 is in "Not done". Scratch: `cache/scratch/tla/survey-run15.md`.

**Result. Every connection is as drawn** (`tools/t.sh tla sameconn.py 6e6991cd` and `.venv/bin/python tools/sameconn.py
6e6991cd`: both `connections identical`; full extraction 2,564 nets, 5,418 transistors, 0 errors, 0 warnings, as
before). Each of the 34 channels is orange poly over a strip or column whose two edge lines cross it in both chip-2
shots, with diffusion on both flanks. Three diffusion outlines changed before the review (sizes and nets the same);
thirteen more items changed from the review's geometry-only findings, with the same proof against `30bf4aeb`
("Review", rounds 18 and 19; the table there):

| Where | Drawn before | The photos | Evidence |
|---|---|---|---|
| strip under the plate of `rcs_cond`'s load | `D 2835,4590:2905,4618` | the strip's two edge lines cross the plate at y 4583-4584 and y 4612-4613 at x 2855, x 2870 and x 2890, in all four shots at x 2870; east of thin E its north line is at y 4583 too | `tools/t.sh tla wl_edges.py col 2855 4539 4685 --layers metal,acid` (and `col 2890`), `col 2870 4555 4660 --half 1 --layers metal,metal1,acid,acid1b`, `col 2937 4560 4665`; overlay `r15_o_loads.png` (3.2x). Now `D 2835,4584:2905,4612`; the load stays 29/53 |
| strip under the plate of `rcs_cond_n`'s load | `D 2835,4765:2905,4793` | edge lines at y 4756-4757 and y 4785-4786 (x 2855, 2870, 2890) | the same cuts at y 4714-4860 and `col 2870 4735 4835`. Now `D 2835,4758:2905,4786`; 29/53 |
| VSS box under R3 that `tl2`'s piece 1 joins (from `tl2`'s review round 11) | `D 2966,3655:3014,3725` | the box ends at an edge line y 3710-3714; pink field under the rail from y 3718 | `tools/t.sh tla px.py col 2990 3696 3730 2 metal,metal1,acid1b` (clean shot tan 201/169/136 at y 3700, 92/75/48 at y 3712, 189/119/116 from y 3720) and `col 2975 3700 3730 3 metal1,acid1b`. Now `D 2966,3655:3014,3711`; the contact (2985,3690) is inside it |

### Method

- `tools/tla_r16.py` (new, committed: `tools/mra_r16.py`'s channel finder, cuts and checks over a rectangle, for the
  channels one file draws): `.venv/bin/python tools/tla_r16.py 2400 2900 5100 5700 --channels` lists 54 channels of
  this file with the share of each under metal, in a metal's 9 px margin and in the open (two more at `clk_tl`'s driver:
  `2500 7800 2900 8040`); without `--channels` it prints for each a cut along its gate and one across it with
  `tools/wl_edges.py`'s dark lines and the colour between them in the two chip-2 shots, each channel boundary against
  the nearest line, and `tools/wl_open.py`'s class of every run clear of metal. `--brief` prints what fails.
- `.venv/bin/python tools/wl_open.py 2835 3000 3135 4850 --min 40 --tol 4` and `... 2835 4850 3135 5340 ...`: 40 groups,
  each accounted for below. (`--cal` over the package's region: drawn diffusion 165/130/82 in the metal shot and
  162/137/93 in the stripped shot, drawn poly 161/116/57 and 162/128/67, undrawn ground 162/137/84 and 152/144/95.)
- `tools/t.sh tla wl_edges.py row|col ...` where the automatic cut lay on a channel's own edge, down every load plate
  and along every narrow band; `tools/px.py col` where a colour is quoted.
- Views in both chip-2 shots with every trace outlined, 2.1x: `r15_v3000.png`, `r15_v3620.png`, `r15_v4240.png`,
  `r15_v4850.png` (x 2832-3132); 6x without overlay at `rcs_u3425`'s box: `r15_u3425_a.png` (chip 2), `r15_u3425_b.png`
  (chip 1).

### What the cuts show (as drawn)

Offsets are of the nearest dark line from the drawn boundary, metal shot / stripped shot, in px; the trace draws a
gate to the inside of its lines (tracing guide, section 3), so 0-5 is a fit.

- **The eight loads on the plate column x 2842-2897** (`rcs_c1`, `rcs_u3288`, `rcs_u3425`, `rcs_b1`, `rcs_bc3460`,
  `rcs_n4200`, `rcs_cond`, `rcs_cond_n`), **`rcs_in3`'s and the step gate's** (`rc_stepreq_n`, plate x 2843-2879).
  Down each plate at x 2855 and x 2890 (x 2861 for the step gate's): the plate's two ends and the strip's two lines,
  the plate orange between them (blue 20-63 in the metal shot and 47-72 in the stripped shot) and field beyond its
  ends (about 153-162/129-141/76-87 in the metal shot; stripped red about equal to green). Plate ends, drawn / lines: 3090-3183 / 3089, 3181;
  3263-3356 / 3262, 3355; 3415-3502 / 3414, 3503; 3528-3597 / 3529, 3602; 3864-3928 / 3864, 3925; 4155-4246 / 4156,
  4249; 4567-4657 / 4564, 4657; 4742-4832 / 4737, 4830; 5168-5265 / 5171, 5263; 4995-5064 / (tie above), 5064. Strips
  under the plates, drawn / lines: 3105-3132 / 3108, 3137; 3278-3305 / 3282, 3311; 3433-3461 / 3433, 3463; 3562-3590 /
  3559, 3588; 3882-3909 / 3880, 3909; 4203-4228 / 4203, 4233; 5188-5216 / 5190, 5220; 5012-5048 / 5011, 5048; and the
  two corrected above. Across each plate the west line is R2's edge (x 2833-2837; the plates are drawn from x 2842-2845
  and their west ends are not separable from the rail's line), the east line at x 2899-2903 (drawn x 2895-2897). The
  loads of `rcs_b1` and `rcs_n4200` lie under the straps x 2850-2886 and x 2846-2884 and were cut at x 2890-2893 only.
  The ties were read at their own places in runs 6 and 7 and were not re-read.
- **The gate of `rcs_u3425` in the gap between thin E and R3** (x 2900-2940, y 3617-3638; W 40): the poly is orange
  across the gap (152/120/54 at x 2929-2937; chip 1 138/75/38), with lines at y 3614 and y 3642 across the gap at
  x 2934, and diffusion north and south of it in the gap (153/122/75 on row 3604, 137/109/71 on row 3652; stripped
  154/114/83 on both): `wl_edges.py row 3627 2880 2975 --half 1`, `col 2934 3585 3670`, `row 3604|3652 2895 2960`.
- **The rail gates under R3 where they come out into the open** (`rcs_b1`'s second gate x 2950-2968; `rcs_n4200`'s
  two, y 4230-4250; the AND-OR-INVERT's g1 and g2, y 4101-4135 and y 4145-4178, x 2971-3040; the step gate's three,
  y 4929-4947, 5001-5020 and 5055-5075): 49-92% of each is under metal, where run 4 and run 5 read them. In the open
  parts the boundaries fit (0 to 6 px) and the runs class as drawn; the 20 px gap between R3 and `rcs_cond_inv`'s
  metal is inside both metals' margins and is not classed by these tools.
- **The fifteen gates on the column x 3030-3063 east of R3** (`rcs_b1`, `rcs_a2`, `rc_l3`, `rcs_bd3330`,
  `rcs_bc3460`, `rcs_x1`, `rcs_a2`, `rcs_e3`, `rcs_e4`, `tl3_w3982` (y 4535-4558), `rcs_cond_n`, `rcs_in2`,
  `rcs_in3`, `rcs_e3`, `rcs_e4`; y 3066-5250; no metal over any of them). Along each row the poly is orange from its
  west end at x 3012-3018 to beyond the column, with the column's two lines across it at x 3027-3032 and x 3064-3069
  (offsets -4 to +5); across each the two lines of the gate and diffusion beyond both (150-175/119-139/73-85; stripped
  141-173/108-151/75-101), field east of the column and west of it between the arms. Each arm from the column west to
  R3 is one stretch of diffusion from the rail's edge line (x 3005-3011) to the column's east line (x 3065-3070) with
  no line between: `wl_edges.py row M 2996 3090 --half 1 --layers metal,acid` for M = 3052, 3181, 3223, 3356, 3500,
  3660, 3961, 4659, 4699, 4830, 5134, 5263 (metal shot 145-175/109-135/69-87 on the arm, 151-166/128-143/74-88 east
  of it; at (3020,3500), the join run 3 made firm, the rail's edge line lies at x 3016-3022 in the stripped shots, one
  line with diffusion on both sides, as run 3 read it; at (3026,5263) the chip-2 stripped shot has a
  dark speck 6 px across that neither metal shot nor chip 1's stripped shot has: `px.py row 5263 3012 3042 2
  metal,metal1,acid,acid1`). Gate lengths: the north line lies 5-8 px north of the drawn edge at seven rows (y 3066,
  3237, 3628, 4626, 5147 and the step gate's y 4929 and y 5001: lines 26-29 px apart, drawn 17-21); not redrawn
  (tracing guide, section 3).
- **The narrow bands between a gate row and a node box on that column** (thirteen, 13-20 px tall: y 3083-3097,
  3132-3147, 3256-3271, 3307-3319, 3432-3451, 3557-3573, 3608-3627, 3863-3877, 3911-3929, 4559-4573, 4607-4625,
  4735-4749, 4781-4795; and the pairs at y 5168-5180 and y 5215-5229). Two edge lines fill most of each, and the
  sliver between them reads field by its colour (metal shot 149-155/131-136/80-91, the two shots' red minus green
  18-26 together, against 42 and more for diffusion): too narrow to class (trap 38), and the look of a box's ring on
  every side (trap 24). They are read from the flanks: on the middle row of each band the column's two side lines are
  there in the metal shot, chip 1's metal shot and the stripped shot (x 3025-3030 and x 3064-3070, 15-49 deep:
  `wl_edges.py row M 3004 3090 --half 1 --layers metal,metal1,acid` for M = 3090, 3139, 3263, 3313, 3565, 3617, 3870,
  3920, 4566, 4616, 4742, 4788, 5174, 5222), where the ground west and east of the column on the same rows has none. So the
  active area runs on from each gate to its box, as drawn. **The band y 3432-3451 below `rcs_u3425`'s small box**
  (`B 3046,3411:3066,3431`) is the one where row 3441 shows no side line: the box's ring is 12 px of dark there. Its
  pale stripe is y 3440-3447, and on row 3446 the two lines are at x 3025-3026 and x 3064-3066 in all four shots; at
  6x in both metal shots (`r15_u3425_a.png`, `r15_u3425_b.png`) the column's east line runs unbroken from the box
  through the stripe to the gate and its west line from the node strip's south edge down. As drawn.

### The audit's groups (`tools/wl_open.py`, 40 groups of 40 px2 or more at `--tol 4`)

- Eight "drawn poly on ground" at x 3051-3064 (y 3109-3121, 3282-3294, 3419-3425, 3585-3596, 3890-3898, 4584-4596,
  4756-4768, 5190-5204): each lies inside a drawn node box (`B` x 3042-3068), whose bare centre does not look like
  poly from above (trap 24). One more at (2872-2892, 4071-4075) is `tl2`'s plate edge (`tl2` run 7).
- Nine "drawn diffusion on field", 2-4 px tall (y 3091-3094, 3264-3267, 3829-3833, 3872-3874, 3959-3962, 4566-4568,
  4653-4654, 4739-4742, 4826-4828): the slivers of the bands above (y 3829-3833 is `tl2`'s gate 2's source band, read
  by `tl2` run 7 the same way); y 3959-3962, 4653-4654 and 4826-4828 are the first rows of a VSS arm beside its gate's
  south line.
- Ten "poly not drawn", 3-10 px across (y 3119-3139, 3185-3191, 3269-3279, 3571-3609, 3876-3885, 3964-3971,
  4571-4578, 4662-4666, 4745-4753, 4834-4838; x 3014-3064): the reddish shoulder of an edge line, at the lower edge
  of five VSS arms and along the rings of five boxes. `tools/t.sh tla px.py col 3040 3948 3984 2 metal,acid,metal1`:
  gate line y 3952-3956, diffusion 155-175/134-138/80-90 on y 3960-3964, shoulder 169/121/71 and 142/91/51 on
  y 3966-3968, line y 3970-3974, field 158-163/144-145/83 from y 3978; the same at y 4646-4680.
- Twelve "diffusion not drawn", 2-16 px wide and 12-36 px long, at x 3061-3085 beside `rcs_cond_inv`'s metal
  (y 4065-4526), x 3129-3134 beside track A (y 3024-3047, 3659-3681, 4332-4344), x 3016-3018 beside R3 (y 4878-4913)
  and (3061-3079, 3390-3394): bright ground in a metal's halo. Each row through them is one flat stretch with no line
  from the metal's own edge line on (`wl_edges.py row 4089|4340|4453|4517 3050 3100`, `row 3392 3040 3100`, `row
  3670|3035 3100 3150`, four shots: e.g. row 4089 172/143/87 on x 3066-3100, clean shot khaki 151/149/95).

### Seen in passing

- The step gate's output box `B 3042,5012:3071,5049`, which `bw` run 2 read at about y 5008-5042: this run first
  took the lines at y 5014-5016 and y 5047-5049 for its ring (`wl_edges.py col 3056 4990 5080` and `col 3048`, four
  shots) and left it. Review round 19 read it as `bw` did, and a 2 px profile shows why: the ring's south line is
  y 5036-5038 and the line y 5044-5048 is the node diffusion's south edge. Now `B 3042,5010:3071,5040` ("Review").

### Ports and ambiguities of run 15

No port changed (`ports.d/tla.txt`). No new ambiguity; the ten `?M` stretches of thin E (AMB-032) are not R16's and
were not re-read.

## Run 16 (2026-12-23): Re-read item R16, group 2: the west column beside R1, the middle cluster's east column, `clk_tl`'s driver

Tom Seddon's runner, on Claude Fable 5.2, from 2026-12-23 15:01 +0000. The second half of this file's part of Re-read
item R16 (run 15 has the item and the method): the 22 channels of `trace/tla.txt` that run 15 left. (a) The west
column, x 2520-2810: the units on rail R1 (x 2601-2656) with their loads between thin W (x 2690-2703) and R2, north
(y 3030-3560: `sl_l3`'s inverter, `tla_w3505`'s, the selector's four gates and load; the tool's channels 1, 4-8, 10,
13, 14) and south (y 4990-5290: `rcs_w2`'s inverter and `rcs_in2`'s unit; channels 2, 3, 9, 11, 12). (b) The middle
cluster's east column, x 3815-4125, y 3300-4170: `rcs_mu`'s, `rcs_in1`'s and `rcs_mn3852`'s units (channels 49-54).
(c) `clk_tl`'s driver, x 2530-2845, y 7840-8000 (2). Scratch: `cache/scratch/tla/survey-run16.md`.

**Result. Every connection is as drawn** (`tools/t.sh tla sameconn.py fa43dc4e` and `.venv/bin/python tools/sameconn.py
fa43dc4e`: both `connections identical`; full extraction 2,564 nets, 5,418 transistors, 0 errors, 0 warnings, as
before). Each of the 20 channels that is not wholly under R1 is orange poly over a strip, column or box whose edge
lines cross it in both chip-2 shots, with diffusion on both flanks; channels 8 and 9 (`tla_w3505`'s and `rcs_w2`'s
rail gates, x 2604-2648) lie wholly under R1 and are not R16's. **Two loads are wider than drawn**, and two plates
longer; sizes only. The review (rounds 20 and 21: no finding changes a connection) added five more outlines, in the
table of "Review": the driver's VSS box (to y 7970) and its load's tie box (18 px further west), and four gate rows'
ends under a rail's margin; the same proof against `97fd4716`.

| Where | Drawn before | The photos | Evidence |
|---|---|---|---|
| `sl_l3`'s load: the strip under its plate (x 2745-2778) and the pocket west of it | `D 2728,3092:2790,3138`: the strip 46 tall under the plate | one line at y 3070-3071 and one at y 3139-3140 at x 2735 (west of the plate), x 2750, x 2760 and x 2770 (under it), in all four shots at x 2735 and x 2760 and in chip 1's fringed stripped shot too (y 3070 at x 2735, 2752, 2768); between them one stretch with no line in either chip-2 shot or chip 1's metal shot (poly 152-167/109-130/53-60 under the plate, plain 160/132/82 west of it). Chip 1's two stripped shots have dark blotches on the open plate that differ from column to column (the clean shot y 3086 at x 2760, y 3097, 3104 and 3125 at x 2752, y 3119 at x 2768; the fringed one y 3084 and 3098 at x 2752, y 3107 at x 2768): no line of theirs runs across the plate, and the November drawing's y 3092 is where they are. The line y 3070 is the node strip's north line (y 3074 at x 2670) run on east to R2's VCC box (drawn from y 3072). West edge of the pocket: a line at x 2726-2727 on rows 3109 and 3130, as drawn | `tools/t.sh tla wl_edges.py col 2735 3055 3155`, `col 2760 3040 3165`, `col 2750 3050 3160 --layers metal,metal1,acid`, `col 2770 3040 3165 --layers metal,acid`, `row 3109 2700 2800`, `row 3130 2700 2800 --layers metal,acid`, `col 2752 3040 3165 --layers acid1,acid1b` (and `col 2768`, `col 2735 ... --layers acid1`), `tools/t.sh tla px.py col 2760 3062 3100 2 metal,metal1,acid,acid1,acid1b`; 5x `r16_sl_load.png`, overlay `r16_o_sl.png`. Now `D 2728,3074:2790,3138`: the load is 64/33 as extracted (47/33 before) |
| the same load's plate | `P 2745,3066:2778,3143` | below the strip's south line the poly runs on (128/107/52 on y 3143-3147) to a line at y 3151-3152, field after it | the same column cuts. Now to y 3149 |
| the load of `clk_tl`'s driver: the strip under its plate (x 2735-2775) | `D 2648,7872:2790,7893`: 21 tall | the strip widens west of the plate: lines at y 7872 and y 7890 at x 2670, at y 7864-7865 and y 7902 at x 2728 (in the open, 20 px west of the plate) and at x 2745 and x 2765 (under it), in all four shots (the clean shot y 7862-7867 and y 7901-7904), one stretch between them. Its north line runs from the plate west to x ~2715 and down to y 7872 at x ~2700 | `wl_edges.py col 2670 7850 7915 --layers metal,acid`, `col 2728 7845 7915`, `col 2745 7835 7940`, `col 2765 7835 7940`, `col 2714 7845 7915 --layers metal,metal1,acid`; 5x `r16_clk_load.png`, overlay `r16_o_clk.png`. Added `D 2712,7866:2790,7902`: the load is 37/38 as extracted (21/40 before) |
| the same load's plate | `P 2735,7850:2775,7925` | at x 2765 the poly runs to a line at y 7934 (153/112/55 on y 7906-7929) | `col 2765 7835 7940`. Now to y 7931 |

### Method

As run 15's: `tools/tla_r16.py` (the channels and the two cuts of each, read from run 15's saved output, the trace of
this group being unchanged since: `.venv/bin/python tools/tla_r16.py 2400 2900 5100 5700` for channels 1-14 and 49-54,
`... 2500 7800 2900 8040` for the driver's two), `tools/t.sh tla wl_edges.py row|col` down every load plate at two x
and along every band, `tools/px.py row` where a line's make-up is quoted, and `.venv/bin/python tools/wl_open.py X0 Y0
X1 Y1 --min 40 --tol 4` over `2520 3030 2835 3570`, `2520 4980 2835 5300`, `3815 3300 4125 4170` and `2530 7840 2845
8000` (40 groups). Views in both chip-2 shots with every trace outlined: `r16_a1.png`, `r16_a2.png`, `r16_a3.png`
(2.1x; x 2520-2812, y 3030-3300, 3290-3565, 4990-5290), `r16_b1.png`, `r16_b2.png` (2x; x 3815-4125, y 3295-3475 and
3820-4180), `r16_c1.png` (2x; the driver).

### What the cuts show (as drawn)

Offsets are of the nearest dark line from the drawn boundary, metal shot / stripped shot, in px (0-5 is a fit: a gate
is drawn to the inside of its lines).

- **`sl_l3`'s pull-down** (channel 1; x 2550-2684 across R1, y 3103-3122): the row is orange from x 2553 to the rail
  and from the rail to x 2678 (160/118/57 and 139/113/53 in the metal shot), the diffusion's west line at x 2549 and
  its east line at x 2682-2683 (-1/-1, -2/-3). West of the rail (x 2570) and east of it (x 2670) the gate's lines are
  y 3102 and y 3129-3130 with diffusion on both sides (160/130/81 north and 161/136/82 south at x 2670; the box of the
  west part north of it at x 2570) and the patches' south line at y 3148, as drawn; the gate's lines are 27 px apart
  and it is drawn 19 (not redrawn; tracing guide, section 3). `wl_edges.py col 2570|2670 3070 3160`, `row 3112 2510 2720`.
- **The selector's four gates** (channels 4-7; rows y 3319-3343, 3364-3387, 3451-3473, 3494-3515 across the column
  x 2558-2693): each row orange west of R1 (x 2564-2600) and east of it (x 2663-2681), every gate boundary within 4 px
  of a line in both shots, the column's ends at lines y 3302 and y 3538-3539 (drawn 3300, 3535: `col 2575|2675
  3285 3330`, `3505 3550`). The two 20 px bands between the rows (y 3344-3363 and y 3474-3493) are read from their
  side lines, as run 15's: on rows 3354 and 3484 the column's west line is at x 2560 in the metal shot, chip 1's and
  the stripped shot, with field west of it (151/152/82; stripped 148/163/90) and 161/136/85 (stripped 152/144/89) on
  the band, and the east line at x 2686 beside thin W (`wl_edges.py row 3354|3484 2540 2712 --half 1 --layers
  metal,metal1,acid`).
- **The five loads of the west column** (channels 10-14; plates x 2722-2776 or x 2735-2778 between thin W and R2):
  down each plate at two x the strip's two lines and the plate's two ends, the plate orange between and field beyond.
  Strips, drawn / lines: 3200-3228 / 3201, 3230 (`tla_w3505`'s); 3403-3438 / 3402, 3438-3439 (the selector's);
  5023-5051 / 5023, 5052 (`rcs_w2`'s); 5191-5219 / 5190, 5219-5220 (`rcs_in2`'s); `sl_l3`'s is the first row of the
  table. Plate ends, drawn / lines: 3180-3250 / 3182, 3246; 3375-3452 / 3379, 3456; 5003-5068 / 5004, 5069; 5172-5264 /
  5171, 5264. Across each plate the strip's lines are within 3 px (`wl_edges.py col 2735|2765 3165 3265`, `col
  2745|2765 3365 3465`, `col 2735|2765 4990 5080`, `col 2735|2765 5160 5275`). The ties were read at their own places
  in runs 6-8 and were not re-read.
- **`rcs_in2`'s two gates** (channels 2 and 3; rows y 5142-5164 and y 5230-5250 on the column x 2550-2592 west of R1,
  in the open): boundaries +3/+3, -3/0, -1/-1, +3/+3 and +3/+3, -3/+2, -3/-3, +4/+3. **The band y 5165-5181 between the
  upper gate and the box `B 2548,5182:2578,5214`**, which `tools/tla_r16.py` classes field by its colour (141/125/80;
  stripped 144/141/90): on row 5173 the column's two side lines are at x 2552 and x 2591 in the metal shot, chip 1's
  and the stripped shot (x 2593), with field west of the column (133/136/80; stripped 142/147/97) and 133/116/87
  (135/129/90) between the lines; the same lines flank the gate rows. As run 15's bands: active area from the gate to
  its box (`wl_edges.py row 5173 2530 2612 --half 1 --layers metal,metal1,acid`, `col 2560|2585 5130 5200`).
- **The two loads of the middle cluster** (channels 49, 50; plates x 3882-3938, `rcs_mu`'s and `rcs_in1`'s): strips,
  drawn / lines: 3396-3420 / 3393-3394, 3423; 4072-4097 / 4069-4070, 4098-4099; plate ends 3378-3440 / 3375, 3439 and
  4048-4118 / 4049, 4115 (`col 3895|3925 3365 3450`, `4035 4130`). **The plates' west ends**, where the tool finds
  its nearest line 6-9 px west of the drawn x 3882: that line is the VCC rail's own edge line. On rows 3408 and 4084
  the rail's metal is bright to x 3868, both metal shots and the stripped shot are dark on x 3872-3880 and
  poly-coloured from x 3884 on, and the clean shot is tan to x 3878 (the strip under the rail's margin, no poly on
  it) with its line on x 3882-3888 and poly from x 3890 (`tools/t.sh tla px.py row 3408 3858 3900 2
  metal,metal1,acid,acid1b`, and `row 4084`). As drawn.
- **The two rail gates of the middle cluster where they run out east of the rail** (channels 51, 52; x 4012-4056,
  rail x 3992-4042): boundaries -2/-3, -2/-5, -2/+2, +3/0 and -2/-3, -1/-4, -1/+1, +3/-1; the rows are orange beyond
  the diffusion's east line (163/104/59). East of that line the node strip of `rcs_in1` (y 4075-4095) and the gate
  row south of it share one line at y 4095 with field south of the row (`col 4066 4060 4135`): no channel there, as
  drawn.
- **`rcs_mn3852`'s two gap gates** (channels 53, 54; rows y 3886-3905 and y 3930-3950 on the column x 4072-4108
  between the rail and the thin metal x 4099-4111): down the column at x 4085 the lines are at y 3871, 3883, 3910,
  3926, 3954 and 3985 in the metal shot (chip 1's within 2 px), the rows 27-28 px between their lines and drawn 19-20;
  the chip-2 stripped shot is dark over the lower row there (97/76/41) and is not used for it. The column's west line
  is at x 4070-4072 on rows 3878 (the band under the output box), 3895 and 3940 (under the gates: poly over field
  152/108/55 west of it, over the channel 170/137/67 east) and 3960 (below the lower gate: field 4052-4064, diffusion
  4076-4091), and absent on row 3917, where the VSS arm comes in from the rail (`wl_edges.py col 4085 3830 3990`,
  `row 3878|3917 4030 4125 --half 1 --layers metal,metal1,acid`, `row 3895|3940 4030 4140 --layers metal,metal1`,
  `px.py row 3960 4040 4116 3 metal,metal1,acid`).
- **`clk_tl`'s driver, the pull-down** (x 2582-2648, y 7896-7920): boundaries -3/-3, -1/+1, -1/0, +2/+2. Its load is
  the third row of the table.

### The audit's groups (`tools/wl_open.py`, 40 groups of 40 px2 or more at `--tol 4`; `cache/scratch/tla/r16_wlopen.txt`)

- On this file's shapes, "drawn diffusion on field", 4-6 px wide slivers: (2734-2739, 3084-3132), the pocket west of
  `sl_l3`'s plate (12 px between two lines: the table's first row); (2572-2590, 3481-3487) and (2564-2585, 5173-5181),
  (2564-2584, 5219-5222), the bands above; (2723-2727, 3367-3433), (3954-3958, 3356-3393), the 13 and 18 px tails of
  two load ties (runs 6-8); (4072-4077, 3403-3411) and (4073-4077, 3844-3865), a node band at a box's ring.
- "Drawn poly on ground": (2566-2577, 3412-3425), (2559-2566, 5191-5203), (3920-3930, 4131-4137): the bare centres of
  three boxes (trap 24); (3898-3932, 4076-4079): the shoulder of the strip's north line under `rcs_in1`'s plate.
- "Poly not drawn", 2-8 px: (2717-2732, 3091-3117), 40 px2 scattered between thin W's margin line and the pocket's
  west line (field: chip 1's metal shot 133/114/66, stripped 122/123/71 on x 2711-2722 of row 3109; nothing at 5x);
  (2553-2590, 3136-3143), (4054-4086, 3978-3980), (4055-4076, 4088-4093), (4062-4084, 4160-4162), (2540-2572,
  7846-7848): shoulders of edge lines; (2728-2770, 7930-7931): the end of the driver's plate, now drawn.
- "Diffusion not drawn", 4-10 px wide beside a metal: x 2522-2526 (three), (2718-2722, 5281-5299), (2734-2756,
  4986-4993), x 3881-3893 beside the VCC rail (four), x 4055-4082 beside the VSS rail (four), (3958-3966, 3584-3594),
  (3975-3979, 4048-4060), (2543-2579, 7845-7848); and (3882-3932, 4025-4043), 287 px2 north of `rcs_in1`'s plate.
  Bright ground in a metal's halo: each row or column through them is one flat stretch from the metal's own edge line
  on, with no outline (`wl_edges.py row 4033 3860 3960`, `col 3900 3985 4060`, `row 4030 4030 4100`, `row 3600|4150
  3860 3920`, `col 2745 4955 5012`, `row 4990 2700 2790`, `row 4340 2500 2560`, `row 5290 2700 2740`, each `--layers
  metal,acid`).
- Not this file's shapes, not read here: `tl1`'s (2719-2736, 4775-4789), (2722-2725, 4853-4907), (2557-2590,
  4870-4874) and `tl3`'s (4068-4074, 3525-3573), (3902-3906, 3537-3555), (3940-3947, 3491-3500), (3927-3934,
  3842-3858): slivers of the same kinds on their units.

### Ports and ambiguities of run 16

No port changed (`ports.d/tla.txt`). No new ambiguity. The three scratch scripts that earlier runs' notes cite are
committed as `tools/tla_ld.py`, `tools/tla_mat.py` and `tools/tla_wm.py` (the merge gate's check 5b), and the
citations changed.

## Run 17 (2026-12-30 20:30 +0000): Re-read items R20 (its kind 2, for this file) and R105

A re-read at the places themselves; **no connection changed** (the two `tools/sameconn.py` lines are in "Review",
round 22). One wire moved onto its body (geometry only). New tools: `tools/tla_r20.py` (every contact of a file with
the nearest buried-contact box and the ring and hole measures) and `tools/tla_r105.py` (copies of a small build in
chip 2's stripped shot, and whether a vertical metal lies over each). Views in `cache/scratch/tla/`, named below.

### Piece A: every contact of the file (R20, kind 2: a contact accepted from a bright centre without the hole)

`.venv/bin/python tools/tla_r20.py tla --all`: 121 contacts; 85 land on poly (74 under a metal of 22 px or less, 10
under a wider one, one, (4192,3413), whose metal is drawn from 3 px south of the contact's centre) and 36 on
diffusion under the rails. None lies on a box; twelve of those on poly lie within 30 px of one (a pad beside a tie or
node box: the case the item names), and so do two on diffusion.

- **The numbers do not decide here.** The ring measure and the lowest red minus green within 10 px give a ring and a
  green minimum at pass-overs too: at the ten boxes of this file that a metal crosses with no contact
  (`tools/tla_r20.py --pt 2920,5250 2920,4817 2696,5251 2920,3168 2920,3542 2916,3489 2920,3341 3057,4202 2920,4182
  2920,4642`) the clean shot's minimum is -12 to -37, as at the contacts (-11 to -52 at 82 of the 85; the three
  others below). So every contact was looked at.
- **Views: all 85 on poly as tiles in four shots** (`tools/r9c_r20.py`: both metal shots, the clean shot, chip 2's
  stripped shot). The twelve beside a box at 4x (`r20_n1.png`, `r20_n2.png`, `r20_n3.png`): (2738,3027) W's own,
  (2865,3488), (3100,3632), (3108,3113), (2862,4172), (4143,4070), (3105,4590), (3108,4805), (3108,5068), (3108,5197),
  (2500,7910), (2497,5238). The other 73 at 2.4x (`r20_p1.png` to `r20_p9.png`). **Each is a widened pad**: a square
  ring round one bright centre in both metal shots, a cream or salmon box with a green hole at its middle in the clean
  shot, a pitted box in chip 2's stripped shot. The palest holes: (6730,8275) (clean shot +15 against a median of 38:
  a pale patch with a red rim; chip 1's fringed shot -27), (6730,8580) (-1; fringed shot -47) and (7012,14522) (0;
  fringed shot -39): ring, centre and pitted box plain at all three (trap 26's converse: the clean shot need not
  show the hole green).
- **The control**: the ten pass-over boxes above as tiles (`r20_ctl.png`, 2.4x): a framed cream box with the metal
  at its own width across it, no square ring, no hole, no pits. None of the 85 looks so.
- **On diffusion beside a box** (`r20_d1.png`, 2.6x): (2985,4292), (2978,3372), (2990,3500), (2625,7945), (2985,5276)
  under the rails: a ring in both metal shots, pits on flat tan in the clean shot, a pitted box in the stripped shot.
  The other 31 on diffusion are the rails' own contacts on their boxes (re-read by R16's runs 15 and 16) and are not
  what the item is about.

All 121 stand as drawn. None was accepted from a bright centre alone.

### Piece B: the ends and the dark stretches of the file's thin metals (R20, the other way round)

- `.venv/bin/python tools/dbus_r20.py ends tla`: 91 thin metal items, **no free end**: every cap lies on a drawn
  contact or on another drawn metal (thin W's and E's pieces end on each other).
- `.venv/bin/python tools/r9c_body.py --file tla --tracks | .venv/bin/python tools/dbus_r20.py under tla`: 143
  stretches of 14 px or more without metal in both chips on the centre lines; 74 at a drawn contact (a pad's ring),
  65 over a drawn box, diffusion or poly edge (W's and E's are the stretches R41 read; the others are single poly
  rows under the bus pieces), and **four with nothing drawn beneath**, each looked at (`r20_und.png`, 3.2x, four
  shots):
  - x 6769, y 7734-7749 and y 7847-7861 (`rcs_e4`'s long wire, bus line C's continuation, trace line 202): the wire was
    **drawn 6 px west of its body**, so the centre line lay on its west edge line. `tools/px.py row 7600|7741|7854
    6745 6795 3 metal,metal1`: the body is x 6768-6781 in both chips (201-235 in red), plain ground west of x 6763;
    at y 7741 and y 7854 chip 2 has a speck on it and chip 1 is bright. The clean shot's protected strip is pink
    (field) under it, with no box, no pad and no hole. **Moved**: `M 6140,7138 y7084 x6775 y8239 x6732 y8290 w=20`
    (was `x6769 y8228`): the body's bright columns at 23 rows from y 7100 to y 8200 are x 6767-6782, and the jog west
    at its south end has its body at y 8232-8246 (rows y 8236 and 8242 bright from x 6729 to x 6780 in both chips;
    drawn 10 px north of it before). Geometry only; nothing else is drawn within 13 px east of it.
  - thin E, x 2914, y 3856-3881: a lengthwise edge line under E's east half (`tools/px.py row 3868 2896 2932 3
    metal,metal1,acid1b`: E's body bright at x 2908-2911, dark from x 2914 in both chips, the clean shot cream under
    the west half), the west edge of `tl2`'s strip `D 2915,3757:2935,3890`; the green of the clean shot there
    (`tools/eof_greenw.py 2907 2921 3845 3890`: x 2899-2915, y 3848-3861, beyond W's line by 8) is the south edge band
    of the tongue `D 2874,3842:2920,3854`. No pad, no ring, no hole between the lines.
  - thin E, x 2914, y 4222-4238: the south edge of the diffusion `D 2836,4203:2912,4228` / `D 2906,4204:2956,4220`
    crossing under E (a bar across the metal in both chips), with the clean shot green over red on y 4217-4229
    (`tools/px.py col 2914 4196 4250 3 metal,metal1,acid1b,acid`: 109-167/146-180/97-128). `tools/eof_greenw.py 2907
    2921 4200 4245`: one patch x 2901-2938, beyond E's west line by 6 px and its east line by 17: the band along the
    diffusion's south edge, not a hole between the lines (trap 26); E keeps its width, no ring in either metal shot.

### Piece C: Re-read item R105, the margin lines of chip 1's fringed shot at four stretches of thin W

The item: at y 3049-3108, 3669-3714, 4905-4950 and 5231-5276 what lies under W (x 2690-2703) is as wide as W, and
`eof` run 83 leaned on the east line of W's protected margin in chip 1's fringed stripped shot
(`tools/eof_edgepair.py 2682 2713 Y0 Y1 --layers acid1`); `bc3` run 5 showed that an uncovered copy of a box can have
such a line of its own. The control asked for: the same test on copies of each build with no metal over them.

**The copies.** `.venv/bin/python tools/tla_r105.py X0 Y0 X1 Y1 --col 2696` matches a rectangle of chip 2's
stripped shot over x 2100-6500, y 2500-6500 in four orientations and says for each hit whether a vertical metal lies
at W's place.

- **y 5231-5276 (`rcs_in2`'s tie box) and y 3669-3714 (the tie box of `tl1`'s NOR)** are one build (tail from the
  north, box, tab east to the plate; `tla_r105.py 2674 5228 2732 5272`: the second is the hit of 0.91 at offset
  0,-1561). **Three copies with no metal over them** lie in `tl3`'s column, offsets +1042,-1431, +1042,-477 and
  +1042,-1257 (0.73, 0.73, 0.70; `open`: metal on 0-13 % of rows in chip 2 and none in chip 1): the boxes x 3728-3750,
  y 3806-3835, 4760-4789 and 3980-4009. Seen side by side with the two under W in chip 2's two shots
  (`r105_m_acid.png`, `r105_m_metal.png`, 2.7x): the same tail, box and tab, no metal. Placed by the feature
  compared: the box's own lines stand at x 2686 and x 2708 in the clean shot under W and at x 3728-3729 and x 3749
  at the three (`tools/eof_edgepair.py 2686 2708 5237 5266 --layers metal,metal1,acid1b,acid1 --win 4`; `... 3728
  3750 3806 3835 ... --win 5`, and the other two): +1042 to within 1 px.
- **y 3049-3108 (`sl_l3`'s own load tie: tail from the south, the band from the east at the top) and y 4905-4950
  (the wide NOR's node strip's bottom edge and the east end of `tl1`'s gate row)**: **no uncovered copy found**
  (`tla_r105.py 2672 3036 2734 3100 --min 0.62`: the best hit, 0.68, is `tl5`'s mirrored top inverter at offset
  +2334,0, itself under `tl5`'s thin W; `tla_r105.py 2666 4896 2734 4956 --min 0.66`: six hits, five under a metal and
  one of 0.67 that is not a row end). The first search prints 63 hits at 0.62 or more, eight of them `open`; only
  the best was looked at in this run, and review round 22 viewed six of the open ones: none is the build. The search
  covers the top-left logic only and one shot.

**The test** (rows with both lines / west only / east only / neither, of 46 rows; chip 1's fringed shot; the
margin's places x 2682 and x 2714 under W, +1042 at the copies):

| Place | window 3 px (run 83's; `eof_edgepair.py 2682 2713 ...`) | window 2 px (`eof_edgepair.py 2682 2714 ... --win 2`) |
|---|---|---|
| under W, y 5231-5276 | 18 / 9 / 10 / 9: east on 28 | 12 / 3 / 6 / 25: east on 18, x 2712-2716 |
| under W, y 3669-3714 | 30 / 6 / 5 / 5: east on 35 | 17 / 2 / 16 / 11: east on 33, x 2712-2714 |
| uncovered, y 3800-3845 | 5 / 18 / 0 / 23: east on 5 (x 3752-3753) | 0 / 4 / 0 / 42: east on none |
| uncovered, y 4754-4799 | 0 / 23 / 3 / 20: east on 3 (x 3752) | 0 / 5 / 0 / 41: east on none |
| uncovered, y 3974-4019 | 5 / 21 / 0 / 20: east on 5 (x 3752-3753) | 0 / 4 / 0 / 42: east on none |

(`tools/eof_edgepair.py 3724 3755 3800 3845 --layers acid1`, `... 4754 4799 ...`, `... 3974 4019 ...`; with `3724
3756` and `--win 2` for the last column.)

**Reading it.** At this build **the east margin line is the metal's own**: the uncovered copies have a line at the
east place on 3-5 of 46 rows at the 3 px window, all at its inner limit (x 3752-3753: the tail of the box's own east
line, x 3749), and on none at 2 px, where the two stretches under W have it on 28 and 35 rows (18 and 33). It is the
other way round from `bc3`'s `nor17`: there the east line was the box's. **The west line does not discriminate at
3 px** (23-26 rows at the uncovered copies against 27 and 36: the box's west line, x 3728-3729, lies inside the
window) and does so weakly at 2 px (4-5 against 15 and 19). So at y 3669-3714 and y 5231-5276 run 83's reading
stands on a controlled line, in chip 1; what it does not exclude is as before: at y 5231-5276 the east line is
missing on rows y 5253-5265 at 2 px (5 rows running at 3 px), the box's south part, and a break confined to those
rows is not excluded by this test.

**Weaker than the table reads, on the box's centre rows** (review round 22, confirmed here: `tools/eof_edgepair.py
2682 2713 5231 5276 --layers acid1 --rows`). On y 5252-5260 the east line under W stands at x 2710-2711, 2-3 px east
of the box's own east line (x 2708 in the clean shot), not at the margin's x 2713-2715 that the rows north of the
box have (y 5248-5251). And the uncovered copies "lack" the line at the margin's place because their own east line,
x 3748-3749, lies 3 px inside the window's limit: the counts turn on a placement of 2-3 px. A measure that does not
depend on placement says the same, more modestly: the spacing of the two lines in the fringed shot against the clean
shot at the same place (`tools/eof_edgepair.py 2686 2708 5237 5266 --layers acid1b,acid1 --win 4`, and `3728 3750`
with the copies' rows) is 24 against 22 px under W at y 5237-5266 and 25 against 24 at y 3675-3700, where the three
copies have 20-21 against 20-21: the fringed shot's east line stands about 2 px further out under W than the box's
own, and not at the copies. So the control upholds the line on the rows north and south of each box's centre, and on
the nine centre rows of `rcs_in2`'s box it rests on 2 px.

At the other two the control cannot be made, and the line is read against what lies under W at the place itself
(`.venv/bin/python tools/tla_r105.py --rows 2700 2722 Y ...`: chip 1's fringed shot row by row at 1 px, brightness):

- **y 4905-4950**: the east line is found on 39 of 46 rows at x 2713-2715 and is **a minimum of its own**, 9 px east
  of the row end's line: on rows y 4920 and y 4930 the brightness runs 30-31 at x 2705 (the gate row's end), 60-69
  at x 2710, 33-38 at x 2714, 90-115 from x 2718. Two lines with a hump between; the east one is not the row end's.
  It is missing on y 4935-4941, where the ground east of W is dark to x 2721.
- **y 3049-3108**: the east line is found on 37 of 60 rows at x 2712-2714 (50 at the 3 px window), a minimum of
  its own on the rows north and south of the box's centre (y 3055: 24 at x 2712 with 80-87 at x 2702-2706; y 3082:
  35 at x 2713; y 3090: 46 at x 2712). **On the box's centre rows, y 3060-3072, it is not separate**: the minimum
  is the box's own east line at x 2707-2708 (36-38) with a plateau of 41-50 out to x 2715. The three uncovered
  boxes of the standard build are the nearest control for the box alone (upside down, which does not move a
  vertical line; east on none of 46 rows at 2 px), not for the build. On those 13 rows W's metal rests on what
  run 83 and round 20 gave beside the line: the clean shot's cream centre under W, the metal's lines up to the box
  at both ends, no pad and no hole.

**So**: R105's control is made for two of the four stretches and upholds the east line there; for the other two no
uncovered copy exists in the top-left logic, the east line is shown to be a line of its own outside the box's
centre rows, and 13 rows over the centre of `sl_l3`'s tie box (y 3060-3072) stay without a line that is certainly
the metal's (as trap 27 (b) says of such boxes). All four stay `M`, as `eof` run 83 drew them; no connection is in
question beyond the limit already recorded (a break inside a box's own outline rows).

### Ports and ambiguities of run 17

No port added or moved (`ports.d/tla.txt` unchanged). No new ambiguity. Recorded, not decidable: the 13 rows of
piece C's last item.

## Run 18 (2027-01-02 13:23 +0000): Re-read items R24 (run 11's Ambiguities 1 and 3) and R61 (the load ties) for this file

Tom Seddon's session, on Claude Fable 5.2. Three pieces, read as numbers. R24: features in a gap between two
metals dismissed as an artefact of chip 1's clean shot (trap 2) without chip 2's stripped shot: two places of run
11, each read again at the place in both chip-2 shots and with controls of the same kind (pieces `gap`, `halo`).
R61: the load ties that runs 6-9 drew firm on a saddle or a weak line, each by the flank test (piece `ties`).
**No connection changed and no shape moved**: everything stands as drawn. New tools: `tools/tla_r24.py` (`rows`,
`field`: a row where it crosses the gap between two metals, as numbers in four shots, and the same cut where no row
crosses; `halo`: down a thin metal's centre line) and `tools/tla_r61.py` (the cuts of each tie). Views in
`cache/scratch/tla/`: `r24_s1.png`, `r24_c1.png`, `r24_h1.png` (4x, four shots; at that zoom a tie box is a blur,
`r61_n4.png`, so the ties are read from the numbers).

### Piece `gap`: the four rows across the gap between bus lines A and B (run 11's Ambiguity 1; as drawn)

Bus line A is x 3097-3119 and B x 3141-3163; both are there on y 3069-3122, 3179-3597, 4111-4552 and 4806-5204, and
the gap between them is 22 px. Run 11 named four rows with the clean shot's dark bar in it: y 3320-3340
(`rcs_bd3330`), y 3452-3470 (`rcs_bc3460`), y 4929-4947 (`rcs_in1`) and y 5147-5167 (`rcs_e3`).
`tools/tla_r24.py rows 3119 3141 3330 3461 4938 5157` for these, `... 3074 3247 3289 3547 3590 4159 4246 4982` for
the other eight rows that cross the gap, `tools/tla_r24.py field 3119 3141 3204 3310 3420 4905 5110` for the gap
over field, and `field 3119 3141 4540 3114` on the lines of two rows that stop west of the gap (the plate's line,
and the row that ends on A1's pad).

| | clean shot on the centre line in the gap: lowest R; lowest R minus G | chip 2 metal shot, inside (x 3125-3135): R / B | its two edge lines from x 3109 to x 3151 | chip 1 metal shot: R / G | chip 2 stripped shot: centre R; the row's lines in the gap |
|---|---|---|---|---|---|
| y 3330 | 98; -2 | 119-169 / 47-60 | y 3320-3322 and y 3343-3344 | 91-148 / 49-80 | 110; y 3320-3322 (35-49), south below |
| y 3461 | 82; -8 | 121-171 / 43-60 | y 3450-3452 and y 3474 | 120-151 / 53-88 | 137; y 3450-3453 and y 3473-3474 (24-57) |
| y 4938 | 88; 2 | 102-171 / 33-60 | y 4925-4928 and y 4949 | 91-157 / 67-85 | 124; y 4925-4926 and y 4947-4949 (26-49) |
| y 5157 | 98; 4 | 121-167 / 49-60 | y 5142-5144 and y 5165-5166 | 98-151 / 75-90 | 107; y 5143-5144 and y 5165 (27-40) |
| through rows y 3247, 3289, 3547, 4246 (controls) | 73, 94, 96, 68; -18 to 0 | 117-175 / 39-71 | one y each, within 2 px | 110-181 / 50-97 | 131, 124, 76, 142; both lines right across (22-51) |
| rows onto B's pad, y 3074, 3590, 4159, 4982 (controls) | 199-229, salmon right through | 84-174 / 16-61, dark at the pad's ring (x 3135) | the south or north line steps 5-8 px out at x 3135-3151: the pad | 93-172 / 42-95 | a line at the pad's ring, x 3131-3133 (67-85) |
| the gap over field, five places | 62-105; -50 to -16 | 101-173 / 64-91 (78-91 from x 3127) | none | 98-169 / 95-136 | 121-165; no line across |
| no row in the gap, on a row's line (y 4540, y 3114) | 66-101 | ground at the centre, B 62-77 | - | G 81-116 | - |

- **The clean shot's bar is not a mark of these four rows.** It is on every row that crosses the gap between two
  plain metal edges, the four controls as dark as the four (and the field between the rows is darker still, olive:
  the gap's own strip). It is absent only where the row ends on B's pad, whose metal closes the gap. Run 11's class
  strings caught the four at its 3 px grid; the other four have it too.
- **Chip 2's metal shot has each of the four rows through the gap**: orange on the centre line over the whole
  inside (blue 33-60, and 45-60 from x 3127 on, where the gap over field has 78-91; the controls 39-71), no line across it, and the row's two edge lines at one y
  (within 2 px) from under A, across the inside, to under B. A box would be taller than the row there and a break
  would have no lines: at the four rows that end on B's pad the same command shows the pad as a step of 5-8 px in
  one line and a dark ring across the centre line, and on the lines of the two rows that stop west of the gap it
  shows ground. Chip 1's metal shot agrees (green 49-90 on the rows, 95-136 over field).
- **Chip 2's stripped shot, which run 11 had not read there**: the two metals' margin lines stand in the gap at
  x 3123-3127 and x 3137-3141 over the rows and over field alike (red 32-73 and 55-84 on the eight through rows,
  54-68 and 40-63 over field: trap 4), so a row in the gap is a cell about 10 px wide between them. Its red minus green decides
  nothing there (7-49 on the rows, 0-48 over field: the ghost of trap 40). What it does show is the row's own two
  edge lines crossing the gap at the y they have under the metals (red 24-57 in the gap), at the four as at the
  controls, where the gap over field has no line across (`tools/tla_mat.py acid r 3114 3148 2 3308 3352 2`: 127-160
  at x 3128-3132 on y 3308-3314). No outline across a row, and no feature taller than the row.
- **One thing of chip 2's stripped shot alone, at y 3330**: the row's bright part in the gap is 6 px tall (y 3326-3330, red
  92-127) where the other three rows' and the through row y 3247's is 10-12 px, and the 8 px south of it (x 3128-3136,
  y 3332-3340) are dark, red 44-76, so that the tool finds the "south line" at y 3334 at x 3129-3131
  (`tools/tla_mat.py acid r 3114 3148 2 Y-16 Y+16 2` at each row). Both metal shots have poly on those pixels (chip 2 red
  129-157 with blue 39-50 and the south edge line unbroken at y 3342-3344 across the gap; chip 1 red 100-167,
  `tools/tla_mat.py metal b`, `metal1 r` over x 3120-3142, y 3318-3346), and the clean shot has the same bar there
  as on the controls. Read as residue on chip 2's stripped die (Ambiguity 1 below). It is not alone (review round
  23): the control row y 3547 is darker still in that shot (centre 76), and the same gap has a dark patch over plain
  field at (3126-3138, 4521-4533) (red 39-62, where chip 2's metal shot has ground, blue 77-85).

**So**: the four rows run through the gap, as drawn; the bar is the gap's own in the clean shot, and neither
chip-2 shot has anything there but the row.

### Piece `halo`: the halo under the thin metal x 2283 at y 2775-2815 (run 11's Ambiguity 3; as drawn)

The metal is `rcs_u3288`'s (`M 2576,2727 x2283 y3126 w=12`), north of this file's region. `tools/tla_r24.py halo
2283 2756 2832 --step 4` down its centre line, `halo 2283 2836 2990 --step 8` on the same metal further south, over
field, and `halo 2283 3090 3132 --step 3` across its contact (2283,3112).

| | clean shot | chip 2 stripped shot | chip 2 metal shot: R, width | chip 1 metal shot: R, width |
|---|---|---|---|---|
| the halo, y 2776-2812 | green, 138-168/160-177/72-88 (pink 188-202/106-134 at y 2756-2768 and y 2824-2832) | 151-165/116-135/71-107, red over green by 25-43 | 172-215, 7-11 px | 167-210, 9-11 px |
| the same metal over field, y 2844-2964 | pink, 187-198/115-125 | 131-171/93-139, red over green by 11-50 | 175-226, 9-12 px | 179-214, 9-11 px |
| its contact (2283,3112) | a hole, 113-169/135-172 on y 3111-3126 | pale and neutral, 169-186/176-184 on y 3111-3120 (red minus green -10 to 5) | a ring (61-118 on y 3096-3108), a centre, 12-15 px wide at the pad | the same ring (60-88) |

The halo is on chip 1's stripped die and nowhere else: chip 1's fringed stripped shot has it too (review round 23;
`tools/px.py col 2277 2764 2824 6 acid1`: red 111-155 over green on y 2776-2812, green over red above and below),
chip 2's stripped shot has the metal's ghost there as over field (no pale patch), and both metal shots, chip 1's
included, have the metal at its own width with no ring and no dark line across it (no edge of anything underneath,
which a contact would need to land on; `r24_h1.png`). At its real contact the same command shows ring, widening and
hole in every shot. An artefact of chip 1's stripping, as run 11 read it. (Chip 2 has a dim spot of 10 px on this
metal at y 2828-2837 in both its shots, south of the halo; chip 1 is bright there; no ring, no widening.)

### Piece `ties`: the fourteen load ties of runs 6-9 by the flank test (R61; as drawn)

R61 asks for one check of each tie that was drawn firm on a saddle or a weak line: the entering diffusion's own
edge line on the flanks of the box against the same rows or columns where it enters, or, for a tail as narrow as
the box, the tail's free end on the same columns. `tools/tla_r61.py` holds the cuts of each tie and prints them in
four shots (`tools/tla_r61.py NAME ...`; `cut y|x ...` for a cut of one's own; `--ch rg` for red minus green). Red
of the clean shot / chip 2's stripped shot unless said; a heavy line is an outline (25-90), a saddle 110-165.
(Run 10's two boxes are `tl1_ub`'s, read by `tl1` run 14.)

**The six standard ties** (`c1`, `u3288`, `cond`, `cond_n`, `in3` under thin E, and `in2` under thin W): the tail is
as narrow as the box, so there are no flanks. The cut runs down the tail's centre (x 2917-2923; `in2`: x 2694-2700)
from its plain part through the box to the tail's free end below the box.

| tie (box) | clean shot: the two lines across the tail at the box's top | its free end, same columns | chip 2's stripped shot: the two lines | its free end |
|---|---|---|---|---|
| `rcs_c1` (y 3155-3182) | 158-164, 128 | 44-45 | 96-101, 95 | 53 |
| `rcs_u3288` (y 3328-3355) | 144, 122 | 46 | 87, 92 | 52 |
| `rcs_cond` (y 4629-4655) | 155-161, 135 | 47 | 82, 88 | 50 |
| `rcs_cond_n` (y 4804-4830) | 156, 137 | 53 | 89, 89 | 45 |
| `rcs_in3` (y 5237-5264) | 159, 127 | 40 | 93, 85 | 51 |
| `rcs_in2` (y 5237-5266, under W) | 152, 132 | 50 | 46, 54 | 47 |

In the clean shot every one has the tail at 190-205 down to the box, two saddles (the box's rim and the tab's top
edge, 8-10 px apart, tan between them), the centre at 200-212, then one heavy line of 8-10 px (40-56) and pink field
after it (red minus green 50-65, where it is 14-50 all the way from the tail into the centre: `--ch rg`). The free
end is what a tail that stops looks like, on the same columns; nothing like it lies between the tail and the centre.
Chip 2's stripped shot says the same at the five under E (82-101 against 45-53). **At `rcs_in2` it does not**: under
W that shot is dark along the whole tail (90-157 on its plain part, red minus green falling to -9 there), and the
two lines are as dark as the free end; `in2` stands on the clean shot (and on being the build of the other five).

**The four boxes on a plate's edge with a tongue from the side.** The cut runs along the tongue's rows and along
the rows beside them.

| tie | the entering diffusion's edge line, on the flank | the same columns on the tongue's rows |
|---|---|---|
| step gate (box 2858-2886, 4962-4986; the strip's west edge x 2884-2890; north flank y 4949-4955) | 34 / 60; chip 1's metal shot 41 (x 2890); chip 2's 58 | 167-187 / 87-108; chip 1's 93; chip 2's 49-56 |
| `rcs_bc3460` (box 2868-2900, 3836-3859; the strip's west edge x 2914-2916; flanks y 3824-3832 and y 3863-3873) | north 84 / 74-80, south 85 / 72-76 | 203-206 / 187-189 |
| `tla_w3505` (box 2712-2748, 3250-3277; the tail's east edge x 2712-2716; north flank y 3236-3247) | 57-92 / 44-53 (x 2714-2716); metal shots 32-39 and 37-52 | 165-195 / 82-110; metal shots 44-67 and 61-76 |
| `rcs_w2` (box 2712-2748, 5074-5099; the tail's east edge x 2712-2716; north flank y 5060-5071) | 66-110 / 47-61 (x 2714-2716); metal shots 32-39 and 39-53 | 169-196 / 83-100; metal shots 42-68 and 61-77 |

- `rcs_bc3460`'s passes on both flanks in both stripped shots (the metal shots have E's metal there). The other
  three have one flank: at the step gate the rows south of the box are the dark band between box and plate, and at
  the two boxes below a plate the tail ends with the box's bottom line.
- The step gate's passes in the clean shot, weakly in chip 2's stripped shot, and **not in chip 2's metal shot**,
  which has one dark band x 2880-2888 on the box's rows (the ring's line beside the strip's edge; run 7 said so).
  **Chip 1's metal shot does not count** (review round 23): its line stands further west on all the box's rows, the
  rows of the box's walls included (`tools/tla_mat.py metal1 r 2876 2896 2 4952 4992 4`), so "93 against 41" at
  x 2890 is not the tongue's. What is the tongue's own: chip 2's stripped shot at 1 px (`tools/tla_r61.py cut x 2878
  2894 4972 4979 --step 1 --layers acid,acid1`: 104-113 at x 2886-2888 and 89-92 at x 2889-2890 on the box's rows,
  60-65 on the flank) and chip 1's fringed shot (71-86 against 29-40). At the two boxes below a plate chip 2's stripped shot has W's ghost line at x 2709-2712 on
  every row, field rows included; the columns x 2714-2716 are clear of it.

**Four entered from the north or the south.**

- **`rcs_n4200`** (box 2900-2940, 4168-4197; a neck x 2921-2936 up from the strip y 4204-4220). Along the strip's
  top edge, y 4199-4202 (`tools/tla_r61.py n4`; `tools/tla_mat.py acid1b r` and `acid r 2900 2954 3 4182 4216 2`):
  west of the neck, x 2898-2916, a line (58-110 / 27-57); on the neck, x 2920-2936, none (108-169 / 83-156); east of
  it, x 2940-2954, a line again (40-60 at x 2940-2944 / 28-62). Both metal shots have the line on the east flank
  (33-58, 40-52 at x 2946-2951) and 78-91, 68-76 on the neck's open part (x 2930-2934) at y 4200; on the line's own
  rows, y 4202-4204, they read 65-75 and 63-77 there against 34-37 and 46-48 on the flank (`tools/tla_r61.py cut x
  2896 2954 4202 4204`; review round 23): half weight, not absent. Under E they say nothing.
  The neck's own two edges run up from the strip to the box (clean shot: x 2915-2918, 52-92 on y 4190-4200; x
  2939, 46-60). What crosses the neck is the box's own bottom line, 6-8 px north of the strip's edge (y
  4190-4194: a saddle of 112-138 in the clean shot, 42-69 in chip 2's stripped shot, as heavy there as the box's
  other sides: trap 24). **Passes on both flanks in both stripped shots**: more than run 7 had, which read the neck
  from the clean shot alone against "two weak lines" in the other. One of those, at y 4205, is E's ghost margin
  line (x 2927-2930 on every row from y 4206 to y 4216), not a line across.
- **`sl_l3`'s** (box 2685-2710, 3052-3076 under W, open south onto the strip). The strip's top line, y 3072-3078:
  west flank (x 2675-2680) 38-41 / 30-36, east flank (x 2712-2720) 41-42 / 44-46; under the box (x 2692-2700)
  132-134 / 91. Chip 1's metal shot: 32-39 on the flanks, 106-119 under the box; chip 2's is dark under W there
  (57): run 16's "half-weight". Passes on both flanks in three shots.
- **The selector's** (box 2712-2759, 3334-3362; the tail x 2716-2729 up from the strip, in the open). Down the tail
  (x 2719-2726) no shot has a line where it meets the box's south side, y 3358-3366: 75-88 on y 3362-3366 (the tail itself 81-84)
  / 98-106, and 93-107, 81-95 in the metal shots (the box's interior there 100-103, 84-92). The box's north side,
  which faces field, on the same columns: 34-43 / 34-43 / 27-28 / 31-37. East of the tail (x 2739-2749), where the
  stem's poly comes in, the south side has its two lines (45-54 and 63-68 in the clean shot, 39-61 and 59-82 in
  chip 2's metal shot). Passes in all four shots.
- **`rcs_u3425`'s** (box 2898-2935, 3478-3501; the node's column, as wide as the box, from the north). Under E the
  clean shot has a line across the column at y 3478-3482 (94-124). It runs from x 2903 to x 2921 and no further:
  at x 2922-2927 the column goes into the box without it (140-168 on those rows; 142-186 from y 3476 to y 3496,
  red minus green 7-34, no pink), where the box's bottom line, on every column, reads 36-68 with ground after it
  (`tools/tla_mat.py acid1b r 2894 2942 3 3464 3510 2`). The line is as long as the arm (`P 2888,3484:2920,3497`,
  whose east end is the weak line down x 2921 inside the box): the arm's top edge on the diffusion, as the tab's
  at the standard ties. Chip 2's stripped shot has the same line at 79-94 against 41-67 for the bottom line, and
  E's ghost over x 2924-2930. Passes in the clean shot, on the columns east of the arm's end.

**So** all fourteen stand as drawn, each with the control R61 asks for. Where a shot does not carry a tie it is
said above (`in2`: chip 2's stripped shot; the step gate: chip 2's metal shot). What no cut shows is what runs 6-9
could not either: poly through a box's own dark band.

### Ports and ambiguities of run 18

No port added or moved (`ports.d/tla.txt` unchanged).

1. **The dark south half of `rcs_bd3330`'s row in the gap, in chip 2's stripped shot only** (x 3128-3136,
   y 3332-3340): read as residue, on both metal shots. It is the one place of the four where a chip-2 shot has
   something the other three lack (a control row, y 3547, and a patch of the gap over field have the like). If the row were narrowed or cut there, both metal shots would show an edge line
   inside the row; they show its south line at y 3342-3344 and poly north of it.
2. **`rcs_in2`'s tie in chip 2's stripped shot**: under W the two lines across the tail at the box's top are as
   dark as the tail's free end (46, 54 against 47). The clean shot carries the tie (152, 132 against 50, tan
   between). If the tail stopped short of the box, `rcs_in2`'s load would have no tie.
3. **`rcs_n4200`'s neck, its colour in the clean shot**: on y 4192-4196 the neck (x 2921-2930) is pinker (red
   minus green 38-64, red 137-199) than the strip below (3-33 on y 4206-4212 at x 2924-2927), near what field
   under E's margin reads north of the box (45-81). Read as diffusion all the same: field there would have the
   strip's top edge south of it, and that line is absent on the neck's columns in both stripped shots and heavy on
   both flanks.

## Run 19 (2027-01-02 14:14 +0000): Re-read items R28 (the places where this file's wires cross into other blocks) and R41 (thin metal E)

Tom Seddon's checkout, Claude Fable 5.2. Re-reads: nothing new is drawn. Views: `cache/scratch/tla/r28/`.

### Piece `r28`: the fifteen places where a wire of this file crosses into another block (R28, trap 25; as drawn)

`.venv/bin/python tools/r28_sheets.py --control --out cache/scratch/tla/r28` (what a false end looks like), then
`--prefix tla` (`tla-1.png`: fifteen places, six metal, nine poly). The sheet at 1.4x sorted them; each was then read
on a view of its own (`p1.png` to `p15.png`: 4x for the metals, 5x strips of 210 x 52 px for the rows, three shots
each) and by the measurements below. The question at each: is it one wire for 100 px on both sides of the port, or
does the drawn wire end short and another go on?

| # | Net, layer, port | What was read | Result |
|---|---|---|---|
| 1 | `rcs_e3` M (4330,2728) | `tools/t.sh tla tl5_tracks.py h 2728 4215 4445`: metal in both chips from x 4305 to x 4445 without a stretch of 8 px; west of it only the pad's ring (x 4284-4304) and the hole (4278). `p1.png`: the pad (4270,2725) with its poly from the west, the metal east of it with both edge lines through | one metal across the port |
| 2 | `rcs_mn3852` M (4233,2852) | `tl5_tracks.py v 4233 2740 2965`: the hole of the top pad at y 2857, its south ring y 2862-2876, metal on south; north of the pad no metal for 78 px (y 2774-2851). `p2.png`: the pad with a contact in three shots, `tl3`'s poly arriving from the west; the pad 90 px north (y 2768) is another wire's, a poly row and field between | the metal's real top end, on its pad; nothing goes on north |
| 3 | `rcs_bd3330` M (3239,4390) | `tl5_tracks.py v 3239 4275 4505`: metal to y 4353, ring y 4354-4371 (18 px), hole y 4375, no metal south of y 4382. `p3.png`: the bright body runs onto the pad's north ring; contact in three shots; `tl2`'s poly leaves west; open ground south | ends on the pad, arriving from the north |
| 4 | `rcs_mv` M (4192,4748) | `tl5_tracks.py v 4192 4635 4860`: metal to y 4719, ring, hole y 4745; then 58 px without metal in both (y 4748-4805) with open ground in the clean shot (28 px at y 4778), and a second pad's hole at y 4809. `p4.png`: two pads end to end with a window of bare ground between; `tl3` draws them as two (`C 4192,4743`, `C 4190,4808` with `M 4192,4800 y5895`) and nothing between | ends on the pad (4192,4743); the metal south of it is another, as drawn |
| 5 | `r3_hi_zero` M (2914,5400), thin E | body centre x 2914-2916 (`px.py row 5345` and `5440 2896 2932 2 metal,metal1`). `tl5_tracks.py v 2915 5285 5515`: only bars of 9-12 px where the four rows cross (y 5312, 5334, 5355, 5378, 5398, 5420, 5442, 5465); one chip alone fails for 21 px (chip 2, y 5355-5375) and 20 px (chip 1, y 5441-5460), the other bright there; no hole. `p5.png`: both edge lines and the clean shot's protected strip (pink over field, cream over the rows) unbroken | one metal across the port |
| 6 | `c4l3_co` M (2871,5975) | below | one metal across the port; the 42 px dark at the port are a pass over `tl2`'s tie box |
| 7 | `rcs_c1` P (2330,2986) | `p7.png`: from the pad (2412,2986) west under two bus metals to the corner (2265,2986), where `tl1`'s column goes north. The clean shot has a dark ring in each gap between the metals (x 2302-2311, x 2344-2353); there both metal shots have the row's orange: `px.py row 2986 2296 2360 3 metal,metal1,acid1b`: chip 2 148-161/86-124/47-61, chip 1 143-180/69-106/35-56 | one poly |
| 8 | `rc_l3` P (3400,3246) | `p8.png`: the row to `tl2`'s pad (3452,3246). Gap x 3386-3398, 5 px west of the port: chip 2 134-169/96-129/49-59, chip 1 141-165/76-94/44-52 (`px.py row 3246 3380 3436 3 ...`); cream under the metals on both sides | one poly |
| 9 | `rcs_x1` P (3400,3547) | `p9.png`: the row to `tl2`'s corner (x 3446-3470), where it turns north. Gaps x 3386-3398 and x 3428-3440: chip 2 128-172/86-127/41-55, chip 1 113-163/59-93/37-53 | one poly |
| 10 | `rcs_a2` P (3400,3761) | `p10.png`: the port lies in an open stretch x 3385-3440. `px.py row 3761 3382 3446 4 metal,metal1,acid`: flat orange from x 3386 to x 3438 in all three (chip 2 133-157/98-122/51-69; stripped 130-149/108-126/56-71), no line across | one poly |
| 11 | `rcs_x1` P (3400,4240) | `p11.png`: open row to `tl2`'s corner (x 3400-3426, north). `px.py row 4240 3382 3414 4 metal,metal1,acid`: flat from x 3390 | one poly |
| 12 | `tla_w3417` P (4520,4461) | `p12.png`: from the pad (4410,4460) east under four bus metals and on in the open. The port lies in a gap (x 4512-4524, a ring in the clean shot): chip 2 132-154/79-118/39-52, chip 1 133-170/66-88/30-43; bare ground in the same gap 21 px north (`px.py row 4440 4506 4533 3 ...`): 166-174/131-155/81-85 and 150-156/125-137/79-92 | one poly |
| 13 | `amr_eq_r3` P (2300,5632) | `p13.png`: pad (2239,5632), neck, under the metal x 2277-2292, open row east. `px.py row 5632 2262 2322 3 metal,metal1,acid1b`: the clean shot cream from x 2262 to x 2301 (under pad and metal), open poly from x 2304; chip 2 orange on both sides of the metal (129-141/74-119/33-54 west, 153-169/97-117/53-59 east). The lines at the metal's east edge lie at x 2295-2298 in the metal shots and x 2304 in the clean shot, with poly in the other shot at each (trap 32) | one poly |
| 14 | `sl_l3` P (3566,6412) | `p14.png`: an open row, two edge lines and nothing across in three shots over 210 px | one poly |
| 15 | `c4l3_co` P (3169-3187,6585) | `p15.png`: pad C (3175,6542) with its contact, the neck south onto `ur`'s blob, the next metal beginning at y ~6580. `px.py col 3178 6552 6600 3 metal,metal1,acid1b`: orange on y 6564-6573 in both metal shots (chip 2 111-140/83-118/40-46) between the pad's ring (y 6552-6561) and the next metal's end (y 6576-6579); the clean shot cream with the gap's bar at y 6567-6573 (run 13's reading, review round 15) | as drawn: the neck is poly, the two metals are two |

**Place 6, `c4l3_co`'s thin metal at the port (2871,5975).** This file's `M 2871,5488 y5975` hands over to `tl2`'s
`M 2871,5970 y6350`, and exactly there `tools/t.sh tla tl5_tracks.py v 2870 5860 6090` has no metal in either chip
for 42 px (y 5976-6017; the clean shot's red minus green under 24 for 28 px at y 5996, minimum 4). Under it lie the
neck of `tl2`'s load plate (`P 2868,5976:2892,5990`) and its tie box (`B 2868,5988:2897,6008`): trap 27's case, which
`tl2` drew as plain metal (`notes/blocks/tl2.md`: "R41's subject"). Read here by trap 27's last paragraph:

- The metal's body on a plain stretch (`px.py row 6040 2852 2892 2 all`): bright x 2864-2878, edge lines x 2860 and
  x 2882-2884; the clean shot pink from x 2862 to x 2884.
- On the box's rows (`px.py row 5996` and `6004 2852 2906 2 all`) the box lies **east** of the metal's centre: in the
  clean shot its west outline is x 2874-2878 and its cream centre x 2880-2892. So the metal's east two thirds lie on
  the box's outline band and are dark, and its west third lies over field: a bright sliver x 2864-2866 in both metal
  shots, and protected pink x 2860-2866 in the clean shot.
- Down that sliver (`px.py col 2865 5962 6024 2 all`; `px.py col 2863 5962 6024 2 acid1b,acid1`): the clean shot is
  protected on every row from y 5968 to y 6024 (cream over the plate's neck to y 5976, pink 176-200/96-142/91-133
  from there on; open field 12 px west is 69-122/76-112/47-63). Chip 1's metal shot has the sliver without a break
  from y 5984 to y 6024 (132-174/120-167), brighter than the same columns on the plain stretch (110-151); chip 2's
  has it on y 5968-5976 and y 5986-5998 (164-184) and dimmer on y 6000-6018 (117-166). The one stretch dark right
  across in both is y 5977-5984, 8 px: the plate's end line (y 5978-5982, `tl2` run 7).
- The two edge lines (`tools/t.sh tla eof_edgepair.py 2860 2882 5960 6022`): both on 63 of 63 rows in chip 2 and on
  58 of 63 in chip 1 (longest run without both: 3 rows), at x 2860 and x 2882 as on the plain stretch (`... 6022
  6060`: 39 of 39 and 29 of 39). Controls: the same test on the clean shot, which has no metal (`--layers acid1b`):
  the west line on no row, a line near the east place on 9 rows at x 2879, 3 px inside (the box's own); the pair
  moved by 5 or 8 px either way (`--shifts="-8,-5,-3,3,5,8"`): both lines on no row. The rows dark right across
  (y 5959-5967, y 5977-5984) count as found and are not evidence (trap 27). The west line lies over field, 12 px
  west of the box's outline, so it is the metal's own; the east line cuts the box's cream centre short by 6 px in
  both metal shots (centre from x 2886 there, from x 2880 in the clean shot).
- No pad and no contact: the lines' spacing is 23 and 22 px as on the plain stretch, with 25 px or more on 1 and 3 of
  63 rows; on this metal's pad A (2870,6370) it is 27 px with 15 and 21 of 37 rows (`eof_edgepair.py 2860 2882 6352
  6388 --brief`), and the views show no ring. The clean shot's near-neutral strip on the centre line is 2 px wide
  (x 2870: 111/114/91, its neighbours 140/137/107 and 94/84/88: the sliver of the box's ring), where pad A's hole is
  10 px of green over red (x 2868-2878, by 2-24; `px.py row 5998 2860 2886 2 acid,acid1,acid1b` against `row 6370
  2858 2884 2 ...`); chip 2's stripped shot has the pale ghost of the metal over field at x 2864-2868 and the box's
  dark red line east of it, no pits.

So the metal runs through the port in one piece, without a contact on the box. Nothing changed; what this says for
`tl2`'s line is in the handoff (R41 names `tl2`'s thin metals).

### Not done

- Nothing of the file's own is undrawn. Done for this file: R16, R20, R105 (runs 15-17), R24 and R61 (run 18), and
  earlier R29, R30, R38, R39, R40, R42 (runs 2-12).
- **Next: R28 for this file** (the places where its wires cross into other blocks: `tools/r28_sheets.py --control`,
  then `--prefix tla`; a doubtful one at 4x in the chip-2 shots). It is the one open re-read item that still names
  this file with work in it. R12 and R41 name it for thin E's ten `?M` (below).
- Not decidable from these photos: thin E's ten `?M` stretches (AMB-032); the two edges of run 14's Ambiguity 1; W's
  metal on the 13 centre rows of `sl_l3`'s tie box, y 3060-3072 (run 17, piece C: no line there is certainly the
  metal's; drawn `M` on the clean shot's protected centre and the lines at both ends); poly through each tie box's
  own dark band (runs 6-9, run 18).
- Geometry, seen in run 17 and not redrawn: thin E's body lies at x 2906-2912 on y 3800-3870, where its east half is
  dark over a lengthwise edge (drawn x 2907-2921); the metal of the pad (4192,3413) is drawn from y 3416, 3 px south
  of the contact's centre (joined all the same).
- Seen by review round 21, not drawn: `rcs_w2`'s rail-gate row is channel-bright in the clean shot at x 2655-2664,
  east of its channel's edge (the node's diffusion may run about 10 px under the row there; field south of it, so no
  device).
- For `ur` (not this package's): `sl_l3`'s metal from its pad through the 4-bit rows (R44); the chain column's
  strips; the slave clock's column 14 px east of its drawing; its rails' x at their top ends (run 14, Ambiguity 2).

## Corrections (coordinator, from the handoffs of `tl1` runs 6-9, `tl2` run 6 and `tl3` runs 14 and 22, 2026-11-29)

- Run 12, R39's views ("At the driver of `clk_tl` a thin metal x ~2685-2710 runs north-south between the two rails
  with no outline: it is `larr`'s ground, the left column beside the upper rows"): it is the MA force line,
  `rst_ma` = NOT `rst_n`, drawn by `tl1` runs 6-8 from a pad (2697,7780) south (thin metal x 2690-2703; its
  stretch over the tie of `clk_tl`'s load, y 7889-7945, is `?M`: AMB-069). Not a supply.
- The tie of `clk_tl`'s load (`D 2700,7890:2725,7930`) reads red in chip 2's stripped shot at x 2692-2707,
  y 7910-7940, so it reaches further west and south under that thin metal than it is drawn (`tl1` run 6,
  `tools/textmap.py 2668 7862 2746 7954 3 --acid`). Geometry; not looked into further; the file is not edited.
- Run 10, "The two tie boxes of `tl1_ub`": the "line at x 2685" between the two half-bright patches of the box in
  the metal shots is thin W's own west edge line (it runs all along W, also over the node box at y 4659); the patch
  west of it is the tab's poly on bare silicon, the patch east of it the box's interior (`tl1` run 9). Nothing drawn
  here depends on it; `tl1` now draws its six ties firm at their own places (AMB-026).
- Run 6, the table of thin E's uncertain stretches, row "y 4291-4337 ... the tie box of `rcs_bd3330`'s load
  (`tl2`)": what lies under E there is the **node box** of that unit; the tie box is east of E, in the gap to R3
  (2927-2948, 4304-4326; `tl2` run 6, piece `t2`, drawn firm). E's east half is dark there (bright only x 2906-2912
  at y 4316 in chip 2). The `?M` itself is not affected.
- AMB-022 (`?P 2928,3531:2944,3547`): `tl3` run 14 made the mirror-image join in `tl3` firm by the hue of the dark
  band between the foot and the box's centre (poly-orange, green over red 0.4-0.7 in the metal shots, against
  0.87-1.04 where a dark gap holds field) and by there being no room for a separate poly end (15 px needed, 12.5
  seen). The same test may carry this join; here thin E and the strap lie over the box, and review round 16 of
  `tl3` found one look inconclusive. Not done.
- Geometry (`tl3` run 22; not edited): the contact `C 4030,3348` on the middle cluster's east rail lies about 6 px
  south of the hole and bright centre (4028,3342) (`tools/t.sh tl3 textmap.py 3990 3288 4059 3366 3`); same box.

## Corrections (coordinator, from the handoff of `eof` run 83, 2026-11-30)

- The foot of `rcs_u3425`'s second gate ("drawn `?P`", runs 5 and 12) and thin metal W ("drawn uncertain", runs 9,
  10 and 13; the Ambiguities on W; "not decidable from these photos" in Not done): **the twenty items are firm since
  `eof` run 83** (`trace/tla.txt`, commits 240544dd and f5f44837: `?P 2928,3531:2944,3547` -> `P` and nineteen `?M`
  -> `M`, no coordinate changed; comments 4e7a9134; `notes/blocks/eof.md`, "Run 83"; review rounds 98 and 99, no
  findings that change a connection). `rcs_u3425` = NOR(`rcs_b1`, `rcs_bc3460`) and `sl_l3` = NOT `rcs_u3288` are
  FIRM. AMB-022 is resolved; AMB-033 is resolved as read.
- The foot: decided by the dark band's width (10 / 9 / 5 px in chip 2's metal shot, chip 1's and the clean shot,
  against 8 / 7 / 5-6 px for the lone outline of a box of the same build that faces field, `rcs_n4200`'s, with 5 px
  of field after it that every shot resolves), not by the hue test that the correction of 2026-11-29 above proposed:
  that was tried and does not separate here. Not seen, as at any buried contact: poly inside the outline.
- W: on seven boxes as wide as the metal (y 3049-3108, 3669-3714, 4905-4950, 5231-5276 and the three `tl1_ua` tie
  boxes) no line is certainly the metal's own on the centre rows; continuity rests there on the clean shot's
  protected centre, no pad and no hole (`eof`'s Ambiguity 273; trap 27's last paragraph).
- At the three places of `tl1_ub`'s tie box the box is not "west of W": it reaches x ~2691 and W's west edge line
  crosses its interior (review round 99). No contact, as this block drew it.
- Thin metal E's ten `?M` (AMB-032) are untouched, among them its stretch over the tie box of `rcs_b1`'s load plate.
  The older comments beside the nineteen lines ("drawn uncertain", "... only through `?M`") are left as this block
  wrote them, under `eof`'s dated block.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- Run 13 ("this file draws none of the chain column's metal strips"): `ur` draws the one that begins on the top row (run 2); it ends free at y ~8505, and
  10 px of open poly lie between it and the pad (3175,6542).
- `r3_hi_zero`, the select of the step logic's selector, is NOR(`r3_b4_q`..`r3_b7_q`), firm (`amr` run 2): it passes `c4l3_co` when R3's high nibble is zero.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Geometry, not changed (`busl`'s reviewer, round 20): the jog of line 217 of `trace/tla.txt` (x 6471-6558) is drawn on y 9849; the metal's body is y 9833-9850.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- Geometry, not changed (`bw` run 2): the step gate's output box `B 3042,5012:3071,5049` reads about y 5008-5042; `rc_stepreq_n`'s row enters it either way.

## Corrections (coordinator, from the handoff of `tl1` run 11, 2026-12-27)

- Geometry, not changed: the VCC contact `C 2812,4615` on R2 is an elongated ring in both metal shots, about x 2790-2822, y 4540-4630; the drawn square is its south third. The same VCC diffusion and the
  same rail lie under all of it.
