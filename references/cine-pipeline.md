# Pipeline "cine" — el estándar desde nov-2026

Listón: `video_references/hacku-lanzamiento-cine-reels/` (ficha) · proceso del CTO desarmado en `video_references/_palmier/` (`chat_transcript.md`, `generations.md` con TODOS los prompts y modelos, `edl_reels.md` con la línea de tiempo plano a plano, `agentes.palmier/` el proyecto original).

**Qué cambió:** un video de producto ya no es motion graphics sobre fondo plano. Es un **spot con mundo fotorreal** (personas, lugar, hora, luz) generado con IA, donde la **UI real del producto se superpone al mundo** y el motion es la capa de producto. Motion puro (Pulso ü, Papel cinético) queda solo para piezas donde no hay historia de cliente.

## 1. Mismo ESTILO, no la misma PLANTILLA (regla del usuario, 2026-11-16)
"No siempre debe ser igual al primero… mismo estilo, pero no todos, por ejemplo, con la ciudad." El video del CTO enseña una gramática; cada pieza la aplica con su propia historia, sus propios lugares y sus propias transiciones.

**Invariantes del estilo (van siempre):**
- Mundo fotorreal con personas reales del caso (no motion sobre fondo plano) y la UI del producto viviendo encima de ese mundo.
- Un dolor concreto y humano al inicio, que el producto resuelve y una prueba verificable que lo demuestra.
- Titulares cortos (2–4 palabras) en la marca del producto; acabado único de película para todo el metraje.
- Sonido diseñado por evento + música a medida + un momento de silencio o corte seco antes del giro.
- Cierre de marca con su CTA real.

**Variables (se eligen por pieza y NO se repiten por defecto):**
- **Estructura:** problema→solución es solo una opción. Otras: un día en la vida, antes/después en paralelo (pantalla dividida), cuenta regresiva, testimonio que se va comprobando, el producto contado desde el cliente final, un solo plano continuo, empezar por el resultado y rebobinar.
- **Cómo se presenta el caso o el lugar:** aérea con pin es UNA opción (ya usada en el listón y en el proyecto cine). Otras: la fachada o el letrero real, un objeto del lugar (uniforme, producto, mostrador), un mapa de rutas, la gente del equipo, un documento o pantalla del cliente, o no presentar lugar si no aporta.
- **Transición mundo→producto:** el apagado CRT es UNA opción. Otras: la pantalla del celular que llena el cuadro, un objeto del plano que se vuelve el primer elemento de la UI, un barrido de luz de la escena, un corte en seco al beat, un zoom a través de un ojo o de una ventana.
- **Prueba:** cifra con caja registradora es UNA opción. Otras: la reacción de una persona, una comparación lado a lado, una línea de tiempo, un mensaje real del cliente, un antes/después del mismo plano.
- **Cierre:** la ü que rebota + CTA tecleado es UNA opción. Otras: el logo que se forma desde un elemento de la historia, el CTA dentro del mundo (en un letrero, una pantalla, un papel), una frase final del personaje.
- **Paleta de luz, ritmo, música y hora del día** según la historia (no siempre noche + Apple 100 BPM).

**Se elige según lo que queremos mostrar (no al azar ni solo por variar):** en el brief, primero se escribe en una frase qué debe entender quien lo ve, y de ahí sale cada variable. Guía:
- Mostrar un **cambio de resultado** (antes vs. ahora) → antes/después en pantalla dividida o el mismo plano repetido con otro desenlace.
- Mostrar **cómo se usa** el producto → un solo plano continuo o un día en la vida con la UI sobre la persona.
- Mostrar **un caso real** → lo que lo hace creíble para ese cliente: su fachada, su gente, su producto o un mensaje real; la ciudad solo si el lugar es parte del mensaje.
- Mostrar **velocidad o automatización** → corte al beat, cuenta regresiva, empezar por el resultado y rebobinar.
- Mostrar **escala o alcance** → la gente del equipo, un mapa de rutas o el mismo gesto repetido en muchos lugares.
- La transición al producto sale de un objeto que ya está en la historia (el celular, el papel, el letrero), no de un efecto genérico.

**Chequeo anti-calco (en el brief, antes del shotlist):** lista los planos y transiciones del listón y de las últimas 2 piezas del estilo cine (ver memoria). Cada pieza nueva debe cambiar al menos la estructura, la presentación del caso/lugar, la transición al producto y el cierre. Si repite alguno, que sea una decisión justificada en el brief, no un default. Inventa al menos 1 técnica propia por pieza y súmala a TECHNIQUES.md.

