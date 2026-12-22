# teststr: test structures, die marking, edge stripes, alignment marks

Package `teststr`: what on the die is not part of the circuit. `trace/teststr.txt`, `ports.d/teststr.txt` (no ports),
`floorplan.d/teststr.txt`, `tools/teststr_edges.py`.

## Status

Run 1 (2026-12-22, Tom Seddon's runner, Fable 5.2): the three probe-pad structures north of the top-right bus field
(x 14884-17604, y 2582-3178) are drawn whole: ten pads, the letters E, A, S, D, four devices and a poly serpentine.
The extraction has 11 nets and 3 transistors, none joined to the circuit, no `?` item; review round 1 found nothing
that changes a connection. Structure E is one transistor;
structure D one transistor whose gate pad is tied to its west pad through the serpentine; structure A/S two
thick-oxide devices, of which the poly-gate one (S) is in the netlist as `kind=field` and the metal-gate one (A)
cannot be (no poly). Not drawn: the five alignment squares in the same region, the die marking, the edge stripes,
the corner alignment marks.

## Not done

1. **The five alignment squares** (surveyed at 1.6x only, `q1.png`): (15963-16122, 3403-3560), a poly frame round a
   square that is green in the clean shot; (15965-16125, 3565-3725), nested frames round a metal square 16000-16095 x
   3595-3690; (16165-16335, 3405-3568); (16355-16530, 3400-3575); (16545-16725, 3400-3575), with a metal frame
   16548-16722 x 3400-3572 (opening 16585-16690 x 3435-3540). Each is box-in-box of two or more mask layers. To do:
   class every frame's layer (4x views, `tools/px.py` against the controls under "Colours"), draw them, and make sure
   no frame is drawn so that poly lies on diffusion unless the photos show it (the extraction would make a transistor).
   Take this next: it is in the region already claimed and surveyed.
2. **The die marking** 11150-14700 x 2150-3050 (not looked at by this package; its west band x 11289-11608 is the VSS
   trunk, `amr`'s, and the cell 11600-12080 x 2150-2800 is `eof`'s).
3. **The die edge's stripes** 100-19700 x 100-280, 100-280 x 100-20870, 100-19700 x 20712-20870, 19529-19700 x
   100-20870: first read whether they are separate from the VSS ring all the way round (`notes/blocks/padring.md`,
   Not done 3 and 4, Ambiguities 12, 17, 21).
4. **The corner alignment marks** 745-930 x 808-995, 745-933 x 20030-20250, 18859-19067 x 20063-20249.
5. Whether device A and the field strip of device S should be in the netlist, and how (Ambiguity 1): the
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
