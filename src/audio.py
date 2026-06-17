"""Soundtrack engine — *fully synthesized in Python* from music_spec.json.

No external music service (no Suno, no library of samples). Every sound here
is generated from first principles with numpy: additive/subtractive synthesis
with ADSR envelopes for the musical bed, and shaped noise / FM for the sound
effects. This makes the soundtrack 100% reproducible from the JSON spec and
costs $0 — see README, section "How the soundtrack was produced".
"""
from __future__ import annotations

import json
import wave
from pathlib import Path

import numpy as np

from . import config

SR = config.SAMPLE_RATE
_NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


# --------------------------------------------------------------------------- #
#  WAV I/O + helpers
# --------------------------------------------------------------------------- #
def write_wav(path: str | Path, samples: np.ndarray, sr: int = SR) -> Path:
    """Write a mono float array in [-1, 1] to a 16-bit PCM WAV."""
    path = Path(path)
    x = np.clip(samples, -1.0, 1.0)
    pcm = (x * 32767.0).astype(np.int16)
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path


def read_wav(path: str | Path) -> tuple[np.ndarray, int]:
    """Read a WAV (any sampwidth/channels) into a mono float array."""
    with wave.open(str(path), "rb") as w:
        n, sw, ch, sr = w.getnframes(), w.getsampwidth(), w.getnchannels(), w.getframerate()
        raw = w.readframes(n)
    dtype = {1: np.uint8, 2: np.int16, 4: np.int32}[sw]
    data = np.frombuffer(raw, dtype=dtype).astype(np.float64)
    if sw == 1:           # unsigned 8-bit -> center
        data = (data - 128.0) / 128.0
    else:
        data /= float(np.iinfo(dtype).max)
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def resample(x: np.ndarray, sr_from: int, sr_to: int = SR) -> np.ndarray:
    if sr_from == sr_to or x.size == 0:
        return x
    n_to = int(round(x.size * sr_to / sr_from))
    xp = np.linspace(0.0, 1.0, x.size, endpoint=False)
    fp = np.linspace(0.0, 1.0, n_to, endpoint=False)
    return np.interp(fp, xp, x)


def note_to_freq(note: str) -> float:
    name = note[:-1]
    octave = int(note[-1])
    semitone = _NOTE[name[0]] + (1 if name.endswith("#") else -1 if name.endswith("b") else 0)
    midi = (octave + 1) * 12 + semitone
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


def adsr(n: int, a=0.01, d=0.1, s=0.7, r=0.2, sr: int = SR) -> np.ndarray:
    """Attack/Decay/Sustain/Release envelope of length n samples."""
    na, nd, nr = int(a * sr), int(d * sr), int(r * sr)
    ns = max(0, n - na - nd - nr)
    env = np.concatenate([
        np.linspace(0, 1, na, endpoint=False) if na else np.array([]),
        np.linspace(1, s, nd, endpoint=False) if nd else np.array([]),
        np.full(ns, s),
        np.linspace(s, 0, nr) if nr else np.array([]),
    ])
    if env.size < n:
        env = np.concatenate([env, np.full(n - env.size, env[-1] if env.size else 0.0)])
    return env[:n]


def _osc(freq: float, n: int, wave_kind: str, sr: int = SR) -> np.ndarray:
    t = np.arange(n) / sr
    ph = 2 * np.pi * freq * t
    if wave_kind == "sine":
        return np.sin(ph)
    if wave_kind == "triangle":
        return 2 / np.pi * np.arcsin(np.sin(ph))
    if wave_kind == "saw":
        return 2 * (t * freq - np.floor(0.5 + t * freq))
    if wave_kind == "square":
        return np.sign(np.sin(ph))
    if wave_kind == "fm-bell":            # simple FM bell
        return np.sin(ph + 3.0 * np.sin(2 * np.pi * freq * 2.0 * t))
    return np.sin(ph)


# --------------------------------------------------------------------------- #
#  Sound effects (all coded)
# --------------------------------------------------------------------------- #
def _env_exp(n: int, k: float = 5.0) -> np.ndarray:
    return np.exp(-k * np.linspace(0, 1, n))


