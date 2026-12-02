# XR Spatial Comfort & Audio Specification (`XR_SPEC.md`)

> Duplikasi template ini ke `04-xr-spatial/<nama-proyek>/XR_SPEC.md` sebelum membangun scene AR/VR/MR.

## 1. XR Contract
- **Project Name:** `<Nama Proyek XR>`
- **Reality Mode:** `[ ] AR` | `[ ] VR` | `[ ] MR Passthrough`
- **Target Stack:** `[ ] WebXR (@react-three/xr)` | `[ ] Unity OpenXR / Meta XR`
- **Target Device:** `<Meta Quest 3 / VisionOS / Mobile WebAR / PCVR>`

## 2. Motion Comfort & Performance Budget (Non-Negotiable)
- **Target Frame Rate:** `72–90 FPS` (standalone/WebXR) | `90–120 FPS` (PCVR)
- **Locomotion:** Teleport + Snap Turn (`30°–45°`) sebagai default; **dilarang** memaksa pergerakan kamera tanpa input user.
- **Asset Budget (Blender -> XR):**
  - Format: `.glb` (WebXR, Draco + KTX2/WebP compressed) atau `.fbx` (Unity).
  - Draw calls standalone: `< 120`
  - Hindari tumpukan alpha transparency (overdraw); bake static lighting sebisa mungkin.

## 3. Ergonomic Spatial UI
- **Viewing Distance:** `1.2m – 2.5m` dari eye level.
- **Comfort FOV:** Konten utama di zona sentral `30° – 60°`.
- **Interaction Target:** Minimal `4.8cm` (`0.048m`) untuk hand-tracking pinch/poke atau controller raycast.
- **Visual Tokens:** Selaraskan warna & tipografi dengan `shared/brand_tokens.json` (kontras tinggi agar terbaca di passthrough).

## 4. Manual Spatial Audio Architecture (DAW Handoff)
> Audio final di-mix manual di DAW (`48kHz / 24-bit WAV`). Pisahkan stem **Mono Point-Source** vs **360° Ambisonics**.

| Stem / Cue | Tipe | Posisi / Zona | Attenuation & Occlusion |
| :--- | :--- | :--- | :--- |
| `amb_room_foa.wav` | 1st-Order Ambisonics (4ch) | Global bed | Tanpa attenuation jarak |
| `sfx_ui_pinch_mono.wav` | Mono (HRTF 3D) | Posisi panel UI | Roll-off cepat (`0.5m–3m`) |
| `sfx_prop_mono.wav` | Mono (HRTF 3D) | Objek interaktif | Inverse distance + room reverb |
| `vo_companion_mono.wav` | Mono (HRTF 3D) | Avatar AI | Occlusion ringan, prioritas kejernihan |

## 5. Async Agentic XR Integration (Jika Ada AI Companion)
- Semua panggilan LLM / tool / TTS berjalan **asynchronous** di luar render loop XR agar frame rate tidak pernah drop.
- Sediakan feedback state spasial (`listening`, `thinking`, `speaking`) di dekat avatar.
