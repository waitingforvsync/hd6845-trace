# Left vertical array (`larr`)

Region x 2400-4780, y 6450-18550. Trace file `trace/larr.txt`.

## Status

The lower section is a 14-bit counter, one row per bit (row s# is MA#), in three carry groups of 7, 3 and 4
rows. Traced on all 14 rows: x 2860-3480, the incrementer and the static pair that holds the bit (cell
`larr_bit`); x 3480-3900, the latch part (cell `larr_lat`); x 4250-4700, the reload latch (cell `larr_rl`)
with the three wide metals through it (rail H and the vertical x 4647-4693 VSS, x 4430-4480 VCC); the hold
device of line Y at rail F's fifth ring (cell `larr_yhold`). Rail E is VSS. Most of the rest of the east
column (x 3900-4720) is `eof`'s. `larr` has no uncertain item.

Left column (x 2400-2860): the input inverter of each of `mal`'s fourteen MA output stages (cell
`larr_mainv`) and every stage's source line: `larr_mdat_m0` .. `m13` = NOT `mac0` .. `mac7`,
`mac8` .. `mac13`, the compared line of row s#, firm. Line H is drawn in place in the two gaps
between the carry groups and below row s13. The carry out of each group and of the counter ends on a poly
band that gates nothing. The loads of the two all-ones lines and the left column's two rails are drawn.

Ninth and tenth runs (2026-12-19): **the first two runs' cells, never reviewed until then, were re-read in
the master row and reviewed in full** (`larr_bit`, `larr_lat`, the Vm lines, Vm4's tie to `vss`; rounds 12 and
13), and **the Re-read items that name `larr` are worked off** (tenth run, "The re-reads of the tenth run"): line
H's east part H3 is poly and runs straight under every metal in all fourteen copies (R50, R74); every rail and
wide metal is one metal through both gaps, and the rows under them there run straight (R6, R74); the
pull-downs of `larr_rl` and `larr_mainv` are as wide as drawn (R22); rail E's two edge lines run unbroken down
to its foot. One width changed: the carry NOR's pull-down of net a also gates under the step-down band (drawn
66 wide until the tenth run; the same three nets). `larr` has no uncertain item, and nothing with a transistor
is known to be undrawn in the region.

Eleventh run (2026-12-24): **re-read item R11 for this file**: the twelve distinct contacts that
`tools/padjoin.py --file larr` lists (seven in the cells, read in the master row; five in place) are as drawn,
each read in both metal shots by trap 16's tests; nothing redrawn ("R11: the contacts two metal items touch").

