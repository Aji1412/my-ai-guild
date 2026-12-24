# Jellal — Agentic Loops, MCP Policy & Curated Dungeon AI Stack

## CLI-First vs MCP Policy (Token Saver)
- Use standard CLI (`git`, `gh`, `mvn`, `npm`, `pytest`) for normal Web/Backend/Java tasks (no MCP overhead).
- Enable MCP only when direct external app control is required:
  - `unity-mcp` -> inspect Unity scenes, prefabs, and Console errors on local PC.
  - `cloud-run-mcp` -> direct deployment to Google Cloud Run when building cloud MVPs.
- Run `scripts/security/secret_scan.sh` (`gitleaks`) before pushing to any public GitHub repo.

## Bounded Agent Loops
- Prefer deterministic Python/Bash scripts over LLM calls whenever logic is fixed.
- Cap tool loops (`max_steps <= 8`), stop after **2 consecutive identical errors** and report to Bos / `levy`, validate schemas strictly, and keep Embodied XR/NPC AI calls async off the render thread.

## Curated Open-Source AI Stack (Install in Dungeon Repos Only — Never in Control Plane)
- **Gemini SDK / Runtime:** `googleapis/js-genai` (TS/JS), `firebase/genkit` (prod web AI), `google-gemini/genai-processors` (async Python multimodal/XR pipelines).
- **Structured Extraction & Testing:** `google/langextract` (grounded JSON extraction), `promptfoo/promptfoo` (automated prompt/agent evaluation & red-teaming).
