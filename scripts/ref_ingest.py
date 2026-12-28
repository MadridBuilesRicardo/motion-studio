#!/usr/bin/env python3
"""Ingiere una referencia de video (URL de X/YouTube/etc. o archivo local) en la biblioteca.

Crea <library>/<slug>/ con:
  source.mp4, meta.json, audio.wav
  frames/     1 frame cada --every s (por defecto 0.5)
  cuts/       1 frame en cada cambio de escena (scdet) + cuts.json con tiempos
  strips/     tira de 8 frames alrededor de cada corte (para leer la transición)
  contact.jpg hoja de contacto (1 frame por segundo)
  beats.json  grilla de beats / downbeats / hits (scripts/beats.py)
  CARD.md     plantilla de ficha para completar tras mirar los frames

Uso: ref_ingest.py <url|ruta> [--library DIR] [--slug NOMBRE] [--every 0.5] [--threshold 10]
"""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
def _default_lib():
    # MOTION_LIB > the author's full library (with videos) > the light library shipped with the skill
    env = os.environ.get("MOTION_LIB")
    if env:
        return Path(env).expanduser()
    full = Path.home() / "Desktop/projects/Cloudflare/video_references"
    return full if full.exists() else HERE.parent / "library"

DEFAULT_LIB = _default_lib()
WHISPER_VENV = Path.home() / ".config/motion-studio/whisper-venv"

def run(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)

def slugify(s):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:60] or "ref"

