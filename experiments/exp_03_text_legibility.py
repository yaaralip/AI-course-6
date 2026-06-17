"""EXP-03 — Is the on-screen text legible against each scene's background?

Computes the WCAG 2.1 contrast ratio between the title ink / subtitle ink and
each scene's mean background colour. Title is large text (AA threshold 3.0);
subtitle is smaller (AA threshold 4.5). This audits the *visual* output of the
agent the same way EXP-01 audits the audio output.
"""
from __future__ import annotations

import _common as C
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src import config, scene_model
from src.scene_model import hex_to_rgb


def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def _luminance(rgb):
    r, g, b = (_lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    l1, l2 = _luminance(fg), _luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def run():
    sb = scene_model.load()
    rows = []
    for s in sb.scenes:
        # mean background = midpoint of the two gradient stops
        a, b = hex_to_rgb(s.bg[0]), hex_to_rgb(s.bg[1])
        bg = tuple((x + y) / 2 for x, y in zip(a, b))
        title_c = contrast(config.INK, bg)
        sub_c = contrast(config.INK_DIM, bg)
        rows.append({
            "scene": s.id,
            "title_contrast": round(title_c, 2), "title_pass_AA": title_c >= 3.0,
            "subtitle_contrast": round(sub_c, 2), "subtitle_pass_AA": sub_c >= 4.5,
            "accent": s.accent,
        })
    C.write_csv("exp_03_text_legibility.csv", rows)

    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=120)
    x = range(len(rows))
    ax.bar([i - 0.2 for i in x], [r["title_contrast"] for r in rows], width=0.4,
           label="title vs bg", color="#5ce1e6")
    ax.bar([i + 0.2 for i in x], [r["subtitle_contrast"] for r in rows], width=0.4,
           label="subtitle vs bg", color="#9b8cff")
    ax.axhline(4.5, color="#ff6b6b", ls="--", lw=1, label="AA normal (4.5)")
    ax.axhline(3.0, color="#ffd166", ls=":", lw=1, label="AA large (3.0)")
    ax.set_xticks(list(x)); ax.set_xticklabels([r["scene"] for r in rows], rotation=30, ha="right")
    ax.set_ylabel("contrast ratio", color="#96b2d6")
    ax.legend(facecolor="#10294f", labelcolor="#ebf4ff", fontsize=8)
    C.style_ax(ax, fig, "EXP-03 — text legibility (WCAG contrast)")
    fig.tight_layout(); fig.savefig(C.OUT / "exp_03_text_legibility.png"); plt.close(fig)

    fails = [r["scene"] for r in rows if not (r["title_pass_AA"] and r["subtitle_pass_AA"])]
    print(f"EXP-03: {len(rows)} scenes · "
          f"{'all pass WCAG AA ✓' if not fails else 'below AA: ' + ', '.join(fails)}")
    return rows


if __name__ == "__main__":
    run()
