# Ficha · x-breken-launch

- **Fuente:** archivo local `hacku-1/asset/breken - 1⧸ Today we're introducing Breken, and with it the final job in softw....mp4` (post de lanzamiento en X de Breken, "self-healing software")
- **Duración / formato:** 52.8 s · 1920x1080 @ 30 fps · AAC estéreo 48 kHz · −13.1 LUFS integrado
- **Cortes detectados:** 35 (plano medio 1.47 s; pero la mitad son destellos de 8–10 frames, ver Ritmo)
- **Ingerido:** 2026-11-12 · carpeta con frames/, cuts/, strips/, contact.jpg, beats.json (beats con numpy del venv de proyecto-cine)
- **Elegida por el usuario** como ejemplo de lanzamiento "NO AI slop" que le gusta.

## En una línea
Un manifiesto tipográfico de 53 s en negro: una sola frase larga ("las máquinas podían calcular → comunicar → pensar → ahora les enseñamos a sanar… hasta hoy todo dependió de nosotros para arreglarlo… el software debería investigar, entender, arreglarse solo → bienvenidos a la era del software que se autorrepara → y empieza con Breken") partida en palabras que se escriben, se rompen y se recomponen sobre imágenes reales tratadas con un único sistema de "píxeles LED". Se ve de alto nivel porque **todo** (foto, 3D, texto, logo) pasa por el mismo filtro de puntos y el mismo vocabulario de glitch, y porque se atreve a quedarse en negro y en silencio.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Tres velocidades. **0–20 s** rápido: plano cada ~0.6 s, con pares de cortes a 0.27–0.33 s (1.00/1.27, 2.73/3.00, 4.30/4.57, 9.10/9.43, 13.57/13.83, 15.50/15.77, 47.50/47.80) = destello glitch de 8–10 frames entre planos. **20–25.7 s** respiración: negro casi total 5.7 s, solo "Until now" (~22.8–23.5 s), con el audio cayendo a −43 dB en 24 s. **25.7–36.7 s** medio: una frase por plano de 1–3 s ("Software / shouldn't have to wait / for someone to find the problem / It should investigate / understand / fix itself"). **36.7–47.5 s** lento: 11 s de un plano casi quieto (texto que se escribe y se borra). **47.5–52.8 s** logo. La grilla de 170 BPM del script NO describe la pieza (solo 11/35 cortes a ≤70 ms de un beat): los cortes caen sobre **golpes de SFX** (hits a ≤70 ms en 1.00, 4.57, 6.63, 9.83, 10.23, 13.57, 13.83, 14.43, 15.50, 18.20, 47.50). |
| Transiciones | (1) **Destello glitch** de 8–10 frames: frame blanco o RGB separado + bloques de píxeles, 1.00 / 2.73 / 9.10 / 15.50 / 47.50. (2) **Disolución por mosaico**: la imagen se rompe en bloques rectangulares que se reacomodan hasta formar el plano siguiente (árbol 9.4–12.5 s, se arma desde bloques sueltos con un rectángulo de "ventana" que flota encima). (3) **Palabra → luz → palabra**: el texto se comprime en una barra blanca brillante que se desliza y se vuelve la siguiente palabra ("could think" → barra → "Now", 7.2 s; "Software" → barra → "shouldn't have", 27.5 s). (4) **Glitch de caracteres**: la palabra cambia de letras al azar antes de asentarse ("Now/nOw/noW/noW/Now", 7.2–7.6 s; "They → T+ey → Th/y → Th/2", 4.3 s; código "#nT ]c v → Rn nc" ~25 s). (5) **Flash a blanco** que quema hacia el siguiente plano (bola de energía 3D → blanco → manos, 18.2 s). (6) **Ventana rectangular** blanca/negra que recorre el cuadro y "revela" el plano nuevo dentro de ella (EVERY MACHINE 15.8 s; logo 47.5 s). |
| Cámara | Casi fija. Movimientos lentos y cortos: zoom-out inicial desde la UI de chat en pantalla hasta revelar un monitor CRT real en un escritorio (0–1.0 s), push-in suave al ojo (2.7–4.3 s), deriva lateral del 3D mecánico (15.8–17.5 s). Nada de cámara 3D volando. El movimiento lo pone el texto y el glitch, no la cámara. |
| Easing / física | Sin overshoot ni rebotes "de plantilla". Entradas por escritura (cursor `|` letra a letra, ~12–15 car/s) o por glitch; salidas por borrado con backspace (37.5–41 s "Welcome to the age of self-healing software." se borra hasta `|`) o por compresión a barra de luz. Cambios bruscos (cortes duros) alternados con cosas que se arman bloque a bloque. Glow que respira en las palabras clave (bloom intenso 1–3 frames al asentarse). |
| Tipografía | Dos voces. **Grotesca neutra** (tipo SF Pro / Inter, peso regular-medio, sentence case, tracking normal) para la frase: pequeña, ~2.5–3 % del alto del cuadro, centrada, blanca con leve glow. **Dot-matrix / LED** para las palabras-concepto (calcular, They, Heal, Software, el logo "Breken »"), grande (hasta ~35 % del alto). Jerarquía tipográfica en la misma línea: "Has / **Depended** / On us" con 3 tamaños (18.5–19.5 s). Mayúsculas condensadas bold solo en el bloque "FOR ALL HUMAN HISTORY / EVERY MACHINE / WE'VE BUILT" (13.5–17.5 s) con colores rojo/blanco/verde agua. La palabra clave cambia de color dentro de la frase ("we are teaching **them**" en verde, "fix **itself**" en verde, "**someone**" en arcoíris). |
| Composición | Texto casi siempre centrado y chico sobre negro amplio (60–90 % del cuadro vacío). Cuando hay imagen, el texto convive con ella en la misma capa (no hay cajas ni tarjetas). Inserciones de imagen **dentro** de la frase: "for [foto de una persona frente a monitores de noche] to find the problem" (30.5 s) — la foto ocupa el hueco de la palabra "someone". Grillas tipo retrato (fotos de archivo B/N en mosaico 3×4 sobre plano cenital de multitud, 13.6–15.5 s). |
| Color / textura | Base negra pura y grises; monocromo dominante. Color solo como señal: verde fósforo = sanar/arreglar (Heal, fix itself, "them"), rojo = problema/historia (HISTORY, "understand" con partículas rojas), cian/azul en el 3D mecánico, magenta/rosa en el estallido de partículas (25.7 s). Textura unificadora: **todo** pasa por un filtro de puntos LED/halftone (árbol, manos, máquina, cara, logo), más aberración cromática RGB en los glitches y bloom fuerte en blancos. Una sola foto "cálida" en todo el video (el ojo, 2.7–4.3 s), y aun así le ponen anillos HUD y luego la viran a B/N. |
| Sonido | **Sin voz en off (inferido por la señal, confirmar escuchando):** estéreo ancho todo el tiempo (side/mid −3 a −9 dB; una VO estaría al centro), modulación silábica 3–8 Hz plana (~0.2) sin picos, y el texto en pantalla ya hace de narración. Música electrónica con golpes y SFX digitales (clics, glitches, ráfagas de agudos: centroide 3–4.4 kHz en los tramos de glitch). Curva: −20 dB al abrir, crece a −7.4 dB en 18 s (bola de energía), **cae a silencio** 21–24.5 s (−28 → −43 dB) para "Until now", golpe en 25 s (−13.9 dB), cama media 25–35 s, **tramo íntimo** 36–47 s a −25 dB sin graves (low 0.00–0.04, solo medios: pad + tecleo), y sube otra vez para el logo (47.5 s, −17 dB). |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.0–1.0 | UI de chat ("Hey, Ready to dive… / + The First Computers") que se escribe; zoom-out revela monitor CRT real en escritorio de oficina | texto tecleado + zoom-out a contexto (foto real de época) | cambio de era del ordenador en cada golpe (IBM → Windows 2000 → monitor moderno) |
| 2 | 1.0–1.3 | destello blanco/cian pixelado | destello glitch | corte |
| 3 | 1.3–2.7 | "could" con aberración RGB → "could calculate" (calcular en dot-matrix grande, luego chico) | glitch de caracteres, palabra que cambia de tamaño y familia | destello blanco + barrido gris |
| 4 | 2.7–4.3 | macro de ojo real, anillos HUD en el iris, "Then they could communicate." | push-in, foto real + overlay fino; viraje a B/N y a alto contraste | zoom al iris + estallido |
| 5 | 4.3–6.6 | "They" gigante en dot-matrix con "could think" chico encima | glitch de caracteres T+ey / Th/y / Th/2 | corte |
| 6 | 6.6–7.2 | "could think" chico | palabra → barra de luz | barra de luz |
| 7 | 7.2–9.1 | "Now" glitch de mayúsculas y color; "we are teaching them" (them en verde); "to" gigante | glitch de caracteres; acento de color en la palabra clave | destello blanco → bloques |
| 8 | 9.4–13.5 | árbol B/N que se arma desde bloques de mosaico; "Heal|" en LED verde se escribe | disolución por mosaico inversa | corte a negro breve |
| 9 | 13.6–15.5 | plano cenital de multitud + mosaico de retratos de archivo B/N; "FOR ALL / HUMAN / HISTORY" palabra por palabra en rojo/blanco | palabra por golpe, glitch cromático | glitch en negativo + bloques |
| 10 | 15.8–17.5 | maquinaria 3D en puntos LED, "EVERY MACHINE" | ventana rectangular revela, glow cian | flash claro |
| 11 | 17.5–18.2 | engranaje + "WE'VE BUILT" grande | deriva lenta | bola de energía → flash blanco total |
| 12 | 18.3–19.9 | manos en puntos (eco de la Creación de Adán), haz de luz; "Has / Depended / On us" | jerarquía de 3 tamaños en la frase | corte |
| 13 | 19.9–20.5 | "Breaks / To fix it when it..|" | chispa verde atraviesa la palabra | palabra se vuelve dot-matrix → barras verticales → negro |
| 14 | 20.5–25.7 | negro; "Until now" (~23 s) en silencio | **respiración**: 5 s de negro con audio que cae a −43 dB | código glitch "#nT ]c v" → golpe |
| 15 | 25.7–27.5 | estallido de partículas rosa → "Software" en dot-matrix → grotesca | partículas que se ordenan en palabra | palabra → barra de luz |
| 16 | 27.5–29.0 | "shouldn't have to wait" + icono-reloj de arena en puntos | palabra → barra → palabra | corte |
| 17 | 29.0–31.2 | "for someone to find the problem." — luego "someone" se reemplaza por una foto real (persona frente a monitores) | **palabra → imagen inline** | barrido con blur |
| 18 | 31.2–32.4 | cara en puntos/escaneo 3D con HUD, "It should investigate." (crece) | texto que escala en el plano | glitch blanco vertical |
| 19 | 32.4–34.4 | partículas rojas, "It should understand." | color = significado | glitch rojo |
| 20 | 34.4–36.7 | grilla LED verde que se enciende, "It should fix itself." (itself en verde) | fondo que se "repara" | grilla se derrite en lluvia verde → negro |
| 21 | 36.7–41.0 | mano en puntos que se arma, destello que recorre "Welcome to the age of self-healing software." | escritura revelada por un destello | se queda solo el texto |
| 22 | 41.0–47.5 | negro; la frase se **borra con backspace** hasta "|", luego "And it starts with |" | tecleo/borrado en tiempo real, silencio relativo | cuadrado blanco que barre |
| 23 | 47.5–51.5 | logo "Breken »" en dot-matrix que se arma desde destellos y estela de luz | logo = mismo lenguaje que todo el film | glitch: el logo se desarma letra a letra |
| 24 | 51.5–52.8 | logo deshaciéndose a negro | cierre por desintegración | fin |

