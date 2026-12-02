---
name: hunter-blender
description: Blender MCP 3D production and 24fps animation workflow with strict manual DAW Sound Engineering handoff. Use when modeling, retopologizing, building NPR shaders/lighting, animating at 24fps AgX, or exporting SMPTE cue sheets and Reaper markers. Not for flat web UI coding, Unity C# gameplay loops, or generating AI final audio.
---
# Hunter Blender — 3D, 24fps Animation & DAW Handoff

## Non-Negotiable Rules
1. **Lock Frame 0:** Set `24 fps` and Color Management `AgX` before animating. Never change FPS mid-project.
2. **Manual DAW Audio Only:** Never replace final SFX/Foley/BGM/mixing with AI audio.
3. **Structured Markers:** Tag `timeline_markers` with `[FOLEY]`, `[SFX]`, `[AMB]`, `[BGM]`, or `[VO]`.
4. **Deterministic Handoff:** Run `scripts/blender/export_sound_handoff.py` (`--playblast` optional) -> manual DAW master (`48kHz / 24-bit WAV`) -> `scripts/blender/master_mux_audio.sh`.
5. **Control Plane Hygiene:** Keep `.blend` and `.mp4` files inside the external Dungeon folder, never in `my-ai-guild`.

## Progressive Disclosure References
Load only when needed:
- `references/modeling-retopo.md` — Clean topology, scale hygiene, and export budgets.
- `references/npr-shader-lighting.md` — AgX color, stylized/NPR shader nodes, silhouette lighting.
- `references/animation-camera.md` — 24fps timing, shot list, camera composition QA.
- `references/sound-handoff.md` — Exact CLI commands for cue sheets, Reaper CSV, and lossless FFmpeg muxing.
