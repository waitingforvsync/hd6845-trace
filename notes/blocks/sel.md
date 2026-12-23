# Register-select logic below the decode array (`sel`, x 14100-15850, y 14650-16550)

## Status

- Traced and extracted (`trace/sel.txt`, 0 errors, no open nets): how all 18 select columns leave the decode
  array; the gate column at x 14380-14850 (twelve identical inverter + NOR pairs, R0-R11); the right-hand gate
  column at x 15560-15890 (four select buffers for R16, R17, R15, R14 and two more inverter + NOR pairs for R15,
  R14); every input and output to the region's boundary. `rsel12` and `rsel13` pass through to the south.
- **The right-hand column is drawn to its outlines since run 3 (2026-12-23, R60)**: 26 transistors in three
  builds, each read at its own place; the twelve loads are no longer schematic, the weak inverters' pull-downs
  are 43 wide (they were drawn 123-133), and no `?` item is left there.
- Two `?` items remain: the thin metal x 14347 (`rsel2`) over two framed boxes (AMB-063, R41).
- Re-reads done here: R3 (the track field, 2026-11-27), R11 (pads a second metal touches or passes, run 3), R60
  (run 3). `ports.d/sel.txt` exists since run 3: 43 ports joined, no open end.

## Inventory

| What | Where | Notes |
|---|---|---|
| VSS rail | y 14697-14747, x 14140-15720 | joins the decode array's VSS bus at the left; three ground rails hang from it (x 14434, 14789, 15690) |
| Top band | y 14636-14900 | each select column: contact at y ~14650 to poly, poly under the VSS rail, contact to a metal line (or straight on in poly) |
| Left bundle | x 14070-14320 | metal lines at x 14083 (rsel7), 14128 (rsel6), 14171 (rsel4), 14217 (rsel0), 14262 (wr_r6 going up), 14307 (strobe), 14347 (rsel2); poly lines in the gaps at x 14107, 14150, 14241, 14285 (outputs going up) |
| Gate column | x 14330-14890, y 14890-16720 | cell `sel_wr` x 12: left half at dy 0, 304, 608, 912, 1216, 1520; right half the same mirrored about x 14611.5. VCC rail x 14609 between the halves (top end y 14904), ground rails x 14434 and 14789 |
| Middle bundle | x 14900-15575 | 16 metal tracks on a 43.3 px grid, T0 14912 ... T15 15561 (list below) |
| Right gate column | x 15540-15890, y 14850-16550 | ground rail x 15663-15718, supply rail x 15795-15890. Cell `sel_invw` (weak inverter) x 3, master at y 15636-15756 (the R14 buffer's first), copies at 0,-260 and 0,-521; cell `sel_invs` (strong inverter) x 5, master at y 15765-15899 (the R14 buffer's second), copies at 0,-260, 0,-521, 0,-781 and, as the R16 buffer's first inverter, 0,-911; cell `sel_rwr` (inverter + NOR) x 2, master at y 15896-16245 (R15), copy at 0,304 (R14) |

Row k of the gate column (k = 0..5) has its inverter at y 14957 + 304k (gate A) and
its NOR at y 15087 / 15172 + 304k (gates B, C), output buried contact at y 15127 + 304k.
Row 5's NOR (y 16600-16720) lies below the region boundary but is traced here because
it is the same cell.

## Logic

All of this is traced (extracted by netlist.py), except where marked believed.

Each half-row of the gate column is

    rselN_n = NOT rselN
    wr_rN = NOR(rselN_n, strobe)        = rselN AND NOT strobe

| Row | Left half: register, select arrives by | Right half: register, select arrives by |
|---|---|---|
| 0 | R1: poly straight from the column (y 14865, x 14328) | R10: poly straight from the column (x 14797, y 14853, x 14886) |
| 1 | R2: metal x 14347, contact 14345,15240 | R5: T1, contact 14956,15259 |
| 2 | R0: metal x 14217, contact 14215,15566 | R3: T2, contact 14996,15564 |
| 3 | R4: metal x 14171, contact 14173,15869 | R8: T3, contact 15040,15866 |
| 4 | R6: metal x 14128, contact 14128,16171 | R9: T4, contact 15084,16170 |
| 5 | R7: metal x 14083, contact 14087,16476 | R11: T5, contact 15128,16475 |

Every select line of R0-R11 goes to exactly one gate, the inverter of its row, and
nowhere else (each metal line ends at its contact; checked with tools/sel_tracks.py
and by overlay).

The strobe input (gate C of each NOR):
- left half: metal x 14307 (`wr_stb_n`), contacts at 14305,15176 + 304k. It has no
  other connection inside the region and leaves it downwards.
- right half: metal T0 x 14912 (`wr_stb_n`), contacts at 14912,15174 + 304k. In row 0
  the gate C poly is a wide bar (y 15159-15197) that runs on east under the bundle to a
  contact at 15474,15172; metal from there joins T15 (x 15561), which comes down from
  a contact at 15622,14822 on a poly line arriving from the east along y 14825.
- Believed, not traced: `wr_stb_n` and `wr_stb_n` are one signal, an active-low write
  pulse, so that wr_rN is the write strobe of register N (high while the register is
  addressed and the pulse is low). Below the region (y 16715-17000) the left line has a
  metal branch to x 14240 and T0 turns west into a horizontal metal at y 16990; whether
  they meet is for package bd3 to trace.