**Registro de lo ya usado (actualizar en cada entrega):**
- Listón CTO (Erick): dolor en cocina → CRT → producto en negro → aérea + pin → fachada real → chat sobre plano continuo → cifra con caja → ü que rebota + CTA tecleado.
- Proyecto cine propio (2026-11-16): fachada + reloj → pregunta sin respuesta → CRT → práctica nocturna + tarjeta de puntaje → aérea + pin → tarjeta de caso → bookend en el mostrador → ü que rebota + CTA tecleado. (Demasiado calcado del listón: aérea+pin, CRT y cierre repetidos.)

## 2. Metraje generado (el mundo)
**Proveedor en nuestro stack:** fal.ai (key en `~/.config/motion-studio/fal.key`, leer como archivo; nunca en shell). Modelos que usó el CTO: `seedance-2.5` (planos de 5 s, 1080p, el caballo de batalla), `kling-v4` (plano continuo largo hasta 25 s y gags de actuación, image-to-video desde un frame para mantener personaje), `runway-aleph-2` (regradear video real: "golden hour, keep the building, sign and lettering exactly"). Alternativa: Higgsfield (skill `higgsfield-expert`) o Palmier directo.
**Coste de referencia:** ~290 créditos Palmier por clip Seedance de 5 s; el video completo usó ~20 clips. **Pide aprobación de presupuesto antes de generar en lote** y genera primero 1 clip de prueba por escena.

**Fórmula de prompt (copiar):**
`[tipo de plano + lente] + [acción concreta y física] + [lugar específico y cultural: "small Colombian fried-chicken shop"] + [movimiento de cámara nombrado: crash zoom, whip pan, slow dolly, 360 swing, drone] + [luz: hard warm tungsten / cool blue dawn / phone glow] + [paleta 2–3 colores] + "35mm film grain, shallow depth of field, cinematic commercial" + "No text, no letters, no logos, no readable screens."`
- **Pantallas siempre desenfocadas o de espaldas** en el metraje: la UI legible se pone después, en código (es real y editable). **Excepción:** el plano donde la UI va dentro del celular (`references/pantalla-tracking.md`, probada solo en clip sintético): pantalla de frente en **verde liso**, sin interfaz, el celular entero en cuadro y movimiento lento. Ese plano no lleva «no readable screens».
- **Continuidad:** repetir el descriptor del personaje ("the same young cook in the white apron") y del lugar ("the same tiny … shop") en cada prompt; para lugares/platos reales, `referenceImages` con fotos (@Image1…) y "matching exactly"; para el mismo actor en otra acción, image-to-video desde un frame del clip anterior.
- Generar en 16:9 Y en 9:16 si habrá ambos formatos, o generar 9:16 nativo para reels; recortar 16:9 → 9:16 pierde la acción.

## 2a. TOPE DURO: USD 5 por video (regla del usuario, 2026-11-16)
Incluye imágenes, video, repeticiones de las rondas de crítica y errores. Si no alcanza, se para y se pregunta al usuario; nunca se pasa.
- **Al empezar:** `python3 ~/.claude/skills/motion-studio/scripts/cine/fal_budget.py start <proyecto>`. **Antes de cada tanda:** `fal_budget.py check <proyecto> <costo previsto>`; si dice NO ALCANZA, no se genera.
- **Plan tipo (≈ USD 3,50, deja ~1,50 de reserva para la crítica):** ~16 imágenes con Kontext/Ultra (≈ 0,90) · ~16 clips MiniMax H3 Turbo (≈ 1,45) · como máximo **1** clip Kling 2.6 Pro para un plano de física (≈ 0,60) · reserva de repeticiones ≈ 0,55 (6 MiniMax).
- **Kling cuesta ≈ 0,59 por clip medido** (no 0,35 de lista): por defecto MiniMax; Kling solo si un plano con manos/física falla en MiniMax.
- **Rehacer barato:** editar la imagen (Kontext 0,04) o animar desde el último frame de un clip aprobado (MiniMax 0,09); nunca regenerar tandas completas.
- **Reutilizar antes de generar:** recortes, cámara lenta, reversa, el mismo plano con otro encuadre, stock libre para lo genérico, y audio/SFX/jingle ya existentes.
- Cada script de generación con `if __name__ == "__main__":` (un import ejecutó 14 imágenes de más en el proyecto cine).

