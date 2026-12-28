# Ficha · x-pablojmy-962350

- **Fuente:** ~/Desktop/projects/Cloudflare/asset/Pablojmy-2136962350951358464.mp4 (post de X de @Pablojmy)
- **Duración / formato:** 247.4 s · 1920x1080 @ 24 fps · con audio (música ~120 BPM según beats.json)
- **Cortes detectados:** 185 (plano medio 1.33 s) · **ojo:** la mayoría son falsos positivos (parpadeo de monitores 59–65 s, órbita del anillo 43–46 s, pelotas volando 167–206 s). A ojo, los planos reales duran 2–6 s.
- **Ingerido:** carpeta con frames/, cuts/, strips/ (solo los primeros 60 cortes, hasta 86.8 s), contact.jpg, beats.json. Tiras extra a 4 fps de 126–164 s y 139–224 s, hechas a mano.
- **Voz:** transcrita con faster-whisper medium (`transcript.md`). Solo salieron 3 fragmentos sin sentido entre 32 y 130 s, con idioma detectado al 45 % de certeza: los personajes farfullan, no hablan. El corto se entiende solo con imagen y el único texto real es el de la terminal.

## En una línea
"RAT CODER" es un corto 3D de Pablo Matos (render tipo stop-motion, en la línea de Laika y Wes Anderson). Una rata con gafas usa "Opus 5.6" en una terminal para abrir la caja fuerte de arriba, y salen miles de pelotas de golf. Es de alto nivel por el detalle material (pelo, metal, tela) y porque la UI de la IA vive dentro del mundo: está en monitores verdes y en teclados de botones, y nunca se pega encima de la imagen. Para nosotros sirve sobre todo **el bloque de UI diegética de 130–164 s**. El resto es animación 3D de personajes, que no se puede reproducir en HyperFrames.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | Arranque lento de cine negro: un plano por cada 2–4 s de 6 a 25 s (reloj, péndulo, escritorio, whisky, silueta, zapatos, hoyo). De 25 a 37 s la pelota baja por tuberías (un plano cada ~4 s). El clímax se cuenta casi sin cortes: los planos largos de pelotas que inundan la sala (167–206 s) duran 5–10 s. Hay un hueco de audio a −45 dB en t≈24 s, justo antes de que la pelota caiga al hoyo. |
| Transiciones | Casi todos son cortes secos. La causalidad la lleva el objeto: la pelota entra al hoyo (21 s), sale por el tubo en la pared (25 s), baja por la tubería (31 s) y aparece en la sala de las ratas (37–41 s). Hay un "salto de tiempo" con pantalla partida en diagonal (150.5–153 s, ver abajo). El cierre pasa de negro a un título que se enciende (224 s). |
| Cámara | Cámara lenta y física: órbita macro sobre un anillo dorado (43–58 s, gira ~90° en 15 s). Planos frontales simétricos del sofá y del televisor, y empujes muy lentos. Los insertos de pantalla están ligeramente inclinados (5–8°) y con el borde del monitor a la vista, para que se lean como objeto. |
| Easing / física | En la UI no hay easings, todo es por pasos. El tecleo va carácter a carácter, el cursor del menú salta de opción en opción y los dígitos cambian de golpe, sin interpolar. La física está en las pelotas (caídas, rebotes y amontonamiento) y en el peso de los personajes. |
| Tipografía | La UI usa monoespaciada (tipo JetBrains/IBM Plex Mono) en verde menta claro sobre verde pizarra #1f3a30 aprox., y el modelo elegido va en negrita blanca ("model **Opus 5.6**"). El display de la caja fuerte es de 7 segmentos/matriz en rojo coral, y pasa a "OPEN" en verde. El título "RAT" está hecho con letras 3D de piedra; "CODER" va en letras de matriz LED verde y la O es una pelota de golf. Los créditos usan serif humanista fina (tipo Cormorant Garamond): un rótulo de ~14 px en gris ("Story, direction, art and production") sobre el nombre en ~40 px blanco, todo centrado. |
| Composición | La UI nunca ocupa el cuadro entero: la pantalla llena ~70 % y en una esquina queda un elemento del mundo (la oreja peluda de la rata desenfocada abajo a la derecha, 130–135 s), que ancla la escala. El reflejo de la terminal en las gafas (≈49 s) cuenta "está programando" sin texto. |
| Color / textura | Paleta cálida de madera, latón y cobre, con verdes botella. Luces de guirnalda de bombillas. Los únicos acentos fríos son la UI verde y el LED rojo. Lo de la tele es blanco y negro (película de 1932). El grano es suave y el desenfoque de profundidad, real. |
| Sonido | Música continua, sin silencios largos. Picos (−11 dB) en 40 s (llega la pelota a la sala), en 104–116 s y en el título a 224 s (−10 dB). Voces: farfulleo sin palabras (ver `transcript.md`). SFX no verificados uno a uno. |

