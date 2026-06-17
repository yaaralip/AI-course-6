"""Narration tests — skipped automatically if the SAPI5 voice engine is absent
(e.g. on a non-Windows CI runner)."""
import numpy as np
import pytest

from src import config, narration, scene_model


def _sapi_available() -> bool:
    try:
        return bool(narration.available_voices())
    except Exception:
        return False


pytestmark = pytest.mark.skipif(not _sapi_available(), reason="no SAPI5 voice engine")


def test_synth_line_produces_audio(tmp_path):
    dur, voice = narration.synth_line("Testing voice dubbing.", tmp_path / "t.wav")
    assert dur > 0.2
    assert isinstance(voice, str) and voice
    data, sr = narration.audio.read_wav(tmp_path / "t.wav")
    assert sr > 0 and data.size > 0


def test_render_narration_track_report():
    sb = scene_model.load()
    track, report = narration.render_narration_track(sb.scenes, sb.total_duration)
    assert track.size == int(sb.total_duration * config.SAMPLE_RATE)
    assert np.all(np.isfinite(track))
    assert len(report["lines"]) == len(sb.scenes)
    # every scene's narration should fit after the timing fix
    assert all(line["fits"] for line in report["lines"]), \
        [l["scene"] for l in report["lines"] if not l["fits"]]
