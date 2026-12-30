# STATE.md — Fairy Tail Active Memory

> Memori ringkas lintas sesi (Lokal & Cloud). Update setiap akhir sesi.

## Status
- **Guild Name:** Fairy Tail (Control Plane repo: `Aji1412/my-ai-guild`)
- **Last Updated:** 2026-12-27
- **Branch:** `main`
- **Architecture:** Control Plane v4.0 — 8-Member Fairy Tail (+ Levy) + Opsi A Lean MVP + 5-Gate Pipeline

## Roster Fairy Tail Aktif
| Anggota | Skill | Peran | Status |
| :--- | :--- | :--- | :--- |
| **Makarov** | `makarov` | Ketua Guild (Anti-Algorithm Ideation, Realistic Analysis, ICM Architect, PRD, ASD-STE100) | Ready |
| **Erza** | `erza` | Designer UI/UX Anti-Slop (6 WCAG archetypes, RYUX, DemoLab First-Screen & Selector Contract) | Ready |
| **Jellal** | `jellal` | Programmer (Web, Backend, Java, **Rust**, Multi-Engine Game/Unity/XR, Custom MCP, `verify_lean.ps1`) | Ready |
| **Wendy** | `wendy` | Storyteller (Mundane Anchor, Story Breakdown & Prompt Video AI) | Ready |
| **Gray** | `gray` | 3D Blender (Art-Style -> MCP, UV/Bake/Rig QA, 24fps AgX, AI Mocap, DAW Handoff) | Ready |
| **Juvia** | `juvia` | Asisten Pribadi (1-Page Visual Explainer, Adaptive Study, Auto-Lomba, Reminder H-1) | Ready |
| **Freed** | `freed` | Reverse Engineering (`rea`), Scraping (`crawl4ai`), `FEATURE_MAP.md` & Breakdown | Ready |
| **Levy** | `levy` | Skillsmith & Agentic Auditor (Skill Intake/Create, Blueprint SKILL/MCP, 4-Domain Audit) | Ready |

## Locked Decisions
1. **Control Plane Only:** Repo Fairy Tail bebas file proyek berat (`.blend`, `.mp4`, `.wav`, `node_modules`, `target/`).
2. **Curator-First & Blueprint-Gated:** Skill/repo eksternal dibedah dulu oleh **Levy** bersama Bos sebelum dimasukkan ke `references/`; skill/MCP baru wajib lewat `SKILL_BLUEPRINT.md` / `MCP_BLUEPRINT.md` + 3-fixture eval.
3. **Disiplin Default:** `ponytail` + `caveman` aktif selalu (`always_on`), auto-normal untuk PRD, cerita Wendy, UX case study, pitch deck, & ASD-STE100 Makarov.
4. **Manual Sound Craft:** Audio final animasi & Spatial Audio XR dikerjakan manual Bos di DAW (`48kHz / 24-bit WAV`).
5. **Auto-Reminder Lomba:** Juvia mengelola `schedule/competitions.json` + `scripts/juvia/check_reminders.py` (0 token lokal + siap sync Google Calendar).

