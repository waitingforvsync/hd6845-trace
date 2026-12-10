# tr1: top-right logic rows, part 1 (x 11900-14150, y 3400-4500)

## Status

Inverter A, gates B and C drawn (2026-11-18, traced on claude-opus): `trace/tr1.txt`, 6 transistors,
extraction 0 errors 0 warnings (`TRACE=tr1` and full). Gate B (x 12065-12200) read at 3x in three
shots, its extra box (isolated, read at 5x) not drawn. Gate C (x 12195-12330) read at 2.5x and its east end at 5x; the
diffusion east of its source contact (next gate's) not drawn. All three load ties are `?`. Survey views:
`cache/scratch/tr1/survey.png` (0.57x), `row_11900.png`, `row_12650.png`, `row_13400.png`
(1.65x), `cellA*.png`; drawing views `a.png` (3.5x, clean / chip-2 stripped / chip-2 metal),
`a_tr.png` (3x, trace over clean and stripped shots).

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

Inverter A, x 11940-12065 (drawn; `tr1_w11960 = NOT cdp4_w10808`; `unsure.py --equations`: DEPENDS on the two `?` items of the load tie, not firm):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `cdp4_w10808` | `vss` - `tr1_w11960` | 47/22 | channel (12005,3758): diffusion box 11966-12062 x 3735-3782, source contact (12042,3758) on the upper rail |
| load (depletion) | `tr1_w11960` (?) | `tr1_w11960` - `vcc` | 21/52 | channel (11972,3879): textured poly 11942-12003 x 3853-3905 over the strip x 11962-11983; drain in the box 11960-12020 x 3912-3962, contact (11988,3938) on the lower rail |

Gate B, x 12065-12200 (drawn by hand from `b5.png`, 3x clean / chip-2 stripped / metal; `tr1_w12090 = NOT c4l_l3`; DEPENDS on its own two `?` tie items):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `c4l_l3` | `vss` - `tr1_w12090` | 50/22 | channel (12135,3757): box 12092-12195 x 3732-3782, source contact (12165,3755) (ring in the metal shot); `px.py col 12135 3715 3805`: bright y 3740-3775, poly end about 3795 |
| load (depletion) | `tr1_w12090` (?) | `tr1_w12090` - `vcc` | 21/52 | channel (12102,3879): textured poly 12072-12133 x 3853-3905 over the strip x 12092-12113; drain box 12090-12150 x 3912-3962, contact (12117,3937) |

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

Gate C, x 12195-12330 (drawn by hand from `c5.png` 2.5x and `c_east.png` 5x, clean / chip-2 stripped / metal; overlay `c_tr.png`; `tr1_w12220 = NOT rst_lat`; DEPENDS on its own two `?` tie items):

| Transistor | Gate | Between | W/L | Where |
|---|---|---|---|---|
| pull-down | `rst_lat` | `vss` - `tr1_w12220` | 50/22 | channel (12265,3757): box 12222-12318 x 3732-3782, source contact (12305,3756) (dark dot, clean shot 5x); `px.py col 12265 3720 3805 5 acid1b,acid`: bright y 3740-3775 in both, poly end about 3795 |
| load (depletion) | `tr1_w12220` (?) | `tr1_w12220` - `vcc` | 21/52 | channel (12232,3879): textured poly 12202-12263 x 3853-3905 over the strip x 12222-12243; drain box 12220-12280 x 3912-3962, contact (12245,3937) |

5x crops of B's and C's buried contacts and ties (`b_bc5.png`, `b_tie5.png`, `c_bc5.png`,
`c_tie5.png`, clean and chip-2 stripped, trace over): the buried contacts' dark rings fill the drawn
boxes 12077-12116 / 12207-12246 x 3672-3705; the ties are dark patches beside the load poly's
north-east corner as in A, nothing sharper than at 3x, so the ties stay `?`.

C's diffusion east: at 5x (`c_east.png`) the pull-down box runs on east past the source contact
to x 12340, where a poly x 12340-12365 (orange in the clean shot) crosses it, and turns south along
x 12318-12340 past y 3800. So the next gate east shares C's VSS source contact. Only C's part (to
x 12318) is drawn; the rest is the next gate's and not drawn. It does not change C.
Tie: `px.py row 3865 12255 12315 4`: dark x 12271-12279 (clean) / 12267-12275 (chip-2), same
place relative to the gate as A's and B's.

Bit cell's gates in full: one enhancement pull-down to VSS and one depletion load to VCC whose
gate is (believed) tied to the output: an inverter.

Wires: the output diffusion runs north from the gate's west side along x 11965-11983 to a
buried contact 11945-11988 x 3672-3705 and a poly x 11950-11972 north to y 3650 (end of
drawing); south along the same strip, crossing two dark lines at y 3800-3812 and the thin metal
without contact, to the load; an arm east along y 3825-3848 to a lobe 12008-12036 x 3825-3878.
Gate profile (`px.py col 12005 3720 3805`): bright channel y 3736-3780 in both shots, poly end
about y 3795, dark field from y 3800.

Rings/boxes in the piece with no drawn item: the two dark lines at y 3800-3812 crossing the
output strip (thin metal or a field edge; not a contact on the strip, not drawn); the bright
poly at x 11960-11975 north of y 3650 and the poly x 12000 north of y 3650 (not followed).
## Ports

`ports.d/tr1.txt`: `cdp4_w10808` (in) and `tr1_w11960` (out), both poly ends at y 3650 where the drawing stops; neither followed north.

## Ambiguities

- Which rail is which is from structure only.
- The load's gate tie is drawn as `?P 12000,3855:12020,3875` and `?B 12006,3853:12022,3877`.
  `px.py row 3865 11995 12030 3`: both stripped shots dark at x 12004-12019 (clean 44-86,
  chip-2 81-149), lighter both sides; the lobe 12008-12036 x 3825-3878 has its own dark ring
  in both shots. A dark spot in a diffusion lobe beside the load's poly fits a buried contact,
  and a depletion load's gate is normally tied to its source, but this was not confirmed at
  5x. If wrong, the load's gate is something else and the gate is not a plain inverter.

## Not done

Gate B is drawn (its extra box 12140-12195 x 3850-3900 is not: read at 5x, isolated, open field (review round 1 of B and C: not diffusion, not a transistor)). Gate C is drawn. Resume with the next gate east (x 12318-12450, view `d5.png` 2.5x, not read closer: shares C's VSS contact (12305,3756); two vertical polys x about 12338-12362 and 12388-12410 cross diffusion at y 3730-3785 (the survey's pair with a jog at 12340-12400), the diffusion turns south at x 12318-12340, a textured box about 12395-12425 x 3855-3895, and no VCC contact box seen on x 12300-12450 at y 3912-3965 in the clean shot; `px.py row 3757 12315 12440 5 acid1b,acid`: diffusion x 12320-12337, poly-over-diffusion x 12343-12366, diffusion 12375-12387, poly 12393-12412, diffusion 12420-12440+, dark edges at 12370 and 12415; `col 12397 3690 3810 6`: that channel bright y 3738-3782 (crop `d_top.png`, 3x); so two transistors in series along the box unless the dark edges are breaks; lower half `d_bot.png` (3x): a round contact at about (12400,3870) seen in all three shots, inside a box about 12385-12430 x 3850-3900, a textured (load?) region about 12345-12385 x 3875-3900, and the lower rail y 3905-3965 with no contact on x 12315-12445; draw by hand),
then A's copies at +130 and +260 (read each copy's inputs on the photo), then follow
the two polys north into the track field; then the gates east of x 12330, the track
field's ends and contacts, the thin metal y 3827-3839, the rails' supplies, and the
strip y 3400-3650 north boundary to `pads_in_top` / `inprot`. `tools/findcell.py` with
`ral_cell`, the pad-driver cells and those of `tl1`, `tl5` was not tried.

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
