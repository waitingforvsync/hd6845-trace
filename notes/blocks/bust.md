# bust: the bus between the central datapath and the right datapath (queue: bustop)

## Status

Wiring only, no transistors (`trace/bust.txt`). Drawn: twelve of the fourteen lines of `cdp1`'s big channel from its east
edge (x 10845) through the cross-under x 11230-11700 and east as metal to their ends at x 12000-16926, with the east ends
joined to what they feed (`sl_eq_r5`, `db_b0`-`db_b7`; the thirteenth line, `c4l3`, is `r9m`'s, and `hsw_eq_r3`'s poly
south of its end is `eof`'s); `amr` c0's two lines (`db_b4`, `c4l0`); west of `cdp1` the fan of four rows x 7800-8345
(`c4l0`-`c4l3`), `db_b6`'s row y 5024 and the two rows across the crossing field x 6447-6970; the right datapath's routing
zone y 9080-9600 (data bits 0-6). No `?` item.

Run 2 (2026-12-27): Re-read item R13 over every poly stretch of this file ("Run 2" below: the west fan, the crossing-field
rows, the cross-under, `amr` c0's two polys, the nine east-end columns, the two hops under the VCC rails at y 6826 and the
routing zone's rows and columns): every row and column is on the net it is drawn on, and no row steps a track but in the
fan, where each of the four steps one as drawn since 2026-11-17, and at bit 5's step in the routing zone, also as drawn.
Eight stretches were redrawn onto their poly (6-25 px) and three pads moved onto their rings (geometry only). R13 is
finished for this file.

## Route and order

**Names (refresh 2026-11-17).** The data bus lines are now one name per bit, `db_b0`..`db_b7`. The tables below were written when the central datapath's slice lines and the right datapath's `ubus`/`rbus` lines had names of their own; where a row now shows the same name on both sides, read the left as the line of the slice it names and the right as its continuation in the right datapath.

West of the staircase each line is poly; it drops about 65 px by a 45-degree diagonal
under the wide supply metal (lower lines further west, so no two cross) and comes up on a
pad at x 11655 or 11697 (alternating). **Since poly lines cannot cross, the order is the
mapping**; every line was also followed by eye at 1.35x and 2.5x in the clean shot
(`cache/scratch/bust/xu.png`, `dg1.png`, `dg2.png`), and the pads checked at 3x in both
metal shots (`pe.png`: they are separate from the wide metal, which the follower's
default gap bridges). East of the staircase: metal, `tools/follow.py` from each pad,
2,000-5,250 px; the lower eight step down one track at x 13200-13525 (`jog.png`).

| cdp1 line (x 10845) | metal y | east end | joined to |
|---|---|---|---|
| `c4l1` | 4655 | 12000 | `amr` c1's outer line, an input (`c4l1`; alias of `c4l1`); drop seen end to end at 3x (`c0a.png`) |
| `cdp1_l4632` (old name) | 4697 | 12390 | `amr` c2's outer line, an input (`c4l2`; `amr_ob_c2` (old name)) |
| `cdp1_l4676` (old name) | 4740 | 12782 | `amr` c3's outer line, an input (`c4l3`; drawn by `r9m`) |
| `sl_eq_r5` | 4787 | pad (13540,4787) | **R5's match**: poly south to `rdp1`'s poly x 13533-13556 from y 5450 (alias of `sl_eq_r5`) |
| `db_b0` | 4830 / 4850 | pad (13715,4850) | **`db_b0`**: poly south at x 13706 to a pad (13705,5628) (it ends there, above `rdp1`'s eq-line load), metal west along y 5632 and down as `db_b0` (2.7x in four shots, `c5.png`; follower) |
| `db_b1` | 4873 / 4894 | 13848 | **`db_b1`** (poly x 13845 to the data line's top, 5635) |
| `db_b2` | 4916 / 4937 | 14238 | **`db_b2`** |
| `db_b3` | 4959 / 4981 | 14630 | **`db_b3`** |
| `db_b4` | 5002 / 5024 | 15020 | **`db_b4`** |
| `db_b5` | 5045 / 5068 | 15280 | `amr` c1's inner line (data bit 5 into R3); **`db_b5`**: poly to a pad (15275,5628), metal down x 15277 to a pad (15277,6826), poly east under the VCC rail to a pad (15405,6826), `db_b5`'s metal south (3x, `b5.png`) |
| `hsw_eq_r3` | 5088 / 5110 | 15584 | a poly south at x 15580 (not drawn) |
| `db_b6` | 5131 / 5153 | 16146 | `amr` c2's inner line (data bit 6 into R3); **`db_b6`**: poly to a pad (16146,5625), metal down x 16144 and west to a pad (16012,6825), poly west under the VCC rail to a pad (15882,6825), metal to `db_b6` (2.5x, `b6.png`) |
| `db_b7` | 5175 / 5196 | 16926 | `amr` c3's inner line (data bit 7 into R3); **`db_b7`**: poly to a pad (16922,5625), metal down x 16926, west to x 16839 and south: the through line on slice s7's strap track that `rdp2`/`rdp3` already identified as `db_b7`'s branch "to the upper array" (drawn from y 9440) |

## What this establishes

- **The data bus bit order of the central datapath**: `cdp1`'s slice bit lines are the
  right datapath's data lines, slice 4 = `db_b1`, slice 3 = `db_b2`, slice 2 =
  `db_b3`, slice 1 = `db_b4` (firm geometry, `tools/unsure.py` does not list them).
  slice 5 = `db_b0` and slice 0 = `db_b5`. That is slice = 5 - bit, the order the glossary already gives
  for R9's comparator
  (`cdp1_b#_b`, "# = 5 minus the bit"). So R8's and R9's bits can be named.
- **R5's match** (vertical total adjust: scan line = R5) leaves the right datapath north
  and runs west on `sl_eq_r5`, through the central datapath's channel unbroken
  (`cdp1` found no contact on it), towards the west logic. Where it is used: not
  followed west of x 8340.
- **`amr`'s lines on the bus** (corrected 2026-11-17 by the trace of `amr`'s slice,
  `notes/blocks/amr.md`): the four outer lines `c4l0`, `c4l1`, `c4l2`,
  `c4l3` are **inputs** to `amr` (each ends on two gate contacts there), the 4-bit value
  compared with R3 bits 4-7; they are driven from the west, source not found. The inner
  lines are data bits 4-7, written into R3. The earlier text here called both outputs.

## Not done

1. `ports.d/bust.txt` does not exist yet (the file was traced before ports files): about 45 wire ends, most of them joined to
   `cdp1`, `rdp1`, `amr`, `amrw`, `rdp2`, `rdp3`, `tc1` and `eof`.
2. Geometry left as it is (each drawn poly overlaps its band; "Run 2"): nine diagonals of the cross-under are drawn 0-8 px
   west of their bands' centre lines (piece C); the east-end columns x 13845 and x 16924 are 4 and 5 px west of theirs
   (piece E); in the routing zone the contacts `C 13842,9398`, `C 15402,9310` and `C 15018,9352` are 6-8 px off their
   rings' centres (about (13846,9404), (15408,9317), (15012,9356); review round 2), each box still over its hole.

Nothing else is open in this file: Re-read item R13 is finished for it (run 2), and it has no `?` item.

## A problem found in `rdp1`'s trace (fix proposed as its own commit)

`rdp1` drew the VCC rail x 13600 from y 5560; the metal shots show no metal there above
y 5650 (`rail.png`, `c5b.png`): it starts at about y 5655. The overhang shorted VCC to the
metal from the bit-0 line's pad to its continuation (y 5632), and the extraction reported it. The
one-line fix to `trace/rdp1.txt` is a separate commit so it can be reviewed on its own.

With `db_b5` joined, the extraction shows one net writing R8's slice-0 bit (`wr_r8`)
and bit 5 of R7, R6 and R4 (`wr_r7`, `wr_r6`, `wr_r4`): one data bus line across the
chip, as expected.

With bits 6 and 7 joined: `db_b6` writes bit 6 of R7, R6, R4 and `db_b7`
writes bit 7 of R0, R1, R2 and R8's row-A slice 2 (which is therefore R8 bit 7, a cursor
skew bit). The eight data lines now joined across the chip:

| Data bit | central datapath line | right datapath |
|---|---|---|
| 0 | `db_b0` (slice 5) | `db_b0` |
| 1 | `db_b1` (slice 4) | `db_b1` |
| 2 | `db_b2` (slice 3) | `db_b2` |
| 3 | `db_b3` (slice 2, row C) | `db_b3` |
| 4 | `db_b4` (slice 1) | `db_b4` |
| 5 | `db_b5` (slice 0, row A) | `db_b5` |
| 6 | `db_b6` (slice 3, row A) = `db_b6` (enters from the west) | `db_b6` |
| 7 | `db_b7` (slice 2, row A) | `db_b7` |

`amr`'s inner lines take bits 5, 6 and 7 (c1, c2, c3) into R3's high nibble.

## West of the central datapath (corrected 2026-11-17 07:15)

The through-lines leave `cdp1`'s west edge (x 8340) as poly. **Between x 8215 and 8345
every row steps down one track** by nested L's (vertical legs at x 8337, 8297, 8262,
8230; 3x in both stripped shots, `stair2.png`, and `stair.png` at 2.1x). (Corrected 2026-12-27, run 2: the legs are at
x 8362, 8319, 8275 and 8233, east of the metal x 8195-8220, and the step ends at x 8375; the drawing had three of them 13-25 px
west of the poly. The same four rows in the same order.) The first
drawing ran them straight, which put every west pad on the line one track too high; an
independent review of `r9m-route` found the step, and this was redrawn and checked by
overlay (`rv_bust/fixstair.png` in the reviewer worktree). The rows west of the step end
on a staircase of pads at x 7810-7860, from which metals run west:

| cdp1 line (east of the step) | west row, pad | metal west | `amr` |
|---|---|---|---|
| `c4l0` | y 4500, pad about (7860,4500) | not followed | c0 outer |
| `c4l1` | y 4547, pad (7810,4547) | west to x 7532, south to (7535,4619), end not looked at | c1 outer |
| `c4l2` | y 4592, pad (7848,4592) | west, south, west along y 4657 to (6913,4658), across the crossing field | c2 outer |
| `c4l3` | y 4635, pad (7830,4635) | west, south, west along y 4704 to (6921,4699), across the crossing field | c3 outer |
| (none) | y 4676, pad (7855,4676) | `r9m`'s `sl_eq_r5_n`; the row turns south near x 8190 | - |

`sl_eq_r5` (R5's match): not drawn west of `cdp1` (a straight guess crossed `ras`
geometry; with the step, it probably comes from the row that turns south at x 8190 or
the pad near (8245,4718): to be read).

### Across the crossing field to the top-left logic

The two metals that reach the crossing field under the three rails (x 6450-6960) end on
pads at matching y on both sides: (6960,4655)/(6460,4657) and (6923,4695)/(6470,4702)
(3.4x, `cfe.png`; `hop3.png`). The polys across are drawn `?P` (not seen end to end).
West of it they run along y 4660 / 4702, south along x 5972 / 6016, and end on contacts
onto poly pads (5885,5893) and (5922,5935) into the untraced top-left logic (2.7x,
`we.png`). So **`amr` c2's and c3's outer lines** (by the corrected mapping; inputs, the counter `c4l`) come from the
top-left logic near (5900,5900); c1's ends at (7535,4619) (not looked at) and c0's west
end is not followed. None of them is `ra_eq_r9` (that is R9's match:
`notes/blocks/r9m.md`, correction).

## `amr`'s slice c0: its two lines drawn (inputs: see `notes/blocks/amr.md`)

c0's top contacts are at (11523,5585) and (11607,5585), each with a metal down the slice
to y 6302-6312 as in c1-c3 (follower; 3x, `cache/scratch/bust/c0t.png`). Its polys run
north, 45 degrees north-east under the supply metal, and north beside the staircase
(overlay at 1x on the clean shot, `c0ov.png`):

- **inner output** -> along x 11740 to a contact (11738,5000) on the bus metal y 5002,
  i.e. **data bit 4** (`db_b4`) (4x in four shots, `c0e.png`);
- **outer output** -> along x 11786, 45 degrees north-west to (11656,4544) (corrected 2026-12-27: the
  diagonal leaves x 11786 at y 4674; the first drawing had y 4664 and (11666,4544)), and west as
  **`c4l0`**, the top through-line. It passes `rab`'s bit-0 pad with a dark edge
  between them (5x, `c0c.png`): `rax_o0` has no second driver.

So all four of `amr`'s slices put an outer output on a through-line into the west logic
(c0 `c4l0`, c1 `c4l1`, c2 `c4l2`, c3 `c4l3`), and an
inner output on a data bus bit (c0 bit 4, c1 bit 5, c2 bit 6, c3 bit 7). Four slices,
data bits 4-7, and one result each to the west: the shape of a read-back or comparison
unit on the upper nibble. That's a guess from the wiring; the slice is not traced.

## Check: the register widths the data bus now gives

`tools/bust_fanout.py` lists, from the extraction, the write strobes of the register bits
on each data line (merged tree, 2026-11-17):

| Data line | Written into |
|---|---|
| bit 0, bit 1, bit 4 | R4, R5, R6, R7, R8, R9 |
| bit 2, bit 3 | R4, R5, R6, R7, R9 |
| bit 5 | R4, R6, R7, R8 |
| bit 6 | R4, R6, R7 |
| bit 7 | R0, R1, R2, R8 |
| `db_b6` (not yet joined to a data line) | R8 |

(R0-R2 bits 0-6 are on `rbus`, which `rdp2`/`rdp3` traced; R10-R15 are not yet on these
lines.) This is exactly the datasheet's layout, and nothing in the trace assumed it:
R5 and R9 are 5 bits (0-4), R4, R6 and R7 are 7 bits (0-6), and R8 has bits 0, 1, 4, 5, 7
plus the bit line of row A's slice 3, so **that line is data bit 6 and row A's slice 3 is R8 bit 6** (the datasheet's R8 is bits 0-1, 4-5,
6-7). **Prediction**: that bit line joins the write-line link y 5024 (bit 6) somewhere west of the central
datapath (it leaves `cdp1` towards `tc1`, as `db_b6`).

**Confirmed** (same session): `db_b6`'s metal runs on south along x 8075 and has a contact
(8078,5020) on the poly y 5024 that enters `cdp1` from the west as `db_b6` (3x,
`lw2w.png`; ring in the metal shot; the poly band continuous to x 8340 in the chip-2
stripped shot, column profiles at x 8110, 8240, 8310). Drawn; firm (`tools/unsure.py`
does not list it). Bit 6 now writes R4, R6, R7 and R8. The bit-6 group's canonical
name was settled by `zz_joins.txt`; since the refresh it is `db_b6`.

Hence the central datapath rows: **R8 = row A**, slice 5 bit 0, slice 4 bit 1, slice 1
bit 4, slice 0 bit 5, slice 3 bit 6 (by the above), slice 2 bit 7; **R9 = row C**,
slice 5 bit 0 ... slice 1 bit 4. That settles the bit order the "rename" package was
waiting for.

## The right datapath's routing zone (y 9080-9600), where `ubus` meets `rbus`

R0-R2's bits 0-6 are on `db_b0`..`b6` (lower right array, `rdp2`/`rdp3`); the upper
array's are `db_b0`..`b6`. `rbus_bk` sits at the x of `ubus_b(k+2)`: each line shifts
two slices (781 px) east across `rdp2`'s untraced routing zone. Ends (tools/follow.py):

| Bit | `ubus` x, end going south | `rbus` x, top going north | Route (drawn) |
|---|---|---|---|
| 0 | 13455, 9168 | 14235, 9444 | contact (13455,9163), poly down x 13455 under the wide band y 9225-9275 to (13455,9313), metal down x 13452 to (13455,9578), poly east along y 9578, north on x 13866 (outermost nested L), east along y 9445 to the top contact (14238,9445) (`b0_w2.png`, `b0_z2.png`-`b0_z4.png`, `b0_ov.png`) |
| 1 | 13845, 9104 | 14625, 9400 | contact (13842,9102), poly down to (13845,9230), thin metal down through the rows to (13842,9398), poly east along y 9400 to the top contact (four shots at 2.2x, `b1m.png`; `b1r.png`) |
| 2 | 14235, 9104 | 15016, 9356 | contact (14240,9100), poly east along y 9100 to (14862,9097), thin metal down x 14863 to (14862,9355), poly east to the top contact (`b2r.png`, `b2m.png`) |
| 3 | 14625, 9320 | 15406 | contact (14625,9315), poly east along y 9310 to (15402,9310), the top of the metal x 15406 down to `db_b3` (`b3r.png`, `b3a.png`) |
| 4 | 15016, 9276 | 15796 | contact (15018,9272), poly east along y 9270 to (15790,9272) (4x, `b4c.png`), metal x 15796 down to `db_b4` |
| 5 | 15406, 9234 | 16187, 9268 | contact (15407,9232), poly east, step down at x 15838 (3.5x, `b5s.png`), east along y 9266 to the top contact |
| 6 | 15796, 9104 | 16577, 9096 | contact (15795,9100), poly along y 9100 to the top contact (`b6r.png`) |

Each crossing's metal stretches were checked with the follower's metal test in both metal
shots (the only gaps are 5-17 px poly crossings and contact rings). The `rbus` lines are
already named by bit (`rdp3`), so a wrong crossing would show as a name clash in the
extraction; none did. **`tools/bust_fanout.py` now gives, for bits 0-7, the
datasheet's registers** (for bits 0-3 a lower bound, see the review notes below): bit 0, 1 and 4 R0-R2, R4-R9; bit 2 and 3 R0-R2, R4-R7, R9 (no R8);
bit 5 and 6 R0-R2, R4, R6-R8; bit 7 R0-R2, R8.

**Bit 0** (drawn 2026-11-17, after the first review round): the route is in the table. The
earlier reading that `db_b0`'s row turns south "near x 13890" took the second nested L;
the chip-2 shot at 2.2x (`b0_z2.png`) shows three nested L's whose verticals are at
x 13860, 13895 and 13935, and the outermost (top row y 9445, vertical x 13860-13873) is the
one whose foot turns west as bit 0's row y 9578. Every poly stretch was read at 3x or more
(the drop under the wide band at 4.5x in two shots: straight, no track step), the metal
x 13452 with the metal test in both metal shots, and the join changes no transistor count.
The second row y 9615 (contacts (13560,9620) and (13842,9618)) is another net, as before.
With it, bit 0 writes R0-R2 and R4-R9, as the datasheet says (a lower bound: its row runs
on east, below). Independent review (2026-11-17) confirmed every stretch and the corner.

### Notes from the 2026-11-17 review on the routing zone and the fan-out check

- The poly rows of bits 0, 1, 2 and 3 do not end at the `rbus` top contacts: rows y 9445
  (past x 16100, review of bit 0 at 1-5x), 9400, 9358 and 9315 run on east past (14625,9400), (15014,9358) and (15410,9316), cross
  x 16839, and appear to reach further pads near x 16400-17030 (independent review, 0.7x
  only). Not drawn; the fan-out for bits 0-3 is therefore a lower bound.
- The register-width check cannot detect a swap of bits 1 and 4, 2 and 3, or 5 and 6
  (identical strobe sets); the order within those pairs rests on the geometry, which the
  review checked. "Exactly the datasheet" leaves out R3 (`wr_r3` reaches no data line yet).

**Correction (coordinator, from the 2026-11-17 handoffs).** Where this file calls `amr`'s lines outputs (the c0 section above,
"an outer output on a through-line into the west logic"), they are inputs: the outer lines are
the left array's 4-bit counter `c4l0`..`c4l3`, run from `urch`'s ends to the slices, and the inner
lines are data bits into R3's high nibble (`notes/blocks/amr.md`). c1's west end "(7535,4619)
(not looked at)" is a corner and goes on west (drawn in `trace/amrw.txt`). The two `?P` rows at
y 4657 and 4700 were seen end to end in both stripped shots by two reviews and can be made firm.

