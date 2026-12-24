# wl: logic west of the 4-bit counter (x 11080-11700, y 6950-9450)

Serial work, started 2026-11-15; run 2 (re-read item R16, and the block's first independent review), 2026-12-23; run 3
(re-read item R11), 2026-12-24.
Trace: `trace/wl.txt`. Ports: `ports.d/wl.txt`. Views: `cache/scratch/wl/`.

## Status

Traced and extracted, 23 transistors, no `?` item, every equation firm: **the clock generator of the character-row
counter** (y 7890-8900; the cell `wl_ckgen`, placed a second time in `trace/ur.txt`), the NOR that makes its step pulse
`rc_step` (y 7650-7860), two inverters (y 7265-7550: `rc0_q_buf_n`, `rc0_n`), six poly bands across the top (H0-H4), three
metals that cross the block (`r4_b0_q`, `r7_b0_q`, `h_eq_r2`) and the rails. Every port meets a drawn net
(`tools/openports.py --prefix wl`: 21 joined, 0 open ends).

Run 2 (2026-12-23) re-read every gate and diffusion that lies in the open in the two chip-2 shots (R16): the connections
are as drawn; six pull-down columns were drawn too narrow (they run 20-26 px west of the VSS rail in the open), the two
clock metals were drawn only as far as their contacts, and one thin metal lay 12 px off. All geometry. Section "Run 2".
Its review (round 1, the block's first independent one) found no connection wrong and five more offsets of 4-16 px, fixed
(section "Review").

Run 3 (2026-12-24) read the four contacts that two metal items touch (R11, trap 16): each is as drawn, and so are the
cell's two at its copy in `trace/ur.txt`. Nothing was redrawn. Section "Run 3".

## What is west of the counters

- x 10850-11700 from y 9450 down to 17000 is not logic: it is a field of about twenty
  vertical metal lines between the central datapath and the counters, with fans of poly
  taps into the central datapath's rows (y 7800-8000, 10300-10700, 13300-13600).
- The logic is one block, x 11080-11660, y 6950-9150, beside rows r0-r3 (the 4-bit counter).
  Two wide vertical rails run through it: **VSS x 11437-11487** and **VCC x 11605-11655**
  (a metal with a contact every 40 px onto a diffusion strip). At its bottom the VSS rail
  turns east along y 9100-9150 and runs into the mid-right array's rail x 11800-11850:
  that is the feed of mra's "vss rail x 11828" (mra A4, now closed).

## The row counter's clock generator (traced)

The two clock lines of the 7-bit counter come up out of the bus channel into this block:

| Line | mra name | Route from the channel |
|---|---|---|
| D, slave clock | `rc_ck_s` | contact (11655,9315), metal west, contact (11519,9315), poly column x 11519-11541 north under the VSS bus, contact (11519,9010), metal x 11515-11537 north to the contact (11517,8150) and on to a rounded end at y 7878 (run 2) |
| E, master clock | `rc_ck_m` | poly y 9351-9369 west to the column x 11562-11585, north, contact (11567,9057), metal x 11558-11582 north to the contact (11567,8622) and on to a rounded end at y 7878 (run 2) |

Extracted logic (names `wl_*`):

```
pb     = NOT p                     pull-down 70/22, load 35/40
D      = NOR(e_buf, p)             pull-downs 374/25 and 322/25, depletion load 100/40
E      = NOR(pb, d_buf)            pull-downs 340/20 and 382/23, depletion load 99/40
e_n    = NOT E      (62/22, load 25/87)        e_buf = NOT e_n   (78/27, load 41/35)
d_n    = NOT D      (65/23, load 28/92)        d_buf = NOT d_n   (78/21, load 40/35)
```

The names in the trace: `p` is `rc_step`, `pb` `rc_step_n`, D `rc_ck_s`, E `rc_ck_m`, `e_n` `rc_ck_m_n`, `e_buf`
`rc_ck_m_dly`, `d_n` `rc_ck_s_n`, `d_buf` `rc_ck_s_dly`. Widths of `pb`, `e_buf` and `d_buf` as re-read in run 2
(2026-12-23; they were 62, 64 and 64).

So with `p` low, D (slave clock) is high and E (master clock) low; a high `p` pulls D low
at once, and E rises only after `d_buf` has fallen; when `p` falls, E falls (through `pb`)
and D rises only after `e_buf` has fallen. It is a **non-overlapping two-phase generator
driven by the single signal `p`**: E follows `p`, D follows `NOT p`, each delayed past the
other's fall by two inverters. The counter's master latches take the next count while `p`
is high, the slaves pass it on when `p` is low again: the row counter steps once per pulse
of `p`.

### The step pulse `p`

`p` arrives on the vertical metal x 11277-11297 (contact (11285,8362) on the gate band)
from a contact (11287,7752) on the output of a NOR at y 7650-7860:

```
p = NOR(a, b)              pull-downs 63/22 each (run 2; 44 before), load 31/40
a = rst_rc                band H3 (y 7158-7178) -> contact (11240,7168) -> metal x 11232-11252
b = rc_stepreq_n                   poly line y 7915-7937 from the bus field -> contact (11243,7925) -> metal
```

`a` is the line the strobe channel calls `rst_rc` (NOT X, where X is the line whose
inverse, made by input-row gate 0, is the clock block's `rst_ck`: so `a` and `rst_ck` are
two copies of one signal, `NOT X`). In the clock block a high `rst_ck` holds `ck_b` low.
Here a high `a` holds `p` low. So **one core signal stops both the horizontal counter's
master clock and the row counter's step**; what it is has still to be found at its source
(bd1's `rst_a`, which comes from the bottom bus field). While `a` is low, `p = NOT b`: the
row counter steps on a low pulse of `b`.

## The two inverters

```
rc0_q_buf_n = NOT rc0_q_buf   (63/22, load 30/38)   y 7265-7380      (I1)
rc0_n       = NOT rc0         (63/22, load 30/38)   y 7440-7550, mirror image   (I2; widths as re-read in run 2, 42 before)
```

- `rc0_q_buf` is the metal x 12276-12294 in the counter array. mra drew it as one line through
  all nineteen rows with no contact. Looked at again from here at 3x: it is **three
  pieces**, cut at the routing channels y 12885-13030 and y 14965-15010 (it passes over the
  other two channels unbroken), each with plain rounded ends, and the bottom end at y 16940
  has no contact either. The top piece (rows r0-r10: the 4-bit and the row counter) has a
  top contact (12285,7124) on band H2's east piece, which runs west to a pad with the
  contact (11350,7122); a metal x 11315-11338 hangs from the pad and ends on the gate of
  this inverter. Its driver is the arm at the top of row r10 (`mra` run 9, R8; corrected 2026-12-23: this
  paragraph said nothing had been found that drives the net). The inverter's output goes by a
  buried contact, a poly, the metal x 11277-11297 and band H2's west piece to a contact
  (11092,7122) and leaves north on the metal x 11080-11100.
- I2 (input `rc0`, the row counter's bit 0, traced 2026-11-16 in `trace/fld.txt`; output
  `rc0_n`, which goes to the XOR cell that makes row address bit 0 in interlace sync and
  video, `notes/blocks/fld.md`) takes its input from the bus field on the poly y 7486-7508 and returns its output
  there on the poly y 7441-7462.

## Wiring through the block

Horizontal poly bands at the top (all go on east over the top of the mid-right array):

| Band | y | West end | East | Net |
|---|---|---|---|---|
| H0 | 7030-7048 | turns north in poly at x 11345-11362 to y 6942 and hooks east into the box of `eof`'s inverter, its driver (`eof` run 104; it read "leaves at y 6930") | under the rails to x 12060, north, then east along y 6943-6962 to x 12360 and on to `eof`'s two-inverter unit (not into `amr`) | `wl_h0` |
| H1 | 7068-7088 | pad, contact (11155,7078): metal down, jogging west at y 7273, to a contact (11107,7972) on a poly line from the west (y 7960-7982) | pad, contact (11978,7083), metal strap north to a contact (11978,7000) on a poly going north | `rc_eq_r7` |
| H2 west | 7112-7132 | pad, contact (11092,7122), metal x 11080-11100 north | pad, contact (11285,7122): metal down to I1's output | `rc0_q_buf_n` |
| H2 east | 7112-7132 | pad, contact (11350,7122): metal down to I1's gate | pad, contact (12285,7124): the line x 12285 down the array | `rc0_q_buf` |
| H3 | 7158-7178 | pad, contact (11240,7168): metal down to gate a | into the wiring channel (mrach) | `rst_rc` |
| H4 | 7200-7222 | an L corner at (11040,7211) onto `busl`'s poly column x 11050, north to channel 2 (corrected 2026-12-23, R15: it read "runs on west into the bus field") | feed of mra's line x 12902 (`rst_cnt`); on the way a pad with a contact (11392,7210) under a metal that leaves north (x 11380-11400) | `rst_cnt` |

Vertical metals over the clock drivers (no contact to them). Each steps one pitch east by a
diagonal at y 8500-8600:

| Metal (top / bottom x) | Top end | Bottom end | Net |
|---|---|---|---|
| 11189-11209 / 11235-11255 | contact (11197,7842), poly line y 7830-7850 from the west | bus line B, contact (11655,9228): on east through the channel into rdp2 at (13425,9447) | `r4_b0_q` |
| 11147-11167 / 11190-11210 | contact (11155,7882), poly line y 7872-7893 | bus line C, contact (11608,9272): **R7's bit 0** (`mra` run 12; read as the counters' clock line until 2026-12-12) | `r7_b0_q` |
| 11101-11121 / 11145-11165 | contact (11106,8060), poly up to the line y 8005-8025 | bus line G, contact (11655,9402): the **R2 match** line from the right datapath | `h_eq_r2` |

So bits 0 of R4 and R7 and the R2 match (horizontal sync position) are taken west into the bus field
here (corrected 2026-12-23 from the coordinator's entries below: this sentence named the counters' clock line and "a signal on bus line B").

### How it is built (for reading the rest of the block)

- Pull-downs are horizontal poly bands across diffusion; the VSS rail runs over a column of
  that diffusion and contacts it between the bands. The two big NORs use one diffusion
  area x 11140-11497 each, crossed by two bands, so each pull-down is 320-380 px wide.
  The bands are fed at one end and run in loops round the area's edge to reach the far
  columns (one crosses a column diagonally).
- Loads are in the right-hand column, under the two clock metals: a strong load is a
  vertical poly x 11557-11597 over a strip between the node (left) and the VCC strip
  (right); a weak load is a poly plate 90 px long over a 25 px strip. Each load gate is
  tied to its node by a buried contact on a short neck of the node's diffusion.
- The signal metals pass over the big diffusion areas without contact. Between the metals
  the diffusion is open and looks pink (boxes with a heavy outline) or greenish in the
  clean shot; under the metals it is tan. The dark lines between are the margins of the
  metal (tracing guide, trap 2), not layout. Open diffusion was told from open field by the
  chip-2 shots: `tools/classmap.py --open`. (Re-read 2026-12-23 without that tool, R16: section "Run 2".
  The pull-down columns are not only under the rail: they run 20-26 px west of it in the open.)

## Ports

The same ports, one per line, are `ports.d/wl.txt` (written at run 2). All meet a drawn net of another package.

| Name | Layer | Where | Dir | What |
|---|---|---|---|---|
| `rst_cnt` | P | (11040, 7200-7222) | in | band H4's west end: `busl`'s column x 11050 (the reset copy, `eof` run 81) |
| `rst_cnt` | P | (11700, 7200-7222) | out | band H4 on east: `mra`'s row to its reset line x 12902 |
| `rst_cnt` | M | (11383-11405, 6930) | out | the metal north from the pad (11392,7210), to the RA latches' force line |
| `rst_rc` | P | (11700, 7158-7178) | in | band H3 from `mrach`'s channel; its west pad feeds gate a of the step NOR |
| `rc_eq_r7` | P | (11968-11990, 6930) | in | band H1's east end: the poly north of the pad (11978,7000), from R7's comparator (`eof`, piece `h1e`) |
| `rc_eq_r7` | P | (11040, 7960-7982) | out | band H1's line, by the metal x 11104-11122, west into `bw`'s channel (to `tl5`'s latch a) |
| `wl_h0` | P | (11345-11362, 6942) | in | top of band H0's column: the hook into `eof`'s inverter (`wl_h0` = NOT `tc2_sr_q`) |
| `wl_h0` | P | (12360, 6943-6962) | out | band H0's east end, on to the two-inverter unit at the head of the mid-right array |
| `rc0_q_buf` | M | (12276-12294, 7270) | in | band H2 east's pad (12285,7124) on `mra`'s line x 12285 |
| `rc0_q_buf_n` | M | (11080-11100, 6930) | out | inverter I1's output, north (`fld`'s metal) |
| `rc0`, `rc0_n` | P | (11040, 7486-7508), (11040, 7441-7462) | in, out | inverter I2, from and to `fld`'s pads |
| `r4_b0_q` | P | (11040, 7830-7850); (11640,9231) | out; in | metal mD: bus line B to the row into `bw`'s channel |
| `r7_b0_q` | P | (11040, 7872-7893); (11640,9275) | out; in | metal mC: bus line C to the row into `bw`'s channel |
| `h_eq_r2` | P | (11040, 8005-8025); (11640,9405) | out; in | metal mB: bus line G to the row into `bw`'s channel |
| `rc_stepreq_n` | P | (11040, 7915-7937) | in | gate b of the step NOR, from `bw`'s channel (`tla`'s three-input NOR) |
| `rc_ck_s` | P | (11640,9319) | out | line D's contact (11655,9315) on bus line D: the row counter's slave clock |
| `rc_ck_m` | P | (11640, 9351-9369) | out | line E's poly onto bus line E: the row counter's master clock |
| vss | M | (11434-11478, 6930); (11832, 9100-9150) | - | the rail runs on north; its foot joins `mra`'s rail x 11800-11850 |
| vcc | M | (11605-11655, 6930); (11695, 6973-7025) | - | the rail runs on north; its strap east joins `mra`'s chain-column VCC rail |

## Not done

Nothing is undrawn in the block and no item is uncertain. Nothing of R11 is left in this file (run 3). Left, none of it a
connection in doubt:

- **The copy of `wl_ckgen` in the left array** (`trace/ur.txt`, `@inst wl_ckgen -8828,-1171`) sits about 5 px east of
  its photo at the d_buf wire (`tools/wl_open.py 2230 6680 2830 7750`: slivers at x 2541-2549, y 6747-6837 and
  y 7576-7698): the offset is `ur`'s to set (R34's kind).
