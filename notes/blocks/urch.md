# urch: wiring channel east of the left array's counters (x 4240-4720, y 6140-10520)

Trace: `trace/urch.txt` (wiring only, no transistor). Run 1: serial work, 2026-11-16. Run 2:
2026-12-22 (Tom Seddon, on Fable), a re-read of all nine wires. Tool: `tools/urch_legs.py`. Run 3:
2026-12-28 (an agent on Fable 5.2), Re-read item R24; nothing drawn or moved. Tool: `tools/urch_r24.py`.

## Status

Drawn, extracted and joined at both ends: the nine counter outputs (`c4l0`-`c4l3`, `sl0`-`sl4`),
each from its row's poly at the array's edge (x 4244, from `ur`) by a pad, a metal track and a
second pad to a poly line that leaves east at x 4720 (`c4l#` on in `amrw`, `sl#` on in `slbus`).
`tools/openports.py --prefix urch`: 18 joined, 0 open ends. Run 2 put every leg on its metal,
every contact on its pad and every row on its poly, with the connections unchanged, and read the
wires for R44, R50 and R18 (below). **R24 is done for this file** (run 3, 2026-12-28): the clean
shot's dark rings on the poly rows in the gaps between two of the channel's metals are in neither
chip-2 shot at any of the 47 crossings read; the rows are plain poly there (section "R24": what
was read, and what was not: the wide diffusions of other packages under the lower legs). Everything else in the region is drawn by other packages
(`ur`, `lc1`, `lc2`, `lc3`, `eof`, `amrw`, `tl4`) or is field.

## Not done

Nothing is left in the region for this package (survey of run 2, below), and no re-read item
names this file with work left (R24 done in run 3 for the poly rows). Not this package's:

