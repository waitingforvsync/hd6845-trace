---
name: trace6845
description: Take the next package of the HD6845S die trace from the master list, claim it, trace it by the project's rules, review it independently in rounds until a round finds nothing that changes a connection, merge it into main and hand off to the coordinator. Run by a collaborator with write access, or by an agent started for one run of it, on Claude Fable 5.2 in the repository's main checkout. Invoke it only when the user asks for it (by name, or "trace the next package") or when the session that started you tells you to run it; never on your own judgement, and never as a reviewer.
argument-hint: "[PREFIX]  (optional: the package to take; default the first free one in the queue)"
model: claude-fable-5-2
---

# /trace6845: one package, end to end

The project traces with Claude Fable 5.2 only (user, 2026-11-17), and the merge gate checks it.
The `model:` line above puts the session on it only when a person types `/trace6845`. When a
model or an agent invokes this skill, the session keeps the model it has: step 0 checks it. The
reviewer agents must be started with `model: "fable"`.

You are a tracer on the HD6845S die trace. This command takes one package from the
master list and carries it through to main. Work through the steps in order. Do not skip
the review or the merge gate. If a step fails in a way these instructions do not cover,
stop, push what you have to your branch, and report to the user. Do not improvise around
the rules.

The rules you work under are in `CLAUDE.md` (already loaded), `notes/workflow.md` and
`notes/tracing-guide.md`. Where this file and those disagree, those win; tell the user.

## Who runs this