- Sizes not re-read in run 2, because they lie under metal and R16 is about the open: the loads (under the two clock
  metals and the VCC rail) and the east edges of the pull-down columns under the VSS rail (the clean shot's gate band runs
  to x 11473-11480 where I1, I2 and the NOR are drawn to x 11470).
- Small offsets seen and left: the top of d_buf's column is the line y 7907 (drawn y 7898); Gr's first diagonal is
  about 6 px north of its band's lower edge at x 11270; the diagonals of the three crossing metals are a few px off their
  metal at (11167,8550), (11198-11217, 9225-9250), (11173,9275) (`bw` run 2 saw the same).
- Not checked by the review of run 2 (its own list): the two clock metals' continuity across the edge bars of 14 px or
  less (line E at y 7992-8005, over a tie box, where chip 1 has a blot; no connection hangs on it: the stretches north
  of the contacts end free); the cell's metals at the copy in `ur`.

- Offsets seen in run 3 and left (each inside its contact's drawn box): the contact drawn (11432,8455) has its centre at
  about (11427,8452); the one drawn (11392,7210) at (11393,7215); the thin metal drawn from y 7108 beside the pad
  (11350,7122) has its bright body from y 7122 (bare ground north of it).

Tools: `tools/wl_open.py` (the chip-2 shots' class of every open pixel against the drawn geometry: R16's audit),
`tools/wl_edges.py` (the edge lines along a cut, shot by shot), `tools/wl_net.py` (extraction report restricted to a
box), `tools/wl_px.py` (patch colours in three shots).

## The generator is a cell (2026-11-16)

The left array has a second copy of this clock generator, for its two counters
(`notes/blocks/ur.md`). `trace/wl.txt` therefore defines the devices and internal wires
as the cell `wl_ckgen` (tag `rc` here, `lc` there); the rails, the VCC strip, the two
clock metals, and the pad and metal that bring the step signal are drawn outside the
cell for each copy. The extraction of this block is unchanged.

## Corrections (coordinator, from the handoffs of `busl` run 16, 2026-11-21)

- `rc_eq_r7` ("not identified"): its west end is the data input of `tl5`'s latch a in the top-left logic (`busl`, piece `ha`).

## Corrections (coordinator, from the handoff of `busl` run 19, 2026-11-24)

- Band H4 "comes from the bus field in the west": its west end (11040,7211) is an L corner onto a poly
  column x 11050 north to channel 2's row y 6845, so `rst_cnt` comes through the central datapath's
  channel 2 from the pad (7335,6845) and the left-centre band (firm for the wire; no driver drawn,
  AMB-017).

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- Band H0, "east along y 6943-6962 (into `amr`)", and the port `wl_h0` (12360,6952) `?`: the row does not go into
  `amr`. It runs on east to x 12625 and turns north into a buried contact at the west end of the first gate row of a
  two-inverter unit at the head of the mid-right array (`notes/blocks/eof.md`, "Run 76", piece `hswl3`): `wl_h0_n` = NOT
  `wl_h0`, `hsw_l3` = NOT `wl_h0_n` (firm), the 4-bit counter's line L3. Direction at that port: out of this block.
  `wl_h0` has this one gate in the whole trace and no driver: its other end is the port (11353,6930), going north
  (not followed; whose region the stretch north of y 6900 lies in is to be looked up: `bw`, `amr`).

## Corrections (coordinator, from the handoff of `eof` run 81, 2026-11-30)

- Band H4 ("feed of mra's line x 12902"; the Ports row with direction "?"; the correction after `busl` run 19, "no
  driver drawn, AMB-017"): the driver is drawn (`eof` run 81, piece `gab`): gate 9 of the left-centre gate column,
  `rst_cnt` = NOT `lc1_w7990` (firm), the reset buffered. So H4 comes in from the west at (11040,7211) (`in`), and
  its branch north at (11390,6930) goes to the RA latches' force line. The band carries a copy of the reset, low
  outside it: it is not a per-character transfer line, and the pass transistor that it gates
  in the nineteen bits of the mid-right array (between `_m` and the cell's node b, which is vss: `mra` run 7,
  2026-12-10) conducts only in reset. AMB-017 is resolved.

## Corrections (coordinator, from the handoff of `eof` run 86, 2026-12-01)

- Band H1's east end ("a poly going north"; "not followed: amr") and the lines on band H1 ("not identified"; the
  Ports row with direction "?"): **band H1's line is R7's match, `rc_eq_r7`** (`eof` run 86, piece `h1e`; review round
  103; firm). The poly north of the east pad does not go into `amr`: it runs up as a column x 11976-11992 to a
  corner (11984,6824) and east as one row y 6814-6834 onto `rdp1`'s row from R7's comparator. So H1 comes in from
  the east and its west end is the data of `tl5`'s latch a. The band's own name (h1) was an alias until the refresh
  of 2026-12-01 renamed it. `wl_h0`'s source, north of this block's port (11353,6930), is still open.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- Band H0 (the table row, the port row and the dated paragraphs that say "turns north in poly at x 11345-11362,
  leaves at y 6930", the port `wl_h0` (11353,6930), "no driver"): superseded by `eof` run 104. The column ends at
  y 6942 and hooks east (y 6946-6963) into the buried-contact box (11374-11404, 6940-6966) of an inverter that `eof`
  draws: **`wl_h0` = NOT `tc2_sr_q`** (firm). The band has its driver and one load (run 76's inverter at
  (12360,6952)). `trace/wl.txt` was corrected by that run (commit e66d5425): `P 11345,6930:11362,7048` ->
  `P 11345,6942:11362,7048` (the 12 px over field had joined the inverter's input to its output once its input wire
  was drawn); nothing else of `wl` changed.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- The wire this file calls `ck_a` from the counters to the top-centre logic is **`r7_b0_q`** (`mra` run 12, review round 11: bus lines B and C of the channel below row r3 step one track under the vss rail; `notes/blocks/mra.md`, "Run 12", U). It has gates and no driver in the trace. Line 117 (bus line C, contact (11608,9272)), the
  sentence after the table and the port (11040,7882) are its. The comment in `trace/wl.txt` is corrected.
- `cnt_la_a` (old name) (H2 east, inverter I1's input) has its driver: it is `rc0_q_buf`, by an arm at the top of row r10 (`mra` run 9, R8), so `cnt_la_a_n` = NOT
  `rc0_q_buf`. Its bottom end is that arm; what runs on to y 16942 is two other pieces, unconnected.
- The VCC rail x 11605-11655 (`M 11630,6930 y7895 w=50`) takes a strap from the east at y 6973-7025, the north end of `mra`'s
  chain-column VCC rail (`mra` run 13, drawn there to x 11690).
- Not drawn: bus line D's contact at about (11656,9317) and G's west end (row `bw` (continue)). The bus lines' west ends under the rails
  x 11560-11700 are to be re-read (R74).

## Corrections (coordinator, from the handoffs of 2026-12-22)

- "Not drawn: bus line D's contact at about (11656,9317) and G's west end": both are drawn (`trace/wl.txt` and `trace/mra.txt`; `bw` run 2).
- Geometry, not changed (`bw` run 2; same ends, no connection in doubt): `rc_eq_r7`'s metal from the pad (11155,7078) to `C 11107,7972` is x 11108-11117 between y 7285 and
  y 7960, drawn x 11090-11110; the five row ends at x 11040 are 2-6 px north of the rows (centres y 7844, 7888, 7931, 7975, 8017); staircase diagonals a few px off their
  metal at (11167,8550), (11198-11217, 9225-9250), (11173,9275).

## Run 2 (2026-12-23): the open areas re-read in the chip-2 shots (R16), and what that found

The block had been read on 2026-11-15 with `tools/classmap.py --open` deciding diffusion against field between the
metals. Run 2 made the same decision from the two chip-2 shots directly and compared it with the drawn geometry.

**Method.** `tools/wl_open.py X0 Y0 X1 Y1 [--cal] [--map 4]` classes every pixel that has no metal within 9 px, from
the chip-2 metal shot and the chip-2 stripped shot: poly is orange (metal-shot blue under 73), diffusion has red over
green by 34-44 in the metal shot and 7-37 in the stripped shot (their sum s 42 or more), field 22-28 and about 0 (s 34 or
less). Calibrated on the column x 11245 (`tools/t.sh wl px.py col 11245 8150 8625 3 metal,acid,acid1b`) and by `--cal`
(drawn diffusion s median 54, drawn poly 78, undrawn ground 25). It lists the groups where the photos and the trace
differ and prints the class map. `tools/t.sh wl wl_edges.py row|col ...` prints the edge lines along a cut in each shot.

**The two drivers and `rc_step_n` (y 8150-8620): as drawn.** `tools/wl_open.py 11090 8150 11500 8620 --map 4`: in the
open gaps x 11222-11266, 11310-11314, 11358-11362 and 11406-11426 the rows are, north to south: D driver VSS (y 8182-8204),
Gs (its diagonal at y 8198-8262), node D (8226-8270), Gt (8282-8298), VSS (8310-8318); field (8330-8342); Gp (8358-8370),
which lies over field west of x 11392 (field on both flanks) and is a channel in the strip x 11392-11437 (diffusion on
both flanks); field (8386-8418); E driver VSS (8438-8470), Gq (8482-8498), node E (8514-8538), Gr, VSS (8558-8602). The
groups the tool lists there are slivers 2-9 px wide along edge lines (the 4 px beside a line class as field or poly).

**Six pull-down columns are wider than drawn** (geometry; the transistors and their nets are the same). The columns
"under the VSS rail" run west of the rail (its edge line x 11433-11435) in the open, and the gate rows cross them there:

| Pull-down | Gate row | West edge of the column, chip 2 / chip 1 metal shot | Drawn before | W before, now |
|---|---|---|---|---|
| I1 (`rc0_q_buf_n`) | y 7308-7330 | 11408 / 11407 (`wl_edges.py row 7319 11380 11505`); corner y 7292 | 11428 | 42, 63 |
| I2 (`rc0_n`) | y 7486-7508 | 11407 / 11408; corner y 7529 | 11428 | 42, 63 |
| step NOR, gates a and b | y 7700-7722, 7790-7812 | 11408 / 11408 on both rows; corners y 7679 and y 7837 | 11426 | 44, 63 |
| `rc_ck_s_dly` (d_buf) | y 7937-7958 | 11414 / 11414; from the line y 7908 to y 8018 | 11428 | 64, 78 |
| `rc_ck_m_dly` (e_buf) | y 8815-8842 | 11414 / 11414; from y 8763 to y 8873 | 11428 | 64, 78 |
| `rc_step_n` (pb) | y 8350-8372 | the node's edge line x 11389-11391 in three shots (`row 8392`) | 11400 | 62, 70 |

Down the strip (`wl_edges.py col 11419 ...`, `col 11423 ...`) each column reads line, diffusion, line, poly, line,
diffusion, line in the chip-2 metal shot, chip 1's and the chip-2 stripped shot alike. `rc_ck_s_n`'s and `rc_ck_m_n`'s
pull-downs (gate rows y 8135-8160 and y 8621-8643) are as drawn: there the poly has a rounded west end at x 11406-11412
with field north of it at x 11400-11428, and the column stays under the rail. The copy in the left array has the same
edges (rows y 6776 and y 7657: lines at x 2585 = 11413; `col 2595`; `row 7221`: x 2563 = 11391). Views `v_i1.png`,
`v_nor.png`, `v_dbufw.png`, `v_en.png`, `v_dn.png`, `v_pb.png`; overlays `o_i12.png`, `o_nor.png`, `o_two.png`, `o_two2.png`.

**The two clock metals run on north of their contacts** (undrawn metal, no connection). Line E's metal (x 11558-11582)
was drawn from y 9072 to its contact (11567,8622), and line D's (x 11515-11537) from y 9024 to its contact (11517,8150).
Both run on north over the loads to rounded ends at y 7878, in both metal shots (`v_stub.png`, `v_stub2.png`,
`v_stub3.png`): `tools/t.sh wl tl3_thin.py 11556 11579 7870 8612 --thr 176 --min 8` has only bars of 8-14 px (the edges
beneath), `11513 11532 7870 8140` bars of 8-13 px. No contact on the added stretches: `tools/t.sh wl tl5_tracks.py v
11566 7860 8640` and `v 11522 7860 8170` find a green hole only at the two drawn contacts (red minus green 0 at y 8624,
-10 at y 8154; the other candidates, y 7999, 8017 and 7925, are 12-19, tan strips under the metal), and the tops have no
ring and no pad. Drawn to y 7880; no trace file had metal at (11566,8300), (11566,7950) or (11522,8000).

**Two more metals.** `rc_eq_r7`'s metal from band H1's pad lay 12 px off below its jog: the jog is y 7272-7290 and the
lower leg x 11104-11122 (`px.py row 7600 11085 11130 2 metal,metal1,acid1b`; `v_jog.png`, `v_r7end.png`), drawn x
11090-11110 (`bw` run 2 had seen it). The VCC rail's strap east at y 6973-7025 was undrawn between the rail (x 11655)
and `mra`'s piece (from x 11690): drawn (`v_strap.png`). Found with `tools/busl_mdrawn.py` on twenty rows (y 6960 to
9420, x 11040-11700) and twelve columns (x 11060 to 11680, y 6930-9450): nothing else undrawn.

**Connections unchanged**: `tools/t.sh wl sameconn.py e324075d` and `.venv/bin/python tools/sameconn.py e324075d` both
end `connections identical`.

**R74, this block's part: as drawn.** The bus lines' west ends (x 11560-11780, y 9190-9430) have no rail over them: each
of the five rows runs in the open, straight from this block's pad or corner onto `mra`'s row (`v_bus.png`;
`wl_edges.py col 11690|11740|11780 9190 9430`: rows between the lines y 9219/9241, 9263/9285, 9306/9328, 9349/9372,
9393/9415 at all three cuts in both chips). The step of lines B and C is under `mra`'s rail further east (`mra` run 12).

**R75, the copy of `wl_ckgen` in the left array: as drawn.** The diffusions the cell ends at its edge end at the copy as
at the master, with field beyond: the two areas' west end (the clean shot's line at x 11138 = 2310, pink west of it and
tan east, rows y 8250, 8455, 8520 and y 7079, 7284, 7349), the top of d_buf's column (line y 7907 = 6735, grey-khaki
field north of it under the rail) and the bottom of e_buf's (line y 8875 = 7706). `v_copy.png`.

