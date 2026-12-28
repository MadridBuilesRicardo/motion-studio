#!/usr/bin/env python3
"""Gates cuantitativos por frame para proyectos HyperFrames (idea: spec de editor de Nate Parrott).

  determinism  Mismo t => mismos píxeles. Escanea fuentes no deterministas y captura los mismos
               instantes en orden directo, en orden inverso (otro camino de seek) y otra vez directo.
  parity       El MP4 final coincide con la composición: compara el frame N del MP4 con el snapshot
               en t = N/fps (SSIM) y con sus vecinos N±1 para detectar corrimientos de un frame.

Uso:
  frame_gates.py determinism <proyecto> [--at 1,4.5,9] [--out dir]
  frame_gates.py parity <proyecto> <video.mp4> [--at 1,4.5,9] [--out dir] [--min-ssim 0.97]
Sin --at toma 6 instantes repartidos; pasa los tiempos de transición del shotlist para cubrir costuras.
Requiere Node 22 (nvm use 22) y ffmpeg/ffprobe. Sale con código 1 si algún gate falla.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path

SCAN_RULES = [  # (patrón, motivo): cada uno rompe "todo es función de t"
    (r"\bDate\.now\s*\(|new Date\s*\(\s*\)|performance\.now\s*\(", "reloj real: depende de cuándo se renderiza"),
    (r"\bMath\.random\s*\(", "azar sin semilla: usa Motion.rng(seed)"),
    (r"\brequestAnimationFrame\s*\(|\bset(Interval|Timeout)\s*\(", "estado acumulado en tiempo real: deriva todo de la timeline"),
    (r"@keyframes\b|(?<![\w-])animation\s*:", "animación CSS: el seek de la timeline no la controla"),
    (r"(?<![\w-])transition\s*:\s*(?!none)[a-z]", "transición CSS: se interpola en tiempo real, no por seek"),
]
SKIP_DIRS = {"node_modules", "renders", "snapshots", "review", ".git", "out", "dist"}
SAME_PSNR = 60.0  # dB; inf = idéntico píxel a píxel


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def project_meta(proj):
    html = (proj / "index.html").read_text(errors="ignore")
    dur = re.search(r'data-duration="([\d.]+)"', html)
    fps = re.search(r'data-fps="(\d+)"', html)
    return float(dur.group(1)) if dur else None, int(fps.group(1)) if fps else None


def scan_sources(proj):
    hits = []
    for p in proj.rglob("*"):
        if p.suffix not in {".html", ".js", ".mjs", ".css"} or SKIP_DIRS & set(p.parts):
            continue
        if p.name == "motion.js" or ".min." in p.name:
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            if len(line) > 2000:  # bundles minificados
                continue
            for pat, why in SCAN_RULES:
                if re.search(pat, line):
                    hits.append(f"{p.relative_to(proj)}:{i}  {why}  ·  {line.strip()[:90]}")
    return hits


def snapshot(proj, times, out):
    out.mkdir(parents=True, exist_ok=True)
    r = sh(["npx", "--yes", os.environ.get("HF_PKG", "hyperframes@0.10.79"), "snapshot", str(proj), "--at", ",".join(f"{t:g}" for t in times),
            "--no-end", "--no-browser-gpu", "--describe", "false", "-o", str(out)])
    if r.returncode != 0:
        sys.exit(f"snapshot falló:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    return {round(float(re.search(r"-at-([\d.]+)s\.png$", f.name).group(1)), 3): f
            for f in out.glob("frame-*-at-*s.png")}


def compare(a, b):
    """(ssim, psnr) entre dos imágenes; b se escala al tamaño de a. psnr = inf si son idénticas."""
    r = sh(["ffmpeg", "-hide_banner", "-i", str(a), "-i", str(b), "-lavfi",
            "[1:v][0:v]scale2ref[b][a];[a]split[a1][a2];[b]split[b1][b2];[a1][b1]ssim;[a2][b2]psnr",
            "-f", "null", "-"])
    s = re.search(r"SSIM .*All:([\d.]+)", r.stderr)
    p = re.search(r"PSNR .*average:(inf|[\d.]+)", r.stderr)
    psnr = float("inf") if p and p.group(1) == "inf" else float(p.group(1)) if p else 0.0
    return (float(s.group(1)) if s else 0.0), psnr


def pick_times(dur, n=6):
    return [round(dur * (i + 0.5) / n, 3) for i in range(n)]


def cmd_determinism(a):
    proj = Path(a.project).resolve()
    dur, _ = project_meta(proj)
    times = [float(x) for x in a.at.split(",")] if a.at else pick_times(dur or 10)
    out = Path(a.out or tempfile.mkdtemp(prefix="det_"))
    ok = True
    print("── 1 · escaneo de fuentes no deterministas")
    hits = scan_sources(proj)
    for h in hits:
        print("  ✗", h)
    if hits:
        ok = False
        print("  (falsa alarma, p. ej. código fuera del render: justifícala en VERIFY.md)")
    else:
        print("  ✓ sin Date.now / Math.random / rAF / timers / animaciones CSS")
    print(f"── 2 · mismo t por tres caminos de seek ({', '.join(f'{t:g}' for t in times)} s)")
    fwd = snapshot(proj, times, out / "forward")
    rev = snapshot(proj, list(reversed(times)), out / "reverse")
    again = snapshot(proj, times, out / "forward2")
    for t in times:
        k = round(t, 3)
        for label, other in (("orden inverso", rev), ("2ª corrida", again)):
            ssim, psnr = compare(fwd[k], other[k])
            same = psnr >= SAME_PSNR
            ok &= same
            print(f"  {'✓' if same else '✗'} t={t:g}s vs {label}: PSNR {psnr:.1f} dB · SSIM {ssim:.5f}"
                  + ("" if same else "  ← depende del camino: estado acumulado, fromTo sin immediateRender:false"
                                     " o dos tweens peleando la misma propiedad"))
    print(f"\n{'PASA' if ok else 'FALLA'} · determinismo · frames en {out}")
    return ok


def cmd_parity(a):
    proj, vid = Path(a.project).resolve(), Path(a.video).resolve()
    dur, fps = project_meta(proj)
    rate = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
               "-of", "csv=p=0", str(vid)]).stdout.strip()
    vfps = float(Fraction(rate)) if rate else 30.0
    fps = fps or vfps
    if abs(vfps - fps) > 0.01:
        print(f"  ⚠ el MP4 va a {vfps:g} fps y la composición declara {fps}: revisa el render")
    raw = [float(x) for x in a.at.split(",")] if a.at else pick_times(dur or 10)
    times = [round(round(t * vfps) / vfps, 4) for t in raw]  # alinear a frames exactos
    out = Path(a.out or tempfile.mkdtemp(prefix="parity_"))
    shots = snapshot(proj, times, out / "comp")
    (out / "mp4").mkdir(parents=True, exist_ok=True)
    ok = True
    print(f"── paridad composición ↔ {vid.name} (SSIM mínimo {a.min_ssim}, vecinos ±1 frame)")
    for t in times:
        n = round(t * vfps)
        scores = {}
        for d in (-1, 0, 1):
            f = out / "mp4" / f"f{n + d:05d}.png"
            if n + d >= 0 and not f.exists():
                sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), "-vf", f"select=eq(n\\,{n + d})",
                    "-fps_mode", "passthrough", "-frames:v", "1", str(f)])
            if f.exists():
                scores[d] = compare(shots[round(t, 3)], f)[0]
        best = max(scores, key=scores.get)
        good = scores.get(0, 0) >= a.min_ssim and best == 0
        ok &= good
        note = "" if good else (
            f"  ← el MP4 se parece más al frame {best:+d}: corrimiento de timing" if best != 0 else
            "  ← el MP4 no coincide con la composición: render viejo, fuente/asset sin cargar o video desincronizado")
        print(f"  {'✓' if good else '✗'} t={t:g}s (frame {n}): SSIM "
              + " · ".join(f"{d:+d}:{s:.4f}" for d, s in sorted(scores.items())) + note)
    print(f"\n{'PASA' if ok else 'FALLA'} · paridad · frames en {out}")
    return ok


def main():
    if not shutil.which("ffmpeg"):
        sys.exit("falta ffmpeg (Mac: brew install ffmpeg · Windows: winget install Gyan.FFmpeg)")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("determinism"); d.add_argument("project"); d.add_argument("--at"); d.add_argument("--out")
    p = sub.add_parser("parity"); p.add_argument("project"); p.add_argument("video")
    p.add_argument("--at"); p.add_argument("--out"); p.add_argument("--min-ssim", type=float, default=0.97)
    a = ap.parse_args()
    sys.exit(0 if (cmd_determinism(a) if a.cmd == "determinism" else cmd_parity(a)) else 1)


if __name__ == "__main__":
    main()
