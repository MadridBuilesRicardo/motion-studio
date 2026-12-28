"""Find single-frame blinks (a word, the hand cursor or any element that vanishes for one frame) in a render.

Usage: python detectar-parpadeo.py [--bloques] video.mp4 [overlay.mov] ...
  default    whole-frame check: catches big blinks only.
  --bloques  24 px block check: catches a small caption or the hand blinking. Camera moves also show up
             as hits; look at those frames before trusting them.
  With two files where the second is a .mov, the second is composited over the first (text layer over
  background) before checking.
Needs ffmpeg on PATH and numpy in the venv.
"""
import subprocess
import sys

import numpy as np

W, H, B = 960, 540, 24


def frames(paths):
    if len(paths) == 2 and paths[1].endswith(".mov"):
        cmd = ["ffmpeg", "-v", "error", "-i", paths[0], "-i", paths[1], "-filter_complex", f"[0][1]overlay,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    else:
        cmd = ["ffmpeg", "-v", "error", "-i", paths[0], "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32) / 255


def blocks(x):
    return x[: H // B * B, : W // B * B].reshape(H // B, B, W // B, B).mean((1, 3))


def blinks(fr, by_block):
    out = []
    for i in range(1, len(fr) - 1):
        a, b, c = (blocks(fr[j]) for j in (i - 1, i, i + 1)) if by_block else (fr[i - 1], fr[i], fr[i + 1])
        d1, d2, d0 = np.abs(b - a), np.abs(b - c), np.abs(c - a)
        if by_block:
            m = np.minimum(d1, d2)
            n = int(((m > 0.06) & (d0 < 0.4 * m)).sum())
            if n >= 6:
                out.append((i, n))
        else:
            m = min(d1.mean(), d2.mean())
            if m > 0.02 and d0.mean() < 0.5 * m:
                out.append(i)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    by_block = "--bloques" in args
    files = [a for a in args if a != "--bloques"]
    fr = frames(files)
    print(f"== {' + '.join(files)}\n{len(fr)} frames; blinks: {blinks(fr, by_block)}")