## Note (coordinator, from the handoffs of 2026-11-17/18)

From `tc2`'s review: the `?P` pads on rows y 4657 and y 4700 are drawn about 30 px off the
photographed pads (real: x ~6490 and ~6447); connectivity unaffected
(`cache/scratch/tc2/review-1/w1.png`).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `sl_eq_r5` (lines 50 and 113, and the comment in `trace/bust.txt`, line 191): its row y 4719 ends at
  x 8331 in a C-shaped poly that is the gate of an inverter (`eof`): `sl_eq_r5_n` = NOT `sl_eq_r5`. The row
  that turns south at x 8190 and the pad (8246,4716) are that inverter's output, not `sl_eq_r5`; the
  metal from the pad (7782,4766) is another net, not looked at.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- The table row `hsw_eq_r3` ("a poly south at x 15580 (not drawn)") and Not done 2: drawn by `eof` run 124. The
  metal ends on a pad (15580,5108); a poly column runs 560 px south under the supply metal into a buried-contact
  box (15573-15597, 5665-5690) on a neck of `rdp1`'s diffusion strip of the match: the line is `hsw_eq_r3`.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The two rows of `c4l2` and `c4l3` across the crossing field, "drawn `?P` (not seen end to end)" (lines 120-121, 229-236): firm since `amr`
  run 5 (2026-12-17, f620fa9c, R76), one poly each from pad to pad, with the pads at (6970,4655)/(6492,4655) and (6928,4698)/(6447,4699).

