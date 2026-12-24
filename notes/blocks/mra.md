# mra: mid-right vertical array (x 11700-13320, y 7200-17050)

## Names (2026-11-16)

The text below was written with one-letter node names per row. The signals are now named
by bit (`notes/signals.md`): for row rN read the bit of the table, and for a node letter
the suffix.

| Rows | Bits | | Node | Signal | | Node | Signal |
|---|---|---|---|---|---|---|---|
| r18 ... r11 | `hc0` ... `hc7` | | n1 | `<bit>` | | m | `<bit>_nx` |
| r10 ... r4 | `rc0` ... `rc6` | | q | `<bit>_q` | | nb | `<bit>_nx_n` |
| r3 ... r0 | `hsw0` ... `hsw3` | | g1 | `<bit>_q_n` | | na | `<bit>_nx_g` |
| | | | a (also "u", "A") | `<bit>_m` | | n2 | `<bit>_ci_n` |
| | | | b ("B", "gb") | `<bit>_mb` | | x | `<bit>_co` |
| | | | p3 ("d2") | `<bit>_m_n` | | cin | `_co` of the row below, or `hc_ci` / `rc_ci` / `hsw_ci` (old name) |
| | | | d | `<bit>_d` | | tab | `<bit>_tab` |
| | | | z | old name of the far side of the hold device: it is `<bit>_q_buf` (run 5) | | | |
| | | | X (run 5) | `<bit>_q_buf` | | rb | old name of the bottom of R: it is `<bit>_q_n` (run 5) |

Lines: L1 of rows r4-r10 = `rc_ck_m`, the rail piece of those rows = `rc_ck_s`, L3 =
`hsw_l3` / `rc_l3` / `ck_g6`, the line x 12902 = `rst_cnt`, L2 = `cnt_l2_a/b/c`, the line
x 12285 = `rc0_q_buf/b/c`, group lines A and B = `rc_lo4_set`, `hc_lo4_set`.

## Status

Current to run 15 (2026-12-24, Matt Godbolt's runner, Claude Fable 5.2). One Status and one Not done: each run rewrites them.

- **What it is**: 19 rows of one counter bit cell (four cells per row: `mra_chain`, `mra_col2`, `mra_col3`, `mra_col4`),
  three counters (`hsw` r0-r3, `rc` r4-r10, `hc` r11-r18); `ur` places the same cells nine times (`sl`, `c4l`). 651
  transistors in this file, extraction clean. The cell's equations are in "Run 5"; the lines through the rows, the
  routing channels and the clocks in the sections of runs 1-4, corrected by "Run 10", Q (where L1-L3 lie), "Run 12"
  (the bus lines of the channel below r3) and "Run 13" (the supply metals and line A).
- **The package is traced as far as these photos allow.** Every part has had an independent review: the master row
  r5 in run 11 (rounds 9 and 10), the wiring outside the rows in run 12 (rounds 11 and 12), the loads west and
  south of the array in run 8, the supply metals to the region's edges in run 13 (round 13). Rows other than r5
  rest on the row comparisons (`mra_rows_px.py`, `cellcheck.py`) and the reviewers' 28-copy profiles.
  `tools/openports.py --prefix mra`: 0 open ends.
- **Re-read item R16 is done for this block** (run 14, 2026-12-23; "Run 14"): every channel of the row (28 places,
  29 transistors) and the four loads outside the rows were cut along and across their gates in the two chip-2
  shots, at all 19 rows (`tools/mra_r16.py`, `tools/wl_open.py`, `tools/amr_r16.py --gaps`). Every connection is
  as drawn. Two load plates had an edge in an open gap beside a metal drawn at the wrong place, sizes only: load 4
  (`_nx_n`) is 27/52, not 27/73; the carry-out load (`_co`) is 32/49, not 32/42.
- **Re-read item R11 is done for this file** (run 15, 2026-12-24; "Run 15"): the twelve distinct contacts that
  `tools/padjoin.py --file mra` lists (276 with the copies) were read in the master row by trap 16's tests. Every one
  is as drawn: the VCC and VSS rails with their widenings and lands are one sheet each, L1 and L3 run through their own
  pads, the straps reach their pads. Geometry only, six shapes: the VCC rail's widening drawn on past the NOR load's contact, the contact at the rail's
  foot moved 9 px onto its ring and its box widened, line A's leg at r10 and strap B's body drawn on their metal, L3's
  poly pad widened west (review rounds 15 and 16, no findings that change a connection).
- **From run 13** (no connection changed): the VCC feed at the array's foot runs east into a trunk x 12890-12978
  at the foot of the rail x 12957, which runs on south; north of y 7130 the chain column's VCC rail turns west as a
  strap onto `wl`'s VCC rail, the VSS rail turns west and north, the rail x 12437 runs straight on, none with a
  contact there; the VSS rail is x 12064-12116 (drawn 9 px west of that until now); line A's 10 px step in every
  row, line B's jog and the chain column's metal are drawn on their metal (cell `mra_rowm`); load 2's plate is
  drawn to its outline.
- **One `?` item is left in the file: load 2's tie** (`?B 12306,10279:12324,10300`; "Run 6", F5; "Run 13", X;
  AMB-074: two readings with the same nets). No other load of this build exists on the die and no copy of the
  corner lies in the open: these photos do not settle it.
- **In the channel between r3 and r4 the bus lines B and C each step up one track under the vss rail** ("Run 12",
  U): `r4_b0_q` (alias `cnt_bus_a` (old name)) and `r7_b0_q` have gates and no driver in the extraction; track C east of
  the rail is `ck_a`'s strap to the rail of rows r0-r3; `tc1_o4280` = NOT `r7_b0_q`.
- **All three pieces of the thin line outside rows r4-r10 float** (runs 7 and 12).
- **All three counters have a carry-in of 1** (`rc_ci`, `hc_ci`: run 8; `hsw_ci` (old name) is `rc_ci`: run 9). Each increments
  on every pulse of its own master clock on which its L3 is low (not simulated).
- **Line A's top piece is `rc0_q_buf`** (`cnt_la_a` (old name); run 9), so `cnt_la_a_n` (I1 in `wl`) = NOT `rc0_q_buf`.
- **L1, L2 and L3 are drawn on their metal** (run 10, Q; cell `mra_l123`). The contact (12567,13005) is on L3's
  foot (`rc_l3`). The thin line over `mgate`'s box and L3 over `_nx_n`'s box are pass-overs in all 19 rows (run 10,
  O and P); a break inside one of a box's two outline bars (13-16 px) is not excluded by the photos.
- **Node b of the cell is vss** (run 7): the reset's transistor (gate `rst_cnt`) joins `_m` to vss. `_q_buf`'s poly
  east of the rail x 13025 is a stub in all 28 copies (run 11).
- **Firm in every one of the 28 copies**: `_ci_n`, `_co`, `_nx_n`, `_m_n` = NOT `_m`, `_d` = NOT `_m_n`, the bit's
  output, and `_nx_g` = NOT(`_nx_n` | L3 | (master clock AND reset line)); firm too: `rc_ci` = 1 (also the carry
  into `hsw0`), `hc_ci` = 1, `rc_lo4_set` and `hc_lo4_set` with their loads, `rc0_q_buf_n` = NOT `rc0_q_buf`.
  **Marked**: `_q_n` = NOT `_q` and `_q_buf`, by load 2's tie alone.
- Full extraction with run 14: 2,564 nets, 5,418 transistors, 0 errors, 0 warnings (as on main before the run).

## Run 15 (2026-12-24): re-read item R11, the contacts that two metal items touch

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad) for this file.
`.venv/bin/python tools/padjoin.py --file mra` lists 276 contacts that one metal item covers and another only grazes;
they are twelve contacts of the master row r5 (y 9915-10403) repeated in the rows' and `ur`'s copies, one at the array's
foot and one in row r10 alone. Each was read in the master row in both metal shots and the clean shot (text maps and
profiles; six views at 3-5x: `r11_ABD_metal.png`, `r11_ABD_clean.png`, `r11_C2.png`, `r11_EFG.png`, `r11_HI.png`,
`r11_J.png` in `cache/scratch/mra/`). Ten pieces, two batches of five. **All are as drawn: no connection changes.**
Six shapes were put on their features, geometry only, two by the tracing (pieces A and C) and four from the
review (rounds 15 and 16; "Review").

Commands, all run in the working tree: `tools/t.sh mra textmap.py X0 Y0 X1 Y1 2` (map 1 chip 2's metal shot, map 2 chip
1's, red / 16 as a hex digit; map 3 the clean shot) and `tools/t.sh mra px.py row|col ...`. Numbers are red/green/blue.
In this array bare ground reads `A` in map 1 and 8-9 in map 2, metal `B`-`F` in both, open poly `A` with green under
about 135 and blue under 62.

The contacts of this file's cells that `padjoin.py` lists with one of **`ur`'s or `larr`'s** metal items (the VSS land's
(3311, 6724 ...) nine times, (3261,10901), (3626,10871), L1's and L3's pads at (3686,8698), (3785,8770), (3686,10607),
(3785,10679)) are those files' metals at their own places and are left for R11 in `ur`.

### Batch 1: the chain column, the array's foot and line A's arm

**Piece A: the VCC rail x 11893-11941 and its west widening (`M 11882,9995:11900,10340`, cell `mra_rowm`); contacts
(11912,10025), (11912,10065), (11910,10172), (11897,10348). One metal; as drawn.** The widening is the rail's own
outline (run 13), not a second line: there is no edge line inside the sheet between it and the rail's body.
- Row y 10025 (`px.py row 10025 11862 11950 3 metal,metal1`): edge line x 11880-11883, bright metal x 11886-11889
  (177-183 / 170-210), the hole's ring x 11892-11904, centre x 11907-11919, ring x 11922-11928, bright x 11931-11937,
  edge line x 11940-11943. The same at y 10065 and y 10172 (centre x 11904-11916).
- The NOR load's contact (`textmap.py 11862 10316 11950 10384 2`): centre x 11890-11908, y 10342-10354, ring y 10334-10340
  and y 10356-10360; on the rows just north and south of the ring the metal is bright without a break from x 11886 to
  x 11922 (y 10330: 143-180 / 147-191; y 10364-10366), into the rail's body. The lines round it are the VCC box's outline
  under the rail: a bar y 10322-10328 that stops at x 11926 (the rail is bright east of it on those rows), a line
  x 11925-11928 on y 10322-10370 only (6 px; absent at y 10316 and y 10390), a bar y 10368-10372. Green pits in the clean
  shot at x 11892-11896, y 10340-10346.
- **Geometry**: the widening runs on past this contact: at y 10364 the metal's edge line is at x ~11882 and its body
  begins at x 11885-11888, as at y 10110 (`px.py row 10348` / `10364` / `10110 11866 11894 1 metal,metal1,acid1b --r 0`),
  so `M 11882,9995:11900,10340` is drawn to y 10372. The line x 11871-11873 west of it is the VCC box's outline (tan
  inside it in the clean shot from x 11875), not the metal's edge: the tracer first drew a bulge to x 11875 from it,
  which round 15 refuted. The contact was 63 % under the drawn rail.

**Piece B: the VSS rail x 12064-12116 and the VSS land (`M [ 12056,10062 12112,10003 12192,10003 12192,10088 12056,10088
]`, cell `mra_chain`); contact (12118,10063). One sheet; as drawn.** `textmap.py 12036 9960 12204 10110 3`: on y 10044-10050
the metal is bright from x 12078 to x 12183 but for one 6 px line that moves west by 3 px a row (x 12093 at y 10020,
x 12063 at y 10050): the diagonal edge of the poly band underneath, with a second one 40 px from it. No line follows the
rail's east edge (x 12116) through the land's rows. The contact: centre x 12111-12123, y 10056-10071, ring x 12099-12108
and x 12123-12132, with the rail's bright body west of the ring and the land's east of it.

**Piece C: the VCC rail's foot and the feed east (`M 11917,17064 x12230 w=44`); contact at the foot. One sheet; as drawn,
the contact moved onto its ring.** `r11_C2.png` (5x, three shots) and `textmap.py 11876 16990 11990 17100 2`: the VCC box
(x ~11910-11962, y ~17022-17068) lies under the rail's foot; chip 1 shows the ring with a bright centre at x 11928-11942,
y 17040-17052 (row y 17046: ring x 11922-11926 and x 11944-11948), the clean shot the pits at x 11930-11945,
y 17035-17050. Bright metal on every side of the ring in chip 1: x 11912-11920 and x 11950-11960 on the row y 17046,
the rail's west part x 11896-11904, and south of the box (y 17070-17086) from x 11894 east into the feed. The lines
x 11906-11910 and x 11962-11966 are the box's outline, 4-6 px each. **Geometry**: `C 11925,17040` is now `C 11934,17046`, and the box's east edge is x ~11963 (drawn 11955 until round 15).
Not redrawn: the feed's metal also covers x 11893-11917 on y 17060-17086 and the box's north-east corner (same net).