## 2b. Modelos y presupuesto en nuestro stack (prueba medida 2026-11-15)
El usuario no tiene Palmier y considera caro USD 30 por video. **Objetivo: USD 3–6 por video.** Prueba en `video_references/_bakeoff_modelos/` (misma imagen fija Flux Ultra 9:16 + mismo prompt de movimiento difícil: canasta, aceite, fuego, vapor, crash zoom; script `bakeoff.py`, comparativa `comparativa_4_modelos.mp4`; costo total de la prueba USD 1,30):

| Modelo fal | USD / 5 s | Nota | Veredicto |
|---|---|---|---|
| `fal-ai/kling-video/v2.6/pro/image-to-video` (`generate_audio: false`) | 0,35 | física real (salpicadura de aceite, vapor), personaje consistente, 1072×1928; el vapor tapó la cara a mitad del plano | **8**: planos hero con física |
| `minimax/h3-max-turbo/image-to-video` (768P) | 0,09 | limpio, cara consistente; interpretó el crash zoom como corte a primer plano (sirve como 2 planos); la canasta parece de cartón; 768×1344 | **7**: caballo de batalla |
| `alibaba/wan-3.0/image-to-video` (720p) | 0,23 | buen primer plano emocional, pero apareció una persona fantasma, cambió el delantal por chaqueta de chef y la pantalla del celular quedó legible | 6 |
| `fal-ai/ltx-2.3-22b/distilled/image-to-video` | ~0,29 | la canasta flota y se funde, brazos raros, el último segundo salta a OTRA persona con gorra | 4: descartado |

**Receta de presupuesto:** imágenes fijas Flux Ultra (USD 0,06) o Kontext (USD 0,04, para mantener personaje/lugar) → hoja de contacto con visto bueno del usuario → MiniMax H3 Turbo para la mayoría de planos → Kling 2.6 Pro solo en 3–4 planos con física (aceite, fuego, manos). Video de stock libre (Pexels/Pixabay) para lo genérico (aéreas, ciudad). Seedance 2.5 / Kling v4 solo con permiso explícito. Unos 15 planos ≈ **USD 5–6** medido en la primera producción (un proyecto cine propio: USD 5,72).
- Consultar saldo: `GET https://api.fal.ai/v1/account/billing?expand=credits`; precios: `GET https://api.fal.ai/v1/models/pricing?endpoint_id=…`; esquemas: `https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=…`.
- Los modelos baratos meten cortes internos cuando el prompt pide "crash zoom": pedir el movimiento como "slow push-in" si se quiere un solo plano, y hacer el zoom en código.

