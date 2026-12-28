# Qué le falta a motion-studio · investigación de tendencias (27-dic-2026)

Alcance: comparar la skill `motion-studio` (y su biblioteca `video_references/`) contra lo que se está haciendo y compartiendo en X y en la web en los últimos 2–3 meses (oct–dic 2026) en videos de lanzamiento y motion hechos con IA o con código.

**Cómo leer las fuentes:**
- **(abierto)**: abrí la página o el repo y leí el dato.
- **(fragmento)**: lo vi solo en el resumen del buscador; no abrí la página.
- **(sin verificar)**: no lo pude confirmar.

**X/Twitter:** las páginas de x.com devolvieron 402 y las de xcancel devolvieron 451. Todo lo que viene de X sale de fragmentos del buscador o de agregadores (doomers.ai, revid.ai, motion-hunt.com), y lo marco así.

---

## 1. Lo que la skill ya hace y lo que no (hoy)

Leí `SKILL.md`, todos los `references/` (también `demo-feature/`), la lista de `scripts/` (`kit/`, `mvk/`, `cine/`), `INDEX.md`, `QUEUE.md`, los títulos de `TECHNIQUES.md`, `_palmier/` y los README de `_repos/`.

**Puede:**
1. **Ingerir referencias.** `ref_ingest.py` baja videos de X, YouTube, IG o TikTok y saca frames cada 0,5 s, cortes (scdet), tiras de 8 frames, hoja de contacto, beats y subtítulos. Si no hay subtítulos, transcribe con faster-whisper (`transcribe.py`, ya arreglado). Así se llenan la ficha (`CARD.md`) y `TECHNIQUES.md`, que ya tiene unas 190 técnicas en 17 secciones.
2. **Motor principal: HyperFrames + GSAP**, con la versión fijada en `hyperframes@0.8.140`. Tiene `motion-plan.json` (física de cada capa escrita como datos), `motion.js` (resortes y `applyKeys`) y lecciones de errores reales.
3. **Remotion** para demos de feature y tutoriales, con plantillas propias (`demo-feature-remotion`, `demo-feature-v2`, `tutorial-operativo`) y un detector de parpadeo de texto.
4. **Three.js** solo como receta dentro de `_repos/motion-video-kit/.../three-js-patterns.md`: escena determinista, `render(t)`, capas explotadas y rótulos proyectados. Ninguna producción propia lo ha usado (en `TECHNIQUES.md` no hay ninguna técnica 3D propia).
5. **Estilo «cine» (el listón vigente).** Mundo fotorreal generado en fal: Flux o Kontext para imágenes, MiniMax H3 y Kling 2.6 para video. Encima va la UI real en HTML y un acabado único (grano, viñeta y glow). Tope duro de USD 5 por video con `fal_budget.py`.
6. **Sonido con ElevenLabs**: música con duración y eventos exactos, SFX v3 por evento, voz fija y jingle. La mezcla se mide con LUFS, la ganancia de cada SFX en su propia banda (`solve-sfx-gains.py`) y la grilla de beats (`beats.py`, `music-grid.mjs`).
7. **Gates numéricos**: `frame_gates.py determinism/parity`, `critique_sheets.sh` (tramos congelados, LUFS, negros) y el validador de sincronía con la voz.
8. **Gauntlet**: un crítico nuevo por ronda, que nunca es quien construyó, con un ledger y `VERIFY.md` (Funciona / No implementado / Limitaciones).
9. **Talking heads y reels** con las skills del student-kit (cortar silencios y errores, short-form).
10. **Versiones en otros idiomas** sobre la misma línea de tiempo (infra i18n de hackü Day).

