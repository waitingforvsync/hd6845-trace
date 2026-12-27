# Bottom-left random logic (`bl1`)

Region: 4800-6500 x 15800-18650, the whole of the Queue row `bl1`, `bl2`, with what its wires led to: the
inverter pairs under the bottom bands (4640-6300 x 18600-18970) and the six output lines to the foot of
the left array (3400-4640 x 18100-18510).

## Status

**Done** (Matt Godbolt, run 1 on Claude Fable 5.2, 2026-12-17). 42 transistors, 24 nets, no uncertain
item. The region is one gate column between two rails, and it makes **the control lines of the memory
address counter** (`larr`'s vertical lines Vm1, Vm2, Vm3, Vm5, Vm6, and `eof`'s `mac_clr_y`), none of which
had a driver before. Nothing in the region is left undrawn.

## Inventory

VSS rail x 6012-6064 (from `bl0`, ends at y 18115; x 5952-6064 beside the driver), VCC rail x 6188-6240
(from `bl0` into the wide VCC band y 18517-18732). Every load is a depletion load tied by a buried contact.

| Unit | y | What |
|---|---|---|
| cap1 | 15896-15976 | diffusion x 5787-6216, one contact (5823,15955): capacitance on D's output |
| A | 16005-16140 | `mac_clr` = NOT `rst_n` |
| B | 16165-16350 | `mac_cnt` = NOT `bl1_w16628` |
| C | 16382-16567 | `mac_ld` = NOT `mac_cnt` (B's build, 217 px south) |
| cap2 | 16397-16605 | diffusion x 5570-5737, one contact (5669,16543): capacitance on E's output |
| D | 16604-16732 | `bl1_w16628` = NOT `bl1_w16670`, a weak inverter (load 31/93) |
| E | 16734-16862 | `bl1_w16670` = NOT `eof_w16213` (D's build, 130 px south) |
| F | 16852-16962 | `mac_clr_y` = NOT `rst_n` (A's build, 824 px south; VSS shared with E) |
| driver 1 | 17062-17592 | `mac_ck_lo`: gates g1-g5, a pull-up |
| driver 2 | 17612-18091 | `mac_ck_hi`: gates g6-g9, a pull-up; near the mirror image of driver 1 |
| CK1, CK2 | 18600-18890, x 5950-6215 | `ck_out` through two inverters |
| P1, P2 | 18600-18890, x 4770-5275 | `mac_ck_hi` and `mac_ck_lo`, each through two inverters |
| cap3, cap4 | 17280-17326, 17670-17716, x 4853-5001 | MOS capacitors on `mac_ck_lo` and `mac_ck_hi` (the build of `eof`'s `cap18`) |

## Logic

All of it is traced and extracted; nothing rests on an uncertain item of this package.

### The three level lines (units A-F)

- `mac_clr` = NOT `rst_n` and `mac_clr_y` = NOT `rst_n`: in `rst`'s sense, high during reset. Vm1 clears
  the stored bit of every row of the memory address counter, `mac_clr_y` holds every row's line Y at `vss`:
  **the reset clears the memory address counter**.
- `bl1_w16670` = NOT `eof_w16213` = `rst_lat` in its own sense (`eof_w16213` = NOT `rst_lat`);
  `bl1_w16628` = NOT `bl1_w16670`; `mac_cnt` = NOT `bl1_w16628`; `mac_ld` = NOT `mac_cnt`. So
  **`mac_cnt` (take the incremented value) is `rst_lat` delayed and `mac_ld` (take the loaded value) is
  its inverse**: the counter is loaded, not stepped, while `rst_lat` is low. `rst_lat` = NOT NOR(`rst_a`,
  `h_eq_r0_q_n`), so that is the time of the latched R0 match, outside reset (the polarity of
  `h_eq_r0_q_n` is `bd1`'s).
- D and E have loads of 31/93 and each output carries a diffusion of about 34,000 px2: believed a
  deliberate delay, which holds `mac_cnt` and `mac_ld` past the clock edge that moves `rst_lat`.

### The two-phase driver

With `ck_out_buf` = `ck_out` through CK1, CK2 (`bl1_ck_n` = NOT `ck_out`, `ck_out_buf` = NOT `bl1_ck_n`),
`mac_ck_lo_dly` = `mac_ck_lo` through P2 and `mac_ck_hi_dly` = `mac_ck_hi` through P1:

- `bl1_w17430` = NOR(`mac_ck_hi_dly`, `ck_out_buf`) (g3, g4); `bl1_w17582` = NOT `ck_out_buf` (g5);
  `bl1_w17700` = NOR(`mac_ck_lo_dly`, `bl1_w17582`) (g7, g6).
- `mac_ck_lo`: pulled to `vcc` while `bl1_w17430` is high, to `vss` by g1 (`ck_out_buf`) or g2
  (`mac_ck_hi_dly`). So **`mac_ck_lo` = NOT `ck_out_buf` AND NOT `mac_ck_hi_dly`**.
- `mac_ck_hi`: pulled to `vcc` while `bl1_w17700` is high, to `vss` by g8 (`mac_ck_lo_dly`) or g9
  (`bl1_w17582`). So **`mac_ck_hi` = `ck_out_buf` AND NOT `mac_ck_lo_dly`**.

The extractor lists the outputs' transistors under "not part of a static gate" because the pull-ups are
driven gates and not loads; the two equations are read from them. **It is a two-phase clock generator
whose phases do not overlap**: each output holds the other off until it has fallen, through two inverters.
`mac_ck_lo` moves the new value to Y in the half of the cycle in which `ck_out` is low, `mac_ck_hi` writes
the stored bit while it is high. So the memory address counter is clocked by `ck_out`, every character, with no
other condition on the clock: what it does is decided by `mac_cnt` / `mac_ld` and the carry.

- Each pull-up is two transistors on the same three nets: an island of field (5742-5771, 17081-17141;
  18011-18072) cuts the diffusion under its gate, which is 37 px long west of it and 24-26 east of it.
  Field, not a buried contact: between the island's line and the poly the colour is the field's
  (`tools/px.py pt 5762,17089`: red minus green 27 in chip 2's metal shot and 8 in its stripped shot, field
  23 and 1, diffusion 30-37 and 15-20; the twin (5762,18062): 21 and -5). Why is not known (believed: the long
  part is depletion mode, so that the output reaches `vcc`).
- The metals of both outputs run on north of their contacts to free ends at y 17055.

### Routes

| Wire | Route |
|---|---|
| `rst_n` | `bl0`'s poly column x 5735 to a pad (5736,15913), metal x 5736 with an arm y 16065 to A's gate pad (5867,16065), pad (5736,16758), poly south and east along y 16888: F's gate row |
| D to B | pad (5910,16628), metal x 5910 north to B's gate pad (5910,16239), west, x 5823 north to a pad (5823,16153), poly under A's two metals to a pad (5823,16022), metal to cap1's contact |
| E to D | box (5956-5984, 16747-16775), poly x 5936 north onto D's gate row y 16671, west to a pad (5669,16671), metal to cap2's contact |
| B to C | pad (5867,16282), metal x 5867 south over C's gate pad (5866,16456), on as the output |
| `mac_clr` (A) | pad (5909,16108), x 5780, y 16806, x 5492, y 17651, x 5366, pad (5367,18039), poly under the rows to (5367,18343), row y 18343 west: hops (5065-4867), (4520-4348), and (4090-3438) onto Vm1's foot |
| `mac_ld` (C) | pad (5823,16499), y 16852, x 5536, y 17694, x 5409, pads (5410,18082), (5410,18385), row y 18386: hops (5108-4911), (4565-4392), (4043-3848), metal y 18388 onto Vm3 |
| `mac_cnt` (B) | y 16890, x 5582, y 17738, x 5451, pads (5452,18039), (5452,18343), metal to the row y 18430: hops (5065-4867), (4520-4348), (4086-3890), metal y 18432 onto Vm2 |
| `mac_clr_y` (F) | pad (5866,16932), x 5625, y 17781, x 5498, pads (5499,18082), (5499,18385), row y 18473: hops (5108-4911), (4565-4392), pad (4132,18473), poly x 4132 north and y 18254 west to `eof`'s foot pad (3957,18255) |
| `mac_ck_lo` | contact (6104,17176), metal x 6102, y 18192, a step to y 18172: hops (5065-4867), (4563-3783) onto Vm5's foot. At (4867,18168) a metal north to a pad (4780,17368): cap3. At (4694,18169) a poly x 4696 south under the rows and both bands to a pad (4695,18927), metal y 18930, pad (5087,18927): P2's input |
| `mac_ck_hi` | contact (6150,17977), metal x 6150, y 18236, a step to y 18214: hops (5108-4911), (4607-3915) onto Vm6's foot. At (4911,18212) a metal north to a pad (4910,17778): cap4. At (4737,18212) a poly x 4741 south to P1's gate by y 18952 |
| `mac_ck_hi_dly` | P1's box (4985-5013, 18856-18889), pad (5000,18971), metal y 18972, x 5283, y 18908, pad (5783,18908), poly x 5783 north, pad (5781,18147), metal x 5823 with a jog to x 5780 (y 17680-17790), pad (5821,17414): g3, g2 |
| `mac_ck_lo_dly` | P2's box (5246-5274, 18856-18889), poly y 18929, pad (5345,18862), metal y 18863, pad (5869,18862), poly x 5869 north, pad (5867,18147), metal x 5868, pad (5826,17738): g7, g8 |
| `ck_out_buf` | CK2's tie box (5963-5987, 18719-18751), poly x 5958 north, pad (5955,18147), metal x 5908, pad (5905,17545): g5, g4, and by the poly column x 5498-5516 g1 |

No wire has a contact with a metal or poly it crosses other than those in the table.

Supplies drawn: both rails; the VCC metal x 4953-5017 from `busl`'s end (y 15000) to the band; the VCC band
y 18517-18732 and the VSS band y 18775-18825 between x 4640 and `eof`'s pieces at x 6930; the VSS metal of `bl0`'s U
on south and east (y 16346-16394) to `eof`'s end at x 7200; the foot of `larr`'s VCC rail x 3823-3873.

## Ports

None open: every line ends on another package's drawn net inside the region.

| Net | Layer | Where | Meets |
|---|---|---|---|
| `rst_n` | P | (5735,15800) | `bl0` |
| `eof_w16213` | P | (6008,16800) | `regs` |
| `ck_out` | P | (6151,18948) | `trunks`' tap |
| `mac_clr`, `mac_cnt`, `mac_ld` | M | (3438,18343), (3563,18432), (3610,18388) | `larr` |
| `mac_ck_lo`, `mac_ck_hi` | M | (3783,18168), (3913,18213) | `larr` |
| `mac_clr_y` | P | (3996,18254) | `eof` |

## Ambiguities

1. CK2 has a second tied box with a stub of poly that leads nowhere, (5966-5994, 18858-18889). Read as left over from
   CK1's build; it loads nothing.
2. The islands of cap3 and cap4 (`bl1_w17301`, `bl1_w17690`): the metal covers the box and the gate and has a dark
   outline all round, as at `eof`'s `cap18`; no contact to the poly is seen (that block's Ambiguity 144).

## Review

### Rounds 1 and 2 (one full review in two halves), 2026-12-17: run 1, the whole package

Two fresh Claude Fable 5.2 agents, started together on commit 40b586d7; 38 and 33 images in
`cache/scratch/bl1/review-1/` and `review-2/`.

**First half** (units A-F, the two large diffusions, the lines `mac_clr`, `mac_cnt`, `mac_ld`, `mac_clr_y`, and
the foot of `larr`'s VCC rail). Told to suspect: which line lands on which of `larr`'s metals, every hop pad, the
plate and stem, the gates of B and C that turn under the load, the ties, the ends of D's and E's gate rows, a gate
or second contact on the large diffusions, the hop (5823,16022-16153). Two findings, geometry only, both confirmed
at 4.5x in the metal and the clean shot, and fixed:

1. Unit C had B's gate pad (5894-5926, 16440-16472) copied with the cell. Only the plain gate row passes there. The
   pad is now drawn for B alone.
2. `larr`'s Vm3 was drawn to y 18410; its turn's south edge is at y 18398. Corrected in `trace/larr.txt`.

Found correct: all six units' ties (A, B, F at 4x, D and E at 4.2x, C at 2.7x), the large diffusions (one contact
each, no gate), the `rst_n` route, the four lines and their landings, the plate and stem (4x); nothing undrawn in
x 5480-6260, y 15850-17060. Read at less than 4x: the hop pads (2.1-3x, in four shots).

**Second half** (the driver, CK1, CK2, P1, P2, cap3, cap4, `mac_ck_lo`, `mac_ck_hi`). Told to suspect: which output
goes to which feedback pair and back, the crossing of x 4696 with y 18212, the field islands, g1-g9, the jog, CK2's
second box, the link x 6069-6088. No findings. Found correct: all of the claims; the islands at 5.5x in four shots
(red minus green -9 to 12 inside, 15-22 on the diffusion beside); the three tie boxes at 4x; the feedback taps at
4.4x. Read at less than 4x: cap4 (2.2x), most plain crossings (1.7-2.8x), the feet west of x 4640 (1.45x; the
tracer looked again at the feet (3783,18168), (3913,18213) and the pads (4563,18169), (4607,18213) at 2.7-3.2x in
the metal and the clean shot: contacts as drawn).

Connections (commit 40b586d7 against the tree with both fixes):

    tools/t.sh bl1 sameconn.py 40b586d7            ->  connections identical
    .venv/bin/python tools/sameconn.py 40b586d7    ->  connections identical

Recorded 2026-12-17 17:15 -0600.

Round 2: no findings that change a connection.

## Not done

Nothing in the region. For whoever takes `larr` next: its vertical lines have their drivers now, and the rows that
cross its foot (y 18168-18473) are drawn.

## Corrections (coordinator, from the handoff of `bc1` run 5, 2026-12-27)

- Geometry, not changed: cell `bl1_invb`'s diffusion brings the node band straight down under the exit box (`B 5961,16266:5986,16298`) and draws no tongue. The photos have a tongue of the band down
  the box's east side as well (x 5986-5994, to y about 16292), seen at `eof`'s two copies of the cell (x 7264-7272, y 15984-16010). Nothing depends on it.