## Planos (lista, tiempos reales mirados en frames)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0–6 | Pelota colgando de un hilo sobre letras "RAT" en pasto, fondo negro | Prólogo del título (es el mismo set del cierre) | corte |
| 2 | 6–21 | Reloj, péndulo, escritorio, whisky, silueta en la ventana, zapatos, la pelota rueda | Montaje noir de detalles, 2–4 s por plano | corte sobre la pelota |
| 3 | 21–37 | Hoyo, tubo en la pared, tubería de ladrillo, la pelota cae | Objeto relevo entre espacios | corte |
| 4 | 37–43 | Sala de las ratas frente al televisor, llave colgada, la pelota entra rodando | Plano general simétrico | corte a macro |
| 5 | 43–58 | Ojos del hámster, cerveza en dedal, órbita del anillo "JORDAN" | Macro + órbita lenta | corte |
| 6 | 58–72 | La rata en su escritorio con 3 monitores y un teléfono que parpadean | UI diegética en el fondo | corte |
| 7 | 72–128 | Robo de la pelota, carrito, máquina de latón, regreso al sofá | Animación de personajes | corte |
| 8 | 130–131 | Terminal: "> /m" → "> /model" (~0.25 s) | Tecleo por pasos | mismo plano |
| 9 | 131–132 | Menú Haiku 5.5 / Sonnet 5.6 / Opus 5.6 / Fable 5.2; el cursor "❯" baja de Haiku a Opus en 2 saltos de ~0.25 s, se sostiene 0.5 s | Selector en terminal | el menú colapsa en una línea de estado |
| 10 | 132–134.4 | Cabecera "model **Opus 5.6**"; se teclea "open the safe upstairs" (22 caracteres en ~2.5 s ≈ 9 car/s) con cursor de bloque | Prompt tecleado | corte |
| 11 | 134.5–135.5 | Dedo de la rata pulsa un botón rojo grande en un teclado de botones de costura | Enter físico | corte a reacción |
| 12 | 144–146 | Reloj (paso del tiempo) | Plano bisagra | corte |
| 13 | 146–148 | "✱ trying codes": 6 dígitos que se barajan cada 0.25 s mientras el prefijo se fija (4 → 47 → 471); barra de progreso con remanente punteado y contador de "tokens" 14.6k → 54.5k | Fuerza bruta que converge | corte |
| 14 | 148–150.5 | Caja fuerte "LOCKED" en plano medio, LED rojo | Estado bloqueado | corte |
| 15 | 150.5–153 | Dos relojes en pantalla partida diagonal; el de la derecha tiene tinte frío y otra hora | Paso del tiempo por split diagonal | corte a la cara de la rata |
| 16 | 156–158 | Tubería verde iluminada (la señal sube) | Recorrido de la señal | corte |
| 17 | 158–160.5 | Display rojo: 494499 → 481470 → 473901 → 471932 → 471913 → 471924 → **471926** (se sostiene 0.5 s) | Convergencia física del código | corte de estado |
| 18 | 160.5–161.5 | "OPEN" en verde, el LED pasa de rojo a verde en 1 frame | Cambio de estado por color | corte |
| 19 | 162–206 | Se abre la caja fuerte, salen miles de pelotas, la sala se inunda y el hámster queda sepultado | Clímax físico con planos largos | corte |
| 20 | 206–222 | Cuadro sepia de las dos ratas abrazando la pelota (epílogo) | Bookend emocional | corte a negro |
| 21 | 223.9–226 | Negro de ~8 f, luego "RAT CODER" se enciende con la luz en 1–2 frames | Encendido de luz como título | corte a negro |
| 22 | 226–247 | Créditos serif centrados que suben a velocidad constante (~145 px/s a 1080p, medido entre frames cada 2 s) | Roll de créditos de cortometraje | fin |

## Técnicas reutilizables → TECHNIQUES.md
1. **Fuerza bruta que converge** (13 + 17): dígitos que se barajan mientras el prefijo se fija, con barra y contador de tokens, y el display físico que converge hasta el código y cambia a verde.
2. **Terminal diegética: /comando → selector → prompt** (8–10): lo mismo que "Pedido → selector → confirmación", pero en terminal.
3. **Pantalla partida diagonal para el paso del tiempo** (15).
4. **Título que se enciende con la luz** (21).
5. **Objeto relevo** (3): la pelota cruza tres espacios por corte seco. Refina la técnica que ya existe.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
- **La IA es causa física:** el prompt tecleado termina en una caja fuerte que se abre. La UI dura ~6 s de 247 y todo lo demás es la consecuencia. Medida: cada pantalla de UI tiene que desembocar en un cambio de estado del mundo antes de 3 s.
- **Ningún easing en la UI:** todo es por pasos (car/s, saltos del cursor, dígitos), así que se siente "computadora real" en un mundo que sí es físico. Medida: en la UI, 0 tweens con interpolación de posición; solo `steps` o cambios de estado de 1 frame.
- **Escala anclada:** la oreja peluda en la esquina de la terminal le dice al ojo que es una pantalla pequeña dentro del set.
- **Paleta disciplinada:** dos acentos (verde UI, rojo LED) sobre un mundo cálido. El verde de "OPEN" es el mismo de la terminal, y así cierra el sentido: la IA lo abrió.
- **Débil:** dura 247 s para una sola idea y el tramo medio (72–128 s) se alarga con slapstick sin UI. Los créditos se llevan 21 s. La lectura de la UI depende de saber inglés. Para reproducirlo en código solo nos sirven los insertos de UI, el split, el título y los créditos; el resto pide 3D/IA generativa (pipeline cine).
