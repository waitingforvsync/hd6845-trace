# How work is shared

For everyone who traces: the coordinating session, agents it starts, and remote
collaborators and their agents. Read this before taking any work, then
`notes/tracing-guide.md` before tracing anything.

**`/trace6845`** (a Claude Code command in this repository, `.claude/skills/trace6845/`)
runs all of the steps below for one package: pull, choose, claim, trace, review in
a full review then fix checks until a round finds nothing that changes a connection (at most
three rounds), merge through the gate, hand off. Collaborators with
write access use it; the steps below are what it does, and what a human tracer does by
hand. A person types it, or an agent started for one run invokes it through the Skill tool
(since 2026-12-01; before that an agent was told to follow the file). Its section "Who runs
this" says how to start such an agent: on Fable 5.2 (`model: "fable"`: an agent keeps the model
it was started with, the command's `model:` line applies only when it is typed), in the main
checkout, one run at a time.

## Roles

- **The coordinator** (the repository owner's session) keeps the master list of tracing
  tasks, `notes/work-packages.md`, and the shared records: `notes/ambiguities.md`,
  `notes/journal.md`, `floorplan.txt`, `PLAN.md`, `CLAUDE.md`, the shared tools and
  `out/`. It merges finished work into main and does the follow-up there.
- **A tracer** (anyone else, human or agent) takes one package at a time from the master
  list, claims it, traces it on a branch, has it reviewed, and opens a pull request.

The coordinator also traces, and follows the same steps: it claims its own packages too,
so that nobody else starts on them.

## The steps

### 1. Pick a package

From the **Queue** of `notes/work-packages.md` (higher rows first), or a `partial` package
in the wave tables whose notes list what is left, or an item of the Re-read list. Run
`tools/claim.py list` first: a package that is claimed is taken. `tools/nextwork.py` prints
the first row or item that can be taken now, by `/trace6845`'s rules (exit status 0), or that
nothing can (3: claims or handoffs may still bring work; 4: nothing left). It passes over a
package whose handoff the coordinator has not applied yet, since its row is then out of date
(2026-12-22). If what you want to do is not on the list, ask the coordinator to add it rather than inventing a region.

The master list and the block notes are too long to read through (2026-11-30).
`.venv/bin/python tools/brief.py` prints the claims, the handoffs waiting and the Queue, one
line per row; `tools/brief.py PREFIX` prints a package's rows of the master list, the current
Status and Not done of its notes, and how to list its ports. `tools/openports.py` lists the
open ends: the ports whose wire stops with nothing of another package drawn beyond, which are
the follow tasks that join the blocks up.

### 2. Claim it: at once, before any tracing

```
tools/claim.py take PREFIX --region "x0-x1 x y0-y1" --what "one line: what you will do"
```

Run it in the main checkout, on branch main: it first pulls (fast-forward only) and stops
if it cannot, so that you claim against the current list. It then pushes
`claims/PREFIX.md` to main as a commit of its own, within seconds, so every
other collaborator sees the claim on their next fetch. It refuses a prefix that is taken
and a region that overlaps an active claim (see its `--help` for `--overlap-ok`, for
wiring that must cross someone else's region). It needs write access to the repository:
ask the owner.

- PREFIX is the package's prefix from the list (`ral`, `tc2`, ...). Continuing a
  `partial` package uses its existing prefix and files.
- One claim per person (or agent) at a time. Finish, or release, before taking another.
- A piece that leads outside the claimed region (a wire turns, its driver lies elsewhere):
  `tools/claim.py extend PREFIX --region "..." [--what "..."]` adds the region to your claim
  in one commit, with the same overlap check. Do not release and take again for that.
- `handoffs` and `rename` in the list of claims are locks (handoffs being applied, a refresh running), not
  packages. They do not stop you from tracing.
- **On one computer, do not run a trace, a handoff pass and a refresh at the same time** (user,
  2026-12-24): they share the main checkout. No tool stops you (the locks keep handoff passes and
  refreshes apart, not a trace). On different computers a trace can go on beside either.
- If you stop without finishing, push what you have (steps 4-5), make the block notes say
  where to resume, and run `tools/claim.py release PREFIX --note "why"`.

### 3. Work on your own branch, in your own working tree

```
tools/newwork.sh PREFIX
```

makes a worktree beside the repository on a new branch `PREFIX` from main, links `cache/`
and `.venv/` into it, and pushes the branch. Work there. Never let two agents share one
working tree. A remote collaborator with a separate clone needs `cache/` built once
(`tools/prepare.py`, then `tools/align.py`) (they write only under `cache/`: `align.py` keeps its fit in
`cache/align.json`; the tracked `trace/align.json` is the coordinator's record, changed only
with `--record`, and the merge gate refuses a branch that changes it) and the Python packages listed in `CLAUDE.md`.
On Windows (Git for Windows; `regs` and `eof`, 2026-11-21): turn on Developer Mode and set
`MSYS=winsymlinks:nativestrict` before `tools/newwork.sh`, or `ln -s` silently copies `cache/` (7 GB) and
`.venv` and the gate dies at `os.symlink`; `tools/ship.sh` needs `flock`, which Git for Windows lacks (one
shipper per clone: a no-op `flock` on PATH works); a script that edits notes under `core.autocrlf` must not
leave a lone carriage return (git then takes the file for binary).

What you may change on your branch:

- your own files: `trace/PREFIX.txt` and `trace/PREFIX_something.txt` (with the underscore; four older files
  are named otherwise: `tools/packages.py PREFIX` lists a package's trace files, and is the one place that says
  which package owns a file), `notes/blocks/PREFIX.md`, `floorplan.d/PREFIX.txt`,
  `ports.d/PREFIX.txt` (your ports, one per line: tracing guide, section 8),
  `tools/PREFIX_*.py`, `cache/scratch/PREFIX/`;
- `notes/signals.md`: rows for your new names, and renames made with `tools/rename.py`;
- another block's trace file only to fix a clear error that blocks your work, as a commit
  of its own whose message says what was wrong and how you know. Notes of other blocks
  that your work contradicts: do not edit them; list the corrections (step 7).

`notes/operation.md` is not yours to edit (user, 2026-12-24): when your block changes what is known
about clocks, resets, comparators or outputs, write what the page should say into the handoff, each
statement marked firm, marked or open as that page does. The handoff pass or a refresh puts it in.

Not on your branch: the coordinator's files listed under Roles, `out/` (never commit it;
it is rebuilt at merge) and `claims/` (only `tools/claim.py` writes there).

### 4. Trace, and ship every finished piece

Follow `notes/tracing-guide.md`: survey (written to `cache/scratch/PREFIX/` before anything
is drawn), trace a piece, overlay, extract, write it down, ship:

```
tools/ship.sh "Subject: what was traced" trace/PREFIX.txt notes/blocks/PREFIX.md floorplan.d/PREFIX.txt ports.d/PREFIX.txt
```

`ship.sh` commits exactly the named files and pushes your branch, so your progress is
visible to everyone. Timestamps in your notes: `date '+%Y-%m-%d %H:%M %z'` (local time,
with the offset, so that collaborators in other zones line up). Never guess a date.

`ship.sh` also refuses a file that lost content by accident (`tools/shrinkcheck.py`, since
2026-12-21): `notes/journal.md` or `notes/progress.tsv` shorter, an AMB entry, Re-read item or
trap gone, three or more Former names rows or master-list rows gone, any other document cut by
more than 150 lines, or by half when it has 200 lines or more. It commits a deletion (a file you
name that is gone from disk) only where one is expected: your own helper `tools/PREFIX_*` on your
branch, and a handoff the coordinator has applied. A cut or deletion you mean, and that your notes
explain, gets a line in the commit message, one per file, so the reason stays in `git log`:

```
Shrink-OK: notes/blocks/PREFIX.md: the survey's tables moved into section 3 (run 4)
```

The merge gate's check 2c reads the same lines from your branch's commits. A refusal you cannot
explain is not to be overridden: stop and report it (a tool's bug, or a mistake in your edit).

### 5. Keep your branch current

Merge main into your branch when main has moved and before opening the pull request
(`git fetch origin && git merge origin/main`), then run the checks of step 7 again.
Do not stack your branch on someone else's unmerged branch. If you need their work,
wait for it to be merged, or ask the coordinator to merge it first.

### 6. Independent review: required before the pull request

When the package is traced and its notes are written, someone who did not trace it
checks it against the photos. The first round is a full review; later rounds are fix checks,
which look only at what changed since the previous round and at what it touches, so that the
review stays affordable (a full round costs about as much as a tracing run). At most three
rounds: a package that still has confirmed findings that change a connection after the third
is not ready to merge. For an agent, each round is one fresh agent started for the
purpose (the one exception to "do not start sub-agents" in the tracing guide). It is what
caught the two worst errors of the first contributor round, both of them a bundle that
steps one track where it had been drawn straight.

**Small pieces are reviewed together.** A full review has a large fixed cost (the reviewer
reads the guide and calibrates its eye on the colours before it looks at anything): one
reviewer used about 250,000 tokens on a three-transistor NOR. Measured on 2026-11-30 over ten
rounds of one small piece each (a wire, or a few transistors): a round cost about 27 dollars
at API prices whatever the size of the piece, 53% of it the review, 37% the tracing, the rest
reading in and the merge. So work is taken **by region, in pieces as large as a review can
hold** (user, 2026-12-10, after `eof`: 131 runs of one wire or one unit each, 54 transistors in
its last 24 runs, every run starting cold in a new place):

- **a gate group** is the normal piece in random logic: every unit between two rails, or one
  column of a block, with the wires between its units, surveyed once (`tools/undrawn.py`,
  `tools/railprof.py`) and drawn whole before the review: up to about 30 transistors. A wire that
  leaves the group ends as a port; its far end belongs to the group it reaches. A group of more
  than about a dozen transistors has its full review in two halves: two reviewers at once, each
  on one half of the region with its own image budget, counted as one round.

Pieces smaller than a group are a batch with one full review:

- **small cells of the same build** (the same kind of gate in one column or row, read by the
  same method): at most three pieces and about a dozen transistors in one review;
- **wiring pieces and re-reads** (a wire followed to its driver or its loads, an open end
  closed, uncertain items re-read at their own places): up to five pieces in one review, of
  one build or not, and they may follow from one another, because the reviewer checks each
  wire against the photos by itself.

Each piece is still shipped to the branch as it is finished; only the review and the merge
wait. The one brief lists every piece: its region, its claims, and its own suspicions. A cell
master that will be placed as copies is reviewed before the copies are placed. Stop a batch at once when a piece shows the
trace contradicting itself, and review and merge what there is. Do not hold finished pieces
back at the end of a session to fill a batch.

Brief the reviewer with:

- the region, `trace/PREFIX.txt`, `notes/blocks/PREFIX.md`, `notes/tracing-guide.md` and
  `notes/layers.md`;
- the list of what the package claims: each join, each gate's equation, each route (for a
  batch, piece by piece);
- **what is most likely to be wrong**, to steer its effort: a bridged or swapped track at
  a jog or staircase, a hop drawn straight, a junction judged at low zoom, a contact
  taken from colour alone, a cell copy that differs from its master;
- the instruction to look for errors, not to confirm: read each junction that decides a
  connection at 4x or more in two shots, measure where the eye could be wrong (profiles with
  `tools/px.py`, text maps with `tools/textmap.py`, the metal test, `tools/unsure.py`), and
  report what it could not check, and for each finding whether it changes a connection;
- the practical lines, which every tracer otherwise adds by hand: the shell's directory
  resets after every command, so each command starts with `cd <worktree> &&`; images go in
  this round's own folder, `cache/scratch/PREFIX/review-N/` with N the next number not yet
  used there or in the notes' Review section, by passing `--out cache/scratch/PREFIX/review-N/NAME.png` (a bare `--out NAME.png`
  lands in `cache/scratch/PREFIX/` among the tracer's images; a name with a folder in it is
  taken relative to the working tree); not to read the notes' Review section (earlier
  reviewers' conclusions); not to start agents of its own; no web, and no other
  reverse-engineering of the 6845.

