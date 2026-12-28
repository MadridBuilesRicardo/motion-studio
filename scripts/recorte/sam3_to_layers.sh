#!/usr/bin/env bash
# SAM 3 raw mask (black/white H.264) + original segment -> alpha WebM + gray matte at native fps.
# Usage: sam3_to_layers.sh <segment.mp4> <sam3_out.mp4> <out_prefix> [--soft]
#   --soft: 1.5 px gaussian on the hard mask edge (SAM 3 gives a binary mask with stair-step edges).
set -euo pipefail
SEG=$1; MASK=$2; OUT=$3; SOFT=${4:-}
# threshold kills H.264 noise around 0/255; full-range input (yuvj420p) is read as gray directly
M="format=gray,lut=y='if(gt(val,127),255,0)'"
[ "$SOFT" = "--soft" ] && M="$M,gblur=sigma=1.5"
ffmpeg -v error -y -i "$MASK" -i "$SEG" -filter_complex \
 "[0:v]${M},split[m1][m2];[1:v]format=yuv420p[c];[c][m1]alphamerge,format=yuva420p[fg]" \
 -map "[fg]" -c:v libvpx-vp9 -pix_fmt yuva420p -g 1 -auto-alt-ref 0 -b:v 0 -crf 18 -row-mt 1 -an "${OUT}_fg.webm" \
 -map "[m2]" -c:v libx264 -crf 0 -g 1 -pix_fmt yuv420p -an "${OUT}_matte24.mp4"
