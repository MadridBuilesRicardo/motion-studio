# Ficha · x-rezait-blender-pov

- **Fuente:** https://x.com/RezAIT00/status/2135379666839933154 ("Opus 5.6 made a photorealistic POV video. No camera and no AI video model. Built entirely in Blender", 22-dic-2026, 4,3 M vistas)
- **Duración / formato:** 60.0 s · 1920x1080 @ 30 fps · el audio es una narración de audiolibro (El Señor de los Anillos, cap. 1) ajena a la imagen: no es guion.
- **Cortes detectados:** 14 por scdet; mirando tiras, casi todos son sacudidas de cámara en mano. Los empalmes reales caen en **parpadeos** (1–2 frames negros o rojizos) a 9.2, 21.4, 27.3 y 51.1 s.
- **Ingerido:** frames/, cuts/, strips/ (+ `my_a`), contact.jpg, beats.json, transcript.md
- **Lo que no sabemos:** el post no trae el prompt ni la escena; "solo Blender" es lo que dice el autor, no lo verifiqué.

## En una línea
Una sola caminata en primera persona por una casa suburbana y su patio, en Blender: sala con sol de mañana → puerta → patio → acostarse en el pasto mirando el árbol → rodear la casa → volver a la cocina. Se cree real por la cámara (mano, respiración, mirar los propios pies), la luz (sol duro + rebote) y el desorden (ropa colgada, papeles, tapete torcido), no por un objeto protagonista.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Un plano continuo de 60 s partido en 5 tramos por parpadeos; ningún evento: el ritmo lo dan los giros de cabeza (cada 2–4 s). |
| Transiciones | Parpadeo: 1–2 frames negros, a veces con un frame rojo-anaranjado (párpado con sol detrás, 27.3 s), y la escena siguiente arranca en otro encuadre (21.4 s: de mirar los pies en el pasto a mirar la copa del árbol). Así se empalman renders distintos. |
| Cámara | Cámara en mano simulada: balanceo vertical de paso (~2 Hz al caminar), deriva lenta en reposo, giros rápidos de cabeza con blur de movimiento (2.5 s, 14.9 s, 35.9 s), lente angular (~18–20 mm), mira sus propios pies y rodillas (19–21 s). |
| Luz / material | Sol de mañana duro con sombras nítidas de hojas en el pasto y el piso; rebote cálido dentro; ventanas sobreexpuestas; aberración y viñeta suaves. Pasto con millones de briznas, hojas translúcidas a contraluz (24–31 s). |
| Composición | Horizonte inclinado a menudo; nada centrado a propósito. |
| Sonido | Narración ajena + música suave; no hay sonido diegético. |

## Planos (tramos entre parpadeos)
| # | t (s) | Qué se ve | Salida |
|---|---|---|---|
| 1 | 0–9.2 | Sala con sol, sofá, mesa con objetos; giro a la ventana y la cocina; camina a la puerta con chaqueta y gorra colgadas | parpadeo |
| 2 | 9.2–21.4 | Sale al patio de concreto, pasto, árbol, cobertizo; mira sus zapatos sobre el pasto | parpadeo |
| 3 | 21.4–27.3 | Acostado mirando la copa del árbol con el sol entre las hojas | parpadeo rojizo |
| 4 | 27.3–51.1 | Se levanta, mira las casas vecinas, rodea la casa, entra por la puerta del patio a la sala oscura | parpadeo |
| 5 | 51.1–60 | Sala y cocina con luz más baja; vuelve a mirar la puerta abierta al patio | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. Parpadeo que esconde el empalme (nueva).
2. Cámara de primera persona creíble (nueva).

## Nota 3D: qué haríamos con `templates/three-physics` y qué necesita Blender
- **Con three-physics (Three.js, física horneada):** la cámara en mano (es solo una curva de posición/rotación horneada, igual que `pose(t)`), el parpadeo y un interior simple con luz baked (texturas con la luz ya pintada). Sirve para "recorrer la sede del cliente" a calidad de maqueta, no de foto.
- **Necesita Blender (Cycles):** lo que hace creíble este video: iluminación global con sol + rebote, pasto y follaje con millones de instancias, hojas translúcidas, profundidad de campo y motion blur reales. En Three.js eso cae en "videojuego". Si se hace, entra al video como `<video>` (igual que la regla de materiales de three-physics.md).
- **Frente a fal (estilo cine):** Blender da un lugar consistente plano a plano (la misma casa en 60 s) y sin costo por clip, pero el tiempo de render y de armar la escena es alto; un modelo de video da personas, algo que esta pieza evita a propósito (no aparece nadie).

## Lo que la hace de alto nivel
- Credibilidad por imperfección: horizonte torcido, sobreexposición, desorden, mirar los pies.
- 4,3 M vistas sin historia ni producto: el gancho es "esto no es real". Para hackü sirve como técnica (presentar el lugar), no como formato.
