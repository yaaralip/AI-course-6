import json

import pytest

from src import scene_model


def test_loads_and_validates():
    sb = scene_model.load()
    assert len(sb.scenes) >= 5
    assert sb.meta.fps > 0
    assert sb.total_duration > 30          # a ~60s promo
    assert sb.total_frames == sum(round(s.duration * sb.meta.fps) for s in sb.scenes)


def test_scene_ids_unique():
    sb = scene_model.load()
    ids = [s.id for s in sb.scenes]
    assert len(ids) == len(set(ids))


def test_every_scene_has_narration_and_valid_colors():
    sb = scene_model.load()
    for s in sb.scenes:
        assert s.narration.strip()
        for hexcol in (*s.bg, s.accent):
            assert hexcol.startswith("#") and len(hexcol) == 7


def test_bad_color_rejected(tmp_path):
    raw = json.loads(scene_model.config.SCENES_JSON.read_text(encoding="utf-8"))
    raw["scenes"][0]["accent"] = "blue"            # invalid
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError):
        scene_model.load(bad)


def test_bad_anim_rejected(tmp_path):
    raw = json.loads(scene_model.config.SCENES_JSON.read_text(encoding="utf-8"))
    raw["scenes"][0]["anim"] = "explode"
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ValueError):
        scene_model.load(bad)


def test_hex_to_rgb():
    assert scene_model.hex_to_rgb("#0a1f44") == (10, 31, 68)
