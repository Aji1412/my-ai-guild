# XR Spatial Comfort & Audio Spec (`XR_SPEC.md`)

> Kunci sebelum membangun scene AR/VR/MR di WebXR atau Unity OpenXR.

## 1. XR Contract
- **Project:** `<Nama Proyek XR>`
- **Mode:** `[ ] AR` | `[ ] VR` | `[ ] MR Passthrough`
- **Stack:** `[ ] WebXR (@react-three/xr)` | `[ ] Unity OpenXR / Meta XR`
- **Device Target:** `<Meta Quest 3 / Mobile WebAR / PCVR>`

## 2. Comfort & Performance Budget (Non-Negotiable)
- **Target FPS:** `72–90 FPS` (standalone/WebXR) | `90–120 FPS` (PCVR)
- **Locomotion:** Teleport + Snap Turn (`30°–45°`). Dilarang menggerakkan kamera tanpa input user.
- **Asset Budget (Blender -> XR):**
  - Export `.glb` (Draco + KTX2/WebP) atau `.fbx` (Unity).
  - Draw calls standalone `< 120`, hindari tumpukan alpha overdraw, bake static lighting.

## 3. Ergonomic Spatial UI
- **Jarak Panel:** `1.2m – 2.5m` dari eye level dalam FOV sentral `30° – 60°`.
- **Hit Target:** Minimum `0.048m` (`4.8cm`) untuk hand-tracking pinch/poke atau raycast.
- **Tokens:** Selaras `shared/brand_tokens.json` (kontras tinggi di passthrough).

## 4. Manual Spatial Audio Map (DAW Handoff)
> Audio final di-mix manual oleh Bos di DAW (`48kHz / 24-bit WAV`). Pisahkan stem **Mono Point-Source** vs **360° Ambisonics**.

| Stem File | Tipe | Posisi / Zona | Attenuation & Occlusion |
| :--- | :--- | :--- | :--- |
| `amb_room_foa.wav` | 1st-Order Ambisonics (4ch) | Global bed | Tanpa attenuation jarak |
| `sfx_ui_pinch_mono.wav` | Mono (HRTF 3D) | Panel UI | Roll-off cepat (`0.5m–3m`) |
| `sfx_prop_mono.wav` | Mono (HRTF 3D) | Objek interaktif | Inverse distance + reverb ruang |
| `vo_companion_mono.wav` | Mono (HRTF 3D) | Avatar AI | Prioritas kejernihan |

## 5. Async Embodied AI
- Panggilan LLM/tool berjalan async di luar render thread XR agar FPS tetap stabil.
