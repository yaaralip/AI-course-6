# Soundtrack — lyrics & lyrical/musical style

> Mandatory EX06 deliverable: *song lyrics for the soundtrack* **and** *the chosen
> lyrical/musical style definition*.

## What the rendered cut actually uses

`noamayar_promo.mp4` is an **explainer/promo**, so its mandatory soundtrack is
**emotional melody + voice dubbing + sound effects** (not a sung music clip):

- **Melody** — a fully *coded* instrumental theme, synthesized in `src/audio.py`
  from [`music_spec.json`](music_spec.json) (no external music service). See
  README → "How the soundtrack was produced".
- **Voice dubbing** — English narration, dubbed offline with the Windows SAPI5
  voice *Microsoft Zira* (`src/narration.py`).
- **SFX** — seven coded effects (whoosh, rumble, tick, chime, ding, blip, rise).

The **lyrics below are provided per the deliverable spec** — they are written to
be sung over the same theme (a brand anthem). They are documented here rather
than rendered into the explainer cut; the instrumental theme + narration are
what play in the video.

## Lyrical style definition

- **Genre / register:** uplifting corporate-tech anthem; confident, hopeful,
  modern — the lyric equivalent of the theme's `mood` in `music_spec.json`.
- **Structure:** Verse → Pre-Chorus → Chorus → Bridge → Chorus (the standard
  "power-of-the-hook" pop shape taught in Lecture 9, ch. 3–4).
- **Rhyme technique:** **slant rhyme / assonance** rather than hard end-rhyme,
  using shared phonetic families — nasals (*morning / drowning*), plosives
  (*command / hand*), fricatives (*focus / over us*) — so lines feel rhymed
  without sing-song closure.
- **Imagery:** maps to the video arc — overload (verse) → turning point
  (pre-chorus) → the product as relief and momentum (chorus) → the human as
  manager-of-machines (bridge).
- **Hook:** the title phrase *"intent into impact"* lands on the downbeat of
  every chorus (it is also the closing narration line).

## Musical style (summary — full spec in `music_spec.json`)

Key **C major**, **120 BPM**, 4/4. Instruments: a sustained **pad** (sine+saw)
for the harmonic bed, a **triangle bass** pulsing on the beat, and a square-ish
**lead** arpeggiating the hook motif `[0, 4, 7, 12, 7, 4]`. Energy builds from a
calm pad (problem) to bright arpeggio (reveal/features) to a final swell (CTA).

---

## Lyrics — "Intent Into Impact"

**[Verse 1]**
Another grey morning, the inbox is climbing,
a hundred small fires and none of them mine —
the calendar's tangled, the day's already drowning,
I'm answering noise while the real work is dying.

**[Pre-Chorus]**
But what if a team never sleeps, never tires —
reads every signal, and quietly conspires
to hand me my focus, to lift it all over us —

**[Chorus]**
noamayar — turning **intent into impact**,
a crew in the wires while I'm catching my breath back.
Speak once and it carries, it books and it triages —
from idea to done, watch it close all the distances.

**[Verse 2]**
One message, five languages, nothing gets lost in it;
the meeting just schedules, the "no" stays the softest;
the overnight mountain of feedback is sorted —
I wake to a digest, the chaos is shortened.

**[Pre-Chorus]**
So I'm not the typist, I'm not the machine —
I'm the hand on the tiller, the one who can dream;
I point and I trust it, I steer and oversee —

**[Chorus]**
noamayar — turning **intent into impact**,
a crew in the wires while I'm catching my breath back.
Speak once and it carries, it books and it triages —
from idea to done, watch it close all the distances.

**[Bridge]**
Not the end of the human — the start of the architect:
I say what I mean, and the meaning gets built and kept.

**[Final Chorus]**
noamayar — from **intent into impact**,
managers of machines, and we're never going back.
