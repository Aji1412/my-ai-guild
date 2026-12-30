# Gray — Automated OpenCV Visual QA Loop (3D Modeling)

Wajib dijalankan **setiap kali model 3D selesai diubah** (baik lewat Blender MCP, skrip `bpy`, maupun render turntable).

## 5 Aturan Wajib
1. **Lock Kamera, Fokus & Cahaya:** Gunakan sudut kamera, focal length (`--lens 50`), jarak (`--distance`), titik target, `AgX`, dan 3-point lighting netral tetap agar setiap render sejajar pixel-per-pixel (`scripts/blender/render_qa_4views.py`).
2. **Diagnostik OpenCV Otomatis (Lokal Python):** Jalankan `scripts/blender/visual_qa_cv.py` untuk menghasilkan:
   - Perbandingan **kontur hitam-putih** (`REF` vs `CUR`) + overlay selisih kontur (`Red=REF missing`, `Cyan=CUR extra`, `White=match`).
   - **Peta panas perbedaan** (*heatmap* `INFERNO`) + metrik `MAE`, `RMSE`, `Diff%`, dan `EdgeIoU`.
   - **Zoom area bermasalah** otomatis (bounding box rata-rata diff tertinggi: `REF` | `CUR` | `ROI DIFF`).
   - **Gabungan 4 sudut** (`Front 0° / 45° / Side 90° / Back 180°`).
3. **Hemat Token (Maks. 1–2 Gambar per Putaran):** Semua perhitungan berjalan lokal di Python + OpenCV. Setiap putaran, **hanya baca 1–2 gambar gabungan** (`diag_diff.png` + opsional `diag_4views.png`) — **dilarang** membaca puluhan gambar beresolusi tinggi berulang-ulang.
4. **Perbaiki Geometri/Model, Dilarang Curang:** Perbaiki mesh, proporsi, topologi, UV, atau shader sesuai gambar diagnostik. **Dilarang keras** menggeser kamera, mengubah focal length/cahaya, atau menutupi bagian bermasalah agar terlihat benar.
5. **Batas Stop-Gate (Maks. 3 Putaran / 2x Stagnan):**
   - Maksimal **3 putaran** perbaikan otomatis berturut-turut.
   - Jika **2 putaran berturut-turut** tidak ada perbaikan jelas (`MAE` turun `< 2%` **dan** `EdgeIoU` naik `< 0.01`), atau setelah putaran ke-3 selesai: **STOP segera**, kirim gambar perbandingan sebelum & sesudah + `qa_state.json` ke Bos untuk konfirmasi lanjut/berhenti.

## Command Standar (Simpan Output di Folder Dungeon!)
```bash
# 1) Render 4 sudut sejajar (Blender)
blender --background <model.blend> --python scripts/blender/render_qa_4views.py -- \
  --out-dir <dungeon>/qa_renders/r01 --distance 3.6 --lens 50 --target 0,0,0.9

# 2) Buat maks. 2 gambar diagnostik + cek stop-gate
python3 scripts/blender/visual_qa_cv.py diagnose \
  --ref <dungeon>/qa_renders/ref_front.png \
  --cur <dungeon>/qa_renders/r01/qa_front.png \
  --views <dungeon>/qa_renders/r01/qa_front.png <dungeon>/qa_renders/r01/qa_45.png \
          <dungeon>/qa_renders/r01/qa_side.png <dungeon>/qa_renders/r01/qa_back.png \
  --out <dungeon>/qa_renders/r01/diag_diff.png \
  --out-views <dungeon>/qa_renders/r01/diag_4views.png \
  --state <dungeon>/qa_renders/qa_state.json
```

## Guardrail Hygiene
- Jangan simpan `.png` hasil render QA di dalam `my-ai-guild`; arahkan `--out-dir` / `--out` selalu ke folder Dungeon (atau `scratch/` saat uji lokal).
- Uji mandiri script kapan saja: `python3 scripts/blender/visual_qa_cv.py self-test --out-dir /tmp/gray_qa_test`.
