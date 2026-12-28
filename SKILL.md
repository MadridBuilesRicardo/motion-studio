---
name: motion-studio
description: Estudio de motion design de alto nivel hecho en código. Convierte referencias de video (enlaces de X/Twitter, YouTube, Instagram o archivos en video_references/) en fichas de técnica reutilizables, arma un brief de director, produce el video con HyperFrames y lo pule con un bucle de crítica puntuada hasta que cada criterio llegue a 8/10. Úsala SIEMPRE que el usuario comparta un enlace o archivo de video "de referencia", diga "mira este video", "quiero algo así", "sube el nivel", "showreel", "motion graphics de gran nivel", "video de lanzamiento", "como los de Opus 5.5", pida analizar/desarmar un video, agregar a la biblioteca de referencias, presente o demuestre una feature ("demo del producto", "tipo SaaS", "como el de OpenAI", tutorial de un flujo), o vaya a producir cualquier video promocional o de producto que deba verse premium (incluidos los de hackü), aunque no mencione esta skill. Complementa a hyperframes-video-expert (motor) y a video-prompt-director (prompts).
---

# Motion Studio

El prompt es el 10 % del video; el otro 90 % es el entorno: referencias, motor determinista, grilla de beats, sonido y, sobre todo, **mirar los propios frames y corregir**. Esta skill es ese entorno.

Biblioteca de referencias: `$MOTION_LIB` si está definida; si no, `~/Desktop/projects/Cloudflare/video_references/` si existe (la completa, con videos); si no, `library/` dentro de esta skill (copia liviana del repo: fichas, catálogo y hojas de contacto, sin videos). En adelante, «la biblioteca» es la que resulte.
- `INDEX.md` — una línea por referencia (slug · fuente · qué la hace buena · técnicas).
- `TECHNIQUES.md` — catálogo acumulado de técnicas con receta en HyperFrames/GSAP. **Es el activo más valioso: consúltalo antes de diseñar cualquier video y alimenta cada vez que aprendas algo.**
- `<slug>/` — una carpeta por referencia (fuente, frames, cortes, tiras, beats, `CARD.md`).
- `QUEUE.md` — referencias priorizadas pendientes de ingerir (si el usuario pide "más referencias", empieza por aquí).
- `_repos/` — hyperframes-student-kit (Nate Herk), awesome-opus-5-5-videos (dataset de 168 casos) y motion-video-kit (echris6: Gauntlet, 28 launch films, Three.js determinista, realismo de producto 3D en `business-motion-film/references/`). Consulta sus docs cuando necesites profundidad.

Identifica el modo según lo que pida el usuario y ve a esa sección.

---

## Memoria del Mac (obligatorio, 16 GB)

El 27-dic el Mac se reinició solo: el rastreador CoTracker pidió 61 GB mientras 4–5 subagentes renderizaban a la vez.
- **Todo trabajo pesado va por `heavy.py`**: renders (`hyperframes render`), CoTracker/torch, ffmpeg sobre video completo, scripts que cargan todos los frames en memoria, `frame_gates.py`.
  `python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- <comando>`
  Corre un solo trabajo pesado a la vez entre todas las sesiones y subagentes (los demás esperan) y lo mata si pasa de 6 GB, contando la memoria de GPU.
- Si `heavy.py` lo mata: baja frames, puntos o resolución, o procesa por tramos. No subas el tope.
- CoTracker: `--device cpu` y `--window 24` (los valores por defecto). En MPS revienta la memoria aunque los tramos sean cortos.
- Subagentes en paralelo solo para leer, escribir o criticar. Los pesados van en fila por `heavy.py`.
- Nunca cargues un video completo en un array (`ffmpeg ... rawvideo` → `np.frombuffer`). Lee frame por frame o solo los frames que necesitas.

## Windows

La skill nació en Mac, pero el equipo la usa también en Windows (app de Claude, pestaña Code, Local). Diferencias:
- **Instalar:** `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\motion-studio\install.ps1"` (o `bash install.sh`, que lo delega). Revisa ffmpeg, yt-dlp, Python, uv, Node 22+ y psutil, y dice el comando `winget` de lo que falte.
- **`heavy.py`:** funciona igual (uno a la vez); el tope de memoria necesita `python -m pip install psutil`.
- **`remove-background`:** usa `--device cpu` (o `cuda` si hay GPU NVIDIA) en vez de `--device coreml`, que es solo de Mac.
- **Scripts `.sh`:** corren en Git Bash. Si alguno falla por `sed -i ''` o rutas, adáptalo para esa máquina sin tocar el repo.
- Lo marcado en las recetas como probado se probó en Mac; en Windows es la primera vez: mira los cuadros con más cuidado.

