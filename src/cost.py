"""Token & cost accounting — the mandatory transparency deliverable.

Lecture 9 requires stating which LLM was used, estimating token consumption,
and deriving a monetary cost. We split the project into two cost domains:

  1. Content generation (the *Vibe Coding* itself): the screenplay, scene JSON,
     song lyrics, narration script, prompts, and the Python/Remotion code were
     produced with Claude Code running **Claude Opus 4.8**. We estimate the
     session's token usage and price it.
  2. Production (render): synthesis of music, SFX, voice dubbing, frames, and
     the MP4 mux all run locally in Python — **$0**, no tokens, no network.

Prices are public list prices per 1M tokens (USD), captured 2026-06; see
PRICE_TABLE. Adjust the estimate inputs in ESTIMATE to match your own run.
"""
from __future__ import annotations

from dataclasses import dataclass

# USD per 1,000,000 tokens (input, output)
PRICE_TABLE = {
    "claude-opus-4-8": (5.00, 25.00),
    "claude-sonnet-4-6": (3.00, 15.00),
    "claude-haiku-4-5": (1.00, 5.00),
}


@dataclass
class LineItem:
    label: str
    model: str
    input_tokens: int
    output_tokens: int

    @property
    def cost_usd(self) -> float:
        pin, pout = PRICE_TABLE[self.model]
        return self.input_tokens / 1e6 * pin + self.output_tokens / 1e6 * pout


# Honest estimate of *this* build, done with Claude Code (Opus 4.8). Reading
# the lecture PDFs + feedback dominated input tokens; the generated code,
# JSON, screenplay, lyrics and docs dominate output. These are estimates,
# clearly labelled as such in the README.
ESTIMATE = [
    LineItem("Research: read lectures + feedback (context)", "claude-opus-4-8", 480_000, 14_000),
    LineItem("Generate screenplay + scenes.json + lyrics", "claude-opus-4-8", 30_000, 12_000),
    LineItem("Generate Python pipeline + Remotion + Skill", "claude-opus-4-8", 40_000, 26_000),
    LineItem("Generate docs (PRD/PLAN/TODO/README/prompts)", "claude-opus-4-8", 35_000, 22_000),
]


def total_tokens(items=ESTIMATE) -> tuple[int, int]:
    return sum(i.input_tokens for i in items), sum(i.output_tokens for i in items)


def total_cost(items=ESTIMATE) -> float:
    return sum(i.cost_usd for i in items)


def markdown_table(items=ESTIMATE) -> str:
    rows = ["| Stage | Model | Input tok | Output tok | Cost (USD) |",
            "|---|---|--:|--:|--:|"]
    for i in items:
        rows.append(f"| {i.label} | `{i.model}` | {i.input_tokens:,} | "
                    f"{i.output_tokens:,} | ${i.cost_usd:,.2f} |")
    tin, tout = total_tokens(items)
    rows.append(f"| **Content generation total** | — | **{tin:,}** | **{tout:,}** | "
                f"**${total_cost(items):,.2f}** |")
    rows.append("| Production: music + SFX + voice + render | local Python | 0 | 0 | **$0.00** |")
    rows.append(f"| **Grand total** | — | {tin:,} | {tout:,} | **${total_cost(items):,.2f}** |")
    return "\n".join(rows)


if __name__ == "__main__":
    tin, tout = total_tokens()
    print(f"~{tin:,} input + {tout:,} output tokens; est. ${total_cost():,.2f} (content)")
    print(markdown_table())
