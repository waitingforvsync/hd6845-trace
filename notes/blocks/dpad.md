# Data pad cells D0-D7 (`dpad`)

Region: x 17640-19150, y 5950-19150 (the eight pads down the right side, D0 at the top).
Trace: `trace/dpad.txt`. Scratch images: `cache/scratch/dpad/` (names in brackets below).

## Status

2026-12-26 03:30 +0000 (run 2). Traced and extracting (the file alone: 35 nets, 119 transistors, 0 errors, 0 warnings; no `?` item):

- the output cell `dpad_cell` (output fingers, extra pull-down fingers, the two-NOR pre-driver under the VCC band, the two
  straps), master D0, placed on D1-D7; all sixteen equations firm;
- `d_hiz`, one line through all eight cells (its driver is `busc`'s: `d_hiz` = NOT `rd_data_e`);
- the input protection clamp `dpad_prot` on D0-D6 with the VSS rail beside it (D7's is the same cell mirrored, in
  `trace/busc.txt`); the bond pad's metal, its contact box and the pad's series strip, per copy, so that each protection node is
  the pad's own net `d#`; the input lines of D0 and D1 to `dbus` (D2-D7's are `dbus`'s and `busc`'s);
- **run 2** (re-reads; "Run 2" below): R11's sixteen cases of `tools/padjoin.py` read in both metal shots, all as drawn; row J's
  metal drawn on into I' (R100: every `vss` of the die is one piece of drawn metal now); R93: the cells' supply pieces end inside
  drawn metal at the first and last copies; `ports.d/dpad.txt` written (34 meetings, all on the nets the trace joins).

AMB-003 is settled (see Logic).

Instance offsets from D0 (tag = pin):

| | D0 | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
|---|---|---|---|---|---|---|---|---|
| `dpad_cell` | 0,0 | 0,1735 | 1,3470 | 1,5054 | 2,6637 | 2,8242 | 2,9847 | 3,11452 |
| `dpad_prot` | 0,0 | 0,1736 | 1,3469 | 1,5118 | 2,6723 | 2,8306 | 3,9911 | not placed |

The protection sits 0-86 px lower relative to the output cell from D3 on, which is why
it is a cell of its own (and why a composite made with the output cell's offsets is
doubled there).

## Inventory (D0 coordinates)

| What | Where |
|---|---|
| VCC band (metal) | x 17900-18200, the whole height |
| Finger stack: rows A vcc 6733-6787, B pad 6808-6862, C vss 6883-6937, D pad 6958-7012, E vcc 7033-7087, F pad 7108-7155 | diffusion 17897-19040 x 6733-7155, one block; gates g1 6787-6808, g2 6862-6883, g3 6937-6958, g4 7012-7033, g5 7087-7108 |
| Extra pull-down fingers: G' vss 7185-7242, H' pad 7262-7318, I' vss 7340-7390 | diffusion 18742-19037 x 7155-7390, continuous with row F; gates gr1 7165-7185, gr2 7242-7262, gr3 7318-7340 joined by the poly bar 18690-18732 x 7168-7340 |
| Field strip between row F and the pre-driver | y 7155-7175, x 17897-18740 (green in acid1b under the band and in the gap between the F and G metals; no poly) |
| Pre-driver, under the band | loads U' 17957-18085 x 7225-7262 and L' 17957-18085 x 7318-7355 with the VCC pocket between them (three contacts, y 7292); field bars 17937-17957 x 7215-7368 and 18085-18107 x 7255-7368, field box 18085-18195 x 7215-7258 |
| Pre-driver, right of the band | rows G 7175-7228 (11 contacts), H 7250-7302 (8), I 7322-7378 (3), J 7400-7452 (5), K 7492-7540 (3), x 18195-18665 at most |
| Pull-up strap (metal) | x 17861-17881, y 6790-7522; contacts 17860,6797 (g1), 17860,7040 and 7080 (g4, g5), 17862,7208 (pu tab), 17857,7514 (pu tab) |
| Pull-down strap (metal) | x 17804-17822, y 6925-7350; contacts 17818,6937 (g2, g3), 17815,7335 (pd tab) |
| `d_hiz` contact | 17637,7385 in every cell; poly east along y 7375-7398 |
| Input protection | 17685-17960 x 6060-6550 (D0); rail x 17690-17765 |
| Bond pad (metal), the same in every cell | square 18515-19024 x 6049-6558; west tab 18363-18515 x 6374-6558 running on over the contact box; neck 18840-19024 down to row B |
| Series strip's contact box | diffusion 18272-18360 x 6478-6565, contact 18307,6523 (in the cell) |
| Series strip (diffusion, about 22 px between its edge lines) | per pad, see the table under Input protection |

## Logic

