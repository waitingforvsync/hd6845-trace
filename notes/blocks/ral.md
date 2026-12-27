# ral: the stage in front of the RA pad drivers (x 13960-16330, y 4220-4560)

## Status

**The cell is traced in full, with no `?` item, and its sizes are re-read** (`trace/ral.txt`, cell `ral_cell`,
7 transistors; five copies s0-s4 here, west to east, s0 = RA bit 0; fourteen more in `trace/mal.txt`). Per cell:
`ral_n1` = NOR(`ral_a`, `rst_cnt`), out = NOT `ral_n1`, a pass transistor on `ral_stb` into node a, a hold device
from the output back to node a: a static latch, transparent while the strobe is high, forced high while `rst_cnt`
(the reset buffered) is high. Outputs `ra0_drv_in`-`ra4_drv_in` (RA4's was an open join under a `_u` label: the join through
`r9c` is firm since `r9c` run 2, and the refresh of 2026-12-24 renamed it).
Run 2 (2026-12-23, re-read item R14, on Fable): every device's edge lines read at all 19 copies in both metal
shots (`tools/ral_sizes.py`). The two devices R14 names are as drawn (inverter 2's pull-down: the whole Z is gate;
the pass transistor 68/25). Corrected, geometry only, connections identical: inverter 1's load 35/50 to 35/37,
inverter 2's load 60/37 to 64/37, the hold device 16/90 to 20/90, five contacts moved 4-9 px onto their rings.
The ports are in `ports.d/ral.txt` (all meet `rab`'s, `r9c`'s, `bustop`'s and `tc1`'s under the same names).
Review: rounds 1-3 (2026-11-17) and round 4 (2026-12-23), below.

## Not done

Nothing in the band is undrawn or uncertain. What is left is not this package's geometry:

1. **R34 for the fourteen MA copies** (`mal`): as placed they lie a few pixels off their contact rings, the same
   way at every copy (`tools/rdp1_rings.py ral_cell mal`: the three pad contacts 4-10 px, both chips, spread 1-4 px;
   `tools/ral_sizes.py --layer metal1`: m0-m10 about 4 px one way along the master's x, m11-m13 about 2.5 px the
   other). The sizes do not depend on it (differences of edges); the placement offsets are `mal`'s `@inst` lines.