## Corrections (coordinator, from the handoff of `rdp3` run 5, 2026-12-26)

- The end of `db_b7`'s metal x 16839, "near y 12663, not looked at" (the comment in `trace/bust.txt`, now corrected): `rdp3` draws the same metal to y 12530, then a thin diagonal
  to (16603,12757) and south to the contact (16601,12830) on `db_b7`'s poly row; one metal. This file draws it 12 px wide; its edge lines are at x 16829 and x 16852
  (geometry, not changed).

## Run 2 (2026-12-27 08:03 +0000): Re-read item R13, the west fan, the crossing field, the cross-under, `amr` c0's polys

The item: a poly hop or cross-under under wide metal that looks straight at 2x may step one track (tracing guide, trap 10).
Each stretch was read by cuts (`tools/rab_cuts.py`, the clean shot unless a layer is named: the rows of its bundle across,
then each row or the gap centres between the rows lengthwise) and on views at 4x or more in both stripped shots. **Result:
every row is on the net it is drawn on; fourteen rows enter the cross-under and fourteen leave it in the same order; the
only rows that step a track are the four of the fan, as drawn. Six stretches lay 10-25 px off their poly and were redrawn
(geometry only).** Images in `cache/scratch/bust/` (`a_*.png` to `d_*.png`).

