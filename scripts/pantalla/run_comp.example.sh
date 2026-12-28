#!/bin/bash
# Full pipeline on the synthetic green-screen clip: track -> plate -> occluder -> track.js -> lint -> render -> gates.
# Every heavy step goes through heavy.py (one at a time, killed above 6 GB).
set -e
cd "$(dirname "$0")/.."
P=tools/.venv/bin/python
H="python3 $HOME/.claude/skills/motion-studio/scripts/heavy.py --"
export HF_PKG=hyperframes@0.10.79
source ~/.nvm/nvm.sh >/dev/null && nvm use 22 >/dev/null
# 1. corners (OpenCV edge mode: flat green screen). Init = 4 corners read by eye on frame 0 (tools/pick_grid.py)
$H $P tools/track_screen.py footage/synthetic_raw.mp4 track/syn_edges_gray.json \
   --init 245,445 507,458 488,1012 212,1010 --mode edges --debug track/dbg_edges_gray
$P tools/drift.py track/syn_edges_gray.json footage/gt_corners.json
# 2. plate: start_time 0, 1080x1920, all-intra
$H ffmpeg -v error -y -i footage/synthetic_raw.mp4 -vf "setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,format=yuv420p" \
   -r 30 -c:v libx264 -crf 16 -g 1 -an comp/assets/plate.mp4
# 3. occluder (hand, island, bezel corners) by chroma key inside the tracked quad
$H $P tools/make_occluder.py comp/assets/plate.mp4 track/syn_edges_gray.json comp/assets/occluder.webm track/occluder_matte.mp4
# 4. corners -> JS (loaded synchronously by index.html)
$P tools/corners_to_js.py track/syn_edges_gray.json comp/assets/track.js
# 5. lint + render
(cd comp && npx -y $HF_PKG lint . && $H npx -y $HF_PKG render . -o renders/pantalla-tracking-v1.mp4 --workers 1)
# 6. gates
T=0,1,2,2.5,4,4.9
$H python3 ~/.claude/skills/motion-studio/scripts/frame_gates.py determinism comp --at $T --out gates/det | tee gates/determinism.txt
$H python3 ~/.claude/skills/motion-studio/scripts/frame_gates.py parity comp comp/renders/pantalla-tracking-v1.mp4 --at $T --out gates/par | tee gates/parity.txt || true
$P tools/parity_regions.py gates/par track/syn_edges_gray.json 30 $T | tee gates/parity_regions.txt
$P tools/green_leak.py comp/renders/pantalla-tracking-v1.mp4 track/syn_edges_gray.json
