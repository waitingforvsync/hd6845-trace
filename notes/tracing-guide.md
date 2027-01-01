# Tracing guide

For anyone (human or agent) tracing a block of the HD6845S die. Read all of it before
starting. It is the distilled experience of the first sessions; most of the traps in
it cost real time to find.

## 1. The job

We are recovering the exact transistor-level circuit of the chip from die photos, as
polygons in plain-text trace files. A tool extracts a transistor netlist from the
polygons and recognises gates. The end product is a schematic exact enough to emulate
undocumented behaviour, so **a wrong connection is worse than a missing one**.

Rules that override everything else:

- Trace what the photos show. Never fill a gap with what a circuit "should" be. If
  you cannot see how something connects, mark it uncertain (`?`) and write it down.
- Do not consult any other reverse-engineering of the 6845 (Lance Ewing's or anyone
  else's), and do not use the web at all. The datasheet (`cache/ds/p-NN.png`, block
  diagram on p-07, register table p-09) and the CPC document (`cache/accc.txt`, large:
  grep it, do not read it whole) describe behaviour; treat them as evidence, not truth.
- Several people and agents trace at once. Claim your package and work on its own branch
  and working tree (`notes/workflow.md`); touch only your own files (section 10).

## 2. Coordinates, photos, tools

All coordinates are pixels of the chip-2 metal photo, origin top-left, x right, y down
(19838 x 21025). Every photo has been resampled into that frame.

| Layer name | What it is | Use it for |
|---|---|---|
| `metal` | chip 2, metal intact | metal wires and their contacts |
| `metal1` | chip 1, metal intact | second opinion on metal; often shows outlines under wide metal better |
| `acid1b` | chip 1, metal stripped, **clean** | the main source for poly and diffusion, also under where metal was |
| `acid` | chip 2, metal stripped | poly in open areas (orange, unmistakable); has interference fringes under wide metal |
| `acid1` | chip 1, metal stripped, some fringes | rarely needed |

A tool of your own that loads the photos as arrays must load the aligned ones
(`cache/acid_aligned.npy` and the like), never the raw `cache/acid.npy`, which is about 10 px off
at x 17500, y 5300 (`dbus`, 2026-11-17).

Run every tool through the wrapper, which selects your trace file and your scratch
folder (`cache/scratch/BLOCK/`):

```
tools/t.sh BLOCK quad.py X Y W H --scale S [--grid N] [--layers a,b,c,d] [--notrace] --out NAME.png
tools/t.sh BLOCK view.py X Y W H --scale S --layers acid1b [--grid N] [--trace --nofill] [--stack v] --out NAME.png
tools/t.sh BLOCK netlist.py
```

- `quad.py` shows layers of one region side by side: by default `metal` and `acid1b`
  with your trace outlined on the second. `--layers metal,acid,acid1b,acid1b` gives
  four panels when you need the other shots; `--traceall` outlines the trace on every
  panel (useful to check metal). `view.py` shows one layer, or several
  with `--layers a,b --stack v`. `--layers edges` shows only outlines present in
  both chip-2 shots. Three layers go in one row (keep W x S under 430).
- `mosaic.py X Y W H --offsets "0,0 dx,dy ..." --scale S --layer acid1b --out NAME.png`
  shows the same rectangle at several offsets side by side, to compare repeats.
