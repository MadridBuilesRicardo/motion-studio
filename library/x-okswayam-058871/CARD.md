# Ficha · x-okswayam-058871

- **Fuente:** ~/Desktop/projects/Cloudflare/asset/ok_swayam-2058871615107260416.mp4 (post de X de @ok_swayam; spot de lanzamiento de "NovoAgent", agente de IA para ventas inmobiliarias)
- **Duración / formato:** 111,0 s · 3840x2160 @ 50 fps · 16:9 · con audio (música ~128 BPM según beats.json; voz en inglés transcrita con faster-whisper medium → `transcript.md`, 30 frases)
- **Cortes detectados:** 22 por scdet (plano medio 4,82 s). **Ojo:** el detector no ve la mayoría de los cambios porque casi todos son a blanco o con blur suave; en las hojas a 2 fps hay ~110 cambios de plano (≈1 por segundo).
- **Ingerido:** 27-dic-2026 · frames/, cuts/, strips/, contact.jpg, beats.json. Hojas densas extra (10–12,5 fps) de 12,0 s, 26–28 s, 28–31 s, 34,6 s, 48 s, 61 s, 96,6 s y 101,5 s.

## En una línea
Explicador SaaS de 111 s en "tipografía cinética + UI de cristal": el texto de la voz va en pantalla palabra a palabra (cada frase entra grande y se encoge sola) y entre frases hay objetos de UI con física (píldoras extruidas que se voltean con un golpe, abanicos de tarjetas, un micrófono que estalla). Se ve caro por la constancia del sistema (un solo blanco, un solo azul, un solo gesto de escala), no por los efectos en sí.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | ~1 cambio de plano por segundo durante todo el video; las frases cortas ("Exactly", 48,32–48,96 s = 0,64 s) duran 0,5–0,7 s, y las de UI 1,5–4 s. Respira en el dashboard (81–89 s, la UI más larga) y en el cierre de marca (105–108 s). Solo 7 de los 22 cortes detectados caen a ≤60 ms de un beat: el corte lo marca la voz, no la música. |
| Transiciones | 1) corte duro de frase a frase sobre blanco (la mayoría); 2) etiqueta de tabla que crece y se vuelve el plano (Renter → píldora "Buyer", 27,7–28,0 s); 3) volteo en Y de una píldora golpeada por una bola (Buyer→Seller 29,3–29,8 s; AI Driven→Human Led 96,8–97,8 s); 4) estallido hacia cámara: los avatares alrededor del mic salen hacia afuera con blur de movimiento en 3 frames de 50 fps (52,92–52,96 s) y el mic queda solo sobre fondo azul desenfocado y colapsa a un punto (53,0–53,06 s); 5) tarjeta sola que se multiplica en abanico diagonal 3D (61,6–62,4 s); 6) corte duro de mapa cenital a mapa en contrapicado con el mismo pin (73,12 s); 7) zoom-out de una píldora a la tubería completa de 4 píldoras unidas por líneas (98,1–98,4 s). |
| Cámara | Casi no hay cámara: la "cámara" es la escala del texto. Las UIs grandes (CRM 24–26 s, dashboard 79–89 s) van inclinadas en perspectiva (rotateX ~25°, rotateZ ~-8°) con deriva lenta y pase a primer plano de un módulo con desenfoque del resto (84,6–85 s). Mapa con tilt 3D y anillo de onda bajo el pin (74,9 s). |
| Easing / física | La frase entra a ~2× y baja a 1× con desaceleración fuerte en ~0,4 s (medido en "Exactly": 102 px → 78 → 67 → 61 → 58 px de ancho en pasos de 0,08 s), deriva casi quieta, y sale acelerando (en "where revenue leaks": 160 → 154 → 144 → 126 px en los últimos 0,24 s). Equivale a `expo.out` de entrada + `power2.in` de salida. Las píldoras tienen grosor (borde extruido naranja/verde visible al girar) y se asientan con 2–3 oscilaciones de ±5° (28,1–28,9 s). Las letras de "Buyer" llegan desalineadas en Y/rotación (ola) y se alinean en ~0,3 s. |
| Tipografía | Grotesca geométrica sans (tipo Manrope/General Sans), peso regular-medium, minúsculas, ~3,5 % de la altura del cuadro, siempre centrada. Color en degradado horizontal cian → azul (o por palabra: "every" sólido, "day" desvanecido, 50,8 s). Tres modos de entrada: (a) corte a 2× con encogimiento; (b) barrido horizontal con smear de 1 frame ("where revenue leaks" 48,96 s, "Re-engagement" 31,2 s); (c) máquina de escribir con caret azul a ~12–15 caracteres/s mientras la frase se encoge ("millions every year" 12,0–12,8 s; "seamlessly", "converted" 63–64,6 s; "two global leaders" 77–78 s). Un ícono puntúa el final de la frase (reloj a 12,72 s, ✦ girando tras "without smart" 30,9 s). El cierre cambia a navy y negrita ("start / transforming / business" 101,9–103 s) para marcar el tramo final. |
| Composición | Un solo elemento en el centro casi siempre. Las UIs se muestran como objetos flotantes con sombra suave, nunca como pantalla completa. Escala de las fichas de UI: pequeñas en el cuadro (texto ilegible a 1080 p en dashboards y burbujas de chat). |
| Color / textura | Blanco y azul cielo dominantes con "mesh" pastel desenfocado (blobs azul/rosa/lavanda) de fondo; cada capítulo tiene un color de campo: melocotón (problema, 9–13 s), amarillo (Buyer), verde (Seller, Deal Closed 66 s, chat "Live" 79 s), rosa (resultados 99–102 s). Cristal esmerilado en tarjetas y en el orbe del logo. Dos insertos fotorreales (ramas en flor 2,3–4 s, videollamada en un salón 64,6–66 s) rompen la abstracción. |
| Sonido | Música electrónica suave ~128 BPM bajo una voz en off en inglés (transcrita en `transcript.md`). La voz va casi pareja: una frase cada 2–5 s de 0 a 109 s; los cortes siguen a la voz, no a la música. SFX sin verificar. |

