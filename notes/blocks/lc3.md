# lc3: left-centre random logic, part 3 of 3 (x 4400-6450, y 9233-10400)

## Status

True after run 5 (2026-12-30 18:42 +0000, Matt Godbolt's cloud checkout, an agent on Claude Fable 5.2). **The strip is traced and has no
`?` item**: the gate pair (two inverters: `lc1_w7170` = NOT `rst_c`, `lc2_w9079` = NOT `r10_b5_q`), two stages of the
five-stage ripple counter (E4, a turned copy of `lc2_ff`; B0, the same four gates folded over both columns and drawn
by hand; stage W3 between them is `eof`'s), and the wiring east of them (track field, corner bundle, crossing field,
south bundle; no transistor). 40 transistors in this file's own drawing (4 in the pair, 18 in E4's copy, of which the top one is also in `lc2`'s
drawing, 18 in B0).
Run 4 was this strip's part of Re-read item R16: every gate, load and diffusion in the open (the pair, E4, B0 and
`eof`'s W3) re-read in the two chip-2 shots; **every connection is as drawn**, and two shapes of the cell `lc3_inv`
are corrected (the load's tie box, the band from the output box to the column; same nets). Run 3 read stage B0's five
uncertain diffusions at their own place (four firm, one removed). Run 5 was R11 for the strip: the six contacts
`tools/padjoin.py` lists in it (four of this file, two of `eof`'s stage W3) are as drawn, a pad on track A' and five
contacts under VSS rails drawn in overlapping pieces; one contact redrawn to its hole ("Run 5"). The texts of runs 1-2b are at the end of the file
("Record: the status texts of runs 1-2b").

## The counter: order of the stages (traced)

`lc2`'s west cluster is a flip-flop cell (`lc2_ff`, `notes/blocks/lc2.md`) and its copy turned 180 degrees. The
same four gates stand three more times directly south of them, in this strip:

| Stage | Where | Drawn as | Clock | Slave output (the next stage's clock) |
|---|---|---|---|---|
| B0 | x 4440-5480, y 9940-10580 | by hand: latch K west, gates K3, K4 turned east, five crossing rows (this file) | `lc3_w9947`, a poly row from the east | `eof_w9255` |
| W3 | x 4580-4990, y 9180-9960 | `@inst lc2_ff 0,780` (`eof`'s piece `ff3`) | `eof_w9255` | `lc2_w8475` |
| `lc2`'s first (the master) | x 4580-4990, y 8350-9190 | the cell | `lc2_w8475` | `lc2_w8298` |
| `lc2`'s second | x 4990-5450, y 8370-9200 | turned copy | `lc2_w8298` | `lc2_w9034` |
| E4 | x 4990-5450, y 9150-9945 | `@inst lc2_ff 254,716 rot=180 o=4826,8810` (this file) | `lc2_w9034` | `lc2_w9210` |

So the chain starts at the bottom, runs up the west column and down the east one. A clock enters a stage at the
end of its thin metal by gate K4 and the slave output leaves by track C at the other end. The two outputs that
`lc2`'s AND-OR-INVERT south of latch B takes are the last two stages': `lc2_w9125` = NOT(`lc2_w9034` AND
`lc2_w9079` OR `lc2_w9210` AND `r10_b5_q`). **Input identified, not logic changed**: `lc2_w9210` was "row 5's
metal, south into `lc3`"; it is E4's slave output (one metal from `lc2`'s pad (5341,9211) to E4's pads
(5343,9343) and (5343,9822)).

All five stages have the same clear (`lc2_w8907`, by tracks B and B') and the same gating of the slave by
`lc1_w7170` (tracks A and A').

Believed, not established: a divider by 16 or by 32 of whatever `lc3_w9947` carries, chosen by `r10_b5_q`, is what
a cursor blink of 1/16 or 1/32 of the field rate needs. Drawn in run 2b (section "The wiring east of the counter"): the clock's row
ends on a pad (6211,9948) of a metal that is `lc2`'s through line `lc3_w9947` four tracks further west (from
`lc2`'s east edge at (6450,9165)); the upper inverter of the gate pair drives `lc2_w9079` (so the two selects of
`lc2_w9125` are complements) and the lower one drives `lc1_w7170`.

## Stage W3 (x 4580-4990, y 9180-9960): `eof`'s piece `ff3`

Not drawn here (see Status). This package read it independently before the two drawings were found to be the
same (`findcell` 0.91; master and copy side by side in three bands, `mo_8390_*.png`, `mo_8650_*.png`,
`mo_8910_*.png`; `tools/railprof.py 4758 4796 9130 9960` against the master's `8350 9180`; tracks A, B and C by
`tools/tl5_tracks.py v`), and review round 1 checked it against the photos: the same instance, the same VSS
contact (4766-4769, 9211-9217), the same joins of tracks A, B and C. Nothing found that `eof`'s notes do not have.

## Stage E4 (x 4990-5450, y 9150-9945): `lc2_ff` turned 180 degrees

`findcell` 0.75 (centre 5082,9561). Placed as `@inst lc2_ff 254,716 rot=180 o=4826,8810`: a point (x,y) of the
master is at (9906-x, 18336-y). (First placed 6 px further east, as `findcell` gave it; review round 1 measured
its pads, contacts and thin metals 8-10 px west of that, the rows and nodes fitting either way; overlay
`e4s_metal.png`, 3x.) Checked on overlays at 2.5x in both shots (`p2ov_9150_*.png`, `p2ov_9560_*.png`);
`tools/railprof.py 5116 5152 9560 10000`.

Extraction: `lc3_w9774` = NOT(`lc2_w8907` OR `lc2_w9034` AND `lc2_w9210` OR `lc3_w9696`); `lc3_w9696` =
NOT(`lc3_w9774` OR `lc2_w9034` AND `lc3_w9644`); `lc2_w9210` = NOT(`lc3_w9644` AND (`lc3_w9696` OR `lc2_w9034`));
`lc3_w9644` = NOT(`lc1_w7170` AND `lc2_w9210` AND (`lc3_w9774` OR `lc2_w9034`)). `tools/unsure.py --equations`, as
for `lc2`'s stages: the second and third FIRM; the first DEPENDS for its clear term (the cell's uncertain
diffusion beside the rail) and the fourth DEPENDS on the cell's uncertain strip to its load.
(2026-12-12: all four are FIRM since `lc2` run 12 read the cell's five uncertain diffusions at its four placements,
this one among them; `notes/blocks/lc2.md`, "Run 12".)

- **Its top is what `lc2` drew by hand south of its east column** (`lc2`'s round 16: node `lc2_w9171`, the gate
  of `lc2_w9034`, the VSS contact (5124,9224), the strip x 5062-5078): that is this stage's gate K4, its lower
  node Z, its clock row and its VSS node. The two drawings lie on each other and extract as one transistor;
  `lc2`'s lines are left as they are (proposal in the handoff: delete them there).
- **Its clock** is `lc2_w9034`: `lc2`'s metal to the pad (5254,9208) lies on the copy's end pad and thin metal.
- **Its VSS contact** at the bottom of the column: ring (5137,9896), box x 5113-5160, y 9880-9923 (`e4bot.png`, 5x).
- **East rail**: x 5102-5150, with x 5086-5150 at y 9250-9300, x 5084-5162 at y 9395-9552 and a foot west to
  x 5084 at y 9925-9945 (`tools/textmap.py` rows at twelve heights; round 1).
- **Middle rail** x 4924-4980, y 9180-9970 (shared with stage W3; `eof` draws it too).
- **Track C'** (x 5334-5352): one metal from `lc2`'s pad (5341,9211) through the end pad (5343,9343) to the pad
  (5343,9822) of K1's row 2, where it ends (`tl5_tracks.py v 5343 9150 10420`: metal y 9206-9824; the 18 px
  without metal at y 9215-9233 is the pad's ring, as at the other pads: round 1 agreed).
- **Track B'** (x 5378-5394, `lc2`'s staircase line `lc2_w8907`): from `lc2` through the pad (5386,9735) of the
  clear row (`tools/textmap.py 5366 9706 5418 9760 3`) to its END pad (5386,9990) (stage B0's section).
- **Track A'** (x 5422-5438, `lc1_w7170`, `lc2`'s staircase line `lc2_w8474` (old name)): from `lc2` through the pad
  (5430,9298) of K4's row and **a second pad (5428,9428)** (`textmap.py 5404 9404 5456 9452 3`: a contact), whose
  poly leaves east along y 9418-9440 (read: it is the lower inverter's output row; not drawn yet), to its END pad
  (5428,10080) on stage B0's row.

## Stage B0 (x 4440-5480, y 9940-10580): the counter's first flip-flop, folded

Below stages W3 and E4 the same four gates stand once more, but split between the two columns: the cell's master
latch K (gates K1, K2) in the west column, 1561 px below `lc2`'s (`tools/findcell.py 4700 8400 4960 8780`: 0.89 at
4830,10151), and its slave gates K3 and K4 turned 180 degrees in the east column (`findcell.py 4700 8780 4960 9150`:
0.71 at 5083,10152; a point (x,y) of the master at (9913-x, 19117-y)). Half a cell cannot be placed, so the unit is
drawn by hand: the cell's lines moved to both places (scratch `mkbot.py`, `mkb0.py`), every item that differs read
on the photos and changed, and the wiring between the halves drawn new.

Checked: master beside this unit, both halves, clean shot and metal shot (`mow_8390_*.png`, `mow_8590_*.png` west;
`moe_8360_*.png`, `moe_8580_*.png` east, against `lc2`'s turned stage): the gates, loads, tie boxes and nodes are
the cell's; the differences are all at the ends of rows. Overlays of the finished drawing at 2.6-2.9x in both
shots (`b0_bw_*.png`, `b0_be_*.png`, `b0_ww_*.png`, `b0_we_*.png`). `tools/railprof.py 4758 4796 9940 10600`.
`tools/opendiff.py 4580 9940 5480 10600`: only the narrow green gaps between features.

**What differs from the cell**

- West, as in stage W3: K1's VSS node has one contact (4766,10000) (`tools/textmap.py 4744 9960 4812 10030 4`).
- West, new: row b of K2 does not come up a vertical poly from gate K4; it runs west to a pad (4517,10253) on a
  metal of its own. Track B (the clear) **ends** on the pad (4517,10166) of the clear row, 70 px north of that
  pad (`tools/tl5_tracks.py v 4517 8690 10420`: no metal y 10170-10248).
- West, new: K2's output box (x 4683-4730, y 10278-10310) sends its poly south, not west (`k2o_*.png`, 5x, three
  shots). Under the west rail south of K2's output node there is nothing until the crossing rows (field: greenish
  under the wide metal, `tools/px.py col 4777 10255 10400 6`).
- East: each row of K4 ends one track further east than in the cell: the clock row on a pad (5298,9990), the third
  row on a pad (5342,10036), the top row on a pad (5386,10122); the second row on the END pad (5428,10080) of
  track A' (`lc1_w7170`). The cell's two END pads at (5309,10037) and (5353,10121) are not there: the metals
  x 5292-5308 and x 5335-5351 pass over those rows (`tl5_tracks.py v 5300 9930 10600`, `v 5343`: 8-9 px bars
  only). K3's row d has its pad at (5257,10252), row c a pad (5298,10294).
- East: K4's output row (y 10192-10216) runs on east to x 5445 and turns south (not down a poly at x 5317-5335).
- East contacts, by `tools/textmap.py`: K4's VSS (5122,10008), box S (5150,10205), K3's VSS box (5131,10332).

**The wiring between the halves**: five poly rows cross under the west and middle rails south of the unit
(`railprof.py`: poly over field at y 10373-10392, 10412-10437, 10462-10481, 10499-10522, 10547-10567), each from
something in the west column to a pad east of the middle rail (`bsw_*.png` 3.4x, `bse_*.png` 2.6x, `bse2_*.png`
4x in three shots, `tl5_tracks.py h` along each row and `v` down each metal):

| Row | West end | East end | Carries |
|---|---|---|---|
| H1, y 10382 | the poly of K2's output box (south on x 4685-4707, then east) | pad (5059,10383); metal east and north (x 5248-5264) to the pad (5257,10252) of K3's row d | K2's output `lc3_w10201` |
| H2, y 10423 | pad (4671,10423) at the foot of the thin metal x 4641-4655 (K1's row 1, K2's row a) | pad (5015,10422); metal east and north on x 5292-5308: pad (5298,10294) of K3's row c, pad (5298,9990) of K4's clock row | the stage's clock `lc3_w9947` |
| H3, y 10467 | pad (4714,10467) at the foot of K1's output metal x 4598-4612 | pad (5059,10467); metal east to a pad (5299,10467); poly east and north (x 5335-5351) to the pad (5345,10336) of the metal x 5335-5351, which ends on the pad (5342,10036) of K4's third row | K1's output `lc3_w10123` |
| H4, y 10511 | pad (4671,10511) at the foot of track C (x 4554-4572) | pad (5015,10511); metal east to a pad (5256,10511); poly east and north (x 5383-5400) to the pad (5387,10296) of the metal x 5378-5394, which ends on the pad (5386,10122) of K4's top row | K3's output: the stage's slave output (stage W3's clock) |
| H5, y 10556 | pad (4714,10556) at the foot of the metal from row b's pad (4517,10253) | pad (5059,10556); metal east to a pad (5298,10557); poly east and north (x 5421-5445) to the east end of K4's output row | K4's output `lc3_w10210` |