2. The hold device is believed depletion-mode (gate on VSS, as `cdp2_lat`'s), not seen.
3. Ambiguity 2 (the west end of inverter 1's load block over field or over the land): changes no net and not the
   load's W/L as drawn.
4. The twentieth `findcell` hit at (8450,5562) is `mal`'s Not done 3.
5. At the fourteen MA copies `tools/ral_sizes.py` does not separate the end of Tf's poly foot from the strip's
   north line 9 px on (cut L prints `+6|` there); that the foot stops short is seen at the five RA copies and is
   taken to hold for the same cell turned (round 4 could not check it either). A look at two MA copies would do.

## The cell as first traced (2026-11-17 14:14 (UTC+1), contributor session; inverter 1 reviewed in three rounds)

What follows down to "Review" is the record of that pass, corrected where it stands and dated where run 2
(2026-12-23) changed a number; where `rst_cnt` and `ral_stb` come from is in the Corrections at the end.


**The cell is traced in full** (`trace/ral.txt`, cell `ral_cell`, five copies s0-s4 west
to east; s0 is RA bit 0's cell, at x 13960-14460): 7 transistors per cell, 35 in the band
(and 98 in the fourteen MA copies, `notes/blocks/mal.md`). Inverter 1 is drawn: it is a
**two-input NOR of node a and `rst_cnt`**, so the cell is a static latch, transparent
while the strobe is high, **whose output `rst_cnt` forces high** (AMB-018 settled as its
second reading). Nothing in the cell drives `rst_cnt` (AMB-017 reading B: no). The device
sizes of re-read item R14 are corrected. Outputs: s0 and s1 join the RA0 and RA1 pad
drivers' input lines (`ra0_drv_in`, `ra1_drv_in`); s2-s4 join r9c's RA2-RA4 comparator-unit
lines and reach the pad drivers through `rad`'s lines: RA2 and RA3 renamed `ra2_drv_in`,
`ra3_drv_in`; RA4 joined only through r9c's `?P` then (a `_u` label, aliased; firm since `r9c` run 2 and `ra4_drv_in` since 2026-12-24).
The hold device's two `?` items were re-read on the group medians and are now drawn firm
(below, "The hold device's two joins"). Left open: where `rst_cnt` and `ral_stb` come from.

### Logic (extracted)

```
ral_a_s#   <- rax_o#            pass transistor 68/25 at (14046,4468) + 434 per cell, gate ral_stb
ral_n1_s#  = NOR(ral_a_s#, rst_cnt)
                                 pull-down 94/22 at (14061,4333), gate ral_a_s#
                                 pull-down Tf 94/20 at (14160,4399), gate rst_cnt
                                 load 35/37 at (14054,4272), gate tied to ral_n1_s#   (35/50 until 2026-12-23)
out_s#     = NOT ral_n1_s#      pull-down 199/22 at (14332,4410) (the extractor's figure for
                                 the Z-shaped gate, which is its centre line; 31 + 51 + 73 along
                                 the three legs' straight edges),
                                 load 64/37 at (14332,4298)       (out_s0 = ra0_drv_in; 60/37 until 2026-12-23)
ral_a_s#   <-> out_s#           hold device 20/90 at (14245,4486), gate VSS   (16/90 until 2026-12-23)
```

So, per cell: `out = ral_a OR rst_cnt`; while `ral_stb` is high `ral_a` follows the input
`rax_o#`; while it is low the hold device (believed depletion-mode, gate on VSS: a weak
always-on path, as in `cdp2_lat`) feeds the output back onto node a and the cell holds.
While `rst_cnt` is high the output is high whatever node a holds, and through the hold
device node a is pulled high too, so with the strobe low a high `rst_cnt` **sets** the
latch. `tools/unsure.py --equations`: both equations are FIRM for RA0-RA3 and for all
fourteen MA copies (RA4's output depends on r9c's `?P`). The feedback path is not an
equation; it is the hold device, whose two joins are below.

This does not sit easily with the name: `rst_cnt` is the counters' `_m` to `_mb` transfer
gate line (`mra`, `wl`), which would be expected to pulse every character. A line that
forces all five RA outputs high whenever it is high cannot do that in normal operation.
Either the net is not what its name says at this end (the join is drawn, firm: metal
y 4287, three poly hops), or it is low in normal operation. Not settled here; it bears on
AMB-017.

### Inverter 1: how it was read (2026-11-17 14:14)

Three earlier passes with single shots and the 19-copy median did not resolve it. What
did: **the medians of the two groups kept apart**, over a wider window
(`tools/ral_comp19.py --groups`: `ral_cr`, the five RA copies; `ral_cm`, the fourteen MA
copies turned back). The two groups lie under different metal and beside different
neighbours, so a feature both show is the cell's. The chip-1 metal shot (`metal1`) of
`ral_cm` is the clearest single view (`cache/scratch/ralinv/ev_cm_w.png`, with the trace
over it); poly not under metal is orange and grainy there, diffusion plain.
All views named in this file without a folder are in `cache/scratch/ralinv/`.
Diffusion against field in the open was decided by colour profiles of `ral_cr`
(calibrated on the input strip and on the field beside the hold block: diffusion reads
R-G about 40-46 in the metal shot and 30-35 in the chip-2 stripped shot, field about 20
and 0), under metal by the clean shot (diffusion 195/177/136, field 156-177/130-140/115,
poly over a channel 240/170/124, poly over field 213/168/118).

| Piece | Where (master) | Evidence |
|---|---|---|
| Pull-down on node a | poly bar y 4322-4344 over the diffusion 14014-14108 x 4301-4376 | the bar is orange and grainy in both metal shots; the diffusion's edges cross it as dark lines at x 14010 and x 14108; diffusion colour north (column profile x 14060: y 4301-4313) and south (clean shot under the line's metal, (14060,4360)) |
| Its source | the diffusion south of the bar runs east under the line's metal to Tf's source box and the VSS contact (14118,4423) | one outline: the lower edge y 4378 turns down at x 14105 into the box's west edge (`cache/scratch/ralinv/w5_metal.png`); clean shot at (14130,4362): diffusion |
| Its gate = node a | the bar goes on west over field to x 13984, turns south (x 13984-14006, under the line's metal, no ring), and ends in a buried contact (box 13982-14016 x 4390-4420, heavy outline, light centre) on a diffusion wire y 4395-4410 under the VSS rail, which runs east to x 14086 and south along x 14065-14086 into node a east of the pass gate | `ral_cm` metal1 (`kw1.png`); single shots of s1 in four layers (`b1.png`-`b4.png`); the wire's colour under the rail is uniform 196-204/167-177/134-140 over its whole length (row y 4402, column x 14074), with field (168-177/118-138/101-114) between its east end and Tf's box |
| Pull-down Tf on `rst_cnt` | as before, but the diffusion runs up to y 4352 (W 94, was 66) | channel colour under the line's metal at (14160,4360) |
| Its drain = `ral_n1` | the strip x 14172-14196 widens to x 14206 at y 4352-4368 (a diagonal edge from (14206,4368) to (14196,4386) in both metal shots) and goes north as a strip x 14192-14206 beside the pad's field island to a band y 4274-4292 | `zt1.png`, `nm.png`; clean shot at (14190,4360): diffusion; row y 4282 x 14196-14229: diffusion |
| The pad of `rst_cnt` sits on a field island | outline 14130-14192 x 4290-4350, the poly pad inside it | two nested outlines in every metal view; the ring between them is field. The bar's east end (x 14128) stops 12 px short of the pad on this island (`nk2.png`) |
| `ral_n1` onto inverter 2's gate | buried contact at the top of the Z poly: box 14240-14272 x 4270-4295 with a light centre, the band entering from the west | `zt1.png` (`ral_cm` metal1), `o_s1e_m.png` |
| `ral_n1` north of the bar | the band goes west above the pad's island to x 14128, down a neck x 14113-14128 round the load's corner, into the diffusion north of the bar | the chip-2 stripped shot of both medians shows one light path round the corner (`nk4.png`, `nk5.png`); no edge line across it in the row profile y 4310. The clean shot is murky here (dark red-brown at x 14086-14125) and the chip-2 shots read greener east of x 14086 with no edge between: taken as one region |
| Load | VCC contact (13980,4240) (ring in both metal shots of both medians, specks in the clean shot) on a land 13966-14072 x 4220-4268; strip x 14037-14072 south into `ral_n1`; poly block 14016-14110 x 4246-4296 over it (the strip's edges cross the block at x 14036 and x 14072); buried contact at the block's south-east corner (box 14088-14110 x 4276-4298, light centre) onto `ral_n1` | `top_m.png`, `top_b.png`, `ld1.png`, `ld2.png`, `nk2.png` |

Overlays checked at 3.3-3.8x: s1 west and east halves in the metal and clean shots
(`o_s1w_m.png`, `o_s1w_b.png`, `o_s1e_m.png`, `o_s1e_b.png`), s0's west half
(`o_s0w.png`), MA copies m4 (both halves, `o_m4a_m.png`, `o_m4b_m.png`) and m12
(`o_m12a_m.png`), and the two medians (`ev_cm_w.png`, `ev_cm_e.png`). Full extraction:
0 errors, 0 warnings, no net with several names; every copy gives the same two gates.

### Device sizes (re-read item R14, 2026-11-17 14:14)

| Device | Was | Now | How measured |
|---|---|---|---|
| Inverter 2's pull-down | 61/25 | 199/22 by the extractor (about 170 along the gate's centre line) | the diffusion is one piece 14229-14362 x 4322-4447 (stepping in to x 14252 below y 4391), and the whole Z-shaped poly is gate: west leg x 14247-14270 (source strip x 14229-14247 west of it, drain east of it above y 4353), middle leg y 4353-4374 (drain north, source south), east leg x 14321-14344 (source west, drain east). Row y 4335, column x 14295, row y 4410, column x 14333: channel colour under metal on the middle and east legs, diffusion colour both sides of each leg. South of the middle leg the chip-2 metal shot reads greener at x 14248-14281 than on the source strip, with no edge between and uniform in the chip-1 metal shot (`zg1.png`): taken as the same diffusion |
| Inverter 2's load | 61/32 | 60/37 | block 14283-14395 x 4279-4316 (it overhangs the strip's west edge by 15 px: column x 14289 is poly) |
| Pass transistor | 16/26 | 68/25 | gate poly x 14033-14058 (row y 4465: edges at x 14031 and 14059), top end y 4421; diffusion under it from y 4434 (edge under the poly in the clean shot, column x 14047) to y 4502 (edge across the poly in the metal shot), with no edge between; diffusion both sides (west: clean shot green at y 4455-4470 and tan under the rail at y 4437-4446; east: the wire x 14065-14086) |
| Tf | 66/20 | 94/20 | above |
| Hold device | 16/90 | unchanged | not re-read (re-read 2026-12-23, run 2: 20/90, below) |

Ratios (2026-11-17): inverter 1 (94/22) / (35/50) = 6; inverter 2 (199/22) / (60/37) = 5.6. With run 2's loads
(below): inverter 1 (94/22) / (35/37) = 4.5; inverter 2 (199/22) / (64/37) = 5.2.

### Device sizes re-read at every copy (run 2, 2026-12-23 06:56 +0000; re-read items R14 and R34)

R14 asked for inverter 2's pull-down and the pass transistor; the 2026-11-17 table above had answered it from the
medians of the two groups. Run 2 read the edge lines that bound all seven devices **at each of the 19 copies, in
each chip's metal shot**: `tools/ral_sizes.py` carries eighteen cuts of the master cell to every copy by its own
`@inst` line and prints where each edge line's darkest sample lies and the sizes between the lines' centres
(`.venv/bin/python tools/ral_sizes.py --layer metal`, `--layer metal1`; run without `TRACE`, so that `mal`'s copies
load; `--raw CUT` prints a cut's samples). The trace draws to the inside of the lines, about 3 px in on each side.

| Device | Between line centres, 19 copies, both chips | Drawn | Result |
|---|---|---|---|
| Pass transistor | W 65-74 (diffusion's edges under the gate at y 4433 and y 4503; two copies in chip 2 read a neighbouring line), L 27-30 (x 14030, 14058) | 68/25 | as drawn |
| Inverter 2's pull-down | west leg 28-33 wide (diffusion's north edge y 4323 to the middle leg's north line y 4352; at seven copies in each chip the tool takes the metal's own edge line 6 px further north instead and prints 23-25, with 33-36 for the middle leg's L), middle leg 45-49 (between the legs), east leg 62-68 (middle leg to the diffusion's south edge y 4445); L 25-29 on each leg (single copies in chip 1 read 19, 23 and 34 on the east leg, under the rail); source strip west of the west leg 14-21, drain strip east of the east leg 15-24 | 31 + 51 + 73 and two corners (199 along the centre line), L 21-23 | as drawn |
| Hold device | strip 20-23 wide under the block (y 4474, 4495) and 21-24 in the open (y 4473, 4496); block 89-92 long; its foot 13-18 px beyond the strip's south line (y 4508-4511) | was 16/90, block to y 4500 | **strip redrawn y 4476-4496, block to y 4507: 20/90** |
| Inverter 1's load | strip 36-38 (x 14034, 14071); block's edge lines y 4250 and y 4293: 40-45 | was 35/50 (block y 4246-4296) | **block redrawn y 4253-4290: 35/37** |
| Inverter 2's load | strip 67-70 or more (x 14298; the east line lies at the end of the tool's window, at x 14367-14368 by `px.py row 4298 14350 14400 2`); block 41-45 (y 4274, 4316) | was 60/37 (strip x 14300-14360) | **strip redrawn x 14300-14364, its land from y 4220 (review round 4; it was drawn from y 4240): 64/37** |
| Inverter 1's pull-down | W 99-102 (x 14010, 14111), L 23-27 | 94/22 | as drawn |
| Tf | L 24-29 (x 14149, 14176); foot's end line at y 4464-4465 in chip 2 at the five RA copies, 9 px from the strip's north line (y 4473); at the MA copies and in chip 1 the two lines are not separated. At the master the strip under the foot's column is diffusion with no poly over it (x 14160, y 4480-4488: chip 2 blue 92-97, chip 1 green 111-116): no second device | 94/20 | as drawn |

At the master, from single profiles and views (the commands are `tools/px.py` rows and columns; images in
`cache/scratch/ral/`):

- **Inverter 2's pull-down is one diffusion and the whole Z is gate.** The source strip west of the west leg
  (x 14229-14247) is diffusion: tan under the line's metal at y 4342-4362 (`px.py col 14238 4314 4404 2 all`:
  200-203/160-186/135-145, against pink for field there), plain with blue 80-93 in chip 2's metal shot, and it
  joins the VSS box below the Z's corner inside one outline (rounded corner at (14230,4388), `z_inv2.png`, 4.8x,
  four shots). South of the middle leg the 12 px between the poly's edge and the rail lie in the gap between two
  metals; the clean shot's bar there reads like the two certain diffusion strips in the same gap (Tf's drain,
  x 14178-14186, and the drain strip x 14346-14356: red minus green 56-80) and unlike field in it (x 14200-14222:
  16-32) (`textmap.py 14160 4362 14372 4402 2`), and from y 4388 on, under the rail's margin, it is tan with no
  edge line down to the contact. All three legs are channel-bright under metal in the clean shot (239-245 /
  168-175 / 124-128 at (14258,4350), (14295,4362), (14333,4410)); the east leg's foot ends at y 4455 over field.
