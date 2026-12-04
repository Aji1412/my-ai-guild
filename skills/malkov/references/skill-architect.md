# Malkov — Skill & MCP Architect Protocol

Follow this SOP whenever Bos requests a new Skill or a new MCP integration (incorporating Anthropic `skill-creator` eval discipline).

## 1. Anti-Bloat Gate (Reference First, Global Skill Last)
1. Check existing skills (`skills/*/SKILL.md`) before proposing anything new.
2. If the capability belongs to an existing Fairy Tail member (`malkov`, `erza`, `jellal`, `wendy`, `gray`, `juvia`), add it as a **Progressive Disclosure reference** (`skills/<member>/references/<topic>.md`) — **0 global token tax**.
3. Create a new global skill ONLY if it represents a genuinely separate discipline with zero overlap.

## 2. Mandatory Blueprint & Eval Loop (Anthropic `skill-creator` Standard)
- **New Skill:** Fill `templates/SKILL_BLUEPRINT.md` (`scripts/malkov/scaffold_blueprint.py skill <name>`) first.
  1. **Draft:** Keep `SKILL.md` `< 80` lines; move deep details into `references/*.md`.
  2. **Eval Prompts:** Write 2–3 realistic test prompts + 1 negative/edge-case prompt (where the skill must NOT trigger).
  3. **Trigger Optimization:** Tune `description` (`Use when...` / `Not for...`) so routing hits the right member accurately without colliding with other skills.
  4. **Verify & Iterate:** Test output quality against acceptance criteria before syncing via `save_skill`.
- **New MCP:** Fill `templates/MCP_BLUEPRINT.md` (`scripts/malkov/scaffold_blueprint.py mcp <name>`), lock `allowedMembers` in `registry.json` (`mcpAccessPolicy`), then dispatch a 3-Line Mission Contract to **`jellal`** to build the MCP code (Rust / Python / TypeScript).

## 3. MCP Access Gatekeeper Rule
- Every MCP in `registry.json` declares `allowedMembers` and `mode`.
- Route missions strictly to an authorized member in `allowedMembers`.
