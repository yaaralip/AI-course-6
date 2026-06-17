# 05 — Security, Cost & Tests

## Goal

Make the pipeline defensible and measured: guard the brief against prompt
injection, account honestly for token/dollar cost, and back the whole thing
with tests and reproducible experiments.

## Prompts the manager gave the agent

```
Build src/security.py, a prompt-injection guard for any brief/text that feeds
the content-generation step. Implement a rule set (about 8 rules) covering the
usual attacks — instruction override, role/system impersonation, exfiltration,
remote-exec patterns, etc. Expose scan_brief() to classify input and a fence()
helper to safely wrap untrusted text. Aim for high precision and recall.
```

```
Add src/cost.py: a token/cost table that reports what the project actually
costs. Content generation runs on Claude Opus 4.8 (~$4.78 for our run); the
render itself is $0 because it's fully local. Make the numbers reproducible
from the table, not hand-typed.
```

```
Write a pytest suite (target ~85%+ coverage) and three documented experiments:
EXP-01 scene-timing — confirm every scene's narration fits its duration;
EXP-02 injection detection — measure precision/recall of the security guard;
EXP-03 WCAG legibility — check on-screen text contrast/legibility. Record
results so they can be re-run.
```

## What the agent produced / notes

`src/security.py` implements the injection guard (8 rules, `scan_brief` /
`fence`). `src/cost.py` holds the token/cost table — content generation via
**Claude Opus 4.8 ≈ $4.78**, render **$0**. The suite is **34 pytest tests at
87% coverage**, plus three experiments: **EXP-01** scene-timing (all fit, after
fixing 2 over-long scenes), **EXP-02** injection detection (**precision 1.00 /
recall 1.00**, after re-classifying a missed remote-exec pattern), and
**EXP-03** WCAG legibility (all-pass). Details and the bugs these caught are in
`LESSONS_LEARNED.md`.