Twelfth run (2026-12-26): **re-read item R16 for what `trace/eof.txt` draws in the east column** (x 3870-4670,
y 11130-18050; `eof` is a closed prefix, so the region's claim did it): its 140 channels, ten in each row
(cells `eof_yi`, `eof_yg`, `eof_pd`, `eof_ol`, `eof_ld`, `eof_mx`), are channels as drawn in the chip-2 shots in
all fourteen rows; two diffusion outlines of `eof_ol` corrected by 6 and 5 px in `trace/eof.txt`, no connection
changed ("R16: the channels `trace/eof.txt` draws in the east column"; `tools/larr_r16.py`).

Thirteenth run (2026-12-30): **re-read item R23 for the left column** (the VSS rail x 2606-2659, y 6700-18830):
no pull-down at the rail has a second patch beyond it. Read at every copy: `larr_mainv`'s pull-down (fourteen,
one patch 47 wide under the rail), `ral_cell`'s two pull-downs at the rail in `mal`'s fourteen copies, `bl0`'s four
gates in the first gap, and the rail gates of `ur`'s copy of `wl_ckgen` (its two U gates run 14-20 px further east
than `trace/wl.txt` draws them, as one patch: proposed to `wl`). Nothing redrawn ("R23: the rail pull-downs
of the left column"; `tools/larr_r23.py`).

## Inventory

| Piece | x | y | Rows | Notes |
|---|---|---|---|---|
| Upper rows | 2950-4200 | 6543-10924 | 9, tops 6543, 7020, 7498, 7975, 8539, 9015, 9493, 9970, 10447 | one row type, different from the lower one; 87 px extra between the 4th and 5th. findcell master 2950,7020:4200,7497, offsets -477, 0, 478, 955, 1519, 1995, 2473, 2950, 3427. Not traced |
| Lower rows | 2860-4720 | 10992-18063 | 14, tops 10992, 11470, 11947, 12424, 12901, 13379, 13856 / 14549, 15027, 15504 / 16154, 16631, 17109, 17586 | cell `larr_bit`, master is the second row (y 11470-11947). Offsets -478, 0, 477, 954, 1431, 1909, 2386, 3079, 3557, 4034, 4684, 5161, 5639, 6116 (dx 0 for the first seven, 1 after). Tags s0..s13 top to bottom |
| Gap 1 | 2850-4720 | 14333-14549 | - | horizontal poly bands; the carry out of s6 ends here (contact 3094,14390) and the carry-in of s7 arrives. Not traced |
| Gap 2 | 2850-4720 | 15981-16154 | - | same pattern 1650 px lower; carry out of s9 at contact 3095,16040 |
| Left column | 2480-2860 | 6700-18500 | irregular pitch (about 600-800), about 14 cells | between rails at x 2600-2650 and 2790-2824. Not traced. Believed to hold the stages that feed the `maN_drv_in` lines and the carry logic between groups |
| Upper right block | 4450-4780 | 8250-10500 | - | separate logic right of the upper rows; not surveyed |

Columns of a lower row, left to right (master coordinates):

| x | What | State |
|---|---|---|
| 2860-3120 | carry-out NOR with its load; pull-down onto the group line L0 | traced |
| 3120-3300 | loads L1 (net a) and L2 (N2); pass-gate strip (the XOR) | traced |
| 3290-3480 | rail E (VSS) with T1 / R2; inverters N3 (L3) and N4 (L4); gate Pv6 of the stored bit; hold device Pq | traced |
| 3480-3900 | latch part: pass gates Pv2 (Vm2) and Pv3 (Vm3) into X1; load L5 / Pv7 / Pv8 round the rail D boxes (N5); inverter X2 (Pv5, load on the VCC rail 3823-3873); pass gate under Vm5 (Y); clear device (Vm1); the band y 11950-11977 (stored bit) and its write gate (Vm6) | traced, cell `larr_lat` |
| 3900-4250 | Y ends in a buried contact (U-shaped box 3901-3939 x 11772-11800) onto a poly that goes up to 3951-3974 x 11660-11697; Z turns down at x 3950-3972 towards the next row; poly pad with a metal contact at 3958,11847 (a metal segment that runs down into the next row, to about y 11765 there); rail F x 3999-4045 with four contacts (y 11709, 11746, 11784, 11826) = a wide device; strap x 4101-4134; rail G x 4172-4218 | read only |
| 4250-4720 | separate cell per row (contacts on a line at x 4010-4050, loads) | - |

Vertical metal lines through the lower rows (x in master coordinates): rail A 2955-3003
(VSS), L0 2880-2900 (per group), carry 3063-3085 (row to row), rail B 3105-3178 (VCC),
rail E 3300-3400 (VSS), Vm1 3428-3448, rail C 3478-3528 (VCC), Vm2 3552-3575, Vm3
3599-3621, rail D 3648-3697 (VSS), Vm4 3727-3750 (tied to VSS), Vm5 3771-3795, VCC
rail 3823-3873, Vm6 3903-3922; further right (not traced) a segmented line 3949-3966,
rail F 3999-4045, rail G 4172-4218, rail H 4259-4301, a line 4336-4357. Vm1-Vm6 start
at the top of s0 (y 11045), run straight through both gaps (checked on the metal
shot) and end in the routing channel below the array (y 18100-18480), see Ports.

Tools made for this block: `tools/larr_asc.py` (second run: ASCII class map from
measured colours; noisy, only worth it for one junction at a time), `tools/larr_px.py` (print colours of points or profiles of
a composite in all four layers: the way the doubtful junctions below were settled),
`tools/larr_cls.py` (false-colour map field / diffusion / poly from the colour ratio
of the chip-2 stripped composite, good in open areas), `tools/larr_mont.py` (several
crops in one picture, with `--trace`), `tools/larr_fuse.py` (metal outline on a
stripped layer; of little use). Composite: `tools/t.sh larr composite.py larr_row
2860,11380:4820,12040 --offsets "0,0 0,477 0,954 0,1431 0,1909 0,2386 1,3557 1,4034
1,5161 1,5639 1,6116"`. In the composite the chip-2 stripped layer (`acid`) shows poly
orange also where metal was.

## Logic

### Lower row, x 2860-3480: the incrementer (traced, extracted)

Net names carry the row tag. All of this is extracted from the trace except where
marked believed.

- `larr_a` = NOT carry-in. Load L1 on rail B; pull-down gate P2 (the carry-in) to T1,
  which is on rail E (VSS).
- `larr_n4` = NOT `larr_g6`. Load L4 on rail C; pull-down gate Pv6 to R2, on rail E.
  `larr_g6` is the poly gate at 3358-3385 x 11752-11862: the stored counter bit Q. N4's poly goes a
  long way: Ph4, buried contact to the pass-gate strip, arm, P4, metal strap, along
  the bottom, up under rail A.
- `larr_n2` = NOT `larr_n4` (so = Q). Load L2 on rail B; pull-down gate P4 to R2.
- `larr_cout` = NOR(`larr_a`, `larr_n4`) = carry-in AND Q. Pull-downs to rail A (VSS):
  gate `larr_a` 66 wide under the bar and about 45 more under the step-down band, east to the active edge at
  x 3111-3117 (tenth run: "The re-reads of the tenth run", piece 4; the extraction prints 131/24 for the
  L-shaped channel), gate `larr_n4` 138;
  depletion load under rail B with its gate tied to the output by metal.
  `larr_cout` of a row is the carry-in of the row below, by metal x 3063-3085.
- `larr_mid` = carry-in ? `larr_n4` : `larr_n2`, two pass transistors on one strip
  (y 11655-11705), gates P2 and `larr_a`. So mid = carry-in XOR Q.
- `larr_n3` = NOT `larr_mid` = NOT (carry-in XOR Q): the inverted sum. Load L3 on rail
  C, pull-down to T1. N3 leaves right along a diffusion strip (y 11640-11660) to the
  clocked pass gates under Vm2 and Vm3.
- `larr_l0_gN`: one vertical metal per group, pulled to VSS by every row whose
  `larr_n4` is high (Q low). So it is high only when all Q of the group are 1, if
  something pulls it up (the pull-up is not in the rows: left column, not traced).

- **The bit is static.** `larr_g6` sits on a diffusion strip (3400-3422 x 11872-11975,
  measured continuous) that runs into the band along the bottom of the row. `larr_n2`
  (= Q, the output of the second inverter) is joined to that strip through a long
  channel (about 87 x 19; firm since the ninth run) under a poly plate Pq that is tied to rail E (VSS) by the
  contact at 3330,11890: a hold device, `kind=hold`, believed depletion mode (a gate at
  VSS makes no sense otherwise), the same structure as in cdp2 and rdp3. So
  g6 -> N4 -> N2 -(weak)-> g6 is a static pair, overwritten through the pass gate of
  Vm6 or pulled low by the clear device.

### Lower row, x 3480-3900: the latch part (traced, extracted; cell `larr_lat`)

Per row (net names carry the row tag):

- `larr_x1` <- `larr_n3` through Pv2, gate Vm2 (`mac_cnt`). `larr_n3` is
  NOT (carry-in XOR Q), so this takes the incremented value.
- `larr_x1` <- `larr_x2` through Pv3, gate Vm3 (`mac_ld`).
  `larr_x2` = NOT `larr_ld`: an inverter (pull-down Pv5 onto rail D, load on the VCC
  rail x 3823-3873) whose input `larr_ld` is a poly band (y 11553-11568) that arrives
  from the right. So this takes a value offered from the right: the output of the row's
  reload latch (2026-12-17, third run: "Reload latch" below), which holds what `eof`'s load transistor
  put on `eof_nbox_s#`.
- `larr_x1` is a dynamic node: the gate of Pv7 and two pass-gate drains, nothing else.
- `larr_n5` = NOR(`larr_x1`, Vm4). Load L5 on rail C, pull-downs Pv7 and Pv8 on the
  two sides of a rail D box. Vm4 is tied to VSS (below), so `larr_n5` = NOT `larr_x1`:
  the incremented value, or the value on `larr_ld`, in true sense.
- `larr_y` <- `larr_n5` through the gate under Vm5 (`mac_ck_lo`). Y leaves to the right
  along y 11805-11824 (see Not done for where it goes).
- `larr_g6` <- `eof_wstrap` (line Z) through the gate under Vm6 (`mac_ck_hi`): the write of the
  stored bit. Z arrives from the right along y 11913-11933.
- `larr_g6` -> VSS through the device under the poly from the Vm1 pad (`mac_clr`): a
  clear of the bit.

Believed function: Vm2 = count, Vm3 = load, each samples into X1; Vm5 and Vm6 then
move the new value towards the stored bit. Y and Z are different nodes (Y ends on a
poly, i.e. it is the gate of something further right), so there is at least one more
stage between them that is not traced. Until it is, the polarity of what is written
back and the phase relation of Vm2/Vm3 against Vm5/Vm6 are open.

**Vm4 is tied off.** The line has a contact to the gate of Pv8 in every row, starts
at the top of s0 and ends at 3737,18229 on a diffusion strip (y 18201-18222, tan
under the metal lines, green in the open; nothing crosses it) whose other end is the
contact at the bottom end of rail E (3330,18212). Rail E is VSS, so Pv8 never
conducts: an unused clear of the X1 inverter.

### Reload latch, x 3965-4700, top of each lower row (cell `larr_rl`, third run; master row s1, on all 14 rows)

A static latch of the value that `eof`'s load transistor (cell `eof_ld`, gate `eof_w15998` / `eof_w16218`) puts
on `eof_nbox_s#`. Extracted (`tools/t.sh larr netlist.py`):

```
larr_rlq_s1 = NOT eof_nbox_s1        T2 47/22 at (4619,11624), load T3 22/50 at (4514,11663)
larr_ld_s1  = NOT larr_rlq_s1        T1 47/19 at (4326,11668), load T5 24/53 at (4416,11712)
eof_nbox_s1 <-> larr_ld_s1           hold device T4 17/84 at (4472,11566), gate vss
```

So `larr_ld` is `eof_nbox` latched, in true sense: the load transistor overpowers the weak hold device (the same
17/84 device with its gate on VSS as the one on the stored bit, `larr_bit`), and when it is off the two inverters
keep the value. `larr_lat` then takes NOT `larr_ld` under Vm3. Whether the hold device is a depletion device is
not visible (AMB-002's question).

Read from 14-row medians (`tools/larr_rows.py`: the same profile in every row at master coordinates; `row`,
`col`, `pt`; classes for the clean shot: P poly, G poly over a channel, D diffusion, f field under metal) and
super-resolved medians of the 14 copies (`tools/cdp1_sr.py`), then on views of row s1. Master coordinates:

| Part | Where | Evidence |
|---|---|---|
| `ld` band | poly y 11553-11569 from `larr_lat`'s end (x 3965) under rail F, steps up under rail G (x 4173-4219) to y 11546-11561, under rail H to the head | orange in both chip-2 shots in the open stretches, salmon under the three rails (`larr_rows.py col X 11530 11584 2` at 13 places; `row` at y 11544-11574 over x 4130-4262 for the step) |
| head and its buried contact | poly 4336-4362 x 11520-11581 under `eof_gb`'s metal (no contact: `eof`); window 4342-4358 x 11556-11576, tan 204/178/130 inside a heavy outline | `px.py col 4349 11490 11600 4` |
| neck | diffusion 4358-4376 x 11556-11576 from the window to box A | at (4363,11566) all 14 rows 125-181/93-149/74-106 (median 161/131/94) between dark lines y 11552-11558 and 11576-11584; green open field at (4363,11592) and pink under the thin metal (`larr_rows.py pt`, `col 4363 11540 11600 2 --rgb`) |
| box A and the pad metal | diffusion 4373-4423 x 11554-11606, contact (4393,11580); metal x 4379-4408 down to the pad contact (4407,11668) on the poly pad 4390-4443 x 11652-11695 | both contacts: clean hole R-G -8 / -27, ring dark all round in both chips (`tools/eof_cchk.py`); the metal between them has three dark stretches of 10-12 px only (the edges it crosses) and no hole over the `rlq` band (`tl5_tracks.py v 4393 11560 11700`): no contact on the band |
| T5 (load of `ld`) | the pad's poly runs on south as a block to y 11732 over a strip y 11700-11724 from the VCC diffusion (4448-4530 x 11700-11746, contact (4473,11722) on the wide metal) west to x 4386 | poly over channel 245/175/122 at x 4430-4442 under the wide metal; orange block in the open |
| gate tie of T5 | the pad's west end on a box 4362-4382 x 11653-11681 (window tan, 4367-4379 x 11659-11666); the diffusion E1 (4339-4362 x 11645-11692) runs on under the box (tan x 4343-4376 at y 11675-11678, the box's west outline is open there) and down x 4368-4386 to the strip | chip-2 stripped shot at x 4372, y 11692-11719: R-G 9-28 (field below it: 1), chip-2 metal R-G 33-47 (field 27) |
| T1 | poly column 4317-4336, y 11612-11707, between the VSS diffusion under rail H (contact (4280,11638)) and E1; channel y 11645-11692 | orange in the open gap in both chip-2 shots; D1 and E1 tan under the metals |
| `rlq` band and block | poly y 11612-11629 from T1's column east to a block 4465-4495 x 11612-11690 under the wide metal | salmon under the metals, orange in the open bits between them (`larr_rows.py row 11621 ... --layer metal`) |
| block = T3's gate | the block and the gate 4493-4547 x 11638-11688 are read as one poly: one dark bar x 4495-4503 between them, which is the bar the clean shot shows all the way down the gap between the wide metal and `eof_ga`'s metal (over the VSS band, over the strip, over the VCC diffusion); chip-2 stripped shot at y 11660: orange R-G 35 at x 4500-4504 between the two metal-edge lines, where the field row y 11598 has R-G 2-18 | `px.py row 11650 / 11670 4456 4550 3`; `larr_rows.py row 11660 4476 4516 2 --rgb --layer acid` |
| T3 (load of `rlq`) | strip 4503-4525 under `eof_ga`'s metal, from the arm (y 11614-11632) south to the VCC diffusion; gate y 11638-11688 | `larr_rows.py col 4514` at 1 px: tan to y 11633, no dark line, bright 241/153/119 from y 11640; at the south end a dim line 5 px, tan from y 11693 |
| gate tie of T3 (box 2) | the gate's poly runs east to a box (outer 4542-4582 x 11628-11663, inner 4554-4573 x 11635-11657); a tongue of the arm comes down into it | `j3.png` (6x, four shots) |
| arm | diffusion y 11614-11632 from T3's strip east, in the open from x 4535, to T2's drain strip 4592-4606 | at x 4562: chip-2 stripped R-G 18-24 (the field 15 px north: -17 to 2), chip-2 metal R-G 34-40 (`larr_rows.py col 4562 11588 11640 3 --rgb`) |
| T2 | `nbox`'s poly column 4608-4630 over the box 4592-4699 x 11600-11647; source east of it, contact (4670,11620) on the VSS vertical | bright poly over channel x 4611-4627, one dark line where the column crosses the box's top edge (`j5.png`) |
| `nbox` | heavy box 4602-4634 x 11662-11694 (window tan y 11674-11684) on the north end of `eof_ld`'s diffusion; column up to a band y 11563-11586 that runs west to box 1 (inner 4544-4563 x 11565-11584) on a diffusion island 4518-4541 | `j2.png`, `j5.png` |
| hold device T4 | strip y 11558-11575 from box A east to the island, under a poly x 4430-4514 (to y 11588: its endcap) that is the south part of the VSS-tied band (band y 11527-11549, x 4432-4688, contact (4670,11541) on the VSS vertical, clean hole -16) | poly over channel 245/169/112 from x 4434 to 4512 (plain poly 225/164/119 in the band above); box A's tan to x 4414 and 4426-4428; island tan from x 4520 (`larr_rows.py row 11566 4408 4444 2 --rgb`, `row 11566 4480 4546 2 --rgb`) |

**The 13 copies** (`@inst`, the offsets of `eof_ld`, whose diffusion each copy's heavy box lies on; rows s6
and s11 differ by 1 px from `larr_lat`'s offsets, which the 5 px overlap of the `ld` band takes up). Each row
extracts as the master does (`larr_rlq_s# = NOT eof_nbox_s#`, `larr_ld_s# = NOT larr_rlq_s#`, the hold device,
`larr_x2_s# = NOT larr_ld_s#`; with every package loaded 13 new nets and 65 new transistors, 0 errors). Checked
in every row: the overlay on the clean shot (`cp_a.png`, `cp_b.png`, `cp_c.png`); the residual shift against the
master, 0-2 px (correlation of four clean-shot profiles per row); the six contacts (`tools/eof_cchk.py` at the 84
places: clean hole R-G -41 to +5, a pad without a hole is 40-70); the three profiles `larr_rows.py row 11566 4330
4580 3`, `row 11622 4250 4704 3`, `row 11662 4250 4560 3` (the same classes in all rows); the `ld` band at seven
places in the open (two edge lines with orange or neutral between them in every row) and under the three rails
(poly in every row; under rail F's middle the clean shot is grey in s6, poly at x 4006-4038). Rows that differ
in a photo, not in the layout: s7's two poly bands under the VCC metal are stained yellow-green in the clean
shot, with their outlines, and orange in chip 2's stripped shot (`s7_hold.png`); s6, s12, s13 have patches on
the hold device's gate. Row s0: the head's poly does not run on north into `ur`'s poly row y 10998-11018
(neutral, not orange, at y 11026-11036, x 4322-4358 in both chip-2 shots).

The three wide metals (drawn outside the cell, at full length): rail H x 4257-4303 is VSS (it is the south end of
`ur`'s band, port (4280,11040); free end y 18135); the metal x 4430-4480 is VCC (free top end y 11044; it runs
into the wide VCC band below the array at y 18520, `bot2_metal.png`; inside a cell its east edge is 7 px further
east and its west edge steps clear of the pad); the VSS vertical x 4647-4693 comes from `ur`'s piece (y 11030)
and ends free at y 18135 (no hole, field under it: `bot_vss.png`). `tools/tl5_tracks.py`'s metal test fails on
all three where they cross the edges of `eof`'s devices between the cells; on the views the metal is whole
(`wm1.png`).

### Groups and carry (traced)

- Carry runs from the top row of a group downward, so within a group the top row is
  the least significant.
- Group 0 = s0-s6. Carry-in of s0 (`larr_cin_s0`): P2's top bends left
  (3258-3295 x 11000-11040) into a poly line that runs to x 2897 and turns up
  (2885-2910 x 10945, not followed). The first run drew a contact from this bend to
  the wide metal above it; there is none (see Ambiguities, "s0 carry-in"), and that
  metal is the VSS trunk that becomes rail E. Carry out of s6 (`larr_cout_g0`): contact 3094,14390 in gap 1 onto a
  poly band that runs right along y 14377-14395 and ends at x 3298, west of rail E (2026-12-19, sixth run:
  "The carry bands of the two gaps"; it was "followed to x 3300" until then). It gates nothing.
  `larr_l0_g0` is the metal x 2880-2900 from s0's tap (11332) to s6's (14114); from there `bl0`'s diffusion
  wire carries it west to its load and to `bl0`'s NOR (2026-12-19, seventh run: "The pull-ups of the two
  all-ones lines"; it was "connection to anything else not found" until `bl0` and then).
- Group 1 = s7-s9. Carry-in of s7 (`larr_cin_s7`) arrives as poly from the left column
  along y 14566. `larr_l0_g1` starts at a contact at 2892,14523 whose diffusion leaves
  to the left (2850-2880 x 14508-14540), runs down past s7-s9 and through gap 2 and
  ends on the poly line that is the carry-in of s10 (contact 2893,16171). So the
  carry-in of group 2 is the all-ones line of group 1; whatever conditions it on the
  carry into group 1 must hang on that line in the left column.
- Group 2 = s10-s13. No L0 line: the pull-downs are there but their necks end blind
  at x 2905 (`larr_l0nc_s10`..`s13`). Carry out of s13 (`larr_cout_s13`) continues down to a contact at
  (3096,18122) on a poly band y 18107-18125 that ends at x 3299, west of rail E, and gates nothing
  (2026-12-19, sixth run: "The source lines of m10-m13 and line H below row s13"; it was "not drawn").

### MA latch input inverter (cell `larr_mainv`; fourth run, 2026-12-19)

Beside each of `mal`'s fourteen MA output stages (cell `ral_cell`, copies m0-m13) stands one small unit that no
package had drawn: the stage's **input inverter**. `tools/t.sh larr findcell.py 2520 11490 2850 11670 --region
2400,6450:2950,18700 --orient 0,m0,180,m180` (metal and clean shot) finds fourteen copies, eleven upright
345-347 px south of the centres of m0-m10 and three flipped top to bottom 345-346 px north of m11-m13. The
master is m5's unit (x 2400-2836, y 11452-11672); all of the following is read there.

Traced (2 transistors, 2 nets of its own):

- **`larr_mdat_m5` = NOT `larr_msrc_m5`**, and `larr_mdat_m5` is the data input of m5's latch: `mal`'s pass
  transistor (gate `ck_out`) lies between it and `ral_a_m5`.
- **Input, `larr_msrc_m5`**: a pad with a contact at (2414,11597) (ring and centre in both metal shots, a green
  hole in the clean shot, neutral in chip 2's stripped shot: `px.py row 11596 2390 2700 5 metal,acid,acid1b`),
  and the poly row y 11587-11605 from the pad east under the bundle metal x 2458, the `ck_out` trunk and the VSS
  rail to its end at x 2670 (same profile). The pad's metal leaves it **south** (x 2406-2422, seen at y 11622);
  the metal that comes down the same track from the north turns west at y 11545-11567 and is another net: bare
  ground right across x 2392-2436 at y 11573 in both metal shots (`px.py row 11573 2392 2436 4 metal,metal1`).
  The metal is drawn 63 px, to a port; `follow.py 2413 11640 S --gap 16` runs it on south with two steps west
  to an end at about (2326,13900): not read (Not done).
- **Pull-down** (W/L 47/18) under the VSS rail x 2605-2655: the row over one diffusion, the wire north of it
  and the box with the rail's contact (2626,11630) south of it. Under the rail the clean shot has tan
  (194-202/145-185/132-140) at y 11564-11580, the row's salmon at y 11588-11600 and tan again at y 11612-11652,
  with single edge lines between and no pink; the row is brighter here (235-246/152-184/121-129) than the two
  rows that cross the same rail over field at y 11680 and y 11832 (207-220/139-174/111-123): `px.py col 2628
  11540 11700 4`, `col 2628 11812 11852 4`. West of the rail the ground south of the row is field (the olive
  textured blocks between the metals' margins are open field, trap 28: plain in the metal shots, red minus
  green -7 in chip 2's stripped shot at (2593,11540); the block south of the row reads +19 there, 162/143/108 at
  (2560,11640), which is diffusion's level by trap 21, and is field all the same: both metal shots give it the
  colour of the north block, 164/139/89 against 159/137/88, no edge line crosses the row in x 2518-2600, and the
  box's west side is closed by an edge band at x 2596-2608 on row 11640: review round 3).
- **Output wire, `larr_mdat_m5`**: a diffusion wire y 11559-11579 from the box at its west end (below) east
  under the VSS rail and under the force line `rst_ma` (x 2690-2705; tan right through, no hole, the metal
  keeps its width: `px.py row 11569 2575 2850 5 metal,acid1b`) to the load. In the open it is plain in both
  metal shots (blue 80-87 in chip 2, green 117-119 in chip 1, against 57-65 and 75-89 for the poly row 25 px
  south: `px.py col 2593 11536 11616 4`, `col 2674 11540 11616 4`).
- **Depletion load** (W/L 30/53): the poly block x 2724-2777, y 11534-11598 over the band y 11552-11582 that
  runs from the wire to the box with the VCC rail's contact (2808,11580) (edge lines across the block at
  y 11552 and y 11582 in both chip-2 shots: `px.py col 2748 11522 11606 3`). Its gate is tied to the output:
  the block's south band (y 11587-11597) stands on a buried-contact box (2721-2749, 11601-11630) with one dark
  band of 10 px between it and the box's plain centre (x 2728-2739, y 11611-11621), and the wire's stem
  (x 2699-2722, down the block's west side) enters the box from the west (`px.py col 2733 11584 11640 3`,
  `row 11614 2684 2760 3`).
- **To the latch**: the wire's west end is a second buried-contact box (2546-2577, 11550-11577; plain centre
  x 2555-2564, y 11553-11562). West of it stands a poly bar x 2517-2541, y 11457-11558 whose both ends are
  free (field at y 11440-11450 and y 11570-11580 on its centre line: `px.py col 2528 11430 11612 5`) and whose
  east side has field beside it from y 11490 to y 11532 (`px.py col 2547 11440 11580 4`) and one dark band
  with no field on the rows of two boxes: the wire's, and a like box (2546-2577, 11452-11478; centre x 2555-2567,
  y 11458-11470) on the south end of the pass-transistor strip of `mal`'s m5. The bar is read as tied into
  both (trap 42: one band of 10-12 px, no field seen; the bar has no other end), so it carries the inverter's
  output to the latch. In the RA copies of the cell the same place is the input's buried contact
  (`trace/ral.txt`, "s0's input").

**The other thirteen stages** (placed 2026-12-19 after the master's review, round 3). The cell holds what is the
same at every stage: the gate row from x 2543 east, the pull-down, the wire, the load with its tie, the bar and
its two boxes, and a piece of each rail. Offsets are `findcell`'s on the metal shot (`mal`'s copies lie at the
same offsets within 1 px, so the upper box sits on each copy's strip); m11-m13 are flipped top to bottom, as
`mal`'s copies are. All fourteen extract alike: `larr_mdat_m#` = NOT `larr_msrc_m#`, and `mal`'s pass transistor
of the stage (gate `ck_out`) lies between `larr_mdat_m#` and `ral_a_m#`. Looked at: every copy in the clean shot
at 1.3x (`cache/scratch/larr/c1_a1b_a.png`, `c1_a1b_b.png`; the core is the same in all) and with the trace
outlined (`ov_all_a.png`, `ov_all_b.png`).

**The gate row's west end differs from stage to stage**, and is drawn outside the cell:

| Stage | The row's west end | Drawn to |
|---|---|---|
| m0 | pad with contact (2458,8517) on a bundle metal | fifth run: to `larr_h_s1` ("The source lines of m0-m4") |
| m1 | pad (2415,9124) | fifth run: to `larr_h_s2` |
| m2 | pad (2457,9732) | fifth run: to `larr_h_s3` |
| m3 | pad (2457,10339) | fifth run: to `larr_h_s4` |
| m4 | pad (2457,10989) | fifth run: to `larr_h_s5` |
| m5 | pad (2414,11597) | fifth run: to `larr_h_s6` ("The source lines of m5, m7 and m8") |
| m6 | pad (2458,12399) | the metal 63 px south of the pad (port); surveyed further, Not done |
| m7 | pad (2371,13094) | fifth run: to `larr_h_s8` |
| m8 | pad (2414,13744) | fifth run: to `larr_h_s9` |
| m9 | the row turns south into a poly column x 2519-2537, which 95 px on is the west end of a poly row y 15945-15965 that runs east under both rails past x 2880 | the column, 73 px (port) |
| m10 | the same column, south; still poly at y 16677 (end not read) | 73 px (port) |
| m11 | the column runs north (the unit is flipped) to y 16817, the west end of a poly row that runs east and turns back at x 2855-2875 | 73 px (port) |
| m12 | the column north to y 17468; a row east that turns back at x 2855-2880 | 73 px (port) |
| m13 | the column north to y 18119; a row east past x 2880 | 73 px (port) |

The nine pads are contacts: each has the green hole in the clean shot (52-178 px of green over red within 16 px
of the centre) and a bright centre in chip 2's metal shot, and at each the metal is seen 26 px south of the
centre (red up to 173-228 in chip 2, 203-234 in chip 1) and not 24 px north of it (at most 173 and 148):
`tools/larr_pads.py`. At m2, m3, m4, m6 and m7 (and m5) a second metal comes down the pad's track from the north
and turns west just above the pad without touching it; at m0, m1 and m8 there is none (views at 3.2x in the
metal and clean shots, `c3_pads_m.png`, `c3_pads_a.png`). The five columns are orange poly without a break from
the row to where the table says, with field on both sides at mid height (`tools/larr_cols.py`: blue 45-72 in
chip 2 on the centre line x 2530, edges at x 2516 and x 2538); what each joins was seen at 2.9x in chip 2's
stripped shot (`c4_col_a.png`, `c4_col_b.png`) and is not drawn.

(2026-12-19, fifth run: traced for m0-m5, m7 and m8, the two sections below; the paragraph stands for m6 and m9-m13.)
**Believed, not traced: stage m# takes the compared line of counter row s#.** m5's metal runs (follower) to
about (2326,13900), the height of row s6's line H (`larr_h_s6`, which is the compared line of the row above,
s5); m9's row y 15945-15965 lies at the foot of row s9, where a line H of a row s10 would be if the gap did not
intervene. If the fourteen lines bear this out, s# is bit # and the pad MA# shows row s#'s compared line as
latched by `ck_out` (the latch output is `larr_mdat` OR `rst_ma`, and the pad driver inverts). The fourteen
wires are the next pieces (Not done).

Supplies: the unit's two contacts are on the VSS rail x 2605-2655 and the VCC rail x 2785-2835, which are
`mal`'s rails (its labels); a piece of each rail is drawn in the cell, overlapping `mal`'s piece of the stage.
The rails between the stages are otherwise undrawn (Not done).

Not the unit's, seen and not drawn: two poly rows that cross the column at y 11660-11690 (it turns north at
x 2870) and y 11820-11845 (line H's west end, "Bit numbering" below).

### The source lines of m0-m4 (fifth run, 2026-12-19)

**Traced: `larr_msrc_m#` is one net with `larr_h_s(#+1)` for # = 0..4**, the line H along the top of counter row
s(#+1), which is the compared line of row s# (`mac0` .. `mac4`; H's own join under rail E is the
old `?B`/`?D` of the cell `larr_top_n`, Ambiguities, "Line H under rail E", so the five equations
`larr_mdat_m#` = NOT `mac#` are marked; without the uncertain items the gate is line H's west part
H1). No transistor; five contacts. Each line is a thin metal of the bundle from the stage's pad south to an end
pad on a poly, and the poly from there to H1's west end.

**The metals.** The bundle's tracks are at x 2284, 2328, 2371, 2414 and 2458 (`tools/busl_both.py h Y 2260
2480` at fifteen heights). Above each stage's pad every line already in the bundle steps one track west, in a
staircase, and the new line starts on the east track; the order of the lines is kept. Jog centre lines
(`tools/busl_both.py v` at the mid x of each jog; views at 1.85-2.5x in both metal shots and the clean shot,
`cache/scratch/larr/r5_s1.png` .. `r5_s5.png`):

| Line | Pad | Steps west at y (to track x) | End pad |
|---|---|---|---|
| m0 | (2458,8517) | 9692 (2414), 10256 (2371), 10861 (2328) | (2328,11466) |
| m1 | (2415,9124) | 9648 (2371), 10212 (2328), 10819 (2284) | (2284,11835) |
| m2 | (2457,9732) | 10299 (2414), 10906 (2371), 11515 (2328), 12229 (2284) | (2284,12482) |
| m3 | (2457,10339) | 10950 (2414), 11557 (2371), 12273 (2329) | (2329,12525) |
| m4 | (2457,10989) | 12360 (2415) | (2415,13180) |

Between the steps every stretch passes the two-chip metal test without a break: `tools/tl5_tracks.py v X Y0 Y1`
on each of the eighteen stretches gives only pairs of bars 8-13 px long, the edges of the poly rows that cross
beneath (at y 9850, 10499, 11106, 11672, 11824, 11910, 12473, 12517, 12603, 13080), and no contact hole. (On
x 2413 the clean shot is green for 103 px at y 11449-11551: interference colours there; both metal shots are
bright.) Each end pad has a ring and a bright centre in both metal shots, a green hole in the clean shot and a
pitted box in chip 2's stripped shot, and the metal reaches it from the north only (views at 3.6-4.2x in four
shots, `r5_e0.png`, `r5_e1.png`, `r5_e23.png`, `r5_e4.png`; `tl5_tracks.py`: 18-20 px of ring, then the hole at
y 11468, 11836, 12486, 12530, 13182).

**m0's end pad and m2's metal are two metals end to end on the track x 2328** (trap 33). m2 steps onto the
track 40 px below the pad and runs on south over the poly that leaves the pad. Between the pad's ring (y
11473-11488) and the jog's own north edge line (y 11500-11505) lie 10 px of open poly, orange in both metal
shots (156-170/116-117/62-68 in chip 2, 129-138/80-86/37-41 in chip 1: `px.py col 2327 11440 11530 3
metal,metal1`; the same on the columns x 2318 and x 2336). m2's metal has no contact on the column under it
(`tl5_tracks.py v 2328 11492 11720`: no hole).

**The polys** (edges from `tools/larr_hrow.py col 2560` and `col 2740`, the two open stretches of the left
column, in both metal shots; drawn 20 wide, inside the edge lines):

- m0: the pad's poly leaves it **south**, as a column x 2318-2338 under m2's metal (cream in the clean shot) to
  y 11693, turns east (corner at 5x, `r5_m0sw.png`: field south and west of it) and crosses the column as the
  row y 11672-11693, just south of m5's unit; at x 2843-2863 it turns north and runs up the east side of the
  VCC rail to y 11501-11521, where it turns east as H1 of row s1 (`r5_rows01_a.png`, `r5_rows01_m.png`,
  `r5_m0east.png`). This is the row "y 11660-11690, turns north at x 2870" of the fourth run.
- m1: row y 11824-11844 from the pad east to the column x 2843-2863, which runs south to y 11978-11998 = H1 of
  s2 and ends there (`r5_m1east.png`; `larr_hrow.py col 2852 11960 12080`: poly to y 12001).
- m2: row y 12475-12495 straight east. **Under the L0 metal (x 2880-2900) it steps one track north**: the
  poly widens there to a block y 12455-12496 (salmon in the clean shot from y 12460 to 12490 on x 2890, pink
  above and below: `px.py col 2890 12380 12510 5`; orange block in chip 2's stripped shot) and leaves it east
  at y 12451-12475, which is H1 of s3 (`r5_s3jog.png`, 4x, four shots). One poly: both rows enter the same
  block. The cell's H1 piece lies on field for its first 20 px in this row (x 2860-2880; Corrections).
- m3: row y 12517-12537 to the column x 2843-2863, which runs **south for 400 px** between the VCC rail and
  the L0 metal, past the contact box of s3's tap (2875-2912, 12746-12784: 12 px of ground between, no
  crossing), to y 12932-12952 = H1 of s4 (`r5_m3col.png`, three shots; `r5_m3foot.png`).
- m4: row y 13167-13190 to the column, south to y 13410-13430 = H1 of s5 (`r5_row4_a.png`, `r5_row4_m.png`,
  `r5_m4foot.png`). This is the poly "at x 2848-2862 beside the row" of "Bit numbering".

Each row is poly from its pad to its corner without a break (`tl5_tracks.py rows row 2270 2890 4 11682 11834
12482 12525`, with the rows 22-25 px north and south of each: `P`/`p` along the row, `k`/`.` beside it;
`larr_hrow.py col 2853 ...` for the four columns: one run each in chip 1). No branch: `tools/eof_tee.py` on
the five rows, the four east columns and m0's west column prints two hits, both on the south flank of m3's
row under a rail, (2655,12544) and (2803,12544); the first is the row's own edge with pink field south of it,
the second the clean shot's interference colours over field (khaki in chip 2's stripped shot):
`r5_tee_a.png`, `r5_tee_b.png`. No metal that crosses a row has a contact on it: `tl5_tracks.py v` on x 2372,
2414, 2458, 2502 (the `ck_out` trunk) and 2697 (the force line) across each row finds no hole in the rows'
own y; the one weak hit in a row, (2458,12535), 8 px, is the row's south edge line (the same row under x 2415
reads the same: 173/167/107) beside a blot of the clean shot (`r5_x2458.png`), and the greens beside the
force line at y 11656, 11698, 12555, 13158, 13199 lie outside the rows, in interference colours. The rows
cross both rails over field: their edges are at the same y west and east of each rail.

So the bit order holds for the first five stages: **MA0-MA4 show the compared lines of rows s0-s4**, each
inverted once here, latched by `ck_out` in `mal`'s cell.

### The source lines of m5, m7 and m8 (fifth run, second batch, 2026-12-19)

**Traced: `larr_msrc_m5` is one net with `larr_h_s6`, `larr_msrc_m7` with `larr_h_s8`, `larr_msrc_m8` with
`larr_h_s9`** (the compared lines of rows s5, s7 and s8: `mac5`, `mac7`, `mac8`; marked by
line H's `?B`/`?D` under rail E, as m0-m4). Built as m0-m4; three contacts, no transistor.

| Line | Pad | The metal | End pad | The poly |
|---|---|---|---|---|
| m5 | (2414,11597) | south; west to x 2372 at y 12316 (the staircase above m6's pad) and to x 2329 at y 13052 (above m7's) | (2329,13895) | row y 13885-13905 straight east into H1 of s6 (y 13887-13907) |
| m7 | (2371,13094) | straight south, 1,970 px | (2372,15066) | row y 15056-15077 straight east into H1 of s8 (y 15058-15078) |
| m8 | (2414,13744) | straight south to y 15306, where it turns east for 43 px | (2457,15305) | row y 15294-15315 east to the column x 2843-2863, south to H1 of s9 (y 15535-15555) |

Evidence, by the same commands as for m0-m4: `tl5_tracks.py v` on the six stretches (2414 11614-12306, 2372
12330-13048, 2329 13070-13940, 2372 13110-15090, 2415 13760-15360) has only paired bars of 8-13 px where rows
cross beneath (one stretch of 21 px in chip 2 alone at (2372,14380-14401), bright in chip 1) and the rings of
the end pads; the jog at y 13052 (`busl_both.py v 2350 13030 13080`) and m8's turn (`busl_both.py h` at y
15280-15310: the metal widens east from y 15302) are on views (`cache/scratch/larr/r5b_ov_s6.png`,
`r5b_e8.png`); the three end pads have ring, bright centre, green hole and pits, with the metal on one side and
the poly leaving east only (4x, four shots: `r5b_e5.png`, `r5b_e7.png`, `r5b_e8.png`); the rows' edges are at
the same y at x 2560, 2740 and 2870 (`larr_hrow.py col`), each row is poly without a break
(`tl5_tracks.py rows row 2300 2890 4 13895 15067 15305` against the rows 25 px north and south), and m8's
column is one run from y 15302 to y 15558 (`larr_hrow.py col 2853 15280 15600`, chip 1). `eof_tee.py` on the
three rows and the column: none. Holes on the metals that cross a row (`tl5_tracks.py v` on x 2372, 2415,
2458, 2502, 2697): only the lines' own pads and open ground where a track holds no metal at that y; the green
at (2697,13882) is field between m5's row and the force line's end pad (2697,13852), which stands 12 px north
of the row (`r5b_x2697.png`: the force line does not cross this row). Overlays: `r5b_ov_row5.png`,
`r5b_ov_row7.png`, `r5b_ov_row8.png`.

### The source line of m6 and gap 1's line H (sixth run, 2026-12-19)

**Traced: `larr_msrc_m6` is one net with `mac6`, the compared line of row s6** (`larr_h_s7`: line H of
the boundary below s6, which here lies in gap 1; `larr_mdat_m6` = NOT `mac6`, firm). Three contacts, two
buried contacts, no transistor.

- **The metal** runs from the pad (2458,12399) straight south on the track x 2458, 1,560 px, to an end pad
  (2458,13961): `tools/tl5_tracks.py v 2458 12416 13990` has only pairs of bars of 8-13 px where rows cross
  beneath (m2's, m3's, one at y 12603-12627, m7's and m8's gate rows, m4's, one at y 13255-13277, one at
  y 13841-13863, m5's; one stretch of 21 px at y 13239-13259 fails in chip 2 alone), no hole in the clean shot on any
  row's y, then the pad's ring (y 13939-13956) and its hole.
- **A cross-under beneath the `ck_out` trunk**: the pad stands on the west end of a poly dumbbell y 13951-13971
  that runs east under the trunk (x 2492-2512; cream in the clean shot, no hole: `tl5_tracks.py v 2502 13925
  14000`, `tl5_tracks.py rows row 2430 2600 4 13940 13961 13984`) to a second pad (2565,13961). View at 3.6x in
  four shots (`cache/scratch/larr/r6_m6pads.png`): the first metal reaches the west pad from the north only, a
  second metal leaves the east pad south only, field west of the one and east of the other.
- **The second metal**, x 2559-2577 (`tools/busl_both.py h 14010 2530 2600`, and at y 14060, 14130), runs
  south 217 px to a third pad (2567,14178) (`tools/px.py col 2567 14150 14200 3`: bright centre y 14174-14183,
  the clean shot's green hole y 14174-14186). On the way it passes over `bl0`'s diffusion row y 14105-14122
  (two bars, y 14102-14112 and 14118-14127, no hole: `tl5_tracks.py v 2567 13930 14200`): no contact.
- **The poly** leaves the third pad east as a row y 14166-14186 (`tools/larr_hrow.py col 2700 14150 14200`,
  `col 2740`: 14160-14191 with its edge lines) under both rails (`tl5_tracks.py rows row 2540 2880 4 14152
  14176 14198`; no hole on the row under either rail, `tl5_tracks.py v 2630 14140 14215`, `v 2810`), turns
  south at x 2840-2862 (`larr_hrow.py row 14280 2820 2890`), runs down the east side of the VCC rail to
  y 14387 (`larr_hrow.py col 2853 14140 14420`: one run in chip 1) and turns east as the row y 14362-14382 under
  rail A (`tl5_tracks.py rows row 2840 3030 5 14350 14372 14394`). `tools/eof_tee.py` on the three legs: none.
  Views: `r6_m6row.png` (2.1x, both shots, every package outlined), overlay `r6_ov_m6.png`.
- **Gap 1's line H** is the geometry of the cell `larr_top_n`'s line H 2,862 px south of the master
  (`tools/findcell.py 3000 11478 3365 11545 --region 2950,14250:3420,14480`: 0.93 in the clean shot, 0.88 in
  the metal shot; `tools/px.py row 14358 3000 3372 4 all` against `row 11496 3000 3060 4`: the same numbers),
  drawn in place: the row turns up into a buried contact (3008-3036, 14344-14372), a diffusion strip
  y 14348-14368 under rails B and E (plain in chip 2's metal shot in the open, blue 82-89, where the poly band
  south of it has 56-59; tan under the metals), the stem and the box under rail E (next section), and H3, the
  poly y 14370-14392, east to `eof`'s row (`eof`: `P 4095,14375:4165,14393`). H3 is poly without a break from
  x 3358 to x 4109 (`tl5_tracks.py rows row 3340 4120 6 14359 14381 14403`; `larr_hrow.py row 14381 3355
  4110`), has no branch (`eof_tee.py h 14370 14392 3362 4095`) and no contact from a metal that crosses it
  (`tl5_tracks.py v X 14345 14415` for Vm1-Vm6, rails C and D, the VCC rail, x 3957 and x 4037: no hole on the
  row's own y). Views `r6_gap1H.png` (3.3x, four shots), overlay `r6_ov_gap1.png`.

### The source line of m9 and gap 2's line H (sixth run)

**Traced: `larr_msrc_m9` is one net with `mac9`, the compared line of row s9** (`larr_h_s10`, in gap 2;
`larr_mdat_m9` = NOT `mac9`, firm). No contact: the line is poly from the inverter's gate to the buried
contact of line H.

- The gate row's column (x 2520-2538) runs south from the inverter to a corner and turns east as a row
  y 15944-15964 (`larr_hrow.py col 2575 15900 16000`, `col 2740`, `col 2860`: 15938-15970 with edge lines).
  Nothing goes on west under the trunk (pink there: `tools/px.py row 15955 2440 2545 5`; `r6_m9west.png`, 4x).
  The row crosses the column under both rails (`tl5_tracks.py rows row 2515 2910 5 15955`; no hole on its y at
  x 2630, 2697, 2810).
- **Under the L0 metal of group 1** (`larr_l0_g1`, x 2881-2903) the row turns south and runs 70 px as a
  column x 2882-2902 directly beneath the metal (salmon in the clean shot, 216-223/155-173/109-126, where
  field under a thin metal is pink: `tools/px.py row 15990 2866 2916 3`), with no contact between the two
  (`tl5_tracks.py v 2892 15925 16060`: no hole; the metal keeps its width; trap 13), then east as the row
  y 16013-16033 under rail A, which is H1 of gap 2's copy of line H. `bl0`'s column x 2845-2867 from y 15988
  south is another poly, with ground between (x 2868-2878). Views `r6_m9row.png` (2x, three shots),
  `r6_m9east.png` (3.6x, three shots), overlay `r6_ov_m9.png`.
- **Gap 2's line H** is the cell's 4,512 px south of the master and 1 px east, drawn in place as in gap 1;
  H3 (y 16020-16042) runs east to `eof`'s row (`eof`: `P 4096,16023:4166,16041`), by the same commands at
  y 16031 (poly from x 3355 to x 4109, no branch, no hole on the row under any crossing metal). View
  `r6_gap2H.png` (3.5x, four shots), overlay `r6_ov_gap2.png`.

### The carry bands of the two gaps (sixth run)

**Traced: the carry out of each group ends on a poly band that goes nowhere** (`larr_cout_g0` =
`larr_cout_s6` in gap 1, `larr_cout_g1` = `larr_cout_s9` in gap 2; no gate on either). The contact at the foot
of the carry metal ((3094,14390), (3095,16040)) stands on a pad of a poly band that is the gap's copy of a
row's carry-in poly P2, with no row beneath it: it runs east along y 14377-14395 (gap 2: y 16027-16045) and
ends just west of rail E (7 px short of its metal) in a foot 21 px wide that reaches 8 px further south (x 3277-3298 to y 14403;
x 3278-3299 to y 16051), the stub of P2's turn into a row. Field lies south of the foot (`r6_gap1carry.png`,
3.5x, four shots; `larr_hrow.py col 3285 14368 14425`, `row 14404 3255 3312`; gap 2: `col 3287 16018 16075`,
`row 16054 3255 3312`), and `bl0`'s row y 14425-14447 passes 22 px south of it. So the carry into group 1 and
group 2 is the group's all-ones line alone (`larr_cin_s7`, `larr_cin_s10`: "Groups and carry"), and the
ripple carry out of a group's last row is not used.

**The band and line H are two nets** (`eof`'s Ambiguity 184, its reading (a)). The band's end and line H's
stem under rail E are about 12 px apart, with rail E's west edge line between them. `tools/px.py row 14386 3262 3334
2 all`: chip 1's metal shot has a lighter stripe (105-108) at x 3304-3306 between two dark lines (59 at
x 3300, 79 at x 3308-3310), and chip 2's stripped shot a greenish one (74/91/64 at x 3300-3304) between dark
lines at x 3296-3298 and x 3306-3308: two edge lines with ground between. In the master row the carry-in poly
P2 passes the stem at the same distance and reads the same (`row 11524 3262 3334 3 all`: chip 2's metal shot
104/93/60 at x 3304 between 75 and 90). Chip 2's metal shot in gap 1 is dark right across (58-62): it does not
show the stripe there. Chip 1's fringed stripped shot shows it in gap 1 and at nine rows (a green stripe at
x 3300-3303: `tools/larr_hjoin.py fringe`, first columns).

**Gap 2 by itself** (added after review round 7: the paragraph above is gap 1's and the master's). There chip
1's fringed shot is blotted, chip 2's metal shot is flat dark and chip 1's stripe is weak (72-103 against
55-88). What shows the field is the clean shot: pink at x 3300-3304 on the band's rows (166/124/91, 171/123/110,
138/97/96: `tools/px.py row 16028 3292 3312 2 acid1b`), between the band's salmon end (to x 3298) and the
stem's edge line (x 3306-3308); the reviewer's view `cache/scratch/larr/review-7/gap2_junction.png`.

### Line H under rail E: the re-read (sixth run)

**The box beside the stem is a buried contact, and the stem and the box are one diffusion: the `?B` and `?D`
of the cell `larr_top_n` are drawn firm** (all eleven copies; the two gap copies are drawn the same). So H1
(from the left column), the strip and H3 (the compared line) are one net without an uncertain item, and the
ten equations `larr_mdat_m0` .. `m9` are firm (`tools/unsure.py --equations larr_mdat`).

What the line is under the rail: the diffusion strip turns south at its east end (the "stem", x 3308-3326,
to y 11530) and east into a box (interior x 3333-3346, y 11515-11529; 24 x 27 px over its outline, a buried
contact's size), and H3's poly starts at the box's east side. The strip crosses rails B and E as diffusion and
comes back to poly one track south.

`tools/larr_hjoin.py` reads the junction at the eleven rows and the two gap copies (`larr_hjoin.py row TAG`
prints one copy's profile):

| | s1 | the thirteen copies |
|---|---|---|
| lowest red of the clean shot between stem and box (x 3327-3334) | 125 | 104-131 |
| the box's own outlines on the column through its centre (north, south; they face field) | 73, 41 | 47-73, 37-50 |
| the box's centre in the clean shot | 200/175/130 | 187-205/167-176/126-133 |
| the dark band between the box's centre and H3's poly, chip 2's metal shot (red under 120; the width does not decide, point 2) | x 3347-3358, 12 px | 11-13 px |
| the same in chip 1's metal shot | 12 px | 10-14 px, s8 18 |
| the box's north and south outlines by the same measure, chip 1's metal shot | 12, 10 | 9-14 (s9's north 4) |
| the band at the strip's west end, the buried contact of H1 (`larr_hjoin.py west`) | 13, 17 | 13-15 chip 2, 15-18 chip 1 |
| chip 2's metal shot 9-13 px east of the band | 160/109/52 | orange in all (blue 47-68) |

1. **Stem and box are one diffusion.** In the clean shot there is no outline between them: a dip to 104-131
   where an outline of the same box reads 37-73. Both metal shots do have a line there (red 41-67 at
   x 3325-3330 in s1 and in gap 1: `tools/px.py row 11524 3262 3334 3 all`, `row 14386`), single and about 8 px
   wide: one edge lying on a continuous surface, which is what the end of a poly inside a buried contact is;
   two diffusions side by side would show two outlines with ground between, in every shot.
2. **H3's poly meets the box without field: chip 1's fringed stripped shot shows it** (corrected 2026-12-19
   after review round 7: this point first argued from the band's width, "a box's edge, field and a separate
   poly end would need about 20 px", which is wrong: 40 px west, where the carry-in poly P2 passes the stem,
   a poly edge, field and a diffusion edge fit in 11-12 px by the same measure, x 3298-3309 at s1. The width
   in the metal shots does not decide.) `tools/larr_hjoin.py fringe`, single rows of that shot:

   | | where two nets pass (P2 and the stem, x 3297-3305) | the band east of the box (x 3352-3360) | field at x 3354, 22 px north |
   |---|---|---|---|
   | s1 | a green stripe, 81/120/59 at x 3302 | red over green by 42 or more, 63/21/45 | 99/100/103 |
   | the thirteen copies | green over red by 29-58 at ten (s2 weak, 10; s9 and gap 2 are blotted there, black) | red over green by 15-48 at every copy, dark (red 49-82), no green or neutral sample | neutral at eleven (s5, s9 dark) |

   So the shot that shows 4-6 px of field between two nets at the west junction shows none in the east band,
   at any copy. Both metal shots agree at s1: two minima with ground between in the west (104/93/60 at
   x 3304), one minimum in the east. Rail E's east edge line alone, over field north and south of the box, is
   x 3351-3358 in both metal shots (`tools/px.py row 11495 3336 3372 2`, `row 11545`); on the box's row the
   band is x 3347-3358 and the poly's orange begins at x 3359-3361, directly after it. Tracing guide, trap 42:
   a poly that ends against the end of a diffusion with one dark band between is a tie until field is seen in
   the band.
3. **No contact from rail E** (the first run's reading). The box's centre is tan, red over green by 25-32,
   where rail E's contacts read 2-11 ((3322,11587), (3330,11890): fifth run), and it is the same at all
   thirteen copies; the "greenish patch" north of the box is field under the rail's centre (trap 1; fifth
   run). The bright spot on the box in both metal shots is the metal over a box's centre (trap 26).
4. Not seen, as at every buried contact: the poly inside the box (trap 42's last sentence). What stands in
   for it is points 1 and 2 and the box's size and colour (`notes/layers.md`: "small box at a poly end with a
   heavy dark outline, tan inside"). No control of exactly this kind was found (a certain buried contact whose
   poly leaves under a rail's edge into the open): the reviewer tried the box (3318-3347, 11703-11737), a
   different build, whose band is 11 px.

Besides the photos: H1 is the gate of the MA stages' input inverters and H3 is driven from the row's east
cell, so a grounded line (the first run's reading) would hold ten MA outputs constant.

### The source lines of m10-m13 and line H below row s13 (sixth run, second batch)

**Traced: `larr_msrc_m10` .. `m13` are one net each with `mac10`, `mac11`, `mac12`, `mac13`, the compared lines of
rows s10-s13** (`larr_h_s11` .. `larr_h_s14`; `larr_mdat_m10` .. `m13` = NOT `mac10` .. `mac13`, firm).
Each is poly all the way from the inverter's gate to H1 of a line H: no contact. The gate row's column
(x 2520-2538) leaves each stage towards its line (m10 south; m11-m13, the flipped stages, north), turns east
at a corner and crosses the left column as a row under the VSS and the VCC rail.

- **m10**: corner at y 16681; row y 16661-16681 (`tools/larr_hrow.py col 2575 16620 16720`, `col 2740`,
  `col 2860`: 16654-16686 with edge lines) straight east into H1 of row s11's boundary (the cell's poly,
  y 16662-16682 from x 2861). View `r6b_m10.png` (3x, two shots).
- **m11**: corner at y 16811; row y 16811-16833 east to x 2886, where it turns south: a column x 2864-2886
  (`larr_hrow.py row 17000 2820 2900`: 2858-2891 with edge lines), 330 px, one run in chip 1
  (`larr_hrow.py col 2875 16790 17180`), to H1 of s12's boundary (y 17140-17160), which it joins at its west
  end. The column passes the rows of s11 on their west: the blind neck `larr_l0nc_s11` ends at x 2926, with
  36 px of field between (`tools/px.py row 16972 2850 2930 4`). View `r6b_m11col.png` (3x, four shots).
- **m12**: corner at y 17461; row y 17461-17482 east to x 2887; column x 2865-2887 south 160 px to H1 of
  s13's boundary (y 17617-17637). `larr_hrow.py col 2876 17440 17660` has one 8 px interruption in each chip,
  at different places (y 17561-17568 in chip 1, y 17605-17612 in chip 2): not a break. View `r6b_m12col.png`.
- **m13**: corner at y 18112; row y 18112-18133 east to x 2890, where it steps one track north (x 2864-2890)
  and goes on east as a row y 18092-18112 (`larr_hrow.py col 2930 18060 18160`: 18086-18117) under rail A to
  x 3013: H1 of the copy of line H below row s13. Rail A has no contact on it (`tools/px.py col 2979 18084
  18136 3 all`: salmon 211-219/152-174/112-121 on the row's y, the dark specks of a contact nowhere). Views
  `r6b_m13.png` (3.6x, three shots), overlay `r6b_ov_m13.png` (4x).

The same four checks on each row as on m9's. Nothing goes on west of the column under the `ck_out` trunk
(`tools/px.py row Y 2440 2545 15 acid1b,metal` at Y = 16671, 16822, 17472, 18123: pink at x 2500-2515, the
trunk's west edge line at x 2485, field west of it; a dark blob 12 x 8 px at (2493,17472) is in the clean shot
only: `px.py col 2500 17440 17500 4 acid1b,acid`). No branch (`tools/eof_tee.py` along each leg: none). No
contact where the two rails cross a row (`tools/tl5_tracks.py v X Y-30 Y+30` at X = 2630, 2697, 2810: the only
clean-shot items are the rows' own edge lines, 10-11 px north and south of each row). The rows cross both
rails as poly (`tl5_tracks.py rows row 2500 2900 5 ...` on the row's centre: P/p throughout).

**Line H below row s13** (`larr_h_s14`) is the cell's geometry a third time with no row beneath, 6,594 px
south of the master and 1 px east, drawn in place like the two gap copies (H1, the buried contact
(3023,18090), the diffusion strip y 18080-18100 under rails A and B, the stem and the box under rail E, H3).
`tools/px.py row 18091 3000 3060 4` reads like the master's row 11496, and `px.py col 3240 18064 18140 3` has
the strip (plain, blue 79-88) at y 18085-18094. Under rail E it measures as the thirteen copies above
(`tools/larr_hjoin.py`, line `below`: the dip between stem and box 122/114/77 against the box's own outlines
57 and 44; the box 195/177/132; the east band 12 px in chip 2 and 14 in chip 1; `west`: 13 and 15 px;
`fringe`: red over green by 39 or more right across the east band, 56/17/18, with the field 22 px north
neutral, 111/94/106): the same buried contact. H3 (y 18102-18124) is poly from x 3355 to x 4109
(`larr_hrow.py row 18114 3355 4110`; `tl5_tracks.py rows row 3340 4120 6 18092 18114 18136`), with no hole on
its y under Vm1-Vm6, rails C and D (rail D ends at y 18130), the VCC rail or the metals at x 3958 and x 4038,
and no branch; it reaches `eof`'s row (`eof`: `P 4096,18105:4166,18123`, `mac13`). Overlay
`r6b_ov_below.png` (3.3x, two shots).

**The carry band below s13.** The carry metal of row s13 (x 3064-3086) ends on a pad with a contact
(3096,18122), as in the gaps, and the poly band from it runs east along y 18107-18125 to x 3299, where it ends
in the same foot (x 3278-3299, to y 18133: `tools/px.py col 3288 18118 18160 2 all`: orange to y 18132, the
outline y 18136-18141, field from y 18144; `larr_hrow.py row 18148 3255 3312`: only rail E's edge line). It
gates nothing: **the counter's carry out is not used**. The band and line H's stem are two nets here too
(`tools/px.py row 18116 3290 3314 2 all`: chip 1's metal shot has a light stripe 107-133/101-116 at
x 3304-3306 between dark lines at x 3300 and x 3310, the clean shot pink 132-135/91-93/83-94 at x 3302-3304;
`larr_hjoin.py fringe`, line `below`: a green stripe 88/124/46 at x 3303).

### The pull-ups of the two all-ones lines, and the left column's rails (seventh run, 2026-12-19)

Each all-ones line had its pull-downs and no load in the extraction. **Each has one depletion load, in the left
column between the two rails' x, and no package had drawn either.** Found from the full extraction's list
(`larr_l0_g0`, `larr_l0_g1` pulled down only) and views of the left column at 0.45-0.85x with every trace
outlined (`cache/scratch/larr/r7_leftcol_mid.png`, `r7_leftcol_a.png`, `r7_leftcol_b.png`, `r7_leftcol_n.png`):
these two are the only undrawn units in the column between y 6450 and y 18550.

Traced (2 transistors, no new net, no `?` item):

- **`larr_l0_g0` = NOR(`larr_n4_s0` .. `larr_n4_s6`)** and **`larr_l0_g1` = NOR(`bl0_w14308`, `larr_n4_s7`,
  `larr_n4_s8`, `larr_n4_s9`)**, both firm (`tools/unsure.py --equations larr_l0_g`). So each line is high
  exactly when no row of its group pulls it down ("all ones"), and `larr_l0_g1` also needs `bl0_w14308` low.

**U1, the load of `larr_l0_g0`** (x 2675-2762, y 13938-14112; W/L 37/34), between m8's inverter and `bl0`'s
NOR, standing on `bl0`'s diffusion wire y 14105-14122 (which is `larr_l0_g0` from the L0 metal's contact
(2893,14114) west to the NOR's gate). Views `r7_u1_quad.png` (2.65x, four shots), `r7_u1_tie.png` (5x).

- VCC: the rail x 2783-2833 has an arm west along y 13940-13988 over a box (2692-2736, 13940-13990) with a
  contact at (2707,13958): ring and bright centre in both metal shots (240/229/148 at the centre), pits in
  chip 2's stripped shot, cream with specks in the clean shot (`px.py col 2712 13926 14066 3`,
  `row 13962 2672 2800 4`).
- The plate: open poly x 2675-2759, y 13997-14031 (its edge lines at x 2672-2675 and 2756-2762, y 13989-13995
  and 14031-14037; drawn to their inside). The strip crosses under it at x 2692-2729: two dark lines across
  the plate at x 2690-2693 and x 2726-2732 in both chip-2 shots (`px.py row 14016 2660 2776 3`). South of the
  plate the strip lies 20 px in the open (plain in chip 2, 168-173/132-140/83-88; green in the clean shot).
- The output box (2692-2732, 14058-14108) **is one piece with the wire below it**: along y 14104 the wire's
  north edge line is dark in the clean shot (32-56) at x 2664-2688 and x 2736-2776 and absent (cream,
  171-200/149-195/86-127) at x 2692-2732 (`px.py row 14104 2664 2784 4 acid1b,metal,acid`). Both chip-2 shots
  have a line there (48-90, against 43-50 over field at x 2768: `px.py col 2712 14084 14130 2`, `col 2768`):
  the edge of the metal over the box and its ghost (trap 4), which the clean shot does not have. Along the
  wire's centre chip 2 is plain right across x 2670-2770 (174-182/128-136/81-89): no poly crosses it
  (`px.py row 14115 2650 2790 5`).
- **A metal island with a contact lies on the output box** (centre (2707,14080); metal about x 2688-2734,
  y 14060-14102): ring and bright centre in both metal shots, pits in chip 2's stripped shot, the box cream
  (protected) in the clean shot with the open strip green just north of it. No metal leaves the island: plain
  field west of it (`px.py row 14082 2670 2745 3`), the open strip north, the wire south, the tie box east.
  It joins nothing the box does not; drawn as it is. (U2's output box has the same contact, there under the L0
  metal: the build is the same, and here the wire is diffusion.)
- The tie: the plate's east part (x 2735-2759) runs on south as a leg over field (orange without a break,
  y 13999-14044: `px.py col 2750 13984 14096 3`) into a buried-contact box (2733-2762, 14048-14083): a dark
  band y 14048-14058, a pale centre y 14062-14070, x 2740-2752 (142/134/72 in chip 2, red equal to green in
  chip 1: trap 24's picture of a buried contact's centre; the leg above is 155-161/113-124/51-68), a band
  y 14072-14082, ground from y 14084. The tongue is seen in the clean shot only (review round 9: chip 2's
  shots have a line at the box's west side as at a field-facing edge; no other diffusion is near the box). The output box reaches it by a tongue: on row 14067 the clean shot goes
  from cream (to x 2732) through greenish 96-104/110-123 (x 2736-2740) to the box's dark centre with no
  outline between, where row 14104 has the box's outline (32-41) at the same x (`px.py row 14067 2722 2776 2`).

**U2, the load of `larr_l0_g1`** (x 2763-2930, y 15137-15224; W/L 32/38), the same build turned a quarter,
between `bl0`'s inverter and m9, east of the VCC rail's contact and under the L0 metal of group 1. Views
`r7_u2_quad.png`, `r7_u2_quad_e.png` (2.7x, four shots), `r7_u2_tie.png` (5x).

- VCC: a box (2767-2820, 15164-15208) with a contact at (2786,15187), the rail bulging west round it (ring
  x 2765-2774 and 2795-2798, centre x 2780-2792; clean shot cream x 2771-2816: `px.py row 15187 2756 2940 3`,
  `col 2775 15146 15226 3`).
- The plate: x 2823-2861, y 15143-15223 (its west edge under the rail at x 2819-2822; edges y 15138-15141
  and y 15222-15228: `px.py col 2842 15126 15234 3`), salmon under the rail's margin and red-brown beyond in
  the clean shot. The strip crosses under it at y 15174-15206 (dark lines across the plate at y 15168-15174
  and y 15207-15210) and lies 15 px in the open east of it (`px.py col 2869 15130 15226 3`).
- The output box (2880-2929, 15164-15208) carries a contact at (2903,15187) of the L0 metal of group 1
  (x 2881-2903), which widens east into a pad there (ring x 2882-2894 and 2912-2918, centre x 2897-2909;
  `col 2922 15146 15226 3`).
- The tie: the plate's north part runs on east as an arm y 15143-15159 over field (orange x 2839-2872:
  `px.py row 15152 2812 2926 3`), then **one** dark band x 2875-2884 with no field colour in it, then the
  centre of a buried-contact box (2876-2907, 15137-15164) that lies under the L0 metal: bright in both metal
  shots between two dark bars (trap 26: not a contact; the metal keeps its width), cream in the clean shot
  (185-194/154-177/109-144). The box is open to the output box below it: down x 2894 the clean shot has the
  north band at 78-87 (y 15140-15142), the cream centre y 15146-15156, only a shallow dip (134-147) at
  y 15158-15160, and cream again from y 15162, the output box (`px.py col 2894 15122 15216 2`).

**The two rails of the left column** (VSS x 2605-2655, VCC x 2783-2833). `mal`'s piece at each stage and the
cell `larr_mainv`'s piece covered them except in seven stretches each, which are drawn now: y 7790-7800,
11672-11819, 12474-12513, 13819-14090, 14770-15289, 15945-15984 and 16639-16837 (drawn with 5 px of overlap
at each end; the list is where no metal item of any package 29 px wide or more lay on the rail's x). Each
stretch was read in both metal shots with `tl5_tracks.py v 2630 Y0 Y1 --half 12` and `v 2808 ...`: every
stretch "without metal in both" is a bar of 8-13 px, in pairs about 10 px apart (the two edges of a poly row
crossing beneath: m5's and m7's source rows, the gate rows), except 20 px at (2625,14985) on the VSS rail: a
dark spot about 15 px across in the metal, at the same place in both chips (so probably a hole in the metal
as drawn, not a fault of one die), with the rail's metal passing east and west of it and plain field under
it in the clean shot, as on a control row 56 px north (`r7_vss_14990.png`, 2.4x, four shots; review round 9). No contact of either rail lies in the stretches other
than U1's and U2's (the long greenish stretches the same command reports in the clean shot are the grey-khaki
of field under a rail's middle, trap 1; seen on the views named above). With them `vss` is drawn as 17
separate pieces (24 before) and `vcc` as 11 (18). Not drawn: the VCC rail's two gaps north of y 6719
(y 6461-6499, 6547-6719), where it meets `tla`'s and `ur`'s metal, and both rails south of y 18793.

### The hold device of line Y, and Z's way to the strap (cell `larr_yhold`; eighth run, 2026-12-19)

The knot at rail F's fifth ring (`notes/blocks/eof.md`, Ambiguity 194), master in row s1, x 3900-4102,
y 11818-11960: one transistor, no uncertain item. **Traced: line Y is held from the strap node, and Z is
the strap node.**

- **`eof_wstrap_s1` -> `larr_y_s1` through a hold device** (W/L 20/87 as drawn, gate on `vss`; `kind=hold`,
  believed a depletion device like Pq of `larr_lat` and the one under the VSS poly band of `larr_rl`:
  whether it is one is not visible). `eof_wstrap_s#` = NOT `eof_pdg_s#` = NOT NOT `larr_y_s#` (`eof`'s pieces
  `yi`, `pd`, `ol`), so Y, once written through the pass gate of Vm5, is kept by its own value twice inverted.
- **`larr_z_s1` (old name) is `eof_wstrap_s1`** (one diffusion; an `@alias` until the refresh of 2026-12-19): what the pass gate of
  Vm6 writes into the stored bit `larr_g6_s#` is line Y inverted twice, the same node the selector, the
  compared line and line H take the row's value from.

**Route and evidence** (`tools/t.sh larr px.py row|col ...`, written `row:Y:X0:X1` and `col:X:Y0:Y1`; views
`cache/scratch/larr/r8_k1.png` .. `r8_k4.png`, 4-5.8x in four shots, `r8_j1.png` 8x, overlay `r8_ov1.png`):

- **Y's leg.** From `eof_yi`'s block (D 3896,11770:3946,11824) the diffusion runs south under Vm6, x 3903-3921,
  to y 11892: the clean shot is tan (197-207/169-176/128-136) without a line from y 11816 to y 11888
  (`col:3912:11816:11946`). West of it field separates it from Z's box (open and greenish in the clean shot,
  plain in chip 2, x 3888-3896: `row:11868:3860:3944`). It turns east as a band y 11879-11892 under `mac_clr_y`'s
  metal (x 3948-3966; tan x 3944-3972, `row:11886:3888:4004`) into an area in the open gap between that metal
  and rail F, x 3975-3993, y 11880-11921: down x 3984 no line crosses it from y 11882 to y 11916 (chip 2's metal
  shot 163-173/137-143/73-87, its stripped shot red over green by 10-21, the clean shot reddish), and field is
  seen south of it at y 11930-11936 as the control (clean shot red = green, stripped shot -17 to +6;
  `col:3984:11862:11966`).
