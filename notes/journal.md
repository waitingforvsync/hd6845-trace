

## 2026-12-20 23:28 UTC  tools/nextwork.py: whether there is work to take, for /trace6845 and a runner

At the user's request (Tom Seddon's session, Claude Opus 5.5). New tool `tools/nextwork.py`: reads main's
claims, Queue, Re-read list, handoffs and ambiguities (it fetches; `--local` reads the checkout) and prints
one line naming the first Queue row or open Re-read item that can be taken, exit status 0; `nothing free`, 3,
while claims are held or handoffs wait (either can bring work); `nothing left: ready for simulation (M5)`, 4;
or `nothing left to take, but not ready`, 4, when an open "Settle by: trace" ambiguity has no Re-read item.
`/trace6845` step 2 runs it instead of choosing from `brief.py`'s listing by hand, and when it says nothing,
makes its output the report, so the wording is fixed by the tool, not by the model. It is for a loop runner
too, to check before starting a run (notes for the runner's own session, not in this repository). `PLAN.md` M5
and `notes/workflow.md` step 1 name it. Tested on the present state (first: `cdp3` (continue); ten Queue rows
and 76 open Re-read items takeable) and on simulated states: a claim on the first row, a Re-read item named in
a claim's What, the Queue done, nothing open with and without claims, kept claims and handoffs.
