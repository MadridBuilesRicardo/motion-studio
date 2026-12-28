# Ficha · x-usewonder-launch

- **Fuente:** https://x.com/usewonder/status/2044099145997402272 (Wonder, lanzamiento "Now in Public Alpha", 14-abr-2026, 1,29 M vistas). Es el "2º video" de Wonder en la cola (L2); el 1º es L12 (@aibek_design).
- **Duración / formato:** 43.1 s · 1920x1080 @ 24 fps · sin VO, solo música (~130 BPM, −18,7 LUFS, LRA 4,4)
- **Cortes detectados:** 7 (plano medio 5,39 s) → 3.17, 14.38, 17.29, 27.63, 29.42, 30.79, 38.08. Pocos cortes porque casi todo se resuelve con cámara continua y zoom-throughs.
- **Ingerido:** carpeta con frames/, cuts/, strips/, contact.jpg, beats.json; hojas de estudio propias en `study/` (`key_2.6_4.1_24fps.jpg` es el momento clave cuadro a cuadro).

## En una línea
Demo de producto sin voz donde **un cursor morado gigante es el protagonista**: dibuja el título, escribe el prompt, copia, pega, elige variantes; cada acción produce un resultado visible y la cámara entra y sale de la UI real con zoom-throughs que nacen del elemento seleccionado. Mundo claro y pastel, un solo acento (magenta-violeta), cierre en negro.

