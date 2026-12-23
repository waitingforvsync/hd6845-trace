# ras: the row address selector (x 7100-7800, y 4880-6680)

Serial work, 2026-11-16. Trace: `trace/ras.txt`. Views: `cache/scratch/slbus/col5.png`,
`unit_*.png`, `mL1.png`, `mL2.png`, `mR1.png`, `mR4.png`, `top_m.png`, `top_a.png`;
overlay check `cache/scratch/ras/chk1.png`.

## Status

The selector is drawn and extracted: 11 pass transistors, no load, no supply rail; five outputs
`ras_o0`-`ras_o4` in poly to `rax`'s inverters at x 7960; the nest of metals from those
inverters' output pads to `cdp2`'s channel lines; the four gate lines and two through lines to
the island `tc1`. Since run 2 (2026-12-23, re-read item R11) every metal route has been tested
against both metal shots, with every place where a route passes another net's pad, and is as
drawn; all 46 contacts are on a hole or a bright centre. Two `?` items are left, both shift
strips' joins to the right band (1>2 and 2>3). AMB-010 is read as no contact ("Run 2", piece 5).

## What it is

The scan line counter's five lines (`sl0`-`sl4`, the metal stretch of `trace/slbus.txt`
at y 6498-6673) are tapped at x 7120-7337: a pad under each metal line, poly north to a
second pad at y 6023/6065, metal north into the column. There each line ends on a
contact box of diffusion. Between the boxes lie horizontal poly strips, about 25 px long
and 140 px wide, each a pass transistor from the box above it to the box below it:

```
            ras_o0_alt2 --[ras_o0_sel2]--+
            ras_o0_alt1 --[ras_o0_sel1]--+-- ras_o0
                    sl0 --[straight]-----+
                    sl0 --[shift]----------- ras_o1 ---[straight]-- sl1
                    sl1 --[shift]----------- ras_o2 ---[straight]-- sl2
                    sl2 --[shift]----------- ras_o3 ---[straight]-- sl3
                    sl3 --[shift]----------- ras_o4 ---[straight]-- sl4
```

- The strips at y 5160, 5340, 5515, 5695, 5870 are joined at their left ends to one
  vertical poly band (x 7151-7171): `ras_straight`. With it high, output k = `sl` k.
- The strips at y 5250, 5425, 5605, 5780 are joined at their right ends to a vertical poly
  band at x 7418-7432: `ras_shift`. With it high, output k+1 = `sl` k: the count shifted
  up one bit.
- Output 0 then has no counter bit. It has two more pass transistors at the top of the
  column: S2 (y 5078-5100; gate `ras_o0_sel1`, a metal from the north) from
  `ras_o0_alt1` (a metal from the west), and S1 (y 4945-4970; gate `ras_o0_sel2`, a poly
  from the north) from `ras_o0_alt2` (a metal from the north-west).

A shift by one with a separate bit 0 is what interlace sync and video needs on the RA
pins (row address = line count times two, plus the field). That is the reading, and the
names carry it; nothing traced yet says which mode drives which gate line.

## Contacts (centres)

| Node | Contact | Metal |
|---|---|---|
| `sl0` | 7250,5221 (moved in run 2) | from x 7120, east along y 5220 |
| `sl1` | 7250,5393 (moved in run 2) | from x 7164, east along y 5393 |
| `sl2` | 7248,5567 | from x 7208, east along y 5564 |
| `sl3` | 7271,5741 (moved in run 2) | from the south along x 7270 |
| `sl4` | 7337,5915 | from the south along x 7337 |
| `ras_o0` | 7337,5130 and 7337,4915 (strapped by a metal x 7381; the second moved in run 2) | east along y 5132, north x 7576, east y 4852, north x 7706, east y 4765 to x 7800 (follower) |
| `ras_o1` | 7337,5306 (moved in run 2) | north along x 7337, east along y 5263 over the strip, north x 7490, then north-east on a diagonal |
| `ras_o2` | 7335,5475 | y 5439 east, x 7402 north, y 5305 east, x 7532 north, y 5220 east, x 7662 north |
| `ras_o3` | 7332,5652 | east, x 7402 north to y 5502, jog east, x 7448 north, y 5350 east, x 7582 north to a pad (7577,5262); on east along y 5262 |
| `ras_o4` | 7335,5828 | east, x 7452 north, y 5546 east, x 7490 north, y 5393 east to a pad (7577,5392); poly on east |
| `ras_o0_alt1` | 7290,5045 | west along y 5066, south x 7078 to the pad (7078,5303) |
| `ras_o0_alt2` | 7205,5000 | north x 7207, west along y 4788 to x 6922 (follower) |
| `ras_o0_sel1` | pad 7425,5090 at the strip's end | east to x 7467, north to the pad (7467,4782) (the follower's route beyond it along y 4746 was a jump: corrected 2026-11-16) |

