# Ficha · x-morse-colorful

- **Fuente:** https://x.com/__morse/status/2103485566570369333
- **Duración / formato:** 15.4 s · 720x720 @ 60.0fps
- **Cortes detectados:** 0 (plano medio 15.42 s)
- **Ingerido:** carpeta con frames/, cuts/, strips/ (densos, 12 fps × 1 s, hechos a mano), contact.jpg, beats.json
- **Cómo se hizo (según el autor):** Opus 5.5 en un solo intento; todo en un `index.html` con una función `seek(t)`, renderizado frame a frame con Playwright headless + ffmpeg. Es la versión "más colorida" del mismo prompt de showreel.

## En una línea
Un carrusel de 10 microcomponentes de UI (reacciones, estrellas, stepper, calendario, color picker, pricing, progreso, check, avatares, notificaciones) que se encadenan sin cortes: cada clic del cursor dispara un **iris de color** que inunda el fondo con un tono saturado nuevo y, al mismo tiempo, **transforma el contenedor** en el siguiente componente. Se ve de alto nivel porque el cambio de escena es la propia interacción (el clic), la paleta cambia en cada estado sin perder coherencia y el cierre vuelve exactamente al inicio.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 0 cortes; 124.8 BPM (periodo 0.481 s). Un cambio de estado cada ~1.44 s = **3 beats** (hits en 1.45, 2.86, 4.30, 8.42, 9.97/10.33, 11.53, 14.65 coinciden con los iris). Cada estado: ~0.25 s de entrada, ~0.9 s de interacción, ~0.3 s de salida. Excepciones intencionales: calendario (3.9–5.3 s, más largo porque selecciona un rango) y el doble relevo rápido progreso→check→avatares (10.1 y 10.6 s) que acelera antes del final. |
| Transiciones | (1) **Iris de color desde el clic**: un círculo pequeño del color nuevo aparece bajo el cursor, crece con borde muy difuminado (feather ~30–40 px) hasta cubrir todo el cuadro en ~0.35 s (≈ 20 frames). (2) **Morph del contenedor** simultáneo: la misma tarjeta blanca/oscura cambia ancho, alto y radio (pill 5 emojis → pill estrellas → pill stepper → tarjeta calendario → tarjeta picker → tarjeta pricing → círculo progreso → círculo check → pill avatares → tarjeta notificación → pill emojis). El skin interno del contenedor también cambia con un iris propio (se ve la media luna oscura "comiendo" el blanco en 1.1 s, 7.6 s, 8.7 s, 12.2 s). (3) El contenido nuevo entra **desenfocado** (blur ~8 px → 0 en ~0.2 s) y el viejo sale igual. (4) Excepción calendario→picker (5.3 s): crossfade con blur sin cambio de fondo; el fondo cambia después *mediante* el picker. |
| Cámara | Fija (cuadrado 720, centrado). Toda la vida está en el componente, el cursor y el iris. Leve respiración de escala del contenedor en el morph (sube ~3–5 % y asienta). |
| Easing / física | Morph del contenedor con spring suave: leve overshoot de tamaño (~3 %) y asentado en ~8–10 frames a 60 fps. Micro-interacciones con pop: estrella al marcarse escala ~1.3 → 1 (se ven dos tamaños en el mismo frame), emoji hover escala ~1.25, avatares entran con stagger ~0.08 s y scale-from-0 con overshoot, "+3" al final. Números con roll vertical y blur (stepper 2→3→4; progreso 5 %→98 % con dígitos rodando; hex del picker cambiando carácter a carácter). Segmented control Monthly/Yearly con **motion blur visible** en el pill (7.6–7.9 s, render por subframes). Cursor con trayectorias curvas ease-in-out y clic marcado por un pequeño scale-down. |
| Tipografía | Grotesca geométrica tipo Inter / "Inter Display": precio "$24"/"$19" extra bold grande con "/ month" regular pequeño; "52%" bold con "uploading" diminuto debajo; hex en monoespaciada-ish ("#2450FF"); etiquetas "Monthly/Yearly" semibold; notificaciones con título semibold + subtítulo gris. Jerarquía fuerte de 2 niveles por componente, nunca más. |
| Composición | Un solo componente centrado ocupando ~25–55 % del ancho; mucho aire. Fondo con dos formas decorativas grandes y tonales (arco/anillo arriba-izq, punto arriba-der, blob redondeado abajo-der) que se recolorean con el fondo (mismo tono, +/− luminosidad) y dan profundidad sin distraer. Sombras suaves y difusas bajo cada tarjeta (elevación clara). El stack de notificaciones usa tarjetas apiladas detrás (offset y ~6 px, escala 0.96) que se despliegan en lista y se vuelven a colapsar (13.0–13.9 s). |
| Color / textura | Cada estado tiene su fondo saturado: rosa #FF4FA0 → violeta #7B4DFF → cian #22CCE8 → azul #2450FF → (picker barre verde #24FF66 → lima → amarillo → naranja #FF7B24) → verde #17C27D → amarillo #FFD23F → rojo-naranja #FF5A36 → rosa. Componentes en blanco o en navy muy oscuro (#16122E) con acentos lima (#C8F53B), rosa y violeta. El iris tiene borde suave y se ve un halo de color intermedio. Sin grano; motion blur por subframes en los movimientos rápidos. |
| Sonido | Pista electrónica ~125 BPM; los iris caen en hits cada 3 beats; los clics del cursor van sobre beats. |

