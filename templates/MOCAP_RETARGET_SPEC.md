# MOCAP_RETARGET_SPEC — Kontrak Retargeting Animasi (Gray)

> Isi 1 file per klip gerak di folder Dungeon (`~/dungeons/blender-shorts/specs/<nama_klip>.md`), bukan di Control Plane `my-ai-guild`.
> Prinsip: *motion is data, not code* — satu spesifikasi per klip agar revisi tetap presisi dan hemat token.

## 1. Metadata & Lisensi
- **Clip Name / Action Name:** `<nama_klip>` / `<ACT_NamaKlip>`
- **Source Video (Dungeon path):** `<plates/nama_klip/source.mp4>`
- **Target Blender File (Dungeon path):** `<scenes/nama_klip_work.blend>`
- **Blender Version:** `<5.2 LTS / 4.5 LTS>` (Cek Slotted Actions API jika >= 4.4 / 5.0)
- **Estimator Tool:** `<VideoIntoBlenderModel (Apache-2.0) / GVHMR+SMPL-X (Non-Commercial!) / FreeMoCap / Lainnya>`
- **Status Komersial Proyek:** `<Komersial / Non-Komersial / Prototipe Internal>` *(verifikasi lisensi bobot AI & SMPL-X)*
- **Source FPS -> Target FPS:** `<30>` -> `<24>` *(C1 spline unrolled quaternions; catat jika game loop butuh 30/60)*
- **Karakter / Jumlah Performer:** `<1 karakter / 2 karakter (left|right, incam gravity-aligned)>`

## 2. Profil Rig Target (`rig_profile`)
- **Armature Name:** `<RIG_Hero>`
- **Tipe Rig:** `<Mixamo FK / Rigify / Intermediate Helper / Custom>`
- **Rest Pose Source vs Target:** `<T-pose>` vs `<A-pose -> Current T-pose saat retarget>`
- **Rotation Mode:** `<QUATERNION / XYZ Euler>`
- **Translating Root Bone (FK):** `<Hips>` *(satu-satunya tulang translation untuk Mixamo FK)*
- **Ground Height (`Z`) & Applied Scale:** `Z = 0.0`, Scale = `(1.0, 1.0, 1.0)`
- **Catatan Bone Head:** `Hand` bone = posisi *wrist* (pergelangan), bukan ujung jari.

## 3. Peta Tulang (Bone Map)
| Bagian | Source Bone | Target Bone | Channel | Catatan |
| :--- | :--- | :--- | :--- | :--- |
| Root/Hips | `<Hips / Pelvis>` | `<mixamorig:Hips / torso>` | Loc + Rot | Ground/height anchor |
| Spine / Chest | `<Spine / Spine1 / Spine2>` | `<...>` | Rot | |
| Neck / Head | `<Neck / Head>` | `<...>` | Rot | Ukur guard tangan vs kepala |
| L/R Shoulder-Arm | `<LeftArm / LeftForeArm / LeftHand>` | `<...>` | Rot | Koreksi = rotasi kaku dari bahu |
| L/R Hip-Leg-Foot | `<LeftUpLeg / LeftLeg / LeftFoot / LeftToeBase>` | `<...>` | Rot | Foot-lock pada frame tumpuan |
| Fingers / Face | `<Hand / ARKit 52 (opsional)>` | `<...>` | Rot / Morph | Atau override `fists` |

## 4. Beat Sheet & Kontak Kaki (Diisi dari Angka Estimator)
| Window Frame (dst_fps) | Beat / Aksi | Support Foot (`L`/`R`/`Both`/`None`) | Hand/Fist Override | Rest Blend | Marker Audio DAW |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1–24` | T-pose awal | `Both` | `open/relaxed` | `start` | — |
| `<f1–f2>` | `<aksi 1>` | `<L/R/Both/None>` | `<relaxed/fist>` | — | `[FOLEY] footstep_L` |
| `<f3–f4>` | `<aksi puncak>` | `<None jika lompat>` | `<fist>` | — | `[SFX] whoosh` |
| `<end-24–end>` | T-pose akhir | `Both` | `open/relaxed` | `end` | — |

## 5. Parameter Cleanup & Tuning
- **GVHMR postproc (jika dipakai):** `--postproc feet` *(jangan `full`)*
- **Foot tilt cap:** `<= 12°` (median frame statis)
- **Pin transition smoothing:** `<1–2 frame>`
- **Action smoothing window:** `<3–5 frame>` *(jangan lebar di puncak pukulan/tendangan)*
- **Arm overrides (jika occluded):** `<none / deskripsi window frame + target rotasi>`
- **Status freeze:** `<bagian yang sudah ACC dan dilarang diubah pada pass berikutnya>`

## 6. Gerbang QA & Handoff
- [ ] Frame rate & color management terkunci (`24 fps` + `AgX` atau `dst_fps` game disepakati)
- [ ] Numerik lulus: tidak ada tulang meledak, *hip pop*, *foot skate*, atau *root drift*
- [ ] Mesh collision BVH lulus (wajib jika 2 karakter)
- [ ] Visual QA lulus: playblast / screenshot side-by-side dengan video referensi ditinjau Bos
- [ ] Bake bersih (`only_selected=True`, `visual_keying=True`, `clear_constraints=True`, cek `action_slot` di 5.x)
- [ ] `export_sound_handoff.py` dijalankan (`audio_cue_sheet.csv`, `reaper_markers.csv`, proxy burn-in)
- [ ] Export `.glb`/`.fbx` ke Dungeon (`~/dungeons/blender-shorts` atau repo Unity/WebXR Jellal)
