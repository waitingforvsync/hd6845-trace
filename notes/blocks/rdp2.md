# rdp2: right datapath, middle rows

Region: x 13350-16950, y 8100-10700. Trace: `trace/rdp2.txt` (`@requires rdp3`).
Scratch: `cache/scratch/rdp2/`. Own tools: `tools/rdp2_r6.py` (run 4), `tools/rdp2_stripy.py` (runs 3 and 5) and
`tools/rdp2_stripcheck.py` (run 5); `tools/rdp3_cmp.py` and `tools/rdp3_strips.py` did the comparing and line
following in run 1.

**Slice tags and array columns.** Tags are rdp3's: s0..s7 from the left, pitch 390. The
cells of slice sK lie between the VSS rail at x 13783 + 390 K (left edge; the slice's own
pull-downs use the land under this rail) and the one at x 14174 + 390 K. Taking a column's
rail to be the one at its left edge, **sK = column c(K-1)**: s1..s7 are c0..c6 (rails
x 14174..16516), **s0 lies one pitch left of c0** (rail x 13783), and c7 (rail x 16906,
the ninth rail) has no cells in the rows traced here.
The **upper array** (y 8048-9080) has seven slices one place further left: tag `sm1`
(cells between the rails x 13393 and 13783, two pitches left of c0), then s0..s5 at the
same x as the lower array's s0..s5 (so its columns are c-2..c4).
Believed bit order of the lower array (see Logic, comparator D): s1..s7 = bits 0..6,
s0 = bit 7, i.e. column cN = bit N and bit 7 sits left of c0. The upper array's bit
order is not known. (Since `bust`: `sm1` is bit 0, s0..s5 bits 1..6; the tags in the trace are `r4_b0`..`r4_b6`.)

## Status

As of 2026-12-24 12:30 -0600 (run 6; Claude Fable 5.2). **The region is drawn: nothing known
undrawn, and no re-read item is left open for this file. `trace/rdp2.txt` has two uncertain items: a probable contact
that decides no connection (`?C 13693,7432`), and the buried contact of comparator D's exit (`?B`, AMB-1: the join of
`h_eq_r0half`'s strip to its wire is the adopted reading).**

- **Lower array** (run 1, 2026-11-15): register row RC = **R0**; comparator C (`h_eq_r0`) and comparator D
  (`h_eq_r0half`: the counter against R0 shifted one bit) above it; both match lines out to the left bundle.
