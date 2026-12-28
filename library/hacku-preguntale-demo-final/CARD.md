# Ficha · hacku-preguntale-demo-final

- **Fuente:** `asset/Pregúntale a hackü · DEMO FINAL.mp4` (demo interno del feature "Pregúntale a hackü", nov-2026)
- **Duración / formato:** 66.5 s · 3840×2160 @ 30 fps · 16:9 · sin voz, solo música (~122 BPM, período 0,491 s)
- **Cortes detectados:** 2 por scdet (4,27 s y 58,17 s). El resto son disoluciones con blur sobre un fondo constante, que scdet no ve: hay ~17 cambios de plano reales (uno cada ~3,9 s).
- **Ingerido:** frames/, cuts/, strips/ (scdet), `strips2/` (22 tiras a 15 fps hechas a mano en cada transición), g1–g6.jpg (tiras apiladas), beats.json, transcript.md (sin voz)
- **Audio medido:** −17,5 LUFS integrados · LRA 2,8 LU · **true peak +2,9 dBFS (clipea)**

## En una línea
Demo de producto en motion puro y modo claro: un único fondo lila/rosa con arcos finos sostiene todo el film, la UI real del dashboard vive en una ventana de navegador flotante, y debajo una frase bicolor de 3–5 palabras ("Prepara cambios. **Tú confirmas.**") nombra cada acción. El hilo visual es el **orbe** de hackü: está metido dentro del titular, se vuelve portal, absorbe las fuentes de datos y reaparece como avatar del chat. Abre y cierra en oscuro.

