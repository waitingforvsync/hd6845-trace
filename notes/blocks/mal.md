# mal: the fourteen copies of the ral cell in front of the MA pad drivers

## Status

Fourteen copies of `ral_cell` placed (`trace/mal.txt`, `@requires ral`; 98 transistors, seven a copy), tags m0 (y 8155)
to m13 (y 18576); **copy m# drives MA#**, each output drawn to its pad driver's input. Each copy is a latch open while
`ck_out` is high, its data `larr_mdat_m#` (drawn by `larr`), forced by `rst_ma` (the force line, drawn by `tl1`).
The column's two supply rails are drawn here once at full length since run 3 (2026-12-22): VSS x 2606-2659, y 7938-18826,
which turns east at its foot into the VSS band at the core's foot (drawn to `padring`'s piece at x 2845), and VCC
x 2781-2834, y 7938-18733, which ends on the south edge of the VCC band. `ral`'s cell no longer carries rail pieces.
`ports.d/mal.txt`: 56 signal ports, all joined (`tools/openports.py --prefix mal`), and four supply ports.

## Placement

`tools/findcell.py 14020 4265 14450 4525 --min 0.7 --region 2300,7800:3200,19000
--layer acid1b --cell ral_cell`: fourteen hits at 0.78-0.82, all turned 90 degrees about
(14235,4395), the first eleven also mirrored (`mx=14235`), the last three not. Centres
at x 2659-2661, y 8155, 8761, 9368, 9976, 10627, 11234, 12036, 12730, 13382, 15506,
16201, 17275, 17925, 18576 (tags m0-m13). Copy m0 checked by overlay in metal and the
clean shot at 1.45x and 3x (`cache/scratch/ral/m0.png`, `m0b.png`): the cell's middle
(VSS) rail lands on the vertical metal x 2600-2650, the top (VCC) rail on x 2780-2830,
the contacts on rings.

## Logic (as far as the cell is traced)

    ral_a_m#  <- input     pass transistor 68/25, gate ck_out    (all fourteen; the sizes are `ral`'s, corrected 2026-12-23)
    ral_a_m#  <-> output   hold device 20/90, gate VSS
    ral_tf_m# -> VSS       pull-down 94/20, gate rst_ma

**Each copy's strobe pad lands on `ck_out`'s left-edge trunk** (`trunks`: metal x
2500-2504, with "contact candidates about every 608 px (y 8360, 8965, 9573, 10181,
10831, 11440 ...): its taps into the left column, not looked at"). The copies' strobe
contacts are at y 8349, 8955, 9562, 10170, 10821, 11428, 12230, 12924, 13576, 15700,
16395, 17081, 17731, 18382, i.e. those taps. The cell being the latch
traced in `notes/blocks/ral.md`, **every MA output is latched, transparent while `ck_out` is
high (CLK low), and forced high by its `mal_frc_m#` line**, where the RA outputs are latched
on `ral_stb` and forced by `rst_cnt`. The fourteen `mal_frc_m#` are probably one line: a thin
vertical metal at x about 2700 runs past the copies' pads (seen y 10250-11350, tabs to m4 and
m5; not drawn).
Believed, not extracted: the cell's forward path is not traced.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `ck_out` | metal | the trunk x 2500, contacts as above | in | strobe |
| input end of each pass transistor | diffusion | x about 2567, below each strobe contact | in | unnamed: the MA counter's (or start address's) bit, not followed |
| `ma0_drv_in` ... `ma13_drv_in` | poly, metal | each copy's output (below) | out | the MA pad drivers' inputs |
| `rst_ma` (the tabs once called frc_m0..frc_m13) | metal | pads at x 2728-2730 | in | force pull-down gates; tabs of one metal, `tl1`'s force line |
| `vss` | metal | x 2606-2659 at y 7938; x 2850 at y 18773-18826 | - | the VSS rail, on north in `tla`'s piece; at its foot the band, on east in `padring`'s |
| `vcc` | metal | x 2781-2834 at y 7938; x 2834 at y 18518-18733 | - | the VCC rail, on north in `tla`'s piece; its foot is the west end of `padring`'s VCC band |

