"""Parity by region for compositions with full-frame <video> layers (frame_gates parity gives false
failures there: the snapshot scales/decodes video differently from the render).
SSIM of snapshot vs MP4 frame N and N+-1: (a) whole frame at 1/4 size, (b) inside the screen quad,
(c) outside the phone. Pass = +0 best in every row and 1/4-size SSIM >= 0.989.

Usage: python parity_regions.py <gates/par dir> <corners.json> <fps> t1,t2,...
"""
import json
import sys

import cv2
import numpy as np


def ssim(a, b, m=None):
    a, b = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float64) for x in (a, b)]
    C1, C2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    mu = lambda x: cv2.GaussianBlur(x, (11, 11), 1.5)
    ma, mb = mu(a), mu(b)
    sa, sb, sab = mu(a * a) - ma ** 2, mu(b * b) - mb ** 2, mu(a * b) - ma * mb
    s = ((2 * ma * mb + C1) * (2 * sab + C2)) / ((ma ** 2 + mb ** 2 + C1) * (sa + sb + C2))
    return float(s[m].mean() if m is not None else s.mean())


d, cj, fps, ts = sys.argv[1], json.load(open(sys.argv[2])), float(sys.argv[3]), sys.argv[4].split(",")
ok_all = True
for k, t in enumerate(ts):
    n = round(float(t) * fps)
    comp = cv2.imread(f"{d}/comp/frame-{k:02d}-at-{t}s.png")
    h, w = comp.shape[:2]
    q = np.float32(cj["frames"][n]) * [w / cj["size"][0], h / cj["size"][1]]
    inside = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(inside, q.round().astype(np.int32), 255)
    c = q.mean(0)
    phone = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(phone, ((q - c) * 1.25 + c).round().astype(np.int32), 255)
    rows = {}
    for off in (-1, 0, 1):
        p = f"{d}/mp4/f{n + off:05d}.png"
        mp = cv2.imread(p)
        if mp is None:
            continue
        small = lambda x: cv2.resize(x, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
        rows[off] = (ssim(small(comp), small(mp)), ssim(comp, mp, inside > 0), ssim(comp, mp, phone == 0))
    best = all(max(rows, key=lambda o: rows[o][i]) == 0 for i in range(3))
    ok = best and rows[0][0] >= 0.989
    ok_all &= ok
    print(f"{'OK' if ok else 'FAIL'} t={t}s frame {n}: " + " | ".join(
        f"{o:+d}: 1/4={v[0]:.4f} screen={v[1]:.4f} outside={v[2]:.4f}" for o, v in sorted(rows.items())))
print("PASS" if ok_all else "FAIL")