- **The band under the block.** From the area a band y 11901-11921 runs east: tan under rail F's west margin
  (x 3990-3998, 189-202/176-187/117-138), then under poly to x 4087, then tan again from x 4090 into the south
  box of the strap (`eof_ol`: D 4098,11900:4146,11957, with the strap's contact (4118,11928))
  (`row:11910:3964:4112`, `col:3994:11874:11946`, `col:4092:11846:11966`).
- **The block is one poly, x 4000-4087, y 11886-11935, and the band is its channel.** East of the rail, in
  the open, three bands of poly colour (chip 2's metal shot orange with blue 48-67, its stripped shot red over
  green by 17-60) lie at y 11888-11898, 11904-11918 and 11925-11933 with only a single line of 4-6 px between
  them (`col:4068:11836:11966`): the two edges of the diffusion band under one poly, not three rows (a gap
  between two polys is 16 px or more). Under the rail the middle band is bright salmon
  (225-244/137-177/114-127: poly over a channel) where the upper one and the pad are cream (210/158/103,
  217/163/101), the lower one dim (152-189/104-129/74-96; poly by chip 2's stripped shot, red over green by 30-63
  along `row:11930:3992:4096` against 0-13 on field under the same rail), and the foot band under the same rail
  is the tan of diffusion (202/164/130) (`col:4020:11850:11966`, `col:4046:11876:11966`).
- **The gate is on `vss`: rail F's fifth ring (4012,11872) is a contact onto the block's pad** (x 4000-4030,
  y 11858-11890, one poly with the block: cream without a line from y 11860 to y 11896 down x 4020 but for
  the hole). `row:11872:3990:4056` in five shots: a ring (x 3994-4004, x 4020-4022) round a bright centre
  (x 4008-4016) in both metal shots, and a hole at x 4006-4018 in all three stripped shots (chip 2 pale
  174-210/130-183, chip 1's fringed shot green 124-157/148-172, the clean shot 144-182/140-180 against the pad's
  cream 189-218/139-166 beside it); east of the pad pink field. As `eof`'s review round 54 read it.
- **Nothing else touches the block**: `eof_pdg`'s stub ends at y 11864 with field to y 11880 (khaki in the
  clean shot, plain in chip 2: `col:4084:11846:11904`); field lies between the block and the foot band
  (y 11934-11938 under the rail, grey-pink; two lines with a lighter sliver in the open).
