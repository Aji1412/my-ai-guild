# MOBILE_CONTROL_GUIDE.md — Kontrol Fairy Tail dari HP

Panduan cepat mengendalikan markas **Fairy Tail** dari HP via Antigravity Cloud & Hermes Agent.

## 1. Via Antigravity Cloud (Browser HP)
1. Buka proyek yang terhubung ke `Aji1412/my-ai-guild` (+ repo Dungeon target).
2. Kirim **Kontrak Misi 3 Baris** langsung ke anggota yang tepat:
   ```text
   [MISI]     Tambah jadwal Hackathon UI/UX tanggal 2026-12-15 & set reminder H-1
   [HUNTER]   juvia
   [TARGET]   schedule/competitions.json + export .ics
   [DILARANG] Jangan hapus jadwal lomba yang sudah ada
   ```
3. Jika bingung memilih siapa atau ingin penjelasan super jelas, panggil **`makarov`** (otomatis menjawab dengan struktur **ASD-STE100**).

## 2. Reminder H-1 Otomatis dari HP (Juvia)
- Jalankan cron harian di PC lokal (Hermes) atau manual cek:
  ```bash
  python3 scripts/juvia/check_reminders.py --days 1 --export-ics schedule/fairy_tail_events.ics
  ```
- Jika plugin **Google Calendar** (`gcalendar`) diaktifkan di Antigravity, Juvia bisa langsung membuat event + alarm **H-1 (24 jam sebelum deadline)** ke kalender HP Bos.
- Alternatif 0-plugin: import `schedule/fairy_tail_events.ics` sekali klik ke Google Calendar / Apple Calendar di HP.

## 3. Night-Shift Automation (Overnight Ideas, Scripts & 3D Prep)
- **Jalur Cloud Resmi:** Gunakan fitur **`Automations`** atau **`/goal`** bawaan Antigravity untuk tugas malam yang terukur.
- **Jalur PC Lokal (`sleepytoken`):** Boleh dijalankan di PC lokal untuk menyuruh **`wendy`** (kumpulkan ide & shot list), **`gray`** (tulis script `bpy` prosedural), atau **`jellal`** (side-project) memakai **model lokal (Ollama) atau API key resmi** milikmu. **Dilarang** mengekstrak OAuth token Antigravity di luar runtime resmi.

## 4. Aturan Emas Mobile Ops
- **Satu misi, satu anggota Fairy Tail:** `makarov`, `erza`, `jellal`, `wendy`, `gray`, `juvia`, atau `freed`.
- **Tutup sesi:** Akhiri dengan `"Update STATE.md dan push ke main"`.
