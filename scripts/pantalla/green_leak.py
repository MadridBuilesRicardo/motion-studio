"""Sync/coverage check of a rendered screen replacement on a GREEN-screen plate.
For every frame, counts pixels that are still screen-green (G - max(R,B) > thr) near the tracked quad.
If the UI is in sync with the plate and covers the screen, this stays ~0; a 1-frame lag or a bad corner
shows up as a sliver of green along the leading edge. Frame by frame (low memory).

Usage: python green_leak.py <render.mp4> <corners.json> [--thr 40] [--dilate 12] [--shift 0]
--shift k compares render frame n with corners of frame n+k (to show what a lag would look like).
"""
import argparse
import json

import cv2
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("render")
ap.add_argument("corners")
ap.add_argument("--thr", type=float, default=40)
ap.add_argument("--dilate", type=int, default=12)
a = ap.parse_args()
cj = json.load(open(a.corners))
cap = cv2.VideoCapture(a.render)
w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
sx, sy = w / cj["size"][0], h / cj["size"][1]
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * a.dilate + 1,) * 2)
counts, i = [], 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    q = np.float32(cj["frames"][min(i, len(cj["frames"]) - 1)]) * [sx, sy]
    m = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(m, q.round().astype(np.int32), 255)
    m = cv2.dilate(m, k) > 0
    b, g, r = [c.astype(np.int16) for c in cv2.split(f)]
    counts.append(int(((g - np.maximum(r, b)) > a.thr)[m].sum()))
    i += 1
c = np.array(counts)
print(f"frames={i} green px near screen: median={np.median(c):.0f} p95={np.percentile(c, 95):.0f} "
      f"max={c.max()} (frame {c.argmax()})")