- **Z's neck and the foot band.** Z's band (`larr_lat`: D 3862,11913:3940,11933) runs on under the open gap
  (chip 2's metal shot flat and plain x 3930-3938) to a neck x 3941-3952 under `mac_clr_y`'s metal (tan
  198-208/157-166/122-134, its east edge the curved line x 3952-3956, pink field beyond: `row:11923:3926:4000`),
  which runs south into the band along the foot of the row, y 11945-11958 (tan without a line down x 3946 from
  y 11920 to y 11956). The band runs east under rail F (tan 202/164/130 from x 3992 to x 4052 without a line: no
  gate) and through two open gaps (chip 2's metal shot flat and plain, blue 82-96: no poly) into the same south
  box at x 4094-4100 (`row:11950:3920:4112`). Field between `larr_lat`'s poly foot (it ends at x 3926) and the
  band's west end (green at x 3929-3932).
- Y and Z are apart: between the run (y 11879-11892) and the neck's top (y 11918) lie two lines with pink
  field between (y 11900-11910, 174-181/113-132/107-117 under the metal: `col:3952:11868:11966`).

Extraction with the master (full, no `TRACE`): 2,535 nets, 5,388 transistors, 0 errors, 0 warnings (2,536 and
5,387 before: one transistor more, and `larr_z_s1` (old name) is one net with `eof_wstrap_s1`). `eof_wstrap_s1` = NOT(`eof_pdg_s1`
OR (`mac_clr` AND `mac_ck_hi`)): the second term is the stored bit's clear transistor seen through the pass
gate of Vm6, a path the extractor reports because Z is now the strap node.

**The thirteen copies** (placed after the master's review, round 10; same run): `@inst larr_yhold` at the
offsets of `eof`'s cells of the east column (`eof_ol`, `eof_pd`, `eof_yg`: dy -477, 477, 954, 1431, 1909, 2386
with dx 0; 3079, 3557, 4034, 4684, 5162, 5639, 6116 with dx 1), and an `@alias` of the old name of line Z (dropped by the refresh of 2026-12-19) for each
row. What shows the rows are alike:

- `tools/larr_yhold_rows.py bands|contact|gap|foot` (written for this; medians of the device's parts in each
  row, at the master's coordinates): under rail F the middle band is the brightest in every row
  (232-242/160-172/107-121 against 203-222/152-169/96-116 for the upper part), the foot band tan
  (192-204/157-172/129-134), the ground east of the pad pink; the ring has a bright centre and a dark west
  side in both metal shots in every row, and the clean shot's hole reads red = green (151-180/139-181) against
  the pad's cream (203-222/149-173) in every row (in row s11 the hole is dark in chip 2's stripped shot and in
  chip 1's fringed one, 79/62/34 and 42/16/3: stains; its ring and centre are there in both metal shots,
  `r8_cp_c.png`); in the open gap the area differs from the field south of it in every row (chip 2's metal
  shot green = red - 32 against red - 16, the clean shot red over green by 21-48 against -16 to +1).
- `tools/larr_rows.py row 11910 3964 4112 2` (the band: tan, poly, tan in every row), `row 11950 3920 4112 2`
  and the same with `--layer metal` (the foot band: no poly in either gap, no line under the rail; the class
  letters P under rail F in rows s2, s7 and s13 are tan by the numbers, `px.py row 15029 3990 4058 4` and
  `row 18066 ...`: 201-207/161-168/123-138), `row 11886 3890 4006 2` (Y's run), `col 4068 11850 11966 2 --layer
  metal` and `--layer acid` (the three bands east of the rail with single lines between), `row 11962 3940 4104 2
  --layer metal` (the foot band's south edge line, unbroken in every row, row s13 included: nothing leaves it
  south).
- `tools/rdp1_rings.py larr_yhold larr`: the contact lies on its ring at every copy (chip 2: shift -2,+2,
  spread 1 px, score 89 or more; chip 1: score 49 or more, three copies more than 8 px off the median in a
  noisier fit).
- Overlays of every copy on the clean shot (`r8_cp_a.png`, `r8_cp_b.png`, `r8_cp_c.png`, 2.9x) and on chip 2's
  metal shot (`r8_cp_m.png`, 1.55x; rows s11 and s13 at 2.9x): each outline on its feature; row s10 at 4.2x in
  two shots (`r8_s10.png`).

Extraction with the copies (full): 2,522 nets, 5,401 transistors, 0 errors, 0 warnings: fourteen hold
devices `larr_y_s#` <-> `eof_wstrap_s#`, gate `vss`, W/L 20/87, and thirteen nets fewer (each line Z is
its row's `eof_wstrap_s#`). `tools/unsure.py --equations eof_wstrap_s`: FIRM in all fourteen rows,
`eof_wstrap_s#` = NOT(`eof_pdg_s#` OR (`mac_clr` AND `mac_ck_hi`)).

### The first runs' cells re-read (ninth run, 2026-12-19 13:02 +0000)

The Review section begins with the third run: the cells of the first two runs (`larr_bit`, `larr_lat`,
`larr_top_n`; 25 transistors a row) and the tie of Vm4 had no independent review, and Re-read items R22, R66,
R71, R73 and R75 name them. This run re-read the master row s1 (views `cache/scratch/larr/r9_m1_a.png`,
`r9_m1_m.png`, x 2850-3380, and `r9_m2_a.png`, `r9_m2_m.png`, x 3370-3910; clean shot 2.4x, metal 1.8x, every
trace outlined: nothing visible is undrawn) and had both cells reviewed in full (rounds 12 and 13).

**The strip under the hold device's plate Pq is firm** (it was `?D`, "cannot be seen", the block's only
uncertain item, fourteen copies; R66). `D 3285,11923:3392,11942`. Evidence, all rows:
- `tools/larr_pq.py lines`: down each of seven columns across the plate (x 3300-3368) the clean shot has two
  single dark lines, y 11917-11922 and y 11941-11945 (4-5 px each), in all fourteen rows; `--layer metal1`:
  chip 1's metal shot has the same two (y 11919-11924, y 11940-11945). A single line of that width under one
  poly is a diffusion edge; two polys side by side would show two outlines with ground between.
- `tools/larr_pq.py bands`: the plate's lower half (between the lines) is redder than its upper half in every
  row (red over green 71-76 against 54-58: 232-241/159-169/117-122 against 213-222/151-164/107-118; s8 and s9
  darker as a whole, 213/141/96 against 207/152/101), the mark of poly over a channel under metal (trap 6).
- Master, `tools/px.py row 11934 3266 3412 4 acid1b,metal1,metal`: open diffusion west of the plate (clean shot
  green 111-120/158-165/84-90, chip 2 plain with blue 86-91) up to the plate's edge line at x 3282-3290; the
  plate's east end in the open, x 3362-3376, is poly (chip 2 orange, blue 51-69); its edge line x 3378-3382;
  open diffusion from x 3386 (green 110-130/150-164, chip 2 blue 81-87), the tab of the g6 strip. No field
  between the plate and either diffusion.
- South of the plate is field: `tools/px.py col 3340 11942 11996 2 acid1b`: pink with blue equal to green
  (186/103/102, 172/88/94) from y 11946 to y 11978. So the plate's south edge and the strip's lie within the
  one line y 11941-11945 (an end cap of a few px at most), and no diffusion passes south of the gate.
The channel is 19 wide (it was drawn 16) and about 87 long. Whether it is depletion-mode is not visible
(`kind=hold`, as before).

**Vm4's tie to `vss` holds** (R73: a vertical metal through the rows whose "only other connection is the strip
below"). View `r9_vm4_tie.png` (x 3285-3775, y 18160-18270, 2.6x, three shots) and `tools/px.py row 18211 3296
3764 6 acid1b,acid,metal`: rail E's foot has a contact (3330,18212) (ring and bright centre in the metal shot,
a pitted box in chip 2's stripped shot) on a box from which one diffusion strip runs east along y 18201-18222:
green in the clean shot and plain with blue 80-91 in chip 2's metal shot in the open (x 3362-3422, x 3638-3722),
tan under Vm1, rail C, Vm2 and Vm3 without poly's salmon, and plain (no orange) in the three gaps between those
metals; it ends in the box of the contact (3737,18229) under Vm4's foot. Nothing else leaves either box. The
line's top end is free like the other five (`r9_vm_top.png`: all six Vm lines end at y about 11045 over field,
both metal shots), every row has the one contact onto Pv8's pad and no arm (`r9_vm4_rows.png`, a mosaic of
x 3700-3772 in the fourteen rows), and it passes both gaps over the rows without a pad (`r9_vm4_gap1.png`,
`r9_vm4_gap2.png`). So `larr_n5` = NOT `larr_x1`, and Pv8 never conducts.

**The necks of the third group end blind** (R66: "the pull-downs' necks end blind"). Mosaic `r9_necks.png`
(rows s1, s9, s10-s13, metal and clean shot): in s10-s13 the neck is a stub with a rounded end at x about 2926
in open field, with no metal over it; the cell draws it to x 2905 (20 px long there; geometry only, left as
it is, because the cell is shared with the rows that have the contact).

**The copies against the master** (R75). `tools/t.sh larr cellcheck.py larr_bit --bbox 2845,11455:3490,11985
--layer acid1b` (and `larr_lat --bbox 3470,11455:3950,11985`, `larr_rl --bbox 4180,11455:4790,11985`): 0.4-8.5 %
of the blocks match badly in the inner rows, 6-21 % in s0, s7 and s10 (the top edges, which are drawn apart)
and in `larr_bit`'s s10-s13 (the west edge, where the third group has no all-ones line). In s2 a cluster at
x 3035-3175, y 12122-12312 is residue on chip 1's clean shot (`r9_s2_blob.png`: chip 2's two shots read as the
master there).

**Geometry only: the carry-in poly P2 of `larr_top_n`** lies at y 11513-11529 (`tools/px.py col 3140 11476
11552 2 acid1b,metal,metal1`: salmon under rail B y 11514-11526 between the strip's edge line and pink field;
`col 3240`: chip 2 orange y 11516-11526), not y 11520-11545: redrawn `P 3083,11522 x3277 w=18`, with its
corner. Overlay `r9_p2_ov.png`.

`tools/t.sh larr sameconn.py c000cdb4` and `.venv/bin/python tools/sameconn.py c000cdb4`, after these redraws
and before the review: both `connections identical`.

**What else the Not done list held, and why it is not work.** (1) "What `eof` leaves of x 3900-4250":
`.venv/bin/python tools/undrawn.py 3900 10990 4780 18140 --cell 110 --near 15` shows the same in every row: x
4230-4340 (rail H and field beside it) and x 4670-4780 (the VSS vertical and field); views with every trace
outlined (`r9_s1_east_a.png`, `r9_s1_east_m.png`, `r9_top.png`, `r9_gap1_east.png`) show field and drawn rows
only. `mac8`..`mac13`'s driver is `eof`'s cell `eof_pd` (the line is NOT `eof_pdg_s#`), drawn. (2) "A diffusion
band north of H3 east of rail E in each gap": it is the band of g6 of the row above (`larr_lat`'s
`D 3398,11950:3828,11977` at rows s6, s9 and s13), drawn since the first run (`r9_gap2_band.png`).

### The re-reads of the tenth run (2026-12-19 14:10 +0000)

Five pieces, a batch of re-reads; no new net and no new transistor. Survey views with every trace outlined:
`cache/scratch/larr/r10_gap1_w.png`, `r10_gap1_e.png`, `r10_gap2_w.png`, `r10_gap2_e.png` (x 2850-4780 of each
gap, 1.4x, metal over clean shot). `tools/t.sh larr sameconn.py eb94a9f1` and `.venv/bin/python
tools/sameconn.py eb94a9f1` after the redraws below, before the review: both `connections identical`.

**Piece 1, `h3`: line H's east part is poly and runs straight in all fourteen copies** (Re-read items R50 and
R74; AMB-054's last sentence). H3 is the row y 11508-11530 (master) from the box under rail E east to `eof`'s
row at x 4100: eleven copies of `larr_top_n`, and in place in gap 1, gap 2 and below row s13. `tools/larr_h3.py`
(new) reads the fourteen alike, in the master's coordinates:

- `larr_h3.py row --layer metal`: in every stretch between two vertical metals (twelve stretches, x 3360 to
  4100, and on east to the column at x 4160) every copy is orange in chip 2's metal shot. `larr_h3.py open X0
  X1` for each stretch gives the medians: chip 2 blue 38-68 (poly under 75, diffusion 85-95: trap 39), chip 1
  green 55-92 (poly under 95, diffusion 114-125), in all 14 x 12 readings.
- `larr_h3.py row` (clean shot): poly's salmon under every metal in every copy (Vm1, rail C, Vm2, Vm3, rail D,
  Vm4, Vm5, the VCC rail, Vm6, `mac_clr_y`'s metal, rail F), with a few samples classed `D` by their red minus
  green (s13 under the VCC rail, the foot copy under rail C): single samples inside a salmon run.
- `larr_h3.py edges`: under each of the eleven metals the row's two edge lines lie at y 11509-11513 and y
  11529-11532 in the clean shot (the median of each of the 154 stretches, eleven metals in fourteen copies;
  four of them have one stray column: y 11503 or y 11542, the ends of the windows), at y 11508-11511 and y
  11531-11534 in chip 2's metal shot (`--layer metal`: both lines on 828 of 840 columns under the metals and on
  933 of 938 in the open; three stretches with a stray column) and at y 11508-11511 and y 11530-11533 in chip
  1's (`--layer metal1`: 816 of 840; ten stretches with a column 3-5 px off), in every copy. So the row does not step a track under rail C,
  rail D, the VCC rail or rail F (trap 10's last paragraph). In the clean shot's open stretches the measure is
  loose (15-25 px between two protected margins): the metal shots and the view decide there.
  Corrected after review round 14: this entry gave the north line as y 11498-11500. That is the south edge of
  the diffusion of the row above, which ends at x about 3820 (`tools/larr_rows.py col 3400 11492 11540 2 --rgb
  --layer metal`: red 48-53 at y 11492-11496 and 66 at y 11510; `col 3850`: 189-209 at y 11492-11504 and 83 at
  y 11510); the tool's north window began at y 11496 and took the darker of the two. It now takes the darkest
  local minimum in y 11503-11514.
- View `r10_h3_rows.png` (the fourteen copies stacked, x 3330-4180, clean shot 1.5x): one straight salmon row
  from the box to x 4055 and open poly (red-brown with a green rim) on to the column, the same in each.

Not read here: the box under rail E (sixth run, `tools/larr_hjoin.py`) and the join to `eof`'s column
(AMB-054, `eof`'s).

**Piece 2, `rails`: every rail and wide metal is one metal through both gaps, and the rows under them there run
straight** (R6; R74 for the gaps). Lines: rails A, B, C, D, E, the VCC rail x 3823-3873, `eof`'s rails F and G,
rail H, the VCC metal x 4430-4480 and the VSS vertical x 4647-4693; gap 1 y 14300-14580, gap 2 y 15950-16200.

- `tools/t.sh larr tl5_tracks.py v X 14300 14580` and `v X 15950 16200` down each centre line (x 2979, 3135,
  3328, 3503, 3672, 3848, 4022, 4195, 4280, 4455, 4670): the stretches without metal in both chips are 7-17 px
  (the edges of the rows beneath) except four, each looked at: (a) rail E, 60 and 68 px (y 14345-14405, y
  15986-16054): line H's strip, stem and box under the rail's centre, as in every row; at x 3344 the bars are
  8-14 px (`v 3344 14300 14580`); (b) the VCC metal x 4455, 40 and 39 px (y 14330-14370, y 15981-16020): `eof`'s
  buried-contact box of the selector's band under the metal; at x 4440 and x 4472 the bars are 7-13 px; (c)
  rail H in gap 1, 30 px (y 14422-14451) over `bl0`'s row: a dark blob at (4275,14436) in chip 2 and a notch at
  (4283,14430) in chip 1, at different places, no hole in the clean shot (`tools/t.sh larr textmap.py 4246
  14408 4314 14462 2`; view `r10_railH_gap1.png`, 5x, both metal shots and the clean shot); at x 4266 and x
  4294 the bars are 8-11 px. No contact of rail H on the row. (d) the VCC rail x 3848 at y 15954-15977, 24 px,
  inside row s9 (9 px at the same place in the master): `tools/larr_railw.py row 3805 3890 15930 15945 ...
  16005` against `row 3805 3890 11896 11911 ... 11971` gives the same profile cut by cut (the X2 load's
  edges under the rail); grain, not a break.
- The dark spots on the rails in gap 1 in chip 2's metal shot (the largest at (3156,14518) on rail B and
  (4460,14470) on the VCC metal) are bright metal in chip 1's (184/163/92, 157/167/103) over plain field in
  the clean shot (`tools/t.sh larr px.py pt 3156,14518 4460,14470 metal,metal1,acid1b`), and the two-chip test
  has no stretch at any of them: dirt on chip 2.
- The rows under the rails: `tools/t.sh larr tl5_tracks.py rows col 14330 14460 3 X ...` (and `15980 16110`)
  with five columns across each of the eleven wide metals: `bl0`'s row (y 14428-14446; gap 2's y 16079-16097)
  lies at the same samples on every column from x 2960 to x 4700; H3 likewise from rail E to rail F (piece 1);
  the carry band from its pad to its foot (x 3100-3290). East of x 4165 the upper row is `eof`'s (it steps at
  the column x 4152-4164 and again at x 4296-4310, as `eof` draws it).
- **Geometry only, two redraws.** Rail A's line began at y 10900, 85 px north of its metal (`ur`'s review
  round 4): the rail begins at the lobe y 10985-11035 on which `ur`'s rail x 2997-3045 steps west (views
  `r10_railAB_top.png`, `r10_railAB_top2.png`); it is drawn from y 10984. Rail B's line was x 3112-3148 at
  full length; its metal is x 3105-3178 in the rows where the cell's pieces draw it so and x 3131-3178 beside the carry NOR
  (y 11500-11640: the cell had a piece `M 3105,11600:3178,11648` with no metal under its west 26 px, removed
  after review round 14; `tools/larr_railw.py row 3085 3195 11610 11620 11630 11646`: metal from x 3131-3133 in
  both chips, the rail's edge line x 3124-3130, open poly x 3118-3123), `ur`'s rail x 3086-3134 north of y
  11035, and **x 3133-3177 in both gaps and below row s13**, the west edge stepping 27 px east at each row's
  end (`tools/t.sh larr px.py row 14480 2940 3190 4 metal`: ground to x 3120, the edge line at x 3128, metal
  from x 3136; `tools/larr_railw.py row 3090 3192 Y` (new) at y 14480, 14545, 16150, 18200 and 18400 has the
  same west edge in both chips, and x 3105 at y 14300-14340, 15960-15990 and 18070). The line is now the strip
  x 3134-3148 that is metal at every y, with pieces x 3134-3176 for the two gaps and the foot (overlay
  `r10_railB_gap1_ov.png`). As drawn until now the line passed 2 px from the foot of the carry-out metal in
  each gap, where 23 px of ground lie between.
- The other lines measure as drawn in the gaps (`tools/larr_railw.py row X0 X1 14410 16060`, both chips):
  rail A x 2958-3004, rail C x 3480-3523, rail D x 3653-3696, rail E x 3307-3350, the VCC rail x 3825-3870,
  rail H x 4260-4302, the VCC metal x 4433-4476, the VSS vertical x 4650-4690. The feet of rail A, rail D, rail
  H and the VSS vertical end at y 18132-18136 with plain ground after the end's edge line (`larr_railw.py col
  18090 18170 2979 3672 4280 4670`).

**Piece 3, `r22`: the pull-downs of `larr_rl` and `larr_mainv` are as wide as drawn** (R22). View
`r10_rl_master.png` (the master of `larr_rl` with the trace, clean shot over metal, 2.75x).

- T1 (47 wide): `tools/larr_rows.py col 4326 11604 11712 3 --rgb --layer metal` (the gate column in the open
  gap between rail H and `eof_gb`'s metal; median of the fourteen rows): poly from y 11616, one dark line y
  11640-11646 (red 36-86), poly over the channel y 11649-11688, one dark line y 11691-11697 (41-59), the end
  cap to y 11706. The two lines are the land's edges: 45-47 between them. Chip 1 the same.
- T2 (47 wide): `larr_rows.py col 4620 11584 11668 2` and `col 4622 11584 11668 3 --rgb` (clean shot, under `eof_strap`'s metal): poly over a
  channel (class `G`, 236-245/172-178/119-127) from y 11599 to y 11644 in all fourteen rows, a dark line at y
  11593-11596 and one at y 11647-11650, plain poly beyond each.
- T3 (the load of `rlq`): `larr_rows.py row 11664 4480 4560 3 --rgb`: channel colour x 4505-4523 between the
  two bars the clean shot has at the edges of `eof_ga`'s margin (x 4495-4501, x 4528-4531), plain poly outside
  them: 22 wide as drawn, to within the bars (a load).
- `larr_mainv`'s pull-down (47 drawn, under the VSS rail x 2605-2655): on the box's rows (y 11615, 11630,
  11648) both metal shots have two dark lines at the rail's east side, x 2648-2650 and x 2658-2662, and on
  rows where the rail lies over field (y 11720-11800) only the second: the second is the rail's own edge
  line, the first the box's east edge, 8-12 px inside it (trap 28's rail gate, the other way round from
  `tla`'s). On the gate's centre line (`tools/t.sh larr px.py row 11596 2584 2684 3 metal,metal1,acid1b,acid`)
  the channel's bright salmon runs x 2608-2644 and the first line crosses the row at x 2647-2650; east of the
  rail the clean shot is pink (field under the margin: 203/118/104 at (2658,11630)). So the channel is 42-45
  wide and does not run on east of the rail; drawn 47, left.

**Piece 4, `anor`: the carry NOR's pull-down of net a also gates under the step-down band** (Ambiguities; the
ninth run's review round 12 asked). Redrawn: the diffusion under the bar now runs on east under the band
to x 3112 (`D [ 3003,11553 x3112 y11640 x3068 y11630 x3003 ]`; it was `D 3003,11553:3068,11630`). The same
transistor (gate `larr_a`, `vss` to `larr_cout`), wider; the extraction prints 131/24 for the L-shaped
channel, which is 66 at L 22 under the bar, about 25 at L 50 under bar and band (x 3068-3093) and about 19 at
L 29 under the band alone (x 3093-3112).

- **The band is in the open.** The carry metal from the row above ends on its foot at y 11545 and the
  carry-out metal begins at y 11633; between them both metal shots show open poly (chip 2 170-174/121-131/55-64
  along y 11616, x 3076-3106). The ninth run's entry "not readable under the carry metal" was wrong about the
  metal.
- **No active edge crosses the poly.** Control: where the upright gate of `larr_n4` leaves its land (x 3024, y
  11650-11654), chip 2's red falls to 44-48 and chip 1's to 36-42, in every row (`tools/larr_rows.py col 3024
  11634 11674 2 --rgb --layer metal`, `--layer metal1`: the highest row 111 and 114). Along the bar's centre
  line (`row 11594 3046 3098 2 --rgb --layer metal`) chip 2's red is 167-176 from x 3046 to x 3090, the lowest
  single row 146; chip 1's 146-166, lowest 124. Down the columns x 3080 and x 3086 from the bar into the band
  (`col 3080 11572 11644 3 --rgb --layer metal`) 166-177 from y 11590 to y 11626, lowest row 146-164: no line
  at y 11605 where bar and band meet. Along the band (`row 11618 3066 3112 2 --rgb --layer metal`) 169-174
  from x 3076 to x 3106, lowest row 146; the dark line that begins at x 3108 is the land's east edge (last
  point below). So the land under the bar
  (certain at x 3003-3063, where the open drain lies against the bar's south edge) does not end at x 3068 and
  does not end where the band begins.
- **Diffusion lies against the poly on both sides.** North: the VSS top strip along the bar, and east of the
  bar's end it comes down to the band's north edge (x 3100-3110: `col 3104 11572 11644 3 --rgb --layer metal`
  is plain, 168-173/127-132/81-85, from y 11572 to y 11596 with no line at the strip's drawn edge y 11583;
  bright green in the clean shot, view `r10_anor_a.png`). South: the drain land under the carry-out metal's
  foot, tan from y 11632 directly after the band's one edge line (y 11629-11632; `col 3080`, `col 3086`, clean
  shot 198-203/155-181/136-138).
- Views `r10_anor.png` (4.2x; clean, chip 2 stripped, chip 2 metal, the trace as it was), `r10_anor_m.png`,
  `r10_anor_a.png` (7x, the four shots, no trace), `r10_anor_ov.png` (the redraw).
- **The land ends at the active edge x 3111-3117** (review round 14; this entry called that line rail B's edge
  line and left the land's east end open, drawn to x 3108). `tools/t.sh larr px.py row 11618 3100 3140 2
  metal,metal1,acid`: chip 2 51/47/9 at x 3114, chip 1 35/29/9, chip 2 stripped 78/65/15, with orange poly on
  both sides (155/95/51 at x 3120-3122) and a second dark line at x 3126-3130, which is rail B's own edge
  (metal from x 3132). The line is there in all fourteen rows (`tools/larr_rows.py row 11618 3100 3136 2 --rgb
  --layer metal`: median red 50-59 at x 3112-3114) and it is the top strip's east edge running on south across
  the band (`col 3114 11560 11640 4`: red 48-57 from y 11560 to y 11624; `col 3121`: plain ground north of the
  band, poly 152-159/97-98/52-61 on its rows). So this is the direct evidence of a channel under the band: an
  active edge crossing the open poly, of the kind the control shows. East of it the band lies on field
  (223/165/115 under rail B at x 3128-3134 against 236-245 over a channel). Drawn to x 3112, the top strip's
  drawn east edge. Chip 1's clean shot has a yellow-orange patch inside the poly at x 3075-3092, y
  11590-11612 in the master: not used.

**Piece 5, `efoot`: rail E's two edge lines run unbroken to its foot** (the ninth run's review round 13 could
not check whether a break hides in the bars y 18054-18060 and y 18122-18130). `tools/eof_edgepair.py 3303 3354
18040 18140 --win 4`: both edge lines (x 3302 and x 3356, read on the plain stretch y 18140-18185: 46 of 46
rows in each chip) are found on 98 of 101 rows in chip 2 (the other three, y 18057-18059, have the east one)
and on 100 of 101 in chip 1; pairs moved by 6-14 px are found on 0-18 rows. `tools/t.sh larr tl5_tracks.py v
3344 18030 18250`: on the east flank the stretches without metal are 8, 8, 14 and 14 px (y 18055-18062,
18067-18074, 18099-18112, 18122-18135), the last two the outlines of line H's box under the rail; on the
centre line the metal is dark for 68 px over the strip, the stem and the box, as in the two gaps. A break
narrower than a bar is not excluded by this; the same bars lie under the rail in both gaps, where the rail
plainly runs on.

### R11: the contacts two metal items touch (eleventh run, 2026-12-24 14:09 -0600)

Re-read item R11 for `trace/larr.txt`. `tools/padjoin.py --file larr` lists 101 contacts that one metal item
covers and another only grazes; they are twelve distinct contacts: seven in the cells (read in the master row
s1; five of `larr_bit`, one of `larr_top_n`, one of `larr_rl`, fourteen copies each but `larr_top_n`'s twelve)
and five drawn in place. Each was read in both metal shots along the line by which its metal arrives
(`tools/larr_r11.py`, new: the classes of `tools/rdp3_r11.py` along a line you choose, 1 px steps), on a text
map (`tools/textmap.py`, step 2) and on a 4x view of both metal shots and the clean shot
(`cache/scratch/larr/r11_*.png`). **All twelve are as drawn; no connection and no geometry changed**
(`trace/larr.txt` is untouched).

What the measure is: from the bright body of the arriving metal to the pad's bright centre, the samples that
are not metal. A pad's own line shows one dark run (the ring, with the edge of whatever lies under the pad)
and no run of ground or open poly inside it; the control is the same pad on a side where no line arrives.

1. **`larr_bit`'s two signal pads.**
   - A, (3252,11885), the pad of poly P4 with the strap of N4 (`M 3168,11848:3272,11880` on `M 3232,11860:
     3275,11908`). The strap's bright body ends at x 3232 and the pad's centre is 30 px south-east of it.
     `larr_r11.py 3222,11866 3254,11886`: chip 2 `M6 g2 d17 g2 M6`, chip 1 `M5 g1 o2 d18 g2 M5`: one dark run,
     nothing of ground's level in it. Controls from the centre to the north-east, east, south and south-west,
     where no line arrives: d15 to d28, then ground or open poly and no metal. So the strap's body stands
     directly on the outside of the pad's ring. In chip 1 along y 11870 the run is in three parts: 8 px dark
     (x 3230-3238: the west edge of the pad's poly, which the clean shot has at x 3232-3236), a half-bright
     shoulder of the pad's metal (x 3240-3250, 127-154 / 108-138 / 46-60, yellow), the ring; in chip 2 along
     y 11858 dim yellow metal (121-148 / 93-135 / 30-40) runs on east from the body to x 3246 over the pad's
     north rim. The other rows read the same (`larr_r11.py` at dy -478, 477, 954, 1431, 1909: d16 to d21 with
     metal at both ends; mosaic `r11_Amos.png`, chip 1, five rows). `tools/follow.py 3200 11866 E` ends at
     (3230,11859), at the ring, as it does at any pad.
   - B, (3333,11660), the pad of poly Pv1 with the metal of the node between the two pass gates (`M 3218,
     11668:3345,11698` on `M 3313,11642:3350,11692`). The line runs under the pad's south side: along y 11685
     it is metal from x 3300 to x 3340 but for one bar of 5 px at x 3309-3313 in both chips (an edge
     underneath; chip 2 is also dim, not dark, for 9 px under the pad, where chip 1 is bright), and from it north into the centre there is the ring only (`larr_r11.py 3333,11688
     3333,11658`: d14 and o3 in chip 2, d11 in chip 1).
2. **`larr_bit`'s three rail contacts.** C, (3152,11573) and (3148,11793), VCC to the loads: the second metal
   item is the strip `M 3134,10984:3148,18525`, rail B drawn once at the width it has at every y, and it lies
   inside the cell's own pieces of the rail (x 3130-3178, x 3105-3178). One metal: along y 11573 the rail is
   the ring's west side (x 3125-3143, dark), the centre, the ring's east side and bright metal to x 3177, with
   its edge line at x 3179-3185 in both chips. D, (3330,11890), VSS to the tab of the hold device's plate: the
   two items are consecutive pieces of rail E (`M 3310,11868:3350,11915`, `M 3292,11900:3360,11955`). Down x
   3330 the rail is bright into the ring from the north (M20 and M17, then the ring) and south of the contact
   it is metal with bars of 5-8 px (the poly rows underneath). The hole lies about 5 px south-west of the
   drawn centre ((3325,11894) in chip 1's metal shot and the clean shot), inside the drawn contact.
3. **The carry foot** (`larr_top_n`: `M 3063,11462:3085,11545` on `M 3063,11513:3110,11545`, contact
   (3095,11528); and the three drawn in place where a group's carry out ends on its band: (3094,14390),
   (3095,16040), (3096,18122)). The carry metal x 3063-3085 comes down beside the pad and one outline runs
   round both (mosaic `r11_Emos.png`, the four places in chip 2). From the column's body east into the centre
   along the pad's row: s1 d7 / d10 (chip 2 / chip 1), 14390 d10 / d12, 16040 d8 / d13, 18122 d11 / d12; the
   control, the pad's north side, where no line arrives: d21 / d25 and no metal beyond (`larr_r11.py 3096,
   11490 3096,11528`). Test (b)'s own numbers (10 against 24). The column north of the foot is metal down x
   3072 from y 11470 with two bars of 5-7 px (the edges of the poly row y 11487-11500 under it).
4. **The L0 metal of the second group** (`M 2881,14520:2903,16190`). F1, (2892,14523), its head pad (`M 2868,
   14498:2918,14546`): the line leaves the pad's south side under its centre; south of the pad's frame it
   crosses a poly band (y 14552-14576, salmon under the metal in the clean shot, dark red in the open east of
   x 2910), whose two edges with the pad box's own are the bars (chip 2 down x 2892: 12, 7 and 6 px, the
   samples 50-95 in red, where ground beside the line reads 150-165); the clean shot's protected strip runs
   through. Chip 1 is dim and orange for 20 px over the band and reads the same bars. F2, (2903,15187), the
   pad of group 1's all-ones load on the same metal (`M 2879,15163:2928,15211`): the pad lies east of the
   line's centre, with its frame round the line. The line is metal from the north to y 15158, dark for 16 px
   over the tie box's edge and the output box's (y 15160-15176), and beside the centre on its own x; south of
   the centre the pad's shoulder is one bright band with the line (y 15200-15204, x 2886-2920, red 160-220 in
   chip 2 and 115-230 in chip 1 without a break), and from the south the line reaches that band across one bar
   of 4 px (chip 2) or 10 px (chip 1).
5. **`larr_rl`'s pad metal** (`M 4379,11566:4408,11690` on `M 4387,11652:4425,11687`, contact (4407,11668)):
   from box A's contact (4389,11580) the metal runs south at x 4378-4406 across the rlq band (bars of 4, 11,
   9 and 4 px in chip 2, 5, 10, 7 and 6 px in chip 1, each on an edge the clean shot shows; no ring on the
   band) to a last bright patch at (4390,11658), and from there south-east into the contact's centre
   (4405,11669) there is the ring only: d5 in chip 2, d7 in chip 1. The VCC metal east of it (x 4430-4480) is
   apart (`tools/rdp3_r11.py`: `sep`).

`tools/rdp3_r11.py --file larr --on --box 2850,11460,4450,11960` prints `LOOK` at fourteen of 39 pairs in the
master row. Those among the twelve are read above (its line from the pad's centre to an arm's centroid crosses
a ring cornerwise, or runs down a rail). The others are in Not done as leads.

### R16: the channels `trace/eof.txt` draws in the east column (twelfth run, 2026-12-26 07:35 +0000)

Re-read item R16 for `eof`, a closed prefix, in this region, under `larr`'s claim (as `bc2` runs 14-16 did in
theirs). `tools/bc2_r16eof.py` counts 140 channels of `trace/eof.txt` here (x 3882-4656, y 11143-18040): ten in
each of the fourteen rows, in six cells whose master row is s1 (y 11470-11947). None of the six pieces' notes
cites `tools/classmap.py` or `tools/railprof.py` (they were read with `tools/px.py`), so this is the re-read of
every channel in the chip-2 shots, not of a doubtful method.

| # | Cell | Channel (master row) | What it is |
|---|---|---|---|
| 1 | `eof_yi` | x 3882-3920, y 11621-11657 | load of `eof_pdg_s#` (plate over the strip from the VCC box) |
| 2 | `eof_yi` | x 3950-4023, y 11641-11700 | pull-down of `eof_pdg_s#`, gate `larr_y_s#` (the L round N) |
| 3 | `eof_yg` | x 3957-3981, y 11772-11822 | line Y to `vss`, gate `mac_clr_y`'s column |
| 4 | `eof_pd` | x 4050-4124, y 11643-11700 | upper node's pull-down (stem, bar, PA), gate `eof_pdg_s#` |
| 5 | `eof_pd` | x 4050-4124, y 11733-11850 | lower node's pull-down (PA, the C, the stub), gate `eof_pdg_s#` |
| 6 | `eof_ol` | x 4151-4190, y 11620-11656 | upper load, half under rail G |
| 7 | `eof_ol` | x 4151-4190, y 11737-11803 | lower load, half under rail G |
| 8 | `eof_mx` | x 4462-4655, y 11830-11877 | upper gate `eof_ga` (the Z) |
| 9 | `eof_mx` | x 4462-4655, y 11902-11924 | lower gate `eof_gb` |
| 10 | `eof_ld` | x 4566-4632, y 11711-11734 | the transistor gated by `eof_w15998`'s row band |

**Result: all 140 are channels as drawn (traced), in every row; no connection changed; one diffusion outline
corrected in `trace/eof.txt` before the review and one from it** (commits 26e565b6 and 95bb6bf4, below).

How it was read.

1. `tools/tla_r16.py 3870 Y0 4672 Y1 --file eof --all --layers metal,metal1,acid,acid1b` on each row
   (Y0 = 11560 + dy, Y1 = 11960 + dy; dy = -477, 0, 477, 954, 1431, 1909, 2386, 3079, 3557, 4034, 4684, 5162,
   5639, 6116): each channel cut once along and once across its gate, 602 boundaries in all. A boundary whose
   line is 6 px or more from the drawn place, or missing, in two of the four shots: channel 1's west edge in
   eight rows (both metal shots; item a below), and four more, each in one to four rows and never in both
   chip-2 shots: channel 4's south boundary under PA (rows s2, s8: no line found; a shallow line under a
   poly), the cut along channel 8 on the row y 11853, which runs on the join of the Z's two bands (chip 1's
   shots, rows s4, s10, s11, s13), and channels 8 and 9 across in one row each (chip 1's shots). Each of the
   four is crossed by a cut of step 2 on which all fourteen rows read as drawn (`pd_pa`, `mx_row_ug`,
   `mx_col_w`, `mx_col_neck`). The open part of every gate classes as poly in the chip-2 shots (blue 49-66
   in the metal shot) and the open flanks as diffusion where they are wide enough to class. The fourteen rows
   agree with one another within 2 px at nearly every boundary: the `@inst` offsets are right.
2. `tools/larr_r16.py` (new): 51 further cuts of the master row, each carried to the fourteen rows and read in
   four shots, for what one cut per channel misses: every plate's and bar's ends, each poly cap past its
   diffusion, each strip beside a rail along its length, the boxes' sides. `--list` prints the cuts with the
   drawn edges on them; the default output is the median offset of each edge over the rows, per shot.
3. Views of the six units in the master row, chip 2's two shots and the clean shot with every trace outlined
   (`cache/scratch/larr/r12_qA.png`, `r12_qB.png`, `r12_qC1.png`, `r12_qC2.png`), and the profiles named below.

What the tools flagged, each looked at:

a. **Channel 1's west edge** (the load plate beside the VCC rail x 3823-3873): both metal shots have their line
   at x 3876, 6 px west of the drawn 3882, in every row. It is the rail's own edge line, merged with the
   plate's: on the plate's rows the dark runs x 3873-3883 and poly's colour begins at x 3886, on the control
   row y 11675 south of the plate it is x 3873-3877 only; chip 2's stripped shot has the two lines apart, at
   x 3875 and x 3882 (`tools/px.py row 11639 3866 3890 1 metal,metal1,acid,acid1b`; `row 11675 3866 3890 2`).
   As drawn.
b. **The neck of `eof_mx`** (`D 4548,11816:4655,11853` at x 4548-4564; `tla_r16.py` classes y 11820-11848 on
   the column x 4558 as field in eleven rows): strips under 20 px do not class (the tool's limit), and the
   colour does not separate field from a narrow diffusion here. What decides is the outline: down the neck's
   centre line x 4556 chip 2's two shots and chip 1's metal shot have a line at y 11812-11814 (the top of N's
   line) and the next at y 11850-11853 (the upper gate's edge) and none between, in all fourteen rows (the
   darkest sample between y 11820 and 11846 is within 10 of the plateau in chip 2's shots); across the neck,
   row y 11832, the two flank lines are at x 4544 and x 4562 (`tools/px.py col 4556 11804 11860 2`; `row 11832
   4536 4580 2`). N's line, the neck and the strip y 11838-11852 are inside one outline. As drawn. (The clean
   shot, in the open here, is dark from y 11834 and has a line at y 11835-11840 in ten rows: its rendering of
   the open strip, not in the other three shots.)
c. **The east band of the Z** (`P 4564,11830:4664,11851`): the line under its south edge is centred at
   y 11857 (metal +6, stripped +5), but the poly's colour ends at y 11852 (`tools/px.py col 4630 11842 11864
   1`): the line is the band's edge and the M box's north edge together, 8 px. As drawn.
d. **The west end of `eof_ld`'s band** (x 4537): no line of its own; the poly column's west edge and the east
   edge line of the thin metal x 4510-4527 are one dark band x 4527-4536, poly from x 4539 (`tools/px.py row
   11722 4500 4570 3`). As drawn.
e. Row s2, channel 7: the open part classes "field" for want of red over green in the stripped shot
   (148/141/61); the metal shot's blue is 56, poly, as in the other rows.
f. Row s13, the lower gate's east end: chip 2's metal shot has a dark red blot at (4655-4672, 18015-18035) on
   the VSS metal's west edge; chip 1's metal shot and chip 2's stripped shot show the band's end as in the
   other rows (`cache/scratch/larr/r12_s13_e.png`).
g. x 4672-4679 "diffusion, drawn nothing" is the edge of the rectangle given to the tool, on the VSS metal.

**Corrected (geometry only)**: the lower west diffusion of `eof_ol` (`D 4100,11783:4146,11843`, the lower
node's body under the west strap) runs 6 px further south west of x 4122. Under the strap all four shots have
its south edge line at y 11852-11853 on the columns x 4108 and x 4115 (the clean shot tan to y 11848), in the
fourteen rows (`tools/larr_r16.py --cut ol_body_l`: metal +8, chip 1's metal +9, stripped +9); the edge slants
up to y 11845-11851 at x 4124 and y 11843-11846 at x 4132, where the drawn edge is right (`tools/wl_edges.py
col 4108 / 4115 / 4124 / 4132 11800 11880`; `cache/scratch/larr/r12_body_l.png`, 5x). Added `D
4102,11838:4122,11849` to the cell (commit 26e565b6). No channel's size changes: the stub's channel ends at
x 4101 on the active that was already drawn to y 11850. `tools/sameconn.py a194a18e` with every file, with
`TRACE=eof` and with `TRACE=larr`: `connections identical`.

**Corrected from the review (round 16, geometry only)**: the two tab columns of `eof_ol` between the west strap
and the plates (`D 4127,11620:4146,11700`, `D 4127,11737:4146,11843`, and the lower body `D 4100,11783:4146,11843`
on the same rows) were drawn 3 px past the centre of their east edge line. The line is at x 4142-4144 in both
metal shots and chip 2's stripped shot in all fourteen rows (the rows y 11672 and y 11815 of the master, with
`tools/wl_edges.py`'s finder; the stripped shot has the stem's or plate's own line at x 4148 beside it in six
rows), and the clean shot's tan ends at x 4139-4140 (`tools/px.py row 11674 4120 4156 2`). Drawn to x 4141
(commit 95bb6bf4). The tabs still reach their tie boxes through `D 4127,11682:4167,11700` and `D
4127,11824:4167,11843`. `tools/sameconn.py dc61d439` with every file, with `TRACE=eof` and with `TRACE=larr`:
`connections identical`. Not re-measured: the upper body's east edge above the band (`D 4100,11615:4148,11656`,
y 11615-11620).

**Three gate rows of `eof_pd` are drawn to the centres of their edge lines, not to the inside** (review round
16; tracing guide, section 3: said here, not redrawn): PA (`P 4094,11654:4124,11779`, 30 wide; lines at x 4095
and x 4124 in chip 2's shots, x 4097 and x 4122 in chip 1's metal shot; the clean shot's poly x 4101-4121), the
bar (y 11654-11683; lines y 11656 and y 11683-11684) and the C's top bar (y 11755-11782; lines y 11755 and
y 11782). The cell's other rows are drawn inside their lines (stem and west strip 22, arm 25). So the extracted
lengths of channels 4 and 5 are about 5 px long on those three parts against the rest of the trace.

Blemishes in the rows, each read in the other shots (review round 16): chip 2's metal shot, row s12, a dark
blot over x 4478-4535, y 11780-11850 (master coordinates; the pad of `eof_ga`'s contact and the strip's west
part); chip 2's stripped shot, residue over the east end of the Z's east band in rows s10, s11 and s13; chip
1, row s11, a blemish on the strap at x 4590-4615, y 11825-11870; and item f above.

Sizes left as they are, within the drawing rule (to the inside of the edge lines). Of the tool's 165 edges,
those whose median line over the rows is 6 px or more from the drawn place, or missing, in two shots are items
a and d above, the corrected edge, and three that are another feature's line: the gate row's west end at
x 3884 (the rail's edge line again, x 3876 in both metal shots; the stripped shot -3), the bottom of `eof_yg`'s
pad at y 11866 (both metal shots have the ring of its contact at y 11858; the clean shot -1 in every row), and
the load plate's bottom at y 11668 on the column x 3896 (the clean shot takes the strip's line at y 11660;
chip 2's shots +2). The largest of the rest: the bottom of rail F's wide diffusion (line at y 11854-11855,
drawn 11850), the south band of `eof_mx` at S's tie (lines y 11952 and 11976, drawn 11955-11972), the west
strap's south box (bottom line y 11962, drawn 11957) and the upper west diffusion's top (line y 11610, drawn
11615).

Not checked: the contacts, ties and metals of the six cells (not R16's question; R11, R12 and R41 name
them); the diffusions and polys of the cells that make no channel (`eof_hj`, Y's diffusion and its U box, the
pads) beyond what the cuts above cross.

### R23: the rail pull-downs of the left column (thirteenth run, 2026-12-30 21:33 +0000)

Claim `larr`, region x 2540-2860, y 6700-18830; Matt Godbolt's session, on Claude Fable 5.2. Re-read item R23 asks,
for every pull-down drawn only under its rail, whether the same gate has a second closed patch of diffusion on the
rail's other side. The rail is the left column's VSS rail (x 2606-2659, `mal`'s metal). Every transistor whose
channel box lies in x 2540-2700, y 6700-18830 was listed from the full extraction (`tools/tc1_r23.py`, no `TRACE`)
and each gate that crosses the rail was read beyond both ends of its drawn channel with `tools/larr_r23.py` (new:
`tools/wl_edges.py`'s cuts along the gate and along both its flanks, copy by copy). **No device has a second
patch, at any copy; nothing is redrawn**, in this file or in another. `clk_tl`'s driver (2615,7908) was read by
`tla` run 4 and is not read again. Views: `cache/scratch/larr/r13_v1.png` (2x, row m0 with every trace),
`r13_mainv_m5.png` and `r13_t162.png` (3.4-3.6x, three shots).

What a second patch would need: the gate's poly beyond the rail, diffusion on **both** flanks of it there, and edge
lines closing the patch. So one flank that is plain ground with no line across it, or no poly, excludes it.

**Piece A: `larr_mainv`'s pull-down (gate `mac0`-`mac13`, channel x 2604-2651 in m0-m10 and x 2606-2653 in
m11-m13, W 47), all fourteen copies.** `.venv/bin/python tools/larr_r23.py 'mac\d+' --ybox 8000 18830 --xbox 2540
2700 --off 14 --pad 50 --layers metal,acid`. The VSS box lies south of the gate row in m0-m10 and north of it in
m11-m13 (the copies turned by 180 degrees); the other flank is `mdat`'s band, which crosses the rail.
- On the gate row both chip-2 shots have the box's lines at x 2602-2607 and x 2648-2651 in every copy, and the
  row's east end at x 2671-2674 (17-20 px of poly beyond the box, and 10 px short of thin metal W's west edge, x
  2686).
- **West of the rail, on the box's flank**: plain ground from x 2554 to the line at x 2603-2605, in the chip-2 metal
  shot 155-163/136-145/82-85 in m0-m10 (140-156/129-131/74-77 in m11-m13) and in the chip-2 stripped shot red minus
  green -9 to +3 in thirteen copies (m5: +11, where the same value runs on west and south over certain field:
  `tools/t.sh larr px.py row 11640 2560 2616 4 metal,acid,acid1b`). The line at the rail's west edge is an outline,
  10 px under red 96 in chip 2's metal shot (`px.py row 11619 2576 2616 2`: x 2600-2610; trap 2's test: a crossing
  has 1-3 px), with field beyond.
- **East of the rail, on the box's flank**: plain ground between the rail's own edge line (x 2659-2662) and W's
  (x 2686-2689): chip-2 metal shot 146-161/122-138/77-86 in every copy. The chip-2 stripped shot's red minus green
  there is -3 to +9 in twelve copies and +13, +14 in m12 and m9; `mdat`'s band, a certain diffusion in the same
  gap, has 18-42 in m0-m9 but only 1-15 in m10-m13, so that shot does not decide in the last four rows (trap 21,
  the bottom of the die). What decides in all fourteen is the column down each gap (`tools/wl_edges.py col 2590`
  and `col 2679`, from 40 px beyond the gate on the band's side to 110 px beyond it on the box's side, `--layers
  metal`): in the chip-2 metal shot the only lines are the band's two, the gate's (west of the rail; x 2679 lies
  beyond the row's end and has none, but for a shallow one over the end cap's tip in m11) and those of the next
  row; between them one plain stretch of 54-77 px or more west (152-161/135-144/77-82) and 70-134 px east
  (143-155/130-144/76-86), past the box's far end, with no line across it. A patch would be closed by one.
- So the pull-down is one patch under the rail, 47 wide as drawn, in every copy. The tenth run had read the east
  side at m5 and m6 (piece `r22`); this adds the west side and the other twelve copies.

**Piece B: `ral_cell`'s two pull-downs at the rail in the fourteen MA copies (`trace/ral.txt`'s cell, placed by
`trace/mal.txt`).** Both begin at the rail's west edge and run on east of it as drawn, so the question is the west.
- NOR pull-down gated by `rst_ma` (channel x 2608-2702 in m0, y 8220-8240; W 94): `larr_r23.py 'rst_ma' --ybox
  8000 18830 --xbox 2540 2700 --off 12 --pad 50`. The row's poly ends at x 2581-2584 (line x 2580-2583 in both
  shots, 20 px of end cap beyond the box's line at x 2601-2606). On the flank away from the pass transistor
  (south in m0-m10, north in m11-m13) the 12-16 px between that line and the box's are plain ground: chip-2 metal
  shot 116-146/107-134/61-79, chip-2 stripped shot red minus green -9 to +5 in thirteen copies (m9: +16). Field on
  one flank: no patch.
- Inverter 2's pull-down (gate `ral_n1_m#`, the U round the VSS contact, channel x 2607-2732, W 199): the U's bar
  (y 8046-8068 in m0; the far row in m11-m13) has its poly end at x 2596 (lines x 2595-2597 and x 2604-2609, the
  3-5 px between them orange, 104-131/81-100/44-62 in the chip-2 metal shot), and west of it plain ground to the
  line of the hold strip's tie box at x 2579-2582: chip-2 stripped shot 110-126/97-128/50-82, red minus green -6
  to +13 (`tools/wl_edges.py row Y 2567 2623 --layers metal,acid` at 11 px inside each end of the channel box).
  No poly west of x 2596, so no gate there. (The orange stretch x 2583-2600 on the box's other rows is the hold
  device's plate, gate on `vss`.)

**Piece C: `bl0`'s four gates in the gap between the carry groups** (`larr_r23.py
'larr_l0_g0|lpstb_nres|bl0_w14308' --ybox 14100 14800 --xbox 2540 2700 --off 13 --pad 60 --layers
metal,acid,acid1b`; view `r13_t262.png`, 3.6x, three shots). The three rail gates `t261`, `t259`, `t262` (x
2580/2582-2651, y 14253, 14339, 14687; W 69-71) are already drawn out to 26 px west of the rail: the box's west line
is at x 2578-2580 in all three shots on the row and on its flanks, with the box between it and the rail (chip-2
metal shot 159-164/117-129/78-84, plain). West of that line the south flank is open field: chip-2 metal shot
160-165/141-143/80-86, clean shot khaki-brown (99-148/90-130/60-92, against the green of open diffusion 150 px
east, at `t258`: 115-116/145-150/75-84); the chip-2 stripped shot's red minus green there is 3-7 at `t261` and
`t259` and 20 at `t262` (145/125/67), where the clean shot is khaki-brown all the same (144/122/87) and the view
shows one plain area with no outline but the row's. East, the box's line is at x 2649-2655, and beyond it the clean
shot has the row's end cap (214-219/164-169/100-111, to the line at x 2664-2673) and no diffusion on the south
flank (82/80/68, 125/136/92, 172/125/105); north of `t259` and `t262` the node above the gate is wider than the
channel (tan to x 2665, line x 2670), which does not make a channel. `t258` (x 2689-2760, y 14467-14494, in the
open between the rails): lines at x 2684-2687 and x 2760-2765 in all three shots, open diffusion on both flanks
between them (clean shot 115-116/145-150/75-84), field outside (chip-2 stripped shot 117-140/115-143/61-75 west,
116-130/118-133/72-74 east). All four as drawn.

**Piece D: the copy of `wl_ckgen` beside rows u0-u2 (`trace/ur.txt`'s `@inst` of `trace/wl.txt`'s cell)**: the
five gates under the rail and the four wide ones that end at it (`larr_r23.py
'lc_ck_s_n|lc_ck_s|lc_step|lc_ck_m|lc_ck_m_n' --ybox 6700 7700 --xbox 2540 2700 --off 13 --pad 60 --layers
metal,acid,acid1b`; `tools/wl_edges.py row Y 2596 2720 --layers metal,acid1b` for Y = 7030 ... 7432).
- `t134`, `t148` (x 2586-2664): west of the box's line (x 2584-2585) the outer flank is field (chip-2 stripped shot
  142-144/147-155/85-89); east, the row runs on over the gap and under the slave clock's thin metal (x 2686-2706),
  and the clean shot under that metal is pink on the row and on the flank next to the box (184/120/112; 164-176/119-126/91-103; khaki on `t134`'s outer
  flank, 152/151/100): field,
  no strip hidden under the metal (trap 47's test).
- `t137`, `t145` (x 2604/2602-2664): the row's west end is a 15-20 px end cap (orange x 2581-2596, line x 2577-2583)
  with field on its outer flank (stripped shot 124-128/125-130/79-84); east, the outer flank in the gap is khaki-green
  in the clean shot (114/137/80; 124/134/87).
- `t140` (x 2564-2634): its east end is the line at x 2633-2635 under the rail in the clean shot on the row and on
  both flanks (tan west of it, pink or grey east: 189/140/106, 125/111/98); west, the box's line is at x 2560-2562
  and the row goes on under the thin metal x 2545-2557 over field (pink on both flanks: 179/131/119, 182/122/117).
- The wide gates `t138`, `t144` (the two U gates; rows y 7036-7060 and y 7377-7397): **each runs about 20 px
  further east than drawn, as one patch** (corrected 2026-12-30 after review round 17; this bullet said the
  channel ended at "the line at x 2669-2670" of the clean shot, which is the bar at the edge of the rail's
  protected margin, trap 2). In the gap between the rail and the slave clock's metal the `vss` row on the U's
  outer side runs on as a closed box, x about 2665-2684, y 7014-7036 at `t138` and y 7402-7437 at `t144`, which
  no file draws; node D's and node E's strips on the other side of each row are drawn there. `tools/wl_edges.py
  col 2675 6990 7110` and `col 2675 7340 7460`: plain between closing lines at y 7014 and y 7037 (chip-2 metal
  shot 140/131/81) and between y 7400 and y 7439 (139/122/74). At the rail's east edge chip 2's metal shot has 4
  px under red 96 on those rows (`px.py row 7024`, `7030`, `7420 2652 2672 2 metal`), as on the drawn crossing at y
  7084, and 8 px or more over field (y 7004). The same at the cell's master (`wl_edges.py col 11503 8161 8281`:
  plain y 8188-8203 between lines at y 8184 and y 8208; `col 11503 8511 8631`: y 8575-8604). So the channels end
  at x about 2683, not 2664 and 2669 (W about 20 and 14 more); the nets are the same, and it is no second patch.
  Beyond, under the slave clock's metal, the poly runs over field (clean shot pink beside it: 185/124/113;
  171/108/100). `trace/wl.txt`'s, proposed to `wl` in the handoff, not redrawn here. `t139` ends at the line x 2633.
- **Seen, not this file's and not redrawn**: `t143` (the copy's band Gq, gate `lc_step_n`) is listed as x 2312-2665,
  W 340, but its channel ends at the line x 2634 as `t139`'s does (clean shot row 7318: 226/164/114 to x 2629,
  168/142/94 beyond). At the master the same: `wl_edges.py row 8489 11424 11548`: channel-bright to x 11457, line x
  11462. The extra is a sliver: `trace/wl.txt`'s `D 11140,8496:11497,8605` overlaps Gq's south 3 px (y 8496-8499)
  east of x 11462, where `D 11140,8428:11462,8502` ends. The nets are the same (both sides of the sliver are the
  band's own two nodes); W 340 should be about 322. Proposed to `wl` in the handoff.

### Bit numbering (two driver inputs followed to the left column; order still open)

Carry direction makes s0 the least significant bit of group 0 and puts group 2 above
group 1. The first run concluded s0 = bit 0 ... s13 = bit 13. Not confirmed yet. What
following the driver inputs gave:

- **MA8.** `ma8_drv_in` (poly y 11852) ends on a contact at 2238,11880; from it a metal
  line x 2231-2251 runs DOWN to y 13279, steps right to a contact at 2283,13268, and a
  poly leaves it to the right along y 13257-13273 and ends at the left side
  (x 2570-2600) of the left-column cell 2545-2860 x 13247-13420, which sits on the
  s4|s5 boundary (view `lc6.png`: nothing crosses the cell at that height). (The first
  run's "short metal to 2197,11923" does not exist: that contact is on a different
  vertical line, x 2192-2206, which comes from above.)
- **MA9.** `ma9_drv_in` arrives as metal along y 14345-14362, turns down at x 2232-2252,
  runs to y 14843, steps right to x 2317-2339, runs on to y 15404 and right to a
  contact at 2458,15388; a poly leaves it to the right along y 15385-15398 into the
  left-column cell on the s8|s9 boundary (seen to x 2544; the cell not looked at).
- **MA6 (not verified).** The line x 2192-2206 runs y 8552-11931 (its top end is level
  with `ma6_drv_in`, y 8555; not checked by a view) and ends at 2197,11923 on a poly
  y 11905-11928 that goes into the left-column cell 2550-2720 x 11880-12010 on the
  s1|s2 boundary. `ma7_drv_in`'s metal (y 10110-10125) turns down at x 2149-2164 (not
  followed).
- **Line H** (the line along each of the 11 row boundaries, net `larr_h_sN`): on s2 its
  left end H1 turns up at x 2847-2860 to y 11824-11843, runs left ABOVE the cell of
  that boundary and ends on a contact at 2283,11833; the metal goes up (x 2283 to
  y 10809, step to x 2326, to y 10207, step to x 2371, on up past y 9640). At s5 a
  poly stands at x 2848-2862 beside the row over the whole height looked at
  (y 13240-13415), so the left ends are not the same on every row.

So the stages of MA6 (unverified), MA8 and MA9 are the left-column cells on the
boundaries s1|s2, s4|s5 and s8|s9: three, three and four rows apart, so a stage is
not simply level with its bit's row, and the bit order cannot be read off the stage
positions. To finish: trace one left-column cell (inputs from the right: line H of
that boundary at x 2860, the poly at x 2848-2862, the second poly about 30 px above
the row top), and follow line H to its source at x > 4277.
`tools/sel_tracks.py v X --a Y0 --b Y1` lists the runs of each bundle line; the lines
step from track to track, so check every end with a view.

### What the counter is (open)

7 + 3 + 4 rows read naturally as one 14-bit counter with its ripple carry broken
twice (group 1's all-ones line is the carry into group 2; the carry into group 1
comes from the left column), and every row can also take a value from the right
(`larr_ld`, through Vm3), which fits a counter reloaded from a latch. The MA drivers
are fed from left-column cells that sit on the row boundaries (above), which ties
this array to the MA outputs. Which row holds which MA bit is not established.

## Ports

Lower section, x 2860-3900. Coordinates are where the wire crosses out of what is
traced.

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `vss` rail A | metal x 2955-3003 | top 2979,10900 (goes on up); ends 18135 | in | ground of the carry gates |
| `vcc` rail B | metal x 3105-3178 | top 3130,10900 (goes on up); bottom into band y 18520 | in | |
| `vcc` rail C | metal x 3478-3528 | top 3503,10900; bottom into band y 18520 | in | |
| `vss` rail E | metal x 3302-3356 | top: it is the lower end of the trunk x 3259-3310 that comes down through the upper section (step at y 10986-11000); bottom ends at contact 3330,18212 | in | ground of four gates per row, gate of the hold devices |
| `vss` rail D | metal x 3648-3697 | top joins a wide band y 10935-10985; ends y 18130 | in | ground of the latch part |
| `vcc` rail x 3823-3873 | metal | top end y 11041; bottom into the band y 18520 | in | loads of X2 |
| `mac_clr` | metal x 3428-3448 | bottom contact 3438,18342, line to the right | in | clear of the stored bit |
| `mac_cnt` | metal x 3552-3575 | turns right at y 18430 | in | X1 <- incremented value |
| `mac_ld` | metal x 3599-3621 | turns right at y 18405 | in | X1 <- NOT ld |
| `mac_ck_lo` | metal x 3771-3795 | bottom contact 3783,18166 | in | Y <- N5 |
| `mac_ck_hi` | metal x 3903-3922 | bottom contact 3913,18207 | in | g6 <- Z |
| `larr_ld_sN` | poly y 11553-11568 | 3965,11561 (master), goes on right | in | value to load. 2026-12-17: no longer a port, it is the output of the reload latch (cell `larr_rl`) |
| `larr_y_sN` | diffusion y 11805-11824 | 3895,11815 (master), goes on right | out | new value, after Vm5 |
| `eof_wstrap_sN` (line Z) | diffusion y 11913-11933 | 3940,11923 (master), goes on right and turns down at x 3950-3972 | in | value written to the bit |
| `larr_cin_s0` | poly | 2897,10945 going up | in | carry into bit 0 |
| `larr_cin_s7` | poly y 14566 | 2850,14566 | in, from the left column | carry into group 1 |
| `larr_l0_g1` = `larr_cin_s10` | diffusion | 2850,14524 going left | pulled low in the rows; pull-up elsewhere | all-ones of group 1 and carry into group 2 |
| `larr_l0_g0` | metal x 2880-2900 | no exit found between y 11318 and 14130 | pulled low in the rows | all-ones of group 0 |
| `larr_cout_g0` (= `larr_cout_s6`) | poly y 14377-14395 | - | - | 2026-12-19 (sixth run): not a port; the band ends at x 3298 in gap 1 and gates nothing |
| `larr_cout_g1` (= `larr_cout_s9`) | poly y 16027-16045 | - | - | 2026-12-19 (sixth run): not a port; the band ends at x 3299 in gap 2 and gates nothing |
| `larr_cout_s13` | poly y 18107-18125 | - | - | 2026-12-19 (sixth run): not a port; the carry out of the counter ends on a band below s13 (contact 3096,18122) that stops at x 3299 and gates nothing |
| `larr_h_sN`, 11 rows (H1) | poly y top+31..51 | 2860,11511 in the master; rows s1-s6, s8, s9, s11-s13 | ? | row-boundary line; on s2 it goes on to the bundle contact 2283,11833 |
| `larr_h_sN` (H3) | poly y top+38..60 | drawn to x 4100, seen to x 4277, goes on right | in (believed) | the same line; its source is in the cells at x > 4250 |

Third run (`ports.d/larr.txt` holds these; the table above is not in the file yet):

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `eof_nbox_s#` | diffusion | 4602-4634,11694 (master; all 14 rows) | in | onto the north end of `eof_ld`'s diffusion (`eof`'s port there) |
| `vss` rail H | metal x 4257-4303 | 4280,11040 | - | `ur`'s band (its port) |
| `vss` vertical | metal x 4647-4693 | 4670,11030 | - | `ur`'s piece (its port) |

The VCC metal x 4430-4480 ends in `larr`'s own band below the array (y 18520): not a port.

Fourth run (in `ports.d/larr.txt`):

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `larr_msrc_m0` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s1` |
| `larr_msrc_m1` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s2` |
| `larr_msrc_m2` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s3` |
| `larr_msrc_m3` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s4` |
| `larr_msrc_m4` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s5` |
| `larr_msrc_m5` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s6` |
| `larr_msrc_m6` | metal | - | - | 2026-12-19 (sixth run): no longer a port; drawn to gap 1's line H, and the net is `mac6` (`larr_h_s7`) |
| `larr_msrc_m7` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s8` |
| `larr_msrc_m8` | metal | - | - | 2026-12-19 (fifth run): no longer a port; the metal is drawn to its end pad and the net is `larr_h_s9` |
| `larr_msrc_m9` | poly | - | - | 2026-12-19 (sixth run): no longer a port; drawn to gap 2's line H, and the net is `mac9` (`larr_h_s10`) |
| `larr_msrc_m10` | poly | - | - | 2026-12-19 (sixth run): no longer a port; drawn to line H, and the net is `mac10` (`larr_h_s11`) |
| `larr_msrc_m11` | poly | - | - | 2026-12-19 (sixth run): no longer a port; drawn to line H, and the net is `mac11` (`larr_h_s12`) |
| `larr_msrc_m12` | poly | - | - | 2026-12-19 (sixth run): no longer a port; drawn to line H, and the net is `mac12` (`larr_h_s13`) |
| `larr_msrc_m13` | poly | - | - | 2026-12-19 (sixth run): no longer a port; drawn to line H, and the net is `mac13` (`larr_h_s14`) |

## Ambiguities

- **Rail E: settled, VSS.** It is the lower end of the wide metal trunk x 3259-3310
  that comes down through the upper section: the trunk steps right at y 10986-11000
  and goes on as rail E (one piece of metal in both metal shots, one protected
  footprint in the clean shot). It is the source of four pull-downs per row, and its
  poly tap at the bottom of the row is the gate plate of the hold device (a grounded
  gate, as in cdp2/rdp3). The "tap" at the top of the row is not one (see "Line H").
  Its bottom end is a contact and a diffusion strip to the end of Vm4 (a tie-off). The trunk itself has not been
  followed up to a pad; VSS rests on the orientation of the gates.
- **s0 carry-in: the first run's contact does not exist.** At 3258-3295 x 11000-11040
  the poly of P2 bends left under a lobe of the trunk. Clean shot: the bend is plain
  salmon everywhere (216-220/158-162/113-116); real metal-to-poly contacts in this
  block measure greenish there (154/168/91, 179/183/105, 181/188/107). The "ring" in
  the metal shot is the notch of field in the bend's inner corner, and the dark lines
  round the lobe are 8 px wide and sit exactly on the poly edges (profiles: row 11012,
  col 3280). So `larr_cin_s0` is only the poly line that leaves at 2897,10945. If
  there were a contact, bit 0's carry-in would be grounded and group 0 could not count.
- **Line H under rail E: settled, a buried contact; one net, not on VSS** (2026-12-19, sixth run; Logic, "Line
  H under rail E: the re-read"). The first run read the pale box beside the stem (3332-3348 x 11514-11530) as a
  metal contact from rail E; the second drew it `?B`/`?D` and thought a contact on the "greenish patch" north
  of it the more likely; the fifth run measured the patch as field under the rail's centre and the box as no
  contact hole, and drew eight source lines onto H1. The sixth run read the box's east band and the stem's
  side at all thirteen copies and drew both items firm; the fourteenth copy, below row s13, was drawn in the
  run's second batch and measures the same (`tools/larr_hjoin.py`, line `below`). Not seen: the poly inside
  the box. What would unsettle
  it: field in the 11-13 px between the box's centre and H3's poly at any copy.
- **Three junctions that decide the adder**, all first misread by eye at 3-6x and
  then settled with colour profiles (`larr_px.py`):
  1. 2985-3045 x 11605-11652. There is no poly joining the bar of net a to the upright
     gate below it: x 2985-3001 between the left strip and the drain is field
     (profile along y 11620), and the "hook" is only the end cap of the upright gate
     (poly from x 3012 to 3033 along y 11642). So the carry pull-down is a NOR of two
     gates, not one gate.
  2. P4 and the pad under the strap (3238-3280 x 11863-11907): the pad measures as
     ordinary poly under metal and P4 starts 6 px from it with one edge line between:
     taken as one poly.
  3. Arm, buried contact 3318-3347 x 11703-11737, Ph4: both the arm (from below) and
     Ph4 (from the right) end at the outline of the contact box, each about 10 px of
     dark outline from the poly inside it. Taken as all joined (the arm has no other
     end). If the arm were not joined, N4 would not reach the carry gate and the cell
     would make no sense.
- **The storage node `larr_g6`: settled, static** (Logic, "The bit is static"). What
  was measured: the plate's upper half (y 11908-11911) is 219/160/114, like poly on
  field; its lower half (y 11926-11935) 232-235/163-170/117-121, like poly on a channel
  (Pv2 under rail C: 236/167/119); diffusion under the same rail is 196/175/133. The
  4 px dark line between the halves is far below any spacing rule: one plate, with the
  edge of a diffusion strip showing through. Left of the plate the N2 strip is open
  diffusion (green), right of it the tab of the g6 strip likewise. Not visible: the
  strip under the plate (drawn `?D`) and the implant. (2026-12-19, ninth run: the strip is firm, by its two
  edge lines under the plate in all fourteen rows: "The first runs' cells re-read". The implant is still not
  visible.)
- **Y pass gate** (3774-3795 x 11752-11822): between N5's diffusion (to x 3758) and
  the gate there is a dark bar exactly in the gap between Vm4 and Vm5, and right of
  the gate a narrow light strip (x 3802-3813) with a heavy edge at 3813-3820. Read as
  diffusion on both sides (the same gap is olive over field further down; clean shot
  165/120/95 in the strip against 108/120/60 below it; chip-2 shot not orange). The
  strip joins the band y 11805-11824. If it were field there would be a poly stub
  under Vm5 and N5 would go nowhere.
- **X2 strip under the end of Pv5** (3705-3725 x 11648-11660): the gate's end cap and
  the top edge of the strip are within 5 px of each other and in the open gap the
  colours do not separate them. Taken as not crossing (a pass gate there would be
  driven by the inverter's own input).
- **Carry channel under P2** (3263-3292 x 11560-11632, pull-down of net a): no
  outline is visible in the views; it is certain from the two edge lines across P2 at
  y 11557 and 11635 and the different colour of the poly between them.
- **Bridge 3100-3122 x 11645-11685** from the carry-out drain to its load strip: open
  diffusion by colour in both chip-2 shots (R/G 1.18; field 1.03).

- **Reload latch (third run), the readings that decide a connection and rest on one line or one colour**:
  (a) the block under the wide metal and T3's gate as one poly (one dark bar x 4495-4503, read as the bar of
  the gap between two metals; if they were two polys the block and T1's gate would have no driver);
  (b) E1, the box and the strip's west end as one diffusion (a 6 px line y 11680-11686 at the box's foot;
  apart, T5 would end on nothing); (c) the neck between the head's window and box A; (d) the two ends of the
  hold device's strip (a dark line x 4418-4424 that is also there below the strip, where it is box A's edge;
  a dim line x 4514-4518); (e) the VSS band and the poly over the strip as one body (a single 6 px line
  y 11550-11556). Each is read the same in all 14 rows (`tools/larr_rows.py`).
- **The edge line at y 11589-11593 across the wide metal** (both metal shots) is the south end of the hold
  device's poly: the heavy line at y 11577 is the strip's south edge under the poly, and the stripe y 11580-11588
  is the gate's endcap on field (clean shot 176-183/123-127/93-103, chip-2 stripped R-G 23-42 at y 11584-11586;
  found by the review, round 1). T5's gate has the same endcap, y 11729-11737.
- **Hold device: depletion or not** is not visible; as for the one on the stored bit.

- **The hold device of line Y (eighth run): the area's east edge against the pad's west edge.** On the rows
  of Y's run (y 11880-11897) the diffusion's east outline (x 3992-3997) and the west edge of the `vss` poly
  (x 3999-4001: the pad and the block's upper part) lie about 5 px apart under rail F's west edge line, and no
  shot resolves field between them (along y 11888 at 1 px the clean shot falls to 65/71/35 at x 3994-3995 and
  ramps without pink into cream at x 4004; review round 10 corrected the tracer's "grey plateau", which is the
  margin's shoulder west of the outline). Read as two edges, no buried contact, on these grounds: the same
  poly edge has pink field west of it on the rows north of the diffusion (y 11863: 177-183/119-128 at
  x 3993-3998 against the red rim at x 4000-4002) and tan diffusion west of it on the band's rows (y 11908, the
  same rim); the line x 3992-3997 bends east at y 11896-11900 into the band's north edge under the block
  (`col 3995 11890 11906 1`: dark to y 11896, tan from y 11901), so it is the diffusion's outline and passes
  outside the poly; the pad is cream from x 4004 as it is north of the hole; and no box is seen in any shot
  (`r8_j1.png`, 8x; the reviewer's `review-10/j1.png`). A tie there would hold line Y at `vss` in every row. No
  uncertain item.
- **The same device: depletion or not** is not visible (as for Pq and `larr_rl`'s). With its gate on `vss` an
  enhancement device would never conduct; drawn `kind=hold`.
- **The lower part of the block under rail F** (y 11925-11933) is dim in the clean shot (between salmon and
  the pink of field); poly by chip 2's stripped shot and by the open part east of the rail. It lies on field
  either way; the channel is the middle band.
- **Whether the carry NOR's pull-down of net a is wider than drawn** (review round 12, 2026-12-19): **settled
  by the tenth run, it is** ("The re-reads of the tenth run", piece 4). The step-down band (x 3068-3108, y
  11603-11632) lies in the open, not under the carry metal as this entry said until then (the metal from above
  ends at y 11545 and the carry-out metal begins at y 11633), and no active edge crosses the bar or the band
  in either metal shot in any row. Drawn; more width of the same transistor, no other connection.

## Review

**Round 1, full review of the cell master `larr_rl` (row s1) and the three wide metals** (2026-12-17 19:08 -0600; commit
a8288607; images `cache/scratch/larr/review-1/`, 22). Told to suspect: the block and T3's gate as one poly;
the tie box of T5 with E1 and the strip's west end as one diffusion; the neck; T4's channel, its two ends and
its poly as one body with the VSS band, and the edge line y 11589-11593; boxes 1 and 2; the arm in the open; the
step of the `ld` band under rail G; the `nbox` column; anything undrawn in x 4250-4700, y 11515-11750. Checked
at 4-6x in two or more shots with profiles and 14-row medians: all five transistors and both equations, the six
contacts (none where the pad metal crosses `rlq`, none under the three thin metals), the band from x 3960, the
three wide metals (no dark stretch over 15 px across the full width, ends as claimed). Not checked: the other
13 rows one by one; the wide metals between the cells by eye along their whole length; the thin metal's end at
(4605,11536) is read as no contact from the two chip-1 stripped shots (chip 2's is greenish on its east half).

Findings, all geometry only, all confirmed and fixed:
1. T4's poly ends at y 11588, not 11578 (the endcap; the same on T5, to y 11737). `larr_rows.py col 4460
   11570 11600 2 --rgb --layer acid` / `acid1b`; `col 4410 11716 11746 2 --rgb --layer acid` / `metal`.
2. The `rlq` block's south-west corner is cut off (field at x 4466-4476, y 11684): drawn as a polygon.
3. T2's drain reaches west to x 4579 at y 11630-11648, round box 2's east side (`review-1/sr_boxes.png`).
4. The VCC metal's west edge beside the pad is x 4448, not 4441 (`larr_rows.py row 11668 4430 4470 2 --rgb
   --layer metal`: bright from x 4450).

`tools/t.sh larr sameconn.py a8288607`: `connections identical`.
`.venv/bin/python tools/sameconn.py a8288607`: `connections identical`.

Round 1: no findings that change a connection.

**Round 2, full review of the 13 copies of `larr_rl`** (2026-12-17 19:32 -0600; commit 1966105c; images
`cache/scratch/larr/review-2/`, 28). Told to suspect: a row whose layout differs from the master (the rows beside
the two gaps and s13 first), row s0's top edge, row s7 under the stain, the `ld` band x 3960-4336 in each row,
the join onto `eof_ld`'s diffusion in each row. Checked in all 14 rows: the overlays on the clean shot at 1.9x
and on chip 2's metal shot at 1.45x; the extraction (0 errors, 28 equations, 14 hold devices, none of the nets
in `unsure.py`); the six contacts (`eof_cchk.py` at the 84 places and 3x montages) and no other hole or ring on
the three wide or the three thin metals (`larr_rows.py col` at 12 places); the `ld` band as one poly from
x 3940 to the head (under rail F at five places, the step under rail G at 4x, plain ground on both flanks in
the open); the join onto `eof_ld` in three shots at 3.6x; s0's top (15 px of plain ground to `ur`'s poly row);
s7's stain at 4x in four shots (outlines as in s8, chip 2 unstained); the cell's edges (nothing runs past
them). Not checked: the neck in each row other than in the metal shots (a strip between edge lines in every
row); the overlap inside the buried-contact boxes; `eof_strap`'s metal over T2's column; the rail H and VCC
contacts were measured in three shots but viewed at 1.9x only. Outside the cell, for `eof`: rail F's metal has a
dim stripe (x 4016-4032, master y 11572-11586) just south of the band in s7 and s10 in both chips; the clean
shot has field there and the band has no hole: not a contact.

Round 2: no findings.

**Round 3, full review of the cell master `larr_mainv` (m5's unit)** (2026-12-19 06:52 +0000; commit e738d478;
images `cache/scratch/larr/review-3/`, 10). Told to suspect: the bar's two tabs into the two buried-contact boxes
and whether it has another end; whether the upper box lies on `mal`'s strip; the load's tie box and the thin
metal `rst_ma` beside it; the wire as diffusion and unbroken under the VSS rail and `rst_ma`, and whether it
touches the row west of the rail; the pull-down's channel and width; the pad (contact or pass-over, the side its
metal arrives from); the row's east end; anything left out. Checked at 4x or more in two or more shots with
`px.py` and `textmap.py`: the pad (a contact; metal from the south only, bare ground north of the ring across
x 2390-2438); the row to its end at x 2668-2672, no hole or branch under the bundle metal or the trunk; the
pull-down (the diffusion's east edge crosses the row at x 2648-2650 in three shots, W about 45); the wire
(diffusion throughout, no hole under either metal; one band of 12-14 px between wire and row west of the rail);
the stem and the tie box (`rst_ma` passes with no pad, ring or hole in three stripped shots; the foot meets the
box with one 10 px band against 6-8 px for an edge over field); the bar (free ends, clear of `mal`'s `ck_out`
pad, its east edge line absent on both boxes' rows); the upper box (plain diffusion north and east of it); the
rails and both contacts. Not checked: the poly overlap inside the three boxes (visible in no shot); the clean
shot is unreadable in the open round the bar and its boxes, so those junctions rest on the two metal shots and
chip 2's stripped shot; chip 1 has blemishes on `rst_ma` (y 11535-11562, 11622-11660) and on the VSS rail near
(2622,11555), where the metal rests on chip 2; the copies; the port's metal south of y 11660.

No finding. One remark on the notes' evidence, confirmed and written in ("Pull-down", above): the field test
was made on the north block only, and the south block (2530-2600 x 11610-11670) reads at diffusion's level in
chip 2's stripped shot; it is field by the metal shots and the box's closed west side. The reviewer also notes
that the bundle metals x 2450-2462 and x 2406-2422 north of the pad are drawn by no package (Not done).

After the round the pad, its contact, the metal stub and the row's part west of x 2543 were moved out of the
cell (the row's west end differs from stage to stage), with nothing else changed:
`tools/t.sh larr sameconn.py e738d478`: `connections identical`.
`.venv/bin/python tools/sameconn.py e738d478`: `connections identical`.

Round 3: no findings.

**Round 4, full review of the thirteen copies of `larr_mainv` and of the gate row's west end at all fourteen
stages** (2026-12-19 07:14 +0000; commit 8f86a343; images `cache/scratch/larr/review-4/`, 27 files, 28 by the reviewer's count). Told to suspect: a
copy that differs from the master (the flipped m11-m13 and the copies beside open ground first); the two boxes
of the bar at each copy and the load's tie box beside `rst_ma`; the nine pads (contact, position, the side the
metal leaves, a second poly or metal); the rows between pad and unit (m7's under three or four bundle metals);
the five columns (one poly with the row, no branch, no contact to the trunk, nothing west of the corner);
anything a copy has that the master has not. Checked: the extraction alone and in full (fourteen equations, a
`ck_out` pass transistor from `ral_a_m#` to `larr_mdat_m#` at every stage, fourteen separate `larr_msrc` nets,
`unsure.py` 0); `cellcheck.py` in both metal shots and the clean shot and all fourteen at 1.9x with per-copy
profiles in the master's coordinates (all alike); the bar and both boxes at 4x in three shots at m0, m9, m11,
m13 and at 2.8x in chip 2 for the rest, with 10-16 px of plain ground at both ends of the bar at every copy
(also below it where m9-m13 have their corner); the upper box on `mal`'s diffusion at every copy; the tie box
and no contact of `rst_ma` at 5x at m0 and m11, by profiles elsewhere; the nine pads at 3.8x in three shots with
text maps (ring, centre and hole at each; metal south only, on for more than 200 px with no arm; about 10 px of
bare ground between the passing metal and the ring at m2-m7; no second poly); the rows from pad to unit at 4x in
four shots (one poly each, no ring on a crossing metal); the five columns at 2.9x in three shots and the corner
at 4.2x. Not checked: whether the bar's poly enters each box (the same single dark band as at the master, so
that reading is inherited from it); anything beyond the ports; chip 1 at m5 under its fringes; the tie boxes of
m1-m10, m12, m13 above 1.9x (profiles only); the bars of m10 and m12 in more than chip 2's metal shot.

No finding. Two observations, neither an error: at m8 the row's crossing under the trunk (2494-2514,
13733-13755) is olive in the clean shot where the other eight are salmon, and is not a contact (both metal
shots as at m5's crossing, chip 1's fringed shot solid, the trunk's real contact at (2506,13572) for
comparison); chip 1 alone has a blot at (2426-2441, 13093-13118) beside m7's row and one on `rst_ma` at
(2700,13150).

