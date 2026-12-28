"""Track a screen quad with CoTracker3 (Meta, offline model) + per-frame RANSAC homography.

Query points: a dense grid inside the (slightly expanded) quad on frame 0. CoTracker tracks them
jointly through the whole clip (handles low texture and fast motion far better than KLT).
For each frame: homography frame0 -> t from the points CoTracker marks visible, corners = H * quad0.
Hand/finger points moving on their own are rejected by RANSAC.

Usage: python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- \
         python track_cotracker.py <clip.mp4> <out.json> --init x,y x,y x,y x,y [--grid 24]
       [--outer 1.05] [--window 24] [--device mps|cpu] [--debug dir]
Memory: the clip is tracked in windows of --window frames (each window re-seeds from the last
frame of the previous one), so memory depends on the window, not the clip length. The whole
155-frame clip in one pass needed >61 GB and froze the Mac (27-dic). Measured on cpu: window 24
= 4.6 GB peak, 48 = 7.7 GB, whole clip > 8 GB. Always run it via heavy.py.
Weights download once from Meta (~100 MB) to ~/.cache/torch/hub/checkpoints.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")  # grid_sampler_3d has no MPS kernel

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent / "vendor" / "co-tracker"))
from hubconf import cotracker3_offline  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("out")
    ap.add_argument("--init", nargs=4, required=True)
    ap.add_argument("--grid", type=int, default=24)
    ap.add_argument("--outer", type=float, default=1.05)
    # cpu, not mps: on MPS the grid_sampler fallback blew past 8 GB even with 16-frame windows.
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--max-side", type=int, default=512, help="downscale for the tracker (coords scaled back)")
    ap.add_argument("--window", type=int, default=24, help="frames per tracker pass (bounds memory)")
    ap.add_argument("--debug")
    a = ap.parse_args()

    cap = cv2.VideoCapture(a.clip)
    fps = cap.get(cv2.CAP_PROP_FPS)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    keep = {0, n // 2, n - 1}  # full-res frames kept only for the debug overlays
    full, small = {}, []
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    s = min(1.0, a.max_side / max(h, w))
    while True:  # frame by frame: only the downscaled copy stays in memory
        ok, f = cap.read()
        if not ok:
            break
        if len(small) in keep:
            full[len(small)] = f
        small.append(cv2.resize(f, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA)[..., ::-1])
    quad0 = np.float32([list(map(float, p.split(","))) for p in a.init])
    c = quad0.mean(axis=0)
    big = (quad0 - c) * a.outer + c
    mask = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(mask, big.astype(np.int32), 255)
    xs = np.linspace(big[:, 0].min(), big[:, 0].max(), a.grid)
    ys = np.linspace(big[:, 1].min(), big[:, 1].max(), a.grid)
    pts = np.array([(x, y) for y in ys for x in xs if mask[int(min(y, h - 1)), int(min(x, w - 1))]], np.float32)
    q = torch.tensor(np.c_[np.zeros(len(pts)), pts * s], dtype=torch.float32)[None]
    video = torch.tensor(np.stack(small)).permute(0, 3, 1, 2)[None].float()

    model = cotracker3_offline().to(a.device)
    t0 = time.time()
    T = video.shape[1]
    tracks = np.zeros((T, len(pts), 2), np.float32)
    vis = np.zeros((T, len(pts)), bool)
    start = 0
    while True:
        end = min(T, start + a.window)
        with torch.no_grad():
            tr, vs = model(video[:, start:end].to(a.device), queries=q.to(a.device), backward_tracking=False)
        tracks[start:end] = tr[0].cpu().numpy()
        vis[start:end] = vs[0].cpu().numpy() > 0.5
        del tr, vs
        if a.device == "mps":
            torch.mps.empty_cache()
        if end == T:
            break
        q = torch.tensor(np.c_[np.zeros(len(pts)), tracks[end - 1]], dtype=torch.float32)[None]
        start = end - 1
    el = time.time() - t0
    tracks /= s  # T x N x 2 (full-res px)
    out, inl = [], []
    for t in range(len(small)):
        m = vis[t]
        H, ok = cv2.findHomography(pts[m], tracks[t][m], cv2.RANSAC, 2.0)
        inl.append(int(ok.sum()) if ok is not None else 0)
        quad = cv2.perspectiveTransform(quad0[None], H)[0] if H is not None else np.float32(out[-1])
        out.append(quad.round(3).tolist())
    Path(a.out).write_text(json.dumps({"fps": fps, "size": [w, h], "order": "tl,tr,br,bl",
                                       "method": f"cotracker3-offline grid{a.grid} + ransac homography",
                                       "frames": out}))
    print(f"frames={len(out)} points={len(pts)} device={a.device} track_time={el:.1f}s "
          f"inliers min/median={min(inl)}/{int(np.median(inl))}")
    if a.debug:
        d = Path(a.debug)
        d.mkdir(parents=True, exist_ok=True)
        for t in sorted(k for k in full if k < len(small)):
            v = full[t].copy()
            for p, ok in zip(tracks[t], vis[t]):
                cv2.circle(v, tuple(p.astype(int)), 1, (0, 255, 0) if ok else (0, 0, 255), -1)
            cv2.polylines(v, [np.int32(out[t])], True, (0, 0, 255), 1, cv2.LINE_AA)
            cv2.imwrite(str(d / f"overlay_{t:04d}.png"), v)


if __name__ == "__main__":
    main()
