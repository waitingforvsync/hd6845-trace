---
name: refresh6845
description: Coordinator housekeeping for the HD6845S die trace - rename placeholder signals whose identity the trace now establishes, bring notes/operation.md up to date with the extraction, regenerate out/, and push. Run by anyone with write access to the shared repository (the owner or a collaborator), or by an agent their session starts for it, on main in their own main checkout, one refresh at a time, on Claude Fable 5.2. Invoke it only when the user asks for a refresh or the session that started you tells you to run it; never on your own judgement, and never inside a tracing run or a package's working tree.
argument-hint: "[--no-renames]  (optional: only operation.md and out/)"
model: claude-fable-5-2
---

# /refresh6845: renames, operation.md, out/

This is coordinator's work (`CLAUDE.md`, "Parallel work and the coordinator"): it
edits files across every block, `notes/operation.md` and `out/`, and writes the journal.
**Anyone with write access may run it** (user, 2026-12-17: "anyone, not just me, can perform
/refresh6845"), the owner or a collaborator: for the length of the run you act as the
coordinator for the files these steps name (trace labels and notes in every block, the
glossary, the master list's `rename` row, `notes/operation.md`, `out/`, the journal, your cost
report), with `HD_COORD=1` where a tool asks for it, and for nothing else. Handoffs (`/handoffs6845`), the rest of
the master list, `notes/ambiguities.md` beyond the waiting closures of step 1, `floorplan.txt` beyond a misplaced label, `PLAN.md`,
`CLAUDE.md` and the shared tools stay the coordinator's. Only one refresh runs at a time: step 0
takes the claim `rename` as a lock and step 5 releases it.
Run it in your main checkout, on main. Do the steps in order. Each step ends in a commit,
so a failure later leaves the earlier steps done and pushed. If a check fails and these
instructions do not say what to do, stop and report. Never push a failing state.

## Who runs this

A person with write access types `/refresh6845`, or their session or an agent it starts invokes it
through the Skill tool (`--no-renames`, if wanted, as the skill's arguments). For an agent, "the
user" in this file is whoever started you: you cannot ask them anything, so "stop and report"
means stop and make the report your final message, and one invocation is one refresh.

**Starting an agent for it**: without `isolation: "worktree"` (it works on main, in the main
checkout), with a prompt that says to invoke `/refresh6845` and no more. It commits and pushes
main at every step: commit nothing in this checkout, and start no second refresh, until it has
reported. **Start it with `model: "fable"`** (user, 2026-12-23): an agent keeps the model it was
started with, and a coordinator's checkout may default to another. Renames and the wording of
`notes/operation.md` are decisions about what the trace establishes, and no tool checks their
meaning. The `model:` line above only helps when a person types the command.

## 0. Start

Stop, having changed nothing, unless all of these hold:

- **You are Claude Fable 5.2**: the "You are powered by" line of your instructions names it. If it
  names another model, take no lock and change nothing. In a session with the user, ask them to run
  `/model fable`; as an agent, report that the run must be started with `model: "fable"`.
- **You can push to the shared repository's main** (write access: the owner, or a collaborator the
  owner has given it; `tools/claim.py list` runs, and the lock below proves the push). Without
  write access, what you want renamed goes into your handoff or pull request.
- You are in the main checkout of your clone (`git rev-parse --git-dir` prints `.git`), not a
  package's working tree, on main after the pull below, and `cache/` is built (`cache/metal.npy`
  exists: step 4 draws on the photos).
- **No one is refreshing or applying handoffs**: `tools/claim.py list` shows no claim `rename` or `handoffs`,
  your own name's included (another session of yours may hold it). A stale one (its holder's session is gone) is released by its holder or, after asking them,
  by the owner.
- `git status --short` shows no modified tracked file: step 2 undoes a failed batch with
  `git checkout -- .`, which would take someone's uncommitted work with it.

