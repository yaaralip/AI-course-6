# 04 — Render & Mux

## Goal

Assemble the final deliverable: mix the master audio, stream frames into a
video, mux audio and video into one H.264 + AAC MP4, and drop proof artifacts
that show the render really ran. Fully local, $0.

## Prompts the manager gave the agent

```
Build src/render.py, the orchestrator. Steps: (1) build the master audio mix
(music bed + SFX + per-scene narration) on the timeline from scenes.json; (2)
render all frames via src/frames.py and stream them through the imageio-ffmpeg
writer; (3) call ffmpeg as a subprocess to mux the rendered video with the
master audio into the final MP4. Use the ffmpeg bundled by imageio-ffmpeg — do
not assume a system ffmpeg. The whole thing must run offline and cost nothing.
```

```
Emit proof artifacts so we can show the render happened: dump a sample of
frames, a contact sheet, a waveform image of the master mix, and a
render_report.json with the run's stats. Write the final video to
output/noamayar_promo.mp4.
```

## What the agent produced / notes

`src/render.py` builds the master audio mix, streams frames through the
imageio-ffmpeg writer, and muxes via an ffmpeg subprocess (the imageio-ffmpeg
bundled binary). It writes the proof artifacts — sampled frames, a contact
sheet, a waveform image, and `render_report.json`.

Final deliverable: `output/noamayar_promo.mp4` — **4.35 MB, 63.3s, 1280x720,
H.264 + AAC**, produced fully locally at **$0**. A render smoke test on this
step caught two real bugs (import-time config-path binding; a short-clip audio
buffer overrun) — see `LESSONS_LEARNED.md`.
