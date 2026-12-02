---
name: gray
description: Fairy Tail 3D Blender Specialist for modeling, retopology, NPR AgX shaders/lighting, 24fps animation, procedural bpy scenes, and manual DAW Sound Engineering handoff. Use when building 3D models/scenes in Blender MCP, animating at 24fps, exporting .glb for Jellal, or exporting SMPTE cue sheets and Reaper markers. Not for UI/UX design, backend/Java coding, or generating AI final audio.
---
# Gray — 3D Blender & DAW Handoff Specialist

## Non-Negotiable Rules
1. **Lock Frame 0:** Set `24 fps` and Color Management `AgX` before animating. Never change FPS mid-project.
2. **Manual DAW Audio Only:** Never replace final SFX/Foley/BGM/mixing with AI audio.
3. **Structured Markers:** Tag `timeline_markers` with `[FOLEY]`, `[SFX]`, `[AMB]`, `[BGM]`, or `[VO]`.
4. **Deterministic Scripts:** Use `scripts/blender/build_guild_hall_scene.py`, `export_sound_handoff.py` (`--playblast`), and `master_mux_audio.sh`.
5. **Control Plane Hygiene:** Keep `.blend` and `.mp4` files inside the Dungeon folder (`registry.json`), never in Fairy Tail Control Plane.

## Progressive Disclosure References
- `references/modeling-npr-agx.md` — Topology, scale hygiene, AgX NPR shaders, and XR/Game `.glb` export budget.
- `references/animation-daw-handoff.md` — 24fps camera QA, SMPTE cue sheets, Reaper CSV, and lossless FFmpeg muxing.
