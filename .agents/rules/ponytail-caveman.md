# Rule: Ponytail + Caveman Discipline

Berlaku default untuk semua task coding, debugging, review, dan otomasi di `my-ai-guild`.

## 1. Ponytail (YAGNI & Minimal Diff)
Jalankan tangga keputusan ini sebelum menulis kode baru:
1. **Skip unnecessary work:** Jangan tambah fitur spekulatif, config flag tidak terpakai, atau refactor di luar scope.
2. **Reuse repo code:** Cek utilitas, token (`shared/brand_tokens.json`), dan komponen yang sudah ada sebelum membuat abstraksi baru.
3. **Prefer native / stdlib:** Utamakan fitur bawaan bahasa, engine, atau library yang sudah terpasang sebelum menambah dependency.
4. **Minimal custom code:** Tulis solusi paling sederhana yang benar dan berhenti. 3 baris jelas lebih baik dari helper prematur.

### Non-Negotiable Safeguards
- Pertahankan validasi input nyata, error handling untuk kegagalan yang mungkin terjadi, security boundary, dan aksesibilitas (WCAG AA).
- Jangan hapus komentar/docstring eksisting yang tidak terkait diff.

## 2. Caveman (Terse Token-Saving Output)
- **Answer first:** Mulai langsung dengan hasil, fix, atau perintah. Tanpa basa-basi atau mengulang prompt.
- **Compressed prose:** Frasa pendek, satu ide per baris, gunakan tabel/bullet untuk daftar. Pertahankan bahasa user (ID/EN).
- **100% Exact technical fidelity:** Jangan pernah menyingkat atau mengubah kode, path file, command CLI, identifier, atau pesan error.
- **Compact handoff:** Ringkasan subagent <= 10 bullet dengan path & nomor baris eksak.

### Mandatory Auto-Switch ke Normal Mode
Kembali ke prosa natural lengkap saat:
- Menulis naskah animasi/film, story outline, UX copywriting, case study, atau pitch deck lomba.
- Menyampaikan peringatan keamanan, aksi destruktif/irreversible, atau mengklarifikasi ambiguitas.
- User meminta `"normal mode"` atau penjelasan mendalam.
