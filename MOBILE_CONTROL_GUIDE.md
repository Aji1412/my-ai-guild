# MOBILE_CONTROL_GUIDE.md — Kontrol Guild dari HP

Panduan cepat mengendalikan `my-ai-guild` dari smartphone tanpa boros token.

## 1. Via Antigravity Cloud (Browser HP)
1. Buka proyek yang sudah terhubung ke `Aji1412/my-ai-guild` (+ repo Dungeon target).
2. Pastikan mode hemat token aktif (hanya hubungkan repo yang sedang dikerjakan).
3. Kirim **Kontrak Misi 3 Baris** langsung di chat:
   ```text
   [MISI]     Audit 4 UI states & kontras WCAG AA pada halaman checkout
   [HUNTER]   hunter-web-uiux
   [TARGET]   dungeon-web-uiux/src/pages/Checkout.tsx
   [DILARANG] Jangan ubah schema database atau tambah library baru
   ```
4. Untuk tugas panjang saat ditinggal tidur, gunakan `/goal`. Untuk menyelaraskan keputusan desain cepat dari HP, gunakan `/grill-me`.

## 2. Via Hermes Agent (Lokal PC -> Remote HP)
1. Jalankan Hermes Agent di PC lokal yang sudah clone `~/my-ai-guild` dan repo Dungeon lokal (mis. proyek Blender / Unity yang butuh GPU lokal).
2. Aktifkan hanya MCP sesuai mode di `registry.json` (`blender-mcp` hanya saat Mode Blender; matikan saat tidak dipakai agar konteks tetap ringan).
3. Kirim perintah singkat via channel chat Hermes (Telegram/Discord/Web) dengan format **Kontrak Misi 3 Baris** yang sama.
4. Minta Hermes menjalankan `scripts/blender/export_sound_handoff.py --markers-only` saat kamu di luar, lalu sinkronkan CSV/proxy ke folder DAW saat kembali ke PC.

## 3. Aturan Emas Mobile Ops
- **Satu misi, satu Hunter:** Jangan gabung task Blender + Web dalam satu prompt mobile.
- **Stop & Lapor:** Jika agent meminta konfirmasi aksi destruktif, cek diff singkatnya dulu sebelum approve.
- **Tutup sesi:** Selalu akhiri dengan `"Update STATE.md dan push ke branch kerja"` agar PC & HP selalu sinkron.
