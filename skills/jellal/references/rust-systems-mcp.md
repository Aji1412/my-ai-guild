# Jellal — Rust Systems, CLI, WASM & Ultra-Fast MCP

## When to Pick Rust (Ponytail Fit)
- **Fast local CLI / automation tools:** Zero runtime dependencies, single static binary, millisecond startup.
- **Custom MCP servers (stdio / JSON-RPC):** Tiny RAM footprint (`~3–10 MB`), strict compile-time schema safety (`serde` + `serde_json` + `tokio`), ideal for Hermes / local PC MCPs.
- **WebAssembly (WASM) / Game & XR compute:** Heavy math, procedural geometry, or physics compiled to `.wasm` via `wasm-bindgen`.

## Non-Negotiable Rust Standards
1. **Zero `unwrap()` / `expect()` in production paths:** Propagate errors explicitly using `Result<T, E>` (`thiserror` for libraries, `anyhow` for binaries).
2. **Ownership & Borrowing First:** Prefer borrowing (`&T`, `&mut T`, `&str`, `&[T]`) over unnecessary `.clone()`.
3. **Minimal Crates (YAGNI):** Use `std` first; add crates only for real needs (`serde`, `serde_json`, `clap`, `tokio`).
4. **Mandatory Verification Gate:** Every Rust deliverable must pass:
   ```bash
   cargo fmt --check && cargo clippy -- -D warnings && cargo test
   ```
5. **Control Plane Hygiene:** Never commit `target/` or compiled binaries into `my-ai-guild`. Keep Rust crates inside the assigned Dungeon repo (`~/dungeons/code-game`).

## Minimal Rust MCP Blueprint Pattern (`stdio` JSON-RPC)
- Fill `templates/MCP_BLUEPRINT.md` first with `malkov`.
- Read newline-delimited JSON-RPC from `stdin`, write structured JSON responses to `stdout`, and send all diagnostics strictly to `stderr` (`eprintln!`) so protocol framing stays clean.