**No puede (o no está escrito en la skill):**
11. **Recortar una persona u objeto frame a frame.** No hay paso ni script para máscaras, alfa ni rotoscopia. Las técnicas «Texto gigante detrás del sujeto» y «Persona recortada con UI orbitando» (lote Monisburst, dic-2026) ya están en el catálogo, pero su receta dice «PNG/WebM con alfa» sin explicar cómo sacarlo.
12. **Pegar la UI a una superficie que se mueve dentro del metraje** (pantalla de celular, letrero, papel). Hoy la regla es «pantallas siempre desenfocadas en el metraje y la UI se pone encima». Flota, no vive en el objeto.
13. **Objetos 3D de producto con física** (caída, rebote, choque, despiece). No hay motor de física ni forma de crear el modelo 3D de un producto real.
14. **Blender.** No aparece en ninguna parte de la skill.
15. **Una persona que habla en el mundo generado** (lip-sync). El pipeline cine dice «sin voz en off: los titulares narran», y la estructura «testimonio que se va comprobando» no tiene cómo hacerse.
16. **Herramientas nuevas de HyperFrames.** La skill no las usa: `remove-background`, `transcribe` palabra por palabra, `measure`, `diff` contra un original, `check keepsMoving/visibleDuring` y `media-treatment`. La versión fijada es de oct-2026 y npm ya va en 0.10.79 (abierto, `npm view`).

---

## 2. Qué está pasando (oct–dic 2026)

