# Ficha · yt-nateherk-opus55-video-editing

- **Fuente:** YouTube · Nate Herk | AI Automation · "Opus 5.5 Just Changed Video Editing Forever (free skills)" (185k vistas)
- **Duración / formato:** 1162 s (19:22) · 16:9 1920×1080 30 fps · tutorial talking head + grabación de pantalla (Claude Code desktop) con 6 piezas terminadas mostradas a pantalla completa
- **Cortes detectados:** 106 (scdet umbral 8 sobre 320 px). El tutorial en sí casi no corta (plano medio > 20 s); las piezas de ejemplo concentran el 80 % de los cortes: sizzle AIS Live ≈ 1,6 cortes/s, showreel YouTube ≈ 0,9 cortes/s (plano medio 0,5–1,1 s)
- **Ingerido:** examples/ (7 contact sheets a 2 fps con timecode relativo al inicio del segmento), strips/ (16 tiras de 12 frames, 300 px; las `_step2/_step3` saltan 2 o 3 frames entre celdas), CARD.md

## En una línea
Tutorial donde Nate enseña a editar con Claude Code (Opus 5.5, esfuerzo High, comando `/goal`) + HyperFrames, y enseña 6 piezas hechas con UN prompt; las mejores (showreel YouTube, showreel AIS, sizzle AIS Live, spec ad Lululemon) se ven de alto nivel porque encadenan morphs de forma (texto → puntos → pastillas → grilla → muro de thumbnails), usan un HUD técnico persistente que "amarra" todo el reel, y cortan en ritmo con un tempo declarado (120 BPM en pantalla).

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Showreel YouTube (0:11–0:27): 17 s, ~15 planos, cada plano 0,5–1,5 s, HUD marca "120 BPM" y los cambios caen cada 2 beats (1 s). Sizzle AIS Live (9:11–9:42): subtítulo palabra por palabra acumulativo marca el ritmo; ráfagas de 5–8 cortes en 1 s (9:19.0–9:19.4) y respiros de 3–4 s en el talking head recuadrado (9:32–9:36). Lululemon (15:03–15:31): un plano por atleta de ~3 s, el corte siempre en el pase del bastón. |
| Transiciones | (1) Morph encadenado: letras de "YOURSELF" colapsan en puntos rojos, 1 letra cada 2 frames, los puntos se estiran con blur direccional en pastillas, se ensanchan a rectángulos redondeados, forman una fila, luego grilla, y cada celda se revela como thumbnail (0:16.9–0:18.5, ~45 frames). (2) Corte con inversión de fondo blanco→negro manteniendo la palabra en su sitio (0:16.8, 1 frame). (3) Partículas convergen al ícono de play y un flash blanco sobreexpuesto de 1 frame revela el render 3D (0:21.5). (4) Zoom-through dentro de un número: "450,000" escala hasta que el "0" llena el cuadro y por su interior aparece un hyperspace de rayas azules (7:44.2–7:44.6, 12 frames). (5) Flash blanco que decae a gris en 5–6 frames y de ahí emergen teselas (9:36.2). (6) Object-to-camera wipe: el atleta lanza el bastón a cámara, ocupa ~60 % del cuadro con motion blur y corte duro al siguiente atleta que lo recibe (15:07, 15:11, 15:14, 15:17, 15:21). |
| Cámara | Todo es cámara virtual: push-in lento constante (~2–3 %/s) en casi todos los planos del showreel; muro de thumbnails en perspectiva con rotateY ~25° y dolly lateral (0:18.5–0:19.0); túnel 3D de capturas de Zoom con dolly hacia adentro y rotación de ~15°/s (9:27–9:29); "zoom lento sutil" que Opus añadió sin pedirlo al talking head de la intro (0:00–0:44, ~102 %→106 %). |
| Easing / física | Letras de "BROADCAST" entran desde alturas y opacidades distintas (stagger aleatorio, ~2 frames entre letras, cada letra cae ~40 px con leve overshoot y aterriza en 8–10 frames) (0:15.2–0:15.6). Chips de cristal en la intro: fade + desblur en 8 frames, sin movimiento de posición (0:05). Contador 450,000 con ease-out fuerte (expo.out) y asentamiento. Pastillas rojas con squash & stretch horizontal mientras viajan. |
| Tipografía | Showreel YouTube: grotesca condensada heavy (tipo Roboto/YouTube Sans Black) en negro sobre blanco o blanco sobre negro, titular ~12 % de la altura; wordmark de fondo "BROADCAST YOURSELF" repetido en diagonal (-12°) en rosa/rojo a baja opacidad como textura (0:16.5). AIS: sans geométrica (Montserrat-like) bold con glow azul para números gigantes (450,000 ≈ 25 % de la altura) y tracking amplio en microtexto mono ("MEMBERS · AI AUTOMATION SOCIETY"). AIS Live: subtítulos mayúscula itálica bold con subrayado en la palabra activa, acumulación palabra a palabra ("NEVER / NEVER EVEN / NEVER EVEN OPENED…"). Lululemon: sans neutra blanca grande ("Align™", "Define") con tarjeta de producto blanca mini debajo, entra por máscara y sale con fade + desenfoque. |
| Composición | Marco HUD persistente: esquinas en L, etiqueta superior izquierda "YOUTUBE / MOTION REEL", arriba derecha "REC ● · 120 BPM", barra de progreso roja abajo y contador de frame "000/0.15" abajo izquierda; nombre de la sección abajo ("01 BROADCAST YOURSELF", "04 ENGAGEMENT", "06 PHYSICS", "KINETIC TYPE", "COMPOSITING") → convierte el reel en un "documento técnico" coherente. Viñeta radial muy fuerte (centro blanco, bordes gris ~#bbb) en planos claros. Etiquetas de spec técnico (OBJECT: PLAY BUTTON / COLOR / MATERIAL: LACQUER) que se tipean junto al objeto 3D (0:21.7). |
| Color / textura | YouTube: rojo #FF0033 + blanco + negro carbón, con viñeta; grano fino. AIS: azul cian #36C6F0 sobre negro azulado #05080C, grilla de perspectiva tenue en el piso, glows. AIS Live: gris oscuro + cian del logo, capturas reales desaturadas en el fondo. Lululemon: luz natural cálida de golden hour + rojo de marca solo en el bastón y en los wipes circulares. |
| Sonido | (Del transcript) música y SFX generados/elegidos por el agente, sincronizados a beats; la intro empieza con un "bip" y un objeto que cae (7:48 lo menciona). No analizado a nivel de onda. |

## Planos (lista) — showreel YouTube (0:10.5–0:27.5), el más denso
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0:12.0 | Pantalla negra, línea roja horizontal con un punto que viaja + anotaciones HUD | Línea-progreso como "cursor" de inicio | Punto crece y corta a blanco |
| 2 | 0:14.0 | Buscador de YouTube, se tipea "broadcast yourself", aparece autocompletado, cursor clic en lupa | UI recreada en HTML, type-on 1 letra/frame | Corte a letras cayendo |
| 3 | 0:15.2 | "BROADCAST" se arma con letras que caen desordenadas, luego caja de selección tipo Figma con handles | Stagger aleatorio + bounding box de diseño | Corte a "yourself" rojo |
| 4 | 0:16.0 | "yourself" rojo script → "YOURSELF" negro con wordmark diagonal de fondo | Swap de estilo tipográfico | Inversión blanco→negro en 1 frame |
| 5 | 0:17.0 | Letras colapsan a puntos → pastillas → grilla roja | Morph encadenado | Celdas se vuelven thumbnails |
| 6 | 0:18.5 | Muro de thumbnails reales en perspectiva | Dolly lateral + rotateY | Corte a botón like |
| 7 | 0:19.5 | Pill like/dislike "1.2M" con aro de selección y cursor | UI + anillo que se cierra | Corte a partículas |
| 8 | 0:20.0 | Partículas rojas forman "500+ HOURS OF VIDEO UPLOADED EVERY MIN" y luego el ícono play | Sistema de partículas que forma glifos | Flash 1 frame |
| 9 | 0:21.6 | Play button 3D laca roja (imagen generada + Kling) con etiquetas spec | Render IA + HUD de specs | Corte a play plateado |
| 10 | 0:22.5 | Play button plateado (Silver Play Button) con light sweep | Render IA, reflejo que barre | Corte a blanco |
| 11 | 0:23.5 | Botón "Subscribed" con campanita, cursor | UI | Corte |
| 12 | 0:24.0 | Shorts: logo Shorts + teléfono con thumbnail "Pro" | UI + mockup | Corte |
| 13 | 0:24.5 | Pre-roll de anuncio con botón "Skip ▸" | UI parodia | Fade a negro |
| 14 | 0:25.5–0:27 | Wordmark "YouTube" blanco, el ícono rojo nace como punto y crece a su tamaño, "BROADCAST YOURSELF · SHOWREEL 2026" en mono | Logo build + end card | Corte al talking head |

## Técnicas reutilizables → TECHNIQUES.md
Propuestas en el reporte de este análisis (no se editó TECHNIQUES.md): Morph en cadena texto→puntos→grilla, Zoom-through por el contraglifo, HUD técnico persistente, Object-to-camera wipe, Flash-decay reveal a teselas / logo de mosaico, Chip de cristal anclado al gesto.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
1. **Continuidad de forma entre planos**: la salida de un plano es la materia prima del siguiente (letras→puntos→celdas→thumbnails; número→"0"→túnel; mosaico→logo). Métrica: % de transiciones que son morph/match vs. corte seco o crossfade (aquí ≥ 50 % en showreel YouTube y AIS).
2. **Sistema visual declarado**: HUD, paleta de 3 colores, una sola familia tipográfica + mono para metadatos. Métrica: nº de familias tipográficas ≤ 2, colores de acento ≤ 1.
3. **Ritmo con tempo**: cambios cada 2 beats a 120 BPM, ráfagas y respiros. Métrica: desviación de cortes respecto a la grilla de beats < 2 frames.
4. **Assets reales + generados**: capturas reales, thumbnails reales, fotos del sitio, más imágenes IA animadas con Kling para los "héroes" (play button 3D, logo 3D AIS). Métrica: cada plano tiene contenido específico de la marca, cero stock genérico.
5. **Verificación por el propio agente** (screenshots de frames y re-render) antes de entregar.

---

## Método que enseña (con timestamps)

**Herramientas y entorno**
- Claude Code (app desktop) con **Opus 5.5 en esfuerzo High** (13:53 "casi todos los ejemplos en High"). Todos los prompts empiezan con **`/goal`** (visible en pantalla a 2:05 y 7:05): fija un objetivo persistente que el agente persigue hasta cerrarlo.
- **HyperFrames** (1:08–1:29): gratis; buscar "hyperframes", copiar el repo de GitHub en Claude Code y decir "Set up Hyperframes to animate videos".
- **Transcripción** (1:49–2:10, 16:12): ElevenLabs (pago, más rápido) o Whisper local (gratis, más lento). Es el paso 1 siempre: sin transcript no hay timing de las animaciones ni de la música.
- **kie.ai** (7:18, 11:10): agregador para generar imágenes/video; el agente genera imagen → la manda a **Kling** para animarla → la integra (6:37–6:58, play button que "cobra vida", logo 3D AIS).
- **Hyperframes Student Kit** (1:29–1:49, 17:34): repo gratis con sus skills y ejemplos, en su comunidad Skool → Classroom → "YouTube resources" / "AI skills".
- **Skill "motion showreel"** (5:37–6:17): creada por Claude a partir de un video de referencia; la regala en el mismo Student Kit.
- **ScrollCraft** (8:08–8:30): skill gratis de diseño web (scroll animations, layering, tipografía, espaciado, profundidad).

**Prompts literales (o casi) mostrados**
- Intro (2:05, pantalla): `/goal "<ruta>\Intro.mp4"` · "I need you to edit this to be super engaging and clean with hyperframes. We need Apple style super clean motion graphics and animations. The first step is for you to transcribe the video so you can make sure that the motion graphics and animations come in at the exact perfect time. Then you will build the animations based on my instructions. When I say super powerful models like Fable 5.1 and GPT-6 Astra, what I want you to do is have animations come in where I'm pointing… on the left side of the screen an animation come into the frame in a cool engaging way that should be the Claude logo… spinning… then animate the text that says Fable 5.1. Just make sure you're putting some sort of liquid glass card behind this element as it's animated. Otherwise, it will be hard to read and see against the background." + (2:52) "cuando diga 'best results' que esas tres palabras aparezcan abajo y se resalten" + (3:12) "cuando hable de B-roll, screenshots, generación de imagen o video, que aparezcan a izquierda y derecha, con overlay; toma screenshots y trae B-roll reales porque quiero probarle a la audiencia que puedes hacer todo esto".
- Showreel AIS (7:05, pantalla): `/goal make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out. make it about our company AIS. Use real assets and logos from our products when possible. You can use kie.ai to generate any assets you need for this and hyperframes or other tools to create the motion design and music/sound effects.` (prompt tomado de alguien en X). Siguiente mensaje en cola: "make a vertical 9:16 cut for Reels".
- Showreel YouTube (4:55–6:17): descargó un video de referencia de X (hecho con HyperFrames + Opus), pidió a Claude "analiza por qué este video es tan bueno" → "conviértelo en skill" → "usa esta skill para hacer mi showreel sobre YouTube; consigue footage, imágenes y recursos para que tipografía, diseño, lenguaje y colores sean reconociblemente YouTube".
- AIS Live (8:42–9:10): acceso a una carpeta de **105 GB** de grabaciones del evento: "revisa todo y hazme un video promo, cuéntame una historia". 1 prompt + 1 ronda de corrección (v2.1). El agente sacó frases del transcript de las llamadas para transmitir energía.
- Avocado pizarra (10:56): "edítalo con hyperframes, animación simple y limpia estilo pizarra dibujada a mano, como explicándole a un niño; si necesitas imágenes o videos usa kie.ai; unas escenas full screen con la pizarra y otras mitad izquierda pizarra / mitad derecha mi cara".
- Avocado curso (12:18): "video estilo curso con hyperframes; mi cámara primero full screen y luego en un marco redondeado; fondo minimalista; solo listas de puntos grandes, sin palabras de más; visuales = imágenes IA simples".
- Avocado short (13:53): "genera los materiales correctos, hazlos atractivos, dinámicos y fáciles de entender".
- Lululemon (15:50): solo tono emocional: "high energy, fast pace, engagement, music syncing to the beats, sound effects".

**Los 5 pasos (16:12–19:01)**
1. **Transcribir** (16:12): para que la música caiga en ritmo y la IA sepa construir la historia.
2. **Cortar** (16:33): quitar errores y silencios (p. ej. 20 s de silencio) a partir del transcript; a veces solo usa la IA para esto.
3. **Planear los beats** (16:53): decir exactamente "aquí quiero que aparezca esto"; cuanto mejor definas qué es un buen resultado, mejor sale. Puedes dejarlo creativo o restringirlo ("solo estos momentos").
4. **Skills** (17:34): una skill por tipo de pieza (reels, cursos…); después de cada corrida: "esto me gustó, esto no; actualiza la skill y vuelve a correr". Si te repites, va a la skill.
5. **Bucle de verificación** (18:15): el agente toma screenshots de su propio render, los analiza, corrige y re-renderiza hasta que "está lo bastante bien para entregarlo". Recibes la 5.ª o 6.ª versión, no la primera. (En pantalla a 0:26: el agente reporta "pulled frame strips from the rendered file and checked them".)

**Tips sueltos**
- Pedir por emoción cuando no sabes el resultado exacto (4:55); por dirección concreta cuando sí (intro).
- Pedir "liquid glass card / overlay detrás" de cualquier elemento sobre el talking head para legibilidad (2:31).
- Opus añade cosas no pedidas que suben el nivel (zoom sutil, UI de Claude recreada, "Verification" con screenshots) (3:33–4:14): dejar margen creativo.

**Links de la descripción**
- Skills HyperFrames gratis (Skool AI Automation Society): https://www.skool.com/ai-automation-society/about
- ScrollCraft (skill web): https://app.aiautomationsociety.ai/optin/scrollcraft/

---

## Ejemplos analizados

### Ex 1 · Intro con talking head + chips de cristal (0:00–0:47) · `examples/ex_1_contact.jpg`, `ex_1b_contact.jpg`, `strips/ex_1_t0004.jpg`
- Plano fijo del presentador; encima, chips "liquid glass" (rect redondeado ~12 px de radio, fondo blanco 20–30 % con backdrop blur, ícono + texto blanco) que aparecen EXACTAMENTE donde señala con la mano: "Fable 5.1" a la izquierda a 0:05.0, "GPT-6 Astra" a la derecha a 0:06.3. Entrada: fade + desblur en ~8 frames (strip frames 3→11), sin desplazamiento; el texto primero dice "Fable" y a los ~15 frames se completa "Fable 5.1" con subtítulo pequeño.
- "Opus 5.5" abajo al centro con ícono Claude; "Best outputs ever" abajo con highlight palabra por palabra (gris 40 % → blanco con subrayado) sincronizado a la voz (0:09.0–0:10.0, ~10 frames por palabra).
- Chips de capacidad ("Motion design", "Sound design") con ícono de línea, bajos y pequeños (0:29–0:30); luego tarjetas de B-roll 16:9 a ambos lados con etiqueta ("Screen recording", "Screenshot", "Generated image", "Generated video") que entran con fade + escala 96→100 % (0:31.5–0:37); tarjeta "Verification" con tira de frames (0:38.5).
- Barra de prompt estilo Claude recreada abajo, se tipea "Make this intro feel like Apple made it" (0:41.5–0:43.5).
- Zoom lento de todo el plano (no pedido). Lección: el overlay sobre talking head debe ser discreto, anclado al gesto, y siempre sobre cristal para legibilidad.

### Ex 2 · Showreel "YouTube" hecho con skill motion-showreel (0:10.5–0:27.5) · `examples/ex_2_contact.jpg`, `strips/ex_2_t0014*.jpg`, `ex_2_t0016.jpg`, `ex_2_t0017_step2.jpg`, `ex_2_t0021.jpg`
- Ver tabla de planos arriba. Lo destacable:
  - **Type-on del buscador** a 1 carácter por frame, autocompletado de 3 filas aparece a los 8 frames, cursor entra y clica la lupa (strip t0014).
  - **"BROADCAST" armado**: letras caen desde alturas distintas con opacidades 30–100 %, cada letra se asienta en ~6 frames; en el frame 10 aparece un bounding box rosa con handles y medidas tipo Figma (strip t0014_step2: celdas 3→11 = 16 frames).
  - **Inversión de fondo**: "YOURSELF" mantiene posición; el fondo pasa de blanco con wordmark rosa a negro con wordmark rojo en 1 frame (strip t0016, frame 5).
  - **Morph a grilla**: cada letra se reemplaza por un punto rojo de derecha a izquierda (1 letra/2 frames); los puntos se estiran en pastillas con blur de movimiento, se juntan en una fila de rects rojos redondeados, uno se eleva (anticipación), la fila se vuelve grilla y aparecen thumbnails dentro (strip t0017_step2, ~24 frames).
  - **Partículas → 3D**: partículas rojas forman "500+", se dispersan y reforman el ícono play; flash blanco 1 frame con decaimiento en 3 frames revela el play 3D con etiquetas spec tipeadas (strip t0021, frame 6).
  - HUD persistente en todo el reel con barra de progreso roja y "120 BPM".

### Ex 3 · Showreel AIS con un solo prompt (7:30–7:49) · `examples/ex_3_contact.jpg`, `strips/ex_3_t0735.jpg`, `ex_3_t0744.jpg`
- Arranque "physics": punto cian con halo de anillo cae sobre un piso de grilla en perspectiva, se aplasta (squash) en 3 frames, se estira en una línea horizontal que cruza toda la pantalla en 2 frames y la línea se abre como máscara revelando "AI" gigante con dos líneas guía horizontales (strip t0735, frames 0→11 = 0,4 s).
- Kinetic type: "AI" → "AUTOMATION—" (entra deslizando desde la izquierda con blur) → "SOCIETY" (blur de foco que se aclara) → lockup "AI Automation / Society" con cursor cian (7:35–7:37). Cada palabra ~0,5 s.
- Diagrama de workflow tipo n8n (Trigger → Claude Code → Update CRM → Reply sent) que se dibuja nodo a nodo con conectores curvos y check en cada nodo (7:37.5–7:39). Luego se aleja (dolly out) y queda como una tarjeta más en un muro de producto AIS inclinado en 3D (7:39.5–7:40.5).
- Muro de videollamadas → foto de evento con blur de foco (rack focus) → contador "MEMBERS 312,209 → 450,000" que termina en número gigante (7:42–7:44).
- **Zoom-through por el "0"**: el número escala ~8x en 12 frames hasta que el interior del último "0" es la ventana; dentro hay un hyperspace de rayas azules que termina en "AIS+" (strip t0744).
- Logo 3D cromado AIS (imagen IA animada con Kling) con reflejos de piso → corte a negro → logo plano "AIS" con blur-in, subtítulo "AI Automation Society" tipeado y URL en mono espaciado (7:45–7:48). Etiquetas de sección abajo: "PHYSICS", "KINETIC TYPE", "SYSTEMS", "COMPOSITING", "BRAND".

### Ex 4 · Sizzle reel AIS Live desde 105 GB de material (9:11–9:42) · `examples/ex_4_contact.jpg`, `strips/ex_4_t0926.jpg`, `ex_4_t0927_step2.jpg`, `ex_4_t0936.jpg`, `ex_4_t0936_step3.jpg`
- Apertura: muro de capturas de Zoom en perspectiva, el logo "AIS" entra y "LIVE" cian con punto rojo se completa (9:12–9:13); zoom hacia una pantalla concreta (9:14.5–9:15.5): el muro se aleja a cientos de miniaturas y vuelve a entrar en otra.
- Frases reales de asistentes como subtítulos acumulativos palabra a palabra en mayúscula itálica con subrayado en la última palabra ("NEVER EVEN OPENED VS CODE. SIGNED THE DEAL."), cada palabra en el frame en que se pronuncia (9:19–9:22).
- **Túnel de pantallas**: el muro se curva en un cilindro y la cámara entra en dolly con rotación; cifras "20+ SPEAKERS" y "30+ SESSIONS" fijas al centro, frases del evento pegadas en las paredes del túnel (strip t0927_step2); un destello de luz barre el muro 2 frames antes de entrar (strip t0926 frames 6–7).
- "2 DAYS" condensada gigante sobre muro claro (9:30.5–9:32); talking head recuadrado (esquinas redondeadas) sobre campo de estrellas con subtítulo acumulativo (9:32.5–9:35.5).
- **Mosaico → logo**: flash blanco que decae a gris en ~6 frames, aparecen teselas-captura dispersas que vuelan y se ordenan formando "AIS LIVE" (gris + cian) en ~30 frames, incluido el punto rojo (strip t0936_step3). Luego zoom hacia el punto rojo con "YOUR SEAT" y end card "AIS LIVE · BUILD YOUR AI OS · OCTOBER 17–18, 2026 · VIRTUAL · [SAVE YOUR SEAT]" (9:39.5–9:41.5).
- Defectos que el mismo Nate señala: algún corte de voz torpe. Aun así el sentido del espacio 3D es lo notable.

### Ex 5 · Avocado toast estilo pizarra/dibujo a mano (11:30–11:56) · `examples/ex_5_contact.jpg`, `strips/ex_5_t1132.jpg`
- Pantalla partida 50/50: izquierda lienzo crema #F7F5EF con ilustración de línea, derecha el presentador; algunas escenas pasan a full screen (11:34–11:41, 11:46–11:50).
- Una mano con marcador (asset IA) "dibuja" cada elemento: el título de paso ("1 Toast it!", tipografía manuscrita con número en círculo verde) se escribe letra a letra siguiendo la punta del marcador, ~1 letra cada 1,5 frames (strip t1132, 12 frames para "Toast it!"). Los objetos aparecen con reveal de trazo (stroke-dashoffset) y luego se rellenan de color.
- Comparación ✗ "Soggy!" vs ✓ "Crispy!" lado a lado con flechitas curvas animadas; personajes kawaii (tostada, aguacate con cara). Pasos numerados 1–7 con check, final "Done!" con destellos.
- Lección: estilo explicativo infantil hecho solo con SVG + mano que sigue el trazo; muy barato y legible.

### Ex 6 · Spec ad Lululemon 9:16 (15:03–15:31) · `examples/ex_6_contact.jpg`, `strips/ex_6_t1507.jpg`, `ex_6_t1510.jpg`, `ex_6_t1512.jpg`
- Clips generados con IA (a partir de fotos reales del catálogo) de atletas en carrera de relevos; hilo conductor = bastón rojo.
- **Object-to-camera wipe**: cada atleta acerca/lanza el bastón al lente; el bastón crece de ~15 % a ~60 % del cuadro en ~12 frames (strip t1507), con motion blur, y corte duro al siguiente atleta que ya lo sostiene. Marcas de transición adicionales: logo circular rojo de marca que entra desde abajo como wipe circular (15:08, 15:14.5, 15:21).
- Tipografía de producto: nombre ("Align™", "Metal Vent Tech", "Define", "Swiftly Tech", "Scuba") blanco grande abajo a la izquierda + mini tarjeta blanca con thumbnail y nombre de prenda; entra por máscara izquierda→derecha (~8 frames, "Metal Vent" a medias en 15:09.5) y sale con fade + blur al pasar el bastón (strip t1510, frame 6).
- Clímax grupal "Everyone's in." con confeti (15:21–15:25) → catálogo sobre blanco: 3 productos aislados uno por uno, luego grilla de 7, "Shop the relay." → trazo rojo diagonal (el bastón como grafismo) → logo + "Pass the feeling." (15:25–15:30).
- Lección: un objeto físico recurrente como dispositivo de transición + claim ("Pass the feeling") que cierra la metáfora.

### Menciones sin analizar a fondo
- Avocado versión curso (12:55–13:20): cámara full → marco redondeado abajo a la derecha, listas de puntos grandes "Crisp the toast", "Season it", imágenes IA simples; limpio pero básico.
- Avocado short 9:16 (14:09–14:33): fondos cambiantes, texto grande tipo "TOAST IT", presentador recortado abajo; Nate reconoce que "no es ideal".
