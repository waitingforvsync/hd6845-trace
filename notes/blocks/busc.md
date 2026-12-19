# busc: the bus field between the strobe logic and the input buffer row

Region x 13200-17750, y 16900-18560 (master list), and since run 3 x 17750-18150, y 17040-18150 (D7's input
protection, which `dpad` left). Trace: `trace/busc.txt`. Most of the region is other packages' wiring and gates
(`cdp4`, `regs`, `bd1`-`bd3`, `inrow`); this package drew what they left.

## Status

As of 2026-12-19 05:42 +0000 (run 3, a run of Tom Seddon's loop; Claude Fable 5.2). **The package is finished:
nothing in its region is undrawn** (the cuts behind that are under "Run 3", "The survey").

- **The driver of `d_hiz`** (run 1; x 17040-17450, y 17070-17965; 10 transistors, firm): `d_hiz` = NOT
  `rd_data_e`, two inverters and a push-pull stage; its two supply metals (run 2).
- **D7's input protection and input line** (run 3; x 17500-18000, y 17000-18110; 1 transistor): `dpad`'s cell
  `dpad_prot` mirrored top to bottom, its tie contact, the last stretch of the pad's series strip, and the line
  `d7_in` from the protection node to `dbus`' input inverter. With it `d7_a` = NOT `d7`: the pin D7 reaches its
  input buffer by drawn geometry, as D0-D6 do. No uncertain item.
- **Three VCC rails to the VCC band** (run 3; metal only): `bd3`'s rail x 14586-14634, `regs`' x 15798-15890 and
  `bd2`'s x 16491-16539 with its arm y 17518-17564 into this package's wide vertical x 16952-17040, each drawn on
  south to `inrow`'s band (y 18130). `vcc` falls from 30 separately drawn pieces to 26.

## Not done

Nothing in the package's region (x 13200-17750, y 16900-18560; x 17750-18150, y 17040-18150). Left to other rows:

1. **The comb inside the protection** (x 17868-17920 of the cell; here y 17590-17975): not drawn in any of the
   eight copies (`notes/blocks/dpad.md`, "Seen and NOT drawn"; AMB-005). D7's copy has it like the others.
2. `inrow`'s band is a rectangle from y 18130; beside the wide vertical its real top edge lies at y about 18176
   (x 16938) and 18210 (x 17060) (`tools/px.py col`, both metal shots; view `r3_j1.png`; review round 3), so the
   rectangle covers 45-80 px of bare ground there. Geometry only, in `inrow`'s file: the vertical's own metal runs
   on into the band and the metal is one.

## Run 1 (2026-11-27), piece `dhz`: the driver of `d_hiz`

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 06:41 -0600. Region x 17040-17450, y 17070-17965, and the output's metal
north and east to (17641,17084). 10 transistors, 2 new nets (`rd_data_e_n`, `rd_data_e_b`; `d_hiz` gets its
driver), 0 errors, 0 warnings, no uncertain item. Views in `cache/scratch/busc/`: `s1_m`, `s2_*` (overviews),
`a_*`, `b_*`, `c_*`, `d_metal`, `k_*`, `p6`, `top_m` (photos at 3.3-6x), `o1_c`, `o2_c`, `o3_c`, `om1`, `om2`
(overlays). The clean shot is unusually readable here (wide transistors under contact straps: tan diffusion,
salmon poly, pits where contacts were), so diffusions and polys were taken from it by runs of colour classes
down columns and along rows, the straps and contact rings from the two metal shots (`tools/busc_rings.py`,
`tools/busc_pits.py`), and every junction from raw profiles (`tools/px.py`).

### What it establishes

    rd_data_e_n = NOT rd_data_e                 stage 1: pull-down G7, depletion load Gs                firm
    rd_data_e_b = NOT rd_data_e_n               stage 2: pull-down G6, depletion load under the E block firm
    d_hiz       : pulled to VCC through G1 (two parts), G3 and G4 while rd_data_e_n is high,
                  pulled to VSS through G2 and G5 while rd_data_e_b is high        (a push-pull output stage)

So **`d_hiz` = NOT `rd_data_e`**, buffered: the data pins are driven while `rd_data_e` is high, that is (`bd2`
run 3) while `e_b` is high in a read of the data register by the selected chip, and float otherwise. The high
level of `d_hiz` is made through enhancement pull-ups (one threshold below VCC, believed). The input
`rd_data_e` arrives on `bd2`'s thin metal (pad (17080,17949), metal east along y 17950); the output leaves on
a metal north along x 17363 and east along y 17084 into the data bus column's `d_hiz` metal (x 17631-17651,
`dpad`).

