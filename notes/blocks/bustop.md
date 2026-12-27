# bustop: the top bus field

Region 11000-17000 x 3000-5300; by claim extension also 17000-18210 x 4550-5200 and 17380-17560 x 5850-6720
(where the two supply rails that leave the region go). Trace: `trace/bustop.txt`. Run 1: Tom Seddon's session
(Claude Fable 5.2), 2026-12-18 22:40 +0000.

The region's logic and signal wiring were drawn before this package opened: the data bus field and the
cross-under by `bust`, the sync row y 3700-3970 by `tr1` and `eof`, the RA latch band y 4220-4560 by `ral`, the
lines to and from it by `r9c`, `rab`, `rad`, `r9m`, `r3d`, `amr`, `wrs`. This file holds what they left.

## Status

Run 1 (2026-12-18): the survey of the region, and the five things it found undrawn, all of them supply metal: no
transistor, no contact, no signal net. Reviewed (round 1, full: no finding that changes a connection).

- **Piece `vccn`**: the VCC rail of the sync row (y 3914-3964) runs on east of `eof`'s piece to x 15216, and a
  feed x 15164-15216 goes south from it into the RA latches' top rail.
- **Piece `gap`**: `ral`'s two rails across the gap between its cells s2 and s3, and the middle rail's west end.
- **Piece `vcce`**: the RA latches' top rail on east of x 16317, south and east into the wide VCC metal of the
  east side (x 17893-18195). **`ral`'s top rail is VCC by drawn metal**, no longer only by the devices under it.
- **Piece `vsse`**: the RA latches' middle rail on from its end (x 16340): north, east, south, east and south
  into `r9c`'s rail x 17441-17495. `ral`'s middle rail and `r9c`'s rail are one metal.
- **Piece `vsss`**: `r9c`'s rail on south of y 5900 into `dpad`'s VSS band (y 6625). **`r9c`'s rail and `ral`'s
  middle rail are VSS by drawn metal** (`r9c` had it as an assumption): one piece with the VSS trunk of the data
  bus column.

By drawn metal alone (`tools/amr_supply.py`): the pieces labelled `vss` go from 74 to 70 and those labelled `vcc`
from 48 to 45. The VCC piece that holds both rows is now 11940-18968 x 3914-5900 (`tr1`, `eof`, `ral`, `dbus`,
`pads_out`); it is not yet joined to the VCC pad's piece (the east side's wide metal north of y 4585 and south of
y 5861: `padring`).

## Not done

Nothing else undrawn was found in the region (the cuts and views this rests on: Inventory). Left, none of it in
this package's region:

- **The wide VCC metal of the east side north of y 4585** (x 17893-18195; port): undrawn up to `pads_out`'s piece
  at y 4105. `padring`'s.
