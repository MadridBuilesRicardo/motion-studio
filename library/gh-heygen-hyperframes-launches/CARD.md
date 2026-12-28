# Ficha · gh-heygen-hyperframes-launches

- **Fuente:** https://github.com/heygen-com/hyperframes-launches (clon superficial en `_repos/hyperframes-launches`, 28-dic-2026). Código Apache-2.0; medios, marcas y fuentes NO entran en esa licencia (NOTICE).
- **Qué se leyó:** el código de `claude-paper-launch/` (53,3 s, 10 escenas), `texture-launch-video/` (21,96 s) y `vfx-heygen-combined/` (26,26 s).
- **Video:** ninguno de los 3 trae su MP4 renderizado (`renders/` vacío) y los enlaces `hyperframes.dev/viewer/...` ya no sirven el video (la página dice "nothing here to render"). **No vi estos videos:** todo lo de abajo sale del código, con tiempos exactos del timeline. No se renderizó nada.

## En una línea
Son las recetas exactas, en nuestro mismo motor, de los lanzamientos de HyperFrames: transiciones que cortan a mitad de un movimiento con la velocidad igualada, un contenedor que se transforma en 4 interfaces sin un solo corte, tecleo humanizado determinista y shaders de transición (domain warp, portal, RGB split) que se manejan con un solo número de progreso.

## Recetas leídas en el código (con archivo)

### claude-paper-launch (papel crema, un acento arcilla, cursor como actor)
| Tramo | Qué pasa | Receta exacta |
|---|---|---|
| 0–6.7 s `connector-morph.html` | Un solo contenedor pasa de "+" → menú → tarjeta de conectores → caja de prompt | `ease` por defecto `power3.out`. "+" entra `scale→0.8` 0,95 s, al hover `scale→1` 0,55 s `expo.out`. Morph 1 (1,9 s): `width 42cqw, height 51.4cqw, radius 1.6cqw` 0,58 s; contenido viejo `opacity→0` 0,22 s, nuevo `→1` 0,34 s desde 2,15 s. Morph 2 (3,3 s) 0,55 s; Morph 3 (4,95 s) 0,7 s, que termina en la misma sombra que el composer de la escena 2 → **corte duro sin fundido a 6,7 s**. |
| clic | Toque del cursor | `cursor scale 0.84` 0,1 s `power2.in` → `1` 0,22 s `power2.out`, `transformOrigin:'21% 14%'` (la punta). Solo UN botón de toda la pieza "reacciona" (el "+": `scale 1.07` y fondo más gris). El hover se anima desde el MISMO color con alfa 0 (`rgba(243,241,235,0)→1` en 0,14 s): desde negro transparente pasa por gris oscuro y se ve un destello. |
| 5,5 s | Placeholder | Palabras `y→0, opacity→1` 0,46 s `back.out(1.6)` stagger 0,055 + `keyframes color [gris, #D97757, gris]` 0,5 s `sine.inOut` con el mismo stagger (brillo que recorre la frase). |
| 6,4→6,7 s y escena 2 | Cursor que cruza el corte | Últimos 0,3 s: el cursor recorre 1/3 del camino con `power2.in`; la escena siguiente lo arranca en la misma posición y hace los 2/3 restantes con `power2.out` (reparto 1:2) → la velocidad no cambia en el corte. |
| 7,8 s `chat-response.html` | Tecleo humanizado | 0,04 s por carácter en total; peso de cada carácter `w=(1+0.25·sin(2.7i))·(1.15−0.32·sin(πx))`, +0,7 tras espacio, +0,9 tras coma/punto, +0,5 antes del último; se reescala al total. Revelado por `clip` con ancho medido tras `document.fonts.ready` (+10 px al último para que no se corte el "?"). Caret: `opacity 0` 0,5 s `repeat 7 yoyo steps(1)`. |
| enviar | El composer se vuelve barra | Mensaje sube `y→0` 0,55 s `power3.out`; botón enviar se recoloca 0,65 s `power3.inOut`; texto tecleado `width→0` 0,2 s `power2.in`. |
| 13,0 s (raíz) | Fundido justo | Único fundido: 0,6 s `power1.inOut`, posible porque mensaje y composer están en el mismo píxel en ambas escenas. |
| 25,2 / 26,0 / 39,2 s (raíz) y `outro.html` | **Zoom-through inverso** | Saliente: `scale 1→0.8`, `blur 0→20px` 0,2 s `power3.in` y `opacity→0.15` 0,2 s lineal; corte duro; entrante desde `opacity .15, scale 1.25, blur 20px` → `1, 1, 0` en 0,5 s `expo.out`. Los dos se encogen: misma dirección. |
| 38,8 / 40,3 / 49,9 s (raíz) | **Cortar la curva lateral** | Saliente `xPercent −13` y `opacity→0.55` 0,26 s `power2.in` (va acelerando); corte duro a mitad del lanzamiento; entrante desde `x:+210, opacity .55, scale 1.02` → `0, 1, 1` en 0,4 s `power3.out`. Detrás solo hay papel, así el borde que queda al aire no se nota. |
| 13–19 s `response-scroll.html` | Scroll de respuesta | UN scroll continuo con bezier propia (lento → rápido → frena); cada línea se revela cuando el scroll con ease llega a ella (se invierte el ease para calcular el tiempo). La línea nueva queda a 62 % de la altura. |
| 19,4 s `followup-type.html` | La caja crece al saltar de línea | La caja crece 6,5cqw hacia arriba con `CustomEase 0.6,0,0.2,1` y empuja la conversación exactamente lo mismo; el máximo de scroll se mide una vez y se cachea (medirlo cada frame da un salto de 1–2 frames). |
| 25,8 s `compose-ui.html` | Checklist de 7 tareas | Paso 0,25 s, base 1,4 s; el video resultante se reproduce DENTRO de la tarjeta, la barra de play baja y vuelve; el cursor pausa justo después de una palabra del audio. |
| todo | Lottie y callbacks | Lottie con autoplay apagado y frame movido desde un `onUpdate` del timeline. `tl.call`, `tl.eventCallback` y `tl.recent()` no funcionan en el proxy de render: usar `tl.add(fn, t)` y callbacks en las vars del timeline. |
| `FRAME-claude.md` | Sistema de marca para video | Squint: un elemento domina 3–6× al siguiente. Silencio: 55–75 % del cuadro vacío. Un acento por cuadro. Titular por largo: ≤3 palabras 9vw, 4–6 palabras 6,2vw, 7+ 4,2vw, ancho ≤78vw. Piso de lectura 1,4vw (27 px a 1920). Máx. 2 cuadros seguidos con el mismo anclaje. Entradas "que asientan": fundido + subida de 0,4vw, sin overshoot. |