**Piece A, the fan west of `cdp1`** (x 7800-8375, y 4480-4700; `c4l0`-`c4l3`) **and `db_b6`'s row y 5024** (x 8078-8345).
- Across: `tools/rab_cuts.py v 4470 4700 3 7800 7830 ... 8400`: five rows at y 4500, 4544, 4588, 4632, 4676 in every cut
  from x 7880 to x 8180 (the fifth is `r9m`'s `sl_eq_r5_n`).
- Along: `tools/rab_cuts.py h 7780 8232 4 4480 4501 4522 4545 4566 4589 4610 4633 4654 --half 2`: the four rows read poly at
  every x from 7888 to 8232; the gap centres are pink under each metal (the clean shot's protected bands: x 7890-7918,
  7940-7995, 8062-8090, 8112-8170, 8195-8220) and green in the open, grey-khaki down the middle of the rail x 7950-7990
  (trap 1). `a_rows_w.png`, `a_rows_e.png` (4x, chip 2's stripped shot over the clean shot, x 7858-8226): four straight rows.
- The pads (7810,4547), (7848,4592), (7830,4635) and the pad of the row y 4500 lie in their outlines (`a_pads.png`, 3.6x,
  three shots, every trace outlined).
- **The nested L's lie in the open, east of the metal x 8195-8220** (`a_fan4.png`, 4x, both stripped shots): each row turns
  south and comes out one track lower, four in and four out, the outer L (row y 4500) furthest east. Edge lines of each leg
  in chip 2's stripped shot (`tools/px.py row Y X0 X1 2 acid,acid1b` at y 4522, 4566, 4610, 4655): x 8351 and 8374, 8308 and
  8331, 8264 and 8287, 8222 and 8244; the clean shot's bright body at x 8358-8362, 8314-8320, 8272-8276, 8230-8234. The legs
  were drawn at x 8337, 8297, 8262 and 8230: three of them 13-25 px west of the poly, on field. Redrawn at x 8362, 8319,
  8275, 8233 (`a_fan_ov.png` before, `a_fan_ov2.png` after, 3x, every trace outlined). `cdp1` begins its lines at x 8340:
  the first 10 px of its line y 4544 lie on the field between the second L's corner (x 8331) and the first L's foot (x 8351).
- `db_b6`'s row: `tools/rab_cuts.py v 4960 5080 3 8060 ... 8370` (one row at y 5020-5029 in every cut; the row y 5068 below
  it ends on the pad (8290,5068)); `a_b6row.png` (4x, three shots, every trace outlined): one straight poly from the pad
  (8078,5020) to `cdp1`'s edge, field on both sides.

**Piece B, the two rows across the crossing field** (x 6447-6970; y 4655 `c4l2`, y 4699 `c4l3`).
`tools/rab_cuts.py v 4600 4760 3 6420 ... 6990`: the rows at y 4609, 4653, 4698, 4741 in every cut from x 6520 to x 6900.
`tools/rab_cuts.py h 6410 7000 4 4630 4653 4675 4698 4718 --half 2`: both rows read poly under each of the five metals
(x 6534-6586, 6614-6634, 6686-6734, 6786-6806, 6834-6886) and in the gaps; the gap centres are pink under every metal (2-4,
grey-khaki, down the middle of the rails x 6686-6734 and x 6834-6886) and green in the open: no leg. `b_w.png`, `b_e.png`
(4x, both stripped shots and the metal shot): each row straight from its west pad ((6492,4655), (6447,4699)) to its east pad
((6970,4655), (6928,4698)).

**Piece C, the cross-under east of `cdp1`** (x 10845-11714, y 4530-5200; twelve rows of this file, `c4l0`'s row y 4544 and
`r9m`'s `c4l3`).
- Across: `tools/rab_cuts.py v 4526 5200 3 10850 10950 ... 11697`: fourteen rows at y 4544, 4588, 4631, 4674, 4718, 4762,
  4805, 4849, 4891, 4937, 4980, 5024, 5066, 5110 in every cut from x 10850 to x 11230; fourteen at x 11440 and at x 11560,
  each lower row already down by its diagonal; at x 11560 they are at y 4544, 4588, 4664 (on its diagonal), 4740, 4785, 4829,
  4872, 4917, 4960, 5004, 5047, 5089, 5134, 5177.
- Along, west of the diagonals: `tools/rab_cuts.py h 10840 11240 4 4566 4610 4653 4697 4740 4784 4827 4870 4914 4959 5002
  5045 5088 5132 --half 2`: all fourteen gap centres are pink under each of the ten bus metals (pitch 44, from x 10844) and
  green between them: no leg.
- Along, east of the diagonals: `tools/rab_cuts.py h 11320 11644 4 4718 4762 4807 4850 4894 4938 4982 5025 5068 5111 5155
  --half 2`: east of each diagonal the gap is field (green under the supply metal) as far as the thin metal x 11588-11608.
  Four pink patches in it (x 11428-11440 at y 4807, x 11496-11520 at y 5025, x 11400-11408 at y 5111, x 11468-11476 at
  y 5155) are field too: no outline, and pink is the colour of field under metal elsewhere.
- Views at 4x in both stripped shots: `c_t1.png` (x 11222-11374, y 5012-5198), `c_t2.png` (x 11312-11472, y 4872-5062),
  `c_t3.png` (x 11378-11534, y 4700-4886), `c_t4.png` (x 11506-11676, y 4530-4720): a nest of diagonals, each band with its
  two edge lines unbroken, none touching its neighbour, no pad and no branch on the way. Chip 2's stripped shot has fringes
  and residue under the supply metal (x 11430-11510, y 4700-4880); the clean shot carries the bands there.
- **The lowest two rows begin their diagonals in the open gap between the bus metal x 11236-11252 and the supply metal's
  edge** (x 11283), where the clean shot is a dark tangle. `c_gap.png` (5x, both stripped shots and the metal shot,
  x 11236-11320, y 5040-5190): in chip 2's two shots the two diagonals are separate orange bands with ground between them.
- The staircase: `c_pads_n.png`, `c_pads_s.png` (4x, both stripped shots, every trace outlined, x 11594-11724, y 4626-5206):
  each row ends on its own pad, alternately at x 11655 and x 11697, the rows to x 11697 passing between two pads of the
  nearer column with field on both sides.
- **Geometry.** The diagonals' places (`tools/rab_cuts.py h X0 X1 2 Y --half 1` at mid-height of each, and at two more
  heights for three): nine lie 0-8 px west of their bands' centre lines and are left; those of the rows y 4764, 4806 and
  5110 lay 11, 12 and 16 px west and are redrawn (knees at x 11421, 11400 and 11246; `c_ov1.png` before, `c_ov2.png` after,
  2.6x, the clean shot with every trace outlined).

**Piece D, `amr` c0's two polys** (x 11500-11800, y 4530-5600; inner `db_b4`, outer `c4l0`).
- Only two polys run from c0's top pads to the staircase's east side: `tools/rab_cuts.py h 11704 11824 3 4590 4620 ... 5300
  --half 2` has the inner column at x 11737-11752 from y 5025 south and the outer at x 11782-11794 in every cut from y 4676
  south, and nothing else. `tools/rab_cuts.py v 4560 5340 4 11716 11740 11763 11786 11810 --half 2`: the outer column is poly
  from y 4640 to y 5330; the inner begins at the pad (hole at y 4996-5012) and is field north of it; the gap between them
  (x 11763) and both flanks are pink under each bus metal and green between.
- `d_col_clean.png`, `d_col_acid.png` (4x mosaics, x 11712-11816, y 4636-5204 in two segments, once per stripped shot): two
  straight columns, the inner ending on the pad (11738,5000), whose contact is `db_b4`'s metal y 5002.
- Under the supply metal: `d_dg_sw.png`, `d_dg_ne.png` (4x, both stripped shots): two parallel diagonals from the columns
  above the pads (11523,5585) and (11607,5585), no third poly, no pad.
- The outer's top diagonal: `d_top.png` (4x, both stripped shots, every trace outlined): one band from the column to the
  row y 4544, passing `rab`'s pad with ground between.
- **Geometry.** The inner's diagonal lay 20 px east of its band (`tools/rab_cuts.py h` at y 5350, 5400, 5450: band centres
  x 11676, 11625, 11574, where x 11695, 11645, 11595 was drawn): redrawn with its knees at (11533,5492) and (11740,5285). The
  outer's top diagonal lay 10 px east (edge lines in chip 2's stripped shot at y 4570, 4600, 4630: x 11667 and 11698, 11697
  and 11728, 11727 and 11758): knees now at (11786,4674) and (11656,4544). `d_over.png` before, `d_over2.png` after (1.2x).

