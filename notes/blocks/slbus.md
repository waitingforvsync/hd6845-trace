# slbus: the scan line counter's five lines from the left array to the R5 comparator

Serial work, 2026-11-16. Trace: `trace/slbus.txt`. Views: `cache/scratch/rdp1/c5a.png`,
`c5b.png`, `w5m.png`, `knot_chk.png`; `cache/scratch/urch/e5.png`, `e6.png`.

## Status

Wiring only: the five outputs `sl0`-`sl4` of the scan line counter (the 5-bit counter in the left
array's upper rows), from where `trace/urch.txt` leaves them (x 4720) to the pads under the counter
tracks of the R5 comparator (`trace/rdp1.txt`); `ras` taps each on its long metal. 25 contacts, no
transistor, no `?` item, no new net. Run 2 (2026-12-24) re-read every stretch at its own place
(Re-read items R13, R18): **every connection is as run 1 drew it**; no row steps a track anywhere
but in the knot, where all five step up one position as drawn; `sl3`'s pad at the east end of the
long metals is at x 7446, not x 7482 (geometry), and the knot's legs and the rows east of it were
moved onto their measured places. `tools/openports.py --prefix slbus`: 15 ports, all joined.

## Not done

Nothing of `slbus`' own. The two other lines of the knot, left open by run 1, are drawn by others:
the sixth row on the top position west of the knot (y 6606, x 11398-11703) is `r3_hi_zero`'s
(`busl`, piece `yc`: it leaves north into the box (11703,6556)); the row that starts on the bottom
position east of it (y 6824) is `rc_eq_r7` (`eof`, piece `h1e`). Seen while here, in `rdp1`'s
file, same nets, not changed: its contacts on the east pads of `sl1`-`sl4` are drawn 6-8 px west
of the pads' centres ((13878,6690) for (13885,6690), (14268,6645) for (14275,6647), (14660,6603)
for (14666,6605), (15050,6732) for (15056,6735)); each still lies on its pad.

## Route (the same for all five, west to east)

| Stretch | Layer | Ends |
|---|---|---|
| x 4720 to 4925 / 4968 | poly | pad with contact |
| to x 5615 / 5658 | metal, over the vertical poly bus x 5000-5450 (no contact) | pad with contact |
| to x 6144 / 6188 | poly | pad with contact |
| to x 7446 / 7489 | metal; `ras` taps each line at x 7120-7337 | pad with contact (`sl3`, `sl1`, `sl0` on the western position, `sl2`, `sl4` on the eastern) |
| to x 11023 / 11067 | poly, through the central datapath's channel 2 (no contact) | pad with contact |
| east to x 11178-11352, south, (east) | metal, nested corners | pad with contact at x 11305 / 11345 |
| east to the R5 comparator | poly | contact under a counter track |

