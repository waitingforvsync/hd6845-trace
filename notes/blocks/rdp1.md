# rdp1: upper right datapath, top rows (x 13350-17050, y 5560-8050)

Serial work, 2026-11-16. Trace: `trace/rdp1.txt`. Views: `cache/scratch/rdp1/`.

## Status

Rewritten 2026-12-17 11:00 -0600 (run 2, an agent's run; run 1 was the serial work of 2026-11-16). Everything in the
region is drawn: five rows of cells (`rdp3_lat`, `rdp2_xor`, `rdp3_mpd`, `rdp3_mpd1`, instanced), every wire of the
routing zone, the supplies, and two devices on match lines that no package had. No uncertain item of its own; the
cells' hold device (`?D`, AMB-002) is the only `?` in the region's copies. From the top:

| y | What | Slices | Compared with |
|---|---|---|---|
| 5246-5562 | the VSS plane (poly lines cross under it) | | |
| 5710-6090 | comparator of **R5** (5 bits) and, 477 px to its right, comparator of **R3**'s low nibble (4 bits) | 5 + 4 | scan line counter `sl0`-`sl4`; horizontal sync width counter `hsw0`-`hsw3` |
| 6095-6365 | register **R5** (5 latches) and register **R3**, bits 0-3 (4 latches) | 5 + 4 | |
| 6365-6900 | routing zone | | |
| 6902-7282 | comparator of **R7** | 7 | the row counter `rc0`-`rc6` |
| 7289-7559 | register **R7** (7 latches) | 7 | |
| 7662-8042 | comparator of **R6** (its register row is rdp2's, below) | 7 | `rc0`-`rc6` |

Results: `sl_eq_r5`, `hsw_eq_r3`, `rc_eq_r7`, `rc_eq_r6` (each high when all its bits match: a row-wide NOR of the
per-bit XORs), all firm, and all followed to their uses by `bust`, `eof` and `mrach` (see `notes/operation.md`,
Comparators). Every bit equation is firm but those of `r5c_b3` and `r5c_b4`, whose
counter lines (`sl3`, `sl4`) have uncertain pieces on their way (`slbus`, outside this region).

## How the rows were found and checked

`tools/findcell.py` with the latch cell (`rdp3_lat`, 14597,13010 to 14987,13280) finds two
rows of upside-down latches in this region (scores 0.66-0.72 in the clean shot): 7 at
y 7424 and 9 at y 6231; with the comparator slice (14410,10090 to 14790,10470) three rows
(scores 0.58-0.95). Overlays of the instanced cells sit on the metal shot
(`mid_m.png`, `top_m.png`, `top_m2.png`). The top rows are two groups: five slices on the
pitch of the array below and four more, 477 px (not 390) further right.

## What identifies the registers

- **R7**: its strobe poly (y 7529-7545) arrives from the wiring channel at (13425,7541),
  where `trace/mrach.txt` brings `wr_r7` up track T3.
- **R6's comparator**: its match line leaves west along y 7572-7588 to (13425,7585), the
  line the wiring channel takes down track T5 to the strobe channel's track k4. That
  track is therefore `rc_eq_r6`.
- **R5** (the five latches): the wiring channel's track T2 (`wr_r5`) ends on a contact
  (13170,6345); its poly runs east along y 6335-6355 into the first latch's strobe loop.
  The strobe line ends, rounded, at x 15355, after the fifth latch (3x view `stb1.png`).
- **R3** (the four latches): the line `wr_r3` from the north at x 13327 ends on a diffusion box with a
  contact (13323,6391); a **diffusion** wire runs east along y 6383-6399 *below* the row to a buried contact
  (15412-15452, 6371-6410), from which poly goes up into the strobe loop of the first of the four latches
  (`f1.png`; corrected 2026-12-17: it was drawn as poly from a 3x view).

R5 shares the data lines `db_b0`-`db_b4` with R7, R6 and R4 (one metal each from
y 5632 to y 8815). R3 has four data lines of its own.

## What identifies the counters, and the bit order

- **R3's comparator against the mid-right 4-bit counter.** The four outputs of that
  counter leave the wiring channel northwards on tracks T0, T1, T3, T4. Each ends on a
  contact (y 6560, 6472, 6515, 6430) and goes east as a poly line across the routing
  zone to a contact under the counter track of one comparator slice: slice 0 takes bit
  0, ... slice 3 takes bit 3 (four 1.25x metal views of the zone, `rz1m`-`rz4m.png`).
  A 4-bit counter on the character clock compared with R3: the **horizontal sync width
  counter**, now `hsw0`-`hsw3`. That the nibble here is R3's *low* one (bits 0-3) now follows
  from the trace: its four data lines are data bus bits 0-3 (`notes/blocks/r3d.md`).
- **R5's comparator against the left array's 5-bit counter.** That counter's five output
  lines were followed and drawn 9,000 px from the left array to here
  (`trace/slbus.txt`, `notes/blocks/slbus.md`). Each ends on a contact under one counter
  track: slices 0-4 (left to right) take bits 0-4. A 5-bit counter compared with R5
  (vertical total adjust): the **scan line counter**, now `sl0`-`sl4`.
- **Bit order of the upper right array**: with that, the slices of this array (which the
  notes of `rdp2` call sm1, s0, ... s5 from the left) are bits 0 to 6, left to right. The
  names of R4, R6, R7, their comparators, `ubus` and `uc` now carry bit numbers.

One slip on the way, kept for the record: the first extraction gave "x = NOT nor" for the
last slice of each group. The last slice's series pair ends on a VSS land that belongs to
the *next* slice's rail; at the right end of a group that land is separate and had not
been placed. The two right-end lands (and the latch rows') were placed by analogy with the
rows below and marked uncertain; they were read one by one in run 2 (below) and are firm.

## The routing zone (y 6365-6900)

Ten horizontal poly lines enter from the west: `hsw3` (y 6430), `hsw2` (6472), `hsw1` (6515), `hsw0` (6560), then `sl3`
(6603), `sl2` (6645), `sl1` (6690), `sl4` (6732), `sl0` (6775), and R7's match going out (y 6814-6834; `eof` run 86:
the data of latch a of `tl5`). The other wires in it are in other packages' files: R3's four data lines (`r3d`), the
tops of `db_b0` and `db_b5`-`db_b7` (`bust`). The seven `rc` lines end at y 6861-6868, above R7's comparator; they are
fed in `rdp2`'s routing zone (`ucz`).

## Run 2 (2026-12-17)

### A. Supplies (metal only)

Edges from `tools/rdp1_mruns.py` (metal runs along a cut in both metal shots), the steps on 1.5x views; overlay at 1x.

- **The VSS plane**, y 5246-5562, from west of x 13350 to x 17158: every VSS rail of both groups hangs from it. Its east
  part runs down beside the rows to y 6710, sends a band east (y 6634-6710, port at x 17200) and, by a step at y
  6780-6828, the rail x 16905. The VCC rails' tops are at y 5664-5667: nine were drawn 100 px too far north, into the
  plane's edge.
- **The right group's rails** (R3's slices) step west in the zone: VCC x 15646 onto the rail x 15552, VSS x 15819 onto
  x 15735, VCC x 16036 onto x 15942, each by a 45 degree diagonal at y 6572-6686; VSS x 16210 straight to y 6960 and by
  an arm onto the rail x 16125; VCC x 16426, VSS x 16600, VCC x 16819 and the plane by square steps onto four rails
  x 16340, 16513, 16730, 16905 that run south beside the upper array, one piece each, onto the rails of `rdp2`'s lower
  array at y 9540 (its slices s6 and s7). Until now those were joined by name only.
- The plain metal piece ("T2") of each slice runs on through the latch rows: y 5667-6358 in the top rows (not drawn
  before), y 6861-7549 in R7's, y 7621-8309 in R6's. No contact on any.

### B. The two devices on `h_eq_r0half` and `h_eq_r1`

Both were in no package. One build (`tools/findcell.py` on the clean shot: 0.91), that of `eof`'s `cap18`, `cap998`,
`cap218` and `cap18b` (its Ambiguities 116, 144): a diffusion box from a contact under a VCC rail, a poly column
across it, and a closed far end with one metal contact, under a metal island that also covers the gate.

| | on `h_eq_r0half` | on `h_eq_r1` |
|---|---|---|
| channel | (16018,9210), 47/27 | (14066,11661), 50/28 |
| VCC contact, rail | (15945,9209), x 15942 | (13994,11659), x 13990 |
| far end's contact | (16053,9208) | (14101,11659) |
| island | x 16002-16074, y 9183-9237; net `rdp1_w9208` | x 14050-14124, y 11630-11691; net `rdp1_w11659` |
| gate comes from | a tab of comparator D's match strip (contact (16448,9532), diffusion x 16430-16474, y 9513-9567), a thin metal x 16449 north, a pad (16447,9144), a poly row y 9135-9153 west to x 16010, a corner south | a branch north of the poly row y 11693-11713 (`rdp3`'s row of the R1 match) |