The same ports with each copy's own coordinates are in `ports.d/mal.txt` (since run 3; the per-copy places are the
cell's items turned into each copy). The input is `larr_mdat_m#` there, the name the full extraction gives it.

## Outputs: copy m# -> MA# pad driver

Each copy's output poly leaves its bend west under the `ck_out` trunk to a contact; a
metal from there runs to the pad driver's input. Followed with `tools/follow.py`
started on each copy's own metal (starting on the shared column x 2195 makes the
follower jump between lines: it took m4 and m5 to MA7). Contacts read at 2.6-3.5x.

| Copy | Contact | Route | Driver end |
|---|---|---|---|
| m0 | (2195,8038) | west to x 2153, north to y 2142, east | (4606,2142), MA0 (x 4602) |
| m1 | (2148,8640) | west to x 2110, north to y 2100, east | (3069,2096), MA1 (x 3062) |
| m2 | (2108,9250) | north, jog west to x 2023 at y 8757, north | (2022,1659), MA2 (y 1658) |
| m3 | (2150,9858) | north, jog to x 2061 at y 8709, north | (2065,3265), MA3 (y 3264) |
| m4 | (2283,10510) | north along x 2283 | (2283,4914), MA4 (y 4912), poly hop west to the driver |
| m5 | (2240,11112) | north along x 2242 | (2240,6995), MA5 (y 6994), poly hop |
| m6 | (2197,11923) | larr's line x 2197 north | y 8555, MA6 (y 8555), poly hop; larr's line "not checked by a view" |
| m7 | (2198,12614) | a short foot west to x 2155, north to y 10120, west | (2018,10120), MA7 (y 10118) |
| m8 | (2283,13268) | west to x 2241, north | contact (2238,11870), poly west to MA8 (as larr found it) |
| m9 | (2458,15388) | west, north, west, north, west | contact (2027,14352), MA9 |
| m10 | (2455,16088) | west to x 2020, north | contact (2022,15918), MA10 |
| m11 | (2455,17392) | west to x 2026, south | contact (2025,17485), MA11 |
| m12 | (2455,18040) | west to x 2026, south | contact (2025,19214), MA12 |
| m13 | (2547,18905) | output poly south (with a jog east at y 18762-18785) to the pad, metal east along y 18908 | contact (3627,18902), MA13 |

The end contacts of m0-m3 and m7 were checked at 4x in both the metal and clean shots
(`cends.png`, `cends2.png`): a ring on a poly pad in each. Extraction: every copy's hold device joins
`ral_a_m#` to `ma#_drv_in`; 0 errors, 0 warnings.

This settles the bit order for the left column, and with `larr`'s carry direction it
can now be checked against the counter rows (each copy's **input**, not yet followed).

## Run 3 (2026-12-22): the two rails and the foot of the column

Region x 2540-2850, y 7938-18830. Three wiring pieces, metal only: no transistor, no contact and no name is new.

**What was wrong.** `ral`'s cell carried a piece of each supply rail (master `M 13960,4220:14452,4268` vcc and
`M 13996,4397:14452,4446` vss), right for the five RA copies. Turned into copy m13 the VCC piece lay at x 2788-2836,
y 18301-18793: 60 px past the rail's end, across bare ground and 20 px into the VSS band (seen by `padring` run 4 and by
the coordinator, 2026-12-19). `padring` therefore drew that band from x 2845 only.

**Piece `rails`: both rails out of the cell, drawn once.** `trace/ral.txt` (commit 18880b18, a commit of its own): the
two rectangles leave the cell and stand after the instances, one pair for each RA copy at its offset, geometry
unchanged there. `trace/mal.txt`: `M 2606,7938:2659,18826` (vss) and `M 2781,7938:2834,18733` (vcc). Evidence:

- Edges, on rows over field between the copies (`tools/padring_runs.py row Y 2590 2680 --half 3` and `row Y 2768 2856
  --half 3`, Y = 12490, 14000, 15960, 18240): VSS west line x 2602-2608, body 2608-2656, east line 2657-2664; VCC west
  line 2777-2782, body 2782-2831, east line 2832-2839. The cell's pieces had stood at x 2608-2659 and 2786-2836.
