"""Embed a corners.json as a JS file the composition can load synchronously (no fetch at render time).

Usage: python corners_to_js.py <corners.json> <out.js> [--var SCREEN_TRACK]
Writes: window.SCREEN_TRACK = {fps, size:[w,h], order:"tl,tr,br,bl", frames:[[[x,y]x4], ...]}
"""
import argparse
import json

ap = argparse.ArgumentParser()
ap.add_argument("corners")
ap.add_argument("out")
ap.add_argument("--var", default="SCREEN_TRACK")
a = ap.parse_args()
d = json.load(open(a.corners))
d = {"fps": d["fps"], "size": d["size"], "order": d["order"], "method": d.get("method", ""), "frames": d["frames"]}
open(a.out, "w").write(f"window.{a.var} = {json.dumps(d, separators=(',', ':'))};\n")
print(a.out, len(d["frames"]), "frames")
