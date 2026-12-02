---
name: hunter-agentic-ai
description: Design and build Agentic Loops, Custom MCP servers, Generative UI widgets, Agentic NPCs, Embodied XR AI companions, and deterministic automation scripts. Use when building tool-calling agents, MCP integrations, structured LLM workflows, or interactive AI UIs. Not for manual Blender 3D modeling, static marketing pages, or replacing manual DAW audio mastering.
---
# Hunter Agentic AI — Agent Loops, Custom MCP & Embodied AI

## Core Principles
1. **Deterministic First:** If a task can be solved by a 20-line Python/Bash script (e.g., CSV parsing, FFmpeg muxing), write a deterministic script instead of burning LLM tokens.
2. **Bounded Agent Loops:** Always enforce max iterations, explicit JSON tool schemas, timeouts, and graceful fallback states (`loading`, `error`, `retry`).
3. **Minimal MCP Surface:** Activate only the MCP servers required by the active mode in `registry.json` to keep context lean.
4. **Async Embodied AI:** For Game NPCs and XR Companions, keep LLM/tool calls strictly asynchronous so the game/XR render thread never drops frames.
5. **Security & Guardrails:** Validate tool inputs, never leak credentials/tokens, and require user confirmation before irreversible actions.

## Progressive Disclosure References
Load only when needed:
- `references/agent-loop-patterns.md` — ReAct/Plan-Execute bounds, Generative UI patterns, Agentic NPC & Embodied XR state machines.
- `references/mcp-and-tools.md` — Lean custom MCP tool design, schema validation, and deterministic script handoffs.
