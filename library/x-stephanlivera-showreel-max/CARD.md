# Ficha · x-stephanlivera-showreel-max

- **Fuente:** https://x.com/stephanlivera/status/2103315922098470926
- **Autor del video:** Claude Opus 5.5 (esfuerzo Max), prompt de una línea: "make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out."
- **Duración / formato:** 15.1 s · 1920x1080 @ 60fps · con audio (128 BPM)
- **Cortes detectados:** 9 (plano medio 1.51 s) + ~2 cortes no detectados dentro del montaje tipográfico (11.5 s y 11.95 s)
- **Ingerido:** frames/, cuts/, strips/, contact.jpg, beats.json + extra/ (tiras de 12 frames cada 1.5 s y tiras frame a frame de las transiciones clave)

## En una línea
Un showreel por capítulos (01 IDENTITY → 07 FIN) donde cada capítulo demuestra una competencia distinta (marca, easing, morphing, sistemas generativos, 3D, tipografía cinética) y todo el reel está atado por un HUD de "sala de edición" y cortes clavados al beat; se ve de alto nivel porque cada transición nace de la forma del plano anterior (estrella → punto → iris, letras → puntos → filas de easing, punto final → pantalla roja).

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 0–1.9 s de arranque lento (un solo objeto al centro); 1.9–9 s un capítulo cada ~1.9 s (= 1 compás de 128 BPM: 1.88, 3.48, 5.63, 7.50); 9–11.2 s el 3D respira (la música baja ~10 dB); 11.25–13.08 s montaje tipográfico a medio beat (0.234 s por palabra, 5 palabras + "NEVER" y "LINEAR." sostenidas 1 beat); 13.08–15.1 s placa final quieta. Todos los cortes caen a ±1–2 frames del beat (1.883 vs 1.869; 7.50 vs 7.488; 12.65 vs 12.639; 13.083 vs 13.107). |
| Transiciones | 1.88 **punto → iris doble**: la estrella se contrae a un punto (4 frames), aparece un disco crema con borde cromático violeta que crece (≈6 frames) y dentro un disco rojo (≈10 frames) que llena el cuadro, mientras "CLAUDE" sube desde la línea base con máscara. 3.4 **letras → puntos**: C-L-A-U colapsan una a una en puntos negros y "DE" se queda un frame más. 3.48 **barrido diagonal** rojo→crema (borde con degradé suave, ~0.35 s) mientras los puntos rebotan en arco con estela. 5.63 **convergencia**: las 6 bolas de easing vuelan a un punto azul y **corte a fondo azul** donde ese punto es el círculo del morph. 7.50 **cambio de fondo sin cambiar el objeto** (cuadrado crema sobre azul → sobre negro). 7.6 **subdivisión**: el cuadrado se parte en 3x3 y se expande en baldosas Truchet. 9.4 grilla de puntos → plano 3D. 11.1 **estallido de partículas radial (hiperespacio)** a negro. 11.25–12.65 **cortes duros** con cambio de color de fondo por palabra. 13.0 **zoom-through al punto final de "LINEAR."** (≈10 frames, `power4.in` con desenfoque de las letras) → pantalla roja → anillo de onda + logo. |
| Cámara | Casi todo es cámara fija centrada (plano "de estudio"); el movimiento de cámara se reserva para el 3D (9.5–11 s, rotación orbital del volumen de puntos, focal 1400 en el HUD) y para el zoom final al punto. |
| Easing / física | Didáctico y variado a propósito: rotación de la estrella con overshoot (0.6–1.2 s), rebote con squash en los puntos (3.5 s), carrera de 6 curvas (linear, ease-in-out, expo-out, back-out, elastic, bounce; "same distance · same duration (0.94s)"), morph con resorte subamortiguado ("SPRING F=2.0 ζ=0.30" escrito en el HUD, se ve el wobble del triángulo/estrella), estela de desenfoque direccional en todo lo rápido (bolas, letras, "IN."). |
| Tipografía | Grotesca extendida y negra (tipo Druk Wide / Monument Extended) para "CLAUDE" y "EASE/OUT/NEVER"; variable de ancho (se ve "CLAUDE" comprimiéndose y expandiéndose letra por letra a 2.3–3.2 s, eje `wdth`); serif itálica fina ("motion designer", "Six ways to get from A to B."); mono pequeña con tracking amplio para todo el HUD. Palabras terminadas en punto de color ("IN.", "OUT.", "LINEAR." con punto rojo). |
| Composición | Objeto único al centro con muchísimo aire; HUD en las 4 esquinas con escuadras (título "CLAUDE · MOTION REEL — 2026", capítulo "02 — EASING", timecode, "60 FPS", "128 BPM", indicador "BAR 3/8" y barra de progreso abajo a la izquierda). Solo el capítulo de easing usa layout de tabla (filas alineadas a la izquierda). |
| Color / textura | Paleta de 5 tonos que rota por capítulo: negro tinta #0F0F10, rojo coral #F04A3A, crema #F2EFE8, azul eléctrico #2F2FF0, lima #E0FF3F (solo en "NEVER"). Sin grano; aberración cromática violeta solo en el iris de 1.9 s; desenfoque de movimiento como textura. |
| Sonido | Pista electrónica de 128 BPM: riser 0–1.9 s (de −14 a −4 dB), entra el groove en el iris (1.88), breakdown bajo el 3D (9.5–10.9 s), reentrada en 11.0 s para el montaje tipográfico, último golpe en 13.1 s = logo, cola de 2 s. Los "hits" de beats.json (11.238, 11.935, 12.167, 12.411, 12.632, 13.108) coinciden con cada palabra. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.00–1.88 | "01 — IDENTITY": punto rojo en anillo → rayos que se abren en estrella de 12 brazos, texto circular "SHOWREEL 2026 · CLAUDE · MOTION DESIGN" girando | Crecimiento radial con stagger por brazo, rotación con overshoot, texto en trayectoria circular | La estrella se contrae a un punto (4 frames) → iris |
| 2 | 1.88–3.48 | Iris crema + rojo; "CLAUDE" sube desde la base; el ancho de cada letra ondula; "motion designer" en itálica | Iris doble con aberración cromática; fuente variable (`wdth`) animada en ola | Letras colapsan en puntos + barrido diagonal a crema |
| 3 | 3.48–5.63 | "02 — EASING": "Six ways to get from A to B." 6 filas con ícono de curva; las bolas corren A→B con estela | Carrera de curvas comparadas (misma distancia, 0.94 s) | Las 6 bolas convergen a un punto azul |
| 4 | 5.63–7.50 | "03 — MORPHING" en azul: círculo → triángulo → estrella → cuadrado; 12 satélites alrededor cambian de forma en sincronía; trazos rojos fantasma de los estados intermedios; lectura "MORPH CIRCLE → TRIANGLE · SPRING F=2.0 ζ=0.30" | Morph de path con resorte, satélites que repiten el morph (eco), capas de onion-skin | Mismo cuadrado, fondo pasa a negro (corte de fondo) |
| 5 | 7.50–9.40 | "04 — SYSTEMS": el cuadrado se divide 3x3 y se expande en baldosas Truchet; ondas de rotación en rojo recorren la grilla ("TRUCHET × 153 · 3 WAVES · SEED 0x2A") | Sistema generativo en grilla, ola de rotación con retraso por distancia | La grilla se reduce a puntos |
| 6 | 9.40–11.25 | "05 — DEPTH": plano de puntos 3D que se enrolla en esfera/cilindro → toro ("VERTICES 576 · FOCAL 1400 · ROT.Y 025.0°") → estallido radial | Nube de puntos con proyección en perspectiva, morph de volumen, partículas hiperespacio | Negro de 2–3 frames → corte |
| 7 | 11.25–13.08 | "06 — KINETIC TYPE": EASE (rojo) / IN. (negro) / EASE (azul sobre crema) / OUT. (azul) / NEVER (lima, letras cayendo + marquesina de "NEVER" en contorno) / LINEAR. (negro, subrayado que se traza) | Montaje a medio beat; cada palabra con entrada distinta (ancho variable + RGB split, blur lateral, letras desde abajo con blur vertical, caída con rotación) | Zoom-through al punto rojo de "LINEAR." |
| 8 | 13.08–15.06 | "07 — FIN": onda circular, la estrella/asterisco negra gira y se asienta con confeti de puntos de color; "CLAUDE" entra con desenfoque; "motion designer"; línea con "SHOWREEL 2026 · 15 SECONDS · EVERY FRAME WRITTEN IN CODE · AVAILABLE FOR NEW PROJECTS" | Anillo de onda, rotación con overshoot, placa de créditos | Fin (placa quieta ~1.5 s) |