- **Each rail is one metal through the fourteen copies.** `.venv/bin/python tools/tl3_thin.py 2614 2654 7930 18830 --thr
  176 --min 8` (the brightest sample across the rail's width in each metal shot, row by row): 127 stretches without
  bright metal in both chips, 126 of them 8-12 px (the edge of a poly row, a box or a diffusion under the rail) and one
  of 14 px, y 14459-14472; none in chip 1 alone over 10 px, in chip 2 alone over 16 px. The same on the VCC rail
  (`2792 2832 7930 18770`): nothing over 12 px but its end. A stretch of bare ground would show as it does at that
  end: `--min 13` there lists y 18731-18770 (40 px, to the end of the range; chip 2 at most 163, chip 1 at most 153),
  which is the control. The test cannot see a break shorter than about 12 px, and a metal crossing inside a break would
  hide it; neither is seen on any view.
- The VCC rail's east 10 px alone (`tools/tl3_thin.py 2821 2830 7940 18725 --thr 170 --min 12`) are bright metal all
  the way but for three bars of 14-15 px (y 8099, 10569, 15435). No 10 px strip of the VSS rail is as clean (contacts,
  boxes and lengthwise edges lie under every part of it: 23 to 52 stretches of 14 px or more on each of four strips),
  so for it the full-width test and the views carry the reading. The whole column in four strips at 0.5x, chip 2's
  metal shot: `cache/scratch/mal/col_metal.png` (`tools/t.sh mal mosaic.py 2560 7930 310 2730 --offsets "0,0 0,2725
  0,5450 0,8175" --scale 0.5 --layer metal`): both rails unbroken in every strip.
- y 14459-14472 (`cache/scratch/mal/d14465.png`, 4x, three shots; `tools/t.sh mal textmap.py 2596 14440 2672 14490 3`):
  the north edge of `bl0`'s poly row y 14465-14492 lying 6 px below the south outline of the box of the rail's contact
  (2625,14430). The dark runs on west of the rail (x 2596-2605), and the clean shot keeps its protected colours (pink,
  salmon over the row) across the rail's whole width. Not a break.
- Between the copies the rails were already drawn: by `larr` ("the two rails of the left column", read by its run
  with `tools/tl5_tracks.py v --half 12`), its cell `larr_mainv`, `bl0`, and north of y 8000 `tla` and `ur`. Those
  pieces stay; this file's two rectangles lie over them.

**Piece `vccfoot`: the VCC rail ends at y 18733.** `tools/t.sh mal textmap.py 2580 18690 2870 18850 5`: on rows
18740-18765 everything from x 2670 to x 2865 is bare ground in both metal shots (digit 9 in chip 2, 8 in chip 1) and
open in the clean shot; the VCC band's metal stands on rows 18715-18730 from x 2785 east, with its south edge line at
y 18731-18737. `cache/scratch/mal/foot4.png` (4x, both metal shots): the same. The rail's foot is the west end of the
VCC band (`padring`: `M 2830,18518:4645,18733`, "ends west at x 2780"), so the rail is drawn to the band's south edge.

**Piece `vssfoot`: the VSS band from the rail's foot to `padring`'s piece.** `M 2606,18773:2850,18826`. The rail turns
east into the band as one metal: the band's north edge line (y 18769-18777) starts at the rail's east edge (x 2665)
and does not cross the rail (rows 18770-18777 are metal at x 2615-2655 in both chips); the west edge line of rail and
band is one line down to the corner (2606,18826); south edge line y 18823-18830 (`foot4.png`, the text map above).
The dark bar across the rail at y 18732-18740 (9 px) is the south edge of m13's output poly row (y 18713-18736, which
runs on east of the rail to x 2776 with the same line) and of its buried-contact box under the rail. The dark dots in
rail and band are pits of the metal, at different places in the two chips (chip 2: (2625,18755), (2660,18795),
(2640,18812), (2700,18808), (2718,18812); chip 1: (2628,18765), (2705,18792), (2743,18783), (2843,18805)); the clean
shot under the band is green right along it, the band's footprint (`padring`'s notes: interference colours).