- **Traced**: each is a transistor with its gate on the match line, one end on VCC and the other on the island's net,
  which nothing else reaches. No tie of island and gate: the island's outline is closed all round, and over the gate
  no shot shows a ring or a hole (`tools/t.sh rdp1 px.py row 9208 15984 16084 2 acid,acid1,acid1b`: solid poly at x
  16006-16030 in the three stripped shots, the ring and hole only at x 16042-16064). 3.5x, four shots (`dev5.png`,
  `cap2q.png`).
- The second device's gate joins the row: on x 14060 and 14070 both chip-1 stripped shots have poly at y 11688-11694
  (clean 230/146/105, fringed 196/156/87) where x 14100 and 14115 have field (fringed 108/146/77) and then the row's
  edge line (y 11696: 32/52/35) (`tools/t.sh rdp1 px.py col X 11682 11704 2 acid1b,acid1,metal1`).
- The thin metal x 16449 crosses the poly rows y 9210, 9313, 9357, 9487 and the row y 9144 crosses under two rails and
  bit 0's metal x 16274: no pad at any of them (1.8x, two shots).
- **Believed, not traced**: a capacitor on the match line, i.e. a delay of it by its layout. The island is as it would
  be had a contact to the gate been taken out (with it the device would be a second, stronger pull-up).