## Técnicas reutilizables → TECHNIQUES.md
- **Zoom-through al punto final** (13.0 s): el punto de color que cierra una palabra es la puerta a la escena siguiente.
- **Letras que se vuelven puntos** (3.3–3.6 s): corte por coincidencia de forma; lo que era texto pasa a ser el objeto del capítulo siguiente.
- **Carrera de curvas** (3.5–5.6 s): demostración de easing legible para cualquiera.
- **Montaje tipográfico a medio beat** (11.25–13.08 s): una palabra por corchea, fondo distinto por palabra, entrada distinta por palabra.
- **HUD de capítulos** (todo el reel): esquinas con capítulo, timecode, BPM y compás; convierte una colección de demos en una pieza con sistema.
- **Ola Truchet** (7.5–9.4 s): grilla generativa con rotación propagada por distancia.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Continuidad de forma en 6 de 8 transiciones** (medir: % de cortes donde un elemento del plano A sobrevive o se transforma en el plano B; aquí ~75 %).
- **Sincronía con el beat a ±2 frames** en los 9 cortes (medir: diferencia corte–beat más cercano en beats.json).
- **Un sistema visual constante** (HUD, 5 colores, 3 familias tipográficas) que deja variar todo lo demás sin que parezca un collage.
- **Amplitud demostrada**: 7 competencias en 15 s sin repetir técnica.
- Debilidad: el montaje tipográfico final es la parte más "cliché" (ver comparación) y el 3D (9.4–11.2 s) queda algo pequeño en cuadro.

