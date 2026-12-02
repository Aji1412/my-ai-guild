# Modeling & Retopology Hygiene

- Apply Scale/Rotation (`Ctrl+A`) before rigging, UV unwrapping, or exporting.
- Keep quad-dominant deformation loops around joints (shoulders, elbows, knees, face).
- Use real-world metric scale (`1 unit = 1 meter`) for predictable physics, lighting, and XR export.
- For Game/XR export: triangulate cleanly, pack textures, and target `< 15k tris` per hero prop/character for standalone XR.