A person types `/trace6845 [PREFIX]`, or an agent invokes it through the Skill tool (the PREFIX,
if any, as the skill's arguments): an agent that the coordinating session, a loop or a workflow
started for one run. The steps are the same. For an agent:

- **"The user" in this file is whoever started you.** You cannot ask them anything. Where a step
  says to stop and report, stop, and make the report your final message; where it says to ask,
  stop and report the question. Do not wait for an answer, and do not decide for them what these
  instructions leave to the user.
- **One invocation is one run of one package**: one gate group, or up to three batches of small
  pieces (step 5), each reviewed and merged, then one handoff (step 8) and the report (step 9),
  or a stop. Do not take a second package afterwards; whoever started you starts the next run.

**Starting an agent for it** (the coordinating session, a loop, a workflow): one fresh agent for
each run, started with `model: "fable"` and without `isolation: "worktree"` (the run makes its
own working tree in step 4, and step 0 wants the main checkout), no deeper than the second layer
below the main conversation (its reviewer is one layer further down, and Claude Code allows
three). Its prompt says to invoke `/trace6845`, with the PREFIX if you chose one, and nothing
about how to trace: this file and the guide say that. One run at a time in a checkout, unless
the owner has said otherwise: claims carry the checkout's GitHub login, so two runs there are
one claimant. Wait for its report, then do the coordinator's follow-up for its handoff.

**Where an agent you start has no Agent tool** (Claude Code cloud sessions, 2026-12-28), the run is
still made by an agent, and whoever started it starts the reviewers for it. Say in its prompt that
you will; without that, step 0 stops it. Nothing else about the review changes: every round is
still a fresh agent on `model: "fable"`, never the tracer and never you.

- **The tracer**, at each round of step 6: ship the state to be reviewed; write the brief, filled
  in, to `cache/scratch/PREFIX/brief-N.md` (two files for two halves) with nothing in it but the brief;
  and end the turn with a message that begins `REVIEW NEEDED` and gives the brief's absolute path,
  the round number and the commit. Change nothing in the package until the report comes. Then check
  your model again (step 0) and go on with step 6.
- **Whoever started it**: start one fresh agent for each brief. Its prompt begins with the brief's own
  first sentence (`tools/costs.py` knows a reviewer by it), names the file as its complete brief, to
  be read first and followed exactly, and adds nothing about the package. Send its report to the
  tracer as it stands, unedited and with no opinion of yours.
- The notes' Review section says that the session that started the run started the reviewer.

**Commits made by an agent say so.** End each message you give to `tools/ship.sh` with the attribution
lines your instructions give; if they give none, with a blank line and
`Co-Authored-By: Claude <noreply@anthropic.com>`. In a cloud session the commits carry the name of the
person whose session it is (fifty-one of 2026-12-30 went in under a person's name with no such line).

## 0. Preconditions (stop if any fails)

- **You are Claude Fable 5.2**: the "You are powered by" line of your instructions names it. If
  it names another model, run no tool for the package and change nothing. In a session with the
  user, ask them to run `/model fable`; as an agent, stop and report that the run must be started
  with `model: "fable"`. Read that line again whenever a reviewer agent's report arrives: a turn
  that a reviewer's notification starts can run on the checkout's default model (it did on
  2026-11-25), and one response for the package from another model fails the gate.
- You have the Agent tool: step 6 starts the reviewer with it. Or your prompt says that whoever
  started you will start the reviewers ("Who runs this"). An agent started too deep, or without
  that tool, and not told so cannot get a review: stop here, before claiming, and report it. Never review
  your own tracing instead, and never merge without the review.
- You are in the repository's main checkout, not a worktree, and `tools/claim.py list`
  runs. A remote points at `waitingforvsync/hd6845-trace` and you can push to it (write
  access; ask the owner if not).
- `cache/metal.npy`, `cache/acid.npy`, `cache/acid1b.npy` exist (else `tools/prepare.py`
  then `tools/align.py`, which take a while) and `.venv/bin/python` imports shapely,
  opencv, skimage, networkx, scipy.

## 1. Pull, then read

```
git switch main && git pull --ff-only
```

Then read, in full: `notes/workflow.md`, `notes/tracing-guide.md`, `notes/layers.md` and the
latest entry of `notes/journal.md`. Then run

```
.venv/bin/python tools/brief.py
```

It prints the claims (as `tools/claim.py list` does), the handoffs waiting, and the Queue of
`notes/work-packages.md` in its order, one line per row.

Do not read `notes/work-packages.md`, `notes/operation.md` or a package's whole notes file from
end to end. They have grown past what one session can hold (2026-11-30: 370 kB, 195 kB, and
1.7 MB for `eof`'s notes), every tracer was reading them in part by guesswork, and that reading
cost more than tracing a small piece. `tools/brief.py` gives you the part that decides what to
do. Of `notes/operation.md` read the section "How to read this page"; search the rest
(`grep -n NAME notes/operation.md`) for the signals your pieces touch, when you need what is
known about them. That page can be behind main: tracers' findings reach it with the next handoff pass.
Where it calls something open, or disagrees with the glossary or a block's notes, look in those and in
the extraction (`tools/unsure.py --equations NAME`) before you spend time on it.

## 2. Choose the package

**If you already hold a claim** (`tools/claim.py list` shows you as Who; `handoffs` and `rename` are
locks of another job, not packages: leave them alone), continue that package:
its notes' Not done list is where to start, and steps 3 and 4 resume your claim and worktree.
This is the normal case in a loop. One exception: if the package you hold is closed in the Queue
(`tools/brief.py` marks its row `[done]`; `eof` since 2026-12-10), finish the review and merge of
anything of it still on your branch, hand off, release the claim (`tools/claim.py release PREFIX
--note "package closed"`) and choose again: what it left is in the rows of the regions it lies in.
Otherwise, if a PREFIX was given (typed after the command, or
passed as the skill's arguments by whoever started you), take that. If not, run

```
.venv/bin/python tools/nextwork.py
```

It reads main's claims, Queue, Re-read list and handoffs and applies the rules below; its first
line names what to take (`work: queue PREFIX ...` or `work: re-read R<n> ...`, exit status 0) or
says there is nothing (`nothing free: ...`, 3; `nothing left ...`, 4). Take what it names, by
these rules (they are what the tool applies; the choices it leaves are yours). The first row of
the **Queue** in `notes/work-packages.md` that:

- is not claimed (`tools/claim.py list`), and whose region does not overlap a claim whose
  status is not "merged";
- is not done or closed (`tools/brief.py` marks such a row `[done]`);
- has no handoff waiting (`handoffs/PREFIX-*.md`, 2026-12-22): until the coordinator applies it
  the row is out of date and may name work that is finished. (Told to take such a package by
  name, read its newest handoff first: that, not the row, says what is left.)
- is tracing work: skip `rename` (it is `/refresh6845`'s, and a claim `rename` or `handoffs` is a refresh or
  a handoff pass in progress, not a package) and `verification`, which is the coordinator's;
- for a row of several parts (`tl1`-`tl6` "in six parts"): the lowest-numbered free part.
  Divide the row's region into that many equal strips across its longer side unless the
  row says otherwise; your region is your strip;
- for a `(continue)` row or a `partial` package: the existing prefix, files and notes. Start
  from the notes' "Not done" list. Do not survey again, unless the row says to survey first (the
  notes are then older than what other packages drew in the region): that survey is the run's
  first piece, and it rewrites the notes' Not done.

**When no Queue row is left to take** (every row done, closed or claimed), the tool names a
**Re-read item** instead (`notes/work-packages.md`, "Re-read list"; added 2026-12-20): the first
whose status is open (not done, struck out or standing), that no claim names, whose region
overlaps no claim, and that no waiting handoff of a block it names speaks of. Claim the prefix of the block it names (the first one in its Block column not
yet listed as done in its status, for an item that covers many blocks) with `--what "R<n>: ..."`
(the tool reads that "R<n>:" as the item being taken), and work it as a `(continue)` run of that
package: the item's "What to re-read" is your Not done, and its status line is what your handoff
proposes for it. **Read the item's whole row before you claim it**: `tools/brief.py R<n>` prints it,
its status first, which says which blocks are left and carries leads from earlier runs and the
coordinator. `tools/nextwork.py` shows only the start of it. Precedent: `trunks` for R4, `regs` for R52
and R72.

**When the tool says there is nothing** (exit status 3 or 4), stop, having claimed nothing, and
make its output your report: its first line as it stands, then its detail lines. `nothing free`
means claims are held or handoffs are waiting, which can still bring work; `nothing left: ready
for simulation (M5)` means no claim, no handoff and nothing open; `nothing left to take, but not
ready` names open "Settle by: trace" ambiguities that have no Re-read item yet, for the
coordinator. A loop runner reads the same tool's exit status before it starts a run.

Say which package you chose and why, in one line, and go on. Do not ask. Then:

```
.venv/bin/python tools/brief.py PREFIX
```

prints the package's rows of the master list (its Queue row, its master row, the Re-read items
that name it, the open ones with their status first; where a row or a section is cut it says so and
how to see the rest: do, for what you are about to work on), the current **Status** and **Not done** of its notes, and how to list its ports and
open ends (`tools/openports.py --prefix PREFIX`: the ports whose wire stops with nothing drawn
beyond). That is your starting point. The rest of the notes is the record: search it when a
piece needs it.

## 3. Claim it, before any tracing

```
tools/claim.py take PREFIX --region "x0-x1 x y0-y1" --what "one line: what you will trace"
```

It pulls main again and refuses a taken prefix or an overlapping region; for a package you
already hold it changes nothing when the region and the line are as the claim has them, and
otherwise rewrites the claim's Region and What to this round's (after the same overlap check), so
give this round's region and task each time, not the first round's (issue #22, 2026-12-21). If it
refuses, go back to step 2. Never edit `claims/` by hand.

When a piece leads outside the region you claimed (the wire turns, its driver lies elsewhere),
add the region to the claim, do not release it and take it again:

```
tools/claim.py extend PREFIX --region "x0-x1 x y0-y1" [--what "the new one line"]
```

## 4. Your own working tree and branch

```
tools/newwork.sh PREFIX
```

It reuses your worktree and branch if you have them (the next round of a loop), with main merged
in. Then work **only** in the directory it prints (`../hd6845-trace-PREFIX`). Run every
command there, and run tools through `tools/t.sh PREFIX tool.py ...`.

## 5. Trace

Follow `notes/tracing-guide.md` exactly: try the known cells first, survey once, then
the loop of trace a piece, overlay, extract, write the notes, ship:

```
tools/ship.sh "Subject" trace/PREFIX.txt notes/blocks/PREFIX.md floorplan.d/PREFIX.txt ports.d/PREFIX.txt
```

- **Before drawing anything, write the survey and a draft of the geometry to disk**:
  `cache/scratch/PREFIX/survey.md` (what is where, with coordinates; each measurement with the
  command that gave it) and, per piece, `cache/scratch/PREFIX/draft-PIECE.txt` (trace-file
  lines, corrected there until the overlay fits, then moved into `trace/PREFIX.txt`). They are
  not committed. If your context is compacted in mid-piece, you resume by reading those two
  files and the notes; without them you survey again.
- Measure with the shared text tools before you render: `tools/px.py` (colour profiles),
  `tools/textmap.py` (a rectangle as text maps), `tools/opendiff.py` (large open diffusions),
  all in section 2 of the guide.
- **Ports**: every wire that leaves the piece goes in the notes' Ports table and, one per
  line, in `ports.d/PREFIX.txt` (guide, section 8). `tools/ports.py --near X,Y` shows what
  other packages have at a place; `tools/ports.py --prefix PREFIX` what yours meet.

- Files you may change: section 10 of the guide and step 3 of the workflow (your trace,
  notes, floor-plan fragment, `ports.d/PREFIX.txt`, your own tools; the glossary). The
  coordinator's files (`notes/work-packages.md`, `notes/ambiguities.md`,
  `notes/journal.md`, `floorplan.txt`, `PLAN.md`, `CLAUDE.md`), `out/`, `claims/` and the
  shared tools are not yours. What you would change there goes into the handoff (step 8).
- **If `ship.sh` refuses a file as cut or deleted** (`tools/shrinkcheck.py`): when the cut is
  one you meant and your notes explain it, add `Shrink-OK: PATH: reason` to the commit message
  (one line per file; `notes/workflow.md`, step 3). Otherwise do not get around it: find what
  your edit lost and restore it, or stop and report.
- Timestamps in notes: `date '+%Y-%m-%d %H:%M %z'`.
- Scope: a package can be bigger than one session. Finish whole pieces. When your
  context is getting full, stop starting new pieces: make the notes' Status and Not done
  exact, and go to step 6 with what is finished. Reviewed, finished pieces are worth
  merging; a half-drawn piece is not (leave it out of the trace and describe it in Not
  done).
- **Work by region, in pieces as large as a review can hold** (user, 2026-12-10). The normal
  piece in random logic is a **gate group**: every unit between two rails, or one column of a
  block, as the package's row names it, with the wires between its units. Survey it once
  (`.venv/bin/python tools/undrawn.py X0 Y0 X1 Y1` shows where nothing is drawn yet, run without
  `TRACE`; `tools/railprof.py` down each rail lists the gates under it), then draw all of it
  before the review: up to about 30 transistors. Take a larger group in halves along a rail.
  Do not stop after each unit, and do not follow a wire out of the group to draw one unit
  somewhere else: a wire that leaves the group ends as a port, and its far end belongs to the
  group it reaches. (Why: `eof` was 131 runs of one wire or one unit each, every one starting
  cold in a new place with its own review, merge and handoff; runs 108-131 drew 54 transistors
  in 24 runs.) Units of one build inside a group are each read in place and go to the review
  together.
- **Pieces smaller than a group are batched: a round is a batch, with one review.** A full review has a large fixed cost
  (reading the guide, calibrating colours): one reviewer used about 250,000 tokens to check a
  three-transistor NOR, and on 2026-11-30 ten rounds of one small piece each spent more than half
  of what they cost on review and a fifth on reading in. So trace several small pieces, shipping
  each to the branch as it is finished, and then go to step 6 once with all of them:
  - **small cells of the same build** (the same kind of gate in one column or row, read by the
    same method): at most three pieces and about a dozen transistors in one review;
  - **wiring pieces and re-reads** (a wire followed to its driver or its loads, an open end of
    `tools/openports.py` closed, uncertain items re-read at their own places): up to five pieces
    in one review, of one build or not. They may follow from one another (the driver the first
    wire leads to, then that driver's input): the reviewer checks each wire against the photos by
    itself, so a chain does not weaken the review.

  Stop a batch of small pieces sooner when you have used about 50 images (guide, section 12); a
  group may take more (the survey and draft files carry it across a compaction), but stop adding
  units when the review would not hold them. Stop at once when a piece shows the trace
  contradicting itself (a signal that could never change, two readings that cannot both hold):
  review and merge what you have and say it in the report, so that the next pieces are not built
  on it. A **cell master** that will be placed as copies is the exception to batching: review it
  before you place the copies (a misread master is copied with its error). Never leave finished
  pieces unreviewed at the end of a session to fill a batch.
- **Notes: the current state first, and short.** `notes/blocks/PREFIX.md` has one **Status**
  section at its top (what is traced and what is not, in a few lines) and one **Not done** section
  (what is left, with coordinates, and what to take next). **Rewrite both** at the end of the run
  so that they are true now: do not add a second one, and do not append a dated paragraph to the
  old one. `tools/brief.py PREFIX` prints these two to the next tracer, and they are all it reads
  before it starts. A piece's own write-up holds what a reader needs to check it: the route with
  its corners, each junction or contact that decides a connection with its evidence (shot, zoom,
  measurement), the equations, the ambiguities. It is not the story of how the piece was found. A
  reading of an earlier run that is now known to be wrong is corrected where it stands, with a
  dated line; it is not retold in the new section.
- **When to compact or start a fresh session**: right after a merge (step 7), when everything
  is in the notes and the trace and the handoff's running file is on disk. Not in the middle of
  a piece.

## 6. Independent review: one full round, then fix checks

The review is required: it is what catches wrong connections, which cost far more later than a
review costs now. It is kept proportionate: the first round reads the whole package (or the
group or the batch of small pieces, step 5), later rounds read only what changed. At most three
rounds, and only findings that change a connection count against them (below).

Every round is **one fresh agent** (Agent tool, general-purpose, `model: "fable"`), started for
that round only, by you whether you are a session or an agent yourself (without the Agent tool: by
whoever started you, from the brief you write; "Who runs this"). Wait for its report and
change nothing in the package meanwhile. Never reuse or continue an earlier reviewer, and never pass it your reasoning or
an earlier reviewer's conclusions. Note the commit before each round (`git rev-parse HEAD`).
Each round has its own image folder, `cache/scratch/PREFIX/review-N/`: N is the next number
not yet used, neither in `cache/scratch/PREFIX/` (`ls -d cache/scratch/PREFIX/review-*`) nor in the notes'
Review section (`grep -n 'Round [0-9]' notes/blocks/PREFIX.md | tail -3`): the folders of rounds made on another
computer are not here. It counts through the whole package, not restarted for each run. Put that number in the brief.

**A group of more than about a dozen transistors gets its full review in two halves**: two fresh
agents started together, each with the round-1 brief below for one half of the group's region
(split along a rail or between two units), its own round number and image folder, and the budget
of about 40 images. Each brief lists the claims of its half and every wire that crosses the
split, which both check where it crosses. Wait for both. Together they are one full review: they
count once against the limit of three rounds, their findings are handled together, and the record ends with one
verdict line under the higher number (`Round N+1 (at <commit>): ...`), which speaks for both. A reviewer's
image budget is what limits a review, so a group is not made larger than two halves can hold.

**Round 1: full review.** Brief it with this, filled in (keep its first sentence as it is:
`tools/costs.py` knows a reviewer by it):

> You are reviewing one package of a die trace of the HD6845S against the die photos.
> Repository: `<absolute path of your worktree>`. Read `notes/tracing-guide.md` (all of
> it, especially the traps in section 4) and `notes/layers.md` first. The package is
> `PREFIX`, region `<region>`: its geometry is `trace/PREFIX.txt` `<and every other trace file the run
> changed, with what it changed there>` and its notes `notes/blocks/PREFIX.md`. Do not read the notes' "Review" section: it holds earlier
> reviewers' conclusions, and yours must be your own.
>
> What it claims (check each against the photos): `<the list: every join between named
> nets, every gate with its equation, every route with its ends, every cell copy. For a
> batch of pieces: one such list per piece, headed by the piece's name and region>`.
>
> Most likely to be wrong, so look hardest there: `<e.g. the jog at (x,y); the hop under
> the rail at x ...; junction (x,y), read at 2.5x only; contact (x,y), taken from colour.
> For a batch: per piece>`.
>
> Your job is to find errors, not to confirm. For every junction or contact that decides
> a connection, look at 4x or more in at least two shots (`metal`, `acid`, `acid1b`;
> `metal1` for outlines) and, where the eye could be wrong, measure: a colour profile
> (`tools/px.py`), a text map of both metal shots and the clean shot (`tools/textmap.py`),
> the metal test (`tools/follow.py`), large open diffusions (`tools/opendiff.py`),
> `tools/unsure.py`. Check every cell copy by overlay. Look for anything visible inside the
> region that the trace leaves out.
>
> Practical. The shell's directory resets after every command: start every command with
> `cd <absolute path of your worktree> &&`. Run tools as `tools/t.sh PREFIX tool.py ...`.
> Your images go in `cache/scratch/PREFIX/review-<N>/` and nowhere else: run
> `mkdir -p cache/scratch/PREFIX/review-<N>` first, and pass
> `--out cache/scratch/PREFIX/review-<N>/NAME.png` to every tool that makes an image (a bare
> `--out NAME.png` lands in `cache/scratch/PREFIX/` among the tracer's own images; a name
> with a folder in it is taken relative to the repository). Do not edit any file and do not
> run git commands that change anything. Do not start agents of your own. Do not use the
> web, and do not consult any other reverse-engineering of the 6845.
>
> Budget: about 40 images (about 60 for a batch of four or five pieces). Spend them on the listed suspicions and on the junctions that
> decide connections, use the text tools (`tools/px.py`, `tools/textmap.py`,
> `tools/railprof.py`, `tools/follow.py`, the extraction) before rendering, keep crops
> small, and do not re-survey what a view already showed. What you could not check, say so.
>
> Report, under 400 words: each finding with its coordinates, what the trace has, what the
> photos show, the evidence (shot, zoom, measurement, image file), and **whether it changes
> a connection** (which nets are joined, which net a transistor's gate or channel end is
> on, whether a transistor or contact exists, an equation, where a wire leaves the package)
> or is geometry only (a width, an edge, a path between the same ends, a comment). Then
> what you checked and found correct, and what you could not check. If you find nothing
> wrong, say "no findings" plainly.

**Rounds 2 and 3: fix checks.** Only if the previous round had a confirmed finding that
changes a connection. Brief a fresh agent with what changed, not with the whole package (keep
the first sentence here too):

> You are checking corrections to a die trace of the HD6845S against the die photos.
> Repository: `<worktree>`. Read sections 2-4 of `notes/tracing-guide.md` and
> `notes/layers.md`. Do not read the "Review" section of `notes/blocks/PREFIX.md`. The
> geometry changed since commit `<commit before the previous round>`:
> `git diff <commit> -- <every trace file changed since, e.g. trace/PREFIX.txt trace/eof.txt>` shows every
> changed line (leave out what came in with a merge of main: `<which, if any>`). The changes were made
> to fix these findings: `<each finding in one line, with coordinates>`.
>
> For each change: is it right in the photos (4x or more, two shots, a measurement where the
> eye could be wrong: `tools/px.py`, `tools/textmap.py`)? Did it disturb anything it touches:
> every junction within about 100 px of a changed item, and every net the extraction now
> joins or splits differently? `tools/t.sh PREFIX sameconn.py <commit>` lists every
> connection that differs between that commit and now (names on one net, each transistor's
> three nets, equations), and `.venv/bin/python tools/sameconn.py <commit>` the same with
> every trace file loaded: each difference must be one the findings intended. Do not
> re-review the rest of the package.
>
> Practical. The shell's directory resets after every command: start every command with
> `cd <worktree> &&`. Run tools as `tools/t.sh PREFIX tool.py ...`. Your images go in
> `cache/scratch/PREFIX/review-<N>/` and nowhere else: `mkdir -p` it first and pass
> `--out cache/scratch/PREFIX/review-<N>/NAME.png` (a bare `--out NAME.png` lands in the
> tracer's folder). Do not edit files or run git commands that change anything. Do not
> start agents of your own. No web, and no other reverse-engineering of the 6845.
>
> Budget: about 15 images. Report under 250 words, and for each finding say whether it
> changes a connection or is geometry only; if nothing is wrong, say "no findings".

Then, for each finding of any round:

1. Check it yourself in the photos (reviewers are wrong sometimes too). It is confirmed,
   refuted (say why, with evidence), or undecidable.
2. Fix what is confirmed and ship it. An undecidable one is marked `?` in the trace and
   goes under Ambiguities in the notes.
3. A finding that shows a *method* misleads (a trap) goes into the handoff as a proposed
   Re-read item, with the earlier blocks it may affect.

**Which findings count.** A confirmed finding **changes a connection** if fixing it changes
which nets are joined or apart, which net a transistor's gate or channel end is on, whether a
transistor or a contact exists, a recovered equation, or where a wire leaves the package (a
port's place or side). Anything else is **geometry only**: a width, a length, an edge a few
pixels off, the path of a wire between the same two ends, a comment. Geometry-only findings
are fixed and recorded, but do not use up a round and do not by themselves need a fix check,
**provided you show the connections are the same before and after your fixes**:

```
tools/t.sh PREFIX sameconn.py <commit before the fixes>
.venv/bin/python tools/sameconn.py <commit before the fixes>
```

Both must end `connections identical`; write both commands and their last lines into the
Review section. If either ends `CONNECTIONS DIFFER`, your fix changed a connection whatever
the finding looked like: treat it as one. (`tools/names.py compare` is not this test: it is
for renames, and fails as soon as any transistor's size or position moves.)

Two ways to a wrong answer here. **Make sure the edit landed** (`git diff --stat trace/PREFIX.txt`) before you
run the two commands, and not in one parallel batch with it: on an unchanged file both say `connections
identical` (2026-12-19). And **do not add a label or an `@alias`** in a geometry-only fix: `sameconn.py` compares
the names on each net, so a new name reads as `CONNECTIONS DIFFER`. If a label has to stand on the far side of
an uncertain stretch, move an existing one of that net there.

Record each round in the notes' **Review** section: round number, full review or fix check,
date, the pieces it covered, what the reviewer was told to suspect, what it checked and at
what zoom, each finding, whether it changes a connection, and its outcome. End the round's
record with one of these lines, exactly (the merge gate reads the last `Round N` line of the
section). `<commit>` is the commit the round reviewed: the branch tip you gave the reviewer
(`git rev-parse --short HEAD` when you started it); a label may come before it, as in
`Round 2 (latch C, at 88bafbc): ...` (since 2026-12-20, issue #21):

- `Round N (at <commit>): no findings.` The round reported nothing, or every finding was refuted with
  evidence. **Stop: the review is done.**
- `Round N (at <commit>): no findings that change a connection.` Confirmed findings, all geometry only, all
  fixed, both `connections identical` lines recorded in the section (the gate looks for those
  words too). **Stop: the review is done.**
- Anything else, for instance `Round N (at <commit>): two findings, fixed.` A connection changed. Go to the
  next round: a fix check of those fixes and of any geometry-only fixes made with them.

After the last round, keep the package's connections as that commit has them. The merge gate's
check 5c compares them whenever your branch changed one of its trace files (`tools/packages.py PREFIX`): geometry, comments and
renames made with `tools/rename.py` pass; any other change, a join to another package's nets
after merging main among them, needs a fix check (a short round of its own) before the merge. Check 5d
does the same for every trace file you changed, `trace/eof.txt` for instance, main's own changes apart.

Ship the notes. If round 3 still has a confirmed finding that changes a connection, the
package is not ready: stop, push the branch, leave the claim, and report to the user. Do not
merge.

## 7. Merge into main, through the gate

In your worktree:

```
git fetch origin && git merge origin/main
```

Conflicts: in `notes/signals.md` keep **both** sides' rows. A
union is right for rows that both sides added; a row one side changed or deleted must
end up as that side left it. `notes/operation.md` is main's: you do not edit it, and in a conflict take
main's (`git checkout origin/main -- notes/operation.md`). Ship the merge resolution (`git commit` to
conclude the merge is fine here). Then, after every merge of main:

```
.venv/bin/python tools/rename.py --catch-up
```

It applies the renames made on main meanwhile (a refresh, another package) to the files your branch
changed, and to nothing else; ship what it changed. Where you and main gave one net different new
names, **main's name wins**, even if yours is better. The tool says `MAIN WINS` (done for you),
`SECOND NAME` (your `@alias`: replace it by main's name yourself) or `DISAGREE` (your name is another
signal's on main: read the join again before you choose). For each of these write into the handoff
what the two names say the signal is, with your evidence: **if they mean different things, somebody has
misread the circuit**, and nothing but your line will show it. A join read again that changes a
connection needs a fix check (step 6).

```
.venv/bin/python tools/costs.py
tools/ship.sh "Cost report" costs/*.json
.venv/bin/python tools/mergecheck.py PREFIX
```

`tools/costs.py` writes `costs/<your git name>.json` from this machine's Claude Code
transcripts: token counts and API-equivalent dollars by package, model and day, no text. In a cloud
session it adds the session's part to your report on main; check first that `git config user.name`
is the person's name there, not "Claude". The
gate reads the models recorded for your package: tracing here is done with **Claude Fable 5.2**,
and the gate fails if anything else did the package's work. Fix and re-run until it prints PASS. Then:

```
git push origin HEAD:main
```

**Run the gate and the push as two separate commands, and read the gate's result between them.**
The gate takes a few minutes (give the command a long timeout) and exits non-zero on failure, but a
pipe hides that: `mergecheck.py PREFIX | tail -3 && git push origin HEAD:main` pushes even when the
gate prints FAIL, because `&&` tests `tail`. Run it unpiped, or to a file that you then read:

```
.venv/bin/python tools/mergecheck.py PREFIX > cache/scratch/PREFIX/gate.txt 2>&1
tail -1 cache/scratch/PREFIX/gate.txt; grep '^FAIL' cache/scratch/PREFIX/gate.txt
```

Push only when the last line is `PASS` and no line begins `FAIL`. If the gate was moved to the
background by a time limit, it has not passed until you have read its `PASS`. Never chain a step
that cannot be taken back (this push, `tools/claim.py done`, removing the worktree) with `&&` or `;`
after a piped command or after a step whose outcome you have not read. A failing gate is not pushed
to be fixed afterwards; if a failing commit reaches main all the same, fix it at once with a further
commit, pass the gate, push, and report it in the handoff (step 8).

If the push is rejected, main has moved: go back to the top of this step. **Never** use
`--force` or `--force-with-lease` on any push, and never push to main other than this way
or through `tools/claim.py`: a rejected push is how the repository keeps two merges from
overwriting each other.

**After the push: the next piece, or the handoff.** A merge is not the end of the run. Add what
this batch gives the coordinator to do to this run's file `cache/scratch/PREFIX/handoff-runN.md`
(step 8). Then, if you have room (a session: its context; an agent: this was not a whole group
and it has merged fewer than three batches) and the package has more, go back to step 5 for the
next piece in the same worktree, which has main merged in. Go on to step 8 when you stop.

## 8. Hand off to the coordinator: once, when you stop

**One handoff for the session (an agent: for the run), covering every batch merged since your
last one; not one for each merge** (user, 2026-12-10: twenty-four handoffs of `eof` waited for
one coordinator pass, each status line replacing the one before). The batches are on main as
they are merged, with the notes' Status and Not done current, so nobody waits for a handoff.
You stop when the package or its group is finished, when your context is getting full, when the
session ends, or when you release the claim. Never stop with merged work that has no handoff.

`cache/scratch/PREFIX/handoff-runN.md` (N: this run's number, as the notes count the package's runs; a new
file for each run) is a running file: after each merge add that batch's proposals
under the headings below; when you stop, make it one text (one Summary, one status line, each
list merged, an empty heading left out) and send it. It is a list of what the coordinator must
do, each proposal written out once and in full; it does not repeat the notes:

- **Summary**: what is traced (transistors, nets), by batch in a line or two each, the main
  findings, each marked traced or believed: at most about 150 words for one batch and 300 for
  several, pointing to the notes' sections for the rest.
- **Status line for the master list**: what the package is at now and what is left, in at most
  about 600 characters (about 150 if the package shares its row with others, as `tl1`-`tl6`
  do). It replaces the row's status; the runs' history is in your notes and in the journal,
  not in the row.
- **Re-read items**: methods that misled, and the earlier blocks affected (or "none").
- **Ambiguities**: new AMB entries in full, or changes to existing ones (or "none").
- **Corrections to other blocks' notes**: file, what it says, what is true, evidence.
- **For `notes/operation.md`**: what the page should say where your work changes what is known about
  clocks, resets, comparators or outputs: the section, the sentence as it should stand, firm, marked or
  open, and the equation (or "none"). You do not edit the page; the merge gate refuses it.
- **Two names for one net** (step 7): the net, main's name and yours, what each says the signal is, your
  evidence (or "none").
- **Edits to other blocks' trace files**: commit, what was wrong, evidence.
- **Floor plan**: the coarse blocks of `floorplan.txt` that `floorplan.d/PREFIX.txt`
  replaces.
- **Ports**: what `tools/ports.py --prefix PREFIX` lists as meeting another package's ports
  (names, layers and directions agreeing or not), or "none meet yet".
- **Not done**: as in the notes.

```
head -5 cache/scratch/PREFIX/handoff-runN.md      # this run's text? read it before you send it
tools/claim.py done PREFIX --merged $(git rev-parse HEAD) --handoff cache/scratch/PREFIX/handoff-runN.md [--continue]
```

Send it as a command of its own, after you have read the file: **you cannot withdraw a handoff.** Twice an old
run's text was sent (2026-11-19, 2026-12-24), once because the script that wrote the new one had failed. If it
happens, run `done` again with the right text, whose first line names the wrong file as one to remove unapplied.

`--merged` is your last merge. This writes the handoff to `handoffs/` on main for the coordinator, who applies it whenever they
are next on; nothing waits for that. In the same commit it either **keeps your claim**
(`--continue`) or **releases it**:

- `--continue` when you will carry on with this package soon: the next run of a loop, or a
  session later today. The package's name stays yours, so nobody starts on it from under you.
- No `--continue` when the package is finished, or you are stopping: the claim is released at
  once and anyone can take the rest from the notes' Not done list.

A kept claim with no commits for 24 hours shows as stale on the dashboard: release it
(`tools/claim.py release PREFIX --note "..."`) if you are not coming back to it.

## 9. Finish

If you released the claim, remove the worktree's links and the worktree (`rm cache .venv` inside
it, then `git worktree remove <dir>` from the main checkout); the branch stays on the remote. Do
this as a command of its own, after you have seen that the push and `tools/claim.py done` went
through: not chained behind them.
If you kept it (`--continue`), keep the worktree for the next round. This is the point to
compact the session or start a fresh one before the next piece; an agent's run ends here.
Report to the user (an agent: as its final message) in under 300 words: the package, what was
traced, the review rounds and what they changed, what is uncertain, what is left, the merge
commit, and whether the claim was kept or released.