## Gramática (lo que copiamos; nunca el contenido, logos ni personajes)
| Aspecto | Observación concreta (con tiempos) |
|---|---|
| Ritmo | 3 respiraciones largas (0–14 s generar moodboard, 14–27 s pegar + landing, 27–38 s variantes + MCP) y cierre 38–43 s. Los cortes NO caen en el beat (±50–200 ms): manda la acción del cursor, no la música. Densidad: siempre hay algo moviéndose (cursor, tecleo, cámara) pero un solo foco a la vez. |
| Transiciones | 3.08–3.62 zoom-through al hueco entre "to" y "W" del título → 0,25 s de cuadro casi blanco → la UI siguiente llega sobre-escalada y asienta. 6.0–6.5 pull-back inclinado: al enviar el prompt, un arco iridiscente brota bajo la caja y la cámara retrocede con el panel inclinado en perspectiva (trapecio) hasta mostrar la app entera. 24.58–24.92 iris de halo: alrededor de la imagen seleccionada crece un anillo pastel (rosa/azul) que borra la página y deja la imagen sola en un lienzo. 27.0–27.4 la imagen se disuelve en un degradado pastel y de ahí sale la nueva. 38.0 corte duro a negro para el logo. |
| Cámara | Push-in lento casi constante sobre la UI (≈1 → 1.08 en 2–3 s) para que nunca esté quieta; push-ins rápidos a detalle (18.7–19.7 al botón de enviar, el botón llena ~¼ del cuadro). Al cambiar de escala usa blur direccional fuerte (3.1–3.3). |
| Easing / física | Zoom-through: arranque lento (2.6–2.9 casi imperceptible) y aceleración exponencial (`expo.in`) hasta el blanco; llegada de la UI siguiente con `expo.out` (sobre-escala ~2,5× → 1× en ~0,4 s, luego sigue bajando muy despacio mientras se teclea). Cursor: trayectorias curvas con desaceleración al llegar, el puntero rota para apuntar en la dirección del movimiento. |
| Tipografía | Grotesca neutra tipo Inter (la del producto); el único texto "de título" es el que escribe el cursor ("Time to Wonder", ~60 px a 1080p, peso medio). Todo lo demás es texto real de UI, legible por los push-ins. Cierre: wordmark blanco + anotación manuscrita "Now in Public Alpha" con flecha que se dibuja (39.2–39.8). |
| Composición | UI de escritorio completa (sidebar + lienzo + panel de propiedades) alternada con primeros planos de un solo componente sobre fondo vacío (#F7F7F8): caja de prompt, imagen con toolbar, panel "Position", íconos de integración. Teclas ⌘C / ⌘V como keycaps negras flotando junto al cursor (11–15 s) para explicar el atajo sin VO. |
| Color / textura | Base blanco roto; degradados pastel iridiscentes (rosa, lavanda, cian) como lenguaje de "la IA está trabajando" (fondo inicial, arco al enviar, placeholder "Wondering…", halo de selección, lavado sobre la imagen). Acento único magenta-violeta (#C24BF0 aprox.) en cursor, bordes de selección, badge de medidas "1019 × 195", botón enviar. Nada de grano ni sombras duras. |
| Sonido | Música electrónica suave ~130 BPM, sin SFX evidentes de UI. Loudness plano (LRA 4,4): no hay drops. Aquí el sonido es lo más débil de la pieza. |

## Planos (lista)
| # | t | Qué se ve | Técnica | Transición de salida |
|---|---|---|---|---|
| 1 | 0.0–1.0 | Fondo de degradado pastel que fluye; entra el cursor morado (rota según dirección) | Fondo vivo + actor | continuo |
| 2 | 1.0–2.4 | El cursor arrastra un marco de texto (1.0–1.5, con badge de medidas) y se teclea "Time to Wonder" (~16 car/s); el marco abraza el texto | Cursor que dibuja el contenedor y lo llena | continuo |
| 3 | 2.5–3.6 | El cursor sale; el marco de selección se ensancha más allá del cuadro con líneas curvadas (lente), zoom-through al hueco "o W" con blur horizontal, 0,25 s de casi blanco | Selección → expansión (zoom-through) | la caja de prompt llega sobre-escalada |
| 4 | 3.6–6.0 | Caja de prompt: asienta de 2,5× a 1× mientras se escribe "Create a brand identity moodboard for my gallery"; el cursor va al botón enviar y clic | Tecleo + push-out continuo | pull-back inclinado |
| 5 | 6.0–9.3 | Arco iridiscente; la cámara retrocede con el panel en perspectiva hasta la app; el artboard se construye: título → swatch rojo → paleta en stagger → imagen desde la neblina | Resultado que se materializa | corte a "Landing Page v1.0" |
| 6 | 9.3–12.0 | Página vacía con chip "Copy from Figma"; skeleton; keycaps ⌘C | Keycaps como subtítulo | corte |
| 7 | 12.0–14.4 | Mano arrastra el frame con chip "Copied"; ⌘V | Cursor que cambia de estado (flecha → mano) | continuo |
| 8 | 14.0–15.2 | Se pega un bloque rojo sólido (color de marca) y se llena: pintura → título blanco → líneas | Placeholder en color de marca que se resuelve | — |
| 9 | 15.2–17.3 | Selección de ambos frames (tinte azul) | Selección múltiple | corte |
| 10 | 17.3–19.8 | Prompt con chip "2 frames added as context"; push-in fuerte al botón enviar; clic con anillo | Push-in al gesto | corte |
| 11 | 19.8–24.5 | Placeholder "Wondering…" (degradado con handles) que crece y se vuelve landing; scroll por la landing | Resultado que se materializa | iris de halo |
| 12 | 24.5–27.4 | Halo aísla la imagen; toolbar "Add context · Change Theme · Create Variants"; lavado rosa iridiscente pulsa sobre la imagen; clic en Create Variants; la imagen se disuelve en degradado y sale otra | Lavado iridiscente como estado/cambio de tema | crecen variantes |
| 13 | 27.4–29.4 | 4 variantes en grilla con bordes de selección; el cursor elige | Una → colección → una | corte a la landing |
| 14 | 29.4–30.8 | Landing con la imagen nueva | Callback | corte |
| 15 | 30.8–32.6 | Panel "Position / Layout" + "Connect MCP" | Primer plano de componente | — |
| 16 | 32.6–38.0 | Logo de Wonder × ícono de integración; el cursor tira una línea entre ambos; el ícono rota (Cursor → Claude → terminal) | Ícono que se intercambia en su sitio | corte a negro |
| 17 | 38.0–43.1 | Negro; isotipo → wordmark; anotación manuscrita "Now in Public Alpha" se dibuja; URL pequeña | Logo + anotación manuscrita | fin |

## Momento clave estudiado (2.6–4.0 s, "selección → expansión, cursor como actor")
Cuadro a cuadro (`study/key_2.6_4.1_24fps.jpg`):
- 1.00–1.50: el cursor arrastra el marco (de 0 a ~1019×195 px) con handles en las esquinas y badge de medidas magenta debajo.
- 1.55–2.40: tecleo del título dentro del marco; el marco crece con el texto.
- 2.50–2.80: el cursor sale por abajo; la cámara empieza un push casi imperceptible (≈ +3 %).
- 2.83–3.04: el marco de selección se estira más allá de los bordes y sus líneas se curvan (distorsión de lente), el badge escala con él: la selección "se abre" hasta ser el cuadro.
- 3.08–3.29: zoom acelerado con blur horizontal fuerte apuntando al hueco entre "to" y "W" (no al centro): las letras pasan de 60 px a > 1000 px en 5 cuadros.
- 3.33–3.58: 6 cuadros de gris muy claro (#F1F4F8): el contraglifo hace de cortina.
- 3.62–4.00: el borde blanco de la caja de prompt entra enorme (~2,5×) y asienta con `expo.out`; el tecleo ya está en marcha ("Create a b…"), así la acción continúa a través del corte.

## Técnicas reutilizables → TECHNIQUES.md
- **Selección → expansión** (§I, ahora vista): marco dibujado por el cursor → la selección se abre más allá del cuadro → zoom-through al hueco entre letras → blanco → la siguiente UI llega sobre-escalada.
- **Cursor que dibuja el contenedor y lo llena** (nueva, §I): el cursor crea el elemento en pantalla (marquee + badge + tecleo) en vez de que aparezca solo.
- **Resultado que se materializa** (§I, ahora visto): título → swatches en stagger → imagen desde neblina; y el pegado como bloque sólido del color de marca que se llena.
- **Lavado iridiscente como cambio de tema** (nueva, §I): halo que aísla la pieza seleccionada + velo de color que pulsa sobre ella mientras "piensa" + disolución en degradado hacia el resultado.

## Lo que la hace de alto nivel (y cómo lo mediríamos)
1. **Causa → efecto sin VO**: cada resultado visible lo dispara un gesto del cursor (arrastrar, teclear, clic, ⌘V). Medible: en el shotlist, 100 % de los cambios de estado tienen un gesto visible ≤ 0,3 s antes.
2. **El zoom-through nace del elemento que el cursor acaba de crear**: no hay transición decorativa; la transición es la selección. Medible: cada transición parte de un objeto que existía en el plano anterior.
3. **Un solo lenguaje para "la IA trabaja"** (degradado pastel iridiscente) usado en 5 sitios y nunca para otra cosa. Medible: el degradado aparece solo en estados de generación.
4. **UI real legible**: los push-ins llevan el texto de UI a ≥ 24 px efectivos antes de pedir que se lea.
5. **Débil**: sonido plano sin SFX de UI y cortes que no van al pulso; ahí podemos superarla.
