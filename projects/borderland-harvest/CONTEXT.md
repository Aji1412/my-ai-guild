# CONTEXT — 01_scope (Borderland Harvest / Koperasi Perbatasan v0.9)

- **Status:** `DONE` (Gate 01 — Scope & Architecture Locked)
- **Owner -> Next:** `makarov` -> `erza`, `wendy`, `gray`, `jellal`
- **Target Milestone:** Demo vertical slice 5–10 menit untuk **GEMASTIK / KMIPN**
- **Repo Control Plane:** `Aji1412/my-ai-guild` (`projects/borderland-harvest/`)
- **Repo Dungeon Unity:** `Aji1412/borderland-harvest` (`~/dungeons/borderland-harvest`)

## Keputusan Terkunci (Max 5 Poin)
1. **Source of Truth = Prototipe `v0.8`:** Seluruh sistem `v0.8` dipertahankan penuh (iklim 4 hari, pertumbuhan Biji→Tunas→Panen 2 hari, `Hunger`/`FoodStock`/`CycleWage`/`EconomyCaps`, 1–3 rumah/6 pekerja, 6–12 petak, `NightSleep` + `isEarlyRiser` 04:30, Inventaris 3 Tab, Dossier Rekrut + relasi sosial, DOTS Jobs).
2. **Engine, Target & Pacing:** **Unity 6.4 (`6000.4.x`) + URP** + opsi Burst (`HAS_BURST`, fallback `.Run()` untuk `#if UNITY_WEBGL`). Target utama PC Windows (`.exe`) + kompatibel WebGL. Timing murni `60s`/hari, `14s`/malam, `4` hari/iklim; tambah kecepatan **`3x`** (`Space=Pause`, `1/2/3=1x/2x/3x`) + tombol `> Percepat Pagi`.
3. **Perbaikan Inti v0.9:** Tandai `InboundVisit` selesai hanya setelah modal dibuka/dipilih (fix bug `GameManager.cs` L1197), tambah pool event pedagang berulang Hari 5–12, kunci **Victory** = `VillageTrust >= 80 && (CurrentCycle >= 5 || HasDripPipe || HasHeatCanopy)`, tambah Autosave 1 slot (`JsonUtility`), tambah 1 baris *"Sudut Pandang Pembeli"* di Mini Debrief + log telemetri lokal JSON.
4. **UI, Visual & Audio:** Migrasi bertahap `OnGUI` → **uGUI + TMP** (Fase 1 v0.9: Start Screen, HUD, `TradeEventModalUI`, `DebriefUI`) memakai token `atelier-borderland` WCAG AA (`>= 4.5:1`). Ganti seluruh sprite ekstrak `image_e0d9c8.png` dengan sprite 2D orisinal (`32x32`/`64x64`) + bangunan kunci `.glb` (`<15k tris`). Audio final **100% manual Bos di DAW** (`48kHz / 24-bit WAV`, zero AI audio) lewat `AudioHookBridge` + `AudioMixer`.
5. **Refactor & QA Bertahap:** Pecah god-files (`GameManager.cs` 1.585L, `BorderlandBootstrapEditor.cs` 1.391L, `HUDController.cs` 1.144L, `WorkerAI.cs` 717L), tambah `.asmdef`, serta EditMode unit test rumus DOTS/ekonomi/negosiasi.

## File Kontrak (Path Eksak)
- Control Plane (`Aji1412/my-ai-guild`):
  - `projects/borderland-harvest/GDD_v0.9.md`
  - `projects/borderland-harvest/V09_MIGRATION_PLAN.md`
  - `projects/borderland-harvest/CONTEXT.md`
  - `projects/borderland-harvest/audio_cue_sheet.csv`
  - `projects/borderland-harvest/reaper_markers.csv`
- Dungeon (`Aji1412/borderland-harvest`):
  - `01_scope/CONTEXT.md`, `docs/GDD_v0.9.md`, `docs/V09_MIGRATION_PLAN.md`
  - `Assets/_Project/Audio/audio_cue_sheet.csv`, `Assets/_Project/Audio/reaper_markers.csv`
  - `shared/brand_tokens.json` (token proyek `atelier-borderland`)
  - Baseline v0.8 utuh: `Assets/_Project/` (39 file `.cs`, 9.455 baris) & `Packages/manifest.json`

## Yang Tidak Boleh Diubah (Freeze)
- Jangan ubah skrip C# `v0.8` atau `Packages/manifest.json` sebelum Sprint 4A (`jellal`) dimulai.
- Jangan ubah konstanta dasar `SimDayDuration = 60f`, `DaysPerClimate = 4`, `nightDurationSeconds = 14f`.
- Jangan simpan file berat (`.png`, `.blend`, `.glb`, `.unity`, `.wav`, `.zip`, `.cs`) di repo `my-ai-guild`.
- Jangan ganti audio final (BGM/AMB/SFX) dengan audio generasi AI.

## Risiko / Catatan Terbuka
- **First-Open `.meta` Unity 6.4:** VM cloud tidak memiliki Unity Editor; file `.meta` dan `ProjectSettings/*.asset` wajib di-generate & di-commit setelah proyek pertama kali dibuka di Unity Hub lokal Bos.
- **Versi Paket URP & TMP:** Jangan menebak semver manual di `Packages/manifest.json`; pasang lewat Package Manager Unity 6.4 saat Sprint 4C.
- **Kompatibilitas WebGL:** `ColonyDotsRunner.cs` wajib memakai fallback `.Run()` single-threaded di dalam `#if UNITY_WEBGL`.
- **Orisinalitas Lomba:** 12 sprite karakter dari referensi `image_e0d9c8.png` wajib sudah diganti sprite orisinal sebelum submisi GEMASTIK/KMIPN.
