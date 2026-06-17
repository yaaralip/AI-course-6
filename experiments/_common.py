"""Shared helpers for experiments — paths + a dark plotting style."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

# Windows consoles default to cp1252 — force UTF-8 so ✓/→ in summaries print.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def write_csv(name: str, rows: list[dict]) -> Path:
    p = OUT / name
    if rows:
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    return p


def style_ax(ax, fig, title: str):
    ax.set_facecolor("#0a1f44")
    fig.patch.set_facecolor("#06122e")
    ax.set_title(title, color="#ebf4ff")
    ax.tick_params(colors="#96b2d6")
    for sp in ax.spines.values():
        sp.set_color("#27406e")
    if ax.get_legend():
        ax.get_legend().get_frame().set_facecolor("#10294f")
