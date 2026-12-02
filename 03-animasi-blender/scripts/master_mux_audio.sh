#!/usr/bin/env bash
# Mux final Blender video render (-c:v copy) with manual DAW master WAV (48kHz / 24-bit).
# Never alters or re-processes the user's manual audio mix; optionally prints integrated LUFS.
#
# Usage:
#   ./master_mux_audio.sh <video_in> <audio_wav_in> <output_file> [web|festival]
#
# Presets:
#   web       (default) Video copy + AAC 320k @ 48kHz, +faststart (target -14 LUFS)
#   festival            Video copy + uncompressed PCM 24-bit (pcm_s24le) @ 48kHz (target -23 LUFS)

set -euo pipefail

if [[ $# -lt 3 || $# -gt 4 ]]; then
  echo "Usage: $0 <video_in> <audio_wav_in> <output_file> [web|festival]" >&2
  exit 1
fi

VIDEO_IN="$1"
AUDIO_IN="$2"
OUTPUT_FILE="$3"
PRESET="${4:-web}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "Error: ffmpeg not found in PATH." >&2
  exit 1
fi

[[ -f "$VIDEO_IN" ]] || { echo "Error: video input not found: $VIDEO_IN" >&2; exit 1; }
[[ -f "$AUDIO_IN" ]] || { echo "Error: audio input not found: $AUDIO_IN" >&2; exit 1; }

echo "[mux] Measuring integrated loudness (read-only) for: $AUDIO_IN"
ffmpeg -hide_banner -nostats -i "$AUDIO_IN" -af ebur128=framelog=quiet -f null - 2>&1 \
  | grep -E "I:|LRA:|Peak:" | tail -n 3 || true

case "$PRESET" in
  web)
    ffmpeg -y -hide_banner \
      -i "$VIDEO_IN" -i "$AUDIO_IN" \
      -map 0:v:0 -map 1:a:0 \
      -c:v copy \
      -c:a aac -b:a 320k -ar 48000 \
      -movflags +faststart \
      -shortest \
      "$OUTPUT_FILE"
    ;;
  festival)
    ffmpeg -y -hide_banner \
      -i "$VIDEO_IN" -i "$AUDIO_IN" \
      -map 0:v:0 -map 1:a:0 \
      -c:v copy \
      -c:a pcm_s24le -ar 48000 \
      -shortest \
      "$OUTPUT_FILE"
    ;;
  *)
    echo "Error: unknown preset '$PRESET'. Use 'web' or 'festival'." >&2
    exit 1
    ;;
esac

echo "[mux] Done ($PRESET): $OUTPUT_FILE"
