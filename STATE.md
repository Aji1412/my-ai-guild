# STATE.md — Guild Active Memory

> Update file ini setiap akhir sesi agar konteks lintas sesi tetap ringkas dan akurat.

## Status Umum
- **Last Updated:** 2026-12-01
- **Active Branch:** `main`
- **Active Division:** Guild Setup (All Divisions Ready)

## Division Readiness
| Divisi | Folder | Status | Deliverable Aktif |
| :--- | :--- | :--- | :--- |
| Game Jam | `01-game-jam/` | Ready | `GDD_1PAGE.md` template |
| Web & UI/UX | `02-web-uiux/` | Active | `PRD_HACKATHON.md`, `guild-hq-ui/index.html` |
| Animasi Blender | `03-animasi-blender/` | Ready | `export_sound_handoff.py`, `master_mux_audio.sh` |
| XR Spatial | `04-xr-spatial/` | Ready | `XR_SPEC.md` template |
| Shared Assets | `shared/` | Ready | `brand_tokens.json` |

## Locked Decisions
1. **Coding & Response Policy:** `ponytail` (YAGNI, minimal diff) + `caveman` (ringkas, auto-normal untuk kreatif/pitch/warning) via `.agents/rules/ponytail-caveman.md`.
2. **Audio Craft:** Sound Engineering dikerjakan manual di DAW (`48kHz / 24-bit WAV`). Pipeline hanya menghasilkan cue sheet, Reaper markers, burn-in proxy, dan skrip muxing lossless.
3. **Blender Pipeline:** Default `24 fps`, Color Management `AgX`, prefix marker `[FOLEY]`, `[SFX]`, `[AMB]`, `[BGM]`, `[VO]`.
4. **Design Tokens:** Sumber kebenaran tunggal di `shared/brand_tokens.json` dengan kontras minimum WCAG AA.

## Completed
- [x] Inisialisasi struktur Markas Guild `my-ai-guild`
- [x] Dokumen orkestrasi (`README.md`, `AGENTS.md`, `STATE.md`, `.agents/rules/ponytail-caveman.md`)
- [x] Template kontrak divisi (`GDD_1PAGE.md`, `PRD_HACKATHON.md`, `XR_SPEC.md`)
- [x] Shared design tokens (`shared/brand_tokens.json`)
- [x] Skrip handoff Blender -> DAW (`export_sound_handoff.py`, `master_mux_audio.sh`)
- [x] Tampilan HTML interaktif AI Agent Guild Hall (`02-web-uiux/guild-hq-ui/index.html` + `assets/guild-hall.jpg`)

## Next Actions
1. Pilih proyek/lomba pertama dan buat subfolder proyek di divisi terkait.
2. Duplikasi template kontrak (`GDD_1PAGE.md` / `PRD_HACKATHON.md` / `XR_SPEC.md`) ke folder proyek aktif.
3. Uji `export_sound_handoff.py` pada file `.blend` pertama dengan timeline markers.
