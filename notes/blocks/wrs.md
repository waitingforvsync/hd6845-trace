# wrs: the write strobes of R8, R9, R10 and R11 to their register rows

Trace: `trace/wrs.txt`; ports: `ports.d/wrs.txt`. Run 1: serial work, 2026-11-16 (views
`cache/scratch/rax/wr1.png`, `wr2.png`, `wr3.png`, the cross-under under the vertical trunks, and
`wr9top.png`, R9's top end). Run 2: 2026-12-24, the re-read at its own places (Re-read items R13,
R11, R18, R20).

## Status

Wiring only: four lines, `wr_r8`, `wr_r9`, `wr_r11`, `wr_r10`, from `bd3`'s strobe tracks T3-T6
(x 14095) to the east ends of the strobe polys of four register rows of the central datapath.
12 contacts, no transistor, no `?` item, no new net. Run 2 (2026-12-24) re-read every stretch at
its own place: **every connection is as run 1 drew it**; no row of the cross-under steps a track;
pads, contacts and centre lines were moved onto their measured places (most by 2-6 px; `wr_r8`'s
first diagonal step by 19 px). `tools/openports.py --prefix wrs`: 8 ports, all joined, no open end.

## Not done

Nothing of `wrs`' own. Seen while here, in other packages' files (same nets, not changed):

- `trace/bd1.txt` draws `wr_r8`'s east pad of the cross-under a second time (`C 13392,17126`, its
  metal from x 14100 and the poly west to x 12985): the same pad and row as `wrs`' (centre
  (13391,17126)); one net either way.
- The comparator slice that `ras_shift` switches ("What this identifies besides", below): `tc1_g`
  and `tc1_i` are `fld`'s and `tc1`'s, not this package's.

## Result

The four strobe tracks T3-T6 of `trace/bd3.txt` (`wr_r8`, `wr_r9`, `wr_r11`, `wr_r10`,
drawn there west to x 14090) are drawn on to their ends, and the full extraction joins
each to the load strobe of one register row of the central datapath. The names were made
one:

| Strobe | Register row | Bits | The row's strobe before the join |
|---|---|---|---|
| `wr_r8` | `cdp1` row A (y 3040-3330) | 6 | former name `cdp1_a_wr` |
| `wr_r9` | `cdp1` row C (y 4232-4524) | 5 | former name `cdp1_c_wr` |
| `wr_r11` | `cdp2` row A (y 6020-6345) | 5 | former name `cdp2_a_ld` |
| `wr_r10` | `cdp2` row C (y 7500-7825) | 7 | former name `cdp2_c_ld` |

So, by their strobes: **R8 is the 6-bit row at the top, R9 the 5-bit row with the
equality comparator below it, R11 the 5-bit row of `cdp2`, R10 the 7-bit row whose five
low bits go to the equal-and-greater comparator.** The widths agree with the data sheet in
all four (R8: interlace, two display-skew bits, two cursor-skew bits; R10: five raster
bits and two cursor mode bits), which also supports the register numbers that
`notes/blocks/sel.md` gave the decoder's lines.

What the numbering rests on: the decode array's assignment of select lines to register
numbers (`sel`). Nothing in this block tests that independently except the four widths.

## Route (the same for all four, nested throughout)

| Stretch | Layer |
|---|---|
| from x 14090 west along y 17128 / 17172 / 17215 / 17259 to pads at x 13391 / 13434 | metal |
| under the vertical trunks to pads at x 12807 / 12850 | poly |
| west to x 11636 / 11593 / 11549 / 11506, north, a 88 px step west at y 14613-14742, north along x 11549 / 11505 / 11461 / 11418 | metal |
| a 45-degree diagonal, 435 px in each direction, up to x 11113 / 11070 / 11026 / 10982 at y 10167-10236 | metal |
| north along the central datapath's east edge, each line stepping 44 px west (a short diagonal) just above each place where the innermost line ends | metal |
| the innermost line ends on a pad at the east end of a row's strobe poly: (10894,7801) R10, (10893,6326) R11, (10893,4505) R9, (10893,3311) R8 | contact, poly |

## How sure

- Metal: `tools/follow.py` end to end for each line, from both ends for three of them.
  The follower does not report the 44 px diagonal steps or the long diagonal as corners;
  they were located by running it with `--max` in 50 px stages (positions in the trace
  are good to about 10 px along the line).
- Pads of the cross-under: one 3.2x view in both shots (`wr3.png`) for the west four;
  the east four from the follower's ends and a 1.3x view.
- The extraction: four joins, each of one strobe with one row's strobe poly, and no
  other net merged (2,025 to 2,021 nets). A wrong step somewhere would have merged two
  strobes or left a line open.
