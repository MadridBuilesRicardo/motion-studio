# Recortar a la persona en cada cuadro (titular detrás, UI que orbita)

HyperFrames 0.8.140. Script: `scripts/recorte/prep_layers.sh`. Composición de ejemplo (driver de órbita y cambios de z): `templates/recorte-persona/index.html`. Evidencia de la prueba: `~/Desktop/projects/Cloudflare/motion-studio-lab/01-recorte/`.

Probada el 27-dic-2026 con 2 clips reales de un proyecto cine propio (`cine/clips/s06_solo.mp4` = clip B, el farmaceuta; `s14b_orgullo.mp4` = clip A, la chica con el celular), tramos de 4 s a 24 fps.
Render de prueba: `motion-studio-lab/01-recorte/proj/renders/lab_v3.mp4` (8 s, 1080×1920: titular detrás de la persona 0–4 s y 3 tarjetas orbitando 4–8 s).

## 1. Cuándo sí y cuándo no

**Sí:** una sola persona nítida, con el fondo desenfocado o liso, sin objetos en la mano que importen. El clip B salió limpio: pelo rizado, mano y dedos bien, 0 parpadeos en el borde.

**No (o se arregla antes):**
- **Gente desenfocada detrás** (clip A): el modelo la toma como persona y aparece y desaparece junto al hombro.
- **Objetos en la mano**: el celular del clip A sale medio transparente (la pantalla deja ver el fondo). El modelo `u2net_human_seg` solo recorta personas.
- **Huecos entre el brazo y el cuerpo**: a veces se queda un pedazo de fondo (clip B, entre el brazo y el cuello, 2 de 4 cuadros revisados). Si una capa pasa por ahí, se nota.
- **Movimiento rápido o desenfoque de movimiento**: el borde de la mano tiembla (clip A).
En esos casos: elegir otro plano, poner la capa delante con sombra, o pasar a SAM 3 (§7).

## 2. Pasos

Todo comando pesado va por `heavy.py` (un trabajo pesado a la vez, tope de 6 GB).

```bash
H="python3 $HOME/.claude/skills/motion-studio/scripts/heavy.py --"
# 1) Tramo corto del clip (3–5 s), sin audio
$H ffmpeg -y -ss 0 -t 4 -i clip.mp4 -an -c:v libx264 -crf 12 seg.mp4
# 2) Recorte con alfa (CoreML en Mac; --quality best para que el color case con el clip original)
$H npx -y hyperframes@0.8.140 remove-background seg.mp4 -o cut.webm --device coreml --quality best
#    opcional: -b placa.webm = el fondo con el hueco de la persona (sirve solo si vas a cambiar el fondo)
# 3) Capas alineadas, todo intra, mismo encuadre y fps, con la limpieza de la máscara
$H bash ~/.claude/skills/motion-studio/scripts/recorte/prep_layers.sh seg.mp4 cut.webm assets/video/s1 1080 1920 30
#    -> s1_plate.mp4 (H.264, -g 1)  s1_fg.webm (VP9 yuva420p, -g 1)  s1_matte.mp4 (máscara en gris, para el gate)
# 4) Gate del borde (ver §4) y mirar la máscara en 4–6 cuadros sobre magenta
```

`prep_layers.sh` hace:
- **Decodifica el alfa con `-c:v libvpx-vp9`** antes de `-i`. El decodificador nativo de VP9 de ffmpeg tira el alfa sin avisar.
- **Limpia la máscara:** `tmix=frames=3:weights='1 2 1'` (suaviza pulsos de un cuadro) + `lut=y='clip((val-40)*255/175,0,255)'` (borra fantasmas leves y endurece la banda blanda sin perder el borde suave). Con `--raw` se salta la limpieza para comparar.
- **Usa el clip original como placa de fondo** (no la placa con hueco): así el color de la persona y el del fondo son el mismo video.
- Codifica las dos capas **all-intra** (`-g 1`; VP9 además con `-auto-alt-ref 0`) para que el seek sea exacto.

## 3. Orden de capas en HyperFrames

