#!/usr/bin/env bash
# Fill thin interior holes of the SAM 3 mask (earbud cable, earbud) with the u2net matte, only inside them.
#   final = sam3 OR (u2net AND close(sam3, R px))
# close = R x (3x3 dilation) then R x (3x3 erosion): fills gaps narrower than ~2R inside the silhouette,
# leaves the outer edge where it was, so background people outside it stay out.
# Usage: sam3_fill.sh <segment.mp4> <sam3_out.mp4> <u2net_matte24.mp4> <out_prefix> [R=20]
set -euo pipefail
SEG=$1; S3=$2; U2=$3; OUT=$4; R=${5:-20}
D=$(printf 'dilation,%.0s' $(seq $R)); E=$(printf 'erosion,%.0s' $(seq $R)); E=${E%,}
ffmpeg -v error -y -i "$S3" -i "$U2" -i "$SEG" -filter_complex \
 "[0:v]format=gray,lut=y='if(gt(val,127),255,0)',split[s1][s2];[s2]${D}${E}[cl];[1:v]format=gray[u];[u][cl]blend=all_mode=darken[fill];[s1][fill]blend=all_mode=lighten,gblur=sigma=1.2,split[m1][m2];[2:v]format=yuv420p[c];[c][m1]alphamerge,format=yuva420p[fg]" \
 -map "[fg]" -c:v libvpx-vp9 -pix_fmt yuva420p -g 1 -auto-alt-ref 0 -b:v 0 -crf 18 -row-mt 1 -an "${OUT}_fg.webm" \
 -map "[m2]" -c:v libx264 -crf 0 -g 1 -pix_fmt yuv420p -an "${OUT}_matte24.mp4"
