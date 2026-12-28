"""Side-by-side crops of debug overlays (start / middle / end) for quick visual checks.

Usage: python triptych.py <out.png> <x0,y0,x1,y1 crop> <img1> <img2> <img3> [--scale 1.0]
"""
import sys

import cv2

out, box, *imgs = sys.argv[1:]
x0, y0, x1, y1 = map(int, box.split(","))
tiles = [cv2.imread(p)[y0:y1, x0:x1] for p in imgs]
cv2.imwrite(out, cv2.hconcat(tiles))
print(out)
