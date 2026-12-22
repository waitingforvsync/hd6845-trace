# Trunks: long-distance wiring of the global signals

Trace: `trace/trunks.txt` (requires clock, inrow, pads_in_top). Coordinates are
metal-shot pixels. "L" = left, "R" = right, "U" = up (smaller y), "D" = down.

## Status

As of 2026-12-22 04:45 +0000 (run 8; Claude Fable 5.2; runs 2 to 7 were 2026-12-19, 2026-12-21 and 2026-12-22). `trace/trunks.txt` is wiring,
drawn on 2026-11-15/16 mostly from 1x views: the routes of `ck_out`, `ck_a`, `ck_b`, `rst_ck` (line S), `rst_a_n`
(line X), `e_b`, `rw_d`, `rs_d`, `cs_d`, `res_b`, `lpstb_b`, `clk`, `h_eq_r0`, `h_eq_r1`, `rst_lat` and `rst_a` from where
the pad-side traces end into the core, and one island device on `ck_out`. It has no uncertain item.

- **Every end the first session left open is drawn by now**, by other packages (table in "Run 2"). The package draws
  no new wire any more. **Its re-reads are done too** (runs 2 to 8): R4 for every wire of the file, R11 for its
  eight contacts, and R53's lines "with contacts on it". Nothing is left to trace or re-read here.
- **Re-read at 2-5x in three to five shots and found as drawn, with no tap**:
  - run 2 (review round 1): line S (`rst_ck`) whole, from gate 0's metal (13849,18590) along the bottom bus and up the
    left bus field to y 15000 (north of there `busl` run 15 and `eof` run 2 read it); `ck_out` from the clock block by
    the wide poly x 11000-11042, bus line L3, the trunk x 13132 and the wide poly row y 16530-16572 to the rail
    x 13715, and its ring west of the bottom-centre logic with the contact (10358,18470); the three polys of `rw_d`,
    `rs_d`, `cs_d`; the island device's strip (firm).
  - run 3 (round 2): `ck_b` and `ck_a` from the clock block's lines B and A to the foot of the mid-right array
    (x 13000-13120, y 16940-18772).
  - run 4 (round 3): `ck_b` west of its top pad, to the diagonal of `mra`'s L1 (its north end trimmed 18 px to the
    metal, geometry only); line X (`rst_a_n`) whole, from `bd1`'s vertical at (13674,16600) to gate 0's poly (its top
    leg lies lengthwise on a poly row of `bd3` for 310 px with no contact); `e_b` from its contact (16690,18118) to
    y 17100, where `bd2`'s drawing of the same metal begins; the metals and the nine contacts of `rw_d`, `rs_d`,
    `cs_d` (below the input row, and the three verticals from their pads to y 17100). Section "Run 4".
  - run 5 (round 4): `ck_out`'s branches (N) and (B), which completes `ck_out` in this file: from the clock block's
    metal by the two wide polys x 9309-9347 and x 10330-10370 to the ring; the poly row under the VCC pad's bus, the
    bottom trunk with its one tap (6148,18948) and the left-edge trunk to `tla`'s pad (2500,7910), with its fourteen
    taps (the input pads of `mal`'s fourteen cells; "thirteen" in earlier text was a miscount) and 36 poly rows
    crossing under it with no contact (and `bl0`'s buried-contact box against its east edge at y 14113, no
    contact: found by the review). The trunk was moved 5-6 px onto its metal (geometry only). Section "Run 5".
  - run 6 (round 5): the R0 and R1 match lines between `rdp3`'s bundle and `bd1`'s tracks k7, k8 (y 13470-14700);
    `h_eq_r1` from k8 (13478,16580) by its three contacts to (10940,17598), where `eof`'s row carries it on; `rst_a`
    whole in this file, from `bd1`'s column (13480,17150) by eight contacts to its three ends (the pad (9770,18081),
    `eof`'s row at (10470,16950), `eof`'s pad (10226,15912)). No tap on any; `eof_w16560`'s metal, which lies on
    `rst_a`'s poly twice, stops short of its pads. Two shapes of `rst_a` moved 4-5 px onto their features (geometry
    only). Section "Run 6".
  - run 7 (round 6): `res_b` and `lpstb_b` whole in this file, from `pads_in_top`'s metals (6710,1962), (6580,1962) by
    two poly hops each (under the rail y 2004-2052 and the VSS plane y 2185-2505) and the two verticals x 5277 and
    x 5320 down the top-left logic to the pads (5190,6065), (5232,6105) of `tl5`'s bus lines; `clk` from the clock
    block's line (9465,19902) by its wide poly to the pad (7500,18772) on `eof`'s column. No tap on any; `res_b`'s
    metal lies on `rcs_e4`'s poly for 217 px and `lpstb_b`'s leg crosses it, with no contact. Three metals moved 3-5 px
    onto their bodies and `clk`'s wide poly widened from 34 to 40 px (geometry only). Section "Run 7".
  - run 8 (round 7): this file's second drawings north of y 17100, each on `bd2`'s metal with `bd2`'s contacts and no
    other: `e_b` to y 16400 (one tap, (16166,17037); thirteen poly rows under the metal with no contact), `rw_d` to y 16200
    (taps (16296,16690), (16298,16302)), `rs_d` to its top pad (16343,16603), `cs_d` to its top pad (16386,16171)
    (taps (16384,16821), (16386,16430)); `ck_a`'s rail x 13025 from the jog (y 16952) to its top contact
    (13021,12939): one metal through the eight pads of `mra`'s rows r11-r18, no other tap; and the file's eight
    cases of `tools/padjoin.py` (R11): joined as drawn. No shape changed. Section "Run 8".
- Re-read earlier by others (section "Re-read R4: state"): `rst_lat`'s line to (11288,17517) (`eof` run 72), the rail
  x 13715 (`bd1` run 4, `eof` run 86), line S north of y 8995 (`eof` run 2, `busl` run 15), the bus piece
  y 18455-18480 (`eof` runs 73-74).

The sections below "Not done" are the record of 2026-11-15/16 with the coordinator's corrections; where they and
"Run 2" to "Run 8" differ, the runs hold. The line the clock notes call `rst_ck` is **not** `ck_a` (Ambiguities A1).


## How to use this file

- "Trunk segments by position" (next section) is the look-up table: find a wire by
  its x or y and read off the net.
- Per-signal sections give the route in order, every branch, and every entry point
  into a block.
- Everything listed was followed on the photos junction by junction unless marked
  "(not verified)" or "(seen at low zoom)".

## Trunk segments by position

Vertical segments, sorted by x:

| x | y range | Layer | Net | Notes |
|---|---|---|---|---|
| 2495-2514 | about 6000-18952 | metal | `ck_out` | left-edge trunk, continues from the bottom trunk at the corner (2504,18952). Followed at 1.8x to y 18300 (tap contact at 2500,18385 to a poly going right), above that at 0.5x only; top end not found |
| 5265-5290 | 2553-3790+ | metal | `res_b` | from contact (5277,2553); runs down a routing channel of the top-left logic, still running at y 3790 |
| 5268-5290 | 2140-2553 | poly | `res_b` | under the wide bus y 2185-2505 |
| 5310-5330 | 2553-3790+ | metal | `lpstb_b` | from contact (5343,2553) (its pad reaches left to x 5320); beside `res_b` |
| 5335-5355 | 2093-2553 | poly | `lpstb_b` | under the wide bus |
| 6135-6160 | 18850-18948 | poly | `ck_out` | tap from the bottom trunk, contact (6148,18948), up into the cell at 5950-6160 x 18790-18940 |
| 6570-6595 | 1965-2095 | poly | `lpstb_b` | under the supply rail y 2004-2052 |
| 6698-6722 | 1965-2095 | poly | `res_b` | under the supply rail |
| 6750-6765 | 8366-8452 | metal | S | then left along y 8357-8375 |
| 6789-6807 | 13331-17990 | metal | S | innermost (rightmost) line of the bundle up the left bus field below y 17090; poly link 16170-16515 under the supply buses; passes over the horizontal polys of the grid at y 13400-14800 without contact |
| 6790-6808 | 17990-18428 | poly | S | from contact (6797,18428) up under nine bus lines to contact (6798,17990) |
| 6853-6870 | 8990-13331 | metal | S | after the step right at y 13322-13340 (every line of the bundle steps right there, one after another, y 13290-13600); then diagonal to (7034,8815) |
| 6922-6940 | 8452-8548 | metal | S | |
| 7027-7047 | 8535-8797 | poly | S | between contacts (7034,8797) and (7034,8535) |
| 9309-9347 | 18945-19253 | poly (wide) | `ck_out` | between contacts (9337,18945) and (9337,19253); passes under the VCC bus y 19095-19145 |
| 9440-9480 | 18760-19335 | poly (wide) | `clk` | CLK pin node; from contact (9467,19335); passes under both `ck_out` lines and the VCC bus. Do not confuse with the `ck_out` wide poly 130 px to its left |
| 9455-9475 | 19335-19902 | metal | `clk` | up from the line along the bottom of the clock block |
| 10300-10320 | 17908-18473 | metal | `ck_out` | "ck_out #1": left arm of the ring; turns left at y 17908 |
| 10330-10370 | 18555-18926 | poly (wide) | `ck_out` | contacts (10356,18926) and (10355,18555); under the VCC band and the S line (y 18590-18612) |
| 10347-10365 | 18473-18555 | metal | `ck_out` | from the wide poly's top contact to the ring |
| 10349-10368 | 17560-18390 | metal | not identified ("c") | comes down between the two `ck_out` verticals, turns right at y 18375-18395 to a contact at (10398,18428); has a branch at y 17633-17658 to a vertical x 10392-10410 going up. There is also a poly under it |
| 10389-10408 | 17689-18342 | metal | `ck_out` | "ck_out #2": right arm of the ring |
| 10392-10410 | <17560-17635 | metal | not identified ("c") | branch of "c"; do not confuse with `ck_out` #2 below it |
| 10432-10452 | 18342-18473 | metal | `ck_out` | ring, right side |
| 10430-10450 | 17733-18312 | metal | not identified ("e") | from contact (10440,17733) down to a contact at (10480,18297), then poly right under the wide metal x 10548-10598 to bus line L2 |
| 10433-10450 | <16880-17689 | metal | `ck_out` | "ck_out #2" continues up the left side of the gate column x 10450-10750 (contacts on it at about y 17234 and 17168; at 0.5x it runs on to about y 14700 with a contact every 200-250 px) |
| 10438-10497 | 18800-19005 | diffusion | (VCC strip of an island device) | gate = `ck_out` branch W |
| 10848-10867 | 19015-19306 | metal | `ck_out` | joins the clock trace; corner contact at (10853,19015) |
| 11000-11040 | 18322-19032 | poly (wide) | `ck_out` | passes under the VCC band and bus lines L4, L5, L6 without contact |
| 12513-12533 | 16900-16996 | metal | `ck_b` | entry into the mid-right array, bottom row |
| 12603-12624 | 16800-16953 | metal | `ck_a` | from contact (12631,16954) up into the mid-right array, bottom row |
| 12733-12757 | 16950-18471 | poly | `ck_a` | long poly from contact (12740,18471) up under the whole bus field (continuity between y 17050 and 18220 seen at 0.9x only) |
| 13000-13035 | 18455-18772 | poly | `ck_b` | from the end of line B up through the VCC band |
| 13012-13033 | 16995-18469 | metal | `ck_b` | ends at contact (13023,16995) |
| 13013-13037 | 7270-16945 | metal | `ck_a` | rail up the right edge of the mid-right array; a contact to a poly going left at every row (y 16570, 16090, 15624, 15140, ... every 477). Top end at y 7270 lies over a poly band (y 7265-7292) without a visible contact. Straightness between the ends seen at 0.5x |
| 13055-13077 | 16952-18471 | metal | `ck_a` | jogs left to x 13025 at y 16943-16960 |
| 13085-13120 | 18455-18724 | poly | `ck_a` | from the end of line A up through the VCC band |
| 13120-13145 | <15400-16412 | metal | not identified | starts at contact (13130,16412), whose poly goes left along y 16440-16462 under the `ck_a` rail into the mid-right array. **Not `ck_out`**, although it is in line with the `ck_out` vertical below it |
| 13122-13143 | 16562-18337 | metal | `ck_out` | ends at contact (13131,16562) |
| 13192-13212 | 18385-18775 | poly | S | see `S` below |
| 13555-13578 | <15880-16188 | metal | X | continues up the channel (not followed) |
| 13660-13684 | 16190-16822 | metal | X | from contact (13655,16822) up to contact (13672,16190), which also taps a poly going right into the logic at x 13790 |
| 13703-13727 | 15930-16711 | metal | `ck_out` | rail at the left edge of the logic below the decode array; contacts (13715,16711), (13716,16565), (13716,16490), (13716,15930) |
| 13849 | 18537-18775 | metal | S | output of input-row gate 0 |
| 14535-14552 | 16992-18082 | metal | X | beside the wide VCC vertical x 14585-14630 |
| 16160-16180 | <16400-17691 | metal | `e_b` | **entry: logic below the decode array, right part, from below.** Runs up beside the gate column x 15900-16250 with taps to the left (one at about y 17030); followed at 1x to y 16400, continues |
| 16290-16308 | <15900-17558 | metal | `rw_d` | from contact (16298,17558); taps (contact, poly going left) seen at y 16680, 16290, 16030 |
| 16290-16308 | 17558-17903 | poly | `rw_d` | then diagonal down-right to (16537,18142) |
| 16333-16352 | <15900-17515 | metal | `rs_d` | from contact (16342,17515); taps seen at y 16590, 16335 |
| 16333-16352 | 17515-17873 | poly | `rs_d` | then diagonal to (16584,18115) |
| 16375-16395 | 16170-17560 | metal | `cs_d` | from contact (16385,17560); taps seen at y 17170, 16815, 16430 and the top end at 16170 |
| 16375-16395 | 17560-17847 | poly | `cs_d` | then diagonal to (16625,18087) |
| 16525-16550 | 18142-18634 | poly | `rw_d` | up through the input row's VCC band, from contact (16535,18620) |
| 16572-16596 | 18115-18592 | poly | `rs_d` | from contact (16582,18578) |
| 16610-16640 | 18087-18549 | poly | `cs_d` | from contact (16622,18535) |
| 16660-16705 | 18105-18552 | poly (wide) | `e_b` | from the E buffer (inrow) to contact (16690,18120) |
| 16807-16827 | 17691-18121 | metal | `e_b` | the third of four nested corners here (the others, at x 16765-16785, 16850-16870, 16893-16912, are not identified) |

Horizontal segments, sorted by y:

| y | x range | Layer | Net | Notes |
|---|---|---|---|---|
| 2085-2105 | 5343-6580 | metal | `lpstb_b` | |
| 2130-2150 | 5277-6712 | metal | `res_b` | the lines at the same two y further left (x 3810-4605) are other signals |
| 7265-7292 | <12960-13260 | poly | not identified | passes under the top end of the `ck_a` rail; contact (13260,7280) to a vertical metal x 13250-13270 going up |
| 8357-8375 | <6690-6757 | metal | S | going left; not followed further |
| 8443-8462 | 6757-6937 | metal | S | top one of three nested horizontals (the others: y 8490-8508, 8530-8548 left of x 6870) |
| 8525-8548 | 6932-7034 | metal | S | from contact (7034,8535) |
| 13322-13340 | 6798-6862 | metal | S | step in the bundle |
| 16440-16462 | <12970-13132 | poly | not identified | from contact (13130,16412) left under the `ck_a` rail |
| 16175-16200 | 13566-13690 | metal | X | contact (13672,16190) |
| 16530-16574 | 13131-13715 | poly (wide) | `ck_out` | from contact (13131,16562) right under six vertical metals to contact (13715,16562) |
| 16900-16915 | 13655-13952 | metal | X | from contact (13655,16908) |
| 16943-16960 | 13025-13066 | metal | `ck_a` | jog |
| 16945-16965 | 12631-12745 | poly | `ck_a` | to contact (12631,16954) |
| 16966-17001 | 12878-13040 | poly | `ck_b` | under the wide VCC vertical (x 12935-12980) |
| 16985-17000 | 13952-14543 | metal | X | top line of the bus group above the input row; a poly runs under it for x 14235-14550 |
| 16987-17004 | 12523-12892 | metal | `ck_b` | from contact (12892,16991) left |
| 17677-17698 | 10398-10441 | metal | `ck_out` | jog of `ck_out` #2; a poly lies under it |
| 17683-17700 | 16170-16817 | metal | `e_b` | third of four nested horizontals (17595-17612, 17640-17658, **17683-17700**, 17725-17745); passes over the `rw_d`/`rs_d`/`cs_d` polys |
| 17900-17915 | <10230-10311 | metal | `ck_out` | `ck_out` #1 going left (not yet followed) |
| 18075-18090 | 13782-14543 | metal | X | bottom line of the bus group; contact (13782,18080) to gate 0's input poly |
| 18112-18130 | 16690-16817 | metal | `e_b` | from the contact on the wide poly |
| 18243-18262 (L1) | ...-12807 | metal | not identified | ends at contact (12807,18253); poly on to contact (13216,18251), metal on right |
| 18290-18305 (L2) | 10615-12849 | metal | not identified ("e") | left end: poly under the wide metal x 10548-10598 to contact (10480,18297) and the vertical x 10430-10450. Right end: contact (12849,18296), poly to contact (13176,18297), metal on right |
| 18331-18352 | 10398-10442 | metal | `ck_out` | ring, top side |
| 18335-18350 (L3) | 11027-12807 | metal | `ck_out` | contacts at both ends only |
| 18332-18348 | 12807-13132 | poly | `ck_out` | under the vertical metals |
| 18375-18395 (L4) | 10857-12849 | metal | S | contacts at both ends only |
| 18415-18437 | 6797-10268 | metal / poly | S | **the run to the left**: middle one of three bus lines (y 18383, 18426, 18470). In poly under vertical metals for x 9557-9777, 8382-8602 and 7420-7600 (a contact at each end) |
| 18378-18393 | 12849-13212 | poly | S | then down at x 13200 |
| 18420-18437 (L5) | 10810-12807 | metal | not identified | turns up at x 10803-10820; right end contact (12807,18427), poly to contact (13156,18427), metal on right |
| 18458-18480 | 10358-10600 | poly | `ck_out` | from contact (10358,18470) on the ring to a device at 10600-10710 x 18390-18525 (poly ring round a diffusion; not traced) |
| 18460-18480 (L6, left piece) | 10900-11870 | metal | S | contacts (10900,18470), (11772,18467) to gate g5's poly, (11852,18468) to a poly that goes up to a buried contact on a plain diffusion rectangle (11500-11720 x 18275-18400, added capacitance) |
| 18460-18480 (L6, right piece) | 12095-12740 | metal | `ck_a` | from g6's output poly (x 12110) to contact (12740,18471) |
| 18462-18485 | 10311-10442 | metal | `ck_out` | ring, bottom side; contact (10358,18470) |
| 18590-18612 | 10255-10680 | metal | S | (route from clock.md; seen, not yet re-followed) |
| 18525-18545 | 16428-16622 | metal | `cs_d` | contacts at both ends |
| 18610-18628 | 15170-16535 | metal | `rw_d` | from contact (15170,18618) below the R/W group |
| 18655-18672 | 15802-16582 | metal | `rs_d` | from contact (15802,18663); turns up at x 16572-16592 to contact (16582,18578) |
| 18703-18722 | 15303-... | metal | RS pin node (after protection) | arrives from the right; contact (15303,18712) to the RS group's input poly. Not `rs_d` |
| 18742-18760 | 15930-... | metal | CS pin node (after protection) | arrives from the right; contact (15930,18750) to the CS group's input poly |
| 18700-18722 | ...-13090 | metal | `ck_a` | line A of the clock block; end contact (13085,18709) |
| 18745-18768 | ...-13010 | metal | `ck_b` | line B; end contact (13000,18756) |
| 18745-18778 | 8600-9460 | poly (wide) | `clk` | under the VCC pad's bus |
| 18763-18780 | 7500-8600 | metal | `clk` | to contact (7500,18772) |
| 18765-18785 | 13200-13522 | poly | S | |
| 18765-18785 | 13522-13852 | metal | S | from contact (13522,18774) to the drop from gate 0 |
| 18895-18912 | 2548-3632 | metal | not identified | inner line at the bottom-left corner, between contacts (2548,18905) and (3632,18905); the poly from the latter passes under the `ck_out` trunk without contact |
| 18918-18940 | 9337-9890 | metal | `ck_out` | route N, from contact (9337,18945); steps down to y 18940-18962 at x 9890 |
| 18920-18955 | 8567-9337 | poly (wide) | `ck_out` | route B, under the VCC pad's bus (x 8640-9290) |
| 18938-18957 | 10440-10858 | poly | `ck_out` | branch W, under the VSS and VCC verticals to the island device at 10438-10499 |
| 18940-18957 | 2504-4611, 5320-8567 | metal | `ck_out` | **bottom trunk**. Tap at (6148,18948) |
| 18940-18962 | 9890-10363 | metal | `ck_out` | route N, to contact (10356,18926) |
| 19005-19025 | 10853-11023 | metal | `ck_out` | between the corner contact and the wide poly's foot |
| 19022-19045 | 4611-5320 | metal | `ck_out` | bottom trunk, the stretch that dips down |
| 19240-19262 | 9337-9545 | metal | `ck_out` | from the clock block to contact (9337,19253) |

## ck_out

Source: clock block output stage (NOT CLK). Four routes leave the clock block.

### Route E (east): to the logic below the decode array

1. Vertical metal x 10848-10867 from the clock block (y 19306) up to a corner contact
   at (10853,19015).
2. From that contact, metal right along y 19005-19025 to a contact at (11023,19015),
   the foot of a wide poly line (x 11000-11040).
3. The wide poly runs up through the open area, under the VCC band (y 18518-18665)
   and under bus lines L6, L5, L4 (no contacts; checked at 3x) to a contact at
   (11027,18340).
4. Bus line L3 (metal, y 18335-18350) from there right to a contact at (12807,18339).
   It crosses two polys without contact: at x 11843-11865 (see A1) and at
   x 12733-12757 (`ck_a`).
5. Poly along y 18332-18348 under the wide VCC vertical and the `ck_b`, `ck_a`
   verticals to a contact at (13132,18337).
6. Vertical metal x 13122-13143 up through the bus crossing field to a contact at
   (13131,16562). **The metal ends there.** The vertical metal in line with it above
   y 16412 is a different net.
7. Wide poly right along y 16530-16574, under six vertical metals, to a contact at
   (13715,16562).
8. **Entry: logic below the decode array (left edge).** Vertical metal rail
   x 13703-13727 from contact (13715,16711) up to contact (13716,15930). Taps to the
   right at (13715,16711), (13716,16490) and (13716,15930) (poly or diffusion going
   right into the gates at x 13750+).

### Branch W: an island device

At the corner contact (10853,19015) a poly leaves upwards (x 10838-10858), turns left
at y 18938-18957, passes under the VSS (x 10763-10817) and VCC (x 10677-10730)
verticals and ends as the gate of an island device at 10438-10499 x 18925-18957 of the
kind listed in AMB-006: diffusion strip down from under the VCC band, gate, stub with a
contact at (10465,18987), isolated metal pad over stub and gate. A dead end.

### Route N (north): into the bottom-centre logic

1. From the clock block, metal left along y 19240-19262 to a contact at (9337,19253).
2. Wide poly x 9309-9347 up under the VCC bus to a contact at (9337,18945).
3. Metal right along y 18918-18940, stepping down at x 9890 to y 18940-18962, to a
   contact at (10356,18926).
4. Wide poly x 10330-10370 up through the VCC band and under the S line to a contact
   at (10355,18555).
5. Metal up at x 10347-10365 to a ring of metal: bottom y 18462-18485 (x 10311-10442),
   right side x 10432-10452 up to y 18342, top y 18331-18352 back left to x 10398.
   Two verticals leave it upwards, crossing the diagonal bus lines (which pass under
   in poly):
   - **`ck_out` #1**, x 10300-10320, up to y 17908, then left along y 17900-17915
     (followed to x 10230; not yet further).
   - **`ck_out` #2**, x 10389-10408, up to y 17689, right along y 17677-17698 to
     x 10441, up at x 10433-10450. **Entry: bottom-centre logic, from below, at
     (10441,17680).** It then runs up the left side of the gate column x 10450-10750
     with taps (first two at about y 17234 and 17168; seen at 0.5x up to about
     y 14700).
6. A contact on the ring's bottom at (10358,18470) feeds a poly that runs right along
   y 18458-18480 to a small device at 10600-10710 x 18390-18525 (a poly ring round a
   diffusion; a second poly, from the unidentified vertical "c", also arrives there).
   Not traced.