Track C (x 4554-4572) is the metal that `eof`'s piece `ff3` draws south from stage W3's L (its port at y 9990): one
metal from there through the pad (4561,10077) of K1's row 2 to the foot at y 10511 (`tl5_tracks.py v 4562 8690
10420`, `v 4563 10230 10600`). So **this stage's slave output is stage W3's clock**. The net has no label in this
file: it is `eof`'s `eof_w9255`, and the full extraction prints it so now that `ff3` is on main (the package
by itself prints an `n` number; below it is written `eof_w9255`).

**Its clock** is on the metal x 5292-5308 and the thin metal x 4641-4655, joined by row H2: four gates and no
driver in the unit. From the pad (5298,9990) the poly runs on north (x 5292-5314) and east as a row y 9936-9958
(`ckn_*.png`, 8x): it crosses the track field and the crossing field under fifteen metals without a pad
(`cf_5470.png`, `cf_5960.png`, 2.6x, three shots) to a pad (6210,9945) on a vertical metal x 6200-6222, which
comes from the north and runs on south. Drawn to x 5480.

**The clear's track B'** (`lc2_w8907`) ends on a pad (5386,9990); its poly runs south (x 5380-5402) and east as a
row y 10022-10045, 12 px clear of the pad (5342,10036) of K4's third row (`tb_*.png`, 7x, three shots: a plain
gap x 5367-5378 between two outlines each rounded at its own corner; `px.py row 10036 5340 5420 3`). The row runs
east to a pad (6257,10035), whose metal x 6245-6265 runs south. Drawn to x 5480.

Extraction (`tools/t.sh lc3 netlist.py`):

- `lc3_w10123` = NOT(`lc2_w8907` OR `eof_w9255` AND `lc3_w9947` OR `lc3_w10201`)
- `lc3_w10201` = NOT(`lc3_w10123` OR `lc3_w10210` AND `lc3_w9947`)
- `eof_w9255` = NOT(`lc3_w10210` AND (`lc3_w10201` OR `lc3_w9947`))
- `lc3_w10210` = NOT(`lc1_w7170` AND `eof_w9255` AND (`lc3_w10123` OR `lc3_w9947`))

the cell's four equations, with `lc3_w9947` as the clock.

## The wiring east of the counter (x 5440-6450, y 9233-10400): no transistor

**What the gate pair does** (its two inverters were drawn in run 1; their wires are followed here):

- `lc1_w7170` = NOT `rst_c`. The lower inverter's output row (y 9418-9440) runs west from its box under the
  tracks x 5509-5527 and x 5465-5481 (no pad on either; both metals whole) to the second pad (5428,9428) of track
  A' (`gp_*.png`, 4x, three shots). Track A' is `lc1_w7170` (`lc2`'s staircase line `lc2_w8474` (old name)): **this inverter
  is the driver of `lc1_w7170`** (`eof`'s task (f)), the line that gates the slaves of all five counter stages,
  whose inverse `lc2_w8907` clears their masters and whose other inverse is `rcs_x1`. Its input `rst_c`: the
  metal x 5549-5571 runs south from the pad (5560,9470) to an END pad (5558,9882); the pad's poly is crossing row
  8, which ends on a pad (6298,9884) of the "fifth line" of the corner bundle (below): a metal that enters the
  strip from the east at y 9455 and runs on south.
- `lc2_w9079` = NOT `r10_b5_q`. The upper inverter's output row (y 9329-9351) ends on a pad (5517,9340) of the
  track x 5509-5527, which is `lc2`'s `lc2_w9079` (from `lc2`'s pad (5520,9081), row 3 of its AND-OR-INVERT). So
  that gate is `lc2_w9125` = NOT(`lc2_w9034` AND NOT `r10_b5_q` OR `lc2_w9210` AND `r10_b5_q`): **a choice
  between the counter's fourth and fifth outputs**, made by `r10_b5_q` (a metal from the north through `lc2`
  into `lc1`, not followed there). The same track runs on south to an END pad (5517,9838), whose poly is crossing
  row 7; that row ends on a pad (6386,9840) at the top of a metal x 6379-6393 that runs south.
  `lc2_w9125`'s own poly (x 5922-5944 from `lc2`) runs south to y 9537 and east along y 9526-9548, under the first
  metal of the corner bundle from x 6070 (`xp2.png`, 4x, three shots), and leaves east.

Equations on main: `lc3_w9432 (old name) = NOT rst_c` and `lc2_w9079 = NOT r10_b5_q` now print as `lc1_w7170 = NOT
rst_c` and `lc2_w9079 = NOT r10_b5_q` (**outputs identified; no logic changed**, no transistor added or
removed: `tools/sameconn.py 74d0d5a` lists only the three name joins and their consequences). Stage B0's four
equations keep the name `lc3_w9947` for its clock (the wire `lc2` called x6432 is its alias).

**The track field** (overlay `p6a_*.png`, 2.1x; `dg_*.png` 3.8x; `rn_*.png` 4.5x; `tools/tl5_tracks.py v` down each):

| Line | Path | Ends |
|---|---|---|
| `rst_n` | metal x 5465-5481 from `lc2`, straight south | END pad (5473,10207); its poly runs on south (x 5464-5486), drawn to y 10400 |
| `lc2_w9079` | metal x 5509-5527 from `lc2`, pad (5517,9340) (the upper inverter's output) | END pad (5517,9838), row 7 east |
| `rst_c` | metal x 5549-5571 south from the pad (5560,9470) | END pad (5558,9882), row 8 from the east |
| `eof_w16213` (latch B's data line; this block's own label of it was m5626) | metal x 5617-5635 from `lc2` over the pair, a step west at y 9600 to x 5595-5613, south to y 10078, west to x 5531-5549 | END pad (5540,10165); its poly runs on south (x 5530-5552), drawn to y 10400 |
| `clk_w` | metal x 5747-5765 from `lc2` over the pair, diagonal south-west (y 9555-9664) to x 5638-5656 | END pad (5646,9992), row 10 east |
| `vss` | the pair's rail x 5665-5711 | ends at y 9530 below its contact (5680,9505) |
| `vcc` | the wide metal x 5840-5890, diagonal south-west (y 9562-9713) to x 5689-5739, south to y 10103, diagonal south-west again to x 5340-5390 at y 10452, south | runs on south of y 10600; over stage B0's three polys with no contact (round 4) |

**The corner bundle** (x 6030-6450, y 9233-9830; `uc_*.png` 2.25x, `cb_*.png` 3.1x, overlays `xfo1_metal.png`,
`xfo2_metal.png` 1.95x; `tl5_tracks.py h` at seven heights over x 6230-6450 and `v` at nine cuts): `lc2`'s four
through lines each step one track west, turn west and run south four tracks further west; three more lines come
in from the east edge.

| Line | Enters | Step west | Turns west at y | South on x | Pad on it |
|---|---|---|---|---|---|
| `rst_a` | (6299,9233) | y 9280 to x 6255 | 9538 | 6082 | none |
| `res_b` | (6342,9233) | y 9322 to x 6299 | 9581 | 6125 | none |
| `lpstb_b` | (6386,9233) | y 9366 to x 6342 | 9626 | 6169 | none |
| `lc3_w9947` | (6430,9233) | y 9410 to x 6386 | 9669 | 6212 | (6211,9948): row 9, **stage B0's clock** |
| `rst_c` (the fifth line) | (6450,9455) | to x 6429 | 9712 | 6299 | (6298,9884): row 8, the lower inverter's input |
| `r10_b6_q` | (6450,9756) | - | - | 6342 | none |
| `lc2_w9125` | (6450,9798) | - | - | 6428 | none |

The metal runs on through each of the two pads (`xp1.png`, 4x: metal north and south of both), so
the wire `lc2` called x6432/`lc3_w9947` and `rst_c` also leave south. The vacated track positions north of each step read as
17 px "holes" in `tl5_tracks.py` ((6299,9298), (6342,9341), (6386,9385), (6428,9428)): open ground, not pads.

**The crossing field** (x 5480-6450, y 9560-10050): eleven poly rows under the vertical metals, all poly over
field (`tools/railprof.py 6160 6178 9550 10060`), with pads only at row ends (`tools/textmap.py` of each: bright
centre in a ring in both metal shots). `follow.py`'s contact candidates on x 6082 at y 9666 and y 9746 are not
contacts (`textmap.py 6060 9728 6106 9772 3 --acid`: metal whole in both chips, no ring, no pad; trap 15).

| Row | y | West end | East end |
|---|---|---|---|
| 1-6 | 9577, 9621, 9665, 9708, 9750, 9793 | pads (6037,9581), (5993,9623), (5950,9667), (5908,9711), (5865,9754), (5822,9797): the tops of six vertical metals (a staircase) | the east edge (`cdp3_cw_c7` ... `cdp3_cw_c2`) |
| 7 | 9838 | END pad (5517,9838) of `lc2_w9079`'s track | pad (6386,9840), metal x 6379-6393 south |
| 8 | 9880 | END pad (5558,9882) of `rst_c`'s track | pad (6298,9884) on the fifth line |
| 9 | 9947 | stage B0's clock pad (5298,9990) | pad (6211,9948) on `lc3_w9947` |
| 10 | 9990 | END pad (5646,9992) of `clk_w` | the east edge |
| 11 | 10033 | END pad (5386,9990) of track B' (the clear, `lc2_w8907`) | pad (6257,10036), metal x 6250-6264 south |

**The south bundle** (`sb_*.png`, overlay `p6b_metal.png`; `tl5_tracks.py h` at y 10100, 10200, 10300, 10398): the
six staircase metals (x 6038, 5995, 5952, 5909, 5865, 5822) turn diagonal south-west at y 10277, 10256, 10233,
10213, 10190, 10166 and cross y 10400 at x 5915, 5851, 5785, 5722, 5655, 5588; the others (x 6082, 6125, 6169,
6212, 6257, 6299, 6342, 6386, 6428) run straight on south of y 10400 (over `busl`'s rows from y 10361). The field
x 5950-6240, y 9250-9530 is empty.

## Run 3 (2026-12-12): stage B0's five `?D` items read at their own place; the old Not done 3-5

Stage B0 is the one place where the flip-flop is not a placement of the cell `lc2_ff` but a drawing by hand, so
`lc2` run 12, which read the cell's five uncertain diffusions at its four placements, did not cover it. This run
reads the same five items here by the same measurements (west column: the master's coordinates + (0, 1561); east
column: a master point (x, y) at (9913 - x, 19117 - y)). Four are firm, the fifth is not there. No net changed:
`tools/t.sh lc3 sameconn.py ccf4ed9b` and `.venv/bin/python tools/sameconn.py ccf4ed9b` both end `connections
identical` (one transistor fewer, 5,109 to 5,108: the second strip of K3's load lay in parallel with the load on the
same three nets). Full extraction 2,449 nets, 5,108 transistors, 0 errors, 0 warnings; `tools/unsure.py --equations`:
1,227 of 1,543 firm (1,225), 897 uncertain items (902); B0's four equations and `eof_w9255` are FIRM. Views in
`cache/scratch/lc3/`: `r3_col.png` (4x, three shots), `r3_k4s.png`, `r3_k3s.png` (4.5x, four shots), overlays
`r3_ov_col.png`, `r3_ov_east.png`; the measurements with their commands also in `cache/scratch/lc3/survey.md`.

### Piece `col`: the column west of the west rail is diffusion, and the clear's transistor is there

`D 4702,10005:4756,10101`, `D 4702,10125:4738,10195` (was `?D 4702,10131:4740,10195`), `D 4736,10179:4754,10193`
(new, the corner `lc2`'s review round 20 found at the master), `D 4702,10191:4756,10273`.

- **The column's own edge line at x 4700 is unbroken from y 10006 to y 10302** across the five rows and the bands
  between them. `.venv/bin/python tools/eof_edgepair.py 4700 4737 9991 10321 --layers metal,metal1,acid,acid1b`:
  the west line on 297, 295, 297 and 311 of 331 rows; in both metal shots on every row y 10006-10302.
- **On the bands (no poly) it is field west of the line and one plain diffusion from the line to the rail.**
  `tools/t.sh lc3 px.py row 10056 4684 4764 2 metal,acid1b` (and rows 10185, 10229): chip 2's metal shot 158-165 /
  154-165 / 73-87 west of the line (green at or over red) and 159-177 / 140-149 / 84-96 east of it (red over green by
  16-33), plain from x 4708 to the rail's edge line (x 4750-4754) with no line between; the clean shot's last 4 px
  before the rail are tan (147-183 / 116-154 / 72-104).
- **The bands class with diffusion** (trap 38's measure over the whole band, controls in the same call).
  `.venv/bin/python tools/eof_band.py h B12 4708 4746 10045 10073 Bclr_n 4708 4732 10131 10161 Bclr_s 4708 4732 10167
  10203 Bab 4708 4746 10215 10249 F12 4668 4694 10045 10073 Fclr_n 4668 4694 10131 10161 Fclr_s 4668 4694 10167 10203
  Fab 4668 4694 10215 10249 T_w 5163 5185 10137 10167 K4n1 5163 5201 10093 10127 K4n2 5163 5201 10049 10083 K3N 5175
  5203 10247 10292`, chip 2's metal shot, red minus green: the column's four bands +27.1, +21.6 (5 px), +25.6, +25.1;
  the same rows west of the line (field) +14.7, +12.3, +14.8, +13.3; bands of this stage's east column that are
  certainly diffusion (node T west of the rail, K4's two nodes, K3's node N) +38.2, +19.7, +21.1, +17.4. Chip 2's
  stripped shot separates less, as at the master (+12.5, -0.3, +5.7, +0.9 against +10.9, -6.2, +3.3, +1.0).
- **The clear's row crosses a neck.** `px.py row 10165 4670 4830 4 all`: the line x 4698-4702, the poly (178 / 111 /
  68), a second line at x 4738 (47 / 24 / 1; chip 1 37 / 20 / 12), then 8 px of poly over field (130 / 71 / 38, 149 /
  114 / 62; chip 1 144 / 76 / 35: orange) to the rail's edge. The second line is the neck's east edge:
  `eof_edgepair.py` finds it on y 10130-10177 (79 and 62 rows of the metal shots); `px.py row 10144` (the band north
  of the row) has it at x 4738-4740 (65 / 36 / 16), `px.py row 10185` (the band south of it) is plain to the rail:
  there the neck opens into K2's VSS node.
- **North of the row the neck joins K1's output node by a strip east of the output box.** `.venv/bin/python
  tools/lc1_mat.py metal r 4694 4762 2 10093 10199 2 --r 0` (single pixels; `metal1` the same): the box's interior
  x 4706-4716, y 10111-10129, its east ring x 4718-4728; **at x 4730-4732 every row from y 10097 to y 10145 reads
  103-184** (chip 1 107-151; chip 2's stripped shot, `lc1_mat.py acid r 4716 4748 2 10097 10149 4 --r 0`, 127-169 at
  x 4732), where the lines here read 30-65: no line crosses the strip between the node and the band above the row.
  The node's south edge line (y 10123-10129) is there only east of x 4738, where it turns south as the neck's east
  line. So the transistor is K1's output to VSS, gate `lc2_w8907`, W 36: as at the master.
- Not seen, as at the master: what lies under the rail's own edge line (x 4750-4754); the clean shot in the open
  part of the column is dark.

### Piece `k3s`: K3's load has no second strip (the `?D 4981,10281:5019,10312` is removed)

The strip would enter the VCC box under the middle rail on that box's east side, and that side is closed there.
`.venv/bin/python tools/lc1_mat.py acid1b r 4962 5000 2 10229 10321 4 --rot180` (and `acid1 r`): the box is tan to
x 4978; on rows 10277-10309 its east outline is a line at x 4982-4988 (clean shot 42-85; chip 1's other stripped
shot 9-45), and on the plate's rows, 10249-10269, the same columns read 149-197 (open), with only the poly's own
edge at x 4990-4994. The master by the same command (`lc1_mat.py acid1b r 4913 4951 2 8796 8888 4`): outline
x 4929-4933 on the upper block's rows, open on the plate's. **One difference from the master**: there 8-10 px of
pink field lie between the outline and the poly's edge; here the two lines are 8 px apart (x 4982-4984 and x 4990:
two minima with a bump of 75-85 between on rows 10285-10293, one band on the rows beside) and no field column is
resolved between them. What carries the reading here is the line at x 4982-4988 itself: present on the upper
block's rows, absent on the plate's rows 12 px south, in both chip-1 stripped shots (the metal shots show only the
rail's edge there). View `r3_k3s.png`.

### Piece `k4s`: the strip from node T to the plate of K4's load is diffusion

`D 5013,10097:5027,10147`. `.venv/bin/python tools/lc1_mat.py metal r 4995 5045 2 10065 10169 4 --r 0 --rot180`
(and `metal1 r`, `acid r`, `acid1b r`): one bright strip, x 5015-5021, on every row from node T's band (y 10149-10157)
to the open diffusion at the plate's foot (y 10085-10093): chip 2's metal shot 136-175, chip 1's 133-172, chip 2's
stripped shot 124-164 at x 5017, the clean shot a stripe x 5011-5013 of 106-154, **with no line across it at either
end** (the band's own edge beside the strip reads 29-68 at x 5025-5031, y 10141-10145). Classed over its whole width
(`.venv/bin/python tools/eof_band.py v -p strip 5009 5031 10105 10137`): chip 2's metal shot 146 / 130 / 75, red
minus green +15.9, running from +46 at x 5012 to -11 at x 5023 (trap 38: the two flanks); the stripped shot +31.1.
The class by colour is weaker here than at the master (+21.1): +15.9 lies between this stage's field bands (+12 to
+15) and its diffusion bands (+17 to +38). The reading rests on the unbroken strip with no edge line at either end
in four shots. Not seen: the strip's own edges against the two polys beside it, and what lies under the ringed box
at the head of the long poly (`lc2`'s Ambiguity 16 (b)).

### Piece `k3g`: K3's gate strip is a gate here too (read; the strip redrawn x 5072-5093 after review round 6, it was x 5075-5095)

`lc2` run 13 read K3's channel at the cell's four placements; here: `.venv/bin/python tools/lc1_mat.py metal r 5041
5117 2 10167 10313 4 --r 0 --rot180` (and `metal1 r`). E's two edge lines cross the strip: rows 10283-10287 are dark
right across from under the rail to x 5067 (27-67; chip 1 15-60), X plain beyond (102-175); row 10215 is dark right
across (16-49; 33-78) and on across X's foot; between them the strip's body (x 5071-5077) reads 101-143 on every row
10223-10279, and where the strip runs on over field (rows 10177-10209) no row is dark. The outer two lines are at
x 5068 and x 5095, 27 px apart. **Here the rail's metal covers the strip's west third**: `tools/t.sh lc3 px.py row
10231 5060 5104 2 metal,metal1,acid1b` (and rows 10251, 10267): x 5084-5090 is yellow in both metal shots (203-223 /
131-187 / 91-113; chip 1 196 / 144 / 79), where the master has a sliver of open poly; the rail's edge line is
x 5078-5082 and the rail is drawn x 5084-5150. The clean shot under the rail's margin: salmon x 5072-5088 (218-243 /
135-178 / 99-131, the poly over the channel), one line x 5090-5094, tan from x 5096 (E): one line on that flank,
no ground between. `D 5065,10217:5103,10279` stands.

### The old Not done 3, 4 and 5 (read, no geometry)

- **3 (west of x 4580)**: drawn by `ur` (`trace/ur.txt`): the metal x 4420-4442 is `M 4432,8658 y10886 w=14` with
  its pads; the tan boxes under track A are the side boxes `D 4457,9085:4497,9248` and `D 4457,9565:4497,9725` with
  their necks into the boxes of `sl3` and `sl2` (round 3 gave y 9099-9243 and y 9573-9717).
- **4 (green patches under the rails)**: two places of the cell, each seen at every copy, neither a feature.
  (i) Under the rail's east part south of E and east of box S ((4795,9712) at stage W3, (5112,9408) at E4): the clean
  shot's red minus green (`.venv/bin/python tools/lc1_mat.py acid1b rg 4778 4814 6 8900 8956 8` at the master; the
  same rectangle at W3 (+780), and turned at `lc2`'s `e` (`5096 5132 6 8598 8654 8 --rot180`), E4 (`5092 5128 6 9380
  9436 8 --rot180`) and B0 (`5099 5135 6 10161 10217 8 --rot180`)) is green over part of the patch at all five and
  pink over the rest: rows 8932-8948 at the master (pink 8908-8924), 9688-9728 at W3, 8614-8654 at `e`, 9388-9436 at
  E4, 10201-10217 at B0 (pink 10169-10185). No line lies between the pink part and the green part; the lines round
  the patch are box S's edge, the rail's edge, E's end and the next row's edge (`lc1_mat.py metal r 4766 4822 4 9680
  9744 4`, `5090 5134 4 9376 9440 4`, and `metal1`: the metal 174-245 and whole over the patch in both chips, no
  ring). `eof` reads W3's the same way (`notes/blocks/eof.md`, "under the rail east of box S"). View `r3_gp_e4.png`.
  (ii) The field gap under the rail between one stage's node Z and the next stage's VSS node of K1 ((4780,9186),
  (5125,9932)): a green rim one sample (8 px) high in the middle of the gap, at W3's top (y 9186), B0's top (y 9967),
  E4's foot (y 9930-9938) and `e`'s foot (y 9148-9156) (`lc1_mat.py acid1b rg 4758 4806 6 9951 9991 8` and the same
  at the others). View `r3_gp_b0.png`: no outline, no ring.
- **5 (x 5480-5800, y 10100-10400)**: bare ground between the wide VCC metal's diagonal, the six thin diagonals and
  the polys of `eof_w16213` (x 5530-5552) and `rst_n` (x 5464-5486), with every package's trace outlined
  (`.venv/bin/python tools/quad.py 5470 10090 340 320 --scale 1.85 --grid 50 --traceall`, `r3_nd5.png`: nothing that
  is not drawn). `.venv/bin/python tools/opendiff.py 4400 9233 6450 10400`: no green group wider than 12 px but the
  patches of item 4 and rims beside pads.

## Run 4 (2026-12-23): the open parts re-read in the chip-2 shots (R16)

Re-read item R16: gates and channels decided from `tools/classmap.py` or `tools/railprof.py` in an open area are to
be looked at in the chip-2 shots, where poly is orange. This file cites `tools/railprof.py` for every stack (under
the rails, where it is right), and each stack runs on beside its rail in the open; so everything in the strip with no
metal above it was re-read, as `lc1` run 5 and `lc2` run 14 did: the gate pair, stage E4 (the cell `lc2_ff` at its
third placement), stage B0 (drawn by hand) and stage W3 (`eof`'s `@inst lc2_ff 0,780`, which lies in this strip and
which this file's notes also cite `railprof.py` for). Method:

- `.venv/bin/python tools/wl_open.py 4400 9233 6450 10600 --cal` (drawn diffusion 166/132/84 in the metal shot and
  155/137/85 in the stripped shot, drawn poly 162/118/59, undrawn ground 163/138/85 and 146/143/87): 69 groups of
  80 px2 or more, none in the gate pair. Each is accounted for below ("The audit's groups").
- `tools/t.sh lc3 wl_edges.py col|row ... --layers metal,acid` down every load gate, tongue and strip and along every
  gate row (four shots where said): where the dark lines lie and the colour between. Master coordinates of the cell
  map to W3 by (x, y + 780), to E4 by (9906 - x, 18336 - y), to B0's west column by (x, y + 1561) and to B0's east
  column by (9913 - x, 19117 - y).
- Views in both chip-2 shots with the trace outlined: `r4_pair.png` (1.75x), `r4_pairtie.png` (5.6x),
  `r4_pairpd.png` (3.7x), `r4_e4n.png`, `r4_e4s.png` (2.5x), `r4_e4k3.png` (4.4x), `r4_b0w.png` (2.1x),
  `r4_b0en.png`, `r4_b0es.png` (2.5x), `r4_b0neck.png`, `r4_b0top.png`, `r4_b0t.png` (4.2-4.6x, with the clean
  shot); the overlay after the changes `r4_o_pair.png` (2.4x). The measurements with their commands are in
  `cache/scratch/lc3/survey-run4.md`; every command is a shared tool.

**What changed**, all of it geometry (the same transistors on the same nets): two shapes of the cell `lc3_inv` (two
placements), and two more from review round 7:

| Where | Drawn before | The photos | Evidence |
|---|---|---|---|
| the load's tie box | `B 5780,9468:5812,9500`, reaching 4 px up into the plate and 7 px east of its frame; the poly and the diffusion under it to x 5812 | the box hangs below the plate's south edge (y 9472): frame lines x 5780 and x 5804, y 9477-9480 and y 9499, interior x 5784-5799, y 9484-9494; plain field east of it from x 5808 | `wl_edges.py col 5796 9440 9515`, `row 9485 5720 5850` (four shots); the upper inverter `col 5796 9254 9329` (lines y 9273 and y 9289-9297, the mirror of y 9496 and y 9472-9480); `r4_pairtie.png`. Now `P 5780,9455:5807,9500`, `B 5778,9472:5807,9500`, `D 5770,9474:5807,9502` |
| the band from the output box to the pull-down's column | `D 5606,9414:5655,9450`: from the box's north side, y 9414, as far east as x 5655 | in the gap between the thin metal and the rail (x 5641-5660) the band is y 9431-9452 only; field north of it (146/122/74, stripped 127/123/73, on y 9395-9426) | `wl_edges.py col 5650 9395 9470`; the upper inverter `col 5650 9299 9374` (lines y 9319 and y 9338, the mirror); `r4_pairpd.png`. Now `D 5606,9414:5645,9450` under the box and `D 5640,9431:5660,9450` |
| the pair's VSS rail (review round 7) | `M 5688,9255 y9520 w=46`, x 5665-5711 | edge lines at x 5664 and x 5719 in both metal shots over plain field; the column's east edge (x 5708) lies 10 px inside the rail | `wl_edges.py row 9380 5640 5740 --layers metal,metal1` (and `row 9400`, `9270`, `9510`); `r4_o_rail.png`. Now `M 5691,9255 y9520 w=54` |
| node T's box in B0 (review round 7) | `B 5189,10163:5219,10197` | the ring's east side is a line (x 5214-5222), a sliver (x 5224-5228) and a second line (x 5230-5234), with field from x 5236; the box's centre is x 5200-5212 | `px.py row 10170 5182 5246 2 metal,metal1,acid,acid1b`, `row 10182`; the reviewer's `b0_teast.png` (4.5x). Now `B 5189,10163:5233,10197`; nothing else touches the rectangle. The cell `lc2_ff` draws its box the same 12 px inside the ring (the master: x 4682-4722 against a drawn x 4694-4724, the reviewer's measure): passed on in the handoff, not changed here |

`tools/t.sh lc3 sameconn.py d807df2f`: `connections identical`; `.venv/bin/python tools/sameconn.py d807df2f` (every
trace file): `connections identical` (2,564 nets, 5,418 transistors, 0 errors, 0 warnings before and after). The loads stay 22/50 in the extraction. After the two fixes of review round 7 the same two commands against
`81bb08e5` ("Review", round 7).

**What is as drawn** (no change), piece by piece:

- **The gate pair.** Load gates: lines across the plate at y 9406, 9425, 9455, 9472 (`col 5810 9390 9515`; the
  plate y 9406-9472, the band under it y 9429-9450 inside its lines) and, mirrored, y 9295, 9315, 9344, 9361 (`col
  5810 9254 9379`); along the band the plate is orange (167/125/58) between lines at x 5780 and x 5838 (`row 9439`,
  `row 9330`, each `5700 5900`). Pull-downs (under the VSS rail; the gaps beside it are the open part): along the
  input rows (`row 9470`, `row 9299`, each `5575 5750`, four shots) the clean shot is channel-bright (232/165-175/113-118)
  on x 5663-5704 between lines at x 5660 and x 5709 and not beyond (poly over field 203-213/156-164/101-109 under the
  thin metal and in the rail's east margin); south of the lower row the gaps are field (`col 5650 9440 9525`:
  158/142/80, stripped 144/144/86; `col 5728`: 154/130/85): W 48 as drawn. Between the rail and `clk_w` the band's
  lines are y 9433 and y 9452 (`col 5728 9400 9480`), a few px inside the drawn y 9428-9450 on the north (a wire; left).
- **Stage E4** (the copy; expected line places from `lc2` run 14's reading of the master). K1's third pull-down:
  lines across its row at x 5026-5030 and x 5073 (`row 9857 4971 5110`); open diffusion, row, finger, field in that
  order down `col 5060 9780 9900`. K2's: lines at x 5044 and x 5081 (`row 9691`); open diffusion, tie box, tongue,
  row, finger down `col 5058 9570 9750`. K1's load: lines across the plate at y 9773 and y 9803 (`col 4994 9736
  9836`); K2's: y 9588 and y 9616 (`col 5009`, `col 4994 9565 9640`). K3's vertical gate: lines at y 9433 and y 9503
  (`col 5078 9381 9541`); node X y 9433 and y 9534 (`col 5051`); K3's load y 9465 and y 9494 (`col 5010 9440 9520`).
  K4's load: poly, a line at x 5008, the strip under the plate's middle (161/124/57), a line at x 5038, poly (`row
  9266 4966 5070`); the plate y 9235-9295 (`col 5017`). Strip Z: lines at y 9162 and y 9292 only (`col 5061 9146
  9311`). East of the east rail every row has the diffusion's edge line across it: x 5211-5213 on K1's and K2's five
  rows (the clear's also x 5174, the neck; `row 9858`, `9820`, `9732`, `9688`, `9644`, each `5140 5240`), x 5204-5206
  on K3's and K4's six (`row 9517`, `9469`, `9351`, `9307`, `9257`, `9208`). **The copy's diffusions and polys lie
  5-6 px east of the placement** (the open diffusion of K1 between lines at x 5048 and x 5097, drawn x 5038-5086,
  `row 9822 4990 5110`; the edge lines above against the expected x 5206 and x 5198; K4's plate lines against x 5002
  and x 5032): the placement was fitted to the pads and thin metals (review round 1: 254, not 260), and a turned copy
  cannot fit both layers. Left as it is; every overlap that decides a connection holds (`r4_e4n.png`, `r4_e4s.png`).
- **Stage B0, west column.** K1's third pull-down: lines across its row at x 4838-4840 and x 4876-4878 (`row 10040
  4796 4935`); field, a line at y 10005, the finger, the row, the tongue and the open diffusion down `col 4857 9995
  10135` (its line at y 10085 is the load plate's corner: `col 4845`, `col 4835`, each `10055 10135`, have one plain
  stretch y 10055-10117, 161/127/82 and stripped 150/131/79). K2's: lines at x 4831 and x 4869 (`row 10206`); finger,
  row, tongue, tie box, open diffusion to the line y 10312 down `col 4848 10150 10320`; the tongue between lines at
  x 4830 and x 4869 (`row 10230 4800 4885`). K1's load: the plate y 10080-10154 with lines across it at y 10096 and
  y 10126 (`col 4912 10060 10165`); K2's: y 10281 and y 10311, poly 155/123/54 between (`col 4912 10225 10320`); its
  plate x 4871-4920 against the open diffusion x 4810-4862 (`row 10290 4796 4990`). West of the rail the edge line
  x 4700-4701 crosses rows 1, 2, a, b and the clear's (`row 10039`, `10077`, `10209`, `10253`, `10165`, each `4670
  4770`), the clear's also x 4738 (the neck): run 3's reading, repeated; `r4_b0neck.png` (the output box, the strip
  east of it, the neck, the row's end over field).
- **Stage B0, east column.** K3's vertical gate lies under the rail's west edge (the rail's edge line x 5080 crosses
  rows c and d between the gate's own lines x 5069 and x 5095: `row 10297`, `row 10247`, each `5030 5125`), so it is
  not in the open; the stripped shot has the two lines across it at y 10212 and y 10284 (`col 5082 10160 10325`; chip
  2's metal shot has two more, y 10242 and y 10250, that the stripped shot has not: the rail's edge, as at `lc2`'s
  turned copy). Node X: one plain stretch (164/128/79, stripped 147/127/79) between lines at y 10214 and y 10316
  (`col 5058 10195 10330`). K3's load: lines at y 10242 and y 10275 (`col 5015 10225 10300`), the plate x 4980-5046
  (`row 10260`). K4's load: poly, a line at x 5009, the strip under the plate (160/127/57), a line at x 5037, poly
  (`row 10047 4973 5077`); down the strip's centre the open diffusion at the plate's foot (174/137/87), a line at
  y 10017, the plate (168/129/58) and a line at y 10075 (`col 5022 9995 10110`). Strip Z: one stretch 168/135/86
  (stripped 147/136/86) between lines at y 9942 and y 10075, field north and south of it (160/134/75 and 146/148/80;
  stripped 147/154/81 and 139/155/92) (`col 5068 9927 10092`): here the strip is told from field by colour as well.
  East of the rail the edge line x 5203-5205 crosses all six rows (`row 10297`, `10249`, `10131`, `10088`, `10038`,
  `9989`, each `5140 5240`); down `col 5185 9925 10345` bands and rows alternate, with field on y 10166-10212 between
  K4's and K3's columns and the south line at y 10331. The top band (node Z beyond the rail, north of the first row):
  an outline with its corner at (5203,9940) round plain ground, which is pink-red in the clean shot (160/107/90) and
  red over green by 11 in the stripped shot where the ground outside is khaki (150/137/96) and 0 (`row 9950 5140 5240`,
  four shots; `r4_b0top.png`).
- **Stage W3** (`eof`'s copy; nothing of it is in this file). The master's lines at y + 780: K1's third pull-down
  x 4838-4839 and x 4877-4878 (`row 9259 4796 4935`); K2's x 4831 and x 4868 (`row 9425`), with finger, row, tongue,
  tie box and open diffusion down `col 4855 9370 9540`; K1's load y 9315 and y 9345, K2's y 9501 and y 9530 (`col
  4912`); K3's gate y 9615 and y 9685 (`col 4833 9575 9735`) between lines x 4826 and x 4844 (`row 9600`, `row 9650`);
  node X y 9583 and y 9684; K3's load y 9623 and y 9653 (`col 4897 9600 9670`); K4's plate over its strip (`row 9850
  4836 4940`: lines x 4874 and x 4904; `col 4890`: y 9820-9879); strip Z one stretch between y 9824 and y 9957 (`col
  4844 9805 9970`); west of the rail the edge line x 4700-4701 on five rows and x 4708-4709 on six (`row 9258`, `9296`,
  `9384`, `9428`, `9472`, `9599`, `9647`, `9765`, `9809`, `9859`, `9908`, each `4670 4770`). As `eof` has it.

**The audit's groups** (`cache/scratch/lc3/r4_open.txt`). "D-on-field": the narrow bands between gate rows beside the
rails at W3, E4 and B0 (4-10 px between two edge lines), the fingers, strip Z at W3, the strip beside K4's pad box,
the east parts of K1's and K2's open diffusions and of node X at W3 and B0: as `lc2` run 14 found, chip 2's colour
does not separate these from field (the bands west of B0's rail: metal shot red over green by 23-33, stripped -4 to 9;
field 25 and 3), and what is read is the line across each gate poly at both ends of its channel and the outline round
plain ground. Six more are `ur`'s box `D 4265,9216:4452,9493` and its like at x 4405-4414 on this strip's west edge
(not this package's; `wl_edges.py row 9350 4380 4480`: plain 159/131/81, stripped 148/139/80, to a line at x 4421).
"P-on-ground": the output boxes' centres at W3 and B0 (a buried contact's centre, trap 24) and the pale stripe of the
strip under K4's plate at W3 and B0, (4881-4897, 9826-9866) and (5025-5031, 10025-10070): the channel itself.
"P-not-drawn": slivers 2-6 px wide along edge lines (the one at W3's foot, (4712-4745, 9940-9953): `col 4728 9900
9980` has the last row, a line, one plain band y 9927-9952 and field). "D-not-drawn": the stripped shot's red
shoulder beside thin metals and rails (trap 40; x 4450-4457, 4536-4542, 4582-4587, 4623-4627, 4666-4671, 4813-4819,
and the 30 px gap between two thin metals at (5276-5289, 9837-9879)), slivers, and two places looked at: east of node
T's box in B0, (5222-5238, 10148-10190), is plain ground between two poly rows with no outline of its own, khaki in
the clean shot (`r4_b0t.png`; `row 10155`, `row 10170`, each `5180 5260`); (6249-6261, 9955-9966) in the crossing
field is plain ground (`px.py pt 6255,9960 6255,9968 6240,9968 6270,9968 metal,acid,acid1b`). The five crossing rows
H1-H5 lie over field in the open between the rails (`wl_open.py 4686 10330 5080 10580 --map 6`) and under the middle
rail (`tools/railprof.py 4930 4975 10320 10600`; its "diffusion" on y 10582-10599 is the rail's end, where the clean
shot has only fringes: `r4_south.png`).

Not re-read by this run: what lies under the rails and the thin metals (the clean shot's part, not R16's); the wiring
rows east of x 5440 beyond the audit; R41's thin metals over E4's and B0's boxes (Not done 4).

## Run 5 (2026-12-30): R11 at the strip's six listed contacts

Matt Godbolt's cloud checkout, an agent on Claude Fable 5.2, 2026-12-30 18:31 +0000. Re-read item R11 (trap 16: a
metal that runs up to a pad's ring is not thereby on the pad) for what `tools/padjoin.py` lists in the strip: four
contacts of `trace/lc3.txt` (`--file lc3`) and the two of `trace/eof.txt` that lie in it (`--file eof`: (4768,9560),
(4752,9688), stage W3's). **All six are as drawn; no connection changes.** One contact is redrawn to its hole (piece
B; same nets). Five of the six are a contact under a wide VSS rail that the trace draws as two or three overlapping
rectangles (the tool cannot tell that from two metals); one is a pad on a thin track. New tool `tools/lc3_r11.py`
(class strings of both metal shots and the clean shot along a row or a column; its docstring has the classes and
the limits). Views in `cache/scratch/lc3/`: `r11_rail2.png`, `r11_rail3.png`, `r11_pairc.png` (the pair), `r11_e4.png`,
`r11_e4b.png`, `r11_e4c.png` (E4), `r11_w3.png`, `r11_w3a.png`, `r11_w3b.png` (W3). In the figures below "chip 2 / chip 1"
are the two metal shots' red, and a triple is red/green/blue.

### Piece A: the pad (5428,9428) on track A' (`lc1_w7170`), lines `M 5430,9225 y9440` and `M 5430,9435 y10086`

One thin track drawn in two pieces that overlap on the pad; the pad's poly leaves east. **The track runs through the
pad, as drawn.**

| Side | What the shots show | Command |
|---|---|---|
| north | the metal is bright to y 9404 (157-182 / 190-224); dark y 9406-9420: two lines (y 9408-9410, y 9416-9418) with a half-bright sliver between (y 9412-9414: 93-99 / 160-183), the ring; the centre from y 9422 (180-206 / 182-220). The clean shot is protected pink (177-187/103-122/96-127) to y 9412 and has the hole (green at or over red, 167-176/168-201) y 9424-9436 | `tools/t.sh lc3 px.py col 5430 9392 9462 2 metal,metal1,acid1b`; `.venv/bin/python tools/bc2_r11.py 5428,9428 --clean`: N 20 px and 9 px, clean shot P to the hole |
| south | the centre to y 9432; one dark run y 9436-9446 (60-89 / 51-113); the body from y 9448-9450 (187-203 / 199-222); the clean shot pink again from y 9444 | the same; `bc2_r11.py`: S 16 px in both chips |
| west (control: no metal arrives) | ring 12 px, 6 px of bare ground (141/130/73), then the east edge line of track B' (x 5378-5394): 38 and 32 px without metal | `bc2_r11.py`: W |
| east | open poly, the pad's own row (153/103/53 in chip 2, 150/78/40 in chip 1): no metal for 35 and 34 px | `bc2_r11.py`: E |

Trap 16's tests: (a) `tools/t.sh lc3 follow.py 5430 9350 S --gap 16` runs through the pad to (5429,10054), the track's
end pad, and `follow.py 5430 9500 N --gap 16` through it to (5430,9320), the ring of the pad (5430,9298); (b) each
side shows the ring only (9-20 px, against 32-38 px with ground on the west side); (c) the two pieces are in line
and as wide as each other, neither a stub at the other's edge. `tools/t.sh lc3 tl5_tracks.py v 5430 9360 9500`: no
metal in both chips only at y 9403-9412, 9415-9423 and 9433-9448 (the ring's two sides).

### Piece B: the north inverter's VSS contact (5680,9264), under `lc2`'s rail piece (to y 9256) and this file's (from y 9255)

The pair's VSS rail (x 5664-5719) is drawn by two files that meet in the middle of this contact. **One rail, which
runs on past the contact north and south; the contact is under it.**

- Down the contact's centre (`tools/t.sh lc3 px.py col 5684 9210 9296 2 metal,metal1,acid1b`): the rail over the poly
  row north of the box is bright to y 9218 (182-223 / 161-195); a dark line y 9220-9224 (the box's north edge under
  the metal); y 9226-9232 bright in chip 1 (167-200) and half-bright in chip 2 (84-104); the ring's north side
  y 9232-9238; the centre y 9238-9270 (156-230 with one dip to 120 at y 9248 / 183-210 from y 9242); the ring's south
  side y 9272-9274; y 9276-9280 half-bright in chip 2 (114-155; chip 1 dark); the next row's edge y 9282-9284; the
  rail over that row from y 9286 (132-187 / 103-200). The clean shot is tan (diffusion under metal,
  176-204/155-176/116-136) from y 9226 to y 9282, with the contact's specks.
- Across the rail beside the ring (`tools/t.sh lc3 px.py row 9228 5652 5730 2 metal,metal1`, `row 9278`): the rail's
  two edge lines stand at x 5662-5666 and x 5716-5720 on both rows, with a body between them (chip 1 at y 9228:
  175-202; chip 2 at y 9278: 150-176 against 110-147 on the ground outside the lines): the metal is there north and
  south of the ring, at the rail's full width. `row 9254`: ring x 5659-5668, centre x 5674-5689 (196-230 / 163-209),
  ring x 5692-5695, metal x 5698-5704 (168-170 / 167-188), the east edge line x 5707-5719, bare ground from x 5722.
- `.venv/bin/python tools/tr1_r11.py rail 5660 5722 6 9150 9330` (rows of each column that pass the metal test):
  at x 5684 the longest stretch without metal is 19 px (chip 2) and 21 px (chip 1), at x 5678 23 and 22: the bars of
  the rows underneath and the ring, no break. `.venv/bin/python tools/amr_supply.py 5688,9384`: the rail is on the
  main VSS piece by drawn metal.
- **Geometry, corrected**: the contact's hole is x 5674-5689, y 9238-9270 (centre (5682,9254)); the cell's mirrored
  contact (5680,9264) lies 10 px south of it (the north unit's box is taller than the master's: the master's contact
  is a round one at (5682,9503), `r11_rail3.png`). Added `C 5682,9246 s=26x24`, which with the cell's contact covers
  the hole. Same diffusion (`lc2`'s column D reaches y 9225), same rail: `tools/t.sh lc3 sameconn.py 0a7c05e8` and
  `.venv/bin/python tools/sameconn.py 0a7c05e8` both end `connections identical`. Overlay `r11_pairc.png` (6x).

### Piece C: stage E4's two VSS contacts, (5154,9428) and (5138,9556), under the east rail and its wider part

The cell's contacts (`lc2` lines 651, 654) under `M 5102,9290:5150,9945` (the rail) and `M 5084,9395:5162,9552` (its
wider part). **One metal: the rail widens over the stage's VSS boxes, and both contacts are under it.**

- (5154,9428), which lies on the rail's drawn east edge and inside the wider part. `.venv/bin/python
  tools/lc3_r11.py row 9428 5080 5180`: the rail's body x 5106-5126 (206/181/98; chip 1 x 5107-5128), one dark run
  x 5130-5140 (chip 1 x 5131-5143: the ring), the centre x 5143-5157 (205/174/99; chip 1 x 5152-5156), the ring and
  the metal's east edge from x 5160. No ground and no second edge line between body and ring. `col 5154 9380 9480`:
  ring to y 9413, centre y 9417-9429 (chip 1 y 9423-9429), ring y 9433-9446, metal again from y 9450; `col 5158
  9440 9560`: metal y 9452-9471, 9487-9495, 9506-9517, 9533-9539 (chip 1 the same within 3 px) with bars of 6-8 px
  between (the rows underneath), ending at y 9544: the wider part's east strip, joined to the pad's south side.
- (5138,9556). `col 5138 9500 9610`: chip 2 has metal y 9512-9522, the ring y 9525-9541 (two lines and a 4 px
  sliver), the centre y 9545-9556 (204/194/107), the ring y 9559-9577, metal y 9579-9590 and from y 9600. Chip 1 has
  a blotch over the hole (dark y 9539-9578, no bright centre; ring and blotch in `r11_e4c.png`) and metal north
  (y 9532-9536) and south (y 9582-9590) of it. `col 5106 9500 9620`, the rail's west flank clear of the box: chip 2
  bright or half-bright (155-200) from y 9514 to y 9590 with no dark run, chip 1 metal y 9539-9549 and 9559-9591:
  the rail passes the contact. The clean shot has the hole y 9538-9558 (155/160/112) in the box's tan.
- The wider part's west edge: an edge line x 5076-5081 on the rows y 9420 and 9470, a 4-5 px bright sliver
  x 5084-5088 (191/145/95 / 202/153/81: metal over the poly column x 5068-5088), and a second line x 5091-5097 (the
  column's east edge under the metal); the clean shot keeps the column protected (salmon, 215-224/156-166/115-119)
  from x 5070, with open green field west of it (`lc3_r11.py row 9420 5000 5110`, `row 9470`). Drawn x 5084: within
  about 5 px, left.
- `tools/tr1_r11.py rail 5084 5164 6 9380 9600`: at x 5102 the longest stretch without metal is 19 and 16 px over
  y 9386-9552. Review round 8: the two rings' centres are (5150,9423) and (5133,9550), about 5 px north-west of the
  copy's contacts, whose boxes cover them (left: the cell's placement). The green patch at (5101-5130, 9385-9436) in the clean shot is run 3's item 4 (i), not a feature.

### Piece D: stage W3's two VSS contacts, (4768,9560) and (4752,9688) (`trace/eof.txt`, the copy `@inst lc2_ff 0,780`)

`eof`'s west rail on south: `M 4752,9185:4802,9550`, `M 4777,9550 y9740 w=50`, `M 4741,9580:4812,9718` (the wider
part), `M 4757,9718:4812,9740`. **One metal, as drawn; both contacts are under it.**

- The rail's outline row by row (`tools/lc3_r11.py row 9560 4720 4830`, `row 9600`, `row 9650`, `row 9728`): at
  y 9560 the edge lines are x 4747-4761 and x 4804-4809 with bare ground outside both (157/139/76, 161/130/85); at
  y 9600 and y 9650 the west line is x 4733-4742 and metal begins at x 4741-4745, the east body is x 4804-4810 and
  its line x 4813-4819; at y 9728 one unbroken body x 4758-4807 (217/177/100; chip 1 x 4758-4812). These are the
  drawn rectangles' edges: x 4752-4802, then x 4741-4812, then x 4757-4812.
  (Review round 8: the wider part begins at y 9575, not y 9580, and has a corner piece to x 4820 on y 9574-9588;
  `trace/eof.txt` corrected, same nets.)
- (4768,9560): `lc3_r11.py col 4768 9520 9600`: metal y 9528-9539, ring y 9541-9557, the centre y 9560-9571 in
  chip 1 (204/179/103; half-bright in chip 2, 155-183), ring y 9575-9589, metal from y 9593.
- (4752,9688): `col 4752 9650 9730`: metal y 9650-9662, the ring y 9666-9681, the centre y 9684-9700 (212/170/99;
  chip 1 y 9688-9700), the ring y 9704-9707; `row 9688 4725 4790`: ring and the metal's west edge x 4728-4743, the
  centre x 4749-4759, ring x 4762-4766, metal again x 4769-4772. The clean shot has the hole y 9685-9693.
- `tools/tr1_r11.py rail 4738 4814 6 9500 9760`: the longest stretch without metal is 29 and 21 px at x 4768, 28
  and 19 at x 4786, 24 and 24 at x 4750 (y 9577-9710), 17 and 29 at x 4804 (y 9572-9760).

### What these tests do not show

Under a wide rail the body is dim wherever a gate row, a box edge or a contact lies beneath, so every class string
has dark and half-bright runs; they were matched to what is drawn underneath on the views, not each measured. The
contact (5138,9556) has no bright centre in chip 1's metal shot (a blotch): its hole rests on chip 2's metal shot and
the clean shot. `tools/padjoin.py` goes on listing all six (it lists the drawing), and now the added contact of
piece B as well.

A lead for R94 (not this run's): `.venv/bin/python tools/lc1_r94.py ends 4400 9233 6450 10400 --all` gives gate 44,
pad 38, tie 13, **free 0** for the strip in every file; three of the gate ends are near a diffusion that their own
poly does not cross ((4992,9246), (5077,9514), (4829,9601)) and several lie within 30 px of a thin metal. None was
read in the photos.

## Inventory (seen, not traced)

| Piece | x | y | What it looks like |
|---|---|---|---|
| West tracks | 4425-4655 | whole height | vertical metals at x about 4431, 4476, 4518, 4562, 4608, 4650 (pitch about 43; `urch`'s channel), with pads and contacts feeding poly rows east into the logic |
| Logic column A | 4680-5010 | 9233-10400 | dense gates either side of two rails: wide metal x about 4750-4800 (full of contacts) and x 4930-4975; inputs arrive as poly rows from the west tracks |
| Logic column B | 5010-5240 | 9233-10400 | gates around a rail x 5085-5108; poly rows leave east to pads on the track field |
| Track field | 5240-5570 | whole height | vertical metals at x about 5256, 5300, 5343, 5386, 5430, 5473, 5517, 5560 (pitch 43), pads with contacts at many heights |
| Gate pair | 5540-5900 | 9260-9520 | two small gates, mirror images about y 9384.5 (`findcell.py 5540 9395 5900 9525`: second hit score 0.85 at 5720,9309). Supply metals x 5665-5712 (contact (5680,9505)) and the wide x 5840-5890 (contacts (5865,9455), (5865,9310)) |
| Wide metal | 5840-5890 at y 9250, diagonal to x 5690-5735 at y 9700-10050, diagonal SW to about (5450,10330) | | a supply rail by its width; which supply not established |
| Empty field | 5900-6230 | 9250-9530 | nothing but a ring line along its west and south edges (x 5880-5900, y 9530) |
| Crossing field | 5480-6450 | 9540-10050 | horizontal poly rows at y about 9575, 9620, 9665, 9710, 9755, 9800, 9850, 9885, 9940, 9985, 10030 under vertical metals x 5820-6440 (pitch 43); west ends are pads in a staircase with metal rings near (5750,9575), (5700,9620), (5650,9665), (5600,9710), (5550,9755), (5500,9800); further rings near (5500,9850), (5555,9870), (5640,9990), (6205,9945), (6245,10030), (6300,9870), (6380,9840). Dots at many crossings in acid1b: contacts or not, not decided |
| Corner bundle | 6000-6450 | 9250-9700 | nested L-shaped metals turning from south to east |
| South bundle | 5550-6450 | 10050-10400 | the vertical metals carry on south; six of them (x 5820-6000) turn diagonal SW; a row y about 10365 with a pad near (6045,10360) |

## Logic

(2026-12-12: this section is run 1's, before anything was drawn. The traced logic is in the sections above: the
gate pair in "The wiring east of the counter" (`lc1_w7170` = NOT `rst_c`, `lc2_w9079` = NOT `r10_b5_q`), stage E4's
four equations in its section, stage B0's in its section; all firm since run 3.)

Run 1: **believed** for the lower gate of the pair (3.4x in metal, acid1b, acid; not
drawn because two points were not resolved): an inverter. Input poly from a contact pad
(5560,9470) east along y 9458-9482 to an end near x 5733, crossing a diffusion column
x about 5655-5708 between the contact (5680,9505) and a band y 9428-9450; the band runs east
through a load block x 5785-5835 to the contact (5865,9455) on the wide metal. A poly row
y 9415-9440 arrives from the west at x about 5600, at a box (5625,9432) under the metal track
x 5612-5640.

## Ports

`ports.d/lc3.txt` has every port with its place. Gate pair: inputs `rst_c` (metal x 5560, south edge y 9520)
and `r10_b5_q` (metal x 5560, north edge y 9255); outputs `lc1_w7170`, `lc2_w9079` (poly rows at x 5540); `vss`
(x 5665-5712), `vcc` (wide metal x 5840-5890, named from the loads). Counter stages: the joins to `lc2` at
y 9180-9256 and to `eof`'s `ff3` (track C at y 9970-9990, track B) are made by overlapping metal; stage B0's
clock and the clear cross the field east to their pads; the wires that leave the strip east (x 6450) and south
(y 10400, the rails and the VCC metal at y 10600) each have a line there.

## Gate pair at 6x (2026-11-18, claude-opus)

Drawn as one cell `lc3_inv` (the lower gate) and its mirror about y 9384.5. Extraction
(4 transistors): `lc1_w7170 = NOT rst_c`, `lc2_w9079 = NOT r10_b5_q`;
`unsure.py --equations`: both FIRM after review round 1 (0 `?` items).

Review round 1 fixes (checked by the tracer at 5x, metal | metal1 | acid1b | acid, `fix1.png`
5590-5670 x 9240-9580, `fix2.png` 5720-5840 x 9240-9520):
- Boxes (5625,9432)/(5625,9335): **no metal contact**. The metal x 5615-5638 runs unbroken
  over the whole piece in both metal shots, the boxes only dark-edged; acid1b pale inside,
  no contact spot. The `?C`/`?M` pads are deleted; the track is drawn as its own net
  `eof_w16213` (`M 5626,9255 y9520 w=24`, ports at both ends), touching no contact. The
  boxes stay buried contacts (poly row onto the output band); outputs are separate nets.
- Load gate tie: the load poly runs south `P 5780,9455:5812,9500` onto a buried contact
  `B 5780,9468:5812,9500` (square outline in metal and metal1, contact spots in acid1b),
  met by a pale diffusion strip from the band, `D 5744,9445:5812,9502` (x 5744-5776 south
  to y 9500, then east under the box). Seen in both copies (upper at y 9268-9300). The old
  `?P 5770,9455:5800,9505` and `?B 5770,9432:5786,9448` are deleted.
- A second metal x 5746-5766 runs the full height with no contact seen where the tie strip
  passes under it (y 9445-9502, both metal shots continuous): drawn as its own net
  `clk_w` (`M 5756,9255 y9520 w=20`, ports at both ends).
Coordinates of the drawn pull-downs, load poly (x 5785-5835) and rows come from the survey and
one 1.6x overlay (`ov.png`); the channel widths were not profiled and wire ends not viewed
50 px beyond: to check in review.

Views `bc_3.png` (5590-5675 x 9400-9465), `ld_3.png` (5750-5900 x 9400-9510), `bx_6.png`
(5590-5710 x 9300-9460), each acid1b | acid | metal at 6x. Not drawn: the time box ran out
before every connection could be read in two shots and the gates profiled.

- Boxes (5625,9335) and (5625,9432): in acid1b each is a square outline about x 5610-5640,
  y 9322-9348 and y 9418-9446, pale inside, at the meeting of a horizontal poly row (from the
  west) and the vertical diffusion/poly edge at x about 5645 - the look of a buried contact.
  In the metal shot both lie under the track x 5612-5640, which shows a brighter blob at each
  (5625,9330), (5625,9432) but also bright grain between them (y 9380-9410); no clear dark
  contact ring was seen at either. Leaning: buried contact only, metal passing over; **not
  decided** (needs a profile along x 5625 in metal and a check whether the track x 5612-5640
  is continuous over y 9300-9460).
  Profiles (`px.py`, metal shot): column x 5626 is dark y 9308-9352 and y 9412-9456, bright
  y 9356-9404 (and acid1b dark lines at y 9316, 9348, 9420, 9452: the box edges). Row y 9380:
  bright x 5620-5630 between dark edges x 5615, 5635 (a narrow metal about x 5617-5633).
  Rows y 9330 and y 9432: dark over x 5605-5635. So the metal track is visible only between
  the boxes and each box is a dark square in the metal shot. That fits a metal contact ring
  as well as a track hidden by step relief over a buried contact: **open**, and it decides
  whether the two outputs are joined by metal (if both boxes are metal contacts on one track,
  the gates' outputs are shorted, so at most one can be, or the track is cut between them).
- Load of the lower gate (`ld_3.png`): metal contact ring (5865,9455) on the wide metal,
  ring about x 5843-5885, y 9430-9475 (clear in acid1b and metal). West of it the diffusion
  band y 9428-9450 runs from x 5760 to the contact; a box x 5770-5835, y 9435-9500 is dense
  red/orange in acid (implant-looking: depletion load). Its gate tie: a poly/box shape
  x 5770-5800, y 9470-9505 reaches the band's south edge near x 5785; whether it ties to the
  output band (usual load) was not settled.
- Diffusion column x about 5655-5710 (acid shot, pink): continuous y 9350-9420 between two
  poly rows y about 9338 and 9430, which is the gap between the two gates' outputs.


- (5625,9432) and its mirror (5625,9335): buried contact of the west poly row onto the output
  band with the metal track merely passing over, or a metal contact as well. If both were
  metal contacts the two gates' outputs would be shorted by the track x 5612-5640, so the
  first reading is expected; 6x views `bc_*.png`, `ld_*.png` were rendered but not read.
- The pair is not symmetric in its wiring: the upper gate's west row ends on a pad with a ring
  near (5515,9338) (track x 5517), the lower one's row runs on west past x 5480; the upper
  input track x 5560 comes from the north, the lower from the south. Read each copy's inputs
  on the photo.
- Which of the supply metals is VCC and which VSS: expected from the load (wide metal = VCC,
  x 5665-5712 = VSS), not traced to a named rail.

## Not done

True after run 5 (2026-12-30). **The strip is traced; nothing here is ready to be taken next.** No `?` item is left
in `trace/lc3.txt`; `tools/openports.py --prefix lc3`: no open end. R16 (run 4) and R11 (run 5) are done for this
strip, R11 with `eof`'s two contacts in it. Open re-read items that name the strip: R24 (the gap bars over the wide
diffusions under `urch`'s lower legs), R33, R94 (a lead at the end of "Run 5": no free poly end by the drawing).

1. Not this package's: `r10_b5_q`'s driver (the select of the counter's fourth or fifth output) lies east of
   x 7930 in `cdp2` (`lc1`: `r10_b5_q` = `busl_y7432` (old name)); the wires drawn to the strip's east and south edges are
   followed by `busl`, `bl0` and `eof` (the Corrections sections below); the wide VCC metal south of y 10600 is
   `busl`'s piece `va`.
2. Standing notes on stage B0, as at the cell (`lc2`'s Ambiguities 14 and 16 (b)): what lies under the ringed box at
   the head of K4's long poly is not seen, as at every buried contact; the two outlined shapes east of the west rail
   (the strip west of K2's tongue, the ringed end of the gate of K1's third pull-down) are taken as field.
3. Geometry noted (same nets): at B0 the VCC box's outline and the poly's edge beside K3's load are 8 px apart, 15
   at the master ("Run 3", `k3s`); the rail's metal covers the west third of K3's gate strip (`k3g`). Review round 6's
   two remarks (the strip's place, the tie box's north side) are fixed here; the cell `lc2_ff` has the same tie box
   drawn 9 px past its frame (`lc2`'s file).
4. R41 names this strip for the gate pair's two thin metals (x 5626, x 5756), which `eof` run 85 re-read
   (Corrections of 2026-12-01, below). The thin metals of stages E4 and B0 are the cell's own lines, drawn plain as
   in `lc2_ff`; they were not re-read by trap 27's last paragraph here.
5. Geometry noted by run 4 (same nets, left): stage E4's diffusions and polys lie 5-6 px east of the placement, which
   fits its pads and thin metals ("Run 4"); K3's vertical gate lies about 5 px off the cell's drawing at E4 and W3 as
   at the master (`lc2`'s Not done); the gate pair's output band is drawn 5 px wide of its north line between the
   rail and `clk_w`; node T's box of the cell `lc2_ff` is drawn 12 px inside its ring's outer line (fixed at B0, review
   round 7; the cell is `lc2`'s). `ur`'s box on the strip's west edge (x 4405-4414) reads as field by colour in chip 2, like the
   open diffusions here: not looked at further (it is `ur`'s).
6. From review round 8 (run 5), not decided: the U-shaped outline at (5112-5136, 9436-9482) under E4's east rail, a
   slot in the metal or an outline beneath it; the metal joins north and south of it either way.

## Review

**Model note: the inverter pair was traced AND reviewed on claude-opus, not
claude-fable-5-2** (the contributor's Fable allowance is exhausted). The survey was on
Fable.

Round 1 (full review at commit ac7f681, a fresh agent on claude-opus; the tracer had
checked the pair only on one 1.6x overlay, so every item was treated as unverified).
Three findings, each then seen by the tracer on its own 5x views before it was applied:
1. The boxes (5625,9432) and (5625,9335) are buried contacts, not metal contacts: the
   metal x 5615-5638 runs unbroken over both in both metal shots. The `?C`/`?M` items were
   deleted and the metal drawn as a through net `eof_w16213`. This changes connections: the
   two outputs are not joined (two inverters, not one gate).
2. The load's gate tie was drawn in the wrong place: it is a box x 5780-5812, y 9468-9500
   at the load poly's south end, met by a diffusion strip from the band. Redrawn, firm
   (same connection: gate tied to the output).
3. An undrawn second through metal x 5746-5766: drawn as `clk_w`.
Checked and correct: pull-down column, input rows and pads, the VSS and VCC contacts on
their rails, the mirror about y 9384.5, the load's x position.

Round 2 (fix check, 2026-11-18 08:42 +0000, a fresh agent on claude-opus, against ac7f681): all three changes
match the photos in `metal`, `metal1`, `acid1b` and `acid`, at the lower inverter and at
the mirrored one: no contact on either through metal over the boxes or over the strip;
the buried contact where poly and strip overlap; bare field east of the tie box (nothing
joins VCC). Extraction 0 errors; both equations FIRM; outputs and both through metals
separate nets. Geometry only: the strip's west edge is about x 5754 in the photo against
5744 drawn. Not checked in either round: gate widths past the channel ends by profile;
50 px beyond the west ends of the output rows.

Round 2: no findings.

Round 3 (run 2, Fable; the first full review of the counter stages; 2026-11-19, a fresh agent on Claude
Fable 5.2, against b7bcf40; images `cache/scratch/lc3/review-1/`). Pieces: stage W3 (then drawn here as
`@inst lc2_ff 0,780` with its own lines) and stage E4. Told to suspect: each copy against the master (extra poly
on a pad, a metal running on through a pad, an extra or missing contact or transistor); the 18 px without metal
on track C' below the pad (5341,9211); track C's join to `lc2`'s L; the pads (5386,9735) and (5428,9428); the ends
of track A and track C'; tracks A and B for undrawn pads; both ends of each column; the east rail's wide part.
It looked at master and copy side by side at 1.5-5x at the row ends, the K3 strip and both sides of K4, the pad
fields in three shots, overlays in both shots, and measured with `textmap.py`, `follow.py`, `tl5_tracks.py`.
All eight equations stand. Findings:
1. Track B' does not end free at y 9969: it ends on a pad (5385,9991) (ring and bright centre in both metal
   shots; a red blob, not a green hole, in the clean shot), whose poly was undrawn. **Adds a connection** at the
   piece's edge (where the clear's wire goes on). Confirmed (my `tb_*.png`, 7x): drawn with stage B0 (the pad,
   its poly south and the row east), which has its own full review.
2. Track B is a through line (to y 10170) drawn as ending at y 9392, and track A' runs on south of y 9440.
   Geometry only (drawn short, said so in the notes, not in the trace). Both now drawn to their END pads.
3. An undrawn poly row y 9937-9955 from x 5290 east, passing under B' and A' with no pad. Geometry only for
   these pieces: it is stage B0's clock row, drawn with it.
4. E4's metals, contacts and pads lie 8-10 px west of where the turned cell put them; the east rail has a foot
   west to x 5083 at y 9925-9940. Geometry only. The instance moved 6 px west (`254,716`), the foot added.
Checked and found correct: track C' is one metal (the 18 px is the pad's ring); track C is one metal with `lc2`'s
L; the pads (5386,9735), (5428,9428), (5430,9298), (5343,9343) are contacts and (5428,9428)'s poly leaves east
only; tracks A and C' end where drawn; no pad on A or B on the way; both column ends; E4's top is `lc2`'s hand
drawing (one contact, one transistor); the wide part of the east rail touches only its contact; no extra or
missing poly, pad or contact in either copy. Not checked: the cell's own uncertain items; green patches under
the rails (Not done, 6).
For finding 4 (E4 alone, before stage W3 was removed and stage B0 added): `tools/t.sh lc3 sameconn.py b7bcf40`
ended `connections identical` (the full-extraction command was not run at that point; after the other changes
`.venv/bin/python tools/sameconn.py b7bcf40` differs only by stage W3 removed and stage B0 added, no line of E4).

Round 3: one finding that adds a connection (track B''s END pad), drawn with stage B0; three geometry only, fixed. A fix check follows with stage B0's review.

Round 4 (run 2, Fable; full review of stage B0, and the fix check of round 3's changes to stage E4; 2026-11-19 08:07 -0600,
a fresh agent on Claude Fable 5.2, against 49d3495; images `cache/scratch/lc3/review-2/`, 24 used). Told to
suspect: which row or metal each of the five crossing rows joins at each end; every pad (the dark-red ones above
all; metals running on through pads; second polys); the three polys north under the diagonal metals; the gap at
x 5367-5378; the contacts absent at (5309,10037), (5353,10121) and present at (5298,10294), (5342,10036),
(5386,10122); the hand-copied gates against the master and against `lc2`'s turned copy; K2's output; anything
undrawn. For E4: the 6 px move, the rail's foot, track B''s END pad. It looked at all ten row ends at 3.9x in
three shots, every metal's ends with `tl5_tracks.py`, every pad in both metal shots and both stripped shots, both
halves by mosaic. Findings, all geometry only:
1. K3's output thin metal and its two contacts were drawn 8-9 px east of the photo (centres (5042,10120),
   (5023,10226), metal x 5032-5044). Confirmed (`k3m.png`, 6x) and moved.
2. Three pad boxes left over from the cell, with no contact (at (5263,9993), (5307,10037), (5352,10121)): the
   rows are plain there. Removed.
3. E4's rail foot starts at y 9931, not 9925. Changed.
Seen and not drawn (Not done, 3): the wide metal crossing the piece's south-east corner (from about (5460,10320)
south-west, then south on x 5338-5393 from y 10450), over the three polys with no contact on them (no ring in
either metal shot, no hole, the polys' width uniform); `rst_n`'s pad (5472,10208), 8-10 px east of K4's
output-row corner and apart from it in three shots.
Checked and found correct: the pairing of the crossing rows (both nestings are planar); every metal's ends; every
pad a contact (the seven dark-red ones and (5345,10336) have no green hole in the clean shot but are pitted in
the chip-2 stripped shot, with ring and bright centre in both metal shots); H3's arm one poly; the gap at
x 5367-5378 is field in three shots; no contact at (5309,10037), (5353,10121) or any row crossing; K2's output
leaves south only, field under the west rail down to H1; 19 transistors and the four equations; E4's contacts
now within 1-4 px, its equations intact, track B' ends on (5386,9990), the east rail continuous into B0.
Not checked: the cell's uncertain diffusion at the clear's pull-down (4721,10165) (its outline shows in chip 2,
the colour reads as field, as in the master); K3's thin metal is dark at y 10122-10148 in both chips, as in
`lc2`'s copy and the master (its END pad's ring), drawn plain; the two rows east of x 5480.
For the three fixes: `tools/t.sh lc3 sameconn.py 49d3495` ends `connections identical`;
`.venv/bin/python tools/sameconn.py 49d3495` ends `connections identical`.

Round 4: no findings that change a connection.

Round 5 (run 2b, Fable; full review of the gate pair, which is its R31 review, and of the wiring east of the
counter; 2026-11-19 08:35 -0600, a fresh agent on Claude Fable 5.2, against a9f60e4; images `cache/scratch/lc3/review-3/`,
24 used). Told to suspect, for the pair: whether each output box is a buried contact only; the load tie; the
pull-downs' widths and gate ends; the mirror copy at every pad and edge; the supply contacts; anything undrawn.
For the wiring: every pad (contact? does its metal end or run on? a second poly?); taps without a pad in the
crossing field (the follower's candidates on x 6082); rows stepping a track; the output row under the two metals
and the pad (5517,9340); the corner bundle's steps and corners (an off-by-one would change three nets) and whether
the fifth line enters from the east; the diagonals; the VCC metal over the polys; `lc2_w9125`'s poly under the
metal; anything undrawn. Findings, all geometry only:
1. The load tie strip was one rectangle that also covered x 5776-5812, y 9450-9468, field under the load poly
   (the loads printed as W/L 50/33); the load poly is y 9406-9472 (drawn 9418-9460). Redrawn as the two arms of an
   L, the poly lengthened: the loads now print 22/50.
2. The pull-down column is x 5660-5708, not 5655-5708. Changed (48/24).
3. A comment said the metal x 5615-5638 is seen unbroken over the output boxes in both metal shots; it is dim
   there in both (`tl5_tracks.py v 5626` fails at y 9315-9361 and 9409-9460), and what shows metal present and
   no contact is the clean shot (protected cream across each box, red minus green +11 to +28, no hole). Reworded.
Checked and found correct. The pair: both output boxes are buried contacts only; each load's gate joins the
output side only, nothing on VCC east of the tie box; the four supply contacts; gate polys end at x 5728-5733; the
mirror copy at every pad and edge, no second poly on either input pad; nothing undrawn. The wiring: every named
pad is a contact (ring and 12 px centre in both metal shots at 4-5.6x; (5558,9882), (6211,9948), (5993,9623) are
red, not green-holed, in the clean shot, but chip 1's metal shot shows them); END pads end their metals, the
through pads (5517,9340), (6211,9948), (6298,9884) carry them on; no pad has a second poly; the VCC metal has no
contact over rows 7-11 or the two polys; `lc2_w9125`'s poly is continuous with no contact under the metal; the
corner bundle's four steps and corners (no off-by-one), the fifth line crossing x 6450 at y 9455 (it turns north
at x 6465-6480, just outside); rows 9, 10, 11 are the rows at x 5480 and at the pad (5646,9992), every row keeps
its track; the six diagonals cross y 10400 at x 5588, 5653, 5719, 5786, 5852, 5915; no taps (x 6082 at y 9620,
9664, 9747 and five other candidates: no ring in either chip, no widened row); no diffusion under the rows; the
two fields claimed empty are empty. `busl`'s pad (6039,10359) and its row y 10350-10372 lie inside the region,
drawn by `busl` only; the row passes under the nine metals x 6082-6428 with no contact.
Not checked: the corner bundle's steps in a chip-1 view (the follower's two-chip test only); anything beyond
x 6450 or y 10400; the rails' identities to a pad.
For the fixes: `tools/t.sh lc3 sameconn.py a9f60e4` ends `connections identical`;
`.venv/bin/python tools/sameconn.py a9f60e4` ends `connections identical`.

Round 5: no findings that change a connection.

### Run 3's batch (pieces `col`, `k3s`, `k4s`, `k3g` and the old Not done 3-5)

Round 6 (run 3, Fable; full review of the batch, one reviewer; 2026-12-12 16:23 +0000; commit before the round 0dc7cd1b; images in
`cache/scratch/lc3/review-6/`, 20 used). Told to suspect: whether the neck under the clear's row exists at all (if
field, the transistor of `lc2_w8907` is not there), a line across the strip east of the output box, the bands
between the gate rows west of the rail, where the row ends; at `k3s` that outline and poly edge are 8 px apart and
read in chip 1's stripped shots alone; at `k4s` an edge line across either end of the 14 px strip; at `k3g` the two
edge lines across the poly and both flanks, the rail's metal covering the strip's west third; under the rails a
contact or diffusion read as field, and anything undrawn.

What it checked (2.7x to 6x in the four shots; `tools/lc1_mat.py` single pixels in both metal shots and chip 2's
stripped shot; `tools/eof_band.py` and `tools/eof_edgepair.py` re-run with the same figures; the extraction and
`sameconn.py ccf4ed9b`): `col`: the x 4700 line dark on every row y 10007-10301 in both metal shots, with an outline
corner at (4697,10003); no edge across rows 1, 2, a or b between x 4705 and the rail; the x 4738 line y 10127-10178,
the output node's south edge turned south, field east of it (clean shot pink at x 4755-4761, y 10144); the strip
x 4730-4734 bright on every row y 10097-10145 in three shots; the band y 10184-10190 plain to the rail; the row ends
at about x 4756 with ground between its end and the VSS box's outline (x 4764-4768) in chip 1's two stripped shots,
no contact hole. `k3s`: in both chip-1 stripped shots the box's tan ends at x 4972-4976 on rows 10283-10301 and runs
to x 4984 on rows 10250-10268; the line between plate and block (y 10272-10279) is a single edge in both metal
shots. `k4s`: the strip bright on every row y 10081-10156 in three shots; the channel's own edge lines under the
plate (x 5007, x 5036) run on as the strip's two edges. `k3g`: both edge lines (y 10212-10215, y 10281-10287) cross
the open part of the poly in both metal shots; X against a single line, and salmon, one line, tan E on the rail's
side in the clean shot. The old Not done: nothing undrawn in x 5470-5810, y 10090-10410; the patches at E4, W3, B0's
top and E4's foot: metal whole, no ring, no outline of their own; three one-chip blemishes that are not features
(chip 2's metal shot (4768,9968); chip 1 (5108,10180); chip 1's metal shot (5635,10387)).

Findings, both geometry only, neither in the round's diff, both confirmed and fixed:

1. K3's gate strip `P 5075,10174:5095,10305`: its edge lines are at x 5068 and x 5095 in three shots. Confirmed
   (`tools/t.sh lc3 px.py row 10250 5056 5104 2 metal,metal1`: minima at x 5068 and x 5096, chip 1 x 5068 and x 5094).
   Now `P 5072,10174:5093,10305`, inside the two lines.
2. The tie box of K3's load, `B 5015,10281:5050,10316`: the frame's north line is at about y 10290. Confirmed
   (`px.py col 5032 10262 10322 2 all`: the strip's edge y 10272-10278, poly y 10282-10288, the frame's line y
   10290-10300, the interior y 10302-10310, the south line y 10312-10318). Now `B 5015,10290:5050,10316`, and the
   diffusion under it from the frame (`D 5017,10292:5071,10312`, was from y 10283). The cell `lc2_ff` draws its box
   the same 9 px past the frame (the master: `px.py col 4881 8797 8853 2 metal,metal1`, frame y 8817-8827, box drawn
   to y 8836): passed on in the handoff, not changed here.

`tools/t.sh lc3 sameconn.py 0dc7cd1b`: `connections identical`. `.venv/bin/python tools/sameconn.py 0dc7cd1b`:
`connections identical` (2,449 nets, 5,108 transistors, 0 errors, 0 warnings before and after). Overlay
`r3_ov_fix.png` (4x).

Not checked by the reviewer: what lies under the west rail's own edge line (x 4750-4754) in the metal shots (the
clean shot alone has tan through it); `k3s` in chip 2's stripped shot (only the rail's etch line there); the clean
shot in the open at `col` and `k4s` (dark or inverted, not used); the patch at (4780,9186) (in `lc2`'s strip);
`tools/unsure.py` (run by the tracer: "Run 3").

Round 6: no findings that change a connection.

### Run 4's batch (R16: the gate pair, stages E4, B0 west, B0 east, and `eof`'s W3, re-read in the open)

Round 7 (run 4, Fable; full review of the batch, one reviewer; 2026-12-23, started 10:20 +0000, its images 10:21 to 10:38; commit before the round and
reviewed 81bb08e5; images in `cache/scratch/lc3/review-7/`, 38 files). Told to suspect: in the pair, the two redrawn
shapes (the tie box's frame below the plate, field east of it; field at (5641-5660, 9414-9430) and the band still
reaching box and column at both placements) and whether the column stops at the rail's edges (trap 28); at E4, any
place where the copy's 5-6 px offset makes a drawn overlap or gap false, and any difference from the cell; at B0, the
narrow bands between gate rows beside the rails and the narrow strips (Z, the strip beside K4's pad box, the fingers)
taken as diffusion from outlines though chip 2 colours them as field, the neck under the clear's row, the top band of
the east column, an edge across K1's or K2's open diffusion, a line at (4857,10085); at W3, any difference between
`eof`'s copy and the photos; anything in the open that no trace draws.

What it checked (2.4x to 6x in the four shots, mosaics of the copies, `tools/wl_edges.py`, `tools/px.py`,
`tools/opendiff.py`, views with every package outlined at 1.16x and 2.4x, the extraction's equations): the pair at
both placements (the tie box's frame below the plate's edge with field east of x 5808; the band y 9431-9452 in the gap
with field north of it, reaching box and column; the column from x 5659 to x 5709); E4 against `lc2`'s turned copy by
mosaic and by overlay at 3.2-4.8x in the two chip-2 shots, no difference from the cell (edge lines x 5211-5213 on five
rows and x 5204-5206 on six, the neck's line x 5174, K3's gate channel-bright y 9436-9498 in the clean shot); B0's
shapes against the cell's transformed (only pads, row ends and two reviewed lines differ) and a mosaic of master, W3
and B0; the neck (lines x 4701 and x 4738, the strip east of the output box continuous on a column at x 4733, the VSS
band unbroken); the spot at (4857,10085) is the plate's corner; no line across K1's or K2's open diffusion or node X;
strip Z one stretch, and at all three copies node Z tan up to the strip on its two rows in the clean shot with a line
and pink field on the VSS node's row; no line across the strip beside K4's pad box in either metal shot; node T and box
S separate; the top band outlined, red over green by 30 in the stripped shot against 3 outside; W3 equal to the master
by mosaic and four 4.6x views with `TRACE=eof`; nothing undrawn. One-shot artefacts it met: a green stripe in chip 2's
metal shot at W3 (x 4800-4990, y 9735-9748); in the stripped shot a speck at (4721,10209) and a smudge at
(5019, 10121-10133).

Findings, both geometry only, both confirmed and fixed:

1. The pair's VSS rail, `M 5688,9255 y9520 w=46` (x 5665-5711): the rail is x 5664-5719 in both metal shots.
   Confirmed (`tools/t.sh lc3 wl_edges.py row 9380 5640 5740 --layers metal,metal1`: lines at x 5664 and x 5719 in
   both; `row 9400`, `9270`, `9510` the same east line, x 5716-5719). Now `M 5691,9255 y9520 w=54`. The column's east
   edge stays x 5708 (W 48).
2. Node T's box in B0, `B 5189,10163:5219,10197`: the ring spans x 5190-5234. Confirmed (`tools/t.sh lc3 px.py row
   10170 5182 5246 2 metal,metal1,acid,acid1b` and `row 10182`: west line x 5192-5198, centre x 5200-5212, then a line
   x 5214-5222, a sliver x 5224-5228 and a second line x 5230-5234, ground from x 5236: a ring of the kind trap 24
   describes). Now `B 5189,10163:5233,10197`. The cell's box at the master has the same (the reviewer: x 4682-4722
   against the drawn x 4694-4724): passed on in the handoff, not changed here.

`tools/t.sh lc3 sameconn.py 81bb08e5`: `connections identical`. `.venv/bin/python tools/sameconn.py 81bb08e5`:
`connections identical` (2,564 nets, 5,418 transistors, 0 errors, 0 warnings before and after). Overlay
`r4_o_rail.png` (2.8x, both metal shots).

Not checked by the reviewer: the joins inside K1's and K2's tie boxes (one dark band of 10-12 px each, taken from the
cell); anything under rails or thin metals; rows H1-H5 and the wiring east of x 5440 beyond low-zoom views and five
pad profiles.

Round 7 (at 81bb08e5): no findings that change a connection.

### Run 5's batch (R11: the pad on track A', the pair's north VSS contact, E4's two VSS contacts, `eof`'s two at W3)

Round 8 (run 5, Fable; full review of the batch of four pieces, one reviewer; 2026-12-30; reviewed 59f06bc3; images
in `cache/scratch/lc3/review-8/`, 8 files). **The coordinating session started the reviewer, a fresh agent on Claude
Fable 5.2, from this run's brief (`cache/scratch/lc3/brief-8.md`, unchanged) and sent its report back unedited**: the
tracing agent of this run had no Agent tool. Told to suspect: at piece A, a second metal starting at the pad's ring on
the same track, anything arriving from the west, a poly leaving the pad on another side; at piece B, a break of the
rail north (y 9220-9236) or south (y 9272-9286) of the contact, a buried-contact box in place of the contact, the
added contact reaching a poly row or a second diffusion; at piece C, the wider part's west strip (read from a 5 px
sliver between two lines), the contact (5154,9428) on a separate metal, the contact (5138,9556) without a bright
centre in chip 1, the green under the rail at (5101-5130, 9385-9436); at piece D, the wider part's two strips as thin
metals passing the rail, a break at y 9550 or y 9718, the contact (4752,9688); everywhere, the dark and half-bright
runs of `tools/lc3_r11.py`'s strings under a rail, matched to the drawing on views only, and the tool itself.

What it checked (3.3x to 5.8x in the four shots; `tools/px.py` and `tools/lc3_r11.py` at 1-3 px): A: track A' is
metal on both sides of the ring (ring y 9406-9421 and 9436-9445, clean shot pink throughout), `tools/tl5_tracks.py v
5430 9340 9520` has gaps only at the ring, bare ground west of the pad at x 5404-5410, poly leaves east only. B: the
rail's edges run straight from y 9150 to y 9450; the column x 5704 has metal from y 9202 to y 9275 with only the box's
edge line (y 9221-9226); one oval contact, centre (5682,9254), with pits in both stripped shots and no heavy outline;
the tan box one piece, y 9226-9282; the added `C` touches nothing else. C: the west strip is the rail's own metal (row
9545 in chip 1: metal x 5086-5109 unbroken, edge line x 5076-5083; row 9565: the edge back at x 5097-5101; the line
x 5092-5097 is in the clean shot too, an edge underneath); (5154,9428): ring 10 px on the west with the body bright to
x 5128, rows 9391 and 9488 metal right across in both chips; (5138,9556): full-bright centre in chip 2, a greenish hole
in the clean shot, south of it 7 px of ring and the rail at full width (row 9580: x 5102-5148). D: row 9622 one metal
x 4741-4810 in both chips; the column x 4790 continuous through y 9550, 9580, 9718 and 9740 with only 5-10 px lines
that the clean shot also has; both contacts 4 px of ring between centre and body, holes or pits in the clean shot.
`tools/lc3_r11.py` reads what its docstring says. `tools/sameconn.py 0a7c05e8`: connections identical.

Findings, both geometry only:

1. Piece D, `eof`'s `M 4741,9580:4812,9718`: the wider part begins at y 9573-9577, and at y 9573-9590 its north-east
   corner reaches x about 4821 (4812 drawn); no contact under the bulge. Confirmed (`.venv/bin/python
   tools/lc3_r11.py row 9584 4790 4835`: metal x 4802-4819 in chip 2, x 4804-4818 in chip 1, the clean shot protected
   to x 4827; `col 4816 9555 9610`: metal y 9575-9586 in both; `col 4807` from y 9573, `col 4746` from y 9577; rows
   9570 and 9596 dark there). Fixed in `trace/eof.txt`: the rectangle begins at y 9575, and `M 4802,9574:4820,9588` is
   added. Nothing else is drawn under the corner (the cell's poly column x 4818-4838 begins at y 9592).
2. Piece C: both ring centres lie about 5 px north-west of the copy's contacts, (5150,9423) for (5154,9428) and
   (5133,9550) for (5138,9556); the drawn boxes cover them. Accepted and left: they are the cell `lc2_ff`'s contacts
   at its turned placement, whose 5-6 px offset from the photo is run 4's Not done 5.

`tools/t.sh lc3 sameconn.py 59f06bc3`: `connections identical`. `.venv/bin/python tools/sameconn.py 59f06bc3`:
`connections identical` (2,580 nets, 5,421 transistors, 0 errors, 0 warnings).

Not checked by the reviewer: chip 1's metal shot at (5138,9556) (a blotch); whether the U-shaped outline at
(5112-5136, 9436-9482) is a slot in the rail's metal or an outline beneath it (the metal joins north and south of it
either way); the clean shot's green under the rail at (5101-5130, 9385-9436) beyond both metal shots showing unbroken
metal with no line there.

Round 8 (at 59f06bc3): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- From `lc2`: the metal x 5626 is `eof_w16213` (latch B's data); `clk_w` runs north through `lc2` and latch B
  into `lc1` with no contact found; `r10_b5_q`'s metal x 5560 passes through the pad (5560,9166) of
  `lc2`'s gate row 4 and on north into `lc1`. `lc3`'s shapes start at y 9255: the joins are made by
  `lc2`'s items drawn to y 9256. `lc2_w9125` (x 5924-5940) enters at y 9233 and runs to about y 9540,
  then east along y 9525-9545 (undrawn here). At y 9233: `lc2_w9034` (x 5255), `lc2_w9210` (x 5342),
  `lc2_w9079` (x 5518) and the rails have ports in `ports.d/lc2.txt`; the stack under the east rail at
  y 9160-9300 has its top gate in `lc2` (`lc2_w9034`, node `lc2_w9171`), its second gate and load here.
  The clock of `lc2`'s ripple counter, `lc2_w8475`, comes from the south (an L-shaped metal at
  x 4553-4575, y 9190): this strip is in the end-of-frame lead group (`eof` (d)).

## Corrections (coordinator, from the handoffs of 2026-11-19, second batch)

- Inventory, "one drawn item, a short horizontal piece near (4800-4975, 9737), owner not looked up":
  nobody's. It is a green stripe in the chip-2 metal photograph itself, absent from chip 1's metal shot
  and from both stripped shots (`eof` run 6, whose reviewer looked round every pad of `ff3`).

## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- Line 1 of the nine metals at y 10400 (x 6082) **is `rst_a`** (`eof` run 9; renamed by the refresh
  of 2026-11-19).
- `lc2_w9125`, "a metal from the east" at (6450,9798) (`ports.d/lc3.txt`): the metal runs east only to
  x about 6515 and turns north there on a track x 6514 (followed to y 9532, end not read;
  `tools/follow.py 6480 9798 E --gap 16`). It does not touch `rcs_e4`'s metal x 6552-6564 (`busl`, run 3).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The fifth corner-bundle line ("comes from a metal that enters from the east at (6450,9455)") is `rst_c` (`eof` run 13, piece `rc`); the ripple counter's clock comes from `lc3_w9947` (piece `ck5`). The lines 2 and 3 of the nine that leave south are `res_b` and `lpstb_b`, the first is `rst_a` (`eof` runs 10-11). `r10_b6_q` and `lc2_w9125` are still not followed east of x 6450 (R26).

## Corrections (coordinator, from the handoffs of 2026-11-20)

- The six diagonals and the two polys at y 10400 ("sources and destinations not followed"): followed through the left bus field by `busl` run 9 (pieces `e6`, `p2`; no uncertain item). `cdp3_cw_c7`..`cdp3_cw_c2` are six through lines: they keep their order through a nest of Ls and run down six tracks (x 5322 .. 5105) out of the field at y 15000 with no tap (believed from the follower: each ends at one row of the left array's lower part). `rst_n`'s poly (5475,10400) runs to the track x 4909 and down the field's west edge to `bl0`'s wide inverter: `rst_ma` = NOT `rst_n`. `eof_w16213`'s poly (5541,10400) is a second branch of that net: by a row y 10706 to a pad (4822,10708) and the track x 4822 south out of the field. All of this package's ports at y 10400 are now met but the VCC metal.

## Corrections (coordinator, from the handoffs of `busl` run 15, 2026-11-21)

- The table of crossing rows, row 10 (y 9990, "END pad (5646,9992) of `clk_w` | the east edge"), and "`clk_w` runs north through `lc2` ...": the row runs on east of x 6450 to an end pad (6817,9991), and the wire goes down the whole left bus field on the track x 6819 / x 6754 (`busl`, pieces `xm`, `x68`) and on in `bl0`'s ground. Neither end is identified.

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- Ports `vcc` (4924-4980,10600), `vcc` (5340-5390,10600), `vss` (4752-4802,10600): the two VCC metals are one metal (a band y 10597-10645 joins their feet; `busl`, piece `va`), and the west rail's foot turns west and south (piece `vc`).

## Corrections (coordinator, from the handoffs of `busl` runs 17-18, 2026-11-24)

- `lc2_w9125` and `r10_b6_q` (metals that turn south on x 6428 / x 6342, "east ends not followed"): `lc2_w9125`
  comes from the end pad (6514,9535) of `lc2_w9125`'s own poly (the row `lc3` draws to its port (6450,9537)), by a
  metal south on x 6514 over six poly rows without a tap and west along y 9798: one net with `lc2_w9125`, the
  stage-select gate's output (`busl` run 17, piece `qc`; the wire firm, the name resting on `lc2`'s Ambiguity 8).
  `r10_b6_q` runs on east and north as line Q to the poly rows y 7474 / y 7300, drawn to x 7600, no tap
  (piece `qa`). Evidence: `notes/blocks/busl.md`, "Pieces `qc`, `qa`, `qb` (run 17)".
- The six poly rows `cdp3_cw_c7` .. `cdp3_cw_c2` ("come from the east edge"): each runs straight on east of x 6450
  for 1,150 px, without pad, contact or tee, onto `cdp3`'s channel D rows at x 7600: they are `cdp3_cw_c7` ..
  `cdp3_cw_c2`, row C's west outputs (`busl` run 18, piece `w6`; firm). With `busl`'s piece `e6`, `bl0` and
  `eof`'s piece `rj`, row C's bits reach the selector of the left array's rows s8-s13 (believed R12's bits 0-5,
  through AMB-040).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- The thin metal x 5626 over the gate pair's two output boxes (this block's m5626), its step west and its end pad
  (5540,10165): it is **latch B's data line**, `eof_w16213` = NOT `rst_lat` (`eof` run 79; one name since the refresh of 2026-12-01), not the ripple
  counter's clear; the clear is track B / B' and row 11 (`lc2_w8907`), as the comments in `trace/lc3.txt` say. The two
  names were one net until `eof` run 79 took `lc2`'s contact (5622,8910) out.
- For R41: `M 5626,9255 y9520 w=24` is drawn plain over this block's two output boxes, where trap 27 would have `?M`;
  the join of latch B's data to its driver runs through both (`eof`'s Ambiguity 258). The two boxes are the reference
  for `lc2`'s box of the same build: read here without a contact (review rounds 1 and 5), and `eof` run 79 reads
  `lc2`'s the same way. **Not changed** (a task of R41 and R65 for this block).
- `clk_w` (the thin metal x 5746-5766; "where they go is not followed"): the CLK pin through two inverters, from
  the cell row by the CUDISP pad north to the second gate of the NOR that drives `ral_stb` (`eof` runs 78, 80).

## Corrections (coordinator, from the handoff of `eof` run 85, 2026-12-01)

- The metal x 5615-5638 (`M 5626,9255 y9520`, latch B's data line) over the two output boxes of `lc3_inv`
  (y 9317-9352, y 9410-9459), which the corrections of 2026-11-30 above left as a task of R41 and R65: **re-read by
  `eof` run 85** (piece `m5626s`; `notes/blocks/eof.md`, "Run 85"; review round 102): no contact, one metal, as
  drawn. The lower box's west interior is near neutral in the clean shot (red minus green -9 to +9 at
  (5612-5620, 9433)), not green and without pits. No uncovered copy of these boxes exists as a control (`eof`'s
  Ambiguities 282, 283). No change in the trace.
- For R31: that run's Fable re-read and review covered of this block only this metal over the two boxes and, by the
  text tools, the metal x 5756 over y 9256-9520; `clk_w`'s row 10 here was not re-read.

## Record: the status texts of runs 1-2b

2026-11-19 08:15 -0600, run 2b: **the gate pair's wires, the track field and the crossing field are drawn** (wiring only, no
transistor; section "The wiring east of the counter"), reviewed with the gate pair (round 5, which is the pair's
Fable review: R31 done for `lc3`). **The strip is drawn but for its edges.** Three joins come out of it: the pair's lower inverter drives `lc1_w7170`, its upper
inverter drives `lc2_w9079`, and stage B0's clock is `lc2`'s through line `lc3_w9947`.

2026-11-19 07:44 -0600, run 2 (Matt Godbolt, on Claude Fable 5.2). **Two stages of `lc2`'s ripple counter are drawn
here**: stage E4 (a copy of `lc2`'s flip-flop cell `lc2_ff`, turned) and stage B0 (the same four
gates folded over both columns, drawn by hand), both reviewed (rounds 3 and 4), 37 new transistors (E4's top one is also in `lc2`'s drawing). With `eof`'s piece `ff3` (stage
W3, on main since 2026-11-19) the counter has five stages and its order is known. What was open then (everything east of x 5480) is run 2b's.

Split with `eof` (Tom Seddon, run 6, whose claim covers the corner x 4400-4750, y 9100-9700): the west copy,
stage W3, was drawn by both of us within minutes; `eof`'s `ff3` reached its branch first, so this file's drawing of
it was removed (it was in this package's review round 1, which found it as `eof` has it). What is kept from it
here: track B from `lc2`'s end to its END pad, and the middle rail.

Run 1 (dp111, 2026-11-18 04:48 +0100): the gate pair drawn on claude-opus (section "Gate pair at 6x"), reviewed
on claude-opus, and on Fable in round 5. The inventory below was read at 0.62x and
1.22x; everything in it that is not in a later section is "seen", not traced.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- `r10_b5_q`'s source (line 461, item 1; line 699; "north, not followed"): the row `busl_y7432` (old name) (`lc1` run 3), driven by R10's bit 5; `r10_b6_q` is R10's bit 6
  (`cdp2`, 2026-12-17). So the blink bits choose: `lc2_w9125` takes the ripple counter's fourth or fifth output by R10 bit 5.
- Stage E4 (a copy of `lc2_ff`): the cell has no uncertain item since `lc2` run 12; K3's load is 51/29, not 70/32. `lc3_w9644`, `lc3_w9696`, `lc3_w9774` are firm.

## Corrections (coordinator, from the handoffs of 2026-12-24, third pass)

- "The audit's groups", `ur`'s box `D 4265,9216:4452,9493` at x 4405-4414 among the "D-on-field" groups, "to a line at x 4421": the box is diffusion there
  (`ur` run 8, piece A: weak in chip 2, bright green in the clean shot). The strip is the 8 px beside the gate line's margin, and the line x 4421 is that
  metal's own west edge.