- R24 for the gap bars on the wide diffusions and boxes of `ur`'s, `lc2`'s and `lc3`'s units under
  the lower legs (x 4258-4431; y 8740-9010, 9140-9500, 9700-10000), which the clean shot also
  shows in the gaps x 4280, 4323, 4366: not read in run 3 (they are not rows, and not this file's).

- `ur`'s side of the nine rows at x 4244 is drawn 4-5 px south of the poly in rows u1, u2 and
  u4-u7 (the rows' centres are y 7062, 7540, 8581, 9057, 9534, 10011; `ur`'s ports say 7066,
  7544, 8584, 9061, 9538, 10015). Geometry only: the rows overlap by 15 px or more.
- `amrw`'s side of `c4l0`'s line at x 4715 is drawn at y 6157; the poly is at y 6152. Geometry only.

## The nine wires

Each bit's master output (the poly at the top of its row in `ur`'s counter cell) runs east out of
the cell to a pad with a contact; a metal track takes it north to a second pad with a contact,
whose poly leaves east. Coordinates are the drawn ones (run 2: measured, see "How it was
measured").

| Net (row) | Row (poly), y | Pad, contact | Track (metal, 16 drawn) | Top contact | Line east (poly), y |
|---|---|---|---|---|---|
| `c4l3` (u0) | 6588 | (4277,6586) | x 4279 north | (4278,6282) | 6281 |
| `c4l2` (u1) | 7062 | (4409,7063) | x 4409 north to y 6242, east | (4495,6240) | 6238 |
| `c4l1` (u2) | 7540 | (4366,7541) | x 4366 north to y 6199, east | (4536,6197) | 6196 |
| `c4l0` (u3) | 8019, then a poly column x 4283 north | (4279,7953) | from the pad east, x 4323 north to y 6156, east | (4494,6155) | 6152 |
| `sl4` (u4) | 8581 | (4431,8582) | x 4431 north to y 8173, east to x 4626, north | (4626,6628) | 6628 |
| `sl3` (u5) | 9058 | (4387,9059) | x 4388 north to y 8130, east to x 4583, north to y 6501, east | (4625,6500) | 6498 |
| `sl2` (u6) | 9535 | (4345,9538) | x 4345 north to y 8086, east to x 4540, north | (4539,6543) | 6541 |
| `sl1` (u7) | 10012 | (4302,10014) | x 4301 north to y 8043, east to x 4496, north | (4494,6587) | 6585 |
| `sl0` (u8) | 10492 | (4280,10491) | x 4281 north to y 10456, west to x 4258, north to y 8000, east to x 4453, north | (4452,6673) | 6672 |

The five tracks of the scan line counter step east together by nested corners at y 8000-8173:
five separate metals, no crossing (`o3-stair.png` at 2.9x; `tools/tl5_tracks.py h` along each
horizontal finds no stretch without metal, except on `sl0`'s the two edges of `c4l0`'s poly
column under it, x 4265-4275 and 4291-4299). The nets in the full extraction: each is the output of an
inverter in `ur`'s cell (a load and a pull-down gated by `#_m_n`); `c4l0`-`c4l3` gate `amr`'s
comparator of R3's bits 4-7, `sl0`-`sl4` gate the R5 comparator and are the channel ends of the
RA output multiplexer (`ras_straight`, `ras_shift`). So every wire here is driven from its west
end (R18: the contacts at both ends land on poly pads; the direction comes from the extraction,
not from the contacts).

### How it was measured (run 2, 2026-12-22)

- **Legs** (`tools/urch_legs.py v X Y0 Y1 --seq`, `h Y X0 X1 --seq`): the bright body of the
  metal across the leg every 10 px, in both metal shots. Bodies are 10-12 px wide; chip 1 reads
  1-1.5 px east of chip 2. Upper legs, chip 2 / chip 1 centres: `sl4` 4625.5 / 4627.0, `sl3`
  4582.5 / 4583.5, `sl2` 4539.5 / 4540.5, `sl1` 4496.0 / 4497.0, `sl0` 4452.5 / 4454.0, `c4l2`
  4409.0 / 4410.5, `c4l1` 4365.5 / 4367.0, `c4l0` 4322.5 / 4323.5, `c4l3` 4279.0 / 4280.5; no
  sample further than 5 px from the median, so **no leg steps a track** (R44; `ur`'s through
  lines west of here do step at y 6600-6700). Lower legs: `sl3` 4387.5, `sl2` 4344.5, `sl1`
  4301.0; `sl4` (x 4431) and `sl0` (x 4258) read 8 px wide and up to 6 px off where one half of
  the metal lies over a diffusion edge (`sl4`: y 8350-8575, the tongue of `lc2`'s `vss` box,
  edge at x 4433; `sl0`: the reset pull-downs' box, edge at x 4263): `tools/px.py row 8250 /
  8450 4414 4448 2` and `row 8300 / 8800 4240 4276 2` show the clean shot's protected colours
  (pink, then the edge, then tan) across the full 18-20 px at both heights. Horizontals: `sl4`
  y 8173 (run 1 had 8182), `sl3` 8130 (8138), `sl2` 8086 (8092), `sl1` 8043 (8047), `sl0` 8000
  (7997), `c4l0` 6156, `c4l1` 6199, `c4l2` 6242, `sl3`'s top 6501 (6497).
- **Continuity** (`tools/tl5_tracks.py v X Y0 Y1` on each measured centre line, the whole
  length of every vertical leg): no stretch without metal in both chips longer than 20 px. The
  stretches of 8-13 px come in pairs 14-17 px apart: the two edges of each poly row a track
  crosses (y 6281, 6324, 6368, 6411, 6520, 6541, 6585, 6672, 6716, the cell rows, the gate rows
  of `ur`'s reset pull-downs). The longer ones: `c4l2` 7038-7057, `sl4` 8561-8574, `sl3`
  9036-9049, `sl2` 9513-9524 (each the ring of the track's own pad); `sl1` 6656-6673 (18 px:
  `sl0`'s line under it, chip 1 dim on to 6688); `sl0` 8673-8691, 9149-9167, 9627-9643,
  10105-10121 (17-19 px, next item).
- **`sl0`'s track over the necks** (x 4258; y 8674, 9150, 9627, 10104; pitch 477): the tool
  reports a dark stretch of 17-19 px with a "green" stretch of 11 px in the clean shot. It is the
  diffusion neck from each cell to its reset pull-down (`ur`), 16 px high, crossing under the
  track: `tools/px.py col 4258 8650 8700 3 metal,metal1,acid,acid1b` reads bright metal over the
  neck (y 8662-8671), then the neck's south edge and the gate row's north edge merged (y
  8674-8689), then bright again; the clean shot is tan (201/164/131) over the neck, not a hole.
  No pad: the metal keeps its width (`s11-sl0-8674.png`, 4.5x, three shots). Trap 36's picture.
  Not a contact (it would short `sl0` to four other bits' slave nodes).
- **Green under a track that is not a hole**: (4301, 8530-8660) and (4258, 8460-8570) under
  `sl1` and `sl0`, and (4345, 9115-9147) under `sl2`. The clean shot turns from pink to green
  gradually along the track there; chip 2's metal shot is bright metal throughout (208-235) and
  chip 2's stripped shot plain field (143-166/120-144/80-92, as on the pink rows beside it);
  chip 1's metal shot has dim samples at the same places (a residue on chip 1). `tools/px.py col
  4301 8500 8680 8 all`, `col 4345 9100 9165 5 all`. No ring, no pad.
- **Pads** (`tools/urch_legs.py pad`): all eighteen have a bright centre of 8-12 px in a closed
  ring in both metal shots and a hole in the clean shot (89-296 px with red under green, minimum
  red minus green -25 to -72). Views: the five scan-line top pads `s4-sltop.png` (2.8x, metal
  and clean), the four 4-bit top pads `s5-c4top.png`, six cell-side pads side by side
  `s6-pads.png`, `c4l3`'s `s10-c4l3pad.png`, `sl0`'s `s8-sl0pad.png`, `c4l0`'s `s7-c4l0pad.png`
  (3.6-4x, three shots). Overlays of the drawn geometry: `o1-sltop.png`, `o2-c4top.png`,
  `o3-stair.png`, `o4-pads.png`.
- **`c4l0`'s pad (4279,7953)**: the pad's metal leaves east to the foot of the track x 4323,
  whose body begins at x 4306. `tools/px.py row 7953 4280 4312 2 all`: between the pad's bright
  centre and the foot there are two dark bars of 7 px, x 4286-4292 (the contact's ring) and
  x 4298-4304 (the east edge of the pad's poly under the metal: the clean shot's dark red line at
  x 4298-4300, salmon west of it, pink east), with full-bright metal between them in chip 2
  (188-202 at x 4294-4296; chip 1 143-150). The control, the same wire's top pad where the track
  arrives from the west (`row 6156 4466 4496 2 all`), has one bar of 9 px, its ring and its poly
  edge at the same place. The clean shot is protected without a break from the pad to the track.
  North, west and south of the pad there is no metal (plain ground; the poly column leaves
  south). `tools/tl5_tracks.py h 7953 4285 4330` reports the two bars (4286-4293, 4298-4305).
- **`sl0`'s jog at its pad**: the leg from the pad (x 4281, body 4274-4288) meets the track
  x 4258 by a jog whose body is y 10452-10460 (`tools/px.py row 10456 4248 4292 2 all`: metal in
  chip 2 from x 4252 to 4286 and the clean shot's protected pink right across; `tools/tl5_tracks.py
  h 10455 4250 4290 --half 1`: no stretch without metal). On y 10450, where run 1 drew it, the
  test fails for 25 px: that line is the south edge of the diffusion box north of the jog
  (`s8-sl0pad.png`, 4x, three shots).
- **Rows are poly, without a break** (R50, trap 39). `tools/ur_rowlayer.py Y X0 X1` on each of
  the eighteen: open stretches read poly in both metal shots on every row that has one (chip 2
  142-176/103-136/50-68, chip 1 green under 100; the control, the reset pull-down's diffusion
  box at y 8900, reads 149-161/118-126/75-82 and chip 1 green 111-120); its "?" stretches (rows
  6157, 7066, parts of 6239 and 6673) fail only the clean shot's test, where open poly is dark
  and near neutral here. Rows 8019, 9062 and 10016 have no open stretch and read cream under
  their metals (`tools/tl5_tracks.py rows row 4244 4380 3 8019 9062 10016`). Under the tracks
  and under `tl4`'s rail (x 4665-4712) `tools/urch_legs.py cream X Y0 Y1` finds each row as a
  cream run of 11-13 px: thirteen rows under the rail at pitch 43.3 (y 6151, 6194, 6237.5, 6281,
  6324, 6368, 6411, 6453, 6498, 6541, 6585, 6628, 6671), the nine of this package among them at
  the same order as at their pads. No row steps a track between its pad and x 4720.
- **No contact where a track crosses another wire's row**: `tools/tl5_tracks.py v` finds no hole
  in the clean shot along any upper leg except the legs' own pads; the dark rings on the rows
  in the 27 px gaps between the tracks (clean shot only, x 4518, 4561, 4604, 4650) are trap 2's
  gap artefacts (no ring in either metal shot, `s4-sltop.png`, `s9-c4east.png`).
  (2026-12-28, run 3: that sentence rested on the two metal shots and named four gaps. The rings
  are read in both chip-2 shots, at every crossing, in the next section; there are more gaps
  than the four.)

### R24: the clean shot's rings on the rows in the gaps (run 3, 2026-12-28 19:05 +0000)

Re-read item R24 (trap 2): a feature in a gap between two metals is not put down as an artefact
of the clean shot until the same spot has been seen in both chip-2 shots. Here the feature is a
dark ring, or a dark bar with a lighter cell, that chip 1's clean shot has on a poly row wherever
the row crosses the open gap between two metals 24-30 px apart (clean shot's lowest red on the
row's centre line 58-98, against 200 and more on the row under the metals); over field in the
same gaps it has green ovals with a dark outline. If a ring were a buried-contact box or a pad,
the row would be joined there to something no file draws.

**Where** (the gap's centre x; the rows' centre y). Forty-seven crossings of a poly row between
two metals: 22 found by the tracer, 25 added by review round 2 and then read by the tracer:

| Gap, x | Between | Rows, y |
|---|---|---|
| 4474 | `sl0`'s and `sl1`'s upper legs | 6717 |
| 4518 | `sl1`'s and `sl2`'s | 6675 (`sl0`), 6717 |
| 4561 | `sl2`'s and `sl3`'s | 6588 (`sl1`), 6675 (`sl0`), 6717 |
| 4604 | `sl3`'s and `sl4`'s | 6675 (`sl0`), 6717 |
| 4650 | the metal x 4612-4638 (north of its pad (4625,6410)), south of y 6620 `sl4`'s leg; and the rail's metal from x 4662 | 6155, 6197, 6241, 6284 (`c4l0`-`c4l3`), 6328, 6371, 6674 (`sl0`), 6716 |
| 4280 | `sl0`'s and `sl1`'s lower legs | 8581 (`sl4`), 9058 (`sl3`), 9535 (`sl2`) |
| 4323 | `sl1`'s and `sl2`'s lower legs | 8581 (`sl4`), 9058 (`sl3`) |
| 4366 | `sl2`'s and `sl3`'s lower legs | 8581 (`sl4`) |
| 4301 | `c4l3`'s and `c4l0`'s tracks (round 2) | 6328, 6371, 6414, 6523 |
| 4344 | `c4l0`'s and `c4l1`'s tracks (round 2) | 6284 (`c4l3`'s line), 6328, 6371, 6414, 6523, 7063 (`c4l2`'s row) |
| 4387 | `c4l1`'s and `c4l2`'s tracks (round 2) | 6284 (`c4l3`), 6328, 6371, 6414 |
| 4431 | `c4l2`'s track and `sl0`'s upper leg (round 2) | 6717 |
| 4280, 4323, 4366 | the lower legs (round 2) | other packages' rows 29 px high: y 8700, 9176, 9655 at x 4280 and 4323; y 8700, 9176 at x 4366 (weaker bars, clean red 83-120) |

and six places at x 4655 where a row passes the rail's metal with a pad or nothing on its west:
y 6414, 6457, 6500 (`sl3`), 6545 (`sl2`), 6587 (`sl1`), 6631 (`sl4`). The rows y 6328, 6371, 6414,
6457 and 6717 are other packages' rows in this region (not in `trace/urch.txt`); they were read
with the rest. No row crosses the gaps between the upper legs from y 6740 to the staircase at
y 8000 (`r24_south.png`, 0.85x, clean and chip 2's metal). (4280,8581) has no ring in the clean
shot (red 215) and was read all the same. Between `sl3`'s lower leg and `sl4`'s pad on row 8581
the leg's edge line is at x 4398-4402 and the pad's ring begins at x 4414, with 10 px of open poly
between (chip 2's metal red 128-158, `tools/t.sh urch px.py row 8581 4390 4420 2 metal,acid1b`);
the clean shot is flat there (210-227): nothing to dismiss (corrected by review round 2: this
said "the ring begins at x 4402"). No row crosses the gap x 4409 between `sl3`'s and `sl4`'s lower
legs (`urch_r24.py scan 4409 8173 8565`: 0 rows).

**Not read** (so R24 is not claimed for them): what the clean shot shows in the gaps x 4280, 4323
and 4366 over the wide diffusions and boxes of other packages' units under the lower legs
(`urch_r24.py scan 4280 8043 10000`, `scan 4323 8086 9520`, `scan 4366 8130 9040` list them as runs
of 40-200 px and fragments: y 8740-9010, 9140-9500, 9700-10000). They are not poly rows and not in
this file; whoever re-reads `ur`, `lc2` and `lc3` for R24 has them. The list of rows comes from
those scans and the two reviewers' views; a row that fails the scan's poly test in chip 2's metal
shot on the gap's centre line and is in no view would be missing.

**The reading** (`tools/t.sh urch urch_r24.py at XC Y [Y ...]`, one line per crossing: `at 4474
6717`; `at 4518 6675 6717`; `at 4561 6588 6675 6717`; `at 4604 6675 6717`; `at 4650 6155 6197 6241
6284 6328 6371 6674 6716`; `at 4655 6414 6457 6500 6545 6587 6631 --inner 3 --reach 10`; `at 4280
8581 9058 9535`; `at 4323 8581 9058`; `at 4366 8581`):

- **Chip 2's metal shot**: along each row's centre line, in the part of the gap clear of the two
  metals' own edge lines (6 px either side of the centre), the lowest red is 119-161 at all 47
  crossings (the 25 of round 2: 123-150; `at 4301 6328 6371 6414 6523`; `at 4344 6284 6328 6371
  6414 6523 7063`; `at 4387 6284 6328 6371 6414`; `at 4431 6717`; `at 4280 8700 9176 9655`; `at
  4323 8700 9176 9655`; `at 4366 8700 9176`) and 135-156 at the six one-sided places: open poly,
  orange, with no line across the row. An outline across a row is under about 110 by the same command: the east rings of the pads
  (4625,6410), `sl3`'s and `sl4`'s top pads, taken into the window on purpose (`at 4650 6414 6500
  6631`: 97, 109, 99). The profile at (4474,6717), the lowest of the 22, in full
  (`urch_r24.py 4474,6717 --half 16`): the west metal's edge line at x 4462-4466 (73-89), poly at
  x 4470-4478 (151-165), falling into the east metal's edge line at x 4484-4486 (96-98); no
  minimum between. **A certain buried-contact box by the same command** (the pilot cell's load
  tie `B 14520,14927:14550,14955`, in the open, far across the die, so its colours are not this
  channel's; `urch_r24.py 14535,14941 --half 24`): chip 2's metal shot has the box's outline as
  lines of red 41-61 across the poly at x 14517-14523 and x 14545-14549 and of 35-51 and 45-50
  along its two sides, 20-28 px apart, and chip 2's stripped shot 37-62 at the same places. No
  crossing here has a line under 119 in the metal shot between the metals' edge lines. No
  buried-contact box on a row inside this region was read as a control: none is drawn here.
- **Chip 2's stripped shot** has two dark lines across each row in a gap, 15-22 px apart (red
  36-102), and no more. The same two lines stand at the same x, within 4 px, on the field line 21
  px south of every row (the tool's `fld` column; and `tools/t.sh urch px.py row 6696 4440 4670 2
  metal,acid`, field from end to end: lines at x 4510 and 4526, 4550 and 4570, 4596 and 4614, 4640
  and 4664). They are the lines that shot has beside every thin metal at the edge of its former
  margin (trap 4), over field and poly alike, not a box's outline. Between them the row is red
  over green and as bright as beside the gap, **except at two places** (review round 2): at
  (4655,6631), `sl4`'s line east of its top pad, that shot is one dark patch x 4643-4661 (red
  36-75 along the row, `urch_r24.py 4655,6631 --half 14`), and at (4344,7063) dark x 4338-4344
  (38-63) with 63-87 east of it. At those two the reading rests on the two metal shots alone
  (chip 2 red 149-176 and 130-165 along the row between the edge lines, chip 1 130-160 and
  141-173; the row 22-23 px high): no outline, no widening.
- **The row is no wider in the gap** than a row is: between its two edge lines 21-24 px in chip
  2's metal shot at the gap's centre and 4 px either side (one reading of 31 at (4474,6717), 24
  and 23 beside it) and 18-26 px in chip 2's stripped shot, as at the control in the open
  (4640,6585): 24 and 24; the other packages' wide rows y 8700, 9176, 9655 are 28-29 px in the gaps
  and beside them. A buried-contact box (about 30 x 28) or a pad (36 px) is wider.
- Chip 1's metal shot reads the same on its own centre line; its rows lie about 3 px north of
  chip 2's here, so the tool's `m1` column (read on chip 2's line) is lower at some rows (96-112)
  and is not what this rests on.
- Views: `r24_top.png` (2.5x, four shots, x 4430-4680, y 6470-6700), `r24_A.png` (3x, chip 2's
  two shots, x 4455-4675, y 6570-6740), `r24_B.png` (4x, clean and chip 2's two, x 4610-4685,
  y 6140-6390: the rings of the clean shot beside plain rows in chip 2), `r24_c4.png` (2.5x),
  `r24_r8581.png`, `r24_r9058.png`, `r24_r9535.png` (3.2-4x, four shots, the lower rows).

**Result**: every ring on a poly row is in chip 1's clean shot only. In both chip-2 shots each row crosses its
gap as plain poly of the row's own width, with no outline across it and nothing beside it. Nothing
is drawn, moved or marked; `trace/urch.txt` is unchanged, and so are the ports.

## Survey of run 2 (what else is in the region)

- `.venv/bin/python tools/undrawn.py 4240 6140 4720 10520 --cell 120 --near 30 --layers DPM`:
  4 % of the region is further than 30 px from anything drawn: x 4240-4320, y 6620-7940 and
  x 4380-4460, y 7580-7940. Both are field (`s12-west.png`, 0.95x, metal and clean;
  `tools/opendiff.py 4240 6600 4480 7960`: one group of 216 px2, the green rim of `sl0`'s top pad).
- Metals: `tools/busl_mdrawn.py h Y 4230 4730` at 23 heights from y 6200 to 10400 and `v X 6130
  10530` at eleven x from 4250 to 4690: no undrawn metal (the three "UNDRAWN" runs were `sl3`'s
  and `sl4`'s horizontals, drawn 8-9 px south by run 1). The cuts are those rows and columns; a
  thin dim metal does not pass the tool's test (trap 19).
- The diffusion wire under track A (x 4458-4495, y 9088-9250 and y 9570-9725; `eof` run 6) is
  drawn by `ur` (`trace/ur.txt`: `D 4457,9085:4497,9248` and `D 4457,9565:4497,9725`, with their
  necks), within 3 px of what `eof` saw.
- The logic at x 4450-4780, y 8200-10500 is `lc2`'s, `lc3`'s, `eof`'s and `ur`'s; the lines
  beyond x 4720 are `amrw`'s and `slbus`'s.

## Ports

| Net | Layer | Where | Direction | What |
|---|---|---|---|---|
| `c4l3`, `c4l2`, `c4l1`, `c4l0` | P | x 4244, y 6578-6598, 7052-7072, 7530-7550, 8008-8030 | in | the 4-bit (VSYNC width) counter's master outputs, from `ur`'s rows u0-u3 |
| `sl4`, `sl3`, `sl2`, `sl1`, `sl0` | P | x 4244, y 8571-8591, 9048-9068, 9525-9545, 10002-10022, 10482-10502 | in | the scan line counter's master outputs, from `ur`'s rows u4-u8 |
| `c4l0`, `c4l1`, `c4l2`, `c4l3` | P | x 4720, y 6152, 6196, 6238, 6281 | out | on east in `amrw`, to the R3 comparator's bits 4-7 |
| `sl3`, `sl2`, `sl1`, `sl4`, `sl0` | P | x 4720, y 6498, 6541, 6585, 6628, 6672 | out | on east in `slbus` |

`ports.d/urch.txt` has them one per line. `tools/ports.py --prefix urch`: the nine west ends
meet `ur`'s ports of the same names (1 px), the four `c4l#` east ends meet `amrw`'s; `slbus`
has no ports file, and `tools/openports.py` finds its geometry on the five `sl#` nets at x 4720.

## Ambiguities

None open. Recorded readings that rest on one kind of evidence:

- `c4l0`'s pad metal to its track (above): the bright metal between the ring and the poly edge
  is 4-5 px wide in chip 2 and only half-bright in chip 1.
- `sl4`'s and `sl0`'s lower legs lie half over a diffusion edge; the dark half is read as metal
  from the clean shot's protected colours, not from the metal shots.

## Corrections to earlier readings (dated)

- 2026-12-22 (run 2): run 1's section "Where the lines go from x 4720 (followed by eye, NOT
  drawn)" is replaced by the trace: the `sl#` lines are `slbus`'s and the `c4l#` lines `amrw`'s;
  the 4-bit counter's lines go to the R3 comparator, not "not followed".
- 2026-12-22 (run 2): run 1 drew the legs 20-22 wide and 1-9 px off (`sl4`'s horizontal 9 px
  south, as `lc2`'s handoff of 2026-11-19 said; the upper legs 1-5 px east, as the coordinator
  noted on 2026-12-17), the cell-side contacts 5-9 px south-west of their pads' centres, six cell
  rows 4-5 px south and `c4l0`'s line 5 px south. All moved; connections identical (Review).
- 2026-12-28 (run 3): run 2's "the dark rings on the rows ... (clean shot only, x 4518, 4561,
  4604, 4650) ... no ring in either metal shot" named four gaps and one chip-2 shot. There are
  twelve gaps with 47 crossings of a poly row, the lower legs' and the 4-bit counter's tracks'
  among them; all are read in both chip-2 shots (section "R24"). The conclusion stands.
