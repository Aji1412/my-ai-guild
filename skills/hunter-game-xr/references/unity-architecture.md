# Unity C# Architecture (YAGNI)

- Prefer `ScriptableObject` data containers for tunable stats (speed, damage, audio event IDs) instead of hardcoded magic numbers.
- Avoid per-frame allocations (`GC.Alloc`) in `Update()`/`FixedUpdate()`; pool projectiles, particles, and floating UI.
- Emit lightweight C# events (`Action<string>`) for audio hooks (`sfx_hit`, `sfx_action`) so manual DAW stems drop in cleanly.
- For WebGL: strip unused engine modules, use Brotli/Gzip compression, and keep texture sizes power-of-two (`<= 1024px` where possible).
