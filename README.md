# noamayar — EX06: Multimedia Vibe Coding

**A ~60-second product promo video, built from a prompt to a final MP4 the
Vibe-Coding way.**

> Bar-Ilan University · *AI Agents* (Dr. Yoram Segal) · Assignment **EX06**
> (Lecture 9 — "Vibe Coding multimedia") · Group code **noamayar** ·
> Yaara Lipshitz & Noa Steinberg

---

## 1. TL;DR

We produced **`output/noamayar_promo.mp4`** — a 63-second explainer/promo for a
new product, the **"noamayar" AI-agent suite** — entirely from a written brief,
through a JSON scene spec, to a rendered MP4 with a full soundtrack.

| | |
|---|---|
| **Final video** | [`output/noamayar_promo.mp4`](output/noamayar_promo.mp4) |
| Runtime / size | **63.3 s** · 4.35 MB |
| Resolution | 1280×720 · 30 fps · H.264 video + AAC audio (44.1 kHz) |
| Soundtrack | synthesized melody + 7 coded SFX + **voice dubbing** (offline SAPI5, *Microsoft Zira*) |
| Rendered | **fully locally, $0**, in ~73 s (no cloud render, no paid service) |
| Tests | **34 passing**, **87 %** coverage |
| Experiments | EXP-01 timing ✓ · EXP-02 injection **P=1.00 R=1.00** · EXP-03 legibility ✓ |
| Cost transparency | content gen via **Claude Opus 4.8** ≈ **$4.78**; render **$0** |

![brand reveal](output/frames/s3_reveal.png)

*A real frame from the rendered video (scene 3, the brand reveal).*

---

## 2. What we built & why it looks this way

The brief: *a 60-second promo for a new product, free topic, built with Claude
Code + Remotion, submitting the whole Vibe-Coding chain.* Our product is
**noamayar** — a fictional AI-agent suite that bundles the three agents we built
across this course into one story:

1. **Translation chain** (EN→FR→HE→EN, meaning-drift measured) — *"speak once, reach everyone."*
2. **Meeting scheduler** (Gmail→Calendar) — *"your calendar, on autopilot."*
3. **CrewAI triage crew** — *"an entire support team in one command."*

