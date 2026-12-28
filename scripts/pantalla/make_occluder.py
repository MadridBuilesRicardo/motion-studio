"""Build the occluder layer (what is in FRONT of the screen: thumb, fingers, island, bezel corners)
from a plate whose screen is a flat chroma green. Frame by frame (never the whole clip in memory).

alpha = 1 where the pixel is not screen-green, inside the tracked quad (dilated); 0 elsewhere.
Green spill on the kept pixels is clamped (G <= max(R, B)).

Usage: python make_occluder.py <plate.mp4> <corners.json> <out_fg.webm> <out_matte.mp4>
       [--lo 25] [--hi 70] [--dilate 10]
corners.json may be at another resolution: it is scaled to the plate size.
Outputs: VP9 yuva420p all-intra WebM (for HyperFrames) + gray matte MP4 (to inspect / flicker gate).
"""
import argparse
import json
import subprocess

import cv2
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plate")
    ap.add_argument("corners")
    ap.add_argument("out_fg")
    ap.add_argument("out_matte")
    ap.add_argument("--lo", type=float, default=25)
    ap.add_argument("--hi", type=float, default=70)
    ap.add_argument("--dilate", type=int, default=10)
    a = ap.parse_args()

    cj = json.load(open(a.corners))
    cap = cv2.VideoCapture(a.plate)
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    sx, sy = w / cj["size"][0], h / cj["size"][1]
    enc = ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-g", "1", "-auto-alt-ref", "0", "-b:v", "0",
           "-crf", "18", "-row-mt", "1", "-an"]
    fg = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}",
                           "-r", str(fps), "-i", "-", *enc, a.out_fg], stdin=subprocess.PIPE)
    mt = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{w}x{h}",
                           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "0", "-g", "1", "-pix_fmt",
                           "yuv420p", "-an", a.out_matte], stdin=subprocess.PIPE)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * a.dilate + 1,) * 2)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        quad = np.float32(cj["frames"][min(i, len(cj["frames"]) - 1)]) * [sx, sy]
        region = np.zeros((h, w), np.uint8)
        cv2.fillConvexPoly(region, quad.round().astype(np.int32), 255, cv2.LINE_AA)
        region = cv2.dilate(region, k)
        b, g, r = [c.astype(np.float32) for c in cv2.split(f)]
        greenness = g - np.maximum(r, b)
        alpha = 1 - np.clip((greenness - a.lo) / (a.hi - a.lo), 0, 1)
        alpha = cv2.GaussianBlur(alpha, (0, 0), 0.7) * (region / 255.0)
        g2 = np.minimum(g, np.maximum(r, b))  # despill: no pixel kept in front may be greener than its R/B
        out = np.dstack([b, g2, r, alpha * 255]).clip(0, 255).astype(np.uint8)
        fg.stdin.write(out.tobytes())
        mt.stdin.write((alpha * 255).astype(np.uint8).tobytes())
        i += 1
    for p in (fg, mt):
        p.stdin.close()
        p.wait()
    print(f"frames={i} size={w}x{h} fps={fps}")


if __name__ == "__main__":
    main()