## Comparación con los otros dos reels del mismo prompt
- **Frente a x-himanshu-showreel-sound**: ambos convierten el prompt en "enseñar principios de animación" (easing, squash, spring) y terminan en "CLAUDE + motion designer + disponible para proyectos"; los dos usan un punto de color como protagonista y un montaje de palabras sueltas sobre el beat (aquí EASE/IN/OUT/NEVER/LINEAR; allá BOUNCE/STRETCH/SPIN/SNAP). Este gana en amplitud técnica (morph, generativo, 3D) y en precisión de sincronía; himanshu gana en claridad narrativa (las anotaciones manuscritas explican cada principio) y en calidez.
- **Frente a x-robj3d3-showreel-xhigh**: robj leyó el prompt como "demuestra que sabes hacer un promo de producto" (SaaS ficticio, UI oscura con brillo rojo); este lo leyó como "demuestra oficio puro". Comparten la estructura de 128 BPM, el primer gran reveal a ~1.9 s, el último golpe a ~13.1 s con placa final de 2 s, las palabras con punto final y el zoom-through como transición estrella.
- **Veredicto**: es el mejor de los tres como referencia de oficio (variedad + sistema + sincronía). Copiar el HUD y la continuidad de forma; no copiar el orden de capítulos ni el montaje final de palabras.