**Result.** By drawn metal alone the lower band (to x 7436, with `bl1`'s and `eof`'s parts, ending on the VSS contact
(7398,18797) of `eof`'s inverter) now hangs on the main `vss` piece through this rail: `tools/amr_supply.py 3700,18800`
gives the piece of the ring (375 labels), and the extraction's count of separate `vss` pieces goes from 15 to 14.
`tools/sameconn.py 1ff72c17`: connections identical with every trace file, with `TRACE=mal` and with `TRACE=ral`.
Overlay: `cache/scratch/mal/ov_foot.png` (3x, every trace outlined).

## Review

The cell's copies were reviewed in 2026-11 by the contributor's own independent reviewer (overlays `rv_mal/`; the cell's
rounds are in `notes/blocks/ral.md`). The rounds below are numbered from run 3 on.

**Round 1, a full review of run 3's batch** (2026-12-22 05:38 +0000; one fresh agent on Claude Fable 5.2; images
`cache/scratch/mal/review-1/`, 19 used). Pieces: `rails`, `vccfoot`, `vssfoot`, and the change to `trace/ral.txt`.
Told to suspect: a break or a cut-and-re-fed rail anywhere along the column, above all in the long gaps y 11470-11820,
13620-15290, 16440-17040 and at y 14459-14472; a jog or a second metal taken for the rail; a contact of a copy that
now misses the rail (the rails drawn 2-5 px off the cell's pieces); anything not supply touching the rails; whether
the VCC rail ends at y 18733 or sooner and is one metal with the VCC band; the bar y 18732-18740 across the VSS rail;
the corner of rail and band; the dark dots (pits or contacts); the 5 px against `padring`'s piece.

What it checked: `trace/ral.txt` alone at 1ff72c17 and now (identical on every layer, the 22 labels the same);
`tools/sameconn.py 1ff72c17` all three ways; all 42 VSS and 28 VCC contacts of the copies inside the rectangles, and
every copy on an overlay at 1.5x; no non-supply metal or contact within 7 px of either rail, each rail's edge lines in
both metal shots along the whole length (the one opening is `larr`'s drawn VCC arm at y 13943-13986), and
`tools/busl_mdrawn.py v` on nine cuts beside the rails; `tools/tl3_thin.py` again; the three long gaps at 2.2x in chip 2,
the clean shot's footprint of both rails over the whole column; y 14459-14472 at 4x in three shots; the VCC rail at
y 14360-14450 (`bl0`'s poly hop beneath, no contact); `vccfoot` at 3.6x in three shots with `tools/px.py` rows 18560,
18720, 18752 (rail and band one metal, no line at x 2834; the bar near y 18705 is the VCC contact box's south outline,
metal below it to y 18733-18735; bare ground from x 2670 to 2870 south of that); `vssfoot` at 4x in four shots and by
text map (the corner one metal, no line across rows 18766-18778; the bars at y 18702-18713 and 18732-18740 run past the
rail on both sides with metal colour between; the band's two edge lines unbroken from the rail to x 2856; the dots
chip-specific, the clean shot uniform along the band); the four supply ports and `tools/amr_supply.py`.

Findings: none. Two remarks, geometry only, no change made: both rails drift 2-3 px east from north to south (the
rectangles stay within about 3 px of the edge lines); and, not this block's, `larr`'s `M 2770,18520:4780,18550` starts
11 px west of the VCC rail's edge, over m13's diffusion, and joins nothing (in the handoff). Not checked: `tools/unsure.py`
(no `?` item is new); chip 1's metal shot by view except at the foot (elsewhere by the text tests); a break of under
about 10 px, which no test used can see; the copies' own geometry.

Round 1 (at 96f72d80): no findings.

## Not done

1. The Re-read items that name this block are open and are on the Re-read list, not here: R14 (the sizes of inverter
   2's pull-down and of the pass transistor in `ral`'s cell), R34 (two or three contacts of a copy against the drawn
   places; `tl1` run 6 found copy m0 about 5 px south-east of the photo at its force pad), R44 and R50 as far as they
   name `mal`.
2. Where the column's VSS rail reaches the ring is north of this block (`tla`'s piece y 7800-8000, `ur`'s from y 6560):
   not followed here. By drawn metal it is on the ring's piece (`tools/amr_supply.py 2634,9000`).
3. The twentieth `findcell` hit at (8450,5562) (0.81; `@inst ral_cell -5785,1167 rot=90 o=14235,4395`): not placed in
   2026-11-17, because an overlay at 1.5x did not fit and its strobe contact (8298,5368) has no metal over it. Not
   looked at since by this package; the place lies in the central datapath, whose packages are done.

## Corrections (coordinator, from the handoffs of 2026-11-20, third batch)

- "The fourteen `mal_frc_m#` are probably one line: a thin vertical metal at x about 2700 ... not drawn": the thin metal x 2690-2710 has a pad at (2700,15999) where `rst_ma` (= NOT `rst_n`, the fourth copy of the reset) arrives by a poly row across the left array's Gap 2 (`bl0` run 7, firm to the pad); a metal tab from the thin metal to `rst_ma`'s pad (2728,15583) is seen at y 15575-15581. So the force line is, **believed**, the reset in `rst`'s sense, forcing the MA outputs. Not joined in the trace: the thin metal is not drawn (about 8 px wide; at y 15845-15895 it runs over a diffusion strip of its own width and reads at bare-ground level in chip 2; `follow.py` passes it from y 15960 to 14782, `tl5_tracks.py v 2697 14700 18700` fails on long stretches). It needs views at 6x, with the left column's cell (`larr` (continue)).

## Corrections (coordinator, from the handoffs of `tl1` runs 6-8, 2026-11-29)

- Not done 2 ("Where the force taps `mal_frc_m#` go") and the line "probably one line ... not drawn": done. All
  fourteen pads are tabs of one net, `rst_ma` = NOT `rst_n` (firm; gathered by `@alias` lines in `trace/tl1.txt`, merged into the one name
  `rst_ma` by the refresh of 2026-11-29), drawn by `tl1` runs 6-8 from a pad (2697,7780) to its end (2699,18731), with
  a detour round the cells between m8 and m9 (`notes/blocks/ral.md`, Corrections of this date). Copies m11-m13,
  placed flipped north-south, are passed the same way turned over. The correction of 2026-11-20 above ("believed
  ... not joined in the trace") is superseded.
- `trace/mal.txt`, the comment "the RA band's line y 4354 has no continuous counterpart here: each tab is a pad of
  its own, wiring not followed": out of date (a comment; not edited). `mal`'s copy m0 sits about 5 px south-east of
  the photo at its force pad (`tl1` run 6).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "Left: each copy's input", "what feeds each copy": drawn (`larr` runs 4-6, 2026-12-19, firm). The buried contact at the end of the pass-transistor strip and
  the poly bar onto it are in `larr`'s cell `larr_mainv`: `larr_mdat_m#` = NOT the compared line of counter row s# (s# = MA#).
- (Done by run 3, 2026-12-22: "Run 3" above.) **To fix** (Queue row `mal` (continue)): copy m13 draws its VCC rail piece (metal x 2788-2836, y 18301-18793) 60 px past the VCC band's south edge (y
  18733), over bare ground and into the VSS band y 18773-18826, which is the foot of this block's VSS rail x 2610-2659 (seen by the coordinator on
  the photo). That band has no other feed: whether the rail reaches the ring through the copies is not followed.
- The comment in `trace/mal.txt` on the force tabs is corrected (one metal, `rst_ma`).

## Corrections (coordinator, from the handoffs of 2026-12-23)

- The cell's sizes under "Logic" are now `ral`'s (`ral` run 2, R14, read at all 19 copies): hold device 20/90, inverter 1's load 35/37, inverter
  2's load 64/37, pass transistor 68/25, Tf 94/20 (`notes/blocks/ral.md`, "Device sizes re-read at every copy").
- Geometry, not changed (R34): the copies' `@inst` offsets are off, m0-m10 by about +4 px and m11-m13 by about -2.5 px along the master's x, +1
  to +3 px along its y; the three pad contacts lie 4-10 px from their rings. The end of Tf's poly foot is unchecked at the fourteen copies.
