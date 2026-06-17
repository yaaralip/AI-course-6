"""Load and validate the JSON scene spec — the single source of truth.

The same ``screenplay/scenes.json`` is consumed by:
  * the Python renderer (``src/render.py``) which actually produced the MP4, and
  * the Remotion/React project (``remotion/``) which is the spec-faithful path
    for a Node environment.

Keeping one schema means the two renderers can never drift apart.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from . import config


@dataclass
class Sfx:
    name: str
    at: float  # seconds, relative to scene start


@dataclass
class Scene:
    id: str
    act: str
    type: str
    duration: float
    title: str
    subtitle: str
    bg: tuple[str, str]
    accent: str
    anim: str
    motif: str
    narration: str
    sfx: list[Sfx] = field(default_factory=list)

    @property
    def n_frames_at(self):
        def _f(fps: int) -> int:
            return max(1, round(self.duration * fps))
        return _f


@dataclass
class Meta:
    title: str
    product: str
    fps: int
    width: int
    height: int
    aesthetic: str
    language: str
    version: str


@dataclass
class Storyboard:
    meta: Meta
    scenes: list[Scene]

    @property
    def total_duration(self) -> float:
        return sum(s.duration for s in self.scenes)

    @property
    def total_frames(self) -> int:
        return sum(round(s.duration * self.meta.fps) for s in self.scenes)


_ALLOWED_ANIMS = {"slide_in", "fade_up", "fade_out", "logo_pop"}
_HEX = set("0123456789abcdefABCDEF")


def _check_hex(value: str, where: str) -> None:
    if not (isinstance(value, str) and value.startswith("#") and len(value) == 7
            and all(c in _HEX for c in value[1:])):
        raise ValueError(f"{where}: '{value}' is not a #rrggbb colour")


def load(path: str | Path | None = None) -> Storyboard:
    """Parse + validate scenes.json into a typed Storyboard. Raises on any
    structural problem so a bad spec fails loudly at build time, not mid-render.

    The path defaults to ``config.SCENES_JSON`` resolved *at call time* (not at
    import) so tests and alternate renders can repoint it via monkeypatch."""
    path = path or config.SCENES_JSON
    raw = json.loads(Path(path).read_text(encoding="utf-8"))

    m = raw["meta"]
    meta = Meta(
        title=m["title"], product=m["product"], fps=int(m["fps"]),
        width=int(m["width"]), height=int(m["height"]), aesthetic=m["aesthetic"],
        language=m.get("language", "en"), version=m.get("version", "0.0.0"),
    )
    if meta.fps <= 0 or meta.width <= 0 or meta.height <= 0:
        raise ValueError("meta fps/width/height must be positive")

    scenes: list[Scene] = []
    seen_ids: set[str] = set()
    for i, s in enumerate(raw["scenes"]):
        sid = s["id"]
        if sid in seen_ids:
            raise ValueError(f"duplicate scene id '{sid}'")
        seen_ids.add(sid)
        if float(s["duration"]) <= 0:
            raise ValueError(f"scene {sid}: duration must be > 0")
        if s["anim"] not in _ALLOWED_ANIMS:
            raise ValueError(f"scene {sid}: unknown anim '{s['anim']}'")
        bg = tuple(s["bg"])
        if len(bg) != 2:
            raise ValueError(f"scene {sid}: bg must be [from, to]")
        _check_hex(bg[0], f"scene {sid} bg[0]")
        _check_hex(bg[1], f"scene {sid} bg[1]")
        _check_hex(s["accent"], f"scene {sid} accent")
        sfx = [Sfx(name=x["name"], at=float(x["at"])) for x in s.get("sfx", [])]
        scenes.append(Scene(
            id=sid, act=s["act"], type=s["type"], duration=float(s["duration"]),
            title=s["title"], subtitle=s["subtitle"], bg=bg, accent=s["accent"],
            anim=s["anim"], motif=s["motif"], narration=s["narration"], sfx=sfx,
        ))

    if not scenes:
        raise ValueError("scenes.json contains no scenes")
    return Storyboard(meta=meta, scenes=scenes)


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


if __name__ == "__main__":
    sb = load()
    print(f"OK: {len(sb.scenes)} scenes, {sb.total_duration:.1f}s, "
          f"{sb.total_frames} frames @ {sb.meta.fps}fps")
    for s in sb.scenes:
        print(f"  {s.id:14s} {s.duration:4.1f}s  {s.anim:9s}  \"{s.title}\"")