## Run 3 (2026-12-24): re-read item R11, the four contacts that two metal items touch

Re-read item R11 (trap 16: a metal that runs up to a pad's ring is not thereby on the pad) for this file.
`.venv/bin/python tools/padjoin.py --file wl` lists four contacts of this file that one metal item covers and another only
grazes, and two of them again at the cell's copy in `trace/ur.txt`. Each was measured in both metal shots and the stripped
shots, and five views were made (3-3.5x in three shots: `r11_A.png`, `r11_B.png`, `r11_CD.png`, `r11_Aur.png`,
`r11_Bur.png` in `cache/scratch/wl/`). Five pieces, one batch. **All are as drawn; no connection changes and no geometry
changed** by the tracing; the review (round 2) then moved one metal 4 px onto its body (piece C), geometry only.

Commands, all run in the working tree: `tools/t.sh wl px.py row|col|pt ...`, `tools/t.sh wl textmap.py X0 Y0 X1 Y1 2`,
`.venv/bin/python tools/tl5_tracks.py v X Y0 Y1`, `tools/t.sh wl follow.py X Y N|S`. Numbers are red/green/blue, chip 2's
metal shot first, then chip 1's.

### Piece A: the VSS rail's tab over the contact (11432,8455) (cell `wl_ckgen`; as drawn)

The two items are the rail (`M 11462,7890 y9125 x11832 w=50`, x 11437-11487) and the tab (`M 11416,8428:11445,8482`). The
question is whether the tab is the rail's own metal or a pad of its own that the rail passes.

- The contact (`px.py row 8452 11404 11470 2 metal,metal1`): bright centre x 11422-11432 (172-214 / 132-183), west ring
  x 11412-11418 (67-88 / 57-87), bare ground west of x 11410. East of the centre one dip of 8 px, x 11436-11442
  (85-112 / 71-115), then the rail's body from x 11446 (212-227 / 187-204).
- That dip is the hole's east wall, not a gap: it lies as far east of the centre (11427) as the west ring lies west of it,
  and it exists only on the hole's rows, y 8444-8464 (`textmap.py 11390 8410 11500 8500 2`). On the tab's rows north and
  south of the hole the same columns are bright metal without a break from the tab into the rail: row y 8436, x 11436-11446
  163-213 / 191-212; row y 8468, x 11438-11454 181-232 / 154-224 (`px.py row 8436 ...`, `row 8468 ...`).
- The tab's outline: the metal's west edge is at x 11436 north of y 8426 and at x 11412-11416 on y 8430-8482 (view; text map),
  one outline with the rail's.
- It is a contact: two pits on the cream land in the clean shot (view), ring and bright centre in both metal shots.

### Piece B: the pad (11356,8036) of `d_buf` and the metal x 11325-11347 (cell `wl_ckgen`; as drawn)

The two items are the pad's rectangle (11333-11378, 8018-8062) and the line `M 11336,8674 y8030 w=22`. The question is
whether the line that comes up from the south ends on the pad or stops short of it or passes it.

- The line's body is x 11330-11344 south of y 8070 (`px.py col 11338 8026 8084 2 metal,metal1`: 178-224 / 176-230 from
  y 8070).