- `tools/railprof.py X0 X1 Y0 Y1 [--horizontal]` prints what lies under a rail as text
  (diffusion, gate, field runs along it, from the clean shot's protected colours): the
  stack structure of a whole gate column in one call. It does not find contacts. Check
  each gate on a view before drawing it.
- `tools/t.sh BLOCK follow.py X Y N|S|E|W [--trace]` follows ONE metal line from a point on
  it (2 px steps, both chips' metal shots, corners and diagonals) and prints corners,
  wide stretches, contact candidates and the end, or the piece as a trace-file `M` line.
  It follows diagonals but does **not report them as corners**: a 44 px diagonal step or a
  400 px diagonal run leaves no line in its output, and its `M` line then draws a straight
  line where there is none. On a long run, sample it: `--max N` in stages (`--max 800`,
  `900`, ...) prints where the line is after N px, which places each step to about 10 px.
  Keep `--gap` at its default: `--gap 50` joined a pad to a rail 40 px away.
- `tools/tla_tracks.py` along a thin metal that horizontal polys cross is **not evidence**
  for the metal: it reports the bright poly crossings as runs and, with a bridging gap,
  joins them into a line that may not exist (or is right by luck). Use the metal shots.
  Use it for every long run; then look at its end, at each staircase it went through and
  at each "wide" stretch (traps 13-15). `tla_tracks.py` profiles a straight track for
  breaks; `tla_contacts.py` lists contact candidates on one; `strips.py --layer class`
  shows 3,000 px of a bus in one image.
- For following bundles of parallel wires, `tools/sel_tracks.py` and `tools/sel_cut.py`
  (written by the agent that traced the select logic; read their docstrings) report
  where metal is present along a track or a cut. **Do not trust them for
  connectivity.** `sel_tracks.py` bridges gaps of about 20 px, so where a bundle steps
  sideways it joins two different nets that share a track: that produced a wrong
  register identification. It also reports breaks at contacts, blemishes and poly
  crossings. `tools/rdp3_jogs.py` finds the jogs. Confirm every track by overlay.
- **Measuring tools that print text** (no image, so they cost almost nothing; shared since
  2026-11-17, when six packages had each written their own). Read each docstring once:
  - `tools/t.sh BLOCK px.py row Y X0 X1 STEP [layers]` (also `col X Y0 Y1 STEP`, and
    `pt X,Y ...`): the colour profile, R G B per sample in any of `metal`, `metal1`, `acid`,
    `acid1`, `acid1b` (or `all`); `--comp NAME` reads a composite. The measurement for a
    junction, a strip, a thin metal, a patch whose class is in doubt (traps 8, 19, 21).
  - `tools/t.sh BLOCK textmap.py X0 Y0 X1 Y1 [STEP] [--acid]`: a rectangle as text maps, one
    character per sample: both metal shots' brightness and the clean shot's red minus green,
    with `--acid` the chip-2 stripped shot's as well. Its docstring says what a contact, a
    break and an edge underneath look like in them (trap 22).
  - `tools/t.sh BLOCK opendiff.py X0 Y0 X1 Y1`: lists the large open diffusions (green in the
    clean shot, red over green in the chip-2 stripped shot) and how much of each your trace
    draws as diffusion (trap 21).
  - `tools/t.sh BLOCK sameconn.py COMMIT`: whether the extraction's connections are the same
    as at an earlier commit, sizes and positions aside (the proof for a geometry-only fix,
    `notes/workflow.md` step 6).
  - `tools/ports.py`: the ports of all packages and which of them meet (section 8).
  Three more, written for one block and useful in any (2026-12-17):
  - `tools/cdp1_ring.py`: a buried contact hidden under metal, in a cell that repeats, copy by copy: two dark lines with a
    grey sliver where a poly enters a box, one line or a pink sliver where it does not. **Neither the band's width nor the
    sliver's colour decides alone** (corrected 2026-12-19, trap 46): a poly end, field and a box edge can fit in 11-12 px.
    Use it to find the odd copy, then look at the band in a shot that shows field (`tools/larr_hjoin.py fringe`).
  - `tools/rdp1_rings.py`: how far each contact of a placed cell lies from its ring at every copy, for any cell and file (R34).
  - `tools/cdp3_gap.py`: red minus green of the clean shot in a 20-25 px gap between two metals, against field in the same gap:
    whether two diffusions are joined there.
  More of the same kind (2026-12-19):
  - `tools/tr1_band.py`: the width of the dark band between two features, copy by copy, against controls you name: the same
    box facing field, a certain entry, and a certain two-net junction. The last control is the one that counts (trap 46).
  - `tools/larr_hjoin.py fringe`: the pattern for reading such a band in chip 1's fringed stripped shot at 1 px, where field is
    green or neutral and poly and edges are dark red, beside a certain two-net junction of the same cell.
  - `tools/amr_supply.py X,Y` or `--list vss|vcc`: what a supply metal reaches by drawn metal alone. The extraction joins all
    `vss` (and all `vcc`) by label, so a rail drawn on the wrong supply, or never followed, gives no warning.
  - `tools/busl_mdrawn.py h|v ...`: every metal along a cut that no file draws; `tools/busl_cland.py PREFIX`: what each contact of a
    file lands on (R72); `tools/padring_pad.py`: a pad square's four edges in one call.
  For gates, loads and diffusions in the open (R16; 2026-12-23):
  - `tools/wl_open.py X0 Y0 X1 Y1`: open poly and diffusion of the two chip-2 shots against the drawn geometry; `tools/wl_edges.py row|col`:
    the dark lines along a cut, shot by shot, and the colour between them. The first proposes, the second decides: in the left-centre
    logic its groups "D-on-field" lie on real diffusions (red over green by only 11-16 there), and strips under about 20 px read as field.
  - `tools/amr_r16.py --gaps X0 Y0 X1 Y1`: undrawn poly within 9 px of a metal, where `wl_open.py` does not look (blocks crossed by thin
    metals 26-35 px apart). `tools/mra_r16.py`: every drawn channel of a repeated row cut along and across its gate, at each copy; its
    window and row offsets are constants at its top. `tools/ral_sizes.py`: a cell's edge lines at every `@inst` copy.
  The per-block tools these came from stay, because notes cite them: `tc1_px.py`,
  `larr_px.py` (profiles), `tc1_hex.py` (text maps), `tc1_green.py` (open diffusion). Still
  per-block, useful anywhere: `tc1_edge.py` (the runs along a cut where a colour test
  holds: a band's edges), `dbus_localmatch.py` (where a rectangle repeats near a guessed
  offset), `bd1_audit.py X0 Y0 X1 Y1` (or `--tiles PREFIX`: the drawn thin metal and poly of a region against
  both metal shots and the clean shot: breaks, undrawn metal, contact holes against drawn contacts, field inside
  a drawn poly; its limits are in its docstring; used for re-read items R1-R3). Before writing a `tools/BLOCK_*.py` of your own, look for one of these.
- X Y is the top-left corner, W H the size, in die pixels. The tool prints the path of
  the PNG; open it with the Read tool. `--out`: a bare file name (`--out j1.png`) lands in
  your scratch folder `cache/scratch/BLOCK/`; a name with a folder in it is taken as given,
  relative to the working tree (`--out cache/scratch/BLOCK/review-3/j1.png`).
- **Keep every image under about 1400 px a side or it is downscaled when read and the
  zoom is wasted.** quad.py puts two panels side by side: keep W x S under 640.
  view.py with one layer: W x S under 1300.
- Useful scales: 0.5-1 to survey and follow wires, 2.5-3 to trace, 4-6 to settle one
  junction. Beyond 2 there is no new detail, only bigger pixels, but junctions are
  easier to judge.
- To look at someone else's finished trace as a worked example, set TRACE yourself:
  `TRACE=examples/pilot tools/t.sh BLOCK quad.py 14268 14880 380 380 --scale 1.7 --out cal.png`

Before tracing anything, render and study these three calibration views (each shows a
verified trace over the clean shot). Compare the four panels until you can name every
feature:

```
TRACE=examples/pilot tools/t.sh BLOCK quad.py 14268 14880 380 380 --scale 1.7 --out cal1.png   # two gates, open area
TRACE=inrow tools/t.sh BLOCK quad.py 14640 18190 640 400 --scale 1.0 --out cal2.png           # gate chain, loads under a VCC band
TRACE=decode tools/t.sh BLOCK quad.py 14200 13500 470 480 --scale 1.35 --out cal3.png         # NOR array
```

The matching trace files (`trace/examples/pilot.txt`, `trace/inrow.txt`) show how the
geometry is written.

## 3. How the chip is built

Silicon-gate NMOS, one metal layer, depletion loads, buried contacts.

- **Transistor**: poly crossing diffusion. Nothing else makes a transistor. Gate length
  26-29 px between the centres of the two dark edge lines the metal shots show along each
  side of the poly; drawn 18-24 px, as below.
- **How long to draw a gate row** (user decision, 2026-11-30): **to the inside of its two edge
  lines**, as most of the trace is drawn. The extracted length (`L` = channel area / width,
  `tools/netlist.py`) is then about one edge line (about 5 px) short of the edge-line spacing,
  the same amount everywhere (`tl4` run 19 measured all 33 pull-downs of its strip: 26-29 px
  apart, drawn 18-24). The simulation (`PLAN.md`, M7) uses strength classes (load, pull-down or
  pass, hold), not `W/L`; if it later needs real ratios, an offset in the extractor or a pass that
  measures every gate can be added then. So do not redraw a row only to change its length, and
  say in the notes when a row is drawn to the edge-line centres instead (`tl4`'s pair rows 4 and
  5, 27 px, are the known ones).
- **Static gate**: a VCC contact, a diffusion strip down from it, a *load*, the output
  node, then pull-down transistors to a VSS contact. The load is a poly block over the
  strip whose gate is tied to the *output* side by a buried contact (a small box,
  about 30 x 28 px, with a heavy outline at a corner or end of the load poly). That
  tie is how a load is recognised. Weak loads are long (poly block 70 wide x 100 tall
  over a 27 px strip); strong ones short and wide.
- **NOR** = pull-downs side by side between output and VSS. **NAND / AND-OR-invert** =
  pull-downs in series.
- **Buried contact**: poly joined directly to diffusion, no metal. Outputs often leave
  a gate this way and become the gate poly of the next stage.
- **Metal contact**: metal to diffusion or metal to poly, about 30 px square.
- **Pass transistor**: poly crossing a diffusion that is not on a supply; used for
  latches and multiplexers, usually clocked. Expect dynamic latches (pass transistor
  into an inverter gate) in the datapaths.
- One metal layer, so wires cross by ducking under: contact, a short run in poly or
  diffusion, contact.
- **Supplies**: loads go to VCC, pull-downs to VSS. If you cannot follow a rail to a
  known supply, the orientation of the loads tells you which rail is which. Label
  supply metal `vss` / `vcc`; all pieces with those names are joined automatically.
- Big drivers use multi-finger transistors: columns of contacts alternating with long
  gate strips. Draw each group as one diffusion rectangle and one contact rectangle
  per column; that is accurate enough.

## 4. Reading the photos

What a feature looks like depends on the shot and, in the clean shot, on whether metal
was above it. Full notes with coordinates of examples: `notes/layers.md`.

| Feature | `metal` / `metal1` | `acid` | `acid1b` where metal was above | `acid1b` in the open |
|---|---|---|---|---|
| Metal | bright yellow, grainy | gone | - | - |
| Poly | orange-brown, visible only where no metal covers it | orange, granular | salmon, sharp red outline | dark red-brown, textured |
| Diffusion | plain, dark outline | plain tan, dark outline | flat tan, dark outline | green near the die edge, **pink near the centre** |
| Field | plain | greenish | pink | khaki / olive |
| Metal contact | ring in the metal | pitted box | dark specks on diffusion; on poly a paler patch; measures greenish against its surroundings (a test that caught two false contacts) | - |
| Buried contact | small heavy-outlined box | same | same | same |

Traps, all of them real:

1. **The clean shot's colours drift across the die.** Open diffusion is green in the
   bottom rows, pink in the decode array and mauve in the mid-right array; at the top
   of the central datapath diffusion is light tan with or without metal above it and
   the olive pockets are open field. Calibrate locally: find an unmistakable
   structure near where you work (a VCC contact with its load, a row of contacts) and
   see what colour each layer has there.
   And under a wide rail: **in the clean shot field under the middle of a 50 px rail is grey-khaki**
   (about 150-160 / 133-147 / 108) and pink (about 190 / 115 / 120) only within about 12 px of the
   rail's edges, so a grey patch between two boxes under a rail's centre line is not a feature unless
   it has an edge line on every side (`tl3`'s patch (3668-3684, 4098-4112) stood "not classed" for seven
   runs for that reason; field, `tl3` run 19, 2026-11-29). The control is a stretch of the same rail
   with no edge in any shot.
2. **Metal protected a margin of about 10 px beyond its edges.** A 25 px gap between two
   metal lines shows in `acid1b` only as a thin dark bar across whatever is underneath,
   or as a narrow olive strip with a dark outline. Those bars and strips are not layout.
   Where such a gap crosses poly it can leave a dark ring that looks like a contact;
   a real contact also shows as a ring in the metal shot. **But before dismissing anything
   in a gap as such an artefact, look at the same spot in both chip-2 shots: an artefact of
   the clean shot is not there.** A buried contact in a 36 px gap in `dbus` was read as an
   artefact for a whole session; in the chip-2 shots it is an ordinary heavy-outlined box
   (2026-11-17, R24).
   Between closely spaced metal tracks (the central datapath's comparator rows) the gaps
   carry dark or green residue strips in the clean shot that hide whether a diffusion
   crosses the gap. The chip-2 stripped shot's red minus green in the gap decides (field 0
   or negative, diffusion and poly positive), best on a median composite of the slices
   (2026-11-20, `cdp4` run 3; with trap 24 on medians).
   **A dark bar under a thin metal is a margin bar only if it runs on past the features it crosses**
   (`eof` run 95, 2026-12-05, review rounds 112-114). The bar y 3700-3704 under the thin metal y 3693-3712 in
   `tr1`'s cells was read as the gap between two metals' margins; it stops at x 13990 and x 14118 and is the
   north edge of the active area under the poly columns, which made two gates 67 wide where 33 was drawn.
   Follow the bar to both its ends (`tools/eof_bright.py X0 Y0 X1 Y1 3 --layers acid1b`) before calling it a margin.
   In a 20-25 px gap between two metals the clean shot shows the same dark bar where one
   diffusion crosses the gap and where two diffusions' edges meet in it. What separates the
   two is a green strip (field) in the clean shot **and** a vertical edge line in both
   metal shots; read a control in the same gap first, one place that is certainly field and
   one that is certainly joined (`cdp3`'s cluster beside row A: field at y 8565-8628, the
   box (7935,8648) against its neighbour at x 7960-7985). Five such boundaries kept that
   cluster out of the trace (2026-11-20, `cdp3`; AMB-047).
   **In such a gap bare diffusion looks like a poly strip**: the two metals' own edge lines frame whatever lies in it. The output
   pad driver's two "turn-rounds" were drawn as poly from the chip-2 shots in the first week and are bare diffusion (`pads` run 3,
   2026-12-27; R21). What decides is the colour between the lines in both metal shots (open poly has blue under about 65, bare
   ground 75-90), against a poly and a bare stretch in the same kind of gap of the same cell (`tools/pads_r21.py`). Look for it in
   drivers whose gates lie in the gaps between contact rows.
   **At the west edge of a wide rail the clean shot has a thin dark bar wherever a diffusion crosses the edge, and none over field**
   (3-6 px, red 50-70, at the edge of the rail's protected margin: R1, x 2594-2597, at four crossings; `tl1` run 11, 2026-12-27; it is
   what made AMB-024 look open). It is not an outline (9-11 px there, with field beyond) and not a break. Chip 2's metal shot decides: a
   crossing has 1-3 px under red 96 there, an outline 8-12; and chip 2's stripped shot has red over green by 8 or more right across a
   crossing. Chip 1's metal shot does not tell them apart (up to 15 px at a crossing). `tools/tl1_r87.py`.
3. A dark line across a metal wire in the metal shots is the edge of something
   *underneath*, not a break in the metal. Likewise, bright green bands in `acid1b`
   inside the arrays are gaps of open field between metal lines, not features.
4. Tan (diffusion under metal) and khaki (field in the open) are close. Check where the
   metal is before calling a tan area diffusion. A narrow diffusion wire in the open
   may show no colour of its own at all, only a strip about 22 px wide between two
   dark edges. The stripped shots also show an etch-boundary line beside every wide
   rail, which is not a feature.
   **So do the two stripped shots with fringes (`acid`, `acid1`) beside a thin metal**: a dark line
   along the edge of its protected margin (beside thin E at x 2926-2932, over field, poly and
   diffusion alike, `tl2` run 6; along the east edge of the thin metal x 3948-3962 everywhere, `tl3`
   run 15). Where a box's own outline lies within about 5 px of it the two merge into one band of
   7-10 px, which says nothing about the box; `tl2` run 6 first drew a field gap from it (review round
   10; geometry only). Before reading such a line as an outline or a gap, profile the same x on a row
   that is certainly field and on one that is certainly one diffusion; the clean shot has no such line
   and decides within about 10 px of the metal. And chip 2's stripped shot can be darker under a thin
   metal's former footprint than beside it at one box and not at its copies (a 12 px bar at `tl3`'s
   latch C's upper tie against 2-6 px at five copies, `tl3` run 15): read the part of the box outside the
   footprint, and the same die's metal shot, before taking a wide bar there for field. Found 2026-11-29.
5. Under wide metal, `acid` shows only fringes. Use `acid1b`, and `metal1` for outlines.
6. Automatic alignment of `acid1b` is within about 1 px in random logic but only
   interpolated inside regular arrays; check it against `metal` at a contact before
   measuring anything.
   Under metal, poly over a channel is distinctly brighter (redder) in `acid1b` than
   poly over field: that is how the decode array was read, and it works elsewhere.
7. **Your eye is unreliable for repeated patterns.** In the decode array, impressions at
   2.7x of which crossings had transistors were wrong where a colour measurement was
   right. For arrays, measure (see `tools/pla_read.py`) and cross-check.
8. Poly often runs directly underneath the metal of a *different* net for hundreds of
   pixels. Metal over poly is a connection only where there is a contact.
   Where a poly line ends next to another feature, zoom to 4-6x before deciding whether
   they touch; and when the decision matters, **measure it**: a colour profile across
   the junction (`tools/px.py`; it was `tools/larr_px.py` then) settled junctions that one
   agent had judged wrongly by eye three times. Most wrong readings so far were junctions judged at too low a zoom.
   And measure at 1 px where two lines may merge: "the column's edge line and the box's frame merge into
   15 px of dark" (`tl3`'s link to `rcs_mv`'s output box, left `?D` for eleven runs) was resolved by raw
   pixels at 1 px (two thin lines with a cell between), where 3x3 means at 3 px show one band. The test
   that stands alone is the field edge line's own position: read it above and below the junction, then
   see whether there is a minimum at that x on the junction's rows (`tl3` run 18, 2026-11-29).
9. If a region will not give a consistent circuit after two honest passes, stop, record
   exactly what is established (with coordinates) and what is not, and move on.
10. **A wiring channel cannot be read from the metal shot.** Between the metal tracks of a
   channel, and directly under them, poly lines of *other* nets run for hundreds of
   pixels: a track ends on a contact, its net carries on in poly beneath the neighbouring
   track and comes back up to metal three tracks away. The metal shots show none of this
   (trap 8 at full scale). Read every channel in `acid1b`, end to end
   (`strips.py --layer acid1b`, and `classmap.py` where the colours are close), and
   account for every track end: a track that stops has gone somewhere. First seen in
   `mrach` (x 13040-13425), where half the nets change track under the metal.
   **The same holds for every poly hop under a wide metal and every bundle at a block's
   edge: a hop that looks straight at 2x may step one track.** Found 2026-11-17: `r9m`'s two
   hops under the `res_b`/`lpstb_b` metals (x 5078-5127) were drawn straight from a 1.8x view
   and each steps down one track, which had put R9's match on the wrong input of the step
   logic; `bust`'s rows all step one track at `cdp1`'s west edge (x 8215-8345). Read each
   hop at 4x or more in both stripped shots, and check that the number of rows entering
   equals the number leaving at the same order.
   **A row may step exactly one track under a rail, so that both sides fit a straight overlay.** Two of the six
   bus lines in the channel below the mid-right array's row r3 do, under one vss rail, each landing exactly on
   the next track; drawn straight from a 1x view of the clean shot they carried two wrong names across the rail
   for four weeks (`mra` run 12, 2026-12-12, review round 11: `cnt_bus_a` (old name) was `r4_b0_q`, and the wire named
   `ck_a` into the top-centre logic is `r7_b0_q`). So text-map the rail's width for every row that crosses a
   rail of 40 px or more (`tools/textmap.py X0 Y0 X1 Y1 2`: the clean shot's map, and chip 1's metal map for a
   leg's edge lines under the metal), and look at the gap beside the rail with `tools/px.py col`. R74.
11. **"Drawn once, at full length" is a claim about every crossing.** A rail or clock line
   that looks continuous through an array at 1x may be cut at each routing channel and
   re-fed from somewhere else. In the mid-right array the `ck_a` rail, the master clock
   line and line L3 are each three pieces on three nets. Look at such a line at 3x at
   every channel and row-group boundary before drawing it through.
   The same holds for a track drawn through a channel at the place it has in the other slices:
   `cdp2`'s track b of slice s3 is drawn straight across channel 2's rows (y 6340-6400) where both metal
   shots have open poly, and the metal that crosses there lies 40 px west and reaches the track by a jog
   (`eof` run 99, 2026-12-05, review round 119; R68). Read each slice's crossing with `tools/px.py row`.
   **And a metal through repeated rows that has no contact in the row you read may have it in another row.**
   Two wires of the mid-right array were drawn from 2026-11-15 as metal with one end or none ("dead", "purpose
   not known"); each had its second end in ONE row of nineteen, an arm or a contact at a pad that the other rows
   have without it (`mra` run 9, 2026-12-11: a carry-in and line A). Before calling such a metal dead or loose,
   compare the same rectangle in every row side by side (`tools/mosaic.py`) and scan both flanks for metal's
   colour in both chips (`tools/mra_strap.py --flanks`). R73.
   **Nor does a cell's master show what one instance carries.** `rdp1`'s latch cell has a thin track with no contact, placed in
   every row; in one instance of it (`r7_b0`) a bridge joins the track to the output strap, and the track's piece over the next
   comparator was in no file. A bus line "with gates and no driver" was that register bit (`rdp2` run 2, 2026-12-19; `rdp1`'s review
   had not seen it). Compare the same rectangle in each row (`tools/textmap.py`). R80.
   **And a dark stretch at a pad that every column shows is not thereby the pad's ring.** A metal can end 10-16 px short of a
   pad in every copy, and comparing the copies then shows nothing odd. `cdp3`'s line f was drawn through its pad in four columns
   where a stub ends short of it (R6, 2026-12-24, review round 8); `tools/rdp2_r6.py dark` had printed the 15-31 px there as the
   ring. What shows the gap: the clean shot down the line's centre across the ring's outer side (green or khaki for 6 px or more,
   where a metal that runs onto the pad stays protected pink), and both metal shots there at 1-2 px (bare ground 140-165 in chip 2
   against 200 and more on metal). Control: a metal that certainly arrives at a pad of the same kind. R101.
12. **A line that ends in a widened foot ends *on* something.** Look at 6x for the contact
   or the turn before leaving it as a free end.

13. **A metal that lies on a poly line is not joined to it, however long the overlap.**
   The RES line runs exactly on top of another net's poly for 217 px and stops there; its
   real end is a 90 px arm to a contact one bus line over. Before calling two coincident
   lines one net, find the contact: a pad, a ring in the metal shot, the green patch in
   the clean shot. If none of the three is there, they are two nets.
   The other way round: **a poly row whose end is hidden under a metal lying on it is not another net's
   until its end is seen.** `eof` run 52's survey saw a gate row y 17682-17698 running west under `ck_out`'s
   jog metal toward the column being traced and wrote it down as another unit's row; its west 25 px lie in
   a gap between two metals, where the clean shot shows only a dark ring, and it is a branch of that column
   (found by review round 63). Before calling a poly "one wire with no tap", sample both its flanks for poly
   leaving it (`tools/eof_tee.py h|v`; `tools/eof_teeall.py` for a whole trace file) and look at every hit; the tool is an aid, not a proof (its limits are
   in its docstring). Found 2026-11-21 (R52).
   And **a metal's corner over the foot of a poly column can look like a pad with a contact**: `eof` run 67
   drew a contact at (10441,16260), where a thin metal turns over a poly column's foot, from 6-9 px dark bars
   on three sides and a bright centre; it joined two nets. What told it apart: the metal keeps its 12 px width
   (a pad widens), and neither chip-1 stripped shot has a hole there. Found 2026-11-23 (`eof` review round 81).
14. **Where a tool says a line ends, look at the end at 5x in the metal shot.** A line ends
   on a contact; if you see none, the line has turned and the tool missed the corner.
15. **Crossing fields without pads carry no taps.** In the fields where poly rows cross a
   metal bus, the clean shot's colour under the metal drifts between salmon and
   yellow-green by the row, so colour alone finds "contacts" at every crossing. A real tap
   there has a widened pad.
   Two more ways a crossing field misleads (`eof` run 74, 2026-11-29, the column x 12733-12756
   under the bottom bus field): (i) chip 2's stripped shot can render a poly column pale and
   near neutral between two dark red edges along its whole length, in the gaps and under the
   metals alike (135/113-129/72-82 at the centre there), so its red minus green reads "hole"
   at every crossing and decides nothing; the two chip-1 stripped shots, each with a certain
   contact of the same poly as the control, are what decide. (ii) A residue blot on chip 1's
   clean shot over a crossing is read in chip 2's two shots.
16. **A metal that runs up to a pad's ring is not thereby on the pad.** A second line can
   pass a pad at minimum spacing, turn a corner there, and lie on the poly that leaves
   the pad, so that at 3x it looks like the pad's own line going on. Tests: (a) start
   `tools/follow.py` on the pad's *own* metal: it stops at the pad if the other metal is
   separate; (b) profile along the line through the pad centre
   (`tools/tla_tracks.py --half 1 --gap 3`) and compare the dark stretch on that side with
   the ring on the side where the pad's own line arrives (found: 24 px against 10);
   (c) a "T" whose stub ends flush with the edge of the crossing line is a corner.
   Found 2026-11-16 at (7577,5262), after two commits said two nets were one.
   `tools/padjoin.py` lists the contacts where the trace has this shape.
   The follower's default `--gap 24` is itself enough to jump from a pad to a line that
   passes 24 px away (found 2026-11-16 at (7467,4782)): where its output turns a corner
   within 30 px of a pad or contact candidate, check the corner with a brightness profile.
   **Dim is not a colour**: a stretch between a metal's end and a pad's ring that reads as
   "dim metal" in the red channel (130-155: `tools/textmap.py`'s metal columns and
   `tools/tl5_tracks.py` show red only) can be open poly. Before calling a stretch beside
   a pad dim metal, read its green and blue in both metal shots (`tools/px.py row`): open
   poly is orange (chip 2 about 151/104-122/51-54, chip 1 132-146/59-80/43-45: green under
   about 125, blue under 55), metal yellow (187-203/152-174/64-81); and the chip-2 stripped
   shot's pale metal ghost ends where the metal ends. Test (b)'s length said the same at
   (8424,17908) (33 px without metal against 17 px for a ring) and was explained away.
   Found 2026-11-20 by a reviewer (`eof` run 18; R47).

17. **A join the extraction reports is only as good as the geometry on its path.** When
   two named nets become one after new geometry is drawn, the message "carries several
   names" says that the drawing connects them, not that the chip does. If any item on the
   path between the two labels carries a `?`, or was placed "by analogy" or "from one
   view", the join is an assumption and must be written up as one, and the names must not
   be merged with `tools/rename.py` until the uncertain stretch has been read in a second
   shot. Found 2026-11-16: `tc1_i` and `ras_o0_alt1` had been merged across 250 px of
   `?P`, reported as a result, and were two nets.
   `tools/unsure.py` lists every net whose labelled pieces are joined only through `?`
   items; run it before writing up a join.
   And **a buried-contact box drawn wider than its outline joins whatever poly touches the
   rectangle, without the uncertain piece**: in `tla` run 5 (2026-11-28) a `B` reached 8 px over a
   poly foot drawn `?P`, and `tools/unsure.py --equations` called the new equation FIRM until the
   box was drawn to its outline. Where an uncertain piece meets a box, draw the box to its outline
   (R32(d)).
   Nor does **the width and shape of the dark band between a poly end and a box's centre** (12 px, a
   shoulder outside, the deepest line next to the centre) show that the poly enters the box: `tl3`'s
   upper tie box of the pair has the same band on its west side, where no poly enters (`tl3` run 14,
   2026-11-29, from its reviewer). What carried that join was the band's hue against a gap that holds
   field, and that there was no room for a separate poly end with an outline of its own (AMB-030).

18. **The text tools are right under metal and wrong in the open.** `tools/classmap.py` and
   `tools/railprof.py` call open poly "dark" and open field "diffusion", and do not tell a
   channel from poly over field there. In an open gap, decide in the chip-2 shots, where
   poly is orange. Found 2026-11-17 in `amr` (re-read item R16). `tools/wl_open.py` and
   `tools/wl_edges.py` do this (section 2). R16 at eight blocks (2026-12-22/23) found no connection
   wrong and resized about thirty shapes: pull-downs drawn only to the rail's width that run 20-33 px further
   in the open, and load plates cut off, or run on, at a metal's margin.
   **Along a rail, `railprof.py` calls field "diffusion" too** (`eof` runs 32 and 35, 2026-11-21): it called
   y 15633-15646 under the rail x 7295-7340 diffusion where the clean shot is greenish (127-130/130-159/87-105,
   against the tan of diffusion, about 185/168/125) and the box's real edge is a dark line in both metal
   shots, and it called 145 px of open field north of a unit "diffusion, dark 100%" (`tools/opendiff.py`
   and `px.py pt` settled it). A box's end, or a unit's extent, under a rail is not taken from
   `railprof.py` alone. Neither reading joined anything.
   Likewise it calls a pale stripe along a rail's centre "diffusion" where the ground under the rail is
   field: y 3019-3041 under `tl5`'s rail RC (a khaki stripe at x about 5098-5112 in the clean shot, pink field
   at x 5092, 5118 and 5130; `tl5` run 7, review round 7) and 25 px under the VSS rail at (8700-8745,
   17347-17372) (`eof` run 125, review round 148). Both were caught by review; geometry only.
19. **The metal test misses thin metal.** The follower's test (R > 177, G > 128) does not
   see thin, dim lines (under about 16 px): it reports breaks or no line at all. For those,
   profile along and across the line and compare with a known stretch of the same line.
   Found 2026-11-17 in `rde` (R17).
   Nor is width a protection: a metal of ordinary width (about 26 px) that lies half over
   a poly column reads as two dim halves with a dark line between (the poly's edge), and
   each half fails the test (`tools/follow.py` and `tools/eof_mrun.py` report no metal for
   215 px south of the pad (8592,15168), where both metal shots and the clean shot's pink
   protected strip show one). Found 2026-11-19 (`eof` run 15; R17).
   Nor does the centre-line test help there: `tools/tl5_tracks.py v` tests a strip 7 px wide on the
   centre line and lost `eof`'s thin metal x 4597-4613 for 116 px where it lies half on a poly column,
   and another for 47 px. It did the same on a line drawn 7 px off its body (125 px "no metal in both" on all
   eight c lines of `rdp3`'s row RC, 2026-12-23). Test the whole width first (`tools/tl3_thin.py X0 X1 ... --thr 150`), or the
   clean shot's protected colours across the track (`tools/px.py row Y X0 X1 3 acid1b` at three heights:
   tan and cream where the metal was, open ground beside it); the centre-line test then says where to
   look. Found 2026-11-21 (`eof` runs 39, 41).
20. **A contact at low zoom does not say which way a signal goes.** Whether a line drives or
   receives depends on whether its contact lands on a gate poly or on a source or drain.
   Two packages called `amr`'s four outer lines outputs; they are gate inputs. Found
   2026-11-17 (R18).
21. **Bright green in the open is a large diffusion, not field.** In the clean shot a large
   open diffusion (the drain of a big driver) is bright green (118/155/90) and open field is
   khaki-brown (151/138/100); a narrow diffusion wire in the open is not green at all (trap 4).
   `tools/classmap.py` without `--open` paints the green as pale green, its colour for field in
   the open, so a class map shows a drain as empty ground. Decide in the chip-2 stripped shot
   (`acid`): red minus green is 0-4 on field and 13-17 on diffusion (`tools/px.py pt X,Y
   acid1b,acid,metal`; `tools/textmap.py --acid`). `tools/opendiff.py X0 Y0 X1 Y1` lists the
   green areas your trace does not draw as diffusion. This is about areas wider than about
   25 px in the open; the narrow bright green bands between metal lines inside the arrays are
   still field (trap 3). Found 2026-11-17 in `tc1` (run 6, after three runs of reading the
   areas beside the drivers as field; calibration table at the top of `notes/blocks/tc1.md`;
   re-read item R19).
   **In the bottom band (y above about 18550) chip 2's stripped shot does not separate the two**: red minus green is 0-4 on
   diffusion and field alike, and `opendiff.py` finds only slivers of a mottled green area of 180,000 px2 (`padring` run 6,
   2026-12-19). There the clean shot decides (diffusion about 109-137/151-157/92, khaki field 152/141/96, and an outline), with chip
   1's metal shot (red minus green 13-16 on diffusion, 25-29 on field). R82.
22. **A thin metal goes dark where it passes over a buried contact, and that is not a
   contact.** A metal about 12 px wide is dark for 35-80 px in *both* metal shots where a
   buried-contact box, or a poly's edge running lengthwise, lies under it: it looks like the
   tall ring of a metal contact, and the follower stops there. Seen at every gate of `tc1`'s
   gate columns (its Ambiguities 12, 13, 18); if these were contacts they would short the
   outputs of neighbouring gates together. A real contact of a thin metal has all of: a
   single bright centre about 12 px across inside a dark ring about 40 px across, in both
   metal shots; a green hole inside the pad in the clean shot; the metal widened into a pad.
   The pass-over has none: the clean shot under it is protected tan with no green hole and no
   pits, the metal keeps its width, and the darkness is a lengthwise bar with half-bright
   flanks. Measure with `tools/textmap.py` against a known contact of the same metal nearby
   (its docstring gives two). Do not draw a contact from the darkness alone, and do not take
   the follower's stop there as the line's end (trap 14). Found 2026-11-17 in `tc1`, where run
   2 had taken one for a ring gate's contact (re-read item R20).

23. **A gate poly that runs on past its diffusion is not a dead end until the clean shot shows
   field on both sides of it.** In the data bus column the L arm of each input inverter's gate
   runs under a metal and lies on a diffusion there: a second pull-down. Compare the arm's
   colour under the metal with a gate band under a rail (240/171/120 against 196/144/100 for
   poly over field). Found 2026-11-17 in `dbus` (AMB-004 changed, R25).
24. **Medians over copies under different metal blur what differs.** A cell whose copies lie
   under different metal (or none) reads best on per-group medians (`tools/ral_comp19.py
   --groups`); `ral`'s inverter 1 failed three passes on the mixed median and was read at
   once on the groups. Also: pass transistors on a land that widens under the gate are wider
   than the strip (`rdp3_lat`'s was 34 in the trace and is 70: R22), and a pull-down under a
   rail can continue as a separate patch on the rail's other side (R23). Found 2026-11-17.
   Also, the other way round: a cell that will not read in single rows may read at once on a
   sub-pixel-aligned median of its copies (`tools/cdp1_sr.py`). But a median over rows flattens a
   narrow colour step: a 19-row median turned the greenish fall at a tie box's edge into red equal to
   green, and the tracer read "no green" there until the review corrected it (`mra` run 6, 2026-12-01):
   read single rows too before saying a colour is absent. And a buried contact's centre does not
   look like poly from above: poly on bare silicon reads plain in chip 1's metal shot (red equal to
   green) and less orange in chip 2's, between two dark bands of 10-12 px, so a poly followed by colour
   along its centre "ends" at every buried contact it passes through. `eof` run 44 read two polys, each
   through a box, as one open column 390 px long "with dark lines across it". Control: the box
   (14536,14941). Found 2026-11-21 (`eof` run 45).
   And a framed block on a poly row is not a buried contact because one sits at the same x in the same
   column: compare the interior, not the position. `eof` run 54 took a block at x 10497-10522 for the
   buried-contact box that the unit 300 px south has there and built a tie and an equation on it; its
   interior is ordinary poly (orange in both metal shots), the lower one's plain (review round 67; nothing
   had been drawn). Found 2026-11-21.
   In chip 2's stripped shot at 1 px (`tools/r9c_map.py`) a buried-contact box in the open has a black core
   line round its centre on the sides the poly does not come from and none on the side it comes from, and
   between the core line and the entering diffusion a neutral, half-bright strip about 6 px wide, closed at
   both ends: such a strip is not by itself ground between two features (`r9c` run 2, 2026-12-23; control
   `dbus`'s tie box (17555-17585, 5384-5409)).
   And **a tie box's sides say nothing by their weight about where a diffusion enters** (`tl4` runs 13-17,
   2026-11-29; R61). In the open a tie or node box shows a ring (a line as heavy as an outline, a sliver of
   4-6 px, a second line; 10-13 px in all) on its entry side and on its field-facing sides alike, and the
   north band, where the poly arrives, is the heaviest; a side that faces field can be as light as an entry.
   `tl4` run 13 first argued an entry from two weak lines, run 14 from the sliver; the reviewers found both
   on sides that face field. What shows an entry: the entering diffusion's own edge on both flanks of the
   box, with the ring's inner line in line with it or inside it (controls: the node boxes (4672-4702,
   3100-3132) and (4663-4707, 3795-3831) in `tl4`), and the entering wire's own edge line fading beside the
   box's centre rows. Where the tail is as narrow as the box there are no flanks: compare what lies between
   the tail's last plain row and the centre's first with a tail's free end nearby (one line of 8 px, field
   after it) and with a box that certainly lies on its diffusion. And before reading a tie in the open, look
   for the same build under a thin metal, where chip 1's clean shot is protected: `tools/findcell.py` with
   the load's rectangle, orientations `0,m0,180,m180`, in the metal shot and the clean shot, best hits first
   (`| head`); `tl4` found firm copies in `tla`, `tl1` and `tl3` for most of its ties (trap 27 for how much
   such a copy protects). Which of the hits lie under a metal the tool says itself: `tools/findcell.py X0 Y0 X1
   Y1 --orient 0,m0,180,m180 --layer acid --over X`, X being the centre line of the vertical metal at your box, or
   of the one that would protect it. Chip 2's stripped shot (`acid`) is the layer for it: in a metal shot a copy
   under a metal does not look like one in the open. The same command finds the opposite control, a copy **in
   the open** of a box you read under a metal (R105: whether a line beside it is the metal's or the box's own).
   Go by its two percentages, and look at each hit before you lean on it.

