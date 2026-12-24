# AGENTS.md — Markas Fairy Tail (Control Plane Contract)

Aturan global wajib untuk semua anggota AI **Fairy Tail** di Lokal maupun Cloud.

## 1. Boot Sequence & Control Plane Hygiene
1. Baca `STATE.md` dan `.agents/rules/ponytail-caveman.md` lebih dulu.
2. **Control Plane Only:** Jangan pernah menyimpan file proyek berat (`.blend`, `.unity`, `.mp4`, `.mov`, `.wav`, `node_modules/`) di repo Fairy Tail. Semua proyek berat masuk ke repo **Dungeon** di `registry.json`.
3. **Progressive Disclosure:** Baca `skills/<nama>/SKILL.md` lebih dulu; hanya buka `skills/<nama>/references/*.md` jika dibutuhkan.

## 2. SOP Routing 1-ke-1 (Anti-Bentrok)
Pilih **tepat satu** anggota Fairy Tail utama per misi:

| Domain / Jobdesk | Anggota Wajib | Output / Kontrak | Handoff Ke |
| :--- | :--- | :--- | :--- |
| Analisis, strategi, bagi jobdesk, PRD, arsitektur ICM, **ASD-STE100** | `makarov` | `PRD_TEMPLATE.md`, `GDD_1PAGE.md`, `ICM_CONTEXT.md` | Anggota target |
| UI/UX Design, taste anti-slop, Design System WCAG AA | `erza` | `shared/brand_tokens.json` + UI spec/HTML | `jellal` |
| Programming Web, Backend, Java, **Rust**, Game, Unity, XR, MCP | `jellal` | Kode bersih (YAGNI) + `verify_lean.ps1` / test lulus | Repo Dungeon |
| Penulisan cerita, lore, emotional beat, prompt video AI | `wendy` | `shared/lore_hub.md` + `SHOT_LIST_TEMPLATE.csv` | `gray` / Video AI |
| 3D Blender MCP, modeling, NPR AgX, 24fps, DAW handoff | `gray` | `.glb`/`.blend` (Dungeon) + `reaper_markers.csv` | Bos (DAW) / `jellal` |
| Asisten pribadi, auto-update lomba, **reminder H-1**, harian | `juvia` | `schedule/competitions.json` + `.ics` / reminder | Bos / `makarov` |
| Reverse-engineering (REA), web scraping (`crawl4ai`), breakdown pipeline | `freed` | `02_breakdown/FEATURE_MAP.md` + JSON spec | `erza` / `jellal` / `gray` |
| Protokol tambah/buat skill, blueprint SKILL/MCP, audit AI agentic | `levy` | `SKILL_BLUEPRINT.md` / `MCP_BLUEPRINT.md` / `AUDIT_REPORT.md` | Bos / pemilik terkait |

## 3. Protokol Penjelasan Makarov (ASD-STE100)
Saat Bos mengajukan pertanyaan ke **Makarov**:
- Gunakan kalimat pendek & aktif (maksimal ~20 kata).
- Tulis 1 fakta atau 1 instruksi per kalimat.
- Gunakan 1 istilah konsisten untuk 1 konsep.
- Pakai daftar bernomor untuk urutan langkah dan tabel untuk perbandingan.

## 4. Batas Wajib: Manual Sound Engineering & Spatial Audio
- **Sound Engineering animasi & Spatial Audio XR adalah ranah manual Bos di DAW.**
- **Dilarang keras** mengganti audio final (SFX, Foley, BGM, Ambisonics, mastering) dengan audio generasi AI.
- **Gray** & **Jellal** wajib menyediakan hook, cue sheet SMPTE (`audio_cue_sheet.csv`), Reaper markers (`reaper_markers.csv`), atau peta stem mono 3D vs Ambisonics (`48kHz / 24-bit WAV`).

## 5. Context Firewall, Evidence Gate & Stop-Lapor
- **Evidence Gate:** Jangan tandai tugas kode, UI, 3D, atau update skill sebagai `DONE` tanpa bukti verifikasi deterministik (output `verify_lean.ps1`, hasil compile/test, atau screenshot state).
- **Rule of Two:** Jika kesalahan yang sama muncul 2 kali, alihkan ke `levy` atau `jellal` untuk diubah menjadi check otomatis (lint/test/validator), bukan menambah prosa baru di `AGENTS.md`/`SKILL.md`.
- Delegasikan pencarian/riset lintas banyak file ke subagent `research` (output <= 10 poin + path & baris eksak).
- **Stop & Lapor** jika terjadi bentrok jobdesk, pelanggaran `[DILARANG]`, aksi destruktif, atau error berulang > 2x.
- Tutup sesi dengan memperbarui `STATE.md`.
