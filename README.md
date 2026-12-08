# Fairy Tail — Markas Guild Pusat (Control Plane)

Control Plane ringan lintas **Lokal (PC/Laptop/Hermes)** dan **Cloud (Antigravity/HP)**.
Murni menyimpan **otak, skill, SOP, template, jadwal lomba, script, dan dashboard 3D** — **dilarang** menyimpan aset proyek berat (`.blend`, `.unity`, `.mp4`, `.wav`, `node_modules/`).

## Guild vs Dungeon
| Konsep | Lokasi | Isi |
| :--- | :--- | :--- |
| **Markas Fairy Tail** | Repo ini (`Aji1412/my-ai-guild`) | `AGENTS.md`, `STATE.md`, `skills/`, `templates/`, `schedule/`, `scripts/`, `shared/`, `dashboard/` |
| **Dungeon (Proyek Nyata)** | Repo/folder proyek terpisah di lokal atau GitHub | Kode aplikasi, file `.blend`, proyek Unity/Java/WebXR, render video, proyek DAW |

## Roster Anggota Fairy Tail (6 Spesialis)
| Anggota | Peran Utama | Skill |
| :--- | :--- | :--- |
| **Makarov** | Ketua Guild — Analisis, SOP Routing, PRD, Penjelasan **ASD-STE100** | `skills/makarov/` |
| **Erza** | Designer UI/UX Anti-Slop (siap ekspansi skill UI/UX Bos) | `skills/erza/` |
| **Jellal** | Programmer — Website, Backend, Java, Game, Unity, XR, Agentic AI | `skills/jellal/` |
| **Wendy** | Storyteller — Penulis cerita, lore, beat emosional, prompt video AI | `skills/wendy/` |
| **Gray** | 3D Blender — Modeling/retopo, NPR AgX, 24fps, DAW Handoff | `skills/gray/` |
| **Juvia** | Asisten Pribadi — Auto-update lomba, **Reminder H-1**, jadwal harian | `skills/juvia/` |
| **Freed** | Reverse Engineering (`rea`), Scraping (`crawl4ai`), Pipeline Breakdown | `skills/freed/` |

## Kontrak Misi 3 Baris (Copy-Paste ke Agent)
```text
[MISI]     <Tujuan konkret dalam 1 kalimat>
[HUNTER]   <makarov | erza | jellal | wendy | gray | juvia | freed>
[TARGET]   <Repo/folder Dungeon + file/output spesifik>
[DILARANG] <Batas scope / aset yang tidak boleh disentuh>
```

## Quick Start (Lokal & Cloud)
- **Dashboard 3D (0 Token Idle):** buka `dashboard/guild-hall-3d.html` di browser.
- **Cek Reminder Lomba H-1 (Juvia, 0 Token):**
  ```bash
  python3 scripts/juvia/check_reminders.py --days 1 --export-ics schedule/fairy_tail_events.ics
  ```
- **Blender 3D Guild Hall & DAW Handoff (Gray):**
  ```bash
  blender -b -P scripts/blender/build_guild_hall_scene.py -- --out ~/dungeons/blender-shorts/guild_hall.blend
  blender -b shot.blend -P scripts/blender/export_sound_handoff.py -- --out ./handoff --playblast
  ```
- **Panduan Kontrol HP:** lihat [`MOBILE_CONTROL_GUIDE.md`](MOBILE_CONTROL_GUIDE.md).

## Akselerator Hemat Token PC Lokal (Opsional)
Khusus saat menjalankan Fairy Tail di PC lokal (Desktop/CLI/Hermes):
- **RTK (`rtk-ai/rtk`):** Single binary Rust CLI proxy untuk memangkas token output terminal dev (`git`, `cargo`, `npm`) hingga **60–90%**.
- **agy-fast (`INK-Q/agy-fast`):** Plugin MCP lokal non-invasif khusus Google Antigravity Desktop/CLI untuk memangkas turn (`-34%`) & kuota token (`-31%`).
