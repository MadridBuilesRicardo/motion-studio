# Catálogo de técnicas de motion

Cada técnica tiene cuatro partes: qué es, dónde se vio (slug y tiempo), la receta en HyperFrames/GSAP y cuándo usarla.
- **Antes de diseñar:** consulta este catálogo.
- **Después de cada referencia o producción:** agrégale lo nuevo.

Las técnicas marcadas 🚫 hackü chocan con las reglas de marca de hackü, que prohíben el HUD, el liquid glass, las etiquetas en las esquinas y los números gigantes que cuentan hacia arriba. Se pueden usar en otros proyectos.

Índice: [A. Transiciones](#a--transiciones) · [B. Tipografía](#b--tipografía-y-texto) · [C. Continuidad y cámara](#c--continuidad-cámara-y-física) · [D. Estructura y ritmo](#d--estructura-ritmo-y-sonido) · [E. Datos y UI](#e--datos-ui-y-prueba) · [F. Clichés a evitar](#f--gramática-por-defecto-de-opus-evitar-como-cliché) · [G. Método](#g--método-lo-que-enseñan-las-referencias) · [H. Del student-kit](#h--del-hyperframes-student-kit-nate-herk) · [I. Launch films (motion-video-kit)](#i--de-28-launch-films-motion-video-kit)

---

## A · Transiciones

### Zoom-through a un elemento (familia)
- **Qué es:** la cámara entra en un elemento de la escena actual hasta que llena el cuadro, y de ahí nace la siguiente. Es la transición más "cara" cuando el elemento tiene sentido narrativo.
- **Visto en:**
  - producción propia, burbuja "escribiendo…" (hacku-que-es, 14.8 s);
  - yt-peteryang-sonnet55-videos, "portal en el ojo", la escena B ya visible dentro del ojo (04:38);
  - yt-nateherk-opus55-video-editing, por el hueco del "0" de una cifra (07:44);
  - x-stephanlivera-showreel-max, al punto final de una palabra (00:13.0).
  - x-poke-campaign, variante "burbuja-pista" (3,6–4,7 s): la vista previa del mensaje sobre el avatar en la lista de Mensajes crece hasta ser una burbuja sola sobre blanco; el teléfono desaparece y la burbuja pasa de blur ~8 px a nítida en ~0,4 s. No es un zoom rápido: es un push de ~0,6 s `power2.inOut` + cross-fade del fondo a blanco. Sirve para "de la pantalla del producto al mensaje" sin corte.
  - motion-video-kit (sin ver aún): "foreground fly-through", el claim y los logos cruzan la cámara con letras estiradas mientras la web destino YA está debajo (Contra Creative Arena ~9.3 s); "logo-portal", el hueco de la letra de marca llena el cuadro y es la escena siguiente (Bolt.new ~19 s). Ver §I.
- **Receta:**
  1. Fija el `transformOrigin` en el centro real del elemento: mídelo con getBBox o getBoundingClientRect.
  2. Primero un push suave de 1 a 1,2 en 5 frames.
  3. Luego el zoom: `scale → 9–40`, 0.18–0.24 s, `power4.in` o `expo.in`, con blur 0→14 px en los bordes.
  4. Al 70–85 % del zoom, corte limpio al color del elemento o a la escena B.
  5. La escena B entra con su propio push-in (1.2→1, 0.6 s, `expo.out`) o con un iris motivado (ver abajo).
  - **Variante portal:** la escena B se ve desde el inicio dentro del elemento, con `clip-path` o máscara.
- **Cuándo usarla:** una vez por pieza, en el paso de concepto a producto o de mensaje a marca. Repetida en recorridos por capítulos, se vuelve firma. No la encadenes dos veces ni la uses en ráfagas al beat, porque necesita unos 0.4 s para leerse.
- **Refinado con x-okswayam-058871 (dic-2026):**
  - x-okswayam-058871, variante "estallido de vecinos" (52,90–53,06 s). Un mic va centrado entre 4 avatares. En 3 frames a 50 fps (52,92–52,96 s), los avatares salen hacia afuera y hacia cámara con blur de movimiento. El mic queda solo y grande sobre un fondo azul desenfocado, y colapsa a un punto con destello en 4 frames (53,0–53,06 s). De ahí nace la escena siguiente: una X y luego una cápsula vertical que pasa canales cada ~0,5 s. Es el inverso del zoom-through: no entra la cámara, se van los vecinos. Receta: cada vecino `x: ±(dist·3), scale 1→2.5, filter blur 0→16px`, 0,08 s, `power4.in`, con stagger 0. El central `scale 1→1.6` en el mismo tramo. Luego corte a fondo desenfocado y el central `scale 1.6→0.05`, 0,08 s, `expo.in`. Úsalo cuando un elemento de un grupo es "el canal" y los demás sobran.

### Iris motivado (desde un punto que ya estaba)
- **Qué es:** un círculo crece desde un detalle real de la composición (el punto de una "i", un círculo de marca, el cursor que hizo clic, una burbuja) y revela la escena siguiente.
- **Visto en:**
  - yt-peteryang-sonnet55-videos (00:14, 10:51);
  - x-morse-colorful, doble iris desde el clic (01.05, 02.45…);
  - producción propia, revelado circular desde la burbuja o el hub.
- **Receta:**
  1. La escena B va en una capa con `clip-path: circle(0px at X Y) → circle(1100px at X Y)`, 0.35 s, `power2.inOut`.
  2. Para borde suave, usa `mask-image: radial-gradient(circle at X Y, #000 calc(var(--r) - 40px), transparent var(--r))` y anima `--r`.
  3. **Doble iris:** un segundo iris dentro del contenedor (`overflow:hidden`) cambia su skin en 0.2 s con `power3.out`, mientras el contenedor anima width/height/radius con `back.out(1.2)`.
  4. El texto de B entra un frame después, con blur de 8 a 0 en 3 frames.
- **Cuándo usarla:** siempre que el origen tenga sentido. Si el origen es arbitrario (el centro genérico), se ve como un plugin. Máximo unas 10 seguidas sin variar.

### Paneo rápido con desenfoque de movimiento
- **Receta:**
  - La escena saliente hace `x:-W, filter:blur(28px)` en 0.38 s con `power4.in`.
  - La entrante llega desde `x:0.7W`, con blur de 28 px a 0, en 0.55 s con `expo.out`, y arranca 0.1 s ANTES de que termine la salida para que no quede un frame vacío.
- **Visto en:** producción propia (hacku-que-es, 3.3 s); x-uxmiles, en el paso a la zona del teclado (06.0).
- **Refinado con gh-heygen-hyperframes-launches (código, dic-2026) · "cortar la curva":** el paneo puede ser mucho más corto si el corte cae a MITAD del movimiento. Claude paper (`index.html`, 38,8 / 40,3 / 49,9 s): saliente `xPercent −13` + `opacity →0.55` en 0,26 s `power2.in`; corte duro; entrante desde `x:+210, opacity .55, scale 1.02` → reposo en 0,4 s `power3.out`. Texture launch (más seco): saliente `x:−220, blur 8px` 0,11 s `power3.in`; entrante desde `x:+140, blur 8px` 0,16 s `expo.out`, o sus palabras desde `x:2400` con stagger 0,025 en 0,21 s. Reglas: la opacidad va en otro tween; detrás de ambas escenas el mismo fondo liso (el borde que queda al aire no se nota); la entrante ya viene moviéndose en la misma dirección.

### Corte por coincidencia medido
- **Receta:**
  1. Mide en un frame el recuadro real del elemento, detectando su borde por color.
  2. Calcula `scale = ancho destino / ancho origen` y el `x,y` que lleva el centro al destino.
  3. Zoom con `power4.in` en 0.42 s, más blur de 6 px al final.
- **Visto en:** producción propia (v1).

### Relevo de objeto hacia la cámara
- **Qué es:** un objeto que se repite viaja hacia el lente y llena el cuadro. El corte cae en el frame de máxima escala y el plano siguiente arranca con el objeto ya en otro contexto.
- **Visto en:** yt-nateherk-opus55-video-editing, spec ad de Lululemon (15:07–15:21).
- **Receta:**
  1. PNG recortado del objeto: `scale 0.3→2.5, rotation -15→5, y 40→-60`, 0.4 s, `power3.in`, más blur de 0 a 8 px en los últimos 4 frames.
  2. Corte duro. El plano B arranca con el objeto de 1.6 a 1 en 0.3 s con `expo.out`.
  3. Los títulos salen con blur de 6 px justo antes del corte y entran con `clip-path` de izquierda a derecha en 8 frames, 0.3 s después.
- **Cuándo usarla:** productos con variantes y metáforas de "pasar" algo.

### Barras de color escalonadas
- **Receta:**
  1. Tres franjas a sangre con `xPercent 100→0`, `stagger:0.066`, 0.25 s, `power4.inOut`.
  2. Cambia de escena bajo la última franja.
  3. Sal con `xPercent 0→-100` en el mismo orden. Total, unos 0.6 s.
- **Visto en:** yt-peteryang-sonnet55-videos, videoclip "2031" (15:21).
- **Cuándo usarla:** piezas juguetonas y videoclips. En piezas corporativas, usa una sola barra.

### Flash que se apaga y forma el logo con teselas
- **Qué es:** un flash blanco decae y cientos de teselas (capturas reales) vuelan hasta formar el logotipo.
- **Visto en:** yt-nateherk-opus55-video-editing (09:36).
- **Receta:**
  1. Flash de 1 frame que se apaga en 0.2 s con `power2.out`.
  2. Muestrea el logo en un canvas para obtener unas 600 posiciones.
  3. Teselas de 14×9 px con thumbnails reales, desde posiciones con z aleatorio: 1.0 s con `expo.out` y stagger aleatorio de 0.4 s.
  4. Push-in de 0.8 s hacia un detalle del logo.
- **Cuándo usarla:** en marcas que son "la suma de la gente" (comunidades, clientes). No con logos de trazo fino.

### Disolver en partículas y reordenar
- **Visto en:** x-donaldjewkes-claude-pop (00:47–00:50).
- **Receta:**
  1. Muestrea el sujeto en una rejilla de 6–8 px (color y posición) y también la forma destino. Empareja los puntos por índice, ordenados en x.
  2. Fase 1 (0.6 s): jitter de ±40 px con `power2.in`.
  3. Fase 2 (0.9 s): viaje al destino con `expo.inOut` y stagger aleatorio de 0.0015.
  4. La palabra se estampa en el beat.
- **Cuándo usarla:** una sola vez por video, como metáfora de transformación.

### Descongelar en fichas (flip 3D sobre el beat)
- **Visto en:** producción propia (hacku-que-es, 12.4–14.4 s).
- **Receta:**
  1. Contenedor `.tile{perspective:900px}` y `.flip{transform-style:preserve-3d}` con dos caras en `backface-visibility:hidden`; la trasera va en `rotateY(180deg)`.
  2. En cada beat: `rotationY:180`, 0.32 s, `back.out(1.4)`, más un golpe de escala de 1 a 1.14 con yoyo de 0.1 s.
- **Cuándo usarla:** antes/después y problema→solución.

---

## B · Tipografía y texto

### Palabra estampada en el beat
- **Qué es:** texto gigante (30–60 % del alto del cuadro) que aparece completo en el frame exacto del golpe, sin fundido, y se arma palabra por palabra en beats sucesivos.
- **Visto en:** x-donaldjewkes-claude-pop (00:02, 00:22, 01:43).
- **Receta:**
  1. `tl.set(word,{autoAlpha:1}, beat[i])` más un pop de `scale 1.06→1` en 0.12 s con `power2.out`.
  2. Orden de capas: fondo, palabra, personaje, UI.
  3. Sale con un corte duro en el downbeat siguiente, con grano en `multiply`.
- **Cuándo usarla:** música con letra o un tagline corto. Nunca con más de 4 palabras por línea ni con voz explicativa encima.

### Máscara-banda con palabra y desenfoque de movimiento
- **Visto en:** yt-peteryang-sonnet55-videos (00:09).
- **Receta:**
  1. La banda crece `scaleY 0.01→1` en 2 frames con `expo.out`.
  2. El texto sube dentro de ella (`overflow:hidden`): `yPercent 110→0`, 0.2 s, `expo.out`, stagger de 0.03 por letra.
  3. Blur vertical con SVG `feGaussianBlur stdDeviation="0 6"` que baja a 0 en 6 frames.
  4. Cambia de palabra cada 0.5 s, en el beat.

### Montaje tipográfico a medio beat
- **Visto en:** x-stephanlivera-showreel-max (00:11.25).
- **Receta:**
  1. Una palabra por corchea (0.234 s a 128 BPM) con corte duro. Cada palabra usa una entrada distinta:
     - ancho variable 150→100 más separación RGB;
     - `x -80` con blur;
     - letras por máscara vertical;
     - letras con `rotation ±40` y `back.out`.
  2. Máximo 3 colores de fondo. La última palabra se sostiene un beat.
- **Cuándo usarla:** un eslogan de 4–6 palabras justo antes del cierre. ⚠ Es el cliché número 1 de Opus (sección F): úsalo con contenido propio, nunca en la apertura.

### Letras que se vuelven puntos → objetos (morph texto→grilla)
- **Qué es:** las letras colapsan en puntos y los puntos pasan a ser los objetos del plano siguiente: pastillas, una grilla o un muro de contenido.
- **Visto en:** x-stephanlivera-showreel-max (00:03.3); yt-nateherk-opus55-video-editing (00:17).
- **Receta:**
  1. Pon un div circular de 18 px sobre cada letra.
  2. La letra hace `scale→0` en 0.16 s con `power3.in` (stagger de 0.05); el punto hace `scale 0→1` con `back.out(3)`.
  3. Los puntos se estiran en pastillas (width de 18 a 120 px, radio de 50 % a 12 px, 0.25 s, `power3.inOut`, blur horizontal) o saltan en arco (x lineal, y en keyframes `power2.out`/`in`).
  4. Pasan a posiciones de grilla con FLIP en 0.35 s con `expo.out`.
  5. Cada celda se revela con `clip-path: inset(50%) → 0`.
- **Cuándo usarla:** para pasar de concepto a prueba de volumen. Textos de máximo 8 letras; si es más largo, colapsa por palabra.

### Anotaciones manuscritas que explican el movimiento
- **Visto en:** x-himanshu-showreel-sound (00:00.8, 00:02.5, 00:06.0); x-usewonder-launch (t = 39.2–39.8 s, en el end card: flecha curva + "Now in Public Alpha" junto al wordmark, una sola nota).
- **Receta:**
  1. Fuente tipo Caveat o Kalam de 28–34 px, rotada −3°.
  2. La flecha se dibuja con `stroke-dashoffset` en 0.35 s.
  3. El texto se escribe con `clip-path` de izquierda a derecha a 0.03 s por carácter, empezando 0.15 s después del evento que describe.
  4. Si hay corrección, tachado con `scaleX` y luego la nota correcta.
  5. Una nota a la vez; azul para lo correcto y rojo para el error.
- **Cuándo usarla:** ⭐ microaprendizaje y explicativos (encaja con hackü, adaptada a la marca). No en piezas de lujo.

### Trazo a mano como sistema de énfasis
- Visto también en: x-prayag-claude-video (t = 13,1–13,9 s: círculo rojo en ~0,5 s y nota manuscrita).
- **Visto en:** yt-peteryang-sonnet55-videos (06:34, 10:48).
- **Receta:**
  1. Elipse irregular que no cierra (se pasa un 10 % del inicio) con `strokeDashoffset len→0` en 0.33 s.
  2. El tachado se dibuja en 4 frames.
  3. Empieza 3–4 frames después de que la palabra se asienta. Repítelo en todo el video como gesto de marca.

### Chip anclado al gesto (talking head)
- **Qué es:** una tarjeta con ícono y texto aparece donde señala quien habla, en la palabra exacta del transcript.
- **Visto en:** yt-nateherk-opus55-video-editing (00:05).
- **Receta:**
  1. El timestamp sale de la palabra en el transcript.
  2. Entrada con opacity y blur de 10 a 0 en 8 frames, `power2.out`.
  3. El texto llega en dos tiempos (nombre, y luego el dato 0.5 s después).
  4. Sale en 0.2 s.
- 🚫 hackü en su versión *liquid glass*. En hackü, usa una tarjeta sólida de la marca (blanca, borde lila, sombra con tinte morado).

---

## C · Continuidad, cámara y física

### Una forma que nunca corta (UI morph)
- **Qué es:** un solo contenedor cambia tamaño, radio y color de estado en estado; un cursor dispara cada cambio y el último frame es igual al primero.
- **Visto en:** x-morse-colorful (15 s, 10 estados, uno cada 3 beats); dataset de la tendencia (@twoclipping, @verbove).
- **Receta:**
  1. Resortes en forma cerrada (`Motion.track` para valores con varios objetivos, overshoot de ~3 %, se asienta en 8–10 frames).
  2. El contenido viejo sale con blur de 8 px en 0.15 s; el nuevo entra con blur en 0.2 s, con 0.1 s de solape (`Motion.swapAlpha`).
  3. Cada estado empieza en un beat.
- **Refinado con gh-heygen-hyperframes-launches (código, dic-2026):** `connector-morph.html` (0–6,7 s): un contenedor pasa por 4 interfaces (botón "+" → menú → tarjeta → caja de prompt) animando solo `width/height/borderRadius/background/boxShadow` (0,55–0,7 s `power3.out`). Cada capa de contenido sale en 0,22–0,28 s y la nueva entra en 0,32–0,36 s, 0,22–0,38 s más tarde. El último estado copia la sombra y el tamaño del composer de la escena siguiente, así el paso de escena es corte duro. Solo un botón de toda la pieza reacciona al clic (`scale 1.07` y más oscuro); los demás clics son solo del cursor (`scale .84` 0,1 s `power2.in` → 1 en 0,22 s, origen en la punta). Los hover se animan desde el mismo color con alfa 0: si arrancan desde negro transparente pasan por gris oscuro y se ve un destello.

### Objeto relevo (baton físico)
- **Qué es:** un único elemento con física recorre todos los estados, y cada componente nace donde el objeto aterriza.
- **Visto en:** x-uxmiles (00:00–00:07); x-himanshu-showreel-sound (la pelota cruza todo el reel).
- **Receta:**
  1. Un solo nodo en la timeline maestra.
  2. Caídas de `beat/2` con `power2.in`, subidas con `power2.out` y `x` lineal, para que el arco sea parabólico.
  3. El destino entra con `from {scale:0.9, opacity:0, blur 6px}`, 0.3 s, `back.out(1.4)`, 0.15 s antes del impacto.
- **Cuándo usarla:** demos sin voz de menos de 15 s y estados con relación causal.
- **Refinado con x-pablojmy-962350 (dic-2026):**
  - Visto en: **x-pablojmy-962350** (21–41 s): la misma pelota cruza 4 espacios con corte seco (hoyo en el pasto → tubo en la pared → tubería de ladrillo → sala de las ratas). Cada plano dura ~4 s y la pelota entra por el borde opuesto al que salió en el plano anterior. Hay un hueco de audio (−45 dB) justo antes de que caiga al hoyo (t≈24 s).
  - Refinamiento: entre escenas que NO comparten espacio, el relevo funciona con corte seco si la dirección de salida y la de entrada coinciden (sale por abajo → entra por arriba) y la velocidad se conserva (`power2.in` al salir, misma velocidad lineal al entrar, sin volver a acelerar). No hace falta un morph.

### Rebote en el beat con squash & stretch
- **Visto en:** x-uxmiles (00:03.97–00:05.97).
- **Receta:**
  1. Impacto exacto en el beat `b`, con el punto más alto en `b + P/2`.
  2. En el contacto, con `transformOrigin` "50% 100%": `scaleX 1.6 / scaleY 0.6` en 0.05 s, luego `0.9 / 1.15` en 0.06 s y vuelta a `1 / 1` en 0.1 s con `power2.out`.
  3. La superficie golpeada baja 3 px con yoyo.
- **Cuándo usarla:** pulso claro de 100–130 BPM. No en marcas serias, porque se lee como caricatura.

### Follow-cam con retraso sobre retícula
- **Visto en:** x-uxmiles (00:00.4–00:06.0).
- **Receta:**
  1. La cámara es la transformación de `#world`.
  2. Calcula `cam(t)` con la posición del objeto en `t - 0.12 s`, o usa tweens de 0.6–0.8 s con `power2.inOut` que arrancan 0.1 s después de cada movimiento. Tiene que ser determinista (no uses lerp con estado).
  3. Retícula de puntos de 1.5 px cada 32 px, con opacidad 0.08.

### Rebobinado con zoom-out para cerrar el loop
- **Visto en:** x-uxmiles (00:07.0–00:08.3).
- **Receta:**
  1. `#world` escala a 0.35 en 0.5 s con `power3.inOut` y, a la vez, `tlStates.tweenTo(0,{duration:0.9})` (reversa ×4–6).
  2. Push-in al encuadre inicial en 0.4 s.
  3. Sostén el estado 0 durante 1.2–1.7 s.
- **Cuándo usarla:** loops y reveals de "todo el sistema". No cuando el cierre tiene que ser un CTA.

### El control es la transición (diegético)
- **Qué es:** el valor que se manipula dentro de un componente (color, tema, zoom) controla una propiedad global de la escena.
- **Visto en:** x-morse-colorful (05.30–07.30, el color picker cambia el fondo).
- **Receta:**
  1. `gsap.to(state,{hue, duration:1.4, ease:"power2.inOut", onUpdate(){…}})` actualiza el fondo, el swatch, el texto hex y el thumb.
  2. Las formas decorativas usan `color-mix(in oklch, var(--bg), white 12%)`.

### Estado vivo vs. congelado (principio de movimiento)
- **Qué es:** lo viejo se mueve a pasos secos (`steps(3)`) y sin ambiente; lo nuevo entra como un chat (escala 0.75, alfa 0.6→1, 0.12 s, `power2.out`, desde la esquina del remitente).
- **Visto en:** producción propia.

### Indicador que se estira
- **Receta:** borde delantero rígido (320/30) y trasero blando (140/22), con `Motion.indicator`.

### Desenfoque de movimiento por subframes
- **Qué es:** 4 subframes promediados con ffmpeg `tmix`. En HyperFrames basta con blur puntual en los movimientos rápidos.
- **Visto en:** x-morse-colorful (segmented control); los tres showreels.

---

## D · Estructura, ritmo y sonido

### Cortes sobre el pulso real
- **Qué es:** el 73 % de los cortes cae a ±0.2 beat del pulso real (por azar sería ~40 %).
- **Visto en:** x-donaldjewkes-claude-pop (145 BPM). En x-stephanlivera-showreel-max, los 9 cortes caen a ±2 frames.
- **Receta:** mide con `scripts/beats.py` (corrige la octava; ojo con el tempo a la mitad o al doble). Alterna ráfagas de 0.3–0.4 s con planos de 3–5 s.
- **Refinado con x-tinrab-899307 (dic-2026):**
  - **Visto en:** x-tinrab-899307 (120 BPM; cortes de sección en 21.5, 23.5, 25.5, 27.5, 31.5, 35.5, 41.5 y 45.5 s, todos primer tiempo de compás en grilla de 2 s; el anillo central muestra `compás:tiempo:semicorchea` (10:0:0 en 21.5, 11:0:0 en 23.5) y lleva un espectro radial alrededor)
  - **Refinamiento de receta:** `bar = 4*60/BPM`; `cutAt(n) = t0 + n*bar`; secciones de 1 compás para listas (SYNTHS/EFFECTS) y de 2–3 compases para lo que se teclea. Dentro de la sección, los ítems de lista entran uno por semicorchea (`stagger: 60/BPM/4` ≈ 0.12 s) con fundido gris→acento en ~4 frames, dos columnas en paralelo. Título de sección: máscara vertical (`clip-path: inset(100% 0 0 0)` → `inset(0)`) + `y: 10→0` en 6 frames `power3.out`, arrancando en el frame del corte. Contador opcional: texto `${bar}:${beat}:${six}` calculado desde t.

### UI diegética persistente (fecha, medidor, karaoke)
- **Qué es:** capas fijas que cruzan todos los cortes y cuentan el arco aunque el video esté en silencio: una fecha que avanza, un medidor que sube por acto y un subtítulo en píldora con la palabra activa.
- **Visto en:** x-donaldjewkes-claude-pop (00:23, 01:47, 02:06).
- **Receta:**
  1. Capa `position:fixed`.
  2. El medidor se anima en cada acto con `snap:{val:1}`, 0.4 s.
  3. El karaoke usa los timestamps de las palabras: color 0.05 s más un subrayado con `scaleX` en 0.15 s.
- **Cuándo usarla:** muchos planos cortos y un arco que se puede medir. ⚠ En hackü, solo si el dato es real y sin estética de HUD técnico.
- **Refinado con x-s0fiajara-999695 (dic-2026):**
  - **Visto en:** x-s0fiajara-999695 (6.3–26.9 s). Tarjeta "Muse's list" arriba a la izquierda con 5 filas, una tarea por plano: la fila activa va en bold con banda celeste a todo el ancho; tras el corte, la fila anterior aparece con check verde y texto gris tachado, y la siguiente queda activa.
  - **Receta (checklist por plano):** tarjeta `position:absolute` blanca, radio 8 px, sombra suave, ~25 % del ancho. En cada corte: `opacity 1→0` lineal en 3 frames (0.12 s) que TERMINA en el frame del corte; 1–2 frames sin tarjeta; `opacity 0→1` lineal en 3–4 frames con el estado nuevo ya aplicado (`.done` = check verde + `text-decoration: line-through` + color gris; `.active` = `font-weight:700` + banda `#E3F0FF`). Mejora que la referencia NO tiene: tras el fade-in, dibujar el check con `stroke-dashoffset` en 0.2 s `power2.out` y el tachado con `scaleX 0→1` (origin left) en 0.18 s, y mover la banda activa con `y` 0.25 s resorte snappy. Si el plano trae información importante arriba, la tarjeta se muda a otra esquina (la referencia la baja abajo a la izquierda en el plano del calendario).
  - **Cuándo:** demos de un agente que hace N tareas. Las filas deben ser ≤5 y tener ≥22 px en 1080p si va para el celular (la referencia usa ~14 px en 720p y no se lee). Cuándo no: si cada tarea dura menos de 2 s, porque el fade de 0.24 s se come la lectura.

### HUD técnico persistente 🚫 hackü
- **Qué es:** esquinas en L, "REC ● 120 BPM", timecode, contador de frames, barra de progreso y nombre de sección numerado.
- **Visto en:** yt-nateherk (00:12–00:27), yt-peteryang (00:08–00:35), x-stephanlivera.
- **Receta:**
  1. Capa fija en mono de 11–12 px al 55 % de opacidad; esquinas de 24 px a 32 px del borde.
  2. Barra de progreso con `ease:"none"` y cambio de sección con scramble de 0.3 s.
- **Cuándo usarla:** showreels técnicos y lanzamientos de dev tools. Prohibido en hackü por el brief.

### Cambio de color de fondo en el beat
- **Visto en:** x-donaldjewkes-claude-pop (00:27, 00:30, 02:08).
- **Receta:** `tl.set(root,{"--ray": palette[i]}, beat[i])` en 4–6 beats seguidos, con los rayos del sunburst `rotation:+=4` en `steps(1)`. Para impacto, duotono invertido en un solo beat.
- **Cuándo usarla:** estribillos, reveals y clímax. Máximo unos 6 golpes seguidos.

### Montaje de callbacks + bookend
- **Visto en:** x-donaldjewkes-claude-pop (02:13–02:21, rima con 00:00).
- **Receta:**
  1. Reusa las escenas icónicas, cada una de 1 beat, con corte duro y `scale 1.04→1`.
  2. Cierra con el mismo gesto de la apertura.
- **Cuándo usarla:** piezas de 60 s o más.

### Silencio visual de papel vacío
- **Qué es:** 3–4 frames de fondo liso, en medio de una ráfaga, justo antes de la línea principal.
- **Visto en:** x-donaldjewkes-claude-pop (02:04).
- **Cuándo usarla:** una vez, antes del mensaje o del CTA. No es una pausa larga: son 0.12–0.15 s, así que no contradice la regla de hackü de "sin pausas muertas".

---

## E · Datos, UI y prueba

### Contador tragamonedas
- **Visto en:** x-robj3d3-showreel-xhigh (00:11.4).
- **Receta:**
  1. Cada dígito es una columna 0–9 repetida 3 veces en una máscara.
  2. `yPercent` al destino en 0.9 s con `expo.out`, stagger de 0.06 desde el final, y blur vertical con `stdDeviation="0 8"` que baja con el tween.
  3. El "+" entra con `back.out(3)` al final.
- **Cuándo usarla:** métricas reales, máximo 3 por pantalla. ⚠ hackü prohíbe el "número gigante que cuenta hacia arriba": úsalo solo en tamaño de UI.

### Carrera de curvas
- **Visto en:** x-stephanlivera-showreel-max (00:04.0); x-himanshu-showreel-sound (00:06.0).
- **Receta:**
  1. N filas recorren la misma distancia en el mismo tiempo, cada una con un ease distinto.
  2. Estela proporcional a la velocidad (`scaleX` y blur calculados en `onUpdate`) y un ícono de la curva dibujado con `stroke-dashoffset`.
- **Cuándo usarla:** comparar opciones (antes/después, planes). Siempre con una etiqueta que diga qué se compara.

---

## F · Gramática por defecto de Opus (evitar como cliché)
Sale de comparar 3 reels con el mismo prompt de una línea (stephanlivera, robj3d3, himanshu). Los tres comparten esto al detalle:
- Pista de 128 BPM, subida entre 0 y 1.9 s y el gran reveal a ~1.9 s.
- Golpe final a ~13.1 s y placa quieta de ~2 s ("disponible para proyectos" o CTA).
- El reel habla de sí mismo ("CLAUDE / motion designer") en vez de un cliente o una idea.
- Palabras con punto final en color de acento ("MOVE.", "Hope.").
- Un punto o pelota como protagonista, con zoom-through a ese punto como transición estrella.
- Ráfaga de palabras sueltas al medio beat. Enseñar los principios de animación como prueba de oficio.
- HUD metatécnico (timecode, FPS, BPM, parámetros de spring escritos en pantalla).
- Iris y ondas de anillos concéntricos. Desenfoque de movimiento fuerte en toda entrada rápida.
- Un acento saturado (coral o azul eléctrico) sobre negro o crema. Grotesca negra más serif itálica de contrapunto.
- En modo producto: negro con brillo rojo, última palabra en serif itálica, "11,294+" y un botón con barrido de brillo.

**Regla:** si el video resultante tiene 3 o más de estos rasgos, está en piloto automático. Rompe al menos la estructura (los tiempos de 1.9 y 13.1 s) y el contenido (que hable de la marca o de una idea).

---

## G · Método (lo que enseñan las referencias)
- **Referencia primero:** pásale a Claude el enlace o el archivo de un video que te guste y pídele ese estilo con tu historia (Peter Yang). Nombrar un estilo supera describirlo.
- **Convierte en skill todo estilo que repitas,** incluida una skill construida a partir de un video de referencia, y actualízala después de cada corrida con "esto sí, esto no" (Nate Herk).
- **Pipeline de edición (Nate):**
  1. Transcribir (ElevenLabs o Whisper).
  2. Cortar errores y silencios.
  3. Planear los beats ("aquí aparece X").
  4. Aplicar skills de estilo.
  5. Autoverificación con tiras de frames del propio render.
- **Revisar keyframes antes del render:** HyperFrames lo permite. El feedback se puede dar por dictado de voz (Peter).
- **Iterar con frases cortas:** "hazlo mejor", "esta plantilla es aburrida, olvídala, sé creativo como un estudio profesional" (Peter).
- **Música:** el modelo propone 3 pistas y sincroniza con la elegida. Suno para música seria; modelo de video (Seedance/Kling vía fal.ai o kie.ai) para planos cinematográficos (Peter, Nate).
- **Generar y calcar (Donald):** un modelo de video da la física base y el código redibuja todo encima con un sistema propio (3 tintas, risografía), así 153 planos se ven como una sola pieza.
- **Sistemas pequeños y consistentes:** 2–3 tintas, una o dos familias tipográficas y un gesto de marca que se repite. Eso permite variar todo lo demás sin que parezca collage (stephan, Donald, Peter).
- **Por concepto, no por técnica:** una idea gráfica distinta por escena, pero con transiciones que nacen de elementos en pantalla (un ~75 % de continuidad de forma en el mejor reel).
- **Proceso real:** 12 h autónomas desde un brief dictado de 9.500 caracteres (Donald). "El post dice un solo prompt; el prompt real tiene 10k caracteres, skills, ejemplos y keys" (Thariq, equipo de Claude Code).
- **Sistema de marca a escala de cuadro (`FRAME.md` de HeyGen, `gh-heygen-hyperframes-launches`):** el design system se reescribe para video en unidades del cuadro (vw, no px) con chequeos por frame: un elemento domina 3–6× al siguiente; 55–75 % del cuadro vacío en planos sueltos; un acento por cuadro; el tamaño del titular sale del número de palabras (≤3 → 9vw, 4–6 → 6,2vw, 7+ → 4,2vw, ancho ≤ 78vw); piso de lectura 1,4vw (27 px a 1920); máx. 2 cuadros seguidos con el mismo anclaje; las cifras vienen del guion. Útil como plantilla para el `style_guide.md` de hackü.
- **Trabajo entre agentes (HeyGen):** cada proyecto deja `HANDOFF.md` con el estado, los tiempos de cada beat en código y las preferencias aprendidas ("separar opacidad de posición y blur", "nunca cámara lineal", "revisar con scrub en Studio, no renderizar en cada cambio").
- **Escena como script + gates (Hexmos, `yt-hexmos-livereview-blender`):** en Blender nada se toca a mano: scripts `bpy` escritos por Claude generan la escena y el `.blend` es un artefacto de build. Gates antes de cada render: sonda de pie (rayo hacia abajo desde el dedo más bajo cada 3 frames; pies flotando o hundidos = falla), número de frame quemado en las copias de revisión, borrador a 360p (~0,33 s/frame) sin ray tracing ni motion blur. Al recibir el render: número exacto de frames, PNG que decodifican y ningún frame negro. "Si se mueve como humano, se busca (mocap); si es código, lo escribe el LLM."
- **Tarjeta de 6 líneas y "quién lo revisa" (Ember, `x-emberxbt-blender-course`):** antes de cada pedido 3D: QUÉ · TAMAÑO · ASPECTO ("copia la luz, no la forma") · CÁMARA · CHEQUEOS · PARAR, y "dime qué falta en esta tarjeta y espera". Cada riesgo tiene dueño: lo que se mide → script (`check.py`: huecos con el apoyo, cruces, tamaño real, todo dentro de cámara, mallas sin material, nombres por defecto; PASS/FAIL con el número); lo que se ve → render; lo que se siente (ritmo) → persona. Cada build tiene un prompt "Build" y otro "Push" ("compáralo con una foto real y agrega lo que capturaría una cámara").

---

## H · Del hyperframes-student-kit (Nate Herk)
Fuente: `_repos/hyperframes-student-kit` (MIT / pipeline permission). ⚠ Su skill `motion-showreel` codifica la gramática §F (HUD, reveal ~1.8 s, punto protagonista, placa quieta): tomar sus técnicas y scripts, no su estructura.

### Recolor por variables CSS (el significado cambia sin corte)
- Qué es: el mismo diagrama cambia de significado interpolando sus variables de color ("global" → "asequible").
- Visto en: MOTION_PHILOSOPHY.md §3.3.
- Receta: nodos con `var(--edge)` / `var(--node-glow)`; `tl.to('.flowchart', {'--edge':'#…','--node-glow':'rgba(…)', duration:0.6, ease:'power2.inOut'}, t)`.
- Cuándo: dos ideas relacionadas sobre el mismo diagrama; máximo una vez por escena. (Distinto de "color de fondo en el beat", que salta de golpe.)

### Estela de luz que esconde el corte
- Visto en: MOTION_PHILOSOPHY.md §3.2; video-projects/linear-promo-30s (1.9 s).
- Receta: raya 40 % × 8 px `linear-gradient(90deg,transparent,#fff,transparent)` + `blur(6px)`, `xPercent -100→250, scaleX .5→1.5, .4 s power3.in`; objeto saliente `x:30%, scale:.4, blur 30px` en .5 s `power3.in`, entrante desde `x:-80%` 0.15 s después; el `data-start` siguiente cae en el pico de la raya.
- Cuándo: cambiar un objeto por otro. Nunca por defecto; sin whoosh genérico.

### Palabra portadora con cola que decae
- Receta: desplazamientos 360 → 120 → 60 → 25 → 12 px; portadora `expo.out` .33 s, cola `power2.out` .20 s; anclada a los onsets de la transcripción; en el remate, lo visual 0.2 s antes que el audio.
- Cuándo: frases de voz en off de 3–6 palabras (rompe el "todas con y:30").

### Foco por luma (un solo elemento encendido)
- Receta: `lit(t, activos)` por beat; opacidad activo 1 · contexto .56 · gastado .33 · retirado 0; el rótulo hereda el estado; una sola autoridad de opacidad por elemento. Ver references/storytelling.md.
- Cuándo: diagramas que se acumulan (explicativos de hackü).

### Muro de huecos (open loop) con odómetro rotulado
- Receta: N huecos como "cavidad" (línea oscura arriba, clara abajo) plantados en el gancho; cada sección acopla su gráfico real con un movimiento de cámara de ~1.4 s; el numeral rueda como odómetro en el mismo gesto con un rótulo de 1–2 palabras.
- Cuándo: guiones "N pasos / módulos / herramientas". ⭐ Cápsulas de hackü.

### Stop-motion a pasos ("rodado en dos")
- Receta: kickers `ease:'steps(4)'`, recortes `back.out(1.8–2.2)`, grano con `backgroundPosition` en `steps(4)` y repeat finito, empuje de cámara lineal 1→1.06.
- Cuándo: estética papel/documental. No mezclar con resortes suaves.

### Papel tapiz tipográfico → bandas → inversión
- Receta: 12 filas con `-webkit-text-stroke` a −12°, filas alternas en sentidos opuestos, 2 filas rellenas; un `tl.set` invierte fondo y texto en el downbeat.
- Cuándo: subir energía antes de un pago, una vez por pieza.

### Glitch RGB por rebanadas
- Receta: 3 copias (rojo, cian, blanco) desplazadas con `mix-blend-mode:screen` + 4–6 franjas `clip-path: inset()` que se mueven en frames alternos (valores sembrados), todo por `tl.set`.
- Cuándo: solo dentro de una ráfaga, 0.25–0.5 s. Fuera de eso es cliché.
- Variante 3D (gh-heygen-hyperframes-launches, `vfx-heygen-combined`): la frase en 3 planos aditivos (solo R, solo G, solo B) que se separan en Z y giran cada uno distinto mientras la cámara orbita, ~2 s. Es la versión cara del glitch; mismo límite: una vez, y 🚫 en hackü.

### Color reservado para el clímax + alternancia de valor por capítulo
- Qué es: base + un acento cargan el 75 %; un segundo color aparece recién en el clímax. Cada cambio de capítulo invierte el valor (oscuro↔claro o neutro↔saturado).
- Receta: declararlo en el brief; verificar la alternancia con la serie de luminancia de `scripts/kit/analyze-reference.mjs`. En hackü, el color reservado sale de la paleta de marca (p. ej., el morado sólido de Integraciones).

### Hueco pre-drop
- Receta: `node scripts/kit/splice-music.mjs … --gap N` baja la música a −16 dB el medio beat previo al beat N; en pantalla 2–3 frames quietos y el golpe (iris/flash) en el downbeat.
- Cuándo: una vez, en el punto medio. Versión sonora del "silencio de papel vacío".

### El objeto se vuelve el punto del logo (cierre)
- Qué es: el objeto protagonista (el teléfono) se contrae en dos tiempos hasta ser exactamente un punto del logo real, y el logo se revela desde ese punto.
- Visto en: producción propia, hacku-asistente-vende v3 (39,41–40,0 s).
- Receta: calcula el centro y el diámetro del punto en el PNG (en hackü, el punto rosa de la ü: x 1455/1500, y 100/473, Ø 66 px del original). Paso 1: forma → orbe de marca de 140 px en el centro, 0,34 s, `power3.inOut`. Paso 2: orbe → punto exacto con su color, hasta el downbeat, `power2.in`. En el downbeat: el logo entra con `clip-path: inset(0 0 0 100%) → inset(0)` (se abre desde el lado del punto), 0,55 s, `power3.out`, y la forma se apaga en 0,08 s.
- Cuándo: cierres con logo cuando hubo un objeto persistente. No sirve si el logo no tiene un punto o una forma simple.

---

## I · De 28 launch films (motion-video-kit)
Fuente: echris6/motion-video-kit (MIT), `launch-film-notes.md` y `motion-grammar.md`, análisis de 28 films de lanzamiento del portafolio de Skale. **Aún no los ingerimos nosotros:** los tiempos son de sus notas y las recetas son nuestra traducción a GSAP. Cuando ingieras el film (está en `QUEUE.md §Launch films`), afina la receta y cambia "sin ver" por el slug.

**Las 6 reglas de la gramática** (úsalas como chequeo del shotlist):
1. El primer plano es la transición: un titular, logo o forma cruza la cámara con blur direccional mientras la escena siguiente ya está debajo. Nunca un hueco vacío entre escenas.
2. Un actor persistente (foto, cursor, tarjeta, riel) conserva su identidad entre planos. Reveals sin relación en fila = diapositivas.
3. La densidad viene de la jerarquía: un movimiento primario (cámara u objeto), stagger secundario en tarjetas y rótulos, detalle terciario fino (barridos de borde, ticks de estado), todo solapado. No arrancar y frenar todo el cuadro en cada beat.
4. Cambiar de velocidad, no derivar a ritmo constante: objetivo legible → salida rápida → llegada que frena.
5. Suave no es solo disolvencias: el corte duro funciona si sujeto, escala, dirección y material coinciden y el movimiento sigue después del corte.
6. Causa → efecto: escaneos producen hallazgos, prompts producen artefactos, botones producen estados.

Composición: una sola dirección de wipe y una sola posición de título en una serie de planos parecidos; el título saliente se va antes del wipe y el entrante llega después. 1–2 focos de lectura a la vez.

### Selección → expansión
- Visto también en: x-prayag-claude-video como «vista previa viva que se expande»: la MISMA escena (compuesta a 1080×1920 y escalada dentro de la tarjeta) crece por FLIP a pantalla completa en 0,3–0,4 s `expo.out`, radio 12→0; la animación interna nunca se reinicia (depende del t global).
- Qué es: el marco seleccionado (con su borde de selección) crece hasta ser el espacio de trabajo del plano siguiente.
- Visto en: **x-usewonder-launch** (t = 2.5–4.0 s, cuadro a cuadro en `x-usewonder-launch/study/key_2.6_4.1_24fps.jpg`; y t = 24.5–24.9 s como iris de halo que aísla la imagen seleccionada). Sin ver aún: Wonder 1er video (L12, ~11–13 s), AsideHQ 05 (~18 s, el cursor cruza el dock y la app se abre en abanico hacia arriba).
- Receta A, FLIP (listado → detalle): borde de selección `outline` que aparece en 0.15 s `power2.out` sobre la tarjeta → FLIP de la tarjeta a pantalla completa (mide `getBoundingClientRect` de origen y destino, anima `x,y,scaleX,scaleY` 0.5 s `expo.inOut`) mientras sus vecinas bajan a opacidad .3 con blur 6 px; el contenido detallado se materializa dentro al 70 %. El cursor es el actor que causa el clic.
- Receta B, como la hace Wonder (la selección se abre y la cámara la atraviesa, ~1,1 s en total):
  1. Ancla: el elemento lo acaba de crear el cursor (ver "Cursor que dibuja el contenedor y lo llena"). El cursor SALE del cuadro antes de la transición (0,3 s, hacia abajo): la selección queda sola.
  2. 0,00–0,30 s: push de cámara casi imperceptible `scale 1→1.04` `power1.in` (arranque que no se nota).
  3. 0,25–0,50 s: el marco de selección se ensancha más allá del cuadro (`scaleX` del outline a ~3, las líneas se curvan: `border-radius` grande en el eje largo o un SVG path con flecha de curvatura 0→24 px); el badge de medidas escala con él.
  4. 0,45–0,70 s: zoom-through `#world scale 1→18` `expo.in` con el `transformOrigin` en el HUECO entre dos letras (no en el centro: el contraglifo es la cortina) y blur horizontal 0→24 px en los últimos 0,15 s.
  5. 0,70–0,95 s: 6 cuadros a 24 fps de color de fondo plano (#F1F4F8): el blanco ES el corte.
  6. 0,95–1,35 s: la UI siguiente entra en `scale 2.5→1` `expo.out` (blur 8→0 en los primeros 0,15 s) con su acción YA en marcha (el tecleo empezó antes del corte) y sigue alejándose muy lento (1→0.96 en 1,5 s).
- Cuándo: B para cambiar de capítulo dentro del mismo producto sin corte (título → primer pedido; marca subida → editor). Máximo 1–2 veces por pieza. En 9:16 apunta el zoom a un hueco que quede en el tercio central.
- Cuándo: "del listado al detalle" en demos de producto (un reto de hackü → su vista completa). ⭐ hackü.

### Resultado que se materializa
- Qué es: primero aparece el cascarón, luego sus regiones se llenan en orden (estado, fecha, acción) y el estado final queda legible.
- Visto en: **x-usewonder-launch** (t = 6.5–7.2 s artboard: título → swatch rojo → paleta en stagger → imagen que aparece desde una neblina blanca; t = 14.0–14.6 s al pegar: bloque SÓLIDO del color de marca → pintura → título blanco → líneas; t = 19.8–23.0 s placeholder "Wondering…" en degradado pastel con handles que crece y se vuelve la landing). Sin ver aún: Replit Slides 11 (~16.4 s): puntos verdes → tarjeta que crece mientras un lavado de color revela sus regiones.
- Receta: contenedor `scale .92→1, opacity 0→1` 0.35 s resorte default; regiones como skeletons (`background` gris de marca) que cambian a contenido real con stagger 0.08 s, cada una con `clip-path: inset(0 100% 0 0) → inset(0)` 0.25 s `power3.out`; el CTA/estado de la tarjeta al final con un pop `back.out(1.6)`.
- Variante Wonder "color primero" (≈0,6 s): el placeholder no es gris sino el COLOR de la marca en bloque sólido (aparece en 1 cuadro, sin fade, justo tras el ⌘V/clic); a los 0,2 s la imagen entra por `clip-path` o fundido 0,15 s ocupando su región; a los 0,35 s el título en blanco (tipografía de la marca) con `y 8→0, opacity` 0,2 s `power3.out`; a los 0,5 s las líneas de texto en stagger 0,05 s. Lo que se lee: "primero es su color, luego es su pieza". La imagen puede salir de una neblina (`filter: blur(12px) brightness(1.3) → none` 0,4 s).
- Cuándo: cualquier "la IA genera X" (reporte, reto, certificado). Evita que el resultado aparezca de golpe.

### Cursor que dibuja el contenedor y lo llena
- Qué es: el cursor CREA el elemento en pantalla (arrastra un marco con handles y badge de medidas, luego se teclea dentro) en vez de que el elemento aparezca solo; el cursor es un personaje con estados.
- Visto en: x-usewonder-launch (t = 1.0–2.4 s el título "Time to Wonder"; t = 3.6–6.0 s el prompt tecleado con clic en enviar; t = 12–15 s el cursor se vuelve mano con chip "Copied" y keycaps ⌘C/⌘V flotando).
- Receta:
  1. Cursor propio grande (≈3 % del ancho del cuadro; en 1080×1920 ≈ 56 px), relleno del acento con borde blanco 2 px y sombra suave; su `rotation` sigue la tangente de la trayectoria (`atan2(dy,dx)` del tramo, interpolada con `power2.out` 0,2 s) para que "mire" a dónde va. Trayectorias curvas (`MotionPathPlugin` o Bezier de 3 puntos), `power3.inOut`, 0,5–0,7 s por tramo, llegada que frena.
  2. Marquee: rectángulo `width/height 0→W/H` 0,5 s `power2.out` atado a la punta del cursor; handles de 6 px en las esquinas; badge "W × H" del acento bajo el borde que cuenta con el tamaño.
  3. Tecleo ~16 caracteres/s (`steps` por carácter, caret parpadeando a 2 Hz); el marco abraza el texto (`width` = ancho medido del texto + padding, se actualiza por carácter).
  4. Estados del cursor: flecha → mano al arrastrar (swap en 1 cuadro) + chip de estado ("Copiado", "Subido") que aparece a 12 px del cursor con `scale .8→1` `back.out(2)` 0,18 s; keycaps negras con el atajo 0,4 s antes de la acción.
  5. Clic: el botón baja `scale .94` 0,08 s y sube con anillo del acento 2 px que se expande 0→6 px y se desvanece en 0,3 s.
- Cuándo: demos de producto sin VO; el gesto visible reemplaza al narrador. No para piezas emocionales o de cine donde la mano humana real es mejor actor.
- **Refinado con x-monisburst-501574 (dic-2026):**
  - Visto en: x-monisburst-501574 (t = 3,0–5,2 s 'Do more then just answer': un marco de selección con handles de 4 px en las esquinas crece con cada palabra; la última palabra entra en serif cursiva azul; el cursor llega por debajo al terminar. t = 18,8–20,0 s 'Browse the web': caja azul clara con handles y un conector con punto que la mano arrastra hacia la derecha).
  - Refinamiento: el marco NO lo dibuja el cursor; se ajusta solo al ancho del texto (`width` = ancho medido + 24 px, tween 0,15 s `power2.out` por palabra) y el cursor entra al final como firma. La palabra remate cambia de familia (serif cursiva) una sola vez en la pieza.

### Lavado iridiscente como cambio de tema
- Qué es: la pieza seleccionada queda sola (un halo de color borra lo demás), un velo de color pulsa sobre ella mientras "piensa", y el resultado sale de una disolución en degradado. El color mismo cuenta el cambio de tema/marca.
- Visto en: x-usewonder-launch (t = 24.58–24.92 s halo pastel rosa/azul que crece desde la imagen y borra la página; t = 25.3–26.9 s velo rosa que entra desde un borde y pulsa mientras el cursor va a "Change Theme / Create Variants"; t = 27.0–27.4 s la imagen se disuelve en degradado rosa→lavanda→azul y de ahí aparece la nueva).
- Receta:
  1. Halo/iris: `radial-gradient` en anillo (transparente en el centro del tamaño de la pieza, color en el borde, `blur(40px)`) con `scale 1→6` 0,35 s `power2.in`; la página detrás `opacity 1→0` en el mismo tramo; la pieza `scale 1→1.15` `expo.out` 0,5 s.
  2. Velo: capa encima de la pieza con el color nuevo, `mix-blend-mode: color` (o `soft-light`), que entra con `clip-path: inset(0 0 0 100%) → inset(0)` 0,4 s `power2.out` y luego pulsa `opacity .55↔.8` con periodo 0,9 s (función seno de t, determinista).
  3. Resolución: la pieza vieja `opacity→0` con máscara diagonal 0,25 s mientras un degradado del par de colores llena el marco; la nueva entra desde `blur(10px) brightness(1.2)` a nítida en 0,3 s, con su borde de selección.
- Cuándo: "cambia el color/tema y todo se actualiza", "aplica la marca del cliente". Una vez por pieza. En hackü el velo es el color real de la marca del cliente, no el iridiscente genérico (evitar el "blob de IA" de §F).

### Rieles persistentes
- Qué es: líneas delgadas o caminos sobreviven a un cambio de texto y conectan dos estados; los puntos viajan por ellos.
- Visto en (sin ver): Replit Parallel Agents 13 (~42–45 s).
- Receta: SVG `path` con `stroke-dasharray` dibujado una vez (`strokeDashoffset` 0.6 s `power2.inOut`); puntos con `MotionPathPlugin` sincronizados al beat; el titular cambia encima (salida y −100 % 0.2 s, entrada 0.25 s) SIN tocar los rieles.
- Cuándo: procesos en pasos (onboarding, flujo de un agente). Mostrar fusión solo si el proceso real fusiona.

### Lienzo continuo con foco selectivo
- Qué es: la cámara recorre un único layout espacial; el ítem seleccionado queda nítido y los vecinos se desenfocan; el contenido nuevo aparece antes de que salga el viejo.
- Visto en (sin ver): Replit Canvas 12 (~21.7 s); Buds 09 (~46 s, resultados que suben dentro de un mismo workspace); Browserbase 06 (~12 s).
- Receta: todo el mundo en un `#world` grande; la cámara es un solo `tl.to('#world',{x,y,scale})` por tramo (`power3.inOut`, 0.8–1.2 s); `filter: blur(4px); opacity:.5` en vecinas vía clase activa con transición 0.3 s. Una sola transformación de cámara sobre UI anidada.
- Cuándo: pedido → agenda → confirmación en una sola superficie. Complementa "Foco por luma" (§H).

### Anillo de artefactos
- Qué es: muchos artefactos pequeños orbitan una frase central estable que va sumando palabras.
- Visto en (sin ver): Taste 10 (~16.3 s: un muro en perspectiva se vuelve un cinturón elíptico de capturas).
- Receta: N tarjetas en elipse con `x = cx + rx·cos(θ)`, `y = cy + ry·sin(θ)`, `scale` y `zIndex` según `sin(θ)` (las de atrás más chicas y bajo el texto); `θ` es función del tiempo (`θ0 + ω·t`, determinista). La frase central añade palabras con máscara en el beat.
- Cuándo: "todo lo que hace la plataforma" alrededor de una promesa. Mantén el centro de atención y la pista compartidos.
- **Visto en x-hyperframes-hypereffects (t = 19.0–21.5 s, ya visto):** arco inferior de ~12 tarjetas de video que rota despacio bajo el titular "100+ effects" sobre un campo de puntos verdes; el cursor elige una ("viral"), esa sube al centro y el campo de puntos se disuelve en la UI del editor en ~0,8 s (los puntos se apagan del centro hacia afuera).

### Pila / abanico de tarjetas
- Qué es: pantallas que llegan y se ocluyen; una tarjeta se vuelve colección o la colección se resuelve en una.
- Visto en (sin ver): Bevel 16 (~16 s, entran desenfocadas, se alinean y tapan la anterior); Tembo 26 (~40 s, copias en abanico diagonal mientras la cámara se aleja).
- Receta: cada tarjeta `y:+120, blur 10→0, rotation 4→0` 0.5 s `expo.out`, solapadas 0.12 s, `zIndex` creciente; al resolver, las de atrás `y:-12·i, scale 1-0.04·i, opacity` bajando. Movimiento que decrece a medida que se alinean. Pila poco profunda para que el texto siga grande.
- Cuándo: varios módulos/cursos → el elegido.
- **Refinado con x-okswayam-058871 (dic-2026):**
  - Visto en: x-okswayam-058871 (60,1–62,4 s). Una sola tarjeta de contacto pasa de "Cold" a "Reactivated" (60,1–61,0 s). A 61,2 s se duplica en profundidad con blur, y entre 61,5 y 62,4 s queda un abanico diagonal 3D de 8 tarjetas, cada una con un pastel distinto y una insignia "Qualifying…". El abanico deriva despacio hacia abajo a la izquierda y corta a texto.
  - Receta (refinamiento): la tarjeta original queda como `i=0`. Las copias salen de su posición con `x:+70·i, y:+42·i, z:-30·i`, en un contenedor con `rotateX 35deg, rotateZ -20deg`. Cada una entra `from {opacity:0, filter:'blur(10px)'}` en 0,35 s `expo.out`, con stagger 0,05 s. A cada copia le das un tinte de fondo de una paleta de 6 pasteles. Deriva del grupo `x -40, y +30`, lineal, mientras se sostiene. Sirve para "uno → todos tus leads": la tarjeta 0 tiene que ser exactamente la que se vio sola.

### Pliegue en perspectiva
- Qué es: un panel vertical se pliega a una franja luminosa y el siguiente sube desde ella.
- Visto en (sin ver): AgentArcade 21 (~12.2 s).
- Receta: contenedor con `perspective:1200px`; panel A `rotationX 0→88, transformOrigin:'50% 100%'` 0.35 s `power3.in` + franja `scaleY` 1→.02 con glow de marca; panel B `rotationX -88→0` desde la franja 0.45 s `expo.out`.
- Cuándo: estimación → tarjeta agendada. Más contraste que el original: frames casi negros en la transición esconden la historia en celular.

### Capas explotadas
- Visto también en: x-prayag-claude-video (t = 9,0–11,2 s: 6 capas con etiquetas mono en cascada, Three.js real).
- Qué es: el producto se separa en sus capas reales y vuelve a unirse; corte duro que funciona porque geometría, paleta y movimiento continúan.
- Visto en (sin ver): Work Louder 22 (~12.9–13.9 s).
- Receta (sin 3D): la UI real en 3–4 capas (fondo, tarjetas, texto, badges) como `div` con `transform-style: preserve-3d`; `rotateX 55, rotateZ -35` del grupo y `translateZ` 0→ 80·i por capa, 0.8 s resorte heavy; rótulos con línea guía anclados a cada capa. Recombinar al revés.
- Cuándo: explicar "qué hay debajo" de un producto o una arquitectura. En hackü, sin HUD ni glow.
- **Visto en x-fokki-octopus-explode (Three.js, dic-2026):** versión 3D de verdad por estados con nombre (ver "Despiece por estados con nombre"): un sub-ensamble por vez, no todo junto, y vuelta al estado armado entre cada uno.

### Descomposición registrada
- Qué es: el objeto fuente sigue reconocible mientras sus regiones se levantan como planos y se vuelven categorías.
- Visto en (sin ver): Extend 28 (~64–67 s).
- Receta: documento/UI con regiones coloreadas por `mix-blend-mode:multiply` que aparecen con un escaneo (`clip-path` que baja); cada región se clona y sube en `translateZ`/`y` con stagger, luego viaja a su tarjeta de categoría (FLIP).
- Cuándo: "un documento se convierte en microaprendizaje" (SOP → cápsulas). ⭐ hackü.

### Muro → un actor
- Qué es: una sobrecarga de información colapsa en un único sujeto claro; después, un escaneo que produce resultados visibles.
- Visto en (sin ver): Contra Indy 23 (~7 s: muro de posts que sube, corte al primer plano, pull-back a grilla limpia).
- Receta: grilla densa que hace scroll vertical rápido (`y` −2000 px 0.8 s `power2.in`, blur vertical 8 px); corte duro a un solo elemento a 70 % del cuadro; pull-back `scale 1.6→1` a una grilla ordenada 0.7 s `expo.out`.
- Cuándo: gancho de problema ("demasiada capacitación que nadie termina") → la solución.

### Carrusel con énfasis
- Qué es: una rueda inclinada de rótulos avanza; el activo brilla y los vecinos se alejan.
- Visto en (sin ver): MadeThis 20 (~20 s).
- Receta: ítems en una rueda (`rotateX` del contenedor −20, cada ítem a `rotateX(i·step) translateZ(R)`); avanza `rotation` un paso por beat con resorte snappy; activo opacidad 1, vecinos .35 y blur 2 px.
- Cuándo: pasos de un servicio (Aprende / Practica / Certifica) con un solo ítem legible a la vez.
- **Refinado con x-monisburst-466789 (dic-2026):**
  - Visto en: x-monisburst-466789 (23.50–27.13 s), versión PLANA (sin rotateX). Es una lista vertical centrada de 10 categorías con una flecha fija a la izquierda del ítem activo. Activo: marino, ~1.15× de tamaño. Vecinos: gris claro y más chicos, desvanecidos hacia arriba y abajo. Cada paso sube la lista un renglón con el movimiento principal en ~6 frames a 60 fps (0.1 s) y un asentamiento de ~0.15 s sin overshoot visible. En cada paso, un chip circular lavanda con ícono (moneda, megáfono, comillas, cámara) aparece junto al ítem activo y alterna de lado (izquierda/derecha). Los pasos van irregulares: 23.50, 24.10, 24.63, 25.40, 25.85 s.
  - Receta (variante plana): `#list` con `y = −i·lineH` y un tween por paso de 0.25 s con `power4.out` (o el resorte snappy de assets/motion.js); `color` y `scale` del ítem que entra o sale en el mismo tween; máscara vertical `linear-gradient(transparent, #000 30%, #000 70%, transparent)` sobre el contenedor. Chip: `scale 0→1` en 0.2 s `back.out(1.6)` en el lado `i%2`, y el chip anterior sale `scale→0` en 0.12 s. Pon los pasos en el beat (mejor que la referencia).
  - Cuándo: "sirve para todo esto" (tipos de proyecto, industrias). Con 6–10 ítems de una o dos palabras, ~0.6 s por ítem.
- **Visto en x-hyperframes-hypereffects (t = 15.5–17.5 s):** carrusel horizontal plano de tarjetas de efectos que acelera hacia la izquierda hasta que el blur de movimiento borra las caras (~0,8 s), y de ahí corta al titular. Es carrusel + paneo con blur como salida.

### Pedido → selector → confirmación
- Qué es: una burbuja de pedido queda como ancla mientras el fondo se atenúa y sube una hoja; se elige, y el estado confirma.
- Visto en: **x-poke-campaign** (visto 2026-12-14): pedido 3,6–5,8 s ("sarah wants to grab dinner tmrw" sola en blanco) → hoja "Pick a Time" 5,8–6,15 s (llega EN el downbeat 6,12) → chip 7:30 PM azul ~7,6 s (sobre beat) → la conversación sigue ("locked friday"). Se repite 3 veces en 40 s con selectores distintos (horas, lista de cocinas, restaurantes con radio).
- Receta (medida en Poke): la burbuja-pedido sigue visible arriba, sin moverse, y queda BAJO el velo (no encima): el velo es gris claro, no negro (`background` blanco → `#b8b8b8` aprox. / `brightness .72`, 0.25 s `power2.out`). La hoja sube `y:100%→0` en 0.35 s con resorte default sin overshoot visible, con asa (grabber) y esquinas 24 px; dentro, el contenido hace un scroll lento (≈60 px/s) mientras se lee. Selección: el chip pasa de contorno azul a relleno azul + texto blanco en 1–2 frames (sin animar color), sobre un beat. Salida: la hoja baja en 0.3 s `power2.in` y el chat aparece con el resultado ya escrito. Sin cursor: el toque se infiere del cambio de estado. Ponle a cada fase un beat: pedido (compás 1), hoja (downbeat 2), elección (beat 3 de ese compás), recibo (downbeat 3).
- Cuándo: la secuencia más usable para servicios y flujos de WhatsApp de hackü, y para "el cliente elige su marca/tipografía" en Studio. ⭐ hackü. Repetida 2–3 veces con selectores DISTINTOS es columna vertebral; con el mismo selector, se vuelve calco.
- **Refinado con x-pablojmy-962350 (dic-2026):**
  - Visto en: **x-pablojmy-962350** (130–135.5 s): "> /m" → "> /model" en ~0.25 s → menú de 4 modelos; el cursor "❯" salta Haiku → Opus en 2 pasos de ~0.25 s y se sostiene 0.5 s → el menú colapsa en una cabecera "model **Opus 5.6**" → se teclea "open the safe upstairs" (22 car en ~2.5 s ≈ 9 car/s, cursor de bloque) → inserto de un dedo que pulsa Enter físico → corte a la consecuencia.
  - Receta (variante terminal): monoespaciada verde menta sobre verde pizarra (#1f3a30 aprox.), con el monitor inclinado 5–8° y su marco a la vista. En una esquina queda un elemento del mundo desenfocado (`filter: blur(12px)`, ~20 % del cuadro) para anclar la escala. Todo va por pasos: tecleo `floor((t−t0)*9)`, cursor del menú con `steps(1)` cada 6 f y colapso del menú en 1 frame. Sin easing ni velo. El Enter es un plano aparte (botón físico o tecla grande) y el estado cambia en el mundo antes de 3 s.

### La elección colapsa en un recibo
- Qué es: tras el toque, el selector entero (lista, hoja) desaparece y en su lugar queda UNA burbuja compacta con lo elegido ("✓ Dinner Choice · Indian · Selected option"); la historia sigue debajo. El estado final es legible y deja rastro.
- Visto en: x-poke-campaign (11,5–12,02 s: "Indian" baja a ~40 % de opacidad 0,3–0,4 s = toque; en el downbeat 12,02 la lista se reemplaza por el recibo en 1 frame; 20,4–21,6 s: radio azul en "Zareen's" → tarjeta "Zareen's · I'll take it from here").
- Receta: fase toque: ítem `opacity 1→.4` 0.08 s y se queda ahí 0.3 s (feedback de press de iOS; no uses ripple). Fase recibo, en el downbeat: corte duro del selector al recibo (o FLIP del ítem elegido a la posición del recibo en 0.3 s `expo.out` si quieres continuidad); el recibo lleva un check en círculo (dibujo `strokeDashoffset` 0.25 s) y un subtítulo gris "opción elegida". 0.5–1 beat después entra la siguiente burbuja del sistema desde abajo (`y:16→0, opacity` 0.25 s `power2.out`).
- Cuándo: toda elección de UI que deba "quedar" (marca elegida, tipografía, plan). Evita que el selector se vaya sin dejar prueba de qué se eligió.

### Guion = la conversación (sin titulares)
- Qué es: no hay VO ni texto superpuesto; el copy del anuncio es el texto real de la UI (mensajes cortos, en minúsculas, voz del usuario). Cada mensaje provoca una pantalla y cada pantalla una respuesta.
- Visto en: x-poke-campaign (0 titulares en 40 s; "sarah wants to grab dinner tmrw" → "locked friday" → "what r u in the mood for?" → "found a few solid spots near you" → "sure, i'll remind you on time").
- Receta: escribe el guion como chat de 6–10 turnos de ≤ 6 palabras; un turno por compás (~2 s a 120 BPM). Muestra la UI a 2–3× su tamaño en teléfono, recortada sin marco; el teléfono entero solo 1–2 veces (apertura y un pull-back de contexto a mitad). Burbujas nuevas: `y:20→0, opacity 0→1` 0.25 s `power2.out`; scroll del hilo continuo ~40–60 px/s para que nunca haya cuadro quieto.
- Cuándo: producto conversacional o con flujo de pasos claro. Con mudo funciona igual. No sirve si el flujo real no tiene texto que lo cuente (ahí: frase-subtítulo por acción, x-davidsutton-claude-duet).

### Toma de campo de color (una vez)
- Qué es: una nube suave de color llena el cuadro para el traspaso a la marca.
- Visto en (sin ver): Conduit 27 (~28.3 s).
- Receta: 3 `radial-gradient` de la paleta en capas con `blur(80px)` que escalan 0.6→2.5 en 0.8 s `power2.inOut` mientras el logo se asienta.
- Cuándo: solo en el cierre. Como vocabulario principal es el "blob de IA" de la §F.

### Wipe de teselas (una vez)
- Qué es: una grilla de teselas cubre el cuadro y descubre un entorno nuevo, como corte de capítulo.
- Visto en (sin ver): Pilot Protocol 15 (~52.5 s).
- Receta: grilla 8×14 de `div`; `scale 0→1` con stagger `{grid:[8,14], from:'random', amount:.35}` (con semilla fija: usa un orden precalculado, no `random` libre), escena B debajo; salida con el mismo stagger invertido.
- Cuándo: una sola vez por pieza. Fragmenta, no sirve como transición principal.

## J · Producción propia: video GTM "qué es hackü" (2026-10-05)

### Relevo pixel a pixel hacia el ícono destino
- Qué es: el objeto del plano A (el ícono PDF de un correo) viaja y aterriza exactamente sobre su gemelo dentro de la UI del plano B (el ícono del archivo en el chat); en el frame del aterrizaje se apaga el volador y se enciende el real.
- Visto en: hacku-gtm-video r3–r7 (2,25–3,0 s).
- Receta: medir origen y destino con offsetLeft/Top acumulado (no getBoundingClientRect si hay escala de vista); el volador en una capa fuera de la cámara con `transform-origin:0 0`; despegue 0,22 s `power2.out` (scale 1.5, rot −8) + viaje 0,53 s `power3.inOut` hasta `x,y` del destino con `scale` = escala del contenedor destino; el contenedor B sube y se asienta ANTES del aterrizaje; el resto de B (texto, otros mensajes) ya opaco cuando el teléfono entra.
- Cuándo: reemplaza al zoom-through con desenfoque cuando el objeto tiene un gemelo en la escena siguiente (el crítico penalizó el blur de 2 frames como "frame vacío").

### Riel grande que se pliega en el riel de la UI
- Qué es: los N ítems de un selector se presentan en grande (2×2 en 9:16, una fila en 4:5), uno por medio beat, y en el downbeat colapsan hacia el riel pequeño real de la UI.
- Visto en: hacku-gtm-video r3 (3,5–5,0 s).
- Receta: entradas cortas de 0,2 s `back.out(1.6)` que TERMINEN antes del pliegue (si la entrada es un resorte largo le gana al tween de salida y el ítem queda pegado); pliegue 0,2 s `power3.in` con `y:+180, scale:.5`, stagger 0,02; el riel real hace `punch` 1.04 en el downbeat.

### Campo de color que se contrae en el CTA
- Qué es: el fondo sólido del clímax (morado de marca) se contrae con `clip-path: inset(... round r)` hasta ser el botón; el texto del botón ya está puesto antes de que el campo empiece a contraerse.
- Visto en: hacku-gtm-video (26,3–27,0 s). Validado por el crítico como "forma que nunca corta".
- Receta: `inset(0 0 0 0 round 0)` → `inset(top right bottom left round R)` con resorte default; label centrado en el rect final con opacidad 1 desde T−0,2; punch del botón en un downbeat posterior con `transform-origin` en el centro del botón.

### Empuje que revela (escena siguiente ya en su sitio)
- Qué es: la capa que sale (el teléfono) se va por un borde y descubre la escena siguiente, que ya está detrás, quieta y opaca. No hay fundido ni frames lavados.
- Visto en: producción propia — ecommerce-agent-video (t = 10,74 s, teléfono → catálogo).
- Receta HyperFrames/GSAP: la escena entrante en un z-index menor recibe opacidad 0→1 en 0,1 s y `y` 90→0 en 0,3 s `power3.out` (termina antes del primer frame de la escena, por determinismo). La saliente hace `y` +1600 en 0,32 s `power3.in` al mismo tiempo. El titular sale 0,02 s antes.
- Cuándo: relevos entre un objeto físico (teléfono, tarjeta) y un panel. Cuándo no: si las dos capas tienen el mismo fondo y tamaño, porque se lee como un corte.

### Callout en la palabra, en columna junto al teléfono
- Qué es: pills de marca ("Foto", "Precio", "Link directo") que entran justo en la palabra de la voz, a la altura del elemento real de la grabación. El teléfono se corre a un lado para dejarles columna.
- Visto en: producción propia — ecommerce-agent-video (t = 15,24 / 16,0 / 16,86 s).
- Receta: medir la `y` del elemento en el clip (frame + grilla) → display = top del teléfono + 11 + y_raw × escala. Entrada snappy desde x+40. En un corte de clip, reacomodar con `y` en 0,3 s `power3.out` (nunca con top/left: lint).
- Cuándo: demos reales con UI pequeña. Cuándo no: si la grabación hace scroll en ese momento; elige tramos donde la tarjeta esté quieta.

## K · Producción propia: hackü Day (2026-10-08)

### Tarjeta de prueba con texto real (legible en celular)
- Qué es: cuando la UI grabada se lee a ~8 px en celular, una tarjeta de marca sube sobre la grabación con el texto EXACTO de la pregunta y la respuesta (38–44 px) y su fuente (ícono Drive / dominio), la grabación queda de fondo al 20 %.
- Visto en: hacku-day V1 (14,6–24 s) y V2 (17–25 s).
- Receta: card blanca radio 40, sombra suave, burbuja pregunta #572D88 a la derecha, respuesta en lavanda, línea de fuente; entra con y 900→0 resorte default; sale con opacity+scale .96 (no y, para no tapar el titular).
- Cuándo: pruebas de producto con UI densa. Cuándo no: si la UI real ya se lee a 360 px.

### De noche a la venta (cambio de luz como arco)
- Qué es: el acto del problema vive en el morado plano de marca (#572D88) con reloj gigante que corre; en el giro un iris desde el objeto (teléfono) abre lavanda y todo lo demás pasa en luz.
- Visto en: hacku-day V4 Ecommerce (0–8 s).
- Receta: #iris dentro de #ui (stacking context) con clip-path circle 0→2300 px en 0,7 s power3.inOut; capas de noche ocultas al 70 % del iris; reloj con minutos como función del tiempo (onUpdate escribe textContent).
- **Visto también en x-mengto-home-office-3d (8.3 s):** en un set 3D el corte de día (sol rayado por persiana) a noche (ventana azul + lámpara cálida + pantallas) marca "antes" → "ahora" sin un rótulo; el texto de la VO ("This year,") entra en el mismo frame.

### Macro de la respuesta que acierta
- Qué es: en lugar del teléfono entero, la tarjeta real de la respuesta a cuadro y un anillo de marca sobre el dato que prueba la frase ("NEGRO L").
- Visto en: hacku-day V4 (19,6–23 s).
- Receta: still/clip recortado a 1080 px, card 960 px, entrada scale 1,25→1 expo.out desde la esquina del dato; anillo 7 px lila con pop snappy en la palabra de la voz.

## L · Producción propia: hackü Day V3 Studio "Papel cinético" (2026-10-09)

### Hoja tríptico que se pliega, gira y su reverso es otra pieza
- Qué es: una hoja de 3 paneles con bisagras propias (izq. sobre el centro, der. encima), el bloque gira 180° y se despliega del otro lado mostrando otra pieza (p. ej. el curso con avatar).
- Visto en: producción propia (v3-studio, 9,4–10,3 s).
- Receta: `#fold` con preserve-3d dentro de un padre con `perspective` (el padre SIN preserve-3d, o la sombra corta la hoja); cada panel = cara frontal + cara trasera (`rotateY(180deg)`, `backface-visibility:hidden`) con el arte completo desplazado (front left 0/-300/-600; back -600/-300/0). L `rotationY 180` origin 100% 50% y z:1; R `rotationY -180` origin 0% 50% y z:2 (0,36 s power2.inOut, R 0,08 s después); giro del bloque 0,2 s; desplegar los paneles a 0 empezando a mitad del giro (canto) en 0,24 s power3.out → la tira estrecha dura ~0,25 s. Relevo invisible a una copia plana con el video real. Ocultar el título del reverso hasta que el panel pasa el 60 %.
- Cuándo: "esto se convirtió en aquello". No dejar meseta en la tira estrecha: un crítico la castiga.

### Fila que se levanta del papel (UI de escritorio legible en 9:16)
- Qué es: la pantalla real completa (contexto) gira o cae y luego la fila clave, recortada aparte a ≤ 600 px de fuente, se levanta hacia la cámara desde su sitio (FLIP y 0,62 → 1, sombra que crece) mientras el contexto se oscurece al 80 %.
- Visto en: producción propia (selector "Solo stock" 15,0 s; toggle SCORM 28,9 s).
- Receta: dos hojas: contexto 900 px de ancho y tira 900 px; tira `fromTo {y: filaContexto−tiraTop, scale .62}` → `{y 0, scale 1}` 0,5 s expo.out; contexto `filter: brightness(.8)` y deriva y −26 px; centrar el grupo (contexto + tira + rótulo) en vertical; aro trazado a mano sobre la palabra clave.
- Cuándo: UI de escritorio cuyo texto no puede crecer más en vertical.
- **Versión 16:9 sin recorte (hacku-whatsapp-util, 6,6–12,5 s):** la fila #721 sube ~3 % de escala con aro morado de 2 px, radio 8 px y sombra amplia; las demás filas bajan a ~40 % de opacidad. Basta cuando la cámara ya está acercada (texto de la fila ≥ 20 px).

### Origami cuyo reverso es la siguiente pantalla
- Qué es: la mitad derecha de una hoja se dobla sobre la izquierda; su cara trasera (transparente) ya lleva la pantalla siguiente, y un volteo corto del bloque la entrega grande y recortada.
- Visto en: producción propia (infografía → tarjeta "Publicado", 22,25–22,9 s).
- Receta: dos medias hojas con front = mitad de la imagen y back = siguiente pieza con `object-fit` y sombra; doblado 0,3 s; bloque `rotationY 90` 0,14 s y la siguiente hoja entra de −72° (nunca un frame de canto entero); `clip-path` ya puesto al entrar.

### Lecciones de esta producción
- La regla CSS más específica gana: `.ih .face img{width:1000px}` estiró la imagen del reverso; usar un selector más fuerte.
- `tl.add(child, -OFF)` no sirve para probar un tramo: usar `tl.tweenFromTo(OFF, OFF+DUR)`.
- Video dentro de un div con `left/top` explícitos; los márgenes en % los descuadra el render.
- Dos tweens sobre la misma propiedad (y/scale) rompen el determinismo en orden inverso: `fromTo` explícitos encadenados.
- Para el "El" del cierre, buscar la ÚLTIMA aparición en words.json (si no, el cierre sale en "el tema").
- Sobre la mesa morada, el cierre de marca es el "hub" blanco que cae (brand kit), no un corte a blanco.

## M · Producción propia: hackü Day video general "Pulso ü" (2026-10-09)

### Ráfaga de verbos con portal
- Qué es: cold open de 4 verbos en ~2,4 s; cada verbo se estampa a sangre en su campo de color y su prueba real se abre en un portal circular que nace de un punto (la ü).
- Visto en: producción propia (v5-general, 2,54–4,9 s).
- Receta: por verbo: `field` set de color + `stamp` (scale 1,32→1 resorte snappy) + portal `clip-path circle(9%)→circle(50%)` 0,26 s expo.out + `scale 0.92→1.04` sine hasta el siguiente verbo; cada portal con su `<video>` real (data-media-start al momento que prueba algo).
- Cuándo: piezas paraguas que resumen varios productos; el gancho se entiende en mudo.

### La palabra del dolor se tacha y de ahí nace la prueba
- Qué es: el dolor se imprime en tipografía ("la política vieja", "Media mañana", "Grabar/Editar", "Venta perdida") y un trazo rosa a mano lo tacha en la palabra de la voz; justo después entra la pantalla real que lo resuelve.
- Receta: SVG `path` con `stroke-dasharray` y `vector-effect:non-scaling-stroke`, 0,18 s power2.out, 0,1–0,4 s después de la palabra; SFX tic.

### Huecos de solo música ≤ 0,35 s y loudness sin pozos
- Lección: en pieza narrada, los interludios "solo puntos" entre bloques se leen como pausa muerta; el objeto del bloque anterior se queda hasta el barrido (C0 = verbo − 0,45 s). Los tramos de solo música bajan 2–3 LU: corregir con ganancia suave (trapecios de 0,4 s) solo en esas ventanas, midiendo `ebur128` S cada 0,5 s.
- Póster de los paneles que nacen con su clip: usar el ÚLTIMO frame (si no, al terminar el clip vuelve al "…" de cargando).

### Drawer real recortado y ampliado + lista de pasos
- Qué es: cuando la UI abre un panel lateral (modal con fondo gris), no se encuadra la pantalla: se recorta solo el panel de la captura y se muestra ampliado (×1,4–1,5) como tarjeta a la derecha; a la izquierda, 3 pasos numerados que se iluminan con la voz y un foco que salta dentro del panel.
- Visto en: producción propia (dashboard-learning-video, 22–31 s y 71–75 s).
- Receta: `<img>` de la captura dentro de un div `overflow:hidden` con `transform: translate(-x·s, -y·s)` y ancho 1920·s; cajas medidas con `boundingBox()` en el mismo estado de la captura y convertidas con `(b − origen)·s`; resultado escrito encima (p. ej. "8" en Entregadas/Total) para cerrar causa → efecto.
- Cuándo usarla: tutoriales con capturas reales donde el panel ocupa < 35 % del ancho. Cuándo no: si el panel ya llena la pantalla.

### Zoom de lectura para capturas reales
- Qué es: en explicativos con screenshots, ningún texto de captura por debajo de ~20 px en el render: regiones de ≤ 960×540 px de la captura (×2 en 1080p), planos completos ≤ 1,5 s, cortes duros entre capturas (nunca fundidos con cámara en movimiento) y acercamiento continuo 0–6 % (`1 + a·(1 − cos 2πt/8)`) contra quietas.
- Visto en: producción propia (dashboard-learning-video, 4 rondas de crítico: legibilidad 3 → 7).
- Cuándo usarla: siempre que la UI real deba leerse; medir cajas con Playwright en vez de estimar.

### Lecciones de producción: PESV un cliente (nov-2026, chat de WhatsApp recreado, 84 s, 4 rondas)
- Visto en: producción propia (cliente-video/film).
- **Medir después de que carguen las fuentes:** el script inline corre con `document.fonts.check() = false`, así que los altos de las burbujas y el scroll del chat salen con la fuente de respaldo. Toda posición medida va como función de GSAP (`y: () => …`), que se evalúa al iniciar el tween; la geometría sale de `offsetLeft/Top` (sin transforms) y se memoriza. Paridad t = 25,2 s: SSIM de 0,966 → 0,993.
- **Nunca medir después de un `fromTo` con immediateRender:** el `from` ya movió el elemento (el documento estaba 260 px corrido).
- **Time-warp para meter la voz sin re-animar:** el film se escribe sobre una escala fija; `W(t)` lineal por tramos, con nodos en el inicio de cada línea y en palabras ancla (alineación por carácter de ElevenLabs `with-timestamps`). Hay que descartar anclas que compriman un tramo a menos de ×0,7.
- **Determinismo y rasterizado de Chrome:** si una capa sale de cuadro (y = +1200) y vuelve, el texto se rasteriza distinto según el camino de seek (PSNR 36 dB en una sola línea). Ponerle `will-change: transform` a esa capa desde el inicio lo resuelve. Para diagnosticar, una sonda en Chrome headless que compare el `style` de cada nodo por los dos caminos: si el DOM es igual, es rasterizado.
- **Respuesta verde tras cada botón tocado** (como en WhatsApp real), **miniatura real del documento dentro de la burbuja de foto** y **documento renovado reemplazado dentro del mismo campo**: el crítico los pide siempre.

## N · Referencias "NO AI slop" elegidas por el usuario (2026-11-12)
Patrón común de las 5 (Sutton, Granola, Breken, Prayag, robin): UI real con datos específicos como evidencia · un solo acento de color con significado · cámara quieta o una sola deriva · cada cambio lo causa un gesto visible · nada de orbes, glow, degradados, personas de stock ni avatares hiperrealistas · si hay voz, es la del producto o guía el montaje (cortes en finales de frase) · silencio usado como puntuación · cierre tipográfico casi en silencio.

### Frase-subtítulo por acción (plano único con dispositivo anclado)
- Qué es: dispositivo fijo con UI real; debajo, una frase de 2–4 palabras (sentence case, punto final) cambia con cada acción. Los cambios de estado reemplazan los cortes.
- Visto en: x-davidsutton-claude-duet (t = 0–26 s; cambios en 2, 4, 7.5, 9.5, 11.5, 21 s); hacku-preguntale-demo-final (15–46 s, variante 16:9: ventana de navegador flotante sobre fondo lila y frase bicolor debajo, la segunda mitad en morado = el beneficio; cambio de estado por disolución con blur de 0,3 s sin tocar el fondo. Ojo: con la ventana completa la UI no se lee, combina con "Zoom de lectura")
- Receta: teléfono ~60 % del alto en y≈42 %; frase en y≈78 % (~64 px a 1080). Saliente 1→0 en 0,15 s; entrante 0→1 con color gris→tinta 0,3 s `power2.out`, sin desplazamiento. Cada cambio en el beat más cercano al toque que lo provoca.
- Cuándo: demos verticales de 15–40 s con 3–6 acciones. Cuándo no: piezas sin UI.

### Long-press visible que despliega desde el dedo
- Qué es: un arco de progreso rodea el botón (causa) y la lista nace escalonada desde ese punto (efecto) con el fondo desenfocado.
- Visto en: x-davidsutton-claude-duet (t = 3.9–5.2 s)
- Receta: arco SVG `strokeDashoffset` 100 %→0 en 0,5 s; ítems scale .6→1 + opacity, origen en el botón, stagger .04, resorte snappy; fondo blur 0→8 px.
- Cuándo no: si el producto real no tiene ese gesto.

### Borrado del dispositivo + end card tipográfico con caída de música
- Qué es: el teléfono se borra con máscara suave de abajo arriba, 0,2 s de lienzo vacío, frase enorme en 2 líneas + logo pequeño; la música se corta en ese frame.
- Visto en: x-davidsutton-claude-duet (t = 26.2–29.9 s)
- Receta: `mask-position` con borde de 120 px en 0,4 s `power2.in`; frase ~200 px, fade 0,35 s; logo +0,3 s; end card ≥ 2,5 s casi en silencio.
- **Refinado con x-s0fiajara-999695 (dic-2026):**
  - **Visto en:** x-s0fiajara-999695 (28.64–30.7 s): el plano final gana desenfoque progresivo (~6 frames) mientras un velo blanco de borde suave barre desde la derecha hacia la izquierda en ~9 frames. Sobre el blanco, la mascota (ya recortada y con sombra de contacto) entra caminando desde la izquierda; "Meet Muse." + subtítulo + logo pasan de gris a negro en ~4 frames (0.16 s) a la derecha, y al final la mascota saluda.
  - **Receta (variante blanco + mascota):** sobre el último plano, `filter: blur(0→14px)` en 0.3 s `power2.in`, al mismo tiempo que un `div` blanco con `mask-image: linear-gradient(90deg, transparent, #fff 25%)` hace `x 100%→0` en 0.36 s `power2.inOut`. A los 0.4 s, la mascota recortada hace `x -30%→0` en 0.6 s `power2.out`. El título entra a +0.1 s con `opacity 0→1` y `color #999→#111` en 0.16 s, sin movimiento; el subtítulo y el logo van en el mismo frame. Un gesto final del personaje (saludo) a 1 s del fin.

### Dictado con cola de color
- Qué es: el texto entra como transcripción en vivo, en ráfagas de 1–3 palabras; los últimos caracteres llegan en pastel y se asientan a tinta en ~0,2 s. Sale borrándose hacia atrás.
- Visto en: x-granola-voice-typing (t = 6.0–7.6 s, ~40 car/s)
- Receta: spans por carácter agrupados en ráfagas con semilla (80–140 ms entre ráfagas); cada carácter aparece en 1 frame con color pastel y vira a tinta en 0,2 s `power1.out` (+0,12 s). Todo función de t.
- Cuándo: productos de voz/IA que transcriben o responden. Cuándo no: titulares de impacto o textos de > 2 líneas en vertical.
- **Refinado con x-monisburst-473310 (dic-2026):**
  - Visto en: x-monisburst-473310 (6.83–7.40 s burbuja de chat "Hi! Can I join the Sunday morning run?" palabra a palabra, ~5 frames por palabra, con cola menta; respuestas a 8.0 s y 9.3 s)
  - Receta (variante chat por palabra): en vez de ráfagas por carácter, una palabra cada 5 frames; detrás de la última palabra vive un degradado `linear-gradient(90deg, mint 0%, transparent 100%)` de ~2 palabras de ancho que avanza con ella (`x` = borde derecho del texto) y se desvanece en 0.2 s cuando la frase termina. La etiqueta del emisor ("You") aparece en el frame 2 de la frase. Cada mensaje nuevo empuja la pila hacia arriba ~1 línea en 0.3 s `power2.out`; el último mensaje de la respuesta trae un acento propio (fondo menta más intenso + chevron circular que se dibuja con `stroke-dashoffset` en 0.3 s).
- **Refinado con x-monisburst-501574 (dic-2026):**
  - Visto en: x-monisburst-501574 (t = 5,2–8,4 s 'Meet Muse by Meta', 'Your personal AI agent'; 27–28 s 'planning your next trip'): a nivel de PALABRA, no de carácter; cada palabra nueva entra en azul claro (≈ #8AA4F0) y vira a tinta ~0,25 s después; entre palabras hay ~0,25–0,5 s.
  - Receta (variante titular): spans por palabra; entrada en 1 frame (`opacity 0→1`, sin desplazamiento) con `color: accentLight`; `color → ink` en 0,25 s `power1.out` empezando 0,1 s después. Salida de la frase completa: `filter blur(0→10px)` + `opacity 1→0` en 0,2 s. Sirve para titulares de 2–5 palabras sin VO; la última palabra puede quedar en azul (el remate).

### HUD de voz como ancla persistente
- Qué es: el indicador real de "escuchando" queda fijo mientras todo cambia alrededor; es el hilo de la pieza y cuenta el turno de palabra en mudo.
- Visto en: x-granola-voice-typing (t = 2.6–17.4 s)
- Receta: capa fija a ~85 % del alto; 7–9 barras con `scaleY` desde el RMS por frame del audio real (JSON precalculado); halo solo al entrar (2 s). Variante hackü: color A cuando habla el cliente IA, B cuando habla el vendedor.
- Cuándo no: si el producto no tiene ese indicador real (sería HUD falso 🚫).

### Estela de onda como historial
- Qué es: a un lado del HUD, una cinta gris de puntos (silencio) y barras (habla) se desplaza hacia afuera: "lo que ya se dijo".
- Visto en: x-granola-voice-typing (t = 4.4–10.4 s)
- Receta: SVG de barras desde el RMS real, `x = -v·t` (v ≈ 60 px/s), máscara degradada en el borde, barras al 40 %; la barra que nace copia la altura actual del HUD.
- **Refinado con x-tinrab-899307 (dic-2026):**
  - **Visto en:** x-tinrab-899307 (t = 0–49 s: banda a lo ancho abajo en todos los planos; cabezal vertical fijo al centro, lo pasado a la izquierda al 100 %, lo futuro a la derecha al 40 %; cambia de color con cada sección en el corte y es lo único que da continuidad entre cortes secos)
  - **Refinamiento de receta:** variante "hilo de montaje": la banda nunca sale de cuadro; en cada corte de sección solo cambia `--accent` con `tl.set` (sin interpolar) y el título nuevo entra por máscara en el mismo frame. Barras desde el RMS real precalculado en JSON, `x = -v·(t - t0)` con v ≈ 240 px/s en 1080p; cabezal = línea de 1 px blanco al 60 %. Alterna modo barras (música) y modo osciloscopio (`path` de la forma de onda) según lo que se explica.

### Textura única para todo (filtro LED/halftone global)
- Qué es: foto, render, texto y logo pasan por la misma retícula de puntos; lo que podría verse generado queda reducido a textura.
- Visto en: x-breken-launch (t = 9–19, 31–36, 47–52 s)
- Receta: `grayscale(1) contrast(1.35)` + máscara de puntos (`radial-gradient` 42/48 %, `mask-size` 12–14 px en 9:16) + copia `blur(14px)` en `screen` a .5 como bloom; el color solo en una capa de acento. Estático = determinista.
- Cuándo: unificar insumos heterogéneos (capturas + stock/generado). Cuándo no: sobre UI que debe leerse nítida.

### Palabra reemplazada por imagen inline
- Qué es: en medio de una frase, una palabra se sustituye por una foto/video del tamaño de esa palabra que muestra lo que nombra.
- Visto en: x-breken-launch (t = 30.3–30.8 s)
- Receta: span → div `overflow:hidden; radius 6px`; ancho ×2,2 en 0,3 s `power3.inOut` (los vecinos se empujan), alto 1→1,6 em; dentro, imagen `cover` con push 1.08→1; la palabra sale con blur. Una vez por pieza, en la palabra que nombra al humano o al problema.

### Escribir, borrar y reescribir el remate
- Qué es: la frase-tesis se teclea, se borra letra a letra hasta el cursor solo y se escribe el remate que lleva al logo.
- Visto en: x-breken-launch (t = 36.7–47.5 s)
- Receta: `chars = text.slice(0, floor((t-t0)*14))`; borrado ~22 car/s; cursor `steps(1)` cada .53 s; 1–1,5 s de cursor solo antes del remate. Cuándo no: con VO encima.

### Negro + silencio antes del giro
- Qué es: tras la tensión, imagen y sonido se apagan y queda una frase corta antes del golpe que abre la solución.
- Visto en: x-breken-launch (t = 20.5–25.7 s)
- Receta: rampa de música a ≤ −35 dB (no cero) en 1,5 s; frase por escritura; golpe en un SFX. En 9:16 de 30 s: 1–1,5 s. En piezas narradas rige "huecos ≤ 0,35 s".

### Loop metronómico "pido → se genera → lo veo en grande"
- Qué es: un módulo de duración fija repetido N veces con la misma gramática; el espectador anticipa la recompensa.
- Visto en: x-prayag-claude-video (módulo de 2,8 s × 6)
- Receta: `tl.add(mod(i), i*2.8)`; tipeo 0–0,6 s → generar 0,8–1,9 s → expansión 1,93 s → corte. El último módulo sube la apuesta. Máx. 6 repeticiones.

### Carga en dither que se resuelve
- Qué es: mientras "se genera", la vista previa es una matriz de puntos de media tinta que se resuelve en la imagen real; reemplaza spinner y skeleton.
- Visto en: x-prayag-claude-video (t ≈ 1.3, 9.3, 14.7 s)
- Receta: canvas que muestrea la luma en grilla de 6–8 px y dibuja círculos ∝ luma; `p` 0→1 en 0,5–0,7 s `power2.inOut` (fundido + celda 8→2 px, semilla fija).

### Resaltador progresivo sobre texto real
- Qué es: un marcador recorre palabra a palabra la frase clave de un documento verosímil.
- Visto en: x-prayag-claude-video (t = 4.7–5.5 s)
- Receta: spans con `background` lineal `0% 70%` → `100% 70%`, 0,06–0,08 s por palabra; una frase por plano.

### Karaoke de la VO por luma
- Qué es: el texto en pantalla es la frase hablada; la palabra activa en tinta fuerte y el resto en gris. El montaje corta en los finales de frase (±0,25 s).
- Visto en: x-robin-ai-agents-channels (t = 0–2, 18.3–20.5, 26.2–29 s)
- Receta: palabras desde la alineación de la TTS/whisper; en `start − 0,04 s` la palabra pasa a tinta en 0,12 s y vuelve a gris en el `start` siguiente. Fuente variable o solo luma para no mover el layout. Máx. ~7 palabras por línea en vertical.
- **Variante acumulativa con palabras de marca (hacku-whatsapp-util, 0–53 s):** la frase se arma palabra por palabra debajo de la UI; cada palabra nueva entra en lavanda claro y pasa a tinta en ~0,15 s; 1–2 palabras clave por frase quedan en el morado de marca y no vuelven a gris. Una frase por línea, se limpia en el final de frase. Es el estándar actual de demos hackü en 16:9.
- **Variante con orbe (x-higgsfield-meta-ads, 4.7–9.7 s y 17–21.7 s):** el diálogo del personaje en MAYÚSCULAS bold blancas, palabra a palabra (~0,25 s por palabra), abajo al centro, con el orbe de la IA a la izquierda que late con la voz: se entiende que el personaje le está hablando a la IA sin mostrar el chat.

### Aprobar en primer plano (humano en el loop)
- Qué es: primer plano de 1–1,5 s del resultado con su botón de acción; el gesto responde la objeción de confianza sin decirla.
- Visto en: x-robin-ai-agents-channels (t = 11.78–13.0 s)
- Receta: corte seco a ×2 del componente; cursor/dedo grande; clic con escala .96 (0,08 s) → 1 (0,2 s) y halo 0,35 s. Cuándo no: si el producto no tiene ese paso.

### Prompt que despliega su trabajo
- Qué es: un input real; al enviar, de detrás salen 3–4 tarjetas de entregables con datos concretos.
- Visto en: x-robin-ai-agents-channels (t = 5.8–11.8 s)
- Receta: tecleo `floor((t−t0)*18)`; tarjetas desde detrás del input con blur 8→0, 0,6 s `expo.out`, stagger .15. Cuándo no: tarjetas sin datos específicos.

## O · EL LISTÓN "cine": hacku-lanzamiento-cine-reels (CTO, Palmier, 2026-11-13)
Proceso completo: `cine-pipeline.md` de la skill y `_palmier/` (prompts, EDL, chat).

### Mundo generado + UI real encima
- Qué es: metraje fotorreal de IA (persona, lugar, hora) como fondo vivo y la UI legible del producto superpuesta en código.
- Visto en: hacku-lanzamiento-cine-reels (t = 30–54 s, clienta en el sofá + WhatsApp burbuja a burbuja)
- Receta: `<video>` del plano continuo (Kling 25 s) → capa de blur 45 px + oscurecido 30–40 % cuando la UI manda → burbujas HTML reales que entran desde abajo en ~10 frames (power3.out) con SFX pop, toque visible (círculo 0,33 s) + SFX tap. En el prompt de metraje: "phone screen faces away / out of focus, no readable screens".
- Cuándo: cualquier demo de producto con usuario final. Cuándo no: si la UI necesita pantalla completa por legibilidad → corta a UI a sangre y vuelve.
- **Comparar con x-higgsfield-meta-ads (competencia directa, dic-2026):** su IA habla con el personaje (frases de 2–6 palabras de la protagonista como subtítulo palabra a palabra con el orbe de la marca al lado), la UI va en hojas blancas aparte (ver "Alternar mundo ↔ hoja blanca del agente") y la consecuencia se muestra en terceros ("El anuncio vive en el mundo") y con una lluvia de avisos de pedido sobre el personaje dormido (60.5–65.6 s). Remate de humor nacido del éxito. Lo que nos sirve: diálogo personaje ↔ IA y prueba en terceros.

### Acabado único de película (grano + viñeta + glow)
- Qué es: el mismo tratamiento sobre todos los clips para que 3 modelos distintos parezcan una sola película.
- Visto en: hacku-lanzamiento-cine-reels (todo el metraje)
- Receta: grano 0,35 tamaño 1,6 (textura con offset = f(t), nunca random por frame) + viñeta 0,55 feather 0,6 midpoint 0,45 + glow 0,25 radio 30 umbral 0,7 cálido (copia desenfocada en `screen`).
- Cuándo: siempre que mezcles metraje generado. Cuándo no: sobre la UI (la ensucia).

### Apagado CRT como cambio de mundo
- Qué es: del mundo real al producto: blanco → línea horizontal → punto → negro → el punto se abre en grilla de puntos y logo.
- Visto en: hacku-lanzamiento-cine-reels (t = 11,87–12,9 s)
- Receta: frame blanco 2 f → scaleY a 0,005 en 4 f (power4.in) → scaleX a 0,01 en 3 f → punto 4 px que respira → stagger de puntos desde el centro → logo. SFX "old CRT switching off" + "high-tech power-on" en el punto.
- Cuándo: giro dolor → solución. Una vez por video.

### Ráfaga de recuerdo + silencio seco
- Qué es: los 4 planos del dolor repetidos a 0,33 s cada uno y la música se corta en total silencio.
- Visto en: hacku-lanzamiento-cine-reels (t = 7,67–9,0 s)
- Receta: cortes cada 10 frames sobre la música de tensión; música generada con "at exactly N seconds everything stops dead"; el siguiente plano (gag) entra en silencio.
- Cuándo: cierre del bloque de dolor.

### Pin que cae sobre la aérea (place check)
- Qué es: título de lugar sobre un drone y un 📍 que entra enorme y desenfocado (cerca de cámara), cae encogiéndose, enfoca y aterriza con rebote; la aérea hace push-in a 1,55× hacia ese punto.
- Visto en: hacku-lanzamiento-cine-reels (t = 23,6–27,6 s)
- Receta: pin scale 3→1 + blur 20→0 px en 18 f (power2.in), squash 1,15/0,85 → 1 en 6 f; aérea scale 1→1,55 en todo el plano (sine.inOut); SFX pop −6 dB al tocar.
- Cuándo: presentar un caso real con lugar.

### Logo con personaje + jingle + CTA tecleado
- Qué es: la bolita de la ü cae y rebota estilo Pixar con un jingle cantado ("jackiú"); debajo, barra de navegador donde se teclea el dominio.
- Visto en: hacku-lanzamiento-cine-reels (t = 61,8–68,3 s)
- Receta: bolita con física de rebote (3 botes decrecientes, squash en contacto) sincronizada con las sílabas del jingle; typewriter ≈ 15–19 car/s con grabación real de teclado seco (≤ 11 golpes/s audibles).
- Cuándo: cierre de todo spot hackü.

## P · Producción propia: un proyecto cine propio versión cine (2026-11-16, ENTREGAR 8/8 en ronda 4)

### Reloj que cambia en el gancho
- Qué es: el sobretítulo de lugar + la hora grande que pasa de 8:39 a 8:40 con un tic; le da vida a un plano de fachada casi quieto.
- Visto en: proyecto-cine cine (t = 1,2 s)
- Receta: un driver de una sola autoridad cambia `textContent` en t; el dígito entra con y −14 → 0 en 0,18 s (power2.out) + SFX tap; el plano detrás empuja 1 → 1,16 (sine.inOut) en 2,4 s.
- Cuándo: apertura con lugar + hora. Cuándo no: si hay acción humana en el plano.

### Puntaje que se reinicia al reintentar
- Qué es: la tarjeta muestra el intento 1 (62 · No aprobado), se toca «Reintentar» (se rellena y rebota), el veredicto desaparece, número y barras vuelven a 0 y suben a 81 mientras el personaje responde; «Aprobado» solo al llegar.
- Visto en: proyecto-cine cine (t = 18–26 s)
- Receta: conteos con un solo driver por número (`count()` + textos iniciales asignados al final); barras con `scaleX`; tap = relleno de color en 0,08 s + resorte snappy; el veredicto con `opacity` y resorte playful al llegar.
- Cuándo: cualquier métrica que mejora con práctica. Evita que el dato contradiga la cara del personaje.

### Bolita de la ü que cae con rebote (logo real recortado)
- Qué es: el punto rosa de la ü se recorta del PNG oficial (análisis de píxeles) y cae con squash & stretch y un rebote, sincronizado con el jingle.
- Visto en: proyecto-cine cine (t = 12,25 y 43,3 s), inspirado en el cierre del listón CTO
- Receta: logo = cuerpo (PNG con el punto borrado) + punto (recorte); `dotDrop()`: y −320 → 0 (0,3 s power2.in) → squash 1,3/0,7 → rebote −64 → 0 → squash 1,15/0,85 → resorte playful a 1.
- Cuándo: cierre de todo spot hackü.

---

## Q · Spot de marca oficial de Anthropic (x-anthropic-official, 2026-11-19) ⭐ ESENCIAL
Es la referencia de **contención**: dos estilos de texto, cero animación decorativa y la marca convertida en gramática. Úsala con el listón cine (§O) cuando la pieza sea un manifiesto o un cierre de marca.

### Logotipo que se escribe con glifos transitorios
- Qué es: el logotipo se arma letra por letra desde el isotipo; cada casilla nueva muestra 1–3 glifos ajenos (asterisco, ✕, ●) durante ~2 frames antes de fijar la letra real.
- Visto en: x-anthropic-official (0–4.0 s y bookend 66–72 s)
- Receta: wordmark en SVG o spans con ancho fijo por letra (sin reflujo: `font-variant-numeric`/ancho medido). Las letras se revelan en orden cada 0.17 s; la casilla k pasa por glifos `G[seed(k)]` en `t ∈ [tk, tk+0.08)` y fija la letra en `tk+0.08`. Todo es función de t con semilla (determinista); nada de `Math.random`. Sostén el logotipo completo ≥ 1.5 s. Mismo armado para abrir y cerrar.
- Cuándo usarla: en la apertura y el cierre de un spot de marca. No en un reel de producto de 15 s (consume 4 s). Para hackü: glifos transitorios de su propio sistema (punto, ü, chispa), nunca un asterisco que recuerde a Claude.

### Glifo de la marca como portal (la barra se vuelve ventana)
- Qué es: un trazo del logotipo (aquí la "\") se ensancha hasta ser un paralelogramo; dentro ya se ve el primer plano de metraje y la banda crece hacia la cámara hasta llenar el cuadro.
- Visto en: x-anthropic-official (4.0–5.7 s)
- Receta: `clip-path: polygon()` con los 4 vértices del glifo; anima el ancho del polígono ×6–10 en 0.5 s `power2.inOut` (las letras vecinas se empujan con `x`); luego `scale 1→12` en 0.22 s `expo.in` con blur 0→10 px y el vídeo dentro haciendo un push contrario 1.15→1. Corte limpio al 80 %. Pariente del zoom-through (§A), pero desde un glifo de marca.
- Cuándo usarla: una vez, de logo a historia. Para hackü: la ü (cuenco o puntos) como ventana.

### Pregunta palabra por plano (el texto lleva el corte)
- Qué es: una pregunta retórica partida en palabras, cada una en un plano distinto que la vuelve concreta; el texto pequeño y centrado cambia 1–2 frames antes que la imagen.
- Visto en: x-anthropic-official (5.7–34.7 s, ~38 planos)
- Receta: serif editorial blanca, 2.6 % de la altura (≥ 4.5 % en 9:16), sin entrada ni salida: corte duro. Palabras funcionales (can, we, the) de 0.28–0.5 s; la palabra-concepto, de 0.8–1.5 s. Cambia el texto en `cut − 2 frames`. A veces (≤ 3 veces por pieza) la palabra arma sus letras dispersas o con glitch en 4–6 frames. Las preguntas suben de escala (persona → especie → planeta).
- Cuándo usarla: manifiestos y aperturas emocionales sin voz. Necesita metraje bueno (cine IA o stock real); con UI no funciona. Diferencia con "Montaje tipográfico a medio beat" (§B): aquí la imagen manda y el texto no se anima.

### Una sola excepción de escala como puntuación
- Qué es: en 72 s de texto pequeño, una palabra salta a ×5 en el corte al plano más íntimo (primer plano de los ojos).
- Visto en: x-anthropic-official (8.96 s, "second?")
- Receta: misma fuente y posición, `font-size ×5` en corte duro (sin tween), y sostenla 0.8 s. Solo una vez por pieza; ponla en el primer 15 % para fijar la expectativa y luego no la repitas.
- Cuándo usarla: siempre que el sistema tipográfico sea contenido. Si todo es grande, no existe.
- **Refinado con x-monisburst-501574 (dic-2026):**
  - Visto en: x-monisburst-501574 (t = 15,7–16,6 s): la única palabra gigante de la pieza ('Work', ≈ 40 % del alto) se teclea con un caret alto con degradado vertical negro→azul; ~1 letra cada 0,15–0,2 s; aguanta ~0,3 s completa y luego corte seco a la misma frase pequeña (≈ 3 % del alto) que se vuelve a teclear y termina convertida en un campo de entrada del que brotan íconos de apps.
  - Receta: caret `width` = 0,06 em, `height` = 1,25 em, `background: linear-gradient(#1F5CE0, #000 60%)`, parpadeo apagado mientras teclea. `chars = floor((t−t0)/0.17)`. Tras el corte, tecleo pequeño ~12 car/s; al completar, el rectángulo del input crece alrededor del texto (`width/height` desde el texto + padding en 0,3 s `power3.out`) con botón de enviar y los íconos salen de detrás del botón con spring snappy y stagger 0,05 s.

### Pausa central en un plano quieto + zoom-through planetario
- Qué es: después de ~29 s de ráfaga, un plano casi quieto de 5 s (la Tierra pequeña en el negro), y la salida es una caída acelerada dentro de ella hasta las nubes.
- Visto en: x-anthropic-official (35.4–41.5 s); el destello de entrada sale de la espuma de la ballena.
- Receta: entra con un blanco motivado por la imagen anterior (agua, luz), en 0.3 s. Push lentísimo 1→1.04 en 5 s. Salida: `scale 1→30` en 0.6 s `expo.in` con blur radial creciente, corte a nubes → niebla de color plano → el siguiente acto aparece desde la niebla.
- Cuándo usarla: en el 45–55 % de la duración, como bisagra entre "el problema/la pregunta" y "la prueba". Choca con la regla hackü de "sin pausas muertas" solo si la pausa no tiene imagen: aquí es un plano con sentido. Úsala como máximo una vez y por ≤ 5 s.

### Rótulo monoespaciado entre glifos de marca
- Qué es: cada caso real lleva un rótulo diminuto en monoespaciada, centrado, entre barras de la marca: "\ Lake-Tahoe-lead-removal \"; la imagen es una metáfora macro o natural del caso, no una captura.
- Visto en: x-anthropic-official (41–60 s, ~20 casos)
- Receta: mono 1.3 % de la altura, `letter-spacing 0.02em`, palabras unidas con guiones. Las letras aparecen con un parpadeo de 3–4 frames. Planos de 0.6–1.3 s unidos con fundidos de 4–6 frames o iris redondeados (`clip-path: inset(... round 40%)`).
- Cuándo usarla: un muro de casos o clientes sin caer en el muro de logos. Para hackü: "· cliente-caso ·" con los puntos de la ü. Usa solo casos reales y autorizados.

### La palabra que se llena de logos de clientes
- Qué es: en la frase final, "we" abre hueco (las palabras vecinas se separan) y en ese hueco se suceden ~25 logos de clientes, uno cada ~2 frames; luego vuelve "we" y el hueco se cierra.
- Visto en: x-anthropic-official (60–64 s; hoja `sheets/we_logos.jpg`)
- Receta: la frase en spans; el ancho del hueco se anima al del logo más ancho en 0.25 s `power2.inOut`. Los logos en monocromo del color del texto, con altura de cap-height ×1.3, cambian cada 2 frames (2 s ≈ 25 logos); el último sostiene 3 frames antes de volver a "we". Determinista: índice = `floor((t − t0) * fps / 2)`.
- Cuándo usarla: prueba social en el cierre de un spot de marca. Pariente de "Palabra reemplazada por imagen inline" (§N), pero en ráfaga. Exige logos reales con permiso de uso.


## O · Demo de feature en modo claro (hackü "Pregúntale a hackü", nov-2026)

### Orbe inline que se vuelve portal
- Qué es: un objeto de marca (el orbe de hackü) vive dentro del titular tecleado como si fuera una palabra ("sobre tu ◉ equipo?"); al terminar la frase, el texto se apaga y el orbe crece hasta tragarse el cuadro.
- Visto en: hacku-preguntale-demo-final (0–4,27 s)
- Receta: titular tecleado con caret (1 carácter cada ~45 ms; la palabra clave cambia a morado al completarse); el orbe es un `<img>`/canvas inline de altura = cap-height ×1,3 con `vertical-align: middle`. En `t_fin + 0,3 s`: texto `opacity 1→0` en 0,25 s; orbe `scale 1→6` en 0,7 s `power2.in` con un anillo rosa (`border` 1 px) que escala ×1,4 por delante; a ×6, corte a blanco (o al color del siguiente mundo). Pariente de "Palabra reemplazada por imagen inline" y de "Glifo de la marca como portal".
- Cuándo usarla: apertura que pasa de la pregunta-dolor al producto en < 1 s. Una vez por pieza.

### Constelación de chips que el núcleo absorbe (y su inversa)
- Qué es: las fuentes de datos (o integraciones) llegan como chips blancos que orbitan un núcleo; luego caen en espiral dentro de él y el núcleo crece hasta abrir el siguiente plano. Al final del film, la inversa: chips sueltos convergen a una órbita alrededor del ícono de la marca.
- Visto en: hacku-preguntale-demo-final (12,5–15,5 s absorción; 55–57 s convergencia)
- Receta: núcleo centrado con 2 anillos finos rosas que rotan lento (360° en 20 s). Chips (pill blanca, sombra `0 4px 16px rgba(87,45,136,.12)`, ícono + nombre, ~1,3 % del alto) entran desde fuera de cuadro con blur 8→0 px, escalonados 0,2 s con semilla, a posiciones polares fijas. Absorción: radio r→0 y ángulo +180° en 0,6 s `power2.in`, `scale 1→0,3`; al llegar el último, núcleo `scale 1→3` en 0,3 s y fundido a blanco. Todo como función de t (sin física en vivo).
- Cuándo usarla: para decir "todo en un solo lugar" o "se conecta con lo que ya usas" sin listas. No la uses dos veces con la misma dirección; la inversa sí puede cerrar la pieza.

### Palabra núcleo con murmullo periférico
- Qué es: el titular se reduce a una sola palabra-concepto en el centro ("entender") y alrededor aparecen, pequeños y a baja opacidad, los casos concretos (preguntas reales, nombres de features) como un murmullo; luego se completa la frase y hace un push ×2.
- Visto en: hacku-preguntale-demo-final (8,4–12,3 s)
- Receta: la frase previa sale por blur 0→12 px + opacidad en 0,2 s mientras la palabra núcleo entra en el mismo centro por blur 12→0 (sin desplazamiento). Textos periféricos al 1,2 % del alto, opacidad 0,5–0,8, en los cuatro cuadrantes fuera de una zona segura central de 40 %; entran escalonados 0,15 s con deriva lenta de 10–20 px. Complemento ("a tu gente") entra en morado por máscara; push `scale 1→2` en 1 s `power1.inOut`; salida por blur.
- Cuándo usarla: manifiesto de 3–5 s que necesita prueba concreta sin abrir la UI aún. Los textos periféricos tienen que ser reales (preguntas que la gente hace de verdad).

### Ícono de archivo que aterriza y se vuelve el documento
- Qué es: el ícono del archivo exportado (Excel) aparece inline junto a la frase, cae y aterriza sobre una hoja en perspectiva que se llena fila por fila: el ícono "se convierte" en su contenido.
- Visto en: hacku-preguntale-demo-final (48–55 s)
- Receta: frase "Tu informe" → ícono entra a su derecha con `rotate −12°→0`, `scale 0,6→1` en 0,4 s (resorte snappy) y empuja la frase a la izquierda; el complemento ("en Excel") se teclea. Luego la frase se apaga, el ícono baja (y +30 %, 0,35 s `power2.in`) sobre un plano con `rotateX(55°)` de la tabla real; al contacto, el ícono desaparece y la cabecera verde de la hoja aparece; las filas entran cada 0,12 s y el plano gira a `rotateX(25°)` mientras sube la frase "Se arma en segundos". Necesita un SFX de aterrizaje (la referencia no lo tiene).
- Cuándo usarla: cualquier exportación o entregable (PDF, Excel, certificado). Usa el documento real generado, no una tabla inventada.


## Lote dic-2026 · 7 referencias de X (Monisburst ×3, ok_swayam, Pablojmy, S0fiaJara, tinrab)

### Ráfaga de íconos que brotan del objeto y orbitan (sobre foto real)
- **Qué es:** sobre una foto fija de una persona usando un dispositivo, 8–10 íconos de apps (tiles blancos redondeados) salen todos juntos del dispositivo, se reparten alrededor de la persona y luego orbitan despacio. Dice "todas estas herramientas salen de aquí" sin texto.
- **Visto en:** x-monisburst-466789 (2.03–3.73 s). Los íconos salen del portátil y ocupan su órbita en ~0.4 s; después derivan en círculo hasta el corte. La foto no se mueve. Es la inversa, sobre foto, de "Constelación de chips que el núcleo absorbe".
- **Receta HyperFrames/GSAP:**
  1. Foto a pantalla completa, fija (como mucho un push de 1→1.02 en toda la duración, `none`).
  2. N tiles (≈5 % del alto, radio 22 %, fondo blanco, sombra `0 6px 18px rgba(0,0,0,.18)`), todos con origen en el centro medido de la pantalla del portátil (`getBoundingClientRect`).
  3. Cada tile tiene un ángulo θi = θ0 + i·(360/N) con jitter determinista de ±12°, y radios rx/ry de una elipse que rodea a la persona (no a la cámara).
  4. Salida: `r 0→1` (factor sobre rx/ry), `scale 0.3→1`, `opacity 0→1` en 0.4 s `expo.out`, stagger 0.03 s según el índice.
  5. Órbita: `θ(t) = θi + ω·(t−t0)` con ω ≈ 25°/s, calculado como función de t en un `onUpdate` del timeline (determinista, sin física en vivo). Los tiles con `sin θ < 0` quedan detrás de la persona: recorte de la persona en una capa encima, o `zIndex` por `sin θ`.
- **Cuándo usarla / cuándo no:** para "se conecta con todas tus herramientas" o "todo esto en un lugar", 1.5–2 s, una vez. No la uses con logos de marcas que no puedes mostrar. Tampoco sobre UI, porque compite con el texto: queda mejor sobre foto real o metraje.

### Objeto seleccionado que se vuelve glifo del titular (match cut + punch-out)
- **Qué es:** el cursor selecciona un objeto en una galería (aparece su caja de selección). Corte seco: el mismo objeto, con la misma caja y en la misma posición de pantalla, ya ocupa el lugar de una o dos letras dentro de un titular gigante recortado. Medio segundo después, otro corte seco abre el plano al titular completo. Es pariente de "Palabra reemplazada por imagen inline", pero el objeto viene de la escena anterior.
- **Visto en:** x-monisburst-466789. A 14.37–16.30 s un carrusel de tarjetas se desplaza y el cursor selecciona la lata (caja azul con manijas). A 16.30 s, corte: la lata y su caja reemplazan la "n D" de "Motion Design", encuadre ×~1.6. A 16.75 s, punch-out por corte al titular completo "Take your Motion Design Skills Further", sin caja.
- **Receta HyperFrames/GSAP:**
  1. En la escena A, mide el bbox de la tarjeta-objeto en el frame del corte.
  2. En la escena B, escala el `#headline` (`scale ≈ 1.6`) y desplázalo hasta que el hueco del glifo quede sobre ese mismo bbox: calcula `x,y` con la diferencia entre centros y comprueba que el bbox varía < 3 % del ancho.
  3. El objeto es el mismo PNG recortado (sin el fondo de tarjeta) y se monta sobre el hueco. La caja de selección (outline 1.5 px en el azul de marca + 8 manijas de 6 px) se copia idéntica a través del corte.
  4. Corte seco en el golpe. 0.45 s después, segundo corte seco a `scale 1` del titular (sin tween: el salto ES el punch-out) y la caja desaparece en ese corte.
  5. Opcional: el objeto hace una micro-rotación de 3° en 0.3 s `power2.out` en el plano B para que se sienta vivo.
- **Cuándo usarla / cuándo no:** cuando el objeto es lo que la frase promete (el producto, el entregable), una vez por pieza. No funciona si el objeto no tiene silueta reconocible al tamaño de una letra, ni en 9:16 con titulares de más de 3 líneas.

### Capitulares caligráficas dentro de un titular grotesk
- **Qué es:** el titular va en una grotesk neutra y ciertas letras (las iniciales de las palabras clave) se cambian por una cursiva caligráfica con swash de la misma altura. El titular se vuelve editorial y de "oficio" sin cambiar de familia en toda la frase.
- **Visto en:** x-monisburst-466789 (16.30–17.60 s). En "Take your Motion Design Skills Further", la T, M, D, la k de Skills y la F van en caligráfica swash. El resto va en grotesk marino. Tres líneas centradas, ~45 % del ancho.
- **Receta HyperFrames/GSAP:**
  1. Separa el titular en `<span>` por letra. A las letras elegidas dales `font-family` de una script/swash (p. ej. una cursiva de Google Fonts con alternativas swash; activa `font-feature-settings: 'swsh' 1` si la tiene) y `font-size` ×1.1–1.2 para igualar la altura óptica.
  2. Corrige el kerning de cada capitular con `margin-left/right` negativos de −0.04 a −0.08 em, medidos en un frame.
  3. Si animas la entrada, que las grotesk entren primero (máscara vertical, 0.35 s `expo.out`, stagger 0.03) y las capitulares 0.1 s después con `opacity 0→1` + `y 6px→0`, para que se lean como "firma".
  4. Máximo 1 capitular por palabra y como mucho 5 en el titular.
- **Cuándo usarla / cuándo no:** titulares de manifiesto o de cierre en piezas de oficio, educación o lujo. No en marcas con tipografía cerrada: en hackü (Geist) no se usa salvo que marca lo apruebe. Tampoco en textos de UI ni subtítulos.

### Tecleo bajo gizmo de editor con cámara que sigue al caret
- **Qué es:** una cifra o frase grande ("20 Modules 100+ lessons") se teclea letra a letra como si estuviera en un programa de animación. Encima lleva la caja de capa con manijas, un gizmo de transformación (ejes rojo/verde, arco azul de rotación, punto de anclaje) y un caret azul grueso. Cuando el texto pasa el centro, el cuadro se desplaza para seguir al caret. El texto va gris y desenfocado: la herramienta es la protagonista.
- **Visto en:** x-monisburst-466789 (30.55–34.17 s). Teclea a ~10 car/s. El caret es azul de ~4 px. Desde "Modu" el texto se corre a la izquierda y el gizmo queda fijo cerca del centro. El fondo es gris claro liso.
- **Receta HyperFrames/GSAP:**
  1. Texto en `<div id=type>` con `filter: blur(3px)`, color #8A8A8A, tamaño ~18 % del alto. El contenido es `str.slice(0, floor((t−t0)*10))`, determinista.
  2. Caret: `div` 4 px × 1.1 em en el azul de marca justo después del último carácter (mide `getBoundingClientRect` del texto). Parpadeo solo en pausas (0.5 s on/off con `steps(1)`).
  3. Overlay SVG nítido (sin blur): rectángulo de capa de 1 px con 8 manijas cuadradas de 5 px, ejes de 60 px (rojo `x`, verde `y`) con puntas de flecha, arco de 90° azul y un punto de anclaje. El rectángulo se estira con el ancho del texto.
  4. Seguimiento: `#type x = min(0, cx − caretX)`, suavizado con un lerp 0.15 por frame calculado en función de t (o un tween de 0.2 s `power2.out` por carácter).
- **Cuándo usarla / cuándo no:** para cifras de un curso o producto en piezas sobre herramientas creativas o de software, una vez. Si la cifra tiene que leerse en celular, no la desenfoques (blur ≤1 px). No cuadra con marcas que prohíben el look HUD: en hackü, solo caret y caja, sin gizmo.

### Palabra que se abre y pare tarjetas
- Qué es: una etiqueta sola (pill con una palabra) sostenida en silencio ~1 s; en un golpe de SFX el pill desaparece en 1 frame, sus letras salen disparadas a los lados en color de acento y entre ellas brotan las tarjetas del tema, una por una, hasta formar una fila centrada.
- Visto en: x-monisburst-473310 (0–0.97 s pill "Community" quieto; 0.97–1.17 s letras C·M·I·Y en azul se abren y nacen 1→2→3→4 tarjetas en ~6 frames; 1.17–1.60 la fila se reacomoda)
- Receta HyperFrames/GSAP: pill outline centrado (borde 1 px, radio 999, texto ~2 % del alto) quieto 0.9 s. En t0 (alinear a un hit de SFX): pill `opacity 0` en 1 frame; spans de 3–4 letras de la palabra con `x` polar hacia afuera (±25–45 % del ancho) en 0.2 s `power3.out`, color de acento, y `opacity 1→0` en los últimos 0.1 s. Tarjetas (radio 14 %, foto + 2 líneas de texto) entran desde el centro: `scale 0.6→1`, `opacity 0→1`, 0.25 s `power2.out` (o spring snappy de assets/motion.js), stagger 0.05 s del centro hacia afuera. Después, toda la fila ajusta `gap` unos px en 0.4 s `power2.out`. Todo función de t, sin random.
- Cuándo usarla / cuándo no: apertura de una categoría o feature ("Comunidades", "Cursos") donde la palabra se convierte en su contenido. No si las letras quedan visibles < 4 frames en pantallas pequeñas: en la referencia se leen como glitch; en 9:16 dales ≥ 8 frames o sáltate las letras y deja solo el nacimiento de tarjetas.

### Persona recortada con UI orbitando y sombra de piso
- Qué es: una persona real recortada (sin fondo) de pie al centro, mirando el celular, sobre el mismo fondo plano de la UI, con una sombra diagonal en el piso; 4 tarjetas de la app flotan a sus dos lados como si salieran del teléfono. El siguiente plano corta a plano medio de la misma persona y deja una sola tarjeta al lado.
- Visto en: x-monisburst-473310 (1.70–4.03 s cuerpo entero con 4 tarjetas: pill "Create a Community" con degradado rosa→lila cuyo ✕ gira a + entre 1.7 y 2.0 s, reto con anillo de progreso "67", evento, evento con foto; 4.03 s corte a plano medio + tarjeta de feed a la izquierda)
- Receta HyperFrames/GSAP: PNG/WebM alfa de la persona (o metraje con chroma) centrado, altura ~85 % del cuadro; sombra = elipse negra `filter: blur(30px)` con `skewX(-40deg)`, opacidad 0.25, al pie. Tarjetas en dos columnas (2 a cada lado), cada una con deriva propia `y ±6 px` sinusoidal de 4 s desfasada (función de t). Un solo micro-evento por plano (ícono ✕→+ `rotate 45°`, 0.3 s `power2.inOut`). Corte seco a plano medio (persona escalada 2×) en un hit; la tarjeta que queda se ubica en el tercio opuesto.
- Receta probada de la órbita (27-dic): mismas capas que «Texto gigante detrás del sujeto recortado». Un solo driver por cuadro: `θ = θ0 + ωt`, `x = CX + RX·cos θ`, `y = CY + A·sin θ + B·sin² θ` (pasada de atrás a la altura de la cabeza para que la tape; la de adelante en el pecho, nunca sobre la cara), escala `0,86 + 0,14·sin θ`, `z = sin θ > 0 ? 4 : 2`. La z cambia solo en los costados (`cos θ = ±1`), que deben quedar fuera de la silueta: mídela antes con la unión de la máscara fila por fila. 3 tarjetas, una vuelta cada 6 s. Ejemplo: `motion-studio/templates/recorte-persona/index.html`. No si la persona abre los brazos hacia los costados. Con un objeto en la mano o gente detrás: SAM 3 (`motion-studio/references/recorte-persona.md` §7).
- Receta probada de la sombra (27-dic, `recorte-persona.md` §8; sin pies en el plano, así que se probó como sombra en la pared y no en el piso): pared plana de marca solo por encima del mostrador real (el contacto lo pone el metraje). Sombra de la persona = mismo WebM alfa con `brightness(0) blur(16px)`, opacidad 0,26, `translate(46px,22px) skewX(-4°) scale(1.03)`, luz que oscila `±10 px` en 4 s (función de t). Capa de la persona con la máscara erosionada 2 px y extendida hasta el mostrador. Tarjetas con su sombra propia (blur 18 px, opacidad 0,30). Producción propia: `motion-studio-lab/06-recorte-extra/proj/renders/sombra_v2.mp4`. Sobre fondo real la sombra de las tarjetas casi no se nota.
- Cuándo usarla / cuándo no: demos de app social o de comunidad donde el humano es el protagonista y la UI lo rodea. No si el plano dura > 2 s sin otro movimiento (en la referencia se siente estático); y en hackü el metraje de persona tiene que ser real o generado sin pantallas legibles.

### Carga que se descifra en confirmación
- Qué es: pantalla limpia con un estado de carga en texto ("Joining Club." con puntos suspensivos que cuentan y descuentan); en el golpe de SFX el fondo cambia de blanco puro a crema con un brillo radial, aparece a la izquierda un botón circular de acento con chevron y el texto se descifra glifo a glifo hasta el estado final ("Joined").
- Visto en: x-monisburst-473310 (10.80–11.90 s "Joining Club." → ".." → "..." → ".." → "." a ~5 frames por paso; 11.92–12.05 s "Joini clu" → "Joini cl*o" → "Joined" en 4 frames; luego el grupo se desliza ~40 px a la derecha en 0.2 s y un brillo blanco radial barre el fondo hasta 12.7 s)
- Receta HyperFrames/GSAP: texto centrado ~2.5 % del alto. Puntos: string `'.'.repeat(1 + (floor(t/0.17) % 3))` (función de t). En t0 (hit): fondo `#fff → crema` en 1 frame; botón circular (diámetro = 1.2× alto de x, degradado salvia) `scale 0.6→1` 0.2 s `power2.out`; texto: los caracteres que difieren pasan por glifos de una lista fija `G[seed(k)]` 1 frame cada uno y fijan la letra final en t0+0.13 s (ancho medido para no refluir). Después `x +40 px` en 0.2 s `power2.out` para recentrar el grupo botón+texto. Brillo: `radial-gradient` blanco 30 % que viaja de la esquina superior izquierda a la inferior izquierda en 0.8 s `sine.inOut`.
- Cuándo usarla / cuándo no: cerrar una acción del usuario (inscribirse, pagar, enviar) con un "listo" que se siente sistema y no plantilla. No para logotipos de marca (para eso está "Logotipo que se escribe con glifos transitorios"), ni más de una vez por pieza.
- **Visto también en x-hyperframes-autoedits (t = 29.0–30.0 s):** el titular "Want to improve something?" se descifra de izquierda a derecha (~2 caracteres por frame) y las "o" quedan reemplazadas por un anillo de la marca. Sirve también para titulares, no solo estados.

### Remate de la UI a la vida real con halo heredado
- Qué es: tras ~12 s de UI plana en fondo neutro, un corte seco lleva a metraje fotorreal saturado del resultado (la gente haciendo lo que la app prometió). El corte se suaviza con un halo blanco en la misma esquina donde el último plano de UI tenía su brillo, que se limpia en pocos frames.
- Visto en: x-monisburst-473310 (12.77 s, de "Joined" a corredores en grupo bajo sol duro con travelling hacia adelante; halo blanco abajo a la izquierda que se limpia en ~4 frames; el audio cae a ~24 dB en los últimos 0.5 s)
- Receta HyperFrames/GSAP: el último plano de UI lleva un `radial-gradient` blanco en una esquina (ver "Carga que se descifra"). En el corte, sobre el `<video>` del metraje pon una capa con el mismo gradiente en la misma esquina, `opacity 0.9→0` en 0.13 s `power2.out`. Metraje: plano continuo de 2–3 s, más saturado y con sombras duras que todo lo anterior; `scale 1.0→1.04` en todo el plano si el clip no trae movimiento propio. Bajar música −6 dB en los últimos 0.5 s.
- Cuándo usarla / cuándo no: cierre de demos de producto donde el beneficio es algo que pasa fuera de la pantalla (asistir, entrenar, comprar). Añade siempre una tarjeta de marca/CTA después (la referencia termina sin logo, y eso es una debilidad). No si el metraje generado tiene caras o manos defectuosas: ahí cierra en la UI.

### Texto gigante detrás del sujeto recortado
- Qué es: una palabra a ~25 % del alto entra por detrás de una persona recortada (foto/video con alfa), así la persona queda delante del titular; después la frase se achica y sube a titular pequeño arriba a la izquierda, y la persona queda sola.
- Visto en: x-monisburst-501574 (t = 20,0–22,0 s: "Manage" entra desde la izquierda detrás de la chica; "everyday" asoma a su derecha; luego "Manage everyday ▢ task for you" pequeño arriba).
- Receta HyperFrames/GSAP: 3 capas: fondo (degradado lavanda) → texto (`font-size` ≈ 25 % del alto, tinta, `z-index 1`) → sujeto recortado (PNG/WebM con alfa, `z-index 2`). Palabra 1: `x -40%→0` en 0,5 s `power3.out`; palabra 2: 0,4 s después, mismo tween desde la derecha; las dos siguen con una deriva de `x ±2%` lineal hasta la salida. A los ~1,2 s el bloque de texto pasa a `scale 1→0,3` y a la esquina superior izquierda (`x/y` al margen de 4 %) en 0,5 s `power3.inOut` y sube a `z-index 3` en el frame en que deja de cruzar al sujeto. La palabra que se agrega después en pequeño entra en azul claro y vira a tinta (cola de color).
- Receta probada (27-dic, `motion-studio/references/recorte-persona.md`): `remove-background tramo.mp4 -o cut.webm --device coreml --quality best` → `scripts/recorte/prep_layers.sh` (placa = clip original H.264 `-g 1`; sujeto = VP9 `yuva420p` `-g 1`, alfa leído con `-c:v libvpx-vp9`, máscara limpiada con `tmix 1-2-1` + `lut 40→215`). Capas: placa (z 1) → titular (z 2) → sujeto (z 3). Palabra 1 `x −700→0` en 0,5 s `power3.out`, palabra 2 0,3 s después desde la derecha, deriva lineal `x −24 px`; a los 2,7 s `scale 1→0,42` hacia arriba a la izquierda en 0,5 s `power3.inOut` y `tl.set(z 4)` cuando ya no cruza a la persona. Gate: `detectar-parpadeo.py --bloques` sobre la máscara = 0. Producción propia: farmaceuta un proyecto cine propio (`motion-studio-lab/01-recorte/proj/renders/lab_v3.mp4`).
- Cuándo usarla: un verbo de beneficio con un humano real ('Gestiona', 'Vende'). Cuándo no: si el recorte no está limpio (pelo con halo): mejor texto delante con sombra.

### La frase se abre y deja pasar el objeto
- Qué es: una frase corta centrada ('Presentamos X') se parte entre dos palabras; las mitades se separan en horizontal y del hueco brota el logo con un collage de tarjetas; después las palabras se separan en diagonal, se vuelven azules y se desenfocan, como si la cámara las atravesara.
- Visto en: x-monisburst-501574 (t = 1,5 s se abre el hueco en ≤ 8 frames; 1,5–2,2 s collage de tarjetas que cae en diagonal desde arriba a la derecha; 2,25–3,0 s las palabras se separan en diagonal con blur azul).
- Receta HyperFrames/GSAP: spans por palabra con `x` medido. Apertura: palabra izq `x −=gap/2`, der `x +=gap/2` (gap ≈ 1,6× el ancho del logo) en 0,13 s `expo.out`; en el mismo frame, logo `scale 0,6→1` con spring snappy (k 320 / d 30) y 4–6 tarjetas que entran escalonadas cada 0,05 s desde `y −30%` con `rotation −6°→0` `power3.out` 0,5 s. Profundidad: a los +0,75 s, palabra izq `x −8% y −4%`, der `x +8% y +6%`, `scale 1→1,15`, `color tinta→#3B6FE8`, `filter blur(0→6px)` en 0,6 s `power2.in`; corte seco al llegar.
- Cuándo usarla: abrir un lanzamiento con nombre de producto. Cuándo no: frases de más de 3 palabras (el hueco no se lee).
- **Visto también en x-hyperframes-autoedits (t = 20.3–21.4 s):** la mascota cae entre "Breaks down" y "your footage" en una frase de 4 palabras (sí se lee porque el hueco lo abre un personaje), las mitades se separan ~1,2 s poco a poco y del hueco crece una tira de fotogramas que en 21,5 s ya es la línea de tiempo completa. Variante lenta: el hueco no se abre de golpe sino al ritmo de lo que nace dentro.

### Glifos de código que orbitan la frase
- Qué es: la frase de confianza ('Tú tienes el control') queda centrada entre corchetes `{[( … )]}` en azul, y alrededor orbitan glifos sueltos `< > [ ] ( ) ?` en un arco amplio, a varias profundidades (unos nítidos, otros con blur).
- Visto en: x-monisburst-501574 (t = 32,1–33,2 s; justo antes, 31,3–32,1 s, 'built in safeguard' sobre código desenfocado).
- Receta HyperFrames/GSAP: frase al 2,5 % del alto; corchetes azules que entran desde los lados `x ±40px→0` en 0,25 s `power3.out`. 16–24 glifos con semilla: `θ0` aleatorio, radio `rx` ≈ 45 % del ancho, `ry` ≈ 30 % del alto, `θ = θ0 + ω·t` con ω ≈ 0,6 rad/s (determinista); `scale` 0,6–1,2 y `blur(0–4px)` según `sin(θ)` para falsa profundidad; 30 % de los glifos en el azul, el resto en tinta al 70 %. Entrada: el anillo nace con `rx 0,3→1` en 0,4 s `expo.out`.
- Cuándo usarla: seguridad, permisos, 'IA con control' en productos técnicos. Cuándo no: si el público no es técnico y los glifos se leen como ruido.

### Frase que entra grande y se encoge sola (dolly-out tipográfico)
- Qué es: cada frase de la voz entra con corte duro a ~2× y se encoge sola hasta 1× frenando fuerte. Luego casi no se mueve y sale encogiéndose cada vez más rápido. Enseguida entra la siguiente frase, otra vez grande. La única "cámara" del video es la escala del texto. Tiene dos variantes: la frase barre en horizontal con smear de 1 frame, o se escribe a máquina con caret mientras se encoge.
- Visto en: x-okswayam-058871. En "Exactly" (48,32–48,96 s) el ancho baja 102 → 78 → 67 → 61 → 58 px en pasos de 0,08 s. En "where revenue leaks" (48,96–50,0 s) baja de 277 a 160 px en 0,6 s y sale 160 → 154 → 144 → 126 px en los últimos 0,24 s. La variante smear se ve en "Re-engagement" (31,2 s). La máquina de escribir va a ~12–15 caracteres/s en "millions every year" (12,0–12,8 s, cierra con un ícono de reloj a 12,72 s), "seamlessly" (62,9 s) y "two global leaders" (77 s).
- Receta HyperFrames/GSAP:
  1. Una frase por clip, centrada. Sans geométrica regular, ~3,5 % de la altura (≥5 % en 9:16). Color en degradado horizontal con `background-clip:text`, cian → azul de marca.
  2. Entrada: `gsap.fromTo(el,{scale:2},{scale:1,duration:0.4,ease:'expo.out'})` en el frame del corte, sin fundido.
  3. Deriva: `scale 1→0.94` lineal durante el tiempo que se sostiene.
  4. Salida: `scale→0.78, opacity→0`, 0,24 s, `power2.in`, terminando justo en el corte de la siguiente frase.
  5. Variante smear: entra desde `x:+18%` con `filter: blur(12px)` a 0 en 2 frames y luego sigue la curva de escala. Para imitar el smear horizontal, superpone 3 copias desplazadas en x con opacidad 0,3.
  6. Variante máquina de escribir: revela `textContent` por caracteres desde `t`, a 1 carácter cada 4 frames a 50 fps. El caret (barra 2 px, color de marca) es fijo mientras escribe y parpadea al terminar. La escala baja de 1,15 a 1 en todo el tramo. Al final, un ícono con `scale 0→1` en 4 frames, `back.out(2)`.
  7. Duraciones: 0,5–0,7 s para palabras funcionales y 1–1,5 s para la palabra concepto. El corte sigue a la VO, no al beat.
- Cuándo usarla / cuándo no: sirve para explicadores con voz, donde el texto ES la voz y une los planos de UI. Usa el mismo gesto en todas las frases (eso es lo que se ve caro). Tope de 6–8 frases por pieza: en este video, a partir de los ~70 s se vuelve monótono. No la combines con "Montaje tipográfico a medio beat" en la misma pieza.

### La etiqueta de la tabla se vuelve el plano
- Qué es: en una tabla real de UI (CRM), una etiqueta de estado de una fila crece en su sitio. La tabla se desenfoca y se blanquea, y la etiqueta pasa a ser una píldora 3D extruida a pantalla completa, sobre un campo de color propio. Así el dato se vuelve concepto sin cortar.
- Visto en: x-okswayam-058871. De 23,5 a 27,7 s el CRM va en perspectiva y pasa a filas de tabla. A 27,7 s el tag "Renter" crece y la tabla se desvanece. A 27,8–27,9 s la píldora aparece de canto y a 28,0 s se lee "Buyer" sobre amarillo. Las letras llegan en ola y se alinean hacia 28,3 s, y la píldora se asienta con 2–3 oscilaciones de ±5° hasta 28,9 s.
- Receta HyperFrames/GSAP:
  1. Tabla en perspectiva (`rotateX 25deg, rotateZ -8deg`) con deriva `y -40px` lineal. Antes del salto pasa a plano frontal de 6 filas (corte).
  2. La etiqueta elegida va duplicada en una capa encima, con FLIP desde su bounding box: `scale 1→1.25`, 0,2 s, `power2.out`. Al mismo tiempo la tabla hace `filter: blur(0→8px)` y `opacity 1→0.3`, y el fondo funde a blanco.
  3. Corte al campo de color (amarillo `#FCE7A8` o el color de la marca para ese estado). La píldora entra con `rotationX:-80→0`, `scale 0.6→1`, 0,35 s, spring snappy de assets/motion.js. Va con `transformPerspective:800` y un grosor falso hecho con 6 capas en `translateZ` −1…−6 px del tono oscuro del borde.
  4. Letras partidas: `from {y:(i%2?-8:8), rotation:(i%2?-12:12)}` con stagger 0,03 y `back.out(1.6)` en 0,3 s.
  5. Asentamiento: `rotation` amortiguada ±5° → 0 en 0,8 s (spring default).
- Cuándo usarla / cuándo no: cuando un valor de la UI es el concepto del capítulo (segmento, estado, etiqueta). Una vez por pieza. Si la UI es de hackü, la tabla debe ser la real y legible antes del salto. Cuidado: la píldora de cristal extruido raya en lo genérico de IA; mejor hazla en color plano de marca.

### Golpe que voltea la píldora (cambio de estado con física)
- Qué es: una bola blanca suave entra por una curva (con estela fina) y golpea una píldora de estado. La píldora gira sobre Y, pasa de canto y su reverso trae el nuevo valor, el nuevo color y a veces un campo de fondo distinto. El cambio de estado se ve como causa y efecto, no como fundido.
- Visto en: x-okswayam-058871. De Buyer a Seller (29,1–29,9 s): la bola entra desde abajo a la izquierda a 29,1 s y pega a ~29,3 s. La píldora queda de canto a 29,4 s, muestra "Se…" a 29,5 s, y el fondo pasa de amarillo a crema y a verde entre 29,5 y 29,8 s. De Opportunity Identification a Deal Conversion a AI Driven → Human Led (96,6–97,8 s): la primera bola cambia el texto con un blur de morph y la segunda inclina la píldora −10° con smear sobre la insignia. "Human Led" salta en rojo arriba a la derecha y la píldora queda teñida de rojo. A 98,1–98,4 s hay un zoom-out a la tubería de 4 píldoras unidas por líneas.
- Receta HyperFrames/GSAP:
  1. Bola: `div` de 40 px blanco con `filter: blur(2px)` y `box-shadow` suave. Recorre un `MotionPathPlugin` (cuadrática desde fuera del cuadro hasta el borde de la píldora) en 0,25 s, `power2.in`. La estela es un `path` SVG con `stroke-dashoffset` que sigue a la bola y se borra 0,15 s después.
  2. Impacto en `t`: la bola hace `scale 1→0.6, opacity→0` en 2 frames. La píldora recibe `rotationY 0→90`, 0,1 s, `power2.in`. En 90° cambias el contenido (texto, ícono, color de borde e insignia) y luego `rotationY -90→0`, 0,3 s, spring snappy. Usa `transformPerspective:800` y el grosor falso de la técnica anterior.
  3. Fondo: el campo de color cruza con un `radial-gradient` que crece desde el punto de impacto, `scale 0→3`, 0,4 s, `expo.out`.
  4. Insignia nueva (variante "humano en el loop"): `from {y:-20, rotation:-15, scale:0.6}`, `back.out(2)`, 0,3 s, 0,1 s después del volteo.
  5. Cierre opcional: `scale 1→0.3`, 0,3 s, `power3.inOut`, para mostrar la píldora como un nodo de la tubería completa.
- Cuándo usarla / cuándo no: sirve para estados que cambian por una acción del agente (lead frío → reactivado, IA → humano, pendiente → aprobado). Máximo 2–3 veces por pieza y siempre con la misma bola: así se vuelve un personaje. No la uses para cambios sin causa.
- Variante 3D con física real: `motion-studio/templates/three-physics`, toma `flip`.

### Fuerza bruta que converge
- **Qué es:** un código de N dígitos se baraja mientras el prefijo correcto se va fijando (4 → 47 → 471…), con una barra de progreso y un contador de tokens que sube. Después, un display físico prueba códigos cada vez más cercanos (471932 → 471913 → 471924 → 471926), se queda quieto en el bueno y cambia LOCKED/rojo → OPEN/verde. Cuenta "la IA razona hasta acertar" sin texto explicativo.
- **Visto en:** x-pablojmy-962350 (146–148 s: "✱ trying codes" con 14.6k → 54.5k tokens; 158–161.5 s: display de la caja fuerte).
- **Receta HyperFrames/GSAP:**
  1. Fase A (terminal, ~2 s): 6 `<span>` monoespaciados. Una timeline con `repeat` y un callback cada 6 frames (0.25 s a 24 fps) reasigna los dígitos no fijados con un PRNG de semilla fija (determinista para frame_gates). El prefijo crece 1 dígito cada ~0.75 s, y el dígito fijado sube a opacidad 1 y peso 600 mientras los libres quedan en .55. Nada de tween de posición: solo cambios de texto (`ease: "steps(1)"`).
  2. Barra: `scaleX` 0.2→0.9 con `ease:"none"` a lo largo de la fase; el remanente es un patrón punteado (`background: radial-gradient(...) 0 0/6px 6px`). El contador "NN.Nk tokens" va con `snap` a 0.1 y sube ~5.7k por paso.
  3. Fase B (objeto, ~2.5 s): display LED rojo coral (#ff6b5a, `text-shadow` glow de 8 px). Lista fija de 6–7 códigos que convergen, cada uno 0.25–0.4 s, y el correcto se sostiene 0.5 s (12 f).
  4. Cambio de estado en 1 frame: texto → "OPEN" y LED `background` rojo → verde (el mismo verde de la UI), sin interpolar color. Corte inmediato a la consecuencia (puerta, resultado).
  5. Cada paso coincide con 1/2 beat (0.25 s a 120 BPM).
- **Cuándo usarla / cuándo no:** para mostrar búsqueda, matching, optimización o que un agente "probó hasta resolver" (por ejemplo, el asistente encuentra la respuesta). Úsala una vez por pieza. No la uses con métricas reales de negocio, porque el contador inventado sería un dato falso; en hackü, el contador de tokens solo en tamaño de UI (prohibido el número gigante que cuenta hacia arriba).

### Split diagonal de paso del tiempo
- **Qué es:** dos planos del mismo objeto-reloj (o de un dashboard) con distinta hora, juntos en una costura diagonal. El lado derecho lleva un tinte frío. En un solo cuadro dice "pasó mucho tiempo", sin rótulo.
- **Visto en:** x-pablojmy-962350 (150.5–153 s: dos relojes de latón, costura inclinada ~15°, la derecha con tinte verdoso; plano fijo de ~2.5 s).
- **Receta HyperFrames/GSAP:**
  1. Dos capas a pantalla completa. La B lleva `clip-path: polygon(55% 0,100% 0,100% 100%,40% 100%)`, y a lo largo de la costura un borde de 2–3 px más oscuro (pseudo-elemento rotado) que da grosor de objeto.
  2. Entra por corte seco (sin animar el clip). Dentro, las agujas o los valores avanzan con `ease:"none"`: el minutero A gira lento y el B ya va más adelante.
  3. B lleva `filter: hue-rotate(-20deg) saturate(.8) brightness(1.05)` para leerse como "después".
  4. Hold de 2–2.5 s y corte a la reacción del personaje o al resultado.
- **Cuándo usarla / cuándo no:** para un antes/después temporal ("antes tardaba 3 h / ahora 5 min", "esperó toda la noche"). Úsala una vez por pieza. No sirve para comparar dos cosas distintas (para eso hace falta un split recto con rótulo).

### Título que se enciende con la luz
- **Qué es:** tras el clímax, negro total; el set del título (el mismo que abrió el video) se enciende de golpe en 1–2 frames, como cuando se prende la luz de un cuarto. Es un bookend, porque el plano 1 mostraba el mismo set sin la segunda palabra.
- **Visto en:** x-pablojmy-962350 (223.9–226 s: ~8 f de negro, frame intermedio a ~30 % de luz y luego "RAT CODER" pleno. "CODER" va en matriz LED verde y la O es la pelota protagonista; el prólogo en 0–6 s mostraba solo "RAT" y la pelota colgando).
- **Receta HyperFrames/GSAP:**
  1. Negro de 6–8 f (0.25–0.33 s) con la música cortada o un golpe seco (los picos de audio están en el título, −10 dB).
  2. Capa del título con `opacity` y `filter: brightness()`: f0 0 → f1 0.3 → f2 1, ambos con `steps(1)` (sin fundido suave). Opcional: la palabra LED con un glow (`text-shadow 0 0 12px`) que aparece 1 f después que el resto.
  3. El objeto protagonista reemplaza una letra (la O) y entra ya en su sitio, sin animación.
  4. Hold de 2 s y corte a negro para los créditos.
- **Cuándo usarla / cuándo no:** para cierres narrativos con un objeto-personaje (la bolita de la ü como O o punto de la marca). No la uses en anuncios cortos de menos de 20 s, donde el negro previo se come el tiempo. Choca con un logo animado complejo: elige una de las dos.

### El agente sale de la pantalla (romper el marco del teléfono)
- **Qué es:** plano por encima del hombro de un teléfono; el personaje o agente que vive en la UI se agranda, desborda el bisel y pasa al mundo real, y de ahí la historia sigue fuera del teléfono. Es la transición de "le pido" a "lo hace".
- **Visto en:** x-s0fiajara-999695 (4.68–7.2 s): la mascota está dentro de la pantalla con un check en el dock; a ~5.7 s sale con una tablilla, ya más grande que el marco, y a ~6.9 s camina fuera de cuadro. Corte seco al aeropuerto.
- **Receta HyperFrames/GSAP:** capas ordenadas como `video` de fondo (mano + teléfono) → `div.screen` con `clip-path` igual a la forma de la pantalla → personaje (imagen o video con alfa) duplicado: una copia dentro del clip y otra fuera, con `opacity:0`. En t0: la copia de dentro hace `scale 1→1.15` en 0.3 s `power2.in`; en el frame del cruce se cambia de copia, la de fuera queda sin clip y hace `scale 1.15→1.6, y -40px` en 0.5 s con resorte default (algo de overshoot); se agrega una sombra de contacto sobre el bisel. Para salir, `x → +120%` en 0.6 s `power2.in` con un blur de movimiento de 6 px, y corte. En hackü, el metraje de IA puede hacer todo el gesto; el código solo pone la UI real en la pantalla antes del cruce.
- **Cuándo:** el paso de la UI a la acción en un spot de agente o asistente. Una sola vez por pieza. Cuándo no: demos donde la UI debe leerse durante todo el plano.

### La lista se cierra en una burbuja de confirmación
- **Qué es:** cuando la checklist llega a 5/5, la tarjeta se va y en su lugar aparece una burbuja de chat verde con el remate ("All taken care of."). El progreso se cierra como un mensaje del agente.
- **Visto en:** x-s0fiajara-999695 (≈26.9–27.3 s): la checklist completa (5 checks) y la burbuja verde con cola se cruzan durante ~2 frames, la burbuja más a la derecha y arriba de la mascota. Luego el plano corta más cerca a la mujer que sonríe, con la burbuja todavía en pantalla.
- **Receta HyperFrames/GSAP:** con la última fila ya marcada, sostener 0.5 s. La tarjeta hace `opacity 1→0, scale 1→0.96` en 0.15 s `power1.in`. Con 2 frames de solape entra la burbuja (fondo del verde de marca, radio 12 px, cola abajo): `opacity 0→1, scale .9→1, y 8→0` en 0.25 s resorte snappy, y SFX pop suave. El texto de la burbuja es el mismo verbo de la promesa. Mantenerla ≥1.5 s y que cruce el corte siguiente.
- **Cuándo:** el cierre de cualquier demo de tareas ("listo", "ya quedó"). En hackü, la burbuja debe ser la UI real del canal (WhatsApp o Teams).

### Código que construye el diagrama y la onda (tres pisos sincronizados)
- **Qué es:** tres pisos fijos (código arriba, grafo de nodos al centro, onda/osciloscopio abajo); cerrar una línea de código hace aparecer su nodo y en ese mismo frame la onda cambia de forma y de color al del nodo nuevo. Causa → efecto siempre visible.
- **Visto en:** x-tinrab-899307 (t = 3.6–12 s: sierra naranja → filtro teal → LFO violeta → distorsión rosa; t = 27.5–31.5 s BUILD A GRAPH)
- **Receta HyperFrames/GSAP:**
  1. Tecleo determinista `chars = src.slice(0, floor((t-t0)*60))` (≈50–70 car/s), cursor de bloque + segunda celda al 40 % como cola; resaltado de sintaxis por spans.
  2. Al llegar al `;` de la línea i: `tl.set(node[i], {autoAlpha:1}, tLine)` (pop seco, sin escala) y `tl.set('.scope', {'--accent': color[i]}, tLine)`; las líneas anteriores `color:#6b7280` en 0.1 s; barra vertical de 3 px a la izquierda de la línea activa en `--accent`.
  3. La onda es un `<path>` SVG generado por función (sierra, cuadrada, sinusoide filtrada) con `d` recalculado por frame desde `t` (fase = t·f); la forma cambia en tLine, no se interpola.
  4. Nodos insertados entre dos existentes: los vecinos se reacomodan con `x` en 0.25 s `power2.out` antes del pop del nuevo.
- **Cuándo usarla:** producto donde una acción del usuario (escribir, configurar, conectar) produce un resultado visible; en hackü: una regla escrita en el asistente → nodo del flujo → respuesta. **Cuándo no:** si el texto queda < 24 px en 9:16 (aquí era ~14 px en 1080p, ilegible en celular) o si no hay un resultado real que cambiar.

### Pulso de señal que viaja por las aristas
- **Qué es:** sobre cada arista tenue del grafo corre un segmento corto brillante del color del nodo origen, de origen a destino, en bucle al tiempo de la música: el diagrama "está sonando" aunque nada más se mueva.
- **Visto en:** x-tinrab-899307 (t = 4–12 s y 31.5–41 s; a 4 fps el segmento está alternadamente junto al origen y junto al destino → recorrido ≈ 0.5 s = 1 tiempo a 120 BPM)
- **Receta HyperFrames/GSAP:** arista base `stroke-opacity:.35`; encima una copia con `stroke-dasharray: 40 L` y `stroke-dashoffset` animado de `L` a `-40` con `ease:'none'`, `duration: 60/BPM`, `repeat:-1` empezando en el downbeat; `filter: drop-shadow(0 0 6px var(--accent))`. Determinista: calcular `dashoffset = L - ((t - t0) % beat)/beat * (L+40)` por frame en vez de `repeat`.
- **Cuándo usarla:** diagramas de flujo, integraciones, pipelines (WhatsApp → asistente → CRM) que deben verse vivos. **Cuándo no:** más de ~15 aristas a la vez (se vuelve ruido) o cuando el flujo no tiene dirección.

### Re-ruteo en vivo con log de diff (+/−)
- **Qué es:** mientras el sistema corre, se inserta un nodo entre dos existentes: la arista recta source→output se dobla en curva que pasa por el nodo nuevo, y debajo aparece un log tipo diff (`+ node …`, `+ edge …` en verde, `- edge …` en rojo). Al quitarlo, la curva vuelve a recta y el nodo queda suelto y se apaga.
- **Visto en:** x-tinrab-899307 (t = 35.5–41.5 s; nodo suelto pasa a ~30 % de alfa hacia 40.7 s)
- **Receta HyperFrames/GSAP:** arista como `path` con un control `cy`; insertar = `tl.to(ctrl, {cy: nodeY, duration:0.3, ease:'power2.inOut', onUpdate: redraw})` + recolor de la arista al acento del nodo; log: 3–4 líneas que entran con `stagger:0.06`, `autoAlpha 0→1` en 0.1 s, prefijo `+` `#34d399` / `-` `#f43f5e`. Quitar = inverso y `autoAlpha → .3` del nodo en 0.4 s.
- **Cuándo usarla:** mostrar que un cambio se aplica "sin parar" (editar el flujo de un asistente en producción, agregar una regla, cambiar una integración). **Cuándo no:** si el producto no tiene un registro real de cambios: el diff tiene que ser verosímil o se ve HUD falso.

### UI real dentro del celular del personaje (pantalla rastreada)
- Qué es: la UI real de hackü vive dentro de la pantalla del celular que sostiene el personaje del metraje generado; sigue sus 4 esquinas en perspectiva y el pulgar queda delante.
- Visto en: técnica de compositores (tracking planar). Producción propia: `motion-studio-lab/03-pantalla-tracking` (27-dic-2026, **probada solo en clip sintético**).
- Receta HyperFrames: pantalla verde lisa en el prompt → esquinas por frame (OpenCV modo bordes, 0,54 px de error en la prueba; CoTracker3 por CPU si hay textura) → placa all-intra + occluder por chroma key (WebM con alfa) → capa con `matrix3d` según t, sangrado de 3 px, blur 0,7 px, reflejo que se desliza y grano común. Pasos en `motion-studio/references/pantalla-tracking.md`.
- Cuándo usarla: mostrar la prueba (respuesta del agente, pedido, puntaje) en el celular del personaje y no flotando delante; encadena con un push-in hasta que la UI llena el cuadro. Cuándo no: movimientos rápidos (no hay motion blur), celular de canto o fuera del cuadro.

### Producto que cae y se voltea (física horneada)
- Qué es: el producto (un celular) cae a la mesa, pega con el canto, da un micro-rebote y se asienta con la pantalla arriba mostrando la UI real; una etiqueta HTML queda pegada a un punto del objeto.
- Visto en: producción propia, `motion-studio-lab/04-3d-fisica/renders/three-physics-v4.mp4` (27-dic-2026). Variante 3D de «Golpe que voltea la píldora» (x-okswayam-058871).
- Receta: `motion-studio/templates/three-physics/`. Rapier con paso fijo de 1/60 s horneado a `poses.json`; la escena interpola `pose(t)` (lineal + slerp), cámara lenta `slowmo 0,55`, sombra VSM cuya penumbra crece con la altura más una sombra de contacto, y la captura real como textura. Píldora: hecho, toma `flip` de la plantilla. Píldora 5×11,5×2 cm con bisel de 0,9 cm, bola de 0,5 cm de radio en arco bajo (300 cm/s adelante, 45 cm/s arriba) con efecto de retroceso de −800 rad/s; la cara y el chip cambian cuando `up·y` cambia de signo. Prueba: `motion-studio-lab/07-3d-extra/renders/flip-v1.mp4`. Varios cuerpos: toma `pile` (`renders/pile-v2.mp4`).
- Cuándo usarla: cuando el plano vende la interfaz o el gesto («ya llegó», «cambió de estado»). Cuándo no: cuando vende el material (vidrio, metal, tela, líquido) → Blender.

## Lote dic-2026 (2) · Código de HeyGen, lanzamientos HyperFrames y carril 3D (28-dic-2026)
Fuente: `_research/2026-12-gaps-motion-studio.md §5`. Las recetas de `gh-heygen-hyperframes-launches` salen del CÓDIGO (Apache-2.0), con tiempos exactos; sus videos no los vimos.

### Zoom-through inverso (velocidad igualada)
- Qué es: lo contrario del zoom-through: la escena saliente se ENCOGE y se desenfoca, se corta en el pico del blur y la entrante llega más grande de lo normal y también se encoge hasta su tamaño. Las dos van en la misma dirección, así el ojo no ve el corte.
- Visto en: gh-heygen-hyperframes-launches (`claude-paper-launch/index.html`, costuras a 25,2 / 26,0 / 39,2 s y `outro.html` a 0,7 y 1,4 s). Variante hacia adelante en `texture-launch-video` (palabra que crece a 1,2 y la siguiente llega desde 0,75).
- Receta: saliente `scale 1→0.8` + `filter blur 0→20px` en 0,2 s `power3.in` y, por separado, `opacity 1→0.15` 0,2 s lineal; `set opacity 0` en el corte; entrante `set {opacity:.15, scale:1.25, blur:20px}` → `{1, 1, 0}` en 0,5 s `expo.out`. Opacidad siempre en un tween aparte (si va junto a la escala, salta).
- Cuándo: pasar entre dos estados "grandes" del mismo tema (respuesta → "pensando…" → resultado; palabra → palabra). Se puede encadenar 2–3 veces seguidas (el outro lo hace a 0,7 s de distancia). Cuándo no: si la escena B no tiene un elemento central grande que lea a 1,25×.

### Cursor que cruza el corte con la velocidad igualada
- Qué es: el cursor (o cualquier actor) sigue moviéndose a través de un corte duro entre dos composiciones sin frenar ni saltar.
- Visto en: gh-heygen-hyperframes-launches (`connector-morph.html` 6,4–6,7 s → `chat-response.html` 0–0,6 s).
- Receta: en los últimos 0,3 s de la escena A el actor recorre 1/3 del camino con `power2.in`; la escena B lo arranca en la misma posición exacta (`gsap.set` al inicio con los mismos %) y hace los 2/3 restantes con `power2.out` en el doble de tiempo. La curva `power2.in` + `power2.out` con reparto 1:2 deja la velocidad continua en el corte. El estado final de A y el inicial de B se arman idénticos al píxel (misma caja, sombra, peso) para que el corte no necesite fundido.
- Cuándo: demos de producto partidas en escenas (una composición por pantalla). Es lo que permite trabajar por escenas sin que se note.

### Tecleo humanizado determinista
- Qué es: tecleo que se siente humano (pausas en espacios y puntuación, más lento al inicio y al final) pero es función pura de t.
- Visto en: gh-heygen-hyperframes-launches (`chat-response.html`, `followup-type.html`).
- Receta: peso por carácter `w_i = (1 + 0.25·sin(2.7·i)) · (1.15 − 0.32·sin(π·i/N))`, `+0.7` después de espacio, `+0.9` después de coma o punto, `+0.5` antes del último; se normaliza para que el total sea `N·0.04 s` (≈25 car/s). Cada carácter se revela con `clip`/`width` medido UNA vez tras `document.fonts.ready` (+10 px al último). Caret `opacity` 0,5 s `repeat yoyo` con `steps(1)`. Nada de `Math.random` ni medir en cada frame.
- Cuándo: cualquier prompt o mensaje tecleado en pantalla. Mejora los tecleos lineales `floor((t−t0)·k)` del catálogo cuando el texto es una frase humana (no código).

### Ráfaga de texturas sobre una palabra
- Qué es: la misma palabra cambia de "material" (fondo, color, textura, posición) 6–7 veces en menos de un segundo y se queda en el último.
- Visto en: gh-heygen-hyperframes-launches (`texture-launch-video/index.html`, 1,47 s + 0,105·i; tres ráfagas en 22 s).
- Receta: los looks son datos (`{fill, bg, mask png, x, y, scale}`); en `t0 + i·0.105` un `set` apaga el anterior y enciende el siguiente (sin tween); el último se sostiene 0,35 s y sale con "cortar la curva" (`x:−220, blur 8px` 0,11 s `power3.in`). Texto con textura: `background-image: linear-gradient(tinte), url(textura.png)`, `background-blend-mode: multiply`, `background-clip: text`, `color: transparent`, `-webkit-text-stroke: 1px` del tono y `drop-shadow` del mismo tono.
- Cuándo: mostrar "muchas variantes de lo mismo" en 1 s (estilos, plantillas, idiomas de un mismo curso). Cuándo no: en hackü no cambia la tipografía de marca; la ráfaga va en colores/fondos de la paleta, no en serif itálicas.

### Transición por shader con un solo progreso
- Qué es: las dos escenas se capturan como textura y un shader las mezcla según un único número `p` que mueve el timeline; el efecto es tan determinista como un tween.
- Visto en: gh-heygen-hyperframes-launches: domain warp (`texture-launch-video`, 1,4 s `power2.inOut`), portal (`vfx-heygen-combined`, radio 0→0,72 en 7,59 s `power1.inOut` y →1,8 en 1,45 s `power3.in`), RGB split en 3 planos (zSplit 0→0,42 en 0,44 s, rotY por canal −1,42/−1,22/−1,02).
- Receta: capturar texto/escena a canvas 2D UNA vez (o `<canvas layoutsubtree>`), subir como `sampler2D`; uniform `u_progress` desde `onUpdate` de un tween sobre `{p:0}`; ruido con `hash/fbm` fijo (sin tiempo real); `preserveDrawingBuffer:true`. Domain warp: `warpDir=(q−.5)·.72`, borde `smoothstep(p−.16, p+.16, n)`, brillo de borde × `sin(π·p)`.
- Cuándo: 1 vez por pieza, en el cambio de capítulo. Pasa siempre `frame_gates.py determinism` (WebGL es donde más se rompe). Cuándo no: 🚫 hackü para el RGB split (lectura glitch/HUD); el portal solo si el borde va en colores de marca.

### El objeto atraviesa el titular (capa entre letras)
- Qué es: el producto (un celular) sube desde abajo y pasa POR DETRÁS de unas letras y por delante de otras del título 3D; el titular deja de ser cartel y se vuelve escenario.
- Visto en: x-hyperframes-hypereffects (t = 1.6–4.0 s; título de globos verdes, el celular termina centrado entre "Hyper" y "Effects").
- Receta: título partido en 2 capas (letras delanteras / traseras) con el objeto en medio por `z-index`; objeto `y:+110% → 0` en ~1 s `back.out(2–3)` (la medida da `back.out(3.0)` en 0,97 s pero tomada sobre cobertura de la ROI, poco fiable); las letras siguen un balanceo lento (rotación ±3°, 2 s `sine.inOut`). La UI real ya va encendida en la pantalla.
- Cuándo: primer plano de un lanzamiento con un título corto y un dispositivo. Cuándo no: titular de más de 2 palabras (no queda hueco para el objeto).

### Zoom-out por marcos anidados hasta un punto que se vuelve palabra
- Qué es: la escena queda dentro de un marco, ese marco dentro de otro… y el conjunto se encoge hasta un punto en negro; del punto nace la palabra siguiente.
- Visto en: x-hyperframes-hypereffects (t = 30.4–31.9 s: video → marco menta → marco con grilla → marco crema → líneas curvas tipo túnel → punto → "videos").
- Receta: 4–5 marcos concéntricos (cada uno `scale` = 0,6 del exterior) que aparecen hacia afuera cada 0,12 s; el grupo `scale 1→0.02` en ~1,1 s `power3.in` con `transformOrigin` en el centro; arcos SVG que se abren hacia los bordes durante el encogido; el punto final (8 px) dura 4 f y la palabra sale de él con `scale 0→1` 0,25 s `expo.out`.
- Cuándo: pasar del "qué hace" (demo) al "de dónde viene" (claim). Una vez. Familia de "Zoom-through" (al revés).

### Letras que caen con gravedad (salida de frase)
- Qué es: una frase sale letra por letra cayendo por una curva, como si se soltaran, y deja libre el centro para el objeto siguiente.
- Visto en: x-hyperframes-hypereffects (t = 35.3–36.4 s "went viral" cae sobre las tarjetas; 37.0–37.8 s "around the" cae mientras el ícono de YouTube se vuelve un globo).
- Receta: SplitText por carácter; desde la última letra hacia la primera, stagger 0,05 s; cada letra `y:+700, x:+(40..120), rotation 30..90°` en 0,6 s `power2.in` (caída), valores sembrados por índice; la frase que queda no se mueve.
- Cuándo: soltar una frase para dar paso a un objeto (frase → producto). Cuándo no: frases que se deban leer completas al salir.

### El ícono se vuelve el objeto de la escena siguiente
- Qué es: un ícono pequeño de la frase (logo de una red) se transforma en el objeto protagonista del plano siguiente (un globo terráqueo), que crece y lleva a la nueva escena.
- Visto en: x-hyperframes-hypereffects (t = 37.3–38.6 s, ícono de YouTube → globo → la app sobre la Tierra a 38,6 s).
- Receta: el ícono `scale 1→1.4` y cross-fade de 0,15 s al objeto nuevo en la misma posición y tamaño; el objeto sube al centro `y, scale 1→3` 0,6 s `power2.inOut`; luego zoom-through a él.
- Cuándo: "en todo el mundo / en todas partes". Afina "Relevo de objeto hacia la cámara".

### El metraje se vuelve el archivo que se sube
- Qué es: el plano de cine (la persona grabando) se encoge sin corte hasta ser la miniatura vertical que el cursor arrastra a la app: la historia y el producto son el mismo objeto.
- Visto en: x-hyperframes-autoedits (t = 7.2–8.1 s; medido: ancho 1287→387 px en 0,87 s `power2.out` con 2 % de overshoot, alto 940→673 px en 0,7 s `expo.out`; el recorte pasa de 16:9 a 9:16 mientras encoge).
- Receta: el `<video>` dentro de un marco con `overflow:hidden`; FLIP del marco a la ranura de la UI (`width/height/x/y` 0,85 s `power2.out`) con `object-fit: cover` para que el recorte cambie solo; el video interno se cambia al clip "subido" cuando el marco ya mide < 30 % (aquí ~7,8 s); el título de la app aparece arriba con fundido 0,25 s al final; el cursor entra 0,1 s después y ya lo sostiene.
- Cuándo: el puente entre el mundo generado (estilo cine) y la UI: la foto o video del caso real se vuelve la tarjeta de la app. ⭐ hackü. Cuándo no: si la UI real no tiene una ranura de ese tamaño (se ve inventado).

### Multiplicar la toma en grilla
- Qué es: una sola toma se parte en una grilla de 8 tomas distintas de la misma persona para decir "grabas mucho" sin texto.
- Visto en: x-hyperframes-autoedits (t = 3.2–4.1 s, grilla 2×4).
- Receta: grilla CSS de 2×4 con 8 `<video>` (o 8 tramos del mismo clip con `currentTime` distintos, función de t); entra en 1 frame sobre el corte de música; cada celda con 2 px de separación negra; dura ≤ 1 s.
- Cuándo: mostrar volumen o repetición (muchos turnos, muchas sedes, muchos intentos). Cuándo no: si las celdas son iguales: tiene que verse que son tomas diferentes.

### Personaje como cabezal de la línea de tiempo
- Qué es: la mascota de la IA salta sobre la línea de tiempo del producto como si fuera el cabezal; donde aterriza se marca un momento y aparece el verbo de lo que hace.
- Visto en: x-hyperframes-autoedits (t = 21.5–28 s; "Breaks down your footage" → "Chooses the best moments" → "Adds viral effects").
- Receta: tira de fotogramas + onda + chips de transcripción como capas fijas; la mascota hace saltos parabólicos (`x` lineal, `y` `power2.out` subida / `power2.in` bajada, ~0,3 s por salto, squash 1,15/0,85 al tocar); en cada aterrizaje el tramo se ilumina (borde verde 0,15 s) y la cámara sigue con retraso (`x` del grupo hacia la mascota, 0,4 s `power2.out`). Rótulo abajo-izquierda con la palabra clave en el color de marca.
- Cuándo: explicar los pasos que hace un agente sobre un material (revisa, elige, corrige). Con la bolita de la ü como personaje en hackü. Familia de "Objeto relevo".

### Alternar mundo ↔ hoja blanca del agente
- Qué es: el personaje pide algo en voz alta (mundo fotorreal) y se corta a una hoja blanca casi vacía donde el agente hace UN paso por vez con una línea de estado; luego se vuelve al mundo con la consecuencia.
- Visto en: x-higgsfield-meta-ads (9 bloques en 71 s; hojas en 9.7–17, 21.7–31.6, 34.8–37, 42.7–51.7 s).
- Receta: hoja `#f7f6f2` a sangre; cada paso = ícono + frase (~28 px), la segunda mitad en gris; entrada `y 10→0, blur 8→0` 0,3 s `power2.out`, brillo que recorre la frase (gradiente animado en `background-position`, 0,8 s lineal), salida fundido a blanco 0,25 s; 1 elemento visual por paso (grilla que se enfoca, tarjetas negras que se llenan). Corte duro de vuelta al mundo sobre una palabra del diálogo.
- Cuándo: demos de agentes (hackü crea el curso, lo envía, mide) dentro del estilo cine. Cuándo no: si la UI real tiene que leerse grande; ahí va la UI encima del mundo (técnica "Mundo generado + UI real encima").

### El anuncio vive en el mundo (prueba de alcance)
- Qué es: lo que generó la IA aparece en los celulares de desconocidos en lugares distintos (metro, banca, calle), con la pieza flotando junto a la persona que la mira.
- Visto en: x-higgsfield-meta-ads (t = 51.7–60.5 s, 4 planos de ~2 s).
- Receta: planos generados de personas mirando el celular (pantalla de espaldas o fuera de foco); a su lado, panel con el marco del post (cabecera con avatar y nombre de la marca) que entra `x:+40, opacity 0→1` 0,3 s `power2.out` y sigue al personaje con deriva lenta; cada plano ~2 s, misma posición del panel en todos.
- Cuándo: mostrar alcance real (muchos colaboradores tomando el curso en su celular, en planta, en ruta). ⭐ hackü. Cuándo no: si no hay cifra o caso que lo respalde (se ve como promesa).

### Tarjetas que mueren o escalan
- Qué es: varias tarjetas de resultado con su métrica; las débiles salen y la ganadora queda, crece y su cifra se actualiza.
- Visto en: x-higgsfield-meta-ads (t = 42.7–51.7 s: 3 tarjetas con gasto $100 y ROAS en chip de color; la ganadora pasa a $1000 / 236 %).
- Receta: tarjetas en fila con chip de métrica (rojo/amarillo/verde según el valor); las perdedoras `y:+30, opacity→0` 0,3 s `power2.in` con stagger 0,06; la ganadora FLIP al centro y `scale 1→1.6` 0,5 s `expo.out`; la cifra cambia de valor por sustitución (no cuenta hacia arriba).
- Cuándo: comparar opciones y mostrar la elegida (cursos con mejor finalización, mensajes con más respuesta). 🚫 hackü si la cifra se vuelve un número gigante que cuenta; con la tarjeta a tamaño de lectura y la cifra cambiada de golpe, sí.

### Parpadeo que esconde el empalme
- Qué es: en primera persona, el "ojo" se cierra 1–2 frames y al abrirse la escena ya es otra toma (otro encuadre, otro render, otra hora). El espectador lo lee como un parpadeo, no como corte.
- Visto en: x-rezait-blender-pov (t = 9.2, 21.4, 27.3, 51.1 s; en 27.3 s el frame del párpado es rojo-anaranjado porque mira al sol).
- Receta: capa negra a pantalla completa con máscara de párpado (dos elipses que se cierran desde arriba y abajo): cierre 3 f `power2.in`, 1–2 f negro (o `#3a1208` al 60 % si hay sol de frente), apertura 4 f `power2.out` con un poco de blur 4→0 px. El corte de la toma cae en el frame negro.
- Cuándo: unir 2–5 tomas generadas (o renders) de un mismo recorrido POV. Cuándo no: fuera de primera persona se lee como glitch.

### Cámara de primera persona creíble
- Qué es: la cámara se mueve como una cabeza: balanceo de paso, respiración en reposo, giros rápidos con blur, mirar los propios pies.
- Visto en: x-rezait-blender-pov (todo; giros con blur a 2.5, 14.9, 35.9 s; mira sus pies a 19–21 s).
- Receta (Three.js o metraje): lente ~18–20 mm; al caminar `y += 0.012·sin(2π·1.9·t)` y `roll ±0.6°` a medio paso; en reposo deriva con ruido sembrado de baja frecuencia (`fbm(t·0.3)`, ±0,4°); giros de cabeza 0,35–0,5 s `power2.inOut` con motion blur; horizonte nunca perfecto (roll base 1–2°). Todo función de t (ruido sembrado, no `Math.random`).
- Cuándo: "presentar el lugar" del caso real (la planta, la tienda, la sede) cuando no hay drone ni metraje. Cuándo no: con UI encima que se deba leer (el balanceo la ensucia).

### Despiece por estados con nombre
- Qué es: el producto 3D no explota de golpe: pasa por estados con nombre y en cada uno se abre UNA parte (la tapa, un brazo, la base), y vuelve a armarse antes del siguiente.
- Visto en: x-fokki-octopus-explode (8 estados en 25 s, uno cada ~2,5–3,5 s, rótulo naranja abajo-izquierda; HOLDING entre estados); x-nyxera-hummingbird y x-elvar-glass-octopus (mismo gesto).
- Receta (three-physics, cinemático): cada pieza tiene `explode_i ∈ [0,1]` y una dirección (normal del ensamble o tangente de su curva); `pos_i(t) = rest_i + dir_i · d_i · ease(explode_i(t))`, con `explode_i` subiendo en 0,6 s `power3.inOut`, sosteniendo ~1,2 s y bajando en 0,5 s; stagger 0,02–0,04 s por pieza dentro del sub-ensamble; la cámara se acerca a la parte abierta (0,8 s `sine.inOut`). El rótulo del estado cambia en el mismo frame en que empieza a abrirse.
- Cuándo: explicar de qué está hecho algo (los módulos de un programa, las partes de un equipo en una capacitación técnica). Cuándo no: 🚫 hackü con los paneles HUD alrededor; sí con un rótulo simple.
- Variante x-elvar-glass-octopus (misma plantilla, mismos tiempos): los estados son pestañas tipo píldora arriba que el cursor toca (la activa en el color de marca) y cada pieza abierta lleva un rótulo con punto y línea guía anclado proyectando un punto 3D por frame (igual que las etiquetas de three-physics). Cabeza de vidrio con `MeshPhysicalMaterial` (`transmission` alta, Fresnel) sobre un núcleo oscuro con luces emisivas: el vidrio se cree por el contraste, no por la refracción.

### Brazo que se desarma a lo largo de su curva
- Qué es: los segmentos de una pieza articulada se separan siguiendo la propia curva del brazo, como cuentas en un hilo, y vuelven a juntarse.
- Visto en: x-fokki-octopus-explode (t ≈ 9–11 s, "ARM R2 APART").
- Receta: el brazo es una `CatmullRomCurve3`; cada segmento `k` se ubica en `u_k = k/N`; al desarmar, `u_k' = u_k · (1 + s(t)·0.6)` (se estiran hacia la punta) y la curva se alarga extrapolando la tangente; orientación de cada segmento desde `getTangentAt(u)`; `s(t)` 0→1 en 0,7 s `power2.inOut`.
- Cuándo: listas, pasos o cadenas que se "separan" para mostrarse (pasos de un proceso). Familia de "Capas explotadas".

### Cámara lenta que revela la estructura
- Qué es: una parte que se mueve tan rápido que es un borrón (alas, hélice, ruleta) se frena de golpe y queda nítida mostrando cómo está hecha; luego vuelve a la velocidad.
- Visto en: x-nyxera-hummingbird (t = 1.8–3.0 s: alas de 48 aleteos/s como estela gris → "SLOW-MO" con nervaduras naranjas nítidas en ~0,3 s).
- Receta (Three.js, determinista): el borrón son 8–12 copias de la pieza rotadas en el rango del movimiento con opacidad 0,08–0,15 (no motion blur real); al frenar, las copias convergen al ángulo actual (`spread 1→0` en 0,3 s `power3.out`) y la pieza principal sube a opacidad 1; la velocidad del resto del mundo baja con `timeScale` 1→0,15 en el mismo tramo.
- Cuándo: mostrar lo que pasa "demasiado rápido para verse" (lo que el agente hace en segundos, una cadena de pasos automática). Cuándo no: si la pieza no tiene detalle que justifique la pausa.

### El lugar real recreado en 3D como set
- Qué es: el espacio real (cuarto, oficina, tienda) se modela en Three.js y todo el video ocurre ahí: los dispositivos del set muestran la UI real y la cámara se mueve entre ellos.
- Visto en: x-mengto-home-office-3d (todo; 11 encuadres del mismo cuarto en 24 s).
- Receta: set con primitivas y 3–5 fotos del lugar como referencia de color; luz direccional con sombras que atraviesa geometría (persiana, ventana) + 1 luz cálida puntual; DOF fuerte (bokeh) para esconder el detalle; pantallas = planos con la captura real como textura (como el celular de `templates/three-physics`); cámara horneada como curva por plano (dolly 0,5–1 m en 2–4 s `sine.inOut`). Un plano por frase de la VO.
- Cuándo: presentar el lugar del caso sin generar personas ni dron (la sede del cliente, el escritorio del líder). ⭐ hackü como alternativa a "Pin que cae sobre la aérea". Cuándo no: si el plano necesita personas (eso es metraje generado).

### Paso del tiempo con la luz de la ventana
- Qué es: el mismo plano quieto, mientras la sombra de la persiana se desplaza y un contador pequeño avanza ("Day 1 → Day 20"); se siente el tiempo perdido sin gráfico.
- Visto en: x-mengto-home-office-3d (t = 6.2–8.3 s, contador Day 1, 3, 7, 15, 20 arriba-izquierda; luego corte a noche).
- Receta: rotar la luz direccional (azimut 20–30°) en 2 s lineal para que las rayas barran el escritorio; contador mono chico que cambia por sustitución cada ~0,4 s; la palabra clave de la VO crece aparte ("weeks." a 3× del texto base, blur 8→0 en 0,25 s). Remata con corte a otra luz (noche) para el "ahora".
- Cuándo: antes/después de tiempo ("antes tardaba 3 semanas en armar la capacitación"). Familia de "De noche a la venta (cambio de luz como arco)".

### Atmósfera que salva el 3D (niebla + conos de luz + bloom + tonemapping)
- Qué es: la diferencia entre un 3D en código que parece cine y uno que parece PS2 es la capa de atmósfera, no la geometría.
- Visto en: x-0chob-supercar-models (A/B con el mismo prompt: la mitad de arriba con niebla, faros volumétricos, bloom y tonemapping; la de abajo sin nada de eso, con colores puros y humo opaco).
- Receta (Three.js, en este orden): `renderer.toneMapping = ACESFilmicToneMapping` y `outputColorSpace = SRGB`; `scene.fog = new FogExp2(color del cielo, 0.02–0.05)`; luces con sombra suave (VSM) y al menos un rebote de color (luz puntual del color del objeto pegada al piso); conos de luz como mallas de cono `additive` con gradiente de opacidad a lo largo; `UnrealBloomPass` (strength 0,6–1, threshold 0,8) para luces chicas; partículas (nieve, polvo) con semilla; grano común encima (el mismo del "Acabado único de película"). Prohibido: colores puros sin curva, humo/partículas opacas sin `depthWrite:false` y alfa suave.
- Cuándo: todo plano de `templates/three-physics` que quiera verse "real". Cuándo no: estilos planos deliberados (papel, infografía).

### Metáfora física en un mundo 3D con el texto en vallas
- Qué es: un argumento abstracto se cuenta con objetos de una ciudad (cinta transportadora, torre que se cae, tiendas con fila) y la frase de la VO aparece escrita en vallas y carteles del mismo mundo.
- Visto en: yt-hexmos-livereview-blender (0–12 s cinta de MRs → caja PRODUCTION con contador; 38–56 s torre INSPECTION → CONFIDENCE que se cae sin la base; 60–75 s dos tiendas).
- Receta (three-physics): set de cajas con texturas; vallas = planos con `CanvasTexture` del texto (mismo tipo de letra que la marca, render a 2× para que se lea); la caída de la torre y la cinta con Rapier horneado; la cámara se acerca a la valla cuando la VO la dice (0,8 s `sine.inOut`). Un objeto por frase.
- Cuándo: explicativos B2B donde la idea es una relación causal ("sin X se cae Y"). Cuándo no: si la metáfora necesita más de 2 s de explicación.

### Tres opciones como tres lugares
- Qué es: las tres alternativas que compara el guion son tres sitios del mismo mundo (tres obras) y la cámara los recorre; el resultado de cada una se ve en el edificio (derecho, torcido, terminado).
- Visto en: yt-hexmos-livereview-blender (75–110 s: SITE A "Human only", SITE B "Agent only", SITE C "Risk-aware review").
- Receta: tres sets en fila con el mismo encuadre y una placa con rótulo de sitio (color de marca); travelling lateral entre ellos (1 s `power2.inOut`); el estado del objeto lo dice todo (edificio torcido = falla). El ganador recibe el único acento de color.
- Cuándo: "opción A / B / la nuestra" en una venta. Familia de "Muro → un actor".

### Tres atmósferas de un mismo set
- Qué es: con la geometría fija, solo se cambian luz y aire para sacar 3 ánimos del mismo plano (luna fría con niebla fina, farol de sodio con lluvia, amanecer con bruma).
- Visto en: x-emberxbt-blender-course (Build 4, prompt "Push": "Keep the scene. Change only light and air"); en video, x-0chob-supercar-models muestra cuánto cambia un plano solo con atmósfera.
- Receta (three-physics o Blender): presets de `{color/dirección de luz principal, fog density, color de niebla, partículas, exposición}`; mismo encuadre y misma cámara; render de los 3 rotulados. En video sirve como transición: cross-fade de 0,6 s entre presets sobre el mismo plano = paso del tiempo.
- Cuándo: elegir el ánimo de un plano antes de producirlo, o mostrar "el mismo lugar en otro momento". Barato: la geometría no se toca.

### Lo supuesto se pinta de otro color
- Qué es: al reconstruir un lugar real desde fotos, todo lo que la IA tuvo que adivinar se pinta de un color de aviso (rosa) y se muestra junto a la foto desde el mismo ángulo, para que alguien que conoce el lugar corrija.
- Visto en: x-emberxbt-blender-course (Build 5, "A place that no longer exists"; flujo fotos → qué se ve de verdad → un tamaño conocido → plano → modelo con lo dudoso en rosa → foto y render lado a lado).
- Receta: antes de construir, lista "lo que se ve claro / lo que se adivina / un objeto de tamaño conocido para la escala"; material de aviso en las piezas adivinadas; cámara en la posición del fotógrafo; comparación lado a lado. En la versión final el rosa se reemplaza solo después de la corrección humana.
- Cuándo: recrear la sede o el local de un cliente en 3D (ver "El lugar real recreado en 3D como set") sin inventar; encaja con la regla de hackü de no afirmar nada que no esté verificado.

### Zona prohibida de la cara (keep-out)
- Qué es: en talking heads, ningún texto ni UI tapa la cara: lo que caería encima va detrás de la cabeza (con el recorte de persona) o se mueve solo.
- Visto en: idea de gh-vibha-claude-video-effects (regla de sus 56 efectos; no copiamos su código, licencia no comercial).
- Receta propia: detectar la caja de la cara por frame (cualquier detector de caras, a 5 fps e interpolado) → rectángulo inflado 15 %; antes del render, en un still a mitad de cada efecto, medir la intersección de cada capa con la caja: > 0 → mover la capa (`y` hacia arriba o al lado) o mandarla detrás del recorte (`recorte-persona.md`). Gate numérico: 0 px de intersección en todos los stills.
- Cuándo: todo Modo D y todo plano con persona recortada. Es un gate, no un efecto.

### Los silencios colapsan en la onda
- Qué es: un panel con la onda de la voz; los tramos de silencio se marcan en rojo punteado y se cierran hasta que solo queda lo hablado: muestra "cortamos las pausas" sin explicar.
- Visto en: idea de gh-vibha-claude-video-effects ("wave-trim"); la receta es nuestra.
- Receta: onda real del audio (picos precalculados a 60 por segundo); silencios por energía (los mismos del proceso de tiempos muertos); cada silencio `width → 0` en 0,4 s `power3.inOut` con stagger 0,08 desde los bordes hacia el centro; la onda restante se junta sin huecos. Rótulo con la duración antes → después, medida.
- Cuándo: demos de edición automática, "el agente limpia la grabación". ⭐ para videos de hackü sobre microaprendizaje grabado.

### Instrucciones que salen impresas como recibo
- Qué es: lo que la persona pide se imprime línea por línea en un ticket de papel que sale de una ranura, como un pedido que entra a cocina.
- Visto en: idea de gh-vibha-claude-video-effects ("the-bill"); la receta es nuestra. Pariente de "La elección colapsa en un recibo".
- Receta: ticket blanco con borde dentado (máscara SVG), mono, `y` sube por pasos de un renglón (`steps` cada 0,12 s) con una ranura oscura que lo recorta abajo; cada línea entra con el paso; al final un ✓ o total. Sombra suave, leve curvatura (`rotateX 6°`).
- Cuándo: mostrar el pedido que recibe el agente (brief del curso, tareas). Cuándo no: más de 6 líneas (deja de leerse).

## R · Demo de feature hackü con voz clonada (hacku-whatsapp-util, 28-dic-2026)

### Navegador inclinado que aterriza
- Qué es: el video abre con la ventana del navegador inclinada en 3D (rotateX ~15°, rotateY ~−18°, más chica) que cae plana y centrada mientras la página termina de cargar.
- Visto en: hacku-whatsapp-util (0–0,8 s; arranca en vuelo).
- Receta: padre con `perspective: 1800px`; ventana `fromTo {rotationX:15, rotationY:-18, scale:.82, y:-40}` → `{0,0,1,0}` en 0,8 s con `Motion.springEase` default (o expo.out); filas de la tabla con stagger .05 desde 0,5 s. Que el frame 0 ya muestre algo legible (titular o dolor): la referencia empieza a mitad del gesto y sin gancho.
- Cuándo: primer plano de una demo de UI en 16:9. Una vez por pieza.

### Plano secuencia de UI guiado por la voz
- Qué es: toda la demo es un solo plano: la cámara viaja dentro de la UI real hacia el control que nombra la voz (tabla → fila → formulario → opción → modal), sin cortes.
- Visto en: hacku-whatsapp-util (0–47 s, 7 zonas, escala 1×→~1,9×).
- Receta: una lista de keyframes de cámara `{t, x, y, scale}` sacada de las palabras ancla de la VO (whisper/ElevenLabs with-timestamps), llegada 0,2–0,4 s antes de la palabra; sine.inOut 0,8–1,2 s. Entre pantallas distintas: empuje o corte duro, **nunca fundido con la cámara en movimiento** (en la referencia, 39,4–39,8 s deja dos pantallas fantasma).
- Cuándo: explicar un flujo de 3–6 pasos en < 60 s. Cuándo no: si hay que mostrar más de 7 pantallas (mejor cortes con "Zoom de lectura").

### Sello "Datos de ejemplo"
- Qué es: rótulo gris pequeño fijo abajo a la derecha durante toda la parte de UI.
- Visto en: hacku-whatsapp-util (0–47 s).
- Receta: 12–14 px a 1080p, gris al 55 %, fuera de la zona del subtítulo; desaparece con la UI.
- Cuándo: siempre que la UI muestre cifras, nombres o teléfonos de demo (evita que se lean como datos reales; encaja con la regla de solo cifras verificables).

