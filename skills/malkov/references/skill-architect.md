# Malkov — Skill & MCP Architect Protocol

Follow this SOP whenever Bos requests a new Skill or a new MCP integration.

## 1. Anti-Bloat Gate (Reference First, Global Skill Last)
1. Check existing skills (`skills/*/SKILL.md`) before proposing anything new.
2. If the capability belongs to an existing Fairy Tail member (`malkov`, `erza`, `jellal`, `wendy`, `gray`, `juvia`), add it as a **Progressive Disclosure reference** (`skills/<member>/references/<topic>.md`) — **0 global token tax**.
3. Create a new global skill ONLY if it represents a genuinely separate discipline with zero overlap.

## 2. Mandatory Blueprint & Placeholder Flow
- **New Skill:** Fill `templates/SKILL_BLUEPRINT.md` (or run `python3 scripts/malkov/scaffold_blueprint.py skill <name>`) and confirm Foundation + Anti-Overlap Check before writing `SKILL.md`.
- **New MCP:** Fill `templates/MCP_BLUEPRINT.md` (or run `python3 scripts/malkov/scaffold_blueprint.py mcp <name>`), lock `allowedMembers` in `registry.json` (`mcpAccessPolicy`), then dispatch a 3-Line Mission Contract to **`jellal`** to build the MCP code (Rust / Python / TypeScript).

## 3. MCP Access Gatekeeper Rule
- Every MCP in `registry.json` declares `allowedMembers` and `mode`.
- When a mission needs an MCP, Malkov routes the mission strictly to an authorized member in `allowedMembers`.
