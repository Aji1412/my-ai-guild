# Gray — Protokol Animasi Rig via MCP & AI Video Mocap

> Standar operasional `gray` untuk (A) animasi langsung ke rig lewat Blender MCP, dan (B) konversi video/AI video mocap ke rig Blender secara hemat token dan bebas artefak.
> Adaptasi pola teruji dari `squall01337/mixamo-llm-mocap` (spec-driven retarget, foot-pinning, QA tertutup) & dokumentasi resmi Blender 5.x + `ahujasid/mcp-for-blender`.

---

## 0. Aturan Emas & Anti-Pemborosan Token
1. **Dilarang spam keyframe per-frame lewat LLM/MCP.** Jangan pernah meminta LLM menulis ratusan tool-call atau JSON koordinat tulang tiap frame.
2. **Deterministic First (`0` token LLM):** Jalankan AI pose estimator secara offline (`Python`/add-on) atau tulis **1 script `bpy` parametrik**. MCP hanya dipakai untuk inspeksi, eksekusi script, retarget, bake, dan screenshot QA.
3. **Lock Frame 0 & Control Plane:** Kunci `24 fps` + `AgX` sebelum memasukkan animasi (kecuali `dst_fps` game loop dicatat eksplisit di spec). Simpan `.mp4`, `.blend`, `.bvh`, `.fbx`, `.glb`, `.npz` di **Dungeon** (`~/dungeons/blender-shorts`), jangan di `my-ai-guild`.
4. **Cek Versi Blender API (Wajib!):**
   - **Blender 4.4 / 5.x (termasuk 5.2 LTS):** `action.fcurves`, `action.groups`, dan `action.id_root` **sudah dihapus di Blender 5.0**. Wajib pakai **Slotted Actions API**:
     ```python
     from bpy_extras import anim_utils
     ad = armature_obj.animation_data
     channelbag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
     fcurves = channelbag.fcurves  # atau anim_utils.action_ensure_channelbag_for_slot()
     ```
   - Di Blender 5.2 LTS, preferensi `Only Insert Available` aktif default — pastikan channel keyframe sudah ada atau tangani eksplisit saat `keyframe_insert`.
5. **Audio Final Tetap Manual:** Tag marker `[FOLEY]`/`[SFX]`/`[AMB]`/`[BGM]`/`[VO]` di timeline, jalankan `scripts/blender/export_sound_handoff.py` untuk **Bos (DAW `48kHz / 24-bit WAV`)**.

---

## 1. Pilihan Eksekutor MCP: Live GUI vs Headless
| Kebutuhan | Tool | Catatan |
| :--- | :--- | :--- |
| Edit interaktif, cek silhouette viewport | `ahujasid/mcp-for-blender` (PyPI: `mcp-for-blender`, ex `blender-mcp`, GPL-3.0) | Tool inti: `get_scene_info`, `execute_blender_code`, `get_viewport_screenshot` |
| Batch headless, snapshot & exact rollback | `anomalyco/baku` (opsional, GPL-3.0-or-later) | Warm daemon + Psychoscript (JS `bpy`), Linux x86_64 & macOS Apple Silicon (Windows build source). **Installer `curl \| sh` wajib persetujuan Bos.** |

---

## 2. Jalur A — Animasi ke Rig via Blender MCP (Keypose / Procedural)
Gunakan saat belum ada video referensi atau untuk animasi stylized/mekanis/cycle (`idle`, `walk`, `breath`, kamera).

1. **Inspeksi Rig (Wajib dulu):** Panggil `get_scene_info` (atau dump profil rig via 1 script `bpy`). Catat:
   - Nama armature & tipe rig (`Rigify`, `Mixamo`, custom FK/IK).
   - Mode rotasi tulang (`QUATERNION` vs `XYZ` Euler) & rest pose (`T-pose` vs `A-pose`).
   - Scale objek = `(1, 1, 1)` (applied), posisi lantai `Z = 0`, nama tulang root/hips.
