# busl: the left bus field

Queue row `busl` of `notes/work-packages.md`: the wiring between the left array (`larr`, whose rows end
at x 4780), the left-centre logic (`lc3`, to the north) and the central datapath (`cdp3`, `cdp4`, from
x 7600), with the bottom-centre logic to the south. Region: the main part x 4780-7550, y 10400-15000,
and the northern part x 6450-7600, y 6400-10400. Coordinates are metal-shot pixels; images are in
`cache/scratch/busl/` (not in git). Wiring only: the field holds no transistor.

## Status

As of 2026-12-26 12:33 +0000 (run 21, hd6845-runner, Claude Fable 5.2). **The package is finished: both
parts are drawn whole, with no uncertain item** (runs 1-20). Run 21 is a re-read under this prefix of what
`trace/eof.txt` draws in small places elsewhere (Re-read item R16).

- **The wiring** (runs 1-19, 2026-11-19 to 2026-11-24; `trace/busl.txt`): about fifty-five metal tracks,
  the poly and diffusion rows from the left array and the central datapath, the staircase bundles from
  the left-centre logic, the foot rows into the bottom-centre bus, the crossing field of the northern
  part, the field's supply metals and four long follow wires out of the region (`r3_hi_zero`, `rst_cnt`,
  `rst_b`, `rc_eq_r7`). 85 nets when extracted alone, no transistor; 179 signal ports, all joined
  (`tools/openports.py --prefix busl`: no open end). What each line is: Inventory and Logic; the runs'
  own paragraphs are in "Record: status by run (runs 1-19)".
- **Run 20** (2026-12-19, section "Run 20"): the region surveyed once against every package's trace;
  nothing undrawn but two stretches of the VSS rail x 7552-7598, now drawn; the package's two uncertain
  items firm (`cur_eq_q_n`'s row under that rail, `bc1_ld_a`'s thin metal over `cdp4_rst`'s box); R52 and
  R72 worked off for this file. No connection changed.
- **Run 21** (2026-12-26, section "Run 21"): R16 for `eof`'s channels in the small places, which no region
  done before held: ten places in two batches, 57 channels (30 and 27; 19 of them in the copies l15 and l18 of
  `tl1`'s latch cells). **Every channel is as drawn** in the chip-2 shots; fourteen of `eof`'s shapes moved to
  their edge lines by 6-12 px (two loads are narrower for it: `clk_w_n`'s 27 wide, `sl_eq_r5_n`'s 32), one supply
  contact moved onto its ring, no connection changed (`tools/sameconn.py`; review rounds 21 and 22). With this
  R16's list for `eof` is worked through everywhere.

## Not done

Nothing in the package's region. `trace/busl.txt` has no uncertain item and no open end.

**R16 for `eof`: nothing left.** Every channel `tools/bc2_r16eof.py --list` gives outside the regions of `larr`,
`bc1`-`bc4` and `tr1` was read in run 21 (section "Run 21": ten places, the method, what was redrawn and what was
read and left). Not read by it, in those places: pads, the insides of buried-contact boxes, `?` items (R12's),
whether the two island gates carry contacts (`eof`'s Ambiguity 144), l18 south of y 16330 (in `bc1`'s region),
and shapes within 5 px of their lines (listed under "Read and left as drawn").

Left to others, seen in run 21:

- `tl1`'s masters `tl1_ua` / `tl1_ub` (Re-read item R35): at the copies l15 and l18 the stack's diffusion begins
  about 8 px inside the drawn edge, the third pull-down's gate end runs 10-12 px past its diffusion where 4 px
  are drawn, and the lower stack rows end 6-14 px beyond where they are drawn (section "Run 21", batch 2, L).
  Geometry only; every gate still crosses its diffusion.

Left to others, seen in run 20:

1. `cdp4`'s plate at the foot of column 0's ground rail (`trace/cdp4.txt`, `M 7550,14024:7645,14055`)
   is drawn about 18 px short on its south side: the metal runs on to about y 14073 (run 20, "The gap
   south of `cdp4`'s plate"). Geometry only. It does not reach `bc2`'s metal x 7574-7625, which begins
   at about y 14110: `bc1`'s poly row y 14080-14098 lies in the open between the two.
2. Re-read items that name this package's wires and are not done here: R4 (`trunks`' lines in the
   field) and R56 (the joins along `eof_w16213`'s line, of which the staircase bundle's track x 4822 is
   a part).
3. Geometry only, not changed: `bc1_ld_a`'s thin metal is drawn 14 px wide on x 7556; its edge lines
   are at x 7545-7547 and x 7567-7568 (`tools/eof_edgepair.py 7546 7566 13600 13700`).

## Inventory

The field (survey: `cache/scratch/busl/survey.md`; views `s0_metal.png`, `s0_acid1b.png`):

- About 55 vertical metal tracks at a pitch of 43.4 px between x 4822 and x 7554, stepping sideways in
  staircases; most run on north of y 10400 and south of y 15000. A wide metal x 4960-5010 runs the
  whole height. Track centres at nine heights: `tools/sel_cut.py h Y 4780 7560 --brief`.
- Horizontal lines of two kinds (told apart in the open column x 5072, `tools/busl_rows.py`,
  `tools/px.py`): **diffusion rows** about 22 px wide (chip-2 metal shot blue 80-87; clean shot cream
  160/128/98 between two dark edge lines) and **poly rows** about 28 px wide (blue 52-57; clean shot
  154/90/61 in the open).
- Poly row bands under the tracks at y 10330-10700, 11850-12150, 12550-12900, 13300-13700, 14050-14300
  (`bc1`'s 13-line bus enters it from the east), 14450-14950.
- Drawn by others inside the region: `trunks` (two lines), `bc1` (the bus, lower right), `tla` (7 items).

Piece `h8` (all eight nets have the same build; `#` = the slice of `cdp3`'s row H):

| Net | Poly row y (x from the pad to 7600) | North pad, contact | Track: upper x, step y, lower x | South pad, contact | Diffusion row y (x 4780 to the pad) |
|---|---|---|---|---|---|
| `cdp3_hw_c7` | 10361 | (6039,10359) | 6039, 11272, 5690 | (5690,11335) | 11338 |
| `cdp3_hw_c6` | 10404 | (5996,10402) | 5996, 11230, 5626 | (5647,11812) | 11815 |
| `cdp3_hw_c5` | 10447 | (5953,10445) | 5953, 11186, 5583 | (5605,12290) | 12291 |
| `cdp3_hw_c4` | 10490 | (5909,10488) | 5909, 11142, 5540 | (5562,12766) | 12768 |
| `cdp3_hw_c3` | 10535 | (5866,10533) | 5866, 11100, 5496 | (5514,13222) | 13247; steps north at x 5432 to y 13220 |
| `cdp3_hw_c2` | 10577 | (5822,10575) | 5822, 11054, 5452 | (5474,13722) | 13725 |
| `cdp3_hw_c1` | 10621 | (5778,10619) | 5778, 11012, 5409 | (5427,14197) | 14202 |
| `cdp3_hw_c0` | 10664 | (5735,10662) | 5735, 10966, 5366 | (5385,14888) | 14894 |

- The poly rows run straight for 1,560-1,870 px under about forty tracks each; no track has a pad
  over them (views `b1_acid1b.png`, `b1_metal.png` at 1.3x).
- The north pads are a staircase of poly pads, each the west end of its row, each with the north end
  of its track on it (`t1.png`).
- Each track leans about 20 px east into its south pad (c7's comes straight down); the track ends
  there (`tools/follow.py --gap 16` from each track both ways; `e1.png`, `e2.png`, overlays `o1.png`,
  `o2.png`, `o3.png`).
- Seven of the tracks cross the diffusion rows of the nets north of their own pad, and the poly rows
  of other nets, without contact: `tools/tl5_tracks.py v X Y0 Y1` down each lower track shows only
  pairs of 8-17 px dark bars (the two edges of each row) and no stretch without metal in both chips;
  the clean shot's short greenish stretches (6-10 px) lie on the south edge of each diffusion row and
  nowhere else.

Piece `ch1` (pads are poly pads with a contact, given by the contact's centre, measured in both
metal shots with `tools/busl_padc.py`; row centres with `tools/busl_rowy.py` in open columns; tracks
with `tools/follow.py --gap 16`; every row is poly, 23-24 px between its edge lines):

| Net | Channel-1 row (to x 7600) | From its west end | Array row (x 4780 to its pad) | Channel-2 row (pad to x 7600) |
|---|---|---|---|---|
| `mac0` | y 11878, pad (5857,11878) | metal arm west along y 11880 to the track x 5800: a T. The track runs north to the array row's pad and south to the channel-2 row's pad | y 11488, pad (5799,11488) | y 13636, pad (5800,13636) |
| `mac1` | y 11922: the row itself runs on west to the array (one poly, x 4780 to 7600) | pad in the row at (5757,11922); track x 5757 south | the same row | y 13592, pad (5756,13592) |
| `mac2` | y 11966, pad (5713,11966) | track x 5713 south, through the array row's pad, to the channel-2 pad | y 12442, pad (5713,12443) | y 13549, pad (5712,13550) |
| `mac3` | y 12009, pad (5841,12010) | track x 5842 south to a pad (5843,12335); poly south along x 5846 and diagonally south-west to a pad (5668,12681); track x 5669 south through the array row's pad | y 12984, pad (5670,12984) | y 13506, pad (5668,13508) |
| `mac4` | y 12052, pad (5668,12053) | track x 5668 south, west along y 12622 to x 5627, south, west along y 12860 to x 5540, south to a pad (5537,13157); poly from the pad's top east, south along x 5563, west along y 13266, south along x 5497 into the channel-2 row at (5497,13462) | y 13397; at x 5389 it runs diagonally south-east into the channel-2 row at x 5454 (one poly) | y 13462 |
| `mac5` | y 12096, to x 6412 | the row turns into a diagonal poly, 770 px south-west under about eighteen tracks, to a pad (5624,12898); track x 5626 south through the channel-2 row's pad to the array row's pad | y 13874, pad (5625,13874) | y 13418, pad (5625,13419) |
| `mac6` | y 12138, pad (7510,12138) at its west end | track x 7511 south to a pad (7511,12745); poly row y 12745 west to x 5945, diagonal south-west, row y 12941 to a pad (5582,12941); track x 5584 south, west along y 13286 to x 5540, south through the channel-2 row's pad, a diagonal step (y 13900-13944) to x 5496, south, west along y 14353 | y 14351, pad (5407,14351) | y 13375, pad (5538,13375) |
| `mac7` | y 12182, pad (7554,12183) at its west end | track x 7555 south to a pad (7554,12919); poly west and south along x 7513 (410 px) into the channel-2 row at (7513,13332) | none in the region: from the channel-2 row's pad a track x 5582 south, a diagonal step (y 13916-13959) to x 5539, west along y 14398 to x 5451, south across y 15000; it ends on a pad (5365,15042) of a poly row from the west (view `j6.png`; not drawn, `bl0`'s region) | y 13332, pad (5582,13333) |

What was checked beyond the overlays (`o4.png` .. `o8.png`):

- The T of s7 at (5800,11880): `follow.py` from (5800,12050) north runs through to the pad at y 11484
  and south to y 13612; from the north it turns east into the pad (5857,11878); view `j1.png` (2.4x,
  three shots).
- Tracks that run on through a pad (s5 at (5713,12443), s4 at (5670,12984), s2 at (5625,13419), s1 at
  (5538,13375)): `follow.py` stops at each ring from both sides; views `e3.png`, `j3.png`, `c2w.png`
  show the track at full width on both sides of each pad.
- s3's track corner (5627,12860) is 38 px north of s2's pad (5624,12898) and not on it:
  `tools/textmap.py 5596 12840 5660 12916 3`: the arm's metal ends at y 12861, then a dark edge, then
  bare ground (R 144-160 in both chips) at y 12873-12879, then the pad's ring.
- s3's pad joins the poly that leaves it: `tools/textmap.py 5520 13130 5590 13200 3 --acid`: poly colour
  in the chip-2 stripped shot runs unbroken from the pad along its top (y 13148-13151) into the column
  x 5550-5568 (view `j7.png` at 4x). The poly column's junction with the row at (5497,13462):
  `tools/px.py col 5497 13426 13480 3`, no edge line between them.
- s0's poly column x 7513 lies for 410 px under a metal of another net (a track x 7511 that runs from
  y 8902 to 14284, not followed further): `tools/tl5_tracks.py v 7511 12820 13345` finds no hole and no
  stretch without metal: no contact. The column ends at the row's south edge
  (`tools/px.py col 7513 13290 13372 3`).
- No track has a pad on any of the rows or diagonals it crosses: views `c1a.png`, `c1b.png` (channel
  1), `c2a.png`, `k2.png` (channel 2), `k3.png` (row y 12745), `k5.png`, `k6.png` (the diagonals at
  1.5x), `k1.png`, `w1_*.png` (the array rows); `tools/tl5_tracks.py v` down the five long tracks
  finds green holes only at the pads named above.
- A metal staircase at x 6790-7140 has each step's horizontal run lying on one of channel 2's rows
  for 70-90 px (view `k4.png`). `tools/tl5_tracks.py h` along each run finds no green hole; the one
  low reading (y 13375, x 6853-6886, red minus green 15-25) is a yellowish patch of the clean shot,
  and the chip-2 stripped shot shows poly colour there with no hole
  (`tools/textmap.py 6820 13355 6915 13397 3 --acid`). No contact (Ambiguity 4).

Piece `lc9` (track centres with `tools/sel_cut.py h Y` at twelve heights and `sel_cut.py v` in the
middle of each horizontal run; every line with `tools/follow.py --gap 16`; pad contacts with
`tools/busl_padc.py` in both metal shots; row centres with `tools/busl_rowy.py`; all metals 12-15 px
wide, drawn 14; all rows poly, 23-24 px between their edge lines):

| Line | Net | x from y 10400 | Step west at y | x | Step west at y | x | East along y | End |
|---|---|---|---|---|---|---|---|---|
| 1 | `rst_a` | 6082 | 11491 | 5908 | 12380 | 5844 | 14916 | pad, contact (6320,14914); poly row y 14914 east |
| 2 | `res_b` | 6126 | 11534 | 5953 | 12424 | 5888 | 14874 | turns south at x 6366; leaves the region at (6366,15000) |
| 3 | `lpstb_b` | 6169 | 11577 | 5996 | 12466 | 5932 | 14830 | turns south at x 6408; leaves the region at (6408,15000) (the follower runs on to y 15150) |
| 4 | `lc3_w9947` | 6212 | 11622 | 6040 | 12506 | 5975 | 14787 | pad (6406,14784); row y 14784 |
| 5 | `lc2_w8907` | 6256 | 11664 | 6083 | 12553 | 6018 | 14744 | pad (6365,14741); row y 14740 |
| 6 | `rst_c` | 6299 | 11708 | 6126 | 12596 | 6061 | 14700 | pad (6408,14696); row y 14697 |
| 7 | `r10_b6_q` | 6342 | 11752 | 6169 | 12640 | 6105 | 14656 | pad (6365,14655); row y 14654 |
| 8 | `lc2_w9079` | 6386 | 11794 | 6212 | 12683 | 6148 | 14613 | pad (6409,14612); row y 14611 |
| 9 | `lc2_w9125` | 6429 | 11838 | 6256 | 12726 | 6191 | 14570 | pad (6363,14568); row y 14567 |
| 10 | `rcs_e4` (`trace/tla.txt`, not this piece) | 6472 | 11880 | 6300 | 12772 | 6235 | 14528 | contact (6407,14526); row y 14523 to the pad (7012,14522) |

- Names are `lc3`'s at its south edge (`ports.d/lc3.txt`); line 4's `lc3_w9947` gathers the wire `lc2` called x6432.
  **Line 5 is firmly `lc2_w8907`'s metal** (`lc3`'s name for it; the gates of the ripple counter's clear
  transistors are on that piece); it is the line `lc2` called w8450, the output of the inverter of `lc1_w7170`, only
  through `lc2`'s uncertain box (`?P 5598,8899:5612,8914`, `?B 5604,8897:5614,8916`, with its
  alias of `lc2_w8907` onto that name): `tools/unsure.py` lists the line `lc2` called w8450 as two pieces without the uncertain
  items, line 5 on the piece of `lc2_w8907` (Ambiguity 8).
- The staircases are plain right-angle steps over field, nothing underneath (views `l9_s2.png`,
  `l9_s3.png`, overlays `l9_o1.png`, `l9_o2.png` at 1.5x). Two of `ch1`'s diagonal polys cross the second
  staircase.
- No break: `tools/tl5_tracks.py v` down all thirty vertical segments (`cache/scratch/busl/l9_scan.txt`)
  finds no stretch of 18 px or more without metal in both chips, only the 8-17 px edge bars of the rows
  crossed. No pad along any line: every "wide" stretch `tools/follow.py` reports is at a corner. The
  follower loses line 4 at its second step (the diagonal poly of `mac5` crosses the corner) and
  line 9 at its first corner; each was picked up again beyond ((5975,12560), (6256,11900)) and followed
  both ways.
- The tracks cross, without contact, `cdp3_hw_c#`'s poly rows (y 10361-10664), `mac0`..`mac7`'s rows
  and diagonals (y 11878-12182, 12290-12480, 12745, 13332-13636) and the undrawn rows of the bands at
  y 12550-12900, 14050-14300 and 14450-14570. Where a track crosses a poly the clean shot is greenish
  for 6-13 px under it at many crossings (red minus green down to -5: (6126,12387), (6342,10577),
  (6169,10446), (6212,10449), `rcs_e4`'s (6472,10490)): tiles at 4x in four shots beside the contact
  (6409,14697) (`l9_c1.png`) show the track at its own width with the row's two edge bars and no ring
  in either metal shot at all five (guide, trap 15).
- The end pads (view `l9_o3.png`, 3.2x, metal and clean shots with the trace): each has the metal
  arriving from the west and one poly leaving east; no metal beyond the ring (`follow.py`: none for
  16 px), field north and south. Lines 2 and 3 cross line 1's row y 14914 on their way south:
  `tools/tl5_tracks.py v 6365 14890 15060` and `v 6408 14845 15060`: two edge bars each, no hole.
- The rows (views `l9_e1.png` at 1.05x, `l9_e2.png`, `l9_e3.png` at 1.5x, clean and metal shots): ten
  poly rows at y 14523, 14567, 14611, 14654, 14697, 14740, 14784, 14827, 14870, 14914, the same y
  within 1 px at x 6450, 6583, 6710, 6884, 6972, 7080, 7146, 7300, 7390 (no step). Seven are this
  piece's. Row 14523 is `rcs_e4`'s as far as the pad (7012,14522), and another net starts on it at the
  pad (7100,14522) (`bc1`'s R10); rows 14827 and 14870 begin at pads (6915,14828) and (6872,14868) of
  two tracks that come from the north (x 6927 and x 6885; no metal south of either pad:
  `tools/tl5_tracks.py v 6915 14850 15000`, `v 6872 14885 15000`; other nets, not drawn). `tools/tl5_tracks.py h Y 6432 7552`
  along each of the seven lists greenish stretches in the clean shot; the eight strongest ((6665,14567),
  40 px long, (6846,14914), (6621,14567), (6715,14697), (6886,14740), (6804,14784), (7533,14784),
  (6502,14784)) as tiles at 3.5x in four shots (`l9_c2.png`): in both metal shots every track crosses
  at its own width, no pad, no ring; the chip-2 stripped shot shows plain poly: colour of chip 1's
  stripped shot only (Ambiguity 5).
- East of x 7550 (seen, `l9_e3.png`; not drawn): the ten rows run on under four more metals to pads
  with contacts in two columns, row 14523 to (7835,14520), 14567 to (7790,14567), 14611 to (7835,14610),
  14654 to (7790,14654), 14697 to (7835,14697), 14740 to (7790,14740), 14784 to (7835,14784), 14827 to
  (7790,14827), 14870 to (7835,14870); row 14914 goes on to a pad with a contact (7880,14914), from which
  `bc1`'s track x 7969 runs south: drawn by `eof` (piece `isrc4`, 2026-11-19), which finds that **line 1 is
  `rst_a`** (its name here until the refresh of 2026-11-19 is under Former names in the glossary). These are the west ends of
  `bc1`'s thirteen bus metals (`notes/blocks/bc1.md`: y 14354 .. 14873, x 7780-8280).

Piece `ctl` (pad contacts with `tools/busl_padc.py` in both metal shots; row centres with
`tools/busl_rowy.py` in open columns; tracks with `tools/follow.py --gap 16` and `tools/sel_cut.py`;
metals 13-16 px wide, drawn 14; every row is poly, 23-24 px between its edge lines):

| Net | Row at x 7600 (y) | Pad at its west end | Track | Second pad, and its row east to x 7550 | Leaves |
|---|---|---|---|---|---|
| `rsel14_buf` | 12225 | (6732,12226) | arm west along y 12228 to x 6602; south; west along y 13073 to x 6538; south | (6537,13701): row y 13701 | south, (6538,15000) |
| `rsel15_buf` | 12485 | (6732,12485) | arm west along y 12488 to x 6646; south; west along y 13116 to x 6581; south | (6580,14004): row y 14004 | south, (6581,15000) |
| `rsel17_buf` | 12528 | (6687,12528) | x 6689 south; west along y 13160 to x 6624; south | (6623,13809): row y 13809 | south, (6624,15000) |
| `rsel16_buf` | 12788 | (6731,12788) | x 6733 south; west along y 13204 to x 6668; south | (6666,13961): row y 13961 | south, (6668,15000) |
| `cdp4_rst` | 12874 | (7467,12875) | x 7468 south to a pad (7467,13897) | from that pad a poly 20 px wide east along y 13916 to x 7532 | on the box (7535-7580, 13903-13940) |
| `cdp4_ld` (old name) | 12962 | (7556,12983), below the row's end | x 7556 south; over the box y 13899-13949 (firm since run 20, piece `r10`; it was `?M`); south to y 13982; west to x 7448; south | none | onto `bc1`'s metal of `bc1_ld_a` at (7448,14050) |

- The six row-end pads (views `n8_selpads.png`, `n9_rstld.png`, 3.2-3.4x, three shots): each a widened
  poly pad with a green hole in the clean shot and a ring with a bright centre in the metal shot; the
  metal leaves west (sel1, sel2) or south (sel3, sel4, rst, ld), the poly east. `bc1_ld_a`'s pad hangs
  below the row's west end (the row enters its top right corner); 15 px north of it is the pad
  (7554,12919) of `mac7`, whose track ends there: `tools/follow.py 7556 13050 N` ends at y 12980.
- A long track of another net (not drawn; Not done) comes down x 7468 from the north, turns east at
  y 12835 just above `cdp4_rst`'s pad and goes on south along x 7511. It is not on the pad:
  `tools/textmap.py 7444 12816 7500 12884 3`: the corner's metal ends at y 12842, then open ground in
  the clean shot for 12 px (y 12849-12858, both metal shots at ground level), then the pad's ring.
- Another net's metal corner at about (7430,13897) (a step of the staircase of `cdp4`'s row D data
  lines) lies 10-16 px west of `cdp4_rst`'s south pad: separated by ground (round-4 reviewer, 4x).
- The nested staircase (view `n10_stair.png`, 2.4x, metal and clean shots; overlay `ct_o1.png`): six
  tracks step west one after another, the two westernmost of other nets (x 6516 at y about 12995,
  x 6559 at 13033), then sel1, sel2, sel3, sel4; plain right-angle steps over field, nothing beneath.
  Each track was followed through its step by itself (`tools/follow.py`); `tools/sel_cut.py h` gives
  6603/6646/6689 at y 12700 and 6538/6580/6624/6668 at y 13300.
- **Every select track runs on through its second pad** (view `n7_pads.png`, 4x, both metal shots and
  the clean shot: a ring with a bright centre on a widened row-end pad, the track at full width above
  and below). `tools/follow.py` stops at each ring; `tools/tl5_tracks.py v X 13230 14100` shows the
  ring's two dark stretches (14-17 px) and metal on both sides; `tools/follow.py 6580 14062 S` and
  `6538 13780 S` run to y 16192 and 16150. Guide, trap 32.
- No other pad on a track: `tools/tl5_tracks.py v` down each select track from y 13230 to 15000, down
  x 7468 (y 12890-13885) and x 7556 (y 12995-13900): only the 8-13 px bars of the rows crossed (channel
  2's eight rows, the rows y 13701-14004, `bc1`'s six lines y 14089-14304, the rows y 14354-14914).
  The south boundary: view `ct_o5.png` (3.2x): four plain tracks across y 15000.
- The four rows east of their pads (views `n6_rows.png`, overlay `ct_o2.png`, 1.14x; `ct_stair.png`,
  3.1x): straight, the same y within 1 px at x 6690, 7080, 7210 and 7534, under about twenty tracks
  each, no pad on any. Two more rows of other nets lie between them (y 13744 and y 13852, both from
  west of x 6500; not drawn). A metal staircase (the six data lines of `cdp4`'s row D on their way to
  `bc1`'s lines y 14089-14304; not drawn) crosses the band, and **one of its steps lies on
  `rsel17_buf`'s row y 13809 for 80 px** (x 7267-7347; the other steps lie between rows or on row
  y 13852): no pad, no ring, the clean shot's row unbroken under it (tile 5 of `ct_c1.png`, 3.6x, four
  shots): no contact (Ambiguity 4).
- `tools/tl5_tracks.py h` along the ten row stretches lists greenish stretches in the clean shot
  (thirty-odd; the longest (6669,13701), (6712,13701), (7061,13809), (6712,14004)): tiles at 3.6x in
  four shots (`ct_c1.png`): they are the row's open stretches between two tracks, olive in the clean
  shot; every track crosses at its own width in both metal shots (Ambiguity 5).
- At x 7550 (view `n11_east.png`, 4x): the four rows run on under the track x 7556 to the gate group's
  diffusion column under the wide metal x 7598-7650, where each is a gate band: sel1's row steps 12 px
  north at x 7548 (band y 13677-13698), sel3's continues (13792-13812), sel4's and sel2's continue
  (`n5_ldsouth.png`). The wide metal has contacts onto the column at (7607,13718) and (7607,13838).
  Rows y 13744 and y 13852 end there too (y 13852 steps south to a band y 13862-13882).
- **`cdp4_rst`'s south end** (views `n3_rstld.png` 3.6x, `ct_o4.png` 3.3x): the pad (7467,13897) has a
  ring with a bright centre in both metal shots and a green hole in the clean shot
  (`tools/textmap.py 7438 13860 7500 13930 3`); the poly leaves its lower edge east as a band
  y 13906-13927, passes under the track x 7511 (the metal bright throughout, one edge bar each side:
  no contact) and ends on the west outline of the box at x about 7532.
- **The box (7535-7580, 13903-13940) and `bc1_ld_a`'s track over it** (`tools/textmap.py 7526 13890
  7590 13955 3`, against the known through pad (5713,12443) and `cdp4_rst`'s pad in the same form;
  `tools/tl5_tracks.py v 7556 13860 13990`): neither metal shot shows metal for 51 px (y 13898-13949);
  no bright centre in either (chip 2 reaches ground level at one spot west of the track's line, chip 1
  at one spot on it, (7557,13929): Ambiguity 9); the clean shot shows a heavy outline with a plain tan inside and no green hole, in
  protected colours (so metal was over it). The track is at full brightness to y 13897 and again from
  y 13949, where it runs on to the corner (7556,13982) (`tools/follow.py 7556 13960 S`: west to
  x 7442; `7452 14040 N`: the same piece from the other end). The arm y 13975-13989 lies over field
  between the rows y 13961 and y 14004; the track x 7448 crosses row y 14004 without a pad
  (`ct_o4.png`). `bc1` draws the same metal from (7448,14050) south (`trace/bc1.txt` line 214).

Piece `d6` (pad contacts with `tools/busl_padc.py` in both metal shots; row centres with
`tools/busl_rowy.py 7578 8880 9145` in the open column east of the last track; arm heights with
`tools/sel_cut.py v` between the tracks; track centres with `tools/sel_cut.py h` at fifteen heights;
metals 13-17 px wide, drawn 14; every row is poly, 22-25 px between its edge lines):

| Line | Net | Row at x 7600 (y) | Pad at its west end | Track from the pad | Step west at y | Long run x | Lower step west at y | Lower x, onto `bc1`'s metal at y 14040-14050 | `bc1`'s line and contact |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `mac13` | 9123 | (7336,9122) | 7338 | 9190 | 7252 | 13722 | 7189 | line 1, y 14089, (7188,14091): the foot of `mac13` |
| 2 | `mac12` | 9080 | (7380,9080) | 7382 | 9234 | 7296 | 13766 | 7231 | line 2, y 14132, (7230,14131): the foot of `mac12` |
| 3 | `mac11` | 9036 | (7423,9036) | 7426 | 9276 | 7339 | 13810 | 7274 | line 3, y 14175, (7274,14172): `mac11` |
| 4 | `mac10` | 8993 | (7467,8994) | 7468 | 9320 | 7382 | 13855 | 7317 | line 4, y 14218, (7317,14217): `mac10` |
| 5 | `mac9` | 8949 | (7510,8950) | 7512 | 9363 | 7426 | 13898 | 7360 | line 5, y 14261, (7361,14260): `mac9` |
| 6 | `mac8` | 8906 | (7553,8905) | 7556 | 9407 | 7468 to y 12835; east to 7512; south | 13938 | 7404 | line 6, y 14304, (7405,14304): `mac8` |

- The north end (view `d6_north_m.png`, 2.3x, chip-2 metal shot with every package's trace; overlay
  `d6_o1.png`, 1.65x, metal and clean shots): six pads in a staircase, 43 px apart both ways, each a
  ring with a bright centre on the widened west end of its row; one metal leaves each pad south; the
  rows run east under the tracks of the lines north of them (plain crossings: `tools/tl5_tracks.py v`
  down the six upper tracks shows only 8-13 px edge bars) to x 7600, where `trace/cdp3.txt` draws them
  on (lines 215-235; its y within 1 px of these). The six upper arms are plain right-angle steps over
  field. North-west of the pads lies the diagonal bundle (not this piece).
- The long runs: `tools/sel_cut.py h` gives 7252, 7296, 7339, 7382, 7426, 7468 at y 9450, 9800, 10400,
  11000, 11600, 12700 (no step). `tools/tl5_tracks.py v` down all nineteen vertical segments
  (`cache/scratch/busl/d6_scan.txt`): no stretch of 18 px or more without metal in both chips; only
  the 8-16 px edge bars of the rows crossed (`lc3`'s
  rows y 9561-9814, two rows y 10041-10072, the top band y 10300-10680, channel 1, the rows
  y 12210-12241, 12469-12543 and 12728-12804, channel 2, the rows y 13685-13870). `tools/tl5_tracks.py
  h` along all thirteen arms: no gap, no hole.
- No pad or contact on the way. `tools/follow.py`'s contact candidates and the scan's greenish
  stretches of the clean shot, as tiles at 3.4x in three or four shots (`d6_c1.png`, `d6_c3.png`):
  (7382,11275), (7252,12579), (7253,10992), (7295,10986), (7338,9382), (7427,11596) are spots at the
  edge of a plain track over field (nothing beneath to tap); (7296,10057), (7382,9666), (7426,9667),
  (7468,9709), (7467,9699), (7512,13600) are plain crossings of a poly row, the track at its own
  width, no ring. The six tracks cross `mac6`'s poly row y 12745 without a pad (`d6_c2.png`,
  4x, both metal shots and the clean shot).
- Line 6's corner at y 12835 (x 7468 to 7512) ends 16 px above `cdp4_rst`'s north pad, with open
  ground between (piece `ctl`'s text map); from there the track lies over `mac7`'s poly column
  (y 12920-13332) and crosses `cdp4_rst`'s poly (y 13906-13927), without a contact on either
  (`tools/tl5_tracks.py v 7512 12845 13930`: edge bars only).
- The lower staircase (view `d6_stair_m.png`, 3.6x, chip-2 metal shot; overlay `d6_o2.png`, 1.85x,
  metal and clean shots): six right-angle steps, each arm 65 px long; no track goes on south of its
  arm and no lower track north of it. A seventh track west of them (x 7210, stepping along y 13678 to
  x 7142; another net, not drawn) has the same shape. Line 3's arm lies on `rsel17_buf`'s row y 13809
  and line 4's on the undrawn row y 13852, each for 80 px (Ambiguity 4). Line 5's corner (7426,13898)
  is 20 px west of `cdp4_rst`'s south pad: `tools/px.py row 13898 7424 7470 3 metal,metal1,acid1b`:
  metal to x 7431, a dark edge, bare ground at x 7442-7449 (red 124-156 in both chips, the clean shot
  green 120/159/82), the pad's ring from x 7451.
- Chip 2 alone shows dark notches on the metal at (7366,13853), (7512,13066-13076) and
  (7512,13270-13282) (round-5 reviewer; `tools/px.py pt 7366,13853 7512,13071 7512,13276 7512,13150
  all`: chip-2 metal 116/76/22, 43/22/16, 72/40/29 against 164/115/62 on the plain track; chip-1 metal
  157/115/31, 211/148/97, 184/140/82; the clean shot protected, 216-218/160-166/112-121, no hole):
  marks on chip 2's metal, not contacts. In the clean shot the row-end pads of lines 1 and 2 are
  stained red (142/40/28, 139/40/27 at the contact) and show no green hole; their contacts rest on the
  ring and bright centre in both metal shots (`tools/busl_padc.py`: red 225/179 and 220/212) and, for
  pad 1, the hole in the chip-2 stripped shot.
- The south ends (view `d6_o3.png`, 3x, chip-2 metal shot with every package's trace): each track
  ends on the pad of its own line of `bc1`'s, in a staircase; `tools/tl5_tracks.py v` from each pad on
  south: no metal in either chip for 60 px or more beyond any of the six. Line 1's track is dark for
  20 px (y 14067-14087) just north of its contact, the others for 15-19 px: the pad's ring with the
  row's north edge. Another metal turns south at about (7187,14165), 70 px below line 1's pad
  (`tools/textmap.py 7160 14080 7216 14180 4`: no metal between them in either chip): not joined.

Piece `sr` (the line with `tools/follow.py --gap 16`, in stages (`--max 60` .. `900`) through the
diagonal; track centres with `tools/sel_cut.py h` at twenty heights and arm heights with `sel_cut.py v`;
one metal 13-18 px wide, drawn 14):

| Stretch | From | To | What it passes |
|---|---|---|---|
| `eofw`'s metal | the corner pad (7446,8732) | (7466,8800) | drawn in `trace/eofw.txt` (`M 7466,8745 y8800`) |
| south, x 7467 | y 8795 | y 8910 | the poly y 8850-8875 that leaves the pad (7425,8862) east (edge bars y 8846-8855, 8870-8878) |
| diagonal, x + y = 16377 | (7467,8910) | (7209,9168) | field; 57 px north-west of piece `d6`'s row-end pads |
| south, x 7209 | y 9168 | y 13680 | `lc3`'s rows y 9561-9814, the rows y 10041-10072, the top band, channel 1, the bands y 12210-12241, 12469-12543, 12728-12804, channel 2 |
| west, y 13680 | x 7209 | x 7145 | field (between channel 2's last row and row y 13701) |
| south, x 7145 | y 13680 | y 14176 | rows y 13701 (`rsel14_buf`), 13744, 13809 (`rsel17_buf`), 13852, 13961, 14004, `bc1`'s lines 1 and 2 (y 14089, 14132) |
| east, y 14176 | x 7145 | x 7187 | lies on `bc1`'s line 3 (the poly row y 14175, `mac11`) for 45 px |
| south, x 7187 | y 14176 | y 14285 | `bc1`'s lines 4 and 5 (y 14218, 14261) |
| east, y 14285 | x 7187 | x 7231 | between line 5 and line 6 (y 14304) |
| south, x 7231 | y 14285 | y 14588 | line 6 and the rows y 14354-14567 |
| west, y 14588 | x 7231 | x 7187 | between the rows y 14567 and 14611 |
| south, x 7187 | y 14588 | y 15000 | the rows y 14611-14914 (piece `lc9`'s) |

- The north end (view `sr_n1.png`, 2.5x, chip-2 metal shot with every package's trace; overlay
  `sr_o1.png`, 1.9x): the metal comes south from `eofw`'s corner pad at its own width, crosses the poly
  that runs east from another line's pad (7425,8862) (two edge bars, the metal bright between them; no
  ring) and turns into the diagonal at y 8910. Three more diagonals lie north-west of it (other nets;
  one ends on that pad). The diagonal is plain, over field, and turns south at (7209,9168), 45 px west
  of `d6`'s line 1 (x 7252).
- The long run: `tools/sel_cut.py h` gives 7208-7210 at y 9250, 9450, 9800, 10400, 11000, 11600, 12200,
  12700, 13300, 13600 (no step). `tools/tl5_tracks.py v` and `h` on all ten straight segments
  (`cache/scratch/busl/sr_scan.txt`): edge bars of 8-13 px at every row crossed, and four longer
  stretches, each looked at as a tile at 4x in both metal shots and the clean shot (`sr_c1.png`,
  `sr_c2.png`): (7209,9176-9243), chip 1 only, a dirt blob on chip 1's metal (chip 2 plain);
  (7231,14373-14394), chip 1 only, dirt rings wider than the track (chip 2 plain); (7187,14678-14694),
  17 px, the north edge of row y 14697 with a red spot on chip 1; and **(7145,13728-13749), 22 px
  without metal in both chips, on the poly row y 13744: Ambiguity 13**.
- The follower's contact candidates: (7207,9579), where the track crosses `cdp3_cw_c7`'s poly row (the
  clean shot olive under the track for 7 px, gap rings at x 7232; the metal at its own width in both
  metal shots, no ring: guide, trap 15); (7208,12618), a green spot at the track's west edge over field
  (nothing beneath).
- The seventh step and the three jogs (views `sr_s1.png`, `sr_s2.png`, 2.9x, both metal shots and the
  clean shot; overlay `sr_o2.png`, 1.4x): right-angle corners, the metal continuous round each in both
  chips. `tools/follow.py 7188 14215 N` and `S` and `7186 14630 N` and `S` each run to the next corner
  both ways. The arm y 14176 lies on `bc1`'s line 3 between x 7145 and 7187: no pad, no ring, the clean
  shot's row plain under it (`tools/tl5_tracks.py h 14176 7150 7182`: no gap, no hole): no contact
  (Ambiguity 4). `d6`'s line 1 ends on its pad (7188,14091) 70 px north of the corner (7187,14176):
  bare ground between (piece `d6`'s text map). Another net's track at x 7143 (from an arm y 14390 to a
  pad (7143,14480)) begins 200 px south of the corner (7145,14176): rows only between them.
- South of y 15000 (view `sr_s3.png`, 1.03x, metal and clean shots; not drawn): the track runs on at
  x 7186 over `tla`'s poly (y 15334-15444) to a corner (7186,15482), west to x 7103 and south between
  the pads and gates of `bc1`'s group; `tools/follow.py 7186 14630 S` ends at (7100,16279) with contact
  candidates at (7100,15596-15660). None of it has been read.

Piece `kb` (pad contacts with `tools/busl_padc.py` in both metal shots; the row with
`tools/busl_rowy.py 7585 9410 9480`; the track with `tools/follow.py --gap 16` both ways and
`tools/sel_cut.py h` at six heights (7554-7556); metal 13 px wide, drawn 14):

| Net | Row at x 7600 (y) | Pad at its west end | Track | South end |
|---|---|---|---|---|
| `bus_eq_r15` | 9449 (poly, 24 px between its edge lines) | (7554,9450) | x 7555 south, 1,670 px | contact (7555,11118) on a diffusion pad (7538-7584, 11096-11144); a diffusion band y 11095-11127 east to x 7600 and on under the VSS rail |

- The north pad (view `b_ends.png`, tile 1, 3x, both metal shots and the clean shot): a ring with a
  bright centre on the widened west end of the row; field west of it; no metal north of it
  (`tools/follow.py 7555 9600 N` ends at y 9446; the upper arm of `d6`'s line 6 passes 25 px north, with
  open ground between: piece `d6`'s review). `trace/cdp3.txt` draws the row from x 7600 at y 9450.
- The track: `tools/tl5_tracks.py v 7555 9470 11095`: only the 8-12 px edge bars of the rows crossed
  (`lc3`'s rows y 9561-9814, y 10041-10072, the top band y 10298-10680); one stretch where chip 2 alone
  fails (y 10897-10916) and one greenish in the clean shot (y 10877): tiles at 4x (`b_c1.png`): dark
  specks on chip 2's metal over plain field, chip 1 plain; and the follower's candidate (7554,10070), a
  plain crossing of the poly row y 10056.
- The south end (views `b_s1.png` 3.2x, `kb_o1.png` 4x, chip-2 metal shot and clean shot): the track
  ends on a pad with a ring and a bright centre in both metal shots and a black pit in the clean shot
  at (7555,11113); no metal south of it (`tools/follow.py 7555 9600 S` ends at y 11126). The pad is
  plain tan inside a heavy outline in the clean shot (`tools/px.py row 11112 7520 7605 5`:
  193-197/164-176/115-126 under the pad's metal, red minus green 20-29, against 215/160/113 for poly
  under a track): **diffusion**, not poly. East of the pad a band between two edge lines (y 11095 and
  11128; `tools/busl_rowy.py 7590 11090 11170`) runs to the VSS rail and is the same tan under the
  rail's edge (194/176/122 at x 7595-7605). Nothing else leaves the pad: field west and south; the
  olive strip with dark outlines that runs north from the pad's north-east corner at x 7575-7592 (run 5
  noted it as "a thin line from the north") is in the clean shot only, all the way up the 38 px gap
  between the track and the rail (`tools/px.py row Y 7562 7602 4` at y 9900, 10950, 11060: both metal
  shots plain ground, 154-169/124-151/80-88 in chip 2, with no edge line between the track's and the
  rail's; the chip-2 stripped shot field, red minus green about 0; tiles `b_c1.png`): the gap's mark,
  not layout (guide, trap 2). The dark bar across the band at x 7585 in the clean shot is not
  in either chip-2 shot (metal 160-168, stripped 121-153 at x 7580-7585): the mark of the gap between
  the pad's metal and the rail (guide, trap 2). Ambiguity 14.

Piece `n2`, `x68`, `x69` (each line with `tools/follow.py --gap 16`, piece `n2` in stages `--max 300` ..
`4700`; track centres with `tools/sel_cut.py h Y` at seven heights north of the step and five south;
arm heights with `sel_cut.py v`; the two-chip metal test `tools/tl5_tracks.py v/h` on all nine
segments, kept in `cache/scratch/busl/n2_scan.txt`; views `n2_step.png` (3.4x metal), overlays
`n2_o1.png` (the step), `n2_o2.png`, `n2_o3.png` (both edges, 4x, every package's trace)):

| Piece | Net | South edge | South run x | Arm y | North run x | North edge |
|---|---|---|---|---|---|---|
| `n2` | `bd1_n2` | (6711,15000), onto `eof`'s `M 6711,15000 ..` (piece `n2w`) | 6711 | 13247 | 6776 | (6776,10400), onto `eof`'s `M .. 6775,10400` (piece `n2n`) |
| `x68` | `clk_w` | (6754,15000), on south | 6754 | 13290 | 6820 | (6820,10400), on north |
| `x69` | `rst` | (6841,15000), on south | 6841 | 13376 | 6906 | (6906,10400), on north |

All three are 14-16 px wide throughout (`sel_cut.py`). The nest, from the west: `rsel17_buf`'s L (arm
y 13160), `rsel16_buf`'s (13208), `n2`'s, `x68`'s, `trunks`' line (x 6862 north, arm y 13332, x 6798
south), `x69`'s. What the scan flagged, all looked at (tiles `n2_c2.png`, `n2_c3.png`, `n2_c4.png` at
3.2x in four shots):

- No stretch of 18 px or more without metal in both chips on any segment: the longest is 16 px
  ((6906,12034-12050)), the rest are the 8-13 px edge bars of the poly rows crossed (about 100 on
  each line).
- Stretches of 20-38 px where one chip alone fails the metal test, fourteen places: `n2` (6776,10553),
  (6776,11956), (6776,12101), (6776,12528), (6711,14256); `x68` (6754,13330), (6754,13461),
  (6754,13801), (6754,13960), (6754,14184), (6754,14560), (6754,14590), (6820,10469), (6820,12224),
  (6820,12655), (6820,12766); `x69` (6906,10619), (6906,11900), (6841,14566), (6841,14212). In each
  the other chip shows the metal bright and of the same width, with no ring; (6820,12655) is a speck
  on chip 2.
- The clean shot is greenish (red minus green under 24, down to -30) under a track at some row
  crossings: on x 6711 at y 13548, 13590, 13633, 13699, 14004, 14178, 14220, 14437, 14698; on x 6754 at
  y 13547, 14264; on x 6841 at y 13417, 13588, 14089, 14910. **The colour goes by crossing, not by row**
  (the reviewer's correction of this run's first wording, "greenish under every track"; `tools/px.py pt`
  in the clean shot: row y 13417 is 221/166/113 under x 6668 and 222/167/120 under x 6711, salmon, and
  126/158/99 under x 6841; row y 14089 is 183/111/74 under x 6711 and 142/161/102 under x 6841). None is
  read as a contact, on these grounds: neither metal shot shows a ring, a pad or a widening at any of
  them (the track is bright and 12-15 px wide across each; `tools/textmap.py 6690 13524 6780 13572 3
  --acid`, `6822 13400 6862 13434`, `6822 14074 6862 14104`; tiles and the reviewer's `green_rows.png`,
  `green_13417.png` at 4.5-5.8x); the green patch is the whole protected width (about 25 px) by the
  row's height, wider than the metal, where a contact's hole is about 12 px inside a pad; and `n2` is
  greenish over both `rsel14_buf`'s row (y 13701) and `rsel15_buf`'s (y 14004), where contacts would
  short the two selects (guide, trap 15). View `n2_c5.png`.
- `x69`'s arm lies on the poly row y 13375 (piece `ch1`: `mac6`) from x 6841 to x 6906
  (`textmap.py 6824 13354 6924 13400 3 --acid`; view `n2_c6.png`, 5x, three shots): the metal is a
  plain bar 14 px tall in both chips with no ring and no pad (a notch at x 6882 in chip 2 only), and
  the clean shot under it has no hole (olive-yellow from x 6835 to 6890, red-orange under the
  corner). Two nets (guide, trap 13). `trunks`' arm lies the same way on the row y 13332.
- The four corners nearest to pads: `rsel14_buf`'s and `rsel15_buf`'s pads at x 6736 (y 12225, 12485)
  are 40 px west of `n2`'s north run; the metal test at both heights shows the gap
  (`sel_cut.py h 12300`: 6776 w15, no run between 6740 and 6769).

### Pieces `r12`, `r13` (run 8): the read selects of R12 and R13

Method as for `n2`: `tools/follow.py --gap 16` from both ends and from the middle of each run;
centres by `tools/sel_cut.py h` at fifteen heights and `v` on the four arms; the two-chip metal test
and the clean shot's hole test on all ten segments (`tools/tl5_tracks.py v/h`, kept in
`cache/scratch/busl/r8_scan.txt`); pads by `tools/busl_padc.py`; rows on views of both stripped shots.

| | lower run | arm 1 | middle run | arm 2 | upper run | tap (contact) | row |
|---|---|---|---|---|---|---|---|
| `r12` `rsel12_buf` | x 6452, y 15000-12984 | y 12984 | x 6516 | y 12097 | x 6690 to y 10400 | (6452,13854); chip 2 (6453,13855), chip 1 (6451,13853) | y 13852, 20 px, from the pad to x 7550; step south at x 7528-7550 to y 13873 |
| `r13` `rsel13_buf` | x 6494, y 15000-13028 | y 13028 | x 6560 | y 12141 | x 6733 to y 10400 | (6495,13744) in both chips | y 13744, 20 px, from the pad to `cdp4`'s block (7550-7578, 13732-13770) |

- **The two taps are contacts** (views `r8_taps_a.png`, `r8_taps_b.png`, 5x, four shots): each has the
  metal widened to a round pad with a dark ring and a bright centre in both metal shots, a poly pad
  about 45 x 34 px with a hole in the clean shot (`tl5_tracks`: red minus green down to 8 at
  (6452,13854), (6494,13750)) and a pitted box in the chip-2 stripped shot. The follower stops on
  `r12`'s pad from both sides (trap 32: the metal goes on through it; the two-chip test shows the two
  halves of the ring, y 13831-13849 and 13858-13873, and metal beyond) and runs through `r13`'s. Each
  pad's poly leaves east only: pink field west, north and south of both pads in the clean shot.
- **The rows are poly** (trap 39; `tools/px.py pt` in open gaps between tracks: chip-2 metal blue
  42-65, chip-1 green 71-113, at (6516,13744), (6730,13744), (7100,13744), (6473,13852), (6516,13852),
  (7100,13852), (7538,13852)) and continuous from pad to end in both stripped shots (views
  `r8_rows_w.png`, `r8_rows_e.png`, 2.1x, all traces outlined): no pad, no widening, no second end.
  The dark dots on them in the clean shot are at the gaps between tracks (trap 2).
- **Row y 13852's east end is a Z** (views `r8_east_a.png` 5x, `r8_step.png` 8x): the row (y 13842-
  13862) ends at x 7550 and the poly goes on south from x 7528-7550 into the row y 13862-13884 that
  `cdp4` draws from x 7545 east. In the open column x 7538 the chip-2 metal shot is poly colour
  without a break from y 13845 to 13881 (`tools/px.py col 7538 13836 13890 3`: 143-157/125-138/51-58,
  the dark edges at y 13839-13842 and 13884-13887). Row y 13744 meets `cdp4`'s block without a step.
- **Two arms**: y 12097 lies for 170 px on `mac5`'s poly row (piece `ch1`, y 12095); no pad,
  no ring, no dark stretch in either chip and no hole in the clean shot along it (`tl5_tracks.py h
  12097 6530 6675`; views `r8_arms_m.png`, `r8_arms_c.png`, 4.6x; one dark dot at (6625,12086) on the
  row's north edge in the clean shot only): two nets (traps 13, 15). The arm y 12141 lies over field
  (pink in the clean shot); `mac6`'s row ends at its pad (7510,12137), far east of it.
- **Metal test**: one stretch of 14 px or more without metal in both chips that is not a pad's ring:
  (6452,13372-13389), 18 px (Ambiguity 15); then (6494,13618-13633) 16 px and (6690,10622-10635)
  14 px. Stretches of 20 px or more where one chip alone fails: (6452,14140-14169), (6452,14289-14322),
  (6494,13614-13633), (6494,14550-14582), (6690,11861-11881), (6732,11078-11098), (6732,12035-12054),
  and (6652-6674,12097) on the arm. Clean-shot hole candidates besides the taps: (6494,14786) (the row
  y 14784 is dark red-brown there under every track). All looked at in four shots (tiles `r8_c1.png`,
  `r8_c2.png`, 3.6x): in each the other chip shows the metal bright and of the same width, no ring,
  no pad. The follower's candidates (6494,14914), (6497,14774) are the crossings of `rst_a`'s and
  `lc3_w9947`'s rows: plain.
- Overlays: `r8_o1.png` (taps, 4.3x, metal and clean), `r8_o2.png` (lower corners), `r8_o3.png`
  (arms), `r8_o4.png` (east ends, all traces).

### Pieces `e6`, `p2` (run 9): what arrives from `lc3` west of piece `lc9`

Method as for `lc9`: `tools/follow.py --gap 16` on each line (it loses the two western diagonals
where they cross the two polys, and is restarted from the tracks); centres by `tools/sel_cut.py h`
at six heights on the tracks and `v` at three cuts on the arms; diagonals from `lc3`'s end points
(each 45 degrees, checked by overlay `r9_o1.png`); the two-chip metal test and the clean shot's hole
test on all nineteen straight segments (`tools/tl5_tracks.py`, kept in `cache/scratch/busl/r9_scan.txt`);
pads by `tools/busl_padc.py`; rows by `tools/busl_rowy.py` in open columns; polys on views of both
stripped shots.

| Line | at y 10400 | turns south at | vertical x | arm y | track x | follower's end south of the region |
|---|---|---|---|---|---|---|
| `cdp3_cw_c7` | 5915 | y 10624 | 5691 | 10928 | 5322 | (5326,15381) |
| `cdp3_cw_c6` | 5851 | 10603 | 5648 | 10884 | 5279 | (5284,15859) |
| `cdp3_cw_c5` | 5785 | 10581 | 5604 | 10840 | 5235 | (5239,16506) |
| `cdp3_cw_c4` | 5722 | 10560 | 5562 | 10796 | 5192 | (5194,16981) |
| `cdp3_cw_c3` | 5655 | 10537 | 5518 | 10752 | 5148 | (5151,17462) |
| `cdp3_cw_c2` | 5588 | 10514 | 5474, to the pad (5473,10707) | poly row y 10750, from the pad to the pad (5102,10750) | 5105 | (5107,17938) |

- **The sixth line's hop** (views `r9_knot_c.png`, `r9_knot_m.png` 4.6x; `r9_row10750.png` 2.9x, four
  shots; overlay `r9_o2.png`): the pad (5473,10707) has a ring and a bright centre in both metal shots
  and a hole in the clean shot's poly pad; field (pink) lies north, east and west of the pad, so it is
  not on `rst_n`'s column above it or on `eof_w16213`'s row; its poly leaves south into the row
  y 10750 (edges y 10740 and 10761), which is poly colour without a break in both stripped shots from
  x 5490 to the pad (5102,10750). The fifth line's arm lies on that row from x 5148 to x 5518: the
  dark line across the arm at x 5488 is the edge of the pad's poly underneath (trap 3), not a break
  (bright metal on both sides in both chips). **The pad (5102,10750) and the fifth line's corner are
  two metals** (trap 16): between the pad's ring (x 5112-5121) and the corner's west edge (x 5136)
  both metal shots show open poly (`tools/px.py row 10750 5088 5168 3`: chip 2 121-143/54-112/17-45,
  chip 1 151-167/75-100/42-48 at x 5124-5133; metal is 184-217/149-208/72-97 on the pad and
  192-226/135-174/59-103 on the corner).
- **Dim stretch on the fifth line's arm** at x 5158-5181, y 10752: chip 2 fails the metal test for
  20 px, chip 1 is bright there (176-207) but for a speck at x 5176-5182; the arm's two edge lines run
  through (`tools/textmap.py 5086 10728 5206 10782 3`).
- **Metal test on the tracks**: stretches of 14 px without metal in both chips at (5322,11906-11919),
  (5235,11491-11504), (5235,14898-14912), all row crossings; one chip alone for 20 px or more at
  (5322,13232-13262), (5322,12424-12456), (5192,14390-14409), (5192,13856-13888), (5192,14333-14366),
  (5148,13381-13414), (5148,14846-14871), (5106,13219-13242), (4909,11470-11490), (4822,13815-13868).
  The follower's contact candidates: (5320,12779), (5321,13699), (5321,13740), (5321,14137),
  (5321,14305), (5321,14579), (5278,12257), (5277,14287), (5235,13739), (5235,14076), (5235,14263),
  (5191,14883), (5148,14372), (5104,14178), (4909,11982). All looked at in three shots (tiles
  `r9_c1.png`, `r9_c2.png`, `r9_c3.png`, 2.9x): plain crossings or specks, no ring, no pad, no hole.
  The mark at (5225-5238,14265-14285) is a loop of debris on chip 1 (in its metal shot and its clean
  shot; chip 2's stripped shot has nothing there and its metal a smudge 10 px away; `r9_x14270.png`).
- **The clean shot is greenish under every one of these eight tracks on every one of the eight
  diffusion rows** of piece `h8` (y 11343, 11819, 12296, 12773, 13252, 13731, 14207, 14899; red minus
  green 17 down to -19, 6-11 px long, the same on all tracks): the rows' own colour under a track,
  sixty-four crossings alike, with no ring or pad at any (trap 15).
- **`rst_n`'s poly** (views `r9_knot_c.png`, `r9_knot_a.png` 4.6x in both stripped shots; overlay
  `r9_o3.png`): column x 5464-5486 from y 10400 to a foot at y 10590-10608, the foot west to x 5397, a
  diagonal to (5333,10663), the row y 10663 (edges y 10652 and 10675: `tools/busl_rowy.py` at x 5040,
  5100, 5200, 5300; poly, chip-2 blue 56-63) west under the wide VCC branch to the pad (4907,10663)
  (view `r9_p2_w.png` 2.1x, three shots; pads `r9_wpads_a.png`, `r9_wpads_b.png` 3.8x, four shots:
  ring, bright centre, hole; the poly leaves east only). The sixth line's metal x 5474 lies on the
  column from y 10514 to 10608 with no pad, ring or hole (traps 13, 15).
- **`eof_w16213`'s poly**: column x 5530-5552 from y 10400 to y 10650, the row y 10641 west to x 5457
  (under the metals x 5518 and x 5474), a diagonal to (5394,10706), the row y 10706 (edges y 10695
  and 10718) west to the pad (4822,10708). Under the metal x 5474 at (5476,10643) the chip-2 stripped
  shot has a dark spot about 10 px across; both metal shots are bright there between the row's two
  edge bars and the clean shot has no hole (`tools/textmap.py 5452 10620 5500 10662 3 --acid`): no
  contact. The two rings on the row in the clean shot at (5492,10640), (5540,10635) are in the gaps
  between the metals (trap 2; not in the chip-2 shot). The track x 4909 crosses the row y 10706 30 px
  below its own pad: bright metal with the two edge bars in both chips, the row not widened; the clean
  shot is greenish under the track there (14 px, red minus green -4), as on other crossings.
- **The track x 4909's south end** (view `r9_pad15088.png` 4.4x; overlay `r9_o5.png`): the pad
  (4909,15087), ring and bright centre in both chips, a hole in the clean shot's poly pad; bare ground
  below the pad in both metal shots (`tools/tl5_tracks.py v 4909 15030 15440`: no metal from y 15093 to
  15409, where `rst_ma`'s track begins on the same position: trap 33); field west and south of
  the pad; the poly leaves east. **The row y 15088** (view `r9_row15088.png` 1.5x, three shots, all
  traces): poly from the pad to `bl0`'s piece at x 5700, with no pad on it; open stretches read poly in
  both metal shots (at x 5511-5526: chip 2 145-163/93-124/51-57, chip 1 146-152/65-90/45; the same gap
  is dark in both stripped shots, residue between two metals, trap 2). A metal jog of another net
  (from x 5495 north to x 5410 south) lies on the row from x 5400 to x 5500: a plain bright bar in both
  chips, no ring, no pad, no hole in the clean shot (views `r9_x15088_a.png`, `r9_x15088_b.png` 3.9x,
  four shots; `tools/textmap.py 5484 15066 5544 15108 3 --acid`).
- Overlays: `r9_o1.png` (the staircase, 1.5x), `r9_o2.png` (the hop), `r9_o3.png` (the polys' corners),
  `r9_o4.png` (the west pads), `r9_o5.png` (the south pad).

### Pieces `fb`, `fa` (run 10): the foot rows y 14870, y 14827 and their tracks

Method as for `n2` and `r12`: `tools/follow.py --gap 16` from the foot, from the middle and from the
upper pads (`fa`: (6927,14700) N: corners (6927,13466) E, (6991,13460) N, end (7162,8838) after
5,940 px; `fb`: (6949,12500) N: end (7121,8794), S: corners (6947,13422) W, (6885,13421) S, end
(6885,14847); north of the upper pads: (7122,8590) N ends (7120,7210), (7164,8545) N ends (7164,7169));
centres by `tools/sel_cut.py h` at 21 heights and, in both chips, every 10 px of all six straight runs
(1,422 samples: none more than 4 px off its track in both chips, median width 15 px); the diagonals by
`sel_cut.py h` every 20 px from y 9080 to y 8780 (x + y constant: 15986 for `fb`, 16052 for `fa`; the
bright runs between the diagonals in such a cut are bare ground, chip 2, trap 30); arms by `sel_cut.py
v`; pads by `tools/busl_padc.py`; rows by `tools/busl_rowy.py` (poly: blue 50-60); the two-chip metal
test and the clean shot's hole test on every straight segment (`tools/tl5_tracks.py v/h`, kept in
`cache/scratch/busl/f10_scan.txt`).

| | foot row (poly) | foot pad (contact) | lower run | arm | upper run | diagonal | pad | poly column | pad | metal north | end pad | row west |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `fb` `r8_b4_q` | y 14870, 24 px, x 6885-7550 | (6885,14871) | x 6885 | y 13421 | x 6949, y 13421-9037 | (6949,9037)-(7122,8864) | (7121,8797) | x 7112-7136, y 8797-8627 | (7121,8627) | x 7121, y 8627-7214 | (7120,7214) | y 7214, 23 px |
| `fa` `r8_b5_q` | y 14827, 24 px, x 6927-7550 | (6927,14827) | x 6927 | y 13463 | x 6992, y 13463-9060 | (6992,9060)-(7165,8888) | (7163,8842) | x 7155-7177, y 8842-8581 | (7164,8581) | x 7164, y 8581-7170 | (7165,7170) | y 7171, 24 px |

- **The pads are contacts**: each of the eight has a dark ring and a bright centre in both metal shots
  on a poly pad (views `f10_foot.png` 2.65x three shots, `f10_ncol.png` 3.2x three shots, `f10_nend.png`
  2.5x three shots; the two end pads and `fb`'s two upper pads show a green or pale hole in the clean shot; the two foot
  pads and `fa`'s diagonal pad are red there without a hole (red minus green 56-80 across the pad),
  with the ring and bright centre in both metal shots and a greenish patch inside the pad in the
  chip-2 stripped shot (`tools/textmap.py 6866 14852 6908 14892 3 --acid`, `6908 14808 6950 14848 3
  --acid`; `fa`'s diagonal pad is a pitted box there, `f10_ncol.png`): trap 26's converse).
- **The poly columns** between the diagonal pads and the second pads lie under one metal of `eofw` (y 8662-8680, both columns) and one staircase metal that no package
  draws (y 8704-8722 west of x 7135, over column B; a leg south at x 7140-7152 between the columns;
  y 8748-8765 going east, over column A: `tools/sel_cut.py v 7100`, `v 7146`, `v 7180 8640 8790`;
  corrected after the review): cream under the metals and dark in the gaps in the clean shot, poly orange in the open stretches of the chip-2 metal shot
  (`tools/busl_rowy.py 8712 7095 7190 --horizontal`: 143/111/49); no ring in any crossing metal and no
  hole on either column (`tools/tl5_tracks.py v 7122 8640 8780`, `v 7166 8595 8820`: two dark stretches
  on column B at y 8737 and y 8775, both in the open gaps between the metals).
- **The arms lie on poly rows of piece `ch1`** for 64 px each: `fb`'s on `mac5`'s row y 13418,
  `fa`'s on `mac4`'s row y 13461. No contact (traps 13, 15): the metal is of constant width and
  full brightness along both arms in both chips, without ring or widening (`tools/textmap.py 6864 13400
  6966 13440 3 --acid`; view `f10_arm5.png`, four shots at 2.85x). In the clean shot the row under
  `fb`'s arm is vivid red-orange (red minus green 80-120) where the row under `fa`'s is cream: colour,
  not a hole (a hole is green).
- **Crossings looked at** (tiles `f10_c1.png` .. `f10_c4.png`, 4x, four shots: every stretch the scan
  flagged, 23 places; `f10_c5.png`, 3.2x, three shots: the six rows the northern runs cross, y 7438 ..
  8040): all plain, metal of constant width, no ring, no pad. The longest stretch without metal in
  both chips is 17 px, on `fb`'s track where it crosses `rsel12_buf`'s row y 13852 ((6885,13835-13851)):
  a dark speck on the east half of the metal in chip 2 only, chip 1 bright from y 13844 on, the clean
  shot protected cream with red minus green 48-64 across the whole crossing, against the ring, bright
  centre and hole of that row's real tap 430 px west (`tools/textmap.py 6860 13826 6912 13878 3 --acid`
  against `tools/textmap.py 6427 13832 6479 13872 3`). The others: 15 px at (6927,13555-13569) and
  14 px at (6992,10388-10401) (row edge bars); one-chip stretches of 20-38 px at fourteen places, the
  other chip bright at each; a ring-like spot on chip 1 at (6883,13458) (absent from chip 2 and from
  both stripped shots: dirt); a dark blotch in the clean shot on `rst_ck`'s tap row under `fa`'s
  northern run at (7155-7185, 7640-7655) (both metal shots plain: dirt on chip 1). The greenish rows
  under the tracks (y 13376, 13503, 14219, 14266, 14483, 14742, 9796, 10057) are green under every
  track that crosses them (trap 15).
- **The foot rows between their pads and x 7550** (view `f10_rows.png`, 1.8x, with the trace;
  `f10_e7400.png`, 2.7x, four shots; `tools/busl_rowy.py` at x 6970 .. 7536: centres 14827 and 14870
  throughout): straight, no pad, no step. Row y 14827 lies in the open at x 7355-7445 (no track
  crosses it there: `bc1_ld_a`'s metal jogs east along y 14803 above it): orange-brown poly in both
  metal shots, dark in the clean shot (`tools/tl5_tracks.py h 14827 6950 7550` lists that stretch as
  low red minus green: open poly, not holes). **Over row y 14870 from x 7378 to x 7513 lies
  a wide metal** (about y 14840-14905, its west edge at x 7378; the row's two edges print through it
  as dark lines), **with a limb x 7469-7513 that runs north from it and also crosses row y 14827**
  (`tools/sel_cut.py h 14848 7350 7570`: 7463-7514; `h 14800`, `h 14760`: 7468-7515; corrected after
  the review, which found the limb and the plate's east end: the first reading had the plate run past
  x 7550): it is drawn by no package and is not followed here (believed supply). No contact onto
  either row: the clean shot is protected cream along row y 14870 with no hole (`tools/tl5_tracks.py h
  14870 6905 7550`: none; `h 14827`: nothing at x 7469-7513); the dark blob at (7470,14875) is on chip
  2 only. Under the limb, between the two rows, the clean shot has a grey band (x 7484-7504): read as
  field by the reviewer (no edge line prints through the metal in either chip and the rows are no
  brighter over it; no control under another wide metal).
- **The rows' ends outside the piece.** East of x 7550 (view `f10_east.png`, 1.6x): row y 14827 runs on
  to a pad at about (7794,14826) and row y 14870 to a pad at about (7836,14872), each with a contact
  ring, under `bc1`'s bus metals (not drawn, `bc1`'s region; which way each pad's metal leaves was not
  read). West of the end pads (view `f10_wrow.png`, 1.6x; `tools/busl_rowy.py X 7140 7245`): the rows
  y 7171 and y 7214 are poly at x 7040 .. 6720 and pale bands under `eof`'s two staircase arms
  (y 7166-7180, y 7210-7225) from x 6650 west to at least x 6400: not read.
- Overlays: `f10_o1.png` (the foot pads, 3.1x), `f10_o2.png` (the arms), `f10_o3.png` (the diagonals and
  their pads, 2.2x), `f10_o4.png` (the columns and second pads), `f10_o5.png` (the end pads).

### Pieces `fc`, `fd`, `fe` (run 11): three more Ls of the nest, to `rcs_mv`, `tc2_r5718` and `cdp3`'s rail

Method as for `fb`, `fa`: `tools/follow.py --gap 16` from the foot, from the middle and from the upper
pads (the calls and their ends are in `cache/scratch/busl/survey.md`, "Run 11"); centres by
`tools/sel_cut.py h` at 4 to 11 heights of each run (none more than 2 px off its track); arms and jogs
by `sel_cut.py v`; the diagonals and the northern runs by a two-chip cut, `tools/busl_both.py h/v` (new
this run: the follower's metal test in both metal shots, so that ground bright in chip 2 only does not
count: trap 30), every 20-40 px from y 9140 to y 8810; pads by `tools/busl_padc.py`; rows and poly
columns by `tools/busl_rowy.py` in their open stretches (poly: blue 54-62); the two-chip metal test and
the clean shot's hole test on all 26 straight segments (`tools/tl5_tracks.py v/h`, kept in
`cache/scratch/busl/g11_scan.txt`).

| | north end | northern run | pad | poly column | pad | diagonal (x + y) | upper run | arm | lower run | foot |
|---|---|---|---|---|---|---|---|---|---|---|
| `fc` `rcs_mv` | `tl6`'s poly (6236,6350); column x 6237 (24 px between edge lines) to a pad (6232,6911) | metal y 6913, x 6232-7208; x 7208, y 6913-8625 | (7207,8625) | x 7211, y 8625-8798 | (7206,8798) | (7208,8908)-(7035,9081) (16116) | x 7036 | y 13507 | x 6971 | out at (6971,15000) |
| `fd` `tc2_r5718` | `tc2`'s metal (7533,6400) | x 7533 to y 7279; x 7511 to y 7453; west to x 7360; x 7360 to y 8667 | (7357,8667) | x 7342, y 8667-8798 | (7337,8798) | (7338,8844)-(7078,9104) (16182) | x 7078 | y 13550 | x 7014 to y 14308; x 7058 to y 14438; x 7100 | pad (7098,14525); row y 14524 east |
| `fe` `cur_eq_q_n` | poly row y 8863 from under the rail (x 7592) | - | - | - | (7423,8863) | metal y 8862 to x 7385; (7385,8862)-(7122,9125) (16247) | x 7122 | y 13594 | x 7058 to y 14267; x 7100 to y 14396; x 7144 | pad (7143,14481); row y 14480 east |

- **The pads are contacts**: each of the eight has a dark ring and a bright centre in both metal shots
  on a poly pad, and all but the two foot pads a green hole in the clean shot (views `g2_m.png`,
  `g2_c.png`, 3x, all traces; `g3_w.png`, `g9_o8.png` for (6232,6911); `g1_m.png`, `g1_c.png`,
  `g9_o1.png` for the foot pads, where the clean shot shows a pale centre in a cream pad).
  `tools/busl_padc.py` centres agree within 3 px between the chips.
- **`rcs_mv`'s poly column** (x 6227-6247, y 6350-6900; views `g5_col.png`, 2.25x, three shots, and
  `g9_o3.png` with `tl6`'s trace): one poly from `tl6`'s corner to the pad. Cream under each of the ten
  metals it passes under (at y about 6373, 6415, 6457, 6500, 6542, 6586, 6628, 6673, 6804, 6846: `amrw`'s
  one, `slbus`'s five and four that no package draws), dark red-brown in the open stretch y 6690-6790
  (`tools/px.py col 6236 6690 6830 10 acid,acid1b`: chip 2 stripped 167-181/123-144/62-76, the poly
  orange; `tools/busl_rowy.py 6740 6210 6262 --horizontal`: centre 6237, poly), of one width throughout
  (`tools/tl5_tracks.py rows col 6340 6920 6 6236 6226 6246`: poly at every sample of the centre line
  but single samples in the gaps between the metals). No contact from any of the ten: no pad, no ring,
  and the only low red-minus-green stretches on the column (y 6647, 6692, 6823; 6-9 px) lie in the gaps
  between the metals, not under one (trap 2). Those metals' own pads are at x 6190.
- **The two poly columns under the staircase metals** (x 7211 and x 7342; `g2_c.png`, `g9_o2.png`):
  cream under the two horizontal metals (y about 8705 and y 8757), dark red-brown in the gaps, poly
  orange in the open in the chip-2 metal shot (`tools/busl_rowy.py 8680 7185 7232 --horizontal`,
  `8735 7320 7372 --horizontal`: 153-162/119-127/60-62). `fd`'s upper pad (7357,8667) stands east of
  its column's axis (the column is x 7331-7353, the pad x 7334-7380). No ring in either crossing metal
  over either column.
- **The corner (7360,7453) of `tc2_r5718` lies over the corner of another poly**: a poly column
  x 7352-7372 comes down from the north in the open (red-brown, y 7380-7444), runs under the metal's
  corner and, about 25 px south of it under the track, turns west as a row y 7468-7490, seen to at
  least x 7285 (`tools/tl5_tracks.py rows col 7380 8660 8 7362`; views `g9_c1.png`, 5x, four shots,
  and the reviewer's `review-11/h3_corner7360.png`; the first reading had it end there: corrected
  after the review). No contact: no ring, the metal not widened, the clean shot cream with no hole
  (trap 13). The poly is drawn by no package (the northern part).
- **The jog at y 7279** (22 px: x 7511 south of it, x 7533 north; `tools/busl_both.py h` at y 7300,
  7280, 7274; view `g4_step.png`, 4.2x, both metal shots; overlay `g9_o4.png`) and **the plain corner
  (7208,6913)** of `rcs_mv` (`g9_c2.png`, 4x, three shots: nothing goes on east or north).
- **The arms lie on poly rows of piece `ch1`** for 64 px each (`fc`'s on `mac3`'s row y 13506,
  `fd`'s on `mac2`'s row y 13549, `fe`'s on `mac1`'s row y 13592), as `fb`'s and `fa`'s
  do on the two rows above. No contact (traps 13, 15): no stretch without metal and no hole along any
  of the three (`tools/tl5_tracks.py h 13507 6984 7024`, `h 13550 7026 7066`, `h 13594 7070 7110`: none
  of either), metal of constant width without ring (overlay `g9_o5.png`, 4x).
- **The foot jogs** (views `g1_m.png`, `g1_c.png`, 2.1x; overlay `g9_o1.png`, 2.6x): the three lines
  step east one track at a time like `ck_out`'s further east. `rcs_e4`'s pad (7012,14522) has no
  metal north of it (`tools/follow.py 7014 14480 N`: no metal), so `tc2_r5718`'s track x 7014 ends at
  its jog y 14308 and does not reach that pad. **Each of the four jogs lies on a poly row for its full
  44 px** (added after the review): `fe`'s jog y 14267 on `bc1`'s line 5 (`mac9`, row y 14264),
  `fd`'s jog y 14308 on `bc1`'s line 6 (`mac8`, row y 14307), `fe`'s jog y 14396 on the undrawn
  row y 14394 and `fd`'s jog y 14438 on the undrawn row y 14437 (`tools/busl_rowy.py 7166 14240
  14460`), as `ck_out`'s jog lies on line 3. No contact (traps 13, 15): no stretch without metal and
  no hole along any of the four (`tools/tl5_tracks.py h 14267 7070 7090`, `h 14308 7026 7046`,
  `h 14396 7112 7132`, `h 14438 7070 7090`: none of either), no ring, the metal of constant width
  (`g9_o1.png`; the reviewer's `review-11/b3_jog14308_c1.png`). **A fourth net is seen there and not drawn**: a poly
  row y 14480 from the west ends on a pad (7057,14480), whose metal runs south on x 7058 (follower:
  a jog east at y 14588, lost at (7105,14587)).
- **The two foot rows between their pads and x 7550** (view `g9_rows.png`, 2.9x, two shots;
  `tools/busl_rowy.py` at x 7166 .. 7580: centres 14480 and 14524 throughout, poly): straight, in the
  open but under `ck_out`'s track, `bc1_ld_a`'s and a wide metal x 7483-7535 that no package draws
  (the same supply piece as beside rows y 14827, 14870: Not done); no pad, no hole
  (`tools/tl5_tracks.py h 14480 7165 7550`: one 6 px stretch at x 7405, in the open; `h 14524`: none).
- **Crossings looked at.** The scan's longest stretches without metal in both chips: 18 + 14 px on
  `fe`'s track over the row y 13744 (Ambiguity 16); 19 px at (7036,9802-9820) and 16 px at
  (7036,9711-9726) (tile `g7_t3.png`, 4.5x, four shots: row edge bars and a dark speck on chip 1; the
  three tracks' pink protected strips are of constant width in the clean shot, no pad); 16 px at
  (6971,14378-14393), (7036,13463-13478), (7078,13444-13459), 15 px at (7122,11863-11877),
  (7122,13420-13434), 14 px at (7078,12727-12740) (row edge bars: each is at a row's edge pair).
  One-chip stretches of 20-36 px at 32 places, the other chip passing at each, and one of 65 px on
  `tc2_r5718`'s track at (7533,6911-6975) in chip 1 only: a dark blot on that photo over track and
  ground alike (`tools/px.py row 6940 7515 7551 4 metal,metal1`), chip 2 bright (196-221) and the
  clean shot's protected strip unbroken. Low red-minus-green
  stretches in the clean shot under the tracks: y 9624, 9667, 9754, 9795, 10058 and (7058,13810): the
  rows y 9754, 9795, 10058 are greenish under all three tracks and under run 10's (trap 15), and
  (7058,13810) is `rsel17_buf`'s row y 13809, greenish under `fd`'s track too (tile `g7_t1.png`, 4.6x,
  four shots: metal of constant width, no ring, no pad on either).
- Overlays: `g9_o1.png` (foot), `g9_o2.png` (north pads and columns, clean shot), `g9_o3.png`
  (`rcs_mv`'s column), `g9_o4.png` (`tc2_r5718`'s corner and jog), `g9_o5.png` (arms), `g9_o6.png`
  (diagonals, 2.9x), `g9_o7.png` (the join to `tc2`'s metal), `g9_o8.png` (the pad (6232,6911)).

### Pieces `ga`, `gb`, `gc` (run 12): lines 11-13 of the staircase bundle, to the rows y 14480, 14437, 14393

Survey: `cache/scratch/busl/survey.md`, "Run 12". The bundle's tracks at fifteen heights by
`tools/busl_both.py h` (the two-chip metal test): between `rcs_e4` (line 10) and `rsel12_buf` there
are four more lines at every height (x 6516, 6559, 6602, 6646 from y 10040 to the upper staircase;
x 6343, 6386, 6430, 6473 between the staircases; x 6278, 6322, 6365, 6408 below the lower one). **The
follower misreads the upper staircase**: `tools/follow.py 6559 10426 S --gap 16` runs along line 12's arm
past its corner and comes back north on line 11, and from (6603,10426) it reports line 13's corner at
x 6385, line 12's track. The arms lie on `ch1`'s poly rows there, bright rows between dark edge lines;
the nest was read on a view (`h8_stair1.png`, 3.2x; overlay `h14_o345.png`) and from cuts across each
arm (`tools/sel_cut.py v`, both chips for the first): four plain nested Ls. Centres by
`busl_both.py h` at 7 to 8 heights of each run (none more than 3 px off), arms by `sel_cut.py v`, the
diagonals by `busl_both.py h` every 30 px from y 8930 to y 8660, pads by `tools/busl_padc.py` (the
two chips agree within 3 px but for (6407,14437): 6406,14434 against 6409,14439), rows by
`tools/busl_rowy.py` in open columns, the two-chip metal test and the clean shot's hole test on all 35
straight segments and the rows (`tools/tl5_tracks.py v/h`, kept in `cache/scratch/busl/h12_scan.txt`).

| | north end | northern run | pad | poly column | pad | diagonal (x + y) | tracks and arms | foot |
|---|---|---|---|---|---|---|---|---|
| `ga` `lc1_w7780` | `lc1`'s row y 7780 from its port (6450,7780) to its end pad (6819,7780) | x 6819, y 7780-8282; y 8282 west to x 6773 | (6773,8323) | x 6775, y 8323-8625 | (6774,8625) | (6775,8692)-(6602,8865) (15467) | x 6602; arm y 9886; x 6516; arm y 11923; x 6343; arm y 12813; x 6278; east along y 14483 | pad (6364,14482); row y 14480 to a pad (7057,14480); metal x 7058, jog y 14588, x 7100 to a pad (7100,15175); poly south and east, row y 15218 |
| `gb` `r8_b7_q` | end pad (6861,7257) on the row y 7258 (from the west) | x 6861, y 7257-8320; y 8320 west to x 6818; x 6818 to y 8408 | (6817,8408) | x 6818, y 8408-8668 | (6818,8668) | (6818,8716)-(6646,8888) (15534) | x 6646; arm y 9928; x 6559; arm y 11967; x 6386; arm y 12857; x 6322; east along y 14440 | pad (6407,14437); row y 14437 east |
| `gc` `r8_b6_q` | end pad (6904,7301) on the row y 7300 (from the west) | x 6905, y 7301-8364; y 8364 west to the pad | (6861,8366) | x 6861, y 8366-8710 | (6861,8710) | (6861,8737)-(6689,8909) (15598) | x 6689; arm y 9970; x 6602; arm y 12010; x 6430; arm y 12899; x 6365 | pad (6365,14394); row y 14393 east |

- **The pads are contacts**: each of the thirteen has a dark ring and a bright centre in both metal
  shots on a poly pad. The three north end pads and the six pads of the poly columns have a green or
  pale hole in the clean shot (views `h7_n1213.png`, 3.1x; `h5_npads.png`, 3x; overlays `h14_o1.png`,
  2.7x, and `h14_o8.png`, 3.4x, both metal shots and the clean shot); the three foot pads and the pad
  (7057,14480) show a pale or greenish centre in a cream pad there (`h3_west.png`, `h14_o6.png` 3.3x,
  `h14_o7a.png` 3.6x), as the foot pads of pieces `lc9`, `fb` .. `fe` do; the south end pad
  (7100,15175) has ring and bright centre in both chips, a pale centre in both stripped shots
  (`h14_o7b.png`, 4x, four shots).
- **`lc1_w7780`'s row between `lc1`'s port and its end pad** (x 6450-6800; view `h13_row7780.png`, 2.4x,
  three shots, all traces): one poly, cream in the clean shot under each of the eight tracks it passes
  under (x 6472, 6514, 6558, 6602, 6645, 6688, 6731, 6775: `eof`'s, `tla`'s and undrawn ones), orange
  in the chip-2 stripped shot, with no pad or ring on it (`tools/tl5_tracks.py rows row 6450 6840 6
  7780 7760 7800`: poly at every sample but single ones in the gaps, field on both sides; `h 7780 6455
  6795`: three stretches of 6-7 px in the gaps between tracks, trap 2). **The row ends on the pad**: east
  of it is field for about 33 px (pink under the track x 6861's strip), and the poly that carries on
  along the same line from x 6870 east is `eof`'s row of `lc1_w7170`, which comes up from y 7821 there
  (trap 34: two polys in line, not one). The pad has no metal north of it; the track x 6861 (piece
  `gb`) passes 42 px east of its centre, 16 px of bare ground between the pad's ring and the track.
- **The three poly columns** (x 6775, y 8323-8625; x 6818, y 8408-8668; x 6861, y 8366-8710; `h5_npads.png`,
  `h14_o1.png`): cream under the staircase metals they pass under (three at y about 8454, 8497, 8540:
  `trunks`' line, `eofw`'s and a third; column 3 also one at y about 8625), dark red-brown in the gaps and in their open
  stretches, poly orange there in chip 2 (`tools/px.py col 6776 8340 8450 8 metal,acid,acid1b`: metal
  158-180/104-131/48-67, stripped red over green by 30-50 at every sample from y 8348 to y 8436, where
  the clean shot is dark; `tools/tl5_tracks.py rows col 8300 8730 6 6775 6818 6861`). No ring in any
  crossing metal and no hole on a column (`tools/tl5_tracks.py v 6775 8345 8605`, `v 6818 8430 8648`:
  none; `v 6861 8388 8690`: one stretch of 11 px, minimum 19, at y 8523, in a gap between two metals).
- **Each line steps one track east north of its column** (`h6_ntop.png`, 2.5x; `h14_o1.png`): line 11
  from its pad north 40 px, east along y 8282 and north on x 6819; line 12 north on x 6818 to y 8320,
  east and north on x 6861; line 13 east from its pad along y 8364 and north on x 6905 (line 14 the
  same way onto x 6948). `tools/follow.py 6818 8370 N` follows line 12 round its arm correctly;
  started at (6905,8370) it starts on line 14's pad and goes up line 13's track.
- **The upper arms lie on poly rows of piece `ch1`** for 173 px each: line 11's on `mac1`'s row
  y 11922, line 12's on `mac2`'s row y 11964, line 13's on `mac3`'s row y 12008. No
  contact (traps 13, 15): no stretch without metal in both chips along any (`tools/tl5_tracks.py h
  11923 6350 6510`, `h 11967 6393 6553`, `h 12010 6436 6596`), metal of constant width without ring
  (`h8_stair1.png`, `h14_o345.png`); one greenish speck of 6 x 9 px in the clean shot at (6440,12009),
  inside line 13's corner, where both metal shots are bright (`tools/textmap.py 6408 11988 6472 12032
  3 --acid`). The north arms (y 9886-9970) and the lower arms (y 12813-12899) lie on bare ground.
- **The foot** (`h3_west.png`, 2.1x; overlay `h14_o6.png`): four nested Ls inside `rcs_e4`'s (its bottom
  run is y 14528): lines 11 and 12 turn east (y 14483, y 14440) onto pads at x 6364 and x 6407, lines
  13 and 14 end on pads straight below their tracks (y 14394, y 14350). West of each pad the ground
  under the metal is field (pink protected strip): the rows start at the pads.
- **The rows y 14480, 14437, 14393 between their pads and x 7550** (views `h10_rows_w.png`,
  `h10_rows_e.png`, 2x, three shots; `tools/busl_rowy.py` at x 6430, 6990, 7170: centres 14480, 14437,
  14393/14394 throughout, poly; `tools/tl5_tracks.py rows row 6340 7600 6 ...` with the gaps between the
  rows: field between them everywhere): straight poly rows under the field's tracks with no pad on
  any. Row y 14480's west part ends on the pad (7057,14480); between it and `cur_eq_q_n`'s pad
  (7143,14481) the row line is field for about 50 px under the track x 7100 (`pkkk` in that scan; run
  11 read the same). In the clean shot two stretches are residue-coloured and not cream: row y 14437
  at x 6640-6730 (dark, yellow-green and red blotches) and row y 14480 at x 6800-6950 (red and olive);
  the chip-2 stripped shot shows both rows orange and unbroken there and the metal shot their two
  edge lines in every gap between tracks.
- **Net C's metal** (pad (7057,14480) south; `h1_foot.png`, `h14_o7a.png`): x 7058 to y 14588, east
  to x 7100, south. `tla`'s metal of `rcs_e4` comes off its pad (7012,14522) south, east along y 14632
  and south on x 7057 (`trace/tla.txt`): the two share the track position x 7057, end to end, 44 px
  apart (trap 33), and each steps one track east like the jogs of pieces `fd`, `fe`. The track x 7100
  runs on south of y 15000 (`tools/sel_cut.py h` at y 14940 .. 15040 in both chips: 7099-7102;
  `tools/tl5_tracks.py v 7100 14590 15190`: bars of 8-12 px at each row, no more) to the end pad.
- **Crossings looked at** (tiles `h12_t1.png` .. `h12_t3.png`, 4x, four shots: 18 places). Stretches
  without metal in both chips of 14 px or more on the three wires: 15 + 15 px at (6343,12138-12186),
  where line 11's track crosses `mac5`'s diagonal poly (its two edge bars; the track is of
  constant width and the clean shot's protected strip unbroken); 18 px at (6905,7872-7889), line 13's
  track over the row y 7888 of `tl3_w3982` (`eof`'s): the row's north edge bar and a dim stretch on the
  row in both chips, as on line 12's track over the same row 44 px west (`tools/textmap.py 6881 7860
  6929 7905 3 --acid` against `6837 7860 6885 7905`: no ring, no pad, the clean shot's protected cream
  the same); 16 px at (6602,10345-10360), line 13's track over `cdp3_hw_c7`'s row y 10361: a dark
  blotch on the east half of the metal in chip 2 only, chip 1 bright through it (`tools/textmap.py
  6578 10334 6626 10382 3 --acid`, against the same row under line 12's track and the row's real
  contact (6039,10356), which has ring and bright centre in both chips); 14-16 px at (6559,10406),
  (6322,13402), (6322,13576), (6430,12036) (row edge bars). One-chip stretches of 20-34 px at fifteen
  places, the other chip passing at each. Low red-minus-green stretches in the clean shot under the
  tracks: the rows y 9990, 10361, 9796 are greenish under every track that crosses them (trap 15);
  (6689,9393) is dirt on chip 1's clean shot (three dark blobs on the protected strip, both metal
  shots plain); (6689,9665) vivid red-orange, not a hole.
- **Other nets' tracks over the three rows**: none has a pad, a ring or a widening on any of them
  (`h10_rows_w.png`, `h10_rows_e.png`). The clean shot's low stretches along the rows
  (`tools/tl5_tracks.py h 14480 6385 7040`: x 6628, 6663, 6764, 6812, 6891, 6928; `h 14437 6428 7550`:
  x 6687, 6708 (21 px, minimum -32), 6734, 6895; `h 14393 ...`: x 6718, 6852) lie in the two residue
  stretches or at single tracks; three were looked at on tiles (`h12_t3.png`: (6708,14437) under
  `bd1_n2`'s track, (6928,14480) under `r8_b5_q`'s, (6628,14480) under `rsel17_buf`'s): the metal
  bright and of constant width in both chips, no ring. `fd`'s jog y 14438 and `fe`'s jog y 14396 lie
  on the rows y 14437 and y 14393 for 44 px each (run 11: no contact).
- Overlays: `h14_o1.png` (north pads, columns and arms), `h14_o2.png` (diagonals, 3.3x), `h14_o345.png`
  (the three staircases), `h14_o6.png` (foot), `h14_o7a.png`, `h14_o7b.png` (the pad (7057,14480), the
  jog and the south end), `h14_o8.png` (north end pads).

### Piece `gd` (run 13): line 14 of the staircase bundle, `rc_l3`, to the row y 14350

Survey: `cache/scratch/busl/survey.md`, "Run 13"; the method is run 12's. Centres by
`tools/busl_both.py h` at 4 to 6 heights of each run (x 6408/6409, 6471-6474, 6645/6646, 6732/6733, 6947-6949; none
more than 2 px off), arms by `tools/sel_cut.py v` (y 12943, 12054, 10015), the diagonal by `busl_both.py h`
at y 8930 .. 8720 (x + y = 15656-15666), pads by `tools/busl_padc.py` (the two chips agree within 4 px), the rows by
`tools/busl_rowy.py` and `tools/px.py col`, the two-chip metal test and the clean shot's hole test on all
fifteen straight segments (`tools/tl5_tracks.py v/h`, kept in `cache/scratch/busl/i13_scan.txt`).

| | north end | poly | pad | northern metal | pad | poly column | pad | diagonal (x + y) | tracks and arms | foot |
|---|---|---|---|---|---|---|---|---|---|---|
| `gd` `rc_l3` | `tl5`'s poly end (5365,6350) | column x 5367, y 6350-6806; diagonal (5367,6806)-(5602,7041) (x - y = -1439); row y 7041 east | (6188,7042) | y 7043 east to the corner (6948,7043); x 6948 south; y 8406 west | (6903,8408) | x 6904, y 8408-8669 | (6904,8669) | (6904,8756)-(6732,8928) (15660) | x 6732; arm y 10015; x 6646; arm y 12054; x 6473; arm y 12943; x 6408 | pad (6408,14350); row y 14350 east |

- **The four pads are contacts**: each has a dark ring and a bright centre in both metal shots on a poly
  pad. (6188,7042): a pitted box in the chip-2 stripped shot, a cream pad with a greenish centre in the clean
  shot (`i1_nwpad.png`, 3.2x, four shots; tile 2 of `i4_t1.png`, 4x). (6903,8408) and (6904,8669): cream
  pads with a pale centre (`i5_pad2.png` 4x, `i5_pad3.png` 3.6x, four shots, overlay). (6408,14350): cream
  pad with a pale greenish centre, as the foot pads of lines 11-13 (`i10_foot.png`, 4.5x, four shots,
  overlay; `tools/textmap.py 6384 14326 6432 14376 3 --acid`).
- **The join to `tl5`** (tile 4 of `i12_corners.png`, 3.5x, three shots, `tl5`'s trace outlined): `tl5`'s
  poly `P 5365,6120 y6350 w=20` is one column with the poly below y 6350: orange in both chip-2 shots
  above, under and below the horizontal metal y 6360-6385, cream under it in the clean shot. The join is
  by overlap (this piece starts at y 6345).
- **The column x 5367, y 6350-6806** (`i3_diag.png`, 1.5x; `tools/tl5_tracks.py rows col 6340 6830 6 5346
  5368 5390 5412 5434 5455`: poly at every sample of x 5368, field at x 5346 and x 5390): nine horizontal
  metals cross it (their pads are at x 5620-5700, east of the three columns). No pad on the column: its
  width between its two edge lines, every 6 px from y 6352 to y 6796, is 19-24 px in one or both stripped
  shots at every sample (python on `cache/acid1b.npy`, `cache/acid_aligned.npy`; a pad is 37 px wide for
  35 px); the clean shot's low stretches along it are 6 px each, at metal edges (y 6563, 6650, 6693).
- **The diagonal** (python sample along x - y = -1505 .. -1273 for y 6830-7030, chip-2 stripped red minus
  green / chip-2 metal blue: 34-46 / 51-65 on -1439, -1372 and -1306, 1-5 / 80-90 between them): three
  poly diagonals, this one the south-west; the bend and the landing on tiles 2 and 3 of
  `i12_corners.png` (overlay on the poly in both chip-2 shots).
- **The row y 7041 between the landing and the pad** (x 5602-6169; `i2_row7042.png`, 1.9x, three shots;
  `tools/px.py col X 7024 7060 4 acid` at x 5640, 5760, 6050, 6140: edge lines at y 7028-7030 and 7052,
  red over green by 28-48 between): one poly under the crossing field's tracks (at x about 5665, 5700,
  5790, 5830, 5910, 5970, 6010, 6100). No pad: the row's width every 6 px is 18-26 px in at least two of
  the four shots at every sample (the wide readings at x 6134-6158 in chip 2 are the ring of `bd1_n2`'s
  pad (6146,6997) above). The clean shot shows it dark with a green rim for 41 px at x 5729-5769 (open
  poly; cream elsewhere): orange and unbroken in both chip-2 shots (tile 1 of `i4_t1.png`); tile 5, the
  track x 5970 over the row: metal of constant width, no ring.
- **The northern metal** (`tools/follow.py 6948 8000 N --gap 16`: corner (6940,7042) west, end
  (6186,7042); `tools/busl_both.py h` at y 7110 .. 8380 and `v` at x 6260 .. 6925): the corner is a plain
  L, nothing north of it (`tools/sel_cut.py v 6947 7020 7070`: the metal's north edge at y 7037; tile 1 of
  `i12_corners.png`); the arm y 8406 runs from the track to the pad's ring (`tools/sel_cut.py h 8405 6880
  6970`, both chips: metal x 6929-6956, the pad's centre at x 6903/6904; `i5_pad2.png`). The run y 7043
  passes over five vertical polys (centres x 6280, 6323, 6366, 6409, 6453; `tools/tl5_tracks.py rows row 6240 6490 3 7036 7043 7050`; run 13 first wrote ten, counting their edge lines: found by run 13's reviewer) and the run x 6948 over the rows of the crossing field
  and of `eof`: no stretch without metal in both chips of 14 px or more on either (bars of 8-13 px).
- **The poly column x 6904, y 8408-8669** (`i6_col.png`, 3.2x, three shots, `eofw`'s and `trunks`' traces
  outlined; `tools/px.py col 6904 8425 8655 10 metal,acid,acid1b`): cream in the clean shot from pad to
  pad, red over green by 15-66 in the chip-2 stripped shot at every sample, open poly colour in the
  chip-2 metal shot at y 8475-8565 (155-183/113-133/56-68). Three staircase metals cross it (y about
  8455, 8585 and 8625), and the vertical legs of two of them lie beside it (`eofw`'s `ck_out`
  x 6876-6890, y 8490-8575, 3 px from the column's west edge as drawn; `trunks`' x 6921-6938, y 8455-8540):
  beside, not on, and without a pad; no hole on the column (`tools/tl5_tracks.py v 6904 8430 8650`:
  none). Where the metal y 8625 crosses the column, chip 1's metal is dim and orange for 32 px
  (x 6892-6924) and the chip-2 stripped shot has a greenish patch of about 10 x 12 px at (6907-6916,
  8621-8633); chip 2's metal is plain yellow there (red 190-220) without a ring and the column is not
  widened (`tools/textmap.py 6880 8606 6931 8645 3 --acid`): no contact (found by run 13's reviewer).
- **The diagonal and the staircases** (`i9_diag.png`, 2.4x, both metal shots, overlay; `i7_arms.png`, 2.6x,
  overlay): four-line nests as in run 12, this line the outermost of lines 11-14 and inside
  `rsel12_buf`'s. Chip 1 has dirt between this diagonal and `bd1_n2`'s at (6850-6870, 8800-8820); chip 2
  is clean there. **The upper arm lies on `mac4`'s poly row y 12052** for 173 px: no stretch
  without metal in either chip (`tools/tl5_tracks.py h 12054 6480 6640`), metal of constant width without
  a ring; one greenish patch in the clean shot, about 24 x 10 px at (6497-6520, 12044-12054) (widest at its
  north side, 6 px at the arm's centre line), also in the chip-2 stripped shot (red minus green 2-19
  against 50-80 beside it), where both metal shots are bright along the centre line without a ring and
  the row's north edge line is unbroken at y 12042 in both (`tools/textmap.py 6484 12036 6532 12066 3
  --acid`; tile 3 of `i4_t1.png`; the reviewer's `review-13/r05`, `r06`): no contact. Line 13 has a smaller
  one at (6440,12009).
- **The north arm's east end and `regs`' pad (6730,10055)** (`i8_c10015.png`, 4.5x, four shots, all
  traces; `tools/textmap.py 6708 10000 6760 10070 3`): the corner (6732,10015) lies straight above the pad
  of the wire `cdp3` called gate_e's row, on whose south side `rsel12_buf`'s metal arrives. Between the arm's south edge
  (y 10024) and the pad's ring (y 10040) both chips show a dark line and 9 px of bare ground (red
  80-150, against 190-240 on the arm): two metals on one track position, not joined (trap 33).
- **The foot** (`i10_foot.png`): the track ends on the pad; west of the pad the clean shot is field
  (pink, with the pad's green rim). The row line y 14350 further west carries `mac6`'s poly
  (piece `ch1`, to its pad (5407,14351)): field between the two for 980 px (`tools/tl5_tracks.py rows row
  5300 6440 6 14328 14350 14372`).
- **The row y 14350 between its pad and x 7550** (`tools/busl_rowy.py` at x 6990, 7170: centre
  14350/14351, poly; `tools/tl5_tracks.py rows row 6340 7620 6 14306 14328 14350 14372 14393`: poly at
  every sample, field on both sides; east end `i11_east.png`, 3.8x, three shots, all traces): a
  straight poly row under the field's tracks, on east past x 7550 under the wide metals x 7490-7535 and
  x 7575-7625. No pad on it: its width every 6 px is 18-26 px in at least two of the four shots at every
  sample (the wide chip-2 readings at x 7392-7416 are the ring of the pad (7403,14305) on the row
  y 14306 above). The clean shot's low stretches along it are 6 px each (x 6555, 6902, 6944).
- **Crossings looked at** (tiles `i4_t1.png`, `i13_t2.png`, 4x, four shots: ten places). No stretch
  without metal in both chips of 14 px or more on any metal segment. One-chip stretches of 20-35 px at
  five places, the other chip passing at each: (6416-6451,7042) chip 2, the metal dim over two poly
  columns, chip 1 bright; (6350-6369,7042) chip 1, a streak; (6947,7500-7519) and (6947,8041-8060)
  chip 1, colour fringes over two rows; and **(6408,13357-13377) chip 2: the track x 6408 over
  `mac6`'s row y 13375** is dim (red 100-150) for the row's height with a greenish patch of about
  10 x 12 px in the chip-2 stripped shot; chip 1's metal is bright there between the row's two edge bars
  (red 176-240, no ring), the clean shot is cream with no hole, and the row is 24 px wide, not widened
  (`tools/textmap.py 6384 13346 6432 13400 3 --acid`, against the foot pad's contact, `6384 14326 6432
  14376`): a mark on chip 2, not a contact. (The same row under the next track east, `rsel12_buf`'s
  x 6452, is AMB-044, where both chips are dim.) The clean shot's low stretch at (6732,9709): the row
  y 9710 is greenish under every track (trap 15; tile 4 of `i4_t1.png`).
- Overlays: `i5_pad2.png`, `i5_pad3.png`, `i6_col.png`, `i7_arms.png`, `i8_c10015.png`, `i9_diag.png`,
  `i10_foot.png`, `i11_east.png`, `i12_corners.png`.

### Piece `a6` (run 14): the six lines `mac8`..`mac13` west of `bc1`'s contacts, to `bl0`'s six tracks

Survey: `cache/scratch/busl/survey.md`, "Run 14". `tools/follow.py X 14990 N --gap 16` from each of
`bl0`'s six ports gave the shape; every corner, pad and row was then read on views and by the text tools
below (the follower is not the evidence for any of it).

| line | net | `bc1`'s poly line | row here (centre y; x 5757/5800 to 7010) | west end pad | upper arm (y) | upper track (x) | lower arm (y) | lower track (x), out at y 15000 | `bl0`'s name south of y 15000 (array row) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `mac13` | y 14089 | 14091 | (5757,14092) | 14094 | 5584 | 14441 | 5497 | the wire `bl0` called w18081 (y 18081) |
| 2 | `mac12` | y 14132 | 14134 | (5800,14136) | 14137 | 5627 | 14484 | 5540 | the wire `bl0` called w17603 (y 17603) |
| 3 | `mac11` | y 14175 | 14178 | (5756,14178) | 14180 | 5671 | 14526 | 5584 | the wire `bl0` called w17126 (y 17126) |
| 4 | `mac10` | y 14218 | 14220 | (5800,14223) | 14224 | 5714 | 14572 | 5627 | the wire `bl0` called w16649 (y 16649) |
| 5 | `mac9` | y 14261 | 14264 | (5757,14265) | none (the track ends on the pad from the south) | 5757 | 14613 | 5671 | the wire `bl0` called w15999 (y 15999) |
| 6 | `mac8` | y 14304 | 14308 | (5800,14308) | none | 5801 | 14656 | 5714 | the wire `bl0` called w15522 (y 15522) |

- **The six Ls** (`j1_west.png`, 1.6x, metal and clean shot; overlay `j3_o_west.png`, both panels;
  `j4_o_south.png`, 1.9x, the tracks through y 15000 with `bl0`'s trace): six plain nested Ls of thin
  metal, 43-44 px apart, no line crossing another. Centres by `tools/busl_both.py h` at seventeen heights
  and `tools/sel_cut.py h` at eight (lower tracks x 5496-5497, 5539-5540, 5582-5584, 5626-5628, 5669-5673,
  5713-5715; upper x 5582-5586, 5626-5628, 5670-5671, 5713-5714, 5756-5758, 5801-5802), arms by
  `tools/busl_both.py v` at x 5540 .. 5758 and x 5670, 5700, 5730. The clean shot is pink (field, protected)
  under every arm and track: the Ls cross no row and lie on none (the left array's rows end further west:
  `cdp3_hw_c1`'s pad (5427,14197), `mac6`'s (5407,14351), `cdp3_hw_c0`'s (5385,14888)).
- **No break, no pad, no tap on the metals** (`tools/tl5_tracks.py v/h` on all twenty-two straight
  segments, kept in `cache/scratch/busl/j14_scan.txt`): no stretch without metal in both chips of 8 px or
  more on any, and no hole in the clean shot. Two chip-1-only dim stretches, (5584,14784-14807) and
  (5671,14429-14452): dirt on chip 1 (a dark speck, and a green dot with a dark blob beside the track);
  chip 2's metal is plain and of constant width at both, both stripped shots show nothing (tiles 1, 2 of
  `j8_t1.png`, 3x, four shots).
- **Two metals on one track position** (trap 33; tile 3 of `j8_t1.png`): north of the lower arms the
  positions x 5497 and x 5540 carry `mac6`'s and `mac7`'s tracks (piece `ch1`), which turn
  west at y 14353 and y 14398. Between `mac7`'s arm (south edge y 14405) and line 1's arm (north
  edge y 14432) both chips show a dark edge, about 15 px of bare ground (red 106-169 in chip 2, 97-147 in
  chip 1, against 200-236 on the arms) and a dark edge, and the clean shot field between two separate
  protected strips (`tools/px.py col 5520 14384 14456 3 metal,metal1`; `tools/textmap.py 5494 14424 5560
  14458 3 --acid`): apart. On line 1's arm chip 2 has a dark speck about 10 px across at (5514-5524,
  14433-14442); chip 1's metal is bright there and the clean shot protected pink without a hole: dirt, not
  a contact (there is nothing under the arm to contact). The reviewer found a second such speck on chip 2 at
  (5712,14437), on line 4's upper track: the same (chip 1 bright, the clean shot pink).
- **The six pads are contacts** (`j2_pads.png`, 3.5x, both metal shots and the clean shot; overlay
  `j5_o_pads.png`, 3x, four shots): each has a dark ring and a bright centre in both metal shots, a pale
  pitted box in the chip-2 stripped shot and a cream pad with a pale greenish centre and dark specks in the
  clean shot. Centres by `tools/busl_padc.py` (the chips agree within 3 px but for pad 1, where chip 1's
  centroid falls on the arm; the view has it at x 5757). Pads 1-4 take their metal from the west, pads 5
  and 6 from the south; a poly row leaves each pad east and nothing else leaves it: the clean shot is
  field west of pads 5 and 6, north and south of every pad, and under the arms west of pads 1-4 (pink,
  no cream band); no metal goes on east of a pad (the rows are open orange poly there in both metal
  shots, x 5780-5835). Pad to pad the gaps are 16-21 px (the arms of lines 2 and 4 pass between the pads
  of the column x 5757).
- **The rows are poly** (trap 39): open columns between the tracks, `tools/busl_rowy.py X 14050 14420` at
  x 5826, 5866, 5910, 6300, 6473, 6645, 6733, 6820, 6949, 7036: six rows at every one, centres
  14090-14092, 14134, 14176-14178, 14220-14221, 14264, 14307-14308, 22-24 px between the edge lines, the
  strip orange in the chip-2 metal shot (blue 47-69; field beside it 78-83). And in every open gap between
  two tracks from x 5780 to x 7185 the row's centre line is poly-coloured in both metal shots (python on
  `cache/metal.npy`, `cache/metal1.npy`, 36-38 gaps a row: chip 2 blue 20-60, chip 1 green 33-106, against
  field 78-83 and 128-131; the one exception is the 36 px of line 3's row under `ck_out`'s arm y 14176,
  x 7149-7185, which is that metal).
- **Each row is one poly from its pad to `bc1`'s contact, with no pad on the way** (`tools/busl_roww.py Y
  5740 7440 --win 21`, a new tool: the row's two edge lines and its width every 6 px in all four shots;
  calibrated on the row y 14350, where it finds the foot pad at x 6380-6422 and the ring of the pad
  (7403,14305)): on each of the six rows at least two shots see a row 16-30 px wide at every sample from
  the west pad to `bc1`'s contact, but for single samples at (6766,14178), (5986,14221) and (7198,14264)
  (each seen in three or four shots on a grid shifted by 2 px; tiles 4-6 of `j8_t1.png`: plain crossings
  under the tracks x 6755/6798, x 5975/6019 and `ck_out`'s x 7187). No sample between x 5830 and x 7170 has
  a row 32 px wide or more in two shots: no pad, so no tap from any of the thirty tracks that cross
  (`tools/busl_both.py h 14113 5740 7450` lists them: x 5843 .. 7404). `tools/tl5_tracks.py rows row 5730
  7450 6` on the six centre lines and the seven lines between: poly along each row, field between. Views:
  `j6_o_rows_w.png`, `j6_o_rows_e.png` (1.65x, both stripped shots, overlay), `j7_mid_a.png`,
  `j7_mid_b.png` (x 6630-6880 at 2.4x, four shots).
- **What the clean shot shows along the rows, and is not layout**: under the tracks the rows are cream to
  yellow-green and in the gaps between tracks vivid orange with a dark ring or bar (the gap's margin
  artefact, trap 2; the yellow-green is the row colour of trap 15: every track over a row is of constant
  width without a ring in both metal shots); between the rows, in some gaps, a green blob in a dark ring
  about 14 x 20 px (at (6690,14112), (6868,14112), (6825,14150), (6780,14196), (6780,14282) among others):
  absent from the chip-2 stripped shot and from both metal shots (`j7_mid_b.png`), an artefact of the clean
  shot in an open gap (trap 35). In the wider gap between the tracks x 7058 and x 7144 the field between
  the rows shows as khaki boxes with a dark outline; the chip-2 stripped shot has the rows orange and
  the boxes greenish there.
- **The join to `bc1`'s lines**: `bc1` draws each line from x 7000 east (`P 7000,14089 x8087 w=18` and the
  five below it), 2-4 px north of the centres measured here (near x 7000 the chip-2 shots give 14090.5,
  14134, 14177, 14220, 14264, 14307; chip 1's metal shot 2 px less); this piece's rows are drawn to
  x 7010 and overlap them. `bc1`'s contacts (7188,14091) .. (7405,14304), where piece `d6`'s tracks
  land, are its own and were not re-read; the row tool sees a widening at each (x 7174-7204, 7222-7246,
  7258-7288, 7306-7330, 7348-7372, 7390-7420).
- **The join to `bl0`'s tracks**: this piece's metals end at y 15000 on `bl0`'s `M 5496,15000 ..`,
  `M 5540,15000 ..`, `M 5584,15000 ..`, `M 5627,15000 ..`, `M 5671,15000 ..`, `M 5714,15000 ..` (1 px apart
  in x at most); `j4_o_south.png` shows the six metals straight and unbroken across y 15000.
- Overlays: `j3_o_west.png`, `j4_o_south.png`, `j5_o_pads.png`, `j6_o_rows_w.png`, `j6_o_rows_e.png`.

### Piece `xn` (run 14): the north end of the wire `busl` called x6906, which is `rst`

Survey: `cache/scratch/busl/survey.md`, "Run 14", second part; the method is that of pieces `fb` .. `gd`.
`tools/follow.py 6906 10420 N --gap 16` ends at (7078,8778) and `7078 8465 N` at (7075,7383); every pad,
the column, the diagonal and the row were then read on views and by the text tools below.

| | north end | poly row | end pad | northern metal | pad | poly column | pad | diagonal (x + y) | track | joins |
|---|---|---|---|---|---|---|---|---|---|---|
| `xn` `rst` | `lc1`'s poly end (6450,7388) (`P 5096,7388 x6450 w=18`, its port `rst`) | y 7388, x 6450-7058 | (7076,7388) | x 7078, y 7388-8495 | (7077,8495) | x 7069-7093, y 8495-8755 | (7077,8755) | (7078,8845)-(6906,9017) (15923) | x 6906, y 9017-10400 | piece `x69`'s `M 6841,15000 y13376 x6906 y10400` |

- **The three pads are contacts**, each with a dark ring about 36 px across and a bright centre about 12 px
  across in both metal shots on a widened poly pad (centres by `tools/busl_padc.py`: (7076,7388) in both
  chips; (7076,8496) / (7077,8495); (7076,8754) / (7077,8755)). (7076,7388): a pitted box in the chip-2
  stripped shot, a cream pad with a green centre in the clean shot; the poly row leaves it west and the
  metal south, and there is plain ground north and east of it in all four shots (`k2_nend.png`, 3x;
  tile 1 of `k4_t1.png`, 3x, four shots). (7077,8495) and (7077,8755): `k1_north.png` (3x, metal and both
  stripped shots, the neighbours' traces outlined), overlay `k5_o_col.png` (2.9x, both metal shots and the
  clean shot). The upper pad is cream with a greenish centre in the clean shot. **The lower pad has no
  green hole there: its centre is vivid red** (`tools/textmap.py 7051 8734 7105 8782 3 --acid`: red minus
  green 64-96 at the centre; the ring 2-3 and the centre B-D in both chips' metal maps, a paler centre in
  the chip-2 stripped map): the converse case of trap 26, as `eof`'s pad (6513,7889); the ring, the
  bright centre, the widened pad (36 px against the column's 24) and the metal that ends on it from the
  south (`tools/tl5_tracks.py v 7078 8775 8840`: no break) make it a contact.
- **The row y 7388 between `lc1`'s port and the end pad** (`k3_row7388.png`, 1.85x, metal and both
  stripped shots, every neighbour's trace outlined; overlay `k7_o_row.png`): one poly under twelve tracks
  of the crossing field (`tools/sel_cut.py h 7366 6440 7110`: x 6472, 6514, 6558, 6601, 6644, 6688, 6774,
  6862, 6904, 6948, 6991, drawn by `lc1`, `eof`, `tla` and this package, and one undrawn at x 7036),
  orange in the two open stretches x 6700-6750 and x 6775-6845 in both chip-2 shots. No pad: `tools/busl_roww.py 7388 5900 7110
  --win 20` sees a row 16-30 px wide in two or more shots at every sample from x 5900 to x 7058 and none
  32 px wide or more (centre 7386.5 median); `tools/tl5_tracks.py rows row 5600 7100 6 7366 7388 7410`:
  poly on the row, field on both sides. `eof`'s track of `rst_a` (x 6558) crosses this row of `rst`
  without a pad. `lc1`'s part of the row (x 5096-6450) was not re-read, but for two things the tools
  flagged: x 6170-6290, which the class scan leaves blank, is open poly (chip-2 metal 144-173/102-122/42-60,
  chip-2 stripped red minus green 30-49: `tools/px.py row 7388 6170 6300 6 metal,acid,acid1b`), and the
  one wide sample at x 5700 is the clean shot's reading beside a crossing (23-29 px in the chip-2 shots).
  The join to `lc1`'s poly is by overlap (this piece starts at x 6445).
- **The northern metal x 7078, y 7388-8495** (`tools/busl_both.py h` at y 7450, 8000, 8300: x 7077-7078;
  `tools/tl5_tracks.py v 7078 7410 8472`, in `cache/scratch/busl/k14_scan.txt`): it crosses eight rows
  (y about 7430, 7474, 7519, 7562, 7648, 7777, 7888, 8040; six of them drawn by `bw` and `eof`). No hole in
  the clean shot, and no stretch without metal in both chips over 13 px but one of 15 px at y 7544-7558
  (the north edge of `bw`'s row y 7562 and a second edge line; tile 2 of `k4_t1.png`: the metal keeps its
  width, no ring; the pad seen 45 px west on that row, (7031,7560), is `bw`'s, drawn). Chip 2
  alone fails for 32 px at y 7633-7664, over `eof`'s row y 7648: dim there, chip 1 bright, the clean shot
  cream without a hole, the row not widened (tile 3): not a contact.
- **The poly column between the two pads** (`k1_north.png`, `k5_o_col.png`; `tools/px.py col 7078 8505
  8745 12 metal,acid,acid1b`; `tools/busl_rowy.py Y 7040 7120 --horizontal` at y 8540, 8600, 8690, 8730:
  edge lines at x 7067-7072 and 7090-7097): open orange poly in the chip-2 metal shot from y 8517 to
  y 8649 (151-187/105-125/53-66), dark red-brown with a granular texture in the clean shot there, cream
  under the two metals; red over green by 31-61 in the chip-2 stripped shot at every sample but one (below).
  Two staircase metals cross it, `eofw`'s `ck_out` at y 8669 and `cdp3`'s `clk_lc` at y 8713
  (`tools/textmap.py 7054 8650 7102 8735 3 --acid`): each is bright across the column between the
  column's two edge lines in both chips, with no ring; the clean shot is protected poly (red minus green
  32-64) without a hole; the column keeps its 24 px. The vertical leg of `ck_out`'s metal (x 7054-7066 at
  y 8620, `tools/px.py row 8620 7030 7100 4 metal`; `eofw` draws it at x 7060, y 8585-8672) lies beside the
  column, its east edge about 4 px from the column's west edge line (x 7070; the poly is x 7072-7092):
  beside, not on, and there is no pad, ring or hole along it (`k5_o_col.png`). No hole anywhere on the column (`tools/tl5_tracks.py v
  7078 8515 8735`). **One greenish patch in the chip-2 stripped shot**, about 12 x 9 px at (7078-7090,
  8704-8712), under the north edge of `cdp3`'s metal: chip 2's metal is plain there (red 160-240), chip
  1's too, no ring, no widening, no hole in the clean shot: not a contact (the same mark as on piece
  `gd`'s column under the metal y 8625).
- **The diagonal and the track** (`tools/busl_both.py h` at y 8840 .. 9030: x + y = 15922-15924 between
  (7078,8845) and (6906,9017); overlay `k6_o_diag.png`, 2.9x, both metal shots): the middle one of three
  diagonals, between `trunks`' (x + y = 15852) and piece `fb`'s (15986). The track x 6906 from y 9017 to
  y 10400 (`tools/tl5_tracks.py v 6906 9020 10400`): no stretch without metal in both chips over 10 px.
  Two low stretches in the clean shot, 6 px at y 9797 and 8 px at y 10058, where the track crosses the rows
  y 9798 and y 10055 (the row of `rsel12_buf`): the rows are greenish under the track, as under every
  track (trap 15); the metal is of constant width without a ring in both chips and neither row is widened
  (tiles 4, 5 of `k4_t1.png`). Chip 1 alone is dim at y 9650-9683, 10005-10024 and 10361-10396; chip 2
  passes there.
- Overlays: `k5_o_col.png`, `k6_o_diag.png`, `k7_o_row.png`.

### Piece `xm` (run 15): the north end of the wire `busl` called x6820, which is `clk_w`

Survey: `cache/scratch/busl/survey.md`, "Run 15". `tools/follow.py 6819 10200 N --gap 16` ends at
(6817,9988) (from (6820,10300) it reports no metal: the start lies on the edge bar of `regs`' row y 10316);
the end, the row and every crossing were then read on views and by the text tools below.

| | west end | poly row | end pad | track | joins |
|---|---|---|---|---|---|
| `xm` `clk_w` | `lc3`'s poly end (6450,9990) (`P 5630,9979:6450,10001`, crossing row 10, its port `clk_w`) | y 9990, x 6450-6798, 20-22 px | (6817,9991) | x 6819, y 9991-10400, 11-12 px | piece `x68`'s `M 6754,15000 y13290 x6820 y10400` |

- **The end pad (6817,9991) is a contact** (`l1_end.png`, 3x, both metal shots and the clean shot; the
  last tile of `l3_cross.png`, 4x, four shots): a square dark ring about 40 px across with a bright centre
  about 12 px across in both metal shots (`tools/busl_padc.py 6817,9988`: (6817,9992) in both chips), a
  green-centred pad in the clean shot, a ring with a pale centre in the chip-2 stripped shot. The track
  arrives from the south and ends on it; the poly row leaves west (orange in both metal shots); east of
  the pad the clean shot is pink (field under the margin of `trunks`' track x 6862) and both metal shots
  plain; north of it there is only the olive strip between the protected margins of the tracks x 6775 and
  x 6862 (trap 2), plain ground in both metal shots (a dark speck in chip 1 at (6812,9925)).
- **The row y 9990 from `lc3`'s port to the pad** (`l2_row.png`, 3x, chip-2 metal, chip-2 stripped and
  clean shots stacked, every package's trace outlined; overlay `l6_o1.png`): one poly row, edges y 9980
  and y 10000, orange in the chip-2 shots, red-brown in the clean shot where it is in the open (the gaps between the
  tracks x 6472, 6514, 6558, 6602 and x 6733, 6775 and the pad) and pale between the two staircase arms
  that run along it:
  `r8_b6_q`'s (piece `gc`) arm y 9963-9977 from x 6602 to x 6689 lies 3 px north of the row's edge, and
  `rc_l3`'s (piece `gd`) arm y 10007-10022 from x 6646 to x 6733 lies 7 px south of it; neither is on
  the row and both are within the 10 px that a metal protects, which is why the row is pale there (it is
  open and orange between the arms in the chip-2 metal shot, blue 42-62 at x 6624-6708, `tools/px.py row
  9990 6612 6730 12 metal`: poly, trap 39). `tools/busl_roww.py 9990
  6440 6840 --win 21`: a row 16-30 px wide in two or more shots at every sample but x 6440, 6614 and the
  pad (6806-6836); no sample 32 px wide; centre 9991.5 (median). The join to `lc3`'s poly is by overlap
  (this piece starts at x 6445).
- **Six tracks cross the row and none has a pad** (`l3_cross.png`: each crossing at 4x in both metal
  shots, the chip-2 stripped shot and the clean shot, with the end pad as the control): x 6472 (`tla`'s
  `rcs_e4`), 6514 (`lc1_w7780`), 6558 (`r8_b7_q`), 6602 (`r8_b6_q`, 10 px south of its corner),
  6733 (`rc_l3`, 15 px north of its corner) and 6775 (`eof`'s `bd1_n2`). `tools/tl5_tracks.py v X
  9940 10040` on each: the row's two edge bars (8-10 px) and metal between them in both chips;
  `tools/busl_padscan.py v X 9945 10035`: no ring beside any (the pad itself: 40 px on the east flank).
  The clean shot's colour under the tracks differs by crossing, as trap 15 says: vivid red under x 6514
  (red minus green over 120), greenish under x 6558 (10 px, minimum -3) and x 6733 (6 px); the metal is of
  constant width with no ring at each, and the row is not widened (`tools/textmap.py 6455 9966 6622 10014
  3 --acid`). The crossing of x 6472 is dimmer than the others in both chips (red 160-190 against
  200-220) and mottled, without a ring: read as no contact.
- **The track x 6819 from the pad to y 10400** (`tools/busl_both.py h` at y 10020 .. 10380: centre
  6818-6819, 11-12 px; `tools/tl5_tracks.py v 6819 10000 10405`: no stretch without metal in both chips
  but the edge bars of the three rows it crosses; no hole in the clean shot). The rows: `regs`' y 10056
  (`rsel12_buf`) and y 10316 (`rsel13_buf`), piece `h8`'s y 10361 (`l4_trk.png`, 4x, four shots). **Chip
  1's metal shot has a round red spot on the first crossing, (6819,10056)** (153/51/56, with chip 1 alone
  failing the metal test for 33 px); chip 2's metal is plain bright there (217/193/73) between the row's
  two edge bars, with no ring and no widening, and the clean shot is orange-red protected poly without a
  hole (`tools/textmap.py 6770 10030 6875 10082 3 --acid`): dirt on chip 1, not a contact.
- **`trunks`' line, taps (R4)**: `trace/trunks.txt` line 140, `M 6798,16183 y13331 x6862 y8990 ..`. New
  tool `tools/busl_padscan.py` (a pad's dark ring beside a track, in both chips; it finds the pads
  (6817,9991), (5713,12443), (6538,13701) at 40, 42 and 32 px and reads 6-8 px at a plain crossing):
  `v 6798 13350 15000`, `h 13331 6790 6870`, `v 6862 10400 13315` and `v 6862 8995 10400`: no stretch.
  `tools/tl5_tracks.py` on the same four pieces: no stretch without metal in both chips over 16 px (the
  16 px is at y 13701-13716, the south half of `rsel14_buf`'s row and its edge line, where both chips
  are dim, red 159-196 with green 94-142, `tools/px.py col 6798 13684 13746 4 metal,metal1`; just south
  of it chip 2 has a dark blemish at y 13716-13728 where chip 1 is bright; no ring beside the track at
  either); clean-shot lows of 6-10 px at y 13551, 14091, 14176, 14525,
  14569, 14785 and (6862,9709), each on a row the line crosses. Six of the places read at 4x in four
  shots (`l5_trunk.png`: (6798,13636), (6798,13718), (6798,13852), (6798,14525), (6798,14567),
  (6798,14690)): a plain crossing at each, the metal of constant width, no ring, no pad. **No tap on
  `trunks`' line between y 8995 and y 15000.** Not checked: the line south of y 15000 and its poly
  cross-unders (`trunks`, `bl0`).

### Pieces `ca`, `cb`, `cc`, `cd` (run 15): the four poly Ls of the crossing field, north ends of `fa`, `fb`, `gb`, `gc`

Survey: `cache/scratch/busl/survey.md`, "Run 15, second piece". All four have the same build; read on
views and with the text tools named below. No transistor, no contact, no pad between the ends.

| | north end (drawn by) | poly column | corner | poly row | east end (piece) | the wire's foot row |
|---|---|---|---|---|---|---|
| `ca` `r8_b5_q` | `tc2`'s `P 6405,6108 y6400 w=18` from its pad (6404,6107); port (6405,6400) | x 6410, y 6400-7171 | (6410,7171) | y 7171, x 6410-7060 | `fa`'s stub `P 7060,7160:7167,7182`, end pad (7165,7170) (`r8_b5_q`) | y 14827 |
| `cb` `r8_b4_q` | `tl6`'s `P 6365,6152 y6350` from its pad (6360,6152); port (6365,6350) | x 6367, y 6350-7214 | (6367,7214) | y 7214, x 6367-7060 | `fb`'s stub `P 7060,7203:7122,7225`, end pad (7120,7214) (`r8_b4_q`) | y 14870 |
| `cc` `r8_b7_q` | `tl6`'s `P 6322,6110 y6350` from its pad (6318,6110); port (6322,6350) | x 6324, y 6350-7258 | (6324,7258) | y 7258, x 6324-6800 | `gb`'s stub `P 6800,7247:6861,7269`, end pad (6861,7257) (`r8_b7_q`) | y 14437 |
| `cd` `r8_b6_q` | `tl6`'s `P 6282,6152 y6350` from its pad (6275,6152); port (6282,6350) | x 6280, y 6350-7300 | (6280,7300) | y 7300, x 6280-6845 | `gc`'s stub `P 6845,7289:6904,7311`, end pad (6904,7301) (`r8_b6_q`) | y 14393 |

- **Four nested Ls** (`m2_wend.png`, 2.1x, chip-2 metal, chip-2 stripped and clean shots; `m4_rows_w.png`,
  3x, chip-2 metal and clean; overlay `m8_o_corners.png`, 3.8x, clean): each row ends west in a corner
  with a column that leaves north; the outermost L is `cd`'s (column x 6280, row y 7300), the innermost
  `ca`'s (x 6410, y 7171). Under `eof`'s arms the clean shot shows each row as a salmon band 20-22 px
  tall between pink margins, and the columns as salmon bands with a dark bar where each gap between two
  arms crosses them (trap 2). **Each row stops at its own column and does not reach the next column
  west**: `tools/textmap.py 6256 7150 6440 7320 4 --acid`, clean-shot map: on the row y 7171 field (pink
  under the arm) at x 6384-6400 between column x 6367 (east edge 6380) and the row's start at x 6404; on
  y 7214 field at x 6344-6356 between column x 6324 and the start at x 6356-6360; on y 7258 field at
  x 6296-6304 between column x 6280 (east edge 6292) and the start at x 6308-6312; west of column x 6280
  field. So the polys are four, not joined to each other. **Each corner is one poly**: `tools/px.py col X
  .. 6 acid,acid1b` down each column into its row (x 6410 y 7120-7186, x 6367 y 7160-7232, x 6324
  y 7205-7276, x 6280 y 7250-7316): the chip-2 stripped shot's red minus green stays at 20-70 down the
  column and across the row to its south edge line, but for single samples of 0-8 under the arms' pale
  ghosts ((6367,7166), (6324,7211)); the clean shot is salmon (217/166/113) through each corner with no
  edge line between column and row. Two pale patches of the chip-2 stripped shot lie on rows under the
  arms, (6336-6352, 7258-7262) and (6372-6392, 7302-7306); the row is poly-coloured above and below each
  in that shot and unbroken in the clean shot.
- **The four columns, y 6350-7170** (`m3_cols.png`, 1.55x, three shots; `m7_c1.png`, `m7_c2.png`,
  `m7_c3.png`, 3.7x, chip-2 metal and clean, y 6330-7185; overlay `m8_o_cols.png`): `tools/busl_rowy.py Y
  6200 6440 --horizontal` in the gaps between the metals at y 6394, 6480, 6880, 6935, 6980, 7020, 7070,
  7150: centres 6280-6281, 6323-6324, 6367, 6410, 22-24 px between the edge lines, strip blue under 70
  (poly); the same four at y 7195 (three), 7238 (two), 7280 (one) as the columns end in turn. Straight:
  no step at any height (trap 33), five columns in at y 6394 (`rcs_mv`'s x 6237 and these four) and five
  at y 6880. Poly, not diffusion (trap 39): in the three open stretches (y 6690-6790, 6855-6895,
  7100-7140) each column is orange in both chip-2 shots and red-brown with a granular texture and a
  green rim in the clean shot. (The same tool calls them "diffusion" at y 6420-6800 where it reads under
  or beside a metal; it is for open columns only.)
- **Sixteen metals cross the columns and none has a pad** (`tools/busl_mdrawn.py v 6302 6330 7330` and
  `v 6345 6300 7150`): y 6329 (`tl6`'s `ral_stb`), 6373 (undrawn here; `rst_c`'s by its port), 6415
  (`amrw`), 6459 (undrawn), 6502, 6546, 6589, 6632, 6675 (`slbus`), 6805, 6848 (undrawn), 6913
  (`rcs_mv`), 6957 (undrawn), 7000 (`eof`), 7043 (`rc_l3`, piece `gd`), 7086 (`tla`). For each,
  `tools/busl_padscan.py h Y 6255 6440`: no ring; `tools/tl5_tracks.py h Y 6255 6440`: no stretch
  without metal in both chips but the columns' edge bars (8-11 px, two per column), and no hole in the
  clean shot. On the three views every metal keeps its width over every column. Chip 2's metal is dim
  and mottled over some columns, without a ring, where chip 1 is bright: (6315-6335, 6996-7005) on the
  metal y 7000 and (6358-6373, 6953-6962) on y 6957 (`tools/textmap.py 6296 6984 6350 7016 3 --acid`,
  `6340 6944 6396 6972 3 --acid`).
- **`eof`'s four arms lie on the rows without contact** (trap 13). `eof` draws them from its pads
  (6188,7170), (6146,7214), (6187,7257), (6146,7301), the east ends of *its* four rows from the west
  (`lpstb_b`, `res_b`, `rst_a`, `tl3_w3982`): `M 6188,7173 x6645 ..`, `M 6146,7216 x6602 ..`, `M 6513,8087
  .. x6558 y7258 x6187`, `M 6146,7303 x6514 ..`. Each arm runs east exactly over one of this piece's rows
  from the row's corner to the arm's own corner (x 6645, 6602, 6558, 6514: 235, 235, 234 and 234 px of
  overlap) and turns south. No pad anywhere on that overlap: `tools/tl5_tracks.py h` along each arm (y 7173
  x 6215-6640, y 7216 x 6175-6597, y 7260 x 6215-6553, y 7302 x 6175-6510) finds only the columns' edge
  bars and one 9 px bar at (6418-6426, 7302), and no hole in the clean shot; `m4_rows_w.png`: each arm of
  constant width, no ring. (`tools/busl_padscan.py h` along the arms reports the north flank dark for
  217-220 px: that is the row's own north edge line, 16 px from the arm's centre line, not a ring.) The
  bar at (6418-6426, 7302) (`m5_arm4.png`, 3x, four shots; `tools/textmap.py 6360 7284 6450 7320 3
  --acid`): a notch in the north half of the metal in chip 2 only (y 7299; full bright at y 7302-7305), a
  dim spot at x 6396-6408 in chip 1 only, the pale patch named above in the chip-2 stripped shot, the
  clean shot unbroken salmon: no ring in either chip, not a contact. A second bar, found by the reviewer
  (round 15): (6494-6503, 7165-7180), right across the arm y 7173 over the row y 7171: dark in chip 2
  (101/48/22, 90/35/17 at x 6496-6500), only dim in chip 1 (151/118/48), the clean shot unbroken protected
  poly (228/175/123) and the chip-2 stripped shot constant (`tools/px.py row 7173 6484 6512 4 all`,
  `tools/textmap.py 6478 7158 6520 7188 3 --acid`; `review-15/c2_arms.png`): 9 px, no ring, no widening:
  a blemish of chip 2's metal, not a contact (`tools/tl5_tracks.py h` does not list it because chip 1
  passes its test on either side within 8 px).
- **The rows east of the arms** (`m4_rows_w.png`; `m6_rows_e.png`, 2.85x, chip-2 metal and clean, every
  package's trace outlined; `m1_field.png`, 1.17x, three shots): `tools/busl_roww.py`, `--win 21`: row
  y 7171, x 6400-7070: a row 16-30 px wide in two or more shots at every sample but x 6658 (the arm's
  corner), 32 px wide only at x 6460 (the ring of `eof`'s pad (6451,7127) 44 px north, inside the
  window), centre 7170.5; y 7214, x 6356-7070: every sample but 6614, 6788, 7004 (under track edges),
  none wide, centre 7214; y 7258, x 6312-6810 and y 7300, x 6268-6855: every sample, none wide, centres
  7257.5 and 7300.5. Tracks that cross them east of the arms (`tools/busl_mdrawn.py h` at y 7150, 7193,
  7236, 7279, 7322): x 6645, 6688 (`eof`), 6775 (`tla`), 6948 (`rc_l3`), 6991 (`eof`) and an undrawn
  track x 7035 over the rows y 7171 and y 7214; x 6558, 6602 (`eof`) also over y 7300, 6602 over y 7258;
  x 6861 (`r8_b7_q`'s own metal south from its pad) over y 7300. `tools/busl_padscan.py v X 7135 7335`
  (x 6558 and 6602: 7275-7335): no ring on any. On the views each is a plain crossing; the rows are
  orange in the chip-2 metal shot and red-brown in the clean shot in every open stretch.
- Nothing of another package lies under the new polys (`tools/busl_items.py 6262 6340 6428 7320 --layer
  D`, `C`, `B`; `6400 7155 7070 7316`): no diffusion, so no transistor.
- Overlays: `m8_o_corners.png`, `m8_o_cols.png`.

### Pieces `va`, `vc`, `vb`, `ha`, `hb`, `hc` (run 16): the supply metals, and three wires of the band above the crossing field

Survey: `cache/scratch/busl/survey.md`, "Run 16"; views `n*.png`, `p*.png`, `q*.png`, overlays `o1_va.png`,
`o2_vb.png`, `o3_ha_col.png`, `o4_ha_m.png` in `cache/scratch/busl/`. Scratch scripts (not committed):
`n_wide.py` (the edges of a wide metal in both chips), `n_colw.py` (the width of a poly column between
its edge lines in the two stripped shots), `n_netat.py` (the extraction's net at a point).

**Piece `va`, VCC** (`n1_top.png`, 1.85x, three shots; `n4_join.png`, 4.6x, and `n10_eend.png`, 4x, both
metal shots; strips `n3_wide_m.png`, `n3_wide_c.png`, 1.3x).

| part | where | read |
|---|---|---|
| rail foot | `lc3`'s middle rail x 4924-4980; from y 10570 its east edge is at x 5003, from y 10628 its west edge at x 4950 | one metal with the band and with the wide metal below |
| band | y 10597-10645, x 4950-5392 | joins the rail foot to the foot of `lc3`'s wide VCC metal (x 5340-5392); the south-east corner (5392,10645) is square: the two diagonal dark lines across it are the edges of piece `p2`'s diagonal polys underneath |
| wide metal | x 4953-5018, y 10645-15000 and on | edges 4952-4954 / 5017-5019 at every 100 px in both chips (`n_wide.py 4920 5050 10650 15060 100`) |

- The bar across the metal at y 10645-10653, in line with the band's south edge, is the north edge line
  of piece `p2`'s row y 10663 under it: one dark sample row in `tools/textmap.py 4940 10630 5030 10690 3`,
  as thick as the row's south edge bar (y 10672-10678), and the metal's west edge runs on from the corner
  (4950,10628). A gap between two metals would be 20 px or more of bare ground.
- No break and no contact: `tools/tl5_tracks.py v 4968 10640 15100` (and x 4986, x 5004) lists only pairs
  of 8-13 px bars, the edge lines of the nineteen rows that cross under it (y 10663, 10706, 11338, 11488,
  11815, 11922, 12291, 12442, 12768, 12984, 13247, 13397, 13725, 13874, 14202, 14351, 14894, 15042,
  15080); the strips show one metal with no ring and, in the clean shot, fringes with the rows passing
  under (poly salmon, the eight diffusion rows of piece `h8` tan and without specks). The dots on the
  band and on the wide metal are at different places in the two chips.
- Bare ground between this metal and `lc3`'s west rail (x 4802-4926 at y 10560-10650, `n1_top.png`).

**Piece `vc`, the west rail's foot** (`n5_wfoot.png`, 2.1x): `lc3`'s rail x 4752-4802 (VSS) ends at
y 10645, turns west along y 10598-10645 to x 4645 and runs south on x 4645-4698. Drawn to y 10700; the
rest is on the left array's side.

**Piece `vb`, VSS** (`n6_lr.png`, 1.22x, every package's trace; `n7_lr_north.png`, `n7_lr_north_c.png` and
`n8_lr_south.png`, `n8_lr_south_c.png`, 3x, four shots; `n9_jog.png`, 3.4x).

| part | where | read |
|---|---|---|
| plate | x 7491-7645, y 14022-14075 | `cdp4`'s plate at the foot of its column 0 VSS rail (it draws `M 7550,14024:7645,14055`); one metal: the dark column x 7577-7583 and the dark rows y 14041-14044, 14059-14062 across it are single edge lines (one sample) in both chips (`tools/textmap.py 7478 14014 7660 14084 3`) |
| wide metal | x 7490-7537 to y 14680; x 7468-7537 to y 14722; x 7468-7515 to y 14843 | `n_wide.py 7440 7600 14030 14860 40` and `7440 7560 14600 14800 7`; `tools/tl5_tracks.py v 7500 14020 14850`: bars of 15 px or less every 21 px, the foot rows' edges |
| second plate | x 7383-7515, y 14852-14898 (top edge y 14843 at x 7458-7468) | `n_wide.py 7350 7570 14840 15010 10` |
| south limb | x 7383-7432, y 14898-15000 and on | over the rows y 14914 and y 14961; `tools/tl5_tracks.py v 7405 14840 15020`: 8-10 px bars only |

- **Not joined to `bc1`'s RL2** (`M 7495,14950 y16300 w=50`, VCC): RL2's top is a bar y 14935-14970 that
  runs east from x 7468; between it and the plate's south edge (y 14898) lie 37 px with the open poly row
  y 14914 (`rst_a`'s, orange in both metal shots; `n8_lr_south.png`).
- No contact in the region: the clean shot under it is pink with the rows passing under, no specks; a dark
  blob at (7470,14875) is in chip 2 only.
- Separate from `bc1_ld_a`'s thin metal (x 7448 / 7427 / 7338): 37 px or more of ground.
- Seen east of the region and drawn by no package: a second wide metal x 7555-7600 south of the plate
  (y 14090 to about 14760).

**Piece `ha`: the wire `tl5` called w3461 = `rc_eq_r7`.**

| | north end | poly column | diagonal | poly row | end pad | metal | south end |
|---|---|---|---|---|---|---|---|
| `ha` | `tl5`'s poly end `P 5453,5770 y6350 w=20` (its port `rc_eq_r7`, in) | x 5454, y 6350-6763, 21-24 px | x - y = -1309, (5454,6763) to (5645,6954) | y 6954, x 5645-6169 | (6188,6956) | y 6957 east to a corner (7034,6957), x 7034 south, 11-13 px | `bw`'s pad (7031,7560) (`C 7031,7560`, `M 7036,7530 y7590 w=23`), the west end of its row y 7562 (`rc_eq_r7`) |

- **The column** (`p1_col.png`, 1.9x, both stripped shots, every package's trace; overlay
  `o3_ha_col.png`): poly at every sample of x 5455 from y 6336 to y 6770 and field at x 5434 and x 5478
  (`tools/tl5_tracks.py rows col 6336 6800 6 5434 5445 5455 5465 5478`); edges at x 5442 and x 5466
  (`tools/px.py row 6370 5436 5476 3 metal,acid`, and y 6736, 6756). No pad: its width is 21-24 px in the
  chip-2 stripped shot at every sample it is seen (`n_colw.py 5454 6352 6760 6`); the clean shot reads
  33-44 px at fourteen samples, all at the edges of the metals above (the gap artefact of trap 2: the
  reviewed column of piece `gd`, x 5367, reads the same way), and nowhere are both shots wide. The nine
  metals over it (y 6373, 6416, 6459, 6502, 6546, 6589, 6632, 6675, 6719) have their pads at x 5620-5700:
  `tools/busl_padscan.py h Y 5400 5520` finds no ring stretch on any, and `tools/tl5_tracks.py h` only the
  columns' edge bars (8-13 px) and no hole in the clean shot.
- **The diagonal**: three poly diagonals at y 6880, centred x 5446, 5510 and 5574 (piece `gd`'s, `eof`'s
  `bd1_n2` and this one), with field between them and east of x 5604 (chip-2 metal blue 83-90, chip-2
  stripped red minus green -10 to 3; `tools/px.py row 6880 5440 5660 4 metal,acid,acid1b`). This one's
  centre at y 6760 .. 6940 is at x - y = -1306 .. -1312.
  **One metal crosses the three diagonals**: a thin metal y 6849 (13 px), the one that leaves the pad
  (5668,6846) west (the west end of piece `hb`'s row), passes over this diagonal at about (5540,6849).
  A plain crossing: the metal keeps its width in both chips with only the diagonal's two edge dips
  (6-9 px; `tools/textmap.py 5500 6822 5584 6876 3`), no ring, and the clean shot shows the diagonal
  unbroken under the pink strip, no hole (`review-16/ha_diag.png`, 2.7x). Not listed before the review
  (finding 2 of round 16).
- **The row** (`p2_row6953.png`, 1.95x, three shots): one poly row from the landing to the pad; `tools/
  busl_roww.py 6953 5650 6175 --win 21`: a row at every sample but x 5986, none 32 px wide, centre 6953.5.
  Eight metals cross it (x 5713, 5756, 5799, 5843, the wide one x 5887-5929, 5974, 6016, 6104; four are
  drawn by `lc1`, `bw` and `eof`): `tools/busl_padscan.py v X 6900 7000` no stretch on any;
  `tools/tl5_tracks.py v`: the row's two edge bars (y 6939-6948, 6961-6971) and no hole.
- **The end pad (6188,6956)** (`p5_ends.png`, tile 1, 3.2x, four shots; `tools/busl_padc.py`: (6188,6957),
  (6189,6956)): ring and bright centre in both metal shots, pits in the chip-2 stripped shot, a green
  hole in the clean shot; the poly leaves west, the metal east, field north and south.
- **The metal**: `tools/follow.py 6230 6957 E --gap 16` turns south at (7036,6958) and ends at (7034,7538);
  read then on views. Along y 6957 (`tools/tl5_tracks.py h 6957 6195 7045`) the only bars are the pairs at
  the five polys x 6280, 6324, 6367, 6410 (pieces `cd`, `cc`, `cb`, `ca`) and x 6451 (`eof`'s); no ring
  stretch (`tools/busl_padscan.py h 6957 6205 7030`); the clean shot shows the five columns passing under
  it unbroken (`p7_cols.png`, 5.4x); chip 2 alone is dim at x 6984-7010 (tile 4 of `p5_ends.png`:
  continuous, no ring). The corner (7034,6957) is a plain L with ground north and east of it in both
  chips (tile 2). Along x 7034 (`tools/tl5_tracks.py v 7034 6950 7560`): bar pairs at the six rows y 7171,
  7214 (pieces `ca`, `cb`), 7388 (`rst`, piece `xn`), 7432, 7474 (undrawn rows, below) and 7519 (`bw`'s
  `rc_stepreq_n`), then the pad's ring; no ring stretch (`tools/busl_padscan.py v 7034 6965 7540`);
  `p6_trk7034.png` (3x, four shots): six plain crossings, the rows unbroken in the clean shot, the track's
  width constant.
- **`bw`'s pad (7031,7560)** (tile 3 of `p5_ends.png`; `tools/busl_padc.py`: (7034,7561), (7036,7563)):
  ring and bright centre in both chips, pits and a hole in the stripped shots; the track arrives from the
  north, there is ground south of the pad, and the poly leaves east only.

**Pieces `hb` and `hc`: the metals y 6848 and y 6805.**

| | west end | metal | east end |
|---|---|---|---|
| `hb` `rst_b` | end pad (6146,6847) of a poly row from the west (a stub to x 6118; the row runs on under eight tracks to a pad (5668,6846) with a thin metal on west along y 6849 to about x 5339: not drawn) | y 6848, x 6146-7300 | `cdp2`'s metal `M 7290,6848 x7335 w=16` west of its pad (7335,6845) (its port `rst_b` (7290,6848)) |
| `hc` `rst_b` | end pad (6189,6716) of a poly row from the west (a stub to x 6160; seen to x 6040); metal south on x 6191 to a corner (6191,6805) | y 6805, x 6191-7380 | pad (7380,6802), whose poly row goes on east (a stub to x 7410; seen to x 7500) |

- Ends (`q1_ends.png`, 2.9x, and `q2_tiles.png`, 3.2x, four shots each; `tools/busl_padc.py`:
  (6145,6847)/(6146,6848), (6188,6716)/(6190,6716), (7378,6802)/(7380,6803)): each of the three pads has
  ring and bright centre in both metal shots, pits in the chip-2 stripped shot and a hole in the clean
  shot; (6146,6847): poly west, metal east; (6189,6716): metal from the south, poly west (`rcs_mv`'s
  column x 6237 stands 17 px east of the ring, ground between); (7380,6802): metal west, poly east.
- Crossings (`tools/tl5_tracks.py h 6848 6160 7320`, `h 6805 6200 7365`): bar pairs at seven vertical
  polys only, x 6237 (`rcs_mv`), 6280, 6324, 6367, 6410, 6451 and x 6843 (`eofw`'s column); no ring
  stretch on either metal (`tools/busl_padscan.py`). `q3_cols.png` (4.4x, metal and clean shots): the six
  columns pass under both metals unbroken, no hole; `q2_tiles.png`, tiles 2 and 3: `eofw`'s column under
  each, plain; `q4_long.png` (1.48x, three shots): nothing else under either between x 6480 and x 7300.
- The rows beyond the pads are there (`tools/busl_roww.py 6847 5990 6124`, `6716 6040 6166`, `6802 7402
  7500`: a row at every sample) and are not followed. West of `hb`'s pad the row is one poly to a pad
  (5668,6846) (`tools/busl_roww.py 6846 5690 6124 --win 21`: a row at every sample but x 5942, none
  32 px wide; `review-16/hb_west_row.png`, 2.4x, three shots: ring and bright centre in the metal shot,
  a green hole in the clean shot), and a thin metal leaves that pad west along y 6849, over the three
  poly diagonals, to about x 5339 (`tools/tl5_tracks.py h 6849 5330 5660`).

**Read, and nothing to draw** (run 16):

- "The poly row y 10560 at the top left (x 5110-5272)": it is `lc3`'s thin metal H5 (`M 5052,10545:
  5306,10568`, pad to pad) over field. Under it the clean shot is pink (181/121/119: field under metal;
  poly under metal is salmon, 217/166/113) and the chip-2 stripped shot 153-168/127-144/86-96, as under
  `lc3`'s three other thin metals just north (`tools/px.py col 5180 10400 10600 3`); run 15's mask caught
  the metal's ghost. `n2_row10560.png` (3.7x, three shots). The old list's rows "y 10686, 10736" are
  piece `p2`'s rows y 10663, 10706 and piece `e6`'s hop y 10750 (field between them at x 5150).
- The top band's ninth row (y 10317): `regs` draws it (pad (6730,10317), `P 6730,10306:7615,10326`, the
  track x 6733 onto run 8's `rsel13_buf`).
- Spot (6021-6057, 10704-10727): piece `h8`'s track x 6039 over field (clean shot pink, no row in the
  gaps beside it; the chip-2 stripped shot's colour is the track's ghost); `n11_spotA.png`, 4x.
- Spot (4790-4850, 14370-14520): the outlined khaki box (4845-4890, 14365-14420) of the clean shot is an
  open-field pocket between protected margins, plain field in both chip-2 shots (`n12_spotB.png`, 3x).
  Beside it is the track x 4780 (Not done).
- The net at (7317,8623)-(7405,8777): `trace/cdp3.txt` draws all of it (`clk_lc`). The pads
  (7419,7384), (7463,7343) and their tracks: `trace/bw.txt` (`ck_a`, `r4_b0_q`, to y 7150). The pad
  (7270,6905): `trace/eof.txt` (`tc2_r5589`). The third staircase metal over the poly columns (y 8627 at
  x 6990, y 8713 at x 7100): `cdp3`'s `clk_lc` line (`tools/busl_mdrawn.py v 6990|7100 8400 8800`).

### Pieces `qc`, `qa`, `qb` (run 17): `lc2_w9125` onto `lc3_e9798` (old name); line Q, which is `r10_b6_q`; the row y 7432

The Next list's items (a) "two undrawn poly rows y 7432 and y 7474 with the poly column x 7352-7372",
(b) "the pad (6690,8621) with a poly column north and a metal south" and (c) "line Q, the track x 6731"
are parts of two wires, and a third wire was found at line Q's south end. Views and measurements:
`cache/scratch/busl/survey.md`, "Run 17" (images `r17_*.png`; overlays `r17_o_rows.png`, `r17_o_els.png`,
`r17_o_hop.png`, `r17_o_south.png`).

**Piece `qc`: `lc2_w9125`'s poly onto `lc3_e9798` (old name)'s metal.**

| Element | Where | Read how |
|---|---|---|
| poly row | y 9536 (9526-9546), from `lc3`'s `P 5933,9250 y9537 x6450 w=22` east to the pad | `tools/px.py col 6485 9518 9556 3 acid1b,acid`: cream y 9528-9541, chip-2 stripped red over green by 50-65; passes under piece `qa`'s track x 6472 (bar pair, no pad) |
| end pad | (6514,9535) | `tools/busl_padc.py`: (6514,9534) / (6515,9536); ring and bright centre in both chips, green hole in the clean shot, poly leaves west only, metal south only (`r17_qc_tiles.png`, 3.4x, both chips and clean) |
| track | x 6514, y 9545-9798 | `tools/tl5_tracks.py v 6514 9540 9812`: bar pairs of 8-12 px at the six rows y 9577, 9621, 9665, 9708, 9750, 9793; `tools/busl_padscan.py v 6514 9552 9785`: 0; width constant on `tools/textmap.py 6490 9606 6540 9672 3` |
| corner and arm | (6514,9798), west along y 9798 to `lc3`'s `M 6450,9798 x6428 y10400` | chip 2: yellow all along (`tools/px.py row 9798 6436 6524 6 metal,metal1`: 191-217 / 155-199); chip 1: dim orange at x 6448-6478 (133-172 / 93-115 / 28-46), where the metal lies on the poly row y 9793; the clean shot (chip 1) shows that row protected (salmon) from x 6425 to about x 6500, so the metal was there |

Two places decide that this wire is not piece `qa`'s. (1) The track x 6516 that comes from the north
toward the pad turns west 20 px above it (piece `qa`'s step): along x 6514 the arm is bright to y 9500,
its edge line lies at y 9502-9506, **open ground at y 9508-9514** (olive in both metal shots, 126-135 /
123-132; green, that is unprotected, in the clean shot, 114-127 / 144-170), the pad's ring from y 9516,
its centre at y 9530-9538 (`tools/px.py col 6514 9480 9540 2 metal,metal1,acid1b`; `tools/textmap.py
6490 9494 6540 9524 2`: the ground is uniform across x 6490-6538): 26 px without metal north of the
centre against about 10 on the south side, where the pad's own metal leaves (the guide's trap 16, test
(b)). (2) Between the metals y 9756 (piece `qa`) and y 9798 lie 25 px of ground at x 6436-6500
(`tools/textmap.py 6436 9738 6532 9822 3`: uniform, green in the clean shot); chip 2's ground is bright
enough there to pass the follower's test (176-191), which is why `tools/busl_mdrawn.py h 9800` lists a
run at x 6464.

**Piece `qa`: `r10_b6_q` from `lc3`'s metal to the row y 7300.** From the south:

| Element | Where | Read how |
|---|---|---|
| metal east | y 9756, from `lc3`'s `M 6450,9756 x6342 y10400` to a corner (6472,9756) | chip 2 yellow (216-230); chip 1 has a dark blob on it at x 6448-6458 (83-92 / 50-55 / 21: darker than ground, 144, so dirt, not a break); the clean shot's row y 9750 is protected under it to about x 6480 |
| track | x 6472, y 9495-9756 | `tools/tl5_tracks.py v 6472 9480 9770`: bar pairs at the six rows y 9537 (piece `qc`'s), 9577, 9621, 9665, 9708, 9750; `tools/busl_padscan.py`: 0; tiles 2-3 of `r17_q_pads.png` (3.5x, four shots) |
| step | arm y 9495 (9491-9499), x 6472 to 6516 | `tools/busl_both.py h 9492`, `v 6495`; `r17_qc_tiles.png` |
| track | x 6516, y 8821-9495 | `tools/tl5_tracks.py v 6516 8815 9500`: nothing; padscan 0; no row under it |
| diagonal | x + y = 15337, from (6516,8821) to (6687,8650) | `tools/follow.py 6516 9300 N --gap 16 --max 500 .. 660`; `tools/busl_both.py h` at y 8800, 8700, 8670, 8655 |
| lower pad | (6687,8625) | `tools/busl_padc.py`: (6687,8626) / (6687,8625); ring, centre, pits, hole; `r17_q_hop.png` (3.8x, four shots) |
| poly column | x 6687 (6679-6696), y 8323-8625 | cream in the clean shot under the metals y 8541 (`cdp3`'s), 8411 (`eofw`'s), 8367 (`eof`'s link F and `trunks`' end, which meet over it), orange in both chip-2 shots in the open between the legs x 6667 and x 6710; `tools/tl5_tracks.py h` and `tools/busl_padscan.py h` along each of the three: bars of 8 px or less, 0 stretches, no hole |
| upper pad | (6687,8323) | (6686,8323) / (6687,8323); ring, centre, hole |
| track and step | x 6688 to y 8195, arm to x 6731 | `r17_q_step.png` (4x, both chips), `tools/textmap.py 6670 8170 6790 8245 3`: three nested steps (`eof`'s at y 8151, this one, `tla`'s at y 8235), 28 px of ground between this arm and `tla`'s; no metal north of the arm on x 6687 |
| track (line Q) | x 6731, y 7474-8195 | `tools/tl5_tracks.py v 6731 7450 8205`: bar pairs at the six rows y 8040, 7888, 7821 (`eof`'s), 7780 (piece `ga`), 7648 (`eof`'s), 7519 (`bw`'s); padscan 0 |
| end pad | (6731,7474) | (6731,7474) / (6730,7475); ring, centre, pits, hole; ground north and west; poly east, metal south (tile 1 of `r17_q_pads.png`) |
| poly row | y 7474, x 6731-7362 | `tools/busl_roww.py 7474 6756 7350`: a row at every sample but two, none wide; twelve tracks (x 6775, 6861, 6905, 6948, 6991, 7034, 7078, 7121, 7164, 7208, 7272, 7315): `tools/busl_padscan.py v X 7405 7500`: 0 on each, bar pairs only; `r17_rows_e.png` (1.95x, both chips and clean) |
| poly column | x 7362 (7354-7370), y 7300-7474 | under `tc2_r5718`'s corner metal from y 7446 (clean shot cream, 213-217 / 161-163), open poly north of it (`tools/px.py row 7431 7296 7420 4`: metal 150-161 / 97-115 / 45-57); field north of its top (`tools/px.py col 7362 7270 7320 3`) |
| poly row | y 7300, x 7362-7600 | `tools/busl_roww.py 7300 7385 7900`; tracks x 7421 (`ck_a`), 7467 (`r4_b0_q`): padscan 0; `tc2_r5718`'s x 7511 (`tools/textmap.py 7490 7240 7560 7320 3`): plain; the wide metal x 7577-7617: plain (`r17_e_rail.png`) |

**Piece `qb`: `r10_b5_q`.** The row y 7431 (7419-7442) from x 6445: `tools/busl_roww.py 7432 6250 7330`
(a row all along; "wide" only where the pad (6731,7474)'s ring is inside the window); eighteen tracks
(x 6473, 6516, 6558, 6602, 6645, 6688, 6775, 6861, 6905, 6948, 6991, 7034, 7078, 7121, 7164, 7208, 7272
and the column's own x 7315): 0 pad stretches, bar pairs only. The column x 7318 (7307-7327) lies under
`eof`'s metal x 7315 (`eof`'s `M 7267,7736 x7315 y7215 w=13`): cream in the clean shot from y 7253 to the
row; `tools/busl_padscan.py v 7315` reports its east flank dark for 39 px, which is the column's edge,
not a ring; no hole. North of the column's top: **pink field y 7229-7247** (162-198 / 77-122), then
`eof`'s pad (7313,7215) (`tools/px.py col 7319 7196 7272 3 metal,acid,acid1b`). The row y 7256
(7246-7266) east: `tools/busl_roww.py 7255 7340 7900`; the same tracks as piece `qa`'s row (`tc2_r5718`'s
x 7533 here): plain.

**The nest at x 7300-7420.** Along y 7431 (`tools/px.py row 7431 7296 7420 4 metal,acid,acid1b`): piece
`qb`'s corner to x 7328, field x 7336-7348 (chip-2 stripped red minus green 8 or less), piece `qa`'s
column x 7356-7368, field x 7380-7392, `bw`'s `rc_stepreq_n` from x 7400. Along y 7480 (`tools/px.py
row 7480 7368 7402 2`): field x 7380-7392 between piece `qa`'s corner and `bw`'s column. The row y 7431
west of the nest and `bw`'s row y 7436 east of it are in line and are two wires (the guide's trap 34):
piece `qa`'s column stands between them with field on both sides.

**East of x 7600** (seen, `r17_e_pads.png`, `tools/tl5_tracks.py rows row 7380 7960 5 7240 .. 7315`): both
rows run on, y 7300 to about x 7885 and y 7256 to about x 7930, and each turns south there into a poly
column; `bw`'s row y 7336 turns south inside them at x 7841. Not followed.

### Piece `w6` (run 18): the six rows `cdp3_cw_c7` .. `cdp3_cw_c2` east of x 6450, which are `cdp3_cw_c7` .. `cdp3_cw_c2`

Views and measurements: `cache/scratch/busl/survey.md`, "Run 18" (images `s6_w.png`, `s6_e.png`,
`s6_east_n.png`, `s6_east_s.png`; overlays `w6_o1.png`, `w6_o2.png`).

| Row | Centre (`tools/busl_roww.py Y 6455 7660`, median) | West: `lc3`'s band, to x 6450 | East: `cdp3`'s row, from x 7600 | Net |
|---|---|---|---|---|
| 1 | y 9578.5 | y 9566-9588 (`cdp3_cw_c7`) | y 9581 | `cdp3_cw_c7` |
| 2 | y 9622 | y 9610-9632 (`cdp3_cw_c6`) | y 9624 | `cdp3_cw_c6` |
| 3 | y 9665.5 | y 9654-9676 (`cdp3_cw_c5`) | y 9668 | `cdp3_cw_c5` |
| 4 | y 9709.5 | y 9697-9719 (`cdp3_cw_c4`) | y 9711 | `cdp3_cw_c4` |
| 5 | y 9753 | y 9739-9761 (`cdp3_cw_c3`) | y 9754 | `cdp3_cw_c3` |
| 6 | y 9796 | y 9782-9804 (`cdp3_cw_c2`) | y 9797 | `cdp3_cw_c2` |

- **The rows.** Each is seen as a row 16-30 px wide in two or more of the four shots at every 6 px from
  x 6455 to x 7660 but for isolated samples (row 1: 6461, 6503, 7199; row 2: 6527, 6701; row 3: 6743;
  row 5: 7049), nowhere 32 px or wider (no pad), its centre within 5 px of the median all along (no step
  of a track, which would be 43 px). Drawn 20 px wide on the medians from x 6445 to x 7605, overlapping
  `lc3`'s bands and `cdp3`'s rows by 5 px at each end.
- **What crosses them** (`tools/busl_mdrawn.py h 9600` and `h 9772`, x 6440-7660: 21 metals each, none
  undrawn): the twenty-three thin metal tracks x 6472 (piece `qa`, down to its corner y 9756), 6515 (piece
  `qc`), 6559 (`tla`'s `rcs_e4`), 6602, 6645, 6689, 6733, 6774 (`eof`), 6862 (`trunks`), 6905, 6949, 6991,
  7035, 7078, 7122, 7209, 7253, 7295, 7338, 7381, 7424, 7468, 7554, and `cdp3`'s ground rail x 7600-7646.
  The track positions x 6818, 7165 and 7511 are empty here (no metal in either chip; the rows lie in the
  open there, dark red-brown in the clean shot with olive field between them).
- **No tap.** `tools/busl_padscan.py v X 9552 9815` on all twenty-six positions: 0 stretches (no pad ring
  beside any track in both chips). `tools/tl5_tracks.py v X 9552 9815`: on every track only the bar pairs
  of 8-12 px at the two edges of each row; nothing of 14 px or more without metal in both chips. Chip 1
  alone is dim for 20-35 px at nine crossings (x 6559 at row 2; x 6602 and x 6689 at row 1; x 6689, 6862,
  6905 and 7381 at row 3; x 6774 at rows 5-6; x 7295 and 7338 at row 5), chip 2 bright at each. The clean
  shot's red minus green falls under 24 for 6-10 px at the centre of some crossings (minimum -14 at
  (6774,9796), -6 at (6862,9709), -5 at (6689,9796)): the row's own yellow-green under a metal (guide,
  trap 15). At the strongest, `tools/textmap.py 6750 9772 6800 9820 3` shows the metal bright through the
  crossing at constant width (four samples) between the two edge bars, no ring and no widening in either
  chip. Views `s6_w.png`, `s6_e.png` (2.2x, metal and clean): no widened pad anywhere on the six rows.
- **No tee and nothing under the tracks.** `tools/tl5_tracks.py rows col 9552 9815 3` down all twenty-six
  positions and x 7585, x 7623: between the rows the clean shot is pink field under every track and open
  field at the empty positions; no poly leaves a row north or south.
- **The ends.** West (`w6_o2.png`, 3.2x, metal and clean, with `lc3`'s trace): the six rows run through
  x 6450 unchanged; the metals y 9756 (piece `qa`) and y 9798 (piece `qc`) lie on rows 5 and 6 west of
  x 6480 / x 6520 without a contact (run 17). East (`s6_east_n.png`, `s6_east_s.png`, 3.5x, four shots):
  the rows run on under `cdp3`'s ground rail as continuous salmon in the clean shot, no hole; the dark
  blobs on the rail are at different places in the two chips ((7618,9652) in chip 2; (7608,9668),
  (7632,9672) in chip 1): dirt. A dark blob in the clean shot on row 5 at (7545-7565, 9745-9758), beside
  the track x 7554, is in neither metal shot.

### Pieces `ya`, `yb` (run 18): the wire `tc1` called p4308 is `ck_a`; the wire `tc1` called m6817 is `r4_b0_q`

Views and measurements: `cache/scratch/busl/survey.md`, "Run 18, pieces ya, yb" (images `y_west.png`,
`y_pads.png`, `y_mid1.png`, `y_mid2.png`, `y_corners.png`, `y_tracks.png`; overlay `y_o1.png`).

| Element | Piece `ya` (`ck_a`) | Piece `yb` (`r4_b0_q`) | Read how |
|---|---|---|---|
| poly column from `tc2`'s port | x 6496 (cream x 6488-6503), y 6400 to the pad; `tc2`: `P 6492,6118 y6400 w=18` | x 6539 (cream x 6531-6546); `tc2`: `P 6534,6152 y6400 w=20` | `tools/px.py row 6545 6470 6560 3 acid1b` (under a metal: cream against pink field); `tools/tl5_tracks.py rows col 6385 6790 3 6492 6538`: poly without a break from y 6385 to each pad; `y_west.png` (3x, metal and clean) |
| end pad | (6491,6759) | (6538,6717) | `tools/busl_padc.py`: (6489,6758) / (6492,6760) and (6539,6715) / (6536,6718); `y_pads.png` (4.7x, four shots): ring and bright centre in both chips, pits in the chip-2 stripped shot, green specks in the clean shot; poly from the north only, metal east only, ground south and west |
| thin metal east | y 6762, x 6491 to 7424 | y 6718, x 6538 to 7468 | `tools/busl_both.py v 6650|6900|7200 6700 6780`: centres 6761-6763 and 6718; `tools/tl5_tracks.py h 6762 6470 7450`, `h 6718 6520 7490`: nothing of 14 px or more without metal between pad and corner; `y_mid1.png`, `y_mid2.png` (2.7x, both chips and clean) |
| corner | (7424,6762) | (7468,6718) | `y_corners.png` (4.5x, four shots): plain, no pad |
| track south | x 7424, y 6762 to 7150 (drawn to 7155) | x 7468, y 6718 to 7150 | `tools/busl_both.py h 6900|7100|7170 7395 7495`: 7423-7425, 7469; `tools/tl5_tracks.py v 7423 6745 7410`, `v 7467 6700 7370`: bar pairs only; `tools/busl_padscan.py v`: 0; `y_tracks.png` (1.95x, both chips and clean, with `bw`'s trace) |
| onto | `bw`'s `M 7421,7400 y7150 w=22`, to its pad (7419,7387) | `bw`'s `M 7467,7357 y7150 w=23`, to its pad (7466,7343) | the track is one metal from the corner to `bw`'s pad: no stretch without metal but the bars of the rows crossed |

- **What crosses the two columns**: seven horizontal metals, y 6416 (`amrw`'s), y 6459 (drawn by no
  package: Not done), y 6501, 6546, 6589, 6632, 6676 (`slbus`'s five). `tools/busl_padscan.py h Y 6465 6570`
  on each (and on `tc2`'s y 6373, north of the piece): 0 stretches; `tools/tl5_tracks.py h` on each: bar
  pairs of 7-12 px at the columns' edges, no hole in the clean shot. Plain crossings.
- **What the two metals cross**: `eofw`'s poly column x 6843 (bar pairs 6827-6835 / 6850-6858 on both;
  clean dips of 6 px; no pad), and the two diagonals of `fld`'s polys at x 6975-7050 (the metal y 6718
  crosses the first diagonal and meets the foot of the second: three edge bars; the metal y 6762 meets
  only the first diagonal's foot).
- **The two metals lie on `fld`'s poly rows** (`trace/fld.txt` lines 146 and 152: the rows y 6756 and
  y 6712, which come down the diagonals and run on east to x 7908 / x 7948 and into the counter channel):
  y 6762 on the row y 6756 from x 7040 to its corner, y 6718 on the row y 6712 from x 7050 to its corner.
  No contact is drawn (Ambiguity 23).
- **What the two tracks cross** south of the corners: x 7468 crosses `fld`'s row y 6756; both cross the
  row y 6802 (`rst_b`'s row east of its pad (7380,6802): it runs on east under both, undrawn there),
  `cdp2`'s row y 6847, 330 px of field, `eofw`'s row y 7214 and pieces `qb`'s and `qa`'s rows y 7256 and
  y 7300. Bar pairs at each, no pad.

### Pieces `yc`, `yd`, `ye` (run 19): `r3_hi_zero`'s line; the knot x 7800-8090; `rst_cnt` from the west

Views and measurements: `cache/scratch/busl/survey.md`, "Run 19" (images `s19_*.png`; overlays
`o19_pads.png`, `o19_box.png`, `o19_corner.png`, `o19_knot.png`, `o19_ue.png`).

**Piece `yc`, west to east** (the wire has seven stretches; each end is a pad with a ring and a bright
centre in both metal shots and a green hole in the clean shot: `o19_pads.png`, 4x):

| Stretch | Where | Read how |
|---|---|---|
| `ur`'s pad | (3968,6410); `trace/ur.txt`: `P 3950,6393:3988,6428`, `C 3968,6410`, its metal north to `tl3`'s pad (3973,6329) on `r3_hi_zero`'s row | `ur`'s and `tl3`'s files; `s19_w1_strip.png` (2x, four shots) |
| poly row, corner, poly row | y 6412 from the pad to (4564,6412), column x 4556-4572 south, y 6456 east to the pad (4972,6457) | `tools/amr_row.py 6411 3990 4550` and `6457 4580 4955`: no weak run; `tools/busl_roww.py 6411 3990 4550`: no widening; `tools/px.py col 4563 6390 6480 6` and `row 6435 4540 4590 3`; `s19_w3_c.png`, `s19_w3_m.png` (3.6x); crosses the metals x 4085, 4140, 4275, 4315, 4360, 4405 and the left array's rails plain |
| metal | y 6458, pad (4972,6457) to pad (5669,6457), over the poly bus x 5000-5450 | `tools/follow.py 5600 6457 W|E --gap 16`: ends 4966, 5670; `tools/busl_padscan.py h 6458 4990 5650`: 0 stretches; `tools/tl5_tracks.py h 6458 4960 5680`: clean holes only at 4971 and 5667; `s19_p4972_m.png` (3.2x) and `tools/px.py row 6458 4960 5030 4` for the 22 px beside the pad (4972) that fail the metal test: the pad's ring, 4 px of metal, and the edge of `ur`'s poly column x 5002-5022 |
| poly row | y 6456, pad (5669,6457) to pad (6188,6457) | `tools/amr_row.py 6457 5690 6170`: no weak run; `tools/tl5_tracks.py rows row 5540 6200 6 ...`; `s19_wend_m.png`, `s19_wend_a.png` (3.2x) |
| metal | y 6458 (9-11 px), pad (6188,6457) to pad (7490,6457): the "metal y 6459" of the Not done list | `tools/follow.py 6800 6458 E|W --gap 16`: ends 7492, 6186; `tools/busl_padscan.py h 6458 6205 7470`: 0; `tools/tl5_tracks.py h 6458 6180 7500`: holes only at the two pads; `s19_eend_m.png`, `s19_eend_a.png` (3.2x) |
| poly row | y 6456, pad (7490,6457) to pad (11066,6457): the third line of `cdp2`'s channel 2 | `tools/amr_row.py 6457 7510 11200`: two weak runs of 13 and 7 px (metal edges); `tools/busl_roww.py`: 22-24 px in both metal shots at every flagged place; `tools/tl5_tracks.py h 6456 7500 11110`: one hole, the pad's; strips `s19_e_strip_c.png`, `s19_e_strip_m.png` (1.7x) |
| metal | y 6456, pad (11066,6457) to pad (11352,6455), over field | `tools/follow.py 11110 6457 E --gap 16`: end 11352; `s19_e2.png` (3x) |
| poly L, L | from the pad east to x 11398, south (x 11391-11405) under `ral`'s metal x 11390-11402 to y 6606, east to x 11703, north (x 11697-11710) into the box | `tools/px.py col 11392 6440 6625 8 acid1b` (salmon throughout); `tools/tl5_tracks.py v 11396 6400 6640`: no break and no hole on `ral`'s metal; `tools/amr_row.py 6605 11410 11690`: no weak run; `s19_e3.png` (3x), `s19_e4.png` (2x), `s19_u1.png`, `s19_u1b.png` (3x) |
| the box | (11690-11716, 6540-6578): heavy outline, plain interior y 6550-6563 | `s19_box_m.png`, `s19_box_a.png` (5.5x, four shots); `tools/px.py col 11703 6530 6620 4 metal,metal1,acid`: interior 160/135/87 and 174/140/79 in chip 2's metal shot (not orange; the poly column south of it is 160/115/53) between bars y 6540-6548 and y 6566-6578 |

- **What the box joins.** North of the box lies a band that is diffusion by the chip-2 stripped shot's red
  minus green (21-28 at (11700,6515), (11735,6512), (11740,6510-6515); the ground south-east of it 1-2,
  south-west of it -8: `tools/px.py pt` and `col 11740 6490 6610 5`): y 6507-6522 east of x 11718, down to
  y 6545 west of it, the box hanging from its south edge. Only the tongue under the box is drawn
  (`D 11692,6510:11714,6566`), as the wire's port. At 1x (`s19_e5.png`, `s19_e6.png`) the band runs from
  about x 11445 to x 12560 and on, along the foot of `amr`'s four slices; a poly row y 6485-6497 lies
  against its north edge at x 11740 (one dark line between: a gate, or a row beside it; not read). **No
  package draws the band or anything else at 11400-13050 x 6450-6600** but `slbus`'s rows, `amr`'s rail
  feet and `ral`'s metal (`tools/busl_items.py 11380 6420 12630 6600`).
- The row y 6606's east end at x 11718 is a plain end: field x 11722-11735, then `slbus`'s `sl3` row,
  which bends up onto the position y 6605 at x 11760.

**Pieces `yd`, `ye`: the knot.**

| Element | Where | Read how |
|---|---|---|
| the field between the two rows on y 6845 | about x 7830-7850, under `eofw`'s metal (bright at x 7833-7846; drawn x 7829-7843) | `tools/px.py row 6845 7826 7858 3 acid1b,acid,metal,metal1`: clean shot pink 198/118/122; the same command on the rows y 6802 and y 6889: cream 213/166/110 at the same x; `tools/tl5_tracks.py rows col 6730 6910 3 7846`: poly at y 6754-6763, 6799-6805, 6889-6892, field y 6811-6874; `s19_k2_a.png`, `s19_k2_m.png` (4x, four shots) |
| `ye`: column south of the west row | x 7809-7827, y 6845 to 6888, in the open gap just west of `eofw`'s metal (not under it: round-19 reviewer) | `tools/px.py row 6866 7796 7850 3 metal,metal1,acid1b`: orange x 7811-7823 between edge lines at 7805-7808 and 7826-7829 in both metal shots, cream x 7814-7826 in the clean shot, the metal bright from x 7835; col map x 7822: poly y 6844-6889 |
| `ye`: row y 6888 | x 7812 to 8086, under `cdp2`'s metals x 7913-7931 and x 7981-7995 | `tools/tl5_tracks.py h 6888 7835 8085`: no hole; `s19_k3.png` (1.4x, four shots); `o19_knot.png` (2.95x) |
| `ye`: column back north | x 8074-8086, y 6888 to 6845 | `tools/px.py row 6866 8056 8100 4 acid1b`; col map x 8076: poly y 6842-6893; `o19_ue.png` (5.5x) |
| `ye`: row y 6845 | x 8080 to 11055: channel 2's line "y 6844" | `tools/amr_row.py 6845 8095 11150`: weak only beyond x 11065 (the row has turned); `tools/busl_roww.py`: no widening in both metal shots; `tools/tl5_tracks.py h 6845 8090 11060`: dips of 6-12 px at the x of the gaps between metal pairs (the same x as on the row y 6457: 8525/8529, 8823/8824, 10384/10386, 10433/10435), no pad's hole; strips `s19_g_strip_c.png`, `s19_g_strip_m.png` (1.65x) |
| `ye`: column south | x 11044-11056, y 6845 to 7211, open poly between the metals x 11019-11031 and x 11082-11094 | `tools/px.py row 7000 11030 11070 4 metal`; `s19_ee1.png` (3x), `s19_ee3.png` (2.6x, four shots): no pad; the pad (11090,7125) is the east metal's own |
| `ye`: corner onto `wl`'s H4 | (11050,7211); `wl`: `P 11040,7200:11700,7222` | `s19_ee2.png` (4.2x): an L, nothing leaves south or west |
| `yd`: row y 6802 | from the pad (7380,6802) to x 7868 | `tools/amr_row.py 6802 7400 8100`: no weak run; `tools/tl5_tracks.py h 6802 7400 7865`: no hole; `s19_k1.png` (2x, three shots) |
| `yd`: column | x 7855-7868, y 6796 to 6852, open poly | `tools/px.py col 7861 6790 6862 6 metal` (orange 150-168/108-124/53-62), `row 6824 7840 7880 4 metal`; col map x 7852, 7862 |
| `yd`: row y 6845 to the pad | x 7855 to `cdp2`'s pad (7987,6845) (`P 7970,6828:8004,6862`) | `o19_knot.png`; east of the pad field at x 8029-8041 (`tools/tl5_tracks.py rows row 7990 8130 3 6845`) |

- **Rows in, rows out** (trap 10): from the west y 6757, 6802, 6845 enter; `fld`'s `rc0_q_buf_n` (from
  y 6757, stepping to y 6800 at x 7901-7919), the pad (7987,6845) (from y 6802) and the row y 6845 east of
  x 8086 (from y 6845, by the U) leave. The row y 6888 east of x 8672 is `cdp2`'s chain output
  (`cdp2_b_s7_x`), another net: between x 8086 and x 8672 there is no row on y 6888 (`s19_k3.png`).
- **`cdp2`'s note "Channel 2 west of the slices: a knot"** has the rule "6844 to 6888 by the same rule"
  and "the line y 6888 ... is, west of the knot, the line at y 6844": the west row does go down to y 6888,
  but comes back up to y 6845 at x 8080; it is not the chain output.

## Logic

Wiring only. Traced: the eight joins above (no uncertain item on any). From `cdp3`'s notes:
`cdp3_hw_c#` = NOT q1 of the row H register bit of slice c#, so **the left array's rows at y 11338 ..
14894 each take one bit of register row H, inverted**. Believed, not traced: these eight rows are
eight of the fourteen rows of the memory address counter, and row H is the low byte of a 14-bit
address register (R13, the display start, or R15, the cursor; `regs` is the queue row that decides).
What the rows do with the bit is `larr`'s untraced part (x 3900-4720).

Piece `ch1`. Traced (no uncertain item on any of the eight nets): for each slice # of `cdp4`,
`mac(7-#)` = `cdp4_in_s#`: the channel-1 line (which `cdp4` follows east to a contact under a track
that goes up into its row R1) is the data input of the row C latch bit of the same slice
(`cdp4_lc_s#_a` through the pass transistor gated by `bc1_ld_a`), and the same net ends on a poly row
of the left array (s7..s1 at y 11488, 11922, 12442, 12984, 13397, 13874, 14351; s0 on the row at
y 15042 just south of the region, seen and not drawn). Nothing in the field drives these nets. Not
traced: which end drives (the array's rows, or `cdp4`'s row R1 upper, both untraced where these lines
arrive). Believed: the array's rows drive, i.e. eight bits of the memory address counter are what row C
latches on `bc1_ld_a` and what row R1 takes from channel 1.

Piece `lc9`. Traced (no uncertain item of this package on any of the nine nets; line 5's name
the line `lc2` called w8450 rests on an uncertain box of `lc2`'s, Ambiguity 8): each line is one metal from
`lc3`'s south edge to its end, with no contact on the way, so nothing in the field drives or loads
them. Seven go on as poly rows toward the bottom-centre logic's bus: **the ripple counter's clock
`lc3_w9947` (row y 14784), `rst_c`, whose inverse is `lc1_w7170` (row y 14697), the counter's
clear `lc2_w8907` = NOT `lc1_w7170` (row y 14740), `lc2_w9079` = NOT `r10_b5_q` (row y 14611),
`r10_b6_q` (14654), `lc2_w9125` (14567) and `rst_a` (14914)**; `rcs_e4` (the step logic's NOR,
`tla`) is the row above them (14523). Two (`res_b`, `lpstb_b`) go on south into `bl0`'s ground.
Not traced: what is at the far end of any of them (the rows' pads at x 7790/7835 and the bus metals are
`bc1`'s; `rst_c` and `r10_b6_q`, `lc2_w9125` also have ends east of `lc3` in the northern part).
Believed: the clock of the ripple counter and `rst_c` are driven in the bottom-centre logic, and
`lc2_w8907` and `lc2_w9079`, which have their drivers in the left-centre strips (`lc2_w8907`'s through
`lc2`'s uncertain box), are inputs there.

Piece `ctl`. Traced: `rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` (`cdp4`'s selects 1-4) each reach, on one metal track from the south,
both the selector's gate row in `cdp4` and one poly row into the gate group at `cdp4`'s bottom-left
corner (no uncertain item on any of the four). `cdp4_rst` runs from its gate row to a poly that ends on
a box of that group (no uncertain item on what is drawn; the box itself is not drawn). **`bc1_ld_a` =
`bc1_ld_a` = NOT `bc1_ld_n` = `lp_q3_n` AND `lp_q2`**: the 8-bit latch row C and the 6-bit
latch row D (`cdp4_ld6`, the same NAND through a second inverter) are loaded by the same event. That
join is **marked**: it rests on the `?M` over the box (51 px where the photos do not show the metal)
and on the reading that the box makes no contact with the metal (Ambiguity 9). Nothing in the field
drives or loads any of the six. Not traced: what drives the four selects (south of y 15000); the gate
group (`cdp4` (continue)). Believed: the group makes `cdp4_rst` from the selects (a gate band of each
select lies on its diffusion column, and `cdp4_rst`'s poly is tied to a node of that column), so that
the selector's nodes are pulled low when no select is high; and rows C and D together are one 14-bit
register loaded from the selector's bus lines.

Piece `d6`. Traced (no uncertain item on any of the six nets): `mac13` .. `mac8`, the lines
that `cdp3` follows from a contact on line g of each row A cell west to x 7600, are one metal each from
their row-end pads to `bc1`'s six row D data lines. So in the extraction **the data input of `cdp4`'s
row D latch bit under slice s1 (the pass transistor gated by `cdp4_ld6`) is `mac13`, and under s2
`mac12`**; `mac11` .. `mac8` are `mac11` .. `mac8`, which `bc1` draws only as far as x 8040.
Believed: these run on to `mac11` .. `mac8` in the same order, so that the 6-bit latch row D takes
line g of the six large cells of `cdp3`'s row A, column c(k+1) into the bit under slice sk. Nothing in
the field drives or loads the six. Not traced: the row A cells (`cdp3` (continue), `cdp2` (continue)),
so what line g is; a latch's data input does not drive, so the cells must (believed).

Piece `sr`. Traced (no uncertain item of this package; the net's other joins are `eofw`'s): the gate line of `tc2`'s latch,
which is also the wire `lc1` called w7908 (the enable of latch D, the latch that makes `lc_step`) and row 2 of the gate
`tc2_r5589` = NOT(`lc1_w7170` AND (`rst_ck` OR `ck_out`)), runs from `eofw`'s corner pad down the
field and out at (7187,15000), with no contact in the field. So the net has a third branch, into the
bottom-centre logic. Not traced: its end (in `bc1`'s group x 7000-7860, y 15000-16300). Believed: the
driver of this net, which no package had found, is there (found since, 2026-11-20: the net is `ck_out`, the clock buffer's output; `notes/blocks/tl4.md`) (the net's three drawn ends, `tc2`'s latch,
`eof`'s gate and latch D's enable, are all gates). The reading rests on Ambiguity 13 (no contact
where the track crosses row y 13744).

Piece `kb`. Traced (no uncertain item): `bus_eq_r15`, gate 1 of the NAND beside `cdp3`'s row C, is one
net with a diffusion pad at (7555,11118) and the band east of it. Not traced: what that diffusion is
(a source or drain under or east of column 0's VSS rail, `cdp3` (continue)); it is the only drawn end of
the net that can drive it.

Piece `n2`. Traced (no uncertain item of this package or on the join): `bd1_n2`, the output of
`bd1`'s latch on R4's match (`bd1_n2` = NOT((`bd1_an` AND `rst_lat`) OR `bd1_n1` OR `rst_a`):
`notes/blocks/eof.md`, pieces `r4lat`, `isrc5`), is one net with `tl5`'s bus line x 5412 (the row y 3850 of `tl4`; both renamed `bd1_n2` by the refresh of 2026-11-19), the input of
the inverter of `tl4`'s right cluster that makes `rcs_e3`. So **`rcs_e3` = NOT `bd1_n2`**: the step
logic's `rcs_cond_n` = `rcs_e4` OR (`rcs_e3` AND `rcs_a2`) takes R4's latched match inverted. Between
the latch and that inverter the net is wire only (about 23,000 px: the bottom bus field, this field,
`lc1`'s diagonal bundle, `tl5`'s bus); no other gate is on it in what is drawn. The equation is
marked, not firm, for reasons outside this package (the latch's load tie in `bd1`, an uncertain item
at `tl4`'s inverter).

Pieces `x68`, `x69`. Traced: two through lines with no connection in the region, named for their
place (`clk_w`, `rst`). Since runs 14 and 15 both north ends are read: the wire `busl` called x6906 is `rst`
(piece `xn`) and the wire `busl` called x6820 is `clk_w` (piece `xm`: wiring, no uncertain item), the thin metal that
comes down from `lc1` through `lc2`'s latch B column and `lc3` with no contact drawn on it; neither end of
that wire is identified.

Pieces `r12`, `r13`. Traced (no uncertain item of this package): `rsel12_buf` (`sel`'s buffered select
of R12, drawn by `regs` to the field's south edge) is one net with `rsel12_buf` and with gate row 4 of
`cdp4`'s corner NOR; `rsel13_buf` is one net with the wire `cdp3` called gate_f and with gate row 2. So R12 is read
through `cdp3`'s row E (row C onto bus N) and R13 through row F (row H onto bus N), and **`cdp4_rst` =
NOR(`rsel12_buf`, `rsel13_buf`, `rsel14_buf`, `rsel15_buf`, `rsel16_buf`, `rsel17_buf`)** (firm).
Believed: `cdp4_rst` holds the nodes of `cdp4`'s selector low except during a read of one of the six
readable address registers.

Piece `e6`. Traced (no uncertain item): six through lines, no connection in the region; each is
`lc3`'s net of the same name (`cdp3_cw_c7` .. `cdp3_cw_c2`), whose other end is a poly row that leaves
`lc3` east at x 6450. What they are is not known. Believed from the follower's ends (about 477 px
apart): each ends at one row of the left array's lower part.

Piece `p2`. Traced (no uncertain item): the wire `bl0` called w15088 is `rst_n` = NOT `rst` (`lc1`'s gate 4; `rst` =
NOR(`lpstb_b`, `res_b`)), so **`rst_ma` = NOT `rst_n`**, firm: `bl0`'s wide inverter makes a
fourth copy in `rst`'s sense (after `rst_a`, `rst_b`, `rst_c`), high while both pins are low; `bl0`
follows its output to a pad (4909,15414) and a track south (loads not traced). `rst_n` also runs on
east from `bl0`'s pad (6320,15088) (its port (6450,15088), "seen to x 6790"). And latch B's data line `eof_w16213` (then read as
also the ripple counter's clear) has a branch to the track x 4822, end not read.

Pieces `fb`, `fa`. Traced (no uncertain item): two wires with no connection in the field, each from a
poly row at the foot of the field (y 14870, y 14827, entering from `bc1`'s bus in the east) to a poly
row at y 7214 / y 7171 at the top of the northern part, named for their place (`r8_b4_q`,
`r8_b5_q`). Since run 15 (pieces `cb`, `ca`; no uncertain item of this package) the north ends are
read: the rows are the feet of two poly columns from the top-left logic's sixth strip, and the wires are
`r8_b4_q` and `r8_b5_q` (below, with `gb`, `gc`).

Pieces `fc`, `fd`, `fe`. Traced: `rcs_mv` (no uncertain item on the wire; `tl3`: `rcs_mv` =
NOR(`tl3_w4546`, `tl3_e4852`), marked there) leaves the top-left logic and crosses the whole field to
south of y 15000: **the net whose inverse is term 1 of the row counter's step request has loads in the
bottom-left of the chip**, not read. `tc2_r5718` (no uncertain item; neither end identified: a poly
row from east of x 8250 at y 5718 in the north, the row y 14524 toward `bc1`'s bus in the south).
`cur_eq_q_n`: from the row y 8863 under `cdp3`'s column 0 rail to the row y 14480 toward `bc1`'s bus;
the 42 px under the rail are uncertain, and what the row is east of the rail is `cdp3`'s (Ambiguity
18). No transistor.

Pieces `ga`, `gb`, `gc`. Traced (no uncertain item on any of the three wires): `lc1_w7780` = NOT
`lc1_w7733` (`lc1`: gate E1, firm there; latch D's data) runs from the left-centre strip down the
field to a pad at (7100,15175) and a poly row toward the bottom-centre logic's west rail: **the signal
that latch D samples has a second destination in the bottom-centre logic**, not read. `r8_b7_q`
and `r8_b6_q`: from the rows y 7258 and y 7300 of the crossing field at the top of the northern
part to the rows y 14437 and y 14393 toward `bc1`'s bus (the rows y 7257
and y 7300 further west, at x 6146-6187, are `rst_a`'s and `tl3_w3982`'s, which end there on pads with
metals east; these two rows are other polys on the same lines: run 15).
No transistor.

Pieces `ca`, `cb`, `cc`, `cd` (run 15). Traced (wiring, no uncertain item of this package): **four wires
run from the top-left logic's sixth strip to the foot of the left bus field**, each 9,000 px and more
with no tap: `r8_b5_q` (the wire `busl` called x6992) to the row y 14827, `r8_b4_q` (x6949) to y 14870,
`r8_b7_q` (x6559) to y 14437, the wire `tl6` called p6101 (= the wire `busl` called x6603) to y 14393; the rows go on east
toward the bottom-centre logic's bus (`bc1`, not drawn there). No transistor. **Believed**: four outputs
of R8 (the wire `tl6` called p6101 is the wire `tc1` called bus2814, a line of the nest of six at the top of `cdp1`'s row A, by `tlb`'s
alias through an uncertain item; the other three by their places in `tl6`'s U8-U11 group and in that
nest); what R8 would send to the bottom-centre logic is the skew of DISPTMG and of the cursor (bits
4-7), whose pads are at the bottom of the chip. None of this is traced: the four lines' north ends
(y 2500-2625, x 6400-6750) are the place to read it.

Piece `gd`. Traced (no uncertain item on the wire): `rc_l3` = NOT `tl4_w3113` (`tl5`: its strong
inverter; the input of `rcs_u3288`'s NOR in the step logic) runs from `tl5`'s south edge down the
field to the row y 14350 toward `bc1`'s bus: **the signal has a second destination in the bottom-centre
logic**, not read. With it the fourteen lines of the staircase bundle are all drawn. No transistor.

Piece `a6`. Traced (no uncertain item on any of the six nets; `tools/unsure.py` lists none of them): each
of `mac13` .. `mac8` is one net with one of `bl0`'s six tracks, and so with one poly row of the
left array's six lower rows: `mac13` on the row y 18081 (the wire `bl0` called w18081), `c3` on 17603, `c4` on 17126,
`c5` on 16649, `c6` on 15999, `mac8` on 15522 (the wire `bl0` called w15522). In the full extraction each of the six
nets now has: the gates of two transistors of `cdp3`'s row A comparator (`cdp4_xr_c#_nor` =
NOR(`mac(15-#)`, `cdp4_la_c#_q`) and `cdp4_xr_c#_ne`: the compare with R14), for c2 and c3 the data end
of row D's pass transistor (gate `cdp4_ld6`), and the row into the left array at x 4780. None of the drawn
ends drives: comparator gates and a latch's data input. So the lines are driven from an end that is not
drawn: the left array's rows west of x 4780 (`larr` (continue)), or, for `c4` .. `c7`, `bc1`'s lines 3-6
east of x 8040 (believed row D's pass transistors, which do not drive either). **Believed, not traced:
the left array's six lower rows drive the lines, so line g of `cdp3`'s row A is six bits of the memory
address**, compared with R14 and latched in row D; with piece `ch1`'s eight lines on the eight rows above
(y 11488 .. 15042) the fourteen rows give `mac0` .. `mac7` and `mac8` .. `mac13` from north to
south. This replaces piece `d6`'s belief above that the row A cells drive line g. No transistor.

Piece `xn`. Traced (no uncertain item on the wire; `tools/unsure.py` does not list the net): the through
line the wire `busl` called x6906 is `rst` = NOR(`lpstb_b`, `res_b`) (`lc1`'s gate 3, firm there), one wire from
`lc1`'s port (6450,7388) to `bl0`'s port (6841,15000). With `bl0`'s gate (its run 5) the extraction
gives, firm: **`lp_flag` = NOT((`bl0_w17337` AND `lp_q3`) OR `bl0_w17440` OR `rst`)**: the light
pen flag is held clear while the RES and LPSTB pins are both low. It is `rst` itself that goes there, not
one of its buffered copies `rst_a`, `rst_b`, `rst_c` (which leave the same gate group of `lc1`): the wire
is a second load of gate 3 besides the inverter that makes `rst_n`. No transistor.

Pieces `qc`, `qa`, `qb` (run 17). Traced (no uncertain item of this package on any of the three wires):
**`lc3_e9798` (old name) is the net of `lc3`'s poly `lc2_w9125`**, so with `lc2`'s gate (marked there: one uncertain
item between the output block and node D, `lc2`'s Ambiguity 8; `tools/unsure.py` lists `lc2_w9125` on
main and here) `lc2_w9125` = NOT(`lc2_w9034` AND `lc2_w9079` OR `r10_b5_q` AND `lc2_w9210`), the choice
between the ripple counter's fourth and fifth stages, is the signal on the foot row y 14567 toward the
bottom-centre logic's bus. `r10_b6_q` (line 7 of piece `lc9`, the foot row y 14654) is line Q: it has a
second end east of x 7600 on the row y 7300, and no driver or load of the net is drawn. `r10_b5_q`
runs from `lc1`'s ground (a pad (5536,7432), not drawn) to the row y 7256 east of x 7600; nothing is
known about it. Believed, not traced: the rows y 7256 and y 7300 go east across the top of the central
datapath with `bw`'s `rc_stepreq_n` and `rc_eq_r7` rows, whose nest of poly Ls they share. No transistor.

Piece `w6` (run 18). Traced (no uncertain item on the six rows; `tools/unsure.py` does not list the nets,
`tools/unsure.py --equations cdp3_cw_c7`: FIRM): **`cdp3_cw_c7` .. `cdp3_cw_c2` are `cdp3_cw_c7` ..
`cdp3_cw_c2`** = NOT `cdp3_c_c#_q1`, the west outputs of the six register cells of `cdp3`'s row C. So the
six diffusion lines that enter the left array's rows s8-s13 from the east (`eof`'s `eof_mxn_s8` .. `s13`)
carry those outputs, and the extraction now gives, in each of those rows, the selector's upper pass
transistor as `eof_strap_s8` <-> `cdp3_cw_c7` .. `eof_strap_s13` <-> `cdp3_cw_c2`, gated by `eof_ga`
(W/L 217/23), as rows s0-s7 have `cdp3_hw_c7` .. `c0`. Believed, not traced here: row C is R12 (its write
line is on `wr_r12` through one uncertain metal of `regs`, AMB-040) and column c# holds data bit 7 - #
(`cdp3`'s bit lines), so rows s8 .. s13 take R12's bits 0 .. 5 and, with R13's bits 0 .. 7 in rows
s0 .. s7, the fourteen rows from north to south are bits 0 .. 13 of the display start address. No
transistor.

Pieces `ya`, `yb` (run 18). Traced (no uncertain item on either wire; `tools/unsure.py` lists neither net):
**the wire `tc1` called p4308 is `ck_a`** (the clock phase, `ck_a` = NOR(`ck_b`, `ck_g2`, `clk_b`), by `bw`'s poly from the
counter channel, its pad (7419,7387), the track x 7424, the metal y 6762, the pad (6491,6759) and the poly
column x 6496 onto `tc2`'s pad (6490,6108)), so **`tc1_o4280` = NOT `ck_a`** (the inverter's own equation
depends on uncertain items of `tc1`, as on main); and **the wire `tc1` called m6817 is `r4_b0_q`** (bus line B of the
counter channel, the same way by the pad (7466,7343), the track x 7468, the metal y 6718, the pad
(6538,6717) and the poly column x 6539 onto `tc2`'s pad (6533,6152)), so **`tc1_o2950` = NOT `r4_b0_q`**
(likewise). `r4_b0_q` has no driver drawn: its only transistor in the extraction is that pull-down's
gate. That `bw`'s two pads are on `ck_a` and on bus line B is `bw`'s and `mra`'s reading, not re-read
here. No transistor.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `cdp3_hw_c7` .. `cdp3_hw_c0` | P | x 7600, y 10361, 10404, 10447, 10490, 10535, 10577, 10621, 10664 (18 px wide) | in | `cdp3`'s channel G west pieces, drawn there from x 7600 |
| `mac0` .. `mac7` | P | x 7600, y 11878, 11922, 11966, 12009, 12052, 12096, 12138, 12182 (20 px wide) | not known | `cdp4`'s channel-1 lines, drawn there from x 7600 |
| `mac0` .. `mac7` (`cdp4`'s name: `cdp4_in_s#`) | P | x 7600, y 13636, 13592, 13549, 13506, 13462, 13418, 13375, 13332 | not known | `cdp4`'s channel-2 west pieces, the row C latch inputs |
| `mac0` .. `mac6` | P | x 4780, y 11488, 11922, 12442, 12984, 13397, 13874, 14351 | not known | poly rows on west into the left array (`larr` draws nothing east of x 3900) |
| `mac7` | M | (5451,15000), 16 px wide | not known | the track goes on 45 px to a pad (5365,15042) on a poly row from the west (`bl0`) |
| `cdp3_hw_c7` .. `cdp3_hw_c0` | D | x 4780, y 11338, 11815, 12291, 12768, 13247, 13725, 14202, 14894 (20 px wide) | in (driven in `cdp3`) | on west into the left array's rows; `larr` draws nothing east of x 3900 |
| `rst_a`, `res_b`, `lpstb_b`, `lc3_w9947`, `lc2_w8907`, `rst_c`, `r10_b6_q`, `lc2_w9079`, `lc2_w9125` | M | y 10400, x 6082, 6126, 6169, 6212, 6256, 6299, 6342, 6386, 6429 (14 px wide) | `lc2_w8907`, `lc2_w9079`: in (driven in `lc2`, `lc3`; for `lc2_w8907` through `lc2`'s uncertain box, Ambiguity 8); the others not known | `lc3`'s nine metals at its south edge (its file ends them at y 10400; it calls the fifth `lc2_w8907`) |
| `lc2_w9125`, `lc2_w9079`, `r10_b6_q`, `rst_c`, `lc2_w8907`, `lc3_w9947`, `rst_a` | P | x 7550, y 14567, 14611, 14654, 14697, 14740, 14784, 14914 (24 px wide) | as above | poly rows on east 240-290 px to pads at x about 7790 / 7835 under `bc1`'s 13-line bus metals (not drawn) |
| `res_b`, `lpstb_b` | M | (6366,15000), (6408,15000), 14 px wide | not known | tracks on south into `bl0`'s ground (line 3 seen to y 15150) |
| `rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` | P | x 7600, y 12225, 12485, 12528, 12788 (23 px wide) | in (driven from south of y 15000) | `cdp4`'s select rows, drawn there from x 7600 |
| `rsel14_buf`, `rsel17_buf`, `rsel16_buf`, `rsel15_buf` | P | x 7550, y 13701, 13809, 13961, 14004 (24 px wide) | in | poly rows on east 40-100 px to gate bands on the diffusion column of `cdp4`'s corner gate group (not drawn; sel1's steps 12 px north at x 7548) |
| `rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` | M | y 15000, x 6538, 6581, 6624, 6668 (14 px wide) | in | tracks on south into `bl0`'s ground (followed to y about 16150-16190) |
| `cdp4_rst` | P | x 7600, y 12874 (22 px wide) | not known (believed in: driven by the corner gate group) | `cdp4`'s row, drawn there from x 7600 |
| `cdp4_rst` | P | (7532, 13906-13927) | not known | the poly ends on the west outline of the box (7535-7580, 13903-13940), not drawn (Ambiguity 9) |
| `bc1_ld_a` (`cdp4`'s name: `cdp4_ld` (old name)) | P | x 7600, y 12962 (22 px wide) | in (driven in `bc1`; the metal over the box firm since run 20, piece `r10`) | `cdp4`'s strobe row of latch row C, drawn there from x 7600 |
| `bc1_ld_a` | M | (7448,14050), 14 px wide | in | joins `bc1`'s metal of the strobe driver's twin output |
| `mac13` .. `mac8` | P | x 7600, y 9123, 9080, 9036, 8993, 8949, 8906 (23 px wide) | not known (believed in: driven by `cdp3`'s row A cells) | `cdp3`'s channel B tracks onto line g, drawn there from x 7600 |
| `mac13` .. `mac8` | M | y 14050, x 7189, 7231, 7274, 7317, 7360, 7404 (14 px wide) | as above | each joins `bc1`'s metal (drawn there from y 14040) onto the contact of its line 1 .. 6 (`mac13`, `mac12`, `mac11` .. `mac8`) |
| `ck_out` | M | (7460-7474,8795), 14 px wide | not known | onto `eofw`'s metal south of the corner pad (7446,8732) (`M 7466,8745 y8800`; `eofw`'s port there is named `ck_out`, an alias) |
| `ck_out` | M | (7180-7194,15000), 14 px wide | not known (believed in: driven in `bc1`'s group) | the track goes on south in `bc1`'s ground: to y 15482, west to x 7103, south; the follower ends at (7100,16279) (not read) |
| `bus_eq_r15` | P | x 7600, y 9438-9460 (22 px wide) | out (driven from the diffusion at its south end; received by `cdp3`'s gate 1) | `cdp3`'s row y 9450, drawn there from x 7600 |
| `bus_eq_r15` | D | x 7600, y 11092-11127 | in | the diffusion band goes on east under column 0's VSS rail (x 7600-7646) into `cdp3`'s ground (not drawn) |
| `bd1_n2` | M | (6704-6718,15000), 14 px wide | in (driven by `bd1`'s latch) | onto `eof`'s metal from the bottom bus field (piece `n2w`, `M 6711,15000 ..`) |
| `bd1_n2` | M | (6769-6783,10400), 14 px wide | out | onto `eof`'s metal north (piece `n2n`, `M .. 6775,10400`, then labelled as an open join): to `tl5`'s bus line x 5412 and the inverter that makes `rcs_e3` |
| `clk_w` (the track is the wire `busl` called x6820) | P | (6450, 9979-10001) | not known | onto `lc3`'s crossing row 10 at its port (`P 5630,9979:6450,10001`, from the END pad (5646,9992) of its metal `clk_w`); piece `xm`, run 15. The track crosses y 10400 at x 6819 inside the wire |
| the wire `busl` called x6820 (= `clk_w`) | M | (6747-6761,15000) | not known | onto `bl0`'s metal, south to its pad (6754,16217) and on (`bl0`'s port (6754,17000)) |
| `rst` (the wire `busl` called x6906) | P | (6450, 7377-7399) | in (driven by `lc1`'s gate 3) | onto `lc1`'s row of `rst` at its port (`P 5096,7388 x6450 w=18`); piece `xn`, run 14. The track crosses y 10400 at x 6906 inside the wire |
| the wire `busl` called x6906 (= `rst`) | M | (6834-6848,15000) | out | onto `bl0`'s metal (its run 5), south to the gate of the pull-down that clears the light pen flag `lp_flag` |
| `rsel12_buf`, `rsel13_buf` | M | (6445-6459,15000), (6487-6501,15000), 14 px wide | in (driven by `sel`'s buffers) | onto `regs`' metals from the bottom bus (`M 6452,16168 y14990`, `M 6494,16210 y14990`) |
| `rsel12_buf`, `rsel13_buf` | M | (6683-6697,10400), (6726-6740,10400), 14 px wide | out | onto `regs`' metals north to the pads of `rsel12_buf` (row y 10055) and `rsel13_buf` (row y 10316) |
| `rsel13_buf` | P | (7550, 13734-13754) | out | into the block of gate row 2 of `cdp4`'s NOR `cdp4_rst` (`cdp4`'s name there: `rsel13_buf`) |
| `rsel12_buf` | P | (7550, 13862-13884) | out | onto gate row 4 of the same NOR (`cdp4`'s name: `rsel12_buf`), after the step south at x 7528-7550 |
| `cdp3_cw_c7`, `cdp3_cw_c6`, `cdp3_cw_c5`, `cdp3_cw_c4`, `cdp3_cw_c3`, `cdp3_cw_c2` | M | y 10400, x 5915, 5851, 5785, 5722, 5655, 5588 (diagonals, 14 px wide) | in (from `lc3`'s crossing rows) | onto `lc3`'s diagonal metals, which its file ends at y 10400 |
| the same six | M | y 15000, x 5322, 5279, 5235, 5192, 5148, 5105 (14 px wide) | not known | tracks on south; the follower ends at (5326,15381), (5284,15859), (5239,16506), (5194,16981), (5151,17462), (5107,17938), not read |
| `rst_n` | P | (5464-5486, 10400) | in (driven in `lc1`) | onto `lc3`'s poly from the end pad (5473,10207) |
| `rst_n` | P | (5700, 15078-15098) | out | onto `bl0`'s row of `rst_n` (`P 5700,15088 x5755`); the track crosses y 15000 at x 4909 inside this piece |
| `eof_w16213` | P | (5530-5552, 10400) | in | onto `lc3`'s poly from the end pad (5540,10165) |
| `eof_w16213` | M | (4815-4829, 15000) | not known | the track x 4822 on south; the follower ends at (4823,16690), candidates (4823,15199), (4823,15305), (4823,15548), (4823,15723), not read |
| `r8_b4_q`, `r8_b5_q` | P | (7550, 14859-14881), (7550, 14816-14838) | not known | poly rows on east to pads at about (7836,14872), (7794,14826) under `bc1`'s bus metals (not drawn) |
| `r8_b4_q` (the wire `busl` called x6949), `r8_b5_q` (x6992) | P | (6356-6378, 6350), (6399-6421, 6400) | not known | onto `tl6`'s poly from its pad (6360,6152) (its port `r8_b4_q`, (6365,6350)) and onto `tc2`'s poly from its pad (6404,6107) (its port `r8_b5_q`, (6405,6400)); pieces `cb`, `ca`, run 15. The rows cross x 7060 inside the wires |
| `rcs_mv` | P | (6227-6247, 6350) | in (driven in `tl3`) | onto `tl6`'s poly column from the corner of the row y 6238 |
| `rcs_mv` | M | (6964-6978, 15000) | out | the track x 6971 on south into `bl0`'s ground; the follower ends at (6970,15282), candidate (6971,15098), not read |
| `tc2_r5718` | M | (7526-7540, 6400) | not known | onto `tc2`'s metal from its pad (7530,6324) |
| `tc2_r5718` | P | (7550, 14513-14535) | not known | the row y 14524 on east toward `bc1`'s bus pads (seen as poly to x 7580; not drawn) |
| `cur_eq_q_n` | P | (7592, 8852-8874) | in (driven in `cdp3`: the cursor match latch's other output) | the row y 8863 on east under the wide rail onto `cdp3`'s row, one poly (firm since run 20, piece `r17`; it was `?P`, Ambiguities 17, 18) |
| `cur_eq_q_n` | P | (7550, 14469-14491) | not known | the row y 14480 on east toward `bc1`'s bus pads (seen as poly to x 7580; not drawn) |
| `lc1_w7780` | P | (6450, 7770-7790) | in (driven in `lc1`) | onto `lc1`'s row of gate E1's output at its port |
| `lc1_w7780` | P | (7170, 15207-15229) | out | the row y 15218 from the end pad (7100,15175), on east under `ck_out`'s track toward `bc1`'s rail x 7292-7342 (seen to x 7260; not drawn) |
| `r8_b7_q` (the wire `busl` called x6559), the wire `tl6` called p6101 (= the wire `busl` called x6603) | P | (6313-6335, 6350), (6269-6291, 6350) | not known | onto `tl6`'s polys from its pads (6318,6110), (6275,6152) (its ports `r8_b7_q`, (6322,6350), and `r8_b6_q`, (6282,6350)); pieces `cc`, `cd`, run 15 |
| `r8_b7_q`, `r8_b6_q` | P | (7550, 14426-14448), (7550, 14382-14404) | not known | the rows y 14437, y 14393 on east toward `bc1`'s bus pads (seen as poly to x 7600; not drawn) |
| `rc_l3` | P | (5356-5378, 6350) | in (driven in `tl5`) | onto `tl5`'s poly column from T3's south pad (its port `rc_l3` there) |
| `rc_l3` | P | (7550, 14339-14361) | out | the row y 14350 on east toward `bc1`'s bus pads (seen as poly to x 7630; not drawn) |
| `mac13` .. `mac8` (`bl0`'s names: `mac13`, `mac12`, `mac11`, `mac10`, `mac9`, `mac8`) | M | y 15000, x 5497, 5540, 5584, 5627, 5671, 5714 (14 px wide) | not known (believed in: driven by the left array's rows) | onto `bl0`'s six tracks (piece `t6`, `M 5496,15000 ..` and the five beside it), each on south to the pad of one poly row of the left array (y 18081, 17603, 17126, 16649, 15999, 15522) |
| `mac13` .. `mac8` | P | x 7000, y 14091, 14134, 14178, 14220, 14264, 14308 (22 px wide) | as above | each row runs on east as `bc1`'s poly line 1 .. 6 (drawn there from x 7000; this piece overlaps it to x 7010) to the contact where piece `d6`'s track lands |
| `vcc` | M | (4926-4980, 10590), (5340-5392, 10590); (4953-5018, 15000) | supply | piece `va`: onto the feet of `lc3`'s middle rail and wide VCC metal (its ports at y 10600); the wide metal on south into `bl0`'s ground |
| `vss` | M | (4752-4802, 10590); (4645-4698, 10700) | supply | piece `vc`: onto the foot of `lc3`'s west rail; on south on the left array's side (`larr`) |
| `vss` | M | (7550-7555, 14022-14075); (7383-7432, 15000) | supply | piece `vb`: onto `cdp4`'s plate; the limb on south into `bc1`'s ground |
| the wire `tl5` called w3461 (= `rc_eq_r7`) | P | (5443-5465, 6350) | out (toward `tl5`'s latch a) | piece `ha`: onto `tl5`'s poly column from T5's south pad; the other end is `bw`'s pad (7031,7560), inside the northern part |
| `rst_cnt` (piece `hb`; labelled `rst_b` until run 19) | M | (7290-7300, 6848) | out (toward the counters; believed: every drawn end east of here is a gate) | piece `hb`: onto `cdp2`'s metal west of its pad (7335,6845) |
| `rst_cnt` (piece `hb`) | P | (6118, 6836-6858) | in (believed: the net's driver is not drawn, and every end east of here is a gate) | the end pad (6146,6847)'s row on west (`lc1`'s band): to a pad (5668,6846) and a thin metal on west along y 6849 to about x 5339, not drawn |
| `rst_b` (one net with `rst_b` since run 19) | P | (6160, 6705-6727) | not known | piece `hc`: the row beyond its west pad (6189,6716), on west (seen to x 6040) |
| `lc2_w9125` (run 17, piece `qc`) | P | (6450,9526-9546) | in (driven in `lc2`, marked there) | onto `lc3`'s poly `P 5933,9250 y9537 x6450 w=22` at its port |
| `lc3_e9798` (old name) (piece `qc`; one net with `lc2_w9125`) | M | (6450,9791-9805) | out | onto `lc3`'s metal `M 6450,9798 x6428 y10400` at its port |
| `r10_b6_q` (piece `qa`) | M | (6450,9749-9763) | not known | onto `lc3`'s metal `M 6450,9756 x6342 y10400` at its port |
| `r10_b6_q` (piece `qa`) | P | (7600,7290-7310) | not known | the row y 7300 on east: seen to about x 7885, where it turns south (`cdp2` (continue)) |
| `r10_b5_q` (piece `qb`) | P | (6450,7421-7441) | not known | the row on west under `eof`'s and `lc1`'s metals to a pad (5536,7432) with a metal from the west (`lc1`) |
| `r10_b5_q` (piece `qb`) | P | (7600,7246-7266) | not known | the row y 7256 on east: seen to about x 7930, where it turns south (`cdp2` (continue)) |
| `cdp3_cw_c7`, `cdp3_cw_c6`, `cdp3_cw_c5`, `cdp3_cw_c4`, `cdp3_cw_c3`, `cdp3_cw_c2` (run 18, piece `w6`; each one net with the `cdp3_cw_c#` of the next row) | P | x 6450, y 9568-9588, 9612-9632, 9656-9676, 9700-9720, 9743-9763, 9786-9806 | out (toward the left array's rows s8-s13) | onto `lc3`'s six poly bands at its ports (6450, 9566-9588 .. 9782-9804) |
| `cdp3_cw_c7`, `cdp3_cw_c6`, `cdp3_cw_c5`, `cdp3_cw_c4`, `cdp3_cw_c3`, `cdp3_cw_c2` (piece `w6`) | P | x 7600, y 9568-9588, 9612-9632, 9656-9676, 9700-9720, 9743-9763, 9786-9806 | in (driven in `cdp3`: the row C cells' loads) | onto `cdp3`'s six channel D rows (`P 7600,9581 x10606` .. `P 7600,9797 x8654`) |
| `ck_a` (run 18, piece `ya`; one net with `ck_a`) | P | (6487-6505, 6400) | out (toward `tc2`'s pad (6490,6108) and `tc1`'s inverter) | onto `tc2`'s poly `P 6492,6118 y6400 w=18` at its port (6492,6400) |
| `ck_a` (piece `ya`) | M | (7418-7430, 7150) | in (the clock block's phase, by `bw`'s poly and pad (7419,7387)) | onto `bw`'s metal `M 7421,7400 y7150 w=22` |
| `r4_b0_q` (piece `yb`; one net with `r4_b0_q`) | P | (6530-6548, 6400) | out (toward `tc2`'s pad (6533,6152) and `tc1`'s cell D) | onto `tc2`'s poly `P 6534,6152 y6400 w=20` at its port (6534,6400) |
| `r4_b0_q` (piece `yb`) | M | (7462-7474, 7150) | not known (no driver drawn on the net) | onto `bw`'s metal `M 7467,7357 y7150 w=23` |
| `rst_b` (run 19, piece `yd`; one net with `rst_b`) | P | (7975, 6837-6857) | not known | onto `cdp2`'s pad (7987,6845) (`P 7970,6828:8004,6862`), whose metal goes south to the pad (7878,8315) |
| `rst_cnt` (piece `ye`) | P | (7790-7800, 6838-6856) | out (toward the counters) | onto `cdp2`'s row from its pad (7335,6845) (`P 7335,6836:7800,6858` since run 19) |
| `rst_cnt` (piece `ye`) | P | (11041-11060, 7202-7220) | out | onto the west end of `wl`'s band H4 (`P 11040,7200:11700,7222`) |
| `r3_hi_zero` (piece `yc`) | P | (3975-3988, 6402-6422) | out (toward `tl3`'s pad (3973,6329) and `tla`'s selector) | onto `ur`'s pad (3968,6410) |
| `r3_hi_zero` (piece `yc`) | D | (11692-11714, 6510) | in (believed: every other end of the net is a gate) | the tongue under the buried-contact box (11703,6556): north of it the diffusion band y 6507-6522 along the foot of `amr`'s slices, drawn by no package |

## Ambiguities

1. **Red patches on the poly rows in the clean shot** (for instance (6340-6385,10353),
   (6095-6140,10530), (6160-6200,10660); each one track wide). Readings: a contact or a channel
   under that track; or a colour difference of chip 1's stripped shot only. Assumed the second:
   neither chip-2 shot shows anything there (the track keeps its width, no ring, no pad; `q1.png`
   at 3.2x, three shots), and a crossing field without pads carries no taps (guide, trap 15).
   Would settle it: nothing more in these photos; the patches' pattern over the whole band could be
   listed and compared with where the tracks' own contacts are.
2. **The rows' layer.** Taken as diffusion from the colours above; a poly row would make no
   difference to any connection here (nothing crosses the rows but metal).

3. **The poly L round c3's south pad** (the pad (5514,13222); a poly runs east along y 13258-13272
   and north along x 5545-5560, at minimum spacing from the pad's south and east edges). The round-1
   reviewer could not resolve the two outlines at 6x in the clean shot. Read by the tracer in the
   chip-2 shots at 5x (`c3s.png`): the pad's outline is closed and a pale strip 3-4 px wide lies
   between it and the poly's outline on both sides; `tools/px.py col 5515 13236 13276 2`: pad to
   y 13244, dark to 13258, poly (chip-2 stripped shot 157/116/63) from 13260. Taken as apart; there is
   no buried-contact box. The poly L itself is not drawn (not this piece's).

4. **Metal lying on a poly row without a pad** (the steps of the staircase x 6790-7140 over channel 2's
   rows; the steps of a second staircase at x 6290-6740 over channel 1's rows, about 180 px each; the track x 7511 over s0's poly column, y 12920-13332; a track x 5843 that begins 35 px south
   of s4's pad (5843,12335) and lies on s4's poly for about 100 px: it is line 1 of piece `lc9`,
   `rst_a`, after its second step; one step of the staircase x 7130-7440, 80 px on `rsel17_buf`'s row y 13809 at x 7267-7347, piece `ctl`: it is line 3 of piece `d6`, `mac11`; line 4's arm, `mac10`, lies the same way on the undrawn row y 13852 at x 7310-7390). Readings: a contact somewhere
   along the overlap; or none. Assumed none: no pad, no ring, no green hole in the clean shot on any
   (measurements under piece `ch1` above; guide, trap 13). A contact would join one of these eight
   nets to another track's net.
5. **Red and yellowish patches on the poly rows and diagonals in the clean shot** (channel 2 at
   x 6600-6900, the diagonals at (5700,12610), (6250,12250)): as Ambiguity 1, colour only; the chip-2
   shots show nothing there. The same on piece `lc9`'s seven rows at x 6450-6900 (red, dark and
   green patches one track wide; the eight strongest are listed under the piece) and, greenish, where
   its tracks cross `cdp3_hw_c5`'s row y 10447 (five tracks in a row: a tap on each would short five
   nets to one register bit). A contact on any would join one of the nine nets to the net of the track
   above; none has a pad or a ring in either metal shot. The same on piece `ctl`'s rows (the open
   stretches between tracks are olive in the clean shot; the longest are listed under the piece).
7. **A ring on `mac5`'s diagonal poly at (6012,12480)** (clean shot, in the gap between lines 3
   and 4 of piece `lc9`, just east of line 3's corner (5996,12466); view `l9_s3.png`). Readings: a
   buried contact or a contact; or the clean shot's mark where a gap between two metals crosses a poly
   (guide, trap 2). Assumed the second: no metal is over the spot (the metal shot shows the poly bare in
   the gap) and nothing but the poly is there for a contact to join; so no connection depends on it.
8. **Line 5's identity with the line `lc2` called w8450** (piece `lc9`). The line is one metal with `lc3`'s
   `lc2_w8907`, the net of the ripple counter's clear gates. That `lc2_w8907` is the line `lc2` called w8450 = NOT
   `lc1_w7170` rests on `lc2`'s uncertain poly and buried contact at (5598-5614, 8897-8916)
   (`trace/lc2.txt`, with its alias). Readings: joined there (then row y 14740 carries the inverse of
   `lc1_w7170` to the bottom-centre logic, and the line is an output of the left-centre strips); or
   not (then the clear's net has no driver in the left-centre strips and may be driven from the
   bottom-centre logic through this line). Working assumption: `lc2`'s. Would settle it: `lc2`'s box
   read in a second shot, or the far end of row y 14740 (`bc1`).
9. **The box at (7535-7580, 13903-13940)** (piece `ctl`; at the west edge of `cdp4`'s corner gate
   group, half outside this package's region). `cdp4_rst`'s poly ends on its west outline and
   `bc1_ld_a`'s metal passes over its middle. Readings: (a) a buried contact joining `cdp4_rst`'s poly
   to the group's node diffusion (the tan area east of it, between the gate bands y 13862-13882 and
   y 13949-13973), the metal passing over without contact; (b) a poly pad with a metal contact, which
   would make `cdp4_rst` and `bc1_ld_a` one net (the poly then a cross-under beneath the track x 7511);
   (c) a metal contact onto that diffusion, which would put the strobe on the group's node. Working
   assumption: (a). For it: the box has a heavy outline and a plain inside, unlike the pad at the
   other end of the same poly 90 px west (widened, green hole, ring with a bright centre: a contact);
   no bright centre in either metal shot and no green hole in the clean shot (guide, traps 22, 26); a
   metal is dark for 35-80 px over such a box. Against: one spot of 9 x 10 px on the track's line at
   (7557,13929), found by the round-4 reviewer (`tools/px.py pt 7557,13929 all`: chip-1 metal
   140/122/62, the brightness of bare ground there and well under the track's 160-190; chip-2 metal
   97/89/51, dark; chip-2 stripped shot 136/154/83, greenish like the ghosts of this piece's real
   contacts; clean shot 196/169/118, not green). It has no ring of its own, is not bright in chip 2
   and sits off-centre in the dark stretch, so it is not a contact by the usual tests; `tl3`'s node
   boxes under its thin metal show brighter spots than this (guide, trap 26). A pass-over cannot be
   told from these photos with certainty, which is why the stretch is `?M`. The box and the diffusion are not
   drawn here: they are the gate group's (`cdp4` (continue)), whose tracing settles it (if the node is
   the output of a gate whose inputs are the selects, (a) is right).
10. **`bc1_ld_a`'s metal over the box** (the `?M` at x 7556, y 13895-13953): no metal in either metal
   shot for 51 px. Readings: one metal, dark over the box (trap 27); or two metals that both end at the
   box, on a contact inside it or on nothing. Assumed one metal: the clean shot shows the box in
   protected colours, a metal line does not end without a contact, and under reading (b) or (c) of
   Ambiguity 9 the two pieces are joined through the contact all the same. So `cdp4_ld` (old name) = `bc1_ld_a`
   holds under every reading; what differs is whether `cdp4_rst` or the group's node is on it too.
   **Settled 2026-12-19 (run 20, piece `r10`): one metal, no contact, drawn firm.** Both edge lines of
   the metal run on across the box in both metal shots (the west one is the metal's own: the clean
   shot has no line there), and the clean shot has no hole under it where the metal's end pad has one.
11. **Which end drives `mac8`..`mac13`** (piece `d6`): the field holds no transistor. One end is the data
   input of `cdp4`'s row D latch (a pass transistor: it does not drive), the other `cdp3`'s row A cell,
   untraced. Settled by tracing that cell (`cdp3` (continue)).
12. **`mac11` .. `mac8` and `cdp4_in6_s3` (old name) .. `s6`** (piece `d6`): `bc1` draws lines 3-6 only to
   x 8040 ("continues right: staircase, then beyond x 8500"), so the extraction does not join
   `mac11` .. `mac8` to row D's bits s3 .. s6. Working assumption: joined in order, as lines 1 and 2
   are. Settled by `bc1` (continue).
13. **The track of `ck_out` over the poly row y 13744, at (7145,13728-13749)** (piece `sr`). Neither
   metal shot passes the metal test for 22 px along the track there (the other rows it crosses give
   8-13 px edge bars). Chip 2 shows a dark disc about 12 px across at (7145,13738) between the row's two
   edge bars (`tools/px.py col 7145 13722 13764 3`: red 44-86 from y 13731 to 13746); chip 1 shows the
   north edge bar and then a dim reddish stretch (red 112-177, green 78-99 at x 7145; 148-174/121-150
   at x 7150), under the test's level. Readings: (a) a plain crossing with marks on the metal; (b) a
   contact from the track onto the row, which would put `ck_out` on the row y 13744 (an undrawn poly
   row from west of x 6500 to a gate band, y 13750-13768, of `cdp4`'s corner gate group). Working
   assumption: (a). For it: the metal is not widened (18 px above, at and below the crossing; every
   contact in this field has a pad of about 40 px) and neither is the row (edges y 13734 and 13752, as
   elsewhere); the clean shot shows the row in protected poly colour under the track (215/160/113 at
   (7145,13740-13746), no hole, the protected strip as wide as above and below the row); the chip-2
   stripped shot reads as at the plain crossing of row y 13701 60 px north
   (`tools/textmap.py 7118 13690 7172 13772 3 --acid`); no bright centre in chip 2; and chip 2's metal
   alone is dark the same way where this track crosses row y 13852 (y 13850-13872) and at three places
   the round-5 reviewer found on piece `d6`'s tracks. Against: both chips are dim at the same spot,
   which dirt on one chip does not explain. Views `sr_c1.png` (4x), `sr_c3.png` (7x), `sr_c4.png` (the
   two rows under thirty tracks, 1.5x). Would settle it: the far ends of row y 13744 (if `ck_out` were
   on it, the row would need no other driver) and the corner gate group (`cdp4` (continue)).
   Run 8 adds the second direction: the row y 13744 is `rsel13_buf`'s, driven through a pad of its own
   at (6495,13744) (piece `r13`), and ends in gate row 2 of `cdp4`'s NOR. A contact at (7145,13738)
   would short the enable of latch D to R13's read select; reading (a) stands, and nothing in these
   photos can add to it.
14. **The south end of `bus_eq_r15`'s track** (piece `kb`): the pad (7538-7584, 11096-11144) is read as
   diffusion from its plain tan colour under the pad's metal in the clean shot, and the band east of it
   as the same diffusion from its two edge lines and the tan under the rail's edge. In the open gap
   between the pad's metal and the rail (x 7585-7597) the band has no colour of its own (clean shot
   110/93/64, chip-2 stripped shot 97/95/79, red minus green 2, like field) and the clean shot has a
   dark bar across it at x 7585 that the chip-2 shots do not have. Readings: one diffusion from the pad
   to under the rail; or a pad that ends at x 7584 with something else east of it. Working assumption:
   one diffusion (the two edge lines run unbroken from the pad's corners to the rail in the chip-2
   metal shot). What is under the rail is `cdp3` (continue)'s; nothing drawn depends on it yet.
6. **Which end drives `mac0`..`mac7`**: not decidable in the field (it holds no transistor). Settled by
   `larr`'s rows east of x 3900 and `cdp4`'s row R1 upper.
15. **The track of `rsel12_buf` over the poly row y 13375, at (6452,13372-13389)** (piece `r12`; the row
   is `mac6`'s channel-2 piece, piece `ch1`). Of the same kind as 13: neither metal shot passes
   the metal test for 18 px along the track, the full height of the row. In both chips the track's
   surface there is reddish and dim (`tools/px.py col 6452 13356 13396 4`: chip 2 137/81/28 and
   133/85/38 at y 13376-13380, chip 1 130/54/27 and 133/108/54; the track x 6494 over the same row is
   206-212/159-171/79-89), which is the colour of the open row beside the track ((6468,13374):
   136/97/48). Readings: (a) a plain crossing with a mark on the metal in both chips; (b) a contact
   onto the row, which would put R12's read select on a data line of latch row C; (c) a break in the
   metal. Working assumption: (a). For it: the track's two edge lines run through the crossing
   unbroken in both metal shots (`tools/px.py row 13374 6438 6468 3`: dark at x 6441 and x 6462 at
   every height from 13370 to 13382), which a break would interrupt; neither the metal nor the row is
   widened, and this track's real tap 480 px south has a pad 45 px wide with a ring, a bright centre
   and a hole; the clean shot is plain protected poly under the track (222/165/121 against
   219/162/124 under x 6494), no hole; both stripped shots read like the neighbouring crossings; a
   break would leave `rsel12_buf` with no driver, and a contact would short a select to a data line.
   Against: both chips at the same spot. On chance (rough): one chip alone fails the test for 20 px or
   more at 8 places on these two tracks and at 20 on run 7's three, of about 500 row crossings (about
   3% a chip), so among the field's several thousand crossings a few where both chips happen to fail
   are to be expected; this is the second found. Views `r8_13380_a.png`, `r8_13380_b.png` (4.5x), `r8_x13375.png` (4.6x, four shots, beside
   `r8_x7145.png`, Ambiguity 13's spot).

16. **The track of `cur_eq_q_n` over the poly row y 13744, at (7058,13727-13761)** (piece `fe`; the row
   is `rsel13_buf`'s, the one of Ambiguity 13, 87 px west of that spot). Neither metal shot passes the
   metal test for 18 px and again for 14 px with 3 px between (`g11_scan.txt`), the height of the row
   and its two edge lines. `tools/px.py col 7058 13718 13766 4 all`: over the row chip 2 reads
   47-187/45-136/13-59 (126/129/55 at y 13742) and chip 1 146-174/97-114/28-45, against
   184-217/150-189/68-88 and 196-209/140-179/68-84 on the track x 7014 over the same row. Readings:
   (a) a plain crossing where the metal's surface is dim in both chips; (b) a contact onto the row,
   which would put R13's read select on this wire; (c) a break in the metal. Working assumption: (a),
   drawn plain, no `?` item (as 13 and 15). For it: the track's two edge lines are there across the
   crossing at the same places as beside it (`tools/px.py row 13742 7040 7076 3`: dark at x 7046 and
   x 7067-7070; at y 13775: x 7046 and x 7070), so the metal is neither widened nor interrupted; the
   row is not widened; the clean shot is protected cream of the track's full width with no hole
   (221/169/119 under x 7058, 214/164/110 under x 7014); a real tap of this row, 560 px west, has a
   pad 45 px wide with ring, bright centre and hole; a contact would short a read select to a wire
   that the same row's other dim crossing (`ck_out`'s, Ambiguity 13) would then be shorted to as
   well. Against: both chips, and this is the second dim crossing on this one row (of about 30
   tracks that cross it), which chance alone does not make likely: something about this row's
   surface at some tracks is not understood. What would settle it: the driver of the row y 14480 or
   the far end of the row y 8863 (a net that cannot be a read select). View `g7_t1.png` (4.6x, four
   shots).
17. **The row y 8863 under the wide rail** (piece `fe`; the `?P` x 7550-7592). West of the rail's edge
   (x 7550) the row is open poly (chip-2 metal shot 160-166/110-115/54-63, clean shot red-brown;
   `tools/busl_rowy.py 7500 8835 8890`: centre 8863, 24 px). Under the rail the two edge lines of
   the row run on in all four shots (view `g6_j.png`, 5.5x, four shots), but the clean shot's colour
   between them is dark red (113-143/39-52/35-38: `tools/px.py row 8863 7430 7700 10`), not the cream
   of poly under metal, as far as a slanted boundary at x 7600-7608, east of which it is cream
   (216/171/108); the chip-2 stripped shot shows only fringes there. The clean shot is anomalous
   over this patch (the field above the row is grey-green under the rail's east half where metal
   protected it: trap 28's inversion), and a slanted boundary is not layout. Working assumption: one
   poly row through; drawn uncertain to x 7592. The alternative (the row ends at the rail's edge
   and something else begins) would need an end line across the band at x 7550, where both stripped
   shots show only the rail's etch-boundary line (trap 4).
   **Settled 2026-12-19 (run 20, piece `r17`): one poly, drawn firm.** The clean shot's dark red is
   that shot's colour of poly in the open, and it runs unbroken across the rail's edge line on the row
   (no field colour on y 8858 from x 7537 to 7562); both edge lines keep their y in three shots; the
   rail's edge line is as wide on the row as over field. Why the poly is not protected there in chip 1
   is not established.
18. **`cdp3`'s uncertain row and contact at y 8864 are this row's, and its metal x 7835 does not reach
   them** (seen, not drawn; for `cdp3` (continue)). `trace/cdp3.txt` has `?P 7600,8864 x7848`,
   `?C 7834,8862` and `M 7835,8850 y9414` as parts of `db_b7` ("seen by the first run only, not
   re-checked"). The row and the pad are there: one cream poly from x 7605 to a pad with a ring, a
   bright centre and a green hole at (7835,8862) (view `g8_k_a.png`, 4.3x, four shots). But the pad's
   metal goes **north**, to a second pad at about (7834,8645) (`tools/follow.py 7835 8830 N --gap 16`:
   end (7834,8642); view `g8_pad.png`, 3x), and south of the pad there is no metal at x 7835: plain
   ground over the rows y 8900-9050 in both metal shots (`g8_pad.png`; `tools/follow.py 7835 8900 S`:
   no metal; `tools/busl_both.py h` at y 8900, 8950, 9000, 9060, 9120, 9160: none at x 7835, the
   track x 7880 present; at y 9200 and y 9300: metal at x 7837). So `cdp3`'s metal of `db_b7`
   starts between y 9160 and y 9200 (its contact (7833,9165)), and the row y 8863 is another net,
   which goes on north from (7834,8645) (not read). Had this piece's row been drawn to x 7600, the
   extraction would have joined `cur_eq_q_n` to `db_b7` through those items; it is drawn 8 px
   short for that reason. Proposed to the coordinator: correct `cdp3`'s three lines (handoff).
19. **Polys under these three wires without a contact** (drawn plain, traps 8, 13): `rcs_mv`'s poly
   column under ten metals and its metal y 6913 over `lc1`'s bus polys (x 6275-6451) and whatever else
   lies between x 6250 and x 7208 (`tools/tl5_tracks.py h 6913 6250 7195`: no stretch over 10 px
   without metal, no hole; the follower gives no contact candidate on the 2,700 px from (7208,8590)
   to the pad); the poly corner under `tc2_r5718`'s corner (7360,7453) (Inventory); the three arms on
   `ch1`'s rows; the four foot jogs on the rows y 14264, 14307, 14394, 14437 (two of them `bc1`'s
   lines 5 and 6); the wide metal x 7483-7535 over the two foot rows. None has a pad, a ring or a hole.
   Not looked at one by one: the poly rows of `bw` and `eof` that the northern runs x 7208, x 7360,
   x 7511 and x 7533 cross (the scan flags nothing on them: at most 13 px without metal in both chips,
   no hole).

20. **Polys under and over the three wires of run 12 without a contact** (drawn plain, traps 8, 13,
   15): the eight tracks over `lc1_w7780`'s row y 7780; the staircase metals over the three poly
   columns; the three upper arms on `ch1`'s rows y 11922, 11964, 12008 (173 px each); line 11's track
   over `mac5`'s diagonal poly; the thirteen to eighteen tracks over each of the rows y 14480,
   14437, 14393 (among them `bd1_n2`'s, the read selects', `rcs_mv`'s, `tc2_r5718`'s and
   `cur_eq_q_n`'s with their jogs, `ck_out`'s and `bc1_ld_a`'s) and the wide metal x 7483-7535 over
   the last two. None has a pad, a ring or a hole (Inventory). Not looked at one by one: the poly
   rows of `bw` and `eof` that the northern runs x 6819, x 6861 and x 6905 cross between y 7300 and
   y 8280 (the scan flags the one stretch at (6905,7872-7889), above, and one-chip stretches).
   Would settle any of them from another direction: the far ends of the rows.
21. **Polys under and over the wire of run 13 without a contact** (drawn plain, traps 8, 13, 15): the
   nine horizontal metals over the column x 5367 and the crossing field's tracks over the row y 7041
   (widths measured every 6 px: no pad); the five vertical polys under the metal y 7043 and the rows
   under the run x 6948; the three staircase metals over the poly column x 6904 and the two legs
   beside it; the upper arm on `mac4`'s row y 12052 (173 px); the tracks over the row y 14350
   and the wide metals x 7490-7535, x 7575-7625 over its east end. None has a pad, a ring or a hole
   (Inventory). Three marks are recorded there and assumed no contact: the track x 6408 over `mac6`'s
   row y 13375, dim in chip 2 only (chip 1 bright, no hole in the clean shot, the row not widened; the
   candidate reading, a contact of `rc_l3` onto `mac6`, would need a pad that neither chip
   shows); the greenish patch (6497-6520, 12044-12054) under the upper arm on `mac4`'s row, seen in
   both chips' stripped shots, with both metal shots bright and ringless over it (a contact there would
   join `rc_l3` to `mac4`); the metal y 8625 over the column x 6904, dim in chip 1 only, with
   a greenish patch in the chip-2 stripped shot and chip 2's metal plain (a contact there would join
   `rc_l3` to the undrawn staircase metal). Not looked at one by one: the rows that the run x 6948 crosses between y 7050 and y 8400
   other than the two flagged ones. Would settle any of them from another direction: the far ends of
   the rows.

22. **The crossings of piece `w6` are read as plain** (run 18; guide, traps 8, 15). Twenty-three tracks
   cross six rows, 137 crossings (x 6472 ends before row 6), and none has a pad: no ring beside any track
   in both chips (`tools/busl_padscan.py`), no stretch of 14 px or more without metal
   (`tools/tl5_tracks.py v`), no row widened (`tools/busl_roww.py`). What is recorded and assumed no
   contact: the clean shot's greenish centre at some crossings, strongest at (6774,9796) (`eof`'s track
   over row 6: red minus green -14 for 10 px; a contact there would join `cdp3_cw_c2` to that track's
   net), (6862,9709) (`trunks`' line over row 4: -6) and (6689,9796) (-5); and chip 1's metal dim for
   20-35 px at nine crossings where chip 2's is bright (Inventory). A real tap of these tracks has a pad
   about 40 px square with a ring in both metal shots (the end pad (6514,9535) of piece `qc`, 40 px north
   of row 1, is the control). Would settle any of them from another direction: nothing more is needed
   for the rows' own ends (both are drawn by their packages); a tap would show as a second driver or an
   unexplained load on one of the tracks' nets.

23. **The metals of pieces `ya` and `yb` lie on `fld`'s poly rows without a contact** (run 18; guide, trap
   13). The metal y 6762 (`ck_a`) lies on the row y 6756 for 380 px (x 7040-7424) and the metal y 6718
   (`r4_b0_q`) on the row y 6712 for 420 px (x 7050-7468); the rows are `fld`'s two polys (`trace/fld.txt` 146, 152: the row y 6756 is `rc0_q_buf_n`'s line and the
   row y 6712 `rc0_n`'s, each from the logic west of the selector to the counter channel), which come from
   the north-west by diagonals and run on east beyond the corners. Read as two nets each: no ring and no widening of
   either metal in either chip, no hole in the clean shot's salmon row (`y_mid2.png`, 2.7x; `y_corners.png`,
   4.5x), `tools/tl5_tracks.py h` finds no stretch of 14 px or more without metal, and
   `tools/busl_padscan.py h` finds only one-flank darkness of 22-365 px on the north side (the row's edge
   beside the metal; a pad's ring is dark on both flanks for about 40 px). Each metal has its own pad at
   its west end and `bw`'s pad at its south end, and each row has its own ends, so no contact is needed. A
   dark blob in the clean shot at (7447,6762), in the 26 px gap between the two metals on the row y 6756,
   is in neither chip-2 shot and not in chip 1's metal shot (trap 2). At the corner (7468,6718) chip 1's
   metal is dim over about 16 x 18 px (red 116-121 at x 7470-7474 on the row y 6716, against 162-178 west of
   it) and the chip-2 stripped shot has a dark patch there (red 82-88 at x 7462-7474); chip 2's metal is
   bright through the corner (205-210/161-184) with no ring, the clean shot is uniform cream
   (202-208/160-166, no hole; the control pad (6538,6717) reads 169/167 and 138/171 at its centre on the
   same command, `tools/px.py row`), and the metal keeps its width: read as a plain corner (found by the
   round-18 reviewer; its `y_corner7468.png`, 9.5x). The candidate reading, a contact
   somewhere along the overlap, would join `ck_a` to `rc0_q_buf_n` or `r4_b0_q` to `rc0_n` (each of those has a driver of its own in
   the extraction, so the join would show as two drivers on one net).

24. **The box (11703,6556) is read as a buried contact onto the band north of it** (run 19, piece `yc`;
   guide, trap 24). Its interior is plain in both metal shots where the poly column that enters it is
   orange, it has the heavy outline on all four sides, and the only things that touch it are the poly
   from the south and the band on the north (field east and west by the chip-2 stripped shot). The band's
   class (diffusion) is from the chip-2 stripped shot's red minus green with two field controls beside it,
   not from a traced device: if the band were poly, the box would be a poly-to-poly feature that this
   process does not have. What the band is part of is not read (Not done).
25. **`ral`'s metal x 11390-11402 lies on piece `yc`'s poly column for 150 px (y 6455-6606) without a
   contact** (guide, trap 13): the metal is unbroken and of constant width in both chips, the clean shot is
   salmon throughout with no hole (`tools/tl5_tracks.py v 11396 6400 6640`). The metal is `rst_cnt`'s
   (`wl`'s contact (11392,7210) north to `ral`): a contact would join `r3_hi_zero` to `rst_cnt`.
26. **The field on y 6845 between the two rows of the knot** (pieces `yd`, `ye`; traps 2, 34): about
   x 7830-7850, under `eofw`'s metal. First read from the clean shot only (pink against cream on two
   control rows at the same x, and field for 63 px down the column x 7846); the round-19 reviewer added
   the metal shots: down the column x 7838 both stay bright from y 6825 to y 6865 (190-228 and 199-232;
   `tools/px.py col 7838 6815 6875 10 metal,metal1,acid,acid1b`), with the dark edge lines of a row only
   at y 6802 and y 6888, and chip 2's stripped shot is flat there (141-161/131-139/84-96). Supported
   also by the count of rows (three in, three out) and by each row having a visible turn (the column
   x 7809-7827 in the open west of the metal, the open column x 7855-7868). The other reading, one
   straight row as `cdp2` drew it, would join `rst_cnt` to `rst_b` and `rst_b`.

## Run 20 (2026-12-19): the region against the present trace; the rail's two stretches; both uncertain items firm; R52, R72

hd6845-runner, Claude Fable 5.2; 2026-12-19 16:57 to 17:30 +0000. Commit before the run: 7c85eac. The
notes' lists dated from 2026-11-24, and `eof`, `lc1`, `amr`, `cdp2`, `cdp3`, `bc1` and `bl0` have drawn
in and round the region since, so the run began with one survey of both parts against every trace file.

### Survey: what was still undrawn

- `.venv/bin/python tools/undrawn.py 4780 10400 7550 15000 --layers DPMBC` and the same for
  `6450 6400 7600 10400` (250 px cells, then `--cell 75` on each cell over 15 %): the holes at
  (5725-6025, 11325-11475), (5650-5800, 11550-11850), (5575-5800, 13600-14050), (5775-6300,
  14925-15000) and (6950-7450, 6900-7150) are empty field on views with every trace outlined (`s20_A.png`,
  `s20_B.png`, `s20_C.png`, `s20_N1.png`); the hole at (7450-7600, 8400-8650) is the rail of piece `vs1`.
- `tools/busl_mdrawn.py h Y 4780 7660` for y 10410, 10460 .. 14960 and `h Y 6450 7660` for y 6410 ..
  10360; `v X 10400 15000` for x 4790, 4840 .. 7640 and `v X 6400 10400` for x 6460 .. 7660: 32 runs
  of metal that no item covers at the run's centre. Eleven are drawn pads, corners and contacts that
  the tool's centre test misses (`tools/busl_items.py` at each: (5390,14893), (5590,13644),
  (5940,12473), (6510,8538), (6560,8127), (6710,10276), (7410,8081), (7410,8219), (7384,7460),
  (6817,8410), (7640,14069)). The others are the rail of piece `vs1` (x 7555-7611 on the cuts y 8460 ..
  8610 and y 8810, 8860; x 7560, y 8474-8642 and 8807-8867) and one run at (7542-7576, 14060), which
  is `cdp4`'s plate ("The gap south of `cdp4`'s plate", below). The tool does not see thin dim metal
  (guide, trap 19), and the cuts are 50 px apart: a metal shorter than that between two cuts and
  parallel to them is not found by it.
- Four views with every trace filled, clean shot: `s20_m1.png`, `s20_m2.png` (the main part, 0.45x),
  `s20_n1.png`, `s20_n2.png` (the northern part, 0.65x): no row, column or track without a fill, but
  the rail of piece `vs1`. At these scales a row 20 px wide is 9-13 px.

### Piece `vs1`: the VSS rail x 7552-7598, two stretches (supply metal; no contact)

The wide metal west of the central datapath's column 0 was drawn in pieces by three packages: `eof`'s
`M 7575,7855 y8460 w=46` (from the gate g7700), `cdp3`'s `M 7598,8640 y8800 w=92` and
`M 7623,8556 y11200 w=46`. Between them:

- **North, y 8455-8645** (`M 7575,8455 y8645 w=46`, and `M 7590,8556 y8645 w=30` for a clear overlap with `cdp3`'s rail where the metal widens): one metal, west edge x 7548-7552 (the dark line),
  east edge x 7597-7600 down to y 8553, where it widens east into `cdp3`'s rail x 7600-7646. Both metal
  shots at 3x and the clean shot, `vs1_a.png`: the ground beneath is featureless (pink and green
  interference colours of protected field, no outline, no specks); the dark rings and blots on the metal
  lie at different places in the two chips (about (7568,8490), (7627,8573), (7612,8600) in chip 2; about
  (7575,8517), (7600,8583), (7564,8575) in chip 1): marks, not contacts.
- **South, y 8795-8872** (`M 7581,8795 y8872 w=58`, x 7552-7610, the east 10 px over `cdp3`'s rail): the metal x 7552-7600 runs on from `cdp3`'s piece
  to a south end at y 8872-8874, which lies on the south edge line of `cur_eq_q_n`'s poly row
  (`tools/px.py col 7585 8866 8896 2 metal,metal1,acid1b` and the same at x 7562: bright to y 8870, the
  edge y 8872-8878, ground brightness and the clean shot's open green from y 8882). At y 8820 the metal
  is one piece from x 7554 to past x 7606 (`tools/px.py row 8820 7540 7606 2 metal,metal1`): no line
  between this stretch and `cdp3`'s rail. The row passes under it without a contact (piece `r17`).

Overlay: `vs1_ov.png` (2.6x, both metal shots). With it `eof`'s rail piece is one drawn metal with
`cdp3`'s rail: the full extraction's `vss` goes from 16 separately drawn pieces to 15.

### Piece `r17`: `cur_eq_q_n`'s row under the rail is one poly (was `?P`; Ambiguity 17, AMB-046)

`P 7600,8863 x7550 w=22` (drawn 8 px onto `cdp3`'s row for a clear overlap), 42 px between this package's open row (west of x 7550) and `cdp3`'s row (firm
from x 7592 since 2026-12-17). Run 11 left it uncertain because the clean shot is dark red between the
row's two lines there, not the cream of poly under metal. What is measured now:

1. **The two edge lines run through at one y in three shots.** `tools/busl_band.py 8851 8875 7500 7660 4`
   (new: for each x and shot the y and depth of the band's north and south line and the colour of its
   middle): north line y 8849-8854 and south line y 8871-8876 at every x from 7500 to 7644 in chip 2's
   metal shot and chip 1's, depth 60-131 under the rail (x 7556-7608) but on chip 2's blot; in chip 2's
   stripped shot y 8849-8852 and 8873-8880. The only columns where the middle is as dark as the lines
   are x 7548-7552 (the rail's own west edge line, which crosses field too) and, in one chip each, a
   blot: chip 2 at x 7572-7580 (chip 1 bright there, 175-193/135-153/69-82) and chip 1 at x 7612-7632
   (in `cdp3`'s firm part; chip 2's red 135-170 there).
2. **No break hides in the rail's edge line.** The line is as wide on the row as over field:
   `tools/px.py row Y 7536 7562 1 metal,metal1,acid,acid1b` gives chip 2's red below half-way between
   its level west of the line and the line's minimum on 6-7 px, x 7546/7547 to 7552, on y 8840 (field
   above the row) and on y 8858, 8863 and 8868 (the row), with the minimum (69-78) at x 7549-7550 on all
   four. And **the clean shot shows the row unbroken across that line**: on y 8858 it is red 91-126,
   green 29-81 at every pixel from x 7537 to 7562, where field reads 152/151/105 in the open and 195/112/121
   under the rail on y 8840. No sample of field colour lies on the row.
3. **Under the rail the clean shot's middle is poly-coloured, though not protected.** Middle colour
   97-131/35-51/32-42 from x 7556 to 7584 (the same command as 1), 100-132/58-95/35-63 at x 7588-7608
   (the slanted boundary), cream 171-210/126-157/86-109 from x 7612. Dark red with green and blue far
   below red is how that shot shows poly in the open (this row west of the rail: 103-112/59-77/43-47
   on y 8858); protected field is pink (blue equal to green), diffusion tan or green. So the anomaly is
   that the poly is not protected there, not that the poly is absent. Why it is not protected is not
   established: chip 1's metal shot is reddish over the same stretch (169/100/58, 158/108/58 at x
   7584-7588 on the band's middle against 187-210/152-172 beside it), which would fit damaged metal on
   that die, but that is an inference.

The alternative of Ambiguity 17 (the row ends at the rail's edge and something else begins) needs an end
line across the band or field on the row: neither is there in any shot. Drawn firm. `tools/unsure.py
--equations cur_eq_q_n`: `FIRM cur_eq_q_n = NOT((cdp3_w8063 & cur_eq) | cur_eq_q)` (it was firm before:
the equation is `cdp3`'s; what is firm now is the wire from that latch to its load in the bottom-centre
logic). Views: `r17_4.png` (5x, four shots).

### Piece `r10`: `bc1_ld_a`'s thin metal over `cdp4_rst`'s box (was `?M`; Ambiguities 9, 10)

`M 7556,13895 y13953 w=14`: the body of the thin metal is dark for 51 px in both metal shots where it
passes over the buried-contact box (7535-7580, 13903-13940) of `cdp4_rst` (guide, trap 27). Re-read by
the method of trap 27 (a)-(d):

- **A plain stretch of the same metal** (`tools/eof_edgepair.py 7546 7566 13600 13700 --brief`): both
  lines on 101 of 101 rows in each chip, west line x 7545-7548, east line x 7566-7568, spacing 20-23.
- **The stretch** (`tools/eof_edgepair.py 7546 7566 13888 13958 --rows`): chip 2 both lines on 67 of 71
  rows (the west line missing on y 13903-13905 and 13936, the box's north and south outline), west
  x 7545-7546, east x 7567-7568, spacing 21-23; chip 1 both on 62 of 71 (west line missing on
  y 13902-13905 and 13927-13930). In chip 2 the depths are 13-60 (west line) and 12-41 (east line) on
  the box's centre rows y 13907-13933, and 6-23 on the outline rows y 13901-13906 and 13934-13944, where
  the rows are dark nearly right across and the count is weak evidence (trap 27 (g)).
- **Shifted pairs** (`--shifts="-8,-5,-3,3,5,8"` on y 13895-13953): chip 2 both lines on 55 of 59 rows
  at the metal's x against 17, 0, 24, 10, 4, 0; chip 1 50 of 59 against 11, 0, 0, 49, 0, 0 (the +3 px
  pair overlaps the true lines within the window).
- **The clean shot, same rows** (`--layers acid1b`, no metal there): the west line on 7 of 86 rows, the
  east line on 43 (the box's own east ring, x 7564-7568, on y 13902-13932). So **the east line on the
  box's rows may be the box's own; the west line is the metal's** (the box's west side lies at
  x 7530-7537), and it runs on across the box in both chips. A break inside the box's own outline bars
  (4-6 rows north, 10 south) is not excluded by this, as at the stretches trap 27 lists.
- **No pad**: the lines' spacing stays 21-23 px (a pad of these metals 26-28; a weak measure), and the
  view shows no square ring (`r10_4.png`, 4x, four shots).
- **No contact**: `tools/eof_greenw.py 7546 7567 13890 13958 --layer acid1b`: none; the control, the
  metal's own end pad, `... 12955 13010`: a hole y 12987-12993, x 7549-7562, 14 px wide, red minus green
  -34, inside the lines. In chip 1's fringed shot (`--layer acid1`) one patch of 9 px at y 13890-13896,
  north of the box and absent from the clean shot (173/102/96 there), against two holes on the pad.
  Through the centre (`tools/px.py col 7556 13896 13952 4 acid,acid1,acid1b`): the clean shot is tan
  to cream on the box's rows (154-195/125-166/87-113; the pad's hole 158-159/175-178/102-111), chip 1's
  fringed shot dark (34-107/8-68/3-33; the hole 136-173/140-159/67-77), chip 2's stripped shot neutral to
  greenish (63-147/61-145/52-76), as a box of this kind reads with or without a metal (trap 27 (d)).

Drawn firm. `cdp4_ld` (old name) and `bc1_ld_a` are one net without an uncertain item (`tools/unsure.py`: 58 to
56 nets joined only through uncertain items, 659 to 657 items; the two nets gone from its list are
this one and `cur_eq_q_n`). The reviewer's spot (7557,13929) of Ambiguity 9 stands as read there.

### Re-read R52 for this file: no branch on the long poly segments

`.venv/bin/python tools/eof_teeall.py trace/busl.txt`: 126 straight segments of 120 px or more, 11 with
a hit. Two are drawn poly (the corner of the row's own wire at (5493-5502, 13445); the poly of piece
`ctl` beside the row y 13332 at (7511-7523, 13315)). Nine lie where a drawn metal track crosses the row,
7 px outside its edge, each 9-15 px long: (6118-6127, 10605), (6853-6865, 11905), (7011-7026, 14548),
(7205-7220, 12806), (6922, 8499-8514), (6618-6630, 14246), (6865-6874, 9683), (6775-6787, 9693),
(10372-10381, 6829). At each, a profile along the track away from the row
(`tools/px.py col X Y0 Y1 3|4 acid,acid1b`, or `row` for the column x 6893-6915) shows the salmon only
within about 8 px of the row's edge line and then field: the clean shot pink (180-210/100-136/105-128: blue
within about 30 of green, where the salmon of poly has it 50 lower) and chip 2's stripped shot red over green by 16 or less (30 at
(6122,10590-10606), under a thin metal's ghost, where the clean shot is pink; trap 40). At (7011-7026,
14548) the flank lies between `tla`'s pad (6992-7032, 14504-14540) and the row y 14567: 12 px of pink
on y 14542-14554 with the pad's dark line north of them (`tools/px.py col 7027 14500 14586 3
metal,acid,acid1b`): not joined, as drawn. None is a branch. The tool's limits are its docstring's.

### Re-read R72 for this file: what each contact lands on

`.venv/bin/python tools/busl_cland.py busl` (new: the poly, diffusion and buried-contact items of any
package under each contact of a file): 135 contacts; 126 lie on a poly pad of this file's own wire (a
pad rectangle with its row or column, drawn with it); 9 on a diffusion box drawn here with its row, 53 x
54 px or 46 x 48 px (the eight ends of `cdp3_hw_c#`'s diffusion rows and (7555,11118)). None lies on a
box of 35 px or less whose wire this file does not draw, and none on another package's box: the shape
of R72 does not occur. `tools/t.sh busl padjoin.py`: 0 contacts reached by two metal items.

### The old lists against the present trace

Each item of the lists of runs 16-19 that was left to another package, by `tools/busl_items.py` at its
place: the thin metal x 8545-8558 and its pad (8552,6886): `trace/cdp2.txt` 756-759; the second box
(11544,6520) on `r3_hi_zero`'s band: `trace/amr.txt` 454-463; the rows y 7256 and y 7300 east of x 7600:
`trace/cdp2.txt` 866-867; the row y 7431 west of x 6450 to its end pad: `trace/lc1.txt` 383-385; the
wide metal x 7577-7617 at y 7225-7320 and the "second wide metal x 7555-7600, y 14090-14760":
`tools/busl_mdrawn.py h 7270 7540 7700` and `h 14400 7500 7700` find no undrawn metal (the second is
`trace/bc2.txt` 893-894); `tla`'s diagonal of `rcs_e4`: `tools/busl_mdrawn.py h 8700` and `h 8760` now
find it under `trace/tla.txt` 217. The rows west of the pads (6146,6847), (6189,6716), the foot rows
east of x 7550 and the top ends of pieces `ca`-`cd` are ports that `tools/openports.py --prefix busl`
lists as joined.

### The gap south of `cdp4`'s plate (seen, not drawn: `cdp4`'s file)

The cut y 14060 gave undrawn metal at x 7542-7576. `tools/px.py col X 14040 14120 4 metal,metal1,acid1b`
at x 7560, 7600 and 7632: at x 7560 (west of the diffusion under the plate) the metal is bright without
a break from y 14048 to y 14064-14072 in both chips; at x 7600 and 7632 it is bright at y 14052-14056
and y 14068-14072 with a dark line at y 14060-14064 between, where the clean shot has the south edge of
the plate's diffusion (tan to y 14056, a dark line, pink from y 14068). So the plate's metal runs to
about y 14073 and the line is the diffusion's edge beneath it (trap 3). South of it both metal shots are
orange on y 14084-14096 (open poly: `bc1`'s row) and bright again from about y 14110 (`bc2`'s metal):
the plate and `bc2`'s metal are not joined here.

### Extraction

`tools/t.sh busl netlist.py`: 85 nets, 0 transistors, 0 errors (the 22 warnings are names whose other
pieces are in other files). Full: 2518 nets, 5401 transistors, 0 errors, 0 warnings, as before.
`tools/t.sh busl sameconn.py 7c85eac` and `.venv/bin/python tools/sameconn.py 7c85eac`: connections
identical. `tools/unsure.py --equations`: 1466 of 1643 firm, as before (no equation's gates lay on
the two items; what is firm now is two joins).

## Run 21 (2026-12-26): R16 for `eof`'s channels in the small places

hd6845-runner, Claude Fable 5.2; from 2026-12-26 11:05 +0000 (the claim). Commit before the run: 4b56a925. A re-read; no new
transistor, no new net. `tools/nextwork.py` named Re-read item R16, block `eof`, a closed prefix whose part of R16
is worked under the prefix that holds each region. What was left of it (`tools/bc2_r16eof.py --list`: 38 channels
outside the regions of `larr`, `bc1`-`bc4` and `tr1`) lies in ten small clusters, the largest across the east
edge of this package's northern part. They are taken here as batches of re-read pieces under the one claim, whose
region names each place; all geometry is `trace/eof.txt`'s, corrected as named fixes (3ad667a4, 58dbeb81, 468bf775, f20f7fc1).

**Method**, the same at every place: `tools/tla_r16.py X0 Y0 X1 Y1 --file eof --all --layers
metal,metal1,acid,acid1b` (each channel cut along and across its gate in four shots); `tools/bc1_r16.py X0 Y0 X1
Y1 --file eof` (every rectangle's outer edges); `tools/wl_open.py` over the rectangle; then `tools/bc3_lines.py`
(the lines of `tools/wl_edges.py`) on each flagged edge at two places or more, and views of the chip-2 shots.
A shape was redrawn where an edge lay 6 px or more beyond the inside of its line in three shots; smaller
differences are listed and left. Not read: pads, the insides of buried-contact boxes, `?` items (R12's).

### Batch 1: five pieces, 30 channels, all as drawn

Every one of the 30 channels is poly over diffusion in both chip-2 shots (and in chip 1's two), with its
boundaries on edge lines within 3 px but for those named below. No `<<<` of the cut tool stands for a misread.

| Piece | Rectangle | What `eof` draws there | Channels |
|---|---|---|---|
| E | x 7480-7780, y 7600-8470 (this package's northern part and `cdp2`'s west edge) | the gate `g7700` (three rows under the VSS rail x 7552-7598, load east); the cells `eof_dly` (u2, and u3 at 0,+130) and `eof_dinv` (u4) | 4 + 4 + 2 |
| H | x 11700-12030, y 2220-2790 (beside the die marking) | the three inverters between the rails x 11802-11856 and x 11975-12030 that make `vsync_drv_in`, `hsync_drv_in_n` and `hsync_drv_in` | 6 |
| G, I | x 11380-11660, y 6840-6990; x 12640-12990, y 6850-7130 (the band above the mid-right array) | the inverter on `tc2_sr_q` (`wl_h0`); the two inverters of `hsw_l3` | 2 + 4 |
| A | x 2320-2570, y 2200-2510 (north of the top-left logic) | the NOR of `tl1_w5936`, `rcs_c1`, `sl_eq_r5_n` (`tl1_w2637`) | 4 |
| D | x 7040-7450, y 18590-18940 (the bottom band) | the driver of `clk_w` and the inverter in front of it (`clk_w_n` = NOT `clk`) | 4 |

**Shapes redrawn** (eleven in the run, and items 8 and 9 after the review; geometry only; lines from `tools/bc3_lines.py row|col`, metal / metal1 / acid / acid1b):

1. E, `g7700`'s west output box, `D 7490,7805:7520,7832` -> x 7530. The box's S line y 7830-7831 runs east to
   x 7528 (col 7528: 7830 / 7830 / 7831 / 7833; col 7536: 7821 / 7820 / 7822 / 7823) and the E line is x 7533
   (rows 7824, 7828). View `r21_E3.png` (4.9x, three shots).
2. E, cell `eof_dly`, the node under the rail, `D 7546,8068:7603,8180` -> y 8173. S line y 8174-8176 at
   x 7560, 7575, 7590 in four shots; the next line (y 8197-8199) is u3's box. Copy u3: y 8304-8306. In the clean
   shot the ground between is pink. View `r21_E4.png` (4.1x, four shots).
3. E, cell `eof_dinv`, the load's strip `D 7594,8405:7734,8432` -> `D 7594,8410:7652,8423` and `D 7650,8405:
   7734,8432`. In the open the strip lies between the lines y 8407 and y 8426 (cols 7604-7638, four shots); the S
   line is y 8427 at x 7644 and y 8434 at x 7656; under the plate 8404 / 8433. Views `r21_E5.png`, `r21_E6.png`.
4. G, the source box `D 11435,6843:11476,6956` -> y 6853. All four shots have two lines at x 11440-11470, y
   6833-6836 and y 6851-6854; the clean shot is salmon north of the first (a poly row under the rail), grey between
   them (field) and tan from y 6855 (`tools/wl_edges.py col 11466 6815 6890`). The copy of this build 1,322 px east
   (I) is drawn from y 6853 and has its line at y 6851-6854.
5. I, the link `D 12795,6930:12822,6957` -> y 6937. N line y 6933-6935 at x 12806 and x 12815.
6. D, the driver's diffusion east of its gate column, `D 7138,18677:7208,18780` and `D 7116,18820:7209,18875` ->
   x 7202. E line x 7202-7203 in the two metal shots and chip 2's stripped shot on rows 18690, 18720, 18755,
   18838, 18862 (7205-7207 in the clean shot). View `r21_D1.png`.
7. D, the inverter in front: the top box `D 7304,18600:7368,18649` -> x 7361 (E line x 7361-7365, under the band);
   the stem `D 7304,18645:7343,18750` -> y 18740 (its S end is the line y 18742-18743 at x 7312 and x 7322, absent
   at x 7334 and x 7345, where the diffusion runs on south); `D 7340,18700:7445,18748` -> x 7436 and `D 7328,18745:
   7441,18832` -> `7328,18738:7436,18832` (E line x 7436-7438 on rows 18712-18815; the N edge moved so that the
   lower piece still overlaps the stem). Views `r21_D2.png`, `r21_D3.png`.

8. After review round 21 (58dbeb81), D, the inverter in front again: **the load's stem is x 7304-7331, not
   7304-7343** (lines x 7301 and x 7331-7334 on rows 18652, 18675, 18690, 18707 in four shots; the clean shot,
   protected under the band, is channel-bright only at x 7306-7330 and paler salmon, poly over field, from there to
   the block's east end), so the load's channel is 27 wide where 39 and a second patch of 15 were drawn. The node
   north of the row leg begins at the line y 18722-18724 for x 7338-7352 (cols 7338, 7345, 7352: lines 18714, the
   block's south edge, and 18723, with field between), not at y 18700 under the block's east end. Drawn now: the
   stem `D 7304,18645:7331,18740`, a foot `D 7304,18726:7360,18740` east into the node (rows 18732 and 18738 have no
   line from x 7302 to x 7391), and the node's north part from x 7358 (`D 7358,18700:7436,18748`, under the tie box
   and beside the gate column). Views `r21_D4.png` (5.2x, four shots), `r21_D5.png`. My own cut of the stem's east
   edge had been flagged by `tools/bc1_r16.py` (+8 at y 18671, -12 at y 18698) and I had taken it for the load
   block's end.
9. After review round 21, G: the supply contact `C 11448,6862 s=24x24` -> `C 11447,6875`: the ring's lines are
   y 6863-6866 and y 6888-6889 down x 11447 and x 11432 / 11462 on row 6875 in both metal shots; it was drawn 13 px
   north of its ring and overhung the box's corrected north edge by 3 px. The copy at I is drawn at y 6873.

`.venv/bin/python tools/sameconn.py 4b56a925`, `TRACE=eof .venv/bin/python tools/sameconn.py 4b56a925` and
`tools/t.sh busl sameconn.py 4b56a925`: `connections identical`, before and after items 8 and 9. Full extraction:
2580 nets, 5421 transistors, 0 errors, 0 warnings, as before.

Not decided in D (from the review; same nets either way): whether the 9 px between the tie box and the upper gate
column (x 7382-7391, y 18698-18716) is diffusion, which makes that part of the gate 48 or about 27 wide; drawn as
diffusion, as `eof` had it.

**Read and left as drawn**:

- E: `g7700`'s ring (top strip lines y 7611 / 7630, strap x 7636 / 7655, bottom strip y 7740 / 7761), the node's arm
  east (y 7800 / 7819), the T's arm (x 7640 / 7660), the column's S end (y 7819-7821), the load (strip y 7781 / 7810,
  plate y 7761 / 7827, x 7666 / 7723). `eof_dly`'s arm north to the load: the rail's edge line is x 7604 on every
  row, the arm's own lines are x 7614-7615 and x 7631-7633, so its three shapes that begin at x 7612 are 4-5 px wide
  on the west (not redrawn). Its bottom strip: lines y 8175 / 8194, drawn 8172-8194.
- H: gate rows: unit 1 lines y 2321 / 2348 (drawn 2326-2346), unit 2 y 2538 / 2565 (drawn 2544-2562: 3 px inside its
  north line, 18 long where unit 1 is drawn 20; not redrawn, guide section 3). Unit 3's output box: its
  diffusion's S line is y 2704 (drawn 2698) and it meets the drain on a slant from (11759,2704) to (11774,2710);
  the channel's west edge is x 11776 in four shots (view `r21_H2.png`, 4.5x four shots).
- G, I: the strips under the two plates have lines y 6901 / 6930 at both (G drawn 6905-6927, I 6903-6924: 3 px
  short); I's node strip west has lines y 6939 / 6958 (drawn 6938-6952: 4 px north of its place); G's link N line
  y 6935 (drawn 6932).
- A: the band's edge lines y 2428 and y 2465 cross all three gate columns in four shots. **The two ground fingers
  between the band and the VSS pads are diffusion, one with the band** (they decide the NOR): down x 2395 and
  x 2527 there is no line at y 2427-2428 in the two metal shots and chip 2's stripped shot (plain 157/126/77 and
  170/132/85 from y 2411 to y 2461), where the controls x 2436 and x 2484 have the line in all four shots with
  field north of it (`tools/wl_edges.py col X 2396 2475`; view `r21_A2.png`, 3.2x four shots). The cut tool's
  "field" at y 2446, x 2391-2400 and x 2520-2536, is inside the band: its colour test fails on strips of 10-17 px.
- D: the lower gate column has lines x 7351-7353 / 7377-7380 (drawn 7352-7372: 3 px west of the inside of its
  lines); the row leg y 18742-18744 / 18770-18772 (drawn 18748-18767); the upper column x 7391 / 7418.
- `tools/wl_open.py`'s groups in the five rectangles are slivers on edge lines (2-9 px) and plain ground beside
  the rail x 7552-7598 (x 7610-7624: one line, the rail's, on rows 7900, 7960, 8360; ground 164/133/85). The
  largest, "P-not-drawn" x 2350-2454, y 2321-2337, is the S edge line of the NOR's output branch and field
  below it (cols 2380, 2420: lines y 2309, 2328, 2346; 154/140/80 between the last two).

### Batch 2: five pieces, 27 channels, all as drawn

The same method. Every channel is poly over diffusion in the chip-2 shots and in chip 1's, with its boundaries on
edge lines. One unit's strips were redrawn (468bf775, piece F); nothing else changed.

| Piece | Rectangle | What `eof` draws there | Channels |
|---|---|---|---|
| C | x 5580-5870, y 7780-8080 (the left-centre logic) | `ral_stb` = NOR(`lc1_w7733`, `clk_w`): two L-shaped gates under the VSS rail x 5667-5713, the load east (piece u7900) | 3 |
| B1, B2 | x 4830-4960, y 16780-16910; x 5470-5660, y 16060-16200 (the bottom-left logic) | the two island devices: a gate plate across a closed diffusion box under a metal island (pieces cap218, cap998; nets `eof_w16884`'s and `eof_w16168`'s islands) | 1 + 1 |
| F | x 8340-8640, y 4740-4900 (`cdp1`'s slice 0) | `sl_eq_r5_n` = NOT `sl_eq_r5`: one pull-down under slice 0's VSS rail, the load beside the VCC rail | 2 |
| J | x 13860-14030, y 15610-15735 (`bd1`) | the load of the lower half of `bd1`'s latch on R4's match (piece r4lat) | 1 |
| L | x 8250-8880, y 15840-16330 (`bc1`'s region) | the copies of `tl1`'s latch cells `tl1_ua` and `tl1_ub` that `eof` places: l15 whole (x 8571-8793, mirrored) and the eight channels of l18 north of y 16330 (x 8282-8504) | 11 + 8 |

**Shapes redrawn** (piece F only; geometry only; `tools/bc3_lines.py`, metal / metal1 / acid / acid1b):

1. The node strip `D 8392,4824:8532,4848` -> y 4830: its N line is y 4827-4829 at x 8478, 8488, 8496 and 8506 in
   four shots, so it was drawn 6-7 px beyond the inside of its line. The tab up into the tie box, `D 8513,4788:
   8529,4830`, is lengthened to y 4836 so that it still overlaps the strip (the tan column down x 8521 has no break
   from y 4790 to y 4841, as `eof`'s comment has it).
2. The strip under the load, `D 8526,4820:8650,4858` -> `D 8526,4820:8598,4852` and the land `D 8594,4820:
   8650,4858` (the split first made at x 8588-8592 left 2 px of the land under the load's poly; moved east after
   review round 22, f20f7fc1: the line steps south between x 8592 and x 8604). Under the load block and west of it the S line is y 4854-4856 at x 8538-8595 in the two metal shots and
   chip 2's stripped shot (y 4857-4858 in the clean shot); east of the block, on the land with the VCC contact, it is
   y 4863-4865 (x 8620). N line y 4817 throughout. **The load's channel is 32 wide, not 38** (extracted `W/L 32/40`). View `r21_F2.png`
   (the overlay after the first change).

`.venv/bin/python tools/sameconn.py ef185f55`, `TRACE=eof .venv/bin/python tools/sameconn.py ef185f55` and
`tools/t.sh busl sameconn.py ef185f55`: `connections identical`, before and after the change of f20f7fc1. Full extraction: 2580 nets, 5421 transistors,
0 errors, 0 warnings, as before.

**Read and left as drawn**:

- C (view `r21_C1.png`, 2.3x): gate 1's row has lines y 7852 / 7879 (drawn 7856-7876), gate 2's y 7939 / 7966 (drawn
  7944-7961: 17 long between lines 27 apart, where gate 1 is drawn 20; not redrawn, guide section 3).
  The load: plate lines x 5795 / 5837, the strip under it y 7900 / 7968, the plate's S end y 7981 (drawn 7977).
- B1, B2 (views `r21_B1.png`, 4.4x, `r21_B2.png`, 3.6x): each device's channel edges are within 3 px of their
  lines in four shots. B2's lead `P 5568,16120:5610,16139` has its N line at y 16113
  (4 px short on the north). Whether the islands' gates carry a contact (`eof`'s Ambiguity 144) was not read again:
  R16 is about the channels.
- F (views `r21_F1.png`, 2.15x, `r21_F2.png`): the pull-down's gate row and its channel (W 62) on their lines; the
  load block x 8550-8590 as drawn.
- J (view `r21_J1.png`, 3.5x): the plate's lines x 13935 / 13993, the strip's y 15660 / 15688 (drawn 15659-15689, to
  the lines' centres, as review round 9 of `eof` left it), the foot y 15705.
- L (`tools/tla_r16.py 8250 15840 8880 16330 --file tl1 --all`: the cells are `tl1`'s masters, so the cut is asked of
  that file; view `r21_L1.png`, 1.6x, the east cell): all 19 channels read poly over diffusion wherever they lie in
  the open (one, l15's at x 8574-8624, y 16066-16092, is classed "dark" in chip 2's stripped shot, 133/95/40 where
  its twin 95 px south is 149/105/49: the same hue under a thin metal's shadow, and channel-bright 225/168/119 in
  the clean shot). What the tool flags is the masters' own geometry, not a misread: the two stacked gates of l15 at
  x 8696-8768, y 15991-16009 and y 16031-16049 have both ends 5-9 px east of the drawn ones in four shots (W edge +7
  to +9, E edge +4 to +7: the stack's diffusion begins about 8 px east of where the placed master has it; Re-read
  item R35(b) names this at the copies further south); the gate at x 8603-8646, y 16283-16305 has its E edge +6 / +7
  in the two metal shots only; the rest (the W edge of the two gates x 8574-8624, the E end of l18's two at x
  8307-8379, one corner of x 8689-8766, y 16241-16267) read +7 to +9 in the metal shots and -6 to -8 in the stripped
  ones, the two lines of one outline. Two free gate ends of the masters are drawn short (review round 22): the
  third pull-down's rounded end, drawn 4 px past its diffusion edge, runs 10-12 px past it (l15: diffusion edge
  x 8736-8739, poly end x 8750-8753 on rows 16108-16120), and l15's lower stack rows, drawn to x 8666 / 8674, end at
  about x 8680 (the diffusion's W edge is x 8691-8693). Nothing is redrawn here: a master's shape is `tl1`'s, and
  R35 holds it.
- `tools/wl_open.py` in the five rectangles: slivers on edge lines and plain ground; nothing undrawn.

## Review

**Round 1: full review** (2026-11-19 14:05 +0100; a fresh Fable 5.2 reviewer agent; commit 59157c2; piece `h8`).
Told to suspect: the track staircase's order, the north pad staircase, the poly rows (a step, a
break, a tap, the red patches), each south pad (which track is on it, whether it ends), the lower
tracks' crossings, the diffusion rows (straight, their layer, c3's step), a shift by one row at x 7600.
Checked (25 images in `cache/scratch/busl/review-1/`): both pad staircases and the track staircase at
3.4x in the metal and clean shots, with `tools/follow.py --gap 16` on every track; the poly rows by an
edge-pair measurement every 7 px on the chip-2 metal shot to x 7618 (offset 0 to -2 px, width 23, no
step, no break) and views at 1.6x (no pad on any track); two red patches by `tools/textmap.py --acid`
(colour only); the nine rows at x 7600 (the ninth, y 10317, ends on its own pad near (6730,10315);
the eight drawn are the southern eight); each south pad at 4x in two shots; c3's step in three shots;
the lower tracks by `tools/tl5_tracks.py v`; a diagonal poly under c1 and c2 at (5400-5470,13395-13465)
and a pad (5408,14347) beside c0's track (neither touches); the diffusion rows in three shots (chip-2
metal blue 78-87: diffusion).
Findings: none. Could not check: (a) whether the poly L south and east of c3's pad touches the pad
(would change a connection): read afterwards by the tracer in the chip-2 shots, apart (Ambiguity 3);
(b) the diffusion rows and lower-track crossings were read at 1.4x and by text tools, not at 4x;
(c) `cdp3` has no `ports.d` file, so the join at x 7600 rests on the photos and the rows' y.
Nothing changed in the trace.

Round 1: no findings.

**Run 2, piece `ch1`. Round 1: full review** (2026-11-19 14:39 +0100; a fresh Fable 5.2 reviewer agent;
commit 44a0f6d; images in `cache/scratch/busl/review-2/`, 22 used).
Told to suspect: tracks claimed to run through a pad or to end on one, the T at (5800,11880), the near
misses (s3's corners above s2's and s4's pads, the metal that begins south of s4's pad), track identity
through the bends and diagonal steps, s3's pad-to-poly joint and its L beside `cdp3_hw_c3`'s pad, the
three diagonals, s0's poly column under the track x 7511, the staircase steps lying on channel 2's
rows, the rows' identity at x 7600 and row 11922's continuity, the coloured patches.
Checked: every track piece with `tools/tl5_tracks.py` and `tools/follow.py --gap 16` from every pad;
the four through pads (rings symmetric, 15-18 px each side in both chips, metal beyond on both
sides); the T (view and text map: one metal in both chips); every end pad (no metal beyond; s4's pad
has 32 px without metal and open poly before the other metal starts, which has no contact down to
y 12500); the near misses (40, 52 and 30 px apart); s3's L (joined to its pad in both stripped shots,
joined to row 13462, about 12 px clear of `cdp3_hw_c3`'s pad on both sides); the three diagonals
(single, separate, no pads); s0's column (leaves the pad, joins row 13332, ends there, no hole under
the metal); the rows (eight and eight at x 7600 within 3 px of `cdp4`'s, no step; row 11922 continuous
through its pad; the seven array rows to x 4780 and row 12745 without another pad); six contact-hole
candidates from the text scans (none has a ring or pad in the metal shots); the extraction,
`tools/unsure.py`, `tools/padjoin.py` (nothing listed).
Findings, both geometry only, both confirmed:
1. s0's diagonal step was drawn 16 px too far north (y 13900-13943). Tracer's check, the metal test in
   both chips every 10 px (`tools/px.py row Y 5486 5600 6 metal,metal1`): the east track is at
   x 5582-5588 at y 13905, 5564-5576 at 13935, 5540-5552 at 13955; s1's step is as drawn. Redrawn
   y 13916-13959. The two tracks stay 33 px or more apart.
2. Channel 1 also has a metal staircase lying on its rows (x about 6290-6740, y 11878-12138, about
   180 px a step), which the notes named only for channel 2. No pad or ring on any step (reviewer's
   views `ch1w.png`, `ch1e.png`). Now covered by Ambiguity 4.
`tools/t.sh busl sameconn.py 44a0f6d`: `connections identical`.
`.venv/bin/python tools/sameconn.py 44a0f6d`: `connections identical`.
Could not check, or only weakly: the joint of s3's pad to its L is under the pad's metal and rests on
the two stripped shots; the row and staircase crossings were judged at 1.3x in the metal shots and
by text scans, not each at 4x; s0 south of y 15000 was not viewed by the reviewer (the tracer's view
`j6.png`).

Round 1: no findings that change a connection.

**Run 3, piece `lc9`. Round 1: full review** (2026-11-19 16:58 +0100; a fresh Fable 5.2 reviewer agent;
commit 25f8257; images in `cache/scratch/busl/review-3/`, 20 used).
Told to suspect: a swap or bridge in either staircase (read by the tracer at 1.5x; the follower lost
line 4 at its second corner), line 1 beside `mac3`'s pad (5843,12335) and on its poly, the
greenish and coloured patches at the crossings on the lines and on the rows (twelve places named), the
seven rows from x 6430 to x 7550 (a break, an early end, a change of position, a tapped track; row
y 14914 and the last 150 px most), the end pads (a second poly, a metal running on, the two pad columns
assigned to the wrong lines, the track x 6452), lines 2 and 3 at their corners and past line 1's pad
and row, the ring at (6012,12480).
Checked: both staircases in both metal shots at 2.1-2.5x with the trace, the follower on every line
(ten in, ten out, same order, no bridge); line 4 over the diagonal at 5x in four shots (bars of 15 px
at most); line 1 against s4's pad (about 14 px without metal at y 12354-12368 in both chips, text map
and a 5x view; no ring or hole along the overlap to y 12483); the ring (clean shot only, no metal over
it); a scan of its own of both metal shots for widening on either side of every line (none; it finds
three known pads); the four named crossings on the lines by text map (plain crossings); the end pads at
3.2-3.4x in four shots (one metal from the west, one poly east, field north and south, nothing running
on); lines 2 and 3 (plain corners, clear of line 1's pad, bars only over row 14914); the track x 6452
(no pad); the rows to x 7550 (no field colour on any centre line in the clean shot, edges constant, no
pad on any crossing track, uniform under the wide metals; (6846,14914) at 6x in four shots and
(6665,14567): colour only; (7533,14784): a gap ring); the join with `lc3` at y 10400 (same x within
1 px, metal continuous); the extraction.
Findings, neither changes a connection, both confirmed by the tracer:
1. Line 5's name rests on an uncertain item of `lc2`'s: `tools/unsure.py` lists the line `lc2` called w8450 as two
   pieces, the line on `lc2_w8907`'s (trap 17). Tracer: confirmed (`tools/unsure.py`, the box at
   `trace/lc2.txt` lines 385-387). The notes said "no uncertain item on any of the nine nets" and gave
   the port as driven in `lc2`: both now say what they rest on (Inventory, Logic, Ports, Ambiguity 8).
   Nothing drawn changes: the label stays the net's canonical name.
2. The pads of rows 14827 and 14870 are fed from the north (tracks x 6927, x 6885), not "from the
   south" as the notes said. Tracer: confirmed (`tools/tl5_tracks.py v 6915 14850 15000` and
   `v 6872 14885 15000`: no metal south of either pad; `v 6885 14600 14850`: metal with the rows' bars).
   Notes corrected; neither pad is drawn.
Also reported, outside the piece: `tools/follow.py` going north steps from line 9 onto `rcs_e4` at
(6522-6552,9798) and from line 2 onto line 3 at y 9775, both follower artefacts (25 px of bare ground;
ground bright in chip 2 only), and `lc2_w9125`'s metal arrives at y 9798 from a track x 6514 from the
north (Not done; handoff).
The trace is unchanged since the reviewed commit.
`tools/t.sh busl sameconn.py 25f8257`: `connections identical`.
`.venv/bin/python tools/sameconn.py 25f8257`: `connections identical`.
Could not check, or only weakly: anything east of x 7550; the rows at x 6985-7320 seen only in the
chip-2 metal shot at 2.2x (the other shots by text); the plain staircase and foot corners at 2.1-2.5x,
not 4x; of the eight named row patches three were viewed, the rest covered by the scans.

Round 1: no findings that change a connection.

**Run 4, piece `ctl`. Round 1: full review** (2026-11-19 17:39 +0100; a fresh Fable 5.2 reviewer agent;
commit 01aa682; images in `cache/scratch/busl/review-4/`, 33 used).
Told to suspect: the box (7535-7580, 13903-13940) and the metal x 7556 across it (a contact, two metals
or one, whether `cdp4_rst`'s poly reaches it); the four through pads (the right track, running on, the
right row); the nested staircase (read at 2.4x); the near misses (sel2's arm above sel3's pad, the
corner north of `cdp4_rst`'s pad, `bc1_ld_a`'s pad below `mac7`'s, the arms y 13938 and 13982
beside the rows); the staircase step on row y 13809 and the one north of row y 13701; the ten row
stretches (a break, a step, an early end, a tapped track, whether the four lower ones go on past
x 7550); the rows' identity at x 7600; taps on the six tracks; eight coloured stretches and the dot
(7558,13792).
Checked: the box at 4x and 7x in four shots (protected colours in the clean shot up to its north and
south outlines on the track's line, open ground beside; poly colour on both sides of its west outline
in the chip-2 stripped shot; the pad (7467,13897) and the band one poly; no metal between that pad and
the arm y 13938); the staircase at 4.4x in both metal shots (four right-angle steps, order kept, no
bridge; a green patch under sel2 at (6583,13120-13170) in chip 1 only); all eleven pads at 4.2-4.5x in
both chips (ring and bright centre, each on its claimed track; the four through tracks carry on south);
the near misses (ground or bare poly between, and one more: another net's corner (7430,13897) 10-16 px
west of `cdp4_rst`'s south pad); the rows (six at x 7600, matching `cdp4`; all ten stretches
continuous, poly colour in every open gap in chip 2; the four lower rows run on past x 7550); the
crossings on all six tracks (edge bars only); the step on row y 13809 at 5x and the greenish spots (no
ring, pad or widening); the join to `bc1` (the corner (7448,13982), the crossing of row y 14004, one
metal on to y 14636); the extraction and `tools/unsure.py`.
Findings: one, a comment only, confirmed by the tracer:
1. Ambiguity 9 said "Against: nothing" and the inventory "no bright centre in either": there is a
   9 x 10 px spot at (7557,13929) on the track's line inside the box, at ground brightness in chip 1's
   metal shot and greenish in the chip-2 stripped shot. Tracer: confirmed (`tools/px.py pt 7557,13929
   7557,13915 7556,13880 7535,13929 all`: 97/89/51, 140/122/62, 136/154/83, 196/169/118 at the spot;
   the track at (7556,13880) 205/134/59 and 199/159/98). Not a contact by the tests (no ring, dark in
   chip 2, off-centre); recorded in Ambiguity 9 and under the piece. Nothing drawn changes: the stretch
   stays `?M` and the box undrawn.
The trace is unchanged since the reviewed commit.
`tools/t.sh busl sameconn.py 01aa682`: `connections identical`.
`.venv/bin/python tools/sameconn.py 01aa682`: `connections identical`.
Could not check, or only weakly: whether the metal is continuous over the box and what the box is (the
corner gate group settles it); most row crossings by the two-chip metal test and text maps, not each
at 4x; the clean shot's hole test is weak in this field (sure contacts read red minus green from -12
to +61); anything south of y 15000, east of the drawn ends, or `bc1`'s metal beyond y 14060.

Round 1: no findings that change a connection.

**Run 5, piece `d6`. Round 1: full review** (2026-11-19 18:02 +0100; a fresh Fable 5.2 reviewer agent;
commit d9c6e0e; images in `cache/scratch/busl/review-5/`, 15 read).
Told to suspect: a swap or bridge in either staircase (the upper read at 2.3x, the lower at 3.6x, in
the chip-2 metal shot; the follower leaves lines 1, 2 and 4 at their lower arms), the long runs (a
step of one track, a pad, a contact or a break; line 6's detour at y 12835), a track running on
through either end, a second poly on a row-end pad, the rows from the pads to x 7600, each lower track
on the right line of `bc1`'s, the dismissed spots (six named, the crossings of row y 12745, the 20 px
dark stretch north of line 1's contact), the two near misses beside `cdp4_rst`'s pads, the arms lying
on the rows y 13809 and y 13852.
Checked: the six north pads at 4x in the chip-2 metal shot and both stripped shots (each on its own
row's west end, field west and north, no second poly, no metal for 55 px or more north of any in
either chip); the rows to x 7600 (unbroken, onto `cdp3`'s rows at the same y); the upper staircase at
3.6x in both metal shots (six nested right-angle steps over field, order kept; the pad (7554,9450) of
another net 8-10 px of open ground below line 6's arm); the long runs by a scan of its own of all
nineteen vertical segments in both metal shots (no widening to 21 px in both chips, no 14 px without
metal in both, a steady centre per 300 px) and strips at 1.12x in the metal and clean shots (no pad,
no poly under a track); line 6's detour at 4x in three shots with text maps (the track x 7512 from
the north ends on its own pad (7510,12742), no metal at y 12766-12820; open ground at y 12848-12854
between the arm and `cdp4_rst`'s north pad); the lower staircase at 3.2x in both metal shots and arms 3
and 4 at 4x in four shots (order kept; no ring or hole on either arm; open ground at x 7440-7448
between line 5's corner and `cdp4_rst`'s south pad; line 6's arm clear of the box at x 7535); the south
ends (each track on the claimed pad of `bc1`'s, no metal on south; line 1's dark stretch is ring plus
row edge); the seventh track where it crosses `bc1`'s rows (no ring, widening or hole); the dismissed
spots by text map and the y 12745 crossings at 4x; the extraction and `tools/unsure.py` (none of the
six nets listed).
Findings: none. Two comments for the notes, both checked by the tracer and added under the piece
(chip 2's dark notches on the metal at three places; the red stain on pads 1 and 2 in the clean shot).
The trace is unchanged since the reviewed commit.
Could not check, or only weakly: the long runs end to end at 2x or more (they rest on the 1.12x
strips and the two numeric scans); `bc1`'s rows east of the pads and `cdp3`'s rows east of x 7780.

Round 1: no findings.

**Run 6, pieces `sr` and `kb`. Round 1: full review** (2026-11-19 18:29 +0100; a fresh Fable 5.2 reviewer agent;
commit ebde718; images in `cache/scratch/busl/review-6/`, 15 used). The two pieces were reviewed together
(two single wires of the same build, no transistor).
Told to suspect, `sr`: the dark crossing of row y 13744 at (7145,13728-13749) (a contact, a break or a
plain crossing); the start south of `eofw`'s corner pad, the poly crossed at y 8850-8875 and which of
the four diagonals is drawn; the long run x 7209 (a step, a pad, a tap, a break; the two follower
candidates; chip 1's dark stretch); the step y 13680 and the jogs y 14176, 14285, 14588 (two metals
meeting end to end, the track going on south at x 7145, a join to `d6`'s line 1 pad, a contact on the
row under the arm y 14176); two flagged stretches; the crossing of y 15000. `kb`: the south pad's layer,
its contact, the band's join to the pad (the bar at x 7585) and whether it reaches x 7600, anything else
leaving the pad; the north pad (contact, anything west or north, the arm 25 px north, the row's
identity); two flagged places on the track.
Checked, `sr`: the start (one metal from `eofw`'s pad to the diagonal, a narrow neck at x 7470-7476 on
`eofw`'s stretch, the test passing at x 7473 with bars of 16 px or less; a plain crossing of the poly
y 8850-8875, no hole); the diagonal (the south-east one of four, the next one ends on the pad
(7425,8862); both corners plain; 2.9x, chip 2); the long run by a width scan of its own every 2 px in
both chips (12 px wide, centre 7208.5, no widening, step or tap, no break of 25 px), (7207,9579) at
4.5x (plain crossing), (7208,12618) (a spot beside the track), y 9176-9243 (a blob on chip 1 only);
**Ambiguity 13 at 4.4x and 7x: agrees it is a plain crossing** (at x 7148 chip 1 fails for only 14 px,
the edge bar; chip 2's dark patch is 27 px wide, wider than the track, with no bright centre; the clean
shot reads plain protected poly, 6-7 against 0-3 in the hole of the pad (7188,14091); the row is not
widened; no pits in the chip-2 stripped shot; why both chips are dim there stays unexplained); the step
and the three jogs at 4.1-4.4x in both chips (each a corner of one metal, no metal beyond any corner;
none from y 14100 to 14171 between line 1's pad and the corner (7187,14176); none at x 7145 from
y 14186 to 14390; no contact on the arm y 14176 or where the other arms pass rows); the two flagged
stretches (an edge bar and marks, no holes); the port (plain metal across y 15000, text map
y 14930-15075). `kb`: the north pad (a real contact: ring and bright centre in both chips, a pit in
the chip-2 stripped shot; 30 px without metal and open ground between it and line 6's arm; nothing west
or north; the row continuous into `cdp3`'s); the track (no widening; (7554,10070) a plain crossing;
y 10897-10916 dark in chip 2 only, over field); the south end (the pad diffusion: flat tan 195/166/124
with a contact speck, where the north pad is salmon; a real contact; the band one diffusion with the
pad: in the gap redder than field by 25-33 in both chip-2 shots at x 7584 and 7589, the bar at x 7585
in the clean shot only; nothing leaves north, south or west); the extraction and `tools/unsure.py`
(nothing listed for the two nets).
Findings: one, geometry only, confirmed by the tracer:
1. `kb`'s band at the port: drawn `D 7575,11100:7600,11127`; the band's north edge rises under the
   rail's west edge, so at x 7600 it is about y 11092-11126. Tracer's check (`tools/px.py col 7603 11078
   11136 3 acid1b,metal` and `col 7596 ...`): tan 195-203/149-175/112-140 from y 11096 to 11123, the edge
   lines centred on y 11088 and 11129 at x 7603 and on 11090 and 11128 at x 7596. Redrawn
   `D 7575,11095:7600,11127`; the port is y 11092-11127. Same net, same layer, same side.
`tools/t.sh busl sameconn.py ebde718`: `connections identical`.
`.venv/bin/python tools/sameconn.py ebde718`: `connections identical`.
Could not check, or only weakly: anything south of y 15075; under the rail east of x 7600 (no ring or
speck seen on the band as far as x 7650, not read); the far ends of row y 13744; the long run by view
apart from its ends and y 9545-9645 (text tools only).

Round 1: no findings that change a connection.

**Run 7, pieces `n2`, `x68`, `x69`. Round 1: full review** (2026-11-19 22:56 +0100; a fresh Fable 5.2 reviewer agent;
commit 85f1dfb; images in `cache/scratch/busl/review-7/`, 18 used). Told to suspect: the nest of
corners (each south run onto the right north run, no two Ls touching); a pad, contact or tap missed
along 4,600 px of each line, with the list of greenish crossings; the twenty places where one chip
shows no metal for 20-38 px; `x69`'s arm on the poly row y 13375; the two edges (that `n2` meets
`eof`'s metals and not a neighbour's, and no step of one pitch in between); pads of neighbouring nets
close to the tracks.
Checked: the nest at 4.4x in both metal shots and by `tools/textmap.py 6654 13140 6930 13402 3` (six
separate Ls, arms ending flush, 25-30 px of bare ground or open poly between neighbours in both chips);
`x69`'s arm at 6x in the metal shots and at 7x in both stripped shots against a real pad (a plain bar, no
hole, no ringed box: no contact); the arm's east end against the track x 6949 (`tools/follow.py 6841
15040 N --gap 16` runs on to x 6949: guide trap 30, the 28 px between are open poly, chip 1 red
123-145 against metal over 200); `tools/tl5_tracks.py` on all nine segments (longest stretch dark in
both chips 16 px) and a text map of each of the twenty one-chip stretches (row crossings dim in one
chip, or a speck); its own two-chip scans of the gaps beside the three lines over the full length, with
the arms as controls (no metal in any gap: no tap, no step), and 1x strips (rings only on the known
neighbour pads); the neighbour pads (6732,12226), (6732,12485), (6731,12788), (6666,13961),
(6884,14869): each at least 12 px of non-metal from the tracks; both edges at 5x (straight through
y 15000 and y 10400, coinciding with `eof`'s metals at x 6711 and x 6775); the extraction (2,379 nets,
0 errors, 0 warnings, `rcs_e3` = NOT `bd1_n2`) and `tools/unsure.py` (the join's labels on one piece).
Findings: two, both wording only (no geometry changed), both confirmed by the tracer:
1. "Greenish under every track" (the trace comment and three places in these notes) is wrong: the
   colour goes by crossing, not by row (row y 13417 is green only under x 6841 and salmon under x 6668
   and x 6711; rows y 14089 and 14910 green only under x 6841; row y 13590 under x 6711 and x 6841).
   Tracer's check: `tools/px.py pt 6668,13417 6711,13417 6841,13417 6711,14089 6841,14089 acid1b` gives
   221/166/113, 222/167/120, 126/158/99, 183/111/74, 142/161/102. The no-contact reading stands on the
   other grounds (no ring and no pad in either metal shot; the patch is the whole protected width; `n2`
   is greenish over both `rsel14_buf`'s and `rsel15_buf`'s rows). Reworded in the trace comment, the
   Inventory and Not done.
2. The trace comment said "the third of the five nested Ls" and listed six. Reworded.
`tools/t.sh busl sameconn.py 85f1dfb`: `connections identical`.
`.venv/bin/python tools/sameconn.py 85f1dfb`: `connections identical`.
Could not check, or only weakly: not every one of the roughly 300 crossings at 4x (about 30 at 4x or
more, the rest by text scans and the 1x strips); the chip-2 stripped shot under the tracks shows only
fringes and was not used for contacts on the runs; anything beyond the two edges.

Round 1: no findings that change a connection.

**Run 8, pieces `r12`, `r13`. Round 1: full review** (2026-11-20 14:06 +0100; a fresh Fable 5.2 reviewer agent;
commit 420283d; images in `cache/scratch/busl/review-8/`, 12 used). Told to suspect: the dim crossing
(6452,13372-13389) (a contact or a break?); the two nests of corners (each L onto the right upper
run, no step of a track); the arm y 12097 on `mac5`'s poly row; the two taps (this track onto
this row, the metal on through the pad, a second poly on a pad); the rows' east ends (the step of
row y 13852, a swap with the rows y 13701 and y 13809); the rows' layer and any second pad on them;
the upper runs to y 10400 and the join onto `regs`' metals; the ten dim stretches of the scan.
Checked: the crossing at 6x in four shots, by colour profiles and a per-pixel class map (both chips
orange across the track for about 10 px: chip 2 133-150/81-96/31-38, chip 1 114-137/51-68/26-37; no
ring, no pad, the row 20 px as elsewhere, no hole in the clean shot, 216/165/112 as under x 6494; the
track's two edge lines unbroken through the patch in both chips, no end line across; the same reddish
patch occurs in one chip alone on unbroken crossings, chip 1 at (6452,14304), chip 2 at (6494,13616)
and (7055,13852); the chip-2 stripped shot is no evidence there, it reads red minus green 67 at
(6452,14304) where chip 2's metal is whole); the taps at 4.6x and by text maps with the stripped shot
(ring, bright centre and hole on each, the metal on both ways through each pad, neighbouring tracks
13-18 px clear, field north, south and west of both pads); both nests at 4.5x (order kept, no stub
beyond a corner; the arms y 12984, 13028, 12141 over field); the arm y 12097 (no pad, ring or hole; a
pale patch in the stripped shot at (6564,12097) is fringes, 7x); the rows in every gap between tracks
(chip-2 blue 46-65, chip-1 green 67-96, against 82-90 and 109-129 on a field control at y 13782:
poly, unbroken, straight, no other pad; the L of another net that lies on row y 13852 at x 7312-7388,
piece `d6`'s line 4, has no contact, 5.6x); the east ends by views and profiles (row y 13852 ends at
x 7548 and steps south through open poly at x 7530-7546, y 13845-13881, onto the row y 13873, which
starts at x 7528; row y 13744 runs into `cdp4`'s block; field between each and the rows y 13701 and
y 13809: no swap); the long runs by the two-chip test and the follower from both ends (one metal
each, no ring besides the taps; each listed dim stretch a one-chip blemish or a row edge; the clean
shot's green patch at (6494,14787) is damage to chip 1's row there); the north join at 4.6x (the same
tracks as `regs`' metals); the full extraction (0 errors, `cdp4_rst` = NOR of the six selects).
Findings: none.
Could not check, or only weakly: continuity at (6452,13372-13389) rests on the edge lines (Ambiguity
15 stays); that `cdp4`'s block (7550-7578, 13732-13770) is poly (golden-brown 173/128/56 in the clean
shot under the track x 7556: `cdp4`'s reading; only that nothing field-coloured separates the row, the
block and the gate row); the south join at y 15000 by tools only; not each of the roughly 100
crossings singly (the metal test and the clean-shot scan cover them).

Round 1: no findings.

**Run 9, pieces `e6`, `p2`. Round 1: full review** (2026-11-20 14:38 +0100; a fresh Fable 5.2 reviewer agent;
commit ea21812; images in `cache/scratch/busl/review-9/`, 20 used). Told to suspect: the order of the
six lines through the diagonals and the nest (the two western diagonals rested on a 1.5x overlay); the
knot at x 5440-5560 (the pad (5473,10707) joined only to the row y 10750; the metal x 5474 on
`rst_n`'s column and over `eof_w16213`'s row at the dark spot (5476,10643); the arm y 10752 one metal
with x 5518 and without contact to the row under it); the pad (5102,10750) against the fifth line's
corner; the two diagonal polys (swapped, touching, a second poly on a pad, the rows' layer, under the
VCC metal); the track x 4909 over the row y 10706; the south end (the track's end on the pad, the row
y 15088 to x 5700, the jog lying on it, the dark gap at x 5511-5526); taps along the eight tracks with
the scan's list; two metals end to end on one track.
Checked: the six lines by `tools/tl5_tracks.py h` cuts at y 10400, 10450, 10500 and `tools/follow.py`
(four run unbroken from `lc3`'s pads to beyond y 15000), the two western diagonals at 4x in both metal
shots ((5655,10400) becomes x 5518, (5588,10400) becomes x 5474; no pad, ring or hole where they cross
the polys); the knot at 4x or more in four shots and by text map (the pad joins in poly only to the
row y 10750, pink field between it and the row y 10641; no ring, widening or hole on the metal x 5474
over `rst_n`'s column or at (5476,10643), where the chip-2 dark spot is in no other shot; the line at
x 5488 is the row's end edge); the arm (one metal; the dim stretch x 5158-5181 is chip 2 only, 7 px
dark in both; no pad or hole); the west end (open poly, orange in both metal shots, between the pad
(5102,10750) and the corner at x 5148; the follower from the track x 5105 stops on the pad); the two
diagonals (two polys with 40 px of field between, each column on the row claimed; both rows poly and
continuous to their pads, edge lines unbroken under VCC in both metal shots; no second poly on either
pad); (4909,10706) (no pad, ring or widening in either metal shot, no pits in chip 2); the south end
(the track ends on the pad (4909,15087), bare ground beyond; the row y 15088 one poly to `bl0`'s pad;
the gap x 5511-5526 orange open poly in both metal shots like its neighbours; the jog without hole or
pad: the wire `bl0` called w15088 = `rst_n` holds); the eight tracks by its own flank scans (no gap in both chips over
15 px, no ring or branch on any; the scans find the four end pads and the corners); the diffusion-row
crossings (alike, without pads).
Findings: none.
Could not check, or on weaker evidence: the row y 10750 lies under the arm for its whole length, so
its continuity rests on the two stripped shots (chip 1's clean shot is patchy dark red at x 5240-5360);
on `rst_n`'s row under VCC at x 4948-4978 chip 1's clean shot is green with a dark wedge in chip 1's
metal shot, read as a blemish of chip 1 because chip 2 is whole there; at (4909,10706) the clean shot's
patch is as green as a real hole, and "no contact" rests on the absence of a pad; south of y 15000
only the track x 4909 was read; `lc3` north of y 10400 not re-read.

Round 1: no findings.

**Run 10, pieces `fb`, `fa`. Round 1: full review** (2026-11-20 15:44 to 16:01 +0100; a fresh Fable 5.2
reviewer agent; commit faf7c54; images in `cache/scratch/busl/review-10/`, 12 used). Told to suspect:
the diagonal bundle (each drawn diagonal on the right track and the right pad; corners placed from
cuts every 20 px); the two arms lying on `mac5`'s and `mac4`'s rows (a contact; the
nested corners; the vivid red row under `fb`'s arm); the poly columns under the crossing metals
(poly, continuous, one per pad pair, a contact from a crossing metal, a second poly or metal on a
pad); the crossing (6885,13835-13851) on `rsel12_buf`'s row; the three pads without a green hole and
whether a foot row goes on west of its pad; the foot rows from x 6950 to x 7550 (the wide metal,
`bc1_ld_a`'s metal at x 7338, a dozen tracks); taps on the six long runs; the end pads (the metal
running on north, the row leaving west only).
Checked: the extraction (2,455 nets, 4,579 transistors, 0 errors, 0 warnings); the eight pads at
3.6-4x (ring and bright centre in both metal shots, a hole or pitted box in a stripped shot, field on
every other side; neither foot row goes west of its pad: clean shot green, chip-2 blue 73-81 against
56 for poly; both end metals stop at their pads, the rows leave west only, row y 7171 clears `fb`'s
end pad by about 13 px of field); the arms at 5x in four shots (corners as drawn, bare ground at every
other corner position in both chips, no ring or widening; under `fb`'s arm the row is olive at
x 6886-6914 and vivid red at x 6930-6954 in the clean shot, both metal shots fully bright: colour
only); the diagonals at 4x in both chips (each one continuous line onto the pad drawn; chip-1 cuts
every 20 px keep x + y at 15988 and 16054, no step); the columns (poly, continuous, straight: blue
46-65 in chip 2 along both; no ring where the metals cross; a dim blotch on chip 1 at (7166,8756) on
the crossing metal, chip 2 bright and the clean shot uniform cream at 5.5x: dirt); the crossing
(6885,13835-13851) (an edge bar and a chip-2 speck, no pad or widening, the neighbouring tracks alike
on that row); the long runs by its own two-chip scans (no stretch of 20 px without metal, no metal
wider than 16 px, no ring; the ring test finds the known pads in chip 2; the eight greenish row
crossings plain); the foot rows (poly in every open stretch, straight, no pad, no branch by cuts at
y 14806, 14848, 14892, no contact from any crossing metal, `bc1_ld_a`'s at x 7338 among them).
Findings: none in the trace. Three remarks on the notes' wording, each checked and the notes
corrected (no geometry changed): (1) the wide metal over row y 14870 ends at x 7513, not at the
region's edge, and has a limb x 7469-7513 north that also crosses row y 14827, without contact onto
either row (confirmed: `tools/sel_cut.py h 14848 7350 7570` gives 7463-7514, `h 14800` and `h 14760`
7468-7515); (2) the columns pass under one metal of `eofw` (y 8662-8680) and one staircase metal that
no package draws (y 8704-8722 west of x 7135, a leg x 7140-7152, y 8748-8765 east), not under two of
`eofw`'s (confirmed: `tools/sel_cut.py v 7100`, `v 7146`, `v 7180 8640 8790`; `eofw` draws one metal
there); (3) a grey band in the clean shot under the limb between the two rows (x 7484-7504), read as
field. The two undrawn metals are in Not done.
Could not check: the rows beyond x 7550 and west of x 7060; where the two undrawn metals go; most row
crossings were checked by text maps and scans, not by image; the grey band of remark (3) has no
control under another wide metal.

Round 1: no findings.

**Run 11, pieces `fc`, `fd`, `fe`. Round 1: full review** (2026-11-20 17:28 to 17:44 +0100; a fresh
Fable 5.2 reviewer agent; commit da3e566; images in `cache/scratch/busl/review-11/`, 28 used). Told to
suspect: the dim crossing of `fe`'s track over `rsel13_buf`'s row at (7058,13727-13761) (a contact or a
break); the follower's contact candidates at (7014,13810), (7058,13810), (6971,13702); track identity
at the three arms, at the foot jogs (which track reaches which pad; the track x 7014 against
`rcs_e4`'s pad (7012,14522); the fourth net's pad (7057,14480)) and in the diagonal bundle; the three
pads at the heads of the diagonals and the poly hops north of them, against the neighbouring net of
the pad (7317,8623); `rcs_mv`'s poly column (one poly, no contact from the metals over it, the join to
`tl6`'s poly); the join to `tc2`'s metal, the jog at y 7279 and the corners (7511,7453), (7360,7453);
the `?P` under the rail and the gap left to `cdp3`'s `?P`; a pad or tap along any long run.
Checked: the extraction (2,455 nets, 4,579 transistors, 0 errors); (7058,13744) against the row's
real tap (6495,13744) and the track x 7014 (no pad, ring or hole; the track's edge lines run through
at x 7046 and x 7068 in both chips and the centre is metal-hued; the same dim centre is at
(7058,13852) on `rsel12_buf`'s row, and one wire cannot be on both selects: a plain crossing); the
candidates and (6971,14390), (7036,9805-9826) (bright metal in at least one chip, no ring); the arms
(each upper track joins the lower track drawn); the foot (the track x 7014 ends at its jog, bare
ground down to the pad (7012,14522); 10 px of open ground between the jog y 14438 and the pad
(7057,14480); field between the pads on both row lines; gaps between `fd` and `fe` on the tracks
x 7058 and x 7100); the diagonals (two-chip cuts: x + y stays at 16116, 16182, 16247, ground
between); the heads (three contacts, both poly columns continuous, no contact from the two metals
over them, field between the pad (7357,8667) and the neighbouring net's poly); `rcs_mv`'s column (one
poly from `tl6`'s to the pad, ten metals, no contact; the pad (6189,6956) beside it separate); the
join to `tc2`, the jog y 7279 (a 5 px dim line in chip 2; chip 1 and the clean shot continuous), the
plain corners; the row y 8863 (no end line crosses the band under the rail in both chips, no contact
from the rail: the `?P` is right); the pad (7835,8862) (its metal goes north, none at x 7835 for
y 8900-9160: Ambiguity 18 and the gap are right); the long runs by its own width and ring scans,
validated on four known pads (no break of 20 px in both chips, no ring, no side arm).
Findings: none in the trace's geometry. Three remarks on wording, each checked and corrected:
(1) the trace's comment said `rcs_mv`'s column passes under eight metals; there are ten, as these
notes say (comment corrected in two places); (2) the poly under the corner (7360,7453) does not end
there but turns west as a row y 7468-7490 (confirmed on `review-11/h3_corner7360.png`: one cream band
from the column to at least x 7285 in the clean shot; the Inventory reworded; no contact either
way); (3) the foot jogs y 14267 and y 14308 lie on poly rows for their full 44 px, which the notes
did not say (confirmed, and the other two jogs do as well: `tools/busl_rowy.py 7166 14240 14460`
gives rows at y 14264, 14307, 14394, 14437; no hole and no stretch without metal on any of the four:
Inventory and Ambiguity 19). Only comment lines of the trace changed: `tools/t.sh busl sameconn.py
da3e566` ends `connections identical`, and `.venv/bin/python tools/sameconn.py da3e566` ends
`connections identical`.
Could not check: the poly rows crossed by the runs x 7208, 7360, 7511, 7533 and by the tracks x 7036,
7078, 7122 (y 9150-13480) one by one (text scans, four spot maps and two survey images); whether the
row y 8863 is broken exactly under the rail's edge line at x 7550; anything south of y 15000 or east
of x 7550 on the foot rows.

Round 1: no findings.

**Run 12, pieces `ga`, `gb`, `gc`. Round 1: full review** (2026-11-20 20:19 to 20:32 +0100; a fresh
Fable 5.2 reviewer agent; commit dc7a63f; images in `cache/scratch/busl/review-12/`, 27 used). Told to
suspect: the three staircases and the steps north of the poly columns (a line on the wrong track or
two lines swapped; `tools/follow.py` had misread the staircase y 11923-12054); the diagonals' pads and
tracks against their neighbours (`rcs_e4`, line 14, `bd1_n2`); each of the thirteen pads as a contact
(the four foot pads were accepted without a clear green hole); the three poly columns (one poly each,
no contact from a crossing metal); whether `lc1_w7780`'s row ends on the pad (6819,7780) apart from
the poly east of x 6870 on the same line, and whether the track x 6861 touches that pad (trap 16);
the row y 14480 (broken between the pads (7057,14480) and (7143,14481), continuous west of them
through the residue-coloured stretch; row y 14437 likewise); the track position x 7057/7058 between
this wire's jog y 14588 and `rcs_e4`'s arm y 14632; the dim crossings (6905,7872-7889),
(6602,10345-10360), (6343,12138-12186); the south end pad and its poly L.
Checked: the three staircases at 3.5-4x in both metal shots (each four plain nested Ls inside
`rcs_e4`'s, line 11 westmost throughout; the staircase the follower failed on also by cuts down every
track and along every arm with `tools/busl_both.py`; line 12's corner at (6386,11985) is dim in chip 2
only, chip 1 bright and the clean shot's protected strip unbroken); the steps north of the columns
and the diagonals (cuts at 13 heights: x + y = 15467 / 15534 / 15598 go to the pads and tracks
claimed, bare ground between each pad's ring and the neighbouring metal by `tools/textmap.py`); all
thirteen pads (ring and bright centre in both metal shots, a pitted box in the chip-2 stripped shot,
the four foot pads at 4.5x in four shots; field beyond each pad on the sides with no drawn poly); the
three poly columns (one poly each from pad to pad, only edge bars and no hole under the staircase
metals); the row y 7780 (one poly under eight tracks, ending on the pad; east of the pad open field,
then pink under the track x 6861, and `eof`'s poly starts at about x 6878; the track x 6861 is apart
from the pad's ring by ground and its own edge line in both chips); the row y 14480 (continuous from
(6364,14482) to (7057,14480): chip 1's metal shot shows orange poly in every gap of the residue
stretch and the open stretch x 6988-7040 is poly in three shots; field between (7057,14480) and
(7143,14481)); the rows y 14437 and y 14393 to x 7550 (no pad; the two jogs lying on them and the
wide metal x 7483-7535 show no ring or hole); the track position x 7057 at y 14597-14624 (no metal in
either chip, only the open orange poly of the row y 14610); the three dim crossings (4.2x, four
shots: plain); the south end (the metal ends on the pad (7100,15175), the poly L runs to the row
y 15218; a pad (7100,15262) below it is separate, ground between); every metal segment
(`tools/tl5_tracks.py`: no stretch of 20 px or more without metal in both chips; the clean shot's
lows on the tracks are greenish rows without rings); the full extraction (0 errors, no new
transistor), `tools/unsure.py` and `tools/padjoin.py` (nothing for these nets).
Findings: none.
Could not check: the stubs beyond their drawn ends (the rows y 7258 and y 7300 west, the rows y 14437
and y 14393 east of x 7550, the row y 15218 east of x 7170); `lc1`'s part of the row y 7780 west of
x 6440; the long straight runs between the staircases at 4x (read by the scans and by strip views at
1.4-2.1x in the chip-2 metal shot); the crossings of the northern runs over the rows between y 7370
and y 8060 one by one, other than (6905,7880).

Round 1: no findings.

**Run 13, piece `gd`. Round 1: full review** (2026-11-20 21:05 to 21:20 +0100; a fresh Fable 5.2
reviewer agent; commit 6fe819f; images in `cache/scratch/busl/review-13/`, 17 used). Told to suspect:
the three staircases (arms y 10015, 12054, 12943) and the diagonal y 8756-8928 (a line on the wrong
track or two lines swapped among lines 13, 14, `rsel12_buf`, `bd1_n2`; `tools/follow.py` misreads the
staircase y 11923-12054); the north arm's corner (6732,10015) above `regs`' pad (6730,10055) (trap
33); the upper arm on `mac4`'s row; the track x 6408 over the row y 13375 (dim in chip 2);
the poly column x 6904 with the two legs beside it; the corner (6948,7043) and the arm y 8406 onto the
pad (6903,8408); the pad (6188,7042) and what leaves it; the row y 7041 (one poly, no pad, which
diagonal and which column it joins); the join to `tl5` at y 6350 and the nine metals over the column;
the foot pad (accepted with a pale centre), the field west of it and the row to x 7550.
Checked: the upper staircase (the follower overruns the arm y 12054 to x 6688; the 25 px between
x 6654 and x 6682 are open poly in both chips, so the arm ends at x 6653, and its west end is apart
from the track x 6430); the nest order at all three staircases and on the diagonal (`tools/busl_both.py`:
x + y = 15656-15664 at six heights, neighbours 15598 and 15727); the corner (6732,10015) over the pad
(6730,10055) (9 px of bare ground between in both chips, open-ground green in the clean shot across
x 6702-6750); the crossing (6408,13357-13377) (chip 2 only; chip 1 a normal crossing, the same as the
control at x 6366; no hole, the row not widened); the column x 6904 (poly from pad to pad, the two
legs beside it, line 13's corner above the pad (6903,8408) apart by bare ground); the corner
(6948,7043) (a plain L; the track bends onto the pad (6903,8408), not (6988,8427)); the four pads
(ring and bright centre in both chips; nothing else leaves any); the rows y 7041 and y 14350
(continuous, no pad, also under the wide metal x 7490-7535; field west of the foot pad); the north end
(the diagonal x - y = -1440 continuous, the south-west of three; no pad on the column x 5367 under
the nine metals; one poly with `tl5`'s across y 6350); the extraction and both ports. Zoom 4x and more
at the junctions (`r01` .. `r17`), text tools elsewhere.
Findings, all three geometry or comment only (none changes a connection):
1. The metal y 7043 at x 6263-6470 passes over five vertical polys (centres x 6280, 6323, 6366, 6409,
   6453), not ten: the ten are their edge lines. No ring, hole or widening on any. **Confirmed**
   (`tools/tl5_tracks.py rows row 6240 6490 3 7036 7043 7050`: five runs of poly); the trace's comment
   and the notes corrected. Comment only.
2. The mark under the arm y 12054 is a patch of about 24 x 10 px at (6497-6520, 12044-12054), also in
   the chip-2 stripped shot, not a 10 px speck in the clean shot only. Not a contact (both metal shots
   bright along the centre line, no ring; the row's north edge line unbroken). **Confirmed**
   (`tools/textmap.py 6484 12036 6532 12066 3 --acid`); the notes corrected, and it is listed in
   Ambiguity 21. Comment only.
3. The metal y 8625 over the column x 6904: chip 1's metal dim and orange for 32 px with a greenish
   patch in the chip-2 stripped shot, not in the notes; chip 2's metal plain, no ring, the column not
   widened: no contact. **Confirmed** (`tools/textmap.py 6880 8606 6931 8645 3 --acid`); written into
   the piece's notes and Ambiguity 21. Comment only.
The proof that the fixes change no connection (the trace file changed in one comment line):
`tools/t.sh busl sameconn.py 6fe819f`: `connections identical`;
`.venv/bin/python tools/sameconn.py 6fe819f`: `connections identical`.
Could not check: the roughly 40 track crossings of the two rows one by one at 4x (tested by text);
the long tracks x 6646, 6473, 6408 and 6948 between their ends (the two-chip text test only); the row
east of x 7550; and the poly under metal rests mostly on chip 1's clean shot.

Round 1: no findings that change a connection.

**Run 14, pieces `a6` and `xn`. Round 1: full review** (2026-11-21 00:16 to 00:32 +0100; a fresh Fable 5.2
reviewer agent, both pieces in one round; commit d56835e; images in `cache/scratch/busl/review-14/`, 20
used). Told to suspect, for `a6`: a row that is two polys end to end, or that carries a pad or tap from
one of the crossing tracks (read by the new text tool `tools/busl_roww.py` and on views at 1.65x and
2.4x; only three crossings looked at above 3x); the join of each row to `bc1`'s line at x 7000 (`bc1`
draws its lines 2-4 px further north); which pad each L ends on and the nest order; the corner of line 1
at (5497,14441) against `mac7`'s arm y 14398 on the same track position (trap 33); pads 1-4,
where the metal arrives from the west (a poly leaving west under the arm; anything else leaving a pad);
the dark speck on chip 2's metal at (5514-5524, 14433-14442); the continuity of each metal across
y 15000 onto `bl0`'s. For `xn`: whether the row y 7388 east of x 6450 is the same poly as `lc1`'s and
continuous to the pad (7076,7388); whether the lower pad (7077,8755) is a contact (vivid red centre in
the clean shot, no green hole); whether the poly column touches either crossing metal or the leg beside
it (the greenish patch at (7078-7090, 8704-8712)); whether the diagonal is the right one of three and
lands on the track x 6906; the metal x 7078 over the rows at y 7544-7558 and y 7633-7664; the crossings
of the track x 6906 with the rows y 9798 and y 10055; whether anything else leaves the pads (7076,7388)
and (7077,8495).
Checked, `a6`: the six rows from pad to x 7010 (`tools/busl_roww.py` and the reviewer's own edge-line
scan every 2 px in four shots; metal at 3x and the clean shot at 3x and 2.6x: continuous poly, 22 px, no
widening, no break; open stretches orange poly, chip-2 blue 55-57); no tap (`tools/tl5_tracks.py v`
along all twenty-nine tracks: only the 8-13 px edge bars at every row; the clean shot's lows, strongest
at (6841,14089) and (6711,14220), are row colour: no ring in either metal shot and no pad on text maps);
the join to `bc1` (the same rows run straight through x 6950-7100); the jog of piece `fd` on row 6 at
(7014-7058, 14308) (no contact: chip 1's darkness there is a stain, chip 2 bright, no hole); the six pads
at 4x (ring and bright centre in both metal shots, a box in both stripped shots; pad 2 has no green hole
in the clean shot but is pitted in chip 2; only the row and one metal leave each; field under the arms);
the nest order and corners (every segment continuous in both chips; 73-90 px of bare ground between the
two Ls that share a track position); line 1 against `mac7` (apart: bare ground at y 14404-14433
in both chips); the specks (5519,14438) and a second at (5712,14437) (chip-2 dirt; chip 1 bright, the
clean shot pink); the metals across y 15000 to `bl0`'s corners; the extraction. `xn`: the row y 7388 (one
poly from x 6300 to the pad, under twelve tracks, no pad or hole; field east of the pad); the pad
(7076,7388) at 4x (a contact; nothing else leaves; 14 px of open ground to the track x 7120); the metal
x 7078 (continuous over eight rows; the dim stretches at y 7544-7558, 7633-7664 and 8030-8039 are plain
crossings); the pads (7077,8495) and (7077,8755) at 3.8x (both contacts; the lower has ring and centre
in both chips and a pitted box in chip 2, and its metal joins the ring with no bare ground); the poly
column (continuous; no ring, widening or hole under either crossing metal; the greenish patch is fringe;
`ck_out`'s leg lies on field; `trunks`' pad at (7035,8538) is 6-9 px of ground away); the diagonal (the
middle of three, x + y = 15922-15924 on eight cuts, landing on x 6906; followed both ways); the track
x 6906 to y 10460 (the crossings at y 9798 and y 10055 at 5x: no ring, no pad).
Findings: none. Nothing was changed after the review.
Could not check: the chip-2 stripped shot is fringed under the track fields, so "no tap" rests on both
metal shots and the clean shot; `a6`'s crossings were viewed at 3x and measured, not each at 4x; `lc1`'s
row west of x 6300, `bc1`'s lines east of x 7100 and `bl0`'s tracks south of y 15330 were not re-read.

Round 1: no findings.

**Run 15, piece `xm` and the four Ls `ca`, `cb`, `cc`, `cd`. Round 1: full review** (2026-11-21 01:10 to
01:18 +0100; a fresh Fable 5.2 reviewer agent; the two groups in one round: one wire, and four wires of
one build; commit 3fa665c; images in `cache/scratch/busl/review-15/`, 15 used). Told to suspect, for
`ca`-`cd`: the pairing of columns and rows at the four corners under the metal arms, whether each corner
is one poly and whether each row stops short of the next column west; whether the rows under `eof`'s
arms are poly along the whole overlap and unbroken (the two pale patches of the chip-2 stripped shot,
the bar at (6418-6426, 7302)) and whether any arm has a contact onto its row; the columns under the
sixteen metals (a step of one track, a contact; chip 2's mottled metal at (6315-6335, 6996-7005) and
(6358-6373, 6953-6962)); the joins to `tl6`'s and `tc2`'s poly ends at y 6350 / 6400 and the order of
the columns there. For `xm`: whether the end pad is a contact and whether anything else leaves it; the
crossings of the tracks x 6472 (dim), x 6514 (vivid red in the clean shot), x 6558 (greenish); the red
spot of chip 1's metal shot at (6819,10056). Asked to read every crossing at 4x or more in a metal shot
and the clean shot, not by measurement alone.
Checked, `xm` (crossings at 5x in four shots, the pad at 4x): the pad (6817,9991) is a contact with ring
and bright centre in both chips; bare ground north and east of it and field under the track south of it,
so the poly ends there; the row y 9990 is continuous orange poly from x 6435 to the pad; all six
crossings are plain (x 6472 is mottled differently in the two chips, no ring); the two staircase arms
lie beside the row, not on it; the track x 6819 is continuous to y 10400. `ca`-`cd`: the corners at 4x
in four shots and by text map: four nested Ls, each corner one salmon poly with no edge line, pink field
between each row's west end and the next column, and in both metal shots one edge bar, not two, where
each arm meets its own column; no column runs on south of its row; the pairing is as drawn. The arms at
4x: constant width, no ring or hole, the rows unbroken beneath. The rows east to the four end pads at 4x
and with `tools/busl_roww.py`: plain crossings, no pad or break. The columns at 4x in the chip-2 metal
shot and the clean shot (three strips, y 6330-7200): straight, the same edge positions under all sixteen
metals in both chips, no ring or hole, poly in the open gaps (chip-2 blue 46-61 against 73-88 for
field); the two mottled spots are chip 2 only. The north ends at 4x: each column runs straight from its
pad, (6275,6152), (6318,6110), (6360,6152), (6404,6107), in the same order, under the ground metal. The
full extraction: 2,450 nets, 4,594 transistors, 0 errors, 0 warnings.
Findings: none. Two remarks that change nothing in the trace: (1) a second dark bar across an arm,
(6494-6503, 7165-7180) on the arm y 7173 (chip 2 dark, chip 1 dim, no ring, the clean shot unbroken):
checked here with `tools/px.py` and `tools/textmap.py` and written into the piece's notes; (2) at
(6819,10056) chip 1's metal is poly-coloured (139/48/49) across the track's full width, a defect of chip
1's metal, with chip 2 plain metal and no ring; the greenish patch there in the chip-2 stripped shot is
also at the crossings of x 6733 and x 6775 with the same row and means nothing. Nothing in
`trace/busl.txt` was changed after the review.
Could not check: chip 1's metal shot by eye at the 64 column crossings and along the rows at
x 6640-6905 (those rest on the text tools, which test both chips); the chip-2 stripped shot at the
corners reads poly-coloured everywhere there, so the field between the Ls rests on the clean shot and on
the metal shots' edge bars; `lc3`'s row west of x 6435 and the far ends of the neighbours' nets were not
re-read.

Round 1: no findings.

**Run 16, pieces `va`, `vc`, `vb`, `ha`, `hb`, `hc`. Round 1: full review** (2026-11-21 01:53 to 02:10 +0100; a fresh
Fable 5.2 reviewer agent, round 16 of the package; commit bae0bb5; 28 images in
`cache/scratch/busl/review-16/`).
Told to suspect: for `va`, the bar across the metal at y 10645-10653 where the wide metal leaves the band
(a gap, or the edge of the row y 10663 underneath), the band's two ends, and a contact onto any of the
nineteen rows under the wide metal; for `vb`, whether the wide metal is separate from `bc1`'s RL2 (VCC) at
y 14898-14935, whether the plate is one metal with `cdp4`'s rail, the step at y 14680-14722, the second
plate and its limb, a contact onto a foot row; for `ha`, that the diagonal leaving the column x 5454 is
the one that lands on the row y 6954, pads on the column, the eight crossings of the row, the six row
crossings on the track x 7034 (two of the rows are drawn by no package), the end on `bw`'s pad and the
corner (7034,6957); for `hb`, the metal's continuity to `cdp2`'s pad and between x 6470 and x 7290, and
the end pad; for `hc`, the pad (6189,6716) against the poly column 17 px east of it, the corner, the east
pad, and whether the two metals touch each other or a neighbour; and two claims of absence (no poly row
under `lc3`'s thin metal at y 10545-10568; nothing but the track at (6021-6057, 10704-10727)).
Checked: `va`: the junction at 4x in four shots and by a column profile: the bar is 8 px wide in both
chips, as wide as the row-edge bars at y 10675 and y 10694, and sits on the north edge of the row
y 10663: one metal; both band ends continuous, the two diagonals across the east corner the edges of one
poly underneath (4.5x); every dark stretch along x 4966, 4986 and 5006 a row-edge pair or a blemish that
differs between the chips; bare ground at x 4802-4926. `vc`: the outline as drawn, nothing under it.
`vb`: the plate one metal with `cdp4`'s rail (its dark lines are the outlines of the poly and diffusion
beneath; the strip y 14066-14072 unbroken); separate from RL2 at 3.5x in four shots (the open poly row
y 14904-14924 lies between, and RL2's bar starts at y 14932); the step, the second plate and the limb as
drawn; no contact. `ha`: the column, the bend, the landing, the row, both pads, the corner and every
crossing as claimed; the track's metal reaches `bw`'s pad ring in both chips and in the clean shot's
protected strip; no tap on the rows y 7432 and y 7474. `hb`, `hc`: the pads, the corner (6191,6805), the
seven plain crossings and the joins at (7335,6845) and (7380,6802) as claimed; the pad (6189,6716) clear
of the column x 6237. Both absences hold. The full extraction: 2,456 nets, 4,599 transistors, 0 errors,
0 warnings; the run's items touch other packages only at the six intended joins.
Findings, three, all confirmed here and none changing a connection (no shape of the trace was changed:
comments, the ports file's note and these notes only):
(1) `hb`: the row west of the end pad (6146,6847) is known further than the notes said ("seen to
x 5990"): it runs unbroken under eight tracks to a pad (5668,6846) with a metal contact, and an undrawn
thin metal goes on west along y 6849 to about x 5339 (`review-16/hb_west_row.png`, 2.4x, three shots;
`tools/tl5_tracks.py h 6845 5300 5700`). Confirmed (`tools/busl_roww.py 6846 5690 6124 --win 21`, the
reviewer's view, `tools/tl5_tracks.py h 6849 5330 5660`); written into the piece's notes, the Ports
table, `ports.d/busl.txt` and Not done (item 3). Geometry only: nothing drawn changes, the stub and its
port stay.
(2) `ha`: that thin metal crosses the piece's diagonal at about (5540,6849), a crossing the notes did
not list. It is plain: no pad, no hole, the metal's width unchanged in both chips
(`tools/textmap.py 5490 6815 5590 6880`; `review-16/ha_diag.png`). Confirmed (`tools/textmap.py 5500
6822 5584 6876 3` and the view); the crossing is now listed under the piece and in the trace file's
comment. Geometry only (a comment).
(3) In `hc`'s region two thin metals are drawn by no package: along y 6718 and y 6762, from pads at
about (6539,6719) and (6492,6760), east past x 7440; neither touches the metal y 6805
(`review-16/hc_north.png`; `tools/busl_both.py h 6783`: no metal). Confirmed
(`tools/busl_mdrawn.py v 6700|7000|7300 6690 6790`: UNDRAWN at y 6718 and y 6762); added to Not done
(item 12). Completeness only: nothing of the six pieces changes.
Connections before and after the fixes:
`tools/t.sh busl sameconn.py bae0bb5`: `connections identical`;
`.venv/bin/python tools/sameconn.py bae0bb5`: `connections identical`.
Could not check: anything south of y 15000; `lc3`'s rail north of y 10570 (its bars judged by width
only); four of `va`'s eight diffusion rows were read by text only, and the clean shot's hole test is
blind under that metal (a green stripe down its centre), so "no contact" there rests on the two metal
shots; the metal y 6849 west of x 5339.

Round 1: no findings that change a connection.

**Run 17, pieces `qc`, `qa`, `qb`. Round 1: full review** (2026-11-21 02:48 to 03:01 +0100; a fresh
Fable 5.2 reviewer agent, round 17 of the package; commit 71469a2; 29 images in
`cache/scratch/busl/review-17/`). The tracing session was stopped by a usage limit one minute after the
report arrived, while the two comments below were being corrected; this record was written on
2026-11-24 12:14 +0100 from the reviewer's report as the session's transcript holds it, after both
remarks were checked again in the photos (the measurements under each).
Told to suspect: for `qc`, whether the track x 6516 from the north stops short of the pad (6514,9535)
and only turns west (traps 16, 30), whether the metal y 9798 is continuous at x 6448-6478 where chip 1
shows it dim orange on the row y 9793, and the dark blob on the metal y 9756 at x 6448-6458; for `qa`,
the nested step at y 8195 (a swap with a neighbour's track: trap 10), the poly hop between the pads
(6687,8625) and (6687,8323) (one poly; a contact from any metal over it, the metal y 8367 above all,
where two packages' drawings of one metal meet), the diagonal's ends, a tap at any of the crossings
(the greenish dips at (6472,9579), (6472,9709), (6514,9666), (6514,9753)), the corner of the row y 7474
into the column x 7362 under `tc2_r5718`'s corner metal and the field on each side of that column; for
`qb`, a contact along the column x 7318 under `eof`'s metal x 7315 (trap 13), the gap between its top
and `eof`'s pad (7313,7215), and that the row y 7431 turns north there at all; both rows at the ports
x 7600; anything undrawn that touches these wires.
Checked and found as claimed (4-5x in two to four shots unless said): `qc`: the track x 6516 turns west
at y 9495, with bare ground at y 9508-9516 in both chips and green in the clean shot; from the pad the
poly leaves west only and the metal south only (`qc_pad.png`, 4.1x); the arm y 9798 continuous in both
chips onto `lc3`'s metal, no ring at the corner (6514,9798), separate from the metal y 9756
(`qc_arm6.png`, `qc_corner.png`); the tracks x 6472 and x 6514 of constant width over every row, no pad
at the four dips (`qc_tracks.png`, 3.6x). `qa`: the plain corner (6472,9756), the step y 9495, the track
x 6516 with nothing under it, the diagonal's ends on the corner (6516,8821) and the pad (6687,8625);
the hop one straight poly, orange in every open stretch of chip 2, with no ring, widening or hole under
any of the metals over it (`qa_hop_n.png`, `qa_hop_s.png`, `qa_hop_x.png`; the mark in the stripped shot
at y 8367 is a diagonal streak); the step y 8195 three separate nested Ls, not swapped (`qa_step.png`,
4.2x, both chips); the end pad (6731,7474) with ground north and west and about 10 px of field to the
row y 7431; field at x 7338-7346 and x 7380-7392 on either side of the column x 7362, no contact under
`tc2_r5718`'s corner, both column tops joined to their rows. `qb`: the row turns north at x 7318 with
field east of it; no contact along the column under `eof`'s metal (a notch at y 7300-7312 is in chip 2
only); 18 px of field below `eof`'s pad (7313,7215). Both rows plain under the wide metal at x 7600 and
going on east. The extraction: 0 errors; `tools/unsure.py` lists none of these nets.
Findings: none on the geometry. Two remarks on comments, both confirmed here and neither changing a
connection (no shape of the trace was changed: one word in a comment, in the notes and in the floor-plan
line, and a new comment):
(1) `qa`: the trace file's comment, the notes and the floor-plan line said the poly column x 6687 passes
under "four" staircase metals; there are three (y 8367, y 8411, y 8541), the metal y 8367 being one
metal that two packages draw. Confirmed (`tools/busl_items.py 6675 8335 6700 8612 --layer M`: `eof`'s
and `trunks`' items at y 8357-8375, `eofw`'s at y 8404-8418, `cdp3`'s at y 8534-8548); "three" now in
all three places.
(2) `qc`: a dim tick of 8 px on the arm y 9798 at x 6468-6476 in both chips (chip 2 159-166/121-128/
39-45, chip 1 127-144/100-106/27-29), right below the corner (6472,9756) of `qa`'s track. The reviewer:
darkened metal, far too short for a break, the clean shot's row protected right through, the ground at
y 9777 bare, so not a join of the two wires; cause not known. Confirmed
(`tools/t.sh busl px.py row 9798 6440 6520 4 metal,metal1,acid1b`: the tick 166-179/128-147/45-60 in
chip 2 between stretches of 202-219, the clean shot 194-204/137-165 throughout;
`px.py col 6472 9736 9816 4`: the metal y 9756 at y 9748-9760, an edge line, ground at y 9772-9780, an
edge line, the metal y 9798 at y 9796-9804; `px.py row 9777 6440 6520 8`: one even ground from x 6440
to x 6496, 174-182/145-147/80-88 in chip 2 and 145-158/117-125/74-91 in chip 1, with nothing brighter
at x 6472, and the clean shot open field, 144-155/158-166/99-105): no metal joins the two, and the tick
has no ring, no widening and no hole under it. Recorded as a comment in the trace file.
Connections before and after the fixes:
`tools/t.sh busl sameconn.py 71469a2`: `connections identical`;
`.venv/bin/python tools/sameconn.py 71469a2`: `connections identical`.
Could not check (the reviewer's list): the 12 + 18 row crossings and the six on x 6731 were viewed at
1.75-2.3x in both chips and by the pad scan, not each at 4x; the crossings under the wide metal
x 7577-7617 were not read in the chip-2 stripped shot at 4x; nothing west of x 6450 or east of x 7640;
the undrawn rows `cdp3_cw_c7` .. `cdp3_cw_c2` only where these tracks cross them.

Round 1: no findings that change a connection.

**Run 18, pieces `w6`, `ya`, `yb`. Round 1: full review** (2026-11-24 14:24 to 14:37 +0100; a fresh
general-purpose agent on Claude Fable 5.2, started for this round only; commit before the round fe92384;
its images in `cache/scratch/busl/review-18/`, 23 used). One review for the three pieces (wiring of one
build: poly rows and columns under thin metals, read by the same tools). It was given the claims of each
piece (the six rows and their six joins; each column, pad, metal, corner and track of `ya` and `yb` and
the two joins) and told to suspect: in `w6`, a row stepping a track, a tap at one of the 137 crossings
(the greenish centres at (6774,9796), (6862,9709), (6689,9796)), the rows' identity at each end, a join
to the ground rail x 7600-7646 or to the metals y 9756 / y 9798; in `ya` and `yb`, a contact along the
380-420 px where the metals lie on `fld`'s rows, at the diagonals' feet or at the corners, the blob
(7447,6762), two metals end to end on a track position, the pads as end pads, the columns' continuity
with `tc2`'s polys and which is which, contacts of the seven horizontal metals, and metal west of
either pad.

What it checked. `w6`: the six rows from x 6400 to x 7740 on three views at 2.4x (metal and clean) and
by `tools/busl_roww.py` (six in, six out, in order, centres within 9 px); poly at the three open
positions in both metal shots (`tools/px.py pt`); the west ends on `lc3`'s bands at 3.6x and the east
ends under the rail at 5.2x (no hole, no ring in chip 1; chip 2's blobs on the rail are not in chip 1);
`tools/tl5_tracks.py v` on all twenty-six positions (edge bars only) and text maps at (6774,9796),
(6862,9709), (6515,9754), (7295,9655), (7554,9750) (constant metal width, no ring); the corners
(6472,9756) and (6514,9798) over rows 5 and 6 at 5x and 8x against the control pad (6514,9535) (no
ring, no hole). `ya`, `yb`: the columns x 6496 and x 6539 continuous from `tc2`'s pads to the end pads,
with a third column x 6454 beside them (2.85x, three shots; `tools/tl5_tracks.py rows` from y 6090); the
seven metals crossing plainly; both end pads at 5.2x in four shots (poly from the north only, metal east
only, field on the other sides, about 10 px of field between the column x 6496 and the upper pad); no
metal west of either pad; the overlaps on `fld`'s rows at 2.6x and 5x and the diagonals' feet at 5.2x,
with hole scans at four heights (no ring, pad or hole); both corners plain Ls with no metal beyond; the
blob (7447,6758) open poly in both metal shots; the tracks x 7424 and x 7468 one metal each to `bw`'s
pad rings at 3.8x (nothing over 11 px missing in both chips); the full extraction (0 errors, 0 warnings)
and `tools/unsure.py` (none of these nets).

Findings: none on the geometry. Three remarks, each checked and confirmed, none of which changes a
connection:
(1) Piece `yb`'s comment in the trace file (and two places in these notes) cited `tc2`'s poly as
`P 6524,6152:6544,6400`; `trace/tc2.txt` line 144 has `P 6534,6152 y6400 w=20` (the same extent: the
form came from `tools/busl_items.py`'s bounding box). Corrected in the comment and the notes.
(2) The Inventory said the metals cross "the three diagonals of `fld`'s polys"; `fld` has two polys there
(`tools/busl_items.py 6860 6560 7060 6780 --layer P`: `trace/fld.txt` lines 146 and 152): the three edge
bars on y 6718 are one diagonal crossed and the second one's foot. Corrected, and with it a belief in Not
done that `rst_b`'s row was "the third of `fld`'s diagonals' rows".
(3) At the corner (7468,6718) chip 1's metal is dim over about 16 x 18 px and the chip-2 stripped shot
has a dark patch; the reviewer read it as a plain corner (chip 2's metal bright with no ring, both chip-1
stripped shots uniform cream against the control pad (6538,6717), the row 18 px wide throughout; its
`y_corner7468.png`, 9.5x). Confirmed (`tools/t.sh busl px.py row 6716 7450 7486 4 metal,metal1,acid,acid1b`
and `row 6717 6524 6552 4` on the control; `tools/textmap.py 7444 6696 7492 6744 3`: chip 2 bright
through the corner at constant width, the clean shot without a green hole). Recorded under Ambiguity 23.
Connections before and after the fixes:
`tools/t.sh busl sameconn.py fe92384`: `connections identical`;
`.venv/bin/python tools/sameconn.py fe92384`: `connections identical`.
Could not check (the reviewer's list): each of the 137 crossings of `w6` at 4x (2.4x views and text
scans only); `bw`'s pads south of y 7405 (text only); `lc3`'s, `cdp3`'s, `tc2`'s and `bw`'s own drawings
beyond the joins.

Round 1: no findings that change a connection.

**Run 19, pieces `yc`, `yd`, `ye`. Round 1: full review** (2026-11-24 16:00 to 16:17 +0100; a fresh
Claude Fable 5.2 agent, images in `cache/scratch/busl/review-19/`, 18 rendered; commit before the round
9b499d1). Covered: the three pieces and the changed line of `trace/cdp2.txt`. Told to suspect: the 12 px
of field on y 6845 at the knot and where each of the three rows entering the knot goes; the U's east
corner (8080, 6845-6888); the box (11703,6556) and the band north of it; the column x 11391-11405 under
`ral`'s metal; the corner (4564,6412-6456) and the join to `ur`'s pad (3968,6410); the six pads, and the
22 px beside the pad (4972,6457) that fail the metal test; the two long rows through channel 2 (read from
1.7x strips and text scans); the south-east corner (11050,7211).

What it checked and found correct: the knot (the west column's poly continuous y 6840-6895 in both metal
shots, the U's east corner in three shots, the row y 6888 ending at x 8086, no row y 6845 under the wide
metal x 8030-8075, field east of the pad (7987,6845); `k2_ma.png`, `k2_am.png`, `ue.png`, 4x); the box
(interior plain, the band diffusion in three shots: chip 2's metal blue 85-93, stripped red minus green
16-35 against field 2-3; the poly does not run on north or east; `box_ma.png`, `box_cm.png`, 4.3x); the
column under the metal x 11390-11402 (no ring, hole or widening: `tools/textmap.py`,
`tools/tl5_tracks.py`); the corner (4564,6412-6456) and the join to the pad (3968,6410) (`pad3968.png`);
all six pads at 4x in the metal and clean shots (the stretches failing the metal test beside (4972) and
(11066) are ring, metal on the pad and the pad's edge); the south-east corner (an L; the pad
(11090,7125) separate: `se.png`); the long rows by `tools/eof_tee.py` (checked first on four known
branches), `tools/busl_roww.py`, `tools/tl5_tracks.py`, `tools/amr_row.py` over their full lengths, text
maps at five dips and one view; the full extraction and `tools/unsure.py`.

Findings: none that changes a connection. Remarks, each checked here:

1. Geometry and notes only. The field on y 6845 is wider than written (about x 7832-7850) and is seen
   in all four shots. Confirmed (`tools/px.py col 7838 6815 6875 10 metal,metal1,acid,acid1b`): comments
   and Ambiguity 26 rewritten.
2. Geometry only. Piece `ye`'s west column lies at x 7808-7826, in the open beside `eofw`'s metal, not
   under it as the comment said; drawn x 7812-7830. Confirmed (`tools/px.py row 6866 7796 7850 3
   metal,metal1,acid1b`: orange x 7811-7823, the metal bright from x 7835): the column moved 3 px west
   (x 7809-7827), the comments in `trace/busl.txt` and `trace/cdp2.txt` corrected. Same ends.
3. Another block's geometry (not changed here; in the handoff): `slbus`'s `sl3` corner beside the box
   has its west edge at x 11735-11738 where `slbus` draws x 11751; about 18 px of field remain to piece
   `yc`'s column.
4. Undrawn, beside these wires (in the handoff and Not done): a thin metal x 8545-8558 from the north
   (follower: to y 5778) ends on a pad with a contact (8552,6886), whose poly leaves east and south; it
   crosses the rows y 6456 and y 6845 without a contact (`tools/tl5_tracks.py v 8552 6380 6900`: one
   hole, at y 6890) and about 10 px of field separate the pad from the row y 6845 (`x8572.png`,
   `x8552_all.png`). `cdp2`'s notes know it ("a contact (8548,6885) on a poly pad beside line 6888").
5. Undrawn (Not done): a second heavy-outlined box (11544,6520) on the same diffusion band, 150 px west
   of piece `yc`'s box, with a poly from the north (x 11530-11575, y 6455-6500): `r3_hi_zero` goes on
   through the band to at least that poly (`band_w.png`, 4.4x; `yc_east.png`). Not read here beyond the
   reviewer's views.

Connections before and after the fixes:
`tools/t.sh busl sameconn.py 9b499d1`: `connections identical`;
`.venv/bin/python tools/sameconn.py 9b499d1`: `connections identical`.
Could not check (the reviewer's list): the long rows on views (two places only); what the band is part
of, and whether the row y 6485-6497 is a gate on it; the buried contact rests on appearance and a
control box, not on a traced device; the thin metal y 6458 (x 6188-7490) and the row y 6456
(x 5669-6188) by text tools and their end pads only.

Round 1: no findings that change a connection.

**Run 20, pieces `vs1`, `r17`, `r10`, `r52`, `r72` and the survey. Round 20: full review of the batch**
(2026-12-19, about 17:33 to 17:52 +0000, 19 minutes; a fresh Claude Fable 5.2 agent, images in `cache/scratch/busl/review-20/`,
22 rendered; commit before the round a3a514bc. The folders are numbered through the package, 1-19 before
this one; the verdict lines of the earlier runs each say "Round 1").

Told to suspect: for `r17`, an end of the row hidden at the rail's west edge line or at the slanted
boundary, and whether the dark red stretch is poly at all; for `r10`, two metals ending at the box instead
of one passing over, a contact into the box (the spot (7557,13929)), and the box's own east outline taken
for the metal's edge line; for `vs1`, the rings and blots on the wide metal, where the south stretch ends,
whether it is one metal with the rail east of x 7600, and a contact onto the row y 8863; for `r52`, the
hit between `tla`'s pad and the row y 14567 and the two hits in the 24 px gap between the rows y 9666 and
y 9710; for the survey, thin or dim metal and rows that cuts 50 px apart and 0.45x views would miss.

What it checked and found correct:
- `vs1`: the clean shot under both stretches is field without an outline; the marks lie at different
  places in the two chips ((7566-7574, 8484-8496) against (7578-7586, 8514-8520)) with nothing beneath
  (`vs1_n.png`, `vs1_clean.png`, `tools/textmap.py`); at y 8820-8845 the metal is unbroken across x 7600 in
  chip 2, and the line at x 7596-7600 exists only down to y 8812; the south end is at y 8872, give or
  take 2 px, with pink field south of the row.
- `r17`: one poly, no contact. Chip 2's stripped shot has no dark column across the band from x 7556 to
  7623; at the rail's edge line (x 7546-7552) the band's two lines stay darker than its middle in three
  shots; **chip 1's fringed stripped shot shows protected salmon at x 7562-7566 where the clean shot is
  dark red** (a shot this run had not read); the yellowish patch x 7586-7598 has poly hue and the "slant"
  is no darker than the dark red; no ring in either metal shot and no hole in the clean shot
  (`r17_m.png`, `r17_a.png`, `r17_a1.png`, `r17_spot_*.png`).
- `r10`: the metal passes over the box without a contact. `tools/eof_edgepair.py` run again with its
  controls: the west line (x 7545) is in both metal shots and in chip 2's stripped shot and absent from
  the clean shot, so it is the metal's own; no hole (the clean shot 196/167/117 at the spot against
  158/178/111 on the end pad); the corner (7556,13982) is a join (its bar 6 px, minimum 74/82, against
  7-11 px, minimum 45-65, for the horizontal metal's own edge beside it).
- `r52`: all nine hits have pink field between the row and its neighbour (`r52_tla.png`; profiles).
- `r72`: `tools/busl_cland.py` gives 135 / 126 / 9 again; one contact viewed (`r72_a.png`).
- The plate of `cdp4`: as described (`plate_m.png`).
- The survey: three mask tests of the reviewer's own over both parts (the clean shot's pink beyond drawn
  metal, poly colour beyond drawn poly, diffusion and boxes, dark lines in both metal shots beyond drawn
  outlines) and metal cuts offset by 25 px found nothing undrawn; four holes viewed, field.

Findings: none that changes a connection.

1. Geometry only. The new items met `cdp3`'s with no overlap: the south stretch (x 7552-7600) abutted
   `M 7623,8556 y11200 w=46` at x 7600, the poly abutted `cdp3`'s row at x 7592, and the north stretch left
   a sliver of 2 px (x 7598-7600, y 8556-8640) where the photos show one metal. Confirmed from the
   coordinates (guide, section 5: shapes that must connect are drawn with a clear overlap). Fixed: the
   south stretch is `M 7581,8795 y8872 w=58` (x 7552-7610), a second rectangle `M 7590,8556 y8645 w=30`
   covers the sliver, and the poly is drawn to x 7600 (8 px onto `cdp3`'s row, `P 7592,8864 x7848 w=18`).
2. Another package's geometry (not changed; in the handoff): the jog of `trace/tla.txt` line 217 at
   x 6471-6558 is drawn on y 9849; the metal's body is at y 9833-9850.

Connections before and after the fixes:
`tools/t.sh busl sameconn.py a3a514bc`: `connections identical`;
`.venv/bin/python tools/sameconn.py a3a514bc`: `connections identical`.

Could not check (the reviewer's list): for `r10`, a break inside the box's outline bars (y 13901-13906,
13934-13944); for `r17`, why chip 1's clean shot is unprotected at x 7552-7600; for `r52`, six of the nine
hits were read on one centre-line profile each, not viewed; for `r72`, 134 contacts by the tool only; for
the survey, thin metal lying wholly on poly, and narrow open diffusion without edge lines in both chips.

Round 20: no findings that change a connection.

**Run 21, batch 1 (pieces E, H, G+I, A, D). Round 21: full review of the batch** (2026-12-26, 11:22 to 11:48
+0000; a fresh Claude Fable 5.2 agent, the 60-image budget, 19 images read, in `cache/scratch/busl/review-21/`;
commit reviewed 8b789db6).

Told to suspect: in A the two ground fingers (diffusion or field) and whether the band is one diffusion under all
three columns; in E the three resizes (the strip of `eof_dinv` in the open and where it widens, the tail still
meeting it, the node's south end under the rail at u2 and u3) and the place of `eof_dly`'s arm; in G what lies
under the rail between y 6833 and y 6853 and whether the contact still sits in the box; in D the stem's south
end, whether the diffusion is still one piece from the stem into the parts east and south, the east edge x 7436,
and whether the node and the VSS side meet round an end of the Z-shaped gate; in H unit 3's output box against
its drain and unit 2's gate row; everywhere what the run did not cut and anything undrawn.

What it checked and found correct:
- A: both ground fingers are diffusion, one with the band (west: no line at y 2427 down x 2395 in three shots,
  the band's colour and not the field's south of it; east: the outline x 2540 runs from the pad to y 2465;
  `A2`, `A3`). The band's lines cross all three columns; the west output strip is continuous.
- E: all three resizes. U4's strip crosses the rail's edge as tan and the tail meets it; `eof_dly`'s arm is
  diffusion (north line y 8115, x 7614 / 7632); u3 matches u2 at +130; `g7700`'s ring is not cut; the
  "D-not-drawn" beside the rail is field.
- G, I: field at y 6836-6848 under G's rail; both drain links cross the rail's edge as tan; I's link resize;
  the second inverter's band is continuous.
- H: units 1 and 2 agree at +217; the L's east leg passes the diffusion's edge; unit 3's channel has its west
  edge at x 11776 with no diffusion south of the row west of it; the ring at (11833,2722) in chip 2 is a blemish.
- D: the driver's east edge x 7202 and the inverter's x 7436; the stem, the region north of the row leg, the
  strip x 7328-7350 and the output box are one diffusion; the node and the VSS side do not meet round either end
  of the poly.
- `.venv/bin/python tools/sameconn.py 4b56a925` and `tools/t.sh busl sameconn.py 4b56a925`: connections identical.

Findings: none that changes a connection; two, geometry only, both confirmed and fixed (58dbeb81):

1. D, the front inverter's load: the stem's east edge under the load block is x 7331-7334, not 7343, and the
   node's north edge between x 7334 and x 7356 is y 18722-18723, not 18700 (`D2.png` 4x, `D3.png` 6x four
   shots). Confirmed (`tools/bc3_lines.py row 7290 7375 18652 ... 18707 ...`, `col 18690 18755 7338 ...`; view
   `r21_D4.png`): "Run 21", item 8. The same three nets on the load; geometry only.
2. G, `C 11448,6862 s=24x24`: ring and bright centre at (11447,6875) in both metal shots, the clean shot's hole
   there (`G2.png`, 5x; `tools/textmap.py 11426 6828 11486 6904 2`). Confirmed (`tools/bc3_lines.py col 6845 6900
   11447 ...`): "Run 21", item 9. The same contact on the same box; geometry only.

Connections before and after the fixes:
`tools/t.sh busl sameconn.py 8b789db6`: `connections identical`;
`.venv/bin/python tools/sameconn.py 8b789db6`: `connections identical` (and with `TRACE=eof`).

Not decided or not checked (the reviewer's list): D, the west flank of the upper gate column (x 7382-7391,
y 18698-18716), too narrow to class; a dark band across that column at y 18714-18722 in the clean shot only; the
insides of tie boxes and pads.

Round 21 (at 8b789db6): no findings that change a connection.

**Run 21, batch 2 (pieces C, B1+B2, F, J, L). Round 22: full review of the batch** (2026-12-26, 12:09 to 12:27
+0000; a fresh Claude Fable 5.2 agent, the 60-image budget, 25 images, in `cache/scratch/busl/review-22/`;
commit reviewed e884a283).

Told to suspect: in F the two moved edges (the strip's south edge under the load and east of it, the node strip's
north edge, the tab still unbroken into the strip, the load block across the whole strip); in C whether the two
arms cross the diffusion's east edge and whether the diffusion is one piece under the rail; in B1 and B2 whether
each plate spans its box; in J the strip under the thin metal; in L the channel that reads dark in chip 2's
stripped shot, the two channels under metal and the displaced stack; anything undrawn in the five rectangles.

Checked by it (4x in four shots at F, C, B1, B2, J and L's three parts, 8x at two gate ends of L, 2x overlays of L;
`tools/bc3_lines.py`, `tools/px.py`, `tools/railprof.py`, `tools/opendiff.py`, `tools/wl_open.py`, `tools/tla_r16.py
--file tl1`, the extraction): all 27 channels are poly over diffusion with the gate across the whole diffusion and
the ends on the nets drawn. F: the strip's S line y 4854-4857 at x 8540-8596 and y 4862-4865 from x 8605; the node
strip's N line y 4827-4829 at x 8472-8506; the tab unbroken tan in the clean shot from y 4806 to y 4842; the load
block across the strip (lines 4817 / 4855, foot 4871). C: arm 1 crosses the edge line x 5824 and ends at x 5837,
arm 2 crosses x 5789 and ends at x 5803; under the rail only the gates' and the contact rings' lines. B1, B2: the
plates run 12-13 px past the box edges. J: strip lines y 15659 / 15689, channel-bright between them under the thin
metal in the clean shot. L: all 19 on their lines, every free gate end past its diffusion edge. Nothing undrawn.

Findings, both geometry only:

1. F, the land `D 8588,4820:8650,4858` began 2 px inside the load's poly (x 8550-8590), so the load extracted as
   W/L 35/37, not the 32 wide the notes claimed. **Confirmed** (I had seen the extracted size while the round ran):
   `tools/bc3_lines.py col 4840 4875 ...`: the S line is y 4854-4856 at x 8584 and x 8592, y 4858-4860 at x 8598,
   y 4862-4863 at x 8604 and x 8612. Fixed in f20f7fc1: the strip `D 8526,4820:8598,4852`, the land `D 8594,4820:
   8650,4858`; the load is now `W/L 32/40`.
2. L, the masters' free gate ends (`tl1`'s geometry, the same nets): the third pull-down's rounded end is drawn
   4 px past its diffusion edge where the poly runs 10-12 px past it (to about x 8750 in l15, x 8323 in l18);
   l15's lower stack rows are drawn to x 8666 / 8674 and end at about x 8680, the diffusion's W edge being x 8691.
   **Confirmed** (`tools/bc3_lines.py row 8715 8765 16108 ..`: lines x 8736-8739, the diffusion's edge, and
   x 8750-8753, the poly's end, on rows 16108, 16114, 16120 in four shots; `row 8650 8700 16250 ..`: x 8678-8682
   and x 8691-8693). Not changed: the masters are `tl1`'s, and every copy would move with them; in the handoff
   for Re-read item R35.

Connections before and after the fix:
`tools/t.sh busl sameconn.py e884a283`: `connections identical`;
`.venv/bin/python tools/sameconn.py e884a283`: `connections identical` (and with `TRACE=eof`).

Not checked (the reviewer's list): pads, the insides of buried-contact boxes and the `?` tie items; whether the
island gates carry contacts; `bd1`'s own geometry in J's rectangle; l18 south of y 16330; `tools/wl_open.py` on L.

Round 22 (at e884a283): no findings that change a connection.

## Record: the Not done lists of runs 15-19

Moved here unchanged by run 20 (2026-12-19): the lists as runs 15-19 left them. Every item is drawn
since (run 20, "The old lists against the present trace"); the current state is the Not done at the top.

**After run 19 (2026-11-24): both items of this package's own in the run-18 list are done** (pieces
`yc`; `yd`, `ye`), and they open three leads, none in this package's region:

- **`rst_cnt`'s source: the row west of the pad (6146,6847)** (`lc1`'s band; the first item of the list
  "rows west of the pads"): under eight tracks to a pad (5668,6846), from which a thin metal goes on west
  along y 6849, over the three poly diagonals without a tap, to about x 5339; its end is not read. This is
  now the lead to what drives `rst_cnt` (AMB-017: the counters' `_m`/`_mb` pass gates and the RA force
  line), the most useful next piece.
- **`r3_hi_zero`'s driver: the diffusion band y 6507-6522 (to y 6545 west of x 11718), x 11445 to 12560 and
  on, along the foot of `amr`'s slices**, with a poly row y 6485-6497 against its north edge, and whatever
  else lies at 11400-13050 x 6450-6600: drawn by no package and named by no Queue row found
  (`tools/busl_items.py 11380 6420 12630 6600`; `s19_e5.png`, `s19_e6.png` at 1x). Not read beyond the
  box's surroundings. The round-19 reviewer saw a second heavy-outlined box (11544,6520) on the band,
  150 px west, with a poly from the north (x 11530-11575, y 6455-6500): the band joins `r3_hi_zero` to at
  least that poly (`review-19/band_w.png`).
- **`rst_b`'s source: the row west of the pad (6189,6716)** (`lc1`'s band; seen to
  x 6040): the net's other end is `cdp2`'s pad (7878,8315), an input of the cluster beside `cdp3`'s row A.

Seen beside these wires and drawn by no package (`cdp2`'s ground; round-19 reviewer): the thin metal
x 8545-8558 from the north, ending on a pad with a contact (8552,6886) whose poly leaves east and south;
it crosses the rows y 6456 and y 6845 plain.

The other items of the lists below (5 to 9 of run 17's; the two rows of channel 2 that are still
undrawn, y 6366 and the pieces of y 6714, are `cdp2`'s) stand as written. Cuts made in run 19, for what
"nothing else is undrawn" is worth: none new; the three wires were followed, the strips beside them were
not searched.

**After run 18 (2026-11-24): items 1 and 2 of the list below are done, and item 4 but for one metal.**
Item 1: piece `w6` (the six rows are drawn from x 6450 to x 7600 and are `cdp3_cw_c7` .. `cdp3_cw_c2`).
Item 2: pieces `ya`, `yb` (the poly x 6492 and a second poly x 6539, the pads (6491,6759), (6538,6717) and
their thin metals y 6762, y 6718). Item 4: the tracks x 7421 (`ck_a`) and x 7467 (`r4_b0_q`) north of
y 7150 are those two metals' south legs (drawn); the metal y 6373 is drawn by `tc2`
(`tools/busl_mdrawn.py v 6600 6340 6800`: `trace/tc2.txt` line 278). What is left of this package's own:

- **the horizontal metal y 6459** ((6185,6455) to (7491,6458) by the follower; drawn by no package:
  `tools/busl_mdrawn.py v 6600` and `v 7300`). It crosses the two columns of pieces `ya`, `yb` without a
  pad; its ends are not read.
- **`rst_b`'s row east of the pad (7380,6802)** (item 3): seen in run 18 to run on east under both
  tracks x 7424 and x 7468 (bar pairs at y 6785-6795 / 6811-6818 on both; `y_tracks.png`); its east end is not read (`fld` has
  only two polys here, the rows y 6712 and y 6756: this row is neither).
- the rows west of the pads (6146,6847), (6189,6716) (`lc1`'s band; item 3).

The other items of the list (5 to 9) stand as written. Cuts made in run 18, for what "nothing else is
undrawn" is worth: every metal on the cuts y 9600 and y 9772 from x 6440 to x 7660 is drawn by some
package, and on the cuts x 6600 and x 7300 from y 6340 to y 6800 every metal but y 6459 (after this run);
they say nothing outside those lines.

**After run 17 (2026-11-21): what is left, and the Queue row each belongs to.** This list was the current
state until run 18 (above); the run-16 list below it is kept for its detail (its items 1 and 2 and line Q of its item 12 are
done: pieces `qa`, `qb`; its other items stand as written and are repeated here by number).

1. `busl`, the northern part, **new in run 17 and in no earlier list: the six poly rows `cdp3_cw_c7`,
   `cdp3_cw_c6`, `cdp3_cw_c5`, `cdp3_cw_c4`, `cdp3_cw_c3`, `cdp3_cw_c2` east of `lc3`'s ports at x 6450**.
   `tools/busl_items.py 6451 9500 7600 9830 --layer P` finds no item of any package. They are seen as
   rows to x 6600 at least (`r17_q_s3.png`), under the tracks x 6472 and x 6514 of pieces `qa` and `qc`
   (plain crossings, read) and `tla`'s x 6558; their east ends are not read. (West of x 6450 the metals
   y 9756 and y 9798 lie on the rows y 9750 and y 9793 for 100 px: `lc3`'s part.)
2. `busl`, the northern part, the rest of the old item (c): the poly x 6492 south of y 6400
   (`ck_a`'s: no poly item at x 6480-6504, y 6500-6700); the pad (6539,6719) with a thin metal east
   along y 6718 and the pad (6492,6760) with a thin metal east along y 6762, both metals past x 7440
   (the run-16 list's item 12). Not looked at in run 17.
3. `busl` / `cdp2` (continue), the old item (d): the poly row east of the pad (7380,6802) (`rst_b`;
   seen to x 7500). `busl` / `lc1`: the rows west of the pads (6146,6847) and (6189,6716) (pieces `hb`,
   `hc`; the run-16 list's item 3). Not looked at in run 17.
4. `busl`, the old item (f), the strip y 6400-6750 (in the package's northern region since the run-16
   handoff): the horizontal metals y 6373 ((6185,6370) to (7493,6369); `rst_c`'s by `tc2`'s port
   (6400,6370)) and y 6459 ((6185,6455) to (7491,6458)), follower only; the tracks x 7421 (`ck_a`) and
   x 7467 (`r4_b0_q`) north of y 7150, where `bw`'s drawing stops (both cross the rows y 7256 and y 7300
   of run 17 as plain crossings). Not looked at in run 17.
5. `larr` (continue), the old item (e): the thin track on the main part's west boundary, x 4736 / x 4780
   from the pad (4737,14160) (the run-16 list's item 4). Not looked at in run 17.
6. `cdp2` (continue): **the rows y 7256 (`r10_b5_q`) and y 7300 (`r10_b6_q`) east of x 7600** (pieces
   `qb`, `qa`): each runs on under a wide metal x 7577-7617 (plain) to about x 7930 / x 7885 and turns
   south into a poly column there, nested outside `bw`'s row y 7336, which turns south at x 7841
   (`r17_e_pads.png`; `tools/tl5_tracks.py rows row 7380 7960 5 7240 7255 7270 7285 7300 7315`). The corner
   of the first lies inside `cdp2`'s claimed region (7900-8760 x 6900-7480). And the wide metal
   x 7577-7617 itself (seen at y 7225-7320, over the rows y 7214, 7256, 7300; three narrow metals at
   y 7235: `tools/busl_both.py h 7235 7540 7700`), drawn by no package there.
7. `lc1`: **`r10_b5_q` west of x 6450**: the row y 7431 under `eof`'s `rst_ck` arm (x 6298-6430) and
   `lc1`'s `ck_out` metal (x 6016-6213), which lie on it without contact as their files say, to an end
   pad (5536,7432) whose metal arrives from the west along y 7432 (`r17_b_wend.png`;
   `tools/busl_roww.py 7432 5080 6460`: a row from about x 5600 east, wide at 5524-5548 and at 6028).
8. `tla` (geometry only, same ends): the diagonal of `rcs_e4` south of its pad (6730,8580), drawn
   `6732,8655 6560,8828`, lies 16 px west of its metal (x + y = 15403: `tools/busl_mdrawn.py h 8700`
   finds the metal at x 6703, `h 8760` at x 6642, and calls both undrawn).
9. Unchanged from the run-16 list: its items 5 (`larr`: the west rail's foot, the rows west of x 4780),
   6 (`bl0` / `bl1`: the VCC metal south of y 15000), 7 (`bc1`: the VSS limb, the wide metal x 7555-7600,
   the pad (7100,15262), the sixteen foot rows east of x 7550, among them y 14567 of `lc2_w9125` and
   y 14654 of `r10_b6_q`, and `lc1_w7780`'s row y 15218), 10 (`tcw`: the top ends of pieces `ca` ..
   `cd`), 11 (`wl`: what `rc_eq_r7` is).

**After run 16 (2026-11-21): what is left, and the Queue row each belongs to.** The package's own
region is traced but for the items marked `busl`; everything else leads into or lies in another package.

1. `busl`, the crossing field (northern part): **two undrawn poly rows, y 7432 and y 7474, and a poly
   column x 7352-7372 (y 7380-7490)**. The rows run from the west (y 7432 from about x 6420; y 7474 from
   a pad at about (6715,7470)) under the field's tracks, among them piece `ha`'s x 7034 and piece `xn`'s
   x 7078 (plain crossings on both, read), to about x 7345-7372, where the column stands under
   `tc2_r5718`'s corner (7360,7453); `bw`'s two Ls (`rc_stepreq_n`, `rc_eq_r7`) are just east of them and
   drawn. Ends not read (`p3_field.png`, 1.03x; `p4_east.png`, `p4_east_c.png`, 2.85x).
2. `busl`, the northern part: **the pad (6690,8621)** with a poly column north and a metal about x 6679
   south (y 8455-8545 seen), between `eof`'s pad (6645,8580) and `tla`'s (6730,8580). Not looked at in
   run 16.
3. `busl` / `lc1`: the ends of pieces `hb` and `hc`: the poly rows west of the pads (6146,6847) (it runs
   under eight tracks to a pad (5668,6846), and a thin metal goes on west from there along y 6849, over
   the three poly diagonals without a tap, to about x 5339, its end not read: `rst_b`'s west end)
   and (6189,6716) (seen to x 6040) run into the band 4400-6450 x 6350-6900 that the master list
   gives to `lc1`; the poly row east of the pad (7380,6802) (seen to x 7500) stays in the northern part
   (toward x 7600 and `cdp2`'s ground).
4. `larr` (continue): **a thin track on the region's west boundary, x 4780** (x 4770-4790). The track
   x 4736 from the north (seen from y 11600) ends on a pad (4737,14160) with a poly leaving west; from the
   pad a metal runs 40 px east and south on x 4780 to about (4780,17190) (`tools/follow.py 4780 14500 S
   --gap 16`; contact candidates (4779,15224), (4778,15380), (4780,15482), not read). It crosses piece
   `h8`'s diffusion row y 14202 and `bl0`'s row y 14436 (no ring seen at 3x; not read at 4x) and the rows
   further south. `n12_spotB.png`, `n13_t4780n.png`. Run 15's "no undrawn signal track in the main part"
   holds east of x 4800: its column cuts began there. South of y 15000 the track is in `bl0`'s region.
5. `larr` (continue): the west rail's foot south of y 10700 (piece `vc`: VSS, x 4645-4698), and the rows
   west of x 4780 (the eight diffusion rows of piece `h8`, the seven poly rows of piece `ch1`).
6. `bl0` / `bl1`: the VCC metal x 4953-5018 south of y 15000 (piece `va`).
7. `bc1` (continue): the VSS limb x 7383-7432 south of y 15000 (piece `vb`); a second wide metal
   x 7555-7600, y 14090 to about 14760, south of `cdp4`'s plate (east of the region, drawn by no
   package); the pad (7100,15262); the foot rows east of x 7550 (sixteen rows, y 14350-14914: pieces
   `lc9`, `fa`-`fe`, `ga`-`gd`); `lc1_w7780`'s row y 15218 east of x 7170.
8. `tc2` / `lc1` (not in any part of this package): the horizontal metals y 6373 (from about (6185,6370)
   to (7493,6369); `rst_c`'s by `tc2`'s port (6400,6370)) and y 6459 ((6185,6455) to (7491,6458); a
   contact candidate (6251,6459)): `tools/follow.py` only, ends not read. Both lie north of y 6750.
9. `bw` / `tc2`: the tracks x 7421 (`ck_a`) and x 7467 (`r4_b0_q`) north of y 7150, where `bw`'s
   drawing stops.
10. `tcw` (continue): the top ends of the four lines of pieces `ca` .. `cd` (below).
11. `wl`: what `rc_eq_r7` is: band H1's other end, the strap north at (11978,7000) (`notes/blocks/wl.md`).
12. `busl`, the northern part, from the master list's row (seen by `eof` runs 10-14; still undrawn by
    `tools/busl_items.py` and `tools/busl_mdrawn.py h 7700|8100 6440 7560` in run 16; not looked at):
    line Q, the track x 6731 (undrawn at y 7700 and y 8100); the poly x 6492 (`ck_a`'s, south of
    y 6400: no poly item at x 6480-6504, y 6500-6700); the pad (6535,6715), which is at (6539,6719) and
    carries a thin metal east along y 6718, and a second pad (6492,6760) with a thin metal east along
    y 6762: both metals run past x 7440, drawn by no package (round-16 reviewer; `tools/busl_mdrawn.py v
    6700|7000|7300 6690 6790`; `review-16/hc_north.png`); neither touches piece `hc`. (The metal x 6663-6678,
    y 8455-8545 of that list is a leg of `cdp3`'s `clk_lc` line, drawn.)

Closed in run 16 (nothing to draw; Inventory, run-16 heading): the "poly row y 10560", the top band's
ninth row, the two spots, the net at (7317,8623)-(7405,8777), the pads (7419,7384), (7463,7343),
(7270,6905), the third staircase metal, the third diagonal of `lc1`'s bundle with the row y 6953, the pad
(6190,6955), the metal y 6957 and the track x 7035 (piece `ha`), the metals y 6805 and y 6848 (pieces
`hc`, `hb`), the supply metals (pieces `va`, `vb`, `vc`). The older entries below are kept for their
detail; where one names something of this list as undrawn, this list is the current state.

- **The main part (x 4780-7550, y 10400-15000), as it stood before run 16** (its supply metals and the
  two spots are done; the track x 4780 is new, item 4 above): the wide metal
  x 4955-5018; the VCC metal x 5340-5390 with its branch west along y 10600-10645; the poly row y 10560
  at the top left and the top band's ninth row; the two wide metals over the foot rows; a patch of poly
  colour at (6021-6057, 10704-10727); a small group at the west edge (4790-4850, 14370-14520).
  The earlier list, kept for its item numbers ("about 20 more tracks and the other rows"
  was the state after run 1). Next pieces, in the
  order they join things: (1) done in run 6 (pieces `sr`, `kb`; `wr_r15`'s row does not enter the field); (2) done in run 8 (pieces `r12`, `r13`: the rows y 13744 and y 13852 and the two tracks); (3) done in run 9 (pieces `e6`, `p2`), but for the VCC metal
  x 5340-5390 and its branch west along y 10590-10650 (supply; not drawn); (4) the top band's ninth row (y 10317, `rsel13_buf`) and the three poly rows
  at the top left (y 10560, 10686, 10736); (5) done in run 9 (piece `e6`: the staircase at x 5100-5700 is its nest of Ls); (6) the bands at y 11850-12150 and below: nothing is undrawn there (run 15); (7) the foot of the field: rows y 14827 and
  14870 and their tracks: done in run 10 (pieces `fa`, `fb`); the
  net that starts on row y 14523 at the pad (7100,14522): done in run 11 (piece `fd`: it is `tc2_r5718`); the rows above
  y 14523 (`bc1`'s bus has four more, y 14354-14482): of row y 14480 the part east of the pad (7143,14481) is piece
  `fe` (run 11); the fourth net of the foot jogs (the row y 14480's west part, the pad (7057,14480) and its metal
  south) and the rows y 14437, y 14393 with their lines: done in run 12 (pieces `ga`, `gb`, `gc`: the first is
  `lc1_w7780`); the row y 14350 and its line, the fourteenth of the staircase bundle: done in run 13 (piece `gd`: it is
  `rc_l3`, drawn from `tl5`'s port (5365,6350)); (the track x 6452 beside piece `lc9`'s pads is `rsel12_buf`, run 8); the metal that turns south at
  about (7187,14165) below line 1's end pad.
- Piece `sr`'s south end: `ck_out`'s track from (7187,15000) on: x 7186 south over `tla`'s poly
  (y 15334-15444) to (7186,15482), west to x 7103, south; the follower ends at (7100,16279), contact
  candidates at (7100,15596-15660) (`bc1` (continue): the group x 7000-7860, y 15000-16300; seen at 1x
  in `sr_s3.png`, nothing read). The driver of this net was expected there (it is not: the net is the clock, drawn through that group by `tl4` runs 11-12). And the row y 13744, whose
  ends decide Ambiguity 13 (item (2) above).
- Piece `kb`'s south end: the diffusion band east of x 7600 at y 11095-11127, under column 0's VSS
  rail (`cdp3` (continue)); the three other diagonals of the bundle north-west of `sr`'s (one ends on
  the pad (7425,8862), whose poly runs east along y 8850-8875 under `sr`'s track; the northern part).
- `wr_r15`'s west end at about x 7603-7640, y 11825-11850, under the metal x 7600-7645 (`cdp4`
  (continue); view `b_ends.png`, tile 3).
- Pieces `ca` .. `cd`'s ends (run 15): the four wires' north ends, where what they are would be read:
  `tl6`'s U8-U11 at the top edge of the top-left logic, `r8_b6_q` north out of the strip at (6062,2500)
  (`tlb` takes it east to `r8_b6_q`, through an uncertain item there), `r8_b7_q` east along y 2530
  from (6400,2530) (`r8_b7_q`'s row arrives from the west at (6750,2520-2540): the 350 px between are
  drawn by no package), `r8_b4_q` and `r8_b5_q` east as metals y 2573 and y 2619 from x 6400 (not
  followed; `r8_b5_q`'s metal "ends on a pad at about (6413,2617), not drawn"); believed the lines of
  `cdp1`'s nest at (8350, 2814-3027), R8's outputs. Their south ends: the foot rows east of x 7550 (`bc1`
  (continue)). Seen beside the pieces and drawn by no package: the track x 7035 over the rows y 7171 and
  y 7214 (the one named under piece `xn`); four horizontal metals over the columns, y 6373 (`rst_c`'s
  by `tc2`'s port (6400,6370)), y 6459, y 6805, y 6848, and y 6957 (the metal of the pad (6190,6955)).
- Piece `a6`'s ends: the six poly rows of the left array's lower rows west of x 4780 (y 15522 .. 18081, `bl0`'s
  ports there; `larr` (continue)), where the lines' driver is believed to be; `bc1`'s contacts on the six
  lines (7188,14091) .. (7405,14304) were not re-read. Not looked at in this run: the undrawn rows of the
  band y 14050-14330 other than the six (none was seen between x 5740 and x 7450 on the views
  `j6_o_rows_w.png`, `j6_o_rows_e.png`).
- Piece `d6`'s ends: `bc1`'s lines 3-6 east of x 8040 to the feet of `mac11` .. `mac8` (`bc1`
  (continue); Ambiguity 12); the row A cells of `cdp3` on line g (`cdp3` (continue)).
- Piece `ctl`'s ends: the four select tracks south of y 15000 (x 6538, 6581, 6624, 6668; to y about
  16150-16190: `bl0`, `bl1`), where their drivers must be; **the gate group at `cdp4`'s bottom-left
  corner** (`cdp4` (continue), x 7550-7870, y 13640-14040): the box (7535-7580, 13903-13940) on which
  `cdp4_rst`'s poly ends (Ambiguity 9), the diffusion column under the wide metal x 7598-7650 with its
  contacts (7607,13718), (7607,13838) and the gate bands of sel1 (y 13677-13698), row y 13744
  (13750-13768), sel3 (13792-13812), row y 13852 (13862-13882), sel4 (13949-13973), sel2 (y 14004 on).
- Piece `lc9`'s rows east of x 7550: 240-290 px more of each to its pad at x about 7790 or 7835 (the
  pads are listed under the piece), and from there `bc1`'s 13 bus metals east (`bc1` (continue), or
  this package with its region extended to x 7860). Lines 2 and 3 south of y 15000 (`bl0`).
- Piece `e6`'s south ends: the six tracks from y 15000 on (x 5322 .. 5105; the follower's ends are in
  the Inventory): `bl0`'s ground and the left array's lower rows. Piece `p2`'s: `eof_w16213`'s track
  x 4822 from y 15000 on (follower: to (4823,16690)); `rst_n` east of `bl0`'s port (6450,15088).
  The metal jog that lies on the row y 15088 at x 5400-5500 is another net's track (x 5495 north,
  x 5410 south), not followed. The tracks x 4867, x 5365 and the wide metal x 4960-5010 of the west
  side are `bl0`'s, piece `h8`'s and a supply.
- s0's last 45 px: the track from (5451,15000) to the pad (5365,15042) and the poly row west of it
  (`bl0`, or this package if its region is extended to y 15060).
- The diffusion rows and the poly rows west of x 4780 (`larr` (continue)).
- The northern part (6450-7600 x 6750-10400). Seen from this run: `lc2_w9125`'s metal along y 9798 turns north
  at x about 6515 (`tools/follow.py 6480 9798 E --gap 16`: north on x 6514, seen to y 9532; its end not
  read), 28 px short of `rcs_e4`'s metal x 6552-6564 (`tools/textmap.py 6420 9770 6600 9870 4`: a dark
  edge, bare ground with red 128-160, a dark edge, in both chips: not joined, and the round-3 reviewer's
  view at 5x agrees; `tools/follow.py` at `--gap 16` jumps it going north from (6429,10426), and going
  north from (6126,10426) it steps from line 2 onto line 3 at y 9775, in `lc3`: ground bright in chip 2
  only, guide trap 30).
- The wide metal over row y 14870 (x 7378-7513, y about 14840-14905) with its limb x 7469-7513 north
  across row y 14827 (views `f10_e7400.png`, `review-10/r12_widemetal.png`): drawn by no package, not
  followed (believed supply; `bc1` (continue) has "the VSS plate at the foot of the s0 rail" nearby).
- The staircase metal over the two poly columns of pieces `fb`, `fa` (y 8704-8722 west of x 7135, a
  leg x 7140-7152, y 8748-8765 east of it): drawn by no package (`eofw` draws the one above it,
  y 8662-8680); the northern part.
- Pieces `fb` and `fa`'s ends: east of x 7550 the rows y 14870 and y 14827 to their pads at about
  (7836,14872), (7794,14826) and the metals from those pads (`bc1` (continue), with piece `lc9`'s seven
  rows). West of x 7060 the rows y 7214 and y 7171 are done (run 15, pieces `cb`, `ca`: the wires are
  `r8_b4_q` and `r8_b5_q`).
- The other lines of the diagonal bundle north of y 10400: the wire `busl` called x6906 is piece `xn` (run 14: it is `rst`);
  the lines x 7035, x 7078 and x 7121 are pieces `fc`, `fd`, `fe` (run 11); `clk_w`'s north end is
  piece `xm` (run 15: it is `clk_w`) and `trunks`' line has no tap between y 8995 and y 15000 (run 15).
  Nothing of the bundle is left.
- Pieces `fc`, `fd`, `fe`'s ends: `rcs_mv`'s track x 6971 south of y 15000 (follower: to (6970,15282),
  candidate (6971,15098): `bl0`), where its loads must be; `tc2_r5718`'s row y 14524 and `cur_eq_q_n`'s
  row y 14480 east of x 7550 (`bc1` (continue), with the nine rows of pieces `lc9`, `fb`, `fa`), and
  `tc2_r5718`'s north end (`tc2`: a poly row y 5718 east of x 8250); `cur_eq_q_n`'s row y 8863 east of
  x 7592: under the rail, then a poly to a contact pad (7835,8862), a metal north to a pad at about
  (7834,8645) and on (`cdp3` (continue); Ambiguity 18, with the correction to `cdp3`'s `db_b7`).
- Seen beside those pieces and drawn by no package (the northern part): a net from a pad (7317,8623)
  (its metal north on x 7317; follower end (7316,7992)) by a poly east along y 8615-8637 and south on
  x 7400-7418 to a pad (7405,8777), on which the staircase metal y 8757 ends, and a poly east along
  y 8770-8783 under `ck_out`'s track to a heavy-outlined box (7490-7547, 8753-8793) (views `g2_m.png`,
  `g2_c.png`); two pads (7419,7384), (7463,7343) with tracks north beside `tc2_r5718`'s track x 7511
  (`g9_o4.png`); the open poly column x 7352-7372, y 7380-7490, whose south end lies under
  `tc2_r5718`'s corner; a pad (7270,6905) 60 px east of `rcs_mv`'s corner (7208,6913) (`g9_c2.png`);
  the pad (6188,6955) at the west end of the metal y 6955, 45 px south-west of `rcs_mv`'s pad
  (`g3_w.png`); the wide metal x 7483-7535 over the rows y 14480 and y 14524 (`g9_rows.png`).
- Pieces `ga`, `gb`, `gc`'s ends: `lc1_w7780`'s row y 15218 east of x 7170 (seen as open poly under `ck_out`'s
  track to x 7260, toward `bc1`'s rail x 7292-7342, where `bl0` found the gate bands of other rows: `bc1`
  (continue) / `bc3`); the rows y 7258 and y 7300 west of x 6800 / x 6845 are done (run 15, pieces `cc`, `cd`:
  the wires are `r8_b7_q` and `r8_b6_q`; `eof`'s metals of `rst_a` and `tl3_w3982` lie on them without contact); the
  rows y 14437 and y 14393 east of x 7550 (`bc1` (continue), with the eleven rows of pieces `lc9`, `fb` .. `fe`).
- Piece `gd`'s end: the row y 14350 east of x 7550 (`bc1` (continue), with the thirteen rows of pieces `lc9`,
  `fb` .. `gc`), where `rc_l3`'s load in the bottom-centre logic must be. Seen beside the piece and drawn by
  no package: the third pad (6190,6955) north of `bd1_n2`'s (6146,6997), the one run 11 saw at the west end of
  the metal y 6955 (`i1_nwpad.png`); the third staircase metal over the poly columns at y about 8625
  (`i6_col.png`); the pad (7403,14305) on the row y 14306 (`i11_east.png`; a contact is drawn on it by another
  package).
- Seen by the reviewer of run 12, south of `lc1_w7780`'s end pad: a pad (7100,15262), separate from it (ground
  between), drawn by no package.
- Seen beside them and drawn by no package: a pad (6690,8621) between `eof`'s pad (6645,8580) and `tla`'s
  (6730,8580), with a poly column north and a metal about x 6679 south (`h4_north.png`, `h5_npads.png`). Of the
  staircase metals over the three poly columns, `trunks` draws the one at y 8452 and `eofw` the one at y 8498;
  whether any package draws the third (y about 8540 west of x 6880) and the one over column 3 at y about 8625
  was not checked.
- `trunks`' line in the field (one line: x 6798 / arm y 13331 / x 6862): no tap between y 8995 and
  y 15000 (run 15, under piece `xm`). Its part south of y 15000 and its poly cross-unders are not
  checked here (R4 stays open for those).
- The ends of the through line the wire `busl` called x6820 = `clk_w` (pieces `x68`, `xm`): north, `lc2`'s metal x 5756
  at y 8067, on into `lc1` (its port there, not followed); south, `bl0`'s thin metal from the pad
  (6754,16217) on (its port (6754,17000); follower: a corner (6767,18040), east past (7417,18035)).
  (`rst` is done: piece `xn`, run 14, north; `bl0` run 5, south. The tracks east of them, x 6949
  and x 6992, are pieces `fb` and `fa`, run 10.)
- Seen beside piece `xn` and drawn by no package (the northern part): the track x 7036 over the row y 7388
  (the track `eof`'s notes have from the corner (7035,6957)); two rows under the metal x 7078 at y about
  7430 and 7474 (the first is the row under the row y 7388 on `k3_row7388.png`, which runs on east past
  x 7100); the pad (7031,7560) beside the metal is `bw`'s, drawn.
- The undrawn rows of the bands y 13300-13700 and 14050-14950 that these tracks cross (y 13417, 13548,
  13590, 13633, 13699, 14178, 14220, 14437, 14698 among them): their ends would confirm, from another
  direction, that none of the greenish crossings of run 7 is a tap.
  (Of these, y 14178 and y 14220 are lines 3 and 4 of piece `a6`, run 14, with y 14091, 14134, 14264, 14308:
  no pad between their west end pads and `bc1`'s contacts; y 14437 is piece `gb`'s row and y 14698
  piece `lc9`'s `rst_c`.)
  (Run 15: none of these is undrawn. y 13417, 13548, 13590 and 13633 are piece `ch1`'s channel-2 rows of
  s2, s5, s6 and s7 (y 13418, 13549, 13592, 13636), and y 13699 is piece `ctl`'s row of `rsel14_buf`
  (y 13701). This item is closed.)

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The four select tracks of piece `ctl` are driven by `sel`'s buffers: they are the read selects of R14-R17 (`regs` run 2: the tracks hop in poly at y 16168-16558 and turn east along rows y 18168-18299).
- The "two undrawn rows of other nets" y 13744 and y 13852 are, as read by `regs` (run 3, not drawn), the read selects of R13 and R12, tapped at (6492,13744) and (6450,13852) from the tracks x 6494 and x 6452. For Ambiguity 13: a contact at (7145,13728-13749) would put latch D's enable `ck_out` on a register read select.
- Lines 1-3 of piece `lc9` are the reset copy `rst_a` and the buffered pins RES and LPSTB; line 6 is `rst_c` (`eof` runs 10, 11, 13).

## Corrections (coordinator, from the handoffs of 2026-11-20)

- Ambiguity 9 and the port of `cdp4_rst` ("read as a buried contact onto its node diffusion, not drawn"): drawn in `trace/cdp4.txt` (`cdp4` run 2) as that reading; AMB-038 is resolved as (a). The tongue, buried contact and diffusion (`D 7540,13905:7590,13940`) reach about 20 px into this region and overlap the end of the poly `P 7462,13906:7532,13927`. The `?M 7556,13895 y13953` is still not seen in either metal shot.
- The undrawn rows y 13744 and y 13852 end east of x 7550 as gates 2 and 4 of the NOR that makes `cdp4_rst` (ports `rsel13_buf` (7550,13751), `rsel12_buf` (7550,13873) in `ports.d/cdp4.txt`): draw the rows onto them.
- Piece `kb`: `bus_eq_r15`'s driver is `cdp4`'s comparator of the bus lines with R15 (`cdp4` run 3); the diffusion band east of (7600,11109) is its match line.
- Piece `lc9`, "row ... 14784 to (7835,14784)": the pad's contact is at (7837,14784) and the pad's poly reaches x 7863 (`eof`, piece `ck6`). The row is driven from the east: `lc3_w9947` = NOT `eof_w15127` (`eof` run 15), so the port at (7550,14784) is an input of this field.

## Corrections (coordinator, from the handoffs of 2026-11-20, `bl0`)

- "Where the buffered RES and LPSTB pins go" (the survey of run 7): the two metals from the pads
  (6363,15132) and (6408,15176) go to the gates G4 and G2 of `bl0`'s gate group as surveyed, and the third
  pad (6320,15088) is another net's (`rst_n`). **The pins do not end there**: from each pad a poly row
  also runs east under the tracks to a pad ((6885,15130), (6929,15177)) and a track south to a pad
  ((6882,16170), (6928,16217)) (`notes/blocks/bl0.md`, piece `pe`).
- In the field's south-west corner two tracks are drawn by `bl0`, not by this package: x 4867 from a pad
  (4867,15675) north to a pad (4867,14436) (`lpstb_nres`, on west in poly along y 14436 into the left
  array), and nothing else. Seen there and not drawn: the track x 4909 from the pad (4909,15088) north
  (`rst_n`; by the follower to about (4908,10660)).

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- The two corrections above that asked for work are done: the rows y 13744 and y 13852 are drawn onto `cdp4`'s ports (run 8), and the track x 4909 is drawn (run 9, piece `p2`: it is `rst_n`).
- The register: Ambiguity 13 is AMB-039, resolved as a plain crossing by run 8's rows; Ambiguity 15 is AMB-044 (new, assumed a plain crossing).
- The five `@alias` lines of runs 8 and 9 at the end of `trace/busl.txt` go at the next refresh, when the names they gather are renamed (the master list's `rename` row has the pairs).

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Ports and "ends not read" at y 15000: all of these are read and drawn by `bl0` (2026-11-20). `rst` (6841,15000) ("follower ends (6839,16219), not read"): piece `w5`, to the gate of a pull-down on the light pen flag `lp_flag` at (7243-7278, 17549-17572): it clears the flag, so its north end (follower to (7078,8778)) is where to find what clears it (believed a read of R16/R17). `clk_w` (6754,15000), `rcs_mv` (6971,15000), `cdp3_cw_c7` (5322,15000): piece `w9`; the candidate (6971,15098) on `rcs_mv` is `rst_n`'s poly row, a plain crossing; `rcs_mv` has a real pad at (6966,15305) with a poly row east. `cdp3_cw_c6`..`cdp3_cw_c2`: piece `w10` (each onto a contact on a diffusion box and west as a diffusion wire into the left array). `mac7` (5451,15000) and `eof_w16213` (4822,15000) ("follower ends (4823,16690), not read"): piece `w11`.
- Piece `sr` (the track x 7209, out at (7187,15000), "follower ends (7100,16279), not read"): read and drawn by `tl4` (runs 11-12) through the bottom-centre logic onto `eof`'s row of the clock at (8396,17907): the net is the buffered clock, `ck_out`.
- "the net of the pads (7317,8623) and (7405,8777) with the staircase metal y 8757 and a box (7490-7547, 8753-8793)" (run 11, seen and drawn by no package): `cdp3` draws it (pieces `u1`, `ckb`; pads (7313,8625), (7400,8778)): it is the output of the clock inverter west of `cdp3`'s gate column, `clk_lc` = NOT `ck_out`, and its staircase line (y 8301-8757, x 6450-7400, nine corners) runs to `lc2`'s metal B at (6450,8301), the enable of latch C.
- Ambiguity 18 and the 8 px left between the row y 8863 and `cdp3`'s `?P`: `trace/cdp3.txt` is corrected (coordinator, 2026-11-20): `db_b7`'s metal starts at its contact (7833,9165), and `cdp3`'s `?P` (lengthened to x 7592) with the pad (7834,8862) is on `cur_eq_q_n`'s net. The 8 px are closed from `cdp3`'s side; `ports.d/busl.txt`'s line for (7592,8852-8874) can say so. The register entries are AMB-045 (Ambiguity 16) and AMB-046 (Ambiguity 17).

## Corrections (coordinator, from the handoff of `bl0` run 12, 2026-11-20)

- Ports at y 15000: six tracks at x 5496, 5540, 5584, 5627, 5671, 5714 (east of `mac7`'s at x 5451) are not in this block's ports or trace. `bl0` (run 12, piece `t6`) draws them from y 15000 south: `mac13`, `mac12`, `mac11`, `mac10`, `mac9`, `mac8`, each to a poly row into one of the left array's six lower rows. North of y 15000 they are undrawn: the follower runs each through one more staircase to an end at (5760,14092), (5803,14135), (5761,14177), (5804,14223), (5756,14261), (5799,14304), the y of `bc1`'s six poly lines (believed `mac8`..`mac13`; not read, the follower is not evidence for an end).

## Corrections (coordinator, from the handoffs of `eof` runs 28-35, 2026-11-21)

- Piece `ga`, `lc1_w7780`'s row y 15218 "(drawn to x 7170; it runs on east under `ck_out`'s track toward `bc1`'s rail)": drawn to its end by `eof` (run 34): gate 1 of the NOR `eof_w15262`, ending over field at x 7350, no contact under `ck_out`'s metal. The pad (7100,15262), 87 px south of the end pad (7100,15175) on the same x, is another net (`eof_w15262`; no metal between).
- Piece `vb` ("south on x 7383-7432 out of the region at y 15000"): drawn on by `eof` (run 35): at y 15024-15069 it turns west and becomes the ground rail x 7294-7342 of `bc1`'s west gate column.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- Piece `fe`, "a pad (7835,8862) whose metal goes north to (7834,8645)": drawn (`cdp3`, 2026-11-21): the end
  pad's contact is at (7834,8647), and its poly row runs east into the cluster beside row A (AMB-047).
- Not done, item 4 (the thin track x 4780 and the track x 4736 "from the north"): drawn by `eof` runs 37-38.
  The track x 4780 ends in the south on the pad (4778,17212), not "at about (4780,17190)", and is
  `eof_w15998`; it runs north to an arm at y 14159 onto the pad (4736,14155) (not (4737,14160); AMB-052), and
  the track x 4736 runs north from that pad to an end pad (4736,11292) through five more pads, each with a
  poly row west into the left array. The follower's candidates (4779,15224), (4778,15380), (4780,15482) are
  bars of rows crossed, not contacts. A second metal on the same track position starts 150 px south of
  (4778,17212) at another net's pad (4778,17365) (trap 33).
- The ports at x 4780 "into the left array": each row end now has its load (`eof` run 43): `cdp3_hw_c#` ends
  on a wide pass transistor gated by `eof_ga` = NOT `rcs_mv`; `mac0`..`mac7` on a strip with a second pass
  transistor gated by `eof_gb` and on west into the row.

## Corrections (coordinator, from the handoffs of `bc1`, `bc2` runs 3-5 and `tc1` run 12, 2026-11-27)

- The ports `r8_b5_q` (7550,14827) and `r8_b4_q` (7550,14870) are met by `bc1`'s: "poly row on east to a pad at
  about (7794,14826) / (7836,14872) (not drawn)" is drawn (`bc1` piece `s01w`; pads (7795,14828), (7838,14871)).
- The ports (7550,14393) (the wire `busl` called x6603, an alias of the wire `tl6` called p6101), (7550,14437) (`r8_b7_q`), (7550,14480)
  (`cur_eq_q_n`), (7550,14524) (`tc2_r5718`) and the rows y 14568 (`lc2_w9125`), y 14611 (`lc2_w9079`), y 14655
  (`r10_b6_q`) are met by `bc2`'s and followed east to their loads (`bc2` runs 3-5; R10).
- "Believed, not traced here: they are four outputs of R8": traced by `tc1` run 12: the wire `tl6` called p6101 = `r8_b6_q`,
  The wire `tl6` called p6143 = `r8_b7_q`, the wire `tl6` called p6187 = `r8_b4_q`, the wire `tc2` called m6404 = `r8_b5_q`.

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- Piece `gd` (`rc_l3`, line 14 of the staircase bundle; the port at (7550,14339-14361), "seen as poly to x 7630; not
  drawn"): the row runs on east as line 1 of the bottom-centre 13-line bus, drawn by `eof` (run 75, piece `rcl3`), to
  the row counter's line L3 and the data of `bc2`'s latch unit a. The port line says so now.
- "Line 5" where it carries `lc2`'s label w8450 (the clear), and `ports.d/busl.txt`'s two lines for it at (6256,10400) and
  (7550,14740): line 5 is **`lc2_w8907`** = NOT `lc1_w7170`, the ripple counter's clear. `eof` run 79 took `lc2`'s
  contact (5622,8910) out (commit 4f4b8aa8), which had joined the clear to latch B's data line, and renamed the two
  labels of line 5 in `trace/busl.txt`; the two port lines are renamed by the coordinator. This block's other line of
  that name (the diagonal from the end pad (5540,10165), the row y 10706, the track x 4822) is latch B's data line and
  keeps the name: it is one net with `eof_w16213` = NOT `rst_lat` through uncertain stretches (`?M`), driven from its
  south end, so its two port lines' directions are reversed (out at (5541,10400), in at (4822,15000)).
- The wire `busl` called x6820 / `clk_w` ("Neither end is in the region"; ends not identified): **the net is the CLK pin through two
  inverters** in the cell row by the CUDISP pad (`eof` run 80: `clk_w_n` = NOT `clk`, `clk_w` = NOT `clk_w_n`,
  firm). Its north end is the second gate of the NOR that drives `ral_stb` (`eof` run 78), reached through `lc2`'s four
  `?M` stretches of the thin metal x 5756; its south end is the driver, and a branch goes to two gates of `bc1`'s group
  (seen, not drawn). The port at (6754,15000) is `in`.

## Corrections (coordinator, from the handoff of `eof` run 81, 2026-11-30)

- Ports, `rst_cnt` (piece `hb`) P (6118, 6836-6858), "in (believed: the net's driver is not drawn, and every end
  east of here is a gate)", and Not done, "`rst_cnt`'s source: the row west of the pad (6146,6847)": **`in` is
  traced now.** `eof` run 81 (piece `gab`) draws the row on west under eight metals (no pad, no tap) to the end pad
  with a contact (5668,6847), the thin metal y 6849 to a plain corner (5341,6849) and `lc1`'s metal V5 south onto
  `lc2`'s pad (5127,8080), the output of gate 9 of the left-centre gate column: `rst_cnt` = NOT `lc1_w7990` (firm),
  the reset buffered. `eof`'s port P (6121,6847) meets this one (0 px, same name). The note of the port's line in
  `ports.d/busl.txt` is brought up to date; the metal port (7290-7300, 6848) is `out` as it was, no longer
  "believed".
- Where these notes cite AMB-017 ("the counters' `_m`/`_mb` pass gates and the RA force ..."): the entry is
  resolved; the line is low outside reset. The reviewer of run 81 did not re-read this package's wire east of
  (6146,6847).

## Corrections (coordinator, from the handoff of `eof` run 86, 2026-12-01)

- Piece `ha` ("What ... is is not ..."; the row of band H1's line "believed" to go east across the datapath): **band H1's line
  is R7's match, `rc_eq_r7`** (`eof` run 86, piece `h1e`; firm): from `wl`'s band H1 its poly runs north to
  (11984,6824) and east along y 6814-6834 onto `rdp1`'s row from R7's comparator.

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- The ports `rst_c` (7550,14685-14709) and `lc2_w8907` (7550,14728-14752) are met and drawn on by `eof` (run 108:
  lines y 14699 and y 14742 of `bc1`'s 13-line bus, end to end): "to a pad ... (not drawn)" no longer holds, and
  `rst_c`'s direction is `out` (`ports.d/busl.txt` corrected). Both rows are drawn 24 wide and are 18
  (y 14688-14706, y 14731-14749): geometry only, not changed.
- `cdp2_w6845` (the end pad (6189,6716)'s wire) is `rst_b`, and so is `ur`'s `sl_gab` (old name) (run 120): `lc1`'s metal of
  `rst_b` joins the thin metal y 6717 at a T (5300,6717).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- The wire this file calls `ck_a` from the counters to the top-centre logic is **`r7_b0_q`** (`mra` run 12, review round 11: bus lines B and C of the channel below row r3 step one track under the vss rail; `notes/blocks/mra.md`, "Run 12", U). It has gates and no driver in the trace. Piece `ya` and what follows from it (lines 422, 486, 493, 535, 536,
  1990, 2110, 2115, 2392, 2394, 2475, 2476) are its; the piece's geometry is not in question.
- `r3_hi_zero`'s driver ("After run 19"; line 511; the Ports row, line 2483) is traced: `r3_hi_zero` = NOR(`r3_b4_q`..`r3_b7_q`), firm (`amr` run 2,
  2026-12-12). The "second heavy-outlined box (11544,6520)" is the tie box of the band's load, the poly from the north its plate, and the
  "outlined areas south of it" are field.
- `r10_b5_q` and `r10_b6_q` east of x 7600 are driven by `cdp2`'s row C (piece `r10`): R10's bit 5 and bit 6. West, `r10_b5_q` is
  drawn to the pad (5536,7432) and on (`lc1` run 3): it is `r10_b5_q`.
- Ambiguities 17, 18 and the Ports row (7592, 8852-8874): the east end of the row y 8863 is the output `cur_eq_q_n` of the cursor match latch
  (`cdp3`, 2026-12-17; AMB-047). Only the 42 px under the rail, this file's `?P` at x 7550-7592, stay marked (AMB-046).

## Record: status by run (runs 1-19)

Moved here unchanged by run 20 (2026-12-19) from the head of the file and its Status section: the
paragraph each run wrote when it finished. The current state is the Status at the top.

Queue row `busl` of `notes/work-packages.md` (written busL until 2026-11-19): the wiring between the
left array (`larr`, rows end at x 4780) and the central datapath (`cdp3`, `cdp4`, from x 7600).
Claimed region: x 4780-7550, y 10400-15000 (the main part; the northern part 6450-7600 x 6750-10400
is not started). Coordinates are metal-shot pixels; images are in `cache/scratch/busl/`. Wiring only:
no transistor has been found in the field so far. Thirty-six pieces are drawn: `h8`, `ch1`, `lc9`, `ctl`, `d6`, `sr`, `kb`, `n2`, `x68`, `x69`, `r12`, `r13`, `e6`, `p2`, `fb`, `fa`, `fc`, `fd`, `fe`, `ga`, `gb`, `gc`, `gd`, `a6`, `xn`, `xm`, `ca`, `cb`, `cc`, `cd`, and six of run 16: `va`, `vb`, `vc` (supply metal), `ha`, `hb`, `hc`.
Pieces `d6`, `sr` and `kb` begin in the northern part (x 7180-7600, y 8795-10400), drawn there as far
as their pads or, for `sr`, the end of `eofw`'s metal; pieces `fb` and `fa` run through it from y 10400
to their end pads at (7120,7214), (7165,7170), and pieces `fc`, `fd`, `fe` (run 11) likewise, to `tl6`'s
port (6236,6350), `tc2`'s port (7533,6400) and the wide rail at (7592,8863), and pieces `ga`, `gb`, `gc` (run 12) to `lc1`'s port (6450,7780) and the end pads (6861,7257), (6904,7301), and piece `gd` (run 13) through the northern part and `lc1`'s strip to `tl5`'s port (5365,6350), and piece `xn` (run 14) to `lc1`'s port (6450,7388), and piece `xm` (run 15) to `lc3`'s port (6450,9990), and pieces `ca` .. `cd` (run 15) across the crossing field and up `lc1`'s strip to `tc2`'s port (6405,6400) and `tl6`'s ports (6365,6350), (6322,6350), (6282,6350), and pieces `ha`, `hb`, `hc` (run 16) in the band above the crossing field (y 6700-7560; `ha` on up `lc1`'s strip to `tl5`'s port (5453,6350)), and pieces `qc`, `qa`, `qb` (run 17) and `w6` (run 18: the six rows y 9578 .. 9796 from `lc3`'s ports at x 6450 to `cdp3`'s rows at x 7600) and `ya`, `yb` (run 18: from `tc2`'s ports (6492,6400), (6534,6400) to `bw`'s metals at (7421,7150), (7467,7150)); what is left of the northern part is listed under Not done.

Run 1 (richtw1's session, Claude Fable 5.2; 2026-11-19 13:50 to 14:00 +0100). Survey of the whole main
part, and one piece, `h8`, wiring only, no uncertain items:

- **The eight west outputs of the central datapath's register row H reach eight rows of the left
  array** (piece `h8`). Each `cdp3_hw_c#` (# = 7..0; `cdp3`: hw = NOT q1 of the 8-bit register row H)
  is drawn end to end across the field: a poly row west from `cdp3`'s piece at x 7600, a pad, a metal
  track south round one step of a staircase, a pad, and a diffusion row west to the array's edge at
  x 4780. The order is kept: c7 goes to the northernmost row (y 11338), c0 to the southernmost
  (y 14894); seven of the eight rows are 477 px apart, the array's row pitch.

Run 2 (richtw1's session, Claude Fable 5.2; 2026-11-19 14:16 to 14:29 +0100). One piece, `ch1`, wiring
only, no uncertain items:

- **`cdp4`'s eight channel-1 lines are its row C latch inputs, and each reaches a row of the left
  array** (piece `ch1`). For every slice # the poly row `mac(7-#)` (channel 1, x 7600, y 11878 ..
  12182) and the poly row `cdp4_in_s#` (channel 2, x 7600, y 13636 .. 13332: the data input of the
  8-bit latch row C, through the pass transistor gated by `bc1_ld_a`) are one net, joined in the field
  by a metal track between poly pads; and the same track has a pad on the east end of one poly row of
  the left array (s7 y 11488, s6 11922, s5 12442, s4 12984, s3 13397, s2 13874, s1 14351). s0's track
  leaves the region south at (5451,15000) and ends 45 px on, on the pad of the next such row
  (y 15042, in `bl0`'s region, not drawn). The two names are gathered by `@alias` in `trace/busl.txt`
  (one name, `mac#`, since the refresh of 2026-12-19).

Run 3 (richtw1's session, Claude Fable 5.2; 2026-11-19 16:30 to 16:42 +0100). One piece, `lc9`, wiring
only, no uncertain items:

- **The nine metal lines that leave `lc3` south at y 10400 run down the whole field as one staircase
  bundle and end at its foot on the poly rows of the bottom-centre logic's 13-line bus** (piece `lc9`).
  With `tla`'s metal of `rcs_e4` (the tenth and easternmost line, drawn in `trace/tla.txt`) the lines
  keep their order through two staircases (y 11491-11880 and y 12380-12772) and turn east along
  y 14916-14528, the westernmost lowest. Seven end on a poly pad (x 6320-6409) whose poly row runs east
  under the next thirty tracks: `lc2_w9125` on the row y 14567, `lc2_w9079` on 14611, `r10_b6_q` on
  14654, **`rst_c` (the input of the inverter that drives `lc1_w7170`) on 14697**, `lc2_w8907`
  (the ripple counter's clear) on 14740, **`lc3_w9947` (the ripple counter's clock, `lc3_w9947`) on
  14784**, and `rst_a` on 14914. The rows are drawn to the region's edge at x 7550; they run on
  240-290 px to pads at x about 7790 and 7835, the west ends of `bc1`'s 13 bus metals (seen, not drawn:
  `bc1`'s region). `res_b` and `lpstb_b` turn south instead (x 6366, x 6408) and leave the
  region at y 15000. No line has a pad or contact between y 10400 and its end.

Run 4 (richtw1's session, Claude Fable 5.2; 2026-11-19 17:02 to 17:20 +0100). One piece, `ctl`, wiring
only, one uncertain item (a metal over a box):

- **`cdp4`'s six control rows are followed across the field** (piece `ctl`). Each of the poly rows
  `rsel14_buf`, `rsel15_buf`, `rsel17_buf`, `rsel16_buf` (`cdp4`'s selects 1-4) (the selector's four select lines), `cdp4_rst` (the gate line of the
  pull-downs on the selector nodes) and `bc1_ld_a` (the strobe of the 8-bit latch row C) runs west from
  x 7600 to a pad with a metal track.
  - **The four selects come from the south.** Their tracks step west in one nested staircase
    (y 13073-13204) and run on south out of the region at (6538,15000), (6581,15000), (6624,15000),
    (6668,15000) (the follower runs each to y about 16150-16190, in `bl0`'s ground). On the way each
    runs through one more pad, the west end of a poly row that goes back east to the gate group at the
    bottom-left corner of `cdp4` (x 7560-7650, y 13650-14030, not drawn): `rsel14_buf` on the row
    y 13701, `rsel17_buf` on 13809, `rsel16_buf` on 13961, `rsel15_buf` on 14004. So each select is also
    an input of that group.
  - **`cdp4_rst` ends on that group.** Its track (x 7468) ends on a pad (7467,13897); a poly from the
    pad runs 70 px east, under one track, to a heavy-outlined box (7535-7580, 13903-13940) at the
    group's west edge, read as a buried contact onto the group's node diffusion (not drawn: Ambiguity 9).
    Believed: the group drives `cdp4_rst`, from the four selects among other inputs.
  - **`cdp4_ld` (old name) is `bc1_ld_a`**, the twin output of the bottom-centre strobe driver (`bc1`: `bc1_ld_a`
    = NOT `bc1_ld_n`, the same NAND as row D's strobe `cdp4_ld6`). Its track (x 7556) passes over the
    same box, where neither metal shot shows it for 51 px (drawn `?M`, guide trap 27), comes out
    south of it, turns west along y 13982 to x 7448 and runs south onto `bc1`'s metal at (7448,14050).
    The two names are gathered by `@alias bc1_ld_a cdp4_ld` (old name); `tools/unsure.py` lists the net as two
    pieces without the uncertain item.

Run 5 (richtw1's session, Claude Fable 5.2; 2026-11-19, after the run-4 handoff of 17:42 +0100). One
piece, `d6`, wiring only, no uncertain items:

- **The six data lines of `cdp4`'s 6-bit latch row D are the six "line g" rows of `cdp3`'s row A
  cells** (piece `d6`). Each poly row `mac(15-#)` (# = 2..7; x 7600, y 9123 .. 8907: `cdp3` follows it
  east to a contact on line g, which comes down from the large cell of row A in column c#) ends west on
  a pad of a staircase (x 7336 .. 7553). The pad's metal track runs south, steps 86 px west
  (y 9190 .. 9407), runs 4,300 px down the east side of the field with no pad or contact, steps 65 px
  west in a second staircase (y 13722 .. 13938) and becomes the metal that `bc1` draws from y 14040
  onto the contact of one of its six poly lines (y 14089 .. 14304). The order is kept: c2 goes to line 1
  (the foot of `mac13`), c3 to line 2 (`mac12`), c4 .. c7 to lines 3 .. 6 (`mac11` ..
  `mac8`, which `bc1` follows east only to x 8040; believed `cdp4_in6_s3` (old name) .. `s6`). Line 6 (c7) is the
  long track that the earlier runs met at x 7468 / 7511. The names are gathered by `@alias`
  (`mac#` canonical).

Run 6 (richtw1's session, Claude Fable 5.2; 2026-11-19 18:06 to 18:30 +0100). Two pieces, `sr` and `kb`,
wiring only, no uncertain items:

- **`ck_out` runs down the whole field** (piece `sr`). The metal that `eofw` left as an open end south
  of its corner pad (7446,8732) (net `ck_out` = the wire `lc1` called w7908, the enable of latch D, = `ck_out`,
  row 2 of the gate on `rst_ck`'s tap row) is one metal from there to the south edge of the region:
  south to y 8910, a diagonal south-west (the south-east line of the diagonal bundle) to (7209,9168),
  4,500 px south at x 7209 (the track west of piece `d6`'s line 1), the seventh step of the lower
  staircase (west along y 13680 to x 7145), three more jogs (y 14176, 14285, 14588) and out at
  (7187,15000). No pad or contact on the way. It runs on in `bc1`'s ground (seen at 1x, not drawn):
  south to y 15482, west to x 7103, south; the follower ends at (7100,16279).
- **`bus_eq_r15` comes from a diffusion at the foot of `cdp3`'s column 0** (piece `kb`). The poly row
  y 9450 (`cdp3`: the input of gate 1 of the NAND beside its row C) ends west of x 7600 on a pad
  (7554,9450); the pad's metal track runs 1,670 px south at x 7555 with no pad or contact and ends on a
  contact (7555,11118) on a diffusion pad, from which a diffusion band (y 11095-11127) runs east under
  column 0's VSS rail into `cdp3`'s ground (drawn to x 7600).
- Looked at and not this package's: **`wr_r15`'s row y 11837 does not enter the field**: west of
  x 7598 there is bare field at that height in both metal shots and the clean shot (view `b_ends.png`,
  3x); the row's west end is at about x 7603-7640 under `cdp4`'s metal x 7600-7645 (`cdp4` (continue)).

Run 7 (richtw1's session, Claude Fable 5.2; 2026-11-19 22:30 to 22:56 +0100). Three pieces, `n2`,
`x68` and `x69`, wiring only, no uncertain items: three of the six nested Ls at the selects' staircase (`rsel17_buf`'s,
`rsel16_buf`'s, these three with corners at y 13247-13376, and `trunks`' line between the last two).

- **The latch on R4's match drives the row counter's step logic: `rcs_e3` = NOT `bd1_n2`** (piece
  `n2`). `eof` had drawn `bd1_n2` (the output of `bd1`'s latch on `rc_eq_r4`) from the latch to this
  region's south edge at (6711,15000), and the track that leaves the region north at (6775,10400) on
  to `tl5`'s bus poly x 5412, which is `bd1_n2`, the input of the inverter that makes `rcs_e3`
  (its pieces `n2w`, `n2n`; the join between them was the open `bd1_n2`). Between the two ports it
  is one thin metal: 1,753 px north at x 6711, east along y 13247, 2,847 px north at x 6776. No pad,
  no contact, no tap. The join holds without any uncertain item (`tools/unsure.py`, all files: the
  labels of `bd1_n2`, `bd1_k` (old name), `bd1_n2`, `bd1_n2`, `bd1_n2` are on one piece; only `bd1_q`,
  the load's tie in `bd1`, is apart, as before). The names are gathered by an alias (dropped at the rename);
  the renames are the coordinator's.
- **Two through lines** (pieces `x68`, `x69`): the tracks next east, on either side of `trunks`' line,
  cross the whole region with one step each and no pad or contact in it: `clk_w` (x 6820 north
  of its arm y 13290, x 6754 south) and `rst` (x 6906 north of its arm y 13376, x 6841 south).
  Neither end is in the region (follower: `clk_w` from (6817,9988) to (6754,16220);
  `rst` from (7078,8778) to (6839,16219)). `rst`'s arm lies for 65 px on the poly row
  y 13375 (`mac6`'s, piece `ch1`): no contact (below).

Run 8 (richtw1's session, Claude Fable 5.2; 2026-11-20 13:42 to 13:51 +0100). Two pieces, `r12` and
`r13`, wiring only, no uncertain items (registers lead group; item (2) of the Not done list):

- **The read selects of R12 and R13 cross the field, and each has one tap** (pieces `r12`, `r13`).
  `regs` had drawn `rsel12_buf` and `rsel13_buf` from `sel`'s buffers to this region's south edge
  at (6452,14990) and (6494,14990), and two tracks north of y 10400 onto the pads of `cdp3`'s
  read-gate rows `rsel12_buf` and `rsel13_buf`; the 4,600 px between were read by the follower and
  not drawn. Each is one thin metal, the two innermost Ls of the nest that the selects of piece `ctl`
  continue: `rsel12_buf` north on x 6452, east along y 12984, north on x 6516, east along y 12097,
  north on x 6690; `rsel13_buf` north on x 6494, east along y 13028, north on x 6560, east along
  y 12141, north on x 6733. So **`rsel12_buf` is the wire `cdp3` called gate_e** (the gate of the pass transistors that
  read row C onto bus N) **and `rsel13_buf` is the wire `cdp3` called gate_f** (row H onto bus N): R12 and R13 are read
  through `cdp3`'s rows E and F, now on drawn geometry with no uncertain item.
- **Each track has one pad in its lower run, the west end of a poly row into `cdp4`'s corner gate
  group**: `rsel12_buf` at (6452,13854) on the row y 13852, which runs east under thirty tracks and
  steps south at x 7528-7550 onto the group's gate row 4 (y 13873, `cdp4`'s `rsel12_buf`);
  `rsel13_buf` at (6495,13744) on the row y 13744, which runs straight into the block of gate row 2
  (`cdp4`'s `rsel13_buf`). With them the extraction gives, firm (`tools/unsure.py --equations`):
  **`cdp4_rst` = NOR(`rsel12_buf`, `rsel13_buf`, `rsel14_buf`, `rsel15_buf`, `rsel16_buf`,
  `rsel17_buf`)**: the selector's nodes are released only while one of R12-R17 is being read.
- The names are gathered by `@alias` (`rsel12_buf` with the open-join label of `cdp4`'s gate row 4 and the wire `cdp3` called gate_e; `rsel13_buf`
  with the open-join label of gate row 2 and the wire `cdp3` called gate_f); renamed by the refresh of 2026-11-20.
- One crossing is recorded as an ambiguity (15): the track x 6452 over `mac6`'s row y 13375 is
  dim and reddish in both chips for 18 px, without pad or ring. And Ambiguity 13 (AMB-039) has its
  second direction: the row y 13744 has its own driver, by a pad.

Run 9 (richtw1's session, Claude Fable 5.2; 2026-11-20 14:09 to 14:20 +0100). Two pieces, `e6` and `p2`,
wiring only, no uncertain items: everything that arrives from `lc3` at y 10400 west of piece `lc9`
(item (3) of the Not done list) and the staircase at x 5100-5700 (item (5)).

- **`lc3`'s six diagonal metals run down the west side of the field and out of it** (piece `e6`).
  `cdp3_cw_c7` .. `cdp3_cw_c2` (each from the pad of its crossing row in `lc3`) keep their order: each
  diagonal turns south (x 5691 .. 5474), steps west along its own arm of a nest of Ls (y 10928 ..
  10752) and runs 4,200 px south on its own track (x 5322, 5279, 5235, 5192, 5148, 5105) to the region's
  edge at y 15000, with no pad, contact or tap. The sixth, `cdp3_cw_c2`, has no arm: its metal ends on
  a pad (5473,10707), a poly goes on south and west along y 10750 **under the fifth line's arm** (no
  contact) to a pad (5102,10750), where its track starts. South of y 15000 the follower runs each to
  an end about 477 px (the left array's row pitch) below the last: (5326,15381), (5284,15859),
  (5239,16506), (5194,16981), (5151,17462), (5107,17938) (not read: `bl0`'s ground and below).
- **`rst_n` goes down the west edge of the field to `bl0`'s wide inverter: `rst_ma` = NOT
  `rst_n`** (piece `p2`). The poly that `lc3` leaves at (5475,10400) (from `rst_n`'s end pad
  (5473,10207)) turns west at y 10599, steps south-west along a diagonal and runs west as the row
  y 10663 to a pad (4907,10663); the pad's track (x 4909) runs 4,400 px south with no pad or contact
  and ends on a pad (4909,15087), the west end of the poly row y 15088 that `bl0` draws from x 5700
  east as `rst_n`. The last 88 px of the track and the row from the pad to x 5700 lie south of
  this package's region (in `bl0`'s, where no one had drawn them) and are drawn here to close the join.
  Firm (`tools/unsure.py --equations`: `rst_ma` = NOT `rst_n`).
- **`eof_w16213` has a second branch into the field** (piece `p2`): the poly that `lc3` leaves at
  (5541,10400) (from the end pad (5540,10165) of the metal that is also line 5 of piece `lc9`) turns
  west at y 10641, steps south-west and runs west as the row y 10706 to a pad (4822,10708); the pad's
  track (x 4822, the westernmost of the field) runs south out of the region at y 15000 (follower: to
  (4823,16690)), no pad or contact on the way.

Run 10 (richtw1's session, Claude Fable 5.2; 2026-11-20 15:33 to 15:45 +0100). Two pieces, `fb` and
`fa`, wiring only, no uncertain items: the two foot rows of item (7) of the Not done list and their
tracks, the next two Ls of the nest east of `rst`'s.

- **The foot rows y 14870 and y 14827 each lead 7,700 px north to a poly row at the top of the
  northern part** (pieces `fb`, `fa`). Each net is one wire with no tap between its ends: a poly row
  that comes in from the east at x 7550 (seen on east to a pad under `bc1`'s bus metals, (7836,14872)
  and (7794,14826), not drawn) and ends west on a pad ((6885,14871), (6927,14827)); the pad's metal
  track north (x 6885, x 6927); an arm 64 px east (y 13421, y 13463); 4,400 px north (x 6949, x 6992)
  out of the claimed region at y 10400 and on to a diagonal north-east in the bundle; a pad
  ((7121,8797), (7163,8842)); a **poly column** north under `eofw`'s staircase metals (no contact);
  a second pad ((7121,8627), (7164,8581)); a metal 1,400 px north (x 7121, x 7164) over six drawn
  rows of `bw` and `eof` (no pad on any); and an end pad ((7120,7214), (7165,7170)) on the east end of
  a poly row that runs on west into the crossing field (y 7214, y 7171; drawn 60 px, seen as poly to
  x 6720 and as a pale band under `eof`'s staircase arms west of that, not read).
- What they are is not known: neither end is drawn by any package. Named for their place, as the
  through lines of run 7: `r8_b4_q` (row y 14870) and `r8_b5_q` (row y 14827).

Run 11 (richtw1's session, Claude Fable 5.2; 2026-11-20 17:10 to 17:45 +0100). Three pieces, `fc`, `fd`
and `fe`, wiring only, one uncertain item (a poly row's last 42 px under a wide rail): the next three
Ls of the nest east of `r8_b5_q`'s, which are also the next three diagonals of the bundle north of
y 10400. Two of the three have a named net at their north end.

- **`rcs_mv` runs from the top-left logic down the whole field and out of it south** (piece `fc`).
  `tl6` had drawn `rcs_mv` (= NOR(`tl3_w4546`, `tl3_e4852`), the net whose inverse is term 1 of the row
  counter's step request) to a poly that leaves its region south at (6236,6350). That poly column runs
  on 550 px south under ten horizontal metals (no contact) to a pad (6232,6911); the pad's metal runs
  980 px east along y 6913 and 1,700 px south on x 7208 to a pad (7207,8625); a poly column goes on
  under the two staircase metals to a pad (7206,8798); from there the metal is the diagonal
  (7208,8908)-(7035,9081), the track x 7036, an arm y 13507 and the track x 6971, which leaves the
  region at (6971,15000) (follower: on to (6970,15282), not read). No pad, contact or tap on the way:
  it is a through line, 9,700 px, and its loads south of y 15000 are open (`bl0`).
- **`tc2_r5718` runs from the top-centre logic to a poly row at the foot of the field** (piece `fd`).
  `tc2` had drawn the line of its pad (7530,6324) (from a poly row y 5718 that comes in from the east
  past x 8250) to a metal leaving south at (7533,6400). It is one metal on south: x 7533, a 22 px jog
  west at y 7279, x 7511, west along y 7453, south on x 7360 to a pad (7357,8667); a poly column
  under the staircase metals to a pad (7337,8798); the diagonal (7338,8844)-(7078,9104), the track
  x 7078, an arm y 13550, the track x 7014, a jog east at y 14308 to x 7058, a jog east at y 14438 to
  x 7100 and a pad (7098,14525), the west end of the poly row y 14524 (the row on which `rcs_e4` ends
  88 px further west, on its own pad (7012,14522): two nets on one row line). The row is drawn east to
  x 7550; it runs on toward `bc1`'s bus pads (not drawn). No tap on the way.
- **A third wire of the same build, from under `cdp3`'s column 0 rail to the row y 14480** (piece
  `fe`, `cur_eq_q_n`): a poly row y 8863 that comes in from the east under the wide rail x 7550-7645
  (its last 42 px, under the rail, are drawn uncertain; it is **not** joined to `cdp3`'s uncertain row
  of `db_b7`, which starts 8 px further east: Ambiguities 17, 18) to a pad (7423,8863); a metal west
  to (7385,8862), the diagonal to (7122,9125), the track x 7122, an arm y 13594, the track x 7058, a jog
  east at y 14267 to x 7100, a jog east at y 14396 to x 7144 and a pad (7143,14481), the west end of
  the poly row y 14480, drawn east to x 7550. No tap on the way; one crossing is recorded as an
  ambiguity (16: the track over `rsel13_buf`'s row y 13744, dim in both chips, the same row as
  Ambiguity 13's).
- **Seen, for `cdp3`** (not drawn; Ambiguity 18): the row y 8863 runs on east of the rail as a poly to a
  contact pad (7835,8862), whose metal goes **north** to a pad at about (7834,8645); `cdp3`'s metal
  `M 7835,8850 y9414` south of that pad is not there between y 8880 and about y 9150, so the row's net is
  not `db_b7` (whose metal starts at the contact (7833,9165)).

Run 12 (richtw1's session, Claude Fable 5.2; 2026-11-20 20:02 to 20:20 +0100). Three pieces, `ga`, `gb`
and `gc`, wiring only, no uncertain items: the rows y 14480 (west part), y 14437 and y 14393 of the Not
done list with their lines, which are **three more lines of piece `lc9`'s staircase bundle** (lines 11,
12, 13, inside `tla`'s `rcs_e4`; a fourteenth, onto the row y 14350, is seen and not drawn).

- **Latch D's data `lc1_w7780` runs down the whole field to a pad south of it** (piece `ga`). `lc1` had
  drawn `lc1_w7780` (= NOT `lc1_w7733`, gate E1 of the left-centre cluster; the data of latch D, whose
  inverse is `lc_step`) on a poly row to its port (6450,7780), "seen to x 6710". The row runs on east
  under eight tracks (no contact) to an end pad (6819,7780); the pad's metal goes 500 px south on
  x 6819 and 46 px west along y 8282 to a pad (6773,8323); a poly column goes on south under the
  staircase metals to a pad (6774,8625); from there the metal is the diagonal (6775,8692)-(6602,8865),
  the track x 6602, an arm y 9886, the track x 6516 (through y 10400), an arm y 11923, the track
  x 6343, an arm y 12813, the track x 6278 and a run east along y 14483 to a pad (6364,14482), the
  west end of the poly row y 14480. The row runs 690 px east under thirteen tracks (no contact) to a
  pad (7057,14480) (the row's west part: its east part, from the pad (7143,14481) on, is
  `cur_eq_q_n`'s, with field between); the pad's metal goes south on x 7058, jogs east at y 14588 and
  runs south on x 7100 out of the region at (7100,15000) to an end pad (7100,15175), from which a poly
  goes south and east as a row y 15218 (drawn 70 px; it runs on east under `ck_out`'s track toward
  `bc1`'s rail x 7292-7342, not read). No tap in 9,300 px. So **the output of gate E1 has a load in the
  bottom-centre logic** besides latch D and the inverter that makes `lc1_w7862`.
- **Two wires of the same build beside it** (pieces `gb`, `gc`), each from the east end pad of a poly
  row of the crossing field at the top of the northern part to a poly row at the foot of the field:
  `r8_b7_q` from the pad (6861,7257) of the row y 7258 by the metal x 6861, an arm y 8320, a pad
  (6817,8408), a poly column, a pad (6818,8668), a diagonal, the tracks x 6646, x 6559, x 6386 and
  x 6322 (arms y 9928, 11967, 12857) and a run east along y 14440 to a pad (6407,14437) on the row
  y 14437, drawn east to x 7550; `r8_b6_q` from the pad (6904,7301) of the row y 7300 by the metal
  x 6905, an arm y 8364, a pad (6861,8366), a poly column, a pad (6861,8710), a diagonal, the tracks
  x 6689, x 6602, x 6430 and x 6365 (arms y 9970, 12010, 12899) to a pad (6365,14394) on the row
  y 14393, drawn east to x 7550. No tap on either. Neither end is identified: the rows y 7258 and
  y 7300 run on west into the crossing field (drawn 60 px), the rows y 14437 and y 14393 east toward
  `bc1`'s bus pads.
- **Seen, not drawn**: the fourteenth line (pad (6406,14350) on the row y 14350; tracks x 6408, x 6473,
  x 6646, x 6732; pads (6904,8669), (6904,8408); a metal east and north on x 6948 to a corner
  (6940,7042) and west along y 7042, the follower's end (6186,7042), beside `bd1_n2`'s y 7000).

Run 13 (richtw1's session, Claude Fable 5.2; 2026-11-20 20:53 to 21:05 +0100). One piece, `gd`, wiring
only, no uncertain item: the row y 14350 of the Not done list with its line, **the fourteenth and last
line of piece `lc9`'s staircase bundle inside `tla`'s `rcs_e4`**.

- **`rc_l3` runs from the top-left logic down the whole field to the bottom-centre bus** (piece
  `gd`). `tl5` had drawn the output of its strong inverter (`rc_l3` = NOT `tl4_w3113`, the input of
  `rcs_u3288`) on a poly column x 5365 to its port (5355-5375,6350), "out". The column runs on south
  under nine horizontal metals (no pad) to a bend (5367,6806), goes south-east as a 45-degree diagonal
  (x - y = -1439, the south-west one of the three diagonals of `lc1`'s bundle; the middle one is
  `eof`'s `bd1_n2`) and east as the poly row y 7041 under the crossing field's tracks (no pad) to an
  end pad (6188,7042). The pad's metal goes 760 px east along y 7043 to a plain L corner (6948,7043)
  (the south-most of three nested corners), 1,360 px south on x 6948 and 45 px west along y 8406 to a
  pad (6903,8408); a poly column goes on south under the staircase metals to a pad (6904,8669); from
  there the metal is the diagonal (6904,8756)-(6732,8928), the track x 6732, an arm y 10015, the track
  x 6646 (through y 10400), an arm y 12054, the track x 6473, an arm y 12943 and the track x 6408 to a
  pad (6408,14350), the west end of the poly row y 14350, drawn east to x 7550 (it runs on toward
  `bc1`'s bus pads). No tap in 11,000 px. So **the output of `tl5`'s strong inverter has a load in the
  bottom-centre logic** besides `rcs_u3288`'s gate, not read.

Run 14 (the loop's tracer, Claude Fable 5.2; 2026-11-20 23:50 to 2026-11-21 00:14 +0100). Piece `a6`, wiring
only, no uncertain item: the six tracks that `bl0` (run 12) found crossing y 15000 at x 5496-5714; and a
second piece, `xn`, wiring only, no uncertain item: the north end of the through line `rst`.

- **The six lines compared with R14 reach the left array's six lower rows** (piece `a6`). Each of the
  bottom-centre logic's six poly lines (`bc1`'s lines 1-6, y 14089 .. 14304; piece `d6`: they are
  `mac13` .. `mac8`, line g of `cdp3`'s row A, and the data of `cdp4`'s 6-bit latch row D) runs on
  west of `bc1`'s contact as one straight poly row, 1,250 px under about thirty tracks with no pad, to a
  west end pad (x 5757 for lines 1, 3, 5; x 5800 for lines 2, 4, 6). The pad's thin metal is one of six
  nested Ls: west (lines 1-4), south on x 5584 .. 5801, 87 px west along y 14441 .. 14656 and south on
  x 5497 .. 5714 to the region's edge at y 15000, where `bl0`'s piece `t6` draws it on to the pad of one
  poly row of the left array. The order is kept: **`mac13` = the wire `bl0` called w18081** (the array's lowest row,
  y 18081), `mac12` = the wire `bl0` called w17603, `mac11` = the wire `bl0` called w17126, `mac10` = the wire `bl0` called w16649,
  `mac9` = the wire `bl0` called w15999, **`mac8` = the wire `bl0` called w15522**. No pad, contact or tap between a row's two
  ends or on its L. The names are gathered by `@alias` (`mac#` canonical); the renames are the
  coordinator's.
- With pieces `ch1` and `d6` this makes **fourteen lines, each on one poly row of the left array**:
  `mac0` .. `mac7` on the rows y 11488 .. 15042 and `mac8` .. `mac13` on the rows y 15522 ..
  18081, the same fourteen that the central datapath compares with R15 and R14 (`bus_eq_r15`,
  `g_eq_r14`) and latches in `cdp4`'s rows C and D. Firm for the wires; which end drives is not traced
  (no transistor in the field; believed the array's rows: the memory address).

- **The light pen flag is cleared by `rst` itself** (piece `xn`). The through line `rst` (piece
  `x69`; `bl0` run 5 drew its south end to the gate of the pull-down that clears the flag `lp_flag`) is,
  north of y 10400, the same build as pieces `fb` .. `fe`: the track x 6906, a diagonal to a pad
  (7077,8755), a poly column north under the two staircase metals (no contact) to a pad (7077,8495), a
  thin metal 1,100 px north on x 7078 over eight rows (no pad on any) and an end pad (7076,7388),
  the east end of a poly row that runs west under twelve tracks (no pad) to `lc1`'s port (6450,7388):
  the row of `rst`, the output of `lc1`'s gate 3 (`rst` = NOR(`lpstb_b`, `res_b`), firm there). With it
  the extraction gives, firm (`tools/unsure.py --equations`): **`lp_flag` = NOT((`bl0_w17337` AND
  `lp_q3`) OR `bl0_w17440` OR `rst`)**. No pad, contact or tap in the 9,300 px between `lc1`'s port
  and y 15000. The two names are gathered by an `@alias`; the rename is the coordinator's.

Run 15 (the loop's tracer, Claude Fable 5.2; 2026-11-21 00:39 +0100 on). First the head of the Next list,
"the bands y 11850-12150 and below (the undrawn rows)": **there is none; the main part is drawn but for
supply metal and one short poly row** (below). Then piece `xm`, wiring only, no uncertain item: the north
end of the through line `clk_w`; and a check of `trunks`' line in the field (re-read item R4).

- **No undrawn row or signal track is left in the main part** (x 4780-7550, y 10400-15000). Three checks:
  (1) the new `tools/busl_mdrawn.py` lists the metals along a cut (both chips pass the follower's metal
  test) with the trace item that covers each: along rows every 60 px from y 10420 to y 14990 (x 5030-7560)
  and along columns every 50 px from x 4800 to x 7550, the only metals that no package draws are the wide
  metal x 4955-5018 (the whole height; a supply by its width, not followed), the VCC metal x 5340-5390
  with its branch west along y 10600-10645 (run 9's item (3)), and the two wide metals over the foot rows
  at the lower right (x 7483-7535, y 14030-14850; x 7378-7513, y 14840-15000); (2) a mask of the chip-2
  stripped shot's poly colour minus every package's poly, diffusion and contact items
  (`cache/scratch/busl/l_left.py`, scratch) leaves nothing of row height but the row y 10560 at the top
  left (x 5110-5272: item (4) of Not done) and a patch at (6021-6057, 10704-10727) under piece `h8`'s
  track; (3) two views of the field south of y 11780 in the chip-2 stripped shot with every package's
  trace outlined (`l_s1.png`, `l_s2.png`, 0.46x): every row and every track of the bands y 11850-12150,
  12550-12900, 13300-13700, 14050-14300 and 14450-14950 carries an outline. The list of "undrawn rows"
  that Not done carried since run 7 (y 13417, 13548, 13590, 13633, 13699, 14178, 14220, 14437, 14698)
  was of rows drawn before or since: `ch1`'s channel-2 rows, `ctl`'s row of `rsel14_buf`, `a6`'s lines 3
  and 4, `gb`'s row and `lc9`'s `rst_c`.
- **the wire `busl` called x6820 is `clk_w`** (piece `xm`). The track x 6819 ends 410 px north of the region on a pad
  (6817,9991), the east end of `lc3`'s crossing row 10 (y 9990): `lc3` draws that row from the END pad
  (5646,9992) of its thin metal `clk_w` east to x 6450 (its port), and it runs on as one poly, 367 px
  under six tracks with no pad, to this pad. So the through line that `bl0` follows south from
  (6754,15000) to a pad (6754,16217) and on is the metal that `lc2` and `lc3` draw down from `lc1`
  through latch B's column (x 5756; no contact found on it in either strip). Wiring, no uncertain item;
  neither end is identified (north: `lc1`, the metal x 5756 at y 8067; south: `bl0`'s port (6754,17000)).
  The two names were gathered by an `@alias` line until the refresh of 2026-11-30 put the net on one name.
- **`trunks`' line has no tap in the field** (re-read item R4, the field's part: x 6798 from y 15000 to
  the arm y 13331, x 6862 from there to y 10400 and on to the diagonal at y 8990). Under the piece `xm`
  heading: no pad by the new `tools/busl_padscan.py`, no hole in the clean shot, six places read at 4x.

- **The four wires that end on the foot rows y 14827, 14870, 14437 and 14393 come from the top of the
  chip: they are `r8_b5_q`, `r8_b4_q`, `r8_b7_q` and `r8_b6_q`** (pieces `ca`, `cb`, `cc`, `cd`;
  wiring only, no uncertain item of this package). Pieces `fa`, `fb`, `gb`, `gc` (runs 10 and 12) had left
  each wire's north end as a 60 px stub of a poly row of the crossing field (y 7171, 7214, 7258, 7300).
  Each row runs on west as one poly, under the field's tracks and then for 220-330 px directly under one
  of `eof`'s four metal arms (the metals of `lpstb_b`, `res_b`, `rst_a` and `tl3_w3982` lie on these rows
  without a contact: trap 13), and turns north at its west end into a poly column: four nested Ls. The
  four columns (x 6410, 6367, 6324, 6280; 24 px wide, 43 px apart, the four east of `rcs_mv`'s column
  x 6237) run 770-950 px straight north under sixteen horizontal metals, with no pad on any, onto the
  poly ends that `tc2` and `tl6` draw to y 6400 and y 6350 from the pads (6404,6107), (6360,6152),
  (6318,6110), (6275,6152). So:
  `r8_b5_q` = the wire `busl` called x6992 (foot row y 14827), `r8_b4_q` = the wire `busl` called x6949 (y 14870),
  `r8_b7_q` = the wire `busl` called x6559 (y 14437), the wire `tl6` called p6101 = the wire `busl` called x6603 (y 14393).
  These are the four lines U11, U10, U9, U8 that `tl6` draws down its strip from the top edge of the
  top-left logic (y 2500-2625). **Believed, not traced here**: they are four outputs of R8, on their way
  to the bottom-centre logic. The wire `tl6` called p6101 is the wire `tc1` called bus2814 (`tlb`'s alias, through an uncertain item
  there), which `tc1` draws east to a poly at (8350,2898) in the nest of six lines at the top of `cdp1`'s
  row A (R8), between `r8_b1_q` (y 2857) and `r8_b4_q` (y 2984); `r8_b7_q` leaves `tl6` east along
  y 2530, where `r8_b7_q` (the next line of that nest, (8350,2941)) arrives from the west at
  (6750, 2520-2540) (350 px between the two ends are drawn by no package); `r8_b4_q` and `r8_b5_q`
  leave east as metals y 2573 and y 2619 (not followed). The names are gathered by four `@alias` lines
  (the northern names canonical); the renames are the coordinator's.

Run 16 (the loop's tracer, Claude Fable 5.2; 2026-11-21 01:28 +0100 on). The leftovers of the Next list, in
its order. Six pieces, wiring and supply metal only, no transistor, no uncertain item; one join.

- **The supply metals of the main part are identified and drawn** (pieces `va`, `vc`, `vb`).
  - **The wide metal x 4953-5018 is VCC** (piece `va`). The foot of `lc3`'s middle rail (x 4924-4980, its
    `vcc`) widens into a band y 10597-10645 that runs east to the foot of `lc3`'s wide VCC metal
    (x 5340-5392): one metal, so the "VCC metal x 5340-5390 with its branch west" and the middle rail are
    one piece of VCC (the extraction's count of separate VCC pieces drops by one). The wide metal leaves
    the band south and runs down the whole field to y 15000 and on, over nineteen rows without a contact.
  - `lc3`'s west rail (VSS) ends at y 10645 in a foot that turns west and south (x 4645-4698), toward the
    left array's east edge (piece `vc`, drawn to y 10700). It is 124 px of bare ground away from `va`.
  - **The wide metal over the foot rows at the lower right is VSS** (piece `vb`): `cdp4`'s plate at the
    foot of its column 0 VSS rail (y 14022-14075) sends it south (x 7490-7537, then x 7468-7515) to a
    second plate (x 7383-7515, y 14852-14898) and on south at x 7383-7432 out of the region. The "two wide
    metals over the foot rows" of the Next list are this one metal. It is **not** joined to `bc1`'s VCC
    rail RL2, whose top is 37 px south of the second plate with an open poly row between.
- **The wire `tl5` called w3461, the data of latch a of the top-left logic's fifth strip, is `rc_eq_r7`** (piece `ha`; wiring,
  no uncertain item). The "third diagonal of `lc1`'s bundle", the row y 6953 with its pad (6190,6955), the
  metal y 6957 and the track x 7035 of the Next list are one wire, and it ends on the pad (7031,7560) that
  `bw` drew as the west end of the line from the poly band H1 above the mid-right array's counters
  (`rc_eq_r7`; `bw`: "metal x 7025-7048, direction not followed"). From `tl5`'s poly end (5453,6350): the
  poly column x 5454 south under nine metals, a diagonal (x - y = -1309), the poly row y 6954 east under
  eight tracks to an end pad (6188,6956), a metal east along y 6957 over five vertical polys to a corner
  (7034,6957) and south on x 7034 over six poly rows onto `bw`'s pad. No pad or tap between the ends. The
  names are gathered by an `@alias`; the rename is the coordinator's. What band H1's line is was not
  known then (`notes/blocks/wl.md`: band H1 has a second end, a strap north at (11978,7000); R7's match since `eof` run 86, Corrections below).
- **`rst_b` runs on west of `cdp2`'s port** (piece `hb`): the metal y 6848 from `cdp2`'s pad
  (7335,6845) to an end pad (6146,6847), 1,190 px over seven vertical polys with no tap; the pad's poly
  row goes on west into `lc1`'s band: under eight tracks to a pad (5668,6846), whose thin metal runs on
  west along y 6849 to about x 5339 (read by the round-16 reviewer and checked; not drawn). And the metal north of it, y 6805
  (piece `hc`, `rst_b`): from an end pad (6189,6716) of a poly row from the west, south on x 6191,
  east along y 6805 to a pad (7380,6802) whose poly row goes on east; neither end is identified.
- **Nothing to draw** at five places of the Next list (each read; under the run-16 heading of the
  Inventory): the "poly row y 10560" is the ghost of `lc3`'s metal H5 over field; the top band's ninth
  row y 10317 is `regs`' `rsel13_buf` row, drawn; the spots (6021-6057, 10704-10727) and (4790-4850,
  14370-14520) hold a metal ghost and an open-field pocket; the small net at (7317,8623)-(7405,8777) is
  drawn by `cdp3` (`clk_lc`); the pads (7419,7384), (7463,7343) with their tracks are `bw`'s (`ck_a`,
  `r4_b0_q`, drawn to y 7150), the pad (7270,6905) is `eof`'s (`tc2_r5589`), and the third staircase
  metal at y about 8625 is `cdp3`'s `clk_lc` line.
- **Found and not drawn** (Not done has each with where it should go): a thin track on the region's west
  boundary, x 4780 (from a pad (4737,14160) on the left array's side south to about (4780,17190); run
  15's cuts began at x 4800, so its "no undrawn signal track" holds east of x 4800 only); two undrawn
  poly rows of the crossing field, y 7432 and y 7474, with a poly column x 7352-7372; the metals y 6373
  and y 6459 north of the northern part.

Run 17 (the loop's tracer, Claude Fable 5.2; 2026-11-21 02:25 +0100 on). The head of the Next list: its
items (a), (b) and line Q of (c) turned out to be three wires, drawn as pieces `qc`, `qa`, `qb`. Wiring
only, no transistor, no uncertain item of this package; one join.

- **`lc3_e9798` (old name) is `lc2_w9125`, the output of the gate that chooses between the ripple counter's
  fourth and fifth stages** (piece `qc`). The poly that `lc3` draws east to its port (6450,9537)
  (`lc2_w9125`: "poly south and east") runs on 60 px to an end pad (6514,9535); the pad's metal goes south
  on x 6514 over six poly rows without a tap, turns west at y 9798 and is `lc3`'s metal of `lc2_w9125`
  (line 9 of piece `lc9`). So the gate's output runs down the whole field to the foot row y 14567, toward
  the bottom-centre logic's bus. The wire is firm; that `lc3`'s poly is the gate's output rests on one
  uncertain item of `lc2` (how the output block joins node D, its Ambiguity 8), as on main. The names are
  gathered by `@alias lc2_w9125 lc3_e9798` (old name); the rename is the coordinator's.
- **Line Q is `r10_b6_q`, and it is the pad (6690,8621), the row y 7474 and the poly column
  x 7352-7372 of the Next list too** (piece `qa`): one wire of about 3,500 px from `lc3`'s metal end
  (6450,9756): a corner, the track x 6472 north, a step to x 6516, a diagonal to a pad (6687,8625), a
  poly hop north under three staircase metals to a pad (6687,8323), the track x 6688 with a step (y 8195)
  to x 6731 (line Q) and north to an end pad (6731,7474); the pad's poly row y 7474 east under twelve
  tracks, a poly column x 7362 north (under `tc2_r5718`'s corner metal) and a poly row y 7300 east, drawn
  to the region's edge x 7600. It runs on to about x 7885 and turns south there (seen, not followed: it
  enters `cdp2`'s claimed region). No pad or tap between `lc3`'s metal and x 7600. The net
  (this piece and piece `lc9`'s line 7) has no driver and no load drawn on it yet: one end is the foot
  row y 14654 east of x 7550, the other the row y 7300 east of x 7600.
- **The row y 7432 is a wire of its own, `r10_b5_q`** (piece `qb`): from the region's west edge
  (6450,7431) east under eighteen tracks without a tap, a poly column x 7318 north under `eof`'s metal
  x 7315 (no contact; 20 px of field between its top and `eof`'s pad (7313,7215)), and a poly row y 7256
  east, drawn to x 7600; it runs on to about x 7930 and turns south, outside piece `qa`'s L. West of
  x 6450 it lies under `eof`'s `rst_ck` arm and `lc1`'s `ck_out` metal (no contact, as their files say)
  and ends on a pad (5536,7432) with a metal from the west (`lc1`'s ground; not drawn). Neither end is
  identified. The two rows y 7256 and y 7300 are two more lines of the nest of poly Ls that `bw`'s
  `rc_stepreq_n` and `rc_eq_r7` rows belong to (believed: they go the same way, east across the datapath's
  top).
- **Found and not drawn** (Not done has each): the six poly rows `cdp3_cw_c7` .. `cdp3_cw_c2` run on east
  of `lc3`'s ports at x 6450 and no package draws them there (they were in no Next list); a wide metal
  x 7577-7617 over the rows y 7214, 7256, 7300 (`cdp2` (continue)); `tla`'s diagonal of `rcs_e4` south of
  its pad (6730,8580) is drawn 16 px west of its metal (same ends; geometry only).

Run 18 (richtw1's session, Claude Fable 5.2; 2026-11-24 14:06 +0100 on). Items 1, 2 and part of 4 of run
17's Not done list, three pieces, `w6`, `ya`, `yb`. Wiring only, no transistor, no uncertain item; eight
joins.

- **The six rows `cdp3_cw_c7` .. `cdp3_cw_c2` are the west outputs of R12's six bits** (piece `w6`). East of
  `lc3`'s ports at x 6450 each of the six poly rows runs straight on for 1,150 px, under twenty-three thin
  metal tracks without a pad, a contact or a tee, to x 7600, where `cdp3` draws it on east under its
  column-0 ground rail as a channel D track: `lc3`'s e9577 is `cdp3_cw_c7`, `lc3`'s e9621 `cdp3_cw_c6`,
  `lc3`'s e9665 `cdp3_cw_c5`, `lc3`'s e9708 `cdp3_cw_c4`, `lc3`'s e9750 `cdp3_cw_c3`, `lc3`'s e9793 `cdp3_cw_c2`
  (six rows enter, six leave, in the same order, with no step). `cdp3_cw_c#` = NOT `cdp3_c_c#_q1` is the
  west output of the register cell of `cdp3`'s row C in column # (R12 by its write strobe, marked in
  `regs`; column c7 holds data bit 0 and c2 data bit 5). With piece `e6` (the six lines' metals down the
  field), `bl0`'s six tracks and diffusion wires and `eof`'s piece `rj`, **each bit of R12 now reaches the
  upper pass transistor of the selector in one of the left array's six lower rows**: `cdp3_cw_c7` in row
  s8 (y 15372), then one row further south per column down to `cdp3_cw_c2` in row s13 (y 17931), as
  piece `h8`'s `cdp3_hw_c7` .. `c0` (R13) do in rows s0-s7. The names are gathered by six `@alias` lines
  (`cdp3_cw_c#` canonical; `eof`'s `eof_mxn_s8` .. `s13` are aliases of the `lc3_e#` names, a chain); the
  renames are the coordinator's.

- **the wire `tc1` called p4308 is `ck_a`, and the wire `tc1` called m6817 is `r4_b0_q`** (pieces `ya`, `yb`). The two polys that `tc2`
  draws south from its pads (6490,6108) and (6533,6152) to its ports at y 6400 run on south as two
  straight poly columns under seven horizontal metals (no tap) to two end pads, (6491,6759) and
  (6538,6717) (the "pad (6492,6760)" and "pad (6539,6719)" of the Not done list). Each pad's thin metal
  runs east (y 6762; y 6718) over field, over `eofw`'s poly column x 6843 and, for the last 380 / 420 px,
  lying on one of `fld`'s two poly rows (y 6756, `rc0_q_buf_n`'s; y 6712, `rc0_n`'s) without a contact, to a plain corner
  ((7424,6762); (7468,6718)) and south over the rows y 6802 .. 7300 onto the metal that `bw` draws from
  y 7150 down to its pad of `ck_a` (7419,7387) / of `r4_b0_q` (7466,7343): the "tracks x 7421 and
  x 7467 north of y 7150" of the Not done list are these wires. So the clock phase `ck_a` is the input
  of `tc1`'s inverter `tc1_o4280` (and is on `tl6`'s pad (6317,5000) and `tc2`'s nest), and the counter
  channel's bus line B is the gate of `tc1`'s cell D (`tc1_o2950` = NOT `r4_b0_q`). The names are
  gathered by two `@alias` lines; the renames are the
  coordinator's.

Run 19 (richtw1's session, Claude Fable 5.2; 2026-11-24 15:42 +0100 on). The two items of this package's
own left after run 18, and what they led to. Three pieces, wiring only, no uncertain item; one correction
to `trace/cdp2.txt` (a commit of its own):

- **The horizontal metal y 6459 is a link of `r3_hi_zero`'s line, which is drawn end to end** (piece `yc`):
  from `ur`'s pad (3968,6410) (the pad `tl3` found to be `r3_hi_zero`'s, "its poly leaves east, not drawn")
  7,700 px east, built like `amrw`'s line and `slbus`'s five beside it (poly row, metal, poly row, metal,
  poly row, a pad with a contact at each change; the third poly row is the third line of `cdp2`'s channel
  2), to a pad (11352,6455), a poly L under `ral`'s metal and a **buried-contact box (11703,6556) on a
  diffusion band that runs along the foot of `amr`'s slices and is drawn by no package**. No tap on the way.
  Every other end of the net is a gate (the select of `tla`'s selector `tla_w3417` and the inverter
  `tla_w3505`), so the band is where `r3_hi_zero` is driven (believed: the band is not traced).
- **the wire `busl` called y6805 is `rst_b`** (piece `yd`): the row y 6802 east of the pad (7380,6802) runs to the knot
  at x 7860, steps down to y 6845 and ends on `cdp2`'s pad (7987,6845), whose metal goes south to the pad
  (7878,8315) (an input of the cluster beside `cdp3`'s row A).
- **The row of `cdp2`'s pad (7335,6845) is `rst_cnt`** (piece `ye`): `cdp2` had drawn it straight on to the
  pad (7987,6845); the clean shot has field between (y 6845, x 7835-7847). The row turns south to y 6888,
  runs round that pad in a U, back up to y 6845 at x 8080, through channel 2 (its line "y 6844") to
  x 11050, south as an open poly column and, by an L corner, onto `wl`'s band H4, which is `rst_cnt` (the
  gate line of the 19 counter bits' reset transistors (`_m` to vss) and the force line of the RA latches,
  "source not traced"). So **`rst_cnt` comes from the west**: by piece `hb`'s metal y 6848 from the end pad
  (6146,6847), whose poly row runs on west into `lc1`'s band (to a pad (5668,6846) and a thin metal; not
  followed: Not done). Piece `hb`'s label is changed from `rst_b` to `rst_cnt`.

Full extraction with run 19: 2,514 nets (one fewer than run 18's 2,515: `rst_b` joins `rst_b`;
the west row leaves `rst_b`'s net and joins `rst_cnt`; `r3_hi_zero` lengthens), 4,831 transistors,
0 errors, 0 warnings; 972 of 1,430 equations firm and 109 nets joined only through uncertain items, both
as before; `rst_cnt` has its 43 gate loads as before. `rst_b` was and is on `tools/unsure.py`'s list
(`cdp2`'s `?M` over a node box, y 7087-7105, between its north and south parts): `rst_b` joins the
north part without an uncertain item. The package by itself: 85 nets, 0 errors, 17 expected warnings (the
sixteen of run 18 and `rst_cnt`, whose two pieces, `hb`'s metal and piece `ye`, meet on `cdp2`'s row).

Full extraction with run 18: 2,515 nets (eight fewer than main's 2,523: the eight joins), 4,831
transistors, 0 errors, 0 warnings; 972 of 1,430 equations firm and 109 nets joined only through uncertain
items, both as on main; none of the eight nets is among them (`tools/unsure.py`; `tools/unsure.py
--equations cdp3_cw_c7`: FIRM; `tc1_o4280` = NOT `ck_a` and `tc1_o2950` = NOT `r4_b0_q` depend on
uncertain items of `tc1`'s cells, as `tc1_o4280` = NOT `ck_a` and `tc1_o2950` = NOT `r4_b0_q` do on
main). The package by itself: 83 nets, 0 errors, 16 expected warnings (labels of one net on pieces that
meet in files not loaded then; the same sixteen as before this run).

Full extraction with run 17: 2,457 nets (as main: one more, `r10_b5_q`, and one fewer, `lc2_w9125`
with `lc2_w9125`; piece `qa` lengthens `r10_b6_q`'s net), 4,603 transistors, 0 errors, 0 warnings; 98
nets joined only through uncertain items, as on main, `lc2_w9125` among them as on main (through
`lc2`'s item; `lc2_w9125`'s two labels are now on that net's larger piece, with `lc3`'s poly);
915 of 1,358 equations firm, as on main. The package by itself: 75 nets, 0 errors, and sixteen warnings:
the fourteen of run 14 and two that `lc2_w9125` and `r10_b6_q` are each on two unconnected nets (the
new pieces meet piece `lc9`'s lines in `lc3`'s file, which is not loaded then).

Full extraction with run 16: 2,456 nets (as main: one more, `rst_b`, and one fewer, `rc_eq_r7` with
`rc_eq_r7`; `rst_b` lengthens `cdp2`'s net), 4,599 transistors, 0 errors, 0 warnings; VCC is 111
separate pieces (112 on main: the band joins two of `lc3`'s); 97 nets joined only through uncertain
items, the same 97 names as on main (`tools/unsure.py` before and after; `rst_b` is on that list
as on main, through `cdp2`'s own item; `rc_eq_r7` is not); 915 of 1,356 equations firm, as on main. The
package by itself: 72 nets, 0 errors, and the fourteen warnings of run 14.

Full extraction with run 15, pieces `ca` .. `cd`: 2,450 nets (four fewer than with piece `xm` alone:
the four joins), 4,594 transistors, 0 errors, 0 warnings; 96 nets joined only through uncertain items, as
on main, and the same 96 by name (`tools/unsure.py` before and after): `r8_b6_q` is on that list as on
main (its join to `r8_b6_q` is `tlb`'s, through an uncertain item there) and `clk_w` too (`lc2`'s
two stretches of the same metal north of `lc3`); no item of this package is uncertain in either. The
package by itself: 67 nets, 0 errors, and the fourteen warnings of run 14.

Full extraction with run 15, piece `xm`: 2,454 nets (one fewer than main's 2,455: `clk_w` with
`clk_w`), 4,594 transistors, 0 errors, 0 warnings. The package by itself: 67 nets, 0 errors, and the
fourteen warnings of run 14.

Full extraction with run 14: 2,455 nets (seven fewer than main's 2,462: the six joins of piece `a6` and
the wire `busl` called x6906 with `rst`), 4,594 transistors, 0 errors, 0 warnings; none of the seven nets is in
`tools/unsure.py`'s list; 914 of 1,354 equations firm, as on main (the flag's equation was firm with the
placeholder name and is firm with `rst`). The package by itself: 67 nets,
0 errors, and fourteen warnings: the two of run 9 and twelve that `mac13` .. `mac8` are each on unconnected
nets (piece `d6`'s tracks and this piece's rows meet on `bc1`'s contacts, in `trace/bc1.txt`, which is
not loaded then).

Full extraction with run 13: 2,456 nets (unchanged: the wire lengthens `tl5`'s net), 4,592 transistors,
0 errors, 0 warnings. The package by itself: 61 nets (one more: the wire, whose `tl5` end is not loaded
then), 0 errors, and the two warnings of run 9.

Full extraction with run 12: 2,460 nets (two more than without the three pieces, 2,458: `r8_b7_q`,
`r8_b6_q`; the third wire lengthens `lc1`'s net), 4,590 transistors, 0 errors, 0 warnings. The
package by itself: 60 nets, 0 errors, and the two warnings of run 9.

Full extraction with run 11: 2,455 nets (one more than main's 2,454: `cur_eq_q_n`; the other two wires
lengthen `tl6`'s and `tc2`'s nets), 4,579 transistors, 0 errors, 0 warnings; 96 nets joined only through
uncertain items, as on main. The package by itself: 57 nets, 0 errors, and the two warnings of run 9.

Full extraction with run 10: 2,455 nets (two more than main's 2,453: the two new wires), 4,579
transistors, 0 errors, 0 warnings. The package by itself: 54 nets, 0 errors, and the two warnings of
run 9 (`eof_w16213`'s two branches).

Full extraction with run 9: 2,453 nets (one fewer than main's 2,454: the wire `bl0` called w15088 is `rst_n`), 4,579
transistors, 0 errors, 0 warnings; 909 of 1,349 equations firm. The package by itself: 52 nets,
0 errors, and two warnings that `eof_w16213` is on two unconnected nets (its two branches, piece `lc9`'s
line 5 and piece `p2`'s poly, meet in `lc3`'s file, which is not loaded then).

Full extraction with run 8: 2,451 nets (main had 2,455: four joins, each wire with its `_u` end and
its read-gate row), 4,574 transistors, 0 errors, 0 warnings; 907 of 1,347 equations firm. The package
by itself: 44 nets, 0 errors, 0 warnings.

Full extraction with run 7: 2,379 nets (main had 2,378: two new through lines, one join), 4,351
transistors, 0 errors, 0 warnings; 849 of 1,279 equations firm, as on main (`rcs_e3` = NOT `bd1_n2`
depends on uncertain items, as `rcs_e3` = NOT `bd1_n2` did). The package by itself: 42 nets,
0 errors, 0 warnings.

Full extraction with run 6: 2,390 nets (unchanged: the two wires lengthen `eofw`'s and `cdp3`'s nets),
4,345 transistors, 0 errors, 0 warnings. The package by itself: 39 nets, 0 errors, 0 warnings.

Full extraction with run 5: 2,391 nets (six fewer: the six joins), 4,345 transistors, 0 errors,
0 warnings. The package by itself: 37 nets, 0 errors, 0 warnings.

Full extraction with run 4: 2,398 nets (one fewer: `cdp4_ld` (old name) and `bc1_ld_a`), 4,345 transistors,
0 errors, 0 warnings; 847 of 1,276 equations firm, as before. The package by itself: 31 nets, 0 errors,
0 warnings.

Full extraction with run 3: 2,399 nets (unchanged: the nine lines lengthen `lc3`'s and `lc2`'s nets),
4,345 transistors, 0 errors, 0 warnings. The package by itself: 25 nets, 0 errors, 0 warnings.

Full extraction with run 2: 2,374 nets (eight fewer: the eight joins), 4,290 transistors, 0 errors,
0 warnings. The package by itself: 16 nets, 0 errors, 0 warnings.

Full extraction with run 1: 2,382 nets (unchanged: the eight wires lengthen `cdp3`'s nets), 4,290
transistors, 0 errors, 0 warnings. The package by itself: 8 nets, 0 errors, 0 warnings.