Round 4: no findings.

**Round 5, full review of a batch of five wiring pieces: the source lines of m0-m4** (2026-12-19 08:04 +0000;
commit 4f52f97a; images `cache/scratch/larr/review-5/`, 33 files; one fresh reviewer on Fable). Told to suspect:
each of the five staircases (a swapped or bridged track at a jog); m0's end pad against m2's metal 35 px below
it on the same track; m2's metal lying on m0's poly column; each end pad (a real contact, the metal's end, poly
on another side); m2's block under the L0 metal (one poly or two ends); the four corners at x 2843-2863 and the
joins to H1 (a column running on, a break or tap on m3's 400 px column, a crossing with the tap's contact box);
each row under the rails, the trunk and the bundle metals (contact, branch, diffusion under it); rows m2 and m3
22 px apart. Checked: the staircases at 4x in both metal shots, `busl_both.py h` on 25 jog rows (each jog spans
one track pair; 30-34 px without metal in both chips between the line leaving a track and the one arriving),
and scans of the gaps between the tracks over y 8500-13200 (metal only at the drawn jogs and m5's two); each jog
corner against the next stage's pad (30-32 px without metal against 15-20 for a ring; 6-8 px of bare ground,
green in the clean shot, at (2458,9704-9710) and (2458,10312-10318)); m0's end pad against m2's metal (open poly
y 11488-11498 in both metal shots, ground on both sides of the neck); m2's metal on m0's column (solid poly in
all three stripped shots along y 11520-11690, against holes in all three at m0's pad); the five end pads (hole,
ring, bright centre, bare ground beyond, poly on the drawn side only; `mal`'s pad poly at (2238,11870) 6-8 px of
ground from m1's pad); m2's block (one poly, y 12456-12490 in three stripped shots); the four corners and the
joins to H1 (one poly through each rail-edge line, no column past its join, no poly west under the rail); the
contact boxes beside m1's corner and m3's and m4's columns (6-8 px of field in all four shots); the rows
(continuous, m2 and m3 apart all the way, no hole under any metal, field beside the rows under both rails); the
extraction and `sameconn.py 705a4417` (only the five joins), `unsure.py --equations` (the five equations depend
on the old `?` items of `larr_top_n`). Not checked: the start pads and `larr_mainv` (rounds 3 and 4); H1 east of
x 2910 and its join under rail E; the rows in chip 1's metal shot other than at the corners.

No finding that changes a connection. Two geometry-only remarks, both confirmed and fixed: the contacts of m2's
and m3's end pads stood 4-6 px north of their holes (the clean shot's green at y 12482-12494 on x 2285 and
y 12526-12535 on x 2330: `px.py col`), now `C 2284,12487` and `C 2329,12530` with the pads drawn 2 px longer;
m0's poly column under m2's metal is x 2322-2340 (`px.py row 11600 2308 2350 3 acid1b`: salmon x 2326-2335
between edges at 2323 and 2338), drawn 2318-2338, now 2322-2340. After the fixes:
`tools/t.sh larr sameconn.py 4f52f97a`: `connections identical`; `.venv/bin/python tools/sameconn.py 4f52f97a`:
`connections identical`.

