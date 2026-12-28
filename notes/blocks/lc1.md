# lc1: left-centre random logic, the top strip (x 4400-6450, y 6900-8067)

Package `lc1` (part 1 of 3 of the left-centre logic; `lc2`, `lc3` are the strips south of
y 8067 and y 9233). Trace: `trace/lc1.txt`. Views and the survey: `cache/scratch/lc1/`
(`survey.md` lists every measurement with the command that gave it). Traced by Chris Evans'
session (the claim is held for it by mattgodbolt; no write access yet, so the branch goes in
as a pull request).

## Status

2026-12-28 15:53 +0000 (run 6). **The strip and the band above it (x 4400-6450, y 6350-8067) are drawn, by this
package and by `eof`, `busl`, `urch`, `tla`, `lc2`'s cell copy; nothing is known to be undrawn, and no `?` item
is in the file.** This package's own: gate column W (x 4750-5100, y 6940-8067: eight gates, 17 transistors) and
where its wires go, gate E1 of cluster E (2 transistors), latch D's upper unit (5 transistors, a copy of
`tl1_ub`; the lower unit is `lc2`'s), the supply metals of run 3 and `r10_b5_q`'s source side. 24 transistors in
the file; full extraction with every trace file: 2,580 nets, 5,421 transistors, 0 errors, 0 warnings.
`tools/openports.py --prefix lc1`: no open end but the port `lc1_w7862` (6103,8067), which is joined in the
extraction (`lc2`'s cell copy carries the thin metal on).

**Run 6 (re-reads, nothing redrawn; "Run 6")**: R11 at the two contacts `tools/padjoin.py` lists in the strip,
`rst_c`'s pad (5583,7519) (the metal from the west and the branch north are both on it) and `eof`'s pad
(5537,7561) (its metal leaves west; `ral_stb`'s arm east of it is a separate metal, 10 px of open poly between):
both as drawn. R94: no drawn poly of the strip ends over field without a pad, a tie or a gate at its end
(`tools/lc1_r94.py`: pad 18, tie 18, gate 17, free 0), and the three gate ends beside thin metals are overhangs
of drawn gates. Review round 8: no findings that change a connection.

**Run 5 re-read every gate and diffusion of the file that lies in the open (no metal above) in the two chip-2
shots (R16; "Run 5")**: the column had been calibrated "in the open" with `tools/classmap.py --open` in 2026-11.
Every connection is as drawn. Sizes changed (geometry only, `tools/sameconn.py`: connections identical): gate
1's load channel is the full height of its VCC box (W 68, drawn 30: a patch of the drain strip had been drawn as
poly over field); the pull-downs of gates 4, 5, 7 reach 33 px west of the rail under the row (W 130, drawn
98-110); gate 8 has no device east of the rail (W 44, drawn 77); gate 6's east edge is at x 5013 (W 68, drawn
77); the load channels of gate 6 and gate E1 by 5-9 px. Ambiguities 2 and 3 (how far the channels reach) are
settled by measurement; review round 7 found nothing (one width rests on a join hidden under a metal's edge,
Ambiguity 10). Earlier runs: run 4 re-read the three thin metals drawn plain over boxes (R41, R35(a))
and drew the load tie of latch D's upper unit firm at its own place (R35(b), R46), so `lc1_w7040`'s equation,
and with it the whole path from the latch to `lc_step`, is firm.

```
lc_step   = NOT lc1_w7040                      firm (and the join to ur's lc_step poly is drawn)
rcs_x1 = NOT lc1_w7170                      firm
rst = NOR(lpstb_b, res_b)          firm
rst_n = NOT rst                      firm
rst_a = NOT rst_n                      firm
rst_b = NOT rst_n                      firm
rst_c = NOT rst_n                      firm
lc1_w7990 = NOT rst_c                      firm
lc1_w7780 = NOT lc1_w7733                      firm (cluster E, gate E1)
lc1_w7040 = NOT( rst_c  OR  ck_out AND lc1_w7862  OR  lc1_w7928 )
                                               firm since run 4 (the load's tie read and drawn at this copy's place)
```

("firm" as `tools/unsure.py --equations` uses it: no `?` item in the trace is involved.)

**The scan line counter's step pulse is made here**: `lc_step` (which clocks the scan line counter and the 4-bit
counter `c4l`, `notes/blocks/ur.md`) is gate 1's output, an inverter of the poly row `lc1_w7040`, which is the
output of latch D's upper unit in cluster E: `lc1_w7040` = NOT(`rst_c` OR `ck_out` AND `lc1_w7862` OR
`lc1_w7928`), with `lc1_w7862` and `lc1_w7928` from the latch's lower unit in `lc2` (data `lc1_w7780`, clear
`rst_c`; `notes/blocks/lc2.md`). The rest of the column is the reset tree: `rst` = NOR(`lpstb_b`, `res_b`), its
inverse `rst_n`, three inverters of that (`rst_a`, `rst_b`, `rst_c`), and `lc1_w7990` = NOT `rst_c`, whose
inverse in `lc2` is `rst_cnt` (`eof` run 81). Gate 2 (`rcs_x1` = NOT `lc1_w7170`) is a separate inverter; its
input comes from the south on the thin metal T1 (`lc1_w7170` = NOT `rst_c`, `lc3`).

## Inventory

Supply rails (metal, both run through the whole strip and on):

| Rail | x | What |
|---|---|---|
| rail 1 | 4755-4803 | VCC, by structure: every load's contact box lies under it. Not followed to a pad |
| rail 2 | 4928-4980 | VSS, by structure: every pull-down's source contact lies under it. Its top is at y 6948; from there an arm goes west (y 6975-7028) and north along x 4842-4893 out of the strip |

The column's build (calibrated on gate 2, in the open; `survey.md`, "Vocabulary here"):

- **Load**: a diffusion box under rail 1 with the VCC contact, a poly block just east of the
  rail in the open, the channel under it, and the output diffusion leaving east. The load's
  gate is tied to the output by a buried contact box on an extension of the poly block
  (top or bottom) over a stub of the output diffusion.
