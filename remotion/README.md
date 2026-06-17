# Remotion renderer (the spec-faithful path)

This is a real [Remotion](https://www.remotion.dev/) (React/TypeScript) project
that renders the **same** `../screenplay/scenes.json` the Python pipeline uses.
It is the assignment's intended tool (Lecture 9 specifies Claude Code +
Remotion).

> **Why the committed MP4 came from Python, not here.** The machine this project
> was built on has **no Node.js**, so Remotion could not run locally. Rather than
> leave the render unproven (the trap we set out to avoid), we implemented the
> identical JSON-scene-graph in a pure-Python pipeline and rendered the real
> `output/noamayar_promo.mp4` with it. This Remotion project is the
> Node-native path: drop it on any machine with Node and it produces the same
> video from the same source of truth. See the root `README.md`.

## Run it on a Node machine

```bash
cd remotion
npm install
npx skills add remotion-dev/skills   # installs the Remotion agent Skill (Lecture 9, step 3)
npm run studio                        # live preview at http://localhost:3000
npm run render                        # → out/noamayar_promo.mp4
```

## How it maps to the JSON

- `src/Root.tsx` registers one `<Composition id="noamayar-promo">`; its
  `fps`, `width`, `height`, and `durationInFrames` are all derived from
  `scenes.json` (duration = Σ round(sceneDuration × fps)), so this renderer and
  the Python one always agree on length.
- `src/Video.tsx` maps each scene to a `<Sequence>` and animates it with
  `interpolate()` / `spring()` — the React equivalent of the easing in
  `src/frames.py` (`slide_in`, `fade_up`, `fade_out`, `logo_pop`), plus the
  brand chrome and global progress bar.

The decorative per-scene **motifs** (storm / spark / chain / calendar / crew) are
rendered in full detail by the Python pipeline (`src/frames.py::_motif`); this
React version keeps the core layout, animations, palette, and the brand reveal
ring. The Python output is the reference cut.