**Which rail is which.** The west supply is VCC by drawing: it is one metal with the data bus column's VCC
rail (`dbus`: `M 17527,8287:17585,17000`), through the wide metal y 16970-17020 that the rail turns west into
and that metal's turn south along x 16990-17060 to the strap over islands A1 and A2 (view `top_m`). The east
rail (x 17406-17452) is **taken as VSS and labelled so**: the pull-downs of both inverters and of the output
end on it, both loads have their gates tied to the node on their other side, and nothing else fits; where it
goes from its foot (east at y 17850-17906) is not drawn; review round 1 followed it east and south on a wide
metal x 17465-17520 to `inrow`'s `vss` rail (Ambiguity 1).

### Layout: one stack of strips

Horizontal poly gates over wide diffusions; every strip between two gates has a metal strap with a row of
contacts at a 40 px pitch. From the top (y of each strip from the clean shot down x 17190, 17290, 17330):

| y | Strip or gate | On |
|---|---|---|
| 17128-17188 | islands A1 (x 17118-17220) and A2 (x 17250-17324), field between them | VCC |
| 17189-17211 (17173-17211 over A2) | gate G1 | `rd_data_e_n` |
| 17213-17256 | strip A3 (x 17118-17336; a field notch 17225-17245 down to y 17222 between the islands) | `d_hiz` |
| 17284-17327 | strip B1 (x 17160-17369) | VSS |
| 17329-17347 | gate G2 | `rd_data_e_b` |
| 17352-17398 | strip B2 | `d_hiz` |
| 17400-17418 | gate G3 | `rd_data_e_n` |
| 17423-17468 | strip B3 (x 17119-17369) | VCC |
| 17471-17489 | gate G4 | `rd_data_e_n` |
| 17494-17539 | strip B4 | `d_hiz` |
| 17542-17558 | gate G5 | `rd_data_e_b` |
| 17565-17610 | strip B5 | VSS |
| 17612-17634 | gate G6 | `rd_data_e_n` |
| 17636-17680 | strip B6 (x 17181-17362) | `rd_data_e_b` |
| 17690-17727 | the E block: poly over the column x 17305-17362 | `rd_data_e_b` (stage 2's load) |
| 17730-17778 | the load's box, contact (17335,17753) | VCC |
| 17706-17748 | Ds1 (x 17119-17196), contact (17158,17726) | VCC |
| 17750-17788 | gate Gs (x 17088-17226) | `rd_data_e_n` (stage 1's load) |
| 17799-17842 | strip D1 (x 17118-17362) | `rd_data_e_n` |
| 17845-17867 | gate G7 | `rd_data_e` |
| 17869-17908 | strip D2 | VSS |

Transistors as extracted: G1 102/22 and 74/38 (the poly is 38 long over A2), G2 199/18, G3 and G4 250/18,
G5 250/16, G6 188/22, G7 244/22, loads 59/37 (stage 2) and 77/38 (stage 1).

### The polys

- **`rd_data_e_n`**: G1's west end runs on west to x 17083 and south as a column x 17083-17099 under the VCC
  metal (salmon, no hole) to the pad P3 (17084,17404); G3 starts from that pad. G4 and G6 have pads of their
  own, P4 (17083,17492) and P6 (17082,17620). One thin metal x 17074-17092 joins the three pads and runs on
  south to the strap over D1 (`tools/follow.py 17085 17550 N`: end (17083,17402); `S`: corner (17093,17822),
  east to (17351,17817)). Each pad has a ring in both metal shots and a hole in the clean shot
  (`busc_rings.py`: 112, 147, 112). A small dark ring at (17100-17115, 17610-17630) beside P6 is G6's poly in
  the gap between that thin metal and the VCC inner rail, not a contact (view `p6`).
- **`rd_data_e_b`**: G2 and G5 both run east into a column x 17406-17424 along the block's east side, under
  the VSS rail (salmon, no hole). The column's foot turns west along y 17686-17704 into the E block, and an arm
  of it ends in a framed box (17250-17280, 17686-17724) on a tongue of strip B6 (down x 17265: tan from B6
  through the box, with two thin bars where metal edges cross). So the strip B6 is this net.
- **Gs** ends east in a framed box (17222-17252, 17756-17792) on a tab of strip D1: stage 1's load is tied to
  its output.
- **G7** runs east past the stack and south (x 17420-17440, past the VSS rail's foot) to the pad
  (17428,17949), the east end of `rd_data_e`'s thin metal y 17950.

### The loads

- Stage 1: the diffusion x 17119-17196 runs from Ds1 (VCC: contact (17158,17726) on the strap of the inner
  rail) south under Gs into D1.
- Stage 2: the column x 17305-17362 runs from B6 south under the E block to the box (17305-17362,
  17730-17778) with its contact (17335,17753; ring 135). The column's west edge is one dark line x 17300-17304
  from y 17685 to y 17785 in the clean shot, across block and box alike. The box's metal is the VCC arm: row
  y 17738 is metal in both chips from x 17268 across a single 8 px line (the box's west edge under the metal)
  to x 17324; at y 17752 there is no metal west of the box. The arm also covers the E block's lower part
  (y 17706-17727: chip 1's metal shot is metal there, and the clean shot is salmon with no hole, 228-241 /
  151-180: no contact; chip 2's metal shot is dark there, which is not explained).

### The metals, and the gaps between them

- **VCC**: the wide metal's foot (x 17040-17112), its strap over A1 and A2, south along x 17078-17112 to
  y 17366 (x 17080-17100 down to y 17262, to x 17121 below), an inner rail x 17124-17156 from y 17320 to
  y 17748 with straps over B3 and Ds1, and an arm east along y 17706-17746 (y 17727-17746 where it passes
  stage 2's tie box) to the load's box.
- **VSS**: the east rail x 17406-17452 from y 17286 to its foot at y 17906, with straps over B1, B5 and D2.
- **`d_hiz`**: the strap over A3; a link x 17176-17206 south (over B1's west end and G2: no pit, salmon) to the
  strap over B2; from that strap's east end a link x 17338-17372 south (over the east ends of G3 and G4 and
  the east end of B3: no pit) to the strap over B4; and from A3's strap the output north along x 17353-17373
  to y 17077 and east along y 17078-17090 to the column's metal (`tools/follow.py 17354 17200 N --gap 30`:
  corners (17366,17084) and (17646,17085), then south on the column's metal). No pad on the run east
  (`cdp4_candh.py h` every 6 px, x 17380-17630: none).
- **`rd_data_e_n`**: the strap over D1 and the thin metal x 17074-17092 north over P6, P4 and P3.
- **`rd_data_e_b`**: the strap over B6 alone.
- Gaps measured as bare ground between two edge lines in both metal shots (`tools/px.py`): the `d_hiz` link
  against B1's strap (row y 17300, x 17218-17226), B3's strap against the east link (row y 17445,
  x 17334-17346), the east link against the VSS rail (x 17386-17396), the VCC inner rail against B5's and B4's
  straps (rows y 17585 and y 17515, x 17166-17174), the VCC metal's south end against the thin metal (down
  x 17085: metal to y 17366, orange poly y 17374-17388, metal from y 17398), the thin metal against the inner
  rail (rows y 17450 and y 17580: ground x 17102-17108, olive in the clean shot).
- Hidden branches: `tools/eof_tee.py` on every gate and both columns: none.

### Field, not layout

Plain areas inside the block that are field (chip 2's stripped shot R-G 0-8 against +14..+26 on diffusion):
the rectangle (17255-17300, 17755-17790); the outlined strip round the block's foot (17060-17100, 17845-17935
and y 17915-17935); the area east of the top group (17385-17460, 17105-17260).

### Ambiguities

1. (Closed by run 2, piece `sup`: the rail is drawn to `inrow`'s ground rail.) **The east rail is VSS by reasoning, not by drawing.** If it were not, nothing here would work as a
   circuit. Review round 1 followed its foot to `inrow`'s `vss` rail by a wide metal (x 17465-17520) that no
   package draws yet.
2. **The two framed boxes** (the ties of the two loads) are drawn `B`: heavy outline, lighter centre, each at
   the end of a load's gate poly that has no other driver.
3. **Stage 2's load diffusion under the E block** is not seen (poly and metal lie over it); it is drawn
   because B6 and the box line up in x, their common west edge prints as one line, and the stage has no other
   load.
4. **The contact rows** are drawn where `busc_rings.py` finds a ring in both metal shots and the clean
   shot's pits agree; a contact more or less in a row changes nothing.
5. **G1's two parts**: over A2 the poly is 38 long against 22 over A1 (down x 17290 and x 17170 in both metal
   shots). Both islands are on VCC; why the right part is longer is not known.

### Ports

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `rd_data_e` | metal | (17100,17950) | in | `bd2`'s thin metal from its pad (17080,17949) |
| `d_hiz` | metal | (17641,17084) | out | joins the data bus column's `d_hiz` metal x 17631-17651 (`dpad`) |
| `vcc` | metal | x 17040, y 17130-17270 (west) | supply | the wide metal from the column's VCC rail |
| `vss` | metal | (17442,17880) (east) | supply | the east rail's foot; goes on east, not followed |

### Left after run 1 (both done since)

- Where the east rail goes from its foot: run 2.
- The rest of `busc`'s region: run 3.

## Run 2 (2026-11-27), piece `sup`: the driver's two supply metals

Matt Godbolt, on Claude Fable 5.2, 2026-11-27 07:44 -0600. Wiring only: 8 metal rectangles, no transistor, no contact, no
uncertain item. Its purpose: run 1 named the driver's west supply VCC from a view and its east rail VSS by
reasoning (Ambiguity 1); both are now joined by drawing to rails other packages name. The full extraction's
`vss` falls from 167 separately drawn pieces to 164 and `vcc` from 117 to 116; no other net changes
(`tools/sameconn.py d9bab64`: connections identical, alone and with every file).

- **VCC.** The data bus column's VCC rail (`dbus`: x 17527-17585, drawn to y 17000) runs on to y 17018 and
  turns west into a wide metal y 16974-17018 (down x 17300: metal y 16976-17016 in both chips; down x 17556:
  bright to y 17018, so rail and horizontal are one), which turns south at x 16992-17060 (row y 17060: metal
  x 16994-17058) and widens east at y 17130 into the driver's strap over A1 and A2 (row y 17200: metal x 16994
  to x 17106 with one 8 px dark line at x 17074-17078, the west edge of G1's poly column under it). From
  y 17214 its west edge is x 16974, its east part ends at y 17282, and below that the vertical is x 16974-17040
  and runs on south down the block's west side, apart from the thin
  metal x 17082-17098 (bare ground x 17046-17066 between them at y 17330): drawn to y 17420. Under the L the
  clean shot is field throughout (pink and green interference colours; view `vcc2`); one poly column crosses
  under the horizontal at x 17527-17545 (salmon, no hole).
- **VSS.** The strap over D2 runs on east over G7's poly column (its two edges print through the metal at
  x 17416-17420 and x 17440-17444 on row y 17880, orange-tinted metal between, no hole) into a wide metal
  x 17468-17518 (row y 18100) that starts at y 17864 and runs south to y 18430. Under it the clean shot is
  field but for `cdp4`'s two poly rows y 18000-18020 and y 18065-18085 (salmon, no hole; view `vss2`). At its
  foot an arm west along y 18381-18431 is one metal with `inrow`'s ground rail (`M 13707,18381:17480,18431`,
  "extent to the right not yet checked": it runs to x 17518; row y 18405 is metal from x 17400 to x 17516).
  An arm east along y 18192-18254 passes over `cdp4`'s `d7_out_n` poly column (x 17595-17613: salmon, no ring) and
  the poly cross-under of `dpad`'s `d_hiz` line (x 17633-17655;
  `dpad`: "a poly cross-under below the wide horizontal metal at y 18175-18250") and joins the wide vertical
  metal from x 17690 on (`dbus`' "VSS trunk x 17690-17765"): drawn to x 17720.

So Ambiguity 1 of run 1 is closed as far as `inrow`'s rail and `dbus`' trunk are VSS.

## Run 3 (2026-12-19), pieces `d7p` and `vccs`: D7's input protection and line, three VCC rails

Tom Seddon's loop, on Claude Fable 5.2, 2026-12-19 05:42 +0000. One transistor (a clamp), no new net (`d7_in`
becomes the pad's net `d7`), no uncertain item. Full extraction: 2536 nets, 5357 transistors, 0 errors,
0 warnings; `vcc` 30 separately drawn pieces to 26. Views in `cache/scratch/busc/`, names beginning `r3_`.

### The survey: what was left in the region

`.venv/bin/python tools/undrawn.py 13200 16900 17750 18560 --cell 150` (diffusion and poly, 40 px) and the same
with `--layers M --near 25`, then every cell above about 40 % looked at on views with every package's trace
outlined: the whole region at 0.56x (`r3_s1w`, `r3_s1e`), and at 1x x 16300-16940 / y 16900-17560 (`r3_a1`),
x 16760-17400 / y 17100-17760 (`r3_a2`), x 15560-16200 / y 17320-18220 (`r3_b1`), x 17360-17780 / y 16900-18200
(`r3_c1`), x 17480-18120 / y 17040-18120 (`r3_c2`), x 16440-17120 / y 17380-18280 in the metal and the clean
shot (`r3_j1`, `r3_j2`). What these cuts show: the bus field west of x 15450 is metal tracks and hop rows, all
drawn; the gate groups at x 15560-16260 are `bd2`'s, `bd3`'s, `regs`' and `cdp4`'s and are drawn. Undrawn were
only the two pieces of this run. After it the metal map has no cell above 30 % except bare ground
(x 15600-15790 and 15900-16050 at y 17500-17700; x 16800-16950 at y 17350-17500; x 17400-17550 beside the
driver's rail). The cuts say nothing about a unit that is drawn without its load or a row drawn short.

Leads of the Queue row, closed without drawing:

- "Open green areas at x 16990-17125, y 17150-17380" (`tools/opendiff.py`): they lie under the wide VCC metal
  x 16976-17040, not in the open. The clean shot there is pink within 12 px of each edge of the metal and grades
  to green in the middle with no outline (`tools/px.py row 17300 16960 17060 6 acid1b,acid`: 174-180/118-124/121
  at x 16972-16984 and 17032-17044, 110/160/87 at x 17002-17014); the same tint lies under `bd2`'s rail
  ((16515,17300): 133/148/104) and under this metal at (16995,17700). Field under the middle of a wide metal
  (guide, trap 1), not a diffusion.
- "What lies under the supply rail x 16490-16541 south of y 17100": field, and from y 17460 one poly column
  x 16506-16528 of another net lengthwise under it (drawn by its package; no contact: `r3_k1.png`, 2.5x, three
  shots).
- "The column under `bd2`'s left ground rail below y 17400" and "the unit east of the VCC rail beside `regs`'
  inverter": drawn since (`r3_b1.png`).

### Piece `d7p`: D7's input protection (x 17685-18000, y 17560-18110)

`dpad` drew the protection of D0-D6 as its cell `dpad_prot` and left D7's ("Not traced: ... D7's protection").
**It is the same cell mirrored top to bottom**:

    tools/t.sh busc findcell.py 17685 6050 18000 6520 --min 0.4 --region 17500,17300:18300,18200 \
        --orient 0,m0,180,m180 --layer acid1b --cell dpad_prot
    @inst dpad_prot 3,11510 mx=17842.5 rot=180 o=17842.5,6285    # score 0.84 at 17846,17795   (metal shot: 0.75)

placed so in `trace/busc.txt` (`@requires dpad`, tag `d7`). The copy read against the photos (`r3_e1.png` 1.65x,
metal and clean shot with the overlay; `r3_g12.png` 2.5x, the master's top end above D7's foot end;
`r3_i12.png` 4.4x, the U and the outer strip's corner):

| Part of the cell | In D7's copy |
|---|---|
| rail side, nine contacts to the VSS rail | x 17688-17775, contacts x 17696-17721, y 17583-17968: nine rings on the rail in the metal shot |
| clamp gate (frame's left arm) | x 17781-17811, y 17570-18020: red-brown poly in the open between the rail and the node's metal |
| node, nine contacts, metal column | x 17813-17871; column x 17817-17853; pits in the clean shot |
| frame: the arm across | at the foot, y 17982-18020 (the master's top arm) |
| right arm, the U, the outer strip | x 17923-17958; the U at the top, y 17568-17590, x 17923-17998; outer strip x 17981-17998 down to y 18105: salmon under the VCC band, one piece (`r3_i12.png`) |
| the tie run to the rail | at the foot, y 18085-18105, west to x 17715; khaki field between it and the frame's arm, as at the master |
| neck and metal stub | at the top: neck x 17825-17855, y 17534-17590; stub x 17826-17850, y 17520-17590 |

Per copy, as `dpad` draws them for D0-D6:

- **The tie's contact**: the run ends west on a pad under the VSS rail's own metal with a contact at
  (17727,18097): a ring x 17712-17745, y 18082-18115 with a bright centre in both metal shots, a cream pad with a
  green hole in the clean shot (`r3_e2.png` 2.6x both metal shots; `r3_g12.png`). The rail is one metal past it
  (`tools/px.py col 17727 17980 18200 10 metal,metal1`: red 178-223 in chip 2 from y 18010 to 18070 and from
  18130 on, the ring between). So the frame, the clamp's gate, is on `vss` as in the other seven: a grounded-gate
  clamp, W/L 397/30, `kind=clamp`.
- **The series strip's last stretch**: `dpad` draws D7's strip to x 17920. It runs on west along y 17528-17548
  into the top of the neck, 20 px north of the U; no poly crosses it. `tools/px.py row 17538 17816 17932 3
  acid1b,acid,metal`: open diffusion from x 17867 to 17915 (clean shot green 105-129/137-162/57-77; chip 2's
  stripped shot red over green by 28-38; chip 2's metal shot 168-173/125-134/91-98, pinker than the ground west
  of the neck, 167-170/146-149/80-85). Between strip and neck each shot has one dark line of 6-8 px at the edge
  of the stub's metal, at its own x (clean shot 17858-17864, chip 2's stripped shot 17849-17855, metal shot
  17849-17852 and nothing at 17858-17864): the metal-edge line `dpad` found at the other copies' necks, not two
  edges with field between. Control, the row 22 px south (`px.py row 17560 17816 17890 3 acid1b,acid`): east of
  the neck's line chip 2's stripped shot has field (red over green by 5-11 at x 17861-17867).

### Piece `d7p`: the input line `d7_in`

From the node's metal column to `dbus`' port, 1,150 px, no transistor and no branch:

| Stretch | Geometry | Evidence |
|---|---|---|
| stub to pad A | thin metal x 17830-17846 from the cell's stub (y 17520) north to a pad (17838,17489) | `tools/tl5_tracks.py v 17840 17470 17600`: metal from the ring to the column, one 9 px bar at y 17527-17536 (the strip's edge beneath); green hole at y 17494; `r3_d1.png`, `r3_d2.png` (4x, four shots): ring and bright centre in both metal shots, pits in chip 2's stripped shot |
| pad A to pad B | poly row y 17485-17503, x 17556-17825, under the thin metals x 17590-17610 and 17625-17650 and the VSS rail | orange in chip 2's metal shot at five open places (146-185/88-128/42-68; `tools/px.py col X 17474 17512 3 metal,acid,acid1b`, X = 17580, 17665, 17680, 17780, 17805), salmon under the rail ((17728,17492): 216/161/113); no branch: `tools/eof_tee.py h 17485 17503 17582 17818`, none on either flank |
| pad B | (17556,17493) | ring, bright centre, green hole (`r3_f2.png`, 5x); field west and south of it (metal shot 164-171/136-147/85) |
| pad B to pad C | thin metal x 17550-17567 over field | `tools/px.py row 17300 17530 17590 3 all`: 203-220/161-178 in both metal shots, pink (178-188/122-126/125) in the clean shot; `tools/tl5_tracks.py v 17558 17100 17520`: no break between the two rings; no arm (`px.py col` 9 px off each edge, y 17145-17475: no metal) |
| pad C | (17558,17122) | ring, bright centre, green hole (`r3_f1.png`, 5x). **Not on `d_hiz`'s metal**, which passes 8 px north of the ring: `tools/px.py col 17560 17084 17112 2 metal,metal1,acid1b` has bare ground in both metal shots (138-142/118-120) and open green field in the clean shot at y 17098-17104 |
| pad C to the port | poly column x 17531-17548, from y 17136 on pad C's west side north under `d_hiz`'s metal and the wide VCC metal to (17531-17548,17000), where `dbus`' poly ends | `tools/px.py col 17540 16960 17110 6 acid1b,metal,metal1`: salmon without a hole under both metals (205-228/158-174), open poly between them; `tools/eof_tee.py v 17531 17548 17000 17104`: none |

All round pad A: field east (x 17868-17900) and north (y 17440-17468) of the ring in three shots.

    d7_a = NOT d7        (dbus' input inverter; the gate is now the pad's own net)      firm

`d7_in` is an alias of `d7` (`@alias d7 d7_in`, as `dbus` and `dpad` do for D0-D2 and D6): on the chip the pad
and the node are apart by the series strip, a diffused resistor; the netlist has one net.

### Piece `vccs`: three VCC rails drawn on to the VCC band

Each rail was drawn by its package to a round y and labelled `vcc` there; each runs on south over field and
other nets' poly cross-unders to `inrow`'s band (`M 13690,18130:17420,18258`). Metal only; no contact on any
(no ring in either metal shot on `r3_j1`, `r3_k1`, `r3_m123`; nothing but field and those polys beneath in the
clean shot, `r3_j2`).

| Rail | Drawn before | Drawn now | Measured |
|---|---|---|---|
| `bd3`'s supply rail | x 14584-14634 to y 17300 | x 14586-14634, y 17295-18140 | `tools/tl5_tracks.py v 14609 17280 18140 --half 8`: no stretch over 13 px without metal in both chips (the bars are the hop rows' edges, 22 px apart) |
| `regs`' rail | x 15795-15890 to y 17500 | x 15798-15890, y 17495-18140 | the same test at x 15842: none over 14 px; eight poly rows cross under it (one of `regs`, y 17637-17655; seven of `cdp4`, y 17767-18048) |
| `bd2`'s rail | x 16491-16539 to y 17100 | on to y 17564, and **an arm east, y 17518-17564, x 16491-16980**, into the wide vertical | `tl5_tracks.py v 16515 17080 17600`: metal to y 17561; the arm on `r3_k1.png` (2.5x, both metal shots and the clean shot): one metal across six poly columns, whose edges print through as dark lines; the clean shot's protected band is unbroken from x 16490 to 16980 |
| this package's wide vertical | x 16974-17040 to y 17420 | x 16974-17040 to the arm, x 16952-17040 from y 17518 to y 18140 | `tl5_tracks.py v 16995 17400 18200`: none over 10 px; rows at y 17440, 17600, 17800, 18150 for the edges; three hop rows pass under it (y 17945, 18010, 18078) |

All four reach the band: `tools/px.py col X 18100 18180 2 metal,metal1` is metal on every sample for X = 14609,
15842, 16995.

### Ports (run 3)

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `d7_in` | poly | (17531-17548,17000) | out | the pin D7 behind its protection, into `dbus`' column to the input inverter |
| `d7` | diffusion | (17920,17528-17548) | in | `dpad`'s series strip from D7's pad |
| `vss` | poly | (17727,18097) | supply | the clamp gate's tie onto the VSS rail x 17690-17765 |
| `vcc` | metal | (14586-14634,17300) | supply | `bd3`'s rail |
| `vcc` | metal | (15798-15890,17500) | supply | `regs`' rail |
| `vcc` | metal | (16491-16539,17100) | supply | `bd2`'s rail |
| `vcc` | metal | x 14586-14634, 15798-15890, 16952-17040 at y 18130 | supply | into `inrow`'s band |

The port of run 2 "the wide VCC metal runs on south" (16976-17040,17420) is gone: drawn through.

### Ambiguities (run 3)

None new. The comb of the protection (AMB-005) is as open in this copy as in the other seven.

## Review

### Round 1 (full review), 2026-11-27, piece `dhz`

A fresh Claude Fable 5.2 agent, on commit 8826117, 20 images in `cache/scratch/busc/review-1/` (4.3-6x in two
or more shots, with `tools/px.py`, `tools/textmap.py`, `tools/follow.py`, `tools/busl_mdrawn.py`). Told to
suspect: which strap is on which metal (the two `d_hiz` links past B1's and B3's straps, the east link against
the VSS rail, the thin metal against the inner rail and the VCC metal's south end, the straps over B4, B5 and
B6 against the inner rail, B1's and B5's straps into the east rail, B3's and Ds1's into the inner rail); the
strap over A1 and A2 and whether the wide metal is the VCC rail's; the poly joins and any contact on either
poly column; the two buried contacts and whether the loads' diffusions exist; a contact from the VCC arm to
the E block; G1's two parts and the loop between the islands; the output's metal; anything not drawn.

Findings, none of which changes a connection (all confirmed by me and fixed):

1. **Inner VCC rail** is x 17124-17156, not x 17106-17140 (row y 17515: metal x 17126-17154 in both chips,
   bare ground x 17105-17117). Moved, with the straps that start on it.
2. **East rail** is x 17406-17452 (row y 17505), drawn x 17400-17442. Moved.
3. **The VCC arm** was drawn over the lower half of stage 2's tie box; at x 17250-17280 it is y 17727-17746 and
   clears the box. Narrowed there. No contact either way.
4. **The west VCC metal** is x 17080-17100 for y 17180-17258 and widens to x 17121 only below y 17262. Redrawn.
5. **Gs** runs west to x 17088 (drawn 17100), **G7** to x 17096 (17110), **B1**'s west edge is x 17160 (17170).
6. **The loop between the islands** is a field notch in A3 (17225-17245, down to y 17222); G1 is one poly, 36-38
   long over A2 and 20 over A1. Notch drawn (Ambiguity 5 stands: the reason for the longer part is not known).

Checked and found as drawn by the reviewer: every gap between metals of different nets is bare ground between
two edge lines in both chips, with no pit or hole under either link or under the inner rail over B2, B4 and
B5; the strap over A1 and A2 is one metal with the wide VCC metal, which runs to `dbus`' rail; B1, B5 and D2
join the east rail, B3 and Ds1 the inner rail; the poly joins (G1, the west column and P3, with open poly
y 17372-17388; G3, G4 and G6 from their pads, stopping at x 17386 with field before the rail; G2 and G5 into
the east column; the foot into the E block; G7 to its pad); no contact on either poly column, on G7's column
or on the E block (chip 2's dark patch is absent in chip 1); stage 2's channel exists (diffusion edge lines
cross the open poly at x 17300-17306 and x 17369-17375), Ds1 runs under Gs into D1, both tie boxes read as
buried contacts; the output is one metal to (17641,17084), joined to the column, crossing a poly column at
x 17528-17548 without contact; the three outlined areas and the strip x 17045-17068 are field.
**The east rail** (the reviewer's own following, not drawn here): from its foot east, then south on a wide
metal x 17465-17520 to `inrow`'s `vss` rail (y 18381-18431), clear of `inrow`'s VCC band. So Ambiguity 1 has
a second leg to stand on; the wide metal is no package's yet.
Could not be settled from the photos (reviewer): the thin metal through the rims of P4 and P6 (6 px bands
that read orange in chip 2 and yellow in chip 1; read as metal over poly, and nothing else could feed G4 and
G6); B5's strap into the rail (a 9-12 px dark line that coincides with the poly column's west edge beneath);
a greenish patch at (17265,17710) in stage 2's tie box in the clean shot, like a contact hole, with no bright
centre in either metal shot (stage 1's box, with no metal near, shows the same green).

Connections before and after the fixes (commit 8826117 against the fixed tree):

    tools/t.sh busc sameconn.py 8826117            ->  connections identical
    .venv/bin/python tools/sameconn.py 8826117    ->  connections identical

Recorded 2026-11-27 07:06 -0600.

Round 1: no findings that change a connection.

### Round 2 (full review), 2026-11-27, piece `sup`

A fresh Claude Fable 5.2 agent, on commit df72766, 14 images in `cache/scratch/busc/review-2/`. Told to suspect:
each join claimed as one metal ((a) `dbus`' rail into the horizontal, (b) the corner, (c) the vertical into the
driver's strap, (d) the strap into the wide ground metal across two dark lines, (e) the arm into `inrow`'s rail,
(f) the east arm into the trunk), a touch with a neighbouring metal, contacts under the wide metals, and whether
the other packages' rails are the metals joined here.

**No finding changes a connection.** Three remarks, confirmed and fixed (geometry and wording):

1. The VCC vertical's west edge steps west at y 17214 (to x 16972-16974), not at y 17262. Redrawn.
2. The trace covered bare ground at (17040-17066, 17283-17300) (the vertical's east part ends at y 17282).
   Removed.
3. A second poly column crosses under the east arm, `cdp4`'s `d7_out_n` at x 17595-17613, without contact
   (salmon, no ring in either metal shot): the comment and notes now say so.

Checked and found correct by the reviewer: the joins (a)-(f), each at 4x or more in three shots with profiles,
all one metal (the dark lines at (a) x 17524-17530 / 17548-17552 and (d) x 17416-17420 / 17440-17444 are 6-8 px
poly edges over protected salmon, with no boundary strip between metals); `inrow`'s rail unbroken from x 16780 to
x 17515 and `dbus`' rail from y 16490 to y 17018; no contact under either metal (three spots examined and
rejected); the neighbours clear (the `d7_out_n` and `rd_data_e` pads, `d_hiz`'s metal ends, `inrow`'s VCC band's
end at x 17413 against the vertical at x 17468); full extraction 0 errors. Not checked by the reviewer: `dbus`'
rail north of y 16490, `inrow`'s rail west of x 16780, the trunk outside y 17700-18700, the VCC vertical south of
y 17440; chip 2's stripped shot is fringes under these metals, so "no contact" rests on the clean shot and both
metal shots.

Connections before and after the fixes (commit df72766 against the fixed tree):

    tools/t.sh busc sameconn.py df72766            ->  connections identical
    .venv/bin/python tools/sameconn.py df72766    ->  connections identical

Recorded 2026-11-27 07:56 -0600.

Round 2: no findings that change a connection.

### Round 3 (full review), 2026-12-19, run 3's batch: pieces `d7p` and `vccs`

One fresh reviewer (Claude Fable 5.2), on commit 96348478, images in `cache/scratch/busc/review-3/`. It was told
what the two pieces claim and to suspect: the cell copy at every part (placed from a cell search and overlays,
not re-read gate by gate) and anything within 40 px outside it; the contact (17727,18097) under the rail; the
strip's junction with the neck at (17858,17538) and any poly across the strip; pad C against `d_hiz`'s metal;
pad A all round and the stub's metal; a contact on the poly row under the VSS rail or the two thin metals; the
poly column under the VCC metal and `d_hiz`'s metal; on the rails a contact onto a poly beneath, a real break,
the corner and the arm's east end, whether each reaches the band, and whether a drawn rectangle covers another
net's contact.

**No finding changes a connection.** Three remarks, each checked by the tracer:

1. The comment on `regs`' rail said nine hop rows; eight poly rows cross under it. Confirmed
   (`tools/busl_items.py 15835 17495 15850 18140 --layer P`: one of `regs`, seven of `cdp4`; the clean shot down
   x 15844 has eight salmon runs). Comment and notes corrected.
2. Beside the wide vertical the band's top edge is at y about 18176 (x 16938) and 18208 (x 17060), not 18130:
   `inrow`'s rectangle is 45-75 px too tall there, over bare ground. Confirmed (`tools/px.py col 16938 18120 18270
   4 metal,metal1`: metal from y 18176; at x 17060 from y 18212). The vertical's own metal is continuous to y
   18256 (reviewer), so the join stands. Geometry only, in `inrow`'s file: not changed here; in Not done and the
   handoff.
3. The poly column runs on down pad C's west side to y about 17140, where it was drawn to y 17110. Confirmed
   (`tools/px.py col 17540 17100 17150 4 acid1b,metal`: salmon to y 17132). Drawn to y 17138; joined either way.

Checked and found correct by the reviewer: the cell copy against D6's by overlay and at 4x at the U and the
foot (nothing extra within 40 px; a dark line inside the right arm at x 17944-17948 and across the foot arm at
y 17998 is in D6's copy too, and the poly is unbroken salmon across it); the contact (17727,18097) at 4x in four
shots (ring, pitted box in chip 2's stripped shot, green hole); the strip into the neck (one 6 px line in each
shot at its own x, diffusion in the other shots at each place; no poly across x 17856-17920); pad A (the stub's
metal continuous, field north and east); the poly row at 4x in four shots, one poly, no hole under the two thin
metals or the rail (`tools/textmap.py`), no branch; pad C (8 px of bare ground to `d_hiz`'s metal); the column
y 16960-17110 (solid poly in both stripped shots, no hole; a dark patch at (17530-17548, 16992-17004) in chip
1's metal shot only); the rails (no stretch over 15 px without metal in both chips on three lines each, no ring,
the arm into the vertical one metal at 3x, nothing beneath two dots); the new metals touch only `vcc` metal and
their own contacts; the green under the vertical has no outline in any shot; extraction 0 errors, `d7_a` = NOT
`d7`, the clamp 397/30. Not checked by the reviewer: each hop-row crossing under `bd3`'s and `regs`' rails at 4x
(seen at 1.5-1.6x); the survey claim beyond 0.57x metal views and the cells `tools/undrawn.py` flags (a row
drawn short would not show); `tools/unsure.py` (no `?` item in the new lines); the comb (AMB-005).

Connections before and after the fixes (commit 96348478 against the fixed tree):

    tools/t.sh busc sameconn.py 96348478            ->  connections identical
    .venv/bin/python tools/sameconn.py 96348478    ->  connections identical

Recorded 2026-12-19 06:03 +0000.

Round 3: no findings that change a connection.
