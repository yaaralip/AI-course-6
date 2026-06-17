# Lessons Learned — noamayar promo (EX06, Vibe Coding)

Concrete, honest takeaways from building a ~60s promo video the vibe-coding
way: write the intent first, then let the agent realize it in code.

## 1. Intent-first actually paid off

Writing `screenplay/scenes.json` (and the Fountain screenplay) **before any
code** meant every module — audio, frames, render — had a fixed contract to
build against. There was no "what should this scene say" churn mid-build,
because the screenplay had already answered it.

## 2. One JSON source of truth kept two renderers in sync

The Remotion/React project and the pure-Python pipeline both read the same
`scenes.json`. Because nothing duplicated the spec, the spec-faithful path and
the actually-rendered path never drifted. Centralizing constants in
`src/config.py` reinforced this.

## 3. The render smoke test caught two real bugs

Running an end-to-end render early (step 04) surfaced two genuine defects:
- **Import-time config-path binding** — a path was resolved at import time, so
  it ignored later config; fixed by resolving lazily.
- **Short-clip audio buffer overrun** — a short scene's audio buffer was
  written past its length; fixed by clamping/padding to the clip length.

Neither would have shown up from reading the code alone.

## 4. Experiments caught things review missed

- **EXP-01 (scene timing)** flagged **2 scenes whose narration ran longer than
  their duration**. Fixed by trimming the narration lines and widening those
  durations until every scene fit.
- **EXP-02 (injection detection)** caught a **missed remote-exec pattern** — a
  malicious brief slipped past one rule. Re-classifying it raised recall to
  **1.00** (precision stayed 1.00). The guard was only trustworthy after the
  experiment, not before.
- **EXP-03 (WCAG legibility)** confirmed on-screen text passed contrast checks
  — cheap insurance that the blue-corporate palette stayed readable.

## 5. Offline SAPI voices are English-only — documented, not hidden

Narration uses the offline SAPI5 Microsoft Zira voice, which is **English
only**, even though noamayar spans EN/FR/HE. This is a real constraint of
running fully offline. We documented it rather than pretending the pipeline is
multilingual.

## 6. Local rendering broke a recurring team habit

Our recurring failure mode was **leaving the "live run" un-run** — shipping
code that was never actually executed end-to-end. Rendering locally in pure
Python (imageio-ffmpeg + numpy + Pillow), at $0 and with proof artifacts
(frames, contact sheet, waveform, `render_report.json`), forced us to run it
for real every time. The committed `output/noamayar_promo.mp4` (4.35 MB,
63.3s) is the receipt.

## 7. Cost honesty

The expensive part was **content generation on Claude Opus 4.8 (~$4.78)**; the
render itself was **$0** because it's fully local. Keeping a real cost table in
`src/cost.py` made that split explicit instead of guessed.
