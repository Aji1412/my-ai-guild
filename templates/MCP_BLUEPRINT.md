# MCP Server Creation Blueprint (`MCP_BLUEPRINT.md`)

> **Wajib diisi bersama `makarov` (desain & izin akses) sebelum `jellal` menulis kode server MCP.**

## 1. Landasan (CLI-First Gate)
- **MCP Name:** `<nama-mcp>` (mis. `fairy-tail-router-mcp`, `unity-mcp`)
- **Masalah Nyata:** `<Aplikasi/data luar apa yang perlu diakses langsung oleh AI?>`
- **Kenapa CLI / Script Biasa TIDAK Cukup?:** `<Jelaskan mengapa tidak bisa diselesaikan oleh script Python/Rust/Bash biasa>`
- **Runtime Pilihan:** `[ ] Rust (fast, low-RAM, stdio binary)` | `[ ] Python (FastMCP)` | `[ ] TypeScript (MCP SDK)`
- **Target Repo Dungeon:** `<~/dungeons/...>` *(kode server MCP berat tidak ditaruh di Control Plane)*

## 2. Kebijakan Akses (`registry.json` Gatekeeper)
- **Allowed Members (`allowedMembers`):** `<mis. ["gray"] atau ["jellal"]>`
- **Mode Aktif (`registry.json`):** `<mis. blender | code | assistant>`
- **Batas Larangan (`[DILARANG]`):** `<Aksi destruktif/sensitif yang tidak boleh diekspos tool MCP>`

## 3. Placeholder Kontrak Tool MCP
| Tool Name | Input Schema (JSON) | Output Ringkas (<= 10 poin / JSON) | Idempotent? |
| :--- | :--- | :--- | :--- |
| `<tool_1>` | `{ "<param>": "<type>" }` | `{ "status": "ok", "data": "<...>" }` | `<Yes / No>` |
| `<tool_2>` | `{ "<param>": "<type>" }` | `{ "status": "ok", "data": "<...>" }` | `<Yes / No>` |

## 4. Security & Verification Checklist
- [ ] Validasi input ketat pada setiap tool (tolak path traversal / command injection).
- [ ] Zero hardcoded API key / token (`scripts/security/secret_scan.sh` / `gitleaks` lulus).
- [ ] Timeout & error handling jelas (tidak menggantung proses host).
- [ ] Unit test lulus (`cargo test` / `pytest` / `npm test`).
- [ ] Didaftarkan di `registry.json` -> `mcpAccessPolicy`.