The reviewer does not edit the trace. It reports findings with coordinates. The tracer
checks each, fixes what is confirmed, ships the fixes, and adds a **Review** section to the
block notes: date, reviewer, what was checked and at what zoom, what was found and changed,
what was not checked. A finding that a method used on earlier blocks can mislead goes into
the pull request (step 7) as a proposed Re-read item; that is how the list stays honest.

**Only findings that change a connection count against the three rounds.** A package was
once kept out of main by a third round whose findings were a rail's width, a diffusion's
width and a direction in a comment. The rule since 2026-11-17:

- A finding **changes a connection** if fixing it changes which nets are joined or apart,
  which net any transistor's gate or channel end is on, whether a transistor or a contact
  exists, any recovered equation, or where a wire leaves the package (a port's place or
  side). Everything else is **geometry only**: a width, a length, an edge a few pixels off,
  the path of a wire between the same two ends, a comment.
- A geometry-only finding is fixed and recorded like any other. It does not use up a round
  and does not by itself call for a further fix check, **provided the tracer shows that the
  extraction's connections are the same before and after the fix**:

  ```
  tools/t.sh PREFIX sameconn.py <commit before the fixes>     # the package alone
  .venv/bin/python tools/sameconn.py <commit before the fixes>   # every trace file
  ```

  Both must end `connections identical` (first see that the edit landed, and add no label in such a fix: a
  new name counts as a difference; `tools/sameconn.py` compares the nets' names, every
  transistor's three nets and the equations, and ignores sizes and positions; its docstring
  says what it cannot see). Record both commands and their last lines in the Review section.
  If either says `CONNECTIONS DIFFER`, the fix changed a connection: it is treated as one,
  and goes to a fix check.