- Between the body and the pad there is one dark bar of 6-8 px, y 8062-8068 (minimum 76 / 46 on x 11338; 72 / 49 on
  x 11342), and north of it bright metal again, y 8052-8060 on x 11338-11346 (x 11342: 181-236 / 174-209), which runs
  into the ring of the hole (centre x 11346-11358, y 8032-8044 in chip 2). The bar lies on the south edge of the node's
  diffusion box under the pad (`D 11330,8016:11384,8066`): an edge underneath (trap 3), as long as an edge line. A line
  that stopped short would leave a gap of the layout's spacing (20 px or more) with bare ground's colour in it (chip 2
  about 150-170 in red here); trap 16 (b) found 24 px where a line passed.
- Nothing runs on: north of the pad's ring (y under 8016) the line's columns are bare ground in both chips (text map
  `textmap.py 11300 7990 11400 8110 2`: `A` in chip 2, `8` in chip 1, on every row y 7990-8008), and nothing bright leaves
  the pad east or west (view).
- It is a contact: pits in the clean shot's cream land, dark and near neutral on x 11346-11350 of the row y 8038 there
  (99-113 / 90-101 / 79) and green over red in chip 1's fringed shot on the same pixels (75 / 97-99 / 64-75;
  `px.py row 8038 11340 11366 2 acid1b,acid1`).

