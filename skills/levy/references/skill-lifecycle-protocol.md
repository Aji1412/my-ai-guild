# Levy — Skill Lifecycle Protocol (Add & Create Skills)

> Consolidated from `makarov/references/skill-architect.md` + Opsi A Lean MVP & Anthropic `skill-creator` standard.

## 1. Protokol Menambah / Mengadaptasi Skill Eksternal
Jalankan berurutan setiap kali Bos membawa repo GitHub, prompt pack, atau ide skill baru:

1. **Intake & Verifikasi Sumber:** Catat URL repo/sumber, lisensi, tanggal update, dan tujuan spesifik yang Bos inginkan. Tolak sumber yang tidak jelas asalnya atau meminta akses di luar otorisasi.
2. **Bedah Mekanisme (Anti-Copy-Paste):** Pisahkan menjadi 3 kategori:
   - **Prinsip universal** (bisa diadopsi sebagai aturan singkat atau referensi).
   - **Pola spesifik stack internal pembuat** (mis. larangan `useEffect` di Electron internal) -> **buang** kecuali stack Bos membutuhkannya.
   - **Tooling / dependensi berat** -> jangan pasang di `my-ai-guild`; bila perlu, catat untuk repo Dungeon terkait saja.
3. **Adaptasi ke Gaya & Batas Nyata Bos:**
   - Sesuaikan dengan batas storage SSD (< 50 GB), kuota token terbatas, PC Windows, dan pemisahan `my-ai-guild` (control plane) vs Dungeon.
   - Pastikan tidak melanggar aturan non-negotiable guild (manual DAW audio `48kHz/24-bit WAV`, target legal/terotorisasi, anti-slop UI).
4. **Cohesion & Collision Gate (`GABUNG` vs `PISAH`):**
   - **GABUNG** ke `skills/<member>/references/<topic>.md` (**0 pajak token global**) jika domain, mode komunikasi, dan kebutuhan MCP-nya sama dengan member yang sudah ada.
   - **PISAH** menjadi skill/agent global baru HANYA jika memenuhi ketiga syarat ini:
     1. Domain dan workflow berbeda secara fundamental (bukan sub-fitur kecil).
     2. Mode komunikasi atau kebutuhan akses MCP berkonflik dengan member yang ada.
     3. Tidak menyebabkan tumpang tindih trigger (`description`) setelah member lama diperbarui.
   - *Pengecualian:* Jika Bos secara eksplisit memerintahkan agent terpisah, `levy` wajib memetakan pemindahan baris tanggung jawab dari agent lama supaya tetap 1-to-1.
5. **Persetujuan Bos:** Tampilkan ringkasan (apa yang diambil, apa yang dibuang, keputusan `GABUNG` vs `PISAH`, dan dampak ke `SKILL.md` lama). Tunggu persetujuan Bos sebelum menulis/mengubah file.
6. **Registrasi & Uji:** Simpan file, perbarui `registry.json` (bila ada MCP/hak akses baru) dan `AGENTS.md` (bila agent baru), lalu jalankan Trigger Test.

## 2. Protokol Membuat Skill / MCP Baru dari Nol
- **Reuse root templates & scaffold:** Gunakan `templates/SKILL_BLUEPRINT.md` atau `templates/MCP_BLUEPRINT.md` (via `scripts/makarov/scaffold_blueprint.py skill|mcp <name>`).
- **MCP Access Gatekeeper Rule:** Setiap MCP di `registry.json` (`mcpAccessPolicy`) wajib mendeklarasikan `allowedMembers` dan `mode` sebelum diserahkan ke **`jellal`** untuk implementasi.
- **Validasi Struktur `SKILL.md`:**
  - YAML frontmatter hanya memakai field standar (`name`, `description`).
  - `name`: huruf kecil `a-z`, `0-9`, tanda hubung `-` saja, 1–5 kata, maksimal 64 karakter, sama persis dengan nama folder.
  - `description`: di bawah 1024 karakter, wajib memuat **apa yang dilakukan**, **frasa/konteks pemicu (positif)**, dan **batasan bukan-untuk-apa (negatif)**.
  - Isi `SKILL.md` ringkas (target `< 80` baris; pindahkan detail panjang ke `references/`). Gunakan *progressive disclosure*.
  - Hindari path lokal absolut spesifik satu mesin jika skill dipakai juga di Gemini Web.

## 3. 3-Fixture Eval (Minimum Opsi A)
- **Trigger Check:** 2 prompt positif (harus memicu skill ini) + 2 prompt negatif (harus memicu skill lain, bukan skill ini).
- **Quality Check (3 Fixture Tertutup):**
  - `working`: input valid lengkap -> hasil harus `PASS` dengan bukti.
  - `broken`: input punya 1–2 bug/kekurangan yang ditanam sengaja -> skill harus menangkapnya (bukan menebak lolos).
  - `holdout`: input kekurangan data kunci -> skill wajib mengeluarkan status `BLOCKED` dan menyebut data apa yang kurang (bukan mengarang jawaban).

## 4. Higiene Pemeliharaan (`/no-prose` Ringan & Audit Berkala)
- Tiap akhir sprint/lomba (bukan tiap hari agar hemat token), periksa ulang `SKILL.md` dan `AGENTS.md` terhadap kode/script nyata.
- Jika 1 paragraf aturan tidak pernah mencegah kesalahan nyata atau duplikat dengan skrip cek otomatis, usulkan penghapusannya untuk memangkas token.