- `trace/cdp1.txt` drew the two write polys only to x 10785; the 108 px to the pads are
  from one 3.6x view (`wr9top.png`): they cross two thin metals without a contact.

## What this identifies besides

- **R9's comparator** is `cdp1`'s row B: five XORs and a NOR, `ra_eq_r9` (traced earlier).
  Four bits compare the register with a line each. In the fifth slice the register bit
  is replaced by the output of the nine-gate island `tc1`:

      cdp1_b5_a = NOR(tc1_r2_out, tc1_r4_out)
      with b = ras_shift, q = R9's bit of that slice, g = tc1_g, i = tc1_i:
      b = 0:  cdp1_b5_a = q
      b = 1:  cdp1_b5_a = NOT( i if q else g )

  One bit of the R9 compare is switched by `ras_shift` between the register bit and a
  function of two other signals: the shape of "R9 is N-2 and the field decides" in
  interlace sync and video. `tc1_g` and `tc1_i` are not traced to their sources (`notes/blocks/fld.md`),
  and that the slice is bit 0 rests on the column it stands in.
- **The value R9 is compared with** is traced: `trace/r9c.txt`, `notes/blocks/r9c.md`. It
  is the row address as it goes to the pins (`ra#_cmp`, made from the pad drivers' input
  lines by five units near the right edge), not the lines R10's comparator uses.

## Ports

| Name | Layer | Place | Direction | What |
|---|---|---|---|---|
| `wr_r8` | M | 14095, 17122-17134 | in | `bd3`'s track T3 (drawn there west to x 14090) |
| `wr_r9` | M | 14095, 17166-17178 | in | `bd3`'s track T4 |
| `wr_r11` | M | 14095, 17209-17221 | in | `bd3`'s track T5 |
| `wr_r10` | M | 14095, 17253-17265 | in | `bd3`'s track T6 |
| `wr_r8` | P | 10782, 3301-3321 | out | `cdp1` row A's strobe poly (drawn there to x 10785) |
| `wr_r9` | P | 10782, 4494-4514 | out | `cdp1` row C's strobe poly (drawn there to x 10785) |
| `wr_r11` | P | 10845, 6314-6334 | out | `cdp2` row A's strobe poly |
| `wr_r10` | P | 10845, 7790-7810 | out | `cdp2` row C's strobe poly |

Direction (R18): at the west end each line's contact is on a pad at the end of a poly row that is
the gate row of a register row's load transistors (`cdp1`, `cdp2`: the rows' strobes), and nothing
else is on the pad; at the east end the metal runs on as `bd3`'s track. So the four are driven from
the east and their loads are gates, as run 1 wrote.

## Run 2 (2026-12-24 17:44 -0600): the re-read, piece by piece

Re-read items R13 (each poly hop or cross-under, each bundle across a block edge), R11 (followed
routes), R18 (direction at each end), R20 (contacts on thin metal). Tool written for it:
`tools/wrs_route.py` (a thin metal along any polyline, diagonals included, in both metal shots:
dark stretches of its body, bright metal on its flanks, metal beyond each corner, green on the
centre line in the clean shot; with `--file trace/wrs.txt` it tests every drawn `M` path segment by
segment). Also used: `tools/rab_cuts.py`, `tools/rab_run.py`, `tools/padring_hole.py`. Images in
`cache/scratch/wrs/`.

