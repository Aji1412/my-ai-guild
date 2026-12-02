# Manual DAW Sound Handoff

## 1. Export Markers & Optional Burn-In Proxy
```bash
blender -b shot.blend -P scripts/blender/export_sound_handoff.py -- \
  --out ./handoff --expected-fps 24 --playblast
```
Produces: `audio_cue_sheet.csv`, `reaper_markers.csv`, and `playblast_burnin_proxy.mp4`.

## 2. Manual DAW Mastering Targets
- Format: `48kHz / 24-bit WAV`
- Loudness: `-14 LUFS` (web/social) or `-23 LUFS` (broadcast/festival)

## 3. Lossless Video + Master WAV Mux
```bash
./scripts/blender/master_mux_audio.sh render_final.mp4 master_48k_24b.wav final_web.mp4 web
./scripts/blender/master_mux_audio.sh render_final.mov master_48k_24b.wav final_fest.mov festival
```