## Técnicas reutilizables → TECHNIQUES.md
- **Una textura para todo (filtro LED/halftone global)** · t = 9–19 s, 31–36 s, 47–52 s.
- **Palabra → barra de luz → palabra** · t = 6.9–7.3 s, 27.3–27.8 s.
- **Glitch de caracteres antes de asentar** · t = 4.3–4.6 s, 7.2–7.6 s, 25.0–25.6 s.
- **Palabra reemplazada por imagen inline** · t = 30.3–30.8 s.
- **Escribir, borrar con backspace y reescribir el remate** · t = 41–47.5 s.
- **Silencio + negro antes del giro** · t = 20.5–25.7 s.
(Recetas en el reporte de ingesta; el orquestador las consolida en TECHNIQUES.md.)

## Lo que la hace de alto nivel (y cómo lo mediríamos)
1. **Un solo sistema visual, cero excepciones.** Foto real, render 3D, tipografía y logo comparten el mismo filtro de puntos, la misma paleta negra y el mismo glitch. Medida: en la hoja de contacto ningún plano "se sale" (todos negros/grises con un único acento de color).
2. **El color significa algo.** Verde = sanar/arreglar, rojo = problema. Medida: cada aparición de color se puede justificar con la palabra que acompaña.
3. **El texto es la narración y es pequeño.** Sin voz en off; frases cortas en grotesca al ~3 % del alto, con palabras-concepto gigantes en dot-matrix. La confianza de usar texto chico sobre mucho negro es lo contrario del "texto gigante centrado con degradado" típico de IA.
4. **Respira.** 5.7 s de negro casi mudo (20–25.7 s) y 11 s de un solo plano lento (36.7–47.5 s) en un video de 53 s. Medida: ≥ 30 % del tiempo en tramos de ≥ 4 s sin corte, contrastando con 0–20 s a ~0.6 s/plano.
5. **Estructura de manifiesto, no de feature list.** Historia (calcular → comunicar → pensar) → tensión (todo depende de nosotros para arreglarlo) → silencio ("Until now") → promesa en 3 verbos (investigate / understand / fix itself) → nombre de la categoría ("the age of self-healing software") → producto (logo). Cero pantallas de producto, cero cifras, cero CTA explícito.
6. **Sonido diseñado como curva.** Sube 13 dB hasta 18 s, cae 35 dB al silencio, golpe, cama, tramo íntimo sin graves, golpe de logo. Los cortes caen sobre golpes de SFX, no sobre una grilla musical fija.

