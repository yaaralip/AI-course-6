"""EXP-01 — Does each scene's narration fit its on-screen duration?

Synthesises the voice-over for every scene with the offline SAPI5 engine,
measures the real spoken duration, and compares it to the scene length defined
in scenes.json (with a 0.4s lead-in). This is the experiment that originally
caught two over-long scenes and drove the timing fix.
"""
from __future__ import annotations

import _common as C
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src import config, narration, scene_model

LEAD = 0.4


def run():
    sb = scene_model.load()
    rows = []
    for s in sb.scenes:
        wav = config.STEMS_DIR / f"exp01_{s.id}.wav"
        dur, voice = narration.synth_line(s.narration, wav)
        need = dur + LEAD
        rows.append({
            "scene": s.id, "words": len(s.narration.split()),
            "narration_s": round(dur, 2), "scene_s": round(s.duration, 2),
            "headroom_s": round(s.duration - need, 2),
            "fits": s.duration >= need,
        })
    C.write_csv("exp_01_scene_timing.csv", rows)

    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=120)
    x = range(len(rows))
    ax.bar([i - 0.2 for i in x], [r["scene_s"] for r in rows], width=0.4,
           label="scene duration", color="#4da3ff")
    ax.bar([i + 0.2 for i in x], [r["narration_s"] for r in rows], width=0.4,
           label="narration", color="#5ce1e6")
    ax.set_xticks(list(x)); ax.set_xticklabels([r["scene"] for r in rows], rotation=30, ha="right")
    ax.set_ylabel("seconds", color="#96b2d6")
    ax.legend(facecolor="#10294f", labelcolor="#ebf4ff")
    C.style_ax(ax, fig, "EXP-01 — narration fit per scene")
    fig.tight_layout(); fig.savefig(C.OUT / "exp_01_scene_timing.png"); plt.close(fig)

    bad = [r["scene"] for r in rows if not r["fits"]]
    print(f"EXP-01: {len(rows)} scenes, voice={config.STEMS_DIR.name} · "
          f"{'ALL FIT ✓' if not bad else 'OVERFLOW: ' + ', '.join(bad)}")
    return rows


if __name__ == "__main__":
    run()
