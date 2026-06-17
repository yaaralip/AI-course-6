"""Run all three experiments and print a one-line summary of each."""
from __future__ import annotations

import _common  # noqa: F401  (sets sys.path)
import exp_01_scene_timing
import exp_02_injection_detection
import exp_03_text_legibility


def main():
    print("=" * 60)
    exp_01_scene_timing.run()
    exp_02_injection_detection.run()
    exp_03_text_legibility.run()
    print("=" * 60)
    print("CSVs + PNGs written to output/")


if __name__ == "__main__":
    main()
