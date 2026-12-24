# Freed — Web Scraping & Breakdown Pipeline

## 1. Tool Selection (Cheapest First)
1. **Static / Docs / Competition Pages -> `crawl4ai` (`unclecode/crawl4ai`):**
   - Converts web pages cleanly into LLM-ready Markdown (zero browser bloat).
2. **Dynamic JS / Login-Free Interactive UI -> `playwright` (`microsoft/playwright-mcp`):**
   - Inspect live DOM, computed CSS styles, network XHR/Fetch JSON, and capture reference screenshots.
3. **Messy Text -> Clean JSON -> `langextract` (`google/langextract`):**
   - Extract structured fields (e.g. competition dates, API endpoints, design tokens) grounded to exact source spans.

## 2. Standard Breakdown Pipeline (ICM Style)
1. `01_capture/` — Save raw scraped Markdown, HAR logs, or screenshots inside the target **Dungeon** folder (never commit heavy captures to `my-ai-guild`).
2. `02_breakdown/FEATURE_MAP.md` — Summarize architecture, entry points, selectors/endpoints, smoke check command, and `Unknowns` in `<= 1` page (`templates/FEATURE_MAP.md`). Delete temporary debug screenshots after `02_breakdown/` is verified.
3. **Handoff:**
   - UI/UX specs -> **`erza`**
   - Code / API / Game rebuild -> **`jellal`**
   - 3D shader/asset findings -> **`gray`**
   - Competition rules/deadlines -> **`juvia`**

## 3. Parallel Deep-Research Track (`demolab/deep-research` Pattern)
For broad technical or market investigations:
1. Run 1 quick orientation search to map the landscape.
2. Decompose into **3–5 non-overlapping sub-questions** and dispatch concurrent `research` subagents (cap at 8–12 searches per track).
3. Synthesize findings into `02_breakdown/` with exact URLs/sources and zero speculation.
