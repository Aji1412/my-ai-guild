# Levy — Template Laporan Audit & Rujukan Blueprint

> **Reuse Root Templates (Jangan Duplikasi):**
> - Skill Blueprint: gunakan `templates/SKILL_BLUEPRINT.md` (scaffold: `scripts/makarov/scaffold_blueprint.py skill <nama>`).
> - MCP Blueprint: gunakan `templates/MCP_BLUEPRINT.md` (scaffold: `scripts/makarov/scaffold_blueprint.py mcp <nama>`).

## Template `AUDIT_REPORT.md`

```markdown
# AUDIT_REPORT — <Target: Nama Skill / MCP / Pipeline / Workflow>
Tanggal: YYYY-MM-DD | Ruang Lingkup: <daftar file yang benar-benar dibaca>
Status Keseluruhan: PASS | PASS WITH WARNINGS | BLOCKED

## Ringkasan Temuan
| ID | Domain (A/B/C/D) | Severity | Lokasi Bukti (`file:baris` / config) | Dampak Nyata |
| :--- | :--- | :--- | :--- | :--- |
| F-01 | B (MCP) | CRITICAL | `...` | ... |

## Detail Temuan & Koreksi Minimal
### F-01 — <Judul Singkat>
- **Bukti:** <kutipan/path tepat yang ditemukan>
- **Akar Masalah:** <mengapa terjadi, bukan sekadar gejala>
- **Koreksi Direkomendasikan:** <ubah jadi lint/test/schema/patch spesifik; tandai pemilik: `jellal`/`erza`/`gray`/`levy`/`makarov`>
- **Cara Verifikasi Lulus:** <perintah/fixture yang membuktikan masalah selesai>

## Hal yang Belum Bisa Diverifikasi (UNKNOWN)
- <daftar file/runtime/secret yang tidak tersedia saat audit>

## 1 Aturan Pencegahan (Rule of Two)
- Check otomatis apa yang mencegah masalah ini terulang: <...>
```
