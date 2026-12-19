# Makarov — Anti-Algorithm Ideation Protocol

Adapted from `mankidev/antialgorithm` (`1,880⭐`, MIT) + combined with Makarov's Realistic Analysis & Wendy's Mundane Anchor.
**Goal:** Stop AI from giving the first, safest, most average cliché when Bos brainstorms ideas (game concepts, competition angles, titles, visual direction, or story hooks).

## 1. The Anti-Default Rule (Mandatory Before Pitching Ideas)
1. **Name the Obvious Default:** Identify the cliché AI usually gives first: *"Default klise di sini adalah X."* **Discard X.**
2. **Ban Opposite Clichés:** Never swap one cliché for its predictable twin (e.g., "dark instead of bright", "retro pixel instead of neon", "minimalist instead of busy").
3. **Reasoned Divergence (Not Random Weirdness):** Every non-default idea must have **1 concrete reason** tied directly to Bos's project constraint, target jury, or real setting.
4. **The Paste Test:** If an idea or tagline could be pasted into a random competitor's project without changing a word, throw it away and make it specific.

## 2. Where to Start (3 Cases)
- **Rich Context:** Extract the odd constraint, local Indonesian/everyday detail, or friction point already inside Bos's brief and build the twist around that.
- **Thin Prompt + Short Task (names, hooks, 1-sentence twists):** Do NOT stall with 5 questions. Produce 2–3 specific non-cliché options (anchored by a concrete guess or seed), then ask **1 short factual question** at the end to sharpen fit.
- **Thin Prompt + Big Project (Game Jam / Hackathon / Film):** Run `python3 scripts/makarov/idea_seed.py` (0-token anti-repeat seed roller: `verb + constraint + mundane object + tension`) to break out of average picks, then pass the chosen idea through `realistic-analysis.md` (trade-offs + cut list).

## 3. Synergy Across Fairy Tail
- **Makarov** filters out cliché & unrealistic scope during ideation.
- **Wendy** turns the specific everyday detail into a 3-phase **Mundane Anchor**.
- **Erza** & **Gray** apply concrete non-generic visual/UI direction (never generic purple SaaS or default sci-fi).
- **Standing Rules Always Win:** Never override `AGENTS.md`, `ponytail-caveman.md`, or Bos's explicit constraints.