`tools/follow.py` does not see this line ("no metal at the start point" from (11337,8300); trap 19), and
`tl5_tracks.py v 11337 8000 8680` fails on y 8000-8069 because the metal north of the bar lies 4-8 px east of the body's
centre line; the columns x 11338-11346 above are what was read.

### Piece C: the contact (11392,7210) on band H4's pad and the metal north of it (as drawn; one metal in two files)

The two items are this file's `M 11390,7224 y6930 w=22` (as it was read; `M 11394,...` since the review) and `ral`'s `M 11242,4284 y5612 x11396 y7210 w=12`: one metal
drawn by two files.

- One line and no second: across it at y 7150 (`px.py row 7150 11366 11416 2 metal,metal1`) bare ground to x 11380
  (156-161 / 152-162), one edge line at x 11384, the body x 11388-11400 (168-216) in chip 2 and x 11390-11402 (188-215)
  in chip 1, one edge line at x 11406, bare ground from x 11412. The same at y 6960 and y 7090.
- The line ends on the pad (`px.py col 11394 7140 7240 2 metal,metal1`; `tl5_tracks.py v 11394 7100 7250`): bright to
  y 7192, a ring of 17 px (y 7193-7210), the bright centre y 7211-7218 (194-209 / 197-204), a ring of 16 px (y 7219-7235),
  bare ground from y 7236. The ring where the line arrives is as long as the ring on the free side. Other dark stretches
  north of it are 8-10 px each, where bands H2 and H3 cross under the line.
