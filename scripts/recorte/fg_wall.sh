#!/usr/bin/env bash
# Person layer for a flat-wall shot: matte eroded 2 px (kills the colour fringe of the old background)
# and extruded down from row ROW to the counter edge (no wall sliver between the body and the surface).
# Usage: fg_wall.sh <plate.mp4> <matte.mp4> <out.webm> [ROW=1510] [BAND=60]
set -euo pipefail
PLATE=$1; MATTE=$2; OUT=$3; ROW=${4:-1510}; BAND=${5:-60}
ffmpeg -v error -y -i "$PLATE" -i "$MATTE" -filter_complex \
 "[1:v]format=gray,erosion,erosion,split[m][m2];[m2]crop=iw:1:0:${ROW},scale=iw:${BAND}:flags=neighbor,pad=iw:1920:0:${ROW}:black[row];[m][row]blend=all_mode=lighten,format=gray[mm];[0:v]format=yuv420p[c];[c][mm]alphamerge,format=yuva420p[fg]" \
 -map "[fg]" -c:v libvpx-vp9 -pix_fmt yuva420p -g 1 -auto-alt-ref 0 -b:v 0 -crf 18 -row-mt 1 -an "$OUT"
