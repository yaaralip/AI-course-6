# PLAN — EX06 noamayar Promo Video

**Group:** noamayar — Yaara Lipshitz, Noa Steinberg
**Assignment:** EX06 (Lecture 9, ch.7) — Vibe Coding multimedia
**Status legend:** ✅ Done

This plan turns the PRD goals into ordered, verifiable milestones. Every
milestone below is complete; the verification column points at the proof.

---

## Milestone Overview

| Milestone | Theme | Status |
|-----------|-------|--------|
| M1 | Research / brief | ✅ Done |
| M2 | scenes.json + screenplay + music spec | ✅ Done |
| M3 | Audio engine | ✅ Done |
| M4 | Frame renderer | ✅ Done |
| M5 | Render + mux | ✅ Done |
| M6 | Security / cost | ✅ Done |
| M7 | Tests + experiments | ✅ Done |
| M8 | Remotion project + Skill | ✅ Done |
| M9 | Docs / README | ✅ Done |
| M10 | Verify + submit | ✅ Done |

---

### M1 — Research / brief ✅
- Define the product "noamayar" as a suite of the team's three projects.
- Write the 60s narrative arc: hook → problem → brand reveal → 3 features → CTA.
- Decide tooling: Remotion architecture + pure-Python render (no Node locally).
- **Verify:** product, arc, and tooling decision recorded in the PRD.

### M2 — scenes.json + screenplay + music spec ✅
- Author `screenplay/scenes.json` — 7 scenes, 30 fps, 1280×720, blue aesthetic.
- Write `screenplay/noamayar.fountain` (Fountain screenplay).
- Write `music/music_spec.json` and `music/lyrics.md`.
- Establish scenes.json as the single source of truth for both renderers.
- **Verify:** `scene_model.py` loads the file into a valid typed Storyboard.

### M3 — Audio engine ✅
- Implement `src/audio.py`: pad/bass/lead synthesis (additive+subtractive,
  ADSR, C major 120 bpm), 7 coded SFX (whoosh, rumble, tick, chime, ding,
  blip, rise), WAV I/O, resampling, mixing, peak-normalize with soft-clip.
- **Verify:** audio module coverage 93%; soundtrack renders to WAV.

### M4 — Frame renderer ✅
- Implement `src/frames.py`: diagonal gradient + vignette background; eased
  animations (slide_in, fade_up, fade_out, logo_pop); per-scene motifs (storm,
  spark, chain, calendar, crew); persistent brand chrome + global progress bar.
- Add `src/config.py`: paths, Windows font resolution, brand palette.
- **Verify:** per-scene PNG frames render; frames coverage 75%.

### M5 — Render + mux ✅
- Implement `src/narration.py`: offline SAPI5 dubbing (Microsoft Zira, en-US),
  per-scene + full-length VO, timing-fit report.
- Implement `src/render.py`: build master audio (music + narration + SFX,
  mixed + normalized), render every frame via imageio-ffmpeg's writer, mux
  A/V with a direct ffmpeg subprocess into the MP4; emit proof artifacts
  (per-scene PNGs, contact sheet, soundtrack waveform, render_report.json).
- **Verify:** `output/noamayar_promo.mp4` — 4.35 MB, 63.3 s, 1280×720, 30 fps,
  H.264 + AAC mono 44.1 kHz; render ~73 s, $0.

### M6 — Security / cost ✅
- Implement `src/security.py`: 8 regex rules (instruction override,
  disregard-context, secret exfiltration, role reassignment, injection markers,
  fake role tags, destructive commands, remote-exec pipe); `scan_brief()` →
  `ScanResult`; `fence()` to wrap untrusted briefs as data.
- Implement `src/cost.py`: PRICE_TABLE (Opus 4.8 $5/$25, Sonnet 4.6 $3/$15,
  Haiku 4.5 $1/$5 per 1M tok), itemized ESTIMATE, `markdown_table()`.
- Add `src/cli.py`: subcommands info / render / audio / security / cost.
- **Verify:** security coverage 85%, cost 90%, cli 92%.

### M7 — Tests + experiments ✅
- Write 34 pytest tests; reach 87% total coverage (audio 93%, render 89%,
  narration 91%, scene_model 87%, security 85%, cost 90%, cli 92%,
  frames 75%, config 97%).
- Run experiments and save CSV+PNG to `output/`:
  - EXP-01 scene timing — all 7 scenes fit (caught 2 over-long scenes → fixed).
  - EXP-02 prompt-injection — 13 briefs (7 attacks, 6 benign); precision 1.00,
    recall 1.00, FPR 0.00 (recall 0.86 → 1.00 after analyze→fix loop).
  - EXP-03 text legibility — WCAG 2.1; all 7 scenes pass AA.
- **Verify:** render smoke test caught and we fixed two real bugs (call-time
  vs import-time config-path binding in `scene_model.load`; short-clip audio
  buffer overrun in `synth_music`).

### M8 — Remotion project + Skill ✅
- Keep a real Remotion/React project in `remotion/` that reads `scenes.json`
  (spec-faithful path for a Node machine).
- Author the Skill `.claude/skills/json-to-remotion-video/SKILL.md` describing
  brief → scenes.json → video.
- **Verify:** Remotion project and Python pipeline share the same scene spec.

### M9 — Docs / README ✅
- Write `docs/PRD.md`, `docs/PLAN.md`, `docs/TODO.md`, `docs/ARCHITECTURE.md`,
  and README, ensuring PRD goals → PLAN milestones → TODO items stay aligned.
- **Verify:** the three planning docs cross-reference the same facts.

### M10 — Verify + submit ✅
- Confirm all acceptance criteria (PRD §9) and the deliverables checklist.
- Confirm cost transparency (≈ $4.78 content; $0 render).
- **Verify:** final MP4 + full chain ready for submission under group noamayar.
