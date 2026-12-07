# Stage Contract (`CONTEXT.md`) — ICM Template

> Copy file ini ke setiap folder tahap kerja (`01_<tahap>/CONTEXT.md`, `02_<tahap>/CONTEXT.md`) di dalam proyek Dungeon agar agent cukup membaca kontrak ini (`< 8.000` token) tanpa memindai seluruh repo.

## 1. Purpose
- **Stage:** `<01_...>`
- **Assigned Member:** `<makarov | erza | jellal | wendy | gray | juvia>`

## 2. Inputs (Exact Paths Only)
- **Working (Per-Run):** `<../00_inputs/brief.md>`
- **Reference (Factory / Stable):** `<~/fairy-tail-guild/shared/brand_tokens.json>`

## 3. Process
1. `<Langkah 1 konkret>`
2. `<Langkah 2 konkret>`

## 4. Outputs
- `<./output/<nama_file_hasil>>`

## 5. Check (Mandatory Stop Gate)
> Jangan lanjut ke tahap berikutnya jika belum `pass`. Jika gagal, tulis `check.md` dengan baris pertama `fail: <alasan>`.
- [ ] `<Syarat lulus objektif, mis. cargo test pass / WCAG AA >= 4.5:1 / QA render lolos>`
