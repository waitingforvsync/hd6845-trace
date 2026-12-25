# tcw: the gate column west of the island (x 6380-6760, y 2500-4450)

## Status

Every gate of the column is traced: 32 transistors in `trace/tcw.txt` (plus the pull-downs in
`trace/fld.txt`), and every equation of the column is firm by `tools/unsure.py --equations`. One
uncertain item is left (Not done), read three times and not provable from these photos.

- **South end, y 3630-4450** (runs 2, 6, 7): the latch `fld_a_in` / `tcw_o3820` with both loads,
  the inverters `fld_y_b` = NOT `tcw_c` and `tcw_b` = NOT `tcw_c` (east of the rail at
  y 3630-3750), and the last inverter, which drives the row `tc1_x1_u`. The latch is a D latch on
  `tcw_c`: open while `rst_ck` is high (`fld_a_in` = `tcw_c`, `tcw_o3820` = NOT `tcw_c`), holding
  while it is low; `rst_c` forces `fld_a_in` low. The last inverter's input, the lower bus metal
  at x 6362, is `tcw_o3820` (buried contact (6467,3833)), so the row `tc1_x1_u` = NOT
  `tcw_o3820`. Run 7 read the tie of `tcw_o3820`'s load at its place (the box (6585-6609,
  3789-3820), firm now, so `tcw_o3820` and `fld_a_in` are firm) and `tcw_b`'s thin metal across
  the box (6449-6485, 3816-3850) (one metal, firm now).
- **y 2690-3620** (runs 3-6): four gates and an inverter that together are a master-slave toggle
  flip-flop (believed, from the equations; section "Run 5"), all five equations firm.
  `tcw_m6320` changes at each falling edge of `lc3_w9947`; `rst_c` puts it low. `tcw_o3240` is
  `tcw_o3240`. One `?P` is left there (the last 10 px of `tcw_o3240`'s poly L into its load's tie
  box).
- **y 2500-2690**: nothing of this package (run 6): the rails' ends and the four lines of R8,
  which `tc1` and `tl6` draw; no gate.
- **The bus metals x 6205-6420** (R20, run 6): all seventeen pads are contacts.
- **Widths (R23)**: every pull-down under the rail is read for a second part beside the rail
  (runs 5-7): stretch B's stacks and the stack of `tcw_o3820` at the gates of `tcw_c` and `rst_ck`
  have one (drawn); its third gate and the last inverter have none (run 7).

Views of the serial work of 2026-11-16 are in `cache/scratch/rax/`; the runs' own in
`cache/scratch/tcw/`.

## What the block is

One column of random logic, about twenty gates by the survey, built like the step-logic
clusters of the top-left block: pull-down stacks under a ground rail (x 6505-6560), each
with a load towards the supply rail x 6690-6740, inputs arriving from the west on pads
with thin vertical metals (x 6276, 6319, 6403, 6465, 6645 ...) and on horizontal polys.
`tools/findcell.py` with the cells traced so far finds no copy of any of them here
except three weak matches of the small inverter of `fld` (scores 0.68-0.74 at
(6572,3535), (6572,4143), (6572,4273)). So it has to be traced gate by gate.

Why it matters: the two sources of row address bit 0 in interlace sync and video, and
the R9 comparator's bit-0 inputs, come out of this column (`notes/blocks/fld.md`), and
the bundle that carries R9's match passes it (`notes/blocks/r9m.md`). The field
(odd/even) flip-flop is expected here.

## Traced

### AND-OR-invert at y 3690-3905 (extracted)

    tcw_o3820 = NOT( fld_a_in OR (rst_ck AND tcw_c) )      (third input identified in run 2)

(2026-12-22, review round 6: the column's active area also runs west of the rail, x 6479-6500,
y 3714-3838, so the gates of `tcw_c` and `rst_ck` are about 66 wide; "Run 6's review".)

Under the rail one diffusion column: rail contact (6512,3708) | gate `tcw_c` (y 3732-3750)
| node | gate `rst_ck` (y 3777-3795) | output | gate `fld_a_in` (y 3845-3863) | rail contact
(6535,3905). The output node has an arm east (y 3808-3836) to a load whose gate poly is
one piece with a pad (6648,3785) above it; the pad's tail goes west and down onto the arm
(buried contact; drawn `?B` until run 7, 2026-12-22, which read it at its place: the box
(6585-6609, 3789-3820), firm, section "Run 7"). From the pad a thin metal runs south along x 6645 to a pad
(6646,3986): the output's way out. That pad's poly gates a pull-down of `fld_a_in` (run 2).

- `tcw_c` and `rst_ck` are the same nets as two of the three inputs of the group below:
  their thin metals (x 6319, x 6403) end on pads at (6318,3740) and (6400,3788), and from
  each pad the poly goes east as a gate of this stack. So neither net is driven here;
  their drivers are further on (each also has a poly going west from its lower pad, along
  y 4130 and y 4000).
- The third gate: a short poly that widens south-east of the rail at (6570-6625, 3850-3900).
  Run 2: it is `fld_a_in` (tied to that node at (6590,3912), and the gate of its load).

How sure: class map (poly over channel at the three gates, diffusion between, both
contacts), one 2.8x view in two shots, the load and its pad at 5.6x in both stripped
shots. The supply assignment of the two rails is the layout rule (AMB-014).

### The group at y 3940-4200 (in `trace/fld.txt`; pull-downs only)

`fld_a_in` low through `rst_ck` AND `tcw_b`; `fld_y_b` low through `tcw_c`. Their loads, and a
third pull-down of `fld_a_in`, were found in run 2 (below).

## Read, not drawn (2026-11-16)

**Class map check.** `tools/wl_px.py` at known spots of the traced gate gives, for the sum
of red minus green over the two chip-2 shots: load gate (poly) 79, diffusion arm 45,
field 11-36; at the spots south of it that looked unreadable: 94 and 77 on the blocks
(poly), 47-49 on two areas (diffusion), 11 on the large area (field). So the `--open`
thresholds hold here; the map of y 3940-4210 east of the rail (`t2cm.png`) is right as
far as it goes, it just does not show which poly ties to which node.

**Tile y 3420-3700** (`t3cm.png`):

- An inverter: rail contact (6527,3490), one gate at y 3515-3535 whose poly comes from
  the west along y 3525 (seen to x 6430), output node y 3540-3560 with an arm east along
  y 3555 to a poly block (6625-6680, 3540-3570) and the diffusion under the supply rail.
  This is the place of one of `findcell`'s inverter matches ((6572,3535)).
- **`tcw_b` passes through**: its thin metal x 6465 ends on a pad (6460,3650); from the
  pad a poly crosses under the ground rail along y 3640-3655 over field (no transistor)
  and goes on east from (6580,3647). So `tcw_b` comes from east of the rail, between
  the column and the island.
  (2026-12-22, run 6: the poly ends 30 px on, in a buried contact (6594-6622, 3637-3664) on the
  output of an inverter gated by `tcw_c`: `tcw_b` = NOT `tcw_c`, section "Run 6".)
- Under the rail at y 3575-3635 a small island that the map gives as diffusion with a
  poly outline, inside field: not understood.
  (2026-12-22, run 6: it is field. The grey-khaki centre stripe of field under a rail, trap 1,
  with a blemish of chip 2 at (6530,3610); `tools/textmap.py 6494 3566 6570 3668 3`.)

**East of the supply rail** (`tb1.png`, x 6560-7120, y 3590-3720): the logic does not
end at the rail x 6690-6740. A second gate column stands at x 6750-6960 (boxes with
contact pits at (6885,3640), a wide metal at x 6860-6890, gates and loads between), and
`tcw_b`'s poly heads into it (2026-12-22, run 6: it does not; it ends west of the supply rail, see
above). So the untraced logic between this column and the island's
channel W1 (x 7174) is two columns wide, not one; the queue entry is widened.

## The whole ground rail as text (2026-11-16)

`tools/railprof.py 6514 6546 Y0 Y1` (new): classifies the strip of the clean shot under
a rail and prints the runs along it. Under a rail the clean shot's colours are the
"protected" ones, so a gate (bright salmon: poly over a channel), diffusion (tan) and
field (pink) separate cleanly; checked on the six gates already traced (all six found,
within 6 px). It does **not** find contacts (pits are too small and edge lines look the
same; two attempts with blob detection in the clean shot and in the metal shots found
only some of the known ones), and it calls dull edge regions "poly over field" (one such
at y 3910-3934, checked by colour: not a gate).

Seventeen gates under the rail x 6505-6560, in five stretches of diffusion:

| Stretch | Runs (y) | Reading |
|---|---|---|
| A, y 2699-3215 | D 2699-2739, **G 2740-2765**, D, **G 2791-2812**, D 2813-2912, **G 2913-2934**, D, **G 2957-2978**, D 2979-3085, **G 3086-3109**, D, **G 3140-3164**, D 3165-3215 | six gates in three pairs; not looked at |
| B, y 3237-3616 | D 3237-3250, **G 3251-3274**, D, **G 3295-3317**, D 3318-3337, **G 3338-3361**, D 3362-3408 (rail contact, two pits), **G 3409-3433**, D 3434-3447; then D 3470-3512 (rail contact), **G 3519-3542**, D 3543-3560 | class map `t4cm.png`: the nodes at y 3240, 3326 and 3437 each have an arm east. Readings: an AND-OR-invert at 3237-3408 if the top node is on ground through its arm (not seen), output at y 3326; a single pull-down at 3409 (output y 3437); the inverter at 3519 (output y 3550). The four upper gates take four horizontal polys from the west (y 3260, 3305, 3347, 3392) |
| C, y 3695-3925 | traced: `tcw_o3820` | |
| D, y 3956-4195 | traced (pull-downs): `fld_a_in`, `fld_y_b` | |
| E, y 4200-4344 | D, **G 4257-4281**, D | one gate; not looked at (a `findcell` inverter match at (6572,4273)) |

West of the column a bus of thin vertical metals (x 6232, 6276, 6319, 6360, 6403, 6465)
brings the inputs: each gate's poly runs west to a pad on one of them. A net can have
pads at several rows (`rst_ck`, `tcw_c` do), so the bus metals have to be followed pad by
pad; a metal at one x is several nets along its length.

### Stretch B, y 3230-3620: three pull-down stacks with their inputs (drawn, partial)

Views `t4cm.png`, `t3cm.png`, `bus1.png`; overlay check `busB_chk.png`. Five more
transistors. From the extraction:

    tcw_o3326 : to the rail through tcw_m6362a; and through tcw_o3550, then tcw_m6320, to
                the top node of the stack (y 3232-3250), whose connection is not found
    the second stack's node, y 3437 (the same net: run 5) : to the rail through lc3_w9947
    tcw_o3550 : to the rail through rst_c

Each gate poly runs west to a pad on one of the bus metals (pads at (6315,3263),
(6378,3355), (6408,3393), (6222,3526); the second gate's poly goes round by x 6289 to a
pad (6385,3440)). The overlay sits on every pad ring, both rail contacts and the four
bus metals of this stretch.

Read but not drawn as joins:

- `tcw_o3550` has a lower pad (6385,3567) whose poly goes east to the foot of the third
  stack's output (`tcw_o3550`): probably that output's way out (then the second gate of
  the first stack is NOT `rst_c`). The join itself is not read.
- `tcw_m6320` has a lower pad (6315,3655) with a poly going west along y 3655.
- If the first stack's top node is on ground, `tcw_o3326` = NOT(`tcw_m6362a` OR
  (`tcw_m6320` AND `tcw_o3550`)), the same shape as `tcw_o3820`.
- **A ring in the metal shot at (6539,3266)**, on the rail over the first gate of the
  first stack, where the clean shot shows a gate and no pit. Not explained.

The bus metals' extents are from `tools/tla_tracks.py` (gaps under 34 px bridged) and
are marked uncertain: a gap of 46-48 px in two of them was read as the ring of a contact
in mid-run, which the overlay supports, but their far ends and other taps are not seen.

### Stretch B, east side (2026-11-16; drawn as uncertain items, AMB-015)

Tried with the two shots not used before here (`eastB_m.png`: both metal shots at 3.6x;
`strapB.png`: the chip-1 fringed and the chip-2 stripped shot at 5.4x). They added three
things; each is in the trace with a `?` and in AMB-015:

- The output arms of stacks 1 and 2 are joined by a diffusion strip along x 6588-6612, so
  the two stacks are one gate with the rail contact in its middle.
- Stack 3 is a complete inverter: `tcw_o3550` = NOT `rst_c` (extracted), load under the
  block (6625-6680, 3540-3570), supply contact (6700,3545).
- Its output goes west through a buried contact onto the poly of the pad (6385,3567), up
  the bus metal `tcw_o3550` and round to the middle gate of stack 1.

(2026-12-22, run 5: all three are firm; the tie of the inverter's load is not at the block's west
end but at a box (6615-6652, 3495-3528) north of it. Section "Run 5", items 12-14.)

So, as extracted:

    tcw_o3550 = NOT rst_c
    tcw_o3326 : low through tcw_m6362a, or through lc3_w9947, or through
                (tcw_o3550 AND tcw_m6320) to the top node of stack 1 (connection not found)

Also seen, not drawn: a supply contact ring at (6705,3375) (the box (6690-6730,
3345-3405)); a small contact with its own island of metal at (6612,3270), 30 px east of
stack 1's top node (it may be how that node is connected: not read); a vertical poly
x 6640-6665 from y 3220 to y 3375 and another x 6600-6625, y 3320-3400. The load of
`tcw_o3326` is among these and is not identified.

### Stretch A, y 2690-3220: six gates in three pairs (2026-11-16; drawn, partial)

(2026-12-22, run 4: pairs 1 and 2 are complete and are one cross-coupled latch, each output with a
second pull-down east of the rail; their equations below lack that term. "Run 4" has them. What is
said of pair 3 here is in doubt: Not done.)

