

## 2026-12-20 23:38 UTC  `pads` row marked done; R92 for `inrow`'s gate 0

At the user's request (Tom Seddon's session, Claude Opus 5.5); the point left open by the fix of issue #25.
The Wave 1 row `pads` said partly done; its work is finished: output driver and RES/LPSTB buffers here, the
bottom-right input pads' strips, cells and node wires and all 40 bond pads by `padring`, the data pads by
`dpad`, every buffer equation firm. Row rewritten as **done** (old text: "output driver done; input buffers
done; only MA3's bond pad drawn (the rest is `padring`). Its notes' data-pad section is superseded by `dpad`
(row added 2026-11-18)"). `notes/blocks/pads.md` gets Status and Not done sections: the inverter it called
unidentified is `inrow`'s gate 0, `rst_ck` = NOT `rst_a_n`, which rests on the two `?D` of the pull-down's
outline alone and which nothing tracked: new Re-read item R92.
