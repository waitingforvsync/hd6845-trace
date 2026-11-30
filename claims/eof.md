# Claim: eof

Written by `tools/claim.py take`. Removed by the coordinator when the work is
merged, or by `tools/claim.py release` if it is abandoned.

| Field | Value |
|---|---|
| Who | waitingforvsync |
| Claimed | 2026-11-30 10:42 +0100 |
| Region | 5440-5840 x 7540-8067; 5840-6260 x 7540-7585; 5840-6190 x 7630-7665; 5600-5775 x 6351-7540 |
| What | eof run 78 (user priority 2026-11-30, items 1 and 2): (1) the source of lc1_w7733, the data of latch D that makes lc_step: the poly row y 7552-7570 from lc1's drawn end (6240,7561) west to its pad (5537,7561), the pad's metal west and south on x 5474 through the pad (5470,7866), the jog y 7952 and x 5516 south to lc2's port lc2_w8341 (5516,8067); (2) the driver of ral_stb, the strobe of the RA latches' input pass transistors: the metal from tl6's port (5755,6350) south (x 5755, 5714, 5625, the arm on the row y 7561, x 5516) to the pad (5516,7910), and the gate unit in the west half of cluster E (x 5600-5840, y 7790-8065) whose output that pad is on and which lc1_w7733 gates; if the run allows, latch B's enable lc2_w8169 north of (5560,8067) to the pad (5560,7645) and the row y 7645 east to the pad (6162,7650); nothing of gate E1 or latch D |
| Branch | eof |
| Status | tracing (part merged d0c4faa at 2026-11-30 11:27 +0100) |