- **The pass transistor**: the diffusion under the gate runs from y 4434 to y 4502 (`px.py col 14046 4386 4540 3
  all`: channel-bright 220-244 at y 4437-4446 under the rail's margin, edges at 4431-4434 and 4500-4503); the
  poly's top end (y 4422-4428) is on field (211/158/114, not channel-bright) and stops short of node a's wire
  y 4395-4410, which is tan with no poly over it. Its end line lies at about y 4418 and merges with the wire's
  south edge line (one dark band y 4411-4420 in both metal shots at x 14046, against y 4411-4414 at x 14025):
  field between the two is not seen separately; the poly is drawn from y 4419 (review round 4).
- **The hold device**: three poly bands in both metal shots (`px.py col 14245 4436 4518 2 all`, the same at
  x 14275): y 4453-4470 over field, 4478-4491 over the strip, 4498-4505 beyond it. The moat between Tf's box and
  the strip is field (chip 2's stripped shot red minus green 0 at y 4460-4466, 30 on the strip; x 14120).
- **Contacts** (R34 for the RA copies, which are plain translations): `tools/rdp1_rings.py ral_cell ral` and views
  of both metal shots (`c_vss.png`, `c_vcc.png`, `ov_s0_m1.png`). Inverter 2's two rail contacts were drawn 8-9 px
  off their rings and three more 4-6 px; now within about 2 px in chip 1 at the four copies (chip 2's ring test
  wanders under the rails): inverter 2's VSS contact (14276,4415) (was (14282,4422)), its VCC contact
  (14325,4244), an oval 34 x 20 (was (14330,4252), 28 x 26), inverter 1's VCC contact (13983,4244) (was
  (13980,4240)), the hold gate pad's (14219,4423) (was (14223,4422)), Tf's (14121,4427) (was (14118,4423)).

Connections before and after these changes (`ae5c3678` is the branch's start, main as it was):

```
tools/t.sh ral sameconn.py ae5c3678              connections identical
.venv/bin/python tools/sameconn.py ae5c3678      connections identical   (2564 nets, 5418 transistors, 0 errors, 0 warnings)
```

For the MA copies the same tools show the placements a few pixels off (Not done 1): sizes are differences of
edges and do not depend on it.

### The hold device's two joins (2026-11-17 14:14; were `?P` and `?B`)

- **Gate pad to gate block** (`P 14200,4440:14246,4452`): the dark line at y 4447 between
  them in the metal and chip-2 stripped shots is the VSS rail's edge. In the clean shot,
  which has no metal, the columns x 14210, 14225 and 14240 of both group medians pass
  from the pad's colour (about 215/165/113, poly under metal) to the block's (about
  140/80/50, poly in the open) with no edge line: the darkest point at x 14225 is
  128/79/52 (RA) and 133/72/51 (MA), where an edge reads 40-80/30-50/20-35 (columns
  x 14190 and x 14256 beside the pad, same rows). The west outline x 14200 runs unbroken
  from y 4400 to the block's foot in the chip-1 metal shot of both medians (`h1.png`,
  `h3.png`). Nothing else comes near the block, so its gate is the pad: VSS.
- **Strip to output poly** (`B 14315,4472:14347,4500`): a box 14320-14347 x 4474-4500
  with a heavy outline and a light centre, at the west end of the output poly's bend (the
  poly's orange starts at the box's east edge), with the strip entering from the west
  (diffusion colour at x 14298-14304 on the row y 4487). It looks like the cell's three
  other buried contacts in the chip-1 metal shot of both medians and the chip-2 stripped
  shot of the MA median (`h1.png`, `h2.png`, `h3.png`), and was already a heavy-outlined
  patch in the clean shot's single views.

