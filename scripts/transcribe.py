#!/usr/bin/env python3
"""Transcribe a video/audio file to transcript.md with faster-whisper (runs inside the whisper venv).

Usage: transcribe.py <audio|video> <out.md> [--model medium]
Decodes with ffmpeg to 16 kHz PCM first (PyAV in faster-whisper breaks with recent ffmpeg).
"""
import argparse, subprocess
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--model", default="medium")
a = ap.parse_args()
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", a.src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
segs, info = WhisperModel(a.model, device="cpu", compute_type="int8").transcribe(np.frombuffer(pcm, dtype=np.float32), vad_filter=True, beam_size=5)
n = 0
with open(a.out, "w") as f:
    f.write(f"# Transcripción (faster-whisper {a.model}, idioma {info.language} p={info.language_probability:.2f})\n\n")
    for s in segs:
        n += 1; f.write(f"- [{s.start:6.1f}–{s.end:6.1f}] {s.text.strip()}\n")
    if n == 0: f.write("_Sin voz detectada._\n")
    if info.language_probability < 0.6: f.write("\n> Certeza de idioma baja: puede ser farfulleo o canto; no tomes estas frases como guion.\n")
print(f"{a.out}: {n} segmentos, idioma {info.language} ({info.language_probability:.2f})")