- A round is written into the Review section with one of these last lines, which the merge
  gate reads. Each names the commit the round reviewed, the branch tip the reviewer was given
  (`git rev-parse --short HEAD` when you start it), as `(at <commit>)` after the round number
  (since 2026-12-20, issue #21; a label may come first: `Round 2 (latch C, at 88bafbc): ...`):
  - `Round N (at <commit>): no findings.`: nothing confirmed (nothing found, or every finding refuted
    with evidence);
  - `Round N (at <commit>): no findings that change a connection.`: confirmed findings, all geometry only,
    all fixed, with the `connections identical` proof recorded. This closes the review like a
    clean round;
  - anything else (say `Round N (at <commit>): two findings, fixed.`): a connection changed. The next round
    is a fix check of those fixes, and of the geometry-only fixes made with them.
- **After the last round, the package's connections must stay as that commit has them.** The
  merge gate (check 5c) compares them (`tools/sameconn.py` with `TRACE=` all the package's trace files) whenever the
  branch changed one of them. Geometry and comments may change; a rename made with
  `tools/rename.py` (it records the old name under "Former names") passes. Anything else, a
  join to another package's nets made after merging main among them, needs a fix check first.
  Check 5d asks the same of **every trace file you changed**, another package's included (`trace/eof.txt`, say): it
  merges the reviewed commit with main and compares the full extraction with your branch's, so what main brought does
  not count against you. If main and your branch changed the same lines and git reports a conflict in `trace/`, the
  merged result needs a fix check, and its verdict names the commit after the merge.
- The limit stays: if round 3 has a confirmed finding that changes a connection, the package
  is not merged.

### 7. Merge into main through the gate (or open a pull request)

First write and commit your cost report: `python3 tools/costs.py`, then
`tools/ship.sh "Cost report" costs/*.json`. It reads this machine's Claude Code transcripts and
records only numbers (tokens and API-equivalent dollars by package, model and day). Claude Code
deletes transcripts after 30 days unless `cleanupPeriodDays` in `~/.claude/settings.json` is
longer; what an earlier report counted and the transcripts no longer hold stays in the report, in
its `kept` block (since 2026-12-24), so merge main first: the report in `costs/` is what it is kept from. The
dashboard adds the reports up, and the gate reads the models: **tracing here is done with
Claude Fable 5.2**, the project's default model (`.claude/settings.json`), and the gate fails a
package that anything else worked on.

With write access, the package goes into main directly, but only through the gate:

```
git fetch origin && git merge origin/main      # resolve: keep both sides' rows in signals.md
.venv/bin/python tools/rename.py --catch-up    # main's renames, in the files your branch changed; ship what it did
.venv/bin/python tools/mergecheck.py PREFIX    # on its own, not piped; until its last line is PASS
git push origin HEAD:main                      # a separate command, after you have read PASS
                                               # rejected? main moved: merge again, gate again
```

**When main has renamed a net that you use** (a refresh, or another package), `--catch-up` brings your
files level: it takes the renames from "Former names" in `notes/signals.md`. A net that you *and* main
have given different new names keeps one of them, by this rule (user, 2026-12-24):

- **Main's name wins**: others may already use it. The tool replaces yours where you renamed the net,
  and names your `@alias` as a `SECOND NAME` where you added a label; replace that one yourself. If the
  extraction says "carries several names" for a label with no alias, do the same.
- If you think yours is better, use main's all the same and propose yours in the handoff.
- **If the two names mean different things, somebody has misread the circuit.** Taking main's name clears
  the gate and hides that, and no tool notices it. So say in the handoff, for every such net, what each
  name says the signal is and what your evidence is. `DISAGREE` (your name is another signal's on main)
  is this case for certain: read the join again before you choose.

**The gate's result decides the push; the command line must not be able to decide otherwise.**
`tools/mergecheck.py` exits non-zero when it fails, but a pipe throws that away: in
`mergecheck.py PREFIX | tail -3 && git push origin HEAD:main` the `&&` tests `tail`, which always
succeeds, so the push goes out with the gate printing FAIL. That happened on 2026-11-20: a commit
with an extraction warning reached main and was there until the next commit fixed it. So:

- Run the gate as a command of its own, unpiped, or with its output sent to a file and then read
  (`.venv/bin/python tools/mergecheck.py PREFIX > gate.txt 2>&1; tail -1 gate.txt; grep -c '^FAIL' gate.txt`).
  It takes a few minutes: give it a long timeout. A gate that outlives the shell's time limit and
  finishes in the background has not passed until you have read its `PASS`.
- Push in a separate command, and only after the last line read `PASS` and no line began `FAIL`.
- The same holds for every step that cannot be taken back: the push to main, `tools/claim.py done`,
  removing the worktree. Never chain one of them with `&&` or `;` after a piped command, or after
  any step whose outcome you have not read (a rejected push followed in the same line by
  `git worktree remove` removed a working tree, also on 2026-11-20).
- A failing gate is never pushed "to be tidied afterwards". If a failing commit does reach main,
  fix it at once with a further commit (no rewrite, no force), pass the gate, push, and say what
  happened in the handoff.

`tools/mergecheck.py` checks that the branch contains main, that no file lost content against main
(check 2c, the same rules; and a warning for lines of `operation.md` and `signals.md` that a merge
dropped: restore them, or say in the handoff why they go), that only your own files
(`ports.d/PREFIX.txt` among them), the glossary and (named) fixes to other blocks' traces changed, that `operation.md` is main's (check 2d), that
the full extraction has 0 errors and 0 warnings, that every name is in the glossary and
no former name is left, that `ports.d/PREFIX.txt` parses if there is one, that the last
"Round N (at <commit>):" line of the notes' Review section is a clean one ("... no findings.", or
"... no findings that change a connection." with the words "connections identical" in
the section: step 6), that the package's connections are still those of that commit (check
5c: a failure since 2027-01-01, a warning before; issue #21), that no other trace file changed a connection since then
but by main (check 5d), and lists the nets newly joined only through `?` items, each of which must
be written up in your notes. Then hand off:

```
tools/claim.py done PREFIX --merged <commit> --handoff FILE [--continue]
```

FILE holds what you propose for the coordinator's files (the headings are those of the
pull request template below). It goes to `handoffs/` on main, and the coordinator applies it
when next on; nothing waits for that. In the same commit your claim is either kept
(`--continue`: you carry on with this package soon, e.g. the next round of a loop) or released
(the package is finished, or you are stopping; the rest is free to take from the notes' Not
done list). A package is often done in several merges this way.

**One handoff for a session (or an agent's run), not one for each merge** (user, 2026-12-10:
twenty-four handoffs of `eof` waited for one coordinator pass, each status line replacing the
one before). Each batch is merged through the gate and pushed as it passes its review; the
tracer keeps what it has for the coordinator in a running file and runs `tools/claim.py done`
once, when it stops: the package or its group finished, its context filling, the session over,
or the claim released. An agent's run is one group or up to three batches. Right after a merge
is the point to compact a long session or start a fresh one: everything is in the notes and
the trace, and nothing is half-drawn.

Without write access, or for work that needs discussion first, open a pull request
instead. Run, on your branch, after merging main:

```
.venv/bin/python tools/netlist.py | head -1        # full extraction, no TRACE: 0 errors, 0 warnings
.venv/bin/python tools/signals.py                  # 0 names outside the glossary
.venv/bin/python tools/signals.py --docs           # no former names left
.venv/bin/python tools/unsure.py > /tmp/u_branch.txt   # compare with the same on main
.venv/bin/python tools/ports.py --prefix PREFIX    # your ports parse; look at each meeting it lists
```

Then `gh pr create` against main. The template (`.github/pull_request_template.md`) asks
for: what is traced, the check results, the ports, the review, and what you propose for the
coordinator's files (status line for the master list, Re-read items, ambiguities,
corrections to other blocks' notes, what `notes/operation.md` should say). Write those proposals out in full; the coordinator
applies them. One package per pull request.

### 8. The coordinator's follow-up

**`/handoffs6845`** (`.claude/skills/handoffs6845/`) applies the waiting handoffs, and its file is the
instruction for it, step by step. Anyone with write access may run it (user, 2026-12-25), in a session that
did not trace what it applies. One pass at a time: it holds the lock `handoffs` on main, as a refresh holds
`rename`, and each refuses to start while the other is held. In short: it reads every handoff, checks the
circuit against that of the last pass, applies the proposals to the master list, the ambiguity register, other
blocks' notes, `notes/operation.md` and `floorplan.txt`, rebuilds `out/` if it has to, writes the journal and a line
of `notes/progress.tsv` (open ends, undriven nets, uncertain items, equations not yet firm, open re-reads),
removes the handoff files and pushes. Claims are not touched: they belong to whoever is working. Standing
rules, the order of the Queue, tasks to be dropped and pull requests stay the owner's; the pass lists them.

**Closing an ambiguity** (user, 2026-12-23). Nobody suspects a resolved entry of
`notes/ambiguities.md` when a simulation check fails, so who decided it matters:

- **Proposed in a tracer's handoff**: apply it, with the handoff's own evidence and nothing added.
- **Concluded by the coordinator** (a later trace also settles an older entry, for instance):
  finish the pass first, with the closure drafted and its evidence cited. Then start **one**
  read-only agent with `model: "fable"` for all the drafted closures together, with the brief
  below, and commit what it upholds, corrected as it says. What it does not uphold stays open,
  with a dated line saying what is missing and its **Settle by** label confirmed or changed; a
  `trace` label needs its Re-read item in the same commit.
- **No Fable quota for the check**: the entry stays open, keeps its label, and gets a line
  `**Proposed resolved: YYYY-MM-DD, awaiting Fable check.**` followed by the evidence. Every
  handoff pass and every `/refresh6845` begins with `tools/closurecheck.py --waiting` and takes
  up what it lists; `tools/nextwork.py` does not say "ready for simulation" while one waits.

The commit names who decided, one line for each entry, or `tools/ship.sh` refuses it:

```
Closure-OK: AMB-053: handoff rdp2-20261223-014159-8e5a58d.md
Closure-OK: AMB-053: Fable check, 2026-12-23
Closure-OK: AMB-053: user, 2026-12-23
```

The brief:

> Audit of proposed closures in the HD6845S reverse-engineering project at `<absolute path>`.
> You should be Claude Fable 5.2 ("You are powered by" in your instructions); if not, stop and say
> so. Read-only: change nothing but scratch files under `cache/scratch/closures/`, run no git
> command that changes anything, start no agents, use no web and no other 6845 reverse-engineering.
> Run tools as `.venv/bin/python tools/X.py`, not through `tools/t.sh`.
> Entries of `notes/ambiguities.md`: `<AMB-NNN: the drafted closing text, with its citations>`.
> For each: (1) what did the entry ask? (2) does each cited source exist, and does it say what is
> claimed (open it: a review that covered one copy does not cover fourteen)? (3) does it still hold
> on today's main (`tools/unsure.py --equations`: FIRM, INPUT? or DEPENDS)? (4) does it answer the
> question asked, or only make one reading likelier? (5) is any reading that would change a
> connection left over and recorded nowhere open? Go to the photos only where the answer turns on a
> reading without documented evidence (about 5 images an entry).
> Report, under 100 words an entry: upheld, upheld with a correction (give it), or not upheld (what
> is missing, and which **Settle by** label fits: trace, simulate, harmless, new evidence).

## The master list

`notes/work-packages.md` is the list of all tracing work: the queue, the status of every
package, the Re-read list and the open joins. Only the coordinator edits it, which includes whoever runs
`/handoffs6845` (and a `/refresh6845` run, its `rename` row). The aim is
that its regions cover the whole die, because every transistor must be traced (`PLAN.md`,
M7); an area of the die that no package covers is a gap in the list, and should be
reported to the coordinator, not traced on the side.

A row is a row, not a record (2026-11-30): it says what the package is, where it stands and
what is left, in at most about 600 characters, and the block notes and the journal hold the
rest. Rows had grown by appending at every handoff (the `eof` row to 49,000 characters), and
every tracer's start paid for reading them. A handoff's status line replaces the row's status;
a row longer than this is cut down to it when it is next touched, its history moved to the
journal if it is not there already.

This holds for every table row of the file, not only the Queue's: the rows of the waves and
of the contributor packages, the `rename` row (what the last refresh renamed, what is left and
why; the earlier refreshes are the journal's rename records) and the Re-read list (the task,
its region and its reason; when done, `**done DATE**`, by which run, and what it found in a
line). A row that covers several packages (`tl1`-`tl6`) may take about 150 characters for
each package where that comes to more than 600, and a package's status line for such a row is
that long.

Active claims are not in that file but in `claims/` on main: `tools/claim.py list`, or the
dashboard at https://waitingforvsync.github.io/hd6845-trace/dashboard/ (claims, the master list on the
die, who did each package, progress), which is rebuilt on every push.