- The test squares at (16005-16095, 3599-3690) and (16556-16726, 3402-3572) and the pad-like metal north of
  y 3160 (x 14890-16640: it begins 110 px west of `teststr`'s region, x 15000): `teststr`'s.
- West 32 px of `tr1`'s VCC rail (metal from x 11908, drawn from x 11940): the rail ends there, nothing joins it;
  not drawn (geometry of `tr1`'s).

## Inventory

What the region holds, and who drew it (`tools/undrawn.py 11000 3000 17000 5300 --layers DPM --out ...`, run
without `TRACE`: 24 % of the region further than 40 px from drawn metal, poly or diffusion, all of it listed here):

| Where | What | Drawn by |
|---|---|---|
| x 11000-11700 | the VSS trunk x 11290-11610, the cross-under of the data bus, `wrs`'s lines | `amr`, `bust`, `wrs`, `r9m` |
| y 3250-3970, x 11900-14950 | the sync row: three inverters, four latch cells, the VSYNC switch | `tr1`, `eof` |
| y 3970-4220 | lines from the sync row and from the north to the RA latches | `r9c`, `rab`, `eof` |
| y 4220-4560, x 13960-16330 | the RA latches (five cells) | `ral` |
| y 4000-5300 | the data bus field, the lines to the RA drivers, R3's lines | `bust`, `r9c`, `rab`, `r3d`, `r9m`, `eof` |
| y 3000-3250; (11750-13500, 4500-4750); (13500-16250, 4750-5000) | field | - |
| x > 15000, y < 3700 | the test squares | `teststr` (not started) |

Cuts and views the statement "nothing else undrawn" rests on, for what it is worth (guide, trap 40):

- `tools/openports.py` and `tools/openports.py --undriven`: no open end and no undriven net with a place inside
  the region.
- `tools/bd1_audit.py` over eight tiles of 1500 x 1150 (x 11000-17000, y 3000-5300; no `TRACE`), its list 2
  (metal seen in both metal shots more than 6 px from any drawn metal): the five pieces drawn here, `tr1`'s
  rail's west end, and the test squares. Nothing else.
- `tools/amr_supply.py --list vcc` and `--list vss`: the supply pieces that were separate as drawn.
- Two views of the clean shot at 0.47x with every trace outlined, 11700-14400 x 4380-5280 and 14350-17050 x
  4440-5320 (`sv_a.png`, `sv_b.png`): every track, pad and poly column seen is outlined.
- Not looked at again: the rows y 3250-4560 between their rails (`tr1` run 2 surveyed the sync row whole on
  2026-12-17; `ral` its band) and x 11000-11700.

## Logic

None: supply metal. What each piece joins (all `M`, no contact; widths and edges from
`tools/bustop_edges.py`, which prints the runs of metal along a cut in both metal shots):

### Piece `vccn` (14915-15216 x 3914-4232)

- The sync row's lower rail (edge lines y 3912 and y 3966) is one metal from `eof`'s piece (to x 14925) to its
  east end at x 15216: chip 1's metal shot is bright on its rows from x 14900 to 15212
  (`tools/t.sh bustop textmap.py 14900 3896 15232 3984 6`), dimmer on y 3926-3932 and y 3950 where `r9c`'s two poly
  rows (y 3907-3927 and y 3951-3972 in the clean shot, `px.py col 15100 3896 3980 3 acid1b`; `r9c` draws them at
  y 3906-3924 and y 3953-3971) lie under it. Nothing north of it at x 15164-15216.
- The feed x 15164-15216 (`px.py row 4130 15130 15240 4 metal,metal1`: edge lines at x 15162 and x 15218) runs
  from the rail to the RA latches' top rail (y 4220). **Top join**: on the row y 3968 the rail's lower edge line
  (red 48-64 from x 14900 to 15164) is absent over x 15170-15218 (red 112-176; same text map); the clean shot is
  protected right across the junction. The one bar that does cross the feed there, 6 px at y 3970-3974, is the lower
  edge of `r9c`'s second poly row: the open poly east of the rail's end (x 15228) has the same bar at y 3972, and
  west of the feed the rail's edge and the row's edge together are 12 px (y 3964-3976; review round 1). **Bottom join**: on the row y 4218 the top rail's upper edge line (red about
  50 west of x 15164) is absent over x 15168-15208 (`textmap.py 15140 3890 15250 4230 4`).
- Three poly rows pass under the feed (y 3990-4010, 4035-4055, 4080-4100: `r9c`'s and `rab`'s, between their pads
  west and east of it), each as a pair of dark bars that run on beyond the feed's flanks. Between the bars the
  feed is metal, not open poly: `px.py row 4004 15140 15290 5 metal,metal1,acid1b` has 195-233 / 147-200 / 64-109
  on x 15170-15210 in chip 2 against 169 / 119-125 / 52 for the open poly beside it (x 15150-15160), and the
  clean shot is salmon under it (206 / 162 / 106) and dark red-brown beside it. No contact on the feed (no ring,
  no pad; the clean shot under it is plain pink or salmon).

### Piece `gap` (15310-15437 x 4222-4444; 13958-14000 x 4399-4444)

`ral` draws both rails one piece per cell, 492 and 456 px long at a pitch of 434; between s2 and s3 the pitch
is 563 and 71 px of the top rail and 107 px of the middle rail were undrawn. Both are metal right across
(`textmap.py 15296 4208 15444 4280 4` and `15296 4384 15444 4456 4`: bright in both chips on every row of the
rail; the vertical bars at x 15312-15316, 15332-15336, 15356-15360 are the edges of the poly columns under them
and run on north and south of the rails; the dark patch x 15408-15440, y 4396-4420 is cell s3's buried-contact
box under the middle rail). The middle rail's west end is at x 13960 (`bustop_edges.py h 4421 13930 14020`), 36 px
west of where `ral` starts it.

### Piece `vcce` (16300-18197 x 4222-4815)

The top rail (y 4222-4266) runs on east of `ral`'s last piece over the six poly columns of `r9c` (x 16289-16560)
to a corner; south as x 16686-16729; east as y 4592-4635 to the wide metal x 17893-18195, which it enters
without an edge line (`s_east3_m.png`, 1.4x). `dbus`'s rail x 17616-17666 joins the band from the south (`dbus`'s
reading; its `vcc` label). The wide metal is drawn here from y 4585 to `pads_out`'s piece (from y 4811), and runs
on north (port). Measures: `bustop_edges.py v 16540 4195 4380` (y 4224-4265), `h 4500 16540 16800` (x 16685-16729),
`v 16900 4560 4760` (y 4592-4635), `v 17700 4560 4680`.