## Planos (lista)
Una sola toma fija; se listan **estados**.
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.00–1.05 | Barra de reacciones (5 emojis) en fondo rosa; cursor hace hover y clic en 🔥 (se marca con círculo rosa) | Hover scale; selección con fondo circular | Iris violeta desde el clic + skin oscuro invade la pill |
| 2 | 1.05–2.45 | Pill navy con 5 estrellas; se llenan 1→5 en amarillo con pop | Stagger + scale pop 1.3→1 | Iris cian + skin naranja desde el clic en la 5.ª estrella |
| 3 | 2.45–3.85 | Stepper naranja "2 guests" → 3 → 4 con clics en "+" | Roll de número con blur | Iris azul; la pill crece a tarjeta (morph) |
| 4 | 3.85–5.30 | Calendario "June 2026": clic en 16, arrastre y rango 16–20 relleno rosa | Relleno de rango progresivo | Crossfade con blur a tarjeta picker (mismo fondo azul) |
| 5 | 5.30–7.30 | Color picker "Canvas color #2450FF"; el cursor arrastra el hue y **el fondo del video cambia en vivo** azul→cian→verde→amarillo→naranja #FF7B24 | Control diegético: el valor del componente es el color de fondo | Iris del skin navy dentro de la tarjeta (fondo se queda naranja) |
| 6 | 7.30–8.60 | Tarjeta pricing: Monthly $24 → clic en Yearly −20 % → $19; clic en "Upgrade to Pro" | Segmented control con motion blur; roll de precio | Iris verde desde el botón + morph a círculo |
| 7 | 8.60–10.10 | Anillo de progreso 5 %→98 % "uploading" | Stroke-dashoffset + contador | Iris violeta dentro del círculo |
| 8 | 10.10–10.60 | Círculo violeta con check | Check dibujado; estado de éxito breve | Iris amarillo + morph a pill navy |
| 9 | 10.60–12.00 | Pill de avatares MA, JO, KE, LU, +3; hover los separa | Stagger de entrada; expansión en hover | Iris rojo-naranja + skin blanco |
| 10 | 12.00–14.40 | Notificación "You're on Pro" con stack detrás → se despliega lista (Maya invited you / You're on Pro / Dates saved) → colapsa con "Maya invited you" arriba | Stack expand/collapse con blur | Iris rosa desde el cursor |
| 11 | 14.40–15.42 | Vuelve la barra de reacciones en rosa, hover recorre 👍 ❤️ 😂 | Estado inicial | Loop al frame 0 (SSIM primero-último = 0.992) |

## Cómo se logra la continuidad sin cortes
1. **El clic es la transición.** Cada cambio de estado nace exactamente donde el cursor hace clic: el iris de color sale de ese punto. El espectador lee causa → efecto, no "corte".
2. **Un solo contenedor que muta.** Nunca desaparece la tarjeta: cambia ancho/alto/border-radius con spring (pill ↔ tarjeta ↔ círculo) y su skin (blanco ↔ navy ↔ naranja ↔ violeta) se reemplaza con un segundo iris interno sincronizado con el del fondo. El ojo sigue la misma silueta de principio a fin.
3. **Doble iris coordinado.** Iris del fondo (grande, borde muy suave) + iris del contenedor (recortado por la tarjeta, borde más nítido) comparten origen y arrancan en el mismo frame; el del contenedor termina antes (~0.2 s) y el del fondo después (~0.35 s), así el componente queda listo mientras el color aún termina de llenar.
4. **Blur como pegamento.** El contenido saliente se desenfoca y el entrante llega desenfocado y se enfoca; así nunca se ven dos layouts nítidos a la vez.
5. **Transición diegética.** En el color picker (5.3–7.3 s) no hay iris: el propio control cambia el fondo al arrastrar el hue, y deja el fondo naranja listo para el pricing. La "transición" es la interacción.
6. **Decoración tonal persistente.** Las formas del fondo (anillo, punto, blob) no se mueven y se recolorean con cada fondo: son un ancla espacial constante que hace sentir "misma escena, nuevo color".
7. **Loop cerrado.** El último estado es el primero (reacciones en rosa), con el cursor en la misma zona.

## Técnicas reutilizables → TECHNIQUES.md
- **Iris de color desde el clic (doble iris)** — `clip-path: circle(r at x y)` animado en el fondo nuevo + otro en el skin del contenedor, con feather vía `filter: blur()` en una capa-máscara o `mask-image: radial-gradient`.
- **El control es la transición (diegético)** — ligar una propiedad global (color de fondo) al valor animado de un componente (hue del picker), con `onUpdate`.
- **Contenido que entra desenfocado** — `filter: blur(8px) → 0`, `opacity 0 → 1`, 0.2 s `power2.out`, solapado con la salida del anterior.
- **Stack que se despliega y colapsa** — tarjetas absolutas con `y: i*6, scale: 1 - i*0.04` ↔ `y: i*(h+gap), scale: 1`, stagger 0.05.
- Reusa del catálogo: **Una forma que nunca corta (UI morph)**, **Desenfoque de movimiento por subframes**, **Indicador que se estira**.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Cadencia métrica**: cambios de estado cada 3 beats exactos (±2 frames); medible cruzando los frames de inicio de iris con `beats.json`.
- **Causalidad visible**: 100 % de los cambios de estado originados en la posición del cursor (checklist: coordenada del clic = centro del iris).
- **Continuidad de silueta**: el contenedor existe en el 100 % de los frames (nunca opacidad 0); medible con una máscara de la tarjeta.
- **Color con sistema**: 9 fondos saturados distintos, todos con el mismo valor/luminosidad aproximado y decoración tonal derivada (mismo hue, ±8–10 % L); se ve "más colorido" sin volverse caótico.
- **Micro-interacciones completas**: cada componente muestra hover, clic y cambio de valor real (no solo aparece); ≥ 2 micro-animaciones por estado.
- **Motion blur por subframes** en movimientos rápidos (segmented control, stack) y **loop perfecto** (SSIM 0.992).
- **Reproducible**: todo en un HTML con `seek(t)` determinista; es exactamente el patrón de HyperFrames (timeline pausada + captura frame a frame).
