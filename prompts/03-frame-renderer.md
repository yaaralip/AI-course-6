# 03 — Frame Renderer

## Goal

Render every video frame from `scenes.json` using Pillow only — no Node, no
Remotion at render time. Produce the blue-corporate look, eased animations, and
a distinct visual motif per scene, all driven by the same JSON the screenplay
defined.

## Prompts the manager gave the agent

```
Build src/frames.py, a Pillow-based frame renderer that reads scenes.json and
draws each frame at 1280x720, 30fps. Background should be a diagonal gradient
with a soft vignette in our blue-corporate palette. Implement reusable, eased
animation primitives — slide_in, fade_up, fade_out, and logo_pop — so titles
and the logo move smoothly rather than snapping.
```

```
Each scene has its own motif. Draw distinct per-scene motifs: storm, spark,
chain, calendar, and crew, matching the scene definitions. Keep them simple,
on-brand, and readable at 720p.
```

```
Add the brand chrome: a consistent logo/wordmark, scene title and subtitle
typography, and a progress bar across the bottom that tracks position through
the full ~60s. Pull all text and timing from scenes.json — render nothing that
isn't in the spec.
```

## What the agent produced / notes

`src/frames.py` renders frames with Pillow: diagonal gradient + vignette
background, the eased animation primitives (slide_in / fade_up / fade_out /
logo_pop), the per-scene motifs (storm / spark / chain / calendar / crew),
brand chrome, and a progress bar. It is fully driven by `scenes.json` and
`src/config.py`, so timing and copy never diverge from the screenplay.