### Piece `vsse` (16294-17491 x 4310-5165)

The middle rail (y 4399-4444) ends at x 16340. From its last 46 px a band goes north (x 16294-16340, over the
poly column x 16289-16308 that ends on the pad (16295,4478); the bar at x 16308-16314 down the band is that
poly's east edge), east as y 4310-4354 inside the VCC L, south as x 16599-16641, east as y 4678-4721 and south as
x 17448-17491 into `r9c`'s rail, which `r9c` draws from y 5150. Measures: `textmap.py 16264 4290 16372 4460 4`
(the corner), `bustop_edges.py v 16450 4290 4370`, `v 16580 4290 4370` (y 4310-4352), `h 4500 16540 16800`
(x 16599-16641), `v 16900 4560 4760` (y 4678-4721), `h 4900 17380 17540`, `h 5100 ...`, `h 5200 ...`
(x 17448-17491). 44-45 px of field between it and the VCC L all the way.

### Piece `vsss` (17448-17491 x 5890-6640)

`r9c`'s rail runs on south of y 5900 as the same 43 px metal to `dpad`'s band y 6625-6708, which it enters
(`s_vsss_m.png`, 1.4x; `bustop_edges.py h 6200 / 6500 / 6610 17400 17540`: x 17448-17491; `v 17468 6560 6740`:
chip 1 metal from y 6560 to 6709 without a break). The poly row y 5924-5946 between the pads (17378,5935) and
(17512,5935) passes under it without a contact: `textmap.py 17420 5888 17520 5972 4` has the metal bright on
y 5928-5940 between the row's two edge bars, which run on beyond the metal's flanks.

## Ports

All supplies. `ports.d/bustop.txt` has the same lines.

| Name | Layer | Where | Dir | Note |
|---|---|---|---|---|
| `vcc` | M | 14920, 3914-3964 | - | `vccn`: the sync row's lower rail; `eof`'s piece ends at x 14925 |
| `vcc` | M | 15164-15216, 4226 | - | `vccn`: the feed enters `ral`'s top rail (cell s2's piece) |
| `vcc` | M | 15315, 4222-4266 and 15395, 4222-4266 | - | `gap`: the top rail's two sides of the gap |
| `vss` | M | 15315, 4399-4444 and 15432, 4399-4444 | - | `gap`: the middle rail's two sides of the gap |
| `vss` | M | 13996, 4399-4444 | - | `gap`: the middle rail's west end meets `ral`'s piece of s0 |
| `vcc` | M | 16310, 4222-4266 | - | `vcce`: the top rail on east of `ral`'s last piece |
| `vcc` | M | 17616-17666, 4610 | - | `vcce`: `dbus`'s rail joins the band from the south |
| `vcc` | M | 17901-18197, 4811 | - | `vcce`: the wide metal meets `pads_out`'s piece |
| `vcc` | M | 17895-18197, 4585 | - | `vcce`: the wide metal runs on north, undrawn to `pads_out`'s piece at y 4105 (`padring`) |
| `vss` | M | 16310, 4399-4444 | - | `vsse`: the middle rail on east of `ral`'s last piece |
| `vss` | M | 17448-17491, 5155 | - | `vsse`: into `r9c`'s rail (from y 5150) |
| `vss` | M | 17448-17491, 5895 | - | `vsss`: `r9c`'s rail's drawn south end |
| `vss` | M | 17448-17491, 6630 | - | `vsss`: into `dpad`'s VSS band y 6625-6708 |

## Ambiguities