Lines that look like part of this and are not: "c" (x 10349-10368, between the two
`ck_out` verticals) and "e" (x 10430-10450 below y 18312, which continues the line of
the ring's right side downwards from above). The gap between "e" and the ring's top
(y 18312-18331) was checked at 4x in both metal shots.

### Route B (bottom trunk and left edge)

1. From the contact (9337,18945), wide poly left along y 18920-18955 under the VCC
   pad's bus to a contact at (8567,18946).
2. Metal left along y 18940-18957: x 8567 to 5320; down to y 19022-19045 for
   x 5320-4611; back up to y 18940-18957; on to the bottom-left corner (2504,18952).
   One tap seen: contact (6148,18948), poly up into the cell at 5950-6160 x
   18790-18940. The polys that cross it at x 6950-7540 and at x 3632 have no contact.
3. **Up the left edge: vertical metal x 2495-2514.** Followed at 1.8x to y 18300 (tap
   at (2500,18385): contact to a poly going right) and at 0.5x up to about y 6000,
   where it is still running; the top end has not been found. **Entry: left vertical
   array, all along its left edge.**

## ck_b

1. Line B (metal, y 18745-18768) ends at a contact at (13000,18756).
2. Poly x 13000-13035 up through the VCC band to a contact at (13022,18469).
3. Vertical metal x 13012-13033 up through the bus crossing field to a contact at
   (13023,16995). **The metal ends here.**
4. Poly left along y 16966-17001 under the wide VCC vertical to a contact at
   (12892,16991).
5. Metal left along y 16987-17004 to x 12523, then up.
   **Entry: mid-right array, bottom row, metal going up at x 12513-12533, y 16900.**

## ck_a

1. Line A (metal, y 18700-18722) ends at a contact at (13085,18709).
2. Poly x 13085-13120 up through the VCC band to a contact at (13108,18471).
3. Metal: left to x 13066, up at x 13055-13077 through the bus crossing field to
   y 16952, jog left along y 16943-16960, then up at x 13013-13037.
4. **Entry: mid-right array, right edge.** The vertical metal x 13013-13037 is a rail
   that runs the full height of the array to y 7270. At every row (y 16570, 16090,
   15624, 15140, ..., pitch 477) a contact on the rail feeds a poly that goes left
   into the row (checked at 2.4x for y 16570; the others seen at 0.5-1x).
5. The rail's top end (y 7270) lies over a poly band (y 7265-7292) that runs from
   inside the array right to a contact at (13260,7280) and a vertical metal going up.
   At 5x no contact ring shows between rail and band, so they are taken as not
   joined (A2).

Second route (from gate g6 of the clock block, whose output is on line A according
to the clock trace): poly x 12098-12125 up to contact (12108,18467); bus line L6
right piece (metal, y 18460-18480) right to contact (12740,18471); poly x 12733-12757
up under bus lines L5..L1 (no contacts; checked at 2.25x) and on up to y 16950; left
along y 16945-16965 to a contact at (12631,16954); metal up at x 12603-12624.
**Entry: mid-right array, bottom row, metal going up from (12631,16954).**

## e_b

1. The wide poly from the E buffer (x 16660-16705, inrow trace) comes up through the
   input row's VCC band to a contact at (16690,18120).
2. Metal right along y 18112-18130 to x 16817, up at x 16807-16827 to y 17691, left
   along y 17683-17700 to x 16170, up at x 16160-16180. On the way left it crosses
   over the three polys of `rw_d`, `rs_d`, `cs_d` and seven other vertical polys.
3. **Entry: logic below the decode array, right part (x 15900-16250), from below at
   (16170,17690).** The vertical runs up beside that gate column with taps to the left;
   followed at 1x to y 16400 and still running. Where it ends, and whether it goes on
   to the data bus column, is not known.

`e_n` (NOT E) was not seen leaving the input row.

## rw_d, rs_d, cs_d

Only the `_d` output of each four-inverter group leaves the input row (`_d` = pin
level, four inversions). The `_a`, `_b`, `_c` nodes stay inside the row.

| Net | Leaves the group at | Metal below the row | Poly up through the VCC band | Contact, then vertical metal |
|---|---|---|---|---|
| `rw_d` | contact (15170,18618) | y 18610-18628 to contact (16535,18620) | x 16525-16550 | (16298,17558), x 16290-16308 |
| `rs_d` | contact (15802,18663) | y 18655-18672, up at x 16582 to contact (16582,18578) | x 16572-16596 | (16342,17515), x 16333-16352 |
| `cs_d` | contact (16428,18535) | y 18525-18545 to contact (16622,18535) | x 16610-16640 | (16385,17560), x 16375-16395 |

Above the band the three polys run diagonally up and to the left, parallel, under the
nested metal lines, and straighten at y about 17850-17900. Their left-to-right order
is the same at both ends (they are on one layer and cannot cross): `rw_d`, `rs_d`,
`cs_d`.

**Entry: logic below the decode array, right part, from below, at the three contacts.**
The three vertical metals run up side by side (x 16298, 16342, 16385) with taps
(a contact on the line, poly going left under the neighbours) into the logic at
x < 16250: `cs_d` at y 17170, 16815, 16430 and its top end at about 16170; `rs_d` at
16590, 16335; `rw_d` at 16680, 16290, 16030 (seen at 1x). `rw_d` and `rs_d` carry on
above y 15900 into dense logic; not followed.

The metal lines at y 18703-18722 and y 18742-18760 below the row are the RS and CS pin
nodes arriving from their protection cells, not outputs.

## S: output of input-row gate 0 (`rst_ck`; the clock notes' `rst_ck`)

Source: the single inverter at the left end of the input row (gate 0, x 13730-13925).
S = NOT X. It is one of the most widely distributed lines on the die and behaves like
a clock line, so its identity matters; see "What S is" below.

Route:
1. Gate 0's output contact (13850,18537), metal down at x 13849 to y 18775, left along
   y 18765-18785 to a contact at (13522,18774).
2. Poly left along y 18765-18785 to x 13200, up at x 13192-13212 (under the VCC
   band) to y 18385, left along y 18378-18393 under the vertical metals to a contact
   at (12849,18384).
3. Bus line L4 (metal, y 18375-18395) left to a contact at (10857,18383).
4. Poly down from there (under L5) to a poly link between contacts (10810,18470) and
   (10900,18470).
5. From (10900,18470): bus line L6 left piece right to x 11870: **gate g5 of the clock
   block** (contact 11772,18467) and a capacitor rectangle (contact 11852,18468).
6. From (10810,18470): metal down to contact (10808,18600); poly under the wide metal
   x 10722-10772 to contact (10680,18600); metal left along y 18590-18612 (over the
   `ck_out` wide poly, no contact) to x 10268; up to y 18426; then left along
   y 18415-18437, the middle of three parallel bus lines, with three poly links
   under vertical metals, to a contact at (6797,18428).
7. Poly up under nine bus lines to a contact at (6798,17990); metal up at
   x 6789-6807 as the innermost line of the bundle that climbs the left bus field;
   poly link under the supply buses (contacts 6797,16515 and 6797,16170); on up
   through the grid of horizontal polys (y 13400-14800; no contacts on S) to y 13331;
   step right to x 6853-6870; up to y 8990; diagonal up-right to a contact at
   (7034,8797).
8. Poly up to a contact at (7034,8535); metal left along y 8525-8548, up at
   x 6922-6940, left along y 8443-8462, up at x 6750-6765, left along y 8357-8375.
   Followed to x 6690; **it goes on to the left** (towards the left-centre logic).

No tap was seen on S between gate g5 and (7034,8797): the whole run delivers S to
whatever lies beyond (6690,8366). Checked at 1x for the bottom run and the straight
verticals, at 2-3x at every turn and link.

X, gate 0's input, followed backwards: poly from the gate up to a contact at
(13782,18080); metal right along y 18075-18090 to x 14543; up at x 14535-14552 to
y 16992; left along y 16985-17000 to x 13952; up to y 16907; left to a contact at
(13655,16908); poly up to a contact at (13655,16822); vertical metal x 13660-13684 up
to a contact at (13672,16190) (which also feeds a poly going right into the logic at
x 13790); left along y 16175-16200; up at x 13555-13578. Drawn to y 15880; seen at 1.7x to run
on up to a contact at (13565,15275), where a poly leaves to the right along
y 15255-15290, and probably further to a second contact at (13565,15190). That is in
the channel between the mid-right array and the logic below the decode array.

### What S is (believed, not traced)

Gate g5 of the clock block takes S and, according to the clock trace, puts its output
on line B (`ck_b`); g6 inverts line B onto line A. That is only consistent if S is low
whenever `ck_b` is high, i.e. X is `ck_b` or a copy of it and S is an inverter-made
NOT `ck_b` (a full-swing phase much like `ck_a`). `ck_b`'s only route goes into the
bottom row of the mid-right array, and X comes down the channel beside that array, so
this is plausible; but the join between `ck_b` and X has not been seen. Until it is,
treat S as an unknown clock-like control line.

## res_b, lpstb_b

Both leave the buffers by the top pads the same way (`trace/pads_in_top.txt` ends at
y 1962):

| Net | Contact, poly under the supply rail | Metal going left | Contact, poly under the wide bus | Vertical metal going down |
|---|---|---|---|---|
| `lpstb_b` | (6580,1965) to (6580,2095) | y 2085-2105 to (5343,2093) | to (5343,2553) | x 5310-5330 |
| `res_b` | (6710,1965) to (6712,2095) | down to y 2130-2150, left to (5277,2140) | to (5277,2553) | x 5265-5290 |

**Entry: top-left logic, from above, at y 2553.** The two verticals run down side by
side in a routing channel (more verticals join on their right at x 5350-5490),
crossing many horizontal polys; followed at 1x to y 3790 and still running. No taps
identified.

## clk and clk_b

`clk` (the CLK pin node, after its protection resistor) does more than feed the clock
block: the line along the bottom of that block (y 19892-19912) turns up at
x 9455-9475, becomes a wide poly at contact (9467,19335), runs up under both `ck_out`
lines and the VCC bus to y 18760, turns left under the VCC pad's bus to a contact at
(8600,18770), and continues in metal along y 18763-18780 to a contact at (7500,18772).
That contact sits on a wide poly belonging to a row of three large U-shaped poly gates
at 6945-7540 x 18750-18940, just above the CUDISP pad. **Entry: that cell row** (it
is in nobody's package yet; the bottom `ck_out` trunk passes right under it at
y 18947 without touching it). Not traced.

`clk_b`: not followed. Inside the clock block it comes down V5 into the driver logic;
whether a branch leaves the block was not checked.

2026-12-22 (run 7): the cell row at the pad (7500,18772) is drawn since by `eof` (its piece `drv2`: `clk`'s wide
column `P 7508,18756:7548,18956` from the pad); `clk` in this file is re-read in "Run 7", piece `clk`.

## Ambiguities

### A1. `rst_ck` is not `ck_a`: trace/clock.txt has a wrong link

`trace/clock.txt` ends with eight uncertain shapes ("seen at 1.1x; drawn roughly") and
`@alias ck_a rst_ck`. They say that the bus piece feeding gate g5 (L6 left piece) is
joined to gate g6's output through a line at y 18335-18358 with contacts at
(12741,18347) and (11852,18347). Checked at 2.25x-6x in all four shots:

- The line at y 18335-18350 (L3) starts at the contact (11027,18340) on the wide poly
  that comes up from `ck_out`, and ends at the contact (12807,18339). It is `ck_out`.
- At (12741,18347) L3 passes over the poly x 12733-12757 with no contact; that poly
  carries on up beyond y 18220 (to the mid-right array).
- At (11852,18347) the poly from contact (11852,18468) ends in a buried contact on a
  small diffusion pad (11834-11880 x 18340-18385) that is joined by a narrow strip
  (y 18355-18368) to the plain diffusion rectangle 11500-11720 x 18275-18400. L3
  passes over the top of the pad; it does not widen and shows no contact ring.

So L6's left piece is not connected to L6's right piece. What is on it was followed
the other way: L4, the poly at x 13200, and the metal at y 18775 lead to the output
of input-row gate 0.

Consequence for the extraction: with `clock.txt` as it stands, `ck_out`, `ck_a` and
`rst_ck` are shorted (reported as one error by `netlist.py`). Fix in `clock.txt`:
delete the eight `?` shapes after "line A is also the line first labelled rst_ck"
and the `@alias ck_a rst_ck`.

Consequence for the clock block's logic (not re-traced here): gate g5's input is S,
not `ck_a`. The clock notes have g5's output on line B and g6 (input line B) driving
line A; at 5x the two contacts (line B to g6's gate poly at 11985,18757; the long
contact from line A to g6's output at 11965-12030 x 18705-18720) do look real. If so,
g5 pulls `ck_b` low whenever S is high, which only makes sense if X is a `ck_b`-like
signal. X must be traced to its source to settle this.

### A2. Top end of the `ck_a` rail

At (13023,7278) the rail's tip covers a poly band exactly. No ring or pitted box shows
in any shot at 5x, so no contact is drawn. If there is one, `ck_a` also reaches the
vertical metal x 13250-13270 above y 7280.

### A3. Approximate supply shapes in other traces that touch these routes

- `trace/clock.txt` draws the VCC band as `M 10760,18512:13050,18668`. Its left end is
  really at x 10862 (for y 18518-18650); as drawn it covers the S line's contact at
  (10808,18600) and shorts S to VCC in the extraction. Fix: start it at x 10862.
- `trace/inrow.txt` draws the input row's VCC band with its top edge at y 18130; at
  x 16650-16850 the edge is at about y 18160. The `e_b` metal at y 18112-18130 is
  drawn 2 px narrow in `trunks.txt` to stay clear of it.

`tools/trunks_check.py` runs the extraction against copies of the traces with the A1
and A3 corrections applied: 0 errors, 0 warnings.

## Not done

**Nothing.** Nothing is undrawn that this package's old list named (table in "Run 2"), the file has no uncertain
item, and every wire of it has been re-read at 2-5x (R4: runs 2 to 8), with its eight `tools/padjoin.py` cases
(R11: run 8) and its lines "with contacts on it" (R53: `eof` run 55 for "ck_out #2", `bd1` run 4 and `eof` run 86
for the rail x 13715, runs 4, 5 and 8 here). North of where this file's drawings stop the same metals are
`bd2`'s (`e_b` north of y 16400, `rw_d` north of y 16200), `mra`'s (the rail's other two pieces, north of
y 12921, on other nets) and `tla`'s (`ck_out` beyond the pad (2500,7910): `M 2512,7912 x2370 y5836` and on); they
were not read here.

Geometry known and left (5-7 px across the line, the drawn line still on its poly): the diagonals of `h_eq_r1`
(`P 11250,17476 ...`: poly on x + y = 28545, drawn 28538) and `rst_lat` (28607-28612, drawn 28620); the stub east of the pad (6798,17990) ends at x 6876, drawn to 6870. `e_b`'s first metal is
drawn 16 wide where it is 18 (y 18112-18130), to clear `inrow`'s VCC band as drawn. `ck_out`'s poly row under the
VCC pad's bus (`P 9350,18937 x8552 w=34`) is drawn 34 tall where its edge lines are 44-46 apart (y 18912 and
18956-18958), and its first metal `M 9390,19251` has its body at y 19250-19261 (drawn on the centre line of
`clock`'s piece of the same metal, 19251). `h_eq_r1`'s leg `x11851` has its body at x 11848-11859 (drawn
11845-11857).
`lpstb_b`'s and `res_b`'s verticals are drawn 20 and 22 wide on bodies of about 18-20 px (x 5310-5328,
5267-5288 on the views; the metal test's bright core is 10-11 px).

## `res_b` and `lpstb_b` to their ends (coordinating session, 2026-11-16)

Both lines run down the whole top-left logic (x 5277 and x 5320, y 2550-6110) **without a
tap** (metal followed with `tools/follow.py`; class map of the full length shows no pad on
either). At the bottom each turns west onto the pad of one line of a bus of five vertical
poly lines (x 5100-5290, y 6060-6850):

| Signal | Last metal | Contact | Poly bus line |
|---|---|---|---|
| `res_b` | west along y 6055-6080 from x 5280 | (5190,6065) | line 3, x 5180-5205 |
| `lpstb_b` | west along y 6100-6120 from x 5320 | (5232,6105) | line 4, x 5225-5250 |

Line 5 (x 5268-5292) is `rcs_e4` (see `notes/blocks/tla.md`); `res_b`'s metal lies on it
for 217 px without a contact. Lines 1 and 2 are not identified (line 2 has a pad with a
contact at (5145,6110) under a metal from the north). All five lines go south to y 6850,
fan out diagonally and become horizontal metals going east from pads at x 6130-6165,
y 6950-7350. Not followed beyond the pads except `rcs_e4`.

## `h_eq_r0`, `h_eq_r1` and `rst_lat` (coordinating session, 2026-11-16)

- **Joins closed.** The R0 and R1 match lines are single straight metals between the right
  datapath's bundle (y 13480) and the strobe channel's tracks k7 and k8 (y 14690):
  `tools/follow.py` from (13391,14750) north runs to (13431,10010) (the R0 comparator's
  exit) and from (13434,14750) north to (13476,11701) (the R1 comparator's exit). Drawn in
  `trace/trunks.txt`; the labels (former names `h_eq_r0_u`, `h_eq_r1_u`) are now on the real nets.
- **`h_eq_r1` beyond the strobe channel**: track k8's metal (x 13478) turns south-west at
  y 16776, runs down x 13345-13352 to a contact (13345,17645); poly west along y 17647
  under the wide VCC rail to a contact (12805,17647); metal west to x 11851, north to
  y 17476, west to a contact (11240,17475); poly west and then diagonally south-west
  (seen to (10940,17598)): **into the bottom-centre logic**. Not followed further.
- **`rst_lat`** takes the parallel route one line over: x 13435 turns south-west at
  y 16761, down x 13303 to a contact (13303,17688), poly west along y 17691, contact
  (12850,17691), metal west to x 11810, north to y 17514, west to a contact (11288,17517),
  poly west and south-west (seen to (10980,17640)).
- Two more lines run with them (poly y 17557 and y 17603 from pads at (13385,17555) and
  (13425,17600); metal west of x 12805/12850 to pads at (12030,17560) and (12075,17603)):
  not identified, not drawn.
- `h_eq_r0` (track k7) ends inside the strobe channel: contact (13432,15888), poly east
  along y 15889 into the gate column (`notes/blocks/bd1.md`).

The R1 match (end of the displayed part of a line) going to the bottom-centre logic fits
the DISPTMG pad being at the bottom edge; that logic is not traced.

## `ck_out`: the left-edge trunk to its top (2026-11-16)

The bottom trunk (branch (B) of `ck_out`, from the contact (8567,18946)) had been followed
at 1x up the left edge to y 18300. `tools/follow.py`, started at the other end, follows
one metal from (2500,7960) down the left edge (x 2500-2504) and along the bottom to
x 8580: 17,238 px, the same line. Drawn in `trace/trunks.txt`.

- At its top the trunk ends on the pad (2500,7907) of an inverter in the left column of
  the left array (beside upper row 2): `clk_tl` = NOT `ck_out`, the clock of the top-left
  logic (`notes/blocks/tla.md`).
- From the pad it also goes on: west and north on a metal at x 2360-2380 to a contact
  (2365,5847) at the foot of the top-left clusters, then in poly east across a gate under
  the VSS rail at (2620,5849) to a contact (2745,5842). Not followed further.
- Along the left edge the follower lists contact candidates about every 608 px
  (y 8360, 8965, 9573, 10181, 10831, 11440, 12142 ...): the trunk's taps into the left
  column cells of the left array. Not looked at.

## `rst_a` followed west (2026-11-16)

Drawn in `trace/trunks.txt` (last section); views `cache/scratch/bd1/inh1.png` ...
`inh17.png`. From where `trace/bd1.txt` left it at (13480,17150):

| Stretch | Layer | Ends |
|---|---|---|
| south to y 17662, south-west, west along y 17815 under the vertical trunks | poly | pad (12805,17815) |
| west along y 17822, the middle one of three nested Z bends at x 11640-11725, west along y 17650 | metal | pad (11245,17650) |
| west, south-west under ten vertical metals, west along y 17950 | poly | pad (10262,17950) |
| south, short diagonal, west along y 18083, over a pad (10075,18080) | metal | pad (9770,18081) |
| from the pad (10075,18080): north along x 10075, east along y 17770 | poly | pad (10262,17770) |
| north along x 10266, jog at y 17428, north along x 10312 | metal | pad (10310,16950) |
| from that pad west along y 16950 and north | poly | pad (10225,16820) |
| north along x 10225 | metal | ends on a pad with a contact (10226,15912) (`eof`, piece `isrc`, 2026-11-19; the drawing shortened from y 15886) |

**All three ends are followed since 2026-11-19** (`notes/blocks/eof.md`, piece `isrc`): the first is the clear of `bc2`'s latch unit a, the third feeds a metal x 8968 with taps into the gate column x 8650-8800, the second is a gate row at x 10540-10585; no driver on any. As written then, three ends are open: the metal x 10225 north of y 15886; the poly along y 16950 east of
x 10470, into the bottom-centre logic; the bus line west of the pad (9770,18081) (poly
under two vertical metals to a pad at about x 9562, then metal to x 8978 at least). So
`rst_a` is a widely distributed line of the bottom bus, and its driver is at none of
the places looked at so far. The full extraction is unchanged by the new geometry
(one net, no new joins).

On the way: `rst_lat`'s poly from the pad (11288,17517) goes west along y 17515,
south-west to (10960,17640), west along y 17645 over a pad at (10850,17645) on the
vertical metal x 10850, and on west. `h_eq_r1`'s goes west along y 17600 past x 10800.
Neither drawn beyond what the trace had.

## The RA pad drivers' inputs, followed from the pads (2026-11-16, not drawn)

Views `cache/scratch/rdp1/ra0_m.png`, `ra_end_m.png`, `ra_s.png`, `ra_t_a.png`,
`ra_t_m.png`. All metal routes are `tools/follow.py` output.

- `ra0_drv_in`: contact (14935,2090); metal `14850,2097 x14730 y3376 x14996 y3838 x15299
  y4140` to a pad at (15300,4120); poly south along x 15305 to a pad (15305,4762), where a
  metal goes west along y 4764 to x 14338; the poly goes on south to y 4985 and east to a
  pad (15430,4980) with a metal east.
- `ra1_drv_in`: metal `16490,2097 x14965 y2141 x14778 y3333 x15039 y3794 x15342 y4184` to a
  pad (15340,4170); poly south along x 15345 to a pad (15345,4590), where a metal goes west
  along y 4592 to x 14774; the poly goes on to y 4750 and a pad (15385,4762), metal south
  along x 15385 to y 5020 and east.
- A third poly from a pad (15255,4170) (its metal not followed; RA2's by position) runs
  south along x 15255/15215 to a pad (15210,4805); metal east to x 15340 and south.
- Two more metals pass here from the west: `15250,4678 x13692 y4455 x11671` (ends east
  on a pad (15425,4675), poly north) and `15250,4722 x13644 y4500 x11650` (goes on east).

None of these has been joined to the row address selector's outputs (`notes/blocks/ras.md`),
which were followed only to x 7860. The stretch between (x 7860 to 11650, y 4450-4800,
along the top of the central datapath) is the gap.

## Corrections (coordinator, from the handoffs of 2026-11-19)

- Line S (lines 16, 106, 340, 454) does not end in the left-centre logic: from (6690,8366) it runs west
  to (6559,8367), north, west and north through `lc2`'s and `lc1`'s strips without a gate, with one tap
  at (6427,7648), and on into the top-left logic as `rst_ck` (`eof` run 2). S = `rst_ck`.
  R4: part done there (`eof`); chip 1 is damaged on line S at y 16570-16650, 16822, 17483.

## Corrections (coordinator, from the handoffs of 2026-11-19, third batch)

- "source of X": X (`rst_a`) is `lc2`'s first through line (`eof` run 9): the driver
  is at or beyond `lc2`'s east edge (6450,8630).
- `trace/trunks.txt`, `ck_out #1` (`M 10320,17908 x10230`, "followed to x 10230 only"): it lies for 96 px
  on `bd1_n2`'s poly row without a contact and runs on west to a pad at about (9770,17910), with a poly
  beyond to a pad (9595,17905); its end is not drawn (`eof` run 8; R4).

## Corrections (coordinator, from the handoffs of 2026-11-19, fourth batch)

- The signal on track A / line X / the first through line of the left-centre strips, which these notes call a clock, a strobe "once per scan line" or leave without a source, **is the reset**: `rst_a`, the buffered copy of `rst` = NOR(`lpstb_b`, `res_b`) made by `lc1`'s gate 5 (`eof` run 10, piece `isrc5`, firm). `rst_ck`, `rst_rc` and `rst_lat` are further buffered copies of it: high while the RES and LPSTB pins are both low, and only then. The belief "a strobe once per scan line" is withdrawn. So "source of X" is found.
- `res_b` and `lpstb_b` do not end at `lc1`'s NOR: they run on down the left-centre strips and the left bus field to (6366,15000) and (6408,15000) (`eof` run 11, piece `rl`).

## Corrections (coordinator, from the handoffs of 2026-11-20)

- `ck_out #1` "turns left along y 17900-17915 (followed to x 10230; not yet further)": it runs on west, unbroken, to a pad with a contact (9769,17910), then by a poly to a pad (9596,17909) and a metal to a pad (8598,17908), drawn by `eof` (piece `in350`, run 18); from there one metal goes north to the latch behind the ripple counter's clock and a poly west to a pad (8424,17908). Four open ends of `ck_out` there are not followed.

## Corrections (coordinator, from the handoffs of 2026-11-20, `bl0`)

- `res_b` and `lpstb_b` do not end at (6366,15000) and (6408,15000) nor in `bl0`'s gate group: each runs
  on east in poly and south by a track to a pad, (6882,16170) and (6928,16217), and on south in poly
  (drawn to y 16250; `notes/blocks/bl0.md`, piece `pe`). In the gate group they make `lpstb_nres` =
  NOR(NOT `lpstb_b`, `res_b`), which forces the carry into the address counter's row s7.

## Corrections (coordinator, from the handoffs of `busl` run 15, 2026-11-21)

- Taps in the left bus field (R4): none on the one line there between y 8995 and y 15000 (`busl`, under piece `xm`: method and numbers). South of y 15000 and its poly cross-unders are not checked.

## Corrections (coordinator, from the handoffs of `cdp3`, `cdp4` runs 4-15, `eof` runs 36-51 and `regs` runs 5-6, 2026-11-21)

- `rst_lat`'s diagonal from the contact (11288,17517) ("poly west and south-west. Not followed", here and in
  `trace/trunks.txt`): followed by `cdp4` run 12: it ends in a row y 17633-17653 through a pad (10852,17648)
  on the track x 10852, which is `rst_lat` up the east side of the central datapath to y 3592 and into `tr1`'s
  gate row.
- The metal on the track position x 10810 south of y 16430 (a pad (10808,16430), then south to this block's
  piece at y 18458) is a separate metal from `cdp4_w10808`'s track (650 px of bare ground between); y
  16430-18458 of it is undrawn.

## Corrections (coordinator, from the handoffs of `eof` runs 52-54, 2026-11-22)

- `h_eq_r1`, "poly west and south-west" with its diagonal to (10940,17598) (here and in the comment in
  `trace/trunks.txt`): followed by `eof` run 52: the diagonal becomes a row y 17592-17612 west to a column
  x 10432-10448 north, the gate of the pull-down on `h_eq_r1_n` at (10548,17515). `h_eq_r1` is an alias of
  `h_eq_r1`.

## Corrections (coordinator, from the handoffs of `eof` runs 55-62, 2026-11-23)

- The table row `| 10433-10450 | <16880-17689 | metal | ck_out | "ck_out #2" continues up the left side of the
  gate column ... (contacts on it at about y 17234 and 17168 ...`: the `ck_out` metal ends on the pad
  (10439,17238) (the "contact at about y 17234"); the contact at y 17168 is the pad of another metal, the output
  of the NOR `bc2_w14955` = NOR(`rst_lat`, `ck_out`), which runs north from there. `trace/trunks.txt`'s line
  `M 10311,17908 y18473 x10442 y18342 x10398 y17689 x10441 y16880` now ends `y17238` (`eof`, cdc4d7d; open poly
  at y 17206-17218 in both metal shots, no metal in either chip at y 17175-17199; review round 68 of `eof`).
  The stretch y 16885-17168 is `eof`'s metal of that NOR. R53.
- The poly row y 17772 between x 10075 and the pad (10262,17770), and the poly column x 10225 between y 16820
  and y 16950, each have another net's metal (`eof_w16560`, `eof` run 62) lying on them with no contact: that
  metal is not `rst_a`'s.

## Corrections (coordinator, from the handoffs of `eof` runs 63-68, 2026-11-23)

- `rst_a`'s poly row y 16950 (`P 10470,16950 10225,16950 10225,16820`, drawn to x 10470; "the second is a gate
  row at x 10540-10585", "the poly along y 16950 east of x 10470, into the bottom-centre logic"): it runs on to a
  cap at x ~10546 and is a gate of the NOR `eof_w16996` = NOR(`rst_a`, `eof_w17345`, `eof_w16889`) (drawn by
  `eof` run 63, piece `u16996`), one half of a set/reset latch; it does not cross under the rail.
- An undrawn bus metal at y 18420-18440, between bus line L4 (y 18385) and L6 (y 18470), runs east from
  x 10806 (to x 10990 at least); `eof_w16432` (`eof` run 66) joins it from the north at x 10811 by a thin metal
  x 10804-10817 and is not on `rst_ck`'s contact (10810,18470). Its source is in no trace file.

## Corrections (coordinator, from the handoff of `eof` run 71, 2026-11-25)

- "S: output of input-row gate 0", route items 4 and 5 ("Poly down from there (under L5) to a poly link between
  contacts (10810,18470) and (10900,18470)"; "From (10900,18470): bus line L6 left piece right to x 11870:
  gate g5 of the clock block ... and a capacitor rectangle"), and the table row "18460-18480 (L6, left piece)
  ... S": the link reaches the west contact (10810,18470) only. Between the stem's foot (poly x 10832-10859)
  and the east pad's ring (from x 10880) is 10 px of open field, in both metal shots and the clean shot (the
  chip-2 stripped shot's reddish strip there is a fringe). The east pad (10895,18468), the L6 left piece, g5's
  gate and the capacitor rectangle are on `eof_w17734`, whose poly column x 10889-10907 comes down from the
  north (`eof` piece `o734`). The trace was cut in b345eda: `P 10796,18470 x10914 w=24` -> `P 10796,18470
  x10866 w=24`, the east pad's box kept under its contact `C 10900,18470`. So S does not reach the clock
  block; route item 6 (from (10810,18470) west) stands, read at 1x (R4). Evidence: `notes/blocks/eof.md`,
  "Run 71", review round 85.

## Corrections (coordinator, from the handoffs of `bd1` run 3, `bd2` run 3 and `bd3` (R2), 2026-11-27)

- `cs_d`'s taps "seen at y 17170, 16815": they are (16384,16821) (band 1 of `bd2`'s NOR `dbus_le`) and (16384,17169)
  (band B of `bd2`'s read gate `rd_data_e`); `e_b`'s trunk has a tap at (16166,17037) (`bd2`'s E inverter). All three
  drawn by `bd2` run 3.
- `rst_a`'s load at (13627,16626) (the ring on a pad with a poly east along y 16622, which this package and `eof`
  saw undrawn) is drawn by `bd1` run 3: pad, contact (13628,16626), poly row east to x 13760.
- Line X, `trace/trunks.txt` line 159: drawn along y 16992; its centre is y 16998 (`bd3`'s reviewer, R2). Geometry
  only; a metal test run along the drawn line reads the metal's north edge and reports false breaks.

## Corrections (coordinator, from the handoffs of `bd1` runs 4-5, 2026-11-28)

- The correction of 2026-11-19 above ("the signal on track A / line X / the first through line ... **is the reset**"; `rst_ck`, `rst_rc` and `rst_lat` "high while the RES and LPSTB pins are both low, and only then"; "a strobe once per scan line" withdrawn) is itself corrected (`bd1` run 5, piece `eol`; `notes/blocks/bd1.md`, "Run 5"): of the three only the first through line is `rst_a`, the reset. Line X is `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (marked: a load's tie), `h_eq_r0_q` being R0's match latched while `ck_out` is high, and track A is `rst_ck` = NOT `rst_a_n`. So `rst_ck`, `rst_rc` and `rst_lat` are `rst_a` OR NOT `h_eq_r0_q`: high during reset and at every character but the one in which the latched R0 match is high, once per scan line, when they are low (taking `h_eq_r0` as high on a match; the comparator was not re-read). The strobe once per scan line is reinstated, inverted, with the reset folded in; a latch "open only during reset" on these lines is open all line long except in that character. What was concluded from the old reading is Re-read item R59.
- "X (input of gate 0, so S = NOT X)", source "most likely `ck_b`": X is the output of `bd1`'s NOR `rst_a_n` = NOR(`rst_a`, `h_eq_r0_q_n`) (`bd1` runs 1 and 5).
- `ck_out`'s rail x 13703-13727, "contacts (13715,16711), (13716,16565), (13716,16490), (13716,15930)": (13716,16490) and (13715,16711) are the enable gates of `bd1`'s latch on R0-half's match; (13716,16565) is the east end of this block's own wide poly row y 16520-16560 (`bd1` run 4: exactly those three contacts between y 16440 and y 16724; R4).

## Corrections (coordinator, from the handoff of `eof` run 73, 2026-11-29)

- "What S is (believed, not traced)" ("Gate g5 of the clock block takes S and ... puts its output on line B (`ck_b`); g6
  inverts line B onto line A") and Ambiguity A1's last paragraph ("at 5x the two contacts (line B to g6's gate poly at
  11985,18757; the long contact from line A to g6's output at 11965-12030 x 18705-18720) do look real. If so, g5 pulls
  `ck_b` low ..."): the two contacts are not there (no hole in any of the three stripped shots; `notes/blocks/eof.md`,
  "Run 73", piece `g56`; review round 88). g5's output reaches g6's gate only; `ck_g5` = NOT `eof_w17734`, `ck_g6` = NOT
  `ck_g5`; nothing but the clock's driver logic pulls `ck_b` (AMB-062 resolved).
- The table rows and the route that give `ck_a` a second entry at the mid-right array's bottom row (the L6 right piece
  x 12095-12740 "from g6's output poly (x 12110) to contact (12740,18471)", the poly x 12733-12757 from (12740,18471) up
  under the bus field, the poly y 16945-16965 to the contact (12631,16954) and the metal x 12603-12624 up into the bottom
  row): that is `ck_g6`'s line, not `ck_a`'s, since g6 is not on line A (believed until `eof` run 74 draws the column;
  it was then the open join, old name `ck_a_u`). `ck_a`'s route up the array's right edge (line A's end contact (13085,18709), the
  rail x 13013-13037) is unaffected.

## Corrections (coordinator, from the handoff of `eof` run 74, 2026-11-30)

- The correction of 2026-11-29 above ("that is `ck_g6`'s line, not `ck_a`'s ... believed until `eof` run 74 draws the
  column; it is the open join"): the column is drawn (`notes/blocks/eof.md`, "Run 74", piece `l3h`; review round 89), so
  it is no longer believed and no longer an open join. What these notes take for a second `ck_a` route into the
  mid-right array's bottom row is `ck_g6`'s wire to line L3 of the horizontal counter's eight rows: the bus line
  y 18455-18480 ends on a pad with a contact at (12739,18470) (not (12740,18471)), the poly column is x 12733-12756
  (not 12733-12757) and has no tap at any of the 32 metals it passes under (thirty lines of the bottom bus field, the
  wide metal y 17040-17090, `ck_b`'s metal y 16990-17004), it turns west at y 16952 and ends on a contact pad centred
  (12634,16952) (not (12631,16954)), a tab at the foot of L3's metal. `ck_a` has no second route.
- R4: the bus metal y 18455-18480 from g6's pad to the end pad was read by the two-chip test (`tl5_tracks.py h 18467
  12085 12775`) and by the review of run 73: as drawn.

## Corrections (coordinator, from the handoffs of `eof` runs 75-80, 2026-11-30)

- "That contact sits on a wide poly belonging to a row of three large U-shaped poly gates at 6945-7540 x 18750-18940
  ... Not traced", and Not done item 7: traced by `eof` run 80 (pieces `drv1`, `drv2`, `s5756`; review round 95): the
  row (x 6945-7548, y 18595-18956) is **two inverters, `clk_w_n` = NOT `clk` and `clk_w` = NOT `clk_w_n`** (firm);
  the three U shapes are `clk`'s poly, `clk_w_n`'s and `clk_w`'s. Its output goes by a poly column north under the
  bottom bus field to a pad (6950,18038) on the thin metal y 18041, and from there north (`bl0`, `busl`, `lc3`, `lc2`)
  to the NOR that drives `ral_stb`, and east (seen, not drawn) to two gates of `bc1`'s group. The two supply bands
  over the row are drawn only there, and which is which is named from the loads' orientation (`eof`'s Ambiguity 260).

## Re-read R4: state

Moved here from the R4 row of `notes/work-packages.md` on 2026-12-01 (coordinator; the master list's rows are kept
short, `CLAUDE.md`, "Progress and length"). The text is the row's as it stood, one paragraph for each addition; the
last paragraph is new. R4 is: every long run of this package read at 1x in the metal shot only (taps and
cross-unders along bus lines L3-L6, the left bus field, the bottom trunk, each "followed at 1x" stretch).

- open; part done for line S by `eof` run 2 (nineteen contacts measured with `tools/eof_cchk.py`, the long metals followed; not done: taps in poly under neighbouring lines, four contacts bright in one metal shot only, (9777,18425), (6798,17990), (8602,18428), (12849,18384)). Chip 1 is damaged on line S at y 16570-16650, 16822, 17483 (metal missing in chip 1, green in the clean shot; chip 2 whole): mind it in the left bus field (`busl`). From `eof` run 8 (2026-11-19): `ck_out #1` (`M 10320,17908 x10230`, "followed to x 10230 only") lies for 96 px directly on `bd1_n2`'s poly row (trap 13; no contact by text map) and runs on west to a pad at about (9770,17910) with a poly beyond to a pad (9595,17905): its end is not drawn.
- **2026-11-20** (`eof` run 18): drawn on by `eof` to the pads (9769,17910), (9596,17909), (8598,17908), (8424,17908) and north to the clock latch; four open ends of `ck_out` there are not followed (`trunks` (continue))
- **Part done for the left bus field** (`busl` run 15, 2026-11-21): the one line there (`M 6798,16183 y13331 x6862 y8990 ..`) has no tap between y 8995 and y 15000 (`tools/busl_padscan.py`, `tools/tl5_tracks.py`, six places at 4x in four shots); still open for it: south of y 15000 and its poly cross-unders
- **From `eof` runs 55-62 (2026-11-22/23)**: a line drawn at 1x through a pad can be two metals end to end ("ck_out #2"): R53.
- **From `eof` run 71 (2026-11-25)**: one more 1x link was wrong: `P 10796,18470 x10914` joined two pads 90 px apart through `rst_ck`'s stem foot; the east pad (10895,18468) is `eof_w17734`'s, not `rst_ck`'s (cut in b345eda; trap 33). To read at 4x in two shots before they are relied on: `trunks`' other 1x links on that line, `P 9790,18425 x9544`, `P 8615,18428 x8369`, the link at x 7470-7510, `P 10822,18600 x10666`; and the clock notes' "Route of `rst_ck` to the left of the die" (seen at 1x, not in the trace) from the west pad (10810,18470) on.
- **Survey from `bd1` (Matt Godbolt, 2026-11-27; read-only, not reviewed, nothing changed)**: `tools/bd1_audit.py --tiles trunks` (44 tiles) and the flagged spots on four-shot sheets, a starting point, not R4's result. Breaks: ten candidates, all poly crossings or pads, but `trunks.txt:246` (`M` 9435-9475 x 19322-19912) lies about 15 px west of its metal at its south end (the metal is x 9458-9482 there and turns east; geometry). Poly gaps: eight, each a drawn diagonal 10-20 px beside its poly: (10951,17580) on `trunks.txt:275`, (13481,17644) on `:306`, and six along `:200`'s diagonal at (16409-16580, 17865-18037), where three drawn diagonals lie about 15 px north-east of the poly (geometry; to be redrawn before anything is hung on them); no drawn poly crosses open field between two polys. Contacts: of 168 hole-coloured spots under `trunks`' thin metals with no drawn contact, ten have a closed ring in both metal shots (`tools/bd1_ring4.py --audit`), all known taps or crossings: no new tap from the clean shot. It says nothing where the clean shot has interference colours (long stretches of the lines x 13023, x 6798, y 18947, y 18619-18664): those still need eyes at 4x
- **From `bd1` run 4 (2026-11-28; a remark, not a re-read)**: `ck_out`'s rail x 13715, drawn at 1x "with contacts on it", has exactly three contacts between y 16440 and y 16724, at y 16495, 16562 and 16711 (the first and third the enable gates of `bd1`'s latch on R0-half's match, the second the east end of `trunks`' wide poly row y 16520-16560); y 15918-16440 was not looked at in that run
- **From `eof` run 72 (2026-11-25/26, merged 2026-11-29; piece `rl56`)**: the 1x line from `bd1`'s inverter 2 by the contacts (13303,17688), (12850,17691) to (11288,17517), with its poly hop under the seven vertical metals, read in three shots at 3-4x and by the reviewer of round 86: as drawn. The bus piece y 18455-18480 on the clock gate g5 runs 80 px east of `clock`'s drawing to an end pad (11852,18467) (piece `cap5`; R62)
- **From `eof` run 74 (2026-11-29/30; piece `l3h`)**: `clock`'s bus metal y 18455-18480 from g6's pad to the end pad (12739,18470), read by run 73's review (round 88) and again by the two-chip test (`tl5_tracks.py h 18467 12085 12775`: metal in at least one chip from x 12150 to the pad's ring; the first 30 px east of g6's pad are dim over the pad poly's edge, protected pink in the clean shot): as drawn
- **From `eof` run 86 (2026-12-01; piece `t1g`; review round 103)**: `ck_out`'s rail x 13703-13727 from the contact
  (13715,16562) north to the pad (13713,15931) is read (two-chip test, both ends, by the tracer and by the
  reviewer): as drawn. This covers the stretch y 15918-16440 that `bd1` run 4 had not looked at. The route west of
  that contact (`trunks`' wide poly row y 16520-16560 and beyond) is not read.

## Corrections (coordinator, from the handoffs of `eof` runs 88-107, 2026-12-05)

- "A small device on `ck_out` at 10600-10710 x 18390-18525 (a poly ring round a diffusion; not traced)" (item 9 of
  the list and the two mentions before it): drawn by `eof` run 106. It is an inverter of `ck_out`, `eof_w16040`:
  the "ring" is the pull-down's L round the output node and the load's plate north of it; the output leaves by a
  buried contact (10486-10520, 18412-18445) and a poly row west to the pad (10397,18427). Its gate is `ck_out` by
  `trunks`' row `P 10345,18470 x10600` and its contact (10358,18470), looked at at 2.4x only (`eof`'s Ambiguity
  329; R4).

## Run 2 (2026-12-19; the hd6845-runner loop, Claude Fable 5.2): R4 for the bottom bus lines

One batch of five re-read pieces, no new wire and no transistor. Nothing read differs in its connections from the
drawing; three items moved to their places and one uncertain item became firm (`tools/sameconn.py`, both ways:
identical; Review). Views are in `cache/scratch/trunks/` (not in git); every measurement below names its command.
`tools/trunks_cross.py` (what every package draws across a cut), `tools/trunks_stripes.py` (where poly lies under
metal on rows of the clean shot) and `tools/trunks_holes.py` (a pad's hole in the three stripped shots) are new.

### The old Not done list against the present trace

| Item of 2026-11-15/16 | Now | How checked |
|---|---|---|
| source of X; where S goes after (6690,8366) | found (`bd1`: `rst_a_n`; `eof` run 2: `rst_ck` into the top-left logic) | the corrections above |
| `ck_out`'s left-edge trunk, its top and taps | top on `tla`'s pad (2500,7907); thirteen taps drawn by `mal` (y 8337-17719) (corrected 2026-12-22, run 5: fourteen; the cut stopped at y 18320, short of the tap y 18382) | `tools/trunks_cross.py v 2502 7900 18320 C` |
| `ck_out` #1 west of x 10230 and its four open ends | drawn (`eof`, `bc2`) | `tools/busl_mdrawn.py h 17860 8380 9800`: 6 metals, 0 undrawn |
| the track x 10810, y 16430-18458 | drawn (`eof_w16432`, `trace/eof.txt`) | `busl_mdrawn.py h 17500 10770 10870`, `h 17000` |
| the bus metal y 18420-18440 east of x 10806 | drawn (`eof`, `bd1`) | `tools/ports.py --near 10900,18430` |
| `e_b`, `rw_d`, `rs_d`, `cs_d` upper ends | drawn (`bd2`) | `busl_mdrawn.py h 16300 16100 16450`, `h 15700`: 0 undrawn |
| the two unidentified lines y 17557, 17603 | drawn (`regs`) | `busl_mdrawn.py v 12400 17440 17700`: 0 undrawn |
| `res_b`, `lpstb_b` below y 3790; the cell row `clk` feeds; the device on `ck_out` | drawn (`eof`, `bl0`; `eof` runs 80, 106) | the corrections above |

`tools/openports.py --prefix trunks`: no open end on any net this file draws. R52 for this file:
`tools/eof_teeall.py trace/trunks.txt`: 45 segments, 3 hits, none a branch: `:145` at (6814, 16484-16493) is the
shoulder of the pad (6798,16515); `:183` at (16521, 18211-18220) and `:192` at (16568, 18187-18199) are the clean
shot's pink shading to salmon in the 8 px beside a column's edge under the VCC band (`tools/px.py row 18215 16506
16534 3 acid1b,metal,metal1`: 197-199/128-142/98-116 against the column's edge line at x 16524-16530; the same at
`row 18193 16553 16581`), with the columns' edges straight in three shots (view `ctl_cols.png`).

### Piece `sw`: line S (`rst_ck`) from the stem to the left bus field

`P 10857,18370 y18470`, the link, `M 10809,18458 y18612`, `P 10822,18600 x10666`, `M 10693,18601 x10268 y18426
x9764`, `P 9790,18425 x9544`, `M 9570,18426 x8590`, `P 8615,18428 x8369`, `M 8395,18428 x7588`, `P 7613,18428
x7407`, `M 7433,18428 x6784`, `P 6798,18441 y17977`, `M 6798,18003 y16502`, `P 6797,16528 y16157`, `M 6798,16183`
north to y 15000. **As drawn: one wire, fourteen contacts, the stem and six poly hops, no tap and no branch.**

- **Metals** (`tools/t.sh trunks tl5_tracks.py`, both chips): `v 10809 18458 18612`, `h 18601 10268 10693`,
  `v 10268 18426 18601`, `h 18426 9764 10268`, `h 18427 8585 9575`, `h 18428 7583 8400`, `h 18428 6780 7440`,
  `v 6798 16490 18010`, `v 6798 14990 16195`. No stretch without metal in both chips but the pads' rings and bars of
  8-13 px where a poly edge lies beneath: at x 10320-10372 (`ck_out`'s wide poly), x 6895-6969 (two poly columns
  x 6900-6922 and 6940-6965; view `tap6917.png`, four shots: the metal keeps its width, no ring, both columns whole
  in the clean shot), y 15070-15191 (`bl0`'s three rows, `tools/trunks_cross.py v 6798 15000 15260 P`). A 9 px
  blot at (6798,16905) is on chip 2 only (`spot16908.png`); chip 1 alone fails at y 16564-16657, 16817-16836,
  17470-17503, the damage `eof` run 2 recorded.
- **Every pad ring is 16-21 px dark on its east side and 10-14 px on its west**, whichever side the metal arrives
  from (ten pads: the test's stretches above), so the wider side is lighting, not trap 16's sign of a second metal;
  at each pad the arriving metal is seen bright up to the ring on a view.
- **Hops**, each on a view at 4x in `metal`, `acid`, `acid1b` with no trace drawn on it: `hop1_q.png` and
  `hop1_q2.png` (four shots; the row y 18590-18612 under the VCC rail x 10720-10772, pads (10808,18600) and
  (10680,18600) with a hole in the clean shot; the metal x 10798-10820 ends on the south pad, bare ground south and
  east of it), `hop2.png` (row y 18415-18438 under metals x 9635-9690 and 9712-9738), `hop3.png` (under x 8455-8480
  and 8505-8560), `hop4.png` (under x 7465-7515), `col5.png` (the column x 6788-6810 under nine metals,
  y 18030-18395), `hop6.png` (the middle one of three parallel columns x 6760, 6800, 6843 under five buses,
  y 16250-16485). Each row is straight between two pads at one height with its two edge lines unbroken in chip 2's
  stripped shot; no crossing metal has a ring over it; the neighbouring rows are 40 px off. Flanks:
  `tools/eof_tee.py h 18589 18611 10690 10800`, `h 18415 18435 9570 9770`, `h 18418 18438 8395 8590`, `h 18418
  18438 7430 7590`, `v 6788 6808 18000 18415`, `v 6787 6807 16180 16505`: none.
- **The pads' holes** (`tools/trunks_holes.py 10857,18383 10810,18470 10808,18600 10680,18600 9777,18425 9557,18425
  8602,18428 8382,18428 7600,18428 7420,18428 6803,18428 6798,17990 6797,16515 6797,16170 13522,18774 12849,18384
  --r 6`, new: the lowest red minus green inside each pad in the three stripped shots). Chip 1's fringed shot has a
  hole at all sixteen pads of pieces `sw` and `se` (-63 to 2). The clean shot has it at thirteen (-28 to 3) and not
  at (8382,18428) (39 in vivid red poly), (7420,18428) (26) and (6798,17990) (21): those three have the hole in the
  fringed shot (-13, -35, -1) and ring and bright centre in chip 2's metal shot (views `hop3.png`, `hop4.png`,
  `col5.png`), and each is the end pad of a metal (trap 26's converse). Chip 2's stripped shot has it at nine (1 or
  less) and reads 8-25 at the other seven. R4's "four contacts bright in one metal shot only" ((9777,18425),
  (6798,17990), (8602,18428), (12849,18384)) are among these.
- The stub east of the pad (6798,17990) is a closed tab ending at x 6876 (rounded end in three shots, `col5.png`;
  `tools/px.py row 17990 6858 6892 3 metal,acid`). The green rings in the clean shot beside hops 2, 3 and 4
  ((9702,18405), (9702,18447), (8492,18405)) lie in gaps between two metals and are in neither chip-2 shot (trap 2).

### Piece `se`: line S from gate 0 to the stem

`M 13849,18590 y18775 x13508`, `C 13522,18774`, `P 13536,18776 x13202 y18385 x12835`, `C 12849,18384`, bus line L4
`M 12862,18385 x10845`, `C 10857,18383`. **As drawn, no tap.**

- The poly (views `se_clean.png` with every trace, `se_metal.png`, 1.65x; `se_hop.png`, 2.85x, three shots): open
  orange poly in chip 2 from the pad west, a corner at (13202,18776), the column x 13190-13212 north under the VCC
  band, a corner at (13202,18385), the row y 18372-18395 west under `ck_a` (x 13055-13077), `ck_b` (13012-13033)
  and VCC (12890-12985) to the pad. **Three rows cross under those three metals** (y 18340 `ck_out`, y 18385 S,
  y 18425 a third line): each straight, three in and three out in the same order, no ring on a metal over any.
  `tools/eof_tee.py v 13192 13212 18410 18750`, `h 18766 18786 13225 13500`, `h 18374 18396 12870 13180`,
  `h 18329 18351 12825 13115`: none.
- The first metal passes over `padring`'s diffusion (`D 13572,18617:14345,19212`) from y 18622 with no contact
  (`tl5_tracks.py v 13849 18590 18775`: one bar, the diffusion's edge; `h 18775 13508 13849`: the pad's ring only;
  views `se_top.png`, `se_pad.png`). `tools/opendiff.py 12800 18350 13560 18800` lists only fringe patches under
  the VCC band.
- L4 (`tl5_tracks.py h 18385 10845 12862`): bars at `eof_w17734`'s column, `ck_out`'s wide poly and `ck_g6`'s
  column; 41 px dark at x 11836-11877 on its centre line, which lies on the south edge of the box (11833-11877,
  18342-18386) (`eof` run 72, review round 86: no contact). Off the edge line the metal is there in chip 2
  (`tl5_tracks.py h 18392 11780 11930 --half 1`: bars of 17 px at most; L3 the same on `h 18349`).

### Piece `cko`: `ck_out` from the clock block to the rail x 13715, and the ring

`M 10857,19310 y19015 x11030`, `P 11020,19032 y18322 w=40`, L3 `M 11012,18342 x12820`, `P 12792,18340 x13146`,
`M 13132,18352 y16550`, `P 13116,16552 x13730 w=42`, and `M 10356,18568 y18473`, the ring `M 10311,17908 y18473
x10442 y18342 x10398 y17689 x10441 y17238`, `C 10358,18470`, `P 10345,18470 x10600`. **As drawn, no tap.**

- The wide poly column x 11000-11042 (view `l3_col.png`, three shots): whole from the pad (11023,19015) to the pad
  (11027,18340). A dark mark on L6's metal over it at (11030,18471) is on chip 2 only (`tools/px.py row 18471 11004
  11050 4 metal,metal1,acid1b,acid`: chip 1 191-223 bright, the clean shot salmon 204/142/98, chip 2's stripped
  shot solid poly): no contact of `eof_w17734` on `ck_out`.
- The trunk x 13122-13143 (`tl5_tracks.py v 13132 16550 18352`; views `l3_trunk_a.png`, `l3_trunk_b.png`, four
  shots at 1.45x): over plain field from y 16585 to 17100; from y 17109 to 18312 bars of 8-13 px at a 22 px rhythm,
  the edges of the bus field's poly rows, and **no stretch of 14 px or more between the end pads' rings**
  (16566-16582 and 18317-18335, 16 and 18 px): no pad, so no tap (trap 15). Chip 1 is damaged on it at
  y 17669-17793 and 18022-18095 (metal gone, green in the clean shot); there the reading is chip 2's alone.
- The wide poly row y 16530-16572 (view `l3_row.png`): from the pad (13131,16562) under **nine** vertical metals
  (the trace said six) to the rail's contact (13715,16562); no ring on any, no hole in the clean shot. This is the
  stretch R4's last paragraph left unread.
- The ring (view `ring.png`, both metal shots and the clean shot; `tl5_tracks.py` along each of its eight legs: bars
  only, 17 px at most; `tools/busl_mdrawn.py h` at y 17600, 17800, 18310, 18360, 18440: every metal there is drawn).
  **The contact (10358,18470), `eof`'s Ambiguity 329 ("looked at at 2.4x only"), is a contact**: a hole in all three
  stripped shots, like the pad (10355,18555) 85 px south (`tools/px.py row 18471 10330 10384 4
  acid,acid1,acid1b,metal,metal1`: clean shot red equal to green at x 10350-10362 against 213/151 on the poly beside
  it, chip 1's fringed shot 135/152/84, chip 2's 115-140/111-136; control `row 18556`), ring and bright centre in
  both metal shots, at the T of the stem and the ring's bottom side. So `eof_w16040` = NOT `ck_out` stands on a
  read contact. The row `P 10345,18470 x10600` (view `ring_row.png`; `eof_tee.py h 18458 18482 10380 10600`: none).

### Piece `ctl`: the polys of `rw_d`, `rs_d`, `cs_d`

`P 16537,18634 16537,18142 16298,17903 16298,17545`, `P 16584,18592 ...`, `P 16625,18549 ...`: three poly columns
through the VCC band, three parallel diagonals under the nested metals, three columns to the contacts (16298,17558),
(16342,17515), (16385,17560). Had the bundle stepped a track, R/W, RS and CS would be exchanged in `bd2`'s strobe
logic. **It does not: three polys in, three out, in the same order** (views `ctl_ov.png` with every trace,
`ctl_diag_clean.png` at 3.3x, `ctl_diag_c2.png` both chip-2 shots, `ctl_cols.png`): three cream stripes under the
metals, three orange polys between dark edge lines in the open stretch y 18050-18150, two field lanes between them,
nothing joining or ending.

- **Geometry**: the diagonals lie on x - y = -1604, -1539, -1474 in the clean shot (`tools/trunks_stripes.py 16270
  16660 17920 17940 17960 17985 18035`) and -1607, -1541, -1476 in chip 2's metal shot in the open (`tools/px.py row
  18095 16450 16640 2 metal,acid1b,acid`: the midpoints of the edge-line pairs 16472/16504, 16538/16570,
  16602/16636). The second and third were drawn on -1531 and -1462 (`bd1`'s survey of 2026-11-27 had seen it) and
  are now on -1540 and -1475; overlay `ctl_overlay.png`.

### Piece `isl`: the island device on `ck_out`'s branch W

`P 10851,19030 y18948 x10440`, the strip, `C 10465,18987`, the isolated pad. **The strip `D 10438,18800:10497,19005`
is firm** (it was `?D`, "its VCC contact was not looked for"; `bc2` run 13 drew the contact (10463,18753) and the
strip's north end): one outline from that contact to the stub under the island in `metal`, `acid` and `acid1b`
(view `isl.png`), bright green in the clean shot in the open (`tools/px.py col 10467 18770 18930 10
acid1b,acid,metal`: 107-126/144-160/85-100 at y 18820-18900, khaki 156/137/104 and 161/115/102 beside it at x 10415
and 10520; chip 2's stripped shot red over green by 7-11 on it against -3 beside it; `tools/opendiff.py 10400 18780
10540 18940`: 1647 px2). The gate row y 18935-18960 from the corner contact (10853,19015) under the VSS and VCC
verticals to the island is whole (view `isl_row.png`); the island's outline is closed.

### Geometry moved with these pieces

- Line X's top leg: `M 13770,18082 x14543 y16997 ...` (was y 16992; `tools/busl_mdrawn.py v 14000 16960 17030`:
  the metal's body is y 16992-17002; overlay `x_overlay.png`; `bd3`'s reviewer had seen it).
- `clk`'s south end: `M 9465,19912 y19322` (was `M 9435,19902 x9465 y19322`: no metal west of x 9455 at y 19902,
  `busl_mdrawn.py v 9440 19850 19960`; the metal's body is x 9464-9473, `h 19400`, `h 19800`, and it turns east onto
  the clock trace's line y 19892-19912).

## Run 3 (2026-12-21; Claude Fable 5.2): R4 for `ck_b` and `ck_a`

One piece, `ckab`, x 13000-13120, y 16940-18772; images in `cache/scratch/trunks/` (`ckab_*.png`). Nothing was
drawn or moved: `trace/trunks.txt` is as run 2 left it.

### Piece `ckab`: `ck_b` and `ck_a` from lines B and A to the foot of the mid-right array

`ck_b`: `C 13000,18756`, `P 13017,18772 y18455 w=36`, `C 13022,18469`, `M 13022,18482 y16982`, `C 13023,16995`.
`ck_a`: `C 13085,18709`, `P 13102,18724 y18455 w=36`, `C 13108,18471`, `M 13120,18471 x13066 y16952 x13025 ...` as far
as y 16940. **As drawn, no tap.**

- **The five contacts** each have a hole in all three stripped shots and a ring in both metal shots (`tools/px.py row
  Y X0 X1 4 acid,acid1,acid1b,metal,metal1` with `18469 13000 13046`, `16995 13000 13046`, `18471 13086 13130`,
  `18756 12978 13024`, `18709 13062 13108`): at each centre chip 1's fringed shot is green over red (96-152 /
  142-192), chip 2's near neutral (128-177 / 129-178), the clean shot's red about equal to green (152-180 / 135-187)
  against cream poly (198-214 / 151-166) beside it. (13108,18471)'s centre is dim in chip 1's metal shot (95-111,
  neutral) and 156-160 in chip 2's, where (13022,18469)'s reads 195-233: for it the holes decide (trap 26).
- **The two poly columns** x 12999-13035 and x 13084-13120 under the VCC band (view `ckab_cols.png`: both metal shots
  and the clean shot at 3x): each is one cream stripe from its upper pad to its foot pad, with field between them
  (x 13038-13082); no ring in the VCC metal over either; `tools/eof_tee.py v 12999 13035 18485 18740` and `v 13084
  13120 18490 18695`: none. Line A's metal (y 18700-18722) crosses `ck_b`'s column on the way to its end pad with no
  ring: the column's two edges are two dark lines across it. A dark spot in the clean shot at (13008,18640) is a
  blemish: solid poly in both fringed shots (`px.py pt 13008,18640 13020,18600`: red over green 37 and 65, against
  68 and 69 at the second point), bright metal in chip 2.
- **Each poly ends at its pads** (trap 32). North of the upper pads the bus field's southernmost poly row
  (y 18419-18434, another net's; its two edge bars are on both metals) passes, and between it and each pad is
  field: under `ck_b`'s metal the clean shot is pink at y 18440-18446 (187-191/108-115/121-123, blue equal to green;
  `px.py col 13022 18410 18446 6 acid1b`), and north of `ck_a`'s pad, in the open, chip 2's stripped shot is
  148/151/84 and its metal shot plain ground 153/144/78 at y 18446 between two edge lines (`col 13104 18410 18458 6
  acid1b,acid,metal`). South of `ck_b`'s foot open ground y 18776-18788 (`col 13012 18764 18800 6`), south of
  `ck_a`'s khaki field y 18734-18752 (`col 13100 18716 18752 6`).
- **The verticals** (`tools/tl5_tracks.py v 13022 16960 18500`, `v 13066 16930 18490`): bars of 8-13 px at the bus
  field's 22 px rhythm from y 17109 to 18443 and nothing of 14 px or more between the end pads' rings (`ck_b`'s:
  y 17000-17016 and 18447-18464), so no pad and no tap (trap 15). No metal leaves either flank: `tools/busl_mdrawn.py
  v X 16930 18500` at x 12997, 13095 and 13104 finds none, at x 13044 only the jog. One chip alone fails for 20 px
  or more at seven places; the two longest in chip 2 were read across the wire (`px.py row 17258 13040 13100 6
  metal,metal1`, `row 17972 12996 13050 6`): chip 1 has the metal at full brightness, and both flanks are plain
  ground or the row's poly, no arm (trap 41). The clean shot is green over the wires at y 18005-18070 (`ck_a`) and
  18075-18200 (`ck_b`), interference colours on chip 1, and has two round spots at (13017,18142) and (13037,18147):
  both metal shots show the metals there at their width with the same bars (view `ckab_dmg.png`, 4x), and chip 2's
  stripped shot has field at the first spot (118/149/77). There "no tap" rests on the metal shots.
- **`ck_a`'s leg** y 18460-18482 has a dark line 6-8 px wide at x 13076-13080 in both metal shots: the west edge of
  its poly column beneath, not a break (`px.py row 18471 13068 13090 2 metal,metal1`: minimum 93 and 58; the same
  edge under the VCC band, `row 18560`, dips to 73-90 and 56 over 10 px). West of the leg's corner there is bare
  ground to `ck_b`'s pad ring (`row 18471 13030 13066 4 metal,metal1,acid1b`: dark or plain in both metal shots at
  x 13034-13054, the clean shot green at 13050-13054).
- **The jog and `ck_b`'s top pad are two metals** (trap 33; view `ckab_top.png` at 4x, `tools/textmap.py 13000 16926
  13084 17022 3`). The jog's body is y 16947-16959 and the pad's ring begins at y 16981. Between them, at
  x 13000-13030, y 16968-16977 is open poly, the pad's own, which is wider than the pad's metal: orange in both
  metal shots, 152-161/107-116/53-63 in chip 2 and 124-138/66-83/31-44 in chip 1 (`px.py col 13018 16944 16990 3
  metal,metal1`), against 199-234/170-216/91-134 and 220-240/173-179/69-135 on `ck_b`'s metal 30 px south (`col 13022
  17022 17031 3`). The two-chip test has no metal for 31 px north of the pad's centre and for 17 px, the ring, south
  of it (trap 16, test (b)). The pad's poly leaves it west only: pink field north and south of it in the clean
  shot, green open ground east (x 13039-13054).

## Run 4 (2026-12-22; Claude Fable 5.2): R4 for `ck_b`'s west piece, line X, `e_b` and the control lines' metals

One batch of four re-read pieces in x 12500-16840, y 16600-18680; no new wire and no transistor. Nothing read
differs in its connections from the drawing; one end was trimmed to its metal (`tools/sameconn.py`, both ways:
identical; Review). Views are in `cache/scratch/trunks/` (`r4_*.png`, not in git); every measurement names its
command. For each metal: the two-chip test along it (`tools/tl5_tracks.py h|v`), a scan of both flanks 16-18 px
off the centre line for metal leaving it (`tools/busl_mdrawn.py h|v`: none anywhere but the wire's own legs), and a
view of its whole length in both metal shots and the clean shot.

### Piece `ckbw`: `ck_b` west of its top pad (x 12513-13050, y 16890-17010)

`P 13040,16984 x12878 w=34`, `C 12892,16991`, `M 12905,16996 x12523 y16918`. **As drawn, no tap**; the metal's
north end moved.

- **The hop** (view `r4_ckbw_hop.png`, 4x, five shots; `tools/textmap.py 12870 16952 13050 17016 3 --acid`): one
  poly row y 16965-17003 from the pad (13023,16995) to the pad (12892,16991), open poly either side of the wide VCC
  vertical (`mra`'s, x 12935-12979) and cream under it in the clean shot, one orange band in both fringed shots. One
  row in, one out, and nothing beside it to step onto: field north and south of it under the VCC metal (pink in the
  clean shot). The VCC metal over it has no ring and no hole. `tools/eof_tee.py h 16967 17001 12900 13012`: none on
  either flank. A dark nub 12 px wide on the row's north edge at (12941-12953, 16956-16966) (`tools/px.py col 12947
  16944 16974 3 all` against `col 12965`: the edge line 10 px there against 6) has field north of it from y 16953
  and joins nothing.
- **The two contacts**: `tools/trunks_holes.py 13023,16995 12892,16991`: a hole in all three stripped shots (-7,
  -45, -4 and -12, -46, -10 against medians of 17-31); ring and bright centre in both metal shots. The west pad's
  poly leaves it east only: `px.py col 12892 16946 17030 6 acid1b,acid,metal,metal1` has plain ground at y 16952
  (163/132/81 in chip 2) and y 17024 (164/140/90).
- **The metal** (view `r4_ckbw_all.png`, 2.2x, three shots, every trace outlined): `tl5_tracks.py h 16996 12500
  12920` has no metal in both chips only at 12727-12736 and 12752-12759, the two edges of `eof`'s poly column
  x 12733-12757 (`ck_g6`; the metal keeps its width and the clean shot has no hole there), and at the pad's ring.
  West of the corner x 12514 is bare ground.
- **The north end** (geometry): the vertical x 12514-12532 has its body to y ~16925, where the metal runs on
  north-west as a diagonal onto `mra`'s L1 (`mra_l123` at 2,6528: 12502,16909 to 12524,16927 to y 16931).
  `tl5_tracks.py v 12523 16860 17010`: no metal in either chip north of y 16916. The line was drawn to y 16900,
  16 px over bare ground; now to y 16918, still 13 px over `mra`'s end.

### Piece `lx`: line X (`rst_a_n`) (x 13630-14560, y 16600-18200)

`M 13645,16822 x13674 y16600` (on north by `bd1`: `M 13672,16178 y16610`), `C 13655,16822`, `P 13655,16921 y16809`,
`C 13655,16908`, `M 13770,18082 x14543 y16997 x13952 y16907 x13642`, `C 13782,18080`, `P 13781,18165 y18066`.
**As drawn, no tap.**

- **The upper pad (13650,16822)** (views `r4_lx_nw_a.png`, `r4_lx_nw_b.png`, 4x, five shots; `textmap.py 13616 16770
  13716 16850 2 --acid`). Ring x 13630-13670, y 16800-16840, bright centre in both metal shots. The line x 13666-13680
  arrives from the north and runs down the pad's east side: its body ends at the ring (y 16798) in chip 2 and runs
  bright to y 16829 in chip 1, with 12 px of ring slope between it and the centre; the clean shot has protected
  pink at x 13672-13690 beside the pad to y 16840. Ground west and north of the pad, and the line has nowhere else
  to end (trap 16): it is the pad's own. **The clean shot has no hole in this pad** (dark red-brown, lowest red
  minus green 28 against a median of 59); chip 1's fringed shot has one (-54) and chip 2's stripped shot reads 8-16
  at the centre against 30 and more round it (trap 26's converse). `bd1`'s poly column x 13690-13708 passes 6 px
  east of the line and under X's metal y 16907.
- **The hop between the two pads**: one cream column x 13644-13666, y 16840-16890, under a horizontal metal
  y 16860-16876 that is not X's; field west of it, `bd1`'s column east. The lower pad (13650,16907): holes 3, 11,
  -12 against medians 26-40; the metal leaves it east.
- **The legs** (views `r4_lx_west.png` 3x, `r4_lx_top.png` 2x, `r4_lx_east_hi.png` and `r4_lx_east_lo.png` 2.25x,
  `r4_lx_bot.png` 1.65x). `tl5_tracks.py h 16907 13625 13968`: the 22 + 10 px at x 13874-13909 are two 8 px bars at
  x 13876-13882 and 13902-13908 with metal (red 176-215) between (`textmap.py 13850 16886 13930 16930 2 --acid`): the
  edges of `bd1`'s column (`bd1.txt`, `P 13976,16700 ...`), no break. The metal y 16945-16962 south of that leg is
  another wire, plain ground between. `v 14543 16980 18100`: bars of 7-14 px at the rows' 22 px rhythm (the rows of
  `bd3`, `regs` and `cdp4` pass under it in poly), nothing longer, and the clean shot's pink strip is unbroken;
  its green stretches at y 17479-17501 and 18000-18027 lie across the whole view (interference colours). `h 18082
  13755 14560`: chip 1 is damaged at x 13880-13955 (a green blob in the clean shot, x 13858-13998); chip 2 is whole
  there and both flanks are bare.
- **The top leg lies on a poly row** (trap 13): from x 14233 to the corner x 14543, 310 px, X's metal y 16992-17003
  lies lengthwise on `bd3`'s row (`P 14242,16870 y16996 x14687`). No pad, no ring, and the metal keeps its width
  in both metal shots. Red minus green along y 16995-16999 in 4 px means is 36-79 in the clean shot and 37-115 in
  chip 1's fringed shot, but for one spot: 16-17 at x 14284-14291 in the clean shot (`tl5_tracks.py h 16997 13935
  14560`: 14287(6,18)) and 9, 26 at x 14292-14299 in the fringed shot. At 5x in five shots (`r4_lx_top287.png`) it
  is a dark blotch about 10 px across on chip 1's stripped shots with nothing in either metal shot: not a contact
  (a contact of these wires has a pad about 35 px across). Chip 2's stripped shot is pale along the row's centre
  for its whole length (trap 15) and decides nothing.
- **A mark on the east leg at (14538,17722)**: chip 2 has a nick in the metal's west edge (its core is bright
  through), chip 1 a dark blot 12 px long (y 17720-17732, the east edge bright), and the clean shot's pink margin
  bulges 6 px west (`textmap.py 14514 17704 14574 17744 2 --acid`). Under it is field: no row lies between y 17700
  and 17766. It joins nothing.
- **The contact (13782,18080)** (views `r4_lx_se_a.png`, `r4_lx_se_b.png`, 5x, five shots; `textmap.py 13750 18056
  13830 18106 2 --acid`): holes 6, -29, -4 against medians 45, 21, 22. Between the bright centre and the line's
  body (from x 13806) are 16-18 px: the ring's slope x 13788-13792, a half-bright rim 13794-13796 and the pad
  poly's east edge 13798-13802, in both chips; no bare ground, and the clean shot's pink band under the line meets
  the pad's box. Ground west and north of the pad.
- **The poly to gate 0** (view `r4_lx_gate.png`, 3.6x, trace outlined): one column x 13768-13794 from the pad south
  into the VCC band, with a dogleg west at y 18150-18170 onto `inrow`'s gate poly (`P 13765,18150 ...`).
  `eof_tee.py v 13768 13794 18096 18200`: the west flank's hit y 18162-18201 is the dogleg; east none.

### Piece `eb`: `e_b` from its contact to y 17100 (x 16150-16840, y 17100-18140)

`P 16663,18105:16705,18140`, `C 16690,18118`, `M 16677,18118 x16817 y17691 x16170 y16400`. **As drawn, no tap** as
far as y 17100; from there north `bd2` draws the same metal (`M` x 16170, to y 15378) with its tap (16166,17037).

- The contact (views `r4_eb_start_a.png`, `r4_eb_start_b.png`, 3.3x, four shots): holes -11, -42, -3 against
  medians 22-29; pad box 16670-16710 x 18105-18140; the metal leaves east, the wide poly south; ground north.
- `tl5_tracks.py v 16817 17675 18135`: bars at y 17999-18014 and 18021-18031, the two edges of the poly row
  y 18002-18022 (`regs`' pad (16773,18012) west of the line, `cdp4`'s row east of x 16795): `e_b` passes over the
  row beside that pad with beads of metal between the bars and no ring. `h 17691 16155 16830`: eighteen bars of
  7-11 px (and the west corner's), the edges of nine poly columns: the three of `rw_d`, `rs_d`, `cs_d` and
  `cdp4`'s six at x 16518, 16560, 16604, 16647, 16690, 16797 (corrected by review round 3; "ten" before). `v 16170 16390
  17705`: bars of 8-12 px, and the pad at y 17017-17060, `bd2`'s tap.
- Views `r4_eb_row.png` (1.85x), `r4_eb_west.png` (2.05x), `r4_eb_east.png` (2.25x): one metal round both corners,
  no arm, no widening. `bd2`'s poly row y 17160-17180 from its tap on `cs_d` ends under `e_b`'s metal at x 16163
  without a pad (bar of 10 px at y 17153-17163).

### Piece `ctlm`: the metals of `rw_d`, `rs_d`, `cs_d`

`rw_d`: `C 15170,18618`, `M 15157,18619 x16548`, `C 16535,18620`; `C 16298,17558`, `M 16298,17571` north. `rs_d`:
`C 15802,18663`, `M 15789,18664 x16582 y18566`, `C 16582,18578`; `C 16342,17515`, `M 16342,17528` north. `cs_d`:
`C 16428,18535`, `M 16415,18535 x16635`, `C 16622,18535`; `C 16385,17560`, `M 16385,17573` north. **As drawn, no
tap**; the three verticals read from their pads to y 17100, where `bd2`'s drawing of them begins.

- **The nine contacts**: `trunks_holes.py 15170,18618 16535,18620 15802,18663 16582,18578 16428,18535 16622,18535
  16298,17558 16342,17515 16385,17560`: the clean shot -9 to -29 (medians 13-29), chip 1's fringed shot -21 to -55,
  chip 2's -19 to 13 (medians 23-41); ring and bright centre in both metal shots (views `r4_ctl_se.png` 3.2x,
  `r4_ctl_top.png` 4x, `r4_ctl_west.png` 2.05x). Each top pad has its metal north and its poly south and nothing
  else.
- **Below the input row** (views `r4_ctl_east.png` 1.42x, `r4_ctl_west.png`): `tl5_tracks.py h 18619 15140 16565`,
  `h 18664 15775 16600`, `v 16582 18555 18680`, `h 18535 16400 16650`: bars of 12 px and less. `rw_d`'s metal
  passes over `padring`'s four diffusion rectangles (the clean shot's four stretches of about 125 px at x 15352-
  15480, 15526-15654, 16009-16131, 16291-16413; tan and unpitted) and `rs_d`'s over the last two; both pass over
  the poly column x 15920-15945, and `rw_d`'s over `rs_d`'s own poly x 15790-15815 and over `padring`'s poly column
  x 15292-15316 (`padring.txt`, `P 15292.5,18530:15316,18722`; added by review round 3; `px.py row 18619 15284
  15324 4 acid,acid1,acid1b,metal`: solid poly in all three stripped shots, 213-221/166-171 in the clean shot):
  edges only, the metal keeps its width, no ring. `cs_d`'s metal crosses the wide polys of `rw_d` (x 16525-16550) and `rs_d` (x 16572-16596) the
  same way.
- **The verticals** (view `r4_ctl_vert.png`, 2x): `tl5_tracks.py v 16298`, `v 16342`, `v 16385` over y 17090-17590:
  nothing between the pads and y 17190 but the two edges of `bd2`'s poly row y 17160-17180, which starts at
  `bd2`'s tap (16384,17169) on `cs_d` and passes under the other two.

## Run 5 (2026-12-22; Claude Fable 5.2): R4 for `ck_out`'s branches (N) and (B), the bottom and the left-edge trunk

One batch of three re-read pieces in x 2440-10480, y 18470-19320 and x 2340-2560, y 7850-18990; no new wire and
no transistor. Nothing read differs in its connections from the drawing; the bottom trunk's metal was moved 5-6 px
onto its body (`tools/sameconn.py`, both ways: identical; Review). Views are in `cache/scratch/trunks/`
(`r5_*.png`, not in git); every measurement names its command. Two tools are new: `tools/trunks_width.py` (the
metal's width along its length in both metal shots: arms and corners, and the bars where neither chip shows the
body) and `tools/trunks_bars.py` (each such bar matched to the poly rows and contacts that the packages draw
there).

### Piece `con`: branch (N), from the clock block to the ring (x 9290-10380, y 18470-19270)

`M 9390,19251 x9322` (east of x 9380 it is `clock.txt`'s `M 9380,19240:9545,19262`), `C 9337,19253`, `P 9328,19268
y18928 w=38`, `C 9337,18945`, `M 9322,18929 x9900 y18951 x10360 y18914`, `C 10356,18926`, `P 10350,18940 y18540
w=40`, `C 10355,18555`, `M 10356,18568 y18473` (the ring: run 2). **As drawn, no tap.**

- **The four contacts**: `tools/trunks_holes.py 9337,19253 9337,18945 10356,18926 10355,18555`: a hole in all three
  stripped shots (clean shot -4, -8, -10, -17 against medians 14-29; chip 1's fringed shot 7, -37, -46, -25 against
  12-31; chip 2's 5, -4, -8, -3 against 20-29); ring and bright centre in both metal shots (views `r5_con_bot.png`
  3.6x four shots, `r5_con_top_a.png` and `r5_con_top_b.png` 3.9x five shots, `r5_con_poly2.png` 2.55x).
- **The bottom pad (9337,19253)**: the metal leaves east only, over `clk`'s wide poly x 9440-9480 (cream in the
  clean shot, no ring) to the corner x 9530 (`clock`'s). Poly north only; khaki south and west of the pad's box.
- **The wide poly x 9309-9347** (view `r5_con_poly1.png`, 3x, three shots): one column from pad to pad. The VCC
  bus branch y 19100-19150 crosses it: cream in the clean shot, no ring, no hole (the dark blot at (9385,19125) in
  chip 2's metal lies east of the poly, over field). `tools/eof_tee.py v 9309 9347 18965 19235`: none on either flank.
- **The top pad (9337,18945)**: metal east (y 18918-18940), poly south (the column) and west (branch (B)'s row).
  The "second ring" the clean shot shows at (9310,18935) is the row's 20 px of open poly in the gap between the VCC
  pad's bus (east edge x 9294) and the pad's ring (x 9322-9330): `tools/px.py row 18937 9270 9370 4 all` has open
  poly at x 9298-9318 in both metal shots (146-165/99-118/47-58 and 121-154/77-89/37-49) and dark red-brown in the
  clean shot (trap 2). North of the pad: its edge line y 18912, plain ground above.
- **The metal y 18929 / 18951**: `tools/tl5_tracks.py h 18929 9340 9900` has bars only at x 9432-9439 and 9476-9484,
  the edges of `clk`'s wide poly (`P` x 9440-9477 of this file), and the pad's ring. The step is one metal
  in both chips (view `r5_con_step.png`, 2.6x); its leg is x 9892-9908 (`px.py row 18924` to `row 18956`, x 9878-9926:
  the upper piece is bright to x 9906, the lower from x 9894), drawn at x 9890 until review round 4 (2026-12-22), now
  x 9900. At x 9924-9984 chip 1's metal shot has dirt specks and the clean
  shot an interference oval (`tl5_tracks.py h 18951 9880 10380`: chip 1 fails 9932-9968); chip 2's metal is whole
  and both stripped shots of chip 2 and chip 1's fringed one (`r5_con_step_b.png`) have plain field between the
  metal's two edge lines. `tools/busl_mdrawn.py h 18909`, `h 18947` (x 9350-9880), `h 18932`, `h 18970`
  (x 9905-10335): no metal on either flank; `tools/trunks_width.py h 18929 9360 9880`, `h 18951 9900 10340`:
  nothing but the poly's edge and the step.
- **The wide poly x 10327-10370** (view `r5_con_poly2.png`): one column from the pad (10356,18926) to the pad
  (10355,18555), open (dark red) at y 18800-18905 and 18615-18645, cream under `bc2`'s VCC band y 18650-18795 and
  under line S's metal y 18590-18612; no ring and no hole; the band's dark spots lie at different places in the two
  chips. `eof_tee.py v 10330 10370 18790 18900`: none.

### Piece `cob`: branch (B)'s poly row and the bottom trunk to the south-west corner (x 2490-9350, y 18890-19060)

`P 9350,18937 x8552 w=34`, `C 8567,18946`, `M 8582,18952 x5324 y19039 x4608 y18952 x2504` (and on north: piece
`col`), `C 6148,18948 s=24x24`, `P 6148,18962 y18850` (`bl1` draws the same poly on north: `P 6151,18960 y18757`).
**As drawn, one tap**; the metal moved onto its body.

- **The poly row under the VCC pad's bus** (`bc2`'s metal x 8646-9292; view `r5_cob_poly.png`, 1.5x, four shots):
  one row from pad to pad, its two edge lines at constant y 18912 and 18956 across the whole bus in both metal
  shots, a cream band in the clean shot (with interference colours at x 8650-8830). Nothing else lies under the
  bus on these rows to step onto (`tl5_tracks.py rows col 18880 19000 4 8600 8640 8660 8700 8800 8900 9000 9100
  9200 9270 9285 9305`: the poly's run at the same samples in every column).
- **A spot on it at (8818,18941)** (views `r5_cob_spot_a.png`, `r5_cob_spot_b.png`, 4.2x, five shots): chip 2's
  metal has a dark blot with a bright dot, chip 1's is bright there (its blots are at (8835,18943) and
  (8857,18945)); the clean shot has a slanted dark band x 8812-8838 that is not green (`px.py row 18940 8790 8850 4
  all`: 97-146/45-129/21-64), chip 1's fringed shot fringe arcs on solid poly (`trunks_holes.py 8818,18941 --r 12`:
  lowest 18 against a median of 65; the clean shot's 0 and chip 2's -13 lie on the row's two edges). No hole in any
  shot: not a contact of the bus. (Corrected 2026-12-22 by review round 4: this said "the blots differ between the
  chips"; a second blot, at (8838,18948), is dark in both metal shots, 64/43/22 and 90/34/47. Both chip-1 stripped
  shots have solid poly there, 167/121/55 and red over green in the fringed one, and the row's edge lines run
  through: `px.py row 18948 8826 8850 3 all`.)
- **The pad (8567,18946)** (views `r5_cob_pad_a.png`, `r5_cob_pad_b.png`, 3.8x, five shots): holes -66, -30, 4
  against medians 19, 15, 21; metal west, the row east, khaki north and south.
- **The metal** (strips `r5_cob_s1.png` to `r5_cob_s5.png` at 1-1.4x and the jog `r5_cob_jog.png` at 1.6x, three
  shots each, every trace outlined): one metal over field (the clean shot's pink strip) but for the crossings
  below. `tl5_tracks.py h 18947 5330 8560`, `h 19036 4600 5335`, `h 19039 4600 5335`, `h 18950 2490 4625`,
  `v 5319 18940 19050`, `v 4612 18940 19050`; `trunks_width.py h 18952 5335 8555`, `h 19039 4625 5305`, `h 18952
  2520 4600`: no stretch wider than the body, and bars only at x 5570-5579 and 5594-5601, 6130-6144 and 6165-6172
  (the tap's ring), 7349-7356, 7717-7725 and 7740-7748, 3642-3650, each an edge of a drawn poly
  (`tools/trunks_bars.py h 18952 5335 8555`, `h 18952 2520 4600`). `busl_mdrawn.py h 18929`, `h 18965` (x 5335-
  8550), `h 19015`, `h 19051` (x 4630-5305), `h 18932`, `h 18968` (x 2525-4595): no metal on either flank.
- **Geometry**: the metal's body is y 18947-18957 on both long stretches and y 19034-19044 on the jog, the legs
  x 5318-5330 and x 4601-4614 (`busl_mdrawn.py v 6000 18880 19070`, `v 3000 ...`, `v 4975 ...`; `trunks_width.py
  v 5319 18965 19025`, `v 4612 18965 19025`). It was drawn at y 18947, 19033 and 18950 and x 5320 and 4611: 5-6 px
  north of the body and 4 px off the legs. Now `M 8582,18952 x5324 y19039 x4608 y18952 x2504` (overlays
  `r5_cob_jog_ov.png`, `r5_cob_ov.png`).
- **`eof`'s poly row lies under the trunk's north half** from x 7352 to 7548 (`eof.txt`, `P 7352,18916:7548,18956`,
  `clk`'s row; trap 13): view `r5_cob_eofrow.png` (3.3x, four shots) and `tools/textmap.py 7330 18920 7570 18972 4
  --acid`. The metal keeps its width in both chips, with no pad and no ring; the clean shot's band under it is
  cream on every sample (red minus green 40-64) but one spot, (7481,18952), 28: `px.py row 18952 7462 7500 3 all`
  and `... acid1` have 199/171/111 there in the clean shot and solid poly in chip 1's fringed shot
  (`trunks_holes.py 7481,18952 7400,18950 7520,18950 --r 8`: no hole, like the two controls). No contact.
- **The three pad drivers' input polys** (`pads_out`'s, x 3617-3642, 5570-5595, 7717-7742; mosaics
  `r5_cob_x3_m.png`, `r5_cob_x3_m1.png`, `r5_cob_x3_c.png`, 4x): each a poly column crossing under the trunk, cream
  in the clean shot, two bars at its edges in both metal shots and the metal at full width between. `px.py row
  18951` through each in all five shots: solid poly in the clean shot and in chip 1's fringed shot; chip 2's
  stripped shot is near neutral under the metal at x 3629 only (trap 15) and decides nothing there. The clean
  shot's dark blot at (7745,18945) lies east of the poly.
- **The tap (6148,18948)** (view `r5_cob_tap.png`, 4x, three shots): a pad in the line, ring about 40 px across,
  bright centre in both chips, a green hole in the clean shot's box; holes -22, -36, 8 against medians 14, 8, 30.
  The trunk's metal reaches the ring on both sides; the poly leaves north only.
- **`bl1`'s poly row along the north edge** (`bl1.txt`, `P 5261,18865 y18929 x5345 y18862`; views
  `r5_cob_5357.png` 5.6x, `r5_cob_5375.png` 4.2x; `textmap.py 5330 18896 5390 18968 3 --acid`): the row y 18918-
  18940 runs beside the trunk from x 5261 to 5360 and turns north to its own pad; one dark band of about 8 px
  (the row's edge and the metal's) lies between it and the metal's body. The trunk has no pad there and field under
  it (`px.py col 5357 18896 18972 4 all`: 152-159/123-128/114-117 in the clean shot at y 18944-18960). No contact.
- **A mark at (5375,18947)**: both chips' metal shots have a dark mark on the trunk's north edge (a nick in chip 2,
  a blot in chip 1; `r5_cob_5375.png`, `r5_cob_5375b.png`; `textmap.py 5360 18936 5460 18968 4`); all three
  stripped shots have plain field under it. It joins nothing.
- **The south-west corner (2504,18952)**: a plain L (`textmap.py 2484 18924 2560 18976 4`).

### Piece `col`: the left-edge trunk (x 2491-2512, y 7990-18952)

`M ... x2504 y18300`, `M 2504,18310 2500,7990 w=18`; on north by `tla` (`M 2500,7895 y8000`) to the pad
(2500,7910). **As drawn: one metal, fourteen taps (`mal`'s), no other contact.**

- **Width and bars**: `trunks_width.py v 2501 7930 11500`, `v 2502 11500 15000`, `v 2503 15000 18940`: no stretch
  wider than the body in both chips (no arm, no second metal touching); 91 bars of 8-20 px. `trunks_bars.py v 2502
  7930 18940` matches each to an edge of a drawn poly row or to a tap's ring; the five it calls "nothing drawn"
  (y 11667-11676, 11844-11851, 12536-12545, 13187-13194, 15313-15320) are the second edges of `larr`'s rows y 11683,
  11834, 12527, 13179, 15305, which are drawn as arms of polygons (`larr.txt`, `P 2331,11480 y11683 ...` and the
  four like it). The 14 px bar at y 12513-12526 is the north edge of the row y 12527 (`textmap.py 2476 12500 2532
  12556 3 --acid`: solid poly under the metal).
- **The fourteen taps** (mosaics `r5_col_tapsA_metal.png`, `r5_col_tapsB_metal.png`, `r5_col_tapsA_acid1b.png`,
  `r5_col_tapsB_acid1b.png`, 1.95x): the input pads of `mal`'s cells m0 to m13 (`mal.txt`, fourteen `@inst` of
  `ral_cell`; contacts at y 8349, 8955, 9562, 10170, 10821, 11428, 12230, 12924, 13576, 15700, 16395, 17081, 17731,
  18382). The same picture at each: a ring with a bright centre in the line, a cream box with a green hole in the
  clean shot, the cell's poly leaving east, field west of the box. This file's older text said thirteen.
- **Holes**: the clean shot along the centre line (`tl5_tracks.py v`, the same three stretches, last line) is
  green at the fourteen taps and at two more places. (a) y 13742, 8 px, lowest red minus green 20: `larr`'s row
  y 13734-13752 is olive, not cream, under the trunk in the clean shot (137-167/118-143/56-76 against
  208-217/160-171/110-120 at the same family's row y 13093: `px.py row 13744 2486 2520 3 acid1,acid1b,metal,metal1`
  and `row 13093 ...`). The olive fills the row's whole rectangle under the metal, with the row's own outline and
  no patch inside it (views `r5_col_13743a.png`, `r5_col_13743b.png`, 4.2x, five shots; mosaics
  `r5_col_13743_x3_metal.png`, `_metal1.png`, `_acid1b.png`, 5.4x, beside the rows y 13093 and y 12398); the metal
  is the same picture at all three in both metal shots (two bars, full width, no ring), and chip 1's fringed shot
  is red over green by 36-82 on the centre line (x 2495-2504). A stain on the clean shot, not a contact. (b) y 15663-15677, lowest -23: a loop of residue about 15 px across
  on the clean shot just north of the tap y 15700 (views `r5_col_15670a.png`, `r5_col_15670b.png`); chip 1's
  fringed shot is plain there and both metal shots are bright at y 15665-15674 (`px.py col 2503 15650 15690 3
  all`). Not a feature.
- **The 36 poly rows that cross under it** (`mal`'s output rows and force rows, `larr`'s, `bl0`'s, `tl1`'s):
  `trunks_holes.py` at the centre of each crossing with `--r 4`: the clean shot's lowest red minus green is 26-55
  at 35 of them (solid poly) and 19 at y 13743 (above); chip 1's fringed shot 20-47 but at three window edges
  (y 8638, 11111 and 13739, on the rows' north edge lines). Chip
  2's stripped shot is pale under the metal at many of them (trap 15) and is not used.
- **The whole length** (mosaics `r5_col_len_metal.png`, `r5_col_len_acid1b.png`: nine strips of 1,225 px at
  1.06x): one metal; under its body the clean shot's pink strip, with cream where the rows cross and at the fourteen
  pad boxes, and no diffusion. The second vertical metal 45 px west of it in places (x 2455-2470) is the MA
  outputs' and `bl0`'s, each between its own pads.
- **The top** (view `r5_col_top.png`, 3.3x, three shots, every trace outlined): the metal runs on to `tla`'s pad
  (2500,7910) and its arm y 7912; `trunks_width.py v 2500 7925 8030`: nothing; `busl_mdrawn.py v 2484 7930 8030`,
  `v 2518 7930 8030`: no metal on either flank.
- **A buried-contact box against the east edge at y 14092-14135** (found by review round 4, 2026-12-22; this
  section said "no diffusion anywhere" and missed it: `tools/trunks_cross.py` lists what lies within 3 px of the
  centre line, and the box begins 10 px east of it). `bl0`'s box on the west end of the diffusion row y 14113
  (`bl0.txt`, `B 2513,14100:2545,14125`; its outline reaches x 2505 and y 14092-14135) lies against and partly under
  the trunk's east edge. The trunk's east half is dark over y 14095-14134 in both metal shots while its body
  (x 2493-2504) stays bright and keeps its width; the clean shot is vivid green at x 2507-2518 (113/181/95, the
  box's floor: trap 26) and pink under the body. No pad, no ring, no bright centre: a pass-over, no contact
  (view `r5_col_14113.png`, 4.2x, three shots, every trace outlined; `textmap.py 2480 14086 2552 14142 3 --acid`;
  `px.py row 14113 2486 2534 4 all`). A list of every diffusion, buried contact and contact that any package draws
  within the trunk's full width (x 2486-2520 on the left edge; y 18936-18968 on the bottom; the jog; branch N's
  metal) has this box and its row and nothing else but the taps.
- **What `tools/trunks_width.py` does not see**: an arm that leaves from a pad (the ring lies between it and the
  body; `tla`'s arm from the pad (2500,7910) gives nothing). The fourteen taps and the tap (6148,18948) were looked
  at on views for that; none has a metal leaving it sideways. Nor does it see what darkens one half of the metal
  only (the box above): the body's run still holds the centre.

## Run 6 (2026-12-22; Claude Fable 5.2): R4 for the match lines, `h_eq_r1` to the bottom-centre logic, and `rst_a`

One batch of four re-read pieces in x 9740-13500, y 15890-18110 and x 13380-13450, y 13460-14710; no new wire and
no transistor. Nothing read differs in its connections from the drawing; after the review two shapes of `rst_a`
were moved 4-5 px onto their features (its poly diagonal east of the pad (12805,17815) and the pad (10267,17950);
`tools/sameconn.py`, both ways: identical; Review, round 5). Views are in `cache/scratch/trunks/` (`r6_*.png`, not in git); every measurement names its command. The
method is run 5's: `tools/trunks_bars.py` (each bar under a metal matched to a drawn row), `tools/tl5_tracks.py`
(the two-chip metal test and the clean shot's holes), `tools/trunks_width.py --all` (arms), `tools/busl_mdrawn.py`
on both flanks (undrawn metal), `tools/trunks_holes.py` (the contacts), `tools/eof_tee.py` and `tl5_tracks.py rows`
(a poly's branches and steps), then views of every pad, corner, hop and end.

### Piece `h01`: the R0 and R1 match lines (x 13360-13470, y 13440-14730)

`M 13391,13470 y14700 w=18` (`h_eq_r0`), `M 13434,13470 y14700 w=18` (`h_eq_r1`): from `rdp3`'s bundle (`rdp3.txt`,
drawn to y 13480) to `bd1`'s tracks k7 and k8 (`bd1.txt`, from y 14690). **As drawn: two straight metals, no tap.**

- `trunks_width.py v 13391 13440 14730 --all`, `v 13434 ...`: bodies 12 px wide (chip 2 -6..+5), no WIDE stretch.
  `tl5_tracks.py v`: no stretch without metal in both chips but the bars below; no hole in the clean shot on either.
  Chip 1 alone fails on x 13391 at y 14075-14178: a dirt blot on chip 1 at (13385, 14050-14110); chip 2 is whole.
- Two polys pass under both, with no pad, no ring and no hole: hc5's row y 13884-13902 (`mrach.txt`, `P
  13105,13884:13425,13902`; `hcj.txt`, `P 13415,13884:13790,13902`; bars at y 13878-13887 and 13901-13910) and one
  diagonal (`hcj.txt`, `P 14100,14025 x13612 13418,14219`, which `mrach.txt`'s `P 13045,14481 x13158 13425,14212`
  carries on; bars under x 13434 at y 14177-14195 and 14210-14222, under x 13391 at y 14219-14230 and 14254-14268).
- `busl_mdrawn.py h` at y 13500, 13700, 13893, 14100, 14240, 14400, 14600, 14680 (x 13290-13540): every metal is
  drawn (`mrach`, `hcj`, `wrj`, these two); `v` at x 13377, 13405, 13420, 13448: no metal on any flank.
- Views `r6_h01_a.png`, `r6_h01_b.png` (2x; both metal shots and the clean shot): as measured. The dark spot at
  (13432,14508) is on chip 2's metal only.

### Piece `h1`: `h_eq_r1` from track k8 to (10940,17598) (x 10920-13500, y 16560-17700)

`M 13478,16580 13478,16780 13352,16905 13348,17660`, `C 13345,17645`, `P 13360,17647 x12792`, `C 12805,17647`,
`M 12818,17648 x11851 y17476 x11226`, `C 11240,17475`, `P 11250,17476 11062,17476 10940,17598`; on west by `eof`
(`eof.txt`, `P 10432,17602 x10946`: the gate of the inverter that makes `h_eq_r1_n`). **As drawn, no tap.**

- **The metal from k8** (view `r6_h1_diag.png`, 2.4x, three shots): one metal; `bd1` draws it to y 16590. At
  y 16592-16616 it crosses `eof`'s poly row y 16596-16612 (`P 13348,16604 x13562`): two edge bars with dim metal
  between (`px.py col 13477 16560 16632 4 all`: chip 1 207-222/129-167 at y 16604-16608; cream in the clean shot,
  no hole; view `r6_h1_k8.png`, 4x), the same as the neighbouring metal x 13435 on that row: `bd1`'s "23 px break"
  there (its comment on k8) is this crossing. The diagonal's body is on x + y = 30255-30263 from y 16780 to 16910
  in both chips (drawn 30258). The clean shot has interference colours here (`tl5_tracks.py v 13478`: "green" for
  114 px), so the metal shots carry it. Its foot lies over `bd1`'s row y 16896-16914 (`P 13435,16905 x13170 ...`):
  solid poly in all three stripped shots at (13354,16905) (`px.py pt`), the metal no wider. The diagonal also
  crosses `bd1`'s row y 16853-16871 (`bd1.txt:73`, west from the pad (13480,16864)) at x 13397 (found by review
  round 5; this text had only the foot row): `px.py col 13397 16840 16884 4 metal,metal1,acid1b` has the row's two
  edge bars with metal between in both chips and solid poly in the clean shot (123-149/48-72/27-51); no hole
  (`trunks_holes.py 13398,16860`: the minima lie at the window's corners), the metal no wider.
- **The metal x 13343-13352, y 16905-17660**: `trunks_bars.py v 13350 16900 17670` matches every bar to a drawn poly
  row (thirteen rows of `bd1`, `wrs` and `regs`, y 16896 to 17615) or to the end pad's ring; no WIDE; no metal on
  the flanks x 13337 and 13363. The six pads at x 13385 (y 17120 to 17555) are the other lines' and stand 13 px or
  more east of it (view `r6_h1_x13350.png`, 1.6x). Chip 1 has a blot at (13370-13400, 17580-17640).
- **The three contacts**: `trunks_holes.py 13345,17645 12805,17647 11240,17475`: a hole in all three stripped shots
  (clean shot -9, -11, -6 against medians 25, 18, 35; chip 1's fringed shot -43, -57, -40; chip 2's -4, -4, -8
  against 34, 20, 27). Views at 4x in three shots (`r6_h1_padA.png`, `r6_h1_padB.png`) and 3x (`r6_h1_west.png`):
  the pad (13345,17645) has its metal from the north and its poly west, field east and south; the pad
  (12805,17647) metal west and poly east, field north and south; the pad (11240,17475) metal east and poly west.
- **The poly hop y 17638-17656** under the VCC rail (x 12893-12981), `ck_b`, `ck_a` and `ck_out` (x 13020, 13062,
  13132) and four more metals: `tl5_tracks.py rows row 12770 13380 6 17581 17603 17625 17647 17669 17691` has
  poly on the rows 17603, 17647 and 17691 from end to end and none between (no step; three rows in and three out,
  view `r6_h1_hop.png`, 2x, three shots); `eof_tee.py h 17638 17656 12830 13330`: none. The clean shot reads
  yellowish under the three clock trunks (red minus green 17-22 at x 13065, 13124, 13139; trap 15): the metals
  keep their width there, no pad, no ring (view `r6_h1_hopx.png`, 4x, both metal shots and the clean shot).
- **The metals west of the pad (12805,17647)**: bars only where drawn polys cross (`eof`'s column x 12731-12755,
  `regs`' diagonals under the corner (11851,17648) and the leg x 11851, `eof`'s column x 11324-11347 under
  y 17476); no WIDE on any leg; no metal on the flanks (y 17635, 17661; x 11838, 11864; y 17463, 17489). The leg's
  body is x 11848-11859, drawn 11845-11857. Views `r6_h1_corner.png`, `r6_h1_west.png` (3x).
- **The last poly**: west under four vertical metals with no pad, then the diagonal (the clean shot's is about
  5 px south-east of the drawing, as Not done says) to (10940,17598), where `eof`'s row begins.

### Piece `rae`: `rst_a` from `bd1`'s column to the pad (11245,17650) (x 11200-13500, y 17130-17850)

`P 13480,17150 13480,17670 13335,17815 12805,17815`, `C 12805,17815`, `M 12818,17822 x11682 y17650 x11232`,
`C 11245,17650`. **As drawn, no tap.**

- **The poly column x 13471-13489** (view `r6_rae_col.png`, 2.3x, three shots): on from `bd1`'s `P 13480,17083
  y17150` under twelve bus metals of `wrs` and `regs` (y 17128 to 17605), cream under each and open between, the
  metals' width unchanged; `tl5_tracks.py rows col 17140 17665 5 13458 13469 13480 13491 13502`: one column, no
  step; `eof_tee.py v 13471 13489 17160 17655`: none. The six pads at x 13440 are the bus metals' end pads, 15 px
  west of it with field between.
- **The diagonal and the row y 17806-17824** (the diagonal now drawn on x + y = 31150, `P 13480,17150 13480,17670
  13335,17815 12805,17815`: it was on 31142, and the poly is on 31150-31152, beside `regs`' metal of `rd_b7` and not
  under it: review round 5; view `r6_fix_diag.png`, 3x, both stripped shots) (view `r6_rae_row.png`, 1.7x, three shots; `tl5_tracks.py rows row
  12790 13345 6 17793 17804 17815 17826 17837`): one poly to the pad (12805,17815), under the same rail and trunks
  as `h_eq_r1`'s hop, no step, no pad; `eof_tee.py h 17806 17824 12830 13320`: none.
- **The metal** (`trunks_bars.py h 17822 11695 12800`, `v 11682 17660 17812`, `h 17650 11262 11672`): bars only at
  drawn polys (`eof`'s columns x 12731-12755 and x 11324-11347, `regs`' diagonals in the braid); no WIDE; no metal
  on any flank (y 17809, 17835; x 11669, 11695; y 17637, 17663). The Z bend is the middle one of three (view
  `r6_rae_z.png`, 3x): `eof`'s metals x 11637 and x 11722 are the inner and the outer. The clean shot's "hole" at
  (11749,17822) (7 px, red minus green 10) is the field between two diagonals; the metal keeps its width.
- **The two contacts**: `trunks_holes.py 12805,17815 11245,17650`: clean shot -11 and 4 against 27 and 32; chip
  1's fringed shot -47 and -52; chip 2's 0 and 4 against 25 and 33. The pad (11245,17650) at 3.5x in three shots
  (`r6_rae_pad11245.png`): metal from the east, poly west, field north and south; `eof`'s column x 11324-11347
  passes under the metal 80 px east of it with no pad.

### Piece `raw`: `rst_a` from the pad (11245,17650) to its three ends (x 9740-11260, y 15890-18110)

`P 11250,17647 11160,17647 10858,17950 10262,17950`, `C 10267,17950` (at 10262 until review round 5), `M 10266,17938 10266,18058 10240,18083
9762,18083`, `C 10075,18080`, `C 9770,18081`, `P 10075,18080 10075,17772 10262,17772`, `C 10262,17770`,
`M 10268,17782 10268,17428 10312,17428 10312,16940`, `C 10310,16950`, `P 10470,16950 10225,16950 10225,16820`,
`C 10225,16820`, `M 10225,16830 10225,15905`. **As drawn: six contacts, no other tap.**

- **The poly diagonal under ten vertical metals**: `trunks_stripes.py 10780 11300 17640 ... 17960` has it on
  x + y = 28803-28813 on every row from y 17720 to 17920 (drawn 28807), between `bd1_n2`'s (28738-28743; `eof.txt`, piece `n2w`) and
  `regs`' three (28955, 29022, 29085): no step. View `r6_raw_diag.png` (1.9x, metal and clean shot): no pad on any
  metal over it. The row y 17941-17959 to the pad (10262,17950): `eof_tee.py h 17941 17959 10285 10850`: none.
- **The six contacts**: `trunks_holes.py 10262,17950 10075,18080 9770,18081 10262,17770 10310,16950 10225,16820`:
  chip 1's fringed shot -36, -34, -45, -45, -51, -45 against medians 9-22; the clean shot -9, -17, -9, -21, 1, 2
  against 21-50; chip 2's -23, 8, 18, 4, 5, 0 against 25-37. Each has a ring and a bright centre in both metal
  shots.
- **The southern loop** (views `r6_raw_s_m.png`, `r6_raw_s_c.png`, 2.15x; `r6_raw_pad17950.png`, 4x, three shots):
  the metal y 18083 runs from the end pad (9770,18081) through the pad (10075,18080) to the short diagonal and
  north on x 10266 to the pad (10262,17950) (`trunks_bars.py h 18083 9745 10245`: only the two pads' rings and one
  of `regs`' diagonals at x 10203-10245; no WIDE; no metal on the flanks y 18070, 18096). West of the end pad
  there is no metal (`tl5_tracks.py h 18083 9680 9800`); `eof`'s poly (`P 9554,18081 x9770`) leaves it west. The
  poly column x 10066-10084 runs from the pad (10075,18080) north between the two field boxes and east along
  y 17772 to the pad (10262,17770) (`tl5_tracks.py rows col 17770 18085 5 ...`, `rows row 10060 10265 5 ...`; no
  tee). The pad (10262,17950) stands clear of `bd1_n2`'s poly column west of it (`eof.txt`, `P ... 10224,17905
  10224,17992 w=16`), field between (clean shot and chip 2's stripped shot at 4x); its box and contact were drawn 5 px west of the pad and are moved
  (`P 10250,17933:10286,17967`, `C 10267,17950`; review round 5).
- **`eof_w16560`'s metal lies on this net's poly twice and is not on it** (`eof` run 62; read again):
  along y 17777 from x 10070 to its corner (10226,17777), where `px.py row 17776 10196 10300 4 metal,metal1` has
  metal to x 10232, an edge line, open poly at x 10240-10248 (chip 2 132-166/64-124/31-52, chip 1
  125-166/52-87/29-41) and the pad's ring from x 10252: 12 px of poly with no metal; and along x 10226 from
  y 16864 to 16950, where `px.py col 10226 16822 16878 4 metal,metal1` has the pad (10225,16820)'s ring to
  y 16838, open poly to y 16858 and the metal from y 16866 (`tl5_tracks.py v 10225`: 37 px without metal).
- **The metal x 10268 / x 10312** (view `r6_raw_n1.png`, 1.42x, three shots): over plain field from the pad
  (10262,17770) to the jog y 17428 (no bar at all) and from the jog to the pad (10310,16950) (bars only at
  `eof`'s row y 17205-17221); the jog is the one WIDE stretch. North of the jog the track x 10268 has no metal
  for 27 px and more. **North of the pad (10310,16950)** the other metal on x 10312 (`eof.txt`, its corner at
  y 16910) ends its body at y 16916: `px.py col 10312 16896 16952 4 metal,metal1` has an edge line at
  y 16920-16924, ground at y 16928 (144/125/82 and 116/123/59) and the ring from y 16932; `tl5_tracks.py v 10312`
  has 30 px without metal north of the centre against 17 px of ring south of it (trap 16's test (b)): not joined.
- **The row y 16941-16959 and the column x 10216-10234** (view `r6_raw_pads.png`, 2.9x, metal and clean shot): one
  poly from `eof`'s `P 10470,16952 x10546` west through the pad (10310,16950) to the corner and north to the pad
  (10225,16820); `eof_tee.py h 16941 16959 10240 10465` and `v 10216 10234 16840 16940`: none. Three thin metals
  cross the row (x 10268, 10352, 10440) with no pad.
- **The metal x 10225** (view `r6_raw_n2.png`, 1.4x, three shots): 870 px over plain field with no bar, from the
  pad (10225,16820) to `eof`'s pad (10226,15912), north of which there is no metal. It passes `eof`'s pads
  (10262,16385) and (10266,16560) with bare ground between (`px.py row 16385 10208 10276 4 metal,metal1`: edge line
  at x 10236, ground 126-144/88-132/53-75 at x 10240-10244 as at x 10208, the pad's ring from x 10248); `eof`'s pad
  (10180,16128) stands about 20 px west.

R53 names this file's metals in the bottom-centre logic: the three of `rst_a` there (y 18083, x 10268 / 10312,
x 10225) have now had its test (the two-chip test along all of each, across every pad and past both ends).

## Run 7 (2026-12-22; Claude Fable 5.2): R4 for `res_b`, `lpstb_b` and `clk`

One batch of three re-read pieces in x 5150-6740, y 1940-6170 and x 7480-9490, y 18740-19920: the last wires of
this file that R4 had not had. No new wire and no transistor. Nothing read differs in its connections from the
drawing; two metals were moved onto their bodies before the review (`lpstb_b`'s `M 6593,2099 x5330`, 4 px south;
`clk`'s `M 8613,18777 x7487`, 5 px south) and two shapes after it (`res_b`'s `M 6712,2083 y2143 x5264`, 3 px south;
`clk`'s wide poly `P 9460,19348 y18763 x8587 w=40`, drawn 34 wide on y 18760 before: Review, round 6);
`tools/sameconn.py 26b746d9`, the package and all files: connections identical. Views are in `cache/scratch/trunks/` (`r7_*.png`, not in git); every measurement names its command.
The method is run 5's and run 6's.

### Piece `rlt`: `res_b` and `lpstb_b` from `pads_in_top`'s metals to the pads at y 2553 (x 5250-6740, y 1940-2580)

`lpstb_b`: `C 6580,1965`, `P 6582,1952 y2108 w=22`, `C 6580,2095`, `M 6593,2099 x5330`, `C 5343,2093`,
`P 5345,2080 y2566 w=20`, `C 5343,2553`. `res_b`: `C 6710,1965`, `P 6710,1952 y2108 w=22`, `C 6712,2095`,
`M 6712,2083 y2143 x5264` (on y 2140 until review round 6), `C 5277,2140`, `P 5279,2127 y2566 w=20`, `C 5277,2553`.
**As drawn, no tap.**

- **The eight contacts**: `tools/trunks_holes.py 6580,1965 6580,2095 5343,2093 5343,2553 6710,1965 6712,2095
  5277,2140 5277,2553`: a hole in chip 1's two stripped shots at each (clean shot -1 to -22 against medians 11-30;
  fringed shot -22 to -41 against 3-24); chip 2's -24 to 0 at seven and 9 against 38 at (6710,1965). Each has a ring
  and a bright centre in both metal shots (views `r7_top_east.png`, 1.7x, both metal shots and the clean shot;
  `r7_top_west.png`, 2.8x, chip 2's two shots and the clean shot; `r7_pad2553_m.png`, `r7_pad2553_a.png`, 4.5x,
  four shots).
- **The top pads (6580,1962), (6710,1962)**: `pads_in_top`'s metals arrive from the north (`pads_in_top.txt:51`,
  `:53`, drawn to y 1962); each poly leaves south under the supply rail y 2004-2052, salmon under the rail, as one
  column (`tools/eof_tee.py v 6571 6593 1975 2080`, `v 6699 6721 1975 2080`: none); field east and west.
- **The pads (6580,2097), (6712,2097)**: poly from the north; `lpstb_b`'s metal leaves west, `res_b`'s south to the
  corner (6712,2142) and west (`tools/trunks_width.py h 2140 5240 6740 --all`: the one WIDE stretch, x 6703-6713,
  is that leg; no metal east of either: `tools/tl5_tracks.py h 2095 5300 6620`, `h 2140 5240 6740`).
- **The two metals** (view `r7_top_all.png`, 0.84x, metal and clean shot): 1,240 and 1,430 px over plain field
  between the rail and the VSS plane. `tools/trunks_bars.py h 2095 5360 6570`: no bar; `h 2140 5295 6700`: bars
  only at x 5329-5338 and 5353-5361, the edges of `lpstb_b`'s poly column under `res_b`'s metal. No WIDE on either;
  `tools/busl_mdrawn.py h` at y 2080, 2118, 2126, 2160 (x 5230-6760): no metal but `res_b`'s leg at y 2126.
  `lpstb_b`'s body is y 2094-2105 in both chips (drawn on y 2095 until this run, now 2099); `res_b`'s y 2137-2149 (drawn on y 2140 until review round 6, now 2143).
- **`res_b`'s metal over `lpstb_b`'s poly at (5345,2140): no contact.** The metal keeps its width between the two
  edge bars; `trunks_holes.py 5345,2140`: the clean shot's lowest is 23 against a median of 54 (solid poly), and
  the other two shots' lowest values lie at the window's corners, on field (view `r7_top_west.png`). The dark
  spots the clean shot has on both columns at y 2160-2170 lie in the 35 px gap between `res_b`'s metal and the
  plane (trap 2); chip 2's shots have plain poly there.
- **The two poly hops under the VSS plane y 2185-2505** (view `r7_top_hop.png`, 2.5x, chip 1's metal shot and both
  stripped shots): two straight columns x 5269-5289 and x 5335-5355, each from pad to pad; `tools/tl5_tracks.py rows
  col 2110 2590 6 5255 5267 5279 5291 5306 5321 5333 5345 5357 5369` has poly on x 5279 and x 5345 from y 2188 to
  2512 and none on the eight columns beside and between them (no step, no branch); `eof_tee.py v 5335 5355 2110
  2540`, `v 5269 5289 2157 2540`: none. Chip 2's stripped shot has residue over x 5230-5380, y 2250-2420.
- **The pads (5277,2553), (5343,2553)**: poly from the north at both. `res_b`'s metal leaves south. `lpstb_b`'s
  leaves west and turns south at once: `tools/px.py row 2554 5300 5366 3 metal,metal1,acid1b` has the vertical's
  body at x 5312-5324, one dark line of 9 px (x 5327-5333) and the pad's bright centre at x 5336-5345, inside one
  outline; the clean shot's pink (field under metal) runs from the pad into the vertical without a break. No
  metal north of either pad (`tools/trunks_width.py v 5277 2530 6130`, `v 5320 ...`: NONE at y 2530-2548).

### Piece `rlv`: the two verticals down the top-left logic to `tl5`'s bus lines (x 5150-5370, y 2540-6170)

`res_b`: `M 5277,2540 y6068 x5176 w=22`, `C 5190,6065`, `P 5170,6045:5210,6085`, `P 5192,6078 y6160 w=20`.
`lpstb_b`: `M 5356,2553 x5320 y6110 x5218 w=20`, `C 5232,6105`, `P 5216,6090:5252,6124`, `P 5237,6118 y6160 w=20`.
**As drawn: one contact each, no tap.**

- **The bars**: `tools/trunks_bars.py v 5277 2570 6050` and `v 5320 2575 6090` match every bar to a drawn poly row:
  43 rows under each (three of `r9m`, y 2588-2689; 39 of `tl5`, y 2714-5771; `bw`'s y 5576-5594), and under
  x 5277 the north edge of `tla`'s row y 5838-5856 (`rcs_e4`, below). Its three "nothing drawn" bars (y 2666-2676,
  5725-5733, 5769-5776) are the second edges of rows that are arms of polygons (`r9m.txt:40`, `tl5.txt:607`,
  `:612`); the drawn edges it lists without a bar have theirs in `tools/tl5_tracks.py v 5277 2530 6130`, `v 5320
  ...` (bars of 8 px on a 7 px strip). No bar is longer than 16 px (a pad's ring gives two of 15-20 px, 10-30 px
  apart: run 5), and the longest (x 5320, y 5460-5473, 5485-5500, 5658-5672) are rows' edges with dirt on chip 2.
- **No arm, no pad, no hole**: `tools/trunks_width.py v 5277 2530 6130 --all`, `v 5320 ...`: no WIDE stretch but
  `lpstb_b`'s corner (y 6113-6117, west). `tl5_tracks.py v`: no clean-shot hole on x 5277 but the pad's (y 2554);
  on x 5320 one of 8 px at y 5360, which is a dark speck on the clean shot only (`px.py col 5320 5340 5380 4
  metal,metal1,acid1b,acid`: both metal shots bright through it, chip 2's stripped shot plain field).
  `tools/busl_mdrawn.py v` at x 5262, 5292, 5299, 5306, 5335 (y 2570-6130): no metal on any flank or between the
  two but `lpstb_b`'s leg at y 6109-6117.
- **Views** `r7_v_0.png` to `r7_v_3.png` (1.35x, both metal shots and the clean shot, y 2520-6140): two straight
  metals in a channel of parallel ones; the pads at x 5362 (y 2630, 2710, 3070) and x 5235 (y 3640, 4110) are the
  neighbours' (`tl5`'s tracks T3 and T0), with ground between.
- **`res_b`'s metal on `rcs_e4`'s poly, y 5857-6068: no contact.** `tla`'s row (`tla.txt:199`, `P 3575,5847 x5285
  y6855 ...`) arrives from the west and turns south under `res_b`'s metal as a column x 5270-5292. `px.py col 5281
  5836 6060 6 acid,acid1,acid1b`: both chip-1 stripped shots are solid poly on every sample (red over green by
  40-60 and 48-65); chip 2's wanders between 9 and 72 along the whole column (trap 15 (i)), so its neutral patch
  under the corner (`trunks_holes.py 5280,6066`: -2 at the centre; the other two shots' lowest at the window's
  corners) is not a hole. The metal keeps its width; no ring in either metal shot (view `r7_end_m.png`, 3.2x).
- **`lpstb_b`'s west leg over the same column at (5280,6110): no contact**: `trunks_holes.py 5280,6110`: lowest at
  the window's corners in all three shots; `px.py col 5280 6030 6130 4 acid,acid1,acid1b,metal,metal1`: solid poly
  at y 6106-6118 in each stripped shot, metal bright between the column's two edge bars (x 5267-5270, 5291-5294).
- **The two end pads** (views `r7_end_m.png`, `r7_end_a.png`, 3.2x, four shots; `r7_end_t.png`, the overlay):
  `trunks_holes.py 5190,6065 5232,6105`: clean shot -18 and -19 against 15 and 23, chip 1's fringed shot -39 and
  -38, chip 2's -1 and -4 against 32 and 29. Each has its metal from the east and its poly south; field north and
  west. `px.py row 6111 5222 5300 3 metal,metal1,acid1b,acid` (`lpstb_b`'s leg at its pad): centre x 5228-5237, a
  dark line, a bright sliver at x 5246-5249, a dark line, metal from x 5258; `px.py row 6067 5180 5230 3` (`res_b`'s
  at its pad) is the same picture (centre 5186-5195, sliver 5204-5207, metal from 5216): the ring and the pad
  box's edge under the metal. No metal west of either pad (`trunks_width.py h 6068 5140 5300 --all`, `h 6110 5180
  5345 --all`; the WIDE at x 5144-5149 is `tl5`'s metal to T0's south pad (5148,6108)).
- **Bus line 3 against line 4's pad**: `res_b`'s poly column x 5182-5202 passes 14 px west of `lpstb_b`'s pad box.
  `px.py row 6100 5194 5226 2 acid1b,acid,acid1,metal` and `row 6124 ...`: the clean shot is green
  (131-142/144-159/75-99) for 8 px at x 5206-5214 between two dark lines, chip 1's fringed shot green at
  x 5212-5216, and chip 2's metal shot has lighter ground at x 5210-5214 between two edge lines: field, two nets.
- **South of the pads**: both polys go on under the metal y 6140-6165 as `tl5`'s lines (`tl5.txt:640`, `:641`, from
  y 6150; `eof`'s from y 6345); `eof_tee.py v 5182 5202 6090 6160`, `v 5227 5247 6128 6160`: none.

### Piece `clk`: `clk` from the clock block's line to the pad (7500,18772) (x 7480-9490, y 18740-19920)

`M 9465,19912 y19322 w=20`, `C 9467,19335`, `P 9460,19348 y18763 x8587 w=40` (w=34 on y 18760 until review round
6), `C 8600,18770`,
`M 8613,18777 x7487`, `C 7500,18772`, `P 7495,18760:7540,18800`. **As drawn: three contacts, no tap.**

- **The metal x 9462-9473** (view `r7_clk_v.png`, 1.9x, both metal shots and the clean shot): 560 px over plain
  field from the corner at y 19892-19912 (`clock`'s line; run 2) to the pad. `tools/trunks_bars.py v 9465 19345
  19900`: no bar but the pad's ring; `trunks_width.py v 9465 19290 19935 --all`: WIDE only at the corner (east);
  `busl_mdrawn.py v 9450`, `v 9482` (y 19300-19930): no metal but `clock`'s line. At y 19680-19705 chip 1 has a
  blister (`tl5_tracks.py v 9465`: chip 1 fails 19682-19707, the clean shot green for 39 px; `px.py col 9467 19668
  19722 6 metal,metal1,acid1b,acid`: chip 2's metal bright but for one speck at y 19692, its stripped shot plain
  field; view `r7_clk_blot.png`, 4.2x: an oval of interference colour with no edge, the metal no wider, no ring).
- **The three contacts**: `trunks_holes.py 9467,19335 8600,18770 7500,18772`: clean shot -10, -18, -14 against
  medians 19-23; chip 1's fringed shot 1, -26, -47 against 15-24; chip 2's 1, -3, -23. Ring and bright centre in
  both metal shots at each (views `r7_clk_pcol.png`, `r7_clk_c8600_m.png`, `r7_clk_c8600_a.png` 2.75x four shots,
  `r7_clk_c7500.png` 3.5x three shots).
- **The wide poly column** (view `r7_clk_pcol.png`, 1.9x, chip 2's two shots and the clean shot): one column from
  the pad (9467,19335) to the corner at y 18741-18785, edge lines at x 9436-9440 and 9480-9484 (`px.py row 19000
  9408 9512 4 acid1b,acid,metal`: khaki field up to both lines). Three metals cross it with no contact: `clock`'s
  `ck_out` line y 19240-19262, the VCC bus branch y 19095-19145 and this file's `ck_out` metal y 18918-18940
  (`trunks_holes.py 9460,18927 9460,19120 9460,19251 --r 14`: the clean shot's lowest is 21-36 against medians
  52-60; `trunks_width.py h 18927 9390 9530 --all`, `h 19251 ...`: only the poly's east edge bar, no WIDE).
  `tools/eof_tee.py v 9443 9477 18790 19330`: none. `tools/opendiff.py 9400 18730 9520 19350`: only slivers in
  the margins of the metals above and of the VCC bus branch (interference colours), no diffusion beside the poly.
- **The poly row y 18741-18785** (view `r7_clk_prow.png`, 1.38x, three shots): open (dark red) from the corner to
  x 9295, then under the VCC pad's bus (`bc2.txt:967`, x 8646-9292) to the pad (8600,18770): cream in the clean
  shot from x 8700 east, the bus's metal with the row's two edge lines along it in chip 2. At x 8625-8700 the
  clean shot has residue; `px.py col` at x 8630, 8660, 8680, 8700, 8760 (y 18732-18796, both metal shots) has the
  two edge lines at y 18740-18744 and y 18784 at every one, and both metal shots show open poly from the pad's
  ring to the bus's edge (view `r7_clk_c8600_m.png`). `tl5_tracks.py rows row 8560 9500 10 18730 ... 18790`: poly
  on the rows 18750-18770, none on 18730, 18740, 18780, 18790; `eof_tee.py h 18743 18777 8620 9430`: none.
- **The metal y 18772-18782** (view `r7_clk_m.png`, 1.08x, both metal shots and the clean shot): 1,090 px over
  field. `trunks_bars.py h 18777 7515 8585`: bars only at x 8500-8510 and 8544-8552 (`eof`'s wide column,
  `eof.txt:8208`: cream in the clean shot, the metal no wider, `trunks_holes.py 8527,18777 --r 14`: lowest at the
  window's edge) and at the west pad; `trunks_width.py h 18772 7440 8640 --all`: no WIDE; `tl5_tracks.py h 18777
  7440 8640`: no stretch without metal but those; `busl_mdrawn.py h 18757`, `h 18787` (x 7440-8640): none. Its
  body was 5 px south of the drawn centre line (now `M 8613,18777`).
- **The west pad (7500,18772)**: metal from the east, over the pad box's east edge (bars x 7520-7527 and
  7546-7553); poly south (`eof`'s wide column `P 7508,18756:7548,18956`, which draws the same contact as `C
  7513,18773`); field north and west; no metal west of it (`trunks_width.py`: NONE x 7440-7506).


## Run 8 (2026-12-22; Claude Fable 5.2): R4 for the second drawings north of y 17100 and `ck_a`'s rail; R11

One batch of four re-read pieces: `e_b`, `rw_d`, `rs_d` and `cs_d` north of y 17100 (x 16140-16410, y 16140-17120),
`ck_a`'s rail (x 12990-13100, y 12900-16960) and the file's cases of `tools/padjoin.py` (R11). No new wire and no
transistor; **nothing read differs from the drawing, and no shape was changed** (comments only; `tools/sameconn.py`
against the commit before the run, package and all files: identical). Views are in `cache/scratch/trunks/`
(`r8_*.png`, not in git); every measurement names its command. Method as in runs 4 to 7: the two-chip test along
each metal (`tools/tl5_tracks.py v`), a scan of both flanks for metal leaving it (`tools/busl_mdrawn.py v`), the
hole test at every contact and crossing (`tools/trunks_holes.py`), and views.

### Piece `ebn`: `e_b`, y 16400-17100

`M 16677,18118 x16817 y17691 x16170 y16400`: its last leg north of y 17100, where `bd2` draws the same metal
(`bd2.txt`, `M` x 16170, to y 15378). **As drawn: this file's drawing lies on that metal; one tap, `bd2`'s
(16166,17037).**

- `tl5_tracks.py v 16170 16100 17120`: bars of 8-12 px (the edges of the poly rows under it), the tap's ring
  (y 17017-17034, 17040-17060; the clean shot's hole at y 17038), and 15 + 9 px at y 16372-16387, 16394-16403.
  The bright core is x 16164-16173 (`busl_mdrawn.py h 16500 16140 16410`, `h 16950`): drawn on x 16170.
- **The 15 px at y 16372-16403 are a crossing, not a pad** (view `r8_eb_x388.png`, 3.2x, four shots): `bd2`'s
  row y 16377-16399, which ends on the pad (16211,16388) 40 px east. Chip 2's metal shot is dim over the row
  (151-187/112-149/41-72 at x 16164-16170, `tools/px.py row 16388 16146 16200 3 metal,metal1,acid1b`), chip 1's
  bright (206-237/129-155), as both are at the crossing y 16302 (`row 16302`: 216-229/158-198 and
  207-221/122-129); the metal's two edge lines are at x 16155-16158 and 16176-16182 on both rows in both chips,
  and the clean shot is cream (218-224/167-177) across the track. `trunks_holes.py 16170,16388`: clean shot 47
  against a median of 60, no hole (the tap: -6 against 24, chip 1's fringed shot -40).
- **Thirteen rows pass under the metal between y 16160 and y 17000 with no contact**, nine of them south of
  y 16400, where this file draws it (views `r8_ctl_n.png`, `r8_ctl_s.png`: both halves at 2.4x, chip 2's metal
  shot and the clean shot, every package's trace outlined): y 16171, 16302, 16345, 16388, 16431, 16561, 16603,
  16690, 16733, 16819, 16864, 16912, 16992. ("Twelve" until review round 7: the list had skipped `bd2`'s row
  y 16722-16740 to the pad (16205,16730); `trunks_holes.py 16170,16733 --r 8`: 49 against 60.) At each the metal keeps its width with two bars and a bead; the clean
  shot has solid poly (`trunks_holes.py ... --r 8`: 37-48 against medians of 54-60 at eleven; 26 at y 16431, where
  the window's lowest point is the metal's east edge, x 16178, and the centre is cream, 222-229/169-175:
  `px.py row 16431 16160 16184 3 acid1b,metal`; the hole test was run at twelve of the thirteen before the review and
  at y 16733 after it).
- Flanks: `busl_mdrawn.py v 16152 16100 17120`, `v 16188`: no metal.

### Piece `ctln`: `rw_d`, `rs_d`, `cs_d` north of y 17100

`M 16298,17571 y16200`, `M 16342,17528 y16593`, `M 16385,17573 y16160`; `bd2` draws the same three metals
(`M 16298,16030 y17100`, `M 16342,16593 y17100`, `M 16385,16161 y17100`) with their contacts. **As drawn: each
lies on its metal and has `bd2`'s contacts and no other.**

- `rw_d` (`tl5_tracks.py v 16298 16100 17120`): two taps, (16298,16302) and (16296,16690) (rings 16-18 px either
  side of a hole, -18 and -13 in the clean shot), one metal through each pad (views: the body above and below
  each ring). It runs on north of y 16200 to its top pad (16297,16040), `bd2`'s; this file stops at y 16200.
- `rs_d` (`v 16342`): **the metal ends on its top pad (16343,16603)**: ring y 16608-16626, the hole at y 16605,
  and no metal in either chip from y 16599 north to y 16348 (251 px of bare ground; the poly row leaves the pad
  west). North of that another metal lies on the same track (x 16340, from the north to the pad (16343,16344) of
  `bd2`'s output band): two metals end to end with 230 px between (trap 33), as the trace has had it since
  `bd2` measured the end.
- `cs_d` (`v 16385`): taps (16386,16430), (16384,16821) (and (16384,17169), read in run 4), and the top pad
  (16386,16171): no metal in either chip north of y 16166; the pad's poly (band T) leaves west.
- **The eight contacts** (`trunks_holes.py 16166,17037 16298,16302 16296,16690 16386,16171 16386,16430
  16384,16821 16343,16603 16297,16040`): the clean shot -6 to -40 (medians 9-24), chip 1's fringed shot -39 to
  -52; ring and bright centre in chip 2's metal shot on the views. **The crossings** (`trunks_holes.py` at `rw_d`
  y 16171, 16345, 16431, 16603, 16819, 16864; `rs_d` 16819, 16864; `cs_d` 16864): clean shot 40-50 against medians
  54-60: solid poly, and no pad on the views. The row y 16854-16874 passes under all four and on east.
- Flanks: `busl_mdrawn.py v X 16100 17120` at x 16277, 16320, 16364, 16406: no metal. Bright cores x 16293-16303,
  16338-16343, 16380-16389 (`busl_mdrawn.py h 16500`, `h 16750`, `h 16950`): drawn on 16298, 16342, 16385.

### Piece `ckar`: `ck_a`'s rail, y 12921-16952

`M 13120,18471 x13066 y16952 x13025 y12921 w=21`, its last leg; the contacts on it are `mra`'s: the top one
(`C 13021,12939`) and the pad contact of the column-4 cell in rows r11 to r18 (`mra_col4`, tags `hc7` to `hc0`:
(13017,13166), (13018,13644), (13018,14120), (13018,14597), (13018,15140), (13018,15617), (13018,16094),
(13019,16571)). **As drawn: one metal from the jog to the top contact, through eight pads, with no other tap.**
This is the first half of R53 for this line ("a contact to a poly going left at every row").

- **The eight taps are one picture** (mosaics `r8_ckar_taps_metal.png`, `_metal1.png`, `_acid1b.png`: the rectangle
  (12986,13116) 76 x 110 at the eight rows, 2.2x): a pad about 40 px across under the 24 px rail, ring and bright
  centre in both metal shots, the green hole in the clean shot, the pad's poly arriving from the west, and the
  rail's body above and below each ring. `trunks_holes.py` at the nine contacts: the clean shot -8 to -29 (medians
  0-17), chip 1's fringed shot -23 to -59.
- **One metal through each pad** (trap 33; R53's test). On the rail's centre line the two-chip test has 56-58 px
  without metal at each tap (`tl5_tracks.py v 13025 12890 16975`), because the pad's centre lies 7 px west of it;
  on the pad's own line (`v 13018 ... --half 2`) each tap reads ring 16-18 px (24 at r15), bright centre, ring
  24-29 px. The longer south side is the ring, the pad poly's south edge and the north edge of node D's box
  (`mra`'s strip under the rail) together. Just outside each ring the metal is there in both chips
  (`busl_mdrawn.py h Y 12990 13060` at 26 px north and 40 px south of each tap: one metal x 13017-13033 on fifteen
  of the sixteen rows). The sixteenth, y 14160, has a blemish on chip 1 at (13015-13024, 14156-14172) (red 80-152;
  `px.py row 14160 13006 13044 3 metal,metal1`), where chip 2 is bright (192-228); both chips have the metal again
  at y 14176.
- **Between the taps** the test has eight stretches of 17-23 px, each 146 px north of a tap: `mra`'s dog-leg poly
  row (`P 12760,9903:13010,9923` and the stepped polygon after it, in the cell) passing under the rail, its two
  diagonal edges (mosaics `r8_ckar_m146_metal.png`, `_acid1b.png`, 2.2x: no pad, cream poly with no hole, the
  metal keeps its width). Nothing else of 14 px or more. A second poly row of `mra` passes under the rail about
  75 px north of each tap (its two edge bars are under 14 px; no pad, no hole: review round 7).
- **No arm** (mosaics `r8_ckar_rows_metal.png`, `_acid1b.png`: the rectangle (12972,12916) 112 x 482 at the eight
  rows, 1.45x; views `r8_ckar_gap.png`, 3x, for y 14805-14910, which the row panels leave out, and
  `r8_ckar_foot.png`, 2.6x, for y 16785-16975): `busl_mdrawn.py v X 12900 16975` at x 12996, 13004: none; at
  x 13046, 13052: the jog only. A pad of another wire lies east of the rail at (13072 on, 14852-14880), with
  33 px of bare ground between.
- **The top** (view `r8_ckar_top.png`, 3.3x, four shots): the rail ends on a pitted diffusion box (13003-13049,
  12918-12965) with ring and bright centre; ground north and east, the diffusion cross-under leaves west. No
  metal north of y 12930. For 12 px south of the ring chip 2 is dim (156-175/106-137 at y 12980-12992,
  `px.py col 13022 12964 13030 4 metal,metal1`), chip 1 bright (186-243), and the clean shot protected pink
  between edge lines at x 13012 and 13033 (`px.py row 12982 13000 13050 3`).

### Piece `r11`: the file's cases of `tools/padjoin.py`

Eight contacts that one metal item covers and another only grazes. All joined as drawn.

- Six of `bd2`'s contacts under this file's copies of `rw_d`, `cs_d` and `e_b`: (16298,16302), (16296,16690),
  (16386,16430), (16384,16821), (16384,17169), (16166,17037). One metal drawn twice, 17-18 wide through a 30 px
  pad; the metal is on both sides of each ring (pieces `ebn` and `ctln`; run 4 for (16384,17169)).
- `eof`'s (10439,17238) under `M 10311,17908 ... x10441 y17238`: the line's own end pad (view
  `r8_r11_17238.png`, 3.3x, four shots). `tl5_tracks.py v 10441 17150 17330`: metal from the south to y 17257, a
  ring of 17 px, the bright centre; north of the pad 55 px of open poly row to the next pad (17175-17230, `eof`
  run 55's two metals). Holes -1, -47, -16 against medians 27, 12, 32.
- (10358,18470), the T of the stem `M 10356,18568 y18473` and the ring's bottom side: `tl5_tracks.py v 10356 18430
  18585` has a ring of 16 px on the stem's side, `h 18473 10300 10455` 15 and 9 px on the through line's sides;
  holes -25, -32, -15. Read on 2026-11-16 (the master list's R11 row) and in run 2.

## Ports

`ports.d/trunks.txt`: the ends of the wires runs 2 to 7 read.

| Name | Layer | Place | Direction | Note |
|---|---|---|---|---|
| `rst_ck` | M | (13840-13858, 18590) | in | from `inrow`'s gate 0 |
| `rst_ck` | M | (6690, 8357-8375) | out | on by `eof`'s link F into the left-centre strips |
| `ck_out` | M | (10847-10867, 19310) | in | from the clock block's vertical metal |
| `ck_out` | M | (13703-13727, 15918) | out | the rail's top; `bd1`'s and `eof`'s gates on it |
| `ck_out` | P | (10600, 18458-18482) | out | the gate of `eof`'s inverter `eof_w16040` |
| `ck_out` | M | (10230, 17900-17916) | out | on by `eof` (piece `in350`) |
| `ck_out` | M | (10432-10450, 17238) | out | the pad of `eof`'s poly row |
| `rw_d` | P | (15162-15187, 18555) | in | from `inrow`'s inverter group |
| `rw_d` | M | (16290-16306, 17400) | out | into `bd2`'s region (drawn on here to y 16200) |
| `rs_d` | P | (15790-15815, 18555) | in | from `inrow`'s inverter group |
| `rs_d` | M | (16334-16350, 17400) | out | into `bd2`'s region (its end is (16342,16593)) |
| `cs_d` | M | (16415-16441, 18535) | in | from `inrow`'s inverter group |
| `cs_d` | M | (16377-16393, 17400) | out | into `bd2`'s region (drawn on here to y 16160) |
| `ck_b` | M | (12985, 18745-18768) | in | the clock block's line B, at its end contact (13000,18756) |
| `ck_a` | M | (13070, 18700-18722) | in | the clock block's line A, at its end contact (13085,18709) |
| `ck_a` | M | (13013-13037, 16940) | out | the rail up the mid-right array's right edge (drawn on here to y 12921) |
| `ck_b` | M | (12514-12532, 16918) | out | onto the diagonal of `mra`'s L1 (its port (12524,16931)) |
| `rst_a_n` | M | (13664-13684, 16600) | in | line X: from `bd1`'s vertical x 13672 |
| `rst_a_n` | P | (13768-13794, 18165) | out | line X: onto the gate poly of `inrow`'s gate 0 |
| `e_b` | P | (16663-16705, 18140) | in | the wide poly from `inrow`'s E buffer, under the contact (16690,18118) |
| `e_b` | M | (16162-16178, 17400) | out | into `bd2`'s region (`bd2` draws it from y 17100, with its tap (16166,17037); drawn on here to y 16400) |
| `ck_out` | M | (9390, 19241-19261) | in | branch N and B: from the clock block's metal y 19240-19262 (`clock.txt`, `M 9380,19240:9545,19262`) |
| `ck_out` | P | (6136-6160, 18936) | out | the tap (6148,18948)'s poly, north into `bl1`'s cell (its port (6151,18948): gates CK1) |
| `ck_out` | M | (2491-2512, 7990) | out | the left-edge trunk's top: on by `tla`'s metal to the pad (2500,7910), the gate of the inverter that makes `clk_tl`, and the arm y 7912 |
| `ck_out` | M | (2504, 8349) and thirteen more | out | the fourteen taps of the left-edge trunk: the input pads of `mal`'s cells m0-m13, at y 8349, 8955, 9562, 10170, 10821, 11428, 12230, 12924, 13576, 15700, 16395, 17081, 17731, 18382 (contacts drawn by `mal`) |
| `h_eq_r0` | M | (13382-13400, 13470) | in | from `rdp3`'s bundle (the R0 comparator's exit; `rdp3` draws the metal to y 13480) |
| `h_eq_r0` | M | (13382-13400, 14700) | out | onto `bd1`'s track k7 (`bd1` draws it from y 14690) |
| `h_eq_r1` | M | (13425-13443, 13470) | in | from `rdp3`'s bundle (the R1 comparator's exit) |
| `h_eq_r1` | M | (13425-13443, 14700) | out | onto `bd1`'s track k8 |
| `h_eq_r1` | M | (13472-13484, 16580) | in | from `bd1`'s track k8 (`bd1` draws it to y 16590) |
| `h_eq_r1` | P | (10940, 17589-17607) | out | on west by `eof`'s row y 17592-17612 to the gate of the inverter that makes `h_eq_r1_n` |
| `rst_a` | P | (13471-13489, 17150) | out | on north by `bd1`'s poly to its pad (13480,17083), toward the gate of `rst_a_n`'s driver |
| `rst_a` | P | (10470, 16941-16959) | out | on east by `eof`'s row to x 10546 |
| `rst_a` | M | (10219-10231, 15905) | out | ends on `eof`'s pad (10226,15912) (its link G) |
| `rst_a` | P | (9770, 18072-18090) | in | `eof`'s poly west from the pad (9770,18081) (its link H): the way `rst_a` arrives, from `lc1`'s gate 5 |
| `lpstb_b` | M | (6573-6593, 1962) | in | from `pads_in_top`'s metal (it ends at y 1962 on the contact (6580,1965)) |
| `lpstb_b` | P | (5227-5247, 6160) | out | bus line 4: on south by `tl5`'s `P 5227,6150:5247,6350`, then `eof`'s |
| `res_b` | M | (6702-6722, 1962) | in | from `pads_in_top`'s metal (it ends at y 1962 on the contact (6710,1965)) |
| `res_b` | P | (5182-5202, 6160) | out | bus line 3: on south by `tl5`'s `P 5182,6150:5202,6350`, then `eof`'s |
| `clk` | M | (9475, 19892-19912) | in | from the clock block's line y 19892-19912 (`clock.txt`, `M 9420,19892:12063,19912`) |
| `clk` | M | (7487-7513, 18777) | out | ends on the pad (7500,18772) of `eof`'s wide column (`eof`'s port (7513,18773), piece `drv2`) |

## Review

**Round 1: full review of the batch of run 2** (2026-12-19 19:47 +0000; a fresh reviewer agent on Claude Fable 5.2, 57 images in
`cache/scratch/trunks/review-1/`; the commit reviewed is a071f35e). Pieces `sw`, `se`, `cko`, `ctl`, `isl` and the
geometry moved with them.

- **Told to suspect**: every poly hop and column of line S (a step onto a neighbouring track, an end short of its pad,
  a contact from a metal above); the three pads without a green hole in the clean shot; what else leaves each pad; the
  crossing at (6917,18428); the three rows under VCC / `ck_b` / `ck_a`; the two corners of the long poly and the
  column under the VCC band; the trunk x 13132 across the bus field's rows where chip 1 is damaged; the wide poly
  column under L4, the y 18425 line and L6; the nine metals over the wide poly row; whether the ring's legs are each
  one metal and whether (10358,18470) is a contact; the number and order of the polys in the diagonal bundle; whether
  the island's strip is one diffusion and its pad closed.
- **Checked** (its report): the four hops at 3.4-5x in `metal`, `acid`, `acid1b`, hop 4's crossing also in `metal1`
  and `acid1`, with `tools/textmap.py` for rings and holes; the column x 6798 under nine metals with its closed tab,
  and the pad (6798,17990) (ring and bright centre in both metal shots, a pit in `acid1`); hop 6 (the middle of three
  columns, no ring on any of the five buses in either chip); the stem and link (the L-shaped metal above the pad
  (10810,18470) is separate: open ground y 18440-18462); the crossing (6917,18428); every metal run by the two-chip
  test and views. The three rows under VCC / `ck_b` / `ck_a` keep their tracks (six edge lines at constant y in both
  metal maps, `textmap.py 12860 18318 13100 18446 4`); S's row under `ck_a` is olive in the clean shot and poly in
  `acid` and `acid1`, with no pad; both corners and the column are one poly with no crossing edge; no contact under
  the diagonal metal, on `eof`'s diffusion rectangle (x 11510-11726) under L3/L4, or on the box. The trunk x 13132:
  bars only, no widening; the wide row under nine metals, no ring (metals 8 and 9 are thin, centred x 13630 and
  13674); the wide column's marks are blemishes, each on one chip only; each leg of the ring is one metal, the pad
  (10437,17734) below the jog is separate (open ground y 17705-17715), and (10358,18470) is a contact. `ctl`: three
  polys at every height sampled, in the same order, no pad on any metal over them. `isl`: one diffusion outline from
  the VCC contact to the stub (the line at y 18798 is the band's edge and runs on past both sides), the pad closed,
  no contact on the gate. The moved geometry: `tools/px.py` gives line X's leg at y 16992-17002 and no metal west of
  x 9455 at y 19902. `tools/unsure.py`: no net of the package joined only through uncertain items.
- **Findings**: none. One remark, not pursued by the reviewer and not a finding: in chip 2's stripped shot the
  diagonals under the nested metals look about 10 px east of the overlay, while the clean shot and chip 2's metal
  shot fit it (the lines were placed from those two; "Run 2", piece `ctl`). Geometry only if real; not changed.
- **Not checked, or checked weakly** (its words): where chip 1's metal is damaged (the trunk x 13132; line S's x 6798
  at y 16564-16657, 16817-16836, 17470-17503) "no tap" rests on chip 2 alone; L3 and L4 between the features named,
  and line S's long metals, were seen at 1.25-2x with the two-chip test, not at 4x; `ck_out`'s first metal south of
  y 19050 was not viewed; `ctl`'s upper columns under the horizontal metals were seen at 1.5x only.
- The geometry moved in this run was moved before the round and was part of what it reviewed. The connections are
  the same as before the run: `tools/t.sh trunks sameconn.py 18f47fcb` ends `connections identical`, and
  `.venv/bin/python tools/sameconn.py 18f47fcb` ends `connections identical`.

Round 1: no findings.

**Round 2: full review of run 3's piece `ckab`** (2026-12-21 03:12 +0000; a fresh reviewer agent on Claude Fable 5.2, 12 images in
`cache/scratch/trunks/review-2/`; the commit reviewed is 9d846e68). One wiring piece, a re-read: `ck_b` and `ck_a`,
x 13000-13120, y 16940-18772; nothing in the trace had changed.

- **Told to suspect**: the 20 px between `ck_a`'s jog and `ck_b`'s top pad on one track; the dark line across
  `ck_a`'s leg at x 13076-13080; the contact (13108,18471), dim in chip 1's metal shot; line A's metal over `ck_b`'s
  column and the VCC band over both columns (one 3x view); the verticals where the clean shot is discoloured
  (y 18005-18200) and at the eleven places where one chip's metal shot alone fails; what leaves each pad on a side
  the trace has nothing; the verticals between y 17020 and 17950, measured but not viewed.
- **Checked** (its report): the jog against the pad at 4.5x in four shots with `tools/px.py col` at x 13008, 13022 and
  13034 (y 16966-16980 open poly in both metal shots, no metal between the jog's south edge and the pad's ring; a
  dark blot on the jog's corner at (13025-13034, 16950-16960) is on chip 2 only, chip 1 is bright right through, so
  jog and rail are one metal); the leg at 4.2x (one 6 px dip with bright metal on both sides at three heights: an
  edge underneath; bare ground between its corner and `ck_b`'s pad); the five contacts (a ring in both metal shots, a
  hole in chip 2's stripped shot and chip 1's fringed one; (13108,18471) a pitted box); the columns under the VCC
  band at 3.2x and 5x with `tools/textmap.py` (no ring, no hole, no crossing edge line; the dark spots lie at
  different places in each shot); line A over `ck_b`'s column at 4.2x (metal bright and unwidened, chip 1's fringed
  shot solid poly, red over green by 43-73, against green holes at both foot contacts); field north of both upper
  pads and south and east of both foot pads; the verticals y 17020-18440 at 2.7x in three shots with
  `tools/tl5_tracks.py` and its own flank scans (no pad, widening or arm in either chip, also where one chip alone
  fails; plain ground in every gap between rows on all three flanks); the extraction (`ck_a` and `ck_b` separate
  nets, 0 errors, no net joined only through uncertain items).
- **Findings**: none.
- **Not checked** (its words): the metal's body inside each 8-13 px row-edge bar; chip 2's stripped shot under the
  VCC band (all fringes); chip 1's clean shot on the verticals at y 18005-18200 and 18288-18303, discoloured, so "no
  tap" there rests on the two metal shots; anything west of x 13000 or north of y 16940. Its remark: in the clean
  shot the poly reads olive (low blue) under line A's crossing and under the band's south margin on both columns;
  not a hole colour, and the metal shots and chip 1's fringed shot decide there.

Round 2 (at 9d846e68): no findings.

**Round 3: full review of run 4's batch** (2026-12-22 01:33 +0000; a fresh reviewer agent on Claude Fable 5.2, 29 images in
`cache/scratch/trunks/review-3/`; the commit reviewed is d52e92e6). Four wiring pieces, re-reads: `ckbw`, `lx`, `eb`,
`ctlm`; the one geometry change of the run (`ck_b`'s north end, y 16900 to 16918) was made before the round and
was part of what it reviewed.

- **Told to suspect**: `lx`: a contact anywhere on the top leg where it lies on `bd3`'s poly row, and the low spot at
  (14282-14296, 16990-17000); whether the line is on the upper pad (13650,16822) and whether that pad, without a
  hole in the clean shot, is a contact; the 16-18 px between the centre of (13782,18080) and the line's body; the
  mark (14538,17722); the hop between the two north-west pads; the corner (13952,16907-16997) and the metal
  y 16945-16962; the east leg's row crossings, read at 2.25x; the bottom leg where chip 1 is damaged. `ckbw`: the hop
  under the VCC vertical and the nub on its north edge; the crossing of the column x 12733-12757; the north end and
  the join to `mra`'s diagonal. `eb`: the crossing of the row y 18002-18022 beside `regs`' pad; the corners; the
  column crossings of the leg y 17691, read at 1.85x; the row end under the vertical at (16163,17170). `ctlm`: the
  crossings of the diffusion rectangles and poly columns, read at 1.4-2x; what leaves each of the nine pads; the
  verticals y 17190-17490.
- **Checked** (its report; 3-5x in three or four shots, with `tools/px.py`, `tools/textmap.py`, `tools/tl5_tracks.py`):
  `ckbw`: one poly row pad to pad under VCC, no hole; the nub is no contact; no contact at the column x 12733-12757
  (control: the pad (12892,16991)); the diagonal runs on onto `mra`'s L1, and the 9 px bar at y 16907-16913 is the
  edge of the poly row beneath. `lx`: all three contacts exist and the line is on each pad (between ring and body
  16-18 px, with the pad poly's own edge under the metal as a line of 4-6 px: no room for a gap); the hop is one
  poly, orange in both metal shots at both exits, pink on both flanks under the horizontal metal; no hole anywhere
  on the top leg (x 14236-14548 scanned in both chip-1 stripped shots), the low spot a dark blot; both `bd1` column
  crossings, both corners and the 23 row crossings of the east leg without pad or ring; the mark (14538,17722) a
  blemish over field; the metal y 16945-16962 separate. `eb`: contact and both corners plain; 10 px of open poly
  between `regs`' pad and the line at y 18012 and no hole on that row; `bd2`'s poly lies under the vertical for
  y 17160-17221, solid in all three stripped shots. `ctlm`: nine contacts, their pads separate from the neighbouring
  metals; the four diffusion rectangles flat tan and unpitted under both metals; no hole at any poly crossing; the
  three verticals plain from y 17190 to their pads. A width scan of every leg in both chips: no arm. The full
  extraction: 0 errors.
- **Findings**: two, both in the notes' wording, neither in the geometry. (1) `eb`: the leg y 17691 crosses nine poly
  columns, not ten (x 16298, 16342, 16385, 16518, 16560, 16604, 16647, 16690, 16797; eighteen edge bars).
  Confirmed (`tools/trunks_cross.py h 17691 16480 16830 P`: `cdp4`'s six beside this file's three); the notes are
  corrected. Geometry only (a count in a note). (2) `ctlm`: `rw_d`'s metal also crosses `padring`'s poly column
  x 15292-15316, which the notes and the trace's comment did not list; no contact there. Confirmed (`px.py row 18619
  15284 15324 4 acid,acid1,acid1b,metal`: solid poly in all three stripped shots); notes and comment corrected.
  Geometry only (a comment).
- **Not checked, or resting on fewer shots** (its words): X's bottom leg at x 13880-13955, chip 2 only (chip 1
  damaged); the hole of the upper pad (13650,16822), seen in chip 2's stripped shot and both metal shots only; chip
  2's stripped shot reads near neutral on the east half of several poly crossings (trap 15), so "no contact" there
  rests on the two chip-1 stripped shots and the absence of pad and ring. Seen in one stripped shot only and not
  taken as features: green under X's east leg at y 17479-17501 and 17999-18026 (clean shot), and a 6 px green spot
  at (16170,17302) under `e_b` (chip 1's fringed shot).
- The connections are the same before and after the two corrections: `tools/t.sh trunks sameconn.py d52e92e6` ends
  `connections identical`, and `.venv/bin/python tools/sameconn.py d52e92e6` ends `connections identical`. They are
  also those of the commit before the run: both commands with `89a9f3b2` end `connections identical`.

Round 3 (at d52e92e6): no findings that change a connection.

**Round 4: full review of run 5's batch** (2026-12-22 02:28 +0000; a fresh reviewer agent on Claude Fable 5.2, 36 images in
`cache/scratch/trunks/review-4/`; the commit reviewed is e8f0115c). Three wiring pieces, re-reads: `con`, `cob`, `col`;
the one geometry change of the run before the round (the bottom trunk moved 5-6 px onto its metal) was part of
what it reviewed.

- **Told to suspect**: `con`: the pad (9337,18945) all round and the box-like mark west of it; the metal at x 9924-
  9984 where chip 1 is marked; the wide metal over the first poly column and the blot (9385,19125); the VCC band
  over the second column; what leaves the bottom pad south or west. `cob`: the spot (8818,18941) on the row under
  the VCC bus, and whether that row is one row; a contact where the trunk lies on `eof`'s row (the spot
  (7481,18952)); the three poly columns' crossings; `bl1`'s row beside the trunk and the mark (5375,18947); the
  tap's pad on every side; the jog's corners; the long stretches seen at 1-1.4x. `col`: whether each tap is a
  contact and whether a pad has anything leaving west; a fifteenth pad; a contact at any of the 36 crossings, above
  all y 13743 and y 12529; the mark (2503,15670); whether the metal x 2455-2470 touches the trunk; the top end.
- **Checked** (its report; 3-4x in three to five shots, with `tools/px.py`, `tools/textmap.py`, the hole test and
  text scans of its own): `con`: all four contacts; nothing leaves the bottom pad south or west; the mark at
  (9310,18935) is open poly in both chip-2 shots; both poly columns run pad to pad with solid poly under the
  crossing metals, whose blots sit at different places in the two chips; no hole on `clk`'s poly under the metal;
  x 9924-9984 whole in chip 2. `cob`: one row under the VCC bus (3x, two halves, three shots, no flank branch); the
  pad (8567,18946) and the tap (6148,18948), nothing else leaving either; no hole over `eof`'s row ((7481,18952)
  and (7518,18952) included) or at the three poly columns; field under the trunk beside `bl1`'s row and under the
  mark (5375,18947); the jog's corners and the south-west corner plain; the outline on the metal; on the long
  stretches no undrawn poly, hole, arm or flank metal by text scans. `col`: the fourteen taps at 4x in the metal
  and clean shots, each a contact with its poly east and field west; no fifteenth pad; y 12529 and y 13743
  pass-overs (13743 a stain on the clean shot); (2503,15670) residue; no metal on either flank in both chips along
  the whole length; the top end as drawn.
- **Findings**: three, none changing a connection. (1) `col`: `bl0`'s buried-contact box (`B 2513,14100:2545,14125`)
  lies against and partly under the trunk's east edge at y 14095-14134, and the notes listed only the 36 poly rows
  and said "no diffusion anywhere"; no pad, ring or bright centre, no contact (trap 26's pass-over). Confirmed
  (view `r5_col_14113.png`, `textmap.py 2480 14086 2552 14142 3 --acid`): the notes and the trace's comment now have
  it, and a list of every diffusion, buried contact and contact drawn within the trunk's full width shows no other.
  Geometry only (a note). (2) `con`: the step's leg is centred near x 9902, drawn at x 9890. Confirmed (`px.py row`
  at five heights: x 9892-9908); now `x9900`. Geometry only (the path between the same ends). (3) `cob`: the notes
  said the blots at (8818,18941) differ between the chips; a second blot at (8838,18948) is in both metal shots,
  with solid poly under it in chip 1's two stripped shots. Confirmed; the notes are corrected. Geometry only (a
  note).
- **Not checked, or resting on less** (its words): `tools/unsure.py` and the full extraction (it ran the package
  alone and with five neighbours); 30 of the 36 crossings were read by text profile and a 1.1x mosaic only; the
  bottom trunk's long stretches by text scans and spot views; chip 1's fringed shot at the taps by the hole test
  only. (The full extraction after the fixes: 2517 nets, 5401 transistors, 0 errors, 0 warnings.)
- The connections are the same before and after the fixes: `tools/t.sh trunks sameconn.py e8f0115c` ends
  `connections identical`, and `.venv/bin/python tools/sameconn.py e8f0115c` ends `connections identical`. They are
  also those of the commit before the run: both commands with `b9b92457` end `connections identical`.

Round 4 (at e8f0115c): no findings that change a connection.

**Round 5: full review of run 6's batch** (2026-12-22 03:26 +0000; a fresh reviewer agent on Claude Fable 5.2, 40 images in
`cache/scratch/trunks/review-5/`; the commit reviewed is de5d34e9). Four wiring pieces, re-reads: `h01`, `h1`, `rae`,
`raw`; no geometry had changed before the round.

- **Told to suspect**: `raw`: the three "not joined" claims (`eof_w16560`'s corner (10226,17777) against the pad
  (10262,17770); the pad (10225,16820) against that metal's start; the ground north of the pad (10310,16950)); the
  pad (10262,17950) beside another net's poly column; the two metals end to end on the track x 10266/10268; the
  short diagonal; the pad (10075,18080) all round; the poly diagonal under ten metals. `rae`: the column x 13480
  under twelve metals and the pads west of it; its turn into the diagonal; the row y 17815 at x 13180-13320; the Z
  bend among three; the pad (12805,17815). `h1`: the crossing y 16592-16616 that `bd1` called a break; the
  diagonal's foot over `bd1`'s row; the hop y 17647 under the clock trunks (a contact to a trunk, a step of track);
  the corner at x 11851; the pad (11240,17475) beside another pad. `h01`: the long stretches read at 2x; the row
  y 13884-13902 where two drawings meet; chip 1's blot.
- **Checked** (its report; 3.2-5.4x in three or four shots unless noted): `raw`: the three "not joined" claims
  (12 px of orange poly at x 10240-10246 in both chips; open poly y 16842-16852 and metal from y 16863; the row
  y 16927 uniform ground from x 10288 to 10336 with no neck, 30 px without metal against 14 px of ring south); the
  pads (10262,17950), (10075,18080), (9770,18081), (10226,15912) all round; the jog y 17428 against `eof`'s pad
  (10311,17474); the short diagonal; the poly diagonal (2.8x and cross profiles); the rows y 17950 and y 16950; the
  corner (10225,16950) under `eof_w16560`; the pads the metal x 10225 passes. `rae`: the column and its turn; the
  pads at x 13435 with field between; the row y 17815 against `eof`'s pad (13217,17776); the Z bend, the middle of
  three by cuts and a view; both pads. `h1`: the crossing y 16592-16616 is a crossing; the foot; the six pads at
  x 13386 with open poly between at each; the three pads, the last with field between it and `eof`'s pad
  (11288,17431); five rows under the VCC rail and the clock trunks with no step at twelve columns and no ring on a
  trunk; the last poly. `h01`: both metals end to end (2-2.6x, `tl5_tracks.py`, `trunks_width.py --all`). All:
  no metal on the far side of any corner or end; `eof_tee.py` on ten rows and columns: none; in the full
  extraction `h_eq_r0`, `h_eq_r1`, `rst_a` and `eof_w16560` are four nets.
- **Findings**: three, none changing a connection. (1) `h1`: the metal's diagonal also crosses `bd1`'s poly row
  y 16853-16871 at about (13396,16862); the notes and the trace's comment listed only the foot row. No contact.
  Confirmed (`px.py col 13397 16840 16884 4 metal,metal1,acid1b`, `trunks_holes.py 13398,16860`): both now have
  it. Geometry only (a comment). (2) `rae`: the poly diagonal (13480,17662)-(13328,17815) lies 3-4 px south-east
  of the drawn centre line, inside the drawn outline, beside `regs`' metal of `rd_b7` and not under it. Confirmed
  (`trunks_stripes.py 13300 13500 17770`: x + y = 31152, drawn 31142; this file's Not done had it as known):
  redrawn on 31150. Geometry only (the path between the same ends). (3) `raw`: the pad (10262,17950)'s box is 4-5 px
  east of the drawing, as the notes said. Confirmed (view `r6_raw_pad17950.png`): box and contact moved 5 px east.
  Geometry only.
- **Not checked, or resting on less** (its words): chip 1 under its blots at (13385,14050-14130),
  (13370-13410,17560-17650) and on the trunk x 13132 at y 17660-17790 (chip 2 only there); chip 2's metal is dim at
  the crossing y 16596-16612, so that reading rests on chip 1; the clean shot has interference colours at
  x 13350-13480, y 16750-16900; the long plain stretches were read at 1.3-2.8x and by text tools, not at 4x;
  neighbours' drawings only where they touch these wires.
- The connections are the same before and after the fixes: `tools/t.sh trunks sameconn.py de5d34e9` ends
  `connections identical`, and `.venv/bin/python tools/sameconn.py de5d34e9` ends `connections identical`. They are
  also those of the commit before the run: both commands with `61be4680` end `connections identical`.

Round 5 (at de5d34e9): no findings that change a connection.

**Round 6: full review of run 7's batch** (2026-12-22 04:18 +0000; a fresh reviewer agent on Claude Fable 5.2, 35 images in
`cache/scratch/trunks/review-6/`; the commit reviewed is bb93087a). Three wiring pieces, re-reads: `rlt`, `rlv`,
`clk`; two metals had been moved onto their bodies before the round (`M 6593,2099 x5330`, `M 8613,18777 x7487`).

- **Told to suspect**: `rlv`: the 217 px where `res_b`'s metal lies on `rcs_e4`'s poly and the corner (5277,6068)
  over it; `lpstb_b`'s leg over the same column at (5280,6110); whether each west leg reaches its own pad and
  whether anything else reaches either pad; the gap between line 3's column and line 4's pad; the pad (5343,2553)
  with the vertical starting beside it; a pad, an arm or a row's end among the 43 crossings, read at 1.35x. `rlt`:
  the crossing (5345,2140); the two poly hops under the VSS plane; the corner (6712,2140) and the lower pads all
  round; the long metals read at 0.84x. `clk`: the three metals over the wide poly column; the row at x 8625-8700
  under the clean shot's residue and under the VCC pad's bus; the crossing of `eof`'s column; the blister on chip
  1; the west pad all round; a branch of the wide poly, or a diffusion under it. The two moved metals.
- **Checked** (its report; 2-6x in three or four shots unless noted): `rlv`: the corner and the 217 px on `rcs_e4`
  (both chip-1 stripped shots solid poly throughout, `px.py col 5280`, `tl5_tracks.py v 5280` and `v 5275`: no
  hole; the metal keeps its width, no ring, 4x); (5280,6110) solid poly in all three stripped shots, and 14 px of
  open poly between the two legs, not metal; each leg reaches its pad (the sliver is metal-coloured in both chips,
  pink up to the pad box in the clean shot; 4x), field on every other side, no metal beyond pad or corner; green
  field at x 5206-5214 for y 6084-6132 between line 3 and line 4's pad, and no contact under the metal
  y 6143-6165; the pad (5343,2553) joined to the vertical (one dark line of 6-8 px between body and centre,
  narrower than the ring on its east side), field between both pads and `r9m`'s row y 2588; the verticals from
  y 2700 to 5850 at 2.5x in three shots: no pad, arm or WIDE stretch, and six neighbour pads or marks profiled
  (y 2641, 2722, 3075, 3632, 4072, 4110) with two edge lines and open poly or ground between at each. `rlt`:
  (5345,2140) no contact (both chip-1 shots solid, the metal 12 px between two edge bars; 4.5x); both hops
  straight (3x); the east pads, the corner and the rail hops; the long metals over plain field (2x); the moved
  metal on its body, y 2094-2106. `clk`: no hole at the three crossings in the clean shot and no ring in chip 2;
  the poly over field (the green under the bus matches that under the VSS plane); `eof`'s column crossing without
  a contact (6x); the three pads all round; the blister on chip 1 only; the moved metal on its body, y 18771-18783.
  The extraction: 0 errors, 0 warnings.
- **Findings**: two, none changing a connection. (1) `clk`'s wide poly row is drawn y 18743-18777 and its edge
  lines are at y 18742 and 18782-18786 (`px.py col` at x 8628-8720, both metal shots): about 4 px narrow on the
  south side. Confirmed (`px.py col 9000 18732 18796 4 metal,metal1,acid1b`: lines at y 18736-18740 and 18784;
  this run's notes had it under "geometry known and left"): redrawn `P 9460,19348 y18763 x8587 w=40` (the column
  x 9440-9480, the row y 18743-18783). Geometry only (a width). (2) `res_b`'s metal `M 6712,2083 y2140 x5264` has
  its body at y 2137-2149, 3 px south of the drawn centre line and inside the drawn width. Confirmed (`px.py col
  6000 2126 2158 2 metal,metal1`: bright y 2138-2148): now `y2143`. Geometry only.
- **Not checked, or resting on less** (its words): `clk`'s row at x 8645-8705, where the clean shot is residue: "no
  tap from the bus" rests on both metal shots and chip 1's fringed shot; chip 1's fringed shot is black under the
  three metals over the wide column, and chip 1's metal shot is blotted at the VCC-branch crossing; chip 2's
  stripped shot is pale or neutral on `rcs_e4`'s column, at (5345,2143) and at (8527,18773), and decided nothing
  (the two chip-1 stripped shots carried those readings); the 43 crossings were seen at 2.5x, not 4x; whether each
  row of other packages is drawn right was not checked.
- The connections are the same before and after the fixes: `tools/t.sh trunks sameconn.py bb93087a` ends
  `connections identical`, and `.venv/bin/python tools/sameconn.py bb93087a` ends `connections identical`. They are
  also those of the commit before the run: both commands with `26b746d9` end `connections identical`.

Round 6 (at bb93087a): no findings that change a connection.

**Round 7: full review of run 8's batch** (2026-12-22 04:57 +0000; a fresh reviewer agent on Claude Fable 5.2, 29 image files in
`cache/scratch/trunks/review-7/`, 34 images by its report; the commit reviewed is 4bb907e1). Four re-read pieces: `ebn`,
`ctln`, `ckar`, `r11`; no shape had been changed in the run.

- **Told to suspect**: `ebn`: the crossing (16170,16388), where chip 2's metal shot is dim for about 30 px (a
  contact, or two metals end to end); any other crossing that is a tap. `ctln`: each tap pad, one metal through
  or two; `rs_d`'s north end and what lies north of it; anything joining two of the tracks. `ckar`: the 56-58 px
  without bright metal on the rail's centre line at each tap and the 24-29 px south of each pad's centre on
  x 13018; the dog-leg crossings; the top end; the blemish on chip 1 at (13020,14160); the long stretches between
  the taps, seen at 1.45x only, row against row; y 14829-14890. `r11`: whether the line x 10441 reaches the pad
  (10439,17238) or passes it; the stem at (10358,18470).
- **Checked** (its report; 2-4x in three or four shots unless noted): `ebn`: (16170,16388) is a crossing (chip 2
  dim, chip 1 bright 206-242, both edge lines continuous, solid poly in all three stripped shots against the
  holes of the pad (16211,16388); 4x, four shots); every crossing solid in both chip-1 stripped shots; the tap
  (16166,17037) one metal through, rings 17-18 px, 14 px of open field between its pad and the metal x 16200;
  flanks at x 16146, 16152, 16186, 16192: no metal. `ctln` (2.9x, three shots): `rw_d` through both pads;
  `rs_d` ends on (16343,16603), no metal in either chip at y 16348-16599; `cs_d` ends on (16386,16171), nothing
  north, and runs through its two taps; six taps with holes (clean shot -22 to -40, chip 1's fringed shot -39 to
  -52), nine crossings solid; ten flank columns between and beside the tracks without metal; nothing joins two
  tracks. `ckar`: the eight taps one picture in four shots; the dark stretch south of each centre 25-30 px on
  x 13018 (the pad's ring, the poly's edge and the strip's edge), with the rail's east edge line unbroken
  through it; the dog-leg crossings and a second poly row of `mra` about 75 px north of each tap: pass-overs, no
  hole; the long stretches at 2x in three shots: no arm, pad or break (the rail's west half is dark for about
  162 px in every row over `mra`'s strip: an edge beneath, the same in all eight); the top joined to
  (13021,12939) (4x); the pad at x 13072 separated by bare ground; the blemish at (13020,14160) on chip 1 only,
  and a crescent at (13030,14685) and a green band at (13020,15908) in the clean shot only; foot and jog
  continuous. `r11`: the line x 10441 ends on (10439,17238) (ring 18 px, in line with the pad's centre, open poly
  north of it, 166-179/119-126/52-59); (10358,18470) is a T (rings 16 px west, 10 px east, 17 px south). The
  extraction: 0 errors.
- **Finding**: one, changing no connection (a count in a comment and in the notes). Thirteen poly rows pass
  under `e_b` between y 16140 and y 17100, not twelve: the one left out is `bd2`'s row `P 16128,16722:16192,16740`
  to the pad (16205,16730), at (16170,16733). A pass-over (its measurements: bars at y 16718-16726 and
  16741-16750; clean shot 49 against a median of 59; chip 1's fringed shot solid across the track,
  199-224/152-166; both metal shots bright, no pad). Confirmed (`tools/trunks_holes.py 16170,16733 --r 8`: 49
  against 60; `tools/px.py row 16733 16146 16200 3 metal,metal1,acid1b,acid1`: cream 214-224/158-174 across the
  track, the metal's edge lines at x 16155-16158 and 16179-16182, chip 1 bright 176-196). The row is in the
  views `r8_ctl_s.png` and in the two-chip test's bars; the tracer's list skipped it. Corrected in the trace's
  comment, in Status and in "Run 8"; the second row of `mra` under the rail, which the claim had not named, is
  added to "Run 8" too.
- **Not checked, or resting on less** (its words): whether a break of 10-13 px could hide inside the dark stretch
  south of each of `ck_a`'s pads: the photos do not resolve it, and it is excluded only by the unbroken edge line
  and by the spacing of about 20 px that two metals keep elsewhere; `ck_a`'s long stretches above 2x; the other
  packages' poly and diffusion beyond these metals.
- The connections are the same before and after the fix: `tools/t.sh trunks sameconn.py 4bb907e1` ends
  `connections identical`, and `.venv/bin/python tools/sameconn.py 4bb907e1` ends `connections identical`. They are
  also those of the commit before the run: both commands with `801f884f` end `connections identical`.

Round 7 (at 4bb907e1): no findings that change a connection.

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The four diffusion rectangles x 15349-16409, y 18570-18790, "not looked at in this run": drawn by `padring` run 7 (added capacitance on `rs_b`, `rs_c`, `cs_b`, `cs_c`).
