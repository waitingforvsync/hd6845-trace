# Claim: eof

Written by `tools/claim.py take`. Removed by the coordinator when the work is
merged, or by `tools/claim.py release` if it is abandoned.

| Field | Value |
|---|---|
| Who | waitingforvsync |
| Claimed | 2026-11-30 11:45 +0100 |
| Region | 5540-5580 x 7620-8067; 5540-6190 x 7630-7665; 6150-6190 x 7460-8067; 5960-6190 x 7460-7490; 5960-5985 x 6350-7490; 5540-5660 x 8420-9256; 5540-5900 x 9255-9520; 10470-10520 x 16960-17030 |
| What | eof run 79 (user priority 2026-11-30, item 1: the contradiction, the block's Ambiguity 250 / proposed R65): (a) latch B's enable lc2_w8169 drawn to its source: the metal x 5560 north of (5560,8067) to the pad (5560,7645), the row y 7636-7655 east to the through pad (6168,7645), that pad's metal south to lc2's lc2_w8646 (6168,8067) and north, west along y 7475 and north on x 5972 to tl6's port tl5_w3505 (5972,6350); (b) the re-read of latch B's data: the contact (5622,8910) of the thin metal x 5626 on the output box of lc2's inverter (a fix in trace/lc2.txt and two labels in trace/busl.txt, a commit of its own), lc3's two boxes of the same build under the same metal for comparison (no change there), and the thin metal x 10484 over the box (10476-10518, 16980-17012) at the far end of the line (eof's Ambiguities 219, 222) |
| Branch | eof |
| Status | tracing (part merged 36467df at 2026-11-30 12:15 +0100) |
