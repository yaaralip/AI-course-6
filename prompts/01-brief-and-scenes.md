# 01 — Brief → Screenplay & Scenes

## Goal

Turn the product brief into a written, machine-readable plan **before any
rendering tool is opened**. This step produces the single source of truth that
every later step reads: a 7-scene screenplay timed for ~60 seconds, plus a
music spec. Intent precedes tooling.

## Prompts the manager gave the agent

```
We're making a ~60-second explainer/promo video for "noamayar", our fictional
AI-agent suite. It bundles our three course projects: an EN→FR→HE→EN
translation chain that exposes meaning-drift, a Gmail→Calendar meeting
scheduler, and a CrewAI feedback-triage crew.

Before we touch any renderer, write the screenplay first. Produce a Fountain
screenplay at screenplay/noamayar.fountain and a structured screenplay/scenes.json
that is the single source of truth for the whole pipeline. Use exactly 7 scenes,
30fps, 1280x720, a blue corporate look. Each scene needs id, duration, title/
subtitle text, narration line, and a per-scene visual motif (storm, spark,
chain, calendar, crew, etc.). The total should land near 60 seconds.
```

```
Now add a music spec at music/music_spec.json describing the bed: bpm, key,
chord progression, and which instruments play (pad, bass, lead). Keep it
consistent with the blue-corporate, upbeat-but-calm tone. This is a spec only —
no audio synthesis yet.
```

```
Write src/scene_model.py to load and validate scenes.json (fail loudly on a
bad spec), and src/config.py to hold shared constants (fps, resolution, paths,
brand colors). Everything downstream should import these — do not hardcode the
spec anywhere else.
```

## What the agent produced / notes

The agent wrote `screenplay/noamayar.fountain` (human-readable screenplay) and
`screenplay/scenes.json` — the canonical 7-scene spec (30fps, 1280x720, blue
corporate). It added `music/music_spec.json` (bpm/key/chords/instruments) and
the loader/validator pair `src/scene_model.py` (load + validate) and
`src/config.py` (shared fps, resolution, paths, brand constants). Because both
the Remotion project and the Python pipeline read `scenes.json`, this one file
keeps the two renderers in sync.
