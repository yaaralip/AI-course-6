# TODO — EX06 noamayar Promo Video

**Group:** noamayar — Yaara Lipshitz, Noa Steinberg
All items below are complete. Grouped by area and aligned 1:1 with the PLAN
milestones and PRD requirements.

---

## Brief & Narrative (M1)
- [x] Define product "noamayar" (translation chain, meeting scheduler, CrewAI triage)
- [x] Write the 60s arc: hook → problem → brand reveal → 3 features → CTA
- [x] Record the Remotion-vs-Python tooling decision and rationale

## Source of Truth (M2)
- [x] Author `screenplay/scenes.json` (7 scenes, 30 fps, 1280×720, blue aesthetic)
- [x] Write `screenplay/noamayar.fountain`
- [x] Write `music/music_spec.json`
- [x] Write `music/lyrics.md`

## Audio Engine (M3)
- [x] `src/audio.py` — pad/bass/lead synthesis (ADSR, C major 120 bpm)
- [x] 7 coded SFX: whoosh, rumble, tick, chime, ding, blip, rise
- [x] WAV I/O, resampling, mixing, peak-normalize with soft-clip

## Frame Renderer (M4)
- [x] `src/config.py` — paths, Windows font resolution, brand palette
- [x] `src/frames.py` — gradient + vignette background
- [x] Eased animations: slide_in, fade_up, fade_out, logo_pop
- [x] Per-scene motifs: storm, spark, chain, calendar, crew
- [x] Persistent brand chrome + global progress bar

## Narration & Render (M5)
- [x] `src/narration.py` — offline SAPI5 dubbing (Microsoft Zira, en-US)
- [x] Per-scene VO + full-length narration track + timing-fit report
- [x] `src/render.py` — build master audio (music + narration + SFX)
- [x] Render frames via imageio-ffmpeg writer
- [x] Mux A/V via direct ffmpeg subprocess into MP4
- [x] Emit proof artifacts: per-scene PNGs, contact sheet, waveform, render_report.json

## Security & Cost (M6)
- [x] `src/security.py` — 8 regex injection rules
- [x] `scan_brief()` → ScanResult; `fence()` to wrap briefs as data
- [x] `src/cost.py` — PRICE_TABLE, itemized ESTIMATE, markdown_table()
- [x] `src/cli.py` — subcommands info / render / audio / security / cost

## Tests & Experiments (M7)
- [x] 34 pytest tests; 87% total coverage
- [x] Fix call-time-vs-import-time config-path bug in `scene_model.load`
- [x] Fix short-clip audio buffer overrun in `synth_music`
- [x] EXP-01 scene timing — all 7 scenes fit (CSV+PNG in output/)
- [x] EXP-02 prompt-injection — precision 1.00, recall 1.00, FPR 0.00
- [x] EXP-03 text legibility — all 7 scenes pass WCAG 2.1 AA

## Remotion & Skill (M8)
- [x] Keep real Remotion/React project in `remotion/` reading scenes.json
- [x] Author `.claude/skills/json-to-remotion-video/SKILL.md`

## Docs (M9)
- [x] `docs/PRD.md`
- [x] `docs/PLAN.md`
- [x] `docs/TODO.md`
- [x] `docs/ARCHITECTURE.md`
- [x] README

## Verify & Submit (M10)
- [x] Confirm `output/noamayar_promo.mp4` (4.35 MB, 63.3 s, H.264 + AAC)
- [x] Confirm all PRD §9 acceptance criteria
- [x] Confirm cost transparency (≈ $4.78 content; $0 render)
- [x] Package full chain for submission

---

## Possible Future Work
- [ ] Online TTS to add a Hebrew narration/dub (offline SAPI is English-only)
- [ ] Parallel frame rendering to cut render time below ~73 s
- [ ] Run the Remotion path on a Node machine for a spec-faithful render