## Modo A · Ingerir una referencia (enlace o archivo)

1. Descarga y desarma:
   ```bash
   python3 ~/.claude/skills/motion-studio/scripts/ref_ingest.py "<url|ruta>" [--slug nombre-corto]
   ```
   Baja el video con yt-dlp (X, YouTube, Instagram, TikTok…), extrae un frame cada 0,5 s, un frame en cada corte de escena (ffmpeg scdet), una tira de 8 frames alrededor de cada corte, hoja de contacto y grilla de beats (poco confiable si la pista trae voz encima: úsala como pista, no como verdad). Si X o YouTube piden login ("confirm you're not a bot", 429): pide permiso al usuario y reintenta con `--cookies chrome` (lee su sesión del navegador; puede salir un aviso del llavero). Si falla, pide el MP4. Mantén yt-dlp al día (`brew upgrade yt-dlp`): YouTube rompe versiones viejas. Baja también subtítulos → `transcript.md`; si no hay (archivos locales, X), transcribe la voz sola con faster-whisper (instalación única: `bash scripts/setup_whisper.sh`; si la certeza de idioma sale baja, es farfulleo o canto, no guion). Para subtítulos o sincronía **por palabra en español** en una producción: `python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- npx -y hyperframes@0.10.79 transcribe <audio> -d <proyecto> --model medium -l es` (nunca el `small.en` por defecto; probado: 4 % de error, solo cifras en vez de palabras), y después reemplaza `HackU`/`HACU` por «hackü» y lleva las cifras al formato del guion.

   **Videos largos (tutoriales, charlas > 3 min):** el valor está en dos capas. (a) El método que enseñan → lee `transcript.md` completo (y la descripción en `source.info.json`) y anota técnicas, prompts, skills y enlaces con timestamp. (b) Los ejemplos que muestran → ubícalos por la transcripción ("here's the result…") y por densidad de cortes, y analiza solo esos tramos: hoja de contacto a 2 fps del tramo y tiras de 12 frames en sus transiciones (`ffmpeg -ss T-0.2 -i source.mp4 -vf "scale=300:-2,tile=6x2" -frames:v 1 strip.jpg`). La ficha lleva además "Método que enseña" y "Ejemplos analizados".
2. **Mira de verdad**: `contact.jpg` primero (ritmo global), luego cada imagen de `strips/` (así se ve cómo está hecha cada transición: 8 frames seguidos revelan si es match cut, whip, morph, zoom-through…), y `cuts/` para la composición de cada plano. Los frames cada 0,5 s sirven para tipografía y movimiento dentro del plano.
3. Completa `CARD.md` (plantilla en `references/reference-card.md`): gramática con tiempos concretos, lista de planos, y qué la hace de alto nivel. Sé específico ("el texto entra por máscara vertical en 4 frames con overshoot mínimo, sale en 2"), no genérico ("animaciones fluidas"). **Mide el ease en vez de estimarlo** en los movimientos clave: `python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- npx -y hyperframes@0.10.79 measure curve source.mp4 --start <t_aparece> --end <t_sale> --roi x,y,w,h > curve-<nombre>.json` (`--start` = primer frame donde aparece el elemento; la ROI con todo el movimiento y nada más que se mueva). Anota en la ficha el ease, la duración y la escala medidos.
4. Destila 2–5 **técnicas reutilizables** y agrégalas a `TECHNIQUES.md` con este formato:
   ```
   ### Nombre corto de la técnica
   - Qué es: una línea.
   - Visto en: <slug> (t = 3.2 s)
   - Receta HyperFrames/GSAP: propiedades, eases (o resorte k/d de assets/motion.js), duraciones, orden.
   - Cuándo usarla / cuándo no.
   ```
   Si ya existe, suma la referencia y afina la receta en vez de duplicar.
5. Agrega la línea a `INDEX.md` y resume al usuario en 5–8 líneas qué aprendimos y qué técnica usaríamos primero.

Varias referencias a la vez → procésalas en paralelo con subagentes (una por referencia) y luego consolida TECHNIQUES.md tú mismo para evitar duplicados.