None. Which supply each rail is rests on the labels of the metals they reach (`pads_out`'s wide metal and
`dbus`'s loads' rail for `vcc`; `dpad`'s trunk, "metal-continuous with `dbus`'s VSS rail", for `vss`) and agrees
with what `ral` and `r9c` took from the devices under the rails.

## Review

### Round 1: full review, 2026-12-18 (a fresh Fable reviewer; the trace at commit ac5470cc)

Covered: the batch of five pieces (`vccn`, `gap`, `vcce`, `vsse`, `vsss`) and the survey's claim. Told to suspect:
the feed's join to the rail at (15164-15216, 3962-3980) and whether the feed is metal over the three poly rows; a
break of either rail in the gap; the entry into the wide metal at (17893, 4592-4635) and `dbus`'s T; the corner at the
middle rail's end and the join to `r9c`'s rail; the stretch over the poly row y 5914-5952 and the entry into `dpad`'s
band; an arm or T leaving either band. 28 images in `cache/scratch/bustop/review-1/`, junctions at 4x or more in two
shots, with `px.py` columns and rows, `textmap.py` and `bd1_audit.py`.

Findings:

1. **The y of `r9c`'s two poly rows under the rail** (the comment of piece `vccn` and these notes had y 3899-3916 and
   y 3945-3962; `trace/r9c.txt` draws them at y 3906-3924 and y 3953-3971 and the clean shot has them at about
   3907-3927 and 3951-3972). Geometry only (a comment). Confirmed (`px.py col 15100 3896 3980 3 acid1b`: salmon on
   y 3909-3925 and y 3951-3967) and corrected in both places; the corrected figures put the second row's lower edge
   on the bar at y 3972, which is the join's argument.
2. Outside this package: a poly labelled `ra4_drv_in` (through `rad`) is drawn about 40 px west of the pad
   (17755,4972) over plain field in the metal shot and the clean shot (`review-1/stub.png`); it joins nothing. Not
   this package's file: passed on in the handoff.

Checked and found as drawn: the feed's top join (bright to y 3966 inside the feed at x 15178, 15190, 15204; one 6 px
bar at y 3970-3974, the same as on the open poly at x 15228; the rail's edge band west of the feed is 12 px) and its
foot (bright to y 4216, where the top rail's edge line lies on both sides; the bar y 4220-4223 is the outline of
`ral`'s diffusion box); the rail over the poly column x 14950-14960 and the feed over the three rows (yellow metal
against orange open poly, the clean shot protected, no ring or hole); both rails across the gap (bars of 6-9 px at
the poly columns' edges only) and the west end at x 13957 on field; no edge line at (17893, 4592-4635) or at `dbus`'s
T, the wide metal one piece from y 4530 to 4811; the band's join to the middle rail (the line at x 16286 on y 4410 and
4425 is one 7 px poly edge with metal on both sides), the rail's end at x 16341 with 14 px of open poly before the pad
(16295,4478), 43-45 px between the two bands throughout, the last corner and the join at y 5150; the metal over the
row y 5934 (yellow in chip 2, the rail's edge lines crossing the row in both chips, the poly solid in chip 2's
stripped shot) and no edge at y 6625; every dark spot on the bands differs between the chips or has nothing under
it. The survey: `bd1_audit.py` list 2 on all eight tiles gives only the stated items; two overviews at 0.42x show
nothing else; `tr1`'s rail end is plain.

Not checked by the reviewer: the test squares (it notes that the pad-like metal north of y 3160 begins at x 14890,
west of `teststr`'s x 15000: the Not done line says so now); undrawn poly or diffusion beyond its two overviews; the
wide metal north of y 4585.

After the correction (comments and notes only), against the commit before it:

- `tools/t.sh bustop sameconn.py ac5470cc`: `connections identical`
- `.venv/bin/python tools/sameconn.py ac5470cc`: `connections identical`

Round 1: no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- "The wide VCC metal of the east side ... undrawn from here to `pads_out`'s piece at y 4105": drawn (`padring` run 5, 2026-12-19).

## Corrections (coordinator, from the handoff of `r9c` run 3, 2026-12-27)

- Comment in `trace/bustop.txt` (piece `vccn`): `r9c` draws the first of its two rows under the metal at y 3908-3926 now (was 3906-3924). The metal has no contact to either row.
