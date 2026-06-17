"""Render orchestrator — turns scenes.json into the final MP4 + proof artifacts.

Pipeline (all local, $0, no Node, no system ffmpeg):
    scenes.json
        ├─ narration.py  → per-scene VO track (SAPI5)           ─┐
        ├─ audio.py      → music bed (numpy) + SFX placed on cue ─┼─ mix → master.wav
        ├─ frames.py     → 1 RGB frame per video frame (Pillow)  ─┘        │
        └─ imageio-ffmpeg writer → silent H.264 mp4  ── ffmpeg mux ─────────┘→ noamayar_promo.mp4
"""
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image

from . import audio, config, frames, scene_model


def _build_master_audio(sb) -> dict:
    sr = config.SAMPLE_RATE
    total = sb.total_duration

    music = audio.synth_music(total)                       # already gain-staged
    narr_track, narr_report = None, None
    try:
        from . import narration
        narr_track, narr_report = narration.render_narration_track(sb.scenes, total, sr)
    except Exception as e:                                  # never let TTS break the render
        narr_track = np.zeros(int(total * sr))
        narr_report = {"voice": f"unavailable ({e})", "lines": []}

    # SFX track: place each scene's cues at scene_offset + sfx.at
    sfx_track = np.zeros(int(total * sr))
    t0 = 0.0
    for s in sb.scenes:
        for fx in s.sfx:
            sig = audio.sfx(fx.name)
            i = int((t0 + fx.at) * sr)
            j = min(sfx_track.size, i + sig.size)
            if i < sfx_track.size:
                sfx_track[i:j] += 0.6 * sig[: j - i]
        t0 += s.duration

    n = min(music.size, narr_track.size, sfx_track.size)
    master = music[:n] + narr_track[:n] + sfx_track[:n]
    master = audio.normalize(master, target_dbfs=-1.5)
    audio.write_wav(config.MASTER_WAV, master, sr)

    # proof: waveform image
    _save_waveform(master, sr)
    return {"narration": narr_report, "duration": total,
            "master_wav": str(config.MASTER_WAV)}


def _save_waveform(master: np.ndarray, sr: int) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        t = np.arange(master.size) / sr
        fig, ax = plt.subplots(figsize=(11, 2.6), dpi=120)
        ax.plot(t, master, lw=0.4, color="#4da3ff")
        ax.set_facecolor("#0a1f44")
        fig.patch.set_facecolor("#06122e")
        ax.set_xlim(0, t[-1]); ax.set_ylim(-1, 1)
        ax.set_title("noamayar promo — master soundtrack (music + voice + SFX)",
                     color="#ebf4ff")
        ax.tick_params(colors="#96b2d6"); ax.set_xlabel("seconds", color="#96b2d6")
        for sp in ax.spines.values():
            sp.set_color("#27406e")
        fig.tight_layout()
        fig.savefig(config.SCREENSHOTS_DIR / "soundtrack_waveform.png")
        plt.close(fig)
    except Exception:
        pass


def _contact_sheet(thumbs: list[Image.Image]) -> None:
    if not thumbs:
        return
    cols = 2
    rows = (len(thumbs) + cols - 1) // cols
    tw, th = thumbs[0].size
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12),
                      (6, 18, 46))
    for idx, im in enumerate(thumbs):
        r, c = divmod(idx, cols)
        sheet.paste(im, (12 + c * (tw + 12), 12 + r * (th + 12)))
    sheet.save(config.SCREENSHOTS_DIR / "scene_contact_sheet.png")


def render(verbose: bool = True) -> dict:
    sb = scene_model.load()
    fps, W, H = sb.meta.fps, sb.meta.width, sb.meta.height
    if verbose:
        print(f"[render] {len(sb.scenes)} scenes · {sb.total_duration:.1f}s · "
              f"{sb.total_frames} frames @ {fps}fps · {W}x{H}")

    audio_report = _build_master_audio(sb)
    if verbose:
        print(f"[audio]  master mix written · voice: {audio_report['narration']['voice']}")

    # ---- video stream ----
    silent = config.OUTPUT_DIR / "_video_silent.mp4"
    writer = imageio_ffmpeg.write_frames(
        str(silent), (W, H), fps=fps, codec="libx264", quality=8,
        pix_fmt_in="rgb24", pix_fmt_out="yuv420p")
    writer.send(None)

    t_start = time.perf_counter()
    g_total = sb.total_frames
    g_idx = 0
    thumbs: list[Image.Image] = []
    for s in sb.scenes:
        n = round(s.duration * fps)
        mid = n // 2
        for i in range(n):
            img = frames.render_scene_frame(s, i, n, g_idx / max(1, g_total - 1), sb.meta)
            writer.send(frames.frame_to_rgb_bytes(img))
            if i == mid:
                img.save(config.FRAMES_DIR / f"{s.id}.png")
                thumbs.append(img.resize((W // 3, H // 3)))
            g_idx += 1
        if verbose:
            print(f"[frame]  {s.id:14s} {n:4d} frames")
    writer.close()
    render_s = time.perf_counter() - t_start

    _contact_sheet(thumbs)

    # ---- mux audio + video ----
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [ff, "-y", "-i", str(silent), "-i", str(config.MASTER_WAV),
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
           str(config.FINAL_MP4)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("ffmpeg mux failed:\n" + r.stderr[-1500:])
    silent.unlink(missing_ok=True)

    size = config.FINAL_MP4.stat().st_size
    report = {
        "mp4": str(config.FINAL_MP4),
        "size_bytes": size,
        "size_mb": round(size / 1e6, 2),
        "duration_s": round(sb.total_duration, 2),
        "frames": g_total,
        "fps": fps,
        "resolution": f"{W}x{H}",
        "render_seconds": round(render_s, 1),
        "render_fps": round(g_total / render_s, 1) if render_s else None,
        "voice": audio_report["narration"]["voice"],
        "narration": audio_report["narration"]["lines"],
    }
    (config.OUTPUT_DIR / "render_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8")
    if verbose:
        print(f"[done]   {report['mp4']}  ({report['size_mb']} MB, "
              f"{report['duration_s']}s, rendered in {report['render_seconds']}s "
              f"= {report['render_fps']} fps)")
    return report


if __name__ == "__main__":
    render()