Round 5: no findings that change a connection.

**Round 6, full review of a batch of three wiring pieces: the source lines of m5, m7 and m8** (2026-12-19;
commit 0a64af4e; images `cache/scratch/larr/review-6/`, 28 files; one fresh reviewer on Fable). Told to suspect:
m5's two steps (the right track; the corner at y 13052 against the pad (2371,13094)); m7's and m8's long
straight metals, read with a text tool only (two metals end to end, a pad in the run, an arm); m8's turn east
into its pad; the three end pads; m5's row past the force line's end pad (2697,13852); the joins to H1 (a step
under the rail or under the metal x 2880-2900; m8's column: break, tap, the contact box at (2894,15368), a run
past y 15555); each row under the rails, the trunk and the bundle metals. Checked: the extraction and
`sameconn.py 7f46cacc` (only the three joins); m5's step at y 12316 at 3.5x in both chips with a text map, and
the one at y 13052 (8-10 px of bare ground between the corner and the pad at y 13066-13072 in all four shots);
m7's and m8's metals on `tl5_tracks.py v`, flank scans in both chips and views of the full runs at 2.3x in
both chips (the dim stretch at (2372,14380-14401) is a blemish of chip 2); m8's turn at 4.7x in four shots (a
plain corner, ground south and west, the track x 2458 empty above and below the pad); the three end pads (ring,
bright centre, hole, poly east only); the force pad's poly (ends at about y 13868, field between it and the
row in three shots at x 2685, 2697, 2710); the rows (straight, continuous, no step, branch, hole or diffusion
under either rail, the trunk, the thin metal or the bundle metals; the rails at 4.4x); the joins of m5 and m7
(no break across x 2841-2877); m8's column (one poly y 15295-15555, no edge line across it in either chip, it
ends at y 15555 into H1; apart from the rail's diffusion box (2775-2838, 15372-15447) and from the L0 contact
box at (2894,15368)). Weaker, by the reviewer's own word: the ground stripe between the column and the L0 box
is resolved in chip 1's two shots only (chip 2 has one dark band there; "no transistor" rests on the absent
edge lines across the column in both chips); chip 1 has a smudge on the column's foot at (2859-2868,15545), so
the join there is read from chip 2's two shots. Not checked: the metal under the 8-14 px bars where rows cross
beneath; H1 east of x 2900 and line H's `?B`/`?D` under rail E; the start pads beyond their south exits.

No finding.

Round 6: no findings.