## Completed
- [x] Rebrand penuh ke **Fairy Tail** (`README.md`, `AGENTS.md`, `STATE.md`, `registry.json`, `MOBILE_CONTROL_GUIDE.md`)
- [x] 7 Skill Fairy Tail (`makarov`, `erza`, `jellal`, `wendy`, `gray`, `juvia`, `freed`) tersinkronisasi global + pembersihan skill lama
- [x] Sistem Asisten Pribadi Juvia (`schedule/competitions.json`, `templates/COMPETITION_TRACKER.md`, `scripts/juvia/check_reminders.py`, `scripts/juvia/parse_doc.py`)
- [x] Proteksi keamanan anti-bocor secret (`.gitleaks.toml`, `scripts/security/secret_scan.sh`) & stack referensi AI Dungeon di `skills/jellal/references/agentic-mcp.md`
- [x] Blueprint & placeholder wajib (`templates/SKILL_BLUEPRINT.md`, `templates/MCP_BLUEPRINT.md`, `scripts/makarov/scaffold_blueprint.py`, `registry.json` `mcpAccessPolicy`)
- [x] Dukungan **Rust** untuk **Jellal** (`skills/jellal/references/rust-systems-mcp.md`, Cargo QA gate, Rust stdio MCP pattern)
- [x] Upgrade **Wendy** (`Mundane Anchor` + `templates/STORY_BREAKDOWN.md`) & **Gray** (`6-Layer Art-Style -> Blender MCP` + `templates/ARTSTYLE_BLENDER_PLAN.md`)
- [x] Serap upgrade top-GitHub (0 pajak token global): **Makarov** (`realistic-analysis.md` + `icm-architect.md` + `templates/ICM_CONTEXT.md` + Curator/Cohesion Gate), **Erza** (`unprompted` + `design-intelligence`), **Jellal** (`awesome-gamedev` + `100x-engineer`), **Gray** (`EL4CTEO` + `arjun988`), & panduan lokal `rtk` + `agy-fast`
- [x] Tambah anggota ke-7 **Freed** (`morluto/rea`, `crawl4ai`, `playwright`, `langextract` breakdown pipeline) + isolasi `rea-mcp` di `registry.json`
- [x] Konsolidasi hemat token (v3.5): **Juvia** (`study-explainer.md` ala `archify` + adaptive tutor), **Makarov** (`archify` architecture health check), **Erza** (`demolab` frontend/parallax), **Freed** (`demolab` deep-research), & panduan **Night-Shift Runner** aman di `MOBILE_CONTROL_GUIDE.md`
- [x] Serap protokol ide anti-klise **`mankidev/antialgorithm`** ke **Makarov** (`skills/makarov/references/antialgorithm-ideation.md` + `scripts/makarov/idea_seed.py`)
- [x] Protokol animasi rig MCP & **AI Video Mocap** untuk **Gray** (`skills/gray/references/ai-mocap-retarget.md` + `templates/MOCAP_RETARGET_SPEC.md`, guard Blender 5.x Slotted Actions, lisensi tool, opsi `baku`)
- [x] Pipeline modular **5-Gerbang** lintas anggota (`templates/PIPELINE_PROTOCOL.md` + tautan di `skills/makarov/references/routing-sop.md`)
- [x] **Opsi A (Lean MVP) + Agent ke-8 `levy`** (`skills/levy/`, `templates/FEATURE_MAP.md`, `scripts/verify_lean.ps1`, Evidence Gate & Rule of Two di `AGENTS.md`, pemisahan `makarov` vs `levy`, update `freed`/`jellal`/`erza`/`gray`, `registry.json` v3.5.0)
- [x] Dashboard Hand-Painted 3D Fairy Tail Guild Hall (`dashboard/guild-hall-3d.html`)
- [x] Alur pemeriksaan visual otomatis OpenCV untuk **Gray** (`scripts/blender/visual_qa_cv.py`, `scripts/blender/render_qa_4views.py`, `skills/gray/references/visual-qa-loop.md`, stop-gate maks 3 putaran / 2x stagnan)
- [x] Catat lomba aktif & target Bos (`Techcomfest 2027`, `GDGoC IPB Tech League`, `DINACOM 12.0`) ke `schedule/competitions.json` & export `schedule/fairy_tail_events.ics`
- [x] **Borderland Harvest v0.9 Scope Lock & Dungeon Repo** (`projects/borderland-harvest/GDD_v0.9.md`, `V09_MIGRATION_PLAN.md`, `CONTEXT.md`, `audio_cue_sheet.csv`, `reaper_markers.csv`, registrasi `Aji1412/borderland-harvest` di `registry.json` untuk `erza`/`jellal`/`wendy`/`gray`)

## Next Actions
1. Fokus ujian & demo tugas (Selasa 8 Des, Kamis 10 Des, Jumat 11 Des 2026), lalu sprint **Techcomfest 2027 UI/UX** (12–17 Des) bersama **Erza**.
2. Sprint **GDGoC IPB Tech League** (mulai 19 Des, daftar s/d 4 Jan, submit 6 Jan 2027) lalu evaluasi **DINACOM 12.0** (submit 17 Jan 2027).
3. **Borderland Harvest v0.9:** Clone & buka `Aji1412/borderland-harvest` di Unity Hub (**Unity 6.4**), jalankan menu Bootstrap & commit `.meta` awal, lalu mulai **Gate 02** (`erza` UI spec uGUI + `wendy` event berulang Hari 5–12) & **Gate 04 Sprint 4A** (`jellal` `.asmdef` + EditMode tests).
4. Opsional: aktifkan `/schedule` Antigravity atau hubungkan plugin Google Calendar (`gcalendar`) untuk push notif H-1 otomatis ke HP.