2. **Checkpoint / Backup:** Simpan salinan `.blend` (mis. `shot_v01_rigcheck.blend`) atau snapshot `baku` sebelum memodifikasi keyframe.
3. **Blocking Stepped (dari `templates/SHOT_LIST_TEMPLATE.csv`):** Kirim **1 blok `execute_blender_code`** yang mengisi pose kunci (`CONSTANT` interpolation) pada beat utama (anticipation -> contact -> extreme -> settle).
4. **Visual QA Gerbang 1:** Panggil `get_viewport_screenshot` (angle kamera + 3/4/side). Cek siluet, pusat gravitasi, dan kaki tidak menembus lantai. Perbaiki *sebelum* masuk spline.
5. **Procedural Motion / Cycle:** Untuk gerakan berulang atau secondary motion (napas, ayunan bahu, kepala menoleh), tulis 1 fungsi matematika (`sin`/spring/curve) di script `bpy`, bukan tebak frame satu-satu.
6. **Spline & NLA Layering:** Ubah ke `BEZIER`/auto-clamped untuk menghaluskan transisi. Pisahkan aksi ke **NLA strip** (additive layer di Blender 5.x tetap lewat NLA atau di game engine).
7. **Bake & Export:** Bake ke 1 action bersih jika ada constraint, lalu ekspor `.glb`/`.fbx` ke Dungeon + jalankan handoff DAW.

---

## 3. Jalur B — AI Video Mocap -> Rig via Blender MCP (7 Gerbang)

```text
[00 Plate Video] -> [01 Estimator Offline (0 tok)] -> [02 MCP Import & Sync]
  -> [03 Spec Retarget] -> [04 Cleanup & Foot-Lock] -> [05 Bake + QA Numerik & Visual]
  -> [06 DAW Markers & Export Dungeon]
```

### Gerbang 00 — Kontrak Video / AI Video Plate
Aturan wajib agar hasil tracking tidak hancur (baik rekaman HP maupun output AI video seperti Seedance/Veo/I2V):
- **Kamera terkunci (locked tripod)**, pencahayaan rata, `720p–1080p`, `24–30 fps`, durasi `5–10 detik` per klip.
- **Full body + headroom** setiap frame (termasuk puncak lompatan/tendangan).
- **Pakaian ketat / jelas**, tanpa properti menutupi sendi, **tanpa alas kaki tebal** bila perlu akurasi ankle.
- **Bookend T-pose ~1 detik** di **awal dan akhir** video menghadap lurus kamera (jangkar rest pose & bukti identitas tidak meleset).
- **Dada & pinggul menghadap kamera** kecuali putaran memang bagian gerakan; tungkai jangan bersembunyi di belakang badan (limb occlusion tidak bisa ditebak estimator).
- **2 Karakter dalam 1 frame:** Mulai T-pose berdampingan dengan celah antar ujung jari, warna pakaian berbeda, **jangan pernah bertukar sisi frame** (pakai posisi kiri/kanan frame, bukan tracker ID yang mudah tertukar), jangan clinch/takedown. Evaluasi jarak **hanya di koordinat kamera (`incam`)** yang dikoreksi pitch terhadap gravitasi — **bukan** koordinat `world` terpisah tiap karakter.
- **Jangan percaya buta pada prompt AI video:** Model AI video sering menukar kiri/kanan atau mengubah T-pose jadi A-pose. Selalu ambil timing/beat dari angka hasil estimator, bukan dari teks prompt.

### Gerbang 01 — Estimasi Pose Offline (`0` Token LLM)
Pilih tool sesuai lisensi proyek & versi Blender:

| Tool | Lisensi & Kompatibilitas | Kapan Dipilih |
| :--- | :--- | :--- |
| **`VideoIntoBlenderModel` (`v2bm`)** | **Apache-2.0** (MediaPipe ~20 MB, **komersial aman**), CPU/CUDA/MPS, Blender 4.2+/5.2 LTS | **Default utama** proyek komersial/umum. 61-bone rig, hand/finger, stance foot-lock, 52 ARKit blendshapes, export `.glb`. |
| **`squall01337/mixamo-llm-mocap` + `zju3dv/GVHMR` (+ SMPL-X)** | Kode wrapper MIT; **bobot GVHMR non-commercial research & SMPL-X butuh registrasi MPI** (GPU ~8 GB VRAM) | Kualitas tinggi / akrobatik / pipeline headless spec-driven. **Pakai `--postproc feet`** (bukan `full`, agar kepalan tidak tertahan saat puncak pukulan). |
| **`FreeMoCap` (`freemocap_blender_addon`)** | Open-source, multi-kamera | Rekaman sendiri 2+ HP/webcam untuk mengurangi occlusion & depth error. |
| **`toyxyz_RGBMocap`** | Native Windows (ExMR/FlowHMR/GVHMR) | Workflow GUI Windows + live stream Blender. Cek pengaturan komersial FlowHMR sebelum produksi komersial. |
| **`Larenju-Rai/open-mocap-blender`** | Gratis, offline body+hands | **Hanya Blender <= 4.0.0** (tidak jalan di Blender 4.2+/5.x!). |

