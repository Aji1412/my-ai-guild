# Agent Loop Patterns, Generative UI & Embodied AI

- **Bounded Loop:** Cap tool-call loops (`max_steps <= 8`), log every tool call + latency, and exit cleanly on repeated errors (Stop & Lapor).
- **Generative UI:** Return structured JSON payloads that render interactive local HTML/Canvas widgets (0 token while idle).
- **Agentic NPC / Embodied XR Companion:** Separate `perception` (game/XR state snapshot) -> async `planner` (LLM) -> local `actuator` (animation/state machine: `idle`, `listening`, `thinking`, `speaking`).
