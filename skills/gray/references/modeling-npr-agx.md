# Gray — Modeling, UV, Baking, Rigging, NPR AgX & Export QA

Incorporates production pipeline QA checks from `EL4CTEO/blender-skills` (modeling, UVs, PBR/NPR baking, rigging, export QA).

## 1. Modeling & Retopology Hygiene
- Apply Scale/Rotation (`Ctrl+A`) before UV, rigging, or export; use real-world metric scale (`1 unit = 1m`).
- Keep quad-dominant deformation loops around joints (shoulders, elbows, knees, face) and eliminate non-manifold edges, inverted normals (`Shift+N`), or stray loose vertices.

## 2. UVs, Baking & Rigging QA
- **UVs:** Zero overlapping islands (except intentional mirrored trims), consistent texel density, clean seams hidden along structural edges.
- **Baking (Game/XR):** Cage or calibrated ray distance to prevent normal-map skew; bake AO, Normal, Roughness, and Base Color into packed `1K–2K` textures.
- **Rigging:** Clean bone naming (`*.L` / `*.R`), symmetric weights, test extreme poses before animating.

## 3. NPR & AgX Shaders
- View Transform `AgX` (`Medium High Contrast`).
- NPR look via `Shader to RGB` -> `ColorRamp` (hue-shifted shadows) + warm key / cool rim silhouette separation.

## 4. Pre-Export QA Gate (Handoff ke Jellal — siap dicek via `qa_check.py`)
1. Scene terkunci **`24 fps`** dan Color Management **`AgX`**.
2. Transform `Scale` = `(1, 1, 1)` dan `Rotation` = `(0, 0, 0)` sudah di-apply.
3. Origin pivot berada di titik dasar logis (`0, 0, 0`), data-block tak terpakai sudah di-purge.
4. Hero asset **`< 15k tris`** untuk target standalone XR.
5. Ekspor `.glb` (Draco/KTX2) atau `.fbx` hanya ke folder **Dungeon** + laporkan ringkasan QA (jumlah tris, status scale applied, FPS, path file).
