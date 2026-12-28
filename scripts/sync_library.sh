#!/usr/bin/env bash
# Author-only: refresh the light library shipped in the repo (library/) from the full local library.
# Light = cards, catalog, transcripts and timing JSON (no contact sheets: they show third-party frames). No videos, frames, audio or third-party repos.
# Usage: sync_library.sh [FULL_LIBRARY]   (default ~/Desktop/projects/Cloudflare/video_references)
set -euo pipefail
SRC="${1:-$HOME/Desktop/projects/Cloudflare/video_references}"
DST="$(cd "$(dirname "$0")/.." && pwd)/library"
[ -d "$SRC" ] || { echo "no library at $SRC"; exit 1; }
rsync -a --delete --prune-empty-dirs \
  --exclude '_repos/' --exclude '_bakeoff_modelos/' --exclude '_brands/' \
  --exclude '_palmier/' \
  --include '*/' --include '*.md' --include 'cuts.json' --include 'beats.json' --include 'meta.json' \
  --exclude '*' "$SRC/" "$DST/"
# Client names -> generic wording, from a PRIVATE map that never goes in the repo.
SCRUB="$HOME/.config/motion-studio/public-scrub.sed"
if [ -f "$SCRUB" ]; then find "$DST" \( -name "*.md" -o -name "*.json" \) -exec sed -i '' -f "$SCRUB" {} +; else echo "warning: no $SCRUB, client names not scrubbed"; fi
du -sh "$DST"; find "$DST" -name CARD.md | wc -l | xargs echo "cards:"
