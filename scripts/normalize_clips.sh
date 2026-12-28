#!/usr/bin/env bash
# Normalize every video under <project>/assets to container start_time = 0.
# hyperframes >= 0.10 honors the file's start_time, so a clip starting at 0.033 s
# shows 2 frames early at 60 fps. Fix: lossless stream copy that rebases timestamps;
# only if that fails, re-encode all-intra (-g 1) keeping audio as it was.
# Usage: normalize_clips.sh <project> [--dry-run]
set -euo pipefail
proj="${1:?usage: normalize_clips.sh <project> [--dry-run]}"
dry="${2:-}"
[ -d "$proj/assets" ] || { echo "no assets/ in $proj"; exit 1; }

start_of() { ffprobe -v error -show_entries format=start_time -of csv=p=0 "$1"; }
frames_of() { ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$1"; }
is_zero() { awk -v s="$1" 'BEGIN { exit !(s == "" || s+0 == 0) }'; }

fixed=0; ok=0; failed=0
while IFS= read -r -d '' f; do
  st=$(start_of "$f")
  if is_zero "$st"; then ok=$((ok+1)); echo "ok      $st  $f"; continue; fi
  if [ "$dry" = "--dry-run" ]; then echo "would   $st  $f"; continue; fi
  tmp="${f%.*}.norm.tmp.${f##*.}"
  # 1) lossless: same pixels, timestamps rebased to 0
  ffmpeg -v error -y -i "$f" -map 0 -c copy -avoid_negative_ts make_zero "$tmp"
  how="copy"
  if ! is_zero "$(start_of "$tmp")"; then
    # 2) fallback: re-encode all-intra; keep audio stream if present (copied as is)
    ffmpeg -v error -y -i "$f" -map 0:v:0 -map 0:a? -vf setpts=PTS-STARTPTS -af asetpts=PTS-STARTPTS \
      -c:v libx264 -preset slow -crf 15 -g 1 -pix_fmt yuv420p -c:a aac -b:a 192k "$tmp"
    how="re-encode"
  fi
  new=$(start_of "$tmp"); fa=$(frames_of "$f"); fb=$(frames_of "$tmp")
  if is_zero "$new" && [ "$fa" = "$fb" ]; then
    mv "$tmp" "$f"; fixed=$((fixed+1)); echo "fixed   $st -> $new  ($how, $fb frames)  $f"
  else
    rm -f "$tmp"; failed=$((failed+1)); echo "FAILED  $st -> $new  frames $fa -> $fb  $f"
  fi
done < <(find "$proj/assets" -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.webm' -o -iname '*.m4v' \) -not -name '*.norm.tmp.*' -print0)

echo "summary: $ok already 0 · $fixed fixed · $failed failed"
[ "$failed" -eq 0 ]
