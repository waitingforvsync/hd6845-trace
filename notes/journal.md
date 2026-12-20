

## 2026-12-20 23:03 UTC  Trace ambiguities on the Re-read list; /trace6845 falls back to it, then says when nothing is left

At the user's request (Tom Seddon's session, Claude Opus 5.5). Of the 14 ambiguities labelled **Settle by:
trace**, ten were reachable by no package `/trace6845` would take: five lay in packages marked done (AMB-019,
020, 026, 028's `tc2` part, 048), and the rest in no Queue row or Re-read item (AMB-010, 016, 024, 034, 037).
Re-read items R83-R91 now cover AMB-010, 016, 019, 020, 024, 028, 034, 048 and 037; AMB-026 is added to R35,
which already covered it. Each of those entries' Settle by line names its item. The register's header says
every trace entry names one. The page now shows 77 of 91 re-read items open.

`/trace6845` step 2: when no Queue row is left to take, it takes the first open, unclaimed Re-read item,
claims the prefix of the block it names and works it as a `(continue)` run (precedent: `trunks` for R4, `regs`
for R52 and R72); before this it only ever took Queue rows. When there is nothing left at all it claims
nothing and reports "Nothing left to trace ... Ready for simulation (M5)", or "Nothing free right now" when
the rest is only held by others' claims, and names any open trace ambiguity without an item. `PLAN.md` M5 says
that report is when M5 starts.
