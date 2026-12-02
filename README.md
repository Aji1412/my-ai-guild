# my-ai-guild — Markas Guild Pusat (Control Plane)

Control Plane ringan lintas **Lokal (PC/Laptop/Hermes)** dan **Cloud (Antigravity/HP)**.
Murni menyimpan **otak, skill, SOP, template, script, dan dashboard 3D** — **dilarang** menyimpan aset proyek berat (`.blend`, `.unity`, `.mp4`, `.wav`, `node_modules/`).

## Guild vs Dungeon
| Konsep | Lokasi | Isi |
| :--- | :--- | :--- |
| **Markas Guild (`my-ai-guild`)** | Repo ini (Control Plane ringan) | `AGENTS.md`, `STATE.md`, `skills/`, `templates/`, `scripts/`, `shared/`, `dashboard/` |
| **Dungeon (Proyek Nyata)** | Repo/folder proyek terpisah di lokal atau GitHub | Kode aplikasi, file `.blend`, proyek Unity/WebXR, render video, proyek DAW |

Pemetaan Hunter -> Dungeon disimpan di [`registry.json`](registry.json).

## Cara Pakai

### 1. Lokal (PC / Laptop / Hermes Agent)
Clone repo ini lalu hubungkan `skills/` & `.agents/rules/` ke workspace lokal via symlink atau **Local Permissions**:
```bash
git clone https://github.com/Aji1412/my-ai-guild.git ~/my-ai-guild
# Opsional symlink global skills:
ln -s ~/my-ai-guild/skills ~/.agents/skills-guild
```
- Buka `dashboard/guild-hall-3d.html` langsung di browser (100% offline, **0 token saat idle**).
- Saat bekerja di Dungeon lokal, arahkan agent membaca `~/my-ai-guild/AGENTS.md` + `STATE.md`.

### 2. Cloud (Antigravity Web / Mobile HP)
- Hubungkan repo `Aji1412/my-ai-guild` + repo Dungeon target di Project Resources.
- Skill di `skills/` sudah tersinkronisasi global (`save_skill`), siap dipanggil langsung dari HP.
- Lihat panduan lengkap di [`MOBILE_CONTROL_GUIDE.md`](MOBILE_CONTROL_GUIDE.md).

## Kontrak Misi 3 Baris (Copy-Paste ke Agent)
Gunakan format ini setiap memulai sesi agar routing presisi dan hemat token:

```text
[MISI]     <Tujuan konkret dalam 1 kalimat>
[HUNTER]   <guild-master | hunter-blender | hunter-game-xr | hunter-web-uiux | hunter-agentic-ai>
[TARGET]   <Repo/folder Dungeon + file/output spesifik>
[DILARANG] <Batas scope / aset yang tidak boleh disentuh, mis. jangan ganti audio manual DAW>
```

## Struktur Direktori
```text
my-ai-guild/
├── README.md
├── AGENTS.md
├── STATE.md
├── MOBILE_CONTROL_GUIDE.md
├── registry.json
├── .gitignore
├── .agents/rules/ponytail-caveman.md
├── shared/
│   ├── brand_tokens.json
│   └── lore_hub.md
├── templates/
│   ├── PRD_TEMPLATE.md
│   ├── GDD_1PAGE.md
│   ├── XR_SPEC.md
│   └── SHOT_LIST_TEMPLATE.csv
├── scripts/blender/
│   ├── export_sound_handoff.py
│   └── master_mux_audio.sh
├── skills/
│   ├── guild-master/
│   ├── hunter-blender/
│   ├── hunter-game-xr/
│   ├── hunter-web-uiux/
│   ├── hunter-agentic-ai/
│   ├── ponytail/
│   └── caveman/
└── dashboard/
    └── guild-hall-3d.html
```
