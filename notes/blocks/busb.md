# busb: the bottom bus field

Region 6500-13300 x 17000-18600 (and the VCC band's lower half at its east end, 13045-13300 x 18600-18670).
Trace: `trace/busb.txt`. Run 1: Matt Godbolt's session (Claude Fable 5.2), 2026-12-17 18:06 -0600.

The field's signal wiring was drawn before this package opened, by the packages whose wires cross it (`regs`,
`eof`, `trunks`, `tl4`, `bl0`, `bc2`, `bc3`, `bc4`, `cdp4`, `wrs`, `bd1`), and the logic in its north part by
`bc3`, `bc4`, `bl0` and `eof`. This file holds what they left.

## Status

Run 1 (Matt Godbolt's session, Claude Fable 5.2; 2026-12-17 18:06 -0600): the survey of the region and the four things it found
undrawn, all of them supply: no transistor, no signal net, one contact. Reviewed (round 1, full: no findings).

- **Piece `vt`**: the VCC trunk x 12893-12981 from `mra`'s rail foot (y 17100) south over the field's poly rows
  to the VCC band (y 18517). Plain metal, no contact on the way. The supply of the mid-right array's rails comes
  up this trunk from the band.
- **Piece `bw`**: the top 63 px of the VCC band under the bottom bus, x 6940-7545, between `bl1`'s, `eof`'s and
  `bc2`'s pieces.
- **Piece `s6912`**: a diffusion strip x 6901-6920 on VCC: a box with a metal contact (6909,18559) under the
  band, north under the eleven bus metals to a free end at y 18030. Nothing crosses it and nothing is at its
  end: a stub.
- **Piece `be`**: the VCC band east of `clock`'s piece (x 13050), to the region's edge x 13300, where it runs on.

## Not done

Nothing undrawn was found in the region (the cuts and views the claim rests on are listed under Inventory).
Left, none of it this package's own tracing:

- The VCC band east of x 13300 (port; metal seen to about x 13640 at y 18560): `busc`'s and `padring`'s ground.
- `eof`'s rail x 9640-9686 (`trace/eof.txt` line 7771) is about 70 px wide (x 9640-9710) at y 17200-17290,
  round its contact (9664,17275): geometry only, not changed here.
- The uncertain items of other packages inside the region (load ties under thin metals in `bc3`'s and `bc4`'s
  parts, `eof`'s box (11835-11875, 18343-18385)) are theirs.

## Inventory

The survey (run 1), every trace file loaded:

- `tools/busl_mdrawn.py v X 17000 18600` for X = 6525 to 13275 in steps of 125, and `h Y 6500 13300` for
  Y = 17025 to 18575 in steps of 75: the metals along each cut that pass the follower's test in both chips, with
  the item that draws each. Undrawn: the trunk (every row cut at x 12894-12980), the band's top at x 6970-7470
  (y 18525) and its east part (x 13044-13300), and scattered runs of 6-15 px that are bright ground or the edge
  of a drawn metal.
- `tools/bd1_audit.py X 17000 X+1700 18600` for X = 6500, 8200, 9900, 11600, list 2 (metal in both chips, 200 px2
  or more, over 6 px from any drawn metal): the same three, and two pieces at (9693-9706, 17217-17285): `eof`'s
  rail, wider there than drawn (Not done).
- Views at 0.57x of the whole region with every trace outlined, in the chip-2 metal shot and the clean shot, and
  the strip x 6480-7020, which no other package's region covers, at 1.15x in both: the diffusion strip of piece
  `s6912` is the one feature without an outline. The squiggles in the field x 6810-6990, y 17100-17950 are
  residue on chip 1's clean shot (plain ground in chip 2's metal shot).
- `tools/openports.py`: no open end in the region except `eof`'s `rst_lat` (10572,17690).
- The Queue row's leads that were already drawn: `clk_w`'s east branch (`eof`), the poly column x 6790-6812
  (`trunks`), the row y 17862 at the trunk hop (`eof`), the bus line y 18383 (`regs`).

These cuts are what "nothing undrawn" rests on (tracing guide, trap 40): thin dim metals do not pass the
follower's test, and the poly and diffusion of x 7000-11000 were taken from `bc3`'s and `bc2`'s surveys of
their parts, not searched again.

## Logic

None: supply metal and one diffusion on VCC.

### Piece `vt`: the VCC trunk

`M 12893,17095:12981,18522`. `mra` drew the rail x 12957 widened at its foot to x 12890-12978 and stopped at
y 17100 (its port).

- Edges: `tools/busl_mdrawn.py h Y 12780 13060` at Y = 17125, 17170, 17410, 17628, 17745, 18015, 18230, 18400,
  18470, 18495, 18505: metal from x 12893-12899 to x 12976-12981 at every one, in pieces where the rows' edge
  lines and blemishes cut it.
- One metal along its length: `tools/tl5_tracks.py v X 17040 18560` at X = 12903, 12935, 12970: the stretches
  without metal in both chips are 8-20 px each (the edge lines of the poly rows beneath, two per row), and no
  stretch of 20 px lies at the same y in two columns. Blots lie at different places in the two chips
  (`vt_c.png`, 2.3x, four shots, y 17930-18140).
- No contact: the rows are salmon across the trunk's width and the ground between them is pink at the trunk's
  edges and green in its middle (interference colours under wide metal, tracing guide trap 1), with no outlined
  box and no pits (`vt_a.png`, `vt_b.png`, 1.7x). The green stretches that `tl5_tracks.py` lists at x 12935
  (27-30 px, every 43 px) are that ground between the rows.
- At the foot the pad (13022,18469) of `trunks`' line x 13012-13032 stands 15 px east of the trunk and is not on
  it: `tools/px.py row 18465 12870 13040 3 metal,metal1`: metal to x 12981 in both chips, dark x 12984-12993,
  the pad's orange poly land x 12996-13004, then its ring (`ov_vt_s.png`, 2.9x, both metal shots).
- The trunk runs into the band with no line across it (`tl5_tracks.py v 12903` and `v 12970`: metal in both
  chips from y 18442 on; chip 1 alone dark at x 12935, y 18489-18516, a blot).

### Piece `bw`: the band's top part in the west

`M 6880,18517:7550,18585`. `bl1` drew the band to x 6940 (`M 4640,18517:6940,18732`), `eof` its part over the
row of `clk_w`'s driver from y 18580 (`M 6930,18580:7560,18732`), `bc2` the plane from x 7545. The north edge
line is at y 18517 (`tools/px.py col 7250 18500 18536 3 metal,metal1`: dark y 18515-18521, metal from 18524).
Under it only `clk_w`'s poly column x 6944-6962 (`eof`) and field; `bc3`'s VCC rail x 7470-7520 joins it from
the north (`ov_bw.png`, 1.75x, metal and clean shot). It is drawn from x 6880 so that the strip's contact has
its metal in this file. The olive bar with a dark outline at y 18490-18510, x 6960-7450, in the clean shot is
the 37 px gap between the last bus metal and the band (trap 2); both metal shots have plain ground there.

### Piece `s6912`: the diffusion strip

`D 6901,18030:6920,18545`, `D 6889,18536:6937,18587`, `C 6909,18559`.

- Diffusion, not poly (trap 39), against `clk_w`'s poly column 40 px east as the control. In an open gap,
  `tools/px.py row 18064 6890 6972 3 all`: strip 173/133/85 in chip 2's metal shot and 181/131/82 in chip 1's,
  column 164/122/46 and 157/95/43 (blue under 62, green under 108). Under a bus metal,
  `tools/px.py row 18084 6890 6972 2 acid1b`: strip tan 205/170/137, column salmon 223/175/122.
- One piece from y 18030 to the box: `tools/px.py col 6911 18020 18600 4 acid1b,metal`: tan under each of the
  eleven metals, a dark bar in each gap between two metals (trap 2), open colours in the 37 px gap north of the
  band (y 18492-18508), no line across it under any metal.
- Nothing crosses it: the eleven lines over it are metal there (bright yellow in the same profile; `trunks`' line y 18428 is blotted in chip 2 at this x and bright in chip 1:
  `tools/px.py col 6911 18414 18446 3 metal,metal1`), and
  `tools/busl_items.py 6898 18020 6926 18600` lists no poly.
- North end: the strip's rounded end at y 18028-18030, 5 px north of `clk_w`'s metal y 18035-18047, which
  passes over it with no ring and no hole (metal 217-224/185-188 across, clean shot tan 205-209/154-170; `st_n.png`,
  3.5x, four shots; `ov_n.png`, 4x). Field north of it in all four shots.
- South end: the strip widens into a box (6889-6937, 18536-18587) under the band, with a ring in both metal
  shots round a bright centre at (6909,18559) and pits in the clean shot's tan box (`st_s.png`, 3.5x, four shots;
  `ov_s.png`, 4x; column profile: ring y 18544-18552 and 18568-18572, olive hole y 18548-18564).

