# PIPELINE_PROTOCOL — Pipeline Modular 5-Gerbang Fairy Tail

> Gunakan template ini di awal proyek lintas anggota (salin ke folder Dungeon proyek, bukan simpan artefak berat di `my-ai-guild`).
> Prinsip: **satu gerbang = satu kontrak ringkas (`CONTEXT.md` < 8k token)**. Anggota tahap berikutnya baru jalan setelah gerbang sebelumnya lulus.

---

## 1. Info Proyek
- **Nama Proyek:** `<nama_proyek>`
- **Jenis Proyek:** `<Animasi 3D / Game / Unity XR / Web App / UI/UX / Riset>`
- **Repo / Folder Dungeon:** `<~/dungeons/nama-proyek>`
- **Gerbang Aktif (Modular — lewati yang `N/A`):** `[x] 01` `[ ] 02` `[ ] 03` `[ ] 04` `[ ] 05`
- **Status Komersial / Lisensi:** `<Komersial / Non-Komersial / Internal>`

---

## 2. Alur 5 Gerbang Berurutan

| Gerbang | Folder / Tahap | Anggota | Input | Output Wajib (Lulus Gerbang) | Boleh Dilewati Jika... |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `01_scope/` | **Makarov** | Ide mentah Bos (`idea_seed.py` bila perlu) | `PRD_TEMPLATE.md` atau `GDD_1PAGE.md` + daftar **non-goals** | Task 1-baris / bugfix kecil |
| **02** | `02_design/` | **Freed** / **Wendy** / **Erza** | Kontrak `01_scope/` | `02_breakdown/` (Freed), `lore_hub.md` + `SHOT_LIST_TEMPLATE.csv` (Wendy), `shared/brand_tokens.json` + UI spec (Erza) | Proyek murni backend/CLI tanpa riset/cerita/UI |
| **03** | `03_3d_sim/` | **Gray** | `SHOT_LIST_TEMPLATE.csv` / `ARTSTYLE_BLENDER_PLAN.md` | `.blend`/`.glb` (di Dungeon) + `MOCAP_RETARGET_SPEC.md` (bila mocap) + `audio_cue_sheet.csv` / `reaper_markers.csv` | Proyek tanpa aset/animasi 3D |
| **04** | `04_code/` | **Jellal** | `brand_tokens.json`, API/spec `02_design/`, `.glb` `03_3d_sim/` | Kode bersih (YAGNI) + `cargo test` / unit test lulus | Proyek murni film animasi / UI mockup tanpa kode |
| **05** | `05_audio/` | **Bos (Manual DAW)** | `reaper_markers.csv` + `playblast_burnin_proxy.mp4` | Master `48kHz / 24-bit WAV` -> mux `scripts/blender/master_mux_audio.sh` | Proyek tanpa audio / suara |

> **Catatan Asisten:** **Juvia** berjalan di samping pipeline (bukan penghalang gerbang) untuk deadline lomba, `.ics`, reminder H-1, dan ringkasan visual 1 halaman saat Bos butuh penjelasan.

---

## 3. Aturan Handoff Hemat Token (`CONTEXT.md` Per Gerbang)
Sebelum menyerahkan misi ke anggota berikutnya, tulis ringkasan pendek di `<gerbang>/CONTEXT.md` (target **<= 8.000 token**, idealnya 1 halaman):

```markdown
# CONTEXT — <0X_nama_tahap>
- **Status:** `[DONE / BLOCKED]`
- **Owner -> Next:** `<anggota_asal>` -> `<anggota_tujuan>`
- **Keputusan Terkunci (max 5 poin):**
  1. ...
- **File Kontrak (path eksak):**
  - `<path/file>`
- **Yang Tidak Boleh Diubah (Freeze):**
  - ...
- **Risiko / Catatan Terbuka:**
  - ...
```

**Larangan:**
- **Jangan** copy-paste seluruh riwayat chat panjang antar anggota.
- **Jangan** simpan `.blend`, `.unity`, `.mp4`, `.wav`, `node_modules/`, atau `target/` di repo Control Plane `my-ai-guild`.
- **Jangan** ganti audio final (`05_audio/`) dengan audio generasi AI.

---

## 4. Checklist Lulus Gerbang (Gate Check)
- [ ] **Gate 01 (`01_scope`):** Tujuan, target user, dan batasan (*non-goals*) sudah disetujui Bos.
- [ ] **Gate 02 (`02_design`):** Referensi riset / beat cerita / token desain WCAG AA sudah terkunci.
- [ ] **Gate 03 (`03_3d_sim`):** `24 fps` + `AgX` terkunci, Visual QA lulus, marker `[FOLEY]/[SFX]/[AMB]/[BGM]/[VO]` diekspor.
- [ ] **Gate 04 (`04_code`):** Minimal diff (Ponytail/YAGNI), build & test lulus, `secret_scan.sh` bersih.
- [ ] **Gate 05 (`05_audio`):** Master manual Bos (`48kHz / 24-bit WAV`, `-14 LUFS` web / `-23 LUFS` festival) sudah di-mux lossless.

---

## 5. Aturan Stop & Lapor
Hentikan pipeline dan lapor ke Bos jika:
1. Terjadi bentrok jobdesk antar anggota.
2. Ada pelanggaran aturan `[DILARANG]` (mis. audio final pakai AI atau file berat masuk Control Plane).
3. Ada aksi destruktif (hapus data, installer `curl | sh` tanpa izin).
4. Error berulang lebih dari 2x pada gerbang yang sama.
