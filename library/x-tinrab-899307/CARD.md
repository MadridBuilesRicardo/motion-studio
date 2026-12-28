# Ficha · x-tinrab-899307

- **Fuente:** ~/Desktop/projects/Cloudflare/asset/tinrab-2136899307890425856.mp4
- **Duración / formato:** 49.0 s · 1920x1080 @ 60 fps · con música (≈120 BPM, compás = 2 s)
- **Cortes detectados:** 3 por el script (21.5, 27.5, 45.5); mirando los frames hay ~13 cambios de sección (ver lista). Fondo casi negro igual en todo, por eso el detector no los ve.
- **Ingerido:** carpeta con frames/, cuts/, strips/, contact.jpg, beats.json

## En una línea
Lanzamiento de una librería de audio para desarrolladores donde **el código, el diagrama de nodos y la onda son la misma cosa**: cada línea tecleada agrega un nodo al grafo y cambia en vivo la forma de la onda/osciloscopio de abajo, y todo el montaje corta en los compases de la música que el propio código genera. Cero adornos: monoespaciada, negro, glow, un color por sección.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 120 BPM. Las secciones cambian en el primer tiempo del compás, en una grilla de 2 s: 21.5, 23.5, 25.5, 27.5, 31.5, 35.5, 41.5, 45.5 (el contador del anillo marca 10:0:0 en 21.5 y 11:0:0 en 23.5 → compás n ≈ 2n+1.5 s). Secciones de 1 compás (SYNTHS, EFFECTS, MUSICAL TIME) contra secciones de 2–3 compases donde se teclea (BUILD, LOOK, CHANGE). Dentro de cada sección algo cambia en cada tiempo (0.5 s): ítem de lista, pulso en las aristas, cursor. |
| Transiciones | Todas corte seco, sin wipe ni fundido. La continuidad la da la banda de onda inferior, que existe en todos los planos y solo cambia de color/forma (naranja → teal → violeta → rosa). El título nuevo entra por máscara desde abajo en el mismo frame del corte. |
| Cámara | Ninguna. Plano fijo 2D todo el video; nada se mueve salvo el contenido. |
| Easing / física | Títulos: máscara vertical (texto sube desde una línea de recorte) en ~4–6 frames a 60 fps (a 2 frames por paso: recortado en +8 f, asentado en +10 f tras el corte de 21.5); ligero deslizamiento hacia arriba de ~10 px que sigue 2–3 frames más, sin overshoot. Ítems de lista: fundido de gris al color de la sección en ~4 frames, uno por semicorchea (~0.12 s) y dos columnas en paralelo. Subtítulo final: fundido 0→1 en ~0.2 s. Nodos del grafo: aparecen ya formados al cerrar la línea (`;`), sin escala visible a 4 frames por paso. |
| Tipografía | Todo en una sola monoespaciada (tipo JetBrains/Berkeley Mono). Títulos de sección en MAYÚSCULAS bold, ~32 px en 1080p, arriba-izquierda, con glow blanco. Código ~14 px con resaltado de sintaxis (keywords violeta, funciones teal, strings amarillo, números naranja). Línea activa marcada con una barra vertical de 3 px a la izquierda en el color del nodo nuevo; las líneas anteriores bajan a gris. Cursor de bloque con una "cola" de bloque más tenue (2 celdas). Tecleo rápido: ~3–5 caracteres cada 4 frames (≈50–70 car/s). |
| Composición | Tres pisos fijos: título+código arriba-izquierda (márgenes ~32 px), diagrama de nodos en el centro, banda de onda/espectro a lo ancho abajo (y en el intro, al centro). En el cierre: wordmark centrado + subtítulo gris + caja de CTA. Mucho negro vacío. |
| Color / textura | Fondo #0b0c0f aprox. Un color de acento por sección (naranja, teal, violeta, rosa) que tiñe onda, nodo activo y arista. Glow (text-shadow/drop-shadow ~6–10 px) en todo lo encendido. Sin grano. Lo "pasado" de la onda brillante, lo "futuro" al 40 %. |
| Sonido | La música es la salida del código: oscilador sierra → filtro → LFO → distorsión → secuenciador (kick, snare, bass) → pausa/resume. Cada cambio visual es audible (al teclear `sawtooth` suena sierra; `pause()` baja la onda a una línea plana). |

