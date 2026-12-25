---
name: handoffs6845
description: Apply the handoffs waiting in handoffs/ of the HD6845S die trace - check what each tracer proposes and put it into the master list, the ambiguity register, other blocks' notes, notes/operation.md and the floor plan, rebuild out/, write the journal and push. Run by anyone with write access to the shared repository (the owner or a collaborator), or by an agent their session starts for it, on main in their own main checkout, one pass at a time, in a session that did not trace what it applies. Invoke it when the user asks for it ("apply handoffs"), when the coordinating session finds handoffs waiting at its start (CLAUDE.md), or when the session that started you tells you to run it; never inside a tracing run or a package's working tree.
---

# /handoffs6845: apply the waiting handoffs

A tracer merges its own work and leaves in `handoffs/` what it proposes for the files that are not its
own. This command takes in all that wait, as one pass. **Anyone with write access may run it** (user,
2026-12-25): for the length of the pass you act as the coordinator for the files these steps name, with
`HD_COORD=1` where a tool asks for it, and for nothing else. Do the steps in order. If a check fails and
these instructions do not say what to do, stop and report. Never push a failing state, never force-push.

## Who runs this

A person types `/handoffs6845`, or their session or an agent it starts invokes it through the Skill tool.
Any model may run it; only the check of step 5 must be Claude Fable 5.2. For an agent, "the user" in this
file is whoever started you: you cannot ask them anything, so "stop and report" means stop and make the
report your final message. **Starting an agent for it**: without `isolation: "worktree"`, with a prompt that
says to invoke `/handoffs6845` and no more, no deeper than the second layer below the main conversation
(step 5 may start one agent). Commit nothing in this checkout until it has reported.

**Not in the session that did the tracing.** A pass is also a second look at what the tracer claims, and
nobody checks their own work well. If you traced, or reviewed, a package whose handoff waits, stop and say
that a fresh session is needed. The same person's fresh session is fine.

**What stays with the owner.** You apply what the handoffs propose, and put right what follows from it. You
do not decide these; list them in the report, whoever runs the pass:

- a new or changed standing rule, and any edit of `CLAUDE.md`, `PLAN.md`, `notes/workflow.md`,
  `notes/tracing-guide.md`, the commands or the shared tools (a proposed trap for the guide included);
- dropping a task that is not done, or changing the order of the Queue;
- releasing another person's claim;
- merging a pull request from someone without write access.

If the owner has decided one of them in this session, do it as they said.

## 0. Start

Stop, having changed nothing, unless you can push to the shared repository's main, you are in the main
checkout of your clone (`git rev-parse --git-dir` prints `.git`), `git status --short` shows no modified
tracked file, `cache/metal.npy` exists, and no trace or refresh is running on this computer. Then:

```
git switch main && git pull --ff-only
tools/claim.py handoffs          # nothing waits? then say so and stop: no lock needed
tools/claim.py take handoffs     # the lock
tools/claim.py handoffs          # again: `take` has pulled main
```

If `take` says STOP, another pass or a refresh is running, perhaps another session under your own name:
change nothing, tell the user who holds it, and leave the work to them. **Release the lock when you stop,
however the pass ends**: `tools/claim.py release handoffs --note "handoffs applied"` (or what stopped it).

This pass covers the handoffs on that last list. One that arrives later waits for the next pass.

## 1. Read all of them before you apply any

Read every waiting file whole, oldest first, then for each package `tools/brief.py PREFIX` and the parts of
its notes that the handoff points to. Look for:

- **A text sent by mistake.** A tracer cannot withdraw a handoff, so an old run's text can lie here (it
  happened on 2026-11-19 and on 2026-12-24). Compare the run and the commits it speaks of with the file's
  `merged` commit, the notes' Status and `git log -- trace/PREFIX.txt`; two files of one package minutes apart
  are the usual sign. Such a file is removed **unapplied**, and the journal says so.
- **Several handoffs of one package.** The newest status line and Not done replace the older ones. Every
  handoff's corrections, ambiguities, Re-read items and edits to other blocks still count, unless a later
  one takes them back.
- **Work whose claim is still held.** Apply its handoff like the others, and leave the claim alone.

## 2. Check what they claim

Send these to files under `cache/scratch/coord/` and run them two or three at a time; they take a few minutes:

```
.venv/bin/python tools/netlist.py                    # 0 errors, 0 warnings
.venv/bin/python tools/sameconn.py $(git log -1 --format=%h -- notes/progress.tsv)
.venv/bin/python tools/unsure.py
.venv/bin/python tools/unsure.py --equations         # FIRM, INPUT? or DEPENDS
.venv/bin/python tools/closurecheck.py --waiting     # closures that wait for a Fable check: step 5
```

`sameconn.py` compares the circuit with that of the last pass. **Every difference must be explained**: by a
handoff, or by a rename the journal records. One that nothing explains is a connection somebody changed
without saying so: find the commit, and if its notes do not explain it either, make it a Re-read item and
put it first in the report.

Look at the photographs where a handoff says a connection changed: `tools/view.py` with `--trace --nofill`,
at the place it gives. Say in the journal which you looked at and which you did not.