- From the handoffs of 2026-12-12 and 2026-12-17 (coordinator): the metal x 4420-4442 with pads
  (4432,8708), (4432,9186) just south of `sl4`'s pad is the gate line of `ur`'s five reset
  pull-downs (`rst_b`); its top end is free at y ~8656 and does not reach `sl4`'s pad.

## Review

Run 1 (2026-11-16) had no independent review. Run 2's geometry was moved with the connections
unchanged against run 1's commit (fca97223, main): `tools/t.sh urch sameconn.py HEAD` and
`.venv/bin/python tools/sameconn.py HEAD` both end `connections identical` (2026-12-22, before
the review; 2514 nets, 5411 transistors, 0 errors, 0 warnings).

### Round 1: full review (2026-12-22, a fresh agent on Fable; images `cache/scratch/urch/review-1/`, about 25)

Covered: the whole package as a batch of three pieces: the 4-bit counter's four wires, the scan
line counter's five, and the survey (nothing else undrawn). Told to suspect: `c4l0`'s lower pad
(whether its metal joins the foot of the track x 4323) and `sl0`'s corner over `c4l0`'s poly
column; the staircase (a bridged or swapped track); `sl0`'s jog at its pad; the dim lower legs
of `sl4` and `sl0`, and `sl4`'s pad against `rst_b`'s metal south of it; the dark or green
stretches under x 4258 at the necks, under x 4301 at y 8530-8660 and x 4345 at y 9115-9147;
which track ends on which top pad; every crossing of a track over another wire's row; the rows'
layer and order east of x 4600.