- **Four more copies with nothing drawn** (seen at 0.9x in two shots, `capfam.png`; not followed): (4927,17300) and
  (4927,17690), mirrored, under the VCC rail x 4953-5018; (1951,14784); (14272,18642). None turned by 90 degrees.

### C. T7 of the XOR cell is diffusion

`rdp2_xor` is a text copy of `rdp3_xor` taken before `rdp3`'s run 3 settled T7's strip, and kept its `?`; the 90 bit
equations of seven comparators rested on it (86 are firm now; `r5c_b3`'s and `r5c_b4`'s wait for their counter lines).
`tools/rdp1_t7.py` repeats `rdp3`'s measure at all 45 copies: red minus green of the strip +15..+31 in chip 2's
stripped shot (the two field points at most +12) and +35..+42 in its metal shot (field at most +32). Made firm in
`trace/rdp2.txt` (a commit of its own). The bit equations: nor = NOR(counter, register), x = counter XOR register.

### D. The right-end lands

The eight `?` items (a VSS land and its contact for the last comparator pair and the last latch pull-down, in both
groups) are read at 2.9x in chip 1 and 2.6x in chip 2 (`re5.png`, `re3.png`, `ch2.png`): each a closed outline with the contact's ring in both metal shots
and its specks or pits in both stripped ones. `r5_b4_q`, `r3_b3_q` and `r3c_b3` are firm by them. The same
land at the end of R6's register row (`rdp2`'s file, (16121,8171)) reads the same and is made firm there.

### E. Geometry of the match strips, and R34

