# rdp3: right datapath, lower rows

Region: x 13350-16950, y 10700-12900, plus x 13350-15800, y 12900-13480.
Trace: `trace/rdp3.txt`. Scratch: `cache/scratch/rdp3/`.
Own tools:
- `tools/rdp3_sharp.py`: view.py with an unsharp mask.
- `tools/rdp3_strips.py`: montage of vertical strips, for following per-slice lines.
- `tools/rdp3_cmp.py`: compares copies of a rectangle with their median, block by block,
  as text (no image needed), and can save the median as a composite. Every instance
  below was checked with it. Composites: `rdp3_w16` (x 14490-15010, y 11690-12445, the
  whole period of a slice: comparator cells and latch, median of 12 inner slices of both
  bands), `rdp3_p16` (narrower, all 16), `r0w` (the AR cells).
- `tools/rdp3_boxstat.py`: mean colour of small boxes in all shots, by class, with R-G of
  the clean shot: tells a metal contact on poly (olive, R-G -22..+7, bright in `metal1`)
  from a buried contact or diffusion under metal (tan, R-G +30..+40).
- `tools/rdp3_prof.py`: colour profile along a row or column, on the die or a composite,
  with R-G per layer, in columns that line up.
- `tools/rdp3_t7.py`: the measurement that settled T7 (strip against field and diffusion
  references, 16 slices, three shots).
- `tools/rdp3_jogs.py`: for a bundle of vertical tracks, where metal crosses the gaps
  between tracks (jogs) and where a track has no metal. `tools/sel_tracks.py` bridges
  gaps up to 14 px and so reads two nets that share a track across a jog as one line.
