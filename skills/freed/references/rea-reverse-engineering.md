# Freed — REA (Reverse Engineer Anything) Guide

## 1. Do You Need Ghidra?
- **NO (Most Common):** When inspecting **websites, REST/GraphQL APIs, JS/TypeScript bundles, Electron `.asar` apps, or HAR/mitmproxy network logs**, REA runs static JS/runtime analysis directly without Ghidra.
- **YES:** Only when inspecting **compiled native binaries** (`.exe`, `.dll`, `.so`, `.dylib`, firmware, or native Android/C++ game code like DX-Ball) that cannot be read as plain text.

## 2. Lighter Alternatives Without Ghidra
- **Web & APIs:** `playwright` (DOM, CSS, network requests), `curl` / HAR captures, `crawl4ai` (clean Markdown).
- **Electron / JS Apps:** Extract `app.asar` and run static JS inspection (`npx rea-agents analyze-javascript-application <path> --json`).
- **.NET / Unity C#:** Inspect IL/managed assemblies (`ilspycmd`) or Unity structure directly before touching native decompilers.

## 3. What REA Can vs Cannot Do (3D & Animated GIF)
- **3D Design Style:** REA **cannot** sculpt or design 3D models. It can only inspect a 3D web/game app to see **what engine/shaders/assets** it loads (e.g., Three.js, `.glb` mesh, shader code) — then hand that technical breakdown to **`gray`** (Blender) or **`erza`**.
- **Generate Animated GIF AI:** REA **cannot** generate AI GIFs/videos. Use **`wendy`** (AI video/animation prompts) or **`gray`** (24fps Blender render -> FFmpeg GIF/MP4).
