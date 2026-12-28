#!/usr/bin/env python3
"""VTT (subtítulos automáticos de YouTube) → transcripción limpia con marca de tiempo cada ~20 s.
Uso: vtt_clean.py source.en.vtt > transcript.md"""
import re, sys
txt = open(sys.argv[1], encoding="utf-8").read()
blocks = re.findall(r"(\d+:\d+:\d+\.\d+) --> [^\n]+\n(.*?)(?:\n\n|\Z)", txt, re.S)
seen, out, last_mark, buf = set(), [], -99, []
def secs(h): hh, mm, ss = h.split(":"); return int(hh) * 3600 + int(mm) * 60 + float(ss)
for ts, body in blocks:
    for line in body.splitlines():
        line = re.sub(r"<[^>]+>", "", line).strip()
        if not line or line in seen: continue
        seen.add(line); t = secs(ts)
        if t - last_mark >= 20:
            if buf: out.append(" ".join(buf)); buf = []
            m = int(t); out.append(f"\n[{m // 60:02d}:{m % 60:02d}]"); last_mark = t
        buf.append(line)
if buf: out.append(" ".join(buf))
print("\n".join(out).strip())
