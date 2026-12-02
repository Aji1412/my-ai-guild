# XR Spatial Comfort & Performance

- **FPS Target:** `72–90 FPS` (Quest/standalone/WebXR), `90–120 FPS` (PCVR).
- **Comfort:** Teleport + snap turn (`30°–45°`) default; never force camera movement without user input.
- **Spatial UI:** Distance `1.2m–2.5m`, central `30°–60°` FOV, interactive targets `>= 0.048m` (`4.8cm`).
- **Asset Budget:** `.glb` (Draco + KTX2/WebP) or `.fbx` (Unity); standalone draw calls `< 120`; avoid stacked alpha overdraw; bake static lighting.
- **Async AI:** Run LLM/tool calls off the XR render thread so network latency never drops frames.