## Gramática (lo que copiamos; nunca el contenido)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Tres actos: manifiesto (0–15 s, planos de 1,5–3 s), demo en UI (15–47 s, planos de 3–6 s, el cambio lo da el clic), cierre de ecosistema (47–66 s). Respira en el dashboard; nunca hay un plano sin algo moviéndose (cursor, barras, tecleo). |
| Transiciones | 1) **Zoom-through del orbe** (3,3–4,27 s): el orbe inline del titular crece ×6 con anillo rosa y corte a blanco. 2) **Pull-back del isotipo**: la ü gigante y desenfocada se aleja y se enfoca; luego el wordmark se escribe hacia la izquierda desde la ü (~5,8–6,4 s). 3) **Blur-out/blur-in de palabras** sin desplazamiento (8,4 s: "La forma más rápida de" se desenfoca mientras "entender" se enfoca en el mismo centro, ~0,2 s). 4) **Absorción**: los chips caen en espiral al orbe, el orbe crece ×3 y se funde a blanco (14–15,5 s). 5) **Disolución con blur entre estados de UI** (≈0,3 s, fondo intacto). 6) **Archivo que aterriza** en una hoja en perspectiva (51 s). 7) **Convergencia** de los chips de clientes IA a una órbita alrededor del ícono ü (55–57 s). 8) **Corte a oscuro** con horizonte de arco morado (58,17 s). |
| Cámara | Push-in lento continuo sobre la ventana del navegador; un salto de encuadre a la tarjeta del chat (~22 s, de ventana completa a ~2× sobre "¿Qué quieres saber de tu empresa?"). "entender a tu gente" escala ~×2 en 1 s antes de desenfocarse. En el dashboard, la ventana flota con sombra suave, sin 3D. |
| Easing / física | Entradas suaves tipo `power2.out` / resorte sin overshoot visible; las salidas son por desenfoque + opacidad, no por movimiento. Los chips llegan desde fuera de cuadro con blur, escalonados ~0,2 s. Barras de la gráfica crecen en secuencia y la última (la importante) entra en morado oscuro. Bolita de la ü cae con rebote en el end card (62–63 s). |
| Tipografía | Sans geométrica (Geist) en negro + **segunda mitad de la frase en morado** (#6C2BD9-ish) o rosa. Titulares del manifiesto centrados (~2,5 % del alto; "entender a tu gente" sube a ~5 %). En modo demo, la frase va **debajo** de la ventana, pequeña (~2 % del alto). Titulares iniciales **tecleados con caret** ("¿Horas armando reportes sobre tu ◉ equipo?"). |
| Composición | Centro absoluto en todo el film. Profundidad por capas: fondo lila con arcos rosas finos que rotan lento → nube periférica de textos a baja opacidad (8–12 s: "¿Quiénes no han empezado?", "Simuladores IA", "Exporta en Excel", "¿Qué preguntan por WhatsApp?") → titular. Chips blancos con sombra (pill, ícono + nombre). |
| Color / textura | Claro: blanco → lila (#E9DDF7) → rosa en las esquinas, sin grano. Oscuro: casi negro azulado con estrellas finas (apertura) y arco morado/rosa como horizonte (cierre). Orbe 3D iridiscente azul-violeta como único objeto "con luz". |
| Sonido | Pista musical continua, sin SFX ni voz. Loudness plano (LRA 2,8 LU) y clip en el pico (+2,9 dBTP). |

## Planos (lista)
| # | t (s) | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0,0–3,3 | Fondo oscuro estrellado; titular tecleado con caret: "¿Horas armando reportes sobre tu ◉ equipo?" (orbe inline, "reportes" en morado) | Titular tecleado con objeto inline | El texto se desvanece y el orbe crece |
| 2 | 3,3–4,27 | El orbe crece ×6 con anillo rosa | Orbe inline que se vuelve portal | Corte a blanco |
| 3 | 4,27–6,4 | ü gigante desenfocada se aleja y enfoca; el wordmark se escribe desde la ü | Pull-back del isotipo + wordmark que crece desde la ü | Fundido |
| 4 | 6,6–8,5 | "La forma más rápida de" (con "rápida" en morado) | Frase bicolor tecleada | Blur-out en sitio |
| 5 | 8,5–12,3 | "entender" solo → "a tu gente"; nube de preguntas y features a baja opacidad alrededor; push ×2 | Palabra núcleo con murmullo periférico | Blur-out a fondo vacío |
| 6 | 12,5–15,5 | Orbe pequeño con anillos; chips (Usuarios, Cursos, Simuladores IA, WhatsApp, Encuestas, Comunicados) entran en órbita; "Todos tus datos, en un solo lugar" | Constelación que el núcleo absorbe | Chips caen en espiral, orbe crece y se funde a blanco |
| 7 | 15,5–21 | Ventana del dashboard real; cursor clic en "Pregúntale a hackü" · "Ahora tu dashboard **responde**" | Frase-subtítulo por acción (ventana) | Disolución con blur |
| 8 | 21–27 | Push a la tarjeta "¿Qué quieres saber de tu empresa?"; se teclea la pregunta y clic en enviar · "Pregunta **como hablas**" | Push de lectura a la tarjeta | Disolución con blur |
| 9 | 27–30 | Pasos de búsqueda con check · "Busca en tus datos **por ti**" | Estado de agente visible | Disolución |
| 10 | 30–35 | Respuesta + gráfica de barras que crecen; la última en morado oscuro · "Respuestas y gráficas **con tus datos**" | Barra-protagonista | Disolución |
| 11 | 35–40 | Clic en el chip "Simulador IA" → la pantalla del simulador · "Y te lleva **a la pantalla**" | Causa → efecto por clic | Disolución con blur |
| 12 | 40–46 | Tarjeta "Cambiar el correo de Ana Torres" con Confirmar/Cancelar; clic · "Prepara cambios. **Tú confirmas.**" | Aprobar en primer plano | Disolución |
| 13 | 46–48 | Petición de informe: tarjeta con "Consume 1 token" | — | Fundido a fondo |
| 14 | 48–51 | "Tu informe" + ícono de Excel que entra girando; "en Excel" se teclea | Palabra + objeto inline | El ícono cae |
| 15 | 51–55 | El ícono aterriza en una hoja en perspectiva que se llena fila por fila · "Se arma **en segundos**" | Archivo que se vuelve el documento | Fundido |
| 16 | 55–58,2 | Chips de clientes IA (Claude, ChatGPT, Gemini, Codex, Cursor, Perplexity, Le Chat) flotan → convergen en órbita alrededor del ícono ü · "Conecta tus datos **a la IA que ya usas**" → "Claude, ChatGPT, Gemini **o cualquier cliente MCP**" | Constelación inversa (convergencia) | Corte a oscuro |
| 17 | 58,2–62 | Oscuro con horizonte de arco; ventana de un cliente IA externo respondiendo · "Pregúntale **desde tu IA favorita**" | Prueba en el cliente externo | Fundido a negro |
| 18 | 62–66,5 | Wordmark blanco con ü rosa; la bolita cae con rebote · "Pregúntale a hackü ya está en tu dashboard" | Bolita de la ü que cae con rebote | Fin |

## Técnicas reutilizables → TECHNIQUES.md
- Orbe inline que se vuelve portal (§ nueva)
- Constelación de chips que el núcleo absorbe / convergencia inversa (§ nueva)
- Palabra núcleo con murmullo periférico (§ nueva)
- Ícono de archivo que aterriza y se vuelve el documento (§ nueva)
- Frase-subtítulo por acción → se suma esta referencia como variante 16:9 con ventana de navegador y frase bicolor.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **Un solo mundo**: el fondo nunca corta en 58 s de claro; todos los cambios son de capa. Medible: varianza del color medio de las esquinas < 3 % entre planos 3–16.
- **Objeto-hilo**: el orbe aparece en 5 roles (texto, portal, núcleo, avatar del chat, ícono). Es la "transformación firma" que el crítico puede describir sin nombres de efecto.
- **Cada plano de UI tiene una acción y su frase**: 8 de 8 estados de la demo tienen clic o tecleo visible y una frase que lo nombra.
- **Bicolor como sintaxis**: la parte morada de la frase siempre es el beneficio.

## Debilidades (no copiar)
- **Legibilidad**: en los planos 7, 9, 10, 11 y 12 la ventana completa ocupa ~55 % del ancho; el texto de la UI queda en ~8–10 px a 1080p y no se lee en celular (rompe "Zoom de lectura para capturas reales"). Solo el plano 8 hace push a la tarjeta.
- **Audio**: true peak +2,9 dBTP (clipea), sin SFX: los clics, las barras y el aterrizaje del Excel no suenan. LRA 2,8 LU: no hay caída antes del cierre.
- **Plano 13** (petición de informe) apenas dura y no se lee: sobra o necesita push.
- Va contra el listón "cine" vigente (sin mundo fotorreal ni persona): úsala como **capa de producto** dentro de un spot o para demos de feature sin historia de cliente.