```html
<div class="shot">                                    <!-- z-index dentro del plano -->
  <div class="layer plate"><video src="assets/video/s1_plate.mp4" ...></video></div>  <!-- 1: clip original -->
  <div id="h1">Otra vez <b>dudas</b></div>                                              <!-- 2: lo que va DETRÁS -->
  <div class="layer fg"><video src="assets/video/s1_fg.webm" ...></video></div>         <!-- 3: la persona recortada -->
  <!-- 4: lo que va DELANTE -->
</div>
```
- Los dos `<video>` con el mismo `data-start`, `data-duration` y `data-media-start`, cada uno en su propio `data-track-index` y dentro de un div con `left/top` explícitos.
- **Titular detrás:** entra con z 2; cuando se achica a la esquina y ya no cruza a la persona, `tl.set(z 4)`.
- **Tarjetas orbitando:** un solo driver por cuadro calcula posición, escala y z de cada tarjeta en función de t. La z cambia (2 ↔ 4) solo en los costados de la órbita, donde la tarjeta no toca a la persona. **Medir la silueta** (unión de la máscara en todos los cuadros, fila por fila) antes de elegir la órbita: en el clip B la cabeza ocupa x 399–748 entre y 520–720 y el brazo empieza en y 760. Órbita usada: `y = 640 + 200·s + 160·s²` (s = seno del ángulo). La pasada de atrás queda a la altura de la cabeza (y 600, la tapa la cabeza) y la de adelante en el pecho (y 1000). La primera versión pasaba delante de la cara; se corrigió en v3.
- Render con `--workers 1` (regla de video de las lecciones).

## 4. Gate de borde que parpadea

```bash
python3 ~/.claude/skills/motion-studio/scripts/detectar-parpadeo.py --bloques s1_matte24.mp4
```
Correrlo sobre la máscara a los **fps nativos del clip** (24): a 30 fps los cuadros duplicados esconden parpadeos. Para sacarla:
`ffmpeg -c:v libvpx-vp9 -i cut.webm -vf "alphaextract,format=gray,<misma limpieza>" -c:v libx264 -crf 0 -g 1 s1_matte24.mp4`

Medido (bloques de 24 px, 96 cuadros):

| clip | sin limpieza | con limpieza |
|---|---|---|
| B (farmaceuta) | 0 | 0 |
| A (chica con celular, gente detrás) | 16 | 4 (cuadros 7, 48, 52, 66) |

**Criterio:** 0 = pasa. 1–4 = mirar esos cuadros sobre magenta y aceptar solo si caen en una zona que ninguna capa cruza. Más de 4 = no usar el plano o pasar a SAM 3 (§7).

## 5. Formatos con alfa que funcionan en el render

- **WebM VP9 con alfa (`yuva420p`, `alpha_mode=1`)**: funciona en `render` (el titular queda detrás del pelo; ver `motion-studio-lab/01-recorte/verify/v3_zooms.png`). Es el que se usa.
- **ProRes 4444 `.mov` (`yuva444p10le`)**: también funciona en `render` . Es más pesado (121 MB por 4 s contra 3,5 MB del WebM) y Chrome no reproduce ProRes, así que no se ve en la vista previa. Úsalo solo si el WebM falla.
- No hizo falta probar una secuencia PNG.

## 6. Pruebas y números (27-dic-2026, Mac M4)

- **Tiempo de `remove-background`** con 96 cuadros (4 s, 736×1376): CoreML tardó 55,8 s en total (48,2 s de proceso, 2,0 cuadros/s), o sea **~14 s por segundo de metraje**. Con CPU tardó 95,5 s (~24 s por segundo). En CoreML hubo un tramo de ~1 s por cuadro (cuadros 30–60) que no expliqué; cuenta con hasta 25 s por segundo.
- **Render** de los 8 s con `--workers 1`: 150 s.
- **Determinismo** (`frame_gates.py determinism`, 10 tiempos: 0.5, 1.1, 2.7, 3.2, 3.9, 4, 4.5, 5.5, 6.5, 7.5, que incluyen el corte en 4 s y los 4 cambios de z de las tarjetas): **PASA**. PSNR infinito en todo salvo seek inverso en 5,5 s (67,7 dB) y 6,5 s (68,8 dB), por encima del umbral de 60 dB.
- **Paridad** (`frame_gates.py parity`): **marca FALLA**. A resolución completa el SSIM da 0,950–0,953, por el falso positivo conocido con capas `<video>` (el snapshot suaviza el video y el render lo pone nítido). Repetido a ¼ de resolución : el cuadro correcto da **SSIM 0,9895–0,9903 en los 10 tiempos** y gana a sus vecinos ±1 en 9 de 10. El que queda es 2,7 s, un empate (0,990348 contra 0,990350) en el primer cuadro de un tween `power3.inOut`, que arranca con velocidad cero. No hay corrimiento de un cuadro.
- `preflight.mjs` daba un falso "timeline vacía" si la variable de la timeline no se llamaba `tl` (aquí `TL`); arreglado el 28-dic. `lint`: 0 errores.

