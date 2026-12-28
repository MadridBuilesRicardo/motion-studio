# Ficha · x-himanshu-showreel-sound

- **Fuente:** https://x.com/himanshutwtxs/status/2103495232637882858
- **Autor del video:** Claude Opus 5.5 (esfuerzo Max, "sound ON"), prompt de una línea: "make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out"
- **Duración / formato:** 15.1 s · 1920x1080 @ 30fps · con audio (128 BPM)
- **Cortes detectados:** 6 (plano medio 2.15 s) + ~2 cambios no detectados (STRETCH → SPIN a ~4.75 s; follow-through → dial a ~10.9 s)
- **Ingerido:** frames/, cuts/, strips/, contact.jpg, beats.json + extra/ (tiras de 12 frames cada 1.5 s y una tira frame a frame del paneo rápido de 8.4 s)

## En una línea
Un reel-lección: una pelota azul recorre los principios clásicos de animación (spacing, squash & stretch, stagger, easing, follow-through, anticipation) y cada principio se **anota a mano sobre la imagen** como si un profesor marcara el cuadro; se ve de alto nivel porque la pelota es el hilo de continuidad de todo el reel (rebota, se vuelve el punto de "MOVE.", la cabeza de la cadena, el centro del dial y el punto final de "CLAUDE.").

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Dos respiraciones largas (0–3.77 s pelota + titular; 5.53–8.40 s lección de easing) separadas por una ráfaga de palabras a medio/un beat (3.77 BOUNCE, 4.23 STRETCH, ~4.75 SPIN, 5.17 SNAP). Cortes a ~40 ms del beat de forma constante (3.77/3.724, 4.23/4.193, 5.17/5.132, 8.40/8.413, 13.13/13.108): sincronía real con una latencia fija. |
| Transiciones | 1.9 **match cut pelota → punto**: la pelota aterriza y se queda como el punto de "MOVE."; las letras suben desde la línea de suelo. 3.77 **corte duro a oscuro** con las letras de BOUNCE cayendo desde arriba con desenfoque vertical y rebote. 4.23 STRETCH entra estirado en X con desenfoque horizontal (≈6 frames). ~4.75 SPIN: cada letra gira en Y (rotateY 450°). 5.17 **flash de 1 frame** (fondo rojo con "SNAP" negro inclinado) y luego SNAP rojo sobre oscuro con guías de construcción. 5.53 **persiana escalonada**: 5–6 bandas horizontales en degradé de grises suben y revelan el fondo claro (≈8 frames). 8.40 **paneo rápido (whip)** con desenfoque horizontal fuerte y panel oscuro con borde en degradé que empuja desde la derecha (≈5 frames a 30fps). 10.3–10.9 **la grilla de puntos rota en 3D** y se encoge en un cuadrado azul. 12.6 **anticipación**: el punto se aplasta y sale disparado hacia arriba fuera de cuadro; vuelve a caer. 13.13 **iris de anillos concéntricos** (4–5 anillos grises) desde el punto azul, revela el fondo claro. |
| Cámara | Fija; el único movimiento de cámara es el paneo rápido de 8.4 s y la rotación 3D de la grilla (10.3–10.9 s). |
| Easing / física | Es literalmente el contenido: onion-skin del arco de la pelota con espaciado que se cierra en el vértice ("slow in, slow out"), squash al tocar suelo, stretch en el aire, stagger de 45 ms por letra con overlap, rebote "gravity-ish", elastic en STRETCH, "no ease. on purpose." en SNAP (aparece sin interpolar, como contraste), curva lineal vs. ease-in-out dibujada en un gráfico posición/tiempo con cajas fantasma que muestran el espaciado, cadena de follow-through (cada punto sigue al anterior con retraso), dial de 0→100 % que carga la anticipación. |
| Tipografía | Grotesca condensada muy negra (tipo Anton / Bebas Neue Pro Bold) en mayúsculas para todos los titulares; las anotaciones en **manuscrita** (tipo Caveat/Kalam) en azul (lo correcto) y rojo (lo incorrecto o el impacto: "squash!", "linear = robotic" tachado); mono diminuta para timecode y etiquetas de capítulo. Letras que entran con rotación aleatoria y se enderezan. |
| Composición | Composición de pizarra: objeto o titular centrado, anotación al costado con flecha dibujada apuntando al detalle; timecode arriba a la derecha; **barra de línea de tiempo abajo** con marcadores y etiqueta del capítulo actual ("spacing", "type", "easing", "follow-through", "anticipation", "hello") y un cabezal que avanza. |
| Color / textura | Dos mundos que alternan: papel gris claro con viñeta suave (#EDEDED → #D8D8D8) y pizarra oscura #1B1D22 con grilla de puntos. Acentos: azul #2F7BF5 (la pelota, lo correcto) y rojo #F2334A (errores, SNAP, campo repelido). Sin grano; desenfoque de movimiento fuerte en todas las entradas rápidas. |
| Sonido | 128 BPM, "sound ON": arranque casi en silencio (−44 dB a 0 s), sube hasta el primer titular (~2 s, la sección más fuerte llega con la tipografía), baja 5–6 dB durante la lección de easing (5.5–8.3 s), vuelve fuerte en el paneo de 8.4 s, golpe en 13.108 = iris final. Los hits densos 1.85–3.26 s coinciden con las letras cayendo una por una. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.00–1.95 | Línea de suelo que se traza; pelota azul cae y rebota dejando círculos fantasma; notas "slow in, slow out", "squash!", "stretch" | Onion-skin del arco, squash & stretch, anotaciones manuscritas con flecha | La pelota aterriza y se vuelve el punto del titular |
| 2 | 1.95–3.77 | "I MAKE THINGS / MOVE." letras que caen/suben con rotación y se asientan; subrayado azul que se traza; notas "stagger: 45ms", "overlap" | Stagger por letra con rotación aleatoria, máscara desde la línea base, subrayado con stroke-dashoffset | Corte duro a oscuro |
| 3 | 3.77–4.23 | "BOUNCE" letras cayendo con blur vertical y rebote; "gravity-ish" | Caída con rebote por letra | Corte |
| 4 | 4.23–4.75 | "STRETCH" azul, estirado en X que se recoge; "elastic" | scaleX elástico + blur horizontal | Corte |
| 5 | 4.75–5.17 | "SPIN" blanco, letras girando en Y; "rotateY 450°" | Rotación 3D por letra | Flash rojo de 1 frame |
| 6 | 5.17–5.53 | "SNAP" rojo sobre oscuro con guías rojas de construcción; "no ease. on purpose." | Aparición sin interpolación (steps) como contraste | Persiana escalonada hacia arriba |
| 7 | 5.53–8.40 | Gráfico posición/tiempo: línea recta + "linear = robotic"; caja que avanza dejando cajas fantasma equiespaciadas; cursor arrastra manijas → curva en S; texto rojo tachado, "ease in-out ✓", cajas que se agrupan en los extremos, "spacing!" | Editor de curvas en vivo con cursor; onion-skin de espaciado | Paneo rápido con blur a oscuro |
| 8 | 8.40–10.90 | Grilla de puntos oscura; cadena de puntos azules que barre en arcos; los puntos de la grilla alrededor de la cabeza se desplazan y se vuelven rojos; "follow-through" | Cadena con retraso por eslabón + campo de repulsión | La grilla gira en 3D y se encoge |
| 9 | 10.90–13.13 | Dial HUD con punto azul al centro, anillo de progreso 2 %→100 %, puntos del borde que se encienden; "anticipation"; el punto se aplasta y sale disparado | Contador + anillo de progreso + anticipación | Iris de anillos concéntricos desde el punto |
| 10 | 13.13–15.06 | "CLAUDE." sube desde abajo; "MOTION DESIGNER" letras caen con rotación; el punto azul aterriza con squash como punto final; "open to new projects" se escribe a mano con flecha | Stagger por letra, match con la pelota, anotación manuscrita | Fin (pelota rebotando suave) |

## Técnicas reutilizables → TECHNIQUES.md
- **Anotaciones manuscritas que explican el movimiento** (0.5–14 s): la capa de notas convierte el reel en argumento y hace legible la intención de cada animación.
- **Protagonista único que cruza todo el reel** (la pelota): pelota → punto del titular → cabeza de la cadena → centro del dial → punto final.
- **Editor de curvas en vivo** (5.5–8.4 s): un cursor arrastra las manijas y el objeto de abajo cambia su espaciado en directo.
- **Línea de tiempo con capítulos** (todo el reel): barra inferior con cabezal y etiqueta del principio actual.
- **Persiana escalonada** (5.53 s): bandas horizontales en degradé de grises como transición de oscuro a claro.
- **"No ease, on purpose"** (5.17 s): un plano sin interpolación como contraste dentro de un reel lleno de easing.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Concepto claro**: cada plano demuestra y nombra un principio (medir: ¿un espectador sin formación puede decir qué principio vio en cada plano? Aquí sí, porque está escrito).
- **Continuidad del protagonista** en 5 de 10 planos.
- **Sincronía constante** (todos los cortes a ~40 ms del beat, es decir, desfase fijo y no aleatorio).
- **Contraste de mundos** (papel claro / pizarra oscura) que marca capítulos sin necesidad de títulos.
- Debilidades: 30 fps (el desenfoque tapa parte del tirón en los movimientos rápidos); la ráfaga BOUNCE/STRETCH/SPIN/SNAP es la sección más previsible; poca profundidad (casi todo es 2D plano).

## Comparación con los otros dos reels del mismo prompt
- **Frente a x-stephanlivera-showreel-max**: mismo punto de partida (el reel como lección de principios de animación, punto de color como hilo, palabras sueltas al beat, cierre "CLAUDE + motion designer + disponible"). Stephan muestra más oficio (morph, sistema generativo, 3D, HUD de capítulos, 60 fps) y sincronía más fina; este explica mejor: las anotaciones manuscritas y el editor de curvas hacen que el espectador **entienda** por qué algo se siente bien, y la pelota da un hilo narrativo más fuerte que los capítulos de stephan.
- **Frente a x-robj3d3-showreel-xhigh**: robj abandona el "yo como motion designer" y hace un anuncio de SaaS; este es el polo opuesto (didáctico, cálido, casi sin marca). Comparten 128 BPM, reveal inicial a ~1.9 s, zoom/iris desde un punto, anillos concéntricos, golpe final a ~13.1 s y placa quieta de 2 s.
- **Veredicto**: segundo lugar como showreel, pero **el mejor concepto** de los tres y el más directamente aplicable a hackü (microaprendizaje: explicar mientras se muestra). Copiar la capa de anotaciones y el protagonista único; no copiar la ráfaga de verbos en mayúsculas ni el "open to new projects".
