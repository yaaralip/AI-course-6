# PRD — EX06 "Vibe Coding Multimedia" Promo Video

**Course:** Bar-Ilan University — AI Agents
**Lecturer:** Dr. Yoram Segal
**Assignment:** EX06 (Lecture 9, ch.7) — "Vibe Coding multimedia"
**Group:** noamayar — Yaara Lipshitz, Noa Steinberg
**Date:** 2026-06-17

---

## 1. Purpose

Produce a ~60-second explainer/promo video for a new product, taking the work
all the way from an initial prompt to a final, playable MP4 using a
Vibe-Coding production chain (Claude Code + Remotion). The deliverable is the
**whole production chain**, not just the video file. The student acts as the
manager / PM of a team of AI agents: intent precedes tooling.

This aligns with the lecturer's central thesis — the graded skill is the
ability to **plan, prove, and manage the process**, not to hand-write code.

## 2. Product Under Promotion

The video's subject is **"noamayar"** — a fictional AI-agent suite that
packages the team's three course projects as one product:

1. A translation chain **EN → FR → HE → EN** that measures meaning-drift.
2. A **meeting-scheduler agent** (Gmail → Calendar).
3. A **CrewAI customer-feedback triage crew**.

## 3. Narrative & Storyboard Summary

The 60-second promo arc: **hook** (inbox / meetings / feedback overload) →
**problem** → **brand reveal** → **three feature scenes** → **call to action**.

The single source of truth for the storyboard is `screenplay/scenes.json`:
**7 scenes, 30 fps, 1280×720, modern-corporate blue aesthetic.**

| # | Scene role | Narrative beat |
|---|------------|----------------|
| 1 | Hook | Inbox / meetings / feedback overload |
| 2 | Problem | The cost of the overload |
| 3 | Brand reveal | "noamayar" introduced |
| 4 | Feature scene | Translation chain EN→FR→HE→EN, meaning-drift |
| 5 | Feature scene | Meeting-scheduler agent (Gmail → Calendar) |
| 6 | Feature scene | CrewAI customer-feedback triage crew |
| 7 | Call to action | Close / brand outro |

Companion source assets:
- `screenplay/noamayar.fountain` — Fountain screenplay.
- `music/music_spec.json` + `music/lyrics.md` — soundtrack specification.

## 4. Scope

### In scope
- A spec-faithful Remotion/React project (`remotion/`) that reads the scene spec.
- A reproducible pure-Python render pipeline (`src/`) that produces the
  committed MP4 entirely offline at $0.
- Synthesized soundtrack: melody + 7 coded SFX + English voice dubbing.
- Security (prompt-injection) guard, cost accounting, tests, and experiments.
- A custom Claude Code Skill plus full planning and architecture documentation.

### Out of scope
- Hebrew narration / on-screen text (offline SAPI5 voices are English-only;
  the ≥50%-Hebrew rule applies only to the alternative "coded presentation"
  deliverable, which we did **not** choose).
- Any paid render service or cloud GPU; the render path is local and free.

## 5. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR-1 | One source of truth: both renderers consume `screenplay/scenes.json`. |
| FR-2 | `scene_model.py` loads and validates scenes into a typed Storyboard; rejects bad colors/anim/duplicate ids. |
| FR-3 | `audio.py` synthesizes a music bed (pad/bass/lead, additive+subtractive synthesis, ADSR, C major 120 bpm) and 7 coded SFX (whoosh, rumble, tick, chime, ding, blip, rise). |
| FR-4 | `narration.py` produces offline English voice dubbing via Windows SAPI5 (Microsoft Zira, en-US) per scene and full-length, with a timing-fit report. |
| FR-5 | `frames.py` renders frames (gradient + vignette, eased animations, per-scene motifs, brand chrome, global progress bar). |
| FR-6 | `render.py` builds the master audio, renders all frames, muxes A/V into the MP4, and emits proof artifacts. |
| FR-7 | `security.py` scans untrusted briefs with 8 regex rules and can fence them as data. |
| FR-8 | `cost.py` provides a token/cost estimate with a price table and markdown output. |
| FR-9 | `cli.py` exposes subcommands: info / render / audio / security / cost. |
| FR-10 | The committed MP4 plays: H.264 video + AAC mono audio, ~60 s, 1280×720, 30 fps. |

