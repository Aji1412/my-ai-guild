# STATE.md — Fairy Tail Active Memory

> Memori ringkas lintas sesi (Lokal & Cloud). Update setiap akhir sesi.

## Status
- **Guild Name:** Fairy Tail (Control Plane repo: `Aji1412/my-ai-guild`)
- **Last Updated:** 2026-12-04
- **Branch:** `main`
- **Architecture:** Control Plane v3.2 — Fairy Tail Roster + Realistic Analysis + Curated Top-GitHub Upgrades

## Roster Fairy Tail Aktif
| Anggota | Skill | Peran | Status |
| :--- | :--- | :--- | :--- |
| **Malkov** | `malkov` | Ketua Guild (Realistic Analysis, SOP Routing, Skill/MCP Architect, PRD, ASD-STE100) | Ready |
| **Erza** | `erza` | Designer UI/UX Anti-Slop (6 WCAG archetypes + RYUX product context) | Ready |
| **Jellal** | `jellal` | Programmer (Web, Backend, Java, **Rust**, Multi-Engine Game/Unity/XR, Custom MCP) | Ready |
| **Wendy** | `wendy` | Storyteller (Mundane Anchor, Story Breakdown & Prompt Video AI) | Ready |
| **Gray** | `gray` | 3D Blender (Art-Style -> MCP, UV/Bake/Rig QA, 24fps AgX, DAW Handoff) | Ready |
| **Juvia** | `juvia` | Asisten Pribadi (Auto-Update Lomba, Reminder H-1, MarkItDown, Harian) | Ready |

## Locked Decisions
1. **Control Plane Only:** Repo Fairy Tail bebas file proyek berat (`.blend`, `.mp4`, `.wav`, `node_modules`, `target/`).
2. **Blueprint-Gated Creation:** Setiap pembuatan Skill atau MCP baru wajib melewati `templates/SKILL_BLUEPRINT.md` (+ eval test) / `templates/MCP_BLUEPRINT.md` dan izin `mcpAccessPolicy` di `registry.json`.
3. **Disiplin Default:** `ponytail` + `caveman` aktif selalu (`always_on`), auto-normal untuk PRD, cerita Wendy, UX case study, pitch deck, & ASD-STE100 Malkov.
4. **Manual Sound Craft:** Audio final animasi & Spatial Audio XR dikerjakan manual Bos di DAW (`48kHz / 24-bit WAV`).
5. **Auto-Reminder Lomba:** Juvia mengelola `schedule/competitions.json` + `scripts/juvia/check_reminders.py` (0 token lokal + siap sync Google Calendar).

## Completed
- [x] Rebrand penuh ke **Fairy Tail** (`README.md`, `AGENTS.md`, `STATE.md`, `registry.json`, `MOBILE_CONTROL_GUIDE.md`)
- [x] 6 Skill Fairy Tail (`malkov`, `erza`, `jellal`, `wendy`, `gray`, `juvia`) tersinkronisasi global + pembersihan skill lama
- [x] Sistem Asisten Pribadi Juvia (`schedule/competitions.json`, `templates/COMPETITION_TRACKER.md`, `scripts/juvia/check_reminders.py`, `scripts/juvia/parse_doc.py`)
- [x] Proteksi keamanan anti-bocor secret (`.gitleaks.toml`, `scripts/security/secret_scan.sh`) & stack referensi AI Dungeon di `skills/jellal/references/agentic-mcp.md`
- [x] Blueprint & placeholder wajib (`templates/SKILL_BLUEPRINT.md`, `templates/MCP_BLUEPRINT.md`, `scripts/malkov/scaffold_blueprint.py`, `registry.json` `mcpAccessPolicy`)
- [x] Dukungan **Rust** untuk **Jellal** (`skills/jellal/references/rust-systems-mcp.md`, Cargo QA gate, Rust stdio MCP pattern)
- [x] Upgrade **Wendy** (`Mundane Anchor` + `templates/STORY_BREAKDOWN.md`) & **Gray** (`6-Layer Art-Style -> Blender MCP` + `templates/ARTSTYLE_BLENDER_PLAN.md`)
- [x] Serap upgrade top-GitHub (0 pajak token global): **Malkov** (`realistic-analysis.md` ala `gstack`/`superpowers` + eval loop Anthropic `skill-creator`), **Erza** (`unprompted` + `design-intelligence`), **Jellal** (`awesome-gamedev` multi-engine + `100x-engineer` invariant check), **Gray** (`EL4CTEO` QA + `arjun988` MCP export), & panduan lokal `rtk` + `agy-fast`
- [x] Dashboard Hand-Painted 3D Fairy Tail Guild Hall (`dashboard/guild-hall-3d.html`)

## Next Actions
1. Tambah daftar lomba aktif Bos ke `schedule/competitions.json` via **Juvia**.
2. Opsional: hubungkan plugin Google Calendar agar Juvia bisa auto-sync reminder H-1 langsung ke kalender HP.
3. Input skill tambahan UI/UX khusus ke `skills/erza/references/` sesuai taste anti-slop Bos.