### texture-launch-video (texto con textura, 21,96 s)
| Tramo | Receta exacta |
|---|---|
| 0,18–1,2 s | "Hey" `x→0, blur→0` 0,46 s `expo.out`; palabras siguientes 0,42 s stagger 0,05 `expo.out`; salida de la frase `opacity→0, blur 10px` 0,16 s `power2.in`. |
| 1,25–1,47 s | Tarjeta de collage entra desde `scale 1.18, blur 8px` → `1, 0` en 0,22 s `expo.out`. |
| 1,47 s + 0,105·i | **Ráfaga de texturas**: 7 looks de la misma palabra (fondo, color, PNG de textura, posición) que se cambian con `set` cada 0,105 s; el último se sostiene 0,35 s. Se repite 3 veces (texture, mask, feel). |
| entre bloques | Cortar la curva rápido: saliente `x:−220, blur 8px` 0,11 s `power3.in`; entrante desde `x:+140, blur 8px` → 0 en 0,16 s `expo.out`; o palabras desde `x:2400` 0,21 s stagger 0,025 `expo.out`. |
| "Metal", "Paving Stones" | Texto con textura: `background-image: linear-gradient(tinte) , url(textura.png)`, `background-blend-mode: multiply`, `background-clip: text`, serif itálica bold MAYÚSCULAS 375–430 px, `-webkit-text-stroke 1px` del tono, `drop-shadow` del mismo tono. Cambio entre palabras = zoom-through: saliente `scale 1.2, blur 20px` 0,2 s `power3.in`; entrante desde `scale .75, blur 20, opacity .15`. |
| shader | Tarjeta de vidrio sobre un MP4 de shader: entra desde `scale 1.45, blur 14px` → `0.88` en 0,62 s `expo.out`. |
| domain warp | Las dos frases se dibujan en canvas 2D, se suben como texturas WebGL y un shader fbm las deforma: `warpDir=(q−.5)·.72`, borde `smoothstep(p±.16, ruido)`, brillo de paleta coseno en el borde × `sin(π·p)`. Progreso 0→1 en 1,4 s `power2.inOut`. |
| cierre | Terminal donde se teclea `npx hyperframes add <name>` en 0,91 s. |

