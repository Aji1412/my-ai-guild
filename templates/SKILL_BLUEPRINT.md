# Skill Creation Blueprint (`SKILL_BLUEPRINT.md`)

> **Wajib diisi oleh `makarov` sebelum membuat skill baru.** Dilarang membuat `SKILL.md` tanpa landasan jelas dan cek anti-overlap.

## 1. Landasan (Foundation & Justification)
- **Skill Name:** `<nama-skill-kebab-case>`
- **Pemilik / Anggota Fairy Tail:** `<makarov | erza | jellal | wendy | gray | juvia>`
- **Masalah Nyata yang Diselesaikan:** `<Kenapa skill/reference yang sudah ada belum cukup?>`
- **Cek Anti-Overlap (Wajib):**
  - [ ] Sudah cek `list_skills` & `skills/*/SKILL.md` — tidak duplikat dengan skill aktif.
  - [ ] Apakah cukup jadi file baru di `skills/<anggota>/references/<topik>.md`? *(Jika YA -> JANGAN buat skill global baru agar pajak token tetap 0!)*
- **Target Anggaran Token:** `SKILL.md` maksimal `< 80` baris; detail mendalam dipindah ke `references/*.md`.

## 2. Placeholder Kontrak `SKILL.md`
```markdown
---
name: <nama-skill>
description: <Ringkasan 1 kalimat>. Use when <kondisi pemicu spesifik>. Not for <domain yang dilarang/milik anggota lain>.
---
# <Judul Skill>

## Core Rules
1. **<Aturan 1>:** <Instruksi konkret & dapat diverifikasi>
2. **<Aturan 2>:** <Batas keamanan / kualitas / manual craft>
3. **<Aturan 3>:** <Format output atau handoff ke anggota lain>

## Progressive Disclosure References
- `references/<file-1>.md` — <Kapan file ini perlu dibuka>
- `references/<file-2>.md` — <Kapan file ini perlu dibuka>
```

## 3. Eval & Trigger Test Cases (Standar Anthropic `skill-creator`)
- **Positive Trigger #1:** `<Prompt nyata yang HARUS memicu skill ini>` -> Expected: `<hasil terukur>`
- **Positive Trigger #2:** `<Variasi prompt lain yang HARUS memicu skill ini>` -> Expected: `<hasil terukur>`
- **Negative / Edge Trigger:** `<Prompt domain lain yang DILARANG memicu skill ini>` -> Expected: `<ditolak / di-route ke anggota lain>`

## 4. Verifikasi & Pendaftaran
- [ ] File `SKILL.md` < 80 baris & memiliki `Use when...` + `Not for...` teroptimasi.
- [ ] Lulus 2 positive eval + 1 negative trigger test.
- [ ] Disinkronkan via `save_skill` (hanya jika benar-benar skill global baru).
- [ ] `registry.json`, `AGENTS.md`, dan `STATE.md` diperbarui.