Pads alternate between two x positions from line to line. Line y at the west end:
`sl3` 6498, `sl2` 6541, `sl1` 6586, `sl4` 6626, `sl0` 6673 (the order in which the
counter's tracks arrive, `notes/blocks/urch.md`).

After the nested corners the lines lie at y 6645, 6690, 6740, 6782, 6826 at their pads (rows y
6650, 6693, 6737, 6780, 6824 from there east, measured in run 2). At
x 11735-11931 **all five step up one line position** by nested bends (3.3x view
`c5b.png`: each line turns north for 43 px and continues east one position higher; a
sixth line, on the top position west of the knot, leaves north there, and a new line
starts on the bottom position east of it). East of the knot: `sl3` y 6607, `sl2` 6650,
`sl1` 6693, `sl4` 6737, `sl0` 6780 (run 2's measure; run 1 drew 6605, 6648, 6690, 6732, 6775), which are the y of the five contacts in the routing
zone of the upper right datapath: (14660,6603), (14268,6645), (13878,6690), (15050,6732),
(13498,6775), under the counter tracks of bits 3, 2, 1, 4, 0.

## How sure

- Metal stretches: `tools/follow.py` for the two long ones and the cornered one; the
  short one over the poly bus from a 1.6x metal view (the follower cannot start there:
  a poly bar crosses the line every 45 px).
- Poly stretches: followed by eye in the clean shot at 1.0-1.3x; channel 2 was read end
  to end earlier (no contact on any of its lines).
- The knot is read from one 3.3x view. Its reading is supported by the result: the five
  lines arrive on exactly the five line positions that the comparator's contacts use,
  and the bits come out in the order 0, 1, 2, 3, 4 across the slices from left to right.
  A wrong reading of the knot would have scrambled that order.

## Ports

`ports.d/slbus.txt` has them one per line.

| Name | Layer | Place | Direction | What |
|---|---|---|---|---|
| `sl3`, `sl2`, `sl1`, `sl4`, `sl0` | P | x 4720, y 6498 / 6541 / 6586 / 6626 / 6673 | in | `urch`'s rows (they end at x 4720; drawn here from x 4700) |
| `sl3`, `sl2`, `sl1`, `sl4`, `sl0` | M | (7272,6498), (7208,6541), (7164,6586), (7337,6626), (7120,6673) | out | `ras`' tap pads under the long metals, each with a poly north |
| `sl0`, `sl1`, `sl2`, `sl3`, `sl4` | P | (13508,6780), (13888,6693), (14278,6650), (14670,6607), (15060,6737) | out | the rows' east ends, each under `rdp1`'s contact on a pad; R5 comparator bits 0-4 |

`tools/ports.py --prefix slbus` also prints "NAMES DIFFER" for each row against `urch`'s neighbouring
rows: the bundle's pitch is 43 px and `urch` gives its ports as ranges, so neighbours come within
40 px; they are not meetings.

Direction (R18), from the full extraction (`.venv/bin/python tools/netlist.py`, the transistors on
each net): every `slK` has one pull-down and one load at its west end, in `ur` (the counter's output
inverter: `t1106`-`t1115`, x 3158-3262), two channel ends of `ras`' pass transistors (one for `sl4`)
on the tap, and at its east end two gates of the R5 comparator's bit K (`r5c_bK_nor`'s pull-down
and the series device of `r5c_bK_x`). At each east pad the poly row arrives from the west, the
metal leaves east and nothing else is on the pad (`e0.png`-`e4.png`, 4x, three shots). So the five
are driven from the west and their east ends are gate inputs, as run 1 had them.

## Run 2 (2026-12-24 19:14 -0600): the re-read, piece by piece

Re-read items R13 (each poly hop under wide metal, each bundle across a block edge) and R18
(direction at each end). Tools written for it: `tools/slbus_map.py` (a bundle of rows as one dense
text map, one character every N px along it: `tools/rab_cuts.py v` with a cut every 12 px) and
`tools/slbus_legs.py` (along the bundle in the clean shot: where a row's band is missing, and where
a gap between two rows is bridged by poly's colour, as a leg from one track to the next would
bridge it). Also used: `tools/rab_cuts.py`, `tools/wrs_route.py`, `tools/wl_edges.py`. Images in
`cache/scratch/slbus/`.

The control of `tools/slbus_legs.py` is the knot, where all five rows do step:
`tools/t.sh slbus slbus_legs.py 11380 12080 6605 6648 6692 6737 6779 6824 --min 5 --frac 0.55` lists
a bridge in every one of the seven gaps, each at its leg (x 11696-11707, the sixth line's, then
11740-11748, 11784-11793, 11823-11838, 11867-11881, 11912-11924, and 11978-11985, `rc_eq_r7`'s). At
the default `--frac 0.8` it misses one of them (gap 1), so the scans below are at 0.55.

**Piece A, the west end to the long metals** (x 4700-6200). Poly x 4700-4925/4968:
`tools/rab_cuts.py v 6474 6700 3 4720 4760 4800 4840 4880 4920 4960 5000`: five rows at the same y in
every cut under three wide vertical metals; `w4700.png` (2.1x, three shots): straight, the rings in
the two gaps between the metals are the clean shot's (trap 2; chip 2's shots have plain rows
there). Pads (4925,6498), (4968,6541), (4925,6586), (4968,6626), (4925,6673) and (5615,6498),
(5658,6541), (5615,6586), (5658,6626), (5615,6673): `p4925.png`, `p5615.png` (3.6x, three shots):
each pad has one poly on one side and one metal on the other, with ground round it. The metals
between them, over the vertical poly bus x 5000-5450: `tools/t.sh slbus wrs_route.py --file
trace/slbus.txt --over --holes`: no stretch dark in both chips but the end pads' rings (13-14 px) and
21 px at (4934-4954,6673), the pad's east side; no flank metal; green on a centre line only at the
pads and 8 px at (5028-5035,6673), the west edge of the first poly of the bus (`tools/px.py row 6673
5016 5048 4 metal,metal1,acid1b,acid`: an edge line, the metal 239/206 beside it; no pad): no
contact on the bus. Poly x 5615/5658-6152/6196: `tools/rab_cuts.py v 6474 6700 3 5640 ... 6200`
(every 40 px) and `mid.png` (2.6x, clean shot): five rows straight under the vertical metals, no pad
on any; `tools/slbus_legs.py 5680 6130 ... --frac 0.55 --min 5`: no gap bridged
(4722-4900: one hit of 6 px at (4865-4870, 6638-6661), pink field on `w4700.png`).

**Piece B, the long metals and their pads** (x 6140-7494). Pads (6152,6498), (6196,6541),
(6154,6586), (6196,6626), (6156,6673): `p6150.png` (3.6x, three shots), as drawn. East pads:
`p7450.png` (3.6x, three shots): **`sl3`'s pad is on the western position**, ring x 7435-7456 with
the hole at x 7445 (`tools/t.sh slbus wl_edges.py row 6498 7415 7480 --layers metal,metal1,acid1b`),
where run 1 drew it at x 7482; its metal ends there and the poly row begins there. Geometry only:
run 1's metal ran 36 px on over the row it joins. The others on their positions (centres measured and moved after the review: (7489,6541),
(7446,6586), (7489,6626), (7448,6673)). `tools/wrs_route.py`: no dark stretch in both chips on any of the five
(but the pads and, on `sl4`, 21 px at x 7342-7362: `ras`' tap pad (7337,6626)); no flank metal;
green on the centre lines at the end pads, at `ras`' five taps (x 7116-7128, 7167-7172, 7265-7271,
7330-7345) and 4 px at (6850,6673). `w2_all.png` (0.85x, metal and clean shot, every trace
outlined): five plain metals, the taps each drawn by `ras`.