---

## Modo B · Producir un video de alto nivel

> **Listón vigente (nov-2026): estilo "cine".** Todo video de producto de esta skill se hace como `video_references/hacku-lanzamiento-cine-reels/` (proceso del CTO en `video_references/_palmier/`): mundo fotorreal generado con IA (personas, lugar, hora), UI real del producto superpuesta a ese mundo, titulares de 2–4 palabras, sonido generado por evento, con un dolor humano, una prueba verificable y cierre de marca. **Mismo estilo, no la misma plantilla:** estructura, presentación del lugar, transiciones y cierre cambian en cada pieza (chequeo anti-calco en `cine-pipeline.md` §1). **Lee `references/cine-pipeline.md` antes del paso 1.** El motion puro (Pulso ü, Papel cinético) queda como capa de producto dentro del spot o para piezas sin historia de cliente.

Sigue las puertas; no saltes a animar.

> **Excepción: demo de una feature o tutorial de un flujo** (solo UI real animada, sin personas): no va en estilo cine. Lee `references/demo-feature/README.md` y parte de las plantillas de Remotion (guía y plantillas privadas: solo en la copia de Ricardo, no en el repo público; si no están, usa HyperFrames con `templates/` disponibles) en `templates/`.

1. **Insumos** (además, para cine: personaje y lugar del caso real, fotos de referencia del local/producto, cifra real verificada, presupuesto de generación aprobado): sistema de marca (si es hackü: `hacku-que-es-video/brand/BRAND.md` + `copy.md` y la memoria del brand kit), duración, formatos, idiomas, voz, música, CTA. Pregunta solo lo que no puedas deducir.
2. **Referencias**: la ficha `hacku-lanzamiento-cine-reels` va siempre; elige además 1–2 fichas de la biblioteca que encajen (o ingiere las que traiga el usuario) y lee `TECHNIQUES.md`. Toma la gramática, nunca el contenido.
3. **Brief de director**: escribe `docs/brief.md` con `references/director-brief.md` como plantilla (incluye insumos a pedir, shotlist por estados y las 5 variables del prompt). Si es explicativo o microaprendizaje, usa también `references/storytelling.md` (mundo persistente, foco por luma, open loops, prueba de los 3 s). Aquí se decide el concepto, el principio de movimiento y qué técnica del catálogo va en cada plano.
4. **style_guide.md + shotlist.md** sobre la grilla de beats (si hay música, mídela con `scripts/beats.py`; si la compones, planea el tempo antes). Cada plano: tiempo, qué se ve, técnica (por nombre del catálogo), transición de salida, texto, SFX. Reglas del shotlist (motion-video-kit): ~12–15 composiciones por cada 30 s variando escala (macro → amplio → cenital → UI de cerca → tipografía de impacto); cada plano aterriza legible y sale acelerando; nombra 3 **transformaciones firma** describibles sin nombres de efecto ("la burbuja del chat se vuelve la tarjeta del reporte"); cada acción animada produce un resultado visible (causa → efecto). Pasa el shotlist por el crítico de storyboard de `references/gauntlet.md`. Muestra y espera visto bueno cuando el usuario esté en el loop.
5. **Plan de movimiento + keyframes**: escribe `docs/motion-plan.json` (`references/motion-spec.md`): física de cada capa en datos (keyframes por propiedad, eases o resortes, presets, stagger con semilla) antes de tocar GSAP. Luego stills de los planos clave → hoja de contacto → mini-crítica antes de animar todo.
6. **Construcción** con la skill `hyperframes-video-expert` / `hyperframes`. Música: `scripts/kit/music-grid.mjs` (período y fase del bombo, energía por compás) y `scripts/kit/splice-music.mjs` (empalmar por beats, hueco pre-drop) en vez de editar a mano. Antes de `lint`: `node scripts/kit/preflight.mjs`. Copia `assets/studio-CLAUDE.md` como `CLAUDE.md` del proyecto y usa `assets/motion.js`: `Motion.applyKeys` convierte el plan en tweens, y `Motion.springEase(k,d)` sirve como ease de GSAP (presets: snappy para UI, default para contenedores y cámara, heavy para tipografía grande y logos). Lee `references/hyperframes-lessons.md`: son errores reales que ya pagamos.

   **Persona recortada (titular detrás, UI que orbita):** lee `references/recorte-persona.md`. `remove-background --device coreml --quality best` sobre un tramo de 3–5 s, por `heavy.py` (~14 s de proceso por segundo de metraje); luego `scripts/recorte/prep_layers.sh`. Capas: clip original como placa → lo que va detrás → WebM con alfa, los dos all-intra. Mira la máscara sobre magenta y corre `detectar-parpadeo.py --bloques` sobre la máscara a los fps nativos: 0 = pasa, más de 4 = otro plano. No sirve con gente desenfocada detrás ni con objetos en la mano (el celular sale transparente). Ejemplo: `templates/recorte-persona/index.html`.

   **UI dentro del celular del metraje (pantalla rastreada; probada solo en clip sintético):** lee `references/pantalla-tracking.md`. Clip con pantalla verde lisa → `scripts/pantalla/track_screen.py --mode edges` (OpenCV) o `track_cotracker.py --device cpu` si la pantalla tiene textura, por `heavy.py` → `make_occluder.py` (mano delante, WebM con alfa) → `corners_to_js.py` → capa con `matrix3d` por frame (función pura de t), sangrado de 3 px, blur 0,7 px, reflejo y grano. Gates extra: `parity_regions.py` si `parity` falla solo por las capas de video, y `green_leak.py`. No imita el motion blur: solo movimientos lentos. Ejemplo: `templates/pantalla-tracking/index.html`.

   **Objeto 3D de producto con física (cae, rebota, se voltea; UI real en la pantalla):** copia `templates/three-physics/` y lee `references/three-physics.md` (tomas: celular que cae, varios cuerpos, píldora que se voltea con un golpe). La física se hornea UNA vez fuera del video (Rapier, paso fijo de 1/60 s, `npm run bake` con revisión de contacto y `npm run bake:check` byte a byte); la escena solo lee `pose(t)`. Etiquetas HTML ancladas proyectando un punto 3D por frame. Si el plano vende el material (vidrio, metal, tela, líquido), es Blender y entra como `<video>`.
