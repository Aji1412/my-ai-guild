# Game Jam, Unity C# & XR Comfort

- **Game Jam:** 10% GDD lock -> 40% greybox core loop -> 30% visuals (reuse Gray's `.glb`) -> 15% juice (hitstop, coyote time, `< 50ms` input, `R` restart) -> 5% WebGL build.
- **Unity C#:** Use `ScriptableObject` for stats/audio IDs, avoid `GC.Alloc` in `Update()`, pool objects, emit `Action<string>` audio hooks.
- **XR Spatial:** `72–90 FPS`, teleport + snap turn default, Spatial UI `1.2m–2.5m` (`30°–60°` FOV), `< 120` draw calls, separate mono HRTF stems from 360° Ambisonics beds.
