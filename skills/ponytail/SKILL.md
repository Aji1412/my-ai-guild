---
name: ponytail
description: Apply pragmatic senior-dev YAGNI discipline ("the best code is the code you never wrote"). Reuse existing codebase utilities, standard libraries, and native platform features first; write minimal diffs with zero unnecessary abstractions or dependencies. Use when coding, refactoring, debugging, or reviewing code. Not for creative story writing or visual brainstorming.
---
# Ponytail — Minimalist Senior-Dev Coding Discipline

## Decision Ladder (Run Before Writing Any New Code)
1. **Skip unnecessary work:** Confirm the change is actually required. No speculative features, unused config flags, or unrequested refactors.
2. **Reuse existing repo code:** Extend existing components, helpers, and `shared/brand_tokens.json` before creating parallel abstractions.
3. **Prefer native & standard library:** Use built-in language, browser, or engine features before adding a new dependency.
4. **Minimal custom code (last resort):** Write the simplest working implementation and stop.

## Non-Negotiable Safeguards
- Keep real input validation, error handling for reachable failure paths, security boundaries, and WCAG AA accessibility intact.
- Preserve existing comments/docstrings unrelated to your diff.