- `tools/t.sh wl follow.py 11394 7000 S`: "end 11394,7218 (no metal for 24 px beyond; 242 px followed)": the pad's centre.
- It is a contact: a green hole in the clean shot on the centre (136-156 / 162-170 / 88-99 on y 7216-7218 of x 11394;
  `tl5_tracks.py`: 14 px, red minus green -27), in the widened pad of the band.
- All round the pad: west and east the band's own poly (orange, 139-156 / 110-118 / 56-61 in chip 2 on the row y 7210),
  south bare ground.

### Piece D: the pad (11350,7122) of band H2b and the thin metal x 11315-11337 (as drawn)

The two items are the pad's rectangle (11333-11368, 7108-7136) and the line `M 11326,7108 y7332 w=22`, which goes south to
the gate pad of inverter I1. The question is whether the line hangs from the pad or only stands beside it.

- The contact (`px.py row 7126 11340 11376 2 metal,metal1`): bright centre x 11346-11356 (190-221 / 154-201), east ring
  x 11358-11368 (54-74), then the band's poly.
- West of the centre there is one dip of about 6 px (x 11338-11343: 53-70 / 43-51 on the row y 7122; 49-73 / 53-69 on
  y 7134), and then the line's body at once (x 11322-11334: 182-204 / 180-197 on y 7134). That is narrower than the ring
  on the pad's free side (10-12 px) and has no room for a ring, a gap and a line's edge.
