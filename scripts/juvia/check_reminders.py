#!/usr/bin/env python3
"""Juvia Deterministic Reminder & .ics Calendar Exporter (0-token local utility).

Checks `schedule/competitions.json` for upcoming deadlines (H-1 by default) and
optionally exports a standard `.ics` calendar file with built-in H-1 (24h) VALARM triggers
for Google Calendar / Apple Calendar / mobile sync.

Usage:
    python3 scripts/juvia/check_reminders.py
    python3 scripts/juvia/check_reminders.py --days 1 --export-ics schedule/fairy_tail_events.ics
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Juvia H-1 competition reminder checker & .ics exporter.")
    parser.add_argument(
        "--file",
        default="schedule/competitions.json",
        help="Path to competitions JSON file (default: schedule/competitions.json).",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=1,
        help="Alert window in days before deadline (default: 1 for H-1).",
    )
    parser.add_argument(
        "--export-ics",
        default="",
        help="Optional output path for .ics calendar file with H-1 VALARM.",
    )
    return parser.parse_args()


def to_ics_dt(dt: datetime) -> str:
    return dt.strftime("%Y%m%dT%H%M%S")


def export_ics(competitions: list[dict], out_path: Path) -> None:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Fairy Tail Guild//Juvia Reminder//ID",
        "CALSCALE:GREGORIAN",
    ]
    now_stamp = to_ics_dt(datetime.now())
    for item in competitions:
        if item.get("status") == "completed":
            continue
        dl = datetime.fromisoformat(item["deadline"])
        start = dl - timedelta(hours=1)
        uid = f"{item.get('id', 'event')}@fairy-tail-guild"
        summary = f"[Fairy Tail] Deadline: {item['title']} (Lead: {item.get('leadMember', 'makarov')})"
        desc = " | ".join(item.get("checklist", []))
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{now_stamp}",
            f"DTSTART:{to_ics_dt(start)}",
            f"DTEND:{to_ics_dt(dl)}",
            f"SUMMARY:{summary}",
            f"DESCRIPTION:{desc}",
            "BEGIN:VALARM",
            "TRIGGER:-P1D",
            "ACTION:DISPLAY",
            f"DESCRIPTION:Reminder H-1 Juvia: {item['title']}",
            "END:VALARM",
            "END:VEVENT",
        ])
    lines.append("END:VCALENDAR")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")
    print(f"[juvia] Exported calendar with H-1 alarms -> {out_path}")


def main() -> None:
    args = parse_args()
    data_path = Path(args.file)
    if not data_path.exists():
        raise SystemExit(f"Error: schedule file not found: {data_path}")

    payload = json.loads(data_path.read_text(encoding="utf-8"))
    competitions = payload.get("competitions", [])
    now = datetime.now()

    print(f"[juvia] Check time: {now.strftime('%Y-%m-%d %H:%M')} | Window: H-{args.days}")
    alerts = 0
    for item in competitions:
        if item.get("status") == "completed":
            continue
        dl = datetime.fromisoformat(item["deadline"])
        delta_days = (dl.date() - now.date()).days
        if 0 <= delta_days <= args.days:
            alerts += 1
            tag = "H-0 (HARI INI!)" if delta_days == 0 else f"H-{delta_days}"
            print(f"  [!] {tag} | {item['title']} | Deadline: {item['deadline']} | Lead: {item.get('leadMember')}")
            for task in item.get("checklist", []):
                print(f"      - [ ] {task}")
        elif delta_days > args.days:
            print(f"  [OK] H-{delta_days} | {item['title']} | Deadline: {item['deadline']}")

    if alerts == 0:
        print(f"[juvia] Tidak ada deadline dalam H-{args.days}. Semua aman!")

    if args.export_ics:
        export_ics(competitions, Path(args.export_ics))


if __name__ == "__main__":
    main()
