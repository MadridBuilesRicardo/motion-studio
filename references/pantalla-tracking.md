# UI real dentro de la pantalla de un celular del metraje (tracking de 4 esquinas)

> **Estado: probada solo en un clip sintético** (celular y mano hechos en local). En un clip real de IA solo se probó el tracking; la cadena completa con pantalla verde real **no se ha probado**. El primer uso en producción es también la prueba: mira los frames con más cuidado.

Scripts: `~/.claude/skills/motion-studio/scripts/pantalla/` (instalación única: `bash scripts/pantalla/setup.sh`, o `setup.sh cotracker` para CoTracker3). Composición de ejemplo: `templates/pantalla-tracking/index.html` (necesita `assets/plate.mp4`, `occluder.webm`, `track.js` y la captura real). Cadena completa de la prueba: `scripts/pantalla/run_comp.example.sh`. Evidencia: `~/Desktop/projects/Cloudflare/motion-studio-lab/03-pantalla-tracking/`.

27-dic-2026. Sirve para que la UI real de hackü viva **dentro** del celular que sostiene el personaje: sigue sus 4 esquinas en perspectiva y la mano queda delante.

## Qué se probó y qué salió

| Prueba | Clip | Resultado |
|---|---|---|
| Tracking OpenCV, modo bordes | **sintético** (`footage/synthetic_raw.mp4`, hecho con `scripts/pantalla/gen_synthetic.py`, sin generación paga): celular con pantalla verde lisa, giro 3D, pulgar que toca, dedos en el borde, motion blur, desenfoque, grano, H.264 | error contra la verdad del generador en 150 frames: **media 0,54 px, p95 0,90, máx 2,55 px** (a 720×1280). Inicio 0,65 · mitad 0,51 · final 0,60: no deriva. `track/synthetic_results_edges.txt` |
| Tracking OpenCV, modo KLT (puntos + homografía) | el mismo sintético | media 31,8 px, máx 2250 px: se pierde cuando el pulgar tapa. Descartado para pantallas lisas. `track/synthetic_results.txt` |
| Tracking OpenCV KLT | **real** de IA: proyecto cine `s14_resultado` (MiniMax), re-codificado a 30 fps (`footage/s14_30.mp4`). Ningún clip nuestro muestra una pantalla de frente: se siguió la **espalda** del celular | se pierde antes de la mitad (`track/s14_klt_tri.png`, `track/s14_klt_filled_tri.png`) |
| Tracking CoTracker3 (CPU, tramos de 24 frames) | el mismo real | sigue el celular los 155 frames (`track/s14_cotracker_tri.png`). 87 s, pico 4,5 GB por `heavy.py`. Contra esquinas leídas a ojo en los frames 0, 77 y 154 (clip borroso, lectura ±3 px): la esquina sup. izq. se corre 2–3 px y la sup. der. 7–10 px en 5 s, mientras el celular crece de ~140 a ~190 px de ancho |
| Composición HyperFrames 0.10.79 | sintético + captura real `hacku-ecommerce-video/public/chat-1.png` | render `comp/renders/pantalla-tracking-v1.mp4` (1080×1920, 30 fps, 150 frames). Frames mirados: `probe/render/quad.jpg` (frames 2, 58 = el más rápido, 120, 149), `probe/render/leak58.png`, bordes `probe/snap2/edge_pair.png` |
| Verde que se filtra | render, 150 frames | ~600 px verdes por frame cerca de la pantalla; todos son los ✅ de la propia captura (`probe/render/leak58.png`, la captura sola tiene 1054). La placa tiene ~332 000. Sin franjas en los bordes ni retraso visible |
| `frame_gates.py determinism` | 6 tiempos | **PASA**: SSIM 1,00000 en los 12 (`gates/determinism.txt`) |
| `frame_gates.py parity` | 6 tiempos | **FALLA** a resolución completa: SSIM 0,948–0,959 con el frame correcto (+0) y 0,58–0,64 con sus vecinos. Es el falso positivo conocido de las capas `<video>`. Por región (`scripts/pantalla/parity_regions.py`, `gates/parity_regions.txt`): a ¼ de resolución da **0,9918–0,9924**, por encima del 0,989, y +0 gana en los 6 tiempos en pantalla, fuera y en el cuadro completo: **PASA** |