- The line begins here and nowhere else: its bright body starts at y 7122-7124 (`px.py col 11326 7084 7130 2
  metal,metal1,acid1b`; `tl5_tracks.py v 11328 7100 7340`: no metal y 7100-7124), bare ground north of it (148-167 / 141-145
  / 82-92 on y 7102-7112), and the clean shot under its top is pink without a hole (168-199 / 113-123 / 119-131 on
  y 7116-7130): the line has no contact of its own at this end, so it ends on the pad or on nothing (traps 12, 14).
- `tools/t.sh wl follow.py 11328 7250 N`: "end 11331,7124": level with the pad's centre.
- It is a contact: the hole is green over red in chip 1's fringed shot on x 11340-11358 (149-168 / 164-193 / 61-106) and
  greenish to neutral in the clean shot (157-167 / 140-164 / 85-99; `px.py row 7126 11336 11366 2 acid1b,acid1`).

### Piece E: the cell's two contacts at its copy in `trace/ur.txt` (as drawn)

`@inst wl_ckgen -8828,-1171` puts pieces A and B at (2604,7284) and (2528,6865); the rail there is `ur`'s
(`M` x 2609-2659). Views `r11_Aur.png` and `r11_Bur.png` (3.5x, three shots) show the same picture as at the master: the
rail bulges west round the ring of the contact, with no dark line between tab and rail north or south of the hole, and
a pit on the cream land; the line from the south enters the pad's south-west corner across one thin bar, and
the pad's outline and the line's are one outline. Read on views only, not profiled.

## Ambiguities

