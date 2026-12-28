#!/usr/bin/env bash
# Build the two aligned layers for a "subject in front" shot.
# Usage: prep_layers.sh <segment.mp4> <cut.webm from remove-background> <out_prefix> [W H FPS] [--raw]
#   <out_prefix>_plate.mp4  original footage, H.264 all-intra (-g 1), W x H, FPS
#   <out_prefix>_fg.webm    subject with alpha, VP9 yuva420p all-intra, same crop/fps
#   <out_prefix>_matte.mp4  the final matte as gray video (for the edge-flicker gate)
# Matte cleanup (default): 3-frame weighted temporal blend + hardening of the soft band.
# --raw skips the cleanup (to compare).
set -euo pipefail
SEG=$1; CUT=$2; OUT=$3; W=${4:-1080}; H=${5:-1920}; FPS=${6:-30}; RAW=${7:-}
FIT="scale=${W}:${H}:force_original_aspect_ratio=increase:flags=lanczos,crop=${W}:${H},fps=${FPS}"
if [ "$RAW" = "--raw" ]; then
  CLEAN="null"
else
  # tmix smooths 1-frame pulses; lut maps alpha 40..215 -> 0..255 (kills faint ghosts, keeps edges soft)
  CLEAN="tmix=frames=3:weights='1 2 1',lut=y='clip((val-40)*255/175,0,255)'"
fi
# Matte from the libvpx decoder (the native vp9 decoder drops alpha).
ffmpeg -v error -y -c:v libvpx-vp9 -i "$CUT" -i "$SEG" -filter_complex \
  "[0:v]alphaextract,format=gray,${CLEAN},${FIT},format=gray[m];[1:v]${FIT},format=yuv420p[c];[m]split[m1][m2];[c][m1]alphamerge,format=yuva420p[fg]" \
  -map "[fg]" -c:v libvpx-vp9 -pix_fmt yuva420p -g 1 -auto-alt-ref 0 -b:v 0 -crf 18 -row-mt 1 -an "${OUT}_fg.webm" \
  -map "[m2]" -c:v libx264 -crf 0 -g 1 -pix_fmt yuv420p -an "${OUT}_matte.mp4"
ffmpeg -v error -y -i "$SEG" -vf "${FIT},format=yuv420p" -c:v libx264 -crf 16 -g 1 -pix_fmt yuv420p -an "${OUT}_plate.mp4"
ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate:stream_tags=alpha_mode -of compact "${OUT}_fg.webm" "${OUT}_plate.mp4" 2>/dev/null || true