- La placa con hueco (`-b/--background-output`) ya existe en 0.8.140 y su alfa es el inverso exacto del recorte.

## 7. Objetos en la mano o gente detrás: SAM 3 en fal (probado 27-dic-2026; pago)

Scripts: `scripts/recorte/sam3_matte.py` (+ `sam3_fill.sh`, `sam3_to_layers.sh`). Evidencia: `motion-studio-lab/06-recorte-extra/RECETA.md`.
- Endpoint `fal-ai/sam-3/video`. Precio oficial: USD 0,005 por cada 16 cuadros de entrada (4 s a 24 fps = USD 0,03). Medido igual en el uso de fal. **Cuenta para el tope de USD 5 por video.**
- **Sube el video al CDN de fal primero** (el script lo hace). Con `data:` URI da 422 "Failed to download", y **ese error también se cobra** (USD 0,005).
- Para una sola persona con gente detrás: **solo puntos** sobre el cuadro 0. Positivos en la cara, el pelo, la ropa y el objeto; negativos sobre la gente de atrás. Sin texto (sin probar: "person" detectaría también a la gente de atrás). `apply_mask false` devuelve la máscara en blanco y negro, del mismo tamaño y fps.
- Medido en el clip A: celular opaco en 95 de 96 cuadros (u2net: 8), sin la persona fantasma de atrás, y 0 parpadeos (u2net limpio: 4).
- **Recorta el audífono y el cable** (y en general los objetos finos que no apuntaste). Arreglo gratis: `sam3_fill.sh` = `sam3 ∪ (u2net ∩ cierre(sam3, 20 px))` + `gblur 1.2`.
- El cuadro 0 (donde van los puntos) sale peor: pide el tramo con un cuadro de más y descártalo.

```bash
H="python3 $HOME/.claude/skills/motion-studio/scripts/heavy.py --"
R=~/.claude/skills/motion-studio/scripts/recorte
python3 ~/.claude/skills/motion-studio/scripts/cine/fal_budget.py start <proyecto> --cap 0.5
python3 $R/sam3_matte.py seg.mp4 sam3/call --point x,y,1,1 --point x,y,0,1 --budget <proyecto>   # key leída de archivo
$H bash $R/sam3_fill.sh seg.mp4 sam3/call/sam3_out.mp4 u2net_matte24.mp4 work/a_sam3fill 20       # sin u2net: sam3_to_layers.sh ... --soft
$H python3 ~/.claude/skills/motion-studio/scripts/detectar-parpadeo.py --bloques work/a_sam3fill_matte24.mp4
```
El saldo de fal trae solo 2 decimales; el gasto exacto está en `GET /v1/models/usage?expand=summary`.

## 8. Sombras (probado 27-dic-2026, `motion-studio-lab/06-recorte-extra/`)

- **Persona sobre pared plana de marca (plano medio):** la pared tapa la placa solo por encima de la superficie real (mostrador, mesa), así el contacto lo pone el metraje. Sombra = el mismo WebM con alfa en un div recortado a la pared, con `filter: brightness(0) blur(16px)`, `opacity .26`, `translate(46px, 22px) skewX(-4deg) scale(1.03)` (luz arriba a la izquierda) y una oscilación leve de la luz como función de t. El render de 0.10.79 aplica `filter` sobre `<video>`.
- Para la pared, la capa de la persona va con la máscara **erosionada 2 px** (si no, se ve el filo del fondo original) y **extendida hacia abajo hasta la superficie** (si no, queda una franja de pared bajo el cuerpo): `scripts/recorte/fg_wall.sh`. Usa un archivo distinto del de la sombra (el lint avisa si hay dos `<video>` iguales).
- **Tarjetas:** sombra = copia oscura de la tarjeta (`#1B0F33`), con desenfoque y desplazamiento que crecen con la profundidad (10→26 px; 14→40 / 24→64 px). Cambia de capa junto con su tarjeta.
- Se ve real sobre la pared plana. Sobre metraje real oscuro casi no se nota. Sombra en el piso con pies: sin probar.