## Guion de la voz (de `transcript.md`)
| Tramo | Tiempo | Qué dice |
|---|---|---|
| Contexto | 0–5 s | "AI is reshaping every industry. Real estate is no exception." |
| Dos dolores | 5–34 s | La IA no reemplaza al corredor; resuelve dos problemas: leads que llegan 24/7 y se pierden en horas sin seguimiento, y un CRM lleno de leads dormidos. |
| Producto | 34–70 s | "Novo Agent is your AI workforce…": agentes que atienden por WhatsApp, SMS, email y llamadas; el corredor se enfoca en cerrar. |
| Prueba social | 70–80 s | Respaldo de dos grupos del sector; "already live". Sin cifra concreta. |
| Plataforma y confianza | 80–99 s | Visibilidad en tiempo real (conversaciones, estado del lead, métricas); partner oficial de Meta; "you decide where AI stops and human action begins". |
| CTA | 99–109 s | Tres imperativos ("Scale… Grow… Maximize…") → "in seven days" → "Book your live demo today." |

- Lección: el arco problema → producto → prueba → control humano → CTA está bien, pero 34 s de dolores sin mostrar producto es largo, y la prueba social no trae cifra; por eso el tramo 70–100 s se siente monótono.

## Planos (lista)
| # | t (s) | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0,0–2,3 | ✦ azul que crece desde un punto sobre blanco | aparición desde punto | corte a foto |
| 2 | 2,3–4,0 | Foto de ramas teñida de azul + barra de búsqueda que escribe "reshaping every industry" | máquina de escribir en UI | corte a blanco |
| 3 | 4,0–6,0 | Fila de chips de industrias (Finance, Real Estate, Media) que pasa; uno se ilumina | carrusel con énfasis | velo cian |
| 4 | 7,0–8,0 | Llave azul con estelas de luz | ícono-símbolo | corte |
| 5 | 8,0–9,0 | "but in real estate", "AI", "isn't about", "replacing" | frase que se encoge | corte |
| 6 | 9,0–10,5 | 4 avatares en fila | fila de personas | corte a blanco |
| 7 | 10,5–12,0 | "its about solving" → "!" → chips "Problem #1/#2" sobre melocotón | frase + chips | corte |
| 8 | 12,0–12,9 | "millions every year" escrito + reloj | máquina de escribir + ícono | corte |
| 9 | 12,96–13,6 | Ficha 3D "1" que entra de canto (rotY 90→0 en ~0,24 s) | ficha numerada extruida | corte |
| 10 | 14,0–17,5 | Panel "AI Captured Lead" en perspectiva con burbujas de WhatsApp/correo/llamada perdida alrededor | constelación de mensajes | corte |
| 11 | 17,5–19,5 | Chips "Immediate" / "Consistant" (sic) que caen y se apilan | chips que caen | corte |
| 12 | 19,5–21,0 | Bombillo 3D rodeado de preguntas ("Is it negotiable?") | constelación | corte |
| 13 | 21,0–23,0 | ícono + "within hours"; ficha "2"; "Your" → "CRM" | frase + ficha | push de esquina azul |
| 14 | 23,5–27,7 | CRM en perspectiva → filas de tabla con tags; "Renter" crece | UI inclinada → etiqueta que salta | la etiqueta se vuelve el plano |
| 15 | 27,9–30,2 | Píldora "Buyer" extruida sobre amarillo; bola la golpea; voltea a "Seller" sobre verde | golpe que voltea la píldora | la píldora se va de canto |
| 16 | 30,2–36,0 | "without smart ✦", "Re-engagement", "millions", "are left on the table" | frase que se encoge / smear | corte |
| 17 | 36,0–40,5 | Wordmark NovoAgent negro → orbe de cristal con anillo y destellos | logo-orbe | corte |
| 18 | 40,6–44,5 | "built specifically for" → tarjeta "Real estate / Developers" | frase + UI | corte |
| 19 | 44,5–48,0 | "to solve both problems and beyond" → pieza de puzzle → tubería de 5 etapas (Lead In → Deal Closed) en perspectiva que se aplana | pipeline que se aplana | corte |
| 20 | 48,0–51,0 | "And we know / Exactly / where revenue leaks / everyday" | frase que se encoge | corte |
| 21 | 51,0–53,0 | Mic en orbe → mic con 4 avatares; los avatares estallan hacia cámara | estallido hacia cámara | el mic colapsa a punto |
| 22 | 53,0–57,0 | X → cápsula vertical que pasa canales (WhatsApp, iMessage, correo) cada ~0,5 s → dock de 4 íconos | ranura vertical → dock | corte |
| 23 | 57,0–60,0 | Caret → "…flexible payment pl" → tarjetas de Q&A de cristal | máquina de escribir → UI | corte |
| 24 | 60,1–62,4 | Contacto "Sarah Williams · Cold" → "Reactivated" → abanico diagonal de 8 contactos de colores | tarjeta que se multiplica | corte |
| 25 | 62,9–64,6 | "seamlessly", "convert(ed)" | máquina de escribir | corte a foto |
| 26 | 64,6–66,0 | Videollamada de cristal sobre foto de salón | UI sobre foto real | corte a verde |
| 27 | 66,0–72,0 | ✓ "Deal Closed"; "AI Handling…"; "consistently", "at scale", "Backed by" | ícono + frase | corte |
| 28 | 72,0–76,5 | Tarjeta de cliente que cae sobre mapa cenital → contrapicado con pin y onda | mapa en tilt | corte |
| 29 | 76,5–79,0 | "two global leaders in the industry" | máquina de escribir | corte a verde |
| 30 | 79,0–81,0 | "• Live" + chat que se puebla de burbujas | conversación en vivo | blur de movimiento |
| 31 | 81,0–89,0 | Orbe con logo → dashboard en perspectiva, recorrido por módulos | recorrido de UI | corte |
| 32 | 89,1–93,0 | Insignia Meta → tarjeta "Official Meta partner" → "Security", "Compliance" sobre azul | insignia + frases | corte |
| 33 | 93,0–95,3 | "are at the core of what we do." | frase | corte |
| 34 | 95,3–98,4 | Asterisco de cristal → píldoras de etapa (AI Lead Qualification → Opportunity Identification → Deal Conversion) golpeadas por bola → tubería de 4 | golpe que cambia el estado | zoom-out a tubería |
| 35 | 99,1–101,8 | Barras de progreso sobre rosa: Revenue Scaling, Pipeline Expansion Growth, Broker Performance | barras que se llenan | corte a blanco |
| 36 | 101,9–103,3 | "start transforming business" en navy; círculo 18 → "7 days" | cambio de color de cierre | corte |
| 37 | 103,5–105,0 | Botón "Book a demo" entra con blur y se encoge | CTA | corte |
| 38 | 105–108,5 | Wordmark NovoAgent que se encoge | logo | negro hasta 111 s |

