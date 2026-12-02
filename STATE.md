# STATE.md — Guild Active Memory

> Memori ringkas lintas sesi (Lokal & Cloud). Update setiap akhir sesi.

## Status
- **Last Updated:** 2026-12-01
- **Branch:** `main`
- **Architecture:** Control Plane Ringan + Progressive Disclosure Skills (v2.0)

## Roster Hunter Aktif
| Hunter | Skill | Status | Mode MCP |
| :--- | :--- | :--- | :--- |
| Guild Master | `guild-master` | Ready | Minimal (GitHub) |
| Hunter Blender | `hunter-blender` | Ready | Blender MCP + CLI |
| Hunter Game-XR | `hunter-game-xr` | Ready | Unity / WebXR |
| Hunter Web-UIUX | `hunter-web-uiux` | Ready | Browser / Playwright |
| Hunter Agentic AI | `hunter-agentic-ai` | Ready | Custom MCP / Tools |

## Locked Decisions
1. **Control Plane Only:** Repo `my-ai-guild` bebas file berat (`.blend`, `.mp4`, `.wav`, `node_modules`).
2. **Progressive Disclosure:** Semua `SKILL.md` < 80 baris; detail teknis berada di `skills/<nama>/references/*.md`.
3. **Disiplin Default:** `ponytail` + `caveman` aktif selalu (`trigger: always_on`), auto-normal untuk PRD, naskah, UX case study, pitch deck, dan security warning.
4. **Manual Sound Craft:** Audio final animasi & Spatial Audio XR dikerjakan manual oleh Bos di DAW (`48kHz / 24-bit WAV`).
5. **Dashboard 0 Token:** `dashboard/guild-hall-3d.html` berjalan 100% lokal di browser (0 token saat idle).

## Completed
- [x] Migrasi ke arsitektur Control Plane (`README.md`, `.gitignore`, `AGENTS.md`, `STATE.md`, `registry.json`, `MOBILE_CONTROL_GUIDE.md`)
- [x] 5 Modular Skills + `references/` + `ponytail` & `caveman` tersinkronisasi global
- [x] Pembersihan 5 skill lama yang tumpang tindih
- [x] Template terpusat (`templates/`) & shared SSOT (`shared/brand_tokens.json`, `shared/lore_hub.md`)
- [x] Script Blender DAW handoff (`scripts/blender/export_sound_handoff.py`, `master_mux_audio.sh`) + 3D Guild Hall builder (`scripts/blender/build_guild_hall_scene.py`)
- [x] Dashboard Hand-Painted 3D Isometric Fantasy Guild Hall (`dashboard/guild-hall-3d.html` + `dashboard/assets/guild-hall-bg.jpg`)

## Next Actions
1. Isi path repo Dungeon aktif di `registry.json`.
2. Kirim "Kontrak Misi 3 Baris" pertama dari PC atau HP (via Antigravity Cloud / Hermes).
3. Buka `dashboard/guild-hall-3d.html` untuk memilih Mode Hemat Token & generate kontrak misi.
