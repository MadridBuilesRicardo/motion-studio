#!/usr/bin/env bash
# Installs the local transcriber used by ref_ingest.py (faster-whisper on Python 3.12; 3.15 has no onnxruntime).
set -euo pipefail
V="$HOME/.config/motion-studio/whisper-venv"
uv venv -q -p 3.12 "$V"
VIRTUAL_ENV="$V" uv pip install -q faster-whisper==1.1.1 requests==2.32.3
"$V/bin/python" -c "import faster_whisper; print('faster-whisper ok')"