**Piece D: node q's top pad (`M 12209,10047:12250,10088`) and its line south (`M 12238,10060 y10276 w=24`); contact
(12226,10066). One metal; as drawn.** `textmap.py 12194 10030 12266 10150 2`: centre x 12218-12234, y 10062-10076; east
of it one dip of 4 px (x 12236-12238, 7-8: the hole's wall) and then the line's bright column x 12240-12246 (`A`-`D`)
on y 10056-10082; south of the ring (y 10082-10088) the metal is bright right across, x 12210-12244. The bar
y 10090-10096 across the line (6-8 px in both chips) is the south edge of the diffusion box (`D 12209,10045:12260,10092`).
North of the pad the columns x 12238-12248 read `A` in chip 2 and 5-8 in chip 1 on y 10030-10046: open ground and the
tie box there, no metal (the line does not run on north).

**Piece J: line A's arm onto row r10's contact (12375,12454) (`M 12285,12404 x12370 y12446 w=12`; run 9, M). As drawn.**
`textmap.py 12334 12384 12410 12480 2` against the master row, where there is no arm (`textmap.py 12333 9912 12409 10008 2`):
in r10 metal (`C`-`E`) on y 12400-12404 from x 12334 to x 12376, then down x 12360-12378 to y 12414, and again on y 12432-12438 right
up to the ring (y 12440-12446, as long as the master's, y 9968-9974), where the master has ground (`A`) on both stretches.
Between, y 12416-12430, both metal shots are dark in r10 and in the master alike (the poly row's edge and the box's
outline); the clean shot there is pink (red over green by 40-48) on x 12362-12376 in r10 and green in the master: the
metal was there. That stretch is run 9's reading, repeated; nothing new decides it.

### Batch 2: the pads of L1 and L3, `_nx_n`'s strap, strap B

**Piece E: L1 (`mra_l123`, body x 12493-12507) and its pad (`M 12478,10027:12510,10058`); contact (12493,10041). L1 runs
through its own pad; as drawn.** `textmap.py 12464 10010 12530 10076 2`: the line's body x 12492-12506 (`B`-`C`) down to
y 10022, the ring y 10024-10036, centre x 12490-12500, y 10038-10048, ring y 10050-10064, the body again from y 10066.
On the pad's rows nothing bright lies beside the ring: x 12478-12488 and x 12502-12510 are ring, x 12514 on is ground.
Green hole in the clean shot, y 10040-10050.

**Piece F: L3 (body x 12579-12593) and its pad (`M 12572,10095:12610,10130`); contact (12592,10113). L3 runs through its
own pad; as drawn.** `textmap.py 12556 10076 12630 10148 2`: body x 12578-12592 to y 10082, ring to y 10104 (it takes in the
poly pad's north edge), centre x 12582-12596, y 10106-10120, ring y 10122-10126, body again y 10130-10134. East of the
centre a 6 px wall (x 12598-12602) and the pad's own flank x 12604-12610 (y 10104-10128), then the pad's edge and
ground from x 12618. L2 (x 12536-12550) is 20 px clear of the pad.

**Piece G: `_nx_n`'s pad (`M 12612,10254:12648,10290`) and the strap north to the bar (`M 12632,10260 y10173 w=17`);
contact (12629,10271). As drawn.** `textmap.py 12596 10150 12670 10304 2`: the strap's metal x 12620-12636 from the bar
(y 10166-10188) to y 10252, with three bars of 6-8 px, each on an edge the trace draws under it: y 10190-10196 (the south
edge of `D 12543,10152:12684,10192`), y 10216-10222 and y 10240-10244 (the two edges of the poly row y 10223-10239). Then
the ring, y 10254-10266, as long as the ring on the pad's free south side (y 10280-10292), and the centre x 12622-12632,
y 10268-10278.

**Pieces H and I: strap B (`M 12852,10100:12868,10300`) and its two pads; contacts (12857,10087) and (12858,10292). As
drawn.** `textmap.py 12824 10050 12896 10326 2`, `px.py col 12858 10240 10330 2` and `row 10292 12826 12900 2`, `r11_HI.png`.
- Top: centre x 12852-12862, y 10082-10096, the pad's south flank bright x 12842-12868 on y 10102-10106, one bar
  y 10108-10114 (8 px, on the south edge of `D 12797,10022:12880,10108`), the strap x 12854-12866 from y 10116.
- Down the strap: bars y 10128-10134, 10166-10176 and 10198-10210 where rows and box edges cross under it.
- Bottom: the strap bright to y 10264 (148-244 / 138-207 on x 12858), a bar y 10266-10274 (on the south edge of the
  diffusions that end at y 10270 and the large poly's north edge, y 10273), a half-bright stretch of the strap's own
  width (x 12854-12866, 80-101 / 98-132) on y 10276-10280, the ring's wall y 10282-10284, the centre x 12850-12862,
  y 10286-10298, and south of it 20 px of dark (y 10300-10318). The dark north of the centre is as long as the dark
  south of it, and the bar in it is 8 px: no room for a line's end, a gap and a pad's edge. This is the weakest of the
  ten by test (b), since the rings east and west are 8-10 px: the pad is hardly wider than its ring (x ~12842-12872).
- East and west of the bottom pad the ground is the large poly in the open, not metal: x 12878-12886 reads 153-162 /
  103-134 / 49-61 in chip 2 and 110-142 / 58-93 / 29-44 in chip 1, x 12832-12838 the same; the line x 12886-12908 is 14 px
  clear of the ring. The hole is greenish in the clean shot (105-144 / 110-123 / 55-74 on x 12850-12864).

## Run 14 (2026-12-23): Re-read item R16, every channel of the row cut in the chip-2 shots

Re-read item R16: the fourth column was read on 2026-11-15 from a class map of the clean shot's median
(`tools/classmap.py`), which is wrong in the open and in the gaps between metals (trap 18). Runs 5-11 re-read the
cell and its reviews (rounds 9 and 10 for the master row) read it in the clean shot; this run reads every channel
where R16 asks, in the two chip-2 shots, where open poly is orange. **No connection changed; two load plates
changed size** (`tools/t.sh mra sameconn.py 9ce99fdc` and `.venv/bin/python tools/sameconn.py 9ce99fdc`: both
`connections identical`).

**Method** (all text; 7 views for the overlays and for what the numbers left open):

- `.venv/bin/python tools/wl_open.py 11780 9890 13050 10400 --cal`: drawn diffusion 170/133/84 (s 61), drawn poly
  167/121/59, nothing drawn 165/143/84 (s 27) in the chip-2 metal shot; 27% of the row is clear of metal by 9 px.
  The same tool over each of the 19 rows' windows, and `tools/amr_r16.py --gaps` (poly colour in both metal shots
  within 9 px of a metal, where `wl_open.py` does not look), give the places that differ from the drawing.
- **`tools/mra_r16.py`** (new): `--channels` lists the drawn channels of the master row (poly over diffusion with
  no buried contact: 28 places, 29 transistors) with how much of each lies under metal, in the open and in a metal's
  margin. Without arguments it cuts each along and across its gate with `tools/wl_edges.py` and prints, under the
  shots' lines, each boundary of the channel against the nearest dark line of each shot and each drawn run that is
  clear of metal with its colour class in the chip-2 shots; `--rows all --brief` prints only what fails, for the 19
  rows; `--cut row|col C P0 P1` is one cut of your own in the master's coordinates.

**The channels** (master row `rc5`; W/L as extracted; "under / open / gap" in percent of the channel's area):

| N | Transistor | Channel | under / open / gap | Read |
|---|---|---|---|---|
| 1 | `_co` pull-down, gate `_q_n`, 57/24 | 11798-11855 x 10168-10192 | 84 / 0 / 15 | gate row orange both sides of the rail (143/100/56, 146/107/51); edges x 11799 and x 11857 |
| 2 | `_co` pull-down, gate `_ci_n`, 57/22 | 11798-11855 x 10254-10276 | 84 / 0 / 15 | the same; edges x 11799, 11856 |
| 3 | `_tab` pull-down, gate `_q_n`, 70/20 | 11803-11823 x 10022-10092 | 95 / 0 / 4 | under metal; edge lines y 10022, 10091 along the gate |
| 4 | `_co` load, 32/49 | 11820-11869 x 10340-10372 | 79 / 1 / 18 | **plate's east edge moved** from x 11862 to x 11869 (below) |
| 5 | `_ci_n` load, 31/55 | 11897-11928 x 10207-10262 | 100 / 0 / 0 | under metal; edges x 11897, 11927 and y 10207, 10265 |
| 6 | `rc5` load, 85/39 | 11945-11984 x 10003-10088 | 32 / 30 / 37 | plate orange in the open (166/129/57); the strip's lines y 10007 and 10091 cross it; diffusion east (177/131/90) |
| 7 | `_ci_n` pull-down, gate `_co` of the row below, 54/23 | 11963-11986 x 10268-10322 | 77 / 0 / 22 | lines y 10268-10273 and 10327 along the gate (in the gap beside the metal; dim) |
| 8 | `rc5` pull-down, gate `_m_n`, 239/22 | 12023-12212 x 9971-10088 | 30 / 58 / 10 | horizontal band orange x 12121-12210 (165/114/51); the diffusion north of it is a strip of its own between lines y 9954 and y 9971 (`--cut col 12150 9935 10040`), absent east of x 12212 (`--cut col 12240 9938 9985`); the patch west of the diagonal (12040-12058, 9950-9997) is field (165/141/83, stripped red equal to green, a line y 10002 between it and the node below) |
| 9 | selector, gate `_ci_n`, 57/21 | 12079-12136 x 10175-10196 | 66 / 10 / 23 | edges x 12078, 12136; poly east of the rail 159/130/57 |
| 10 | selector, gate `_co` of the row below, 57/23 | 12079-12136 x 10233-10256 | 65 / 18 / 15 | edges x 12078, 12136; poly 169/131/59 |
| 11 | `_q_buf` pull-down, gate `_q_n`, 52/17 | 12198-12250 x 10188-10205 | 47 / 35 / 16 | edges x 12201, 12253; poly 166/123/55 |
| 12 | `_q_n` pull-down, gate `_q`, 53/24 | 12227-12251 x 10283-10336 | 0 / 94 / 5 | open: poly 177/137/64 between lines y 10282 and 10335; diffusion on both flanks (171/138/84 and 171/138/85; stripped 161/140/77 and 142/109/52) |
| 13 | slave's hold device, gate vss, 16/82 | 12264-12346 x 10072-10088 | 45 / 12 / 42 | the strip's lines y 10070 and 10091 cross the poly (158/116/58, 164/122/61) |
| 14 | `_q_n` load (load 2), 23/53 | 12326-12379 x 10305-10328 | 0 / 100 / 0 | open: plate 181/130/55 between lines x 12324 and 12383, strip lines y 10302 and 10331; diffusion west and east (163/130/77, 178/136/87) |
| 15 | `_q_buf` load (load 1), 25/50 | 12350-12400 x 10169-10194 | 1 / 80 / 17 | open: plate 176/132/60 from x 12353 to the rail's edge line x 12409 (drawn to x 12400); strip lines y 10169, 10197 |
| 16 | `_nx_g` load (load 3), 27/48 | 12481-12529 x 10163-10190 | 30 / 26 / 42 | plate orange in the gap west of L1 from a line x 12473 (172-179/140-150/65-68; drawn from x 12481); strip lines y 10165, 10194 |
| 17 | `_nx_n` load (load 4), 27/52 | 12496-12548 x 10303-10330 | 47 / 18 / 33 | **plate's west edge moved** from x 12474 to x 12496 (below); its south edge from y 10332 to y 10341 (review round 14) |
| 18 | master's pass gate, gate `rc_ck_m`, 63/21 | 12547-12610 x 10036-10057 | 30 / 23 / 46 | band 161/131/57 in the gap; lines x 12543 and x 12613; plain ground north and south of it (col 12572: lines y 10034 and 10062) |
| 19 | `_nx_g` pull-down, gate L3, 50/22 | 12578-12600 x 10142-10192 | 65 / 0 / 34 | under L3 and in its margins: lines only (y 10139 and 10194 along; x 12574 and 12598-12603 across) |
| 20 | `_nx_n` pull-down, gate `_nx`, 30/23 | 12626-12649 x 10319-10349 | 0 / 96 / 3 | open: poly 166/128/61 between lines y 10318 and 10355; diffusion east (175/137/86; stripped 161/145/82; `--cut row 10330 12595 12700`), the west flank under the nb strap's metal |
| 21 | `_nx_g` pull-down, gate `_nx_n`, 48/27 | 12653-12680 x 10052-10100 | 0 / 96 / 3 | open: poly 167/130/58 between lines y 10050 and 10103; diffusion west (171/136/85; stripped 151/130/68); the east flank lies in the rail's margin (line x 12692) |
| 22 | `_m_n` pull-down, gate `_m`, 62/17 | 12730-12747 x 10120-10182 | 83 / 0 / 16 | under the rail's edge: lines only (y 10116 and 10185 along; x 12727-12731 and 12743 across) |
| 23 | `_d` pull-downs, gate `_m_n`, 110/21 and 20/20 | 12746-12855 x 10205-10270 | 30 / 17 / 52 | band orange in the three gaps (158/131/60, 160/124/59, 168/129/56; `--cut row 10236 12725 12880`); `_d`'s band south of it diffusion in the gaps (164/134/90; chip 1 158/113/71; `--cut row 10259 12735 12895`); the vertical strip x 12834-12855 poly from y 10185 to 10247 with one line across it, y 10207, the vss band's north edge (`--cut col 12843 10185 10290`): no line at y 10225, so the corner is channel too (drawn poly without diffusion: Not done 6) |
| 24 | reset's transistor, gate `rst_cnt`, 121/21 | 12813-12880 x 10033-10108 | 55 / 1 / 42 | the leg in the gap x 12822-12838 has poly's colours (129/114/47; chip 1 107/80/42) between lines (`--cut row 10085 12785 12895`); the bar's lines y 10030 and 10048-10057 (`--cut col 12850 10005 10075`) |
| 25 | `_m_n` load, 37/40 | 12872-12912 x 10131-10168 | 31 / 21 / 46 | plate 170/137/56 in the gap; strip lines y 10132, 10170; lines x 12872, 12914 across; diffusion east 162/129/88 |
| 26 | master's feedback device, gate vss, 19/82 | 12882-12964 x 10319-10338 | 52 / 12 / 35 | the strip's lines y 10318 and 10339 cross the poly in all three shots; poly 153/129/57 over it (blue 57; red over green 24, under the tool's 30) |
| 27 | `_d` load, 40/32 | 12940-12980 x 10222-10254 | 97 / 0 / 2 | under metal |
| 28 | slave's pass gate, gate `rc_ck_s`, 107/21 | 12947-12998 x 10030-10107 | 82 / 8 / 8 | under metal; lines along the gate |

The four loads outside the rows (`tools/wl_edges.py`, both ways; `wl_open.py` and `amr_r16.py --gaps`: no group):
`rc_lo4_set`'s (11347-11377 x 11838-11895; plate lines y 11836 and 11895), `rc_ci`'s (11340-11371 x 12203-12262;
plate orange from x 11323 to 11381 with the strip's lines x 11341 and 11366 under it), `hc_lo4_set`'s (11854-11905
x 17032-17060; plate y 17016-17082, strip lines y 17032 and 17061) as drawn; `hc_ci`'s lies wholly under metal.

**What changed** (geometry; the same nets):

1. **Load 4's plate does not reach into the gap between the VCC rail and L1.** Drawn `P 12474,10286:12548,10332`;
   now from x 12496. In the gap (x 12466-12488) the chip-2 metal shot has no poly at any of the 19 rows (strip's rows,
   x 12472-12484, y 10310-10322: 156-171/126-140/75-87, blue 75-87; chip 1 153-162/114-120/70-77), where load 3's
   plate in the same gap, 140 px north, is orange (142-169/111-135/48-67; chip 1 132-163/85-111/39-52). What the gap
   holds is the strip between its edge lines y 10302 and y 10332 (`tools/wl_edges.py col 12478 10262 10350`, four
   shots), redder than the field north and south of it in both metal shots. Under L1 the clean shot has the strip's
   tan to x 12494, the plate's red outline at x 12496 and salmon from x 12498 (`px.py row 10316 12484 12512 2
   acid1b,acid`). **At `ur`'s `sl0`, where no L1 lies over the cell, the plate is in the open**: `tools/wl_edges.py
   row 10882 3640 3760`: the rail, a line x 3658, diffusion 164/125/78 to x 3682, a line x 3687 (x 12494 in the
   master), poly 166/122/57 to a line x 3747 (overlay `r16_load4_sl0.png`). `ur`'s eight other copies read as `mra`'s
   rows. W/L 27/52 (was 27/73). The plate's south edge is y ~10344, not y 10332 (review round 14): drawn to y 10341.
2. **The carry-out load's plate runs 7 px further east.** Drawn `P 11820,10333:11862,10378`; now to x 11869. East
   of the VSS rail's metal (edge line x 11857) the plate is orange to a line x 11873 at all 19 rows and at `ur`'s
   nine (x 11863-11869, y 10350-10368: chip 2 144-173/108-126/47-59, chip 1 119-152/71-99/38-55); `tools/wl_edges.py
   col 11866 10290 10395`: poly from y ~10328 to y 10381 with the strip's lines y 10342 and 10371 across it (overlay
   `r16_coload.png`). W/L 32/49 (was 32/42).

**What the scans listed and is not a difference**: strips 2-5 px wide along a poly's or a diffusion's edge (the
line's shoulder: `wl_open.py`'s limit); "diffusion" south of the row at x 12653-12672 and east of the chain
diffusion at y 9955-9965 in some rows (the stripped shot's red drifts by row there; the metal shot has field's
colour in every row, with a line where the drawn diffusion ends); a 7 px run of channel 9 at `hc2` and of channel
25's flank at `hsw3` (dim in one shot, the lines where the master has them). `--rows all --brief` after the two
fixes: no boundary of a channel without its line and no run of the wrong class but those five and the cuts that
run along a diagonal or a box's edge (channels 8 and 24, read by the cuts named in the table).

**Limits**: Not done 7.

## Run 13 (2026-12-12): the supply metals to the region's edges, and the lines drawn on their metal

Tom Seddon's session (an unattended run), Claude Fable 5.2; written 2026-12-12 06:25 +0000. A batch of five small
pieces from the Not done list of run 12 (its items 2, 5 and 6): no transistor, no net and no connection changes
(`tools/t.sh mra sameconn.py 8f59f479` and `.venv/bin/python tools/sameconn.py 8f59f479`: connections identical).
The survey with every command is `cache/scratch/mra/survey-run13.md` (not committed); images `r13_*.png` there.

### X. Load 2's tie (AMB-074): no other copy of the build on the die; the plate drawn to its outline

- **The search AMB-074 asked for finds nothing.** `tools/t.sh mra findcell.py 12296 10262 12420 10346 --min 0.55
  --layer acid1b --orient 0,m0,180,m180,90,m90,270,m270 --cell x`: 43 hits, of which 27 of the 28 known copies of
  the cell score 0.85-1.00 (19 at x 12357-12359, 8 at x 3551, `ur`'s; its `sl0`, under a wide metal, scores under
  0.55) and the best of the rest, 0.61, is a different load, mirrored, beside `sl0` at (3713,10870) (corrected from
  review round 13: this first said "the 28"). So neither way of settling the tie is open: no copy of the corner
  lies in the open without line A, and no other load of this build exists. The item stays `?B`, with both readings
  on `_q_n` (F5 of run 6).
- **A lead from review round 13, not a result**: at `ur`'s `sl0`, where the foot of `ur`'s VCC rail covers the
  corner, the notch's centre (master x 12320-12324, y 10290-10296) reads dim pink (116-160/77-105) in the clean
  shot, the ratio of field under that same metal, where it is green at r5 and at `sl2`; a tan-ish sliver at master
  x 12315-12318 lies beside the single dark band x 12308-12312. That speaks against the window at the notch
  (reading (i)) and for the stub's end on the g1 box's ring (reading (ii)); it proves neither.
- **The plate is drawn to its outline** (geometry; the old Not done 6). `px.py row 10282`, `row 10293` and `row 10318
  12296 12394 3 metal,metal1,acid1b,acid`: on the channel row the poly's orange is x 12326-12377 between edge lines
  x 12320-12323 and x 12380-12383, with plain diffusion (blue 85-89 in chip 2's metal shot) at x 12311-12317 west
  of it; on the stub's row (y 10282) the orange begins at x 12314, with one dark band x 12302-12311 west of it and
  no green in the clean shot there; on the notch's row (y 10293) x 12314-12323 is greenish in the clean shot
  (105-114/142-147/77-83). Drawn `P 12326,10276:12379,10338` (it was x 12315-12375) and the stub `P 12318,10276:
  12330,10288` (from x 12318, clear of the g1 box, so that the tie is the `?B`'s alone); the `?B` is moved onto the
  corner both readings name, `?B 12306,10279:12324,10300` (it was `12306,10301:12324,10332`, on the old plate's west
  part). Load 2's channel is now 53 long (it was 60).

### Y. The VCC feed runs east into a trunk at the foot of the rail x 12957 (the old Not done 5)

- The feed's metal is y ~17042-17086 (`px.py col X 17010 17110 4 metal,metal1,acid1b`, X = 12300, 12480, 12560,
  12700, 12850: edge lines y 17034-17038 and 17086-17090) and runs on east from x 12510, where run 8 stopped, to
  x ~12890. There the rail x 12957 has widened into a trunk x ~12890-12978 (from y ~17040), which takes the feed
  and runs on south through the bottom bus field over its poly rows (seen to y 17340; views `r13_feed_e.png` 2.2x,
  `r13_feed_s.png` 2.4x, metal and clean shot, every trace outlined). Drawn `M 12220,17064 x12934 w=44` and the
  trunk's head `M 12890,17040:12978,17100`; the port is the trunk at y 17100.
- Nothing under the feed east of `hc_ci`'s load: the clean shot is pink (field) and interference green, with no
  tan. `eof`'s poly column x 12733-12756 crosses under it: two edge bars of 7 px (x 12730-12736, 12752-12758) with
  bright metal between in both metal shots and the column's salmon, without a pad, in the clean shot (`px.py row
  17064 12720 12772 2 metal,metal1,acid1b`). The dark spots on the feed are at different places on the two chips.

### Z. The supply metals north of y 7130, to the region's edge (they ended as ports at y 7130)

Views `r13_top.png` (0.95x), `r13_topl_m.png` (2.9x), `r13_topvcc.png`, `r13_topx.png` (5x) and `r13_topvss.png`
(four shots); overlay `r13_o_top.png`.

- **The chain column's VCC rail (x 11893-11941) turns west** at y ~7025 as a strap y 6973-7025 (`px.py col 11800
  6960 7040 3 metal,metal1`: edge lines y 6972 and 7026-7029; rounded east end at x ~11942) and runs on west onto
  `wl`'s VCC rail x 11605-11655 (`px.py row 7000 11590 11720 5`: metal right through). Drawn to x 11690.
- **The VSS rail turns west** at y ~6938 as a strap y 6887-6938 (`px.py col 11920 6872 6950 3`) and north again at
  x 11825-11876 (`px.py row 6860 11810 11890 3`), on past y 6820. Drawn to y 6850. **The rail itself is x ~12064-
  12116, not x 12056-12106 as it was drawn through all rows since the first run** (review round 13): edge lines at
  x 12061-12064 and x 12115-12118 in both metal shots (`px.py row Y 12046 12126 3 metal,metal1`, Y = 6975, 7060,
  7100, 9300, 12950, 15000, 16900). Redrawn `M 12090,7130 y16945 w=52`, the strap with it; the strap's east end is
  flush with the rail's east edge (overlay `r13_fix_vss.png`, 4x). No contact under the 9 px gained.
- **The VCC rail x 12412-12462 runs straight on north** past y 6850 (`px.py col 12437 6850 7134 4 metal,metal1`).
- **No contact on any of them up there.** The dark dots on the two straps lie at different places in chip 2's and
  chip 1's metal shot, and the clean shot is plain pink (field) under both straps. The VSS strap passes over `wl`'s
  poly column x 11977-11993 (the wire of `rc_eq_r7`): the column keeps its width, no pad, no hole in the clean shot;
  a ring-like spot at (12008,6912) in chip 2 is absent in chip 1. The VSS strap's east end and the rail x 12437 lie
  over `eof`'s two large diffusions (x 12094-12525) and `wl_h0`'s row: no ring (the rail's column profile has bars
  only at the edges beneath, y 6930-6942, 6962-6966, 6998, 7082), as `eof` run 76 read them.
- **The rail x 11893-11941 is about 9 px wider on its west side through the body of every row**: its west edge
  line is at x 11889-11891 at a row's ends (master y 9960, 10380, 10410; also at y 7080 and y 15000) and at
  x 11880-11883 for master y 10000-10320 (`px.py row Y 11868 11900 3 metal,metal1`). That is the "rail at
  x 11882-11936" of run 6; the rail itself is where it was drawn. The wider part is in the new cell `mra_rowm`.

### AA. Lines seen off their drawing and redrawn (the old Not done 6); all the same nets

- **Line A** steps 10 px east in every row: body x 12279-12291 down to master y ~10198, a diagonal to x 12288-12301
  by y ~10210, there to y ~10296, back by y ~10314 (`tools/mra_strap.py --centres --x0 12262 --x1 12318 --thr 170
  r5`, and `--y0 10186 --y1 10324 r0 r12 r18`: the same in the four rows, both metal shots). New cell `mra_rowm`
  (one row's piece of line A and the rail's wider part), 19 copies, with the pieces outside the rows drawn out: the
  three pieces of line A end where they did (y 7265; 12885; 13030 and 14965; 15010 and 16940).
- **Line B** jogs at master y ~10138, over load 1's tie box (`mra_strap.py --centres --x0 12312 --x1 12362 r5 r12`:
  x 12325-12333 to y ~10124, dark y 10130-10142, x 12337-12347 from y ~10148). It was drawn with the jog at y 10152.
- **The chain column's metal** (`mra_link`, and the five strips drawn out for r3, r6, r10, r14, r18): head y 10160-
  10172, body x 11958-11972 to y ~10270, x 11970-11982 from y ~10282, 12 px bright (`mra_strap.py --centres --x0
  11946 --x1 12000 r5 r12`; `r13_rail917.png`). Drawn 16 wide with the jog at y 10276 (it was 22 wide, jog at
  y 10250). `ur`'s seven copies of `mra_link` change with it (overlay at `sl2`: `r13_o_ur_chain.png`).
- **The row's vss box under the rail x 12720** has its north edge line at y 10316, with pink field north of it
  (`px.py col 12712 10196 10372 4 acid1b,metal1,metal`; the same at r12): `D 12689,10318:12752,10363` (from y 10304
  until now).
- **Row r10's chain poly west of the array** is y 12902-12925 (`px.py col 11850` and `col 11760 12884 12936 3`):
  drawn from y 12902 (it was 12897).
- Left as drawn, within 4 px: the band from R's top to node X (y ~10149-10163, drawn 10153-10166), and the vss
  band east of the rail x 12720 (edge line y 10201-10207, drawn from y 10205).

### BB. Looked at, nothing to draw

- **The six contacts on `cdp4`'s rail over the loads' VCC diffusion** (run 8, H4): six rings, on the six drawn
  contacts, in all four shots (`r13_rings.png`, 2.7x). `regs`'s "seven" is a miscount.
- **The salmon patch on `rc_ci`'s column at y 12548-12596** (run 8, H1): only chip 1's clean shot has it. Both metal
  shots and chip 2's stripped shot show the same open orange poly along the column on and off the patch (`px.py
  col 11398 12500 12640 6 metal,metal1,acid1b,acid`); the column lies in a 28 px gap between two bus metals whose
  protected margins nearly meet (`px.py row 12572 11360 11430 3`). An artefact of that shot (trap 2).
- **Seen in `ur`, not mine**: at `ur`'s copy `sl2` a bright metal lies where line A lies here (about x 3478-3495,
  y 9820-9900) and no trace outlines it (`r13_o_ur_ab.png`, one view at 3x). And (review round 13) over `sl0`'s
  load 2 the foot of `ur`'s VCC rail x 3630 widens west, about x 3487-3605, y 10854-10896, with no metal drawn
  there (`px.py row 10884 3470 3620 6 metal,metal1,acid1b`: bright in both metal shots from x 3488 to 3614; contacts
  on it not looked for). Leads for `ur`'s row.

## Run 12 (2026-12-12): the wiring outside the rows re-read; bus lines B and C step a track under the vss rail

Tom Seddon's session (an unattended run), Claude Fable 5.2; written 2026-12-12 05:30 +0000. One group: the routing
channels and the lines outside the rows (x 11640-13070; the top rows y 7100-7290, the channels below r3, r6, r10
and r14, the array's foot, group lines A and B), drawn in runs 1-4 and never independently reviewed (the old Not
done 1; re-read item R71's remainder for `mra`). No transistor is new. Two connections change (U, V); the rest is
as drawn or geometry (W). Method: `tools/bd1_audit.py X0 Y0 X1 Y1 --only mra` over each region for the places to
look at, then `tools/textmap.py` under every rail a poly row crosses, `tools/px.py` profiles, and views at 3.5-5.5x.
The survey with every command is `cache/scratch/mra/survey-run12.md` (not committed); the images named below are in
`cache/scratch/mra/`.

### U. Bus lines B and C of the channel between r3 and r4 each step up one track under the vss rail (trap 10)

The fourth run drew the six poly bus lines (y 9178-9413) straight from x 11640 to their east ends "followed in the
clean shot" at about 1x, with line A "starting under the vss rail at x 12700 (not resolved)". Under the vss rail
x 12696-12744 they are not straight (`r12_busB_rail.png`, `r12_busDG_rail.png`: 4x, both metal shots and the clean
shot; `tools/t.sh mra textmap.py 12684 9168 12766 9292 2`, the clean shot's map and chip 1's metal map):

| Row (track) | West of the rail | Under the rail | East of the rail |
|---|---|---|---|
| A, y 9178-9196 | nothing: open field (`px.py col 12674 9166 9300 3 all`: plain ground y 9166-9211) | poly from x ~12692 | on east into the wiring channel |
| B, y 9222-9240 | the row from x 11640 (orange poly at x 12674) | ends at x ~12710 on **leg 1**, poly x 12693-12710 from y 9196 down to 9240; field x 12712-12732; **leg 2**, poly x 12733-12750 from y 9222 down to 9266 | the row from leg 2 on east into the wiring channel |
| C, y 9266-9284 | the row from x 11640 | runs to x ~12750, the foot of leg 2 | from its pad (12767-12802) to the pad of the contact (13021,9276) |
| D, y 9310-9328; F, y 9373-9391 | | straight | |

So the poly from the west on track B turns north under the rail and is line A east of it, and the poly from the
west on track C turns north and is line B east of it. The evidence, piece by piece:

- **The two legs.** Clean shot, protected under the rail: salmon poly (203-221/160-168/114-118 at x 12695-12704 on
  `px.py row 9208 12686 12756 3`; 197-224/138-168/95-124 at x 12737-12749 on `row 9252 12686 12766 3`). Chip 1's
  metal shot has each leg's inner edge as a dark line under the rail's metal: x 12708-12712 from y 9198 to 9240,
  x 12730-12734 from y 9222 to 9262 (the text map). The legs' outer edges merge with the rail's own edge lines.
- **B's row is cut between the legs.** On x 12712-12732 the clean shot has the rail's field on B's rows
  (157-196/120-132/106-125 on `row 9208`; `px.py col 12722 9150 9250 4`: 163-173/132-138/111-119 for y 9206-9250 with
  no edge at y 9218 or 9242 in either metal shot, where `col 12706` has both), the same as the control, the field
  under the same rail between D and F (`col 12722 9296 9372 6`: 164-186/121-135/115-122 at y 9338-9362). B's north
  and south edge lines stop at x ~12710 in chip 1's metal shot and A's south edge line starts there.
- **C's row from the west does not reach the pad of the contact (12784,9275).** Its poly ends at x ~12750 (the
  clean shot's map) and the pad's begins at x ~12765; the 15 px between lie in the gap between the rail and the
  pad's metal. In that same gap A's and B's rows cross as poly and C's rows have none, in all four shots
  (`px.py col 12757 9166 9300 3 all`): both metal shots orange on A's rows (155-170/118-131/56-58) and on B's
  (152-158/104-112/46-58), dark on C's (74-90); the clean shot dark red on A's and B's rows (80-126/48-86/56-71),
  green on C's (109-129/144-152/59-81); chip 2's stripped shot red over green by 22-40 on A's and B's rows, by 6-14 on
  C's, and `textmap.py 12728 9244 12808 9300 2 --acid` has field values (0-3) at x 12752-12758 on C's rows between
  poly (F) on both sides. View at 5.5x in four shots: `r12_Cgap.png`. (The gap is narrow: the pad's edge line and
  the rail's take most of it. What carries the reading is the contrast with A's and B's rows in the same columns,
  and the leg's east edge running straight on past C's rows.)
- **The other rails and the rest of the channel.** `textmap.py X0 9168 X1 9424 3` over the VCC rail x 11893-11941,
  the VSS rail x 12055-12115 and the VCC rail x 12412-12462: five rows (B, C, D, E, G), each continuous at its own
  y. Over x 12926-13062: A, B and F run on east past x 13060; C ends at x ~13040 round the contact's hole
  (x 13019-13031, y 9270-9279); D ends at x ~13037, its pad down to y 9357 round the hole of (13021,9340)
  (x 13016-13025, y 9333-9348); the rail x 13013-13037 has no metal for y 9288-9306 (two pieces). Over
  x 12478-12700: E ends on its pad at x ~12538 (hole x 12514-12529: the contact (12521,9360)); G steps up to F by
  the vertical piece x 12650-12668.

**What follows** (extracted; `tools/sameconn.py 3d71dae8`, every trace file: ten differences, all of these):

- `r4_b0_q` (the line `wl`'s metal mD brings to track B at (11655,9228); in the west the thin metal x 6817 of
  `tc1`, `tc1_o2950` = NOT `r4_b0_q`) runs on east on track A: it is one net with `cnt_bus_a` (old name)
  (`@alias r4_b0_q cnt_bus_a` (old name)), which `mrach` draws on to (13425,9406).
- The line `wl`'s metal mC brings to track C at (11608,9272) is **not `ck_a`**. It runs on east on track B, which
  `mrach` draws on to (13425,9447). New name `r7_b0_q`. In the west it is `bw`'s line to the pad (7419,7387),
  `busl`'s piece ya, `tc2`'s and `tcw`'s pieces and the gate of `tc1`'s inverter: `tc1_o4280` = NOT `r7_b0_q`
  (it read NOT `ck_a` since the refresh of 2026-11-24). Six labels `ck_a` on that net are changed to `r7_b0_q`
  in `trace/busl.txt` (2), `trace/tcw.txt`, `trace/tc2.txt` (2) and `trace/tc1.txt`, as a commit of their own
  (b474ec44): with the old labels the full extraction warns that `ck_a` is on two unconnected nets.
- Track C east of the rail is a strap 270 px long: `ck_a` comes up the thin line's piece of rows r4-r10 from the
  cross-under below r10, through the contact (12784,9275), along the strap, through the contact (13021,9276) onto
  the north piece of the rail x 13025: the slave clock of `hsw`. That is as it was; only the line to the west is
  no longer on it.
- Both `r4_b0_q` and `r7_b0_q` have gates and no driver in the extraction: their drivers are beyond `mrach`'s
  east ends (x 13425), in `ucz`'s and `rdp2`'s region.

### V. The thin line's piece of rows r0-r3 has no contact on bus line A

`C 12783,9178` (drawn in the fourth run: "r0-r3 from a free top end to a contact on bus line A") is removed.
`tools/bd1_audit.py` listed it as the one drawn contact of the region with no hole. At 4x in four shots
(`r12_cA.png`; the control, the contact (12784,9275) of the same line 90 px south: `r12_cC.png`):

- the line keeps its width: `px.py row 9160 12750 12810 3 metal,metal1,acid1b` has its bright body at x 12766-12784,
  it doglegs east at y 9165-9177 like every row's foot, lies at x 12777-12790 over the poly and ends rounded at
  y ~9197, the poly's south edge. No pad; the control has a square pad of 40 px with a ring.
- all three stripped shots have solid poly through the centre (`px.py row 9187 12756 12810 3
  metal,metal1,acid,acid1,acid1b`, x 12777-12789): clean shot 215-225/163-173/118-122, chip 1's fringed shot
  208-218/152-161/94-109, chip 2's 55-123/47-101/17-49 (dark); the control (`row 9276 12762 12804 3
  acid,acid1,acid1b`, x 12780-12786) has a hole in each: 155-167/152-172, 143-172/143-167, 155-171/127-144 (pale).
- the bright spot between two dark bars is what the line shows in every row where it passes over the next row's
  top poly row (`tools/mra_rows_mosaic.py 12745 10360 80 80 --scale 2.5 --cols 5 --layer metal`, and `acid1b`:
  `r12_foot_metal.png`, `r12_foot_clean.png`): r3's is that picture with the line ending just beyond the poly,
  as r14's and r18's pieces end on field.

So the piece floats, like the two pieces of rows r11-r18 (run 7); only the piece of rows r4-r10 is used. No named
net changes: the piece had no other connection.

### W. The rest of the group: as drawn, or geometry

- **Above r0** (`textmap.py X0 7100 X1 7250 3` over the four rails): the three poly rows y 7121-7133, 7163-7178
  and 7205-7220 run straight under the VCC rail x 11917, the VSS rail x 12085, the VCC rail x 12437 and the VSS rail
  x 12720. The contact (12889,7214) of `rst_cnt`: a ring x 12876-12908, y 7198-7226 round a bright centre
  x 12886-12894 in both metal shots, a hole x 12882-12896, y 7210-7222 in the clean shot, a pale centre in chip 2's
  stripped shot (`textmap.py 12864 7190 12924 7300 2 --acid`). r0's top strip of the chain column (11983,
  7262-7352) is the same picture as r11's (`textmap.py 11956 7246 12010 7300 2` against `11956 13019 12010 13073`):
  a rounded end, no contact.
- **The reset line `rst_cnt` is redrawn on its metal** (geometry; it was `M 12902,7200 y16943 w=13`): its bright
  body is x 12895-12908 only in the body of a row (master y ~9962-10336) and x 12885-12898 at every row's top and
  foot and through the channels, with a dogleg of 10 px (`tools/mra_strap.py --centres --x0 12872 --x1 12918 --y0
  9880 --y1 10400 --thr 170 r5`; `--y0 10330 --y1 10660 r3`; `--y0 10330 --y1 10500 r6 r10 r14 r18`). Cell
  `mra_rstl`, 19 copies, with the top piece from the pad and the channel pieces. Below its top contact the only
  contacts on it are each row's `C 12896,10035` of `mra_col4` (the poly of the row's reset transistor); none in the
  channels. (Review rounds 11 and 12: the top dogleg is a square jog, a bar x 12886-12908 at master y ~9933-9947.) Its bottom end is free at y ~16940, as drawn.
- **The channels below r6, r10 and r14** (`textmap.py` under each rail a row crosses; `r12_c6w.png`,
  `r12_c14w.png`, `r12_c10w.png`, 3.5x): group line A's and B's top pads with their contacts (11699,10899) and
  (11699,14972) (ring and bright centre, hole in a cream pad) and the poly rows from them to the chain poly of r6
  and r14; `rc_ci`'s row y 12910-12925 and the row y 12997-13010 of `rc_l3` from its pad (11765,13005), each
  straight under the rails it crosses. As drawn.
- **The cross-under below r10** (`r12_xunder.png`, 4x, metal and clean): the contact (12784,12940) (a pit in a
  cream box 12765-12810 x 12920-12962), the diffusion strip y 12932-12950 under `rst_cnt` and the VCC rail x 12957
  with no ring on either, the box (13003-13048, 12918-12962) with pits under the rail's top end. As drawn. **The
  "box running on south to y 13015" of the last Not done is open field**: khaki like the ground north of the strip,
  inside the outlines of the neighbouring metals' margins, plain ground in the metal shot; the speck at
  (12798,12985) is dirt.
- **Group lines A and B** (`bd1_audit.py 11650 10870 11770 12590` and `11650 14950 11770 17070`, `--only mra`): all
  seven tab contacts (`mra_tabx`) have their holes. The hole-coloured patches it lists away from them, at
  (11705,12151), (11707,12250) and (11700,16679), are residue and interference colour under a plain line: no ring,
  the line keeps its width (`r12_gA.png`, `r12_gB.png`, 3x).
- **Group line B's bottom run is redrawn** (geometry): the horizontal metal lies at y ~17057-17073, not y 17040-17062
  (`px.py row 17050 11690 11830 4`: no metal on x 11718-11782; `r12_botB.png`, 4x; `textmap.py 11740 17016 11834
  17086 2`). It crosses the west edge of the load strip's box at x ~11785 (a dark line of 6 px across the metal in
  both shots, the clean shot's tan beginning there: an edge beneath) and joins the pad of the contact (11805,17040)
  from the south-west: the same contact as before.
- **r10's line west** (`r12_rc0w.png`): `rc0`'s row passes under group line A, which keeps its width there, and
  runs on to the pad (11590,12460) outside the block. As drawn.
- **The rails x 12437 (vcc) and x 12720 (vss)** are drawn north to y 7130 and y 7140 (they began at y 7265), and
  the rail x 12437 south into the VCC feed (review round 12; the feed's west part redrawn at y 17042-17086): both
  run on over the three poly rows above r0 (`px.py col 12437 7216 7272 4`, `col 12716 7216 7272 4`); `eof`'s piece
  of the vss rail ends at y 7140. Supplies by name: no connection changes.

## Run 11 (2026-12-12): the master row re-read whole, and `_q_buf`'s poly east of the rail is a stub

Tom Seddon's session (an unattended run), Claude Fable 5.2; written 2026-12-12 04:10 +0000. One gate group: the master
row r5 of the counter bit cell (x 11700-13065, y 9900-10400; the cells `mra_chain`, `mra_col2`, `mra_col3`,
`mra_col4`, 29 transistors), whose parts drawn in runs 1-4 had no independent review (the old Not done 7; re-read item
R71). No transistor and no net is new: before the review the trace changed in three places (R, and two gate ends
in S), after it in the geometry of T; `tools/sameconn.py 9957ed01` ends `connections identical` for the package alone
and for every trace file. The review is rounds 9 and 10 (two halves, one full review): nothing that changes a connection.

### R. `_q_buf`'s poly out of the row (`P 12962,9955:13060,9977`, `mra_col4`) is a stub: no port

The slave's restored copy leaves each row east of its buried contact (12960-12992, 9950-9980) as a poly row, drawn
to x 13050 since the fourth run as a port "east into the wiring channel" (19 open ends in `tools/openports.py`;
the old Not done 3). It does not go on: the poly passes under the rail x 13013-13037 and **ends closed at x ~13062**,
25 px east of the rail, on field, with no metal over it and nothing beyond, in all 19 rows and in `ur`'s nine copies.

- `tools/t.sh mra mra_rows_mosaic.py 13022 9938 88 54 --scale 3 --cols 5 --tick 20 --layer acid --out
  r11_stub_acid.png` and the same with `--layer metal`: in every row a rounded end with its outline on three sides,
  open orange poly inside, plain ground east of it up to the track T0's edge (x ~13077; rows r3, r17, r18 and `sl0`
  have no track there and show bare ground).
- `tools/t.sh mra mra_rows_px.py 13046,9966,3,3 13058,9966,2,3 13072,9966,3,3 13062,9950,3,1 acid,metal`: at x 13046
  poly (chip 2's stripped shot 141-163/97-124/48-63 in r0-r18), at x 13058 the end's dark line (59-93), at x 13072
  ground with red = green (148-154/142-152 where no track is near, 73-110/69-104 in the track's margin), and ground
  on the north flank (13062,9950) in every row.
- Nothing is beside the end that it could tie to (trap 42): field on all three sides; `mrach`'s nearest poly is the
  one hidden under T0, 22 px east, with bare ground between in chip 2's stripped shot.

So `_q_buf` is used inside the cell only (the selector's input, the hold device's far side) and, for `rc0`, by line
A. **What the rest of the chip sees of a counter bit is the bit's line** (`hc#`, `rc#`, `hsw#` = NOT `_m_n`, the
buffered master), which `mrach` draws east from x 13045. The nineteen ports are removed from `ports.d/mra.txt` and
the Ports table; `tools/openports.py --prefix mra`: 0 open ends (19 before).

### S. The row's gaps and joins that decide a connection, measured (all as drawn)

Single row r5, `tools/t.sh mra px.py ...`, `all` = both metal shots and both stripped shots of the two chips. In the
metal shots open diffusion is plain with red over green by 26-45 and blue 75-95, field has red about equal to green,
open poly is orange with blue under 70; under metal the clean shot is tan on diffusion, pink on field, salmon on
poly.

| | What | Command | Reading |
|---|---|---|---|
| A | the `_m` band `D 12606,10012:12830,10027` from the pass transistor to A's box: one diffusion | `row 10019 12600 12842 5 all` | plain diffusion in both metal shots in each open stretch (x 12625-12685: 175/134/89; x 12750-12755: 170/130/85; x 12790-12825: 168-182/121-143/75-89, chip 1 155-163/116-121/64-73), tan under the rail (clean 188-192/170-175/127); no line across it but the metals' own edges. The clean shot is dark red in the gap x 12790-12825 (trap 28: not used) |
| B | the gate of C4 (`_nx_n`'s poly, `P 12653,10036:12680,10108`) ends free south of the `_m` band | `col 12666 9996 10062 3 all` | band y 10014-10024, its edge y 10026-10029, field y 10032-10035 (clean green over red by 28-33; chip 2 red at or under green), poly from y 10038. **Redrawn** from y 10036 (was 10030, 3 px from the band) |
| C | the far side of L3's pull-down reaches the rail column: `D 12680,10154:12702,10190` | `row 10172 12600 12730 4 all`; control `row 10212 12660 12712 4 all` | tan under the strap bar; in the 12 px between the bar's and the rail's edge lines both metal shots are diffusion (169/130/90 and 168/141/95; chip 1 156/114/82, 153/122/74: red over green by 27-42) where the same gap 40 px south is field (165/141/79, chip 1 121/107/79: by 6-25); tan under the rail from x 12692. Two samples wide |
| D | C4's source reaches the rail column | `row 10076 12640 12730 4 all` | flare, channel x 12656-12672 (orange), plain x 12684-12688 (163/134/95), the rail's edge, tan x 12692-12708 |
| E | the vertical gate `P 12730,10050:12747,10194` ends free north of the vss band | `col 12738 10176 10232 3 all` | clean: bright salmon to y 10179 (the channel), a line y 10185-10188, duller salmon y 10191-10194, dark y 10197-10206, **pink field y 10209-10212** (175/113/116), tan from y 10215 (the band's north edge is 8 px south of the drawn 10205 here) |
| F | `_nx`'s gate `P 12626,10305:12649,10381` ends free south of `_nx_n`'s pad | `col 12638 10280 10312 2 all` | pad salmon to y 10284, pink, open field bright green y 10296-10304 (110-125/136-164/81-96), poly from y 10306. **Redrawn** from y 10305 (was 10300) |
| G | the `_q` gate ends north of the `_nx` line | `col 12239 10334 10372 2 all` | poly to y 10346, ground y 10352-10358 (117-119/121-123/71-77), poly from y 10366 |
| H | the g1 trunk and the n2 trunk are two polys | `col 11871 10180 10216 2 all` | poly to y 10190, ground y 10198-10204 (124-136/136-137/75-87), poly from y 10214 |
| I | band-2 and band-3 end west of the g1 strip, field under the strip | `row 10186 12136 12200 3 all`, `row 10245 12136 12200 3 all` | poly to x ~12150, an edge, clean pink under the strip x 12157-12172 (177-204/114-120/107-130), the riser's salmon x 12175-12187 on the lower row |

Also: `.venv/bin/python tools/bd1_audit.py 11700 9900 13100 10400 --only mra`: no undrawn metal; its break candidates
are the stretches of line A, line B, L1-L3 and the reset line over edges and boxes (runs 9 and 10 and the list
below); its hole list is of no use in the rows (the tan of a diffusion under a thin metal passes its test). No poly
lies along the top of the first row of a group (`tools/t.sh mra mra_rows_px.py 12400,9895,3,2 acid,metal`: orange in
the rows that have the row above's `_nx` line there, plain ground in r0, r7, r15; r4 and r11 have the channels' bus
lines), which the section "Row-to-row differences" had left unchecked.

**Seen and not redrawn** (geometry; the nets are the same): band-1 (`P 11800,10112:12130,10133`) lies at y ~10118-10132
under the rails and y ~10125-10140 in the open (`px.py col 11828 / 11917 / 12081 10100 10146 2 acid1b,metal`, `col
11952 / 12020 10086 10150 3`), and under the VSS rail one dark band y 10132-10144 separates it from the diffusion
above G1, whose north edge is y ~10148 (drawn 10138); `tools/bd1_audit.py` lists three "poly gap" spots on the drawn
band's north rows for that reason.

### T. What the review found (rounds 9 and 10): geometry only, fixed

Neither half found anything that changes a connection. Each geometry finding was checked in the photos before it was
drawn; `tools/t.sh mra sameconn.py e9ffe89b` and `.venv/bin/python tools/sameconn.py e9ffe89b` both end `connections
identical` (and so does each against 9957ed01, the run's start).

- **INV1's pull-down is about 200 wide, not 109** (round 9). The active area runs on north-east under the gate's
  diagonal and under its horizontal part, to an edge line that crosses the bare poly at x 12212-12217 (`px.py row 9983
  12096 12232 4 metal,metal1,acid`: 64/36/12 between orange poly on both sides; the reviewer read it in all 28 copies).
  The output side is a band along the north-west flank of the diagonal, tan under the VSS rail with pink field
  north-west of it and the gate's salmon south-east (`px.py row 9958 .. 10005 12050 12136 4 acid1b`: tan x 12066-12078
  at y 9995, x 12074-12090 at y 9985, x 12082-12098 at y 9975, x 12090-12122 at y 9968), which runs on east as a strip
  y ~9958-9969 north of the horizontal part, with an outline of its own (`px.py col 12140 / 12180 / 12205 9944 10030
  3 all` against `col 12225`, east of the edge, which has plain field there). South of the poly the vss diffusion
  begins at the poly's edge and has a tongue east of the land to x ~12212. Drawn as one polygon `D [ 12055,10008
  12092,9960 12212,9960 12212,10022 12190,10022 12190,10008 ]`; the extraction gives W/L 239/22 (its width is the
  channel's area over its length; the gate's own path is about 210 long). Gate `_m_n`, the bit's line to vss: as before.
- The NOR load's tie box is x ~11772-11799 (drawn 11748-11795, with the poly through to x 11750): `px.py row 10316`
  and `row 10330 11738 11812 3 metal,acid`. The poly enters from the east.
- INV2's drain west of the chain poly has its south edge at y ~10305 (drawn 10321): `px.py col 11950 10290 10330 3`.
- The master pass gate's poly runs 12 px past its diffusion to x ~12623 (drawn 12612).
- The poly strip of `_m_n` from its tie down to `_d`'s gate is about 21 wide below the box, x ~12834-12855 (drawn
  12834-12849), so the small second channel of `_d`'s pull-down is 20/20; `_d`'s column begins at x ~12858.
- The diffusion of L3's pull-down has its north edge at y ~10142 beside and under the gate (drawn 10152): W about 50.
- **The thin line is drawn on its metal** (the old Not done 5; the reviewer measured 8 px at the row's top, more than
  the 3-5 px listed): in every row its body is x ~12777-12788 down to master y ~9975, a dogleg west at y 9978-9996,
  x ~12764-12777 to y ~10148, x ~12770-12781 from y ~10160, and a step east at y ~10380-10392 (`tools/t.sh mra
  mra_strap.py --centres --x0 12752 --x1 12800 --y0 9900 --y1 10400 r0 r3 r5 r9 r12 r18`); x ~12777-12789 in the
  channels. New cell `mra_thin` in sixteen rows; r0, r11 and r15, whose top ends are free, are drawn out (top ends
  y ~7280, ~13045, ~15017), with the pieces in the channels. No contact at the dogleg.
- Smaller: the poly of `_m_n` east of x ~12600 lies at y ~10223-10238 (drawn 10231-10246 throughout); `_m_n`'s load
  block begins at y ~10118 (drawn 10110); the box of `_m` has its north edge at y ~9991; the metal bar of `_nx_n`'s
  strap is shorter at its east part (south edge y ~10179).
- **Not redrawn** (3-4 px, same nets): the band from R's top to node X lies at y ~10149-10163 (drawn 10153-10166),
  north of the g1 metal's jog and not under it between x 12152 and 12180, where it rests on the clean shot alone.

## Run 10 (2026-12-12): three re-reads by trap 27, and L1-L3 drawn on their metal

Tom Seddon's session, Claude Fable 5.2; written 2026-12-12 03:30 +0000. A batch of four re-reads, no transistor and
no new net: N (line A, Not done 2 of run 9, the remnant of R8), O and P (R63's two stretches per row), Q (R64).
Only Q changes the trace, and only its geometry: `tools/t.sh mra sameconn.py ee92ceb9` (315 nets, 651 transistors,
0 errors, 1 warning before and after: `ck_g6` named on two nets, which `eof`'s file joins) and `.venv/bin/python
tools/sameconn.py ee92ceb9` (2,453 nets, 5,104 transistors, 0 errors, 0 warnings) both end `connections identical`.

Three tools are new, all taking a place in the master's coordinates (row r5) and looking at it in each of the 19
rows and, as the control, in `ur`'s nine copies: `tools/mra_rows_edgepair.py` (runs `tools/eof_edgepair.py` on a
stretch in every row), `tools/mra_rows_px.py` (the colour of a patch in every row) and `tools/mra_rows_mosaic.py`
(the same rectangle of every row as one image). In the counts below "B" is rows of the stretch with both edge lines
of the metal found, "W" and "E" rows with only the west or the east line, "neither" rows with none; "chip 2" and
"chip 1" are the shots `metal` and `metal1`, "clean" is `acid1b`. `ur`'s copy `sl0` (dx -8807, dy 566) has no line
A, L2 or L3 over it.

### N. Line A (x 12276-12294) over the tongue and neck of `_q_buf`, master y 10096-10148: one metal

The stretch run 9 left (Not done 2): in each row line A is dark for 10-36 px here, and `rc0_q_buf_n` = NOT
`rc0_q_buf` needs the line whole through rows r0-r9. Trap 27, case (a): the box beneath is narrower than the metal.

- The line's edge lines on plain stretches of r5: x 12274 and 12297 (`tools/t.sh mra eof_edgepair.py 12274 12297
  10153 10173`: B 21 of 21 in both chips; y 10016-10046: 30 and 31 of 31).
- `tools/t.sh mra mra_rows_edgepair.py 12274 12297 10096 10148 --full --shifts="-6,-4,4,6"`: **chip 2 has both
  lines on 40-53 of the 53 rows in every row of the array but r16** (31: for 22 rows only the east line), and
  "neither" on no row of any of the 19. Chip 1 has the west line on every row of every row of the array; its east
  line is lost for 11-28 rows over the tongue's end and the neck; "neither": r3 1 row, r6 6, r10 2, r17 1. In r16
  chip 1 has the west line on the rows where chip 2 has only the east one. Spacing of the two lines 22-23 px
  (chip 2) and 20-22 (chip 1), 25 or more on 0-1 rows (r16: 5): one metal's two edges, not the edges of two things.
- The lines are the metal's own: `... 10096 10148 --full --layers acid1b`: the clean shot has both on 0 rows in 15
  of the 19 rows (r6 5, r7 6, r10 3, r11 4), "neither" on 30-50.
- Control: `tools/t.sh mra mra_rows_edgepair.py 12274 12297 10096 10148 --ur --only sl0,sl1 --full --layers
  metal,metal1,acid1b`: `sl0`, with no line A, has B 0 in all three shots; `sl1`, with one, B 50 and 53.
- No hole: `tools/t.sh mra eof_greenw.py 12274 12297 10096 10148` (r5): one sliver 3 px wide.

So the line stays a plain `M` through every row; nothing changed.

### O. The thin line x 12760-12783 over `mgate`'s box (`B 12755,10047:12782,10068`), master y 10036-10082: a pass-over

R63's stretch of the line x 12775 (`ck_a`'s feed-through in rows r4-r10, a piece on bus line A in r0-r3, floating
pieces in r11-r18; 2026-12-12, run 12: the piece of r0-r3 has no contact on bus line A and floats too, "Run 12", V). A contact here would join the line to the box's node in every row.

- Where the line is here: its edge lines are at x 12760 and 12782-12783 (`tools/t.sh mra eof_edgepair.py 12760
  12782 10082 10112`: B 30 and 31 of 31), 3-5 px west of where it runs further south (x 12764-12766 and 12787 at
  y 10230-10320) and of where the trace draws it. Geometry, not redrawn.
- `tools/t.sh mra mra_rows_edgepair.py 12760 12782 10036 10082 --shifts="-6,-4,4,6"`: chip 2 B 47 of 47 in 16 rows
  (r6 46, r16 46, r17 41); chip 1 B 26-44, "neither" 0 (r0: 2); the pair shifted by -6 or -4: 0 rows.
- Whose lines: `... --layers acid1b --full`: in the clean shot only the west line on the first 11 rows or so, both
  on the box's 16-23 rows, neither on the last 12-15. So south of the box both lines are the metal's own, north of
  it the east one, and on the box's rows they coincide with the box's edges: there the test does not tell (the box
  is as wide as the metal, as in P).
- No uncovered copy: `.venv/bin/python tools/eof_copies.py mra.txt:857`: all 28 copies have a thin line over the box.
- What shows the metal on the box's rows (mosaics of all 19 rows at 3.8x, `r10_l775_box_metal.png` and
  `r10_l775_box_acid1b.png`): the same picture in every row, the line keeping its width, a bright centre between
  two dark bars (master y 10042-10054 and 10064-10076: the box's north and south outline), no widening, **no pad
  and no ring**. Against it the line's own contact (12784,9275) (`r10_l775_ctl_9275.png`): a square pad 40 px
  across with a dark ring and a round centre, the clean shot a cream pad with a green ring. In the clean shot the
  box is cream with a greenish lower half that differs row by row (`tools/t.sh mra mra_rows_px.py 12771,10055,3,2
  12771,10062,3,2 acid1b,acid1,acid`: red minus green from -28 to +23): staining, not a hole of constant size.

So: no contact, the line passes over; it stays plain `M`. Limit as in P: the two bars are 12-14 px each.

### P. L3 over `_nx_n`'s box (`B 12577,10267:12599,10299`), master y 10258-10304: a pass-over (trap 27 (b))

R63's other stretch: in every row L3 (body x 12579-12593, edge lines x 12575 and 12597: `tools/t.sh mra
eof_edgepair.py 12575 12597 10146 10186`: B 41 of 41 in both chips) crosses the buried-contact box of node
`_nx_n`, and the box is as wide as the metal, so the edge lines on the box's rows can be the box's own.

- `tools/t.sh mra mra_rows_edgepair.py 12575 12597 10258 10304 --shifts="-8,-5,-3,-2,2,3,5,8"`: chip 2 B 36-47 of
  47, chip 1 35-47, "neither" 0 (r18: 1 row). The pair shifted by -2 fits as well, and the clean shot has both
  lines on the box's 24-33 rows (`--layers acid1b`). **So this test alone decides nothing on the box's rows**; it
  does show the metal north and south of the box, where the clean shot has no lines and both chips have both.
- The control says the same: `tools/t.sh mra mra_rows_edgepair.py 12575 12597 10258 10304 --ur --full --only sl0`:
  the uncovered copy has "both" on its box's 35 rows and nothing above and below them.
- The two dark bars (y 10262-10275 and 10287-10300, 11-17 px by row: `tools/t.sh mra mra_strap.py --min 9 --x0
  12576 --x1 12620 --y0 9900 --y1 10400`) are the box's outline, with or without metal: `px.py row 10268 12562
  12612 2` (r5, covered) and `px.py row 10834 3755 3805 2` (`sl0`, uncovered) give the same picture. Bar rows are
  not evidence either way.
- **The box's centre is**: `tools/t.sh mra mra_rows_px.py 12587,10280,3,4 metal,metal1,acid1b,acid,acid1`: the
  clean shot is protected (149-189 / 140-178 / 110-139) in all 19 rows and in the eight of `ur`'s copies that have
  a metal over the box, and etched dark (77/67/56) in `sl0`; `tools/t.sh mra mra_rows_px.py 12587,10280,6,6
  metal,metal1 --max`: the brightest spot over the centre is 197-245 red in chip 2 and 188-243 in chip 1 in the
  19 rows, against 170 and 156 in `sl0`. Mosaics at 3.8x (`r10_l3_box_metal.png`, `r10_l3_box_acid1b.png`): a
  bright blob of metal between the two bars in every row, `sl0` dull with none.
- **No contact**: `px.py col 12586 10254 10310 2 all` (the box: a dim orange centre, 160-168 red) against the
  line's own contact pad 170 px north, `px.py col 12590 10088 10138 2 all` (212-221 over 12 px inside a ring, the
  pad 38 px across). `tools/t.sh mra eof_greenw.py 12575 12597 10258 10304`: one green patch 7 px wide inside the
  box (the line's own contact: 16 px). No pad, no ring, no widening in any row.

So: metal on both sides of the box and over its centre, in every row; no contact. L3 stays plain `M`. **Limit**:
the photos do not exclude a break of the metal inside one of the two outline bars (13-16 px), where no shot shows
the metal; nothing suggests one (the same holds for every thin metal over a box of its own width).

L2 has no box under it; it is dim for master y 10000-10045, where it lies along the west edge of the diffusion
`D 12547,10012:12610,10088`. `tools/t.sh mra mra_rows_edgepair.py 12533 12553 10000 10078 --win 4`: chip 2 B 60-74
of 79 and "neither" 0 (r3, r6: 1 row), chip 1 B 58-69 and "neither" 0-5; the rows without both are the first 13 or
so, the diagonal of Q. Clean shot (`--full --layers acid1b --only r4,r5,r9`): B 0. Control (`--ur --only sl0,sl1
--layers metal,metal1`): `sl0` B 0, `sl1` 68 and 66. One metal. L1's body has no dark stretch longer than a bar.

### Q. L1, L2 and L3 drawn on their metal (re-read item R64): cell `mra_l123`, the channels, the ends

What the earlier runs drew: each line straight at its position in the body of a row, through all rows, with the
steps in the channels approximated; R64: at the array's foot the drawn L3 lay for 90 px on bare ground between the
real L2 and L3. Measured before the redraw (`TRACE=mra .venv/bin/python tools/bd1_audit.py 12480 7200 12640 17000
--only mra`): 104 stretches of the drawn lines with no metal beneath, 77-432 px long, and 21 pieces of metal with
nothing drawn on them.

- **One row** (master r5; bright runs of both metal shots, `tools/t.sh mra mra_strap.py --centres --x0 12485 --x1
  12531 --y0 9860 --y1 10340 --thr 170 r5`, and `--x0 12531 --x1 12576`, `--x0 12576 --x1 12622`; rows r5 and r12;
  views at 3.4-4.2x). Each line has two positions 22-24 px apart, the body's (L1 x 12493-12507, L2 12536-12550,
  L3 12579-12593) and an east one (12515-12529, 12559-12573, 12603-12617), and goes from one to the other by a
  diagonal: east at the row's foot (L3 at master y 10323-10339, L2 10347-10363, L1 10381-10399), back west in the
  top of the next row (L1 at y 9952-9976, L2 9978-10000, L3 10014-10036). Cell `mra_l123`, placed in all 19 rows.
  No contact and no pad lies under the east positions or the diagonals in any row: mosaics of all 19 rows from the
  foot of the row above to master y 10045 (`tools/t.sh mra mra_rows_mosaic.py 12485 9838 140 207 --scale 1.4 --cols
  7 --layer metal --out r10_tops_metal.png`, and `metal1`, `acid1b`): the fourteen rows inside a counter are alike,
  no ring in either metal shot (the lines' contacts are the body's, in `mra_col3`); the clean shot's small dark
  ovals along the lines are trap 2's, where the etched gap between two of the lines crosses a poly row. Chip 1 has
  a dirt blot at about (12592,11953) in r9, between L2 and L3; chip 2 and the clean shot have nothing there.
- **Every row has the foot diagonals**, also the last row of each counter, so in the channels and below the array
  the lines are at their east positions (overlays on both metal shots: `r10_o_ch34.png`, `r10_o_ch1011.png`,
  `r10_o_head.png`, `r10_o_foot.png`, `r10_o_r11top.png`, `r10_o_r16top.png`).
- **Channel below r3** (y 9184-9442). `ck_b` (L1 of r0-r3) runs on south at x 12516-12529 to y 9258, east along
  y 9244-9258, and south at x 12560-12572 into r4 as its L2. `rc_ck_m` (L1 of r4-r10) starts on the pad of the
  contact (12521,9360) and runs south at x 12516-12528. L2 of r0-r3 (`cnt_l2_a`) and L3 of r0-r3 (`hsw_l3`) end
  rounded at y about 9196; L3 of r4-r10 (`rc_l3`) begins free at y about 9438.
- **Channel below r10** (y 12867-13042). `ck_b` comes out of r10's foot at x 12561-12574, turns west along
  y 12912-12928 and runs south at x 12517-12530 into r11 as its L1. `rc_ck_m` ends free and rounded at y about
  12885, 28 px north of that turn. L2 of r11-r14 (`cnt_l2_b`) and L3 of r11-r18 (`ck_g6`) begin at y about 13038.
- **The contact (12567,13005) is on L3's foot** (`rc_l3`), as the fourth run read it (AMB-008), now measured. L3
  comes down at x 12604-12618 to y 13016 and its foot runs west along y 12993-13016 onto the contact's pad. `px.py
  row 13004 12544 12624 2 metal,metal1,acid1b`: pad centre bright x 12562-12570, ring x 12574-12578, 4 px of
  half-bright metal, **one** dark band x 12584-12590 (7 px), the foot bright from x 12592. The band lies on the
  east edge of the contact's poly pad (clean shot: the poly's red outline at x 12584-12587, salmon west of it,
  pink protected field east of it right across the foot): an edge beneath the metal (trap 3), not a gap, for which
  two edge lines and ground do not fit in 7 px. The control is the pad's south side, `px.py col 12566 12976 13056
  2 metal,metal1,acid1b`: ring and pad edge to y 13024, **10 px of bare ground** (y 13026-13034: plain in both
  metal shots, green in the clean shot), then the edge line of L2's top end (y 13036-13046). So L2's piece
  `cnt_l2_b` is a separate metal that touches nothing, and `ck_b`, 40 px west, is not on the pad (open poly,
  orange in chip 1, at x 12544-12548 between them).
- **Below r14** (y 14949-15016): L1 (`ck_b`) and L3 (`ck_g6`) run straight on at their east positions; L2 is cut:
  `cnt_l2_b` ends at y about 14965, `cnt_l2_c` begins at y about 15020 (its end under a poly row's edge bar).
- **The gap between r6 and r7** (86 px more than the pitch): three straight pieces at the east positions.
- **Ends.** Top: L1 and L2 end rounded at y about 7265-7275 over r0's top; L3's metal north of r0 is `eof`'s piece
  `hswl3` (x 12603-12615 from the pad (12651,7083) down to the step at y 7372-7384), which r0's piece of the cell
  lies on from y 7269. Foot: L1's last diagonal lands on trunks' `ck_b` metal (x 12514-12532, y 16900-16996); L2
  (`cnt_l2_c`) ends rounded at y about 16938; L3's is `eof`'s piece `l3h` (x 12606-12618 to the pad (12634,16952)),
  which the cell's foot lies on from y 16867. The three ports are moved to these places (Ports).
- **After** (the same audit): 175 stretches without bright metal, all of them the bars of P and the short edge
  bars of every row (10-25 px), and two of 44 px: L2 at (12543,7881), along the diffusion edge of the paragraph
  above, and L3 at (12611,13113) in the top of r11. One undrawn piece: x 12604-12616, y 7231-7263, which is
  `eof`'s `hswl3` (not loaded with `TRACE=mra`).
- **The spot on L3 in the top of r11** (x 12603-12617, y 13087-13135; `r10_r11_spot.png` against r12's,
  `r10_r12_spot.png`): chip 2's metal shot is dark there for 44 px; chip 1's metal shot has the line bright
  through, and the clean shot and chip 2's stripped shot are as in r12 (no pad, no hole, protected field). A
  blemish of one shot; the line is drawn through.

Seen and not changed: line A's 10 px step east at master y 10200-10300 and line B's (R64's additions of run 5) are
still drawn straight; `eof`'s notes and its port text for `hsw_l3` quote this file's old line `M 12587,7130 y9196`
(for the handoff).

## Run 9 (2026-12-11): the chain column's metal is one line, and line A's arm

Tom Seddon's session, Claude Fable 5.2; written 2026-12-11 21:50 +0000. Two wiring pieces, no transistor. Both are
metals that the first two runs (2026-11-15, not reviewed) drew in pieces with "no contact seen", and both turn out
to be wires with two ends. Measurements row by row: `tools/mra_strap.py` (new; its docstring). Full extraction with
the run: 2,453 nets, 5,104 transistors, 0 errors, 0 warnings; `hsw0_ci_n = NOT rc_ci` and `rc0_q_buf_n = NOT
rc0_q_buf` are FIRM (`tools/unsure.py --equations`).

### L. The metal over the chain poly (x 11956-11990): one line per stretch of rows; `hsw_ci` (old name) is `rc_ci`

What run 1 drew: in each row a strap `M 11992,10168 x11969 y10250 x11978 y10470 w=22` (master row r5; cell
`mra_link`, `<bit>_md`), from the row's band-2 stub down over the chain poly to H2 of the row below, explicit ones
for r3 (`rc_ci`: its pad (11976,9187) has the block's one contact of this metal), r6, r10, r14, r18, and "separate
strips" over the H1 blob of r0, r11, r15 (`<bit>_mt`); A2: "dead metal".

- **The neck** (cell `mra_neck`, `M 11978,9985 y10095 x11982 y10170 w=12`, placed in all 19 rows). Between a
  strap's foot (master y 9993) and the head of the next strap (y 10168) the metal runs on, thin, down the east side
  of INV1's load gate. Both metal shots: `px.py row 10040 11950 12010 3 metal,metal1,acid1b,acid` (and y 10075,
  10130): metal's yellow, chip 2 215/181/101 and chip 1 180/154/89 at x 11977, between dark lines at x 11968-11971
  and 11983-11992 (poly beside it is orange, 149-176/115-132; ground 177/135/93); `tools/mra_strap.py --centres r5`:
  the bright body is x 11975-11981 at y 10016-10082 and x 11976-11988 at y 10112-10154. Clean shot: protected under
  it (cream poly x 11968-11978, tan x 11986-11995, and INV1's load gate in the open, dark red-brown, at x
  11959-11965 west of it; below INV1 pink field under it with green open field west of x 11965). Views at 5x and 6x
  of r5 and r6, three shots.
- **Every row the same** (`tools/mra_strap.py --min 8`: per row, in master coordinates, where neither metal shot is
  bright anywhere across x 11964-11994). All 19 rows have the same bars of 8-13 px (y 9959-9967, 10002-10012,
  10086-10097, 10117-10125, 10140-10147, 10156-10164, 10226-10234, 10241-10250, 10257-10264, 10270-10279,
  10323-10332, 10420-10428: the edges of H2, INV1's strip, the poly rows, band-2, band-3 and INV2's channel
  beneath). The longer ones between the two contacts: r6 y 10086-10106 (21 px: at 6x the band of INV1's bottom
  edge, dark right across x 11940-12010, and 8 dim px; the clean shot protected through), and at the jog r3
  10242-10263 (22), r4 10244-10261 (18), r6 10242-10259 (18), where other rows have two bars (10241-10250,
  10257-10264); these lengths are the tool's window, which begins at x 11964: the metal's west half above the jog
  (x 11956-11960) is bright through them in both chips (review round 7). `tools/tl3_thin.py 11964 11994 7150 17100 --thr 176 --min 13` down the whole column: nothing longer
  than 23 px except y 7150-7277 (above the line's top), **y 12880-13043 and y 14965-15017 (the two real gaps)** and
  below y 16938.
- **Head and jog** (6x, three shots, r5; a mosaic of six rows): the neck comes down x about 11982 to y 10160, the
  head runs west along y 10160-10172 to x 11958, the metal goes south at x 11956-11972 to y about 10270 (below
  y 10235 with a dark line down its middle: it lies half on a poly edge) and steps east under the bar y 10270-10279
  to x 11970-11985. The clean shot has pink, protected field, at x 11950-11975, y 10230-10275, and green west of
  x 11948. Run 1's strap is drawn 5 px east of this above the jog and jogs at y 10250: geometry, not redrawn. Row
  r17 only: chip 1 has a blot at the jog and over the neck (y 16151-16214; its metal shot dark-spotted, the clean
  shot green there); chip 2 is as in the other rows. Row r12 has a dirt blot at (11985,13640), not a contact (review
  round 7).
- **So three lines**: r0-r10 (top end rounded over r0's H1 blob, y 7264; foot on r10's pad, y 12890), r11-r14
  (y 13035-14975) and r15-r18 (y 15008-16940).
- **The contacts** (a mosaic of the pad at the foot of r3, r6, r10, r14, r18 in the metal shot and the clean shot;
  r10 and r18 at 6x in three shots). The chain poly widens into a pad at the foot of each of these five rows.
  - r3, (11976,9187): ring, bright centre, green hole. Drawn by run 1.
  - **r10, `C 11980,12875`: new.** Both metal shots: a dark ring about 45 px across (x 11960-12005, y 12855-12895)
    round a bright centre of 12 px, the metal widened into the pad. `px.py row 12871 11962 12000 3 all` (and
    12877): clean shot 160-185/137-179 at x 11977-11983 (red over green by 2-23), chip 1's other stripped shot
    167-177/165-175; chip 2's 164-187/124-160. The pad is the chain poly of r10 (`P 11963,12852:11997,12900`, cream
    in the clean shot), which turns west below it as `rc_ci`'s row.
  - r6, (11980,10880): the pad, **no contact**: the metal is plain bright through in both shots, no ring; `px.py row
    10870 11970 11990 3 all` (to 10888): clean cream 217-231/160-172 with two dark specks (140-177/106-118, not
    green), chip 1's other stripped shot solid 195-208/137-151. (Chip 2's stripped shot is near neutral there,
    119-144/123-143, and at r14's pad, where the line simply ends: it decides nothing here, trap 15.) A contact
    would join group line A's poly to `rc_ci`.
  - r14, (11980,14955) and r18, (11980,16927): the line ends on a plain bright pad, no ring; clean shot
    215-237/153-177, chip 1's other stripped shot 193-226/131-149 (`px.py row 16920 11962 12000 3 all`, to 16932;
    `row 14947 11970 11990 3 all`, to 14959).
  - Heads (a mosaic of r0, r4, r5, r7, r11, r15 over the H1 blob and H2): no ring and no hole in any; the same
    picture in the rows where the line passes and where it begins. A1's foot contact in r4 does not exist and is
    not needed.
- **No arm**: `tools/mra_strap.py --flanks --y0 9900 --y1 10520` (metal's yellow in both chips on x 11951 and
  x 12000, every row and the channels below r6, r10, r14) and `--flanks --y0 10400 --y1 10660 r3` (the channel below
  r3, y 9185-9445, which the first leaves out at y 9306-9422: review round 7): nothing but the VCC feed below r18. It finds line
  A's arm (M) by the same test; it would miss an arm dimmer than that.
- **Result (traced)**: `hsw_ci` (old name) = `rc_ci`, a constant 1 (`rc_ci` ends on its depletion load: run 8). The carry into
  `hsw0` is the row counter's. The lines of r11-r14 and r15-r18 touch nothing (unused artwork of the cell: the
  horizontal counter's carry-in has its own load beside r18).
- Names: the joined names are gathered by `@alias` (`rc_ci`: `hsw_ci` (old name), `hsw3_mt`, `hsw3_md` ... `rc0_md`; `hc7_mt`:
  the straps of r11-r14; `hc3_mt`: of r15-r18). `mra_link` is not changed, because `ur` places it seven times; the
  necks are a cell of their own, placed here only.
- **For `ur`** (not looked at): its copies of the strap (`c4l3`-`c4l1`, `sl4`-`sl1`) are probably one line too, and
  the carry-ins of `c4l0` and `sl0` ("not followed") may be given the same way: look for the neck beside INV1's
  load gate (x 3165-3180) and for a ring at the pad at the foot of rows u3 and u8.

### M. Line A (x 12276-12294): the arm at the top of row r10; `cnt_la_a` (old name) is `rc0_q_buf` (re-read item R8)

- **The arm** (`M 12285,12404 x12370 y12446 w=12`). At the top of r10 a thin metal leaves line A east along
  y 12398-12410, lying on the row's top poly row for 90 px, and turns south at x 12363-12377 onto the head of r10's
  line C (`M 12376,9964 y10116 w=28` of the cell: the pad of the contact (12375,12454) on the upper box of
  `rc0_q_buf`). `px.py row 12404 12270 12400 5 metal,metal1,acid1b`: metal's yellow from x 12280 to 12375 (chip 2
  180-227/131-207; chip 1 150-204/113-180 with two dim samples at x 12340-12345), where every other row has the
  poly row in the open, orange (a mosaic of r3, r6, r9, r10, r14, r18 in three shots; views at 4x with the trace,
  5.5x and 6x).
- **The leg south** crosses 16 px that are dark in both metal shots (y 12414-12430: the poly row's south edge and
  the box's north outline; r9 is as dark there without any metal, `px.py col 12372 11931 11963 2`). What shows the
  metal across them is the clean shot: `textmap.py 12340 12394 12404 12444 2`, third map: pink, protected field
  (red over green by 40-56), on x 12362-12378 and y 12418-12426 only, with green, open field, west of x 12360 and
  east of x 12384 on the same rows; under the arm itself the open field begins 4-6 px south of the arm's edge, so
  the pink column is not the arm's margin. In r9 the same band is green right across. Drawn firm on that.
- **No other arm on any of the three pieces**: `tools/mra_strap.py --flanks --x0 12272 --x1 12308 --fw 12264 --fe
  12312 --y0 9900 --y1 10520` lists this arm (r10, y 9929-9932 of the master; the same place from r9's range) and
  nothing else but the VCC feed below r18; the same with `--y0 10400 --y1 10660 r3` for the channel below r3:
  nothing (review round 7). The five free ends (y 12885, 13030, 14965, 15010, 16940; a mosaic, metal
  and clean shot) are plain stubs over field, without pad or ring. So `cnt_la_b` and `cnt_la_c` touch nothing.
- **Continuity north of the arm**: not re-read stretch by stretch. `tools/mra_strap.py --min 9 --x0 12272 --x1 12308
  --y0 9900 --y1 10400`: every row has one longer dark stretch at master y 10102-10139, where the tongue and the
  neck of `_q_buf` lie under the line's east edge (R8's "45 px"): 36 px in r0 and r7, 33 in r13 and r17, 20 + 25 in
  r6, and only 13 + 9 in r5, 11 in r12, 10 in r18, over the same structure. The line stays as run 2 drew it (firm);
  R63's rule (trap 27) has not been applied to these nineteen stretches.
- **Result (traced)**: `cnt_la_a` (old name) = `rc0_q_buf`, so `wl`'s inverter I1 gives `cnt_la_a_n` = NOT `rc0_q_buf`, and
  with `fld`'s two gates (`cdp1_fx_n2` = NOR(`rc0_q_buf_n`, `tc1_g`); `fld_b_in` = NOT(`cdp1_fx_n2` | (`rc0_q_buf_n` &
  `tc1_g`))) `fld_b_in` = `rc0_q_buf_n` XOR `tc1_g`: the row counter's bit 0 (inverted) XOR `tc1_g` (`fld_b_in`'s own
  equation is marked: it depends on uncertain items of `fld`'s pair; `cdp1_fx_n2` is firm). What that is for
  is `fld`'s and `tc1`'s to say (R8's note: the bit-0 input of R9's compare in interlace sync and video).

## Run 8 (2026-12-11): the carry-ins of `rc` and `hc`, and group line A's load

Tom Seddon's session, Claude Fable 5.2; written 2026-12-11 21:00 +0000. Two pieces, three transistors, all loads.
`rc_ci` and `hc_ci` each end on a depletion load and on nothing else: **the carry into bit 0 of the row counter and of
the horizontal counter is a constant 1** (traced; extraction `rc_ci = 1`, `hc_ci = 1`, "load only, no pull-down
found", both FIRM by `tools/unsure.py --equations`). The third load is the one group line A (`rc_lo4_set`) lacked
("No load found on it", fourth run). Full extraction with the run: 2,474 nets, 5,104 transistors, 0 errors,
0 warnings; 1,206 of 1,541 equations firm (1,203 of 1,538); 929 uncertain items (931: the two of `regs` removed
in H3).

### H. `rc_ci` and the pair of loads west of the array (block `mra_ciload`; in `bw`'s bus field)

**H1. The route of `rc_ci`** (poly all the way, no pad, no tap). Row r10's chain poly leaves the array as the row
y 12902-12925 (`mra` drew it to x 11690 as y 12897-12925; the photos have 12902-12925), west under the bus metals
to x 11391, where it turns north (corner at (11398,12912); no poly south of the row or west of x 11391: the clean
shot is pink, field under metal, from x 11392 on `px.py row 12911 10600 11700 12 acid,acid1b,metal`). The column
runs north in the open gap between the metals of `wr_r12` (x 11369-11385) and `wr_r10` (from x 11413), x 11391-11405
(orange in both metal shots between edge lines at x 11389 and 11407 at eight heights: `px.py row Y 11380 11416 3
metal,metal1,acid1b`, Y = 12360, 12400, 12500, 12575, 12640, 12700, 12800, 12880), past the east side of the lower
load's tie box (x 11398-11407 there) into the leg of that load's plate, top end y 12236 (plain ground at y 12222 and
12195 in both metal shots). Flanks: `tools/eof_tee.py h 12897 12925 11410 11690` and `v 11391 11405 12330 12890`,
none. The round dark spots on the row at x 11432, 11478, 11522 in the clean shot are in the gaps between the bus
metals; the metal shots have the plain row there, no ring (trap 2). At y 12550-12595 the clean shot is salmon over
the column (207-217/156-163/105-118, the colour of poly under metal) where chip 1's metal shot has no metal: not
explained, nothing drawn from it.

**H2. The two loads.** A diffusion on VCC (H4) ends in a wider piece x 11320-11400, y 11899-12202, and a load
stands at its north and at its south end, the lower one the upper one turned 180 degrees about (11358,12050).

| | upper load (line A's) | lower load (`rc_ci`'s) |
|---|---|---|
| plate (poly) | x 11318-11392, y 11838-11895 | x 11318-11392, y 12203-12262 |
| channel: the strip under the plate | x 11347-11377 (edge lines at x 11345 and 11375 inside the plate, clean shot 6x) | x 11340-11371 (edge lines x 11340 and 11371; drawn to 11368 until review round 6) |
| extracted W/L | 30/57 | 30/61 |
| output strip (diffusion) | x 11347-11377 north to y 11738 | x 11340-11368 south to a closed foot y 12345 |
| the plate's leg | west, x 11321-11342 under `wr_r14`'s metal, up to the box | east, x 11372-11396 under `wr_r12`'s metal and x 11388-11407 in the gap beyond it, down to the box |
| tie box (buried contact) | outline x 11316-11347, y 11795-11825, on the strip's west flank | outline x 11362-11397, y 12278-12312, on the strip's east flank |
| where the output goes | the strip turns east at its head as a diffusion band y 11738-11757 to x 11692, then north as a strip x 11675-11691 into the diffusion box of line A's contact in row r8 (`mra_tabx` rc2, `D 11681,11573:11723,11618`) | the leg's poly runs on south as `rc_ci`'s column (H1) |

Evidence, lower load (`cache/scratch/mra/s_bot_1.png`, `s_bot_2.png` at 6x, `s_bot_3.png` sharpened 7x, not
committed; the measurements are the commands):
- Plate over strip: both metal shots have the plate's dark frame y 12200-12262 and, between the two metals, orange
  poly inside it; the clean shot has the two edge lines of the strip running the plate's whole height.
- The strip below the plate is plain between dark outlines in both metal shots (x 11343-11365, closed at y 12342).
  The dark purple line down its middle in the clean shot (x 11352-11357) is the open gap of 11 px between the two
  metals' protected margins (trap 2); the upper load has the same line at the mirrored place.
- The leg and the gap poly are one poly: the clean shot is salmon from under the metal out to the margin's edge with
  no outline between (`px.py row 12255` and `row 12272 11364 11414 3 acid,metal,metal1,acid1b`: x 11376-11388
  191-226/145-182/95-123, 11391 159/118/104, 11394 113/69/63, the open poly); chip 2's stripped shot is red over
  green from x 11376 to 11400 on y 12255.
- Strip to box: on y 12292 the clean shot goes from the strip (180/159/108 at x 11364, 173/159/108 at 11367) to the
  box's interior (193/171/124 at 11376) through one faint minimum (117/106/71 at x 11370); an edge line there reads
  under 60 in green (the box's south outline, y 12306: 49/18/23).

Evidence, upper load (`s_top_2.png` clean and chip-2 stripped at 5.8x, `s_top_3.png` sharpened metal shots):
- The strip north of the plate is cream in the clean shot and plain in both metal shots between outlines at x 11345
  and 11378; the band it turns into is diffusion, not poly: under the metals it is tan (`px.py pt 11420,11747
  11463,11747 11510,11747 11550,11747`: 199-202/170-171/130-133, the VCC diffusion's 196/172/129 at (11331,12000))
  where the plate under `wr_r14`'s metal is salmon (222/164/114 at (11331,11860)); in the open (x 11610-11670) it is
  a plain strip between two edge lines (`px.py col 11640 11722 11770 3`: lines y 11737-11740 and 11755-11758,
  interior 142/99/86 in the clean shot against 88-123/49-73 for the open poly of `rc_ci`'s column, green 110-112
  in chip 1's metal shot, where open poly is under 95). Nothing crosses the band: `s_band_1.png` (3.4x, three shots),
  bus metals only.
- The strip north to line A's tab box: edge lines x 11672-11675 and x 11692 (`px.py row 11640` and `row 11700
  11660 11700 3`); it enters the box without an edge line (`px.py col 11683 11590 11650 3`: clean shot 194/176/108
  in the box, minimum 101/77/53 at y 11623-11626, 126/103/75 in the strip; the box's own south edge at x 11704 is
  91/48/37, the strip's west edge 48/7/30). `s_top_5.png` (4x).
- Box to strip: the box's east line (x 11343) is the only thing between its interior and the cream strip on
  y 11800-11818 (88-103/61-87/45-56, with 142-175/110-153 directly east of it at x 11346); no field (trap 42).

**H3. The metals of `wr_r12` and `wr_r14` pass over the two tie boxes: no contact** (and `regs`'s two contacts are
removed, commit 22981bda, a commit of its own). `regs` run 1 drew `C 11378,12297` (firm, found by its review round 1:
"bright centre in a dark ring in both metal shots, a green hole in the clean shot") on a pad `P 11373,12283:11392,
12300`, and `?C 11331,11810` on `?P 11325,11798:11343,11820`, when the structure under them was not drawn. With the
loads drawn, those contacts join `wr_r12` to `rc_ci` and `wr_r14` to `rc_lo4_set` (the extraction's two errors
"carries several names" before the removal): R12's write strobe would be the row counter's count enable, and R14's
the output of a NOR over four counter bits. What the photos have:
- **No pad, and the metal keeps its width.** Each box is a 35 x 34 px (lower) and 31 x 30 px (upper) heavy-outlined
  box that shows on both sides of the 14 px metal (its east part in the open, x 11386-11397, with its own rounded
  outline in both metal shots: `s_bot_3.png`); the metal is 12 px bright on the box's centre rows and 25 px south of
  it (`textmap.py 11354 12262 11404 12326 2 --acid`, rows 12296 and 12320). The certain contacts of the same metal
  (`regs`'s (13386,17302), (10935,9532)) are on poly pads at a line's end.
- **Ring and bright centre are what such a box under a thin metal shows** (traps 26, 27): dark y 12278-12288,
  bright 12290-12300, dark 12302-12312 in both metal shots, the same at the upper box (bright y 11806-11812).
- **No hole at one place in the three stripped shots** (`px.py row Y 11366 11394 3 acid1b,acid1,acid`, Y = 12284,
  12288, 12292, 12296, 12299, 12302, 12306): on y 12292 the clean shot is tan (199/173/123) and chip 1's fringed
  shot 178/174/100 to 191/166/102, where chip 2's is green (113/150/122); on y 12296-12299 the clean shot is
  greenish (173/181/123, 111/135/100: the "green hole" of `regs`'s review, 16 x 6 px on the interior's south rim)
  where chip 1's fringed shot (188/160/125 to 209/139/130) and chip 2's (135/87/76, 141/64/60) are solid. The upper
  box has no green in any of the three (`px.py row Y 11319 11347 3 acid1b,acid1,acid`, Y = 11800 to 11818: clean
  179-194/148-163/101-133, red over green by 30-44 in chip 2's).
- **The same build twice** (trap 36): the two boxes are one mask feature turned 180 degrees, each the only box of
  its load, at the end of the plate's leg and on the strip's flank: the tie every load needs.
What is not shown: that a contact hole could not lie inside the lower box's interior (12 px across). The reading
rests on the four points above and on what the join would mean; it is the first thing given to the reviewer.

**H4. The VCC diffusion.** One diffusion x 10551-11322, y 11919-12183 (edge lines `px.py col 10572 11900 12200 4
metal,acid1b`; tan 195/175/130 under the rail) under about twenty bus metals, from six contacts on `cdp4`'s VCC
rail (`M 10570,11480 y13650 w=44`; ring centres y 11944, 11986, 12028, 12073, 12115, 12159 on that profile; `regs`'s
notes say seven) to the wider end piece. No poly is drawn or seen across it (`s_struct_1.png`, `s_struct_1m.png`,
every package's trace outlined). A piece of the rail is drawn again in this file (y 11925-12178) so that the
contacts have metal when the file is extracted alone.

Equations (all FIRM): `rc_ci` = 1; `rc0_ci_n` = NOT `rc_ci`; `rc_lo4_set` = NOR(`rc0_q_n`, `rc1_q_n`, `rc2_q_n`,
`rc3_q_n`), now with its load.

### J. `hc_ci` and its load under the VCC feed (block `mra_hcciload`)

The row y 17005-17028 runs on east from `mra`'s drawn end (x 12215) to a rounded end at x 12388, and at x 12340-12398
its poly runs on south under the north edge of the VCC feed (metal y 17037-17079) into the plate of a load: no edge
line between the row and the plate block (`px.py col 12366` and `col 12376 16996 17060 3 metal,metal1,acid,acid1b`:
orange poly y 17011-17029 in both metal shots down to the feed's edge line, salmon 213-227/155-174 under the feed's
margin y 17035-17041 in the clean shot). Plate x 12357-12410 over a strip y 17048-17081 (`px.py row 17063 12270 12500
4 acid1b,acid`: tan 12282-12354, gate salmon 245/172/124 12358-12408, tan 12418-12484; `px.py col 12385 16993 17104
3`: gate y 17052-17075, the strip's edge lines y 17047-17050 and 17078-17080, poly over field to y 17092). The
strip's east end (x 12412-12488, with a taller part x 12412-12450, y 17030-17095, closed) has the contact to the
feed at (12453,17058) (ring in both metal shots, specks in the clean shot). Its west end x 12281-12357 is the output:
the tie box on the row's south edge (outline x 12316-12343, y 17020-17048; `px.py row 17036 12300 12350 3` and `col
12330 17000 17064 3`: interior cream 184-200/159-184 at x 12324-12334, y 17033-17042; into the strip below through a
faint minimum 144/115/88 at y 17045; the row's orange poly y 17009-17018 directly above the box's north line y
17021-17027, no field: trap 42). Extracted: load W/L 33/53, gate `hc_ci`, between `hc_ci` and vcc; `hc_ci` = 1.
The feed is drawn on to x 12510 (it runs on east; a branch x 12405-12445 leaves it north at y 17037, not drawn).
Views `s_hcci_2.png` (5x), `s_hcci_3.png`, overlay `o_hcci.png`. Flanks of the row: `eof_tee.py h 17005 17028 12215
12330`, none.

### K. `rc_ci` (A1): looked at, nothing drawn

(2026-12-11, run 9: answered. The strap does not end at y 9518: a thin neck carries it on through rows r4-r10 to a
contact at r10's pad, on `rc_ci`. "Run 9", L.)

- Bus line A (y 9178-9195, drawn from x 12700 east) does not reach the pad (11976,9187) of r3's chain poly: `px.py row
  9186 11950 12720 10 acid1b,metal` is open ground (clean 152-164/138-145/97-103, metal 158-165/129-135/78-86) or
  field under a metal from x 12010 to 12690. So the pad has the chain poly, the contact and the strap, as drawn.
- The strap's foot over r4's H1 blob: `s_hswci_3.png`, `s_hswci_4.png` (6x, four shots) show what the second run
  saw: no ring, no hole. `tl5_tracks.py v 11978 9395 9640` prints "no metal in both: 9411-9420 9429-9439 9443-9456 9465-9474 9479-9490
  9523-9542 9593-9620 9622-9632": bars of 9-13 px down to the drawn end y 9518 (edges beneath), and metal in chip 2
  again south of it; where the strap really ends was not followed.
- By `rc_ci` and `hc_ci` the thing to look for is a load on this net, not a link to r4: none is at the pad or along
  the strap's west and east flanks as far as these views go (x 11925-12035, y 8930-9535).

## Run 7 (2026-12-10): the last `?` items but one, and the thin line x 12767-12782

Claimed region 11700-13045 x 6850-17050. A batch of four re-reads. Read with `tools/px.py` on the 19-row median
(`--comp mrarow`) and on single rows; every command is in `cache/scratch/mra/survey.md` (not committed), the
load-bearing ones in the comments of `trace/mra.txt`. Images `cache/scratch/mra/r7_*.png`. The standard is run 6's:
a tie is drawn firm when its box and the poly reaching it are read at its own place against a firm tie of the same
cell; poly is not seen through the 8-12 px band where it enters a box.

| Piece | Was | Is | Net |
|---|---|---|---|
| `dtie` (`mra_col4`) | `?B 12984,10219:13024,10270`, `?D 12988,10238:13014,10280`, `P 12925,10222:13020,10254` | `B 12993,10236:13014,10259`, `D 12996,10240:13024,10282`, `D 12986,10268:13014,10282`, `P 12925,10222:13008,10254` | `_d` |
| `dleg` (`mra_col4`) | `?D 12725,10225:12760,10262`; leg and band from x 12742, leg to x 12757 | `D 12725,10220:12772,10266`; leg `P 12746,10225:12765,10296`, band from x 12746 | vss, `_d`, gate `_m_n` |
| `footb` (outside the cells) | `?P 11815,17066:11870,17086`, `D 11805,17055:11832,17086`, `B 11803,17058:11834,17088` | `P 11822,17068:11888,17090`, `D 11808,17055:11834,17090`, `B 11810,17064:11840,17094` | `hc_lo4_set` |
| `l775` (outside the cells; `mra_col3`) | `?M 12775,13045 y14970`, `?M 12775,15015 y16940` | `M 12775,13040 y14950` with foot `M 12763,14928:12797,14968`; `M 12775,15012 y16920` with foot `M 12763,16895:12799,16940`; new `D 12750,10320:12776,10353`, `D 12774,10340:12802,10352` and `B 12775,10335:12803,10356` in the cell | two floating metals; vss; `_mb` joined to vss by `B 12775,10335:12803,10356` (review rounds 4 and 5) |

**`dtie`: the tie of `_d`'s load and the neck of `_d`.** The load's gate band (y 10223-10252) runs east from under the
wide vcc rail into the 26 px gap between that rail (east edge line x 12983-12984 on every row) and the ck_a rail
(west edge line x 13010-13011).
- The neck. `px.py row 10275 12972 13026 1 all --r 0 --comp mrarow` against the two firm crossings of the same gap
  (`row 10090`, the ck_a pass gate's inner diffusion; `row 10329`, the hold device's strip) and the field row
  `row 10160`, the same command. The neck row is the two crossings position by position in all four shots: chip 2
  172-179/121-143/84-90 at x 12990-13004 (field: 159-166/117-146, red over green by 7-22 against 30-44); chip 1
  163-168/111-127 (141-148/113-131); chip 2 stripped red over green by 10-22 (0 to -11); the clean shot's bump
  between the two margin bars reddish, 136-147/103-117/71-81 (green, 111-122/128-138/64-81), and the tan under the
  ck_a rail's margin from x 13009 (on the field row green, then pink, then the strip's edge line at x 13016-13018).
  The same on single rows (`row 10275 12984 13016 2 all` in rc5; `row 12270 12985 13017 2 all` in rc1 with its field
  row 12155; `row 9886 4166 4218 2 all` at `ur`'s `sl2`). Height: `px.py col 12998 10222 10288 1 all --r 0 --comp
  mrarow`: plain y 10272-10278 between edges that rise from 10268 and fall to 10283.
- The box. `px.py row 10248 12966 13026 1` and `col 13003 10222 10288 1 all --r 0 --comp mrarow`: a window x
  12999-13007, y 10244-10253, plain in both metal shots (chip 2 131-162/89-136/52-83, chip 1 113-146/101-139) and in
  chip 2's stripped shot (134-146/110-123/70-78), dark in the clean shot (the open build of trap 28); lines north
  (y 10233-10242), south (10255-10259) and west (x 12995-12997); the east side merges with the ck_a rail's edge line.
- The poly reaching it. Clean shot under the wide rail's margin, `row 10248`: the load strip's east edge under the
  poly (x 12976-12980), then salmon 188-214/153-168/89-110 at x 12982-12988 (`px.py col 12985 10212 10290 2`: salmon
  y 10224-10250): the band runs on past the strip over field. Between x 12988 and the window (11 px) the metal shots
  have the rail's edge line and the box's west line with a dim shoulder between, and chip 2's stripped shot is red
  over green by 22-27 with no field: the band where a poly enters a box, as at the cell's firm ties.
- The box's own diffusion. `px.py col 13009 10222 10288 1` (clean shot, under the ck_a rail's margin): green field to
  y 10231, tan y 10241-10253 and 10258-10263, a weak dip at 10265-10268 (126-131/129-132/93-95), the neck to y 10278,
  green from 10281; the same on single rows (`col 13009 10224 10288 3 acid1b` in rc5, `col 13011 16752 16816 3
  acid1b` in hc0). `row 10262`: tan x 13004-13018 unbroken. So the strip has a bulge west under the box from about
  y 10240 to the neck.

**`dleg`: the second channel of `_d`'s pull-down.** The left leg of the gate (`_m_n`) lies in the 20 px gap between the
vss rail (east edge x 12744) and the thin line (west edge x 12765): open orange poly x 12748-12761 in both metal
shots (`px.py row 10236`, `row 10255`, `row 10285 12690 12790 3 all --comp mrarow`). It had been drawn 4-8 px west.
- Diffusion against both its edges: clean shot, `row 10255` and `row 10262 12730 12784 2 all --r 0`: tan
  196-200/166-186/128-138 under the rail up to x 12741 (the rail column, vss: contact (12714,10237); `col 12736 10196
  10304 3`: one tan stretch y 10211-10262 with no line across, so the vss band and the column are one), the leg's
  west edge x 12742-12744, salmon x 12746-12752, the leg's east edge x 12765-12768, `_d`'s tan from x 12772.
- One edge line crosses the leg, at y 10265-10271, in both metal shots (`col 12755 10196 10304 3 all --r 0 --comp
  mrarow`: 38/32/0 and 38/22/15 between orange 156-172/130-140 above and 153-161/117-122 below) and in the clean shot
  (`col 12748`: 92/69/41): the south end of the active area, in line with the south edge of `_d`'s band (`col 12776`).
  Under the rail's margin the leg is redder north of that line (229-232/160-167) than south of it (194-204/156-164),
  the difference between poly over a channel and poly over field. The same line at `ur`'s `sl2` (`col 3948 9836 9912
  3 metal,metal1`: y 9875-9881).
- So the gate wraps the corner of `_d`'s band: W/L 110/21 as extracted (106/21 with the `?D`).

**`footb`: the foot of group line B's load.** One instance. `px.py row 17078 11796 11912 2 all`: the box's interior
x 11820-11830 (clean cream 167-199/146-187/82-127), a greenish fall x 11830-11832 (165/175/123, 125/137/100), one
minimum x 11834, the red outline x 11836-11840, bright poly from x 11842-11844: 12 px, the sequence of load 1's and
load 3's ties ("Run 6", `tie3`). Orange poly x 11842-11886 in both metal shots (chip 2 123-179/81-126/46-67) and in
chip 2's stripped shot, which has no green between interior and poly (field there 56/83/50). `col 11821 17030 17104
2 all`: the clean shot is tan from the strip down to y 17066, cream y 17072-17080. The foot is the lower part of the
load's block (poly over field, y 17068-17087, its south-east corner cut: `px.py col 11862` and `col 11880 17060
17098 2 metal,metal1,acid`), not a separate stem; the box is at about 11810-11838 x 17064-17094. From review round
4: the load strip under the block is y 17032-17060, not 17018-17062 (`px.py col 11870 17006 17070 2
metal,metal1,acid`: edge lines across the poly at y 17030-17032 and 17058-17062), so the load is 30/46 as
extracted (it was 44/50); the two end boxes are drawn at their old height.

**`l775`: the thin line x 12767-12782 in rows r11-r18, and what lies under it at each row's foot.**
- `tools/follow.py` does not see the line (trap 19) and `tools/tl5_tracks.py v 12773 12990 15030` fails on 40-70 px
  in every row, the same on the r4-r10 piece (`v 12774 9860 10380`): the line is narrow (bright body 8-12 px) and
  dark over every edge it crosses.
- The ends (mosaic `r7_ends_all.png`: the top of rows r11, r12, r5, r15, r16 in both metal shots and the clean shot;
  `r7_l775_midbot.png`: the two bottom ends in four shots at 4x). Each piece begins with a plain rounded end over
  the n1 poly of its first row (y about 13038 and 15012), with no pad and no pit in the clean shot, where the passing
  rows have the line running on north; each ends in a widened foot (x 12763-12797, to y about 14968 and 16940) over
  ground that is plain pink in the clean shot (field under metal), with no ring in either metal shot. So both pieces
  are **floating**: the array's feed-through track, used in rows r0-r3 (bus line A) and r4-r10 (the slave clock on
  its way north) and cut off in the horizontal counter's rows. (2026-12-12, run 12: the piece of rows r0-r3 is not
  used either: its "contact" on bus line A is a line end over the poly, "Run 12", V.)
- The row's foot, local (12778,10345): the line is dark for y 10326-10340, bright at (12774-12783, 10342-10351) and
  dark again for y 10353-10359 in both metal shots, and `tl5_tracks.py` lists 40 px of low red minus green there in
  every row. It is not a contact: beside the certain contact of the same line on diffusion, (12784,12940), a 40 px
  square pad with a 20 px bright centre, a pit in the clean shot and a pitted box in chip 2's stripped shot, the
  place has no pad, no ring and no pit in any of three rows (`r7_tap_all.png`: rc5, the contact, rc4, rc1, in four
  shots at 5x). It is trap 36's picture: a diffusion under the thin metal, bright between its two outline bars.
- That diffusion is **the east end of the row's vss box**, which was drawn to x 12752 (`D 12689,10304:12752,10363`,
  rail contact (12713,10340) with pits): it runs on under the thin line as a tongue in two steps, x 12752-12775 from
  y 10320 to 10353 and x 12776-12793 at y 10340-10351 (`px.py row 10345 12754 12834 2 all --r 0 --comp mrarow` and
  `col 12786 10300 10372 2`: clean tan 191-203/171-176/117-133, the tan of the box under the rail; outline north
  y 10332-10338, east x 12794-12800, south y 10352-10358; pink field north of it; the same at `ur`'s `sl2`, `row
  9956 3947 4027 3 all`). Drawn in `mra_col3`.
- **The left leg of `_mb`'s poly** (x 12797-12812, to y 10355, "purpose not known" since the fourth run) runs down
  beside the `_m` box (west outline x 12814-12825; a pinkish sliver of field between them at x 12818-12820, from the
  reviewer). It is not a gate: `px.py col 12806 10296 10372 2 all --r 0 --comp mrarow` has the same salmon
  (213-223/159-174/106-117) and the same dim orange in chip 2 from y 10296, where pink field lies west of it, to its
  end at y 10352-10356, and no edge line crosses it. So there is no pull-down of `_m` gated by `_mb`.
- **Its foot ends on the tongue's east step, read as a buried contact** (review round 4; the tracer had written
  "passes 6-8 px east of the tongue" and "nothing crosses it"). `px.py row 10325` and `row 10345 12786 12828 1 all
  --r 0 --comp mrarow` (also `row 10312`, `row 10349`): above the step the leg's west edge is at x 12795-12796 (open
  orange poly x 12795-12801 in both metal shots, 131-142/90-106/52-61; clean salmon from x 12798); on the step's rows
  the same columns are dark in all four shots (chip 2 44-60, chip 1 44-71, clean 57-76) and the salmon begins at
  x 12803. So the step's heavy east line lies on the leg's west 6 px, and between the step's tan (to x 12792) and
  the leg there is one band of 8-9 px with a single minimum (x 12797-12798) and no field: the sequence at the
  cell's firm ties. The step is a closed box of the tie build: heavy lines north, east and south and a weak line on
  its diffusion side (x 12774-12776), brighter inside than the tongue west of it; the reviewer read it so in five
  copies, two of them `ur`'s (`c4l3`, `sl0`). Drawn `?B 12775,10335:12803,10356` after round 4, with the tongue run
  on under the leg's edge (`D 12774,10340:12802,10352`) and the 28 names `<bit>_mb` aliased to vss; **firm since
  round 5**, whose reviewer read the band at 1 px in the clean shot in all 28 copies (one minimum 8-9 px wide, tan to
  x 12792, salmon from x 12803; the leg's own west edge line, at x 12792.5 on rows 10305-10328, absent on the box's
  rows) against the leg's east flank beside strap A's box on row 10340, where two lines with a cell between are
  seen in all 28 (G5).

**Ambiguities of run 7.**

- G1, `dtie` (x 12988-12999, y 10240-10254): the poly is not seen through the 11 px band where it enters the box, in
  the open gap between two rails. If it did not enter, the load's gate, which has no other connection, would float.
- G2, `dtie` (x 13012-13024, y 10240-10266): two weak lines in the clean shot under the ck_a rail (x about 13015 and
  13022; 112-153, against 80/57/46 for the strip's field edge on row 10160) between the box's diffusion and the
  strip. Not resolved; drawn as one diffusion. The same net either way: the bulge joins the neck south of the box
  (`col 13009`), and the neck joins the strip.
- G3, `l775`: a weak line (124-129/110-120/74-80, against 59-76 for an outline) at x 12774-12776 between the two
  steps of the vss tongue. Drawn as one diffusion: read as the west side of the tie box's window (G5), like the
  weak lines beside `dtie`'s box (G2). If it were a break, the east step and `_mb` would be an island.
- G4, `l775`: the two pieces are drawn plain `M` on the strength of their ends and of the row-foot comparison. Where
  the line passes over each row's `mgate` box (12755-12782 x 10047-10068) it has not been re-read by trap 27's
  rule in any of the nineteen rows, for any of its four pieces (R63). A contact there would join the `_m` of
  several bits, and in rows r4-r10 the slave clock, so none is expected.
- **G5, the tie of `_mb` to vss** (`B 12775,10335:12803,10356`, `mra_col3`; all 28 copies). Drawn, firm: the leg's
  foot overlaps the east end of the vss tongue inside a buried-contact window, so `_mb` is vss: the transistor
  gated by `rst_cnt` (121/21) pulls `_m` to vss in reset, the long device from `_d` to `_m` (19/82) has its gate on
  vss exactly as the slave's from `_q` to `_q_buf` (16/82) has, and `_mb` is no longer a node that nothing drives
  outside reset. The other reading: the leg narrows by 6 px at its foot and stops 2-3 px short of the step's
  outline, with field under the dark band. What carries the tie: the leg's west edge is seen 6 px further west
  directly above the step than the salmon on the step's rows; one band with one minimum in all 28 copies, with no
  room for a strip of field and two outlines, where the leg's other flank shows two lines and a cell beside the
  `_m` box; the box's build (a window with a weak line on its diffusion side); the tongue and the leg have no other
  purpose. What is not seen: the overlap itself (it is not seen at any tie of this cell: F1-F3, G1). The reviewer
  of round 4, who found it, called it not proven and asked for `?B`; the reviewer of round 5, asked which state is
  right, read all 28 copies with the control and would make it firm. Drawn firm on the cell's standard (the top of
  this section), which `mgate`, `tie3` and `dtie` are drawn by. If it were wrong, `_mb` would be as before run 7
  (joined to `_m` in reset, isolated otherwise) and `_nx_g` would lose its reset path.

## Run 6 (2026-12-01): five of the cell's `?` items re-read at their places (master row r5 = rc5)

Claimed region 11700-13045 x 9880-10400. Read on the 19-row median (`--comp mrarow`) with `tools/px.py` and on
sub-pixel medians of the 19 rows (`tools/cdp1_sr.py`; `tools/mra_tiles.py` puts several places side by side); every
command is in `cache/scratch/mra/survey.md`, the load-bearing ones in the comments of `trace/mra.txt`. Images
`cache/scratch/mra/r6_*.png`. A batch of five re-reads, each of one or two `?` items; no shape outside them moved.
`tools/t.sh mra sameconn.py 3501874a` and `.venv/bin/python tools/sameconn.py 3501874a`: connections identical.

The standard is the one the top-left strips' ties were read by (AMB-026, 2026-11-29): a tie is drawn firm when its
box and the poly reaching it are read at its own place against a firm box of the same cell; poly is **not** seen
through the 8-12 px band where it enters a box, and a strip of field under about 3-5 px there is not excluded by
measurement (F1-F3). The firm controls of this cell: load 1's tie box (run 5, reviewed) and the buried contact on
q's neck (12234-12266, 10010-10038).

| Piece | Was | Is | Net |
|---|---|---|---|
| `tieci` (`mra_chain`) | `P 11890,10207:11935,10262` and `?P 11893,10258:11906,10290` | `P 11878,10207:11940,10262`; the `?P` deleted | `_ci_n` |
| `tie3` (`mra_col3`) | `?P 12509,10122:12529,10150` | `P 12513,10124:12528,10150` | `_nx_g` |
| `arm4` (`mra_col3`) | `?P 12545,10268:12580,10283` | `P 12545,10270:12580,10286` | `_nx_n` |
| `mgate` (`mra_col4`) | `?P 12744,10050:12772,10066`, `?B 12752,10047:12774,10068` | the same `P`, `B 12755,10047:12782,10068` | `_m` |
| `zjog` (`mra_col4`) | `?D 12744,9932:12758,9969` | `D 12742,9932:12754,9969` | `_q_buf` |

**`tieci`: the load of `_ci_n` (INV2 of the chain column).** The first run drew the load's plate 8 px clear of the n2
trunk and tied it by a stem down into the trunk's buried contact, "stem not resolved". The stem is not there, and
the plate and the trunk are one poly:
- Rows y 10230 and y 10252 (`px.py row Y 11852 11956 3 acid1b,metal1,metal,acid --comp mrarow`). Clean shot: the
  trunk's open poly (dark red-orange, x 11858-11876), then bright salmon 217-229/162-167/107-119 at x 11882-11891,
  where the rail's protected margin begins, with no line between; one dark line x 11894-11897 (the load strip's west
  edge under the poly); the channel, salmon-pink 232-242/159-173, to x 11921; one line x 11927; salmon over field to
  x 11939; the plate's east edge x 11942. Field under this rail's margin is pink (below), not salmon.
- The dark line x 11879-11883 in both metal shots and in chip 2's stripped shot is the rail's own west edge and its
  ghost: it is at the same x on every row (y 10230, 10252, 10270, 10290), and the stripped shot has poly orange on
  both sides of it (144-158/105-124 at x 11867-11876, 139-171/91-121 at x 11885-11891). The rail is at about
  x 11882-11936 (drawn 11893-11941: geometry, not changed).
- No stem: `px.py row 10270 11868 11950 3 ...`: east of the trunk's red outline (x 11880-11883) the clean shot is
  pinkish 187/121-133/104-117 for x 11886-11892 (field under the margin: green 121-133 against 162-167 on the plate
  20 px north), then n2's west edge (x 11895-11898) and n2's tan from x 11901. The plate's bottom edge is one line
  y 10262-10265 right across (`px.py col 11888 10250 10310 3`).
- So the load's gate is on n2 by the trunk and its foot into the buried contact (12 px of dim salmon and a 4 px ring
  between the trunk and the box's cream interior, `px.py row 10290 11856 11926 2`), both firm since the first run.

**`tie3`: load 3's tie (`_nx_g`).** The box (12509-12541 x 10118-10147) lies north of the plate, in the gap between
L1 and L2.
- `px.py row 10132 12496 12566 2 all --comp mrarow`: inside the box a poly bar x 12514-12526 (orange in both metal
  shots: 138-161/99-137, chip 1 132-161/102-129), a line x 12528-12532, a floor bar x 12534-12538 (chip 1's metal
  shot red = green, 74-93/77-84: bare silicon) that is one piece with na's tan under L2 (193-202/165-184 at
  x 12544-12556). The picture of the two controls (bar, line, bar in one heavy outline).
- `px.py col 12520 10112 10156 1 metal,metal1,acid1b,acid --r 0 --comp mrarow`: interior to y 10138; plate (salmon
  212-222/132-152) from y 10150. Between them the clean shot has cream, a greenish fall, one dark minimum
  (y 10142-10143, 75/64/39), the plate's red outline (y 10144-10149), salmon: 11 px. **Load 1's firm tie has the
  same sequence in the same 11 px** where its arm enters its box (`px.py row 10150 12322 12344 1
  metal,metal1,acid1b,acid --r 0 --comp mrarow`: cream to x 12325, minimum x 12331-12332, red x 12333-12335, salmon
  from x 12337). The fall is greenish at both: on single rows green over red by 5-25 at load 3 (`px.py col 12524
  10130 10150 2 acid1b --r 0`: y 10134-10140; the same at dy +1995) and by 17-29 at load 1 (`px.py row 10150 12324
  12334 1 acid1b --r 0`: x 12325-12329); the median had flattened it to red = green, and this section first said
  "no green" (corrected from review round 3). Neither has a stretch of field's green as wide as a gap (field north
  of the box: 72-74/85-89/46-48 over 10 px and more).
- Chip 2's two shots have the band in three parts: a line (y 10141-10143, 45/31/11), a brown stripe (y 10145-10148,
  71-83/48-63/34-41; stripped shot 88-96/72-76, red over green by 16-20 where field is 143/140), a line (y 10149-10150).
  The stripe is only as wide as the poly bar (`px.py row 10146 12500 12544 2 ... --r 0`: x 12516-12526, dark on both
  flanks). Chip 1's metal shot has 9 px of flat dark. That is trap 28's picture of every tie whose box lies north of
  its plate (F1).

**`arm4`: load 4's arm (`_nx_n`).** The plate's upper part lies under L2; the box with the pad's poly lies under L3;
the arm crosses the 26 px gap between them.
- `px.py row 10279 12552 12584 1 metal,metal1,acid1b,acid --r 0 --comp mrarow` against the field row y 10257 in the
  same gap (same command, x 12562-12584). Arm row: poly in the gap, orange in both metal shots (152-157/112-130/50-58
  at x 12560-12564; chip 1 153-158/89-93), a line at x 12567-12569 (minimum 72/55/22), four pixels of the poly's hue
  (x 12570-12573: 78-84/50-55/31-35, chip 1 89-95/54-58/33-40), then a second line (x 12574-12576). Field row:
  bright ground 157-160/146-152/87-89 up to x 12571 and L3's edge line. So there is no ground between the arm
  and L3's edge: the line at x 12568 has poly's colour on both sides. The second line is the box's band and not
  only L3's edge (review round 3): at `ur`'s `sl0`, where neither L2 nor L3 lies over the cell, both lines are
  there with the same four pixels between (`px.py row 10845 3749 3775 1 metal,metal1 --r 0`: orange poly to
  x 3759, minima at x 3762-3763 and x 3769-3770, 71-76/46-50/26-36 between), and there the poly is seen unbroken
  from the plate's upper part across the gap in both metal shots.
- Clean shot on the arm row: salmon under L2's margin to x 12556, the margin's bar, red open poly x 12564-12570,
  5 px of dark (x 12573-12577), the box's cream interior from x 12579. On the field row the same x are olive and
  pink.
- `px.py col 12562 10250 10304 2 all --comp mrarow`: field, the arm's north edge y 10264-10268, poly y 10270-10285,
  its south edge y 10286-10290, a pocket of field (12556-12568 x 10291-10297, green in the clean shot). The arm was
  drawn y 10268-10283.
- What lies under L3 is not seen in the metal shots (F2): L3 is dark over the box's bars (R63's stretch).

**`mgate`: `_m` on the gate of `_m_n`'s pull-down.** The gate poly (the column x 12730-12747 under the vss rail's east
half) has a tab east at y 10050-10066; `_m`'s finger (D 12764-12800 x 10049-10065) comes from the east; the box is
under the thin line x 12767-12782.
- `px.py col 12750 10034 10082 2 metal,metal1,acid1b,acid --comp mrarow` (the tab in the gap): field to y 10042
  (clean green 125-136/149-161), edge, poly y 10050-10066 (metal 140-151/113-117/47-62, chip 1 133-149/94-100, clean
  salmon 193-217/139-164), edge.
- `px.py row 10057 12744 12772 1 metal,metal1,acid1b --r 0 --comp mrarow`: salmon to x 12752; 10-11 px of dark
  (x 12755-12765: chip 2 minimum 42 at x 12758-12759 with a red-brown shoulder to x 12764, chip 1 flat 54-58; the
  clean shot two minima at x 12757 and x 12764 with 131/114/82 between, neither green nor pink); cream from x 12767.
  The field row y 10040 has green at x 12749-12758 (`px.py row 10040 12740 12790 3 all`).
- `px.py col 12773 10034 10082 2 ...` (under the line): pink field, outline bar y 10044-10050, cream interior
  y 10052-10063 (159-199/119-176/105-127), bar y 10065-10072, pink field. The box is drawn to that outline
  (12755-12782 x 10047-10068; it was 12752-12774).
- The thin line over the box: dark over both bars and bright between, in both metal shots (`r6_gb.png`). No pad and
  no widening: a bright centre over a box (trap 26), not a contact; a contact would put the line (`ck_a` on its way
  north in rows r4-r10) on `_m`. The line is drawn plain `M` through all rows since the fourth run: R63's kind, not
  re-read here (handoff).

**`zjog`: the jog of the `_q_buf` strip.** The strip from line C's upper box (y 9957-9969) and the strip east to the
buried contact (y 9932-9948) are joined by a column x 12742-12753 under the vss rail's east edge and margin.
- `px.py col 12747 9922 9978 2 acid1b,metal,metal1,acid --comp mrarow` and `px.py col 12750 9924 9976 2 ...`: one
  plain stretch from y 9934 to y 9968 with no line across it in any of the four shots (clean tan 194-201/150-179/
  134-138 and 172-183/150-171/133-139; chip 2's stripped shot red over green by 20-43; chip 2's metal shot
  97-152/86-109; chip 1's 100-142/80-98), between an edge at y 9928-9932 and one at y 9970-9974 that dip to 29-47 in
  each shot. Protected field is pink in this column of the cell (under the thin line 25 px east, `px.py col 12773
  10034 10082 2`: 160-190/104-123/104-127 at y 10076-10082), not tan.
- `px.py row 9940 12712 12790 3 all --comp mrarow`: east of the rail's edge line (x 12745, 3 px) the upper strip is
  plain diffusion in both metal shots from x 12749 (158-170/120-139/82-87: blue 82-87, not poly). `px.py row 9963
  12700 12790 3 all`: the lower strip is tan under the rail to x 12748 and nothing runs on east at that y.
- The dark hook west of the column (12725-12741 x 9922-9952, dark in all four shots, the rail's metal dim over it) is
  the 15 px of field between the n1 poly's corner and the column.
- So the poly that leaves each row east at (13050, 9955-9977) is on `_q_buf` without an uncertain item (it was
  "an assumption resting on that `?D`": "Run 5").

**Ambiguities of run 6.**

- F1 (12513-12528 x 10139-10150), `tie3`. Poly is not seen through the band between the box's interior and the
  plate; chip 2 shows line / stripe / line there (trap 28: "what it is is not decided"). Drawn firm on the clean
  shot's sequence against load 1's and on the two bars inside the box. If the plate did not enter the box, load 3
  would have no tie and `_nx_g` no pull-up.
- F2 (12566-12580 x 10270-10286), `arm4`. The arm is seen to L3's west edge line; under L3 the join to the pad's poly
  over the box is not seen. The arm and the pad both lie on the box (B 12577-12599 x 10267-10299).
- F3 (12755-12766 x 10050-10066), `mgate`. The same band between the tab and the box, in the gap between two metals,
  where the clean shot shows a gap's bar of its own (trap 2). The alternative (the tab ends before the box) would
  leave the pull-down's gate, a column of 145 px, with no connection at all: no other poly or contact is on it.
- F4, `tieci`. The rail hides the plate's west flank in the metal shots; the join is the clean shot's unbroken
  salmon and chip 2's stripped shot. Same nets either way (the stem had tied the plate to the same box).
- F5, **load 2's tie, re-read and not changed: `?B 12306,10301:12324,10332` stays** (`_q_n`, and `_q_buf` behind it).
  What is seen (`r6_t2.png`; `px.py col 12318 10284 10310 1 ... --r 0`, `row 10282 12286 12322 1`, `row 10293` and
  `row 10316 12296 12344 2 all --comp mrarow`): the plate's upper part is y 10275-10298 for x >= 12326 and has a
  stub west, y 10276-10288, to x 12311; under the stub's west end a notch (12313-12325 x 10289-10298); one dark
  band y 10298-10305; below it a bar of the output diffusion, x 12309-12318, y 10306-10326; the plate's lower part
  (the channel) begins at x 12326, not 12315. Two readings, **both with the gate on `_q_n`**: (i) the notch is the
  floor of a contact window on the bar's north end (run 5's E6); (ii) the notch is field and the stub ends on the
  east ring of the g1 poly's buried-contact box (12279-12313 x 10281-10312), 8 px of dark between the stub's poly
  (x >= 12311) and the box's cream interior (x <= 12302), where line A's east edge line also lies. The notch has
  field's colours, dimmed, in all four shots (clean 101-113/150-166/84-94 against 130/172/86 on field 28 px north;
  both metal shots near red = green at its lower rows), which a window's floor also has (trap 26, and load 1's floor
  in chip 1's metal shot); a window of 12 x 9 px would be half the size of every other box of the cell, which
  speaks for (ii). At `ur`'s `sl0`, where a wide metal covers the corner and the clean shot is protected, the notch
  is neither pink nor green (129-151/83-118/62-97: `px.py row 10857` and `row 10861 3475 3531 2 acid1b,acid,metal`)
  and the stub is 8 px of dark from the box's tan interior (`row 10853`). Not decided; the `?B` is left where it
  was. What would settle it: a copy of the corner without line A and in the open, or a sharper stripped shot.
- Seen on the way, not changed: the VCC rail of the chain column is at about x 11882-11936 (drawn 11893-11941); the
  thin line x 12767-12782 is at about x 12776-12789 at y 9963 and dark over `mgate`'s box (R63's kind).

## Earlier status texts: runs 4 and 5 (the record)

**Run 5 (2026-11-30, richtw1, Fable 5.2): the next-value network on node `m` (`_nx`) is extracted.** `_nx` has no
pull-up because it is the output of a two-way selector, not of a gate: `_nx` is joined to `_q_buf` = NOT `_q_n` (a
new inverter: load 1 and the g1 pull-down under M1) while the carry-in is low, and to `_q_n` while it is high (the
bottom of R ends in a buried contact on the g1 poly). So **`_nx` = `_q` XOR carry-in, and the master takes
(`_q` XOR carry-in) AND NOT L3** on its clock. 648 transistors in this file (19 more: load 1 of each row; 28 more in
the whole chip with `ur`'s nine copies), extraction clean. Section "Run 5" below; ambiguities B2, B3, B4 closed.
Every equation of the cell is still **marked**: the load ties and three joins of the earlier runs are `?` items
(Not done, 1).

**What it is (fourth run, serial session 2026-11-15): 19 bits of synchronous two-phase
counter**, in the chain groups the first run found (r18..r11: eight bits, carry in at r18;
r10..r4 and r3..r0: carry in at r10, see A1 for the r3/r4 link). Each row is one counter
bit: a master latch `a` loaded during `ck_b`, a slave node `q` loaded during `ck_a`, and
the toggle logic `m` between them. The earlier statement that "`q` is not made in the row"
was wrong: the `q` poly ends in a buried contact on the `ck_a` pass gate.

- Traced, placed 19 times, checked instance by instance, 629 transistors with
  `trace/trunks.txt` loaded, extraction clean (0 errors, 0 warnings):
  - `mra_chain` (first run): the chain column x 11730-12060, group lines at x 11700, rails.
  - `mra_col2` (second and third runs): x 12000-12470. `g1 = NOT q`, the network on `m`,
    routes of `p3`, `q`, `n1`, `m`; the hold device between `q` and net `z`.
  - `mra_col3` (third run): x 12470-12770. Loads of `na` and `nb`, `nb = NOT m`, the `ck_b`
    pass gate `na <-> a`, the `ck_a` pull-down of `na`, the pull-down of `p3`.
  - `mra_col4` (fourth run): x 12750-13045. `nb`'s pull-down of `na`; node `a` and its
    second `ck_b` gate to node `b`; `p3 = NOT a` with its load; `d = NOT p3` with its load;
    the `ck_a` gate `d <-> q`; the long feedback device `d <-> a` gated by `b`; `z` and `n1`
    on to the right edge.
- (Until run 5: load 1 and its node (B2) and the unresolved branch of `m` (B3, B4) were not traced; they are
  now, section "Run 5".) NOT traced: The wiring channel x 13040-13375 (where `n1` and `z` go), the
  routing channels and both ends of the array; the line x 12767-12782.

## Run 5 (2026-11-30): the next-value network on `_nx` (cell `mra_col2`, master row r5 = rc5)

Claimed region 12000-12480 x 9950-10400. Read on sub-pixel medians of the 19 rows (`tools/cdp1_sr.py`, offsets of
the 19 instances; images `cache/scratch/mra/sr_*.png`), measured with `tools/px.py ... --comp mrarow` (the 19-row
median) and on row r5 itself, then checked on `ur`'s copies. Each number below has its command in
`cache/scratch/mra/survey.md`; the load-bearing ones are repeated in the comments of `trace/mra.txt`.

**What was drawn** (master coordinates):

| Piece | Where | Evidence |
|---|---|---|
| Top band of R, now firm (was `?D`, B4) | D 12079-12222 x 10153-10166 | under the g1 metal the clean shot is tan 193/178/126 for x 12128-12180, where field under the same metal 40 px south is pink 196/120/131; in the 14 px gap between the rail and the g1 metal both metal shots are plain, red over green by 35, with no edge line between the metals' own (`px.py row 10160 12098 12132 2 all --comp mrarow`), chip 2's stripped shot red over green by 19; in the open x 12196-12212 both metal shots show diffusion (172-177/127-138/84-89). The row y 10158 is dark at x 12152-12180 in three shots because it runs along the upper edge line of the g1 metal's elbow; the clean shot has no dip there |
| Node X = `_q_buf`, east part | D polygon 12245-12304 x 10153-10181 and 12298-12347 x 10168-10194 | one diffusion from under M1 across the M1 / line A gap (plain in both metal shots, no edge line: `px.py col 12262 10128 10240 4 all`), under line A (tan; the metal has no ring and the clean shot no specks: no contact of `rc0_q_buf`) and past line A's single edge line (x 12293-12301, 8 px) to line B (`px.py row 10173 12284 12332 2 all --comp mrarow`: plain 170-174/130-140/84-87 in both metal shots; the clean shot's reddish bar there is the gap between two metals, trap 2). **In `ur`'s row sl0 no line A covers the cell** and the region is one plain area in both metal shots with no line across it (`cache/scratch/mra/sl0_open.png`; the same row there: plain 133-176 from x 12284 to 12326) |
| Load 1 (B2) | strip D 12340-12410 x 10169-10194 into the VCC box of `mra_col3` (contact (12433,10172)); gate block P 12350-12400 x 10142-10206; arm P 12318-12356 x 10139-10162; tie box B 12306-12332 x 10136-10162 on a floor D 12308-12330 x 10138-10172 | `px.py col 12354 10130 10212 3 all --comp mrarow` (under line B's margin): duller salmon y 10142-10160 (poly over field), edge, bright salmon 239-251/152-174 y 10172-10190 (channel), edge; the arm is salmon under line B (222/168/112); the tie box shows in both metal shots a plain bar x 12309-12316 (chip 1: red = green) and a bar x 12320-12327 with a dark line between, the picture of the buried contact on q's neck (12234-12266, 10010-10038; `sr_K1.png`). W/L 25/50, like load 3 (27/48) |
| The g1 poly's corner | one polygon for the run y 10188-10205, the diagonal and the column x 12281-12303 | the run turns south-east at x 12268-12277 under line A's jog (clean shot rows y 10190-10214: salmon x 12271-12278, 12271-12284, 12271-12290, 12277-12296, 12283-12299); drawn with a square corner before, which would have overlapped X. Same net |
| B3: the bottom of R onto the g1 poly | D 12119-12135 x 10270-10302, B 12116-12140 x 10281-10305 (the tab P 12127-12155 x 10285-10308 was drawn) | below |

**B3.** East of the rail the clean shot is inverted in this open group (trap 28: it has a cream tab at y 10271-10282
where both metal shots and chip 2's stripped shot have a dark line, and a dark blob where they have a plain box; the
g1 pad's contact (12171,10296) is at the same place in all four shots, so it is not a shift). In the three other shots
(`sr_J4.png`; `px.py col 12126 10222 10330 3 all --comp mrarow`, `px.py row 10292 12100 12200 3 all --comp mrarow`):
R's bottom is plain to y 10272; **one** dark line y 10272-10281 (9 px); a plain interior x 12122-12132, y 10282-10296
(metal 152-173/121-130/69-79, chip 2 stripped red over green by 29: diffusion, not the yellow-green of field,
110/113/73 at (12150,10262)); a dark band x 12133-12142; the poly tab of the g1 pad, orange, x 12143-12154; dark
y 10297-10307, then 10 px of field and the VSS band from y 10324. The outline is 30 x 30 (x 12112-12142,
y 10276-10306). That is the picture of the buried contact on q's neck in the same cell (diffusion bar, dark line, poly
bar inside one heavy outline), and the single 9 px line between R's bottom and the interior leaves no room for a field
gap (a gap is two edge lines and ground between: 30 px between the box and the VSS band). The alternatives of the
earlier runs are excluded by the same profiles: no diffusion runs on south into the VSS band (field y 10309-10318),
and the tab does not cross a diffusion (the interior lies wholly west of it and is closed below). Read: **a buried
contact, the bottom of R is on `_q_n`.**

**The cell as extracted now** (one row; ck_m, ck_s, L3 are the counter's own lines):

```
_q_n    = NOT _q                              inverter g1 (load 2)
_q_buf  = NOT _q_n                            NEW: load 1 25/50, pull-down 52/17 (the g1 poly under M1)
_nx    <-> _q_buf   while _ci_n               57/21 on R: carry-in low, the bit keeps its value
_nx    <-> _q_n     while carry-in            57/23 on R: carry-in high, the bit toggles
_ci_n   = NOT carry-in;  _co = NOR(_ci_n, _q_n) = carry-in AND _q
_nx_n   = NOT _nx
_nx_g   = NOR(_nx_n, L3)
_m     <-> _nx_g    while ck_m                master
_m_n    = NOT _m;  <bit> = NOT _m_n;  _d = NOT _m_n
_q     <-> _d       while ck_s                slave
_d     <-> _m       through the hold device gated by _mb;  _mb <-> _m while rst_cnt
_q     <-> _q_buf   through the hold device 16/82, gate vss (review round 1, below)
```

So `_nx` = `_q` XOR carry-in: a pass-transistor selector between the slave restored (`_q_buf`) and its inverse, which
is why no pull-up was ever found on `_nx`. **The master's next value is (`_q` XOR carry-in) AND NOT L3.** The counters
count up; a bit toggles when every lower bit's slave is 1 and the counter's carry-in (`rc_ci`, `hc_ci`, `hsw_ci` (old name); in
`ur` the nets on `sl0`'s and `c4l0`'s chain poly) is high. With the carry-in of bit 0 low the master reloads the
slave's value: the carry-in is a count enable. `tools/unsure.py --equations` calls every one of these DEPENDS: each
net of the cell has a `?` item of the earlier runs on it (Not done, 1); nothing drawn in this run is a `?` item.

**What this says about when a comparator sees which count** (from the equations above and the clock generators of
`notes/operation.md`, not simulated):

- The output line of a bit is the buffered master (`<bit>` = NOT `_m_n`). The master is transparent while ck_m is
  high and takes `_nx_g`, which is made from the **slave**. The slave is transparent while ck_s is high.
- `rc`, `sl`, `c4l` (private clocks: ck_m high during the step pulse, ck_s high between pulses): between steps the
  slave follows the master, so master = slave = the current count and `_nx` holds the count plus one. When the step
  pulse begins the slave closes and the master takes `_nx_g`: the comparators see the new count from the start of the
  pulse. What the master keeps is `_nx_g` as it stands when the pulse ends.
- So an L3 line loads 0 only if it is high while that counter's master clock is high (and still high when it falls):
  L3 high between pulses pulls `_nx_g` low and changes nothing that is stored. With L3 high during a step pulse the
  master takes 0 whatever the count and the carry-in.
- `hc`, `hsw`: master on `ck_b` (CLK high), slave on `ck_a` (CLK low), every cycle; the same statements with "step
  pulse" read as "`ck_b`".
- `_mb` outside reset: `rst_cnt` is a copy of the reset (`eof` run 81), so outside reset the pass transistor between
  `_m` and `_mb` is off and `_mb` is an isolated node that gates the long device from `_d` back to `_m`. Whether that
  device then conducts depends on whether it is a depletion device (AMB-002: not visible in the photos). Not traced
  further in this run.

**The copies.** `mra_col2` is placed 18 more times here and 9 times in `ur` (`sl0`-`sl4`, `c4l0`-`c4l3`: the scan line
counter's cell is this cell by `@inst`). `tools/t.sh mra cellcheck.py mra_col2 --bbox 12070,10125:12420,10330 --layer
metal` (and the same with `TRACE=ur`): all 27 copies match the master, median correlation 0.93-0.97, bad blocks
0-3.3 %. The one copy that differs in the metal is `sl0`: line A does not run over it (0.93), which is what shows node
X in the open. The key profiles were repeated on `sl0` and `c4l3` (B3's column and row, the tie box's column, the row
y 10173): the same lines at the same places within 3 px. Full extraction: 2,496 nets, 4,970 transistors, 0 errors,
0 warnings; `sl#_q_buf` and `c4l#_q_buf` = NOT `_q_n` like the rest.

**Found by the review (round 1): the far side of the hold device (old name `_z`) is node X.** Line C's lower box
(D 12350-12408 x 10066-10132) has a tongue west under line B, D 12296-12355 x 10114-10130 (the clean shot is tan under
line B, `px.py col 12330 10096 10140 3 metal,acid1b --comp mrarow`: 198-202/157-181/132-137 for y 10117-10123, and
both metal shots are plain with red over green by 35-40 in the gaps A/B and B/C, `px.py row 10122 12284 12362 3 all
--comp mrarow`), and from the tongue's west end a neck, D 12293-12305 x 10126-10156, runs south past the west side of
load 1's tie box into X. So one more line of the cell:

```
_q     <-> _q_buf   through the hold device 16/82, gate vss (always on if a depletion device: AMB-002)
```

The slave is not a bare clocked node: its own restored copy is fed back to it, weakly, so it is static. And the strip
that the fourth run followed east as net z (y 9932-9948, the buried contact (12960-12992, 9950-9980) and the poly out
of the row at (13050, 9955-9977)) carries `_q_buf`: the slave's value leaves each row beside the master's (marked
by the fourth run's `?D 12744,9932:12758,9969`, the strip's jog). This
answers re-read item R9 and ambiguity C2. The third run had seen the tongue ("more diffusion under line A", B2) and
run 5 had taken the neck's tan under line A's margin for X's corner.

**Joined only through an uncertain item (trap 17; `tools/unsure.py`, the merge gate's check 6).** Each `_q_buf` has
two labelled pieces: the node in `mra_col2` (X, load 1, line C's two boxes and the strip y 9957-9969 to x 12750) and,
in `mra_col4`, the strip y 9932-9948 east of x 12752 with its buried contact and the poly out of the row. The fourth
run joined the two by the jog `?D 12744,9932:12758,9969` ("not looked at closely") and gave both the one name `_z`;
run 5 only moved that name onto `_q_buf`. So for every bit the statement "the poly that leaves the row east at
(13050, 9955-9977) is `_q_buf`" is an **assumption resting on that `?D`**, not a traced join: the fix check of round 2
read the jog at the master as real (clean shot tan x 12742-12751, y 9934-9962, no edge line), which is one shot at one
copy; it stays `?D` until it is read at its place in a second shot (Not done, 1). Nothing inside the cell depends on
it (the selector, load 1 and the hold device are all on the `mra_col2` piece). The nets: `hc0_q_buf` `hc1_q_buf` `hc2_q_buf` `hc3_q_buf` `hc4_q_buf` `hc5_q_buf` `hc6_q_buf` `hc7_q_buf` `rc0_q_buf` `rc1_q_buf` `rc2_q_buf` `rc3_q_buf` `rc4_q_buf` `rc5_q_buf` `rc6_q_buf` `hsw0_q_buf` `hsw1_q_buf` `hsw2_q_buf` `hsw3_q_buf` `sl0_q_buf` `sl1_q_buf` `sl2_q_buf` `sl3_q_buf` `sl4_q_buf` `c4l0_q_buf` `c4l1_q_buf` `c4l2_q_buf` `c4l3_q_buf`.

**Ambiguities of run 5** (none is a `?` item):

- E1 (12112-12142 x 10276-10306). B3's box read as a buried contact from three shots with the clean shot inverted
  there. If it were not one, the carry-in branch of `_nx` would be a dead end, as it was drawn. What would settle it
  beyond these photos: a stripped shot that reads in the open east of the rail.
- E7 (12293-12305 x 10131-10150). The neck that joins the tongue to X is seen plainly only at `ur`'s `sl0`, the one
  copy with no line A: there both metal shots and chip 2's stripped shot show it plain, with no edge line across it
  (`px.py col 3492 10670 10742 3 all`: 134-146 between the tongue's 168 and X's 167; a real edge at x 3473 dips to
  52), and one outline runs from the tongue's west end down into X's north edge (`cache/scratch/mra/review-1/
  sl0_neck.png`). At the other 27 copies line A's east edge line lies on it; the clean shot under line A's margin is
  between tan and pink there (`px.py col 12302 10100 10176 3 metal,acid1b,acid --comp mrarow`: 177-193/130-146/105-114).
  Drawn firm for all copies because the cell's poly and diffusion are one layout (the copies differ in metal only)
  and because the tie box itself touches the tongue with one 8 px line, as it touches X with one 10-12 px band.
  If the neck were absent, `_z` would be a loose end again and nothing else would change.
- E2 (12306-12332 x 10136-10168; moot for the nets since the review: the tongue north of the box and X south of it are
  one node). Load 1's tie box: whether its floor joins X to the south (the output diffusion,
  one dark band y 10155-10167 between: 12 px in chip 2, 9-10 px in chip 1) or to the west (under line A's margin,
  x 12296-12305) is not separated; drawn to the south. Both are node X, so only an isolated box would change
  anything, and then the load would have no tie at all.
- E3 (12265-12300 x 10181-10200). X's south edge beside the g1 poly's diagonal: the clean shot is pinkish under
  line A's jog (field under metal) at (12286-12307, 10196-10208), while `sl0`'s open copy shows the diffusion
  running to the poly with one line between. Drawn stepped, clear of the poly. Same nets; at most the g1 pull-down
  is some px wider than drawn.
- E4. The g1 pull-down of X is drawn 52 wide (x 12198-12250, the third run's D); the channel runs to about x 12262
  (`px.py row 10221 12196 12300 3 all --comp mrarow`: diffusion south of the poly to x 12262, field from 12265).
  Not redrawn (guide, section 3: lengths and widths are not redrawn for their own sake).
- E5. Not changed, seen on the way: line B is at x 12333-12350 from y 10138 (the trace jogs it at y 10152); line A
  is at x 12287-12305 for y 10210-10270 (drawn straight at 12276-12294: R64's kind); between the top band and the
  g1 poly's run there is a pocket of field (12185-12200, 10168-10182), which at 8x looks like a stub of the riser
  (`px.py col 12190 10146 10200 3 metal,metal1,acid --comp mrarow`: yellow-green, chip 2 stripped red = green).
- E6 (B5, load 2's tie, still `?B 12306,10301:12324,10332`): read on the way, not redrawn. The block's upper part
  reaches west to x 12311 (y 10276-10298) and its lower part, over the strip, only to x 12326; in the corner under the
  upper part there is a small window (12313-12325, 10289-10298: dim orange in both metal shots, green in the clean
  shot), one dark band y 10298-10304 below it, and below that a plain diffusion bar x 12310-12322 from the strip
  (`px.py row` at y 10286, 10292, 10300, 10310, 10320 x 12268-12346; `sr_J6.png`). So the tie is probably a buried
  contact at about (12308-12328, 10286-10304), 15 px north of the drawn `?B`, and the load's channel begins at
  x 12326, not 12315. A green patch in the open is field by this array's legend and a box's floor by trap 26: it wants
  a control of the same build before it is drawn firm.

## Survey

- Rows (tag, dy from the master row r5 at y 9912-10389, dx):
  r0 -2646, r1 -2169, r2 -1692, r3 -1215 | r4 -477, r5 0, r6 +477 | r7 +1040,
  r8 +1518 (dx 1), r9 +1995, r10 +2472 | r11 +3123, r12 +3601, r13 +4077, r14 +4554 |
  r15 +5097, r16 +5574, r17 +6051, r18 +6528 (dx 2). (dx 1 from r8 on.)
- All 19 rows score 0.87-0.89 against each other in `findcell.py` over x 11750-12950, so
  the row is one cell to first order. Median composite of the 19 rows:
  `composite.py mrarow 11660,9880:13060,10440`; view with `--comp mrarow`.
- Routing channels between groups: y 9182-9435 (six horizontal poly bus lines at
  y 9230, 9272, 9315, 9357, 9402 and one more, crossing the whole array and leaving left
  past x 11700), y 10874-10952, y 12869-13035, y 14951-15009.
- Vertical metal through all rows: VSS x 11803-11852, VCC x 11893-11942, VSS
  x 12055-12105 (traced); wide rails at x 12412-12455, 12700-12745, 12935-12990 and thin
  signal lines at about x 12265-12300, 12490-12620 (three or four, jogging), 12760-12830,
  12890-12915 (not traced, not identified).
- x 13000-13320: about 8 vertical metal lines (believed the internal data bus), not traced.
- Per row there are three horizontal poly lines along the top (y 9882-9900, 9924-9945,
  9970-9995 in the master) and three in the middle (y 10112-10133, 10158-10178,
  10245-10262) that run from the chain column to the right into the untraced columns.

## Local colour legend for `acid1b` in this array (corrected in the second run)

Checked on the traced INV1 (view `cal_open.png`) and on the VSS ring of `mra_col2`.

| | under metal (and within about 10 px of a metal edge) | in the open |
|---|---|---|
| poly | bright smooth salmon, red outline | dark red / dark orange, textured; in the row median (`--comp mrarow`) often orange with a dark-red border |
| diffusion | flat tan / khaki, dark outline, specks at contacts | dull mauve to pale pink-tan, dark outline |
| field | pink | green in narrow gaps, olive elsewhere |

Traps met here:
- **Salmon is poly only under metal.** Bright salmon in the open next to a narrow metal line is
  still poly (the riser 12175-12192 x 10188-10290 next to the g1 strip): the chip-2 metal shot
  shows it brown. Pale tan in the open can be diffusion (the strip 12205-12222 x 10153-10330):
  decide with chip-2 `acid`, where poly is orange and diffusion is plain inside a dark outline.
- A metal line 18 px wide over field leaves a pink tongue with its own thin outline (under the
  g1 strip, 12155-12175 x 10170-10282). That outline is not layout.
- Straight dark lines the full height of a view in chip-2 `acid` are ghosts of metal edges.
  The VSS rail's right edge is at x 12115, not 12105 as drawn (harmless).
- Metal-contact discs: on poly a green disc on salmon; on diffusion grey specks on tan.
- The row median is sharper than a single row at 4-5x; `view.py ... --comp mrarow` in `metal`
  at 2-2.2x is the easiest way to read the metal.

## Inventory (master coordinates; add the row's dy)

| Piece | Where | Cell |
|---|---|---|
| INV1 | active strip 11893-12192 x 10003-10088, buried contact 12003-12035 x 9960-9998 | `mra_chain` |
| spare driver finger + tab | 11735-11872 x 10022-10095 | `mra_chain` (+ `mra_tabx` in r7-r10, r15-r18) |
| NOR driver (node x) | 11745-11935 x 10112-10378 | `mra_chain` |
| INV2 | 11862-12100 x 10142-10360 | `mra_chain` |
| chain poly / strap to the next row | x 11958-11992 | `mra_link` (13 rows), explicit pieces for r3, r6, r10, r14, r18 |
| group line A | metal x 11689-11711, y 10888-12575 | explicit |
| group line B + load | metal x 11689-11711, y 14960-17062; load 11780-11955 x 17008-17088 | explicit |

| g1 route | band-1 pad 12110-12152 x 10105-10140, contact (12136,10122); metal strip x 12157-12175 down to contact (12171,10296) on poly pad 12152-12192 x 10281-10314; poly riser x 12175-12192, then right at y 10188-10205, down under line A (x 12281-12303) to buried contact 12279-12313 x 10281-10312 | `mra_col2` |
| inverter g1 = NOT q | gate 12227-12251 x 10270-10343 (hangs from the M1 pad); output diffusion 12251-12312 x 10283-10336; load block 12315-12375 x 10276-10338; VCC contact (12433,10305) | `mra_col2` |
| node q | metal M1 x 12226-12250, y 10047-10276; diffusion box 12209-12260 x 10045-10092, contact (12226,10066); neck and buried contact 12234-12266 x 10010-10038; poly y 10015-10034 to x 12437, up, then y 9977-9997 to the right | `mra_col2` |
| hold device (third run) | gate: VSS-land tongue onto poly pad (12183,10122); poly y 10119-10135, up at x 12263-12279 into the block 12264-12346 x 10056-10101; strip y 10072-10088 from the q box to the lower box | `mra_col2` |
| net `z` | lower box 12350-12408 x 10066-10132, contact (12376,10098); metal "line C" x 12362-12390; upper box 12355-12402 x 9963-10008, contact (12374,9982); strip y 9957-9969 to x 12750 | `mra_col2`, `mra_col3` |
| p3 route | INV1 gate poly continues right at y 9972-9994 to pad + contact (12325,9982); metal "line B" x 12320-12338 (12331-12349 below y 10152) down to contact (12337,10240) on a poly pad; poly y 10231-10248 to the right | `mra_col2` |
| stack on node m | diffusion R 12079-12136 x 10153-10279 under the VSS rail, crossed by band-2 (y 10175-10196, = n2: its stub under the metal strap is joined to the INV2 load gate block by poly 11932-11962 x 10207-10228) and band-3 (y 10233-10256, = cin); middle of R -> neck -> box with contact (12014,10213) -> metal x 12003-12031 -> contact (12019,10353) on the pad of the bottom line (poly y 10364-10381, from x 12003 to the right) | `mra_col2` |
| VSS diffusion ring | bottom band 12100-12220 x 10325-10356 (joins the VSS box at (12068,10335)); strip 12205-12222 x 10153-10330; top band 12079-12222 x 10153-10168 (uncertain corner) | `mra_col2` |
| load 1, NOT traced | gate block 12361-12400 x 10142-10200, VCC box 12405-12473 x 10150-10198 with contact (12433,10172), output diffusion 12325-12360 x 10168-10199 | - |

## Logic (traced)

One row N as equations, state after the third run. **Traced** (extracted from the trace):

```
g1  = NOT q                      q: line from outside (right), hold device q <-> z, gate VSS
x   = cin AND q                  cin = x of the row below, or a group line, or external (table below)
n2  = NOT cin
n1  = NOT p3                     p3: line from the right-hand part; n1 goes back right
m   : pulled low through [n2] -> [g1 52/17] -> VSS (the band joining the two is `?D`, B4)
      and through [cin] -> node rb (not resolved, B3); no pull-up found
nb  = NOT m                      load 4; nb gates something not resolved (C4)
na  = NOT ck_a                   load 3, pull-down gated by L3 (ck_a by trunks.md)
u  <-> na  while ck_b            pass gate 63/21 on L1
d2  : pulled low by gb           neither followed
```

**Believed, not traced**: `m = NOT(cin XOR q)` or a similar function of cin and q (second
run); u = node A, joined to node B by a second, larger `ck_b` pass gate; the `ck_a` rail
gates a third big pass gate at x 12947. Not known: what q is outside the array, what is
stored and where, what leaves the row besides `n1`.

Tools of the third run: `tools/mra_prof.py` (colours along a cut, raw or as class runs;
use `--raw`, the classes are rough) and `tools/mra_runs.py` (metal runs along cuts of the
median or of the die; lines over poly and diffusion drop out, so read several cuts).


Per row N (names `<bit>_<node>`). First-run pieces (chain column):

- `n1 = NOT p3`. INV1: pull-down 109/22, strong depletion load 85/39. `n1` runs right along
  the top of the row in poly (y 9924-9945) and left as a dead-end stub (H2).
- `n2 = NOT cin`, `cin` = chain poly from the row below.
- `x = NOR(g1, n2)` = cin AND NOT g1. Two pull-downs 57/22, load 32/49 (32/42 until run 14, 2026-12-23: the plate's east
  edge is x ~11870, "Run 14").
- Spare finger: third pull-down gated by `g1` from VSS to a tab; on a group line in rows
  r7-r10 and r15-r18, dead elsewhere.

Second-run pieces (`mra_col2`):

- **`g1 = NOT q`.** Inverter: pull-down 53/24 from the output diffusion to the VSS strip,
  gate = the poly hanging from the M1 pad (node `q`); depletion load 23/51 from the VCC rail
  x 12412-12462 (tie drawn `?B`). The output reaches the chain's band-1 by a buried
  contact, poly, a poly pad at (12171,10296), the metal strip x 12157-12175 and the pad at
  (12136,10122). So **x(N) = x(N+1) AND q(N)**: the chain is an AND chain of `q`.
- `q` is the node of metal M1: a diffusion box (12226,10066) + a buried contact to poly that
  runs right (y 10015-10034), up at x 12410-12437 and on to the right along the top of the
  row (y 9977-9997) and, third run, on to x 13045 (y 9957-9974 from x 12784) with no
  transistor on it. Nothing in the row drives it; the hold device is its only other
  connection. It arrives from the wiring channel on the right.
- `p3` (gate of INV1, so `n1 = NOT p3`) also arrives from the right: poly y 10231-10248,
  pad (12337,10240), metal line B, pad (12325,9982), poly y 9972-9994.
- Node `m` (the row's bottom line, poly y 10364-10381, which the first run called "H0" of
  the next row) has a two-branch network on the diffusion R under the VSS rail. The two
  gates are complementary: band-3 is `cin`, band-2 is `n2 = NOT cin` (the band-2 stub is
  joined to the INV2 load gate block, which is tied to n2; found at 6x, view `a2b.png`).
  - gate `n2` (57/21): `m` <-> the top part of R, which (by the uncertain `?D` pieces, B4)
    continues along the top and down the right side of the g1 pad, under the g1 poly
    (17/17, gate `g1`), to the VSS strip. As drawn: `m` is pulled to VSS when
    `NOT cin AND NOT q`.
  - gate `cin` (57/23): `m` <-> the bottom part of R (old name `_rb`), whose continuation was not
    resolved (B3) until run 5: it is on `_q_n`.
  `m` leaves to the right (port at x 12470); no load on it was found left of x 12470.
- **Hold device (third run).** The poly from the pad on the tongue of the VSS land is the gate
  of a load-shaped device, W/L 16/82, between the q box and the lower of two diffusion
  boxes at x 12350-12408. The boxes are joined by metal line C and the upper one continues
  as a narrow diffusion strip to x 12750: net `z`. Gate at VSS means a depletion device (as
  in cdp2, rdp3, larr: tagged `kind=hold`): a weak link `q <-> z`. Nothing else was found on
  `z` (C2), so what the link is for is not shown.

Third-run pieces (`mra_col3`), traced:

- `nb = NOT m`: pull-down 30/23 gated by the end of the `m` line, depletion load 27/52 (load 4; 27/73 until run 14,
  2026-12-23: the plate does not reach into the gap west of L1, "Run 14").
  `nb` leaves by a metal strap to a poly that runs up at x 12653-12680, y 10030-10108, and is a
  gate there; what it crosses is not resolved (C4).
- `na`: depletion load 27/48 (load 3); pulled to VSS through a transistor 40/22 gated by L3
  (`ck_g6`, read as `ck_a` until 2026-11-29; Corrections, 2026-11-30); connected to node `u` through a pass transistor 63/21 gated
  by L1 (`ck_b`). As extracted then: `na = NOT ck_a` (now NOR(`ck_g6`, `hc#_nx_n`)), and `u <-> na` while `ck_b`.
- `d2` is pulled to VSS by a transistor 62/17 whose gate `gb` is the vertical poly under the
  rail; neither `d2` nor `gb` has been followed.
- `q`, `p3`, `n1` pass through this column as plain poly: no transistor on them here.

Believed (not traced): `u` is node A of the right-hand part, which a second, larger `ck_b`
pass gate joins to node B; so during `ck_b` the nodes B, A (= u) and `na` are connected, and
during `ck_a` `na` is held low. That makes `na`/`u` a precharged or discharged line rather
than a stored bit, but it cannot be stated until A, B and the `ck_a` gate at x 12947 are
traced.

Chain (`cin` of each row), unchanged from the first run:

| Row | cin is | How |
|---|---|---|
| r0-r2, r4, r5, r7-r9, r11-r13, r15-r17 | x of the row below | poly straight down from band-3 into the next row's H1 blob |
| r3 | `hsw_ci` (old name) = `rc_ci`: a constant 1 (2026-12-11, "Run 9", L) | chain poly ends in a pad with a metal contact (11976,9187); the metal over the chain column runs on down through r4-r10 to a contact at r10's pad (11980,12875), on `rc_ci`'s poly |
| r6 | group line A | poly y 10893-10910 from the contact at (11699,10899) |
| r10 | `rc_ci`: a constant 1 (2026-12-11, "Run 8", H: the poly ends on a depletion load 600 px west and on nothing else) | poly y 12902-12925 leaving left at x 11700 |
| r14 | group line B | poly y 14962-14985 from the contact at (11699,14972) |
| r18 | `hc_ci`: a constant 1 (2026-12-11, "Run 8", J: the row is one poly with the plate of a load under the VCC feed) | poly down to y 17016, then right to x 12388 |

- Group line B = NOR(g1 of r15..r18) = AND(q of r15..r18), with a depletion load at its
  bottom end. Group line A = the same for r7..r10; its load is west of the array, found 2026-12-11 ("Run 8", H2; A3).
- x of r0, r7, r11 and r15 end at their H1 blob and are used by nothing in the chain column.

What the traced logic shows, and what it does not:

- Traced: a ripple AND chain over `q`, bottom row first, with 4-row look-ahead lines
  (r18-r15 feeding r14-r11; r10-r7 feeding r6-r0). In every row the chain value and its
  inverse gate the two branches of a network on the row node `m`, one branch of which also
  goes through a transistor gated by `g1 = NOT q`.
- Third run: `q` is not a bit stored in the row but a line from outside, and `m` feeds an
  inverter and the clocked part, so the "counter bit" reading below is no better supported
  than "comparator with its result latched"; neither is shown.
- Believed by the second run: this is a counter (incrementer), not a comparator. A network on a per-row node
  with one branch enabled by cin and the other by NOT cin, combined with q, is the shape of
  the bit's toggle logic (next = q XOR carry-in: `m` = NOT(NOT cin . NOT q + cin . q) if the
  unresolved cin branch ends in a transistor gated by q). An equality chain has no use for
  its own running value inside the bit. The carry would then enter at r18 and at r10
  (`hc_ci`, `rc_ci`), least significant bit at the bottom of each chain.
- Not shown: the cin branch beyond R (B3), the load of `m`, and what `q` and `p3` are
  (stored bit, its master, a match?). That is in x 12470-13000: follow `q` (y 9977-9997),
  `p3` (y 10231-10248) and `m` (y 10364-10381) to the right.

## Ports

The table is `ports.d/mra.txt` line for line (brought into step in run 8, 2026-12-11; the third run's table, which
listed nodes that are internal since the fourth run, is in the history). X,Y is where the drawn wire ends. `rc_ci`
and `hc_ci` are no longer ports: their loads are drawn ("Run 8"); nor is `hsw_ci` (old name), which is `rc_ci` ("Run 9", L). The nineteen
`_q_buf` rows (P, x 13050-13052, "east into the wiring channel") are gone since run 11: that poly is a stub which ends on
field at x ~13062 in every row ("Run 11", R). Run 12 (2026-12-12): `cnt_bus_a` (old name)'s row is `r4_b0_q`'s now and `r7_b0_q` has two
new rows ("Run 12", U); two rails' north ends are added. Run 13 (2026-12-12): three rails' north ends are at the region's
edge or where they leave it, and the feed's port is the trunk's ("Run 13", Y and Z).

| Name | Layer | X,Y | Dir | Note |
|---|---|---|---|---|
| vcc | M | 11690,6973-7025 | - | the chain column's VCC rail x 11893-11941 turns west at y ~7025 as a strap y 6973-7025 (run 13); the strap runs on west onto wl's VCC rail x 11605-11655 (metal right through on y 7000) |
| vcc | M | 12935-12979,7130 | - | wide rail x 12936-12978 leaves north (named vcc: drain of two loads per row) |
| vcc | M | 12890-12978,17100 | - | the VCC trunk: the rail x 12957 widened at its foot to x 12890-12978, where the feed of the rails (y 17042-17086) joins it (run 13); it runs on south through the bottom bus field (seen to y 17340), not drawn beyond y 17100 |
| vcc | M | 10548-10592,11925 | - | cdp4's VCC rail over the six contacts of the diffusion of the two loads (run 8): drawn again here for y 11925-12178 only; the rail is cdp4's `M 10570,11480 y13650` |
| vcc | M | 10548-10592,12178 | - | the same piece, south end |
| vss | M | 11824-11876,6850 | - | the VSS rail x 12064-12116 turns west at y ~6938 as a strap y 6887-6938 and north again at x 11825-11876 (run 13); it runs on north past y 6820 |
| vcc | M | 12412-12462,6850 | - | VCC rail x 12412-12462 leaves north (run 13: drawn to the region's edge; no contact between y 6850 and r0) |
| vss | M | 12696-12744,7140 | - | VSS rail x 12696-12744: eof draws it on north from here (M 12720,6820 y7140) |
| `rc0` | P | 11690,12448-12470 | out | row r10 only: the bit's line runs on west to a contact (11590,12460) on a metal x 11580-11600 |
| `cnt_la_a` (old name) | M | 12276-12294,7265 | out | drawn top end; the metal runs on to the contact (12285,7124) drawn in wl. It is rc0_q_buf (run 9: the arm at the top of row r10) |
| `rst_cnt` | P | 11690,7200-7225 | in | the poly row above row r0 that feeds the reset line at its top contact (12889,7214); west end as drawn |
| `hsw_l3` | M | 12579-12593,7400 | in | L3 of rows r0-r3, where eof's piece hswl3 ends on it (run 10: r0's piece of the cell mra_l123 lies on eof's metal, x 12603-12617, from y 7269 down the step to here) |
| `rc_l3` | M | 11640,12995-13015 | in | west end of the metal along y 13005; eof's piece rcl3 runs on west |
| `ck_g6` | M | 12605-12619,16931 | in | foot of L3 below row r18 (run 10: drawn on its metal); eof's piece l3h lies on it from y 16832 and runs on to the pad (12634,16952) |
| `ck_b` | M | 12517-12531,16931 | in | foot of L1 below row r18 (run 10: drawn on its metal): its diagonal lands on the ck_b metal of trunks (x 12514-12532, y 16900-16996) |
| `r4_b0_q` | P | 13050,9178-9196 | ? | track A east of the vss rail: the line that comes from the west on track B (run 12: it steps up one track under the rail x 12696-12744; cnt_bus_a (old name) is an alias); on east into the wiring channel, where mrach draws it to (13425,9406) |
| `r4_b0_q` | P | 11640,9222-9240 | ? | track B, west end as drawn: wl draws the contact (11655,9228) of its metal mD there |
| `r7_b0_q` | P | 11640,9266-9284 | ? | track C, west end as drawn: wl draws its pad and the contact (11608,9272) of its metal mC there. Not ck_a (run 12) |
| `r7_b0_q` | P | 13050,9222-9240 | ? | track B east of the vss rail: the line that comes from the west on track C (run 12: it steps up one track under the rail); on east into the wiring channel, where mrach draws it to (13425,9447) |
| `rc_ck_s` | P | 11640,9310-9328 | in | bus line D: the row counter's slave clock, from the west |
| `rc_ck_m` | P | 11640,9351-9369 | in | bus line E: the row counter's master clock, from the west |
| `h_eq_r2` | P | 11640,9397-9413 | ? | bus line G, west end as drawn |
| `h_eq_r2` | P | 13050,9373-9391 | ? | bus line F, on east into the wiring channel |
| `hsw3` | P | 13052,7271-7292 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hsw2` | P | 13052,7748-7769 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hsw1` | P | 13052,8225-8246 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hsw0` | P | 13052,8702-8723 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc6` | P | 13052,9440-9461 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc5` | P | 13052,9917-9938 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc4` | P | 13052,10394-10415 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc3` | P | 13052,10957-10978 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc2` | P | 13053,11435-11456 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc1` | P | 13053,11912-11933 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `rc0` | P | 13053,12389-12410 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc7` | P | 13053,13040-13061 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc6` | P | 13053,13518-13539 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc5` | P | 13053,13994-14015 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc4` | P | 13053,14471-14492 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc3` | P | 13053,15014-15035 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc2` | P | 13053,15491-15512 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc1` | P | 13053,15968-15989 | out | the bit's line (NOT _m_n), east into the wiring channel |
| `hc0` | P | 13054,16445-16466 | out | the bit's line (NOT _m_n), east into the wiring channel |

**Vertical lines through the rows, third run** (x measured on the median of the rows with
`tools/mra_runs.py`, body of the row y 10045-10290; ends measured on the die at y 7200-7330
and y 16880-17010). "T" = position in the top 100 px of a row, where the thin lines jog.

| Line | x in the body | T / jog | Top end of the array | Bottom end | Net |
|---|---|---|---|---|---|
| VCC rail | 12412-12462 | straight | continues up | into the VCC bus y 17035 | `vcc` |
| L1 | 12493-12507 | T 12496-12508, out to 12508-12528 at y 9916-9964 | seen at 12512-12520, y 7320; not seen above y 7310 | 12519-12532 at y 16920-16990, turns right along y 17000 | **`ck_b`** (joined to `trunks.txt`) |
| L2 | 12536-12550 | T 12559-12572 | seen at 12562-12571, y 7320; not above | 12563-12575, ends about y 16940 | `cnt_l2_a/b/c`, **no contact in the rows as far as traced**; not identified |
| L3 | 12580-12594 | T 12606-12615 | 12604-12616, continues up past y 7240 | 12607-12618, ends about y 16940 at the contact (12631,16954) | `ck_g6` (rows r11-r18): the clock gate row's g6 output, by the wire `eof` run 74 drew; `trunks.md` took it for a second `ck_a` route |
| rail | 12696-12744 | straight | continues up (12696-12739 at y 7240) | 12700-12742, ends about y 16935 | `vss` (by structure) |
| line | 12767-12782 | jogs to 12761-12790 at y 9950-9990 | not seen | 12773-12792, ends about y 16935 | not traced |
| line | 12810-12821 | from the contact (12847,10006) down | - | - | node A of each row? (per row or through: not established) |
| line | 12852-12868 | from the contact (12857,10087) down | - | - | node B? (same) |
| line | 12896-12908 | straight | 12890-12897 at y 7240 | 12889-12898, down to the contact (12893,16989) | `ck_b` (by the bottom contact; not drawn) |
| wide rail | 12936-12978 | straight | continues up | 12938-12980, continues down | VCC? (contact (12957,10161) per row) |
| `ck_a` rail | 13013-13037 | straight | 13016-13032 at y 7300 | 13018-13032 | `ck_a` (`trunks.txt`; taps (13017,10043) per row not drawn) |

Older table (second run, 1x views):

Vertical metal right of x 12470, seen at 1x at the two ends (views `end_t2.png`,
`end_b2.png`) and by `sel_cut.py`; none of it is traced, x to about 3 px:

| Line | In the rows | Top end (y 7090-7330) | Bottom end (y 16860-17110) |
|---|---|---|---|
| x 12505-12534 | one of the jogging lines | not followed | turns right at y 16986-17005 and runs to a contact at (12893,16989) |
| x 12559-12578 | jogging line | not followed | ends at y 16942 |
| x 12600-12619 | straight line | continues up past y 7090 | contact at (12628,16952) onto poly that runs right to x 12733 |
| x 12690-12750 | wide rail | continues up, widening to the right (x 12690-12800 at y 7090-7140) | ends at y 16940 |
| x 12767-12797 | line | not followed | ends at y 16942 |
| x 12874-12912 | line | contact at (12889,7214) onto the poly line y 7200-7225 | down to the contact at (12893,16989) |
| x 12928-12986 | wide rail | continues up past y 7090 | continues down and meets the horizontal VCC bus (so probably VCC) |
| x 13010-13038 | row line, contact (13017,10043) in every row | contact at (13023,7277), poly y 7265-7285 right to a contact at (13258,7275) | contact at (13023,16989); a line x 13049-13074 leaves downward |
| x 13078-13097, 13117-13136, 13160-13180, 13204-13224, 13248-13267 | wiring channel | continue up past y 7090 (13248-13267 has the contact at (13258,7275)) | 13117-13136, 13160-13180, 13204-13224 continue down past y 17110; the other two have ended |
| x 13292-13315, 13337-13357 | wiring channel | absent at the top | continue down past y 17110 |
| x 13316-13335 | - | a line present only at the top | - |

Three horizontal poly lines cross the whole width above the top row: y 7120-7138 (from the
line A contact leftward), y 7158-7187 and y 7200-7225.

No horizontal line leaves a row at the left edge (x 11700) except the two r10 lines above
and the group-line contacts: the bottom line `m` starts at its pad (x 12003) and the top
lines start inside the chain column.

## Row-to-row differences (measured with `cellcheck.py`)

- Chain cell (x 11725-12210): all 18 instances match the master; the only differences are
  the tab extension (r7-r10, r15-r18) and the row above/below at group edges.
- `mra_col2` (`--bbox 12000,9960:12470,10385`): all 18 instances match in both shots (bad
  blocks 0-2.2 % in `metal`, 1.1-4.5 % in `acid1b`, median correlation 0.95-0.97), including
  the bottom rows of the groups, so the bottom line `m` exists in r3, r6, r10, r14 and r18 too.
  Third run: the difference pictures of r0, r3, r4, r6, r7, r10, r11, r14, r15, r18 were
  looked at as one montage (`cc2_acid1b.png`): the same structure in all; isolated bad blocks
  at the contact (12337,10240), at the bottom edge near x 12365 and along the top edge.
- Left margin (x 11545-11750): nothing is attached to the rows except the group-line
  contacts and, in r10 only, the extended n1 stub.
- Right-hand columns (`--bbox 12200,9880:13010,10400`, first run): identical in all 19 rows;
  bad blocks only along the top edge of r0, r4, r7, r11, r15 and the bottom edge of r3, r6,
  r10, r14, r18 (the routing channels). Not checked: whether the top rows of the groups
  (r0, r4, r7, r11, r15) have a poly line where the others have the `m` line of the row above.

## Ambiguities

- A1: **answered 2026-12-11 (run 9, "Run 9", L)**: neither candidate. The strap runs on from y 9518 by a thin neck
  and through rows r4-r10 to a contact at r10's pad (11980,12875) on `rc_ci`; there is no contact at r4. The text
  below is the record.
  (11978, 9187-9518). The chain poly of r3 cannot go straight down (six poly bus lines
  cross the channel), so it ends in a pad with a metal contact at (11976,9187) and a
  metal strap (x 11967-11989) carries on down to r4, over r4's H1 blob (y 9431-9468) and
  H2 (y 9488-9511), ending at y 9518. For the chain to continue the strap must contact
  r4's H1 blob (x of r4). No contact ring is visible there in either metal shot and no
  pale disc in the stripped shots, whereas the contacts at (11976,9187) and (11762,9927)
  are obvious. Working assumption: none drawn; `rc_ci` is left as an open port.
  Candidates: (a) a contact to r4's H1 blob that does not show (then cin(r3) = x(r4) and
  r0-r6 is one seven-row ripple group); (b) cin(r3) is driven through band-3 of r3 from
  the right-hand columns. (b) is unlikely: the right-hand columns of r3 are identical to
  those of every other row. (a) is the reading to test first, e.g. on a better metal
  shot of (11978,9450).
  Second run (views `a1b.png`, r4 at 4.5x in three shots, and `a1c.png`, the same place in
  the median of all rows at 6x): still no ring in either metal shot and no disc in `acid1b`
  on r4's H1 blob or on H2 under the strap. In r4 alone `acid1b` shows a slightly paler patch
  on the blob under the strap (11972-11990 x 9438-9463); the median of the rows does not.
  What has changed is the argument: A2 shows that in ordinary rows the strap touches nothing
  at its head, so there it can be dead metal; in r3 its head is on the chain poly, so the
  strap is the only possible source of cin(r3) and must end on a driven node. A foot contact
  in r4 therefore exists; H1 blob (x of r4, reading (a)) is the reading that continues the
  chain, H2 (n1 of r4) the alternative. Still not drawn, `rc_ci` stays an open port.
- A2: **answered 2026-12-11 (run 9, "Run 9", L)**: the straps are not separate. The "thin strip (x 11985-11996)
  along the right edge of the INV1 load gate" is beside a thin neck of the same metal (bright body x 11975-11981)
  that joins each strap to the next: one line for r0-r10, with contacts at r3's and r10's pads, and two unconnected
  lines for r11-r14 and r15-r18. The text below is the record.
  The same metal strap exists in every row (from the band-2 stub of row N, y 10160,
  down to H2 of row N+1, y 9995+477), lying exactly over the chain poly, with no contact
  visible at either end. Drawn as isolated metal (`<bit>_md`; `hsw3_mt/r11/r15` where
  only the lower part exists). If it does connect to anything unseen, the candidates are
  the band-2 stub at its head and H1 or H2 at its tail. A thin strip (x 11985-11996,
  y 9990-10100) along the right edge of the INV1 load gate, visible in both stripped
  shots, starts where the strap ends; it was read as part of the load's active area.
  Second run (views `a2.png`, `a2b.png`): there is no contact at the strap's head. The
  contacts at (12014,10213) and (12019,10353) in the same view show a clear ring in both
  metal shots and a disc in `acid1b`; the strap over the stub shows neither. The stub is
  not a contact pad: it is where band-2 turns down and joins, by poly at y 10207-10228,
  the INV2 load gate block (so band-2 = n2). Between the stub's foot (y 10228) and band-3
  (y 10245) `acid1b` is pink (field under metal). The strap therefore stays isolated metal
  with no known function; its lower end (y 10440-10470, over H2 of the next row) was not
  looked at again.
- A3. Group line A (rows r7-r10) has pull-downs but no load anywhere along its metal or
  along the poly to r6. Its net continues on band-3 of r6 into the right-hand columns;
  look there for the load (and for a term that brings in the carry of the lower groups).
  The right-hand columns of r6 are identical to the other rows', so if the load is there
  every row has one on band-3 (then x has two loads in ordinary rows).
  **Resolved 2026-12-11 ("Run 8", H2):** the load is 300 px west of the line, in `bw`'s bus field: a diffusion band
  y 11738-11757 from the diffusion box of the line's contact in row r8 to a depletion load on a VCC diffusion.
- A4. The VSS rail at x 11828 ends at both ends of the array (y 7265, y 16940). It must be
  fed sideways (not found). Named vss because it is the source of all NOR pull-downs.
- A5 (11893-11912, 10258-10305). The load gate of INV2 is tied to n2 at the buried contact
  11882-11912 x 10278-10305; the stem from the gate block down into that contact is not
  resolved (drawn `?P`). The foot of the group-line-B load gate (11815-11870 x
  17066-17086) likewise.
- A6. In `acid1b` the INV1 load gate (x 11945-11984) is two-toned (textured left half,
  smooth right half) although no metal covers it in either metal shot. Read as one poly.

- B1 (12263-12350 x 10056-10101). **Resolved in the third run: a hold device.** Profiles
  down x 12285 and x 12329 (under lines A and B): dull poly y 10058-10064, edge, bright
  (channel) y 10073-10085, edge, dull y 10094-10100. Along y 10081 the bright band runs
  from x 12266 to 12344, between the q box (tan to x 12256) and the lower box (tan from
  x 12352). So it is a poly block over a diffusion strip that joins the two boxes: channel
  17 wide, 82-86 long. The block's lower margin is what the second run drew as the "link"
  at y 10096-10112; the link from the pad (12183,10122) comes up at x 12263-12279 (poly
  continuous down x 12270 from y 10095 to 10134) into the block's lower left corner, so the
  block's gate is on that pad (VSS if B7 holds). The poly along y 10097 ends at x 12344 and
  is followed by 12 px of green (field) before the box: the buried contact B6 does not
  exist. Remaining doubt: B7, and what net `z` is (C2).
- B2 (12262-12410 x 10130-10200). **Resolved in run 5: load 1 is the load of `_q_buf` = NOT `_q_n` (section "Run 5").** Load 1, third-run readings (view `b2z.png`, profiles), then not
  drawn: gate block x 12350-12401, y 10142-10197 (open, orange; a dark line across it at
  y 10162-10170; bright where line B's margin covers its left end, x 12350-12360); VCC box
  with contact (12433,10172) on its right (now drawn, it also feeds load 3); output diffusion
  x 12325-12350, y 10170-10192. The block's upper part continues left as a poly arm over
  field (the "salmon box", x 12338-12360, y 10140-10153) to a tan box with a double outline,
  x 12311-12334, y 10135-10160: read as the load's buried-contact tie. Under line A there is
  more diffusion, x 12270-12308, y 10149-10175 (tan down x 12290), right above the horizontal
  run of the g1 poly; between it and the output diffusion, in the gap between lines A and
  B, the clean shot is dark (not green) at y 10171-10192, so the two are probably one
  region. Down x 12343 the output diffusion is **not** continuous with the lower box of
  line C: the poly arm (dull, over field) lies between. Not found: the pull-down of this
  node and where the node goes. Candidate: an inverter of `g1` (the g1 poly runs along its
  lower edge), which would give a restored copy of `q`; with B4 this is the place to look
  for the driver of `m` or of `z`.
- B3 (12111-12140 x 10271-10310). **Resolved in run 5: a buried contact onto the g1 poly (section "Run 5").** Earlier text: the bottom part of R (old name `_rb`, below the cin gate) has a
  small tab at 12111-12132 x 10271-10282 towards the poly tab of the g1 pad (12127-12155 x
  10285-10308, dark-red blob in `acid1b`, orange in `acid`). Either R's bottom is a dead end
  (then the cin transistor does nothing), or it continues under that tab (a transistor gated
  by g1) or straight down into the VSS bottom band (then `m` is pulled low by cin alone).
  Drawn as a dead end with the tab as plain poly. A 7.5x view (`b3.png`) did not resolve it:
  a pale strip 12121-12127 x 10282-10307 lies between the rail-edge ghost and the poly tab,
  and below it (y 10309-10324) is field, so a straight run down into the VSS band is unlikely.
- B4 (12140-12250 x 10153-10215). **Resolved in run 5: the band is diffusion, drawn firm (section "Run 5").** Third run, by profiles: the g1 device exists and is wider
  than drawn before. Down x 12213 the clean shot is mauve (open diffusion) at y 10155-10175
  and again at y 10209-10230, with the g1 poly between; along y 10197 the g1 poly is bright
  (over a channel) under M1, x 12224-12248, and there is tan under M1 above it (y 10160,
  y 10182). Drawn now as diffusion x 12198-12250 through under the poly: W/L 52/17, down to
  the VSS strip. Still `?D`: the band along the top from there to R. Along y 10160 it is tan
  at x 12084-12136 and mauve at x 12196-12212, but olive-tan (174/169/112: neither the pink of
  field nor clean tan) at x 12140-12184 although the g1 metal covers part of that. If the
  band is open there, R's top part is a dead end and `m` has no pull-down through g1.
- B5 (12306-12327 x 10277-10332). The tie of the load-2 gate to the output: drawn `?B` at the
  left end of the block over the strip; what is visible is a dark-outlined blob at the
  block's upper left corner (12312-12327 x 10277-10297) next to a green (field) spot. The
  gate is on the output side either way.
- B6 (12346-12362 x 10094-10114). Withdrawn in the third run: there is no buried contact
  from the poly into the lower box (see B1).
- B7 (now decides the gate of the hold device). That the pad at (12183,10122) is on the VSS land: metal is visible between the land's
  bottom edge and the contact in both metal shots, and `acid1b` is pink (under metal) between
  them, whereas above the neighbouring g1 pad it is green; the g1 pad's metal goes down
  instead. The contact rings themselves hide the join. If this is wrong, line C and the two
  boxes are some other net and B1 changes.
- B8. The loop of dark line 7-9 px wide round the g1 pad (12137-12205 x 10165-10324) is read
  as the inner edge of the VSS diffusion ring (its bottom and right sides certainly are);
  along the left side (x 12137-12145) it runs next to R's right edge. Inside it: field, the
  g1 poly pad, riser and tab.

- C1 (12676-12690 x 10152-10190). The diffusion right of the `ck_a` gate (under the strap
  bar) and the diffusion column under the rail are drawn as one region. Between them, in
  the 28 px gap between the bar (ends x 12668) and the rail (from x 12696), the clean shot
  has a dark line 7 px wide (x 12680-12687) with one pale-green sample at x 12678; above,
  beside the pad (y 10105-10150), the same gap is plainly green (field). Tan resumes at
  x 12690 only for y 10154-10186 (down x 12693), exactly the height of the left-hand region,
  and the bottom edge line runs on to x 12699. The gap between L2 and L3 over `na` has the
  same signature. If they were two regions 10 px apart, the left one would be an island
  (the "box" 12651-12687 x 10200-10217 under it is open field: olive in the clean shot,
  R/G 1.01 in chip-2 `acid`). Consequence of the reading: `ck_a` pulls `na` to VSS. The
  functionally tempting alternative (a dynamic node under the bar feeding a gate) has no
  support in the photos.
- C2 (12750-12766 x 9955-9970). The strip of net `z` ends at x 12750; then 12 px of dark and
  from x 12766 the poly of `q` (its jog up), dull along y 9963 and down x 12772, i.e. over
  field. No box, no overlap: not joined as far as measured. That leaves `z` with only the
  hold device on it, which cannot be the whole story: look for a branch of the strip
  (350 px long, y 9957-9969, between the `n1` and `q` lines) or of the two boxes.
- C3. The gate `gb` (x 12730-12747) has a free-looking top end at y 10048 and a foot at
  y 10185-10207 (rounded outline 12718-12750) that was not resolved.
- C4 (12610-12690 x 10030-10100). The poly driven by `nb` runs up beside the rail's column
  (x 12688-12716, VSS) with a region on its left (x 12610-12650, y 10052-10100, outlined in
  the metal shot, R/G like field in chip-2 `acid`) that may or may not be diffusion joined
  to `na`. If it is, `nb` pulls `na` low and `na = NOR(ck_a, NOT m)`. Not drawn.
- C5. L1 and L3 carry the clocks by the routes of `trunks.md`; only L1's join is drawn. The
  line x 12896-12908 is taken as `ck_b` from the second run's 1x view of its bottom end.

## Third column `mra_col3`, x 12470-12770 (third run)

Colour key that made this column readable (clean shot, median of the rows, measured with
`tools/mra_prof.py --raw`): under metal, **poly over a channel is bright orange-salmon
(about 240/170/120), poly over field a duller salmon (217/163/116)**, diffusion tan
(200/180/132), field pink (202/122/131); under the middle of the VCC rail field is grey. A
diffusion edge under poly is a dark line across it. A load therefore shows, down its length,
as dull / edge / bright / edge / dull. In the 25-35 px gaps between metal lines the clean shot
shows a bright green strip over field (140/170/85 for 12 px) but a dark bar over diffusion
or poly (often with one pale-green sample at its edge); chip-2 `acid` shows only the ghosts
of the two metal edges there and cannot tell.

| Piece | Where (master row) | How sure |
|---|---|---|
| L1 = `ck_b` | metal x 12493-12507 in the body; contact (12493,10041) on poly pad 12480-12510 x 10028-10058 | joined to the `ck_b` metal of `trunks.txt` below r18 |
| `ck_b` pass gate | poly band y 10036-10057, x 12505-12612 (ends rounded); bright at x 12547-12610 over a diffusion: `u` above (y 10012-10036), `na` below (y 10057-10088) | measured |
| L3 (read as a second `ck_a` route until 2026-11-29) | metal x 12580-12594; contact (12592,10113) on pad 12578-12619 x 10093-10131 | `ck_g6`: joined at the bottom end by `eof` run 74's wire (Corrections, 2026-11-30) |
| `ck_a` pull-down of `na` | gate x 12578-12600, y 10125-10203 between `na` (x 12535-12577) and the diffusion under the strap bar (x 12613-12682, y 10152-10190), which runs on under the rail to its contact (12714,10237) | the join to the rail's diffusion is C1 below |
| load 3 -> `na` | VCC box 12405-12475 x 10150-10198, contact (12433,10172); strip y 10163-10190; block 12481-12529 x 10148-10206; tie box 12509-12541 x 10118-10147 | profile down x 12502; tie stem `?P` |
| load 4 -> `nb` | VCC box of `mra_col2` (12433,10305); strip y 10303-10330; block 12496-12548 x 10286-10332 (drawn from x 12474 until run 14, 2026-12-23: the gap x 12466-12488 holds the strip and no poly); `nb` = D 12552-12622 x 10300-10347; buried contact 12577-12599 x 10267-10299 to the pad 12575-12651 x 10252-10290 | profile down x 12502; arm of the block to the pad `?P` |
| strap `nb` | contact (12629,10271); metal x 12624-12641 up to a bar x 12622-12668, y 10159-10188; up to contact (12655,10124) on pad 12638-12676 x 10105-10146; poly up x 12653-12680, y 10030-10108 (open, orange) | measured: the bar stops 28 px short of the rail |
| `m` gate | `m` (y 10364-10381) ends by turning up, x 12626-12649, y 10300-10381, between `nb` and an open (mauve) diffusion x 12650-12690 that runs under the rail to contact (12713,10340) | poly continuous along y 10372 from x 12599 to 12645 |
| rail | x 12696-12744, named `vss`; diffusion column under it x 12688-12727, y 10048-10262 | VSS by structure (source of both pull-downs) |
| gate `gb` | vertical poly x 12730-12747, y 10050-10194; dull y 10052-10108, bright (channel) y 10120-10180 between the rail's column and `d2` (x 12752-12770) | measured; its source is not found (C3) |
| `p3` | y 10231-10246 to x 12689, down x 12670-12689 to y 10296, right under the rail y 10277-10296 | orange in chip-2 `acid`; continues right |
| `q` | y 9977-9997 to x 12784, up at x 12762-12784, right along y 9957-9974 (seen to x 13045) | continues right into the wiring channel |
| `n1` | y 9924-9945, up at x 12700-12720, right along y 9905-9922 (seen to x 13045) | continues right |
| strip of net `z` | diffusion y 9957-9969 from the upper box of line C to x 12750 | ends there: 12 px of dark, then q's poly from x 12766 lying over field (dull); no join measured (C2) |

Row-to-row check (`cellcheck.py mra_col3`, both shots, pictures of r0, r3, r4, r6, r7, r10,
r11, r14, r15, r18 looked at as montages `cc3_acid1b.png`, `cc3_metal.png`): all 18
instances match (bad blocks 0.5-5.7 %, median correlation 0.94-0.97). Differences: the top
edge of r0, r4, r7, r11, r15 (no row above), grain on the wide rails, the rail contact at
(12725-12745,10225) in several rows (pits), and in r18 the clean shot only along the `p3`
line at x 12556-12646 (not in the metal shot; taken as residue, not looked at closer).

## Fourth column `mra_col4`, x 12750-13045 (fourth run)

Read from the median of the 19 rows (`--comp mrarow`) with the false-colour class map
(`tools/classmap.py`, also `view.py --layers class`) and colour profiles
(`tools/larr_px.py`); every junction below that decides connectivity was measured.

One row as extracted (names `<bit>_<node>`; `a` is what the third run called `u` and `gb`,
`p3` is also its `d2`):

```
nb  = NOT m
na  = NOR(ck_a, nb)                  load 27/48; pull-downs 40/22 (ck_a, line L3) and 48/27 (nb)
a  <-> na   while ck_b               pass gate 63/21
a  <-> b    while ck_b               pass gate, L-shaped, about 120/21
p3  = NOT a                          pull-down 62/17 (the third run's gb gate), load 37/40
n1  = NOT p3                         chain column: 109/22, load 85/39; leaves right, to the wiring channel
d   = NOT p3                         pull-down about 106/21 + 20/14 (gate wraps the end of a vss band), load 40/32
q  <-> d    while ck_a               pass gate, L-shaped, about 107/21
d  <-> a    through 19/82, gate b    long device under the large poly of node b
q  <-> z    through 16/82, gate vss  (mra_col2's hold device)
```

So during `ck_b` (with `ck_a` low) `a` takes `NOT nb = m`; `p3`, `d` and `n1` follow at once
(static); during `ck_a` `q` takes `d = a`. `a` is a latch, `q` a clocked node: a
master-slave bit with `m` as its next value. `n1` is a buffered copy of the **master**
(`a`), and it is `n1`, not `q`, that leaves the row to the right.

The feedback device `d <-> a` (W 19, L 80, the same shape as the hold device on `q`): its
gate is the big poly on node `b`, and `b` is `a` passed through a second `ck_b` gate. If
the device is a depletion one, `a` is simply held from `d` whenever `ck_b` is low and `b`
does not matter. If it is an enhancement one, `b` remembers `a` while `ck_b` is low and
turns the feedback on only for a stored 1 (restoring the high level, which a pass gate
cannot deliver in full), a stored 0 being held by the capacitance alone. The photographs
cannot tell these apart (AMB-002). Either way: a latch, transparent during `ck_b`. Tagged
`kind=hold` in the trace.

| Piece | Where (master row) | How sure |
|---|---|---|
| `nb` pull-down of `na` (C4) | diffusion strip y 10070-10084 from `na` (x 12602), flaring to y 10052-10100 at x 12637; `nb` poly x 12653-12680; far side x 12680-12690 joins the column under the vss rail | **plain in the chip-2 metal shot**, where no metal lies above (view `c4b.png`) |
| `a`: band, box, finger | band y 10012-10027 (the third run's `u`) on to the contact box 12825-12875 x 9988-10034, contact (12847,10006); round the gate to the left strip x 12797-12813; finger 12764-12800 x 10049-10065 | band to box: the gap x 12790-12826 is reddish dark in the clean shot, not the olive of field |
| `a` to the `p3` pull-down gate | the vertical poly x 12730-12747 (third run's `gb`) has a free top end at y 10049; the finger of `a` reaches x 12766 beside it | `?`: the 14 px between are in the gap between two metal lines; reddish dark there at y 10058, green (field) at y 10040 and y 10196. Read as poly end + buried contact. Nothing else can drive that gate |
| `ck_b` gate `a <-> b` | bar y 10033-10052, x 12813-12886; leg x 12813-12835 to y 10114; pad 12882-12916 x 10022-10050, contact (12896,10035) to the line x 12896-12908 | bright (channel) in the clean shot; the line ends on the contact (12892,16991) of the `ck_b` route in `trunks.txt` |
| `b` | box 12838-12880 x 10055-10108, contact (12857,10087); metal x 12852-12868 down to contact (12858,10292) on the large poly | contact discs seen in both metal shots and the clean shot |
| strap of `a` | pad on the box; over the gate (y 10030-10048, x 12808-12866); down x 12806-12822; pad with contact (12840,10340) on the box 12828-12870 x 10320-10364 | the join of the column to the bottom pad is not resolved by eye (a topography line runs between); taken because the column ends there and the pad has no other feed |
| large poly of `b` | body y 10285-10315 from x 12797 to 12965 (right of x 12900 only y 10297-10315); left leg x 12797-12812 to y 10355 (over field, under the strap of `a`; purpose unknown); over the device x 12882-12964, y 10297-10353 | profile: dull / edge / bright y 10320-10336 / edge / dull |
| feedback device | diffusion y 10319-10338 from the box of `a` under the poly to the strip under the `ck_a` rail | measured across the gap x 12992-13010: reddish dark at y 10328, green at y 10300 |
| `q` end | poly y 9957-9974 to x 12915, heavy box 12893-12928 x 9976-10003 with the tab of the outer diffusion in it | profile down x 12904: poly to y 9972, edge, dull tan y 9986-9996 (as inside the known buried contact at (12588,10280)), edge, field |
| `ck_a` gate `d <-> q` | square 12927-12998 x 10004-10107; bar y 10030-10050; leg x 12947-12968 to y 10118; pad with contact (13017,10043) on the `ck_a` rail | bright in the clean shot; below y 10108 the clean shot is pink (field) for 20 px, so the gate's diffusions are **not** joined to the vcc diffusion under them (they look joined by eye) |
| `d` | inner diffusion of the gate; across the gap to the strip x 13010-13036, y 10074-10338 under the `ck_a` rail; the "boot" under the wide rail y 10256-10282; diagonal to the band y 10248-10270 below the `p3` gate | gap at y 10090 reddish dark; boot-to-strip at y 10268 is hidden by the heavy outline of the load's tie (`?D`) |
| `d` load | gate band y 10222-10254 under the wide rail (bright x 12945-12975), from vcc (contact (12957,10161)) down to the boot; right end in a heavy double outline on `d` | tie `?B`: inferred |
| `p3` node and load | diffusion 12752-12870 x 10131-10168 (narrow, y 10131-10150, left of x 12815); poly strip x 12834-12849 ends in it (nested arcs: buried contact); block 12872-12912 x 10110-10196 is the load gate (bright y 10136-10164), joined to the strip by the bar y 10175-10196 | profiles along y 10150 and down x 12899 |
| `p3` gate of `d` | band y 10225-10247 (bright x 12752-12830) between a vss band above (y 10205-10224, from the rail column) and `d` below; right end = the strip; left leg x 12742-12757 down into the `p3` line y 10277-10296 | the leg: poly-like at x 12753 only for y 10226-10244, odd colour at x 12746; the channel under it is `?D` |
| `z` | diffusion y 9932-9948 from x 12752 to a buried contact 12960-12992 x 9950-9980 on a poly that leaves right at y 9955-9977 | band is pale (not orange) in chip-2 `acid`; the jog from the strip of `mra_col3` (y 9957-9969) is `?D`, not looked at closely |
| `n1` | poly y 9903-9923 to x 13005, jog down to y 9924-9945, leaves right | orange in chip-2 `acid` |
| wide rail x 12936-12978 | named `vcc`: drain of both loads | ends not looked at again (second run: meets the VCC bus at the bottom) |

Row-to-row check (`cellcheck.py mra_col4 --bbox 12750,9895:13045,10385`, both shots): all
18 instances match (bad blocks 0-4.4 %, median correlation 0.95-0.97).

Corrections to the earlier runs:
- `q` is the slave node of the bit, not a line from outside. The poly the third run followed
  "to x 13045" along y 9957-9974 is two pieces: `q` ends at x 12915, and the piece from
  x 12962 on is net `z`'s.
- `u`, `gb` and node A are one net (`a`); `d2` is `p3`. `p3` does not "arrive from the
  right": it is made here.
- C4 resolved (`nb` pulls `na` low). C3 resolved (the `gb` gate is on `a`). C2: the strip
  of `z` does not end at x 12750, it jogs up and runs on right.

Reading aids found in this run:
- Tan (diffusion), pink (field) and salmon (poly) under where metal was cannot be told
  apart reliably by eye in the clean shot; twice the eye joined two diffusions that a
  profile showed to be 20 px of field apart. Use the class map, then a profile.
- In the class map, black over a large open area is not an edge: open field is a dark
  olive (about 88/98/57, green >= red) that falls under the "dark" threshold. In a gap
  between two metal lines compare red with green: reddish dark = diffusion or poly, olive
  or green = field.
- **Where no metal lies above, the chip-2 metal shot shows diffusion directly** (pinkish
  tan against yellow-green field, poly orange): the clearest view of an open device.

## Clock lines and routing channels (fourth run)

**The three counters do not share their clocks.** The thin lines L1, L2, L3, the line
x 12775 and the rail x 13025 were drawn by the earlier runs as lines through all 19 rows;
they are cut and re-arranged in the routing channels y 9182-9435 (between r3 and r4) and
y 12869-13035 (between r10 and r11). Extracted, per group:

| | rows r0-r3 (4 bits) | rows r4-r10 (7 bits) | rows r11-r18 (8 bits) |
|---|---|---|---|
| master gate `na -> a` (L1) | `ck_b` | **`rc_ck_m`**: bus line E, from the west | `ck_b` |
| slave gate `d -> q` (rail x 13025) | `ck_a` | **`rc_ck_s`**: bus line D, from the west | `ck_a` |
| second pull-down of `na` (L3) | `hsw_l3`: leaves north past y 7130 | `rc_l3`: from the west on a metal line along y 13005 (contact (11765,13005), poly, contact (12567,13005)) | `ck_g6`: from the contact pad (12634,16952), by the poly column `eof` run 74 drew from the clock gate row's g6 (trunks' notes took the poly for a second `ck_a` route, seen at 0.9x only) |
| gate `a <-> b` (line x 12902) | `rst_cnt` | `rst_cnt` | `rst_cnt` |

So the 8-bit counter (believed horizontal) and the 4-bit counter step on every clock
cycle, and the 7-bit counter (believed character rows) steps only when the logic to the
west pulses its two clock lines. `rst_cnt` is not `ck_b` as the third run believed: the
line x 12902 ends free 55 px above trunks' `ck_b` contact at the bottom and is fed at the
top, from a contact at (12889,7214) on a poly line that crosses the array along
y 7200-7225 from the west. What it is has to be found there; if it is simply a supply or a
clock, node `b` is the bootstrapped gate of the feedback device (see above).

How the lines run (metal unless noted; views `gapA_m.png`, `gapA_b.png`, `gaps_m.png`,
`gaps2.png`, `l3ends.png`, `rail_gap.png`):

(2026-12-12, run 10: where L1, L2 and L3 lie in the rows, the channels and at the array's ends is measured in
"Run 10", Q, and drawn so; the y values and "L2 position" below are the fourth run's, to about 20 px. The
connections stated here stand.)

- `ck_b` comes in at the bottom (trunks), is L1 of r18-r11, steps right at y 12907-12927
  onto the L2 position, runs through r10-r4 there without a tap, steps left at
  y 9242-9258 and is L1 of r3-r0 (top end free at y 7275).
- L1 of r4-r10: from a contact at (12521,9360) on bus line E to a free end at y 12885.
- L2 elsewhere is unused, three pieces with no contact: r0-r3 (y 7275-9196), r11-r14
  (y 13037-14970), r15-r18 (y 15012-16940).
- L3: r0-r3 continues north; r4-r10 has a free top end at y 9440 (over the `n1` line of r4,
  no contact) and at the bottom widens into a foot that turns west onto the contact
  (12567,13005) (`l3foot.png`, 6.5x, all four shots; first read as L2's contact, which
  left this piece without a feed: AMB-008, resolved); r11-r18 starts at y 13040 and ends on
  the contact (12631,16954).
- **What L3 is for.** `na = NOR(L3, nb)`, and `a` takes `na` on the master clock, so while
  L3 is high every bit of its group presents 0 to its master. One L3 per counter, each fed
  from a different place. I first read that as each counter's synchronous clear. **For the
  8-bit counter it is not: its L3 is `ck_a`** (verified: the poly x 12733-12757 was
  followed in the clean shot from the route at (12631,16954) south to clock.txt's `ck_a`
  bus line at (12740,18471)). There L3 is a clock phase: `na` is forced low during `ck_a`
  and is `NOT nb` otherwise, i.e. `na` is valid only outside `ck_a`, when the master
  (clocked by `ck_b`) samples it. So the horizontal counter's clear is elsewhere (in the
  untraced part of node `m`'s network, or in `m`'s inputs). What the L3 lines of the row
  counter (metal from the west along y 13005) and of the 4-bit counter (leaves north) carry
  is not known; they may be that counter's slave phase too, or a real clear.
- Rail x 13013-13037: south piece from trunks up to a contact at (13021,12939); middle
  piece y 9326-12887 from a contact at (13021,9340) on bus line D; north piece y 7268-9290
  from a contact at (13021,9276) on bus line C. The earlier note of a contact at
  (13023,7277) onto the `n1` line of r0 is wrong: the rail just ends over that poly.
- `ck_a` to the north piece: from the south piece's top contact a **diffusion** strip
  (y 12932-12948, pale with a heavy outline, contact boxes at both ends) runs west to a
  contact at (12784,12940) on the line x 12775; that line runs north past r10-r4 with no
  tap to a contact at (12784,9275) on bus line C. ~~Line C also runs on west across the
  whole array.~~ (Wrong, corrected 2026-12-12, run 12: the poly on C's track west of the vss rail x 12696-12744 ends
  under that rail, on a leg up to B's track, and does not reach this contact's pad: "Run 12", U. C east of the
  rail is a strap from this contact to (13021,9276) and nothing else.)
- The other pieces of the line x 12775: r0-r3 from a free top end to a contact at
  (12783,9178) on bus line A; r11-r14 and r15-r18 pieces, ends not looked at closely (`?M`).
  (Corrected: the two lower pieces float, run 7; there is no contact at (12783,9178), 2026-12-12, run 12, "Run 12", V.)

Bus lines of the channel y 9182-9435, all poly, straight, followed from x 11640 to their
east ends in the clean shot (`bus_w.png`). **Corrected 2026-12-12 (run 12): they are not all straight.** Under the
vss rail x 12696-12744 the line from the west on B's track steps up to A's, and the line from the west on C's track
steps up to B's ("Run 12", U); the table's rows A, B and C are rewritten for that:

| Line | y | West | East |
|---|---|---|---|
| A | 9178-9196 | starts under the vss rail at x 12693, on the leg x 12693-12710 up from B's track: it is the line of B's track west (`r4_b0_q`) | wiring channel, leaves at (13420,9405) |
| B | 9222-9240 | `wl`'s contact (11655,9228); ends under the vss rail at x 12710 on the leg up to A's track (`r4_b0_q`) | from the leg x 12733-12750 up from C's track: the line of C's track west (`r7_b0_q`); wiring channel, leaves at (13420,9447) |
| C | 9266-9284 | runs on west of x 11640 to `wl`'s contact (11608,9272); ends under the vss rail's east edge at x 12750 on the leg up to B's track (`r7_b0_q`) | a strap of its own from x 12767: contacts (12784,9275) and (13021,9276): `ck_a` |
| D | 9310-9328 | contact at about (11656,9317) | contact (13021,9340): `rc_ck_s` |
| E | 9351-9369 | runs on west of x 11640 | contact (12521,9360): `rc_ck_m` |
| G/F | 9397-9413, stepping up at x 12650-12670 to 9373-9391 | (contact near x 11656?) | wiring channel, leaves at (13420,9707): the R2 match line `h_eq_r2` |

In the channel y 12869-13035: the carry-in of r10 (`rc_ci`, y 12905-12920, from the
west), the poly line to L3's contact (y 12996-13014), and the diffusion strip above.

## Right-hand part, x 12770-13040: third-run readings (superseded by the section above)

From `c_top.png` (3.2x), `q4.png`, `t3.png`, `t4.png` and metal runs; master row.

- Vertical metal: line x 12767-12782 (jogs), **x 12810-12821**, **x 12852-12868**,
  **x 12896-12908** (believed `ck_b`: at the bottom it ends on the contact (12893,16989) of the
  `ck_b` route), wide rail x 12936-12978 (believed VCC), `ck_a` rail x 13013-13037.
- Node A: diffusion 12822-12877 x 9991-10032 with contact (12847,10006); its metal goes left
  and down as the line x 12810-12821. A also wraps down the left side (x 12790-12811) of
- a Γ-shaped gate: bar y 10033-10052 from x 12813 to 12882, leg x 12813-12835 down to y 10112,
  round the top and left of node B: diffusion box 12835-12888 x 10055-10110, contact
  (12857,10087), metal down as the line x 12852-12868. The gate's bar ends on a poly pad
  12883-12916 x 10022-10047 with contact (12896,10035) to the line x 12896-12908. **A pass
  transistor of W about 115 between A and B, clocked by that line (`ck_b`).**
- The band of `u` (y 10012-10026) runs right under the rail to x 12790 and appears to turn
  down into A's left part (so u = A); not measured.
- A second Γ gate under the wide rail: leg x 12947-12969, y 10027-10110, bar y 10027-10050
  to the pad of the `ck_a` rail's contact (13017,10043). Diffusion left of and above it
  (x 12927-12947, y 9990-10110), and right of the leg (x 12969-12990, y 10052-10104).
  **A pass transistor clocked by `ck_a`.**
- A large poly, salmon: x 12875-12912, y 10117-10200 with a bar y 10172-10200 from x 12803;
  the orange stripe x 12838-12847, y 10172-10245 is poly seen in the gap between the two
  metal lines. Diffusion with the rail contact (12957,10161) at x 12927-12990, y 10117-10200.
- A poly line y 10224-10248 ends rounded at x 12862 (the continuation of `p3`?); poly under
  the wide rail y 10222-10250 (x 12928-12990); contacts (12858,10292), (12840,10340).

## Review

The package had no review before run 5 (runs 1-4 were traced on 2026-11-15, before the workflow asked for one); the
rounds below cover run 5's piece only, the items of `mra_col2` drawn or changed in it.

**Round 1, full review of piece `nx`** (2026-11-30 14:54 +0100; a fresh reviewer agent on Fable 5.2; trace at commit
07d27575; images in `cache/scratch/mra/review-1/`). Told to suspect: B3's box read with the clean shot inverted; the
tie box of load 1 and whether the arm enters it; the diffusion's continuity through three gaps between metals and
under the g1 metal's elbow; a contact of M1, line A or line B on the node; a second channel along the g1 poly's
diagonal; a copy that differs. It checked, at 4x and more in two to four shots, by profiles on row r5, on two other
rows (rc6, hc0), on the median and at `ur`'s `sl0`, with point samples at 15 places on all 28 copies and a mosaic of
six copies of B3's box: the top band (plain between two edge lines in the rail gap; tan under the elbow with pink
field below y 10170), the node's continuity from M1 to line B (at `sl0`, rows y 10160 and 10168 plain with no line
across), load 1 (strip edges across the block at y 10167 and 10197, gate x 12356-12402; the box is not a metal
contact), the g1 poly (one channel, field south of it from x 12265, no stub), B3's buried contact (accepted: interior
in R's colour class 166/130/76 and not poly's 156/115/53, the 10 px line in line with the tab's north edge and R's
south edge under the rail, field at y 10308-10318, the reference contact's bar / line / bar picture), no contact of
M1, line A, line B or the g1 metal on the node.

- Finding 1, **changes a connection**: an undrawn diffusion joins the far side of the hold device (old name `_z`) to
  `_q_buf`: a tongue of line C's lower box, about 12296-12352 x 10113-10131, west under line B, and a neck, about
  12292-12307 x 10131-10150, from the tongue down the west side of the tie box into X, seen at `sl0`. **Confirmed**
  (my own profiles: `px.py row 10122 12284 12362 3 all --comp mrarow`, `px.py col 12330 10096 10140 3`, `px.py col 3492
  10670 10742 3 all` against the edge at x 3473, `px.py col 12299` and `12302 10100 10176 3` on the median; the
  reviewer's `sl0_neck.png`). Fixed: `D 12296,10114:12355,10130`, `D 12293,10126:12305,10156`, both `_z` labels of
  the cell moved onto `_q_buf`. `tools/t.sh mra sameconn.py 07d27575`: CONNECTIONS DIFFER (57 differences: the 19
  `_z` names gone, each hold device now `_q <-> _q_buf`), as intended; with `ur`, 28 nets fewer (2,468).
- Geometry only: at `sl0` a sliver of field (y 10184-10190 at x 12290) lies between X and the g1 poly's diagonal, so
  the comment "bounded south by the g1 poly" was not exact; the comment is corrected, the drawn step stands. The g1
  pull-down runs to about x 12262 (E4, as written).
- Not checked by the reviewer: the neck at the 27 copies under line A (it cannot be read there: E7); whether the
  arm's poly physically enters the tie box; line A's metal, dark for 45 px at y 10102-10148 (existing geometry: R8's
  line; noted for that item); `cellcheck.py` (run by the tracer: section "Run 5").

Round 1: one finding, fixed.

**Round 2, fix check** (2026-11-30; a fresh reviewer agent on Fable 5.2; the changes since 07d27575, trace at commit
5cedeccc; images in `cache/scratch/mra/review-2/`). Told to look hardest at: whether the tongue is diffusion all the
way and the neck exists and joins both ends, at `sl0` and elsewhere; a poly crossing or a metal's contact on either;
what they touch that the drawing does not join; whether the strip and poly that carried the old label are still on
the net. It found: the box's west edge line (x 12351, y 10066-10112) opens only at y 10116-10126; both metal shots
plain there and in the gap A/B at all 28 copies, the clean shot tan under line B at all 28; at `sl0` the neck is a
plain channel between its own edge lines (x 3484 and 3499) with no line across it in either metal shot or chip 2's
stripped shot (133-146; real edges 45-60), a field stripe between its west edge and the link poly, and it is not
poly (chip 1 green/red 0.78 against 0.55-0.70); at the master, rc3, hc4, hc1 and sl1 the clean shot shows a
continuous tan channel (the metal shots cannot resolve it under line A's edge line); no crossing and no contact
(line B keeps its width; its bright stretch over the tongue is trap 36's pattern); field between the tongue and the
hold device's poly block; both `sameconn.py` runs show only `_z` -> `_q_buf`, 19 and 28 times, transistor counts
unchanged. The comment's sliver at `sl0` is there (y 10750-10756 at x 3483). One remark, geometry only and nothing
new: the east strip's join to line C's upper box still rests on the fourth run's `?D 12744,9932:12758,9969` (the
jog), which the reviewer reads as real at the master (clean shot tan x 12742-12751, y 9934-9962, no edge line); it
stays `?D` (Not done, 1), so "`_q_buf` leaves the row east" is marked by it.

Round 2: no findings.

**Round 3, full review of run 6's batch of five re-reads** (2026-12-01 16:35 to 16:55 +0100; a fresh reviewer agent on Fable
5.2; trace at commit b5b5792f; images in `cache/scratch/mra/review-3/`, 24 used). Pieces: `tieci`, `tie3`, `arm4`,
`mgate`, `zjog`. Told to suspect, per piece: the plate's join to the trunk under the VCC rail's edge line and
whether the stem is truly absent; the band between load 3's box and its plate (field, or the neck) and whether the
box is a buried contact on na; whether load 4's arm is poly, crosses the gap and reaches the box under L3; whether
`mgate`'s moved box joins tab and finger and whether the thin metal over it has a contact; whether the jog is one
diffusion, not poly, with no poly across it; and for all, whether the readings hold on single rows and on `ur`'s
nine copies. It checked by profiles through every junction on all 28 copies, by mosaics and views at 4x and more:
`tieci` (plate rows salmon from x 11880 in all 28 copies with no line at 1 px, the field row y 10270 pink, the stem
absent on single rows, the foot's band of poly hue, the g1 trunk separate); `tie3` (chip 2's line / stripe / line
the same in 28 copies and never field-bright, the stripe only as wide as the bar also at `sl0` where no metal lies
over it, the bar has no other exit, na's edge line open on y 10128-10140 in all copies, no contact of L1 or L2);
`arm4` (at `sl0` the poly unbroken from the plate's upper part across the gap in both metal shots, the band into
the box mirrors the pad's side, field above and below, no hole under L3); `mgate` (the tab one salmon with the gate
column, orange in chip 2 in 28 copies, no hole at the box's centre against the line's certain contact (12784,9275),
the metal does not widen, the finger opens A's edge line); `zjog` (tan with no line across y 9935-9965, the upper
strip plain and not poly, both its edges crossing the gap with no vertical line in 28 copies, field between it and
the n1 corner and the q column). Both `sameconn.py` runs against 3501874a: connections identical.

- Finding 1, geometry only (a comment): `tie3`'s "no green" between bar and plate is wrong on single rows: a
  greenish strip, green over red by 12-36, at x 12518-12530, y 10136-10142; load 1's firm tie has the same.
  **Confirmed** (`px.py col 12524 10130 10150 2 acid1b --r 0` and at dy +1995: green over red by 5-25; load 1,
  `px.py row 10150 12324 12334 1 acid1b --r 0`: by 17-29). The comment in the trace and "Run 6" corrected; the
  comparison with load 1 stands.
- Finding 2, geometry only (a comment): `arm4`'s line at x 12574-12576 is not "L3's own edge line" alone: at `sl0`,
  with no L2 or L3, both minima remain; it is the box's band. **Confirmed** (`px.py row 10845 3749 3775 1
  metal,metal1 --r 0`: minima at x 3762-3763 and 3769-3770). Comment and "Run 6" corrected.
- Finding 3, geometry only (not in the diff, same nets): na's diffusion `D 12535,10108:12564,10192` is 6-8 px wide
  of na's west edge (x 12541-12544) at y 10108-10127 and 10142-10162. **Confirmed** (`px.py row 10115` and `row
  10152 12526 12552 2 acid1b,metal1 --comp mrarow`: a dark line at x 12542-12544, tan from x 12546; pinkish, not
  tan, west of it). Fixed: that rectangle and `D 12535,10152:12684,10192` begin at x 12543, with `D
  12535,10163:12546,10190` for the join to load 3's strip. The reviewer's remark that the jog overlaps the upper
  strip by only 2 px: left (the column's east edge is x 12753; the two extract as one).
- Proof for the geometry-only fixes: `tools/t.sh mra sameconn.py b5b5792f`: `connections identical`;
  `.venv/bin/python tools/sameconn.py b5b5792f`: `connections identical` (and the same two against 3501874a).
- Not checked by the reviewer: poly through the dark bands themselves (`tie3`, `arm4`, `mgate`, `tieci`'s foot: no
  shot shows it; each rests on the band's width and hue, a control and no other exit: F1-F3); no overlay per copy
  (numeric profiles on all 28 instead); chip 2's stripped shot under the VCC rail on single rows (fringed); the
  earlier firm pieces (plate to band-2, finger to A).

Round 3: no findings that change a connection.

### Run 7 (2026-12-10): round 4, a full review of the batch

Commit before the round: 1799079d. One fresh reviewer (Claude Fable 5.2), images in `cache/scratch/mra/review-4/`
(about 33). Pieces: `dtie`, `dleg`, `footb`, `l775`. Told to suspect: whether the band enters `dtie`'s box, the weak
lines beside it and the neck against field between two rails' edges; whether there is active area under the leg
of `dleg` and the edge line across it; `footb`'s box and foot (one instance); for `l775` a missed contact in rows
r11-r18, the ends and feet, the tongue's extent and whether the leg of `_mb`'s poly is a gate after all.

What it checked and found correct: `dtie`'s neck in all four shots down column 12999 in six copies (two of `ur`'s),
the ck_a rail's edge a single line on the neck row as on the two crossing rows, the box to the neck tan with two
dips to 125-134 against field edges of 49-55, the band's end and the window's west line with no room for field, one
load in the extraction; `dleg`'s edge line at y 10264-10272 across the leg in both metal shots in six copies, tan
to x 12741 (field control under the same rail 198/117/109) and from x 12772, one transistor; `footb`'s one line
under one poly and the continuous tab; for `l775` no row of the 19 differing along the strip, the foot spot (8-10 px,
no pad, no hole, against 16 x 18 at (12784,12940)), the top ends' caps, both feet smooth over pink with bare ground
all round (a speck at (12784,14932) is in one shot only), the tongue one piece with the vss box. Not checked: the
poly overlap inside any of the three boxes (not visible), `ur`'s copies beyond two, the line over each row's box.

Findings:

1. **`l775`: the leg `P 12797,10285:12812,10355` and the tongue's east step; would change a connection.** The claims
   "nothing crosses the tongue" and "the leg joins nothing" are not shown: the step is a closed box of the tie
   build, its heavy east line lies on the leg's west 4-6 px, and the band between the step and the leg has no
   field. If it is a tie, `_mb` is vss. The reviewer: not proven, draw `?B`. **Checked by the tracer** (`px.py row
   10312`, `10325`, `10345`, `10349 12786 12828 1 all --r 0 --comp mrarow`): the observation is confirmed (the leg's
   west edge at x 12795-12796 above the step; dark to x 12802 on its rows in all four shots). Whether the poly
   overlaps the diffusion inside the band cannot be seen: **undecidable by the photos alone, drawn `?B
   12775,10335:12803,10356`**, the tongue run on to x 12802, the 28 names `<bit>_mb` aliased to vss, the notes'
   paragraph on the leg corrected, G5 written. **Changes a connection** (`_mb` on vss in 28 copies; the devices gated
   by `rst_cnt` and by `_mb`; `_nx_g`'s equation).
2. **`footb`: the foot's south-east corner is cut** (at x 11880 it ends at y about 17080, drawn 17090), and, outside
   the diff, **the load strip under the block is y 17030-17060** (drawn from 17018). Confirmed (`px.py col 11862`,
   `col 11880 17060 17098 2` and `col 11870 17006 17070 2 metal,metal1,acid`); the foot redrawn as a polygon, the
   strip in three pieces. Geometry only (the load's size 44/50 -> 30/46).

Round 4: one finding that changes a connection, drawn as an uncertain item; one geometry finding, fixed.

### Run 7 (2026-12-10): round 5, a fix check

Commit before the round's fixes: 37936546 (the changes checked were those since 1799079d). One fresh reviewer (Claude
Fable 5.2), images in `cache/scratch/mra/review-5/` (six). Told what changed: the tongue's east step run on to
x 12802, `?B 12775,10335:12803,10356` and the 28 aliases; the foot's polygon and the load strip in three pieces; and
asked whether `?B` is the right state.

What it checked: `tools/sameconn.py 1799079d` over every trace file shows only the intended differences (28 reset
devices now `_m` <-> vss, 28 hold gates on vss, 28 `_nx_g` equations, the names); transistor counts unchanged;
`tools/unsure.py` lists the vss join through the `?B` only. Change 1 right: the box and step sit on the photo (frame
north y 10332-10338, south 10352-10358, east minimum x 12798, the weak west line x 12774-12776 in all 28 copies, no
field there); one minimum 8-9 px wide between tan and salmon in all 28 copies and the leg's own west edge line
absent on the box's rows; control: the leg's east flank against strap A's box shows two lines with a cell between
in all 28; the overlap makes no transistor and no other join. Change 2: the strip's height right at x 11870, 11890
and 11900; the load one transistor, gate `hc_lo4_set`, `hc_lo4_set` <-> vcc.

Findings, none changing a connection:

1. State of the tie: "I would make it firm; `?B` is cautious, not wrong. The overlap itself is not seen." **Taken:
   drawn `B`** (G5 says on what, and what the two reviewers each said).
2. The gate block's east edge is x about 11905, not 11895, and the VCC box is full height only from x about 11910.
   Confirmed (`px.py row 17024 11826 11918 2 all`; the west edge is at about 11854 likewise): block redrawn
   `P 11854,17016:11905,17072`, VCC box `D 11910,17021:11955,17068`. Geometry only.
3. The west box is full height only to x about 11832. Confirmed; `D 11780,17021:11832,17064`. Geometry only.
4. Both boxes' edge lines are at y about 17021 and 17070 (drawn 17018-17062). Confirmed for the north edges and the
   VCC box's south edge (`px.py col 11815` and `col 11925 17008 17080 2 acid1b,metal1`); redrawn. Geometry only.
5. The foot's cut is larger: south edge y about 17080 from x 11876 east. Confirmed (`px.py row 17083 11850 11892 2
   metal,metal1,acid`); the polygon redrawn. Geometry only.

After these fixes, against 37936546:
`tools/t.sh mra sameconn.py 37936546`: 336 nets, 648 transistors, 0 errors, 1 warnings before and after; connections identical.
`.venv/bin/python tools/sameconn.py 37936546`: 2474 nets, 5101 transistors, 0 errors, 0 warnings before and after; connections identical.

Round 5: no findings that change a connection.

**Round 6, full review of run 8's batch** (2026-12-11; one fresh agent, Claude Fable 5.2; commit before the round
12d61685; images `cache/scratch/mra/review-6/`, 18 of them). Pieces: H (`rc_ci`, the two loads on the VCC diffusion,
the diffusion wire to `rc_lo4_set`, and the removal of `regs`'s two contacts, commit 22981bda) and J (`hc_ci` and its
load).

- **Told to suspect**: first, whether the metals at (11378,12297) and (11331,11810) contact the tie boxes (it was told
  that an earlier package drew the first firm and the second uncertain, and to decide for each box from the photos
  against certain contacts of the same metals); whether `rc_ci`'s column joins the lower plate's leg under the edge
  of the metal x 11369-11385, ends on the box, or passes and ends free; whether the row turns north at x 11391 or
  runs on west; whether each tie box is open to its strip and each leg reaches its box; whether the band y 11738-11757
  and the strip north of it are diffusion, what crosses them, and the join into the tab box; the channel widths; the
  VCC diffusion as one piece and the count of its contacts; in J the join of row to plate, the tie box, the contact
  (12453,17058) and the feed as one metal; anything in either region that the trace leaves out.
- **What it checked** (4x or more in two shots or by profile; its words shortened). The contact question, each box
  separately: the metal's bright body keeps its width in both metal shots (lower box x 11372-11382 on y 12296 against
  11372-11384 on y 12320 in chip 2, chip 1 about 4 px wider at the box; upper box 11324-11336 against 11324-11338);
  the clean shot's protected zone is no wider at the lower box than 40 px north of it; the three certain contacts of
  these metals ((13386,17302), (10935,9532), (10893,8819)) have a heavy round ring about 40 px across with pits and
  the boxes have none; the lower box's green patch (173/181/123, y 12296-12299) is the interior's south rim, and the
  upper box and piece J's tie box go near-neutral at the same rim (193/187 at (12328, 17038-17040)), chip 1's fringed
  shot reading the same neutral centre at all three. **It agrees: no contact on either box; not excluded: a hole
  inside the 12 px interior.** `rc_ci`'s column into the leg: on y 12244, 12256 and 12270 the clean shot falls
  steadily from salmon to open poly with no dip, field at y 12218 (the join rests on the clean shot alone: the
  metal's edge line hides it in the other three). Column and row: poly in both metal shots at 4 px steps, field under
  both flanking metals, nothing west of x 11390 or south of the row. The tie boxes open to their strips (the strip's
  edge line fades on the box rows: red about 105 against 55 above the lower box), each leg into its box through one
  dark band with no field. The band and the north strip: diffusion (tan under metals, blue 93 in the open), nothing
  crosses, into the tab box with no line (x 11686: minimum 162/136). The VCC diffusion: six contacts, body and end
  piece one, no poly and no contact across sixteen bus metals. Piece J: poly to y 17032 at x 12370 where a control
  column x 12295 has field; the strip's edge line absent under the box (148-161 against 70-80); the contact
  (12453,17058) real; the feed one metal west to the rail x 11917. Extraction: 0 errors in full, the three equations
  FIRM.
- **Findings, all geometry only, all confirmed and fixed**: (1) the lower channel's edge lines are at x 11340 and
  11371 (drawn 11340-11368; my own reading had 11370): the strip under the plate is drawn to 11371 (W/L 30/61, was
  28/58). (2) The north strip is about x 11675-11690 (drawn 11674-11692): drawn 11675-11691. (3) Two gaps of 2 px in
  piece J between shapes that must stay apart: the row's south part against the box's floor (now from x 12346, floor
  to 12338) and the plate's east edge against the strip's taller part (now from x 12415, plate to 12410).
- **Its observations, nothing drawn**: a blot in the clean shot on the row under the metal x 11413-11429 at
  (11420-11426, 12914-12922) with chip 2's metal dim; chip 1's metal is bright with no ring and the other two stripped
  shots have solid poly: not a tap. `wr_r14`'s metal is dark at (11331, 12086-12098) in both metal shots with nothing
  beneath in the clean shot, no ring or hole: unexplained, `regs`'s metal (in the handoff).
- **Not checked by it**: the rest of the bus field in H's rectangle; `regs`'s `?M` (y 11757-11905); the row east of
  x 11700 and `hc_ci`'s row west of x 12262 (earlier runs); that `cdp4`'s rail is VCC (taken from its label).
- Proof that the fixes changed no connection (commit before the fixes 12d61685):
  `tools/t.sh mra sameconn.py 12d61685`: `connections identical`;
  `.venv/bin/python tools/sameconn.py 12d61685`: `connections identical`.

Round 6: no findings that change a connection.

### Run 9 (2026-12-11): round 7, a full review of the batch

One fresh agent (general-purpose, Claude Fable 5.2), 2026-12-11, on commit 2a2a759f; images in
`cache/scratch/mra/review-7/` (28 read). It covered the two pieces of run 9: L (the metal over the chain poly, the
necks, the contact at r10's pad) and M (line A's arm at the top of r10).

- **Told to suspect**: L: whether the neck is metal at all, and its dark stretches (r6 y 10563-10583; the jogs of
  r3, r4, r6); a row without the neck; the new contact (11980,12875); the absence of a contact at r6's pad and over
  r4's H1 blob and H2; whether the two gaps are real. M: the leg's 16 px dark band; a contact of the arm to the poly
  row under it; the T at line A; the arm against line B's pad; an arm in another row.
- **Checked and found correct** (4x-6x, both metal shots and the clean shot, text maps, its own column
  classification and flank scans): the neck is metal in all 19 rows (yellow body in both metal shots, the clean shot
  protected under it; in r4 the body shows on both sides of the bar y 10002-10012 of the master); r6's 21 px are the
  same structure as r5's, dimmer, the clean shot pink through; at the jogs of r4 and r6 the metal's west half is
  bright in both chips (the "18 px" is the tool's window); the contact (11980,12875) is real (ring and bright centre
  in both metal shots, a hole in the clean shot, near neutral and not green, and in chip 2's stripped shot; the same
  picture as r3's) and its pad is one poly with `rc_ci`'s row (`px.py col 11981`: no field between); r6's pad has no
  contact (no ring, the clean shot solid with two specks), nor r14's and r18's; no hole or ring over an H1 blob or H2
  in any row (r4 at 5x); both gaps are real, with open poly and field between, and the top end is free at y 7262; no
  arm. M: the T is joined (line A's east edge line is absent on the arm's rows in both chips and present in r9); the
  leg is joined to line C's head (at y 12420-12424 both metal shots have a dim column between two dark edge lines,
  x about 12359 and 12380, which r9 lacks; line C's head is bright at y 12430-12438 in r10 only; the clean shot's
  pink column agrees); no contact to the poly row on x 12266-12384 (both chip-1 stripped shots solid at the corner;
  chip 2's has a neutral stripe, as at r6's pad); line B's pad is 25 px clear; the five free ends are plain stubs; no
  other row has an arm; both equations FIRM by `tools/unsure.py --equations`.
- **Its one note that called for a change** (a cited command, not geometry; no connection): the flank scan cited
  for "no arm" (`--y0 9900 --y1 10520`) leaves out y 9306-9422, the channel below r3, for both lines; its own scan of
  y 9150-9440 found nothing. Confirmed (r3's range ends at y 9305, r4's begins at 9423); the tracer's scan of the
  missing stretch (`tools/mra_strap.py --flanks --y0 10400 --y1 10660 r3`, and the same with line A's columns):
  none. The tool's docstring, the comment in the trace and "Run 9" L and M say so now. Its other notes (r17's blot
  reaches the neck; a dirt blot in r12) are in L.
- **Not checked by it**: a break hidden wholly inside a bar of 8-13 px; line A from `wl`'s contact down to r10
  stretch by stretch (r0's 36 px read by text map, r6's and r7's by threshold only: the notes' Not done, 2); `wl`'s
  side of `rc0_q_buf`; `ur`'s copies; the necks of r11-r18 and the heads other than r4 at 4x (text and low-zoom
  mosaics only).
- Proof that the corrections changed no connection (commit before them 2a2a759f):
  `tools/t.sh mra sameconn.py 2a2a759f`: `connections identical`;
  `.venv/bin/python tools/sameconn.py 2a2a759f`: `connections identical`.

Round 7: no findings that change a connection.

### Run 10 (2026-12-12): round 8, a full review of the batch

One fresh agent (general-purpose, Claude Fable 5.2), 2026-12-12, on commit 3461872e; images in
`cache/scratch/mra/review-8/` (49 files). It covered the four pieces of run 10: N (line A over the tongue and neck),
O (the thin line over `mgate`'s box), P (L3 over `_nx_n`'s box, and L2 along the diffusion edge) and Q (L1-L3
redrawn: the cell `mra_l123`, the two channels, the ends, the three moved ports).

- **Told to suspect**: Q: whose the contact (12567,13005) is (L3's foot, L2's top end south of it, or `ck_b` west
  of it), and whether L2's piece and the pad are separate; `ck_b`'s two turns and `rc_ck_m`'s free end above the
  second; the free ends at y 9196, 9438, 13038, 14965, 15020, 16938; whether L2 is cut below r14 while L1 and L3 run
  through; rows at a channel whose diagonals differ from the cell's; the spot in r11; a contact under an east
  position or a diagonal; the three ports. N, O, P: a break, pad, ring or hole at each stretch in several rows (r16
  and r6 for N, r17 for O, r18 for P), and whether the thin line of O is drawn on its metal.
- **Checked and found correct**. Q: all 19 copies of `mra_l123` by overlay of the whole column at 2x, and each row
  against the median of the 19 in both metal shots (only the feet of r3, r6, r10, r14, r18 differ, and single-chip
  blemishes); no pad under an east position or a diagonal (4.2x, metal and clean). **The contact (12567,13005) is on
  L3's foot** (4.5x and 7x, four shots): the foot's north and south edge lines run straight into the pad's frame;
  one bar of 5-6 px (x 12585-12590) between pad and foot, on the poly pad's east edge, where the pad's free sides
  have 10-14 px; in both stripped shots of chip 2 and chip 1 one margin outline encloses pad and foot; south of the
  pad 10 px of bare ground before L2's top, green in the clean shot; west of it open orange poly at x 12540-12548
  in both chips, and `ck_b` has no pad or hole where it crosses the poly row. `ck_b`'s two turns are plain in both
  chips; `rc_ck_m`'s end has its edge at y 12886-12890, bare ground y 12892-12904, then the turn's edge; the free
  ends are rounded, without pad or hole; below r14 L2 is cut and L1 and L3 run through; in the gap r6/r7 all three
  are bright throughout in both chips; the spot in r11 is dark in chip 2's metal shot only; the three ports lie on
  real metal where `eof`'s and trunks' metal meets them; `tools/bd1_audit.py`: no undrawn metal; both `sameconn.py`
  runs against ee92ceb9: connections identical. N: the edge-line counts reproduce, `sl0` has none; chip 2 shows
  the west half of line A bright and chip 1 the east half, with a lengthwise edge between, and chip 1 is bright on
  chip 2's bar at y about 10141; r16's smear is in chip 2 only. O: the line keeps its 14 px body over the box's
  centre (x 12766-12779) against a 36 px pad at its real contact (12784,9275); the box is cream in the clean shot
  in all rows. P: the body's width at the box is that of the plain stretch, against a 42 px pad at (12592,10113);
  the centre is bright in all 19 rows and dull in `sl0`, no hole. L2 shows as two slivers beside the diffusion
  edge in every row and is absent in `sl0`.
- **Seen by it, not errors** (recorded here, nothing changed): in r17 under line A a green stain at (12288-12296,
  16157-16173) in the clean shot only; under `ck_b` at (12566-12576, 12884-12894) the protected colour is eaten in
  the clean shot, both metal shots plain; the thin line x 12775 is drawn 3-5 px east of its body in the upper half
  of each row (geometry, in O and in Not done 5). It gives `cnt_l2_c`'s top end as y 15012 where Q says "about
  15020": the end's edge line is y 15010-15020 and the metal bright from y 15024 (`px.py col 12567 14996 15034 2
  metal,metal1,acid1b`), the same end.
- **Not checked by it**: a break shorter than one outline bar (12-16 px) in O and P (the limit stated there); O has
  no uncovered copy; `tools/unsure.py` not run; rows other than r5, r11 and r16 were not viewed singly above 3.5x
  (mosaics and text for the others).

Round 8: no findings that change a connection.

### Run 11 (2026-12-12): rounds 9 and 10, one full review of the master row in two halves

Two fresh agents (general-purpose, Claude Fable 5.2), started together on commit e9ffe89b, 2026-12-12: round 9 on
the west half (x 11700-12470: `mra_chain`, `mra_col2`, `mra_link`, `mra_neck`; 15 transistors; 20 images in
`cache/scratch/mra/review-9/`), round 10 on the east half (x 12470-13065: `mra_col3`, `mra_col4`, the row's piece of
`mra_l123`; 14 transistors; 17 images in `cache/scratch/mra/review-10/`). Each was given the claims of its half
(every gate with its equation, every contact and buried contact, every route) and the wires that cross x 12470.

- **Told to suspect**, west: every junction of INV1; the NOR's narrow diffusion wire, its load's tie and the strap's
  two contacts; the gaps between polys of different nets (the two trunks, band-2 and band-3 against the riser under
  the g1 strip, the `_q` gate against the `_nx` line, band-1 against the diffusion south of it); band-2's stub into
  INV2's load block; R's three joins; the hold device's gate link under M1; each contact's existence and layer; the
  poly ends drawn free; anything left out. East: the `_m` band through the two gaps between metals and any poly
  across it; the two joins to the rail column across the gap at the rail's west edge; gate and poly ends near other
  features, the stub's end; the large poly on vss with its contact, leg and tie; each contact and buried contact,
  the box under the thin line, the four loads' ties; the poly of `_q` beside the diffusion of `_q_buf` for 500 px and
  at the jog; the poly of `_m_n` under the rail; anything left out. Both were told the geometry already listed in
  Not done, so as not to spend images on it.
- **Round 9 checked and found as drawn** (`px.py` profiles, views at 3-7x): the NOR's gates, source and strap
  contacts and the narrow wire past the tie box; the spare finger's tab without a contact; INV2 with band-2's stub
  through the link, its tie and its output across the rail gap; H1's blob and H2 apart by 16-18 px of field; no
  contact of the chain's metal or its neck; INV1's buried contact with H2, H1' and the output diffusion (28 copies)
  and all its contacts; R's edge across both bands, both bands ending free before the riser; the g1 route's pads,
  riser and tie; the `_q_n` inverter and X's pull-down, their source strip one diffusion down to VSS; the hold
  device's link continuous from the vss pad; the tongue and neck (in `sl0`); load 1's tie, without a contact to
  line B; all contacts of lines B and C, M1 and VCC; the five crossings at x 12470; the extraction, and
  `tools/unsure.py`: 0 nets joined only through uncertain items.
- **Round 10 checked and found as drawn**: every gate crossing, free poly end and field separation of its ten
  claims; the contacts (12493,10041), (12592,10113), (12629,10271), (12655,10124), (12896,10035), (12857,10087),
  (12858,10292), (12840,10340), (13017,10043), each real and on the layer claimed, and no other on L1-L3, the thin
  line, `rst_cnt`, the rails or the rail x 13013-13037; the pass-overs (L2 and L3 over `_nx_n`'s box, the thin line
  over the box 12755-12782 in all 28 copies, strap A over the leg) without contact; `_m` one diffusion over
  x 12606-12830; `_d`'s strip under the rail joined by the neck, the hold strip and the slave's inner diffusion;
  the vss tongue reaching the leg's box; the poly of `_q` and the strip of `_q_buf` not joined anywhere (field at the
  jog in about half the copies); **the stub ends free at x ~13058**; the seven crossings at x 12470.
- **Findings**: none that changes a connection. Geometry only, each checked by the tracer and fixed ("Run 11", T):
  round 9: INV1's pull-down's active area under the gate's horizontal part (W about 200); the NOR load's tie box
  27 px narrower; INV2's drain strip's south edge; the band from R to X 3-4 px north (not redrawn). Round 10: the
  master pass gate's poly 12 px longer; the strip of `_m_n` 21 wide; the north edge of L3's pull-down's diffusion;
  the thin line's dogleg at the top of every row; four smaller offsets.
- **The proof for the geometry fixes**: `tools/t.sh mra sameconn.py e9ffe89b`: `connections identical` (315 nets,
  651 transistors before and after); `.venv/bin/python tools/sameconn.py e9ffe89b`: `connections identical` (2453
  nets, 5104 transistors, 0 errors, 0 warnings before and after).
- **Not checked by them**. Round 9: load 2's `?B` tie (not resolved: AMB-074 stands); line A only in places; the
  neck under line A only in `sl0`; rows other than r5 only by two 28-copy profiles; the patch (12385-12400,
  10257-10296), read as field from its outline, its colour intermediate. Round 10: metal continuity where merged
  edge bars are dark in both metal shots (the pad (12655,10124) to the bar, y 10138-10158; `_m`'s contact pad to
  strap A; strap A onto the pad of (12840,10340); `rst_cnt` at y 10280-10297); the overlap of poly and diffusion
  inside the tie boxes, each of which shows one dark band with no field. These are in Not done.

Round 10: no findings that change a connection.

### Run 12 (2026-12-12): rounds 11 and 12, one full review of the wiring outside the rows in two halves

Two fresh agents (general-purpose, Claude Fable 5.2), started together on commit 34077ffd, 2026-12-12 05:33 UTC:
round 11 on the north half (x 11640-13070: the rows above r0, y 7100-7290, the channel between r3 and r4,
y 9150-9450, and `mra_rstl` in rows r0-r6; 18 images in `cache/scratch/mra/review-11/`), round 12 on the south half
(the gaps below r6 and r14, the channel below r10, the foot, group lines A and B with `mra_tabx`, `mra_rstl` in rows
r7-r18; 29 images in `cache/scratch/mra/review-12/`). Each was given the claims of its half (every join, contact,
free end and route of "Run 12") and the lines that cross the split (line A, L1-L3, the thin line, `rst_cnt`, the
rails, the chain column's strip).

- **Told to suspect**, north: the two poly legs under the vss rail and the gap in track B between them (could B run
  straight through, and A simply start there?); the gap in track C at x 12752-12764 (if C from the west reaches the
  pad of (12784,9275), `r7_b0_q` is `ck_a`); the missing contact at (12783,9178) against the real one 90 px south;
  whether track A has poly west of x 12693; the contact (12889,7214) and the reset line's metal into r0; the break
  of the rail x 13025; whether D and F are straight where B and C step. South: line B's bottom run across the dark
  line at x ~11785; the cross-under's two contacts, its strip under the wide rail and the reset line, the "box south
  to y 13015"; the poly rows under the wide rails (trap 10); the chain column's pads without a contact against
  (11980,12875); the patches on the group lines; the reset line's free end.
- **Round 11 checked and found as drawn** (clean shot at 7x, both metal shots, `px.py`, `textmap.py`, a centre-line
  scan of every track for holes): both legs, with field between them on B's rows (x 12714-12732; edge lines at
  x ~12710 and ~12731 in chip 1's metal shot); no poly on track A from x 11640 to 12690; **x 12756-12764 on C's rows
  plain ground in both metal shots (117-138/112-133) and green in the clean shot, green at or above red in chip 1's
  other stripped shot, where A, B and D are poly in the same columns, the leg's east edge line unbroken past C's
  rows: `r7_b0_q` is not `ck_a`**; solid poly at (12783,9187) in both of chip 1's stripped shots against a hole at
  (12784,9275), chip 2's green patch there also where the line passes over D and F; the rail's break (bare ground
  and open poly y 9293-9323 in three shots) and both its contacts; E's pad and contact, the step from G to F, D and
  F straight under the vss rail, all the rows straight under the other rails; the chain strip, line A, L1-L3, the
  thin line and `rst_cnt` crossing the channel with no hole; the contact (12889,7214) in four shots and the metal
  from it into r0 (its dark stretch of 14 px is the same in r1 and r5); the free tops of the strip x 11983, the
  rail x 13025, the thin line, L1 and L2; `mra_rstl` in r0-r6.
- **Round 12 checked and found as drawn** (4x or more in two or more shots, `textmap.py`, `px.py`, `opendiff.py` on
  the four gaps, `bd1_audit.py` on both group lines, `unsure.py`: 0 joins through uncertain items): line B's bottom
  run one metal with its vertical, the bar at x 11786-11790 (4-6 px) on the box's outline, the run joining the pad
  of (11805,17040); the cross-under's two contacts, its strip continuous under `rst_cnt` and the VCC rail with no
  ring, pit or poly on it, **the "box south to y 13015" field**; the rail's middle piece ending free at y ~12885;
  the rows of `rc_lo4_set`, `rc_ci`, `rc_l3` and `hc_lo4_set` straight under each rail; no contact on the chain
  column's pads at r6, r14 and r18, the real one at (11980,12875), the free tops at r11 and r15; all eight tab
  contacts and both top-pad contacts of the group lines, the three patches not contacts (and three more candidates,
  (11700,11810), (11702,15935), (11703,16470): blemishes of chip 1's shot); `rc0`'s row under line A; `rst_cnt`'s
  free bottom end (20 px of ground above the poly of the `ck_b` contact); the thin line's ends and feet; the
  contacts (11765,13005) and (12567,13005).
- **Findings**: none that changes a connection. Geometry and wording only, each checked by the tracer and fixed:
  both rounds: `mra_rstl`'s top dogleg is a square jog, a bar x 12886-12908 at master y ~9933-9947 (22 px of metal,
  no ring, the stripped shots uniform through it), not a diagonal at y 9950-9962 (`tools/mra_strap.py --centres
  --x0 12872 --x1 12918 --y0 9920 --y1 9972 --thr 170 r5`: bright x 12886-12907 at y 9938-9944 in both shots);
  redrawn, overlay `r12_fix_jog.png`. Round 11: "no contact on the reset line below its top one" is wrong as
  worded: every row has `mra_col4`'s `C 12896,10035` on it (drawn and extracted since run 4); the comment and
  "Run 12", W, are corrected. Round 12: the VCC rail x 12437 runs on south into the feed (drawn to y 16940; now to
  y 17045: `px.py col 12437 16900 17100 10`), and the feed's west part is y ~17041-17086 (drawn y 17038-17066; now
  `M 11917,17064 x12230 w=44`: `px.py col 11975 17026 17096 4`, `col 12200`; overlay `r12_fix_feed.png`). Both are
  vcc by name.
- **The proof for the geometry fixes**: `tools/t.sh mra sameconn.py 34077ffd`: `connections identical` (316 nets,
  651 transistors before and after); `.venv/bin/python tools/sameconn.py 34077ffd`: `connections identical` (2454
  nets, 5104 transistors, 0 errors, 0 warnings before and after).
- **Not checked by them**. Round 11: chip 2's stripped shot is unreadable at the thin line's end and in C's gap
  (the other shots carry those readings); only r0's copy of `mra_rstl` by overlay, r1-r6 by numbers and one mosaic;
  inside the rows the thin line's box crossings and the taps of the rail x 13025 (the reviews of runs 10 and 11).
  Round 12: the tie boxes of line B's load and of `hc_ci`'s load (one view and one profile each, no control of the
  same build; reviewed in runs 7 and 8); the chain strip at r7's top rests on chip 2's shot and the clean shot
  (chip 1 has a blot there); of the rail's south piece (`trunks`) only its end on the contact.

Round 12: no findings that change a connection.

### Run 13 (2026-12-12): round 13, a full review of the batch

One fresh agent (Claude Fable 5.2), commit ed2ad510, images `cache/scratch/mra/review-13/` (68 tool uses). The
batch: `tie2` (load 2's plate, stub and `?B`; the findcell search), `feed` (the VCC feed into the trunk), `toprails`
(the supply metals north of y 7130; the rail's wider part), `geom` (line A, line B, the chain metal, the vss box,
r10's poly), `rings` (six contacts; the salmon patch).

- **Told to suspect**: a contact missed on a strap or rail north of y 7130 (six named dots, the poly column under
  the VSS strap, the rail x 12437 over `eof`'s two diffusions, the strap's east end); whether each strap is one
  metal with its rail and the two stay apart; whether the feed is one metal to the trunk (the bar pair at
  x 12730-12758, chip 2's dim patch at x 12890) with nothing under it; whether line A as redrawn touches anything,
  line B's jog lies on a contact, the narrower chain metal still lies on its contacts and pads; the plate's west
  edge and what the `?B` claims; the fit at `ur`'s copies.
- **Checked and found as drawn** (4x or more in two or more shots, `px.py`, `textmap.py`, both `sameconn.py`
  runs, `unsure.py`: 0 nets joined only through uncertain items): no contact on either strap or on the three rails
  for y 6850-7130 (the dots lie at different places on the two chips, nothing in the clean shot; the poly column
  x 11984 solid salmon under the VSS strap, no pad; no ring on the rail x 12437 over either diffusion or the poly
  row); each corner bar one edge line of 6-8 px over a poly row's north edge; the straps 30 px apart and the thin
  metal's pads clear of the VCC strap and rail. The feed one metal from x 12000 to the trunk (chip 2's dim patch
  absent on chip 1), nothing under it but the poly column x 12733-12756 (solid in all three stripped shots, no
  pad); trunk and rail x 12957 one metal, the trunk's west edge x 12890, on south past y 17138. Line A's step at
  r0, r5, r8, r12, r18, with bare ground at x 12311-12318 before line B's pad; line B's jog not on a contact; the
  chain metal on the contacts of r3 and r10 and on the feet of r6, r14, r18; the vss box's edge (y 10316) and r10's
  poly (y 12904-12928). The plate's edges and stub at r5 and at `ur`'s `sl2` and `c4l2`. Six contact centres; the
  salmon patch in the clean shot only.
- **Findings**: none that changes a connection. Each checked by the tracer:
  1. **The VSS rail x 12081 is drawn about 8 px west of its metal**, in the new stretch and in every row since the
     first run. Confirmed (`px.py row Y 12046 12126 3 metal,metal1` at nine heights: edge lines x 12061-12064 and
     x 12115-12118 wherever nothing lies beneath). Fixed: `M 12090,7130 y16945 w=52` and the strap from x 12090
     (overlay `r13_fix_vss.png`). Geometry only: vss by name, every contact under it still under it.
  2. The findcell sentence said "the 28 known copies": 27 score 0.85-1.00, `ur`'s `sl0` does not, and the 0.61 hit
     is a different load. Confirmed from the hit list (19 + 8); the comment and "Run 13", X, corrected. Wording.
  3. Outside the package: undrawn metal over `sl0`'s load 2 in `ur`. Confirmed by one profile; in the handoff.
  4. A lead on AMB-074 from `sl0` (the notch reads as field under metal there), which proves nothing: recorded in
     "Run 13", X, and in the handoff. The `?B` stays.
- **The proof for the geometry fix**: `tools/t.sh mra sameconn.py ed2ad510`: `connections identical` (316 nets,
  651 transistors before and after); `.venv/bin/python tools/sameconn.py ed2ad510`: `connections identical` (2454
  nets, 5104 transistors, 0 errors, 0 warnings before and after). The same two against the run's start, 8f59f479:
  `connections identical`.
- **Not checked by it**: fourteen of the nineteen rows of `mra_rowm`; the plate's outline, line B and the chain
  metal at the other copies in `mra` (indirectly: findcell 0.88-0.93; the photos read there only for line B's
  pad); the stretches of line A and line B over the tie boxes beyond the clean shot's "no hole".

Round 13: no findings that change a connection.

**Round 14, full review of run 14's piece, the R16 re-read** (2026-12-23 13:20-13:37 +0000; one fresh reviewer agent on
Fable 5.2; trace at commit 25524dfe; 22 images and five scratch scripts of its own in `cache/scratch/mra/review-14/`).

- **Told to suspect**: load 4's plate (whether the gap west of L1 holds diffusion or field, or a poly in some rows;
  the plate's west edge under L1; its east edge); the carry-out load's east edge (the plate's own line or the VCC
  rail's; the plate or another poly); every gate with an end or flank in a 25-35 px gap, read from numbers only
  (channels 16-19, 23-26); channel 26's poly, which the tool's rule calls field; the L gate's corner; the patch west
  of the chain pull-down's diagonal; the plates of loads 1 and 3; rows other than the master.
- **Checked and found as drawn** (4x and more in two to four shots, `px.py`, its own scans of all 28 copies in both
  metal shots, three mosaics, both `sameconn.py` runs): the gap (12471-12485, 10309-10323) has no poly in any of the
  28 copies (blue 73-85; load 3's plate in the same gap 45-58), the strip is redder than the field north of it in both
  metal shots between lines y ~10300 and ~10332 and tan under the rail's margin in the clean shot, the plate's
  outline is at x 12496 in all 19 rows (line x 3687 at `sl0`), its east edge x ~12548-12550; poly at x 11863-11869 in
  all 28 copies with field at y 10310-10322 between it and the n2 trunk, the plate's own line x 11873, a plain
  sliver x 11876-11880, then the VCC metal's edge; the L gate (no line at y 10225 across the strip: the corner is
  channel of the same transistor), the reset's transistor and the patch (field); the four loads outside the rows;
  channels 15, 16, 18-21, 25, 26 with both flanks, and no poly under the VCC rail at loads 1 and 3; no gate-sized
  difference between any row and the 19-row median, and only edge slivers of 2-6 px for undrawn poly, drawn poly on
  ground and diffusion against field; the band (12224-12262, 9954-9964) east of the chain diffusion's end is field.
- **Findings**: none that changes a connection. One, checked by the tracer:
  1. **Load 4's plate was drawn about 10 px short on the south** (`P 12496,10286:12548,10332`, 2 px south of the
     strip). Confirmed: `tools/wl_edges.py col 12521 10270 10365` has poly at y 10335-10339 (132/111/54; chip 1
     105/61/22) between the strip's line y 10331 and a line y 10344, field from y 10348; at `ur`'s `sl0`, in the open,
     `tools/wl_edges.py col 3715 10836 10931` has the lines y 10896 and 10909 (10330 and 10343 in the master) with
     poly between. Fixed: the plate runs to y 10341. Geometry only: poly over field, the channel is the strip's
     width as before (27/52).
- **The proof for the geometry fix**: `tools/t.sh mra sameconn.py 25524dfe`: `connections identical`;
  `.venv/bin/python tools/sameconn.py 25524dfe`: `connections identical` (2564 nets, 5418 transistors, 0 errors, 0
  warnings before and after). The same two against the run's start, 9ce99fdc: `connections identical`.
- **Not checked by it**: the channels wholly under metal (1, 2, 3, 5, 7, 22, 27) singly; each of the 28 copies by
  overlay (numbers and three mosaics instead); it did not run `tools/mra_r16.py`, `tools/wl_open.py`,
  `tools/amr_r16.py --gaps` or `tools/unsure.py`; load 2's `?B`.

Round 14 (at 25524dfe): no findings that change a connection.

### Run 15 (2026-12-24): rounds 15 and 16, full reviews of the two batches of re-read item R11

Two fresh reviewers (Claude Fable 5.2), started together at commit ab1ac66a, one for each batch of five pieces of "Run 15";
recorded 2026-12-24 13:37 -0600. Each was told the pieces' claims and that the question at every contact is whether the two drawn metal
items are one metal or one passes the pad (trap 16), and to look all round each pad (trap 32).

**Round 15, batch 1 (pieces A, B, C, D, J).** Told to suspect: J's dark stretch y 12416-12430; whether A's contact
(11897,10348) lies under the rail's own metal or a pad beside it; C's contact place and whether rail and feed are one
sheet; D's 4 px dip beside the hole. It used 10 images (`cache/scratch/mra/review-15/`), text maps and profiles in both
metal shots and the clean shot, three or four other rows for A, B and D. Found correct: all five joins (J: a body
between two edge lines on y 12416-12430 in both metal shots where the master has flat ground, the clean shot pink
there, the pad's north rim 164-204 against 105-118 in the master; A: the lines round the contact 6-8 px on the clean
shot's box outline, the rail's east strip bright past the box; B: one sheet, the diagonal dips on poly and box edges; C:
centre x 11930-11942, y 17040-17050 in both metal shots, pits in the clean shot; D: the dip is the hole's wall, no metal
north of the pad). Findings, all geometry only, all confirmed by the tracer and fixed:
1. A: the rectangle `M 11875,10328:11900,10372` that this run had added is not metal: the line x 11873-11876 is the VCC
   box's outline and the metal's edge is at x ~11882 (tracer: `px.py row 10348` / `10364 11866 11894 1 --r 0`: chip 1 reads
   114-130 on x 11876-11880, far below metal; the clean shot is tan from x 11875). Removed; the widening
   `M 11882,9995:11900,...` is drawn to y 10372 instead.
2. J: the arm's leg is about 20 px wide (edge lines x 12360-12362 and 12380-12384; tracer: `px.py row 12419 12352 12392 2`),
   drawn 12: `M 12362,12398:12382,12446` added.
3. C: the VCC box's east edge is x ~11962-11966 (tracer: `px.py row 17046 11950 11972 2 metal1,acid1b`), drawn 11955: now 11963.
Could not check: C's continuity in chip 2 (dark for 15-25 px over the box's north part: it rests on chip 1 and the clean
shot); all nineteen copies.

Round 15 (at ab1ac66a): no findings that change a connection.

**Round 16, batch 2 (pieces E, F, G, H, I).** Told to suspect: I's north side (20 px between the strap's last bright row
and the centre); the bars along both straps; whether the metal x 12886-12908 or strap A touches strap B's pads; whether
L1 and L3 pass through their pads or beside them, and L2. It used 13 images (`cache/scratch/mra/review-16/`), profiles
in three to five other rows a piece, and the fringed shots' margin lines at G, I and F. Found correct: all five (E and F:
the hole inside the line's own width, body bright north and south, L2 clear; G: bars 4-8 px on drawn edges, north ring 13
px against 14 px south; H: flank, one bar, strap; strap A and the metal x 12894-12908 separate; I: the 8 px bar on two
drawn edges, the half-bright stretch with the strap's own edge lines, 188/170/80 there in chip 1 in row rc6). "No
findings"; two geometry remarks, confirmed and fixed:
1. Strap B's body is x ~12860-12870 on y 10214-10250, drawn 12852-12868 (tracer: `px.py row 10224` / `10240 12844 12878 2`):
   `M 12858,10210:12871,10254` added.
2. L3's poly pad's west edge is x ~12568 in the clean shot, drawn 12578 (tracer: `px.py row 10104 12556 12590 2 acid1b,acid`): now 12568.
Weaker, by its own account: F's north side (18-20 px without bright metal against 6 px south; it rests on the two drawn
edges y 10088 and 10093 and the fringed shots' margin lines, read in the master row only); strap B's bottom pad against
strap A's, 12 px apart over two drawn edges (no ghost in chip 2's stripped shot, bare diffusion south of the bar).

Proof for the geometry-only fixes of both rounds (before: ab1ac66a, the commit reviewed), and against the commit before
the run (e549c158):
`tools/t.sh mra sameconn.py ab1ac66a`: `connections identical`; `.venv/bin/python tools/sameconn.py ab1ac66a`: `connections identical`;
`tools/t.sh mra sameconn.py e549c158`: `connections identical`; `.venv/bin/python tools/sameconn.py e549c158`: `connections identical`.

Round 16 (at ab1ac66a): no findings that change a connection.

## Not done

True after run 15 (2026-12-24). Nothing here can be taken further inside this package with the photos at hand: each
item says what it waits for. Re-read items R16 ("Run 14"; what it did not read is item 7) and R11 ("Run 15"; item 8)
are done for this file.

1. **What drives `r4_b0_q` and `r7_b0_q`** ("Run 12", U): both have gates and no driver in the extraction. Their
   east ends are `mrach`'s (`P 13030,9187 ... x13425` at y 9406 for `r4_b0_q`, `P 13030,9231 ... x13425` at y 9447
   for `r7_b0_q`), not followed beyond x 13425: `ucz`'s and `rdp2`'s region. `wl` draws the west ends' contacts
   (11655,9228) and (11608,9272); bus line D's contact at about (11656,9317) and G's west end are `wl`'s to draw.
2. **Load 2's tie `?B 12306,10279:12324,10300`** (`_q_n`, and with it `_q_buf` and the selector's two inputs): the one
   `?` item in the file ("Run 6", F5; "Run 13", X; AMB-074). Both readings give the same nets. No other load of
   this build exists (findcell, run 13) and none of the 28 corners lies in the open; round 13's lead from `sl0`
   speaks for the stub's end on the g1 box's ring and proves nothing. Waits for a sharper stripped shot.
3. AMB-002 decides whether the master's feedback device and the slave's hold device (gates on vss) conduct, and so
   whether master and slave are static. Waits for the simulation; `ur`'s reset lines (`rst_b`, `rst_c`) do the same
   in `sl` and `c4l`. **In `ur` the carry-ins of `sl0` and `c4l0` are not followed: by run 9 ("Run 9", L) look
   first at `ur`'s copies of the strap** (a neck beside INV1's load gate, x 3165-3180, and a ring at the pad at
   the foot of rows u3 and u8). Two more leads for `ur` are in "Run 13", BB (undrawn metal at `sl2` and over
   `sl0`'s load 2).
4. **What rounds 9 and 10 could not check in the master row** (for simulation or a better photograph, not for more
   of the same views): metal continuity where two merged edge bars are dark in both metal shots: the pad
   (12655,10124) to the bar at y 10138-10158, `_m`'s contact pad to strap A, strap A onto the pad of (12840,10340),
   `rst_cnt` at y 10280-10297; the overlap of poly and diffusion inside the tie boxes (12755-12782, 12775-12803,
   load 4's arm, the box of `_q_buf`, 12993-13014), each one dark band without field; line A along its whole
   length; the neck under line A other than in `sl0`; the patch (12385-12400, 10257-10296), read as field from its
   outline, its colour intermediate.
5. **The VCC trunk south of y 17100** (x 12890-12978, "Run 13", Y) runs on through the bottom bus field: `busb`'s
   region, a port here.
6. Geometry left as drawn, within about 4 px (same nets): the band from R's top to node X (y ~10149-10163, drawn
   10153-10166); the vss band east of the rail x 12720 (edge line y 10201-10207, drawn from y 10205); the row's
   vss band north of the box at about y 10213. Round 13 looked at five of the nineteen rows of `mra_rowm`.
   From run 14, as drawn: load 4's plate ends x 12548 (its edge line in the open at `ur`'s `sl0` is x ~12554), load
   3's begins x 12481 (line x 12473), load 1's ends x 12400 (orange to the rail's edge line x 12409), and the corner
   of the L-shaped gate of `_d`'s pull-downs (12834-12855, 10225-10247) is drawn as poly without diffusion, where no
   edge line crosses the poly (the same transistor).
7. **What run 14's re-read (R16) does not cover**: a channel's flanks where they lie under a metal or within 9 px of
   one (the chip-2 stripped shot has the metal's ghost there): read in the clean shot by runs 5-11 and their reviews,
   which is where that shot is right (trap 18). The channels almost wholly under metal (3, 5, 27, 28 of "Run 14"'s
   table) were only cut for their edge lines. The copies in `ur` were measured for the two plates only; `wl`'s copies
   of the chain cell were read by `wl` run 2.
8. **What run 15's re-read (R11) does not cover**: the contacts of this file's cells that `tools/padjoin.py` lists with
   one of `ur`'s or `larr`'s metal items (the VSS land's in `ur`'s nine rows, (3261,10901), (3626,10871), L1's and L3's
   pads at (3686,8698), (3785,8770), (3686,10607), (3785,10679)): R11 for `ur`. The ten pieces were read in the master
   row (line A's arm in r10, the foot contact at its place); the copies rest on the row comparisons of runs 9-13. Seen
   and not redrawn (same net): the VCC feed's metal over x 11893-11917, y 17060-17086 and the north-east corner of the
   box at the rail's foot. Weaker than the rest, from round 16: L3's pad on its north side and the 12 px between strap
   B's and strap A's bottom pads ("Review", round 16).


## Older not-done lists (the record: kept for their coordinates)

Run 5's list, superseded by the one above: its item 1 named the `?` items that run 6 re-read (the chain column's
`?P 11893,10258:11906,10290`, `mra_col3`'s two `?P`, `mra_col4`'s `?P`/`?B` on `_m` and the jog `?D`).

Older list (third run), in the order that would pay most:

1. **x 12770-13040 of every row** (readings under "Right-hand part"): nodes A and B and the
   Γ gate between them, the `ck_a` gate at x 12947, the large poly at 12803-12912 x
   10117-10200, the lower part y 10200-10390 (contacts (12858,10292), (12840,10340); poly
   under the wide rail y 10222-10250 and y 10300-10340), and where `p3` is made (it runs
   right under the VSS rail along y 10277-10296; a line y 10224-10248 ends at x 12862).
   Views to start from: `c_top.png` (3.2x, x 12790-12990, y 9985-10275), `t3.png`, `t4.png`.
   Draw the three lines x 12815, 12860, 12902 and the two rails once the contacts are placed.
2. **Where `nb` acts** (C4) and whether `u` is node A: 12610-12800 x 10005-10100.
3. **Load 1 and its node** (B2), the corner B4 and the tab B3 in `mra_col2`: with the colour
   key of the third run (bright = channel) a profile along the g1 poly's horizontal run
   (y 10188-10205, x 12175-12300) and one down x 12213 will say whether g1 is a gate there.
   `m` still has no pull-up: this is where it should be.
4. **Net `z`** (C2): follow the strip y 9957-9969 for a branch.
5. `gb` and `d2` (C3); the foot of the `gb` poly at 12718-12750 x 10185-10207.
6. The second `ck_a` route into L3 and the `ck_b` join of the line x 12902, at the bottom end
   (y 16940-17000), at tracing zoom; the top ends of L1 and L2 (they are not seen above
   y 7310: do they end inside r0?).
7. The wiring channel x 13040-13375 (second-run notes below), the routing channels
   (y 9182-9435 etc.) and the six-line poly bus in the first one; A1.

Wiring channel, from the second run: seven vertical metal lines
  at centres 13087, 13130, 13174, 13217, 13261, 13304, 13348 (16-20 wide, pitch 43.5), which
  start and stop at different rows. Low-zoom mosaics of all 19 rows (`bm1.png`..`bm3.png`,
  0.45x) show contacts or jogs on the lines only in r0, r3, r4, r10, r14, r15, r16, r17 and
  r18, at about (13263,7274) (13129,7363) (13129,7429) (13214,7463) (13207,7534) (13300,7578)
  in r0; (13096,8705) (13092,8836) in r3; (13340,9658) in r4; (13129,12567) and a staircase
  down to (13347,12825) in r10; (13092,14856) in r14; (13129,15232) in r15; (13092,15558)
  (13174,15558) in r16; (13129,16404) in r17; several in r18. In the other rows the lines
  run straight. Each row also sends poly lines under the channel: in r5 the n1 line
  (y 9910-9935) ends at x 13155 between two channel lines with no contact seen, and a
  diagonal poly from (13035-13085,10390) (the n1 line of r6) runs up to (13315,10170), up
  between two lines to y 10035 and leaves at (13375,9975). `tools/mra_bus.py` lists the line
  centres and per-row anomalies, but its numbers are dominated by the poly underneath and
  did not identify taps. Which row drives which line was not established.
- The routing channels (y 9182-9435 etc.) and what the six-line poly bus in the first one
  connects; whether the top rows of the groups have a line in the place of `m` of the row above.
- Above the top row (y 7130-7265) and below the bottom row (y 16945-17050): three
  horizontal poly lines at y 7155, 7205 and the row's own top lines; not traced.

## Corrections (coordinator, from the handoff of `eof` run 73, 2026-11-29)

- L3 of the horizontal counter (then an open join, old name `ck_a_u`, "believed `ck_a`"; the column `mra_col4`'s "second pull-down of `na`" and the
  table's "L3 = `ck_a` (second route)"): the poly behind the contact (12631,16954) was followed by `trunks` to the bus
  line y 18455-18480 at (12740,18471), which is the output of the clock gate row's g6, and g6 is not on line A
  (`notes/blocks/eof.md`, "Run 73", piece `g56`; review round 88). **Believed `ck_g6`** = NOT `ck_g5` = `eof_w17734`
  buffered twice: high outside reset only in the character of the latched R0 match, so `hc`'s masters are loaded
  with 0 in the character after that match (a synchronous clear at the end of the scan line), not part of the clocking.
  "As extracted: `na = NOT ck_a`" is to be read with the old name `ck_a_u` for `ck_a`. Believed until `eof` run 74 draws the column
  x 12728-12748; the label's rename to `ck_g6_u` is proposed for the refresh.

## Corrections (coordinator, from the handoff of `eof` run 74, 2026-11-30)

- The correction of 2026-11-29 above ("**Believed `ck_g6`** ... Believed until `eof` run 74 draws the column x 12728-12748;
  the label's rename to `ck_g6_u` is proposed"): the column is drawn (`notes/blocks/eof.md`, "Run 74", piece `l3h`; review
  round 89, no finding that changes a connection), so "believed" goes: **L3 of rows r11-r18 is `ck_g6`**, on a firm wire.
  The poly behind the contact at the foot of L3 (centre (12634,16952), not (12631,16954)) runs east along y 16952 and
  south on x 12733-12756 under 32 metals of the bottom bus field, with no tap, to the end pad of the clock gate row's bus
  line (contact (12739,18470)), which is g6's output and is on neither phase line. The label's rename is onto `ck_g6`
  (the refresh of 2026-11-30), not `ck_g6_u`.
- So, in the body: "L3 (believed `ck_a`)" in the `na` bullet, "As extracted: `na = NOT ck_a`", the lines' table ("`ck_a` by
  `trunks.md` (second route, not drawn there)"), "L3 = `ck_a` (second route) ... identity by position at the bottom end
  only", "`ck_a` pull-down of `na`" and the three-counter table's "trunks' notes take the poly behind it for a second
  `ck_a` route (seen at 0.9x only)" are all to be read with `ck_g6` for `ck_a`: `na` (`hc#_nx_g`) = NOR(`ck_g6`,
  `hc#_nx_n`) for all eight bits. It is a clear term, not part of the clocking: `ck_g6` = NOT `rst_lat`, high outside
  reset only while the latched R0 match is high, so `hc`'s masters are loaded with 0 in the character after the one in
  which the count matched R0 (marked for what the line carries: `rst_a_n`'s tie, `h_eq_r0`'s sense on a match, this
  cell's own uncertain items). `rc_l3` and `hsw_l3`, the same line of the other two counters, are still open ends.
- Two Re-read items for this block's lines L1-L3 (master list): **R63**, L3's thin metal is drawn plain over the
  buried-contact box of each row's cell, where the metal shots are dark for about 39 px (at the last row's box
  (12579-12601, 16795-16827) and at row hc1's copy; trap 27: each such stretch is `?M`); **R64**, the lines are drawn
  straight at their x in a row's body while the metal steps 22-25 px east in the top 100 px of every row and below the
  last row, so that at the array's foot the drawn L3 lies for 90 px (y 16850-16940) on bare ground between the real L2
  and the real L3 (trap 33). `eof`'s piece `l3h` draws the real metal from the pad up onto the drawn line at
  y 16800-16844; `trace/mra.txt` is not changed.

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- The correction of 2026-11-30 above ("`rc_l3` and `hsw_l3` ... are still open ends"), the lines' table (row L3,
  columns r4-r10 and r0-r3), the bullet "L3: r0-r3 continues north" and "`hsw_l3`: leaves north past y 7130": both
  lines have their drivers now, drawn by `eof` (`notes/blocks/eof.md`, "Run 75" and "Run 76").
- **L3 of the row counter's rows r4-r10 is `rc_l3` = NOT `tl4_w3113`** (run 75, piece `rcl3`; firm for the wire and
  the equation). This block's metal along y 13005 runs on west of x 11640 to a corner (11592,13007), 1,560 px south on
  the track x 11592 to a pad with a contact (11591,14567), by a poly row y 14557-14576 west under the bus field (two
  rails, eighteen bus metals, no tap) and by line 1 (y 14350) of the bottom-centre 13-line bus onto `busl`'s row at
  (7550,14350), the output of `tl5`'s strong inverter. So `rc#_nx_g` = NOR(`rc_l3`, `rc#_nx_n`) for the seven bits
  (marked by this cell's own uncertain items): a clear term, as `ck_g6` is for `hc`.
- **L3 of the 4-bit counter's rows r0-r3 does not leave north**: above the step at y 7372-7384 the metal is
  x 12603-12615 (not x 12580-12594), turns east at y 7080-7092 and ends on a pad with a contact (12651,7083), the output
  of a two-inverter unit under the array's VSS rail x 12692-12806 that no package had drawn (run 76, piece `hswl3`;
  x 12560-12990, y 6850-7120): `wl_h0_n` = NOT `wl_h0`, `hsw_l3` = NOT `wl_h0_n` (both firm), each inverter's input
  carrying a large diffusion with no gate and no contact (believed capacitors: AMB-073). So `hsw#_nx_g` =
  NOR(`hsw#_nx_n`, `hsw_l3`): the 4-bit counter's masters are loaded with 0 while `wl_h0` is high (what `wl_h0` is, is
  open: `wl`'s band H0, no driver drawn). The lines' table is right about the x at the top ("T 12606-12615 | 12604-12616,
  continues up past y 7240").
- For R64: the top jog of L3 of rows r0-r3 is at y 7372-7384, so `trace/mra.txt`'s `M 12587,7130 y9196 w=14` lies on
  bare ground from y 7130 to y 7372 (it joins nothing there; `eof` draws the real metal and meets this line at the
  step) and should begin at y 7378. For R63: `rc#_nx_g`'s join to the line's foot is firm in the extraction where trap
  27 would mark it, for rows r4-r10 as for `hc`'s. `trace/mra.txt` is not changed but for two dated comments.
- Undrawn metal in the region of the unit, other packages' or supply: the plain box (12625-12685, 7102-7153); this
  array's VCC rail x 12408-12460 and VSS rail x 12065-12115 between y 6820 and their drawn ends at y 7265; the VSS rail
  x 12696-12744 between y 7140 and y 7265 (continuous in both chips, not drawn between).

## Corrections (coordinator, from the handoffs of `eof` runs 81-83 and `mra` run 5, 2026-11-30)

- The line x 12902 ("What it is has to be found there; if it is simply a supply or a clock, node `b` is the
  bootstrapped gate of the feedback device", in the section on the clock lines; the older Not done 6, "the `ck_b`
  join of the line x 12902"): found by `eof` run 81 (piece `gab`): `rst_cnt` = NOT `lc1_w7990` (firm), the output of
  gate 9 of the left-centre gate column, a copy of the reset: high while the RES and LPSTB pins are both low, low
  otherwise. It is neither a supply nor a clock, and not a per-character transfer line: `_m` and `_mb` are joined
  only in reset (run 5's listing of the cell has it so). AMB-017 is resolved; what `_mb` does outside reset is Not
  done 2 (AMB-002's update of 2026-11-30).
- Re-read item R9 is done (run 5's review); the lesson is trap 29's last paragraph and a new item, **R66** (loose
  ends on contact boxes between thin metals in the other arrays). For R8: line A's metal is dark for about 45 px at
  y 10102-10148 of each row, over the tongue's west end and the neck; no contact read, not examined for R8's
  question. For R64: run 5's E5 (line A at x 12287-12305 for y 10210-10270, line B at x 12333-12350 from y 10138).
- The scan line counter's line L3 is firm down to the cell since `eof` run 83 (`sl_l3` = NOT `rcs_u3288`, thin metal
  W drawn firm), so `sl#_nx_g` = NOR(`sl#_nx_n`, `sl_l3`) is marked by this cell's own `?` items alone (Not done 1),
  as `rc#_nx_g` and `hc#_nx_g` are but for R63.
- "`_q_buf` leaves each row east": by `mrach`'s notes (Not done, "the z stubs") the poly ends free about 12 px east
  of the rail in every row of the wiring channel. Not re-read; Not done 4 stands.
- Runs 1-4 of this block (629 transistors, 2026-11-15) have had no independent review; run 5's two rounds covered
  its own piece (said in the handoff; in the master list's `mra` (continue) row).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- The leads left for `ur` (its straps, its line A) are answered by `ur` run 2: neither carries a signal there; both of its counters' carry-ins are a
  constant 1 from loads of their own. `ur` run 6 read the thin line, L3 and line A over their boxes in its nine rows as here (R63 closed).
- Geometry: the cell `mra_thin` is drawn about 2 px west of its edge lines (`ur`'s review round 5).
- To look at in the rows here: whether any row's top arm (`D 12927,10004:12998,10107`) runs on east past x 12998, as it does in five rows of
  `ur` (R75).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The VCC trunk "not drawn beyond y 17100": drawn to the VCC band (`busb` run 1, 2026-12-17, piece `vt`).
- "Run 8", where it says `wr_r12`'s `?M` stays: firm since `regs` run 7 (2026-12-19; AMB-040).
- `r4_b0_q` and `r7_b0_q` are R4's and R7's bit 0 (`rdp2` run 2, 2026-12-19).

## Corrections (coordinator, from the handoffs of 2026-12-24)

- Geometry, not changed (`ur` run 7): at `ur`'s row sl0 the hole of the cell's contact `C 12068,10335` (`mra_chain`) is centred about
  (3261,10895), 5-6 px north of the placed contact (3261,10901), and the rail bulges west round it to x ~3242
  (`tools/textmap.py 3230 10850 3336 11012 3`; review round 6 there: (3262,10896)). Not measured in the master.