None open. One reading to know of, as drawn since 2026-11-15 and not changed: **the three node boxes west of the rail**
(I1's (11375-11402, 7339-7372), I2's (11375-11402, 7440-7474), the step NOR's (11380-11407, 7740-7774)) join the column
by one dark band of 10-12 px between the box's bright centre and the column's diffusion, where the box's east ring line
and the column's edge line coincide; no field is seen in it at 1 px (`tools/t.sh wl px.py row 7758 11394 11416 1
acid1,acid,metal,metal1`: red under 100 on x 11400-11410 in the chip-2 metal shot, one minimum; chip 1's fringed shot red
over green by 40-50 on x 11405-11409; the control `row 7690`, the same column's edge against field, is one line of 7 px
at x 11404-11410; `row 7352` and `row 7460` for I1 and I2). By trap 42 that is a join, and each box's poly is the
gate's only way out (the metal from the NOR's box feeds Gp and Gt). The review of run 2 read I1's and the NOR's at 5x
and lists the band as the one thing these joins rest on.

## Review

**Round 1: full review of run 2's batch** (2026-12-23; one fresh reviewer on Fable; commit d7d74217; the block's first
independent review). Pieces: `open` (the two drivers and `rc_step_n` in the open gaps), `cols` (the six widened
pull-down columns and the two left alone), `metals` (the clock metals north of their contacts, `rc_eq_r7`'s leg, the VCC
strap), `bus` (the five bus rows' west ends, R74) and `copy` (the copy of `wl_ckgen` in `trace/ur.txt`, R75). Told to
suspect: whether each widened strip is one diffusion with its column or a separate feature behind the line at x 11433,
and its corners; a widened rectangle touching a node box; the two output wires called diffusion; a contact or a break on
the added stretches of the clock metals (candidates (11566,7999), (11566,8017), (11522,7925)); the areas' west ends, Gp's
flanks and where its channel begins, the Gs diagonal; mC's pad and the rows' contacts. It used `tools/px.py`,
`tools/textmap.py`, `tools/wl_edges.py`, views at 4-5x in two to four shots (`cache/scratch/wl/review-1/`), the copy with
every file loaded, and `tools/sameconn.py e324075d`.

Found correct: all six strips are diffusion in one piece with the column (chip-2 shots plain from the edge line to the
rail's; the clean shot tan from x 11428-11431 with no line at x 11433, where control rows beyond the corners have one);
the corners; field against the poly west of the rail at the two unwidened gates; both output wires diffusion (chip-2
blue 82-88, chip-1 green 97-123), open into their boxes and the column; no hole under line E from y 7878 to 8608 or line
D from 7878 to 8136, the candidates solid in all three stripped shots against the real contacts, the tops rounded with
no pad; `rc_eq_r7`'s metal and jog, no contact at its five poly crossings, 50 px of open poly between its end and mB's
metal; the strap; the rows of `open`, field on both flanks of Gp west of x 11390, the areas' west ends at x 11138, the
free ends at x 11120, 11106, 11120, no hole under any crossing metal; `bus`: four holes on the stated rows, none at the
crossings, rows straight to x 11780; `copy`: the same edges (x 2584, 2561), field past y 6735 and 7705 and west of x 2307.

Findings, all geometry only, all confirmed and fixed (commit after d7d74217):

| # | Finding | Checked here | Fix |
|---|---|---|---|
| 1 | The VSS land north of Gp (`D 11368,8300:11462,8348`): its south-west corner (x 11368-11390, y 8326-8348) is field | `wl_edges.py col 11379 8290 8352`: tan y 8304-8322, line 8327, pink below; `row 8336`: pink x 11369-11383, line 11388, tan from 11392 | the land drawn as an L |
| 2 | The step NOR's node box drawn 12 px east of its ring (x 11378-11409, centre 11384-11397) | `wl_edges.py row 7755 11360 11435`: lines at x 11382 and 11404-11406 in three shots | box, tab and poly end moved |
| 3 | Gs's first diagonal drawn 8-16 px south | `wl_edges.py col` at x 11238, 11254, 11270: lines y 8189/8224, 8201/8240, 8216/8257 | polygon redrawn |
| 4 | The clock metals and their poly columns drawn 4-12 px west: E's metal x 11559-11581, D's 11515-11538; the columns x 11519-11541 and 11562-11585 | `wl_edges.py row` 7900, 8700, 8950 (lines 11515/11537 and 11558/11581), 9195, 9250 (11518/11541, 11561/11585); `f_both.png` | metals to x 11526 and 11570, columns to x 11530 and 11573, D's two pads drawn, E's contact to (11567,9057) |
| 5 | The two unwidened gates' west ends at x 11412 and 11410, drawn 11400 and 11405 | `wl_edges.py row 8147`, `row 8632` | poly ends moved |

Overlay of the fixes: `g_all.png`. Not checked by the reviewer: under Not done.

Connections before and after the fixes:
`tools/t.sh wl sameconn.py d7d74217` ends `connections identical`;
`.venv/bin/python tools/sameconn.py d7d74217` ends `connections identical`.

Round 1 (at d7d74217): no findings that change a connection.

**Round 2: full review of run 3's batch** (2026-12-24; one fresh reviewer on Fable; commit e28d0a41). Pieces A-E of
section "Run 3": the four contacts of this file that `tools/padjoin.py` lists and the cell's two at its copy in
`trace/ur.txt` (R11). Told to suspect: at D the 6 px stripe between the pad's centre and the line (the hole's wall, or a
gap beside a passing line), and where the line's north end lies; at B the 6-8 px bar between the line and the pad; at A
the 8 px stripe between the contact and the rail's body; at C two parallel metals, and whether the line arrives; at all
of them whether the contact is real and whether anything undrawn reaches the pad. It used `tools/px.py`,
`tools/textmap.py`, `tools/follow.py --gap 16`, and 17 views at 4.5x in up to four shots
(`cache/scratch/wl/review-2/`), the copy with every file loaded.

Found correct: D, the stripe is 6 px with full-bright metal on both sides, against 10-11 px for the pad's east ring and
14 px for the same line's ring at its south pad; the line's north end at y 7120-7124 with field north and west and no
hole under it; the follower ends at (11331,7124). B, the bar is 6-7 px on the diffusion box's south outline, full-bright
metal inside the pad's frame north of it, nothing leaving north, east or west; pits in the clean shot and a pitted box
in chip 2's stripped shot. A, the stripe only on y 8444-8464, bright across on the rows y 8435 and 8470 in both chips;
the dark line x 11458-11465 inside the rail is the drawn poly's west edge (y 8412-8500 only); two pits. C, one body
x 11386-11404 on rows y 7000-7190 with field either side, bright to y 7192, rings of 17 and 14 px, green hole, field
south; the dim stretch y 6938-6966 on the centre line is not a break (column x 11391 reads 194-211 in chip 2). E, the
same at both places (B's copy: bright y 6884-6889, bar 6893-6896, body from 6899; A's copy: stripe 6 px at x 2610-2615).

Finding, geometry only, confirmed and fixed (commit after e28d0a41):

| # | Finding | Checked here | Fix |
|---|---|---|---|
| 1 | The metal into the pad (11392,7210) is drawn x 11379-11401; its body is centred at about x 11395 | `px.py row 7150 11366 11416 2 metal,metal1`: edge lines at x 11384 and 11406 (run 3 had it under Not done) | `M 11394,7224 y6930 w=22`; the port `rst_cnt` to x 11383-11405 |

Not checked by the reviewer (its own list): chip 1's fringed stripped shot; `tools/opendiff.py`; poly and diffusion
beyond the pads' surroundings (the dark bar x 11398-11405 west of A's tab, taken as a margin bar); it read the guide's
sections 1-4 in part (traps 1-22, 25-26, 30-33, 45-47).

Connections before and after the fix:
`tools/t.sh wl sameconn.py e28d0a41` ends `connections identical`;
`.venv/bin/python tools/sameconn.py e28d0a41` ends `connections identical`.

Round 2 (at e28d0a41): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-24)

- Run 3, piece E (the copy's tab at (2604,7284), read there on views only): profiled in `ur` run 7 (piece E) and as drawn. The two dark lines
  at x ~2631 and x ~2641 on the tab's rows are the diffusion box's east outline and the poly column's west edge under the rail, which is one
  metal 46-50 px wide.
