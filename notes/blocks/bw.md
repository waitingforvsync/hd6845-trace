# bw: bus field between the central datapath and the counters, and the lines that cross it

Serial work, started 2026-11-15 (run 1); run 2 2026-12-22. Trace: `trace/bw.txt`. Ports:
`ports.d/bw.txt`. Views: `cache/scratch/bw/`.

## Status

Wiring only, no transistors. `trace/bw.txt` holds the five poly lines that leave block `wl`
westwards (`r4_b0_q`, `r7_b0_q`, `rc_stepreq_n`, `rc_eq_r7`, `h_eq_r2`), each from `wl`'s row
at x 11045 to the pad where another package's metal takes it on; `rc_stepreq_n` end to end, to
the step gate's output in `tla`. Run 2 re-read all five against the photos (they had been drawn
in run 1 from views of about 2x and never reviewed), moved segments by up to 6 px onto their
measured centre lines (connections identical) and wrote the ports.

The bus field itself (x 10640-11480, y 6900-17200) has nothing of its own left to draw: every
metal and every poly row in it is drawn by the package whose wire it is (`wrs`, `regs`, `cdp4`,
`fld`, `wl`, `busl`), by the cuts listed under "Run 2: survey".

## Not done

Nothing is left in the package's region. (`wl` run 2, 2026-12-23, moved `rc_eq_r7`'s metal onto its body and
wrote `ports.d/wl.txt`: the first of the two things below is done.) Two things outside this file, for whoever opens those
files (handoff of run 2): `trace/wl.txt` line 322 draws `rc_eq_r7`'s metal from the pad
(11155,7078) about 10 px west of its body between y 7285 and y 7960 (the body is x 11108-11117;
the item covers x 11090-11110; same ends, geometry only), and some staircase diagonals of `wl`'s
and `regs`'s lines are drawn a few px off ((11167,8550), (11198-11217, 9225-9250), (11173,9275),
(11283,10525), (11289-11366, 14875)).

## The five lines from `wl`

