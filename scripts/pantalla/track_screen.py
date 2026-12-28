"""Track the 4 corners of a phone/tablet/laptop screen through a clip (OpenCV only).

Method (planar tracker, no accumulated drift):
  1. Corners picked by eye on frame 0 (+-20 px is fine) are snapped to the real screen edges
     (line fit on the edge gradient, sub-pixel) -> virtual corners of the rounded screen.
  2. Features in a ring around the screen edge (bezel, corners, island, fingers) are tracked with
     pyramidal Lucas-Kanade ANCHORED to frame 0 (initial guess = previous homography), with a
     forward-backward check, then a RANSAC homography frame0 -> frame t. Anchoring to frame 0
     avoids the drift of chaining t-1 -> t.
  3. Optional per-frame edge snap (--refine): each of the 4 edges is re-fitted on the image
     gradient near its predicted position; edges hidden by a hand fall back to the prediction.

Usage:
  python track_screen.py <clip.mp4> <out_corners.json> --init x,y x,y x,y x,y
         [--signal green|gray] [--refine] [--debug <dir>]
Corner order: top-left, top-right, bottom-right, bottom-left (as seen in the screen's own frame).
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np


def signal_image(bgr, kind):
    f = bgr.astype(np.float32)
    if kind == "green":  # chroma: how much greener than the other channels
        return cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.0)
    return cv2.GaussianBlur(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.0)


def line_intersection(l1, l2):
    (vx1, vy1, x1, y1), (vx2, vy2, x2, y2) = l1, l2
    A = np.array([[vx1, -vx2], [vy1, -vy2]])
    b = np.array([x2 - x1, y2 - y1])
    s = np.linalg.solve(A, b)[0]
    return np.array([x1 + s * vx1, y1 + s * vy1])


POLARITY = "bright"  # bright: screen brighter than its border; dark: darker; any: either


def snap_edges(sig, quad, search=10, span=(0.18, 0.82), samples=48, min_pts=10, max_shift=None):
    """Re-fit each quad edge on the strongest inside->outside step of `sig` near it.
    Returns (new_quad, ok_flags). Edges without enough support keep their predicted line."""
    c = quad.mean(axis=0)
    lines, oks = [], []
    for i in range(4):
        p, q = quad[i], quad[(i + 1) % 4]
        d = (q - p) / np.linalg.norm(q - p)
        n = np.array([-d[1], d[0]])
        if np.dot(c - (p + q) / 2, n) > 0:
            n = -n  # normal points outwards
        ts = np.linspace(span[0], span[1], samples)
        offs = np.arange(-search, search + 1, 0.5)
        base = p[None] + (q - p)[None] * ts[:, None]
        pts = base[:, None, :] + offs[None, :, None] * n[None, None, :]
        prof = cv2.remap(sig, pts[..., 0].astype(np.float32), pts[..., 1].astype(np.float32), cv2.INTER_LINEAR)
        grad = -(np.gradient(prof, axis=1))  # inside (screen) brighter than outside -> positive
        if POLARITY == "dark":
            grad = -grad
        elif POLARITY == "any":
            grad = np.abs(grad)
        k = grad.argmax(axis=1)
        strength = grad[np.arange(samples), k]
        good = (strength > 0.35 * np.median(strength[strength > 0]) if (strength > 0).any() else strength > 0)
        good &= (k > 0) & (k < len(offs) - 1)
        if max_shift is not None:
            good &= np.abs(offs[k]) <= max_shift
        # sub-pixel peak (parabola)
        kk = np.clip(k, 1, len(offs) - 2)
        g0, g1, g2 = grad[np.arange(samples), kk - 1], grad[np.arange(samples), kk], grad[np.arange(samples), kk + 1]
        den = g0 - 2 * g1 + g2
        safe = np.where(np.abs(den) > 1e-6, den, 1.0)
        sub = np.where(np.abs(den) > 1e-6, 0.5 * (g0 - g2) / safe, 0) * 0.5
        edge_pts = base + (offs[kk] + sub)[:, None] * n[None]
        if good.sum() >= min_pts:
            # robust: drop points far from the median offset (hand crossing the edge)
            o = (offs[kk] + sub)[good]
            keep = np.abs(o - np.median(o)) < 2.5
            ep = edge_pts[good][keep]
            if len(ep) >= min_pts:
                lines.append(cv2.fitLine(ep.astype(np.float32), cv2.DIST_HUBER, 0, 0.01, 0.01).ravel())
                oks.append(True)
                continue
        lines.append(np.array([d[0], d[1], p[0], p[1]]))
        oks.append(False)
    new = np.array([line_intersection(lines[(i - 1) % 4], lines[i]) for i in range(4)])
    return new.astype(np.float32), oks


def ring_mask(shape, quad, inner=0.86, outer=1.14):
    c = quad.mean(axis=0)
    m = np.zeros(shape, np.uint8)
    cv2.fillConvexPoly(m, ((quad - c) * outer + c).astype(np.int32), 255)
    cv2.fillConvexPoly(m, ((quad - c) * inner + c).astype(np.int32), 0)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("out")
    ap.add_argument("--init", nargs=4, required=True)
    ap.add_argument("--signal", default="gray", choices=["gray", "green"])
    ap.add_argument("--refine", action="store_true")
    ap.add_argument("--mode", default="klt", choices=["klt", "edges"],
                    help="klt: feature homography (textured screens/bezels); edges: per-frame edge fit "
                         "with constant-velocity prediction (uniform screens: green, black, white)")
    ap.add_argument("--search", type=float, default=14)
    ap.add_argument("--features", default="ring", choices=["ring", "filled"],
                    help="where to look for KLT features: ring around the edge, or the whole (expanded) quad")
    ap.add_argument("--outer", type=float, default=1.05)
    ap.add_argument("--polarity", default="bright", choices=["bright", "dark", "any"])
    ap.add_argument("--no-snap-init", action="store_true")
    ap.add_argument("--debug")
    a = ap.parse_args()

    global POLARITY
    POLARITY = a.polarity
    cap = cv2.VideoCapture(a.clip)
    fps = cap.get(cv2.CAP_PROP_FPS)
    nframes = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    ok, first = cap.read()  # frame by frame: never the whole clip in memory

    def frames_iter():
        yield first
        while True:
            ok, f = cap.read()
            if not ok:
                return
            yield f
    h, w = first.shape[:2]
    quad0 = np.float32([list(map(float, s.split(","))) for s in a.init])
    if not a.no_snap_init:
        quad0, oks = snap_edges(signal_image(first, a.signal), quad0, search=24)
        quad0, oks = snap_edges(signal_image(first, a.signal), quad0, search=6)  # second pass, tighter
        print("init snap edges ok:", oks, quad0.round(2).tolist())

    g0 = cv2.cvtColor(first, cv2.COLOR_BGR2GRAY)
    fmask = ring_mask(g0.shape, quad0) if a.features == "ring" else ring_mask(g0.shape, quad0, inner=0, outer=a.outer)
    ref = cv2.goodFeaturesToTrack(g0, 600, 0.005, 4, mask=fmask, blockSize=7)
    ref = ref.reshape(-1, 2).astype(np.float32)
    lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 0.01))
    Hc = np.eye(3)
    out, stats = [], []
    dbg = Path(a.debug) if a.debug else None
    if dbg:
        dbg.mkdir(parents=True, exist_ok=True)
    prev_g = g0
    hist = [quad0, quad0]
    for i, f in enumerate(frames_iter()):
        if a.mode == "edges":
            pred = hist[-1] + (hist[-1] - hist[-2]) if i > 1 else hist[-1]
            quad, oks = snap_edges(signal_image(f, a.signal), pred, search=a.search) if i > 0 else (quad0, [True] * 4)
            stats.append(sum(oks))
            hist.append(quad)
            out.append(quad.round(3).tolist())
            if dbg and i in (0, nframes // 2, nframes - 1):
                vis = f.copy()
                cv2.polylines(vis, [quad.astype(np.int32)], True, (0, 0, 255), 1, cv2.LINE_AA)
                cv2.imwrite(str(dbg / f"overlay_{i:04d}.png"), vis)
            continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        if i > 0:
            # (a) short step t-1 -> t gives the prediction
            prev_pts = cv2.perspectiveTransform(ref[None], Hc)[0]
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev_g, g, prev_pts, None, **lk)
            m = st.ravel() == 1
            Hstep, _ = cv2.findHomography(prev_pts[m], nxt[m], cv2.RANSAC, 2.0)
            Hpred = Hstep @ Hc if Hstep is not None else Hc
            # (b) anchored: frame0 -> t, initialised with the prediction, forward-backward checked
            guess = cv2.perspectiveTransform(ref[None], Hpred)[0]
            fwd, st1, _ = cv2.calcOpticalFlowPyrLK(g0, g, ref, guess.copy(), flags=cv2.OPTFLOW_USE_INITIAL_FLOW, **lk)
            back, st2, _ = cv2.calcOpticalFlowPyrLK(g, g0, fwd, ref.copy(), flags=cv2.OPTFLOW_USE_INITIAL_FLOW, **lk)
            fb = np.linalg.norm(back - ref, axis=1)
            m = (st1.ravel() == 1) & (st2.ravel() == 1) & (fb < 1.0)
            Ha, inl = (cv2.findHomography(ref[m], fwd[m], cv2.RANSAC, 1.5) if m.sum() >= 8 else (None, None))
            if Ha is not None and inl.sum() >= 12:
                Hc = Ha
                stats.append(int(inl.sum()))
            else:
                Hc = Hpred
                stats.append(0)
        quad = cv2.perspectiveTransform(quad0[None], Hc)[0]
        if a.refine:
            snapped, oks = snap_edges(signal_image(f, a.signal), quad, search=6, max_shift=4)
            if sum(oks) >= 3 and np.abs(snapped - quad).max() < 5:
                quad = snapped
        out.append(quad.round(3).tolist())
        if dbg and i in (0, nframes // 2, nframes - 1):
            vis = f.copy()
            cv2.polylines(vis, [quad.astype(np.int32)], True, (0, 0, 255), 1, cv2.LINE_AA)
            for p in quad:
                cv2.circle(vis, tuple(p.astype(int)), 4, (0, 255, 255), 1, cv2.LINE_AA)
            cv2.imwrite(str(dbg / f"overlay_{i:04d}.png"), vis)
        prev_g = g
    Path(a.out).write_text(json.dumps({"fps": fps, "size": [w, h], "order": "tl,tr,br,bl",
                                       "method": a.mode + ("+edge-snap" if a.refine else ""), "signal": a.signal,
                                       "frames": out}))
    print(f"frames={len(out)} fps={fps} support min/median={min(stats)}/{int(np.median(stats))}")


if __name__ == "__main__":
    main()
