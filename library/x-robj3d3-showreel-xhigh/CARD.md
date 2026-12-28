# Ficha · x-robj3d3-showreel-xhigh

- **Fuente:** https://x.com/robj3d3/status/2103875898349088830
- **Autor del video:** Claude Opus 5.5 (esfuerzo xhigh), de una sola pasada incluido el audio, con el prompt de una línea: "make a dynamic 15-second motion graphics video that shows what an incredible motion designer you are, like it's your showreel for a résumé. go all out."
- **Duración / formato:** 15.1 s · 1920x1080 @ 60fps · con audio (128 BPM)
- **Cortes detectados:** 7 (plano medio 1.88 s); la mayoría de los cambios de escena son transiciones continuas (desenfoque, inclinación 3D, flash) que el detector no marca
- **Ingerido:** frames/, cuts/, strips/, contact.jpg, beats.json + extra/ (tiras de 12 frames cada 1.5 s y una tira frame a frame del zoom a la llama)

## En una línea
En vez de un reel de técnicas, Opus hizo un **promo de producto** para un SaaS inventado ("SuperX", crecer en X): gancho de cuatro palabras, logo que se enciende, tres beneficios con UI animada, contador de cifras y CTA; se ve de alto nivel por el acabado (brillo cálido, profundidad de campo, UI en 3D, desenfoques motivados) más que por la variedad de técnicas.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Gancho de 4 palabras a ~0.45 s cada una (Post. 0–0.45 / Hope. 0.45–0.88 / Refresh. 0.88–1.35 / Repeat. 1.35–1.75, sobre los hits 0.453, 0.917, 1.393); logo 1.9–3.7 s; tres beneficios de ~2.4 s (3.8–6.2, 6.2–8.5, 8.5–11.2); cifras 11.3–13.1; placa final 13.1–15.1. Sincronía parcial: el gancho y el final (12.32 vs hit 12.295; 13.13 vs hit 13.096) caen en el golpe; 1.88, 3.70 y 11.30 no. |
| Transiciones | 0.45/0.88/1.35 **cambio de palabra con glitch**: la palabra nueva entra grande, desenfocada y con separación RGB (3–4 frames) y se asienta. 1.75 **apagado de tubo CRT**: todo el cuadro colapsa a una línea horizontal → un punto (≈8 frames). 1.88 **flash + onda de anillos concéntricos + chispas**: nace la llama. 3.6 **zoom-through a la llama** (≈9 frames, llena el cuadro de amarillo) → **iris que se abre** en un agujero con borde viñeteado hacia el muro de tarjetas (≈0.3 s). 5.3 y 6.2 **rack focus**: el muro entero se desenfoca y la tarjeta se transforma en la siguiente (tuit viral → borrador → calendario). 8.5 **inclinación 3D**: el calendario rota en X hacia el suelo y sus celdas se levantan como barras 3D. 11.30 **sobreexposición a blanco crema** (4 frames) → cifras. 13.0 **las cifras giran en 3D y salen volando** con desenfoque → flash crema → onda de anillos → logo. |
| Cámara | Empuje lento constante sobre el muro de tuits (3.8–5.3 s), profundidad de campo real (fondo desenfocado, tarjeta en foco), cámara inclinada sobre el plano del gráfico (8.5–11 s) con parallax entre barras y avatares. |
| Easing / física | Entradas con desenfoque que se resuelve (blur 20px→0 + escala 1.1→1, `expo.out`), contador del corazón que sube 1→2→3 con golpe de escala por palabra, barras que crecen escalonadas con leve overshoot, contador de vistas que sube (47.8K→48.2K), cifras con rodillo de tragamonedas y desenfoque vertical, botón que aparece con pop y un barrido de brillo. |
| Tipografía | Sans geométrica bold (tipo Inter Display / SF Pro) en blanco para titulares; palabra final de cada frase en **serif itálica** (tipo Instrument Serif): "in your *voice*.", "is *awake*.", "going *viral*.", "Grow *faster*.". Revelado palabra por palabra con desenfoque. Texto de UI tipo X (13–15 px) con máquina de escribir en el composer. |
| Composición | Titular centrado en el tercio inferior + UI en el centro superior (esquema "demo + subtítulo" de landing page); gancho inicial arriba a la izquierda con tarjeta de tuit abajo a la derecha. |
| Color / textura | Negro cálido #0C0706, resplandor rojo ambiental (mancha difusa detrás), rojo #E0413A para acentos/CTA, naranja-amarillo de la llama, verde en los anillos de avatares. Grano leve, bloom en la llama y en los flashes, viñeta. |
| Sonido | Pista generada en el mismo one-shot, 128 BPM: sube 0–1.9 s, impacto a 2.0 s (logo), cuerpo estable (−5 dB) durante los beneficios, dos huecos a 11.5 y 12.5 s (flashes), pico a 13.5 s en la placa final, corte a 14.6 s. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.00–1.75 | "Post." → "Hope." → "Refresh." → "Repeat." arriba; tarjeta de tuit con corazón que sube 1→2→3 | Palabras sueltas sobre el beat con glitch RGB + desenfoque de entrada | Colapso CRT a línea y punto |
| 2 | 1.88–3.70 | Flash, anillos concéntricos, chispas; llama que se enciende con partículas; "SuperX" entra y un brillo lo recorre | Flash + onda + partículas + barrido de brillo sobre el wordmark | Zoom-through a la llama → iris |
| 3 | 3.70–5.40 | Muro de tuits en perspectiva, empuje de cámara, una tarjeta en foco con borde rojo brillante "Going viral", vistas subiendo; "Find what's already going *viral*." | Profundidad de campo, contador en vivo, revelado de palabras con blur | Rack focus del muro |
| 4 | 5.40–7.00 | Composer "Draft": se escribe "Nobody reads your first 100 posts. That's the gift…"; "Posts written in your *voice*." | Máquina de escribir con cursor, morph de tarjeta | Desenfoque y morph a calendario |
| 5 | 7.00–8.50 | "This week": grilla de horarios que se llena escalonada, reloj que gira; "Posted when your audience is *awake*." | Stagger de celdas, reloj rotando | Inclinación 3D del calendario |
| 6 | 8.50–11.30 | Barras 3D rojas que crecen sobre el plano inclinado, línea de tendencia con punta brillante, avatares con anillos verdes orbitando; "Engage smarter. Grow *faster*." | Extrusión 3D por CSS, stagger, órbitas | Sobreexposición a crema |
| 7 | 11.30–13.13 | "11,294+ creators / 400K+ posts sent / 5B+ impressions", anillo de luz detrás | Contador tragamonedas con blur vertical, líneas escalonadas | Giro 3D y salida volando + flash |
| 8 | 13.13–15.06 | Llama + "SuperX", "Grow your X audience, *faster*.", botón "Get started free" con pop y brillo, URL | Onda de anillos, placa final con CTA | Fin |

