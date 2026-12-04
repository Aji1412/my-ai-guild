# Gray — Art-Style Reverse-Engineering -> Blender MCP Steps

Incorporates blockout-to-engine MCP production sequencing (`arjun988/blender-skills`) + 6-layer visual reverse-engineering.
When Bos supplies a reference image (e.g., *Arcane*, *Spider-Verse*, *Ghibli*, *Hades*), NEVER sculpt or code blindly in Blender MCP. Always fill `templates/ARTSTYLE_BLENDER_PLAN.md` first, then execute phase by phase with viewport QA renders.

## Example Blueprint: *Arcane* (Fortiche Painterly-Planar 3D) in Blender
1. **Geometry (Planar & Chiseled):**
   - Block out strong architectural/facial planes instead of soft blobby Subdivision Surfaces.
   - Use sharp `Bevel` edges, creased planar transitions, and chunky sculpted hair volumes so light catches clear facets.
2. **Painterly Brushstroke Shader (Hybrid PBR + NPR):**
   - Drive Base Color with directional brush variation: `Texture Coordinate (UV)` -> `Mapping` (stretch X/Y for brush direction) -> `Noise` + `Voronoi` blended over base palette + `Ambient Occlusion` (Distance `0.2–0.5`, hue-shifted darker/warmer or cooler into crevices).
   - Control shadow terminator using hybrid `Principled BSDF` (matte roughness `0.65–0.85` on cloth/skin, selective specular highlights on lips/eyes/metal) OR `Diffuse BSDF -> Shader to RGB -> ColorRamp` (B-Spline/Ease) multiplied back for painterly value stepping.
3. **Cinematic Chromatic Lighting:**
   - Separate warm/cool planes sharply (warm amber/gold key vs cyan/teal or magenta rim light).
   - Add subtle low-density `Principled Volume` (or mist pass) to separate foreground, midground, and background silhouettes.
4. **Compositor Finish (Blender 4.x+ Native):**
   - Lock View Transform `AgX` (`Medium High Contrast`).
   - Add native `Kuwahara` compositor node (`Anisotropic`, size `2–4px`) mixed subtly (`0.25–0.45`) with original render + `Glare (Fog Glow)` + light color grading.

## Blender MCP Blockout-to-Engine Pipeline (Deterministic & Verifiable)
- Organize scene into strict named collections (`00_Camera`, `01_Architecture`, `02_Hero`, `03_Lights_FX`).
- Execute 1 phase per MCP batch: **Lock (`24fps/AgX`) -> Blockout + Camera QA -> Planar Detail + UV/Rig QA -> Shader Node Tree QA -> Lighting & Compositor QA -> Engine Export (`.glb`/`.fbx` for Jellal's Unity/Three.js/Bevy) OR `export_sound_handoff.py` (for Bos's Manual DAW)**.
- Inspect a viewport preview image against the reference after every phase before advancing.
