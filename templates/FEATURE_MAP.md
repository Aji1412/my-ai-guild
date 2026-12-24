# FEATURE_MAP — <Nama Proyek / Dungeon>
Tanggal update: YYYY-MM-DD | Sumber diverifikasi: <URL / path repo / commit>

## 1. Peta Fitur & Entry Point (Maks 10 Baris)
| Fitur / Layar | Entry File / Route | Selector DOM / Endpoint / Class | Pemilik |
| :--- | :--- | :--- | :--- |
| <contoh: HUD Utama> | `src/index.html` | `#canvas`, `#btn-trigger`, `window.LFEngine` | `jellal` |

## 2. Alur Data & Dependensi Kritis
- Input -> Proses -> Output (sebutkan file nyata, mis. `scene.js` -> `build.py` -> `dist/index.html`).
- Aset eksternal / API / MCP yang dibutuhkan (tandai mana yang butuh secret/key).

## 3. Cara Menjalankan Cek Otomatis (Smoke Check)
- Command: `<contoh: .\scripts\verify_lean.ps1>`
- Kriteria lulus: `<contoh: exit code 0, nol console error, tombol trigger bekerja>`

## 4. Batas Bukti & Hal yang Belum Diketahui (Unknowns)
- Terverifikasi: <daftar file/endpoint yang benar-benar dibaca>
- Belum diverifikasi: <bagian yang butuh uji runtime / akses tambahan>