What it checked: the mapping row, pad, track, pad, line of all nine and nine separate nets
(extraction, `openports.py`); the staircase at 3.2x in both metal shots and `busl_mdrawn.py v`
down every gap between tracks; `c4l0`'s pad at 5x in four shots with `px.py row 7953` (joined:
a 5 px ring, a 5 px metal-coloured sliver, 5 px of poly edge, the foot; no metal north or west;
no contact on the foot); `sl0`'s corner over `c4l0`'s poly (solid poly, no hole) and its jog at
5.5x (one metal, a corner not a T); `tl5_tracks.py v|h` on every leg and beyond every pad and
corner (25 tests): nothing dark in both chips for 20 px but pad rings; `sl4`'s lower leg
(unbroken, 66 px of bare ground between its pad and `rst_b`'s metal); all 55 crossings of a
track over a row (cream at the centre, red minus green 41-67, against -26 to +7 at the 18 pads);
the necks (tan, no hole, no pad) and the green wash (wider than the tracks; chip 2 shows metal
on field); the nine top pads; all 18 rows poly in the open, and the thirteen rows at the same y
on every column x 4612-4730; the survey at 1.25x with every trace outlined and `busl_mdrawn.py
h` at 43 heights. Not checked: chip 1's fringed stripped shot was not used; the field patches
were seen at 1.25x only; the `c4l0` pad-to-foot join rests on the 5 px sliver; the rows under
the rail were read from the clean shot's text map only.

Findings:

1. Geometry only. Six cell-side contacts were drawn 2.5-4 px west of the pad's bright centre in
   both metal shots (`C 4406,7064`, `4363,7542`, `4427,8584`, `4384,9060`, `4341,9539`,
   `4298,10015`), on the clean shot's hole instead, against the file's own comment. Confirmed
   (`tools/urch_legs.py pad`: centres 4409.2 / 4408.1 and so on; the tracer had split the
   difference). Fixed: the six contacts are on the metal shots' centres, (4409,7063),
   (4366,7541), (4431,8582), (4387,9059), (4345,9538), (4302,10014), and their pad boxes 3 px
   further east (`f-pads.png`, 3x overlay).

Connections before and after the fix (2026-12-22 13:54 +0000):

    tools/t.sh urch sameconn.py 68002f0c            -> connections identical
    .venv/bin/python tools/sameconn.py 68002f0c     -> connections identical

Round 1 (at 68002f0c): no findings that change a connection.

### Round 2: full review of run 3's re-read, piece `r24` (2026-12-28, a fresh agent on Fable 5.2; images `cache/scratch/urch/review-2/`, 17)

The tracer of run 3 was an agent with no Agent tool, so **the coordinating session started the
reviewer**, on Fable 5.2, from the tracer's brief (`cache/scratch/urch/brief-2.md`), unchanged, and
passed its report back unedited. Covered: the one piece, a re-read that drew nothing (R24: the
clean shot's rings on the rows in the gaps, in both chip-2 shots). Told to suspect: a ring that is
a real box or pad after all, most at the six crossings with the lowest readings; the tool's
window (6 px either side of the gap's centre, one centre line); whether chip 2's stripped shot's
two lines are the margin lines over field too; a gap or crossing the list leaves out; the other
packages' rows; that the control for an outline was a pad's ring and no buried-contact box.

What it checked: all 22 listed crossings and the six one-sided places (at the six lowest, 1 px
profiles on five lines across each row: one plateau between the two metals' edge lines, blue
40-70, no inner minimum, no widening; views at 4x and 5x in chip 2's shots); the stripped shot's
line pairs against the field lines (within 4 px everywhere but finding 2); no rows between the
upper legs from y 6740 to 8000; nothing crossing the gaps between the horizontals at y 6156-6242
or in the staircase; nothing against the nine wires as drawn. Not checked: other packages' wide
diffusions under the lower legs (y 8740-9010, 9140 on) and their gap bars; the lower gaps south
of y 9700 beyond the scan's numbers; `tools/unsure.py` and the extraction (the trace is
unchanged); a certain buried-contact box on a row as a control.

Findings (none changes a connection; the trace was not touched):

1. The list of crossings was incomplete (the notes' claim, not a connection): about 25 more, in
   the gaps between the 4-bit counter's tracks (x 4301, 4344, 4387, 4431) and on other packages'
   wide rows across the lower legs (y 8700, 9176, 9655), all plain in chip 2 by the reviewer's
   own readings. Confirmed: each read by the tracer with the same command (metal red 123-150,
   heights as beside the gaps, the stripped shot's lines at the field lines' x); the section now
   lists 47 crossings and says what is not read.
2. At (4655,6631), and more mildly at (4344,7063), chip 2's stripped shot is a dark patch, not two
   thin lines; both metal shots are plain. Confirmed (`urch_r24.py 4655,6631 4344,7063 --half
   14`); the section says these two rest on the metal shots alone.
3. At (4399,8581) the pad's ring begins at x 4414, not 4402, with 10 px of open poly before it.
   Confirmed (`px.py row 8581 4390 4420 2`); corrected in the section.

After the review the tracer read the pilot cell's tie box by the same command as a control for a
buried-contact outline (section "R24") and narrowed the claim: R24 is done here for poly rows;
the gap bars over other packages' wide diffusions under the lower legs are named as unread in
Not done.

Connections before and after (2026-12-28 19:12 +0000; `git diff --stat 817bad3d -- trace/`: empty):

    tools/t.sh urch sameconn.py 817bad3d            -> connections identical
    .venv/bin/python tools/sameconn.py 817bad3d     -> connections identical

Round 2 (at 817bad3d): no findings that change a connection.
