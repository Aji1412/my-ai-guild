#!/usr/bin/env python3
"""Export Blender timeline markers and optional burn-in playblast proxy for manual DAW Sound Engineering.

Usage (Blender CLI):
    blender -b scene.blend -P 03-animasi-blender/scripts/export_sound_handoff.py -- \
        --out ./handoff --expected-fps 24 [--markers-only]

Outputs:
    - audio_cue_sheet.csv       (frame, SMPTE timecode, seconds, category, name)
    - reaper_markers.csv        (Reaper-compatible marker import CSV)
    - playblast_burnin_proxy.mp4 (viewport render with frame + SMPTE burn-in, unless --markers-only)
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import sys
from pathlib import Path

try:
    import bpy
except ImportError as exc:
    raise SystemExit("Error: run this script inside Blender (e.g. `blender -b file.blend -P export_sound_handoff.py`).") from exc

CATEGORY_PATTERN = re.compile(r"^\s*\[(FOLEY|SFX|AMB|BGM|VO)\]\s*(.*)$", re.IGNORECASE)
CATEGORY_COLORS = {
    "FOLEY": "0x22D3EE",
    "SFX": "0xFB7185",
    "AMB": "0x34D399",
    "BGM": "0xFBBF24",
    "VO": "0xA78BFA",
    "GEN": "0x94A3B8",
}


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Export Blender audio cue sheet, Reaper markers, and burn-in proxy.")
    parser.add_argument("--out", default="//sound_handoff", help="Output directory (supports Blender // relative path).")
    parser.add_argument("--expected-fps", type=float, default=24.0, help="Expected locked project FPS (default: 24).")
    parser.add_argument("--markers-only", action="store_true", help="Skip viewport playblast MP4 render.")
    return parser.parse_args(argv)


def frame_to_smpte(frame: int, fps_int: int) -> str:
    sign = "-" if frame < 0 else ""
    total = abs(frame)
    ff = total % fps_int
    total_sec = total // fps_int
    ss = total_sec % 60
    mm = (total_sec // 60) % 60
    hh = total_sec // 3600
    return f"{sign}{hh:02d}:{mm:02d}:{ss:02d}:{ff:02d}"


def parse_marker_name(raw_name: str) -> tuple[str, str]:
    match = CATEGORY_PATTERN.match(raw_name)
    if match:
        return match.group(1).upper(), match.group(2).strip() or raw_name.strip()
    return "GEN", raw_name.strip()


def export_markers(scene: bpy.types.Scene, out_dir: Path) -> int:
    fps = scene.render.fps / scene.render.fps_base
    fps_int = max(1, round(fps))
    markers = sorted(scene.timeline_markers, key=lambda m: (m.frame, m.name))

    cue_path = out_dir / "audio_cue_sheet.csv"
    reaper_path = out_dir / "reaper_markers.csv"

    with cue_path.open("w", newline="", encoding="utf-8") as cue_f, reaper_path.open(
        "w", newline="", encoding="utf-8"
    ) as reaper_f:
        cue_writer = csv.writer(cue_f)
        cue_writer.writerow(["index", "frame", "smpte_tc", "seconds", "category", "label", "raw_name"])

        reaper_writer = csv.writer(reaper_f)
        reaper_writer.writerow(["#", "Name", "Start", "End", "Length", "Color"])

        for idx, marker in enumerate(markers, start=1):
            rel_frame = marker.frame - scene.frame_start
            seconds = rel_frame / fps
            smpte = frame_to_smpte(rel_frame, fps_int)
            category, label = parse_marker_name(marker.name)
            color = CATEGORY_COLORS.get(category, CATEGORY_COLORS["GEN"])

            cue_writer.writerow([idx, marker.frame, smpte, f"{seconds:.3f}", category, label, marker.name])
            reaper_writer.writerow([f"M{idx}", f"[{category}] {label}", f"{seconds:.3f}", "", "", color])

    print(f"[handoff] Exported {len(markers)} markers -> {cue_path} & {reaper_path}")
    return len(markers)


def render_burnin_proxy(scene: bpy.types.Scene, out_dir: Path) -> None:
    render = scene.render
    proxy_path = out_dir / "playblast_burnin_proxy.mp4"

    # Snapshot render settings so the .blend file remains clean.
    prev = {
        "filepath": render.filepath,
        "file_format": render.image_settings.file_format,
        "ffmpeg_format": render.ffmpeg.format,
        "ffmpeg_codec": render.ffmpeg.codec,
        "use_stamp": render.use_stamp,
        "use_stamp_frame": render.use_stamp_frame,
        "use_stamp_time": render.use_stamp_time,
        "use_stamp_scene": render.use_stamp_scene,
        "use_stamp_camera": render.use_stamp_camera,
    }

    try:
        render.filepath = str(proxy_path)
        render.image_settings.file_format = "FFMPEG"
        render.ffmpeg.format = "MPEG4"
        render.ffmpeg.codec = "H264"
        render.use_stamp = True
        render.use_stamp_frame = True
        render.use_stamp_time = True
        render.use_stamp_scene = True
        render.use_stamp_camera = True

        bpy.ops.render.opengl(animation=True)
        print(f"[handoff] Rendered burn-in proxy -> {proxy_path}")
    except RuntimeError as exc:
        print(f"[handoff] Warning: OpenGL playblast skipped (headless/no GPU context): {exc}", file=sys.stderr)
    finally:
        render.filepath = prev["filepath"]
        render.image_settings.file_format = prev["file_format"]
        render.ffmpeg.format = prev["ffmpeg_format"]
        render.ffmpeg.codec = prev["ffmpeg_codec"]
        render.use_stamp = prev["use_stamp"]
        render.use_stamp_frame = prev["use_stamp_frame"]
        render.use_stamp_time = prev["use_stamp_time"]
        render.use_stamp_scene = prev["use_stamp_scene"]
        render.use_stamp_camera = prev["use_stamp_camera"]


def main() -> None:
    args = parse_args()
    scene = bpy.context.scene
    actual_fps = scene.render.fps / scene.render.fps_base

    if abs(actual_fps - args.expected_fps) > 0.01:
        print(
            f"[handoff] WARNING: Scene FPS is {actual_fps:.3f}, expected {args.expected_fps:.3f}. "
            "Lock FPS at frame 0 before final DAW handoff!",
            file=sys.stderr,
        )

    out_dir = Path(bpy.path.abspath(args.out)).resolve()
    os.makedirs(out_dir, exist_ok=True)

    export_markers(scene, out_dir)
    if not args.markers_only:
        render_burnin_proxy(scene, out_dir)


if __name__ == "__main__":
    main()
