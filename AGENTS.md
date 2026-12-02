# AGENTS.md — Guild Orchestration Contract

Aturan wajib untuk semua AI agent yang bekerja di repositori `my-ai-guild`.

## 1. Boot Sequence (Hemat Konteks)
1. Baca `STATE.md` dan `.agents/rules/ponytail-caveman.md` lebih dulu.
2. Jangan memindai direktori divisi yang tidak relevan dengan task aktif.
3. Delegasikan riset besar / pencarian lintas file ke subagent `research` dengan ringkasan maksimal 10 poin + path & nomor baris eksak.

## 2. Single-Division Routing (Anti-Overlap)
Pilih **satu** divisi utama per task:
- **Game Jam (`01-game-jam/`)**: kunci scope di `GDD_1PAGE.md` -> greybox core loop -> visual -> juice -> WebGL build.
- **Web & UI/UX (`02-web-uiux/`)**: kunci scope di `PRD_HACKATHON.md` -> selaraskan `shared/brand_tokens.json` -> Vertical WOW Slice / Double Diamond states (`happy`, `empty`, `loading`, `error`).
- **Animasi Blender (`03-animasi-blender/`)**: kunci `24 fps` + `AgX` sejak frame 0 -> tag `timeline_markers` (`[FOLEY]`, `[SFX]`, `[AMB]`, `[BGM]`, `[VO]`) -> jalankan `export_sound_handoff.py` -> setelah mastering DAW manual, jalankan `master_mux_audio.sh`.
- **AR/VR/MR (`04-xr-spatial/`)**: kunci `XR_SPEC.md` -> patuhi comfort `72–90+ FPS`, Spatial UI `1.2m–2.5m` (`30°–60°` FOV), dan pisahkan stem audio mono 3D vs Ambisonics.

## 3. Manual Sound Engineering Boundary
- **Dilarang** mengganti audio final (SFX/BGM/mixing) dengan audio AI.
- Semua pipeline animasi, game, dan XR wajib menyediakan hook/cue sheet/marker terstruktur agar user melakukan Sound Engineering secara manual di DAW (`48kHz / 24-bit WAV`, `-14 LUFS` web atau `-23 LUFS` festival).

## 4. Shared Assets
- Warna, tipografi, spacing, dan motion tokens diambil dari `shared/brand_tokens.json` (minimum kontras WCAG AA).
- Jangan menduplikasi definisi token di luar `shared/brand_tokens.json` tanpa alasan kuat.

## 5. Session Close Protocol
Sebelum mengakhiri sesi kerja, perbarui `STATE.md`:
- Item selesai (`Done`)
- Keputusan terkunci (`Locked Decisions`)
- Langkah berikutnya yang langsung bisa dieksekusi (`Next Actions`)