## Técnicas reutilizables → TECHNIQUES.md
- Frase que entra grande y se encoge sola (dolly-out tipográfico) + variantes smear y máquina de escribir.
- La etiqueta de la tabla se vuelve el plano (tag → píldora extruida a pantalla completa).
- Golpe de bola que voltea la píldora (cambio de estado con física).
- Zoom-through / estallido: los vecinos salen hacia cámara y el elemento central queda (refina la familia de zoom-through).
- Tarjeta que se multiplica en abanico diagonal (refina Pila / abanico).

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Un solo gesto repetido con disciplina:** todas las frases usan la misma curva de escala (2×→1× en ~0,4 s, deriva, salida acelerada). Medible: ancho del texto por frame en 3 frases distintas debe dar la misma curva normalizada.
- **El estado cambia con física, no con fundido:** las etiquetas cambian por un golpe (bola) y un volteo en Y con grosor visible. Medible: en la tira hay ≥1 frame de canto (ancho ≤15 % del original).
- **Color por capítulo:** cada concepto tiene su campo de color (amarillo=comprador, verde=vendedor/cerrado, rosa=resultados). Medible: tono dominante por tramo.
- **El objeto de datos se vuelve el plano** (Renter → Buyer): conecta la UI con el concepto sin corte.

## Lo débil (honesto)
- **Largo y monótono:** 111 s con ~40 tarjetas de "palabra sola sobre blanco"; a partir de ~70 s el gesto se gasta. Para nosotros: ≤45 s o reservar el gesto para 6–8 frases.
- **UI ilegible:** dashboards, chats y tablas van chicos e inclinados; a 1080 p no se lee casi nada (85–89 s). Rompe nuestra regla de UI legible.
- **Estética genérica de IA:** blobs pastel desenfocados, cristal esmerilado, asterisco de cristal (95,3 s), destellos ✦. Es el "blob de IA" de la sección F, y el cristal choca con la marca hackü (🚫 liquid glass).
- **Cortes no amarrados a la música** (7/22 cerca del beat) y errata en pantalla ("Consistant", 18–19 s).
- Avatares y videollamada de stock.
