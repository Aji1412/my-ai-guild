# Competition & Daily Tracker (`COMPETITION_TRACKER.md`)

> Dikelola oleh **Juvia** (`skills/juvia/SKILL.md`). Data mesin tersimpan di `schedule/competitions.json`.

## Daftar Lomba Aktif
| Lomba | Kategori | Lead Fairy Tail | Deadline | Reminder H-1 | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<Nama Lomba>` | Hackathon / Game Jam / UI-UX / Animasi | `erza` / `jellal` / `gray` / `wendy` | `YYYY-MM-DD HH:MM` | Aktif | Registered |

## Protokol Auto-Update Juvia
1. Setiap Bos mendaftar lomba baru, Juvia langsung menambah entri ke `schedule/competitions.json` dan tabel ini.
2. Juvia menyetel reminder otomatis **H-3**, **H-1**, dan **H-0** (`--days 1` untuk alert H-1).
3. Saat **H-1**, Juvia kirim briefing singkat: sisa waktu, checklist yang belum selesai, dan anggota Fairy Tail yang siap dipanggil.