**No probado:** la cadena completa sobre un clip de IA **real** con pantalla de frente: no había ninguno y no se generó (es pago). La cadena completa solo se probó en el clip sintético.

## Pasos

Todo trabajo pesado va por `heavy.py` (uno a la vez; lo mata si pasa de 6 GB). El comando completo de la prueba está en `scripts/pantalla/run_comp.sh`.

1. **Clip.** El clip debe tener la pantalla de frente, en **verde liso** (o negro/blanco liso), con las 4 esquinas dentro del cuadro casi todo el tiempo. Ver «Cómo pedir el clip».
2. **Esquinas del frame 0.** `scripts/pantalla/pick_grid.py <clip> <dir> x,y x,y x,y x,y` genera recortes con una grilla para leer las 4 esquinas a ojo. El orden es sup. izq., sup. der., inf. der., inf. izq. Con ±20 px basta: el script las ajusta al borde real.
3. **Tracking.**
   - Pantalla lisa (verde/negra/blanca): `scripts/pantalla/track_screen.py <clip> corners.json --init … --mode edges` (OpenCV). Ajusta cada borde por frame sobre el gradiente; los bordes tapados por la mano siguen la predicción.
   - Pantalla con textura, o espalda del celular: `scripts/pantalla/track_cotracker.py <clip> corners.json --init … --device cpu` (CoTracker3, tramos `--window 24`; nunca MPS).
   - Salida: `{"fps","size","order":"tl,tr,br,bl","frames":[[[x,y]×4]…]}`.
4. **Medir la deriva.** Mira `--debug <dir>` (cuadro rojo encima en el inicio, la mitad y el final). Con verdad de referencia: `scripts/pantalla/drift.py corners.json ref.json`. La referencia puede ser `{"checked":{"77":[[x,y]×4]}}` con esquinas leídas a ojo. Si se corre más de ~3 px a 1080, no sirve.
5. **Placa.** `ffmpeg -i clip.mp4 -vf "setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos" -r 30 -c:v libx264 -crf 16 -g 1 -an plate.mp4`. Debe quedar all-intra y con start_time 0; si no, en 0.10.x se corre 1–2 frames.
6. **Lo que va delante** (mano, isla, esquinas redondeadas del marco): `scripts/pantalla/make_occluder.py plate.mp4 corners.json occluder.webm matte.mp4`. Hace un chroma key dentro del cuadro rastreado, le quita el verde que se derrama y saca un WebM VP9 con alfa, all-intra. **Mira la máscara sobre magenta** (`probe/occ/occ_tri.png`).
7. **Esquinas a JS.** `scripts/pantalla/corners_to_js.py corners.json assets/track.js` para que la composición las cargue sin `fetch`.
8. **Composición** (`templates/pantalla-tracking/index.html`). Capas: placa (z1) → `#screen` con la captura real (z2) → occluder (z3) → grano (z4).
   - `#screen` mide lo mismo que la captura y lleva `transform-origin: 0 0`.
   - Por frame: `i = floor(t·fps)`, homografía del rectángulo de la UI a las 4 esquinas, y `matrix3d`. Es función pura de t, sin tracking en vivo.
   - **Sangrado de 3 px:** cada borde se empuja 3 px hacia afuera para que la UI quede bajo el marco. Sin eso queda una línea verde de 1–2 px (`probe/snap/edge_pair.png` contra `probe/snap2/edge_pair.png`).
   - Para que no se vea pegada: `blur(0.7px)`, caída de luz arriba→abajo, una banda de reflejo con `mix-blend-mode: screen` que se desliza con t, y grano encima de todo con offset según el frame.