Output wajib tahap ini: file gerak (`BVH` / `FBX` / `NPZ` / `GLB`) + **ringkasan beat sheet numerik** (rentang frame diam, puncak kaki, kaki tumpuan).

### Gerbang 02 — MCP Import, Profil Rig & Normalisasi FPS
1. Buat salinan scene bersih dan impor klip mocap (via `execute_blender_code` atau `blender -b`).
2. Ukur & simpan **profil rig target**: panjang tulang, tinggi hips, tinggi lantai (`Z=0`), rest pose. **Ingat:** pada Blender/Mixamo, posisi world tulang `Hand` adalah posisi **pergelangan (wrist)**, bukan ujung jari — jangan salah hitung panjang lengan!
3. **Samakan Rest Pose:** Jika source T-pose (`Mixamo`/`SMPL`) dan target A-pose (`Rigify`), set target ke T-pose dulu dan pakai opsi `Current Pose` saat retarget.
4. **Resample FPS ke `24 fps` (atau `dst_fps` spec):** Gunakan interpolasi **C1 spline pada unrolled quaternions** (bukan interpolasi linear yang membuat patah kecepatan di tiap frame asli).

### Gerbang 03 — Spec-Driven Retargeting
Isi **`templates/MOCAP_RETARGET_SPEC.md`** (1 file kontrak per klip gerak — *motion is data, not code*).
- **Rig FK saja (mis. Mixamo):** `Hips` = **satu-satunya tulang yang menerima translasi (location)**; seluruh tulang lain = rotasi (`QUATERNION` atau konversi `XYZ Euler` saat retarget add-on seperti Rokoko memintanya).
- **Rigify / Control Rig kompleks:** Pakai **intermediate retarget rig** (duplicate tulang deform / Mixamo helper) atau bone map eksplisit ke kontrol FK/IK; jangan paksa constraint langsung ke ratusan tulang deform.
- Isi daftar fase **kaki tumpuan (`L` / `R` / `Both` / `None` saat melompat)** dan **window kepalan (`fists`)** di spec karena video tidak selalu akurat membaca dua hal itu.
- **Jangan asal percaya estimasi jari pada frame 720p full-body:** Jika tangan buram (30–50 px), pakai curl rileks/fist dari spec atau pass crop-hand detector terpisah.

### Gerbang 04 — Cleanup, Anti-Slide & Koreksi Berbasis Rotasi
Urutan pembersihan wajib ( **satu constraint per pass; bekukan bagian yang sudah disetujui!** ):
1. **Hapus bias miring kaki (foot tilt bias):** Estimator sering memiringkan kaki 0–12° secara konstan; koreksi median saat kaki dinyatakan diam (cap <= 12°).
2. **Ground Contact / Foot-Lock (Anti-Skate):**
   - Pada frame fase tumpuan, kunci ankle/ball pada lantai `Z=0` (pada rig FK, turunkan/sesuaikan tinggi `Hips` alih-alih memakai IK).
   - Haluskan transisi saat perpindahan kaki tumpuan (blend pendek) agar pinggul tidak menyentak (*jolt*).
   - Gunakan tinggi lantai hanya dari kontak teramati (bukan lompatan).
3. **Koreksi Pose Tungkai = ROTASI, BUKAN Translasi Sendi!**
   - Jika lengan terlalu rendah/tinggi atau menembus badan, **putar rantai tulang secara kaku dari sendi bahu/pinggul**.
   - **Dilarang** menggeser posisi elbow/wrist lalu menormalisasi panjang tulang (merusak lipatan pergelangan & jarak antar tangan).
   - Ukur tinggi tangan **relatif terhadap kepala/wajah**, bukan bahu (beda proporsi karakter bisa memicu false correction!).