So it is a diffusion on VCC with one contact and nothing else on it. What it is for is not known (believed: a
leftover or a guard; it gates and feeds nothing).

### Piece `be`: the band's east part

`M 13045,18517:13300,18665`. `clock` drew its band to x 13050 ("extent approximate", from y 18512). The metal
runs on east unbroken (`be_a.png`, 1.75x; `ov_be.png`, 1.9x, metal and clean shot): north edge line y 18514-18520
and south edge line y 18664-18670 (`tools/px.py col 13160 18490 18536 3 metal,metal1` and `col 13160 18640 18690`).
Under it three of `trunks`' poly columns (x 12999-13035, 13084-13120, 13192-13212) and field; no box, no pits.
`tools/busl_mdrawn.py h 18560 12980 14600`: metal to about x 13640.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `vcc` | M | (13300, 18517-18665) | supply | the VCC band runs on east (metal seen to about x 13640 at y 18560) |

The trunk meets `mra`'s port (12890-12978, 17100) and `clock`'s band; the west band's piece lies between three
drawn pieces; the strip has no other end.

## Ambiguities

None.

## Review

**Round 1** (full review, 2026-12-17 18:23 -0600; one fresh reviewer on Claude Fable 5.2; commit 619e12fa; images in
`cache/scratch/busb/review-1/`). Pieces: `vt`, `bw`, `s6912`, `be`, one batch.

