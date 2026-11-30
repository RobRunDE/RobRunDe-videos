#!/usr/bin/env bash
# Rendert ein Video: bash pipeline/render.sh videos/NNN-slug
set -euo pipefail
D="$1"; cd "$(dirname "$0")/.."
python3 "$D/scenes.py" "$D/video_noaudio.mp4"
python3 pipeline/mix.py "$D" "$D/video.mp4"
ffmpeg -i "$D/video.mp4" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