**Piece C, channel 2 of the central datapath** (poly, x 7446/7480-11032/11076; R13).
`tools/t.sh slbus slbus_map.py 7440 9300 12 6474 6700 3` and `... 9290 11110 12 6477 6690 3` (the
clean shot, a sample every 12 px): five bands at y 6492-6504, 6534-6546, 6579-6591, 6621-6633,
6666-6678 without a break or a shift from end to end, and none above or below them inside the
window. `tools/t.sh slbus slbus_legs.py 7510 11010 6498 6541 6586 6626 6673 --frac 0.55 --min 5`:
no band missing for more than 35 px (the test's noise; nothing longer), and five short hits in the
gaps: (8777-8792, 6510-6529) and (10331-10342, 6598-6614), each under the middle of a VSS rail,
where field is grey-khaki and not pink (trap 1; `h8785.png`, `h10336.png`, 4x, three shots: plain
field between two straight rows), and three of 5-8 px below `sl0` (y 6685-6705, at x 8398, 9796,
10574). `ch2_strips.png` (1.05x, clean shot, the whole channel in three strips): five salmon rows
straight under every metal, no pad on any. Five rows enter, five leave, in the same order: **no
row steps a track in channel 2.** Pads (11032,6498), (11076,6541), (11032,6586), (11074,6626),
(11032,6673): `p11032.png` (3.6x, three shots), as drawn.

**Piece D, the nested corners** (metal, x 11018-11360). `corners.png` (1.7x, metal and clean shot):
five nested metals, each with one or two plain corners, in the order they arrive: `sl3` down x
11345 to the pad (11345,6645), `sl2` down x 11305 to (11305,6690), `sl1` down x 11270 and east to
(11345,6740), `sl4` down x 11222 and east to (11305,6782), `sl0` down x 11178 and east to
(11345,6826). `tools/wrs_route.py --over`: no metal beyond any corner, no flank metal, dark in both
chips only at the pads' rings. `p11305.png` (3.6x, three shots): the five pads, each with its metal
from the west or north and its poly leaving east.

**Piece E, the knot** (poly, x 11345-11990; R13). West of it the five rows lie at y 6650, 6693,
6737, 6780, 6824 (`tools/t.sh slbus wl_edges.py col 11600 6630 6850 --layers metal,acid`: edge lines
at 6640/6661, 6682/6704, 6726/6748, 6770/6791, 6813/6835), with `r3_hi_zero`'s row above them at y
6606 (`pre_knot.png`, 3.4x). `knot_a.png` (4x, chip 2's stripped shot) and `knot_c.png` (4x, the
clean shot): each row turns north for one track and runs on east one position higher, the five legs
nested from north-west to south-east with field between every two; `r3_hi_zero`'s row leaves north
at x 11703 west of them and `rc_eq_r7`'s arrives from the south onto the bottom position at x
11980. Legs (`tools/t.sh slbus wl_edges.py row Y X0 X1 --layers metal,metal1,acid`, the edge lines):
`sl3` x 11735-11757 (y 6626), `sl2` x 11779-11801 (y 6669), `sl4` x 11864-11888 (y 6758), `sl0` x
11909-11931 (y 6800); `sl1`'s, under the supply metal x 11825-11875, x 11824-11843 in the clean shot
(`... row 6715 11805 11865 --layers acid1b,metal1`). East of the knot the rows are at y 6607, 6650,
6693, 6737, 6780 (`wl_edges.py col 11960 6590 6850`), `rc_eq_r7`'s at 6824. Drawn now on these
places (run 1's legs lay 6-14 px off for `sl3`, `sl2`, `sl4`, `sl0`; `knot_ov.png`).

**Piece F, the rows east to the comparator** (poly, x 11990-15060; R13, R18).
`tools/t.sh slbus slbus_map.py 11280 13200 12 6560 6850 3` and `... 13180 15100 12 6584 6800 3`: the
bands at constant y to their ends, `sl0`'s at x about 13500, `sl1`'s 13885, `sl2`'s 14275, `sl3`'s
14680, `sl4`'s 15060. `tools/slbus_legs.py` (frac 0.55, min 5) over x 11990-13490 (six rows),
13490-13880, 13880-14270 and 14270-15050: hits of 5-28 px at (12405-12414, 6660-6680),
(12228-12237 and 12317-12344, 6749-6767), below the bottom row at x 12269 and 12525, and east of
`sl2`'s and `sl1`'s ends at (14537-14545, 6617-6636) and (14928-14963, 6704-6725), where those rows no
longer run. `h12300.png` (2.7x, clean and metal shot) at the first three: the edge of a supply
metal lying along the gap (a dark bar), the rows straight on both sides and open poly in the metal
shot between the metals. `east_strips.png` (1.2x, clean shot, x 11950-15100 in three strips, every
trace outlined): the rows straight under the supply metals and the comparator's vertical tracks, no
pad on any before its end. Ends: `e0.png`-`e4.png` (4x, three shots), as under Ports.

Geometry moved in run 2 (no connection changed): `sl3`'s east pad of the long metal from x 7482 to
x 7446, with its metal's end and the row's start; the legs of the knot (`sl3` x 11760 to 11746,
`sl2` 11797 to 11790, `sl1` 11835 to 11834, `sl4` 11862 to 11876, `sl0` 11915 to 11920); the rows
west of the knot to y 6650, 6693, 6737, 6780, 6824 and east of it to y 6607, 6650, 6693, 6737, 6780.
`tools/t.sh slbus sameconn.py fc8a9300` and `.venv/bin/python tools/sameconn.py fc8a9300`: both end
`connections identical`.

## Ambiguities

None.

## Review

**Round 1** (full review of the batch: pieces A-F of run 2; 2026-12-24; one fresh Fable agent; images
`cache/scratch/slbus/review-1/`, 38 used). Told to suspect: in piece C a row stepping one track under
a rail or a datapath metal's contact on a row (the tracer's text maps at 12 px, its own colour test
and a 1.05x view); in the knot the legs' assignment to their rows, `sl1`'s leg under the supply metal
and a touch at a bend after the legs were moved; `sl3`'s moved pad (7446,6498) and anything left at
x 7482; the rows under the wide metals of pieces A and F, a missed tap, a row running on beyond its
east pad; a swap or a T in the nested corners; a contact on the poly bus x 5000-5450. Checked: the
knot at 4x in both stripped shots and the metal shot (six rows in, six out; legs at x 11747, 11789,
11834, 11876, 11918 on the claimed rows; field measured with `tools/px.py` in all five tight gaps);
channel 2 on six 2x strips in the clean and the metal shot and by 1 px scans of every gap and row in
the clean shot, controlled on the knot (no leg, no pad, no row broken; the flagged spots text-mapped:
gaps between metals at x 8310 and 10996, residue elsewhere); `sl3`'s metal ending on the pad at x
7446 with open poly east of it and nothing at x 7482 (`tools/follow.py` overruns to 7494 there, trap
30); one contact on each long metal, `ras`' tap; the rows under the wide metals of piece A at 4x in
the clean shot; the spot (5028-5035, 6673) as residue on chip 1 beside a column, absent from the
other three shots; the corners at 3.3x in the metal and clean shot and with `tools/follow.py --gap
16`, with field between the stacked pads and the rows passing between them; piece F's rows at 2.4x
and each end pad at 4x in three shots (poly from the west, metal east then north, field beyond); the
full extraction (each `slK` an inverter output in `ur`, gates of R5 comparator bit K, `ras`' pass
devices); `tools/busl_mdrawn.py` on four cuts (no undrawn metal). Not checked: channel 2 and the
supply-metal stretch of piece F at 4x throughout (2-2.4x and pixel scans; chip 2's stripped shot is
fringed under the rails, so "no step" there rests on the clean shot and the metal shots); the order
of the names at `urch`'s ports, and `rdp1`'s and `ras`' geometry beyond the pads; a sweep for poly
crossing the bundle that no package draws.
One finding, geometry only, confirmed and fixed:
1. Drawn pads 5-9 px off their rings (all still overlapping; nothing joined or cut). Measured here
   with `tools/t.sh slbus wl_edges.py row Y X0 X1 --layers metal,metal1` (the ring's two lines) and
   moved, pad box, contact, the metal's end and the row's end together: the west pads of the long
   metals to x 6144, 6188, 6145, 6189, 6145 (from 6152, 6196, 6154, 6196, 6156); their east pads to
   x 7489 (`sl2`), 7446 (`sl1`), 7489 (`sl4`), 7448 (`sl0`) (from 7480, 7438, 7480, 7438); the pads
   west of the corners to x 11023, 11067, 11024, 11067, 11023 (from 11032, 11076, 11032, 11074,
   11032). Overlay `ov_pads.png`.
`tools/t.sh slbus sameconn.py a3da23f1`: `connections identical`; `.venv/bin/python tools/sameconn.py
a3da23f1`: `connections identical`.

Round 1 (at a3da23f1): no findings that change a connection.

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- The row "y 6452" beside the five lines is `r3_hi_zero`'s (`busl` piece `yc`). `sl3`'s corner beside
  the box (11703,6556) has its west edge at x 11735-11738, where `P 11345,6645 x11760 y6605 x14670`
  puts the bend at x 11751-11769 (geometry only: about 18 px of field remain between it and `busl`'s
  column either way; not changed).

## Corrections (coordinator, from the handoffs of 2026-12-23)

- The vertical leg above again, with a measure (`amr` run 6; geometry, not changed): in both metal shots and the chip-2 stripped shot the
  leg's poly lies at x 11737-11760, drawn x 11751-11769 (`tools/t.sh amr wl_edges.py row 6615 11690 11800 --layers metal,metal1,acid`).
  (Both corrections: the leg is drawn at x 11737-11755 since run 2, 2026-12-24.)