Outputs: see Ports. The left half's six outputs go west in poly (five of them as
bars at y 14867-15043 under the left bundle); the right half's go down the bundle on
the track their select line came down on (R10's on T6).

### Right-hand gate column (traced)

Every unit has its ground contact above a horizontal gate bar under the ground rail and its output
band below the bar; the band leaves west through a buried contact into poly and east as a wire to a
depletion load under the supply rail. Sizes and builds: "Run 3", R60, below.

Upper part, y 14855-15895: four times two inverters in series, a non-inverting buffer.

    rselN_bn = NOT rselN          rselN_buf = NOT rselN_bn = rselN

| Buffer | Input arrives by | Gates at y | Output leaves by |
|---|---|---|---|
| R16 | poly from the column's contact 15755,14783: west along y 14783, down under T15 (x 15556-15572) | 14913, 15043 | poly west y 15086, contact 15387,15086, T11 down |
| R17 | T14 to contact 15516,15130, poly east along y 15175 | 15173, 15303 | poly west y 15347, contact 15431,15349, T12 down |
| R15 | T10, contact 15342,15435, poly east | 15434, 15564 | poly west y 15607, contact 15471,15606, T13 down |
| R14 | T9, contact 15299,15692, poly east | 15694, 15824 | poly west y 15867, contact 15515,15866, T14 down |

Nothing else gates these: one transistor per output. Believed: the buffered selects
are the read enables of the four readable registers (R14-R17), to be combined with a
read pulse outside this region.

Lower part, y 15895-16530: twice the same logic as the gate column.

    rsel15_n = NOT rsel15     wr_r15 = NOR(rsel15_n, wr_stb_n)     gates at y 15954; 16083, 16171
    rsel14_n = NOT rsel14     wr_r14 = NOR(rsel14_n, wr_stb_n)     gates at y 16258; 16387, 16475

rsel15 reaches its second tap on T10 (contact 15340,15953, where T10's upper line
ends), rsel14 on T9 (contact 15299,16253, likewise). The strobe gates are fed from T15
through contacts at 15560,16172 and 15560,16472. Outputs: poly west along y 16127 to
a contact at 15344,16127 on T10, and along y 16431 to 15301,16428 on T9; both tracks
run on down from there.

### Summary: where each select line goes

| Select | Used for |
|---|---|
| rsel0-rsel11 | one gate pair each: wr_rN = rselN AND NOT strobe. Nothing else |
| rsel12, rsel13 | nothing here. T8 (x 15258) and T7 (x 15214) carry them through to y 16550 with no contact (track scan, and overlay on the metal shot). rsel12's first tap is exactly on the bottom edge: contact 15258,16560, poly east along y 16560 (seen to x 15600, not followed). rsel13 runs on south |
| rsel14, rsel15 | each: a buffer (rselN_buf) and a gate pair (wr_rN) |
| rsel16, rsel17 | a buffer each (rsel16_buf, rsel17_buf), nothing else: no write strobe |

## Middle bundle: what is on each track (from tools/sel_tracks.py, y ranges)

| Track | x | Segments |
|---|---|---|
| T0 | 14912 | 15161 - below region: wr_stb_n |
| T1 | 14954 | 14822-15272 rsel5; 15418 - below: wr_r5 |
| T2 | 14998 | 14783-15577 rsel3; 15724 - below: wr_r3 |
| T3 | 15041 | 14812-15880 rsel8; 16030 - below: wr_r8 |
| T4 | 15085 | 14770-16185 rsel9; 16334 - below: wr_r9 |
| T5 | 15128 | 14803-16490 rsel11; 16635 - below: wr_r11 |
| T6 | 15171 | 15115 - below: wr_r10 |
| T7 | 15214 | 14860 - below: rsel13 |
| T8 | 15258 | 14905 - below: rsel12 |
| T9 | 15301 | 15000-16266 rsel14 (taps at 15692 and 16253); 16415 - below: wr_r14 |
| T10 | 15344 | 15040-15966 rsel15 (taps at 15428 and 15953); 16114 - below: wr_r15 |
| T11 | 15388 | 14812-14905 rsel12 on its way to T8; 15073 - below: rsel16_buf |
| T12 | 15431 | 14770-15000 rsel14 on its way to T9; 15336 - below: rsel17_buf |
| T13 | 15474 | 14812-15040 rsel15 on its way to T10; 15098-15218 stub of wr_stb_n; 15593 - below: rsel15_buf |
| T14 | 15517 | 14770-15144 rsel17; 15853 - below: rsel14_buf |
| T15 | 15561 | 14822 - below: wr_stb_n |

## Ports

Local name, layer, where it crosses the boundary, direction. The same ports, one per line with the place where each
drawn wire ends, are in `ports.d/sel.txt` since run 3 (2026-12-23); `tools/ports.py --prefix sel` lists 20 meetings with
`bd3` and `bd2`, names agreeing (the one "names differ" line is T15's metal passing 39 px from the end of `rsel12`'s poly
row, a crossing without contact).

| Name | Layer | Crossing | Direction | What |
|---|---|---|---|---|
| rsel0..rsel17 | metal | x of the column, y 14650 (top) | in | select columns of the decode array |
| vss | metal | 14140-14200, 14700 (top left) | - | decode array's VSS bus |
| vcc | metal | 14609, 16550 (bottom) | - | gate column supply rail, comes from below |
| rsel7 | metal | 14083, 14636-16490 | - | this line runs just outside the region's west edge (x < 14100) but belongs to it |
| wr_r6 | poly | 14100, 14867 (west) | out | rsel6 AND NOT strobe |
| wr_r1 | poly | 14100, 14909 (west) | out | rsel1 AND NOT strobe |
| wr_r2 | poly | 14100, 14957 (west) | out | rsel2 AND NOT strobe |
| wr_r0 | poly | 14100, 15001 (west) | out | rsel0 AND NOT strobe |
| wr_r4 | poly | 14100, 15043 (west) | out | rsel4 AND NOT strobe |
| wr_r7 | poly | 14135, 16550 (bottom; drawn to 16760) | out | rsel7 AND NOT strobe. Its NOR is at y 16600-16720 |
| wr_stb_n | metal | 14307, 16550 (bottom) | in | strobe of the left half |
| wr_stb_n | metal | 14912, 16550 (bottom) | - | strobe of the right half, continues down |
| wr_stb_n | metal | 15561, 16550 (bottom) | - | same net on T15, continues down |
| wr_stb_n | poly | 15850, 14825 (east) | in | where the strobe arrives |
| wr_r5 | metal | 14954, 16550 (bottom) | out | T1 |
| wr_r3 | metal | 14998, 16550 (bottom) | out | T2 |
| wr_r8 | metal | 15041, 16550 (bottom) | out | T3 |
| wr_r9 | metal | 15085, 16550 (bottom) | out | T4 |
| wr_r11 | metal | 15128, 16550 (bottom; starts at y 16635) | out | T5. At y 16550 T5 is still unconnected: rsel11's line ended at 16490 |
| wr_r10 | metal | 15171, 16550 (bottom) | out | T6 |
| rsel13 | metal | 15214, 16550 (bottom) | out | T7, not used inside the region |
| rsel12 | metal, poly | 15258, 16560 (bottom) | out | T8, not used inside the region; contact at 15258,16560 to a poly line going east along y 16560 |
| wr_r14 | metal | 15301, 16550 (bottom) | out | T9: rsel14 AND NOT strobe |
| wr_r15 | metal | 15344, 16550 (bottom) | out | T10: rsel15 AND NOT strobe |
| rsel16_buf | metal | 15388, 16550 (bottom) | out | T11: rsel16 buffered |
| rsel17_buf | metal | 15431, 16550 (bottom) | out | T12: rsel17 buffered |
| rsel15_buf | metal | 15474, 16550 (bottom) | out | T13: rsel15 buffered |
| rsel14_buf | metal | 15517, 16550 (bottom) | out | T14: rsel14 buffered |
| vss | metal | 14434, 14789, 15690 at 16550 (bottom) | - | the three ground rails run on down (the two of the gate column end near y 16870) |
| vcc | metal | 15795-15890, whole east edge | - | supply rail of the right-hand column; wider than the region, extent not traced |

The bars of the five west outputs run on west under two wide rails at x 13895-13935
and 13985-14030 to at least x 13880.

## Ambiguities

- `wr_stb_n` / `wr_stb_n`: see Logic. Working assumption: one net. Settled by
  tracing y 16700-17050, x 14200-14930 (package bd3).
- Loads of the right-hand column: settled 2026-12-23 (run 3, R60, below). They were schematic `?` shapes, the ties
  placed "where they give that circuit"; each is now drawn to its outline with its tie box read at its place. The
  remark that the R16 buffer's first inverter has a visibly larger block than the others' was right: it is a strong
  inverter (`sel_invs`), the other three buffers' first inverters are weak ones (`sel_invw`).
- The supply rail x 14609 is called vcc from the orientation of the loads; its top end
  is at y 14904 and its source is below the region. The rail x 15795-15890 likewise.
- decode.txt draws the rsel16 column metal to y 14662 like the others. That column has
  no contact at y 14650: its metal continues (jogging right) to 15755,14783. Harmless;
  sel.txt adds the continuation.
- Metal stub on T13 from the strobe bar's contact 15474,15172 up to y 15098: it ends
  just below the poly bar of rsel16_buf (y 15084) with no contact (4x view). Purpose unknown.

## Not done

- The thin metal x 14347 (`rsel2`) over the two framed boxes y 14984-15020 and y 15116-15148: two `?M` (AMB-063,
  R41). To be read by trap 27's last paragraph (`tools/eof_edgepair.py` with its controls).
- The left-hand gate column (cell `sel_wr`, x 14330-14890, twelve copies) has had no re-read of its sizes: its
  pull-downs and loads are as the first week drew them (R22's class). `tools/sel_r60.py cut ...` with
  `--at "0,0 0,304 ..."` reads its edge lines copy by copy.
- Of the top band (y 14636-14900), run 3 read the pads and the metals' corners (R11); the poly under the VSS rail
  is as first drawn, but for `rsel16`'s column under T15.
- Outside the region, seen while following wires: the west outputs' bars continue past x 13880 (`bd1`); the
  strobe's poly continues east of x 15850 at y 14825 (`bd2`).

## Re-read item R3 (2026-11-27): the track field T0-T17

(The item says T0-T17; the field has 16 tracks, T0-T15, x 14912-15561: review round 1 found no metal at
x 15604 or x 15647 on any cut.)

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 07:33 -0600. Region x 14100-15850, y 14650-16550. **Found as drawn but for the
place of two metal legs (geometry only).**

R3 asks for the track field between and below the gates checked like R1 and R2 (every track end, every
interruption, contacts, poly under tracks), "`rsel12`/`rsel13` carried through with no contact in particular".
Done with `tools/bd1_audit.py 14100 14650 15850 16550` (every trace file loaded; output kept in
`cache/scratch/sel/r3/audit.txt`) and `tools/bd1_sheet.py` for the flagged spots (sheets `sh1`..`sh4`, views
`v1`, `v2` in `cache/scratch/sel/r3/`):

1. **Breaks**: 8 candidates, 7 of them the rings of drawn contacts. The eighth, (15249,14847), is a real
   misplacement: the horizontal leg of `rsel13`'s metal from its contact (15300,14783) west to track T7 was
   drawn along y 14860 and lies at y 14864-14880; the same leg of `rsel12`'s metal (to T8) was drawn along
   y 14905 and lies at y 14907-14922 (down x 15250 and x 15320 in both metal shots). Redrawn along y 14872 and
   y 14914: same ends, same nets. No break.
2. **Undrawn metal**: none.
3. **Contact holes in the clean shot under drawn thin metal**: every drawn contact on the tracks has its hole
   (29 on T0-T17; (14128,16171) alone has a red-brown box instead, with ring and bright centre in both metal
   shots: real). Spots with no drawn contact, each looked at: (15258,14856), (15223,14857), (15343,14899),
   (15285,14900) were open ground under the two misplaced legs (gone after the fix); (15152,14807),
   (14947,14816), (14222,15544) are the rims of drawn contacts' pads; (15210,15267), (14124,15388),
   (14912,16238), (15090,16387) are specks beside plain tracks; (15085,15542) is a green interference patch
   under a plain track (bright and unringed in both chips); (14348,15000), (14341,15001), (14350,15015),
   (14350,15124), (14345,15132) are the cream centres of two framed boxes of the write-strobe gate column
   (drawn `B`) that the thin metal x 14338-14356 passes over: the class of re-read item R41 (a thin metal over
   node boxes), not a new finding and not settled here.
4. **`rsel12` and `rsel13` carried through with no contact**: along T7 (x 15214) and T8 (x 15258) from y 14890
   to y 16552 the clean shot is pink (field under metal) for 1,619 and 1,587 of 1,662 px and salmon (a poly
   row crossing, no hole) for 32 and 37; the only other stretches are one 6 px speck each ((15214,15266),
   (15258,15334)). Confirmed: no tap on either before the region's bottom edge.
5. **Poly gaps**: 7 candidates. Four at the top edge (y 14700-14738, x 14446-14794) are the pink field beside
   poly columns that are orange and unbroken (sheet `sh3`). (15552,14852): `rsel16`'s poly column is drawn at
   x 15541-15563 and lies under the track at x 15557-15569 (salmon there, pink at x 15552): 10 px west of its
   place, not a gap (left as drawn: the same ends). (15745,15170) and (15745,15430): the gate bar of the
   right-hand column's cell (`P 15600,14910 x15757` in the cell, drawn "schematically") is drawn to x 15757,
   and at x 15745 all four shots are plain field: the bar ends further west. Geometry of a cell master
   (a pull-down's width), left for whoever next opens the gate column; noted in the handoff.

Limits: the audit's (its docstring); the ring detector is useless here (a poly row under a track every 20 px
looks like a ring), so "no undrawn contact" rests on the clean shot, which is free of interference colours
along the tracks but for the one patch named.

Connections before and after the two legs' fix (commit aa6682c against the fixed tree):

    tools/t.sh sel sameconn.py aa6682c            ->  connections identical
    .venv/bin/python tools/sameconn.py aa6682c    ->  connections identical

## Run 3 (2026-12-23): re-read item R11, pads that a second metal touches or passes (trap 16)

Tom Seddon, on Claude Fable 5.2, 2026-12-23 16:42 +0000. **Found as drawn; two geometry-only corrections.**

`tools/padjoin.py --file sel` (every file loaded) lists one contact that one metal covers and another grazes,
(15258,16560); with `--all`, two more whose metal was drawn twice. `tools/sel_padpass.py` lists the other half
of the trap's shape, the pads that a metal of another item passes within 34 px without touching: 76, which in a
track field at a 43 px pitch is nearly every pad. Each distinct case was profiled through the pad's centre toward
the neighbour in both metal shots (`tools/px.py`, 3-4 px steps; ground reads about 150-165/125-138/76-86 in chip 2,
metal 195-240/160-210/85-125, a ring or an edge line under 100 in red):

| Place | What was asked | Measured | Reading |
|---|---|---|---|
| T8's pad (15258,16560) and `bd3`'s metal on south to the pad (15258,16668) | does T8 run on through the pad? | `px.py col 15258 16520 16700 4`: ring north of the pad y 16540-16556 (16 px, where T8 arrives), centre, ring south 16568-16582 (15 px), metal 16584-16645 in both chips over an unbroken pink strip in the clean shot, the lower pad's ring 16648-16664 (16 px); the rings on the pad's sides where no metal leaves are 10-15 px (`px.py row 16560 15222 15300 3`). South of the lower pad: ring, 16 px of bare ground (y 16696-16711), an edge line, `bd3`'s next metal from y 16729 | joined at both pads, as drawn; the break is south of the lower pad, as `bd3` draws it. Views at 4x in four shots |
| `rsel3`'s pad (14954,14783) and `rsel5`'s leg, which turns down track T1 16 px below it | is T1 fed from the pad above it? | `px.py col 14954 14764 14840 3`: ring y 14790-14803, bare ground 14806-14812 (greenish open ground in the clean shot too), the leg's edge line 14815-14820, metal from 14824: 31 px without metal, against 17 px for the ring on the pad's east side, where its own metal leaves | two metals, as drawn: `rsel3` goes east to T2, `rsel5` down T1 |
| T5 (x 15128) and `rsel11`'s pad (15152,14783) | is T5 on the pad, or passing it? | `px.py row 14781 15104 15180 3`: T5's body to x 15128, 10-12 px dark, the pad's centre from x 15143; no sample of ground, and the pad's east ring, where no metal leaves, is 14 px. T5's top edge is at y 14771-14774 (`px.py col 15128 14750 14800 3`); at y 14800 there is no metal between x 15137 and x 15167 | on the pad, from the west at the pad's own height. The jog drawn along y 14803 was not there: redrawn `M 15162,14783 x15128 ...` (same join) |
| `rsel15`'s pad (15472,14825) and `rsel12`'s pad (15387,14825), each beside `rsel14`'s vertical x 15432 | does the vertical touch either? | `px.py row 14825 15364 15500 3`: ground at x 15409-15415 and x 15446-15452 between each ring and the vertical's edge line | separate, as drawn |
| x 15474: `rsel15`'s corner (y 15040) and the strobe stub's top (y 15080), end to end on one track position (trap 33) | one metal? | `px.py col 15474 15026 15104 3`: the corner's metal to y 15050, edge, ground 15059-15068 (open colours in the clean shot), the stub's top edge 15071-15077, the stub over the `rsel16_buf` row | two metals, 20 px of ground between, as drawn |
| `rsel4`'s pad (14171,14826) between the lines x 14128 and x 14217 | - | `px.py row 14826 14114 14234 3`: ground at x 14147-14150 and x 14198-14201 | separate, as drawn |
| `wr_r6`'s top pad (14260,14870) and the line x 14217 | - | `px.py row 14870 14204 14282 3`: open poly between (149/102/61: the row y 14867 going west under the bundle) | as drawn |
| the six strobe pads on T0 (x 14912, y 15176 + 304 k) beside T1 | - | `px.py row Y 14896 14968 3` at each: ground at x 14935-14938 on all six | separate, as drawn |
| the six strobe pads on the west strobe line (x 14305) beside the line x 14262 | - | `px.py row Y 14250 14364 3` at each: ground at x 14277-14283 on rows 0-3 (the line ends at y 16357); east of each pad the gate's poly | separate, as drawn |

The legs of `rsel13`, `rsel12`, `rsel14`, `rsel15` and of the strobe to T15, and the pads of `rsel8`, `rsel9`, `rsel17`,
were looked at on 3x views of both metal shots (x 14840-15650, y 14760-15060): each line leaves its own pad, turns
once and meets nothing else. The other pads of the track field are R3's (review round 1: every contact on a ring on
its own track).

Also removed: `M 15432,14770 y14900` and `M 15472,14812 y14900`, the top 130 px of `rsel14`'s and `rsel15`'s
metals, which the lines under "buffer inputs" draw again in full.

Connections before and after (commit 6b6da5de against the fixed tree):

    tools/t.sh sel sameconn.py 6b6da5de            ->  connections identical
    .venv/bin/python tools/sameconn.py 6b6da5de    ->  connections identical

## Run 3 (2026-12-23): re-read item R60, the right-hand gate column (x 15540-15890, y 14850-16550)

Tom Seddon, on Claude Fable 5.2, 2026-12-23 16:55 +0000. **No connection changed; 26 transistors resized or drawn to
their outlines, twelve loads and their ties made firm.**

**What the column is.** Six units under the ground rail x 15663-15718, loads under the supply rail x 15795-15890,
in three builds. `bd3` read the same builds south of the region first (its runs 3-4, review rounds 2-3: `bd3_rwr` at
R12 and R13, the R13 buffer); here each unit was placed from that geometry, measured and looked at at its own place.

| Build (cell) | Where | Pull-down | Load | Tie |
|---|---|---|---|---|
| weak inverter (`sel_invw`) | first inverter of the R14, R15, R17 buffers (master y 15636-15756; copies 0,-260 and 0,-521) | under the rail only: W 43 (edge lines across the bar at x 15663 and x 15708), L 20 drawn (lines y 15682, 15705). The bar runs on over field to x 15729 and west to the input | plate x 15780-15834 over a strip y 15713-15741: W 28, L 54 | a diffusion arm north from the output wire (x 15756-15770, no line across it between y 15668 and y 15739), turning east into a box (15772-15800, 15665-15691) that the plate's north arm enters |
| strong inverter (`sel_invs`) | second inverter of all four buffers and the first of the R16 buffer (master y 15765-15899; copies 0,-260, 0,-521, 0,-781, 0,-911) | runs past the rail both ways: W 132 (lines across the bar at x 15609 and x 15741; the rail's own edge lines at 15665 and 15718 are the only others), L 22 (lines y 15811, 15837); a sliver of source along the bar's north edge from y 15794 | plate x 15805-15844 over a strip y 15802-15870: W 68, L 39 | a box (15743-15773, 15858-15887) under the output wire: a tab of the wire goes down into it and the plate's foot row (y 15883-15899) enters it from the east |
| inverter + NOR (`sel_rwr`) | R15 (master y 15896-16245) and R14 (0,304) | inverter as the weak build; NOR: two gates across one strip x 15640-15708 (W 68, L 22 each), ground at both ends, the output node between | inverter: as the weak build; NOR: plate x 15763-15803 over a band y 16111-16144: W 33, L 40 | inverter: as the weak build; NOR: an arm south from the band (x 15732-15749) to a foot under the plate's south end, box (15756-15790, 16168-16195) |

Pull-down against load, as a check (W/L over W/L, drawn sizes): weak inverter 2.15 / 0.52 = 4.1; strong 6.0 / 1.74 =
3.4; NOR, each input, 3.1 / 0.83 = 3.7.

**Equations** (unchanged; `tools/sameconn.py` below): `rsel#_bn` = NOT `rsel#`, `rsel#_buf` = NOT `rsel#_bn` (# = 14-17);
`rsel#_n` = NOT `rsel#`, `wr_r#` = NOR(`rsel#_n`, `wr_stb_n`) (# = 14, 15).

**Evidence.**

1. *Where the builds repeat.* `tools/dbus_localmatch.py 15580 17130 15895 17380 0 DY 30` (`bd3`'s R13 buffer as the
   template): 0,-1475 (R14 buffer) 0.88 / 0.80 / 0.81 in the clean, chip-2 metal and chip-2 stripped shots; 0,-1735
   (R15) 0.90 / 0.83 / 0.85; 0,-1996 (R17) 0.90 / 0.85 / 0.82; 0,-2256 (R16) 0.72 / 0.63 / 0.61: the R16 buffer
   differs. Its first inverter is the strong build: `tools/dbus_localmatch.py 15600 15775 15895 15905 0 -911 15` gives
   0,-911 at 0.89 / 0.79 / 0.80 (its own second inverter, 0,-781: 0.91 / 0.82 / 0.83). The pairs:
   `tools/dbus_localmatch.py 15580 16490 15895 16860 0 -304 12` and `0 -608 12` (`bd3_rwr`'s master as the template):
   0,-304 at 0.87 / 0.80 / 0.82 and 0,-608 (-607 in two shots) at 0.87 / 0.79 / 0.80. So the buffers' pitch is 260-261
   and the pairs' 304; the old cells were placed at 260 and 300.
2. *Each copy's edge lines* (trap 38's method: the lines that cross a bar, the diffusion against both its edges).
   `tools/t.sh sel sel_r60.py invw`, `invs` and `rwr` print the dark lines along 6, 8 and 12 cuts at every copy in the
   master's coordinates, in four shots. The copies agree within 1-2 px on every line the table above names, at all
   three, five and four places (the pairs' last two are `bd3`'s reviewed copies, as controls). What the cuts changed
   against `bd3`'s numbers: the weak inverter's land begins at y 15634-15638 in the buffers (it is not shared with a
   unit above); the strong load's strip begins at x 15785-15786, 7 px west of where `bd3` has it; R15's inverter land
   begins at y 15894-15897.
3. *Views*: each unit with the new geometry outlined on the clean shot at 2.4-2.8x (`r60_d16_a.png`, `r60_d1715_a.png`,
   `r60_b14_a.png`, `r60_dw15_a.png`, `r60_dw14_a.png` in `cache/scratch/sel/`), the R14 buffer on the metal shot too,
   and the R16 buffer's first inverter at 4x in the clean and chip-2 metal shots: every tie box is a framed box where
   it is drawn, at every copy.
4. *The narrow wires are diffusion.* `tools/wl_open.py 15575 14850 15800 16560` lists the output wires east of the
   rail and the NOR load's tie arm as poly-coloured (they are 12-17 px wide between two edge lines). On their centre
   lines they are plain: the weak inverter's wire at (15745, 15722-15728) 154-180/120-126/87-89 in chip 2 and
   138-154/112-117 in chip 1, against 170-174/101-116/53-60 and 131-149/62-78 on the gate bar in the open at
   (15630, 15690-15700) (`tools/px.py col`, 2 px); the strong inverter's wire clear of the tie box at (15781,
   15852-15858) 160-184/123-134/83-88; the NOR's tie arm at (15738-15742, 16162) 151-171/120-132/80-83. Blue of 80 and
   more in chip 2 and green over 105 in chip 1 are diffusion's (trap 39).
5. *`rsel16`'s poly column* lies under T15 at x 15556-15572 (salmon under the metal at y 14850 and y 14880, pink at x
   15548-15554: `tools/px.py row`; a 4x view in three shots), from the row y 14783 down to the gate bar y 14902-14924.
   It was drawn at x 15541-15563 (R3 had seen it).
6. *The rows west of the column* (inputs and outputs), from `tools/t.sh sel sel_r60.py cut col 15539 14860 16470`: pairs
   of edge lines at y 15075/15097, 15162/15184, 15336/15358, 15423/15445, 15597/15618, 15683/15705, 15856/15880,
   15944/15965, 16117/16138, 16246/16268, 16420/16442 (and the strobe's metal leg, 15208/15230). Rows redrawn on those
   centres (they were 2-5 px off).

**Not looked at again**: the contacts on the tracks at the rows' west ends (R3's review); the supply rail's extent.

**After the review** (rounds 2-3, below): the NOR's supply land and contact are drawn per instance (R14's is short, with
`bd2`'s land above it), the ground contacts moved 5 px west onto their rings, the strong inverter's output band
lengthened. Sizes of the transistors unchanged.

Connections before and after (commit 53ad227a, the tree after R11's fixes, against the redrawn column):

    tools/t.sh sel sameconn.py 53ad227a            ->  connections identical
    .venv/bin/python tools/sameconn.py 53ad227a    ->  connections identical

## Review

### Round 1 (full review), 2026-11-27: the re-read of the track field (R3)

A fresh Claude Fable 5.2 agent, on commit 41f39c9, 20 images in `cache/scratch/sel/review-1/`. Told to suspect:
an undrawn contact on T7 or T8, which track each drawn contact is on, each track's top and bottom end, the two
moved legs, and the audit's blind spots. It took its own sample.

**No finding changes a connection.** Five remarks on geometry and notes, all confirmed; three fixed in the trace:

1. **T13's stub top** was drawn to y 15098; the metal runs to about y 15080, over the `rsel16_buf` row, with no
   pad, ring or hole there (down x 15474: metal y 15082-15094 in both chips). Extended to y 15080. No contact.
2. **Contact on T10**, drawn (15340,15428): its centre is (15342,15435) (`cdp4_padc.py`). Moved.
3. **T5's top**: the metal x 15128 runs up to y 14777 and merges into the pad of (15152,14783) from the west,
   not by a jog at y 14803. Same join; left as drawn.
4. **The thin metal x 14347 (`rsel2`)** is dark in both metal shots over two framed boxes, y 14984-15020 and
   y 15116-15148 (down x 14347; chip 1 partly bright over the second), and was drawn plain `M`: its continuity
   rests on the clean shot's unbroken protected strip. By trap 27 those two stretches are now `?M` (re-read
   item R41's class). **One equation loses its firm mark for it**: `rsel2_n` = NOT `rsel2` (976 -> 975 firm of
   1,434; two uncertain items more). The equation itself is unchanged.
5. The field has 16 tracks, not 18 (noted above).

Checked and found correct by the reviewer: T7 and T8 end to end (`tools/follow.py`, `tools/tl5_tracks.py`, 4x
strips in three shots): no break, the only crossing the strobe bar y 15160-15207, plain on both (no ring;
clean shot 212/141/101 and 217/160/118), T8's first contact (15258,16560); the two legs (`rsel13` y 14864-14878,
`rsel12` y 14908-14920, bare ground between, no T at either corner); T0-T6 and T9-T15 followed and all 16 plus
seven west metals on the two-chip test (every dark stretch of 14 px or more is a drawn contact or a track
gap); all 29 listed contacts on rings on their own track, the west half likewise; every row and track
crossing sampled in the clean shot (poly, no hole); no poly column in the gaps between tracks; 19 row cuts
with no undrawn metal; nine flagged spots dirt or plain crossings. Not checked by the reviewer: the gate
columns x 14380-14890 and x 15600-15850; the west-gap poly columns (1.5x only); tracks other than T7 and T8
at 4x along their length.

Connections before and after the fixes (commit 41f39c9 against the fixed tree):

    tools/t.sh sel sameconn.py 41f39c9            ->  connections identical
    .venv/bin/python tools/sameconn.py 41f39c9    ->  connections identical

Recorded 2026-11-27 07:50 -0600.

Round 1: no findings that change a connection.

### Rounds 2 and 3 (one full review in two halves), 2026-12-23: run 3, R11 and R60

Two fresh Claude Fable 5.2 agents, started together on commit cabf6a72. Round 2: the upper half of the right-hand gate
column (x 15540-15890, y 14850-15900: the four select buffers, cells `sel_invw` and `sel_invs`), 20 images in
`cache/scratch/sel/review-2/`. Round 3: the lower half (y 15885-16560: the two pairs, cell `sel_rwr`) and the R11 pads,
26 images in `cache/scratch/sel/review-3/`. Each was given its half's claims, the wires that cross the split at y 15890,
and told to suspect: every load tie at every copy (trap 44; they were placed from `bd3`'s copies and checked by cuts and
2.4-2.8x overlays, not at 4x), the pull-downs' widths (trap 38), the narrow wires read as diffusion where
`tools/wl_open.py` says poly-coloured, whether the R16 buffer's first inverter is the strong build, `rsel16`'s column
under T15, the copies' offsets, the link polys, the gates' east ends; for R11, T5 on its pad and T8 through its pad.

**No finding changes a connection.** Three findings on geometry, all confirmed in the photos and fixed:

1. (Round 3) **R14's NOR supply land.** The cell's copy at 0,304 drew `D 15848,16369:15890,16450` with a contact
   (15864,16408) 24x56. At R14 the land is only the band's end: in the clean shot down x 15862, tan y 16326-16382
   (`bd2`'s land, `trace/bd2.txt`), dark, green field y 16394-16398, dark, tan y 16410-16446 with a pit y 16422-16434
   (`tools/px.py col 15862 16290 16460 4 acid1b,metal,metal1`); R15's (the master's) is tan y 16066-16142. The land and
   its contact are now drawn per instance (R14: `D 15848,16408:15890,16450`, `C 15860,16428 s=24x30`). And the
   inverter's supply land, drawn to y 16018, ends about 17 px sooner: at R15 tan to y 15998, an edge y 16002-16006,
   green field y 16010-16054 (`tools/px.py col 15862 15930 16160 4 acid1b,metal,metal1`); at R14 tan to y 16302, field
   y 16314-16318, `bd2`'s land from y 16326 (the reviewer: about 16003 and 16306). Now drawn to 16001. All of it `vcc`.
2. (Round 2) **The ground contacts** were drawn at x 15683; their rings' bright centres lie between x 15671 and 15686
   in both metal shots at the six rows read (`tools/px.py row Y 15656 15704 3 metal,metal1` at y 15657, 15788, 14877,
   15918, 16044, 16206; narrower at two: chip 2 at y 15788 x 15671-15677, chip 1 at y 16044 x 15674-15683), with the
   ring's dip at x 15692 at all of them; the reviewer's `tools/rdp1_rings.py sel_invw`, `sel_invs`: shifts -6, -5 in chip 2.
   Moved to x 15678: the weak and the strong cell's, the pair cell's two and R15's inverter's own.
3. (Round 2) **The strong inverter's output band** ends at y 15867-15870 east of the rail (`tools/sel_r60.py invs`, the
   cut col 15730, all five copies, four shots), at y 15860-15862 under the rail (col 15686) and at y 15861-15866 just
   west of it (col 15650); it was drawn to 15863 east of x 15662 and to 15852 west of that. Redrawn:
   `D 15640,15837:15741,15862`, `D 15716,15855:15741,15868`.

