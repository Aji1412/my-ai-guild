# Jellal — Rust Systems, Verification Discipline & Ultra-Fast MCP

Incorporates state/invariant verification discipline inspired by `100x-engineer-skill` and local CLI proxy insights from `rtk-ai/rtk`.

## 1. When to Pick Rust (Ponytail Fit)
- **Fast local CLI / token-saving proxies:** Zero runtime deps, single static binary, ms startup (see `rtk-ai/rtk` as real-world architecture reference).
- **Custom MCP servers (stdio / JSON-RPC):** Tiny RAM (`~3–10 MB`), compile-time schema safety (`serde`, `serde_json`, `tokio`).
- **WASM & Bevy Game/XR compute:** Heavy math, procedural geometry, or ECS loops.

## 2. Block-by-Block Invariant Verification (Critical Systems)
Before coding complex backend/Java/Rust logic:
1. Split the mission into small, independently verifiable blocks.
2. Write down the **invariants & boundary conditions** each block must never violate (e.g., invalid input rejected, state transitions valid, no data loss on retry).
3. Test every reachable edge state with automated unit/property tests before marking complete.

## 3. Non-Negotiable Rust Standards
- **Zero `unwrap()` / `expect()` in production paths:** Propagate `Result<T, E>` (`thiserror` / `anyhow`).
- **Borrowing First:** Prefer `&T`, `&mut T`, `&str`, `&[T]` over unnecessary `.clone()`.
- **Mandatory Cargo QA Gate:**
  ```bash
  cargo fmt --check && cargo clippy -- -D warnings && cargo test
  ```
- **Control Plane Hygiene:** Never commit `target/` or binaries to `my-ai-guild`; keep Rust crates in the assigned Dungeon repo.
- **Rust stdio MCP Rule:** Read newline-delimited JSON-RPC from `stdin`, write JSON to `stdout`, and send all logs strictly to `stderr` (`eprintln!`).