9. **Render y gates.** Render con `--workers 1` por `heavy.py`; `frame_gates.py determinism` y `parity`. Si `parity` falla solo por las capas de video, corre `scripts/pantalla/parity_regions.py` (¼ ≥ 0,989 y +0 gana). Con pantalla verde, corre también `scripts/pantalla/green_leak.py render.mp4 corners.json`: el verde que quede debe ser de la propia UI.

Entornos (Python 3.12, `uv`, con `setup.sh`): `requirements.txt` (OpenCV) y `requirements-cotracker.txt` (torch 2.5.1). CoTracker3 se clona en `scripts/pantalla/vendor/co-tracker`, commit `82e02e8`; los pesos se descargan solos (~100 MB) a `~/.cache/torch/hub/checkpoints/scaled_offline.pth`.

## Cómo pedir el clip (sin verificar: no se generó ninguno)

- Añadir al prompt: `the phone screen faces the camera and shows a flat solid chroma-green screen, no interface, no reflections`, `the whole phone stays in frame`, `slow handheld movement`, `the thumb taps the lower half of the screen`.
- Quitar del prompt la regla «no readable screens» para ese plano: la reemplaza el verde liso.
- Pedir movimiento lento. A 30 fps, más de ~12 px/frame (a 720) mete motion blur que el reemplazo no imita.
- Evitar: el celular saliendo del cuadro, giros de más de ~60° (la pantalla se ve de canto), luz que barre la pantalla y dedos tapando 2 esquinas a la vez.
- Plan B, si el modelo no respeta el verde: pantalla negra lisa (`--mode edges --polarity dark`) o pantalla apagada con textura + CoTracker. Con pantalla no verde, la mano sale de `remove-background` (persona + mano, sin el celular) recortada al cuadro. **Sin probar.**

## Límites

- **No imita el motion blur** de la UI: en movimientos rápidos la UI se ve más nítida que la placa. El `blur(0.7px)` fijo solo iguala el desenfoque de lente.
- **El chroma key exige verde limpio.** Un reflejo fuerte o un verde que cambia mucho de tono dejan huecos (se ve la placa) o manchas.
- **CoTracker se corre en clips reales:** 7–10 px en 5 s en la esquina más lejana. No sirve para planos largos sin corregir a mano un frame cada ~2 s, y eso no está hecho: queda pendiente.
- **Esquinas virtuales:** si un borde está tapado durante mucho tiempo, el modo bordes sigue la predicción y puede irse.
- **Pantallas redondeadas:** la UI se mapea a las esquinas virtuales (donde se cruzan los bordes) y el marco del occluder la redondea. Por eso la UI nunca debe tener un `border-radius` mayor que el real.
- **Ojo con los colores de la UI:** si tiene verdes saturados (los ✅), el chroma key los respeta porque la UI va debajo del occluder, pero cuentan en `green_leak.py`.
- **Tiempo y memoria medidos:** CoTracker, 87 s y 4,5 GB para 155 frames a 768×1344. Render de 5 s: 23,5 s y pico de 2,0 GB.

## Cuándo no usarla

- Planos con el celular de canto, fuera de foco fuerte o que salen del cuadro.
- Cuando la UI debe leerse de cerca: es mejor un plano de UI a pantalla completa (cine-pipeline §UI sobre el mundo).
- Clips sin pantalla de frente (como todos los de nuestro proyecto cine): no hay dónde poner la UI. La espalda del celular sí se puede seguir, pero no sirve para esto.

## Pendiente
1. Probar la cadena completa en un clip real de IA con pantalla verde de frente (pago; el usuario no lo autorizó el 27-dic).
2. Corregir la deriva de CoTracker con ajuste a los bordes o un frame corregido a mano cada ~2 s.
3. Motion blur de la UI según la velocidad de las esquinas.
