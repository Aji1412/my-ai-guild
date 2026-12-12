# Makarov — ICM Architect (Folder Structure as Agent Architecture)

Adapted from `RinDig/icm-architect` (`7,738⭐`, arXiv:2603.16021).
Principle: **"Prevent, don't compress."** Instead of letting an agent read an entire repo and waste tokens, structure the Dungeon workspace so each step reads only its `CONTEXT.md` + exact inputs (`< 8,000` tokens).

## When to Use ICM
- **Use ICM:** Sequential, repeatable multi-step Dungeon projects (e.g. `01_story/` -> `02_artstyle/` -> `03_blender/` -> `04_code/`).
- **Skip ICM:** One-off quick chat tasks or simple 1-file edits (don't over-structure).

## Mode 1: Build a New ICM Workspace (Inside Dungeon)
1. **Map Stages:** Split the workflow into numbered folders (`01_...`, `02_...`, `03_...`). Keep `Factory` (templates/rules) separate from `Product` (`output/`).
2. **Write Contracts:** Copy `templates/ICM_CONTEXT.md` into each stage folder as `CONTEXT.md` listing exact `Inputs`, `Process`, `Outputs`, and `## Check`.
3. **Mandatory Stop Gate:** Every stage ends at a check (human, script, or verifier). If a check fails, write `check.md` (`fail: <reason>`) and stop immediately before downstream steps amplify the error.
4. **Walk Test:** Verify an agent with zero memory can open root `AGENTS.md` -> jump to the active stage's `CONTEXT.md` -> read `< 8,000` tokens -> know exact status from disk.

## Mode 2: Restructure a Messy Existing Folder
1. **Inventory First:** List files without moving/deleting anything.
2. **Architecture Health Check (`archify` pattern):** Spot tight module coupling, circular dependencies, layer violations, and oversized files before proposing fixes.
3. **Classify Each File:** `Catalog` (routing/index), `Contract` (`CONTEXT.md`), `Factory` (stable reference), `Product` (run output), or `Dead` (propose `_archive/`, never delete blindly).
4. **Check Referrers & Propose Map:** Verify no scripts/configs point to a file before moving; present migration map to Bos for approval first.
5. **Migrate & Walk Test:** Copy -> verify parity -> remove original -> run Walk Test.
