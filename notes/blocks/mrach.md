# mrach: wiring channel right of the counters (x 13040-13425, y 7130-14700)

## Status

Wiring only, no transistor, no `?` item (`trace/mrach.txt`, traced 2026-11-15 in the serial session; geometry
not changed since). Every wire of the channel is drawn and every one of its 53 ends is joined to a neighbour's
drawn wire on a named net (`tools/openports.py --prefix mrach`, 2026-12-24: 53 joined, 0 open ends; the ports are
`ports.d/mrach.txt`). Nothing is undrawn: seventeen cuts across x 13040-13430 (`tools/busl_mdrawn.py h`, y 7150 to
14680) find no metal that no file draws. Run 2 (2026-12-24 18:06 -0600; re-read item R15) brought these notes up
to what the later packages drew (`hcj`, `ucz`, `rdp1`, `rdp2`, `eof`, `mra`), wrote the ports file, and had the
package reviewed against the photos for the first time (Review).

## Not done

Nothing in x 13040-13425, y 7130-14700 is left to draw.

- R74 (rows drawn straight under a supply rail of 40 px or more) has no place inside this channel: the widest
  metal on the seventeen cuts of Status is 21 px (the 45 px at y 12700 is the staircase's arm, T4 stepping onto
  T3). The rails the rows come out from under (x 12936-13040) are `mra`'s, whose rows end at x 13052; this file's
  rows begin at x 13045 (lines A, B, F at x 13030).
- The lower channel, y 14700-17100, is `bd1`'s (re-read item R1 there).

## History

Traced 2026-11-15 (serial session). File `trace/mrach.txt`; no transistors, wiring only.
With it the full extraction closed fourteen joins between the counters (`mra`), the right
datapath (`rdp2`, `rdp3`) and the strobe channel (`bd1`) by geometry alone.

## How it is built

- Seven metal tracks T0..T6 at x 13087 + 43.4 k, 20 wide. T6 is the right datapath's L0.
- **Poly runs hidden under the metal tracks**, in places for 400-800 px. The chip-2 metal
  shot shows nothing of it; the clean shot shows it as salmon on the pink of the track.
  Any channel like this one has to be read in the clean shot.
- At y 12606-12796 the tracks T2..T6 from the north each step one place west; T1 from the
  north ends on a contact and T6 to the south starts on one (a poly link joins them).
- Views: `chb0..chb4.png` (clean, 1.7x, `tools/strips.py`), `chan0..chan3.png` (metal,
  1.6x), `r0top.png`, `r0top_b.png`, `stair.png`; overlays `chk0.png`, `chk1.png`.

## Tracks, north to south

