#!/usr/bin/env python3
"""Procedural 3D Isometric Fantasy Guild Hall Cutaway builder for Blender (hunter-blender).

Builds a multi-level tavern/guild hall cutaway inspired by classic hand-painted RPG isometric interiors:
- Locked 24fps + AgX Color Management
- Isometric Orthographic Camera
- Cutaway stone walls, wooden plank floor, upper mezzanine + stairs, red-carpet entrance
- 5 Hunter Workstations (Guild Bar + Quest Board, Central Crystal War Table, Stone Fireplace Hearth,
  Crimson Banner Balcony, Velvet Lounge) + Boss Manual DAW Sound Altar
- Hanging chandeliers, warm amber key + cool rim lighting, and starter DAW timeline markers

Usage (Blender CLI):
    blender -b --python scripts/blender/build_guild_hall_scene.py -- \
        --out ~/dungeons/blender-shorts/guild_hall.blend \
        [--export-glb ~/dungeons/blender-shorts/guild_hall.glb]
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

try:
    import bpy
except ImportError as exc:
    raise SystemExit("Error: run inside Blender (`blender -b --python scripts/blender/build_guild_hall_scene.py`).") from exc


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Build 3D Isometric Fantasy Guild Hall cutaway in Blender.")
    parser.add_argument("--out", default="", help="Optional .blend output path (keep inside Dungeon folder, not my-ai-guild).")
    parser.add_argument("--export-glb", default="", help="Optional .glb export path for WebXR/Three.js preview.")
    return parser.parse_args(argv)


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_or_create_collection(name: str) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def link_only(obj: bpy.types.Object, col: bpy.types.Collection) -> None:
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def make_material(name: str, rgba: tuple[float, float, float, float], roughness: float = 0.72, metallic: float = 0.0, emission: float = 0.0) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if emission > 0.0 and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = rgba
            bsdf.inputs["Emission Strength"].default_value = emission
    return mat


def add_box(name: str, loc: tuple[float, float, float], size: tuple[float, float, float], mat: bpy.types.Material, col: bpy.types.Collection, rot_z: float = 0.0) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    obj.rotation_euler = (0.0, 0.0, math.radians(rot_z))
    obj.data.materials.append(mat)
    link_only(obj, col)
    return obj


def add_cylinder(name: str, loc: tuple[float, float, float], radius: float, depth: float, mat: bpy.types.Material, col: bpy.types.Collection, vertices: int = 16) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    link_only(obj, col)
    return obj


def add_light(name: str, light_type: str, loc: tuple[float, float, float], energy: float, color: tuple[float, float, float], col: bpy.types.Collection, rot: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> bpy.types.Object:
    data = bpy.data.lights.new(name=name, type=light_type)
    data.energy = energy
    data.color = color
    obj = bpy.data.objects.new(name=name, object_data=data)
    obj.location = loc
    obj.rotation_euler = tuple(math.radians(a) for a in rot)
    col.objects.link(obj)
    return obj


def setup_scene_and_camera(col_cam: bpy.types.Collection) -> None:
    scene = bpy.context.scene
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 240
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass

    # World dark ambient backdrop
    world = bpy.data.worlds.new("GuildWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.04, 0.035, 0.05, 1.0)
        bg.inputs["Strength"].default_value = 0.45

    # Isometric Orthographic Camera
    cam_data = bpy.data.cameras.new("IsoGuildCam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = 17.5
    cam_obj = bpy.data.objects.new("IsoGuildCam", cam_data)
    cam_obj.location = (13.0, -13.0, 12.2)
    cam_obj.rotation_euler = (math.radians(54.736), 0.0, math.radians(45.0))
    col_cam.objects.link(cam_obj)
    scene.camera = cam_obj


def build_guild_hall() -> None:
    col_arch = get_or_create_collection("01_Architecture")
    col_stations = get_or_create_collection("02_Guild_Stations")
    col_lights = get_or_create_collection("03_Lighting_And_FX")
    col_cam = get_or_create_collection("00_Camera")

    setup_scene_and_camera(col_cam)

    # Stylized Warm Tavern Palette (aligned with reference + shared/brand_tokens.json)
    m_wood_floor = make_material("Wood_Floor_Warm", (0.38, 0.24, 0.16, 1.0), roughness=0.78)
    m_wood_dark = make_material("Wood_Timber_Dark", (0.20, 0.12, 0.08, 1.0), roughness=0.72)
    m_stone = make_material("Stone_Masonry", (0.28, 0.27, 0.29, 1.0), roughness=0.88)
    m_crimson = make_material("Velvet_Crimson", (0.52, 0.11, 0.14, 1.0), roughness=0.82)
    m_gold = make_material("Trim_Gold", (0.85, 0.62, 0.20, 1.0), roughness=0.35, metallic=0.75)
    m_crystal = make_material("Arcane_Crystal", (1.0, 0.78, 0.24, 1.0), roughness=0.15, emission=6.5)
    m_fire = make_material("Hearth_Fire", (1.0, 0.42, 0.08, 1.0), roughness=0.2, emission=9.0)
    m_cyan = make_material("Blueprint_Arcane", (0.13, 0.83, 0.93, 1.0), roughness=0.3, emission=2.4)
    m_console = make_material("DAW_Console_Obsidian", (0.08, 0.10, 0.14, 1.0), roughness=0.45, metallic=0.3)

    # 1. Cutaway Floor & Stone Walls (14m x 10m)
    add_box("Floor_Main_Planks", (0.0, 0.0, -0.15), (14.0, 10.0, 0.30), m_wood_floor, col_arch)
    add_box("Wall_Back_North", (0.0, 5.15, 2.6), (14.4, 0.35, 5.5), m_stone, col_arch)
    add_box("Wall_Back_West", (-7.15, 0.0, 2.6), (0.35, 10.4, 5.5), m_stone, col_arch)
    # Low cutaway dwarf walls on South/East for clear isometric viewing
    add_box("Wall_Cutaway_South", (1.2, -5.1, 0.55), (11.8, 0.30, 1.3), m_stone, col_arch)
    add_box("Wall_Cutaway_East", (7.1, -1.2, 0.55), (0.30, 8.0, 1.3), m_stone, col_arch)

    # Upper Mezzanine Balcony & Timber Beams
    add_box("Mezzanine_Deck", (0.0, 3.6, 2.55), (13.6, 2.6, 0.24), m_wood_dark, col_arch)
    add_box("Mezzanine_Railing", (0.0, 2.38, 3.15), (13.4, 0.14, 0.14), m_wood_dark, col_arch)
    for x in (-5.5, -2.5, 0.5, 3.5, 6.0):
        add_box(f"Roof_Beam_{x}", (x, 0.0, 5.15), (0.28, 10.2, 0.32), m_wood_dark, col_arch)
        add_box(f"Banner_Crimson_{x}", (x, 2.28, 2.0), (0.72, 0.06, 1.45), m_crimson, col_arch)

    # Red Carpet Grand Entrance (South-West)
    add_box("Entrance_Carpet_Main", (-4.8, -3.5, 0.03), (2.2, 3.2, 0.06), m_crimson, col_arch, rot_z=12.0)
    add_box("Entrance_Trim_Gold", (-4.8, -3.5, 0.02), (2.4, 3.35, 0.04), m_gold, col_arch, rot_z=12.0)

    # 2. Five Hunter Stations + Boss Manual DAW Altar
    # (A) Guild Master — Carved Lion Bar & Quest Board (West)
    add_box("Station_GuildBar_Counter", (-4.9, 0.8, 0.55), (2.2, 3.0, 1.1), m_wood_dark, col_stations)
    add_box("Station_GuildBar_GoldCrest", (-3.75, 0.8, 1.35), (0.25, 1.5, 0.65), m_gold, col_stations)
    add_box("Station_QuestBoard", (-6.75, 1.8, 2.5), (0.18, 2.8, 1.9), m_wood_dark, col_stations)

    # (B) Hunter Web-UIUX — Central Crystal War Table
    add_box("Station_WarTable_Top", (0.2, -0.2, 0.78), (3.4, 1.8, 0.16), m_wood_dark, col_stations)
    add_box("Station_WarTable_Base", (0.2, -0.2, 0.36), (2.8, 1.2, 0.72), m_wood_dark, col_stations)
    add_box("Station_WarTable_Blueprint", (-0.5, -0.2, 0.88), (1.1, 0.8, 0.02), m_cyan, col_stations, rot_z=8.0)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.32, location=(0.45, -0.15, 1.32))
    crystal = bpy.context.active_object
    crystal.name = "Station_WarTable_Crystal"
    crystal.scale = (0.7, 0.7, 1.35)
    crystal.data.materials.append(m_crystal)
    link_only(crystal, col_stations)

    # (C) Hunter Blender — Roaring Stone Fireplace & Hearth (North-East)
    add_box("Station_Fireplace_Body", (4.5, 4.35, 1.55), (2.6, 1.2, 3.1), m_stone, col_stations)
    add_box("Station_Fireplace_Chimney", (4.5, 4.45, 4.1), (1.5, 0.9, 2.4), m_stone, col_stations)
    add_box("Station_Fireplace_Fire", (4.5, 3.85, 0.55), (1.2, 0.5, 0.75), m_fire, col_stations)

    # (D) Hunter Game-XR — Mezzanine Banner Arena (North-Center)
    add_box("Station_XR_Platform", (-0.6, 3.6, 2.75), (2.4, 1.6, 0.14), m_gold, col_stations)

    # (E) Hunter Agentic AI — Velvet Lounge (South-East)
    add_box("Station_Lounge_Rug", (4.4, -2.5, 0.03), (3.6, 3.0, 0.04), m_crimson, col_stations)
    add_box("Station_Lounge_Sofa1", (5.6, -2.5, 0.45), (0.95, 2.3, 0.9), m_crimson, col_stations)
    add_box("Station_Lounge_Table", (4.2, -2.5, 0.35), (1.0, 1.5, 0.55), m_wood_dark, col_stations)

    # (F) Boss Manual DAW Sound Engineering Altar (South-Center)
    add_box("Altar_DAW_Desk", (0.2, -3.7, 0.48), (2.2, 1.0, 0.96), m_wood_dark, col_stations)
    add_box("Altar_DAW_Console", (0.2, -3.65, 1.02), (1.6, 0.65, 0.14), m_console, col_stations)
    add_box("Altar_DAW_MonitorL", (-0.7, -3.5, 1.22), (0.32, 0.32, 0.46), m_console, col_stations, rot_z=18.0)
    add_box("Altar_DAW_MonitorR", (1.1, -3.5, 1.22), (0.32, 0.32, 0.46), m_console, col_stations, rot_z=-18.0)

    # 3. Hanging Chandeliers & Warm/Cool Lighting
    for cx, cy in ((-2.4, 1.2), (2.6, 1.8)):
        add_cylinder(f"Chandelier_Ring_{cx}", (cx, cy, 3.85), 0.95, 0.14, m_gold, col_lights, vertices=12)
        add_light(f"Light_Chandelier_{cx}", "POINT", (cx, cy, 3.55), 320.0, (1.0, 0.72, 0.36), col_lights)

    add_light("Light_Crystal_Key", "POINT", (0.45, -0.15, 2.05), 240.0, (1.0, 0.84, 0.42), col_lights)
    add_light("Light_Hearth_Warm", "POINT", (4.5, 3.2, 1.15), 380.0, (1.0, 0.46, 0.14), col_lights)
    add_light("Light_Moon_Rim", "SUN", (8.0, -8.0, 10.0), 1.4, (0.58, 0.76, 1.0), col_lights, rot=(42.0, 12.0, 135.0))

    # 4. Starter Timeline Markers for export_sound_handoff.py
    scene = bpy.context.scene
    for frame, label in (
        (1, "[AMB] guild_hall_hearth_roomtone"),
        (24, "[BGM] tavern_lute_theme_in"),
        (72, "[SFX] war_table_crystal_hum"),
        (120, "[FOLEY] heavy_oak_chair_creak"),
        (168, "[SFX] dungeon_portal_pulse"),
    ):
        scene.timeline_markers.new(name=label, frame=frame)


def main() -> None:
    args = parse_args()
    clear_scene()
    build_guild_hall()

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(out_path))
        print(f"[hunter-blender] Saved 3D Guild Hall scene -> {out_path}")

    if args.export_glb:
        glb_path = Path(args.export_glb).expanduser().resolve()
        glb_path.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.export_scene.gltf(filepath=str(glb_path), export_format="GLB")
        print(f"[hunter-blender] Exported GLB -> {glb_path}")


if __name__ == "__main__":
    main()