**Round 7, full review of a batch of five pieces** (2026-12-19 09:44 +0000; commit 2b73702f; images
`cache/scratch/larr/review-7/`, 38 files; one fresh reviewer on Fable): the source line of m6 with gap 1's
line H; the source line of m9 with gap 2's line H; the carry bands of gaps 1 and 2; the re-read of line H's box
under rail E (cell `larr_top_n`, `?D`/`?B` drawn firm). Told to suspect: the box (field between it and H3's
poly under the rail's edge line; an outline between stem and box; a metal contact of rail E after all), with
controls of its own choosing; the gap copies, drawn by shifting the master; the carry band's end against the
stem 12 px east of it, and whether the foot ends; H3 in both gaps (a break, a step under a rail, a contact, a
branch); m6's long metal, read with a text tool only; the cross-under beneath the trunk and all round the
three pads; m6's corners and `bl0`'s polys beside its column; m9's column under the metal `larr_l0_g1`; a
diffusion under either row at the rails. Checked: the box against a certain contact of rail E ((3322,11587):
ring and pit there, neither at any box) and at all thirteen copies (alike; no pits in any stem or box; stem and
box one diffusion); both gap copies in place (west buried contact, strip, stem, box); H3 in both gaps (edge
lines at constant y every 8 px under every rail, no hole, no pad, meets `eof_hj`'s row; the blobs at
(2978,16047), (3845,16047) and on rail B are dirt on chip 2); the carry bands (the feet end, 15-20 px of field
to `bl0`'s row, field under rail E); m6 (only 8-10 px bars on the long metal, no arm on either flank in both
chips, the spot at y 12535 is residue; no contact under the trunk or over `bl0`'s diffusion row; nothing beyond
the three pads; pink field between `bl0`'s row end at x 2818 and m6's column); m9 (nothing under the trunk, no
hole or pad under `larr_l0_g1`, `bl0`'s column apart, no diffusion under the rows at the rails); the extraction
and `unsure.py --equations larr_mdat` (all firm). Not checked, by the reviewer's word: the poly inside the box
(in no shot), and a control of exactly the same kind (a certain buried contact whose poly leaves under a rail's
edge into the open; the one tried, (3318-3347, 11703-11737), is another build, band 11 px).

Findings, none of which changes a connection; all confirmed by the tracer and fixed:

1. **The re-read's point 2 was a weak argument (notes and tool only).** "A box edge, field and a separate poly
   end need about 20 px" is contradicted 40 px west, where P2's end, field and the stem's edge fit in 11-12 px
   by the same measure: the width in the metal shots does not decide. What does is chip 1's fringed stripped
   shot at 1 px: a green field stripe at the west junction at ten of thirteen copies (s2 weak; s9 and gap 2
   blotted), red throughout the east band at all thirteen, field 22 px north neutral. Confirmed
   (`tools/px.py row 11524 3294 3312 1 acid1,metal,metal1`: 100/130/45 at x 3300 between 62/30/20 and
   42/16/29; `row 11522 3344 3364 1 acid1`: 58/26/52 .. 73/8/21 across x 3351-3358; `row 11500`: 99/100/103 at
   x 3354). Point 2 is rewritten on that evidence, the measure is `tools/larr_hjoin.py fringe` (new mode), and
   the tool's docstring says that the width does not decide.
2. **Piece 4 had no evidence of gap 2's own** for "the band and the stem are two nets". Confirmed, and added
   ("Gap 2 by itself": the clean shot's pink at x 3300-3304, y 16022-16034).
3. **Small offsets** (geometry only): the stem's interior ends about 8 px north of its drawn end (confirmed:
   `tools/px.py col 3317 14376 14410 3`: tan to y 14388, outline y 14394-14397): the stems are drawn to
   y 14394, 16044 and, in the cell, 11532 (they were 14400, 16050, 11538); the carry bands' feet end 4-6 px
   short (confirmed: `px.py col 3288 14392 14414 2`: poly to y 14402): drawn to y 14403 and 16051 (were
   14407, 16056); m9's lower row lies at y 16010-16030 in the open (`tools/larr_hrow.py col 2925 15995 16045`):
   drawn so (was 16013-16033).

`tools/t.sh larr sameconn.py 2b73702f`: 256 nets, 448 transistors before and after; `connections identical`.
`.venv/bin/python tools/sameconn.py 2b73702f`: 2540 nets, 5385 transistors before and after;
`connections identical`.

Round 7: no findings that change a connection.

**Round 8, full review of a batch of five pieces** (2026-12-19 10:18 +0000; commit 75d2f2cc; images
`cache/scratch/larr/review-8/`, 17 files; one fresh reviewer on Fable): the source lines of m10, m11 and m12;
the source line of m13 with line H below row s13; the carry band below s13. Told to suspect: m13's one-track
step at x 2864-2890 (one poly, or two rows passing; a column of `bl0` there); the upper row under the end of
rail A; the third copy of line H, drawn by shifting the master (the west buried contact, the strip under
rails A and B, the stem and the box under rail E: a buried contact, field before H3's poly, or a contact of
rail E); H3 from x 3355 to x 4101 under the crossing metals near their ends; the long columns of m11 and m12
(breaks, contacts, `bl0`'s columns, whether they join H1) and the 8 px interruptions on m12's; the four
corners and the rows' west ends under the trunk; the carry band's end against the stem and its foot. Checked:
each corner, row and column of m10-m12 as one poly at 3.1-3.5x in three shots, pink west of x 2520 on every
row's y as on a control row, poly right across under both rails and the thin metal x 2690 with no hole, the
columns x 2864-2887 open poly ending as L corners into H1 with field west and south and nothing of `bl0` or
`mal` there, m12's column unbroken in both metal shots at y 17552-17618; the step as one Z-shaped outline in
four shots at 5.5x, the upper row under rail A with no hole (a purple spot at (2982,18107) is in chip 1's
metal shot only); the copy of line H in place (row 18091 against the master's sample for sample; the strip
uncrossed; stem and box one diffusion; no light stripe in the band between box and H3 in any of four shots at
1 px, where the band-end/stem junction has one in three; the box solid against rail E's contacts at
(3328,18012) and (3326,17704); H3 without hole, ring, break or branch, dim spots at (3508,18118) and
(3853,18109) without a hole); the contact (3096,18122), the band and its foot, which ends over field at
y 18136-18142 (a dark line at x 3294 south of it is in the clean shot only), band and stem two nets; the
extraction with `mal`, `bl0`, `eof`, `bl1`, `cdp3` loaded (0 errors, no transistor in the pieces' regions,
the four equations as claimed). Not checked: the overlap of poly and diffusion inside the two buried-contact
boxes (not visible); the crossings under the wide rails in chip 2's stripped shot (fringes: they rest on the
clean shot and both metal shots); `eof`'s side east of x 4101.

Round 8: no findings.

**Round 9** (full review, 2026-12-19 11:03 +0000; one fresh reviewer, 20 images in
`cache/scratch/larr/review-9/`; commit before the round 07936721). Pieces: the seventh run's batch, U1 (the load
of `larr_l0_g0`), U2 (the load of `larr_l0_g1`) and the two rails' fourteen stretches. Told to suspect: at U1
the output box's join with the wire (read from the clean shot alone), whether the island is a contact and
whether metal leaves it, the tie box and the tongue (read on one row), where else the plate's poly goes,
whether the arm is the rail's own metal; at U2 the tie box under the L0 metal (trap 26) and the arm's entry
across one band, other diffusion under the arm or plate, both contacts; on the rails a cut inside a stretch
(trap 11), the dark spot (2625,14985), contacts or units left out.

Findings, both checked by the tracer in the photos and confirmed; neither changes a connection:

1. **The dark spot on the VSS rail at (2625,14985)** (comment only). The notes called it a defect of the
   metal. It lies at the same place in both chips (dark x 2620-2636 in chip 2 and x 2620-2632 in chip 1 on
   row 14986: `px.py row 14986 2600 2662 4 metal,metal1,acid1b`), so it is more likely a hole in the metal
   as drawn than a fault of one die; the clean shot there is the same as on a control row (`px.py row 14930
   2600 2662 8 acid1b`: no box, no contact), and the rail's metal passes it on the east (x 2640-2656, bright
   in both chips) and narrowly on the west. The write-up above is reworded; nothing drawn changes.
2. **U1's tie box** (geometry only): its bands lie at y 14048-14058 and y 14072-14082 in both metal shots
   (`px.py col 2747 14040 14092 2 metal,metal1`), drawn y 14050-14080. Redrawn `B 2733,14048:2762,14083`.
   `tools/t.sh larr sameconn.py 07936721`: `connections identical` (253 nets, 450 transistors);
   `.venv/bin/python tools/sameconn.py 07936721`: `connections identical` (2536 nets, 5387 transistors).

Checked and found as drawn (4x or more, two shots or a measurement each). U1: the box runs into the wire (the
clean shot's tan unbroken to y 14110 at x 2702-2722 where a control at x 2680 has the wire's edge line; the
chip-2 line at y 14104 coincides with the island's south metal edge, reddish in the stripped shot and much
weaker in chip 1's metal shot); the strip into the output box; the island a real contact with bare ground on
all four sides in both chips (`textmap.py`); the tie box a buried contact (orange leg, band, plain centre,
band, ground; no metal over it); the tongue (no edge line at x 2734-2740 on rows 14060-14070 in the clean
shot, a deep one on row 14090); the plate's ends at x 2673 and x 2759 with ground beyond and none of it under
the arm; the arm the rail's own metal; no poly across the wire between x 2664 and x 2776. U2: poly colour to
x 2872, one 10 px band, the box's centre; the tie box tan with no hole in the clean shot, solid in chip 2's
stripped shot, the L0 metal not widened; the tab open to the output box (no edge line at x 2893, a deep one
at x 2918); the channel's edges at y 15172 and y 15209; arm and strip separated by field; both contacts, the
pad touching nothing else. The extraction with `bl0` loaded: the two equations, one load each;
`tools/unsure.py`: nothing joined through uncertain items. Rails: `tl5_tracks.py v --half 12` over each
stretch and 30 px either side, only bars of 8-15 px, each at a drawn row's edge or U2's box edges; no contact
or undrawn unit in the stretches (views with every trace outlined). Not checked: the tongue in a second chip
(chip 2's shots have a line there as at the box's field-facing edge, so the tongue rests on the clean shot
alone; no other diffusion is near the tie box, so the net stands); the L0 metal's body across the 8-10 px
bars over U2's tie box (earlier work; the clean shot's protected colour shows the metal); the stage areas
between the stretches at tracing zoom (1.25x only: nothing undrawn seen).

Round 9: no findings that change a connection.

### Round 10 (eighth run): full review of the master of `larr_yhold`, 2026-12-19

A fresh agent (Claude Fable 5.2) on commit f5ca8a03, before the copies were placed; the cell master in row s1
(x 3900-4102, y 11818-11960) and every place it meets `eof`'s and `larr_lat`'s geometry. Told to suspect: the
pad's west edge against Y's area (a tie would put Y on `vss`); whether the ring (4012,11872) is a contact, and
onto poly; the three bands as one block over a diffusion band, and the band's two ends; the area in the open
gap (traps 28, 38); the foot band under rail F and in the gaps (a gate, a line across), its joins with the
neck and the south box; the gap between Vm6's poly foot and the band (trap 42); Y's leg against Z's box, the
run against the neck; anything undrawn in the knot. Six images (7.5x in four shots), the rest by `px.py` at
1 px, `opendiff.py` and the extraction with every file loaded.

One finding, **geometry only** (confirmed by the tracer: `px.py row` at 1 px along y 11863, 11888, 11898 and
11908, `px.py col 3995 11890 11906 1`): on the rows of Y's run the area's east outline is the line
x 3992-3997 and the poly's west edge is at x 3999-4001, about 5 px apart with nothing resolved between; the
notes' "two minima with a grey plateau" did not show field (the west minimum is the margin's shoulder). The
edges were drawn 3 px west of that. Fixed: `D 3975,11880:3993,11921` and the run to x 3993 (were 3990), the
pad `P 4000,11858:4030,11890` (was 3997); the Ambiguity is reworded with what does exclude a tie (the
outline bends east into the band's north edge and passes outside the poly; the same poly edge with pink field
and with tan beside it on the rows north and south; cream from x 4004; no box). Connections unchanged:

   `tools/t.sh larr sameconn.py f5ca8a03`: `connections identical`
   `.venv/bin/python tools/sameconn.py f5ca8a03`: `connections identical` (2535 nets, 5388 transistors).

Checked and found as drawn: the contact (ring and bright centre in both metal shots, a hole at x 4006-4018 in
all three stripped shots like the poly contact (3958,11848), cream poly round it unlike the tan at rail F's
diffusion contact (4018,11826)); the block one poly (lines of 6 px between the bands in both metal shots, the
middle band 240/172/120 under the rail with a poly end at x 4000-4002 and x 4084-4088, the lower band not
diffusion, no box at either end); the band tan at x 3990-3998 and from x 4089 to x 4116, the south box one
diffusion (`col 4100`, y 11904-11954); the area (lines across the gap only at y 11877 and y 11923; redder
than the field at y 11930-11936 in three shots); the leg and the run (tan, no line, no hole, no pad on either
metal; field at x 3888-3896 against Z's box, unbroken y 11856-11908); the run against the neck (field); the
foot band (tan without a line under rail F, the dark patches on the rail at different places in the two
chips; green field x 3926-3932 against Vm6's foot; joined to the neck and the south box); the stub (ends
y 11864, field to y 11880); nothing undrawn (`opendiff.py`, an overlay); the extraction as claimed. The same
profile of the pad's edge holds on all fourteen rows. Not checked: the implant; what lies in the 5 px between
the area's outline and the pad; chip 2's stripped shot under rail F (fringes).

Round 10: no findings that change a connection.

### Round 11 (eighth run): full review of the thirteen copies of `larr_yhold`, 2026-12-19

A fresh agent (Claude Fable 5.2) on commit 268776d0: the copies in rows s0 and s2-s13 against the master.
Told to suspect: a copy that differs at the edges of the groups (s0, s6, s7, s9, s10, s13 and what lies below
its foot band); the offsets (dx 1 in the second and third groups; -477 and 5162 where `larr_lat` has -478 and
5161), a copy a few px off bridging the pad and Y's area; the contact in each row (s11's hole dark in two
stripped shots; s7, s10, s12 in chip 1) and any second contact; a poly across the foot band in one row (s2,
s7, s13 class poly-coloured under the rail); the area in the gap; the middle band's two ends; anything a row
has that the master's does not. 26 images (overlays of every copy at 3x, junctions at 4x in four shots),
correlation of each copy with the master, `px.py`, the extraction and `tools/unsure.py`.

No finding. Checked in every row and found as drawn: fourteen hold devices, 0 errors, 0 warnings, the strap
node's equation FIRM in all fourteen; each copy within 1 px of the master (2 px for s10 in the clean shot), so
the offsets stand; the contact (ring with a bright centre in chip 2's metal shot and a hole in the clean shot
in every row, s11 included; no hole on the leg, the run, the neck or the foot band under any of the three
metals); the foot band (flat tan under rail F in every row, red over green by 20-43, rows s2, s7 and s13 not
poly; no poly in either gap, chip 2's blue 70-96; both edge lines unbroken, s13 included, with field south of
it); Y and Z apart (field between run and neck and between area and foot band; the area's north edge line in
four shots); the block (pad and block one poly, the middle band out at both ends into the area and the south
box, field north of the block); Vm6's poly foot against the foot band's west end (two lines with a sliver of
5-6 px, green in the clean shot in ten rows, neutral in s0 and s2, pinkish in s10 and s12, running on into
green field north and south; no box). Blemishes, each absent from the other chip: a dark patch on s7's area
in chip 2's metal shot (3987,14990); s7's field strip under the rail khaki in the clean shot; stains in the
clean shot east of the pad in s4 and s8, between `eof`'s pad and the run in s6, in s10's east gap; spots on
rail F over the foot band in chip 1's metal shot in s1, s3, s11. Not checked, or resting on the shots
together: the two bands' entry into the south box (each shot has a line of its own there: the strap's edge
line x 4096-4104 in the metal shots, the margin bar x 4088-4092 in the clean shot), as in the master; the
poly-foot sliver in chip 2's metal shot at s11 and chip 1's at s13 (the other shots carry it); chip 2's
stripped shot under rail F (fringes) and at s11 (stain); the implant; the gaps between the groups and what
lies outside the cell's rectangles.

Round 11: no findings.

### Rounds 12 and 13 (ninth run): full review, in two halves, of the first runs' cells in the master row, 2026-12-19

One full review by two reviewers at once (commit before the round 0b16581e; images
`cache/scratch/larr/review-12/`, 32, and `cache/scratch/larr/review-13/`, 22). **Round 12: the cell `larr_bit`
in row s1** (x 2860-3480; fifteen transistors, six buried contacts, the carry-in poly P2, the hold device's
strip drawn firm in this run, the copies). **Round 13: the cell `larr_lat` in row s1** (x 3425-3940; ten
transistors, three buried contacts, the six Vm lines at full length and Vm4's tie to `vss` below the array, the
copies). Each was given the wires that cross at x 3480 (N3's strip, the band of g6, L5's load strip). Told to
suspect: every buried-contact box (read in the first days from 2.5-3x views); the pass selector's two ends and
the mid node's contacts; the upright gate, its jog and the pocket; gates running on past their drawn end; the
carry load's strip and the contact on P3; anything undrawn under the rails; widths where a land widens under
a gate; the hold device's strip; Vm4's tie (the foot contacts, the strip, an arm or a second contact in any row
or gap, the free top end); the order N3 | Pv2 | X1 | Pv3 | X2 and the "field bar"; Pv5 and the band `larr_ld`;
every pad of a Vm line; the gaps between the thin metals; the copies.