## How sure

- The chain of boxes and strips: read in three shots at 4.4x for one unit
  (`unit_acid1b.png`, `unit_acid.png`, `unit_metal.png`) and at 2.5-3x for the rest. Each
  box has two diffusion fingers, one along the strip above and one along the strip below,
  with a field island between them; the trace draws one rectangle through each strip
  instead. The overlay sits on every strip, box and metal.
- Left band and its joins to the strips at y 5160, 5340, 5515: plain in the chip-2
  stripped shot (`mL1.png`). Below y 5390 the band lies under `sl1`'s metal and the two
  lower joins were placed by the strips' ends and marked `?`. **Run 2 (2026-12-23): the band
  (x 7160-7180, not 7151-7171) and both lower joins are read and drawn firm ("Run 2", piece 3).**
- Right band: plain. The four joins of the shift strips to it were read from the strip
  outline reaching x 7410 (`unit_metal.png`, `mR1.png`) and marked `?`. **Run 2: the joins of
  0>1 and 3>4 are read and drawn firm; 1>2 and 2>3 stay `?` ("Run 2", piece 4).** The
  alternative for both bands (a strip tied to the wrong band) would give a selector that makes
  no sense, but that is not evidence.
- **AMB-010**: `ras_o0_alt2`'s metal x 7207 crosses the strip S1 at (7207,4955). A dark pit shows
  there in the chip-2 stripped shot; there is no ring in either metal shot. Read as no
  contact. **Run 2: measured against a certain contact; no contact ("Run 2", piece 5).**
- `ras_o3`'s jog from x 7402 to x 7448 at y 5502 crosses the right band: both metal shots
  show bright metal across it, cut by the band's edge lines. There is no pad, so no
  contact to the band.
- The metal routes were from `tools/follow.py` and one 3x view (`mR4.png`), three of the
  ends not looked at. **Run 2: every route and end re-read ("Run 2", piece 1).**

## Where the outputs go (corrected 2026-11-16)

Views `nestN.png`, `xu.png`, `pads7.png`, `t4.png`, `cache/scratch/rax/pad3.png`, `pe.png`;
overlay checks `chk2.png`, `chk3.png`.

**All five outputs leave east as poly lines**, each from a pad at the end of its metal,
into a column of five identical units at x 7860-8100 (`trace/rax`, not traced yet):

| Output | Pad | Poly east along |
|---|---|---|
| `ras_o0` | 7795,4765 | y 4765 |
| `ras_o1` | 7748,4893 | y 4893 |
| `ras_o2` | 7708,5133 | y 5133 |
| `ras_o3` | 7577,5262 | y 5262 |
| `ras_o4` | 7577,5392 | y 5392 |

Each poly crosses its unit under the rails and ends, rounded, at x 8035. Nothing else is
on an output: no output goes anywhere but into its unit.

**Each unit has a second pad** at x 7832-7836, 43 px below its output's poly, with a
short poly into the unit. From these five pads the **nest of metals** east of the
selector (x 7530-7840, y 4800-5940) runs to five pads at the west ends of poly lines
that go east and, in nested steps at x 8295-8462 (clean shot at 2.9x, `join_a.png`), come
down onto the long lines of the central datapath's channel 1 that `trace/cdp2.txt`
starts at x 8480. All of it is drawn, and the extraction joins each to a through track of
that block's 5-bit comparator:

| Unit of | Pad | Channel pad | Channel line | Net |
|---|---|---|---|---|
| `ras_o0` | 7836,4808 | 7707,5935 | 6000 | `rax_o0` |
| `ras_o1` | 7836,4945 | 7660,5890 | 5956 | `rax_o1` |
| `ras_o2` | 7836,5172 | 7705,5848 | 5913 | `rax_o2` |
| `ras_o3` | 7836,5300 | 7660,5800 | 5870 | `rax_o3` |
| `ras_o4` | 7832,5437 | 7705,5758 | 5826 | `rax_o4` (in `cdp2`, slice s3 is wired differently: its notes) |

