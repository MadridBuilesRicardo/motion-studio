# Ficha · x-davidsutton-claude-duet

- **Fuente:** David Sutton en X — "Claude Duet: now with Claude Code sessions. Check what's running, approve…" (MP4 local entregado por el usuario)
- **Duración / formato:** 29.9 s · 1080×1920 vertical @ 60 fps · -14.9 LUFS integrado
- **Cortes detectados:** 0 (un solo plano continuo de 29.9 s; todo ocurre dentro del mismo lienzo)
- **Ingerido:** carpeta con frames/, contact.jpg, beats.json (strips/ y cuts/ vacíos porque no hay cortes; tiras densas hechas a mano en 3.6, 5.6, 6.6, 10.6, 16.6, 18.8, 19.8, 24.6, 25.6 s)
- **Elegida por el usuario como ejemplo de video de producto "NO AI slop".**

## En una línea
Demo de producto en un único plano: un teléfono con la UI real de la app en el centro de un lienzo crema, una frase serif corta debajo que cambia con cada acción y una mascota de píxeles que reacciona; el ritmo lo marcan los toques del dedo, no los cortes. Se ve de alto nivel porque no esconde nada: el producto hace cosas concretas, legibles y verosímiles, y todo lo demás calla.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Cero cortes. Cambia la frase cada 2–4 s (0, 2, 4, 7.5, 9.5, 11.5, 21, 27 s). La acción dentro del teléfono es la que da el pulso: toque → resultado en < 0.5 s. Respira dos veces: 15–20 s (sin frase, solo la mascota y la UI trabajando) y 27–30 s (cierre en silencio). |
| Transiciones | Sin cortes: (1) crossfade de texto por opacidad gris→negro ~0.3 s en el mismo lugar (3.8–4.1 s, 10.9–11.3 s); (2) el botón se convierte en el menú: lista de sesiones que brota escalonada desde el botón inferior derecho con el fondo del chat desenfocado (4.5–5.2 s); (3) entrar en una sesión = la pantalla del chat reemplaza la lista dentro del mismo marco (~11.3 s); (4) cambio de sesión por fundido rápido de la pantalla (~20.3 s); (5) salida: el teléfono se borra de abajo hacia arriba con una máscara suave (26.2–26.6 s) y queda el lienzo vacío para el end card. |
| Cámara | Cámara fija casi todo el tiempo. Un único push-in lento sobre el teléfono entre 5.5 y 7.5 s (≈ +35 % de escala, ease-in-out largo) cuando la lista de sesiones necesita leerse; luego vuelve a encuadre de teléfono completo para el chat (≥ 11 s). Nada de rotaciones 3D, nada de inclinación del dispositivo, nada de parallax. |
| Easing / física | Toques: anillo coral que crece y se desvanece en ~0.25 s; long-press = arco de progreso que da la vuelta al botón (~0.5 s, 3.9–4.4 s) antes de abrir la lista. Lista: ítems con stagger ~40 ms, escala desde el botón, overshoot mínimo. Selector por arrastre: punto coral con "goma elástica" (línea) unida al botón; el resaltado salta de fila en fila sin interpolar (10.6–11.2 s). Mensajes del chat entran con fade+subida de pocos px, indicador "•••" antes de cada respuesta. |
| Tipografía | Frase: serif de texto tipo Tiempos/Copernicus, ~64 px a 1080 de ancho, negro cálido (#141413 aprox.), sentence case y siempre con punto final ("Check what's running."). Tres palabras por frase de media. End card: la misma serif a ~210 px en dos líneas, interlineado apretado. UI: sans de sistema pequeña (la real de la app), mono para el comando git. No hay títulos animados letra a letra, ni kinetic type, ni gradientes en el texto. |
| Composición | Teléfono centrado ocupando ~60 % del alto (y ~95 % del ancho durante el push-in); frase centrada debajo a ~78 % del alto; mascota centrada debajo de la frase. Mucho aire crema arriba y abajo. Una sola zona de atención por momento. |
| Color / textura | Lienzo #F0F0E6 plano (sin grano, sin viñeta, sin gradiente). Pantalla del teléfono #F2F7F1. Un solo acento: coral/terracota (burbujas del usuario, botón, anillos de toque, mascota). Verde/rojo solo en los chips de diff "+2 −2". Sombras muy suaves del marco del teléfono. Desenfoque solo funcional (fondo del chat tras abrir la lista). |
| Sonido | Solo música, sin voz en off (perfil espectral estable toda la pieza, sin modulación silábica; no hay SFX reconocibles por encima de la mezcla). Pista instrumental ~128.7 BPM: 0–3 s intro filtrada sin graves (-25 dB RMS, casi nada <150 Hz); entra el bajo a ~3 s justo antes del primer long-press (energía estable -15 dB hasta 26 s); pequeña bajada 21–23 s ("Send updates"); la música cae a ~26.5 s con el borrado del teléfono y el end card queda casi en silencio (-32 → -74 dB). |

## Planos (lista) — un solo plano, segmentado por estados
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.0–2.0 | Teléfono completo, home del chat ("Morning, Kai. CI on main is green…"); frase "Claude Code sessions." + mascota con audífonos | Plano fijo de establecimiento con UI real | Crossfade de frase |
| 2 | 2.0–3.8 | Igual; frase "Now in Claude Duet."; aparece el botón coral abajo a la derecha | Anuncio sin efecto, solo copy | Crossfade de frase a gris→negro |
| 3 | 3.8–4.5 | Long-press en el botón: arco de progreso alrededor; "Check what's running." | Long-press visible (arco) = causa | El botón despliega la lista |
| 4 | 4.5–7.5 | Lista de 6 sesiones brota del botón, chat detrás desenfocado; push-in lento sobre la lista | Menú que brota desde el gesto + push-in de lectura | Crossfade de frase |
| 5 | 7.5–9.5 | "On your Mac." — se resaltan sesiones en "Kai's MacBook Pro" | Selector por arrastre con goma elástica | Crossfade de frase |
| 6 | 9.5–11.3 | "Or in the cloud." — el resaltado salta a "Speed up search · Cloud" y luego a "Fix the login loop" | Mismo selector; resaltado salta sin tween | Soltar = entrar en la sesión |
| 7 | 11.3–15.0 | Chat de la sesión: bug, diagnóstico, "+2 −2", "214 tests pass", tarjeta "Run a command" con git push y botones Decline / Allow once; "Approve changes." | Chat real que se escribe solo + tarjeta de permiso | Toque en "Allow once" |
| 8 | 15.0–20.0 | Sin frase: "Pushing fix/login-loop", "Allowed", "Pushed. PR #482 is open"; la mascota camina, salta y suelta confeti | Respiro narrativo: la mascota cuenta la emoción, no el copy | Fundido de pantalla a otra sesión |
| 9 | 20.3–26.2 | Sesión "Speed up search · Claude's own computer": diagnóstico, "Do both", "1.9 s → 140 ms"; toque en el input, se escribe "Actually, skip the cache", se envía, el agente responde "On it…"; "Send updates." | Tipeo en vivo con anillo de toque; cambio de rumbo a mitad de tarea | Borrado del teléfono de abajo hacia arriba |
| 10 | 26.6–29.9 | Lienzo vacío → "All from your phone." gigante en serif, mascota con lentes de sol pixelados, logo + nombre de la app | End card tipográfico, música corta | Fin (silencio) |

## Técnicas reutilizables → TECHNIQUES.md
(Ver reporte; el consolidado lo hace otro proceso.)
1. Plano único con teléfono anclado y frase-subtítulo que cambia por acción.
2. Long-press visible que despliega un menú desde el punto de contacto.
3. Selector por arrastre con goma elástica.
4. Respiro sin texto con personaje-termómetro.
5. Borrado del dispositivo + end card tipográfico con caída de música.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Verdad del producto antes que efecto.** Cada segundo muestra una acción concreta con un resultado legible (PR #482, 214 tests, 1.9 s → 140 ms). Medida: ≥ 1 resultado concreto y legible a 1080 de ancho por cada frase.
- **Una sola cosa a la vez.** Frase de 2–4 palabras + un solo foco en la UI. Medida: nunca más de una zona animada simultánea fuera de la mascota.
- **Causa → efecto visible.** Todo cambio de estado lo provoca un toque mostrado (anillo, arco, arrastre). Medida: 0 cambios de pantalla sin gesto previo.
- **Cámara quieta.** Un solo push-in en 30 s y justificado por legibilidad. Medida: ≤ 1 movimiento de cámara por cada 15 s.
- **Paleta disciplinada.** Crema + negro cálido + un acento. Medida: 1 color de acento, 0 gradientes, 0 brillos.
- **Ritmo con respiros.** Dos tramos sin copy (15–20 s, 27–30 s). Medida: ≥ 1 tramo ≥ 3 s sin texto nuevo.

## Por qué NO se ve como AI slop (decisiones concretas)
1. **UI real y específica, no ilustración genérica.** Nombres de máquinas ("Kai's MacBook Pro", "Claude's own computer"), tiempos relativos ("38 min. ago"), comando git real, diff "+2 −2", métrica "1.9 s → 140 ms". El slop usa dashboards inventados con números redondos y gráficos que suben.
2. **Tipografía con criterio editorial.** Serif de texto (no Inter/Montserrat en negrita gigante), sentence case con punto final, tono de conversación ("Or in the cloud."). Nada de MAYÚSCULAS con tracking, ni palabras resaltadas con gradiente.
3. **Color plano y cálido.** Lienzo crema liso y un acento. Sin gradientes violeta-azul, sin glow, sin glassmorphism, sin partículas, sin grano de "cine" pegado.
4. **Cámara casi inmóvil.** Sin teléfonos flotando en 3D, sin órbitas, sin dolly-zoom ni whip pans gratuitos. El único push-in existe para leer.
5. **Microinteracciones de producto, no transiciones de plantilla.** Long-press con arco, menú que brota del dedo, goma elástica del selector, "•••" de escritura, tipeo letra a letra en el input. Son los gestos que el usuario realmente hará.
6. **Sin personas de stock ni avatares IA.** La emoción la pone una mascota de píxeles de 8 bits, deliberadamente low-fi, que reacciona a eventos del producto (confeti cuando se abre el PR, lentes de sol en el cierre). Lo low-fi intencional es lo opuesto al render hiperrealista.
7. **Copy mínimo y verbal.** Frases de 2–4 palabras que nombran la acción ("Approve changes.", "Send updates."). Sin claims vacíos ("Revolutionize your workflow"), sin superlativos.
8. **Sonido sin locutor sintético.** Solo música con una entrada de bajo a 3 s y un corte limpio al final. Ni voz TTS ni whooshes en cada transición.
9. **Silencio y aire.** 50 % del cuadro es lienzo vacío; el cierre se sostiene 3 s casi en silencio.
