# Gray — 24fps Animation & Manual DAW Handoff

- Block key poses stepped first (from Wendy's `templates/SHOT_LIST_TEMPLATE.csv`), verify silhouettes, then spline.
- Before running export, verify timeline markers use valid `[FOLEY]`, `[SFX]`, `[AMB]`, `[BGM]`, or `[VO]` tags for the shot.
- Export markers & optional burn-in proxy:
  ```bash
  blender -b shot.blend -P scripts/blender/export_sound_handoff.py -- --out ./handoff --expected-fps 24 --playblast
  ```
- After Bos's manual DAW master (`48kHz/24-bit WAV`, `-14 LUFS` web / `-23 LUFS` festival), mux lossless:
  ```bash
  ./scripts/blender/master_mux_audio.sh render_final.mp4 master_48k_24b.wav final_web.mp4 web
  ```
