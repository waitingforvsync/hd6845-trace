

## 2026-12-21 00:23 UTC  Issue #22: `claim.py take` updates a claim you already hold

At the user's request (Tom Seddon's session, Claude Opus 5.5), while no claim was held. `tools/claim.py take`
of a claim you already hold (a kept claim, status "tracing (part merged ...)" included) changes nothing when
`--region` and `--what` are as the claim has them; when they differ it rewrites Region and What to the ones
given (so a region can shrink, which `extend` cannot do), adds or updates an "Updated" line, and pushes one
commit "Update claim PREFIX: ...", after the same overlap check against other claims as a new claim gets
(`--overlap-ok` as before). `/trace6845` step 3 already passes both every round; its text now says to give
this round's. Tested against a scratch bare repository (never the shared one): new claim; same again (no
commit); changed (updated, Updated line added); overlapping another person's claim (refused); with
`--overlap-ok` (updated, one Updated line); `--dry` (nothing pushed); someone else's prefix (refused); a kept
claim (updated, its Status kept). Closes issue #22 (its first proposed fix; `extend` had covered the overlap
half since 2026-11-30).