So the comparator of the central datapath's rows B (against the register of row C) is
fed, bit for bit, from the five units that take the selector's outputs: slice s7 is bit
0, s3 is bit 4, which is the order `notes/blocks/cdp2.md` needs for its magnitude chain
(s3 most significant). **What a unit does to its input (invert, buffer, latch) is not
traced.** `cdp2`'s own reading needs the tracks to carry the complement of the value.

### The mistake in the first version of this section

The first version (commits a313716, d96baf3) said "`rax_o0` is `ras_o3`". Wrong.
The line from the pad (7836,4808) comes down the staircase, runs **west along y 5264 on
top of `ras_o3`'s poly** and turns south at x 7620; that corner stops 19 px short of
`ras_o3`'s pad (7577,5262). I read the bright metal east of the pad's ring, on a 3x
view, as leaving the pad. Checks that show two nets: both metal shots at 6x
(`pad3.png`: dark between x 7590 and 7610, 24 px against 10 px of ring on the side
where the pad's own metal arrives; in chip 1 the poly's colour shows there); the
follower started on the pad's own metal stops at the pad; the corner's west edge is the
vertical's west edge. Trap 16 of the tracing guide; re-read item R11.

Also seen: a sixth pad at (7832,5522) with a poly east and a metal south along x 7832
(not drawn); two more pads at the channel's west end, (7748,5672) and (7790,5718), with
metals south to y 6070 and y 6158 (not drawn).

## Where the control lines come from (2026-11-16, corrected 2026-11-16; drawn, extracted)

Views `cache/scratch/rax/tcs_a.png`, `tcs_m.png`, `tcs2.png`, `tcs4.png`, `tcg.png`,
`tcg2.png`, `tcb.png`, `fldB.png`. All four gate lines of the selector come from the
nine-gate island north of it (`trace/tc1.txt`, traced weeks ago with letters for names),
430-800 px away, as polys under six bus metals. With the joins drawn the extraction makes
each pair one net; the island's nets took the selector's names. With q = R9's bit 0
(`r9_b0_q`):

    ras_straight = NOT ras_shift
    ras_o0_sel1  = ras_shift AND q            passes ras_o0_alt1 to ras_o0
    ras_o0_sel2  = ras_shift AND NOT q        passes ras_o0_alt2 to ras_o0
    cdp1_b5_a    = q                          when ras_shift is low
                 = NOT tc1_i                  when ras_shift is high and q = 1
                 = NOT tc1_g                  when ras_shift is high and q = 0
    tc1_g = NOT fld_a_in,  tc1_i = NOT fld_b_in      (two inverters, trace/fld.txt)

So with `ras_shift` low the row address is the scan line counter and R9 is compared
with it bit for bit. With `ras_shift` high the counter goes out shifted up one bit, **R9's
bit 0 is not compared as a number: it chooses which of two signals (`ras_o0_alt1`,
`ras_o0_alt2`) becomes bit 0 of the row address**, and by the same choice which of two
other signals (`tc1_i`, `tc1_g`) is put, inverted, on the register side of the
comparator's bit 0. **The two pairs are four different nets as traced**: whether
`tc1_i`/`tc1_g` carry the same information as `alt1`/`alt2` (the natural guess: so that
bit 0 of the compare tracks the row address bit instead of R9's bit) is not known until
all four are traced to their sources. They all lead into two untraced gate groups west
of the selector (`notes/blocks/fld.md`).

`ras_shift` is traced to its source (`notes/blocks/shm.md`): the AND of two bits of R8.

### Two mistakes corrected here

1. The metal of `ras_o0_sel1` was drawn on from its pad (7467,4782) along a bus line
   (y 4746, to x 7860) that `tools/follow.py` reached across a 24 px gap. A brightness
   profile along x 7467 in both metal shots shows no metal between the pad and the bus
   line. The bus line is not drawn.
2. **`tc1_i` is not `ras_o0_alt1`.** On 2026-11-16 the island's poly for its input i was
   drawn south along x 7102 to the pad (7078,5303) at the end of `ras_o0_alt1`'s metal;
   the lower 250 px carried a `?` (the two stripped shots disagreed about its x), the
   extraction then reported the two names on one net, and the notes and the report to
   the user called that a join found by the extraction. It was a join I had drawn. In
   the chip-2 stripped shot at 3.4x the poly turns west at (7105,5178) into an inverter's
   output. Trap 17 of the tracing guide; re-read item R12.

## Run 2 (2026-12-23 04:14 +0000): re-read item R11, and the selector's `?` items

Tom Seddon's runner, on Fable. No connection changed (`tools/sameconn.py 8f355ae4`, package alone
and every file: `connections identical`). Uncertain items in the file: 12 before, 2 now. Tools
written for it, all text: `tools/ras_route.py` (every `M` path of a file, segment by segment,
against both metal shots; every contact a path passes without touching), `tools/ras_gap.py` (a cut
through both metal shots, one character a pixel), `tools/ras_row1.py` (several rows at 1 px in one
shot). Views: `cache/scratch/ras/ov_n.png`, `ov_s.png` (1.5x, every trace outlined), `s1.png`,
`strap.png`, `o1.png`, `o3.png`, `alt1.png`, `taps.png`, `alt2w5.png`, `o4mid.png` (3-5x, three
shots), `amb10.png`, `amb10b.png`, `lband.png`, `lbandb.png`, `chk_a.png`, `chk_b.png` (overlays).

