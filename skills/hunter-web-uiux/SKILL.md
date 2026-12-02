---
name: hunter-web-uiux
description: End-to-end UX Research (Double Diamond), WCAG AA Design Systems, responsive Frontend/Motion, and Hackathon-to-Production web delivery. Use when building web apps, UI/UX competition entries, design token systems, interactive prototypes, or 24-48h hackathon MVPs. Not for Unity/Godot game loops, Blender 3D rendering, or custom MCP backend orchestration.
---
# Hunter Web-UIUX — UX Research, Design System & Frontend

## Core Workflow
1. **Lock Contract:** Fill `templates/PRD_TEMPLATE.md` (`normal mode`) and align all colors/typography/spacing with `shared/brand_tokens.json`.
2. **Double Diamond / 4 UI States:** Every key view must handle `happy`, `empty`, `loading`, and `error` states.
3. **Vertical WOW Slice First:** Build the single highest-impact end-to-end feature before auth, settings, or secondary pages.
4. **Accessibility & Motion:** Enforce WCAG AA contrast (`>= 4.5:1`), visible `:focus-visible`, responsive `360px+` mobile layout, and `prefers-reduced-motion`.
5. **Pre-Demo QA:** Verify zero console errors, clean desktop + mobile layout, and a rehearsed 3-minute live demo.

## Progressive Disclosure References
Load only when needed:
- `references/ux-research-double-diamond.md` — Persona, pain points, IA, usability testing (SUS), case study structure.
- `references/design-tokens-wcag.md` — 3-layer token usage (`shared/brand_tokens.json`), contrast, motion, and semantic HTML.
- `references/hackathon-to-prod.md` — Modular component/service separation, zero-bloat stack, and 3-minute pitch checklist.
