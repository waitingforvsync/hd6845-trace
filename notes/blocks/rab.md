# rab: the five row address lines east of the central datapath (x 10510-15430, y 4300-6020)

Trace: `trace/rab.txt`; ports: `ports.d/rab.txt`. Run 1: serial work, 2026-11-16 (views
`cache/scratch/rax/ch1e_a.png`, `l6000.png`, `rae.png`, `ram1.png`, `ram2.png`, `ram3.png`;
overlay checks `chkA.png`, `chkB.png`). Run 2: 2026-12-23, the re-read at its own places
(Re-read items R13, R11, R18, R20).

## Status

Wiring only: five lines, `rax_o0`-`rax_o4`, from the east ends of the central datapath's channel 1
to the inputs of `ral`'s five latch cells. 18 contacts, no transistor, no `?` item, no new net.
Run 2 (2026-12-23) re-read every stretch at its own place: **every connection is as run 1 drew
it**; pads, contacts and centre lines were moved 2-10 px onto their measured places.
`tools/openports.py --prefix rab`: 10 ports, all joined, no open end.

## Not done

Nothing of `rab`'s own. Seen while here, in other packages' files (geometry only, not changed):

- `trace/ral.txt` / `trace/r9c.txt`: the poly column of `ra0_drv_in` under the four east legs is
  drawn x 14331-14349; its edge lines under the metals lie at x 14336 and x 14360
  (`tools/rab_run.py h 4636 13750 14850 --min 5`: bars 14333-14339 and 14356-14365 on all four).
- `ral`'s two rows of the same cross-under (`ral_stb` y 4241, `rst_cnt` y 4284) were read in the
  same table as `rab`'s five and run straight too (Run 2, piece C); they have had no review of
  their own in `ral`.

## Route (the same for all five)

