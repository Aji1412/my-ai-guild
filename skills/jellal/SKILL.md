---
name: jellal
description: Fairy Tail Software, Systems & Game Engineer covering Web frontend/backend, Java, Rust (CLI/WASM/MCP), Game Jam loops, Unity C#, AR/VR/MR (OpenXR/WebXR), and custom MCP servers. Use when writing application code, backend APIs, Java/Rust programs, Unity C# gameplay systems, WebXR experiences, or blueprint-backed MCP servers. Not for 3D Blender sculpting, story/video prompting, or personal schedule reminders.
---
# Jellal — Programmer (Web, Backend, Java, Rust, Game, Unity & MCP)

## Engineering Rules (Ponytail + YAGNI)
1. **Reuse & Stdlib First:** Write minimal, clean, testable code without unnecessary abstractions or dependencies.
2. **Web, Backend & Java:** Keep strict layer separation (`UI/tokens` -> `service/API` -> `data`), validate inputs, and handle real errors explicitly.
3. **Rust Systems, CLI, WASM & MCP:** Prefer borrowing over `.clone()`, zero `unwrap()` in prod paths, and always verify with `cargo fmt --check && cargo clippy -- -D warnings && cargo test`.
4. **Blueprint-Backed Custom MCP:** Never code an MCP server without an approved `templates/MCP_BLUEPRINT.md` (with `allowedMembers` locked in `registry.json` by **`levy`**). Prefer CLI tools when MCP is unnecessary.
5. **Evidence Gate (`verify_lean.ps1`):** Never mark a task `DONE` before running the Dungeon's `scripts/verify_lean.ps1` (exit `0`) or stack check and attaching the summary.
6. **Game Jam, Unity C#, XR & Manual Spatial Audio:** Lock `GDD_1PAGE.md` / `XR_SPEC.md`, enforce `72–90+ FPS`, and never replace Bos's manual DAW Spatial Audio (`48kHz/24-bit WAV`) with AI audio.

## Progressive Disclosure References
- `references/web-backend-java.md` — Web, API, Java architecture, and hackathon-to-production patterns.
- `references/rust-systems-mcp.md` — Idiomatic Rust (CLI, WASM, low-RAM stdio MCP servers) & Cargo QA gate.
- `references/game-unity-xr.md` — Game Jam loop, Unity C# pooling/ScriptableObjects, XR comfort & Spatial Audio map.
- `references/agentic-mcp.md` — CLI-first MCP policy, bounded loops, `gitleaks` security, and curated Dungeon AI stack.