- All four strips have the same steps (edge lines in both metal shots and the clean shot at 27 places,
  `nk_all.png`): 22 px higher between the neck and the load than in the slices' west ends, 12 px down again at x
  13730-13742 (R7's numbers). Redrawn; the row y 6814-6834 likewise.
- **R34 (contacts of the upside-down copies)**: `tools/rdp1_rings.py rdp3_lat rdp1` finds the ring at each contact of
  the 16 latch copies in both metal shots: they lie 3-6 px north of where they are drawn, the same at every copy (sd
  1-2 px; the two long or small contacts scatter more), 0-5 px in x. Position only; no contact is missing. The
  comparator cells' contacts (not turned) are within 3 px.
- The westmost latch of each group has a shorter VSS land than the cell (the cell's corner for "the previous cell's
  pull-down" lies on field there: (15400-15428, 6247-6276) for R3): supply only, left.

## Ports

In `ports.d/rdp1.txt`. Signals all meet drawn wires; the two supply ports are the plane's ends.

## Ambiguities

1. **Is the island of either device tied to its gate?** (with `eof`'s Ambiguities 116 and 144). Read: no. If it were, the
   device would be a load on the match line, and the line the same wired NOR. What would settle it: a photograph
   through the island.

## Not done

Nothing in the region. Outside it, seen from here: the four undrawn copies of the device (section B); the VSS plane west
of x 13350 (over `amr`) and its band east of x 17200, y 6634-6710; the uncertain pieces of `sl3`'s and `sl4`'s lines.

## Review

### Round 1 (2026-12-17, full review of run 2's batch, sections A-E; one fresh agent on Fable 5.2)

Told to suspect: a tie of either island to its gate; the join of the gate column (14066,11661) to its row; contacts or
branches on the row y 9144 and the metal x 16449; contacts of the poly lines under the VSS plane; the VCC rails' tops;
the arm steps; breaks in the four long rails. Checked at 4x and more in two to four shots and with the text tools, and
found correct: all of A (the rails, 100 px of bare ground north of every VCC rail and T2 piece, the long rails to y
9640 with edge bars of 8-12 px only, no contact under the plane); all of B; C (by the tool at 45 copies, by eye at the
master); D; E. Not checked: an island's tie by anything but the stripped shots; chip 2 alone does not settle the
column's join at (14066,11692), where the island's edge and the row's coincide; T7 by eye at the other 44 copies.

1. `wr_r3`'s row (x 13320-15442, y 6383-6399) is diffusion with a contact box at its west end and a buried contact at
   its east end; drawn as poly (since run 1). **Confirmed** (`px.py` at three rails and three open places, `f1.png`).
   No transistor and no net changes, but a buried contact is added and a contact lands on another layer, so it is
   counted as a change of a connection. Fixed. The other rows drawn from the same views (`wr_r5`, `wr_r6`, `wr_r7`,
   `rc_eq_r6`, `rc_eq_r7`) were measured the same way at x 13352 and 13383: poly, all five.
2. The VSS rail x 15430 ends at y 6358, not 6397: confirmed, fixed; geometry only.
3. `dbus`'s two boxes east of the rail x 16905 (y 8450-8580, 8752-8885) begin at x 16932, drawn from 16959: not this
   package's file; to the handoff. Geometry only.

Round 1: one finding that changes a connection, fixed.


### Round 2 (2026-12-17, fix check of round 1's fixes; one fresh agent on Fable 5.2)

Told to suspect: a break of the diffusion row under a rail, poly across it, a branch or contact on it, the buried
contact's join of row and column, the column's join to the strobe loop, other diffusion beside the row. Checked in the
open, under every rail and at both ends, and found correct: one wire from box to box, nothing across it, both ends
joined as drawn, field between it and the boxes at (13460,6358) and (15470,6362); the VSS rail x 15430 ends at y 6358.

1. The west box's east side is at x 13349, drawn at 13344. Confirmed (`px.py row 6391`: the clean shot's tan falls
   from 190/176/132 at x 13346 to 117/116/99 at 13350); fixed; geometry only.

Connections before and after this fix (commit fa6e5d17 against the fix):
`tools/t.sh rdp1 sameconn.py fa6e5d17`: `connections identical`;
`.venv/bin/python tools/sameconn.py fa6e5d17`: `connections identical`.

Round 2: no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- Not done, the VSS plane west of x 13350: drawn (`amr` run 5). Its band east of x 17200, y 6630-6716: drawn into `dpad`'s rail (`padring` run 6,
  piece `b6634`).
- **`r7_b0_q` leaves the block**: in `r7_b0`'s cell a bridge `M 13660,7381:13716,7399` joins the thin track x 13714 to the output strap, with three more
  metal pieces, a pad and a probable contact `?C 13693,7432`; the track's piece over R6's comparator (y 7557-8051) was undrawn. All are in
  `trace/rdp2.txt` (run 2, piece `cc`), since they lie on this block's cell instance; they may move here when the file is next touched. So the
  track is not "without a contact in every row". The other columns: R80.
- The two capacitor devices at (1951,14784) and (14272,18642): drawn by `padring` (runs 3 and 6); those at (4927,17300), (4927,17690) by `bl1`.

## Corrections (coordinator, from the handoffs of 2026-12-24, third pass)

- Geometry, not changed (`slbus` run 2): the contacts on the east pads of `sl1`-`sl4` are drawn 6-8 px west of the pads' centres: (13878,6690) for (13885,6690),
  (14268,6645) for (14275,6647), (14660,6603) for (14666,6605), (15050,6732) for (15056,6735). Each still lies on its pad.
- Status, "`r5c_b3` and `r5c_b4`, whose counter lines (`sl3`, `sl4`) have uncertain pieces on their way (`slbus`)": no longer so: all four equations are FIRM
  (`tools/unsure.py --equations`, 2026-12-25), `slbus` has no `?` item, and every bit equation of this block's comparators that rested on those lines is firm.

## Corrections (coordinator, from the handoff of `rdp3` run 5, 2026-12-26)

- The cell `rdp3_lat`, which this file places, has its strap on its edge lines now (x 14824-14858 in the master, was x 14813-14851) and carries the rail's extra 10 px on the west through the
  latch. This file's own supply rails are straight and lack the notch beside the strap's pad (master y 13098-13168, 12 px deep on the east edge). Geometry only.
- The right datapath's first supply rail is one drawn metal from this block's top (y 5664) to `bd1`'s end (y 16900), and nothing drawn feeds it yet: R100.

## Corrections (coordinator, from the handoff of `rdp3` run 7, 2026-12-27)

- Geometry, not changed (R95): under the load's tie box the match strip's raised piece reaches down to the box's bottom line, 15 px below its drawn edge, in all four comparators (`trace/rdp1.txt:131` and
  its like): a tab 26 px wide belongs there. The box covers it: the same tie. And at the row west ends `r7_b0`, `r5_b0`, `r3_b0` the latch cell's ground land begins about 50 px later than the cell draws it
  (`notes/blocks/rdp3.md`, Not done; Re-read item R103).
