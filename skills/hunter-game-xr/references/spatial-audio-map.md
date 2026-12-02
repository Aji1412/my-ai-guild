# Manual Spatial Audio Map (DAW Handoff)

- **Mono Point-Source Stems (`*_mono.wav`, 48kHz/24-bit):** Used for 3D HRTF spatializers (`PannerNode` in WebXR / Meta XR Audio SDK in Unity). Never bake stereo reverb into mono point sources.
- **Ambisonics Beds (`*_foa.wav`, 4ch 1st-Order Ambisonics):** Used for head-tracked 360° room tone and outdoor ambience.
- Document exact distance roll-off (`refDistance`, `maxDistance`), room reverb zones, and occlusion surfaces in `templates/XR_SPEC.md` for manual DAW mixing.
