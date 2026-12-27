# V09_MIGRATION_PLAN — Rencana Audit, Refactor & Migrasi Borderland Harvest v0.9

> Kontrak kerja lintas anggota **Fairy Tail** mengikuti `templates/PIPELINE_PROTOCOL.md` (5 Gerbang).  
> Baseline kode saat ini (`Aji1412/borderland-harvest`): **prototipe `v0.8` utuh** (`39` file C#, `9.455` baris).

---

## 1. Audit Codebase v0.8 & Gap Matrix

### A. Beban File Terbesar (`v0.8` Baseline)
| File | Baris | Status / Temuan |
| :--- | :---: | :--- |
| `Assets/_Project/Scripts/Core/GameManager.cs` | 1.585 | **God-file:** mencampur loop fase, ekonomi, iklim, HUD bridge, rekrutmen, inbound events, & state end-game. |
| `Assets/_Project/Scripts/Editor/BorderlandBootstrapEditor.cs` | 1.391 | **God-file editor:** membuat SO, konfigurasi tekstur, material shader, prefab, & scene diorama sekaligus. |
| `Assets/_Project/Scripts/UI/HUDController.cs` | 1.144 | Seluruh tampilan memakai **`OnGUI()` (IMGUI)**, belum uGUI/TMP. |
| `Assets/_Project/Scripts/Colony/WorkerAI.cs` | 717 | FSM pekerja, hunger/mood/wander/sleep; kandidat pemecahan ringan setelah `.asmdef` & test aktif. |
| `Assets/_Project/Scripts/UI/TradeEventModalUI.cs` | 556 | Dipanggil via `DrawGUI()` IMGUI dari `HUDController`. |

### B. Bug & Gap Terverifikasi vs Target `v0.9`
| # | Lokasi / Bukti | Kondisi `v0.8` | Target `v0.9` |
| :-: | :--- | :--- | :--- |
| 1 | `GameManager.cs` L1197 | `_completedInboundIds.Add(ev.eventId)` dipanggil saat notifikasi muncul; event terlewat hilang permanen. | Tandai selesai **hanya setelah modal dibuka & dipilih**, plus pool pedagang berulang Hari 5–12. |
| 2 | `GameManager.cs` L788–790 | `Alpha1/2/3` dipetakan ke `1x / 2x / Pause` — kecepatan **`3x` belum ada**. | Remap: `Space = Pause/Resume`, `1 / 2 / 3 = 1x / 2x / 3x`. |
| 3 | `GameManager.cs` L1143 | Victory hanya cek `VillageTrust >= 80` — pemain bisa menang di Hari 1–4 sebelum bencana pertama. | Wajib `VillageTrust >= 80 && (CurrentCycle >= 5 \|\| HasDripPipe \|\| HasHeatCanopy)`. |
| 4 | `HUDController.cs`, `TradeEventModalUI.cs`, `DebriefUI.cs`, `NotificationQueueUI.cs` | 100% IMGUI (`OnGUI`), nol `TMP_Text`, nol `Canvas`. | Migrasi bertahap ke **uGUI + TextMeshPro** (`atelier-borderland` WCAG AA). Fase 1 v0.9: **Start Screen, HUD, `TradeEventModalUI`, `DebriefUI`**. |
| 5 | `Packages/manifest.json` | Belum memasang **URP** (walau `BorderlandBootstrapEditor.cs` sudah mendeteksi shader URP lebih dulu). | Pasang **URP + `com.unity.ugui` (TMP)** lewat Unity 6.4 Package Manager, aktifkan AgX/ACES & Tilt-Shift DoF ringan. |
| 6 | Seluruh `Scripts/` | Nol Save/Load (`JsonUtility`), nol `.asmdef`, nol EditMode unit test, nol `AudioSource`/`AudioMixer` (hanya string `OnAudioHook`). | Tambah `.asmdef`, EditMode tests rumus inti, Autosave 1 slot `JsonUtility`, `SessionTelemetryLogger`, & `AudioHookBridge` + `AudioMixer`. |
| 7 | `ColonyDotsRunner.cs` | Belum ada guard `#if UNITY_WEBGL` untuk eksekusi job single-threaded. | Tambah fallback `.Run()` saat `UNITY_WEBGL` agar build WebGL aman. |
| 8 | `Assets/_Project/Art/Sprites_Pixel/Characters/*.png` | 12 sprite karakter merupakan ekstraksi referensi `image_e0d9c8.png`. | Ganti seluruhnya dengan sprite 2D orisinal (`32x32`/`64x64`) + `.glb` bangunan kunci (`<15k tris`). |

---

## 2. Urutan Eksekusi 5-Gerbang Fairy Tail

| Gerbang | Pemilik | Deliverable Wajib | Gate Lulus |
| :--- | :--- | :--- | :--- |
| **01** `01_scope/` | **Makarov** | `GDD_v0.9.md`, `V09_MIGRATION_PLAN.md`, `CONTEXT.md`, `audio_cue_sheet.csv`, `reaper_markers.csv`, repo `Aji1412/borderland-harvest` | **DONE** (terkunci bersama Bos) |
| **02** `02_design/` | **Erza** & **Wendy** | **Erza:** `02_design/UI_SPEC_v0.9.md` + hierarki prefab uGUI (`atelier-borderland`, `WCAG AA >= 4.5:1`) untuk Start Screen, HUD, `TradeEventModalUI`, `DebriefUI`.<br>**Wendy:** Draft pool event `InboundVisit` berulang Hari 5–12 (maks. 2–3 kalimat, opsi aman `> Nanti dulu`) + matriks 1 baris *"Sudut Pandang Pembeli"* untuk tiap hasil negosiasi. | Bos setujui UI spec & copy narasi ramah usia 10–14 thn |
| **03** `03_3d_sim/` | **Gray** (+ pass 2D orisinal) | Mesh `.glb` bangunan kunci (`ColonyHouse`, `Stone_Well`, `HybridLab`, `BorderGate`) `< 15k tris` total diorama, origin `(0,0,0)`, applied transforms + penggantian 12 sprite karakter & flora/ikon menjadi **100% orisinal** (pertahankan nama file `v0.8`). | Zero aset referensi `image_e0d9c8.png` tersisa; `.glb` masuk di Dungeon |
| **04** `04_code/` | **Jellal** | 4 sprint berurutan (rincian di Bagian 3) di `Aji1412/borderland-harvest`. | EditMode tests 100% lulus, build Windows `.exe` + WebGL hijau, `secret_scan.sh` bersih |
| **05** `05_audio/` | **Bos (Manual DAW)** | Impor `Assets/_Project/Audio/reaper_markers.csv` ke REAPER, desain/komposisi 19 stem manual (`48kHz / 24-bit WAV`), taruh di `Assets/_Project/Audio/Stems/`, hubungkan ke `AudioHookBridge`. | Loudness `-16 LUFS` BGM / `-22 LUFS` AMB / `-14 LUFS` SFX; nol AI audio |

---

## 3. Rincian 4 Sprint Gerbang 04 (`jellal`)

### Sprint 4A — Batas Assembly, WebGL Safety & EditMode Tests
- Buat `BorderlandHarvest.Runtime.asmdef`, `BorderlandHarvest.Editor.asmdef`, dan `BorderlandHarvest.Tests.EditMode.asmdef`.
- Tambah `com.unity.test-framework` lewat Package Manager Unity 6.4.
- Tambah fallback `#if UNITY_WEBGL` (`.Run()`) di `ColonyDotsRunner.cs`.
- Tulis EditMode unit tests deterministik untuk:
  - `HybridizeSeedJob` (verifikasi 6 resep hibrida & *half-up rounding*).
  - `PlotEnvironmentTickJob` (drain air, `DroughtResist`, `DripPipe -35%`, `HeatStress 0.15x`).
  - `WorkerAmbientMoodJob` (`Hunger`, trait/background, bencana).
  - `NegotiationEvalJob` & `MarketTransactionService` (Accepted / Counter-Offer `-20%` / Rejected / penalti pemerasan `> 1.35x`).
  - `EconomyCaps` (clamp koin, bibit, gudang, pangan, gaji, biaya rekrut).

### Sprint 4B — Refactor Inti, Fix Gameplay, Autosave & Telemetri
- Pecah tanggung jawab dari `GameManager.cs` ke layanan terpisah:
  - `ClimateService` (iklim 4 hari, pergantian cuaca, peringatan blok).
  - `EconomyService` (kas, pangan, gudang, gaji, kontrak Tukang Manusia).
  - `SaveLoadService` (**1-slot `JsonUtility` autosave** tiap fajar & akhir siklus + tombol *Lanjutkan*).
  - `SessionTelemetryLogger` (JSON lokal di `Application.persistentDataPath` untuk bahan juri).
- Perbaiki 3 bug terverifikasi:
  - Pindahkan `_completedInboundIds.Add(ev.eventId)` ke callback penyelesaian modal.
  - Remap kecepatan simulasi (`Space = Pause`, `1/2/3 = 1x/2x/3x`).
  - Terapkan syarat Victory ganda (`Trust >= 80 && (CurrentCycle >= 5 || HasDripPipe || HasHeatCanopy)`).
- Pasang pool event `InboundVisit` berulang Hari 5–12 (konten Wendy) dan tampilkan 1 baris *"Sudut Pandang Pembeli"* di Mini Debrief.

### Sprint 4C — Migrasi URP, uGUI/TMP Fase 1 & `AudioHookBridge`
- Pasang paket **URP** dan **`com.unity.ugui` (TextMeshPro)** via Package Manager Unity 6.4 (jangan menebak semver manual di `manifest.json`).
- Buat `URP Asset` + `Global Volume` (`ACES/AgX` tonemapping + `DepthOfField` Tilt-Shift ringan) + aktifkan *Cast Shadows* pada sprite 2D.
- Migrasikan **4 layar Fase 1** dari IMGUI ke **uGUI + TMP** berdasarkan `UI_SPEC_v0.9.md` Erza:
  1. Start Screen (dengan tombol *Lanjutkan* dari autosave)
  2. HUD utama (status iklim 4 hari, kas/pangan/trust, kecepatan `1x/2x/3x`, antrean notif `[!]` kanan 4 slot tetap)
  3. `TradeEventModalUI` (soft pause, 1 baris sudut pandang pembeli di Mini Debrief)
  4. `DebriefUI` (panah sebab-akibat, Victory, Game Over)
  *(Overlay Inventaris 3 Tab, Rekrut/Dossier, dan Tata Letak sementara tetap fungsional sampai Fase 2 `v0.9.5`/`v1.0`).*
- Implementasikan `AudioHookBridge` + `AudioMixer` (`Master`, `BGM`, `SFX`, `AMB`) berlangganan `GameEvents.OnAudioHook` + transisi crossfade BGM antar fase & iklim.

### Sprint 4D — Evidence Gate & Verifikasi Build
- Jalankan seluruh EditMode unit tests (target: 100% pass).
- Lakukan uji build **PC Standalone Windows (`.exe`)** dan **WebGL** (0 compile error).
- Lakukan *dry-run* demo 5–10 menit memakai `2x`/`3x` + `> Percepat Pagi`, verifikasi *autosave → reload → Lanjutkan*, dan cek file telemetri JSON terbentuk.
- Jalankan `secret_scan.sh` sebelum tag rilis `v0.9`.

---

## 4. Checklist Pembukaan Pertama di Unity Hub (`Aji1412/borderland-harvest`)
1. `git clone https://github.com/Aji1412/borderland-harvest.git`
2. Buka **Unity Hub** → **Add** → **Add project from disk** → pilih folder `borderland-harvest` → buka dengan **Unity 6.4 (`6000.4.x`)**.
3. Tunggu Unity men-generate `Library/`, `ProjectSettings/*.asset`, dan file `.meta` secara otomatis hingga kompilasi selesai (`0` error merah).
4. Jalankan menu **`Borderland Harvest > 0. Install & Enable New Input System (Fix Warning)`** (restart Unity bila diminta).
5. Jalankan menu **`Borderland Harvest > 1. Build All Data & 2.5D Placeholder Scene`**.
6. Tekan **Play** untuk memastikan baseline `v0.8` berjalan utuh.
7. Commit dan push hasil generate `.meta` & `ProjectSettings/` sebagai commit baseline Unity lokal **sebelum** memulai Sprint 4A.
