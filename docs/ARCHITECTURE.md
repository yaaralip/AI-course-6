# ARCHITECTURE — EX06 noamayar Promo Video

**Group:** noamayar — Yaara Lipshitz, Noa Steinberg
**Assignment:** EX06 (Lecture 9, ch.7) — Vibe Coding multimedia

This document describes how the pipeline is built around a single source of
truth and how it realizes the five execution stages of Lecture 9.

---

## 1. Data-Flow Overview

`screenplay/scenes.json` is the **hub**. It feeds two independent renderers —
the Remotion/React project (spec-faithful path for a Node machine) and the
pure-Python pipeline (the path we could actually run and prove offline at $0).
Both consume the same spec, so the two paths cannot drift apart.

```
                      +-----------------------------+
                      |  screenplay/scenes.json     |
                      |  (7 scenes, 30 fps, 1280x720)|
   noamayar.fountain  |        SINGLE SOURCE        |  music/music_spec.json
   (screenplay) ----> |          OF TRUTH           | <---- music/lyrics.md
                      +--------------+--------------+
                                     |
                  +------------------+------------------+
                  |                                     |
                  v                                     v
        +-------------------+               +-------------------------+
        | remotion/         |               |  src/ Python pipeline   |
        | Remotion + React  |               |  (numpy + Pillow +      |
        | (Node machine)    |               |   imageio-ffmpeg + SAPI)|
        +-------------------+               +-----------+-------------+
                  |                                     |
                  | (spec-faithful,                     | scene_model -> audio
                  |  not run locally:                   | -> narration -> frames
                  |  no Node here)                      | -> render (mux)
                  v                                     v
            [ MP4 on Node ]                 +-------------------------+
                                            | output/                 |
                                            |  noamayar_promo.mp4     |
                                            |  + proof artifacts      |
                                            +-------------------------+
```

## 2. Module-by-Module (`src/`)

| Module | Responsibility |
|--------|----------------|
| `config.py` | Paths, Windows font resolution, brand palette. |
| `scene_model.py` | Loads + validates `scenes.json` into a typed Storyboard (dataclasses); raises on bad colors/anim/duplicate ids. |
| `audio.py` | Music bed from `music_spec.json` (pad/bass/lead, additive+subtractive synthesis, ADSR, C major 120 bpm); 7 coded SFX (whoosh, rumble, tick, chime, ding, blip, rise); WAV I/O, resampling, mixing, peak-normalize with soft-clip. |
| `narration.py` | Offline SAPI5 voice dubbing (`win32com`), Microsoft Zira (en-US); per-scene VO WAVs + full-length narration track; returns a timing-fit report. |
| `frames.py` | Pillow frame renderer: diagonal gradient + vignette, eased animations (slide_in, fade_up, fade_out, logo_pop), per-scene motifs (storm, spark, chain, calendar, crew), persistent brand chrome + global progress bar. |
| `render.py` | Orchestrator: builds master audio, renders frames via imageio-ffmpeg's writer, muxes A/V with a direct ffmpeg subprocess into the MP4; emits proof artifacts. |
| `security.py` | Prompt-injection guard: 8 regex rules; `scan_brief()` → `ScanResult`; `fence()` to wrap untrusted briefs as data. |
| `cost.py` | Token/cost accounting: PRICE_TABLE, itemized ESTIMATE, `markdown_table()`. |
| `cli.py` | argparse CLI: subcommands info / render / audio / security / cost. |

## 3. Audio Mix Model

The master soundtrack is assembled in `render.py` from three layers:

1. **Music bed** — synthesized in `audio.py` (pad/bass/lead via
   additive+subtractive synthesis with ADSR envelopes, C major, 120 bpm).
2. **Narration** — offline English dubbing from `narration.py`
   (Microsoft Zira, SAPI5), per scene and as a full-length track.
3. **SFX** — 7 coded effects (whoosh, rumble, tick, chime, ding, blip, rise).

These are resampled, **mixed**, and **peak-normalized with soft-clip**, then
muxed against the video as **AAC mono 44.1 kHz**. (Offline SAPI voices are
English-only, so narration and on-screen text are English; Hebrew is not
required for the video path.)

## 4. Proof-of-Run Artifacts

`render.py` emits artifacts that prove the render happened locally:

- Per-scene **PNG frames**.
- A **contact sheet** of the scenes.
- A **soundtrack waveform** image.
- `render_report.json`.
- The final **`output/noamayar_promo.mp4`** — 4.35 MB, 63.3 s, 1280×720,
  30 fps, H.264 + AAC mono 44.1 kHz; rendered fully locally in ~73 s, $0.

## 5. Test & Experiment Harness

**Tests:** 34 pytest tests, **87% total coverage** (audio 93%, render 89%,
narration 91%, scene_model 87%, security 85%, cost 90%, cli 92%, frames 75%,
config 97%). The render smoke test caught two real bugs during development —
a call-time-vs-import-time config-path binding bug in `scene_model.load`, and a
short-clip audio buffer overrun in `synth_music` — both fixed.

**Experiments** (`experiments/`, CSV+PNG outputs in `output/`):

| Exp | What it checks | Result |
|-----|----------------|--------|
| EXP-01 | Scene timing: narration fits each scene's duration | All 7 fit (caught 2 over-long scenes → timing fix) |
| EXP-02 | Prompt-injection detection on 13 briefs (7 attacks, 6 benign) | Precision 1.00, recall 1.00, FPR 0.00 (recall 0.86 → 1.00 after analyze→fix loop) |
| EXP-03 | Text legibility: WCAG 2.1 contrast of title/subtitle vs background | All 7 scenes pass AA |

## 6. Five Execution Stages (mapping to Lecture 9)

| Stage | Lecture 9 step | How our pipeline realizes it |
|-------|----------------|------------------------------|
| 1 | Screenplay + JSON | `noamayar.fountain` + `scenes.json` (7 scenes) as the single source of truth. |
| 2 | Infrastructure | `remotion/` project + the `src/` Python modules (config, scene_model, audio, narration, frames, render). |
| 3 | Install Skill | `.claude/skills/json-to-remotion-video/SKILL.md` turns a brief into scenes.json → video. |
| 4 | Inject vibe / prompts | Brief and prompts processed via Claude Code; untrusted briefs hardened by `security.py` (scan + fence). |
| 5 | Test & render | 34 tests + EXP-01/02/03, then `render.py` produces `noamayar_promo.mp4` + proof artifacts, offline at $0. |

---

**Cost note:** content generation ran on Claude Code with Claude Opus 4.8
(claude-opus-4-8), ≈ $4.78 (~585k input + ~74k output tokens); production /
render was $0. See `src/cost.py` and `docs/PRD.md` §10.