### The cell's gates (traced; all sixteen equations are FIRM in `tools/unsure.py --equations`)

    d#_pu = NOR(d_hiz, d#_out_n)        gate of the pull-up fingers
    d#_pd = NOR(d_hiz, d#_pu)           gate of the pull-down fingers

    pin D# = high through the pull-ups when d#_pu is high, low through the pull-downs
             when d#_pd is high, floating when both are low.

So: `d_hiz` high gives `d#_pu` = `d#_pd` = 0, the pin floats (the tri-state check of
AMB-003 holds); `d_hiz` low gives `d#_pu` = NOT `d#_out_n`, `d#_pd` = `d#_out_n`, and
the pin is the inverse of `d#_out_n`.

Transistors of one cell (14), as extracted for D0:

| Transistor | Gate | Between | Where | W/L |
|---|---|---|---|---|
| load U' | `d0_pu` (buried contact 17905-17939 x 7222-7253 at its left end) | vcc pocket, `d0_pu` | 17957-18085 x 7225-7262 | 128/37 |
| load L' | `d0_pd` (buried contact 17905-17939 x 7315-7358) | vcc pocket, `d0_pd` | 17957-18085 x 7318-7355 | 128/37 |
| strip 1 | `d_hiz` | `d0_pu` (row G), vss (row H) | y 7228-7250, x 18195-18630 | 435/22 |
| strip 4 | `d0_out_n` | `d0_pu` (row K, under the band y 7492-7540, tab 17840-17900), vss (row J, under the band y 7430-7466) | y 7466-7492, x 17840-18365 | 525/26 |
| strip 2 | `d0_pu` (the poly of U' continued: down x 18143-18163, east along y 7302-7322) | `d0_pd` (row I and the region west of the vertical piece), vss (row H) | to x 18597 | 494/20 |
| strip 3 and its piece under the band | `d_hiz` | `d0_pd` (row I, under the band y 7368-7405), vss (row J, under the band y 7430-7466) | y 7378-7400 east of x 18200, y 7405-7430 under the band | 581/23 |
| g1, g4, g5 | `d0_pu` | vcc (rows A, E), `d0` (rows B, D, F) | three fingers | 1143/21 each |
| g2, g3 | `d0_pd` | `d0` (rows B, D), vss (row C) | two fingers | 1143/21 each |
| gr1, gr2, gr3 | `d0_pd` | `d0` (rows F, H'), vss (rows G', I') | three fingers | 295/20 each |

How the nodes are made up:

- **`d#_pu`** = the diffusion under the band at y 7175-7215 (it runs east into row G
  without a break) + row K and the diffusion under the band at y 7492-7540 (joined to
  row G by the metal x 18225-18250) + the two tabs west of the band that the pull-up
  strap contacts + the poly of U' and strip 2.
- **`d#_pd`** = the diffusion under the band at y 7368-7405 + the region between the
  right field bar and strip 2's vertical piece + row I + the tab 17800-17900 x
  7310-7360 that the pull-down strap contacts + the poly of L'. Row I's metal goes
  east and up the column x 18685-18722 to three contacts on the poly bar of the extra
  fingers.
- **vss** = rows H and J (their metals are joined at x 18270-18300; J's metal leaves
  east as a wide line to the ring) + the diffusion under the band at y 7430-7466 and
  its tab 17840-17900 x 7445-7466.
- `d_hiz` poly: in from the contact along y 7375-7398, a wider piece under the pull-up
  strap (no contact: the strap is plain 18 px metal over it in the metal shot), under
  the band along y 7405-7430, up a diagonal at x 18160-18200 to strip 3, round the east
  end of row H (x 18635-18655) and back west as strip 1 to x 18183.

### What the earlier readings got wrong (AMB-003)

- Rows G and K were taken for VCC. No metal joins them to the band (a 20 px gap at x
  18205-18225 from y 7160 to 7545 in the eight-copy metal composite and in each copy
  [c2m, Rm_all, RR7]); the diffusion of the pull-up node runs into row G; and the load
  U' has its buried contact on that node. They are the pull-up gate node.
- Row H was read as tied to `d_hiz` by a buried contact at 18597-18632 x 7250-7298.
  That box is the end of row H's diffusion showing bright green where no metal covers it
  (H's metal ends at x 18592); the `d_hiz` poly passes east of it (x 18635-18655) and
  in the chip-2 shot the box is plain diffusion with no poly on it [z_b1]. Row H's metal
  joins row J's at x 18270-18300: VSS.
- The two "closed green shapes" under the band are field: they end the channels of the
  two loads on both sides, and the box is where U' and strip 1 end. With them as field,
  U' and L' are two separate loads sharing the VCC pocket.
- "Gate 7170" below row F does not exist: y 7155-7175 is a field strip (green, not
  salmon, in acid1b; plain, not granular orange, in the chip-2 shot) [z_c, z_d, z_e].
- The "small buried contact at 17835-17858 x 7440-7460" is the corner of the vss tab
  showing through where the strap's metal does not cover it: a green dot with a dark rim
  in acid1b in every copy, nothing but the box corner in the chip-2 shot [m_small].
- The end of strip 4 (18355-18387 x 7455-7500) is not a buried contact either: the
  poly simply ends 17 px past the diffusion edge at x 18365 [z_a].

### Traced and believed

Traced: everything in the table above, in the composite and in each copy.

Not seen directly, but drawn firm (so `tools/unsure.py --equations` reports FIRM for them):
the evidence below was re-checked by review round 1 at 4.5x in three shots, which found the
bars sit exactly in the metal gaps, vanish over poly, and are absent in rows A and E where
the metal is continuous: the signature of a metal-gap artefact (guide trap 2), not of a
diffusion break. If a later reading disproves one of them, the item becomes `?D`:

- That the diffusion is continuous where a metal gap leaves a dark bar across it in
  acid1b (trap 2): at the band's west edge x 17890-17900 (the three tabs) and at x
  18205-18222 and 18250-18262 (rows G to K). At x 18232, under the G-K metal, the
  colour is the diffusion's tan without a step from y 7404 to 7464, so row J and the
  vss strip under the band are one region; the tabs' top and bottom edges run straight
  on into the band in the chip-2 composite [z_f, z_g]. The pull-down strap reaches its
  node only through the tab 17800-17900 x 7310-7360, so that one matters; the pull-up
  strap has two tabs and the G-K metal.
- Between row J's metal and row K's (y 7452-7462, x 18262-18365) the dark bar hides
  whether the diffusion is continuous there. It changes only the width of strip 4's
  channel.
- Which rail is VCC and which VSS comes from the loads and pull-downs, as elsewhere.

## Input protection (traced except the comb and D7)

Traced (cell `dpad_prot`, D0 coordinates): one diffusion with the rail side (x
17685-17775, nine contacts at x 17705 to the rail metal), the clamp gate (the frame's
left arm, poly x 17778-17808) and the node (x 17810-17868, nine contacts at x 17830 to
a metal column that leaves south). The frame (the clamp's gate) is tied to VSS (below), so
the clamp is a thin-oxide grounded-gate transistor between vss and the pad net `d#`, W/L
397/30, gate vss (annotated `kind=clamp`: off in normal operation).

The rail x 17690-17765 is VSS: it is metal-continuous with `dbus`'s VSS rail (x
17355-17400) through the trunk at y 6625-6708 [rail, o3], and a metal test along it
finds no gap from y 6068 to 18080 other than contact rings.

Seen and NOT drawn (composite with the protection's own offsets, `--comp dpadp`
[pr1, pt]):

- The frame: left arm, top arm y 6058-6098, right arm x 17920-17955 down to y 6515
  (drawn as plain poly). The big diffusion's outline runs to x 17938 and up to y 6080,
  under the arms.
- A comb at x 17868-17920, y 6105-6500: about ten poly fingers alternating with
  U-shaped outlined bars, over the node's east part. In `inprot` the same shape was
  taken for buried contacts tying the frame to the node (AMB-005).
- A poly strip x 17978-17995 from above y 6040 down to y 6500, joined to the foot of the
  right arm at y 6495-6515; field (green) between it and the arm.

(The two strips first listed here as "a poly strip along y 6530-6548" and "from the bond
pad ... not followed further" are one diffusion strip, the pad's series strip: below.)

**The frame is tied to VSS** (review round 2, confirmed in the photos by the tracer): its
right arm and the outer strip x 17978-17995 join in a U at the foot (y 6490-6512, acid1b
4.5x, `chk_foot.png`); the strip runs up to y 5985 and west along y 5975-5995 to a contact
on the rail at (17727,6000) (ring in metal, green patch in acid1b, `chk_prot0.png`; the
reviewer saw the same in all seven copies, D1 at 3.7-5x); in D0 a 20 px metal stub joins
it to the rail's top. Drawn in the cell. So the clamp is off in normal operation, as a
grounded-gate clamp. The rail contact and its poly pad are drawn per copy: in D0 the pad
hangs below the top run (contact 17727,6002, with the metal stub); in D1-D6 the pad is in
line with the run and the contact is at y 5978 in cell coordinates, under the rail's own
metal (metal and acid1b at 3.2x, all seven, `s_rc.png`).

### The pad's series strip (drawn)

How the pad reaches the node: the bond pad's metal has a tab west to a contact box
(the same place in every output cell), and from the box one narrow diffusion strip runs
round a loop, east of the VCC band and under it, to the neck of the protection node. It
is the input's series resistor; the output fingers are on the pad's metal directly. The
route differs from pad to pad, so the strips are drawn outside the cells (absolute
coordinates of the strip's centre line; width 20 drawn, about 22 between the edge lines):

| Pad | From the box, north along x | West along y | South along x | West along y, to the neck | Bottom run relative to D0's |
|---|---|---|---|---|---|
| D0 | 18318 | 6065 | 18080 | 6541 | 0 |
| D1 | 18318 | 7801 | 18080 | 8278 | 0 |
| D2 | 18319 | 9578 | 18081 | 10055 | 44 lower; neck drawn longer |
| D3 | 18320 | 11140 | 18081 | 11660 | 0 |
| D4 | 18321 | 12744 | 18082 | 13266 | 0 |
| D5 | 18321 | 14350 | 18082 | 14848 | 0 |
| D6 | 18322 | 15955 | 18082 | 16476 | 23 lower; neck drawn longer |
| D7 | box, west along y 17971 to x 18084, north to y 17776, east to x 18322, north to y 17538, west | | | drawn to x 17920; it goes on to about x 17850 and into the top of D7's protection, which is not traced | |

The loop's height differs (the top run is 476-522 px above the bottom run), so the
resistors are not all the same length.

Evidence (images in `cache/scratch/dpad/`):

- **It is diffusion, not poly.** In the open its middle is green in `acid1b`
  (115/154/90 at 17885,6541) where open poly beside it (the D0 input line at 17795,6586) is
  red-brown (136/106/74); in both chip-2 shots it is brighter and pinker than field where
  poly is darker and orange (`metal` 182/130/84 against 162/112/55, `acid` 190/150/96
  against 166/124/66). Under the band its colour is the node diffusion's tan
  (174/149/119 against 182/165/120 for the node under its metal column), not the salmon of
  the frame's outer poly strip beside it (209/147/102). The outline is unbroken where it
  passes under the band's edges [s_d0_b 1.8x, s_d0_sw 4x in three shots, s_foot_b 3x all
  seven].
- **Position.** Both edge lines of every leg were found in `acid1b` at six points per leg
  (`strip_meas.py` in the scratch folder); the centres agree within 2 px along a leg.
  Overlays of all eight at 0.93x [ov_01, ov_23, ov_45, ov_67].
- **It crosses no poly and touches nothing else.** The nearest poly is the foot of the
  frame's U, 12-19 px of field north of the bottom run in every copy [s_foot_b]; the
  rest of the strip lies east of x 18069, 74 px or more from the frame's outer strip.
  No transistor appears in the extraction (3701 before and after), and the only nets
  that changed are the seven protection nodes, now `d0`..`d6`.
- **The pad end.** The box is tan in `acid1b` with one pitted contact, and a ring in both
  metal shots, in all eight cells [s_box_b, s_box_m]. The pad's tab runs on over it: the
  8 px dark line at x 18356-18364 is the box's edge printing through, with bright metal
  on both sides in both metal shots (profiles in D1 and D4). The pad's outline was
  measured with a metal test along six columns and five rows in every copy and both metal
  shots; the bond ball hides the middle [ovp_04].
- **The node end** (the one inferred join). Along the east edge of the node's metal column
  there is a dark line 5-8 px wide between the neck (tan, under the metal) and the strip
  (green, in the open) in every copy. Read as the metal-edge artefact (guide trap 2), not
  a break, because: the strip's lower edge line runs straight on as the neck's bottom
  edge in all seven copies; in D2 and D6, where the strip arrives 44 and 23 px lower, the
  neck is longer by exactly as much; 5-8 px is too narrow for two diffusion edges with
  field between them; and the same line runs on along the whole metal edge above and
  below the strip [s_neck_b 4x acid1b, s_neck_ma 6x metal and acid]. Drawn firm.

## Run 2 (2026-12-26): R11, R100's eight VSS pieces, R93

Re-reads; no connection changed. Images: `cache/scratch/dpad/r11_*.png`, `r93_*.png` (not committed).

### R11: the contacts that one metal covers and another grazes

`.venv/bin/python tools/padjoin.py --file dpad` lists 128 contacts: sixteen cases in `dpad_cell`, eight copies each. All are a
row's contact strip with the bar or band that joins the row to its neighbour, or a strap's pad. Read at D0 in both metal shots
(D1 where noted), with `tools/tl5_tracks.py v` down each bar between the rows (the test is made for thin metal: over a poly or a
diffusion edge a wide metal fails it for 8-10 px, and where a metal lies on a poly for longer; read with the view).

| Contact (D0) | The metal that grazes it | Reading | Evidence |
|---|---|---|---|
| (18364,6758) row A; (18428,7056) row E | the VCC band | one metal: the row of contacts runs on across the band's east edge, one contact at x ~18208 straddles it | both metal shots at 2.9x (`r11_west.png`); `tools/textmap.py 18150 6715 18320 7015 4`: rows 6755-6763 bright (C-E) at x 18202-18214 in both chips, where row B's rows show edge, bare ground, edge (`648AA85`) at x 18202-18226 |
| (18621,6828) row B | the neck from the bond pad, x 18850-19025 | one metal | 1.5x both chips (`r11_east.png`); `tl5_tracks.py v 18940 6690 6812`: bars at 6730-6740 (the diffusion's top edge) and 6780-6787 (g1) only |
| (18621,6828) row B; (18621,6978) row D | the bar x 18225-18285 | one metal B - bar - D; 20 px of bare ground to the band (x 18205-18225); row C's west end apart (ground at x 18294-18310) | `r11_west.png`; `tl5_tracks.py v 18255 6795 7010`: between y 6850 and 6955 only the 8 px bars at g2's and g3's edges; control `v 18214 ...`: no metal |
| (18621,6978) row D; (18621,7128) row F | the bar x 18970-19025 | one metal D - bar - F; row E's east end apart (x 18949-18966) | `r11_east.png`, D1 at 2.9x (`r11_d1_rj.png`); at D0 chip 2 fails y 7092-7111 on a blemish, at D1 (`v 18997 8730 8847`) it does not |
| (18621,7128) row F; (18848,7288) H' | the bar x 18745-18787 | one metal F - bar - H' | `r11_east.png`; `v 18766 7140 7276`: bars of 10 px or less |
| (18915,7210) G'; (18882,7360) I' | the bar x 18978-19030 | one metal G' - bar - I'; F and G' apart (gr1's poly lies open in the 35 px between them for the whole width) | D1 at 2.9x in both chips (`r11_d1_rj.png`; chip 2's D0 has a blot there), D0 in chip 1 at 1.5x |
| (18444,7200) G; (18286,7512) K | the bar x 18225-18250 | one metal | 2.1x both chips (`r11_pre.png`); `v 18237 7212 7500`: bars of 9 px or less (chip 1 dim at 7460-7481: the metal lies on `out_n`'s poly) |
| (18431,7276) H; (18368,7424) J | the bar x 18270-18300 | one metal; an L of bare ground between it and the G-K bar (x 18247-18274) | `r11_pre.png` |
| (17860,6797) g1's pad | the pull-up strap | the strap leaves the pad's south side: 5 px between the ring and the strap's body in the two-chip test, and in the clean shot one pink strip from the pad on south | 3.4x in three shots (`r11_strap_top.png`); `v 17871 6775 7545` |
| (17860,7040), (17860,7080) the pull-up pad | the strap | the strap enters from the north and leaves south; two holes in the clean shot | `r11_strap_top.png` |
| (17857,7514) the lower pad | the strap | the strap ends on the pad, contact at (17856,7516) | 2.9x in three shots (`r11_strap_bot.png`) |

Seen with them: the pull-down strap is as drawn (pad (17820,6936), contact (17821,7335)); the pull-up strap passes over the
pull-down tab (y 7310-7361) and the poly piece (y 7375-7430) with no ring in either metal shot and no pits in the clean shot.
`tools/tl5_tracks.py`'s clean-shot column calls the tab boxes under the strap green (red under green by 18-20): they are the
boxes' cream under the metal, and the contact (17862,7208) is the one with pits.

### R100: row J's metal runs into I' (drawn)

`tools/amr_supply.py --list vss` gave nine pieces, eight of them this cell's rows H and J (18270-18812 x 7250-7445 + offset),
which had no drawn feed. Review round 1 of 2026-11-17 saw the merge and left it undrawn. Read again: between I' (bright to
y 7388) and J (bright from y 7396) at x 18743-18811 there is one dark line of 6-8 px with metal on both sides, in both metal
shots (4.5x, `r11_merge4.png`; `tools/px.py col 18780 7372 7412 4 metal,metal1`: red 201, 190, **110**, 160, 219 in chip 2 and
219, 124, **66**, 170, 211 in chip 1), in all eight copies (the same column at each copy's offset, step 3). Two metals side by
side would show two edge lines and ground between (the narrowest gap in the cell is 15 px); the line is the right group's
diffusion edge (`D ... :19037,7390`) under the metal, as wide as that edge's bar under the neck (y 6730-6740). Control, the gap
west of it (x 18730): bare ground 155/150/80 down to y 7388, then J's own edge line. The clean shot under J's east stretch is
pink with interference green and has no outline of its own: field. Drawn: `M 18747,7378:18812,7405` in the cell. Now
`--list vss`: one piece.

### R93: the cells' supply pieces at the first and last copies

Views with every trace outlined (`r93_top.png`, `r93_bot.png`, `r93_east.png`): the VCC band runs on north of y 6000 in
`padring`'s metal and at y 19150 ends inside the wide VCC metal along the bottom; the VSS rail's top is at y ~6068 (D0's stub
from the frame's contact arrives there) and the metal runs to y ~18995 (drawn to 18850 here, on in `padring`'s piece); rows C
and I' of D0 and of D7 reach the ring through `padring`'s necks. No piece runs past its rail's end or over bare ground, but for
the band's west margin beside the protections (Not done).

## Ports

The same ports, one per line: `ports.d/dpad.txt` (run 2).

| Name | Layer | Where | Direction | What |
|---|---|---|---|---|
| `d#` | metal | the bond pad 18515-19024 x 6049-6558 + cell offset | pad | pad metal, contact box and series strip drawn; D0-D6: the same net as the protection node and the input line |
| `d_hiz` | metal x 17631-17651 | y 7374-18850; contact 17637,7385 + cell offset in each cell; poly cross-under 17633-17655 x 18128-18304 between contacts 17643,18143 and 17643,18290 | into the cells | driver not found: `follow.py` reports contact candidates along it at y 9290-9573, 11168, 14500, 14798, 16754, 16827, none looked at |
| `d0_out_n` | poly, then metal | cell, west along y 7480-7505 to the contact 17597,7492, metal x 17589-17609 south (drawn to y 7570) | into the cell | `dbus` notes: continues to 17597,8097 |
| `d1_out_n` .. `d7_out_n` | poly | west end of strip 4 at 17800,7466-7492 + cell offset | into the cell | routes differ per pad; D0-D5's are drawn in `trace/dbus.txt` (D1-D5's to end pads at the column's west edge); D6's goes west to a pad (17600,17340) and south by metal, D7's north up the channel (`busc`). In every cell the poly at strip 4's west end is a block about 15 px lower than the cell draws it (geometry only) |
| `d0` (alias `d0_in`) | metal, poly, metal | node column, contact 17835,6585, poly west along y 6573-6597 and south along x 17550-17572, contact 17555,6755, metal x 17548-17566 to `dbus`'s piece at y 8050 | out | joined: `dbus`'s input buffer reads `d0_a = NOT d0` |
| `d1` (alias `d1_in`) | metal | node column to the contact 17836,8402, where `dbus`'s poly starts | out | joined: `d1_a = NOT d1` |
| `d2` .. `d6` (the lines on to the input buffers drawn by `dbus` as `d2_in`..`d6_in`; node contacts (17837,10141), (17838,11727), (17838,13329), (17835,14887), (17838,16519)) | metal | node column, drawn to y 6560 + protection offset; in the composite the contact is near 17825,6665 + offset with poly leaving west | out | the line to `dbus`'s input buffer is not followed: that is what the `_u` aliases stand for |
| `d7` | diffusion | the series strip's end at 17920,17538 | out | goes on into D7's untraced protection |

## Ambiguities

- The protection's comb (poly fingers hanging from the frame's right arm over the node's
  east part): not drawn. Related to AMB-005 (the frame is now known to be tied to VSS).
- The series strip's join to the node's neck is hidden by a 5-8 px dark line along the
  metal column's edge in every copy; drawn firm on the evidence listed under "The pad's
  series strip". If it were a break, the pad would not reach the input at all.
- Pad and node are one net in the netlist; on the chip a diffused resistor (about 60
  squares: some 1,400 px of a 22 px strip) lies between them. The extraction has no
  resistors.
- D7's protection (x 17685-17960, y 17540-18030) is not the same layout: its frame is
  closed along the bottom and no neck leaves south [P_all, last tile]. Not traced.
- Whether the pull-up fingers are enhancement devices cannot be seen (AMB-002).

## Not done

Nothing in the region is known to be undrawn that carries a net. Left, none of it a connection:

- The protection's comb (x 17868-17938, y 6080-6500 + the copy's offset): the node's diffusion between the plate's fingers
  (`padring` run 2, AMB-005); `dpad_prot` draws the clamp, the node and its metal only. Not read again in run 2.
- Geometry left as drawn: the VCC band `M 17900,6000:18200,19150` is drawn with its west edge at x 17900 for its whole height;
  beside D0's protection (y 6300) the metal begins at x ~17943, at the cell's rows (y 6700-7280) at x ~17908 (`tools/px.py row`,
  run 2): no contact lies in the strip between. The frame's top run lies about 8 px higher than drawn. Rows C and I' leave the cell
  66 and 78 px high (y 6877-6943, 7310-7389) where the cell draws 47 and 50; `padring`'s necks draw the rest. Strip 4's west end
  is a block about 15 px lower than the cell draws it.
- R11 was read at one copy, as the item asks (D0; D1 for the right group's east side, where chip 2's D0 has a blot); the straps
  of D1-D7 stand on the first tracer's check at 0.42x, the rows' metal of D1-D6 at 1.05x. The merge of J into I' was profiled in
  all eight copies.

## Review

Round 1 (2026-11-17 15:18 +0000, a fresh agent briefed with `/trace6845`'s reviewer text; told to suspect
the diffusion continuity across the dark gap bars, row F to gr1 to G', each copy's strap and
row metal, the `d_hiz` cross-under ends and D0's exit contacts; checked those at 4-5x in
three shots, the pre-driver, the extra fingers, the straps and contacts in all eight
copies, the joins and the `d_hiz` line). No wrong connection. Findings, each checked by the
tracer in the photos: (1) an undrawn metal branch of `d_hiz` at (17630,17085) going west
and south: confirmed; it is in `dbus`'s claimed region, so it is recorded under Not done
as a lead, not drawn; (2) the VSS rail x 17690-17765 runs on past D7: confirmed, drawn to
y 18850; (3) row J's metal runs on to x ~18812 and merges north into I': confirmed for
the extension (drawn), the merge left undrawn (both are `vss`) [2026-12-26: drawn, run 2]; (4) believed continuities
drawn firm: the notes now say why.

Round 2 (2026-11-17 15:32 +0000, a fresh agent briefed with the skill's text; told to suspect the copies D1-D7
in the clean shot at 3x, the protection copies' placement, the pre-driver in two copies
other than D0, L' and its tie, the cross-under and the rail around y 18100-18350; checked
each copy's pre-driver at 3x with overlay, the metal gaps in all eight copies in both metal
shots, straps and finger stacks, the pd tab, row H's end, the protection copies, the joins
and the follower's candidates on `d_hiz`). One finding, which changes a connection: the
clamp gate (the frame) is tied to VSS by an outer strip and a rail contact in all seven
copies. Confirmed by the tracer at 1.9x and 4.5x (`chk_prot0.png`, `chk_foot.png`): drawn
in the cell; `d#_prot_g` is gone (merged into `vss`, 7 nets fewer). Could not be checked:
whether the two load-gate boxes are buried contacts (accepted from acid1b), D0's metal under
the bond-wire shadow, D7's protection.

Round 3 (2026-11-17 15:41 +0000, a fresh agent; told to suspect the new frame-to-VSS path in each copy, the
load-gate boxes, D0's metal under the bond-wire shadow and the protection's inside). No
wrong connection in the drawn geometry (frame-to-VSS confirmed in all seven copies at
3-4.5x; U' and L' gate boxes read as buried contacts; extraction unchanged). Findings,
checked by the tracer:
- **The pad's series strip is diffusion and runs to the node: confirmed** (`acid1b` 2.1x,
  `review-3/series0.png`: one outlined strip from the pad box 18265-18355 x 6475-6560 north
  along x ~18300-18315, west along y ~6060-6075, south along x ~18065-18085, west along
  y 6530-6548 to the node's neck at x ~17850; colour in the open diffusion-green, not poly).
  The notes had it as a poly ending at the neck and as "not followed". It is the pad-to-node
  path and is **not drawn**: see Not done 1.
- The rail contact in copies D1-D6 sits at about y 5978 (master coordinates), drawn at 6000
  as in D0: it still overlaps; not changed.
- The clamp is a thin-oxide grounded-gate device (the diffusion's top edge shows under the
  top arm at y 6080-6086; no internal edge in the left arm): the `kind=field` annotation
  in the cell is wrong in name only.

Round 3 is the last round the project allows; it had a confirmed finding (the omission
above), so this package is not ready to merge: it waits for the series strip to be drawn
and reviewed.

Second cycle, round 1 (full review, 2026-11-17 16:10 +0000, a fresh agent on claude-fable-5-2, before commit 1741a5d): told to
suspect the strip-to-neck join in every copy, the strip's corners and top run under the VCC
band, the pad metal across the contact box's east edge, D7's strip, and the frame's rail
contacts. It checked those at 2.2-4.6x in acid1b, acid, metal and metal1 with row profiles
in all seven copies (the neck's east side has no diffusion edge; the strip under the band
matches the neck's colour, not the poly's), the corners and legs, the pad metal in all
eight copies, D7's strip (it continues west to a neck at x ~17838-17858 that runs south
into the node), the frame rail contacts in all seven copies, `d_hiz` (follower unbroken;
cross-under symmetric), the VSS rail and VCC band (metal test), D0's input line, the cell
copies by overlay, and the extraction (2143 nets, 3701 transistors, 0 errors; no net joined
only through uncertain items). Two cosmetic offsets, no connection change, left as drawn:
the frame's top run is about 8 px lower in the photo (y 5967-5989 in D0) than drawn
(5975-5995), still overlapping by about 14 px; the VCC band's west edge is at about
x 17925, drawn at 17900, with no contact in the extra 25 px. Not checked: the pre-driver
above 0.76x (covered by the first cycle), D1's input join, D0's pad metal under the
bond-ball shadow, the undrawn comb and D7's protection (in Not done).

Round 1: no findings.

Round 4 (full review of run 2's batch, 2026-12-26 03:42 +0000, a fresh agent on Claude Fable 5.2, at d897999a; pieces: R11's sixteen
contact cases, the merge of row J into I' (R100), the supply pieces at the rails' ends (R93), the new ports file). Told to suspect:
whether the dark line at y ~7392 between I' and J is a gap between two metals, in every copy; the straps at their pads (trap 16) and
where the pull-up strap crosses the pull-down tab and the poly piece (traps 22, 26); a break among the dark lines across the wide bars;
chip 2's blot over D0's right group; a copy that differs from the master; bare ground under the band or the rail at their ends, and a
contact under the band's west margin. It checked, at 4x or more and with `tools/px.py` columns at all eight copies:
- the merge: one dip of 6-8 px (red 50-90) with metal over 200 on both sides in both metal shots at every copy (columns x 18765 and
  18795); the same dip at its control, the diffusion edge under the neck at (18940,6733) (8 px, minimum 71/59); at its gap control, row
  I's column against J at x 18700, two lines 20 px apart with bare ground between; the clean shot under J at (18780,7405) green in all
  eight copies, as field is under the VCC band far from a metal's edge, and pink west of x 18745, where J has an edge of its own;
- the bars, the neck and rows J, C and I': no stretch over 11 px without metal in both chips at any copy (D0's blot read in chip 1
  and at D1); 27 gaps, among them every "apart" of the brief: no bridge in either chip at any copy;
- the straps: each pad with a ring and a hole or pits in the clean shot; the pull-up strap leaves its top pad across one 6 px line;
  over the pull-down tab the clean shot is flat tan without pits, over the poly piece solid salmon, the strap keeps its width and has
  no ring; no arm leaves either flank at any copy;
- the band unbroken from y 5850 to 19350 and into `padring`'s pieces at both ends; the rail from y ~6068 to `padring`'s foot at
  y ~18995; no drawn contact in x 17900-17943 beside a protection; about half the lines of `ports.d/dpad.txt` against the trace.
No finding. Weaker, in its words: the pull-down strap's exit from its top pad at (17815, 6946-6962), where the ring and the pad's poly
edge lie 10 px apart and merge into 16-20 px of dark in chip 2 at D0 and D5 (accepted: the hump between is brighter than ground in
chip 1 at every copy and in chip 2 at D1-D3, and 10 px is too narrow for a gap); one-chip readings at D2's pull-up strap (chip 1 dim
at y 10578-10605) and D5's G-K and H-J bars (chip 2 blemishes), the other chip continuous each time; the straps' crossings at D1-D7 by
text tools only but for one view of D2. Not checked: `tools/unsure.py`, `tools/follow.py`, `tools/opendiff.py`; D7's protection and the
undrawn comb; the ports' places in the photos. Images: `cache/scratch/dpad/review-4/`.

Round 4 (at d897999a): no findings.

## Note (coordinator, from the handoffs of 2026-11-17/18)

`d_hiz`'s contact candidates along it (y 9290-9573, 11168, 14500, 14798, 16754, 16827) are looked at
by `dbus` run 7: none is a contact. The west branch at (17630,17085) is at y 17085, south of
`dbus`'s region, in `busc`'s.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- Left, "`d#_out_n` outside the cells": all eight are driven by inverters of the read bus (D0: `dbus`; D1-D6:
  `cdp4`'s cell `cdp4_ro`; D7: `regs`), `d#_out_n` = NOT `rd_b#`, firm.

## Corrections (coordinator, from the handoffs of `bd2` run 3 and `busc` run 1, 2026-11-27)

- `d_hiz`'s driver ("probably the metal leaving it west at (17630,17085)"): right; it is traced by `busc` run 1, the
  block below the data bus column: `rd_data_e_n` = NOT `rd_data_e`, `rd_data_e_b` = NOT `rd_data_e_n`, `d_hiz` pulled
  up by three pull-ups gated by `rd_data_e_n` and down by two gated by `rd_data_e_b`, so `d_hiz` = NOT `rd_data_e`
  (`rd_data_e` from `bd2` run 3: E high, chip selected, a read, RS high). The output joins the metal at (17641,17084).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "Not traced: ... D7's protection, the input lines of D2-D7"; "D7's strip as far as its untraced protection" (lines 14-24 and "Input protection"): all traced. D7's
  protection is this block's cell `dpad_prot` mirrored top to bottom, in `trace/busc.txt` (run 3, 2026-12-19), with the last 65 px of the strip and the
  line `d7_in`. The comb is the node's diffusion between the plate's fingers, as in the other protection cells (`padring` run 2; AMB-005).
- Geometry, not changed: the output cell's two ground strips (line 46, `M 18300,6885:19150,6932`; line 84, `M 18745,7335:19090,7385`) stop 30 and 90 px short
  of the ring (x 19180) and are 66 and 78 px high there (y 6877-6943, 7310-7389); `padring` joins all sixteen with necks.
