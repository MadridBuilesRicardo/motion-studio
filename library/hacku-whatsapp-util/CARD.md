# Ficha · hacku-whatsapp-util

- **Fuente:** `atica/data/whatsapp_util.mp4` (video interno hackü, feature "Aviso vs. Promoción" en Comunicados masivos por WhatsApp)
- **Duración / formato:** 56.6 s · 1920x1080 @ 30 fps · −17,7 LUFS integrado, LRA 2,9 LU
- **Cortes detectados:** 1 (en 47,07 s, UI → cierre). Todo lo anterior es UN plano continuo de UI con cámara que se mueve y fundidos entre pantallas.
- **Voz:** clonada en ElevenLabs (según Ricardo). 166 palabras en 53,3 s ≈ 3,1 palabras/s. Whisper transcribe la marca como "Haku": conviene oír cómo la pronuncia antes de reusar el guion (la regla de marca es "Hákiu").
- **Música:** cama suave bajo la voz; sigue sola en el cierre (53–56,6 s, ~−22,8 dB medio). Sin SFX de clic audibles.

## En una línea
Demo de feature en modo claro: la UI real de hackü en una ventana de navegador sobre fondo lila, una cámara que acerca a la fila o al control del que habla la voz, y subtítulo karaoke acumulativo con las palabras clave en morado. Explica un cambio de reglas (WhatsApp limita promociones) en 47 s sin un solo gráfico inventado.

## Gramática
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Sin cortes: el ritmo lo ponen la cámara (un acercamiento por frase) y los cambios de pantalla en el final de frase (13 s, 15,5 s, 39,6 s, 41 s, 45,5 s). Tempo de voz rápido (3,1 pal/s) sin respiros. |
| Transiciones | Apertura: ventana inclinada en 3D (rotateX/rotateY ~15–20°) que aterriza plana en ~0,8 s (0–0,8 s; el video arranca a mitad del movimiento: el primer frame ya va en vuelo). Entre pantallas: fundido cruzado de ~0,4 s con la cámara en movimiento (39,4–39,8 s se ven dos pantallas fantasma superpuestas). UI → cierre: corte a blanco en 47,07 s; tipografía → logo: fundido a oscuro en ~52 s. |
| Cámara | Acercamiento continuo hacia la zona que nombra la voz: tabla completa (1,5 s) → fila #721 (6,6 s) → formulario + vista previa (13 s) → editor (16 s) → bloque "¿Cómo quieres enviarlo?" (20–30 s) → opción "Aviso con tu formato" (34–39 s) → "¿Cuándo quieres enviarla?" (41–45 s). Escala de 1× a ~1,9×. |
| Easing / física | Aterrizaje del inicio medido como lineal en los primeros 0,27 s (`curve-intro-tilt.json`; el resto del gesto no se pudo aislar). Cámara con ease suave tipo sine.inOut, sin overshoot. |
| Tipografía | Subtítulo abajo al centro, sans grotesca bold (~34 px a 1080p), tinta casi negra; palabras clave en morado hackü (limita, promoción, aviso, recomienda, límite, revisa, prueba, envías, claro, le llegue). Cierre: "Más claro para ti / y con más chance de que le llegue" en dos líneas centradas, 1ª grande (~54 px), 2ª más chica. |
| Composición | Ventana de navegador con sombra amplia, ~75–90 % del ancho; la cámara corta los bordes en los acercamientos. Sello fijo "Datos de ejemplo" abajo a la derecha (gris, ~12 px) toda la parte de UI. |
| Color / textura | Fondo lila-rosado muy claro con manchas difusas (lavanda arriba a la derecha, rosa abajo a la izquierda). Acentos solo en morado. Modal con fondo oscurecido gris (45–47 s). Cierre en negro azulado con resplandor morado arriba y logo hackü blanco con la ü magenta. |
| Sonido | Voz protagonista + cama musical baja; ningún SFX de clic, check ni aterrizaje. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0–1,5 | "Mensajes enviados" vacía, ventana inclinada que aterriza y carga filas | Navegador inclinado que aterriza | acercamiento |
| 2 | 1,5–6,5 | Tabla con filas WhatsApp y estado Enviado en rojo | lectura de tabla | acercamiento a la fila |
| 3 | 6,6–12,5 | Fila #721 levantada (aro morado + sombra), resto atenuado | Fila que se levanta (16:9) | fundido a formulario |
| 4 | 13–15,5 | Paso 1 del envío con plantilla + vista previa de WhatsApp | resaltador lila en campos | fundido |
| 5 | 15,5–19 | Editor: se teclea "El sábado 9 de enero la tienda ci…" con cursor-mano | tecleo + vista previa en vivo | acercamiento |
| 6 | 19–33 | "¿Cómo quieres enviarlo?": textos de Aviso y Promoción resaltados en lila; opción "Aviso · Recomendado" levantada con clic | Resaltador sobre texto real + clic | acercamiento |
| 7 | 33–39,5 | "Aviso con tu formato": clic, la fila se resalta y aparece el texto de respaldo | clic con resalte | fundido cruzado |
| 8 | 39,6–45,5 | Paso 3 Promoción: "Hoy · Recomendado 4:00 p. m." vs. "Ahora · 975 de 1.189" | clic en opción | fundido |
| 9 | 45,5–47 | Modal "Enviando mensaje de prueba": 5 checks verdes en cascada y "Mensaje entregado" | prueba como cierre de demo | corte a blanco |
| 10 | 47,1–51,8 | "Más claro para ti / y con más chance de que le llegue" palabra por palabra | Karaoke acumulativo | fundido a oscuro |
| 11 | 52–56,6 | Logo hackü sobre negro con resplandor morado | firma | fin (4,6 s quieto) |

## Técnicas reutilizables → TECHNIQUES.md
- Navegador inclinado que aterriza (nueva)
- Karaoke acumulativo con palabras clave de marca (variante de "Karaoke de la VO por luma")
- Fila que se levanta, versión 16:9 sin recorte (suma a la existente)
- Sello "Datos de ejemplo" fijo (nueva)
- Plano secuencia de UI con cámara guiada por la voz (nueva)

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **UI real y datos de ejemplo declarados**: nada redibujado; el sello evita que alguien lea "975 de 1.189" como cifra real.
- **La cámara obedece a la voz**: cada frase tiene su zona; se mide marcando en qué segundo nombra la voz el control y en cuál llega la cámara (a ojo en las tiras llega dentro de la misma frase; no medido al frame).
- **Un solo acento de color** (morado) que liga subtítulo, resaltes y aros.

## Lo que NO copiar (debilidades medidas)
- **Fundidos con la cámara en movimiento** (39,4–39,8 s): dos pantallas fantasma superpuestas, se ve sucio. Nuestra regla ("Zoom de lectura") pide corte duro o empuje entre pantallas.
- **Cierre quieto 4,6 s** (52–56,6 s): el logo no se mueve; el crítico lo marca como tramo congelado.
- **Arranca en vuelo**: el frame 0 ya está a mitad de la inclinación; no hay gancho en los primeros 3 s (la primera frase es el problema, pero en pantalla solo hay una tabla vacía).
- **Planos completos ilegibles**: con la ventana entera (0–1,5 s, 13 s) el texto de la UI queda en ~9–10 px.
- **Sin SFX** en clics, checks ni aterrizaje: el modal de 5 checks pedía un tic por check.
- **Voz sin pausas** (3,1 pal/s durante 53 s): la información de "Aviso con tu formato" (31–41 s) pasa muy rápido.
