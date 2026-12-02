# Custom MCP & Deterministic Tools

- Keep each MCP tool narrow, composable, and idempotent with strict input schemas (JSON Schema / Pydantic / Zod).
- Return concise structured outputs (<= 10 bullets or compact JSON) to avoid blowing up agent context windows.
- Never print secrets, API keys, or OAuth tokens in tool responses or logs.
- Offload heavy media/file transforms to deterministic CLI scripts (`scripts/blender/`, FFmpeg, Python stdlib).