### Piece 1: every metal route and every pad it passes (R11; x 6920-7860, y 4440-6080)

`tools/padjoin.py --file ras`: no contact of this file has two metal items. One contact of
another file has a metal of this one on it: `tc2`'s pad (6928,4786), where `ras_o0_alt2`'s metal
ends (below).

`.venv/bin/python tools/ras_route.py ras --pad 40` lists the 22 metal paths. Every stretch of
25 px or more without metal in both shots was looked at on a view of 3x or more in both metal
shots and the clean shot, and is the metal lying on what is beneath, with the clean shot's
protected strip unbroken under it: the strap of output 0 (x 7381, y 4925-5124, over S1, S2 and
their diffusion; `strap.png`), `ras_o1` along y 5263 on the shift strip 0>1 (`o1.png`), `ras_o3`
on x 7402 at y 5573-5644 (`o3.png`), `ras_o0_alt1` on x 7072 at y 5180-5205 where `tc1_i`'s row
crosses under it (`alt1.png`), `rax_o4`'s leg along y 5634, which lies on a poly row of another
package for its whole length (x 7705-7792) with no pad and no ring (`o4mid.png`; trap 13).

**Places where a route passes a pad of another net** (trap 16), each by a cut from the pad to the
metal (`tools/ras_gap.py`; `#` metal, `o`/`p` ground or open poly, `.` an edge line or ring):

| Passing metal | Pad | Cut | Between the pad's ring and the metal |
|---|---|---|---|
| `rax_o1`, corner (7836,5134) | `rax_o2` (7836,5175) | `col 7836 5100 5200` | metal ends y 5141, its edge 5143-5149, 5 px dim, ring 5155-5168 |
| `rax_o2`, corner (7836,5263) | `rax_o3` (7836,5307) | `col 7836 5230 5330` | metal ends 5270, edge 5272-5279, 5 px dim, ring 5285-5299 |
| `rax_o3`, corner (7836,5393) | `rax_o4` (7835,5437) | `col 7834 5370 5465` | metal ends 5398, edge 5402-5409, 5 px dim, ring 5415-5430 |
| `rax_o0`, corner (7792,4811) | `ras_o0` (7795,4765) | `col 7794 4740 4830` | ring 4771-4786, 9 px ground, edge 4796-4800, metal from 4804 |
| `rax_o0`, corner (7706,5177) | `ras_o2` (7708,5133) | `col 7707 5110 5200` | ring 5140-5154, 10 px ground, edge 5165-5169, metal from 5172 |
| `rax_o0`, corner (7620,5264) | `ras_o3` (7577,5262) | `row 5262 7550 7640` | ring 7584-7593, 11 px open poly, edge 7605-7608, metal from 7611 |
| `ras_o3`, corner (7576,5350) | `ras_o4` (7577,5392) | `col 7577 5330 5415` | metal ends 5357, edge 5360-5364, 7 px ground, ring 5372-5386 |
| `ras_o4`, corner (7490,5546) | `tc2`'s (7488,5587) | `col 7489 5530 5610` | metal ends 5552, edge 5556-5559, 7 px ground, ring 5567-5579 |
| `ras_o4`, x 7452 | `tc2`'s (7488,5587) | `row 5587 7440 7510` | metal 7445-7452, edge 7456-7460, 5 px ground, ring 7471-7479 |
| `rax_o2`, x 7622 | `rax_o3` (7660,5800) | `row 5806 7600 7690` | metal 7618-7626, edge 7630-7633, 8 px ground, ring 7645-7654 |
| `rax_o2`, y 5850 | `rax_o1` (7660,5890) | `col 7662 5835 5915` | metal 5848-5858, edge, 5 px ground, ring 5873-5886 |
| `rax_o4`, y 5634 | `tc2`'s (7748,5674) | `col 7748 5620 5700` | the leg on its poly row 5632-5639, then 9 px dark, 5 px dim, ring 5654-5667 |
| `ras_o0_sel1`, corner (7467,5090) | `ras_shift` (7505,5086) | `row 5094 7400 7530` | metal to 7473, edge 7476-7481, 6 px ground, ring from 7492 |
| `ras_straight`, stub x 7231 | `tc1`'s (7270,4437) | `row 4440 7210 7290` | metal 7224-7234, edge 7239-7242, 9 px open poly, ring 7256-7266 |

