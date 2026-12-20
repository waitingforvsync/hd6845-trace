

## 2026-12-20 22:56 UTC  Rules: wrong Settle by labels; failed simulation checks reopen tracing

Agreed with the user. (1) When an ambiguity's **Settle by** label turns out wrong: whoever finds it changes
the label with a dated reason and a journal line (a tracer through their handoff). A **simulate** entry a BBC
Micro program cannot test becomes **harmless** if the simulated readings differ at no pin, **new evidence** if
they differ only under conditions a BBC Micro cannot produce, and a Re-read item if neither reading matches
the real chip (`notes/ambiguities.md`, header). (2) A failed simulation check that no open ambiguity's switch
explains puts the failing signal's region on the Re-read list, re-traced by `/trace6845`; the list is still
worked off before M5 starts, but M5 adds to it (`PLAN.md` M5; `CLAUDE.md`, Re-read rule;
`notes/work-packages.md`, Re-read list intro).
