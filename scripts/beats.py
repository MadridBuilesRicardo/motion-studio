#!/usr/bin/env python3
"""Grilla de beats sin librosa (solo numpy + ffmpeg). Salida JSON por stdout:
{"bpm", "beats" (cambios de estado), "downbeats" (momentos grandes), "hits" (picos para SFX), "period"}
Uso: beats.py audio.(wav|mp3|m4a) [--min-bpm 70 --max-bpm 180]
"""
import json, subprocess, sys
import numpy as np
args = sys.argv[1:]; path = args[0]
lo = float(args[args.index("--min-bpm") + 1]) if "--min-bpm" in args else 70.0
hi = float(args[args.index("--max-bpm") + 1]) if "--max-bpm" in args else 190.0
SR = 22050
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
HOP, N = 256, 2048
if len(x) < N * 4: print(json.dumps({"bpm": 0, "beats": [], "downbeats": [], "hits": [], "period": 0})); sys.exit()
win = np.hanning(N).astype(np.float32)
frames = np.lib.stride_tricks.sliding_window_view(x, N)[::HOP] * win
mag = np.log1p(np.abs(np.fft.rfft(frames, axis=1)) * 10)
flux = np.maximum(0, np.diff(mag, axis=0)).sum(axis=1); flux = np.concatenate([[0], flux])
flux = (flux - flux.mean()) / (flux.std() + 1e-9)
fr = SR / HOP
# tempo por autocorrelación
ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
lags = np.arange(len(ac)); bpm_l = 60 * fr / np.maximum(lags, 1)
mask = (bpm_l >= lo) & (bpm_l <= hi)
lag = int(lags[mask][np.argmax(ac[mask])])
# interpolación parabólica del pico para precisión sub-frame
y0, y1, y2 = ac[lag - 1], ac[lag], ac[lag + 1]
den = (y0 - 2 * y1 + y2); flag = lag + (0.5 * (y0 - y2) / den if den != 0 else 0.0)
period = flag / fr; bpm = 60 / period
# corrección de octava: compara la grilla elegida con la de doble tempo (el error típico es quedarse en la mitad)
def gscore(per):
    best = -1e9
    for ph in np.arange(0, per, 1 / fr):
        i = np.round((ph + np.arange(int((len(flux) / fr) / per)) * per) * fr).astype(int); i = i[i < len(flux)]
        best = max(best, flux[i].mean())
    return best
s1, s2 = gscore(period), gscore(period / 2)
if 60 / (period / 2) <= 190 and s2 >= 0.75 * s1:
    period /= 2; bpm = 60 / period
# fase: la que maximiza energía en la grilla
best, phase = -1, 0.0
n_beats = int((len(flux) / fr) / period)
for ph in np.arange(0, period, 1 / fr):
    idxs = (np.round((ph + np.arange(n_beats) * period) * fr)).astype(int); idxs = idxs[idxs < len(flux)]
    sc = flux[idxs].sum()
    if sc > best: best, phase = sc, ph
beats = [round(phase + k * period, 3) for k in range(n_beats) if phase + k * period < len(flux) / fr]
# downbeat: offset de 4 que maximiza energía
idx = [int(b * fr) for b in beats]
off = int(np.argmax([sum(flux[i] for i in idx[o::4] if i < len(flux)) for o in range(4)])) if len(idx) >= 4 else 0
# hits: picos locales fuertes
thr = np.percentile(flux, 97); w = int(0.1 * fr)
hits = [round(i / fr, 3) for i in range(w, len(flux) - w) if flux[i] >= thr and flux[i] == flux[i - w:i + w + 1].max()]
print(json.dumps({"bpm": round(bpm, 2), "period": round(period, 4), "beats": beats, "downbeats": beats[off::4], "hits": hits}, indent=1))