| Track | Piece | Net | Ends |
|---|---|---|---|
| T0 | y 7130-8727 | `hsw0` | leaves north (on in `trace/rdp1.txt`); contact (13087,8711) on r3's line |
| T0 | y 8822-14690 | `wr_r6` | contact (13086,8836), poly diagonal and north beside T5, leaves east at (13425,8299) = rdp2's RF strobe: **RF is R6**; south = bd1's k0 |
| T1 | y 7130-7380 | `hsw2` | leaves north; contact (13129,7365), poly west and south under T0 to r1's line (y 7748-7769) |
| T1 | y 7417-12586 | `rst_rc` | contact (13129,7431) on the poly from the band above r0; contact (13130,12570), poly south under T1 and east along y 12830 to rdp3's pad under T6 |
| T2 | y 7130-12616, then T1 to 14690 | `wr_r5` | leaves north (on in `trace/rdp1.txt`); bd1's k1 |
| T3 | y 7130-7489 | `hsw1` | leaves north; contact (13215,7474), poly west and south under T2 to r2's line (y 8225-8246) |
| T3 | y 7527-12659, then T2 | `wr_r7` | contact (13217,7541), poly leaves east at (13425,7541) (into rdp1: R7's strobe); bd1's k2 |
| T4 | y 7130-7293 | `hsw3` | leaves north; contact (13259,7278) on r0's line |
| T4 | from x 13327 north, step at y 7368, y to 12707, then T3 | `wr_r3` | leaves north on x 13327 (on in `trace/rdp1.txt`, to R3's latches: `rdp1.md`); bd1's k3 |
| T5 | y 7571-12745, then T4 | `rc_eq_r6` | contact (13300,7585), poly leaves east at (13425,7585) (into rdp1) |
| T6 | y 9346-9678 | `rc_eq_r4` | R4's match: from the east at (13425,8343), poly south in the open strip x 13334, contacts (13348,9360) and (13349,9663), poly east again at y 9663 and on in `trace/eof.txt` (piece `r4`) to `bd1`'s latch |
| T6 | y 9822-12789, then T5 | `h_eq_r0half` | rdp2's and rdp3's L0; bd1's k5 |
| T6 | y 12816-14690 | `rst_rc` | rdp3's pad and contact (13346,12829), its metal to y 13480, this file's from y 13475; bd1's k6 |

So the four outputs of the 4-bit counter (rows r0-r3: `hsw3`, `hsw2`, `hsw1`, `hsw0`, the horizontal sync
width counter) and the strobes of R3 and R5 leave the channel **northwards**, where `trace/rdp1.txt` draws them
on; the band of `rst_rc` above r0 goes west across the array to `wl`'s band H3 (its pad (11240,7168) feeds the
row counter's step NOR). Which way each signal runs (the strobes and `rst_rc` come up from `bd1`, the match
lines go down to it) is in the Ports table.

## Counter outputs (`n1` = master output of each bit)

| Row | Leaves the channel | Goes to |
|---|---|---|
| r0, r1, r2, r3 | north on T4, T1, T3, T0 | `hsw3`, `hsw2`, `hsw1`, `hsw0`: on north in `trace/rdp1.txt` |
| r4 | east at (13425,9748), after a diagonal | `rc6`: drawn on by `ucz` (its track 6): row y 9750 to the pad and contact (13652,9750), metal north on x 13650 to (13647,9445); that metal is `rc6`'s own, not a piece of L7 |
| r5 | steps up 43 px at x 13157, east at (13425,9884) | `rc5`: drawn on by `ucz` (track 5): row y 9881 to the pad and contact (14062,9881), metal north on x 14062 |
| r6 | diagonal north-east, north on x 13331, diagonal, east at (13425,9963) | `rc4`: drawn on by `ucz` (track 4): row y 9966 to the pad and contact (14109,9966), metal north on x 14105 |
| r7 | east at y 10957-10978 | `rc3`: L8 north |
| r8 | east at y 11435-11456 | `rc2`: L6 north |
| r9 | east at y 11912-11933 | `rc1`: L5 north |
| r10 | east at y 12389-12410 | `rc0`: L4 north |
| r11 | north at the cell's edge, east at y 12995-13013 | `hc7` |
| r12 | north beside T0, east at y 13408-13425 | `hc6` |
| r13 | north beside T0, east at (13425,13893) | `hc5`: drawn on by `hcj`: poly along y 13884-13902 under L2..L9 to the pad and contact (13782,13893), metal north on x 13782 (L10) to rdp3's c line of slice s6 |
| r14 | diagonal up to the east, (13425,14212) | `hc4`: drawn on by `hcj`: poly north-east to x 13612, east along y 14014-14035 to the pad and contact (14105,14022), metal north on x 14108 to rdp3's c line of slice s5 |
| r15, r16, r18 | (not in this channel: bd1's k14, k9, k17) | `hc3`, `hc2`, `hc0`: rdp3's c lines of slices s4, s3, s1, joined by `hcj` |
| r17 | (not in this channel) | `hc1`: found and joined by `hcj`: the row's poly end at x 13053 east along y 15964-15986, north-east to bd1's pad (13608,15608), bd1's track k11, L5 to rdp3's c line of slice s2 |

**The 8-bit counter (rows r11-r18) is the horizontal character counter**: its master
outputs are the `c` lines that the R0, R1 and R2 comparators use. Bit order (carry enters
at r18): bit 0 = r18 = slice s1, bit 1 = r17 = s2 (by `hcj`'s drawn route), bit 2 = r16 = s3, bit 3 =
r15 = s4, bit 4 = r14 = s5, bit 5 = r13 = s6, bit 6 = r12 = s7, bit 7 = r11 = s0. So in
the right datapath slices s1..s7 are bits 0..6 and s0 is bit 7, which is what rdp2's
"c against R0 shifted by one slice" comparator needs to be a compare with R0/2.

The 7-bit counter (rows r4-r10, carry in at r10) goes to the upper array of the right
datapath, which compares it with R4 and R6: the character-row counter.

## Other lines through the channel

| Line | Path | What |
|---|---|---|
| "A" | from (13030,9187) by a staircase to (13425,9406) | `r4_b0_q`, R4's bit 0: from `rdp2` (piece `cb`) west into the channel between r3 and r4 (`mra` run 12) |
| "B" | from (13030,9231), south in the open strip, staircase, to (13425,9447) | `r7_b0_q`, R7's bit 0: from `rdp2`'s piece `cc` west |
| "F" | from (13425,9707) by a diagonal to (13030,9381) and on west | the R2 match line `h_eq_r2`, from L3's contact (13475,9705); the 50 px between x 13425 and the contact are drawn (`trace/ucz.txt` is the neighbour `tools/openports.py` names there) |

## Ports

`ports.d/mrach.txt` (53 lines, written 2026-12-24) is the table; in short, with what `tools/openports.py` finds
beyond each end:

| Edge | Ends | On in |
|---|---|---|
| north, y 7130 | metal: `hsw0` (x 13087), `hsw2` (13130), `wr_r5` (13174), `hsw1` (13217), `hsw3` (13261), `wr_r3` (13327) | `rdp1` |
| south, y 14695 | metal: `wr_r6`, `wr_r5`, `wr_r7`, `wr_r3`, `rc_eq_r6`, `h_eq_r0half`, `rst_rc` on x 13087, 13131, 13174, 13218, 13261, 13306, 13348 | `bd1` (k0..k6) |
| inside | metal: `h_eq_r0half` from (13306,12845), `rst_rc` from (13348,13475) | `rdp3`'s pieces of the same tracks |
| west, x 13045 | poly: `hsw3`..`hsw0` (y 7281, 7758, 8235, 8712), `rc6`..`rc0` (y 9451, 9927, 10405, 10967, 11445, 11922, 12399), `hc7`..`hc4` (y 13050, 13528, 14004, 14481); at x 13030 `r4_b0_q` (y 9187), `r7_b0_q` (9231), `h_eq_r2` (9381); `rst_rc`'s band to (11690,7170) | `mra`; `wl` (band H3) |
| east, x 13425 | poly: `wr_r7` (y 7541), `rc_eq_r6` (7585) | `rdp1` |
| | `wr_r6` (8299), `rc_eq_r4` (8343), `r4_b0_q` (9406), `r7_b0_q` (9447) | `rdp2` |
| | `rc_eq_r4` (9663) | `eof` |
| | `h_eq_r2` (9707), `rc6` (9748), `rc5` (9884), `rc4` (9963) | `ucz` |
| | at x 13400: `rc3`..`rc0` (y 10967, 11445, 11922, 12399), `hc7` (13004), `hc6` (13416) | `rdp3` |
| | `hc5` (13893), `hc4` (14212) | `hcj` |

Direction (from where each net's driver is in the full extraction): the four write strobes and `rst_rc` come in
at the south edge (`bd1`; `rst_rc` = NOT `rst_a_n` at (13832,15194)); the counters' bits come in from the west;
`rc_eq_r6`, `rc_eq_r4`, `h_eq_r2`, `r4_b0_q` and `r7_b0_q` come in from the east; `h_eq_r0half` comes in on T5
from the datapath's L0.

## Review

The package's first independent review (run 2, 2026-12-24 18:18 -0600): one full review in two halves, two fresh agents at
commit 3b6fad1e, each told that the geometry was drawn from 1.6-1.7x views and never reviewed.

**Round 1, north half (y 7130-10450).** Told to suspect: the polys hidden under T0 and T2 and beside T5; the four
nested staircases of lines A, B, F and row r4 (a swapped or bridged track); each contact of a thin metal; the
places where two metals lie end to end on one track, and the step from x 13327 onto T4; breaks or arms on the
long tracks; the east ends at 41 px pitch; anything undrawn. Checked: each staircase line corner by corner at
3.1x in both stripped shots, with `tools/px.py col 13196` for the field between A's end, B's row and F's start
(order A, B, F, r4 in the west; A, B, T6's row, F, r4 in the east); r1's and r2's hidden polys by `tools/px.py col`
every 6 px and their ends at 4x in three shots, `tools/eof_tee.py` on them and on the verticals of `wr_r6` and
`rc_eq_r4` (no branch); all eleven contacts (ring and pad in both metal shots, hole in the clean shot;
`tools/bd1_audit.py` and views); the four gaps and the step (bare ground; the x 13327 metal ends at the step);
`tools/tl5_tracks.py v` on all eight tracks (every dark bar a poly crossing or a one-chip blemish) and
`tools/busl_mdrawn.py` on five gap columns and eleven rows (no undrawn metal, no arm); every end against the
neighbour's wire. 19 images, `cache/scratch/mrach/review-1/`. Not checked by view: `rst_rc`'s band west of x 13040
(text tools only), `rc4`'s lower diagonal and west end (1.15x only), the two hidden runs between their ends
(profiles). Findings, both geometry only, both confirmed (`tools/px.py row 8560` and `9000 13268 13346 3
acid,acid1b`; overlay `ov_fix.png` at 4.5x) and fixed:
1. `rc_eq_r4`'s vertical poly in the open strip was drawn at x 13326-13341; its body is x 13320-13337. Moved 5 px
   west (`x13334` to `x13329`). Same ends, touches nothing else.
2. `wr_r6`'s vertical beside T5 was drawn at x 13281-13299; its body is x 13277-13294. Moved 4 px west (`13290,8690`
   to `13286,8690`). Same ends.

**Round 2, south half (y 10450-14700).** Told to suspect: the staircase y 12586-12845 (a step one track off, two
metals bridged at an arm); the contact (13130,12570) and the hidden poly to rdp3's pad (13346,12829); the row
crossings under seven tracks; the north legs of r11-r13 and r14's diagonal; T5 and T6 against rdp3's pieces of
the same tracks; anything undrawn. Checked: the staircase at 3.4x in both metal shots and the clean shot (eight
metals in at y 12550, eight out at y 12900; arms at y about 12617, 12661, 12707, 12750, 12789), `tools/busl_both.py
v` at every gap centre and 15 px either side of every track (metal only at those five arms); T1's end against
`wr_r5`'s arm (`tools/px.py col 13131`: open poly at y 12590-12602) and L0's corner against the pad (bare ground
y 12798-12812 in both chips); both contacts (ring and bright centre in both metal shots, a hole in all three
stripped shots; the control (13131,12620) under the arm's corner is solid poly in all three); the hidden poly
(one unbroken wire x 13130-13142, y 12560-12835, then east along y 12826-12835; no other poly under any track on
a column scan of the clean shot every 4 px); `tools/tl5_tracks.py v` along all seven tracks; the crossings of
r7-r11 in four shots at 3.3x and r12-r14 in two (no pad, ring or hole); the legs, the diagonal and the east ends
of r13 and r14 onto `hcj`'s polys; `tools/busl_mdrawn.py` on 14 cuts. Not checked: r11's leg in the clean shot
(dark there; read in chip 2's two shots); the east ends of r7-r12 at x 13400 only at 1.25x with every trace
outlined. No findings.

The two fixes change no connection:
`tools/t.sh mrach sameconn.py 3b6fad1e`: `connections identical`;
`.venv/bin/python tools/sameconn.py 3b6fad1e`: `connections identical`.

Round 2 (at 3b6fad1e): no findings that change a connection.

## Superseded: the Not done list of 2026-11-15

Kept for the record; none of it is open (Status). East of x 13425 at y 7541 and 7585 (`rdp1` drew them), y 9406
and 9447 (`rdp2`), y 9663 (`eof`), y 9707, 9748, 9884, 9963 (`ucz`), y 13893 and 14212 (`hcj`); north of y 7130
(`rdp1`); the "z stubs" (each is `mra`'s `_q_buf`, below); row r17's output (`hcj`, with `bd1`).

## Corrections (coordinator, from the handoffs of 2026-11-19)

- T6's row "poly east again at y 9663": drawn by `eof`: it is `rc_eq_r4`, on to `bd1`'s latch.

## Corrections (coordinator, from the handoff of `mra` run 5, 2026-11-30)

- Not done, "The z stubs: in every row the poly of net `z` ends free about 12 px east of the rail": the net is the
  row's `_q_buf` (`hc#_q_buf`, `rc#_q_buf`, `hsw#_q_buf`): the far side of the cell's hold device is one diffusion
  with the output of a second inverter on the slave (`mra` run 5, review round 1; re-read item R9 done). Inside the
  row the join of the east strip to that node rests on the fourth run's `?D 12744,9932:12758,9969`. This channel's
  reading that the poly ends free in every row is not changed by it and was not re-read; `mra`'s Not done 4 asks
  where the net goes east of x 13050.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- "Bus line A" and "bus line B" are right as names of tracks east of the rail; the nets are `r4_b0_q` (y 9406) and `r7_b0_q` (y 9447)
  (`mra` run 12). The channel's rows under the rails are to be re-read for such steps (R74). The poly at each row's (13038-13062, y
  9955-9977) is a stub of `mra`'s `_q_buf`, as read here; measured at every copy (`mra` run 11).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The rows y 9406 and y 9447 go on east in `trace/rdp2.txt` (pieces `cb`, `cc`, 2026-12-19): R4's bit 0 and R7's bit 0.
