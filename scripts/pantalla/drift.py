"""Corner error of a tracked corners.json against a reference (ground truth or hand-checked frames).

Usage: python drift.py <tracked.json> <reference.json>
Reference may contain every frame ("frames": [...]) or a sparse dict ("checked": {"frame": [[x,y]*4]}).
"""
import json
import sys

import numpy as np

tr = json.load(open(sys.argv[1]))["frames"]
ref = json.load(open(sys.argv[2]))
pairs = ({int(k): v for k, v in ref["checked"].items()} if "checked" in ref else dict(enumerate(ref["frames"])))
idx = sorted(k for k in pairs if k < len(tr))
err = np.array([np.linalg.norm(np.array(tr[k]) - np.array(pairs[k]), axis=1) for k in idx])  # frames x 4
print(f"frames compared: {len(idx)}")
print(f"corner error px  mean={err.mean():.2f}  p95={np.percentile(err, 95):.2f}  max={err.max():.2f}")
for name, col in zip(["tl", "tr", "br", "bl"], err.T):
    print(f"  {name}: mean={col.mean():.2f} max={col.max():.2f}")
for part, sl in [("start", slice(0, max(1, len(idx) // 10))), ("middle", slice(len(idx) // 2 - 3, len(idx) // 2 + 3)),
                 ("end", slice(-max(1, len(idx) // 10), None))]:
    print(f"  {part}: mean={err[sl].mean():.2f} max={err[sl].max():.2f}")