Both were promoted in this pass on that evidence; a reviewer should look at them once
more, because the latch's feedback rests on them and on nothing else.

### What the cell does with `rst_cnt` (AMB-017, reading B: no)

The line y 4346-4362 crosses each cell over, from west to east: the bar's southward poly,
the VSS diffusion, Tf's gate, `ral_n1`'s strip, a field island, inverter 2's source strip,
the Z poly's middle leg (which lies under the metal for 100 px: trap 13), the output strip
and the output poly. Its only connection is the tab to Tf's poly pad (contact
(14157,4318)). No ring anywhere else along it in either metal shot of the five-copy
median at 5x (`ln1.png`, `ln2.png`), no contact patch in the clean shot under it (green
minus red along y 4350-4358 is positive only at two 3 px edge crossings, x 14204 and
x 14362), and the pad's poly leaves only southwards, as Tf's gate. **So the cell only
reads `rst_cnt`.**

### Where `rst_cnt` is driven: every end looked at, none found (2026-11-17 05:08)

The net as now drawn: band H4 (poly y 7200-7225, x 11043-12910), the counters' line
x 12902 (y 7200-16943), the metal from `wl`'s contact (11392,7210) north to the
cross-under, the metal y 4287 and the line through the five cells. Ends and taps
looked at:

| Place | Result |
|---|---|
| H4's west end | ends at x 11043-11055 in a closed outline, with nothing leaving it north or west (four shots at 3.5x and 5x, `cache/scratch/gab/h4c.png`, `cache/scratch/ral/h4w.png`, `h4n.png`); the metal x 11025 beside it is `rc0_n`, no ring. **`wl`'s notes say H4 "runs on west into the bus field": it does not** |
| H4 itself, x 11060-12900 | a colour scan of the clean shot along the band (G minus R, which picks out a contact's green centre) finds only the two known contacts (11392,7210) and (12889,7214), plus three spots at x 12121, 12299, 12467, which are not contacts (4x mosaics in both shots, `h4c1.png`, `h4c2.png`: no ring, only the band crossing under a metal) |
| H4's east end | the contact (12889,7210) onto x 12902; no poly beyond (`h4e.png`) |
| x 12902's bottom | ends free 55 px above `ck_b`'s contact (`mra`'s notes) |
| the north metal's contact candidate (11393,6965) | not a contact: polys crossing under (four shots at 4x, `g2.png`) |
| its corners (11249,5612), (11396,5615) | plain corners (3.4x, `co.png`) |
| the pad (11243,4284) | poly east only (`pd.png`) |
| the line's east end | stops at x 16255 over cell s4's output poly, with no contact, as in the other cells (4.5x, `be2.png`). The first draft ran it to x 16330, onto the wide metal there: corrected |

| the counters' line x 12902, y 7240-16930 | the same colour scan finds only `mra`'s per-row gate contacts of the pass transistors (y 10515, 13161, 15134, 15610, 16088 ..., checked at 4x, `g12m.png`, `g12a.png`) and a spot at y 7299 with no ring in either metal shot (`g7299.png`) |
| its bottom end | free, 30 px above the metal at y 16975 (four shots at 4x, `gbot.png`), as `mra` found |

So no gate output drives `rst_cnt` anywhere along the drawn net, and nothing in the
trace connects it to a supply. H4 and x 12902 are now both ruled out (above), and so is the north branch:
the same colour scan along x 11242 (y 4300-5612), y 5614, x 11396 (y 5614-7200) and
y 4287 (x 11700-13820) finds only the known pads at the ends, plus six spots (x 11242 at
y 4508, 4638, 4726, 5100; x 11396 at y 6352, 6940) which at 3.4x in both shots are polys
crossing under continuous metal, with no ring (`nb1.png`, `nb2.png`).

**So the whole drawn net of `rst_cnt` has no driver.** Two possibilities were left. (a) A
contact where the colour test fails, under a wide metal, for instance where the north branch
passes under the supply metal x 11280-11600. (b) The net is driven inside the RA band
cells. **(b) is now ruled out** (2026-11-17 14:14, "What the cell does with `rst_cnt`"
above): with the cell traced in full, the line's only connection in each cell is the gate
of the pull-down Tf. (a) is what is left, together with (c): the line through the fourteen
MA copies (below, "Not done" 3), which has not been followed and may be the same net.

### Inverter 2, from the median of all nineteen copies (2026-11-17 06:23)

`tools/ral_comp19.py` builds the median of the five RA copies and the fourteen MA copies
(turned back into the master's frame) as composite `ral_c19`. At 4.2x in the clean shot
it shows what single shots and the five-copy composite did not
(`cache/scratch/ral/c19l.png`, `c19r.png`, `c19t.png`; overlay `c19ov.png`):

- load: VCC contact (14330,4252) (ring in the metal shot) onto a land, gate block
  14295-14395 x 4280-4312 tied to the output poly x 14372-14395;
- output node: diffusion under the load and down x 14345-14370; buried contact
  14365-14410 x 4418-4450 onto the output poly;
- pull-down: the L-shaped poly (x 14320-14345 down to y 4452; west along y 4350-4372;
  up x 14255-14280 to y 4320) between the VSS-contacted box 14255-14330 x 4385-4445
  and the drain strip.

Extracted: `ra#_drv_in = NOT ral_n1_s#` (`_u` for RA4) for all five RA
copies (and for the fourteen MA copies in `trace/mal.txt`). The pull-down's size was
re-read on 2026-11-17 14:14 (the whole Z is gate: "Device sizes" above). Three passes at
inverter 1 with this composite did not resolve it; the fourth, with the two groups' medians
kept apart, did ("Inverter 1: how it was read" above).

### Ports

The same ports, one per line, are in `ports.d/ral.txt` (since run 2, 2026-12-23).

| Name | Layer | Where (s0; +434, +868, +1431, +1865 for s1-s4) | Direction | What |
|---|---|---|---|---|
| `vcc` | metal | top rail y 4220-4268 (drawn from x 13960: its west end in s0 is at x 13955) | supply | followed by `bustop` (2026-12-18): fed at x 15164-15216 from the sync row's VCC rail, east into the wide VCC metal |
| `vss` | metal | middle rail y 4397-4446 | supply | followed by `bustop` (2026-12-18): by `r9c`'s rail into `dpad`'s VSS band |
| `rst_cnt` | metal | y 4346-4362, x 13895-16258 | in | the reset's copy for the counters and the RA latches (`eof` run 81; it is also the gate line of the counters' reset transistors, `_m` to vss): drawn back to `wl`'s band H4 (glossary); the two names this line had before are in the glossary's former names |
| `ral_stb` | metal | y 4540-4556, x 13990-15910 (ends on s4's pad) | in | the sixth line of rab's bundle; drawn back 9,000 px to x 8350, where it is `tc1`'s nested metal ns4 (renamed; the old name is in the glossary's former names) |
| `rax_o0` | poly | (14000,4500), from rab | in | s0's input, onto the strip by a buried contact (the same heavy-outlined square in all five copies and both stripped shots, 4x mosaics `bin.png`, `bin2.png`) |
| `rax_o1` ... `rax_o4` | poly | up x 13995 + dx from pads at (14430,4590), (14863,4635), (15425,4675), (15860,4632) to the buried contact on each strip | in | s1-s4's inputs; s2's and s4's pads at the ends of rab's metals (s4's goes on east along y 4722 to x 15862 and north) |
| `ra0_drv_in` | poly | x 14331-14349 at y 4480-4525, joins r9c's poly from the pad (14340,4764) | out | s0's output |
| `ra1_drv_in` | poly | s1's output poly down to a pad (14774,4592) on RA1's line y 4592 | out | |
| `ra2_drv_in` | poly | s2's output poly down to a pad (15208,4805), where r9c's RA2 unit line starts | out | |
| `ra3_drv_in` | poly, metal, poly | s3's output poly to a pad (15771,4593), metal east along y 4590 and south along x 16297, poly to a pad (16297,5108), where r9c's RA3 unit line starts | out | |
| `ra4_drv_in` | poly, metal, poly | s4's output poly to a pad (16205,4640), metal south along x 16207, poly to a pad (16205,5153), where r9c's RA4 unit line starts | out | |
| `ral_a_s#` | diffusion, poly | inside the cell | internal | node a: east of the pass gate, the strip to the hold device, the wire under the VSS rail and the bar (gate of inverter 1's pull-down) |
| `ral_n1_s#` | diffusion, poly | inside the cell | internal | inverter 1's output: north of the bar, Tf's drain, the band above the pad, the Z poly |

### How sure

- Inverter 1, the sizes and the line: the three sections above.
- Rails, line taps, contacts: metal composite and single shots at 2.6-4x; overlay
  `cache/scratch/ral/ov1.png`.
- The input strip: colour profile along y 4486 in both stripped shots
  (`tools/ral_prof.py row 4486 13985 14460 5`): not field from x 14015 to 14315, field
  at 14320-14340, again not field 14345-14390 (the output poly's horizontal piece).
  Down x 14120: diffusion at y 4479-4491, field at 4458-4467 (a field moat between Tf's
  box and the strip; Tf's poly runs on 16 px over it and makes no second device).
- Copies: `cellcheck.py ral_cell --layer acid` (before this pass): s1 0.6 %, s2 4.2 %,
  s3 1.2 % bad blocks; s4 15 %, all of it the strobe line ending at s4's pad and a wide
  rail at the band's east edge, outside the drawn devices.

### Ambiguities

1. The hold device's two joins are drawn firm on the evidence above; they are the only
   support of the latch's feedback and deserve an independent look. That the device is
   depletion-mode (conducting with its gate on VSS) is believed, from `cdp2_lat`, not seen.
2. The west end of the load's poly block (x 14016-14036) is drawn over field: the land's
   outline turns up round it in the clean shot (`top_b.png`), and under the rail it reads
   210/141/100 against 231/156/119 on the channel. If the land runs under it the load is
   wider; no net changes.
3. Two places where diffusion changes shade with no edge line (east end of `ral_n1`
   north of the bar; south of the Z's middle leg) are drawn as one region each.
4. The input buried contact at the strip's west end (`?` in the trace's comment, drawn
   `B`) was not re-read.

## Review

Round 1 (2026-11-17, an independent agent, single copies s0-s3, m4, m9, m12 and both group
medians at 5x+): see below; its findings (notes nits, a diffusion item overhanging Tf's
gate by 2 px) were fixed.

Round 2 (2026-11-17, an independent agent, single copies s3, m7 and m0 at 5-7x): one
finding: the Round 1 fix (diffusion item trimmed to x 14150) had removed the diffusion under
Tf's gate at y 4352-4370, so Tf extracted as 77/20; the photo shows diffusion on both sides
there (gate poly continuous from y 4338 to 4455). Restored to x 14172: Tf 94/20 again in all
19 copies. Everything else re-checked right (load, bar pull-down and its gate wire, pass
gate 68/25, the `ral_n1` band by colour against known diffusion, inverter 2, the hold
device in four layers).

Round 3 (2026-11-17, an independent agent; the Tf fix against an extraction of the previous
commit: only the 19 Tf lines changed, 77/20 to 94/20, same nets; fresh copies s4 and m11 at
5x in four layers, judged without the trace first; the notes' sizes, counts and equations
against the extraction).

Re-read of the force line and the strobe (2026-11-17, an independent agent, every hop at
4.4-6x in both stripped shots and both metal shots), because a force line that is the
counters' transfer line does not fit: the cross-under at x 11150-11720 (three polys, none
steps), the metal y 4287, the hop at (13822-13905, 4285-4350), the metal x 11242 and
x 11396 down to band H4 at (11392,7212), and the strobe's route back to `tc1`'s ns4 with
its three poly hops on y 2768: no swap and no wrong join. The contradiction is therefore
not in these routes: it is in what band H4 / the line x 12902 does (`wl`'s and `mra`'s
reading) or in an undiscovered driver (AMB-017).

### Round 1 details: inverter 1

Independently reviewed on single copies s0-s3, m4, m9, m12 and both group medians at 5x+:
inverter 1 = NOR(node a, `rst_cnt`) confirmed device by device (the bar's gate wire to
node a, its VSS source, the drain and load on one net, both buried contacts on `ral_n1`);
nothing in the cell drives `rst_cnt` (AMB-017 reading B: no); the R14 sizes confirmed
within edge width (inverter 2's load measured about 64/40 against the drawn 60/37); the
hold device's poly join and buried contact read firm in all 19 copies (the latch's
feedback rests on these two); overlays on s0, s1, m4, m12; extraction against the
previous cell: only the cell's own devices changed, nets fell by exactly 19.

Round 3: no findings.

### Round 4 (2026-12-23, run 2: the R14 and R34 re-read; full review of a batch of five pieces)

One fresh reviewer (Fable 5.2), at commit `e1d3216a`, images in `cache/scratch/ral/review-4/`. Pieces: A inverter
2's pull-down, B the pass transistor, C the hold device and Tf's foot, D the two loads, E the five moved contacts.
Told to suspect: the band between the Z's middle leg and the rail (a 33 px gap between two metals) and the narrow
source strip's join to the VSS box; the pass gate's top end under the rail; Tf's foot 9 px from the strip; inverter
1's block edges under the rail and beside the tie box; inverter 2's land read from colour; rings under rails; the
per-copy numbers coming from a tool.

What it checked (4x and more in the metal shots, the clean shot and chip 2's stripped shot; 1 px profiles per
copy; overlays of s0-s4; both `sameconn.py` runs; `opendiff.py`): A: no edge line at y 4384 and y 4388 from x 14230
to x 14314 in either metal shot at all five copies, none in the clean shot from y 4376 to y 4400, tan under the
rail's margin, field controls olive between two lines: band and strip are one diffusion. B: the diffusion's edge
under the gate at y 4432-4433 at all copies. C: Tf's foot ends at about y 4464, the strip's rows under its column
as at two controls in three shots, no box; strip edges 4474 and 4496, foot 4508-4510, three bands, all copies. D:
inverter 1's block edges at y 4250 and y 4292-4293, the tie box still adjoining the block; inverter 2's strip edges
x 14298 and x 14367. E: all five contacts on their rings in both metal shots, pits or a hole in the clean shot.
Nothing undrawn in the gap between s2 and s3 or east of s4.

Findings, both geometry only, both confirmed here with 1 px profiles and fixed:

1. Inverter 2's land began at y 4228 in the trace; its north edge is at y 4218-4220 (`px.py col 14335 4212 4232 2
   acid1b,metal1 --r 0`: dark to 4220, tan by 4226, the same as inverter 1's land at x 14000; field at x 14290 and
   x 14380 is pink from y 4216 with no line). Now `D 14300,4220:14364,4340`. No size and no contact depends on it.
2. The pass gate's top end is at about y 4418, drawn 4421 (`px.py col 14046 4406 4424 1 metal,metal1 --r 0`
   against the same at x 14025). Now drawn from y 4419; 9 px short of node a's wire as drawn.

Connections before and after these two fixes:

```
tools/t.sh ral sameconn.py e1d3216a              connections identical
.venv/bin/python tools/sameconn.py e1d3216a      connections identical
```

Not checked by the reviewer: the fourteen turned copies in `trace/mal.txt` beyond the tool's table (Not done 5);
under both rails chip 2's stripped shot is fringes only, so the rail-covered parts of B, D and E rest on the clean
shot and the two metal shots.

Round 4 (at e1d3216a): no findings that change a connection.

## History: earlier passes (superseded by the Status above where they differ)

## First survey

Serial work, 2026-11-16. Survey only. Views in
`cache/scratch/rax/`: `ral1.png`, `ral2.png` (the band at 1.55x), `ralA.png`, `ralM.png`,
`ralC.png` (the master cell at 2.8x in the clean, metal and chip-2 stripped shots),
`ralq1.png` ... `ralq4.png` (its four quadrants at 3.6x), `ram1.png` ... `ram3.png`.

## What it is

A band of five copies of one cell, about 430 x 260 px. `tools/findcell.py` with the cell
at x 14020-14450, y 4265-4525 as master (clean shot):

| Copy | dx | Score |
|---|---|---|
| master | 0 | 1 |
| 2 | 434 | 0.93 |
| 3 | 868 | 0.89 |
| 4 | 1431 | 0.94 |
| 5 | 1865 | 0.84 |

and **fifteen more hits elsewhere, turned 90 degrees** (scores 0.78-0.82): fourteen in
the left array's untraced left column at x 2660 (y 8155, 8761, 9368, 9976, 10627, 11234,
12036, 12730, 13382, 15506, 16201, 17275, 17925, 18576; some mirrored), which is where
the `maN_drv_in` lines start, and one at (8449,5562), in the untraced corner below the
central datapath's top block. So this cell is the common stage in front of every memory
address and row address output: nineteen or twenty copies. Trace it once, check each
copy's ports.

## Ports of the master, as far as read

- **Rails**: a wide metal along the top (y up to 4270), a wide metal y 4395-4442 with
  contacts to two diffusion boxes (pits at (14117,4423) and (14262,4422)) and to a poly
  pad (14210,4420). Pull-down gates cross the diffusion beside both boxes, so the
  middle rail is taken to be VSS and the top one VCC (not followed to a labelled rail).
- **A thin metal along y 4350** through all five cells, with a tap up to a poly pad at
  (14156,4318) in each. Its poly (x 14148-14170) comes down across the diffusion under
  the middle rail, between the contact box at x 14100-14145 and a node at
  x 14172-14192: a pull-down gated by this line. Where the line comes from: not followed.
- **The sixth line of the row address bundle** (`notes/blocks/rab.md`): metal along
  y 4548 under the band, with a pad per cell ((14040,4548) for the master) and a poly up
  x 14035-14055 to y 4420. On the way it crosses a horizontal diffusion band
  (y 4478-4500): read as a pass transistor. So this line is the cell's strobe; the same
  cell in the left column sits beside the `ck_out` trunk, whose taps come every 608 px.
- **The poly pad on the middle rail** (14210,4420) goes down to two wide poly bars
  (x 14200-14292, y 4452-4472 and 4478-4502) over the diffusion bands there: the shape of
  the long weak device with its gate on VSS that the register latches use (`hold`).
- **Output**: an S-shaped poly, vertical at x 14372-14395 from y 4320 through the middle
  rail to y 4500, west to x 14345, south along x 14340-14362 to the pad (14340,4764),
  whence metal to the RA0 driver's poly at (15305,4762).
- **Input**: not placed. `rax_o0`'s poly arrives along y 4500 at x 14000 and `rax_o1`'s
  comes up x 14430 from the pad (14430,4590), i.e. at the left edge of the next cell.

A pass transistor on a strobe, two inverters and a weak feedback device is the static
latch of the register rows (`cdp2_lat`), so the working guess is: **each RA and MA
output is latched, transparent on the line y 4548 (RA) or `ck_out`'s trunk (MA)**, and
can be forced by the line y 4350. A guess until the cell is traced.

## Left after the first survey (2026-11-16; superseded)

The cell itself, device by device (start from the chip-2 stripped shot: most of the cell
has no metal over it); the two rails and the lines y 4350 and y 4548 to their sources;
the other four copies' inputs and outputs; the fifteen copies elsewhere.

## 2026-11-16 23:07  Second look (contributor session): readings before drawing

Median composite of the five RA copies: `composite.py ral_c 13990,4240:14460,4600
--offsets "0,0 434,0 868,0 1431,0 1865,0"`. In this band the chip-2 stripped shot (`acid`)
of the composite is the clearest view of poly; `classmap.py --comp ral_c --open` helps
with open diffusion. At 4x the composite is too blurred for junctions: use single shots
there.

Read (one or two views each; to be confirmed by overlay before drawing):

| Feature | Where | Reading |
|---|---|---|
| Top rail | metal y 4220-4270, whole band | joins a wide vertical metal at x 14950-15100 going north (survey at 0.4x). Load-shaped poly blocks hang below it (e.g. 14300-14360 x 4275-4305 over a diffusion strip): taken as VCC |
| Middle rail | metal y 4395-4447, whole band | contacts to diffusion at (14117,4423) and (14265,4415), and a contact to the poly pad 14200-14246 x 4398-4446 (green centre in the clean shot) at about (14222,4422): taken as VSS |
| Line y 4350 | metal y 4343-4359 | metal tab up to the poly pad 14142-14176 x 4303-4346, contact (14157,4318) |
| Pull-down Tf | poly x 14150-14170, y 4346-4466, over diffusion 14102-14196 x 4378-4448 | source on the VSS contact (14117,4423); drain the strip x 14172-14196. Gate = line y 4350. The poly runs on 20 px below the diffusion box (to y 4466) over a strip y 4450-4470: possibly a second device, not settled |
| L-shaped poly | 14245-14345 x 4325-4370, then down x 14325-14345 to y 4448 | crosses the diffusion box 14252-14365 x 4378-4448 (contact at about (14265,4415)) as a pull-down gate; drain x 14348-14365 |
| Output poly | vertical x 14375-14395, y 4300-4500 | as in the first survey |
| Two poly bars | 14200-14290 x 4455-4473 and 4480-4500, inside an outlined box 14195-14300 x 4450-4505 | joined to the VSS pad above? Not settled (the dark line at y 4447-4452 is not resolved at any zoom tried) |
| Strobe pass device | poly x 14028-14053, y 4440-4535, contact pad 14025-14058 x 4530-4562 on the metal y 4548 | crosses a horizontal strip y 4478-4500 (seen in both stripped shots) |

Open: whether the drain of Tf joins the VSS-poly pad side (x 14196/14200), how node a
reaches the gates, and where the diffusion strips y 4450-4470 and y 4478-4500 end on the
right (one turns up at x 14390-14420).

## Corrections (coordinator, from the handoffs of `tl1` runs 6-8, 2026-11-29)

- Not done 3 ("the line is not drawn and its ends are not looked at. If it joins `rst_cnt` ..."): drawn by `tl1`
  runs 6-8. It is not one straight metal and does not join `rst_cnt`: a thin metal x 2690-2705 from a pad
  (2697,7780) (fed by a poly row y 7770-7790 from `tl1_w5978`'s metal x 2327) past the force pads of MA0-MA8 to a
  pad (2697,13852), a detour west round the cells between MA8 and MA9 (poly row y 13852, thin metal x 2279-2292,
  poly row y 14785), and a second thin metal from (2697,14785) past MA9's pad onto `bl0`'s pad (2700,15999) and on
  past MA10-MA13 to its end (2699,18731), a stub over MA13's output poly read as no contact (AMB-070). Its driver
  is `rst_ma` = NOT `rst_n`: `ral_n1_m#` = NOR(`rst_ma`, `ral_a_m#`) for all fourteen copies (firm), so the
  reset forces every MA output stage. The poly lying lengthwise under the line in each copy is the middle leg of
  inverter 2's Z-shaped gate (`ral_n1_m#`), not node a's column (`tl1` run 8, from the placement).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- "Left open: where `rst_cnt` and `ral_stb` come from", Not done item 4 ("`ral_stb`'s source"): **`ral_stb`'s driver is
  found** (`eof` run 78, pieces `u7900`, `stb`): `ral_stb` = NOR(`lc1_w7733`, `clk_w`) (firm), a wide NOR in the west
  half of the left-centre strip's cluster E (x 5605-5895, y 7790-8065), its output drawn north to `tl6`'s port
  (5755,6350). `lc1_w7733` is the output of latch B (data `eof_w16213` = NOT `rst_lat`, the latched R0 match outside
  reset, marked; enable NOT `ck_out`); `clk_w` is the CLK pin through two inverters (`eof` run 80), so the strobe
  can be high only while CLK is low. From the equations, not simulated. `rst_cnt`'s driver: `eof` run 81, under way.

## Corrections (coordinator, from the handoff of `eof` run 81, 2026-11-30)

- "Where `rst_cnt` is driven: every end looked at, none found", "So the whole drawn net of `rst_cnt` has no driver",
  Not done 1, and the correction above ("`rst_cnt`'s driver: `eof` run 81, under way"): **the driver is found.** The
  net as drawn then ended at `wl`'s band H4; it runs on west (`busl` run 19) through channel 2 and the left bus
  field to the end pad (6146,6847), and from there (`eof` run 81, piece `gab`; review round 96, no findings) to the
  output of gate 9 of the left-centre gate column: `rst_cnt` = NOT `lc1_w7990`, `lc1_w7990` = NOT `rst_c` (firm):
  the reset buffered, high while the RES and LPSTB pins are both low. Neither possibility (a) nor (b) of that
  section: the driver lay beyond the net as it was drawn. AMB-017 is resolved.
- "This does not sit easily with the name ... or it is low in normal operation": it is low in normal operation, and
  it is not a per-character transfer line. Outside reset `ra#_drv_in` = `ral_a_s#`, so the outputs and R9's
  comparator see what the latches took while `ral_stb` was last high; in reset all five `ra#_drv_in` are forced high
  (from the equations, not simulated; `notes/blocks/eof.md`, "Run 81").

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "Top rail VCC, middle rail VSS: by device orientation, not followed to a labelled rail" and Not done, "the two rails ... to their sources": followed (`bustop`, 2026-12-18). The top rail
  takes the sync row's VCC rail by a feed at x 15164-15216 and runs east into the wide VCC metal x 17893-18195; the middle rail runs by `r9c`'s
  rail into `dpad`'s VSS band. Both are continuous across the gap between s2 and s3; the middle rail's west end is at x 13960.

## Corrections (coordinator, from the handoffs of 2026-12-22)

- "Supply rails, one piece per cell": since 2026-12-22 the rail pieces are not in the cell (`mal` run 3). They stand after the instances in `trace/ral.txt`, one pair per
  RA copy, geometry unchanged; `mal` draws its own two rails. As part of the cell, copy m13's VCC piece ran 60 px past the rail's end (R93).

## Corrections (coordinator, from the handoffs of 2026-12-23)

- Geometry, not changed (`rab` run 2): `ra0_drv_in`'s poly column under `rab`'s four east legs is drawn x 14331-14349; its edge lines under the
  metals lie at x 14336 and x 14360 (`tools/rab_run.py h 4636 13750 14850 --min 5`). The same in `trace/r9c.txt`.
- The end polys of bits 0 and 1 enter the input boxes (13988-14016, 4480-4510) and (14422-14450, 4480-4510): "consistent with entry, no more" for
  `rab`'s reviewer (one dark band, trap 46). The five boxes are on the list of R81.

## Corrections (coordinator, from the handoffs of 2026-12-24)

- Geometry, not changed (`wl` run 3): `rst_cnt`'s metal into the pad (11392,7210) is drawn x 11390-11402 (`x11396 ... w=12`); its body lies
  between edge lines at x 11384 and 11406 (`trace/wl.txt` draws it x 11383-11405).

## Corrections (coordinator, from the handoff of `r9c` run 3, 2026-12-27)

- Geometry, not changed: `P 14331,4480:14349,4525` lies 8-10 px west of the poly's body (x 14342-14358). `r9c`'s end of the join is now at `P 14348,4520`; the two still overlap.
- Comment in `trace/ral.txt` at RA3's pad: `r9c`'s "west end (16290,5109) not looked at" is out of date: run 3 looked, and it is an end pad, one metal east (`r9c`'s), one poly north (`ral`'s).