**Connections before and after the six redrawn stretches** (branch base 092da562, the claim's commit):
`tools/t.sh bust sameconn.py 092da562`: `connections identical`; `.venv/bin/python tools/sameconn.py 092da562`:
`connections identical`.

### Batch 2 (2026-12-27 08:36 +0000): the nine east-end columns, the two hops under the VCC rails, the routing zone

Read while review round 1 ran and drawn after batch 1 was merged (96ec7e18). Images in `cache/scratch/bust/`. Two tools
of this run: `tools/bust_runs.py` (one cut of the clean shot with its runs that are not poly, for following a row along
its length) and `tools/bust_strips.py` (tiles of one size at given corners, stacked, each labelled).

**Piece E, the nine poly columns south from the east-end pads** (x 13500-16950, y 4770-5660; under the bus metals y 4787-5196
and the supply metal). Band centres in the clean shot (`tools/rab_cuts.py h 13490 13770 3 4808 4871 ... 5600 --half 2` and
the like for each column, `tools/px.py` rows): x 13545 (`sl_eq_r5`; drawn 13544), **13717 (`db_b0`; was drawn 13706)**,
13849 (`db_b1`; 13845), 14237 (`db_b2`; 14236), 14628 (`db_b3`; 14626), 15019 (`db_b4`; 15016), 15279 (`db_b5`; 15277),
16145 (`db_b6`; 16146), 16929 (`db_b7`; 16924; edge lines 16918/16938). Overviews with the traces (`e_over1.png` 1.4x,
`e_ov_4cols.png` 1.5x, `e_ov_3cols.png`), then every column from pad to pad at 4x in the clean shot (`e_clean_1.png` ..
`e_clean_5.png`: `tools/mosaic.py 13522 4775 46 215 --offsets ... --scale 4`, 32 tiles) and the parts under the bus metals
in chip 2's stripped shot (`e_acid_1.png`, `e_acid_2.png`: `tools/mosaic.py 13525 4775 40 215 ...`): **each column is one
band from its upper pad to its lower pad, alone, with no branch and no pad on the way**; the pink blotches beside the
first two under the supply metal are field. The nearest other polys are other packages': x 15290-15345 (y < 4985, ending
above the pad (15280,5068)) and x 16210 (pad (16210,4925) to pad (16210,5148)), 65 px from the column x 16146. A dark mark
on the column x 16929 at (16925-16932, 5297-5303) in both of chip 1's stripped shots is a blemish: the edge lines are
unbroken in four shots (`e_mark.png`, 5x). Redrawn: `db_b0`'s column, with its lower pad, contact and the end of its
metal, 11 px east (`tools/bust_runs.py h Y 13685 13750 row --step 1` at y 4950, 5200, 5450, 5580: band x 13708-13725; the
pad's outline x 13697-13737 and its hole x 13707-13722 in chip 2's metal shot, `e_bpad.png` before and `e_bpad2.png` after,
5x). The others are 0-5 px off and stay.