**Modelos y plataformas**
- **Claude Opus 5.6 y Sonnet 5.6 salieron el 21-dic-2026**, «mejor en visión y en conciencia espacial», con «3D Builds» en beta (modelos 3D que exportan STL, 3MF o STEP) (fragmento: [the-decoder](https://the-decoder.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-with-improved-computer-use-and-spatial-reasoning/), [MacRumors](https://www.macrumors.com/2026/12/21/anthropic-claude-opus-5-6/), [3druck](https://3druck.com/en/programs/anthropic-launches-3d-builds-claude-now-designs-parts-for-3d-potra-marcag-with-opus-5-6-09167910/)). En X circulan guías de «estudio de motion 3D con Opus 5.6 + Blender + Three.js + HyperFrames» (fragmento: [@Emberxbt](https://x.com/Emberxbt/status/2135430106822717726), [@woodxbt](https://x.com/woodxbt/status/2135151437453631831), [@m4lkxx](https://x.com/m4lkxx/article/2135324556688511312)).
- **3D hecho por Claude es el tema dominante** en el ranking de revid.ai: 15 piezas, todas con Three.js, Blender o ambos. Varias son «la máquina que se desarma» (pulpo robot, colibrí, criatura mecánica) (abierto: [revid.ai](https://www.revid.ai/claude-3d-animation)). Un post de @RezAIT00 dice «video POV fotorreal, sin cámara y sin modelo de video, hecho completo en Blender» (fragmento: [x.com/RezAIT00](https://x.com/RezAIT00/status/2135379666839933154)).
- **Lanzamiento hecho en Blender con Claude Code**: LiveReview, #2 Product of the Day en Product Hunt. Usaron mcp-for-blender, un modelo de Sketchfab, rig de Mixamo, 78 clips de mocap y una «sonda de pie» que escribió Claude para medir si el personaje flotaba (encontró 22 cm de levitación). El film dura 4 min 34 s. El render 1080p tomó 10–22 h por pasada en un laptop, así que usaron la granja gratuita SheepIt (abierto: [hexmos](https://journal.hexmos.com/product-hunt-demo-video-blender-claude-render-farm/)).
- **mcp-for-blender** (ahujasid) tiene unas 40,2k estrellas y su versión 2.7.0 trae herramientas para riggear y para renderizar en GPUs de la nube (RenderBoy) (fragmento: [repo](https://github.com/ahujasid/mcp-for-blender), [docs RenderBoy](https://www.mcp-for-blender.com/docs/integrations/renderboy)).
- **Modelos de video**: Kling 4.5 Preview salió el 14-dic con clips de 3–45 s con sonido y un «modo borrador» en 480p. En fal cuesta unos USD 0,066/s en 480p y USD 0,246/s en 1080p (fragmento, precio al 25-dic: [maverickframe](https://maverickframe.com/blog/kling-latest-version/), [insertfuture](https://insertfuture.com/en/article/kling-4-5-preview-what-it-is-price-how-to-use)). Seedance 2.5 en fal cuesta unos USD 0,47/s en 720p (fragmento: [dev.to](https://dev.to/sunsiyuan/seedance-25-api-cost-per-second-on-seven-platforms-december-2026-a02)). Higgsfield lanzó Seedance 2.6 el 18-dic (fragmento: [higgsfield](https://higgsfield.ai/blog/seedance-2-6-on-higgsfield)).
- **ElevenLabs** (abierto: [releasebot](https://releasebot.io/updates/eleven-labs)): **Lipsync API** (`eleven_lipsync_v1`) el 21-dic, que ajusta la boca de quien habla en un video a otro audio (hasta 60 min en 1080p). También Dubbing v2.5 y Voice Design v4. No salió música nueva en diciembre: la última es Music v2.5 (fragmento: [elevenlabs](https://elevenlabs.io/blog/music-v2-5-model)).

**Motores de video por código**
- **HyperFrames 0.10.x** (abierto: [docs CLI](https://github.com/heygen-com/hyperframes/blob/main/docs/packages/cli.mdx), [v0.10.58](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.58), [changelog](https://hyperframes.heygen.com/changelog)):
  - `remove-background`: recorte local de personas con `u2net_human_seg`, salida WebM con alfa. Existe desde v0.4.44 (mayo 2026), así que ya viene en nuestra 0.8.140. Desde v0.10.58 (20-dic) agrega `--background-output`, una placa de fondo con el hueco del sujeto para poner texto detrás.
  - `transcribe` con tiempos por palabra.
  - `measure curve`: saca de un video de referencia la duración, el overshoot y «el ease de GSAP más cercano».
  - `measure hands/face`: dónde está la mano o la cara.
  - `diff`: compara nuestro render con el original frame a frame (SSIM, cortes que faltan o sobran, desfase del audio).
  - `check keepsMoving / visibleDuring`.
  - `media-treatment`: gradación de color.
  - HeyGen publicó el código de sus 15 videos de lanzamiento en HyperFrames, con licencia Apache-2.0 para el código (abierto: [hyperframes-launches](https://github.com/heygen-com/hyperframes-launches)).
- **Remotion** tiene skills oficiales para agentes, actualizadas el 14-dic (fragmento: [getkeyframes](https://getkeyframes.com/blogs/guides/remotion-skills)).
- **Bloodshot** (es lo que mencionaste). **Sí existe**: es un «estudio de cine hecho en código» de Anomaly, el equipo de OpenCode, publicado el 25-dic-2026 con licencia MIT y versión 0.1.0 (abierto: [repo anomalyco/bloodshot](https://github.com/anomalyco/bloodshot), [substack](https://aiyoucanuse.substack.com/p/bloodshot-write-a-film-in-code-not)).
  - Junta en un solo lenguaje («Blood») modelado 3D, path tracing, simulación (fluidos, partículas, pelo), rig, tipografía cinética, máscaras y mattes, tracking planar y por puntos, edición multipista, sonido sincronizado a beats y exportación H.264, ProRes o EXR.
  - Cada film compila a un binario de unos 5 MB, y cada frame se renderiza aparte con salida determinista.
  - Corre en macOS arm64 y Linux. «Sin compatibilidad hacia atrás antes de 1.0» y, según la prensa, «solo dos films de arranque» (fragmento: [dailylaunch](https://dailylaunch.org/p/bloodshot)). Video: [YouTube](https://www.youtube.com/watch?v=k6aA_iAbBag) (sin ver).

**Efectos que se volvieron tendencia con Claude Code**
- **Texto detrás de la persona y efectos que siguen la cara**:
  - `claude-video-effects`: 56 efectos, MediaPipe Selfie Segmenter + OpenCV YuNet, licencia PolyForm Shield (prohíbe revenderlo), más de 1.800 estrellas (abierto: [repo](https://github.com/Vibha-Ramprakash/claude-video-effects)).
  - `effectswithclaude` (fragmento: [repo](https://github.com/rogelioserrano11/effectswithclaude)).
  - `text-behind-subject` con SAM2 (fragmento: [repo](https://github.com/cloofsiu/text-behind-subject)).
- **Recorte de calidad**: SAM 2 en fal (`fal-ai/sam2/video`, fragmento: [fal](https://fal.ai/models/fal-ai/sam2/video)) y MatAnyone 2, «pelo hebra a hebra», abierto desde marzo 2026 (fragmento: [proyecto](https://pq-yang.github.io/projects/MatAnyone2/)).
- **Reemplazo de pantalla con tracking**: CoTracker3 + homografía + SAM 2.1 + MatAnyone 2 en el repo VFX-Tracker, solo para Windows (fragmento: [repo](https://github.com/monanchen1-ctrl/VFX-Tracker)).
- **Paquetes de estilos**:
  - `lemo-opuscar`: 99 estilos de film en código (Canvas, WebGL, Three.js), con categorías 3D (producto de vidrio, dioramas) y física (blobs, partículas). MIT, unas 33,9k estrellas (abierto: [repo](https://github.com/lemomo-ai/lemo-opuscar)).
  - Lista de repos recomendados: react-three-rapier (física) y react-postprocessing (abierto: [JQ Visions](https://visions.joaoqueiros.com/blog/ai-motion-graphics-github-repos-claude-threejs-blender/)).
- **MCP de apps de motion**: After Effects tiene varios servidores comunitarios. Adobe mostró «Adobe MCP for Claude» para inicios de 2027. Cavalry 2.8 y Rive tienen MCP local (fragmento: [getkeyframes](https://getkeyframes.com/blogs/guides/claude-after-effects), [better-design](https://better-design.com/blog/motion-graphics-software)).

---

## 3. Brechas (de mayor a menor prioridad)

### Brecha 1 · Recorte de persona u objeto por frame (texto detrás, UI que orbita, sujeto que sale del marco) · **ALTA**
- **Qué es:** sacar el sujeto con alfa en cada frame para meter capas entre él y el fondo.
- **Dónde se ve:**
  - Nuestras propias referencias nuevas: `x-monisburst-501574` (20,0–22,0 s, «Manage» detrás de la chica), `x-monisburst-473310` (1,70–4,03 s, persona recortada con 4 tarjetas) y `x-monisburst-466789` (21,2 s, la mujer sale del monitor).
  - En la web: los repos de efectos de Claude Code citados arriba.
- **Por qué importa:** en estilo cine, el personaje generado (el cocinero, la enfermera) puede tener el titular de 2–4 palabras **detrás** y la UI rodeándolo. Hoy la UI tapa a la persona o va con el fondo desenfocado. Además, este es el gesto más repetido en las referencias «no AI slop» que elegiste.
- **Cómo agregarlo:**
  1. Paso 1, gratis y local: `npx hyperframes remove-background clip.mp4 -o sujeto.webm` (ya está en nuestra 0.8.140). Para la placa con hueco hace falta ≥ 0.10.58, pero se puede reemplazar poniendo el clip original debajo.
  2. Paso 2, para objetos (el celular, la taza) o pelo sobre fondo con mucho detalle, donde la guía de HyperFrames dice que el modelo libre falla: SAM 2 en fal (`fal-ai/sam2/video`; un tercero dice que cuesta ~USD 0,01–0,05 por clip, **sin verificar**) y, si el pelo se ve mal, MatAnyone 2.
  3. Agregar al pipeline cine un gate de «borde que parpadea», con `detectar-parpadeo.py --bloques` sobre la máscara.
- **Esfuerzo y costo:** bajo, unas horas de receta y script. Gratis en local, céntimos en fal.
- **¿Determinista?** El recorte se hace una vez y queda como archivo. Después es tan determinista como cualquier `<video>` (con la regla de recodificar todo intra).

### Brecha 2 · Actualizar HyperFrames y usar sus herramientas de verificación y copia · **ALTA**
- **Qué es:** subir de 0.8.140 a 0.10.x y conectar a la skill:
  - `diff original.mp4 render.mp4 --sbs` para el «tal cual» de las referencias (regla 1 de `demo-feature-v2.md`).
  - `measure curve` para sacar el ease real de la referencia y escribirlo en `motion-plan.json`.
  - `check keepsMoving` y `visibleDuring` como gates de tramos congelados y de elementos que desaparecen.
  - `transcribe` palabra por palabra para el karaoke y las anclas de voz.
  - `measure hands` para anclar chips al dedo.
- **Dónde se ve:** las 3 últimas campañas de HyperFrames en X: Hyper Effects, 2-dic, 476k vistas ([post](https://x.com/HyperFrames_/status/2128183062358028359)); Auto-Edits, 9-dic, 848k ([post](https://x.com/HyperFrames_/status/2130734015976276188)); SOTA Agentic Video, 30-nov, 1,5M (todo vía [doomers.ai](https://doomers.ai/launches/hyperframes-auto-edits), abierto).
- **Por qué importa:** hoy medimos a mano lo que el motor ya mide, y el crítico visual se salta cosas.
- **Cómo agregarlo:** probar 0.10.79 en un proyecto viejo (lint, un render corto y `frame_gates`) antes de cambiar el `HF_PKG` fijado. Una vez 0.8.143 salió rota, así que se prueba primero. Después, sumar los comandos a los pasos 7 y 8 del Modo B y al Modo A.
- **Esfuerzo y costo:** bajo-medio (un día de pruebas), gratis.
- **Riesgo:** algunas funciones (`reverse`, `auto`, render en la nube) usan servicios de HeyGen con cuenta. Las de `measure`, `diff` y `check` son locales según la doc.

### Brecha 3 · UI pegada a una superficie del metraje (reemplazo de pantalla con tracking) · **ALTA**
> **27-dic: hecha en laboratorio, falta un clip real** (`motion-studio/references/pantalla-tracking.md`). Correcciones: CoTracker en Mac va por CPU y por tramos (en MPS revienta la memoria); con pantalla verde la mano sale del chroma key y no hace falta SAM 2.
- **Qué es:** seguir las 4 esquinas de la pantalla del celular (o de un letrero o un papel) en el clip generado y pegar ahí la UI real en HTML con perspectiva. Si la mano tapa la pantalla, la mano queda delante.
- **Dónde se ve:** es la técnica de compositores (Autograph 2027.1, tracking planar de Filmora y Resolve, fragmento: [digitalproduction](https://digitalproduction.com/2026/12/09/autograph-2027-1-planar-tracking-filament/)). El repo VFX-Tracker lo automatiza con IA (fragmento). Bloodshot trae tracking planar y por puntos de serie (abierto).
- **Por qué importa:** el listón cine exige «cada pantalla de producto tiene persona o lugar detrás». Hoy la UI flota delante. Si la UI vive **dentro** del celular del personaje, la prueba se vuelve creíble. También abre «el objeto del plano se vuelve el primer elemento de la UI», una de las transiciones que pide `cine-pipeline.md` §1.
- **Cómo agregarlo:**
  1. Generar el clip con la pantalla en verde liso o negro («screen showing solid green», **sin verificar** que los modelos lo respeten).
  2. Seguir las 4 esquinas con CoTracker3 (Meta, abierto; corre en Mac por CPU o MPS, **sin verificar** la velocidad).
  3. Guardar un JSON de esquinas por frame.
  4. En HyperFrames, aplicar `matrix3d` a la capa de UI como función de t.
  5. Sacar la máscara de la mano con SAM 2 o `remove-background` (brecha 1).
- **Esfuerzo y costo:** medio (2–3 días con el script). Gratis en local.
- **¿Determinista?** Sí, después del tracking: son datos.

### Brecha 4 · Objetos 3D de producto con física (Three.js + física precalculada) · **MEDIA-ALTA**
- **Qué es:** un objeto físico (el celular, un certificado, una caja, la ü de la marca, un producto del cliente) que cae, rebota, se desarma o se arma, con sombras y luz de estudio, y la UI de HTML anclada a sus puntos.
- **Dónde se ve:** el ranking de 3D de Claude («robot que se desarma»: [@0x_fokki](https://x.com/0x_fokki/status/2116289885870981296), [@elvar_official](https://x.com/elvar_official/status/2116192984299344372), [@Nyxera0x](https://x.com/Nyxera0x/status/2116936449442357694); abierto vía revid.ai, posts sin ver). El teclado de @heydevin en motion-hunt (abierto: [motion-hunt](https://motion-hunt.com/), sin URL del post). Las categorías «producto de vidrio» y «física» de lemo-opuscar.
- **Por qué importa:** cuando la historia es de un cliente con producto físico (un proyecto cine propio, Nihlo, una marca de bebidas, Dongfeng), un objeto 3D real se ve más premium que un plano generado barato y no gasta presupuesto de fal.
- **Cómo agregarlo:**
  1. Modelo: si hay foto del producto, imagen a 3D en fal (TRELLIS 2 unos USD 0,25–0,35, Hunyuan3D v3 unos USD 0,23–0,45 por modelo, fragmento: [stlgenie](https://stlgenie.com/guides/ai-3d-generator-cost/)). Si es genérico, se modela en código o se usa «3D Builds» de Claude (exporta STL, 3MF o STEP; **sin verificar** que sirva para render).
  2. Física: Rapier (`@dimforge/rapier3d`, modo determinista) **simulado una sola vez fuera del render**, con paso fijo de 1/60, guardando la posición y rotación por frame en JSON. La escena Three.js solo lee `pose(t)` desde ese JSON (el contrato de `three-js-patterns.md`). Nunca se simula durante el seek.
  3. Copiar `three-js-patterns.md` y `product-hero-realism.md` del motion-video-kit a `references/` de la skill y agregar una plantilla `templates/three-physics/`.
- **Esfuerzo y costo:** medio (2–4 días para la primera plantilla). USD 0–0,50 por objeto.
- **¿Determinista?** Sí, con la física precalculada.

### Brecha 5 · Carril Blender headless para el plano héroe fotorreal (frente a Three.js) · **MEDIA**
Ver la comparación en la sección 4.
- **Qué es:** usar Blender (Cycles, simulación de cuerpos rígidos, telas y fluidos, rig de Mixamo) solo para 1–3 planos héroe de 2–5 s. Se renderiza a una secuencia PNG o ProRes 4444 con alfa y se monta en HyperFrames como `<video>`.
- **Dónde se ve:** LiveReview (abierto), el «POV fotorreal hecho en Blender» de @RezAIT00 (fragmento), las guías «Opus 5.6 + Blender» en X (fragmento) y el entrenamiento de Opus 5.6 en 3D (fragmento).
- **Cómo agregarlo:**
  1. `brew install --cask blender`.
  2. Scripts `bpy` en el repo del proyecto, con el `.blend` como resultado de la compilación (la lección de LiveReview), y `blender -b escena.blend -a`.
  3. mcp-for-blender solo para explorar (mirar el viewport). La fuente de verdad es el script versionado.
  4. Gate propio de «sonda de pie» o de contacto (que nada flote ni atraviese).
- **Costo:** gratis en local, pero lento. Renderizar en la nube (RenderBoy) cuesta, y **sin verificar** cuánto.
- **¿Determinista?** Casi: Cycles con semilla fija repite el ruido, pero el denoiser puede variar entre máquinas (**sin verificar**). Como el render se monta como clip ya hecho, nuestros gates siguen aplicando sobre el MP4.

### Brecha 6 · La persona del mundo generado habla (lip-sync) · **MEDIA**
- **Qué es:** el personaje dice una frase real del caso con labios sincronizados (testimonio, «antes no sabía…»).
- **Dónde se ve:** ElevenLabs Lipsync API, 21-dic (abierto vía releasebot). Kling 4.5 y Seedance generan clips «con sonido y diálogo» (fragmento). En motion-hunt hay spots con voz de ElevenLabs o Gemini TTS (abierto).
- **Por qué importa:** `cine-pipeline.md` §1 lista «testimonio que se va comprobando» y «una frase final del personaje» como variables, pero no hay cómo hacerlas. Ya tenemos la key de ElevenLabs y la voz fija.
- **Cómo agregarlo:** un clip generado (sin habla) → voz ElevenLabs → `eleven_lipsync_v1` → `measure sync` de HyperFrames para comprobar el desfase boca-voz.
- **Costo:** **sin verificar**, falta el precio por minuto de Lipsync.
- **¿Determinista?** No, es generativo. Se hace una vez y queda como clip.

### Brecha 7 · Prueba de modelos nueva (dic-2026) y borradores baratos · **MEDIA**
- **Qué es:** la tabla de modelos de `cine-pipeline.md` §2b es del 15-nov. Desde entonces salieron Kling 4.5 Preview (con modo borrador 480p a unos USD 0,066/s ≈ USD 0,33 por 5 s, fragmento) y Seedance 2.6 en Higgsfield, y fal tiene Seedance 2.5 Flash (fragmento: [fal learn](https://fal.ai/learn/devs/seedance-2-5-flash-vs-seedance-2-5)).
- **Por qué importa:** el tope es USD 5 por video. Un borrador de movimiento antes del clip final evitaría las repeticiones, que en el proyecto cine fueron 4 clips rehechos.
- **Cómo agregarlo:** volver a correr `_bakeoff_modelos/bakeoff.py` con 2–3 modelos nuevos (unos USD 1–2, con tu OK) y actualizar la tabla con el saldo medido en `GET /v1/account/billing`, nunca con el precio de lista.

### Brecha 8 · Sonido que sale del propio video (foley automático) · **BAJA-MEDIA**
- **Qué es:** un modelo que mira el clip y genera el sonido sincronizado (aceite, pasos, puerta).
- **Dónde se ve:** MMAudio v2 en fal. **Ojo: pesos no comerciales** (fragmento: [eachlabs](https://www.eachlabs.ai/blog/mmaudio-sound-for-silent-ai-video)). HunyuanVideo-Foley y Foley-Omni (fragmento). Kling 4.5 y Seedance traen audio nativo.
- **Por qué es baja:** ya diseñamos el sonido por evento con ElevenLabs SFX v3 y está medido. La licencia de MMAudio lo descarta para clientes. Solo valdría como «ambiente de base» bajo nuestros SFX.

### Para observar (no agregar todavía)
- **Bloodshot.** Es lo más cercano a nuestra filosofía (todo es función de t, determinista, 3D + tracking + edición en un solo lugar). Está en v0.1.0, sin compatibilidad y con dos films de ejemplo. Recomiendo probarlo con un plano 3D de 5 s cuando pase a 0.2 o 0.3, y no reemplazar HyperFrames.
- **Mundos de Gaussian splats** (World Labs Marble + Spark con Three.js) para cámaras imposibles dentro de un lugar real (fragmento: [World Labs](https://x.com/theworldlabs/status/2064749936907075638); el post es anterior, de mediados de 2026). Costo sin verificar.
- **Reiluminar metraje** (Runway Aleph 2, que ya usó el CTO; Beeble SwitchLight 3) para igualar la luz entre clips (fragmento: [cined](https://www.cined.com/runway-aleph-ai-edits-real-footage-with-camera-angles-object-removal-and-relighting/), [beeble](https://beeble.ai/research)). Hoy el «acabado único» cubre esto en buena parte.
- **MCP de After Effects, Cavalry y Rive**: no los necesitamos (todo en código), y Adobe MCP llega en 2027 (fragmento).

---

## 4. Blender frente a Three.js (el que ya tenemos)

| | Three.js (dentro de HyperFrames) | Blender headless |
|---|---|---|
| Encaje con nuestro motor | Total: canvas en la composición, `render(t)` por seek, rótulos HTML anclados a puntos 3D (`anchors(t)`) | Fuera del motor: se renderiza aparte y entra como clip |
| Determinismo | Sí, con física precalculada y sin reloj propio | Casi (semilla fija; el denoiser puede variar, sin verificar). Los gates se corren sobre el MP4 final |
| Realismo | Bueno con PBR, un HDRI y postprocesado. El kit avisa: colores corridos por ACES, aspecto de juguete | Fotorreal (path tracing), telas, fluidos, rig y mocap |
| Velocidad de iteración | Segundos por frame; se critica igual que el resto | Minutos por frame. LiveReview: 10–22 h por film 1080p en un laptop (abierto) |
| Costo | Gratis | Gratis en local, lento. Granja en la nube con costo sin verificar |
| UI real encima | Nativo (HTML sobre el canvas, mismos píxeles) | Hay que componer después, sin anclas automáticas (salvo exportar las posiciones de cámara) |
| Lo que muestran las tendencias | La mayoría de las piezas 3D de Claude del ranking de revid | Las piezas más «wow» (POV fotorreal, personajes con rig) |

**Recomendación:** Three.js es el carril por defecto para 3D de producto y de UI (brecha 4), porque cumple el contrato de determinismo y de UI real. Blender queda como carril opcional para 1–3 planos héroe fotorreales o con simulación compleja (brecha 5), y siempre entra como clip ya renderizado. Bloodshot, en observación.

---

## 5. Cola de referencias nuevas (para el Modo A)

| # | URL | Qué es | Por qué ingerirla |
|---|---|---|---|
| 1 | https://github.com/heygen-com/hyperframes-launches (`claude-paper-launch/`, `texture-launch-video/`, `vfx-heygen-combined/`) | Código fuente Apache-2.0 de 15 videos de lanzamiento de HeyGen | No solo se ve el video: se lee la receta exacta en nuestro motor (abierto) |
| 2 | https://x.com/HyperFrames_/status/2128183062358028359 | Lanzamiento Hyper Effects, 2-dic, 51 s, 476k vistas | Efectos «virales» reconstruidos sobre metraje: recortes, seguimiento de cara (abierto vía doomers) |
| 3 | https://x.com/HyperFrames_/status/2130734015976276188 | Lanzamiento Auto-Edits, 9-dic, 49 s, 848k | Lanzamiento de producto de video contado sin prompt; mucho guardado (abierto vía doomers) |
| 4 | https://x.com/higgsfield/status/2135119059611988100 | Higgsfield × Opus 5.6 para Meta Ads, 21-dic, 71 s, 2,2M | Promo de producto de IA con anuncios generados: competencia directa del estilo cine (abierto vía doomers) |
| 5 | https://x.com/RezAIT00/status/2135379666839933154 | «POV fotorreal hecho en Blender, sin modelo de video» | Calibrar el carril Blender frente a los clips de fal (fragmento) |
| 6 | https://x.com/0x_fokki/status/2116289885870981296 | Pulpo robot que se desarma (Three.js), 681k | Despiece 3D: receta para «producto que se abre» (vía revid) |
| 7 | https://x.com/Nyxera0x/status/2116936449442357694 | Colibrí mecánico que se desarma (Three.js) | Mismo gesto con otro material; comparar materiales y luz (vía revid) |
| 8 | https://x.com/elvar_official/status/2118697979607437530 | Pulpo robot de vidrio desarmado (Three.js) | Material de vidrio: la categoría «producto de vidrio» (vía revid) |
| 9 | https://x.com/MengTo/status/2119103146974957675 | Oficina en casa recreada de noche (Three.js) | Un lugar real recreado en 3D: alternativa al plano aéreo para «presentar el lugar» (vía revid) |
| 10 | https://x.com/0chob/status/2130723847787712981 | Mismo prompt «superauto en Navidad» en Three.js, comparando modelos | Calibra cuánto rinde Three.js en realismo con el mismo prompt (fragmento) |
| 11 | https://www.youtube.com/watch?v=k6aA_iAbBag | Video de Bloodshot | Ver qué logra de verdad antes de decidir (fragmento) |
| 12 | https://journal.hexmos.com/product-hunt-demo-video-blender-claude-render-farm/ (el video está en su página de Product Hunt) | Lanzamiento de LiveReview en Blender | Método: escena como script, sonda de pie como gate, granja de render (abierto) |
| 13 | https://x.com/Emberxbt/status/2135430106822717726 | «Opus 5.6 + Blender: curso completo (8 builds, todos los prompts)» | Prompts concretos para el carril Blender (fragmento) |
| 14 | https://github.com/Vibha-Ramprakash/claude-video-effects | 56 efectos para talking heads (texto detrás, órbita) | Inventario de efectos con recorte y cara. Licencia PolyForm Shield: copiar la idea, no el código (abierto) |

Además (sin URL de post): en [motion-hunt.com](https://motion-hunt.com/) (abierto) están el teclado mecánico de @heydevin (Blender + ElevenLabs) y el explicativo en Three.js de Uptimepage de @kevindatas. Vale buscar sus posts.

---

## 6. Plan sugerido (orden)
1. Brecha 2: probar HyperFrames 0.10.79 y sumar `diff`, `measure curve` y `check`. Es lo más barato y desbloquea la 1.
2. Brecha 1: receta de recorte (`remove-background`, y SAM 2 si falla) + gate de borde, probada en un plano de un proyecto cine propio.
3. Brecha 3: script de tracking de 4 esquinas → `matrix3d`.
4. Brecha 4: plantilla Three.js con física precalculada + imagen a 3D.
5. Brechas 6 y 7 cuando haya pieza cine con testimonio o se renueve la prueba de modelos (con presupuesto aprobado).
6. Brecha 5 y Bloodshot: piloto de un plano cuando un cliente lo justifique.
