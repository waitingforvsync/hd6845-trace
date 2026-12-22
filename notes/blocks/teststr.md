# teststr: test structures, die marking, edge stripes, alignment marks

Package `teststr`: what on the die is not part of the circuit. `trace/teststr.txt`, `ports.d/teststr.txt` (no ports),
`floorplan.d/teststr.txt`, `tools/teststr_edges.py`, `teststr_rect.py`, `teststr_letters.py`, `teststr_segs.py`,
`teststr_stripes.py`.

## Status

Runs 1-4 (2026-12-22, Tom Seddon's runner, Fable 5.2). Drawn: the three probe-pad structures E, A/S, D north of the
top-right bus field (x 14884-17604, y 2582-3178: ten pads, four letters, four devices, a poly serpentine; 3
transistors); the five alignment squares south of them (15972-16730 x 3397-3724), as far as their frames are metal,
poly or diffusion; the three corner alignment marks (an L of metal each); the eight letters of the die marking
"HD46 / 505S" (12199-13759 x 2228-3008: metal over diffusion); the two figures east of the marking, the stack
(13946-14121 x 2421-2649: one transistor) and the plate (14197-14609 x 2423-2659); and, run 4, the die edge all the
way round: **the VSS ring's metal runs on about 100 px past the line `padring` drew as its outer edge**, to its own
edge (y 174, x 173, y 20815, x 19633), and **lies on silicon in a contact window all round the die** (from the line
Lm, y 216, outwards): the ring is tied to an active area at the die's edge. That outer part is drawn here as `vss`,
with the contact strip and the active area (`?D`, on `vss`); under the metal, inside the active area, a band classed
as poly (`?P`, `teststr_edge_poly`), a floating frame with no contact seen. The die edge's "stripes" are these:
there is no separate metal stripe. The extraction has 45 nets and 4 transistors, none joined to the circuit (the
edge's metal and active area are `vss`); five `?` items (square 4's ring of diffusion, Ambiguity 4; the two frames,
two pieces each, Ambiguity 9). Not drawn: what lies under the metal's outermost 20 px and the scribe lane
(Ambiguity 10); the frames of layers the trace has no letter for and three layers that could not be classed
(Ambiguities 3-5, 8); the active area under the plate's poly 5 (Ambiguity 7).

## Not done

Nothing of the package's row is left that these photos can settle. What waits:

1. **The die edge's two outer bands** ("The die edge", Ambiguity 10): what lies under the metal between the lines L3
   and L2 is not classed (the contact window and the active area may both run on to L3; the net is `vss` either
   way), and the scribe lane from L4 to L3 is not drawn. For a decision.
2. The layers not classed in the marks (Ambiguities 3-5) and the figure 9's layer (Ambiguity 8): nothing more is to be
   had from these five shots; they wait for a decision or another photograph.
3. How devices that are not switches are represented: device A and the field strip of device S (Ambiguity 1), the
   poly 5 on the plate's active area (Ambiguity 7): the coordinator's to decide.
4. `trace/padring.txt` still draws the ring's outer edge at L0 (y 280, x 280, y 20711, x 19528); the part beyond,
   with its contact to the active area, is in this file. Whether `padring`'s pieces are widened instead is the
   coordinator's (handoff of run 4).

## Inventory

All in the region 14890-17650 x 2400-3700; nothing else is there but the alignment squares (Not done 1) and bare
field (views `s1-metal.png`, `s1-acid1b.png` at 0.47x over 14800-17550 x 2350-3750, `s2-east.png` at 0.8x over
16850-18050 x 2420-3240).

| Structure | Extent | What |
|---|---|---|
| E | 14884-15445 x 2582-3178 | top pad, two bottom pads, one transistor, the letter E |
| A/S | 15771-16648 x 2582-3161 | one wide top pad, three bottom pads, device A (metal gate over field), device S (poly gate over field), the letters A and S |
| D | 16930-17604 x 2582-3178 | top pad, two bottom pads, one transistor, a poly serpentine from the top pad to the west bottom pad, the letter D |

Outside that region (run 2):

| Structure | Extent | What |
|---|---|---|
| alignment squares 1-5 | 15972-16730 x 3397-3724 | five box-in-box marks: a poly figure with two openings (a diffusion square in one, a metal square in the other), two active areas with windows, a metal frame |
| corner marks | 747-928 x 810-991; 750-931 x 20071-20251; 18884-19064 x 20066-20247 | an L of metal over a nested L with a contact, at the north-west, south-west and south-east corners of the die |
| die marking | 12199-13759 x 2228-3008 | "HD46" over "505S" (the chip's other name, HD46505S), strokes about 44 px, metal over diffusion |
| the stack | 13946-14121 x 2421-2649 | run 3: a bracket-shaped active area, a poly C, a buried contact, three metal strips, two contacts; one transistor |
| the plate | 14197-14609 x 2423-2659 | run 3: a metal plate on an active area with a contact figure, an opening shaped like a 6 over a poly 5, an island of metal in the 6's loop; under the metal the outline of a figure 9 of another layer (not drawn) |
| the die edge | 117-19693 x 117-20873, the outer 160 px on each side | run 4: concentric square frames: the outer 100 px of the VSS ring's metal, under it a band of poly (`?P`), an active area (`?D`) and a contact window in which the metal lies on that area; then the scribe lane |

Probe pads are plain metal squares of about 243 px with a window line 25-30 px inside the edge. Under each, the
clean shot is green inside the window (100-110/173-181/86-94) with a pink rim, and chip 2's stripped shot pink
(196/115/112): the film colours of a pad window, with a smooth gradient and no outline, not a diffusion.

## Logic

### Structure E (traced)

- Top pad `teststr_e_gate` (15042-15285 x 2584-2828) narrows to a neck with a contact (15165,2848) on the head of a
  poly strip x 15155-15177 (22 px between the insides of its edge lines; `teststr_edges.py row 2880/3000`: lines at
  15150-15155 and 15177-15183 in both chips). The strip runs south between the bottom pads to y 3176.
- At y 3092-3160 it crosses a diffusion 15100-15233 (chamfered top corners) whose two ends have contacts (15120,3135)
  and (15203,3135) under the tabs of the bottom pads `teststr_e_w` (14884-15127) and `teststr_e_e` (15199-15443).
  The poly ends 16 px beyond the diffusion (edge lines at y 3157-3163 and 3175-3181 on x 15166).
- **One transistor**, W/L 68/22, gate `teststr_e_gate`, between `teststr_e_w` and `teststr_e_e`.
- The letter E (15322-15440 x 2587-2823) is metal over a diffusion of the same shape about 5 px bigger all round (clean
  shot 195-198/173-176/131-134 inside, as the diffusion under device A's stem, 200/180/136; poly under metal is
  219/168/117), with three contacts (rings at (15336,2605), (15336,2704), (15337,2801)) and a metal bridge y 2697-2714
  to the top pad. So the gate pad carries a diffusion island: believed a protection diode for the gate.
- Believed: the enhancement-transistor monitor ("E").

### Structure D (traced)

- The same build as E with a wider strip: top pad `teststr_d_gate` (17199-17443 x 2583-2823), contact (17320,2846),
  poly strip x 17307-17344 (37 px; lines at 17300-17307 and 17343-17349) to y 3177, diffusion 17248-17399 x 3103-3160,
  contacts (17270,3134) and (17367,3134), bottom pads 17042-17285 and `teststr_d_e` 17355-17600.
- **The serpentine.** A poly 18 px wide with 16 px gaps (edge lines at x 16927, 16950, 16966, 16990, 17006, 17030,
  17046, 17069, 17085, 17109, 17125, 17149 on rows 2700 and 2800). Its head (17127-17168 x 2832-2873) has a contact
  (17140,2853) under a metal arm of the top pad (the pad's west edge runs on down to y 2878 as a 19 px piece, and
  the arm y 2859-2878 goes west from it to a pad 17121-17175 x 2831-2881). From the head: north on x 17137 to the
  top link (y 2592), south on 17097 to the bottom link (y 2867), north on 17057, south on 17018, north on 16978,
  then south on 16939 all the way to y 3150, north on 16978 to y 2906, and south on 17018 to its foot (17009-17050 x
  3115-3158) with a contact (17022,3137) under the corner of the west bottom pad. Which legs join at which end is
  read from where the gap between two legs is closed by one wide dark run (`teststr_edges.py row 2600`, `2860`,
  `2905`, `3142`; `col 16957`, `16998`, `17035`, `17077`). `teststr_edges.py walk` along the centre line: no dark run
  on any leg or link in chip 2's metal shot (red 137-184 throughout); chip 1's has four short ones (10 px at
  (17057, 2608-2617), 5 px or less at (16939,2698), (16939,3121), (16978,3025)) that chip 2 does not have: dirt.
- Both end contacts: a ring with a bright centre in both metal shots, a hole in the salmon box in the clean shot, a
  near-neutral hole in chip 2's stripped shot (`px.py row 2850 17100 17215`, `row 3135 16990 17060`; views `ca.png`,
  `cb.png` at 4.5x). The single dark line x 17050-17055 between the foot's pad and the body of the west bottom pad
  (y 3125-3150, 6 px, both chips) is the east edge of the poly foot under the metal, not a gap: bright metal on both
  sides, one line.
- So **`teststr_d_gate` is the top pad, the gate, the serpentine, the west bottom pad and the transistor's west
  end**: one net in the extraction (poly is a conductor there). On the chip the serpentine is a resistor of about 150
  squares between the two pads. **One transistor**, W/L 57/37, gate `teststr_d_gate`, between `teststr_d_gate` and
  `teststr_d_e`.
- The letter D (17480-17599 x 2587-2823, with a hole 17520-17558 x 2627-2781) is metal over a diffusion 5 px bigger;
  no bridge to the pad (`teststr_edges.py col 17461 2570 2840`: no metal in either chip) and no contact ring seen
  (2x view `ld.png` only): two floating nets, `teststr_d_ltr` and `teststr_d_ltr_dif`.
- Believed: the depletion-transistor monitor ("D"), wired as a load (gate to source) through a poly resistor that
  can itself be measured between the top and the west pad.

### Structure A/S (traced; what the devices are for is believed)

Top pad `teststr_as_gate` (15929-16488 x 2583-2826); bottom pads `teststr_as_w` (15771-16014), `teststr_as_mid`
(16087-16330), `teststr_as_e` (16402-16644), all y 2898-3161.

**Device A** (15991-16117 x 2818-2976): a metal-gate device over field.
- Two diffusions with heavy outlines in both stripped shots (`a2-acids.png`, 5x): the west one x 15991-16046, the
  east one x 16061-16117, y 2818-2976; from y 2872 down each steps 8 px away from the other. Between them, x
  16046-16061, is field: `px.py row 2860 15982 16124 3 all` has two dark lines at 16045-16048 and 16060-16063 with
  chip 2's stripped shot at 141/140/83 between (red minus green 0; 13-37 on the diffusions either side).
- A metal stem of the top pad, x 16024-16078, runs down over the gap to y 2894, lapping 22 px over the west
  diffusion and 17 px over the east one. No contact under it (no ring; no pits in either stripped shot) and no poly.
  The stem is one metal with the pad: across its top there is a single line of 6-9 px (red 60-73 over the
  diffusions' top edges, 119-136 over the 13 px between them) with bright metal on both sides, where the pad's free
  edge beside it has bare ground beyond (`px.py col 16034/16054/16070/15975 2800 2842`).
- Each diffusion has a contact at its south end, (16006,2952) under a tab of `teststr_as_w` and (16090,2951) under a
  tab of `teststr_as_mid`.
- **No transistor in the extraction**: the trace format has none without poly. On the chip it is a thick-oxide
  device with the metal as gate, 13 px long and 54 px wide, between `teststr_as_w` and `teststr_as_mid`, gate
  `teststr_as_gate`. Believed: the monitor of the field threshold under aluminium ("A").

**Device S** (16264-16473 x 2830-2957): a poly-gate device over field.
- A poly plate 16343-16397 x 2830-2957; its head has a contact (16364,2853) under a stem of the top pad (16341-16390
  x 2826-2879; single 5-8 px line at the stem's top, bright metal beyond it at x 16370).
- Two active areas: boxes 16264-16330 and 16410-16473 x 2855-2905 with contacts (16287,2880) and (16443,2879) under
  tabs of `teststr_as_mid` (metal x 16262-16309) and `teststr_as_e` (x 16422-16473), each with a leg (y 2890-2944) that
  runs in under the plate: the west one to x 16361, the east one from x 16379. The tabs are narrower than the boxes:
  the inner 12-20 px of each box lie in the open (`px.py row 2868 16296 16345 3 all`: tab's edge line at 16308-16313,
  open diffusion 174/120/85 to 160/140/88 in chip 2's metal shot, the box's edge line at 16326-16334). The clean
  shot's line at x 16318 is the tab's margin bar, not the box's edge (review round 1).
- **Box and leg are one diffusion through a neck about 10 px high** at the box's south-east corner: the box's east
  edge (x 16330) ends at y about 2892, the leg's west edge (x 16327, in line with the pad's east edge) begins at the
  box's bottom, y about 2904, and between them a band of diffusion y 2893-2903 runs from the box east into the leg's
  top in both stripped shots (`sc-acids.png`, 8x; `px.py row 2898` and `row 2902`, `16312 16346 3 acid,acid1b,acid1`:
  cream 189-202/173-180 from x 16312 to 16330 on row 2898 and 183-199/157-176 at x 16327-16333 on row 2902, no dark
  line between). The east side mirrors it. This neck is what puts the contact (16287,2880) on the device.
- **The 18 px between them under the plate are field.** `px.py row 2915 16318 16420 3 all` and `row 2935`: the plate
  has poly's colour in all four shots across its whole width (chip 2 metal blue 50-73; chip 1 green 44-112; chip 2
  stripped red over green by 30-80) and two dark lines across it at x 16360-16363 and 16378-16381, from y 2886 to
  2943 (`teststr_edges.py col 16352/16388`: lines at 2883-2890 and 2940-2947; none on the centre line `col 16370`
  between 2880 and 2954, and none across the bottom strip, `row 2948`). The outer bands are brighter in the clean
  shot (136-171/61-100) than the middle (83-93/31-59): poly over thin oxide against poly over field (guide, trap 6).
- **In the trace** the two active areas are drawn as the photos show them, and a third diffusion rectangle
  (16356-16384 x 2890-2943) bridges the field strip, with `A ... kind=field`, so that the extraction has one
  transistor t at (16370,2916), W/L 54/54, gate `teststr_as_gate`, between `teststr_as_mid` and `teststr_as_e`, marked
  thick-oxide (off in normal operation). The bridge is the one place where the drawing is not what the photos show
  (Ambiguity 1). Believed: the monitor of the field threshold under poly ("S").

The letters A (15776-15895 x 2587-2823, bridge y 2717-2736, contacts (15834,2614), (15790,2721), (15872,2723)) and
S (16525-16643 x 2587-2823, bridge y 2645-2665, contacts (16543,2655), (16621,2752)) are metal over diffusion like
the E, both on `teststr_as_gate`.

### Alignment squares (run 2; the layers are traced, what each mark is for is not claimed)

Five box-in-box marks. Every frame was classed by the mean colour of a strip along it, kept inside its two edge
lines, in all four shots, beside controls of each layer measured with the same command (`tools/teststr_rect.py`;
its docstring gives the controls' rectangles), and by profiles averaged along a frame's side (`teststr_rect.py prof
x|y`). Edges are edge-line centres in chip 2's metal shot (`teststr_edges.py row 3485 15950 16740`, `row 3645 15950
16145`, `col 16050`, `col 16250`, `col 16440`, `col 16635`).

| Control (`teststr_rect.py`) | metal | metal1 | acid | acid1b |
|---|---|---|---|---|
| poly in the open | 167/116/62 | 142/80/46 | 158/122/67 | 131/81/51 |
| diffusion in the open | 163/130/86 | 134/112/69 | 149/125/91 | 136/130/86 |
| field in the open | 163/139/88 | 143/115/75 | 157/154/104 | 158/139/98 |

Poly stands out by its blue in chip 2's metal shot (about 60 against 86) and its green in chip 1's (80 against
112-115); diffusion from field by red minus green in chip 2's stripped shot (14-24 against 1-3) and by green in the
clean shot (red minus green 7 or less against 18).

- **Squares 1 and 2: one poly figure with two openings**, `teststr_sq12_poly`, outer edge 15972-16133 x 3404-3724.
  Round the upper opening (15995-16110 x 3428-3545) its bands are 22-30 px wide and poly in all four shots (west
  band 159/114/59, 141/79/46, 162/132/74, 140/85/55). Round the lower opening (15982-16117 x 3575-3712) they are
  thin, 10 px west, 16 east, 12 south (east band 145/110/57, 133/84/45, 126/89/53: poly in three shots; cream,
  220/170/120, in the clean shot).
- **Square 1**: a diffusion square `teststr_sq1_dif` 16008-16098 x 3440-3530 in the upper opening (166/133/88,
  137/118/78, red minus green 14 in chip 2's stripped shot, green in the clean shot: 134/156/92). Between its edge
  line and the poly's inner edge line are 13 px, centre to centre: two lines with a sliver between that is too narrow
  to class. Drawn apart: no poly on diffusion.
- **Square 2**: a metal square `teststr_sq2_m` 15998-16100 x 3594-3696 in the lower opening. The ring round it is
  field in both metal shots (red minus green 22-27 and 25-32, where the square 1's diffusion has 33 and 20). What
  the metal stands on is Ambiguity 3: no contact is drawn.
- **Square 3**: an active area, outline 16168-16332 x 3404-3569, `teststr_sq3_dif`. Inside it a thick double frame
  (west 16180-16197, east 16301-16307, north 3421-3434, south 3539-3550) round a floor that has field's colours in
  both of chip 2's shots (158/138/92; 149/153/102) and is pink in the clean shot (198/120/112): the window of a layer
  the trace has no letter for. The ring between outline and frame is diffusion (chip 1's metal shot red minus green
  19-22; chip 2's stripped shot 12-17 on three sides; green in the clean shot at the corners, red minus green -19 and
  -37). Drawn: that ring, out to the middle of the frame; the floor is left undrawn.
- **Square 4**: outline A 16360-16533 x 3400-3573, a second outline B 14 px inside it (16374-16518 x 3415-3560), a
  thick double frame (16386-16405 to 16490-16507, 3427-3445 to 3529-3546) and a floor that is blue-grey in chip 2's
  metal shot (134/152/109). The ring between A and B, `teststr_sq4_dif`, is drawn as diffusion and marked `?D`: chip
  1 reads it as active area (clean shot green at its four corners, red minus green -20, -14, -3, -31, as square
  3's; chip 1's metal shot 4-18 on its sides, where field has 28), chip 2's stripped shot as field on its north and
  south sides (red minus green -2 and 0, `teststr_rect.py m4_abN=16390,3407:16500,3409 m4_abS=16390,3564:16500,3566`;
  9 and 11 on the narrower west and east sides), where the band just inside B has 24 and 21 (review round 2). B and
  what lies inside it: Ambiguity 4.
- **Square 5**: a metal frame `teststr_sq5_m`, outer 16550-16730 x 3397-3578, opening 16592-16690 x 3438-3537. Under
  its outer band the clean shot is the pink of field under metal (165-181/119-139/115-126). Its inner 12-19 px lie
  in a window 16580-16709 x 3421-3549, where both stripped shots show the mottled surface that metal leaves on a
  contact; the floor of the window inside the opening is not classed (Ambiguity 4).

### Corner alignment marks (run 2)

At three corners of the die an L of metal on field, arms about 95 px wide: `teststr_mark_nw` (747-843 x 810-991 and
on east to x 928 below y 897), `teststr_mark_sw` (750-845 x 20071-20251, to x 931 below y 20152),
`teststr_mark_se` (18884-18977 x 20066-20247, to x 19064 below y 20153). Edges from `teststr_edges.py` (rows 860,
945, 20120, 20205, 20110, 20200; columns 790, 880, 890, 18925, 19020); the south-east mark's from chip 1's metal
shot, because chip 2's is out of focus there. Under the metal the clean shot shows the pink of field (196/123/122),
then a nested L with an outline 14-23 px inside the metal's edge, cream in a ring 6 px wide, then a third L 12-14
px further in whose floor is mottled in both stripped shots, as under a contact (north-west mark: middle L 770-827 x
826-971 and to x 914 below y 912, inner L 782-812 x 840-959 and to x 899 below y 926; `survey.md` has all three).
The metal is drawn; the two L's under it are not (Ambiguity 5).

### Die marking (run 2)

"HD46" over "505S": eight letters of metal, strokes 43-45 px (the D's and the 0's uprights 84-87), all edges
parallel to the axes. Each letter's rectangles are edge-line centres in chip 2's metal shot: `tools/teststr_letters.py
X0 Y0 X1 Y1 --show` gives the edges and the cells of metal for one letter's box, and the edges it could not settle
were read with `teststr_edges.py` (the 0's stepped corners: `col 12650 2650 2760`, `col 12870 2650 2760`; the D's:
`row 2400 12790 12905`, `col 12870 2200 2300`; the second 5's middle bar: `row 2856 13260 13345`; the 6's hole: `row
2460 13660 13770`; the S's serifs: `row 2940 13480 13560`, `row 2726 13700 13770`).

- Under every letter the clean shot is flat cream, 193-198/171-177/129-136 (`teststr_rect.py H_in=12210,2260:12232,2330`
  and the like for D, 0, S), the colour of diffusion under metal (device A's under its stem 201/181/135; the letter
  E 195/175/131) and not of field under metal (pink, 196/123/122 under the corner marks): **metal over a diffusion
  of the same shape**, as the letters E, A, S, D.
- The diffusion's edge lies 0-5 px outside the metal's (H's west stroke: metal's edge line 12196-12201, chip 2's
  stripped shot 12193-12205, the clean shot's two lines at 12189 and 12198 of which the outer is the margin bar; its
  east stroke: all three at 12413-12417). Drawn 3 px bigger all round.
- No contact: no ring in the metal, and the cream is flat (standard deviation of red 2-3 on H, 0 and S, where a
  contact's floor is mottled). So each letter is two floating nets, `teststr_mk_h` and `teststr_mk_h_dif` and so on
  (`d`, `4`, `6`, `5a`, `0`, `5b`, `s`).

### The stack (run 3; traced; what it is for is believed)

Thirteen items of five layers on 175 x 228 px, east of the die marking. Every edge is an edge-line centre in chip 2's
metal shot, from `.venv/bin/python tools/teststr_segs.py x|y X0,Y0:X1,Y1` (the edge lines of a strip and the colour
between each two, in four shots); the strips were x `13930,2426:14140,2436`, `13930,2470:14140,2482`,
`13930,2505:14140,2520`, `13930,2555:14140,2580`, `13930,2603:14140,2612`, `13930,2625:14140,2632` and y
`13955,2400:13990,2660`, `13990,2400:14008,2660`, `14019,2400:14025,2660`, `14031,2440:14037,2660`,
`14050,2400:14062,2660`, `14080,2400:14091,2660`, `14099,2400:14105,2660`, `14111,2440:14118,2660`. Views:
`r3-st5-metal.png`, `r3-st5-acid.png`, `r3-st5-acid1b.png` (5x), `r3-wstrip.png` (5x, four shots), overlays
`r3-o-st-m.png`, `r3-o-st-a.png`.

- **Active area, one piece shaped like a bracket**: a bar 13982-14095 x 2421-2443, a stem 14076-14095 down its east
  end to y 2539, a block 13946-14095 x 2539-2641. The bar is diffusion by chip 2's stripped shot (red minus green 14
  inside, -1 on the field beside it) and its metal shot (150/120/81 against 155/137/88); the stem reads the same
  (140/110/73; stripped 125/102/69), and in the clean shot, in the open, like open poly (120/81/66: trap 28, a
  narrow diffusion in the open). The block is green in the clean shot west of the strips (122/137/90) and tan under
  them (191-196/172-174/125-128) out to x 14096, where it turns grey (138/121/96). In the strip x 14080-14091 there
  is no edge line at y 2443 or at y 2539 in the two metal shots and the clean shot: bar, stem and block are one area.
- **Poly, a C**: top bar 14015-14121 x 2458-2491, west stroke 14015-14039 down to y 2621, bottom bar 14015-14121 x
  2595-2621 (open poly 152/108/58, 137/98/57 in chip 2's metal shot; orange and granular when stripped). Where the
  west stroke and the bottom bar lie on the block the clean shot has gate colour under the strips: 238/156/111 (x
  14019-14025, y 2541-2618, one stretch with no line across it), 242/171/122 (bottom bar under the centre strip);
  the same poly north of the block, under the west strip's top, 202/140/97. The clean shot at 5x (`r3-wstrip.png`)
  shows the stroke running into the bar with an inside corner at (14038,2598), the block's tan west of the stroke
  from y 2540 to 2643 and south of the bar.
- **A buried contact where the top bar lies on the stem** (14076-14095 x 2458-2491), not a channel: the crossing is
  not poly-coloured in three shots, and the same bar 15 px further east is. `tools/teststr_rect.py
  bc_ctrl=14528,14934:14542,14948 bc_ours=14080,2464:14091,2485 poly_e=14100,2464:14114,2485`: red minus green in
  metal, metal1, acid, acid1b is 20, 15, 7, 19 on the crossing, 25, 20, 12, 16 on the control (the buried-contact box
  of trap 24) and 43, 54, 31, 51 on the bar's poly. A gate looks like any poly (structure E's channel 174/128/59
  against 167/116/62 over field). The box has a heavy outline: chip 2's stripped shot x 14073 and 14101, y 2458 and
  2492.
- **Metal, three strips** 22-24 px wide and 16-17 px apart: west 14006-14028 x 2525-2648, centre 14044-14067 x
  2433-2649, east 14084-14108 x 2525-2648. The centre strip has two contacts: on the poly top bar at (14055,2478) (a
  ring y 2465-2491 in both metal shots, a green hole 170/172/98 at y 2470-2478 in the clean shot, pale in chip 2's
  stripped shot) and on the block inside the C at (14055,2567) (ring y 2549-2585, pale and pitted when stripped,
  specks in the clean shot). Its north end lies on the bar's south edge for 10 px without a contact (teal when
  stripped, no pit). The west and east strips have none: chip 2's stripped shot is teal under both (a metal's ghost
  over oxide) and the clean shot plain tan, salmon or pink. Both metal shots have a dark band across the west strip
  at y 2585-2600 that neither stripped shot has under it (`tools/t.sh teststr px.py col 14010 2574 2604 2 all`, `col
  14021 ...`): a mark on the metal, not an edge beneath; the strip is drawn as one piece.
- A red blob in a dark ring at (14033,2607) is in the clean shot only, in the 16 px gap between two metals: an
  artefact (trap 35), not drawn.

**Extracted**: net `teststr_stk_x` = the poly C, the bar, the stem, the block inside the C (14039-14095 x 2539-2595)
and the centre strip; net `teststr_stk_y` = the block west of the west stroke and south of the bottom bar. One
transistor, `t0 at 14027,2567 W/L 137/25 gate teststr_stk_x: teststr_stk_y <-> teststr_stk_x`: an L-shaped gate
tied to its own source by the buried contact, the build of a depletion load. `teststr_stk_mw` and `teststr_stk_me`
are the two outer strips, floating. Believed: a visual check pattern that holds one of everything the process makes
(buried contact, both kinds of contact, a gate, metal lines at their spacing); it has no probe pad.

### The plate (run 3; traced as far as the layers have letters)

Views `r3-pl3-metal.png`, `r3-pl3-acid1b.png`, `r3-pl3-acid.png` (3x), `r3-five-*.png` (4.6x), `r3-tri.png`, overlays
`r3-o-pl-m.png`, `r3-o-pl-c.png`. Strips: x `14170,2427:14625,2432`, `...,2452:...,2460`, `2492:2504`, `2528:2538`,
`2570:2588`, `2620:2630`, `2646:2650`; y `14203,2400:14212,2675`, `14380,...:14400,...`, `14578,...:14588,...`,
`14597,...:14605,...`, `14480,2425:14500,2660`, `14424,2425:14434,2660`, `14553,2500:14565,2660`.

- **A metal plate** 14197-14609 x 2423-2659.
- **An active area under it**, 14197-14593 x 2423-2659. Under the metal the clean shot is tan everywhere: 200/170/129
  (west margin), 200/180/137 (between the figures), 188/166/131 (east), 200/181/138 (under the island), 197/177/132
  (the 5's upper bay), the colour of diffusion under metal (the stack's block 188/164/118, the letters
  195-198/173-176/131-134) and not of field under metal (186/128/125 under the stack's centre strip, 196/123/122
  under the corner marks). The one bare patch in the plate's opening (14414-14444 x 2553-2606) is open diffusion:
  green in the clean shot (107/119/83; the stack's block 125/155/98), red minus green 14 in chip 2's stripped shot
  (the block 12, field 4) (`tools/teststr_rect.py plateW=14203,2540:14212,2640 ... rect=14423,2562:14434,2592`). Its
  east edge is a line at x 14593 in all four shots, 16 px inside the metal's edge at 14609, with grey between in the
  clean shot (144/130/107). On the other three sides only one line is seen (the metal's): the active area's edge
  lies within it.
- **A contact figure** joins the plate to the active area: pale and pitted in both stripped shots, specks in the
  clean shot, a heavy outline in both metal shots. Four rectangles: 14262-14328 x 2442-2472, a stem 14306-14328 down
  to y 2559, 14289-14328 x 2559-2609, a foot 14305-14343 x 2609-2640 (a figure 1 or 7 of the contact layer).
- **A poly 5**, strokes 33-37 px, square ends and chamfered bends (the polygon in the trace; bars y 2439-2476,
  2520-2553, 2607-2640, x 14412-14575). It is seen through an opening in the plate. **The opening is not the poly's
  shape**: it is a figure 6 with chamfered bends, about 3 px inside the 5's outline where it lies on the poly, so the
  metal covers the poly's rim and three of its corners. At the top bar's right end, y 2448, x 14552-14567 is bright
  metal in both metal shots (205-224/180-194/88-106; 185-232/146-182/56-75) and salmon in the clean shot
  (225/168/117 at y 2456: poly under metal) (`tools/t.sh teststr px.py row 2448 14534 14582 3 all`, `row 2456 ...`,
  `row 2448 14406 14452 3 all`); the clean shot's textured red-brown (poly that was bare) follows the chamfered
  opening and the salmon rim round it runs out to the square outline. The 6's lower left stroke (14414-14444 x
  2553-2606) has no poly under it: the bare patch. A small triangular notch in the opening below the top bar's right
  end (14530-14562 x 2476-2494) is in both metal shots (`r3-tri.png`).
- **An island of metal** in the 6's loop, 14447-14541 x 2556-2604 with chamfered east corners: the bare patch on its
  west (48 px of plain ground from y 2553 to 2606 at x 14424-14434, 28 px wide at y 2570-2588), bare poly on its
  other three sides. Tan and flat under it in the clean shot (200/181/138, standard deviation of red 1), fringes when
  stripped: on oxide, no contact.
- **A figure 9** (outer 14217-14372 x 2443-2640, loop 14248-14345 x 2472-2531, tail y 2610-2640) is a thin outline
  under the metal in all four shots, with the same tan inside and outside it (197/175/130 in its stroke, 199/178/135
  in its loop, row y 2492-2504). Not active area against field, not poly: a layer the trace has no letter for
  (Ambiguity 8). Not drawn.

**Extracted**: `teststr_plate` (the plate and the active area, joined by the contact figure), `teststr_plate_5` (the
poly, floating), `teststr_plate_isl` (the island, floating). No transistor: the active area is not drawn under the
poly (Ambiguity 7). Believed: the masks' identification figures, one figure to a layer.

### The die edge (run 4; the metal and its contact traced, the two bands under it classed by colour)

The same build on all four sides: concentric square frames with square corners (views `r4-cornerNE.png`,
`r4-cornerNW.png`, `r4-cornerSW.png`, `r4-cornerSE.png`, 2x), nothing joining one frame to the next. Six lines run
along each edge. Their centres, from `.venv/bin/python tools/teststr_stripes.py scan SIDE ...` (the dark lines of a
41 px median profile across the edge, every 40 px along it, in each metal shot), from inside out:

| Line | top y | west x | bottom y | east x | Seen in | Read as |
|---|---|---|---|---|---|---|
| L0 | 274 | 274 | 20712 | 19529.5 | all four shots | the poly band's inner edge, under the metal |
| L1 | 233 | 232 | 20757 | 19572.5 | all four | the poly band's outer edge and the active area's inner one, under the metal |
| Lm | 216 | 211.5 | 20773 | 19585 | both metal shots, strong; chip 2's stripped shot, weak; not in the clean shot | the contact window's inner edge |
| L2 | 193 | 193.5 | 20793 | 19610.5 | all four | not known (under the metal) |
| L3 | 174 | 172.5 | 20815.5 | 19633 | all four | the metal's edge |
| L4 | 117 | 117 | 20873 | 19693 on | all four; then a thin bright rim and the sawn edge | the scribe lane's outer line |

L1, L2 and L3 keep their distance from L0 on every side (41-44, 80-81.5, 100-103 px). Lm does not: 58 px at the top,
62 on the west, 60.5 at the bottom, 56 on the east, in both chips: the edge of another mask, 3 px west of the rest.
On the east side the lines drift east towards the south: 1-2 px at y 16000, 2-4 px from y 18000 (`scan right ...`:
L1 at 19576, Lm at 19588, L2 at 19615 from y 18640; L3 at 19635-19636, review round 5). The frames are drawn
straight, so the east contact strip's west edge lies 1-2 px on Lm's line there.

**The ring's metal runs on across L0, L1, Lm and L2 to L3.** `trace/padring.txt` draws the VSS ring's outer edge at
L0 (its Ambiguities 5, 12, 16, 17, 21: "a dark line crosses the metal", "the stripe has metal's grain and one dark
line between it and the ring"). (Corrected 2026-12-22, review round 4: this section first put the metal's edge at Lm,
from the look of the two bands outside Lm being the same in chip 2's two shots; that is what a contact looks like.)

- L0 is not the metal's edge. In the clean shot the ground under the ring is green right up to L0
  (112-139/151-163/91-99 at y 280-300, `teststr_stripes.py cut top 8000 96 300`). At the ring's other edge, which is
  certain (y 690), the ground under the metal is pink and then orange for 35 px inside the edge (199/119/117 at
  y 670, 188/147/84 at y 688), green only further in, and a dark line lies 12 px outside the edge (`cut top 8000 270
  730 acid1b,acid,metal --step 10`, `cut top 8000 660 720 ...`). L0 has no such margin. It is one line of 5-6 px with
  metal's colour and grain on both sides in both metal shots, as strong in both stripped shots: an edge of what lies
  under the metal.
- Nor is Lm. Outside it, as far as L3, both metal shots have the ring's own colour and grain: 211-218/180/105-108 in
  chip 2 and 196-202/163-174/85-96 in chip 1 on the two bands, against 207/175/103 and 203/173/94 on the ring inside
  L0. Ground with no metal on it is darker and plain there: an open diffusion at (6440-6450, 950-966) 170/136/86 and
  135/116/75, the floor of square 5's window 163/132/87 and 144/117/79; and the scribe lane beyond L3 is white and
  without grain (245/217/149 and 220/193/121; variation along the edge 5-8 against 12-21 inside L3). And in the clean
  shot there is no margin line outside Lm and no open colour: cream 179-186/149-166/107-117 out to L3, where an open
  diffusion is green (120/163/85).
- So the metal's edge is L3, where the metal shots' colour and grain stop. That rests on the two metal shots: the
  clean shot has a line at L3 and the speckled scribe lane beyond it.

**The contact window: the metal lies on silicon from Lm outwards.** Between Lm and L2 the clean shot is pitted as
under a contact: 11.7% of the pixels are dark (under 0.72 of the band's median) along x 9000-11000 at the top, 15.3%
in its inner 7 px, 8.0% along y 9000-11000 on the west; under the plate's contact figure the same measure gives 13.0%
and 8.7%, and under the plate's metal where it has no contact 2.2% and 0.2%. Between Lm and L1, 2.9% and 0.6%: no
contact there. The colour is the contact figure's (179/155/107 and 184/166/117 against 177-190/156-177/112-126).
Chip 2's stripped shot is white on the band (184-228/162-186/106-128), as where a metal sat on a contact
(`notes/layers.md`), and its interference colours begin at Lm (`r4-ov-nw.png`). Lm itself is a heavy line of 6-8 px
in both metal shots that the clean shot does not have: the step of the window's edge in the metal. The pits are
densest in a row 4-10 px outside Lm (rows 206-217 at the top, x 204-211 on the west). Drawn: a `C` strip from Lm to
L2 on each side. Found by review round 4; the measures here are the tracer's own after it (pixel counts over the
rectangles named, clean shot).

**The band between L2 and L1 (36-40 px): an active area, `?D`, on `vss` by that contact.** Its part between Lm and L1
is flat tan in the clean shot: 192/172/116 (top), 195/173/129 (west), 196/170/128 (bottom): the colour of the
diffusion box under LPSTB's tab ((6065,1530): 194/178/130). Its part between Lm and L2 is the window's floor, and no
line separates the two in the clean shot. Its limits are taken at L1 and L2, and it is classed by colour and by the
metal's contact on it: two L-shaped `?D` paths, 34 px wide, 6 px clear of the poly band.

**The band between L1 and L0 (41-44 px, under the metal): classed as poly, `?P`.** In the clean shot it is salmon,
smooth, with a sharp line on each side, on all four edges: median 214/154/106 (top), 215/156/110 (west), 213/153/107
(bottom), 219/159/114 (east) (`teststr_stripes.py band top 242 266 300 19500` and the like). That is the colour of
poly under metal in this part of the die (the plate's poly under the rail strip at (6890,1440): 211/168/116) and not
of diffusion under metal nor of field under a metal's margin (pink, then green; and it would have no sharp line at
L0). In chip 2's stripped shot it is orange (180/125/78 on the west side, red over green by 50) where the ground
inside L0 has 15-30. Nothing but colour says poly, so it is drawn uncertain: two L-shaped `?P` paths that close a
frame, 38 px wide, labelled `teststr_edge_poly`. Poly and active area are drawn apart, so there is no device: whether
the poly meets the active area at L1 or lies over its edge is not seen (L1 is the heaviest of the lines), and if the
active area ran on under it the band would be a plate on one net (as the plate's 5, Ambiguity 7).

**No contact of the metal on the poly band** was found: the clean shot's band is the same salmon along 18,299 +
19,746 + 19,201 + 20,053 px of the four sides but for runs of brown stain (18, 67, 54 and 27 runs of 12 px or more:
1.5%, 9.7%, 6.6% and 2.9% of the length), with no ring or inner line in either metal shot. Three pale patches among
them, at (255,10600), (259,6009) and (19550,12756), each lie under a dark blob of chip 1's metal that chip 2 does not
have at that place (`r4-w10600.png`, `r4-w6010.png`, 4x, four shots; the third from review round 4). A contact
smaller than 12 px, or one under a stain, would not be seen (Ambiguity 9).

**How far round.** In chip 2's metal shot the five lines L3 to L0 are found in 479-480 of 480 windows along the top
(x 320-19480) and 496-497 of 509 down the west side; in chip 1's in 479-480 of 480 along the bottom and 506-508 of
509 up the east side. Every window that one chip lacks (chip 1's photo ends at x 1320 on the top and y 1000 on the
west; chip 2 is stained at the bottom from x 17640 and on the east from y 18900; blots) the other chip has, but one:
on the east side at y 20275-20300 L1 and Lm are under a blot in chip 1 and the stain in chip 2, and the clean shot
has L1 there (`teststr_stripes.py lines right 20280 19505 19655 metal,metal1,acid1b --half 6`). Scan outputs:
`cache/scratch/teststr/r4-scan-metal.txt`, `r4-scan-metal1.txt` (the commands are `scan top 320 19480 40 150 300
metal`, `scan left 320 20660 40 150 300`, `scan bottom 320 19480 40 20690 20840`, `scan right 320 20660 40 19505
19655`, each for `metal` and `metal1`). The contact's pitting was measured on 2,000 px of the top and of the west
side by the tracer and all round by the reviewer (8-29% in 2,000 px pieces).

**Between L2 and L3** (under the metal; nothing drawn under it, Ambiguity 10): cream in the clean shot like the
window's floor, with fewer pits (5.1% and 8.5%), white in chip 2's stripped shot; L2 between the two is a sharp line
in every shot whose layer is not known. **Outside L3** the scribe lane: no metal, speckled in both stripped shots.

Overlays: `r4-ov-top2.png` (5x, chip 2's metal and the clean shot at x 11835, after the fix), `r4-ov-ne.png`,
`r4-ov-sw.png`, `r4-ov-nw.png`, `r4-ov-se.png` (3.3-3.6x, before it: the frames are as now, the metal's edge was
drawn at Lm).

### Registration

Chip 1's clean shot lies about 5 px west of the chip-2 frame at the D structure (x 17300: the poly strip and the
diffusion's two ends in `o-ddev.png`) and within 2 px at the E structure (x 15160). The geometry is drawn in chip
2's metal shot's frame (edge lines from `tools/teststr_edges.py` on `metal`).

## Ports

No signal: no net of these structures reaches another package. One supply (run 4): the outer part of the VSS
ring's metal (to its own edge at y 174, x 173, y 20815, x 19633) lies 5 px over `padring`'s ring pieces along the
whole perimeter.

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `vss` | M | x 285-19523, y 280 | - | the ring's outer part meets `padring`'s top pieces (drawn from y 280) |
| `vss` | M | x 280, y 285-20706 | - | ... its west pieces (drawn from x 280) |
| `vss` | M | x 285-19523, y 20711 | - | ... its bottom pieces (drawn to y 20711) |
| `vss` | M | x 19528, y 285-20706 | - | ... its east pieces (drawn to x 19528) |

## Ambiguities

1. **How a thick-oxide test device is represented.** Device S's channel is 18 px of field under the poly plate with
   an active area on each side; the extractor makes a transistor only where poly lies on drawn diffusion and wants a
   diffusion at both ends of the channel, so the two active areas drawn as they are give two errors. Readings:
   (a) drawn here: a bridging diffusion rectangle over the field strip and `kind=field`, which the format's docstring
   provides for thick-oxide devices; the netlist then has the device, and the drawing has 18 px of diffusion that is
   not there. (b) end both active areas at the plate's edges and have no device in the netlist. Device A (metal gate,
   no poly) has no transistor either way. Settle by: the coordinator's decision (what the simulation and the visual
   6845 want of an unconnected thick-oxide device); nothing in the photos is in doubt.
2. **The letter D's contacts.** None seen at 2x, and it has no bridge; the E, A and S have rings at 2-3 places. If a
   contact is there, `teststr_d_ltr` and `teststr_d_ltr_dif` are one floating net instead of two.

3. **What square 2's metal stands on.** Both stripped shots are mottled over the whole square, the look of a
   contact's floor, and chip 1's metal shot has a step in the metal round an inner square 16016-16088 x 3610-3680
   (`teststr_rect.py --layers metal1,metal prof y 16030,3596:16070,3694`); chip 2's has an irregular blob there. No
   outline of an active area or a poly is seen under the metal or round it. Readings: (a) a contact on an active
   area hidden under the metal; (b) metal on the floor of a window bigger than itself. Review round 2 reads (b): the
   line drawn as the lower opening's edge (15982-16117 x 3575-3712) is probably that window's edge (window and metal
   centre on x 16049, the poly figure on 16052.5; outside the line the poly has a 10 px cream margin in the clean
   shot), and the ring between it and the metal is neither poly (blue 83-84) nor green diffusion, like the floor of
   square 5's window. Whether the floor reaches silicon is not seen. Drawn: the metal alone (the format refuses a
   contact with nothing under it), and the poly's opening at that line. Nothing else is joined either way. Settle by:
   another photograph, or a decision.
4. **Windows and their floors in squares 3, 4 and 5; square 4's outline B.** The thick double frames of squares 3
   and 4 and the window under square 5's inner rim belong to layers the trace has no letter for (a window in an
   oxide: buried contact, contact or passivation); their floors are not classed (square 3's is field-coloured in
   chip 2 and pink in the clean shot, square 4's blue-grey, square 5's field-like in chip 2 and greenish in the clean
   shot). Square 4's ring between B and the frame is poly-coloured in both of chip 2's shots (153-161/107-114/66-76;
   red minus green 25 in the stripped one) and not in chip 1's metal shot (150-156/113-123/50-67); it is 6-8 px
   between two lines. If B is a poly square on the active area, the extraction would have a device there that these
   photos do not establish: not drawn. Review round 2 reads B as not poly (chip 1's metal shot 144-154/115-117/73-80
   on that band against 134/81/44 on the poly figure's 16 px band; the clean shot 181/167/122, not red-brown) and
   found that **the two chips disagree on the ring between A and B** (the figures are under "Alignment squares"): the
   active area begins at A (chip 1) or at B (chip 2's stripped shot). Drawn: the ring between A and B as one `?D`
   path; the same floating net either way. Settle by: another photograph.
5. **The nested L's under the corner marks' metal.** The middle L is poly or active area: its cream ring is 6 px
   between two lines and reads 202-209/130-146/82-91 (west) and 173-175/125-131/104-111 (south) in the clean shot,
   between the controls under metal (poly round the E gate's contact 163-173/109-138/79-88, diffusion round device
   A's contact 203-205/177-181/135). The inner L has a contact's floor. Review round 2 reads the middle L as the
   sloped wall of the window, like the thick frames of squares 3 and 4, and neither poly nor active area. Drawn: the
   metal alone; with a middle L and a contact the mark would still be one floating net. Settle by: a decision
   (drawing them as `?` items is the alternative), or another photograph.
6. **How much bigger the letters' diffusions are than their metal**: 0-5 px by the three measures under "Die
   marking"; drawn 3. Geometry only.

7. **The poly 5 on the plate's active area: a gate with one net all round.** The active area is seen on every side
   of the 5, in both its bays and in the bare patch; what lies under the poly itself is not seen in any shot (in the
   open a poly's colour does not say what is under it, trap 38), and no edge line runs along the poly inside its
   outline. If the active area runs on under the 5, as everything round it says, the 5 is a capacitor plate over
   thin oxide whose channel has the net `teststr_plate` on every side. The extractor has no such device: drawn
   through, it reports "1 diffusion terminals (expected 2)". Drawn: the active area in seven pieces that stop at the
   poly's outline, so no device; nothing else changes either way (the poly floats). Settle by: the coordinator's
   decision (a kind for a capacitor, if the visual 6845 wants the plate's active area whole).
8. **The figure 9 on the plate and what layer it belongs to.** A thin outline with the same ground inside and
   outside (above). A window in an oxide that leaves no step in colour under metal: the buried-contact mask with no
   poly over it, the implant mask, or the passivation. Not drawn; no net depends on it. Settle by: a decision, or
   another photograph.

9. **The two bands under the ring's outer part** (`?P` between L1 and L0, `?D` between L2 and L1; "The die edge").
   The poly band is classed by colour alone (the clean shot's salmon, chip 2's stripped shot's orange); the other
   reading is a second kind of oxide under the metal. Nothing is joined to it in the drawing; a contact under 12 px
   or under a stain could be missed. The active area is silicon for certain where the metal's contact lies on it
   (Lm to L2); that it is one area from L1 to L2, and ends at those lines, is from colour. Whether the poly meets it
   at L1 or lies over its edge is not seen. Settle by: another photograph (a section, or a shot with the oxides
   stripped), or leave.
10. **What lies under the metal between L3 and L2, and the scribe lane.** The band L3 to L2 (19-23 px) has the
   window floor's colour and about half its pits (5.1% and 8.5% against 8-15%), with the sharp line L2 between: the
   contact window and the active area may both run on to L3, or L2 may be the edge of either. Nothing is drawn
   under the metal there; the net would be `vss` in every reading. The scribe lane L4 to L3 (56-60 px; no metal, no
   grain in the metal shots, speckled in both stripped shots), the thin bright rim and the sawn edge are not drawn.
   Settle by: decision.

## Review

### Round 1: full review, 2026-12-22 19:49 +0000 (run 1: the three probe-pad structures)

One fresh reviewer agent (Fable 5.2), 26 images in `cache/scratch/teststr/review-1/`, at commit bae98968. Told to
suspect: device A's gap and what lies under its stem; device S's bands under the plate, the plate's continuity, the
two tabs' and the stems' joins to their pads; the serpentine's links, breaks and end contacts; the line x 17050-17055
between the serpentine's foot and the west bottom pad; the letter D's contacts and bridge; the letters' interiors;
the letter S's diagonals and the necks; the clean shot's registration; anything left out.

Checked and found as drawn (4x to 8x in two or more shots, with `tools/px.py`, `tools/textmap.py`,
`tools/teststr_edges.py`): device A's two edge lines at x 16046 and 16061 with field between, no poly and no contact
under the stem, the stem one metal with the pad (`textmap.py 16006 2798 16096 2836 2`); device S's centre band field
(no edge at y 2887 or 2943 on column 16370, both on 16352 and 16389), the plate one poly to y 2957, both tabs and
the stem one metal with their pads (chip 2's stripped shot has no pad-edge ghost over the stem: red 133 against 47-66
beside it); the serpentine poly on all 2,643 centre-line samples in three shots, every gap scanned, links as drawn
and none extra, both end contacts with ring and hole; the foot's metal one with the west pad (the line x 17051-17055
is 5 px with bright metal on both sides and no ghost in chip 2's stripped shot: red 154 or more against about 40 at
the pad's edge on row 3085); the arm one metal; the letters' interiors diffusion (195/175/132); rings on E, A and S
in both chips, none on D in either and no bridge; transistors E and D with their contacts; nothing left out in
14860-17660 x 2400-3340. It noted a dark blob at (16040, 2845-2878) under A's stem in chip 2's two shots only: a
defect of that die. Not checked beyond a 1.4-1.8x overlay: the letter S's diagonals, the E and D necks, the pads'
outer edges; the pads' inner frame was taken as the window line without a test.

Finding (geometry only, confirmed by `teststr_edges.py row 2866/2876` and `px.py row 2868`, all shots): device S's
west box was drawn to x 16318, the clean shot's margin bar of the tab; its edge is at x 16326-16334 in both metal
shots and chip 2's stripped shot. With it: the west tab's east edge is about 16309 (drawn 16300), the east box's
west edge about 16410 (16416), the stem's east edge about 16390 (16398). Fixed: the two `D` polygons, both tabs and
the stem redrawn. The fix leaves box and leg joined only through the neck at the box's corner; the tracer read that
neck at 8x in all four shots (`sc-acids.png`, `sc-metals.png`; Logic, device S): joined.

`tools/t.sh teststr sameconn.py bae98968`: `connections identical` (11 nets, 3 transistors, 0 errors, 0 warnings).
`.venv/bin/python tools/sameconn.py bae98968`: `connections identical` (2531 nets, 5417 transistors, 0 errors, 0 warnings).

Round 1 (at bae98968): no findings that change a connection.

### Round 2: full review, 2026-12-22 20:39 +0000 (run 2: alignment squares, corner marks, the die marking's letters)

One fresh reviewer agent (Fable 5.2), 33 images in `cache/scratch/teststr/review-2/`, at commit b508c033, a batch of
three pieces. Told to suspect: in the squares every layer class (made from colour), the thin poly band round the
lower opening and its join to the upper frame, the rings of squares 3 and 4, poly on diffusion anywhere (square 1's
13 px gap, square 4's outline B), a contact or a layer under square 2's metal and square 5's frame, anything left
out; at the corner marks whether anything reaches an L, the outlines (the south-east one from chip 1), the class of
the nested L, a fourth mark in the north-east corner; in the die marking the stepped corners of D and 0, the 5s'
nubs, the S's serifs, the 6's hole, the 4, whether diffusion lies under the letters and how far out, any contact,
the dark spots on the metal.

Checked and found as drawn (4x or more in two or more shots, `teststr_edges.py`, `teststr_rect.py`, `px.py`): every
drawn edge of the squares (rows 3485 and 3645, columns 16050, 16250, 16640); the bar and the east band poly in both
metal shots and one piece with the upper frame; square 1's gap field in three shots, so no transistor; square 3's
ring diffusion; pink field and no outline under square 5's outer band; nothing else in the region. All three L
outlines within 3 px (the south-east one fits chip 1 and chip 2's blur); nothing reaches any mark; no mark in the
north-east corner in either chip. All eight letters by overlay and sixteen edge cuts; under every letter the clean
shot 192-200/170-179/128-136, as structure E's diffusion under its tab (192/173/126), against 180-193/123/114-121
for field under metal; no contact (a scan in 8 px blocks found only irregular smudges); the dark spots lie at
different places in the two chips. Not checked: whether the window floors (square 2, square 5, the marks' inner L)
reach silicon; the body of the poly figure's west band at square 2 (two lines 9 px apart); diffusion under the
letters in chip 2 (its stripped shot shows only fringes there).

Findings, both of class or comment, neither changing a connection:

1. **Square 4's ring between A and B reads as field in chip 2** (stripped shot red minus green -2 and 0 on its north
   and south sides, 21-24 on the band inside B). Confirmed by the tracer's own strips (`teststr_rect.py
   m4_abN=16390,3407:16500,3409 m4_abS=16390,3564:16500,3566 m4_inBN=16410,3420:16490,3422`: -2, 0, 24), and chip
   1 still reads the ring as active area (metal shot 5 and 4 where field has 28; the clean shot green at the
   corners): undecidable. The four `D` rectangles became one `?D` path of the same outline; Ambiguity 4.
2. **Square 2: a window lies under the whole metal square**, and the lower opening's line is probably its edge.
   Comment only: the trace's comment and Ambiguity 3 say so now.

`tools/t.sh teststr sameconn.py b508c033`: `connections identical` (36 nets, 3 transistors, 0 errors, 0 warnings).
`.venv/bin/python tools/sameconn.py b508c033`: `connections identical` (2556 nets, 5417 transistors, 0 errors, 0 warnings).

Round 2 (at b508c033): no findings that change a connection.

### Round 3: full review, 2026-12-22 21:24 +0000 (run 3: the stack and the plate east of the die marking)

One fresh reviewer agent (Fable 5.2), 20 images in `cache/scratch/teststr/review-3/`, at commit 412731d9. Told to
suspect, in the stack: the buried contact at the stem and top bar (a transistor, or no crossing); whether the stem is
a diffusion and joins bar and block; whether stroke and bottom bar are one gate on the block and the block runs
round the corner south of the bar; the block's east edge; a contact or a break on the outer strips (the dark band
across the west strip at y 2585-2600); the centre strip's two contacts; the red blob at (14033,2607). In the plate:
whether the ground is diffusion or field; the contact figure; whether the island is separate; whether the metal
overlaps the poly's three corners and has a contact there; the poly's outline against the opening's.

Checked, at 4-8x in two or more shots and by text maps and profiles, and found as drawn:

- **The buried contact** holds, with a control the notes did not have: five gates 20 px long in the open (x 4038 and
  x 12844). Red minus green in chip 1's metal shot: 15 on the crossing, 39-50 on the narrow gates, 54 on the bar's
  poly 15 px east; in the clean shot 16-19, 56-67, 51; blue in chip 2's metal shot 70-79, 39-52, 62. The poly's two
  edge lines cross the stem (y 2454-2460, 2488-2494), so the poly is there (`bc-quad.png`, 8x, four shots).
- **The stem** is diffusion: a strip between edge lines at x 14076 and 14096, plain in both metal shots, tan under
  the east strip's margin; no line at y 2443 or y 2539 on x 14082-14089, the clean shot flat tan from y 2524 to 2560.
- **The gate** is one L: the block's north edge crosses the stroke at y 2538 and its east edge the bar at x
  14093-14096 (clean shot); the poly is redder over the block than over field; the block's south edge line runs
  unbroken through both 16 px gaps between the strips, so the outer part is one piece.
- **The west strip** is one piece: chip 2 is dim at y 2590-2602 where chip 1 is bright, chip 1 dips at y 2582-2586
  where chip 2 is bright, and neither stripped shot has anything there (`wband.png`).
- **Contacts**: the centre strip's two are real (ring, a green hole of 12 px, pits); the west and east strips have
  no hole (text maps against the poly contact).
- **The red blob** (14033,2607) is absent from both chip-2 shots and has a twin in the other gap at (14076,2607): an
  artefact.
- **The plate's ground** is diffusion: tan up to the west edge, grey in the east margin (x 14598-14606) beyond a line
  at x 14593 in all four shots, the bare patch green in the clean shot. **The contact figure** is cream and pitted
  in all four rectangles (`ct-top.png`, `ct-bot.png`). **The figure 9** is neither poly nor an active area's edge:
  the same tan on both sides, and contact pits both inside and outside its stroke. **The three covered poly
  corners** have no contact: salmon with no green hole in the clean shot, solid poly in chip 2's stripped shot
  (`c-tl.png`, `c-tr.png`, `c-bl.png`). **The island** is separate: about 30 px of bare ground on its west in both
  metal shots (`isl-w.png`), bare poly on its other three sides. Nothing else lies in the region (`region.png`).

Findings: none. Not checked, because the photos do not show it: what lies under the poly 5 (Ambiguity 7) and which
layer the 9 is (Ambiguity 8); the buried-contact box's own outline, which is not separable from the stem's and the
poly's edge lines (the reading rests on the interior's colour); the poly's continuity in the 8 px or less under the
centre strip's edge lines (no net depends on it); the active area's north, west and south edges, which lie within
the metal's edge line.

Round 3 (at 412731d9): no findings.

### Round 4: full review, 2026-12-22 22:15 +0000 (run 4: the die edge)

One fresh reviewer (Fable 5.2), the whole piece at 014a4e48. Told to suspect: the claim that the ring's metal runs
on across L0 (against `padring`'s notes) and ends at Lm, not at L1, L2 or L3; the classing of the two bands from
colour, and whether they overlap; a contact of the metal on either band or a bridge between frames anywhere along the
perimeter; the four corners, the stained south-east corner, the east edge at y 20275-20300, the north-west corner
where chip 1's photos end; anything of the circuit reaching the bands; the lines' positions. It checked, at 4x and
more in the four shots and with profiles and pixel counts of its own: L0 as one line under continuous metal, with
the control at y 691; the line centres at 13-14 places a side in both chips (within 3 px); the corners; the poly
band (12 of 13 dark spots common to both chips have unchanged salmon beneath; no ring or inner line); the east
edge's blot; the full extraction. Images in `cache/scratch/teststr/review-4/`.

1. **The metal does not end at Lm, and it is in contact with the active band** (all four sides). The trace had the
   metal to Lm, no contact, `?D` floating. The reviewer: both metal shots have the ring's colour and grain on the
   bands out to L3 (controls without metal: an open diffusion at (6445,958), square 5's window floor, the scribe
   lane); at a certain metal edge on diffusion the clean shot has 10 px of tan, a dark line and green, and outside
   Lm there is neither line nor green; the clean shot's pits are 10-29% between Lm and L2 and 8-25% between L2 and
   L3 against 0-3% between Lm and L1 (controls: the plate's contact figure 12-21%, its active area 0-5%); chip 2's
   stripped shot's fringes start at Lm. **Changes a connection. Confirmed** by the tracer's own measures (colours and
   dark-pixel counts over rectangles on the top and west sides and at the same controls: "The die edge"). **Fixed**:
   the four `M` rectangles run to L3; a `C` strip from Lm to L2 on each side; the label `teststr_edge_dif` is gone
   (the active area extracts as `vss`). 46 nets before, 45 after.
2. A third pale patch on the poly band at (19550,12756): a blob on chip 1's metal, plain metal in chip 2. Geometry
   only (nothing to draw); added to the notes.
3. The east side's lines drift 3 px east by y 18600 (L1 at 19575.5; the poly's edge is drawn at 19570). Geometry
   only; recorded in the trace's comment and in "The die edge", the frames left straight (the two bands stay 5 px
   apart and inside their lines within 4 px).

Not checked by it: whether the poly meets the active area at L1 or lies over it; what L2 is; a contact under 12 px
or under stains; chip 1 near the north-west corner.

Round 4 (at 014a4e48): one finding, fixed.

### Round 5: fix check, 2026-12-22 22:24 +0000 (run 4: the die edge's metal and contact)

One fresh reviewer (Fable 5.2), the changes since 014a4e48 only (the metal to L3, the `C` strips from Lm to L2, the
label removed), at 30a06133. It checked, with ten images in `cache/scratch/teststr/review-5/` and profiles at 1 px:
the metal's edge at L3 at five places a side in both metal shots (the band L2-L3 has the colour and grain of the
band Lm-L2, about 215/180/108; beyond L3 pale and smooth, about 240/213/145; no break longer than 38 px, and that
one, at the top x 12951-12988, in chip 2 only); Lm as a single dip of about 8 px, a step and not a slit; the clean
shot's pit fraction 0-1% between L1 and Lm and 6-20% from Lm on, on every side (three stretches of 3,000 px each);
the `C` strips inside Lm..L2, on the `?D` and under the `M`, corners included, 20 px clear of the `?P` band, with no
other package's item in the frame; `sameconn.py 014a4e48` for the package and for every file (the one difference is
`teststr_edge_dif` gone). No findings.

Two remarks, geometry only, taken into the wording: the east side's drift is gradual (1-2 px at y 16000, 2-3 px from
y 18000: the trace's comment and "The die edge" now say so; the frames stay straight); thinner pitting (2-9%) goes
on between L2 and L3 (Ambiguity 10). After the round only that comment changed:
`tools/t.sh teststr sameconn.py 30a06133` and `.venv/bin/python tools/sameconn.py 30a06133` both end
`connections identical`.

Round 5 (at 30a06133): no findings.
