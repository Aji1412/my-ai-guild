# Agentic Loops & Custom MCP

- Prefer deterministic Python/Bash scripts over LLM calls whenever logic is fixed.
- Cap agent tool loops (`max_steps <= 8`), validate tool schemas, and keep Embodied XR/NPC AI calls async off the render thread.
