# Ficha · hacku-lanzamiento-cine-reels — EL LISTÓN (nov-2026)

- **Fuente:** `asset/Lanzamiento cine · Reels 9_16.mp4` · hecho por el CTO en Palmier (editor con agente) · proyecto completo desarmado en `../_palmier/` (chat, EDL, prompts de cada generación)
- **Duración / formato:** 68,3 s · 1080×1920 @ 30 fps · −16,2 LUFS integrado
- **Cortes:** 32 detectados (plano medio 2,07 s; en la intro 0,3–1 s, en el chat un plano continuo de 24 s)
- **Producto:** hackü Agentes (agente de ventas por WhatsApp para negocios pequeños) · caso real "Los Combos de Erick", Santa Fe de Antioquia

## En una línea
Comercial de cine: metraje **fotorreal generado con IA** (Seedance 2.5 / Kling v4 / Runway Aleph) como mundo, con la **UI real del producto superpuesta** encima de ese mundo, titulares enormes de 2–4 palabras, sonido diseñado plano a plano y un arco problema → producto → prueba con cifras → logo con jingle. Ya no es motion graphics sobre fondo plano: es **un spot con personas, luz y lugar**, y el motion es la capa de producto.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Arco | 0–12 s dolor en cocina (hora pico, 7 clientes, mensajes sin respuesta, cocinero "explota") → 12,4 apagado CRT → 12,6–23,6 producto en negro (logo, crear agente, "leyendo tu negocio" con fuentes WhatsApp/Google/Facebook) → 23,6–30 **lugar real** (aérea de Santa Fe con pin 📍, fachada real "CASO REAL / Los Combos de Erick") → 30–54 cliente de noche pidiendo por WhatsApp en un plano continuo con el chat superpuesto (catálogo, pedido, domicilio, pago QR, banco) → 54–61,8 resultados (local cerrado de madrugada "Pedidos en la app.", cocinero tranquilo "Entregas más rápidas.", combo hero "$1.097.000 en 36 pedidos por WhatsApp. En 2 días.") → 61,8–68,3 logo con la ü animada estilo Pixar + jingle + CTA en barra de navegador tecleada |
| Ritmo | Intro: montaje en ráfaga 0,33 s por plano en 7,7–9,0 s (aceite → cocina → manos → celular) sobre música de tensión que **se corta en seco** a los 9 s; gag de 3 s; luego respira. Chat: 1 burbuja cada 0,6–2,5 s, cada una con pop. Resultados: 1,5–4 s por tarjeta |
| Transiciones | Apagado de TV CRT (blanco → línea horizontal → punto → negro, 0,4 s, con SFX de TV vieja) para pasar del mundo al producto; punto que se abre en grilla de puntos + glow → logo; aérea que cae (zoom) sobre un pin que entra grande y desenfocado y aterriza nítido; cortes secos entre planos de cine; negro antes del logo |
| Cámara | Todo el movimiento de cámara está **dentro del metraje generado** (crash zoom, whip pan, dolly, drone, 360 alrededor del cocinero). Encima solo push/escala suave en la capa de UI y en la aérea |
| Easing / física | UI: burbujas con keyframes por frame (entran desde abajo con aceleración ~10 frames y asientan), ü con rebote caricaturesco; texto con `punchIn` / `blurIn` / `typewriter` |
| Tipografía | Helvetica Neue Bold blanca, centrada, tracking 10, sombra 24 px 60 %; titulares 88–120 pt en 2–3 líneas cortas ("La misma / hora."), sobretítulo espaciado en versalitas ("MIÉRCOLES · HORA PICO", "CASO REAL", "ANTIOQUIA · COLOMBIA"); cifra hero en violeta con glow; acento de una palabra en rojo ("que **se va**.") |
| Composición | 9:16 recompuesto (no recortado): titular en el tercio medio, burbujas en el centro sobre el rostro desenfocado del personaje (blur 45 px al fondo cuando la UI manda), safe area respetada |
| Color / textura | **Acabado común a todo el metraje:** grano 0,35 tamaño 1,6 + viñeta 0,55 (feather 0,6) + glow suave (0,25, radio 30, cálido). Intro tungsteno naranja/rojo; noche azul-teal con luz de pantalla; madrugada azul frío; producto en negro carbón. Corrección de color generativa (Runway Aleph) para la fachada real "golden hour" |
| Sonido | Pistas generadas por plano: música de tensión latina con silencio total al segundo 9 → música "Apple confiada" 100 BPM para el producto → jingle cantado "jackiú" + TTS en el logo. SFX diseñados para cada evento: aceite, cascada de notificaciones, olla de presión, TV apagando, encendido tech, pop por burbuja, tap por toque, pago exitoso, caja registradora en la cifra, teclado mecánico seco en lo tecleado |

