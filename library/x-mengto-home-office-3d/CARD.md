# Ficha · x-mengto-home-office-3d

- **Fuente:** https://x.com/MengTo/status/2119103146974957675 ("le pedí a Opus 5.5 recrear mi cuarto en Three.js para animar mis tutoriales", 7-nov-2026, 108 k vistas)
- **Duración / formato:** 23.7 s · 1920x1080 @ 30 fps · VO en inglés (p=0,99) + música ~72 BPM
- **Cortes detectados:** 11 (plano medio 2 s); casi todos son cambios de encuadre de la cámara 3D dentro del mismo cuarto.
- **Ingerido:** frames/, cuts/, strips/ (+ `my_a`), contact.jpg, beats.json, transcript.md

## En una línea
El cuarto de trabajo real del autor, recreado en Three.js, es el set de un tutorial de 24 s: escritorio con persianas, taza, celular en su base y laptop; la luz de la persiana barre el escritorio mientras un contador pasa de "Day 1" a "Day 20" (lo que tardaba antes), de noche la cámara entra a la laptop donde Claude Code trabaja con un reloj "elapsed" y termina en "20 minutes".

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Un plano por frase de la VO (2–4 s). Texto en pantalla = palabras clave de la VO, al mismo tiempo que se dicen. |
| Transiciones | Cortes entre encuadres del mismo set (no hay transiciones de efecto); el corte de día a noche a 8.3 s cambia toda la luz del cuarto. Dentro de la laptop, push-in hasta que la UI llena el cuadro (12.5–15.3 s). |
| Cámara | Dollies lentos y push-ins con profundidad de campo fuerte (fondo muy desenfocado, bokeh de luces de noche). Plano bajo a ras del escritorio. |
| Luz | Día: sol cálido rayado por la persiana; entre 6.2 y 8.3 s las rayas de luz suben/se desplazan por el escritorio y la taza mientras el texto cuenta "Day 1 → Day 3 → Day 7 → Day 15 → Day 20" (time-lapse por luz). Noche: azul frío de ventana + lámpara cálida + brillo de pantallas. |
| Tipografía | Grotesca blanca fina, arriba-izquierda; la palabra clave crece ("It took me / **weeks.**"); entra con blur 8→0 por palabra; frases de cierre en una sola palabra con punto ("Tapped.", "Matched."). Callouts con línea guía al celular ("Animated icons. / A side menu. / A hero screen.", 3–6 s). |
| UI | UI real dentro de las pantallas como textura: tuit original en el monitor, app en el celular, Claude Code en la laptop con pasos ("Watching the video 0:00", "Writing SwiftUI 584 lines", "Opened in the iOS Simulator") y reloj "elapsed" que corre de 0:11 a 20:00. |
| Sonido | VO tranquila + música ambiental. |

## Planos
| # | t (s) | Qué se ve | Técnica | Salida |
|---|---|---|---|---|
| 1 | 0–2.5 | Monitor con el tuit de 2022 | Set 3D + UI real en pantalla | corte |
| 2 | 2.5–6.2 | Celular en su base con callouts de 3 funciones | Callout en la palabra | corte |
| 3 | 6.2–8.3 | Día 1 → Día 20 con la luz de la persiana barriendo | Paso del tiempo con la luz | corte a noche |
| 4 | 8.3–12.5 | Noche, laptop; "Claude Code. Just the link." tecleado | Cambio de luz como arco | push-in |
| 5 | 12.5–18.7 | UI de Claude Code: pasos con tiempo y reloj elapsed | Prueba con reloj real | corte |
| 6 | 18.7–20.6 | Original vs. simulador lado a lado: "Tapped." "Matched." ✓ | Comparación lado a lado | corte |
| 7 | 20.6–23.7 | Celular: "20 minutes to the first build" / "2022: 20 days · now: 20 min" | Cierre con cifra | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. El lugar real recreado en 3D como set (nueva).
2. Paso del tiempo con la luz de la ventana (nueva).
3. Refuerza: De noche a la venta (cambio de luz como arco) · Callout en la palabra.

## Nota 3D: three-physics vs Blender
- **Three.js alcanza (y es lo que usó):** cuarto modelado con primitivas + texturas, luz direccional con `shadow` atravesando una persiana (las rayas son sombras reales de geometría), lámpara puntual, `DepthOfField`/bokeh en postproceso, pantallas con la UI real como `CanvasTexture`/imagen. Nuestro `templates/three-physics` ya trae cámara, sombras VSM y la captura real como textura del celular: extenderlo a un set es agregar muebles y una persiana.
- **Blender:** solo si hay que acercarse a materiales (madera, cerámica de la taza) a nivel foto; aquí el DOF fuerte disimula.
- Alternativa al plano aéreo del estilo cine para "presentar el lugar": el lugar del cliente (su oficina, su tienda) a partir de 3–5 fotos, sin generar personas.

## Lo que la hace de alto nivel
- El antes/después se cuenta con luz y un contador, no con un gráfico.
- La prueba es verificable: reloj elapsed y comparación lado a lado con el original.
