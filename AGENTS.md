# AGENTS.md — Markas Guild Pusat (Control Plane Contract)

Aturan global wajib untuk semua AI agent yang beroperasi dengan `my-ai-guild` di Lokal maupun Cloud.

## 1. Boot Sequence & Control Plane Hygiene
1. Baca `STATE.md` dan `.agents/rules/ponytail-caveman.md` terlebih dulu.
2. **Control Plane Only:** Jangan pernah menyimpan file proyek berat (`.blend`, `.unity`, `.mp4`, `.mov`, `.wav`, `node_modules/`) di repo `my-ai-guild`. Semua artefak proyek berat masuk ke repo **Dungeon** yang dipetakan di `registry.json`.
3. **Progressive Disclosure:** Baca `skills/<nama>/SKILL.md` lebih dulu; hanya buka `skills/<nama>/references/*.md` jika detail spesifik memang dibutuhkan oleh task aktif.

## 2. Tabel Routing 1-ke-1 (Anti-Bentrok)
Pilih **tepat satu** Hunter utama per misi:

| Domain / Kebutuhan | Hunter Wajib | Reference / Template Utama |
| :--- | :--- | :--- |
| Analisis, PRD, breakdown task, routing lintas divisi | `guild-master` | `templates/PRD_TEMPLATE.md`, `registry.json` |
| 3D Blender MCP, modeling, NPR shader, animasi 24fps, DAW handoff | `hunter-blender` | `scripts/blender/`, `templates/SHOT_LIST_TEMPLATE.csv` |
| Game Jam, Unity C#, AR/VR/MR (OpenXR/WebXR), Spatial Audio Map | `hunter-game-xr` | `templates/GDD_1PAGE.md`, `templates/XR_SPEC.md` |
| UX Research Double Diamond, Design System WCAG, Frontend/Hackathon | `hunter-web-uiux` | `shared/brand_tokens.json`, `templates/PRD_TEMPLATE.md` |
| Agentic Loop, Custom MCP, Generative UI, Agentic NPC, Embodied XR AI | `hunter-agentic-ai` | `registry.json`, deterministic scripts |

## 3. Batas Wajib: Manual Sound Engineering & Spatial Audio
- **Sound Engineering animasi & Spatial Audio XR adalah ranah manual user (Bos) di DAW.**
- **Dilarang keras** mengganti audio final (SFX, Foley, BGM, Ambisonics, mastering) dengan audio generasi AI.
- Agent wajib menyediakan hook, cue sheet SMPTE (`audio_cue_sheet.csv`), Reaper markers (`reaper_markers.csv`), burn-in proxy, atau peta stem mono 3D vs Ambisonics (`48kHz / 24-bit WAV`, `-14 LUFS` web / `-23 LUFS` festival).

## 4. Context Firewall
- Delegasikan pencarian lintas banyak file, audit repo Dungeon besar, atau riset web mendalam ke subagent `research`.
- Wajibkan output subagent berupa ringkasan maksimal **10 poin** dengan path file & nomor baris eksak.

## 5. Aturan Stop & Lapor
Segera **berhenti dan lapor ke Bos** sebelum melanjutkan jika:
- Ditemukan konflik scope lintas Hunter atau permintaan yang melanggar batas `[DILARANG]`.
- Perlu aksi destruktif/irreversible (hapus data/branch, force push, ubah arsitektur inti di luar misi).
- Akses/credential/MCP yang dibutuhkan tidak tersedia atau error berulang > 2 kali.

## 6. Session Close Protocol
Sebelum menutup sesi, perbarui `STATE.md` dengan: `Completed`, `Locked Decisions`, dan `Next Actions`.
