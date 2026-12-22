# teststr: test structures, die marking, edge stripes, alignment marks

Package `teststr`: what on the die is not part of the circuit. `trace/teststr.txt`, `ports.d/teststr.txt` (no ports),
`floorplan.d/teststr.txt`, `tools/teststr_edges.py`.

## Status

Runs 1-2 (2026-12-22, Tom Seddon's runner, Fable 5.2). Drawn: the three probe-pad structures E, A/S, D north of the
top-right bus field (x 14884-17604, y 2582-3178: ten pads, four letters, four devices, a poly serpentine; 3
transistors); the five alignment squares south of them (15972-16730 x 3397-3724), as far as their frames are metal,
poly or diffusion; the three corner alignment marks (an L of metal each); the eight letters of the die marking
"HD46 / 505S" (12199-13759 x 2228-3008: metal over diffusion). The extraction has 36 nets and 3 transistors, none
joined to the circuit; one `?` item (square 4's ring of diffusion, on which the two chips disagree: Ambiguity 4);
review round 2 found nothing that changes a connection. Not drawn: the two figures east of the die marking, the die edge's stripes; and
in the marks the frames of layers the trace has no letter for (windows) and three layers that could not be classed
(Ambiguities 3-5).

## Not done

1. **The two figures east of the die marking** (seen at 1.8x only, `mid-ov.png`; their south ends, below y 2640, not
   yet): (13940-14130 x 2410-2650), a small stack of overlapping rectangles of several layers, metal strips over poly
   and diffusion: it may hold poly on diffusion, so read it as a device; (14190-14600 x 2420-2650), a metal plate with
   a figure "9" (outlines under the metal) and a figure "5" (poly-coloured, in an opening of the plate). Take this
   next.
2. **The die edge's stripes** 100-19700 x 100-280, 100-280 x 100-20870, 100-19700 x 20712-20870, 19529-19700 x
   100-20870: first read whether they are separate from the VSS ring all the way round (`notes/blocks/padring.md`,
   Not done 3 and 4, Ambiguities 12, 17, 21).
3. The layers not classed in the marks (Ambiguities 3-5): nothing more is to be had from these five shots; they wait
   for a decision or another photograph.
4. Whether device A and the field strip of device S should be in the netlist, and how (Ambiguity 1): the
   coordinator's to decide.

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
| two figures | 13940-14600 x 2410-2650 | not drawn (Not done 1) |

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

### Registration

Chip 1's clean shot lies about 5 px west of the chip-2 frame at the D structure (x 17300: the poly strip and the
diffusion's two ends in `o-ddev.png`) and within 2 px at the E structure (x 15160). The geometry is drawn in chip
2's metal shot's frame (edge lines from `tools/teststr_edges.py` on `metal`).

## Ports

None: no net of these structures reaches another package. `ports.d/teststr.txt` holds only that line.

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