## Planos (lista)
| # | t (s) | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0–3.6 | "Every sound in this video" (blanco) + "is written in TypeScript." (naranja, entra en ~1.0 s) sobre onda con cabezal fijo al centro | Máscara vertical por línea; onda que se desplaza con cabezal fijo | corte |
| 2 | 3.6–12.0 | Se teclea `oscillator` → nodo oscillator→speakers, el osciloscopio pasa a sierra naranja; `biquadFilter` → nodo teal insertado, onda teal suavizada; `lfo` → nodo violeta colgando del filtro; `distortion` → nodo rosa, onda cuadrada ruidosa | Código = grafo = onda; pulso viajando por las aristas | corte en el tiempo |
| 3 | 12.0–19 | Secuenciador 5×16: kick (naranja), snare (amarillo/blanco), bass (teal) se suman; columna activa avanza 1 semicorchea; celda golpeada destella blanco | Step sequencer como visual rítmico | corte |
| 4 | 19–21.5 | `handle.pause()` → onda se aplana; `handle.resume()` → vuelve con un golpe violeta | El estado del audio se ve en la onda | corte en compás 10 |
| 5 | 21.5–23.5 | SYNTHS: lista en 2 columnas que aparece ítem por ítem + anillo con contador 10:0:0 y espectro radial naranja | Anillo-reloj musical + lista a semicorcheas | corte compás 11 |
| 6 | 23.5–25.5 | EFFECTS (teal), misma plantilla | Misma plantilla, recolor | corte compás 12 |
| 7 | 25.5–27.5 | MUSICAL TIME (violeta): tabla "4n = quarter note" etc. | Misma plantilla | corte compás 13 |
| 8 | 27.5–31.5 | BUILD A GRAPH: se teclean 4–6 líneas; cada `const` hace aparecer su nodo (a, b, mix, wobble, gain) y las aristas se dibujan con `connect` | Tecleo que construye diagrama | corte compás 15 |
| 9 | 31.5–35.5 | LOOK INSIDE: `inspectGraph([fuzz])` — un nodo "quadrafuzz" se expande en 12 nodos/14 aristas (gain → 4 ramas teal → waveShapers rosa → gain); contador rosa arriba-derecha "1 line, 12 nodes, 14 connections" | Nodo que se abre en su subgrafo | corte compás 17 |
| 10 | 35.5–41.5 | CHANGE IT WHILE IT PLAYS: se inserta un filtro entre source y output (la arista recta se vuelve curva que pasa por filter) + log de diff `+ node / + edge / - edge` en verde/rojo; luego se desconecta y el nodo filter queda suelto y se apaga | Re-ruteo de arista + diff log | corte compás 20 |
| 11 | 41.5–45.5 | SAVE IT AS TEXT: panel con el grafo serializado (Mermaid → DOT → JSON) a la izquierda, grafo vertical a la derecha | Mismo grafo, tres textos | corte compás 22 |
| 12 | 45.5–49 | Wordmark grande con glow (máscara desde abajo), subtítulo gris en fundido, caja con borde naranja que se dibuja vacía y luego se teclea `pnpm add …`; onda grande que decae | CTA tecleado dentro de caja | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. Código que construye el diagrama y la onda (tres pisos sincronizados).
2. Pulso de señal que viaja por las aristas del grafo.
3. Banda de onda persistente con cabezal fijo como hilo del montaje (recolor por sección).
4. Montaje cuantizado al compás con contador musical visible.
5. Re-ruteo en vivo con log de diff (+/−).

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Causalidad visible:** cada cosa que aparece tiene una causa en pantalla un frame antes (se cierra la línea → aparece el nodo → cambia la onda → cambia el sonido). Métrica: en el plan, cada evento visual tiene su "disparador" listado; 0 eventos sin causa.
- **Sistema de un solo color por sección** sobre negro: lee como producto serio, no como plantilla. Métrica: ≤ 2 colores de acento por plano.
- **Cortes en la grilla musical:** todos los cambios de sección caen en primer tiempo de compás. Métrica: |t_corte − downbeat| ≤ 1 frame.
- **Densidad sin ruido:** el mismo layout de 3 pisos se reusa 12 veces; el ojo aprende dónde mirar.

**Débil:** sin cámara ni profundidad; las secciones SYNTHS/EFFECTS/MUSICAL TIME son listas de nombres (1 compás cada una, ilegibles para quien no sabe audio). Texto de código muy chico (~14 px en 1080p): en un celular vertical no se lee. Los nodos aparecen sin animación de entrada (pop seco), correcto para el tono pero frío. Solo sirve tal cual para producto técnico; para hackü hay que traducir "código" a "acción del usuario".
