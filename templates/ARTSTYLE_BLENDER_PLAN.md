# Art-Style Breakdown -> Blender MCP Execution Plan (`ARTSTYLE_BLENDER_PLAN.md`)

> Digunakan oleh **`gray`** sebelum mengeksekusi perintah `blender-mcp` agar hasil 3D (game asset / animasi) setia pada gambar referensi (mis. *Arcane*, *Spider-Verse*, *Ghibli*, *Hades*).

## 1. Referensi & Target Output
- **Referensi Visual:** `<Nama karya / path gambar referensi, mis. Arcane (Fortiche) / Hades / Ghibli>`
- **Target Pakai:** `[ ] Animasi 24fps (AgX)` | `[ ] Game Asset (.glb/.fbx untuk Jellal)` | `[ ] XR (< 120 draw calls)`
- **Target Poly / Texture Budget:** `<mis. Hero < 15k tris, 2K packed textures / Film bebas subdiv>`
- **Dungeon Output Path:** `<~/dungeons/blender-shorts/<proyek>/scene.blend>`

## 2. Breakdown 6 Lapis Art-Style (Visual DNA)
| Lapis | Analisis dari Gambar Referensi | Terjemahan Teknis di Blender |
| :--- | :--- | :--- |
| **1. Siluet & Proporsi** | `<Ciri bentuk: mis. bidang pahatan tegas/planar, bahu lebar, rambut chunk bersudut>` | `<Base mesh -> planar sculpt / Bevel tajam + Weighted Normal, hindari subdiv terlalu halus>` |
| **2. Tekstur & Sapuan Kuas** | `<Ciri permukaan: mis. sapuan kuas terarah, AO hangat/gelap di lipatan, detail fokus di wajah>` | `<Procedural brush Noise (stretch UV) + Voronoi breakup + Ambient Occlusion node / Texture Paint>` |
| **3. Shader & Hue Shift** | `<Ciri bayangan: mis. terminasi tajam tapi lembut, bayangan geser hue ke ungu/teal>` | `<Hybrid Principled + Shader to RGB -> ColorRamp hue-shift + Roughness mask terkontrol>` |
| **4. Lighting & Warna** | `<Key vs Rim: mis. key hangat amber vs rim cyan/magenta kontras tinggi>` | `<Area Key + Rim kuat + World gelap + Principled Volume tipis (clamped)>` |
| **5. Kamera & Compositor** | `<Lensa & finish: mis. 50mm–85mm, Kuwahara painterly lembut, subtle Fog Glow & grain>` | `<Camera lens + AgX Medium High Contrast + Compositor Kuwahara (Anisotropic) + Glare>` |
| **6. Motion / Pacing** | `<Jika animasi: 24fps penuh atau stepped 12fps (on twos) saat beat impact>` | `<Lock 24fps frame 0 + Stepped Interpolation modifier di beat tertentu>` |

## 3. Antrean Eksekusi Step-by-Step (`blender-mcp`)
> Jalankan berurutan; wajib **Visual QA render viewport** di setiap checkpoint sebelum lanjut!

- [ ] **Step 1 — Scene Lock:** Set `24 fps`, Color Management `AgX`, metric scale (`1m`), buat Collections (`00_Camera`, `01_Geo`, `02_Lights`, `03_FX`).
- [ ] **Step 2 — Silhouette Blockout & Camera Lock:** Bangun proporsi makro + kunci sudut kamera -> **QA Checkpoint #1 (cek siluet)**.
- [ ] **Step 3 — Planar Detail & Retopo/Bevel:** Pahat/bevel bidang keras, rambut/lipatan kain, `Ctrl+A` Apply Scale/Rotation -> **QA Checkpoint #2**.
- [ ] **Step 4 — Shader & Brushstroke Pass:** Bangun node tree NPR/Painterly + Hue-shifted AO + Roughness mask -> **QA Checkpoint #3**.
- [ ] **Step 5 — Lighting, Rim & Compositor Pass:** Pasang Key/Rim/Fill, atur Compositor (`Kuwahara` / `Glare` / `Color Balance`) -> **QA Checkpoint #4 (bandingkan side-by-side dengan gambar referensi)**.
- [ ] **Step 6 — Handoff:**
  - Game/XR (`jellal`): Bake map jika perlu -> export `.glb` / `.fbx` ke Dungeon.
  - Animasi (Bos DAW): Pasang marker `[FOLEY]`/`[SFX]`/`[AMB]`/`[BGM]`/`[VO]` -> jalankan `scripts/blender/export_sound_handoff.py`.