### Por qué NO se ve como AI slop
- **Tipografía:** dos familias con roles fijos (grotesca neutra para leer, dot-matrix para el concepto); sentence case; nada de Inter Bold gigante con gradiente morado.
- **Color:** monocromo con acentos semánticos; nada de degradados violeta-azul ni glassmorphism.
- **Cámara:** casi quieta; no hay vuelos 3D ni parallax infinito "porque sí".
- **Ritmo:** contraste extremo (0.27 s vs. 11 s); la pieza se permite negro y silencio, que es lo que un generador nunca hace.
- **Imagen:** foto/archivo reales (monitores CRT de época, multitud cenital, retratos antiguos, persona frente a monitores) y renders, pero todo **procesado** con el mismo tratamiento, así que nada tiene el brillo plástico de una imagen generada sin intervenir. Donde algo podría ser generado (árbol, manos, máquina) queda reducido a puntos de luz y deja de "leerse" como IA.
- **Texto:** escritura y borrado con cursor (se siente humano y en vivo), errores/glitches intencionales, una sola frase continua en vez de bullets de beneficios.
- **Sonido:** sin VO de TTS; SFX digitales propios sincronizados con cada glitch; silencio real.
- **Narrativa:** nombra una categoría nueva y una tensión histórica antes que el producto; no muestra UI ni promete "10x".
