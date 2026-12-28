"""Help pick the 4 screen corners on frame 0 by eye: writes zoomed crops with a labelled
pixel grid around rough guesses, so a human (or Claude reading the image) can read exact coordinates.

Usage: python pick_grid.py <clip.mp4> <out_dir> x1,y1 x2,y2 x3,y3 x4,y4 [--frame 0] [--zoom 4] [--half 40]
"""
import argparse
from pathlib import Path

import cv2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("out")
    ap.add_argument("guesses", nargs=4)
    ap.add_argument("--frame", type=int, default=0)
    ap.add_argument("--zoom", type=int, default=4)
    ap.add_argument("--half", type=int, default=40)
    a = ap.parse_args()
    cap = cv2.VideoCapture(a.clip)
    cap.set(cv2.CAP_PROP_POS_FRAMES, a.frame)
    ok, img = cap.read()
    assert ok
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out / f"frame{a.frame}.png"), img)
    tiles = []
    for k, g in enumerate(a.guesses):
        x, y = map(int, g.split(","))
        x0, y0 = max(0, x - a.half), max(0, y - a.half)
        crop = img[y0:y0 + 2 * a.half, x0:x0 + 2 * a.half]
        crop = cv2.resize(crop, None, fx=a.zoom, fy=a.zoom, interpolation=cv2.INTER_NEAREST)
        for v in range(0, 2 * a.half + 1, 10):  # grid every 10 px, label in absolute coords
            p = v * a.zoom
            cv2.line(crop, (p, 0), (p, crop.shape[0]), (255, 0, 255), 1)
            cv2.line(crop, (0, p), (crop.shape[1], p), (255, 0, 255), 1)
            cv2.putText(crop, str(x0 + v), (p + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1)
            cv2.putText(crop, str(y0 + v), (2, p - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1)
        cv2.putText(crop, f"C{k}", (crop.shape[1] - 40, crop.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 255), 2)
        tiles.append(crop)
    cv2.imwrite(str(out / "corners_zoom.png"), cv2.hconcat(tiles))
    print(out / "corners_zoom.png")


if __name__ == "__main__":
    main()
