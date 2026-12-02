# my-ai-guild

Markas orkestrasi multi-divisi untuk **Game Jam**, **Web & UI/UX Hackathon**, **Animasi Blender + Manual Sound Engineering**, dan **AR/VR/MR (XR Spatial)** dengan disiplin token-efisien (`caveman` + `ponytail`).

## Struktur Direktori

```text
my-ai-guild/
├── README.md                                  # Peta markas & quick start
├── AGENTS.md                                  # Routing divisi & aturan orkestrasi agent
├── STATE.md                                   # Memori sprint aktif & keputusan terkunci
├── .agents/
│   └── rules/
│       └── ponytail-caveman.md                # Disiplin YAGNI & output ringkas
├── 01-game-jam/
│   └── GDD_1PAGE.md                           # Template GDD 1 halaman (48h–7d jam)
├── 02-web-uiux/
│   └── PRD_HACKATHON.md                       # Template PRD Hackathon & Lomba UI/UX
├── 03-animasi-blender/
│   └── scripts/
│       ├── export_sound_handoff.py            # Export SMPTE cue sheet, Reaper markers, burn-in proxy
│       └── master_mux_audio.sh                # Mux lossless video + master WAV dari DAW
├── 04-xr-spatial/
│   └── XR_SPEC.md                             # Spesifikasi XR comfort, UI spasial & audio 3D
└── shared/
    └── brand_tokens.json                      # Design tokens lintas divisi (WCAG AA)
```

## Routing Divisi

| Divisi | Folder | Kontrak Utama | Fokus Delivery |
| :--- | :--- | :--- | :--- |
| **Game Jam** | `01-game-jam/` | `GDD_1PAGE.md` | Greybox core loop -> Juice -> WebGL-first |
| **Web & UI/UX** | `02-web-uiux/` | `PRD_HACKATHON.md` | Double Diamond / Vertical WOW Slice |
| **Animasi Blender** | `03-animasi-blender/` | `scripts/export_sound_handoff.py` | 24fps AgX + handoff DAW manual |
| **XR Spatial** | `04-xr-spatial/` | `XR_SPEC.md` | 72–90+ FPS comfort + Spatial Audio manual |

## Quick Start

1. Baca `STATE.md` dan `AGENTS.md` sebelum memulai sesi.
2. Pilih 1 divisi aktif dan isi dokumen kontraknya (`GDD_1PAGE.md`, `PRD_HACKATHON.md`, atau `XR_SPEC.md`).
3. Untuk pipeline Blender -> DAW:
   ```bash
   # Export cue sheet + Reaper markers (+ optional burn-in proxy)
   blender -b shot.blend -P 03-animasi-blender/scripts/export_sound_handoff.py -- --out ./handoff --markers-only

   # Mux video final + master WAV 48kHz/24-bit hasil DAW
   ./03-animasi-blender/scripts/master_mux_audio.sh render_final.mp4 master_48k_24b.wav output_web.mp4 web
   ```
4. Tutup sesi dengan memperbarui `STATE.md`.
