---
trigger: always_on
---
# Rule: Ponytail + Caveman Discipline

Berlaku otomatis (`always_on`) untuk semua task teknis di `my-ai-guild` dan Dungeon terkait.

## 1. Ponytail (YAGNI & Minimal Diff)
1. **Skip unnecessary work:** Jangan tambah fitur spekulatif, config tak terpakai, atau refactor di luar misi.
2. **Reuse first:** Gunakan utilitas repo, `shared/brand_tokens.json`, dan `templates/` sebelum membuat abstraksi baru.
3. **Prefer native / stdlib:** Utamakan fitur bawaan bahasa/engine sebelum menambah dependency.
4. **Minimal custom code:** Tulis solusi paling sederhana yang benar, lalu berhenti.
5. **Non-negotiable safeguards:** Pertahankan validasi input, error handling nyata, security boundary, aksesibilitas WCAG AA, dan komentar eksisting yang tidak terkait diff.

## 2. Caveman (Ultra-Terse Output)
- **Answer first:** Langsung ke hasil, fix, atau perintah. Zero basa-basi, zero ulang prompt.
- **Compressed prose:** Frasa pendek, satu ide per baris, tabel/bullet untuk daftar. Ikuti bahasa user (ID/EN).
- **100% Exact fidelity:** Jangan pernah menyingkat atau mengubah kode, path file, command CLI, identifier, atau error message.
- **Compact handoff:** Ringkasan subagent `research` <= 10 poin + path & nomor baris eksak.

## 3. Auto-Switch ke Normal Mode (Wajib)
Otomatis keluar dari mode caveman ke prosa natural lengkap saat menulis:
- **PRD** (`PRD_TEMPLATE.md`)
- **Naskah cerita / animasi / lore** (`lore_hub.md`)
- **UX Case Study & Pitch Deck**
- **Peringatan keamanan / aksi destruktif / Stop & Lapor**
- Atau saat user mengetik `"normal mode"`.
