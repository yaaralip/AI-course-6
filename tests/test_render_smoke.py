"""End-to-end render smoke test on a tiny 2-scene storyboard, written to a
temp dir so it never touches the real output/. Exercises the full
frames → audio → imageio writer → ffmpeg mux path."""
import json

import pytest

from src import config, render

TINY = {
    "meta": {"title": "smoke", "product": "noamayar", "fps": 12,
             "width": 320, "height": 180, "aesthetic": "test", "language": "en",
             "version": "0"},
    "scenes": [
        {"id": "a", "act": "open", "type": "title", "duration": 1.0,
         "title": "Hello", "subtitle": "world", "bg": ["#06122e", "#0a1f44"],
         "accent": "#4da3ff", "anim": "slide_in", "motif": "spark",
         "narration": "Hi.", "sfx": [{"name": "chime", "at": 0.1}]},
        {"id": "b", "act": "close", "type": "cta", "duration": 1.0,
         "title": "Bye", "subtitle": "now", "bg": ["#05204a", "#0a1f44"],
         "accent": "#5ce1e6", "anim": "fade_out", "motif": "spark",
         "narration": "Bye.", "sfx": []},
    ],
}


@pytest.fixture
def tiny_project(tmp_path, monkeypatch):
    scenes = tmp_path / "scenes.json"
    scenes.write_text(json.dumps(TINY), encoding="utf-8")
    out = tmp_path / "output"; (out / "stems").mkdir(parents=True)
    (out / "frames").mkdir(); (tmp_path / "shots").mkdir()
    monkeypatch.setattr(config, "SCENES_JSON", scenes)
    monkeypatch.setattr(config, "OUTPUT_DIR", out)
    monkeypatch.setattr(config, "STEMS_DIR", out / "stems")
    monkeypatch.setattr(config, "FRAMES_DIR", out / "frames")
    monkeypatch.setattr(config, "SCREENSHOTS_DIR", tmp_path / "shots")
    monkeypatch.setattr(config, "FINAL_MP4", out / "smoke.mp4")
    monkeypatch.setattr(config, "MASTER_WAV", out / "stems" / "master.wav")
    return out


def test_full_render_pipeline(tiny_project):
    report = render.render(verbose=False)
    mp4 = tiny_project / "smoke.mp4"
    assert mp4.exists() and mp4.stat().st_size > 1000
    assert report["frames"] == 24          # 2 scenes * 1.0s * 12fps
    assert report["resolution"] == "320x180"
    assert (tiny_project / "frames" / "a.png").exists()