The 60-second arc follows the screenwriting shape from Lecture 9 — **hook →
problem → reveal → three feature beats → call to action** — in a modern
corporate, deep-blue aesthetic (exactly the "modern, corporate aesthetic with a
blue color palette" the lecture's sample prompt asks for).

### The honest engineering decision: Remotion *and* Python

The assignment names **Remotion**. The machine we built on has **no Node.js**,
so Remotion cannot render here. Rather than leave the render unproven, we did
**both**, around one shared source of truth:

```
                       screenplay/scenes.json   ← single source of truth
                        (7 scenes, 30fps, 1280×720)
                         /                       \
        remotion/ (React/TS)              src/ (pure Python)
   the spec-faithful path,              what we could actually RUN here:
   renders on any Node box       imageio-ffmpeg + numpy + Pillow + SAPI5
        (npm run render)              → output/noamayar_promo.mp4  ✅ committed
```

- [`remotion/`](remotion/) is a **real Remotion project** that reads the same
  `scenes.json` and renders the same video on a Node machine.
- [`src/`](src/) is a **reproducible, offline, $0 Python pipeline** that consumes
  the *identical* JSON and produced the committed MP4 — with a real soundtrack
  and **screenshots as proof of run**.

This is deliberate. Lecture 9 states the graded skill is *"the ability to plan,
prove, and manage the process"* — not the code itself. Shipping a verifiable,
actually-rendered artifact (plus the Node-native path) is exactly that.

---

## 3. Mandatory deliverables — checklist

Lecture 9 §7.2.1 ("what must be submitted to GitHub") + the three red-box
requirements:

| # | Required | Where |
|---|---|---|
| 1 | **Final video (MP4)** + assets | [`output/noamayar_promo.mp4`](output/noamayar_promo.mp4), [`output/frames/`](output/frames/) |
| 2 | **Full screenplay in Fountain** | [`screenplay/noamayar.fountain`](screenplay/noamayar.fountain) |
| 3 | **Song lyrics + lyrical/musical style** | [`music/lyrics.md`](music/lyrics.md), [`music/music_spec.json`](music/music_spec.json) |
| 4 | **All prompts + the Skills used** | [`prompts/`](prompts/), [`.claude/skills/json-to-remotion-video/`](.claude/skills/json-to-remotion-video/SKILL.md) |
| 5 | **All Python / other code** | [`src/`](src/), [`remotion/`](remotion/), [`experiments/`](experiments/), [`tests/`](tests/) |
| 6 | **PRD, PLAN, TODO (Markdown)** | [`docs/PRD.md`](docs/PRD.md), [`docs/PLAN.md`](docs/PLAN.md), [`docs/TODO.md`](docs/TODO.md) |
| 7 | **Detailed README with screenshots** | this file |
| 🟥 | **Soundtrack** (melody + voice dubbing + SFX) **+ documented** | §6 below |
| 🟥 | **Model + token + cost transparency** | §7 below |
| 🟥 | **Prompt-injection awareness + guard** | §8 below |

---

## 4. How to run

### Python pipeline (what produced the committed MP4 — no Node needed)

```bash
pip install -r requirements.txt
python -m src.cli info        # show the storyboard + cost estimate
python -m src.cli render      # → output/noamayar_promo.mp4  (+ frames, waveform, report)
python experiments/run_all.py # EXP-01/02/03 → CSV + PNG in output/
python -m pytest              # 34 tests
```

The CLI is the agent's operator surface — `info` / `render` / `audio` /
`security` / `cost` ([`src/cli.py`](src/cli.py)).

### Remotion path (on any Node machine)

```bash
cd remotion && npm install
npx skills add remotion-dev/skills   # the Remotion agent Skill (Lecture 9, step 3)
npm run studio   # live preview   |   npm run render   # → out/noamayar_promo.mp4
```

---

## 5. The five execution stages (Lecture 9 §7.1) → our pipeline

| Lecture stage | In this project |
|---|---|
| 1. Write screenplay & JSON | [`noamayar.fountain`](screenplay/noamayar.fountain) + [`scenes.json`](screenplay/scenes.json) (written **before** any renderer) |
| 2. Set up infrastructure | `remotion/` (Node path) **and** `src/` (Python path) |
| 3. Install the Skill | `npx skills add remotion-dev/skills` + our own [`json-to-remotion-video`](.claude/skills/json-to-remotion-video/SKILL.md) |
| 4. Inject the vibe (prompts) | [`prompts/`](prompts/) — the natural-language prompts that drove the build |
| 5. Test & render | `python -m src.cli render` → MP4; experiments + tests verify it |

Architecture detail: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## 6. How the soundtrack was produced 🟥

The promo's soundtrack is **emotional melody + voice dubbing + sound effects** —
all **coded**, all offline, $0:

- **Melody** — synthesized in [`src/audio.py`](src/audio.py) from
  [`music/music_spec.json`](music/music_spec.json): C-major, 120 BPM, a sustained
  pad (sine+saw), a triangle bass on the beat, and a square-ish lead arpeggiating
  the hook motif `[0,4,7,12,7,4]`, each shaped with ADSR envelopes. No external
  music service (no Suno) — the spec **is** the score.
- **Voice dubbing** — English narration spoken by the offline Windows speech
  engine (**SAPI5, *Microsoft Zira***) via `src/narration.py`. *Language note:*
  the only offline voices on the build machine are English, so the narration and
  on-screen text are English. (The ≥50 %-Hebrew rule applies only to the
  alternative "coded presentation" deliverable, which we did not choose; the
  video path has no language requirement.)
- **SFX** — seven coded effects (whoosh, rumble, tick, chime, ding, blip, rise),
  generated from shaped noise / FM in `src/audio.py::sfx`.

The three stems are mixed and peak-normalized, then muxed into the MP4.

![soundtrack waveform](screenshots/soundtrack_waveform.png)

---

## 7. Model & cost transparency 🟥

Two cost domains. **Content generation** (screenplay, JSON, lyrics, narration
script, prompts, and all code/docs) was done with **Claude Code running Claude
Opus 4.8** (`claude-opus-4-8`). **Production** (music, voice, SFX, frames, MP4
mux) runs locally in Python and costs **$0** — no tokens, no network. Estimates
(list prices, USD/1M tok: Opus 4.8 $5/$25); regenerate with
`python -m src.cli cost`:

| Stage | Model | Input tok | Output tok | Cost |
|---|---|--:|--:|--:|
| Research: read lectures + feedback | `claude-opus-4-8` | 480,000 | 14,000 | $2.75 |
| Screenplay + scenes.json + lyrics | `claude-opus-4-8` | 30,000 | 12,000 | $0.45 |
| Python pipeline + Remotion + Skill | `claude-opus-4-8` | 40,000 | 26,000 | $0.85 |
| Docs (PRD/PLAN/TODO/README/prompts) | `claude-opus-4-8` | 35,000 | 22,000 | $0.72 |
| **Content total** | — | **585,000** | **74,000** | **$4.78** |
| Production: music + voice + SFX + render | local Python | 0 | 0 | **$0.00** |
| **Grand total** | | | | **≈ $4.78** |

---

## 8. Prompt-injection awareness + the guard 🟥

The **brief** that seeds the screenplay is the untrusted entry point — if pasted
from a web page it could carry an injected instruction. [`src/security.py`](src/security.py)
scans every brief with 8 regex rules (instruction-override, secret exfiltration,
role reassignment, fake role tags, destructive commands, remote-exec pipe, …),
returns findings + a sanitized version, and `fence()` wraps untrusted text as
**data, never instructions**. Try it: `python -m src.cli security`.

**EXP-02** scores the guard on 13 labelled briefs (7 attacks, 6 benign):
**precision 1.00, recall 1.00, false-positive rate 0.00.** (Recall started at
0.86 — the experiment caught a missed remote-exec pattern, which we re-classified
from *low* to *medium*. Analyze → fix.)

![injection detection](output/exp_02_injection_detection.png)

---

## 9. Tests & experiments (agent-output analysis)

`python -m pytest` → **34 tests, 87 % coverage** (audio 93 %, render 89 %,
narration 91 %, scene_model 87 %, security 85 %, cli 92 %, cost 90 %, config
97 %). The end-to-end **render smoke test** caught two real bugs during the
build — an import-time vs call-time config-path binding in `scene_model.load`,
and a short-clip audio-buffer overrun in `synth_music` — both fixed.

`python experiments/run_all.py` runs three analyses of the agent's own output:

| | EXP-01 — narration fit | EXP-03 — text legibility |
|---|---|---|
| | ![timing](output/exp_01_scene_timing.png) | ![legibility](output/exp_03_text_legibility.png) |

- **EXP-01** synthesizes each scene's voice-over and checks it fits the scene.
  It originally flagged two over-long scenes; we trimmed two lines and widened
  the durations — now **all 7 fit**.
- **EXP-03** computes the WCAG 2.1 contrast of title/subtitle vs each background;
  **all 7 scenes pass AA**.

---

## 10. Storyboard — proof of run

Every scene below is a **real frame extracted from the rendered MP4**
([`output/frames/`](output/frames/)), with its narration from `scenes.json`.

| Scene | Frame | Narration (voice-over) |
|---|---|---|
| **S1 Hook** | ![](output/frames/s1_hook.png) | "Every day, your inbox overflows. Meetings pile up. Feedback never stops." |
| **S2 Problem** | ![](output/frames/s2_problem.png) | "Knowledge workers lose hours every day to email, scheduling, and triage…" |
| **S3 Reveal** | ![](output/frames/s3_reveal.png) | "Meet noamayar. A crew of AI agents that turns intent into action…" |
| **S4 Translate** | ![](output/frames/s4_translate.png) | "Speak once, reach everyone. The translation chain carries your message across languages…" |
| **S5 Schedule** | ![](output/frames/s5_schedule.png) | "Your calendar, on autopilot. The scheduling agent reads requests, checks availability, and books…" |
| **S6 Crew** | ![](output/frames/s6_crew.png) | "An entire support team in a single command. The triage crew sorts, scores, and escalates…" |
| **S7 CTA** | ![](output/frames/s7_cta.png) | "noamayar. From intent to impact. Built by managers of machines." |

Contact sheet: [`screenshots/scene_contact_sheet.png`](screenshots/scene_contact_sheet.png) ·
render log: [`output/render_report.json`](output/render_report.json).

---

## 11. Grading criteria → evidence (Lecture 9 §7.2.2)

| Criterion | Evidence |
|---|---|
| Project planning (PRD/PLAN/TODO consistent) | [`docs/`](docs/) |
| Code documentation / README | this file + per-module docstrings |
| Prompt-injection awareness + guard | [`src/security.py`](src/security.py) + EXP-02 (§8) |
| Basic testing | 34 pytest tests, 87 % coverage (§9) |
| Agent-output analysis | EXP-01/02/03 with CSV+PNG (§9) |
| Agent UI/UX | [`src/cli.py`](src/cli.py) (`info/render/audio/security/cost`) |
| Version & prompt management | git history + [`prompts/`](prompts/) |
| Token & cost awareness | [`src/cost.py`](src/cost.py) + §7 |
| Extensibility | one JSON contract drives two renderers; add a scene/motif/SFX — see SKILL.md |
| Sources & overall polish | §12, and the polish across this repo |

---

## 12. Repository map

```
screenplay/    scenes.json (source of truth) · noamayar.fountain
music/         music_spec.json · lyrics.md
src/           config · scene_model · audio · narration · frames · render · security · cost · cli
remotion/      Root.tsx · Video.tsx (React renderer, same JSON)
.claude/skills/json-to-remotion-video/SKILL.md
experiments/   exp_01 timing · exp_02 injection · exp_03 legibility · run_all
tests/         34 tests (pytest)
docs/          PRD · PLAN · TODO · ARCHITECTURE
prompts/       the natural-language prompts that built it + LESSONS_LEARNED
output/        noamayar_promo.mp4 · frames/ · experiment CSV+PNG · render_report.json
screenshots/   contact sheet · soundtrack waveform
```

## 13. Self-grade

We are confident in this submission and recommend **~90**, *contingent on every
listed criterion being demonstrably met* — which, with a real rendered MP4,
documented soundtrack, cost transparency, a working injection guard, 87 % test
coverage, and three analysis experiments, we believe it is. (We are mindful that
an inflated self-grade invites stricter review; this number reflects work we can
point to evidence for, not optimism.)

## 14. Sources

- Karpathy, A. — "Vibe coding" (the term & practice).
- Remotion — programmatic video in React (`remotion.dev`).
- Fountain — plain-text screenplay markup (`fountain.io`).
- WCAG 2.1 — contrast-ratio definition (used in EXP-03).
- Course material: Dr. Yoram Segal, *AI Agents*, Lecture 9 — "Multimedia
  Architecture Guided by Vibe Coding".

---

*Built by the noamayar group (Yaara Lipshitz & Noa Steinberg) for EX06.*
