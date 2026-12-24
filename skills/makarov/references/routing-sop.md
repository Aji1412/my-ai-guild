# Fairy Tail Jobdesk SOP & Handoff Protocol

## 1-to-1 Routing Matrix
- **UI/UX Design, Anti-Slop Taste, Design System** -> `erza` -> handoff to `jellal` via `shared/brand_tokens.json` + UI spec.
- **Coding Web, Backend, Java, Game, Unity, XR, MCP** -> `jellal` -> deliver clean code inside target Dungeon repo.
- **Storytelling, Lore, Emotional Beat, AI Video Prompts** -> `wendy` -> handoff to `gray` via `shared/lore_hub.md` + `SHOT_LIST_TEMPLATE.csv`.
- **3D Blender, NPR AgX, 24fps, DAW Handoff** -> `gray` -> handoff `.glb` to `jellal` or `reaper_markers.csv` to **Bos (Manual DAW)**.
- **Competition Tracking, H-1 Reminders, Daily Assistant** -> `juvia` -> update `schedule/competitions.json` + `.ics` / calendar.
- **Reverse Engineering (REA), Web Scraping, Pipeline Breakdown** -> `freed` -> handoff `02_breakdown/FEATURE_MAP.md` to `erza` / `jellal` / `gray`.
- **Add/Create Skill, SKILL/MCP Blueprint, Agentic Audit (Skills, MCP, Pipeline, Workflow)** -> `levy` -> handoff `SKILL_BLUEPRINT.md`, `MCP_BLUEPRINT.md`, or `AUDIT_REPORT.md` to Bos / owner.

## Handoff Rule
Never pass raw long chat logs between members. Always pass a structured contract file (`PRD`, `FEATURE_MAP.md`, `brand_tokens.json`, `lore_hub.md`, `SHOT_LIST_TEMPLATE.csv`, `MOCAP_RETARGET_SPEC.md`, `templates/PIPELINE_PROTOCOL.md` 5-gate `CONTEXT.md`, or `STATE.md`).
