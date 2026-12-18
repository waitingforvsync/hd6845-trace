# tr1: top-right logic rows, part 1 (x 11900-14150, y 3400-4500)

## Status

The whole row `tr1`, `tr2` (x 11900-16400, y 3400-4500) is drawn (run 2, 2026-12-17 17:40 -0600, Matt Godbolt's session, Claude Fable 5.2):
this file's inverter A and gates B, C (6 transistors, `trace/tr1.txt`), `eof`'s four latch cells, VSYNC switch and inverters
(`trace/eof.txt`, runs 88-103), and `ral`'s and `r9c`'s lines south of the lower rail. East of x 14970 and north of y 3900 the
row is empty field up to the test squares (`teststr`'s). Run 2 drew no new transistor: it re-read the row's 26 uncertain
items, all of them load ties, and **18 are now firm** (this file's three ties redrawn at their place; twelve `?P` of
`trace/eof.txt` plain), by a width measure with controls (`tools/tr1_band.py`; "The ties of the row" below). Ten more
equations of the row are firm (16 of 20). Left uncertain: the east gate's tie box in the four cells (8 `?P`, `eof`'s
Ambiguity 308). A, B and C had their Fable review (R31) in round 2.

## Inventory

| Piece | Where | What was seen |
|---|---|---|
| Track field | y 3400-3650 | six horizontal metal tracks, centres y 3420, 3464, 3507, 3550, 3594, 3637. Each is several pieces (metal test in both metal shots, breaks in x): 3420: 12221-13089, 13247-14045; 3464: 11958-12589, 12646-13133, 13168-13346, 13372-13907; 3507: 12431-13392, 13427-14085; 3550: 12083-12654, 12905-13435, 13475-14016; 3594: from west of 11850 to 14244 with dark spots at 12855-12889, 12941-12986, 13479-13513 (contacts or breaks, not looked at); 3637: west of 11850 to 13561, and 14036 on east. Vertical polys drop from the tracks (and from north of y 3400) into the gate row. No end was looked at above 1.65x. |
| Upper rail | y 3747-3785 | metal, believed VSS from structure (pull-down sources contact it, e.g. (12042,3758)). Not traced to a supply. |
| Thin metal | y 3827-3839 | runs through the row from west of x 11850, many pieces; crosses the inverters' output diffusion without a contact at (11975,3833) (clean shot plain tan, no pit). |
| Lower rail | y 3920-3964 | metal, believed VCC from structure (load diffusions contact it, e.g. box 11960-12020 x 3912-3965). Not traced to a supply. |
| Gate row | y 3650-3980, x 11900-14150 | about 16 gates. Three look-alike inverters at x 11940-12065, 12075-12195, 12205-12330 (pitch about 130; the second and third seen only at 1.65x). East of x 12330 a mixed row of multi-input gates and what look like pass gates under the upper rail (pairs of vertical polys with a jog at x 12340-12400, 12830-12890, 13080-13130, 13320-13370, 13560-13620, 13790-13830, 14030-14080): possibly a repeated cell of pitch about 240-480; `tools/findcell.py` was not run. Loads (textured poly, y 3850-3900) at x about 11970, 12100, 12230, 12350, 12700, 12860, 13160, 13320, 13620, 13760, 14120. VCC contact boxes at y 3912-3965, x 11960-12020, 12090-12150, 12220-12280, 12460-12560, 12950-13040, 13120-13160, 13430-13530, 13600-13650, 13900-14000, 14080-14130. |
| Bus | y 3990-4510 | twelve horizontal metals, all already drawn by other blocks and none of them tr1's: centres y 4008 `ra0_cmp`, 4051 `ra1_cmp`, 4095 `ra2_cmp`, 4138 `ra3_cmp`, 4181 `ra4_cmp`, 4246 `ral_stb`, 4289 `rst_cnt`, 4333-4500 `rax_o0`-`rax_o4` (`tools/amr_at.py` at x 12600, all blocks). No tap from the gate row down into this bus was seen at 0.57x; the lower rail lies between them. |

## Logic

Inverter A, x 11940-12065 (drawn; `tr1_w11960 = NOT cdp4_w10808`; firm since run 2: "The ties of the row"):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `cdp4_w10808` | `vss` - `tr1_w11960` | 47/22 | channel (12005,3758): diffusion box 11966-12062 x 3735-3782, source contact (12042,3758) on the upper rail |
| load (depletion) | `tr1_w11960` | `tr1_w11960` - `vcc` | 21/52 | channel (11972,3879): textured poly 11942-12003 x 3853-3905 over the strip x 11962-11983; drain in the box 11960-12020 x 3912-3962, contact (11988,3938) on the lower rail |

Gate B, x 12065-12200 (drawn by hand from `b5.png`, 3x clean / chip-2 stripped / metal; `tr1_w12090 = NOT c4l_l3`; firm since run 2):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `c4l_l3` | `vss` - `tr1_w12090` | 50/22 | channel (12135,3757): box 12092-12195 x 3732-3782, source contact (12165,3755) (ring in the metal shot); `px.py col 12135 3715 3805`: bright y 3740-3775, poly end about 3795 |
| load (depletion) | `tr1_w12090` | `tr1_w12090` - `vcc` | 21/52 | channel (12102,3879): textured poly 12072-12133 x 3853-3905 over the strip x 12092-12113; drain box 12090-12150 x 3912-3962, contact (12117,3937) |

B's extra box: 12168-12195 x 3850-3905, east of the tie lobe and separated from it by a dark edge
at x 12162-12170 (`px.py row 3865 12120 12200 4`: bright x 12172-12192 in both shots, dark
x 12136-12148 at the tie and 12164-12168 at the edge); clean shot shows a dot at (12183,3880).
At 5x (`b_box.png`, clean / chip-2 stripped / metal) it is an L: x 12168-12195 x 3850-3900 plus a
foot west under the tie lobe, x 12140-12195 x 3880-3900. It is flat and featureless in all three
shots (`px.py pt`: clean 162,146,102; chip-2 154,150,91; metal 162,136,84, the same at (12160,3892)),
outlined by a dark edge on every side, which separates it from the tie lobe, the load poly's end and
the drain box (y 3900-3905). The clean-shot dot at (12183,3880) is about 5 px and only in chip 1
(at r=2 it is not darker than the box: 152 against 162); contacts here are about 15 px and show
in every shot (C's at (12305,3756): clean 50), so it is not a contact. Layer unsettled (an isolated
diffusion or a field opening); either way it joins nothing of B, so it is NOT drawn. Open.

Gate C, x 12195-12330 (drawn by hand from `c5.png` 2.5x and `c_east.png` 5x, clean / chip-2 stripped / metal; overlay `c_tr.png`; `tr1_w12220 = NOT rst_lat`; firm since run 2):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `rst_lat` | `vss` - `tr1_w12220` | 50/22 | channel (12265,3757): box 12222-12318 x 3732-3782, source contact (12305,3756) (dark dot, clean shot 5x); `px.py col 12265 3720 3805 5 acid1b,acid`: bright y 3740-3775 in both, poly end about 3795 |
| load (depletion) | `tr1_w12220` | `tr1_w12220` - `vcc` | 21/52 | channel (12232,3879): textured poly 12202-12263 x 3853-3905 over the strip x 12222-12243; drain box 12220-12280 x 3912-3962, contact (12245,3937) |

5x crops of B's and C's buried contacts and ties (`b_bc5.png`, `b_tie5.png`, `c_bc5.png`,
`c_tie5.png`, clean and chip-2 stripped, trace over): the buried contacts' dark rings fill the drawn
boxes 12077-12116 / 12207-12246 x 3672-3705; the ties are dark patches beside the load poly's
north-east corner as in A, nothing sharper than at 3x (run 2, 2026-12-17: those patches are the box's west band; the box is 10 px further east, and the ties are firm: "The ties of the row").

C's diffusion east: at 5x (`c_east.png`) the pull-down box runs on east past the source contact
to x 12340, where a poly x 12340-12365 (orange in the clean shot) crosses it, and turns south along
x 12318-12340 past y 3800. So the next gate east shares C's VSS source contact. Only C's part (to
x 12318) is drawn; the rest is the next gate's and not drawn. It does not change C.
Tie: `px.py row 3865 12255 12315 4`: dark x 12271-12279 (clean) / 12267-12275 (chip-2), same
place relative to the gate as A's and B's.

Bit cell's gates in full: one enhancement pull-down to VSS and one depletion load to VCC whose
gate is tied to the output by a buried-contact box east of the plate (run 2): an inverter.

Wires: the output diffusion runs north from the gate's west side along x 11965-11983 to a
buried contact 11945-11988 x 3672-3705 and a poly x 11950-11972 north to y 3650 (end of
drawing); south along the same strip, crossing two dark lines at y 3800-3812 and the thin metal
without contact, to the load; an arm east along y 3825-3848 to a lobe 12008-12036 x 3825-3878.
Gate profile (`px.py col 12005 3720 3805`): bright channel y 3736-3780 in both shots, poly end
about y 3795, dark field from y 3800.

Rings/boxes in the piece with no drawn item: the two dark lines at y 3800-3812 crossing the
output strip (thin metal or a field edge; not a contact on the strip, not drawn); the bright
poly at x 11960-11975 north of y 3650 and the poly x 12000 north of y 3650 (not followed).
## The ties of the row (run 2, 2026-12-17; re-read, firm but for K5)

Every uncertain item of the row was a load's tie: a buried-contact box that the load's diffusion certainly enters, and a poly
(the plate's tab or wing, a gate's foot) that faces the box's centre across one dark band, in which poly cannot be seen
(`eof`'s Ambiguities 293, 296, 302, 303, 306, 308, 314, 315; this file's three `?P` + `?B`). Runs 89-102 left them
"not decidable in these photos". Since then the guide has trap 42 (a poly beside the end of a diffusion with one dark band
between is a tie until field is seen in the band) and the width test of `cdp1`'s piece `p1` and of AMB-022. Run 2 applied
that test to each kind, with controls of the same build in the same shots.

**The measure.** `tools/tr1_band.py row|col C A B --offsets "..."` cuts from one bright feature to the other and prints the
dark band's width at half depth, per copy and shot, and the median. Compared: (a) the band in question, between the poly
and the box's centre; (b) the same box's outline where no poly can enter (field or the box's own diffusion beyond);
(c) a lone poly edge of the same poly; (d) for K1, a buried contact of the same units where the poly certainly enters
(the output box at the head of each unit: the poly column ends in it and nothing else is there). A poly that ended beside
the box would need at least (b) + (c), with no field between at all. Medians in px, `metal` / `metal1` / `acid` unless said:

| Kind | Copies | (a) band in question | (b) box outline, no poly | (c) lone poly edge | (d) certain entry | (b) + (c) |
|---|---|---|---|---|---|---|
| **K1** plate's tab, the tie box east of the plate: this file's A, B, C; `eof`'s `eof_w14149`, `eof_w14477`, `eof_w14845` | 6 | 12.5 / 14.8 / 11.7 (row 3864, x 14860-14887) | east 11.0 / 9.3 / 11.8 (row 3864, x 14886-14910); south 11.5 / 9.6 / 11.4 (col 14887, y 3864-3892) | 7.5 / 7.5 / 6.9 (row 3892, x 14858-14884) | 11.8 / 14.5 / 11.3 (col 14828, y 3662-3691) | 18.5 / 16.8 / 18.3 |
| **K2** the NOR `eof_w14604`'s plate wing, box west of it | 1 | 11.1 / 11.3 / 10.4 (row 3878, x 14566-14590) | west 11.7 / 12.0 / 7.7 (row 3878, x 14541-14566); north 10.1 / 11.1 / 11.4 (col 14566, y 3853-3877) | 7.6 / 7.3 / 7.4 (col 14630, y 3856-3876) | K1's | 17.7 / 18.4 / 15.1 |
| **K3** the node gate's tab beside the small box under `tl4_w5068`'s metal, four cells (`acid1b` / `acid1`: the metal shots show the metal) | 4 | 8.1 / 8.7 (row 3822, x 14033-14057) | north 9.8 / 9.8 (col 14032, y 3800-3821); south 9.2 / 9.2 (col 14030, y 3824-3842) | 6.0 / 5.3 (row 3822, x 14056-14072) | - | 15.2 / 14.5 |
| **K4** gate A's foot beside the west gate's tie box, four cells | 4 | 11.3 / 10.8 / 10.5 (row 3814, x 13918-13946) | west 10.4 / 13.3 / 11.5 (row 3814, x 13894-13921) | 8.5 / 7.0 / 6.5 (row 3800, x 13948-13972) | - | 18.9 / 20.3 / 18.0 |

Offsets of the copies: K1 `"0,0 -434,0 -564,0 -2603,0 -2733,0 -2863,0"`; K3 `"0,0 -478,0 -955,0 -1432,0"`; K4 `"0,0 -477,0
-955,0 -1432,0"`. The tool prints the range over the copies with each median. For K1 and K3 the copies agree within 1-2 px.
**For K4 they do not in chip 2's stripped shot** ((a) 6.7-12.6 px), and K4's lone-edge cut (row 3800) starts on dim ground
(plateau 74-97), so its widths scatter (3.4-12.1): K4 rests on the two metal shots ((a) 10.5-11.9 and 10.6-11.2; (b) 9.6-10.6
and 13.1-13.9), and the lone poly edge to hold against it is K1's and K2's (7-7.6 px). K3's north control (col 14032) also
starts on dark open ground (59-86); its south control (col 14030, 9.0-9.4 px, from the tan floor) is the clean one. (Review
round 2.)

**(e) A negative control** (review round 2, re-run): a poly and a box that are certainly not joined, at the closest the
row has them: A's, B's and C's gate poly beside the unit's own output box (the output and the input of an inverter).
`tools/tr1_band.py row 3690 11966 12006 --offsets "0,0 130,0 260,0"`: **21.6 / 23.0 / 22.1 px, with three lines** (x 11978,
11985, 11993) and a field shoulder at x 11990. K1's band has two lines in 12.5 / 14.8 / 11.7 px.

**What it shows.**
- **K1**: the band between plate and centre is as wide as the band of a certain poly entry (d) in all three shots, has
  two lines where the not-joined pair (e) has three, and is 9-10 px narrower than (e); it is 4-6 px (chip 2) and 2 px
  (chip 1) narrower than a box outline and a poly edge side by side. **The width and the count of lines carry it; the
  shape of the band does not**: "two minima where the box's field-facing sides have one" (this run's first text) is wrong,
  the tie box's east side has two in chip 2's stripped shot (x 14896, 14902), its south side two in chip 2's metal shot,
  and the output box's field-facing west wall is double and 15 px wide (review round 2). In the views (`k1.png`, 5x, four
  shots) the plate's east edge line stops at the box's south-west corner and the box's west side is the plate's side:
  one outline.
- **K2**: the band is no wider than the box's two rings beyond which its own diffusion lies, where no poly is.
- **K3**: one line of 8 px between the box's tan floor and the tab's salmon under the metal (clean shot), **narrower than
  the box's own outline** where it faces field (9-10 px) and 2-3 px wider than a lone poly edge: the tab's edge lies inside
  the box's outline.
- **K4**: in the two metal shots the band between the centre and the foot is as wide as the box's west outline, which
  faces field, and the foot's end is in line with the box's centre; chip 2's stripped shot scatters and adds nothing.

So the poly lies on the box at K1-K4 and these ties are drawn firm: `trace/tr1.txt` (A, B, C: the tie redrawn where the
box is, `B 12011,3850:12037,3880` and its copies at +130, +260, with the plate's tab; the old `?B` was a 16 px box on the
plate's edge, 10 px west of the box's centre) and twelve lines of `trace/eof.txt` (`?P` to `P`, no coordinate changed:
lines 5946, 6025, 6424, 6445, 6528, 6559, 6623, 6652, 6874, 6909, 7038, 7071). No connection changed
(`tools/sameconn.py`: Review, round 2).

**What it does not show** (as at any buried contact, and as AMB-022 says of its own): poly inside the band; a poly end
that abuts the box's outline with no gap at all and no edge line of its own is not excluded by a width: at K1 the plate's
straight east edge (x 14871.5 below the box) is in line with the box's outer line, which is what such an abutment would
also give (review round 2). The alternative at each place is a load plate tied to nothing.

**K5, not decided**: the east gate's tie box in the four cells, a poly column from the north through the box into the
plate's wing (`eof`'s Ambiguity 308). `tools/cdp1_ring.py 14184 3811 3833 --half 2 --offsets "0,0 -477,0 -955,0 -1432,0"`
gives two lines (y 3819, y 3825) with a grey sliver between (y 3822, G/R 0.80-0.87) north of the centre in all four cells,
the picture of an entry; the band is 10.3 px (`acid1b`) against 8.4 for the box's east frame (row 3834, x 14184-14206). But
south of the centre the clean shot has a greenish strip y 3838-3843 (180/182/120 falling to 98/103/53 on x 14184) before
the wing's band (two lines y 3845 and y 3852-3854, a reddish sliver y 3848, 12.9 px): the strip is the one that lies along
the thin metal's south edge over field and over the lobe alike (`eof`'s Ambiguity 290), and under it neither poly nor field
is shown. The metal shots show the metal there, chip 1's fringed shot its margin line (trap 4) on the north band. Left `?P`.

## Ports

`ports.d/tr1.txt`: six poly ends at y 3650, the inputs and outputs of A, B and C; all six are met by `eof`'s and `cdp4`'s
drawing (Corrections, below). The two rails run on east into `eof`'s pieces at x 12330.

## Ambiguities

- Which rail is which is from structure only (`eof`'s Ambiguity 295).
- The three load ties: firm since run 2 ("The ties of the row", K1). Not seen, as at any buried contact: the poly inside
  the 12 px between the plate and the box's centre.
- The "extra box" east of each tie box (B's: 12170-12195 x 3850-3905): open field enclosed by outlines (round 1 of B and
  C); not drawn.

## Not done

Nothing is undrawn in the row. What is left, all in `trace/eof.txt` (the region's claim holder corrects it as a named fix):

- **The east gate's tie box in the four cells** (centres (14184,3834), (13707,3834), (13229,3834), (12752,3834); two `?P`
  each, `eof`'s Ambiguity 308): a poly column from the north and the load plate's wing from the south, with the box under
  `tl4_w5068`'s thin metal between them. Not decided by run 2: north of the centre the clean shot has two lines with a grey
  sliver (the picture of a poly entering a box, `tools/cdp1_ring.py 14184 3811 3833`), but south of it a greenish strip
  y 3838-3843 lies between the centre and the wing's band, the same strip that runs along the metal's south edge over field
  and diffusion elsewhere, and what it covers is not seen ("The ties of the row", K5). Four equations depend on it
  (`eof_w12693`, `eof_w13170`, `eof_w13647`, `eof_w14125` = NOT of each cell's data node), and the four west gates through
  the name of their gate X. What would settle it: another die, or the simulation (without the tie the east gate has no load).
- `eof_w14604`'s NOR depends on an uncertain item that is not in this row (`tc1_m7056`'s alias with `tc1_o3740`).
- The rails' names are structural (`eof`'s Ambiguity 295); the lower rail is joined to `vcc` and the upper to `vss` by label.

## Review

**Model note: inverter A was traced AND reviewed on claude-opus, not claude-fable-5-2**
(the contributor's Fable allowance is exhausted). The survey was on Fable.

Round 1 (full review of inverter A at commit 3e8c5a7, 2026-11-18 04:33 +0000, a fresh agent on claude-opus).
Checked at 5x in two or three shots with profiles: the load's gate tie box
(12006-12022, 3853-3877) (a heavy-outlined box the load poly reaches: fits a tie to the
output; stays `?`); the output buried contact (11945-11988, 3672-3705); the output strip at
y 3800-3818 (no gate: field-coloured either side, the dark band is the edges of metal
lines); the pull-down's gate poly x 11994-12016 crossing the whole diffusion y 3735-3782;
the VSS contact (12042,3758) and VCC contact (11988,3938) inside their rails; input and
output polys separate past y 3650; extraction 0 errors. Undrawn, no connection change: a
metal line at y about 3828-3842 crossing the piece over the output arm, no ring on it
(added to Not done). Not checked: the rails' names (by structure only), the depletion
implant, the neighbouring diffusion at x 12036-12065, y 3850-3900.

Round 1 (inverter A): no findings.

### Gates B and C (also traced and reviewed on claude-opus)

Round 1 (full review of gates B and C, added after 3e8c5a7; 2026-11-18 08:43 +0000, a fresh agent on
claude-opus). Checked at 5x in two or three shots with profiles: the pull-downs' gate polys
(B x 12124-12146, C x 12251-12278) crossing the whole diffusion and ending about 14 px past
its edge; the source contacts (12165,3755), (12305,3756) on the VSS rail and the drains
(12117,3937), (12245,3937) in their boxes on the VCC rail; both output buried contacts
filling the drawn boxes; output and input polys separated by field at y 3660; no poly
crossing either output strip between pull-down and load (row y 3808); no ring on the thin
metal y 3827-3839 over the arms; C's east end (the diffusion at x 12320-12338 is
diffusion, the next gate's poly starts at x 12341: nothing misattributed); both rails
continuous in both metal shots (dark columns only at edges beneath); extraction 0 errors.
Clarification, no change to the trace: B's "extra box" (12168-12195 x 3850-3900) and its
twin at C are open field enclosed by the neighbouring features, not diffusion and not a
transistor (R-G about 0-5 in the stripped shot against 13-17 for diffusion). Not settled:
the load ties stay `?` (dark across x 12136-12148 at y 3865 in all shots: a buried-contact
ring or two edges). Not drawn, nobody's yet: the thin metal y 3827-3839 across the row;
the next gate's diffusion at x 12318-12338.

Round 1 (gates B and C): no findings.

### Run 2: the ties of the row and the Fable review of A, B, C (R31)

Round 2 (full review of a batch of five pieces at commit eb958352; 2026-12-17, reported 17:52 -0600; a fresh agent on Claude
Fable 5.2; images `cache/scratch/tr1/review-2/`, 25 used). Pieces: (1) inverter A and gates B, C, all of `trace/tr1.txt`, a
full review (R31); (2) K1, the load tie of six units (A, B, C redrawn; `eof_w14149`, `eof_w14477`, `eof_w14845`); (3) K2,
the NOR `eof_w14604`'s tie; (4) K3, the node gate's tie in the four cells; (5) K4, the west gate's tie in the four cells.
Told to suspect: that a width decides a join (the measurements, what each control really is, any place where a poly and a
box that are not joined give the same band, a field stripe at any copy); K3 read in two chip-1 shots only; the redrawn tab,
box and lobe at A, B, C; the output boxes; a contact of the thin metal y 3827-3839 on an arm or lobe; whether each gate
crosses its diffusion; the source and drain contacts; the "extra box"; C's east end.

Checked: every figure of "The ties of the row" re-run with `tools/tr1_band.py` (all reproduce); the certain-entry control
at 4.8x (the poly column's edge lines run on through the output box); the lobe entering each tie box from the north; the
overlay of the boxes, tabs and lobes at A, B, C (lobe x 12013-12030 at y 3843-3847); the six rail contacts (rings and
pits); each gate poly across its whole box; no contact of the thin metal on any arm or lobe (a dark spot at (11983,3833)
is in chip 1's metal shot only, the stripped shots solid); the "extra box" is field (chip 2's stripped shot 151/151/91);
the lines y 3800-3812 are the clean shot's margin bars; C's east end joins `eof`'s drawing with no gate between; the
extraction (6 transistors, 3 inverters; `tools/unsure.py` lists only the four K5 nets in the row).

The reviewer's reading of the ties: K1 firm is supportable, K2 firm, K3 firm (the strongest: one line of 7.8-8.3 px in
all four cells, tan floor west, salmon tab east, pink field beyond), K4 firm on the two metal shots.

Findings, all three in the notes only (no geometry changed after the review), each checked against this run's own
output and confirmed:
1. K1's "two minima = entry, the field-facing sides have one" is wrong: the tie box's east side has two in chip 2's
   stripped shot, its south side two in chip 2's metal shot. Confirmed (this run's own `tr1_band.py` output: `acid` east
   minima x 14896-14897 and x 14902; `metal` south y 3874 and y 3878). Text corrected: the width and the count of lines
   carry K1. Does not change a connection.
2. "The ranges over the copies are 1-2 px" is false for K4 (chip 2's stripped shot 6.7-12.6; the lone-edge cut starts on
   a dark plateau, 3.4-12.1), and K3's north control starts dark. Confirmed; text corrected, K4 said to rest on the two
   metal shots. Does not change a connection.
3. A zero-gap abutment is not excluded at K1 (the plate's straight edge coincides with the box's outer line). Confirmed,
   and it was said in general; now said of K1. Does not change a connection.
The reviewer added a negative control the notes lacked (the gate poly beside the output box at A, B, C: 21.6 / 23.0 /
22.1 px, three lines), re-run here with the same result and added as (e).

Not checked by the reviewer: poly inside any band; K3 in chip 2 (the metal covers it); the overlays of the K3 and K4
copies and the row east of x 12330 above 0.8x.

Cost record (`tools/costs.py` books a response to the next commit under the same git name): this run's tracing before
17:33 -0600 is booked to `eof` (the named fix to `trace/eof.txt` was shipped a second before this file) and its review to
"coordination" (a second run's claim commit, `busb`, same git name, came between the review and its record). All of it was
Claude Fable 5.2; the first gate run failed check 8b on "models seen: none" for that reason alone.

Connections before and after: the run's geometry against main before it, and the notes-only fixes after the review:
`tools/t.sh tr1 sameconn.py 0fb6480f`: `connections identical`; `.venv/bin/python tools/sameconn.py 0fb6480f`:
`connections identical`; `tools/t.sh tr1 sameconn.py eb958352`: `connections identical`; `.venv/bin/python
tools/sameconn.py eb958352`: `connections identical`.

Round 2: no findings that change a connection.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- `cdp4_w10808` and `rst_lat` "from the track field to the north (not followed)" (here and in
  `ports.d/tr1.txt`): followed by `cdp4` run 14: `rst_lat` (gate C's input) is `rst_lat`, `cdp4_w10808`
  (inverter A's input) is `cdp4_w10808`; the two ports at y 3650 are met by geometry. Four undrawn gates
  further east in the row take the same two lines (`cdp4` run 15).

## Corrections (coordinator, from the handoff of `eof` run 69, 2026-11-24)

- Inverter A's input `cdp4_w10808` is driven: `cdp4_w10808` = NOT `eof_w15955` (`eof` piece `u15826`, firm),
  and `eof_w15955` = NOR(`ck_out`, `eof_w16432`), so `tr1_w11960` = NOT `cdp4_w10808` = NOR(`ck_out`,
  `eof_w16432`) (as extracted: marked, through inverter A's own uncertain items).

## Corrections (coordinator, from the handoff of `eof` run 87, 2026-12-02)

- Inventory, "Thin metal | y 3827-3839 | runs through the row from west of x 11850, many pieces": it is one metal
  from the pad (11652,3833) to x 12340 at least (`tools/tl5_tracks.py h 3833 11676 12500`: no stretch over 12 px
  without metal in both chips west of x 12340), and it carries `tl4_w5068` = NOR(`tl4_w4545`, `tl4_w4850`), the NOR
  on the cross-coupled pair of the top-left logic that R7's match sets (`eof` piece `w5068e`, drawn to x 12310, no
  contact over the output boxes of inverters A, B, C). Its east end, over the undrawn gate group x 12318-12500
  (this block's "next gate east"), is not read: `notes/blocks/eof.md`, "Run 87", Ambiguity 287.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- The thin metal y 3827-3839 (`tl4_w5068`) is read to its end: it runs on to an end pad (14950,3831) and its one
  load in the row is the pull-down of the inverter `eof_w14845` at the east end (runs 88, 89); over the cells it has no
  contact (Ambiguity 289 of `eof`, settled by run 103). The "gate group x 12318-12500" and "a repeated cell of pitch
  240-480" are **one latch cell four times, pitch 476-478, x 12300-14208**, all drawn in `trace/eof.txt` (runs 95-102):
  in each cell a node gate N, a west gate A (cross-coupled) and an east gate X = NOT C. Cells 1 and 3 are a master
  and a slave on `cdp4_w10808`, cells 2 and 4 on `rst_lat`; the data of cells 1 and 2 is `tr1_w12090` = NOT `c4l_l3`
  and A of cell 1 (2) is the data of cell 3 (4); gate Y of all four is `rst_c` (run 99). N of cells 3 and 4 feeds the
  VSYNC switch through `eof`'s inverters (run 94). Table and evidence: `notes/blocks/eof.md`, Status and "Run 94"
  to "Run 102".
- Gate B's input the wire `tr1` called w12135 is `c4l_l3` (run 93: drawn north under seven metals to a pad (12130,3244); an alias
  until the refresh). `tr1`'s three outputs are drawn on from its ports (run 101): `tr1_w12220` by the track y 3420
  to both enables of cell 2, `tr1_w12090` by the track y 3550, a poly column x 12646-12665 and the track y 3463 to the
  data of cells 2 and 1, `tr1_w11960` by the track y 3463 to two columns of cell 1.
- Gate C: its source box (`D 12222,3732:12318,3782`) is one diffusion with diff A of cell 1's west gate, and its
  contact `C 12305,3756` is that diffusion's one rail contact (`trace/eof.txt` draws it again as `C 12306,3756`,
  so that its file extracts alone). `tr1`'s two rails meet `eof`'s at x 12330 (run 102).
- Run 91: `vsync_drv_in` does not go to these rows; it comes from the cell beside the die marking (`eof` run 92).
- In the row's region north of the cells, `eof` draws the VSYNC switch (wide transistors T, T2, T3, the NOR of the
  two selects `eof_w14604`) and the two select wires (runs 89-90): in `tr2`'s part of the region.