## 3. Apply

- **Master list** (`notes/work-packages.md`): the status line **replaces** the row's status, it is not added
  to it. A row says what the package is, where it stands and what is left, in about 600 characters
  (`notes/workflow.md`, "The master list"). A finished row begins "done". Work that is finished only in part
  keeps what is left in a Queue row: what no Queue row names is picked by nobody.
- **Re-read items**: a new one gets the next number, a region and a reason. A finished one gets
  `**done DATE**`, the run, and what it found in a line. **An item that covers several blocks names the
  blocks still to do in its Block column**, and each pass takes the finished ones out: with "every block"
  there, `tools/nextwork.py` hands out the same item again and again.
- **Ambiguities** (`notes/ambiguities.md`): new entries take the next free numbers (two tracers can both
  have proposed the same one) and end with a **Settle by** line; a `trace` label names its Re-read item or
  Queue row. A closure proposed in a handoff is applied with the handoff's own evidence and nothing added.
- **Corrections to other blocks' notes**: read the sentence and the evidence, then correct it, dated, with
  the package that found it. If the evidence does not convince you, leave the notes and say so in the journal.
- **`notes/operation.md`**: the sentence as the tracer proposes it. Look up each equation in the output of
  `unsure.py --equations` and mark it firm, marked or open by that, whatever the handoff says.
- **Two names for one net**: if both names mean the same thing, main's stands. If they mean different things,
  somebody has misread the circuit: make it a Re-read item, unless the notes already settle it.
- **Floor plan**: trim the coarse blocks of `floorplan.txt` that the package's `floorplan.d` fragment replaces.

**What you add yourself is labelled as yours.** If you see work that no handoff proposes (a gap no row covers,
say), you may add a row or an item, but say there and in the journal that the pass added it and why, so that
nobody takes it for a tracer's finding. The same for a proposal you did not take up, with the reason.

**Editing with a script**: read the file into a variable first, then open it for writing, and assert that each
text you replace occurs exactly once. `open(p, 'w').write(open(p).read() + e)` empties the file before it is
read; on 2026-12-20 that cut the journal to one entry in seven pushed commits. Afterwards `git diff --numstat`
must show no large deletion that you did not mean.

## 4. Rebuild and record

```
.venv/bin/python tools/signals.py                # 0 not in the glossary
.venv/bin/python tools/signals.py --docs         # no former names left
.venv/bin/python tools/ports.py | grep ERROR     # nothing
.venv/bin/python tools/coverage.py               # "untraced and in no Queue row": only empty field, supply metal, the die marking
```

**`out/`**: rebuild it (`HD_COORD=1 .venv/bin/python tools/build.py`) only if what it is made from has changed
since it was last committed:

```
git diff --stat $(git log -1 --format=%h -- out/netlist.json) -- trace floorplan.txt floorplan.d notes/signals.md
```

If that prints nothing, leave `out/` alone: another computer writes the same circuit in another order, and
committing that is noise. If it names neither `floorplan.txt` nor a file of `floorplan.d/`, build with
`--no-floorplan`: another computer may draw the same picture in another font. If the floor plan did change, look
at `out/floorplan.jpg` round the changed blocks before you commit it.

**Journal**: append an entry `## YYYY-MM-DD HH:MM UTC  Handoffs applied: ...` (the time from
`date -u '+%Y-%m-%d %H:%M'`) with who ran the pass, which handoffs, what they found, what changed in the lists,
what you added or did not take up, what you checked and what you did not, and the figures (nets, transistors,
errors, warnings, equations firm, INPUT? and DEPENDS). Then `.venv/bin/python tools/progress.py --append`: the
last thing before the commit, since it counts the lists as you leave them.

## 5. Closures

Closing an ambiguity is a decision that no later check questions, so follow `notes/workflow.md`, "Closing an
ambiguity", which also has the brief:

- **proposed in a handoff**: closed in step 3;
- **concluded by you**, or listed by `closurecheck.py --waiting`: draft all of them, then have **one**
  read-only agent, `model: "fable"`, check them together, and commit only what it upholds. Without Fable quota
  the entry stays open with the line `**Proposed resolved: DATE, awaiting Fable check.**`

Each closure needs its `Closure-OK:` line in the commit message, or `tools/ship.sh` refuses the commit.

## 6. Push

Remove the handoffs you dealt with (`git rm`, by name: never the whole folder, another may have arrived), and
ship everything as one commit, naming every file, the removed ones too:

```
HD_COORD=1 tools/ship.sh "Handoffs applied: <packages>; <items done, new items>" FILE [FILE ...]
tools/claim.py release handoffs --note "handoffs applied"
```

If the push is rejected, main has moved: pull, look at what came in, run the checks of steps 2 and 4 again if a
trace file changed, and push again. If a file is refused as cut, find out what was lost before anything else.

Then report to the user (an agent: as its final message) in under 300 words: which handoffs, what changed in the
circuit, what was done and what is new in the lists, what you added yourself, what you did not check, and **what
waits for the owner**, with your recommendation for each.
