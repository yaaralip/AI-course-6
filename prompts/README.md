# Prompts Log — noamayar promo video (EX06, Vibe Coding)

This folder is the **prompt & version-management deliverable** for EX06
(BIU "AI Agents", Dr. Yoram Segal — Lecture 9, "Vibe Coding multimedia").
Group **noamayar** (Yaara Lipshitz + Noa Steinberg).

## What this folder is

It preserves the natural-language prompts a "manager" (PM) gave to the AI
coding agent (Claude Code) to build a ~60-second explainer/promo MP4 for our
fictional product **noamayar** — an AI-agent suite bundling our three course
projects (EN→FR→HE→EN translation chain with meaning-drift, a Gmail→Calendar
meeting scheduler, and a CrewAI feedback-triage crew).

The lecturer grades the whole **Vibe-Coding chain**, not just the final file,
so the prompts that produced the code are themselves a graded artifact.

## The philosophy: intent precedes tooling

We wrote the **screenplay and the JSON before opening any tools**. The story,
timing, and structure were decided first (`screenplay/noamayar.fountain`,
`screenplay/scenes.json`); only then did the agent generate code to realize
that intent. One JSON file is the single source of truth, so both the
spec-faithful Remotion/React project and the actual pure-Python render
pipeline read the same scenes.

## How to read these files

Read them in order — each maps to one build step and the real files it
produced:

| File | Build step |
|------|------------|
| `01-brief-and-scenes.md` | Brief → screenplay + `scenes.json` + music spec |
| `02-audio-engine.md` | Music-bed synth, coded SFX, offline narration |
| `03-frame-renderer.md` | Pillow frame renderer, animations, per-scene motifs |
| `04-render-and-mux.md` | Mix audio, write frames, ffmpeg mux → final MP4 |
| `05-security-cost-tests.md` | Injection guard, cost model, pytest + experiments |
| `LESSONS_LEARNED.md` | Honest lessons from doing it this way |

Each numbered file contains: **(a)** the goal of the step, **(b)** the actual
prompt text the PM gave the agent (in fenced blocks), and **(c)** a short note
on what the agent produced and which real files resulted.

> Note on tooling reality: there is no Node on the build machine, so Remotion
> can't run locally. The committed MP4 was rendered by a reproducible,
> fully-local pure-Python pipeline (imageio-ffmpeg's bundled ffmpeg + numpy +
> Pillow + offline SAPI5 voice). The Remotion project remains the
> spec-faithful path. $0, no cloud calls at render time.
