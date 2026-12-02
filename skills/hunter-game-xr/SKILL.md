---
name: hunter-game-xr
description: Rapid Game Jam (Unity C#, Godot, HTML5/Three.js) and AR/VR/MR (OpenXR, Meta XR, WebXR) engineering with 72-90+ FPS comfort and manual Spatial Audio handoff. Use when prototyping game loops, writing Unity C# systems, building WebXR/OpenXR experiences, or mapping 3D spatial audio stems. Not for 2D marketing websites, offline 24fps Blender films, or AI-generated final audio.
---
# Hunter Game-XR — Game Jam, Unity C# & Spatial Computing

## Core Rules
1. **Lock Scope First:** Fill `templates/GDD_1PAGE.md` (Game Jam) or `templates/XR_SPEC.md` (AR/VR/MR) before writing gameplay code.
2. **Core Loop & Comfort First:** Greybox playable mechanics with primitives; in XR enforce `72–90+ FPS`, teleport + snap turn, and zero forced camera motion.
3. **Ergonomic Spatial UI:** Floating panels `1.2m–2.5m` from eyes in central `30°–60°` FOV, minimum `4.8cm` hit target.
4. **Manual Spatial Audio Boundary:** Never generate final AI SFX/Ambisonics. Separate mono 3D point-source hooks from 360° Ambisonics beds for manual DAW mixing (`48kHz / 24-bit WAV`).
5. **Ship Early:** WebGL-first build ready at least 2 hours before jam deadline.

## Progressive Disclosure References
Load only when needed:
- `references/gamejam-rapid-loop.md` — 10/40/30/15/5% time split & Juice Checklist.
- `references/unity-architecture.md` — Clean C# ScriptableObjects, input buffering, pooling, WebGL optimization.
- `references/xr-spatial-comfort.md` — OpenXR/WebXR FPS budgets, draw call caps (`< 120`), and Blender-to-XR export.
- `references/spatial-audio-map.md` — Mono HRTF vs Ambisonics stem layout, attenuation, reverb, and occlusion zones.