## 3. Composición en HyperFrames
- Clips como `<video>` (seekables → deterministas). Corte seco entre planos de cine; las transiciones de diseño solo en los cambios de mundo.
- **Acabado único para TODO el metraje** (esto une clips de 3 modelos): grano 0,35 (tamaño 1,6) + viñeta 0,55 (feather 0,6, midpoint 0,45) + glow suave (intensidad 0,25, radio 30, umbral 0,7, cálido). En HyperFrames: overlay de grano por textura con offset función de t (no `Math.random` por frame), viñeta con radial-gradient, glow con `filter` en una copia desenfocada en `mix-blend-mode: screen`.
- **UI sobre el mundo:** burbujas/pantallas con componentes HTML reales del producto; el metraje detrás con blur ~45 px y oscurecido cuando la UI manda; la persona sigue viéndose.
- **Tipografía:** sans bold blanca centrada, sombra 24 px 60 %, titulares 2–3 líneas cortas, sobretítulo en versalitas espaciadas, una palabra de acento en color. **Fuente, colores y logo: SIEMPRE el brand kit propio** (Geist, #572D88/#6C2BD9, `hacku-que-es-video/brand/`), no la Helvetica ni la ü roja del video del CTO (decisión del usuario 2026-11-15).
- Entradas de texto: punch-in, blur-in, typewriter (≈ 19 caracteres/s es legible; 60+/s no).

## 4. Sonido (generado a medida, por evento)
- ElevenLabs (key en `~/.config/motion-studio/elevenlabs.key`): **music** con duración EXACTA, BPM, tonalidad y eventos con tiempo ("At exactly 9 seconds everything stops dead into total silence"); **sfx-v3** uno por evento (aceite, cascada de notificaciones, TV apagando, encendido tech, pop por burbuja, tap por toque, pago exitoso, caja registradora, teclado).
- Ofrece **2 músicas candidatas en pistas paralelas** (A/B) para que el usuario elija; "tipo Apple" = piano/plucks, pulso suave, mayor, "never sad", 100–108 BPM.
- **Jingle/sonic logo:** generar 3–7 variantes de 4 s con la pronunciación deletreada por sílabas ("ja-KIÚ, la j como en jamón"); en ES dice "jackiú". Montarlo SIEMPRE en el video, sincronizado con la animación del logo.
- 0 eventos visibles sin sonido; nunca el mismo SFX duplicado en dos pistas (se enmascara).

## 5. Lecciones de la iteración del CTO (no repetirlas)
- **Teclado:** el SFX sintetizado sonó "raro" 5 veces; lo que funcionó fue una **grabación real de teclado seco**. Máximo ~11 golpes audibles por segundo; si el texto va más rápido, alarga el texto, no comprimas los golpes. Golpes cortos (20–40 ms) con silencio real entre ellos.
- Música post-intro demasiado movida para una demo → bajar a "Apple confiada"; demasiado triste → ofrecer 2 opciones.
- La música debe durar lo que dura el corte final: si alargas una escena, regenera la música o el final queda en silencio.
- **Vertical = recomponer end to end**, no recortar: mensajes de la intro más grandes, notificaciones que no se pisen, sin bandas negras arriba/abajo, cajas de UI homogéneas y legibles en celular (zoom in antes que achicar), glow/isotipos más grandes.
- Sin voz en off: los titulares narran (se evaluó VO y se descartó).
- CTA centrado, tecleado en una barra de navegador con sonido de tipeo; dominio real (agentes.hacku.com).
- Revisar huecos en la línea de tiempo (hubo un gap en 00:30).

## 6. Gates adicionales para piezas "cine"
- ≥ 50 % del tiempo con metraje fotorreal y ≥ 1 personaje recurrente consistente.
- Cada pantalla de producto tiene persona o lugar detrás.
- Una cifra o caso real verificado con el usuario (nunca inventado).
- Loudness final −16 LUFS ±1 (la referencia mide −16,2).
- `frame_gates.py determinism/parity` siguen siendo obligatorios (los `<video>` deben seekear exacto: comprobar en las costuras entre clips).

## 7. Lecciones de la primera producción cine propia (proyecto cine de nov-2026, 4 rondas → ENTREGAR 8/8)
Proyecto de referencia: `<proyecto-cine>/cine/` (`stills.py`, `animate.py`, `film/tools/build.py`, `film.js`, `mix.py`, `docs/review_log.md`).
- **Costo real medido por saldo de fal: USD 5,72** para 49 s (imágenes 2,10 incluidos ~0,90 de un error · video 3,62 con 14 clips + 4 rehechos; Kling salió más caro que su precio de lista). Presupuesta **USD 5–6 por video** y mide siempre con `GET /v1/account/billing` antes y después, no con precios de lista. La hoja de imágenes aprobada antes de animar evitó repeticiones: ningún clip de la primera tanda se tuvo que regenerar por calidad.
- **Continuidad de personaje:** Kontext con referencia sirve para imágenes de una persona; Kontext multi (2 personas) cambia caras a menudo. El arreglo infalible: **image-to-video desde el ÚLTIMO frame de un clip aprobado** (misma persona por construcción, USD 0,09 con MiniMax).
- **Negaciones en el prompt de imagen** ("no face masks") ponen el objeto. Describe lo positivo ("faces fully visible").
- **Al importar `stills.py` como módulo se ejecutó entero** y regeneró 14 imágenes (USD 0,90 perdidos): todo script de generación va con `if __name__ == "__main__":`.
- **El brillo con `blend=screen` en YUV mete dominante magenta:** `format=gbrp` antes del split y `format=yuv420p` después.
- **Las etiquetas de emoción de ElevenLabs v3** (`[skeptical]`, `[confident]`) salen en la alineación: fíltralas al hacer karaoke de palabras.
- **Lo que el crítico marca siempre en el estilo cine:** textos que salen con fundido sobre el plano siguiente (cada salida debe terminar ≥ 2 frames antes del corte); tarjeta blanca sobre fondo casi negro (el fondo desenfocado necesita brillo ≥ 1); dato que contradice la imagen (un 62 «No aprobado» mientras el personaje sonríe); rótulos < 30 px a resolución completa; tarjetas con 40 % vacío; un plano de banco de imágenes (fila de gente sonriendo con audífonos, puño en alto).
- **Balance de mezcla:** diálogos −3 dB y música de base −6 dB antes de `loudnorm`; si no, los tramos de solo música caen a −20/−23 LUFS a corto plazo.
- **Críticos que se equivocan:** verifica cada hallazgo con frames sueltos antes de aplicarlo (el crítico 3 dijo «el pin no cae» y la tira a 15 fps mostraba la caída). Lo que no se aplica va al ledger con la evidencia.