**Piece A, the four metals east of the cross-under** (x 13391-14100, y 17128 / 17172 / 17215 /
17259). `tools/rab_run.py h Y 13455 14690 --min 6 --flank -16,16` on each: no stretch dark in both
chips of 13 px or more west of x 14437 (`bd3`'s own cross-under begins there); pairs of 7-12 px
bars where three poly columns of other nets cross under: x 13468/13492 on all four (`bd1`'s
`rst_a`), x 13707/13730 on the lower three and x 13880/13903 on `wr_r8` alone (one poly, an L: south
at x 13892, west along y 17140, south at x 13718; drawn by `bd1`), x 14186/14209 on all four (east
of x 14100, `bd3`'s). `tools/padring_hole.py --r 14` at the twelve crossings: no hole in the clean
shot at any (the "bright centre" it reports is the metal between the column's two edge bars, trap
45). No bright metal on either flank in both chips. `east_all.png` (1.85x, metal and clean shot,
every package's trace outlined): four plain metals over pink field, the crossing polys all drawn.

**Piece B, the cross-under** (x 12790-13451, y 17109-17274; R13).
`tools/rab_cuts.py v 17090 17292 3 12790 12830 12870 12900 12940 12975 13020 13075 13140 13180 13225 13290 13330 13360 13400 13440`
(the clean shot; the vertical trunks lie over x 12880-13350): four rows at the same y in every cut,
field between them in each; at 1 px
(`tools/rab_cuts.py v 17106 17272 1 12900 13020 13140 13225 13360`) their interiors are y
17115-17136, 17158-17181, 17202-17222, 17246-17266 at all five x. Four rows enter, four leave, in
the same order: **no row steps a track**. Views: `xu_all.png` (1.75x, three shots, the whole hop),
`xw.png` and `xe.png` (west and east pads, 3.5x, metal, clean and chip-2 stripped shot),
`ov_pads.png` (the eight pads with the trace as it now is). Eight pads, each with one metal on one
side and one poly on the other: west (12807,17126), (12850,17170), (12807,17213), (12850,17257),
the metal arriving from the west; east (13391,17126), (13434,17169), (13391,17213), (13434,17257),
the metal leaving east. Rows 2 and 4 pass between the pads of rows 1 and 3 (west), and the metals
of rows 2 and 4 pass between the west pads of rows 1 and 3, with a strip of ground on either side
in the metal shots. What the clean shot shows between the rows, in the gaps between the vertical
metals, is olive field in a dark outline (trap 2: the chip-2 stripped shot and both metal shots
have plain ground there, `ring1.png` at 4.2x in four shots); the dark blob at (13045-13075,
17222-17240) is residue on chip 1 (in neither chip-2 shot nor in chip 1's metal shot).

**Piece C, the metals west and north to the diagonal** (x 11418-12850, y 10603-17259; R11).
`tools/wrs_route.py --file trace/wrs.txt --over --holes`: on all sixteen long straight stretches
no part dark in both chips of 13 px or more except each end pad's ring, no flank metal in both
chips, no metal beyond any corner (the one hit, at (11418,10672), is the diagonal itself, 14-18 px from
its own foot). `step.png` (2x, both metal shots, every
trace outlined): the step west at y 14613 / 14656 / 14699 / 14742 is four nested plain corners
(`wr_r8`'s north leg and `wr_r11`'s south leg both lie on x 11549, `wr_r9`'s north leg and
`wr_r10`'s south leg on x 11505-11506: each is one metal's corner at each end, with 80 px of the
horizontal legs between, not two metals end to end); a fifth line on x 11591 north of the step is `eof`'s
metal, which ends on its own contact (11591,14567), 40 px north of `wr_r8`'s leg. `sw.png` (2.8x): the four south-west corners, plain.
Chip 1 has dirt on these metals at y 15393-15731 (three south legs) and x 12354-12680 (three
horizontals): its metal shot is dark there and its clean shot has interference colours
(`tools/wrs_route.py --holes` lists them as green); chip 2's metal shot shows each line bright
and unbroken through both places with no arm (`blot_v.png`, `blot_h.png`; flank px bright in chip
2 alone: 0-2).

**Piece D, the diagonal** (x 10982-11549, y 10167-10672). The same run of `tools/wrs_route.py`:
the four 615 px diagonals have no dark stretch in both chips and no flank metal. `dg_n.png`,
`dg_s.png` (3.1x, both metal shots): four nested bends at each end, no arm.

**Piece E, the staircase north and the ends** (x 10876-11113, y 3294-10236; R11, R18, R20).
`tools/wrs_route.py`: every vertical and every 44 px diagonal step is bright in at least one chip
throughout, with no flank metal; `wr_r8`'s first step was drawn 19 px north of where it is (the
tool: 33 px dark in both and metal on the flank; cuts `tools/rab_cuts.py h 10870 10960 2 4396 ...
4480 --layer metal --half 1` put it at (10893,4419)-(10937,4463)), now moved. Bars of 8-13 px, in pairs 20-24 px
apart at a pitch of 43.5 px, along the innermost legs (`tools/rab_run.py v 10893 4526 6238 --min 8` and the
like) are the edges of the datapath channels' poly rows crossing under: a crossing field, the
metal keeps its width, `tools/wrs_route.py --holes` finds no green on any centre line there (trap
15). The clean-shot scan lists the holes of the end pads of `wr_r8`, `wr_r9` and `wr_r11` (its
control); `wr_r10`'s hole lies 5 px east of the centre line (`tools/padring_hole.py`: (10899,7802)).
End pads (`end_r8.png`, `end_r9.png`, `end_r11.png`, `end_r10.png`: 3.2x, metal, clean and chip-2
stripped shot, every trace outlined): each pad has the poly row arriving from the west, the metal
leaving south, and field north and east. The next line of the nest passes each pad 45 px east:
`tools/px.py row Y 10896 10950 3 metal,metal1` through the three lower pads gives ring (red 50-87,
x 10902-10917), bare ground (116-133 / 98-127 / 63-87, x 10920-10924), the metal's edge line, then
the metal (trap 16: separate). The poly rows of `wr_r9`, `wr_r11` and `wr_r10` pass under two thin
vertical metals (x 10808 and x 10853, other nets): `tools/padring_hole.py --r 14` at the six
crossings finds no hole in the clean shot, and the metals keep their width (pass-overs); in the
28 px gap between the two metals the rows are open poly in both metal shots (chip 2 blue 51-62,
chip 1 green 82-95 and blue 46-48, against field rows 20-25 px north: blue 77-87, green 109-136;
the clean shot red over green by 28-50 where the field rows are green), so each row is one poly
from the datapath's edge to its pad. `wr_r8`'s row lies in the open: orange in both metal shots
from x 10786 to the pad.
Contacts (R20): `tools/padring_hole.py --r 20` on all twelve: each has an enclosed bright centre
in chip 1's metal shot and all but (10893,4505) in chip 2's (dull there; chip 1 and the clean
shot's hole have it); the four register-end pads have the green hole in the clean shot; the eight
cross-under pads show pale boxes with dark pits in the clean shot and pitted boxes in chip 2's
stripped shot (`xw.png`, `xe.png`), each on a widened pad. No contact of the file was taken from a
dark stretch.

Geometry moved in run 2 (no connection changed): `wr_r8`'s first step 19 px south and its second
6 px south; the step west to y 14613 / 14656 / 14699 / 14742 (from 14618 / 14653 / 14704 / 14748);
`wr_r9`'s south leg from x 11588 to x 11593; the bottom metals to y 17129 / 17172 / 17216 / 17259;
the west pads of rows 1 and 3 to x 12807, the east pads to x 13391 and x 13434; the end pads of
`wr_r8` and `wr_r11` to (10893,3311) and (10893,6326). `tools/t.sh wrs sameconn.py 7198d72a` and
`.venv/bin/python tools/sameconn.py 7198d72a`: both end `connections identical`.

## Ambiguities

None.

## Review

**Round 1** (full review of the batch: pieces A-E of run 2; 2026-12-24; one fresh Fable agent; images
`cache/scratch/wrs/review-1/`, 31 used). Told to suspect: a row of the cross-under stepping one
track under a trunk, a trunk's contact on a row, the between-row features of the clean shot; a swap
between lines of the nest at a step or the diagonal, reused track positions, the tracer's numerical
evidence (`tools/wrs_route.py`) and chip 1's dirt; `wr_r8`'s moved first step; the poly joins to
`cdp1` / `cdp2` across the gap between the two thin metals; the contact (10893,4505); any contact
that is not one or is missing. Checked: the cross-under rows' centres in the clean shot every 8 px
under every trunk and the four rows in all 18 gaps in both metal shots; all eight pads at 3.6x in
three shots; piece A in three shots; the south-west corners, the step and both diagonal ends at
3.4-4.3x in both metal shots; its own scans of every segment in each chip separately (continuity,
arms, clean-shot holes: the twelve drawn contacts and nothing else but chip 1's blots and a 14 px
spot at (11645,15855), each plain metal in both chips); the poly crossings in piece C and the five
groups under the staircase on views; all fourteen 44 px steps in both chips (no swap; the tracks
vacated south of `wr_r10`'s steps hold another line's end pads at about (10938,9535) and
(10895,8815), clear of `wr_r10`); the four end pads at 3.9x in three shots, each 6 px of bare ground
from the next line; the poly rows in the gaps between the thin metals against a field control.
Not checked: the trunk crossings at 4x by eye (scans and a 1.85x view); each of about 100 poly-row
crossings singly at 4x; arms dimmer than red 165; a break shorter than the 6-18 px edge bars.
Findings, both geometry or comment only, both confirmed and fixed:
1. The header comment of `trace/wrs.txt` and the Route table of these notes still gave run 1's
   coordinates: corrected.
2. `N M 11588,16000 wr_r9` lay 1 px inside the edge of the metal now drawn at x 11593: moved to
   `11593,16000`.
`tools/t.sh wrs sameconn.py 737746a6`: `connections identical`; `.venv/bin/python tools/sameconn.py
737746a6`: `connections identical`.

Round 1 (at 737746a6): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-24)

- Geometry, not changed (`bd1` run 7): `wr_r8`'s contact is drawn at (13386,17127); its centre is x 13386-13396 (`trace/bd1.txt` has the same pad
  at (13392,17126)). Same net. (Moved to (13391,17126) by run 2, 2026-12-24.)