Checked (their reports; 4-4.5x views with `tools/px.py` profiles in two to five shots, and 11-row medians):
all 25 transistors and their equations; the contacts of the west half ((2980,11675), (3080,11650),
(3073,11702) on P3's pad, (3232,11683), (3333,11660), (3182,11863), (3330,11890); none at (3298,11686)) and of
the six Vm pads (ring and centre in both metal shots, a hole in the clean shot; chip 1's metal shot has a blot
on Vm1's); buried boxes B1, B2, B4, B5 of the west half by profiles and the three of the east half (one dark
band between poly and box each); the NOR (bar, neck, land, upright gate, jog, pocket, the field gaps); P3
crosses only the load strip; the pass strip and both its ends; P2 beside line H (one band of 8-10 px, no box);
the strap over N2 without a contact; the hold strip (edges y 11916-11922 and 11940-11944, continuous at both
ends, the control row y 11905 field); nothing undrawn under rails A, B, C, D, E and the VCC rail (what
`tools/railprof.py` calls diffusion under their centres is field, trap 1); N3 | Pv2 | X1 | Pv3 | X2 and the
field bar under Vm3; Pv5 one poly with the `ld` band; Y's exit east only; Vm4's tie (the strip plain
diffusion from rail E's foot contact to Vm4's foot, not contacted by Vm1, rail C, Vm2, Vm3; both end contacts
real); all six lines over the fourteen rows (one contact a row, no arm by flank scans in both chips, tops free
at y about 11045, straight through the gaps); the crossings at x 3480; the copies (`tools/cellcheck.py`,
block comparisons in four shots, mosaics: `larr_bit` differs at the west edge and at the top edges of s0, s7,
s10 only; `larr_lat`'s s6 has dirt on one contact, the layout identical). Not checked, or weak: the poly
inside each buried-contact box (by pattern only); B3 and B6 of the west half (medians only); the strap's join
to P4's pad (adjacency: an 8 px line in chip 1, a 20 px ring in chip 2); the necks of s11-s13 and the top
edges of s0, s7, s10 (the comparison sheet only); a break hidden inside rail E's two edge bars above its foot
(y 18054-18060, y 18122-18130) and rail E's own way to `vss` upstream; the bottom ends of Vm1, Vm2, Vm3, Vm5,
Vm6 (`bl1`'s); the copies one by one at 4x.

Findings: none changes a connection. Geometry only, each checked by the tracer and fixed unless said:
1. (12) The carry load's strip is x 3105-3142, not x 3122-3142: its west half lies in the open notch of rail B
   (`tools/px.py row 11666 3086 3150 3 acid1b,acid,metal` and `row 11748`: green in the clean shot and plain
   with blue 85-90 in chip 2's metal shot at x 3107-3119, tan under the rail's margin to x 3137, edge lines at
   x 3101-3104 and x 3140-3143). The load is 37 wide (W/L 37/42), not 20. Redrawn.
2. (12) R's diffusion covered field at x 3297-3316, y 11710-11737 (the reviewer's medians `z_b4.png`: olive in
   the clean shot and green in chip 2's stripped shot there, a line y 11708-11715 between it and the strip):
   redrawn as the strip's east end to y 11708 and the box x 3318-3347 below it.
3. (12) Pv1's top ends at y about 11550 (drawn 11558); field between it and H3. Redrawn.
4. (12) P4's channel is 52 wide (edge lines across P4 at y 11765-11769 and y 11819-11823: `tools/px.py col
   3287 11756 11830 3 acid1b,metal`), drawn 45. Redrawn (extracted 53).
5. (12) Rail E's bulge runs on south to y 11782 over x 3350-3415 (`tools/px.py row 11762 3296 3440 6
   metal,metal1`); no contact under it. Added.
6. (12) Under the step-down band of net a, x 3068-3100, the top strip and the drain land both lie flush to the
   poly: perhaps more channel of the same transistor (gate a, `vss` to the carry out). Not readable; not
   drawn; Ambiguities.
7. (13) The land under Pv5 is as tall as the rail D box (y 11583-11634) from the box to x about 3742
   (`tools/px.py col 3714 11544 11650 3`: the gate's two edge lines at y 11577-11583 and y 11631-11637; col
   3736: tan from y 11585; row 11592: tan at x 3727-3741 under Vm4, edge at x 3745-3751): Pv5 is 54 wide, drawn
   36 (Re-read item R22's kind). Added.
8. (13) Vm1 is not straight: in every row it steps about 10 px east round rail E's bulge (bright body x
   3441-3453 at y 11620-11780 against x 3430-3443 at y 11860-11965, both metal shots). Redrawn as one path
   with the step in each of the fourteen rows (y 11592-11805 in s1).
9. (13) The box under Vm4's foot reaches east of the metal (tan at x 3753-3762 on row y 18236) and its hole's
   centre is (3739,18232): redrawn x 3722-3765, y 18201-18250 (the reviewer reads its south edge at y 18258;
   the tracer's column x 3742 has the outline at y 18244), the contact moved 3 px.
10. (13) Small edges: Vm2's pad poly ends at y 11580 (drawn 11592; field south of it at x 3560), Pv2's link at
   y 11622 (11628), L5's block begins at y 11737 (11746; drawn from 11739 to keep clear of X1's branch).
   Redrawn. Refuted: "the `ld` band is y 11554-11577": that is at Pv5's column, where the poly runs on south;
   the band itself is y 11553-11568 (`col 3860`, `col 3745`), as drawn.

`tools/t.sh larr sameconn.py 0b16581e`: `connections identical`.
`.venv/bin/python tools/sameconn.py 0b16581e`: `connections identical`.

Round 13: no findings that change a connection.

### Round 14 (tenth run): full review of a batch of five re-read pieces, 2026-12-19

One fresh reviewer (Fable 5.2), the round-1 brief for a batch, on commit `bfa8d4f5`; images in
`cache/scratch/larr/review-14/`. The pieces: (1) line H's east part H3 in its fourteen copies, (2) the rails
and wide metals through both gaps with the two redraws of rails A and B, (3) the pull-down widths of `larr_rl`
and `larr_mainv`, (4) the carry NOR's pull-down of net a under the step-down band, (5) rail E's edge lines to
its foot.

Told to suspect: piece 4 above all (the claim rested on not seeing an active edge cross the open poly on
14-row medians: single rows s1, s5, s9, s12 in four shots at 5x; whether the band's north flank at x 3100-3110
is diffusion; field between the band and the drain land; an edge hidden at x 3068; where the land ends in the
east; any row unlike the master); rail B's west edge in the gaps and below s13 and whether its new pieces
touch the carry-out feet; rail A's top; rail H over `bl0`'s row in gap 1; the stretches where neither chip
shows metal on rail E's centre line and on the VCC metal x 4455; H3's copies never sampled before, its
crossings under rails C, D, the VCC rail and F (a step of one track), diffusion in any stretch, its east end;
`larr_mainv`'s pull-down east of the VSS rail (trap 28) in a second copy, T1's land at its ends; the two bars
on rail E.

Checked and found correct: piece 4 has no line at x 3068 or y 11605 in any row (s1 at 5x, s5, s9 and s12 at
4.2x in four shots), the north flank at x 3104 is plain with no line at y 11583 in fourteen rows, south of the
band one edge line and then tan; `sameconn.py eb94a9f1` identical. Piece 1: poly in every copy and stretch
(clean shot red minus green 42-61 under every metal, chip 2 blue 45-67 in the open), field on both flanks, no
pad or tap. Piece 2: the full-width two-chip test of nine rails in both gaps (longest dark bar 12 px, all on
row edges); rail B x 3131-3177 in both gaps and below s13 in both chips with bare ground between it and each
carry-out foot; no metal on rail A north of y 10985; rail H over `bl0`'s row has marks at different places in
the two chips and no hole; line H's box under rail E in gap 2 is unlike rail E's foot contact. Piece 3: T1's
edge lines y 11640-11646 and y 11691-11697 in fourteen rows, T2's channel y 11599-11644; in `larr_mainv` the
rail's own edge line is x 2659-2662 and the box's edge x 2647-2650 in m5 and m6, field east of the rail.
Piece 5: the bars are 8 px or less in the two-chip test and both edge lines continuous.

Could not check: a break narrower than about 8 px under a bar; T3's width inside its two bars; `eof`'s rails
F and G; copies of `larr_mainv` other than m5 and m6; `acid1` was used only at the rail E box.

Findings: none changes a connection. Three, geometry or notes only, each checked by the tracer and fixed:
1. The cell's rail B piece `M 3105,11600:3178,11648` had no metal west of x about 3130 (`tools/larr_railw.py
   row 3085 3195` at y 11610-11646, and in s5, s9, s12: metal from x 3131-3133 in both chips, the rail's edge
   line x 3124-3130, open poly x 3118-3123; no contact under the piece; it was drawn 7 px from the carry-out
   foot where about 30 px lie between). Confirmed (`tools/t.sh larr px.py row 11618 3100 3140 2
   metal,metal1,acid`: metal from x 3132). Removed: the piece `M 3130,11495:3178,11650` covers the rail there.
   Geometry only.
2. The dark line at x 3111-3117 across the open band is the active edge, not rail B's edge line: the land's
   east end is seen, and `D ... x3108` was about 5 px short. Confirmed (piece 4's last point: the line in all
   fourteen rows, running on north as the top strip's east edge, orange poly east of it). Redrawn to x 3112;
   the channel is extracted 131/24 (127/24). Geometry only.
3. Piece 1's "north line y 11498-11500" from `tools/larr_h3.py edges` is the south edge of the diffusion of
   the row above, which ends at x about 3820; H3's own lines are y 11508-11511 and y 11530-11533 (chip 1's
   metal shot, under all eleven metals in all fourteen copies). Confirmed (`tools/larr_rows.py col 3400 11492
   11540 2 --rgb --layer metal`, `col 3850`). The tool's north window is now y 11503-11514 and it takes the
   darkest local minimum; the notes give the new readings. The conclusion (straight under every metal) stands.
   Notes and tool only.

`tools/t.sh larr sameconn.py bfa8d4f5`: `connections identical`.
`.venv/bin/python tools/sameconn.py bfa8d4f5`: `connections identical`.

Round 14: no findings that change a connection.

### Round 15 (eleventh run): full review of a batch of five re-read pieces (R11), 2026-12-24

One fresh reviewer (Fable 5.2), the round-1 brief for a batch, on commit `a206dcb1`; eight images in
`cache/scratch/larr/review-15/`, the rest text tools. The pieces: (1) `larr_bit`'s signal pads A (3252,11885)
and B (3333,11660), (2) its rail contacts C (3152,11573), (3148,11793) and D (3330,11890), (3) the carry foot
(3095,11528) and the three in place, (4) the L0 metal's pads F1 (2892,14523) and F2 (2903,15187), (5)
`larr_rl`'s pad metal and (4407,11668).

Told to suspect: A above all (21-23 px without bright metal on the diagonal, chip 2's shoulder dark; ground or
open poly between strap and frame at any of the fourteen rows); F2 (a line passing the pad's west side; the
16 px dark north of the pad); F1's 12 px; the carry column at minimum spacing beside its pad in any of the four
places; piece 5's last 10 px and a contact on the band; B's dim stretch in chip 2.

What it checked: A at all fourteen rows in chip 1 (`tools/px.py`; the strap's body falls at x about 3229 and
the pad's own plateau rises at x 3238-3240, yellow, 159/149/80: 8-10 px, one edge line, no room for two metal
edges and ground) and in the clean shot (one line of 6-8 px at x 3230-3234 in every row, cream on one side and
salmon on the other, no open colour); B down x 3333 at all fourteen rows (one ring of 8-12 px, then the line;
chip 2 dim at s8 and s11 where chip 1 is bright; bare ground east of the line's end); C and D on text maps in
row s1; the four carry feet (8-12 px between column and centre, as the ring on the pad's free east side, one
outline round both; at (3095,16040) chip 1 is blotted and chip 2 is clear at 8 px); F1 (12 px dark at x 2892,
the clean shot protected throughout, against open green on the control column x 2913; no contact on the poly
row); F2 (the contact's bright centre, x 2896-2912, straddles where a passing line's east edge would be; the
south side plainly joined; the clean shot cream from y 15146 to 15204 without a bar; no contact on the tie
box, solid orange in chip 2's stripped shot); piece 5 (bars of 6-10 px on edges underneath, one ring width
from the end patch to the centre, no contact on the band, 26 px with bare ground to the VCC metal). Views at
4x and more in the metal shots and the clean shot.

Findings: none. Geometry notes, not fixed (no connection): the centres of C and D measure about (3147,11577)
and (3324,11895), 5-6 px from the drawn points. `tools/larr_r11.py` steps 1 px along the major axis on a
diagonal, not along the line (its docstring now says so).

Could not check: F2's line through y 15160-15180 by the metal shots (no bright body in either, two bars with a
dim slit of 6 px, 132/113/68 in chip 2; `tools/eof_edgepair.py` finds lines that coincide with the tab's own
edges, `tools/follow.py --gap 10` stops at y 15134): the continuity there rests on shape, on the clean shot and
on the same bar, rim and ring as the south side. C, D and piece 5 were read at one place each; piece 5's
crossing of the band was not read in chip 2's stripped shot.

Round 15 (at a206dcb1): no findings.

### Round 16 (twelfth run): full review of the R16 re-read of `eof`'s channels in the east column, 2026-12-26

One fresh reviewer (Fable 5.2), the round-1 brief, on commit `dc61d439`; 47 images in
`cache/scratch/larr/review-16/`, the rest text tools. The piece: the 140 channels that `trace/eof.txt` draws in
x 3870-4670, y 11130-18050 (cells `eof_yi`, `eof_yg`, `eof_pd`, `eof_ol`, `eof_ld`, `eof_mx`, fourteen rows) and
the one rectangle added before the review (`D 4102,11838:4122,11849`, commit 26e565b6).

Told to suspect: the neck of `eof_mx` (classed "field" by `tools/tla_r16.py`; field there would leave channel
8's west band without a source); whether the strip y 11838-11852, R1 and the N band are diffusion; what the
tracer's cuts may have missed (rows short of or past a rail's edge line, plates' far ends, caps, diffusions in
open gaps beside a rail, a box's end under a rail), with the load plate's west edge beside the VCC rail, the
plates and tab columns of `eof_ol`, D_w and the notch, the C's inner box and the stub's cap, and the Z's east
band named; the new rectangle; the rows s0, s6, s9 and s13, since the tracer had looked at pictures of the
master row only.

What it checked (4x and more, two shots or more, with profiles): the neck in all fourteen rows (one outline
round N's line, the neck and the strip; a flat plateau y 11822-11846 down the neck with no line across); the
strip y 11838-11852 (field north of it, pink in the clean shot at y 11828-11830; the channel south); the N band
and R1 in the master row (diffusion strips between lines, one with the tan under rail F); the load plate's
west edge (x 3881-3882; the rail's own edge x 3873-3877); the east caps of both `eof_mx` gates (active edge
x 4654-4656, band ends x 4667-4669, in both metal shots and the clean shot); the Z's east band; the new
rectangle (edge line y 11852-11853 on x 4112, y 11844-11846 on x 4130; it touches nothing new); in `eof_pd`
the C's inner box (open east into the body), the stub's cap (to about y 11863, over field), D_w (diffusion)
and the notch (field); the plates of `eof_ol` in the master row, `eof_ld`, `eof_yg`. `tools/wl_open.py` and
`tools/railprof.py` gave only flank, fringe and known tool effects; `tools/cellcheck.py` against the master in
four shots gave 1-2.5 % poor blocks (4.8 % for s10 and s11 in the stripped shot), all contacts, fringes or
blemishes; row views of s0, s1, s6, s9 and s13 and eight mosaics of the fourteen rows show the rows alike.

Findings, none of which changes a connection:

1. **Three gate rows of `eof_pd` are drawn to the edge lines' centres** (PA 30 wide, the bar, the C's top
   bar). Confirmed from the tracer's own cuts (`tools/larr_r16.py --cut pd_row_dw pd_bar pd_stub`: lines at
   x 4095 / 4124, y 11656 / 11683, y 11754 / 11782). Geometry only (gate lengths). Not redrawn, by the guide's
   rule for a row's length; written into the section above.
2. **The upper tab of `eof_ol` ends at about x 4139 in the clean shot, drawn 4146.** Confirmed, and the lower
   tab is the same: the edge line is at x 4142-4144 in three shots in all fourteen rows. Geometry only (the
   same node). Fixed: the two tabs and the lower body drawn to x 4141 (commit 95bb6bf4).
3. **Three blemishes the notes did not name** (chip 2's metal shot in s12, the stripped shot's residue in s10,
   s11 and s13, chip 1 in s11). Notes only; written into the section above.

`tools/t.sh larr sameconn.py dc61d439`: `connections identical`.
`.venv/bin/python tools/sameconn.py dc61d439`: `connections identical`.
(`TRACE=eof .venv/bin/python tools/sameconn.py dc61d439`: `connections identical`.)

Could not check, or did not: the contacts, buried ties and metals of the six cells (not this round's
question); the plates of `eof_ol` under rail G outside the master row; `eof_yi` and `eof_yg` outside the master
row beyond cuts, `cellcheck.py` and low-zoom views; the full `tools/tla_r16.py` run (only `--channels`).

Round 16 (at dc61d439): no findings that change a connection.

### Round 17 (thirteenth run): full review of a batch of four re-read pieces (R23), 2026-12-30

One fresh Fable 5.2 agent, started by the coordinating session from this run's brief
(`cache/scratch/larr/brief-17.md`, unchanged; an agent of a run cannot start one here), on commit 920913a7; its
report came back unedited. Pieces: A `larr_mainv`'s pull-down at fourteen copies; B `ral_cell`'s two pull-downs at
the rail in `mal`'s fourteen copies; C `bl0`'s four gates; D the rail gates of `ur`'s copy of `wl_ckgen`. Told to
suspect: A, text profiles with one view of the master, the 25 px gap east of the rail (the chip-2 stripped shot
does not decide in m10-m13), the line at the rail's west edge (trap 2), the turned copies; B, flank strips of
12-16 px read in chip 2 only, whether `rst_ma`'s row ends at x 2581-2584; C, the field south-west of the row y
14687 (red over green by 20 in the stripped shot); D, read from text only, the rows under the thin metals (trap 47).

Checked and found correct (images in `cache/scratch/larr/review-17/`): A at all fourteen copies (3x montages in
three shots, 4x of m0): the west line is an outline at every copy (8-16 px under red 96, more where a dark
feature lies in the window) with field beyond, the east gap is field (olive strip in the clean shot where
`mdat`'s band has the dark bar), m5's red over green west of the rail is residue. B at all fourteen (2.9x
montages in the metal and clean shots, 4x of m0): `rst_ma`'s row ends in a cap at x about 2585, the hold strip
runs past it uncrossed, plain ground west of the U's bar. C (4-5.5x): the three boxes' west line at x 2579-2580 in
three shots; the field south of row y 14687 reads +28 in the stripped shot as the neighbouring field pockets do
(+16 to +24), khaki in the clean shot against green on the box; `t258`'s notches are field. D: `t134`, `t148`,
`t137`, `t140` have no second patch (`t145` on its south flank only); `t139`, `t140` and `t143` end at the line x
about 2632, which confirms the note on `t143`.

Could not check: the cell's master in `wl`; A and B at 4x at every copy (montages and numbers instead; B's
stripped-shot montages not viewed); the north flank of row y 14687 west of x 2578; anything west of x 2540.

Finding, one, **geometry only** (no connection changes), confirmed by the tracer: the two U gates of `wl_ckgen`'s
copy (`t138`, `t144`) do not cross field in the gap east of the rail: the `vss` row runs on there as a closed box
(x about 2665-2684, y 7014-7036 and y 7402-7437) that no file draws, so each channel is one patch about 20 and 14
px wider than drawn; the clean shot's "line at x 2669-2670" was the margin bar. Checked: `wl_edges.py col 2675`
(closing lines at y 7014 and y 7439), the rail-edge line 4 px wide on those rows against 8 px or more over field,
view `cache/scratch/larr/r13_t138e.png`, and the same box at the cell's master (`col 11503`). Outcome: piece D's
bullet corrected where it stands; the geometry is `trace/wl.txt`'s cell, outside this claim, and is proposed to
`wl` in the handoff with the sliver at band Gq. No trace file changed in this run, before or after the round:
`tools/t.sh larr sameconn.py 920913a7`: `connections identical`; `.venv/bin/python tools/sameconn.py 920913a7`:
`connections identical`.

Round 17 (at 920913a7): no findings that change a connection.

## Not done

Nothing with a transistor is known to be left in the region (2400-4780 x 6450-18550), and no Re-read item
that names `larr` is open here: R6, R22, R50, R73, R74 and R75 are done for the lower rows, the gaps and the
rails (ninth and tenth runs), R66 and R71 for `larr_bit` and `larr_lat` (ninth run), R11 for this file (eleventh run, 2026-12-24),
R16 for `eof`'s 140 channels in the east column (twelfth run, 2026-12-26; R16's other regions are other
prefixes': `tools/bc2_r16eof.py` lists them, next `tr1` 56, `bc1` 41, `bc3` 29), and R23 for the left column's
rail x 2606-2659 from y 6700 to its foot (thirteenth run, 2026-12-30). What is left is small:

- Leads from `tools/rdp3_r11.py --file larr --on` in the master row, not in `tools/padjoin.py`'s list and not
  read in the eleventh run (each a drawn metal with 25 px or more without bright metal before its pad in both
  chips; the cells were reviewed in full in rounds 12 and 13): (3080,11650) arm south, (3182,11863) arm east,
  (3560,11567) arm east, (3736,11726) arms east and south, (3907,11955) arm north.
- Geometry only: `C 3330,11890` (rail E to the hold plate's tab) and `C 3152,11573` (rail B to load L1) are
  5-6 px off their holes ((3324,11895), (3147,11577)).
- R11's one weak place: the L0 metal over y 15160-15180, north of the pad (2903,15187), has no bright body in
  either metal shot (round 15, "Could not check"); the pad is joined to the line on its south side whatever
  that stretch is, and a break there would cut the line north of the pad, not the pad from it.

- Rail E's trunk north of the array up to a pad, and the VCC rail of the left column north of y 6719 (two
  gaps, y 6461-6499 and y 6547-6719, where it meets `tla`'s and `ur`'s metal): supply metal in `ur`'s and
  `tla`'s regions. Both left-column rails south of y 18793 are outside the region.
- Geometry only: in rows s10-s13 the all-ones neck is drawn 20 px longer than its stub (to x 2905; the stub
  ends at x about 2926), because the cell is shared with the rows that have the contact.
- Records: `ports.d/larr.txt` holds the third to sixth runs' ports; the first runs' Ports table is not in it.
  Nothing is open behind that: the six Vm lines are drawn on from their feet by `bl1` under the same names
  (`mac_clr` = NOT `rst_n`, `mac_ld` = NOT `mac_cnt`, ...), the rails are supplies, and `tools/openports.py
  --prefix larr` lists no open end.

Not work (looked at in the seventh, ninth and tenth runs, views `cache/scratch/larr/r7_*.png`, `r9_*.png`,
`r10_below_w.png`, `r10_below_e.png`): the bundle's driver-input tracks x 2157-2251 are drawn by `mal`; the
nine upper rows are `ur`'s (done) and the left column beside them is drawn (`tl1`, `tla`, `ur`); x 4320-4780, y
6690-8370 is `urch`'s metal channel; x 4440-4780, y 10290-10900 is field with drawn metals; the Queue row's
group (4), x 4200-4720, y 11040-11260, is row s0's reload latch (third run); x 3900-4780 of the fourteen rows
and of the gaps holds only field and drawn rows (`tools/undrawn.py 3900 10990 4780 18140 --cell 110 --near
15`: x 4230-4340 and x 4670-4780 are wide metal and field in every row); the diffusion band north of H3 east
of rail E in each gap is the band of g6 of the row above, drawn since the first run; **the channel below the
array inside the region** (x 2400-4780, y 18130-18550; `tools/undrawn.py 2400 18060 4780 18550 --cell 70
--near 15` and the two views with every trace outlined): west of x 3850 field, the rails' and Vm lines' feet
and rail E's strip to Vm4, all drawn; east of it `bl1`'s six rows with their hops and contacts, all drawn.

## Earlier readings of x 3900-4720 (first two runs, never drawn by `larr`)

`eof` has since drawn most of this column (`notes/blocks/eof.md`); kept as the record of what was seen.

Readings, master coordinates:
  Y's diffusion (3899-3926 x 11775-11890) ends at the top in a buried contact
  (U-shaped box 3901-3939 x 11772-11800) onto a poly that runs up 3915-3933, right
  along y 11705-11737 and up again 3949-3974 to a block at y 11660-11697. Z's strip
  (y 11913-11933) turns down at x 3950-3972 and leaves the row at the bottom. A poly
  pad 3945-3985 x 11832-11870 has a metal contact (3958,11847); its metal is a segment
  x 3949-3966 that runs down across the row boundary to about y 11765 of the next row.
  A second load block 3882-3919 x 11600-11668 on the same VCC box as X2's, buried
  contact 3900-3934 x 11682-11700. Rail F (x 3999-4045) has four contacts on one wide
  diffusion (4002-4050 x 11690-11845) with wide gates on its right (x 4054-4090):
  a driver. Views: `u4.png`, `m4.png`, `z6.png` in the scratch folder.
  More, from `u4b.png`, `u5.png`, `z7.png`: Z's diffusion turns right along the bottom
  of the row (y 11939-11963) to at least x 4145. The poly that Y ends on (via the
  U-shaped buried contact) is one piece: up 3915-3933, right y 11705-11737, block
  3950-3976 x 11659-11700 (measured bright = on thin oxide), right y 11659-11676 to
  x 4024, up to y 11626. Left of the block is the output node of the second load
  (3921-3950 x 11618-11695), and a diffusion band y 11642-11657 runs from that node to
  rail F's wide diffusion: Y's poly crosses it at 4000-4024. Believed: an inverter of
  Y on rail F (rail F then VSS). The metal segment x 3949-3966 from the pad contact
  3958,11847 passes over Z's band at 3958,11955 (a contact there is likely but not
  certain: clean shot 165/163/105 on half of the 24 px band) and ends at y 11738 of
  the next row without a visible contact. `larr_ld` and H3 both run on past x 4277.
  Right of rail F: wide poly 4052-4098 x 11592-11680 and 4052-4098 x 11755-11845
  (inner box 4072-4095 x 11777-11803), the strap's diffusion 4092-4147 x 11604-11652
  (contact 4116,11633), a gate 4096-4121 x 11658-11774 under the strap, a poly in the
  open gap x 4151-4162 the full height of the row, rail G's diffusion 4188-4225 x
  11619-11915 (contact 4197,11885). Two passes did not give a circuit here;
  it needs 4x views in three layers, about ten of them.

## Corrections (fifth run, 2026-12-19)

- `trace/larr.txt`, cell `larr_top_n`, H1 (`P 2860,11511 x3012`): in row s3 the poly comes from the left column
  one track lower (y 12475-12495) and steps up to the cell's line only under the L0 metal x 2880-2900, so the
  instance's first 20 px (x 2860-2880, y 12455-12475) lie on field. The same net either way; the piece is in
  the cell and is left. Rows s1, s2, s4 and s5 were looked at and fit ("The source lines of m0-m4").
- "Bit numbering", "At s5 a poly stands at x 2848-2862 beside the row over the whole height looked at": it is
  m4's column, the west end of line H of s5 on its way north to the row y 13167-13190.

## Corrections (coordinator, from the handoffs of 2026-11-19, second batch)

- Rows that enter the region at its east edge x 4780 (`busl`, pieces `h8` and `ch1`; `larr` draws nothing
  east of x 3900):
  - eight **diffusion** rows at y 11338, 11815, 12291, 12768, 13247, 13725, 14202, 14894 carrying
    `cdp3_hw_c7` .. `cdp3_hw_c0` (NOT q1 of `cdp3`'s register row H, bit by bit; driven in `cdp3`);
  - seven **poly** rows at y 11488, 11922, 12442, 12984, 13397, 13874, 14351 carrying `mac0` ..
    `mac6` (each is also `cdp4`'s row C latch input of that slice; which end drives is not known);
    an eighth, y 15042 with its east end pad (5365,15042), carries `mac7` once the last 45 px of
    its track are drawn (south of `busl`'s region).

## Corrections (coordinator, from the handoffs of 2026-11-20, `bl0`)

- "`larr_l0_g0` ... its connection to anything else was not found": it leaves the box of its contact
  (2893,14114) west as a **diffusion** wire y 14105-14122, under both rails of the left column, to a
  buried contact (2513-2545, 14100-14125), and is one input of the NOR `bl0_w14308` =
  NOT(`larr_l0_g0` OR `lpstb_nres`) (`notes/blocks/bl0.md`, piece `g1`; two reviews).
- "Carry-in of s7 (`larr_cin_s7`) arrives as poly from the left column along y 14566": its driver is an
  inverter of `bl0_w14308` in the left column (x 2520-2835, y 14633-14757; piece `s7`):
  `larr_cin_s7` = `larr_l0_g0` OR `lpstb_nres`.
- "whatever conditions it on the carry into group 1 must hang on that line in the left column": found.
  `larr_l0_g1` is pulled to vss by a transistor (x 2689-2760, y 14467-14494) gated by `bl0_w14308`, whose
  drain reaches the contact (2892,14523) by a diffusion strip under the vcc rail.
- Gap 1's "horizontal poly bands": the band y 14425-14447 is `lpstb_nres` (high while LPSTB is high and
  RES is low), from a pad (4867,14436) in the left bus field to the left column. The others are not read
  (re-read item R50: one of this cell's rows was diffusion).
- The left column's rails here are vss x 2605-2655 and vcc x 2783-2832 (by the loads, as `tla`, `tl1` and
  `ur` have them further north). The pull-ups of `larr_l0_g0` and `larr_l0_g1` are still not found.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- Inventory, "4250-4720: separate cell per row", and Not done, "Rest of the lower row, x 3900-4720": drawn by
  `eof` runs 39-48 in every one of the fourteen lower rows: the line's pass transistor (`eof_ld`), the two-way
  selector (`eof_mx`), two depletion loads (`eof_ol`), their pull-downs (`eof_pd`), an inverter of Y
  (`eof_yi`), a pull-down on Y (`eof_yg`). Readings superseded: "a poly in the open gap x 4151-4162 the full
  height of the row" is two polys, each the stem of a load plate under rail G's west edge, and the column x
  4152-4164 from about y 11612 to a foot at y 12006 is one poly with H3 of the row below and with the
  selector's band; "rail G's diffusion 4188-4225 x 11619-11915 (contact 4197,11885)" is the loads' supply
  diffusion; "the strap's diffusion 4092-4147 x 11604-11652 (contact 4116,11633)" is the upper load's west
  node, and the strap ends in the south on a second contact (4118,11928). The two wide polys x 4052-4098 and
  the gate under the strap are one poly, the gate of two pull-downs; the inner box is the tip of the compared
  line's diffusion. "Believed: an inverter of Y on rail F" is traced; Y's diffusion is wider at the top (x
  3896-3956, y 11770-11824) and carries a second transistor (a pull-down gated by `mac_clr_y`).
- Rails: rail G (x 4172-4218) is `vcc` (one metal with `ur`'s `vcc` metal x 4128-4172); rail F is `vss` (one
  metal with `ur`'s `vss` metal).
- The list of vertical metals, "a line 4336-4357", and the thin metal x 4510-4527: `eof_gb` and `eof_ga`, the
  selector's two select lines, each one metal from a free end at y 11046-11048 to the array's foot.
- Ports and `trace/larr.txt`'s comment ("H3 ... drawn to x 4100, seen to x 4277, goes on right ... its source
  is in the cells at x > 4250"): H3 ends on the column's foot at x 4152; what was seen to x 4277 is the
  selector's band beyond the column. **Line H is the compared line of the row above** (`mac#`, eleven rows firm; AMB-054); it is driven in the east cell (the load and pull-down above) and
  read by the selector.
- Ambiguities, "Line H under rail E", candidate (b) (a contact from rail E ties H to VSS; "the more likely"):
  with these joins (b) would ground eleven of the fourteen lines that `cdp4` compares with R14 and R15, so
  (a), H a signal, is the reading to keep. Nothing was read under rail E.
- "The metal segment ... ends at y 11738 of the next row without a visible contact" / "its metal is a segment
  x 3949-3966 that runs down across the row boundary": one metal through all fourteen rows, `mac_clr_y`, from a
  free end (3957,11047) to a pad (3957,18255) below the array. It passes over Z's band at (3958,11955) without
  contact in every row.
- `trace/larr.txt`, the comment on Vm6 ("Ends on a contact at 3913,18207 (not followed)"): seen in passing by
  `eof` run 48, not read: Vm6 has a second pad at about (3912,18070), and its end pad is at about
  (3915,18208).

## Corrections (coordinator, from the handoffs of `tl1` runs 6-8, 2026-11-29)

- The left column's thin metal on the track x 2690-2705 is the MA force line, `rst_ma` = NOT `rst_n`, drawn
  in `trace/tl1.txt` from a pad (2697,7780) to its end (2699,18731), with a detour west at y 13852-14785 (thin
  metal x 2279-2292). It is not the left column's ground (as `tla` run 12 had it beside `clk_tl`'s driver). The
  track carries three metals end to end: `lc_ck_s` to y 7724, this line, and this line again from y 14785.
- Undrawn by any package, seen by `tl1` runs 7-8 (left for this package): east of the line, a small unit (an open
  poly box and a bright box east of the line; `cache/scratch/tl1/review-7/u3.png`) at x 2664-2760, 267-317 px south
  of each MA copy's force pad (y 8498-8549, 9105-9156, 9714-9764, 10320-10371, 10971-11021, 11578-11628,
  12380-12432, 13075-13126, 13726-13776, 15850-15902, 16545-16595) and, turned over with the copies, 317-267 px north
  of the pad rows of m11-m13 (y 16881-16931, 17531-17581, 18182-18232); at y 10300-10380 and 11540-11640 no package
  has any shape but the force line; thin metals crossing the detour's rows at x 2320-2333 (to a pad (2325,13893) on
  a poly row y 13885-13900), 2365-2378, 2410-2423, 2452-2465 at y 13850 and at x about 2372 and 2416 at y 14785;
  the wide rail x 2608-2658 at y 13850 (`bl0` draws it from y 14560) and its L-shaped arm y 18777-18822 below copy
  m13, where the rail turns east.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- "Carry-in of s0 (`larr_cin_s0`) ... turns up, not followed" and its Ports row: followed (`ur` run 2, 2026-12-12). It ends on a depletion load at
  (2852,10611) and nothing else: **the carry into row s0, and into `ur`'s `sl0`, is one constant 1**, firm. The argument that a contact would ground it
  stands. The lobe `M 3105,10984:3178,11022` runs into the chain poly's north edge without a contact.
- Geometry (not edited; `ur`'s review round 4): rail A is drawn from y 10900 at x 2955-3003, where no metal lies north of y ~11003; rail B is drawn at
  x 3112-3148, its metal down to y ~11035 is x 3088-3135; rail H (x 4259-4301) is not drawn, its top is the west end of `ur`'s band y 10945-10997.
- Undrawn: the gate group x 4200-4720, y 11040-11260 (contacts about (4665,11065), (4662,11130)); row `larr` (continue), group (4). `rst_b`'s
  pull-down column x 4245-4500, y 8656-10950, partly in this region, is `ur`'s.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Ports, "Believed function: Vm2 = count, Vm3 = load", and "the phase relation of Vm2/Vm3 against Vm5/Vm6 [is] open": traced (`bl1`, 2026-12-17, firm).
  `mac_clr` (clear) = NOT `rst_n`, `mac_cnt` (count) = `rst_lat`'s sense four inverters late, `mac_ld` (load) = NOT `mac_cnt`; Vm5 and Vm6 are two
  non-overlapping phases of `ck_out`.
- The VCC rail x 3823-3873 ends at y 18348 (it had been drawn to y 18525, across Vm2 and Vm3; fa34763e), turns east (plate y 18296-18348) and reaches the
  band at the core's foot on x 3931-4004. That band (y 18518-18733) is VCC; the one below it (y 18773-18826) is VSS (`padring` run 4).
- The entry above of 2026-12-12/17 that lists rails A, B and H and "Undrawn: the gate group x 4200-4720, y 11040-11260": all done (runs 3 and 10); the group is
  row s0's reload latch.
- Rail B's foot (`padring` run 4: at y 18300-18508 the metal is x 3131-3180): settled by run 10's `tools/larr_railw.py`.
- For the record (round 2): rail F's metal has a dim stripe (x 4016-4032, master y 11572-11586) in rows s7 and s10 in both chips; not a contact.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- "The two rails of the left column": `mal` draws both at full length now (run 3); this block's stretches lie under them (harmless).
- Geometry, not changed: `M 2770,18520:4780,18550` (the sliver of the VCC band) starts 11 px west of the VCC rail's west edge, x 2781, where there is no metal; the band's
  west end is x 2780. It joins nothing (`mal` run 3's reviewer).