**Piece G, the two hops under the VCC rails** (x 15260-16020, y 6800-6850). `tools/rab_cuts.py v 6770 6880 ...` across both
and 4x views of three shots with the traces (`g_hop1.png`, `g_hop2.png`): the row y 6826 runs straight from the pad
(15277,6826) to the pad (15405,6826) (`db_b5`), and the row y 6825 from the pad (15882,6825) to the pad (16012,6825)
(the two pads as moved onto their rings after review round 2; they were drawn at x 15870 and 16005)
(`db_b6`); field above and below each under the rails. The row y 6778 above the second is another package's and stays
apart. As drawn.

**Piece F, the routing zone** (x 13430-16600, y 9080-9600; data bits 0-6). Overviews `f_ov_w.png`, `f_ov_e.png`;
`tools/rab_cuts.py v 9076 9480 3 14300 ... 16400` for the rows across; `tools/bust_runs.py h Y X0 X1 row` and `gap` along
each row and each gap; then every row from pad to pad at 4x in both stripped shots (`f_rows_clean_1.png` ..
`f_rows_clean_4.png`, `f_rows_acid_1.png` .. `f_rows_acid_4.png`: `tools/bust_strips.py 290 46 --at ...`, 24 tiles each):
bit 2's rows y 9100 (x 14240-14862) and y 9355 (x 14862-15018), bit 6's y 9101 (x 15795-16577), bit 5's y 9232 with its
step and y 9272 (x 15407-16187), bit 4's y 9271 (x 15018-15790), bit 3's y 9312 (x 14625-15402), bit 1's y 9400
(x 13842-14625), bit 0's y 9445 and y 9578 with the L at x 13866 (x 13455-14238): **each is one poly from pad to pad, with
no leg and no pad on the way.** The places the cuts flagged ((15956-15965,9079), (14948-14963,9333), x 14786-14789 and
15170-15173 at y 9333, and the gap y 9122 at x 14261-14279 and 14777-14783) are in the strips and show nothing that joins
two rows. Bit 5's step (`f_step5.png` before, `f_step5b.png` after, 5x, both stripped shots): the row y 9232 turns south
at x 15846 and goes on east at y 9272-9273; bit 4's pad (15790,9272) is closed on its east side with field between it and
the step, so the two rows on one height are two nets, as drawn. The step was drawn at x 15838 and y 9266: redrawn at
x 15846, y 9272. Bit 0's L among the nested L's (x 13820-13960, y 9420-9600; `f_L.png`, 4x, both stripped shots with every
package's traces): each L on its own band, bit 0's the outermost, no swap. The columns x 13455 (y 9163-9313) and x 13842
(y 9102-9222) run straight from pad to pad under the wide metal band (`f_col13455.png`, `f_col13842.png`, 4x, three shots).

**Connections before and after batch 2's two redrawn stretches** (against 96ec7e18, batch 1 as merged):
`tools/t.sh bust sameconn.py 96ec7e18`: `connections identical`; `.venv/bin/python tools/sameconn.py 96ec7e18`:
`connections identical`.

## Review

(The package's first review, 2026-11-17, was before rounds were numbered: its notes are in the sections above.)

### Round 1: full review of run 2's pieces A-D (2026-12-27)

A fresh reviewer (Claude Fable 5.2), given the branch at 7183910a and the claims of the four pieces: the west
fan (four nested L's, x 7800-8375, and `db_b6`'s row y 5020), the two rows of the crossing field (y 4655, 4699,
x 6447-6970), the cross-under (fourteen rows, x 10845-11714) and `amr` c0's two polys.

Told to suspect: in A the corners of the L's at (8319,4547), (8275,4592), (8233,4635), the field between each
corner and the next foot, and the rows under the rail x 7940-7995; in C the open gap x 11252-11283, the knees
of the three moved diagonals, the stretch x 11590-11640 where the rows reach their pads, a pad or leg hidden
under the supply metal, and the four pink patches; in D whether anything runs on north of the pad (11738,5000),
the outer's top diagonal beside the pads (11655,4655) and `rab`'s pad, and the two diagonals under the supply
metal; in B the rows under the two 50 px rails.

What it checked (24 images, `cache/scratch/bust/review-1/`): A at 3.9x in both chip-2 shots and 3.2x in both
stripped shots, with `px.py row` showing ground between each corner and the next foot (y 4546 x 8336-8346,
y 4590 x 8292-8300, y 4634 x 8250-8256), text maps under both rails, the row y 4676 from the west apart from
the fourth foot (clean shot pink at x 8201-8219), `db_b6`'s contact (8078,5020) in four shots; B at 5.3x with
text maps and all four end pads; C: fourteen rows west and east of the diagonals, a text map of the whole
nest in the clean shot (thirteen diagonals, none touching, no pad or branch), the gap, the knees of rows y 4764
and 4806 and the staircase at 4.5x, the pink patches as field; D: the pad (11738,5000) in four shots with field
north of it, the outer as one poly through the knee (11786,4674), both diagonals under the supply metal in the
clean shot and both metal shots. Full extraction: 0 errors, 0 warnings.

Findings:

1. `trace/bust.txt`, the comment above `amr` c0's lines still gave the outer poly's top diagonal as "y 4690 ...
   to (11640,4544)"; the line has y 4674 and (11656,4544). **Comment only.** Confirmed (the line itself); the
   comment corrected (5f6cd07c), and the same stale corner in the section on `amr`'s slice c0 above.
2. The cross-under's diagonals sit 2-8 px west of their band centres (rows y 4588, 4632, 4937, 4981 measured),
   as Not done item 3 says; each drawn poly overlaps its band. **Geometry only.** Left as it is and kept in Not done.
3. `cdp1`'s line y 4544 starts at x 8340 but poly begins at x 8351 (x 8336-8346 is field). Not `bust`'s file;
   nothing is joined by it. **Geometry only**, passed to the coordinator in the handoff.

Not checked or weaker, as the reviewer said: between `rab`'s pad (11655,4504) and `c4l0` chip 2's metal shot is
black (chip 1's metal shot and the clean shot read ground); under the supply metal the nest rests on the clean
shot and the metal shots' edge lines; the rows under the ten bus metals (x 10845-11250) were read by text cuts
only; a dark spot on the rail over row y 4634 at (7966,4634) is in both metal shots, but the row keeps its
width and neither stripped shot shows a hole, so it is not a contact.

After the comment fix:

```
tools/t.sh bust sameconn.py 7183910a          -> connections identical
.venv/bin/python tools/sameconn.py 7183910a   -> connections identical
```

Round 1 (at 7183910a): no findings that change a connection.

### Round 2: full review of run 2's batch 2, pieces E, G, F (2026-12-27)

A fresh reviewer (Claude Fable 5.2), given the branch at fd7c8be8 and the claims of the three pieces: the nine
east-end columns (each one poly from its upper pad to its lower pad, `db_b0`'s redrawn with its pad, contact and
metal end), the two hops under the VCC rails, and the routing zone's rows and columns (bit 5's step redrawn).

Told to suspect: in E the redrawn pad and contact (13716,5628) and whether the poly ends there, a leg or pad
hidden under the bus metals or the supply metal, the mark on the column x 16924 at (16925-16932, 5297-5303), the
neighbours at x 15290-15345 and x 16210; in G a leg under a rail and the row y 6778; in F bit 5's step and the
gap to bit 4's pad (15790,9272), bit 0's L among the nested L's, the columns x 13455 and x 13842 under the wide
metal, the ends of the rows of bits 2 and 6, and the places the cuts had flagged.

What it checked (40 images, `cache/scratch/bust/review-2/`): E: all nine columns at 3x in both stripped shots
with centre and flank cuts (`tools/bust_runs.py`, 17 and 23 px either side), each bus metal ending on its pad
(`tools/follow.py --gap 16`), `db_b0`'s lower pad at 4x in four shots (ring and hole at (13713-13716,5630), the
metal west to its corner (13450,5635), field south of the pad), the seven other lower pads ending their polys,
the mark as a nick on chip 1 only, the neighbours apart (21 px and 12 px of bare ground in both metal shots).
G: both hops one straight poly with field above and below under the rail (4x, three shots, cuts), the row
y 6778 apart. F: every row at 4x in both stripped shots; bit 5's step at x 15838-15858 with 6-8 px of field
between it and bit 4's pad at y 9262, 9272 and 9282 in three shots; bit 0's L the outermost; the two columns
straight under the wide metal; the rows of bits 2 and 6 ending where drawn; the flagged places blotches, pad
rims or the rail's grey centre.

Findings (all three geometry or comment only, all confirmed in `r2_g.png` and `r2_f1.png` .. `r2_f4.png`,
4-5x, chip 2's metal shot and the clean shot with the traces):

1. Piece G, `C 15870,6825`: the ring's centre is at about (15883,6823) in both metal shots and the hole at
   x 15875-15888 in the clean shot; `C 16005,6825` is 7 px west of its ring in the same way. Both pads, their
   contacts and the ends of the poly and the two metals moved (`C 15882,6825`, `C 16012,6825`; `r2_g_after.png`).
2. Piece F, four contacts drawn 6-10 px north or west of their rings: `C 13842,9222` (ring about (13845,9231)):
   moved with its pad and the column's end to (13845,9230). `C 13842,9398`, `C 15402,9310`, `C 15018,9352` are
   6-8 px off, each box over its hole: left, and listed in Not done.
3. The comment at bit 0 said the row east of the pad (14238,9445) was not drawn: `trace/r3d.txt` draws it
   (`P 14238,9445 x16273`). Comment corrected.

Not checked or weaker, as the reviewer said: under the supply metal chip 2's stripped shot is hidden by residue
and fringes at x 13544 and 13717 (y 5320-5480), x 15016 (y 5320-5400) and x 16146 (y 5330-5560), so the clean
shot alone carries those stretches (this run's own 4x tiles of the clean shot cover them: `e_clean_1.png` ..
`e_clean_5.png`); the reviewer saw the columns at 3x, not 4x; the thin metals x 13842, 13452 and 14863 by
`tools/follow.py`, one profile and the clean shot only.

After the fixes:

```
tools/t.sh bust sameconn.py fd7c8be8          -> connections identical
.venv/bin/python tools/sameconn.py fd7c8be8   -> connections identical
```

Round 2 (at fd7c8be8): no findings that change a connection.