7. **Gates por frame (obligatorios, con números):**
   ```bash
   python3 ~/.claude/skills/motion-studio/scripts/frame_gates.py determinism <proyecto> --at <tiempos de transición>
   python3 ~/.claude/skills/motion-studio/scripts/frame_gates.py parity <proyecto> <render.mp4> --at <mismos tiempos>
   ```
   Antes de cada render con videos adentro: `bash ~/.claude/skills/motion-studio/scripts/normalize_clips.sh <proyecto>` (deja el `start_time` de cada clip en 0; si no, salen 1–2 frames antes).
   `determinism`: escanea fuentes que no dependen solo de t y exige los mismos píxeles al llegar al mismo instante en orden directo, inverso y en una segunda corrida. `parity`: compara el MP4 con la composición (SSIM ≥ 0,97 y el frame correcto mejor que sus vecinos ±1). Si falla, no se entrega: el crítico visual no ve estos errores (en el GTM pasaron 7 rondas de gauntlet). Pega la salida en `VERIFY.md`. Suma además, por `heavy.py`:
   ```bash
   npx -y hyperframes@0.10.79 check <proyecto> --no-cache --strict   # also reads the assertions in index.motion.json
   npx -y hyperframes@0.10.79 diff <render_aprobado_anterior.mp4> <render.mp4> --worst 6   # regresiones
   ```
   `index.motion.json` junto a `index.html`: `{"assertions":[{"kind":"keepsMoving"},{"kind":"visibleDuring","selector":"#cta","fromSec":36.2,"toSec":40.3}]}` (nada congelado; el CTA y las líneas clave visibles cuando deben). `--strict` también falla por zona segura de redes verticales; si no es para TikTok/Reels/Shorts usa `--safe-zone standard`. Con persona recortada: pega también la salida de `detectar-parpadeo.py --bloques <matte24.mp4>`, y si `parity` da ~0,95 por las capas de video, repítelo a ¼ de resolución (≥ 0,989 y el frame correcto gana a sus vecinos).
8. **Bucle de crítica** (Modo C) hasta 8+ en todo. Mínimo 2 rondas. Antes del render completo, renderiza el tramo más difícil (2–4 s) y revísalo frame a frame. Los componentes nuevos (UI compleja, 3D, logo) pasan primero una ronda de crítico de componente aislado. La aprobación la da un **crítico nuevo** (subagente), no quien construyó: `references/gauntlet.md`.
9. **Versiones**: todos los formatos y idiomas desde la misma línea de tiempo (recomponer, no recortar). Verificar cada render (negros, LUFS, textos que desbordan en otro idioma).
10. **Aprender**: si inventaste o descubriste una técnica que funcionó, agrégala a `TECHNIQUES.md` (fuente: "producción propia").