## 6. Key Engineering Decision — Remotion vs. Python (documented honestly)

**Constraint:** the build machine has **no Node.js**, so Remotion cannot run
locally.

**Mitigation:** we **kept the Remotion architecture** — a real Remotion/React
project lives in `remotion/` and reads the same scene spec — but the committed
MP4 was actually rendered by a reproducible **pure-Python pipeline**
(imageio-ffmpeg's bundled ffmpeg + numpy + Pillow + offline SAPI5 TTS),
entirely offline and $0.

Both renderers consume **one source of truth**: `screenplay/scenes.json`. This
dual-path is intentional:

- The **Remotion** code is the spec-faithful path for a Node machine.
- The **Python** path is what we could actually run and prove here.

This directly serves the lecturer's thesis: the graded skill is the ability to
plan, prove, and manage the process — not the code itself.

## 7. Deliverables Checklist (mapped to Lecture-9 mandatory items)

| Mandatory item | Deliverable | Status |
|----------------|-------------|--------|
| ~60s promo MP4, prompt → final video | `output/noamayar_promo.mp4` | Done |
| Whole Vibe-Coding chain submitted | screenplay + src/ + remotion/ + Skill + docs | Done |
| Soundtrack (music + SFX + dubbing) | synthesized melody + 7 coded SFX + Microsoft Zira VO | Done |
| Prompt-injection awareness | `src/security.py` + EXP-02 | Done |
| Basic testing | 34 pytest tests, 87% coverage | Done |
| Agent-output analysis | EXP-01 / EXP-02 / EXP-03 + reports | Done |
| Token/cost transparency | `src/cost.py` + estimate (~$4.78) | Done |
| Custom Skill | `.claude/skills/json-to-remotion-video/SKILL.md` | Done |
| Planning docs (PRD/PLAN/TODO) | `docs/PRD.md`, `docs/PLAN.md`, `docs/TODO.md` | Done |

## 8. Final Output (acceptance baseline)

- **File:** `output/noamayar_promo.mp4`
- **Size:** 4.35 MB
- **Duration:** 63.3 seconds
- **Resolution / fps:** 1280×720, 30 fps
- **Codecs:** H.264 video + AAC mono 44.1 kHz audio
- **Render:** fully local, ~73 s, **$0**

## 9. Acceptance Criteria

| ID | Criterion | Pass condition |
|----|-----------|----------------|
| AC-1 | Playable MP4 | `output/noamayar_promo.mp4` plays end to end (~63 s, 1280×720, 30 fps, H.264+AAC). |
| AC-2 | Single source of truth | Remotion and Python both read `screenplay/scenes.json`. |
| AC-3 | Validation | `scene_model.py` rejects bad colors/anim/duplicate ids. |
| AC-4 | Soundtrack present | music bed + 7 SFX + English VO mixed into the final audio. |
| AC-5 | Security | EXP-02 reports precision 1.00, recall 1.00, FPR 0.00. |
| AC-6 | Timing | EXP-01: all 7 scenes fit their durations. |
| AC-7 | Legibility | EXP-03: all 7 scenes pass WCAG 2.1 AA contrast. |
| AC-8 | Tests | 34 pytest tests pass; 87% total coverage. |
| AC-9 | Cost transparency | `cost.py` estimate ≈ $4.78; render $0. |
| AC-10 | Reproducibility | Python pipeline runs offline and regenerates the MP4. |

## 10. Cost Summary

| Phase | Detail | Cost |
|-------|--------|------|
| Content generation | Claude Code on Claude Opus 4.8 (~585k in + ~74k out tok) | ≈ $4.78 |
| Production / render | Fully local Python pipeline | $0 |
| **Grand total** | | **≈ $4.78** |

## 11. Self-Grade Recommendation

The team is confident in this submission and recommends a self-grade in the
range of **~88–90**, **contingent on every criterion being demonstrably met**
(Section 9). We deliberately keep this estimate honest rather than inflated: per
the course rules, an **inflated self-grade triggers stricter review**, so we
prefer a defensible number backed by the proof artifacts, tests, and
experiments above.