| Stretch | Layer | Ends |
|---|---|---|
| the long lines of the central datapath's channel 1 (y 6000, 5956, 5913, 5870, 5826 for bits 0-4), east of x 10510 (bit 0) and x 10840 | poly | staircase of pads at (10980,6001), (11024,5958), (11067,5914), (11110,5870), (11154,5828) |
| north along x 10980, 11024, 11067, 11111, 11154 (1,300-1,700 px), the first three turning east at the top (y 4332, 4376, 4419) | metal | pads at (11155,4331), (11111,4374), (11155,4417), (11110,4461), (11154,4504) |
| east under the wide supply metal x 11280-11600 (rows y 4328, 4371, 4415, 4457, 4501) | poly | pads at (11655,4331), (11697,4375), (11655,4417), (11698,4461), (11655,4504) |
| east along y 4332, 4376, 4419, 4462, 4505 for 2,000 px, nested corner south at x 13822, 13779, 13736, 13692, 13648, east along y 4593, 4636, 4679, 4722 (bit 0 ends at the corner's foot) | metal | see below |

Ends (each the input of one of `ral`'s cells: a buried contact on the diffusion of the pass
transistor that `ral_stb` gates; the boxes and the polys beyond the ports are `ral`'s):

- **bit 0**: pad (13821,4504); poly east along y 4502, under `ral_stb`'s metal x 13862 without a
  contact, into the box (13988-14016, 4480-4510) of cell s0.
- **bit 1**: pad (14431,4592); poly north along x 14434, under `ral_stb`'s metal y 4548 without
  a contact, into the box (14422-14450, 4480-4510) of cell s1. The track y 4592 carries no metal
  from x 14437 to `ral`'s pad (14774,4592), where RA1's driver line begins: one track, two nets.
- **bit 2**: the metal y 4636 ends on `ral`'s pad (14864,4636); `ral`'s poly north to cell s2.
- **bit 3**: pad (15427,4677); `ral`'s poly north to cell s3.
- **bit 4**: plain metal at x 15250, where `rab`'s drawing stops; `ral` draws it on east to
  x 15862 and north to a pad (15860,4632), cell s4.

## Logic

None of its own. In the full extraction each `rax_o#` = NOT `ras_o#` (`rax`'s inverter, firm) is
the gate of two comparator slices of `cdp2` (R10's and R11's rows) and one channel end of `ral`'s
input pass transistor (gate `ral_stb`); nothing else drives it. So the lines carry the selected
row address east to the latches in front of the RA pad drivers (traced, by the extraction; what
`ral_stb` does is `ral`'s and `eof`'s).

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `rax_o0` | poly | (10510, 5990-6010) | in | channel line y 6000; `cdp2` draws it to x 10518 |
| `rax_o1`-`rax_o4` | poly | x 10840, y 5956, 5913, 5870, 5826 | in | channel lines; `cdp2` draws them to x 10850 |
| `rax_o0` | poly | (14000, 4493-4511) | out | into `ral`'s box, cell s0 |
| `rax_o1` | poly | (14425-14443, 4500) | out | into `ral`'s box, cell s1 |
| `rax_o2` | metal | (14870, 4630-4642) | out | on `ral`'s pad (14864,4636), cell s2 |
| `rax_o3` | poly | (15418-15436, 4660) | out | the pad (15427,4677); `ral`'s poly north, cell s3 |
| `rax_o4` | metal | (15250, 4716-4728) | out | `ral`'s metal on east, cell s4 |

`tools/ports.py --prefix rab`: no meeting within 40 px with a listed port (`ral` has no ports
file; `cdp2` lists none for these rows); `tools/openports.py --prefix rab`: all ten joined.

## Run 2 (2026-12-23 06:07 +0000): the re-read, piece by piece

Re-read items R13 (each poly hop or cross-under, each bundle across a block edge), R11 (followed
routes with a corner near a pad), R18 (direction at each end), R20 (contacts on thin metal).
Tools written for it: `tools/rab_cuts.py` (cuts across a bundle as one text table),
`tools/rab_run.py` (a straight thin metal: dark stretches of its body in both chips, bright metal
beside it in both chips). Images in `cache/scratch/rab/`.

**Piece A, the staircase at the channel's east end** (x 10500-11180, y 5800-6020).
`tools/rab_cuts.py v 5796 6030 3 10500 10540 10600 10700 10800 10850 10900 10940 10965 11000 11040 11085 11130`:
five rows at the same y (salmon interiors 5819-5833, 5862-5876, 5905-5919, 5949-5963, 5992-6006
at x 10800-10940) in every cut from x 10500 to their pads; each row is in the cuts west of its
own pad and in none east of it. `st_a.png` (2.4x, metal and clean): each row ends on its own
pad, open field east of the pads, the metal leaves each pad northwards. Each metal passes the
next row's pad at 11 px: `tools/textmap.py 10962 5928 11046 5982 3` and `11048 5840 11132 5894 3`
show the metal, its edge line, 9-12 px of bare ground and then the pad's ring, in both chips
(trap 16: separate).

**Piece B, the five metals north** (x 10980-11154, y 4332-6006). `tools/rab_run.py v X Y0 Y1`
on each (with `--thr 176 --min 13`: `tools/tl3_thin.py`'s test): no stretch dark in both chips;
with `--min 5`: bars of 7-12 px at a pitch of 43.5 px from y 4531 to y 5126 on all five (fourteen
poly rows of other nets crossing under, `cf.png`: a crossing field, the metals keep their width,
no pad: trap 15) and the channel rows' own edges from y 5811 on; none between y 5126 and y 5811.
No bright metal in both chips in the gaps between the lines or on the outer flanks, except the
three top arms, as drawn. Tops (`xw_m.png`, 4x, both metal shots): bit 0's and bit 1's arms come
in from the west on y 4332 and y 4376, bit 2's from its corner (11067,4419), bit 3's and bit 4's
metals from the south; bit 2's arm passes between the pads of bits 1 and 3 with ground on both
sides.

**Piece C, the cross-under** (x 11080-11720, y 4300-4525; R13).
`tools/rab_cuts.py v 4296 4530 3 11190 11225 11275 11310 11350 11400 11450 11500 11550 11590 11615 11625`
(the clean shot; the supply metal lies over x 11280-11600): five rows at the same y in all
twelve cuts, field (green, or pink at the metal's edges) between them in each; at 1 px their
interiors are y 4322-4333, 4365-4377, 4410-4419, 4451-4462, 4495-4506 at x 11330, 11450 and
11560 alike. Five rows enter, five leave, in the same order: **no row steps a track**. The same
table from y 4224 shows `ral`'s two rows (4235-4246, 4278-4289) straight too. Views:
`xu_all.png` (1.9x, three shots, the whole hop), `xw_m.png`, `xw_a.png` (west pads, 4x, four
shots), `xe_a.png`, `xe_b.png` (east pads, 4x, four shots): ten pads, each with one poly on one
side and one metal on the other; rows 1 and 3 pass between the pads of rows 0, 2 and 4 with a
pale strip of field on either side in chip 2's stripped shot. Two thin vertical metals of other
nets (x 11200, and `ral`'s `rst_cnt` on x 11243) cross the five rows between the west pads and the
supply metal: pass-overs. Each keeps its width; `tools/rab_run.py v 11200 4300 4530 --min 5` (and
`v 11243`) gives only the two 8-12 px bars of each row's edges; `tools/padring_hole.py --r 14` at
the ten crossings finds no hole in the clean shot under either metal (its "bright centre" there is
the metal between a row's two edge bars: trap 45). The dark rings the clean shot shows on each row
at x 11210-11230 lie in the 28 px gap between the two metals (trap 2) and are in neither metal shot.

**Piece D, the metals east and the nested corner** (x 11645-15432, y 4332-4722).
`tools/rab_run.py h Y X0 X1` on the five runs y 4332-4505 (x 11680-13800 and shorter) and
`v` on the corner's five legs: no dark stretch of 5 px or more in both chips on the runs (plain
field under them), none of 13 px on the legs; no flank metal in both chips. `nc.png` (2.7x): five
nested L's, pink field under them in the clean shot. The four east legs y 4593-4722: bars only
where poly columns of other nets cross under (x 14336/14360 on all four; x 15203/15226 on bits 3
and 4; x 15290/15314 and 15334/15356 on bit 3), each without a pad (`e1.png`, `e3.png`).

**Piece E, the ends** (R18, R20). `tools/padring_hole.py` on all eighteen contacts: each has the
enclosed bright centre in both metal shots and the hole in the clean shot, except (11111,4374),
whose centre chip 2 shows dull (a blemish; chip 1 and the clean shot have it, and `xw_a.png` the
pitted box in chip 2's stripped shot). No contact of the file was taken from a dark stretch.
End pads looked at all round (`e0.png`, `e0b.png`, `e1.png`, `e2.png`, `e3.png`): one poly and
one metal each. Direction: as run 1 wrote it (driven from the west; see Logic).

Geometry moved in run 2 (no connection changed): the eighteen contacts and pads onto their
measured centres (up to 10 px: (11015,5955) to (11024,5958)); the north metals to x 10980, 11024,
11067, 11111, 11154; the cross-under rows to y 4328, 4371, 4415, 4457, 4501; bit 3's east metal
from y 4456 to y 4462 and bit 4's from y 4501 to y 4505; bit 4's corner leg from x 13644 to
x 13648; bit 1's end poly from x 14430 to x 14434. `tools/t.sh rab sameconn.py 66be13b2` and
`.venv/bin/python tools/sameconn.py 66be13b2`: both end `connections identical`.

## How sure

- Run 1: metal from `tools/follow.py`, corners and pads on 1.8-2x views, the cross-under from one
  1.8x view. Run 2 replaced each of these readings with the measurements above; no route of the
  file rests on the follower any more.
- `trace/cdp2.txt` had line 6000 ending at x 10518 beside s7's track; it goes on east
  (clean shot at 2.9x, run 1; the cut table of piece A, run 2).

## Ambiguities

None in `rab`'s own geometry. One point at its edge, in `ral`'s file: that the end polys of bits 0
and 1 enter `ral`'s buried-contact boxes ((13988-14016, 4480-4510) and (14422-14450, 4480-4510)) was
looked at by the reviewer of run 2 at 6x and in 2 px profiles and is "consistent with entry, no
more": one dark band between poly and box with no ground colour in it, the box's outer line weaker
on the poly's rows at bit 0; chip 2's stripped shot says nothing at bit 1 (trap 46: a narrow band
alone does not make a join). The boxes are `ral`'s, drawn firm there from 5-copy mosaics at 4x;
working assumption: joined, as `ral` draws it. What would settle it: `ral`'s own re-read of its
five input boxes with a certain two-net junction of the cell as the control.

## Review

Run 1 had no independent review.

**Round 1** (full review, 2026-12-23, one fresh agent on Fable 5.2; run 2's five pieces A-E, which
are the whole file; images in `cache/scratch/rab/review-1/`, 31 of them). Told to suspect: a row
stepping a track under the supply metal (piece C, read from a text table and a 1.9x view), rows 1
and 3 touching the pads they pass, a contact of the thin metals x 11200 and x 11243 on a row; a
row changing track at `cdp2`'s edge and a metal touching the pad it passes at 11 px (A); a tap in
the crossing field, two metals end to end, an arm (B); the nesting order and a pad in mid-run or at
the poly columns under the east legs (D); bit 1's end and the gap on its track, bit 2's end, bit
0's poly to the box, anything else leaving an end pad (E); the moved geometry.

What it checked: A at 2.7x and 4x in four shots, cuts in 15 columns, `tools/px.py` rows through the
four passings (open poly between metal and pad in both chips), no hole at the ten crossings of
rows under other bits' metals; B on three views with text maps at the three unusual spots, bit 2's
arm with bare ground on both sides at seven columns in both chips; C at 4x under the supply metal
and in cuts every 20 px from x 11300 to x 11600 in the clean shot and in chip 1's metal shot (seven
rows, `ral`'s two included, at the same y throughout), both pad groups at 5x, no hole under x 11200
or x 11243 on any row (control: the pad (11241,4287) on `ral`'s row); D on four views, the nesting
as drawn, no hole at x 14348, 15214, 15302, 15345; E on six views, no metal on y 4592 from x 14436
to x 14773, no contact under `ral_stb` at (13862,4502) or (14434,4548), nothing else leaving any
pad; the extraction (bit n reaches `ral`'s cell sn); all eighteen contacts, the rows and the centre
lines within 2 px of the features.

Findings: none. One remark, geometry only, nothing changed: the metals are drawn 12 px wide, which
is their bright body (12-14 px); their edge lines lie about 22 px apart (the file draws thin metal
by its body, as the rest of the trace does). Could not check: the entry of bit 0's and bit 1's
polys into `ral`'s boxes (Ambiguities, above); chip 2's stripped shot under the supply metal
(fringes: piece C rests on the clean shot and chip 1's metal shot); `tools/unsure.py` was not run
(the file has no `?` item).

Round 1 (at 25f1cc94): no findings.