Patrones de prompt que funcionaron en la tendencia: `references/prompt-patterns.md` (útil también para alimentar a la skill video-prompt-director).

---

## Modo C · Criticar un video (propio o para comparar con referencias)

1. `bash ~/.claude/skills/motion-studio/scripts/critique_sheets.sh <video.mp4> <outdir> <t1,t2,...>` con los tiempos de cada transición.
2. Mira contact, phone y cada strip (firmas de defecto en la rúbrica §5). Puntúa con `references/critique-rubric.md` (8 criterios, 1–10), caza la lista de errores conocidos y el chequeo anti piloto automático (§3b).
   Mide la sincronía: `beats.py` sobre el audio FINAL del video → `node scripts/kit/analyze-reference.mjs <video> <out> --bpm B --phase P` (criterio ±35 ms). Con voz: `scripts/kit/validate-beat-sync.mjs`.
   `report.txt` trae además los **tramos congelados** (> 0,6 s) y el loudness por segundo: compáralos con el listón medido (rúbrica §2b).
3. Escribe puntajes + 3 peores problemas con timestamp (en `docs/review_log.md` si es producción). Si hay una referencia del mismo tipo, compárala lado a lado: `python3 ~/.claude/skills/motion-studio/scripts/heavy.py -- npx -y hyperframes@0.10.79 diff ref.mp4 <render.mp4> --sbs --worst 6` (o `diff ref.mp4 <proyecto> --range a,b` sin renderizar). ¿Qué hace la referencia en ese mismo momento que nosotros no?
4. Corrige, re-renderiza lo afectado, repite.
5. **Gauntlet** (producción real): la ronda que aprueba la hace un subagente nuevo con el prompt de film completo de `references/gauntlet.md`, que solo recibe el MP4, el brief, las palabras del cliente y las fichas. Cada ronda siguiente, OTRO subagente nuevo verifica punto por punto (ARREGLADO / PARCIAL / SIGUE) y busca regresiones. Ledger con antes/después medido en `docs/review_log.md`. Audio: reglas de mezcla de SFX en la rúbrica §8 y scripts en `scripts/mvk/`.

---

## Modo D · Talking head, reels y shorts (grabación de una persona)
Usa las skills del kit en `<biblioteca>/_repos/hyperframes-student-kit/.claude/skills/` (si falta, `bash install.sh --kits`): `cut-silences` → `cut-mistakes` (solo cortes aprobados) → `video-storytelling` / `hyperframes-video-beats` → verificación; para reels, `short-form-edit` (gancho en 3 s, plan.json, validadores). Adapta a nuestras reglas: keys en archivo `.key`, transcripción en ES/PT, sin liquid glass ni HUD en hackü. Licencia: MIT / pipeline permission (conservar aviso; no usar marca AIS).

## Principios que no se negocian (y por qué)
- **Referencia antes que código**: sin referencia, el modelo cae en su default (texto centrado, degradado, todo con fade). Una ficha concreta cambia el resultado más que cualquier adjetivo.
- **Quien construye no califica**: el autor ve sus intenciones, no el render. Un crítico nuevo que solo ve píxeles y mediciones encuentra lo que la autocrítica se salta (quietas, espacio vacío).
- **Mirar los frames**: Opus lee imágenes; los videos virales se iteraron (163 llamadas y ~7 h en un corto de acuarela). Iterar es el método, no un fracaso.
- **Determinismo verificado, no supuesto**: todo es función de `(plan, t)`, así un cambio es una edición de una línea y un re-render idéntico. Se prueba con `frame_gates.py`, no se afirma.
- **Entregar con honestidad**: `VERIFY.md` separa "Funciona (probado)", "No implementado" y "Limitaciones conocidas". En "probado" va solo lo que pasó un gate o una revisión con evidencia.
- **Sonido como mitad del film**: grilla de beats medida, golpes en downbeats, motivo sonoro propio, sin whoosh/ding genéricos, sin pausas muertas.
- **Marca real**: assets, colores, fuentes y cifras reales; nunca UI o logos redibujados de memoria.
