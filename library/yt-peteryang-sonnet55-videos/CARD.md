# Ficha · yt-peteryang-sonnet55-videos

- **Fuente:** YouTube · Peter Yang, "Sonnet 5.5 is Here! It's Insane at Making Videos (7 Incredible Examples)"
- **Duración / formato:** 1355 s (22:35) · 16:9 1920×1080 a 30 fps · tutorial (talking head + grabación de pantalla de Claude Code) con 7 videos de ejemplo hechos con Sonnet 5.5
- **Cortes detectados:** 141 en todo el video (scdet umbral 8 sobre 320 px, en `cuts_scdet.txt`). Casi todos caen en los ejemplos: en el reel (ej. 1) entre 9 s y 16 s hay un corte cada ~0,5 s; en el tutorial hablado el plano medio pasa de 20 s
- **Ingerido:** `contact.jpg` (1 cuadro cada 10 s de todo el video), `examples/ex_1..7_contact.jpg` (2 fps por ejemplo), `strips/ex_N_tMMSS.jpg` (12 cuadros consecutivos a 30 fps, numerados 0–11), `cuts_scdet.txt`, `transcript.md`

## En una línea
Siete videos hechos en código (y uno con modelo de video) que muestran el techo actual del "prompt → video": el nivel sale de tres cosas. Cada escena tiene **un solo mecanismo gráfico propio** (máscara, iris, halftone, metaball, trazo), las transiciones **nacen de un elemento que ya está en pantalla** (un punto que crece, el ojo de la mascota, un círculo rojo) y todo va **cortado al beat**. El método: referencia concreta + brand kit + iterar con feedback y pedirle "hazlo aún mejor / sé creativo, olvida la plantilla".

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Ej. 1: la tipografía cambia cada 0,5 s exacto (00:09,3 GUESS → 10,0 WHAT?? → 10,5 I CAN → 11,0 make → 11,5 VIDEOS → 12,0 NOW.), o sea sobre negras a ~120 bpm. Después alterna escenas de 1,5–2 s (toro 3D, dashboard, metaball) y cierra con un hold de logo de **6 s** (00:29–00:35). Ej. 7 (anime): 6 planos de ~4–5 s, cortes secos sobre los acentos de la canción. Ej. 6: una escena por verso (~2 s) y el texto entra palabra por palabra al ritmo de la letra. |
| Transiciones | **Máscara-banda** (ej. 1, 00:09,3: una línea naranja de 2 px se abre en vertical hasta ser una banda en 2 cuadros; GUESS sube desde abajo con motion blur en 6 cuadros y se asienta en el 8). **Iris desde un punto** (00:14,2: un punto negro sobre "LIGHTNING" crece hasta tapar el cuadro en 4 cuadros y detrás ya está la escena siguiente). **Bloques rectangulares** tipo pixel-sort (00:18,2: barras crema verticales de alturas distintas tapan el toro en ~6 cuadros). **Rayo de luz/light-leak** (00:22,2: un haz desde arriba barre y deja una escena negra con SONNET encendiéndose). **Zoom-through al ojo** (ej. 2: en el ojo-ventana de la mascota ya se ve la época siguiente; la cámara entra por él). **Punto rojo → pantalla** (ej. 4, 10:51). **Barras de color escalonadas** (ej. 6, 15:21: rojo → amarillo → turquesa entran de derecha a izquierda, desfasadas ~2 cuadros, y tapan todo en ~9 cuadros). |
| Cámara | Ej. 2: push-in exponencial hacia la mascota (6 cuadros, de ~0,3× a llenar el cuadro) que termina dentro del ojo. Ej. 5: punch-in al talking head (~1,0 → 1,15) al entrar cada gráfico. Ej. 7: movimiento de cámara generado por el modelo de video (deriva lenta, dolly-in al ojo con lágrima, 19:07). Ej. 1: el toro 3D rota de forma continua con perspectiva real (wireframe). |
| Easing / física | Entradas rápidas con motion blur y asentamiento sin rebote (GUESS: 6 cuadros de entrada + 2 de settle, tipo expo.out). Los sellos/stickers llegan con overshoot ("SHIP IT" en 15:37: entra grande y translúcido y se asienta a escala 1 en ~3 cuadros, con leve rotación). Los contadores se cortan cuadro a cuadro (ej. 5: 1→10 un dígito por cuadro, 13:28,8). Los trazos a mano se dibujan en tiempo lineal, ~10–12 cuadros por elipse. |
| Tipografía | Ej. 1: grotesca pesada condensada en mayúsculas (tipo Druk/Anton) mezclada con serif itálica para contraste ("make" en 11,0). Logo final con trazos verticales que se unen letra a letra en ~6 cuadros. Ej. 3 y 4: serif editorial (Crimson Pro) en caja baja, con la palabra clave en itálica o encerrada en elipse roja. Ej. 5: números naranjas condensados gigantes ("10", "$1M", "5:30") más etiquetas pequeñas en serif itálica ("years", "after work"). Ej. 6: palabras en cápsulas con contorno negro y color de relleno por palabra, estilo cómic/sticker. Ej. 2: caption manuscrita ("the potra-marcag press", "from stone to AGI.") que se escribe letra a letra. |
| Composición | Ej. 1: palabra centrada ocupando ~60 % del ancho más **HUD permanente** (timecode arriba, "SONNET 5.5 — MADE IN CODE", esquinas, barra de progreso abajo), que da la sensación de "máquina que renderiza" y une escenas muy distintas. Ej. 3: layout en dos columnas (texto a la izquierda y tarjeta UI o ilustración a la derecha). Ej. 5: el gráfico ocupa el tercio libre junto a la cabeza, a veces detrás de ella (recorte del sujeto). Ej. 2 y 6: personaje centrado abajo sobre un escenario plano por capas, con UI de progreso (puntos de capítulos) abajo en el ej. 2. |
| Color / textura | Ej. 1: cada palabra con su propio fondo plano de alta saturación (naranja #FF4F1F, azul eléctrico, crema, amarillo, negro), acentos lima/cian y aberración cromática RGB en "WHAT??" y "LIGHTNING". Ej. 3: papel crema con grano más rojo carmesí de marca, cierre en marrón casi negro. Ej. 4: crema ↔ negro-rojo profundo ↔ rojo pleno (3 estados de color, uno por acto). Ej. 6: paleta pastel saturada (rosa, turquesa, lila, amarillo), rayos radiales de fondo y contorno negro grueso. Ej. 7: anime cálido con bloom fuerte (fuego naranja sobre violeta). |
| Sonido | Ej. 1–3, 6: Claude generó música y SFX desde código (ej. 2) o eligió entre 3 pistas que buscó (ej. 3: "he found three different options"), y sincronizó la animación con la música. Ej. 4: VO británica con el motor Kokoro. Ej. 7: canción hecha en Suno con letra escrita junto a Claude ("Stars are falling, catch the light…"), cortes sobre la canción. |

## Planos (lista) — ej. 1, el reel de motion graphics (00:08,5–00:35)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 08,5 | Negro, línea fina naranja con "loading" | pre-roll HUD | la línea se abre en banda |
| 2 | 09,3 | GUESS negro sobre banda naranja | máscara-banda vertical y texto que sube con blur | corte seco |
| 3 | 10,0 | WHAT?? sobre azul | glitch con desplazamiento RGB | corte |
| 4 | 10,5 | I CAN negro sobre crema (punto naranja en la A) | tipografía estática, micro-acento de color | corte |
| 5 | 11,0 | "make" serif itálica sobre naranja | contraste de familia | corte |
| 6 | 11,5 | VIDEOS blanco sobre negro | — | corte |
| 7 | 12,0 | NOW. sobre amarillo con esfera de reloj detrás | objeto gráfico de apoyo | corte |
| 8 | 12,5–14,2 | LIGHTNING → + FAST lima, rayos | build en 2 tiempos, aberración | **iris desde un punto negro (4 cuadros)** |
| 9 | 14,5–16 | AND YOU / DON'T EVEN / NEED en caja | halftone de puntos que crece radial; los puntos se vuelven cuadrados y luego rombos rojo/azul, uno por palabra | corte |
| 10 | 16,0 | OPUS tachado por líneas horizontales | líneas cinéticas | corte |
| 11 | 16,5–18,2 | Toro-nudo 3D wireframe rojo/azul girando | 3D en código | **bloques rectangulares (6 cuadros)** |
| 12 | 18,5–20 | Dashboard UI: barras y contador 0 → 28.470 | count-up + UI kit | naranja plano |
| 13 | 20,5–22,2 | Metaball/heatmap y "30% FASTER THAN SONNET 5" | blobs orgánicos | **haz de luz / light-leak** |
| 14 | 22,5–24,5 | SONNET en outline y relleno encendido, luego 5.5 | glow, profundidad | ondas |
| 15 | 24,5–26,3 | Cintas de onda (líneas paralelas) azul/rojo | campo de líneas | barra lima diagonal |
| 16 | 26,5–28,3 | SHAPE / DEPTH / FLOW / TIME (0,5 s c/u) | un ícono-concepto por palabra (cuadrado, túnel, senos, reloj) | corte |
| 17 | 28,5–35 | Logo SONNET 5.5 más asterisco y "Let's make something move." | trazos verticales que se unen (6 cuadros), luego pastilla naranja arriba | hold de 6 s |

## Técnicas reutilizables → TECHNIQUES.md
- **Portal en el ojo (zoom-through a la escena siguiente)**: la escena B se ve dentro de un elemento de A (el ojo o una ventana) y un push-in expo lo lleva a pantalla completa (ej. 2).
- **Iris desde un punto que ya estaba**: un punto de la composición crece y tapa el cuadro en 4 cuadros; la escena B aparece detrás (ej. 1, 00:14; ej. 4, 10:51).
- **Máscara-banda y texto con blur**: una línea se abre en banda y la palabra sube dentro con motion blur (ej. 1, 00:09).
- **Trazo a mano sobre la palabra clave**: elipse o tachado rojo dibujado con stroke-dashoffset en 10–12 cuadros (ej. 3, ej. 4).
- **Barras de color escalonadas**: 3 franjas de colores de la paleta barren desfasadas 2 cuadros (ej. 6).
- **HUD de render permanente**: timecode, esquinas y barra de progreso fijos que unifican un reel ecléctico (ej. 1).
- **Contador cuadro a cuadro detrás del sujeto**: número gigante naranja que cambia un dígito por cuadro, en el hueco junto al talking head (ej. 5).

## Lo que la hace de alto nivel (y cómo lo mediríamos)
1. **Una idea gráfica por escena y ninguna repetida**: en 20 s el ej. 1 usa ~12 mecanismos distintos (máscara, glitch, iris, halftone, 3D, UI, metaball, light-leak, outline-glow, ondas, íconos, stroke-build). Medida: contar mecanismos distintos por cada 10 s (objetivo ≥ 4).
2. **Transiciones motivadas**: el elemento que tapa el cuadro ya estaba en la escena (punto, ojo, círculo rojo). Medida: % de transiciones que nacen de un objeto en pantalla (objetivo ≥ 50 %).
3. **Corte al beat**: cambios cada 0,5 s exactos en la sección rápida. Medida: desviación de cada corte respecto al beat ≤ 2 cuadros.
4. **Contraste de ritmo**: ráfaga de 0,5 s seguida de un hold de logo de 6 s. Medida: que exista al menos una respiración de ≥ 3 s tras cada ráfaga.
5. **Sistema tipográfico de 2 familias** (grotesca pesada + serif itálica), con color por palabra. Medida: no más de 2 familias y un solo color de acento por escena.
6. **Textura de producción**: HUD, grano de papel, aberración RGB, bloom. Medida: que ningún cuadro sea un fondo plano sin capa de textura o chrome.

---

## Método que enseña (con timestamps)

**Idea central:** Sonnet 5.5 (y Opus 5.5) escriben el video como código: HTML/Canvas/JS a mano o con HyperFrames. Sonnet sale más barato y es eficiente en tokens: "even if you're on the $20 plan… you can make at least a few of these clips" (19:49).

**Flujo por tipo de video**
1. **Reel de motion "desde cero"** (02:22–03:17). Un prompt de una línea, sin HyperFrames. Luego una iteración para cambiar el copy genérico por un mensaje propio ("Guess what? I can make videos now… Sonnet 5.5").
2. **Copiar un estilo desde un tweet** (03:17–05:49). Pegar el link del video de referencia de X y pedir "exactamente el mismo estilo" con tu propia historia. Después un feedback corto: "add a scene at the end for the AI and make all the scenes more exciting and better". Tip (04:23): con estos modelos funciona decir literalmente **"just make it even better"**.
3. **Lanzamiento de producto con marca** (05:49–09:54). Instalar **HyperFrames** pegando el link del repo en Claude Code y pidiéndole que lo instale. Ventajas que menciona: ajusta el video a tu estilo (fuentes, colores) y **muestra keyframes antes de renderizar** para dar feedback (06:18, 07:21). Le dio la fuente (Crimson Pro), el círculo rojo de marca, imágenes y logos de ejemplo (07:42). Le pidió **investigar videos excelentes hechos con Opus 5.5** para inspirarse (07:58). Dio feedback por **dictado de voz** en Claude Code (08:02). Iteraciones: "add music", "algunas escenas van muy rápido, dales unos segundos más", y **halagar al modelo** ("tell them that they have good taste and creativity", 08:43). Música: el modelo buscó **3 opciones**, él las escuchó y eligió (09:04). Claude **sincroniza la animación con la música** (09:24). Resumen en voz (09:20): instalar HyperFrames → keyframes → guía de marca con ejemplos → iterar (escenas rápidas, sonido, opciones de música).
4. **Short vertical con VO** (09:54–12:10). Prompt con el link del sitio y un tweet relevante como fuente de contenido. Feedback: "en el segundo 11 aparecen pantallas oscuras", más una VO británica, que el modelo resolvió con el TTS **Kokoro** (11:51). "Almost one-shot".
5. **Talking head con overlays** (12:10–14:23). Le pasó su video grabado y pidió overlays y efectos manteniendo la cabeza, con B-roll propio si quería, sin HyperFrames. Los keyframes salieron aburridos porque seguían su plantilla. Clave (12:52): **"this template is super boring. Forget about it. Use your creativity and make it as interesting as possible. Like from a professional editing studio."** Resultado: punch-ins, recorte del sujeto del fondo, carrusel y contadores. Advierte que quedó "demasiado MrBeast" para su estilo y que necesita más iteraciones.
6. **Videoclip animado** (14:23–16:40). Link al tweet de referencia (un video musical de "Donald") más el prompt larguísimo que ese autor publicó en un segundo tweet. Pidió una versión optimista: la vida de un joven con IA y robots. **One-shot, sin feedback**; Claude generó música y sonido.
7. **Opening de anime** (16:40–19:28). Le preguntó a Sonnet "¿cómo se hace algo así?" y respondió que necesita una canción y una API de imagen/video, porque es difícil desde código. Pasos: (a) Claude escribe la letra; (b) **Suno** en modo avanzado con prompt de estilo más letra, genera 2–3 canciones, elige una y la descarga (17:40); (c) **fal.ai** con API key (~15 USD de crédito) para el modelo de video **Seedance** (el transcript dice "CAS"/"Cance"); (d) "tienes la música y la API key del modelo de video, genera el video".

**4 tips finales (20:05–21:13)**
1. Si ves un video increíble en X, pásale el **link del tweet** y pide ese estilo con tu historia. Es "la forma más fácil de copiar cualquier estilo".
2. Para marca: **instala HyperFrames** y dale logos, colores y fuentes. Cuanta más info, más fiel sale.
3. Para sincronizar con música: mejor **Suno** que la música generada por código. Sube el track y pide sincronizar el video y **elegir los mejores momentos de la canción**.
4. Para calidad de video real: un **modelo de video (Seedance) vía fal.ai** u otro proveedor.
Cierre (22:14): "Just give her a link to an incredible video… and ask her to create something similar."

**Prompts textuales (descripción del video)**
- Reel: *"Make a dynamic 20-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. Go all out and be extremely creative. Don't use HyperFrames, just make it from scratch with code."*
- Short vertical: *"Make a punchy and modern vertical short video for [your website] that promotes [your product]. Needs to be production grade with sound. Here's a relevant tweet: [link]. Make it incredible and be creative."*
- Mascota (parafraseado de pantalla, 03:42–04:02): video de 30–40 s en exactamente el mismo estilo del tweet enlazado; la mascota recorre la evolución humana desde la Edad de Piedra hasta la IA; "make it as creative as possible so the quality level matches the video I linked".

**Links:** HyperFrames https://github.com/heygen-com/hyperframes · Suno https://suno.com · fal https://fal.ai · Newsletter/curso https://www.behindthecraft.com

---

## Ejemplos analizados

### Ej. 1 · Reel de motion graphics "Guess what? I can make videos now" (00:08,5–00:35, ~26 s, 16:9)
- **Prompt:** el del reel (arriba) más una iteración de copy.
- **Contact:** `examples/ex_1_contact.jpg` · **Strips:** `strips/ex_1_t0009.jpg`, `ex_1_t0014.jpg`, `ex_1_t0018.jpg`, `ex_1_t0022.jpg`, `ex_1_t0028.jpg`
- **Craft:**
  - *t0009 (máscara-banda):* cuadro 0 negro con una línea naranja de 2 px al 50 % de alto. En c1 ya es banda de ~25 % de alto y a sangre horizontal; en c2–3 crece a ~35 %. GUESS sube desde el borde inferior de la banda, recortado por ella, con motion blur vertical en c2–6 y nítido en c8. Total: 8 cuadros ≈ 0,27 s, ease expo.out. Las letras "SS" llegan 1–2 cuadros después de "GUE", un stagger por letra de ~1 cuadro.
  - *t0014 (iris):* un punto negro de ~5 % del ancho aparece sobre la "I" de LIGHTNING (c0) y crece a ~25 % en c2 y a más del 100 % en c4, con un anillo fino de aberración en el borde. En c4 "AND YOU" entra con blur horizontal y en c5 queda nítido dentro de una caja de esquinas abiertas. En c6–11 un **halftone radial** crece desde el centro: los puntos aparecen de dentro hacia afuera y su tamaño disminuye hacia los bordes. Lo siguiente (DON'T EVEN, NEED) reutiliza la misma rejilla y cambia la forma de los puntos (círculo → cuadrado → rombo) y el color (blanco → azul → rojo/azul) por palabra, así la rejilla da continuidad entre planos.
  - *t0018 (bloques):* el toro 3D sigue girando mientras barras crema verticales de alturas y anchos irregulares entran desde arriba y abajo, como un pixel-sort. Tapan en ~6 cuadros y en c10 ya se ve la tarjeta UI del dashboard.
  - *t0022 (light-leak):* un haz fino entra desde arriba (c2), se abre en abanico de rayos (c4–5) y "enciende" SONNET: letras naranjas con glow sobre versión outline gris más grande detrás (dos capas para dar profundidad). El fondo naranja se retira en diagonal y queda negro en c8.
  - *t0028 (logo):* SONNET 5.5 se construye con **fragmentos verticales** (palos de las letras) que aparecen primero en c1–3; las curvas se completan en c4–6. En c10–11 una pastilla naranja se expande horizontalmente sobre el logo. El HUD (esquinas, timecode, barra) sigue fijo todo el tiempo.
- **Sonido:** música generada por Claude, cortes cada 0,5 s en la sección tipográfica.

### Ej. 2 · Mascota "From stone to AGI" (04:36,5–05:16, ~40 s, 16:9)
- **Prompt:** tweet de referencia (video de mascota con efectos "crece de tamaño, truenos") más "mismo estilo, 30–40 s, la mascota recorre la evolución desde la Edad de Piedra hasta la IA, tan creativo como la referencia". Feedback: añadir la escena final de la IA y "make all the scenes more exciting and better".
- **Contact:** `examples/ex_2_contact.jpg` · **Strips:** `strips/ex_2_t0438.jpg`, `ex_2_t0452.jpg`
- **Craft:**
  - Estructura en capítulos de ~3–4 s: roca afilada → rueda (pirámides) → bronce (forja) → imprenta → vapor → luz eléctrica → PC → "the internet in your pocket" → "a conversation" (terminal de Claude) → AGI (vórtice de partículas) → "from stone to AGI." en blanco. Cada capítulo sigue el mismo patrón: caption manuscrita arriba a la izquierda que se escribe, la mascota interactúa con el objeto, aparece un "!" en burbuja con burst de líneas (descubrimiento) y luego la transición.
  - **Transición firma (zoom-through al ojo):** en t0438 la mascota está pequeña en un fondo blanco y uno de sus ojos es una ventana que ya muestra el atardecer de la escena siguiente (visible desde c0). En c5–11 la cámara hace un push-in exponencial: c5 ~1,2×, c8 la cara llena el ancho, c10 el ojo ocupa ~30 % y c11 ~60 %. En los cuadros siguientes el ojo llena la pantalla y ya estás en la escena. En t0452 se repite desde la imprenta hacia la fábrica de vapor: el ojo muestra chimeneas industriales, con el mismo push de ~6 cuadros más un leve tilt de la cámara. El truco se repite en cada cambio de época y funciona como motivo.
  - Barra de progreso inferior con puntos de capítulo (tipo línea de tiempo) que avanza por escena.
  - Paleta por época (violeta de atardecer, arena, ladrillo, madera, gris industrial, azul noche, púrpura retro, crema), con la mascota siempre del mismo coral y un contorno negro grueso que la ancla.
- **Sonido:** música y SFX generados por Claude "sin herramientas, solo código" (05:16).

### Ej. 3 · Lanzamiento de producto con HyperFrames, curso behindthecraft (06:31,5–07:20, ~49 s, 16:9)
- **Prompt:** no se lee completo; HyperFrames más brand kit (Crimson Pro, círculo rojo, logos), investigación de videos de Opus 5.5 y varias rondas de feedback (música, alargar escenas, halagos).
- **Contact:** `examples/ex_3_contact.jpg` · **Strips:** `strips/ex_3_t0634.jpg`, `ex_3_t0637.jpg`
- **Craft:**
  - Papel crema con grano, serif negra en caja baja a la izquierda y visual a la derecha (split-flap "departures" con modelos de IA, tarjetas UI con checklists, nodos "/podcast-prep → /podcast-edit…" encadenados con flecha roja, calendario con checks, logos de herramientas que caen como tarjetas).
  - **Elipse roja a mano (t0634):** se dibuja alrededor de "a new model or two." desde el extremo derecho, con stroke-dashoffset lineal. c6 empieza el trazo, c8 va a mitad y c11 cierra de forma algo imperfecta (la línea se pasa del punto de inicio): ~10 cuadros ≈ 0,33 s. Se repite como sistema en "any model", "25+", "$600+", "live workshops" y "behindthecraft.com". Es el recurso de marca (círculo rojo) convertido en gesto de énfasis.
  - **Palabras que se juntan (t0637):** "So", "I", "built", "a", "personal"… aparecen una por una a ritmo de habla (~3 cuadros entre palabras) en posiciones dispersas y en diagonal. Después (06:38) se reacomodan en la línea final "So I built a personal AI system that works with any model." La frase se "escribe" en el espacio y luego se ordena.
  - Cierre: fondo marrón casi negro, "Visit behindthecraft.com to start taking work off your plate this afternoon." con elipse roja sobre la URL.
- **Sonido:** una de las 3 pistas que propuso Claude, con la animación sincronizada.

### Ej. 4 · Short vertical con VO británica Kokoro (10:38–11:38, ~60 s, 9:16 dentro de un cuadro 16:9)
- **Prompt:** el del short (arriba) más el tweet del autor sobre el curso. Feedback: pantallas oscuras en el segundo 11 y VO británica.
- **Contact:** `examples/ex_4_contact.jpg` · **Strips:** `strips/ex_4_t1048.jpg`, `ex_4_t1050.jpg`
- **Craft:**
  - Tres actos de color: crema (problema) → negro con rojo (solución, UI oscura) → rojo pleno (precio) → crema (CTA).
  - "Every week, a new *tool / model / workflow*": la palabra en itálica se reemplaza mientras **tarjetas de noticias se apilan** con leve rotación aleatoria, cada vez más desordenadas (sensación de sobrecarga).
  - **Tachado a mano (t1048):** línea roja sobre "collecting" (ya dibujada) y luego sobre "AI tools", que crece de izquierda a derecha en c5–8 (~4 cuadros). Después "Build one *system*." con elipse roja.
  - **Punto rojo → iris (t1050):** en c8 aparece un punto rojo en el centro de la elipse que crece en c9–11 y en los siguientes cubre la pantalla. En 10:51,5 ya estamos en la escena negra y roja. Es el mismo círculo de marca, ahora usado como transición.
  - Reloj 6:59 → 7:00 con flash rojo en el cambio (1 cuadro rojo, 11:04) y notificaciones que caen en lista.
  - Lista de valor con count-up: "25+ / 40+ / 16 / $600+ / Monthly / 400+". Cada línea nueva entra con una etiqueta roja de highlight que luego se vuelve texto negro.
  - Precio: fondo rojo, "$150 per year" blanco gigante, tachado de "$200", garantía.
  - CTA: "Copy my AI system.", con "Copy" en bloque rojo tipo marcador.
- **Sonido:** VO británica (Kokoro TTS), música.

### Ej. 5 · Talking head con overlays (13:27–14:16, ~50 s, 16:9, mostrado en PiP)
- **Prompt:** "add a bunch of overlays and effects… keep my talking head… add your own B-roll… don't use HyperFrames". Segunda vuelta: "this template is super boring. Forget about it. Use your creativity… like a professional editing studio."
- **Contact:** `examples/ex_5_contact.jpg` · **Strips:** `strips/ex_5_t1328.jpg`, `ex_5_t1335.jpg`, `ex_5_t1350.jpg`
- **Craft:**
  - **Contador gigante cuadro a cuadro (t1328):** un número naranja condensado ocupa toda la altura en el tercio izquierdo. Entra en c4 como una barra vertical (el "1") y en c6–11 cambia un dígito por cuadro (2, 3, 4, 5, 6, 7) hasta "10" más "years" en serif itálica. Sin easing: la velocidad es el efecto.
  - **Texto con blur lateral (t1335):** "ONE" entra desde la izquierda fuera de cuadro con motion blur horizontal en c3–4 y se asienta en c6 (~3 cuadros). Luego "PERSON" y "$1M" aparecen **detrás del sujeto** (recorte del talking head), así que la cabeza tapa parte del texto.
  - Contador de hora que avanza (5:30 → 10:47) con color grade que va de día a noche sobre el mismo plano (cálido → azul), más una luna.
  - "EVERY WEEK 01, 02, 03…" en la esquina superior izquierda, con pequeñas etiquetas naranjas tipo post-it que brotan alrededor de la cabeza (t1350), y luego "BEHIND" en un sello naranja rotado.
  - Lista "NOT ✕ ALL THE LATEST TOOLS / VIBE-CODING RANDOM APPS" con tachados, luego "Instead," en serif sobre turquesa y un diagrama radial "PERSONAL AI system".
  - Punch-ins de escala al entrar cada gráfico y carrusel de miniaturas de YouTube.
- **Nota del autor:** "demasiado estilo MrBeast" para él y necesita más iteraciones. Sirve como catálogo de overlays, no como tono.

### Ej. 6 · Videoclip animado optimista "A regular Tuesday in 2031" (15:18–16:17, ~59 s, 16:9)
- **Prompt:** link al videoclip de referencia de "Donald" más su prompt largo (segundo tweet) y "hazlo optimista: la vida de un joven con IA y robots". One-shot, sin feedback.
- **Contact:** `examples/ex_6_contact.jpg` · **Strips:** `strips/ex_6_t1521.jpg`, `ex_6_t1536.jpg`
- **Craft:**
  - Ilustración vectorial plana con contorno negro grueso, paleta pastel saturada, una niña y un robot como personajes fijos, y un reloj/fecha UI arriba a la derecha que avanza durante el día (07:00 → 11:50 → noche).
  - **Letra como tipografía cinética:** cada palabra de la canción aparece en su cápsula o sticker al cantarse ("GOOD", "MORNING", "A TINY ROBOT FOLDS MY LAUNDRY"), con color distinto por palabra clave y palabras "de peso" más grandes ("KIND", "SHIP IT", "SEE YOU TOMORROW").
  - **Barras escalonadas (t1521):** c3 entra una franja roja por la derecha, c5 una amarilla detrás y c7 una turquesa; las tres se desplazan a la izquierda desfasadas ~2 cuadros y en c11 el turquesa cubre todo. Luego se revela la escena siguiente (desayuno). Total ~9–10 cuadros.
  - **Sello con slam (t1536):** "MAKE IT KINDER" (plano rosa con rayos) → corte a "SHIP IT" entrando a ~1,3× y 50 % de opacidad (c9), 1,05× (c10) y 1,0× opaco con leve rotación (c11): 3 cuadros de settle con overshoot mínimo. Abajo, la franja de letra "JUST SAID WHAT I WANTED." agrega "WANTED." en una etiqueta amarilla, más un ecualizador de barras animado junto a la letra.
  - Fondos de rayos radiales (sunburst) en los momentos de coro, confeti, corazones.
- **Sonido:** canción y SFX generados por Claude.

### Ej. 7 · Opening de anime con Suno + Seedance vía fal (18:57,5–19:27, ~30 s, 16:9)
- **Prompt:** "¿cómo se hace algo así?" (con el tweet de referencia) → letra con Claude → Suno → fal.ai con API key → "tienes la música y la API key, genera el video".
- **Contact:** `examples/ex_7_contact.jpg` · **Strips:** `strips/ex_7_t1903.jpg`, `ex_7_t1912.jpg`
- **Craft:**
  - 6 planos de ~4–5 s (duración típica de clip de modelo de video): torre de cristal con escalera de luz en espiral y vórtice (18:57,5–19:04) → cristal que se rompe frente a la cara de la protagonista y dolly-in al ojo con lágrima (19:04–19:08) → puñetazo a cámara con destello (19:08–19:12,3) → salto sobre ruinas con sol de fuego (19:12,3–19:17,5) → vuelo sobre nubes con estrellas fugaces (19:17,5–19:22,3) → pose final con estallido de rayos dorados (19:22,3–19:27).
  - Transiciones: **cortes secos** sobre acentos de la canción (t1903: el plano de la torre se mantiene 9 cuadros y corta a la cara con la grieta ya presente en c9). La continuidad viene del color (violeta → violeta con destello → naranja fuego → azul → dorado), un arco de luz ascendente.
  - Intención emocional por plano: plano general (asombro) → primerísimo plano (crisis) → acción a cámara (decisión) → caída (riesgo) → vuelo (liberación) → estallido (clímax). Es la gramática clásica de un opening.
- **Sonido:** canción de Suno ("Stars are falling, catch the light… I am burning brightly, feel the sky on fire").