**Before every push in this run**, run `.venv/bin/python tools/shrinkcheck.py --against origin/main`
(the steps commit with `git commit`, which does not run it; `tools/ship.sh` in step 5 does). It
must exit 0. If it, or `ship.sh`, reports a file as cut or deleted, the refresh has lost something
by accident (renames rewrite lines, they do not remove them): find it and restore it, and never
add a `Shrink-OK:` line to a refresh's commit. Run `.venv/bin/python tools/closurecheck.py --against
origin/main` too: it must exit 0 (an ambiguity is closed in a refresh only as step 1 says).

Never force-push (`--force`, `--force-with-lease`). A rejected push means someone else
pushed first: pull, re-check, push again.


```
git switch main && git pull --ff-only
tools/claim.py list
tools/claim.py take rename --region "0-1 x 0-1" --what "refresh: renames, operation.md, out/"
```

If `take` says STOP, stop: a refresh or a handoff pass is running. The claim is the lock (its region is a corner of the die that no package covers, so it blocks no
tracer). **Release it when you stop, however the run ends**, finished or stopped at a failed check:
`tools/claim.py release rename --note "refresh done"` (or what stopped it). Every step ends in a
commit, so there is never a reason to keep it over a stop.

Run `tools/claim.py handoffs`: unprocessed handoffs in `handoffs/` are a separate job
(`/handoffs6845`), but their notes are input to step 2. Find the last journal
entry titled "Refresh" (`grep -n '^## .*Refresh' notes/journal.md | tail -1`): what was
merged since then is what this run must take in. Read those journal entries, the master
list's `rename` row, `notes/signals.md` (its rules first), `notes/operation.md`, and the
block notes of every package merged since.

## 1. Baseline

```
mkdir -p cache/scratch/refresh
.venv/bin/python tools/netlist.py | head -1                              # must be 0 errors, 0 warnings
.venv/bin/python tools/names.py snapshot cache/scratch/refresh/before.json
.venv/bin/python tools/unsure.py --equations > cache/scratch/refresh/eq_before.txt
```

**Closures that wait for a Fable check.** `.venv/bin/python tools/closurecheck.py --waiting` lists the
ambiguities "Proposed resolved ... awaiting Fable check": a coordinator on another model, without quota,
left them for you. For each, answer the five questions of the brief in `notes/workflow.md` ("Closing an
ambiguity") yourself. Upheld: mark the entry resolved, with the evidence as you checked it, and drop the
line. Not upheld: replace the line by a dated one saying what is missing. This is the one thing a refresh
may change in `notes/ambiguities.md`. Commit it by itself, with a line `Closure-OK: AMB-NNN: Fable check,
YYYY-MM-DD` for each entry closed, and name them in the journal. An entry left open whose label should
change, or that needs a Re-read item, goes into your report for the coordinator.

## 2. Renames (skip with --no-renames)

```
.venv/bin/python tools/names.py candidates
```

Decide each rename yourself. The tool only finds candidates.

**When to rename.** A placeholder (a block prefix and a local name, or an older name kept
as an `@alias`) is renamed when the trace establishes what the signal is:

- a join to a net that already has a functional name, on **firm** geometry
  (`names.py candidates` section 1; never section 2, trap 17 of the tracing guide);
- or an identity the block notes and `notes/operation.md` mark as traced, not believed:
  a register's bits found by its write strobe and the data bus, a counter's bits by
  their joins, a comparator's output by both of its inputs.

- **or two or more names on one net, on firm geometry, whatever kind of names they are** (user,
  2026-11-19: "rename / consolidate any signals which are known to be the same with their proper
  name. I thought that was the point in the rename step"). `names.py candidates` lists only nets
  with a functional name; placeholder-to-placeholder aliases are consolidated too, onto the net's
  canonical name (the first word of its `@alias` lines), so that after a refresh the only `@alias`
  lines left are joins through an uncertain item and cell pin names made from a template. A signal
  on several nets that is known to be one signal (buffered copies) gets names that say what it is
  (`rst_ck`, `rst_rc`, `rst_lat`), not what it was once believed to be.

Leave alone: identities that are "believed", "by position", "from the datasheet" or
marked in `operation.md`; aliases whose glossary row says why both names are kept (for
example a cell's own name for a pin it shares); and supply nets. When in doubt, do not
rename: write in the glossary row what is known, and list the doubt in the journal entry.

Leave alone too, until the whole circuit is known (user, 2026-12-27: "this can get fixed later"):
**a local inverter or buffered copy of a named signal that is a net of its own**, however firm
its equation (`eof_w16040` = NOT `ck_out`, `eof_w15128` = NOT `rst_n`, `bc3_w17605`, `tl3_w3373`,
`bl1_ck_n`, `tcw_o3550`, `lc1_w7170`). Several nets are the same inverse, so a good name says
what each copy is for, and that is known only when the logic it feeds is understood. List them
in the journal entry as left on purpose and do not ask again. (Two names on **one** net are
still consolidated, as above.)

**Put off what a tracer is using** (user, 2026-12-24). Before each batch:

```
.venv/bin/python tools/names.py inuse OLD NEW [OLD NEW ...]
```

`free`: rename it. `PUT OFF`: a claimed package has the name in its files or on its pushed branch. Leave
it out of the batch and record it with `tools/names.py putoff OLD NEW ...`; the next refresh finds it in
section 4 of `candidates`. `due`: two refreshes have put it off already, so rename it now, whoever uses
it.

**What to call it.** By `notes/signals.md`'s rules, and consistent with the names
already in the glossary: pin names as on the datasheet; register bits `r<reg>_b<bit>_q`
(and `_a`, `_n2` for the latch's nodes, as `r3_b7_*`); write strobes `wr_r<reg>`; counter
bits `hc3`, `rc2`, `sl1`; comparator results `<counter>_eq_r<reg>`; data bus lines by
the names the glossary already uses for that bit. Bit numbers must come from the trace
(the carry direction, the data bus fan-out), never from a guess about layout.

**How.**

- Before renaming an alias onto its canonical name, reword the sentences that name both ("A is B"
  becomes "B is B"): describe the old wire ("the wire `tl5` called w5936 is `tl3_w3982`"). An old name
  may stay only in prose or a note, never in a field a tool reads (a port's name, layer, place or
  direction; a trace file's code): "(old name)" beside it does not exempt it from `signals.py --docs`
  and breaks the tool (2026-12-21, `ports.d/amr.txt`). Keep the
  journal's rename records (lines with `->`) as written.
- Labels drawn in trace files: `tools/rename.py OLD NEW [OLD NEW ...]`. It renames in
  trace files, notes, plan and floor plan, drops `@alias` lines that become self-aliases,
  and adds rows to "Former names".
- Names made from a cell template (`N ... cdp1_{}_q` with `@inst ... tag=a0`):
  `rename.py` cannot reach them. Change the template so that the tag is the whole stem
  (`{}_q`), and set every `@inst` tag of that cell, **in every file that uses the cell**
  (`grep -n "@inst CELLNAME" trace/*.txt`), to the full stem: the new name where the
  instance is identified (`tag=r8_b5`), the old full stem where it is not
  (`tag=cdp1_c5`), so that unidentified instances keep their names. Then run
  `tools/rename.py` with the concrete old and new names for the notes and the glossary.
- Glossary: a row for every new name, saying what it is and how that is known (moved
  and corrected from the placeholder's row); remove placeholder pattern rows that no
  longer match any net; keep "Former names" (rename.py fills it).
- Do it in batches of related names (one register, one bus). After each batch:

```
.venv/bin/python tools/names.py compare cache/scratch/refresh/before.json   # must end "only names changed"
.venv/bin/python tools/signals.py            # 0 not in the glossary
.venv/bin/python tools/signals.py --docs     # no former names left
```

`compare` lists every net whose names changed. Read the list: every line must be a
rename you meant. If it passes, commit the batch locally (`git add trace notes floorplan.d
floorplan.txt PLAN.md CLAUDE.md && git commit -m "Refresh: rename <batch>"`), not yet
pushed. If it fails (a transistor or a connection differs, or a net lost its names),
undo only this batch (`git checkout -- .` back to the last batch's commit) and find out
why before trying again.

When all batches pass, look once more, because a package may have been claimed or a branch pushed since:

```
.venv/bin/python tools/names.py inuse --unpushed
```

It checks every rename you have committed and not pushed. If one is now `PUT OFF`, undo its batch while
nothing is pushed (`git revert --no-edit COMMIT`), record it with `putoff`, and make the rest of the batch
again. Commit `notes/renames-put-off.tsv` if it changed (`putoff` also drops the entries renamed since).

Then rewrite the master list's `rename` row (what this refresh renamed,
what is left and why, in at most about 600 characters: it replaces what the row said, and the
earlier refreshes stay in the journal's rename records), commit it, and push:

```
git push origin main
```

If the push is rejected, someone merged a package meanwhile: `git pull --rebase origin
main`, then rename anything their package added under an old name (`tools/rename.py`
again), run `names.py inuse --unpushed` again, check the extraction, `signals.py` and `signals.py --docs`, and push.

**Tell collaborators.** Branches in flight that use an old name will fail
`tools/mergecheck.py` (former names) until they run `tools/rename.py --catch-up` after merging
main. `/trace6845` already says so. It reads "Former names", so check that every rename of this run has its
row there, those made through a cell's template too. List the renames in the journal entry (step 5).

## 3. `notes/operation.md`

The page states only what the extraction supports, each statement marked **firm**
(`tools/unsure.py --equations` says FIRM: the equation survives without every uncertain
item, and so do its inputs' joins to their drivers), **marked** (DEPENDS or INPUT?: extracted, but resting on a `?` item or an undrawn join; name the
assumption), or **open**. Keep its structure and its plain style.

```
.venv/bin/python tools/unsure.py --equations > cache/scratch/refresh/eq_after.txt
.venv/bin/python tools/netlist.py | head -1
```

- Update the header line (date from `date '+%Y-%m-%d'`, nets, transistors) and the count
  of firm equations.
- Every name on the page is the current name (`signals.py --docs` checks former names).
- Tracers do not edit this page (user, 2026-12-24): what they found is in their notes, and in their
  handoffs under "For `notes/operation.md`", which the handoff pass applies and the journal records.
- Take in each package merged since the last refresh: what it establishes about clocks,
  counters, registers, comparators, the row address, outputs and the step logic. Add or
  change rows; move an item between open, marked and firm only on evidence, and check
  each equation you cite against `eq_after.txt` (FIRM, INPUT? or DEPENDS).
- Compare `eq_before.txt` with `eq_after.txt` for equations that changed status, and make
  the page agree.
- Update "Not established at all" and the closing references (AMB range, Re-read range).
- Do not add anything the extraction does not support. A belief goes in as "believed"
  with its source, or not at all.

Commit and push: `git add notes/operation.md && git commit -m "Refresh: operation.md (<summary>)" && git push origin main`.

## 4. `out/` and your cost report

`python3 tools/costs.py` updates `costs/<your git name>.json` for the dashboard (numbers only).

```
HD_COORD=1 .venv/bin/python tools/build.py
```

It must report 0 errors, 0 warnings, 0 ports parse errors and 0 names outside the glossary. Look at the
floor plan (`out/floorplan.jpg`, a crop around blocks changed since the last refresh)
for labels that overlap or blocks drawn in the wrong place. Fix their `floorplan.d`
fragment or `floorplan.txt` and rebuild. Run `tools/coverage.py` and note its three
percentages. Commit and push:

```
git add out floorplan.txt floorplan.d costs && git commit -m "Refresh: out/ rebuilt (<nets> nets, <transistors> transistors)" && git push origin main
```

## 5. Journal and report

Append a journal entry `## YYYY-MM-DD HH:MM UTC  Refresh` (time from `date -u '+%Y-%m-%d %H:%M'`): the renames
(old -> new, by batch), what changed in `operation.md`, the extraction and coverage
figures, and anything left unrenamed on purpose, with the reason (the renames put off, and for which package). Commit and push it
(`HD_COORD=1 tools/ship.sh "Refresh: journal" notes/journal.md`), then release the lock
(`tools/claim.py release rename --note "refresh done"`). Then report to the
user (an agent: as its final message) in under 250 words. A collaborator's entry says who ran the
refresh (the git name), as a handoff does.
