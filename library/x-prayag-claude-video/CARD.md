# Ficha · x-prayag-claude-video

- **Fuente:** archivo local `hacku-1/asset/prayag sonar - Anthropic has no video model but how does Claude manage to create suc....mp4` (post de X de Prayag Sonar)
- **Duración / formato:** 22.4 s · 720×1280 vertical @ 30 fps
- **Cortes detectados:** 11 (plano medio 1.86 s). scdet no detectó la expansión del módulo "teardown" (~10.3 s); el patrón real es 6 módulos de 2.8 s + cierre de 3.7 s.
- **Ingerido:** carpeta con frames/, cuts/, strips/, contact.jpg, cuts.json, audio.wav (no hay beats.json)

## En una línea
Un "catálogo de estilos de animación" disfrazado de sesión de Claude Code en el móvil: en cada módulo se escribe un slash command (`/map-route`, `/headline`, `/ink-wash`, `/teardown`, `/paper-desk`, `/stat-chart`), aparece "Animating with …", la vista previa se resuelve dentro del chat y crece hasta llenar la pantalla. Se ve de alto nivel porque cada estilo tiene una dirección de arte distinta y adulta (editorial, sumi-e, despiece técnico, collage de escritorio, dashboard financiero), y la UI que los enmarca es seria y consistente. La lógica es un loop "pido → se hace → lo ves en grande" que se repite seis veces sin cansar.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Módulo fijo de **2.8 s** repetido 6 veces (0 · 2.77 · 5.57 · 8.37 · 11.17 · 13.97), y un cierre de 16.77 a 22.4. Dentro de cada módulo: tipeo 0–0.6 s → envío y teclado que baja 0.6–0.8 s → "Animating with X…" + carga 0.8–1.9 s → **expansión a pantalla completa en +1.93 s** (≈0.3 s) → el estilo sigue animando a pantalla completa 0.6–0.9 s → corte seco al siguiente tipeo. Es metronómico: el espectador aprende el patrón en el módulo 1 y en los demás anticipa la recompensa. No hay respiro hasta el cierre, que se queda quieto ~2.5 s para leer el CTA. |
| Transiciones | Solo dos tipos. (1) **Expandir la tarjeta a pantalla completa**: la vista previa de 150×270 px dentro del chat escala hasta el borde en 4–5 frames, con la UI del chat quedando debajo, sin fundido (strips s_000, s_002, s_004, s_007). (2) **Corte seco** del estilo a pantalla completa a la UI vacía con teclado (s_001, s_003, s_005, s_006, s_008, s_009): sin transición, y funciona porque el fondo oscuro de la UI resetea el ojo. Cierre: la cuadrícula "Animation Styles" también se expande desde el chat (s_010). |
| Cámara | No hay cámara sobre la UI: plano fijo de pantalla de móvil. La cámara vive **dentro** de cada estilo: dolly-in lento en perspectiva sobre la ciudad 3D mientras la ruta azul se dibuja (0.7–2.7 s); push-in + leve rotación de la hoja del periódico sobre fondo desenfocado (3.5–5.5 s); paneo/deriva lateral del paisaje de tinta (6.3–8.3 s); cámara 3/4 fija para el despiece del teclado (9–11 s); casi fija en el escritorio verde y el dashboard. |
| Easing / física | La expansión arranca rápido y frena al llegar al borde (ease-out tipo expo/power3, sin overshoot). Las teclas que se presionan muestran el popup gris de iOS 1–2 frames por letra. Los elementos internos usan físicas propias del estilo: la ruta se dibuja a velocidad constante con un pin que cae al final; el resaltador amarillo avanza palabra por palabra (≈0.6 s para dos líneas); el círculo rojo a mano se traza en ~0.5 s y luego aparece "THEY LEAVE HERE" a mano; el número del dashboard cuenta 0.4B → 4.2B mientras la línea naranja sube. |
| Tipografía | UI: sans neutra pequeña (estilo San Francisco/Styrene), gris sobre casi negro; los slash commands en naranja coral dentro de una pastilla oscura. Cada estilo trae su tipografía de oficio: serif de diario en negrita condensada para "The Morrow Ledger" con capitular "W"; serif vertical espaciada "THE RIVER KEEPS NO NAME" en el sumi-e; mono pequeña para las etiquetas técnicas del despiece ("01 Keycaps · PBT · 1u × 21"); grotesca pesada para "$4.2B" con "$" y "B" a media altura; cinta tipo label "THE HOOK" en negro sobre cinta. El texto nunca vuela letra por letra ni rebota: escribe, resalta o cuenta. |
| Composición | La UI copia la de la app real: pestañas Chat/Code arriba al centro, burbuja del usuario a la derecha con el adjunto "PASTED", respuesta a la izquierda con el destello naranja, barra "Reply to Claude…" abajo. La vista previa ocupa el centro-izquierda; al expandirse, cada estilo está compuesto para 9:16 nativo (no es un 16:9 recortado). Mucho aire negro en la UI, que hace que la expansión se sienta como abrir una ventana. |
| Color / textura | UI: casi negro cálido (#1a1817 aprox.), grises, un único acento coral/naranja (botón de envío, comandos, destello). Cada estilo tiene paleta propia y contenida: ciudad blanca-gris con un solo azul; papel crema + amarillo fosforito; papel de arroz + un círculo rojo; fondo negro + rojo/verde PCB; tapete de corte verde + papel + rojo de marcador; negro + naranja del gráfico. Texturas reales: grano de papel, cinta adhesiva, sombra suave de la hoja, profundidad de campo en el fondo del periódico. **Carga en dither**: la vista previa aparece primero como un patrón de puntos de media tinta/ASCII (ver 1.3 s, 9.3 s, 14.7 s) y se resuelve a la imagen real. |
| Sonido | **No hay voz.** Pista de música continua y muy comprimida: loudness casi constante (10 ms a 10 ms, percentiles 5/95 = −22/−17.5 dBFS; LRA 0.4 LU; RMS −19 dB, pico −3 dB), energía concentrada en medios 300 Hz–3 kHz (≈55–60 %), poco grave (<200 Hz ≈10 %), sin silencios ni pausas silábicas (no hay huecos de 12 dB bajo la mediana más allá de 1.5 % de las ventanas). Ataques detectados en 1.90, 4.69, 7.50, 13.10, 16.67 y 18.67 s, que coinciden con las expansiones y los cortes: o la edición se cortó sobre la música o hay un golpe/whoosh suave en cada expansión. Clústeres de clics al inicio (0.1–0.4 s) compatibles con sonido de teclado. Probablemente es un audio de tendencia añadido al publicar. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.0–0.6 | UI vacía de Claude Code móvil, se tipea `/map-route` con la sugerencia "3D city, a route that draws itself" y el adjunto "Route to The Studio, 4.2 km" | Tipeo con teclado iOS y popup de tecla | El teclado baja, la burbuja se envía (~0.2 s) |
| 2 | 0.7–1.9 | "Animating with map-route…" + vista previa que pasa de vacío → dither → ciudad 3D con ruta azul dibujándose | Carga en dither + vista previa en vivo | Expansión a pantalla completa (1.9 s) |
| 3 | 1.9–2.77 | Ciudad isométrica blanca, ruta azul se completa, cae el pin rojo, etiquetas "Old Town / Central Station / Riverside Park" | Dolly-in + trazo de ruta | Corte seco |
| 4 | 2.77–3.5 | Tipeo `/headline` ("Article push-in, line highlighted"), adjunto "A regional retailer quietly" | Tipeo | Envío |
| 5 | 3.5–4.7 | Vista previa: hoja del diario "The Morrow Ledger" sobre una pared de periódicos desenfocada | Vista previa en vivo | Expansión (4.7 s) |
| 6 | 4.7–5.57 | Push-in a la hoja, el resaltador amarillo recorre "By September, support costs had fallen 58 percent…" | Push-in + resaltado progresivo | Corte seco |
| 7 | 5.57–6.3 | Tipeo `/ink-wash` ("Ink-painting title card"), adjunto "The river keeps no name" | Tipeo | Envío |
| 8 | 6.3–7.5 | Vista previa: paisaje de tinta con sol rojo | Vista previa | Expansión (7.5 s) |
| 9 | 7.5–8.37 | Sumi-e a pantalla completa: aves, rama, bote, título vertical "THE RIVER KEEPS NO NAME" | Capas de parallax + aparición de elementos | Corte seco |
| 10 | 8.37–9.0 | Tipeo `/teardown` ("Exploded view, every part labelled"), adjunto "21 keys, opened" | Tipeo | Envío |
| 11 | 9.0–10.3 | Vista previa: teclado en dither → teclado 3D que se separa en capas | Carga en dither + despiece | Expansión (~10.3 s, no detectada por scdet) |
| 12 | 10.3–11.17 | Despiece en 6 capas (Keycaps, Switches, Plate, Circuit board, Standoffs, Case) con etiquetas mono que aparecen en cascada | Despiece en Z + etiquetas con líneas guía | Corte seco |
| 13 | 11.17–11.9 | Tipeo `/paper-desk` ("Evidence on the desk, marked up"), adjunto "Most viewers decide in the first three" | Tipeo | Envío |
| 14 | 11.9–13.1 | Vista previa: tapete de corte verde con gráfico de retención y nota "THE HOOK" | Vista previa | Expansión (13.1 s) |
| 15 | 13.1–13.97 | Círculo rojo a mano sobre la caída del gráfico, "THEY LEAVE HERE" manuscrito, resaltado amarillo en la nota | Trazo de marcador (stroke-dashoffset) + resaltado | Corte seco |
| 16 | 13.97–14.6 | Tipeo `/stat-chart` ("Big number, chart, one callout"), adjunto "$4.2B, since the card launched" | Tipeo | Envío |
| 17 | 14.6–16.77 | Vista previa → pantalla completa: "HALDEN PAY" $0.4B → $4.2B, línea naranja que sube, callout "Halden Card launches · MAR 2023", badge "+321%" | Contador + trazo de línea + callout | Corte seco |
| 18 | 16.77–18.67 | Pantalla de inicio "Evening, Shaan" con destello, tipeo `/animate` ("Every style, one prompt each") | Tipeo | Envío |
| 19 | 18.67–19.5 | "Comment 'ANIMATE' and I'll send you the prompts" + vista previa de la cuadrícula "Animation Styles" 3×3 | Vista previa | Expansión (≈19.0 s) |
| 20 | 19.5–22.4 | Cuadrícula 3×3 de los estilos (siguen animando en miniatura: $0.9B → $4.2B), título "Comment 'ANIMATE'" + pastilla naranja "for every style's prompt" | Cuadrícula de miniaturas vivas + CTA | Fin |

## Cómo está hecho
Todo apunta a HTML/CSS/JS renderizado frame a frame (HyperFrames/Remotion o Puppeteer), no a video generativo:
- La UI de Claude Code es una **réplica en HTML** (los textos del adjunto se cortan igual en cada módulo, el popup de tecla es idéntico, el cursor y la sugerencia de autocompletado "\"map-route" son plantillas).
- Cada estilo es una composición independiente: ciudad y teclado en **Three.js** (cajas extruidas, sombras suaves, cámara en perspectiva); periódico, escritorio y dashboard en **HTML/SVG** (`stroke-dashoffset` para la ruta, el círculo y la línea del gráfico; contador numérico interpolado; resaltador como un fondo que crece por palabra); sumi-e con capas PNG/SVG con niebla.
- La vista previa en el chat es **la misma composición** escalada dentro de una tarjeta; la expansión es un tween de `width/height/top/left` (o `scale` + `clip-path`) de esa tarjeta al viewport. Por eso no hay salto de contenido al expandir.
- La carga en dither (puntos tipo media tinta) es un shader o canvas de "dot matrix" que se cruza con la imagen real: firma visual de "se está generando".
- Las miniaturas del cierre son las mismas escenas corriendo en vivo (el contador sigue cambiando: $0.9B → $1.0B), no capturas.

## Lo que la hace de alto nivel (y por qué NO parece AI slop)
1. **Cada pieza tiene un oficio identificable.** Un diario con masthead y capitular, un sumi-e con caligrafía vertical, un despiece técnico con nomenclatura real (PBT, 1.5 mm aluminium, M2 × 4), un tapete de corte con cinta adhesiva, un dashboard con ejes, fuente y fechas. El slop es genérico ("partículas + degradado + texto que brilla"); aquí cada estilo imita un medio con reglas.
2. **Tipografía con criterio y nunca decorativa.** Serif editorial, mono técnica, grotesca de números, cinta label. No hay texto letra por letra rebotando, ni glow, ni degradado en las letras.
3. **Color disciplinado.** Cada escena = neutros + UN acento (azul, amarillo, rojo, naranja). La UI tiene un único acento coral. Ni neones ni púrpura-cian.
4. **Los textos dicen cosas concretas y verosímiles.** "By September, support costs had fallen 58 percent while a team of eleven handled twice the volume", "Halden Card launches · Volume doubles in five months", "+321%". Números, fechas, nombres propios inventados pero plausibles: parecen datos, no lorem ipsum ni frases épicas.
5. **El movimiento significa algo.** La ruta se dibuja (llegar), el resaltador marca la frase clave, el marcador rodea donde se van los espectadores, el número sube con la curva. Causa → efecto en cada plano; no hay movimiento de relleno.
6. **Cámara contenida.** Sin shake, sin whips, sin zoom-blur: dolly lentos y planos fijos. La energía viene del montaje (módulo de 2.8 s), no de efectos.
7. **Texturas físicas.** Papel con grano, cinta, sombra suave, profundidad de campo: lo material le gana a lo "digital brillante".
8. **El marco es honesto y conocido.** La UI de chat hace explícito el proceso (prompt → resultado), lo que convierte el video en prueba, no en promesa.
Cómo lo mediríamos: (a) módulo constante ±2 frames (cortes en 2.77/5.57/8.37/…: se cumple); (b) ≤1 acento de color por escena (contar tonos saturados por frame); (c) cero texto con efecto glow/rebote; (d) cada plano con un cambio de estado legible a 1× (ruta completa, frase resaltada, número final).

## Debilidades / no copiar
- El audio es una pista plana de tendencia sin diseño sonoro propio visible (no hay motivo, LRA 0.4 LU): nosotros sí debemos diseñar sonido.
- La repetición exacta del módulo funciona en 22 s; en 30 s o más necesita variar el ritmo o subir la apuesta en el último módulo.
- El cierre es un CTA de engagement bait ("Comment ANIMATE") que no aplica a B2B.
- Replica una UI de marca ajena (Claude Code): en nuestros videos solo UI real de hackü.