- **Upper array** (run 1): register row RE = **R4** with comparator E (`rc_eq_r4`); register row RF = **R6** (its
  comparator is `rdp1`'s). Slice `sm1` is bit 0 (the data lines carry `db_b0`..`db_b6`). 311 transistors in this file.
- **The routing zone, the s0 column and the left bundle** are other packages' (`ucz`, `bust`, `mrach`, `eof`, `r3d`, `rdp1`)
  but for this file's own wires there (Inventory).
- **Run 2** (reviewed, round 1): the nest at the west end of the routing zone (x 13420-13975, y 9070-9460); `r4_b0_q` and
  `r7_b0_q` are the outputs of two bit-0 latches; the thin through line x 13714 is `r7_b0_q`. With `TRACE=rdp2` alone the
  extraction reports one error ("contact at 13693,7432: nothing under it": the piece lies on `rdp1`'s cell instance) and
  17 warnings; the full extraction has none.
- **Run 3** (re-read item R5; reviewed, round 2; no connection changed): this file's wires in the left bundle and in the
  routing zone, as drawn; comparator D's exit box is `?B` since (AMB-1).
- **Run 4** (re-read items R6 and R73; reviewed, round 3; no connection changed): every line this file draws at full
  length through the arrays' rows is one metal, with no arm, pad or contact that its copies lack; comparator E's seven
  T2 pieces redrawn to their real length (y 8377-9067; floating metal).
- **Run 5** (re-read items R95, R74, R66, R71, R15; "Run 5"; no connection changed): the three match strips are drawn
  as pieces (between the cells, and a raised piece with a diagonal step in the slice that holds the load), as `rdp1`'s
  are; the upper array's two exits cross the rail x 13393 straight; the four free poly ends of the cell `rdp2_xor` are
  free; the three right-end VSS lands of the lower array are read at 4.2x (AMB-2 closed); the Inventory says what is
  drawn now. Run 1's arrays themselves were never reviewed as a package (Not done 1).
- **Run 6** (re-read item R11; "Run 6"; no connection and no geometry changed): the 24 contacts that
  `tools/padjoin.py --file rdp2` lists (one metal item covers, another grazes) are as drawn: the nine VSS rails across
  y 10700, `r0_b7_q`'s end pad, the data lines through the cells' contacts at y 9052 and y 8293, and `r4_b0`'s strap
  run on south to its pad.

## Inventory

Per slice sK (x for s2; add 390 per slice), as in rdp3: VSS rail 14565, bus 14626, T2
track 14673, c track 14712, VCC rail 14772, strap track 14886 (in s7 a through line,
x 16838).

| y | What |
|---|---|
| 8048-8318 | **register row RF**, slices sm1, s0..s5: `rdp3_lat` upside down; strobe poly y 8285-8313 |
| 8318-8415 | gap: RF's strobe going west (y 8287-8303), comparator E's exit line (y 8331-8347), rounded top ends of the T2 pieces (y 8377) |
| 8415-8806 | **comparator E**, slices sm1, s0..s5: `rdp3_mpd1` (sm1, with the load) / `rdp3_mpd` at y 8415-8544, `rdp2_xor` at y 8544-8806 |
| 8807-9077 | **register row RE = R4**, same slices: `rdp3_lat` upside down; strobe poly y 9044-9072 |
| 9080-9560 | routing zone (rewritten 2026-12-23, run 5, re-read item R15: run 1 had seen it at 0.35x). Other packages' wires: `ucz` (the row counter's lines `rc0`-`rc6` to the upper array's c tracks, whose south ends are contacts at y 9164 (b0), 9101 (b1), 9360 (b2), 9273 (b3), 9230 (b4), 9187 (b5), 9143 (b6): `ucz.md`; run 1's "track scan ends" were wrong), `bust` (the data lines), `mrach`, `eof`, `r3d`, `rdp1`. This file's: R0 bit 7's row (y 9480-9494), comparator D's exit (y 9523-9541), R4's strobe column (x 13385-13403), the nest at the west end ("Run 2"), the rails ("Run 2", "Run 3") |
| 9563-9954 | **comparator D**, slices s1..s7: `rdp3_mpd1` (s1, with the load) / `rdp3_mpd` at y 9563-9692, `rdp2_xor` at y 9692-9954 |
| 9440-10084, x 13800-14180 | s0 has no comparator D cell: routing column. This file's: comparator D's exit column (x 13950-13963) and comparator C's exit row (y 10001-10020), s0's T2 metal x 13891 (y 9694-10546) with its pad (13910,9708) and the poly north from it (`r0_b7_q`). The rest is `ucz`'s and `bust`'s; the metal on x 13890 north of that pad is another wire, which begins at the foot of `rc1`'s pad (13932,9231) (`ucz.md`) |
| 9954-10084 | gap: T2 top contacts (y 10010) and poly bars to the XORs of comparator D; exit line of comparator C (y 10000-10021, s0) |
| 10084-10475 | **comparator C**, slices s0..s7: `rdp3_mpd1` (s0, with the load) / `rdp3_mpd` at y 10084-10213, `rdp2_xor` at y 10213-10475 |
| 10475-10564 | gap: q of RC up into the XORs, bar and contact to the T2 track (y 10529) |
| 10564-10834 | **register row RC = R0**: `rdp3_lat` upside down, eight copies; strobe poly y 10801-10829 |

Left of the lower array, x 13348-13782: the bundle L0..L8 (x 13348 + 43.4 k), continued
from rdp3. At y 10300 (run 3; `.venv/bin/python tools/trunks_cross.py h 10300 13320 13830 M`): L0 x 13348
`h_eq_r0half`, L1 x 13391 `wr_r4`, L2 x 13434 `h_eq_r0` (this file's, each from its pad down to y 10700: "Run 3");
x 13478 `h_eq_r2`, 13514 `rc0`, 13563 `rc1`, 13607 `rc2`, 13693 `rc3` (`ucz`'s) and x 13650 `rc_eq_r4` (`eof`'s).
Higher up, the metal on x 13650 from the contact (13647,9445) to the contact (13652,9750) is `rc6` (`ucz.md`; run 1
had taken it for a piece of L7). The upper array's leftmost VSS rail (x 13393, 56 wide) ends at y 9275; the thin
track below it on the same x is L1.

Upper array, x per slice (sm1; add 390 per slice): VSS rail 13393, data line 13455, T2
piece 13501, c track 13541, VCC rail 13600, strap track 13714 (in sm1 a through line).
Right of the upper array, x 16160-16950, y 8100-9440: vertical metal lines, all drawn by `r3d`, `bust` and
`rdp1` (the coordinator's correction of 2026-12-17, at the end of this file).

## Logic

### Row RC = R0 (traced)

`@inst rdp3_lat` at dx -781, -391, 0, 390, 780, 1170, 1561, 1951, dy -2456 (rdp3's mirror
and rotation). Compared copy by copy with row RB (`rdp3_cmp`, offset 0,-757): identical
except the top edge, where q leaves. Per bit, as rdp3: `a <- bus` while the strobe is
high, `n2 = NOT a`, `q = NOT n2`, weak hold device q -> a. q is in the sense of the bus.

- Bus lines `db_b7..s7` (one contact per cell, y 10809). s0's bus line ends at the
  top of its RC cell (y 10567); the others run on north through both comparators with no
  contact.
- **Strobe: `wr_r0`, so RC is R0.** The row poly runs west under the first
  VSS rail to a pad with a contact at (13690,10815) on bundle track L8 (x 13694), metal
  south. Followed outside the region: L8 straight to y 12400, there one step left onto
  x 13652 (both metal shots, `jog.png`: the three tracks L6, L7, L8 each step one place
  left at y 12310, 12355, 12400), straight on to the contact at (13652,15000)
  (`l8_a.png`, `l8_b.png`, `l8_c.png`), which sel and bd1 give as `wr_r0`. rdp3's run 3
  found the same independently and draws pad, contact and track (its file names the net).
  By the same staircase RB's strobe (contact 13648,11571 on x 13652) lands on x 13608 =
  `wr_r2`: rdp3's earlier "RB = R0" came from a track scan that bridged the 25 px
  between the two steps.

### XOR cell `rdp2_xor` (rdp3's cell, traced there)

Text copy of `rdp3_xor` less its metal piece on the T2 track, which is absent in
comparator D and in s1 of comparator C and is a real wire elsewhere in C. Master at
comparator C, slice s2.

```
nor = NOR(c, q)          x = NOT(nor + c.q) = c XOR q
```

c from the slice's c track (contacts at y 10244 and 10429 in C; 9723 and 9908 in D); q in
poly from below at x 14879-14901 (s2).

### Comparator C (traced): c = R0

```
r0c_bK_x = c_sK XOR R0_sK        K = 0..7
h_eq_r0   = NOR(r0c_b7_x .. r0c_b6_x)      high when the eight c lines equal R0
```

- The cells are band A's moved by (dx,-1692/-1691); all eight XORs and the seven plain
  pull-downs compared with the median of bands A, C, D by `rdp3_cmp`: no difference
  except where a metal line is missing (s1 has no T2 track, s0 no bus line here).
- The load of the eq line (`rdp3_mpd1`) is in **s0** (rdp3's bands have it in s1).
- q of each RC cell comes up in poly through the 89 px gap (x 14879-14901, y 10500-10600)
  into the XOR.
- eq strip: diffusion, x 13768-16927, y 10084-10107 between the cells (one rectangle y 10084-10106 until
  2026-12-23; drawn in pieces since: "Run 5", piece `strips`). **Exit** (`eqc_left.png`,
  `c_s0_top.png`, `eqc_tab.png`): a tab comes up at x 13924-13946, buried contact
  (13922-13948 x 10052-10074) onto poly that goes up to y 10000-10021 and west under the
  first VSS rail and the bundle to a pad with a contact at (13434,10012) on **track L2**;
  metal south. rdp3 draws L2 on from y 10700 as `h_eq_r0` (jog onto L1 at y 12486, bd1's
  k7 at y 13480).

### Comparator D (traced): c against R0 shifted one slice

```
r0hc_sK_x = c_sK XOR R0_s(K+1)    K = 1..6
r0hc_s7_x = c_s7 XOR R0_s0
h_eq_r0half   = NOR(r0hc_s1_x .. r0hc_s7_x)
```

- Seven slices, s1..s7; cells are band A's moved by (dx,-2213/-2212), compared as above:
  differences only on the T2 and c track columns, where the metal is absent.
- The load of the eq line is in s1. Right end as in rdp3's bands (VSS lands under the
  ninth rail; seen at 1.3x and 2x).
- **Where q comes from** (`gap1_s2.png`, `gap2_s2.png`, `bar1_*.png`, `bar2_*.png`,
  `ov_mid.png`): in the gap under comparator C a poly bar (y 10520-10538) takes q of RC
  left to a pad with a contact (y 10529) on the slice's T2 track. The track runs up
  through comparator C and ends on a contact at y 10010; from that pad a poly bar
  (y 10001-10019) runs left, under the VSS rail, and turns up into the q input of the
  XOR of the slice to the **left**. Slices s2..s7 have this; s1 has no T2 track and no
  bar (R0_s1 goes only to comparator C).
- **s0's bit goes round the array** (`s0_d.png`, `t2s0_top.png`, `q0_strips_*.png`,
  `hq_0..2.png`, `east2a/b.png`, `ov_right.png`): s0's T2 track runs on up to a pad at
  (13910,9708); poly north (x 13911-13924) to y 9480, east along y 9480-9494 under every
  rail and track of the array, south at x 16946-16964 (right of the ninth rail) to
  y 10020, west along y 10000-10020 under the ninth rail into the q input of s7's XOR.
- eq strip: diffusion, x 14158-16926, y 9563-9587 between the cells (one rectangle y 9563-9585 until
  2026-12-23; drawn in pieces since: "Run 5", piece `strips`). **Exit** (`eqd_exit.png`,
  `eqd_tab.png`, `ov_s0s1.png`, `pads_l0l2.png`): in s1 a tab of the strip comes up into a
  buried-contact box (14308-14347 x 9518-9560) on the east end of a poly line: west along
  y 9523-9541 to x 13950, south (x 13950-13963) to y 9845, west along y 9828-9845 to a
  pad with a contact at (13346,9837) on **track L0**; metal south. rdp3 draws L0 on from
  y 10700 as `h_eq_r0half` (straight to y 12789, steps left to x 13307, leaves at 13307,12850).

Believed: the pairing is a one-bit shift, so the bits ascend s1, s2, .., s7, s0, and
`h_eq_r0half` is "c[6:0] = R0[7:1]", i.e. c = R0/2 with **bit 7 of c (slice s0) not
compared**. This fits the CPC document's "VSYNC on C0 = R0/2" for interlace and rdp3's
guess that the address register (slices s1..s5) takes D0..D4. If c is the horizontal
counter, `h_eq_r0` is end of line. Not traced: which slice is which data bit.

### Upper array: rows RE = R4 and RF, comparator E (traced)

All three rows are rdp3's cells unchanged, seven slices (sm1, s0..s5). Checked with
`rdp3_cmp` against row RB and band A: no difference except at the row ends; overlays
`ov_upmid.png`, `ov_upleft.png`, `up_right.png`, `ov_rf_right.png`.

```
RE:  a <- ubus_sK while wr_r4;  q = a (two inverters, hold device)
RF:  a <- ubus_sK while wr_r6;  q = a
r4c_sK_x = uc_sK XOR q(RE, K)        K = sm1, s0..s5
rc_eq_r4  = NOR(the seven x)              high when the seven uc lines equal RE
```

- **RE's strobe = track L1 = `wr_r4`, so RE is R4** (vertical total, 7 bits). At the
  foot of sm1's loop the row poly steps left and runs south under the VSS rail
  (x 13385-13403) to a pad with a contact at (13391,9311) just below the rail's end;
  thin metal south on L1, straight to y 10700 (`re_ld2.png`, `re_s_c.png`,
  `re_s_m.png`; the crossings at y 9650-9760 checked in both metal shots, `l1_x.png`).
  rdp3 follows L1 from there to `wr_r4`.
- RF's strobe: from the foot of sm1's loop the poly goes west along y 8287-8303 and
  leaves the region (`rf_ld.png`). Not identified. RF's q lines go up in poly into the
  comparator above it (rdp1).
- Comparator E's load is in sm1. Exit as comparator C's (`eqe_exit.png`): tab at
  x 13535-13557, buried contact, poly up and west along y 8331-8347 under the rail
  x 13393, out of the region. The c track of sm1 passes over the buried contact without
  touching it (rdp3 settled this for the same structure in its bands; in comparator C
  the box has no metal over it at all).
- Both registers hang on the same seven data lines `ubus_sK` and comparator E on
  the seven lines `uc_sK`; all of these go on north (RF's comparator) and south
  (routing zone), untraced. Believed: `uc` is the vertical (character row) counter and
  `rc_eq_r4` is "row counter = R4".
- sm1 has a thin through line on its strap track (x 13714), as s7 has in the lower
  array (x 16838).
- The T2 pieces of comparator E (a plain metal in each slice, no contact) run from y 8377 through the comparator and
  on through RE's latch row to y 9067 (2026-12-23, run 4, piece `up`; drawn to y 8839 until then).

## Run 2 (2026-12-19): the nest, and what drives `r4_b0_q` and `r7_b0_q`

Four pieces: two wires, the nest's supply metal, one re-read. No transistor; one uncertain item, added by the review (`?C 13693,7432`, piece `cc`). Full extraction:
2,518 nets (four joins), 5,401 transistors, 0 errors, 0 warnings. Views in `cache/scratch/rdp2/` (not in git);
every number below comes from a shared tool and can be re-run. Edge positions are the centres of the dark edge
lines; the shapes are drawn to their inside.

    cnt_bus_b (old name) = r4_b0_q        tc1_o2950 = NOT r4_b0_q      (the equation is tc1's, marked by tc1's items)
    cnt_bus_c (old name) = r7_b0_q        tc1_o4280 = NOT r7_b0_q      (the same)

`tools/unsure.py --names '^(r4_b0_q|r7_b0_q)$' (and the three old names)`: 0 nets joined only through
uncertain items. The names are gathered by `@alias` (canonical `r4_b0_q`, `r7_b0_q`); the renames are a refresh's.

### Piece `cb`: `r4_b0_q` is the output of R4's bit 0

Route, from `mrach`'s end (13425, y 9398-9414), all poly: row y 9395-9413 east to x 13578; riser x 13557-13578 up
to y 9352; step row y 9352-9370 east to x 13598; column x 13579-13598 north to y 9134, under the VSS band
(y 9273-9321) and the VCC metal (y 9134-9234); row y 9134-9153 east to a pad (13659-13690, 9129-9158); a contact
(13670,9143); metal x 13661-13679 north, over the strobe row of R4 (y 9044-9072), into the strap of the latch
`r4_b0` (the cell's strap, x 13641-13679, drawn to y 8975: load gate of inverter 1 to the output land, net `_q`).

- **The strap runs on south to the pad** (what makes the join). `tools/tl5_tracks.py v 13670 8940 9165`: no
  stretch of 20 px without metal in chip 2; without metal in both only bars of 8-9 px (edges beneath) and the pad's
  ring (y 9121-9139). `tools/px.py col 13670 8962 9000 2 metal,metal1,acid1b`: metal in both chips but for one bar
  y 8980-8988, the clean shot cream (protected) throughout. Control, the same column in R6's cell
  (`px.py col 13670 8203 8241 2 ...`): the strap ends at y 8209 and open poly follows (clean shot 94-143/47-115).
  View `padA_n.png` (4x).
- **The contact**: green hole in the clean shot (`tl5_tracks.py`: 9145 (16 px, -28)), ring and bright centre in
  the metal shot, the metal ends on it.
- **No other contact on the poly** (`tools/tl5_tracks.py v 13589 9130 9400`, `h 9143 13580 13660`,
  `h 9404 13420 13560`: no hole on the wire; the two hits at y 9372, 9390 lie south of the column's foot, on open
  field). It crosses `bust`'s metal x 13445-13459 and `ucz`'s x 13500-13528 plain, and lies under both supply metals.
- Edges: `px.py` cuts in the chip-2 stripped shot (rows y 9388, 9335, 9252; columns x 13480, 13545, 13568, 13592)
  and in the clean shot under the metals (row y 9215, column x 13625). View `nest_s4.png` (4x, both stripped shots).

### Piece `cc`: `r7_b0_q` is the output of R7's bit 0

Route, from `mrach`'s end (13425, y 9439-9455), poly: row y 9438-9457 east to x 13619; riser x 13601-13619 up to
y 9395; row y 9395-9413 east to x 13664; column x 13644-13664 north to y 9178 under both supply metals; row
y 9178-9196 east to x 13729; column x 13710-13729 north through a neck to a pad (13703-13734, 9086-9124); a contact
(13717,9103). The pad's metal is **the thin through line x 13714** (edge lines x 13705 and 13727), which runs north
as the latch cells' own track pieces through R4's row, comparator E and R6's row (run 1 drew it, `r7_b0_q`),
then over `rdp1`'s comparator of R6 (y 7557-8051, **undrawn until this run**) to the piece of R7's latch `r7_b0`
(y 7292-7557), where it ends (`tl5_tracks.py v 13714 5500 7600`: no metal in both from y 6456 to 7297).

- **In `r7_b0`'s cell a metal bridge joins the track to the cell's strap** (what makes the join; in `rdp1`'s
  region, drawn here as `M 13660,7381:13716,7399`). `px.py row 7390 13636 13740 4 metal,metal1,acid1b`: metal from
  x 13656 to 13720 with no edge line between, in both chips, and the clean shot cream throughout. Controls, the same
  row in R6's and R4's cells (`row 8149`, `row 8908`): the strap's edge line at x 13684-13688, open poly x 13692-13700
  (clean shot dark, 76-132), the track's edge line at x 13704. Views `lat3_m.png`, `lat3_c.png` (the three cells
  side by side, 3.5x), `r7b0.png` (4x).
  **The cell of `r7_b0` has more metal than that** (review round 1; `tools/textmap.py 13636 7320 13732 7470` against
  the control `13636 8079 13732 8229`, R6's cell; all of it on `r7_b0_q`, `tools/sameconn.py`: connections identical):
  the strap is wider east over the output land (metal C-E to x 13692 at y 7329-7371, where R6 has 5-8) and goes on to
  the track at y 7356-7371 (one 6 px line at x 13696, the land's east edge beneath); wider again at y 7407-7413 (to
  x 13699); and west of the track a pad x 13681-13705, y 7419-7462 lies over the latch's q drain, joined to the track
  by a bar y 7453-7461 (B-D in both chips; R6 has bare ground, 9-A and 6-9). In the pad a **probable contact**
  `?C 13693,7432`: a bright centre 12-15 px across (chip 2 235/188/126, chip 1 185/183/88; R6 155/111/70 and
  131/104/53, R4 147/108/67 and 143/103/64) in a dark ring, in both metal shots; the stripped shots show no pits
  and the clean shot only a few greener samples, so it is marked. It would put the track on the q drain directly;
  with the bridge the net is `r7_b0_q` either way (`tools/unsure.py`: the same 1,466 equations firm with it).
  Views `fix1/r7_quad.png`, `fix1/r6_quad.png` (4x, four shots), `fix1/r7_after.png` (the overlay).
- **The track is one metal from the pad to R7's cell.** `tools/tl3_thin.py 13704 13724 7290 9110 --thr 176 --min 8`:
  the stretches dark in both chips are bars of 8-13 px, a 15-18 px bar at the same place in each of the three latch
  cells (a poly row's two edges, row top + 110), the pad's ring, and **two of 37-38 px, y 7677-7714 and y 8437-8473,
  over the tie box and neck of the match line's load (`rdp3_mpd1`) in each comparator**. On those
  (`tools/eof_edgepair.py 13705 13727 8405 8480` and `... 7645 7720`): chip 2 has both edge lines on 59 and 58 of 76
  rows and never neither; chip 1 on 59 and 64; the clean shot, where there is no metal, on 0 (`--layers acid1b`);
  and the uncovered copy of the same box, the load of R7's comparator (`... 6886 6961`), on 0 of 76 in both chips.
  Over the load's plate the clean shot is protected (`px.py col 13706 8400 8560 5 acid1b`: cream 237-253/160-188 on
  y 8475-8530, and on y 8450-8460 between the two bars) and chip 1 shows the metal's body (`col 13720 ... metal1`).
  So these stretches are drawn plain (trap 27, its paragraphs (a) and (b), with both controls).
- **No contact on the track but the foot pad's.** The clean shot's hole test along it (`tl5_tracks.py v 13714 7500
  9110`) is strongest at (13714,7341) (15 px, -36), in R7's cell where the track lies over the edge of the q tie
  box; the same place in R4's and R6's cells reads -3 and 7. The track keeps its width there (`r7_tap.png`, 6x): read
  as the box's floor (trap 26), not a contact. It would join the same net (the box is on `_q`).
- **The neck** between the pad and the column (y 9124-9134): poly, 20 px wide, in the chip-2 stripped shot
  (`px.py row 9128 13700 13742 3 acid`: orange x 13712-13724 between edges at 13707 and 13729) and red-brown in the
  clean shot; the two dark bars across it (y 9114-9122, 9134-9142) are the pad metal's and the VCC band's edges.
- **Field between the wire and `rc6`'s pad** (13647,9445), which it passes 8 px away: `px.py col 13652 9396 9450 2
  acid,acid1b,metal`: the row's edge line y 9412-9418, then ground on y 9420-9426 (red equal to green in both
  chip-2 shots, blue 76-87 against 51-56 on the poly), then the pad's outline from y 9428. `ucz` read it so too.
- No hole on the poly (`tl5_tracks.py v 13654 9180 9410`, `v 13720 9125 9200`, `h 9187 13645 13730`,
  `h 9447 13420 13610`: none).

### Piece `sup`: the supply metal of the nest

Metal only; edges from `px.py` cuts of the chip-2 metal shot (rows y 9110, 9170, 9218, 9255, 9300, 9360; columns
x 13690, 13745, 13800, 13900, 13525, 13620, 13720). Views `nest_metal.png` (2.5x), `nest_metal_e.png` (3.2x),
`vss_blk.png` (4x).

- **VCC**: the rail x 13600 does not end at y 9080: it runs on to y 9234 (x 13581-13630), turns east as a band
  y 9186-9234 to x 13761, rises (x 13713-13761) to a band y 9143-9191 and runs east into the rail x 13990. `bust`'s
  and `ucz`'s poly columns (x 13833-13851, 13924-13940) cross under the upper band between their pads.
- **VSS**: the rail x 13393's foot turns east (y 9230-9278) to a block (x 13493-13548, y 9230-9321) and a band
  y 9273-9321 east to x 13804, the head of the lower array's first rail x 13783, which begins at the band (run 1
  drew it from y 9400). A dark bar across the block at y 9267-9273 is a blemish of chip 2 (`px.py col 13530 9222
  9330 3 metal,metal1,acid1b`: chip 1 has metal through, the clean shot field under metal throughout).
- The two metals are 39 px apart (y 9234 to 9273). Both wires of pieces `cb` and `cc` pass under both, without a
  contact. With this the upper array's two west rails are joined to the lower array's by drawn metal.

### Piece `r78`: the long rows of this file are poly (re-read items R78, R77)

R78 asks whether rows drawn as poly from a 3x view are diffusion. Under a rail the clean shot's red minus green
(`tools/px.py pt X,Y acid1b --r 2`) is 42-49 on a certain poly row (R4's strobe, y 9058, under four rails) and
24-27 on a certain diffusion (R4's match strip, y 8426, under four rails). The seven long rows of this file:

| Row | Where measured | Red minus green |
|---|---|---|
| R0 bit 7's line round the array, y 9480-9494 | x 13990, 14174, 14381, 14565, 15162, 15942, 16332, 16516 | 56-65 |
| comparator D's exit, y 9523-9541 | x 13990, 14174 | 58, 53 |
| its line west, y 9828-9845 | x 13393, 13600, 13783 | 52, 47, 52 |
| comparator C's line west, y 10001-10020 | x 13600, 13783 | 49, 53 |
| R4's strobe under the rail x 13393, x 13385-13403 | y 9100, 9150, 9200, 9250 | 48-53 |
| `rc_eq_r4`'s exit, y 8331-8347 | x 13393 | 54 |
| R6's strobe, y 8287-8303 | x 13393 | 55 |

All poly, as drawn. R77: the file's only copied cell is `rdp2_xor`, settled by `rdp1` run 2; the file had no `?` item (the review's `?C 13693,7432` came after, and is a contact, not a copied cell).

## Run 3 (2026-12-22): re-read item R5, the bundle lines and the routing zone in the clean shot

R5 asks for this file's lines in the left bundle and in the zone y 9080-9560 to be read in the clean shot, which run 1
never used, and names six row ends of `mrach`'s channel that arrived undrawn. The row ends are drawn since:
y 9406 and 9447 by run 2 (`r4_b0_q`, `r7_b0_q`), y 9707, 9748, 9884 and 9963 by `ucz` (`tools/trunks_cross.py v 13427
9060 10100 PD`: `ucz.txt` lines 166, 128, 145, 158, each from x 13415-13420 on east). Five pieces, all wiring; **no
connection changed** (`tools/t.sh rdp2 sameconn.py 9826a90c` and `.venv/bin/python tools/sameconn.py 9826a90c`: both
`connections identical`; 2,564 nets, 5,418 transistors, 0 errors, 0 warnings). Views in `cache/scratch/rdp2/r5/` (not
in git); every number comes from a shared tool.

The bundle at y 10300 (`tools/trunks_cross.py h 10300 13320 13830 M`, `tools/amr_at.py`): L0 x 13348 `h_eq_r0half`, L1
x 13391 `wr_r4`, L2 x 13434 `h_eq_r0` are this file's; x 13478 `h_eq_r2`, 13514 `rc0`, 13563 `rc1`, 13607 `rc2`, 13693
`rc3` are `ucz`'s and x 13650 `rc_eq_r4` is `eof`'s.

### Piece `l1`: `wr_r4`, R4's strobe to track L1

Route: the strobe row's west end (y 9048-9066, x 13377-13425), the column x 13385-13403 south under the VSS rail
x 13393 to the pad (13375-13408, 9296-9330), contact, metal L1 x 13391 south to y 10700.
- Row end and column: `tools/t.sh rdp2 tl5_tracks.py rows row 13356 13432 2 9040 ... 9305` shows the row at y 9058 from
  x 13380 to 13420 and the column as one run of salmon at x 13390-13398 on every cut from y 9076 to 9275;
  `tools/t.sh rdp2 textmap.py 13360 9036 13432 9084 2`: the row's west end at x 13376 with field (pink) west of it;
  `tools/eof_tee.py v 13385 13403 9070 9290`: no branch on either flank.
- Pad and contact (`l1_pad.png`, 5x, four shots): ring and bright centre in both metal shots; green hole in the clean
  shot at x 13384-13396, y 9314-9326 (`tools/px.py col 13391 9286 9342 2 acid1b`, `row 9322`);
  `tools/trunks_holes.py 13391,9311`: red minus green -35 in both chip-1 stripped shots, -6 in chip 2's. The poly
  column is open (orange) for 20 px between the rail's foot (y 9278) and the pad.
- Metal L1 (`tools/t.sh rdp2 tl5_tracks.py v 13391 9280 10705`): metal from y 9338 on with no stretch of 14 px or
  more without metal in both chips; the bars of 8-11 px pair up with the edges of the eight rows that cross under
  it (`tools/trunks_bars.py v 13391 9340 10700`; its three "nothing drawn" are edges of `mrach`'s rows drawn as
  polygons); `tools/eof_marm.py v 13391 9340 10700 --w 18`: an edge line on both flanks throughout (no arm).

### Piece `l2`: `h_eq_r0`, comparator C's match line to track L2

Route: tab of the strip (13924-13946, 10054-10090), buried contact (13922-13948, 10052-10074), poly north to y 10000
and west along y 10001-10020 under the rail x 13783 and six tracks to the pad (13420-13452, 9998-10027), contact,
metal L2 x 13434 south to y 10700.
- Exit box (`l2_east.png`, 5x, four shots; `tools/px.py col 13935 10030 10096 3 all`): the poly column is orange in
  both metal shots down to y 10042; dark band y 10045-10054; plain centre y 10057-10066; dark band y 10069-10081; the
  strip from y 10084. This box is the control for AMB-1.
- Row: straight under the rail (`tools/t.sh rdp2 textmap.py 13736 9988 13832 10034 2`: the clean shot's row at
  y 10004-10018 on every column of x 13754-13812; `tl5_tracks.py rows col 9500 10040 3` at thirteen columns from
  x 13690 to 13935: the same y west of, under and east of the rail). `tools/eof_tee.py h 10001 10020 13455 13920`: no branch. `tl5_tracks.py h 10010 13452 13925`: four
  bars of 7-12 px, red minus green 1-17, each in a gap between two metals (trap 2); no hole, no widened pad.
- Pad and contact (`l2_pad.png`): ring and bright centre in both metal shots, hole at x 13428-13438, y 10012-10022
  in the clean shot (`trunks_holes.py`: -23, -33, -9); field west of the pad (green from x 13404 to 13412).
- Metal L2 (`tl5_tracks.py v 13434 9975 10705`, `trunks_bars.py`, `eof_marm.py`): no bar at all from y 10036 to
  10700 (nothing crosses under it), both edge lines throughout.

### Piece `l0`: `h_eq_r0half`, comparator D's match line to track L0

Route: tab of the strip and the box (14310-14346, 9520-9558; AMB-1), poly west along y 9523-9541 to x 13950, south
(x 13950-13963) to y 9845, west along y 9828-9845 under the rail x 13783 and the bundle to the pad (13327-13368,
9822-9851), contact, metal L0 x 13348 south to y 10700.
- **The exit box is read as a buried contact with the poly entering from the west; marked `?B` since the review, which
  could not confirm it (AMB-1, where both readings' evidence is set out).** The tracer's reading (`amb1_box.png` 5x in
  four shots, `amb1_ctx.png`; `tools/t.sh rdp2 textmap.py 14294 9512 14352 9566 1` beside `13912 10034 13956 10086 1`).
  South of its centre it reads as the control does (`tools/px.py col 14328 9506 9596 3 all`): plain centre
  y 9539-9548 (chip 2 142-168/124-136/85-89), dark band y 9551-9560, the strip from y 9563. North of the centre chip 1's
  metal shot has six rows of dim red-brown (y 9524-9529, 69-80/41-51/24-33) and three dark rows before the centre,
  as the control has between its poly and its centre (y 10045-10050, then 10052-10054), and the clean shot has open
  poly's colour there (101/58/38 at (14328,9524); the row itself 106/57/38 at (14298,9529)). The row arrives from the
  west on those rows: along y 9529 (`tools/px.py row 9529 14298 14324 1 metal,metal1,acid,acid1,acid1b --r 0`) chip 1's
  metal shot goes from poly (145/94/46) through a dip only 2-3 px wide at x 14307-14308 (71/34/14) back to poly's
  colour at x 14311-14314 (131/92/48), and both chip-1 stripped shots have poly's red on both sides of that dip: the
  box's ring line crossing the poly, too narrow for two outlines with ground between. On the rows y 9533-9537, south
  of where the poly enters, there is a neutral cell 4-5 px wide between two lines (x 14310-14314); the control's
  certain entry has the same cell in chip 1's fringed shot and metal shot (y 10047-10051), so it is the ring's
  sliver, not field (traps 24, 46). No poly reaches the box from the north (plain ground at y 9509-9515) or the east.
  Chip 2 shows the part of the poly inside the ring dark, at this box and at the control alike.
  The reviewer (round 2): the sliver is neutral or green in both chip-1 stripped shots on the rows y 9534-9545, and
  the control's entry band is one dark band, not this picture; the overlap inside the box is not seen.
- Row y 9523-9541: poly in the open (chip 2 155-175/110-126/55-69, chip 1 green 78-104: `px.py row 9532 14270 14362 3
  all`); `eof_tee.py h 9523 9541 13968 14305`: no branch; five bars of 6-7 px in gaps between metals, no hole.
- Corners and column (`s0col_all.png`, 3x, all files outlined): the column x 13945-13965 is open poly in both
  panels from the upper corner (y 9523-9541, turning east) to the lower (y 9828-9845, turning west), field east of
  the lower corner; `eof_tee.py v 13950 13963 9545 9824` and `tl5_tracks.py v 13956 9545 9826`: no branch, no hole.
  `r0_b7_q`'s column x 13906-13926 lies 20 px west of it with field between over its whole length.
- Row y 9828-9845: straight under the rail (`textmap.py 13736 9814 13832 9860 2`: the row at y 9830-9846 on every
  column of x 13754-13812, edge lines y 9827 and 9849 in both metal maps); `eof_tee.py h 9828 9845 13372 13945`: no
  branch; `tl5_tracks.py h 9836 13370 13950`: no hole.
- Pad and contact (`l0_pad.png`): ring and bright centre in both metal shots; hole x 13340-13352, y 9838-9846 in the
  clean shot (`trunks_holes.py`: -8 in the clean shot, -49 in chip 1's fringed shot, -13 in chip 2's); the pad's west
  edge at x 13327 with field under `mrach`'s wide metal beyond, open field north of it.
- Metal L0 (`tl5_tracks.py v 13348 9800 10705`, `trunks_bars.py v 13348 9862 10700`, `eof_marm.py`): it leaves the pad
  southwards (the ring's 10 px, y 9846-9856, then metal from y 9860), two bars for the one row that crosses under it
  (y 9875-9893), both edge lines throughout.

### Piece `b7`: `r0_b7_q`, R0 bit 7's line round the array

Route: s7's stub (16830-16852, to y 10020), bar east along y 10000-10020 under the ninth rail to x 16964, north
(x 16946-16964) to y 9480, west along y 9480-9499 (drawn y 9480-9494 until the review) under sixteen rails to x 13911, south (x 13911-13924) to the pad
(13899-13931, 9686-9724), contact (13910,9708) onto s0's T2 track.
- The long row under every rail: `tl5_tracks.py rows col 9452 9530 2` at three columns of each of the sixteen rails
  (48 columns): the row at y 9486-9494 on every one, with field north and south of it under each rail, so no step.
  Under the rail x 16723 the row is cream below the tool's threshold (201-206/132-146: `px.py col 16723 9466 9510 3`).
  `eof_tee.py h 9480 9494 13930 16940`: no branch, so no widened pad either; `tl5_tracks.py h 9487 13930 16945`:
  eight bars of 6-7 px in gaps between metals, no hole.
- East column and both east corners (`b7_ne.png` 4.5x, `b7_se.png` 3.5x): open poly from the corner at y 9480 to the
  corner at y 10020, field east of it and beyond both corners; `eof_tee.py v 16946 16964 9500 9995`: no branch.
- West column, its corner and the pad (`s0col_all.png`): open poly x 13906-13926 from the corner to the pad; hole in
  the clean shot at the pad (`trunks_holes.py 13910,9708`: -30, -37, 1), ring and bright centre in chip 2's metal shot.

### Piece `zr`: the supply rails through the zone

`tools/t.sh rdp2 tl5_tracks.py v X 9070 9550 --half 12` on the twelve rails drawn straight through the zone
(x 13990, 14174, 14381, 14565, 14772, 14955, 15162, 15345, 15552, 15735, 15942, 16125): no stretch of 17 px or more
without metal in both chips (a break is 25 px or more). The longest: 16 px at (13990, 9258-9274), where chip 2 is dim
over one poly row (y 9268-9280) and chip 1 has the metal on it (`tools/px.py col 13990 9250 9294 2`); and four bars of
9-13 px within (15942, 9182-9236), which is the rail's contact to `rdp1`'s land (`rdp1.txt` lines 394-395). The other
bars, 8-13 px, come in pairs, the two edges of each row that crosses under the rails. So each of the twelve is one metal from the upper array to the lower (re-read
item R6 for this file's rails in the zone; the arrays' own rows and the data lines are not covered by this).

## Run 4 (2026-12-23): re-read items R6 and R73, the lines through the arrays' rows

R6 asks for each line drawn once at full length through many rows to be looked at where it crosses each row boundary
(trap 11): is it one metal, or pieces on different nets, and has one row an arm or a contact that the others lack? R73
asks the same of the through line x 16838 on views. Five pieces, all re-reads. **No connection changed** (`tools/t.sh
rdp2 sameconn.py 4f76659e` and `.venv/bin/python tools/sameconn.py 4f76659e`: both `connections identical`; 2,564 nets,
5,418 transistors, 0 errors, 0 warnings). One geometry finding: the seven T2 pieces of comparator E are 228 px longer
than drawn (piece `up`). Views in `cache/scratch/rdp2/r6/` (not in git); every number comes from a tool in git.

The method, the same for every line:
- (a) `.venv/bin/python tools/rdp2_r6.py dark Y0 Y1 HALF X ...` (new): the stretches of 12 px or more in which neither
  metal shot has metal anywhere across the line's width, put together over the slices, so that what one slice shows
  alone stands out. What all slices show at one y is what lies under the line (the bar of an edge, 12-23 px).
- (b) `.venv/bin/python tools/eof_edgepair.py XW XE Y0 Y1 --win 4 --brief`: the line's two edge lines, row by row, in
  each metal shot. A break is 20 rows or more with neither line. Controls, columns with no metal: x 16958-16981, east of
  the array, both lines on 0 (chip 2) and 65 (chip 1) of 1141 rows; the T2 column in R0's row, 6-19 of 261; the strap-track
  columns of comparator E in s0-s5, about 100 of 487 (the q poly's own two edges, for the 100 px they run there).
- (c) `.venv/bin/python tools/eof_marm.py v X Y0 Y1 --w W`: a flank without an edge line is an arm. Control: it finds
  the bridge of `r7_b0_q` ((13697, 7389-7395), both chips). It reported no flank without a line on any line of this
  run. `rdp2_r6.py flank` (metal's yellow on a flank column) misses that bridge and is not relied on.
- (d) a view of every stretch that one slice shows alone, and of every end.
Where the lines' bodies lie (edge lines on a plain stretch): bus and data lines x-9 and x+14 of the drawn centre, c
lines x-8 and x+14 (the body is 3 px east of the drawn centre; not redrawn), T2 x-13 and x+10.

### Piece `lb`: the lower array's seven bus lines, and the rails through the rows

Bus lines x 14236, 14626, 15016, 15407, 15797, 16187, 16577, drawn y 9540-10700.
- (a) `rdp2_r6.py dark 9440 10720 12 14236 ...`: eleven stretches of 12-23 px, each in all seven slices (in each
  comparator: the pull-down's arm, y 9657-9671; the XOR's tie bar of load L4 under the line, two bars y 9744-9762 and
  9777-9793 with bright metal between; and so on, the same 521 px south). One slice alone: 37 px at (15797, 9727-9763),
  two of those bars with chip 2 dim between them (`bus15797_m.png`, `bus15797_m1.png`, 5x beside the slices either
  side: the same picture in both chips, both edge lines through); 12-14 px at (16187, 9996-10007) and (14626,
  10248-10261); 17 px at (14236, 9453-9469), which is the ring of `bust`'s end contact (14238,9445).
- (b) y 9560-10700: both lines on 1085-1111 of 1141 rows in chip 2 and 1040-1071 in chip 1 at each of the seven; never
  more than 4 rows with neither.
- A black spot on chip 2 at (14628,9646) is a blemish: chip 1's metal is bright through it (`blob_s2.png`, 5.5x, four
  shots).
- **Where the line is dimmest, y 10248-10313 in comparator C (y 9727-9793 in D)**: it crosses, within 65 px, the tab of
  node x with the buried contact of the pull-down's gate (box y 10220-10239), the XOR's band (y 10246-10270) and the
  tie box of load L4 with its poly bar (y 10275-10307; the box lies under the line's west half). Both metal shots show
  bars with dim metal between; the two edge lines run through ((b): the longest run of rows without both is 4-8 in
  chip 2, 9-13 in chip 1, over the whole line), 20-22 px apart. `bus_tie_sheet.png` (4.5x, four shots, s2 above s3):
  the same picture in both slices, no ring round a hole, no widening. The clean shot is greenish under the line there
  and on five more stretches of each comparator (`tools/t.sh rdp2 tl5_tracks.py v X 9440 10720`: red minus green down
  to -30 over 11-34 px, at the same y in all seven slices; `tools/t.sh rdp2 px.py row 10259 14584 14700 6 acid1b`:
  132-147/138-163/105-121 under the line's east half, 190/179/127 on the same band under T2): the floors of the two
  boxes beside their poly, and pale diffusion (the pull-down's inner VSS diffusion, the load strip's end, the VSS
  land), as trap 26 describes under a line that keeps its width. Not contacts: a contact here would tie a data line to
  an XOR's output in every slice of every comparator, and the same cell stands on the upper array's data lines, which
  must pass comparator E to reach R6 and the registers north of it.
- North ends: `bust` draws each line on from this file's piece to its end contact (`tools/trunks_cross.py h 9538 14200
  16600 M`: `bust.txt` lines 339, 317, 299, 351, 362, 280, 270). s0's line ends at the top of its R0 cell: no metal on
  its column through comparator C (x 13836-13859, y 10090-10560: both lines on 62 / 72 of 471 rows).
- Rails: `rdp2_r6.py dark Y0 Y1 20 X ... --min 17` on the seventeen rails of the lower array (y 9540-10700) and the
  fifteen of the upper (y 8040-9080): no stretch of 18 px or more without metal in both chips across the rail's middle
  40 px; three of 17 px, each on one rail ((15942, 10258-10274), (15942, 8588-8604), (15162, 8799-8815)).

### Piece `lc`: the lower array's eight c lines

x 14321, 14712, 15102, 15492, 15882, 16272, 16663 (drawn y 9705-10700) and s0's x 13931 (y 10220-10700).
- (a) `rdp2_r6.py dark 9600 10720 11 14321 ...`: below the top pad every stretch is in all seven: each of the four
  contacts (y 9723, 9908, 10245, 10430) shows as two stretches of 16-17 and 25-26 px with the bright centre between,
  and the bars at y 10178-10191 and 10587-10603. One slice alone: 12 px at (15492, 9845-9856) and (15102,
  10621-10632).
- (b) y 9750-10700: both lines on 833-868 of 951 rows (chip 2) and 835-873 (chip 1); never more than 9 rows with
  neither (the rings). s0, y 10270-10700: 372 / 376 of 431, at most 3 with neither.
- Top ends: no metal north of the top pad. y 9600-9695: both lines on 0-14 of 96 rows at each of the seven; s0,
  y 10100-10215: 2-3 of 116. `d_top_s2.png` (3x, metal and clean shot, s2): the pad at y 9700-9745 with its ring and
  bright centre, bare ground north of it. (What `dark` finds bright at y 9632-9654 and 9677-9685 on those columns is
  bare tan ground: the test is of brightness, not of metal's colour.)
- South: each runs into `rdp3`'s piece at y 10700.

### Piece `lt`: the lower array's T2 tracks, their pads and bars

x 14673, 15063, 15453, 15843, 16233, 16624 (y 9992-10546) and s0's x 13891 (y 9694-10546).
- (b) y 10030-10510: both lines on 468-479 of 481 rows (chip 2) and 470-477 (chip 1), at most 1 row with neither.
  s0, y 9745-10510: 759 / 756 of 766.
- No T2 metal where none is drawn: on the T2 columns through comparator D (y 9700-9975) both lines on 2-25 of 276
  rows; on s1's column in comparator C 18 / 10 of 481; south of the bottom pads (y 10552-10600) 0-7 of 49.
- (a) `rdp2_r6.py dark 9960 10570 11 14673 ...`: every stretch in all six (one of 12 px at (16233, 10305-10316)).
- **Top ends** (`t2l_top_a_metal.png`, `t2l_top_a_acid1b.png`, `t2l_top_b_*`: the six slices side by side, 1.74x):
  each track ends on a pad with a ring and a bright centre and a green hole in the clean shot (about (x-4, 10010));
  from the pad a poly bar runs west, cream right across under the bus line and the VSS rail, to a corner at
  x-185..x-163 where it turns north into the q input of the XOR of the slice to the WEST. The small dark ring on the
  bar at x-70 is the 19 px gap between the rail and the bus line (trap 2); all six have it. No contact of the bus line
  or the rail on the bar.
- **Bottom ends** (`t2l_bot_a_*`, `t2l_bot_b_*`: s0 and s2-s7 side by side, 1.1-1.5x): each ends on a pad with ring,
  bright centre and green hole (about (x-2, 10529)); the bar runs east under the c line and the VCC rail to a T on
  the slice's q column (in s7 the T lies under the through line x 16838; the clean shot shows it). All seven alike.
- So comparator D's pairing stands as drawn: c of slice sK against R0's bit of slice s(K+1). (This wiring was run 1's
  and had no review until this run.)

### Piece `up`: the upper array's data lines, c lines and T2 pieces

- **Data lines** x 13455, 13845, 14236, 14626, 15016, 15407, 15797, y 8040-9080 (the cells' own pieces in rows RF and
  RE, this file's between). (b): both lines on 749-873 of 1041 rows (chip 2) and 728-850 (chip 1); never more than 13
  rows with neither; the rows with one line only lie at each latch's bus contact, where the land is wider than the
  line. (a) `rdp2_r6.py dark 8040 9090 12 13455 ...`: one slice alone: 35 px at (13845, 8578-8612), where the others have
  20; 20 px at (15797, 9019-9038), the pad of the bus contact, whose bright centre has a notch on chip 2; three of 12 px.
  `odd_sheet.png` (4x, both chips, each beside the next slice): the same picture, both edge lines through.
- **c lines** x 13541, 13931, 14321, 14712, 15102, 15492, 15882, y 8040-9080. (b): 916-964 of 1041 (chip 2), 901-941
  (chip 1); never more than 10 rows with neither. (a): one slice alone: (14321, 8159-8190 and 8204-8232) and (15882,
  8956-8983), dim on chip 2 and as the next slice on chip 1 (`odd_sheet.png`); 12-14 px at four more places.
- **T2 pieces: longer than drawn** (x 13501, 13891, 14281, 14672, 15063, 15453, 15843). Run 1 drew each from y 8377
  to y 8839, the comparator's own height. Each runs on south through R4's latch row and ends square over field at
  y 9067: (b) y 8850-8900, beyond the drawn end, both lines on 33-49 of 51 rows (chip 2) and 44-50 (chip 1) in all
  seven; over the whole length y 8385-9062 on 631-661 of 678 rows (chip 2) and 621-641 (chip 1), at most 2 rows with
  neither; north of the rounded top end (y 8320-8370) on 0 of 51. `t2u_s3.png` (3.1x, metal and clean), `t2u_s3_col.png`
  (4.5x, four shots, x 14672): yellow metal in both chips down to y 9066-9068, the clean shot's protected pink strip
  under it to y 9068-9070, open ground south. `rdp1` draws its own the same way (`rdp1.txt`: `M 13498,7621 y8309`,
  688 px; these are 690). Redrawn y 8377-9067.
  **No contact on any of the seven**, anywhere along them: the seven side by side in the metal shot and the clean shot
  (`t2u_north_*.png` 2.1x, `t2u_mid_*.png` 2.6x, `t2u_south_*.png` 3x) are the same picture: a rounded north end over
  field with bare ground beyond, a square south end over field, no pad, no ring with a hole, no arm; `tools/t.sh rdp2
  tl5_tracks.py v X 8330 9085`: the clean shot's red minus green under the metal stays at 0 or more but for -6 at
  (14281, 8988) and (15843, 8989), 14-16 px of pale diffusion there in every slice. In the latch row each passes over
  the tie box of the cell's load L2 (y 8919-8947): a bright oval in a dark ring in both metal shots, cream with a
  heavy outline and no hole in the clean shot (red minus green 7-14): a pass-over (traps 22, 26). So each is a floating
  metal. (In the lower array the T2 track is a real wire and stops at its pad north of R0's row; there is none over
  R0's latches.)
- **The strap track** (re-read item R80, for this file's rows): through comparator E (y 8320-8806) only sm1's column
  has a metal, the through line x 13714 (both lines on 460 / 428 of 487 rows); s0-s5 (x 14104, 14494, 14885, 15275,
  15665, 16055) have none (21-118 of 487, with runs of 95-252 rows with neither). In R4's latch row all seven have the
  cell's own piece (226-258 of 266). In the lower array the strap columns of s1-s6 have no metal through comparators D
  and C (95-296 of 996 rows, runs of 135-222 with neither); s7's is the line x 16838.
- **R6's bit 0** (Not done 4 of run 3): `r6b0_m.png` (2x, metal: the cells of `r6_b0`, `r6_b1`, `r6_b2` side by side):
  the strap with its two contacts is the same in the three, and no metal leaves `r6_b0`'s that the others lack; the one
  difference is the through line `r7_b0_q` passing on its track. So `r6_b0_q` leaves only north in poly, as the other
  bits do (metal looked at; the cells' poly was compared by run 1's `tools/rdp3_cmp.py`).

### Piece `t16838`: the through line x 16838 (`db_b7`), re-read item R73

Drawn y 9440-10575; `bust` draws it north of y 9440 and `rdp3` south.
- (b) `eof_edgepair.py 16828 16849 9440 10700 --win 4`: both lines on 1222 of 1261 rows (chip 2) and 1211 (chip 1);
  never more than 2 rows with neither. (c): no flank without an edge line.
- `t16838_n.png`, `t16838_s.png` (2.2x; chip 2's metal, chip 1's metal, clean shot; y 9430-10590): one metal of even
  width, no pad, no ring, no arm; the clean shot under it is pink over field and cream or tan over the XORs' poly and
  diffusion, without a hole. The narrow outlined strip beside it at x 16850-16876 is the 26 px gap to the rail x 16906
  (trap 2). A few dark specks on chip 2 ((16832,9625), (16838,9670)) are not on chip 1.
- So it crosses comparators D and C and the q poly of s7 beneath it without a contact (AMB-3).

## Run 5 (2026-12-23): re-read items R95, R74, R66, R71 and R15

Five pieces, all re-reads. **No connection changed** (`tools/t.sh rdp2 sameconn.py 87f1f222` and `.venv/bin/python
tools/sameconn.py 87f1f222`: both `connections identical`; 2,564 nets, 5,418 transistors, 0 errors, 0 warnings). One
piece changed geometry (`strips`); the others found the trace as drawn. Views in `cache/scratch/rdp2/` (not in git);
every number comes from a tool in git.

### Piece `strips`: the three match strips drawn as pieces (R95)

What review round 2 called a zigzag has three parts, the same in comparators C, D and E, and the same as `rdp1` drew
for the comparators of R6 and R7 (`trace/rdp1.txt`, lines 128-163):

- **between the cells** a strip 22-23 px tall and about 136 px long, from the east edge of one slice's pull-down
  (x 14838 in slice s2) to the west edge of the next (x 14974);
- **inside each cell** (`rdp3_mpd`, `rdp3`'s file) the strip is the cell's own diffusion above the gate's top arm:
  its top lies 10-11 px lower under the bus, T2 and c tracks (the cell's notch) and its bottom is the arm, 10 px below
  the strip's bottom edge. This is the "lower position" of round 2; the old rectangle covered 10 px of field there;
- **in the slice that holds the load** (`rdp3_mpd1`: s0 of C, s1 of D, sm1 of E) the strip leaves the exit tab
  eastwards 11-12 px higher, passes under the VCC rail, carries the load's tie box on its lower edge, and steps down
  to the strip's height on a diagonal 8 px long, over the load's riser.

Measured with `tools/rdp2_stripy.py`'s new mode (the edge lines' minima in both metal shots, column by column, printed
as runs): C `.venv/bin/python tools/rdp2_stripy.py 10060 10132 --scan 13756 16950 8`, D `... 9540 9612 --scan 14150
16950 8`, E `... 8392 8464 --scan 13364 16170 8`; then each end and step with `--scan A B 2 --half 1 --tol 1`. The
two chips agree within 2 px everywhere.

| Comparator | between the cells, y | in the cell's notch, y | raised piece, y | west end, x | step, x | east end, x |
|---|---|---|---|---|---|---|
| C | 10084-10107 | 10095-10116 | 10072-10095 | 13767 | 14128-14136 | 16927 |
| D | 9563-9587 | 9575-9596 | 9552-9575 | 14158 | 14518-14526 | 16926 |
| E | 8414-8437 | 8425-8446 | 8402-8425 | 13375 | 13737-13744 | 16145 |

Drawn, for each strip: a box at the west end (under the rail, onto the first cell), the raised piece as a polygon
with its step (from the tab's west edge), and one rectangle for each gap between two cells, overlapping each cell by
about 10 px. The three labels moved from x 15000 to x 14900 (x 15000 is the corner of a cell's notch).

- Check of the pieces: `.venv/bin/python tools/rdp2_stripcheck.py trace/rdp2.txt Y0 Y1` (new; the Y ranges above): for
  every rectangle between two cells both chips have the top and the bottom edge line on 20-22 of 20-22 columns. Two
  kinds of exception, both understood: D's piece between s6 and s7 has its top line on 14 of 22 columns, because
  `rdp1`'s tab leaves the strip northwards there (`trace/rdp1.txt`: `D 16430,9513:16474,9567`, to its device at
  (16018,9210); the strip has no top line at x 16427-16477); and the three west end boxes have the bottom line on 1-2
  of 3-4 columns, because the first cell's wide part begins 13-15 px west of where `rdp3_mpd1` draws it (below).
- Overlays: `r95_D_s1.png`, `r95_C_s0.png`, `r95_E_sm1.png` (2.7x, chip 2's metal shot over the clean shot: the raised
  piece, the step, the tie box hanging 16 px below the piece's lower edge), `r95_D_east.png` (2.2x: two gaps and the
  east end).
- AMB-1 is not touched: the raised piece of D begins at the tab and does not reach the exit's poly row;
  `tools/unsure.py --names '^h_eq_r0half$'` says 2 pieces without the uncertain items, as before. At D's tab a line
  at y 9552 runs across x 14324-14350 and on east as the raised piece's top edge: whether it is the box's lower
  outline there is AMB-1's question, not this piece's.

**For `rdp3`'s cells** (not this package's files; they are placed 45 times in `rdp1`, `rdp2` and `rdp3`; geometry
only, the nets are the same). Measured in comparator D, x given for the masters:
- `rdp3_mpd`'s notch is drawn x 14610-14795; its west step is at x 14617 and its east step, a diagonal, at
  x 14807-14815 (D slice s2, `--scan 14580 14626 2` and `--scan 14800 14844 2`): 7 px and about 16 px further east.
- `rdp3_mpd1` is a plain rectangle (`D 14193,11776:14356,11871`): it has the notch too, x 14208-14314 (top edge at
  y 9575 against 9564 in D; in E x 13428-13528, in C x 13816-13920), and its wide part begins at x 14180, not
  x 14193, with the gate's top edge line seen from x 14160 (drawn from x 14189): the land is drawn 13 px and the arm
  about 29 px short at the west end (the same in C, x 13788, and in E, x 13398).

### Piece `ex`: the upper array's two exits under the rail x 13393 (R74)

R6's strobe (`P 13340,8287:13425,8303`, `wr_r6`) and comparator E's exit (`P 13340,8331:13556,8347`, `rc_eq_r4`)
cross the VSS rail x 13393 (x 13365-13421), where run 1 drew them from a low-zoom view. **Both cross straight, each on
its own track, with field between them: as drawn.**

- `tools/t.sh rdp2 textmap.py 13352 8273 13436 8361 2`: in the clean shot's map two bands of poly's value (6-7, red
  over green by about 50) run across every column of the rail, at y 8291-8305 and y 8335-8349, with no step; chip 1's
  metal map has each band's two edge lines straight across (dark at y 8283-8289, 8305-8311, 8327-8333, 8349-8355).
- Between the bands, on the rail's centre line (`tools/t.sh rdp2 px.py col 13388 8281 8371 3 acid1b,acid,metal,metal1`):
  y 8314-8326 is 150-177/111-131/108-122 in the clean shot, blue equal to green: field (the bands are 200-221/140-169/
  104-120, blue 50 below green: poly). No edge line crosses between the bands in either metal shot.
- The edge lines' minima (`.venv/bin/python tools/rdp2_stripy.py 8270 8365 13350 13375 13390 13410 13440 13470 13500
  13525`): y 8287 and 8310 for the strobe, y 8330 and 8353 for the exit, at every column, both chips. The rows are
  drawn 3 px north of the middle between their lines (y 8287-8303 and 8331-8347); not redrawn (inside the 3 px of an
  edge, and `mrach` draws the same rows on their centres).
- The strobe's row stops under the rail's east edge: at x 13440 and beyond it has no edge line at y 8287, and the
  open ground east of the rail (x 13424-13434) is field in the map. It is joined there to the foot of `r6_b0`'s loop,
  which comes down from the north under the rail at x 13400-13424 (view `r74_exits.png`, 4.2x, three shots: one
  salmon L in the clean shot).
- West of the rail both rows run on in the open (`px.py row 8297 13300 13366 4 acid1b,acid`: orange in chip 2's
  stripped shot at x 13324-13356), where `mrach` draws them (`trace/mrach.txt`, lines 72 and 75: its rows end at
  x 13425 and overlap this file's under the rail).

### Piece `xor`: the free ends of the cell `rdp2_xor` (R66, R71)

The cell (a copy of `rdp3_xor`; 22 instances in this file) has four poly ends that stand free, and no contact box or
strip end drawn as a net's free end. Read at the master (comparator C, slice s2); views `r71_a.png`, `r71_b.png`
(4.2x, chip 2's two shots and the clean shot). **All four are free ends, as drawn.**

- **T5's bar, west end** (`P 14568,10371:14751,10394`, net `_nor`): it ends beside the east side of the VSS strip of
  the next slice west (x 14539-14561). This is trap 42's suspect, and field is not seen in the band at the master:
  `tools/t.sh rdp2 px.py row 10382 14556 14576 1 acid1b,acid1,metal,metal1` (and rows 10378, 10386) has 10 px of dark
  (x 14559-14568) and then poly's red, where the control row y 10356 (the same strip with no poly beside it) has 7 px
  of dark and then field's grey-khaki from x 14569. What rules out a tie and a gate: the strip is one plain cream
  (197-206/165-171/131-143) from y 10340 to y 10412 with no line across it, in the clean shot and in chip 1's fringed
  shot (`px.py col 14552 10340 10412 3 acid1b,acid1,metal,metal1`): no box's outline and no poly over it. And at one
  of two other copies looked at (comparator D, slice s4: `px.py row 9860 15337 15357 1 acid1b,acid1`) chip 1's
  fringed shot has 4 px that are green over red by 20-34 (x 15348-15351) between the strip's edge line and the bar's
  end, which poly and edge lines never are there; at the other (comparator E, slice b3, row y 8712) it has not.
- **T6's gate, west end** (`P 14639,10430:14698,10454`, net c): `px.py row 10442 14608 14664 2`: VSS land (cream) to
  x 14618, its edge line, **pink field x 14626-14631**, the poly's end from x 14636, the channel's edge at x 14649.
  The same on row y 10466 between the VSS land and the `_nor` band: pink, x 14626-14638.
- **G1's south end** (`P 14852,10235:14877,10351`, net c): a rounded end 7 px below the band, khaki field south of
  it in all three shots (`r71_b.png`).
- **G2's north end** (`P 14900,10254:14924,10413`, net q): `px.py row 10247 14868 14930 2 acid1b,acid,metal,metal1`:
  the pad row of G1 ends at x 14876-14882 (a dark line in all four shots), and x 14884-14918 is plain ground in both
  of chip 2's shots (174/144/82 in the metal shot, red equal to green in the stripped shot) up to the rail's edge:
  field between the row's end and G2, and above G2's top. The clean shot is dark over this open group and is not
  used (trap 28).

### Piece `lands`: the right-end VSS lands of the lower array (AMB-2)

The three lands that slice s7's pull-downs end on, under the ninth rail, were placed in run 1 where `rdp3`'s bands
have them and seen at 2x. Read now at 4.2x in both metal shots and the clean shot (`amb2_c.png`, `amb2_d.png`,
`amb2_rc.png`): each is a closed cream box in the clean shot with dark specks at the contact, and a ring with a bright
centre in both metal shots inside the drawn contact: comparator C's (16886-16940, 10398-10475; contact (16903,10435)),
comparator D's (16886-16940, 9877-9954; (16903,9914)) and RC's (16878-16926, 10659-10719, with its tail to y 10744;
(16898,10687)). As drawn.

### Piece `r15`: the Inventory (R15)

Text only. The Inventory's rows for the routing zone and the s0 column, the paragraph on the bundle and the one on
the lines right of the upper array still described run 1's low-zoom view; they now say what is drawn and by whom,
with the three corrections of `ucz.md` ("Other blocks' notes that this corrects": the c tracks' south ends, the metal
on x 13890, the metal on x 13650). The statements `ucz.md` quotes were in run 1's Not done, which run 2 replaced.

## Run 6 (2026-12-24): re-read item R11, the 24 contacts that two metal items touch

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad) for this file.
`.venv/bin/python tools/padjoin.py --file rdp2` lists 24 contacts of this file that one metal item covers and another only
grazes; they are five cases, one piece each. Each was measured in both metal shots (and the clean shot where a hole or an
edge underneath decides) and seen on views: mosaics of the copies for the three repeated cases (`r11_A_metal.png`,
`r11_A_metal1.png`, `r11_C_metal.png`, `r11_C_acid1b.png`, `r11_E_metal.png`, `r11_E_acid1b.png`), 3-4x views in three
shots for the two single ones (`r11_B.png`, `r11_D.png`), and the trace over the clean shot at piece A (`r11_A_tr.png`),
all in `cache/scratch/rdp2/`. **All 24 are as drawn; no connection and no geometry changed**: `trace/rdp2.txt` is
untouched.

Commands, all run in the working tree: `tools/t.sh rdp2 px.py row|col ...`, `.venv/bin/python tools/tl5_tracks.py v X Y0
Y1`, `tools/t.sh rdp2 follow.py X Y N`, `tools/t.sh rdp2 mosaic.py X Y W H --offsets "..." --layer L`. Numbers are
red/green/blue (or red alone where one number is given), chip 2's metal shot first, then chip 1's.

### Piece A: the nine VSS rails across y 10700 (contacts y 10681 at x 13774 ... 16506, and (16898,10687); as drawn)

The two items at each contact are this file's rail (`M 13783,9540 y10700 w=60` and its eight copies to x 16906) and
`rdp3`'s rail from y 10700 on south (`trace/rdp3.txt`, `M 13783,10700 y12445 w=60` ...): one rail drawn by two files, which
meet 19 px south of the centre of the cell's contact (the land of the row's pull-downs, under the rail). The question is
whether each rail is one metal across y 10700.

- Each rail's body runs through y 10700 without a break in both chips
  (`mosaic.py 13735 10620 96 150 --offsets "0,0 391,0 782,0 1172,0 1562,0 1952,0 2342,0 2733,0 3123,0" --scale 1.4`, both
  metal shots): the rail keeps its two edges and its width from above the contact to below the row, and the contact is a
  ring inside it.
- Down the east part of each rail, clear of the contact (`px.py col X+20 10650 10750 2 metal,metal1 --r 2`, X the rail's
  centre; the stretches where red is under 125 in both chips): one of 7-13 px on each rail (y 10706-10716 on eight of
  them, y 10686-10698 at x 13803) and a second, y 10656-10666, on the ninth (x 16926). Each is as long as one edge line:
  the south edge of the land under the rail, and the row beside it (trap 3). Chip 2 alone is dim for up to 20 px at a few
  places where chip 1 is bright (y 10692-10712 on x 14585 against 170-187; y 10676-10688 on x 15365 against 173-184):
  blots on that die. A break between two metals is 20 px or more of bare ground in both chips.
- Seen at the first rail (x 13783) and not changed (it is `rdp3`'s cell, and it joins nothing): at this copy, the west end
  of the row, the land under the rail ends at y about 10692 with field (pink) south of it, where the cell's contact
  (30 x 58) and its corner piece `D 14535,13100:14562,13128` ("where the previous cell's T_a ends") are drawn 25-50 px
  further south: there is no previous cell here. The hole is a square at y about 10650-10680. The same contact, the same
  two nets (`r11_A_tr.png`; `px.py col 13772 10636 10724 4 metal,metal1,acid1b`).

### Piece B: the pad (13910,9708) and the track x 13881-13901 (`r0_b7_q`'s end; as drawn)

The two items are the track `M 13891,9694 y10546 w=20` and the pad's rectangle `M 13880,9694:13932,9738`. The question is
whether the track that comes up from the south ends on the pad, or passes it.

- The track's body is x 13882-13892 (`px.py row 9716 13866 13940 2 metal,metal1`: 193-225 / 166-202), bare ground west of
  x 13874. East of it one dark stretch of 9-10 px (x 13894-13902: 45-79 / 41-76), then the pad's centre (x 13904-13914),
  then the ring on the pad's free side, 16-18 px in chip 1 (x 13916-13932: 43-78) and as long in chip 2 but for a lighter
  spot at x 13920-13922. The side where the track stands is the shorter one: there is no room in 9-10 px for a ring, a gap
  and a line's edge (trap 16 (b) found 24 px against 10 where a line passed).
- The track ends here and nowhere else (`px.py col 13891 9670 9760 2 metal,metal1`): bright up to y 9702 (chip 2) / 9706
  (chip 1), an edge line y 9694-9700, bare ground north of y 9692 (158-164 / 137-145, flat). Track and pad have one
  outline: the dark line that closes the track's top at y 9694-9700 runs on east round the pad (view `r11_B.png`, 4x, both
  metal shots and the clean shot).
- `tools/t.sh rdp2 follow.py 13891 9900 N`: "end 13887,9706 (no metal for 24 px beyond; 218 px followed)": level with the
  pad's centre.
- It is a contact: a green hole in the cream pad in the clean shot (x 13904-13916 on the row y 9709: 145-166 / 163-194 /
  88-114; `px.py row 9709 13894 13918 2 acid1b`; view), ring and centre in both metal shots.

### Piece C: the six data-line contacts at y 9052 (x 13450, 13840, 14230, 14621, 15012, 15402; as drawn)

The two items at each are the cell's bus metal (`rdp3_lat`'s `M 14625,13012 y13277 w=28`, here y 8810-9075) and `bust`'s
metal of the same data line on south from y 9050 or 9060 (`trace/bust.txt`, `M 13455,9050 y9175 w=24` and five more): one
metal drawn by two files. The question is whether each data line runs through the cell's contact pad and on south.

- All six do (`mosaic.py 13415 8990 80 160 --offsets "0,0 390,0 780,0 1170,0 1561,0 1951,0" --scale 2.5`, chip 2's metal
  shot and the clean shot): the line arrives from the north, widens into the pad round the hole, and leaves south at the
  line's own width. In the clean shot the protected pink strip under the line runs on south of the land's box without a
  break.
- South of the hole each line shows two dark bars of 6-9 px with bright metal between
  (`tl5_tracks.py v X 8990 9130`: no metal in both chips y 9053-9061 and 9065-9073 on every line; `px.py col 15016 9048
  9080 2 metal,metal1`: 148-170 / 154-162 on y 9062-9064 between them, 206-238 / 220-237 from y 9074): the hole's south
  wall and the south edge of the land's box (the clean shot has its own dark line at y 9068-9072). Neither is a gap.
- The lines x 13455, 14625, 15016 and 15406 run on south past y 9130. **The lines x 13845 and 14235 end 50 px on, on a
  second pad at y about 9101** (a contact to poly: a hole in a cream pad in the clean shot; the poly leaves south at
  x 13845 and east at x 14235), as `bust` draws them (`M 13845,9050 y9110 w=24`, `M 14235,9050 y9110 w=24`). Between the
  two pads the line is there (`px.py col 13845 9036 9124 2 metal,metal1,acid1b`, the same at x 14235): bright y 9060-9066
  (204 / 186), the box's edge y 9068-9072, the neck y 9074-9078 (202-217 / 223-227), 24 px wide on the row y 9076
  (x 13839-13851 between edge lines at x 13833-13836 and 13854-13857; `px.py row 9076 13815 13875 3 metal,metal1`), and
  then at once the lower pad's north ring, y 9080-9094 (15 px), its centre y 9096-9106 and its south ring y 9108-9120
  (13 px): the ring where the line arrives is as long as the ring on the free side.

### Piece D: the strap's contact (13653,8959) of `r4_b0` and the metal on south (`r4_b0_q`; as drawn)

The two items are the cell's strap (`rdp3_lat`'s `M 14832,13112 y13245 w=38`, here x 13641-13679, y 8842-8975) and run 2's
`M 13670,8965 y9156 w=18`, "the strap's metal run on south to the pad" (13670,9143). This is the one of the five cases that
decides a signal: without the join the pad's poly row (`r4_b0_q`, to the nest) has no driver. The question is whether the
metal south of the strap is the strap's own, and whether it ends on the pad.

- At the strap's south end the metal does not stop (`px.py col 13670 8936 9000 2 metal,metal1,acid1b`): bright y 8942-8978
  (174-202 / 135-245), one bar of 6-8 px at y 8980-8986 (57-86 / 47-100) where the clean shot has its own dark line (the
  north edge of the poly row there), bright again from y 8988 (176-200 / 145-205). The strap narrows from 38 px to the
  18 px of its east part (x 13660-13680) and goes on (view `r11_D.png`, 3x, three shots).
- From there to the pad every stretch without metal in both chips is 8-10 px (`tl5_tracks.py v 13670 8900 9170`:
  y 8980-8989, 9010-9019, 9024-9031, 9040-9049, 9064-9072), each on an edge of a row or box that crosses under the metal
  (view); the clean shot keeps the protected colours under it.
- It ends on the pad (`px.py col 13666 / 13670 9096 9176 2 metal,metal1,acid1b`): bright to y 9120 (200-221 / 157-229),
  the ring y 9122-9138 (16 px), the centre y 9140-9148 (183-203 / 162-176), the ring y 9150-9164 (15 px), no metal south
  of it. The two rings are equally long. Across the pad (`px.py row 9143 13640 13700 2 metal,metal1,acid1b`): west ring
  x 13654-13662, centre x 13664-13676, east ring x 13680-13692.
- It is a contact: green over red in the clean shot on the centre (167-176 / 179-197 / 100-112 on y 9142-9150 of x 13666), in the
  widened pad of the row.
- The strap's own contact (13653,8959) is the cell's (bright centre in a ring at about (13650,8955) in both metal shots,
  a hole in the cream poly in the clean shot; view).

### Piece E: the seven data-line contacts at y 8293 (x 13450, 13840, 14230, 14621, 15011, 15401, 15791; as drawn)

The three items at each are `rdp1`'s data line down to y 8300 (`trace/rdp1.txt`, `M 13455,6905 y8300 w=24` ...), the
cell's bus metal (row RF's copy, y 8051-8316) and this file's line from y 8300 to y 8815 (`M 13455,8300 y8815 w=24` ...):
one metal drawn by three items. The question is whether each data line runs through the pad of row RF's contact.

- All seven do (`mosaic.py 13415 8225 80 140 --offsets "0,0 390,0 780,0 1170,0 1561,0 1951,0 2341,0" --scale 2.1`, chip
  2's metal shot and the clean shot): the same picture as piece C, the line into the pad from the north and out of it
  south at its own width, the pink strip under it unbroken south of the land's box.
- `tl5_tracks.py v X 8230 8360` on each: south of the hole two bars, y 8295-8303 and 8307-8315, as in piece C. The
  longest stretch is at x 15796 (y 8296-8314 without metal in both on the centre line); it is the same two bars
  (`px.py col 15796 8280 8326 2 metal,metal1`: 75-103 / 90-97 on y 8298-8302, 145-163 / 151-167 between them on
  y 8304-8306, 98-107 / 68-102 on y 8310-8312; on x 15800 the middle is 203-209 in chip 2), and the line's body south of
  them is x 15791-15803 (`px.py row 8320 15770 15824 3 metal,metal1`: 190-234 / 136-227).
- The hole's bright centre is y 8282-8294 on x 15796, 5 px north of the drawn centre and inside the drawn contact.

## Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `db_b0`..`db_b6` | metal | x 14236, 14626, 15016, 15407, 15797, 16187, 16577 at y 9540, going north | through | data lines of the lower array; `bust` draws each on north from here to its end contact (run 4, piece `lb`) |
| `db_b7` | metal | ends at (13845,10567) | - | top end of s0's data line |
| `hc7`..`s7` | metal | joined to rdp3's at y 10700 (x 13931, 14321, 14712, 15102, 15492, 15882, 16272, 16663) | in | compared with R0; not driven here; top ends y 10220 (s0), 9705 (others) |
| `wr_r0` | poly | (13750,10815) going west to rdp3's pad | in | R0 load strobe = `wr_r0` |
| `h_eq_r0` (= `h_eq_r0`) | metal | 13434,10700 going south (track L2) | out | high when c = R0 |
| `h_eq_r0half` (= `h_eq_r0half`) | metal | 13348,10700 going south (track L0) | out | high when c_s1..s7 = R0_s2..s7,s0 |
| `db_b7` | metal | 16838,9440 going north | through | the thin line on s7's strap track (`bust` draws it north, `rdp3` south); one metal, no contact in comparators D and C (run 4, piece `t16838`) |
| `wr_r4` | metal | 13391,10700 going south (track L1) | in | R4 load strobe = `wr_r4` |
| `wr_r6` | poly | 13340,8295 going west | in | R6's write strobe: `mrach` draws the row on west from x 13425 to its track T0 (the two overlap under the rail x 13393; "Run 5", piece `ex`) |
| `rc_eq_r4` | poly | 13340,8339 going west | out | high when uc = R4 |
| `db_b0`, `_s0`..`_s5` | metal | x 13455, 13845, 14236, 14626, 15016, 15407, 15797; north at y 8051, south at y 9075 | through | data lines of the upper array |
| `rc0`, `_s0`..`_s5` | metal | x 13541, 13931, 14321, 14712, 15102, 15492, 15882; north at y 8051, south at y 9075 | in | compared with R4 (and by rdp1's comparator with RF) |
| `r6_b0_q`, `_s0_q`..`_s5_q` | poly | x 13707, 14097, 14487, 14878, 15268, 15658, 16048 (22 wide) at y 8048 going north | out | RF's bits, into rdp1's comparator |
| `r7_b0_q` (`rdp2_t13714` (old name)) | metal | 13714, y 7292-9114 | - | the thin line on sm1's strap track: bridged to the strap of `r7_b0` (run 2), foot pad (13717,9103); no port left |
| `r4_b0_q` (`cnt_bus_b` (old name)) | poly | 13415, y 9395-9413, going west | out | R4's bit 0, onto `mrach`'s row (run 2, piece `cb`) |
| `r7_b0_q` (`cnt_bus_c` (old name)) | poly | 13415, y 9438-9457, going west | out | R7's bit 0, onto `mrach`'s row (run 2, piece `cc`) |
| `vss` | metal | x 13393, 13783, 14174, .., 16125 (8) at y 8040 going north; x 16516, 16906 at y 9540 going north | - | rails. x 13393 turns east at its foot (y 9230-9278) into the head of the lower piece of x 13783 (run 2, piece `sup`); the upper piece of x 13783 ends at y 9067 (review round 3; drawn to y 9100 until then) |
| `vcc` | metal | x 13600, 13990, .., 15942 (7) at y 8040 going north; x 16332, 16723 at y 9540 going north | - | rails. x 13600 runs on to y 9234 and east into x 13990 (run 2, piece `sup`) |

`r0_b7_q` (R0 bit of slice s0) leaves the region for 14 px at (16950-16964, 9480 to
10020) and comes back; nothing else is on it out there as far as seen (`east1.png`).

## Ambiguities

- **Correction to rdp3 run 2 (already made by its run 3):** RB is R2, not R0; R0 is RC.
  The alias in `trace/zz_joins.txt` that joined R0's strobe to R2's piece was wrong and
  has been removed (its comment there records it).
- **AMB-1, buried contact of comparator D's exit** (14308-14347 x 9518-9560). Larger than
  the ones in the other three bands (38 x 40 against 26 x 22) and the poly reaches it
  straight from the west instead of from above. No metal over it in either metal shot,
  heavy outline, lighter inside, directly on the tab above the strip: read as a buried
  contact. If it were not one, comparator D's line would have no exit.
  **Read again 2026-12-22 (run 3, piece `l0`, and review round 2): the join is the adopted reading, and the box is
  `?B` in the trace.** For it: on the rows y 9526-9531 poly's colour runs from the row into the box across a line
  2-3 px wide (five shots, tracer and reviewer); the row's two edge lines run on as the box's north and south
  outlines; field lies north and east of the box and no other poly reaches it; south of its centre the box reads as
  comparator C's does. Against calling it seen: on the rows y 9534-9545 the sliver between the row's end and the
  box (x 14309-14316) is neutral or green in both chip-1 stripped shots (poly-coloured in the two metal shots and in
  chip 2's stripped shot); comparator C's certain entry is one dark band without such a sliver in the clean shot;
  the overlap of poly and diffusion inside the box is not seen in any shot. If the box were not a contact,
  comparator D's strip and the wire to track L0 would be two nets (`tools/unsure.py --names '^h_eq_r0half$'`: 2
  pieces without the uncertain items), the strip with a load and no user, the latch in `bd1`'s column with no
  driver. What would settle it: nothing more in these photos; the simulation (does the half-line match behave).
- **AMB-2, right-end VSS lands** of both comparators (16886-16940 x 10398-10475 and
  x 9877-9954) and of RC (16878-16926 x 10659-10744): placed where rdp3's bands have
  them; seen as tan areas with contact specks at 1.3x and 2x, not at tracing zoom.
  **2026-12-23 (run 5, piece `lands`): read at 4.2x in both metal shots and the clean shot; each is a closed box with
  its contact, as drawn. Closed.**
- **AMB-3, the through line x 16838** lies over the q input poly of s7's XORs for its
  whole length. No contact ring seen at 2x (`ov_right.png`); not looked at closer.
  2026-12-22 (run 3, by text only): the line is `db_b7` (`bust` draws it too, `bust.txt` line 159). `tools/t.sh rdp2
  tl5_tracks.py v 16838 9440 10575`: no stretch of 14 px or more without metal in both chips; the clean shot's two
  pale stretches of 60 px (y 9758-9818, 10279-10339) are the XOR's diffusion under the metal (tan 192/176/136, the
  metal bright over it, an edge bar at each end). Still not looked at on views (re-read item R73).
  **2026-12-23 (run 4, piece `t16838`): looked at on views, y 9430-10590, in both metal shots and the clean shot: one
  metal, no pad, ring, hole or arm. Closed for this file's stretch.**
- **AMB-4, RF's right-end VSS land** (16097-16145 x 8143-8228, `?D`, `?C`): placed as
  RE's (which was seen at 1.35x with its contact speck); seen at 1.4x only.
- **AMB-5, rails between the arrays** (`rz_l.png`, `rz_r.png`, 0.9x). The rails
  x 14174..16125 (VSS) and 13990..15942 (VCC) run straight through y 9080-9540 and are
  drawn so. Not drawn, because seen only at 0.9x: the upper array's VCC rail x 13600
  turns east in a wide strap at about y 9140-9190 and joins the rail x 13990; the VSS
  rail x 13783 is cut by that strap (upper piece drawn to y 9100, lower piece from
  y 9400); the lower piece appears to be fed by a wide horizontal piece at about
  y 9250-9290 from the foot of the rail x 13393. Each piece is labelled by what its
  cells' lands and loads use.
  **Corrected 2026-12-19 (run 2, piece `sup`): drawn, from cuts and 2.5-4x views.** The VCC strap is two bands
  (y 9186-9234 and y 9143-9191); the VSS piece from the foot of x 13393 lies at y 9230-9321 and the lower piece of
  x 13783 begins at it, at y 9273.
- Inherited from rdp3's cells: its AMB-1 (hold device), AMB-7 (T7's diffusion, `?D`),
  AMB-8.

## Review

Run 2's four pieces (`cb`, `cc`, `sup`, `r78`) as one batch; run 1 (2026-11-15) has no review of its own (Not done 2); its wiring outside the cells was reviewed with run 3 (round 2).

**Round 1** (2026-12-19, a fresh Claude Fable 5.2 reviewer; commit before it `ecae9414`; 22 images in
`cache/scratch/rdp2/review-1/`). **No finding changes which nets are joined.** One finding, geometry only:

| # | Where | Trace had | Photos show | Changes a connection? | Outcome |
|---|---|---|---|---|---|
| 1 | `r7_b0`'s cell, x 13677-13705, y 7328-7462 | the bridge `M 13660,7381:13716,7399` only | the strap wider east (to x 13692 at y 7330-7370) and joined to the track at y 7352-7376; a bar of metal y 7453-7460 from x 13690 to the track; a contact-like spot at (13695,7433), bright centre in a dark ring in both chips, not settled by the stripped shots; none of it in R6's and R4's cells | no: all on `r7_b0_q` (the spot lies on the cell's q drain) | **confirmed** with text maps of the two cells and 4x views in four shots (piece `cc`, above). Drawn: four `M` pieces and `?C 13693,7432 s=14x14`. `tools/t.sh rdp2 sameconn.py ecae9414`: connections identical; `.venv/bin/python tools/sameconn.py ecae9414` (all files): connections identical (2518 nets, 5401 transistors, 0 errors, 0 warnings before and after). The file's one uncertain item now. |

What the reviewer checked and found as claimed: the extraction and both equations; the bridge (no edge line between
x 13655 and 13721 at y 7388-7398 in either chip; two edge lines and open poly in R6 and R4); the through line
(`tools/eof_edgepair.py` over y 7300-9080: neither line on only 2 rows in chip 2 and 11 in chip 1; the numbers over
both tie boxes and the three controls reproduce; no pad, hole or arm in the R4 and R6 cells or either comparator; the
green at (13716,7341) is an edge band; the north end at y about 7290); `cb`'s metal from strap to pad and its contact;
the field gaps (to `rc6`'s pad at y 9419-9427 and x 13626-13630; row b's end against row c's upper row, x 13586-13594;
`cb`'s pad against `cc`'s row, y 9166-9172); the neck (poly in four shots); both columns straight under the supply
metals with no step, swap or hole, and the row order against `mrach`'s file; each supply piece one metal with its
rail (chip 2's bar at (13527,9267) is absent in chip 1); nothing undrawn in the nest; `r78`'s numbers.
What it could not check: the metal's body on the tie boxes' centre rows (edge lines only); whether the 9 px bar at
y 9325-9332 between the VSS band and the rail head is only a poly edge (too narrow for a gap); `r78`'s rows y 9836,
y 8295 and the column x 13394 other than by the under-rail measure; the inside of the `rdp3_lat` cell and `mrach`
west of x 13425.

Round 1: no findings that change a connection.

**Round 2** (2026-12-22, full review of run 3's batch of five re-read pieces, `l1`, `l2`, `l0`, `b7`, `zr`; a fresh
Claude Fable 5.2 reviewer; commit reviewed `68a02ba5`; 35 images in `cache/scratch/rdp2/review-2/`). It was told to
suspect: whether the row reaches the exit box of comparator D and whether that box is a buried contact; a row
stepping one track under the rail x 13783 or under any of R0 bit 7's sixteen rails; taps from the metals over the
rows; the column under the rail x 13393; the three head pads and the tracks L0-L2 (a second poly, an arm, two
metals end to end); the east corners of R0 bit 7's line and its west column against `h_eq_r0half`'s; the rails
x 15942 and x 13990 in the zone. **No finding changes which nets are joined.** Three findings:

| # | Where | Trace had | Photos show | Changes a connection? | Outcome |
|---|---|---|---|---|---|
| 1 | comparator D's exit box (14310-14346, 9520-9558), piece `l0` | `B`, and the notes said AMB-1 was "no longer open" | the join is not refuted, but not seen: between the row's end and the box's centre a line, a sliver of 7 px and a second line; the sliver poly-coloured in three shots and neutral or green in both chip-1 stripped shots on the rows y 9534-9545, red right across only on y 9526-9531; comparator C's entry is not the same picture | no (the same nets joined) | **confirmed as to the wording; the join itself undecidable.** The tracer's own 1 px profiles show the same sliver (`tools/px.py row 9533 ...`, `row 9537 ...`); `l0box_nn.png` (10x) looked at. The box is `?B` now, AMB-1 sets out both sides, `notes/operation.md` marks the half-line match's exit |
| 2 | R0 bit 7's row, x 13911-16964, piece `b7` | `P` y 9480-9494 | edge lines at y 9477-9480 and 9500-9503 in both metal shots on every column: the poly is about y 9481-9499 | no | **confirmed** (`tools/px.py col 16500 9466 9510 3`, `col 16723 ...`: dark at y 9478-9481 and 9499-9502, cream between). Drawn y 9480-9499 |
| 3 | the match strips of comparators D and C, outside the five pieces | `D` y 9563-9585 and y 10084-10106, straight | D's at y 9577-9594 at x 14290, 14620, 14776 and y 9553-9570 under the rail x 14381; C's at y 10076-10091 under the rail x 13990; the drawn rectangles overlap the real strips by 7-8 px | no | **confirmed, and more: the strip is a zigzag** (`tools/rdp2_stripy.py`, Not done 1). **Not redrawn in this run**: it is outside the batch, and wants its own survey of every step of three strips here and of `rdp3`'s and `rdp1`'s; proposed to the coordinator as a Re-read item |

After the fixes of findings 1 and 2: `tools/t.sh rdp2 sameconn.py 68a02ba5`: connections identical (362 nets, 567
transistors, 1 errors, 17 warnings before and after); `.venv/bin/python tools/sameconn.py 68a02ba5` (all files):
connections identical (2564 nets, 5418 transistors, 0 errors, 0 warnings before and after). The same two commands
against `9826a90c`, before run 3's own pad and contact moves: connections identical.

What the reviewer checked and found as claimed: `l1`'s row end with field west of it, the column under the rail
uniform cream from y 9062 to 9278 with no hole, ring, branch or step, 12 px of open poly between the rail's foot and
the pad, pad, hole and L1 with no contact on the rows it crosses; the rows of `l2` and `l0` with edge lines constant
within 2 px in both metal shots and straight under the rail x 13783, no pad or tap; the three head pads, each with
one poly, a hole, and metal leaving south only; L0, L1, L2 one metal each to y 10700 (the metals north of L0's and
L2's heads, `mrach`'s and `eof`'s, end 150 and 60 px short); `b7` without a step under any of the sixteen rails,
both east corners closed, field between its west column and `h_eq_r0half`'s all the way, the T2 metal ending at
the pad; the twelve rails of `zr` continuous (the narrowing of x 14565 at y 9250-9320 is `ucz`'s poly under its
edge; x 15942 is bright on its east flank through the contact ring); four blemishes on one chip only, not contacts
((13558-13562, 9840-9846) chip 1; (13600-13614, 10002-10016), (15408-15418, 9482-9490), (16714-16728, 9484-9488)
chip 2). What it could not check: the overlap of poly and diffusion inside the exit box; `b7`'s rail crossings at
4x (2x strips and measurement only); L0-L2 below y 10060 other than at 1.9x and by text.

Round 2 (at 68a02ba5): no findings that change a connection.

**Round 3** (2026-12-23, full review of run 4's batch of five re-read pieces, `lb`, `lc`, `lt`, `up`, `t16838`; a fresh
Claude Fable 5.2 reviewer; commit reviewed `c8191e0e`; 35 images in `cache/scratch/rdp2/review-3/`). It was told to
suspect: a contact of a T2 piece in one of the seven slices (over the tie box at y 8919-8947, at either end, in the
newly drawn stretch), and whether its south end is free; a contact of a bus line at y 10220-10313 or y 9700-9793, or a
break hidden in a dark bar; whether each top bar of the T2 tracks turns into the slice to the west, and a contact of
the bus line or the VSS rail on it; the bottom bar's T in s7 under the line x 16838; metal north of a c line's top
pad; a contact of the line x 16838 on the poly beneath it; anything one slice shows and its copies do not. **No
finding changes which nets are joined.** One finding, geometry only:

| # | Where | Trace had | Photos show | Changes a connection? | Outcome |
|---|---|---|---|---|---|
| 1 | the upper piece of the rail x 13783, outside the five pieces | `M 13783,8300 y9100 w=60` | the metal ends at y about 9066: bright to y 9064, its end edge at y 9067-9073, bare ground from y 9076 in both metal shots; the clean shot goes from protected pink to open colours at y 9076; only poly under the 34 px too many | no | **confirmed** (`tools/t.sh rdp2 px.py col 13783 9040 9110 4 metal,metal1,acid1b` and `col 13765 9052 9092 4 metal,metal1`: metal's yellow to y 9064, dark y 9068-9072, ground 157/137/85 from y 9076; the clean shot pink to y 9072). Drawn to y 9067; the Ports table corrected |

After the fix: `tools/t.sh rdp2 sameconn.py c8191e0e`: connections identical (362 nets, 567 transistors, 1 errors, 17
warnings before and after); `.venv/bin/python tools/sameconn.py c8191e0e` (all files): connections identical (2564
nets, 5418 transistors, 0 errors, 0 warnings before and after). The same two commands against `4f76659e`, before run
4's own redrawing of the T2 pieces: connections identical.

What the reviewer checked and found as claimed: the seven T2 pieces each one metal from y 8377 to y 9067 with free
ends and no contact, pad or arm (over the tie box both chip-1 stripped shots are solid, against the hole of the pad
(14669,10010); across the darkest stretch, y 8840-8890, both edge lines on nearly every row, against 0 of 51 on the
same cell rows of R0's row, which has no such metal; the pieces touch no other drawn metal or contact); the upper c
lines with exactly two holes each and no data-line contact outside the latch cells; sm1's c line over the exit box of
comparator E (13533-13558, 8376-8399) a pass-over, the same picture as five other copies under c tracks, no hole; no
metal on the strap columns of s0-s5; no extra metal at R6's bit 0; the bus lines without a hole at the buried box, the
band or the tie bar in any slice of either comparator (edge lines on 77 of 85 rows over y 10237-10321, against 9 of
85 on s0's empty column over the same cell); the rails without a break (the 15-17 px bars on the VCC rails are dark,
not bare ground); four holes on each lower c line (two on s0's) and bare ground north of every top pad; all six top
bars of the T2 tracks turning north into the west slice's q column, field east of each pad, no contact from the bus
line or the VSS rail; all seven bottom bars reaching the q column; the extraction's pairing (the c line of slice sK
against R0's bit of the next slice); the line x 16838 one metal with no hole, ring or arm; a green patch under s7's
bus line at (16582-16591, 10494-10512) a blot on chip 1 only. The full extraction (0 errors, 0 warnings) and
`tools/unsure.py` (only `h_eq_r0half`, run 3's `?B`).
What it could not check: the T of s7's bottom bar, which lies under the west edge line of the line x 16838 (it rests
on the clean shot and chip 2); "no contact" at the XOR's band under the bus lines by a hole test (the band is greenish
everywhere: it rests on no ring or pad and on the same picture in every copy); a break shorter than about 12 px
inside an edge bar; the lines beyond the region (`bust`, `rdp3`, `rdp1`).

Round 3 (at c8191e0e): no findings that change a connection.

**Round 4** (2026-12-23, full review of run 5's batch of four re-read pieces, `strips`, `ex`, `xor`, `lands`; a fresh
Claude Fable 5.2 reviewer; commit reviewed `343e201d`; 25 images in `cache/scratch/rdp2/review-4/`). It was told to
suspect: the raised pieces of the three strips (one diffusion from the tab to the step, at the y drawn, nothing else
meeting them), the west end boxes and the east ends, and the gaps between the cells, of which the tracer had seen
only four on views; a row of piece `ex` stepping a track under the rail x 13393, and the strobe's join to the loop's
foot; end (a) of `rdp2_xor`, T5's bar beside the neighbouring VSS strip, where the tracer's own profile shows no
field (a buried contact or a gate there, at the master and at copies), then end (d); the three lands, read from one
view each. **No findings.**

What the reviewer checked and found as drawn:
- `strips`: each raised piece one diffusion from the tab to the step (the open stretch between the VCC rail and the
  tie box plain diffusion in chip 2: metal shot 173/134/90 with blue 85-93, stripped shot red over green by 22-28;
  under the VCC rail tan in the clean shot without specks or a ring; 4-8 px of plain strip north of the tie box's
  band, by text maps at C and D, and at E under the strap metal; diagonal, riser and lower piece as the polygons:
  2.7x in three shots, the tab of C at 5x). The west ends close at x 13766, 14157, 13375 with pink field beyond, the
  east ends at x 16927, 16926, 16146 with no edge line beyond, and comparator D's poly column x 16946-16964 has no
  diffusion under it. Every gap between two cells seen at 2.2x in three shots: plain but for `rdp1`'s tab; its own
  scan at 4 px found no other run without a top or a bottom line; every rail crossing tan. `tools/sameconn.py
  87f1f222` identical for the package and for all files; `tools/unsure.py` lists only `h_eq_r0half`.
- `ex`: the two rows cross the rail straight with field between them at both edges and no line linking them (4.4x,
  four shots, and the text map); the strobe's top edge line stops at x 13398, where the foot arrives: one L; the
  exit's row continuous to x 13552.
- `xor`: all four ends free at all 22 copies (four shots, overlays of the copies). End (a): the bar's end lies at
  x 14570-14573 of the master's coordinates at every copy (drawn x 14568; not redrawn, inside an edge line's width,
  and the cell's west neighbour is 7 px away either way), also at the three copies that have field and no strip to
  the west; its colour is poly over field (213/150/107 against 240/155/117 on the channel); the strip's edge line
  runs past unbroken and the strip is plain, so there is no box; field is seen south of the end. End (d): chip 2 has
  field between G1's row end and G2, and 45 px of field north of G2.
- `lands`: closed cream boxes with specks, a ring with a bright centre in both metal shots (4.2x).
- Not layout: a dark smudge at (13377-13389, 8306-8312) in the clean shot only; blemishes on one chip's metal at
  (13408,8297), (13578,8412), (14766,10434); dirt on chip 2's stripped shot at (16805-16845, 9825-9832).

What it could not check: **field itself at end (a)** at the 19 copies that have a strip: the strip's edge line and
the poly's rim abut, 8-10 px from the line's centre to the poly's body, and the greenish pixels of chip 1's fringed
shot there (at four copies) are no proof, since a diffusion edge under poly reads the same; the reading "free end"
rests on the points above (so the tracer's sentence on comparator D's slice s4 in "Run 5", piece `xor`, is not
evidence by itself). The tab joins (AMB-1's box in D, the boxes in C and E) were not re-read; the strips inside
the cells were checked by the edge-line scan and 1.1x overlays only, except in the three slices with the load.

Round 4 (at 343e201d): no findings.

### Round 5 (2026-12-24 12:27 -0600): full review of run 6's batch (re-read item R11)

One fresh reviewer (Claude Fable 5.2), at commit 3762f312; images in `cache/scratch/rdp2/review-5/` (15). The batch:
pieces A-E of "Run 6", every one claimed as drawn, with no geometry changed. It was told to suspect: the short neck
between the two pads of the data lines x 13845 and x 14235 (two pads end to end, trap 33); in piece D the bar at
y 8980-8986 south of the strap, each dark stretch on the way south and the arrival at the pad (13670,9143) (trap 30);
in piece B whether the 9-10 px between the track and the pad's centre is a ring wall or a gap; a rail cut at the row
boundary (trap 11); and a copy in pieces C and E that differs from the others.

What it checked (4x views in two or three shots, mosaics of the copies in both metal shots and the clean shot, colour
profiles, the two-chip metal test, `tools/unsure.py`), and found as drawn:

- **D**: at `r4_b0` the metal is yellow to y 8978, one dark line y 8982-8986, yellow again from y 8990 in both chips; at
  the copies x 14060 and 14450, where the strap ends, there are two lines (y 8970-8972, 8982-8986) with open poly south
  of them. No other copy of rows RE and RF runs on (mosaics; `r4_b6` by the metal test only). The dark stretches on the
  way south are 8-10 px each, on the edges of the poly rows in the clean shot; the pink protected strip is unbroken
  y 9022-9128. At the pad the stretch y 9122-9138 is two lines (the poly pad's top edge y 9124-9128, the ring
  y 9132-9136); no metal leaves the pad west, east or south; the contact has a bright centre in both metal shots, a green
  hole in the clean shot, a neutral hole in chip 2's stripped shot and a widened pad. The metals east (x 13697 on) and
  west stay apart along the whole run.
- **C**: the bar y 9066-9072 is on all six lines at the same y (the land's south edge), no deeper on the two short lines
  than on the through lines; the neck y 9074-9078 has full metal brightness in both chips and runs straight into the
  lower ring (north wall about 14 px, south wall 12-14 px); each lower pad has a green hole in the clean shot (chip 2's
  stripped shot shows no clear hole at (14237,9100): that contact is `bust`'s); no arm leaves any pad.
- **B**: one outline round track and pad in three shots; the stretch x 13894-13902 is lighter in chip 2 (red 92-95) than
  the ring's east wall (36-45); the track tops at y 9700-9702 with no metal north of it (y 9623-9704); the hole shows in
  the clean shot and in chip 2's stripped shot.
- **A**: all nine rails are full-width bright metal across y 10700 in both metal shots; the dark lines are the stepped
  diffusion box of the clean shot; each contact is a ring inside the rail, with pits in the clean shot.
- **E**: all seven lines pass through the pad, north and south.

Not checked by it: the data lines' stretch y 8576-8643 over the comparator cells, where the metal test fails on all
seven copies alike (seen only on a 2.5x mosaic, where the metal looks continuous; outside this batch, and re-read by
run 4's piece `up`); the rails beyond y 10620-10780; `bust`'s polys leaving the lower pads; the cells' interior away
from the listed contacts.

Findings: none.

Round 5 (at 3762f312): no findings.

## Not done

Nothing known undrawn in the region, and no re-read item is left open for this file. `trace/rdp2.txt` has two uncertain
items: the probable contact `?C 13693,7432` in `r7_b0`'s cell (it decides no connection: "Run 2", piece `cc`) and
`?B 14310,9520:14346,9558`, comparator D's exit (AMB-1: not decidable from the photos; the simulation may say). What is
left is not this file's tracing:

1. **The arrays of the package's first run were never reviewed as a package** (2026-11-15, before the review rule): they
   are copies of `rdp3`'s cells compared by `tools/rdp3_cmp.py`, and `rdp1` run 2 reviewed the same cells. Everything
   this file draws outside the cells has been re-read and reviewed since (runs 2-5). A full review of the cells belongs
   to `rdp3`'s masters.
2. **`rdp3`'s cells, as placed here** (geometry only; "Run 5", piece `strips`): `rdp3_mpd`'s notch lies 7-16 px east of
   where it is drawn; `rdp3_mpd1` has the notch too and is drawn 13 px (land) and about 29 px (gate arm) short at its
   west end. For R95's `rdp3` part (**done in `rdp3` run 7, 2026-12-27**: the cells fit at this file's 23 copies; left here for R95: a tab at the tie box in three polygons). Also R80's last question (does the latch cell's strap-track piece touch the q drain
   it sits on) and R99 are `rdp3`'s. And at row RC's west end (the copy `r0_b7`, under the rail x 13783) the cell's VSS
   land ends at y about 10692: its contact (30 x 58) and corner piece are drawn 25-50 px further south, over field
   ("Run 6", piece A; the same nets).
3. What `tc1_o2950` and `tc1_o4280` do is `tc1`'s (both equations are marked by `tc1`'s own uncertain items).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- Not done, the left bundle's L2 piece and the bar to L7: drawn by `eof` (piece `r4`), as `rc_eq_r4`.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- "Inherited from `rdp3`'s cells: AMB-7 (T7's diffusion, `?D`)": firm at all 45 copies (`rdp1` run 2, `tools/rdp1_t7.py`; `trace/rdp2.txt`, a21e60fe). The VSS land at
  (16121,8171) is read and firm (3cd1307b).
- Not done, "x 16160-16950, y 8100-9440: vertical metal lines right of the upper array": all drawn (`r3d`, `bust`, `rdp1`).
- New here: the drivers of `r4_b0_q` and `r7_b0_q` (row `rdp2` (continue)); R77, R78.

## Corrections (coordinator, from the handoff of `rdp3` run 5, 2026-12-26)

- Geometry, not changed: the supply rails (x 13990 + 390 k, y 9540-10700) are drawn 7-9 px west of their bodies, as `rdp3`'s were.
- The cell `rdp3_lat`, which this file places, has its strap on its edge lines now (x 14824-14858, was x 14813-14851) and carries the rail's extra 10 px on the west through the latch. This file's
  own rails are straight and lack the notch beside the strap's pad (12 px deep on the east edge). Geometry only.
