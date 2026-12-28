# Ficha · x-hyperframes-autoedits

- **Fuente:** https://x.com/HyperFrames_/status/2130734015976276188 (HeyGen, lanzamiento de Auto-Edits, 9-dic-2026, 853 k vistas)
- **Duración / formato:** 48.7 s · 1920x1080 @ 30 fps · música ~172 BPM, **sin voz** (whisper: "sin voz detectada")
- **Cortes detectados:** 16 (casi todos en el arranque 0,7–4,1 s y en 12,6–14,3 s); el resto son transiciones continuas.
- **Ingerido:** frames/, cuts/, strips/ (+ `my_a`, `my_b`, `my_c` propias), contact.jpg, beats.json, curve-shrink-to-card.json

## En una línea
Lanzamiento de una función de video **contado sin un solo prompt en pantalla hasta el segundo 31**: una mañana real de una creadora (metraje cine, frío), sus 8 tomas en grilla, y esa misma toma pasa a ser el archivo que se sube; después una mascota-pin verde hace de cabezal sobre la línea de tiempo y explica en 3 verbos lo que hace la IA ("Breaks down / Chooses / Adds").

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Arranque de cine con cortes cada 0,4–0,8 s (0,7–4,1 s), luego un plano de texto quieto de 3,4 s (4,5–7,9 s) y a partir de ahí escenas de 2–4 s sin cortes duros. Cierre lento de ~10 s (38–48,7 s) con frases que se apilan. |
| Transiciones | 3,2–4,1 s la toma se multiplica en grilla 2×4 de tomas distintas; 7,2–8,1 s **el metraje 16:9 se encoge y pasa a tarjeta vertical** (ancho 1287→387 px en 0,87 s `power2.out`, overshoot 2 %, medido) y es el clip que el cursor sube; 13,4–17 s muro de miniaturas virales con parallax a varias velocidades; 20,3–21,4 s la mascota cae entre "Breaks down" y "your footage", las palabras se separan y del hueco crece la tira de fotogramas que se vuelve la línea de tiempo; 31,6–32,5 s la caja de prompt se encoge a un toggle bajo un celular. |
| Cámara | Casi fija; push-in lento en el metraje de cine. La "cámara" de la línea de tiempo sigue a la mascota hacia la derecha (22–27 s). |
| Easing / física | Mascota con saltos parabólicos y squash al aterrizar (≈0,3 s por salto). Tarjetas y cajas con `power2/expo.out` sin rebote. Texto "Want to improve something?" se descifra con glifos de izquierda a derecha (29,0–30,0 s, ~2 caracteres por frame; las "o" quedan como un anillo de la marca). |
| Tipografía | Grotesca blanca, peso medio, frases chicas (~32 px en 1080p) centradas; UNA palabra por frase en verde (footage, moments, effects, improve, prompt). Los estilos de video de muestra usan serif itálica ("AI overnight"), slab verde ("THREE BIG THINGS"), comillas ('HUGE'). |
| Composición | Fondo gris carbón #222 con un resplandor verde-agua borroso abajo (aparece en 28 s y queda hasta el logo). UI pequeña y centrada; mucho vacío. |
| Color / textura | Metraje de cine desaturado verde-azul (el mismo tono del resplandor de marca). Halo de puntos (halftone) que pulsa alrededor del celular mientras "procesa" (32,0–33,0 s). |
| Sonido | Música electrónica ~172 BPM, sin voz ni SFX evidentes en la transcripción; no medí sincronía. |

## Planos
| # | t (s) | Qué se ve | Técnica | Salida |
|---|---|---|---|---|
| 1 | 0–2.0 | Reloj 5:00, la creadora despierta en un loft | Metraje de cine (dolor = madrugar para grabar) | corte |
| 2 | 2.0–4.1 | Monta el celular, graba; la toma se multiplica en grilla 2×4 | Multiplicar la toma en grilla | corte |
| 3 | 4.5–7.9 | "You're already doing the hard part / Leave the polish to us" sobre metraje oscurecido | Frase chica sobre metraje | metraje → tarjeta |
| 4 | 7.2–11 | El metraje se encoge a tarjeta vertical bajo "AutoEdits"; el cursor la lleva a la UI; aparece el panel | El metraje se vuelve el archivo que se sube | muro |
| 5 | 11–13 | Se teclea "Edit my clip" en "Optional prompt" | Tecleo | muro |
| 6 | 13–17 | Muro de miniaturas virales con parallax | Muro → un actor | fila |
| 7 | 17–20 | "One clip, infinite styles": la misma toma en 5–6 estilos en fila | Una toma, muchos estilos | mascota |
| 8 | 20–28 | Mascota entre las palabras → línea de tiempo; salta de momento en momento; "Chooses the best moments", "Adds viral effects" | La frase se abre · personaje cabezal | resplandor |
| 9 | 28.5–33 | "Want to improve something?" (descifrado) → "Just prompt" → caja → toggle bajo celular con halo de puntos | Carga que se descifra | resultado |
| 10 | 33–38 | Resultados en el celular: 'AI overnight', 'HUGE' | Resultado que se materializa | texto |
| 11 | 38–48.7 | "Any raw footage / comes back as a video / with a strong structure / and a style worth watching / Upload your clip" — cada línea entra blanca y las anteriores bajan a gris → logo AutoEdits | Pila de frases con la anterior apagada | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. El metraje se vuelve el archivo que se sube (nueva).
2. Multiplicar la toma en grilla (nueva).
3. Personaje como cabezal de la línea de tiempo (nueva).
4. Refuerza: La frase se abre y deja pasar el objeto · Carga que se descifra · Muro → un actor.

## Lo que la hace de alto nivel
- El producto aparece como consecuencia de una historia humana (madrugar, grabar 8 veces), no como pantalla.
- Un solo color (verde-agua) amarra metraje, resplandor, palabra clave y mascota.
- Medible: el cambio de metraje a tarjeta dura 0,87 s y no hay fundido ni corte.
