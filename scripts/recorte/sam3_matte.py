#!/usr/bin/env python3
"""Object-aware matte with fal SAM 3 video (fal-ai/sam-3/video). Paid: USD 0.005 per 16 input frames.

  sam3_matte.py <segment.mp4> <out_dir> [--prompt "person, phone"] [--box x0,y0,x1,y1[,obj]]...
                [--point x,y,label[,obj]]... [--apply-mask] [--threshold 0.5] [--budget <proj_dir>] [--dry-run]

- The key is read from a file (FAL_KEY_FILE or ~/.config/motion-studio/fal.key),
  never from the command line or the environment of the shell.
- Before calling, it checks the budget with fal_budget.py (<proj_dir>/docs/budget.json, started with
  `fal_budget.py start <proj_dir> --cap 0.5`) against the list price for the clip's frame count.
- Saves <out_dir>/request.json (payload without the video), response.json and sam3_out.<mp4|webm>.
Boxes and points apply to frame 0 (the schema has no frame index).
Measured 27-dic-2026: data: URIs are rejected (422 'Failed to download') AND billed one unit (USD 0.005),
so the video always goes through fal's CDN upload first. Output with apply_mask false = black/white mask, same size/fps.
"""
import argparse, json, math, os, pathlib, subprocess, sys, time, urllib.error, urllib.request

ENDPOINT = "fal-ai/sam-3/video"
PRICE_PER_16 = 0.005
KEYF = os.environ.get("FAL_KEY_FILE") or os.path.expanduser("~/.config/motion-studio/fal.key")
BUDGET = os.path.expanduser("~/.claude/skills/motion-studio/scripts/cine/fal_budget.py")


def frame_count(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout
    return int(out.strip())


def http(url, key, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={"Authorization": "Key " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} on {url.split('?')[0]}: {e.read().decode(errors='ignore')[:2000]}")


def upload(path, key):
    """Upload a local file to fal's CDN (free) and return its public URL. fal rejects data: URIs for video."""
    init = http("https://rest.alpha.fal.ai/storage/upload/initiate?storage_type=fal-cdn-v3", key,
                {"content_type": "video/mp4", "file_name": pathlib.Path(path).name})
    req = urllib.request.Request(init["upload_url"], data=pathlib.Path(path).read_bytes(), method="PUT",
                                 headers={"Content-Type": "video/mp4"})
    urllib.request.urlopen(req, timeout=300).read()
    return init["file_url"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--prompt", default="")
    ap.add_argument("--box", action="append", default=[])
    ap.add_argument("--point", action="append", default=[])
    ap.add_argument("--apply-mask", action="store_true")
    ap.add_argument("--webm", action="store_true", help="ask for VP9 .webm output instead of H.264 .mp4")
    ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--budget")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    n = frame_count(a.video)
    cost = math.ceil(n / 16) * PRICE_PER_16
    payload = {"prompt": a.prompt, "apply_mask": a.apply_mask, "detection_threshold": a.threshold,
               "video_output_type": "VP9 (.webm)" if a.webm else "X264 (.mp4)"}
    if a.box:
        payload["box_prompts"] = []
        for b in a.box:
            v = [int(x) for x in b.split(",")]
            d = dict(zip(["x_min", "y_min", "x_max", "y_max"], v[:4]))
            if len(v) > 4: d["object_id"] = v[4]
            payload["box_prompts"].append(d)
    if a.point:
        payload["point_prompts"] = []
        for p in a.point:
            v = [int(x) for x in p.split(",")]
            d = {"x": v[0], "y": v[1], "label": v[2]}
            if len(v) > 3: d["object_id"] = v[3]
            payload["point_prompts"].append(d)
    (out / "request.json").write_text(json.dumps({"endpoint": ENDPOINT, "frames": n, "list_cost_usd": cost, **payload}, indent=1))
    print(f"{n} frames -> list price USD {cost:.3f}; payload {json.dumps(payload)}")
    if a.dry_run:
        return
    if a.budget and subprocess.run([sys.executable, BUDGET, "check", a.budget, f"{cost}"]).returncode != 0:
        sys.exit("budget cap would be exceeded: not calling")

    key = open(KEYF).read().strip()
    payload["video_url"] = upload(a.video, key)
    print("uploaded", payload["video_url"])
    t0 = time.time()
    q = http(f"https://queue.fal.run/{ENDPOINT}", key, payload)
    print("request", q.get("request_id"))
    (out / "queue.json").write_text(json.dumps(q, indent=1))
    while True:
        s = http(q["status_url"], key)
        if s["status"] == "COMPLETED":
            break
        time.sleep(3)
    res = http(q["response_url"], key)
    (out / "response.json").write_text(json.dumps(res, indent=1))
    url = res["video"]["url"]
    dst = out / ("sam3_out" + pathlib.Path(url).suffix)
    urllib.request.urlretrieve(url, dst)
    print(f"done in {time.time() - t0:.1f}s -> {dst}")
    if a.budget:
        subprocess.run([sys.executable, BUDGET, "status", a.budget])


if __name__ == "__main__":
    main()