### vfx-heygen-combined (26,26 s; notas de traspaso entre agentes incluidas)
| Tramo | Receta exacta |
|---|---|
| 0–3 s `vfx-text-cursor.html` | Logo sube `logoY 760→0` 1 s `power4.out`; efecto de canvas `effectMix 0→1` 0,34 s; sale `logoScale→0.4` + canvas `blur 16px, opacity 0` 0,2 s `expo.in`. Tarjeta siguiente desde `scale 1.45, blur 14px` → `0.88` en 0,9 s con ease propio `t → −0.806t² + 1.806t` (frena sin parar) y deriva a `0.84, blur 1.5px` 0,4 s lineal. Frase A sale `x:−1480, blur 8` 0,36 s `power2.in`; B entra desde `x:+1480` 0,48 s `expo.out`. Tecleo de "HTML" a 0,085 s por letra, título que se encoge de `scale 1.8` a 1 en 0,05 s. |
| teléfono 3D | iPhone GLB sobre MP4 de fondo; la pantalla es una captura larga de la web (strip PNG) y el scroll es un número `S.scroll 0→0.9` en 2,45 s `power1.out`; dedo PNG que entra 0,82 s `power3.out` y barre hacia arriba 0,68 s `power3.inOut`; giro del teléfono durante el barrido. |
| 4,13 s prompt | App ampliada `scale 3.15`; paneo de cámara `x→−1260` en 1,6 s `power1.in` (arranca con el tecleo y acelera hacia el botón enviar). El botón real `.prompt-send` crece a `scale 3` 0,22 s `power3.out` (nunca un clon) y se limpia la UI de alrededor. |
| ~7–10 s | **RGB split en 3D**: la frase capturada se pinta en 3 planos (solo R, solo G, solo B, aditivos) que se separan en Z (`zSplit 0→0.42` 0,44 s `power2.out`), giran cada uno distinto (`rotY −1.42 / −1.22 / −1.02`) mientras la cámara orbita (`camX 0→4.7`), con bloom 0,5→1,55; salida `planeScale→0.3` 0,31 s `power3.in`. |
| ~12–20 s | **Portal**: shader sobre la captura del CTA; `portalRadius 0→0.72` en 7,59 s `power1.inOut` y luego `→1.8` en 1,45 s `power3.in`; borde con ruido angular, aberración cromática solo en el borde (0,04) y anillo de 2 colores con chispas. |
| reglas del autor (HANDOFF) | Separar opacidad de posición y blur para que no "salte"; nada de cámara lineal; revisar en Studio (scrub) en vez de renderizar en cada cambio. |

## Técnicas reutilizables → TECHNIQUES.md
1. Zoom-through inverso (velocidad igualada) — nueva.
2. Cortar la curva — afina "Paneo rápido con desenfoque de movimiento".
3. Contenedor que se transforma en cada interfaz (morph sin corte) — afina "Una forma que nunca corta (UI morph)".
4. Cursor que cruza el corte con la velocidad igualada — nueva.
5. Tecleo humanizado determinista — nueva.
6. Ráfaga de texturas sobre una palabra · Texto con textura por background-clip — nueva.
7. Transición por shader con un solo progreso (domain warp / portal / RGB split) — nueva.
8. Sistema de marca a escala de cuadro (FRAME.md) → método §G.

## Lo que la hace de alto nivel
- Ninguna escena "aparece": todas heredan posición, velocidad o forma de la anterior. Seis de las 8 costuras del Claude paper son cortes duros escondidos en movimiento.
- Todo son números en el timeline y los shaders leen un solo `progress`, así cada efecto es determinista y se puede pasar por nuestros gates.