They do **not** stop in the bus field. Each crosses it without a contact (clean shot: the
salmon band is unbroken under every vertical metal; the dark rings at the crossings are
the metal's margins), runs west as one of the lines of the central datapath's "channel 3"
(y 7830-8030, cdp2's notes), and four of them turn **north** at the channel's west end as
a nested bundle (x 7790-7930), bend twice (y 7560-7700 and y 7250-7480) and run west into
a crossing field of horizontal poly lines and vertical metals (x 6330-7700, y 7150-7700).
There each ends on a pad with a contact to one vertical metal.

Centre lines as measured in run 2 (the drawn poly is 18 wide on them):

| Line | Channel y | Route west of the channel | Ends on | Then (other packages) |
|---|---|---|---|---|
| `r4_b0_q` (bus line B's line: R4's bit 0) | 7844 | north at x 7921 to y 7560; west to x 7835; north to y 7344; west | pad, contact (7466,7343) | metal x 7455-7478 north: `busl` piece `yb`, to `tc2` |
| `r7_b0_q` (bus line C's line: R7's bit 0; run 1 called it `ck_a`, as `wl` did until `mra` run 12) | 7888 | north at x 7880 to y 7605; west to x 7791; north to y 7387; west | pad, contact (7419,7387) | metal x 7410-7432 north: `busl` piece `ya`, to `tc2` |
| `rc_stepreq_n` (row counter step request, active low) | 7931 | north at x 7837 to y 7649; west under the wide metal x 7725-7775 to x 7753; north under that metal to y 7430; west to x 7407; south to y 7519; west through the whole crossing field; north at x 6300 to y 7472; west | pad, contact (5838,7470) | (this file) metal x 5830-5852 north to a contact (5838,5585); poly west along y 5587 through a second crossing field to a contact (3518,5587); metal west and north (x 3272-3294) to a contact (3283,5238); poly east to x 3324, north to y 5018 and west onto the output box of the step gate, `tla`'s `B 3042,5012:3071,5049` |
| `rc_eq_r7` (band H1's line: R7's match) | 7975 | north at x 7792 to y 7694; west under the wide metal to x 7707; north to y 7474; west to x 7450; south to y 7561; west | pad, contact (7031,7560) | metal x 7025-7048 north: `busl` piece `ha`, to the data of `tl5`'s latch a |
| `h_eq_r2` (R2's match) | 8017 | does not turn; the row ends at the pad | pad, contact (8339,8015) | metal x 8330-8352 north: track c of `cdp2`'s row C, slice 1, to the HSYNC latch's set input (`eof` run 123) |

So the row counter's step signal is made in the **top-left logic**, by a three-input NOR
at (2975,5035) (`notes/blocks/tla.md`), and comes east on this wire to `wl`'s clock generator.

Two corrections to cdp2's notes on channel 3 (run 1): the four lines turn **north** at its west
end, not down; and the whole channel has been read in the clean shot from x 7950 to x 11040:
there is no contact on any of the five lines on the way.

## Run 2: survey of the bus field (2026-12-22)

Everything run 1's notes listed as not done had been drawn by other packages since. Checked with
three scans of the whole region, each of every trace file (no `TRACE`):

- **Vertical metals.** `tools/bw_cuts.py h 10640 11480 6900 17200 25` (413 row cuts, both chips'
  metal test): 4,841 runs, 25 not covered by a metal item. Seventeen of those are one metal,
  x 11108-11117 from y 7285 to y 7960: `rc_eq_r7`'s, which `trace/wl.txt` line 322 draws about
  10 px west of its body; the other eight are staircase diagonals drawn a few px off (Not done).
  The same with `--r 150 --g 110 --min 8` (dim metal): 5,320 runs, 75 uncovered, none forming a
  line but that one.
- **Horizontal metals.** `tools/bw_cuts.py v 6900 17200 10640 11480 40` (22 column cuts): 1,001
  runs, 51 uncovered, all edge slivers of vertical metals that the cut runs along (x 11120 beside
  the metal x 11113; x 11480 beside `wl`'s vss rail) or staircase corners (views `s2`-`s4`).
- **Poly and diffusion rows.** `tools/bw_prows.py 10650 11470 20 6900 17200` (42 columns): no
  uncovered row. The three places where three or more adjacent columns agree are blemishes on
  plain metals over field ((10890-10950, 6949-7006), view `p1`), the grey-khaki under the middle
  of the wide supply metal at (10650-10750, 14150) (view `p2`; trap 1) and three spots under the
  metals x 10895-10940 whose colours are those of the rows 15 px above and below (`tools/px.py
  row`). Control: the rows `rc0_n` and `rc0` (y 7441-7462, 7486-7508) are found on every column
  from x 11030 to x 11270.
- `wl`'s "bus line D's contact (11656,9317) and G's west end": drawn (`trace/wl.txt` lines 27-28
  and 403-404, `trace/mra.txt` lines 1090, 1093; view `dg1`). Band H4 (`rst_cnt`) west of
  x 11040: drawn (`busl`, piece `ye`). `rc0_n`'s and `rc0`'s metals at x 11022 and `wr_r10`'s at
  x 10893: drawn (`fld`, `wrs`).
- **R72** for this file: `tools/busl_cland.py bw` lists none of its eight contacts; each lies on
  a poly pad at the end of this file's own wire, none on a lone box.

Limits of the scans, as their docstrings say: a metal that is dark over what lies under it or
that only one chip shows is not found; an open diffusion is not found by the row scan.

## Run 2: the five routes re-read (2026-12-22)

What decides each route, and the measurement:

- **Channel 3, x 7950-11040: no row changes track under a metal (trap 10, R74).**
  `tools/bw_rail.py h X0 X1 7815 8050 --step 4` across each of the 13 metals of 30-45 px that
  cross the channel (x 8381-8423, 8598-8641, 8773-8815, 8989-9032, 9173-9205, 9380-9421,
  9552-9594, 9776-9811, 9942-9979, 10159-10200, 10332-10375, 10548-10591, 10723-10758) and the
  six thin metals of the bus field's west edge (x 10800-11033): on every cut under the metal the
  clean shot has the same five salmon bands, centres 7844, 7888, 7931, 7974, 8017 (+-2), 11-16 px
  wide; 222 cuts in all. Extra bands appear only at y 8042 (another row, south of the channel) and,
  under the middle of the metal x 10159-10200 on two cuts (x 10181, 10185), 10-11 px at y 7861 and
  y 7995 (the grey-khaki of a wide metal's middle, trap 1: not on the cuts beside them). In the
  open the rows are plain orange bands (views `c1`, `c2`). `h_eq_r2`'s row is absent west of its
  pad: under the metal x 7989-8031 the cuts show four rows.
- **The bundle, x 7690-7960.** `tools/bw_rail.py v Y Y 7690 7960 --open --who` at twelve heights
  and `h X X 7300 8000 --open --who` at nine columns: at every cut each band is covered by the
  item it should be and the count is right (four legs at y 7720-7800: x 7793, 7837, 7881, 7920;
  then 7706 / 7753 / 7792 / 7835 after the first bend), so the four nested lines keep their
  order through both bends. View `n1`; overlay `ov1`.
- **The two hops under the wide metal x 7725-7775** (`rc_stepreq_n` north on x 7753 from y 7649
  to y 7430; `rc_eq_r7` west along y 7693): clean shot, `tools/bw_rail.py v Y Y 7690 7800` at
  twelve heights and `h X X 7400 7730` at eight columns: one salmon leg x 7753 (12-14 wide) on
  every cut from y 7440 to y 7640, entered from the east at y 7648 (cuts x 7760, 7772) and left
  to the west at y 7430 (cuts x 7724, 7736); one row y 7693 on every cut x 7724-7772. Neither
  touches the other (the leg ends at about y 7655, the row's north edge is at y 7687).
- **The knot x 7300-7490, y 7405-7555** (view `k1`, four shots at 3.3x): `rc_stepreq_n` comes
  west along y 7430, turns south at x 7398-7416 and west again along y 7519; `rc_eq_r7` is the L
  inside it (x 7441-7459). West of the leg an open pocket of field (x 7373-7398, y 7470-7505)
  lies between it and another net's poly L (the row y 7463-7483 that turns north at
  x 7352-7372 under a metal).
- **The crossing field, row y 7519, x 6300-7400** (views `x1`, `x2`): no vertical metal widens
  into a pad on the row; the row is unbroken salmon under each. At x 6291-6309 it turns north to
  the row y 7472. On that row a horizontal metal of another net lies on the poly from x 5967 to
  x 6173 and turns away at both ends without a pad, a ring or a hole (view `w1`; trap 13).
- **The metal x 5841, y 5571-7484.** `tools/tl5_tracks.py v 5841 5560 7490`: no stretch of 25 px
  without metal in both chips; the longest, y 6701-6732, is where it crosses the poly row
  y 6704-6722, over which all three metals of that field are dark in both chips while the clean
  shot keeps its protected salmon under each (view `m1`). Clean-shot holes only at its two end
  pads. `tools/eof_marm.py v 5841 5600 7450 --w 22`: no flank without an edge line (no arm); the
  same for the metal y 5588 (x 3300-3520) and x 3283 (y 5250-5580).
- **The row y 5587, x 3530-5830** (the second crossing field): `tools/bw_rail.py h 3530 5830
  5545 5630 --step 10`, clean shot and `--open`: found on 212 of 231 cuts, centre 5579-5593,
  median 5587; the 19 misses are single cuts at metal edges. Views `y1`-`y3`: the pads in this
  field are on the rows above and below (y 5545, y 5630), none on this row.
- **The west end** (views `e1`, `e2`): the metal L from the pad (3518,5587) is the outermost of
  the nested metals there; the poly from the pad (3283,5238) runs north under `tl2`'s metal
  x 3317-3340 and west along y 5018 onto `tla`'s box.
- **The eight contacts**: each is a pad at the end of a row with a ring and bright centre in the
  metal shot and a hole in the clean shot (`tools/px.py row Y X-16 X+16 4 acid1b,acid,acid1`:
  red about equal to green or under it at the centre, against the pad's salmon about 220/165/115
  beside it). (8339,8015) reads so on the column (`px.py col 8338 7980 8040 5`: 163/163/99,
  151/151/88 at y 8015-8020), 5 px south of where run 1 had its centre.

Geometry changed in run 2 (all between the same ends): the five channel rows moved 2-6 px south
onto their centre lines; legs x 7925 -> 7921, 7832 -> 7835, 7839 -> 7837, 7787 -> 7791,
7709 -> 7707; rows y 7436 -> 7430, 7477 -> 7474, 7471 -> 7472, 7345 -> 7344, 7562 -> 7561;
`rc_eq_r7`'s metal stub cut at the pad's ring (y 7590 -> 7576: no metal south of the pad);
`h_eq_r2`'s contact moved to (8339,8015). `tools/t.sh bw sameconn.py d296eef` and
`.venv/bin/python tools/sameconn.py d296eef`: both `connections identical`.

## Ports

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `rc_stepreq_n` | P | (3050, 5009-5027) | in | onto the output box of the step gate (`tla`) |
| `rc_stepreq_n` | P | (11045, 7922-7940) | out | onto `wl`'s row, to the row counter's clock generator |
| `r7_b0_q` | P | (11045, 7879-7897) | in | `wl`'s row from bus line C |
| `r7_b0_q` | M | (7410-7432, 7150) | out | metal north of the pad (7419,7387): `busl` piece `ya` |
| `r4_b0_q` | P | (11045, 7835-7853) | in | `wl`'s row from bus line B |
| `r4_b0_q` | M | (7455-7478, 7150) | out | metal north of the pad (7466,7343): `busl` piece `yb` |
| `rc_eq_r7` | P | (11045, 7966-7984) | in | `wl`'s row from band H1 |
| `rc_eq_r7` | M | (7025-7048, 7530) | out | metal north of the pad (7031,7560): `busl` piece `ha` |
| `h_eq_r2` | P | (11045, 8008-8026) | in | `wl`'s row from bus line G |
| `h_eq_r2` | M | (8330-8352, 7990) | out | metal north of the pad (8339,8015): `cdp2`'s track c |

`tools/ports.py --prefix bw`: the three metals meet `busl`'s and `cdp2`'s ports under the same
names; the east ends lie on `wl`'s rows (`wl` has no ports file); the extraction joins all ten.

## Ambiguities

None open. The metal that lies on `rc_stepreq_n`'s row y 7472 for 200 px (x 5967-6173) and the
dark stretch of the metal x 5841 over the row y 6704-6722 are described above with what decides
them.

## Review

(Run 1, 2026-11-15, was serial work before the review rule and had none.)

### Round 1: full review, run 2 (2026-12-22 12:55 +0000)

One fresh reviewer (Fable) for the batch of five wires, at commit 596972d4; 32 images in
`cache/scratch/bw/review-1/`.

Told to suspect: the channel rows under the wide metals (measured by the tracer with a text tool
on the clean shot only), especially x 10159-10200 and x 8381-8423, and the join onto `wl`'s rows;
the two hops under the metal x 7725-7775; the knot x 7300-7490; a tap in the crossing field on
the row y 7519; the corner at x 6300; the metal lying on the row y 7472; the dark stretch of the
metal x 5841 at y 6701-6732 and an arm or second contact along it; the row y 5587 (a break, a tap,
a step); the pad (3283,5238), the turn at x 3324 and the join onto `tla`'s box; every corner of the
nested bundle; which metal is on which of the pads (7419,7387) and (7466,7343); the pad
(7031,7560); the contact (8339,8015) and whether `h_eq_r2`'s row runs on west.

What it checked, and how:
- Channel 3, x 7940-11046: its own scan of the clean shot at every 2 px (five rows at y 7843 /
  7886 / 7930 / 7973 / 8017 throughout, no jog between tracks, no break); text maps of x 10140-10222,
  9160-9212 and 10990-11130 (field between the rows right across each metal, a straight join onto
  `wl`); the rows' colour uniform across all 13 wide metals (no diffusion under them); `h_eq_r2`'s
  row absent west of x 8345; its pad at 4x in three shots (ring, pits, hole; open field west of it).
- The bundle: both hops under the metal x 7725-7775 at 4x in three shots (the leg x 7745-7762 one
  salmon L; the rows 7344, 7387, 7694 straight across); every bend on two views; the count of poly
  legs in the chip-2 stripped shot at 15 heights.
- The pads (7419,7387) and (7466,7343): each metal on its own pad, both contacts exist, field
  between them and to the row below.
- The knot at 4x: the row y 7430 is the one that turns south to y 7519; field between it and the
  column x 7352-7372 (x 7384-7392), the pad above (y 7408-7416) and `rc_eq_r7`'s row (y 7532-7544);
  no contact of the crossing metal (solid poly in all three stripped shots).
- The crossing field, the corner x 6300 and the row y 7472: no pad on any metal, no hole under
  the metal lying on the row; 6-9 px of field to `lc1`'s pad (6297,7557), the pad (6250,7515) and
  the row south of the pad (5838,7470), in both chips.
- The metal x 5841: y 6701-6732 is no break (protected salmon in the clean shot); both flank gaps
  open along its whole length (no arm); holes only at the two end pads.
- The row y 5587: one row, no pad, uniform under the vss and vcc rails.
- The west end: the metal corner 10 px clear of `tla`'s pad (3240,5587); no contact under `tl2`'s
  metal; the row enters `tla`'s box through one band of 10-12 px, weaker than the box's
  field-facing frame, with no field colour in any of four shots.
- The pad (7031,7560): the contact exists and the metal ends at the pad.

Findings: none.

Not checked by the reviewer: eleven of the thirteen wide channel metals and the row y 5587 above
1.7x were read by text scans only; the poly's overlap inside `tla`'s box cannot be seen (the join
rests on the reading of trap 42); chip 1's fringed shot was used at two places only. Its note on a
neighbour's file: `tla`'s box `B 3042,5012:3071,5049` reads about y 5008-5042 (geometry only; in
the handoff).

Round 1 (at 596972d4): no findings.

## Corrections (coordinator, from the handoffs of 2026-12-23, evening)

- Geometry only, not changed (`tla` run 15, review round 19): `P 3290,5239 x3324 y5018 x3050 w=18`, the poly of `rc_stepreq_n`
  leaving the step gate's output box east, is drawn y 5009-5027 at the box; its edge lines are at y 5011 and y 5035 at
  x 3078-3088, so it is about 24 px wide there, centred on y 5023.
- `tla`'s output box named in "Run 2" is corrected there: `B 3042,5010:3071,5040`.