- Run 4's, all text: `tools/rdp3_r11.py` (each pad against each metal that passes it; `--on`: each metal drawn on a
  pad), `tools/rdp3_gap.py` (the gap between the latch cell's strap and track at every copy),
  `tools/rdp3_mundrawn.py` (metal in a box that no file draws), `tools/rdp3_rails.py` (a rail's bright body),
  `tools/rdp3_t2.py` (the T2 pieces: edge lines, ends, flanks).
- Run 5's: `tools/rdp3_r6.py` (from a contact outward along a vertical metal, row by row: the line's edge lines, the
  pad metal's, the bright body, in both metal shots and the clean shot; R6, R101).

Slice tags and columns: s0..s7 from the left; sK has its VSS rail (left edge of the
slice) at x 13783 + 390 K, i.e. s(K) = right-datapath column c(K-1); s0 lies left of c0.

## Status

- Traced, placed and checked: the address register row AR (5 latches), the two 8-bit register rows RA and RB (16
  latches), under each a full 8-bit equality comparator (per slice a true XOR of the register bit with a per-slice
  line `c`, and a pull-down on a row-wide wired-NOR line with one load), the exits of both equality lines, the
  left-edge bundle and the routing zone between RA and AR. 256 transistors; no error, no open net.
- **RB is R2 and RA is R1; R0 is `rdp2`'s row RC, the row above** (run 3: the bundle steps one track left at y
  12300-12540). `h_eq_r2` is "c = R2" (horizontal sync position), `h_eq_r1` "c = R1" (horizontal displayed). Each
  leaves through a buried contact in slice s1 onto a poly line west to bundle track L3: `h_eq_r2` north (13478,10700,
  into `rdp2`), `h_eq_r1` south (13434,13480, on in `trunks` to `bd1`'s track k8). Neither is gated or latched here.
  `rdp2`'s `h_eq_r0` crosses the region in the bundle (in on L2, out on L1 at (13391,13480)) with no contact.
- **Runs 4 to 7 (2026-12-23 to 2026-12-27) were re-reads; none changed a connection.** Run 4: R11 (every pad
  against every metal that touches or passes it), R99 (the sixteen T2 pieces: 692 px, no contact, pad or arm), rails
  no file drew. Run 5: R6 with R101's test (every vertical metal is one metal between its drawn ends; at 139 pad sides
  the metal is seen up to the hole), two rails drawn on south to `bd1`'s. **Run 6: R15** (the notes' tables say what
  `hcj`, `wrj`, `trunks`, `eof` and `mrach` have since drawn), **R78** (every long row drawn as poly is poly), **R74**
  (no row steps a track under a rail: 183 crossings by the edge lines of both metal shots, `tools/rdp3_r74.py`),
  **R66 and R71** (the free poly ends and dead strip ends of the cells are free; T5's bar at all sixteen copies,
  `tools/rdp3_ends.py t5`), **R73** (the latch's thin track x 14886 has no arm at any of the 21 copies). Nothing in
  `trace/rdp3.txt` changed in run 6.
- **Run 7 (2026-12-27): R95, R12, R102**, geometry only. The two match strips are drawn as the pieces they are
  (ten each, between the cells' own diffusions, on their edge lines), and the cells `rdp3_mpd` and `rdp3_mpd1` have
  their outlines as measured at all 61 copies in `rdp1`, `rdp2` and here (the notch, `rdp3_mpd1`'s raised piece and
  top arm). The hold device's strip is firm: one diffusion from the land at x 14720 to the `d` contact's land, read
  at all 21 copies; **the file has no `?` item left**. The four right-hand rails and `db_b7`'s thin metal are redrawn
  on their edge lines through the diagonals (y 12440-12900). Tools: `tools/rdp3_r95.py`, `tools/rdp3_hold.py`,
  `tools/rdp3_diag.py`.
- Ports: `ports.d/rdp3.txt` (59 signal ports, every one joined, no open end: `tools/openports.py --prefix rdp3`). The
  data lines of slices s0..s7 are `db_b7`, `db_b0`..`db_b6`.
- Left: no re-read item that names this block; details of geometry and two questions about purpose (see Not done).

## Inventory

Slices: 8, pitch 390, numbered s0..s7 from the left. In slice sK:

| x (s2; add 390 per slice) | What |
|---|---|
| 14565 | VSS rail (60 wide); a ninth one at x 16906 right of s7 |
| 14626 | bus line (data), `rbus_bK` |
| 14673 | metal piece y 11738-12430 in each band (692 px: through the comparator and the latch row below it; run 4, 2026-12-23: runs 1-3 had it end at y 12200), no contact ("T2") |
| 14712 | `hcK`: the line the register bits are compared with |
| 14772 | VCC rail (56 wide) |
| 14886 | strap inside each latch cell, no contact; in s7 a through line (x 16838), which is bus line s0 (see "Routing zone") |

Rows (band B = band A moved up by 846; the two bands are identical from the top of the
comparator down, measured: block correlation 0.93-0.98):

| y | What |
|---|---|
| 10561-10831 | register row RC (rdp2's; the region's top edge y 10700 cuts through it) |
| 10831-10925 | gap: the poly line of `h_eq_r2` at y 10846-10867 (from slice s1 west to the bundle); RC's strobe poly is at y 10800-10830 |
| 10925-11056 | band B match pull-downs (`rdp3_mpd`), `h_eq_r2` strip at y 10930-10952 |
| 11056-11321 | band B XOR cells (`rdp3_xor`) |
| 11321-11591 | **register row RB = R2** (`rdp3_lat` upside down), strobe poly y 11558-11586 |
| 11591-11775 | gap: empty field except the poly line of `h_eq_r1` at y 11693-11713 (from slice s1 west to the bundle) and the rounded top ends of the T2 pieces at y 11738 |
| 11775-11905 | band A match pull-downs, `h_eq_r1` strip at y 11776-11798 |
| 11905-12167 | band A XOR cells |
| 12167-12437 | **register row RA = R1** (`rdp3_lat` upside down), strobe poly y 12404-12432 |
| 12437-13010 | routing zone: poly lines east-west under the rails take the bus lines to the lower right and the c lines to the lower left (traced, run 3) |
| 13010-13280 | **row AR**: 5 latch cells under slices s1..s5 |
| 13280-13500 | the five AR outputs, nested L-shaped lines going right |

Left of the array, x 13348-13825: a bundle of 12 vertical metal tracks on a 43.4 px
pitch, L0..L11 at x 13348 + 43.4 k (bd1 calls the same tracks k6..k17 at y 14700).
L10 and L11 exist only below the array (L10's place is the first VSS rail higher up).
See "Left-edge bundle" under Logic.

Below the array the rails shift: the first VSS rail (x 13783) narrows and steps right at
y 12631 to x 13912; the four right-hand rails run diagonally down-left between y 12450
and 12960 (VCC 16332 to x 16215, VSS 16516 to 16428, VCC 16723 to 16520, VSS 16906 to
16690).

Rails: which is which was settled by the first run (both loads of every latch hang from
the x 14772 + 390k rail, which also runs into the decode array's VCC bus). All new
cells agree: every load strip starts on a land contacted by that rail.

## Logic

### Latch cell `rdp3_lat` (traced)

Master at x 14597-14987, y 13010-13280 (slice s2 of row AR). 6 transistors:

```
a   <- bus      pass transistor T1 while the strobe is high        70/28 (was 34/28: corrected by `areg`, 2026-11-17, all 59 copies)
n2  = NOT a     pull-down 51/22, load 30/52
q   = NOT n2    pull-down 52/22, load 28/49
a  <-> q        hold device, gate tied to VSS, 22/82 (see below)
```

- Bus contact at the strobe edge of the cell; strip under the strobe poly's loop (T1);
  buried contact to the poly that is the first inverter's gate (node a).
- q is in the same sense as the bus. It leaves by a buried contact on the output land
  onto a poly strip (down in AR, up into the comparator in RA/RB).
- T_a's source is the VSS land of the next slice to the right; the last cell of a row
  has a land under the rail to its right (AR: x 16125; RA/RB: ninth rail, x 16906).
- **Hold device (was AMB-1/AMB-2, read on the composites at 6-7x in three shots).** The
  poly band along the cell edge is contacted to the VSS rail (AR 14562,13256) and
  widens under the VCC rail into a block, AR 14727-14809 x 13206-13272. Two thin dark
  lines cross the block at y 13223 and 13246: what the first run saw as three stripes
  S1/S2/S3 is one piece of poly with the edges of a diffusion strip showing through
  (the gaps between the "stripes" are 3-5 px, far below any spacing rule; in the slot
  between the c track and the VCC rail, where the poly shows in open colours, S3 and S2
  look joined, which agrees but is not decisive on its own). The strip runs from the feedback land (node a, buried contact) to the
  output land (q). So: a transistor a <-> q, W/L about 22/82, gate at VSS. An
  enhancement device would never conduct, so it is believed to be depletion mode: a weak
  feedback that holds the latch and that the bus overpowers during a write. The
  transistor is tagged `kind=hold`. Not visible: the implant. (The strip was drawn
  uncertain, `?D`, for its two ends under a metal's edge line each, until run 7,
  2026-12-27: both ends are read at all 21 copies, "Run 7", piece `hold`.)

### Rows RA, RB (traced): 8 bits each

`@inst rdp3_lat ... rot=180` at dx -782, -391, 0, 390, 780, 1170, 1560, 1951 and
dy -853/-854 (RA), -1699/-1700 (RB). The cell is the AR cell unchanged: the first run's
doubts about the cell's upper edge were the hold device's stripes and poly seen between
metal lines. Differences are outside the cell: the bus line and the c track run through;
q goes up in poly.

- Strobe `wr_r1`: row poly; right end free (ends at x 16925); at the left end it
  turns down at x 13782 under the first VSS rail to a pad with a contact at
  (13823,12700); thin metal on bundle track L11 (x 13825) goes down from there and
  leaves the region at y 13480.
- Strobe `wr_r2`: row poly; right end free; runs on west to a pad with a contact
  at (13648,11571); metal goes down on track L7 (x 13651), **jogs left at y 12357 onto
  track L6 (x 13608)** and leaves the region on L6.
- Which registers (run 3; the lower ends are bd1's table of tracks at y 14700, the
  stretch y 13480-14700 between the two regions was checked with `tools/rdp3_jogs.py`
  in both metal shots: no jog, and no break longer than a poly line passing under):
  - `wr_r2` arrives on L6 = bd1's k12 = `wr_r2` (contact 13609,14956).
    **RB = R2** (horizontal sync position).
  - `wr_r1` goes down L11 to y 14000, **jogs left onto L10** (x 13782; seen,
    `cache/scratch/rdp3/l11_jog.png`) = bd1's k16 = `wr_r1` (contact 13785,14913).
    **RA = R1** (horizontal displayed). The metal on L11 below y 14050 is another net
    (bd1's k17, which comes from a track at x 13868 by a jog at y 14050); the piece of
    L10 above y 13893 is a third net (ends there on a contact to a poly line going west).
  - `wr_r0` (bd1's k13, x 13652) comes up L7, **jogs right onto L8 at y 12400** and
    ends on the contact (13690,10815) on the west end of the strobe poly of row RC, the
    register row above RB, which is rdp2's. **RC = R0.** Drawn here as `wr_r0`.
  - The three rows from the top are therefore R0, R2, R1: the order of those three
    select columns in the decode array.
  - Run 2 had RB = R0 from a track scan of L7 "continuous from y 11566 to 15000". It is
    not one line: at the jog two nets share the track 22 px apart, and
    `tools/sel_tracks.py` bridges gaps up to 14 px on either side of a dark line.
  - On chip 2 the `wr_r0` line has a 10 px dark gap at (13652,12708). Chip 1's metal is
    unbroken there and nothing lies under it: dirt or a scratch on that die, not layout.

### Comparator (traced): `rdp3_xor`, `rdp3_mpd`, `rdp3_mpd1`

Per slice, master s2 of band A (x 14545-14952, y 11776-12167):

```
nor = NOR(c, q)              load 31/58;  T6 gate c 41/24;  T7 gate q 36/22
x   = NOT(nor + c.q)         load 27/50;  T5 gate nor 40/23; series pair c 72/25, q 72/24
eq  = NOR(x of 8 slices)     per slice 269/23 (s1: shorter); one load 67/42, in slice s1
```

so x = c XOR q and `eq` is high when the register equals the eight `c` lines.

- `c` reaches the cell on the x 14712 track through two contacts onto poly pads:
  (14720,11936), poly east under the VCC rail to gate G1 (x 14853-14878), and
  (14715,12121), poly west = gate of T6.
- q comes up from the latch in poly at x 14879-14901, jogs right at y 12095 and is gate
  G2 (x 14901-14925); on the way it crosses the nor node (T7).
- x is a diffusion node (band under the bus at y 11937-11961, strip down the left to
  T5, strip east at y 11963-11978 to the series pair). A tab (14624-14644 x
  11913-11942) carries it up to a buried contact on the pull-down's gate.
- Match pull-down `rdp3_mpd`: C-shaped gate round a VSS diffusion (land and contact at
  14562,11870); outside the C the diffusion is the `eq` line, a strip y 11776-11799
  that runs through all eight slices (under the VSS rails) and ends dead under the
  first rail (x 13767) and under the ninth (x 16928). Its top edge is notched 11 px
  down (to y 11787) across x 14617-14807 of each regular slice, under the bus, T2 and c
  tracks (both stripped shots; drawn so in run 3), and in slice s1 it runs 12 px higher
  from the exit tab to the load (corrected 2026-12-27, run 7: the figures are those of
  "Run 7", piece `strips`; it read y 11776-11798, x 13768, x 16925, 10 px, y 11786 and
  x 14610-14795). None of those tracks has a contact
  to the strip: under T2 the strip is the same flat tan as under the c track and the
  bus line, which cannot have one.
- **Exit of the `eq` line (run 3).** In slice s1 a tab of the strip comes up under the c
  track (x 14314-14336) to a buried contact (box 14312-14338 x 11744-11766 in band A,
  y 10898-10920 in band B) on the end of a poly line. The line runs up 50 px, then west
  through the gap above the band (band A y 11693-11713, band B y 10846-10867), under
  slice s0's lines and rails and under bundle tracks L4..L9 without contact, to a pad
  with a metal contact on track L3: (13479,11703) and (13477,10857).
  - The box is a buried contact and not a contact to the c track that passes over it
    (run 2's reading, "feed of c_s1"). Measured with `tools/rdp3_boxstat.py`: inside the
    box the clean shot is tan, R-G = +37 (band A) and +34 (band B), the same as the eq
    strip under the same track (+38, +32); the 24 known metal contacts from the c tracks
    to poly pads give -22..+7 (one +29) and are bright in the chip-1 metal shot
    (180-212), the box is not (125-140, as the strip: 136-160). A column profile down
    x 14322 shows poly (R-G +63..+99) down to the box and diffusion colour, not field,
    from the box to the strip. Both bands show the same structure
    (`cache/scratch/rdp3/eq_tab_c.png`, 6x, both bands side by side).
  - A contact to the track would also tie c of slice s1 to both eq lines.
  - `h_eq_r2` goes **north** from (13477,10857) on L3 and leaves the region at
    (13478,10700); by scan the metal runs on to about y 9960. `h_eq_r1` goes **south**
    from (13479,11703) on L3, jogs left at y 12530 onto L2 (x 13434) and leaves the
    region at (13434,13480); that track is bd1's k8 (corrected 2026-12-27, run 6, R15: it read "which bd1 has not
    traced"; `trunks` draws the stretch y 13470-14700, `M 13434,13470 y14700`).
  - Nothing gates or latches either line inside the region: wired NOR, one load, poly,
    metal.
- Slice s1 (`rdp3_mpd1`): the C is shorter (right arm at x 14352-14372) and the room is
  taken by the load of `eq`: VCC land with contact (14403,11862), strip east under a
  gate block (14455-14497 x 11812-11915), up at x 14502-14524 to the `eq` strip; the
  block's neck ends on a buried contact on the strip (14473-14499 x 11774-11803).
- **T7's diffusion (14808-14945 x 12128-12164): settled in run 3, it is diffusion, the
  gate is a true XOR.** Run 2 left it uncertain because the part left of the q poly
  (x 14818-14872), which is not under metal, has roughly the colour of field in the
  clean shot. Measured (`tools/rdp3_t7.py`, R-G of the strip against a field reference
  and a diffusion reference inside the same cell, all 16 slices):

  | Shot | strip | field (two points) | diffusion (node x) |
  |---|---|---|---|
  | chip 2 stripped | +22 (sd 2.8; range +17..+26) | +0.4 (sd 4.6), +2.7 (sd 4.8) | +20 (sd 3.6) |
  | chip 2 metal (area not under metal) | +38 (sd 2.3) | +27 (sd 4.8), +23 (sd 1.7) | +42 (sd 1.7) |
  | chip 1 clean | +8 (sd 25; -27..+65) | +16 (sd 3.8), +19 (sd 2.1) | +34 (sd 20) |

  In both chip-2 shots the strip is diffusion in 16 slices of 16, with no overlap with
  field. In the clean shot field is uniform from slice to slice (sd 2-4) while the strip
  scatters as widely as the known open diffusion does (sd 25 and 20) and lies inside the
  field's range in only 4 slices of 16: open thin-oxide areas have no stable colour in
  that shot here, which is why it looked like field in the composite. Three more things
  agree: (a) right of the q poly, in the margin protected by the VSS rail, a tab of the
  VSS land reaches towards the poly at exactly the strip's height (clean shot at
  x 14929: tan, R-G +15..+27 in 14 slices of 14, between dark edges at y 12126 and
  12162; pink field below); (b) the strip is outlined on all four sides in both
  stripped shots; (c) the buried contact that ties load L3's gate to its output
  (14847,12098) reaches the nor band and T6 only through this strip, so its left part
  must be diffusion whatever the colour.
  With T7: nor = NOR(c, q), x = c XOR q, eq = (register = c), which is what an equality
  comparator needs. T6 and T7 are the same size (41/24, 36/22). The AND-NOT reading
  (x = c AND NOT q) is excluded.

Believed: the `c` lines are the bits of the horizontal character counter (R0, R2 and
R1 are all compared with them, R0 in rdp2's band C). Then `h_eq_r2` is "counter =
R2", the start of horizontal sync, and `h_eq_r1` is "counter = R1", the end of the
displayed part of the line.

### Row AR (first run): 5 bits, the address register

Instances `ar_s1`..`ar_s5`. Data `db_b0`..`s5`; strobe `ar_load` (joined to
`ar_load` in zz_joins); outputs `arK_q` go right at y 13352-13481 with a poly
cross-under beneath each VCC rail (joined to `ar0`..`ar4`).

### Routing zone (traced, run 3): bus lines

`rbus_bK`: thin metal at x 13845, 14236, 14626, 15016, 15407, 15797, 16187, 16577
(K = 0..7) at the top edge y 10700, straight down, one contact per latch cell. Below
row RA, in the routing zone (poly lines 20 wide, east-west, under the rails; each end a
contact with a ring in the metal shot and a pad in the clean shot):

| Bus | Path below RA | Leaves the region |
|---|---|---|
| s0 | contact (13843,12505); poly east along y 12506 under seven slices; contact (16058,12506); metal link down x 16058; contact (16058,12831); poly east along y 12831, down at x 16798 | poly, (16798,12900) going south |
| s0, second branch | contact (16601,12830) on the same poly line; metal up x 16603, diagonally up-right between the rails, then north on **x 16838, the strap track of slice s7**, through bands A and B | metal, (16838,10745) going north (drawn to there; by scan it runs on) |
| s1..s4 | straight down into the AR cells; nothing else | (end in AR) |
| s5 | contact (15797,12744); poly east along y 12744; contact (16818,12744); metal south. The line itself goes on down to AR's cell s5 | metal, (16818,12900) going south |
| s6 | ends on contact (16187,12699); poly east along y 12700; contact (16862,12700); metal south | metal, (16862,12900) going south |
| s7 | ends on contact (16580,12570); poly down x 16583, east along y 12657; contact (16908,12656); metal south | metal, (16908,12900) going south |

So the through line on x 16838 that run 2 could not place (`rdp3_t16837`) is bus line
s0: the leftmost slice's data line is also carried up the right-hand edge of the array.

Bit order: nothing in the region shows which slice is which data bit (no carry chain;
the comparator treats all slices alike). Inference only: the address register takes
D0-D4 and uses s1..s5; s0, s5, s6, s7 leave together at the lower right.

### Left-edge bundle (traced, run 3)

Thin metal, 18 wide, tracks L0..L11 at x 13348 + 43.4 k. Between y 12300 and 12540
most lines step one track to the left going down, so a track number names a place, not
a net. Each net, from north to south (all drawn; overlay `ov_bun1.png`):

| Net | North end | Path | South end |
|---|---|---|---|
| `h_eq_r0half` | L0 at y 10700 | straight down L0 to y 12789, steps left to x 13307 | leaves the region west/south at (13307,12850); the track at x 13307 above y 12745 is another line, which turns west there |
| `rst_rc` | poly pad from the west, contact (13346,12829) | L0 | L0 at y 13480 (bd1's k6 = `rst_rc`) |
| `wr_r4` | L1 at y 10700 | L1 to contact (13390,12438); poly link east y 12426-12454 under L2, L3; contact (13522,12440); L4 | L4 at y 13480 = bd1's k10 = **`wr_r4`** (so R4's write strobe goes north on L1) |
| `h_eq_r0` | L2 at y 10700 | L2, jog left at y 12486, L1 | L1 at y 13480; on south in `trunks` to bd1's k7 |
| `h_eq_r2` | L3 at y 10700 | L3 down to contact (13477,10857) | (poly east to comparator B) |
| `h_eq_r1` | (poly from comparator A) contact (13479,11703) | L3, jog left at y 12530, L2 | L2 at y 13480; on south in `trunks` to bd1's k8 |
| `rc0` | L4 at y 10700 | L4 to contact (13522,12375); poly west y 12387-12407 under L3..L0 | leaves west at (13330,12397) |
| `rc1` | L5 at y 10700 | L5 to contact (13565,11920); poly west y 11910-11931 | leaves west at (13330,11920) |
| `rc2` | L6 at y 10700 | L6 to contact (13608,11438); poly west y 11429-11452 | leaves west at (13330,11440) |
| `rc_eq_r4` | L7 at y 10700 | L7, jog left at y 11507, L6, jog left at y 12313, L5 to contact (13565,12826); poly link east y 12815-12837 under L6, L7, L8; contact (13736,12826); L9 | L9 at y 13480; on south in `eof` (`M 13738,13475 y14695`) to bd1's k15 |
| `rc3` | L8 at y 10700 | L8 to contact (13692,10745); poly west y 10737-10758, down between L1 and L2 (x 13413), west y 10954-10976 | leaves west at (13330,10965) |
| `wr_r0` | contact (13690,10815) on RC's strobe poly | L8, jog left at y 12400, L7 | L7 at y 13480 = bd1's k13 = **`wr_r0`** |
| `wr_r2` | contact (13648,11571) on RB's strobe poly | L7, jog left at y 12357, L6 | L6 at y 13480 = bd1's k12 = **`wr_r2`** |
| `wr_r1` | contact (13823,12700) on RA's strobe poly | L11 | L11 at y 13480; at y 14000 it jogs onto L10 = bd1's k16 = **`wr_r1`** |

Lines that start in the routing zone and go south are c lines (next section): L3 from
contact (13478,12916) is `hc2`, L5 from (13565,12959) `hc1`, L8 from
(13692,12872) `hc3`, L10 from (13780,12786) `hc5`. Three poly lines pass
under the bundle on their way west: `hc7` (y 12744, then down x 13413 and west
along y 13004), `hc6` (y 13418) and, higher up, `rc3`.

Four lines from the north turn west one after another (`rc3` at y 10965, `rc2`
at 11440, `rc1` at 11920, `rc0` at 12397), towards the mid-right array. What
they are is rdp2's to say.

### Routing zone (traced, run 3): the `c` lines

`hcK`: thin metal at x 13931 + 390 K, from the top edge y 10700 down through both
comparators (two contacts per comparator cell) and both register rows (no contact). In
the routing zone each one is taken to the lower left:

| Slice | Path | Leaves the region |
|---|---|---|
| s0 | ends on contact (13933,12568); poly down x 13933, west along y 12744 under the first rail and the whole bundle, down between L1 and L2 (x 13413), west along y 13004 | poly, (13330,13004) going west |
| s1 | no contact in the routing zone; the track runs on through AR's cell s1 (no contact there) and ends on contact (14324,13458) below the row; poly west along y 13461, south at x 13871 | poly, (13871,13480) going south; `hcj` draws it on: a pad with the contact (13868,13632), metal south on x 13868, west along y 14041-14059 onto x 13825, south to bd1's k17 (`hc0`) |
| s2 | ends on contact (14712,12961); poly west along y 12961; contact (13565,12959) on L5 | metal, (13565,13480) south = bd1's k11 |
| s3 | ends on contact (15105,12917); poly west along y 12917; contact (13478,12916) on L3 | metal, (13478,13480) south = bd1's k9 |
| s4 | ends on contact (15496,12873); poly west along y 12874; contact (13692,12872) on L8 | metal, (13694,13480) south = bd1's k14 (`hc3`, which bd1 follows west into the mid-right array at y 15020) |
| s5 | ends on contact (15885,12830); poly west along y 12831; contact (14107,12830); metal south on x 14108 | metal, (14108,13480) south; `hcj`: it ends on a pad with the contact (14105,14022), poly west along y 14014-14035 and south-west from x 13612 to the mid-right channel's row end (13425,14212) |
| s6 | ends on contact (16276,12786); poly west along y 12787; contact (13780,12786) on L10 | metal, (13782,13480) south; `hcj`: ends on a pad with the contact (13782,13893), poly west along y 13884-13902 to the mid-right channel's row end at x 13425 |
| s7 | ends on contact (16666,12462); poly west along y 12461; contact (15668,12461); metal link down x 15668; contact (15668,12744); poly west along y 12744; contact (14065,12743); metal south on x 14065; contact (14065,13409); poly west along y 13418 under the whole bundle | poly, (13330,13418) going west |

- Two separate poly lines lie on y 12744 (c_s7's, x 14050-15683, and bus s5's, x
  15783-16833) and a third (c_s0's, x 13403-13943); likewise two on y 12831 (c_s5's to
  x 15900, bus s0's from x 16043). The gaps were checked: under the VCC rail at x 15942
  the clean shot is plain field colour, and the metal shot shows no poly edges at
  x 16022 (`tools/rdp3_prof.py`); between x 13950 and 14050 on y 12744 there is no poly
  (`rz_s0.png`).
- **Source of `c_s1`, and of all the c lines.** Run 2 had a poly line from the west
  feeding c_s1: that line is the exit of `h_eq_r1`. Nothing in the region drives any
  c line: all eight come past the top edge and all eight go out at the lower left.
  rdp2 finds no driver north of here either (the lines end at y 9705-10220 after R0's
  comparator). So the c lines are driven from the lower left: they **enter** at the
  eight lower-left ports above, each from the mid-right array or the logic below it
  (bd1 has two of them, `hc3` and `hc0`, coming out of the mid-right array),
  and run north through the comparators of R1, R2 and R0.
- **The track inside the latch cells (was AMB-6): continuous, no contact.** In both
  metal shots the track looks interrupted over the n2 load of every latch cell (AR
  y 13100-13170; only a 5 px bright line at x 14720) and its piece above seems to end on
  the n2 land. Measured in the clean shot, all 21 cells: the field just left of the
  load's gate block (14704,13118) and the load's channel (14724,13118) have protected
  colours (R 205-232 and 227-251; open poly would be about 136/86/60, open field
  157/137/101), and the nearest other metal is 36 px away, so metal lay over the load.
  The n2 land under the track is flat tan in 4 AR cells of 5 (no contact specks; the
  fifth has dirt). The track runs over the edge of the gate block, the edge of the load
  strip and the gate tie, which is why it photographs dark. A break would also leave
  comparator A's c inputs floating, and a contact would tie the n2 nodes of three
  registers together.
  **cdp2 reads the same cell differently**: its "track b" ends on the n2 land with a
  contact and is the latch's n2 output, the metal beyond the load being a separate
  piece. One of the two readings is wrong, or the cells differ in the metal; cdp2's
  ambiguity 2 (the n2 load looks protected "although no metal covers it") is the same
  observation that decides it here.
- In AR's cells s2..s5 the piece of this track inside the cell is an isolated stub: the
  clean shot shows open field above and below the cell at x 14712 + 390 k (and metal
  for s1), `ar1_trk`..`s5_trk`.

## Run 4 (2026-12-23): re-read items R11 and R99

Tom Seddon, on Claude Fable 5.2, 2026-12-23 17:54 +0000. **No connection changed.** Every pad of the block was
measured against every metal that touches or passes it (R11: as drawn); the sixteen T2 pieces were followed to their
ends (R99: 692 px, not 462; redrawn); three stretches of supply rail that no file drew are drawn. Connections before
and after (`tools/t.sh rdp3 sameconn.py e1bf6c52` and `.venv/bin/python tools/sameconn.py e1bf6c52`): identical.

Tools written for it, all text: `tools/rdp3_r11.py` (each pad against each passing metal, and with `--on` each metal
drawn on a pad), `tools/rdp3_gap.py` (the gap between two metals of the latch cell at every copy),
`tools/rdp3_mundrawn.py` (metal in a box that no file draws), `tools/rdp3_rails.py` (a rail's bright body row by
row), `tools/rdp3_t2.py` (the T2 pieces: edge lines, ends, flanks).

### R11, piece 1: the contacts `tools/padjoin.py` lists

`.venv/bin/python tools/padjoin.py --file rdp3` (every file loaded) lists 23 contacts that one metal item covers and
another grazes. One lies in this block's region, eight on its north edge, fourteen are this file's latch cell as
`rdp2` places it (its rows RD, RE and RF, with `bust`'s, `rdp1`'s and `rdp2`'s own metals): those fourteen are
`rdp2`'s to read and were not read here.

- **(15927,13070)**, the supply contact of row AR's last cell: this file's rail `M 15942,12437 y13520 w=56` covers it
  and `areg`'s `M 15950,12900 y13578 w=50` covers 57 %. Not two metals: one rail, drawn by both files from y 12900
  to y 13520. `tools/rdp3_rails.py 12450 13000 10 15942`: bright body x 15927-15971 in chip 2 and x 15929-15973 in
  chip 1 (so `areg`'s x is the better one outside the cell; inside it the rail bulges west round the contact: body
  from x 15917 at y 13150-13200, the ring's west side at x 15914-15917 on `px.py row 13070 15896 15990 3`).
- **The eight at y 10681** ((13774,10681) and every 390 px east): the ground contacts of row RC's latches, which
  `rdp2` places, on rails that `rdp2` draws down to y 10700 and this file from y 10700. One rail each:
  `tools/t.sh rdp3 tl3_thin.py X-20 X+20 10560 10840 --thr 176 --min 14` on all nine ground rails and all eight
  supply rails prints no dark stretch.
- The other lines across y 10700, by the same command over each line's own width: the eight data lines have bars of
  14-17 px at y 10704-10720 (the latch's bus contact) and no more; the eight c lines 14-19 px, and 28 px at
  (13931, 10672-10699), where slice s0's line is only dimmer than the others' (red 119-186 on its east half against
  155-208 in slice s2, the same rows, the same shape; a 1 px map of both, `px` rows y 10664-10709). **In row RC the c
  line is narrow and lies about 7 px east of its place in the comparators** (bright x 14716-14722 at y 10700-10770
  against x 14708-14722 at y 10860 and y 11000), so a test on the drawn centre line x 14712 reads its west edge line
  there and reports 125 px without metal (`tools/tl5_tracks.py v 14712 10560 10840`: not a break; `r11_c_rc.png`,
  3x, three shots).

### R11, piece 2: the left bundle (x 13330-13850)

Where a line ends on a pad and another line later uses the same track, and at every jog: `tools/t.sh rdp3
tl5_tracks.py v X 10700 13480` down each of the twelve tracks, `... h Y X0 X1` along each jog. Stretches without metal
in both chips (the pairs of 8-10 px bars at each poly row left out):

| Track | Read |
|---|---|
| L0 x 13348 | metal to y 12796 (the step west at y 12789); none y 12796-12827 (green open ground in the clean shot); pad (13346,12829); metal south |
| L1 x 13391 | metal to the pad (13390,12438); none y 12444-12484 (40 px); metal from y 12485 (L2's line arriving) |
| L2 x 13434 | metal to y 12493; none y 12493-12523 (30 px, open ground in the clean shot); metal from y 12524 (`h_eq_r1` arriving) |
| L3 x 13478 | metal to the pad (13477,10857); none y 10861-11699; pad (13479,11703); metal y 11729-12536; none y 12536-12914; pad (13478,12916); metal south |
| L4 x 13521 | metal to the pad (13522,12375); none y 12381-12437, open ground between the two pads; pad (13522,12440); metal south |
| L5 x 13565 | metal to the pad (13565,11920); none y 11925-12306; metal y 12307-12809; pad (13565,12826); none y 12836-12956; pad (13565,12959); metal south |
| L6 x 13608 | metal to the pad (13608,11438); none y 11447-11504; metal y 11505-12318; none y 12318-12349; metal from y 12350 |
| L7 x 13651 | metal to y 11516; none y 11516-11569; pad (13648,11571); metal to y 12363; none y 12363-12394; metal from y 12395 |
| L8 x 13694 | metal to the pad (13692,10745); none y 10754-10810; pad (13690,10815); metal to y 12406; none to the pad (13692,12872); metal south |
| L9 x 13738 | none north of the pad (13736,12826); metal south |
| L10 x 13782 | none y 12660-12783; pad (13780,12786); metal south |
| L11 x 13825 | the ground rail's step y 12616-12658; none y 12659-12695 (36 px); pad (13823,12700); metal south |

Jogs: metal x 13383-13441 at y 12486, x 13426-13483 at y 12530, x 13297-13355 at y 12789, x 13601-13658 at y 11507,
x 13557-13614 at y 12313, x 13600-13658 at y 12357, x 13648-13701 at y 12400, each with 26-31 px without metal to the
next track on both sides. So L2's line (`h_eq_r0`) turns onto L1 and does not run on, and `h_eq_r1` comes from L3 onto
L2: as drawn.

Two places read closer. South of the pad (13479,11703) the test reports 20 px: `px.py col 13479 11694 11740 2`: dark y
11710-11722, dim metal from y 11724, full from y 11730, over the pad's poly edge, and the clean shot is protected pink
below: the ring, joined. West of the pad (13346,12829) the metal x 13307 passes 17 px away: `px.py row 12829 13290
13370 2`: the pad's ring x 13330-13338, open poly x 13320-13328 (orange in both chips; the pad's own poly going west,
salmon under the metal in the clean shot), the other metal's edge line x 13312-13316, its body x 13298-13308: two metals.

### R11, piece 3: every pad against every metal that passes it, and each metal drawn on a pad

`.venv/bin/python tools/rdp3_r11.py`: 334 pairs of a contact that this file places and a drawn metal of another item
within 34 px that does not touch it. Along the line from the pad's centre to the metal, both metal shots: the
shortest stretch without metal is 21 px in one chip and 25 px or more in both at every pair but one, which is a
line's own cell piece ((16666,12462) and the c line above it: joined, as drawn). A joined line shows one ring, 10-20
px. Ground or open poly between the ring and the other metal's edge line is seen in both chips at 267 pairs; the
other 67 are dark all the way (two metals 12-26 px apart over poly or a diffusion's edge), the same at every copy:

- the latch's bus contact and the ground rail 12 px west of it: 28-44 px dark at all 29;
- the latch's output-land contact on the strap, and the supply rail 21 px west / the thin track 26 px east: 27-43 px
  dark; `tools/rdp3_gap.py` over the whole gap between strap and track, all 21 copies: on no row is the gap bright
  from side to side (darkest column 58-92 at the best row, both chips): **no copy has the bridge that `rdp1`'s
  `r7_b0` has (R80's question for this file's rows)**;
- the comparator's c contacts and T2 18-23 px west: the row through the upper contact runs along the edge of the
  node band (y 11937) and is dark throughout; `tools/rdp3_t2.py --flanks` (below) covers the whole gap.

The singles (50 pads of the bundle, the routing zone and row AR's outputs) all show the gap. `tools/rdp3_r11.py --on`,
each metal drawn on a pad, from the pad's centre along the metal: 67 arms of the single pads, the stretch without
metal 9-23 px at 64. The three longer: (15624,13392) east, a poly's end outline under the metal 18 px from the pad
(`px.py row 13392 15606 15690 3`: the clean shot is protected all the way: hole, salmon, the outline, pink);
(15884,13392) and (15839,13437) west along `areg`'s copies of the two metals, drawn 1-4 px off this file's (dim metal
for 12 px beside the ring, clean shot pink). At the comparator's lower c contact (14715,12121) and its fifteen copies
the c line's body is dim for about 20 px south of the pad (ring, then the pad's poly edge and the `nor` band's edge
beneath): both edge lines of the line run through on those rows in both chips (`tools/t.sh rdp3 eof_edgepair.py
14704 14726 12090 12180 --win 4`: both on every row y 12140-12180, and on 10-14 of the 14 rows before; at all
sixteen, over x-8 to x+14 and y+19 to y+33: both on 13-15 of the 15 rows in chip 2 and on 11-15 in chip 1).

### Rails no file drew (found by `tools/rdp3_mundrawn.py`)

`.venv/bin/python tools/rdp3_mundrawn.py 13330 10700 13860 13480` and `... 13860 10700 16950 13480 --min 60`: patches
bright as metal in both chips outside every drawn metal grown by 6 px. Three real ones, now drawn; after that the
region has only two slivers on `areg`'s rail (16210-16232, 13432-13466) and a 4 px strip along the south edge of the
first ground rail's step (y 12656-12659).

- **Slice s1's ground rail runs on south of row AR** into the decode array's ground bus: body x 14150-14195 from y
  13283 to y 13466 (`tools/rdp3_rails.py 13285 13440 5 14175`; `tl3_thin.py 14152 14195 13260 13500`: only the two
  bars of `hc0`'s poly row at y 13445-13475). It was drawn to y 13277 like the other four, which do end there;
  `decode` draws the bus from y 13480. Now `M 14175,12437 y13485 w=60`. View `rail14175.png` (2.4x, both chips).
- **The two right-hand rails run on from y 12900 to `dlat`'s column rails**, which `dlat` draws from y 13060: bodies
  x 16492-16536 (supply) and x 16666-16709 (ground), no dark stretch (`tl3_thin.py`). Drawn `M 16515,12895 y13065
  w=50` and `M 16689,12895 y13065 w=50` (claim extended to 16480-16720 x 12900-13065). View `rails16515.png`.

Measured and not redrawn (widths only): every rail's bright body is 44-46 px (`tools/rdp3_rails.py 10720 12430 15
X ...`), so the metal is about 52-54 px; the ground rails are drawn 60 on the right centre, the supply rails 56 and
8 px west of their bodies (x 13997, 14390, 14780, 15170, 15560, 15950, 16340, 16730 against the drawn 13990, 14381,
...), except inside each latch, where the rail bulges west round its contact and is notched on the east beside the
strap's pad. The latch's thin track is drawn x 14875-14897 and its body is x 14888-14896 (`px.py row 13128 14740
14900 3`). These are for R6 and R22.

### R99: the T2 pieces (cell `rdp3_xor`'s metal x 14673)

**Each of the sixteen is 692 px long, not 462**: a rounded north end over field in the gap above the comparator (y
11738 in band A, y 10892 in band B), on south through the comparator and through the latch row below it, and a
square south end over field 5 px above the latch row's lower edge (y 12430, y 11584). Redrawn in the cell: `M
14673,11738 y12430 w=22`.

- `.venv/bin/python tools/rdp3_t2.py` (both edge lines by `tools/eof_edgepair.py XW=x-13 XE=x+10 --win 4`, rows
  with both / rows, chip 2 and chip 1): the 55 px north of the top 0-3 of 56; the piece as first drawn 437-449 of
  450; **the 212 rows south of the old end 172-209 (chip 2) and 165-186 (chip 1) in all sixteen**; the 50 px
  beyond the new end 0 of 51 at fourteen, 0-9 at two (s5 and s7 of band A, with runs of 14-21 rows with neither).
  `--ends`: the bright body on the centre line in chip 1 begins at y 11743-11746 and ends at y 12424-12426 (band
  A), y 10896-10898 and y 11580-11581 (band B); chip 2 agrees at the ends it shows (bare ground there is bright
  enough in chip 2 to pass at eight ends: the edge lines decide those).
- In the latch row the centre line is without metal in both chips for 35 px (y 12207-12242) and 52-70 px (y
  12339-12409; band B 846 px higher), the same in all sixteen (`tl5_tracks.py v X 11745 12425`): the metal lies
  there along the east edge of the pass transistor's widened diffusion and the west edge of the strobe's riser
  (trap 19); the edge lines above are the evidence, and the mosaics.
- **No pad, hole or arm in any of them.** The eight of each band side by side through the latch row
  (`tools/mosaic.py 14643 12195 60 245 ...`, 2.6x: `t2A_lat_m1.png` chip 1's metal shot, `t2A_lat_c.png` the clean
  shot, `t2B_lat_m1.png` and `t2B_lat_m.png` both metal shots): the same chain of bright stretches between the bars
  of what lies beneath, one width, a square end over field, in all sixteen. The clean shot's red minus green under
  the metal dips to between -15 and +2 for 9-18 px at y 12352 and y 12394 (the two halves of the pass transistor's
  diffusion, open in the 23 px gap beside the data line) in every slice alike, with no pad: the edge pair's spacing
  stays 21-22 px (25 or more on 22 of 221 rows in chip 2 and on 1 in chip 1, slice s2). Slice s4 of band A has a
  black blot on the clean shot over y 12342-12375; both metal shots show it as the others.
- `tools/rdp3_t2.py --flanks`: the gap to the c line (x+16 to x+26) and to the data line (x-28 to x-18) over each
  piece's whole length: the darkest column of the gap never reads above 175 in red on any row (152-175, plain
  ground) where T2's own body reads 194-240: no bridge.

So T2 stays what the notes had: a floating metal, one per slice and band, crossing the comparator and the latch with
no contact (as `rdp2`'s and `rdp1`'s are). The extended piece touches no contact of the latch (its nearest, the bus
contact, ends 25 px west).

## Run 5 (2026-12-26): re-read item R6, with R101's test at every pad

Tom Seddon, on Claude Fable 5.2, 2026-12-26 02:21 +0000. R6 asks of every line drawn once at full length through many
rows: one metal, or pieces on different nets (trap 11)? R101 adds that a dark stretch at a pad proves nothing, so the
metal itself must be seen up to the pad. Read: every vertical metal of this file (run 4 had read the crossing of y
10700 and the bundle's tracks). **No connection changed** (`tools/t.sh rdp3 sameconn.py 21d53a51` and
`.venv/bin/python tools/sameconn.py 21d53a51`: both `connections identical`; 2,580 nets, 5,421 transistors, 0 errors,
0 warnings). Found and drawn: **the first ground rail and the first supply rail run on south of y 13480 for 1,210 px,
to `bd1`'s rails, where no file drew them** (piece `rails`); the supply rails were 7-9 px west of their bodies.
Not read: any poly (R74, R78), the diffusion match strips (R95).

Method, per line: (a) `.venv/bin/python tools/rdp2_r6.py dark` (stretches with no metal in either metal shot, slice
against slice) or `tools/t.sh rdp3 tl3_thin.py ... --thr 176 --min 14` for a single line; (b) `tools/eof_edgepair.py
XW XE Y0 Y1 --win 4 --brief` (the two edge lines row by row; a break is 20 rows with neither); (c) at each contact
`tools/cdp4_r6.py pad` and `col`, and the new `tools/rdp3_r6.py pad X Y N|S --line XW XE [--padl PW PE]`: row by row
from the hole outward, in both metal shots and the clean shot, whether the line's pair of edge lines (L), the pad
metal's wider pair (P) or the bright body (#) is seen; `unseen` is the longest run of rows with none, `none` (with
`--brief`) the longest with not even one line. Controls of that tool: a plain stretch (`run 14715 12010 12050 --line
14704 14726`: L on every row, the clean shot without the pair); a column with no metal (`run 14673 11690 11730 --line
14660 14683`: nothing on 41 of 41 rows); **pad sides where the metal certainly stops** (the bundle's L1 south of
(13391,12438), L8 south of (13694,10745), L5 south of (13565,11920), L4, L0: 10-23 rows unseen, 7-23 with nothing, in
both chips). (d) `tools/trunks_cross.py v` down every line (scratch loop over its output): no stretch that no file
draws and no `?` duplicate on any line below. Views in `cache/scratch/rdp3/r6/` (not in git).

### Piece `rails`: the seventeen rails, and two that run on south

- Through the array (y 10690-12450): `rdp2_r6.py dark 10690 12450 20 13783 14174 14565 14955 15345 15735 16125 16516
  16906 --min 15` (ground): one stretch, 16 px at y 12162-12177 on two rails. `... 13997 14388 14779 15169 15559 15949
  16339 16730 --min 15` (supply): bars of 15-17 px, three of them on all eight. No break.
- Below the array: the ground rails x 14175-16125 (y 12430-13290): only their ends, y 13268-13290 on the four that
  end there (x 14175 and x 16125 run on, as drawn). The supply rails x 14391-15951 (y 12430-13525): nothing.
- The four right-hand rails that step left (y 12437-12900): unbroken on a view (`rstep_before.png`, 1.6x, with the
  thin diagonal of `db_b7` from the x 16838 line to the contact (16601,12830), also unbroken).
- **The first supply rail** (drawn x 13990, to y 13480) steps 22 px east and runs on south over field to `bd1`'s
  rail (`bd1.txt`, x 13998-14044 from y 14690): `.venv/bin/python tools/rdp3_rails.py 13400 14760 40 14000 --rows`:
  body x 13998-14042 (chip 2) and x 14000-14043 (chip 1) on every row from y 13500 to y 14760; `tools/t.sh rdp3
  tl3_thin.py 14000 14040 13500 14700 --thr 176 --min 12`: no dark stretch. Its east edge steps out at y 13475, its
  west edge in at y 13505. Drawn `M 14021,13475 y14695 w=50`, and the piece above it to y 13505.
- **The first ground rail** (x 13912 below its step at y 12631) does the same: `rdp3_rails.py 12660 14720 60 13912
  --rows`: body x 13890-13933 to y 13500, x 13910-13955 from y 13620 to y 14700; `tl3_thin.py 13912 13954 13600
  14700` and `13892 13931 13470 13600`: no dark stretch. East edge out at y 13540, west edge in at y 13597. Drawn
  `M 13933,13540 y14695 w=54`, and the piece above it to y 13597. `bd1.txt` has x 13910-13958 from y 14690.
  Views `rails_step_after.png` (2.6x, both chips, the steps) and `rails_bd1.png` (2.8x, the meeting with `bd1`'s).
  Under the two stretches (`tools/railprof.py 13908 13958 13600 14700`, `... 13998 14044 13510 14700`): field, one
  poly row at y 14014-14042, and under the supply rail two pale stripes of 10-16 px at y 14151 and y 14318 that the
  tool calls diffusion (trap 18; not looked at: no contact ring on the rail there in the dark test).
  `tools/amr_supply.py --list vss`: `bd1`'s piece (13816,14690)-(13958,16815) is now on the main ground;
  `--list vcc`: the two pieces R100 lists are one, (13572,5664)-(14046,16900), still fed by no drawn metal (R100).
- **Redrawn on their bodies** (`rdp3_rails.py 10720 12430 15 ...`, `... 12450 13000 15 ...`: each body 44-46 px, so
  the metal is about 54): the eight supply rails of the array at x 13998, 14390, 14781, 15170, 15560, 15950, 16340,
  16730 (were 13990 + 390 k, 56 wide), the five below at x 14391, 14781, 15171, 15560, 15951, the first one's lower
  piece, and the upper ends of the two right-hand supply rails (x 16340, x 16730). The ground rails' centres were
  within 3 px (bodies centred x 13780, 14173, 14564, 14954, 15344, 15733, 16124, 16514, 16905) and stay, 60 wide
  where about 54 fits. `rdp2`'s rails north of y 10700 are still 8 px west of the same bodies.
- **Through each latch the supply rail is not straight** (drawn after the review's round 2, which found the moved
  rail 4 px from the strap's contact; master coordinates, the same at all 21 copies in both metal shots:
  `.venv/bin/python tools/rdp3_notch.py east` and `west`: run 5's two scratch scripts, in git since run 6 with the
  same output). Its west edge line is at x 14744 from y 13038 to y 13222
  and at x 14754 outside: 10 px wider (the cell's `M 14757,13037 y13223 w=26`, which replaces run 5's shorter piece
  round the supply contact). Its east edge has a notch 12 px deep beside the strap's pad, y 13098-13168: the edge
  line at x 14807 is there to y 13096 and from y 13174, in both metal shots and not in the clean one; between, the
  only line is at x 14795 (the load gate's poly edge is under it, clean shot x 14792) and x 14798-14810 has the
  brightness of the open poly block (about 100, the rail 150-200). The thirteen supply rails that pass a latch are
  polygons with these notches. The strap is drawn on its edge lines, x 14824 and x 14858 (was x 14813-14851), with
  its pad 10 px out to the west round the contact (edge x 14815, y 13115-13147). Rail to pad: 18 px of open poly.

### Piece `data`: the eight data lines

- y 10700-12445: `rdp2_r6.py dark 10690 12450 12 13845 14236 14626 15016 15407 15797 16187 16577 --min 12`: bars of
  12-24 px, fifteen of them in seven or all eight. One slice alone: 37 px at (15797, 11092-11128), 29 px at (16187,
  11107-11135) (24 px there in the other six): `rdp3_r6.py run 14628 11088 11140 --line 14617 14640 --dx "781 1171
  1561"`: both edge lines on every row but 3-7, none of them in the clean shot. 20 px at (14236, 12381-12400): the
  bar and ring north of RA's bus contact, below. `eof_edgepair.py X-9 X+14 10700 12445 --win 4
  --brief`: both lines on 1,435-1,490 of 1,746 rows (chip 2) and 1,421-1,484 (chip 1); never more than 10 rows with
  neither.
- **The bus contact of each latch** (hole centred y 12407 in RA, y 11561 in RB, 5 px north of the cell's `C`):
  `cdp4_r6.py pad 14625 12412 N|S` gives 17-27 rows of dark north of it in chip 2 and 8-26 in chip 1. `cdp4_r6.py
  col 14628 12366 12424` and `... 12414 12452 --step 1`, eight slices side by side: north of the hole a ring (y
  12394-12398), **the body back at 176 or more for y 12388-12392**, an edge bar (y 12380-12386, clean shot protected
  pink), the line; south a ring (y 12416-12420), the body (y 12421-12427), an edge bar (y 12428-12434), the line.
  `rdp3_r6.py pad 14628 12407 N|S --line 14617 14640` (and y 11561): never more than 6 rows with nothing (`none`),
  in either chip, at any of the 32 sides (the 6: the bar y 12428-12434). Rows with one edge line only (`unseen`)
  run to 5-10 at most sides and to 14-19 at four (s1 RA south 17 and s1 RB north 14 in chip 2; s7 RB north 15 and
  south 19, where the hole's centre is dark in chip 2 and chip 1 has the body for the first 8 rows); `tools/cdp4_ep.py 14628 11 12372 12400` (and the three other sides): both lines to
  the ring, the east one on through it, neither in the clean shot.
- Below the array, slices s1..s5 to row AR (y 12440-13300): `eof_edgepair.py X-8 X+15 12440 13300 --win 4 --brief`:
  25-26 rows with neither at most, the same rows on all five: the lines end at y 13269 (the cell's piece is drawn to y
  13277). No stretch of 14 px or more in all five but that end. In the routing zone the bars are the poly rows' edge
  lines, 8 px each, dark right across the row (`px.py row 12450 15770 15830 3`).
- s0, s6, s7 to their contacts, and s5's tap (15797,12744): `tl3_thin.py`: no stretch of 14 px; at each contact
  `rdp3_r6.py pad ... --win 5 --brief`: no row with nothing.

### Piece `c`: the eight c lines

- y 10700-12445: `rdp2_r6.py dark 10690 12450 11 13934 14324 14715 15105 15495 15885 16275 16666 --min 12` (the
  body lies 3 px east of the drawn centre): bars of 12-26 px, thirteen in all eight. One slice alone: 50 px at
  (13934, 11432-11481) and 31 px at (14324, 11472-11502): `rdp3_r6.py run 14715 11428 11506 --line 14704 14726 --dx
  "-781 -391 0"`: both lines on all but 1-6 rows in both chips, none in the clean shot (dim bodies). 19 px at
  (16666, 10732-10750): **a black blot on chip 1** (x 16653-16677, y 10735-10777: `px.py row 10745 16644 16692 3`,
  22/13/4 right across); chip 2 has both lines on every row. `eof_edgepair.py X-8 X+14 10780 12445 --win 4
  --brief`: both lines on 1,494-1,554 of 1,666 rows (chip 2), 1,497-1,552 (chip 1); never more than 8 with neither.
- **The 32 contacts** (upper y 11936 and lower y 12121 in band A, y 11090 and y 11275 in band B). `cdp4_r6.py pad`:
  15-20 rows of dark north of every hole and 24-29 south of it, in both chips, in every slice: the picture R101
  warns of. What lies there, south of an upper contact (`cdp4_r6.py col 14716 11932 11976 --step 1`, `px.py row` at
  y 11946, 11952, 11955, 11957, 11961, 11975 in slice s2; view `cup_s2.png`, 6x, four shots): the hole to y 11941;
  **the pad's metal, 33 px wide (edge lines x 14703 and x 14735), on to y 11961**, dark over the poly pad's south
  edge (y 11950-11953) and dim over 4 rows of field; the edge of the strip y 11963-11978; the line (edge lines x
  14704 and x 14726, body 211-233) from y 11966. `rdp3_r6.py pad 14716 11936 S --line 14704 14726 --padl 14703
  14735` (and y 11090): the pad's pair (P) on y 11946-11961 and the line's pair (L) from y 11963 in both chips in
  all sixteen, **never more than 3 rows unseen**; the east line at x 14735 is not in the clean shot in six of the
  eight (in s0 it is, for 10 rows), and not on the plain line below (`tools/cdp4_ep.py 14719 16 11980 11996`: west
  only). Chip 2's stripped shot and chip 1's fringed one have the same two lines 33-38 px apart round field at y
  11956 (`px.py row 11956 15070 15140 3 acid,acid1`, slice s3), where the plain line has them 24-27 apart (y 12020).
  The other three sides: upper north, 7 rows unseen at most; the lower contact's two sides at `--win 4 --brief`:
  4 rows with nothing at most in chip 2 and 8 in chip 1, at all sixteen (run 4 had measured its south side).
  So each c line is one metal through both contacts of both comparators. A break hidden inside one edge bar (5-8
  rows) is not excluded by this; it would be narrower than any spacing between two metals seen in this block.
- Below the array to their contacts: `tl3_thin.py` on each: no stretch of 14 px but 20 px at (14324, 13147-13166),
  in row AR's cell (the load's tie pad beside the track; both lines on all but 1-4 rows there and at the four spare
  tracks beside it). `rdp3_r6.py pad` at each of the eight end contacts: no row with nothing.

### Piece `thru`: the line x 16838, the latch's track and strap, row AR's spare tracks

- `db_b7`'s line x 16838 (y 10760-12530): `tl3_thin.py 16830 16846 10760 12530 --thr 176 --min 14`: bars of 15, 18
  and 17 px (y 11348, 11433, 12279); `eof_edgepair.py 16827 16849 10770 12525 --win 5 --brief`: both lines on
  1,678 / 1,695 of 1,756 rows, 2 with neither at most. Its edge lines are at x 16829 and x 16852. North of y 10745
  `rdp2` has it (its copy of the latch's track, y 10567-10832), a bar of 8-10 px at y 10734-10744 between. `bust`
  draws the same metal a third time (`bust.txt` line 159, x 16839, y 6744-12370, 12 wide); the three agree.
- The latch's track in rows RA and RB, slices s0..s6: a piece as long as the cell, both ends free and alike in all
  seven (`cdp4_r6.py col 14892 12152 12186 --half 5` and `... 12416 12450`: begins y 12177, ends y 12425, bare
  beyond); between the rows its column has no metal (`rdp2_r6.py dark 10700 12450 6 14111 ... 16452 --min 30`:
  stretches of 100-470 px without metal in s0..s6, none in s7). In row AR (`... dark 12990 13300 6 14502 14892 15282
  15672 16062`): each begins at y 13021 and ends at y 13272; `cdp4_r6.py col 14502 13258 13312 --half 6`: 18 px of
  open poly between that end and the output contact's ring, the same in all five. **Its edge lines are at x 14879
  and x 14900** (`eof_edgepair.py 14880 14900 12200 12400 --win 6`, and in RB and AR): the drawn x 14875-14897 is 3
  px west and stays. (Run 4's "body x 14888-14896" was its bright core.)
- Row AR's spare tracks x 14712 + 390 k in ar1..ar4: begin y 13022, end y 13268, as drawn; `hc0`'s runs through.
- Row RC's c lines (run 4: "narrow, 7 px east"): the two edge lines are at their places from y 10726 on in both
  chips (`rdp3_r6.py run 14715 10726 10796 --line 14704 14726 --dx 1560`); only the bright core is narrow there.

### Piece `rz`: the routing zone's links and every end pad

- `tl3_thin.py ... --thr 176 --min 14` on the links x 16058 (y 12519-12818), x 15668 (y 12474-12731), x 14065 (y
  12756-13396), x 14108 (y 12843-13480), x 16818, 16862, 16908 (to y 12900): no stretch. `eof_edgepair.py --win 5
  --brief` on each: both lines on every row.
- `rdp3_r6.py pad X Y N|S --line X-10 X+10 --win 5 --reach 40 --brief` at the 43 pad sides on which a metal is drawn
  to arrive (the eight c ends, three data ends and the tap, the links' eleven, `ar_load`, and the bundle's nineteen):
  **no row with nothing at 38; 1-2 rows at five** ((16818,12744), (16908,12656), (16296,13023), (13391,12438),
  (13479,11703)). The three with the
  longest runs of one line only (10-12 rows): (16908,12656) south, read at 1 px (`cdp4_r6.py col 16908 12656 12700
  --step 1`, `px.py row` at y 12666, 12672, 12676, 12690): the pad's metal, 33 px wide and dark, down to y 12678,
  the clean shot protected pink under it, then the line; (16296,13023) and (13479,11703) the same picture (the
  second read by run 4). The five control sides where a metal stops (above) give 7-23 rows with nothing.

## Run 6 (2026-12-27): re-read items R15, R78, R74, R66, R71 and R73

Five pieces, all re-reads. **Nothing in `trace/rdp3.txt` changed: every reading found the trace as drawn**, so the
extraction is the one of run 5 (`tools/t.sh rdp3 sameconn.py 435bf88b` and `.venv/bin/python tools/sameconn.py
435bf88b`: both `connections identical`). Views in `cache/scratch/rdp3/r6run/` (not in git); every number comes from
a tool in git. Two new tools: `tools/rdp3_r74.py` and `tools/rdp3_ends.py`.

### Piece `r15`: the notes against what other packages have drawn since (R15)

R15 names this file's south-edge table (`hc4` "by scan to y 14032", `hc0`'s contact). Seven of its rows said
"untraced" or "by scan", and the bundle's and c lines' tables and the text under the Ports said the same. All are
drawn now, in `trunks.txt` 318-319 (`h_eq_r0`, `h_eq_r1`), `hcj.txt` (`hc0`-`hc5`), `wrj.txt` (the four strobes),
`eof.txt` 69 (`rc_eq_r4`) and `mrach.txt` 40 (`rst_rc`), and `tools/openports.py --prefix rdp3` lists no open end.
`.venv/bin/python tools/busl_mdrawn.py h 13500 13330 14130` lists 13 metals crossing y 13500 between x 13330 and
x 14130, none undrawn: ten of the fourteen lines and three rail pieces (corrected after review round 3: this said
the 13 were the lines; the tool's metal test misses L0, L4 and L10, which are drawn in `mrach.txt` 40, `wrj.txt` 34
and `hcj.txt` 98, and `hc0` is poly there). The south-edge table is rewritten ("Ports"), and each stale sentence is corrected where it stood, with
the date. Nothing was read in the photos for this piece: the other files' geometry is their reviews'.

### Piece `rows`: the long rows drawn as poly are poly (R78)

R78 asks whether rows drawn as poly from a 3x view are diffusion (trap 39). `tools/rdp3_r74.py` (new) takes every
poly or diffusion item of the file that is 290 px or longer and at most 32 px tall, finds each drawn metal of 38 px
or more that its centre line passes under, places the row there by its two edge lines in both metal shots, and reads
the clean shot between the lines at the metal's middle column. `.venv/bin/python tools/rdp3_r74.py --only 10830
13500` (the file's own rows; without `--only` it also takes the latch's copies in `rdp1` and `rdp2`): 43 rows, 183
crossings.

| | crossings | clean shot, red minus green | blue |
|---|---|---|---|
| rows drawn P | 137 with both lines at the middle | 11..110, median 49 | 40..120, median 107 |
| the match strips (drawn D: drains of sixteen pull-downs each) | 39 | -31..31, median 22 | 93..142, median 130 |

The line between the two layers lies at red minus green 36 and blue 119 (the middle between the medians). Of the
137 crossings of rows drawn P, 132 are on poly's side of both; the five that are not are below. By row (`--byrow`):
the routing zone's fifteen rows and the two exits (98 crossings), the strobes' pieces (43). Six cross-unders of
the address outputs under the supply rails (`--min 150 --only 13330 13500 --verbose`): 50-57, blue 100-113. Rows
that only pass under the bundle's thin metals (the links y 12440 and y 12826, `rc0`-`rc3`, `hc7`'s y 13004) are not
measured by this: they lie in the open between the tracks, orange in chip 2's stripped shot (run 4's piece 2).

The crossings that the tool marks `LAYER?` on rows drawn P, each looked at:
- **Under the supply rail x 14364-14418, rows y 12831, 12874, 12917, 12961** (and y 12961 under the ground rail
  x 14145-14205): the clean shot renders the rows dark red-brown with yellow, olive and vivid red blotches (blue
  41-80, red minus green 30-134), not salmon. View `railG.png` (4x, chip 1's metal shot, chip 2's stripped shot,
  the clean shot): the four bands run straight across the rail between their edge lines in chip 1's metal shot,
  chip 2's stripped shot has them orange (red over green by 34-54 by the tool), and the field between them is pink.
  Residue on poly, not diffusion: a diffusion under metal is flat tan with blue 122-142 (the strips above).
- **y 12831 under x 16492-16548**: the tool took a pair of lines 14 px apart (a blemish's edge in chip 2's metal
  shot); `diag.png` shows the row salmon and straight there.
- **the strobe y 13029 under x 14364-14418**: red minus green 41, blue 121, 2 px over the line.
- Three `LAYER?` on the match strips themselves (blue 93, 103 and 109; a green blot at (14390,11790)): the strips
  are diffusion by what they do.

### Piece `rz`: no row steps a track under a rail (R74)

The same run of `tools/rdp3_r74.py` reads each row's two edge lines at seven columns across every rail (6 px
outside each edge, 7 and 17 px inside, the middle), in chip 2's and chip 1's metal shots, and prints the middle
between the lines against the drawn centre (`dy`). A row that stepped a track (43-44 px here) would lose its pair of
lines at some columns, or show them moved. **Control**: the two bus lines that are known to step under the mid-right
array's rail x 12696-12744 (`mra` run 12): `.venv/bin/python tools/rdp3_r74.py --row 9187 12600 12850`, `--row 9231
...` and `--row 9275 ...` (a straight row supposed on each of the three tracks) all come out `STEP`, with no pair of
lines at the columns where the line has left the track.

Result, for the rows outside the cells (`--byrow`: the routing zone's fifteen rows and the two exits): 17 rows, 98
crossings; at 90 of them every column has the pair in at least one chip within 4 px of the crossing's median, and
the largest `dy` on any row is 6 px. The eight
marked `STEP`, each looked at:
- **y 12657, 12700 and 12744 (east) under the two diagonal rails** (six crossings, x 16492-16830): the columns
  without a pair are where the gaps between the diagonal metals cross the row. View `diag.png` (2.8x, chip 1's metal
  shot over the clean shot, x 16490-16940, y 12630-12855): the three rows run straight on their own tracks from the
  west to their end contacts (16908,12656), (16862,12700), (16818,12744), cream in the clean shot with pink field
  between them, and the gaps cross them as dark bars (trap 2).
- **y 12744 (west) under the first ground rail x 13887-13937**: the row's east end, where `hc7`'s column comes down
  at x 13923-13943. View `cornD.png` (4x, three shots): one salmon L, as drawn.
- **y 13461 under the same rail**: the row's west end; it turns south at x 13861-13881, 6 px west of the rail's
  edge. View `cornE.png` (4x): as drawn.

The strobe pieces of the latch cell (43 crossings) have 13 `STEP`: twelve at a ground rail, where the row meets the
riser of the next cell's loop (the cell's own geometry), and one at the supply rail (16340,12417), where both metal shots have a
blemish on the rail and the clean shot shows the band unbroken (`strobeF.png`, 4.5x). The address outputs'
cross-unders: `dy` 0 to +4 at all seven columns of the six rail crossings, both chips.

So the names carried across the rails in the routing zone stand: no row changes track under a rail.

### Piece `ends`: the free poly ends and dead strip ends of the cells (R66, R71)

R66 names one place: the west end of T5's bar in `rdp3_xor` (`P 14569,12062:14752,12085`, net `_nor`), 7 px from
the ground strip of the next slice west (x 14540-14562), "one dark band". Both lie under a ground rail.
`.venv/bin/python tools/rdp3_ends.py t5` (new) reads it at all sixteen copies in the clean shot:

| | dark run on the bar's row (y 12073) | then | dark run on the control row (y 12046) | then |
|---|---|---|---|---|
| fourteen copies with a strip beside the bar | 9-12 px, x 14560/63-14568/72 (one copy 6 px) | poly, red over green by 44-77 | 7-8 px, x 14561/63-14567/69 | field, red within 4 of green or under it (one copy pink) |
| the two west-end copies (no slice west, so no strip) | 6 and 9 px, x 14564/67-14572: the bar's own end line | poly | none | field |

The band is the strip's edge line (7 px, to x 14568) and the bar's end line (6-9 px, to x 14572) run together:
field is not seen between them, and by trap 46 the width decides nothing. What rules out a tie and a gate is the
strip itself: down its centre line (x 14551) the clean shot is the same tan on the bar's rows as 27 px north of
them (for instance 208/170/128 against 210/169/128), with no line across (darkest row 124-167 at thirteen copies),
and chip 1's fringed stripped shot is flat at all fourteen (darkest row 114-136 against a mean of about 130). A
buried contact needs the poly on the diffusion, and a box's outline across the strip; a gate needs the poly across
it. At the master alone the clean shot dims over 15 px on the bar's rows (167/130/90, darkest 110, no edge); the
fringed shot does not (`--raw 2`). **Free end at all sixteen copies, as drawn.**

The cell's other free poly ends, at the master (band A, slice s2):
- **T6's gate, west end** (`P 14640,12121:14699,12145`, net c): `tools/t.sh rdp3 px.py row 12133 14610 14662 3
  acid1b,acid,metal`: the ground land's edge line at x 14616-14625, then 12 px that are neither poly nor diffusion
  in the clean shot (dark olive, green over red at x 14631: 84/102/60), the poly from x 14640, the channel's edge at
  x 14649-14652. The data line's metal lies over the gap, so the metal shot does not show it.
- **G1's south end** (`P 14853,11926:14878,12042`, net c): `px.py col 14865 12024 12086 3 acid1b,acid,metal`: poly
  to y 12036, its end line, then field from y 12051 on (chip 2's stripped shot 153/152/90, red equal to green; the
  metal shot plain) for 35 px.
- **G2's north end** (`P 14901,11945:14925,12104`, net q): `px.py col 14913 11908 11966 3 acid1b,acid,metal,metal1`:
  field from y 11908 to y 11938 (red equal to green in chip 2's stripped shot, plain in both metal shots), the end
  line at y 11941-11950, poly below; `px.py row 11948 14868 14932 3 ...`: 12 px of plain ground (x 14883-14895)
  between the end of G1's pad row (x 14877-14880) and G2.
- **The match pull-down's top arm, west end** (`rdp3_mpd`, `P 14580,11810:14816,11832`): view `mpd_west.png` (4.5x,
  chip 1's metal shot and the clean shot): the arm's salmon band begins at the west edge line of the cell's
  diffusion (x 14583-14586) and pink and olive field lies west of it under the rail, down to the ground land's top
  edge (y 11848); no box at its end. How far the arm overhangs the edge (4 px drawn) is not resolved.
- **The latch: T_a's gate, north end** (`rdp3_lat`, `P 14900,13085:14922,13187`, net `_n2`; master in row AR):
  `px.py col 14911 13040 13104 3 acid1b,acid,metal,metal1`: field from y 13046 to y 13079 in both of chip 2's shots
  (140/138/79 and 162/134/86), the end line at y 13082-13091; `px.py row 13082 14866 14930 3 acid1b,acid,metal`:
  the output's tie box ends at x 14878-14881, then 15 px under the thin track x 14886 that are field (red equal to
  green in the stripped shot), then the gate from x 14899. Two nets, as drawn. The latch's other poly ends are in
  buried contacts or contacts.

Strip ends drawn dead (R66), `tools/t.sh rdp3 px.py row Y X0 X1 4 acid1b,metal1`:
- **the two match strips' east ends** (y 11790 and y 10944, x 16902-16962): tan to x 16922, the end line at
  x 16926-16934, the rail's margin, open field from x 16946 (clean 150/137/98; chip 1's metal shot plain). Drawn to
  x 16925.
- **their west ends** (x 13736-13792): tan from x 13772, the end line at x 13764-13768, pink field under the rail's
  margin at x 13756-13760, open field west of x 13748. Drawn from x 13768.
- **the strobes' east ends** (`wr_r1` y 12418, `wr_r2` y 11572, x 16902-16962, with chip 2's stripped shot): salmon
  to x 16914, the end line at x 16918-16922, pink field at x 16926-16934, open field beyond. Free ends; drawn to
  x 16926, 4-8 px long (left: nothing lies near).

No buried contact, tie or undrawn gate at any of these: **as drawn**.

### Piece `strap`: the latch's thin track x 14886 has no arm (R73)

AMB-3's "strap" is the thin metal `M 14886,13012 y13277 w=22` of the latch cell (edge lines x 14879 and x 14900),
with no contact; in slice s7 of rows RA and RB the same track is the through line x 16838 (`db_b7`). Runs 4 and 5
measured its gap to the cell's own strap and both its ends. Left by R73: an arm or a contact in one copy that the
others lack (trap 11).
- Views `strap_ar.png`, `strap_ra.png`, `strap_rb.png` (`tools/mosaic.py`, chip 2's metal shot, 2.4x and 1.9x: the
  rectangle x 14858-14936 over the cell's whole height at the five copies of row AR, the eight of RA and the eight
  of RB, side by side): the track is one straight metal of the same width in all 21, with bare ground and open poly
  on both flanks between the rows that cross under it; no copy has an arm, a pad or a widening.
- `.venv/bin/python tools/rdp3_ends.py strap` (new; `tools/mra_strap.py --flanks`' test at this cell's copies): no
  stretch of 4 px or more with metal's yellow in both chips on the column 8 px west of the track (x 14871) or 8 px
  east of it (x 14908), at any of the 21 copies. The test is weak (on the track's own body, `--fe 14889`, it finds
  the metal only in stretches of 5-52 px between the edges underneath); the views carry the reading.

**No arm, no second end: the track floats at every copy, as drawn.** AMB-3 (what it is for) stays.

## Run 7 (2026-12-27): re-read items R95, R12 and R102

Re-reads. **No connection changed** (the `sameconn.py` lines are in each piece and in the Review section). Views in
`cache/scratch/rdp3/run7/` (not in git); every number comes from a tool in git. New tools: `tools/rdp3_r95.py`,
`tools/rdp3_hold.py`, `tools/rdp3_diag.py`.

### Piece `strips`: the two match strips drawn as pieces, and the cells' outlines (R95)

The match lines `h_eq_r1` (band A, y 11776) and `h_eq_r2` (band B, y 10930) were drawn since run 3 as a full-length
lower part 12 px tall and upper parts between the notches. They have the three parts that `rdp2` run 5 found in
its comparators and `rdp1` drew for R6's and R7's:

- **between two cells** a strip 23 px tall, top at y 11776 and bottom at y 11798-11800 (band B: 10930 and
  10952-10953), the same in both chips;
- **inside each cell** the strip is the cell's own diffusion above the gate's top arm (edge line y 11808), its top
  11 px lower (y 11787-11788) under the bus, T2 and c tracks: the notch;
- **in slice s1, which holds the line's load** (`rdp3_mpd1`), the strip leaves the exit tab eastwards 12 px higher
  (top y 11764-11765, bottom y 11787-11788; band B 10918 and 10941), passes under the supply rail, carries the
  load's tie box on its lower edge (the box's bottom line at y 11802-11804, x 14476-14500), and steps down to the
  strip's height on a diagonal at x 14520-14528, over the load's riser (x 14508-14516: no bottom line). The old
  drawing had the strip at y 11776-11798 there: 10 px of it on field (the green patch at (14390,11790) that run 6's
  piece `rows` listed as a `LAYER?`), and the upper 12 px of the raised piece undrawn.

Measured with `.venv/bin/python tools/rdp2_stripy.py 11752 11824 --scan 13756 16950 8` (band A) and `... 10906 10978
--scan 13756 16950 8` (band B): the edge lines' minima in both metal shots, column by column, as runs; then each end
and the step with `--scan A B 2 --half 1 --tol 1` (A B: 13758 13776, 16914 16936, 14506 14534). Ends: west x 13767
(A) and 13766 (B), east x 16927-16929.

**The cells' outlines, at every copy.** `rdp3_mpd` and `rdp3_mpd1` are placed 61 times (52 and 9: 23 copies in
`trace/rdp1.txt`, 23 in `trace/rdp2.txt`, 16 here, the two masters among them; the Re-read row's "45" is the count
outside this file, 46). `.venv/bin/python tools/rdp3_r95.py copies` (new) classes every column of a copy by the
lines it has and places each step where the classes change; x in the master's coordinates, for chip 2 / chip 1:

| Cell | Step | Median | Range over the copies | Drawn before | Drawn now |
|---|---|---|---|---|---|
| `rdp3_mpd` (52) | the wide part begins (the strip's bottom line gives way to the arm's) | 14588 / 14588 | 14580-14590 | 14584 | 14584 (kept) |
| | notch, west step | 14616 / 14618 | 14614-14622 | 14610 | 14617 |
| | notch, east step (a diagonal: the split falls in it) | 14808 / 14810 | 14798-14812 | 14795 | 14807 to 14815 |
| | the cell's east edge (the bottom line begins again) | 14838 / 14838 | 14836-14840 | 14838 | 14838 |
| `rdp3_mpd1` (9) | the wide part begins | 14180 / 14180 | 14174-14182 | 14193 | 14182 |
| | notch, west step | 14208 / 14206 | 14206-14208 | no notch | 14208 |
| | notch's east end, at the exit tab (the raised top begins) | 14314 / 14314 | 14312-14322 | no notch | 14314 |
| | the raised piece's step down | 14522 / 14522 | 14522-14524 | not drawn | 14519 to 14528 |

- **The load cell's gate arm** (`P 14170,11810:14372,11832`, was from x 14189): `.venv/bin/python tools/rdp3_r95.py
  arm` prints the clean shot along the arm's centre line under the slice's ground rail at the nine copies. At every
  one: pink field (184-204/112-125/116-130) to x 14160-14164, the arm's outline at x 14168-14172, salmon poly at
  x 14176 (197-226/133-160/90-112), the wide part's edge line under the poly at x 14184 (86-109 in red), and
  channel-bright poly from x 14192 (238-249/160-173/103-121). So the arm ends 12-14 px west of the diffusion's edge,
  as it must for the strip above it not to reach the ground inside the C. View `mpd1_A.png` (3x, three shots).
- The pull-down's width in slice s1 goes from 180 to 191 (`tools/t.sh rdp3 netlist.py`: `W/L 191/21`); no other
  size changes.
- Check of the pieces: `.venv/bin/python tools/rdp2_stripcheck.py trace/rdp3.txt 11770 11805` and `... 10924 10959`:
  for each of the eighteen rectangles both chips have the top and the bottom edge line on all columns but at most
  two (4/4 at the west end boxes, 20/20, 8/8 (7 and 6 once), 20-22 of 21-22 elsewhere).
- Overlays: `ov_mpd1_A.png`, `ov_mpd1_B.png` (3x, clean shot and a metal shot: the raised piece's outline from the
  tab to its rounded corner at x 14520, the notch, the arm's pill end at x 14168, the wide part's edge at x 14183),
  `ov_mpd_A.png` (3x, three shots: the master's notch x 14617-14807 with its diagonal, the gap piece in the open).
- Left as drawn and seen on `ov_mpd1_A.png`: the load cell's wide part is drawn to x 14356 above the arm (y
  11788-11808), where the clean shot shows field from about x 14348 (under the 25 px gap between the c track and the
  supply rail, whose margin bar runs down x 14345-14350): at most 8 px, inside the gate's right arm below.
- `tools/t.sh rdp3 sameconn.py 3ef2460b` and `.venv/bin/python tools/sameconn.py 3ef2460b`: both `connections
  identical` (183 nets, 256 transistors; 2,580 nets, 5,421 transistors with every file; 0 errors, 0 warnings). The
  labels `h_eq_r1` and `h_eq_r2` moved from x 15000 to x 14900 (into a gap piece), no new name.
- **The tie box's floor** (review round 4): under the load's tie box the raised piece reaches down to the box's
  bottom line, y 11803 (band B: 10957), between x 14475 and x 14499. Down the box's middle (`tools/t.sh rdp3 px.py
  col 14486 11756 11812 2 acid1b,metal,metal1 --r 2`; band B `... 10910 10966 ...`) both metal shots have the neck's
  top end at y 11778-11782 and the bottom line at y 11802-11804 with a plain floor between (y 11786-11798), and no
  line at y 11788 where the piece's lower edge runs on either side; across it at y 11795 the sides are x 14474-14478
  and x 14496-14500. The two polygons have that tab now (`... x14509 y11788 x14499 y11803 x14475 y11788 x14314 ]`),
  so the neck lies on diffusion over the whole box and not only on its upper 8 px.

### Piece `hold`: the hold device's strip is one diffusion with both lands (R12)

The block's one `?` item was the latch cell's `?D 14720,13224:14824,13246`, the strip under the hold device's
block, uncertain since run 1 for its two ends: each lies under a metal's edge line (the west one under the east
edge of the thin track x 14702-14722, the east one under the supply rail's east edge, x 14806-14814). **It is drawn
`D` now: both ends were read at all 21 copies** (`tools/rdp3_hold.py`, new; x and y are the master's, a copy of
rows RA and RB being the master upside down). `tools/t.sh rdp3 unsure.py`: 0 uncertain items in the trace.

- **East end, seen in both chips.** Between the rail's edge line and the strap there is a gap of bare ground about
  8 px wide (x 14815-14822), and the output land's west outline runs down it at x 14819-14823. `.venv/bin/python
  tools/rdp3_hold.py east` prints the darkest column of x 14816-14824 in each metal shot: beside the land above the
  strip (y 13199-13215) it is the outline, brightness 17-27 in every copy and both chips; **on the strip's rows
  (y 13228-13238) there is no outline: 49-76 in chip 2 and 61-85 in chip 1**, as on the rows below the land
  (y 13249-13259: 62-83 and 64-85), where there is none either. So the land's west side is open exactly where the
  strip arrives. In the same gap the clean shot is green on the rows above (field: red minus green -5 to -45) and
  not on the strip's rows (+11 to +46 at seventeen copies, -3 to +5 at four: `ar2`, `ar3`, `ar4`, `r1_b3`). At the
  master, `tools/t.sh rdp3 textmap.py 14796 13190 14834 13264 2 --acid`: the strip's top line (y 13220-13222) runs
  on across the gap into the land's west outline, which goes up from there, and its bottom line (y 13242-13246) runs
  straight on as the land's; what is hidden is the rail's edge line itself, x 14806-14814.
- **West end, seen in the clean shot only** (so in chip 1 only: no shot of chip 2 shows it, as review round 4
  says). The clean shot has no metal edge line and is protected for about
  10 px beyond the track: on the rows through the poly band at the cell's foot it is flat salmon from under the
  track to x 14726 (`west --verbose`, `band`). `.venv/bin/python tools/rdp3_hold.py west`, on the strip's rows:
  the land under the track is tan (red 180-208, red over green by 6-32), the block from x 14726 is channel-bright
  poly (red 167-251, red over green by 47-92), and between them is **one line at x 14723-14725, red 86-175 (median
  148)**. The same land's own outline against field, its top edge under the middle of the same track, is red 51-92
  (median 84), darker than the junction's line at every one of the 21 copies (the nearest: `r2_b4`, 86 against 71).
  So there is no diffusion outline between the land and the block, only the poly's edge on the diffusion; and the
  5 px that the line covers could not hold a gap between two diffusions (the nearest two in this cell, the feedback
  land and the n2 land above it, are 24 px apart).
- **What does not decide the west end.** Both metal shots have the track's edge line on it (dark x 14720-14728 on
  the strip's rows, x 14724-14728 beside field). Chip 1's fringed stripped shot (`.venv/bin/python
  tools/rdp3_hold.py fringe`): where the control passes (field under the same track above the cell reads green or
  neutral: 18 copies; it fails at `r1_b7`, `r1_b0`, `r1_b3`), thirteen copies have no column of field's colour
  between land and block (lowest red minus green +13 to +25) and five have one near neutral or green (`ar0` +1,
  `r2_b7` -3, `r2_b0` 0, `r2_b4` +8, `r2_b5` -33 at x 14726): mixed, so it is not used. Chip 2's stripped shot is
  green under the track's whole footprint, over land and field alike.
- Views: `hold_m.png` (4.5x, four shots), `hold_6x.png` (6x, both metal shots and the clean shot: the gap east of
  the rail is cream like the land on the strip's rows and green above; the single thin line at x 14723).
- Not touched: whether the device is depletion-mode (AMB-1; the implant is not visible) and `kind=hold`. `cdp2`'s
  copy of this build (`trace/cdp2.txt`: `?D 9341,6113:9446,6128`, upside down, in the central datapath) is that
  package's item; `tools/rdp3_hold.py` reads only this file's copies.
- `tools/t.sh rdp3 sameconn.py bf4da670` and `.venv/bin/python tools/sameconn.py bf4da670`: both `connections
  identical` (an uncertain item drawn firm joins what it joined before).

### Piece `diag`: the right-hand rails' diagonals on their edge lines (R102)

The four right-hand rails step west on diagonals between y 12440 and y 12900, and bus line s0's thin metal runs
down between the last two. Run 3 drew them as paths from a 1.6x view; `areg` run 3 found the first one arriving at
its rail at the wrong angle. `tools/t.sh rdp3 rdp3_diag.py XA,YA XB,YB ... --step 4 --gap 12 --fit` (new) reads a
metal's bright body and the centre of the edge line outside each end on every row, in both metal shots, in a window
that follows the diagonal (the diagonals lie 28-36 px apart along a row, so `tools/areg_r6.py ext`, which wants one
metal in a fixed window, does not fit). Rows on which a poly row's edge lies under the metal read short and are
marked; the others give, for chip 2 and chip 1 alike within 2 px:

| Metal | Upper vertical, edge lines x | Diagonal: west line, east line | Lower vertical | Drawn before, against the lines |
|---|---|---|---|---|
| first rail (VCC) | 16314.5, 16368.5 | x + y = 29136.5 (from y 12822), 29212.5 (from y 12844); as `areg`'s polygon, which begins at y 12895 | `areg`'s | 5-14 px west, at about 38 degrees |
| second (VSS) | 16488, 16541 | 28941 (y 12453-12540), 29016 (y 12475-12561) | 16401, 16455 | 13-16 px west on both edges |
| third (VCC) | 16703, 16759 | 29223 (y 12520-12735), 29299 (y 12540-12757) | 16488, 16542 | 10-20 px east; the lower vertical 4-6 px east |
| fourth (VSS) | 16879, 16933 | 29419 (y 12540-12757), 29494 (y 12561-12778) | 16662, 16716 | west edge 8-13 px west, east edge 3-9 px west |
| thin metal of `db_b7` | 16830, 16852 | 29354.5, 29385.3 (y 12532-12768) | 16591, 16612.5 | 1-3 px west at its top, 9-10 px west at its foot (slope 1.035) |

All five run at 45 degrees (fitted slopes -0.97 to -1.00 where both ends are clean), 53-54 px wide across (75-76 px
along a row), the thin one 22.

- Redrawn: the first rail as a polygon `M [ 16314,12437 x16368 y12845 16313,12900 x16237 16314,12823 ]`, the others
  as paths through the measured corners: `M 16515,12437 16515,12464 16428,12551 16428,12900 w=52`, `M 16731,12437
  16731,12530 16515,12746 16515,12900 w=54`, `M 16906,12437 16906,12551 16689,12768 16689,12900 w=54`, and `M
  16838,12540 16838,12532 16602,12768 16602,12843 w=20`. The thin metal's top stays at x 16838, where the through
  line above it is drawn (3 px west of its edge lines' middle, as noted under Not done).
- Check, with the centre lines of the new paths and `--brief`: the drawn outline lies within 3 px of the edge line
  on 104 of 116 edges read (second rail), 143 of 170 (third), 164 of 186 (fourth), 67 of 72 (first), 117 of 126
  (thin, `--thr 175 --gap 6 --west 26 --east 26`; six of its nine are the top's known 4 px). The others are rows on
  which one chip's bright run stops early at a speck or an edge beneath. At the four rails an edge is off by 4 px or
  more 53 times: 42 times the other chip reads the same edge within 3 px on the same row, nine times the other chip
  reads nothing on that row, and once both are off (the fourth rail's west edge at y 12660, at a poly row's edge:
  -5 and -31).
- Views: `diag_m.png` (before) and `diag_after.png` (1.75x, chip 2's metal shot with the trace outlined, x
  16230-16960, y 12425-12915).
- No contact lies on any of the five between y 12437 and y 12900 except `C 16601,12830` at the thin metal's foot,
  which the path still covers. `tools/t.sh rdp3 sameconn.py 5ccc5959` and `.venv/bin/python tools/sameconn.py
  5ccc5959`: both `connections identical`.

## Ports

The ports are also in `ports.d/rdp3.txt`, one per line (run 4; `tools/openports.py --prefix rdp3`: 59 signal ports,
59 joined, no open end).

North edge, y 10700 (all metal, all continue into rdp2):

| Name | x | Direction | What |
|---|---|---|---|
| `db_b7`..`s7` | 13845, 14236, 14626, 15016, 15407, 15797, 16187, 16577 | through | data lines (rdp2: s0's own line ends at y 10567, in row RC) |
| `db_b7` (second branch) | 16838 (drawn to y 10745) | through | bus s0 on the strap track of slice s7; rdp2 follows it north past y 9440 (its `rdp3_t16837`), so this is how bit s0 reaches the upper array |
| `hc7`..`s7` | 13931, 14321, 14712, 15102, 15492, 15882, 16272, 16663 | out (to rdp2's R0 comparator) | lines compared with R1 and R2; rdp2 finds no driver either and has them end at y 9705-10220, so they are driven from the lower left |
| `h_eq_r0half` | 13348 (L0) | in | rdp2's `h_eq_r0half` (its comparator D); goes south, leaves at (13307,12850) |
| `wr_r4` | 13391 (L1) | out (driven from the south) | `wr_r4` going north = rdp2's `wr_r4` |
| `h_eq_r0` | 13434 (L2) | in | **rdp2's `h_eq_r0`: R0 = c**, the end-of-line match; passes through here, leaves south on L1 |
| `h_eq_r2` | 13478 (L3) | **out** | **R2 = c**; rdp2 has it end on a contact at (13475,9705), poly west along y 9705 |
| `rc0` | 13521 (L4) | ? | turns west at y 12397 |
| `rc1` | 13565 (L5) | ? | turns west at y 11920 |
| `rc2` | 13608 (L6) | ? | turns west at y 11440 |
| `rc_eq_r4` | 13651 (L7) | ? | leaves south on L9; rdp2: its top is a contact at (13649,9919), poly bar from L2's upper piece |
| `rc3` | 13694 (L8) | ? | turns west at y 10965 |
| `vss` | 13783 + 390 k (9 rails) | - | |
| `vcc` | 13998, 14390, 14781, 15170, 15560, 15950, 16340, 16730 (8 rails; on their bodies since run 5) | - | |

Inside the region at its top: `wr_r0`, contact (13690,10815) on the west end of
RC's strobe poly (y 10798-10830; the row is rdp2's, the same net as `wr_r0`).

West edge, x 13330 (all poly, going west):

| Name | y | What |
|---|---|---|
| `rc3` | 10965 | from L8 north |
| `rc2` | 11440 | from L6 north |
| `rc1` | 11920 | from L5 north |
| `rc0` | 12397 | from L4 north |
| `h_eq_r0half` | 12789 (metal, stepping to x 13307) | from L0 north |
| `rst_rc` | 12829 (pad at 13328-13364) | to L0 south (`rst_rc`); the pad's poly comes from the west, not followed |
| `hc7` | 13004 | c line of slice s0 |
| `hc6` | 13418 | c line of slice s7 |

South edge, y 13480 (metal unless noted). The third column was "bd1's track at y 14700", with seven tracks "untraced"
or "by scan"; rewritten 2026-12-27 (run 6, R15) from what is drawn now, each row from the file's own lines
(`mrach.txt` 40, `trunks.txt` 318-319, `hcj.txt`, `wrj.txt`, `eof.txt` 69). `.venv/bin/python tools/busl_mdrawn.py h
13500 13330 14130` lists ten of the lines and three rail pieces at y 13500, none undrawn; its metal test does not
see L0, L4 and L10 there (trap 19), which `mrach`, `wrj` and `hcj` draw (review round 3).

| Name | x | South of y 13480 (file that draws it) | What |
|---|---|---|---|
| `rst_rc` | 13347 (L0) | `mrach`: x 13348 to y 14695, bd1's k6 | |
| `h_eq_r0` | 13391 (L1) | `trunks`: straight to y 14700, bd1's k7 | **R0 = c** (`h_eq_r0`), out |
| `h_eq_r1` | 13434 (L2) | `trunks`: straight to y 14700, bd1's k8 | **R1 = c**, out |
| `hc2` | 13478 (L3) | `hcj`: straight to bd1's k9 | in |
| `wr_r4` | 13521 (L4) | `wrj`: straight to bd1's k10 | in |
| `hc1` | 13565 (L5) | `hcj`: straight to bd1's k11 | in |
| `wr_r2` | 13608 (L6) | `wrj`: straight to bd1's k12 | in: RB's load strobe |
| `wr_r0` | 13651 (L7) | `wrj`: straight to bd1's k13 | in: RC's load strobe |
| `hc3` | 13694 (L8) | `hcj`: straight to bd1's k14 | in |
| `rc_eq_r4` | 13738 (L9) | `eof`: straight (y 13475-14695) to bd1's k15 | |
| `hc5` | 13782 (L10) | `hcj`: ends on a pad with the contact (13782,13893); poly west along y 13884-13902 to the mid-right channel's row end at x 13425 | in |
| `wr_r1` | 13825 (L11) | `wrj`: to y 14001, arm west along y 13993-14010 onto x 13782 (L10's place), south to bd1's k16 | in: RA's load strobe |
| `hc0` | 13871 (poly) | `hcj`: the poly runs on to a pad with the contact (13868,13632); metal south on x 13868, west along y 14041-14059 onto x 13825, south to bd1's k17 | in |
| `hc4` | 14108 | `hcj`: the metal ends on a pad with the contact (14105,14022); poly west along y 14014-14035, south-west from x 13612 to the mid-right channel's row end (13425,14212) | in |
| `vss` | 13933 at y 14695 (run 5); 16125 (bending left); 14175 at y 13485 (run 4) | | the first rail runs on south, stepping east at y 13540-13597, to `bd1`'s rail (which `bd1` draws from y 14690); slice s1's rail runs on into the decode array's ground bus (`decode` draws it from y 13480); the other four end at y 13277 |
| `vcc` | 14021 at y 14695 (run 5); 14391, 14781, 15171, 15560, 15951 at y 13520 | | the first rail runs on south, stepping east at y 13475-13505, to `bd1`'s rail (from y 14690); the five into the decode array's VCC bus |
| `ar0_q`..`s4_q` | contacts 15884,13482; 15839,13437; 15884,13392; 15839,13352 (then poly east) | | `ar0`..`ar3` |
| `ar4_q` | poly, 16170,13307 going east | | `ar4` |
| `ar_load` | 16296,13080 going down | | load strobe of row AR (= `ar_load`) |

Lower right, y 12900 (x > 15800):

| Name | Layer | x | What |
|---|---|---|---|
| `db_b7` | poly | 16798 | going south |
| `db_b4`, `s6`, `s7` | metal | 16818, 16862, 16908 | going south: each ends on the output of one of `dlat`'s bus inverters (as does `db_b7` above); none goes further |
| `vcc` | metal | 16272 (diagonal), 16520 | the second drawn on to (16515,13065), where `dlat`'s column rail begins (run 4) |
| `vss` | metal | 16428, 16690 | the second drawn on to (16689,13065), `dlat`'s rail (run 4) |

The strobes' identities rest on bd1's table for y 14700 and on the stretch y 13480-14700
between the two regions. (Corrected 2026-12-27, run 6, R15: this said the stretch "belongs to no package ... and
[is] not drawn". `wrj` draws the four strobes there, `hcj` the c lines, `trunks` the two match lines, `eof` L9 and
`mrach` L0; the extraction joins each: `tools/unsure.py --equations '^wr_r[0124]$'` gives `wr_rN = NOR(rselN_n,
wr_stb_n)`, all FIRM.)

## Ambiguities

- **AMB-1 (narrowed, see the hold device).** Left open: depletion or enhancement (not
  visible). The strip's two ends were open too until run 7 (2026-12-27; "Run 7", piece `hold`: the east end is
  seen in both chips, the west end in the clean shot only).
- **AMB-3, the strap at x 14886 and the piece at x 14673 ("T2").** Each is a piece of
  metal (strap y 12174-12430 in RA; T2 y 11738-12430: corrected 2026-12-23, run 4, which followed all sixteen
  to their ends and compared them: "R99: the T2 pieces"; it was given as y 11738-12200) with no
  contact found at either end or along it. In slice s7 the strap track carries bus line
  s0 through bands A and B, so a contact from the strap to the latch's q drain (run 1's
  reading, and cdp2's reading of the same cell in the central datapath, "track c") is
  excluded at least in s7: it would tie bus s0 to bit s7 of RA and RB. In s0..s6 the
  strap is a stub and a contact would change nothing. Measured in run 3: the q drain
  under the strap looks the same in all 16 cells of RA and RB, s7 included (clean shot
  164/148/113, s.d. 15-18; chip-1 metal dim, 106-132), so whatever makes the strap look
  dim and narrow over the q drain (y 12297-12349 in RA) is not a contact: it is there in
  s7 too, where a contact is impossible. T2 lies over the gate of T6 at
  y 12121-12145 and over the VSS-tied band at its lower end; a contact to either was
  looked for at 5x by run 2 and not seen. Both look like unused feed-through tracks of
  the cells.
- **AMB-8, node x to the series pair.** The strip y 11963-11978 meets the band's right
  end at x 14694-14700 exactly under a metal-gap line (dark bar, as over diffusion;
  over field it would be an olive strip). Taken as joined.
- **AMB-9, the same latch cell read differently by cdp2** (see "the track inside the
  latch cells"): here the middle track is continuous with no contact (measured in 21
  cells) and the strap has no contact; cdp2 has the middle track ending on the n2 land
  with a contact and the strap on the q drain with a contact. Not mine to fix; the
  measurement that decides it here is `tools/rdp3_boxstat.py` on the points quoted.
- **AMB-10, a break in `wr_r0`'s line on chip 2** at (13652,12708): a 10 px dark gap
  in the chip-2 metal shot only. Chip 1's metal is unbroken and nothing lies under the
  spot. Taken as dirt or a scratch on that die.
- Settled in run 3 and removed: AMB-4 (the contact at the east end of `ar_load` is at
  (16296,13023), ring with a bright centre and a pad, metal south on x 16296: run 1 had
  it 11 px too far west, `arld.png`), AMB-5 (AR track stubs: s1 runs through, s2..s5 are
  isolated stubs), AMB-6 (track continuous in the latch cells), AMB-7 (T7 is real).

## Review

### Round 1 (full review), 2026-12-23: run 4's batch (R11 pieces 1-3, the three rail stretches, R99)

A fresh Claude Fable 5.2 agent, on commit 6ae99851, 36 images in `cache/scratch/rdp3/review-1/` (report received
2026-12-23 18:12 +0000). Told to suspect: T2 in the latch row (one metal or two pieces; a contact at y 12352 or y
12394 or at its south end; slice s4's blot), T2's south end against the latch's contacts, the jogs at y 12486 and y
12530 and the gaps of L1 and L2 beside them, the pads (13346,12829) and (13479,11703), the c line south of each lower
c contact and slice s0's across y 10672-10699, the rail x 14175 into `decode`'s bus, the two rails x 16515 and x
16689 against `dlat`'s, and whether (15927,13070) lies on one rail or two.

What it checked, at 4x-7x in two or three shots with `px.py` profiles and maps:

- Both `sameconn.py e1bf6c52` commands: `connections identical`. `tools/rdp3_mundrawn.py` over the region and its
  extension: only the slivers named above. `amr_supply.py`: x 16515 on drawn `vcc` only, x 16689 and x 14175 on `vss`
  only; `ports.py` pairs both right-hand rails with `dlat`'s (5 px, same names).
- T2: one metal to a square end at y 12428-12430 in all sixteen, one width, no ring, pad or arm (mosaics of both
  bands in both metal shots). Over the dark 35 px the clean shot at x 14664 is protected throughout, so the metal is
  there. The greenish dips at y 12352 and y 12394 are no holes: the same band lies under the data line at y 12355,
  which has no contact there, and y 12396-12400 is the fall-off at the diffusion's edge. The gate-tie box
  (14676,12293) is bright-centred in both metal shots but tan inside in the clean shot: no hole, no widening
  (`t2_tiebox.png`, 7x). Bus contact to T2: dark right across for 20 px; upper c contact to T2: ground in the gap
  but for 8 px over an edge (`cpad_up.png`, 6x). The blot of slice s4 and a spot at (14672,11772) are chip 1 only.
- Bundle: both jogs as drawn, L1 without metal y 12450-12478 and L2 y 12495-12520 (`jogs.png`); the jogs at y
  11507, 12313, 12357, 12400 as tabled; `tl5_tracks.py v` on all twelve tracks matches the table. Pad (13479,11703):
  a ring of 10-12 px, then metal, protected below: joined. Pad (13346,12829): open poly to the x 13307 metal, which
  crosses that poly with no hole; 8 px of ground to the jog above. L4's and L8's pad pairs: ground and field
  between. L2 at y 12440 and L7 at y 12826 are dim in chip 1 only.
- c lines: a dim hump between two edge lines south of the lower c contact at all sixteen; slice s0 across y 10700
  like the other seven.
- Rails: x 14175 unbroken into `decode`'s bus, 35 px clear of its supply bus; the other four ground rails end at y
  13266-13278; x 16515 and x 16689 straight into `dlat`'s with bare ground between; (15927,13070) on one rail, body
  x 15928-15972; no rail dark across y 10560-10840.
- Strap and track: `tools/rdp3_gap.py` reaches 92 at most; the 21 copies look alike.

Findings: none.

Not checked, by its own account: the 334 pairs and 187 arms one by one (it ran `tools/rdp3_r11.py` and viewed about
ten pads); `rdp2`'s fourteen `padjoin.py` contacts (not this run's); band B's latch row in the clean shot and T2's
comparator stretch in chip 2; a break in T2 shorter than about 20 px under a dark bar (it would join nothing); the
data lines across y 10700 (measured by the run, `tl3_thin.py`); the ports file beyond its three new rail lines and
the c-line rows; its mosaics of the strap were too small to show a bridge (the measurement stands alone there).

Round 1 (at 6ae99851): no findings.

### Round 2 (full review), 2026-12-26: run 5's batch (R6: pieces `rails`, `data`, `c`, `thru`, `rz`)

A fresh Claude Fable 5.2 agent, on commit b365f848, 28 images in `cache/scratch/rdp3/review-2/` (report received
2026-12-26 02:49 +0000). Told to suspect: the c lines south of the upper c contacts and on both sides of the lower
ones (is the wider pair of lines the pad's metal, or an outline or margin edge), the data lines at the bus contacts,
the two new rail stretches y 13480-14690 (the steps, anything under or on them, the meeting with `bd1`'s), the
moved supply rails and the piece added in `rdp3_lat` (other packages' copies too), anything that only one slice
shows, and the end pads (16908,12656) south, (16296,13023) south, (16818,12744) south, (13391,12438) north.

What it checked:

- Both `sameconn.py 21d53a51` commands: `connections identical`.
- c lines south of the upper contact, all 16 copies at 1 px in three shots: both metal shots have a deep line at x
  14735-14737 (brightness 10-26 against 36-98 beside it) that the clean shot lacks, so it is the pad metal's edge;
  the clean shot shows field there, not poly; a bar of 5-6 rows is all that stays unseen. A certain gap (L0's jog
  above the pad (13346,12829)) shows 8-10 rows of bare ground and open green instead. Lower contact and upper north:
  bars of 16 rows or fewer, the body between (mosaics).
- Data lines: rows RA and AR's bus contacts by column profile, row RB's with `rdp3_r6.py` and a view of s7; both
  edge lines across the 17-29 px stretch over the tie box (three slices, with shift and clean-shot controls); the
  free ends in row AR.
- Rails: the new stretches y 13440-14730 at 2.1x with every trace outlined: unbroken, the steps as drawn, no ring,
  only the drawn poly row at y 14012-14032 beneath, meeting `bd1`'s. Bodies within 1 px of every drawn supply
  centre. The diagonals and the thin diagonal.
- `thru`: the latch's track alike in every copy of rows RA, RB, AR, no arm; open poly south of row AR's track end;
  the spare tracks' ends; s7's blot is chip 1 only.
- `rz`: all 43 pad sides give 5-22 dark rows (33 in chip 2 at the lower contact of x 16058, where chip 1 shows the
  metal), against 32 to over 54 where a metal stops.
- Undrawn metal: 30 cuts with `busl_mdrawn.py`, nothing but finding 2's tab.

Findings, all three geometry only, each checked by the run in the photos:

1. **The moved rail is 4-6 px from the latch's strap contact** (`C 14825,13128`, x 14812-14838; it was 12), and
   the rail is notched there; the strap's west edge is at x 14824, drawn x 14813. Confirmed (`px.py row 13128 14786
   14846 2 metal,metal1,acid1b`, and rows y 13084-13182 of the three shots at x 14788-14818): the notch is y
   13098-13168, 12 px deep, at all 21 copies. Fixed: the thirteen rails are polygons with the notch; the strap is
   redrawn on its edge lines x 14824 and x 14858 with its pad (piece `rails`).
2. **The piece round the supply contact** was drawn y 13052-13088 and the metal stands west from y 13040 to y 13092;
   a second 10 px tab at y 13188-13202 was undrawn. Confirmed and more: the west edge line is at x 14744 all the
   way from y 13038 to y 13222 (the two "tabs" are where nothing lies under it; between them the clean shot has a
   line at the same x, and the metal shots have none at x 14754). Fixed: one piece `M 14757,13037 y13223 w=26` in
   the cell.
3. **Notes**: "never more than 6 rows with nothing" at the bus contacts; it counts 7-8 at row RB s0 and s1.
   Both are right: 6 is the tool's `none` (no line and no body), 7-8 its `unseen` (one edge line only), which
   reaches 19 at s7's row RB contact. The sentence now gives both (piece `data`).

After the fixes: `tools/t.sh rdp3 sameconn.py b365f848` ends `connections identical` (183 nets, 256 transistors, 0
errors before and after), and `.venv/bin/python tools/sameconn.py b365f848` ends `connections identical` (2580
nets, 5421 transistors, 0 errors before and after; it covers `rdp1`'s, `rdp2`'s and `areg`'s copies of the cell).
View `cache/scratch/rdp3/r6/f1_after_RA.png` (5x, row RA's copy).

Not checked, by its own account: a break inside one 5-8 row edge bar; the piece round the contact by overlay beyond
three copies; 40 of the 43 pad sides by eye (measured only); the x 16838 line beyond its bars.

Round 2 (at b365f848): no findings that change a connection.

### Round 3 (full review), 2026-12-27: run 6's batch (pieces `r15`, `rows`, `rz`, `ends`, `strap`)

One fresh reviewer (Fable 5.2) on the branch at 935d5d1d, told that the run changed nothing in the trace and that
each piece claims the trace is right as drawn. Told to suspect: a row stepping exactly one track under a rail, or in
the gap just outside one, where the tool's seven columns do not look, and the flags explained from one view each
(the diagonal rails, the supply rail x 14364-14418); the dark, blotchy rows under that rail (a contact, a
diffusion?); T5's bar, whose band to the strip shows no field, and the dim patch at the master; T6's gate end, read
from one profile under a metal; the match pull-down's top arm at the diffusion's edge; the strap, read from chip 2's
metal shot only at 1.9-2.4x. It used 27 images (`cache/scratch/rdp3/review-3/`).

What it checked, by its own means:
- `rz`: a continuous scan of its own (the pair of edge lines within 5 px of the drawn centre, every 2 px, in four
  shots): all 17 rows have the pair in two or more shots along their whole length except at end contacts; an empty
  track fails on about 85% of samples and `mra`'s steps show breaks; the tool's controls behave (`--row 9319` clean,
  an empty track `STEP`). The rows under the diagonal rails in chip 2's metal and stripped shots, the two corners,
  the field in the gaps between the separate rows on y 12744 and y 12831, the strobe at (16340,12417) in three
  shots; a scan of all tracks for an undrawn row: none.
- `rows`: every one of the 20 rows in its open stretches (chip 2's metal shot blue 54-58, chip 1's green 76-82:
  poly; the match strips 85 and 111-113: diffusion); the four rows under the rail x 14364-14418 straight and orange
  in chip 2's stripped shot with no ring: residue on chip 1; the cross-unders contact to contact.
- `ends`: T5's strip unbroken at all copies (views of both bands, the tool run again), the bar's end the same at the
  two copies with no strip; T6, G1, G2 and T_a's gate free with ground beyond; the pull-down's arm ending at about
  x 14580 with field west; the strip and strobe ends dead with field beyond in chip 2.
- `strap`: no arm, pad or bridge at any of the 21 copies in chip 1's metal shot and the clean shot, nor in a flank
  scan chip by chip; a speck in the clean shot at (14893,13193) has no ring in either metal shot.
- every signal contact of the cell copies on its ring (`tools/rdp1_rings.py`).

One finding, **notes only** (no shape, no connection): piece `r15` cited `tools/busl_mdrawn.py h 13500 13330 14130`
("13 metals, 0 undrawn") as listing the lines south of y 13480; the 13 are ten of the lines and three rail pieces,
and the tool misses L0, L4 and L10, which are there in both metal shots and drawn. **Confirmed** (the tool's output
of this run: centres 13391, 13435, 13477, 13565, 13608, 13651, 13696, 13738, 13824, 14107 and the rails 13917,
13990, 14027); the two sentences are corrected. All fourteen table rows matched the files by the reviewer's own
query. `trace/rdp3.txt` is unchanged since 435bf88b (`git diff 435bf88b -- trace/rdp3.txt` is empty), so
`tools/t.sh rdp3 sameconn.py 935d5d1d`: `connections identical`; `.venv/bin/python tools/sameconn.py 935d5d1d`:
`connections identical`.

What it could not check: field in the 9-12 px band at T5's bar (not seen at 1 px in any stripped shot: the free
end rests on the plain strip and on the copies without one); how far the pull-down's top arm overhangs the
diffusion's edge (the clean shot's line at x 14592-14596 is the boundary of the rail's protected margin, not the
edge); `tools/rdp3_ends.py strap` finds only fragments on known metal, so the views carry that reading; the cells'
interiors beyond the named ends were not reviewed again.

Round 3 (at 935d5d1d): no findings that change a connection.

### Round 4 (full review), 2026-12-27: run 7's batch (pieces `strips`, `hold`, `diag`)

One fresh reviewer (Fable 5.2) on the branch at f0d43956, told that the three pieces claim to be geometry only, with
each piece's shapes and what each must still join. Told to suspect: the hold strip's west end (read in the clean
shot only, under a metal's edge line in both metal shots: a gap of field, two outlines, the land not being a
diffusion on those rows) and its east end at the four copies where the clean shot reads neutral; the raised piece
in slice s1 (12 px higher, continuous under the supply rail, its top against what lies above, the tie box and the
load below); the gap pieces' overlap with the cells' diffusion and the notch at copies in `rdp1` and `rdp2`; the
load cell's arm end against the diffusion's edge, and the wide part's east edge above the arm; the diagonals'
corners, the rails' and the thin metal's clearances, its foot over `C 16601,12830`, the joins at y 12437 and
y 12900. It used 18 images (`cache/scratch/rdp3/review-4/`).

What it checked, by its own means:
- `hold`, west end, all 21 copies in the clean shot at 1 px: one line at x 14722-14725, 3-8 px wide, never doubled,
  red 86-175 against 40-92 for the land's own outline and 94-158 for a control of its own, a certain transistor
  edge (T_b's drain edge, x 14632); no pink column on either side; the block at x 14730 brighter than the foot band
  at the same x at every copy (+17 to +123). Weakest copies `ar1` (95) and `r2_b4` (86, outline 71). The neutral
  column at x 14728-14731 in chip 1's fringed shot is there on the foot band's rows too, where the poly is
  continuous: the margin, not field.
- `hold`, east end: text maps of both metal shots at `ar1`, `ar3`, `r1_b3` and chip 2's stripped shot at seven
  copies: no outline in the gap on the strip's rows, a dark outline above, the strip's top line crossing the gap;
  the clean shot's dark bar at `r1_b3` is not in chip 2.
- `strips`: the raised piece in both bands, from the tab through the 25 px gap (edge lines y 11764/11788 and
  10918/10941 at x 14353; chip 2's stripped shot: diffusion inside, field above), under the supply rail (flat tan,
  6x), to the tie box and the step; nothing above it; the green patch at (14378,11805) has no outline and is not
  in band B. The arm's rounded end 10-12 px west of the diffusion's edge line with field all round (three copies
  by eye, the tool's nine). Overlays at the master and at copies in `rdp1` (`r6c_b0`, `r3c_b2`) and `rdp2`
  (`r0hc_s1`); all four strip ends dead; `sameconn.py 3ef2460b` both ways; W 191.
- `diag`: the outlines on the edge lines in both chips (1.7x, and 4x at the first rail's foot and the thin metal's
  two corners), ground between all neighbours, `C 16601,12830` covered, tops and bottoms overlapping their
  continuations (`areg`'s polygon, `M 16428,12895`).

One finding, **geometry only**: under the load's tie box (`B 14473,11774:14499,11803`, both bands) the raised piece
was drawn to y 11788, where the box's floor goes down to its bottom line at y 11802-11804 (column x 14486 in both
metal shots), so poly lay on diffusion for 8 px only. **Confirmed** (the profiles are in piece `strips`: no line at
y 11788 in the box, a line at y 11802-11804, sides x 14474-14478 and x 14496-14500; band B the same 846 px up) and
fixed: both polygons have a tab x 14475-14499 down to y 11803 (10957). After the fix, `tools/t.sh rdp3
netlist.py`: 183 nets, 256 transistors, 0 errors, 0 warnings; `tools/t.sh rdp3 sameconn.py f0d43956`:
`connections identical`; `.venv/bin/python tools/sameconn.py f0d43956`: `connections identical`.

What it could not check: the hold strip's west end in chip 2 (no shot of that die shows it: the reading is chip 1's
clean shot alone); the other 55 cell copies and 17 gap pieces by eye (it ran `rdp3_r95.py copies` and
`rdp2_stripcheck.py` again and saw no outlier); band B's raised piece under the rail at 6x (profiles and a 3.2x
view).

Round 4 (at f0d43956): no findings that change a connection.

## Not done

Nothing is undrawn in the region, and every port is joined. What is left:

- **No re-read item that names this block is open** (2026-12-27; since then R103, the latch cell's ground land at the row west ends, below): R95, R12 and R102 are done here ("Run 7"); R15,
  R66, R71, R73, R74, R78 in run 6; R6, R11, R99 in runs 4 and 5; R80's question for these rows (is the latch's thin
  track drawn through, and is it bridged in one row?) was answered by run 5's piece `thru` and run 6's `strap`: a
  piece as long as the cell at each of the 21 copies, both ends free, no bridge. `tools/brief.py rdp3` prints what
  the list says now.
- R100 (supply metal): the first supply rail is one drawn metal from `rdp1`'s top (y 5664) to `bd1`'s end (y
  16900), and nothing drawn feeds it: `tools/amr_supply.py --list vcc` lists it as (13572,5664)-(14046,16900).
  Its feed is to be looked for at those two ends (neither is in this region). Under it, south of this region, two
  pale stripes that `tools/railprof.py` calls diffusion: the one at y 14147-14168 is `hcj`'s poly row (`P
  14100,14025 x13612 13418,14219` crosses under the rail there, and both metal shots show its two edge lines); at
  the one at y 14312-14327 the clean shot down the rail's centre is flat (137-139, 146-150, 103-107 from y 14306 to
  y 14339: no line, no change of colour) and neither metal shot has a dark line, only a paler band: a mark on the
  metal, nothing beneath (`tools/px.py col 14021 14306 14340 3 acid1b,metal,metal1`). Nothing to draw.
- Geometry left as it is: the ground rails are 60 wide where about 54 fits (centres within 3 px); the latch's thin
  track is drawn 3 px west of its edge lines (x 14879 and x 14900); the strobes' free east ends are drawn to x 16926
  where the end line lies at x 16918-16922 (run 6); the through line x 16838 and the top of `db_b7`'s thin metal
  below it are 3-4 px west of their edge lines' middle (x 16830 and x 16852); `rdp3_mpd1`'s wide part is drawn east
  to x 14356 above the top arm as before (run 7 read its west side, the notch and the arm, not that edge).
  `rdp2`'s supply rails north of y 10700 are 8 px west of the bodies (not this file's).
- **The latch cell's ground land at a row's west end** (found 2026-12-27 while the review ran; geometry only, not
  drawn). The cell draws the land `D 14536,13126:14600,13202` with a corner piece `D 14535,13100:14562,13128`
  ("where the previous cell's T_a ends") and an oval hole `C 14555,13163 s=30x58`. Where a row has no previous
  cell, the land begins about 50 px later (the master's y about 13150) and the hole is about 25 px long: the clean
  shot down the corner's column is pink field (172-190/110-125/117-128) where the corner piece and the land's first
  24 px are drawn, and tan from the outline on. It is so at all nine west-end copies: `ar0`, `r1_b7`, `r2_b7`
  here, `r0_b7`, `r4_b0`, `r6_b0` in `trace/rdp2.txt` (`rdp2` run 6 saw it at `r0_b7`), `r7_b0`, `r5_b0`, `r3_b0` in
  `trace/rdp1.txt`. `tools/t.sh rdp3 px.py col X Y0 Y1 4 acid1b,metal,metal1 --r 2` with (14158, 13088, 13212),
  (13766, 12236, 12356), (13766, 11390, 11510), (13767, 10632, 10752), (13376, 8872, 8998), (13376, 8114, 8240),
  (13376, 7354, 7480), (13375, 6160, 6286), (15414, 6160, 6286); middle copies to compare: (14157, 12236, 12356),
  (14548, 13088, 13212). The same nets (the land is `vss` either way; nothing crosses the part drawn over field).
  One cell serves every copy and the trace format has no variant of an instance, so drawing it needs a second cell
  for a row's west end or a change to the format: proposed to the coordinator in run 7's handoff. (Coordinator, 2026-12-27: it is
  Re-read item R103 now, with a way that needs neither: the land and its hole as small cells of their own.)
- `tools/padjoin.py --file rdp3` still lists fourteen contacts of this file's latch cell as `rdp2` places it (y 8293,
  y 9052 and (13653,8959)), against `bust`'s, `rdp1`'s and `rdp2`'s metals: for R11 at `rdp2`.
- AMB-3: what the latch's thin track ("strap") and T2 are for. Both float: no contact, pad or arm at any copy (runs
  4-6).
- AMB-1, what is left of it: whether the latch's hold device is a depletion device (its strip and both ends are
  firm since run 7; the implant does not show in any shot).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- `rc_eq_r4` (lines 297, 381, 415) is `rc_eq_r4` (`eof`): its top is the contact (13650,9925); the
  bar comes from L2's upper piece, which starts at the contact (13433,9665). The contact (13736,12826)
  at the top of L9 is on that path (AMB-036).

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- The capacitor device on `h_eq_r1`'s row at (14066,11661) lies in this region and is drawn in `trace/rdp1.txt` (2026-12-17).
