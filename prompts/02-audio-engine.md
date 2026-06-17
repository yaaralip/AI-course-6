# 02 — Audio Engine

## Goal

Generate the full soundtrack locally and for free: a synthesized music bed,
a set of coded sound effects, and offline narration. No external audio assets,
no cloud TTS — everything is produced from code and the JSON specs.

## Prompts the manager gave the agent

```
Build a Python module (src/audio.py) that synthesizes a music bed from
music/music_spec.json. Implement pad, bass, and lead voices with proper ADSR
envelopes, and render the chord progression from the spec. Add a small library
of coded sound effects — whoosh, rumble, tick, chime, ding, blip, and rise —
generated purely in numpy. Include WAV read/write and a mixer that can layer
the bed and SFX at given times and gains. Everything must be deterministic and
fully offline.
```

```
Add src/narration.py for voice dubbing using the offline Windows SAPI5 engine.
Use the Microsoft Zira voice (en-US). Take each scene's narration line from
scenes.json and produce per-scene WAV files we can place on the timeline. No
network calls — this has to run on a machine with no internet.
```

```
Also write the song's words and tone to music/lyrics.md — the lyrics plus a
short note on the lyrical style — so the bed and the brand voice stay aligned.
```

## What the agent produced / notes

`src/audio.py` synthesizes the music bed (pad/bass/lead with ADSR) from
`music_spec.json`, generates the 7 coded SFX (whoosh, rumble, tick, chime,
ding, blip, rise) in numpy, and handles WAV I/O and mixing. `src/narration.py`
dubs each scene line via offline SAPI5 (Microsoft Zira, en-US). `music/lyrics.md`
holds the lyrics and lyrical-style note.

> Honest constraint: the offline SAPI voices are **English-only**, so narration
> is English even though our product spans EN/FR/HE. This is documented rather
> than worked around (see `LESSONS_LEARNED.md`).
