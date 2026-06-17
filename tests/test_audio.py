import numpy as np

from src import audio


def test_note_to_freq_a4():
    assert abs(audio.note_to_freq("A4") - 440.0) < 0.01


def test_note_to_freq_c3():
    assert abs(audio.note_to_freq("C3") - 130.81) < 0.5


def test_wav_roundtrip(tmp_path):
    sr = 44100
    x = 0.5 * np.sin(2 * np.pi * 440 * np.arange(sr) / sr)
    p = tmp_path / "t.wav"
    audio.write_wav(p, x, sr)
    y, got_sr = audio.read_wav(p)
    assert got_sr == sr
    assert y.size == x.size
    assert np.max(np.abs(y - x)) < 1e-3            # 16-bit quantization tolerance


def test_resample_changes_length():
    x = np.sin(np.linspace(0, 1, 22050))
    y = audio.resample(x, 22050, 44100)
    assert abs(y.size - 44100) <= 1


def test_sfx_are_finite_and_bounded():
    for name in ("whoosh", "rumble", "tick", "chime", "ding", "blip", "rise"):
        s = audio.sfx(name)
        assert s.size > 0
        assert np.all(np.isfinite(s))
        assert np.max(np.abs(s)) <= 1.01


def test_normalize_no_clip():
    x = np.random.default_rng(0).standard_normal(1000) * 5
    y = audio.normalize(x, target_dbfs=-1.5)
    assert np.max(np.abs(y)) <= 1.0


def test_music_bed_length_matches_duration():
    music = audio.synth_music(10.0)
    assert abs(music.size - 10.0 * audio.SR) < audio.SR  # within 1s
    assert np.all(np.isfinite(music))
