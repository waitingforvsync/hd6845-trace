

## 2026-12-21 00:09 UTC  Issue #21: verdicts name the reviewed commit; merge gate check 5c (a warning)

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held, as the issue's notes
asked. **Verdict lines name the commit the round reviewed**: `Round N (at <commit>): ...`, a label allowed
first (`Round 2 (latch C, at 88bafbc): ...`). `tools/mergecheck.py`'s verdict pattern now accepts the
parenthetical (it already appears in seven notes files; no notes file's result changed: the same 26 old notes
fail `--review-test` as before). **New check 5c**: when the branch changed `trace/PREFIX*.txt`, the last
verdict must name a commit that is an ancestor of HEAD, and the package's connections now (`tools/sameconn.py`
with `TRACE=PREFIX`) must be those of that commit, allowing renames whose old names are under "Former names"
in `notes/signals.md` (only names that disappeared are mapped). **A warning for now** (`CHECK_5C_FAIL =
False`); the issue's rollout turns it into a failure once a few packages have merged with the new form.

`tools/sameconn.py` is refactored into `snapshot()`, `working_tree()`, `renamed()` and `differences()` for the
gate; its output is unchanged (byte-identical on `TRACE=tl5`, 731f5383 against be2c86bf). Documented in
`notes/workflow.md` steps 6 and 7, `/trace6845` step 6 and `.github/pull_request_template.md`.

Tested on a scratch working tree whose commits were never pushed: no commit named fails; geometry-only change
passes; connection change fails; `tools/rename.py rst_ck rst_ckx` passes; the same rename by hand, without a
Former names row, fails; a commit not on the branch fails. Replayed over the twelve merges the issue's
prototype flagged: busl, cdp3 (two), eof, tl5 be2c86bf pass; tc1 (rename plus a metal marked uncertain)
passes; the four post-merge joins (cdp2 2b03c5ef, cdp4 951d9e5b, tl2 414c4136, tl4 bdd02a32) fail, as they
should; tl5 29cc7206 fails on the prototype's wrongly found verdict commit (the repeated line), which an
explicit `(at ...)` avoids; lc2 skipped (its verdict was not on the branch). Full gate run on main for `dlat`:
PASS, 5c skipped. Left: tell the regular tracers (a run started before a `git pull` has the old instructions),
and switch 5c to a failure later.