25. **A port is drawn to the boundary only after the boundary itself has been looked at.** A
   line still there 50 px short of the edge may end on a pad. `dbus`'s `rd_b0` was drawn
   to x 16950 and ends 40 px before it. Found 2026-11-17 (R28).
   And "runs on" written at a port is a claim about the next 100 px: `cdp4` run 12 drew a poly row
   from a pad to a port just beyond a rail and wrote "on west" from one colour profile; the row turned
   a corner at the rail's edge and was the plate of a depletion load with its tie box 80 px on, so the
   net was a gate's output, not a wire going on (two fix rounds). Before writing "goes on" at a port,
   look at a view of 150 px beyond the drawn end in two shots. Found 2026-11-21 (`cdp4` run 12).
26. **A bright centre is not a contact without the hole.** Over a buried-contact box a metal can
   show a bright centre: a round one in a dark ring under a metal about 25 px wide (`tl4`, the box
   at (4684,3420)), a small one in a dark stretch on a thin metal (`tl3`, four boxes on the thin
   metal x 4099-4111), a round full-bright one between the two dark bars of a poly row crossing
   the box (`tl3`'s latch C). None of these is a contact. What separates a real contact is the
   clean shot's round green hole in a widened pad (red minus green -5 to -16; 140-178/150-193/
   85-108 here, against 186-203/176-182/131-139 for these) and a full-bright centre about 12 px
   across. Extends trap 22, whose "the pass-over has no bright centre" is not always so. Found
   2026-11-18 (`tl4`, `tl3`; R20, AMB-034).
   The converse also fails: **a real contact need not show the green hole in chip 1's clean shot.** The pad
   (6513,7889) is vivid red-orange there with no hole, while both metal shots show ring and bright centre and
   the chip-2 stripped shot a pitted box. On a widened pad with a ring, "no green hole" does not refute a
   contact: the chip-2 stripped shot is the second look (`eof`, 2026-11-19; AMB-041).
   **Green under a metal in the clean shot is not a contact where the metal lies over the edge of a buried-contact
   box.** The box's floor, where its poly does not cover it, is vivid green in the clean shot (102-127/153-186/97-114)
   and pink in chip 2's stripped shot even under a bus line that keeps its width, and the line shows a dim lengthwise
   bar there. The control must be the same kind of place (another metal over the same box's corner), not the centre
   line of the neighbouring metal over the poly. Examples: the box (11833-11877, 18342-18386) under bus lines L3 and L4
   (a contact of L3 drawn there for one commit and refuted by review); the tie box of the clock gate g6's load
   under line B at (12034,18757) (AMB-071; confirmed by `eof` run 73). The same green also lies under a metal over plain field where the clean
   shot has interference colours ((13435,16700)). No earlier block is known to rest on this reading (`eof` run 72,
   2026-11-25; review round 86; the block's Ambiguity 228).
   **A metal over the end of a poly, or over a diffusion strip it crosses, is not in contact because the metal shots
   show a dark frame with a lighter centre.** The frame is the poly end's three edges under the line's two (28 px
   across at (11985,18757)); the centre there is dim and orange (red 117-139 in chip 2) where a certain contact of the
   same line 185 px east has red 176-220. The test that decides: **all three stripped shots through the centre, against
   a certain contact of the same metal nearby** (`tools/px.py row Y X0 X1 2 acid,acid1,acid1b`): a real contact on poly
   has a hole in each (green in both chip-1 shots, near neutral in chip 2's), a pass-over has solid poly in each. A wide
   "contact" of a line on a diffusion strip it crosses needs a ring inside the strip's outline and pits in the clean
   shot; the strip's own outline under the line is not a ring. `clock` drew two such contacts from the metal shot on
   2026-11-14/15 (line B on the clock gate g6's gate poly, line A on g6's strip), and both were absent: g5 and g6 were
   read onto the phase lines, which made AMB-062 (`eof` run 73, 2026-11-29; review round 88; the block's Ambiguities
   231, 232; R62, extended to every contact of `trace/clock.txt`).
27. **A thin metal over a load-tie or node box cannot be shown continuous from its bright body in
   these photos; record it so the tools see it** (heading narrowed 2026-11-30: it read "cannot be shown
   continuous from these photos"; what else can show it, and how far, is this trap's last paragraph).
   Over each such box a thin metal is dark for 14-55 px in both
   metal shots and the clean shot is greenish under it. Do not leave the stretch undrawn (an
   undrawn stretch is a missing connection no tool lists) and do not draw it as plain metal:
   draw it `?M` and gather the names by `@alias`, so `tools/unsure.py` and the gate list it.
   `tools/tl3_thin.py X0 X1 Y0 Y1 --thr 176 --min 8` sorts a thin metal's dark stretches: 8-13 px
   are the bars of any edge underneath, 14 px and more lie over boxes. Where one side of the
   metal lies over field, an unbroken pink protected strip beside it in the clean shot shows the
   metal was there. `tools/follow.py` running through such a stretch is not evidence (it bridges
   24 px). Found 2026-11-18 (`tl3` runs 7-10; R41, AMB-032, AMB-033).
   **A small box under a thin metal is not a contact because it shows a ring with a bright centre**
   (`cdp2`, piece `ga`, 2026-11-20; R51). A heavy-outlined box of about 20 px under a thin metal reads so in
   both metal shots, and `tools/textmap.py`'s map alone does not tell it from a contact: it is a
   buried-contact box with the metal passing over. A real contact of these wires has a 35 px pad or land, a
   green hole or pits at the centre in the clean shot, pits in the chip-2 stripped shot, and the metal
   widened into a square ring; the pass-over has none of these and the metal keeps its width (`px.py row`
   across the metal at the box and 50 px away). Two such boxes were drawn as metal contacts and found by
   the reviewer.
   **Nor is a stretch that reads bright - dark - bright along the track** (`bc2` runs 4 and 7, 2026-11-27; R20).
   A thin metal over a framed buried-contact box, or over a poly row's two edges, shows the bright - dark - bright
   - dark - bright pattern of a contact pad in both metal shots, and the box's rim can be green in the clean
   shot. It is a contact only with a hole in the box's **middle** and the metal widened into a pad.
   `tools/follow.py`, `tools/cdp4_candh.py` and `tools/cdp4_padc.py` all list such pass-overs as contact
   candidates. `bc2` run 7 drew one (`C 9421,16040`, removed by the reviewer) and read two more so; six such
   boxes lie under the one thin metal x 9552.
   And the tool's limits (`tla` runs 6, 8 and 10, 2026-11-28; R41): `tools/tl3_thin.py` takes the
   brightest sample across the metal's width, so **a 4 px bright sliver beside the metal ends a dark
   stretch early** (chip 2 only, x 2908-2911, y 4312-4334: a `?M` cut 21 px short); read
   `tools/px.py col` on the centre line at each stretch's ends, or run the tool again at `--thr
   190`. At `--thr 176` an edge bar beside half-bright metal (150-175) over a poly row's end gives
   14 px and more where no box lies beneath (9-13 px at `--thr 150`): **the rule "14 px and more lie
   over boxes" needs the look at what lies beneath.** And where a thin metal lies half on a poly
   column, one chip's metal shot can be without bright metal for 42 px while the rule (14 px dark in
   both) says firm: the clean shot's unbroken pink strip under the other half, and the other chip's
   metal shot, show the metal.
   And **that a thin metal is bright over the centre of a buried-contact box is not evidence that the
   metal is there**: an uncovered box centre is as bright (`tl3`'s `tl3_enor` copy e3, with no metal:
   138/138/70 in chip 2; e5's, under a metal leg: 148/139/71). What shows the metal over a box is its two
   edge lines running on across the box's rows and the clean shot's protected colour (`tl3` run 20,
   2026-11-29, from its review).
   And **a copy under a thin metal protects only what lies within about 10 px of the metal** (`tl4` run 17,
   2026-11-29): at `tl1`'s copy of `tl4`'s data-inverter tie, thin metal W (x 2689-2703) protects the tail
   and its east edge but not the tongue's zone or the box, which read in chip 1's clean shot as they do in
   the open. Say which columns of a copy are protected before leaning on it.
   And **what has made such a `?M` firm, and what cannot** (`eof` runs 82-83, 2026-11-30; review rounds 97-99;
   R41, R67). The rule above stands for a first tracing: the stretch is drawn `?M`. Thirty-one such stretches
   were drawn firm afterwards, each re-read at its own place and agreed by an independent review: those of three
   thin metals 13-15 px wide in the top-left logic (x 4099-4111 and x 3948-3962 in `tl3`, six each; W, x
   2690-2703, in `tla`, nineteen), over boxes of `tl1`'s and `tl3`'s builds. That is evidence about those
   thirty-one, not a finding that such stretches are pass-overs elsewhere: every other `?M` of this kind stays
   `?M` until it has had the same re-read with its own controls. What the re-read was, and where it stops:
   (a) **The metal's body is not seen over a box; its two edge lines can be, row by row, in both metal shots.**
   `tools/eof_edgepair.py XW XE Y0 Y1` (the lines' x from a plain stretch of the same metal) prints for every
   row whether each line is found; `tools/eof_gamma.py` gives a brightened view. Controls, by the same command:
   a plain stretch (both lines on every row); a box that no metal crosses (both on 0 of 61 rows); the pair moved
   sideways (`--shifts`); a real break (neither line for 17 and 22 rows running across 20 px of bare ground
   between two metals on the track x 9099, y 15839-15860). Where chip 1's metal shot does not single the lines
   out (a moved pair does as well), the reading is chip 2's alone: say so.
   (b) **A line found on a box's rows can be the box's own ring line.** Where the box under the metal is as wide
   as the metal, or its ring lies at one line's x, the test finds the box's lines as "the metal's": a pair moved
   by 2 px to the box's own x fits better, and copies of the build with no metal over them show the same lines.
   Controls: the same test on the clean shot, where there is no metal (`--layers acid1b`), and small shifts
   (`--shifts="-3,-2,2,3"`). This was so at seven of W's nineteen stretches, and for the west line at three of
   the six tie boxes under x 3948-3962. **On the centre rows of such a box no line is certainly the metal's
   own**, and the reviewer could not check one. What was used there instead, and it is weaker: the clean shot's
   protected colour over the box's centre against copies of the same build with no metal (cream
   149-172/105-143/98-125 against dark 39-60/27-31/26-31 at `tl1_ua`'s tie box); the metal's own lines reaching
   the box's outline at both ends; the metal's edge cutting the box's bright interior short in both metal shots
   (6-7 px at the three tie boxes); at four boxes the east line of the metal's margin in chip 1's fringed
   stripped shot (trap 4; re-run by the reviewer, not independently controlled). A break inside the box's own
   outline bar (8-12 rows) is not excluded by any of these.
   (c) **Neither the x of the two lines nor their spacing excludes a pad.** A pad's ring stands only 2-4 px
   further out on each side, inside the test's window (run 82's first argument, refuted by round 97); and the
   spacing (run 82's second: 19-23 px on its twelve stretches against 26-28 on the metals' end pads) is a weak
   measure: W's own end pad has 25 px or more on only 15 and 12 of 41 rows, and 21-23 across its centre rows
   (round 99). "No pad" rests on views (a pad of these metals is a square ring about 40 px across round a hole)
   and on the stripped shots. The twelve stretches of run 82 are to be looked at again for this (R67).
   (d) **"No contact" is a separate test**: no patch of a contact hole's size between the lines in the clean
   shot (`tools/eof_greenw.py XW XE Y0 Y1`, with the hole of the metal's own end pad as the control), and trap
   26's look through the centre in all three stripped shots. A green strip at a box's outline that is solid in
   the other two stripped shots is the box's edge (trap 26). **A tie box of the `tl1_ua` build reads green or
   neutral at its centre in chip 2's stripped shot and in chip 1's fringed one with or without a metal over
   it**: not a hole; the clean shot decides (red far over green there, and no block of green such as the end
   pad's 12 x 9 px).
   (e) **A fourth metal read the same way, and two cautions from its review** (`tl5` run 6, 2026-11-30; review
   round 6, no findings; R41). `tl5`'s thin metal W (`tl5_w4937`, x 5031-5045; never drawn `?M`) was read across
   the 22 places where neither metal shot shows its body for 12 px or more, and stays plain metal:
   `tools/tl5_r6_w.py` is the loop over the stretches (the metal shots, `--layers acid1b`, `--shifts`). At
   sixteen the clean shot lacks at least one of the two lines, so that line in the metal shots is the metal's
   own; the six over the three latch-top boxes are the case of (b) (the box is as wide as the metal) and rest
   on the clean shot's protected colour against three copies with no metal, the margin lines of chip 1's
   fringed shot and the brightness of the box's centre in both metal shots. Again evidence about those 22, not
   about other metals. The cautions: **an uncovered copy of the box is a control for each chip separately**: on
   `tl4`'s copy of `tl1_ua`'s upper tie box with no metal over it, chip 2 has both lines on 0 of 36 rows at any
   shift within 6 px, but chip 1's metal shot gives a pair of lines of its own (21 of 36 rows at +8 px), so
   there chip 1 rests on the clean shot and the metal shots' reading is chip 2's alone; and **a blemish on one
   chip can remove the metal's body** (38 px at (5038,3603), chip 2 only): the other chip's metal shot is the
   second look before such a stretch is called dark.
   (f) **On a dark bar where a poly row's edge lies under the thin metal, the metal shots do not carry the
   reading** (`eof` run 84, 2026-12-01; review round 100). On the 14 px at (5974, 8010-8018) and (5974,
   8746-8756) both metal shots are black and `tools/eof_edgepair.py` on them does not discriminate: a pair of
   lines moved 3-5 px fits as well or better. What carries such rows is the margin lines of the two fringed
   stripped shots (`--layers acid,acid1 --win 4`, the lines' x read on a plain stretch of the same metal), with
   the same lines across a real break as the control: there they break.
   (g) **A thin metal on a diffusion as wide as itself, and the small tie boxes** (`eof` run 103, 2026-12-05,
   review round 123). `tools/eof_hpair.py` counts the diffusion's own outline in the clean shot too, so its
   counts there do not show the metal; `tools/eof_r103_flank.py` measures where the dark band north of the
   metal begins (with the metal 3-5 px further north than the diffusion's outline alone; controls: plain metal
   over field beside it, and a bare diffusion edge). It shows the north line only, and says nothing of a pad or
   a contact. At a small tie box (a frame about 36 x 44 px round a bright spot) the metal shots alone cannot
   show "no ring": the frame is a pad's size, and `eof_hpair.py --win 8` takes its north side for a line. Chip
   2's stripped shot differs between copies of one mask feature (solid over two of four small boxes, green over
   the other two): one copy read in it does not stand for the others. And a pad taken as the positive control
   of a hole test must pass that test in the shot used (the end pad (14950,3831) fails the clean shot's
   `tools/eof_hgreen.py` and passes chip 1's fringed shot's).
   **`tools/eof_edgepair.py` reports "both" on rows that are dark right across** (`eof` run 128, review
   round 151: y 16762-16770 and 16786-16797 of the metal x 9899): such rows are not evidence, and its counts
   are read with the per-row strings beside them. **At a corner of a thin metal a continuous outer edge line
   does not show a join** (`eof` run 129, review round 152): two ends whose bright bodies are 9 px apart are
   dark on those columns too. What showed the join at (7014,16262) was the bar's width and depth against the
   same metal's bar over another poly edge and against one edge line of the metal, and the inner edge line
   stopping at the corner. For (b)'s control, `tools/eof_copies.py FILE:LINE` lists every copy of a cell's box
   with the clean shot's colour at its centre and whether a metal runs over it (`eof` run 126: eleven covered
   copies of `tl1`'s node box against seven uncovered).
   **Three cautions from `bc4` runs 12-13 and `bc1` run 8** (2026-12-26/27). (1) A row-by-row count of "a line of the metal's own" moves
   with the window and the places: the pair moved 1 px, or a 3 px window, gave runs of 12-26 rows where the first count said at most 6. And
   a line within 1 px of the metal's place is not the metal's when the box's own line stands 3 px inside it (one stretch of `bc2_e15343`:
   chip 2's pair fits the box's places on 14 of 21 rows and the metal's on 2). (2) A "brightest across the width" test must ask for metal's
   yellow, red 176 or more **and** green 128 or more: chip 1's open poly reaches 171-189 in red, with green 96-104 (x 9250-9256, y 16735).
   `tools/tl3_thin.py --thr` tests red alone; where its verdict "bright" decides beside open poly in chip 1, read the green too. (3) An offset
   between two copies fitted on the whole cell (`tools/findcell.py`) can be 2 px off for one feature of it: place the rows you compare by the
   feature compared.
   **A margin line in chip 1's fringed shot shows the metal only on a side where the uncovered copies of the box have no line** (`bc3` run 5,
   2026-12-27, review round 6; R105). At `nor17`'s tie box the east line stood on rows where the west one did not, and `bc4`'s uncovered copy of
   the build has a line at the east place on 24 of 60 rows and at the west place on none: only the west line counts there. Run the margin test
   on an uncovered copy, side by side, before you lean on either line.
28. **In the gap between a rail and a thin metal the clean shot misleads on poly and diffusion.**
   It shows a poly only as far as the rail's protected margin (about 10 px), so a gate drawn from
   "the bright band" there is too short (`tl1_ua`'s inverter gate: 12 drawn, 21 real); the far
   edge comes from the edge line in the two metal shots. A diffusion strip there shows as a dark
   red-brown bar that reads as open poly (`tl3`: 12 x 80 px taken for a vertical gate): the chip-2
   metal shot decides (poly orange with blue under 75, diffusion plain with blue 85-95). And the
   edge of a thin metal's protected margin can pass for a diffusion edge (`lc1`: a pull-down drawn
   18 wide is 38; the true edge is the dark line across the gate poly in the chip-2 metal shot).
   Found 2026-11-18 (`tl1`, `tl3`, `lc1`; R42, with R30).
   Also: in an open group of several features beside a rail the clean shot can be **inverted as a
   whole** against the other three shots (edge lines light, plain features and box centres dark).
   It reads as a 10 px misregistration between the chips and is not one (`bd1`'s latch on R4's
   match, east of its ground rail: left undrawn for that reason, then read by `eof`). Test: chip
   1's *metal* shot against chip 2's, and a contact nearby in all four shots. Found 2026-11-19
   (`eof`, piece `r4lat`; R42). Seen again east of the same rail at x 13875-13960, y 15940-16050
   (`bd1` run 5, 2026-11-28).
   It can be inverted at one copy of a build and not at another: at `tl3`'s E1 the clean shot shows the
   output box's open side as 10 px of dark, as wide and deep as a field edge, where chip 1's metal shot
   and other stripped shot show the window's cell, and the same clean shot shows the cell at the same
   build 2,213 px south (`tl3` run 21, 2026-11-29): a control of the same build is what showed it.
   And on the load-plate ties of `tl1`'s cells (`tl3` runs 13 and 16, 2026-11-29): where no thin metal
   covers the boxes, chip 2's two shots and chip 1's metal shot read them better than the clean shot,
   which is dark over the whole open group; in the open the clean shot shows the tie build with a bright
   band where the other three shots have the box's outline, and a dark centre (how that shot renders the
   build, not a shift: the two metal shots agree within 2 px); and at every tie whose box lies north of
   its plate chip 2's two shots show the band between plate and box in three parts (line, lighter stripe,
   line; 14.5 px) where chip 1 shows 12 px of flat dark. The stripe is not field by its colour; what it is
   is not decided, and a tie is not doubted for it alone.
   And a narrow feature is classed on its centre line, against controls read with the same command:
   a diffusion neck 12-15 px wide in the open (`eof`, row s1 of the left array, x 4549-4563,
   y 11816-11838) reads like open poly on a column 4 px off its centre line (red-brown in the clean
   shot, red over green by 20-43 in chip 2's stripped shot) and like diffusion on the centre line in all
   four shots. Found 2026-11-21 (`eof` run 40).
   And **the open gap between a rail and a thin metal about 50 px away reads at 2.5x as an outlined
   diffusion box** (open colours between two protected margins, closed at one end by a gate row):
   `tla` had drawn a "column just east of the rail" there on field, with a pull-down on it (x
   4052-4110 in the middle cluster; `tla` run 2, 2026-11-28; R40). A column profile up the gap
   (`tools/px.py col X Y0 Y1 8 acid1b,acid`: the same khaki without a line across, for 150 px) and
   the chip-2 stripped shot's red minus green against a real strip in the same gap (3-11 against
   14-41) tell them apart; where such a column lies in the open with no metal beside it, the chip-2
   shots show it directly (`tla` run 3). **A rail gate's box ends at a second dark line about 9 px
   beyond the rail's own edge line** in both metal shots, so a rail gate sized to the rail's edge is
   about 6 px narrow; under R1 the box's edge was a line 8-12 px *inside* the rail's edge line
   (`tla` run 4). The rail's metal, and its edge line in every shot, bulges about 10 px round a
   larger contact (R3 at (2990,3500)). And beside a rail gate the clean shot's pink (field under the
   rail's margin) next to the salmon gate band looks like more of the gate at 4x: the blue channel
   separates them (pink: blue about equal to green; salmon: blue about 50 below green; `tools/px.py
   col` down the margin). Found 2026-11-28 (`tla` runs 2-4; R40, R42, R23).
   And **inside a box in the open chip 1's clean shot is not simply inverted** (`tl4` run 16, review round
   17, 2026-11-29): at a NOR's tie it keeps a heavy line down the tail's side on the box's rows where the
   other three shots have plain diffusion, and has a bright strip where they have the ring's two weak lines;
   `tl3`'s copy of the build in the open reads the same. Compare it with the same build in the open
   elsewhere before reading anything from it there.
   And **in such a gap of about 33 px the clean shot showed olive, read as field, over what is diffusion**
   (`eof` run 111, review round 131, 2026-12-06): both metal shots and chip 2's stripped shot show the
   diffusion, and the tracer drew field (the nets were the same). In the gap the metal shots' edge lines and
   chip 2's stripped shot decide, not the clean shot's colour.
29. **A wire is not finished where it goes under a rail or a thin metal.** A stripe of diffusion
   colour under a thin metal is a diffusion until both its ends are found (`tl3`: 170 px of tan
   beside a load strip was a diffusion wire that turned under the rail to another transistor; a
   column profile, `tools/px.py col`, shows its ends in one call). A poly stub drawn "not
   followed" under a rail may end on a unit nobody has drawn (`tl2`: `rcs_cond_inv`'s poly, 70 px
   on, is the plate of a load with its own VCC contact under R2). Look for undrawn units with views
   at 2x or more with every package's trace outlined (four views cover a 2,400 px column); listing
   contact candidates on a rail with `tools/tla_contacts.py` does not work (the grey under R2 and R3
   gives a candidate every 50-100 px). Found 2026-11-18 (`tl2`, `tl3`; R39, R40).
   A rail drawn to a round coordinate ("runs on") can stop short of a unit under its end: `bd3`'s
   ground rail was drawn to y 17380, its metal runs to y 17527, and an inverter under the undrawn
   stretch was in no package (`regs` run 5). And a diffusion drawn to a port is read on both its long
   edges first: a poly row lying against either edge with no field between makes it a drain (`eof` run
   51 stopped a band at its claimed region's edge; the reviewer found the transistor; `tools/railprof.py`
   100 px past the piece's edge shows it in one call). Found 2026-11-21.
   And the converse: **a feature is not under a thin metal until the metal is shown at that y.** `tl3`
   runs 7-8 drew three tie boxes "under the thin metal x 3948-3962, tail in the gap" from a heavy dark box
   at about 3x; they lay 15-25 px off, in the open, beside a metal that had not begun (it starts at
   y ~3606), and the notes had the node's strip passing under it where there is none. Test the metal at
   that y first (`tools/px.py col` down its centre in both metal shots). They were `?` items joining the
   same nets (`tl3` runs 16-17, 2026-11-29).
   And **a diffusion can leave a contact box as a tongue under one thin metal and turn as a 12 px neck under the
   edge line of the next** (`mra` run 5, 2026-11-30, found by its review round 1; R66). In the counter bit cell
   the far side of the slave's hold device had been a free end since 2026-11-15 (R9); it is one diffusion with
   the node south of it (`_q_buf`): a tongue of line C's lower box west under line B (D 12296-12355 x
   10114-10130) and a neck (D 12293-12305 x 10126-10156) down the west side of a tie box, under line A's east
   edge line. Run 3 saw "more diffusion under line A" and left it; run 5 took the neck's tan under line A's
   margin for the corner of the node below. What found it: a profile along the row through the box's centre, out
   past both neighbouring metals, read in the clean shot's protected colours (tan against pink), and the one
   copy of the cell over which that metal does not run (`ur`'s `sl0`; `tools/cellcheck.py` on the metal shot
   lists the copies that differ). For any loose end on a contact box that lies between thin metals: profile
   every side of the box under the metals beside it, and look for a copy of the cell with different metal.
30. **Where `tools/follow.py` ends a metal is not where the metal ends.** It loses a narrow metal
   where it goes dark over what lies beneath and reports an end there (`tl3`: track A and the thin
   metal x 4101 run on); at its default `--gap 24` it runs 33-46 px past a pad over open poly and
   jumps a 25 px gap from a pad onto a wide supply metal (`tl4`; `--gap 16` ends on the pad). Read
   every followed end near a pad, a box or a wide rail with the two-chip metal test
   (`tools/tl5_tracks.py h/v`) or a view. Also: a brightness profile across a wide metal beside a
   poly row gives the metal 20 px too narrow (the metal over the row is dim; the clean shot's
   protected row decides). A wide metal over a buried-contact box fails the two-chip test over the
   whole box, as a thin one does, and then looks notched there (the VSS arm (7377-7432, 15054-15071),
   drawn with a notch by `eof` run 35; `bc1` run 6, 2026-12-27): it is whole if its edge line runs
   straight on across the box's columns in both metal shots and the clean shot's protected rows end
   at the same y over the box as over field beside it. In chip 2 some bare ground is bright enough (R 176-191) to pass the
   follower's metal test (R > 177) where chip 1 shows it dark (`eof`, `cdp1`'s slice-0 logic): check
   an arm between two metals in chip 1. And `tools/tl5_tracks.py`'s "hole" where a line has stepped
   off its track is open ground, not a pad (`lc3`'s corner bundle: four through lines each step one
   track west, and the vacated positions read as 17 px holes at (6299,9298), (6342,9341),
   (6386,9385), (6428,9428)). Found 2026-11-18/19 (`tl3`, `tl4`, `tl2`, `eof`, `lc3`; R38, R36, R26).
   **A large `--gap` passes over a real break beside a pad.** `follow.py 7147 17290 N --gap 45`
   and the same southwards were read as one metal through the pad (7144,17340); the metal
   from the north turns west 35 px short of the pad, and the 20-30 px of bare ground between
   its corner and the pad's ring is inside the gap allowance and looks like the ring. A track
   is continuous through a pad only if the metal is seen on both sides of the ring at the
   ring's edge: a row profile just outside the ring on each side. Found 2026-11-20 by a
   reviewer (`bl0` run 3; R26). And in a staircase whose arms lie on poly rows the follower
   runs along an arm past its corner even at `--gap 16` (from one line's arm onto the next
   line's track; a corner reported one track off): read such a staircase on a view and by
   cuts across each arm (`tools/busl_both.py` tests both chips along a cut), not from the
   follower's corners (`busl` run 12, 2026-11-20; nothing drawn was affected).
   **A thin metal whose centre line is dark for 80 px and which then "ends on a wide piece with no ring" has
   not ended** (`eof` run 88, 2026-12-05). `tools/tl5_tracks.py h` on `tl4_w5068`'s centre line gave 81 px and
   38 px "without metal in both"; the metal runs on 2,480 px. Look 300 px beyond in the clean shot's protected
   band, and test the metal's whole width column by column (`tools/eof_hpair.py YN YS X0 X1`, the horizontal
   form of `tools/eof_edgepair.py`): the 81 px were bars of 13, 12 and 10 px over a lengthwise edge under the
   metal's north half.
   **A metal that runs toward a pad on the pad's own line need not end on it** (`bl0` run 3 round 4, `cdp2`
   round 4, 2026-11-20; R26). A thin metal lying lengthwise on a poly column, or running toward a pad on the
   pad's own x, was taken to end on the pad; it turned away or stopped 20-40 px short, and the pad's metal
   came from another side. `follow.py` bridges the gap, and a column profile 20 px off the metal's centre
   line misses the real metal. The check: `tools/tl5_tracks.py v X Y0 Y1` (or `h`) on the metal's own centre
   line over the last 60 px before the pad's ring, and a row profile across the pad on each side to find
   which side the metal arrives from.
   **The follower runs from a wire's end pad onto another wire, and stops at some corners** (`bc4` runs 2-3,
   `bc2` run 10, 2026-11-27; R26). From the end pad (9554,17518) it bridged onto a horizontal metal 12 px south
   of the pad's ring and reported 400 px of route that belong to another wire; on `bc2_e15690` it stopped at a
   corner (10144,16131) whose far leg starts behind a 6 px ridge and reported the corner as the wire's end. A
   route or an end from the follower alone is a lead: look at the pad all round (trap 32) and at the corner's
   far side.
31. **A group near a package boundary that will not read may be half of a cell.** `lc1`'s cluster
   E was read three times as a free-standing gate without a load; it is the upper unit of a
   two-unit latch whose lower unit lies in `lc2`. Before a second pass over such a group, run
   `findcell` with every cell of the neighbouring packages over a region that crosses the
   boundary, and again after a neighbour merges. Likewise a port whose wire "goes on" into a strip
   nobody has drawn is not yet a source (`tl3` took the two ends of one L in `tl4`'s strip for two
   wires). Found 2026-11-18 (`lc1`, `tl4`).
32. **Look all round every pad.** A pad is not the end of what reaches it. A metal can run on
   through a pad (the follower stops at the ring: `lc1_w7170` had two pads in its run, `ck_out`
   one); a pad can carry a second poly (`lc2`'s pad (5386,8951)); a poly drawn as ending on a pad
   whose metal carries the net on can go on below the pad (`eof`: RES, LPSTB and a reset copy ran on
   south into `lc1`'s bundle); a copy's pad can have a poly on a side the master's pad has none
   (`lc2`'s turned flip-flop). After a follower stop on a pad, test the metal beyond the ring
   (`tools/tl5_tracks.py v` across the pad and 60 px either side); a pad ends a poly only if field
   is seen beyond it (`tools/px.py col` in the chip-2 stripped shot: poly red over green by 40-80,
   field under 25). Found 2026-11-18/19 (`lc2`, `eof`; R26, R43, R45).
   Test a corner's far side too: a corner of a thin metal can be a T. Run `tools/tl5_tracks.py` 60 px
   past the corner in the direction the line was travelling and in the direction opposite to its turn,
   from the line's own centre, not its far edge (`eof` run 50 began the two-chip test 14 px beyond the
   junction, on the far side of the arriving line, and missed the branch; caught by the review).
   Found 2026-11-21.
   And **each shot has its own line at a pad's exit** (`tl4` run 18, 2026-11-29): chip 2's stripped shot the
   ghost of the pad metal's edge, chip 1's clean shot the bar at the edge of the protected margin (about 10
   px out), the metal shots the ring. A line at a pad's exit that lies at a different place in each shot,
   with poly in the other shots at each place, is not a poly's end; measure the bar across the poly's whole
   width. Likewise **a dark line between a load plate and a pad beside it can be the load strip's edge under
   one poly**: a single line of 8 px with poly colour directly on both sides where no metal covers it, the
   same as the strip's other edge line under the same plate; a gap between two polys is two edge lines with
   plain ground between (16-28 px in `tl4`). `?P` items "hidden by a pad's outline" elsewhere may be of this
   kind (both of `tl4`'s were, and are firm).
   **A poly "seen and not drawn" beside a drawn box is checked for a join with a drawn poly before it is left
   out** (`eof` run 95, 2026-12-05, review round 113): the row y 3783-3802 beside gate C's foot in `tr1`'s cell
   was listed as another transistor "not read"; it is that foot run on, and its gate is a drawn net. Likewise a
   diffusion added on a reviewer's word is surveyed all round before it is drawn (the west VSS box's arm had a
   gate on its far side).
   **A poly row's flank scan covers the row's whole length, its ends included, and a "poly end of another
   net" seen beside a row's end is scanned before it is set aside** (`eof` run 131, review round 154,
   2026-12-10): gate C's row of the unit under `bc1`'s rail RL3 turned south at its west end under the rail's
   margin and gated one more transistor; the tracer had run `tools/eof_tee.py` on the open stretch only
   (x 7750-7815) and taken the turn for another net's poly end (found with `eof_tee.py h 15903 15936 7626
   7826`). No earlier block is known to be affected.
33. **Two pads on one line of sight are not thereby on one poly, and a through line is not
   straight because it is straight further on.** `ur` joined two pads 210 px apart at the same y
   across open field (it would have joined two unrelated nets), and drew the left array's through
   lines straight up from their row positions, where north of the first row they lie 10-21 px off
   and step across at y 6600-6700. A row between two pads must be seen in the open stretch (its two
   edge lines in the metal shots, or poly colour in the stripped shots); a line near a block's edge
   must be measured there (R36). Found 2026-11-19 (`tl3`; R44).
   Likewise **two metals on one track position, end to end, read as one track when sampled
   coarsely**: in the bottom-centre logic the track x 9099 is a bus line's metal down to
   (9098,15827), where it turns east, and another net's metal from a corner (9097,15870) on south,
   with 20 px of bare ground between; `tools/eof_mrun.py row` at every 100 px gives the same x at
   every cut and `tools/follow.py` jumps the gap. A long track is one metal only after a continuous
   two-chip test along all of it (`tools/tl5_tracks.py v`), and every stretch of 20 px or more
   without metal is looked at. Found 2026-11-20 (`eof` run 21; R44, R36).
   And **a line drawn at 1x through a pad can be two metals that meet at it**: `trunks` drew "ck_out #2" as
   one metal x 10441 through two pads 70 px apart ("contacts on it"); they are the ends of two metals with
   40 px of open poly row between, and the line joined a NOR's output to its own input (caught only when the
   gate was drawn and the extraction showed the short). In the bottom-centre logic a track position is
   reused wherever a line ends: `eof` runs 55-62 met six places where two metals lie end to end 12-40 px
   apart. Before drawing a metal through a pad or past another line's end, run the two-chip test across
   it. Found 2026-11-22 (`eof` run 55; R53).
   And **a knot hides a break**: `cdp2` drew the row y 6845 as one poly from the pad (7335,6845) to the
   pad (7987,6845), from a view of about 3x, straight through a knot where a vertical metal's margin hides
   12 px of field (x 7835-7847); it is two rows on two nets, one turning south under the metal and one
   arriving from the north beside it. Where a row passes under the edge of a metal in a knot of turns,
   read it at 4x in all four shots and measure the row across the knot (`tools/px.py row`, against the
   rows above and below at the same x). Found 2026-11-24 (`busl` run 19; R54, R55).
   And **a gate band drawn on to a pad at its own height**: `bd2` run 2 drew row 3's lower band
   (`wr_data_sel`) on east into a pad 70 px beyond where the band ends, across 26 px of open field
   (x 16226-16252), because the pad lay on the band's line and the band "had to" reach the thin metal
   there; the pad is another inverter's output, and the join put the wrong signal on the address strobe
   latch's stack. Measure the open stretch (`tools/px.py row`) before drawing a band to a pad. Found
   2026-11-28 (`bd2` run 5; R57, R58).
34. **A row that lines up with a poly beyond a rail's edge is not thereby the same poly.** In
   `lc2`'s west cluster the gate rows end at the rail's east edge and a different poly (the gate of
   a pull-down east of the rail) starts 20-30 px further on, in line. At 2.8x they look like one
   row: look for the field stripe between them at 5x in two shots. And in the chip-2 stripped shot
   dark edge pixels read near zero in red minus green, like field: a "field gap" under about 10 px
   measured that way between two dark lines is evidence of nothing. Found 2026-11-18 (`lc2`).
   Nor is one read from `tools/textmap.py --acid`'s fourth map, which shows every edge line as `-` or `0`:
   `tl1` run 7 (2026-11-29) read "a field gap of 7 px between two polys" from two such columns at a force
   tab; it is one poly over a diffusion edge (caught by the reviewer before it was drawn).
35. **A load's plate is not always beside its output: follow the plate's poly to its tie first.**
   In `lc2` a load sits under another net's landing pad, 100 px from its own output, its gate round
   by a long poly over field. A W/L like 14/175 is itself the warning that a plate has been misread.
   Also: a "ring" in the clean shot in the open gap between two metals can be an artefact (absent
   from both chip-2 shots and both metal shots): check a ring in a second chip before calling it a
   buried contact. Found 2026-11-18 (`lc2`).
36. **A bright stretch of a thin metal between two dark bars, with a greenish patch in the chip-2
   stripped shot, is not a contact**: it is what a 20 px diffusion band under the metal looks like.
   Likewise `tools/tl5_tracks.py`'s "hole" lengths under the middle of a wide rail are the
   diffusion itself (a node 55 px long read as a 55 px contact). A contact has a ring and a pad or a
   hole; under a rail compare with a known contact of the same rail by `tools/textmap.py`. And a
   rail that seems to end at a dark bar may go on: two bars 20 px apart can be edges beneath it
   (`tools/railprof.py` past it). Found 2026-11-18/19 (`lc2`; with traps 22, 26).
   **One such "contact" outlived that review, and it was the same picture** (`eof` runs 78-79, 2026-11-30; Re-read
   item R65): `lc2`'s contact (5622,8910) of latch B's data metal on the output box of an inverter, kept as "a pad, a
   cream box, a pit" (a bright spot 8 px wide in a dark ring in both metal shots, a green patch beside an orange blob
   in chip 2's stripped shot) when four contacts beside it were removed. It joined latch B's data to the ripple
   counter's clear, and as extracted `lc_step` and `ral_stb` could then never pulse. What decided it was not the box
   itself but **the same build elsewhere under the same metal**: `lc3`'s two boxes of that build lie under the same
   thin metal 428 and 521 px south, are the same picture in all four shots (`tools/findcell.py`, a mosaic of the
   copies) and are read without a contact; contacts on all three would short a node to its own inverse. With it, all
   three stripped shots through the centre against a certain pad of the same metal (`tools/eof_map5.py`); but a "no
   hole" test wants a control of the same kind (a pad on poly barely separates from a metal-to-diffusion contact: red
   over green 3-13 against 17-28 at `lc2`'s box). So: a contact of a thin metal on a small diffusion or buried-contact
   box is compared with every copy of that box's build before it is drawn.
37. **A second copy of a cell may be folded, and its pads then sit a track off.** `lc3`'s counter
   stage B0 is `lc2`'s flip-flop with its two halves in different columns: `tools/findcell.py`
   finds each half (0.89, 0.71) and the whole cell only weakly (0.52-0.56). The halves' gates are the
   cell's, but every row END differs (pads one track further east, two end pads absent, an output
   leaving south instead of west). When a full-cell hit is weak, try the cell's halves, and then
   read every row end rather than trusting the half's lines (with trap 32). Found 2026-11-19
   (`lc3`); no earlier block is known to be affected.
38. **A band between two gate rows in an open gap beside a rail cannot be classed by its colour,
   and not from one row.** In `eof`'s column B the bands between the gate rows in the 35 px gap
   between the rail and a thin metal (x 8742-8777) have field colour in the chip-2 stripped shot
   (red minus green 2-11, against 19-25 for diffusion in the same gap) and in the clean shot, and
   are read as diffusion from the edge lines: no diffusion edge crosses the gate rows there in
   either metal shot (a real edge under a poly dips to red 50-65 in chip 2; these rows stay at
   152-186), and where a diffusion boundary does run along a poly edge the line is doubled (9 px
   wide against a single line). Profile along each row in both metal shots (`tools/px.py row`): if
   no edge line crosses the row between the two metals' own edges, the diffusion under the rail
   runs on through the gap and the bands between the rows are diffusion too. Read from colour, each
   stack had two fingers and a clear lay in series with an input (drawn so twice and passed by two
   review rounds). And a narrow band (about 10 px) between two poly edges has a greenish north
   flank and a reddish south flank in chip 2's shots, so a single `px.py row` through it reads
   field on one flank and diffusion on the other: measure the whole band, or the same flank of
   each (`tools/eof_patch.py`), **with a control**, a band of the same height that is certainly
   field between the same kind of edges nearby. Found 2026-11-20 (`eof` runs 16 and 23, both by
   reviewers; R46, R49; AMB-043; with traps 4 and 28).
   `tools/eof_band.py h|v` does this measure (the band's own rows only, and a control band). Two
   more points from its first use (`eof` run 24, 2026-11-20): a patch that takes in two rows of the
   poly beyond the edge line moves a band's value by 3 to 8 units; and **a poly's own colour in the
   open does not say what lies under it**: on the centre line, poly over field and poly over active
   area of the same unit do not separate in chip 2 (metal 165-176/115-118 against 170-185/121-135).
   What decides a gate's extent is the edge line crossing the poly, and the diffusion against both
   of the poly's edges.
   Likewise **a gap of about 26 px between two thin metals can hold a poly column**: in `bc2`'s rail column
   (`eof` run 64) a latch node's "stub" turns north as a poly column x 10456-10470 between the metals x 10441
   and x 10476-10492 and is a gate of the next unit. The clean shot shows it dark red where field is olive;
   `tools/px.py col` down the gap in both metal shots shows orange without a break, against plain ground
   between the rows. Read every such gap before calling a row's end a stub. Found 2026-11-23 (`eof` run 64);
   no earlier block is known to be affected.
   Where a rail lies over the stack (`tl5` run 7, 2026-12-06), the stack's west edge shows as a second line
   8-12 px inside the rail's own edge line on the stack's rows and is absent on the rows where a node does
   cross the gap: that pair of readings decides the gap without the gap's colour.
39. **A long row under rails and tracks is not poly because it is pale there.** In the clean shot a
   diffusion wire and a poly row are both pale under metal, and at 1-2x a row that crosses a rail
   field looks like every poly row beside it. The row y 14105-14122 in the left array's left column
   was drawn as poly with a port at each end; it is a diffusion wire that ends on a buried contact in
   the west and is one piece with a contact's box in the east. Read one open stretch of every such
   row: chip-2 metal shot poly orange (blue under 75) against diffusion plain (blue 85-95), chip 1's
   metal shot the same (green under 95 against 114-125), clean shot red-brown against green; and
   under a rail compare with a known gate band (salmon, 222/168/119 there) and a known diffusion
   (tan, 206/170/134). A row's layer decides what its ends are (a pad or a buried contact, a contact
   box) and what a poly crossing it would be (a transistor). Found 2026-11-20 by a reviewer (`bl0`;
   R50).
   Numbers under a rail's metal (`rdp1` run 2, 2026-12-17): in the clean shot red over green is about 23 for
   diffusion and about 50 for poly (`tools/px.py pt X,Y acid1b --r 2`); always beside a certain poly row.
   `wr_r3`'s row (y 6391, x 13320-15442) had been drawn as poly from a 3x view since the first week and is
   diffusion with a buried contact at its end, found by the reviewer. R78.
   **The limit of that test** (`rdp3` run 6, 2026-12-27): under one rail a poly row can be dark red-brown with yellow, olive and vivid red
   blotches in the clean shot where the same row is salmon under the next (the rows y 12831-12961 under the supply rail x 14364-14418: red minus
   green anywhere from 30 to 134). There blue decides (poly under about 119, diffusion 122-142), with chip 2's stripped shot, which has them
   orange; and a row is placed under a rail by its two edge lines in the metal shots, not by the clean shot's colour (`tools/rdp3_r74.py`).
40. **"Nothing is undrawn here" holds only inside the cuts it was made from, and a poly-colour mask of the
   chip-2 stripped shot finds rows that are not there.** `busl` run 15 (2026-11-21) said the main part of
   the left bus field had no undrawn signal track; its column cuts began at x 4800 and its row cuts at
   x 5030, and run 16 found a thin track at x 4780, on the region's boundary. State the cuts with the
   claim, and cut to the region's edges. And under a thin metal over field the chip-2 stripped shot reads
   red over green by 9-41 (the metal's ghost), which a mask of "red minus green of 20 or more" takes for
   a poly row; the clean shot decides (pink, about 181/121/119, against salmon, about 217/166/113, for poly
   under metal). The mask gave run 15 a "poly row y 10560" and a patch at (6021-6057, 10704-10727) that
   are ghosts. The check that works is by the metals (`tools/busl_mdrawn.py`: each metal along a cut and
   the trace item that covers it) and by views with every trace outlined. No earlier block is known to
   rest on such a mask.
   Nor does a sweep of views with every trace outlined find **a buried-contact box under a signal
   metal of ordinary width**: there it is a dark ring with a bright centre about 8 px wide on the
   metal (traps 26 and 27 warn against calling it a contact, not against leaving it out), and its
   outline can pass for a diffusion edge. `tla` run 12 swept its rails and reported nothing undrawn;
   the box with a poly tab on node N of `rcs_n4200`'s unit (3046-3084, 4191-4213), under the 34 px
   metal `rcs_cond_inv`, had been missed by that sweep, by `tl2` and by five earlier runs, and was
   found by review round 16 of `tla` run 14 (2026-11-29) by comparing the unit with its copy 779 px
   north, whose box lies in the open. For each drawn box-with-tab of a cell, look at the same place
   in every other unit of that build, also under a metal (`tools/px.py row` through the box against
   the reference row; R39).
   The ghost shows **beside** a thin metal too (`tl5` run 4, review round 4, 2026-11-29): chip 2's stripped
   shot is red over green by 47-76 on plain ground in the 10-15 px just east of a thin metal's ghost
   ((5054-5060, 3474) beside `tl5`'s W), so orange there is not evidence of poly; the two metal shots decide
   (blue under about 62 on poly against 72-91 on ground). And that shot has a line along a thin metal's edge
   that crosses whatever lies under it (field, a poly arm, a poly row): a line there is a poly's end only if
   it is absent over field beside it (`tl4` run 17).
   `tools/textmap.py --acid` map 4 likewise reads `F` (poly) on chip 2's ghost of a 25 px gap between two
   parallel metals (`eof` run 110, review round 130, 2026-12-06): both metal shots show bare ground there.
   And a cell search is a cut too: `tools/findcell.py` with a region that stopped at y 17150 hid the third
   unit of a family under one rail (`eof` runs 111-112); search a rail's whole length for a unit's family.
41. **A branch of a thin metal can hide under one chip's blot, and the tests that look along a wire say
   nothing of an arm leaving it.** `eof` run 120 (2026-12-07, found by review round 141) drew the thin metal
   y 6717 straight through x 5300, where `tools/follow.py` had printed "wide from 5300,6720 to 5302,6720" and
   `tools/tl5_tracks.py` "chip 2 fails 5287-5312"; the tracer read both as a blot, because chip 1 was bright
   there. A blot it is, but it sat on a T: `lc1`'s metal of `rst_b` joins from the south just below it, so
   `sl_gab` (old name), `cdp2_w6845` and `rst_b` are one net. What would have caught it: `tools/ports.py --near` along the
   wire (`lc1`'s port line 185 px away said its metal "turns east" at y 6720), and a look across the wire at
   every place a follower reports "wide" or one chip fails (a `tools/px.py` column a few pixels off each
   flank, or `tools/eof_tee.py` on the metal's flanks). `tools/eof_marm.py` scans a file's thin metals for
   such arms, but finds only 2 of the 4 T's it takes from all trace files (it misses an arm dimmer than its
   host and most contact tabs, and says nothing where the wire's body is dark): a hit is a place to look at,
   "none" proves little. It also prints segments drawn 4 px or more off their metal's body; a flank or
   contact test run on such a centre line tests the wrong pixels. Re-read item R69.

42. **A poly leg that "ends free" beside the end of a diffusion may end in a buried contact.** The counter
   cell's node b (`mra`, 28 copies with `ur`'s) was drawn from 2026-11-15 as a poly leg ending free over field
   beside a tongue of the row's vss box, "purpose not known". `mra` run 7 (2026-12-10) read it so again: the
   tracer took the box at the leg's foot for the plain end of the tongue, and the one dark band of 8 px
   between poly and diffusion for two outlines side by side. It is a tie box (`B 12775,10335:12803,10356`,
   found by review round 4): its east line lies on the leg, so node b is vss and the transistor the reset
   gates pulls the master node to ground. What shows it: the leg's edge line 20 px above the foot runs into
   the box's line with no field between (`tools/px.py row` through the leg above the box and through the
   box's rows), while on the leg's other flank field is seen. So: **a poly that ends beside the end of a
   diffusion with one dark band of 8-10 px between is a tie until field is seen in the band**; two outlines
   with a gap between them are wider and have ground colour in the middle (trap 32). The overlap inside such
   a box is not seen (poly cannot be told from the box's own line in the 8-12 px where it enters), so the
   box and the poly are read at their place against a firm tie of the same cell. Re-read item R71.

   The other way round, a tie need not show everything a good tie shows: the fade of the tail's edge line beside
   the box is absent at `lc2`'s AND-OR-INVERT, whose tie stands on other grounds (`lc2` run 11, 2026-12-12).
   **The same holds for a diffusion that ends at the edge of a cell**: the top arm of the counter cell's outer
   diffusion ends there in `mra` and in four rows of `ur`, and in `ur`'s five scan line counter rows runs on as a
   neck to a reset pull-down that the cell does not have (`ur` run 4, 2026-12-12). After placing a cell with
   `@inst` in another array, look 40 px past its edge at every copy. R75.

43. **A cell copied as text from another block keeps the marks its source had that day.** `rdp2_xor` was copied
   from `rdp3_xor` with a `?D` that the source settled soon after; the copy kept it for a month, and 90
   equations depended on it (`rdp1` run 2, 2026-12-17). Place another block's cell with `@inst`; where a cell was
   copied, its comment names the source: compare the `?` items of the two before reading anything anew. R77.

44. **A load whose gate tie is hidden is not tied at the plate's nearest corner because it must be tied
   somewhere.** In `cdp2_cmp` and in `shm`'s three gates `?B` ties had been drawn where a dark structure touches
   the plate, as "the only way it can be a load"; none was there (`cdp2` and `cdp1`, 2026-12-17). One was a
   buried-contact box at the far end of the plate's own poly, one the box at the end of a diffusion arm that
   "has no other purpose", three were boxes on the plate's north edge. Where a guessed tie stands beside an unexplained arm or a
   gate poly with a free end, look there first, then round all four sides of the plate. The net is usually the
   same, so nothing warns you. R79.
45. **A dark bar exactly in the gap between two metals is the gap, and a poly "tied to nothing" has a tail.** The input
   protection cells were read from 2026-11-15 as a poly frame with a spine, a comb of buried contacts and the pad arriving in
   poly, the gate's tie unknown. The spine was the dark gap between two metals, the comb the node's diffusion between the plate's
   fingers, the pad's strip diffusion, and the tie a poly line that runs round the cell, 150 px from it, to a contact under the rail
   (`padring` run 2, 2026-12-17; AMB-005). Before you draw a gate as tied to nothing, follow its outline all the way round. And a
   thin metal that crosses a poly line has four edges round a bright square: the look of a contact without one
   (`tools/padring_hole.py` is positive there): ask for the hole in the clean shot and a widened pad. The cells read that way are
   corrected; no other block is known to be affected.
46. **A band too narrow for a gap is not proof of a join.** A poly end, 4-6 px of field and a diffusion's edge, two nets for
   certain, fit in 11-12 px by the same measure that gives 11-13 px at a buried contact (`larr` run 6, 2026-12-19, review round 7: the
   carry-in poly beside line H's stem, 40 px from the box in question). Width can refuse a join (22 px, three lines), not make one.
   What does: field's own colour, or its absence, in a shot that shows it at 1 px, with a certain two-net junction of the same cell
   beside it (`tools/larr_hjoin.py fringe`). R81.
   **That control must pass in the shot used, at the place itself** (2026-12-26, `bc4` run 7): chip 1's fringed stripped shot does not show
   ground in its own colour everywhere. In the bottom-centre logic, along a certain field gap (x 9784-9832, y 16784-16795), its red minus
   green runs from -39 to +31 within 30 px; and chip 2's two shots have red about 1 px west of green along rows there, so every west-facing
   slope reads red. Where the control fails the test says nothing, either way. What worked there: the band's tint (green over red) in chip
   1's metal shot against the same gap a few rows on, where it is certainly field (0.63-0.75 on the box's rows, 0.82-0.95 in the gap).
   **Before you read a colour from a cut, and where no shot shows ground** (`tr1` run 5, 2026-12-27, review round 5; R104). (1) Align the colour
   planes of a row cut first: in the top-right row chip 1's fringed shot has red 0.25-1.5 px west of green along rows (none down columns), so
   the west flank of any bright sliver reads red and its east flank green. A green stripe of 3-4 px on an east flank is then not ground, and red
   over green on a west-facing one is not poly. `tools/tr1_r81.py row ... --align` fits the lag for each cut (one lag for a whole unit is better);
   or cut down a column. (2) Follow a bright sliver in the band to its end (`tools/tr1_r81.py col`): a ring's own is closed by a wall line as dark
   as the wall's core, a real gap runs out into open ground; control: a certain gap of the same unit, followed through its mouth. (3) Under a
   thin metal's margin (about 10 px) chip 1's clean shot shows ground: pink, blue at or above green, where a poly's flank has blue 0.7-0.9 of
   green; control: the same poly's far edge. Only on the rows where that poly meets the box: 15 px further on it no longer excluded ground.
47. **A gate row that "ends on nothing" under a thin metal may gate a strip the metal hides.** A thin metal covers a 26 px
   diffusion strip completely in both metal shots, and chip 2's stripped shot shows only the metal's ghost (trap 40). `tcw`'s `rst_c` row
   (y 3903-3921, ending at x 6495) was drawn "with nothing on it" for a month, and AMB-014 had ruled the pull-down out by looking under
   the rail beside it; the strip lies under `tcw_b`'s metal x 6464-6476 (`fld` run 2, 2026-12-22, found by its reviewer). What shows it is
   the clean shot down the metal's centre line, with the next thin metal as the control: tan (diffusion) where the control is pink
   (field), and the row channel-bright (247/175/130) where it is 214-224 in red under the others (`tools/px.py col`). A row that ends
   at a rail's edge "doing nothing" is the same suspect (`tcw` run 4: a second one, y 2877). R94.

**When a trap turns out to affect work already done**, add the affected blocks to the
"Re-read list" in `notes/work-packages.md` in the same commit that records the finding.
A remark in a journal entry or a report is not enough: nobody re-reads those when
choosing the next task.

## 5. The trace file

One file per block: `trace/BLOCK.txt`. The format is documented at the top of
`tools/tracelib.py`; read that docstring. In short, one shape per line:

```
@block myblock
M 14434,14880 y15300 w=52              # metal path: points, then width. xN / yN move one axis
D 14406,14898:14460,15002              # rectangle on the diffusion layer
P [ 100,100 x150 y130 x100 ]           # polygon
C 14423,14920 14422,15050 s=30x34      # contacts, one per point
B 14520,14927:14550,14955              # buried contact
N P 14328,14890 in_a                   # name the net that owns the poly at this point
?P 100,100:120,160                     # uncertain shape (drawn in yellow)
A 100,100:150,150 kind=clamp           # mark a transistor here: clamp, field (both off in
                                       # normal operation) or hold (weak always-on feedback)
@requires inrow                        # load another file (for cells defined there)
```

- Layers: M metal, P poly, D diffusion, C metal contact, B buried contact.
- Poly over diffusion is a channel unless a `B` covers the overlap. Draw diffusion
  *through* under the gate; the extractor splits it.
- A contact joins the metal over it to the poly under it, or else to the diffusion.
- Comment generously: what each group of shapes is. Someone will have to check it.
- **Names.** Label every net you can say something about (`N` lines). Use the name from
  `notes/signals.md` if the net is already there; a functional name if you know what the
  signal is (`h_eq_r0`, `wr_r6`, `rc3_q`); otherwise your block prefix and a local name
  (`lp_q3_n`), and add a row to the glossary saying what is known about it. When a
  placeholder is identified, `tools/rename.py OLD NEW` renames it in every trace file and
  note. A wire you believe is net X but have not joined to it is labelled `X_u`.
  `tools/t.sh BLOCK signals.py` lists your names that the glossary does not cover.
- **Aliases.** When your wire joins two nets that already have names, say so with `@alias CANON
  OTHER`. A net has one canonical name, and every other name on it must be an alias of that one,
  directly or through another alias (a chain `@alias a b`, `@alias b c` is accepted since
  2026-11-19: when a wire joins two nets that each have aliases in other packages' files, one line
  `@alias CANON-OF-ONE CANON-OF-THE-OTHER` in your file is enough). Where you can, alias the
  new name to the canonical name the net already has (`eofw`: `lc2` had `@alias lc1_w7170
  lc2_w8474`, so the third name went in as `@alias lc1_w7170 eof_w7777` (old name)). A net whose labels in your
  file are all aliases gives the same error when the file is extracted by itself, because the
  canonical name's label is in a file that is not loaded: put one label of the canonical name on
  your own geometry (`lc3`: `N P 5490,9429 lc1_w7170`). The renames are the refresh's (`/refresh6845`).
- **Follow tasks** (a queue row that says "follow X to its driver" or "to its loads"): a wire is
  finished when it reaches a net another package has drawn, or the edge of a claimed package's
  region, not at the first pad whose continuation leaves the neighbourhood. `tools/ports.py --near
  X,Y` on a stub's end shows whether a drawn net is near (`eof`'s gate `g7700`: each of its three
  wires was left at a port within 1,200 px, and a named net lay 350-2,500 px further on: `eofw`).
- Edge positions are uncertain by about 3 px. Draw shapes that must connect with a
  clear overlap, and shapes that must not with a clear gap (5 px or more). Slivers
  where edges nearly coincide produce warnings.
- **Resizing a shape** (user, 2026-12-26, from `busl` run 21). When a strip is split because its width changes at a
  poly's edge, begin the wider piece clear of the poly: 2 px of it left under a load's gate make the channel wider.
  Afterwards read the transistor's W/L in the extraction (`tools/netlist.py`): `tools/sameconn.py` compares
  connections and says nothing about a size.
- Repetition: `@cell NAME tag=T ... @end` defines a cell at its master position;
  `@inst NAME dx,dy [mx=X] [my=Y] [rot=DEG o=x,y] tag=T` places a copy. A label
  containing `{}` gets the tag. **Prefix cell names with your block name.**
- Draw lines that run across many instances (rails, buses, clock lines) once, at full
  length, *outside* the cell; keep in the cell only what belongs to one instance.

## 6. The loop

0. **Try the known cells first.** Before tracing any regular-looking region by hand, run
   `findcell.py` with the master rectangle of every cell already traced, in all
   orientations. On 2026-11-16 three regions (552 transistors) turned out to be copies of
   the counter bit, the counter clock generator and the register/comparator cells. Then
   check each copy's ports on an overlay: a copy can differ from the master by one contact
   on a neighbouring track.
1. **Survey** your region at 0.5-1x in `metal` and `acid1b`. Find the rails, the rows of
   loads, the repeated units, where wires enter and leave. Write a short inventory in
   your notes file before tracing. In the arrays, first run `findcell.py` with the
   master rectangles of cells other blocks have already traced (restricted to your
   region with `--region`, orientations `0,m0,180,m180`): the latch `rdp3_lat`
   (14597 13010 14987 13280, in `trace/rdp3.txt`) and the static register bit
   `cdp1_reg` (8745 3040 9225 3330, in `trace/cdp1.txt`) recur, some upside down, in
   several rows of both datapaths. A row that matches can reuse the cell by
   `@requires`, after checking how its edges differ.
   **Write the survey to disk before drawing anything**: `cache/scratch/BLOCK/survey.md`
   (what is where, with coordinates, each measurement and the command that gave it), and for
   each piece a draft of its geometry, `cache/scratch/BLOCK/draft-PIECE.txt` (trace-file
   lines, not yet in `trace/`), which you correct there until the overlay fits and then move
   into the trace file. Images drop out of your context and a long session is compacted;
   with the survey and the draft on disk, resuming is reading two files. (The inventory in
   the notes is the part of the survey worth keeping; the scratch files are not committed.)
2. **Trace a piece** (one gate group or one cell): view at 2.5-3x with `quad.py`, write
   the shapes.
3. **Overlay**: `quad.py` again (its last panel outlines your trace on the clean shot)
   and `view.py --layers metal --trace --nofill` for the metal. Every outline should
   sit on a real feature. Inside the piece, anything visible that you have *not*
   traced should be something you can name.
   **An outline is drawn to its own line** (R102; `bc4` run 14, 2026-12-27, one error of each kind found by
   its reviewer). Beside a rail the nearest line is usually the rail's: the clean shot has no rail, so a line it
   has at the rail's edge is the diffusion's, and a row nearby without the feature is the control. A line beside
   a thin metal is the metal's unless it is there only on the feature's own rows.
4. **Extract**: `tools/t.sh BLOCK netlist.py`. Fix every error. Read the recovered
   gates: does each transistor belong to a sensible structure? A load with no
   pull-down, a gate output that goes nowhere, a transistor with both ends on the same
   net, are usually tracing mistakes. The list "unnamed open nets" must end up empty:
   each net is either driven and used inside your trace, or named as a port.
5. **Write it down** in your notes file while you still have it in view, and **ship it**
   (section 10). Then the next piece.

Finish pieces completely before starting new ones. A block half-covered by verified
pieces is useful; a block fully covered by unchecked geometry is not.

## 7. Repetition and arrays

Most of the die is repeated cells. Trace a cell once.

- `tools/t.sh BLOCK findcell.py x0 y0 x1 y1 --min 0.5 [--region x0,y0:x1,y1] [--orient 0,m0] [--layer metal|acid|acid1b] [--over X] --cell NAME`
  finds other copies of a rectangle in any of eight orientations and prints `@inst`
  lines. It can lock onto the wrong period of a periodic structure: check every
  placement by overlay.
- `tools/t.sh BLOCK composite.py NAME x0,y0:x1,y1 --offsets "0,0 dx,dy ..."` builds the
  per-pixel median over the copies, which removes dirt, residue and metal grain. View
  it with `--comp NAME` on view.py / quad.py (coordinates stay those of the master).
  Start NAME with your block name (composites share one folder). Above 4x the median
  is blurrier than a single clean shot; use it for dirt, not for fine junctions. In a
  composite the `acid` layer shows poly even under metal, because the fringes average
  out.
- `tools/rdp3_cmp.py` compares instances as text and costs no images.
- `tools/rdp3_sharp.py` (unsharp mask; three agents found it on a median composite at
  3-5x their most useful view), `tools/cdp2_pt.py` (a colour-and-speckle test for
  whether a contact is present, which reversed one by-eye reading) and `tools/cdp1_sr.py` (read the docstrings). The latter makes a
  sub-pixel-aligned median of the copies of a cell at 3-6x. The agent that wrote it says it is what made a register
  cell readable where the plain composite was too blurred.
- `--shift dx,dy` on view.py / quad.py shows another instance in the master's
  coordinates: use it to compare instances.
- `tools/t.sh BLOCK cellcheck.py CELL [--bbox x0,y0:x1,y1] [--layer acid1b]` compares each
  instance's photo with the master's and tints differences. With `--bbox` it compares
  any rectangle, traced or not, at the instance positions: a cheap way to see whether
  untraced neighbours of a cell also repeat. **Instances are not always identical**: the wiring around a
  repeated core often differs (one bit has an extra gate, the end slice differs). Look
  at every instance at least at low zoom before declaring it a copy.
- Datapath slices repeat every 390.3 px horizontally; two other arrays repeat every
  477 px vertically. Use the offsets findcell reports, not multiples of the pitch.
- Tag instances by position (`s0`, `s1`, ... left to right, or top to bottom) unless you
  have established which is bit 0 (for a counter, the carry direction shows it; say
  how you know).
- Agents working on different parts of one array numbered their slices differently.
  So that blocks can be joined, state at the top of your notes how your tags map to
  the array's **columns**, which are defined by the wide VSS rail in each slice:
  central datapath column cN has its VSS rail at x = 7605 + 390.3 N (N = 0..7); right
  datapath column cN has its VSS rail at x = 14175 + 390 N. A row with fewer than
  eight cells occupies only some columns: say which.
- A programmed array (ROM/PLA) is read by measurement: see `tools/pla_read.py` and
  `notes/blocks/decode.md` for the method and its cross-checks.

## 8. Names and ports

- Lower case, digits, underscore. Prefix your local nets and cells with your block
  name (`areg_q0`, `cdp5600_carry_{}`).
- Use a global name only when you have *traced* the connection to something already
  named, or the identity is certain from structure; say which in your notes.
  Global names so far:

| Name | What |
|---|---|
| `vss`, `vcc` | supplies |
| `clk` | the CLK pin node (after its protection resistor) |
| `clk_b` | CLK buffered, same sense as the pin |
| `ck_out` | main internal clock, NOT CLK, heavily buffered |
| `ck_a` | clock phase, high only while CLK is low |
| `ck_b` | clock phase, high only while CLK is high |
| `e_b`, `e_n` | E buffered, and its inverse |
| `rw_a`..`rw_d`, `rs_a`..`rs_d`, `cs_a`..`cs_d` | R/W, RS, CS through 1, 2, 3, 4 inverters (`_a` and `_c` inverted) |
| `res_b`, `lpstb_b` | RES and LPSTB pins, buffered, same sense as the pin |
| `ar0`..`ar4`, `ar0_n`..`ar4_n` | address lines into the decode array (rows) |
| `rsel0`..`rsel17` | register select lines out of the decode array (columns), high when selected |
| `<pin>_drv_in` | the core signal entering an output driver; the pad is its inverse (`ma0`..`ma13`, `ra0`..`ra4`, `hsync`, `vsync`, `disptmg`, `cudisp`) |

- You will meet clock and control lines whose identity you cannot know locally. Give
  them a local name (`BLOCK_phi1`), note where they enter your block, and move on.
- **Ports.** Every wire that crosses your block's boundary goes in a ports table in your
  notes: local name, layer, the coordinate where it crosses, direction if known
  (driven inside / driven from outside), and what you think it is. Draw each such wire
  right up to the boundary and label it. Blocks are joined later through these tables,
  so they matter as much as the gates.
- **The same ports, one per line, go in `ports.d/BLOCK.txt`**, which tools can read
  (expected for new work since 2026-11-17; a block traced before then gets its file when it
  is next opened):

  ```
  # NAME        LAYER  X,Y              DIR  note
  cdp1_b5_a         P      8250,3348-3362   out  R3 output; runs on under ns1..ns6 without contact
  ras_straight  M      7220-7240,4450   out  NOT b (W2 lower)
  vss           M      7943-7990,4450   -    the VSS bus turns south
  ```

  NAME is the net's name in the trace; LAYER is `M`, `P` or `D`; X,Y is where the wire
  crosses your boundary or where the drawn wire ends, and either number may be a range
  `A-B` (the wire's extent across the edge); DIR is `in` (driven from outside), `out` (driven
  inside your block), `?` (not known) or `-` (a supply); the rest of the line is a free
  note. `#` starts a comment. One line per place a wire leaves. Only ports with a definite
  place: a wire "seen going on west" stays in the notes until it has a coordinate. Keep the
  file and the notes' table in step: when one changes, change the other in the same commit.
- `tools/ports.py` reads every package's file and reports the ports of different packages
  that lie within 40 px of each other (same name or not, layers, directions), the names two
  packages both use at places that do not meet, and the ports with no partner;
  `tools/ports.py --near X,Y` lists what other packages have near a wire you are following,
  `--prefix BLOCK` only what involves yours. Run it before you name a wire that arrives from
  a neighbour, and before the review: a meeting whose names differ is a join to check in the
  photos (trap 17), not a rename to make from the list.

## 9. What to deliver

1. `trace/BLOCK.txt`: extracts with no errors, no unnamed open nets, uncertain shapes
   marked `?`.
2. `notes/blocks/BLOCK.md`, kept current as you go, with these sections. **Status** and
   **Not done** are the block's current state: one of each, rewritten at every run so that
   they are true now (not a second section, not a dated paragraph added to the old one).
   `tools/brief.py BLOCK` prints the two to whoever continues, and they are what that tracer
   reads before starting; the other sections are the record, searched when needed.
   - **Status**: what is traced, what is not, in two or three lines.
   - **Inventory**: the cells / gate groups in the region with coordinates.
   - **Logic**: for each cell or group, the recovered logic in plain equations, the
     latches and what clocks them, and what you believe the function is (keep
     "traced" and "believed" visibly apart).
   - **Ports**: the table from section 8.
   - **Ambiguities**: each with coordinates, the candidate readings, your working
     assumption, and what would settle it.
   - **Review**: the independent review (`notes/workflow.md`, step 6): date, reviewer,
     what it checked and at what zoom, what it found, what changed, what it could not check.
   - **Not done**: anything in your region you did not get to, with coordinates, so the
     next agent can pick it up without re-surveying.
3. `ports.d/BLOCK.txt`: the ports, one per line (section 8).
4. `floorplan.d/BLOCK.txt`: one line per functional piece you have identified, format
   `x0,y0:x1,y1  kind  name | description` with kind one of
   `pad io array pla logic route test power unknown`, prefixed `?` if the function is a
   guess. Example: `7600,5480:10850,5910  array  R1 register (8 bit) | written from the data bus when rsel1; feeds the comparator below`.
   These are drawn over the die photo, so make the names say what the piece *does*.

## 10. Committing, and what not to touch

- Commit and push after every finished piece with
  `tools/ship.sh "Subject line" trace/BLOCK.txt notes/blocks/BLOCK.md floorplan.d/BLOCK.txt ports.d/BLOCK.txt`
  It commits exactly the files you name and refuses a trace file that does not parse.
  Subject in the imperative, under 70 characters, saying what was traced
  ("Address register: latch cell traced and placed five times"); add a body with a
  second `-m`-style paragraph by putting a blank line and text inside the same quoted
  message if there is something a reader of the history should know.
- Work on your package's branch, in a working tree of your own (`tools/newwork.sh
  BLOCK`; `notes/workflow.md`). `ship.sh` pushes that branch; it refuses to commit on
  main. Your work reaches main only through the gate (`tools/mergecheck.py`, workflow
  step 7) after the review rounds, or by pull request. Merging main into your branch is
  fine; do not
  rewrite history that is already pushed (no rebase or reset of pushed commits).
- **A script your notes cite goes in git** (user, 2026-11-30): `cache/scratch/` is not
  committed, so a measurement made by a scratch script cannot be repeated by anyone else.
  Commit it as `tools/BLOCK_*.py` and cite that. The merge gate warns about every
  `cache/scratch/.../*.py` your notes name (check 5b); once the citations already on main
  are gone it refuses them. Images, surveys and review folders may stay in scratch.
- Yours: `trace/BLOCK*.txt`, `notes/blocks/BLOCK.md`, `floorplan.d/BLOCK.txt`,
  `ports.d/BLOCK.txt`, new tools named `tools/BLOCK_*.py`, your scratch folder; rows for your names in
  `notes/signals.md`.
- Not yours: `notes/work-packages.md`, `floorplan.txt`, `notes/journal.md`,
  `notes/ambiguities.md`, `notes/operation.md`, `PLAN.md`, `CLAUDE.md`, `claims/`, `out/`, the shared tools,
  and other blocks' notes. Do not run `tools/build.py` (`--check` is the safe form: it writes nothing), `align.py` or `prepare.py`
  except to build your own `cache/`. What you would change in those files goes into your
  pull request (the template has a place for each). If a shared tool is wrong or missing
  something, say so there (and copy it to `tools/BLOCK_x.py` if you need a variant now).
- If you find that an existing trace of a neighbouring block is wrong: record it under
  your notes' Ambiguities with the evidence. Fix it only if it blocks your work and the
  evidence is clear, as a commit of its own whose message says what was wrong and how you
  know, and list it in the pull request.
- Do not start sub-agents, with one exception: the independent reviewer of your
  finished package (`notes/workflow.md`, step 6).

## 11. What is known about the chip

Register and counter widths help recognise datapath rows (from the datasheet; not yet
confirmed in silicon):

| | Width | Function |
|---|---|---|
| R0 | 8 | horizontal total |
| R1 | 8 | horizontal displayed |
| R2 | 8 | horizontal sync position |
| R3 | 4 + 4 | sync widths (horizontal low nibble, vertical high nibble) |
| R4 | 7 | vertical total |
| R5 | 5 | vertical total adjust |
| R6 | 7 | vertical displayed |
| R7 | 7 | vertical sync position |
| R8 | 2 + 2 + 2 | interlace mode (bits 0-1), DISPTMG skew (4-5), cursor skew (6-7) |
| R9 | 5 | maximum raster address |
| R10 | 5 + 2 | cursor start raster, blink mode (bits 5-6) |
| R11 | 5 | cursor end raster |
| R12, R13 | 6, 8 | display start address |
| R14, R15 | 6, 8 | cursor address (readable) |
| R16, R17 | 6, 8 | light pen address (read only) |

Counters expected: horizontal character counter (8 bit), raster counter (5), row
counter (7), vertical adjust counter (5), sync width counters (4 + 4), memory address
counter (14) with a row-start latch (14). Each programmable limit has a comparator.

Already traced (see `notes/blocks/*.md`): the pad ring's output drivers and input
buffers, the clock block (`notes/blocks/clock.md`), the register decode array
(`notes/blocks/decode.md`, with the left-to-right order of the select columns). The
coarse floor plan is `floorplan.txt` (picture: `out/floorplan.jpg`); most of it is
still guesses from shape.

Pads, for orientation: MA0-13 down the left side and along the bottom left, RA0-4 top
right, HSYNC/VSYNC top, DISPTMG/CUDISP bottom, D0-D7 down the right side (D0 at the
top), CLK, R/W, E, RS, CS bottom right, RES and LPSTB top. Table: `notes/pads.md`.

## 12. Pace and context

- **Images are your budget.** You have room for roughly 60 to 80 of them before your
  context is full, and an image costs in proportion to its area: a 1300 x 650 view
  costs half of a 1300 x 1300 one. The first agent on a block spent most of its
  budget surveying and traced one eight-transistor cell. So: survey with a handful of
  large-area, low-zoom views, decide what to trace, then spend on tracing. Read text
  (trace files, netlist reports, notes) freely; it is cheap.
- Old images drop out of your context as new ones arrive. **Write coordinates and
  conclusions into your notes file as soon as you have them.** Do not rely on
  remembering an image.
- Expect one to two views per unique transistor. Decide which junctions matter and
  look at those, rather than paging through the region.
- **If `notes/blocks/BLOCK.md` already exists, you are continuing someone's work.** Read
  its Status and Not done (`tools/brief.py BLOCK` prints them; some notes are too long to read
  through) and the existing trace first. Trust what is marked traced and shipped (it
  extracts); re-check what is marked uncertain when you need it; start from the "Not
  done" list. Do not survey again.
- What a brief says "is known" about a block's structure is the coordinator's belief
  from a low-zoom look and may be wrong (one brief's "one unit per bit" was). Check
  it with one view before building on it.
- **When to compact or start a fresh session: right after a merge.** Everything
  is then in the notes and the trace (and the handoff's running file on disk), and nothing is half-drawn. In the middle
  of a piece a compaction loses the images and the reasoning; if one happens anyway, the
  survey and draft in `cache/scratch/BLOCK/` (section 6, step 1) are what you resume from.
- Ship often. If you run out of room, everything shipped so far is safe, and your notes
  tell the next agent where to resume.
- Your final message should be short (under 300 words): what you traced, the main
  findings, what is uncertain, what is not done, and any problem with the tools. The
  detail belongs in the notes file.
