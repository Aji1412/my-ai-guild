#!/usr/bin/env python3
"""Makarov Anti-Algorithm Idea Seed Roller (0-token deterministic inspiration).

Inspired by `mankidev/antialgorithm` `scripts/seed.py`. Rolls a concrete starting
combination (verb, constraint, scale, tension, mundane anchor, setting) while
skipping recently rolled values so brainstorming never repeats safe AI clichés.

Usage:
    python3 scripts/makarov/idea_seed.py
    python3 scripts/makarov/idea_seed.py --count 3 --no-log
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
from pathlib import Path

AXES: dict[str, list[str]] = {
    "verb": [
        "repair", "smuggle", "delay", "decode", "barter", "preserve",
        "repurpose", "eavesdrop", "forgive", "calibrate", "archive", "sabotage",
    ],
    "constraint": [
        "one-button input only",
        "zero spoken dialogue",
        "battery/resource drains every move",
        "must fit on a single screen",
        "actions leave permanent marks",
        "works only with two mismatched tools",
        "timer resets when you hesitate",
        "hidden state revealed only by sound",
    ],
    "scale": [
        "a single kitchen counter",
        "a two-stop night train",
        "a cramped boarding-house hallway",
        "one rain-soaked street corner",
        "a small radio repair desk",
        "a forgotten school rooftop",
    ],
    "pressure": [
        "before the last bus leaves",
        "while someone sleeps in the next room",
        "before the borrowed gear breaks",
        "during a 5-minute power outage",
        "before the morning inspection",
        "while keeping a secret promise",
    ],
    "mundane_anchor": [
        "a cracked ceramic mug",
        "a taped-up cassette player",
        "an overdue library slip",
        "a lukewarm thermos of tea",
        "a bent brass house key",
        "a half-erased chalkboard schedule",
        "a mismatched pair of sandals",
        "an old receipt folded as a bookmark",
    ],
}


def state_file() -> Path:
    base = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local" / "state"))
    return base / "fairy-tail" / "antialgorithm_history.jsonl"


def load_recent(path: Path, limit: int = 8) -> list[dict[str, str]]:
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()[-limit:]
    out: list[dict[str, str]] = []
    for ln in lines:
        try:
            out.append(json.loads(ln))
        except json.JSONDecodeError:
            continue
    return out


def roll_one(recent: list[dict[str, str]]) -> dict[str, str]:
    picked: dict[str, str] = {}
    for axis, options in AXES.items():
        used = {item.get(axis) for item in recent[-4:]}
        pool = [opt for opt in options if opt not in used] or options
        picked[axis] = secrets.choice(pool)
    return picked


def main() -> None:
    parser = argparse.ArgumentParser(description="Roll non-cliché brainstorming seeds for Makarov.")
    parser.add_argument("--count", type=int, default=1, help="Number of seeds to roll (default: 1).")
    parser.add_argument("--no-log", action="store_true", help="Do not save rolled seeds to local state.")
    args = parser.parse_args()

    hist_path = state_file()
    recent = load_recent(hist_path)

    for idx in range(1, max(1, args.count) + 1):
        seed = roll_one(recent)
        recent.append(seed)
        print(f"Seed #{idx}:")
        for k, v in seed.items():
            print(f"  {k:<15}: {v}")
        if not args.no_log:
            hist_path.parent.mkdir(parents=True, exist_ok=True)
            with hist_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(seed) + "\n")


if __name__ == "__main__":
    main()