Told to suspect: for `s6912`, diffusion or poly, the north end under `clk_w`'s metal, whether one of the eleven
lines over it is poly there (the one dark in chip 2 at y 18418-18438), whether the strip is one piece, the contact;
for `vt`, a contact hidden on the trunk, the foot beside the pad (13022,18469), the two junctions; for `bw` and
`be`, that they are plain band with nothing in contact from below.

Checked, and found as drawn:

- `s6912`: diffusion (open gap y 18064: blue 84 and 79 in the two metal shots against 39-51 for the poly column;
  under the metal y 18084: tan 205/170/137 against salmon 223/175/122); into the box with no boundary (5x, four
  shots). North end free: `px.py row 18041` under `clk_w`'s metal reads like row 18084 under the next metal in the
  clean shot and in chip 1's fringed shot, no hole where the pad (6950,18038) has one, the metal keeps its width,
  field north of it and towards the pad (5x). Nothing crosses it: columns at x 6889 and x 6931 are pink field
  under all eleven metals and open ground in every gap. The dark stretch y 18422-18431 is chip 2's alone (chip 1
  bright, plain diffusion in all three stripped shots). The contact: ring in both metal shots, pits in the clean
  shot and in chip 2's stripped shot.
- `vt`: one metal from the rail foot to the band, no line across at either junction (`textmap.py`; 2.5x, three
  shots); no metal bridges the gap on either side of the trunk at any y in either chip (the reviewer's own
  script); the foot pad is separate (27 px between the metals, open orange poly between: `px.py row 18469`); no
  contact (no ring in either chip; the largest dark spot common to both chips is 41 px2 and is two different
  blots; the ground between the rows fades from pink to green with no outline).
- `bw`, `be`: band continuous with its neighbours, edges as drawn (3.9x and 2.5x), no ring or hole beneath; the
  port's metal runs on to x 13440 at least. Under `be` the column x 13192-13212 is stained in the clean shot at
  y 18520-18570: solid in chip 1's fringed shot, no ring or widening in chip 2's metal shot.
- Nothing undrawn found: eight views at 0.8x of the whole region with every trace outlined, two at 1.6x east of
  the trunk, edge-line cuts along eleven open gap rows (y 18062-18500); the blobs looked at are residue on chip 1.
- Full extraction: 0 errors, 0 warnings.

Not checked: the clean shot is stained over the poly rows under the trunk's east half (y 17853-18436, x
12940-12990), so "no contact" there rests on both metal shots and chip 1's fringed shot; chip 2's stripped shot
shows only fringes under the trunk and the band; the logic in the north of the region was seen at 0.8x only; no
horizontal feature was cut-tested above y 18000; thin dim metals were covered by views only.

Findings: none.

Round 1: no findings.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The band "runs on east of the region": it turns north-east as a 45 degree metal into `inrow`'s VCC band (`padring` run 7, 2026-12-19).
