# r9m: where R9's match goes (drawn; it is the input of `rcs_mu`'s inverter)

## Status

Wiring only, 0 transistors, all drawn and joined at both ends (runs 1-3). Four wires: `ra_eq_r9` (R9's match, `cdp1`'s
row y 4459 to `tla`'s contact (4148,3335)), `tc2_o5175` (bundle line 3, `tl6`'s pad (5845,5043) to `tla`'s track P),
`sl_eq_r5_n` (`tc2`'s poly at (8192,4676) to the corner (5175,2550), where `eof` carries it on) and the piece of `c4l3`
east of `cdp1` (to `amr`'s poly at (12782,5550)). `ports.d/r9m.txt`: 8 ports, all joined, no open end
(`tools/openports.py --prefix r9m`). No `?` item. Re-reads done on this file: R19 (run 2, 2026-12-24: no undrawn open
diffusion in x 4100-8340, y 2550-4540) and R13 (run 3, 2026-12-26: all ten poly stretches read at 4x or more in both
stripped shots and by cuts; **every hop is as drawn**, the three rows of the knot x 5075-5180 each step one track as
corrected on 2026-11-17, no other row steps). No geometry changed in runs 2 and 3.

## Run 1 (2026-11-16/17): the record

Serial work, 2026-11-16. No trace file. Views in `cache/scratch/rax/`: `eq1.png` ...
`eq9.png`. Every metal stretch from `tools/follow.py`.

## CORRECTION (2026-11-17 07:11): R9's match drives `rcs_mu`'s inverter; read this first

An independent review (Fable, 4-5x in both stripped shots; its images are in the reviewer
worktree under `cache/scratch/rv_r9m/`, `hop4.png`, `hop5.png`, `hop6.png`, re-checked
here by overlay, `fixhop.png`) found that the two poly hops under the metals
x 5078-5127 (between pads 4867/4912 and 5358/5400/5405) **do not run straight**: each
poly steps down one track going east. The trace was redrawn accordingly:

- R9's match (pad (5358,2641)) runs west, steps up at x 5120-5135, and arrives at pad
  (4867,2596), i.e. the metal that ends on the contact (4148,3335). So **the step logic's input
  there (then under a place name) is R9's match**, now one name, `ra_eq_r9`, and `rcs_mu = NOT ra_eq_r9`: the step
  logic's first term is "scan line equals R9 (as compared at the RA pins), and not
  `rcs_mv`". Firm geometry (no `?` on the path).
- Pad (4912,2641), with the metal down x 4194, the stub and track P's lower piece, belongs
  to the poly that steps down to a pad (5405,2681) and the metal along y 2685 to x 5848
  and south to (5845,5045): "bundle line 3", named `tc2_o5175`. Track P's split (AMB-013)
  stands, confirmed by the review's measurements, but the two pieces carry the opposite
  nets to what the earlier text below says.
- Pad (5400,2596) does not join line 1's west part: its poly turns north at x 5175 and
  ends near y 2545 (not followed). The metal from it (y 2599, x 6022, the crossing field,
  pad (7855,4676)) is named `sl_eq_r5_n`. At `cdp1`'s west edge every row steps down one
  track (nested L's at x 8215-8345, `cache/scratch/bust/stair2.png`), so this row does
  **not** become `c4l3`: it turns south near x 8190. `c4l3` (the line from
  `amr` c3, east of `cdp1`) is fed instead by the west row y 4635.
- So: **`amr` c3's outer output is not `ra_eq_r9`**; that statement below is withdrawn,
  as is "the bundle's first line ... followed back 9,000 px".

A second, focused review (same day) confirmed both corrected hops and the staircase at
5.5x / 4.5x in both stripped shots, and found nothing else between the two legs. Not
drawn yet: the poly from pad (5400,2596) does not end at y 2550; it turns west along
y 2550 under the same metals to a pad with a contact at about (4905,2550). The
staircase's vertical legs are at about x 8360, 8318, 8275, 8232 (drawn 8337, 8297, 8262,
8230; no connection changes).

The sections below are kept as the record of how the earlier reading was made; where
they disagree with this one, this one holds.

## Route of `ra_eq_r9`, from the comparator west

| Stretch | Layer | Ends |
|---|---|---|
| from `cdp1`'s edge (8340,4459) west | poly | pad (7815,4460) |
| west along y 4462, south at x 7450, west along y 4527 (the top one of six bus metals that cross above the row address selector) | metal | pad (6920,4525) |
| west under three rails | poly | pad (6445,4520) |
| west over a field of eight vertical polys (x 6050-6400, no pads seen), north along x 5974 from y 4528 to y 2642, west along y 2640 | metal | pad (5358,2640) |
| west under the metals of `res_b` (x 5275) and `lpstb_b` (x 5335) | poly | pad at about (4912,2640) |
| west, shifting up 42 px on a diagonal at x 4580-4660, to x 4192 at y 2598, south along x 4192 | metal | y 3385, with a stub west to x 4168 |

It is the second of four parallel lines over the last 1,200 px. The other three, by
their west ends: the first (y 2598 at x 4760) shifts to y 2555, turns south at x 4148 and
ends on the contact (4148,3335) of `ra_eq_r9`; the third ends on a pad (4270,2640) with
a poly west; the fourth on a pad (4232,2683) with a poly west. `rcs_e3`'s pad (4270,2725)
is the next position down; its metal goes east to x 4496 and south to y 3813 (followed,
not drawn), so `rcs_e3` is not one of the four.

## Where it ends

In the middle cluster of the row counter's step logic (`trace/tla.txt`), beside the
contact of `ra_eq_r9`, the input of the inverter that makes `rcs_mu`:

    rcs_mu  = NOT ra_eq_r9
    rcs_in1 = NOR(rcs_mu, rcs_mv)     = ra_eq_r9 AND NOT rcs_mv
    row counter step = rcs_in1 OR (NOT rcs_e4 AND NOT (rcs_e3 AND rcs_a2))

Whether the match line is on `ra_eq_r9` is AMB-013. If it is, the first term of the
row counter's step is "scan line equals R9 (as compared at the pins), and not
`rcs_mv`", which is what one expects of it; but that is the reason to be careful, not
evidence.

## Drawn (2026-11-17 04:33, contributor session)

`trace/r9m.txt`: the whole route above, from `cdp1`'s poly end (x 8340) to the stub at
the foot of x 4194, as one net `ra_eq_r9`. Every metal stretch re-run through
`tools/follow.py` (both chips' metal shots); the diagonal at x 4626-4668 placed by
sampling the follower with `--max` (it is at (4670,2639) after 180 px, (4660,2633) after
190, (4620,2598) after 230). Checked by overlay in `metal` and the stripped shots at
1-1.25x along the whole route and at 4x at the corner (4194,2599)
(`cache/scratch/r9m/pv1.png`, `pv2.png`, `pv3.png`, `cor.png`).

The follower's two contact candidates on the route are not contacts (four shots at 4x,
`cc1.png`, `cc2.png`): (7379,4527) and (5973,3398) are dark specks in the clean shot only,
with no ring in either metal shot. So the line has no taps between the comparator and
the step logic.

Extraction: no new transistors (the three poly hops cross no diffusion), no name clash;
`ra_eq_r9` is one net from the comparator's load to (4170,3376). The stub's last 12 px
to the metal x 4148 (`ra_eq_r9`) are **not drawn** (AMB-013 unchanged).

## The bundle's first line, followed back towards its driver (2026-11-17 04:41)

Drawn in `trace/r9m.txt` as one net with `ra_eq_r9` (the inverter input at the contact
(4148,3335) in `tla`), and with `c4l3` (alias), as far as the edge of an untraced
logic block. Route, from the step logic outwards:

| Stretch | Layer | Ends | How |
|---|---|---|---|
| north along x 4149 from the contact to y 2555, east, diagonal (4651,2555)-(4692,2597), east along y 2598 | metal | pad (4867,2596) | follow.py; diagonal sampled with `--max` |
| east under `res_b` / `lpstb_b` | poly | pad (5400,2596) | 1.8x view, both stripped shots |
| east along y 2599 to x 6022 (48 px east of R9's line), south to y 4442, east | metal | pad (6059,4440) | follow.py; 2.2x view |
| south along x 6058: one of the eight vertical polys R9's line crosses | poly | pad (6058,4742) | 2.2x, three shots (`l1h.png`) |
| the bus metal y 4742, east | metal | pad (6490,4740) | follow.py; 3.5x (`l1i.png`) |
| east along y 4740 under the rail x 6505-6560 and the crossing field | poly | pad (6965,4738) | 2.4x and 3x (`l1j.png`, `l1l.png`) |
| east along y 4744, north at x 7657 to y 4673, east | metal | pad (7855,4676) | follow.py; 2.8x (`l1m.png`) |
| east along y 4676: through `cdp1` as its through line `c4l3` (x 8340-10850, drawn there), on through the bus field, a diagonal (11465,4676)-(11530,4737) under the wide supply metal | poly | pad (11650,4740) | 0.95x strip, 2.9x at the diagonal (`l1o.png`, `l1q.png`) |
| east along y 4742 | metal | pad (12780,4738) | follow.py; 2.6x (`l1r.png`) |
| south along x 12782 under the wide supply metal y 5200-5550 | poly | a pad at about (12786,5570) | 0.48x only: drawn to y 5550 |

Contact candidates the follower reported on these stretches: (7178,4744) is `tc1`'s
diagonal poly passing under unbroken metal (four shots at 4x, `cc3.png`); the others lie
on the end pads. Extraction: no new transistors, 0 errors; the net gates only the
inverter that makes `rcs_mu`.

**Where it comes from**: a pad at about (12786,5570) into the logic block x 12600-12900,
y 5600-6400, between the counters and the upper right datapath, which no package covers
yet. So AMB-013's test ("if the first line is a second comparator's match, reading A is
the design") is one block away: the next step is that block, starting at the pad.

### A further observation on AMB-013 (not adopted, not drawn)

`tools/follow.py` going north from (4148,3450) turns **east** at y 3378 onto R9's stub
instead of reaching the contact (4148,3335); going south from y 3300 it ends at y 3338.
At 5x in four shots (`amb.png`): the contact's ring ends at about y 3345, and chip 1's
metal shot shows a dark band at y 3345-3360 across the track before bright metal resumes
at y 3362; chip 2's shows some speckle in the band.

**Measured (2026-11-17 04:42, `tools/r9m_bright.py` and the follower's own metal test, red > 177 and
green > 128, in both metal shots):**

| Where | Result | Reference |
|---|---|---|
| along x 4144-4154, y 3336-3376 (contact to lower piece) | **no pixel passes as metal in either shot from y 3341 to y 3371** (30 px); the brighter patch at y 3354-3362 is red 117-142 (max 162) in chip 2 and 104-131 in chip 1, the bare-ground range | R9's line over the poly x 6058 (y 4528): two dips about 5 px wide to 40-50, back to 150+ between; contact (6965,4740) into continuing metal: dips of 3-6 px |
| along y 3378, x 4140-4198 (R9's stub to the x 4148 metal) | metal 4144-4160 and from 4168 on in both shots; **5-6 px** without metal at x 4162-4166 (darkest 76-87) | the same 3-6 px dips; separate metal lines here are 20 px or more apart |

So the 30 px at y 3341-3371 is a break between two metal pieces, and the 5-6 px at
x 4162-4166 is the poly stem's edge (x 4166) printing through continuous metal.
**This supports reading C**: R9's match comes down x 4194, along the stub and onto the
lower piece of track P (x 4148, y 3372-3596, bottom end not looked at); the inverter that
makes `rcs_mu` has its input on the upper piece, which is the bundle's first line
(drawn above, followed to x 12782). Then `rcs_mu` = NOT (first line), and R9's match goes
on south: the lower piece ends on a contact at about (4148,3588) (ring in the metal shot,
pale centre on a poly pad in the clean shot, 4.5x, `pb.png`), whose poly runs **west**
along y about 3583 (salmon at x 4010-4140 in the clean shot, 2.2x, `pc.png`) into the
middle cluster's gate column, not traced. That gate is where R9's match is used, under
reading C.

**Applied as a separate commit** ("tla/r9m: reading C of AMB-013"), which also edits
`trace/tla.txt`: track P split into y 3320-3341 (the contact, label `ra_eq_r9` moved up)
and y 3371-3596, and R9's stub drawn onto the lower piece. Only the one contact (3335)
was on that metal, so nothing else changes. Extraction: `rcs_mu`'s inverter is gated by
the step logic's input (taken then for the bundle line from `amr` c3), and R9's match now runs on
down track P. Its lower end (contact (4148,3588)) has a poly west along y 3578-3598 to
x about 3995, where it turns south into the middle cluster's gate column (3.2x,
`cache/scratch/r9m/r9g.png`): the gate that uses R9's match is there, not traced. Between R9's stub and the x 4148
metal at y 3365-3390 there is a dark line only 4-12 px wide (at x about 4163, where
`tla`'s poly stem has its right edge, x 4166), narrower than the spacing between
separate metal lines elsewhere.

So a third reading exists. **Reading C**: the stub joins the x 4148 metal (the dark line
is the poly stem's edge printing through), but that metal is two pieces, broken at
y 3345-3360: the upper piece (the first line) ends on the contact and drives
`ra_eq_r9`, and the lower piece (y 3362-3596) carries R9's match on south. If so,
`trace/tla.txt`'s `M 4148,3320 y3596` joins two nets. A brightness profile along
x 4148 from y 3330 to 3370 in both metal shots, against a known crossing of poly under
unbroken metal, would decide the break.

## The bundle's lines 3 and 4, followed east from the step logic (observed, not drawn)

- **Line 3** (pad (4270,2640) in the middle cluster): metal east along y 2642 to a pad
  (4866,2681); beyond the `res_b`/`lpstb_b` metals a metal from x 5440 runs east along
  y 2685 to x 5848 and **south along x 5842 to a pad (5845,5045)** (tools/follow.py). The
  hop under the two metals is assumed from lines 1 and 2, not seen. Directly below, at
  (5845,5575), is the top pad of `bw`'s metal x 5841, which is `rc_stepreq_n` (the row
  counter's step request, made in the step logic). In the chip-2 stripped shot there is
  no poly between the two pads (1.6x, `cache/scratch/bust/sr.png`), so they are not shown
  to be one net. If they were, line 3 would be the step logic's output on its way to
  `wl`, not an input.
- **Line 4** (pad (4232,2683)): metal east along y 2685, then down to y 2728, to x 4868
  (pad, sampled with --max). The metal beyond the hop was not found from x 5420-5520 at
  y 2727.
- From the bus side (`notes/blocks/bust.md`): `amr`'s outer outputs c1 and c2 run west on
  `c4l1` and `c4l2`, along the bus metals above the row address selector to
  x 6913-6921. Whether those are lines 3 and 4 is not established; given line 3's route
  south at x 5842, probably not.

## Not done

Nothing of this package, and no re-read is left open for this file's hops (R13 done in run 3; R19 in run 2). What the
first run left is drawn by others since (checked 2026-12-24 in the full extraction's geometry): the pads (4270,2640)
and (4232,2683) and their rows west are `tl4`'s and `tl3`'s, `rcs_e3`'s metal beyond (4494,3813) is `tl4`'s, R9's match
south of y 3596 is `tl3`'s and `tla`'s, the line's source is `cdp1`'s comparator, and `c4l3`'s south end lies on `amr`'s
poly. Geometry only, still as drawn: the metals on U3 (x 5842) and U7 (x 6014-6015) lie about 6 px off their photo
centre lines at y 3120-4320 (`tl6` run 2; same ends).

R13 elsewhere (not this package's): next in the item's list is `bust` (its rows west of x 8345; run 3 looked at
`cdp1`'s west fan x 8215-8345 only as far as this file's two rows, y 4459 and y 4676), then `r9c`'s routes west of
x 17100. R19 elsewhere: the method of run 2 (`tools/r9m_r19.py`, `tools/r9m_slivers.py`, `tools/r9m_sens.py`) has
covered x 4100-8340, y 2550-4540 with every trace file loaded, so the parts of `tl4`, `tl5`, `tl6`, `tla`, `tl3` and
`cdp1` (to x 8340) inside that rectangle need no second pass; the `tl` strips outside it (x 2100-4100, and y
4540-6350), `cdp1` east of x 8340 and the bottom rows are left.

## Note (coordinator, from the handoffs of 2026-11-17/18)

`sl_eq_r5_n`'s east end is drawn by `tc2` (not an open end). the wire `r9m` called l3 has a driver: `tc2_o5175`, joined
by `tl6` (join 10, contact (5845,5043)).

## Correction from `tl3` (coordinator, from the handoffs of 2026-11-18, second batch)

- "The lower piece ends on a contact at about (4148,3588), whose poly runs west along y about 3583 into
  the middle cluster's gate column, not traced": traced by `tl3` run 7: the pad (4148,3592) gates
  `tl3_e3550` = NOR(`rcs_mu`, `tc2_o5175`) and `tl3_e3712` = NOT `tc2_o5175`; both rest on this block's
  stub join at y 3376 (AMB-035).
- What R9's match does in the step logic: "`rcs_mu` = NOT R9's match" stands; "term 1 = R9's match AND
  NOT `rcs_mv`" does not. R9's match is an input of `rcs_mn3852`, and reaches the step request by
  `tl3_e3550` and `rcs_e4` (marked: AMB-013, AMB-032).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `sl_eq_r5_n` has a driver: NOT `sl_eq_r5` (`eof`). "Pad (5400,2596) ... its poly turns north at x 5175
  and ends near y 2545 (not followed)": it turns west there and is `tl4`'s row of the pad (4908,2551)
  (bus line 1), which `eof` joins on west through `tl3`'s strip to `sl_eq_r5_n` and north into `tlb`.

## Corrections (coordinator, from the handoff of `tl6` run 2, 2026-11-29)

- Geometry only, `trace/r9m.txt` not edited (same ends): the metals on U3 (x 5842) and U7 (x 6014-6015) lie with the
  photo's centre line outside the drawn 12 px item at several heights (y 3120-4320; `tools/busl_mdrawn.py h`), so
  they are drawn about 6 px off (`tl6` run 2, Tom Seddon).

## Run 2 (2026-12-24 20:39 -0600): Re-read item R19 over the region, x 4100-8340, y 2550-4540

The item: an open area read as field from the clean shot's green, or from a class map, may be a large open
diffusion (tracing guide, trap 21). This package's own notes read nothing that way (it is wiring), so the re-read is
the item's scan of the package's region, **with every trace file loaded** (the region is mostly other packages':
`tl3`-`tl6`, `tla`, `tcw`, `tc1`, `fld`, `cdp1`'s west edge). No geometry of any file was changed.

**Method.** Two tools propose, views and profiles decide:

- `tools/opendiff.py 4100 2550 8340 4540` (the clean shot green and chip 2's stripped shot red over green by 8 or
  more): 117 groups, 17 of them drawn as diffusion (all 100 %), 100 not.
- `tools/wl_open.py` in four tiles of 1,060 px (the two chip-2 shots; its list `D-not-drawn`): 157 groups. The item's
  status says `opendiff.py` does not see open diffusion in the top-left logic; this tool is the chip-2 reading it
  asks for there.
- `tools/r9m_r19.py 4100 2550 8340 4540 --sheets DIR` joins the two lists: 259 groups (two of `opendiff.py`'s 100
  are dropped as half drawn or more), 53 of them at least 13 px on both sides, in 37 clusters, each rendered at 2x in
  chip 2's metal shot, chip 2's stripped shot and the clean shot with every trace outlined.
- `tools/r9m_slivers.py 4100 2550 8340 4540`: the other 206 (under 13 px on one side): 167 lie within 15 px of a
  drawn metal (that metal's ghost or the gap between two metals: traps 3 and 40), 39 do not.

**Controls** (the item's precaution: the scan must list a known open drain).
`opendiff.py` lists `tc1`'s driver drains in this region at 100 % drawn (x 7489-7538, y 3395-3483, 2,358 px2;
x 7373-7408, y 3512-3617; x 7491-7539, y 3663-3738). For the chip-2 rule, `tools/r9m_sens.py` on the four tiles
(x 4100, 5160, 6220, 7280; each 1,060 px wide, y 2550-4540): of the drawn open diffusion, 58 %, 39 %, 67 % and 69 % of
the pixels class as diffusion, and of its 104 open pieces of 150 px2 or more, 89 hold a group of 80 px2 or more that
`D-not-drawn` would have listed had the piece not been drawn (26 of 29, 3 of 4, 31 of 38, 29 of 33). The 15 that
would have been missed are bands 8-13 px high between gate rows, or strips 12 px wide: narrower than the tool
classes (its Limits), and never a unit by themselves. So an undrawn open diffusion of 14 px or more on both sides
would be on the list with about that probability per piece, and an undrawn unit has several pieces.

**Result: nothing undrawn. Every group is one of these** (cluster numbers are `r9m_r19.py`'s; the views are
`cache/scratch/r9m/sheet01.png` to `sheet13.png`, three clusters each, and `a1.png`, `c6b.png`, `c14.png`,
`c21.png`, `s1.png`):

| Kind | Clusters (place) | What the photos show |
|---|---|---|
| Rim of a pad, or the gap between two poly rows of a bundle, 14-20 px high | 1-5, 7-13, 27, 31, 33, 35, 37 and the `opendiff.py` halves of 17 and 34 (the bundles at y 2550-2850, x 4200-5430 and x 7640-7920; pads at (7314,3057), (4423,3140), (6317,3728), (4502,3832), (4222,3876), (8215,4353), (5674,4421), (7862,4444), (5929,4463), (6471,4508), (7861,4532)) | green in the clean shot with a dark outline on both sides and the poly's salmon directly beyond; in both chip-2 shots a dark band or the pad's ring. An island between two poly rows that passes under neither; no contact |
| Plain pocket of field between metals | 6, 15-20, 22, 23, 25, 26, 28, 29, 32 and the `wl_open.py` half of 34 (x 4100-4660, y 3960-4540: eleven groups, the largest 4212-4244 x 4273-4357; (6238-6370, 2734-2771); (5795,4099); (6436,4107); (6455,4226); (8099,4154); (8278,4186); (4974,4309); (6757,4353); (6580,4368); (4619,4415); (6352,4449); (5928,4518)) | khaki in the clean shot at the centres (141-163 / 131-153 / 80-106), bounded only by the pink margin and green rim of the metals round it; chip 2's metal shot 165-173 / 135-143 / 84-92; chip 2's stripped shot red over green by -3 to 18; no contact, no poly, no outline of their own. **Local control** (11 x 11 px means, same three shots): the nine drawn open diffusions of 150 px2 or more in x 4100-5000, y 3900-4540 (for instance 4790-4841 x 4193-4305, 4798-4826 x 4425-4540) are red-brown in the clean shot, 84-147 / 70-114 / 56-94 with red over green by 14-48, and red over green by 20-54 in chip 2's stripped shot (seven of nine 24-32); the pockets (4156,4032), (4228,4315), (4398,4400), (4306,4303), (4619,4415), (4223,4182) are 141-156 / 138-143 / 93-100 and 5-12. So here open diffusion is not green in the clean shot at all, which is why `opendiff.py` is blind in the top-left logic, and the chip-2 difference separates the two as the item's status says. `wl_open.py` lists the pockets because its sum threshold (42) was calibrated in the left-centre logic and field reaches 43-58 here. Two centres are not khaki: (6238,2760) lies on a residue blob of chip 1 (in both of its stripped shots, `c6b.png`; absent from both chip-2 shots), and (4255,4220) on the top rim of the pad (4240,4242). Cluster 25, the strip x 4965-4984 between the rail's edge and a gate's outline, was profiled lengthwise and across (`tools/px.py col 4974 4200 4380 6`, `row 4309 4950 5012 3`): 159-166 / 141-147 / 97-104 in the clean shot and red over green by 2-13 in chip 2's stripped shot from y 4260 to y 4338, one colour with the pocket north of it: field |
| Edge line or its shoulder, of a drawn feature | 21 (6568-6584, 4097-4117), 24 (6619-6658, 4219-4244), 30 (4820-4840, 4412-4518), 36 (4108-4122, 4515-4539) | 21: the 16 px west of the tie loop's outline at x 6590-6597, plain ground beyond (`c21.png`). 24: the top outline of the box that `tcw`/`fld` draw as `B` from y 4233; the photo's outline is at y 4225 (8 px, geometry only, not changed). 30: the east outline of the drawn diffusion frame. 36: a pad's west rim |
| Field under the middle of a wide rail | 14 (6711-6732, 3943-3987), under `tc1`'s VCC rail | the patch `tcw`'s reviewer left unchecked. The clean shot is green-grey (119-138 / 149-165 / 100-111) down the rail's middle from y 3935 to past y 4040, pink within about 15 px of the rail's edges (x 6690: 191/115/129; x 6750: 191/122/126), with no outline on any side; both metal shots show plain grainy metal with no ring; chip 2's stripped shot fringes with no outline (`c14.png`; `tools/px.py row 3965 6690 6760 4 metal,metal1,acid,acid1,acid1b`). Trap 1's grey-khaki under a rail's centre line, here greener. Not a contact, not a diffusion |

The 39 narrow groups away from a metal: 26 lie 0-9 px from a drawn poly (its rim, not looked at one by one); the
other thirteen were profiled across (`tools/px.py row` at y 2704, 3206, 4155, 4350, 4092, 4498, 4430 and
`col 5615`; view `s1.png` for the four in the column x 6254-6437, y 3601-3702): each is the first 4-10 px beside an
edge line, with field (clean shot 150-162 / 133-152 / 90-105, chip 2's stripped shot red about equal to green)
running on beyond it, or (x 7163-7167, y 4417-4505) 8 px of field colour between two edge lines.

`wl_open.py` also lists 15 `P-not-drawn` and 6 `P-on-ground` groups: all 2-13 px across, the reddish shoulders of
edge lines (the widest, drawn poly x 4981-4993, y 3077-3133 in `tl5`, is poly in both chip-2 shots:
`tools/px.py row 3105 4950 5030 4`), and 35 `D-on-field` groups, the edges of drawn diffusions (the two longest
along the east edge of `tc1`'s driver drains, x 7529-7545, y 3339-3508 and y 3597-3768). Those are sizes of other
packages' shapes, not read further here.

**Seen on the way, geometry only, not changed** (other packages' files): `tc1`'s VCC rail is drawn x 6680-6732 at
y 3900-3990 where the metal is x 6678-6752 in both metal shots (`c14.png`).

## Run 3 (2026-12-26 04:01 +0000): Re-read item R13, every poly stretch of `trace/r9m.txt`

The item: a poly hop or cross-under under wide metal that looks straight at 2x may step one track (tracing guide,
trap 10; found on this file's own knot on 2026-11-17). The file has ten poly stretches; each was read by cuts
(`tools/rab_cuts.py`, the clean shot: the rows of its bundle across, then the row and the gap on either side of it
lengthwise), and on views at 4x or more in both stripped shots. **Result: every stretch is as drawn. No geometry
changed** (three stale comments in the trace file now name the neighbours' features at the ends). Images in
`cache/scratch/r9m/` (`a_*.png` to `e_*.png`); the measurements are in the commands below.

**Piece A, the knot under the metals x 5078-5127** (x 4850-5430, y 2540-2700; `tc2_o5175`, `ra_eq_r9`,
`sl_eq_r5_n`). Five rows come from the west at y 2548, 2596, 2641, 2683, 2720
(`tools/rab_cuts.py v 2530 2720 3 4885 4930 ... 5420`). Under the metal the clean shot shows
(`tools/textmap.py 5036 2534 5200 2700 2 --acid`; `a_legs.png`, 4.3x, both stripped shots):
- row y 2548 (`sl_eq_r5_n`, `eof`'s west of x 5175) straight under the metal to x 5175, south there to y 2596, east to
  the pad (5400,2596);
- row y 2596 (`ra_eq_r9`, from the pad (4867,2596)) salmon to x 5132, a leg x 5120-5132 south with no edge line
  across it from y 2600 to y 2648, east along y 2641 to the pad (5358,2641). East of the row's end the clean shot is
  green at x 5138-5144; row y 2548's descended L begins at x 5158;
- row y 2641 (`tc2_o5175`, from the pad (4912,2641)) to x 5092, a leg x 5080-5092 south to y 2690, east along y 2681
  to the pad (5405,2681). Between this leg and the leg of the row above, at y 2640, pink field x 5098-5120;
- row y 2683 ends on `tl5`'s pad (5038,2685), closed on its east side: the pad's ring in all three shots, then ground
  x 5063-5072 (green in the clean shot at y 2670-2690), then the metal's edge and the leg (`a_pad3.png`, 4.2x, metal,
  chip 2's stripped shot, clean shot);
- row y 2720 is not this file's.
So rows 0, 1 and 2 each step one track south going east, as corrected on 2026-11-17, three in and three out in the
same order. East and west of the legs the three rows run straight under the rail x 4945-5000 and the metals
x 5262-5290 and x 5305-5335, pink field between them (`a_west.png`, `a_east.png`, 4x, both stripped shots;
`a_over.png`, 2.1x, three shots, every trace outlined). Chip 2's stripped shot shows only fringes under the metal
x 5078-5127 (three red bands at y 2614); the clean shot carries the legs there. Chip 1's metal shot is dim for 12 px
at the foot of the leg x 5116-5126, y 2620-2632 where chip 2's is bright and the clean shot's poly runs through.

**Piece B, the crossing field x 6040-6980** (y 4425-4760; `ra_eq_r9`'s row y 4527, `sl_eq_r5_n`'s row y 4741 and
its column x 6058). `tools/rab_cuts.py v 4420 4770 3 6420 ... 6985`: eight rows at y 4435, 4477, 4522, 4564, 4609,
4651, 4696, 4738-4741 in every cut from x 6530 to x 6900. Lengthwise
(`tools/rab_cuts.py h 6410 7000 4 4503 4514 4527 4540 4548 4718 4729 4741 4753 4763 --half 2`): both rows read poly
under each of the five metals (x 6534-6586, 6614-6634, 6686-6734, 6786-6806, 6834-6886) and the gap centres (y 4503,
4548, 4718, 4763) are pink under every metal and green in the open: no leg. Views at 4x in chip 2's stripped shot, the
clean shot and the metal shot: `b_h2w.png`, `b_h2e.png` (row y 4527, pad (6445,4528) to pad (6920,4527)), `b_h7w.png`,
`b_h7e.png` (row y 4741, pad (6490,4740) to pad (6965,4738)): each straight, pad to pad. Chip 2 has dirt on the row
y 4741 at x 6555-6570 and x 6620-6640 (red specks in its metal shot too); the clean shot's row is unbroken there.
The column: `tools/rab_cuts.py h 5860 6240 3 4420 4440 ... 4780`: poly at x 6055-6067 in every cut from y 4462 to
y 4722, and four more columns (x 6106, 6149, 6193, 6233) at the same x in every cut; `b_h6.png` (4x, three shots):
one straight poly from the pad (6059,4440) to the pad (6058,4742) under six bus metals, no pad on the way.

**Piece C, west of `cdp1`** (x 7800-8345, y 4446-4690; `ra_eq_r9`'s row y 4459, `sl_eq_r5_n`'s row y 4676).
`tools/rab_cuts.py v 4400 4720 3 7790 ... 8400`: seven rows at y 4415, 4459, 4500, 4544, 4587, 4631, 4676 in every cut
from x 7870 to x 8180. Lengthwise (`tools/rab_cuts.py h 7836 8216 4 4437 4459 4480 4654 4676 4698 --half 2`): both
rows read poly under every metal (x 7892-7912, the rail x 7944-7992, 8068-8084, 8116-8132, 8148-8168, 8196-8216), the
gaps are pink under each (grey-khaki down the middle of the rail at y 4654 and 4698: trap 1). Views `c_h1w.png`,
`c_h1e.png`, `c_h8w.png`, `c_h8e.png` (4x, three shots): straight.
- **Row y 4459 is the top row of `cdp1`'s fan and does not step**: `c_over.png` (2.2x, metal and clean shot, every
  trace outlined): the rows y 4500, 4544, 4587, 4631 each step down one track by an L in the open at x 8220-8340, the
  row y 4415 ends on the pad (8245,4415), and the row y 4459 runs straight on to x 8400.
  `tools/px.py row 4459 8196 8264 4 acid1b,acid,metal`: salmon under the metal to x 8220, then open poly (chip 2's
  stripped shot red over green by 30-45, its metal shot's blue 57-61); the row y 4480 below is field (red over green
  3, blue 88-94).
- **Row y 4676 ends on `tc2`'s column** (`P 8186,4668 y4722`), which runs south to the band y 4712-4724 and the pad
  (8246,4716). Between that column and the leg of the L from the row y 4631 (in the open, from x 8224) the clean shot
  has pink field at x 8204-8222 from y 4644 to y 4710, and chip 2's stripped shot is greener than red at x 8202-8220,
  y 4662-4690 (`tools/textmap.py 8160 4640 8240 4724 2 --acid`; `c_h8end.png`, 4.2x, both stripped shots and chip 1's
  metal shot). Dirt blobs of chip 1 hang 8 px below the row at x 8125-8165; the gap centre y 4698 is field there.

**Piece D, `c4l3` east of `cdp1`** (x 10845-11655, y 4660-4760). `tools/rab_cuts.py v 4580 4800 3 10830 ... 11660`:
five rows at y 4589, 4631, 4676, 4720, 4763 in every cut from x 10830 to x 11420; from x 11400 a nest of five
diagonals under the supply metal, the lowest row turning first and the top row last (x 11590-11630), each going
down about 63 px. `c4l3` is the third row in and the third out (y 4737). Lengthwise
(`tools/rab_cuts.py h 10836 11476 4 4654 4676 4698 --half 2`): poly at every x; the gaps pink under each of eleven bus
metals (x 10840 to 11316, pitch 44) and green in the open and under the supply metal: no leg. `d_over.png` (2.4x, both
stripped shots, every trace outlined): the five bands lie in their outlines, nested, and none ends under the metal;
`d_diag.png` (4.4x, both stripped shots): one band from (11450,4676) to (11530,4737), no pad, no branch; `d_pad.png`
(3.3x, three shots): the row ends on the pad (11650,4740), whose metal leaves east.

**Piece E, `c4l3` south** (x 12782, y 4738-5550). `tools/rab_cuts.py h 12700 12870 3 4720 4738 ... 5610`: one column
at x 12775-12793 in every cut from y 4760 to y 5570, nothing else within 80 px on either side: there is no second
track for it to step to. `tools/rab_cuts.py v 4746 5602 3 12764 12784 12804 --half 2`: the centre is poly throughout
(dark in the nine open gaps between eleven bus metals y 4782 to 5187), the flanks pink under each metal and green in
the open and under the supply metal. Mosaics at 4x of the whole length in three segments
(`tools/mosaic.py 12742 4735 86 290 --offsets "0,0 0,290 0,580"`, clean shot `e_clean.png`, chip 2's stripped shot
`e_acid.png`): one straight column from the pad (12780,4738) to `amr`'s pad below the supply metal's south edge
(contact (12782,5585)); chip 2 has pale residue on either side at y 5300-5440, and the column's two edge lines run
through it.

## Ports

`ports.d/r9m.txt` (written in run 2 from the drawn ends; each end's partner looked up in the full extraction).

| Name | Layer | Place | Dir | What |
|---|---|---|---|---|
| `ra_eq_r9` | P | 8345, 4451-4467 | in | east end on `cdp1`'s row y 4459 |
| `ra_eq_r9` | M | 4143-4155, 3338 | ? | the metal x 4149 on `tla`'s contact (4148,3335) |
| `tc2_o5175` | M | 5842-5854, 5045 | in | south end on `tl6`'s pad (5845,5043) |
| `tc2_o5175` | M | 4142, 3368-3385 | ? | the stub on `tla`'s track P, lower piece (AMB-013) |
| `sl_eq_r5_n` | P | 8192, 4670-4682 | in | east end of the row y 4676 on `tc2`'s poly |
| `sl_eq_r5_n` | P | 5167-5183, 2550 | ? | the corner where `eof`'s link C goes on west |
| `c4l3` | P | 10845, 4668-4684 | ? | west end on `cdp1`'s row y 4676 |
| `c4l3` | P | 12774-12790, 5550 | ? | south end on `amr`'s poly |

## Review

**Round 1: full review of run 2** (2026-12-24, one fresh Fable reviewer; a batch of two re-read pieces: the R19 scan
of x 4100-8340, y 2550-4540 and `ports.d/r9m.txt`). Told to suspect: a field pocket that is a diffusion with an
outline of its own (the eleven groups in x 4100-4660, y 3960-4540; clusters 6, 18, 20, 23, 25); cluster 14 under
`tc1`'s rail as a contact; a green strip between poly rows that the rows lie on (clusters 3, 4, 7, 8, 33-35); the
slivers not looked at one by one; and anything the two tools do not reach.

What it checked (images in `cache/scratch/r9m/review-1/`):
- The pockets in x 4100-4660, y 3960-4540 (1.1x in chip 2's two shots, `tools/wl_edges.py` cuts through (4228,4300),
  4398, (4156,4032)): plain ground bounded by the metals and poly rows, no outline of their own; chip 2's stripped
  shot red over green by 8-11 against 38 on the drawn diffusion at (4815,4250).
- Cluster 15 and the columns x 4645-4657, x 6340-6354, x 4385-4391: the stripped shot's red flank east of a thin
  metal (trap 40); both metal shots flat ground with no second edge line.
- Cluster 6 (3x, four shots): the rectangle is in chip 1's clean shot only, about 10 px outside the metals; chip 2's
  stripped shot has a smooth tint drift there (red over green 4 at y 2690 to 30 at y 2810 on x 6230) with no line.
- Cluster 14 (4x; `tools/px.py` rows 3965 and 4010, column 6721): the clean shot grades from pink to green across
  the rail with no edge line on either side; no ring in either metal shot. Not a contact, not a diffusion.
- Clusters 18, 20, 23, 25 (4x): field, red over green 3-8 against 25 on the drawn band at (6600,4163). Clusters 3,
  33, 35, 37 (3x, three shots): 14 px gaps between poly rows; no diffusion edge crosses the rows. Four slivers beside
  poly: 6-10 px of ground between a metal's edge and a row's edge.
- Reach, by a scan of its own (chip 2's metal shot, red over green by 34 or more with blue 72 or more): 99 % of what
  it marks lies on drawn diffusion, no group of 60 px2 or more off it; a poly-colour scan found no undrawn group; the
  emptiest cells of `tools/undrawn.py` are wiring only.
- Ports: seven of the eight ends seen on the named neighbour's feature at 3.5x in the metal shot and the clean shot;
  `tools/openports.py`: 8 joined, 0 open.

Findings: none.

Not checked by the reviewer: the stub end (4142,3376) itself (out of its frame; AMB-013 is the stub's join and is not
this run's); the port (10845,4676) beyond its continuity (a cut on a continuous row); diffusion under metal (outside
R19); strips under about 9 px; the 167 slivers beside a metal one by one (covered by its own scan only).

Round 1 (at 1fc31733): no findings.

**Round 2: full review of run 3** (2026-12-26, one fresh Fable reviewer; a batch of five re-read pieces, A to E of
section "Run 3": the ten poly stretches of `trace/r9m.txt`, Re-read item R13). Told to suspect: in A which row each
leg under the metal x 5078-5127 joins, and the short gaps that keep the nets apart (east of the row y 2596's end,
between the two legs at y 2641, beside `tl5`'s pad (5038,2685), the corner (5175,2550-2596)); in B a row stepping
exactly one track under a rail, the column x 6058 against its neighbours, a contact where a bus metal crosses it
(y 4528); in C whether the row y 4459 takes part in the step at `cdp1`'s west edge, the end of the row y 4676 beneath
the metal x 8196-8222, both rows under the rail x 7944-7992; in D which row `c4l3` is on each side of the nest of
diagonals, and a row ending under the supply metal; in E a break, a pad or a branch on the column's 810 px, and its
join to `amr`'s poly.

What it checked (20 images in `cache/scratch/r9m/review-2/`):
- A: both legs join the rows as drawn (`tools/px.py col` at x 5084, 5106, 5126: the clean shot and chip 2's edge lines
  agree). The four gaps are field in all four shots: x 5146-5156 at y 2596, x 5098-5120 at y 2641, x 5064-5070 beside
  `tl5`'s pad; the corner at x 5175 is continuous to `eof`'s row. No contact hole under the metal. The rows are
  straight under the supply metal x 4949-4995 in both chips. Views `a1`-`a3` at 4x.
- B: all six rows straight under the three rails and the two thin metals between (text maps of the clean shot and
  both metal shots); the rows y 4527 and y 4740 continuous in the open in chip 2. The column x 6058 straight, no hole
  at any of its six crossings; y 4528 tested in all three stripped shots against the pad (6059,4440). Views `b1`-`b4`.
- C: the row y 4459 takes no part in the step: field at (8352, 4479-4485), poly on to x 8390. The row y 4676 ends at
  x about 8198 on `tc2`'s column: field at x 8202-8220 in the clean shot and chip 2's stripped shot, no edge line at
  (8209, 4650-4702) in either metal shot. Nothing steps under the rail x 7944-7992 or the metal x 8113-8170. Views
  `c1`-`c4`.
- D: fifteen cuts (`tools/rab_cuts.py`, three shots) and views `d2` (4x, clean shot), `d3` (3x, chip 2's metal shot):
  `c4l3` goes from y 4676 to y 4740 between `c4l2` and `sl_eq_r5`; no row ends or starts under the metal; straight
  across x 10830-11334 in both chips; the metal y 4742 followed pad to pad.
- E: both edge lines of the column found on 316-331 of 321-336 rows under the supply metal and on 449-455 of 456 above
  it, in both chips (`tools/eof_edgepair.py`; shifted controls 0-37). No break, branch, pad or hole; continuous into
  `amr`'s pad.

Findings: none. Two remarks, geometry only, nothing changed:
- The column x 12782 (piece E): its two edge lines are at x 12774-12776 and x 12796-12798 in both metal shots
  (`tools/px.py row 4900 12766 12804 2 metal,metal1`, the same at y 5400), so the body is centred near x 12785 and the
  item `P 12782,4738 y5550 w=16` (x 12774-12790) lies about 3-4 px west on it. Left as drawn: within the edge
  uncertainty, wholly on the poly, and on one centre line with `amr`'s `P 12782,5540 y5590`.
- A yellowish tint of chip 1's clean shot at (4949-4965, 2560-2587), between the rows y 2548 and y 2596 under the
  supply metal (195/146/97 against pink 203/118/121): no outline, green in chip 2's stripped shot, no edge line in
  either metal shot. Not a leg.

Not checked by the reviewer: the rest of the region for undrawn features (only the neighbourhood of each stretch);
`tools/unsure.py` (the file has no `?` item). Chip 2's stripped shot is unreadable beside the column at y 5260-5480;
chip 2's reading there is its metal shot's edge lines.

Round 2 (at 534773e8): no findings.
