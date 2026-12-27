# tr1: top-right logic rows, part 1 (x 11900-14150, y 3400-4500)

## Status

The whole row `tr1`, `tr2` (x 11900-16400, y 3400-4500) is drawn: this file's inverter A and gates B, C (6 transistors,
`trace/tr1.txt`), `eof`'s four latch cells, VSYNC switch and inverters (`trace/eof.txt`, runs 88-103), and `ral`'s and
`r9c`'s lines south of the lower rail. East of x 14970 and north of y 3900 the row is empty field up to the test squares
(`teststr`'s). 16 of the row's 20 equations are firm. Left uncertain: the east gate's tie box in the four cells (8 `?P`,
`eof`'s Ambiguity 308). All of it on Claude Fable 5.2 since run 2 (A, B and C had their Fable review, R31, in round 2).

What has been re-read, each in its own section:

- **The load ties** (run 2, 2026-12-17, Matt Godbolt's session): 18 of the row's 26 uncertain items, fifteen ties of four
  kinds K1-K4, made firm by a width measure with controls (`tools/tr1_band.py`; "The ties of the row").
- **R16** (run 3, 2026-12-26, Tom Seddon's session): the 56 channels `trace/eof.txt` draws here, all as drawn (review round 3).
- **R11 and R102** (run 4, 2026-12-27): `eof`'s five padjoin contacts connected as drawn; 65 outline flags read, twelve
  rectangles redrawn 4-8 px, no connection changed (review round 4).
- **R81** (run 5, 2026-12-27 16:10 +0000, Tom Seddon's session): the fifteen ties re-read at 1 px for ground in the band
  between poly and box. **All fifteen stand as drawn; no geometry changed.** What each kind now rests on ("Run 5"):
  K3 and K4 pass the test R81 asks for, in chip 1's clean shot on the rows that the margin of the thin metal `tl4_w5068`
  protects (K3 row 3822; K4 the foot's south rows, y 3817-3822): ground shows pink beside K3's tab on those rows in all
  four cells, and there is none between box floor and poly. K1 rests on the half-bright sliver in its band being closed
  at its south end by the box's own wall at all six copies, where a certain gap runs out open; chip 1's fringed shot
  supports it at B only (its two-net control passes at A and B alone, and A is undecided). K2 has no passing control at
  its place and stands on its width and on being red over green right across.
  **Not excluded at any of them, as before: a poly that ends flush on the box's outer line** (one line, no gap).
  `tools/tr1_r81.py`, `tools/tr1_r81v.py`; review round 5.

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

## R16: the channels `trace/eof.txt` draws in the row (run 3, 2026-12-26 08:30 +0000)

Re-read item R16 for `eof`, a closed prefix, in this region, under `tr1`'s claim (as `bc2` runs 14-16 and `larr` run 12
did in theirs). `tools/bc2_r16eof.py` counts 56 channels of `trace/eof.txt` here (x 12343-14880, y 3472-3905):
`tools/tla_r16.py 12300 3440 14920 3940 --file eof --channels` numbers them 1-56, west to east. Forty-four are the four
latch cells, eleven each, drawn flat (not `@inst`) 477-478 px apart: cell 1 = channels 1-11, cell 2 = 12-22, cell 3 = 23-33,
cell 4 = 34-41 and 43-45. Twelve lie east of the cells. The pieces were read by `eof` with `tools/px.py` and views, not
with `tools/classmap.py` or `tools/railprof.py`, so this is the re-read of every channel in the chip-2 shots, not of a
doubtful method.

| # | Channel (cell 4, or where it is) | What it is |
|---|---|---|
| k1 | x 13775-13800, y 3708-3780 | west gate: gate X (the slanting column), on diff A / diff B |
| k2 | x 13782-13800, y 3835-3870 | west gate's third pull-down: the column of the node gate's second way out, over the neck's box and the wire |
| k3 | x 13817-13843, y 3708-3780 | west gate: R2, the enable's second column (`rst_lat` in cell 4) |
| k4 | x 13901-13929, y 3852-3905 | west gate's load (plate x 13884-13955) |
| k5 | x 13904-13924, y 3690-3716 | gate Y (`rst_c`), under the thin metal y 3695-3713 |
| k6 | x 13962-13983, y 3734-3780 | node gate: gate A |
| k7 | x 13996-14021, y 3852-3905 | node gate's load (plate x 13979-14062) |
| k8 | x 14034-14053, y 3704-3771 | node gate: the enable (`rst_lat` in cell 4), in series with k9 |
| k9 | x 14079-14098, y 3704-3771 | node gate: gate C |
| k10 | x 14106-14146, y 3783-3802 | east gate's pull-down: gate C's foot row over the south part of the east VSS box |
| k11 | x 14108-14137, y 3853-3905 | east gate's load (plate x 14090-14154, wing to x 14194) |
| 42, 48, 53 | x 14066-14260, 14327-14520, 14632-14824; y 3472-3493 | the wide transistors T3, T2, T (W 193) |
| 47, 46 | x 14295-14314, y 3736-3778; x 14262-14286, y 3854-3905 | the VSYNC switch's west inverter: pull-down, load |
| 50, 49 | x 14424-14443, y 3736-3778; x 14392-14416, y 3854-3905 | its east inverter: pull-down, load |
| 51, 54 | x 14513-14577, y 3678-3896; x 14643-14741, y 3678-3861 | the NOR of T's gate: column A and column B, each with its bar and leg |
| 52 | x 14598-14668, y 3868-3905 | the NOR's load |
| 56, 55 | x 14860-14880, y 3733-3779; x 14823-14851, y 3854-3905 | the row's last inverter (on `tl4_w5068`): pull-down, load |

**Result: all 56 are channels as drawn (traced), the four cells alike within 2 px; no connection changed; one
outline corrected in `trace/eof.txt` from the review** (gate A's channel top in the four cells, commit 87860880, below).

How it was read.

1. `tools/tla_r16.py 12300 3440 14920 3940 --file eof --all --layers metal,metal1,acid,acid1b`: each channel cut once
   along and once across its gate, 233 boundaries. The four cells give the same offset within 2 px at nearly every
   boundary, so the flat copies are placed right. One `<<<`: the open part of gate X in the gap north of the rail classes
   as field in cell 4 (channel 34, y 3723-3732) and as poly in cells 1-3. It is poly in all four: `tools/px.py col 13787
   3716 3740 4 metal,metal1,acid` gives 148-164/123-141/55-61 in chip 2's metal shot and 154-158/85-102/50-52 in chip
   1's, against field beside it (col 13744) at 148-154/140-153/77-79 and 152/141/74; red is over green by only 17-25 in
   chip 2 there (27-34 in the other cells), under the tool's threshold of 30.
2. `tools/tr1_r16.py` (new, `tools/larr_r16.py`'s line finder): 39 further cuts of cell 4, each carried to the four cells,
   and 47 of the gates east of them, in four shots, for what one cut per channel misses: every plate's ends and top and
   bottom, each foot or cap of a gate past its diffusion, each strip in the gaps beside the upper rail, the boxes' sides,
   the wide transistors' boxes and free row ends, the NOR's bars and legs. `--list` prints the cuts with the drawn edges.
3. Every diffusion strip in the two gaps beside the upper rail (y 3713-3742 and y 3790-3822), down its length in chip
   2's two shots, in each cell and at the three inverters: plain from the rail's edge line to the thin metal's with no
   line across (metal shot 150-167/125-135/80-88, stripped shot red over green by 23-33; `tools/tr1_r16.py --strips
   --layers metal,acid`: the columns x 13762, 13866, 14005, 14126, 13944, 13806, 14012, 14066 of cell 4 and their
   copies, and x 14276, 14405, 14841, 14275, 14404, 14840).
4. `tools/wl_open.py 12300 3440 14920 3940`: 23 groups, every one a sliver 3-10 px wide along an edge (the ground beside
   a poly's or a plate's dark edge reads red over green for 6-10 px in chip 2's stripped shot and then runs on as field
   with no further line: `tools/px.py row 3893 13668 13704 3`, `row 3600 14636 14690 3`). Nothing of a feature's size.
5. Views in chip 2's two shots with every trace outlined (`TRACE=eof,tr1,cdp4 tools/t.sh tr1 view.py ...`): cell 4 whole
   (2.6x), its two halves closer, the four cells side by side in the stripped shot, the two inverters, the NOR with
   the last inverter (2.6x), the three wide transistors (1.6x).

What the offsets of 5 px and more are (the same in all four cells unless said; none is a shape to redraw):

- **The band's south edge under the upper rail** (k1, k3, k6: +4 to +8 at y 3780; the west VSS box and diff B the same):
  the diffusion's edge line is centred at y 3786 in all four shots, and the clean shot is tan to y 3780 and pink from
  y 3790 (`tools/px.py col 13948 3772 3800 2`): drawn to the inside of the line.
- **Gate A's channel top** (k6: +4 to +7 at y 3734 in three shots) was NOT such a case, and this list left it out until
  review round 3: the rectangle of the west VSS box (top y 3734; its own top line is at y 3726-3732 on the column
  x 13948) ran on east under gate A, where the active edge is a line centred y 3738-3739 in the clean shot in all four
  cells (`tools/px.py col 13972 3722 3748 2 acid1b`, and x 13495, 13017, 12540: dark at y 3738, channel-bright from
  y 3742). Corrected 2026-12-26 (commit 87860880): each rectangle is split at the gate's west edge and the part under
  the gate begins at y 3738, as the band's rectangle does; the channel extracts 42 long, not 46.
- **The plates' south ends** (k4, k7, k11, channels 46, 49, 52, 55: +6 to +9 at y 3905 in chip 2's shots, 0 in the clean
  shot): the plate's own edge and the lower rail's edge line (y 3912-3915) are one dark band there; the poly is orange
  to y 3904-3905 in both chip-2 shots (`tools/px.py col 14099 3894 3920 2`, `col 14252 ...`). As drawn.
- **The plates' tops at their east wings** (-5 to -9 at y 3852-3854 on the columns x 13944, 14146, 14297, 14426, 14860):
  the lobe's south edge 6 px north of the plate merges with the plate's edge; over the strip the line is at -1 to -3.
- **R2 and gate X in the gap** (east edge +6 to +9 at y 3727): the columns slant east going south; the trace draws the
  slant as two rectangles. R2's east edge line is at x 13842, 13846, 13848 on the rows y 3721, 3726, 3731.
- **Gate Y's diffusion** (top -5 to -9 in the stripped shots, +2 to +5 in the metal shots): it lies under the thin
  metal y 3695-3713; the lines found are the metal's edge and its margin's (guide, trap 4). Not open ground; not re-read.
- **k2's north end** (-4 to -6 at y 3835): the wire's top edge line is at y 3829-3830 in four shots; drawn 2-3 px short
  of the line's inside.

Three things to say, none redrawn:

- **The third pull-down (k2) is the one channel of the cell whose diffusion lies wholly in the open.** West of the column
  the neck's box (x 13756-13782, y 3846-3870) reads between the controls in chip 2's stripped shot: red minus green on
  `tools/px.py row 3858 13738 13834 4` is 36, 13, 3 across the box (47, 31, 19 in chip 2's metal shot, 49, 41, 23 in
  chip 1's), against 54, 33, 20 and 68, 39, 11 across two diffusion strips of the same width (`row 3808 13850 13882 3`,
  `row 3808 13746 13778 3`) and 14, 6, -4 across a field strip of the same width between two plates (`row 3885 14060
  14094 3`): every narrow strip is redder on its west flank (trap 38). What makes it a diffusion is its outline: a dark
  line on its west side (x 13750-13754), on its south side (y 3873-3874, four shots, four cells) and on the pocket's
  east side (x 13822-13826), with field outside each, and the two edge lines that cross the column (y 3829-3830 and
  y 3871-3872 on the column's own centre line, four shots, four cells). The column is poly (blue 49-71 in chip 2).
- **Strips drawn to the centres of their edge lines**, not to the inside: the east gate's load strip in the four cells
  (x 14108-14137 in cell 4; lines at x 14108-14109 and x 14138 in both metal shots, so the channel extracts 29 wide
  where the inside is about 24), the NOR's load strip (x 14598-14668; lines x 14598 and x 14667-14668) and the west edge
  of the last inverter's (x 14823). The guide's rule (section 3) is for a gate row's length; these are widths of loads,
  within about 3 px a side, and the simulation takes loads as a class.
- In chip 2's stripped shot the visible 6 px of k10's gate row south of the rail (y 3798-3804) is dark in cells 1, 3
  and 4 and orange in cell 2 (the etch line beside the rail); chip 2's metal shot has it orange in all four.

Not checked in this run: the channels under the upper rail are not open ground and their lengths were read only by the
cuts (the clean shot and the metal shots' lines); the lobes and tie boxes under `tl4_w5068`'s thin metal, the contact
boxes under the lower rail and the pads were not re-read; cells 1-3 were read by the cuts and one mosaic, not in close
views.

## Run 4 (2026-12-27 15:20 +0000): R11 and R102 for what `trace/eof.txt` draws in the row

Two re-read items, both for `trace/eof.txt` (a closed prefix, so read under this one). Cell 4 is the easternmost latch
cell (x 13820-14200); cells 3, 2, 1 are the same build 478, 955 and 1,432 px west, and coordinates below are cell 4's
unless said. `tools/padjoin.py --file tr1` lists nothing.

### Piece A, R11: the five contacts `tools/padjoin.py --file eof` lists in the row. All connected as drawn

**A1. The pad on the node gate's load plate, four cells**: `C 14042,3877`, `13565,3877`, `13087,3877`, `12610,3877`, each
with a pad metal (x -12 to +10 of the hole, y 3868-3888) and the thin metal y 3876-3890 that arrives from the west and is
drawn to the hole (`M 13841,3883 x14042 w=14` and its copies). The question (trap 16): is that metal on the pad?

- The other three sides (`tools/bc2_r11.py 14042,3877 13565,3877 13087,3877 12610,3877 --clean`): no metal north or east
  within 60 px in either chip; south only the lower rail, 37-43 px off, with 4-7 px of open green between the pad's
  margin and the rail's in the clean shot. So the pad has no other line.
- West, on the metal's own rows (`tools/px.py row 3886 14006 14040 2 metal,metal1,acid1b`, and the same 477, 955 and
  1,432 px west): the body is bright to 26 px west of the hole; then a dark bar 5-8 px wide (22-16 px west of the hole);
  then 4-6 px of metal's colour (chip 2: 174-208 / 136-180 / 73-112 in cells 4, 3, 2 and 157-170 / 125-137 / 81-99 in
  cell 1, where the open plate beside the track is 106-155 / 58-89 / 33-59); then the ring. **Chip 2 alone carries this**
  (clearly in cells 4, 3, 2; marginally in cell 1): chip 1's metal shot has that stretch at 151-176 / 109-134 / 59-75 in
  cells 4, 3, 1 and 121-134 / 84-91 in cell 2, no brighter than its own open plate (122-159 / 73-118; corrected from
  review round 4, which read it at 1 px).
- The bar is an edge underneath, not a gap: it is the east edge of the load strip under the plate. The clean shot has
  it as one dark line down the plate's whole height, also above and below the metal's rows (`tools/px.py col 14024 3862
  3898 2`: 68-93 / 57-91 / 46-69 on every row), and both metal shots have it dark there too. On the bar's own column
  the track's rows are brighter than the same column beyond the track, by as much as at the strip's west edge, which
  the metal certainly crosses with its body bright on both sides (`tools/tr1_r11.py bar 3885 14042,13565,13087,12610`):

  | Cell | bar: body / beyond the track (chip 2) | control (chip 2) | bar (chip 1) | control (chip 1) | bar's width, chip 2 / chip 1; control's |
  |---|---|---|---|---|---|
  | 4 | 106 / 35, 45 | 91 / 62, 52 | 64 / 38, 32 | 67 / 48, 38 | 5 / 11; 8 / 10 |
  | 3 | 83 / 34, 40 | 74 / 49, 46 | 71 / 32, 31 | 65 / 46, 30 | 7 / 8; 6 / 7 |
  | 2 | 89 / 43, 49 | 66 / 40, 38 | 53 / 34, 26 | 58 / 38, 33 | 8 / 8; 10 / 10 |
  | 1 | 71 / 33, 41 | 72 / 49, 41 | 68 / 36, 26 | 44 / 41, 23 | 7 / 7; 7 / 9 |

  The bar is as wide as the control (one line), where two metal ends with ground between would need two edge lines.
  What this does not exclude by itself: blur from the bright metal on both sides raises a 5-8 px bar's middle whether
  metal crosses it or not; the width, and the metal's colour on the pad's side of the bar, carry the reading.
- `tools/t.sh tr1 follow.py 14000 3884 E` (and from 13523, 13047, 12570) ends on the pad, 4 px east of the hole, with no
  metal for 24 px beyond.
- Views: `r4_pad4b.png` (cell 4 at 4x, both metal shots and the clean shot), `r4_mos_m.png`, `r4_mos_m1.png` (the four
  cells side by side at 4x in each metal shot): the line, the bar, a small bright piece at the ring's south-west, the
  ring and its bright centre, the same in all four.
- The clean shot does not help on the west side: plate, track and pad all lie within the margins of the thin metals and
  the lower rail, so it is protected throughout (trap 2), bar or no bar.

**A2. The VSS contact (14515,3765)** of the NOR east of the cells, on the upper rail. The rail is drawn in two items
that meet there (`M 14240,3766 x14510 w=48` from the west, `M 14506,3766 x14840 w=48` to the east), which is why the tool
lists it. One rail through the contact: on the row through the hole the ring is the same on both sides, 12 px between
bright metal west (x 14492-14506) and east (x 14526-14538) of the centre in both chips, with the rail's body bright
beyond each (`tools/px.py row 3765 14478 14552 2 metal,metal1,acid1b`); along the rail's north part no stretch is
without metal in both chips for more than 17 px (`tools/t.sh tr1 tl5_tracks.py h 3752 14380 14600`: 12 px at this
contact's ring, 17 px at the next contact's, (14466,3757)); `tools/t.sh tr1 follow.py 14488 3760 E` and `14545 3766 W`
run through it to their limits. The 95 px without metal on the row y 3780 is the south edge of the diffusion under
the rail, lengthwise under the cut. View `r4_vss.png` (4x, three shots). The contact is drawn 18 x 26; its ring is
about 26 x 40 (review round 4); not redrawn (it lies on the same box and rail either way).

### Piece B, R102: the outlines of `trace/eof.txt`'s rectangles in x 12300-14920, y 3440-3940

`tools/bc1_r16.py 12300 3440 14920 3940 --file eof` flags 763 lines of output; `tools/bc4_r102.py FLAGS --all` keeps 65
strong flags: 56 `LOOK`, 9 `other`. Each was cut again clear of its neighbours, at all four cells where the shape is
the cell's (`tools/tr1_r102.py row|col LO HI C P0 P1 ...`: `tools/bc3_lines.py`'s cut at each cell, printed in cell 4's
coordinates), with `tools/wl_edges.py` or `tools/px.py` for the colour between the lines. A rectangle is redrawn where
its edge lay 4 px or more from where the line and the colour put it; run 3's convention stands for the rest (drawn to
the inside of a line 6-8 px wide: +4 to +8 from the drawn edge to the line's centre).

**Redrawn (commits 9d7a78e2 and, from review round 4, 9428b534, both "Fix eof: ..."; twelve rectangles, geometry only):**

| Shape | Was | Now | Evidence |
|---|---|---|---|
| The node gate's strip in the open between the upper rail and the thin metal, cells 4, 3, 2, 1 (`D 13996,3796:14014,3820` and copies) | east edge x 14014, 13536, 13059, 12582 | 14020, 13542, 13065, 12588 | `tools/tr1_r102.py row 13984 14034 3799 13978 14044 3803 13978 14044 3806 13978 14044`: lines at x 13992-13994 and x 14024-14027 in four shots at four cells; chip 2's metal shot plain (166-175 / 135-143 / 80-88) to 6 px west of the east line (`tools/px.py row 3804 14008 14030 2 metal`, and at the copies). The strip is as wide as the load strip it runs into (x 13996-14021) |
| The west end of the west gate's band under the upper rail (diff A), cells 4, 3, 2 (`D 13734,3738:13876,3780` and copies) | west edge x 13734, 13257, 12779 | 13729, 13252, 12774 | `tools/px.py row 3774 13690 13738 2 acid1b` (and 477, 955 px west): tan from x 13730 (13253, 12775). West of it a dark band x 13714-13727, which is not one line: the next cell's tie column (salmon x 13700-13712, `P 13698,3710:13716,3820`, over field) has its east edge there, with a sliver and this diffusion's outline (review round 4); pink field lies west of the column. The band's end stays 13 px from that column. Cell 1's band is one diffusion with `tr1`'s gate C's source box and has no west end there |
| The head of the pad (12650,3550) on the column x 12646-12665 (`P 12634,3532:12669,3567`) | west edge x 12634 | 12642 | `tools/bc3_lines.py row 12612 12690 3535 12605 12695 3564 12605 12695 3550 12605 12695`: its line is at x 12641-12643 in three shots; the line at x 12622-12624 is the east edge of the next column (x 12603-12621), 19 px away with open field between (view `r4_g17.png`, 4x) |
| The contact box under the lower rail, cells 4, 3, 2, 1 (`D 13907,3913:14021,3958` and copies); from review round 4 | west edge x 13907, 13429, 12952, 12475 | 13903, 13425, 12948, 12470 | `tools/px.py row 3936 13892 13910 2 acid1b` (and at the copies): the line centred x 13898 (13420, 12943, 12465), tan from x 13903-13904 (13426, 12949, 12470-12472). The run had left it as within 3 px; the reviewer measured the same offset as at the band ends above, so it is redrawn like them |

`.venv/bin/python tools/netlist.py`: 2580 nets, 5421 transistors, 0 errors, 0 warnings, as before; no poly crosses any
of the added area and no diffusion lies under the removed poly.

**Read and left as drawn** (the other 51 flags, 43 `LOOK` and 8 `other`; the number of flags, the lines of `trace/eof.txt`, what the line is):

| Flags | Shape and edge | Reading |
|---|---|---|
| 4 | gate A's south column, east edge (6668, 6700, 7016, 7181: no line) | the cut y 3820 lies on the foot's south edge line. Rows y 3832-3848: lines x 13929-13935 and x 13958-13962 at four cells, poly drawn x 13937-13954 inside them |
| 4 | the tab into the node gate's tie box, south edge (6674, 6706, 7022, 7187: no line) | inside the box's band; it has no outline of its own (the tie is run 2's reading) |
| 4 | the east gate's drain south of the rail, east edge (6722, 6727, 7032: no line) | the lobe to the tie box leaves east there and its south edge lies along the cut; on the row y 3847 the line is at x 14140-14141 in both metal shots, drawn 14138 |
| 3 | the band under the rail, south edge at diff A (6756, 6785, 7043: no line) | the cut lies on the east edge of diff A's neck, which leaves south there. The edge line is at y 3780-3781 west of the neck and y 3786-3789 at diff B (`tools/tr1_r102.py col 3760 3805 13745 3750 3810 13812 3750 3810`): run 3's reading |
| 4 | the node's and diff A's necks south of the rail, on the row y 3788 (6765, 7052, 7215; 7067) | that row is in the band's south edge line, where the diffusion is still as wide as under the rail. Rows y 3800, 3812: lines x 13855-13856 and x 13878-13881 (node, drawn 13858-13874), x 13752-13754 and x 13771-13774 (neck, drawn 13757-13768) at four cells |
| 1 | the node's arm under `tl4_w5068`'s thin metal, south edge (6766) | the lines y 3821-3822 and y 3845-3848 are the metal's (bright y 3828-3840 on `tools/px.py col 13888 3812 3856 2`); the clean shot is tan y 3826-3838 |
| 2 | gate X under the rail, west edge (6774, 7061) | rows y 3770-3788: lines x 13776-13782 and x 13804-13806, drawn 13782-13800; the line x 13771 on the row y 3761 is the edge of the column's upper piece, which slants |
| 1 | gate Y's foot (6793, cell 3) | line y 3730-3731 on three columns at four cells, drawn 3729 |
| 7 | the third pull-down's neck box and pocket, east edge (6822, 6823, 6830, 7069, 7070, 7232, 7233: no line) | the cuts y 3848-3852 lie along the wire's south edge; rows y 3858, 3864: line x 13821-13825 at four cells, drawn 13820 |
| 1 | the east gate's plate wing, north edge (6854) | the tie box's south band: Ambiguity 308's place, not a new reading |
| 1 + 3 `other` | the contact boxes under the lower rail, south edge (6881; 6855, 7081, 7243) | the clean shot has a line at y 3965 under the boxes and none between them (`tools/tr1_r102.py col 3900 3985 14050 3895 3990 13940 3895 3990 --raw --cells 4`: at x 14050 pink from y 3911 to y 3972); the metal shots' line y 3966-3968 is that and the rail's edge together. Drawn 3958, 3 px inside the line's north side |
| 1 | the VSS arm's neck, west edge (7050, cell 2) | rows y 3726, 3733: lines x 13934-13935 and x 13953-13956, drawn 13938-13950; the row y 3719 is in the node's south edge |
| 1 | the west pad, north edge (7193, cell 1) | the line y 3853-3854, at all four cells: the one line between the wire and the pad that run 3's review could not decide (Not done) |
| 2 | the node's arm, west end under the thin metal (7216, 7217: no line) | the wire joins it from the west there; no edge to see |
| 7 | east of the cells: a pad's north edge under its metal (6137); two tabs inside tie boxes (6171 x3, 6569); two necks (6559, 6580) | the pad's rounded outline in chip 2's stripped shot fits the drawn square (`r4_e1.png`; the line y 3558-3560 is the row north of it); the necks: lines x 14265-14266 / 14285-14286 and x 14395-14397 / 14414-14416 on the rows y 3722-3730, drawn 14268-14282 and 14397-14411 (the flagged rows lie in the box floor's and the band's edge lines) |
| 5 `other` | B's bar north edge (6165), gate A's foot east edge (6667), cell 3's west pad south edge (6712), the node under the rail on south, east edge (7009, 7174) | each line is another drawn shape's (a diffusion's edge, the foot's own column, the thin metal's south edge line, `rst_lat`'s column: on the row y 3784 the clean shot is tan to x 14018 and has two lines, x 14027 and x 14033-14036) |

Not looked at in this piece: anything the flag tool does not cut (edges inside a union of shapes, paths, `?` items, the
metals), and cells 3-1 in views (their cuts only).

## Run 5 (2026-12-27 16:10 +0000): R81 for the fifteen ties of the row

Re-read item R81: run 2 made the row's fifteen load ties (18 items; kinds K1-K4 of "The ties of the row") firm because the
dark band between poly and box is too narrow for a poly end, ground and a box edge. Trap 46: a width can refuse a join, not
make one; what makes one is ground's own colour, or its absence, at 1 px in a shot that shows it, beside a certain two-net
junction of the same unit. This run read each band that way. **No geometry changed**; the fifteen ties stand as drawn.

Tools (text, 1 px): `tools/tr1_r81.py row|col C A B --offsets ... --tags ... [--layers L] [--band A B] [--align] [--short]`
prints red minus green and green per pixel of a cut at each copy, and for a band its lines (minima of brightness) and the
sliver between them; `tools/tcw_fringe.py` prints R/G/B per pixel; `tools/tr1_r81v.py` is a grid view (copies across, shots
down, pixels repeated). Offsets: K1 `"0,0 -434,0 -564,0 -2603,0 -2733,0 -2863,0"` (tags `w14845 w14477 w14149 C B A`, master
`eof_w14845`'s unit); K3 `"0,0 -478,0 -955,0 -1432,0"`, K4 `"0,0 -477,0 -955,0 -1432,0"` (cells 4, 3, 2, 1).

**Two things about the shots, found first** (they decide how the test can be read here):

- **In chip 1's fringed shot (`acid1`) red lies 1-2 px west of green along rows** of this row (`--align` finds lags of
  +0.25 to +2.0 px on row cuts, 0 on column cuts). So the west flank of every bright sliver reads red and its east flank
  green, whatever the sliver is: a "green stripe" of 3-4 px on a raw row cut is not by itself ground. Row cuts are read
  with `--align`; the green that is left after it is weaker (below).
- **That shot shows ground in its own colour only at the row's west end.** The certain two-net junction of K1's unit,
  control (e) of run 2 (the unit's output box | ground | its gate poly, `tr1_r81.py row 3690 14822 14874 --band 14838 14860
  --align`), reads green over red by 24-25 for 6 px at A and B (46/70/27, 59/84/32), by 12 for 3 px at C, and **neutral or
  red at `eof`'s three units** (least red minus green 0, 0, +15, at green 23-45). Trap 46's limit: where the control fails
  the test says nothing. No certain two-net junction with ground between was found inside the four cells: the poly column
  x 13937-13954 beside the load strip at row 3846 is not one (its west edge line and the strip's east edge line are the
  same line, x 13931; clean shot: one line of 7-8 px, no pink).

### K1: the plate's tab and the tie box east of it (A, B, C; `eof_w14149`, `eof_w14477`, `eof_w14845`)

Cut: `tr1_r81.py row 3864 14850 14912 --band 14866 14883` (plate | band | box centre | east wall | ground).

- **The band is two lines with a half-bright sliver between, in all four shots at all six copies**: lines at x 14870-14872
  and 14877-14880 (7-10 px apart in chip 1's two shots, 5-8 in chip 2's), sliver at x 14873-14875, a third to a half as
  bright as the box's centre (in chip 2's shots the west line is, at `eof_w14845` and A, only a ripple of 1-3 counts on a
  shelf, and the entry (d) looks the same there: review round 5). The certain entry, control (d) (the poly column into the unit's output box from the north,
  `col 14826 3650 3700 --band 3668 3686`), is the same picture: two lines y 3675 and 3681, sliver y 3677-3678.
- **The fringe test.** After `--align` the sliver's least red minus green is -3, -20, -14, -18, +6, -8 (`w14845` ... A; raw
  -2, -27, -20, -28, +6, -14), its tint green/red 0.53, 1.06, 1.01, 1.08, 0.77, 0.97: one mask feature, read from red to
  green. At **B**, where the control passes (ground: green over red by 25 for 6 px, green/red 1.42), the sliver is red
  over green throughout (least +6): not ground. At **A** the control passes too (24 for 6 px), but the sliver is green by
  5-12 whichever lag is used (`--align` fits a lag for each cut, +0.5 px on A's band and +1.75 on its control; one lag for
  the whole unit, fitted in two dimensions by the reviewer, gives 5-12 against the control's 29-31): weaker than ground,
  not clearly unlike it. At C, `eof_w14149` and `eof_w14477` the sliver is greener than the unit's own control, which is
  weak or fails. The entry (d) never reads green (-4 to +4 at its darkest; its sliver green/red 0.75-0.99). **So the
  fringe test supports the tie at B only, is undecided at A, and says nothing at the other four** (corrected from review
  round 5: this run first counted A as support).
- **New: the sliver is a closed pocket, not a gap.** Down the sliver's own column (`col 14874 3846 3900 --layers
  metal1,metal`): green 40-60 on y 3856-3869, then **a line of 16-20 (chip 1) and 13-19 (chip 2) at y 3872-3875**, then the
  plate's edge shoulder over ground, 77-92, from y 3881-3883; at all six copies in both metal shots. That line is the box's
  south wall run on west to the plate: on the box's centre column the wall's minimum is at the same y (`col 14887`: y
  3873-3876, 25-36 and 44-51). Control, a certain gap followed out through its mouth: the ground sliver of (e), from the
  open ground north of the output box down between box and gate poly (`col 14852 3645 3725 --layers metal1`, `col 14853`
  in `metal`): 90-125 in the open, 65-73 at the mouth, 50-55 inside, **falling steadily, no line across**, six copies. A
  strip of ground between plate and box would run out into the ground south of the box in the same way. The north end is
  closed too (11-22 at y 3846-3852), but the arm's edge and the plate's top lie there and it decides nothing.
- The tie box's walls that face ground (`row 3864 14884 14912 --band 14890 14908`, `col 14887 3862 3898 --band 3868 3893`):
  one line each in chip 1's two shots, two lines 4-6 px apart in chip 2's. So in chip 2 the band in question is built like
  the box's own east and south walls (two lines, 6 px), and in chip 1 it has one line more than they do, with the sliver.
  Read alone, chip 1 would also fit a poly edge, 4 px of ground and a single box edge; the closed pocket is what speaks
  against that, and chip 2's band has no room for it.

K1 stands, on the closed pocket (six copies, both metal shots; the reviewer found it in both stripped shots too), with the
fringe test at B and run 2's widths and line count. The fringe test alone would not carry it.

### K2: the NOR `eof_w14604`'s plate wing and the tie box west of it

Cut: `tr1_r81.py row 3878 14540 14600 --tags K2 --band 14570 14590`. One line, minimum x 14576-14578, dark x 14574-14582
(9 px), in all four shots (chip 2's two show it as a double 4 px apart with a sliver no brighter than 54), then the wing's
orange from x 14583. The box's west wall (its own diffusion beyond) has its main line at x 14555-14557, 7-8 px, the north
wall one line y 3862-3867. In `acid1` with `--align` the band is **red over green by 22-36 on every dark sample** (x
14575-14580, green 22-49), with no neutral or green sample. No control passes at this place: the nearest certain
junctions are (e) of `eof_w14477` and `eof_w14845`, 100 px west and 300 px east, where ground between two lines reads
neutral (0 to +2). So ground of that kind would not look like K2's band, but nothing here shows ground in its own colour.
K2 stands on run 2's width (no wider than the box's walls beyond which no poly lies) and on this; not on a passing test.

### K3: the node gate's tab and the small box, four cells

Row 3822 lies 5 px north of `tl4_w5068`'s thin metal (y 3827-3839), inside its protected margin, so **chip 1's clean shot
shows ground in its own colour there** (pink, blue at or above green): `tr1_r81.py row 3822 14022 14074 --layers acid1b
--band 14036 14052`, and the colours with `tools/tcw_fringe.py row 3822 14038 14072 acid1b` (cells 3-1 at x minus 478, 955,
1432). In all four cells: the box's tan floor x 14029-14040 (195/175/137) | **one line**, minimum x 14047, dark x
14043-14050 | the tab's salmon x 14052-14059 (226/144/105) | the tab's east edge line, minimum x 14065 | **pink from x
14068** (187/98/100, 199/110/117, 202/116/126: the control, ground 3 px beyond the same tab's far edge line, passes in all
four). In the band there is no pink: the line's tab-side flank has the tab's own tint (112/54/44, 155/81/61, 196/114/84:
blue 0.7-0.8 of green), its floor-side flank is grey-green in cells 4 and 1 (143/150/127, 116/128/112) and brownish in cells
3 and 2 (153/143/116). The other four shots have one dark band there too (minimum x 14043-14050; chip 2's two
resolve two minima 3-5 px apart with nothing brighter than green 41 between). The fringed shot adds nothing:
its darkest samples (green 25-33) are neutral or green by up to 20, where its ground east of the tab is green by 8-43.

K3 stands: the test R81 asks for, in the shot that shows ground there, with its control passing at each cell.

### K4: gate A's foot and the west gate's tie box, four cells

The foot's row (y 3808-3819) is in the open, where no shot shows ground in its own colour at 1 px (the fringed shot reads
the ground west of the box neutral, +5, and the band dark, green 11-25). `tr1_r81.py row 3814 13896 13956 --band 13924 13942
--layers metal1,metal,acid`: one line between the box's centre (peak x 13921) and the foot, minimum x 13929-13931, dark
x 13926-13935 (9 px) in chip 1's metal shot, the foot's orange from x 13936; chip 2's two shots show it as a double 5 px
apart (4-7) with a sliver no brighter than green 48. The box's west wall, which faces ground, has a core of 7-10 px by the
same cut (green under 50).

**The foot's south rows are protected**: y 3817-3822 lie within 10 px of the thin metal's north edge (y 3826-3827), so chip
1's clean shot shows ground in its own colour there (`tools/tcw_fringe.py row 3819 13924 13942 acid1b`; cells 3-1 at x minus
477, 955, 1432; review round 5 read rows 3817-3822). In all four cells: the floor's fall (160/159/131, 136/139/117;
grey-green or brownish) | **one line**, minimum x 13931-13932 | the foot's salmon by x 13938-13939 (192/104/81, 220/132/99),
7 px from the minimum, with blue under green all the way up that flank (111/45/39, 152/71/58). The control is K3's tab on
the same rows: its ground-side flank has blue over green by 4-15 (x 14066-14068), with pink beyond. No pink between floor
and foot.

Not evidence (corrected from review round 5; this run first leaned on both):

- **Row 3832, under the metal**, where the foot's poly runs on south as the column x 13937-13954 past the box's east
  side. The clean shot has one line there too (minimum x 13930-13931) and pink only beyond the column (from x 13962), but
  the rise from the minimum to full salmon takes 11-12 px (6-8 on the foot's rows, at K3 and on the column's own east
  edge), and rows 3834-3840 have a shoulder of 4 px at x 13934-13938 whose colour in cells 3 and 2 is that of the pink
  flank east of the column (cell 3, row 3838: 166/97/88, 178/104/92 against 158/89/89, 178/107/106). So 2-4 px of ground
  between the box's east wall and the column are not excluded on those rows; the trace draws them apart there (box to
  x 13932, column from x 13937). The tie is the foot's, on y 3808-3819.
- **The box's bright centre ending at y 3819** in the metal shots (`tr1_r81.py col 13920 3798 3830`): that is the thin
  metal's own edge line, as dark over bare ground (column x 13966: dark y 3819-3826 in both metal shots). The clean shot's
  floor is tan to y 3832.

K4 stands: R81's test passes on the foot's protected rows, y 3817-3822, in all four cells; on the foot's other rows it
rests on the one line of 9 px in the metal shots (run 2's width). The reviewer also saw the foot's orange reach the band
at x 13935-13937 in both chip-2 shots, with no cell ending short.

### What this run does not show

Poly inside any band, as before. **A poly that ends flush on the box's outer line, with no gap and no edge line of its
own, is excluded at none of the fifteen**: every band is one line, or the box's own two, and K1's plate edge is in line
with the box's outer line. The alternative at each place is a load plate tied to nothing.
At K2, at C and at `eof`'s three K1 units no shot shows ground at 1 px beside a certain junction (above).
`eof`'s comment at K4's box (`B 13908,3805:13932,3837`: "a plain centre ... to y 3830") describes the clean shot under the
metal; in the metal shots the thin metal's edge line darkens the centre from y 3819. No geometry depends on it.

## Ports

`ports.d/tr1.txt`: six poly ends at y 3650, the inputs and outputs of A, B and C; all six are met by `eof`'s and `cdp4`'s
drawing (Corrections, below). The two rails run on east into `eof`'s pieces at x 12330.

## Ambiguities

- Which rail is which is from structure only (`eof`'s Ambiguity 295).
- The three load ties: firm since run 2 ("The ties of the row", K1), re-read for R81 in run 5 ("Run 5", K1). Not seen,
  as at any buried contact: the poly inside the band between the plate and the box's centre.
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
- From run 3's review, not decided: between the wire of the third pull-down and the west pad (x 13826-13852, y 3848-3856
  in cell 4; drawn as two nets 15 px apart) the photos show one line of 6 px in a metal's margin, and field between the
  two was not shown. Both readings leave the nets apart unless the pad's poly lay on the wire, for which there is no sign.
- R16 (run 3), R11 and R102 (run 4) are done for what `trace/eof.txt` draws in this row. R11's next places for
  `trace/eof.txt` are other prefixes' (`tools/padjoin.py --file eof`): `lc1`-`lc3` three contacts ((5537,7561),
  (4768,9560), (4752,9688)), `cdp2` two ((8726,6176), (8727,6717)), `bc3` one ((8350,17248)), and ten in no tracing
  region's row yet named: (12651,7083), (11633,6928), (11068,6714), (11327,6910), (13173,17863), (12849,17863),
  (11331,17690), (11288,17431), (11244,16389), (15580,5108).
- Read in run 4 and left as drawn, each within about 3 px of where its line puts it: the contact boxes under the lower
  rail (south edge: line y 3965, drawn 3958) and gate A's south column
  (lines x 13931 and x 13959, drawn 13937-13954).
- R81 is done for this row (run 5): the fifteen ties stand as drawn. What it could not do: at K2, and at four of K1's
  six copies (C and `eof`'s three), no shot shows ground in its own colour at 1 px beside a certain two-net junction, so
  K1 rests on the closed sliver at all six copies and on the fringed shot at B alone, K2 on its width.
  A poly ending flush on the box's outer line with no gap is excluded nowhere; another die, or the simulation (each
  alternative is a load plate tied to nothing), would settle it.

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

### Run 3: R16 for the channels `trace/eof.txt` draws in the row

Round 3 (full review of a batch of five re-read pieces at commit 61ed2fad; 2026-12-26, reported 08:50 +0000; a fresh
agent on Claude Fable 5.2; 29 images in `cache/scratch/tr1/review-3/`). One reviewer for the batch, as for the re-reads of
`bc2` runs 14-16 and `larr` run 12: the pieces are the latch cell (four flat copies, eleven channels), the three wide
transistors, the two inverters of the VSYNC switch, the NOR of T's gate and the row's last inverter. Told to suspect:
the neck's box and pocket of the third pull-down (k2), in the open with a colour between the controls; any strip drawn
as diffusion in an open gap beside the upper rail or a thin metal that is field, and any row or column end read as free
that goes on; cells 1-3, read only by cuts and one mosaic; the plates' ends and wings, gate A's foot, k10's row end,
the slant of gate X and R2; the east gate's load strip on its lines' centres; in pieces 2-5 the free ends of the three
gate rows, the NOR's legs and what lies between its bars, the plates' south ends, the west part of the NOR's diffusion.

Checked and found as drawn (5x views, mosaics of the four cells, 2.6x overlays of cells 1-3 with a numeric difference
of each against cell 4 in both chip-2 shots, `tools/px.py` rows and columns, `tools/wl_open.py`, `tools/opendiff.py`,
1x surveys with every trace outlined, the extraction's equations against the notes): k2 in the four cells (the wire
under the thin metal is tan from neck to node with channel-bright poly across it on the row y 3840 of the clean shot,
so the transistor exists whatever the box is; the box and pocket are plain, blue 77-90, with their own west and south
outline and field beyond); the free ends (gate X's foot against k2's cap, gate A's north end, the enable's foot against
gate C's row, k10's east end against the tie column in cells 4 and 1, gate Y's and R2's feet in cell 4); the three
plates and the west pad as separate polys, all ending at y 3904-3906 with field before the rail, k11's wing ending at
x 14195 and y 3871; the bands between the strips in the gaps beside the upper rail as field and the strips as
diffusion in three shots (rows y 3727, 3808, 3814); no copy differing from cell 4; the three gate rows overhanging both
box edges, T2's west end 8 px of non-poly short of T3's pad; the NOR's bars separate with diffusion between (blue 81-88
at y 3802-3814), both legs crossing the diffusion's edge and ending free; the inverters and the last inverter. Nothing
undrawn. Two blemishes noted, not features: a dark spot on chip 2's metal at (12476-12488, 3876-3884) and a dark patch
in chip 2's stripped shot at (13452-13506, 3799-3816).

One finding, geometry only, confirmed and fixed: **gate A's channel top** (k6, all four cells). `D 13912,3734:13994,3780`
carried the west VSS box's top across gate A; under the poly the edge is at y 3738-3741 (clean-shot dip at y 3738 on
`tools/px.py col 13972 3724 3748 1`; +6/+7 in both metal shots on this run's own cut `ng_a_col`). Checked here in the
clean shot at all four cells (x 13972, 13495, 13017, 12540: dark at y 3738, channel-bright from y 3742) and on the box
itself (x 13948: top line y 3726-3732, tan from y 3736). Fixed in `trace/eof.txt`, commit 87860880 (the rectangle split
at the gate's west edge, the part under the gate from y 3738; the channel 42 long for 46). Connections before and
after:

- `tools/t.sh tr1 sameconn.py 61ed2fad`: `connections identical`
- `TRACE=eof tools/t.sh tr1 sameconn.py 61ed2fad`: `connections identical`
- `.venv/bin/python tools/sameconn.py 61ed2fad`: `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings)

Not checked by the reviewer: the channel lengths under the rail and the thin metals, the tie boxes and the `?P` pieces
(`eof`'s Ambiguity 308), the contacts under the rails; cells 1-3 at 4x beyond the two mosaics; `tools/unsure.py` and
`tools/follow.py` were not run. And one place it could not decide: the 6 px line between the wire and the west pad
(x 13826-13852, y 3848-3856) reads as two nets (the wire's south edge and the pad's outline; drawn 15 px apart), but it
lies in a metal's margin and field could not be shown there.

Round 3 (at 61ed2fad): no findings that change a connection.

### Run 4: R11 and R102 for what `trace/eof.txt` draws in the row

Round 4 (full review of a batch of two re-read pieces at commit 8d3a6314; 2026-12-27, reported 15:40 +0000; a fresh
agent on Claude Fable 5.2; 18 images in `cache/scratch/tr1/review-4/`). Pieces: A, R11's five contacts (the plate pad
in the four cells, the VSS contact (14515,3765)); B, R102 (the eight rectangles redrawn in 9d7a78e2 and the table of
flags left as drawn). Told to suspect: the dark bar between the thin metal's body and the pad's ring (a break, or a pad
standing alone or served from another side; cell 2, where chip 1 is dim); the thin metal's west end and a contact on
the way; a break of the rail within 100 px of A2 and whether that contact exists; each of the eight new edges (its own
line or another feature's; a widened diffusion touching a poly or a box; the pad head leaving its contact or column);
among the edges left, the contact boxes under the lower rail and gate A's south column.

Checked and found as drawn (text maps and profiles at 1 px, 4x views and overlays, `tools/bc1_r16.py`,
`tools/sameconn.py 9d7a78e2~1`, 24 cuts for undrawn metal, `tools/opendiff.py`): A1 at four cells (no metal north, east
or south of the pad; the bar coincides with the strip's east edge, is one line, and in chip 2 is no deeper than the
west-edge control; the west pad's hole in all four; protected pink under the metal between pad and plate, no hole or
widening on the way; two dark patches of chip 2 in cell 1, (12418-12432, 3876-3882) and (12476-12488, 3874-3882), are
blemishes, chip 1 bright there); A2 (the contact exists, the rail bright on both sides, every dark column within 100 px
a gate edge or a ring); the eight edges each 4-5 px inside its own line at every copy, connections identical, every
transistor's position and W/L unchanged; the pad head's outline at x 12640-12642 with pink field to x 12636, contact
and column still enclosed; of the table: gate A's south column, the contact boxes' south edge, the east gate's drain,
the necks, the VSS arm's neck. Nothing undrawn.

Three findings, none changing a connection, all confirmed:

1. **The contact boxes under the lower rail, west edge** (`D 13907,3913:14021,3958` and copies): 9-10 px from the line's
   centre, tan from x 13903-13904 at all four cells; the same offset as the band ends this run redrew, and this run
   had left it. Checked here (`tools/px.py row 3936 13892 13910 2 acid1b` at the four cells: tan from x 13903-13904,
   13426, 12949, 12470-12472). Fixed in `trace/eof.txt`, commit 9428b534 (west edges 13903, 13425, 12948, 12470).
   Geometry only.
2. **Wording, piece B**: west of the band's end is not pink field but cell 3's tie column (salmon x 13700-13712), and
   the dark band x 13714-13727 is that column's edge, a sliver and the diffusion's outline together. Checked
   (`tools/px.py row 3774 13690 13732 2 acid1b,metal`). The new edges stand (tan from x 13730, 13253, 12775); the
   table's row and the trace's comment are corrected.
3. **Wording, piece A1**: chip 1's metal shot does not show metal between the bar and the ring (no brighter than its
   open plate, in any cell); chip 2 alone carries the reading, marginally in cell 1. The section is corrected.

Connections before and after the fix of finding 1:

- `tools/t.sh tr1 sameconn.py 8d3a6314`: `connections identical`
- `TRACE=eof tools/t.sh tr1 sameconn.py 8d3a6314`: `connections identical`
- `.venv/bin/python tools/sameconn.py 8d3a6314`: `connections identical` (2580 nets, 5421 transistors, 0 errors, 0 warnings)

Not checked by the reviewer: whether the 5-8 px bar hides a break, directly (the clean shot is protected throughout and
the metal shots are dark on the bar: the reading rests on the bar's width and on chip 2's metal beyond it); the rest
of the left-as-drawn table; cells 3-1 in views beyond two overlays. Its remark that the VSS contact's ring is about
26 x 40 where 18 x 26 is drawn is recorded in piece A2.

Round 4 (at 8d3a6314): no findings that change a connection.

### Run 5: R81 for the fifteen ties of the row

Round 5 (full review of a batch of four re-read pieces at commit 1492bb85; 2026-12-27, reported 16:30 +0000; a fresh agent
on Claude Fable 5.2; images `cache/scratch/tr1/review-5/`, 11 used). Pieces: K1 (six copies), K2, K3 (four cells), K4 (four
cells); no geometry had changed (`git diff af27896c 1492bb85 -- trace/` is empty). Told to suspect: K1's closed pocket (a
line across the sliver, or only the meeting of the plate's edge line, the box's corner and blur; whether the control gap
is a fair one); ground between plate and box in chip 1, where the band has one line more than the box's ground-facing
walls and the raw fringed shot a green sliver at four copies; the colour-plane alignment of `tools/tr1_r81.py`; whether
rows 3822 and 3832 are protected and the pink is ground; a stripe of ground of 1-3 px in a line's poly-side flank; whether
row 3832 says anything about the foot's rows and whether the column is the foot's poly; K2's single copy without a
control; anything that shows a tie is not made.

Checked and found as stated (1 px profiles and views at 4-6x, both metal shots, the stripped shots): **K1's closed
pocket** (no ridge on y 3872-3875 at six copies in both metal shots, 17-27, darker than the south wall on the box's
centre column; both stripped shots agree; the control gap of (e) is never crossed; the copies agree); that red lies west
of green in the fringed shot (a two-dimensional fit: one lag for each unit, 0.25-1.5 px); K2 (no control exists; chip 2's
stripped shot reads control (e) red, so it cannot help); K3 (metal y 3826-3840, row 3822 protected, the pink control
passes at four cells, flank 6-7 px); K4's column is the foot's poly (salmon without a break down column x 13946,
y 3816-3848), and the foot's orange reaches the band at x 13935-13937 in both chip-2 shots at all four cells.

Findings, each checked here against the photos and confirmed; all four change the notes only:

1. **K4: row 3832 does not carry the tie.** The rise from the line's minimum to full salmon takes 11-12 px on rows
   3826-3844 against 6-8 on rows 3816-3822, at K3 and on the column's east edge; rows 3834-3840 have a 4 px shoulder
   (x 13934-13938) coloured like the pink flank east of the column at cells 3 and 2; it runs on south of the box; row 3846
   is not protected. So 2-4 px of ground beside the box's east wall are not excluded there. What does support K4: the
   foot's protected rows 3817-3822 (tan floor | one line | salmon by x 13938, blue under green on the flank, against K3's
   pink flank on the same rows). Confirmed (`tools/tcw_fringe.py row 3819 ...`, `row 3832`, `row 3838` at the four cells:
   the rise is 7 px on row 3819 and 11-12 on row 3832; the shoulder at cell 3, row 3838, reads 166/97/88, 178/104/92
   against 158/89/89, 178/107/106 east of the column). "Run 5", K4, rewritten: the test passes on the foot's rows; row
   3832 is not evidence. Does not change a connection (the trace draws box and column apart on those rows).
2. **K4: "the bright centre is y 3811-3819 only"** is the thin metal's own edge line, also over bare ground. Confirmed
   (column x 13966: green 49 falling to 21 on y 3819-3825 in chip 1's metal shot, 56 to 18 on y 3819-3822 in chip 2's).
   The sentence is withdrawn as evidence. Does not change a connection.
3. **K1: the fringe test at A is weaker than written.** `--align` fits a lag for each cut (A: +0.5 on the band, +1.75 on
   the control); with one lag for the unit A's sliver is green by 5-12 against the control's 29-31; only B clearly
   supports, and at C, `eof_w14149` and `eof_w14477` the sliver is greener than the unit's own failing control. Confirmed
   from this run's own output (A's sliver -8 aligned, -14 raw, against -24 on the control). Text corrected: support at B
   only, A undecided; K1 rests on the closed pocket. Does not change a connection.
4. **K1: chip 2's "two lines"**: at `eof_w14845` and A the west line is a ripple of 1-3 counts on a shelf; the entry (d)
   looks the same in chip 2, so the comparison stands. Confirmed (chip 2's lines at those copies: 45 and 26, 49 and 29,
   with a sliver of 70-80 in red only); said so in the text. Does not change a connection.

Not checked by the reviewer: undrawn features in the region; `tools/unsure.py` in full. Poly inside a band is seen by no
one; a poly ending flush on a box's outer line is excluded nowhere ("What this run does not show").

Connections before and after (no trace file changed in the run or after the review): `tools/t.sh tr1 sameconn.py
1492bb85`: `connections identical`; `.venv/bin/python tools/sameconn.py 1492bb85`: `connections identical`.

Round 5 (at 1492bb85): no findings that change a connection.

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