## Concurrency

Everything that changes main is a plain (never forced) push, which the server accepts
only if it is a fast-forward of main as it is at that moment: a push built on an older
main is rejected. Every tool and step that pushes to main reacts to a rejection by
fetching again and repeating its checks: `tools/claim.py` (take, release, done) rebuilds
its commit on the new main and re-checks the prefix and the regions; the merge step merges
main again and re-runs `tools/mergecheck.py`. So two claims of one prefix (or two
overlapping regions) cannot both succeed, and no merge reaches main without passing the
gate against exactly the main it lands on. **Never force-push**: it is the one thing that
defeats this, and GitHub's branch protection on main now refuses it (and deletion of main) for
everyone, administrators included; pull requests and status checks are deliberately not
required, because claims and merges push to main directly. `tools/newwork.sh` starts work only on a claim that is yours.

## Why it is done this way

- `tools/claim.py take` pulls main into your checkout first and refuses a prefix the
  master list does not name: you choose from the current list, never a stale one.
- Claims on main, pushed at once: collaborators in different places see who is where
  before they start, and two claims on one prefix cannot both succeed.
- One branch and one working tree per package: nobody's unfinished files break anyone
  else's extraction, and a pull request contains one package.
- The coordinator's files are edited in one place: in the first contributor round almost
  every merge conflict was in `work-packages.md`.
- Independent review: the error rate of tracing from photographs is the main risk of the
  project (`PLAN.md`, section 6), and a second reader from the photos is the cheapest
  check there is.