Checked and found as drawn by the reviewers. Round 2: all five strong ties and `bd3`'s at 3.8x in four shots (the box
overlaps both the wire and the foot row: lines at y 15860-62 and 15883-85 through the box, against 15865 and 15878 east
of it), the three weak ties at 3.6x and one at 8x (arm continuous and plain, chip-2 blue 77-87; field north of the box);
the narrow wires diffusion at every copy (chip-2 blue 71-82, chip-1 green 100-108, against 56 and 72 on the open bar)
with no line where a wire enters its strip; weak W 43 at three copies and strong W 132 at five; the R16 buffer's first
inverter the strong build in every part; `rsel16`'s column continuous from the row y 14783, salmon under T15 to y 14916,
no hole under T15; the four link polys (field above each link's top and below each lower bar); the offsets by overlay;
the seven pads of the rows; no hole on T15's centre line y 14926-15902; rails and T9-T15 through the split. Round 3: all
four ties of the pairs at 4.5-5x in four shots (a framed box at each arm's end, field measured round it); the tie arm and
the output wire diffusion at both copies (170/130/83, 170/126/87 in chip 2); gate A's end cap at x 15716-15724 and gate
B's at x 15719 with ground before the arm's edge; the inverter's channel x 15669-15705 and the NOR strip's edge x
15638-15640; field between each pair of rows west of the rail; T9 and T10 ending and restarting as drawn; no contact at
any of 22 track-over-row crossings; the split; the two drawn ground contacts of the shared land on one pit. R11: all
eight claims as drawn (T8 through its pad to the lower pad, bare ground y 16695-16710 south of that; ground y 14806-14812
below `rsel3`'s pad; T5's body 10-12 px from its pad's centre inside one frame and ground between T5 and `rsel9`'s pad;
the stub's top over the `rsel16_buf` row with solid poly in all three stripped shots against a hole at the same metal's
contact (15474,15172)).

**Not checked, as the reviewers say**: where a plate's poly and an arm enter a tie box nothing is resolved at any copy
(one dark band of 10-14 px, and a certain two-net gap in the same cell reads 22-26 px with a neutral stripe in one
half's control and the same width in the other's): the ties rest on the framed box at each arm's end against the plate,
on there being no other poly or tie for the plate, and on all copies agreeing; the clean shot is inverted over the weak
tie group and dark over the strong one, so the ties are read from the other three shots; the pads of
`tools/sel_padpass.py`'s list beyond the named places; `bd3`'s side below T8's lower pad.

Connections before and after the fixes (commit cabf6a72 against the fixed tree):

    tools/t.sh sel sameconn.py cabf6a72            ->  connections identical
    .venv/bin/python tools/sameconn.py cabf6a72    ->  connections identical

Recorded 2026-12-23 17:20 +0000.

Round 3 (at cabf6a72): no findings that change a connection.
