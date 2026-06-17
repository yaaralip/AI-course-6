"""Voice dubbing via the offline Windows speech engine (SAPI5).

We drive SAPI5 through pywin32 (``win32com``) and write each scene's narration
to a WAV file. This is genuine text-to-speech voice dubbing that runs fully
offline at $0 — no cloud TTS, no API key. Voices available on this machine are
English only (David/Zira/Hazel), which is why the on-screen narration is in
English; see README "Language note".
"""
from __future__ import annotations

import contextlib
from pathlib import Path

import numpy as np

from . import audio, config

# SAPI SpFileStream open flag: SSFMCreateForWrite = 3
_SSFM_CREATE_FOR_WRITE = 3
# Prefer a clear US female voice; fall back to whatever exists.
_VOICE_PREFERENCE = ["Zira", "David", "Hazel"]


def available_voices() -> list[str]:
    import win32com.client as win32
    sp = win32.Dispatch("SAPI.SpVoice")
    return [v.GetAttribute("Name") for v in sp.GetVoices()]


def _select_voice(sp, voices) -> str:
    names = [v.GetAttribute("Name") for v in voices]
    for pref in _VOICE_PREFERENCE:
        for i, nm in enumerate(names):
            if pref.lower() in nm.lower():
                sp.Voice = voices.Item(i)
                return nm
    return names[0] if names else "default"


def synth_line(text: str, out_wav: str | Path, rate: int = 0) -> tuple[float, str]:
    """Speak ``text`` to a WAV file. Returns (duration_seconds, voice_name)."""
    import win32com.client as win32
    sp = win32.Dispatch("SAPI.SpVoice")
    voice_name = _select_voice(sp, sp.GetVoices())
    sp.Rate = rate
    fs = win32.Dispatch("SAPI.SpFileStream")
    fs.Open(str(out_wav), _SSFM_CREATE_FOR_WRITE)
    sp.AudioOutputStream = fs
    sp.Speak(text)
    fs.Close()
    data, sr = audio.read_wav(out_wav)
    return data.size / sr, voice_name


def render_narration_track(scenes, total_dur: float, sr: int = config.SAMPLE_RATE):
    """Build one full-length narration track, each scene's line placed at the
    scene's start time. Returns (track, report) where report lists per-scene
    timing used by experiment EXP-01 (does the narration fit the scene?)."""
    track = np.zeros(int(total_dur * sr))
    report = []
    t0 = 0.0
    voice_used = "n/a"
    for s in scenes:
        wav_path = config.STEMS_DIR / f"vo_{s.id}.wav"
        dur, voice_used = synth_line(s.narration, wav_path)
        data, file_sr = audio.read_wav(wav_path)
        data = audio.resample(data, file_sr, sr)
        # small lead-in so VO doesn't start exactly on the cut
        start = t0 + 0.4
        i = int(start * sr)
        j = min(track.size, i + data.size)
        if i < track.size:
            track[i:j] += 0.95 * data[: j - i]
        report.append({
            "scene": s.id,
            "scene_duration": round(s.duration, 2),
            "narration_duration": round(dur, 2),
            "fits": dur + 0.4 <= s.duration,
            "headroom": round(s.duration - (dur + 0.4), 2),
            "words": len(s.narration.split()),
        })
        t0 += s.duration
    return track, {"voice": voice_used, "lines": report}


if __name__ == "__main__":
    with contextlib.suppress(Exception):
        print("voices:", available_voices())
    d, v = synth_line("noamayar. From intent to impact.",
                      config.STEMS_DIR / "vo_demo.wav")
    print(f"demo line: {d:.2f}s via {v}")