All fourteen are two nets, as drawn. The first three are trap 30's shape (a metal running at a pad
on the pad's own line): each turns west with its own edge line and a dim stretch before the ring.

**Two ends where the metal does reach the pad**, which the same cut shows differently (the ring,
then bright metal, then one line where the poly pad ends under the metal, then the metal's body):
`ras_o0_sel1` at its own pad (7425,5090) (`tools/t.sh ras px.py row 5092 7426 7500 3
acid1b,metal,metal1`: metal 179-185/162-179 at x 7438-7440 between the ring and the pad's end line;
the clean shot protected from the hole to x 7480, pink field under metal from x 7450; `s1.png`), and
`ras_o0_alt2`'s west end at `tc2`'s pad (6928,4786), the one `padjoin` case (`alt2w5.png`, 5x: a
yellow crescent of metal between the ring and the pad's east outline in both metal shots, none on
the pad's other three sides; `px.py row 4787 6928 6958 2 metal,metal1`: 147-153/124-127 at x
6940-6942, dimmer than the control's 179-185, on a stretch 5 px wide between two dark lines). The
second is weaker than the first: a 12 px break there would lie inside the clean shot's protected
margin, so it rests on the two metal shots alone, and on there being no other contact at that end
of the metal.

**Contacts** (R20 for this file): `tools/padring_hole.py` on all 46 (33 on poly, 13 on diffusion;
this section said 48, 31 and 17 until the review counted them). The 33 on poly pads each have
a bright centre in a ring in at least one metal shot and a green hole of 46-218 px2 in the clean
shot (two, (7577,5392) and (7836,5307), have no bright centre in chip 2 and one in chip 1). The 13
on diffusion boxes have a bright centre of 164-260 px2 in both metal shots. None was taken from a
dark stretch of a thin metal.

**Geometry moved** (nothing else): contacts onto their centres, (7235,5215) to (7250,5221),
(7235,5390) to (7250,5393), (7264,5738) to (7271,5741), (7325,5300) to (7337,5306), (7836,4945) to
(7835,4938), (7836,5300) to (7836,5307), (7836,5172) to (7836,5175), (7832,5437) to (7835,5437),
with their boxes widened to hold them; route legs onto their metal: `ras_o0`'s x 7712 to 7706,
`ras_o1`'s first legs to x 7337 and y 5263, `ras_o3`'s x 7582 to 7576, `rax_o0`'s y 4806 to 4811 and
y 5168 to 5177, `sl0`'s y 5218 to 5220, `sl1`'s y 5390 to 5393. Not moved: `ras_o1`'s diagonal
(7490,5202)-(7516,5178), which the route tool reports about 14 px off its body. After the review
(round 1, below): the strips straight 1, shift 1 and straight 2 moved 7-11 px south onto their poly
(`P 7155,5336:7400,5359`, `P 7205,5422:7412,5446`, `P 7155,5509:7390,5533`, and the join box with
shift 1, `?P 7410,5424:7426,5444`); `ras_o0`'s strap contact (7337,4908) to (7337,4915) with the
strap's north leg to y 4916; `ras_o0`'s leg y 4847 to 4852; `ras_o0_alt1`'s leg x 7072 to 7078.

### Piece 2: the five pads at the nest's north ends (x 7818-7851, y 4792-5450)

Each is the output pad of one of `rax`'s inverters, which `trace/rax.txt` draws firm with its poly
east (cell `rax_inv`, `P 7818,5289:7851,5320` and four copies). They were `?P` squares here from
before `rax` was traced. Now firm, on `rax`'s rectangles; the contacts and metals stay here. Each
contact has its hole (above); (7836,4945) was 7 px south of its hole, as `rax` run 2 said.

### Piece 3: the left band and the two lower straight strips (x 7150-7230, y 5140-5890)

**The band is at x 7160-7180** (it was drawn at 7151-7171): `tools/tl5_tracks.py rows col 5120
5900 4 7156 7162 7168 7174 7180` gives poly on column 7168 from y 5152 to y 5888 without a break
longer than one sample, open poly above y 5380 and cream (poly under `sl1`'s metal) below; rows in
the clean shot (`px.py row`) have the cream at x 7164-7179 at y 5440, 5600, 5697, 5760, 5840, 5872.

**The joins of the strips y 5685-5710 and y 5860-5885.** Between the band and the strip lies the
26 px gap between `sl1`'s and `sl2`'s metals. `tools/ras_row1.py metal 7172 7206 5170 5338 5513 5697
5872 5260 5428 5606 5790` (chip 2's metal shot at 1 px):

| Row | What it is | x 7179-7185 | then |
|---|---|---|---|
| 5170 | join, in the open, firm before | poly 157-160/117-124/53-61 | one line 7187-7193 (7 px), poly from 7194 |
| 5513 | join, firm before | poly 102-112/62-86/31-44 | one line 7186-7194, poly from 7195 |
| 5697 | the first `?` | poly 116-155/60-123/33-59 | dark 7188-7198 (with `sl2`'s edge), metal from 7200 |
| 5872 | the second `?` | poly 125-155/72-119/32-56 | dark 7187-7198, metal from 7199 |
| 5260, 5428, 5606 | gap: a shift strip's west end facing the band | the band's edge line 7177-7183 | ground 7185-7193 (141-167/110-143/79-87), the strip's end line 7198-7202, strip from 7203 |
| 5790 | field between the strips | dark | ground 7185-7193 (148-169/115-150/81-91) |

So on the two rows in question the gap holds poly colour (blue 32-59) where the gap rows and the
field row hold ground (blue 77-89), as on the two joins that were firm. The one dark line at
x 7187-7193 on every join row, the firm ones too, is 7 px wide in the open and is the west outline
of the selector's active area under the strip (the serpentine's outline runs on north and south of
the strips at that x: `chk_a.png`, `chk_b.png`); a strip's end facing the band is two lines with
8-10 px of ground between, 22 px in all. The clean shot agrees: no green on rows 5697 and 5872 at
x 7179-7194, green (91/141/79) on the field row 5790 (`px.py row Y 7146 7230 3 acid1b`); its dark
bar at x 7185-7194 on every row is the bar at the edge of `sl1`'s protected margin (trap 32) and
says nothing.

### Piece 4: the shift strips' joins to the right band (x 7400-7430; y 5260, 5428, 5606, 5782)

The band is x 7419-7432. Beside the strips its west edge line lies at x 7414-7418 in both metal
shots and chip 2's stripped shot, 7421-7423 in the clean shot, with ground or field west of it
(`tools/ras_row1.py SHOT 7396 7440 5697 5740 5340`). Every shift strip is crossed by one dark line
at x 7402-7408 (the active area's east outline, as in piece 3); the question is whether the band's
own west edge line is there on the strip's rows.

| Join | Under | Chip 2 metal | Chip 1 metal | Clean | Chip 2 stripped | Read |
|---|---|---|---|---|---|---|
| 3>4, row 5782 | nothing | poly 171-187/103-132 from x 7411 to 7427, no line | poly 101-147 from 7410, no line | 101-161 from 7412, no line | poly 157-188 from 7410, no line | joined: **firm** |
| 0>1, rows 5262, 5266 | `ras_o1`'s metal, lengthwise | one line 7402-7407, then metal 185-228 without a line under it | one line 7401-7408, then metal 166-234, no line | cream 176-225 from 7413 to 7430, no line at 7421-7423 | (the metal's ghost) | joined: **firm** |
| 1>2, row 5428 | the east edge of the metal x 7402 | a second line 7413-7415 (80-87) | a dip to 72 at 7414 | bright 157-200 at 7413-7421, no line | dark throughout | `?` |
| 2>3, row 5606 | the east edge of the metal x 7402 | a second line 7413-7416 (68-80) | a dip to 93 | a second line that slants, 7418 at y 5600 to 7421 at y 5612 (73-92) | 6 px near neutral at 7410-7415, then dark red | `?` |

On the two rows that stay `?` the extra line lies where the metal x 7402's own east edge line (and
the line the stripped shots show beside a thin metal, trap 4) would lie, 3-5 px west of the band's
edge, and the two joins that can be seen without that metal are joined. That is a reason to expect
the same of these two, not a reading: the clean shot's slanted line at 2>3 has no such explanation.
What would settle them: the band's west edge followed row by row from above each strip to below it
at 1 px in the clean shot (`tools/ras_row1.py acid1b 7400 7430 Y ...` for every second row of
y 5585-5630 and y 5405-5450), to see whether the line at the strip's rows is the same line as the
band's edge above and below, or stops at the strip's two edges.

### Piece 5: AMB-010, the metal x 7207 over strip S1 at (7207,4955)

No contact. `.venv/bin/python tools/eof_map5.py 7190 4936 7224 4978 2` beside the same for the
contact of `ras_o0_sel1`'s metal on poly 220 px east, `7408 5070 7442 5110`, and `px.py row 4956
7192 7222 2 acid,acid1,acid1b` beside `row 5090 7410 7440`:

| Shot | (7207,4955) | The contact (7425,5090) |
|---|---|---|
| clean (chip 1) | solid poly 224-245/160-175/113-125 from x 7198 to 7222 | a green hole 139-155/157-166/81-91, 12 px |
| chip 1 fringed | solid poly 208-228/144-178/57-108 | a green hole 106-145/150-170/80-95 |
| chip 2 stripped | a dark red speck 107-136/51-86/53-68 at x 7204-7210, about 6 x 10 px | a paler, near neutral hole 132-170/114-135/72-95, 14 x 14 px |
| both metal shots | the metal keeps its width (bright 12-14 px wide north of the strip and over it); the bright patch (7200-7215 x 4949-4970) is the stretch between the strip's two edge lines (trap 45) | a pad with a ring and a bright centre 12 px across |

The "dark pit" AMB-010 names is the speck in chip 2's stripped shot: darker and redder than a hole
there, and absent from both of chip 1's stripped shots, which show a hole at every one of this
file's 33 contacts on poly. `amb10.png`, `amb10b.png` (3x, five shots). So S1's gate
`ras_o0_sel2` is not tied to `ras_o0_alt2`, as extracted.

## Ports

`ports.d/ras.txt` has them one per line. `tools/ports.py --prefix ras`: every port but the five
counter taps (on `slbus`, which this file loads) and `ras_o0_alt2`'s end (on `tc2`'s pad, which is
not a port of `tc2`) meets its partner under the same name: `tc1` at y 4440 (six lines), `fld`
(`tc1_i`, `tc1_g`, `ras_o0_alt1`), `rax` (five outputs in, five pads out). `tools/openports.py
--prefix ras`: no open end.

| Net | Layer | Where | Direction |
|---|---|---|---|
| `sl0`-`sl4` | P | tap pads (7120,6673), (7164,6586), (7208,6541), (7272,6498), (7337,6626) | in |
| `ras_o0`-`ras_o4` | P | x 7960, y 4765, 4893, 5133, 5262, 5392 | out, to `rax` |
| `rax_o0`-`rax_o4` | P | `rax`'s pads (7835, 4808 / 4938 / 5175 / 5307 / 5437) | in |
| `rax_o0`-`rax_o4` | P | x 8490, y 6000, 5956, 5913, 5870, 5826 | out, to `cdp2` |
| `ras_o0_alt2` | M | `tc2`'s pad (6928,4786) | in |
| `ras_o0_alt1` | P | the pad (7078,5303); the row west of it is `fld`'s | in |
| `ras_straight` (M), `ras_o0_sel2`, `ras_o0_sel1`, `ras_shift`, `tc1_i`, `tc1_g` (P) | | y 4440, x 7231, 7430, 7473, 7512, 7187, 7143 | in from `tc1`; the last two through to it |
| `tc1_i`, `tc1_g` | P | (6992,5178), (6985,4958) | in, from `fld`'s inverters |

## Review

### Round 1: full review of the batch of run 2 (2026-12-23), at 2db6b530

One fresh agent on Fable, images in `cache/scratch/ras/review-1/` (25). It covered the five pieces
of "Run 2": every metal route with the fourteen places where one passes another net's pad and the
two joins on a pad; the five pads at the nest's north ends; the left band and the lower straight
strips; the four joins of the shift strips to the right band; AMB-010. It was told to suspect: the
join of `ras_o0_alt2` on `tc2`'s pad (6928,4786), which rests on the metal shots alone; the routes'
dark stretches (the strap x 7381, y 5263 over the shift strip, x 7402 at y 5573-5644, x 7072 at
y 5180-5205, the leg y 5634); the left band read as crossing the dark line x 7187-7193; the two
joins made firm (0>1, 3>4) and the two left `?`; the eight moved contacts; the reading of AMB-010
as no contact.

What it checked, at 4x or more in two or three shots with text cuts (`tools/ras_gap.py`,
`tools/px.py`, `tools/eof_edgepair.py`, `tools/padring_hole.py`, the extraction): the line
x 7187-7193 is the active area's edge and the band's salmon is unbroken y 5384-5877; the shift
strips are not joined to the left band; 0>1 and 3>4 are joined and the two `?P` are rightly
undecided; every pass-by is two nets and both joins on a pad hold; the strap's edge lines are
continuous; a flank scan of 90 segments found no arm; the five pads' holes are at the drawn
centres; there is no contact at (7207,4955).

Findings, each checked here before the fix:

| # | Finding | Changes a connection? | Checked | Outcome |
|---|---|---|---|---|
| 1 | Three strips drawn 7-12 px north of their poly: straight 1 at y 5325-5350 (photo 5338-5360), shift 1 at 5415-5440 (5423-5447) with its `?P` box, straight 2 at 5500-5527 (5509-5534) | no: geometry only | column cuts at x 7296 and 7340 in both metal shots: chip 2 5341-5357, 5427-5445, 5512-5532; chip 1 5334-5354, 5422-5442, 5514-5529 | confirmed; moved to 5336-5359, 5422-5446, 5509-5533, the box to 5424-5444; overlay `chk_c.png` |
| 2 | Three legs off their metal: the strap's north leg y 4908 (body 4911-4924), `ras_o0_alt1`'s x 7072 (body 7072-7085), `ras_o0`'s y 4847 (body 4850-4858) | no: geometry only | `tools/ras_gap.py`: strap leg 4915-4923, the body at x 7071-7083, the leg at y 4846-4858 | confirmed; moved to y 4916 (its contact to 7337,4915), x 7078, y 4852 |
| 3 | The notes count 48 contacts (31 on poly, 17 on diffusion); the file has 46 (33, 13) | no: a count in the notes | `grep -c` on the file: 46 | confirmed; corrected in Status and in "Run 2" |
| 4 | The comments on the two follower lines (`ras_o0_alt1`, `ras_o0_alt2`) still said their ends were not looked at | no: a comment | read | confirmed; the comments now give the ends |

It could not check: anything south of y 6080 or east of x 7860 (the taps' runs and the nest's far
ends); the file's lines 213-256 beyond 1.4x views; arms too dim for the metal test; the strap's
body inside its dark stretches (its edge lines only).

The connections are the same before and after the fixes:

```
tools/t.sh ras sameconn.py 2db6b530            ->  connections identical
.venv/bin/python tools/sameconn.py 2db6b530    ->  connections identical
```

Round 1 (at 2db6b530): no findings that change a connection.

## Not done

1. The joins of the shift strips 1>2 and 2>3 to the right band, `?P 7410,5424:7426,5444` and
   `?P 7410,5595:7426,5618`: what is known and what would settle them is "Run 2", piece 4.
2. The selector's diffusions are drawn as one rectangle through each strip (x 7232-7372) and
   small boxes round the contacts; the active area is a serpentine from x about 7190 to about
   7400 (its outline crosses every strip as one dark line at x 7187-7193 and x 7402-7408). The
   transistors' widths are therefore drawn about 140 where they are about 210 (R22; widths only).
3. What the two through lines carry is `fld`'s (`tc1_i` = NOT `fld_b_in`, `tc1_g` = NOT
   `fld_a_in`); `ras_o0_alt1` and `ras_o0_alt2` to their sources are `fld`'s and `tc2`'s rows.

## Corrections (coordinator, from the handoffs of 2026-12-12 and 2026-12-17)

- The table row of `ras_o4`, "in `cdp2`, slice s3 is wired differently": it is wired like the others, by the metal x 8900 (`cdp3`, 2026-12-17; R68).

## Corrections (coordinator, from the handoffs of 2026-12-17 to 2026-12-19)

- The selector's pull-downs under the polys y 5698 and y 5872: their diffusions are drawn from x 7232 and run on west to x about 7192 (coordinator, 2026-12-19; `tc2`'s
  "strips"). Width of the same transistors; not changed here (R22).

## Corrections (coordinator, from the handoffs of 2026-12-22)

- The five output pads `?P` at (7834, 4807, 4937, 5175, 5304, 5436) lie under `rax`'s firm pads, whose contacts are real, and unit 1's contact `C 7836,4945` is 7-8 px south of its
  hole, still on the pad (`rax` run 2). To be drawn firm or dropped when the file is next traced: R11.
