#!/usr/bin/env bash
# Hojas para el bucle de crítica. Uso: critique_sheets.sh video.mp4 [outdir] [t1,t2,...]
#  contact.jpg  2 frames/s (ritmo y variedad de un vistazo)
#  phone.jpg    1 frame/s a 360 px de ancho (¿se lee en un celular?)
#  strip_T.jpg  12 frames consecutivos alrededor de cada T (transiciones: saltos, solapes, textos encimados)
#  loop.mp4     el video dos veces seguidas (costura del loop)
#  report.txt   duración, frames negros, loudness (integrado + por segundo), picos y tramos congelados (>0,6 s)
set -euo pipefail
V="$1"; OUT="${2:-$(dirname "$V")/critique}"; TS="${3:-}"
mkdir -p "$OUT"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$V")
H=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$V")
if [ "$W" -gt "$H" ]; then CS=320; COLS=6; else CS=180; COLS=10; fi
ROWS=$(python3 -c "import math;print(math.ceil($DUR*2/$COLS))")
ffmpeg -y -loglevel error -i "$V" -vf "fps=2,scale=$CS:-2,tile=${COLS}x${ROWS}" -frames:v 1 "$OUT/contact.jpg"
PR=$(python3 -c "import math;print(math.ceil($DUR/6))")
ffmpeg -y -loglevel error -i "$V" -vf "fps=1,scale=360:-2,tile=6x${PR}" -frames:v 1 "$OUT/phone.jpg"
if [ -n "$TS" ]; then IFS=',' read -ra A <<< "$TS"; for t in "${A[@]}"; do
  s=$(python3 -c "print(max(0,$t-0.2))"); ffmpeg -y -loglevel error -ss "$s" -i "$V" -vf "scale=300:-2,tile=6x2" -frames:v 1 "$OUT/strip_${t}.jpg"; done; fi
ffmpeg -y -loglevel error -stream_loop 1 -i "$V" -c copy "$OUT/loop.mp4" 2>/dev/null || true
{
  echo "video: $V  (${W}x${H}, ${DUR}s)"
  echo "frames negros: $(ffmpeg -hide_banner -i "$V" -vf blackdetect=d=0.05:pix_th=0.10 -an -f null - 2>&1 | grep -c black_start || true)"
  EB=$(ffmpeg -hide_banner -i "$V" -vn -af ebur128=peak=true -f null - 2>&1 || true)
  echo "$EB" | grep -E "^\s+(I|LRA|Peak):" | tr -s ' ' || echo "sin audio"
  echo "loudness corto plazo por segundo (buscar huecos o caídas antes del logo):"
  echo "$EB" | grep -oE "t: *[0-9.]+ .*S: *[-0-9.]+" | awk '{for(i=1;i<=NF;i++){if($i=="t:")t=$(i+1); if($i=="S:")s=$(i+1)}; if(int(t*10)%10==0) printf "%d:%s ", t, s} END{print ""}' || true
  # Tiempo congelado (motion-video-kit): diferencia de luma entre frames a 10 fps bajo el umbral.
  # Meta: ≤ ~1 s por cada 30 s y ninguna quieta > 0,6 s salvo el CTA final.
  echo "tiempo congelado (umbral ${FROZEN_TH:-0.35}):"
  ffmpeg -hide_banner -i "$V" -vf "fps=10,scale=320:-1,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -an -f null - 2>&1 \
   | grep -o "YAVG=[0-9.]*" | awk -F= -v th="${FROZEN_TH:-0.35}" '
     {t=NR/10; if($2<th){n++; if(!run)st=t; run++} else {if(run>=6)printf "  quieta %.1f–%.1f s (%.1f s)\n", st, t, run/10; run=0}}
     END{if(run>=6)printf "  quieta %.1f–%.1f s (%.1f s)\n", st, t, run/10; printf "  total casi congelado: %.1f s\n", n/10}'
} > "$OUT/report.txt"
cat "$OUT/report.txt"; echo "hojas en: $OUT"