def sfx(name: str, sr: int = SR) -> np.ndarray:
    rng = np.random.default_rng(abs(hash(name)) % (2**32))
    if name == "whoosh":
        n = int(0.55 * sr)
        noise = rng.standard_normal(n)
        # one-pole low-pass that opens then closes -> "swish"
        env = np.sin(np.linspace(0, np.pi, n)) ** 2
        y = np.cumsum(noise) / 40.0
        return 0.5 * np.tanh(y) * env
    if name == "rumble":
        n = int(1.4 * sr)
        return 0.6 * _osc(48, n, "sine") * np.sin(np.linspace(0, np.pi, n))
    if name == "tick":
        n = int(0.05 * sr)
        return 0.5 * _osc(2200, n, "sine") * _env_exp(n, 30)
    if name == "chime":
        n = int(0.9 * sr)
        y = (_osc(880, n, "fm-bell") + 0.5 * _osc(1320, n, "sine"))
        return 0.45 * y * _env_exp(n, 4)
    if name == "ding":
        n = int(0.5 * sr)
        return 0.45 * _osc(1568, n, "fm-bell") * _env_exp(n, 6)
    if name == "blip":
        n = int(0.12 * sr)
        return 0.4 * _osc(990, n, "square") * _env_exp(n, 12)
    if name == "rise":
        n = int(1.3 * sr)
        t = np.linspace(0, 1, n)
        sweep = np.sin(2 * np.pi * (200 + 900 * t**2) * t)
        return 0.4 * sweep * (t ** 1.5)
    # unknown effect -> silence (length 1)
    return np.zeros(1)


# --------------------------------------------------------------------------- #
#  Musical bed synthesised from music_spec.json
# --------------------------------------------------------------------------- #
def synth_music(total_dur: float, spec_path: str | Path = config.MUSIC_SPEC_JSON,
                sr: int = SR) -> np.ndarray:
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    bpm = spec["bpm"]
    beat = 60.0 / bpm
    bar = beat * 4
    prog = spec["chord_progression"]
    mix = spec["mix"]
    motif = spec["hook_motif_semitones"]

    n_total = int(total_dur * sr)
    pad = np.zeros(n_total)
    bass = np.zeros(n_total)
    lead = np.zeros(n_total)

    def place(buf, start_s, sig):
        i = int(start_s * sr)
        j = min(n_total, i + sig.size)
        if i < n_total:
            buf[i:j] += sig[: j - i]

    # walk the progression on a loop until we cover total_dur
    t = 0.0
    chord_idx = 0
    lead_octave_root = "C5"
    while t < total_dur:
        chord = prog[chord_idx % len(prog)]
        dur = chord["bars"] * bar
        notes = chord["notes"]

        # PAD: sustained chord (sine + a little saw), slow attack
        for nn in notes:
            f = note_to_freq(nn)
            seg_n = int(dur * sr)
            tone = 0.7 * _osc(f, seg_n, "sine") + 0.3 * _osc(f, seg_n, "saw")
            tone *= adsr(seg_n, a=0.25, d=0.2, s=0.85, r=0.4)
            place(pad, t, mix["pad_gain"] / len(notes) * tone)

        # BASS: root on each beat
        root = notes[0]
        fb = note_to_freq(root)
        for b in range(int(dur / beat)):
            seg_n = int(beat * 0.9 * sr)
            tone = _osc(fb, seg_n, "triangle") * adsr(seg_n, a=0.005, d=0.08, s=0.3, r=0.05)
            place(bass, t + b * beat, mix["bass_gain"] * tone)

        # LEAD: arpeggiated hook motif (eighth notes), only after the 16s intro
        if t >= 16.0:
            base_f = note_to_freq(lead_octave_root)
            step = beat / 2.0
            for k, semi in enumerate(motif):
                f = base_f * 2 ** (semi / 12.0)
                seg_n = int(step * 0.9 * sr)
                tone = (0.6 * _osc(f, seg_n, "square") + 0.4 * _osc(f, seg_n, "sine"))
                tone *= adsr(seg_n, a=0.005, d=0.06, s=0.4, r=0.06)
                place(lead, t + k * step, mix["lead_gain"] * tone)

        t += dur
        chord_idx += 1

    bed = pad + bass + lead

    # energy curve: gentle global fade-in (≤2s) and final swell+fade (≤3s),
    # clamped to the clip length so short clips don't overrun the buffer.
    fin = min(int(2.0 * sr), n_total)
    if fin:
        bed[:fin] *= np.linspace(0, 1, fin)
    tail = min(int(3.0 * sr), n_total)
    if tail:
        swell = np.concatenate([np.linspace(1.0, 1.25, tail // 2),
                                np.linspace(1.25, 0.0, tail - tail // 2)])
        bed[-tail:] *= swell
    return bed


def normalize(x: np.ndarray, target_dbfs: float = -1.5) -> np.ndarray:
    peak = np.max(np.abs(x)) or 1.0
    target = 10 ** (target_dbfs / 20.0)
    y = x * (target / peak)
    return np.tanh(y * 0.9) / np.tanh(0.9)  # gentle soft-clip safety


if __name__ == "__main__":
    music = synth_music(60.0)
    write_wav(config.STEMS_DIR / "music_bed.wav", normalize(music, -3.0))
    for nm in ("whoosh", "rumble", "tick", "chime", "ding", "blip", "rise"):
        write_wav(config.STEMS_DIR / f"sfx_{nm}.wav", normalize(sfx(nm), -3.0))
    print("wrote music_bed.wav + 7 sfx stems to", config.STEMS_DIR)
