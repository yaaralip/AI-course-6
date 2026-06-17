import numpy as np

from src import frames, scene_model


def test_easing_bounds():
    assert frames.ease_out_cubic(0) == 0
    assert abs(frames.ease_out_cubic(1) - 1) < 1e-9
    assert frames.clamp01(-5) == 0 and frames.clamp01(5) == 1


def test_render_scene_frame_shape_and_type():
    sb = scene_model.load()
    s = sb.scenes[0]
    img = frames.render_scene_frame(s, 0, 30, 0.0, sb.meta)
    assert img.size == (sb.meta.width, sb.meta.height)
    arr = np.asarray(img)
    assert arr.shape == (sb.meta.height, sb.meta.width, 3)
    assert arr.dtype == np.uint8
    # not a blank frame — text + motif drawn
    assert arr.std() > 5


def test_frame_bytes_length():
    sb = scene_model.load()
    img = frames.render_scene_frame(sb.scenes[-1], 5, 30, 1.0, sb.meta)
    b = frames.frame_to_rgb_bytes(img)
    assert len(b) == sb.meta.width * sb.meta.height * 3
