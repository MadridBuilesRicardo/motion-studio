"""Build a SYNTHETIC film-like test clip: a phone with a green screen moving in 3D,
a thumb that taps over the screen, fingers wrapping the edge, motion blur, defocus,
grain and H.264 compression. No paid generation. Writes the ground-truth screen corners.

Usage: python gen_synthetic.py <background_clip.mp4> <out_dir>
Outputs: synthetic_raw.mp4 (30 fps, 720x1280, 5 s) and gt_corners.json
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

W, H, FPS, N = 720, 1280, 30, 150
SUB = 4  # temporal sub-samples per frame -> real motion blur
F = 1500.0  # pinhole focal length in px

# Canonical phone space (px). Screen = rounded rect inset in the body.
BW, BH, INSET = 440, 900, 16
SCREEN = np.float32([[INSET, INSET], [BW - INSET, INSET], [BW - INSET, BH - INSET], [INSET, BH - INSET]])
BODY = np.float32([[0, 0], [BW, 0], [BW, BH], [0, BH]])


def rounded_mask(w, h, r, x0=0, y0=0, size=None):
    size = size or (h, w)
    m = np.zeros(size, np.uint8)
    cv2.rectangle(m, (x0 + r, y0), (x0 + w - r, y0 + h), 255, -1)
    cv2.rectangle(m, (x0, y0 + r), (x0 + w, y0 + h - r), 255, -1)
    for cx, cy in [(x0 + r, y0 + r), (x0 + w - r, y0 + r), (x0 + r, y0 + h - r), (x0 + w - r, y0 + h - r)]:
        cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m


def phone_canvas():
    """RGBA phone: dark body, green screen with soft gradient + reflection band, island."""
    img = np.zeros((BH, BW, 4), np.float32)
    body = rounded_mask(BW, BH, 70).astype(np.float32) / 255
    img[..., :3] = (38, 38, 42)  # BGR dark graphite
    # subtle metallic edge highlight
    edge = cv2.GaussianBlur(body, (0, 0), 3) - cv2.GaussianBlur(body, (0, 0), 1.2)
    img[..., :3] += np.clip(edge, 0, 1)[..., None] * 120
    scr = rounded_mask(BW - 2 * INSET, BH - 2 * INSET, 54, INSET, INSET, (BH, BW)).astype(np.float32) / 255
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    green = np.zeros((BH, BW, 3), np.float32)
    shade = 0.85 + 0.15 * (1 - yy / BH)
    green[..., 0], green[..., 1], green[..., 2] = 60 * shade, 178 * shade, 40 * shade
    band = np.exp(-(((xx * 0.6 + yy * 0.8) - 520) / 70) ** 2) * 28  # reflection
    green += band[..., None]
    img[..., :3] = img[..., :3] * (1 - scr[..., None]) + green * scr[..., None]
    island = rounded_mask(120, 34, 17, BW // 2 - 60, 34, (BH, BW)).astype(np.float32) / 255
    img[..., :3] *= (1 - island[..., None])
    img[..., 3] = body
    return img


def capsule(canvas_hw, p0, p1, r):
    m = np.zeros(canvas_hw, np.uint8)
    cv2.line(m, tuple(map(int, p0)), tuple(map(int, p1)), 255, int(2 * r), cv2.LINE_AA)
    for p in (p0, p1):
        cv2.circle(m, tuple(map(int, p)), int(r), 255, -1, cv2.LINE_AA)
    return m


def hand_layer(t):
    """Thumb + fingers in a canvas larger than the phone (they stick out of it). Returns RGBA, offset."""
    pad = 220
    hw = (BH + 2 * pad, BW + 2 * pad)
    tap = 0.5 - 0.5 * np.cos(2 * np.pi * t / 1.6)  # thumb taps every 1.6 s
    tip = np.array([pad + 300 - 30 * tap, pad + 610 - 70 * tap])
    base = np.array([pad + BW + 150, pad + BH + 140])
    thumb = capsule(hw, base, tip, 34)
    fingers = np.zeros(hw, np.uint8)
    for i, y in enumerate([520, 640, 760]):  # fingers wrapping the left edge
        fingers |= capsule(hw, (pad - 140, pad + y + 40), (pad + 22, pad + y - 6 * i), 26)
    palm = capsule(hw, (pad + BW + 60, pad + BH + 220), (pad + BW - 40, pad + BH - 20), 95)
    m = np.maximum(np.maximum(thumb, fingers), palm).astype(np.float32) / 255
    m = cv2.GaussianBlur(m, (0, 0), 1.6)
    yy, xx = np.mgrid[0:hw[0], 0:hw[1]].astype(np.float32)
    light = 0.78 + 0.22 * np.clip(1 - (xx + yy) / (hw[0] + hw[1]), 0, 1)
    shade = cv2.GaussianBlur(m, (0, 0), 14)  # rounder look: darker at edges
    skin = np.zeros((*hw, 3), np.float32)
    skin[..., 0], skin[..., 1], skin[..., 2] = 120, 150, 205  # BGR warm skin
    skin *= (light * (0.7 + 0.3 * shade))[..., None]
    rgba = np.dstack([skin, m])
    return rgba, pad


def pose(t):
    """Phone pose: hand-held drift + slow rotations (degrees) and translation."""
    rx = 9 * np.sin(2 * np.pi * t / 4.7) + 4
    ry = -12 * np.sin(2 * np.pi * t / 3.9 + 0.6)
    rz = 7 * np.sin(2 * np.pi * t / 5.3 + 1.1) - 3
    cx = W / 2 + 70 * np.sin(2 * np.pi * t / 4.1) + 14 * np.sin(2 * np.pi * t * 1.3)
    cy = H * 0.56 + 50 * np.sin(2 * np.pi * t / 3.3 + 0.4) + 8 * np.sin(2 * np.pi * t * 1.7)
    z = 2300 - 260 * (t / 5.0)  # slow push-in
    return rx, ry, rz, cx, cy, z


def project(pts, t):
    rx, ry, rz, cx, cy, z = pose(t)
    a, b, c = np.radians([rx, ry, rz])
    Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    R = Rz @ Ry @ Rx
    p3 = np.c_[pts[:, 0] - BW / 2, pts[:, 1] - BH / 2, np.zeros(len(pts))] @ R.T
    p3[:, 2] += z
    return np.float32(np.c_[cx + F * p3[:, 0] / p3[:, 2], cy + F * p3[:, 1] / p3[:, 2]])


def composite(dst, rgba, M):
    warped = cv2.warpPerspective(rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = warped[..., 3:4]
    return dst * (1 - a) + warped[..., :3] * a


def main():
    bg_clip, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(bg_clip)
    ok, bg = cap.read()
    assert ok, "cannot read background clip"
    bg = cv2.resize(bg, (int(bg.shape[1] * 1.25), int(bg.shape[0] * 1.25))).astype(np.float32)
    bg = cv2.GaussianBlur(bg, (0, 0), 16) * 0.82  # out-of-focus office plate
    phone = phone_canvas()
    rng = np.random.default_rng(7)
    gt = []
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vign = 1 - 0.45 * np.clip(((xx - W / 2) ** 2 / (W * 0.75) ** 2 + (yy - H / 2) ** 2 / (H * 0.75) ** 2), 0, 1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                           "-pix_fmt", "yuv420p", str(out / "synthetic_raw.mp4")], stdin=subprocess.PIPE)
    for i in range(N):
        acc = np.zeros((H, W, 3), np.float32)
        for s in range(SUB):
            t = (i + (s + 0.5) / SUB - 0.5) / FPS  # shutter centred on the frame time
            ox = int(40 + 30 * np.sin(2 * np.pi * t / 6))  # background pans (camera move)
            oy = int(30 + 10 * t)
            frame = bg[oy:oy + H, ox:ox + W].copy()
            Mp = cv2.getPerspectiveTransform(BODY, project(BODY, t))
            frame = composite(frame, phone, Mp)
            hand, pad = hand_layer(t)
            T = np.float64([[1, 0, -pad], [0, 1, -pad], [0, 0, 1]])
            frame = composite(frame, hand, Mp @ T)
            acc += frame
        img = acc / SUB
        img = cv2.GaussianBlur(img, (0, 0), 0.9)  # lens softness
        img = img * vign[..., None]
        img += rng.normal(0, 5.5, (H, W, 1)).astype(np.float32)  # luma grain
        ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
        gt.append(project(SCREEN, i / FPS).round(2).tolist())
    ff.stdin.close()
    ff.wait()
    (out / "gt_corners.json").write_text(json.dumps({"fps": FPS, "size": [W, H], "order": "tl,tr,br,bl",
                                                     "frames": gt}))
    print("ok", out / "synthetic_raw.mp4")


if __name__ == "__main__":
    main()
