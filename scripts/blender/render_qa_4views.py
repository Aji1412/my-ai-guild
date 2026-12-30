#!/usr/bin/env python3
"""Blender Python (bpy) fixed-camera 4-angle QA renderer for Fairy Tail `gray`.

Locks focal length, camera distance, target point, color management (AgX), and
3-point neutral studio lighting so every modeling iteration aligns pixel-for-pixel
in `scripts/blender/visual_qa_cv.py`.

Usage (inside Dungeon folder, never write renders into my-ai-guild):
  blender --background model.blend --python scripts/blender/render_qa_4views.py -- \
    --out-dir ./qa_renders/round_01 --distance 3.6 --lens 50 --target 0,0,0.9
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector


ANGLES = [
    ("front", 0.0),
    ("45", 45.0),
    ("side", 90.0),
    ("back", 180.0),
]


def _parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", required=True)
    p.add_argument("--distance", type=float, default=3.6)
    p.add_argument("--height", type=float, default=1.25)
    p.add_argument("--lens", type=float, default=50.0)
    p.add_argument("--target", default="0,0,0.9")
    p.add_argument("--res", default="640x360")
    return p.parse_args(argv)


def _look_at(obj, target):
    direction = target - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def _ensure_qa_rig(scene, target, lens, distance, height):
    col = bpy.data.collections.get("_QA_RIG")
    if col is None:
        col = bpy.data.collections.new("_QA_RIG")
        scene.collection.children.link(col)

    # Neutral fixed 3-point lighting rig (never altered between rounds)
    light_specs = [
        ("_QA_Key", "AREA", (target.x + 2.8, target.y - 3.2, target.z + 2.8), 180.0, (1.0, 0.96, 0.90), 2.0),
        ("_QA_Fill", "AREA", (target.x - 3.0, target.y - 2.0, target.z + 1.4), 75.0, (0.85, 0.92, 1.0), 2.6),
        ("_QA_Rim", "AREA", (target.x, target.y + 3.6, target.z + 2.6), 110.0, (0.92, 0.95, 1.0), 1.8),
    ]
    for name, ltype, loc, energy, color, size in light_specs:
        old = bpy.data.objects.get(name)
        if old:
            bpy.data.objects.remove(old, do_unlink=True)
        ld = bpy.data.lights.new(name, type=ltype)
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        _look_at(lo, target)
        col.objects.link(lo)

    old_cam = bpy.data.objects.get("_QA_Cam")
    if old_cam:
        bpy.data.objects.remove(old_cam, do_unlink=True)
    cd = bpy.data.cameras.new("_QA_Cam")
    cd.lens = lens
    cd.clip_start = 0.05
    cd.clip_end = 100.0
    cam = bpy.data.objects.new("_QA_Cam", cd)
    cam.location = (target.x, target.y - distance, height)
    _look_at(cam, target)
    col.objects.link(cam)
    scene.camera = cam
    return cam


def main():
    args = _parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    tx, ty, tz = [float(v) for v in args.target.split(",")]
    rw, rh = [int(v) for v in args.res.lower().split("x")]
    target = Vector((tx, ty, tz))

    scene = bpy.context.scene
    scene.render.resolution_x = rw
    scene.render.resolution_y = rh
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "Medium High Contrast"
    scene.render.film_transparent = False

    cam = _ensure_qa_rig(scene, target, args.lens, args.distance, args.height)
    for tag, deg in ANGLES:
        rad = math.radians(deg)
        # Front (0 deg) faces Blender -Y axis
        cam.location = (
            target.x + math.sin(rad) * args.distance,
            target.y - math.cos(rad) * args.distance,
            args.height,
        )
        _look_at(cam, target)
        scene.render.filepath = os.path.join(args.out_dir, f"qa_{tag}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
