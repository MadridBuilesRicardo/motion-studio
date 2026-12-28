#!/bin/bash
# One-time setup for the screen-tracking tools (Python 3.12 via uv). Creates venvs next to this script.
#   bash setup.sh            -> .venv (OpenCV: track_screen, make_occluder, gates)
#   bash setup.sh cotracker  -> also .venv-cotracker + CoTracker3 at the tested commit (CPU only; never MPS)
set -e
cd "$(dirname "$0")"
uv venv -p 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt
if [ "${1:-}" = "cotracker" ]; then
  [ -d vendor/co-tracker ] || git clone https://github.com/facebookresearch/co-tracker vendor/co-tracker
  git -C vendor/co-tracker checkout 82e02e8
  uv venv -p 3.12 .venv-cotracker
  uv pip install --python .venv-cotracker/bin/python -r requirements-cotracker.txt
  uv pip install --python .venv-cotracker/bin/python -e vendor/co-tracker
fi