## Planos
| # | t | Qué se ve | Técnica | Salida |
|---|---|---|---|---|
| 1 | 0–3 | Cocinero solo con fuego, "MIÉRCOLES · HORA PICO / 1:00 p. m." | metraje IA + titular sobre el plano | corte |
| 2 | 3–7,7 | Macro aceite / canasta / celular vibrando; titulares que cambian cada 1 s; burbujas de chat (b1–b8) lloviendo por todo el cuadro | titular por plano + lluvia de notificaciones | ráfaga |
| 3 | 7,7–9 | Montaje 0,33 s de los 4 planos, "es un pedido que se va." | ráfaga de recuerdo | silencio seco |
| 4 | 9–12 | Cocinero con vapor saliendo de las orejas (Kling, gag) | humor de personaje | apagado CRT |
| 5 | 12,4–15 | Punto → grilla de puntos → isotipo del negocio → wordmark hackü | apertura desde un punto | corte a UI |
| 6 | 15–23,6 | Crear agente: se teclea "Vendemos combos de pollo…", botón, checklist "Leyendo tu negocio" + tarjetas de fuentes (WhatsApp, Google, Facebook) | UI real tecleada con teclado mecánico | corte |
| 7 | 23,6–27,6 | Aérea de Santa Fe, título de lugar, caída al pin 📍 | establecer lugar real | corte |
| 8 | 27,6–30 | Fachada real regradeada "CASO REAL / Los Combos de Erick" | prueba de que existe | corte |
| 9 | 30–54,3 | Mujer de noche en el sofá (plano continuo 24 s, Kling) + conversación de WhatsApp superpuesta burbuja a burbuja; catálogo, toques visibles, QR, app del banco con íconos 3D que saltan | UI diegética sobre metraje continuo | corte |
| 10 | 54,3–61,8 | Local cerrado al amanecer / cocinero tranquilo / combo hero con cifra | antes-después + cifra con caja registradora | negro |
| 11 | 61,8–68,3 | Logo; la bolita de la ü cae y rebota; "Tu negocio, atendiendo por WhatsApp desde hoy."; barra de navegador tecleando agentes.hacku.com | sonic logo + CTA tecleado | fin |

## Lo que la hace de alto nivel (y cómo lo medimos)
1. **Mundo real y personas**: hay un protagonista con cara, un lugar con nombre y una hora. Medida: ≥ 50 % del tiempo con metraje fotorreal; ≥ 1 personaje recurrente con consistencia (mismo delantal, misma cocina).
2. **La UI vive en el mundo**: el chat aparece sobre la clienta que lo está usando, no en un mockup flotante. Medida: cada pantalla de producto tiene una persona o lugar detrás.
3. **Prueba concreta**: caso real, pueblo real, cifra real ($1.097.000 / 36 pedidos / 2 días).
4. **Sonido por evento**: cada burbuja, toque, tecla y cifra suena; música que se corta en seco para el giro. Medida: 0 eventos visibles sin SFX; silencio intencional ≥ 0,3 s antes del giro.
5. **Acabado único**: el mismo grano + viñeta + glow en todo el metraje hace que clips de 3 modelos distintos parezcan una sola película.

## Marca: manda NUESTRO brand kit (decidido por el usuario 2026-11-15)
- El video del CTO usa wordmark blanco con ü roja, cifra en violeta y Helvetica Neue. **No copiar eso.** Se toma la gramática del CTO y se aplica el brand kit `hacku-que-es-video/brand/BRAND.md` + `copy.md`: Geist, #572D88 / #6C2BD9, componentes y logo reales.
- El jingle "jackiú" (ES) sí coincide con la pronunciación de marca ("Hákiu").
