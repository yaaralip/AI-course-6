"""Central configuration + path resolution for the noamayar video pipeline.

Everything is environment-light: we rely only on Python packages that are
already present (numpy, Pillow, scipy, imageio-ffmpeg, pywin32) plus the
ffmpeg binary that ships *inside* imageio-ffmpeg. No Node, no system ffmpeg,
no network, no paid API at render time.
"""
from __future__ import annotations

import os
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
SCENES_JSON = ROOT / "screenplay" / "scenes.json"
MUSIC_SPEC_JSON = ROOT / "music" / "music_spec.json"
OUTPUT_DIR = ROOT / "output"
STEMS_DIR = OUTPUT_DIR / "stems"
FRAMES_DIR = OUTPUT_DIR / "frames"
SCREENSHOTS_DIR = ROOT / "screenshots"
FINAL_MP4 = OUTPUT_DIR / "noamayar_promo.mp4"
MASTER_WAV = STEMS_DIR / "master_mix.wav"

for _d in (OUTPUT_DIR, STEMS_DIR, FRAMES_DIR, SCREENSHOTS_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Audio
# ---------------------------------------------------------------------------
SAMPLE_RATE = 44100

# ---------------------------------------------------------------------------
# Fonts (Windows) — resolved with graceful fallback so the pipeline never
# hard-crashes on a machine with a different font set.
# ---------------------------------------------------------------------------
_FONT_DIR = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
_TITLE_CANDIDATES = ["seguibl.ttf", "ariblk.ttf", "segoeuib.ttf", "arialbd.ttf"]
_BODY_CANDIDATES = ["segoeui.ttf", "arial.ttf", "calibri.ttf"]
_BODY_BOLD_CANDIDATES = ["segoeuib.ttf", "arialbd.ttf", "calibrib.ttf"]


def _resolve(cands: list[str]) -> str | None:
    for name in cands:
        p = _FONT_DIR / name
        if p.exists():
            return str(p)
    return None


TITLE_FONT = _resolve(_TITLE_CANDIDATES)
BODY_FONT = _resolve(_BODY_CANDIDATES)
BODY_BOLD_FONT = _resolve(_BODY_BOLD_CANDIDATES)

# ---------------------------------------------------------------------------
# Brand / palette
# ---------------------------------------------------------------------------
INK = (235, 244, 255)            # near-white text
INK_DIM = (150, 178, 214)        # muted subtitle text
BRAND = "noamayar"
COURSE_TAG = "BIU · AI-Agents · EX06 · group noamayar"