- **Pull-down**: the output diffusion runs east under rail 2; a poly row crosses it there and
  for 30-60 px beyond the rail's east edge (one wide device; in gates 1, 4, 5, 7 also 20-25 px
  west of the rail), with the VSS contact on the other side of the row, under the rail.
  (Corrected 2026-12-23, run 5: in gates 1, 4, 5, 7 the device runs from x 4909, 19 px west of the rail's
  edge line, to x 5042; in gate 2 to x 5012, in gate 6 to x 5013; **gate 8 has nothing east of the rail's
  box edge, x 4989**; gate 3's two are on the column x 5000-5040. "Run 5".)
- **Output**: east of the rail the output diffusion ends under a poly box with a buried
  contact (nested outlines in every shot, x about 5010-5048); the poly leaves east or north.
- Colours here: under the rails field is pink, diffusion tan, a gate bright salmon; in the
  open field is olive, diffusion pinkish-tan between dark edges (green where it is wide),
  poly orange and textured. `tools/classmap.py --open` segments this area well.
  (2026-12-23, run 5: that tool is wrong in the open, tracing guide trap 18; every open gate and diffusion
  of the column was re-read in the chip-2 shots, "Run 5". What it had got wrong here: one patch of diffusion
  drawn as poly, and four channel extents.)

| Gate | y | VCC contact | VSS contact | Gate row (poly) | Output |
|---|---|---|---|---|---|
| 1 | 6960-7100 | (4777,7025) | (4960,7075) | y 7030-7050, from x 4893 east past x 5140: `lc1_w7040` | box (5006-5053, 6985-7022), poly north beside it and north-west to (5021,6890): `lc_step` |
| 2 | 7107-7245 | (4777,7138) | (4960,7215) | y 7158-7182 to the pad (5082,7170); metal south and west to the thin metal T1 (x 5030-5046), which runs south out of the strip: `lc1_w7170` | box (5008-5048, 7116-7156), poly east to the pad (5082,7105), metal M_a (x 5070-5090) north out of the strip: `rcs_x1` |
| 3 | 7275-7375 | (4777,7315) | (4960,7215) and (4960,7388) | two rows from the east crossing a diffusion column under T1 (x 5022-5040): `lpstb_b` (y 7248-7267), `res_b` (y 7334-7352) | box (5010-5046, 7284-7320) on the column between the rows, poly east to the pad (5082,7302), strap M_c1 south to the pad (5082,7388): `rst` |
| 4 | 7402-7505 | (4777,7442) | (4960,7388) | y 7420-7447 from x 4892, east and up to the pad (5082,7388): `rst` | box (5024-5050, 7464-7490), poly east to the pad (5083,7474) on the metal M_c2 (x 5073-5093), which runs south out of the strip: `rst_n` |
| 5 | 7525-7632 | (4777,7572) | (4962,7525) | y 7552-7578 from x 4892 to the pad (5082,7563) on M_c2 | box (5024-5050, 7590-7620), poly row east along y 7597-7615: `rst_a` |
| 6 | 7668-7755 | (4777,7722) | (4960,7655) | y 7681-7701 to the pad (5082,7692) on M_c2 | box (5012-5048, 7713-7747), poly row east along y 7725-7743: `rst_b` |
| 7 | 7785-7897 | (4777,7830) | (4958,7790) | y 7809-7835 from x 4892 to the pad (5082,7822) on M_c2 | box (5012-5048, 7853-7882), poly row east along y 7855-7873 and a poly south under M_c2 (x 5072-5092) to gate 8's row: `rst_c` |
| 8 | 7923-8017 | (4777,7968) | (4955,7910) | y 7942-7962, east to the poly under M_c2 | box (5012-5048, 7983-8012), poly east and south under M_c2 out of the strip: `lc1_w7990` |

A ninth gate of the same build straddles the south boundary (VSS contact (4955,8045), gate
row y 8076-8099): `lc2`'s.

## Logic

Traced (the equations above are what `tools/netlist.py` recovers):

- Gates 1, 2, 4-8 are inverters; gate 3 is a NOR of two.
- Gate 3's two pull-downs (W about 38) lie east of rail 2, their east half **under the thin
  metal T1**: the output band passes under rail 2 without a device (pink field either side
  of the band there), joins a diffusion column x 5002-5040 (its west edge is the dark line at x 4999-5002 that
  crosses both rows in the metal shot; the rows' end caps are at x 4984), and the two rows cross that
  column above and below the output box. Evidence: `px.py col 5031` (tan diffusion at y
  7232-7244, 7274-7280, 7325-7328, 7361-7370; bright salmon gate at 7250-7262 and 7337-7349)
  against `px.py col 5046` (pink field above and below both rows). Above the upper row the
  column turns west (y 7228-7244) into gate 2's VSS box; below the lower row it turns west
  (y 7358-7374) into gate 4's VSS box.
- T1 is the metal on gate 2's row pad: from the pad (5082,7170) south to y 7226, west to
  x 5035, then south, straight, centred x 5039 (corrected 2026-12-12, run 4: it was drawn centred x 5043 down to
  y 7380 and x 5038 below; its edge lines are at x 5028 and x 5050 all the way, "Run 4", T1). Over y 7240-7380
  its west half lies on gate 3's diffusion column and is dim in both metal shots (traps 19, 22); the clean shot
  is protected under it all the way. No pad on it inside the strip.
- M_c2 carries `rst_n` from gate 4's output pad to the row pads of gates 5, 6, 7 and on
  south. Four poly rows pass under M_c1 / M_c2 without contact: `res_b` under M_c1,
  `rst_a` and `rst_b` under M_c2, and the two vertical polys of `rst_c` and
  `lc1_w7990` lie under M_c2 lengthwise (text maps against the known pad (5082,7563): bright
  metal, protected poly, no green hole; `survey.md`).
- Sizes (W/L from the extraction, since run 5, 2026-12-23): loads 68/37 (gate 1), 37/44 (2), 25/60 (3),
  66/38 (4), 65/40 (5), 35/47 (6), 68/40 (7), 27/60 (8); pull-downs 134/20 (1), 67/24 (2), 38/19 and
  38/18 (3), 130/27 (4), 130/26 (5), 68/20 (6), 130/26 (7), 44/20 (8). (Before run 5: gate 1's load 30/37,
  gate 6's 40/47; pull-downs 138 (1), 110 (4), 99 (5), 77 (6), 110 (7), 77 (8).) Gates 1, 4, 5, 7 are one
  build (the load's channel the full height of the VCC box, a pull-down 130 wide); gates 2 and 6 another
  (load 35-37 wide, pull-down 67-68); gates 3 and 8 the weakest (load 25-27/60). The ratio of pull-down
  to load (W/L over W/L) is now 3.3-4.9 in every gate; gate 1 (8.3) and gate 8 (8.6) had stood out.

### Where the column's wires go (wiring, traced)

| Net | Route (all drawn) |
|---|---|
| `lc1_w7040` (gate 1's input, the inverse of `lc_step`) | row y 7030-7050 east to x 5150; south-east as the lowest line of the diagonal poly bundle (centre line x = y - 1890) to (5454,7344); east as a poly row y 7334-7354 across the crossing field (under a dozen vertical metals; two metals lie on it lengthwise without contact: x 5575-5678, which is `rst_c`'s own branch north, and x 6098-6307) to a pad with a contact (6341,7345); metal east along y 7337-7355 to x 6472 (22 px outside the strip), south along x 6463-6481 to a pad with a contact (6471,7930); poly west along y 7944-7962 to its end at x 6126, against a diffusion in gate cluster E (not drawn, not resolved) |
| `lpstb_b` (gate 3) | row east to a pad (5235,7258); metal V3 (x 5224-5246) north out of the strip |
| `res_b` (gate 3) | row east to a pad (5190,7345); metal V2 (x 5180-5200) north out of the strip |
| `rst` (gate 3's output) | besides gate 4: a poly row y 7379-7397 from the pad (5082,7388) east across the whole strip and out at x 6450 (seen to x 6710) |
| `rst_a` (gate 5's output) | row east to a pad (5124,7605); metal M_b (x 5115-5135) north out of the strip |
| `rst_b` (gate 6's output) | row east to a pad (5126,7735); metal east, north along x 5159-5181, east along y 7425-7447, north as V4 (x 5288-5310) out of the strip |
| `rst_c` (gate 7's output) | row east to a pad (5126,7866); metal east, north along x 5202-5222, east along y 7510-7530 to a pad (5299,7520); poly east under the metal V5 to a pad (5429,7520); from it metal east to a pad (5583,7519), from which a poly row goes on east along y 7509-7527 to a pad (6253,7517), where the metal x 6247-6263 takes it south to latch D's clear row (pad (6255,7996)) and out of the strip, and a metal goes north (x 5576-5592 to y 7346, east along y 7338-7354 to x 5668, lying on `lc1_w7040`'s row without contact, north along x 5660-5676 to y 6976, east to x 5713, north out of the strip); and from the pad (5429,7520) metal south along x 5419-5439, a jog east at y 8003, out of the strip at x 5466-5486 |

### Gate E1 (cluster E), traced

`lc1_w7780` = NOT `lc1_w7733`. An inverter of the column's build under the cluster's east VSS rail
(x 6015-6063): VCC box x 5843-5898 under the cluster's VCC rail (x 5840-5892, contact (5862,7768)), load poly
x 5900-5942 with the channel under its lower block (y 7748-7781; run 5: edge lines across the poly at y 7746 and 7783), tie box (5959-5983, 7711-7745) under the thin
metal x 5965-5982, output band y 7748-7777 east under that metal and the rail, pull-down row y 7724-7744, VSS
contact (6043,7702), output box (6105-6134, 7760-7792). Input row east to a pad (6298,7713), metal north to the
pad (6297,7561) at the east end of the poly row y 7561 (drawn 50 px; its west end is the pad (5537,7561)).
Output row y 7772-7788 east through a pad (6296,7781) and out of the strip; metal south from that pad out of
the strip.

Believed: nothing beyond what is said under Status.

### Latch D, upper unit (cluster E, x 5887-6142, y 7833-8043), traced

`lc1_w7040` = NOT(`rst_c` OR `ck_out` AND `lc1_w7862` OR `lc1_w7928`): firm since 2026-12-12 (run 4: the load's tie
read at this copy's own place and drawn outside the cell, "Run 4", piece tie; until then marked by the cell's `?` tie).

The gate group that two passes could not read by itself is **`tl1`'s unit `tl1_ub` turned 180 degrees**:
`@inst tl1_ub 3352,3243 rot=180 o=2662.5,4695` (`findcell 2535 4590 2790 4800 --layer acid1b`: 0.75, centre
(6014,7938); `lc2`'s latch B as the master, mirrored: 0.78). The copy maps master (x, y) to (8677 - x, 12633 - y).
It was found when `lc2`'s notes (dp111, merged 2026-11-18) described latch B, 290 px to the south-west: the two
latches stand back to back on the VCC rail x 5840-5892. Overlays `eyes/latchD-ov-c.png` (4.6x clean),
`eyes/d-ov1.png`, `eyes/d-ov2.png` (3.2x clean and metal): every outline lies on a feature within about 5 px.
Side by side with latch B mirrored (`eyes/cmp-c.png`, `eyes/cmp-m.png`, 3.4x): the same structure line for line,
the rounded outline in the gap x 5978-6016 included; the one difference is at the output box, where here a poly
row leaves east (`lc1_w7040`) and latch B's box has a closed stub.

The unit is a four-input gate on the node of the box (6100-6126, 7940-7968), which the row of `lc1_w7040`
(y 7944-7962) joins: a load (channel at (5930,7998), VCC box under the rail, contact (5865,8027)) and three
paths to VSS:

| Path | Device(s) | Gate |
|---|---|---|
| clear | (6106,7999), 35/18, to the VSS box of the contact (6049,8023) by the arm y 8017-8035 | row y 7988-8006, east to the pad (6255,7996) on the metal x 6247-6263, which comes from the pad (6253,7517) at the east end of `rst_c`'s row and runs on south (followed to y 8218): **`rst_c`** |
| series pair | (6058,7918), 83/19, on the output side; (6058,7872), 81/21, on the VSS side (the copy's own VSS box y 7808-7858, contact (6047,7832)) | lower row y 7900-7918, east to the pad (6213,7908) on the metal x 6204-6221: **`ck_out`**, the enable. Upper row y 7859-7881, east end the pad (6117,7862) on the thin metal x 6096-6110 (the cell's), which runs south out of the strip: **`lc1_w7862`** |
| third | (5956,7878), 43/22, on the strip under the thin metal x 5965-5982 | the poly from the pad (5929,7929), which a thin metal x 5918-5932 joins to the south: **`lc1_w7928`** |

`ck_out`'s metal comes from the north: x 6007-6025 from beyond y 6900 (`follow.py 6012 7410 N`: straight to
y 6150), east along y 7421-7439, south along x 6204-6221 through the pad and on south, where `lc2`'s lower unit
has its enable row (`follow.py 6213 7950 S`: contact candidate (6212,8141)). No tap seen on it in the strip.

What the lower unit is (believed, from `lc2`'s latch B, the same pair of cells; nothing of it is drawn):
`tl1_ua` at `3351,3703 rot=180 o=2662.5,4465` (findcell 0.68, centre (6014,8168)), an inverter of the data and
the gate NOT(data AND enable OR `lc1_w7040`). Then `lc1_w7862` is the inverse of the data, `lc1_w7928` the
other half's output, and the pair is a latch that is open while `ck_out` is high and cleared by `rst_c`
(`lc1_w7040` low, so `lc_step` high). The latch's data arrives in `lc2`.

Colours that had misled the earlier passes, settled by the copy: the strip y 7837-7854 (x 5937-6075) is the
cell's diffusion joining the two VSS-side ends (its chip-2 colours read as poly here); the row of `rst_c`
along y 7517 is dark red-brown in the clean shot at x 5640-5750 and x 6065-6160, which is poly with no metal
near it (`notes/layers.md`), orange in both chip-2 shots (`eyes/d-r12.png`, 5x).

## Run 3 (2026-12-12): the supply metals no package had drawn, `r10_b5_q`'s source side, R43

The survey (`tools/undrawn.py 4400 6350 6450 8067 --cell 150`, the same with `--layers DPM`, and
`tools/bd1_audit.py 4400 6350 6450 8067`) found the strip drawn but for five metals. Three pieces of wiring and
one re-read; no transistor; one join of two named nets.

### S1. The three rail legs from `tl4` (x 4660-4900, y 6350-8067), traced

`tl4`'s legs RA (`vss`, its `M 4691,5785 y6350 w=48`), RB (`vcc`, `M 4777 ... w=46`) and RC (`vss`, `M 4865 ...
w=46`) leave its strip at y 6350 and run straight south. Edge lines in both metal shots (`px.py row 6800` and
`7700`, minima): RA x 4664.5 / 4719, RB 4751.5 / 4805.5, RC 4838 / 4892. Drawn `M 4692,6350 y8067 w=48`,
`M 4779,6350 y6905 w=48`, `M 4866,6350 y6905 w=48`.

- **RB is rail 1** and **RC is rail 2's arm** (both drawn from y 6900 since run 1): one metal each, no step at
  y 6900 (`a1_bot.png`, 2.2x, metal and clean shot).
- **RA runs the whole strip** over plain field onto `lc2`'s west rail feed (its port `vss` M 4668-4712,8067):
  `a2_ra_n.png`, `a2_ra_s.png` (2.2x, both metal shots and the clean shot: plain metal, plain pink field with the
  grey-khaki centre stripe of trap 1; the dark specks on it lie at different places in the two chips).
  `tools/railprof.py 4672 4712 6340 8080` calls ten short stretches "diffusion" south of y 7088: specks and the
  centre stripe (trap 18), none with an outline.
- **In the band nine poly rows (y 6367, 6412, 6456, 6498, 6541, 6585, 6628, 6672, 6715) pass under all three
  legs without a contact**: no ring on a rail in either metal shot, the rows salmon right through in the clean
  shot with pink between them (`a1_top.png`, 2.2x; `tools/railprof.py` on each leg: "poly over field" and
  "field" only; `tools/tl5_tracks.py v` down each centre line lists only the field stretches between the rows,
  red minus green 2-18 under the rail's middle, trap 1).

### S2. `tl6`'s ground leg and the strap of cluster E's VSS rails (x 5750-6070, y 6350-7570), traced

The west leg of `tl6`'s wide ground metal (its `M 5908,5977 y6350 w=52`) runs south over 23 poly rows into the
strap that joins cluster E's two VSS rails (`eof`'s rail x 5667-5713 by its leg x 5756-5800, and this package's
east rail x 6015-6063). Edge lines x 5881.5 / 5935.5 at y 6780, 7090 and 7495 in both metal shots. Drawn
`M 5908,6350 y7535 w=48` and the strap's north part `M 5756,7530 x6062 w=24` (y 7518-7542; `eof`'s
`M 5756,7553 x6062 w=26` is its south part, drawn "from y 7540: the claim's edge").

- No contact on the leg: `tools/railprof.py 5889 5929 6340 7600` has only "poly over field" and "field"
  (23 rows); `b3_leg_a.png`, `b3_leg_b.png` (2.9x, both metal shots and the clean shot: no ring; specks differ
  between the chips); `b1_n.png` for y 6340-6640.
- **The strap's north edge is at y 7518, not 7508** (`eof`'s comment) **and not over all of `rst_c`'s row** (this
  file's old comment): `px.py col 5800` and `col 5990 7490 7580 1 metal,metal1` each have two minima 9 px apart
  at the top, y 7506.5 (the north edge line of `rst_c`'s row y 7509-7527) and y 7515.5 (the metal's edge line),
  and on `px.py col 5700` (west of the strap, the row in the open) the row's rows y 7520-7526 are dark where under
  the strap they are bright (chip 2 177-188 red against 92-98). So the strap lies on the south half of that row
  and on all of `lc1_w7733`'s row (y 7552-7570). No contact on either: no ring in `b2_bar.png` (3.6x, both metal
  shots and the clean shot), no hole on `tools/tl5_tracks.py h 7519 5760 6060`. The strap's ends: edge lines
  x 5752 and x 6065 (`px.py row 7535`).

### C. `r10_b5_q`'s source side: one net with `busl_y7432` (old name) (x 5370-6450, y 7410-8067), traced

`lc2`'s row 4 metal (`M 5430,8067 y8303 ...`: the upper input of `lc3`'s inverter pair, `lc2_w9079` = NOT
`r10_b5_q`, and a gate of `lc2`'s AND-OR-INVERT `lc2_w9125`) was a port "north into lc1" with nothing drawn
beyond, and `busl`'s row `r10_b5_q` a port "on west ... to a pad (5536,7432) with a metal from the west (lc1's
ground; not drawn)". They are the two ends of one wire:

- **The thin metal** `M 5549,7434 x5387 y8041 x5430 y8067 w=14`: from `lc2`'s metal at x 5423-5436 (`px.py row
  8058`) a jog west along y 8035-8047 (`px.py col 5408`), north on x 5380-5393 (`px.py row 7700`: edge lines
  x 5376 and 5397, the clean shot pink x 5376-5400), east along y 7428-7441 (`px.py col 5450`) to the pad.
  `tools/follow.py 5388 7700 N --gap 16` and `S` give those corners; `tools/tl5_tracks.py v 5387 7445 8032`: no
  metal in both shots only at y 7501-7512 and 7525-7533 (the two edges of `rst_c`'s row y 7505-7525, which it
  crosses without a pad), no hole; `h 7434 5392 5560`, `h 8038 5380 5440`, `v 5429 8040 8075`: nothing but the
  pad. It runs beside `eof`'s poly column x 5403-5417 (the C-shaped poly), not over it (`c1_bot.png`, 2.5x).
- **The end pad (5537,7432) is a contact**: a ring (x 5526 / 5551, y 7419 / 7446) with a bright centre in both
  metal shots, a green hole x 5530-5546, y 7424-7442 in the clean shot (139/167/85), a pitted box in chip 2's
  stripped shot (`c3_pad.png`, 4.5x, four shots; `tools/tl5_tracks.py h 7434`: hole at 5537, 16 px, red minus
  green -27). The metal ends on it (no metal east of the ring); the poly leaves east only (pink field west and
  north, a field edge south). `P 5519,7415:5557,7449`, `C 5538,7433 s=22x22`.
- **The row y 7421-7441** (edge lines y 7420 / 7442 at x 5700) from the pad east to `busl`'s `P 6445,7431 ...`:
  `P 5550,7431 x6450 w=20`. Read every 3 px on y 7429 and 7432 in the clean shot (`px.py row 7432 5552 6452 3
  acid1b,acid,metal`): poly all the way, cream under metal and dark red-brown in the open (x 5640-5810,
  6222-6285: orange in both chip-2 shots, `c2_row_w.png`, `c2_row_e.png`, 2.6x, three shots); the only samples
  that are not poly-coloured are the dark bars of 6-15 px at the margins of the metals that cross it (x
  5558-5567, 5597-5600, 5819-5825, 5858-5873, 5990-5999, 6227, 6446), and on each of those chip 2's metal shot
  has open poly (orange, blue 45-58; trap 33's "a knot hides a break").
- **No tap on the row**: it passes under the thin metals x 5582 and x 5628, the metal x 5836 (which ends on
  `bw`'s pad (5838,7470), 38 px south), the ground leg x 5908, `tl4_w4068`'s x 5973, lengthwise under `ck_out`'s
  piece y 7430 (x 6016-6213; this file, "no contact (no ring, no hole)") and under `eof`'s `rst_ck` arm (x
  6290-6435). At x 5836 and x 5973 the metal keeps its width, with no ring, and the clean shot is salmon
  through (`c3_x5836.png`, `c3_x5973.png`, 4.5x, four shots; `tools/bd1_audit.py`'s patch (5973,7437) is the
  row's cream south edge, as on the whole row at y 7435). The others from `c2_row_w.png`, `c2_row_e.png`.

`@alias r10_b5_q busl_y7432` (old name). `tools/sameconn.py HEAD` (every trace file) before the commit: the two names on
one net, the two gates it feeds renamed with it, nothing else (2,450 -> 2,449 nets). **What it gives**: the
select of `lc2`'s AND-OR-INVERT (`lc2_w9125` chooses between the ripple counter's fourth and fifth outputs by
`r10_b5_q` and its inverse) comes from east of the left bus field: `busl`'s row y 7256 runs on east of x 7600
to about x 7930 and turns south (`cdp2`'s region), not followed. The net has no driver drawn yet.

### R43 for `lc1`: the row-end pads of the gate column's wires (re-read; no change)

Each poly row that this file ends on a pad whose metal carries the net on was looked at all round the pad
(`d1_pads_n.png`, `d1_pads_s.png`, 2.5x, metal and clean shot with every trace outlined): the pads (5235,7258)
(`lpstb_b`, V3), (5190,7345) (`res_b`, V2), (5124,7605) (`rst_a`), (5126,7735) (`rst_b`), (5126,7866) (`rst_c`)
and (5299,7520). At each the poly arrives on one side only; the other sides are pink (field under the pad's own
metal) or open field with the pad's edge line. South of (5126,7866), where the view ends: `px.py col 5126 7876
7908 2 acid1b,metal,metal1,acid`: green open field y 7890-7898 (129-140 / 141-162 / 86-97) between the pad's ring
and the next metal's margin. R65 for this file: `grep 'C .*s=1[0-9]x1' trace/lc1.txt` matches nothing (every
contact of a thin metal here is a 26 px pad contact; `C 5865,8035 s=16x60` is the VCC rail's long contact).

## Run 4 (2026-12-12): the thin metals over boxes (R41, R35(a)) and the copy's load tie (R35(b), R46)

Re-reads; no transistor, no new net. Two changes to the drawing: T1 straight (geometry only) and the tie of latch
D's upper unit drawn firm outside the cell (the same two nets as the cell's `?` items). `tools/sameconn.py
28e676f5`, the package alone and every trace file: `connections identical`. The tools are in git:
`tools/lc1_r4_thin.py` (the loop of `tools/eof_edgepair.py` over the stretches), `tools/lc1_tiles.py` (places
side by side in four shots), `tools/lc1_mat.py` (one channel of a rectangle as numbers, with a 180 degree turn).

### T1, the thin metal of `lc1_w7170` (x 5028-5050, y 7226-8067): plain metal, no step, no pad, no contact

- **Its two edge lines are at x 5028 and x 5050 from y 7226 to the strip's edge.** `tools/eof_edgepair.py 5028
  5050 7226 7385`: both lines on 155 of 160 rows in chip 2 and 141 in chip 1; `... 7385 8067`: both on 605 of 683
  rows in chip 2 (the east one on 667, neither on 2) and 528 in chip 1. The same commands with `--layers acid1b`
  find a line on 1 and 25 rows: the lines are the metal's own, not edges underneath. Moved by 5 or 8 px
  (`--shifts`) the pair is found on 0-4 rows to the east and on 0-83 to the west (the boxes' own lines). So **T1 does not step at y 7380**: it was
  drawn centred x 5043 north of it (taken from its bright body there) and is redrawn straight, `M 5039,7204 y8067
  w=16`.
- **Why it looked stepped and dark**: from y 7228 to y 7374 its west half lies on gate 3's diffusion column,
  whose east edge is a third dark line down the metal at x 5037-5040, in the clean shot too (`eof_edgepair.py
  5038 5050 7226 7385 --layers acid1b`: the west line on 133 of 160 rows). West of that line the metal is dim
  (`px.py row 7232`: 105-137 in chip 2, 93-129 in chip 1), east of it bright (186 / 212 at x 5042-5044); from
  y 7264 to y 7338 (the output box and row R3b's edge) the body is dark in both. The clean shot's bar at the edge
  of the metal's margin is at x 5020-5022 on the rows y 7232, 7256, 7370, 7392, 7520 and 7650 alike.
- **Box by box** (`tools/lc1_r4_thin.py t1`, rows with both lines / one / neither, chip 2 then chip 1):

  | Stretch | y | chip 2 | chip 1 | clean shot |
  |---|---|---|---|---|
  | column north of the box | 7228-7280 | 52 / 1 / 0 | 45 / 8 / 0 | none |
  | gate 3's box | 7281-7323 | 42 / 1 / 0 | 38 / 3 / 2 | 1 row (W) |
  | column south of the box | 7324-7376 | 52 / 1 / 0 | 49 / 4 / 0 | none |
  | gate 4's box | 7460-7492 | 12 / 21 / 0 | 17 / 14 / 2 | 5 rows (E at x 5047) |
  | gate 5's box | 7586-7622 | 23 / 14 / 0 | 13 / 19 / 5 | 7 rows |
  | gate 6's box | 7709-7751 | 35 / 8 / 0 | 24 / 12 / 7 | 3 rows |
  | gate 7's box | 7849-7884 | 20 / 15 / 1 | 8 / 22 / 6 | 3 rows |
  | gate 8's box | 7979-8016 | 28 / 10 / 0 | 15 / 16 / 7 | 4 rows |

  **The control is the two boxes of the same column that T1 does not reach** (it begins at y 7204): the output
  boxes of gates 1 and 2 (`lc1_r4_thin.py t1ctl`): both lines on 0 of 46 and 0 of 48 rows in each chip, and the
  boxes' own pair of lines 5-8 px further west on 10-20 rows. Over the boxes of gates 4, 5 and 7 (x 5022-5052,
  wider than the metal on the west side) the west line is lost on up to 17 rows running in chip 2, where the
  box's own west line lies 3-6 px from it (trap 27 (b)); the east line is there on those rows, and chip 2 has a
  row with neither line once in the 230 rows of the six boxes.
- **The clean shot is protected over every box T1 crosses and not over the two it does not** (`px.py pt` at the
  boxes' centres): gates 3-8 167-202 / 159-179 / 125-137, gates 1 and 2 95 / 78 / 72 and 120 / 101 / 86.
- **No pad**: the two lines are 22 px apart (21 in chip 1) wherever both are found; 25 px or more on 18 of 605
  rows in chip 2, in runs of at most 5 (y 7418-7422, 7463-7466), and on none of 528 in chip 1. The control,
  M_c2 beside it (`eof_edgepair.py 5070 5096 7546 7582 --win 5`, through its pad (5082,7563)): 25 px or more on
  35 of 37 rows in chip 2 (median 27) and 16 of 32 in chip 1, against 3 of 26 and 0 on its plain stretch
  y 7520-7545. The measure is a weak one (trap 27 (c)); the views carry it:
  `r4_t1_a.png`, `r4_t1_b.png` (2.9x, both metal shots and the clean shot, the whole run), `r4_t1_boxes_a.png`,
  `r4_t1_boxes_b.png` (4x, four shots, the eight boxes side by side), `r4_t1_ov.png` (4.5x, the trace outlined).
- **No contact**: `tools/eof_greenw.py 5028 5050 7226 8067` in the clean shot finds lengthwise lines 3-6 px wide
  (the column's edge, the boxes' side lines), patches 10-14 px wide on the boxes' outlines (all dark: red
  55-118, where a hole's is 146-164) and, at the south edge of five boxes, a band 16-18 px wide and 5-8 rows
  high (91-100 / 128-137 / 93-100). The control, M_c2's six pad contacts 45 px east (`eof_greenw.py 5072
  5094 7280 7850`): 96-165 px2, 12-15 px wide, 10-14 rows, 146-164 / 179-196 / 94-117. The bands are solid in
  the other two stripped shots (`px.py row 7751 5024 5054 2`: chip 2's 150-188 / 59-107, chip 1's fringed shot
  131-171 / 79-101, red over green by 60-90) where the contact (5082,7692) is green in chip 1's and near neutral
  in chip 2's (`px.py row 7694 5068 5098 2`): the floor of the box at its edge (trap 26). Gate 3's box and the
  pad contact (5082,7302) on the same rows: `tools/eof_map5.py 5012 7272 5100 7330 2` (a block of green in maps
  4 and 5 at the pad, two lengthwise lines and a cream interior at the box). A contact at each of the six boxes
  would also short `rst`, `rst_n`, `rst_a`, `rst_b`, `rst_c` and `lc1_w7990` together.

### The thin metal of `lc1_w7862` (x 6090-6112, y 7884-8067): plain metal, no pad, no contact

Edge lines x 6090 and x 6112, body x 6092-6110 (`px.py row 7890 ... 8055`): the cell has it 8-10 px further
east. Its west half lies on the east end of the stack (whose edge is the lengthwise line x 6100-6102 from y 7884
to y 7960, in the clean shot too), then on the column (x 6089-6124, y 7941-8035); the node box (6102-6126,
7941-7970) is only half under it. `eof_edgepair.py 6090 6112 7884 8067`: both lines on 179 of 184 rows in chip 2
(the east one on all 184) and 163 in chip 1 (neither on 5, y 7939-7943, the box's top); `--layers acid1b`: the
west line on 43 rows (y 7958-8012, the column's own west edge at x 6087-6089: trap 27 (b) for that line there)
and the east line on 4. So the east line is the metal's own on every row. Dark body: 12 px at y 7890-7901 and
40 px at y 7933-7972, over the box (`tl3_thin.py 6092 6110 7884 8067 --thr 176 --min 8`). No pad (25 px or more
between the lines on 5 rows; `r4_m6103.png`, 4x, three shots). No contact: `eof_greenw.py 6090 6112 7884 8067`
finds three patches of 13-31 px2 in the clean shot, where the metal's own pad (6117,7862) has 110 px2, 12 px
wide, 130 / 160 / 89; the fringed shot's bands at the pad's and the gate row's south edges are fringe colour
(blue 58-71, a hole's 93-104). The clean-shot patches "of hole colour" that `tools/bd1_audit.py` listed under it
(run 3's Not done) are tan diffusion (175-205 / 153-180 / 107-134), not green. Two rings in the clean shot at
(6077,7862) and (6077,7886) lie in the gap between the rail and this metal, where there is no metal, and are in
neither metal shot: blemishes of that shot (trap 35).

### The thin metal of `lc1_w7928` (x 5913-5935, y 7942-8067): plain metal, no pad, no contact

Edge lines x 5913 and x 5935, body x 5918-5932. South of its pad (5929,7929) it crosses pink field and the
three salmon bars of the load's plate (y 7967-8046); its body is bright all the way (`tl3_thin.py 5916 5934 7942
8067 --thr 176 --min 8`: no stretch over 10 px). `eof_edgepair.py 5913 5935 7942 8067`: both lines on 118 of 126
rows in each chip; the clean shot has the west one on 17 rows and the east one on none. `eof_greenw.py`: nothing
in the clean shot (the pad's hole: 129 px2, 172 / 194 / 107); the fringed shot's two bands (y 7945-7962,
8039-8057) are fringe colour (blue 49-62). `r4_m5925.png` (4.5x, three shots).

### Piece tie: the load tie of latch D's upper unit, read at its own place and drawn firm (R35(b))

The cell `tl1_ub` keeps its uncertain tab, tail and box, as `trace/tl1.txt` says it must; this file now draws
the tie firm on top of them (`P 5990,7997:6003,8033`, `D 5977,7997:5999,8010`, `B 5982,7994:6005,8014`), the
way `tl1` (run 9, `tub`) and `tl5` (run 4) did at their copies. The reading is `tl1`'s `tub` turned by 180
degrees, by numbers (at 6x the four shots are a blur here too: `r4_tie.png`, `r4_tie_ov.png`):

- **The tab.** The plate's top bar (y 8021-8046) runs east under the thin metal x 5967-5981 (`tl4_w4068`,
  `eof`'s) and on in the open to x about 6002 (`px.py row 8027 5966 6008 2`: orange in both metal shots at x
  5990-5998, 136-184 / 106-139 / 54-75 in chip 2). Down x 5998 (`px.py col 5998 7970 8032 3`) from the bar
  north: 10 px of dark (y 8009-8018), **poly on bare silicon y 8000-8006** (plain: chip 2 138-140 / 106-119 /
  53-57, chip 1 114-140 / 84-97; reddish in chip 2's stripped shot), 12 px of dark (y 7985-7997), field north of
  that (plain in both metal shots, khaki in the clean shot). Two dark bands with a plain centre: a poly ending
  in a buried-contact box (trap 24); nothing goes on north.
- **The box's open side.** `tools/lc1_mat.py acid1b r 5966 6012 2 7960 8030 2` (and single pixels): on the rows
  north of the box (y 7962-7982) the node's strip under the thin metal (195-202) has its east outline at
  x 5988, 38-52; the box's north outline (y 7986-7992) reads 29-47. On the box's rows (y 7996-8006) the place
  of that outline is bright, 143-188 at x 5984-5988 (the box's interior west of the tab, inside the thin
  metal's protected margin), and between it and the strip (195-204) there is only **a saddle of 107-119, 3-4 px
  wide, at x 5981-5982**. The same at `lc2`'s copy 736 px south (`... 8718 8756 2`: 107-121 between 175-204 and
  164-193) and at `tl1`'s master (`lc1_mat.py acid1b r 2665 2711 2 4613 4651 2 --rot180`: 115-134 at x 2695),
  where the tie is firm and reviewed.
- **What speaks against it** (Ambiguity 9): chip 2's stripped shot has a line of 45-57, about 5 px wide, at
  x 5984-5986 on the box's rows, as deep as that shot's outlines here (28-59). The thin metal's east edge lies
  exactly on the saddle at this copy, and that shot has a line along the edge of a thin metal's margin over
  anything (trap 4): 60-95 at x 5988 where the same edge crosses gate E1's output band, one diffusion
  (`lc1_mat.py acid r 5960 6006 2 7754 7772 3`), 71-92 where it crosses the bar, one poly (`px.py row 8027`).
  `lc2`'s copy reads 69-91 there. Both metal shots have the metal's edge line on the saddle. So chip 2 cannot
  show this side (as at `tl5`'s copies), the reading is chip 1's clean shot alone, and at this copy chip 2's
  line is 5-40 units deeper than its controls.
- Not seen, as at every buried contact: the poly through the box's own band.

**R46 at this copy: no change.** The stack lies under the rail x 6015-6063 and is drawn through the gap to
x 6097, under the thin metal x 6090-6112. `lc1_mat.py metal r 6046 6104 2 7842 7944 6` and `metal1`: the only
lengthwise lines on the gate rows (y 7860-7872, 7902-7920) and on the bands between are the rail's edge line
(x 6064-6066) and the thin metal's (x 6088-6092); nothing crosses the rows in the gap. In the clean shot the
gate rows are bright salmon (216-254) both under the rail and under the thin metal at x 6086-6096: channel on
both sides of the gap. The stack's east edge is the line x 6100-6102.

### The west channel (x 4400-4660): `urch`'s six tracks carry no contact inside the strip (re-read; no change)

`trace/urch.txt` draws the tracks 2-7 px east of their bodies (`px.py row 7400 4396 4650 2 metal`: bodies
x 4446-4460, 4488-4502, 4532-4546, 4576-4588, 4618-4632, drawn centred 4455, 4498, 4543, 4587, 4632; found by
review round 6, after this run's first scan had been made on the drawn centres), so the scan is on the measured
centres: `tools/tl5_tracks.py v 4409 6350 7095`, `v 4453 6650 8010`, `v 4496 6565 8060`, `v 4539 6520 8067`,
`v 4583 6485 8067`, `v 4626 6605 8067`. The clean shot has a hole only at each track's own end pad ((4400,7068),
(4453,6672), (4495,6585), (4540,6540), (4627,6625); the track x 4583 has its contact east of its corner) and
beyond two metal ends (y 7087, y 6608). No stretch without metal in both chips is longer than 21 px outside the
pads: the bars of 8-19 px at y 6354-6733 are the band's poly rows' edges. A grey speck of 10 x 8 px at
(4412,6963) on the first track (clean shot 103 / 110 / 87) has plain bright metal in both metal shots and no
ring: not a contact (the reviewer's; `px.py pt 4412,6963`).

## Run 5 (2026-12-23): the open parts re-read in the chip-2 shots (R16)

Re-read item R16: gates and channels decided from `tools/classmap.py` or `tools/railprof.py` in an open area
are to be looked at in the chip-2 shots, where poly is orange. This file's column W was calibrated "in the
open" with `tools/classmap.py --open` (Inventory), so everything of `trace/lc1.txt` with no metal above it was
re-read: the eight loads with their ties and strips, the parts of the pull-downs west and east of rail 2, the
output boxes, gate E1, and the ground beside the rails. Method, the same for every gate:

- `tools/wl_open.py X0 Y0 X1 Y1` (the photo class of every open pixel against the drawn geometry; calibrated
  here with `--cal`: drawn diffusion 164/131/83 in the metal shot and 158/140/91 in the stripped shot, drawn
  poly 162/118/59, undrawn ground 161/137/85 and 149/146/95) over 4740-5160 x 6900-8067, 5100-5830 x 6900-8067
  and 5830-6330 x 7540-8067: 47 groups. Those in the gate column and at gate E1 were each looked at (views
  and profiles below); the others are strips 4-20 px wide along a rail's or a thin metal's edge, the stripped
  shot's red shoulder there (trap 40), of which five were sampled and are field 3-6 px from the edge
  (`tools/px.py row 7770 4974 5022` and `row 8032` beside rail 2, with `row 7640` as the control; `row 7100
  5134 5170` beside M_b, `row 7062 5244 5286` beside V3, `row 6960 5396 5450` in the diagonal bundle: metal
  shot 160-166/133-139/84-90, stripped shot red within 8 of green). The four groups at x 5613-5655 and
  x 5785-5819 lie on `eof`'s west half of cluster E and were not looked at;
- `tools/wl_edges.py col` down every load gate and `row` along every gate row, in `metal` and `acid` (and
  `metal1`, `acid1b` where a finding rests on it): where the dark lines lie and the colour between them;
- 4x views of each gate in both chip-2 shots with the trace outlined (`r5_g1.png` ... `r5_g8.png`,
  `r5_e1.png`; latch D at 2.3x, `r5_latd.png`), and overlays after the changes (`r5_o_g1.png`, `r5_o_col.png`).

What is as drawn (no change): every load gate is poly (orange, blue 49-61 in the metal shot) with its channel
between two edge lines across it; every tie box is a heavy-outlined box at the end of the load poly's
extension, with the output's stub entering it; every pull-down row is poly crossing a diffusion with plain
ground of diffusion colour against both its edges (stripped shot red over green by 11-21, field 0-6); gate 3's
two rows cross the column whose west edge is the line at x 5000 on both rows, with field between the rows'
end caps and the column; the output boxes; gate E1's pull-down (east edge line at x 6098, tab top y 7705).
Under T1 the clean shot has tan to a dark line at x 5041-5044 and pink beyond it on the tabs of gates 4, 5, 7
(`tools/px.py row 7410 5014 5062 3 acid1b`, `row 7540`, `row 7801`): their east edge is as drawn.

What changed, all of it geometry (the same transistors on the same nets):

| Where | Drawn before | The photos | Evidence |
|---|---|---|---|
| gate 1, load | channel y 6997-7027 (W 30); a box (4843-4866, 7030-7066) of poly "over field" east of the load gate | the box is the drain strip beside the gate, as gates 4, 5, 7 have it, and the channel is the full height, y 6996-7065 (W 68) | `wl_edges.py col 4828 6950 7085` and `col 4838 6990 7072`: lines across the load gate at y 6996 and 7065 only (chip 2's stripped shot has one more at y 7027 on x 4838 alone, 4 px from the VSS arm's edge: the arm's boundary line, trap 4; neither metal shot has it). `px.py row 7048 4800 4880 3`: the box is plain, 156/132/82 in the metal shot (blue 82; the load gate beside it 176/133/66): not poly. Its colour does not tell it from field (nor does that of the strips of gates 4, 5, 7, which read the same: review round 7); it is diffusion by its outline, a line at x 4865 and one at y 7066 round plain ground against the gate's edge, as the strips of gates 4, 5, 7 have, whose line at x 4865 turns into the band's edge at a concave corner. That it is one piece with the band under the arm: the band's south edge line, which the clean shot has under the arm at y 7020-7028 east of the box (`px.py col 4872 7014 7042 2 acid1b`, `col 4880`: red 88-112, green field after it), is absent on the box's columns (`col 4854`, `col 4858`: tan 192-203/180-188/130-141 without a break from y 7014 to y 7028, fading into the arm's margin bar at y 7034-7038). The margin bar itself (it runs on over field at x 4870-4886, `px.py row 7035 4806 4900 4 acid1b,metal`) hides the last 4 px: Ambiguity 10 |
| gates 4, 5, 7, pull-down | a source tab above the row from x 4917, the drain band below; no diffusion under the row west of x 4942 (W 99-110) | the tab's west edge is at x 4909 and the same edge line crosses the row; tab above and band below lie against the row with one line between: the channel runs from x 4909 (W 130) | `wl_edges.py row 7433 4880 5070`, `row 7565`, `row 7822`: a line across the row at x 4909-4910 in `metal`, `metal1`, `acid`, `acid1b` (the clean shot has channel-bright poly east of it, 188-203/126-140/89-94, dark poly west); `row 7410 4885 4945`, `row 7540`, `row 7803`: the tab's west edge at x 4908-4909 in three shots; `col 4917 7392 7490` and the like: below the row one line, then the band (156/130/82), where the column x 4900 has field on both sides of the row. Tab tops y 7402, 7532, 7792 |
| gate 8, pull-down | the device also east of the rail, to x 5022 (W 77) | east of the rail's box edge (the second line, x 4989) there is field above the row, and the drain's band below the row is 9 px clear of it: the device is under the rail only (W 44) | `wl_edges.py row 7925 4970 5032` and `row 7930`: plain ground from x 4993 to T1 with no line, stripped shot 149/149/93 (gate 6 at `row 7670`: 148/132/88 and a line at x 5013); `col 5000 7890 8000`: field to the row, and below it two lines (y 7965, 7974) before the band y 7976-7992; `r5_g8.png` |
| gate 6, pull-down | east edge x 5022 (W 77) | x 5012-5013 (W 68) | `wl_edges.py row 7691 4880 5070` (a line across the row at x 5012, both shots), `row 7670 4970 5032` (the tab's east edge 5013-5014 in four shots) |
| gate 1, pull-down | east edge x 5046 | x 5041-5042 | `wl_edges.py row 7040 4880 5070` |
| gate 6, load | channel y 7705-7745 | y 7703-7740 | `wl_edges.py col 4836 7658 7765` |
| gate E1, load | channel y 7750-7776 | y 7746-7783 | `wl_edges.py col 5921 7703 7808` |

Left as drawn though measured a few pixels off: gate 5's load channel and band end at y 7609 (drawn 7603); the
drain bands of gates 4, 5, 7 are 14 px tall east of the rail (y 7450-7464 at x 4995-5005 in gate 4), drawn to the
height they have west of it. Neither is a device's width.

Not re-read by this run: latch D's upper unit beyond a 2.3x overlay (a copy of `tl1`'s cell, most of it under
metal; its stack in the gap east of the rail was R46's, run 4); what lies under the rails and under T1, M_c2
and the other metals (the clean shot's part, not R16's); the wiring rows over field (no device on them; run 3
and R43 read them in the chip-2 shots).

10. **Gate 1's drain strip under the VSS arm's edge** (4845-4866, 7028-7038; run 5, sizes only). The arm's edge
   line (y 7024-7030 in the metal shots) and its margin bar in the clean shot (y 7034-7038) lie where the box
   east of the load gate meets the output band, and no shot shows that place itself (review round 7). Readings:
   (a) one diffusion, the load's channel working over its full height (W 68); (b) field between them there, the
   box an island, W 30 as drawn before run 5. Working assumption (a): the band's south edge line is absent on
   the box's columns in the clean shot up to the margin bar ("Run 5", table), no edge line crosses the load
   gate at that height, and gates 4, 5, 7 have the same strip joined in the open. The nets are the same either
   way.

## Run 6 (2026-12-28): R11 at the strip's two listed contacts, R94 for the strip

Tom Seddon's checkout, an agent on Claude Fable 5.2, 2026-12-28 15:53 +0000. One batch of re-reads, nothing redrawn:
`trace/lc1.txt` and `trace/eof.txt` are as they were. Views `r11_a.png` (both metal shots, 4x) and `r11_b.png`
(the overlay) in `cache/scratch/lc1/`; every number below is from the command named with it.

### R11: `rst_c`'s pad (5583,7519), `trace/lc1.txt`

`tools/padjoin.py --file lc1` lists one contact: two metals are drawn onto this pad, the metal from the west
(`M 5416,7520 x5596 w=16`, from the pad (5429,7520)) and the branch north (`M 5584,7524 y7346 ...`, to the port
(5713,6900)); the poly row y 7518 leaves it east, and nothing is drawn south. **Both metals are on the pad, as
drawn.**

| Side | What the shots show | Command |
|---|---|---|
| west | the metal is bright (chip 2 red 186-224, chip 1 198-238) to x 5560; one dark run x 5564-5574 (red 49-90 / 56-129: the ring); the centre x 5578-5586 (150-172 / 144-198). No ground and no open poly between body and ring. The clean shot is protected pink (181-197/115-129/116-124) to x 5564 and has the green hole from x 5574 (131-153/146-168) | `tools/px.py row 7520 5540 5590 2 metal,metal1,acid1b`; `tools/bc2_r11.py 5583,7519 --clean`: W 25 px (its count takes the dim centre in; ring 14) and 16 px, clean shot P to the ring; `tools/follow.py 5480 7520 E --gap 16` ends on the pad (5584,7518) |
| north | the metal is bright to y 7496 (chip 2 161-204; chip 1 to y 7494, 194-228); dark y 7498-7512 (two lines of the ring, y 7500-7502 and 7508-7510, with a half-bright sliver of 4 px between, red 100-123, in both chips); the centre y 7514-7522 (152-184 / 136-185). Nothing but the ring between body and centre. The clean shot is pink (184-187/115-120/124-126) down to y 7496, green over red from y 7516 (the hole) | `tools/px.py col 5584 7476 7526 2 metal,metal1,acid1b`; `tools/bc2_r11.py`: N 19 and 21 px; `tools/follow.py 5584 7484 S --gap 16` ends on the pad (5581,7522); `tools/tl5_tracks.py v 5584 7440 7530`: no metal in both only at 7496-7515 (the ring) |
| south (control: no metal arrives) | ring y 7526-7538, then 8 px half-bright (chip 2 119-140/106-133/66-79, bare ground) at y 7542-7546, then the north edge line of `ral_stb`'s arm y 7548-7556 and its body from y 7558: 41 and 39 px in the tool's count; the clean shot leaves the protected colour for green (114-121/143-153) at y 7544-7550 | `tools/px.py col 5584 7524 7566 2 metal,metal1,acid1b`; `tools/bc2_r11.py`: S 41 / 39 px, clean `G10 k3 P9 k1 G11` |
| east | open poly (the row y 7518): orange 141/103/55 and 145/82/39, no metal for 34 and 40 px, then a metal that crosses the row at x about 5615-5637 | `tools/bc2_r11.py`: E |

Trap 16's three tests: (a) the follower started on each metal stops on the pad; (b) each arriving metal shows the
ring only (14-16 px of dark, against 30 px and more with bare ground on the south side, where the arm passes);
(c) neither is a stub flush with the other's edge: the west metal arrives head-on at the ring's west side, the
north one at its north side, each as wide as the ring's opening (`r11_a.png`).

### R11: the west pad of `lc1_w7733`'s row (5537,7561), `trace/eof.txt` (`eof` run 78's piece)

`tools/padjoin.py --file eof` lists one contact of that file inside the strip: the pad's metal box and the thin
metal that leaves it west and turns south at x 5473 (`M 5535,7565 x5473 y7954 x5516 y8072 w=13`). East of the pad
`ral_stb`'s arm lies on the same row from x 5577; it is drawn as a separate metal. **As drawn: the pad's own metal
leaves west, and the arm east of it is not on the pad.**

| Side | What the shots show | Command |
|---|---|---|
| west | the metal is bright to x 5516-5518 (chip 2 184-208, chip 1 198-217); one dark run x 5522-5530 (78-133 / 49-93); the centre x 5532-5542 (156-200 / 146-214). The clean shot is protected (177-192/94-127) to x 5522 and has the hole x 5532-5544 (165-180/162-172) | `tools/px.py row 7562 5500 5592 2 metal,metal1,acid1b,acid`; `tools/bc2_r11.py 5537,7561 --clean`: W 15 px in both chips; `tools/follow.py 5474 7650 N --gap 16`: corner (5479,7564) east, end (5541,7562) |
| east | ring x 5546-5556, then **open poly** for 10 px, x 5560-5566 (chip 2 138-153/101-124/52-63, chip 1 143-157/72-93/38-47: orange), a dark line x 5568-5572 (the arm's own end), and the arm's body from x 5576 (chip 2 169-212). The clean shot is salmon (206-219/151-171/105-117, poly under a margin) right across, as it must be either way | the same row; `tools/bc2_r11.py`: E 38 and 44 px with `o5(145/100/54)` and `o11(143/78/41)`; `tools/follow.py 5600 7562 W --gap 16` does not reach the pad: it turns south at x 5573 (the arm's own corner) |
| north, south | no metal: ring, 5-7 px of bare ground (135/129/79; 141/128/78), then the edge lines of the metals that pass 31-36 px away | `tools/bc2_r11.py`: N 31 / 33, S 36 / 36 px |

The thin metal's body is 14-15 px between edge lines at y 7553 and 7575 (west arm) and at x 5462 and 5484 (the leg
south: `tools/px.py col 5510 7546 7580 2`, `row 7700 5456 5490 2`), so the drawn 13 px line lies on the bright body.

Two things on that arm that are not contacts (the follower lists a "contact candidate" at (5501,7565)):

- **(5492-5506, 7552-7568)**: chip 2's metal has a notch in its north edge there (on y 7557-7560 red is about
  64-110 at x 5492-5503 and 144-190 on both sides) and the clean shot a wedge of unprotected colour that narrows
  from the metal's north edge to a point at y 7568 (`tools/textmap.py 5486 7552 5516 7574 1`); chip 1's metal shot
  is whole. No ring in either metal shot and no closed hole: the wedge is open to the ground north of the metal
  (red minus green 0-15 at its mouth, y 7556-7560, and 16-40 toward its tip), and nothing is drawn or seen under
  the metal there (field). A blemish, or a nick in the metal's edge; not a connection.
- **the corner (5476-5488, 7562-7568)**: chip 2's stripped shot is green over red there (137-140/147-153/83) in
  the metal's ghost; both metal shots are full-bright with no ring (197-226) and the clean shot flat protected
  pink (180/114/121): a fringe colour of the ghost over field (`tools/px.py row 7565 5462 5500 2 all`).

### R94: poly ends that gate nothing, under or beside a thin metal

New tool `tools/lc1_r94.py` (its docstring gives the classes and the limits). `ends X0 Y0 X1 Y1` thins the drawn
poly of every file to its centre lines and classes each end of a line at most 30 px wide by what is drawn
within 14 px of it: a metal contact (pad), a buried contact (tie), a diffusion (gate: the overhang of a drawn
gate), or nothing (free), and lists each free end with the thin metals (mean width 30 px or less) within 20 px.
A free end beside a thin metal is trap 47's suspect.

`.venv/bin/python tools/lc1_r94.py ends 4400 6350 6450 8067 --all` (the whole strip and the band above it, every
file): **pad 18, tie 18, gate 17, free 0** (as corrected after review round 8: a contact or a box now counts only
when it lies on the end's own poly; the first version gave pad 22, gate 13, with four gate overhangs classed
"pad" for a rail's contact 24-25 px away). No drawn poly of the strip ends over field without a contact, a tie or
a gate at its end. (The tool does find free ends where there are some: `ends 6250 2500 7100 4450` lists
(7020,3987), a poly of `trace/tc1.txt` line 377 that ends under the thin metal of line 811: not this package's;
in the handoff as a lead for R94 at `tc1`.)

Each of the 17 gate ends is the overhang of a gate its own poly makes on a drawn diffusion 0-14 px from the end
(the tool prints the diffusion and "crossed by this poly" for all 17). Three have a thin metal within 30 px, all in
latch D's upper unit (the copy of `tl1_ub`), and were read with `tools/lc1_r94.py cut` down the metal:

| End | Thin metal | Reading |
|---|---|---|
| (6087,7999): west end of `rcs_x1`'s row (the copy's row y 7990-8008) | `lc1`'s x 6103 (line 327), which lies over the unit's column | the row is channel-bright under the metal (236-248/165-179/122-127 at y 7992-8000) with tan diffusion on both sides (y 7964-7980, 8012-8032): the drawn transistor on the column x 6089-6124. The end is 10 px west of the column's edge; no room and no metal beyond it for another strip. `cut v 6103 7872 8064 --at 7999 --step 4` |
| (5985,7877): east end of the third pull-down's band (y 7867-7889) | `eof`'s x 5974 (line 5844; thin metal W of the master) | salmon on the row's rows (192-210/136-161/106-125 at y 7868-7880) between tan above (y 7844-7860) and below (y 7888 on): the drawn channel on the diffusion x 5934-5977, whose east edge the metal covers. The end lies 18 px beyond that edge and 10 px short of the next row's end (6005), as the master's comment says ("the band under thin W ... is another poly"). `cut v 5974 7760 7980 --at 7877,7921 --step 4` |
| (6006,7921): west end of the stack's upper gate row (y 7911-7931) | the same, 25 px away | not under the metal; the metal's column is tan (the node's strip) on these rows with no bright band: no second gate there |

So R94 finds nothing in this strip: there is no row end "with nothing on it", and the three gate ends near thin
metals are overhangs of drawn gates. What the list cannot see: a poly end that nobody drew (the strip's audit for
undrawn poly is run 3's, `tools/bd1_audit.py`, and run 5's `tools/wl_open.py`).

## Ports

Also in `ports.d/lc1.txt`. The strip's edges are y 6900 (north; y 6350 for the supply legs, which run 3 drew
through the band above the strip), y 8067 (south), x 4400, x 6450. Wires that end inside the strip, undrawn beyond, are listed with where the drawing
stops.

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `vss` | M | x 4668-4716 at y 6350 and at y 8067 | - | RA: `tl4`'s leg, straight through the band and the strip onto `lc2`'s west rail feed; no contact (run 3) |
| `vcc` | M | x 4755-4803 at y 6350 and at y 8067 | - | rail 1 = `tl4`'s leg RB, runs on both ways (run 3: drawn from y 6350) |
| `vss` | M | x 4842-4890 at y 6350; x 4928-4980 at y 8067 | - | rail 2; its arm north is `tl4`'s leg RC (run 3: drawn from y 6350) |
| `vss` | M | x 5884-5932 at y 6350 | - | the west leg of `tl6`'s wide ground metal, south into the strap of cluster E's VSS rails (run 3) |
| `r10_b5_q` | M | x 5423-5437 at y 8067 | ? | `lc2`'s row 4 metal; north to the end pad (5537,7432) of the row y 7431 (run 3, piece C) |
| `r10_b5_q` | P | (6450, 7421-7441) | in | the row y 7431, onto `busl`'s piece qb (`busl_y7432` (old name)): one net (run 3, piece C) |
| `vcc` | M | x 5840-5892 at y 8067 | - | cluster E's VCC rail (its top is at y 7682), runs on south |
| `vss` | M | x 6015-6063 at y 8067 | - | cluster E's east VSS rail, runs on south; its top is the strap y 7518-7566 (run 3) |
| `lc_step` | P | (5012-5030, 6890) | out | joins `ur`'s poly, which ends at (5012,6900) |
| `rcs_x1` | M | x 5070-5090 at y 6900 | out | M_a, north; still metal at y 6840 |
| `rst_a` | M | x 5117-5133 at y 6900 | out | M_b, north (followed to y 6800) |
| `res_b` | M | x 5180-5200 at y 6900 | in | V2, from the north (followed to y 6844) |
| `lpstb_b` | M | x 5224-5246 at y 6900 | in | V3, from the north (followed to y 6800) |
| `rst_b` | M | x 5288-5310 at y 6900 | out | V4, north (followed to y 6720, where it turns east) |
| `rst_c` | M | x 5705-5721 at y 6900 | out | the branch north from the pad (5583,7519) (followed to y 6365) |
| `lc1_w7170` | M | x 5031-5047 at y 8067 | in | T1, south (gate 2's input) |
| `rst_n` | M | x 5073-5093 at y 8067 | out | M_c2, south |
| `lc1_w7990` | P | x 5072-5092 at y 8067 | out | under M_c2, south |
| `rst_c` | M | x 5466-5486 at y 8067 | out | south (followed to y 8262) |
| `lc1_w7780` | M | x 6287-6307 at y 8067 | out | south from the pad (6296,7781) (followed to y 8175) |
| `rst` | P | (6450, 7379-7397) | out | the long row, on east (seen to x 6710) |
| `lc1_w7780` | P | (6450, 7772-7788) | out | gate E1's output row, on east (seen to x 6710) |
| `ck_out` | M | x 6007-6025 at y 6900; x 6204-6221 at y 8067 | in | latch D's enable: from the north (followed to y 6150), through the pad (6213,7908) and on south to the lower unit |
| `rst_c` | M | x 6247-6263 at y 8067 | out | the clear's metal, on south from the pad (6255,7996) (followed to y 8218) |
| `lc1_w7862` | M | x 6096-6110 at y 8067 | in | the cell's thin metal from the pad (6117,7862): from the lower unit in `lc2` (believed: the inverse of the latch's data) |
| `lc1_w7928` | M | x 5918-5932 at y 8067 | in | thin metal from the pad (5929,7929): from the lower unit in `lc2` (believed: its output plate, pad about (5934,8133)) |
| `lc1_w7733` | P | (6240, 7552-7570) | in | drawn end of the row y 7561 west of the pad (6297,7561); its west end is a pad (5537,7561) |

`lc1_w7040`'s metal leaves the strip at (6450, 7337-7355), turns south 22 px outside it and comes
back in as poly at (6450, 7944-7962): both crossings are drawn, with the 22 px outside.

## Ambiguities

1. **The join of gate 1's output box to the `lc_step` poly** (5046-5053, 6985-7010). The
   poly comes down x 5050-5068 beside the box and ends at y about 7008 (orange in both
   chip-2 shots at y 6965-7004, plain at y 7016: `px.py row`). Between it and the box's
   interior there is a dark line at x 5046-5050, read as the box's edge and the buried
   window's, not as a gap between two polys. Read at 6.4x in four shots (`j_lcstep.png`).
   The reviewer of round 1 compared the profile across it with gate 2's exit, where the join
   is not in doubt, and found them identical. Working assumption: joined.
2. **How far each pull-down's channel reaches** (sizes only). Drawn to x 5046 (gate 1),
   5040 (3, 4, 5, 7), 5022 (6, 8), 5012 (gate 2, to a dark line that crosses the row at x 5012).
   In the open the diffusion edges are judged from outlines in the metal shot and the class
   map; they are good to about 10 px. Gate 3's column was drawn 18 wide at first (the edge
   of T1's protected margin taken for the diffusion's edge) and is 38: round 1.
   **Settled 2026-12-23 (run 5, "Run 5")**: each edge is the dark line that crosses the gate row, read with
   `tools/wl_edges.py row` in both chip-2 shots and, under T1, in the clean shot: x 5041-5042 (gates 1, 4, 5,
   7), 5012-5013 (gates 2, 6), the column x 5000-5040 (gate 3); gate 8 has no part east of the rail. Good to
   about 3 px now.
3. **The loads of gates 4, 5, 7**: the channel is drawn the full height of the VCC box
   (W 65), with a drain strip x 4850-4866 beside the poly, from a 5.3x view (`l4z.png`); the
   strip is narrow and its colour is not conclusive (`px.py row 7430`). If the diffusion
   crosses only at the bottom, W is about 25. The connection is the same.
   **Settled 2026-12-23 (run 5)**: no edge line crosses the load gate between the VCC box's top and bottom
   edge lines, on two columns (x 4816 or 4828, and x 4838) in both metal shots and chip 2's stripped shot
   (`tools/wl_edges.py col 4838 7404 7486` and the like): the channel is the full height. Gate 1's load is
   the same build (its strip had been drawn as poly).
4. **Rail names.** `vcc` and `vss` are from the orientation of the loads, for the column's two
   rails and for cluster E's two; none is followed to a pad or to a named supply.
5. **`rst`'s long row** (y 7379-7397, x 5096-6450) was followed at 3x in three views and
   at 1.2x over all of it; the 12 px between the pad (5082,7388) and the metal M_b is poly by
   its colour in the chip-2 shots (`survey.md`). No tap was seen on it; taps without a pad
   would not show (trap 15 says there are none).
6. **Latch D's upper unit is a cell copy.** Its geometry is `tl1_ub`'s, checked here by overlay and against
   `lc2`'s latch B, not re-read line by line; what `tl1` left uncertain in the cell (the load tie, `?`) is
   uncertain here too, so `lc1_w7040`'s equation is marked. (2026-12-12, run 4: the tie is read at this copy's
   own place and drawn firm outside the cell; the equation is firm. Ambiguity 9 is what is left of it.)
7. **The arm from the clear device to the VSS box** (x 6073-6085, y 8017-8035): the clean shot has a dark
   stretch there (`px.py row 8022`, `survey.md`), which the third look took for a break. The cell has the arm,
   and latch B shows the same picture at the same place (`eyes/cmp-c.png`). Working assumption: joined, as the
   cell.
8. **The thin metal x 5965-5982** crosses the unit (the strip under it carries the third pull-down). It is not
   drawn; no contact to the unit is known (`lc2`'s review found none on its continuation through latch B).
   `follow.py` lists contact candidates on it at (5971,7883) and (5973,7856): not looked at closely.
   (2026-12-12: it is drawn since `eof` run 84, `tl4_w4068`, `M 5974,7705 ... y8075` in `trace/eof.txt`, re-read
   there over the unit's boxes: no contact.)
9. **The open side of the load tie of latch D's upper unit in chip 2** (5981-5988, 7996-8008; run 4). Chip 1's
   clean shot shows a saddle of 107-119 between the node's strip and the box's interior, as at `tl1`'s master
   and at `lc2`'s copy. Chip 2's stripped shot shows a line of 45-57 there, as deep as its outlines; the thin
   metal x 5967-5981 has its east edge on that very place, and the same shot gives 60-95 along that edge over
   one diffusion and 71-92 over one poly. Readings: (a) the box is open to the strip and chip 2's line is the
   metal's margin line (trap 4), deeper here than at the controls for a reason not known; (b) an outline
   separates them, and the load's plate hangs on an island. Working assumption: (a), drawn firm, on the clean
   shot and the two copies of the same picture. What would settle it: a third die, or a copy of the cell whose
   thin metal lies elsewhere read in chip 2 (`tl1`'s copies, where the metal covers the saddle: 117-127).

## Review

**Round 1: full review, 2026-11-17 17:41 -0800.** Piece: gate column W (x 4750-5140, y 6890-8067), `trace/lc1.txt`
at commit d0eb7d7. Reviewer: a fresh Claude Fable 5.2 agent, images in `cache/scratch/lc1/review-1/`
(27). Told to suspect: the join of gate 1's box to the `lc_step` poly and to `ur`'s; gate 3 (no
device under rail 2, both small devices under T1, both column ends on VSS); T1's continuity and
contacts; the six pads on the metal x 5073-5093 and hidden contacts under it; second pull-downs on
any row; the load ties; the rails' identity.

It checked (4x or more, profiles, text maps, the follower): suspicion 1 (the box-to-wire profile
equals gate 2's exit; the wire ends at y 7006; the poly is `ur`'s), suspicion 2 (no gate under
rail 2 on gate 3's band; both column ends reach the VSS boxes), suspicion 3 (T1 continuous to
y 8067, the dark stretches are pass-overs), suspicion 4 (all pads real, M_c2 one piece, the strap
separate, no contact at any crossing), suspicion 5 (one pull-down per gate but gate 3's two),
suspicion 6 for ties 2, 6, 8. Not checked: the rails beyond structure; the VCC contacts, ties 3, 4,
5, 7 and the load widths (2.5x overlays only); tie 1 (blurred under the VSS arm).

Findings, each checked by the tracer:

1. `rst_a`'s row ends on a metal contact at (5123,7606) and its metal runs north; the trace had
   the row as "going on east". **Changes a connection** (a contact exists; the port moves to the
   north edge). Confirmed (the tracer's own views `C2c.png`, `C2m.png` and `follow.py 5124 7500 N`
   had found the same while the review ran). Fixed: pad, contact and the metal M_b drawn.
2. Gate 3's two pull-downs are W about 37, not 18: the column's west edge is the dark line at
   x 4999-5001. Geometry only. Confirmed (`px.py row 7257 / 7343 4972 5024 3 metal`: orange poly
   x 4984-4996, a dark line at 4999-5002, orange again from 5005: an end cap, the channel's edge,
   the channel). Fixed: column x 5002-5040, rows from x 4984.
3. T1 is centred x 5045 over y 7226-7378 and steps west at y 7380; gate 2's exit poly is y
   7118-7136; (5053-5070, 7402-7418) is field. Geometry only. Confirmed for the exit poly (`px.py
   col 5058`: orange at y 7121-7133) and the corner; T1's centre taken as 5043. Fixed.
4. `ur`'s poly end is drawn 9 px west of the photo's: `ur`'s file, not changed (it overlaps).

Connections of the column after the fixes: `tools/t.sh lc1 sameconn.py d0eb7d7` lists only the
gate added since (`lc1_w7780 = NOT lc1_w7733`, its two transistors and two names); nothing of the
column differs. Because finding 1 changes a connection, a second round follows.

Round 1: one finding that changes a connection, fixed.

**Round 2: fix check of round 1 and full review of two new pieces, 2026-11-17 18:00 -0800.** `trace/lc1.txt` at
commit 3107183. Reviewer: a fresh Claude Fable 5.2 agent, images in `cache/scratch/lc1/review-2/`
(33). Part A: the three fixes of round 1. Part B: the pieces "wires" (where the column's wires go)
and "E1". Told to suspect: `lc1_w7040`'s route (the turn into the diagonal, a one-line slip in the
bundle, which row it becomes, taps, the nest of L-shaped metals at x 6472, the pad (6471,7930));
`rst`'s long row (the join in the metal gap at x 5100-5112, breaks, steps, taps);
`rst_c`'s poly link under V5 and its two arms; `rst_b`'s corners; E1's tie under the thin
metal, other devices on its row, its three pads, the two metals at x 6297; the rail names.

Part A: all three fixes right (the pad (5124,7605) has a ring and a green hole and M_b runs north
only, without contact on the rows it crosses; the column's west edge lies between x 4992 and 5010;
T1, the exit poly and the corner right; the 12 px join at x 5100-5112 is poly in both metal shots).
Both `sameconn` runs against d0eb7d7 differed only by gate E1.

Part B, checked and found correct (4x or more, sheared text maps along the diagonal, text maps,
the follower): `lc1_w7040` end to end (the turn at x 5141, the lowest band at constant offset from
x 5130 to 5466, the row y 7344, no taps, the metal x 6098-6307 separate from the pad, the corner
at x 6472, the pad (6471,7930), the row west); `rst`'s row straight and unbroken with no
taps; `rst_c`'s link and both arms at (5429,7520); `rst_b`'s corners; both pads of gate
3's inputs; all of E1 (the tie the least certain: read as a pass-over of the thin metal, which is
not widened and shows no pits). Not checked: the rail names; the row y 7561 west of x 6240 and the
row east of x 5640; whether E1's pull-down reaches east of the rail (width only).

Findings, each checked by the tracer:

1. `rst_c` has a metal branch north from the pad (5583,7519) that the trace lacked: x 5575-5593
   north to y 7347, east to x 5670, north to y 6975, east to x 5712, north out of the strip. It is
   the "lengthwise metal x 5575-5678" on `lc1_w7040`'s row. **Changes a connection** (a wire
   leaves the package at a place the trace did not have). Confirmed (`pad5583.png`, 6x, both
   metal shots: the metal from the north ends on the pad's ring as the one from the west does;
   `textmap 5556 7476 5612 7540`: the ring is about 15 px on the north side and 12 px on the
   west; `follow.py 5584 7480 N` and `5666 7300 N`; `br_top.png` for the jog at y 6976). Fixed:
   the metal drawn, the port added.
2. The row y 7953 was drawn 18 px past the poly's end. Geometry only. Fixed (ends at x 6126).
3. E1's load extension is y 7713-7730, not to 7743. Geometry only. Fixed.
4. `lc1_w7040`'s diagonal was drawn 6-8 px north-east of the band. Geometry only. Fixed (10 px
   west).

Round 2: one finding that changes a connection, fixed.

**Round 3: fix check, 2026-11-17 18:12 -0800.** The changes from commit 3107183 to a5daf42 (round 2's four fixes).
Reviewer: a fresh Claude Fable 5.2 agent, images in `cache/scratch/lc1/review-3/`. It checked each
change at 4x or more in two shots with row profiles and text maps, and both `sameconn` runs
against 3107183 (`connections identical`).

- Change 1 (`rst_c`'s metal north): right. One piece through all four corners in both metal
  shots; on the pad (ring 15 px on the north side against 13 px on the west, a green hole in the
  clean shot); no pad, ring or hole under it anywhere, the 95 px on `lc1_w7040`'s row included;
  separate from the parallel metals x 5700-5722 and x 5615-5635; still metal at y 6900 and y 6820.
- Change 2 (the row y 7953 ends at x 6126): right.
- Change 3 (E1's load extension): right.
- Change 4 (the diagonal moved 10 px west): **wrong way. Geometry only.** The poly's centre line
  is x = y - 1890; the trace had it at x = y - 1909 (and at y - 1899 before round 2's fix), mostly
  on the field beside the band, though it still met both rows and touched nothing. Confirmed
  (`px.py row 7160 5240 5300 4 metal`: orange x 5260-5276; `px.py row 7310 5390 5450 4 metal`:
  orange x 5410-5426). Fixed: `P 5128,7040 x5150 5454,7344 x6325 w=18`.

The connections are the same before and after that fix:

    tools/t.sh lc1 sameconn.py a5daf42            ->  connections identical
    .venv/bin/python tools/sameconn.py a5daf42    ->  connections identical

Round 3: no findings that change a connection.

### Round 4: full review of one new piece, "latch D, upper unit" (2026-11-17 22:00 -0800)

A fresh agent (Claude Fable 5.2), images in `cache/scratch/lc1/review-4/`. It covered only the new piece (the
cell copy, its own contacts, the clear and enable wires, the two thin metals, the join of `lc1_w7040`'s row),
at commit `51889ca`. Told to suspect: the arm from the clear device to the VSS box (clean shot dark), the strip
y 7837-7854 (diffusion or poly), the rounded outline in the gap x 5978-6016 (one poly or two), the undrawn thin
metal x 5965-5982 (a contact to the unit?), the row y 7517 through its two dark stretches, the enable metal's
corners and pad, where the thin metal of `lc1_w7928` ends, the VCC contact's place.

Checked and found correct (its words, shortened): the cell copy by overlay and side by side with the master
turned 180 degrees; the arm (diffusion-coloured band between edges in both chip-2 shots, the same profile in the
master and in `lc2`'s latch B; no evidence beyond that, the clean shot being dark there); the strip y 7837-7854
is diffusion; field at x 5998 from y 7862 to 7930 in both metal shots, so `lc1_w7862` and `lc1_w7928` are
separate polys; no contact on the thin metal x 5965-5982 at (5973,7856), (5971,7883), (5971,7905) or over the tie
box; the row y 7517 is one poly from x 5596 to the pad (6253,7517), no tap; the enable metal is one metal
through both corners and the pad (6213,7908) with no other hole from y 6900 to y 8067, and the metal
x 6160-6180 is separate; the clear metal ends north on the pad (6253,7517) and passes through the pad
(6255,7996); the thin metal of `lc1_w7928` stops at the pad (5929,7929); the VSS contact and its box, both
series gates, the pad (6117,7862) apart from the enable row; the output box and the row's join; the equation
and the devices. Not checked: the cell's interior line by line; anything south of y 8067.

Findings, all geometry only, all confirmed and fixed:

| Finding | Changes a connection? | Outcome |
|---|---|---|
| The two thin metals lie 6-9 px west of where drawn: `lc1_w7862`'s at x 6096-6110 (the cell has it at 6105-6119), `lc1_w7928`'s at x 5918-5932 (drawn 5925-5937) | no | confirmed (`px.py row 7980` and `8030`, metal shot: bright x 5918-5931 and x 6096-6108). `lc1_w7928`'s metal moved; for `lc1_w7862` a metal is drawn at the measured place beside the cell's; the ports follow |
| The VCC contact is a long ring (y 8003 to the strip's edge and on), not a square at (5865,8027) | no | confirmed (`px.py col 5865`: specks at y 8021-8027 and 8057); drawn 16 x 60 |
| The enable metal's east-west piece lies on the undrawn poly row y 7432 for all its length; no contact | no | a comment in the trace (trap 13) |
| An undrawn T-shaped metal (bar y 7515-7548, x 5755-6062, arm x 5884-5930 from the north) lies on `rst_c`'s row for 300 px; no contact | no | a comment in the trace; the metal is in Not done |

Connections before and after the fixes:

```
tools/t.sh lc1 sameconn.py 51889ca            -> connections identical
.venv/bin/python tools/sameconn.py 51889ca    -> connections identical
```

Round 4: no findings that change a connection.

### Round 5: full review of the batch of run 3 (2026-12-12 11:47 +0000)

One full review of four pieces (S1, the three rail legs; S2, `tl6`'s ground leg and the strap; C, `r10_b5_q`'s
source side; R43, the six row-end pads), `trace/lc1.txt` at commit 93fb5733. Reviewer: a fresh Claude Fable 5.2
agent, images in `cache/scratch/lc1/review-5/` (20).

Told to suspect: in C, a break, a turn or a second row hidden in a gap between two metals on the 900 px of the row
y 7431 (the dark bars at x 5558-5567, 5597-5600, 5819-5825, 5858-5873, 5990-5999, 6227, 6446), a tap at a crossing
(under the metal y 7430 that lies on it, at x 5836 and x 5973), whether it is `busl`'s row at x 6445-6450; the pad
(5537,7432) (whose metal, and what else leaves it); the thin metal's corner (5387,7434), its jog at y 8041 and the
join to `lc2`'s metal; a contact where it crosses the row y 7505-7525; the follower's candidate (5385,7644). In
S2, where the strap's north edge is, a contact of the strap on either row under it, whether leg and strap are one
metal, a contact of the leg on any of the 23 rows. In S1, a contact of a rail on a row of the band, a break or
step of RB or RC at y 6900, anything under RA. In R43, the south side of the pad (5126,7866) and the covered east
sides of (5124,7605) and (5126,7735).

It checked (4-5.5x in the metal shots, chip 2's stripped shot and the clean shot; `px.py`, `tl5_tracks.py`,
`eof_tee.py`, `eof_marm.py`; the extraction):

- C, the row: one poly from the pad to x 6480; in every gap between metals (x 5564, 5604, 5821, 5866, 5949, 5995,
  6449) both metal shots have orange poly on the row and plain ground above and below (`px.py col`); `eof_tee.py`
  finds nothing on either flank; no hole under the metal y 7430 or `eof`'s arm, and neither has a ring; the
  crossing at x 5836 is solid in both chip-1 stripped shots (red minus green 40-65) against its own pad
  (5840,7470), which has a green hole; x 5582, 5628, 5973 and the leg solid salmon, the metal keeping its width.
- C, the pad: ring, bright centre, green hole, pits in chip 2's stripped shot; pink field west under the metal,
  open poly east at x 5558-5570, plain ground north and south.
- C, the thin metal: an L corner at (5387,7434), no metal beyond it west or north; no contact on the row
  y 7505-7525 (salmon, no hole), 10 px of open poly between it and the pad (5429,7520); (5385,7644) is a speck on
  chip 1 over pink field; the jog at y 8041 is 29 px clear of `rst_c`'s jog and joins `lc2`'s metal; no arm
  (`eof_marm.py`).
- S2: every dark bar on the leg pairs with a row's edge, the hole test on five lines hits only the grey centre
  stripe over field; leg and strap one metal; the strap's north edge has minima at y 7506 and 7515, as drawn; no
  hole on either row under the strap; the band between the two rows is grey-khaki field (154-163 / 126-135 / 108),
  not tan diffusion. An observation, no change: a dark oval of about 15 x 18 px on the leg at (5908,7093) in both
  chips' metal shots, without ring or bright centre, the clean shot plain pink field beneath: not a contact.
- S1: no contact on the nine rows for any of the three rails (hole test on 15 lines; the dark spots are in one
  chip only); no step of RB or RC at y 6900 (edge profiles y 6860-6945); under RA south of y 6730 only the centre
  stripe (`railprof.py`'s "diffusion").
- R43 (4.2x, three shots): all six pads end their poly as drawn; the three metal-covered sides are pink field.
- Full extraction: 0 errors, 0 warnings; the new pieces are on `vss`, `vcc` and `r10_b5_q`.

Findings: none. Not checked: the rails' and the leg's whole lengths by eye at 4x (text tools and views at
2.2-2.5x); chip 2's stripped shot under the wide metals (fringes only); `tools/unsure.py` (the new pieces have no
`?` item).

Round 5: no findings.

### Round 6: full review of the batch of run 4 (2026-12-12 12:33 +0000)

One fresh reviewer (Claude Fable 5.2), commit 141198a2, images in `cache/scratch/lc1/review-6/`. Pieces: T1; the
thin metal of `lc1_w7862`; the thin metal of `lc1_w7928`; the load tie of latch D's upper unit drawn firm, with
R46 at that unit; the west channel's six tracks. Told to suspect: the tie box's west side (whether an outline
separates it from the node's strip; chip 2's stripped shot has a line there) and whether drawing the tie firm is
supported, the tab's end, anything else touching the box; a pad, a contact or a break of T1 at gate 3's column
and the six boxes, the width of its north part, an arm leaving it; the 40 px without a body on `lc1_w7862`'s
metal and a contact onto the node box or the column; taps on the channel's tracks where they are dim over poly
rows.

What it checked, at 4x or more in two or more shots and by measurement: T1's edge lines at x 5028 / 5050 from
y 7229 to y 8067 (chip 2 762 of 864 rows, the clean shot 2), no step at y 7380 (the clean shot's protected zone
begins at x 5022 at y 7350 as at y 7650), the west line on 75 of 75 rows of y 7264-7338, no pad, hole or arm at
the column or the six boxes (`t1_north.png`, `t1_mid.png`, `t1_south.png`, `t1_boxes_a.png`, `t1_boxes_b.png`,
`t1_ov.png`); `lc1_w7862`'s metal joined to its pad, both lines on 54 of 56 rows of y 7925-7980 in chip 2 with
shifts of 5 and 8 px giving 0-2, the node box's centre cream and without a hole (`m6103_top.png`);
`lc1_w7928`'s metal (no dark stretch over 11 px, both lines on 118 of 126 rows, no green; `m5925.png`); R46 (no
line crosses either gate row in the gap in either metal shot, channel-bright poly on both sides; the clean
shot's ring at (6077,7886) is absent from chip 2; `gap_r46.png`); the cell copy by overlay (`latchD_ov.png`);
the channel (`ch_north.png`, `ch_south.png`). **The tie**: in the clean shot at 1 px the strip's east outline
(44-50 at x 5988, y 7962-7992) is absent on y 7996-8006, where tan runs 200, a saddle of 107-116 (5 px, x
5981-5982), 170-188, with no room for field; chip 2's line is the thin metal's margin line (over gate E1's
one-diffusion band 51-79 at x 5988 against 47-57 at the box, 3x3 means; chip 1's fringed shot 42-53 against
37-43; the clean shot has no line at either place); at `tl1`'s copies 1,345 px south and 608 px north, where W's
edge is off the saddle, chip 2's stripped shot has only a saddle (110-135 between 150-186); the tab down x 5998
has two 12 px dark bands round a centre redder than field in three shots, field north of it; east of the box
15 px of pink field before the VSS box's outline at x 6021 (`tie_a.png`, `tie_b.png`, `tie_mos_c.png`,
`tie_mos_a.png`). Its verdict on the tie: drawing it firm is supported. Extraction 0 errors, `sameconn.py
28e676f5` identical, `unsure.py --equations`: `lc1_w7040` FIRM.

Findings: none. Three observations, none of them about a connection or about this file's geometry:

| Observation | Changes a connection? | Outcome |
|---|---|---|
| `trace/urch.txt` draws the channel's tracks 2-6 px east of their bodies ("x 4632" has its body at x 4619-4633), so the tracer's `tl5_tracks.py v 4632` ran off-centre; rescanned by the reviewer on the measured centres: only the five end-pad holes, the ground beyond two ends and a grey speck at (4412,6963) with no ring | no (another package's file; geometry only) | confirmed (`px.py row 7400 4396 4650 2 metal`: bodies 4446-4460 ... 4618-4632); the scan was run again on the measured centres with the same result and the notes' section on the channel rewritten; `urch`'s geometry goes to the coordinator in the handoff |
| the notes said `eof_greenw.py` finds only lines 3-6 px wide and the south bands under T1; it also lists patches 10-18 px wide at the boxes, all dark (red 55-109), on outlines or south bands; gate 8's band is solid in the other two stripped shots where the pad (5082,7823) has its hole | no (notes only) | confirmed; the sentence in "Run 4", T1, corrected |
| could not check: poly through the tie box's own bands; the tie's open side in chip 2 at this copy; a break of T1 or of `lc1_w7862`'s metal inside a box's outline band (8-20 rows): over the boxes of gates 4, 5 and 7 the box's own lines coincide with T1's, so continuity there rests on the clean shot's cream centres against the uncovered boxes of gates 1 and 2 | - | as the notes have it (Ambiguity 9; "Run 4", T1, the table and the control) |

No change to `trace/lc1.txt` after the round.

Round 6: no findings.

### Round 7: full review of the batch of run 5 (2026-12-23 08:59 +0000)

One fresh reviewer (Claude Fable 5.2), commit 0195a6e2, 15 images in `cache/scratch/lc1/review-7/`. Pieces: gate
1's load; the pull-downs of gates 4, 5, 7 west of the rail; gate 8's pull-down; the east edges of gates 6 and
1 (with gates 2 and 3 as drawn); the load channels of gate 6 and gate E1; and the claim that nothing else in
the open parts of the column is a device left out or a device drawn that is absent. Told to suspect: a source
tab or a touching band east of the rail at gate 8; whether the line across the rows of gates 4, 5, 7 at x 4909
is the diffusion's edge and whether the band lies against the row there; whether gate 1's box is diffusion,
joins the band under the arm's edge, and whether an edge crosses the load gate at y 7027; any change touching a
box or a poly so that a transistor appears or goes; the narrow strips beside the load gates of gates 4, 5, 7.

What it checked, at 4-5x in two or more shots and by measurement: gate 8 (stripped shot red minus green -3 at
x 5000-5018 above the row, against +11 on gate 6's tab and +25 on gate 7's; the clean shot pink under T1 there,
200/120/132, where gates 4, 5, 7 are tan; the reddish 10 px at x 4990-5000 is the rail's shoulder, present at
y 7760 over certain field; two lines, y 7965 and 7974, below the row at x 4998-5000 where there is one under
the rail and at gate 6; the band reaches the output box with no line between: `g8_ma.png`, `g8_m1b.png`);
gates 4, 5, 7 (a line across each row at x 4909-4910 in both metal shots, in line with the tab's west edge and
the band's north edge; one 8 px line between row and band at x 4916-4918, two at x 4899-4901; no line between
tab and VSS box in the clean shot: `p2_metal.png`, `p2_acid.png`); gate 1's load (lines across the load gate at
y 6996 and 7065 only, in `metal`, `metal1`, `acid`, on three columns; the box blue 82-87 against the gate's 66);
the east edges (gate 6 x 5012-5014, gate 1 x 5041-5042, gate 2 x 5012-5013; gate 3's column edge across both
rows at x 5000, each row with diffusion on one side only at x 4992); gate 6's load (y 7702, 7740) and E1's (y
7746, 7783; row edge x 6098: `e1_load.png`, `e1_pd.png`); the channels of gates 2, 3, 4, 8 as drawn; the whole
column overlaid at 2x in both chip-2 shots (`col_a.png`, `col_b.png`, `col_c.png`); `tools/wl_open.py`; both
`tools/sameconn.py` commands against eee918e3 (connections identical) and the transistor list (the same 19
devices on the same nets).

Findings: none ("no findings"; no drawn edge off by more than about 3 px). Two notes on the evidence, checked
here:

| Note | Changes a connection? | Outcome |
|---|---|---|
| the drain strips of gates 4, 5, 7, gate 1's box and gate 8's tie stub (4880-4897, 7925-7980) have field colour in both chip-2 shots, and `wl_open.py` lists them as drawn diffusion on field; they are diffusion by their outline (the line at x 4865 turns into the band's edge at a concave corner: `strips_metal.png`, `g8load_ma.png`); the notes' "same numbers as gate 4's strip" does not separate diffusion from field | no (notes only) | confirmed (`px.py row 7048`: strip 151/125/82, field 156/131/82); the sentence in "Run 5" rewritten to rest on the outline |
| whether gate 1's box joins the band under the arm's edge line (y 7024-7030) is visible in no shot; if it did not, the load's W would be 30 as before, on the same nets | no (a width) | the place itself is hidden, as the reviewer says; the clean shot, protected under the arm, lacks the band's south edge line on the box's columns where it has it 15 px east (`px.py col 4854`, `col 4858` against `col 4872`, `col 4880`, y 7014-7042, acid1b), which carries the join to the margin bar; written up as Ambiguity 10, drawn joined |

Not checked by the reviewer: under the rails, T1 and M_c2 beyond the rows profiled; latch D's upper unit; the
wiring east of x 5110; gate 1's tie under the arm; `tools/unsure.py` (the file has no `?` item).

No change to `trace/lc1.txt` after the round.

Round 7 (at 0195a6e2): no findings.

### Round 8: full review of the batch of run 6 (2026-12-28 16:05 +0000)

One fresh reviewer (Claude Fable 5.2), commit 4ead6601, images in `cache/scratch/lc1/review-8/`. **The
coordinating session started the reviewer from the tracer's brief** (`cache/scratch/lc1/brief-8.md`, passed
verbatim) and sent its report back unedited: the tracing agent of this run had no Agent tool. Pieces: R11 at
`rst_c`'s pad (5583,7519); R11 at `eof`'s pad (5537,7561); R94 for the strip. Told to suspect: the north metal at
the first pad (19-21 px of dark with a half-bright sliver: ground or poly, so that the metal ends short?) and
whether either metal only grazes it; whether the arm east of the second pad is on it after all (the 10 px read
as open poly from colour), whether its metal leaves only west, the notch (5492-5506, 7552-7568) and the corner
(5476-5488, 7562-7568) as contacts; for R94 the tool's limits (an end classed by geometry of something else, a
row crossing a hidden strip just before a pad or tie, wide shapes and overlapped ends) and the region's thin
metals.

What it checked, at 4x in two to four shots and by measurement: piece 1 (`p1_metal.png`, `p1_clean.png`; `px.py`
col 5584, row 7488, col 5552, row 7520): the north metal x 5576-5588 and the west metal y 7514-7528 each arrive
head-on, the clean shot protected pink unbroken from each body to the hole, the sliver y 7504-7506 salmon there
(the pad's poly inside the ring, not ground); south, green ground y 7544-7550; east, orange open poly x 5602-5612,
then the crossing metal x 5618-5632 with no hole under it. Piece 2 (`p2_strip.png`, four shots; `px.py` rows
7555, 7562, 7569; `textmap.py 5462 7544 5522 7580 2 --acid`): x 5558-5568 orange in both chips (blue 52-61 and
38-47), like the control east of `rst_c`'s pad, no ghost there in chip 2's stripped shot, the arm's own end line
at x 5570-5572; the metal leaves west only; the notch (chip 2 only, no ring, the wedge open northward) and the
corner (full-bright, no ring, clean pink) are not contacts. Piece 3: its own enumeration of the centre lines'
ends (140, wide ones included) finds none without a contact, a tie or a drawn diffusion; the three listed ends
by `px.py row 7878`, `7921`, `7999` and `x6103.png` (bare ground x 5988-6010 and 5986-6008; uniform tan under the
rail west of (6087,7999), col 6050); `lc1_r94.py cut v` along x 5473, 5516, 5560, 5974, 6103, 5083, 6213, 6255,
6297: no tan-flanked or channel-bright row but the drawn gates; unit u7900's two L gates separate under the thin
metal x 5756 (`u7900.png`); views at 2.4x with all traces (`L1`-`L3`, `R5440`, `R5690`, `R5940`): nothing undrawn
seen.

| Finding | Changes a connection? | Outcome |
|---|---|---|
| `tools/lc1_r94.py` classed three gate overhangs as "pad" because another feature's contact lies within its radius: (4941,7170), (4931,7691) (west ends of gate rows; the rail's VSS contact 24-25 px off) and (6061,8057) (`lc2`'s copy of `tl1_ua`); all three cross drawn diffusion, with 10-12 px of bare ground beyond the first two; the notes' "13 gate ends" is too few | no (the tool's counts and a sentence; no geometry) | confirmed, and a fourth of the kind found with it, (6024,7734) (gate E1's row, `trace/lc1.txt` line 285). The tool now counts a contact or a box only on the end's own poly: pad 18, tie 18, gate 17, free 0; none of the four has a thin metal within 30 px. "Run 6" corrected |

Not checked by the reviewer: `tools/follow.py` was not re-run; the band y 6350-6900 and the west channel by
enumeration only, not by views; run 4's ties and thin-metal readings; cell copies beyond these views.

No trace file changed in the run or after the round. `tools/t.sh lc1 sameconn.py 4ead6601`: `connections
identical`; `.venv/bin/python tools/sameconn.py 4ead6601`: `connections identical`.

Round 8 (at 4ead6601): no findings that change a connection.

## Not done

True after run 6 (2026-12-28). Nothing in the strip is known to be undrawn (`tools/undrawn.py 4400 6350 6450
8067 --layers DPM`; `tools/bd1_audit.py 4400 6350 6450 8067`, run 3), and the re-reads this package's rows name
(R11, R16, R41, R43, R65, R35, R46, R94) are done for `trace/lc1.txt` and, for R11 and R94, for what the other
files draw in the strip. Left:

1. **Ambiguity 9**: the open side of the load tie of latch D's upper unit is read in chip 1's clean shot only;
   chip 2's stripped shot has a line there that is deeper than its controls. Nothing to do in these photos.
2. `r10_b5_q`'s driver: east of `busl`'s port (7600,7246-7266), the row y 7256 on east to about x 7930 where
   it turns south (`cdp2`'s region; not this package's).
3. Not this package's files, seen from here: `lc2`'s `?M 5037,8150 y8067` is T1's next stretch (T1's edge lines
   are x 5028 / 5050 at the strip's edge; the method of "Run 4", T1, applies to it as it stands); `lc2`'s copy
   of `tl1_ua` (latch D's lower unit) still has its `?` tie, which marks `lc1_w7928`; the cell `tl1_ub` has its
   thin metal 8-10 px east of where it lies at this copy (R35(b)).
4. R16 elsewhere: `lc2` and `lc3` continue this gate column south (a ninth gate of the build straddles y 8067)
   and were drawn in the same week by the same method; the device widths this run corrected here (a pull-down
   drawn to the rail's width or 33 px short, a strip drawn as poly) are the kind to look for there
   (`tools/wl_open.py`, then `tools/wl_edges.py` along each gate row and down each load gate).

Done by others since the list of 2026-11-17 (each checked against the survey of run 3): latch D's lower unit and
gate 9 (`lc2`); cluster E's west half, the thin metal x 5965-5982, the metal x 6160-6180, the upper VCC box, V5,
the C-shaped poly, the rows y 7517 and 7561 (`eof`); the diagonal bundle and the crossing field (`eof`, `busl`,
`tla`); the west channel's metals (`urch`).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- "Two metals lie on [`lc1_w7040`'s row] lengthwise without contact: ... x 6098-6307": that metal is
  `rst_ck` (`eof` run 2). Ports: the second through line is `res_b`, the third through line is `lpstb_b`, `rcs_x1`
  drives `rcs_x1`, line X (the first through line of the left-centre strips) is `rst_a`. "Believed, from the user: ... `rst_c` a chip-wide reset
  of some kind": traced, it is a buffered NOR(`lpstb_b`, `res_b`); the believed "three buffered copies ...
  the pattern of `rst_ck`, `rst_rc`, `rst_lat`" does not hold: they are copies of the reset. Not in the
  ports: an undrawn poly (`tl3_w3982`) enters at about (5065-5083, 6900), beside and under M_a. The
  polys of `res_b`, `lpstb_b` and the reset copy run on south below their pads into the diagonal bundle
  at (5150,6900), (5203,6900), (5266,6900): three of the bundle's undrawn lines.
- From `lc2`: `lc1_w7928`'s pad is at (5927,8131) on the lower unit's load plate; `ck_out`'s pad is
  at (6212,8128) and the metal runs on through it, south and east along y 8250-8268; `rst_c` ends on
  the pad (6254,8214) and is latch C's (and B's) clear; **latch D's data is `lc1_w7780`**. `lc1_w7170`'s
  metal T1 runs on to a pad (5232,8214) and a row west to a track down `lc2`'s west cluster: it is
  `lc1_w7170`, the clear of `lc2`'s counter. `lc1_w7990` drives `lc2`'s gate 9, whose output metal
  re-enters at x 5118-5136 and runs far north. Wires crossing y 8067 with no port here: `clk_lc`
  (x 6159-6177), `lc1_w7928` (poly x 6401-6415), `lc1_w7170` (x 6332-6350), `rst_ck` (
  x 6422-6440), `lc1_w7733` (x 5508-5524), `tl4_w4068` (thin metal x 5967-5981), row 4's metal
  (x 5422-5438). Geometry: in the `tl1_ub` instance the pad of `lc1_w7862` has its hole at (6105,8265)
  against (6115,8272) drawn.

## Corrections (coordinator, from the handoffs of 2026-11-19, second batch)

- Ports, `lc1_w7780` P (6450, 7772-7788) "seen to x 6710" (`eof` run 5): the row ends on a pad with a
  contact (6815,7778), whose metal goes south (drawn by nobody). The poly one track down at
  (6450, 7812-7832) is another net: row 3 of `eof`'s gate `g7700` (`lc1_w7170`).
- That poly runs on west inside this strip to a pad with a contact (6339,7824), whose metal x 6333-6349
  goes south onto `lc2`'s metal of `lc1_w7170`: drawn by `eofw` (`trace/eofw.txt`, wire 3). So the gate
  on `rst_ck`'s tap row is one more load of `lc1_w7170`.
- **The wire this block called w7908, latch D's enable, is the gate line of `tc2`'s latch** (and that net is `ck_out`: `tl4` runs 11-12) (`eofw`: a metal
  staircase from `lc2`'s end (6450,8259) to a T (7273,8710), north to row 2 of `eof`'s gate and on to
  `tc2`'s metal (7837,6400); firm, resting on two joins read without `?`: `notes/blocks/eofw.md`,
  Ambiguities 1 and 2). No driver was met on any of it; "believed a chip-wide inverted clock" stands
  untested.
- **`lc1_w7170`'s driver is found** (`lc3`, run 2b): `lc1_w7170` = NOT `rst_c`, the lower inverter of
  `lc3`'s gate pair; `rst_c` comes from a metal that enters `lc3` at (6450,9455).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The diagonal bundle's "about nine more lines": drawn since by `eof`: the rows y 7170 (`lpstb_b`), 7214 (`res_b`), 7257 (`rst_a`), 7300 (`tl3_w3982`) with their pads, and the middle row y 6996 with its pad (6146,6997) (`bd1_n2`, to `tl5`'s bus poly x 5412); `rcs_e4`'s by `tla`. Left: the rows y 6953 and 7040.
- "`lc1_w7040` ... to a pad with a contact (6471,7930)": the metal that stands 25 px south of that pad on the same x (the L at y 7978) is `tl3_w3982`'s, not joined.
- `lc1_w7928` has one more load: the first of three inverters at x 7416-7606, y 8068-8448 (`eof` run 12), by a poly row y 8040.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- Ports, `lc1_w7780` P (6450, 7772-7788) "gate E1's output row; seen to x 6710": the row runs on to an end pad with a contact (6819,7780) and from there down the left bus field to a pad (7100,15175) and a poly row y 15218 toward the bottom-centre logic's west rail (`busl`, piece `ga`, 2026-11-20; no tap; load open). It is not joined to the poly that lies on the same line east of x 6870, which is `eof`'s row of `lc1_w7170` coming up from y 7821.
- Latch D's enable ("No driver was met on any of it; believed a chip-wide inverted clock"): the net is `ck_out`, the clock buffer's output (`tl4` runs 11-12, firm joins; the metal x 6016 from (6016,6900) is one with `tl6`'s at (6016,6350)). Not inverted: it is `ck_out` itself.
- Of the diagonal bundle from `tl5`'s polys x 5368 / 5412 / 5455: the south-west diagonal (x - y = -1439) and its row y 7041 to the end pad (6188,7042) are drawn by `busl` (piece `gd`): `rc_l3`; the middle one is `eof`'s `bd1_n2`; the north-east one (x - y = -1306; seen as poly for y 6830-6950; the row y 6953 and the pad (6190,6955) lie where it would land) is not followed. `rcs_mv`'s poly column x 6236 through the band above the strip is drawn by `busl` (piece `fc`).

## Corrections (coordinator, from the handoff of `busl` run 14, 2026-11-21)

- Ports, "`rst` (gate 3's output) ... out at x 6450 (seen to x 6710)": the row runs on east under twelve tracks to an end pad (7076,7388) and by `busl`'s piece `xn` (the metal x 7078, a poly hop, a diagonal, the track x 6906) down the left bus field to the gate that clears the light pen flag (`lp_flag`). In the extraction `rst` now gates two pull-downs: the inverter that makes `rst_n` and this clear.

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- "Left: the rows y 6953 and 7040" and "the north-east one (x - y = -1306 ...) is not followed": both rows are drawn by `busl` (y 7041: piece `gd`; y 6954 with the north-east diagonal: piece `ha`, the wire the wire `tl5` called w3461 = `rc_eq_r7`).
- New for the band, undrawn: a thin metal along y 6849 from a pad (5668,6846) west over the three diagonals to about x 5339, and the poly row from that pad east to `busl`'s pad (6146,6847) (`rst_b`'s west end); the poly row west of the pad (6189,6716) (`rst_b`).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- Not done, "The west half of cluster E (x 5650-5840): not looked at beyond the rail profile. The pads (5472,7866)
  and (5515,7910) feed rows into it; the pad (5537,7561) is the west end of `lc1_w7733`'s row": drawn by `eof` run 78
  (pieces `u7900`, `stb`, `s7733`; review round 93). The west half is one unit, **the NOR that drives `ral_stb`**:
  `ral_stb` = NOR(`lc1_w7733`, `clk_w`) (firm), under a third rail, VSS x 5667-5713 (joined to the east VSS rail by
  the strap y 7508-7566), with 250 px pull-downs and a short wide load. The pad (5470,7866) is on `lc1_w7733`'s metal
  and its row is the NOR's first gate (it does not feed the unit from elsewhere: the metal comes from the pad
  (5537,7561) and goes on south to latch B); the pad (5516,7910) is the NOR's output, on `ral_stb`'s metal staircase
  north to `tl6`'s port (5755,6350).
- **`lc1_w7733`'s driver is `lc2`'s latch B** (its output Na, the wire `lc2` drew as w8341; `@alias` in
  `trace/eof.txt`): the row y 7552-7570 is one poly from the pad (6297,7561) west under six metals (no tap) to the pad
  (5537,7561), whose metal runs west and south on x 5467-5480, through the pad (5470,7866), east along y 7947-7960 and
  south on x 5510-5522 onto `lc2`'s metal at (5516,8067). As extracted since run 79: `lc1_w7733` = NOT((`eof_w16213` AND
  `clk_lc`) OR `lc2_w8215`) (marked).
- Not done, "Cluster E, the rest: the thin metal x 5965-5982 (through; contact candidates (5971,7883), (5973,7856))":
  drawn by `eof` run 77 (piece `s4068`) from the corner (5974,7607) to y 8075 as `tl4_w4068`, with two `?M` stretches
  over tie boxes (y 7705-7750, y 7986-8022; AMB-072); no contact at either candidate (bars of 6-10 px, the two edges of
  a poly row y 7862-7884). The wire runs on north by two pads ((5841,7607), (5711,7606)) and the track x 5800 to `tl6`'s
  track U2 at (5799,6350); its driver is the inverter below latch C, `tl4_w4068` = NOT `lc2_w8822` (marked).
- Drawn by `eof` run 79 (piece `en`) in this strip: the row y 7639-7657 between the pads (5558,7650) and (6165,7650),
  the metal x 6161-6175 north of y 8067 and its leg along y 7475 to x 5973 and north to `tl6`'s port (5972,6350): all
  `clk_lc` = NOT `ck_out` (firm), the enable of latches B and C and (the wire `tl5` drew as w3505) of `tl5`'s latch a
  and `tl4`'s upper latch. The leg lies on `rc_stepreq_n`'s poly row for 200 px without a contact.
- Still undrawn here: other packages' ground inside `eof`'s strips (its Ambiguities 249, 255), among it the north edge
  of the NOR's VSS metal, which lies further north than it is drawn.

## Corrections (coordinator, from the handoff of `eof` run 81, 2026-11-30)

- Other metals of x 5100-5600, "V5 (x 5331-5351, down from the north to y 7570, west, south along x 5247-5270, west
  along y 7900-7920, south along x 5115-5137 out of the strip)": V5 does not come from the north. It begins at a
  plain corner (5341,6849), where the thin metal y 6849 from the end pad (5668,6847) arrives from the east
  (`tl5_tracks.py v 5341 6830 7600 --half 2`: no metal north of y 6842), and it ends on `lc2`'s pad (5127,8080), the
  output of gate 9 of the gate column: it is `rst_cnt`, drawn by `eof` run 81 (piece `gab`; `notes/blocks/eof.md`,
  "Run 81"; review round 96, no findings). `rst_cnt` = NOT `lc1_w7990` (firm): the reset, buffered by gates 8 and 9.
- On its leg x 5341 V5 crosses six diagonal polys, `rst`'s row y 7388 and `rst_c`'s poly link y 7520 with no pad and
  no contact (at (5341,7388) and (5341,7520) both chip-1 stripped shots show solid poly, against a hole at the
  control pad (5300,7520); chip 2's stripped shot decides nothing there: trap 15).
- The Corrections line "New for the band, undrawn: a thin metal along y 6849 from a pad (5668,6846) west over the
  three diagonals to about x 5339, and the poly row from that pad east to `busl`'s pad (6146,6847)": drawn by `eof`
  run 81; the net is `rst_cnt` (as the correction after `busl` run 19 said), not `rst_b`. Still undrawn in the
  band: the row y 6716 west of `busl`'s pad (6189,6716) (`rst_b`), the metal x 5713 north of y 6900 (`rst_c`'s
  branch), the wide metal x 5887-5930.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The port `rst_c` M (5713,6900) "followed to y 6365" is met: the metal ends on the pad (5711,6370), on `rst_c`'s
  row along y 6371 (`eof` run 99).

## Corrections (coordinator, from the handoffs of `eof` runs 108-131, 2026-12-10)

- `ports.d/lc1.txt`, `rst_b` M (5288-5310, 6900), "followed to y 6720, where it turns east": it is a T, not a
  turn (`eof` run 120, review round 141): the thin metal y 6717 runs both ways from (5300,6717), west to `ur`'s
  `sl_gab` (old name) and east to `busl`'s end pad (6189,6716) of `cdp2_w6845`. All three are `rst_b`. The ports note is
  corrected.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- `r10_b5_q`'s driver (line 746, item 2; "east of x 7930") is R10's bit 5 (`cdp2`, 2026-12-17, piece `r10`).