Views `bus2.png` (clean), `bus2m.png` (both metal shots: the bus metals and their pad
rings), `railA.png`, `A_cm.png` (class maps at 4x); gate positions from
`tools/railprof.py`; overlay check `A_chk.png` (it sits on all eight pad rings, the five
bus metals and the three rail contacts). Six more transistors. From the extraction:

    pair 1:  tcw_m6362a  low through lc3_w9947 AND tcw_m6320
    pair 2:  tcw_o2993   low through lc3_w9947 AND tcw_o3240
    pair 3:  rail | gate tcw_o2993 | tcw_o3115 | gate lc3_w9947 | tcw_o3180

| Gate (y under the rail) | Pad | Bus metal |
|---|---|---|
| 2740-2760 | (6403,2745) | `lc3_w9947` (top end) |
| 2786-2806 | (6310,2787) | `tcw_m6320` (top end) |
| 2910-2930 | (6400,2915) | `lc3_w9947` |
| 2957-2975 | (6272,2958) | `tcw_o3240` |
| 3081-3099 | none: a C-shaped poly from pair 2's output arm | (`tcw_o2993`) |
| 3130-3150 | (6400,3135) | `lc3_w9947` |

- **`lc3_w9947` is one metal** from its top pad (6403,2745) through the pads (6400,2915)
  and (6400,3135) to (6408,3393): seen continuous in both metal shots, a ring at each pad.
  It gates four pull-downs of the column: a common enable or clock.
- **Pair 1's output is `tcw_m6362a`**: the output node has an arm west (class map: open
  diffusion at (6445-6500, 2810-2845)) to the end of the poly from the pad (6355,2830),
  the top end of that bus metal, which runs unbroken (metal shots) down to the pad
  (6378,3355) and the third gate of stretch B's big gate. Buried contact `?`.
- **Pair 2's output feeds pair 3's first gate** through the C-shaped poly (arm west of the
  node at (6462-6510, 2983-3010), buried contact `?`).
- Rail contacts: (6522,2712) above pair 1; (6535,2872) and (6520,3052), each in a box cut
  off from the output above it by a line of field.

Corrections to what I wrote on 2026-11-16, when I held this stretch back:

- "One piece feeding four gates" was right; I doubted it for the wrong reason.
- The "two NANDs feeding each other" reading is **not** established and is not drawn.
  The class map shows the poly from the pad (6272,3178) (`tcw_o3240`, along y 3180)
  stopping at x 6460, 30 px of field short of pair 3's last node; and pair 3's middle node
  (`tcw_o3115`) has an arm east that goes on down the rail's east side. So pair 3 may be
  a two-input NOR with its output in the middle (if the last node is on the rail: pit
  marks at about (6520,3190), no clear ring) or a series pair with its output at the
  bottom. Both nodes are labelled; neither is called the output.
- The first track profile of the bus (2026-11-16) bridged gaps under 34 px. Unbridged, the
  x 6404 track shows only short bright runs, at the heights of the horizontal polys: the
  profile sees poly crossings as "metal" and misses the metal itself where a poly lies
  under it. The metal shots are the evidence for the bus metals, not that profile.

(2026-12-22, run 5: pair 3 is a two-input NOR stack with `tcw_o3115` in the middle and the rail on
both sides, the contact at (6507,3186); `tcw_o3240`'s poly turns south at x 6446-6465 into a buried
contact on the west arm of stack 1's top node, so it does not stop short. Section "Run 5".)

Not resolved in this stretch: where `tcw_o3240`'s poly along y 3180 ends; what the poly
from `rst_c`'s top pad (6230,2875) does at the rail's west edge (it arrives at the
height of the first contact box); the loads; everything east of the rail.

### The bus metals south of the column, and the last gate (2026-11-16; drawn)

`tools/follow.py` and one view of both shots (`m6404s.png`).

- **`lc3_w9947`, the common enable, comes from the south**: from the column's foot it runs
  west along y 3708, south along x 6275, steps west round `fld_a_in`'s pad (y 3919,
  x 6233), back east at y 4231 and south along x 6282 to a pad (6275,4405) at the top of
  the vertical poly x 6275 of the field under the six bus metals. That poly goes on south
  to a pad (6275,4825) (`w1a.png`) and beyond: not drawn.
- **`rst_c`** ends in the south on a pad (6232,3870); from it a poly runs east along
  y 3912 to the ground rail, which it reaches between the rail contact (6535,3905) and
  the node of `fld_a_in`. The rail profile reported a dull "poly over field" at exactly
  y 3910-3934. Whether the poly only crosses, or gates a third pull-down of `fld_a_in`'s
  node, was open; a colour check the same day shows it does not cross the rail (AMB-014): it
  ends at the rail's west edge, 30 px above the end of `fld_a_in`'s poly, possibly on the
  same node (then `rst_c` would be `fld_a_in`). Drawn to the rail's west edge only.
- **A third metal on the x 6362 track**, `tcw_o3820`, from a pad (6362,3832) to a pad
  (6362,4266). The upper pad's poly goes east towards the west side of `tcw_o3820`'s
  output node (drawn to x 6440; the join is not read; 2026-12-22, run 6: a buried contact on that
  node's west arm, so this metal is `tcw_o3820`, section "Run 6"). The lower pad's poly is the gate
  of the column's last pull-down (y 4257-4281). Run 2: the node above is the rail's contact,
  the node below is the output, and the gate is a complete inverter driving `tc1_x1_u`.

With this the first column's ground rail is complete in the trace as pull-downs: all
seventeen gates.

## Run 2 (2026-11-17, Matt Godbolt's session): the south end, y 3840-4450

Tools run as `tools/t.sh tcw ...`; views in `cache/scratch/tcw/`. The open areas between the two
rails were classed with `tools/tcw_cls.py` (new: the chip-2 stripped shot as a text class map;
thresholds measured on this run's first inverter: diffusion arm (6580,4295) 165/141/105, field
(6600,4350) 156/153/102, open poly (6650,4295) 191/157/76) and checked on views in both stripped
shots (R16, R19: nothing here is decided from `classmap.py` or `railprof.py` in the open).

### The last inverter, y 4200-4330: it drives the row `tc1_x1_u` (traced)

    tc1_x1_u = NOT tcw_o3820            (run 6: its gate metal is tcw_o3820)

Rail contact (6521,4226) (ring in the metal shot, pits in both stripped shots) | gate y 4257-4281
| output node y 4282-4305. South of y 4305 the rail lies on field (pink in the clean shot): the
earlier node drawn below the output does not exist, and the node above the gate is ground.

- West: the output's arm (y 4287-4307) ends in a buried contact, a heavy box (6455-6478,
  4296-4320) in both stripped shots (`e3.png`, 5x); the poly from it runs south along
  x 6443-6466 and east as the row y 4383-4401, under both rails over field (salmon between
  pink), to x 6750: the row `tc1` drew from there to the pad (6947,4396) and labelled
  `tc1_x1_u`. The poly has no other branch west of x 6443.
- East: the arm (y 4284-4306) runs under the load's poly block (6622-6682, 4262-4322) to the
  supply pocket (6688-6735, 4245-4322, two pits). The load's gate tie is a tab of the block on a
  finger of the output's diffusion, buried contact box (6620-6650, 4236-4262).

**What this means for `tc1`'s Ambiguity 13 / AMB-020:** `tc1` aliases `tc1_x1_u` to `tc1_x1`
(assumed joins), and `tc1_x1` = NOT `ras_o0_sel1` has a driver of its own in `shm`. With this
inverter the row has a second driver. Two inverters on one net is not impossible but is unusual;
the joins at `tc1`'s pads (6962,4268) and (6968,3905) should be looked at again with this in
mind. Nothing in `tc1`'s trace is changed here.

### `ck_a`'s row, y 4428-4448

Ends on a pad with a metal contact at (6622,4440) (text map: bright centre in a dark ring in
both metal shots, green hole in the clean shot); the thin metal leaves south at x 6621 into
`fld`'s region (port).

### The group at y 3900-4200, east of the rail: a cross-coupled pair (traced)

    fld_a_in  = NOT( (rst_ck AND tcw_b) OR tcw_o3820 )
    tcw_o3820 = NOT( fld_a_in OR (rst_ck AND tcw_c) )
    fld_y_b   = NOT tcw_c

A latch gated by `rst_ck`: with `rst_ck` low both keep their state; with it high `tcw_b` pulls
`fld_a_in` low and `tcw_c` pulls `tcw_o3820` low (traced; "a transparent latch with `rst_ck` as
its enable" is the reading, not a traced fact about what the signals are).

- **`fld_a_in`'s node** (the top node of `fld`'s stack, y 3956-3985 under the rail) has an arm
  east (y 3960-3974) to a vertical strip x 6603-6622 from y 3904 to y 4075 (class map: diffusion
  over its whole length; `px.py col 6612`: 141/117/84 in the chip-2 stripped shot).
- **Its load**: from the strip's head east (y 3906-3930) under a poly (6632-6670), which lies
  under the thin metal x 6645 (salmon in the clean shot, with the dark lines of the diffusion's
  edges at y 3900-3904 and y 3932), to the supply pocket (pale tan x 6686-6730, contact ring
  (6708,3917) in the metal shot).
- **The load's gate is the third gate of `tcw_o3820`** (formerly named by its place): that poly
  runs from the gate's east end south (x 6575-6600) and east (y 3872-3900) to the load, and
  comes down into a heavy box (6580-6600, 3903-3925) at the strip's head: a buried contact
  (`px.py row 3912`: interior 157/138/98 in the chip-2 stripped shot and dark in the clean shot,
  like the two known buried contacts of the last inverter). So that gate input is `fld_a_in`.
- **A third pull-down of `fld_a_in`**: the strip's south end passes under the poly block
  (6600-6680, 4028-4056) and ends on a diffusion strip y 4062-4080 that runs west to the rail's
  contact node. The block is one poly with the pad (6646,3986) (dark-brown open poly
  x 6650-6675, y 4005-4030 between them), where the thin metal x 6645 from `tcw_o3820`'s load
  pad lands.
- **`fld_y_b`'s load**: the bottom node's arm (y 4156-4178) runs on under the poly block
  (6626-6676, 4134-4184) to the supply pocket `tc1` drew (contact (6730,4158)); gate tie: a tab
  of the block on a finger of the node (x 6600-6620 north to y 4108), buried contact box
  (6625-6654, 4106-4132).

Overlay: `d4.png` (3.4x, both stripped shots).

## Run 3 (2026-11-17, Matt Godbolt's session): stretch B's big gate, y 3140-3410 east of the rail

Views in `cache/scratch/tcw/` (`B_a.png`, `B_c.png`: both stripped shots at 3.4x; `B2.png` 5x;
`B_m.png` both metal shots; `B5.png`, `B6.png`; overlay `B_chk.png`). Open areas decided in the
chip-2 stripped shot with `tools/px.py` profiles (R16, R19). One thing to know when reading them:
the thin metal x 6612-6628 left an etch-boundary line on each side of itself in the chip-2
stripped shot (x about 6607 and 6635, on every row from y 3190 to y 3290), and the rail one at
x about 6585; they cross every feature and are not layout (trap 4).

    tcw_o3240 = NOT( tcw_m6320 AND tcw_o3550 AND (tcw_m6362a OR lc3_w9947) )

(as extracted; it rests on the strip of AMB-015, which is still drawn `?`).

- **The output is the top node of stack 1** (y 3232-3250 under the rail), the node whose
  connection the 2026-11-16 work did not find. Its arm runs east along y 3232-3246 to x 6656
  (`px.py row 3239`: 194/170/126 at x 6560-6581, 198/165/127 at x 6614-6629 in the chip-2 stripped
  shot, the boundary lines between; the clean shot is tan where the rail and the thin metal
  protected it and dark brown in the open, as on the strip) and turns south as a strip x 6640-6656
  (`px.py col 6648`: red minus green 20-28 from y 3256 to y 3296).
- **The node `tcw_o3326` (both arms, y 3326 and y 3437) is inside the gate, not an output**: it has no load.
  Field lies between its strip (x 6588-6612) and the load (`px.py row 3308`: 153/153/90 at
  x 6600-6620). The strip itself reads as diffusion again (`px.py row 3340`, `row 3390`: red minus
  green 19-33 at x 6596-6604 between two dark edges), which supports AMB-015's first item.
- **The load**: the strip widens under a poly block (6618-6680, 3314-3368) (the diffusion's edge
  lines at x 6630 and x 6660 run on through the poly; channel about 25 wide and 54 long) and comes
  out as a drain (6632-6672, 3376-3404), which runs east under the supply rail's edge line into
  the pocket `tc1` drew (contact (6708,3378); `px.py row 3396`: tan from x 6680 to x 6728 in the
  clean shot).
- **The load's gate tie**: the block has an arm north along x 6662-6680 (poly colour in the chip-2
  stripped shot from y 3364 up to y 3206: rows 3364, 3358, 3340, 3308, 3270, 3234, `col 6672`),
  beside the strip and 6 px from it. At y 3202-3220 its head turns west onto the strip's head: a
  box (6640-6660, 3200-3220) with a heavy frame, interior 144/128/88 in the chip-2 stripped shot
  and dark in the clean shot, the colours of the buried contacts of run 2 (157/138/98, dark).
- **Stack 1's first gate poly runs on east of the rail to a pad** with a metal contact
  (6616,3272) (`textmap.py 6596 3140 6664 3290 3`: bright centre in both metal shots, green hole
  in the clean shot). `px.py row 3258`, `row 3264`: poly colour at x 6589-6598 between the two
  boundary lines in the chip-2 stripped shot; salmon, dark red-brown, salmon in the clean shot, no
  field. So the pad is on `tcw_m6320`. From it a thin metal goes north along x 6620 (the clean shot
  is protected along it from y 3287 to y 3182) and north-east to a second contact (6637,3166)
  (text map: bright centre in both metal shots, green hole) on a pad (6623-6656, 3148-3180). It
  crosses the output's arm at y 3232-3246 without a contact (no green hole, no ring).

Read, not drawn:

- The pad (6623-6656, 3148-3180) seems to be one poly with a block east of it (6660-6678,
  3150-3178) and that with the large block (6628-6678, 3118-3142) north of it (a dark line at
  y 3144-3148 between them, which may be a diffusion edge under one poly). If so, `tcw_m6320` is
  on a load's gate, that is, it is the output of a gate of stretch A.