## Técnicas reutilizables → TECHNIQUES.md
- **Contador tragamonedas** (11.3–12.6 s): cifras que ruedan con desenfoque vertical y "+" en color de acento que golpea al aterrizar. Muy útil para videos de producto de hackü.
- **Palabra final en serif itálica** (3.8–11 s): sans bold + la última palabra en serif itálica de otro color/peso; da ritmo de lectura y "voz".
- **Rack focus como transición** (5.3 y 6.2 s): desenfocar todo el cuadro para cambiar el estado de la UI sin corte.
- **Plano de UI que se inclina y se vuelve gráfico 3D** (8.5 s): la vista 2D rota en X y sus celdas se extruyen como barras.
- **Apagado CRT → encendido de logo** (1.75–2.0 s): colapso a línea/punto y renacimiento con flash y anillos.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Acabado de luz** (bloom, resplandor ambiental, profundidad de campo) que la hace parecer hecha en After Effects (medir: contraste local y presencia de desenfoque de fondo en ≥60 % de los frames).
- **Estructura comercial completa** en 15 s: gancho → marca → 3 beneficios → prueba social → CTA.
- **Transiciones motivadas** (el desenfoque o el giro 3D siempre cuentan un cambio de estado de la UI).
- Debilidades: no responde al prompt (no es un showreel de técnicas, sino un anuncio genérico de SaaS); la sincronía con el beat es irregular a mitad del video; la estética (negro + brillo rojo + itálica serif + cifras "11,294+") es la plantilla más reconocible de "landing page 2025–2026".

## Comparación con los otros dos reels del mismo prompt
- **Frente a x-stephanlivera-showreel-max y x-himanshu-showreel-sound**: los otros dos interpretan "showreel de motion designer" como demostrar principios de animación con formas abstractas y terminan con "CLAUDE, motion designer"; este es el único que inventa un cliente y un producto. Es el más aprovechable para videos de producto de hackü (UI real animada, beneficios, cifras, CTA), pero el menos original como pieza de autor.
- **Lo que comparte con los otros dos (brief contagion)**: 128 BPM, primer gran reveal a ~1.9 s, montaje de palabras sueltas con punto final sobre el beat (aquí al inicio: Post./Hope./Refresh./Repeat.), zoom-through como transición estrella, ondas de anillos concéntricos, desenfoque de movimiento como textura, golpe final a ~13.1 s y placa quieta de 2 s.
- **Diferencia clave**: la sincronía es la más floja de los tres (3 de 7 cortes fuera del beat) y la paleta es la menos distintiva; a cambio tiene la mejor iluminación y la sensación más "cara".
- **Veredicto**: tercer lugar como showreel; primer lugar como referencia de "promo SaaS". Usar su contador, su inclinación 3D de UI y su rack focus; evitar el negro con brillo rojo y la serif itálica en la palabra final como identidad por defecto.
