# Jellal — Game Jam, Multi-Engine Game Dev, Unity C# & XR Comfort

Incorporates selective multi-engine workflow practices from `gamedev-skills/awesome-gamedev-agent-skills` (load ONLY the target engine's conventions per Dungeon).

## 1. Engine Router (Pick One per Dungeon)
- **Unity (C#):** `ScriptableObject` for tunable stats/audio IDs, zero `GC.Alloc` in `Update()`/`FixedUpdate()`, object pooling, `Action<string>` audio hooks, WebGL Brotli build. Gate: compile bebas error CS + cek build target.
- **Three.js / WebGL / WebXR (`@react-three/xr`):** Instanced meshes, Draco + KTX2/WebP `.glb` from `gray`, draw calls `< 120`, async AI calls off the render loop. Gate: `node --check` + smoke check Playwright bila pakai browser.
- **Bevy (Rust ECS):** Pure data components + narrow query systems, fixed timestep (`FixedUpdate`) for physics/movement, zero `unwrap()` in game loops. Gate: Cargo QA Gate (`fmt`, `clippy -D warnings`, `test`).
- **Godot (GDScript / C#):** Signal-driven decoupling, autoloads only for global state/audio bus, clean scene instancing.

## 2. Game Jam Rapid Loop (48h–7d)
- **10%** `templates/GDD_1PAGE.md` scope lock -> **40%** greybox core loop (primitives only) -> **30%** visual pass (reuse `.glb` from `gray`) -> **15%** juice (input `< 50ms`, coyote time, input buffer, hitstop `30–60ms`, micro screen shake, 30s implicit tutorial, `R` instant restart) -> **5%** WebGL build ready `T-2h`.

## 3. XR Spatial Comfort & Manual Spatial Audio
- Target `72–90 FPS` (standalone/WebXR) or `90–120 FPS` (PCVR); teleport + snap turn (`30°–45°`) default; never force camera movement.
- Spatial UI `1.2m–2.5m` in central `30°–60°` FOV, minimum `4.8cm` hit target.
- Separate mono HRTF point-source stems (`*_mono.wav`) from 360° Ambisonics beds (`*_foa.wav`) for Bos's manual DAW mix.