- (Drawn after review 2, to y 3150, its last 10 px to the box `?`.) A poly foot leaves the tie's
  box west along y 3200-3216 to x 6592 (`px.py row 3208`), where a
  vertical poly x 6575-6600 runs north along the rail's east side (salmon-red in the clean shot at
  x 6574-6590 from y 3108 to y 3172, `px.py col 6578`, `col 6595`). That would be the output's way
  out, north into stretch A. Its north end is not read, nor whether it lies on diffusion there
  (the clean shot's red is that of poly over a channel: a pull-down east of the rail, R23).
- A narrow diffusion x 6604-6616, y 3104-3144 (`tcw_cls.py`).

## Run 4 (2026-12-22): pairs 1 and 2 of stretch A are a cross-coupled latch

Region x 6430-6745, y 2690-3040. Five new transistors (two pull-downs east of the rail, two loads,
and `rst_c`'s pull-down west of the rail, which the review found) and two buried contacts made
firm (R84). Views in `cache/scratch/tcw/`: `sA1`, `sA2` (four shots, 1.65x), `s1a/s1m`, `s2a/s2m`, `s3a/s3m` (4.7x), `j1m/j1a` (7x), `w1a`-`w2b` (the two boxes west of
the rail), `ov1`, `ov2` (overlays). Profiles: `tools/px.py` in the four shots (`p.sh row|col`).

| Transistor | Where | Gate | Between |
|---|---|---|---|
| T_E1 | (6612,2756) | `tcw_o2993` | `vss` and `tcw_m6362a` |
| load 1 | (6652,2824) | `tcw_m6362a` (tied) | `tcw_m6362a` and `vcc` |
| T_E2 | (6607,2918) | `tcw_m6362a` | `vss` and `tcw_o2993` |
| load 2 | (6653,3008) | `tcw_o2993` (tied) | `tcw_o2993` and `vcc` |
| reset | (6476,2877) | `rst_c` | `tcw_m6362a` and `vss` |

What decides each connection:

1. **Pair 1's output node runs east into the open.** Under the rail the node is y 2812-2834; at
   y 2821-2831 it opens east through a neck into the open diffusion D_E (6578-6618, 2778-2832):
   plain in both metal shots at (6562-6578, 2822-2830) (`j1m`, `j1a`, 7x); `textmap.py 6548 2764
   6600 2846 2` has one edge line there (x 6562-6568, the rail's edge). D_E is diffusion: stripped
   shot red-green 20-28 (field here 0).
2. **Pair 1's node and pair 2's ground box are apart**: field between them under the rail (`px.py
   col 6518`: pink 195/127/127 at y 2848-2860; `col 6542`: grey-khaki 149-158/153/106-119, trap 1).
3. **Ground strip 1**: diffusion y 2721-2737 from the rail's top contact node east to x 6630
   (stripped red-green 20-37 along row 2729; one line only, at the rail's edge x 6561-6567). The
   rail's contact (6526,2711): bright centre and ring in both metal shots, pits in the clean shot.
4. **T_E1**: poly block (6600-6628, 2744-2768) with a stub west to x 6582, between strip 1 and
   D_E. `px.py col 6612 2704 2800 2`: single edge bands y 2736-2744 and y 2764-2772 and no other
   line down to y 2790, so the diffusion is continuous under the block. The line at x 6594-6600
   inside the poly is the diffusion's west edge under it.
5. **Its gate is the pad (6636-6668, 2740-2772)**: `px.py row 2752 6618 6646 2` shows no field
   between block and pad (clean shot never darker than 102/74/46; the lines lie at different x in
   each shot: trap 32). Contact (6649,2755): bright centre, ring, green hole.
6. **The thin metal x 6638-6660** runs from that contact to the contact (6649,2968) on the pad
   (6630-6681, 2953-2990). `tl5_tracks.py v 6649 2735 2995` reports gaps where it crosses the
   plate's edges and the pads' rings, the longest y 2833-2848 (15 px); the clean shot's protection
   stripe is continuous. No other contact on it.
7. **Load 1**: plate x 6627-6676, y 2796-2868 under the thin metal (clean shot: bright salmon over
   the channel y 2812-2836, dull over field above and below; the strip's edges y 2807 and 2839).
   The strip leaves D_E at x 6618 (one line x 6618-6621) and reaches the supply pocket (6684-6732,
   2816-2860) (`px.py row 2824`: plate to x 6677, line x 6681, tan from x 6684). Pocket contact
   (6708,2838), an oval ring in both metal shots. The supply rail ends north at y 2698.
8. **Tie 1**: a buried contact box (6584-6610, 2830-2860) on D_E's south side, with the plate's
   tab (6612-6632, 2845-2868) entering it. `px.py col 6597 2816 2874 2`: band y 2826-2838, centre
   y 2840-2852 plain R=G in the chip-1 metal shot (137/136/96), band y 2854-2860. Between D_E and
   the box's centre there is the one band only (Ambiguity 6).
9. **The plate goes on south** as a poly column x 6633-6650 to y 2930 and turns west into the block
   (6590-6625, 2906-2930): `px.py row 2918 6612 6652 2` has one dark line x 6622-6628 in both
   metal shots and poly colour east of it, so column and block are one poly and the line is the
   diffusion's east edge under it.
10. **T_E2**: ground strip 2 (y 2887-2902, x 6545-6628, out of pair 2's contact box: one line at
    the rail's edge x 6570) | the block | a sliver y 2936-2946 | buried contact box (6602-6626,
    2948-2976) | D_E2. `px.py col 6606 2870 2992 2`: strip stripped red-green 15-19; single bands
    y 2902-2908 and 2930-2936. The sliver's own colour is field-like (red-green 1-10): it is 10 px
    between two edge bands (trap 38), and T_E1's diffusion reads the same in its first 6 px
    (Ambiguity 7). Row 2941 shows it enclosed by edge lines at x 6584-6590 and x 6622-6628.
11. **The lower box ties the pad to D_E2**: ring y 2946-2952, centre neutral, ring y 2970-2978, then
    D_E2 with no line; `px.py row 2963 6590 6640 2`: one band x 6622-6630, then the pad. So the
    thin metal carries `tcw_o2993`.
12. **D_E2** (6570-6618, 2986-3018), bright green in the clean shot, is pair 2's output node:
    `px.py row 3002 6546 6600 3` has one line x 6561-6564 (the rail's edge).
13. **Load 2**: the pad's poly runs on south as the plate (block 6628-6678, 2996-3018, overhang to
    y 3036): `px.py col 6650 2984 3046 2` has the pad to y 2988, a line y 2990-2996 (the strip's
    edge under the poly), the block, a line y 3018-3026, poly to y 3032, field from y 3040. The
    strip (`px.py row 3007 6600 6704 3`): D_E2 to x 6618, line x 6621-6627, poly x 6630-6676, line
    x 6681, tan from x 6684. That tan is the south part of `tc1`'s supply pocket, which reaches
    y 3020, not y 3000 (`px.py col 6712 2960 3062 3`: tan y 2987-3017 below the contact (6710,2979),
    edge y 3020-3026, field below); drawn here as a diffusion of this file labelled `vcc`.
14. **R84**: both `?B` west of the rail are buried contacts. `px.py row 2831`: poly to x 6446, band
    x 6450-6460, centre x 6462-6474 (chip 1 R=G, stripped shot neutral), band x 6476-6486, the arm
    from x 6488; row 3002 the same (box x 6452-6487, y 2990-3015). The firm box of the last
    inverter reads the same (`px.py col 6466 4280 4330`). Drawn `B`; the polys now reach into them.

15. **`rst_c`'s row y 2868-2886 is a gate** (review round 3; checked by me). The active area west
    of the rail is one region with a west edge line at x 6454-6460 from y 2718 to y 3012, which
    crosses every gate row as a step in the poly; the stacks' nodes and channels are its full
    width (x 6460-6550, about 90), and the two buried contacts sit in the outputs' west ends.
    Between pair 1's output and pair 2's ground node it narrows to a strip x 6460-6493 (east edge
    line x 6492-6498, y 2850-2892; field east of it, item 2). `px.py row 2877 6440 6516 2`: both
    edges dip under unbroken poly in four shots (chip 2 47/24/3 at x 6458 and 50/36/4 at x 6494),
    and the clean shot's poly is brighter between them (199-220/137-146, over a channel) than
    west of them (167-170/86-106, over field). South of the row the strip is one with pair 2's
    ground node and contact box (`px.py row 2897`: the clean shot has no line at x 6500-6510, the
    metal shots only the rail's edge). North of it: `px.py col 6488 2826 2870 2` has no line in
    three shots from the output (y 2826) down to the row's edge band (y 2860), a passage round the
    box's south-east corner. The colour of the 6-8 px gaps between the rows does not tell diffusion
    from field here (stripped red-green 3-14; trap 38): the edge lines do. So `vss` | `rst_c` |
    `tcw_m6362a`. Overlay `ov3`; views `f1`, `f2` (6x, four shots).

`rst_c`'s poly is seen to x 6508 in the clean shot (`q1`, `q2`, 7x), 10 px past the strip, ending
over field short of pair 2's contact box (frame from x 6514); drawn so.

## Run 5 (2026-12-22): pair 3 and its unit; with pairs 1 and 2 and stretch B a toggle flip-flop

Region x 6440-6700, y 3030-3620. Two new transistors (T_C and the load of `tcw_m6320`), one stack
redrawn (pair 3 is two parallel pull-downs, not a series pair), the source of `tcw_o3240` found, and
stretch B re-read (R23; AMB-015's three `?` items and one `?P` made firm, one tie moved). Views in
`cache/scratch/tcw/`: `g_metal`, `g_acid`, `g_acid1b`, `g_metal1` (4x, x 6440-6760, y 3025-3235),
`h_acid`, `h_metal` (7x, the column and the strip), `b1`, `b2` (8x, the box (6462,3211), four
shots), `c1`, `c2` (6x, the box (6467,3564)), `e1`, `e2` (5x), `e3` (4x, stretch B east of the
rail), overlays `ov5a`, `ov5m`, `ov6e`, `ov6w`. Profiles: `cache/scratch/tcw/p.sh row|col`
(`tools/px.py` in the four shots: clean | stripped with red minus green | metal | metal1).

As extracted (full extraction, 0 errors, 0 warnings; `tools/unsure.py --equations`: all firm but
`tcw_o3240`, whose middle gate is `tcw_o3550` only through the uncertain bus metal x 6362, y 3441-3570):

    tcw_m6320  = NOT( tcw_o3240 AND (tcw_o2993 OR lc3_w9947) )
    tcw_o3240  = NOT( tcw_m6320 AND tcw_o3550 AND (tcw_m6362a OR lc3_w9947) )      (run 3; rests on the ?M x 6362)
    tcw_m6362a = NOT( (lc3_w9947 AND tcw_m6320) OR tcw_o2993 OR rst_c )            (run 4)
    tcw_o2993  = NOT( (lc3_w9947 AND tcw_o3240) OR tcw_m6362a )                    (run 4)
    tcw_o3550  = NOT rst_c

**What it is (believed, from the equations):** a master-slave toggle flip-flop. While `lc3_w9947`
is high the slave pair `tcw_m6320` / `tcw_o3240` holds (each is the NOT of the other) and the
master takes its inverse (`tcw_m6362a` = NOT `tcw_m6320`, `tcw_o2993` = `tcw_m6320`); while it is
low the master holds and the slave follows it (`tcw_m6320` = NOT `tcw_o2993`). So `tcw_m6320`
changes state at every falling edge of `lc3_w9947`, and `rst_c` puts it low (`tcw_o3240` high).
`tcw_m6320` goes to `tl5`'s latch c (pad (6315,3655)); `tcw_o3240`, on the bus metal x 6276, to
`tc1_o3095` and `tc1_o3353`.

| Transistor | Where | W/L | Gate | Between |
|---|---|---|---|---|
| pair 3, band 1 | (6501,3090) | 68/18 | `tcw_o2993` | `vss` and `tcw_o3115` |
| pair 3, band 2 | (6501,3144) | 70/20 | `lc3_w9947` | `tcw_o3115` and `vss` |
| T_C | (6588,3142) | 69/23 | `tcw_o3240` | `tcw_o3115` and `tcw_m6320` |
| load | (6654,3131) | 24/51 | `tcw_m6320` (tied) | `tcw_m6320` and `vcc` |

### Pair 3 and the unit east of it, y 3030-3230

1. **The rail** is x 6494-6580 from y 3060 to y 3212 (`p.sh row 3140`, `row 3094`: bright in both
   metal shots from x 6497 to x 6576, edges x 6490-6496 and x 6579-6585), not x 6470-6572 as run
   4's survey had it: the open strip x 6467-6492 is active area, not metal.
2. **The lower node is on the rail**: contact (6507,3186). `textmap.py` of (6490-6525, 3170-3202):
   a bright centre inside a dark ring in both metal shots, pits in the stripped shot, a green spot
   in the clean shot. So pair 3 is two pull-downs side by side from `tcw_o3115` to ground, between
   the ground box (6508-6555, 3037-3078, contact (6520,3052)) and this contact. The label
   `tcw_o3180` is gone: that node is `vss`.
3. **The active area runs west of the rail** as a strip x 6467-6490, y 3062-3169 (`p.sh col 6478`);
   the lines at x 6484, 6487, 6490 between it and the nodes under the rail lie at a different x in
   each shot (the rail's edge, trap 32). Band 1 (`tcw_o2993`, y 3081-3099) crosses all of it and
   overhangs to x 6552; band 2 (`lc3_w9947`) steps from y 3130-3150 west of x 6494 to y 3139-3159
   under the rail and ends at x 6548.
4. **`tcw_o3115`** (y 3105-3128 under the rail) has an arm east to x 6574 and a leg x 6556-6574
   down to y 3176 (`p.sh col 6566`: plain y 3110-3174 between two lines).
5. **T_C: `tcw_o3240`'s poly column lies on diffusion between the leg and a strip east of it.** The
   column is x 6575-6600, y 3086-3218 (its top end is free; south it turns east into the tie box of
   `tcw_o3240`'s load, run 3). `p.sh col 6592`: diffusion edge lines cross it at y 3104-3108 and at
   y 3176, single lines of 6 px with poly colour on both sides. East of it the strip x 6604-6622,
   y 3080-3148, with a tail x 6604-6612 to y 3176 (`p.sh col 6609`). `p.sh row 3140` against `row
   3094`: the column's east line is light where the diffusion passes under it and heavy north of
   y 3104, where it lies on field. The lengthwise dark line at x 6581-6585 that run 4 could not
   explain is the rail's east edge lying on the poly (`p.sh row 3222`: the rail bright to x 6573,
   its edge x 6579-6585).
6. **The strip is the output node `tcw_m6320`.** Its head turns east along y 3080-3096 into a box
   (frame 6622-6648, 3076-3099; centre (6627-6641, 3081-3091) plain, R about equal to G in chip 1,
   `p.sh row 3088`): the tie of the load's gate. The load's poly is one piece: an arm from the box
   east along y 3079-3095 and south along x 6652-6679, a plate (6628-6680, 3103-3150) and, south of
   it, the pad (6623-6656, 3148-3180) with the contact (6637,3166) of the thin metal that run 3 drew
   north from the pad (6616,3272) on the first gate row of stretch B's stack. `p.sh col 6640`,
   `col 6654`, `col 6666`: the lines through the plate at y 3113-3119 and y 3142-3148 are single
   lines of 6-8 px (the diffusion's edges under one poly); the clean shot has no pink between plate
   and pad (`p.sh row 3156`). The channel (y 3119-3143) runs from the strip east to `tc1`'s supply
   pocket (`p.sh row 3131`: strip | line x 6622-6627 | poly x 6629-6677 | line x 6679-6683 | tan
   from x 6685). So `tcw_m6320` is driven here: load, tie, T_C in series with pair 3.
7. The plate's south-east block and the head of the next load's tie arm (y 3192-3204) are two polys:
   field y 3186-3192 between two edge lines (`p.sh col 6670`).
8. **The bus metal x 6276 (to `tc1`'s x 7100) is `tcw_o3240`.** The poly row from the pad (6272,3178) (y 3172-3190) does not end
   free at x 6462: it turns south (x 6446-6465) into a box (frame 6446-6477, 3195-3225; plain centre
   (6458-6467, 3205-3217)). `b1`, `b2`: the inside corner of the turn in both metal shots; `p.sh col
   6451`: poly colour from the row down to y 3214 with a mild line at y 3196-3198; `col 6462`: one
   band of 10 px between the row and the centre. South of the box a line, a sliver (stripped shot
   red minus green 16-24, enclosed) and a line, then a diffusion arm y 3231-3241 from x 6458 east
   to the rail (`p.sh row 3236`, `col 6486`), which is the top node of stretch B's stack 1, the
   output `tcw_o3240`. East of the row's end is field (`p.sh row 3181`). Drawn as a buried contact
   (one name since the refresh of 2026-12-23). Ambiguity 8.
9. `M 6276,2700 y3187` (was `y3225`): the metal ends on its pad (6272,3178) (`tl6` run 2's
   correction).

### Stretch B re-read, y 3230-3620

10. **West of the rail (R23): the same gates, wider.** The active area of stacks 1 and 2 runs west
    of the rail to an edge line at x 6462-6468, dark in all four shots at the same x, from the arm
    (y 3231) to an edge at y 3448 (`px.py row` at y 3260, 3282, 3306, 3331, 3351, 3375, 3398, 3432;
    `px.py col 6482 3226 3626`). Between the gate rows the bands at x 6471-6498 read red minus green
    2-20 in the stripped shot against -15 to 6 west of the line, and pink-tan (R over G by 25-50)
    against olive in the clean shot (`p.sh row 3331`, `row 3375`). Every poly that crosses the band
    is a gate row already drawn (at x 6482: y 3250-3268, 3298-3319, 3346-3361, 3388-3406); none ends
    at the rail's west edge. So no device was missing; the four pull-downs are 94-97 wide, not
    50-57. Stack 3 does not reach west: field at x 6482 and x 6498 from y 3454 to y 3508 (`p.sh col
    6498`).
11. **The rail is wide here too**: east edge x 6579-6585 from y 3212 down to y 3464, x 6560 south of
    that (`px.py row 3460`, `row 3480`, `row 3600`, `col 6574`, both metal shots). Geometry only.
12. **AMB-015, item 1: the strip joining the arms of stacks 1 and 2 is diffusion** (was `?D`). An
    outlined band x 6588-6612, y 3312-3448, C-shaped with the two arms (`e3`); interior x 6593-6607
    stripped shot 159-162/129-144/90 (red minus green 14-30, blue 89-93), where field beside it is
    0 or less and the polys of this column are orange with blue under 75 (`p.sh row 3380`). It reads
    as the strip of item 13 does, whose role is not in doubt.
13. **AMB-015, item 2: the load of `tcw_o3550` and its tie** (was `?B` at the plate's west end;
    the connection is the same, the place was wrong). The load is a plate, one poly (6626-6680,
    3527-3593), over the output arm: the arm's edges are single lines of 6-8 px through the poly at
    y 3543-3546 and y 3570-3576 (`p.sh col 6650`, `col 6635`), channel 24 wide, 51 long, to the
    supply pocket (contact (6700,3545)). There is no box at the plate's west end: `p.sh row 3553`
    has no line between the arm and the plate's edge line x 6621-6627. Instead the arm opens north
    into a strip x 6604-6613 (stripped shot red minus green 12-26 between the lines x 6597-6603 and
    x 6615-6627; `p.sh row 3533`, `row 3511`), which at y 3504-3520 turns east into a box (frame
    6615-6652, 3495-3528; centre (6630-6639, 3507-3513) neutral in the stripped shot and R equal to
    G in chip 1's metal shot) on a head of the plate's poly: `p.sh col 6635` has one band of 12 px
    (y 3516-3528) between the centre and the plate's orange. This is the tie run 2 saw
    (Ambiguity 4).
14. **AMB-015, item 3: `tcw_o3550` leaves west through a buried contact** (was `?B`): box frame
    6446-6482, 3548-3580 on the end of the poly from the pad (6385,3567). `p.sh row 3565`: poly to
    x 6442, band x 6446-6456, centre x 6460-6468 neutral, band x 6472-6482, the diffusion tongue
    (y 3551-3565, `p.sh col 6498`) from x 6485 to the rail: the same sequence, to a few px, as R84's
    two boxes (`px.py row 2831`, `row 3002`). `c1`, `c2`.
15. **The poly L of `tcw_o3240` and the load's tie box: still `?P` for its last 10 px.**
    `p.sh row 3210`: poly to x 6628, a band x 6632-6646, the box's centre x 6647-6653. I drew it
    firm; the reviewer found a 4 px plateau inside the 14 px band (hue of a poly entry, no field
    colour, not provable at this width), so it is `?` again. The line at x 6605-6611 on that row
    is the thin metal's west edge.
16. Not changed: `?M 6375,3437 y3570 w=20` (`tcw_o3550`). `px.py row 3480`, `row 3510` and `col
    6366` put the metal at x 6355-6370, from y 3438 to y 3575, west of where it is drawn; its two
    pads were not looked at in this run (R20). Not done.
17. **The stacks under the rail (R33)**: `px.py col 6532 3226 3572` in the clean shot, where the
    rail protected it (poly salmon between red outlines, diffusion flat tan): top node y 3232-3244 |
    gate y 3253-3265 | node y 3274-3286 | gate y 3295-3307 | `tcw_o3326` y 3316-3328 | gate
    y 3337-3352 | ground node y 3361-3403 with the contact's pit at y 3373-3376 | gate y 3409-3424 |
    node y 3433-3442 | edge y 3445-3454 || ground node y 3472-3511 with the contact (6527,3490) |
    gate y 3520-3532 | `tcw_o3550` y 3541-3559 | edge. As drawn on 2026-11-16.

## Run 6 (2026-12-22): the inverter `tcw_b`, the source of `tcw_o3820`, the x 6362 track, the pads

Region x 6205-6760, y 2500-3900. Two new transistors (the inverter `tcw_b` = NOT `tcw_c`), one new
buried contact (the lower metal x 6362 is `tcw_o3820`), one supply contact not drawn before, the x 6362
track redrawn on its place with `tcw_o3550` firm, and three re-reads that changed nothing (every
pad of the bus metals, R20; the `?P` at `tcw_o3240`'s tie box; y 2500-2690). Views in
`cache/scratch/tcw/`: `r6_a1`, `r6_a2` (pads), `r6_n1` (the north end), `r6_d1`-`r6_d7` (the
inverter and the box, 4-6x, metal, stripped and clean shots), overlays `r6_ovA`, `r6_ovE`,
`r6_ovF`. Profiles: `cache/scratch/tcw/p.sh row|col` as in run 5 (`tools/px.py` in four shots);
`tools/tcw_rg.py X0 Y0 X1 Y1 [LAYER] [STEP]` prints red minus green of one shot over a rectangle
(the green hole of a contact in the clean shot under a thin metal).

As extracted (full extraction: 2514 nets, 5411 transistors, 0 errors, 0 warnings; the second
column is `tools/unsure.py --equations`):

    tcw_b     = NOT tcw_c                                          FIRM
    fld_a_in  = NOT( rst_c OR (rst_ck AND tcw_b) OR tcw_o3820 )    DEPENDS (as before: the ?B below)
    tcw_o3820 = NOT( fld_a_in OR (rst_ck AND tcw_c) )              DEPENDS (run 2's ?B 6586,3796:6622,3838)
    tc1_x1    = NOR( ras_o0_sel1, tcw_o3820 )                      DEPENDS (tc1's open join tc1_x1_u)
    tcw_o3240 = NOT( tcw_m6320 AND tcw_o3550 AND (tcw_m6362a OR lc3_w9947) )   FIRM (was DEPENDS)

**What it makes of the latch (from the equations):** a D latch on `tcw_c`. While `rst_ck` is high
`tcw_o3820` = NOT `tcw_c` and `fld_a_in` = NOT(NOT `tcw_c` OR `tcw_o3820`) = `tcw_c`; while it is
low the pair holds; `rst_c` forces `fld_a_in` low. `tcw_c` is the true output of `tl5`'s latch c
(`notes/operation.md`). The latch's inverse output also goes, on the bus metal `tcw_o3820`, to the
column's last inverter: the row `tc1_x1_u` = NOT `tcw_o3820`, the latched `tcw_c`.

| Transistor | Where | W/L | Gate | Between |
|---|---|---|---|---|
| pull-down | (6570,3706) | 33/20 | `tcw_c` | `vss` and `tcw_b` |
| load | (6652,3711) | 28/52 | `tcw_b` (tied) | `tcw_b` and `vcc` |

### The inverter `tcw_b` = NOT `tcw_c`, x 6450-6710, y 3630-3750

1. **Pad (6468,3650)**: ring, bright centre x 6464-6473 in both metal shots, green hole in the
   clean shot (`tools/tcw_rg.py 6450 3634 6486 3668`: a block x 6464-6472, y 3648-3658, to -19).
   `tcw_b`'s thin metal (x 6466-6478; `px.py` rows 3690 and 3866) ends on it from the south.
2. **Poly row y 3639-3657 east from the pad**: open poly x 6488-6506, salmon under the rail
   x 6509-6563 over field (`textmap.py 6494 3566 6570 3668 3`), open poly x 6566-6590 (`p.sh row
   3650 6440 6700 3`; stripped shot red minus green 34-56).
3. **Buried contact, frame x 6593-6623, y 3636-3665**, plain centre x 6603-6613, y 3645-3653 (chip
   1 R about equal to G, 149/137/74; stripped shot red minus green 7-24). Three things enter it.
   The row from the west: `tr1_band.py row 3650 6582 6610` 13.0/15.4/11.8/14.4/14.8 px in the five
   shots, as at the firm entry of the same build, `row 3565 6436 6465` (11.9/14.0/11.7/13.2/14.9).
   The load plate's neck from the east: `row 3650 6607 6636` 11.8/12.9/11.7/10.1/15.2. The
   diffusion neck from the south: `tr1_band.py col 6608 3648 3682` 15.8/14.3/16.2/18.5, a line, a
   sliver and a line (51|111|65), the ring of a box in the open (trap 24); the sliver at y 3665 has
   diffusion's colour in the stripped shot (red minus green 22-26; field beside it at x 6584-6590
   is -10 to 1), and the neck's side outlines (x 6596-6602, x 6614-6618) run on into the frame
   (`p.sh row 3661`, `3665`, `3670`, `3676`, each `6580 6630 2`). Ambiguity 13.
4. **Output diffusion**: neck x 6603-6613, y 3665-3688; body x 6585-6618, y 3688-3722 (clean shot
   green 129-138/151-157, stripped shot red minus green 22, chip 2 blue 79-88; `tools/opendiff.py
   6556 3600 6700 3780` listed it undrawn). It ends south at the line y 3722; field below.
   `p.sh col 6608 3625 3800 4`, `p.sh row 3708 6544 6700 3`; view `r6_d5` (6x).
5. **Pull-down**: a poly column x 6560-6580 from its top end at y 3673 (field above) to y 3750.
   Two lines cross it, y 3683-3687 and y 3723-3727 (`p.sh col 6570 3655 3800 4`): the body's top
   and bottom edges running on west under it to the ground node under the rail (`row 3708`: tan
   under the rail to x 6553, no edge line at x 6545 at this y; `row 3725`: dark from x 6550 to
   6592, the bottom edge). West of the column the diffusion is the node of the rail's contact
   (6512,3708), the top of the stack of `tcw_o3820`. **The column is the east end of `tcw_c`'s
   gate row y 3732-3750 turned north**: `p.sh row 3741 6524 6592 2` has salmon under the rail, one
   line at x 6544-6548 (the ground column's east edge under the rail, in all four shots), salmon
   x 6552-6566, open poly x 6568-6578; `p.sh col 6563 3716 3760 2` has salmon at y 3730-3750 and
   above y 3720 with the body's bottom edge between. Ambiguity 14.
   South of the row the strip x 6565-6583 is field, not a finger of `tcw_o3820`'s node: `p.sh col
   6574 3738 3814 2` has poly to y 3745, a band y 3746-3758, plain field y 3760-3802 (chip 2
   162/137/80 against field 159/139/88; stripped shot red minus green 16-20 falling to -3) and a
   full line y 3804-3812 before the arm of `tcw_o3820`.
6. **Load**: one poly, a neck x 6626-6646, y 3642-3690 from the box's east side and a block
   x 6626-6678, y 3678-3750 (top edge from review round 6; `p.sh col 6636 3618 3712 3`: poly y 3642-3688, one line y 3690-3698,
   which is the channel's north edge under the poly, poly again from y 3702; `p.sh row 3683 6590
   6745 3`: poly x 6629-6674, the rail's edge at x 6680, pink field under the rail). Channel y
   3694-3722 from the body (x 6618) under the block to the supply pocket (`row 3708`: tan from x
   6685). View `r6_d6`. Ambiguity 17.
7. **Supply contact (6708,3750), a long one** (review round 6: ring x 6696-6720, y 3705-3790; I had
   read only its top, (6702,3720)) in the pocket `D 6680,3700:6722,3900` (drawn before, without a
   contact here): ring in chip 2 and a green hole in the clean shot at x 6696-6705, y 3713-3722
   (`textmap.py 6678 3686 6744 3762 3`).
8. **`tcw_b`'s thin metal** from the pad to y 3880, where `trace/fld.txt` goes on: centre x 6472,
   12 wide. `p.sh col 6472`: dark bars at y 3724-3734 and 3754-3760 (the edges of `tcw_c`'s row),
   y 3769-3779 and 3796-3805 (`rst_ck`'s row), and over the box of the next piece y 3814-3824 and
   3840-3852 with a bright stretch between: `?M 6472,3810 y3858` (trap 27). Ambiguity 16.

### The lower metal x 6362 is `tcw_o3820`: buried contact (6449-6485, 3816-3850)

`p.sh row 3832 6378 6520 3`: the pad (6360,3831) to x 6417, open poly x 6423-6447 (chip 2
146-169/104-133/48-62), a band x 6450-6459, a plain centre x 6462-6474 (clean shot cream
202/178/130 under the thin metal), a band x 6477-6483, diffusion x 6486-6504 to the rail. The same
build as the firm box (6448-6486, 3548-3580) one gate group north (`row 3565`: poly to x 6442,
band, centre x 6460-6468, band, tongue from x 6485). The arm east of the box (y 3807-3835, `p.sh col
6494 3800 3862 3`) is diffusion by chip 2's blue (trap 28: the clean shot is dark red-brown in this
gap and does not tell): arm 169/132/87, poly rows in the same gap 161/125/53 at (6494,3741) and
163/120/51 at (6494,3786), diffusion controls 172/135/82 at (6496,3558) and 176/134/84 at
(6494,2828). It is the west arm of the output node of the stack (`N D 6520,3822 tcw_o3820`).
Ambiguity 15.

**The thin metal of `tcw_b` passes over this box without a contact.** `tools/tcw_rg.py 6452 3814
6488 3850`: the clean shot is green only as a bar y 3836-3842, x 6458-6476, at the box's south
rim; the same bar lies at `fld`'s tie box under the same metal (`tools/tcw_rg.py 6450 3942 6486
3978`: y 3964-3972) and at the rims of the box (6448-6486, 3546-3582), which no metal crosses. The
metal's real end pad has a 10 x 10 hole in its middle (item 1), and the metal keeps its width
across the box (`row 3832`: bright x 6466-6474). Ambiguity 16.

### The x 6362 track (geometry only; `tcw_o3550` firm)

- The three pads on this track were drawn 16-24 px east of their holes. `tcw_m6362a`'s lower pad:
  ring and bright centre x 6357-6366, y 3349-3358 in both metal shots, clean hole x 6357-6369,
  y 3352-3361 (`textmap.py 6345 3328 6402 3379 3`; `p.sh row 3356 6336 6410 3`, `col 6362 3325 3378
  3`): `C 6362,3356` (was 6378,3355). `tcw_o3550`'s upper pad: centre x 6355-6367, y 3437-3443,
  hole x 6354-6366, y 3440-3449 (`textmap.py 6340 3410 6420 3475 3`): `C 6361,3441` (was
  6385,3440). Its lower pad: centre x 6355-6364, y 3567-3573, hole x 6356-6366, y 3567-3576
  (`textmap.py 6340 3540 6420 3600 3`): `C 6361,3570` (was 6385,3567); its poly goes east under
  `lc3_w9947`'s metal (salmon x 6392-6416) and in the open x 6424-6444 (`p.sh row 3570 6336 6452 4`).
- **The metal `tcw_o3550`**: x 6355-6370, y 3441-3570. `tools/tl5_tracks.py v 6362 3430 3590`: no
  metal in both shots only at y 3446-3461 and y 3549-3564 (the two pads' rings) and y 3509-3518 and
  3534-3542 (the two edges of `rst_c`'s gate row, 8-9 px each: bars, not a break); chip 2 alone is
  dim at y 3498-3518 where chip 1 is bright (226/158/96 at (6360,3500)). The clean shot has an
  unbroken pink strip x 6352-6373 from y 3461 to y 3555. Drawn firm: `M 6362,3441 y3570 w=16`. It
  carries `tcw_o3550` to the middle gate of stretch B's stack, so `tcw_o3240`'s equation is firm.
- **It is not one metal with `tcw_m6362a`**: no metal in both shots for 77 px, y 3359-3436.
- **The gate poly's leg lies under the metal x 6320**, not at x 6289 (`tl6` run 2's correction):
  `p.sh row 3304 6276 6350 3` has bare ground x 6276-6300 and poly x 6313-6333; `row 3380 6296 6346
  2` salmon x 6314-6328 under the metal; `col 6322 3280 3300 2` pink field y 3286-3297 between the
  pad (6315,3263) and the row, so the leg is not on that pad. `P 6585,3304 6322,3304 6322,3437
  6361,3437 w=18`: the same two ends.

### Every pad of the bus metals (R20): all contacts

`tools/textmap.py CX-30 CY-27 CX+30 CY+27 3` at each: a ring, a bright centre in both metal shots
and a green hole in the clean shot at `rst_c` (6230,2875), (6226,3526) (mid-run), (6232,3870);
`tcw_m6320` (6316,2790), (6318,3655); `tcw_o3240` (6270,2963) (mid-run), (6272,3180) with no
metal south of it; `tcw_m6362a` (6357,2833), (6362,3356); `tcw_o3550` (6361,3441), (6361,3570);
`tcw_o3820` (6360,3831), (6362,4266); `lc3_w9947` (6404,2748), (6404,2920), (6402,3136),
(6404,3397), (6273,4397). One differs: **`tcw_m6320` (6315,3263)** has a ring and a dim centre in
chip 2, a bright centre in chip 1 ((6316,3269)), the clean hole (x 6312-6324, y 3266-3275) and a
pit in the stripped shot at (6308,3265); view `r6_a2`. Read as a contact, as drawn. `tools/
tl5_tracks.py v` down each track: no stretch of 25 px without metal in both shots but the gap on
x 6362 and the pads' rings.

### `?P 6628,3202:6644,3218`: read again, stays `?P`

`tools/tr1_band.py row 3210 6622 6652`: the band between the poly L and the tie box's centre is
15.6/16.8/13.9/12.9/16.4 px (metal, metal1, acid, acid1, acid1b), two minima with a stripe between
in the metal and clean shots (62|86|49, 97|144|36) and none in the stripped ones. Certain entries
of the same build: the arm's head into the same box from the east (`row 3210 6650 6676`:
11.9/12.1/10.3/8.7) and the tab into `tcw_m6320`'s tie box (`row 3088 6634 6664`:
11.4/11.8/11.4/8.2/9.1). A field gap of this build (`col 6650 3166 3211`, pad | field | box) is
26-27 px with a bright stripe 163/126/112. So the band is 2-5 px wider than an entry and far
narrower than a gap, without a gap's bright stripe; the thin metal's edge (x 6630) lies in it and
can account for the stripe. A width cannot prove the join (trap 46). No change; Ambiguity 12.

### y 2500-2690: nothing of this package

`.venv/bin/python tools/undrawn.py 6380 2500 6760 2700`: 2-3 % undrawn. `tools/busl_mdrawn.py v X
2495 2705` at x 6392, 6406, 6440, 6480, 6600, 6700, 6745: every metal cut is drawn, by
`trace/tl6.txt:226,268` and `trace/tc1.txt:1213,1221,1222` (the one "UNDRAWN" at x 6400 is the two
files' common end). View `r6_n1` with all traces: the four lines of R8 and the ground branch (`tc1`
run 12), the two rails' ends, no gate.

## Run 7 (2026-12-22): the tie of `tcw_o3820`'s load, `tcw_b`'s metal over a box, the last widths

Region x 6440-6700, y 3750-4330. Three re-reads; no new transistor, no net joined or parted
(`tools/t.sh tcw sameconn.py 50c1cae0`: connections identical). Two uncertain items are firm now
and one stays. Full extraction 2514 nets, 5411 transistors, 0 errors, 0 warnings;
`tools/unsure.py --equations`: `tcw_o3820` FIRM, `fld_a_in` FIRM (both were DEPENDS), `tcw_b` FIRM.
Views in `cache/scratch/tcw/`: `r7_b1` (the tie box, four shots, 4.6x), `r7_ov1` (overlay on both
fringed stripped shots, 5.6x), `r7_ov2` (the thin metal over the box, both metal shots and the
clean shot, 5.4x), `r7_w1` (the last inverter). Profiles: `cache/scratch/tcw/p.sh row|col`
(`tools/px.py` in four shots), `tools/tr1_band.py`, and a new one, `tools/tcw_fringe.py row|col`:
a cut at 1 px in chip 1's and chip 2's fringed stripped shots with red minus green beside the
colour (tracing guide, trap 46: what a band holds is read from field's own colour, or its absence,
at 1 px, against a two-net junction of the same cell).

### The tie box of `tcw_o3820`'s load: `B 6585,3789:6609,3820` (was `?B 6586,3796:6622,3838`)

The pad (6648,3785) and the load's gate are one poly; its tail runs west as a row y 3769-3785 to
x 6590 (`p.sh row 3778 6574 6640 3`: orange poly x 6591-6625). Under the tail lie two plain cells
side by side (`p.sh row 3798 6570 6640 2`; `p.sh col 6596`, `6606`, `6616`, each `3756 3846 2`;
view `r7_b1`), and the 2026-11-16 drawing had one poly 30 px wide over both and a box down to the
arm's south edge. They are two different things:

1. **The east cell (6613-6621, 3793-3803) is field**: in chip 1's fringed shot it is green,
   143/174/108, red minus green -23 to -36 for 12 px, the value of the open field west of the box
   (-31 to -51 at x 6576-6578); chip 2's stripped shot -3 to -11; both metal shots red equal to
   green (`tools/tcw_fringe.py col 6617 3780 3816 acid1,acid,metal1`; `tools/tcw_rg.py 6574 3764
   6632 3828 acid1 2`). So no poly and no diffusion there: tail's edge, 12 px of field, the arm's
   north edge (y 3806-3810). It is also the control beside the box: this is what two nets with
   ground between look like here.
2. **The west cell (6592-6600, 3794-3804) is the centre of a buried-contact box**, frame lines
   x 6582-6589 and 6604-6612, y 3784-3792 and 3806-3820: colour of the firm centres of this column
   (`tools/px.py pt 6596,3799 6608,3649 6464,3565 all --r 2`: 156/135/77, 136/125/56, 159/148/90
   in chip 2's metal shot, chip 1's and chip 2's stripped shot, against 162/129/75, 148/130/68,
   162/144/84 at the box (6593-6623, 3636-3665)); chip 1's fringed shot -1 to -14, as that box's
   centre (-7 to -12).
3. **The poly enters from the north through one band.** `tools/tr1_band.py col 6596 3777 3800`
   (metal, metal1, acid, acid1, acid1b): 11.0/12.7/10.8/12.4/9.6 px, one minimum (y 3789); the firm
   entry of the same build, `row 3650 6582 6610`: 13.0/15.4/11.8/14.4/14.8. At 1 px
   (`tools/tcw_fringe.py col 6596 3776 3800`) chip 1's fringed shot is red over green by 8-18 right
   across the band and turns neutral only inside the centre: no stripe of ground between the tail
   and the centre.
4. **The box lies on the arm.** South of the centre: a line (y 3806-3810), a sliver (y 3811-3816),
   a line (y 3818-3820), then the arm (`tools/tr1_band.py col 6596 3798 3829`: 15.4/14.8/15.9/17.8,
   63|92|79 in chip 2's metal shot), the picture of the firm box's south side, where its diffusion
   neck enters (`col 6608 3648 3682`: 15.8/14.3/16.2/18.5, 51|111|65). (a) The outer line lies
   inside the arm: it is a U from (6580-6584, 3810) round y 3818-3820 to (6610-6612, 3810), with
   plain arm on both flanks on its own rows (`p.sh row 3816 6570 6640 2`: x 6572-6578 and
   x 6614-6620), and the arm's north edge on both flanks (y 3804-3812 at x 6574, y 3806-3810 at
   x 6616) is in line with the inner line. (b) The sliver is not ground: at 1 px in chip 1's
   fringed shot the band is red over green right across, the sliver the reddest part (+33 to +49
   at y 3811-3814), and +20 to +27 in chip 2's (`tools/tcw_fringe.py col 6596 3800 3826`); the
   firm box's south side reads the same (+27 to +43; `col 6608 3650 3676`), and the field cell
   12 px east reads -23 to -36.

Drawn: the tail `P 6590,3768:6632,3788`, a tongue `P 6589,3783:6605,3812`, the box's floor
`D 6588,3791:6606,3812` (one with the arm) and the box at its outline. Ambiguity 18.

A thing seen on the way, which changes nothing: at the firm box (6593-6623, 3636-3665) chip 1's
fringed shot has a green spot, x 6593-6599, y 3646-3652 (-31 to -42), on the centre line of
`tcw_b`'s row, between the row's end and the centre (`tools/tcw_fringe.py row 3650 6584 6606`;
`tools/tcw_rg.py 6580 3626 6634 3678 acid1 2`); chip 2's stripped shot is red right across. It is
enclosed by red on all four sides, so it is not field running in from outside: the box's floor
where no poly covers it (tracing guide, trap 26). The row and the plate's neck then end inside one
window, 6-7 px apart in chip 1; both are tied to the node there either way.

### `tcw_b`'s thin metal across the box (6449-6485, 3816-3850): `M`, was `?M 6472,3810 y3858`

The metal: body x 6466-6480, edge lines x 6462 and x 6484 in both metal shots, a pink protected
strip x 6462-6484 in the clean shot (`tools/tcw_fringe.py row 3705 6452 6494 metal,metal1,acid1b`,
`row 3870`). Read as the tracing guide's trap 27 asks, at its own place with its own controls:

1. **The two metal shots do not carry the centre rows.** `tools/eof_edgepair.py 6462 6484 3806
   3860 --rows`: both lines on 41 (chip 2) and 25 (chip 1) of 55 rows, no row without either in
   chip 2; but on the centre rows (y 3826-3840) the lines found stand at x 6459 and x 6481, 3 px
   west of the metal's, and a pair moved by -2 fits better (48 and 36 rows): they are the box's own
   bands (the box is wider than the metal). The clean shot finds the east line at x 6485 on
   y 3818-3835 too (`--layers acid1b`). Trap 27, (b). The uncovered box of the same build at the
   same x, (6448-6486, 3546-3582), has neither line at the metal's x on 44 and 47 of 51 rows.
2. **The margin lines of both fringed stripped shots do** (trap 27, (f)). On plain stretches the
   metal's margin shows as two lines at x 6460 and x 6487-6488 (`tools/eof_edgepair.py 6460 6487
   3690 3722 --layers acid,acid1 --win 3`: both on 33 and 29 of 33 rows; `3862 3900`: 39 and 28 of
   39). Across the box, `6460 6487 3806 3860 --layers acid,acid1 --win 3 --shifts="-6,-4,4,6"`:
   chip 2 both on 44 of 55 rows, one on the other 11, none without; chip 1 both on 41, one on 10,
   neither on 4 (y 3836-3839); a pair moved by 4 or 6 px either way is found on 0-5 rows. Controls
   by the same command: the uncovered box, `6460 6487 3540 3590`: both on 0 and 1 of 51 rows,
   neither on 39 and 38; a real break of the neighbouring thin metal (the x 6362 track between the
   pads (6362,3356) and (6361,3441)), `6350 6375 3372 3428 --win 4`: neither on 48 and 52 of 57
   rows, against both on 36 of 36 on that metal's plain stretch (`3465 3500`).
3. **The clean shot's protected colour over the centre**: cream, red 170-200 at x 6460-6472,
   y 3824-3836 (203/177/127 at (6466,3832)), against 87/70/53 at the uncovered box's centre
   (6464,3565); the pink strip runs up to the box from both sides. On y 3840-3846 the clean shot is
   dark right across, the box's south band: 6 rows that nothing but the lines of item 2 covers
   (trap 27, (b): a break inside the box's own outline bar is not excluded).
4. No pad and no contact: the lines' spacing is 22 px in the metal shots and 28-29 in the fringed
   ones, as on the plain stretches (22; 27-30); the contact was read in run 6 (`tools/tcw_rg.py`:
   green only as a bar at the box's rim, as at two controls).

The same test at the same metal's next box, `fld`'s tie box (6450-6486, 3942-3978), `fld`'s
`?M 6471,4000 y3966`, is weaker (`6460 6487 3934 3990`: chip 1 neither line on 12 rows, 11 of them
running; chip 2 both on 25 of 57, one on 29): not this package's item, and not proposed firm.

### `?P 6628,3202:6644,3218` again: stays

`tools/tcw_fringe.py row 3210 6616 6660 acid1,acid,acid1b,metal`: poly under the thin metal to
x 6630, then a neutral stripe x 6632-6636 (chip 1 95/93/95, 66/69/74, 50/49/57; chip 2 red minus
green -4), a dark red plateau x 6637-6639, the box's line x 6640-6642, the centre from x 6648. The
stripe is what the thin metal's margin line gives over a poly that certainly runs on (`row 3741
6474 6498`, `tcw_b`'s metal over `tcw_c`'s row: chip 1 -14, -7 at x 6485-6486, chip 2 +2 to +8),
so it is not evidence of ground; and there is no bright green stripe as in this build's 26 px gap
(`col 6650 3176 3212`: -18 to -27). But 3 px of ground under the margin line would read the same.
Not provable; Ambiguity 12.

### Widths (R23): the stack's third gate and the last inverter have no second part

- **Gate of `fld_a_in`, y 3845-3863**: the gap between `tcw_b`'s metal and the rail is field on
  its row and south of it (`tools/px.py pt 6491,3854 6491,3868 all --r 2`: clean shot green
  138/168/90 and 108/154/77, chip 2 152/134/77, like the field control (6491,3705) 125/189/94 and
  152/138/76, not like the arm (6491,3812) 111/102/93 and 158/120/78); the column's west edge is
  the line x 6508-6514 under the rail (`p.sh row 3854 6470 6520 2`). East of the rail the row has
  the arm north of it and field south (`p.sh col 6568 3828 3876 3`: poly y 3852-3867, then green
  field): no channel. No second part (review round 7 moved the active area on this row to
  x 6511-6558: position, W 47). The stack's west part (review round 6) ends at the line
  y 3840-3846.
- **The last inverter, gate y 4257-4281**: west of the rail the row is open poly with field north
  of it (`tools/px.py pt 6491,4226 6491,4240`: stripped shot red minus green -7 and 1, clean shot
  khaki) and the output's arm south of it; east of the rail the poly ends at x 6565-6575 with
  field beyond (`p.sh row 4269 6540 6600 4`; view `r7_w1`). As drawn.
- **`fld`'s group, y 3940-4200**: `trace/fld.txt` already has the column's west part
  (`D 6488,3956:6504,4070`) and the strip under the thin metal, from its own review of 2026-12-22;
  nothing to add from here.

## Ports

Also in `ports.d/tcw.txt`.

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `tc1_x1_u` | poly | x 6750, y 4383-4401 | out | output of the last inverter, east into `tc1` (its row to the pad (6947,4396)) |
| `ck_a` | poly | x 6750, y 4428-4448 | in | from `tc1`; ends on the pad (6622,4440) |
| `ck_a` | metal | x 6615-6627, y 4450 | ? | the thin metal from that pad, south into `fld` |
| `lc3_w9947` | poly | pad (6275,4405) | in | top of a vertical poly going south; gate input of four pull-downs |
| `tcw_m6320` | poly | x 6205, y 3646-3664 | out | poly going west from the pad (6315,3655); driven here (run 5) |
| `tcw_o3240` | metal | x 6270-6282, y 2700 | out | bus metal, drawn end; driven here (run 5), and runs on north (`tl6`) |
| `vss`, `vcc` | metal | x 6507-6557 and x 6687-6737, y 4450 | - | the two rails |

`rst_ck`, `tcw_b`, `tcw_c`, `fld_a_in` and `fld_y_b` leave through `fld`'s geometry (pads west of
the rail), not through a boundary of this package. `tcw_b` is driven here (run 6) and its thin metal
meets `fld`'s at (6472,3880).

## Ambiguities

1. **Supply assignment** of the two rails (x 6505-6560 ground, x 6690-6740 supply): the layout
   rule (loads towards the east rail), AMB-014. Run 2 adds four loads on the east rail and none
   on the west, which fits.
2. **The buried contact (6580-6600, 3903-3925)** decides that the third gate of `tcw_o3820` is
   `fld_a_in`, that is, that the pair is cross-coupled. Evidence: a heavy box in both stripped
   shots and an outline in both metal shots; interior colour like the two known buried contacts
   of the last inverter; the poly it ties is the gate of `fld_a_in`'s own load, which in this
   chip is tied to the load's source. The other reading (the box is only the strip's head and
   the poly passes beside it) would leave that load's gate untied. Drawn firm.
3. **Two drivers on `tc1_x1`** if `tc1`'s assumed joins (its Ambiguities 13 and 17, AMB-020) hold:
   see "The last inverter". Not resolved here; nothing of `tc1`'s is changed.
4. Stretch B's east side, AMB-015: **settled in run 5** ("Run 5", items 12-14). The strip is
   diffusion, the inverter's output leaves west through a buried contact, and the tie of its load
   is the box (6615-6652, 3495-3528) that run 2 saw, not a box at the block's west end.

5. **The load block and its arm north are drawn as one poly** (run 3). Between the block's
   channel and the arm lies a dark line at x 6657-6663, read as the diffusion's east edge under
   the poly (the west edge shows the same way at x 6630). If they were two polys the load's gate
   would be untied and the arm a wire of `tcw_o3240` ending at y 3368. The net of the arm is the
   same either way.

6. **Tie 1's box on D_E** (run 4): the box (6584-6610, 2830-2860) meets D_E through one band
   (y 2826-2838) and nothing proves diffusion under the band but the build (the load's gate must be
   tied, and the same tie is at every load of this column). If it were not on D_E the plate, and
   with it T_E2's gate, would float. Drawn firm.
7. **T_E2's sliver** (6592-6620, 2936-2946) between the gate block and the lower box reads
   field-like in the stripped shot (red-green 1-10). Read as diffusion: it is 10 px between two
   edge bands, T_E1's diffusion reads the same beside its gate, and without it `tcw_o2993` would
   have a gate block over nothing. If it were field, T_E2 would not exist and the latch would be
   one-sided.

8. **The buried contact (6446-6477, 3195-3225) that puts the bus metal x 6276 on `tcw_o3240`** (run 5). The
   poly's turn south and the box's frame and plain centre are seen in four shots; that the diffusion
   arm y 3231-3241 reaches up into the box rests on the sliver between the box's south line and the
   arm (stripped shot red minus green 16-24, enclosed by lines) and on the build. If the box were
   not on the arm, `tcw_o3240` would have no driver anywhere (its poly ends here, its metal's other
   end is `tc1`'s gates) and pair 2 would be gated by a floating wire. Drawn firm.
9. **The tie box of `tcw_m6320`'s load (6622-6648, 3076-3099)** (run 5): read like the firm ties of
   this column (frame, plain centre R about equal to G in chip 1). If it were not a contact the
   plate would float and the pad of `tcw_m6320`'s thin metal with it.
10. **The plate, its arm and the pad (6623-6656, 3148-3180) are drawn as one poly** (run 5), on
    single lines of 6-8 px where the diffusion's edges pass under. If the pad were a poly of its own
    `tcw_m6320`'s thin metal would end on a pad that drives nothing.

11. **T_C's width** (run 5, review round 5): the strip's tail (6603-6613, 3144-3176) is a sliver of
    5-6 px at y 3166 that neither I nor the reviewer could class. With it T_C is 69 wide, without
    it about 41. The connection is the same.
12. **The last 10 px of `tcw_o3240`'s poly L** into the tie box of its load (`?P 6628,3202:6644,3218`):
    "Run 5", item 15. If it did not enter, the column (T_C's gate) would be on no net but the L.
    Read again in run 6 with `tools/tr1_band.py` and controls ("Run 6"): 2-5 px wider than a
    certain entry, far narrower than a field gap; not provable from these photos.
    Run 7, at 1 px in the fringed shots: a neutral stripe of 3-4 px at the thin metal's margin
    line and no green one; the margin line alone gives that over a continuous poly ("Run 7").
    Review round 7 leans to a join (no dark line between the metal and the box's frame in chip 1's
    metal shot) and does not exclude 3 px of ground either.
13. **The diffusion neck's entry into the box (6593-6623, 3636-3665) from the south** (run 6)
    decides that the inverter's output is `tcw_b`. Evidence: the ring of a box in the open (line,
    sliver of diffusion colour, line) and the neck's outlines running on into the frame. If it did
    not enter, `tcw_b` would be a row tied only to a load's gate, with no driver, and the body an
    inverter output that goes nowhere. Drawn firm.
14. **The pull-down's gate column is one poly with `tcw_c`'s row** (run 6): under the rail's east
    margin the only line across the row is the ground column's edge, seen in all four shots. If the
    column were a poly of its own it would be a gate on no net. Drawn firm.
15. **The buried contact (6449-6485, 3816-3850)** (run 6) puts the lower metal x 6362 on `tcw_o3820`: frame,
    plain centre, the build of the firm box at (6448-6486, 3548-3580); that the arm east of it is
    diffusion rests on chip 2's blue (87 against 51-53 for poly in the same gap). Without it
    that metal, and the last inverter's gate, would have no driver (its poly ends here).
16. **`tcw_b`'s thin metal over that box**: drawn `?M 6472,3810 y3858` in run 6 (trap 27: dark
    for 10 and 12 px with a bright stretch between, in both metal shots); **firm since run 7**
    (2026-12-22: the margin lines of both fringed stripped shots across the box, with controls;
    "Run 7"). Not excluded: a break inside the box's south band, 4-6 rows (y 3836-3846). And no contact of the metal on the box:
    the clean shot's green is a bar at the box's rim, as at two controls, not a hole in the middle.
    A contact there would make `tcw_b` and `tcw_o3820` one net, an inverter's output shorted to the
    latch's.
17. **The load's neck and block are one poly** (run 6), on a single line y 3690-3698 where the
    channel's edge passes under. If they were two the load's gate would float.
18. **The tie box of `tcw_o3820`'s load (6585-6609, 3789-3820)** (run 7; `?B` from 2026-11-16 until
    then). Firm on: the build and the band widths of the firm box (6593-6623, 3636-3665) on both
    its sides; its outer south line lying inside the arm's outline; no field colour in either band
    at 1 px in the two fringed shots, with the field cell 12 px east as the control. The overlap of
    poly and diffusion inside the box is not seen (it never is). If it were not a contact the
    load's gate, the pad (6648,3785) and the gate of `fld_a_in`'s third pull-down would float.

## Review

### Run 2's review (2026-11-17 15:25 -0600)

Round 1, full review of run 2's two pieces (the last inverter with the two rows from `tc1`,
x 6430-6760, y 4190-4455; the loads and the third pull-down east of the rail, x 6545-6760,
y 3840-4200), by a fresh agent on Claude Fable 5.2, at commit `b197dbb`; 13 images in
`cache/scratch/tcw/review-1/`. The older geometry north of y 3660 was not under review.

Told to suspect: the buried contact (6576-6603, 3898-3926) that makes the pair cross-coupled;
whether the poly y 3872-3900 and the rectangle under the thin metal are one poly, and the
diffusion under it; whether the strip x 6603-6622 passes under the block (6600-6680, 4028-4056)
to the strip y 4062-4080; the block's link to the pad (6646,3986); the east end of the strip
y 4062-4080; the row y 4383-4401 under both rails; the buried contact (6455-6478, 4294-4320);
the thresholds of `tools/tcw_cls.py`.

Checked and found correct (views at 3-5x in two or more shots, `tools/px.py` profiles, the
follower): every item above. The buried contact: row y 3915 of the chip-2 stripped shot reads
box interior x 6583-6596, a 12 px dark line, the strip x 6613-6620, the same form as the two
load ties (rows y 4120 and y 4250); field west and south of the box; the poly continuous down
x 6590 into it. The poly and the rectangle are one (the lines at y 3902 and y 3933 are the
diffusion's edges and continue at x 6674). Pad, link and block are one poly. The strip
y 4062-4080 has no top edge of its own at x 6612-6638 (the diffusion comes out from under the
block) and a closed east end. Row y 4392 continuous from x 6443 to x 6764 over field under
both rails. The thin metal x 6645 runs pad to pad (214 px).

Findings, all geometry only, all confirmed by me (`px.py row 4042`, `col 6650`, `row 4420`,
`row 3917`) and fixed:

1. The pull-down of `fld_a_in` under the block is about 40 wide, not 25 (diffusion edges cross
   the block at x 6601-6604 and x 6643-6646).
2. `fld_a_in`'s load poly reaches x 6677, not 6670.
3. `fld_y_b`'s load block reaches y 4198, not 4184.
4. The strip is x 6600-6614 at y 3933-3958 (drawn from x 6600 now).
5. The ground rail widens east to x 6586 south of y 4388 (drawn).

Not checked by the reviewer: the arms where they cross the rails' edge lines (x 6556-6572,
x 6676-6686: hidden by the edge line in every shot, inferred from matching edges on both
sides); `tc1`'s rail and contact (6730,4158); a patch `tools/opendiff.py` reports at
(6711-6732, 3943-3987) under `tc1`'s rail; `tc1_x1_u` being `tc1_x1` (that is `tc1`'s alias).
The reviewer also notes that `tools/tcw_cls.py` misreads poly under the thin metal's ghost and
strip edges; `tools/px.py` profiles decide.

    tools/t.sh tcw sameconn.py b197dbb          -> connections identical
    .venv/bin/python tools/sameconn.py b197dbb  -> connections identical

Round 1: no findings that change a connection.

### Run 3's review (2026-11-17 16:00 -0600)

Round 1, full review of run 3's one piece (stretch B's big gate east of the rail, x 6545-6745,
y 3140-3410), by a fresh agent on Claude Fable 5.2, at commit `98e8ecc`; 10 images in
`cache/scratch/tcw/review-2/`. Nothing else was under review.

Told to suspect: whether the output's arm y 3232-3246 is one diffusion from the rail to x 6656
(the dark lines at x 6584-6590, 6605-6611, 6632-6638 read as etch lines; a vertical poly
crossing it instead); the corner (6640-6656, 3232-3252); whether the load block and the long
poly x 6662-6680 are one poly, and whether the block's west part is poly; the buried contact
box; the pad (6616,3272) being one poly with the gate; the thin metal's continuity and other
contacts on it; the drain's east end; anything left out between y 3190 and y 3410.

Checked and found correct (views at 3-5x, `px.py`, `textmap.py`, `follow.py`, `opendiff.py`):
the arm is continuous (chip-2 metal shot plain and uniform, 150/133/65, over x 6586-6607; the
dark lines also cross the poly at y 3210, so they are etch lines; field at y 3221-3226 north of
the arm; no contact on it); the corner (the line at x 6634 is weaker in the arm's mouth: the
metal's edge only); the strip (`px.py col 6648` continuous y 3226-3307 in both chip-2 shots); the
drain (uniform to x 6675, protected tan from x 6679 into the pocket); the pad and gate one poly
(continuous x 6574-6604); both contacts of the thin metal (green holes) and none at (6617,3240),
(6617,3210), (6617,3187); the equation. Block and arm one poly: by elimination only (the block's
west part is poly-coloured and the block has no other way out; the line at x 6657-6663 does not
decide it): Ambiguity 5 stands. A patch `opendiff.py` lists at (6587-6598, 3273-3294) is field
(no outline in three shots), isolated either way.

Findings:

1. **An undrawn poly reaches the tie box from the west**: an L-shaped poly down x 6586-6598 from
   north of y 3150, east along y 3200-3218 under the thin metal (no contact) to at least x 6631;
   the last 10 px to the box are dark in both chip-2 shots. The reviewer classed this as changing
   a connection (it is where `tcw_o3240` leaves). It was in this run's "Read, not drawn" list.
   Confirmed by me (`px.py row 3204`, `3210`, `3216`: metal shot 150/105/45 at x 6590-6605, clean
   shot salmon 220/170/115 under the thin metal, dark from x 6632 to x 6645) and drawn: the poly
   to y 3150, labelled `tcw_o3240`, its last piece to the box as `?P`. The drawing adds a wire
   to an existing net inside the package: no nets joined or split, no transistor, no equation and
   no port changes, as the two commands below show; so I count it as not changing a connection
   of the extraction. That is my classification, against the reviewer's label.
2. Geometry only: the block's arm runs 6-8 px south of the block; the drain's bottom edge is
   y 3407. Fixed.

Not checked by the reviewer: the tie itself (no poly is seen on the box's interior; it rests on
the frame); the drain's last 10 px under the rail's edge line; where the L-shaped poly goes north
of y 3150.

    tools/t.sh tcw sameconn.py 98e8ecc          -> connections identical
    .venv/bin/python tools/sameconn.py 98e8ecc  -> connections identical

Round 1: no findings that change a connection.

### Run 4's review (2026-12-22)

Round 3, full review of run 4's one piece (the latch of pairs 1 and 2, x 6430-6745, y 2690-3040),
by a fresh agent on Claude Fable 5.2, at commit `138189f`; images in `cache/scratch/tcw/review-3/`
(the number follows the folders `review-1` and `review-2` of runs 2 and 3, whose records say
"Round 1").

Told to suspect: T_E2's sliver (field-like colour); tie 1's box on D_E through one band; the
diffusion continuous under both gate blocks and the line at x 6594-6600 in T_E1's poly; block and
pad, column and block as one poly; the gaps `tl5_tracks.py` reports in the thin metal; the two
15 px ground strips and their joins at the rail's edge; the two necks; load 2's strip and `tc1`'s
pocket to y 3020; the two boxes west of the rail; anything left out.

Checked and found correct (views at 4-8x, text maps, `px.py` profiles, `tl3_thin.py`, `unsure.py`):
both necks (the rail's own edge line only); the field between pair 1's output and pair 2's ground
box; both ground strips; single 8-10 px bands at each gate block; the sliver (edge lines x 6584-6590
and x 6622-6628 part it from field, and it is redder than the field west of it in three shots); both
gate blocks apart from the rail's gate rows (field at x 6573-6578 for T_E1, 14 px of pink for T_E2);
pads, column, blocks and plates one poly each; the thin metal (bars of 9-11 px only, no hole but
at its two contacts); both load strips into their pockets, the pocket tan to y 3020, the rail's
end at y 2698; neither net depends on an uncertain item.

Findings:

1. **Changes a connection: a pull-down gated by `rst_c` at (6476,2877) was missing.** Confirmed by
   me (`px.py row 2877`, `row 2897`, `row 2856`, `row 2850`, `col 6476`, `col 6488`, `col 6468`;
   views `f1`, `f2`; "Run 4", item 15) and drawn: the strip `D 6460,2845:6493,2892` under the
   row. `tcw_m6362a` = NOT((`lc3_w9947` AND `tcw_m6320`) OR `tcw_o2993` OR `rst_c`).
2. Geometry only: the stacks' nodes and channels run west to x 6460 (the pull-downs under the rail
   are about 90 wide, drawn 42-50). Confirmed (`px.py row 2944`, `row 2728`, `col 6480`; overlay
   `ov3`) and drawn as two diffusions x 6460-6505.
3. Geometry only: T_E2's block has a stub west to x 6576 over field. Drawn.

Could not check: that the poly enters each of the three buried contact boxes (tie 1, the lower
box, the two west boxes): bands of 10-13 px, no field colour seen in them; they stand on the build
(Ambiguity 6). The chip-1 metal shot has a blemish on the thin metal at y 2812-2832; that stretch
rests on chip 2.

    tools/t.sh tcw sameconn.py 138189f   -> CONNECTIONS DIFFER (3 differences): the transistor
        gate rst_c : tcw_m6362a <-> vss, and tcw_m6362a's equation before and after

Round 3 (at 138189f): one finding that changes a connection, fixed.

Round 4, fix check of round 3's three fixes, by a fresh agent on Claude Fable 5.2, at commit
`c93b933`; 5 images in `cache/scratch/tcw/review-4/`. Checked (views at 4x or more, `px.py` rows
and columns, both `sameconn.py` runs against `138189f`: only the new transistor and its equation
differ): the strip's two edge lines at x 6454-6458 and x 6492-6496 at y 2856 in both metal shots
and the stripped shot, both crossing the poly as steps at y 2868-2884, the east line absent at
y 2830 and y 2900; no line down x 6489 from y 2826 to y 2858 in three shots; south of the row one
node to the rail at y 2900; field east of the strip (pink in the clean shot, x 6508-6520 at
y 2856). The widened areas: rows y 2728, 2772, 2812, 2944, 2982 show the line at x 6454-6458 and
no other before the rail's edge; the area ends at y 2718 and about y 3014; both boxes sit on their
output nodes. The stub: its end line at x 6570-6574, field at x 6558-6570, so it does not reach
the gate row. No findings.

Three geometry remarks of that report, taken up after it: `rst_c`'s poly ends at about x 6510
(drawn to x 6508 now, over the field); pair 2's contact box has its west frame at x 6514-6522 (its
diffusion drawn from x 6512 now); the gate row y 2910-2930 reaches about x 6555 (drawn).

    tools/t.sh tcw sameconn.py c93b933          -> connections identical
    .venv/bin/python tools/sameconn.py c93b933  -> connections identical

Round 4 (at c93b933): no findings that change a connection.

### Run 5's review (2026-12-22)

Round 5, full review of run 5's two pieces (pair 3 and its unit, y 3030-3245; the re-reads in
stretch B, y 3230-3620), by a fresh agent on Claude Fable 5.2, at commit d57c4fa, 2026-12-22.
Told to suspect: the buried contact (6443-6473, 3195-3225) that joins the bus metal x 6276 to `tcw_o3240`;
whether T_C's column lies on diffusion; the contact (6507,3186); the tie box (6622-6648,
3076-3099) and whether arm, plate and pad are one poly, apart from the head south of it; the strip
west of the rail; the moved tie of `tcw_o3550`'s load and its 9 px strip; the box (6448-6486,
3548-3580) and the lobe south of it; the strip of stacks 1 and 2; anything undrawn in x 6440-6507.
It made 20 views at 4.5-7x in all shots (`cache/scratch/tcw/review-5/`) and measured with
`px.py`, `textmap.py`, `opendiff.py`, `unsure.py --equations`.

Findings, none of which changes a connection; all checked by me:

1. The notes called `tcw_o3240`'s equation "now firm"; `unsure.py --equations` prints DEPENDS,
   through `?M 6375,3437 y3570`. Confirmed (my own run of it); the notes and `notes/operation.md`
   corrected.
2. The top ground box's west edge is x 6499-6508 above y 3060, not x 6490. Confirmed (`p.sh row
   3048`: field to x 6500, edge x 6503-6509; `col 6486`: field to y 3054). `D 6508,3037:6555,3078`.
3. Gate rows: the rows y 3340-3358 and y 3407-3427 run on over field to about x 6578 (drawn 6562,
   6572). Confirmed (`px.py row 3349`, `row 3417`: poly to x 6579); both extended. `tcw_o3550`'s
   row is 26-28 long west of the rail (drawn 18 all along) and runs to about x 6594: not changed
   (one path of one width; over field at its end).
4. T_C's tail at y 3166 is a 5-6 px sliver it could not class: width only. Ambiguity 11.

It could not check claim 13 (the poly L's entry into the tie box: a 14 px band with a 4 px
plateau): I had drawn it firm and put it back to `?P` (Ambiguity 12); `tcw_o3550`'s metal and
pads (outside the round; it saw no metal on the track at y 3385-3415, which is between the two
lines: `tcw_m6362a` ends at y 3368, `tcw_o3550` starts at y 3437); and the poly row y 3172-3190
under its three thin metals west of x 6440. Found as drawn: the contact (6507,3186) (pits, ring
and bright centre, green speck); both bands across the whole active area; the single edge lines
across the column at y 3106 and y 3177; strip, band, centre, band, poly at the tie box (`row
3086`); arm, plate and pad one poly; field at y 3186-3192; the turn south into the box of
`tcw_o3240`, box and arm sharing one west outline (x 6450-6456, y 3198-3240), the sliver R=G in
chip 1 like the box's centre; only the four gate rows west of the rail; the strip of stacks 1 and
2 diffusion (red minus green 17-23 against -5 to -14); strip and arm of the inverter's tie
continuous (`col 6608`), no box at the plate's west end; the west box as R84's; the lobe a dark
rim enclosing nothing.

Geometry-only fixes (items 2 and 3) and the `?` put back, against the reviewed commit:

    tools/t.sh tcw sameconn.py d57c4fad        ->  connections identical
    .venv/bin/python tools/sameconn.py d57c4fad ->  connections identical

Round 5 (at d57c4fa): no findings that change a connection.

### Run 6's review (2026-12-22)

Round 6, full review of run 6's batch of four pieces (the inverter `tcw_b`, y 3630-3750; the
buried contact of `tcw_o3820`; the x 6362 track; the pads of the bus metals), by a fresh agent on
Claude Fable 5.2, at commit 00f185c, 2026-12-22. Told to suspect: the diffusion neck's entry into
the box (6593-6623, 3636-3665); whether the gate column is one poly with `tcw_c`'s row; the
diffusion under the column and its ground end; the load's block and neck as one poly; the contact
(6702,3720); the strip south of the row; whether the arm at (6486-6504, 3808-3836) is diffusion and
the poly reaches the box; a contact of `tcw_b`'s thin metal on that box and the metal's continuity
over it; `tcw_o3550`'s metal at chip 2's dim stretch and at `rst_c`'s row; the gap between the two
metals; the leg's place; the pad (6315,3263). It made 12 views (`cache/scratch/tcw/review-6/`) and
measured with `px.py`, `textmap.py`, `unsure.py --equations`, `amr_supply.py` and the extraction.

Findings, none of which changes a connection; all checked by me:

1. **The active area of the stack of `tcw_o3820` runs west of the rail**, x 6479-6500, y 3714-3838;
   the arm drawn in run 6 is its south end. Confirmed: `p.sh col 6482 3690 3860 6` has pink (field
   under the thin metal's margin) to y 3708, a line at y 3714, tan between the gate rows down to
   y 3834, a line y 3840-3846 and pink again; `p.sh row 3741` and `row 3786` have one edge line at
   x 6474-6478 and none between x 6488 and the rail's edge in either metal shot (trap 38); view
   `review-6/g1` shows the outline's rounded corner at (6478,3715). `D 6478,3716:6502,3838` added:
   the gates of `tcw_c` and `rst_ck` are about 66 wide, not 45. R23's finding again, for this stack.
2. The load block's top edge is y 3678 at x 6648-6678, not y 3668. Confirmed (`p.sh col 6660 3654
   3700 3`: field to y 3666; `row 3664`: field x 6656-6668). `P 6626,3678:6678,3750`.
3. The supply contact is a long one: ring x 6696-6720, y 3705-3790, bright centre x 6702-6714,
   y 3717-3783 in both chips (`textmap.py 6684 3696 6732 3800 3`). `C 6708,3750 s=18x70`.

It could not check the overlap of poly and diffusion inside either box, nor the join of the west
strip to the nodes under the rail's edge line (no room for a gap there), and did not re-read `?P
6628,3202`. Found as drawn: the box (6593-6623, 3636-3665) a buried contact with the neck
diffusion (chip 2 stripped shot red minus green 15-25) and the sliver between the neck's own side
lines; column and `tcw_c`'s row one poly (one 6 px line at x 6544-6548, the node's edge); field
between the column's top and `tcw_b`'s row; the ground node continuous to the column; the plate one
poly; the strip south of the row field; the arm diffusion and the poly into the box; no contact of
`tcw_b`'s metal on the box (all three stripped shots like `fld`'s box under the same metal, not
like the end pad's hole); the three contacts of the x 6362 track on their holes; `tcw_o3550`
continuous (chip 1 bright and the clean shot pink through y 3498-3518) with no contact on `rst_c`'s
row; no metal at y 3359-3436; the leg under x 6320 with 12 px of pink between it and the pad
(6315,3263); all sixteen pads listed, (6315,3263) among them (a blot of chip 2); `tcw_o3240`'s end
at (6272,3180); no gate in y 2500-2690; both rails on their own supply only.

Geometry-only fixes (items 1-3), against the reviewed commit:

    tools/t.sh tcw sameconn.py 00f185ce        ->  connections identical
    .venv/bin/python tools/sameconn.py 00f185ce ->  connections identical

Round 6 (at 00f185c): no findings that change a connection.

### Run 7's review (2026-12-22)

Round 7, full review of run 7's batch (the tie box of `tcw_o3820`'s load; `tcw_b`'s thin metal over
the box (6449-6485, 3816-3850); the widths of the stack's third gate and the last inverter; the `?P`
at `tcw_o3240`'s tie box, unchanged), by a fresh agent on Claude Fable 5.2, at commit 0c879b1,
2026-12-22. Told to suspect: which of the two cells under the tail is the box's centre and which is
field; whether the tongue enters the box or the tail passes north of it; ground in the sliver
y 3811-3816 (a notch in the arm's edge); the arm as one diffusion past the box; the box drawn to its
outline; a break of the metal inside the box's bands, a contact on the box, the box's own lines at
the metal's edge, chip 2's dim stretch y 3866-3890 and the bar y 3876-3884; a second part of either
pull-down in the gap between the thin metal and the rail. It made 23 views
(`cache/scratch/tcw/review-7/`, 4x and more, the four shots) and measured with `px.py`,
`tr1_band.py`, `tcw_fringe.py`, `eof_edgepair.py` and the extraction.

Findings, neither of which changes a connection; both checked by me:

1. **The load plate of `tcw_o3820` is larger than drawn**: about x 6628-6678, y 3768-3853, not
   x 6628-6668, y 3768-3838. Confirmed: `p.sh col 6673 3756 3866 3` has open poly (chip 2
   150-171/111-138/43-61) from y 3771 to y 3852 with single lines at y 3807-3813 and y 3837-3840
   (the arm's two edges under it) and field from y 3861; `p.sh row 3822 6620 6696 3` and `row 3847
   6616 6696 3` have poly x 6667-6677 east of the thin metal's edge line (x 6661-6664), the plate's
   own edge at x 6680-6683, and the band y 3841-3852 over the plate's whole width.
   `P 6628,3768:6678,3853`; the supply pocket now from x 6684. The load is about 28/50, not 28/40.
2. **The third gate's row and active area**: the poly's west end is x ~6499 (drawn 6492), and the
   active area under it is x 6511-6558 (drawn 6500-6545). Confirmed on `p.sh row 3854` (edge lines
   x 6508-6514 and x 6557-6563). `P 6498,3845:6600,3863`; the column split at y 3840 with
   `D 6511,3832:6558,3876` for the gate. W 47 (was 45).

Found as drawn: the east cell field (like the strip west of the box in four shots); the west cell
the box's centre by its frame and the U-shaped ring (colour alone does not tell a box's centre from
plain diffusion); the north band 11.0-12.6 px against 8.7-10.3 for single lines, no field colour
at 1 px; the south ring's inner line in line with the arm's north edge (y 3809 at x 6617), the outer
line y 3818 inside the arm, the sliver red in three shots; the arm one diffusion from the rail to
the plate; the tail continuous to the pad; nothing else on the box; `tcw_o3820` FIRM. The margin
lines of `tcw_b`'s metal across the box, the uncovered box and the real break, re-run with the same
results (chip 1: no line on 4 rows); the protected centre 213/166/97 against 163/135/76 uncovered;
no pad; no contact (the clean shot's green is an L along the south rim and east of the row's end,
as at `fld`'s box; the end pad's hole is a 10 x 10 block); the metal continuous to y 3902 (the bar
y 3878-3882 is the edge of `fld`'s strip, chip 2's orange at y 3866-3877 a blemish). Both pull-downs
without a second part (`px.py col 6492`: field in the gap at y 3846-3873 in four shots; field north
of the last inverter's row on both sides of the rail).

`?P 6628,3202:6644,3218`: not decided by the reviewer either. It leans to a join (chip 1's metal
shot has no dark line between the metal and the box's frame, red at least 93 and orange at
x 6629-6639; the frame band there is one line of 4.6-7.7 px against 10-11 px on the box's east
side); 3 px of ground under the margin line is not excluded. Stays `?P`.

It could not check: a break inside the box's own bands under `tcw_b`'s metal beyond what the margin
lines show; the tie box's north band against a narrow two-net control (the cell has none).

Geometry-only fixes (items 1 and 2), against the reviewed commit:

    tools/t.sh tcw sameconn.py 0c879b15         ->  connections identical
    .venv/bin/python tools/sameconn.py 0c879b15 ->  connections identical

Round 7 (at 0c879b1): no findings that change a connection.

## Not done

Nothing is left to draw. One uncertain item, and what belongs to other packages:

- **`?P 6628,3202:6644,3218`**: the last 10 px of `tcw_o3240`'s poly L into the tie box of its
  load. Read in runs 5, 6 and 7 (widths, then 1 px in the fringed shots) and not provable from
  these photos (Ambiguity 12): the thin metal's margin line lies in the band. `tcw_o3240`'s
  equation does not depend on it (`tools/unsure.py --equations tcw_o3240`: FIRM). Left as it is
  unless a new method turns up.
- Ambiguity 3 (two drivers on `tc1_x1` if `tc1`'s open join `tc1_x1_u` holds) is `tc1`'s to settle;
  what this package adds: the driver here is NOT `tcw_o3820`.
- `fld`'s `?M 6471,4000 y3966` is the next box under `tcw_b`'s thin metal; run 7's test there is
  weaker than at this package's box ("Run 7"). `fld`'s.
- Re-read items: R16, R19, R23, R33 done for the whole column (runs 4-7); R20 done for this
  package's bus metals and pads (run 6); R84 (the two `?B` of stretch A) done in run 4.

Method: `tools/px.py` rows and columns in the four shots at every junction, `tools/textmap.py` for
contacts, `tools/tr1_band.py` for entries into boxes, `tools/tcw_fringe.py` for what a band holds
(1 px, the fringed shots, against a two-net junction beside it), `tools/tcw_rg.py` for holes under
a thin metal, `tools/eof_edgepair.py --layers acid,acid1` for a thin metal over a box;
`tools/tcw_cls.py` only for a first look in the open (it misreads under metal).

## Notes from `tc1` (coordinator, from the 2026-11-17 handoffs)

Two poly rows enter this region from `tc1` at x 6750: y 4385-4405 (`tc1_x1_u`, seen to about
x 6445, passing under the ground rail x 6505-6560, not checked for a channel there) and
y 4428-4448 (`ck_a`, ending on a pad with a contact at (6620,4436); metal south along
x 6621). `r8_b0_q_n` comes down a poly under the supply rail's edge at x 6725-6740. These are
this block's to follow.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `rst_ck` is `rst_ck` (`eof` run 2, firm): the output of the lone inverter of the input buffer row.
- The net that clears `tl5`'s latch c is also the 4-bit counter's pass-gate line (`tl3` run 11); it is `rst_c` (`eof` run 99).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn.
- `lc3_w9947` ("a common enable or clock") is the clock net of the left-centre ripple counter (`eof` run 13, piece `ck5`); its driver is not in this block's drawn part nor in the left-centre strips. South of y 2500 between x 6400 and 6750 the pad (6413,2617) with its poly east, `r8_b7_q`'s poly along y 2530 and the metals y 2575-2620 are undrawn (`tlb` run 1).

## Corrections (coordinator, from the handoffs of `tc1` run 12, 2026-11-27)

- The wire `tcw` called m6278 is `tcw_o3240` (the input of `tc1_o3095` / `tc1_o3353` is this block's bus metal x 6276); its source
  is still open.
- The rail x 6505-6560 and `tc1`'s ground rail are one metal by drawing (the branch y 2606-2670 turns south into
  it; `tc1` run 12). AMB-014 updated.

## Corrections (coordinator, from the handoffs of `bd1` run 5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.

## Corrections (coordinator, from the handoff of `tl6` run 2, 2026-11-29)

- Geometry only, `trace/tcw.txt` not edited (same ends, same nets; `tl6` run 2, Tom Seddon): `M 6276,2700 y3225
  w=12` ("runs through the whole stretch (top and bottom not followed)") ends on its second pad (6272,3178): there
  is no metal on x 6276 from y 3187 to y 3695 (`tools/tl5_tracks.py v 6276 2670 4425`), so the line is drawn about
  35 px past its end. Its top is drawn by `tl6` (`tcw_o3240`, to the corner (6276,2665) and east).
- Line 120, `P 6585,3304 6289,3304 6289,3437 6385,3437 w=18` (the gate poly "west, south, east to a pad"): its
  vertical leg lies under `tcw`'s own metal x 6320, y 3300-3450, not at x 6289, where both metal shots show bare
  ground (`tools/px.py row 3372 6270 6335 3 metal,metal1,acid1b`: flat ground x 6270-6297, cream 221/160/113 under
  the metal x 6318-6327; no hole there, so no contact). Same ends. Found by `tl6`'s review round 3.
- The last leg of `lc3_w9947` (`... x6282 y4410`): the metal lies on x 6272-6279 (`tools/busl_mdrawn.py h 4260 5683
  6400`: centre 6275), 6 px west of the drawn centre; same ends.
- `tcw`'s and `fld`'s tracks inside `tl6`'s strip (x 6233-6363, y 2670-4425), which the master list's `tcw` rows list as
  "not re-read (from `tl6`)", are as the two files draw them (`tl6` run 2).

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The pass-gate line of `c4l` (this file's gab line of the 4-bit counter) has a driver (`eof` run 99): `tl4`'s thin metal x 4929 turns east 35 px below its pad (4929,6323) onto
  the metal y 6371, which is `rst_c` (the reset copy, NOT `rst_n`). So in each bit of `c4l` the reset pulls `_m` to vss
  (as `rst_cnt` does in `hc`, `rc`, `hsw`; the cell's node b is vss: `mra` run 7, 2026-12-10); `tcw_o3550` = NOT `rst_c`; `tl5`'s latch c is cleared by
  the reset. The line had a name of its own until the refresh of 2026-12-10 merged it into `rst_c`: where this file
  says that line "has no driver", read this.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- Geometry, not changed (`fld` run 2, review round 2): the `rst_c` row along y 3912 ends at about x 6504 and lies about 4 px south of where it is drawn; it crosses `fld`'s whole
  strip (x 6460-6490) either way, as the gate of t (6475,3912).

## Corrections (coordinator, from the handoffs of 2026-12-24, third pass)

- Review, "Not checked by the reviewer: ... a patch `tools/opendiff.py` reports at (6711-6732, 3943-3987) under `tc1`'s rail": checked by `r9m` run 2 and its
  reviewer. It is field under the middle of the rail: the clean shot grades from pink at the rail's edges to green-grey in the middle with no edge line, and
  neither metal shot has a ring (trap 1). Not a contact, not a diffusion.