4. **Filter & Smooth:**
   - Jalankan *Euler filter* (jika pakai Euler) / pastikan *quaternion sign continuity* (hindari flip 360°).
   - Terapkan smoothing ringan (`window <= 5` pada pukulan/tendangan cepat agar amplitude puncak tidak menyusut!).

### Gerbang 05 — Bake, QA Numerik & Visual QA
1. **Bake Action Bersih:**
   ```python
   # Pastikan Pose Mode & hanya tulang target terpilih di Blender
   bpy.ops.nla.bake(
       frame_start=start, frame_end=end,
       only_selected=True, visual_keying=True,
       clear_constraints=True, use_current_action=False,
       bake_types={'POSE'}
   )
   ```
   Setelah bake: cek `ad.action_slot` terpasang benar di Blender 5.x, hapus armature sumber sementara (atau pindahkan ke collection non-export).
2. **QA Numerik (Wajib sebelum review mata):**
   - Tidak ada tulang meledak (*exploded*) / skala berubah.
   - Tidak ada loncatan `Hips` (*hip pop*) atau *root drift* berlebih.
   - *Foot skate* minimal pada frame tumpuan.
   - Untuk 2 karakter: jalankan cek tabrakan mesh (BVH) — karakter 3D biasanya lebih tebal dari manusia di video sehingga nyaris-kena 2 cm bisa saling menembus!
3. **Visual QA (QA Numerik Lulus != Selesai):**
   - Render preview/playblast side-by-side dengan video asli pada beat kunci (atau `get_viewport_screenshot` multi-angle).
   - Minta Bos meninjau siluet & timing. Catat catatan revisi per window frame -> petakan ke field di `MOCAP_RETARGET_SPEC.md`, ubah **1 hal per pass**.

### Gerbang 06 — Handoff DAW Manual & Export Dungeon
1. Pasang timeline markers: `[FOLEY]` tepat di frame *footstep/contact/whoosh*, plus `[SFX]`, `[AMB]`, `[BGM]`, `[VO]`.
2. Export cue sheet, Reaper CSV, dan burn-in proxy:
   ```bash
   blender -b shot.blend -P scripts/blender/export_sound_handoff.py -- --out ./handoff --expected-fps 24 --playblast
   ```
3. Export `.glb`/`.fbx` (untuk **Jellal** Unity/WebXR/Three.js, aktifkan compression `meshopt`/`draco` bila target web di Blender 5.2) ke folder Dungeon.
4. Setelah Bos selesai mastering manual (`48kHz / 24-bit WAV`), mux lossless dengan `scripts/blender/master_mux_audio.sh`.

---

## 4. Ringkasan Jebakan Umum (Jangan Ulangi!)
| Jebakan | Solusi Wajib |
| :--- | :--- |
| `AttributeError: 'Action' object has no attribute 'fcurves'` | Blender 5.0+: pakai `bpy_extras.anim_utils.action_get_channelbag_for_slot()`. |
| Lengan terpelintir aneh saat retarget | Samakan A-pose (`Rigify`) <-> T-pose (`Mixamo`) pakai *Current Pose* sebelum retarget. |
| Pukulan berhenti/pelan di puncak (GVHMR) | Pakai `--postproc feet`, bukan `--postproc full`. |
| Pergelangan tangan terlipat patah setelah koreksi | Rotasi rantai bahu secara kaku; jangan translasi joint + re-normalize. |
| Kaki meluncur (*skate*) di lantai | Definisikan fase tumpuan di spec + kunci ankle / tinggi hips + transisi halus. |
| Dua petarung saling menembus / jarak salah | Bandingkan di frame `incam` (dikoreksi gravitasi) + cek kolisi mesh BVH. |
| `open-mocap-blender` crash | Add-on tersebut khusus Blender `<= 4.0.0`. Untuk 4.2+/5.x pakai `v2bm` atau `mixamo-llm-mocap`. |
| File berat masuk Git Control Plane | Simpan semua `.mp4`, `.blend`, `.bvh`, `.fbx`, `.glb`, `.npz` hanya di Dungeon repo. |