def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_type",
               "-of", "json", str(path)]).stdout
    d = json.loads(out); v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    num, den = (v.get("r_frame_rate", "30/1").split("/") + ["1"])[:2]
    return {"duration": float(d["format"]["duration"]), "width": v.get("width"), "height": v.get("height"),
            "fps": round(float(num) / float(den or 1), 3), "has_audio": any(s["codec_type"] == "audio" for s in d["streams"])}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source"); ap.add_argument("--library", default=str(DEFAULT_LIB))
    ap.add_argument("--slug"); ap.add_argument("--every", type=float, default=0.5)
    ap.add_argument("--threshold", type=float, default=5.0, help="scdet: más bajo = más cortes")
    ap.add_argument("--cookies", help="navegador para cookies de yt-dlp (chrome, safari, firefox)")
    a = ap.parse_args()
    lib = Path(a.library).expanduser(); lib.mkdir(parents=True, exist_ok=True)
    src = a.source; info = {"source": src}
    if re.match(r"https?://", src):
        ytd = ["yt-dlp", "--no-playlist"] + (["--cookies-from-browser", a.cookies] if a.cookies else [])
        r0 = subprocess.run(ytd + ["-J", src], text=True, capture_output=True)
        if r0.returncode != 0:
            err = (r0.stderr.strip().splitlines() or ["?"])[-1]
            sys.exit(f"No pude bajar el video: {err}\n"
                     "- Si es un ARTÍCULO de X (x.com/.../status/... de texto largo), los videos están en los posts citados: pasa el enlace de cada post.\n"
                     "- Si el post pide login: reintenta con --cookies chrome (usa la sesión del navegador) o descarga el MP4 y pásalo como archivo.")
        meta = json.loads(r0.stdout)
        slug = a.slug or slugify(f"{meta.get('uploader_id') or meta.get('uploader') or 'x'}-{meta.get('id','')}")
        out = lib / slug; out.mkdir(exist_ok=True)
        run(ytd + ["-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4]/bv*+ba/b", "--merge-output-format", "mp4",
             "--write-auto-subs", "--write-subs", "--sub-langs", "en.*,es.*,pt.*", "--sub-format", "vtt",
             "-o", str(out / "source.%(ext)s"), src])
        vtts = sorted(out.glob("source*.vtt"), key=lambda p: ("orig" in p.name, len(p.name)))
        if vtts:
            t = subprocess.run([sys.executable, str(HERE / "vtt_clean.py"), str(vtts[0])], text=True, capture_output=True)
            if t.returncode == 0: (out / "transcript.md").write_text(t.stdout)
        info.update({k: meta.get(k) for k in ("title", "uploader", "uploader_id", "upload_date", "description", "webpage_url", "like_count", "view_count")})
    else:
        p = Path(src).expanduser().resolve()
        slug = a.slug or slugify(p.stem); out = lib / slug; out.mkdir(exist_ok=True)
        if p != (out / "source.mp4"): shutil.copy2(p, out / ("source" + p.suffix.lower()))
    video = next(out.glob("source.*"))
    if video.suffix != ".mp4":
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-c:v", "libx264", "-crf", "18", "-c:a", "aac", str(out / "source.mp4")]); video = out / "source.mp4"
    info.update(probe(video))
    LONG = info["duration"] > 180
    if LONG and a.every == 0.5:
        a.every = 2.0   # tutorial/charla: menos frames; ubica los ejemplos con transcript.md y analízalos por tramo
    for d in ("frames", "cuts", "strips"):
        shutil.rmtree(out / d, ignore_errors=True); (out / d).mkdir()
    # frames cada N s
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf", f"fps=1/{a.every},scale=640:-2", "-q:v", "3", str(out / "frames/f_%04d.jpg")])
    # cortes de escena
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", f"scdet=threshold={a.threshold}:sc_pass=1", "-an", "-f", "null", "-"],
                       text=True, capture_output=True)
    raw_cuts = sorted({round(float(m), 3) for m in re.findall(r"lavfi\.scd\.time:\s*([\d.]+)", r.stderr)})
    cuts = []
    for c in raw_cuts:                      # agrupa cortes a < 0.25 s (una transición = un corte)
        if not cuts or c - cuts[-1] >= 0.25: cuts.append(c)
    json.dump({"cuts": cuts, "count": len(cuts), "avg_shot": round(info["duration"] / (len(cuts) + 1), 2)}, open(out / "cuts.json", "w"), indent=1)
    fps = info["fps"] or 30
    for i, t in enumerate(cuts[:60]):         # tope: 60 cortes (videos largos: analizar por tramos)
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t + 0.04:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=640:-2", str(out / f"cuts/c_{i:03d}_{t:06.2f}.jpg")])
        start = max(0, t - 4 / fps)
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.3f}", "-i", str(video), "-vf", "scale=240:-2,tile=8x1", "-frames:v", "1", str(out / f"strips/s_{i:03d}_{t:06.2f}.jpg")])
    cols = 6
    cfps = "1" if not LONG else "1/5"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf", f"fps={cfps},scale=320:-2,tile={cols}x{max(1, int((info['duration'] if not LONG else info['duration'] / 5) // cols) + 1)}", "-frames:v", "1", str(out / "contact.jpg")])
    if info["has_audio"]:
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "22050", str(out / "audio.wav")])
        b = subprocess.run([sys.executable, str(HERE / "beats.py"), str(out / "audio.wav"), "--max-bpm", "150"], text=True, capture_output=True)
        if b.returncode == 0: (out / "beats.json").write_text(b.stdout)
        # no subtitles from the platform (local files, X): transcribe locally
        if not (out / "transcript.md").exists():
            wpy = WHISPER_VENV / "bin/python"
            if wpy.exists():
                print("- transcribing voice with faster-whisper (may take a few minutes)...", flush=True)
                t = subprocess.run([str(wpy), str(HERE / "transcribe.py"), str(out / "audio.wav"), str(out / "transcript.md")], text=True, capture_output=True)
                if t.returncode != 0: print(f"- WARNING: transcription failed: {(t.stderr.strip().splitlines() or ['?'])[-1]}")
            else:
                print(f"- WARNING: no transcriber installed. Run once: bash {HERE / 'setup_whisper.sh'}")
    json.dump(info, open(out / "meta.json", "w"), indent=1, ensure_ascii=False)
    card = out / "CARD.md"
    if not card.exists():
        tpl = (HERE.parent / "references/reference-card.md").read_text()
        card.write_text(tpl.replace("{{slug}}", slug).replace("{{source}}", info.get("webpage_url") or src)
                        .replace("{{duration}}", f"{info['duration']:.1f}").replace("{{format}}", f"{info['width']}x{info['height']} @ {info['fps']}fps")
                        .replace("{{cuts}}", str(len(cuts))).replace("{{avg_shot}}", str(round(info['duration'] / (len(cuts) + 1), 2))))
    print(f"# Referencia ingerida: {slug}\n- carpeta: {out}\n- duración: {info['duration']:.1f}s · {info['width']}x{info['height']} · {info['fps']} fps · audio: {info['has_audio']}")
    print(f"- cortes: {len(cuts)} (plano medio {round(info['duration'] / (len(cuts) + 1), 2)}s) → {cuts[:40]}")
    print(f"- frames: {len(list((out/'frames').glob('*.jpg')))} en frames/ · strips: {len(cuts)} en strips/ · contact.jpg")
    if (out / "beats.json").exists():
        bj = json.load(open(out / "beats.json")); print(f"- música: ~{bj['bpm']} BPM, {len(bj['beats'])} beats")
    if LONG: print("- VIDEO LARGO: lee transcript.md, ubica los tramos con ejemplos y analízalos por tramo (ver SKILL.md · videos largos).")
    print("Siguiente: mirar contact.jpg, cuts/ y strips/, y completar CARD.md + TECHNIQUES.md")

if __name__ == "__main__":
    main()
